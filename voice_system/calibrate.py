#!/usr/bin/env python3
"""Measure a voice's net speech pace from its clips (no network).

net words/s = words in the given text / speech seconds, where speech seconds =
clip duration minus silences found by ffmpeg silencedetect (noise -38 dB, 0.25 s).

Usage:
  python calibrate.py --voice brahma --lang en --clips <folder or files> --text "<exact text>" [--write]
  python calibrate.py --voice brahma --lang en --clips <files> --text-file f.txt [--write]
"""
import argparse
import json
import re
import statistics
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from wordmath import tokenize  # noqa: E402

DEFAULT_REGISTRY = HERE / "voices" / "voice_registry.json"
AUDIO_EXT = {".mp3", ".wav"}


def clip_duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def silence_total(path, duration):
    """Total silence seconds per ffmpeg silencedetect (noise -38 dB, min 0.25 s)."""
    err = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
         "-af", "silencedetect=noise=-38dB:d=0.25", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    ends = [float(m) for m in re.findall(r"silence_duration: ([\d.]+)", err)]
    starts = [float(m) for m in re.findall(r"silence_start: (-?[\d.]+)", err)]
    total = sum(ends)
    # a silence still open at end of file has a start but no end line
    if len(starts) > len(ends):
        total += max(0.0, duration - starts[-1])
    return total


def measure_clip(path, words):
    dur = clip_duration(path)
    sil = silence_total(path, dur)
    speech = dur - sil
    pace = words / speech if speech > 0 else None
    return {"file": str(path), "duration_s": round(dur, 3), "silence_s": round(sil, 3),
            "speech_s": round(speech, 3), "words": words,
            "net_words_per_s": None if pace is None else round(pace, 3)}


def expand_clips(items):
    files = []
    for it in items:
        p = Path(it)
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix.lower() in AUDIO_EXT)
        else:
            files.append(p)
    return files


def update_registry(path, voice, lang, median, n, note):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    entry = data["voices"][voice][lang]
    entry["pace"] = {"net_words_per_s": round(median, 3), "n_clips": n,
                     "measured_on": date.today().isoformat(), "note": note}
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voice", required=True)
    ap.add_argument("--lang", required=True)
    ap.add_argument("--clips", nargs="+", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--text")
    g.add_argument("--text-file")
    ap.add_argument("--registry", default=str(DEFAULT_REGISTRY))
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)

    text = a.text if a.text is not None else Path(a.text_file).read_text(encoding="utf-8-sig")
    words = len(tokenize(text))
    files = expand_clips(a.clips)
    if not files:
        print("no audio clips found", file=sys.stderr)
        return 2

    results = [measure_clip(f, words) for f in files]
    print(f"{'file':60} {'dur':>7} {'sil':>7} {'speech':>7} {'words':>5} {'w/s':>6}")
    for r in results:
        pace = "n/a" if r["net_words_per_s"] is None else f"{r['net_words_per_s']:.3f}"
        print(f"{Path(r['file']).name:60} {r['duration_s']:7.2f} {r['silence_s']:7.2f} "
              f"{r['speech_s']:7.2f} {r['words']:5d} {pace:>6}")
    paces = [r["net_words_per_s"] for r in results if r["net_words_per_s"] is not None]
    if not paces:
        print("no usable clips")
        return 2
    median = statistics.median(paces)
    print(f"median net words/s = {median:.3f} over {len(paces)} clip(s)")

    if a.write:
        note = "median of speech-only net pace (silencedetect -38 dB, 0.25 s)"
        update_registry(a.registry, a.voice, a.lang, median, len(paces), note)
        print(f"registry updated: {a.voice} {a.lang}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
