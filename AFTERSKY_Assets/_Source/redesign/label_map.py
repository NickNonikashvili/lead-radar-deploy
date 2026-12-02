"""Label the painted v3 world map and export Roblox tiles.
    python3 _Source/redesign/label_map.py
Writes Redesign_v3/Art/Map/AFTERSKY_World_Map_v3.png (3072x2048, labelled), Map/tiles/map_rX_cY.png (unlabelled,
1024x1024 each, 3x2) and Map/map_labels.json (normalized label positions for the in-game UI)."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/map")
import world_data as Wd

R = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
M = R + "Redesign_v3/Art/Map/"
FONTS = R + "_Source/scenes/map/fonts/"
X0, X1, Y0, Y1 = -11000, 9800, -3900, 9970          # must match map_sketch.py
src = Image.open(M + "map_painted.png").convert("RGB")
S = 2
W, H = src.width * S, src.height * S
big = src.resize((W, H), Image.LANCZOS)
os.makedirs(M + "tiles", exist_ok=True)
for cy in range(2):
    for cx in range(3):
        big.crop((cx * 1024, cy * 1024, cx * 1024 + 1024, cy * 1024 + 1024)).save(M + "tiles/map_r%d_c%d.png" % (cy, cx))


def P(x, y):
    return ((x - X0) / (X1 - X0), (Y1 - y) / (Y1 - Y0))


def font(name, size, wght=None):
    f = ImageFont.truetype(FONTS + name, int(size))
    if wght:
        try:
            f.set_variation_by_axes([wght])
        except Exception:
            pass
    return f


F_REG = font("Cinzel[wght].ttf", 30 * S, 700)
F_SMALL = font("Cinzel[wght].ttf", 22 * S, 600)
F_PILL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 11 * S)
F_TITLE = font("Cinzel[wght].ttf", 30 * S, 800)
F_SUB = font("CormorantGaramond-Italic[wght].ttf", 17 * S, 500)
PVP = {"Off": (110, 200, 120), "On": (255, 180, 70), "Deadzone": (240, 80, 70), "Haven": (110, 200, 120)}
LABELS = [  # name, map x, y, levels, pvp, label offset (px at 1x)
    ("The Frostbound Reach", -5000, 6900, "LV 250-600", "On", (0, 0)),
    ("The Wound", 0, 7500, "LV 500-1,200", "Deadzone", (0, 130)),
    ("The Skyfall Isles", 0, 7500, "LV 900-2,000", "Deadzone", (0, -150)),
    ("The Glasslands", 4800, 6100, "LV 150-400", "On", (0, 0)),
    ("Old Babel", -3500, 1250, "LV 15-80", "On", (0, -125)),
    ("The Rootwild", 4000, 800, "LV 40-150", "On", (0, 118)),
    ("The Drowned Coast", -6500, -900, "LV 60-200", "On", (0, 105)),
    ("Kindle", 0, 0, "HAVEN", "Haven", (95, -10)),
    ("The Graveyard of Trucks", 0, -1800, "LV 1-15", "Off", (0, 42)),
    ("The Ash Sea", -9500, 3500, "", "", (0, 0)),
]
img = big.convert("RGBA")
lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
d = ImageDraw.Draw(lay)
out = []


def text_c(x, y, t, f, fill, shadow=(0, 0, 0, 210), sh=3):
    w = d.textlength(t, font=f)
    sl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sl).text((x - w / 2, y), t, font=f, fill=shadow)
    lay.alpha_composite(sl.filter(ImageFilter.GaussianBlur(sh * S)))
    d.text((x - w / 2, y), t, font=f, fill=fill, stroke_width=2 * S, stroke_fill=(20, 16, 12, 230))
    return w


for name, x, y, lv, pvp, off in LABELS:
    u, v = P(x, y)
    px, py = u * W + off[0] * S, v * H + off[1] * S
    small = name in ("The Ash Sea", "The Graveyard of Trucks")
    f = F_SMALL if small else F_REG
    col = (205, 225, 245, 255) if name == "The Ash Sea" else (250, 244, 228, 255)
    text_c(px, py - 20 * S, name.upper() if small else " ".join(name.upper()).replace("   ", "     "), f, col)
    if lv:
        pc = PVP.get(pvp, (220, 220, 220))
        tag = "HAVEN  ·  SAFE" if pvp == "Haven" else "%s  ·  %s" % (lv, "PVP " + pvp.upper() if pvp in ("On", "Off") else pvp.upper())
        tw = d.textlength(tag, font=F_PILL)
        bx0, by0 = px - tw / 2 - 12 * S, py + 22 * S
        d.rounded_rectangle([bx0, by0, bx0 + tw + 24 * S, by0 + 24 * S], radius=12 * S, fill=(15, 14, 18, 200), outline=pc + (255,), width=2 * S)
        d.text((bx0 + 12 * S, by0 + 5 * S), tag, font=F_PILL, fill=pc + (255,))
    out.append(dict(name=name, u=round((px / W), 4), v=round((py / H), 4), levels=lv, pvp=pvp))
# title cartouche
tx, ty = 0.083 * W, 0.075 * H
d.rounded_rectangle([tx - 112 * S, ty - 40 * S, tx + 112 * S, ty + 36 * S], radius=20 * S, fill=(12, 12, 16, 205), outline=(240, 200, 120, 255), width=2 * S)
text_c(tx, ty - 34 * S, "AFTERSKY", F_TITLE, (250, 240, 215, 255))
text_c(tx, ty + 6 * S, "The World After", F_SUB, (240, 210, 150, 255), sh=1)
# legend
lx, ly = 0.80 * W, 0.885 * H
d.rounded_rectangle([lx - 20 * S, ly - 40 * S, lx + 300 * S, ly + 85 * S], radius=20 * S, fill=(12, 12, 16, 200), outline=(255, 255, 255, 60), width=S)
items = [((110, 200, 120), "Safe (no PvP)"), ((255, 180, 70), "Open PvP"), ((240, 80, 70), "Deadzone: PvP, double rewards"),
         ((255, 255, 255), "Underway station"), ((170, 80, 230), "Starfall Rift (can open anywhere)")]
for i, (c, t) in enumerate(items):
    yy = ly - 28 * S + i * 22 * S
    d.ellipse([lx, yy + 3 * S, lx + 12 * S, yy + 15 * S], fill=c + (255,), outline=(0, 0, 0, 255))
    d.text((lx + 22 * S, yy), t, font=F_PILL, fill=(235, 232, 224, 255))
img.alpha_composite(lay)
img.convert("RGB").save(M + "AFTERSKY_World_Map_v3.png", optimize=True)
json.dump(dict(frame=dict(x0=X0, x1=X1, y0=Y0, y1=Y1, note="map x = Roblox X, map y = -Roblox Z; u,v are 0..1 of the image"),
               tiles=dict(cols=3, rows=2, size=1024, files="tiles/map_r{row}_c{col}.png"), labels=out), open(M + "map_labels.json", "w"), indent=1)
print("labelled map + tiles written")
