"""Unit audio for H3: one 24 kHz mono wav per speaking unit, cut from the frozen RELOCK v4 tracks.

Run (plain python, no network; the faster-whisper models are already in the local HF cache):
  python make_unit_audio.py
Each wav is exactly render_frames/24 s long (render_frames * 1000 samples). Lines sit at the unit's
placement in the RELOCK timeline (clip_start - block new_start); silence elsewhere; the clips carry the 5 ms fades.
Files per language in unit_audio/<en|hi>/: 011, 013 (013B only), 013_full (013N+013B), 014, 016A,
015A (015AB line cut at the word boundary, 20 ms fade-out), 015AB_full (whole 015AB sentence). 015B has no audio.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
BK = HERE.parent / "blender_kit"
sys.path[:0] = [str(HERE), str(BK)]
import audio_utils as au  # noqa: E402
import build_voice_track as bvt  # noqa: E402
import gen_units as gu  # noqa: E402

SR = 24000
OUT = HERE / "unit_audio"
FADE_CUT_S = 0.020
ASR_MODEL = {"en": "small.en", "hi": "small"}
CUT_WORDS = {"en": ("him", "so"), "hi": ("कीजिए", "ताकि")}
_models = {}


def load_units():
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (BK / "units_v2").glob("*.json")}


def place(buf, x, offset_s):
    i = int(round(offset_s * SR))
    n = min(len(x), len(buf) - i)
    if n < len(x):
        print(f"WARNING: clip truncated by {len(x) - max(n, 0)} samples at {offset_s:.3f} s")
    if n > 0:
        buf[i:i + n] += x[:n]


def norm(w):
    """Drop Devanagari vowel signs and virama: whisper spells 'कीजिए' / 'ताकि' as 'कीजीए' / 'ताके'."""
    return "".join(c for c in w if not ("ऺ" <= c <= "ॏ"))


def word_cut(raw, lang):
    """Raw-file seconds at the gap between the two CUT_WORDS (midpoint of 'him' end and 'so' start)."""
    if lang not in _models:
        from faster_whisper import WhisperModel
        _models[lang] = WhisperModel(ASR_MODEL[lang], device="cpu", compute_type="int8", local_files_only=True)
    segs, _ = _models[lang].transcribe(str(raw), language=lang, word_timestamps=True, beam_size=5)
    words = [(w.word.strip().strip(".,!?।").lower(), w.start, w.end) for s in segs for w in (s.words or [])]
    a, b = (CUT_WORDS[lang][0].lower(), CUT_WORDS[lang][1].lower())
    hits = [i for i in range(len(words) - 1) if norm(words[i][0]) == norm(a) and norm(words[i + 1][0]) == norm(b)]
    if not hits:
        raise SystemExit(f"{raw.name}: word pair {a}|{b} not found in {words}")
    if len(hits) > 1:
        print(f"WARNING: {raw.name}: {len(hits)} matches for {a}|{b}, using the first")
    i = hits[0]
    return (words[i][2] + words[i + 1][1]) / 2


def out_wav(path, frames, pieces):
    buf = np.zeros(frames * (SR // 24), dtype=np.float32)
    for x, off in pieces:
        place(buf, x, off)
    sf.write(path, buf, SR, subtype="PCM_16")


def build_lang(lang, units, rows):
    rel = gu.relock_entries(lang)
    d = OUT / lang
    d.mkdir(parents=True, exist_ok=True)

    def clips(label, only=None):
        r = rel[label]
        bs = r["new_start"]
        out = []
        for p in r["placed"]:
            if only is None or p["unit"] == only:
                out.append((p, bvt.clip_info(Path(p["file"]))["x"], p["clip_start"] - bs))
        return out, bs

    def row(name, uid, frames, a, b, rule):
        rows.append({"file": f"unit_audio\\{lang}\\{name}", "lang": lang, "unit": uid,
                     "length_s": round(frames / 24, 6), "speech_start_s": round(a, 3),
                     "speech_end_s": round(b, 3), "rule": rule})

    def win(uid):
        w = units[uid]["audio_window_s"][lang]
        return w[0][0], w[-1][1]

    for uid in ("011", "014", "016A"):
        cl, _ = clips(uid)
        frames = units[uid]["render_frames"]
        out_wav(d / f"{uid}.wav", frames, [(x, o) for _, x, o in cl])
        row(f"{uid}.wav", uid, frames, *win(uid), "single line at its RELOCK placement; silence elsewhere")

    frames = units["013"]["render_frames"]
    cl_b, _ = clips("013", only="013B")
    cl_all, _ = clips("013")
    out_wav(d / "013.wav", frames, [(x, o) for _, x, o in cl_b])  # 013N muted: conditioning copy
    out_wav(d / "013_full.wav", frames, [(x, o) for _, x, o in cl_all])
    nar = units["013"]["narrator_window_s"][lang]
    row("013.wav", "013", frames, *win("013"), "013B only at its window; 013N zeroed (conditioning copy)")
    row("013_full.wav", "013", frames, nar[0][0], win("013")[1],
        "013N + 013B at their RELOCK windows (post mix)")

    cl, bs = clips("015AB")
    p, x, o = cl[0]
    raw = Path(p["file"])
    seg = gu.clip_seg(raw)
    cut_raw = word_cut(raw, lang)
    idx = int(round((cut_raw - seg) * SR))
    xa = x[:idx].copy()
    n = int(round(FADE_CUT_S * SR))
    xa[-n:] *= np.linspace(1.0, 0.0, n, dtype=np.float32)
    fa = units["015A"]["render_frames"]
    out_wav(d / "015A.wav", fa, [(xa, o)])
    cut_block = o + (cut_raw - seg)
    row("015A.wav", "015A", fa, p["speech_start"] - bs, cut_block,
        f"015AB take cut at word boundary {CUT_WORDS[lang][0]}|{CUT_WORDS[lang][1]} (faster-whisper), 20 ms fade-out")

    fab = units["015A"]["render_frames"] + units["015B"]["render_frames"]
    out_wav(d / "015AB_full.wav", fab, [(x, o)])
    row("015AB_full.wav", "015AB", fab, p["speech_start"] - bs, p["speech_end"] - bs,
        "whole 015AB sentence (015A + 015B lines) at 015A start; post mix only")


def write_reports(rows):
    with open(OUT / "unit_audio_report.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["file", "lang", "unit", "length_s", "speech_start_s",
                                          "speech_end_s", "rule"])
        w.writeheader()
        w.writerows(rows)
    lines = ["# Unit audio (H3)", "", "Source: frozen RELOCK v4 tracks; unit placement from the timeline JSON "
             "(new_start); windows from units_v2. Wavs: 24 kHz mono PCM_16, length = render_frames/24 s.",
             "", "| file | lang | length s | speech start s | speech end s | rule |", "|---|---|---|---|---|---|"]
    lines += [f"| {r['file']} | {r['lang']} | {r['length_s']} | {r['speech_start_s']} | {r['speech_end_s']} | "
              f"{r['rule']} |" for r in rows]
    lines += ["", "015B has no audio (silent listener). Units are 011, 013, 014, 015A, 016A; "
              "015AB_full and 013_full are for the post mix."]
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    units = load_units()
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for lang in ("en", "hi"):
        build_lang(lang, units, rows)
    write_reports(rows)
    for r in rows:
        print(r["file"], r["length_s"], r["speech_start_s"], r["speech_end_s"])


if __name__ == "__main__":
    main()
