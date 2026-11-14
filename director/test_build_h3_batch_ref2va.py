"""Ref2VA reference pictures (refs/ folder) keep their own aspect; every other keyframe is still centre-cropped to the render aspect."""
import base64
import io

from PIL import Image

import build_h3_batch as b


def _size(path, size=(768, 1344)):
    return Image.open(io.BytesIO(base64.b64decode(b.jpeg_b64(path, size)))).size


def test_refs_keep_aspect_and_keyframes_are_cropped(tmp_path):
    (tmp_path / "refs").mkdir()
    ref, key = tmp_path / "refs" / "ENV.png", tmp_path / "SHOT-001-A.png"
    Image.new("RGB", (768, 720)).save(ref)     # a wide environment crop
    Image.new("RGB", (1000, 1000)).save(key)   # a square keyframe
    assert _size(ref) == (768, 720)            # not stretched, not cropped
    assert _size(key) == (768, 1344)           # cropped to 9:16 and resized as before
    big = tmp_path / "refs" / "BIG.png"
    Image.new("RGB", (1536, 2752)).save(big)
    w, h = _size(big)
    assert h == 1344 and abs(w / h - 1536 / 2752) < 0.01   # a 2K sheet is scaled down to the render height
