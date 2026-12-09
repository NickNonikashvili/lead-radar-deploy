"""The player's lab building (Plot_Lab), laid out like this (top view, entrance at the top):

            +--[ entrance ]--+
    +-------+                +-------+
    | (pad 2)    splicer room  (pad 1) |   pads: round Splicer platforms
    +----------- divider + gate -------+
    |                                  |
    |            MUTANT ZONE           |   open lawn, mutants walk around freely
    |                                  |
    +----------------------------------+

Sized for v0.2: 6 of these stand on the Splice Lab island, 3 on each long side of the street
(see design/specs/World_Layout.md). The layout below is drawn in design units; the export is
shrunk by LAB_SCALE (0.75) so the island stays small: every number times 0.75 = studs in Roblox.
Blender coordinates (design units, Z up, the entrance faces -Y):
  inside of the walls   x -24..24, y -31..30, floor top z = 0.6
  splicer room          y -31..-10       mutant zone   y -10..30 (48 x 40 lawn)
  splicer pads          centres (-13.6, -20.5) and (13.6, -20.5), radius 8.6, top z = 1.2
  divider               y = -10, gate opening x -4..4
In studs (x 0.75): lab 39.5 x 54.7 x 11.3, zone lawn 36 x 30, pads at (-10.2, -15.4) and (10.2, -15.4),
radius 6.45, top z = 0.9; the Lab_Splicer is shrunk by the same LAB_SCALE so it still fits its pad.
"""
import math
import os

import bpy
from mathutils import Vector

from .core import model, rounded_rect_poly, star_poly
from .models_world import helix, panel, arrow_poly
from .models_decor import flower_poly

PLOT = "Plot"
FONT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts",
                         "TitanOne-Regular.ttf")

# layout (studs)
X0, X1 = -24.0, 24.0          # inner faces of the side walls
Y0, Y1 = -31.0, 30.0          # inner faces of the front / back walls
YD = -10.0                    # divider line (splicer room | mutant zone)
FLOOR = 0.6                   # floor top
T = 1.6                       # wall thickness
H = 6.0                       # wall height above the floor
DOOR = 4.5                    # half width of the entrance opening
GATE = 4.0                    # half width of the divider gate opening
PADS = ((-13.6, -20.5), (13.6, -20.5))
PAD_R = 8.6
SPAWN = (0.0, -5.0)           # where new mutants appear (just inside the gate)

# The exported lab (and the Lab_Splicer that stands in it) is this size of the design above, so that six
# labs fit on a small Splice Lab island. Change it here and rebuild; every number in the descriptions follows.
LAB_SCALE = 0.75


def st(v):
    """design units -> studs, as a short string"""
    return ("%.2f" % (v * LAB_SCALE)).rstrip("0").rstrip(".")


def _font():
    if os.path.exists(FONT_PATH):
        return bpy.data.fonts.load(FONT_PATH, check_existing=True)
    return None


# --------------------------------------------------------------------------
# pieces
# --------------------------------------------------------------------------
def wall(m, a, b, h=H, cap="LabTeal", body="LabWhite", skirt="LabTeal"):
    """Straight wall from a to b (2D points on the wall's centre line)."""
    a, b = Vector((a[0], a[1], 0)), Vector((b[0], b[1], 0))
    d = b - a
    L = d.length
    c = (a + b) / 2
    along_x = abs(d.x) > abs(d.y)
    sx, sy = (L, T) if along_x else (T, L)
    z0 = FLOOR
    m.box((c.x, c.y, z0 + h / 2), (sx, sy, h), body, bevel=0.3)
    m.box((c.x, c.y, z0 + 0.45), (sx + (0 if along_x else 0.35), sy + (0.35 if along_x else 0), 0.9), skirt,
          bevel=0.2)
    m.box((c.x, c.y, z0 + h + 0.15), (sx + (0 if along_x else 0.6), sy + (0.6 if along_x else 0), 0.7), cap,
          bevel=0.3)
    # pastel band
    m.box((c.x, c.y, z0 + h * 0.62), (sx + (0 if along_x else 0.12), sy + (0.12 if along_x else 0), 0.45),
          "LabTealLight", bevel=0.1)


