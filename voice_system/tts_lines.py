#!/usr/bin/env python3
"""Synthesize Reel 3 lines with a saved voice, measure each clip, write a fit report.

Dry run by default: prints the prepared text, the planned clips and the planned characters (no network).
  python tts_lines.py --voice brahma|yoganidra --lang en|hi --units 015A,015A_fix --speeds 1.0,1.15
                      [--takes N] [--model MODEL_ID] [--lines-csv PATH] [--extra-csv PATH] [--go]
--go: credit guard (planned <= 3000 characters, >= 5000 left), one TTS call per clip and take, then per clip:
ffprobe duration and ffmpeg silencedetect (threshold = clip peak dB - 40 dB, min pause 0.2 s;
leading and trailing silence trimmed, interior pauses kept).
Output: audio_tests/<voice>/<lang>/ for eleven_v3, audio_tests_<model>/<voice>/<lang>/ for any other model.
Reports: <voice>_<lang>_report.md/.csv (other models: <voice>_<lang>_<model>_report.md/.csv) with a summary of
mean trimmed seconds per unit and speed, and the mean ratio of trimmed seconds versus speed 1.0.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

import wordmath

HERE = Path(__file__).resolve().parent
REGISTRY = HERE / "voices" / "voice_registry.json"
LINES_CSV = HERE / "reels" / "reel3" / "lines_v2_owner_final.csv"
EXTRA_CSV = HERE / "reels" / "reel3" / "lines_v2_hi_fix_candidates.csv"
OUT = HERE / "audio_tests"
SECRETS = Path("D:/aai work/secrets/elevenlabs")
API = "https://api.elevenlabs.io"
TIMEOUT = 180
PLAN_MAX = 3000
CREDIT_MIN = 5000
VOICES = ("narrator", "brahma", "yoganidra")
DEFAULT_MODEL = "eleven_v3"
BASE_SPEED = "1.0"
FIELDS = ["unit", "speed", "take", "model", "words", "window_s", "duration_s", "trimmed_s", "net_wps",
          "fit", "speed_supported", "file"]


def api_key() -> str:
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not k and SECRETS.is_dir():
        for p in sorted(SECRETS.iterdir()):
            if p.is_file():
                k = p.read_text(encoding="utf-8", errors="ignore").strip()
                break
    if len(k) < 16:
        raise SystemExit("NOT_RUN: no ElevenLabs key (set ELEVENLABS_API_KEY or put one file in the secrets folder)")
    return k


def out_root(model: str) -> Path:
    """Folder that holds <voice>/<lang>/ for a model. The default model keeps audio_tests unchanged."""
    return OUT if model == DEFAULT_MODEL else OUT.parent / f"audio_tests_{model}"


def report_stem(voice: str, lang: str, model: str) -> str:
    return f"{voice}_{lang}_report" if model == DEFAULT_MODEL else f"{voice}_{lang}_{model}_report"


def prep_text(lang: str, text: str) -> str:
    """Hindi only: '। ' -> '. ' and a trailing '।' -> '.'. Everything else unchanged."""
    if lang != "hi":
        return text
    t = text.replace("। ", ". ")
    s = t.rstrip()
    if s.endswith("।"):
        t = s[:-1] + "." + t[len(s):]
    return t


def find_line(unit: str, voice: str, lang: str, lines_csv: Path, extra_csv: Path) -> dict:
    src = extra_csv if unit.endswith("_fix") else lines_csv
    with open(src, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row["unit"] == unit and row["speaker"] == voice.capitalize() and row["lang"] == lang.upper():
                return row
    raise SystemExit(f"unit {unit} for {voice} {lang} not found in {src.name}")


def registry_voice_id(voice: str, lang: str) -> str | None:
    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return reg["voices"][voice][lang].get("voice_id")


def unique_path(d: Path, stem: str) -> Path:
    p = d / f"{stem}.mp3"
    k = 2
    while p.exists():
        p = d / f"{stem}_{k}.mp3"
        k += 1
    return p


def tts_post(key: str, voice_id: str, body: dict) -> bytes:
    req = urllib.request.Request(f"{API}/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read()


def tts(key: str, voice_id: str, text: str, speed: float, model: str = DEFAULT_MODEL) -> tuple[bytes, bool]:
    """Returns (mp3 bytes, speed_supported). A 400/422 that mentions speed is retried once without speed."""
    settings = {"stability": 0.5, "similarity_boost": 0.75, "style": 0, "use_speaker_boost": True}
    body = {"text": text, "model_id": model, "voice_settings": {**settings, "speed": speed}}
    try:
        return tts_post(key, voice_id, body), True
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        if e.code in (400, 422) and "speed" in detail.lower():
            print(f"  speed {speed} rejected by the API; retrying once without speed")
            body["voice_settings"] = settings
            return tts_post(key, voice_id, body), False
        raise SystemExit(f"HTTP {e.code} (stopped): {detail}")


def get_json(url: str, key: str) -> dict:
    req = urllib.request.Request(url, headers={"xi-api-key": key})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read())


def credits(key: str) -> tuple[int, int]:
    d = get_json(f"{API}/v1/user/subscription", key)
    return int(d["character_count"]), int(d["character_limit"])


def trimmed_seconds(duration: float, silencedetect_log: str) -> float:
    """Speech seconds = duration minus leading and trailing silence. Interior pauses are kept."""
    intervals, pending = [], None
    for kind, t in re.findall(r"silence_(start|end): (-?[\d.]+)", silencedetect_log):
        if kind == "start":
            pending = float(t)
        elif pending is not None:
            intervals.append((pending, float(t)))
            pending = None
    if pending is not None:
        intervals.append((pending, duration))
    lead_end, trail_start = 0.0, duration
    for s, e in intervals:
        if s <= 0.01:
            lead_end = max(lead_end, e)
        if e >= duration - 0.01:
            trail_start = min(trail_start, s)
    return max(0.0, trail_start - lead_end)


def _ffmpeg(args: list[str]) -> str:
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stderr


def measure_clip(path: Path) -> dict:
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", str(path)],
                         capture_output=True, text=True, check=True).stdout.strip()
    duration = float(dur)
    peak = float(re.search(r"max_volume: (-?[\d.]+) dB", _ffmpeg(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"])).group(1))
    thr = peak - 40.0
    log = _ffmpeg(["ffmpeg", "-hide_banner", "-i", str(path), "-af",
                   f"silencedetect=noise={thr:.2f}dB:d=0.2", "-f", "null", "-"])
    trimmed = trimmed_seconds(duration, log)
    return {"duration_s": round(duration, 3), "trimmed_s": round(trimmed, 3), "peak_db": peak}


def plan(voice: str, lang: str, units: list[str], speeds: list[str], lines_csv: Path, extra_csv: Path,
         model: str = DEFAULT_MODEL):
    """Returns [(row, speed, prepared_text, folder)] per unit and speed (no file written)."""
    clips = []
    d = out_root(model) / voice / lang
    for unit in units:
        row = find_line(unit, voice, lang, lines_csv, extra_csv)
        text = prep_text(lang, row["line"])
        for sp in speeds:
            clips.append((row, sp, text, d))
    return clips


def clip_stem(unit: str, speed: str, take: int, takes: int) -> str:
    return f"{unit}_s{speed}" + (f"_t{take}" if takes > 1 else "")


def summarize(rows: list[dict]) -> tuple[list[dict], dict]:
    """Per (unit, speed): mean trimmed seconds over takes. Per speed: mean over units of
    mean_trimmed(speed) / mean_trimmed(speed 1.0). Returns (per-unit rows, {speed: (ratio, units)})."""
    groups: dict = {}
    for r in rows:
        groups.setdefault((r["unit"], r["speed"]), []).append(float(r["trimmed_s"]))
    means = {k: sum(v) / len(v) for k, v in groups.items()}
    per_unit = [{"unit": u, "speed": s, "takes": len(groups[(u, s)]), "mean_trimmed_s": round(m, 3),
                 "ratio_vs_base": (round(m / means[(u, BASE_SPEED)], 3)
                                   if (u, BASE_SPEED) in means and means[(u, BASE_SPEED)] > 0 else None)}
                for (u, s), m in sorted(means.items())]
    per_speed: dict = {}
    for item in per_unit:
        if item["speed"] != BASE_SPEED and item["ratio_vs_base"] is not None:
            per_speed.setdefault(item["speed"], []).append(item["ratio_vs_base"])
    summary = {s: (round(sum(v) / len(v), 3), len(v)) for s, v in per_speed.items()}
    return per_unit, summary


def write_report(voice: str, lang: str, rows: list[dict], model: str = DEFAULT_MODEL) -> dict:
    """Merge with rows from earlier runs (keyed by file) and rewrite the .csv and .md. Returns the summary."""
    base = out_root(model)
    stem = report_stem(voice, lang, model)
    csv_path = base / f"{stem}.csv"
    old = []
    if csv_path.exists():
        with open(csv_path, encoding="utf-8", newline="") as f:
            old = [r for r in csv.DictReader(f) if r["file"] not in {x["file"] for x in rows}]
    allrows = old + rows
    base.mkdir(parents=True, exist_ok=True)
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(allrows)
    per_unit, per_speed = summarize(allrows)
    lines = [f"# {voice} {lang.upper()} line fit report (model {model})", "",
             "Speech seconds: duration minus leading/trailing silence (silencedetect, peak minus 40 dB, 0.2 s pause).",
             "fit = trimmed_s <= window_s. net_wps = words / trimmed_s.", "",
             "| unit | speed | take | model | words | window_s | duration_s | trimmed_s | net_wps | fit | "
             "speed_supported | file |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in allrows:
        lines.append(f"| {r['unit']} | {r['speed']} | {r.get('take', '')} | {r.get('model', model)} | {r['words']} | "
                     f"{r['window_s']} | {r['duration_s']} | {r['trimmed_s']} | {r['net_wps']} | {r['fit']} | "
                     f"{r['speed_supported']} | {r['file']} |")
    lines += ["", "## Mean trimmed seconds per unit and speed", "",
              "| unit | speed | takes | mean_trimmed_s | ratio vs 1.0 |", "|---|---|---|---|---|"]
    for p in per_unit:
        lines.append(f"| {p['unit']} | {p['speed']} | {p['takes']} | {p['mean_trimmed_s']} | "
                     f"{'' if p['ratio_vs_base'] is None else p['ratio_vs_base']} |")
    lines += ["", "## Mean ratio of trimmed seconds versus speed 1.0", ""]
    for sp, (ratio, n) in sorted(per_speed.items()):
        lines.append(f"- speed {sp}: mean ratio {ratio} over {n} unit(s)")
    (base / f"{stem}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return per_speed


def main(argv: list | None = None, lines_csv: Path = LINES_CSV, extra_csv: Path = EXTRA_CSV) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voice", required=True, choices=VOICES)
    ap.add_argument("--lang", required=True, choices=["en", "hi"])
    ap.add_argument("--units", required=True, help="comma list, e.g. 015A,015A_fix,015B")
    ap.add_argument("--speeds", default="1.0,1.15")
    ap.add_argument("--takes", type=int, default=1, help="takes per unit and speed; each take is one API call")
    ap.add_argument("--model", default=DEFAULT_MODEL, help="ElevenLabs model id (default eleven_v3)")
    ap.add_argument("--lines-csv", type=Path, default=lines_csv)
    ap.add_argument("--extra-csv", type=Path, default=extra_csv)
    ap.add_argument("--go", action="store_true", help="make the paid calls (default: dry run)")
    a = ap.parse_args(argv)
    if a.takes < 1:
        ap.error("--takes must be 1 or more")
    units = [u.strip() for u in a.units.split(",") if u.strip()]
    speeds = [s.strip() for s in a.speeds.split(",") if s.strip()]
    clips = plan(a.voice, a.lang, units, speeds, a.lines_csv, a.extra_csv, a.model)
    planned = sum(len(c[2]) for c in clips) * a.takes
    vid = registry_voice_id(a.voice, a.lang)
    if not a.go:
        print(f"DRY RUN: nothing sent. voice {a.voice} {a.lang.upper()}; model {a.model}; takes {a.takes}; "
              f"voice_id: {vid or 'NOT SET (save the voice first: save_voices.py --go)'}")
        for row, sp, text, d in clips:
            if sp == speeds[0]:
                print(f"unit {row['unit']}  {row['speaker']} {row['lang']}  window {row['window_s']} s")
                print(f"  before: {row['line']}")
                print(f"  after:  {text}")
            names = [clip_stem(row["unit"], sp, k, a.takes) + ".mp3" for k in range(1, a.takes + 1)]
            print(f"  speed {sp} -> {d.relative_to(HERE)}\\{names[0]}"
                  + (f" .. {names[-1]}" if a.takes > 1 else "") + f" ({len(text)} chars)")
        print(f"planned characters: {planned} (= text x speeds x takes; limit {PLAN_MAX}); "
              f"--go needs >= {CREDIT_MIN} left on the account")
        return 0
    if planned > PLAN_MAX:
        raise SystemExit(f"ABORT: planned {planned} characters > {PLAN_MAX}")
    if not vid:
        raise SystemExit("save the voice first (save_voices.py --go): voice_id not set in the registry")
    key = api_key()
    before, limit = credits(key)
    if limit - before < CREDIT_MIN:
        raise SystemExit(f"ABORT: {limit - before} characters left, need {CREDIT_MIN}")
    base = out_root(a.model)
    for row, sp, text, d in clips:
        words = len(wordmath.tokenize(text))
        for k in range(1, a.takes + 1):
            d.mkdir(parents=True, exist_ok=True)
            path = unique_path(d, clip_stem(row["unit"], sp, k, a.takes))
            audio, supported = tts(key, vid, text, float(sp), a.model)
            path.write_bytes(audio)
            m = measure_clip(path)
            net = round(words / m["trimmed_s"], 2) if m["trimmed_s"] > 0 else None
            fit = m["trimmed_s"] <= float(row["window_s"]) + 1e-9
            rec = {"unit": row["unit"], "speed": sp, "take": k, "model": a.model, "words": words,
                   "window_s": row["window_s"], "duration_s": m["duration_s"], "trimmed_s": m["trimmed_s"],
                   "net_wps": net, "fit": fit, "speed_supported": supported,
                   "file": str(path.relative_to(HERE))}
            print(f"{path.name}: duration {m['duration_s']} s, trimmed {m['trimmed_s']} s, "
                  f"net {net} w/s, window {row['window_s']} s, fit {fit}, speed_supported {supported}")
            per_speed = write_report(a.voice, a.lang, [rec], a.model)
    after, _ = credits(key)
    line = f"voice={a.voice} lang={a.lang} model={a.model} before={before} after={after} delta={after - before}"
    base.mkdir(parents=True, exist_ok=True)
    with open(base / "credits.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"credits: before {before}, after {after}, delta {after - before}")
    for sp, (ratio, n) in sorted(per_speed.items()):
        print(f"mean ratio of trimmed seconds, speed {sp} vs {BASE_SPEED}: {ratio} over {n} unit(s)")
    return 0


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
