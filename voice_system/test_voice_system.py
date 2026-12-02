import csv
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import calibrate  # noqa: E402
import wordmath  # noqa: E402

INPUT_CSV = Path("D:/aai work/anime_studio_merge/research/REEL3_LINES_WORD_MATHS_EN_HI.csv")
REGISTRY = HERE / "voices" / "voice_registry.json"
LINES = HERE / "reels" / "reel3" / "lines.csv"


def input_rows():
    if not INPUT_CSV.exists():
        pytest.skip("input CSV not present")
    with open(INPUT_CSV, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def registry():
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def test_tokenizer_matches_words_column():
    rows = input_rows()
    assert len(rows) == 44
    for r in rows:
        assert len(wordmath.tokenize(r["line"])) == int(r["words"]), r["unit"] + r["lang"]


def test_budgets_match_cap_and_comfort_columns():
    for r in input_rows():
        row = wordmath.analyse_line(r["unit"], r["speaker"], r["lang"], r["line"],
                                    float(r["window_s"]), {"voices": {}})
        assert row["max_words_at_cap"] == int(r["max_words_at_3.20"]), r["unit"] + r["lang"]
        assert row["max_words_at_comfort"] == int(r["max_words_at_3.00"]), r["unit"] + r["lang"]


def test_brahma_voice_budgets_match_frozen_column():
    reg = registry()
    checked = 0
    for r in input_rows():
        if r["speaker"] != "Brahma":
            continue
        row = wordmath.analyse_line(r["unit"], r["speaker"], r["lang"], r["line"],
                                    float(r["window_s"]), reg)
        assert row["max_words_for_voice"] == int(r["max_words_frozen_voice"]), r["unit"] + r["lang"]
        checked += 1
    assert checked == 10  # 5 Brahma units x EN/HI


def test_exit_code_over_cap_and_ok(tmp_path):
    def run(text, window):
        p = tmp_path / "lines.csv"
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["unit", "speaker", "lang", "line", "window_s"])
            w.writerow(["001", "Narrator", "EN", text, window])
        return subprocess.run([sys.executable, str(HERE / "wordmath.py"), "--lines", str(p),
                               "--registry", str(tmp_path / "none.json"),
                               "--out-dir", str(tmp_path / "out")],
                              capture_output=True, text=True).returncode

    assert run("one two three four five six seven eight nine ten", "1.0") == 1
    assert run("one two three", "2.0") == 0


def test_calibrate_synthetic_pace_within_10_percent(tmp_path):
    sr = 24000
    t = np.arange(int(1.0 * sr)) / sr
    tone = 0.3 * np.sin(2 * np.pi * 440 * t)
    gap = np.zeros(int(0.8 * sr))
    lead = np.zeros(int(0.5 * sr))
    sig = np.concatenate([lead, tone, gap, tone, gap, tone, lead])  # 3.0 s speech, 2.6 s silence
    wav = tmp_path / "synth.wav"
    sf.write(str(wav), sig, sr, subtype="PCM_16")
    text = "one two three four five six seven eight nine"  # 9 words over 3.0 s = 3.0 w/s
    res = calibrate.measure_clip(wav, len(calibrate.tokenize(text)))
    assert res["speech_s"] == pytest.approx(3.0, rel=0.1)
    assert res["net_words_per_s"] == pytest.approx(3.0, rel=0.1)


def test_registry_validates():
    reg = registry()
    assert reg["schema_version"] == 1
    assert set(reg["voices"]) >= {"narrator", "brahma", "yoganidra"}
    for voice, langs in reg["voices"].items():
        assert set(langs) >= {"en", "hi"}, voice
        for lang, e in langs.items():
            for key in ["voice_id", "source", "status", "model_id", "guidance",
                        "prompt_version", "prompt", "pace"]:
                assert key in e, (voice, lang, key)
            assert e["model_id"] == "eleven_v3"
            if e["pace"] is not None:
                for key in ["net_words_per_s", "n_clips", "measured_on", "note"]:
                    assert key in e["pace"], (voice, lang, key)


def test_reel3_report_over_lines(tmp_path):
    out = subprocess.run([sys.executable, str(HERE / "wordmath.py"), "--lines", str(LINES),
                          "--out-dir", str(tmp_path)], capture_output=True, text=True)
    assert out.returncode == 0
    with open(tmp_path / "reel3_word_maths.csv", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    over = {r["unit"] + " " + r["speaker"] + " " + r["lang"] for r in rows if r["verdict"].startswith("OVER")}
    assert over == {
        "006B Brahma EN", "006B Brahma HI", "011 Brahma HI",
        "013B Brahma HI", "015A Brahma HI", "015B Brahma HI",
    }
