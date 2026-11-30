"""Stack filmstrip previews vertically for review:  python3 stack_previews.py out.png a.png b.png ... (system python)"""
import sys
from PIL import Image
out, files = sys.argv[1], sys.argv[2:]
W = 1400
ims = []
for f in files:
    im = Image.open(f).convert("RGB")
    h = int(im.height * W / im.width)
    ims.append(im.resize((W, h)))
H = sum(i.height for i in ims) + 4 * len(ims)
sheet = Image.new("RGB", (W, H), (10, 10, 12))
y = 0
for im in ims:
    sheet.paste(im, (0, y)); y += im.height + 4
sheet.save(out)
print(out, W, H)
