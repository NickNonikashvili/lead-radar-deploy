"""Make a labelled contact sheet from preview PNGs.
usage: python3 contact_sheet.py <previews_dir_or_glob> <out.png> [cols] [thumb]
(run with the normal python3, not Blender)"""
import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6
th = int(sys.argv[4]) if len(sys.argv) > 4 else 200
files = sorted(glob.glob(os.path.join(src, "**", "*.png"), recursive=True)) if os.path.isdir(src) else sorted(glob.glob(src))
if not files:
    sys.exit("no pngs")
rows = (len(files) + cols - 1) // cols
lab = 28
sheet = Image.new("RGB", (cols * th, rows * (th + lab)), (24, 24, 28))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
except Exception:
    font = ImageFont.load_default()
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB").resize((th, th))
    x, y = (i % cols) * th, (i // cols) * (th + lab)
    sheet.paste(im, (x, y))
    name = os.path.splitext(os.path.basename(f))[0]
    d.text((x + 4, y + th + 2), name[:34], fill=(230, 230, 230), font=font)
    if len(name) > 34:
        d.text((x + 4, y + th + 14), name[34:68], fill=(230, 230, 230), font=font)
sheet.save(out)
print(f"{len(files)} previews -> {out}")
