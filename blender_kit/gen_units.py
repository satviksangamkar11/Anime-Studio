"""Write units/<id>.json for the 21 Reel 3 units. Pure python: run with `python -I gen_units.py`.

Data: pack h3_prompts_r3_v1.json (unit ids, gen_frames) + UNITS_SPEC literal in the pack .py
(cam/target/lens/trim/lock, parsed with regex per unit) + registry scale_h (stand-in heights).
ponytail: STANDINS and NEWLY are hand-copied from BLENDER_SHOT_SPEC section 3 (no other source).
"""
import argparse
import csv
import json
import math
import os
import re
import sys
from pathlib import Path

PACK = "C:/Users/Satvik/reel3_masters/pack_reel3_v442"
PROMPTS = os.path.join(PACK, "h3_prompts_r3_v1.json")
PY_SPEC = os.path.join(PACK, "build_reel3_blender_25d_bl5.py")
REGISTRY = os.path.join(PACK, "assets", "registry_real.json")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "units")

COLOUR = {"Brahma": "#FF8000", "Yoganidra": "#FF00FF", "Shiva": "#00FFFF",
          "Daksha": "#FFFF00", "Kamadeva": "#0040FF", "Rati": "#FF80C0"}

# unit: [(character, shape, x, y)]; single stand-ins at the origin (spec section 3).
STANDINS = {
    "001": [("Kamadeva", "STAND", 0.45, 0.0), ("Rati", "STAND", -0.45, 0.0)],
    "002": [("Shiva", "SEATED", 0.0, 0.0)],
    "003": [("Brahma", "STAND", 0.0, 0.0)],
    "004": [("Brahma", "STAND", 0.0, 0.0)],
    "005": [("Brahma", "STAND", 0.0, 0.0)],
    "006A": [("Brahma", "SEATED", -0.5, 0.0), ("Daksha", "STAND", 0.5, 0.0)],
    "006B": [("Brahma", "OTS_BLOB", -0.5, -1.2), ("Daksha", "STAND", 0.15, 0.0)],
    "007": [("Daksha", "STAND", 0.0, 0.0)],
    "008A": [("Daksha", "SEATED", 0.0, 0.0)],
    "008B": [("Daksha", "SEATED", 0.0, 0.0)],
    "009": [("Brahma", "STAND", 0.0, 0.0)],
    "010": [("Brahma", "SEATED", 0.0, 0.0)],
    "011": [("Brahma", "KNEEL", 0.0, 0.0)],
    "012A": [("Yoganidra", "GODDESS_LION", 0.0, 0.0)],
    "012B": [("Yoganidra", "GODDESS_LION", 0.0, 0.0)],
    "013": [("Yoganidra", "GODDESS_LION", -0.4, 0.8), ("Brahma", "KNEEL_BOW", 0.5, -0.3)],
    "014": [("Yoganidra", "GODDESS_LION", 0.0, 0.0)],
    "015A": [("Brahma", "KNEEL", 0.0, 0.0)],
    "015B": [("Yoganidra", "GODDESS_LION", 0.0, 0.0)],
    "016A": [("Yoganidra", "GODDESS_LION", 0.0, 0.0)],
    "016B": [("Shiva", "SEATED", 0.0, 0.0)],
}
NEWLY_STAGED = {"001", "006A", "006B", "013"}
# owner decisions (2026-11-16): Brahma kneels in 011/013/015A at 1.05 m, base on the floor
KNEEL_FIX = {("011", "Brahma"): (1.05, 0.0), ("013", "Brahma"): (1.05, 0.0), ("015A", "Brahma"): (1.05, 0.0)}# 006A: Brahma sits on a low dais (x, y, w, d, h in metres); his base sits on its top
DAIS = {"006A": {"x": -0.5, "y": 0.0, "w": 1.2, "d": 1.2, "h": 0.35}}
PROMPT_NOTE = ("Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and "
               "floor lines must never appear; the characters' own movement is described in the text.")


def load_spec():
    """Split the UNITS_SPEC literal per unit and regex the fields we need."""
    text = open(PY_SPEC, encoding="utf-8").read()
    blocks = text.split("{'act':")[1:]
    assert len(blocks) == 21, len(blocks)
    spec = {}
    for b in blocks:
        uid = re.search(r"'unit_id': '([^']+)'", b).group(1)

        def vec(key):
            m = re.search(r"'%s': \[([^\]]*)\]" % key, b)
            return [float(v) for v in m.group(1).split(",")]

        trim = re.search(r"'trim_frames': \[(\d+), (\d+)\]", b)
        lock = re.search(r"'cam_lock_local_frame': (\d+)", b)
        chars = re.findall(r"'(CHAR_[A-Z0-9_]+)'", re.search(r"'char_assets': \[([^\]]*)\]", b).group(1))
        spec[uid] = {
            "cam_start": vec("cam_start"), "cam_end": vec("cam_end"),
            "target_start": vec("target_start"), "target_end": vec("target_end"),
            "lens": float(re.search(r"'lens_mm': ([0-9.]+)", b).group(1)),
            "kept": int(trim.group(2)),
            "lock_frame": int(lock.group(1)) if lock else None,
            "chars": chars,
        }
    return spec


