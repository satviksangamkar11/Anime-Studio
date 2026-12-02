#!/usr/bin/env python3
"""Reel 3 voice takes: 2 takes per item for EN and HI (paid ElevenLabs calls). Dry run by default.

Settings come from voices/voice_registry.json:
- Narrator: eleven_v4 with language_code, voice_settings without speed (default 1.0).
- Brahma and Yoganidra: their tts block (eleven_multilingual_v2, speed 1.0; 1.15 for speed_override_1_15_units).
  Speed is sent inside voice_settings; if the API rejects it, that take is retried once without speed.
- Brahma 015A and 015B are one sentence: one combined take (item 015AB), split into 015A_t<k> and 015B_t<k>
  at the silence closest to the word-proportional point (0.05 s of pause kept on each side).
Output: reel3_voice/<lang>/<item>_t<k>.mp3 (never overwritten), reel3_voice/<lang>_report.csv and .md.
  python run_reel3_voice.py [--lang en|hi|both] [--units 001,015AB] [--go]
"""
from __future__ import annotations

import argparse
import copy
import csv
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

import audio_utils as au
import tts_lines as tl
import wordmath

HERE = Path(__file__).resolve().parent
REG = HERE / "voices" / "voice_registry.json"
LINES = HERE / "reels" / "reel3" / "lines_v6_1.csv"
OUT = HERE / "reel3_voice_v6"
API = "https://api.elevenlabs.io"
TIMEOUT = 180
TAKES = 2
PLAN_MAX = 7000
CREDIT_MIN = 9000
NARRATOR_MODEL = "eleven_v4"
NARRATOR_SETTINGS = {"stability": 0.5, "similarity_boost": 0.75, "style": 0, "use_speaker_boost": True}
PAUSE_KEEP = 0.05
SPLIT_MIN_PAUSE = 0.12
MEASURE_MIN_PAUSE = 0.2
SPEAKER_VOICE = {"Narrator": "narrator", "Brahma": "brahma", "Yoganidra": "yoganidra"}
COMBO = ("015A", "015B")
REPORT_FIELDS = ["unit", "speaker", "model", "speed", "take", "text", "duration_s", "trimmed_s", "window_s",
                 "over_s", "speed_supported", "file"]


class HttpError(Exception):
    def __init__(self, code: int, detail: str):
        super().__init__(f"HTTP {code}")
        self.code, self.detail = code, detail


def read_registry(path: Path | None = None) -> dict:
    return json.loads((path or REG).read_text(encoding="utf-8"))


def unique_path(d: Path, stem: str) -> Path:
    p = d / f"{stem}.mp3"
    k = 2
    while p.exists():
        p = d / f"{stem}_{k}.mp3"
        k += 1
    return p


def build_items(lang: str, lines_csv: Path | None = None) -> list[dict]:
    """One item per csv line, except Brahma 015A + 015B which form one combined item (015AB)."""
    with open(lines_csv or LINES, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["lang"] == lang.upper()]
    items, i = [], 0
    while i < len(rows):
        r = rows[i]
        if r["unit"] == COMBO[0] and r["speaker"] == "Brahma" and i + 1 < len(rows) and rows[i + 1]["unit"] == COMBO[1]:
            group, item_id, i = [r, rows[i + 1]], "015AB", i + 2
        else:
            group, item_id, i = [r], r["unit"], i + 1
        speaker = group[0]["speaker"]
        if speaker not in SPEAKER_VOICE:
            raise SystemExit(f"unknown speaker {speaker} in unit {item_id}")
        items.append({"item": item_id, "units": [g["unit"] for g in group], "speaker": speaker,
                      "voice": SPEAKER_VOICE[speaker], "lang": lang, "rows": group,
                      "text": " ".join(tl.prep_text(lang, g["line"]) for g in group),
                      "window": round(sum(float(g["window_s"]) for g in group), 3)})
    return items


def request_settings(item: dict, reg: dict) -> dict:
    """Model, speed, language code, voice settings and voice id for one item (no network)."""
    lang = item["lang"]
    e = reg["voices"][item["voice"]][lang]
    if item["voice"] == "narrator":
        return {"model_id": NARRATOR_MODEL, "language_code": lang, "speed": None,
                "voice_settings": dict(NARRATOR_SETTINGS), "voice_id": e.get("voice_id")}
    tts = e.get("tts") or {}
    if not tts:
        raise SystemExit(f"registry has no tts block for {item['voice']} {lang}")
    override = set()  # v6: windows are longer now, natural speed 1.0 (owner: must not sound rushed)
    import os; speed = float(os.environ.get("V6_GOD_SPEED", tts["speed"]))
    base = {k: tts[k] for k in ("stability", "similarity_boost", "style", "use_speaker_boost")}
    return {"model_id": tts["model_id"], "language_code": None, "speed": speed,
            "voice_settings": base, "voice_id": e.get("voice_id")}


