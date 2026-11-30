"""Contact sheet of the PNG kit (UI/Kit/_KitPreview.png) for browsing before upload."""
import json, os
from PIL import Image, ImageDraw, ImageFont

KIT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/Kit/"
meta = json.load(open(KIT + "kit_map.json"))["images"]
groups = {}
for path in meta:
    groups.setdefault(path.split("/")[0] + ("/" + path.split("/")[1] if path.startswith("Icons/") and path.count("/") > 1 else ""), []).append(path)
CELL, PAD, COLS = 96, 10, 18
font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 11)
head = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 16)
rows = 0
for g, items in groups.items():
    rows += 1 + (len(items) + COLS - 1) // COLS
W = COLS * (CELL + PAD) + PAD
H = rows * (CELL + 24) + 40
sheet = Image.new("RGBA", (W, H), (17, 18, 21, 255))
d = ImageDraw.Draw(sheet)
y = 16
for g in sorted(groups):
    items = sorted(groups[g])
    d.text((PAD, y), f"{g}  ({len(items)})", fill=(255, 210, 122), font=head)
    y += 30
    for i, p in enumerate(items):
        x = PAD + (i % COLS) * (CELL + PAD)
        if i and i % COLS == 0:
            y += CELL + 24
        im = Image.open(KIT + p).convert("RGBA")
        im.thumbnail((CELL - 8, CELL - 8))
        d.rounded_rectangle((x, y, x + CELL, y + CELL), 6, fill=(36, 39, 45))
        sheet.alpha_composite(im, (x + (CELL - im.width) // 2, y + (CELL - im.height) // 2))
        name = os.path.splitext(os.path.basename(p))[0][:16]
        d.text((x + 2, y + CELL + 4), name, fill=(162, 164, 167), font=font)
    y += CELL + 30
sheet = sheet.crop((0, 0, W, y + 10))
sheet.convert("RGB").save(KIT + "_KitPreview.png", optimize=True)
print("sheet", sheet.size)
