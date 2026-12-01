"""Compose location design sheets from renders + sheet.json (normal python3 + Pillow).

  python3 _Source/scenes/make_sheets.py              # every Location_Designs/<NN>_<Name>/sheet.json
  python3 _Source/scenes/make_sheets.py 03_Old_Babel  # one location

sheet.json fields:
  title, epithet, levels, pvp, map_position, summary,
  landmarks [str], palette [{"hex": "8a4a2a", "name": "Rust"}], lighting_weather, gameplay [str],
  asset_kits [str folder paths], shots [{"file": "03_Old_Babel_A.png", "caption": "..."}]  (2-3 shots, first = hero)
Writes Location_Designs/<NN>_<Name>/<NN>_<Name>_DesignSheet.png (2560x1800).
"""
import os, sys, json, glob, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs"
FD = "/usr/share/fonts/truetype/dejavu/"


def font(size, bold=False, serif=False):
    names = ["DejaVuSerif-Bold.ttf" if serif and bold else "DejaVuSerif.ttf" if serif else
             "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    for n in names:
        p = os.path.join(FD, n)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


BG = (14, 14, 17)
PANEL = (24, 24, 29)
INK = (226, 220, 206)
DIM = (150, 146, 138)
AMBER = (255, 179, 71)
LINE = (60, 58, 56)


def wrap(draw, text, xy, width_px, fnt, fill, spacing=6, max_lines=99):
    x, y = xy
    words = text.split()
    line, lines = "", []
    for w in words:
        t = (line + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width_px:
            line = t
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    for ln in lines[:max_lines]:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def fit(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def section(d, x, y, title):
    d.text((x, y), title.upper(), font=font(17, True), fill=AMBER)
    d.line((x, y + 26, x + 60, y + 26), fill=AMBER, width=2)
    return y + 38


def make(folder):
    meta = json.load(open(os.path.join(folder, "sheet.json")))
    W, H = 2560, 1800
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # header
    d.text((60, 40), meta["title"].upper(), font=font(54, True, True), fill=INK)
    tw = d.textlength(meta["title"].upper(), font=font(54, True, True))
    d.text((60 + tw + 28, 64), meta.get("epithet", ""), font=font(24, False, True), fill=DIM)
    tag = f'LV {meta.get("levels", "")}   ·   PVP {meta.get("pvp", "")}   ·   {meta.get("map_position", "")}'
    d.text((62, 112), tag, font=font(20, True), fill=AMBER)
    d.line((60, 150, W - 60, 150), fill=LINE, width=2)
    d.text((W - 60 - d.textlength("AFTERSKY · LOCATION DESIGN", font=font(18, True)), 52),
           "AFTERSKY · LOCATION DESIGN", font=font(18, True), fill=DIM)
    shots = meta.get("shots", [])
    # hero shot
    hx, hy, hw, hh = 60, 180, 1640, 922
    if shots:
        hero = Image.open(os.path.join(folder, shots[0]["file"])).convert("RGB")
        im.paste(fit(hero, hw, hh), (hx, hy))
        d.rectangle((hx, hy, hx + hw - 1, hy + hh - 1), outline=LINE, width=2)
        d.text((hx, hy + hh + 10), shots[0].get("caption", ""), font=font(18), fill=DIM)
    # secondary shots (right column)
    rx, rw = 1740, W - 60 - 1740
    ry = 180
    for s in shots[1:3]:
        sh = int(rw * 9 / 16)
        pic = Image.open(os.path.join(folder, s["file"])).convert("RGB")
        im.paste(fit(pic, rw, sh), (rx, ry))
        d.rectangle((rx, ry, rx + rw - 1, ry + sh - 1), outline=LINE, width=2)
        ry = wrap(d, s.get("caption", ""), (rx, ry + sh + 8), rw, font(17), DIM, 4, 2) + 14
    # text row under the hero: overview (left) + light & weather (right)
    ty = 1160
    d.line((60, ty - 14, W - 60, ty - 14), fill=LINE, width=2)
    yo = section(d, 60, ty, "Overview")
    wrap(d, meta.get("summary", ""), (60, yo), 1180, font(19), INK, 7, 8)
    yl = section(d, 1300, ty, "Light & weather")
    wrap(d, meta.get("lighting_weather", ""), (1300, yl), W - 60 - 1300, font(18), INK, 6, 8)
    # bottom band
    by = 1420
    d.line((60, by - 14, W - 60, by - 14), fill=LINE, width=2)
    colw = (W - 120 - 80) // 4
    cx = [60 + i * (colw + 26) for i in range(4)]
    y = section(d, cx[0], by, "Landmarks")
    for lm in meta.get("landmarks", [])[:8]:
        y = wrap(d, "• " + lm, (cx[0], y), colw, font(17), INK, 3, 2) + 4
    y = section(d, cx[1], by, "Gameplay & layout")
    for g in meta.get("gameplay", [])[:7]:
        y = wrap(d, "• " + g, (cx[1], y), colw, font(17), INK, 3, 3) + 4
    y = section(d, cx[2], by, "Palette")
    pal = meta.get("palette", [])[:8]
    sw = 54
    for i, p in enumerate(pal):
        px = cx[2] + (i % 4) * (sw + 46)
        py = y + (i // 4) * (sw + 52)
        c = tuple(int(p["hex"].lstrip("#")[k:k + 2], 16) for k in (0, 2, 4))
        d.rectangle((px, py, px + sw, py + sw), fill=c, outline=LINE)
        d.text((px, py + sw + 6), p.get("name", "")[:12], font=font(14), fill=DIM)
        d.text((px, py + sw + 24), "#" + p["hex"].lstrip("#").upper(), font=font(13), fill=DIM)
    y = section(d, cx[3], by, "Build with (asset pack)")
    for a in meta.get("asset_kits", [])[:12]:
        y = wrap(d, a, (cx[3], y), colw, font(16), INK, 3, 2) + 3
    out = os.path.join(folder, os.path.basename(folder) + "_DesignSheet.png")
    im.save(out, optimize=True)
    print("sheet ->", out)


if __name__ == "__main__":
    targets = sys.argv[1:] or sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "*")) if os.path.isdir(p))
    for t in targets:
        f = os.path.join(ROOT, t)
        if os.path.exists(os.path.join(f, "sheet.json")):
            make(f)
