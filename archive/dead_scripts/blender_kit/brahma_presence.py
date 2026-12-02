import sys, glob, os
from PIL import Image
folder, uid = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(os.path.join(folder, uid + "_*.png")))
ORA = (204, 160, 80)
last_visible = None
rows = []
for f in files:
    im = Image.open(f).convert("RGB")
    w, h = im.size
    px = im.load()
    n = 0
    ys = []
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            c = px[x, y]
            if abs(c[0] - ORA[0]) < 40 and abs(c[1] - ORA[1]) < 40 and abs(c[2] - ORA[2]) < 40:
                n += 1; ys.append(y)
    idx = int(os.path.basename(f)[len(uid) + 1:-4])
    rows.append((idx, n))
    if n > 30:
        last_visible = idx
print("frames", len(rows))
print("last frame with Brahma visible (>30 px):", last_visible)
print("sample:", [r for r in rows if r[0] in (0, 20, 40, 60, 64, 70, 80, 90, 106)])