def pillar(m, x, y, h=H + 1.6, w=2.6, lamp=True):
    m.box((x, y, FLOOR + h / 2), (w, w, h), "LabWhite", bevel=0.4)
    m.box((x, y, FLOOR + 0.5), (w + 0.4, w + 0.4, 1.0), "LabTeal", bevel=0.3)
    m.box((x, y, FLOOR + h * 0.62), (w + 0.16, w + 0.16, 0.5), "LabTeal", bevel=0.15)
    m.box((x, y, FLOOR + h + 0.2), (w + 0.5, w + 0.5, 0.6), "LabTeal", bevel=0.25)
    if lamp:
        m.cyl((x, y, FLOOR + h + 0.4), 0.32, 0.4, "Steel", segs=14)
        m.sphere((x, y, FLOOR + h + 1.25), 0.75, "Biomass", cls="neon", segs=18, rings=12)


def slime_drips(m, pts, z, n_side):
    """Mint slime oozing over the inner top edge of a wall (pts: drip roots)."""
    for i, (x, y, nx, ny) in enumerate(pts):
        L = (0.7, 1.2, 0.5, 0.95)[i % 4]
        top = Vector((x + nx * 0.95, y + ny * 0.95, z))
        bot = top + Vector((0, 0, -L))
        m.tube([top, top.lerp(bot, 0.5), bot], [0.26, 0.22, 0.24], "SlimeGreen", sides=10)
        m.sphere(bot, 0.3, "SlimeGreen", segs=12, rings=8)


def potted_plant(m, x, y, s=1.0):
    m.cyl((x, y, FLOOR), 0.9 * s, 1.3 * s, "LabTeal", r2=1.1 * s, segs=18, bevel=0.12)
    m.cyl((x, y, FLOOR + 1.3 * s), 1.18 * s, 0.25 * s, "LabWhite", segs=18, bevel=0.08)
    for dx, dy, dz, r in ((0, 0, 2.4, 1.05), (0.6, 0.3, 2.0, 0.8), (-0.6, -0.2, 2.05, 0.8), (0.1, -0.5, 3.1, 0.7)):
        m.sphere((x + dx * s, y + dy * s, FLOOR + dz * s), r * s, "Leaf" if r > 0.9 else "LeafLight",
                 segs=14, rings=8)


def flower(m, x, y, col, s=1.0, rot=0.0):
    m.cyl((x, y, FLOOR - 0.05), 0.08 * s, 0.7 * s, "Leaf", segs=6, cap=False)
    m.extrude(flower_poly(0.42 * s, 5, n=20), 0.12 * s, col, loc=(x, y, FLOOR + 0.75 * s), rot=(0, 0, rot))
    m.sphere((x, y, FLOOR + 0.85 * s), 0.14 * s, "Yellow", segs=8, rings=5)


def bush(m, x, y, s=1.0):
    for dx, dy, dz, r in ((0, 0, 0.9, 1.3), (1.1, 0.3, 0.7, 0.95), (-1.1, 0.2, 0.7, 0.95), (0.2, -0.8, 0.6, 0.85)):
        m.sphere((x + dx * s, y + dy * s, FLOOR + dz * s), r * s, "Leaf", segs=12, rings=8, cut_below=FLOOR)
    for dx, dy, dz in ((0.6, -0.9, 1.1), (-0.5, -0.8, 1.4), (1.3, -0.4, 0.9)):
        m.sphere((x + dx * s, y + dy * s, FLOOR + dz * s), 0.17 * s, "Red", segs=8, rings=5)


