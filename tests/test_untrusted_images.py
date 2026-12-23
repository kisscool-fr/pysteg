import itertools
import time
import zlib
from pathlib import Path
from typing import cast

import piexif  # type: ignore
import pytest
from PIL import Image
from PIL import UnidentifiedImageError
from stegano.lsb import generators  # type: ignore

from app.gui.controllers.actions import ActionController
from app.gui.models.mode import WindowModel
from app.reveal import MAX_EXIF_PAYLOAD
from app.reveal import primes_below
from app.reveal import reveal_exif
from app.reveal import reveal_lsb

FIXTURES = Path(__file__).parent / "fixtures"

# Anything bigger than this coming out of a 64x64 image is a decompression bomb.
MAX_REVEALED_LENGTH = 1_000_000

# An image with no message must be dismissed long before a full prime scan.
MAX_EARLY_EXIT_SECONDS = 5

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def controller() -> ActionController:
    return ActionController(WindowModel(secret="test_secret", text="hello world"))


# ---------------------------------------------------------------------------
# Legitimate images
# ---------------------------------------------------------------------------


class TestRoundTrip:
    @pytest.mark.parametrize("name", ["plain.png", "plain.jpg"])
    def test_hide_then_reveal(
        self, controller: ActionController, tmp_path: Path, name: str
    ) -> None:
        destination = tmp_path / f"hidden{Path(name).suffix}"

        ok, _ = controller.hide(
            str(FIXTURES / name), str(destination), "secret text", plain_text=True
        )
        assert ok

        ok, text = controller.reveal(str(destination))
        assert ok
        assert text == "secret text"


# ---------------------------------------------------------------------------
# Malformed or hostile images
# ---------------------------------------------------------------------------


class TestUntrustedInput:
    def test_non_image_is_rejected(self, controller: ActionController) -> None:
        with pytest.raises(UnidentifiedImageError):
            controller.reveal(str(FIXTURES / "notimg.png"))

    def test_png_without_hidden_text_raises_index_error(
        self, controller: ActionController
    ) -> None:
        with pytest.raises(IndexError):
            controller.reveal(str(FIXTURES / "plain.png"))

    @pytest.mark.parametrize("name", ["plain.jpg", "exif_nodesc.jpg", "bomb.tif"])
    def test_exif_without_valid_payload_raises_handled_error(
        self, controller: ActionController, name: str
    ) -> None:
        # The GUI maps IndexError / ValueError to "No hidden message found".
        with pytest.raises((IndexError, ValueError)):
            controller.reveal(str(FIXTURES / name))

    def test_decompression_bomb_is_rejected(self, controller: ActionController) -> None:
        try:
            ok, text = controller.reveal(str(FIXTURES / "bomb.jpg"))
        except ValueError:
            return
        assert not ok
        assert len(text) <= MAX_REVEALED_LENGTH

    def test_exif_bomb_over_the_limit_is_rejected(self, tmp_path: Path) -> None:
        payload = zlib.compress(b"A" * (MAX_EXIF_PAYLOAD + 1), 9)
        exif = cast(
            bytes,
            piexif.dump({"0th": {piexif.ImageIFD.ImageDescription: payload}}),  # pyright: ignore[reportUnknownMemberType]
        )
        source = tmp_path / "bomb.jpg"
        Image.new("RGB", (8, 8)).save(source, exif=exif)

        with pytest.raises(ValueError, match="too large"):
            reveal_exif(str(source))

    def test_lsb_image_without_separator_stops_early(self, tmp_path: Path) -> None:
        # All-black: the low bits never form ":", so stegano scans every prime.
        source = tmp_path / "black.png"
        Image.new("RGB", (4000, 4000)).save(source)

        started = time.perf_counter()
        with pytest.raises(IndexError):
            reveal_lsb(str(source))
        assert time.perf_counter() - started < MAX_EARLY_EXIT_SECONDS

    def test_lsb_length_over_capacity_is_rejected(self, tmp_path: Path) -> None:
        # A valid-looking "<length>:" prefix that the image cannot hold.
        encoded = Image.new("RGB", (64, 64))
        pixels = encoded.load()
        assert pixels is not None
        bits = "".join(f"{b:08b}" for b in b"99999:")
        primes = primes_below(64 * 64)
        for i in range(0, len(bits), 3):
            n = next(primes)
            pixel = pixels[n % 64, n // 64]
            assert isinstance(pixel, tuple)
            chunk = bits[i : i + 3].ljust(3, "0")
            pixels[n % 64, n // 64] = tuple(
                (int(c) & ~1) | int(bit) for c, bit in zip(pixel, chunk, strict=True)
            )
        source = tmp_path / "crafted.png"
        encoded.save(source)

        with pytest.raises(IndexError):
            reveal_lsb(str(source))


class TestPrimes:
    @pytest.mark.parametrize("n", [0, 2, 3, 100, 2_000, 300_000])
    def test_matches_stegano_generator(self, n: int) -> None:
        expected = list(itertools.takewhile(lambda p: p < n, generators.eratosthenes()))
        assert list(primes_below(n)) == expected
