"""Overlay a body-coordinate grid on the authoring renders and pack two bodies per page.

    python3 -I anim/sheet_grid.py SHEET_DIR [Body,...]
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

D = sys.argv[1]
info = json.load(open(os.path.join(D, "info.json")))
only = sys.argv[2].split(",") if len(sys.argv) > 2 else list(info)
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12) \
    if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else ImageFont.load_default()
BIG = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18) \
    if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else FONT

VIEWS = dict(side=(1, 1, 2, 1, "side: right = +y (back), up = z"),
             top=(0, -1, 1, -1, "top: right = -x, up = -y (front)"),
             front=(0, 1, 2, 1, "front: right = +x, up = z"))


def grid_view(body, vn):
    im = Image.open(os.path.join(D, "%s_%s.png" % (body, vn))).convert("RGBA")
    W, H = im.size
    bg = Image.new("RGBA", im.size, (250, 250, 252, 255))
    dr = ImageDraw.Draw(bg)
    rec = info[body]
    c, span = rec["center"], rec["span"]
    k = W / span
    hi, hs, vi, vs, label = VIEWS[vn]
    ch, cv = c[hi], c[vi]

    def px(h, v):
        return W / 2 + (h - ch) * k * hs, H / 2 - (v - cv) * k * vs

    lo_h, hi_h = ch - span / 2, ch + span / 2
    lo_v, hi_v = cv - span / 2, cv + span / 2
    t = math.floor(min(lo_h, lo_v) * 4) / 4
    end = max(hi_h, hi_v)
    while t <= end + 0.01:
        major = abs(t - round(t)) < 1e-6
        half = abs(t * 2 - round(t * 2)) < 1e-6
        col = (120, 120, 140, 255) if major else ((185, 185, 200, 255) if half else (222, 222, 232, 255))
        x0, _ = px(t, 0)
        _, y0 = px(0, t)
        if lo_h - 0.01 <= t <= hi_h + 0.01:
            dr.line([(x0, 0), (x0, H)], fill=col, width=2 if major else 1)
            if half:
                dr.text((x0 + 2, H - 14), "%g" % t, fill=(60, 60, 90, 255), font=FONT)
        if lo_v - 0.01 <= t <= hi_v + 0.01:
            dr.line([(0, y0), (W, y0)], fill=col, width=2 if major else 1)
            if half:
                dr.text((2, y0 - 13), "%g" % t, fill=(60, 60, 90, 255), font=FONT)
        t += 0.25
    bg.alpha_composite(im)
    dr = ImageDraw.Draw(bg)
    # ctx markers
    if rec.get("head_c"):
        h = rec["head_c"]
        x, y = px(h[hi], h[vi])
        r = rec["head_r"] * k
        dr.ellipse([x - r, y - r, x + r, y + r], outline=(255, 0, 120, 255), width=2)
    for key, col in (("tail", (0, 160, 255, 255)), ("wings", (255, 150, 0, 255))):
        if rec.get(key):
            p = rec[key][0]
            x, y = px(p[hi], p[vi])
            dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col)
    dr.text((6, 4), label, fill=(20, 20, 30, 255), font=FONT)
    return bg


pages = []
for body in only:
    row = [grid_view(body, vn) for vn in ("side", "top", "front")]
    W, H = row[0].size
    page = Image.new("RGBA", (W * 3, H + 28), (255, 255, 255, 255))
    ImageDraw.Draw(page).text((8, 4), body, fill=(0, 0, 0, 255), font=BIG)
    for i, im in enumerate(row):
        page.paste(im, (i * W, 28))
    pages.append((body, page))
for i in range(0, len(pages), 2):
    pair = pages[i:i + 2]
    W = pair[0][1].size[0]
    H = sum(p.size[1] for _, p in pair)
    out = Image.new("RGB", (W, H), (255, 255, 255))
    y = 0
    for _, p in pair:
        out.paste(p.convert("RGB"), (0, y))
        y += p.size[1]
    out.save(os.path.join(D, "page_%02d_%s.png" % (i // 2 + 1, "_".join(b for b, _ in pair))))
print("pages", (len(pages) + 1) // 2)
