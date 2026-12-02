#!/usr/bin/env python3
"""Word-maths for timed voice lines.

A line fits a window when words <= window * rate. Rates: the project cap (3.20 w/s),
a comfort rate (3.00 w/s) and, when the registry has a measured pace for the
speaker's voice in that language, window * voice_pace * safety.

Usage:
  python wordmath.py --lines reels/reel3/lines.csv [--reel NAME] [--out-dir DIR]
Exit code 1 if any line is over the cap.
"""
import argparse
import csv
import math
import re
import statistics
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_REGISTRY = HERE / "voices" / "voice_registry.json"
DEFAULT_OUT = HERE / "reports"
EPS = 1e-9


def tokenize(text):
    """Word count rule shared with calibrate.py. Do not change without updating the tests."""
    t = text
    t = t.replace('—', ' ').replace('–', ' ').replace('...', ' ').replace('…', ' ')
    return [w for w in t.split() if re.search(r'\w', w)]


def floor_budget(window, rate):
    return math.floor(window * rate + EPS)


def load_registry(path):
    import json
    p = Path(path)
    if not p.exists():
        return {"voices": {}}
    return json.loads(p.read_text(encoding="utf-8"))


def voice_pace(registry, speaker, lang):
    """Measured net words/s for (speaker, lang), or None."""
    v = registry.get("voices", {}).get(speaker.strip().lower(), {})
    e = v.get(lang.strip().lower(), {})
    pace = e.get("pace") or {}
    return pace.get("net_words_per_s")


def analyse_line(unit, speaker, lang, line, window, registry, cap=3.20, comfort=3.00, safety=0.95):
    words = len(tokenize(line))
    req = words / window
    max_cap = floor_budget(window, cap)
    max_comfort = floor_budget(window, comfort)
    pace = voice_pace(registry, speaker, lang)
    row = {
        "unit": unit, "speaker": speaker, "lang": lang.upper(), "line": line,
        "words": words, "chars": len(line), "window_s": window,
        "req_words_per_s": round(req, 2),
        "max_words_at_cap": max_cap,
        "max_words_at_comfort": max_comfort,
        "max_words_for_voice": None,
        "slack_vs_cap": max_cap - words,
        "slack_vs_voice": None,
        "x_needed": None,
        "verdict": None,
    }
    if pace is not None:
        max_voice = floor_budget(window, pace * safety)
        row["max_words_for_voice"] = max_voice
        row["slack_vs_voice"] = max_voice - words
        row["x_needed"] = round(req / pace, 2)
    if words > max_cap:
        row["verdict"] = "OVER cap"
    elif pace is not None and words > row["max_words_for_voice"]:
        row["verdict"] = "OVER voice"
    elif row["slack_vs_cap"] == 0 or (row["slack_vs_voice"] == 0):
        row["verdict"] = "tight"
    else:
        row["verdict"] = "fits"
    return row


def read_lines(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            yield r


FIELDS = ["unit", "speaker", "lang", "line", "words", "chars", "window_s", "req_words_per_s",
          "max_words_at_cap", "max_words_at_comfort", "max_words_for_voice",
          "slack_vs_cap", "slack_vs_voice", "x_needed", "verdict"]


def write_csv(rows, path):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r[k] is None else r[k]) for k in FIELDS})


def write_md(rows, path, reel, cap, comfort, safety, registry):
    out = []
    out.append(f"# Word maths: {reel}\n")
    out.append(f"Cap {cap:.2f} w/s, comfort {comfort:.2f} w/s, voice safety {safety}. "
               f"Generated {date.today().isoformat()}.\n")
    out.append("Verdict: OVER cap (words > window x cap) beats OVER voice (words > window x pace x safety) "
               "beats tight (zero slack on cap or voice) beats fits.\n")
    langs = []
    for r in rows:
        if r["lang"] not in langs:
            langs.append(r["lang"])
    for lang in langs:
        out.append(f"\n## {lang}\n")
        out.append("| unit | speaker | words | window s | req w/s | cap max | voice max | verdict |")
        out.append("|---|---|---|---|---|---|---|---|")
        for r in rows:
            if r["lang"] != lang:
                continue
            vm = "" if r["max_words_for_voice"] is None else str(r["max_words_for_voice"])
            out.append(f"| {r['unit']} | {r['speaker']} | {r['words']} | {r['window_s']} | "
                       f"{r['req_words_per_s']} | {r['max_words_at_cap']} | {vm} | {r['verdict']} |")
    out.append("\n## Per speaker totals\n")
    out.append("| speaker | lang | lines | words | window s | OVER lines |")
    out.append("|---|---|---|---|---|---|")
    keys = []
    for r in rows:
        k = (r["speaker"], r["lang"])
        if k not in keys:
            keys.append(k)
    for sp, lang in keys:
        sel = [r for r in rows if r["speaker"] == sp and r["lang"] == lang]
        over = sum(1 for r in sel if r["verdict"].startswith("OVER"))
        out.append(f"| {sp} | {lang} | {len(sel)} | {sum(r['words'] for r in sel)} | "
                   f"{sum(r['window_s'] for r in sel):.2f} | {over} |")
    over_rows = [r for r in rows if r["verdict"].startswith("OVER")]
    out.append("\n## OVER lines\n")
    if not over_rows:
        out.append("None.\n")
    for r in over_rows:
        out.append(f"- {r['unit']} {r['speaker']} {r['lang']}: {r['verdict']} "
                   f"({r['words']} words, cap max {r['max_words_at_cap']}, "
                   f"voice max {r['max_words_for_voice']})")
    Path(path).write_text("\n".join(out) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lines", required=True)
    ap.add_argument("--registry", default=str(DEFAULT_REGISTRY))
    ap.add_argument("--reel", default=None)
    ap.add_argument("--out-dir", default=str(DEFAULT_OUT))
    ap.add_argument("--cap", type=float, default=3.20)
    ap.add_argument("--comfort", type=float, default=3.00)
    ap.add_argument("--safety", type=float, default=0.95)
    a = ap.parse_args(argv)

    reel = a.reel or Path(a.lines).resolve().parent.name
    registry = load_registry(a.registry)
    rows = []
    for r in read_lines(a.lines):
        rows.append(analyse_line(r["unit"], r["speaker"], r["lang"], r["line"], float(r["window_s"]),
                                 registry, a.cap, a.comfort, a.safety))
    out_dir = Path(a.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_csv(rows, out_dir / f"{reel}_word_maths.csv")
    write_md(rows, out_dir / f"{reel}_word_maths.md", reel, a.cap, a.comfort, a.safety, registry)

    n_cap = sum(1 for r in rows if r["verdict"] == "OVER cap")
    n_voice = sum(1 for r in rows if r["verdict"] == "OVER voice")
    print(f"{reel}: {len(rows)} lines, OVER cap {n_cap}, OVER voice {n_voice}")
    for r in rows:
        if r["verdict"].startswith("OVER"):
            print(f"  {r['unit']} {r['speaker']} {r['lang']}: {r['verdict']}")
    return 1 if n_cap else 0


if __name__ == "__main__":
    sys.exit(main())
