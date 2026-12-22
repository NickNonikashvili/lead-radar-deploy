"""
Contact sheets from manim_preview.py poses.

    python3 u3/manim_sheet.py body POSES_DIR Body OUT.png          every animation of one body (rows), key poses (cols)
    python3 u3/manim_sheet.py type POSES_DIR OUT.png Title Body,Body,.. Anim:i,Anim:i,..
                                                                   several bodies (rows) x chosen poses (cols)
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

BG = (18, 20, 27)
INK = (235, 238, 245)
DIM = (150, 156, 170)
ACC = (128, 255, 128)


def font(size, bold=True):
    for f in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf" if bold else
              "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def body_sheet(src, body, out):
    d = os.path.join(src, body)
    info = json.load(open(os.path.join(d, "poses.json")))
    anims = []
    for a, i, t in info:
        if a not in anims:
            anims.append(a)
    tile = Image.open(os.path.join(d, "%s_0.png" % anims[0])).size[0]
    cols = max(i for _, i, _ in info) + 1
    lw = 130
    W, H = lw + cols * tile, 60 + len(anims) * tile
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((16, 16), "%s - Update 3 animations (key poses)" % body, font=font(24), fill=INK)
    f1, f2 = font(17), font(12, False)
    for r, a in enumerate(anims):
        y = 60 + r * tile
        dr.text((12, y + tile // 2 - 12), a, font=f1, fill=ACC)
        for a2, i, t in info:
            if a2 != a:
                continue
            p = os.path.join(d, "%s_%d.png" % (a, i))
            im.paste(Image.open(p).convert("RGB"), (lw + i * tile, y))
            dr.text((lw + i * tile + 6, y + 4), "%.2fs" % t, font=f2, fill=DIM)
    im.save(out)


def type_sheet(src, out, title, bodies, picks):
    tile = None
    rows = []
    for b in bodies:
        row = []
        for pk in picks:
            p = os.path.join(src, b, "S_%s.png" % pk)
            row.append(p if os.path.exists(p) else None)
            if tile is None and os.path.exists(p):
                tile = Image.open(p).size[0]
        rows.append(row)
    lw = 140
    W, H = lw + len(picks) * tile, 96 + len(bodies) * tile
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((16, 14), title, font=font(26), fill=INK)
    f1, f2 = font(17), font(14, False)
    for c, pk in enumerate(picks):
        dr.text((lw + c * tile + 8, 66), pk, font=f2, fill=DIM)
    for r, b in enumerate(bodies):
        y = 96 + r * tile
        dr.text((12, y + tile // 2 - 12), b, font=f1, fill=ACC)
        for c, p in enumerate(rows[r]):
            if p:
                im.paste(Image.open(p).convert("RGB"), (lw + c * tile, y))
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(out, optimize=True)


if __name__ == "__main__":
    if sys.argv[1] == "body":
        body_sheet(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        type_sheet(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5].split(","), sys.argv[6].split(","))