def make_body(st: dict, text: str) -> dict:
    body = {"text": text, "model_id": st["model_id"]}
    if st["language_code"]:
        body["language_code"] = st["language_code"]
    vs = dict(st["voice_settings"])
    if st["speed"] is not None:
        vs["speed"] = st["speed"]
    body["voice_settings"] = vs
    return body


def _post(key: str, vid: str, body: dict) -> bytes:
    url = f"{API}/v1/text-to-speech/{vid}?output_format=mp3_44100_128"
    for attempt in range(4):
        req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST",
                                     headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            if e.code == 409 and attempt < 3:
                print("HTTP 409: busy, waiting 5 s and retrying")
                time.sleep(5)
                continue
            raise HttpError(e.code, detail)
    raise HttpError(409, "busy after 3 retries")


def synth(key: str, vid: str, body: dict) -> tuple[bytes, str]:
    """(mp3 bytes, speed_supported). 'n/a' when no speed was sent; 'False' after a speed rejection."""
    sent = "speed" in body["voice_settings"]
    try:
        return _post(key, vid, body), ("True" if sent else "n/a")
    except HttpError as e:
        if sent and e.code in (400, 422) and "speed" in e.detail.lower():
            print(f"  speed {body['voice_settings']['speed']} rejected by the API; retrying once without speed")
            body2 = copy.deepcopy(body)
            del body2["voice_settings"]["speed"]
            return _post(key, vid, body2), "False"
        raise SystemExit(f"HTTP {e.code} (stopped): {e.detail}")


def measure(path: Path) -> dict:
    dur, ivs = au.silences(path, MEASURE_MIN_PAUSE)
    lead, trail = au.speech_bounds(dur, ivs)
    return {"duration_s": round(dur, 3), "trimmed_s": round(max(0.0, trail - lead), 3)}


def split_combined(raw: Path, words_a: int, words_b: int, out_dir: Path, k: int) -> dict:
    """Split the combined take at the silence nearest the word-proportional boundary."""
    dur, ivs = au.silences(raw, SPLIT_MIN_PAUSE)
    lead, trail = au.speech_bounds(dur, ivs)
    expected = lead + (trail - lead) * words_a / (words_a + words_b)
    inner = [(s, e) for s, e in ivs if s > lead + 0.01 and e < trail - 0.01]
    warning = ""
    if inner:
        s, e = min(inner, key=lambda se: abs((se[0] + se[1]) / 2 - expected))
        cut_a, cut_b, split_t, pause = s + PAUSE_KEEP, e - PAUSE_KEEP, (s + e) / 2, e - s
    else:
        cut_a = cut_b = split_t = expected
        pause = 0.0
        warning = "no silence >= 0.12 s found; split at the proportional point"
        print(f"WARNING: {raw.name}: {warning}")
    fa, fb = unique_path(out_dir, f"015A_t{k}"), unique_path(out_dir, f"015B_t{k}")
    au.cut(raw, fa, 0.0, cut_a)
    au.cut(raw, fb, cut_b, dur)
    return {"split_s": round(split_t, 3), "pause_s": round(pause, 3), "warning": warning, "a": fa, "b": fb}


