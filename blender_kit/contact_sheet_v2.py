"""Contact sheet for units_v2: first and last KEPT frame per unit, 5 columns, lens in the label.

Run (plain python): python contact_sheet_v2.py
Reads frames_v2/<unit>_NNN.png (already rendered; nothing is re-rendered), writes contact_sheet_v2.png
and contact_sheet_v2_report.md. Red border = face_risk or newly_staged (same style as contact_sheet.py).
"""
import glob
import json
import os
import subprocess

import contact_sheet as cs

HERE = os.path.dirname(os.path.abspath(__file__))
cs.FRAMES = os.path.join(HERE, "frames_v2")


def main():
    units = [json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(os.path.join(HERE, "units_v2", "*.json")))]
    tiles = []
    for u in units:
        label = "%s  L%g" % (u["id"], u["lens"])
        tiles.append(cs.make_tile(u, label, os.path.join(cs.FRAMES, "tile_%02d.png" % len(tiles))))
    out = os.path.join(HERE, "contact_sheet_v2.png")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-start_number", "0", "-i",
                    os.path.join(cs.FRAMES, "tile_%02d.png"), "-vf", "tile=5x5", "-frames:v", "1", out],
                   check=True, capture_output=True)
    with open(os.path.join(HERE, "contact_sheet_v2_report.md"), "w", encoding="utf-8") as f:
        f.write("| unit | lens mm | head_px_est | face_risk | newly_staged |\n|---|---|---|---|---|\n")
        for u in units:
            f.write("| %s | %g | %s | %s | %s |\n" % (u["id"], u["lens"], u["head_px_est"],
                                                  u["face_risk"], u["newly_staged"]))
    print("tiles:", len(tiles), "sheet:", out)


if __name__ == "__main__":
    main()