# --------------------------------------------------------------------------
@model("Plot_Lab", PLOT,
       "The player's lab (6 per server: 3 on each long side of the Splice Lab street), about 39.5 wide x 54.7 "
       "deep x 11.3 tall (studs; built at LAB_SCALE %s of the design): entrance porch at the front (-Y), a splicer "
       "room with two round Splicer pads (Plot_Lab_SplicerPad1 at (%s,%s), Plot_Lab_SplicerPad2 at (%s,%s), r %s, "
       "top z %s: put a Lab_Splicer on each, turned to face the middle aisle; pad 2 is the Triple Splicer pass), a "
       "glass divider at y=%s with a MUTANT ZONE gate (Plot_Lab_GateLeft / _GateRight swing on the gate pillars), "
       "and the open MUTANT ZONE lawn (Plot_Lab_MutantZone, x %s..%s, y %s..%s, top z %s) where the mutants in the "
       "player's zone slots walk around on their own (roblox/MutantWander.lua). New mutants appear on "
       "Plot_Lab_MutantSpawn (%s,%s). Plot_Lab_Sign = owner name board (SurfaceGui on its front side); "
       "Plot_Lab_ZoneSign = MUTANT ZONE lettering."
       % (LAB_SCALE, st(PADS[0][0]), st(PADS[0][1]), st(PADS[1][0]), st(PADS[1][1]), st(PAD_R), st(FLOOR + 0.6),
          st(YD), st(X0), st(X1), st(YD), st(Y1), st(FLOOR), st(SPAWN[0]), st(SPAWN[1])))
