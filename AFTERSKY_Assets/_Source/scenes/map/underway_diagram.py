"""
AFTERSKY: schematic subway-style diagram of the Underway (python3 + Pillow).

    python3 _Source/scenes/map/underway_diagram.py
Writes Location_Designs/00_World_Map/00_World_Map_Underway.png (3840x2160)
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import world_data as W

OUT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs/00_World_Map/00_World_Map_Underway.png"
RES = (3840, 2160)
FD = os.path.join(HERE, "fonts")
DJ = "/usr/share/fonts/truetype/dejavu/"
BG, INK, DIM, AMBER, GOLD = (11, 11, 14), (232, 226, 212), (140, 136, 128), (255, 179, 71), (255, 241, 193)


def font(kind, size, weight=None):
    files = {"title": "Cinzel[wght].ttf", "serif": "CormorantGaramond[wght].ttf", "italic": "CormorantGaramond-Italic[wght].ttf"}
    try:
        f = ImageFont.truetype(os.path.join(FD, files[kind]), size)
        if weight:
            f.set_variation_by_axes([weight])
        return f
    except Exception:
        return ImageFont.truetype(os.path.join(DJ, "DejaVuSerif.ttf"), size)


def sans(size, bold=False):
    return ImageFont.truetype(os.path.join(DJ, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


im = Image.new("RGB", RES, BG)
d = ImageDraw.Draw(im)
# faint ghost of the surface: region names where they lie, very dim
for x in range(0, RES[0], 120):
    d.line((x, 0, x, RES[1]), fill=(16, 16, 20), width=1)
for y in range(0, RES[1], 120):
    d.line((0, y, RES[0], y), fill=(16, 16, 20), width=1)

# schematic station positions (octilinear-ish, same compass layout as the surface)
S = {"rim": (2050, 470), "pass": (1150, 640), "glass": (2950, 640), "dead": (2050, 1000),
     "babel": (1150, 1300), "kindle": (2050, 1300), "rootwild": (2950, 1300), "coast": (500, 1750)}
ROUTE = {  # schematic bends (45/90 degrees) for each hop
    ("pass", "rim"): [(1150, 640), (1320, 470), (2050, 470)],
    ("glass", "rim"): [(2950, 640), (2780, 470), (2050, 470)],
    ("coast", "babel"): [(500, 1750), (950, 1300), (1150, 1300)],
}
OFF = {"lantern": 0, "starfall": 0, "frost": -14, "glass": 14}
# surface ghost labels
for txt, xy in (("FROSTBOUND", (1150, 520)), ("THE WOUND", (2050, 330)), ("GLASSLANDS", (2950, 520)),
                ("OLD BABEL", (1150, 1440)), ("KINDLE", (2050, 1440)), ("ROOTWILD", (2950, 1440)),
                ("DROWNED COAST", (500, 1890)), ("ASH WILDS", (2050, 860))):
    pass   # (ghost surface names dropped: they fought the station notes)


def path(a, b):
    if (a, b) in ROUTE:
        return ROUTE[(a, b)]
    if (b, a) in ROUTE:
        return ROUTE[(b, a)][::-1]
    return [S[a], S[b]]


def shift(pts, o):
    out = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        out.append((p[0] - dy / L * o, p[1] + dx / L * o))
    return out


def sprint(st):
    s = st / W.SPRINT
    return "%d:%02d" % (s // 60, s % 60)


tot = 0.0
for line in W.LINES:
    col = rgb(line["colour"])
    for a, b in zip(line["stops"][:-1], line["stops"][1:]):
        pts = shift(path(a, b), OFF[line["key"]])
        d.line(pts, fill=(0, 0, 0), width=34, joint="curve")
        d.line(pts, fill=col, width=22, joint="curve")
        # tunnel length (straight tunnels between the real station positions)
        L = W.dist(W.STATIONS[a]["pos"], W.STATIONS[b]["pos"])
        tot += L
        mid = pts[len(pts) // 2] if len(pts) > 2 else ((pts[0][0] + pts[1][0]) / 2, pts[0][1] / 2 + pts[1][1] / 2)
        if len(pts) > 2:
            mid = ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2)
        lab = "%s studs · %s" % (format(int(round(L, -1)), ","), sprint(L))
        vertical = abs(pts[-1][0] - pts[-2][0]) < 5
        if (a, b) == ("coast", "babel"):
            mid = (730, 1530)
        if (a, b) == ("coast", "babel"):
            ox, oy, an = -20, 0, "rm"
        elif vertical:
            ox, oy, an = (-34 if line["key"] != "starfall" else 40), 0, ("rm" if line["key"] != "starfall" else "lm")
        else:
            ox, oy, an = 0, -38 if line["key"] in ("frost", "lantern") else 40, "mm"
        d.text((mid[0] + ox, mid[1] + oy), lab, font=sans(26, True), fill=col, anchor=an, stroke_width=5, stroke_fill=BG)

INTER = {k for k in S if sum(k in ln["stops"] for ln in W.LINES) > 1}
LAB = {"rim": (0, -78, "mm"), "pass": (-60, 0, "rm"), "glass": (60, 0, "lm"), "dead": (60, 0, "lm"),
       "babel": (0, 74, "mm"), "kindle": (0, 74, "mm"), "rootwild": (0, 74, "mm"), "coast": (0, 74, "mm")}
for k, (x, y) in S.items():
    st = W.STATIONS[k]
    if k == "dead":
        d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=(20, 20, 24), outline=DIM, width=8)
        d.line((x - 15, y - 15, x + 15, y + 15), fill=DIM, width=6)
        d.line((x - 15, y + 15, x + 15, y - 15), fill=DIM, width=6)
    elif k in INTER:
        d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=INK, outline=(0, 0, 0), width=6)
        d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=BG)
    else:
        d.ellipse((x - 32, y - 32, x + 32, y + 32), fill=INK, outline=(0, 0, 0), width=6)
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=BG)
    ox, oy, an = LAB[k]
    d.text((x + ox, y + oy), st["name"].upper(), font=font("title", 46, 700), fill=INK if k != "dead" else DIM, anchor=an,
           stroke_width=6, stroke_fill=BG)
    dy2 = 46 if an != "mm" or oy > 0 else -46
    note = st["note"].split(" (")[0].split(";")[0] if k in ("dead",) else st["note"]
    d.text((x + ox, y + oy + (40 if oy >= 0 else -44)), "depth %d studs · %s" % (st["depth"], note),
           font=font("italic", 30, 600), fill=DIM, anchor=an, stroke_width=4, stroke_fill=BG)

# title block
d.text((140, 110), "THE UNDERWAY", font=font("title", 110, 800), fill=INK)
d.text((146, 250), "the old metro under everything — dark, fast, full of Forgotten", font=font("italic", 54, 600), fill=GOLD)
d.text((146, 322), "LV 100–300  ·  PVP ON  ·  the quickest way between regions, if you know the lines",
       font=sans(30, True), fill=AMBER)
# legend + facts (right column)
lx, ly = 2900, 1560
d.rounded_rectangle((lx - 50, ly - 60, RES[0] - 90, RES[1] - 90), radius=16, outline=(70, 66, 60), width=2, fill=(15, 15, 19))
d.text((lx, ly - 20), "LINES", font=font("title", 40, 700), fill=AMBER)
ly += 40
for line in W.LINES:
    col = rgb(line["colour"])
    d.line((lx, ly + 20, lx + 90, ly + 20), fill=col, width=18)
    term = " – ".join(W.STATIONS[s]["name"] for s in (line["stops"][0], line["stops"][-1]))
    d.text((lx + 120, ly + 20), "%s   %s" % (line["name"], term), font=font("serif", 34, 700), fill=INK, anchor="lm")
    ly += 56
ly += 10
for t in ("Tunnel lengths are straight-line between stations;",
          "times are at base sprint, 26 studs/s.",
          "Network: %s studs of tunnel, 8 stations." % format(int(round(tot, -2)), ","),
          "Line names are working names (not in the GDD)."):
    d.text((lx, ly), t, font=font("italic", 30, 500), fill=DIM)
    ly += 38
# bottom-left: who lives down here (GDD bestiary)
bx, by = 140, 1980
d.text((bx, by), "Down here: Tunnel Rat Swarms (100–150) · Echo Bats (120–180) · Signal Wraiths (160–230) · Train Ghouls (200–270) · "
       "the Stationmaster (250–300) · BOSS: The Last Train (300), a ghost train you fight on, inside and on top of.",
       font=font("italic", 34, 600), fill=DIM)
d.rectangle((40, 40, RES[0] - 41, RES[1] - 41), outline=(70, 66, 60), width=2)
d.rectangle((54, 54, RES[0] - 55, RES[1] - 55), outline=(40, 38, 36), width=1)
im.save(OUT, optimize=True)
print("underway ->", OUT, "network", round(tot))
