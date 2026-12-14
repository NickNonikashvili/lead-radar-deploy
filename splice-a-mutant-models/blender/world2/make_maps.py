"""
Top-down, to-scale maps of the redesigned world (Pillow only).

    python make_maps.py OUTDIR

Writes Map_SpliceLab.png, Map_Simulator.png, Map_Wilds.png and Map_World.png into OUTDIR.
Everything is drawn from layout.py.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout as L  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TITAN = os.path.join(HERE, "..", "fonts", "TitanOne-Regular.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INTER_REG = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

COL = dict(
    sea=(36, 92, 112), sea2=(30, 80, 98), beach=(205, 189, 143), grass=(84, 132, 72), grass2=(74, 120, 64),
    slab=(184, 178, 166), slabdark=(140, 134, 122), inlay=(47, 125, 120), ink=(28, 30, 40), white=(244, 242, 236),
    garden=(98, 150, 80), wall=(60, 66, 80), plot=(118, 112, 102), crater=(58, 52, 60),
    Crystal=(150, 210, 230), Goo=(70, 110, 60), Vault=(196, 168, 110), Frost=(222, 234, 240), Rift=(70, 56, 120),
    Chest=(96, 140, 80), Shore=(214, 196, 146), Jungle=(52, 104, 62), Ember=(74, 62, 64), Bog=(30, 74, 50),
    Storm=(58, 74, 112),
)
DISTRICT = {  # wayfinding colour of each district (also its accent colour on the buildings)
    "Hub": (46, 242, 255), "Gateway": (46, 242, 255), "Labs": (125, 255, 106), "Market": (125, 255, 106),
    "Lucky": (255, 201, 61), "Fame": (176, 77, 255), "Hatchery": (255, 122, 217), "Dock": (61, 123, 255),
}
KIND_FILL = dict(feature=(232, 228, 216), station=(255, 255, 255), climb=(46, 242, 255), decor=(40, 70, 44),
                 wall=(60, 66, 80), breakable=(255, 255, 255), secret=(255, 61, 184), bridge=(150, 120, 90),
                 dock=(130, 96, 66))


def font(size, bold=True, titan=False):
    try:
        return ImageFont.truetype(TITAN if titan else (INTER if bold else INTER_REG), size)
    except Exception:
        return ImageFont.load_default()


class Canvas:
    def __init__(self, x0, x1, z0, z1, ppu, margin=60, title=None):
        self.x0, self.z0, self.ppu, self.m = x0, z0, ppu, margin
        self.top = 90 if title else 0
        w = int((x1 - x0) * ppu) + 2 * margin
        h = int((z1 - z0) * ppu) + 2 * margin + self.top
        self.img = Image.new("RGB", (w, h), COL["sea"])
        self.d = ImageDraw.Draw(self.img, "RGBA")
        for yy in range(0, h, 6):                 # soft sea banding
            self.d.line([(0, yy), (w, yy)], fill=COL["sea2"] + (60,), width=1)
        if title:
            self.d.rectangle([0, 0, w, self.top], fill=(20, 24, 32))
            self.d.text((margin, 18), title, font=font(46, titan=True), fill=COL["white"])

    def p(self, x, z):
        return ((x - self.x0) * self.ppu + self.m, (z - self.z0) * self.ppu + self.m + self.top)

    def poly(self, pts, fill, outline=None, width=1):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=outline)
        if outline and width > 1:
            pp = [self.p(*q) for q in pts]
            self.d.line(pp + [pp[0]], fill=outline, width=width)

    def circle(self, c, r, fill=None, outline=None, width=1):
        x, y = self.p(*c)
        rr = r * self.ppu
        self.d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=fill, outline=outline, width=width)

    def text(self, x, z, s, size=16, fill=None, anchor="mm", bold=True, stroke=3, titan=False):
        self.d.text(self.p(x, z), s, font=font(size, bold, titan), fill=fill or COL["white"], anchor=anchor,
                    stroke_width=stroke, stroke_fill=COL["ink"])

    def scalebar(self, studs, x=None, y=None):
        x = self.m if x is None else x
        y = self.img.height - 34 if y is None else y
        L_ = studs * self.ppu
        self.d.rectangle([x, y, x + L_, y + 8], fill=COL["white"], outline=COL["ink"])
        self.d.rectangle([x, y, x + L_ / 2, y + 8], fill=COL["ink"])
        self.d.text((x + L_ + 10, y + 4), "%d studs" % studs, font=font(18), fill=COL["white"], anchor="lm",
                    stroke_width=2, stroke_fill=COL["ink"])

    def north(self):
        x, y = self.img.width - self.m - 10, self.top + self.m + 10
        self.d.polygon([(x, y - 26), (x - 12, y + 10), (x, y + 2), (x + 12, y + 10)], fill=COL["white"],
                       outline=COL["ink"])
        self.d.text((x, y + 26), "N", font=font(20), fill=COL["white"], anchor="mm", stroke_width=2,
                    stroke_fill=COL["ink"])


def rect_pts(x, z, w, d, yaw):
    a = math.radians(yaw)
    fx, fz = math.sin(a), -math.cos(a)          # front
    rx, rz = -fz, fx                            # right
    out = []
    for sw, sd in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        out.append((x + rx * sw * w / 2 + fx * sd * d / 2, z + rz * sw * w / 2 + fz * sd * d / 2))
    return out


def draw_floors(cv, island):
    for f in sorted(L.FLOORS, key=lambda f: f.get("layer", 0)):    # higher layers on top, as in the game
        if f["island"] != island:
            continue
        if f["kind"] == "circle" and f["r"] > 1 and f.get("half") == "north":
            for rr, col in ((f["r"] + 1.2, COL["slabdark"]), (f["r"], COL["slab"])):
                cv.poly([L.compass(f["c"], rr, a) for a in range(-90, 91, 6)], col)
        elif f["kind"] == "circle" and f["r"] > 1:
            cv.circle(f["c"], f["r"] + 1.2, fill=COL["slabdark"])
            cv.circle(f["c"], f["r"], fill=COL["slab"])
            if f.get("inlay"):
                cv.circle(f["c"], f["r"] * 0.42, outline=COL["inlay"], width=max(2, int(cv.ppu * 1.2)))
        elif f["kind"] == "rect":
            cv.poly([(f["x0"] - 1, f["z0"] - 1), (f["x1"] + 1, f["z0"] - 1), (f["x1"] + 1, f["z1"] + 1),
                     (f["x0"] - 1, f["z1"] + 1)], COL["slabdark"])
            cv.poly([(f["x0"], f["z0"]), (f["x1"], f["z0"]), (f["x1"], f["z1"]), (f["x0"], f["z1"])], COL["slab"])
        elif f["kind"] == "path":
            pp = [cv.p(*q) for q in f["pts"]]
            cv.d.line(pp, fill=COL["slabdark"], width=int((f["w"] + 2) * cv.ppu), joint="curve")
            cv.d.line(pp, fill=COL["slab"], width=int(f["w"] * cv.ppu), joint="curve")
        elif f["kind"] == "ring":
            pts = [L.compass(f["c"], f["r"], a) for a in range(int(f["a0"]), int(f["a1"]) + 1, 3)]
            pp = [cv.p(*q) for q in pts]
            cv.d.line(pp, fill=COL["slabdark"], width=int((f["w"] + 2) * cv.ppu), joint="curve")
            cv.d.line(pp, fill=COL["slab"], width=int(f["w"] * cv.ppu), joint="curve")


def draw_places(cv, island, kinds=None, labels=True, label_size=17, skip_models=()):
    items = [p for p in L.PLACE if p["island"] == island and (kinds is None or p["kind"] in kinds)
             and p["model"] not in skip_models]
    order = dict(decor=0, wall=1, bridge=1, dock=1, breakable=2, secret=3, feature=4, station=5, climb=6)
    items.sort(key=lambda p: order.get(p["kind"], 4))
    for p in items:
        fp = p["fp"]
        if not fp:
            continue
        col = KIND_FILL.get(p["kind"], (220, 220, 220))
        acc = DISTRICT.get(p["district"])
        if p["kind"] == "decor":
            if "Tree" in p["model"] or "Giant" in p["model"] or "Palm" in p["model"] or "Mangrove" in p["model"] \
                    or "Pine" in p["model"]:
                cv.circle((p["x"], p["z"]), fp[1] * 1.15, fill=(40, 82, 46, 230), outline=(26, 52, 30))
                cv.circle((p["x"] - fp[1] * 0.25, p["z"] - fp[1] * 0.25), fp[1] * 0.45, fill=(80, 150, 90, 200))
            elif p["model"].startswith("Rock") or "Ridge" in p["model"] or "Cliff" in p["model"]:
                if fp[0] == "rect":
                    cv.poly(rect_pts(p["x"], p["z"], fp[1], fp[2], p["yaw"]), (70, 72, 80), outline=(40, 42, 50))
                else:
                    cv.circle((p["x"], p["z"]), fp[1], fill=(84, 86, 94), outline=(46, 48, 56))
            else:
                cv.circle((p["x"], p["z"]), max(fp[1] * 0.8, 0.8), fill=(52, 90, 56, 220), outline=(30, 56, 34))
            continue
        if p["kind"] == "wall":
            if fp[0] == "rect":
                cv.poly(rect_pts(p["x"], p["z"], fp[1], max(fp[2], 1.4), p["yaw"]), COL["wall"])
            else:
                cv.circle((p["x"], p["z"]), fp[1], fill=COL["wall"])
            continue
        if p["kind"] == "climb":
            cv.circle((p["x"], p["z"]), 1.8, fill=(46, 242, 255, 200), outline=COL["ink"])
            continue
        if p["kind"] == "secret":
            cv.circle((p["x"], p["z"]), 2.2, fill=KIND_FILL["secret"], outline=COL["ink"])
            continue
        if p["kind"] == "breakable":
            cv.circle((p["x"], p["z"]), fp[1], fill=(250, 250, 250, 200), outline=COL["ink"])
            continue
        outline = COL["ink"]
        if fp[0] == "rect":
            pts = rect_pts(p["x"], p["z"], fp[1], fp[2], p["yaw"])
            cv.poly(pts, col, outline=outline, width=2)
            if acc and p["kind"] in ("feature", "station"):
                # front edge in the district colour
                a, b = rect_pts(p["x"], p["z"], fp[1], fp[2], p["yaw"])[0:2]
                cv.d.line([cv.p(*a), cv.p(*b)], fill=acc, width=max(3, int(cv.ppu * 1.4)))
        else:
            cv.circle((p["x"], p["z"]), fp[1], fill=col, outline=outline, width=2)
            if acc and p["kind"] in ("feature", "station"):
                cv.circle((p["x"], p["z"]), fp[1] * 0.55, outline=acc, width=max(3, int(cv.ppu * 1.2)))
        # small arrow: which way the front faces
        if p["kind"] in ("feature", "station") and fp[0] == "rect":
            a = math.radians(p["yaw"])
            fx, fz = math.sin(a), -math.cos(a)
            tip = (p["x"] + fx * (fp[2] / 2 + 3), p["z"] + fz * (fp[2] / 2 + 3))
            cv.d.line([cv.p(p["x"] + fx * fp[2] / 2, p["z"] + fz * fp[2] / 2), cv.p(*tip)], fill=COL["ink"], width=2)
    if labels:
        for p in items:
            if p.get("label"):
                off = 0
                if p["fp"] and p["fp"][0] == "circle":
                    off = p["fp"][1] + 5
                elif p["fp"]:
                    off = 0
                cv.text(p["x"], p["z"] + off, p["label"], size=label_size)


def draw_main(cv, detail=True, labels=True):
    isl = L.ISLANDS[L.MAIN]
    cv.poly(isl["coast"], COL["beach"])
    inner = [(x * 0.955, z * 0.955) for x, z in isl["coast"]]
    cv.poly(inner, COL["grass"])
    # north cliff band
    for i in range(len(isl["coast"])):
        x, z = isl["coast"][i]
        if z < -124:
            cv.circle((x * 0.99, z * 0.99), 6, fill=(70, 74, 84))
    # lab plots: gardens and yards
    for lab in L.LABS:
        lp = lab["lp"]
        cv.poly([lp(0, -L.PLOT_W / 2), lp(0, L.PLOT_W / 2), lp(L.PLOT_D, L.PLOT_W / 2), lp(L.PLOT_D, -L.PLOT_W / 2)],
                (92, 140, 78))
        cv.poly([lp(L.GARDEN_D0, -L.GARDEN_W / 2), lp(L.GARDEN_D0, L.GARDEN_W / 2), lp(L.GARDEN_D1, L.GARDEN_W / 2),
                 lp(L.GARDEN_D1, -L.GARDEN_W / 2)], COL["garden"])
        cv.poly([lp(0, -5), lp(0, 5), lp(L.HOUSE_D0, 5), lp(L.HOUSE_D0, -5)], COL["slab"])      # entrance path
    draw_floors(cv, L.MAIN)
    for z in L.ZONES:
        if z["island"] == L.MAIN and z["kind"] == "meteor" and detail:
            cv.circle(z["c"], z["r"], outline=(255, 160, 60, 150), width=2)
    draw_places(cv, L.MAIN, labels=labels)
    if labels:
        for lab in L.LABS:
            gx, gz = lab["lp"]((L.GARDEN_D0 + L.GARDEN_D1) / 2, 0)
            cv.text(gx, gz, "garden", size=15, fill=(220, 240, 210))
        cv.text(0, -64, "north avenue", size=13, fill=(80, 74, 66), stroke=0, bold=False)
        for sx, nm in ((-1, "lab lane"), (1, "lab lane")):
            cv.text(sx * 93, -40, nm, size=13, fill=(80, 74, 66), stroke=0, bold=False)
        cv.text(0, 104, "Market Square", size=20, fill=COL["white"])
        cv.text(0, 48, "Hatchery Walk", size=14, fill=(80, 74, 66), stroke=0, bold=False)


def main_map(out):
    cv = Canvas(-236, 236, -168, 222, 3.2, margin=40, title="Splice Lab - new layout")
    draw_main(cv)
    cv.scalebar(50)
    cv.north()
    leg = [("district colour = accent on the building", None), ("o  Sky Climb step", (46, 242, 255)),
           ("o  Lost Specimen", (255, 61, 184)), ("o  meteor landing area", (255, 160, 60))]
    y = cv.img.height - 120
    for i, (t, c) in enumerate(leg):
        cv.d.text((cv.img.width - 420, y + i * 24), t, font=font(17), fill=c or COL["white"], stroke_width=2,
                  stroke_fill=COL["ink"])
    cv.img.save(os.path.join(out, "Map_SpliceLab.png"))


def draw_sim(cv, labels=True):
    isl = L.ISLANDS[L.SIM]
    for zid, part in isl["parts"].items():
        cv.poly(part["coast"], COL["beach"])
        inner = [(part["c"][0] + (x - part["c"][0]) * 0.9, part["c"][1] + (z - part["c"][1]) * 0.9)
                 for x, z in part["coast"]]
        cv.poly(inner, COL[part["ground"]])
    for z in L.ZONES:
        if z["island"] == L.SIM:
            cv.circle(z["c"], z["r"], outline=(255, 255, 255, 120), width=2)
    draw_floors(cv, L.SIM)
    draw_places(cv, L.SIM, labels=False)
    if labels:
        for zid, part in isl["parts"].items():
            cv.text(part["c"][0], part["c"][1] - part["r"] - 14, "%s  (%s)" % (part["name"], part["level"]), size=22)
        for p in L.PLACE:
            if p["island"] == L.SIM and p.get("label") in ("Arrival", "Beacon"):
                cv.text(p["x"], p["z"] + 12, p["label"], size=18)


def sim_map(out):
    c = L.SIM_RING_C
    cv = Canvas(c[0] - 280, c[0] + 280, c[1] - 280, c[1] + 290, 2.0, margin=40, title="Mutant Simulator - new layout")
    draw_sim(cv)
    cv.scalebar(50)
    cv.north()
    cv.img.save(os.path.join(out, "Map_Simulator.png"))


def draw_wilds(cv, labels=True):
    isl = L.ISLANDS[L.WILDS]
    cv.poly(isl["coast"], COL["beach"])
    c = isl["centre"]
    for aid, a in isl["areas"].items():
        a0, a1 = a["a0"], a["a1"]
        if a1 < a0:
            a1 += 360
        pts = [c] + [L.compass(c, L.W_R * 0.93, ang) for ang in range(int(a0), int(a1) + 1, 2)]
        cv.poly(pts, COL[a["ground"]])
    cv.circle(c, L.CRATER_R + 6, fill=(70, 72, 80))
    cv.circle(c, L.CRATER_R, fill=COL["crater"])
    for z in L.ZONES:
        if z["island"] == L.WILDS:
            cv.circle(z["c"], z["r"], outline=(255, 255, 255, 110), width=2)
    draw_floors(cv, L.WILDS)
    draw_places(cv, L.WILDS, labels=labels, label_size=15)
    if labels:
        for aid, a in isl["areas"].items():
            x, z = L.compass(c, 150, a["mid"])
            cv.text(x, z, a["label"], size=24)


def wilds_map(out):
    c = L.W_C
    cv = Canvas(c[0] - 270, c[0] + 270, c[1] - 270, c[1] + 270, 2.1, margin=40, title="Feral Wilds - new layout")
    draw_wilds(cv)
    cv.scalebar(100)
    cv.north()
    cv.img.save(os.path.join(out, "Map_Wilds.png"))


def world_map(out):
    cv = Canvas(-300, 960, -960, 240, 0.7, margin=30, title="The three islands")
    draw_main(cv, detail=False, labels=False)
    draw_sim(cv, labels=False)
    draw_wilds(cv, labels=False)
    cv.text(0, 0, "Splice Lab", size=26, titan=True)
    cv.text(L.SIM_RING_C[0], L.SIM_RING_C[1], "Mutant Simulator", size=26, titan=True)
    cv.text(L.W_C[0], L.W_C[1], "Feral Wilds", size=26, titan=True)
    cv.scalebar(200)
    cv.north()
    cv.img.save(os.path.join(out, "Map_World.png"))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    main_map(out)
    sim_map(out)
    wilds_map(out)
    world_map(out)
    print("maps written to", out)
