"""Audio modes for Ref2VA rows (none, AS, KS, A, K): settings, refusals, wav embed, KS mux length, audio prompt check.
Offline: local ffmpeg/ffprobe and files only."""
import base64
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_h3_batch as bh  # noqa: E402
import build_reel3_pilot as bp  # noqa: E402
import h3_director as hd  # noqa: E402

CLIP = bp.CLIPS_V2 / "016A.mp4"


def shot(**kw):
    s = {"id": "SHOT-016A", "mode": "ref2va", "route": "sing8", "render_frames": 124, "refs": ["refs/a.png"],
         "subjects": ["<Subject 1> is x in <Picture 1>"], "prompt_override": "Video 1 Picture 1 Sound effects only: x",
         "seed": 1, "refvideo": "refvideo/016A.mp4"}
    s.update(kw)
    return s


def ident(p):
    return f"/content/Wan2GP/inputs/{p.replace('/', '__')}"


@pytest.mark.parametrize("mode, apt", [("none", ""), ("AS", "AS"), ("A", "A"), ("K", "K"), ("KS", "KS")])
def test_settings_per_mode(mode, apt):
    extra = {"audio_mode": mode}
    if mode in ("AS", "A"):
        extra["audio_guide"] = "audio/013.wav"
    if mode == "none":
        extra["refvideo"] = None   # none with no clip: the audio rule alone is under test
    if mode in ("K", "KS"):
        extra["refvideo"] = "refvideo/013_ks.mp4"
    s = hd.settings_for(shot(**extra), to_path=ident)
    assert s["audio_prompt_type"] == apt
    if mode in ("AS", "A"):
        assert s["audio_guide"] == "/content/Wan2GP/inputs/audio__013.wav"
    else:
        assert "audio_guide" not in s
    if mode in ("K", "KS"):
        assert s["video_guide"] == "/content/Wan2GP/inputs/refvideo__013_ks.mp4"
        assert s["video_prompt_type"] == "IV-U"


def test_refusals_for_bad_audio_rows():
    with pytest.raises(ValueError, match="needs audio_guide"):
        hd.settings_for(shot(audio_mode="AS", refvideo=None))
    with pytest.raises(ValueError, match="needs audio_guide"):
        hd.settings_for(shot(audio_mode="A", audio_guide="audio/x.mp3"))
    with pytest.raises(ValueError, match="needs a refvideo"):
        hd.settings_for(shot(audio_mode="KS", refvideo=None))
    with pytest.raises(ValueError, match="never with KS"):
        hd.settings_for(shot(audio_mode="KS", refvideo="refvideo/x_ks.mp4", audio_guide="audio/x.wav"))
    with pytest.raises(ValueError, match="needs audio_mode AS or A"):
        hd.settings_for(shot(audio_guide="audio/x.wav"))
    with pytest.raises(ValueError, match="audio_mode must be one of"):
        hd.settings_for(shot(audio_mode="XS"))
    with pytest.raises(ValueError, match="Ref2VA choice"):
        hd.settings_for(shot(mode="fl2va", route="pika6", audio_mode="AS", audio_guide="audio/x.wav", refs=[], subjects=[],
                             refvideo=None, start="keyframes/a.png"))


