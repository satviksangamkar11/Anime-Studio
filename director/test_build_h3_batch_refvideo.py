"""Ref2VA reference video in the batch builder: one video-only mp4 from the pack, 2-15 s, embedded as its own bytes, settings IV-U + video_guide."""
import base64
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import build_h3_batch as b
import h3_director as h

needs_ffmpeg = pytest.mark.skipif(shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None, reason="ffmpeg not installed")


def make_mp4(path, seconds=3, audio=False):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=size=64x64:rate=24:duration={seconds}"]
    if audio:
        cmd += ["-f", "lavfi", "-i", f"sine=frequency=440:duration={seconds}", "-c:a", "aac", "-shortest"]
    cmd += ["-pix_fmt", "yuv420p", str(path)]
    subprocess.run(cmd, check=True)
    return path


def _story(sid="SHOT-001", videos=None, mode_key="fl2va_keyframes"):
    sh = {"shot_id": sid, "timing_and_lattice": {"pixel_frames": 124}, "continuity_and_seam_lock": {"subjects_present": []},
          mode_key: {"reference_images": ["refs/A.png"]}}
    if videos is not None:
        sh[mode_key]["reference_videos"] = videos
    return {"registry": {"characters": {}}, "episodes": [{"episode_id": "EP1", "shots": [sh]}]}


ROUTES = {"routes": {"SHOT-001": {"route": "pika6", "h3_mode": "Ref2VA", "image_prompt_type": ""}}}


@pytest.fixture(autouse=True)
def _prompt(monkeypatch):
    monkeypatch.setattr(b, "compile_fl2va_prompt", lambda sh, reg, **kw: {"compiled_prompt": "a prompt"})


@needs_ffmpeg
def test_valid_three_second_video_only_passes(tmp_path):
    (tmp_path / "refvideo").mkdir()
    make_mp4(tmp_path / "refvideo" / "ok.mp4", 3)
    assert b.check_refvideo(tmp_path, "refvideo/ok.mp4") == "refvideo/ok.mp4"


@needs_ffmpeg
@pytest.mark.parametrize("seconds, audio, word", [(1, False, "lasts"), (16, False, "lasts"), (3, True, "audio")])
def test_refused_video(tmp_path, seconds, audio, word):
    (tmp_path / "refvideo").mkdir()
    make_mp4(tmp_path / "refvideo" / "bad.mp4", seconds, audio=audio)
    with pytest.raises(ValueError, match=word):
        b.check_refvideo(tmp_path, "refvideo/bad.mp4")


def test_missing_and_unsafe_paths_refused(tmp_path):
    with pytest.raises(ValueError, match="missing"):
        b.check_refvideo(tmp_path, "refvideo/none.mp4")
    for bad in ("../x.mp4", "/abs.mp4", "refvideo/clip.mov", "refvideo/a b.mp4"):
        with pytest.raises(ValueError):
            b.check_refvideo(tmp_path, bad)


def test_two_videos_refused_before_any_file_check(tmp_path):
    with pytest.raises(ValueError, match="one"):
        b.legacy_rows(_story(videos=["refvideo/a.mp4", "refvideo/b.mp4"]), "EP1", routes=ROUTES, lock=None, pack=tmp_path)


def test_fl2va_shot_with_video_refused(tmp_path):
    story = {"registry": {"characters": {}}, "episodes": [{"episode_id": "EP1", "shots": [
        {"shot_id": "SHOT-001", "timing_and_lattice": {"pixel_frames": 124}, "fl2va_keyframes": {"reference_videos": ["refvideo/a.mp4"]}}]}]}
    routes = {"routes": {"SHOT-001": {"route": "pika6", "image_prompt_type": "S", "input_video_strength": None}}}
    with pytest.raises(ValueError, match="Ref2VA only"):
        b.legacy_rows(story, "EP1", routes=routes, lock=None, env={}, pack=tmp_path)


@needs_ffmpeg
def test_row_carries_video_and_plain_row_does_not(tmp_path):
    (tmp_path / "refvideo").mkdir()
    make_mp4(tmp_path / "refvideo" / "m.mp4", 3)
    rows, _ = b.legacy_rows(_story(videos=["refvideo/m.mp4"]), "EP1", routes=ROUTES, lock=None, pack=tmp_path)
    assert rows[0]["refvideo"] == "refvideo/m.mp4"
    rows, _ = b.legacy_rows(_story(), "EP1", routes=ROUTES, lock=None, pack=tmp_path)
    assert "refvideo" not in rows[0]


def test_settings_keys_for_one_reference_video():
    shot = {"id": "SHOT-001", "mode": "ref2va", "route": "pika6", "render_frames": 124, "refs": ["refs/A.png"],
            "subjects": ["<Subject 1> is a man in <Picture 1>"], "prompt_override": "p", "refvideo": "refvideo/m.mp4"}
    s = h.settings_for(shot, to_path=lambda p: "/content/Wan2GP/inputs/" + p.replace("/", "__"))
    assert s["video_guide"] == "/content/Wan2GP/inputs/refvideo__m.mp4"
    assert s["video_prompt_type"] == "IV-U"
    assert s["audio_prompt_type"] == ""
    assert s["image_refs"] == ["/content/Wan2GP/inputs/refs__A.png"]


def test_settings_without_video_have_no_video_keys():
    shot = {"id": "SHOT-001", "mode": "ref2va", "route": "pika6", "render_frames": 124, "refs": ["refs/A.png"],
            "subjects": ["<Subject 1> is a man in <Picture 1>"], "prompt_override": "p"}
    s = h.settings_for(shot)
    assert "video_guide" not in s
    assert s["video_prompt_type"] == "I"


def test_embedder_stores_mp4_bytes_unchanged(tmp_path):
    (tmp_path / "refvideo").mkdir()
    data = b"\x00\x00\x00\x18ftypmp42 fake bytes"
    (tmp_path / "refvideo" / "m.mp4").write_bytes(data)
    images = {}
    path = b.jpg_embedder(tmp_path, images, base="/content")("refvideo/m.mp4")
    assert path == "/content/Wan2GP/inputs/refvideo__m.mp4"
    assert base64.b64decode(images["refvideo__m.mp4"][1]) == data


def test_settings_sha_changes_with_video_bytes(tmp_path):
    (tmp_path / "refvideo").mkdir()
    settings = {"SHOT-001": {"seed": 1, "video_guide": "/content/Wan2GP/inputs/refvideo__m.mp4"}}
    blob = base64.b64encode(json.dumps(settings).encode()).decode()
    script = f'for sid, settings in json.loads(base64.b64decode("{blob}")):\n    pass\n'
    rows = [{"id": "SHOT-001", "mode": "ref2va", "refvideo": "refvideo/m.mp4", "refs": []}]
    hashes = []
    for payload in (b"first video", b"second video"):
        (tmp_path / "refvideo" / "m.mp4").write_bytes(payload)
        manifest = {"shots": [{"id": "SHOT-001"}]}
        b.add_settings_sha(manifest, script, rows=rows, pack=tmp_path)
        hashes.append(manifest["shots"][0]["render_version"])
    assert hashes[0] != hashes[1]
    assert hashlib.sha256(b"first video").hexdigest() != hashlib.sha256(b"second video").hexdigest()
