"""
AFTERSKY world map: labels over the terrain render (python3 + Pillow + numpy).

    python3 _Source/scenes/map/label_map.py
Reads  Location_Designs/00_World_Map/00_World_Map_Terrain.png (+ the height bake for label heights)
Writes Location_Designs/00_World_Map/00_World_Map.png (3840x2160)
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import world_data as W

OUTDIR = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs/00_World_Map"
BUILD = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/mapbuild"
RES = (3840, 2160)
FD = os.path.join(HERE, "fonts")
DJ = "/usr/share/fonts/truetype/dejavu/"

INK = (232, 226, 212)
DIM = (170, 164, 152)
AMBER = (255, 179, 71)
GOLD = (255, 241, 193)
SILVER = (156, 199, 255)
BONE = (207, 198, 180)
PVP = {"Off": ((150, 176, 140), "PVP OFF"), "On": (AMBER, "PVP ON"), "Deadzone": ((226, 92, 70), "DEADZONE")}


def font(kind, size, weight=None):
    files = {"title": "Cinzel[wght].ttf", "serif": "CormorantGaramond[wght].ttf",
             "italic": "CormorantGaramond-Italic[wght].ttf"}
    try:
        f = ImageFont.truetype(os.path.join(FD, files[kind]), size)
        if weight:
            f.set_variation_by_axes([weight])
        return f
    except Exception:
        fb = {"title": "DejaVuSerif-Bold.ttf", "serif": "DejaVuSerif.ttf", "italic": "DejaVuSerif-Italic.ttf",
              "sans": "DejaVuSans.ttf", "sansb": "DejaVuSans-Bold.ttf"}
        return ImageFont.truetype(os.path.join(DJ, fb.get(kind, "DejaVuSans.ttf")), size)


def sans(size, bold=False):
    return ImageFont.truetype(os.path.join(DJ, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)


# terrain heights for label anchors
H = np.load(os.path.join(BUILD, "height.npy"))
X0, X1, Y0, Y1 = W.DOMAIN
ST = (X1 - X0) / H.shape[1]


def hz(x, y):
    i = int(np.clip((y - Y0) / ST, 0, H.shape[0] - 1))
    j = int(np.clip((x - X0) / ST, 0, H.shape[1] - 1))
    return max(float(H[i, j]), 0.0)


M = 70                                   # frame margin; the render is inset inside the frame, nothing is cropped
SC = (RES[1] - 2 * M) / RES[1]
XOFF, YOFF = (RES[0] - RES[0] * SC) / 2, M


def P(x, y, z=None):
    px, py = W.project(x, y, hz(x, y) if z is None else z, RES)
    return XOFF + px * SC, YOFF + py * SC


SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUTDIR, "00_World_Map_Terrain.png")
DST = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUTDIR, "00_World_Map.png")
base = Image.open(SRC).convert("RGB")
base = base.resize((int(round(RES[0] * SC)), RES[1] - 2 * M), Image.LANCZOS)
# gentle vignette so the frame and the corner furniture sit on darker ground
yy, xx = np.mgrid[0:RES[1], 0:RES[0]].astype(np.float32)
v = ((xx / RES[0] - 0.5) ** 2 * 1.6 + (yy / RES[1] - 0.5) ** 2 * 2.2)
vig = np.clip(1.0 - 0.55 * np.clip(v - 0.08, 0, None), 0.35, 1.0)
canvas = Image.new("RGB", RES, (12, 12, 14))
canvas.paste(base, (int(round(XOFF)), YOFF))
img = (np.asarray(canvas).astype(np.float32) * vig[..., None]).clip(0, 255).astype(np.uint8)
im = Image.fromarray(img).convert("RGBA")
over = Image.new("RGBA", RES, (0, 0, 0, 0))
d = ImageDraw.Draw(over)


def text(xy, s, f, fill=INK, anchor="mm", halo=4, spacing=0):
    if spacing:
        s = (" " * 0).join(s)
    d.text(xy, s, font=f, fill=fill + (255,) if len(fill) == 3 else fill, anchor=anchor,
           stroke_width=halo, stroke_fill=(8, 8, 10, 215))


def spaced(s, n=1):
    return (" " * n).join(list(s)).replace("   ", "  ")


def badge(cx, cy, pvp, levels, scale=1.0):
    col, lab = PVP[pvp]
    f1, f2 = sans(int(24 * scale), True), sans(int(22 * scale), True)
    lv = ("LV " + levels) if levels not in ("Haven", "—") else levels.upper()
    w1 = d.textlength(lv, font=f2)
    w2 = d.textlength(lab, font=f1)
    pad, gap = 14 * scale, 10 * scale
    tw = w1 + w2 + pad * 4 + gap
    x0, y0 = cx - tw / 2, cy - 19 * scale
    hgt = 38 * scale
    d.rounded_rectangle((x0, y0, x0 + w1 + pad * 2, y0 + hgt), radius=hgt / 2, fill=(14, 14, 18, 215),
                        outline=(200, 194, 180, 150), width=2)
    d.text((x0 + pad + w1 / 2, cy), lv, font=f2, fill=INK + (255,), anchor="mm")
    bx = x0 + w1 + pad * 2 + gap
    if pvp == "Deadzone":
        d.rounded_rectangle((bx, y0, bx + w2 + pad * 2, y0 + hgt), radius=hgt / 2, fill=(20, 8, 8, 235),
                            outline=col + (255,), width=3)
        d.text((bx + pad + w2 / 2, cy), lab, font=f1, fill=col + (255,), anchor="mm")
    else:
        d.rounded_rectangle((bx, y0, bx + w2 + pad * 2, y0 + hgt), radius=hgt / 2, fill=col + (235,))
        d.text((bx + pad + w2 / 2, cy), lab, font=f1, fill=(16, 14, 12, 255), anchor="mm")


def region_label(x, y, name, sub, pvp, levels, size=58, dy=0, z=None, at=None):
    px, py = at if at else P(x, y, z)
    py += dy
    text((px, py), spaced(name.upper()), font("title", size, 700), INK, halo=5)
    if sub:
        text((px, py + size * 0.78), sub, font("italic", int(size * 0.62), 500), DIM, halo=4)
    if pvp:
        badge(px, py + size * (1.55 if sub else 1.05), pvp, levels)


# ---------------------------------------------------------------------------------------------
# Underway (drawn first so labels sit on top)
# ---------------------------------------------------------------------------------------------
def dashed(p0, p1, col, width=7, dash=26, gap=16, offset=(0, 0)):
    x0, y0 = p0[0] + offset[0], p0[1] + offset[1]
    x1, y1 = p1[0] + offset[0], p1[1] + offset[1]
    L = math.hypot(x1 - x0, y1 - y0)
    n = max(1, int(L / (dash + gap)))
    for i in range(n + 1):
        a = i * (dash + gap) / L
        b = min(1.0, (i * (dash + gap) + dash) / L)
        if a >= 1:
            break
        q0 = (x0 + (x1 - x0) * a, y0 + (y1 - y0) * a)
        q1 = (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)
        d.line([q0, q1], fill=(6, 6, 8, 200), width=width + 6)
        d.line([q0, q1], fill=col + (240,), width=width)


SPX = {k: P(*s["pos"]) for k, s in W.STATIONS.items()}
pair_count = {}
for li, line in enumerate(W.LINES):
    col = tuple(int(line["colour"][i:i + 2], 16) for i in (0, 2, 4))
    for a, b in zip(line["stops"][:-1], line["stops"][1:]):
        key = tuple(sorted((a, b)))
        k = pair_count.get(key, 0)
        pair_count[key] = k + 1
        p0, p1 = SPX[a], SPX[b]
        nx, ny = -(p1[1] - p0[1]), p1[0] - p0[0]
        nl = math.hypot(nx, ny) or 1
        off = (nx / nl * 9 * k, ny / nl * 9 * k)
        dashed(p0, p1, col, offset=off)
for k, s in W.STATIONS.items():
    px, py = SPX[k]
    if k == "dead":
        d.ellipse((px - 15, py - 15, px + 15, py + 15), fill=(10, 10, 12, 230), outline=(150, 146, 138, 255), width=4)
        d.line((px - 8, py - 8, px + 8, py + 8), fill=(150, 146, 138, 255), width=3)
        d.line((px - 8, py + 8, px + 8, py - 8), fill=(150, 146, 138, 255), width=3)
    else:
        d.ellipse((px - 19, py - 19, px + 19, py + 19), fill=(12, 12, 14, 240), outline=INK + (255,), width=5)
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=INK + (255,))
STATION_LABEL = {"kindle": (-30, 30, "rm"), "babel": (30, 34, "lm"), "coast": (0, 44, "mm"), "rootwild": (-28, 36, "rm"),
                 "glass": (30, 0, "lm"), "pass": (30, 0, "lm"), "rim": (30, 6, "lm"), "dead": (26, 0, "lm")}
for k, s in W.STATIONS.items():
    px, py = SPX[k]
    ox, oy, an = STATION_LABEL[k]
    nm = ("Ⓤ " if False else "") + s["name"] + (" (deepest)" if k == "dead" else "")
    text((px + ox, py + oy), nm, sans(25, True), (210, 206, 196) if k != "dead" else DIM, anchor=an, halo=4)

# ---------------------------------------------------------------------------------------------
# region labels
# ---------------------------------------------------------------------------------------------
region_label(-5300, 6200, "The Frostbound Reach", "snow mountains · the pass of helmets", "On", "250–600", 62)
region_label(0, 0, "The Wound", "where the first star fell", "Deadzone", "500–1,200", 62, at=(2470, 800))
region_label(4700, 6500, "The Glasslands", "a desert turned to glass", "On", "150–400", 62, dy=-20)
region_label(-3500, 1250, "Old Babel", "the sunken megacity", "On", "15–80", 60, z=0, dy=-150)
region_label(3700, 300, "The Rootwild", "forest over a city", "On", "40–150", 62, z=300, dy=120)
region_label(0, 0, "The Drowned Coast", "flooded suburbs · the dead lighthouse", "On", "60–200", 54, at=(610, 1255))
region_label(0, -2150, "The Graveyard of Trucks", "the spawn valley", "Off", "1–15", 50, dy=125)
region_label(0, 0, "Kindle", "the only town · haven", "Off", "Haven", 54, dy=-150, z=120)
# Skyfall Isles above the Wound, Endless Descent at its heart
ix, iy = P(-1150, 7500, 2100)
text((ix, iy - 40), spaced("THE SKYFALL ISLES"), font("title", 40, 700), GOLD, anchor="rm", halo=5)
d.text((ix - 4, iy + 2), "floating 1,100–2,300 above the Wound", font=font("italic", 30, 600), fill=GOLD + (255,), anchor="rm",
       stroke_width=4, stroke_fill=(8, 8, 10, 215))
badge(ix - 160, iy + 46, "Deadzone", "900–2,000", 0.85)
ex, ey = P(0, 7500, W.WOUND["floor_z"])
text((2470, 405), "The Endless Descent — the shaft at its heart", font("italic", 34, 600), GOLD, anchor="lm", halo=4)
badge(2470 + 150, 452, "Deadzone", "1,500+", 0.75)
d.line((2462, 405, ex + 14, ey), fill=GOLD + (200,), width=2)
# the Ash Sea
sx, sy = P(-9300, 3500, 0)
text((sx, sy), spaced("THE  ASH  SEA", 1), font("title", 70, 500), (150, 158, 164), halo=3)
text((sx, sy + 58), "grey water, drifting ash · the western edge of the world", font("italic", 34, 500), (130, 136, 140), halo=3)

# ---------------------------------------------------------------------------------------------
# landmarks + spot heights
# ---------------------------------------------------------------------------------------------
LM = {"lantern": (40, 34, "lm"), "world_tree": (60, -60, "lm"), "lighthouse": (-34, 10, "rm"),
      "broadcast": (34, -30, "lm"), "observatory": (34, -26, "lm"), "sky_ship": (34, 20, "lm"),
      "pass": (-34, 26, "rm"), "colosseum": None, "waking_cab": (-30, 0, "rm"), "descent": None}
for k, (ox_oy) in LM.items():
    if ox_oy is None:
        continue
    lm = W.LANDMARKS[k]
    x, y = lm["pos"]
    z = hz(x, y) + (lm.get("height", 0) * 0.85 if k == "world_tree" else 0)
    px, py = P(x, y, z)
    s = 11
    col = AMBER if k == "lantern" else INK
    d.polygon([(px, py - s), (px + s, py), (px, py + s), (px - s, py)], fill=col + (255,), outline=(10, 10, 12, 255))
    ox, oy, an = ox_oy
    text((px + ox, py + oy), lm["label"], font("italic", 34, 600), col, anchor=an, halo=4)
for (x, y), lab in W.SPOT_HEIGHTS:
    px, py = P(x, y)
    d.polygon([(px, py - 9), (px + 8, py + 6), (px - 8, py + 6)], fill=(20, 20, 22, 230), outline=BONE + (255,))
    text((px + 12, py + 18), lab, sans(20), BONE, anchor="lm", halo=3)


# ---------------------------------------------------------------------------------------------
# Starfall rift icons
# ---------------------------------------------------------------------------------------------
def rift(px, py, s=1.0):
    pts = [(0, -34), (7, -14), (3, -4), (10, 10), (2, 34), (-6, 12), (-2, 2), (-9, -12)]
    pts = [(px + x * s, py + y * s) for x, y in pts]
    d.polygon(pts, fill=(255, 255, 255, 255))
    inner = [(px + x * s * 0.55, py + y * s * 0.8) for x, y in [(0, -34), (7, -14), (3, -4), (10, 10), (2, 34),
                                                                    (-6, 12), (-2, 2), (-9, -12)]]
    d.polygon(inner, fill=(0, 0, 0, 255))


for (x, y) in W.RIFT_ICONS:
    rift(*P(x, y), 1.0)

# ---------------------------------------------------------------------------------------------
# furniture: title, legend, compass + moon, scale bar, frame
# ---------------------------------------------------------------------------------------------


def panel(box, alpha=200):
    d.rounded_rectangle(box, radius=14, fill=(10, 10, 13, alpha), outline=(120, 114, 104, 200), width=2)
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 7, y0 + 7, x1 - 7, y1 - 7), radius=10, outline=(70, 66, 60, 160), width=1)


# title cartouche (top-left, over the sea)
tb = (XOFF + 30, M + 30, XOFF + 1150, M + 290)
panel(tb, 205)
text(((tb[0] + tb[2]) / 2, tb[1] + 95), "AFTERSKY", font("title", 96, 800), INK, halo=0)
text(((tb[0] + tb[2]) / 2, tb[1] + 180), "—  The World After  —", font("italic", 62, 600), GOLD, halo=0)
text(((tb[0] + tb[2]) / 2, tb[1] + 236), "world map · coordinates in studs · origin = the Lantern of Kindle",
     font("serif", 30, 500), DIM, halo=0)

# legend (bottom-left)
lb = (XOFF + 30, RES[1] - M - 650, XOFF + 900, RES[1] - M - 30)
panel(lb, 215)
lx, ly = lb[0] + 40, lb[1] + 40
d.text((lx, ly), "LEGEND", font=font("title", 40, 700), fill=AMBER + (255,))
ly += 70
for pvp, txt in (("Off", "safe — no player combat"), ("On", "open PvP"), ("Deadzone", "PvP, doubled rewards, no mercy")):
    col, lab = PVP[pvp]
    f1 = sans(22, True)
    w2 = d.textlength(lab, font=f1)
    if pvp == "Deadzone":
        d.rounded_rectangle((lx, ly, lx + w2 + 28, ly + 36), radius=18, fill=(20, 8, 8, 235), outline=col + (255,), width=3)
        d.text((lx + 14 + w2 / 2, ly + 18), lab, font=f1, fill=col + (255,), anchor="mm")
    else:
        d.rounded_rectangle((lx, ly, lx + w2 + 28, ly + 36), radius=18, fill=col + (235,))
        d.text((lx + 14 + w2 / 2, ly + 18), lab, font=f1, fill=(16, 14, 12, 255), anchor="mm")
    d.text((lx + 190, ly + 18), txt, font=font("serif", 32, 600), fill=INK + (255,), anchor="lm")
    ly += 52
ly += 8
d.text((lx, ly), "THE UNDERWAY  ·  LV 100–300  ·  PVP ON", font=sans(22, True), fill=DIM + (255,))
ly += 42
for i, line in enumerate(W.LINES):
    col = tuple(int(line["colour"][j:j + 2], 16) for j in (0, 2, 4))
    cx_ = lx + (i % 2) * 410
    cy_ = ly + (i // 2) * 44
    for k_ in range(3):
        d.line((cx_ + k_ * 30, cy_ + 16, cx_ + k_ * 30 + 20, cy_ + 16), fill=col + (255,), width=7)
    d.text((cx_ + 100, cy_ + 16), line["name"], font=font("serif", 32, 600), fill=INK + (255,), anchor="lm")
ly += 98
d.ellipse((lx + 22, ly, lx + 50, ly + 28), fill=(12, 12, 14, 240), outline=INK + (255,), width=4)
d.ellipse((lx + 31, ly + 9, lx + 41, ly + 19), fill=INK + (255,))
d.text((lx + 100, ly + 14), "metro station (underground)", font=font("serif", 32, 600), fill=INK + (255,), anchor="lm")
ly += 50
d.polygon([(lx + 36, ly + 2), (lx + 48, ly + 14), (lx + 36, ly + 26), (lx + 24, ly + 14)], fill=INK + (255,))
d.text((lx + 100, ly + 14), "landmark", font=font("serif", 32, 600), fill=INK + (255,), anchor="lm")
d.polygon([(lx + 470, ly + 3), (lx + 480, ly + 22), (lx + 460, ly + 22)], fill=(20, 20, 22, 230), outline=BONE + (255,))
d.text((lx + 500, ly + 14), "spot height (studs)", font=font("serif", 32, 600), fill=INK + (255,), anchor="lm")
ly += 58
rift(lx + 36, ly + 22, 0.75)
d.text((lx + 100, ly + 6), "Starfall Rift — tears open ANYWHERE", font=font("serif", 32, 700), fill=INK + (255,), anchor="lm")
d.text((lx + 100, ly + 40), "lv any · PvP on · monsters scale to whoever enters", font=font("italic", 28, 500),
       fill=DIM + (255,), anchor="lm")

# scale bar (bottom, right of the legend) — exact east-west; north-south is foreshortened by the tilt
s = RES[0] / W.CAM_ORTHO_W
sbx, sby = RES[0] - XOFF - 60 - 4 * 1000 * s * SC - 120, M + 95
panel((sbx - 40, sby - 70, RES[0] - XOFF - 30, sby + 95), 200)
seg = 1000 * s * SC
for i in range(4):
    d.rectangle((sbx + i * seg, sby, sbx + (i + 1) * seg, sby + 16), fill=(INK if i % 2 == 0 else (30, 30, 34)) + (255,),
                outline=INK + (255,), width=2)
    text((sbx + i * seg, sby - 26), f"{i * 1000:,}", sans(22, True), INK, halo=3)
text((sbx + 4 * seg, sby - 26), "4,000 studs", sans(22, True), INK, halo=3)
text((sbx, sby + 42), "exact east–west · north–south shortened ×%.2f by the view tilt" % math.sin(math.radians(W.CAM_ELEV)),
     font("italic", 28, 500), DIM, anchor="lm", halo=3)
text((sbx, sby + 74), "sprint 26 studs/s: 1,000 studs = 38 s", font("italic", 28, 500), DIM, anchor="lm", halo=3)

# compass (right edge) + the broken moon in the ESE
ccx, ccy = RES[0] - XOFF - 250, RES[1] - M - 420
R1 = 120
d.ellipse((ccx - R1 - 34, ccy - R1 - 34, ccx + R1 + 34, ccy + R1 + 34), fill=(10, 10, 13, 190), outline=(120, 114, 104, 200), width=2)
d.ellipse((ccx - R1 + 10, ccy - R1 + 10, ccx + R1 - 10, ccy + R1 - 10), outline=(90, 86, 80, 200), width=1)
for ang, L_, w_ in ((0, R1, 26), (90, R1 * 0.72, 18), (180, R1 * 0.72, 18), (270, R1 * 0.72, 18),
                    (45, R1 * 0.45, 12), (135, R1 * 0.45, 12), (225, R1 * 0.45, 12), (315, R1 * 0.45, 12)):
    a = math.radians(ang)
    tip = (ccx + math.sin(a) * L_, ccy - math.cos(a) * L_)
    l_ = (ccx + math.sin(a - math.pi / 2) * w_ * 0.5, ccy - math.cos(a - math.pi / 2) * w_ * 0.5)
    r_ = (ccx + math.sin(a + math.pi / 2) * w_ * 0.5, ccy - math.cos(a + math.pi / 2) * w_ * 0.5)
    d.polygon([tip, l_, (ccx, ccy)], fill=(INK if ang == 0 else BONE) + (255,))
    d.polygon([tip, r_, (ccx, ccy)], fill=(60, 58, 54, 255))
for lab, ang in (("N", 0), ("E", 90), ("S", 180), ("W", 270)):
    a = math.radians(ang)
    text((ccx + math.sin(a) * (R1 + 14), ccy - math.cos(a) * (R1 + 14)), lab, font("title", 34 if lab != "N" else 44, 800),
         AMBER if lab == "N" else INK, halo=4)
# moon arrow toward ESE (112.5 deg)
a = math.radians(W.MOON_BEARING)
m0 = (ccx + math.sin(a) * (R1 + 44), ccy - math.cos(a) * (R1 + 44))
m1 = (ccx + math.sin(a) * (R1 + 120), ccy - math.cos(a) * (R1 + 120))
d.line([m0, m1], fill=SILVER + (230,), width=4)
for i, (ox, oy, r) in enumerate(((-26, -4, 15), (2, 10, 12), (26, -8, 13))):
    cxm, cym = m1[0] + 26 + ox * 0.9, m1[1] + 30 + oy
    poly = [(cxm + r * math.cos(t) * (1 + 0.25 * math.sin(3 * t + i)), cym + r * math.sin(t) * (1 + 0.2 * math.cos(2 * t + i)))
            for t in np.linspace(0, 2 * math.pi, 9)[:-1]]
    d.polygon(poly, fill=(214, 220, 232, 255), outline=SILVER + (255,))
text((RES[0] - XOFF - 40, ccy + R1 + 100), "the broken moon always hangs ESE, 25–35° up", font("italic", 32, 600), SILVER, anchor="rm", halo=4)
text((RES[0] - XOFF - 40, ccy + R1 + 140), "the Wound's white-gold glow marks the north", font("italic", 32, 600), GOLD, anchor="rm", halo=4)

im = Image.alpha_composite(im, over)
# frame
fr = ImageDraw.Draw(im)
FX0, FX1 = XOFF, RES[0] - XOFF
fr.rectangle((FX0 - 14, M - 14, FX1 + 14, RES[1] - M + 14), outline=(150, 142, 128, 255), width=3)
fr.rectangle((FX0 - 4, M - 4, FX1 + 4, RES[1] - M + 4), outline=(70, 66, 60, 255), width=1)
for cx_, cy_ in ((FX0 - 14, M - 14), (FX1 + 14, M - 14), (FX0 - 14, RES[1] - M + 14), (FX1 + 14, RES[1] - M + 14)):
    fr.polygon([(cx_, cy_ - 16), (cx_ + 16, cy_), (cx_, cy_ + 16), (cx_ - 16, cy_)], fill=(200, 190, 170, 255))
# edge coordinate ticks (every 2,000 studs east-west)
ft = sans(18)
for x in range(-12000, 9000, 2000):
    px, _ = P(x, 0, 0)
    if FX0 + 20 < px < FX1 - 20:
        fr.line((px, M - 14, px, M - 4), fill=(150, 142, 128, 255), width=2)
        fr.text((px, M - 26), f"x {x:+,}".replace("+0", "0"), font=ft, fill=(150, 142, 128, 255), anchor="ms")
im.convert("RGB").save(DST, optimize=True)
print("labelled map ->", DST)
