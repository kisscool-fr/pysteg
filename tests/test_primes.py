import itertools
import subprocess
import sys
from pathlib import Path

from stegano.lsb import generators  # type: ignore

from app.primes import eratosthenes

SEQUENCE_LENGTH = 10_000
RUNTIME_HOOK = (
    Path(__file__).parent.parent
    / "scripts"
    / "pyinstaller_hooks"
    / "stub_stegano_generators.py"
)

# Mimics the frozen build: cv2 and numpy are not bundled, and the runtime hook
# runs before the app starts. Then hide and reveal a message through the app.
FROZEN_LIKE_ROUNDTRIP = """
import runpy, sys
from importlib.abc import MetaPathFinder

class Block(MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in {"cv2", "numpy"}:
            raise ImportError(f"{name} is not bundled")

sys.meta_path.insert(0, Block())
runpy.run_path(sys.argv[1])

from PIL import Image
from app.gui.controllers.actions import ActionController
from app.gui.models.mode import WindowModel

src, dst = sys.argv[2], sys.argv[3]
Image.new("RGB", (64, 64), color=(64, 128, 192)).save(src)
controller = ActionController(WindowModel())
ok, msg = controller.hide(src, dst, "frozen secret", plain_text=True)
assert ok, msg
ok, text = controller.reveal(dst)
assert ok and text == "frozen secret", text
"""


def test_matches_stegano_generator() -> None:
    # Images hidden with stegano's generator must still be revealed by ours.
    ours = list(itertools.islice(eratosthenes(), SEQUENCE_LENGTH))
    theirs = list(itertools.islice(generators.eratosthenes(), SEQUENCE_LENGTH))  # type: ignore
    assert ours == theirs


def test_lsb_works_without_opencv(tmp_path: Path) -> None:
    # Fresh interpreter: this module already imported the real generators.
    result = subprocess.run(  # noqa: S603
        [
            sys.executable,
            "-c",
            FROZEN_LIKE_ROUNDTRIP,
            str(RUNTIME_HOOK),
            str(tmp_path / "in.png"),
            str(tmp_path / "out.png"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