def write_report(lang: str, rows: list[dict]) -> None:
    csv_path = OUT / f"{lang}_report.csv"
    old = []
    if csv_path.exists():
        with open(csv_path, encoding="utf-8", newline="") as f:
            old = [r for r in csv.DictReader(f) if r["file"] not in {x["file"] for x in rows}]
    allrows = old + rows
    OUT.mkdir(parents=True, exist_ok=True)
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=REPORT_FIELDS)
        w.writeheader()
        w.writerows(allrows)
    lines = [f"# Reel 3 voice takes, {lang.upper()}", "",
             "over_s = trimmed_s - window_s (positive = the take is longer than its window).", "",
             "| unit | speaker | model | speed | take | duration_s | trimmed_s | window_s | over_s | "
             "speed_supported | file |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in allrows:
        lines.append(f"| {r['unit']} | {r['speaker']} | {r['model']} | {r['speed']} | {r['take']} | "
                     f"{r['duration_s']} | {r['trimmed_s']} | {r['window_s']} | {r['over_s']} | "
                     f"{r['speed_supported']} | {r['file']} |")
    (OUT / f"{lang}_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def row(unit: str, item: dict, st: dict, k: int, path: Path, text: str, window: float, supported: str) -> dict:
    m = measure(path)
    return {"unit": unit, "speaker": item["speaker"], "model": st["model_id"],
            "speed": "default" if st["speed"] is None else str(st["speed"]), "take": str(k), "text": text,
            "duration_s": m["duration_s"], "trimmed_s": m["trimmed_s"], "window_s": round(window, 3),
            "over_s": round(m["trimmed_s"] - window, 3), "speed_supported": supported,
            "file": str(path.relative_to(HERE))}


def run_lang(lang: str, items: list[dict], reg: dict, key: str) -> None:
    d = OUT / lang
    d.mkdir(parents=True, exist_ok=True)
    rows = []
    for item in items:
        st = request_settings(item, reg)
        if not st["voice_id"]:
            raise SystemExit(f"save the voice first: {item['voice']} {lang} has no voice_id")
        for k in range(1, TAKES + 1):
            mp3, supported = synth(key, st["voice_id"], make_body(st, item["text"]))
            raw = unique_path(d, f"{item['item']}_t{k}")
            raw.write_bytes(mp3)
            if item["item"] == "015AB":
                ra, rb = item["rows"]
                rows.append(row("015AB", item, st, k, raw, item["text"], item["window"], supported))
                wa, wb = len(wordmath.tokenize(tl.prep_text(lang, ra["line"]))), \
                    len(wordmath.tokenize(tl.prep_text(lang, rb["line"])))
                sp = split_combined(raw, wa, wb, d, k)
                print(f"015AB take {k}: split at {sp['split_s']} s, pause {sp['pause_s']} s {sp['warning']}")
                rows.append(row("015A", item, st, k, sp["a"], tl.prep_text(lang, ra["line"]),
                                float(ra["window_s"]), supported))
                rows.append(row("015B", item, st, k, sp["b"], tl.prep_text(lang, rb["line"]),
                                float(rb["window_s"]), supported))
            else:
                g = item["rows"][0]
                rows.append(row(g["unit"], item, st, k, raw, item["text"], float(g["window_s"]), supported))
            print(f"{raw.name}: done ({supported})")
        write_report(lang, rows)


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lang", default="both", choices=["en", "hi", "both"])
    ap.add_argument("--units", default="", help="optional comma list of item ids (e.g. 001,015AB)")
    ap.add_argument("--go", action="store_true", help="make the paid calls (default: dry run)")
    a = ap.parse_args(argv)
    langs = ["en", "hi"] if a.lang == "both" else [a.lang]
    wanted = {u.strip() for u in a.units.split(",") if u.strip()}
    reg = read_registry()
    plans = {}
    for lang in langs:
        items = build_items(lang)
        plans[lang] = [i for i in items if not wanted or i["item"] in wanted]
    planned = sum(len(i["text"]) for items in plans.values() for i in items) * TAKES
    calls = sum(len(items) for items in plans.values()) * TAKES
    if not a.go:
        for lang in langs:
            items = plans[lang]
            chars = sum(len(i["text"]) for i in items) * TAKES
            print(f"== {lang.upper()}: items {len(items)}, API calls {len(items) * TAKES}, "
                  f"planned characters {chars} (text x {TAKES} takes)")
            for item in items:
                st = request_settings(item, reg)
                sp = "default" if st["speed"] is None else st["speed"]
                names = f"{item['item']}_t1.mp3, {item['item']}_t2.mp3"
                print(f"item {item['item']}  {item['speaker']}  {st['model_id']}  speed {sp}  "
                      f"window {item['window']} s -> reel3_voice\\{lang}\\{names}")
                print(f"  text: {item['text']}")
                if not st["voice_id"]:
                    print(f"  WARNING: voice_id not set for {item['voice']} {lang}")
        print(f"TOTAL: API calls {calls}, planned characters {planned} (limit {PLAN_MAX}); "
              f"--go needs >= {CREDIT_MIN} characters left. DRY RUN: nothing sent.")
        return 0
    if planned > PLAN_MAX:
        raise SystemExit(f"ABORT: planned {planned} characters > {PLAN_MAX}")
    key = tl.api_key()
    before, limit = tl.credits(key)
    if limit - before < CREDIT_MIN:
        raise SystemExit(f"ABORT: {limit - before} characters left, need {CREDIT_MIN}")
    for lang in langs:
        run_lang(lang, plans[lang], reg, key)
    after, _ = tl.credits(key)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "credits.log", "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} langs={','.join(langs)} before={before} "
                f"after={after} delta={after - before}\n")
    print(f"credits: before {before}, after {after}, delta {after - before}")
    return 0


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