def make_mp4(path, with_audio, seconds=5.0):
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x112:r=24", "-t", str(seconds)]
    if with_audio:
        cmd += ["-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000", "-shortest", "-c:a", "aac"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", str(path)]
    subprocess.run(cmd, check=True)
    return path


def test_check_refvideo_audio_rules(tmp_path):
    make_mp4(tmp_path / "silent.mp4", with_audio=False)
    make_mp4(tmp_path / "talk.mp4", with_audio=True)
    assert bh.check_refvideo(tmp_path, "silent.mp4") == "silent.mp4"
    assert bh.check_refvideo(tmp_path, "talk.mp4", audio_mode="KS") == "talk.mp4"
    with pytest.raises(ValueError, match="has an audio stream"):
        bh.check_refvideo(tmp_path, "talk.mp4")           # none: audio-bearing clip refused
    with pytest.raises(ValueError, match="has an audio stream"):
        bh.check_refvideo(tmp_path, "talk.mp4", audio_mode="AS")
    with pytest.raises(ValueError, match="no audio stream"):
        bh.check_refvideo(tmp_path, "silent.mp4", audio_mode="KS")   # KS: video-only clip refused


def test_wav_embed_round_trip(tmp_path):
    wav = tmp_path / "audio" / "013.wav"
    wav.parent.mkdir()
    sf.write(wav, np.linspace(-0.5, 0.5, 2400, dtype=np.float32), 24000, subtype="PCM_16")
    images = {}
    path = bh.jpg_embedder(tmp_path, images, "/content")("audio/013.wav")
    assert path == "/content/Wan2GP/inputs/audio__013.wav"
    rel, b64 = images["audio__013.wav"]
    assert rel == "audio/013.wav" and base64.b64decode(b64) == wav.read_bytes()


def test_ks_mux_length_checked(tmp_path, monkeypatch):
    good = tmp_path / "good.wav"
    sf.write(good, np.zeros(124 * 1000, dtype=np.float32), 24000, subtype="PCM_16")
    out = bp.mux_ks("016A", good, tmp_path, 124)
    d = bp.stream_seconds(out)
    assert {"video", "audio"} <= set(d)
    assert abs(d["video"] - 124 / 24) <= 1 / 24 and abs(d["audio"] - 124 / 24) <= 1 / 24
    bad = tmp_path / "bad.wav"
    sf.write(bad, np.zeros(120 * 1000, dtype=np.float32), 24000, subtype="PCM_16")
    with pytest.raises(ValueError, match="samples"):
        bp.mux_ks("016A", bad, tmp_path, 124)


def test_audio_prompt_rules():
    good = (bp.FIXED / "prompts" / "013_audio.txt").read_text(encoding="utf-8")
    assert bp.check_audio_prompt(good) == []
    assert any("quotes" in f or "dialogue" in f for f in bp.check_audio_prompt(good + ' He says "hello".'))
    assert any("<Audio" in f for f in bp.check_audio_prompt(good + " <Audio 1>"))
    assert any("line break" in f for f in bp.check_audio_prompt(good + "\n"))
    assert any("language" in f for f in bp.check_audio_prompt(good + " in Hindi"))
    assert any("lip" in f for f in bp.check_audio_prompt("a calm goddess gazes down"))
    assert any("soundscape" in f for f in bp.check_audio_prompt(good.replace("Soft natural ambience only.", "Quiet bells.")))
    preset = (bp.FIXED / "prompts" / "014_audio_presetsound.txt").read_text(encoding="utf-8")
    assert bp.check_audio_prompt(preset, preset_sound=True) == []
    assert any("soundscape" in f for f in bp.check_audio_prompt(preset))   # the preset sound is only for the A/B row
    assert any("outside" in f for f in bp.check_audio_prompt(good + " A soundtrack swells."))
    assert any("provided audio" in f for f in bp.check_audio_prompt(good + " provided audio plays."))


def test_c7_sheet_clause_rules():
    t = "subject_definitions: <Subject 1> is X from <Picture 1>" + bp.SHEET_CLAUSE + "; <Subject 2> is Y from <Picture 2>."
    assert bp.check_c7(t, ["SHEET_A.png", "ENV_B.png"]) == []
    assert any("lacks" in f for f in bp.check_c7(t.replace(bp.SHEET_CLAUSE, ""), ["SHEET_A.png"]))
    assert any("crop" in f for f in bp.check_c7(t, ["CROP_A.png"]))
    assert bp.prompt_for_images(t, ["CROP_A.png", "ENV_B.png"]).count(bp.SHEET_CLAUSE) == 0