def plot_lab(m):
    G = "Plot_Lab"

    # ---------------- floors ----------------
    m.set_group(G + "_Floor")
    room_d = YD - Y0
    m.box((0, (Y0 + YD) / 2, FLOOR / 2), (X1 - X0 + 0.2, room_d + 0.2, FLOOR), "LabTealLight", bevel=0.1, bseg=1)
    nx, ny = int(round((X1 - X0) / 8.0)), max(1, int(round(room_d / 8.0)))
    tx, ty = (X1 - X0) / nx, room_d / ny
    for i in range(nx):
        for j in range(ny):
            x = X0 + tx * (i + 0.5)
            y = Y0 + ty * (j + 0.5)
            col = "LabWhite" if (i + j) % 2 == 0 else "Ice"
            m.box((x, y, FLOOR - 0.03), (tx - 0.3, ty - 0.3, 0.14), col, bevel=0.05, bseg=1)
    # walkway from the door to the gate, with arrows
    m.box((0, (Y0 + YD) / 2, FLOOR + 0.03), (2 * GATE + 1.0, room_d, 0.12), "LabTeal", bevel=0.05, bseg=1)
    n_ar = max(2, int(room_d / 7.0))
    for y in [Y0 + room_d * (k + 0.5) / n_ar for k in range(n_ar)]:
        m.extrude(arrow_poly(3.2, 0.9, 2.4, 1.3), 0.1, "LabWhite", loc=(0, y, FLOOR + 0.1), rot=(0, 0, 90))

    # ---------------- mutant zone lawn ----------------
    m.set_group(G + "_MutantZone")
    zone_d = Y1 - YD
    m.box((0, (YD + Y1) / 2, FLOOR / 2 - 0.02), (X1 - X0 + 0.2, zone_d + 0.2, FLOOR - 0.04), "Dirt", bevel=0.1,
          bseg=1)
    stripes = int(zone_d / 8)
    for k in range(stripes):
        y = YD + 4 + 8 * k
        m.box((0, y, FLOOR - 0.06), (X1 - X0, 8.0, 0.14), "Grass" if k % 2 == 0 else "LeafLight", bevel=0.03,
              bseg=1)

    # ---------------- spawn pad for new mutants ----------------
    m.set_group(G + "_MutantSpawn")
    m.cyl((SPAWN[0], SPAWN[1], FLOOR - 0.02), 2.8, 0.16, "LabWhite", segs=40, bevel=0.06)
    m.extrude(star_poly(1.4, 0.65, 5), 0.06, "Yellow", loc=(SPAWN[0], SPAWN[1], FLOOR + 0.16), rot=(0, 0, 0))
    m.set_group(G + "_MutantSpawn")
    m.torus((SPAWN[0], SPAWN[1], FLOOR + 0.12), 2.8, 0.14, "Biomass", segs=48, rsegs=8, cls="neon")

    # ---------------- outer walls ----------------
    m.set_group(G)
    xo, yo = X1 + T / 2, Y1 + T / 2
    wall(m, (-xo, Y0 - T / 2), (-DOOR - T, Y0 - T / 2))          # front left of the door
    wall(m, (DOOR + T, Y0 - T / 2), (xo, Y0 - T / 2))            # front right of the door
    wall(m, (-xo, Y0 - T / 2), (-xo, YD))                        # sides, splicer room
    wall(m, (xo, Y0 - T / 2), (xo, YD))
    wall(m, (-xo, YD), (-xo, yo))                                # sides, mutant zone
    wall(m, (xo, YD), (xo, yo))
    wall(m, (-xo, yo), (xo, yo))                                 # back
    # slime oozing over the mutant-zone walls (inner side)
    zd = Y1 - YD
    drips = [(-xo, YD + zd * f, 1, 0) for f in (0.12, 0.4, 0.68, 0.9)]
    drips += [(xo, YD + zd * f, -1, 0) for f in (0.22, 0.5, 0.78)]
    drips += [(X0 + (X1 - X0) * f, yo, 0, -1) for f in (0.12, 0.38, 0.6, 0.85)]
    m.set_group(G + "_Slime")
    for x, y, nx, ny in drips:
        z = FLOOR + H + 0.15
        top = Vector((x + nx * 0.95, y + ny * 0.95, z))
        m.box((top.x - nx * 0.15, top.y - ny * 0.15, z + 0.3), (2.2 if ny else 0.7, 0.7 if ny else 2.2, 0.35),
              "SlimeGreen", bevel=0.15)
    slime_drips(m, drips, FLOOR + H + 0.15, 0)

    # ---------------- pillars (corners, divider ends, door) ----------------
    m.set_group(G + "_Pillars")
    for x in (-xo, xo):
        for y in (Y0 - T / 2, YD, yo):
            pillar(m, x, y)
    for sx in (-1, 1):
        pillar(m, sx * (DOOR + T / 2), Y0 - T / 2, h=H + 0.6, w=2.2, lamp=False)

    # ---------------- entrance porch (the box sticking out at the front) ----------------
    m.set_group(G + "_Entrance")
    py0, py1 = Y0 - T, Y0 - T - 6.4             # porch from the front wall out 6.4 studs
    pcy = (py0 + py1) / 2
    m.box((0, pcy, FLOOR / 2), (2 * DOOR + 2 * T + 1.0, py0 - py1 + 0.2, FLOOR), "LabTealLight", bevel=0.1)
    m.extrude(rounded_rect_poly(9.0, 3.6, 1.0), 0.08, "Lilac", loc=(0, pcy - 0.4, FLOOR + 0.04))
    m.extrude(rounded_rect_poly(7.6, 2.4, 0.7), 0.08, "LilacLight", loc=(0, pcy - 0.4, FLOOR + 0.1))
    ph = H + 1.2
    for sx in (-1, 1):
        x = sx * (DOOR + T / 2)
        m.box((x, pcy, FLOOR + ph / 2), (T, py0 - py1, ph), "LabWhite", bevel=0.3)
        m.box((x, pcy, FLOOR + 0.45), (T + 0.35, py0 - py1, 0.9), "LabTeal", bevel=0.2)
        m.box((x, py1 + 0.4, FLOOR + ph / 2), (T + 0.5, 1.2, ph + 0.2), "LabTeal", bevel=0.3)  # door frame
    # canopy roof with a scalloped candy awning at the front
    rz = FLOOR + ph + 0.4
    m.box((0, pcy - 0.4, rz), (2 * DOOR + 2 * T + 2.4, py0 - py1 + 2.2, 0.8), "LabTeal", bevel=0.3)
    m.box((0, pcy - 0.4, rz + 0.5), (2 * DOOR + 2 * T + 1.6, py0 - py1 + 1.4, 0.3), "LabWhite", bevel=0.12)
    n = 9
    span = 2 * DOOR + 2 * T + 2.0
    for i in range(n):
        x = -span / 2 + span * (i + 0.5) / n
        m.sphere((x, py1 - 1.25, rz - 0.35), (span / n * 0.52, 0.35, 0.75), "LabWhite" if i % 2 else "Pink",
                 segs=16, rings=8)
    # owner name board + lamps + DNA ornament
    sz = rz + 2.3
    bw = max(13.0, 2 * DOOR + 2 * T + 1.0)
    m.box((0, py1 - 0.6, sz), (bw, 0.8, 3.4), "LabTeal", bevel=0.3)
    for sx in (-1, 1):
        m.cyl((sx * 4.5, py1 - 0.6, rz + 0.4), 0.22, 0.6, "Steel", segs=10)
    m.set_group(G + "_Entrance")
    helix(m, (0, py1 - 0.6, sz + 1.7), (0, py1 - 0.6, sz + 4.4), 0.7, 1.2, 0.2, rungs=4)
    for sx in (-1, 1):
        m.sphere((sx * (bw / 2 + 0.7), py1 - 0.6, sz + 0.2), 0.7, "Biomass", cls="neon", segs=16, rings=10)
    panel(m, G + "_Sign", (0, py1 - 1.05, sz), (bw - 1.4, 0.2, 2.6), "LabWhite")

    # ---------------- splicer pads ----------------
    for k, (px, py) in enumerate(PADS):
        m.set_group(G + "_SplicerPad%d" % (k + 1))
        m.cyl((px, py, FLOOR - 0.05), PAD_R, 0.45, "LabTeal", segs=64, bevel=0.15)
        m.cyl((px, py, FLOOR + 0.35), PAD_R - 0.6, 0.25, "LabWhite", segs=64, bevel=0.08)
        m.cyl((px, py, FLOOR + 0.55), PAD_R - 2.4, 0.06, "Ice", segs=64)
        m.torus((px, py, FLOOR + 0.42), PAD_R - 0.3, 0.16, "DNA", segs=72, rsegs=8, cls="neon")

    # ---------------- divider: glass railing + MUTANT ZONE gate ----------------
    m.set_group(G + "_Divider")
    for a, b in ((X0, -GATE - 1.2), (GATE + 1.2, X1)):
        L = b - a
        cx = (a + b) / 2
        m.box((cx, YD, FLOOR + 0.4), (L, 1.2, 0.8), "LabTeal", bevel=0.2)
        m.box((cx, YD, FLOOR + 4.1), (L, 0.8, 0.45), "LabTeal", bevel=0.15)
        m.box((cx, YD, FLOOR + 2.4), (L, 0.3, 3.0), "GlassTint", cls="glass", alpha=0.35, bevel=0.05)
        posts = int(round(L / 6.5))
        for i in range(1, posts):
            x = a + L * i / posts
            m.box((x, YD, FLOOR + 2.3), (0.8, 0.8, 4.6), "LabWhite", bevel=0.2)
            m.sphere((x, YD, FLOOR + 4.75), 0.5, "LabWhite", segs=14, rings=8)
    gh = 9.6
    for sx in (-1, 1):
        x = sx * (GATE + 0.9)
        m.box((x, YD, FLOOR + gh / 2), (1.8, 1.8, gh), "LabWhite", bevel=0.3)
        m.box((x, YD, FLOOR + 0.5), (2.2, 2.2, 1.0), "LabTeal", bevel=0.25)
        for z in (3.0, 6.0):
            m.box((x, YD, FLOOR + z), (1.96, 1.96, 0.36), "LabTeal", bevel=0.12)
    m.box((0, YD, FLOOR + gh - 0.3), (2 * GATE + 3.8, 1.8, 1.3), "LabTeal", bevel=0.3)
    m.box((0, YD, FLOOR + gh + 1.75), (2 * GATE + 6.0, 1.0, 3.0), "LabTeal", bevel=0.35)
    m.box((0, YD - 0.2, FLOOR + gh + 1.75), (2 * GATE + 5.0, 0.9, 2.3), "LabWhite", bevel=0.25)
    m.set_group(G + "_ZoneSign")
    m.text("MUTANT ZONE", (0, YD - 0.72, FLOOR + gh + 1.7), 1.45 * min(1.0, (2 * GATE + 5.0) / 15.0), 0.3,
           "GreenDark", font=_font(), bevel=0.04)
    m.set_group(G + "_Divider")
    for sx in (-1, 1):
        m.cyl((sx * (GATE + 2.4), YD, FLOOR + gh + 3.2), 0.25, 0.4, "Steel", segs=10)
        m.sphere((sx * (GATE + 2.4), YD, FLOOR + gh + 3.95), 0.6, "Biomass", cls="neon", segs=16, rings=10)

    # gate doors (closed), each its own part so it can swing / stay solid for mutants only
    for sx, name in ((-1, "_GateLeft"), (1, "_GateRight")):
        m.set_group(G + name)
        w = GATE - 0.1
        cx = sx * w / 2
        m.extrude(rounded_rect_poly(w - 0.15, 3.0, 0.5), 0.3, "LabTeal", loc=(cx, YD, FLOOR + 2.05),
                  rot=(90, 0, 0), bevel=0.08)
        m.extrude(rounded_rect_poly(w - 1.0, 2.2, 0.35), 0.12, "LabWhite", loc=(cx, YD - 0.2, FLOOR + 2.05),
                  rot=(90, 0, 0), bevel=0.04)
        # paw print
        px, pz = cx, FLOOR + 2.0
        m.sphere((px, YD - 0.3, pz - 0.15), (0.38, 0.08, 0.32), "Pink", segs=14, rings=6)
        for dx, dz in ((-0.38, 0.3), (-0.13, 0.48), (0.13, 0.48), (0.38, 0.3)):
            m.sphere((px + dx, YD - 0.3, pz + dz), (0.13, 0.06, 0.15), "Pink", segs=10, rings=6)

    # ---------------- a little life: plants by the door, flowers and bushes in the zone corners ----------------
    m.set_group(G + "_Decor")
    for sx in (-1, 1):
        potted_plant(m, sx * (DOOR + 3.2), Y0 + 2.4)
        potted_plant(m, sx * (X1 - 2.6), Y0 + 2.6, 0.9)
    for cx, cy in ((X0 + 2.6, Y1 - 2.6), (X1 - 2.6, Y1 - 2.6)):
        bush(m, cx, cy, 1.2)
    cols = ("Pink", "Violet", "Sky", "HotPink", "Orange", "LilacLight")
    k = 0
    for cx, cy, dx, dy in ((X0 + 1.6, Y1 - 7.0, 0, -1), (X1 - 1.6, Y1 - 7.0, 0, -1),
                           (X0 + 1.6, YD + 2.5, 0, 1), (X1 - 1.6, YD + 2.5, 0, 1),
                           (X0 + 7.0, Y1 - 1.6, 1, 0), (X1 - 7.0, Y1 - 1.6, -1, 0)):
        for i in range(3):
            flower(m, cx + dx * i * 1.3 + (0.3 if i % 2 else 0) * abs(dy), cy + dy * i * 1.3,
                   cols[k % len(cols)], s=1.1, rot=k * 23)
            k += 1

    m.set_group(G)
    m.meta["render"] = dict(view=(0.55, -1.0, 1.05), margin=1.0)
    m.meta["bake_scale"] = LAB_SCALE
