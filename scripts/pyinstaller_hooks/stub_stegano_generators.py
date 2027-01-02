"""PyInstaller runtime hook: replace ``stegano.lsb.generators`` in the binary.

That module imports OpenCV and numpy at the top, only for its
``shi_tomashi`` generator, and ``stegano.lsb`` imports it on load. Bundling
both adds over 100 MB, so the build excludes them and this hook registers a
replacement module first. It exposes only what stegano itself imports from
it (``identity``); the app uses its own generator from ``app.primes``.
"""

import sys
import types
from collections.abc import Iterator


def identity() -> Iterator[int]:
    """Yield 0, 1, 2, ... (same as stegano's default LSB generator)."""
    n = 0
    while True:
        yield n
        n += 1


_module = types.ModuleType("stegano.lsb.generators", __doc__)
_module.identity = identity  # type: ignore[attr-defined]
sys.modules["stegano.lsb.generators"] = _module
