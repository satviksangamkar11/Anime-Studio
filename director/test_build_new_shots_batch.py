"""Synthetic checks of build_new_shots_batch: a tiny pack with two shots (one reference video, one without), prompts, refs and the
verify step. Real pictures and the real mp4 are not used. Needs ffmpeg for the reference video (skipped without it)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest
from PIL import Image

import build_new_shots_batch as nb

needs_ffmpeg = pytest.mark.skipif(shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None, reason="ffmpeg not installed")


def write_raw(path, text):
    """Bytes as given: Path.write_text would turn \\n into \\r\\n on Windows and fake a CR in the prompt."""
    path.write_bytes(text.encode("utf-8"))


def make_pack(root):
    refs = root / "refs"
    refs.mkdir(parents=True)
    for sp in nb.SPECS:
        for rel in sp["refs"]:
            Image.new("RGB", (60, 100), (200, 150, 40)).save(root / rel)
    write_raw(root / "prompt_OPENING_vref.txt",
              "subject_definitions:\n<Subject 1> is Brahma, from <Picture 1>.\nsummary: a test opening.")
    write_raw(root / "prompt_CLOSING.txt",
              "subject_definitions:\n<Subject 1> is Shiva, from <Picture 1>.\nsummary: a test closing.")
    (root / "refvideo").mkdir()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=64x64:rate=24:duration=3",
                    str(root / "refvideo" / "motion_only.mp4")], check=True)
    return root


@needs_ffmpeg
def test_two_shots_build_and_verify(tmp_path):
    pack = make_pack(tmp_path / "pack")
    folder = nb.build(pack, folder=tmp_path / "batch", batch="synthetic")
    assert nb.verify(folder / "run.py", pack)[2].startswith("SHOT-02N")
    manifest = json.loads((folder / "render_manifest.json").read_text(encoding="utf-8"))
    assert [s["id"] for s in manifest["shots"]] == ["SHOT-01N", "SHOT-02N"]
    assert [s["frames"] for s in manifest["shots"]] == [277, 175]
    assert all(s.get("settings_sha256") and s.get("render_version") for s in manifest["shots"])
    assert manifest.get("render_version")
    sums = (folder / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    assert any(line.endswith("  run.py") for line in sums) and any(line.endswith("  upload_wheel.py") for line in sums)
    assert (folder / "upload_wheel.py").exists()
    assert all(b"\r" not in p.read_bytes() for p in folder.iterdir() if p.is_file())   # LF only


@needs_ffmpeg
def test_verify_catches_a_changed_prompt(tmp_path):
    pack = make_pack(tmp_path / "pack")
    folder = nb.build(pack, folder=tmp_path / "batch", batch="synthetic")
    write_raw(pack / "prompt_CLOSING.txt", "summary: edited after the build.")
    with pytest.raises(AssertionError, match="SHOT-02N"):
        nb.verify(folder / "run.py", pack)


def test_blank_line_and_trailing_newline_refused(tmp_path):
    pack = tmp_path / "pack"
    pack.mkdir()
    specs = [{"id": "SHOT-01N", "prompt": "p.txt", "frames": 124, "refs": [], "subjects": [], "refvideo": None, "video_prompt_type": "I"}]
    for text in ("line one\n\nline two", "line one\nline two\n"):
        write_raw(pack / "p.txt", text)
        with pytest.raises(ValueError, match="blank line"):
            nb.build_rows(pack, specs)


def test_prompt_with_crlf_refused(tmp_path):
    pack = tmp_path / "pack"
    pack.mkdir()
    (pack / "p.txt").write_bytes(b"line one\r\nline two")
    specs = [{"id": "SHOT-01N", "prompt": "p.txt", "frames": 124, "refs": [], "subjects": [], "refvideo": None, "video_prompt_type": "I"}]
    with pytest.raises(ValueError, match="CR"):
        nb.build_rows(pack, specs)
