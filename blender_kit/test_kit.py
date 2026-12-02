"""pytest for the Reel 3 Blender kit: unit json counts, and a 1-frame 016A render (skipped without blender)."""
import glob
import json
import os
import re
import struct
import subprocess

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
BLENDER = "D:/tools/blender/blender.exe"
REF = os.path.join(HERE, "ref_kit.py")


def test_gen_units_counts():
    subprocess.run(["python", "-I", os.path.join(HERE, "gen_units.py")], check=True, capture_output=True)
    files = sorted(glob.glob(os.path.join(HERE, "units", "*.json")))
    assert len(files) == 21
    total = 0
    for path in files:
        u = json.load(open(path, encoding="utf-8"))
        assert (u["render_frames"] - 107) % 17 == 0 and u["render_frames"] >= 107
        assert u["kept_frames"] <= u["render_frames"]
        total += u["kept_frames"]
    assert total == 2160


def test_variants_written_originals_kept():
    units = os.path.join(HERE, "units")
    for name in ["012A_L35", "013_L50", "016A_L50", "016A_L70", "016B_L100"]:
        assert os.path.exists(os.path.join(units, "variants", name + ".json")), name
    orig = json.load(open(os.path.join(units, "016B.json"), encoding="utf-8"))
    var = json.load(open(os.path.join(units, "variants", "016B_L100.json"), encoding="utf-8"))
    assert orig["lens"] == 135.0 and orig["id"] == "016B"  # original untouched
    assert var["lens"] == 100.0 and var["cam_start"] == orig["cam_start"]


def test_bow_leans_toward_goddess_and_dais_exists():
    src = open(REF, encoding="utf-8").read()
    tilt = int(re.search(r'"BOW": \(0\.20, 1\.0, (-?\d+)\)', src).group(1))
    units = os.path.join(HERE, "units")
    u13 = json.load(open(os.path.join(units, "013.json"), encoding="utf-8"))
    brahma = [s for s in u13["standins"] if s["name"] == "Brahma"][0]
    goddess = [s for s in u13["standins"] if s["shape"] == "GODDESS_LION"][0]
    # tilt < 0 moves the top toward +Y, where the goddess stands (y 0.8 > -0.3)
    assert tilt < 0 and goddess["y"] > brahma["y"]
    assert json.load(open(os.path.join(units, "006A.json"), encoding="utf-8"))["dais"]["h"] == 0.35


@pytest.mark.skipif(not os.path.exists(BLENDER), reason="blender not installed")
def test_render_016a_one_frame(tmp_path):
    unit = os.path.join(HERE, "units", "016A.json")
    subprocess.run([BLENDER, "-b", "-P", REF, "--", "--unit", unit, "--out", str(tmp_path),
                    "--frames", "first"], check=True, capture_output=True)
    png = tmp_path / "016A_000.png"
    assert png.exists()
    with open(png, "rb") as f:
        head = f.read(24)
    w, h = struct.unpack(">II", head[16:24])  # PNG IHDR width/height
    assert (w, h) == (768, 1344)


def test_grand_shape_lion_low_rider_big_and_tilt_keys():
    """Round 23: GODDESS_LION_GRAND = lion 35 % of height, torso 45 %, head radius 1.5x; tilt_keys are keyed."""
    src = open(REF, encoding="utf-8").read()
    assert '"GODDESS_LION_GRAND": (0.20, 1.0, 0)' in src
    assert "0.35 * h if grand" in src and "0.45 * h if grand" in src and "hr = 0.18 if grand else 0.12" in src
    assert 'for f, deg in s.get("tilt_keys", [])' in src
    assert 'get("scale_from_frame", 0)' in src and 'u.get("cam_keys", [])' in src  # round 25


def test_animated_scale_curve_is_eased_and_held():
    """Round 21: scale_start -> scale_end with ease-in-out, held after scale_done_frame (about the feet)."""
    src = open(REF, encoding="utf-8").read()
    start = src.index("def scale_curve")
    ns = {}
    exec(src[start:src.index("\ndef ", start + 1)], ns)
    c = ns["scale_curve"]
    assert c(0, 1.0, 3.5, 70) == 1.0 and c(70, 1.0, 3.5, 70) == 3.5 and c(95, 1.0, 3.5, 70) == 3.5
    assert abs(c(35, 1.0, 3.5, 70) - 2.25) < 1e-9
    assert c(7, 1.0, 3.5, 70) - 1.0 < 0.1                  # slow start (about 3 % of the way at a tenth of the time)
    vals = [c(f, 1.0, 3.5, 70) for f in range(71)]
    assert all(b >= a for a, b in zip(vals, vals[1:]))     # monotonic


def test_kneel_shape_and_brahma_kneeling_units():
    """Owner 2026-11-16: Brahma humble on his knees in 011, 013 (leans from the knees) and 015A; stand-in 1.05 m on the floor."""
    src = open(REF, encoding="utf-8").read()
    assert '"KNEEL": (0.20, 1.0, 0)' in src and '"KNEEL_BOW": (0.20, 1.0, -30)' in src
    assert 'kneel = s["shape"].startswith("KNEEL")' in src and "ob.parent = parent" in src
    for uid, shape in (("011", "KNEEL"), ("013", "KNEEL_BOW"), ("015A", "KNEEL")):
        u = json.load(open(os.path.join(HERE, "units_v2", uid + ".json"), encoding="utf-8"))
        brahma = [s for s in u["standins"] if s["name"] == "Brahma"][0]
        assert brahma["shape"] == shape and brahma["height"] == 1.05 and brahma["base_z"] == 0.0, uid
