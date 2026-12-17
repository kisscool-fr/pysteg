"""Prime number generator used to pick LSB pixel positions.

Copied from ``stegano.lsb.generators.eratosthenes`` (GPL-3.0, Cedric Bonhomme).
Importing that module pulls in OpenCV and numpy at import time, only for its
``shi_tomashi`` generator, which adds over 100 MB to the packaged binary.

The sequence must stay identical to stegano's: images hidden with it are
revealed by walking the same pixel positions.
"""

import itertools
from collections.abc import Iterator


def eratosthenes() -> Iterator[int]:
    """Yield the prime numbers in order, using the sieve of Eratosthenes."""
    d: dict[int, list[int]] = {}
    for i in itertools.count(2):
        if i in d:
            for j in d[i]:
                d[i + j] = [*d.get(i + j, []), j]
            del d[i]
        else:
            d[i * i] = [i]
            yield i
