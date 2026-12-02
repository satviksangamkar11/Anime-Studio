"""Contact sheets via ffmpeg only (no Pillow).

Run: python -I contact_sheet.py            -> frames/ + contact_sheet.png (21 units, 5x5)
     python -I contact_sheet.py --variants -> contact_sheet_variants.png (original | variant(s) per row)
Needs blender at D:/tools/blender/blender.exe and ffmpeg on PATH.
"""
import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BLENDER = "D:/tools/blender/blender.exe"
FRAMES = os.path.join(HERE, "frames")
FONT = "'C\\:/Windows/Fonts/arial.ttf'"
# 2 frames side by side at 192x336 each (aspect kept), header strip 28 px, 6 px border
CELL = ("[0:v]scale=192:336[a];[1:v]scale=192:336[b];[a][b]hstack=inputs=2,"
        "pad=384:364:0:28:white,drawtext=fontfile=%s:text='%s':x=6:y=4:fontsize=22:fontcolor=black,"
        "pad=396:376:6:6:%s[t]")


def load(path):
    return json.load(open(path, encoding="utf-8"))


def render(unit_path, mode):
    subprocess.run([BLENDER, "-b", "-P", os.path.join(HERE, "ref_kit.py"), "--",
                    "--unit", unit_path, "--out", FRAMES, "--frames", mode],
                   check=True, capture_output=True)


def make_tile(u, label, out):
    first = os.path.join(FRAMES, "%s_000.png" % u["id"])
    last = os.path.join(FRAMES, "%s_%03d.png" % (u["id"], u["kept_frames"] - 1))
    border = "red" if (u["face_risk"] or u["newly_staged"]) else "white"
    fc = CELL % (FONT, label, border)
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-i", first, "-i", last, "-filter_complex", fc,
                    "-map", "[t]", "-frames:v", "1", out], check=True, capture_output=True)
    return out


def default_sheet():
    tiles = []
    for path in sorted(glob.glob(os.path.join(HERE, "units", "*.json"))):
        u = load(path)
        render(path, "first")
        render(path, "last")
        tiles.append(make_tile(u, u["id"], os.path.join(FRAMES, "tile_%02d.png" % len(tiles))))
    out = os.path.join(HERE, "contact_sheet.png")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-start_number", "0", "-i",
                    os.path.join(FRAMES, "tile_%02d.png"), "-vf", "tile=5x5", "-frames:v", "1", out],
                   check=True, capture_output=True)
    print("tiles:", len(tiles), "sheet:", out)


def variants_sheet():
    # one row per unit: original, then its variant(s); 3 cells per row, blank cells pad the grid
    rows = []
    for orig in sorted(glob.glob(os.path.join(HERE, "units", "*.json"))):
        uid = os.path.splitext(os.path.basename(orig))[0]
        vs = sorted(glob.glob(os.path.join(HERE, "units", "variants", uid + "_L*.json")))
        if vs:
            rows.append([orig] + vs)
    cells = []
    for row in rows:
        for path in row + [None] * (3 - len(row)):
            dst = os.path.join(FRAMES, "vt_%02d.png" % len(cells))
            if path is None:
                subprocess.run(["ffmpeg", "-nostdin", "-y", "-f", "lavfi", "-i", "color=white:s=396x376",
                                "-pix_fmt", "rgba", "-frames:v", "1", dst],  # rgba: same as tiles
                               check=True, capture_output=True)
            else:
                u = load(path)
                render(path, "first")
                render(path, "last")
                label = "%s L%g h%dpx" % (u["id"].split("_")[0], u["lens"], round(u["head_px_est"]))
                make_tile(u, label, dst)
            cells.append(dst)
    out = os.path.join(HERE, "contact_sheet_variants.png")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-start_number", "0", "-i",
                    os.path.join(FRAMES, "vt_%02d.png"), "-vf", "tile=3x%d" % len(rows),
                    "-frames:v", "1", out], check=True, capture_output=True)
    print("rows:", len(rows), "sheet:", out)


if __name__ == "__main__":
    os.makedirs(FRAMES, exist_ok=True)
    variants_sheet() if "--variants" in sys.argv else default_sheet()
