import json
from PIL import Image, ImageDraw
tiles = [("013A", 0, "first kept"), ("013A", 71, "last kept"),
         ("013B", 0, "frame 0"), ("013B", 20, "frame 20"), ("013B", 40, "frame 40"), ("013B", 60, "frame 60"),
         ("013B", 70, "frame 70 (scale done)"), ("013B", 95, "frame 95 (roar hold)")]
TW, TH, LAB = 240, 420, 40
sheet = Image.new("RGB", (4 * TW + 50, 2 * (TH + LAB) + 30), (255, 255, 255))
d = ImageDraw.Draw(sheet)
for i, (uid, f, what) in enumerate(tiles):
    u = json.load(open("units_v2/%s.json" % uid, encoding="utf-8"))
    col, row = i % 4, i // 4
    x = 10 + col * (TW + 10)
    y = 10 + row * (TH + LAB + 10)
    im = Image.open("frames_%s/%s_%03d.png" % (uid, uid, f)).convert("RGB").resize((TW, TH))
    sheet.paste(im, (x, y + LAB))
    d.text((x + 3, y + 3), "%s lens %d mm, %s" % (uid, u["lens"], what), fill=(0, 0, 0))
sheet.save("contact_sheet_013_split.png")
print("saved contact_sheet_013_split.png")
