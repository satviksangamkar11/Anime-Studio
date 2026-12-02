"""Checks for unit_audio: exact cut lengths (render_frames/24 s) and the 013 narrator mute. No network."""
import json
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

HERE = Path(__file__).resolve().parent
UNITS = HERE.parent / "blender_kit" / "units_v2"
AUDIO = HERE / "unit_audio"
FILES = {"en": ["011", "013", "013_full", "014", "015A", "015AB_full", "016A"],
         "hi": ["011", "013", "013_full", "014", "015A", "015AB_full", "016A"]}
RENDER = {"011": 124, "013": 141, "013_full": 141, "014": 141, "015A": 107, "015AB_full": 214, "016A": 124}


def load(lang, name):
    data, sr = sf.read(AUDIO / lang / f"{name}.wav", dtype="float32")
    assert sr == 24000
    return data


@pytest.mark.parametrize("lang", ["en", "hi"])
@pytest.mark.parametrize("name", FILES["en"])
def test_length_is_render_frames_over_24(lang, name):
    info = sf.info(AUDIO / lang / f"{name}.wav")
    assert info.channels == 1 and info.samplerate == 24000
    assert info.frames == RENDER[name] * 1000  # 24000 / 24 = 1000 samples per frame
    assert info.frames / 24000 == pytest.approx(RENDER[name] / 24)


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_015B_has_no_audio(lang):
    assert not (AUDIO / lang / "015B.wav").exists()


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_013_mutes_narrator_beat(lang):
    u = json.loads((UNITS / "013.json").read_text(encoding="utf-8"))
    (a, b), = u["narrator_window_s"][lang]  # 013N
    lo, hi = int(a * 24000), int(b * 24000)
    muted = load(lang, "013")
    full = load(lang, "013_full")
    assert np.all(muted[lo:hi] == 0), "013.wav must carry no narrator beat"
    assert np.abs(full[lo:hi]).max() > 0, "013_full.wav must carry the narrator beat"
    (c, d), = u["audio_window_s"][lang]  # 013B, Brahma
    assert np.abs(muted[int(c * 24000):int(d * 24000)]).max() > 0
