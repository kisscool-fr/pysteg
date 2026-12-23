"""Bounded readers for messages hidden by stegano.

stegano's own ``lsb.reveal`` and ``exifHeader.reveal`` trust the image: the
first walks every prime pixel until it meets a ``:`` byte, the second inflates
the EXIF payload with no output limit. These readers decode the same formats
but give up as soon as the data cannot be a message PySteg wrote.
"""

import itertools
import math
import zlib
from base64 import b64decode
from collections.abc import Iterator

import piexif  # type: ignore
from PIL import Image

# Largest base64 text we inflate from an EXIF payload. A real message is typed
# by a person; anything past this is a decompression bomb.
MAX_EXIF_PAYLOAD = 4 * 1024 * 1024

_SEGMENT = 1 << 18
_BITS_PER_BYTE = 8
_LENGTH_SEPARATOR = ord(":")
_EXIF_FORMATS = ("JPEG", "TIFF")


def primes_below(n: int) -> Iterator[int]:
    """Primes strictly below ``n``, in order (same sequence as stegano's
    ``eratosthenes`` generator, computed with a segmented sieve)."""
    if n <= 2:  # noqa: PLR2004
        return
    root = math.isqrt(n - 1)
    base = bytearray([1]) * (root + 1)
    base[0:2] = b"\0\0"
    for i in range(2, math.isqrt(root) + 1):
        if base[i]:
            base[i * i :: i] = bytes(len(range(i * i, root + 1, i)))
    small = list(itertools.compress(range(root + 1), base))
    yield from small
    low = root + 1
    while low < n:
        high = min(low + _SEGMENT, n)
        segment = bytearray([1]) * (high - low)
        for p in small:
            if p * p >= high:
                break
            start = max(p * p, -(-low // p) * p)
            segment[start - low :: p] = bytes(len(range(start, high, p)))
        yield from itertools.compress(range(low, high), segment)
        low = high


def _lsb_bits(im: Image.Image) -> Iterator[int]:
    pixels = im.load()
    if pixels is None:
        raise ValueError("Image has no pixel data.")
    width = im.width
    rgba = im.mode == "RGBA"
    for n in primes_below(im.width * im.height):
        pixel = pixels[n % width, n // width]
        if not isinstance(pixel, tuple):
            raise ValueError("Image has no colour channels to read.")
        yield from (int(c) & 1 for c in (pixel[:3] if rgba else pixel))


def _lsb_bytes(bits: Iterator[int]) -> Iterator[int]:
    while True:
        chunk = list(itertools.islice(bits, _BITS_PER_BYTE))
        if len(chunk) < _BITS_PER_BYTE:
            return
        yield sum(bit << (7 - i) for i, bit in enumerate(chunk))


def reveal_lsb(source: str) -> str:
    """Read a message hidden with ``lsb.hide`` and the prime generator.

    Raises ``IndexError`` when the image holds no such message.
    """
    from app.capacity import lsb_capacity  # noqa: PLC0415 (capacity imports actions)

    with Image.open(source) as im:
        max_length = lsb_capacity(im.width, im.height)
        max_digits = len(str(max_length))
        data = _lsb_bytes(_lsb_bits(im))

        prefix = ""
        for byte in data:
            if byte == _LENGTH_SEPARATOR:
                break
            prefix += chr(byte)
            if len(prefix) > max_digits or not prefix.isdigit():
                raise IndexError("Impossible to detect message.")
        else:
            raise IndexError("Impossible to detect message.")
        if not prefix.isdigit() or int(prefix) > max_length:
            raise IndexError("Impossible to detect message.")

        length = int(prefix)
        message = bytes(itertools.islice(data, length))
        if len(message) < length:
            raise IndexError("Impossible to detect message.")
    try:
        return message.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise IndexError("Impossible to detect message.") from exc


def reveal_exif(source: str) -> str:
    """Read a message hidden with ``exifHeader.hide``.

    Raises ``ValueError`` (``binascii.Error`` and ``UnicodeDecodeError`` are
    subclasses) when the image holds no such message.
    """
    with Image.open(source) as im:
        if im.format not in _EXIF_FORMATS:
            raise ValueError("Given file is neither JPEG nor TIFF.")
        exif = im.info.get("exif")
    if not isinstance(exif, bytes) or not exif:
        raise ValueError("Image has no EXIF data.")
    try:
        exif_dict: dict[str, dict[int, object]] = piexif.load(exif)  # type: ignore
    except Exception as exc:  # piexif raises bare struct / Value errors
        raise ValueError("Unreadable EXIF data.") from exc
    encoded = exif_dict.get("0th", {}).get(piexif.ImageIFD.ImageDescription)  # type: ignore
    if not isinstance(encoded, bytes):
        raise ValueError("No hidden message in the EXIF data.")

    inflater = zlib.decompressobj()
    try:
        text = inflater.decompress(encoded, MAX_EXIF_PAYLOAD)
    except zlib.error as exc:
        raise ValueError("No hidden message in the EXIF data.") from exc
    if inflater.unconsumed_tail or not inflater.eof:
        raise ValueError("Hidden EXIF message is too large or truncated.")
    return b64decode(text, validate=True).decode("utf-8")