# tighter lenses for the owner to pick by eye (originals stay untouched)
VARIANTS = [("012A", "L35", 35.0), ("013", "L50", 50.0), ("016A", "L50", 50.0),
            ("016A", "L70", 70.0), ("016B", "L100", 100.0)]


def head_px_est(u):
    frame_h = 36.0 * abs(u["cam_start"][1]) / u["lens"]
    return round(0.12 * u["standins"][0]["height"] / frame_h * 1344, 1)


def write_variants(made):
    vdir = os.path.join(OUT, "variants")
    os.makedirs(vdir, exist_ok=True)
    for uid, name, lens in VARIANTS:
        v = dict(made[uid])
        v["id"] = uid + "_" + name
        v["lens"] = lens
        v["head_px_est"] = head_px_est(v)
        v["face_risk"] = v["head_px_est"] < 150
        with open(os.path.join(vdir, v["id"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(v, f, indent=1)


def build_base():
    prompts = json.load(open(PROMPTS, encoding="utf-8"))["units"]
    registry = json.load(open(REGISTRY, encoding="utf-8"))["assets"]
    spec = load_spec()
    os.makedirs(OUT, exist_ok=True)
    total = 0
    made = {}
    for p in prompts:
        uid = p["unit_id"]
        s = spec[uid]
        render = int(p["gen_frames"])
        kept = s["kept"]
        if uid == "011":  # pack trim 86 is wrong: 4.5 s slot = 108 kept, render 124
            render, kept = 124, 108
        assert (render - 107) % 17 == 0 and render >= 107, (uid, render)
        assert kept <= render, (uid, kept, render)
        total += kept

        frame_h = lambda lens: 36.0 * abs(s["cam_start"][1]) / lens
        standins = []
        for i, (char, shape, x, y) in enumerate(STANDINS[uid]):
            asset = s["chars"][i] if i < len(s["chars"]) else s["chars"][0]
            height = registry[asset]["scale_h"]
            if uid == "016A":
                height = 2.6  # pack override (BL5_LAYOUT hero_scale_h), hero_z 1.5
                base = 1.5 - height / 2
            else:
                base = 1.0 - height / 2  # pack builder puts each plane CENTRE at Z=1.0
            if uid in DAIS and i == 0:
                base = DAIS[uid]["h"]  # seated on the dais top
            if (uid, char) in KNEEL_FIX:
                height, base = KNEEL_FIX[(uid, char)]
            standins.append({"name": char, "colour": COLOUR[char], "shape": shape,
                             "x": x, "y": y, "height": height, "base_z": round(base, 3)})
        head_px = 0.12 * standins[0]["height"] / frame_h(s["lens"]) * 1344
        unit = {
            "id": uid, "render_frames": render, "kept_frames": kept, "fps": 24,
            "size": [768, 1344], "cam_start": s["cam_start"], "cam_end": s["cam_end"],
            "target_start": s["target_start"], "target_end": s["target_end"],
            "lens": s["lens"], "lock_frame": s["lock_frame"], "standins": standins,
            "dais": DAIS.get(uid), "prompt_note": PROMPT_NOTE,
            "newly_staged": uid in NEWLY_STAGED, "head_px_est": round(head_px, 1),
            "face_risk": head_px < 150,
        }
        made[uid] = unit
        with open(os.path.join(OUT, uid + ".json"), "w", encoding="utf-8") as f:
            json.dump(unit, f, indent=1)
    assert len(prompts) == 21
    write_variants(made)
    print("units written:", len(prompts), "kept sum:", total)
    assert total == 2160, total


# ---- v2: units on the combined voice timeline -> units_v2\ (old units\ stay untouched) ----
# Needs plain python (not -I): the audio helpers live in voice_system and use numpy/soundfile.
HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.normpath(os.path.join(HERE, "..", "voice_system"))
TRACKS = os.path.join(VOICE, "voice_tracks")
UNITS_V2 = os.path.join(HERE, "units_v2")
COMBINED_CSV = os.path.join(TRACKS, "Reel3_COMBINED_TIMELINE_narrator_v4.csv")
SPEAKING = ("011", "013", "014", "015A", "015B", "016A")
RELOCK_LABEL = {"015A": "015AB", "015B": "015AB"}  # both halves live in one relock block
PAUSE_KEEP = 0.05  # run_reel3_voice keeps 0.05 s of each silence edge when it splits 015AB


def grid(n):
    """Valid Blender render length: 107 + 17k frames, never below 107."""
    return 107 + 17 * max(0, math.ceil((n - 107) / 17))


def split_frames(total):
    """015AB block -> (015A, 015B) frames, split in the pack-length ratio 3.5 : 3.0."""
    a = round(total * 3.5 / 6.5)
    return a, total - a


def combined_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return {r["label"]: r for r in csv.DictReader(f)}


def relock_entries(lang):
    path = os.path.join(TRACKS, "Reel3_%s_voice_track_RELOCK_narrator_v4_timeline.json" % lang.upper())
    with open(path, encoding="utf-8") as f:
        return {r["label"]: r for r in json.load(f)["relock"]}


def split_raw(raw):
    """015AB take -> (speech end of 015A, speech start of 015B) in raw take seconds.
    The 015A/015B split files were cut as raw[0:cut_a] and raw[cut_b:]; cut_a/cut_b come from their durations."""
    import audio_utils as au
    dur = au.duration(raw)
    a = raw.with_name(raw.name.replace("015AB_", "015A_"))
    b = raw.with_name(raw.name.replace("015AB_", "015B_"))
    return au.duration(a) - PAUSE_KEEP, dur - au.duration(b) + PAUSE_KEEP


def clip_seg(path):
    """Raw seconds where build_voice_track's trimmed clip starts (lead speech minus its 0.04 s pad)."""
    import audio_utils as au
    import build_voice_track as bvt
    dur, ivs = au.silences(path, bvt.MEASURE_MIN_PAUSE)
    lead, _ = au.speech_bounds(dur, ivs)
    return max(0.0, lead - bvt.PAD)


def audio_windows(lang, uid, kept_a):
    """Speech windows [start, end] in seconds from the unit's own start, from the RELOCK timeline."""
    rel = relock_entries(lang)[RELOCK_LABEL.get(uid, uid)]
    bs, placed = rel["new_start"], rel["placed"]
    if uid not in ("015A", "015B"):
        return [[round(p["speech_start"] - bs, 4), round(p["speech_end"] - bs, 4)] for p in placed]
    p = placed[0]  # one clip holds both lines of the 015AB block
    raw = Path(p["file"])
    a_end, b_start = split_raw(raw)
    to_block = lambda raw_s: p["clip_start"] + raw_s - clip_seg(raw) - bs  # raw take -> block seconds
    if uid == "015A":
        return [[round(p["speech_start"] - bs, 4), round(to_block(a_end), 4)]]
    off = kept_a / 24  # 015B starts after the 015A frames
    return [[round(to_block(b_start) - off, 4), round(p["speech_end"] - bs - off, 4)]]


def build_v2(csv_path):
    if VOICE not in sys.path:
        sys.path.insert(0, VOICE)
    rows = combined_rows(csv_path)
    kept_a, _ = split_frames(int(rows["015AB"]["frames"]))
    plan = []
    for label, r in rows.items():
        start, frames = float(r["new_start"]), int(r["frames"])
        if label == "015AB":
            a, b = split_frames(frames)
            plan += [("015A", start, a), ("015B", start + a / 24, b)]
        else:
            plan.append((label, start, frames))
    assert len(plan) == 21, len(plan)
    os.makedirs(UNITS_V2, exist_ok=True)
    kept_total, reel_end = 0, 0.0
    for uid, start, frames in plan:
        with open(os.path.join(OUT, uid + ".json"), encoding="utf-8") as f:
            u = json.load(f)
        render = grid(frames)
        assert render >= frames and render >= 107 and (render - 107) % 17 == 0, (uid, render, frames)
        speaking = uid in SPEAKING
        u.update({
            "label": RELOCK_LABEL.get(uid, uid), "render_frames": render, "kept_frames": frames,
            "reel_start_s": round(start, 4), "kept_s": round(frames / 24, 4), "speaking": speaking,
            "audio_window_s": ({lang: audio_windows(lang, uid, kept_a) for lang in ("en", "hi")}
                               if speaking else None),
        })
        kept_total += frames
        reel_end = max(reel_end, start + frames / 24)
        with open(os.path.join(UNITS_V2, uid + ".json"), "w", encoding="utf-8") as f:
            json.dump(u, f, indent=1)
    print("units_v2 written:", len(plan), "kept total:", kept_total,
          "reel end s:", round(reel_end, 3), "reel frames:", round(reel_end * 24, 3))
    return plan


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--timeline", help="combined timeline CSV: writes units_v2 (base units/ are read only)")
    a = p.parse_args()
    if a.timeline:
        build_v2(a.timeline)
    else:
        build_base()


if __name__ == "__main__":
    main()
