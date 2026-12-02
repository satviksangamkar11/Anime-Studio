#!/usr/bin/env python3
"""Brahma voice remix previews (paid ElevenLabs call). Dry run by default.

  python remix_voice.py --voice brahma --lang en|hi --variant R1|R2 [--guidance 2] [--go]
Preview text = the Brahma lines of reels/reel3/lines_v5_meaning_kept.csv, units 006B,011,013B,015A,015B,
joined with one space (Hindi: every danda becomes '.'). --go: credit guard (>= 5000 characters left),
POST .../text-to-voice/<voice_id>/remix, 3 previews. Writes remix_tests/brahma/<lang>_<variant>_<n>.mp3,
previews.jsonl and credits.log. Never overwrites. After the clips: duration, trimmed speech, pauses, ratio to 14.9 s.
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

import tts_lines as tl

HERE = Path(__file__).resolve().parent
REGISTRY = HERE / "voices" / "voice_registry.json"
PROMPTS = HERE / "remix_prompts_brahma.json"
LINES = HERE / "reels" / "reel3" / "lines_v5_meaning_kept.csv"
OUT = HERE / "remix_tests" / "brahma"
API = "https://api.elevenlabs.io"
UNITS = ["006B", "011", "013B", "015A", "015B"]
WINDOWS_TOTAL = 14.9  # 3.5 + 3.3 + 2.5 + 3.0 + 2.6
TIMEOUT = 180
CREDIT_MIN = 5000


def brahma_text(lang: str) -> str:
    rows = {}
    with open(LINES, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if r["speaker"] == "Brahma" and r["lang"] == lang.upper():
                rows[r["unit"]] = r["line"]
    missing = [u for u in UNITS if u not in rows]
    if missing:
        raise SystemExit(f"units missing for Brahma {lang.upper()}: {missing}")
    text = " ".join(rows[u] for u in UNITS)
    if lang == "hi":
        text = text.replace("।", ".")
    if not 100 <= len(text) <= 1000:
        raise SystemExit(f"preview text length {len(text)} outside 100-1000")
    return text


def prompt_for(lang: str, variant: str) -> str:
    return json.loads(PROMPTS.read_text(encoding="utf-8"))[lang][variant]


def voice_id(lang: str) -> str | None:
    return json.loads(REGISTRY.read_text(encoding="utf-8"))["voices"]["brahma"][lang].get("voice_id")


def remix_post(key: str, vid: str, body: dict) -> dict:
    url = f"{API}/v1/text-to-voice/{vid}/remix?output_format=mp3_44100_128"
    for attempt in range(4):
        req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST",
                                     headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            if e.code == 409 and attempt < 3:
                print("HTTP 409: generation in progress, waiting 5 s and retrying")
                time.sleep(5)
                continue
            raise SystemExit(f"HTTP {e.code} (stopped): {detail}")
    raise SystemExit("HTTP 409 after 3 retries (stopped)")


def unique_path(d: Path, stem: str) -> Path:
    p = d / f"{stem}.mp3"
    k = 2
    while p.exists():
        p = d / f"{stem}_{k}.mp3"
        k += 1
    return p


def silence_intervals(duration: float, log: str) -> list[tuple[float, float]]:
    intervals, pending = [], None
    for kind, t in re.findall(r"silence_(start|end): (-?[\d.]+)", log):
        if kind == "start":
            pending = float(t)
        elif pending is not None:
            intervals.append((pending, float(t)))
            pending = None
    if pending is not None:
        intervals.append((pending, duration))
    return intervals


def measure(path: Path) -> dict:
    duration = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "default=nw=1:nk=1", str(path)],
                                    capture_output=True, text=True, check=True).stdout.strip())
    peak = float(re.search(r"max_volume: (-?[\d.]+) dB", tl._ffmpeg(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"])).group(1))
    log = tl._ffmpeg(["ffmpeg", "-hide_banner", "-i", str(path), "-af",
                      f"silencedetect=noise={peak - 40.0:.2f}dB:d=0.2", "-f", "null", "-"])
    pauses = sum(e - s for s, e in silence_intervals(duration, log))
    return {"duration_s": round(duration, 3), "trimmed_s": round(tl.trimmed_seconds(duration, log), 3),
            "pause_s": round(pauses, 3), "peak_db": peak}


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voice", default="brahma", choices=["brahma"])
    ap.add_argument("--lang", required=True, choices=["en", "hi"])
    ap.add_argument("--variant", required=True, choices=["R1", "R2"])
    ap.add_argument("--guidance", type=float, default=2)
    ap.add_argument("--go", action="store_true", help="make the paid calls (default: dry run)")
    a = ap.parse_args(argv)
    text = brahma_text(a.lang)
    prompt = prompt_for(a.lang, a.variant)
    vid = voice_id(a.lang)
    body = {"voice_description": prompt, "text": text, "guidance_scale": a.guidance}
    if not a.go:
        print(f"DRY RUN: nothing sent. remix {a.voice} {a.lang.upper()} {a.variant} guidance {a.guidance:g}")
        print(f"voice_id: {vid or 'NOT SET (save the voice first: save_voices.py --go)'}")
        print(f"prompt: {prompt}")
        print(f"units: {', '.join(UNITS)} (window total {WINDOWS_TOTAL} s)")
        print(f"text: {text}")
        print(f"text length: {len(text)} chars (100-1000)")
        print(f"endpoint: {API}/v1/text-to-voice/{vid or '<voice_id>'}/remix?output_format=mp3_44100_128")
        print("--go: credit check (>= 5000 characters left), then 3 previews to remix_tests/brahma/")
        return 0
    if not vid:
        raise SystemExit("save the voice first (save_voices.py --go): voice_id not set in the registry")
    key = tl.api_key()
    before, limit = tl.credits(key)
    if limit - before < CREDIT_MIN:
        raise SystemExit(f"ABORT: {limit - before} characters left, need {CREDIT_MIN}")
    resp = remix_post(key, vid, body)
    after, _ = tl.credits(key)
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().isoformat(timespec="seconds")
    for n, prev in enumerate(resp["previews"], 1):
        path = unique_path(OUT, f"{a.lang}_{a.variant}_{n}")
        path.write_bytes(base64.b64decode(prev["audio_base_64"]))
        row = {"time": stamp, "lang": a.lang, "variant": a.variant, "n": n,
               "generated_voice_id": prev["generated_voice_id"], "duration_secs": prev["duration_secs"],
               "file": str(path)}
        with (OUT / "previews.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        m = measure(path)
        print(f"{path.name}: duration {m['duration_s']} s, trimmed speech {m['trimmed_s']} s, "
              f"pauses {m['pause_s']} s, ratio {m['trimmed_s'] / WINDOWS_TOTAL:.3f} "
              f"(trimmed / {WINDOWS_TOTAL} s)")
    with (OUT / "credits.log").open("a", encoding="utf-8") as f:
        f.write(f"{stamp} lang={a.lang} variant={a.variant} before={before} after={after} delta={after - before}\n")
    print(f"credits: before {before}, after {after}, delta {after - before}")
    return 0


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
