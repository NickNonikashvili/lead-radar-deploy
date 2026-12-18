"""
Top-down, to-scale maps of the Frozen Wild and the Abyss Wild (Pillow only), drawn from islands_layout.py, plus the
Feral Wilds map with Portal_ToFrozen marked.

    python tools/make_island_maps.py 2_Maps
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
W2 = os.path.normpath(os.path.join(HERE, "..", "..", "..", "blender", "world2"))
sys.path.insert(0, HERE)
sys.path.insert(0, W2)
import islands_layout as IL     # noqa: E402
import make_maps as MM          # noqa: E402  (Canvas, rect_pts, font, draw_wilds)

AREA_COL = {
    "F1": (228, 242, 250), "F2": (200, 224, 212), "F3": (150, 210, 238), "F4": (214, 204, 240), "F5": (150, 166, 188),
    "B1": (88, 136, 100), "B2": (226, 172, 150), "B3": (180, 152, 112), "B4": (56, 74, 146), "B5": (44, 40, 58),
}
SEA = dict(FrozenWild=((70, 102, 131), (62, 92, 120)), AbyssWild=((14, 34, 52), (10, 28, 44)))
BEACH = dict(FrozenWild=(236, 246, 252), AbyssWild=(150, 138, 108))
CRATER = dict(FrozenWild=(120, 170, 200), AbyssWild=(36, 52, 70))
PATH = dict(FrozenWild=((226, 232, 238), (150, 160, 176)), AbyssWild=((236, 216, 166), (166, 147, 106)))
KIND = dict(gate=(255, 255, 255), arena=(255, 255, 255), station=(255, 214, 80), portal=(46, 242, 255),
            spawn=(125, 255, 106), sign=(240, 240, 240), wall=(64, 70, 86), decor=None)
DECOR_COL = dict(FrozenWild=(110, 150, 176), AbyssWild=(30, 60, 70))


def draw_island(cv, isl, labels=True):
    key = isl["key"]
    c = isl["centre"]
    cv.poly(isl["coast"], BEACH[key])
    for aid, a in isl["areas"].items():
        a0, a1 = a["a0"], a["a1"]
        if a1 < a0:
            a1 += 360
        pts = [c] + [IL.compass(c, IL.R * 0.93, ang) for ang in range(int(a0), int(a1) + 1, 2)]
        cv.poly(pts, AREA_COL[aid])
    cv.circle(c, IL.CRATER_R + 6, fill=(70, 72, 84))
    cv.circle(c, IL.CRATER_R, fill=CRATER[key])
    for z in isl["zones"]:
        cv.circle(z["c"], z["r"], outline=(255, 255, 255, 120), width=2)
    mat, trim = PATH[key]
    for f in isl["floors"]:
        pts = f["pts"] if f["kind"] == "path" else [IL.compass(f["c"], f["r"], a) for a in
                                                    range(int(f["a0"]), int(f["a1"]) + 1, 3)]
        pp = [cv.p(*q) for q in pts]
        cv.d.line(pp, fill=trim, width=int((f["w"] + 2) * cv.ppu), joint="curve")
        cv.d.line(pp, fill=mat, width=int(f["w"] * cv.ppu), joint="curve")
    for q in isl["place"]:
        k = q["kind"]
        fp = q["fp"]
        if k == "decor":
            cv.circle((q["x"], q["z"]), 2.2, fill=DECOR_COL[key])
            continue
        col = KIND[k]
        if fp and fp[0] == "rect":
            pts = MM.rect_pts(q["x"], q["z"], fp[1], fp[2], q["yaw"])
            cv.poly(pts, col + (235,) if k != "wall" else col, outline=MM.COL["ink"], width=2)
        elif fp:
            if k == "arena":
                cv.circle((q["x"], q["z"]), fp[1], fill=(255, 255, 255, 60), outline=(255, 255, 255), width=3)
                cv.circle((q["x"], q["z"]), 3.0, fill=(255, 90, 90) if q.get("final") else (255, 200, 90))
            else:
                cv.circle((q["x"], q["z"]), fp[1], fill=col, outline=MM.COL["ink"], width=2)
    if not labels:
        return
    for aid, a in isl["areas"].items():
        r, da = LABEL_AT.get(aid, (108, 0))         # move the area name off the egg stands
        x, z = IL.compass(c, r, a["mid"] + da)
        cv.text(x, z, "%d  %s" % (a["n"], a["name"]), size=24, titan=True)
        cv.text(x, z + 15, "Lv. %d" % a["level"], size=17)
    for q in isl["place"]:
        if q["kind"] in ("gate", "arena", "station", "portal", "spawn", "sign") and q.get("label") and q["id"] != "crater":
            off = 0
            if q["kind"] == "arena":
                off = -(q["fp"][1] + 7)
            elif q["kind"] in ("portal", "station"):
                off = 13
            elif q["kind"] == "sign":
                off = -9
            elif q["kind"] == "spawn":
                off = 11
            cv.text(q["x"], q["z"] + off, q["label"], size=15)


LABEL_AT = {"F5": (80, 10), "B2": (108, 8), "B4": (108, 8)}


def legend(cv, key):
    d = cv.d
    x, y = cv.img.width - 300, cv.img.height - 250
    d.rounded_rectangle([x, y, x + 280, y + 220], 12, fill=(20, 24, 32, 220))
    rows = [("circle", (255, 200, 90), "Boss arena (disc = spawn)"), ("circle", (255, 90, 90), "FINAL boss arena"),
            ("rect", (255, 255, 255), "Level gate"), ("rect", KIND["portal"], "Portal"),
            ("rect", KIND["station"], "Egg stand"), ("circle", KIND["spawn"], "Arrival pad"),
            ("ring", (255, 255, 255), "Monster area"), ("rect", KIND["wall"], "Ridge (no way over)")]
    for i, (shape, col, txt) in enumerate(rows):
        yy = y + 20 + i * 25
        if shape == "rect":
            d.rectangle([x + 16, yy - 7, x + 34, yy + 7], fill=col, outline=(0, 0, 0))
        elif shape == "ring":
            d.ellipse([x + 16, yy - 8, x + 32, yy + 8], outline=col, width=2)
        else:
            d.ellipse([x + 17, yy - 7, x + 31, yy + 7], fill=col, outline=(0, 0, 0))
        d.text((x + 46, yy), txt, font=MM.font(16), fill=(236, 236, 236), anchor="lm")


def island_map(key, out):
    isl = dict(IL.ISLANDS[key])
    isl["key"] = key
    c = isl["centre"]
    title = "%s  (Feral Wild %s) - layout" % (isl["name"], "II" if key == "FrozenWild" else "III")
    cv = MM.Canvas(c[0] - 282, c[0] + 282, c[1] - 282, c[1] + 282, 2.0, margin=40, title=title)
    cv.d.rectangle([0, cv.top, cv.img.width, cv.img.height], fill=SEA[key][0])
    for yy in range(cv.top, cv.img.height, 6):
        cv.d.line([(0, yy), (cv.img.width, yy)], fill=SEA[key][1], width=1)
    draw_island(cv, isl)
    cv.text(c[0], c[1] - 6, IL.ISLAND_DEFS[key]["crater"][1], size=22, titan=True)
    cv.text(c[0], c[1] + 14, "%s, whole server" % IL.ISLAND_DEFS[key]["crater"][2], size=15)
    cv.scalebar(100)
    cv.north()
    legend(cv, key)
    cv.img.save(os.path.join(out, "Map_%s.png" % key))


def feral_portal_map(out):
    L = MM.L
    c = L.W_C
    cv = MM.Canvas(c[0] - 270, c[0] + 270, c[1] - 270, c[1] + 270, 2.1, margin=40,
                   title="Feral Wilds - where Portal_ToFrozen goes")
    MM.draw_wilds(cv)
    P = IL.PORTAL_TO_FROZEN
    pts = MM.rect_pts(P["x"], P["z"], 17, 8, P["yaw"])
    cv.poly(pts, (46, 242, 255), outline=MM.COL["ink"], width=3)
    cv.circle((P["x"], P["z"]), 16, outline=(46, 242, 255), width=4)
    cv.text(P["x"], P["z"] + 26, "Portal_ToFrozen", size=20)
    cv.text(P["x"], P["z"] + 44, "opens after The Storm Tyrant", size=15)
    cv.scalebar(100)
    cv.north()
    cv.img.save(os.path.join(out, "Map_FeralWilds_PortalToFrozen.png"))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "2_Maps")
    os.makedirs(out, exist_ok=True)
    for k in IL.ISLANDS:
        island_map(k, out)
    feral_portal_map(out)
    print("maps written to", out)
