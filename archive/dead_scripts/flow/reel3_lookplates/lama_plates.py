"""Remove the Flow sparkle from the Reel 3 look plates with the project's LaMa blend (big-lama).

The Flow auto-finder finds nothing on these 2K jpgs, so the sparkle is masked by hand: a filled circle
OFFSET px in from the right and bottom edges (centre about 1423, 2639 on 1536x2752), radius RADIUS px.
LaMa runs on the ORIGINAL pixels through lama_inpaint.lama_blend; nothing outside the LaMa window changes.

Writes  plates_final/LOOK_PLATE_<name>__final.png  and  plates_final/_corners/<name>.png
(bottom-right 300x300 crop, before | after, both brightened 2.2x so a leftover speckle shows).
Raw inputs are only read.

Usage: python lama_plates.py [RADIUS]      (default RADIUS 55)
"""
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, "D:/aai work/anime_studio_merge/flow/scripts")
import lama_inpaint as li  # noqa: E402
import remove_sparkle as rs  # noqa: E402  (the stamp detector the project uses)

HERE = Path("D:/aai work/anime_studio_merge/flow/reel3_lookplates")
RAW = HERE / "plates_2k_raw"
FINAL = HERE / "plates_final"
CORNERS = FINAL / "_corners"
SIZE = (1536, 2752)      # (w, h) of every plate
OFFSET = 113             # sparkle centre: px in from the right and bottom edges
CORNER = 300             # corner crop size for the check strip
GAIN = 2.2               # brightening for the check strip
SUFFIX = "_2K_raw"


BIG_MIN_HH = 40      # find_stars half-size: 24 = small corner mark, 48 = large second star (seen on 6 plates)
BIG_PAD = 20         # px added to the large star's half-size


def circle_mask(h, w, radius):
    m = np.zeros((h, w), np.uint8)
    cv2.circle(m, (w - OFFSET, h - OFFSET), radius, 255, -1)
    return m


def plate_mask(rgb, radius):
    """Small corner mark at the fixed 113 px offset, plus a circle on each large star the detector finds."""
    h, w = rgb.shape[:2]
    m = circle_mask(h, w, radius)
    big = 0
    for _, hh, y, x in rs.find_stars(rgb, rs.THR):     # y, x in window coords (bottom-right BOX window)
        if hh >= BIG_MIN_HH:
            cv2.circle(m, (x + (w - rs.BOX) + hh, y + (h - rs.BOX) + hh), hh + BIG_PAD, 255, -1)
            big += 1
    return m, big


def bright(rgb):
    return np.clip(rgb[-CORNER:, -CORNER:].astype(np.float32) * GAIN, 0, 255).astype(np.uint8)


def corner_strip(before, after, path):
    sep = np.full((CORNER, 8, 3), 255, np.uint8)
    li.write_rgb(path, np.concatenate([bright(before), sep, bright(after)], axis=1))


def main():
    radius = int(sys.argv[1]) if len(sys.argv) > 1 else 55
    FINAL.mkdir(parents=True, exist_ok=True)
    CORNERS.mkdir(parents=True, exist_ok=True)
    model = li.load_model()
    done = []
    for src in sorted(RAW.glob("*" + SUFFIX + ".jpg")):
        name = src.stem[: -len(SUFFIX)]
        bgr = cv2.imread(str(src), cv2.IMREAD_COLOR)
        assert bgr is not None, f"unreadable: {src}"
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        h, w = rgb.shape[:2]
        assert (w, h) == SIZE, f"{src.name}: {w}x{h}, expected {SIZE}"
        mask, big = plate_mask(rgb, radius)
        out = li.lama_blend(rgb, mask, model)
        outside = li.changed_outside(rgb, out)
        assert outside == 0, f"{src.name}: {outside} px changed outside the LaMa window"
        li.write_rgb(FINAL / f"LOOK_PLATE_{name}__final.png", out)
        corner_strip(rgb, out, CORNERS / f"{name}.png")
        done.append(name)
        print(f"OK {name} radius={radius} big_stars={big}")
    print(f"{len(done)} plates done")


if __name__ == "__main__":
    main()
