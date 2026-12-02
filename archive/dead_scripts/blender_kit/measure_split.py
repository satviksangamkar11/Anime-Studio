import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB")
w, h = im.size
px = im.load()
def is_col(c, t):
    return abs(c[0] - t[0]) < 40 and abs(c[1] - t[1]) < 40 and abs(c[2] - t[2]) < 40
MAG, ORA = (204, 116, 204), (204, 160, 80)
ys = {"lion": [], "bow": []}
for y in range(h):
    for x in range(0, w, 2):
        c = px[x, y]
        if is_col(c, MAG): ys["lion"].append(y); 
        elif is_col(c, ORA): ys["bow"].append(y)
for k, v in ys.items():
    if v:
        print(k, "top", min(v), "bottom", max(v), "height_pct", round(100.0 * (max(v) - min(v) + 1) / h, 1))
    else:
        print(k, "not found")
