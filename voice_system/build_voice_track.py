#!/usr/bin/env python3
"""Assemble the Reel 3 voice track per language from the chosen takes (no network, nothing re-stretched).

Per unit: the take with the smallest over_s (tie -> t1). Each take is trimmed of leading/trailing silence
(0.04 s kept), faded 5 ms at both edges and placed so that its speech starts at the unit's
speech_window_global_s[0] from the pack timing file.
- 013N starts at pack unit 013's start; 013B starts at that start + the 013N window (2.0 s).
- Brahma 015A + 015B are ONE clip: the combined take 015AB_t<k> starts at pack unit 015A's start,
  window = window(015A) + window(015B) = 5.6 s. The 015A/015B split files are not used.
- Narrator takes come from reel3_voice (--narrator-from v4, default) or from the Multilingual v2 run
  (--narrator-from v2: audio_tests_eleven_multilingual_v2/narrator/<lang>/<unit>_s1.0_t<k>.mp3, speed 1.0 rows).
Output: voice_tracks/Reel3_<LANG>_voice_track_narrator_<v4|v2>.mp3 (160 kbps, 90.0 s, mono 24 kHz) and
the matching _timeline.json and _timeline.md (per unit: start, length, window end, over_s, take, notes;
totals of positive overruns per speaker).
  python build_voice_track.py [--lang en|hi|both] [--narrator-from v4|v2]
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

import audio_utils as au
from run_reel3_voice import LINES

HERE = Path(__file__).resolve().parent
PACK = Path("C:/Users/Satvik/reel3_masters/pack_reel3_v442/score_plan_r3_v1.json")
VOICE_DIR = HERE / "reel3_voice"
TRACKS = HERE / "voice_tracks"
V2_DIR = HERE / "audio_tests_eleven_multilingual_v2"
LEN_S = 90.0
PAD = 0.04
FADE = 0.005
MEASURE_MIN_PAUSE = 0.2
COMBO = ("015A", "015B")


def pack_windows(path: Path = PACK) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    return {u["unit_id"]: tuple(u["speech_window_global_s"]) for u in data["unit_audio_windows"]}


def unit_window(unit: str, rows_by_unit: dict, pack: dict) -> tuple[float, float]:
    """(start, end) of the speech window. 013N and 013B are two halves of pack unit 013."""
    if unit not in pack and unit in ("013N", "013B") and "013" in pack:
        s, e = pack["013"]
        w13n = float(rows_by_unit["013N"]["window_s"])
        return (s, s + w13n) if unit == "013N" else (s + w13n, e)
    if unit not in pack:
        raise SystemExit(f"unit {unit} not in the pack timing file")
    return pack[unit]


def make_slots(rows: list[dict]) -> list[dict]:
    """One slot per timeline line. Brahma 015A + 015B form one slot, unit 015AB."""
    slots, i = [], 0
    while i < len(rows):
        r = rows[i]
        if (r["unit"], rows[i + 1]["unit"] if i + 1 < len(rows) else None) == COMBO and r["speaker"] == "Brahma":
            b = rows[i + 1]
            slots.append({"unit": "015AB", "speaker": "Brahma", "pack_unit": "015A", "combined": True,
                          "window": round(float(r["window_s"]) + float(b["window_s"]), 3)})
            i += 2
        else:
            slots.append({"unit": r["unit"], "speaker": r["speaker"], "pack_unit": r["unit"], "combined": False,
                          "window": float(r["window_s"])})
            i += 1
    return slots


def choose_take(unit: str, candidates: list[dict]) -> dict:
    cands = [r for r in candidates if r["unit"] == unit]
    if not cands:
        raise SystemExit(f"no takes in the report for unit {unit}")
    fits = [r for r in cands if float(r["trimmed_s"]) <= float(r["window_s"]) + 1e-9]
    pool = fits or cands
    return min(pool, key=lambda r: (float(r["over_s"]), int(r["take"])))


def fade(x: np.ndarray) -> np.ndarray:
    n = int(round(FADE * au.SR))
    if len(x) > 2 * n:
        ramp = np.linspace(0.0, 1.0, n, dtype=np.float32)
        x = x.copy()
        x[:n] *= ramp
        x[-n:] *= ramp[::-1]
    return x


def clip_samples(path: Path) -> np.ndarray:
    dur, ivs = au.silences(path, MEASURE_MIN_PAUSE)
    lead, trail = au.speech_bounds(dur, ivs)
    seg_s, seg_e = max(0.0, lead - PAD), min(dur, trail + PAD)
    return fade(au.decode(path, seg_s, seg_e))


def build_track(lang: str, rows: list[dict], pack: dict, candidates: list[dict], voice_dir: Path = VOICE_DIR,
                out_dir: Path = TRACKS, length_s: float = LEN_S, narrator_tag: str = "v4") -> dict:
    """rows: csv lines of this language (unit, speaker, window_s) in order.
    candidates: take rows (unit, take, trimmed_s, window_s, over_s, speaker, optional path)."""
    rows_by_unit = {r["unit"]: r for r in rows}
    track = np.zeros(int(round(length_s * au.SR)), dtype=np.float32)
    lines, warnings, prev = [], [], None
    for slot in make_slots(rows):
        unit = slot["unit"]
        best = choose_take(unit, candidates)
        k = int(best["take"])
        path = Path(best["path"]) if best.get("path") else voice_dir / lang / f"{unit}_t{k}.mp3"
        if not path.exists():
            raise SystemExit(f"missing take file {path}")
        x = clip_samples(path)
        if slot["combined"]:
            start = pack[slot["pack_unit"]][0]
            win_end = start + slot["window"]
        else:
            start, win_end = unit_window(unit, rows_by_unit, pack)
        n = len(x)
        length = n / au.SR
        end = start + length
        over = end - win_end
        idx = int(round(start * au.SR))
        notes = []
        if idx + n > len(track):
            notes.append(f"runs past {length_s} s: cut at the end of the track")
            warnings.append(f"{unit}: {notes[-1]}")
            n = max(0, len(track) - idx)
        if prev is not None and start < prev["end"] - 1e-9:
            w = f"overlap with {prev['unit']}: {prev['end'] - start:.3f} s"
            notes.append(w)
            warnings.append(f"{unit}: {w}")
        if n > 0:
            track[idx:idx + n] += x[:n]
        lines.append({"unit": unit, "speaker": slot["speaker"], "start_s": round(start, 3),
                      "length_s": round(length, 3), "window_s": round(slot["window"], 3),
                      "window_end_s": round(win_end, 3), "over_s": round(over, 3), "take": k,
                      "file": str(path.relative_to(HERE)) if path.is_relative_to(HERE) else str(path),
                      "notes": notes})
        prev = {"unit": unit, "end": end}
    totals: dict = {}
    for ln in lines:
        totals[ln["speaker"]] = round(totals.get(ln["speaker"], 0.0) + max(0.0, ln["over_s"]), 3)
    out_dir.mkdir(parents=True, exist_ok=True)
    name = f"Reel3_{lang.upper()}_voice_track_narrator_{narrator_tag}"
    wav = out_dir / f"_tmp_{name}.wav"
    sf.write(wav, track, au.SR, subtype="PCM_16")
    mp3 = out_dir / f"{name}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-t", f"{length_s:.3f}",
                    "-c:a", "libmp3lame", "-b:a", "160k", "-ac", "1", "-ar", "24000", str(mp3)], check=True)
    os.remove(wav)
    result = {"lang": lang, "narrator_from": narrator_tag, "length_s": length_s,
              "mp3": str(mp3.relative_to(HERE)), "mp3_duration_s": round(au.duration(mp3), 3),
              "lines": lines, "overrun_totals_s": totals, "warnings": warnings}
    (out_dir / f"{name}_timeline.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                                                   encoding="utf-8")
    md = [f"# Reel 3 voice track {lang.upper()}, narrator from {narrator_tag}", "",
          f"Track {length_s} s, mp3 measured {result['mp3_duration_s']} s. over_s > 0 = the line ends after its "
          "window end.", "",
          "| unit | speaker | start_s | length_s | window_s | window_end_s | over_s | take | notes |",
          "|---|---|---|---|---|---|---|---|---|"]
    for ln in lines:
        md.append(f"| {ln['unit']} | {ln['speaker']} | {ln['start_s']} | {ln['length_s']} | {ln['window_s']} | "
                  f"{ln['window_end_s']} | {ln['over_s']} | t{ln['take']} | {'; '.join(ln['notes'])} |")
    md += ["", "## Positive overruns per speaker (sum of over_s > 0)", ""]
    md += [f"- {sp}: {tot} s" for sp, tot in sorted(totals.items())]
    md += ["", "## Warnings", ""] + ([f"- {w}" for w in warnings] if warnings else ["- none"])
    (out_dir / f"{name}_timeline.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return result


def load_candidates(lang: str, narrator_from: str) -> list[dict]:
    """Take rows for every unit of a language, with the file path of each take."""
    with open(VOICE_DIR / f"{lang}_report.csv", encoding="utf-8", newline="") as f:
        cands = [dict(r, path=str(VOICE_DIR / lang / f"{r['unit']}_t{r['take']}.mp3"))
                 for r in csv.DictReader(f)]
    if narrator_from == "v2":
        cands = [r for r in cands if r["speaker"] != "Narrator"]
        rep = V2_DIR / f"narrator_{lang}_eleven_multilingual_v2_report.csv"
        if not rep.exists():
            raise SystemExit(f"missing narrator v2 report {rep}")
        with open(rep, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["speed"] != "1.0":
                    continue
                over = float(r["trimmed_s"]) - float(r["window_s"])  # the v2 report has no over_s column
                cands.append({"unit": r["unit"], "speaker": "Narrator", "take": r["take"],
                              "trimmed_s": r["trimmed_s"], "window_s": r["window_s"], "over_s": str(round(over, 3)),
                              "path": str(V2_DIR / "narrator" / lang / f"{r['unit']}_s1.0_t{r['take']}.mp3")})
    return cands


RELOCK_T = 0.3
CONS_CAP = 0.8
GAP_013 = 0.3
H3 = Path("C:/Users/Satvik/reel3_masters/pack_reel3_v442/h3_prompts_r3_v1.json")


def pack_units(path: Path = PACK) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    return {u["unit_id"]: {"start": u["global_time_s"][0], "end": u["global_time_s"][1],
                           "lead_local": u["speech_window_local_s"][0]} for u in data["unit_audio_windows"]}


def gen_frames_map(path: Path = H3) -> dict:
    d = json.loads(path.read_text(encoding="utf-8"))
    return {u["unit_id"]: u.get("gen_frames") for u in d["units"]}


def render_grid(n_frames: int) -> int:
    """Smallest valid render length 107 + 17k (k >= 0) that is >= n_frames."""
    return 107 + 17 * max(0, math.ceil((n_frames - 107) / 17))


def clip_info(path: Path) -> dict:
    """Trimmed clip (0.04 s pad kept), faded; head = pad before the speech, speech = trimmed seconds."""
    dur, ivs = au.silences(path, MEASURE_MIN_PAUSE)
    lead, trail = au.speech_bounds(dur, ivs)
    seg_s, seg_e = max(0.0, lead - PAD), min(dur, trail + PAD)
    return {"x": fade(au.decode(path, seg_s, seg_e)), "head": lead - seg_s, "speech": trail - lead}


def make_blocks(lang: str, rows: list[dict], pack: dict, candidates: list[dict], voice_dir: Path) -> list[dict]:
    """Relock blocks in pack order: 013N+013B as block 013, 015A+015B as block 015AB, others one unit each."""
    slots = make_slots(rows)
    blocks, i = [], 0
    while i < len(slots):
        s = slots[i]
        if s["unit"] == "013N" and i + 1 < len(slots) and slots[i + 1]["unit"] == "013B":
            members, bu, last = [s, slots[i + 1]], "013", "013"
            i += 2
        elif s["combined"]:
            members, bu, last = [s], "015A", "015B"
            i += 1
        else:
            members, bu, last = [s], s["pack_unit"], s["pack_unit"]
            i += 1
        mem = []
        for m in members:
            best = choose_take(m["unit"], candidates)
            k = int(best["take"])
            path = Path(best["path"]) if best.get("path") else voice_dir / lang / f"{m['unit']}_t{k}.mp3"
            if not path.exists():
                raise SystemExit(f"missing take file {path}")
            mem.append({"unit": m["unit"], "speaker": m["speaker"], "take": k, "path": path,
                        "info": clip_info(path)})
        speech = mem[0]["info"]["speech"]
        if len(mem) == 2:
            speech += GAP_013 + mem[1]["info"]["speech"]
        blocks.append({"label": bu if len(mem) == 2 else mem[0]["unit"], "pack_unit": bu, "members": mem,
                       "pack_start": pack[bu]["start"], "pack_length": pack[last]["end"] - pack[bu]["start"],
                       "lead": pack[bu]["lead_local"], "speech": speech})
    return blocks


def schedule(blocks: list[dict], mode: str, gen: dict) -> tuple[list[dict], list[dict]]:
    """mode 'relock': block length = max(pack length, lead + speech + 0.3). mode 'conservative': the extension
    is capped at 0.8 s per block. Blocks are placed back to back from 0 s. Returns (blocks, overlaps)."""
    out, prev_end = [], 0.0
    for b in blocks:
        needed = b["lead"] + b["speech"] + RELOCK_T
        ext_need = max(0.0, needed - b["pack_length"])
        ext = ext_need if mode == "relock" else min(ext_need, CONS_CAP)
        n = b["pack_length"] + ext
        ns = prev_end
        placed, prev = [], None
        for j, m in enumerate(b["members"]):
            start = ns + b["lead"] if j == 0 else prev["speech_end"] + GAP_013 - m["info"]["head"]
            length = len(m["info"]["x"]) / au.SR
            speech_start = start + m["info"]["head"]
            prev = {"unit": m["unit"], "take": m["take"], "file": str(m["path"]), "clip_start": start,
                    "clip_end": start + length, "speech_start": speech_start,
                    "speech_end": speech_start + m["info"]["speech"]}
            placed.append(prev)
        frames = math.ceil(n * 24 - 1e-6)
        grid = render_grid(frames)
        g = gen.get(b["pack_unit"])
        out.append({"label": b["label"], "pack_unit": b["pack_unit"], "pack_start": round(b["pack_start"], 3),
                    "pack_length": round(b["pack_length"], 3), "new_start": round(ns, 3),
                    "new_length": round(n, 3), "extension_s": round(ext, 3), "needed_s": round(needed, 3),
                    "takes": [f"{m['unit']} t{m['take']}" for m in b["members"]], "new_frames": frames,
                    "render_frames": grid, "gen_frames": g,
                    "needs_longer_render": bool(g is not None and grid > g), "placed": placed})
        prev_end = ns + n
    flat = [p for blk in out for p in blk["placed"]]
    overlaps = []
    for a_, b_ in zip(flat, flat[1:]):
        ov = a_["clip_end"] - b_["clip_start"]
        if ov > 1e-6:
            overlaps.append({"unit": a_["unit"], "next": b_["unit"], "overlap_s": round(ov, 3)})
    return out, overlaps


def build_relock(lang: str, rows: list[dict], pack: dict, gen: dict, candidates: list[dict],
                 voice_dir: Path = VOICE_DIR, out_dir: Path = TRACKS, narrator_tag: str = "v4") -> dict:
    """Voice-first timeline: no overlaps, no stretch, no cut. Writes the RELOCK mp3 and a JSON/MD table with the
    relock schedule and the conservative (0.8 s cap) schedule."""
    blocks = make_blocks(lang, rows, pack, candidates, voice_dir)
    rel, rel_ov = schedule(blocks, "relock", gen)
    cons, cons_ov = schedule(blocks, "conservative", gen)
    total = round(sum(b["new_length"] for b in rel), 3)
    track = np.zeros(int(round(total * au.SR)), dtype=np.float32)
    for blk, b in zip(rel, blocks):
        for p, m in zip(blk["placed"], b["members"]):
            x = m["info"]["x"]
            idx = int(round(p["clip_start"] * au.SR))
            n = min(len(x), len(track) - idx)
            if n > 0:
                track[idx:idx + n] += x[:n]
    out_dir.mkdir(parents=True, exist_ok=True)
    name = f"Reel3_{lang.upper()}_voice_track_RELOCK_narrator_{narrator_tag}"
    wav = out_dir / f"_tmp_{name}.wav"
    sf.write(wav, track, au.SR, subtype="PCM_16")
    mp3 = out_dir / f"{name}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-t", f"{total:.3f}",
                    "-c:a", "libmp3lame", "-b:a", "160k", "-ac", "1", "-ar", "24000", str(mp3)], check=True)
    os.remove(wav)
    total_ext = round(sum(b["extension_s"] for b in rel), 3)
    longer = [b["label"] for b in rel if b["needs_longer_render"]]
    cons_total = round(sum(b["new_length"] for b in cons), 3)
    result = {"lang": lang, "narrator_from": narrator_tag, "mp3": str(mp3.relative_to(HERE)),
              "mp3_duration_s": round(au.duration(mp3), 3), "new_reel_length_s": total,
              "total_extension_s": total_ext, "longer_units": longer, "relock_overlaps": rel_ov,
              "conservative_length_s": cons_total, "conservative_overlaps": cons_ov,
              "relock": rel, "conservative": cons}
    (out_dir / f"{name}_timeline.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                                                   encoding="utf-8")
    md = [f"# Reel 3 RELOCK voice track {lang.upper()}, narrator from {narrator_tag}", "",
          f"New reel length {total} s (pack 90.0 s), total extension {total_ext} s, mp3 measured "
          f"{result['mp3_duration_s']} s. Blocks are placed back to back: no overlaps, no stretch, no cut.", "",
          "## Relock schedule", "",
          "| block | pack_start | pack_length | new_start | new_length | extension_s | takes | new_frames | "
          "render_frames | gen_frames | longer render |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for b in rel:
        md.append(f"| {b['label']} | {b['pack_start']} | {b['pack_length']} | {b['new_start']} | {b['new_length']} | "
                  f"{b['extension_s']} | {', '.join(b['takes'])} | {b['new_frames']} | {b['render_frames']} | "
                  f"{b['gen_frames']} | {'YES' if b['needs_longer_render'] else 'no'} |")
    md += ["", f"Units needing a LONGER render than the pack gen_frames: {longer or 'none'}", "",
           "## Conservative alternative (extension capped at 0.8 s per block)", "",
           f"Length {cons_total} s. Lines that still overlap the next line:", ""]
    md += [f"- {o['unit']} overlaps {o['next']} by {o['overlap_s']} s" for o in cons_ov] or ["- none"]
    md += ["", "| block | pack_length | new_start | new_length | extension_s | render_frames | gen_frames |",
           "|---|---|---|---|---|---|---|"]
    for b in cons:
        md.append(f"| {b['label']} | {b['pack_length']} | {b['new_start']} | {b['new_length']} | {b['extension_s']} | "
                  f"{b['render_frames']} | {b['gen_frames']} |")
    (out_dir / f"{name}_timeline.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return result


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lang", default="both", choices=["en", "hi", "both"])
    ap.add_argument("--narrator-from", default="v4", choices=["v4", "v2"])
    ap.add_argument("--relock", action="store_true", help="voice-first timeline (no overlaps, no stretch)")
    a = ap.parse_args(argv)
    pack = pack_windows()
    langs = ["en", "hi"] if a.lang == "both" else [a.lang]
    with open(LINES, encoding="utf-8-sig", newline="") as f:
        all_rows = list(csv.DictReader(f))
    for lang in langs:
        rows = [r for r in all_rows if r["lang"] == lang.upper()]
        if a.relock:
            rl = build_relock(lang, rows, pack_units(), gen_frames_map(), load_candidates(lang, a.narrator_from),
                              narrator_tag=a.narrator_from)
            print(f"{rl['mp3']}: {rl['mp3_duration_s']} s, new reel length {rl['new_reel_length_s']} s, "
                  f"total extension {rl['total_extension_s']} s")
            print(f"  units needing a longer render: {rl['longer_units'] or 'none'}")
            print(f"  relock overlaps: {len(rl['relock_overlaps'])}; conservative length "
                  f"{rl['conservative_length_s']} s, lines still overlapping: "
                  f"{[o['unit'] for o in rl['conservative_overlaps']] or 'none'}")
            continue
        res = build_track(lang, rows, pack, load_candidates(lang, a.narrator_from), narrator_tag=a.narrator_from)
        print(f"{res['mp3']}: {res['mp3_duration_s']} s, {len(res['lines'])} lines, "
              f"{len(res['warnings'])} warning(s)")
        print(f"  overrun totals (s, positive over_s): {res['overrun_totals_s']}")
        for w in res["warnings"]:
            print(f"  WARNING: {w}")
    return 0


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
