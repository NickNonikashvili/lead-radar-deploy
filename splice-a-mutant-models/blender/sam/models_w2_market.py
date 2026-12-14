"""World redesign: the Market Square districts.

Market Hall and its four counters, the shopkeeper robot, the Lucky Pavilion (wheel, kiosks, VIP lounge), the Hall of
Champions (colonnade, leaderboard, prestige portal, showcase pedestals), the Fishing Dock and the six hatchery stands.
Same rules as every world model: stands on z = 0, centred on the origin, front faces -Y.
"""
import math

from mathutils import Vector, Matrix

from .core import model, catmull, rounded_rect_poly
from . import w2kit as K

CAT_M = "W2_Market"
CAT_L = "W2_Lucky"
CAT_F = "W2_Fame"
CAT_D = "W2_Dock"
CAT_H = "W2_Hatch"
GREEN = K.ACCENT["market"]
GOLD = K.ACCENT["lucky"]
MAG = K.ACCENT["lucky2"]
PURPLE = K.ACCENT["fame"]
BLUE = K.ACCENT["dock"]
PINK = K.ACCENT["hatch"]

# local XY polygon -> world YZ plane, extruded along X (for gable ends seen from the side)
YZ = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))


# ----------------------------------------------------------------------------------------------- helpers
def _rbox(b, loc, size, color, r=0.5, bevel=0.12, rot=None, cls="paint", alpha=1.0):
    """Box with rounded corners in plan; loc is the centre."""
    w, d, h = size
    return b.extrude(rounded_rect_poly(w, d, r, seg=3), h, color, loc=loc, rot=rot, bevel=bevel, cls=cls, alpha=alpha)


def _counter(b, w, d, h, y, body="Panel", top="Graphite", trim="GraphiteDark", accent=GREEN, x=0.0):
    """Shop counter: dark kick plinth, bone body, graphite top, a neon line under the lip. Returns the top z."""
    b.box((x, y, 0.25), (w - 0.2, d - 0.2, 0.5), trim, bevel=0.15)
    _rbox(b, (x, y, 0.5 + (h - 0.9) / 2), (w - 0.4, d - 0.4, h - 0.9), body, r=0.45)
    _rbox(b, (x, y - 0.08, h - 0.2), (w, d + 0.16, 0.4), top, r=0.55)
    for sx in (-1, 1):
        b.box((x + sx * (w / 2 - 0.45), y - d / 2 + 0.2, 0.5 + (h - 0.9) / 2), (0.5, 0.3, h - 0.9), trim, bevel=0.08)
    if accent:
        K.glow_strip(b, (x - w / 2 + 0.9, y - d / 2 + 0.16, h - 0.62), (x + w / 2 - 0.9, y - d / 2 + 0.16, h - 0.62),
                     0.12, accent)
    return h


def _post_screen(b, x, y, z0, w, h, group, trim="Verdigris", color="Graphite", lift=0.4):
    """A screen board standing on two posts (posts start at z0). Face is a SurfaceGui part in `group`."""
    zc = z0 + lift + h / 2
    for sx in (-1, 1):
        b.box((x + sx * (w / 2 - 0.55), y + 0.2, (z0 + zc) / 2), (0.36, 0.36, zc - z0), color, bevel=0.08)
    K.board(b, (x, y, zc), w, h, trim=trim, group=group, face="Screen", depth=0.42)
    return zc + h / 2


def _arc_xy(R, yc, a_deg):
    a = math.radians(a_deg)
    return R * math.sin(a), yc + R * math.cos(a)


def _arc_slab(b, R0, R1, yc, a0, a1, z0, h, color, n=24, bevel=0.15):
    """Flat slab shaped like a ring sector: radii R0..R1 about (0, yc), angles a0..a1 (0 = +Y, positive = +X)."""
    pts = [_arc_xy(R1, yc, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    pts += [_arc_xy(R0, yc, a1 - (a1 - a0) * i / n) for i in range(n + 1)]
    pts = list(reversed(pts))
    b.extrude(pts, h, color, loc=(0, 0, z0 + h / 2), bevel=bevel)


def _sector(r0, r1, a0, a1, n=6):
    pts = [(math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r1, math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r1)
           for i in range(n + 1)]
    pts += [(math.cos(math.radians(a1 - (a1 - a0) * i / n)) * r0, math.sin(math.radians(a1 - (a1 - a0) * i / n)) * r0)
            for i in range(n + 1)]
    return pts


# =============================================================================================== MARKET
@model("Market_Hall", CAT_M, "Mutant Market: one covered hall, 60 x 36, open front with five columns, a sawtooth roof "
                             "with glass faces looking out over the square. Four empty bays (counters are separate "
                             "models). Parts: _Header, _Sign1..4 (SurfaceGui).")
def market_hall(b):
    W, D = 60.0, 36.0
    EAVE = 10.4
    RISE = 3.6
    fz = K.plinth(b, (0, 0, 0), (W, D, 0.6))
    yf, yb = -D / 2 + 0.8, D / 2 - 0.62
    # back wall
    K.panel_wall(b, -W / 2 + 0.4, W / 2 - 0.4, yb, fz, EAVE, t=0.8, every=6.5)
    # low side walls (the hall stays open and airy above them)
    for sx in (-1, 1):
        start = len(b.parts)
        K.panel_wall(b, -D / 2 + 1.4, D / 2 - 0.9, 0, fz, 3.4, t=0.7, every=6.0)
        K.rotate_parts(b, start, K.rotz(90))
        K.translate_parts(b, start, (sx * (W / 2 - 0.6), 0, 0))
    # front columns on the bay edges, and posts at the back corners for the trusses
    cols = (-29.0, -13.0, 0.0, 13.0, 29.0)
    for x in cols:
        b.box((x, yf, fz + 0.4), (1.9, 1.9, 0.8), "GraphiteDark", bevel=0.2)
        b.box((x, yf, (fz + EAVE) / 2), (1.15, 1.15, EAVE - fz), "Graphite", bevel=0.18)
        b.box((x, yf, EAVE - 0.5), (1.6, 1.6, 0.7), "Verdigris", bevel=0.15)
        if abs(x) < 20:
            K.glow_strip(b, (x, yf - 0.6, fz + 1.2), (x, yf - 0.6, fz + 4.0), 0.14, GREEN)
    for x in (-29.0, 29.0):
        xv = x - 0.75 * (1 if x > 0 else -1)
        K.vine(b, [(xv, yf - 0.5, EAVE), (xv, yf - 0.55, 6.5), (xv, yf - 0.5, 3.4), (xv, yf - 0.55, 1.4)],
               r=0.2, pods=3)
    # front fascia beam
    b.box((0, yf, EAVE + 0.5), (W - 0.2, 1.5, 1.0), "Graphite", bevel=0.2)
    b.box((0, yf - 0.7, EAVE + 0.05), (W - 1.0, 0.25, 0.14), "Verdigris", bevel=0.04)
    # trusses: one bottom chord per column line, front to back
    for x in cols:
        b.box((x, 0, EAVE + 0.25), (0.6, yb - yf, 0.5), "Graphite", bevel=0.12)
    # sawtooth roof: three teeth; each has a glass face looking forward (-Y) and a bone-panel slope behind it
    L = (yb - yf) / 3.0
    for k in range(3):
        y0 = yf + k * L
        y1 = y0 + L
        # glass face with mullions
        b.box((0, y0 + 0.1, EAVE + 0.5 + RISE / 2), (W - 0.6, 0.18, RISE), "GlassGreen", cls="glass", alpha=0.4,
              bevel=0.02)
        for x in [-W / 2 + 0.6 + i * (W - 1.2) / 6 for i in range(7)]:
            b.box((x, y0 + 0.1, EAVE + 0.5 + RISE / 2), (0.4, 0.45, RISE), "Graphite", bevel=0.08)
        # slope
        zt, zl = EAVE + 0.5 + RISE, EAVE + 0.6
        Ls = math.hypot(L, zt - zl)
        ang = math.degrees(math.atan2(zl - zt, L))
        b.box((0, (y0 + y1) / 2 + 0.1, (zt + zl) / 2 + 0.2), (W - 0.2, Ls + 0.3, 0.42), "Panel", rot=(ang, 0, 0),
              bevel=0.1)
        b.box((0, y0 + 0.1, zt + 0.35), (W, 0.8, 0.5), "Verdigris", bevel=0.15)              # ridge cap
        for x in (-18.0, 18.0):                                                                # roof vents
            b.cyl((x, y0 + 3.2, zt - 0.6), 0.8, 1.3, "Graphite", segs=10, bevel=0.1)
            b.cyl((x, y0 + 3.2, zt + 0.7), 1.1, 0.4, "Verdigris", r2=0.5, segs=10)
        for x in cols:                                                                         # web posts
            b.box((x, y0 + 0.4, EAVE + 0.5 + RISE / 2), (0.5, 0.5, RISE), "Graphite", bevel=0.1)
            K.beam(b, (x, y0 + 0.6, EAVE + 0.6 + RISE - 0.4), (x, y1 - 0.6, EAVE + 0.6), 0.38, "GraphiteDark")
        for sx in (-1, 1):                                                                     # gable ends
            b.extrude([(y0, EAVE + 0.5), (y0, zt), (y1, EAVE + 0.5)], 0.5, "Panel",
                      loc=(sx * (W / 2 - 0.35), 0, 0), rot=YZ, bevel=0.08)
    K.moss(b, (-W / 2 + 2.2, yf + 0.4, EAVE + 1.0), 1.3, seed=2, n=3)
    K.moss(b, (W / 2 - 3.0, yf + 0.4, EAVE + 1.0), 1.1, seed=5, n=3)
    # header board above the middle of the front
    for sx in (-1, 1):
        b.box((sx * 8.0, yf, EAVE + 1.6), (0.5, 0.5, 1.4), "Graphite", bevel=0.08)
    K.board(b, (0, yf - 0.25, EAVE + 3.0), 20.0, 3.2, group="Market_Hall_Header", face="Screen", depth=0.5)
    K.glow_strip(b, (-9.4, yf - 0.55, EAVE + 1.32), (9.4, yf - 0.55, EAVE + 1.32), 0.14, GREEN)
    # bay signs hang under the fascia
    bays = (-19.5, -6.5, 6.5, 19.5)
    for i, x in enumerate(bays):
        for sx in (-1, 1):
            K.rod(b, (x + sx * 3.6, yf - 0.1, EAVE - 0.3), (x + sx * 3.6, yf - 0.1, EAVE + 0.1), 0.08, "Graphite")
        K.board(b, (x, yf - 0.1, EAVE - 1.15), 9.0, 1.7, group="Market_Hall_Sign%d" % (i + 1), face="Screen",
                depth=0.36)
    # inside: low partitions at the back so the bays read; the bay floors stay clear for the counters
    for x in (-13.0, 0.0, 13.0):
        start = len(b.parts)
        K.panel_wall(b, 8.5, yb - 0.6, 0, fz, 4.0, t=0.5, every=4.5)
        K.rotate_parts(b, start, K.rotz(90))
        K.translate_parts(b, start, (x, 0, 0))
    for x in bays:
        b.box((x, -4.0, fz + 0.03), (11.4, 13.0, 0.06), "SlabLight", bevel=0.01)      # bay floor mat
        # back shelving with stock
        for sx in (-1, 1):
            b.box((x + sx * 4.0, yb - 1.1, fz + 2.6), (0.35, 1.2, 5.2), "Graphite", bevel=0.06)
        for zz in (1.6, 3.6):
            b.box((x, yb - 1.1, fz + zz), (8.4, 1.3, 0.22), "Timber", bevel=0.05)
        for j in range(2):
            b.box((x - 1.8 + j * 3.6, yb - 1.15, fz + 2.25), (1.4, 1.0, 1.1), "TimberDark", bevel=0.1)
            b.cyl((x - 1.2 + j * 2.4, yb - 1.1, fz + 3.72), 0.4, 1.1, "Verdigris", segs=8)
        K.glow_strip(b, (x - 3.6, yb - 0.5, fz + 5.6), (x + 3.6, yb - 0.5, fz + 5.6), 0.12, GREEN)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45), margin=1.0)


@model("Market_SpecimenCounter", CAT_M, "Specimen Shop counter, 11 x 5: three glass display tubes in front (live stock "
                                        "stands on _Slot1..3), counter behind, screen on posts. Replaces the jar "
                                        "counter.")
def specimen_counter(b):
    top = _counter(b, 11.0, 2.2, 3.0, 1.3)
    _post_screen(b, 0, 2.0, top, 4.8, 2.3, "Market_SpecimenCounter_Screen", lift=1.6)
    for i, x in enumerate((-3.7, 0.0, 3.7)):
        y = -1.2
        b.cyl((x, y, 0), 1.3, 0.9, "GraphiteDark", segs=20, bevel=0.15)
        b.torus((x, y, 0.86), 1.18, 0.08, GREEN, cls="neon", segs=24, rsegs=4)
        b.set_group("Market_SpecimenCounter_Slot%d" % (i + 1))
        b.cyl((x, y, 0.9), 1.0, 0.08, "Verdigris", segs=20, bevel=0.03)
        b.set_group("Market_SpecimenCounter")
        b.cyl((x, y, 0.9), 1.12, 3.2, "GlassTint", segs=20, cls="glass", alpha=0.3, cap=False)
        b.cyl((x, y, 4.05), 1.25, 0.45, "Graphite", segs=20, bevel=0.12)
        b.cyl((x, y, 4.45), 0.5, 0.35, "Verdigris", segs=10, bevel=0.06)
        for k in range(3):
            a = math.radians(90 + 120 * k)
            p = Vector((x + math.cos(a) * 1.18, y + math.sin(a) * 1.18, 0.9))
            K.rod(b, p, p + Vector((0, 0, 3.2)), 0.1, "Graphite", segs=6)
    K.moss(b, (4.6, 1.7, 3.0), 0.55, seed=4)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.4))


@model("Market_FoodCounter", CAT_M, "Food Market counter, 11 x 5: tilted produce crates on the front, feed sacks on "
                                    "the counter, screen on posts.")
def food_counter(b):
    top = _counter(b, 11.0, 2.4, 3.0, 1.1, body="Panel")
    _post_screen(b, 0, 2.05, top, 4.6, 2.3, "Market_FoodCounter_Screen", lift=0.5)
    fruit = (("Lime", "LeafLight"), ("Orange", "Coral"), ("Rose", "CrystalPink"))
    for i, x in enumerate((-3.6, 0.0, 3.6)):
        start = len(b.parts)
        b.box((0, 0, 0.45), (2.9, 1.5, 0.9), "Timber", bevel=0.12)
        b.box((0, 0, 0.92), (2.6, 1.2, 0.06), "TimberDark", bevel=0.02)
        for j in range(6):
            fx = -0.95 + (j % 3) * 0.95
            fy = -0.3 + (j // 3) * 0.6
            b.sphere((fx, fy, 1.0), 0.36, fruit[i][j % 2], segs=10, rings=6)
        K.rotate_parts(b, start, Matrix.Rotation(math.radians(-24), 3, "X"))
        K.translate_parts(b, start, (x, -1.25, 0.55))
        b.box((x, -1.0, 0.3), (2.6, 0.9, 0.6), "TimberDark", bevel=0.1)        # crate stand
    for sx in (-1, 1):                                                          # feed sacks on the counter ends
        x = sx * 4.3
        b.sphere((x, 1.1, top + 0.7), (0.85, 0.7, 0.8), "Tan", segs=12, rings=8, cut_below=top)
        b.cyl((x, 1.1, top + 1.35), 0.35, 0.35, "ShoreDark", r2=0.5, segs=8)
        b.cyl((x, 1.1, top + 1.12), 0.4, 0.14, "TimberDark", segs=8)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.4))


@model("Market_DealerBooth", CAT_M, "Mutant Dealer booth, 11 x 5: brass balance scale, an appraisal pad on the counter "
                                    "(_Pad: the mutant being priced stands here), screen on posts.")
def dealer_booth(b):
    top = _counter(b, 11.0, 2.6, 3.0, 0.9)
    _post_screen(b, 3.0, 1.95, top, 4.0, 2.2, "Market_DealerBooth_Screen", lift=0.5)
    # appraisal pad
    b.set_group("Market_DealerBooth_Pad")
    K.hex_pad(b, (-0.5, 0.8, top), 1.25, 0.25, color="Verdigris", ring=GREEN)
    b.set_group("Market_DealerBooth")
    # balance scale
    sx, sy = -3.5, 0.9
    b.cyl((sx, sy, top), 0.75, 0.3, "BrassDark", segs=14, bevel=0.08)
    b.cyl((sx, sy, top + 0.3), 0.16, 2.3, "Brass", segs=8)
    b.box((sx, sy, top + 2.65), (2.8, 0.22, 0.22), "Brass", bevel=0.06)
    b.sphere((sx, sy, top + 2.7), 0.28, "BrassDark", segs=10, rings=6)
    for k in (-1, 1):
        px = sx + k * 1.3
        for a in (0, 120, 240):
            q = Vector((px + math.cos(math.radians(a)) * 0.45, sy + math.sin(math.radians(a)) * 0.45, top + 1.15))
            K.rod(b, q, Vector((px, sy, top + 2.6)), 0.03, "Graphite", segs=4)
        b.cyl((px, sy, top + 1.0), 0.55, 0.15, "Brass", r2=0.65, segs=14)
    b.cyl((sx - 1.3, sy, top + 1.15), 0.28, 0.25, "Aurum", segs=10)      # a few coins in one pan
    # cash tin
    b.box((1.0, -0.45, top + 0.25), (1.2, 0.8, 0.5), "GraphiteDark", bevel=0.1)
    b.box((1.0, -0.45, top + 0.52), (1.0, 0.6, 0.06), "Aurum", bevel=0.02)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.4))


@model("Market_Recycler", CAT_M, "DNA Recycler, 11 x 5: hopper on top (_Hopper: mutants go in here), a helix coil "
                                 "in a glass column, output tray at the front right, screen on the body.")
def recycler(b):
    K.plinth(b, (0, 0, 0), (10.8, 4.8, 0.45), color="Graphite", trim="GraphiteDark")
    z0 = 0.7
    _rbox(b, (0, 0.5, z0 + 1.7), (9.6, 3.2, 3.4), "Graphite", r=0.6)
    _rbox(b, (0, 0.5, z0 + 3.55), (9.9, 3.5, 0.3), "Panel", r=0.65)
    zt = z0 + 3.7
    for x in (-4.0, 4.0):
        for k in range(3):
            b.box((x + 0.6 * k - 0.6, 2.2, z0 + 1.7), (0.18, 0.2, 2.4), "GraphiteDark", bevel=0.04)  # back vents
    K.board(b, (-1.6, -1.25, z0 + 1.8), 4.0, 2.2, trim="Verdigris", group="Market_Recycler_Screen", face="Screen",
            depth=0.3)
    K.glow_strip(b, (-4.4, -1.15, z0 + 3.2), (4.4, -1.15, z0 + 3.2), 0.12, GREEN)
    # hopper
    hx, hy = -3.2, 0.5
    b.cyl((hx, hy, zt), 1.1, 0.5, "GraphiteDark", segs=16, bevel=0.1)
    b.set_group("Market_Recycler_Hopper")
    b.cyl((hx, hy, zt + 0.5), 0.8, 2.5, "Verdigris", r2=2.0, segs=16)
    b.torus((hx, hy, zt + 3.0), 2.0, 0.16, "Brass", segs=24, rsegs=6)
    b.cyl((hx, hy, zt + 2.7), 1.75, 0.12, "GraphiteDark", segs=16)
    b.set_group("Market_Recycler")
    # coil column
    cx, cy = 0.9, 0.5
    b.cyl((cx, cy, zt), 1.45, 0.5, "Graphite", segs=20, bevel=0.12)
    b.cyl((cx, cy, zt + 0.5), 1.2, 3.2, "GlassGreen", segs=20, cls="glass", alpha=0.35, cap=False)
    K.helix(b, (cx, cy, zt + 0.7), 0.75, 2.8, 2.5, 0.14, rung_every=0.55, rung_cols=(GREEN, "NeonMint"),
            steps_per_turn=18)
    b.cyl((cx, cy, zt + 3.7), 1.45, 0.5, "Graphite", segs=20, bevel=0.12)
    b.sphere((cx, cy, zt + 4.2), (0.9, 0.9, 0.5), "Verdigris", segs=14, rings=6, cut_below=zt + 4.2)
    K.pipe(b, [(hx + 0.9, hy, zt + 1.2), (hx + 2.2, hy + 0.7, zt + 2.4), (cx - 1.2, cy + 0.2, zt + 2.6)], 0.3)
    # output chute and tray
    K.pipe(b, [(cx + 1.3, cy, zt + 0.9), (3.7, 0.2, zt + 0.6), (3.8, -0.9, z0 + 2.6)], 0.38)
    b.box((3.8, -1.55, z0 + 1.25), (2.6, 1.1, 0.35), "GraphiteDark", bevel=0.1)
    for sx in (-1, 1):
        b.box((3.8 + sx * 1.2, -1.55, z0 + 1.55), (0.2, 1.1, 0.4), "Graphite", bevel=0.05)
    b.box((3.8, -2.05, z0 + 1.55), (2.6, 0.18, 0.4), "Graphite", bevel=0.05)
    b.ico((3.5, -1.5, z0 + 1.65), 0.28, GREEN, cls="neon")
    b.ico((4.1, -1.6, z0 + 1.6), 0.22, "NeonMint", cls="neon")
    K.moss(b, (4.2, 1.6, zt), 0.6, seed=6)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.4))


@model("NPC_Shopkeeper", CAT_M, "The market's vendor robot (replaces the crowned Blob): bone body on one wheel, round "
                                "screen face (_Face: SurfaceGui for the animated face), verdigris visor and apron, two "
                                "arms, antenna. About 6 tall.")
def shopkeeper(b):
    # wheel in a fork
    b.torus((0, 0, 0.62), 0.42, 0.2, "Rubber", rot=(0, 90, 0), segs=20, rsegs=8)
    b.cyl((-0.3, 0, 0.62), 0.3, 0.6, "Graphite", rot=(0, 90, 0), segs=12)
    for sx in (-1, 1):
        b.box((sx * 0.42, 0, 0.95), (0.16, 0.6, 1.0), "Graphite", bevel=0.06)
    b.cyl((0, 0, 1.35), 0.55, 0.3, "GraphiteDark", segs=16, bevel=0.08)
    # body
    prof = [(0.0, 1.55), (0.6, 1.58), (0.98, 1.9), (1.12, 2.55), (1.08, 3.25), (0.88, 3.72), (0.5, 3.92), (0.0, 3.94)]
    b.lathe(prof, "Panel", segs=20)
    b.torus((0, 0, 2.5), 1.13, 0.1, "Graphite", segs=24, rsegs=4)
    b.sphere((0, -0.78, 2.55), (0.78, 0.36, 0.95), "Verdigris", segs=14, rings=8)          # apron
    b.box((0, -1.1, 2.3), (0.7, 0.12, 0.45), "VerdigrisLight", bevel=0.05)                # apron pocket
    b.cyl((0, -1.04, 3.3), 0.13, 0.08, GREEN, rot=(90, 0, 0), segs=10, cls="neon")         # status light
    # arms
    for sx in (-1, 1):
        sh = Vector((sx * 1.0, 0, 3.35))
        b.sphere(sh, 0.32, "Graphite", segs=12, rings=8)
        el = Vector((sx * 1.26, -0.25, 2.6))
        hd = Vector((sx * 1.1, -0.85, 2.15))
        b.tube(catmull([sh, el, hd], 4), 0.16, "Graphite", sides=8)
        b.sphere(el, 0.2, "Verdigris", segs=10, rings=6)
        b.sphere(hd, 0.27, "Panel", segs=12, rings=8)
        b.box(hd + Vector((0, -0.24, -0.1)), (0.12, 0.3, 0.1), "Graphite", bevel=0.03)
    # neck and head
    b.cyl((0, 0, 3.9), 0.32, 0.3, "Graphite", segs=12)
    _rbox(b, (0, 0, 4.95), (2.1, 1.5, 1.6), "Panel", r=0.55, bevel=0.3)
    b.set_group("NPC_Shopkeeper_Face")
    b.cyl((0, -0.74, 4.92), 0.6, 0.08, "Screen", rot=(90, 0, 0), segs=24)
    b.set_group("NPC_Shopkeeper")
    b.torus((0, -0.76, 4.92), 0.66, 0.07, "Graphite", rot=(90, 0, 0), segs=24, rsegs=4)
    b.box((0, -0.6, 5.85), (2.2, 0.75, 0.16), "Verdigris", rot=(-12, 0, 0), bevel=0.06)   # visor brim
    for sx in (-1, 1):
        b.cyl((sx * 1.05, 0, 4.95), 0.3, 0.2, "Graphite", rot=(0, 90 * sx, 0), segs=12)
        b.cyl((sx * 1.25, 0, 4.95), 0.16, 0.06, GREEN, rot=(0, 90 * sx, 0), segs=10, cls="neon")
    K.rod(b, (0.4, 0.2, 5.7), (0.55, 0.3, 6.35), 0.05, "Graphite", segs=6)
    b.sphere((0.56, 0.3, 6.42), 0.12, GREEN, cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.18), margin=1.05)


# =============================================================================================== LUCKY
@model("Lucky_Pavilion", CAT_L, "Lucky Pavilion, round, 42 across: a low platform, 8 slim columns, a ring roof of "
                                "gold glass with an open centre (the Wheel rises through it). Kiosks and Wheel are "
                                "separate models.")
def lucky_pavilion(b):
    R_COL, N = 18.0, 8
    z = K.round_plinth(b, (0, 0, 0), 19.6, 0.4, segs=48)
    b.cyl((0, 0, z - 0.02), 16.2, 0.04, "Brass", segs=48)
    b.cyl((0, 0, z - 0.01), 15.8, 0.05, "Slab", segs=48)
    ZC = 11.8           # column top
    R_IN, R_OUT = 11.5, 20.4
    Z_IN, Z_OUT = 13.4, 12.0
    for i in range(N):
        a = math.radians(22.5 + 360.0 / N * i)
        x, y = math.cos(a) * R_COL, math.sin(a) * R_COL
        b.cyl((x, y, z), 0.95, 0.7, "GraphiteDark", segs=12, bevel=0.15)
        b.lathe([(0.0, z + 0.6), (0.58, z + 0.6), (0.46, ZC - 0.6), (0.0, ZC - 0.6)], "Graphite", loc=(x, y, 0),
                segs=12)
        for zz in (z + 2.6, ZC - 1.6):
            b.cyl((x, y, zz), 0.64, 0.35, "Brass", segs=12, bevel=0.08)
        b.cyl((x, y, z + 2.95), 0.6, 0.12, MAG, segs=12, cls="neon")
        b.cyl((x, y, ZC - 0.7), 0.5, 0.8, "Verdigris", r2=0.95, segs=12)
        if i % 2 == 0:
            K.moss(b, (x, y, z), 1.0, seed=i, n=3)
    # roof: brass rims, graphite ribs, gold glass between
    b.torus((0, 0, Z_IN), R_IN, 0.35, "Brass", segs=48, rsegs=6)
    b.torus((0, 0, Z_IN - 0.45), R_IN + 0.1, 0.13, GOLD, segs=56, rsegs=4, cls="neon")
    b.torus((0, 0, Z_OUT), R_OUT, 0.4, "BrassDark", segs=56, rsegs=5)
    for i in range(N * 2):
        a = math.radians(22.5 + 180.0 / N * i)
        d = Vector((math.cos(a), math.sin(a), 0))
        p_in = d * R_IN + Vector((0, 0, Z_IN))
        p_out = d * R_OUT + Vector((0, 0, Z_OUT))
        K.beam(b, p_in, p_out, 0.5, "Graphite", d=0.7)
        if i % 2 == 0:
            p_col = d * R_COL + Vector((0, 0, ZC - 0.3))
            K.beam(b, p_col, d * R_COL + Vector((0, 0, Z_IN - (R_COL - R_IN) / (R_OUT - R_IN) * (Z_IN - Z_OUT))), 0.6,
                   "Graphite")
            b.sphere(d * (R_IN - 0.1) + Vector((0, 0, Z_IN - 0.9)), 0.35, GOLD, cls="neon", segs=10, rings=6)
            K.rod(b, d * (R_IN - 0.1) + Vector((0, 0, Z_IN - 0.6)), d * (R_IN - 0.1) + Vector((0, 0, Z_IN - 0.2)),
                  0.05, "Graphite", segs=4)
    prof = [(R_IN + 0.2, Z_IN - 0.05), (R_OUT - 0.2, Z_OUT - 0.05), (R_OUT - 0.2, Z_OUT + 0.15),
            (R_IN + 0.2, Z_IN + 0.15), (R_IN + 0.2, Z_IN - 0.05)]
    b.lathe(prof, "GoldLight", segs=48, cls="glass", alpha=0.45, cap_bottom=False, cap_top=False, smooth=False)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.55), margin=1.0)


@model("Lucky_Wheel", CAT_L, "Mutant Wheel, 15 x 6, 16 tall: a big upright prize wheel on an A-frame. Parts: _Disc "
                             "(spins about its local Y axis), _Pointer (top), _Button (the spin button, front right).")
def lucky_wheel(b):
    ZC, R = 8.6, 6.2
    K.plinth(b, (0, 0.3, 0), (13.4, 5.0, 0.6), color="Graphite", trim="GraphiteDark")
    K.glow_strip(b, (-6.0, -2.25, 0.45), (6.0, -2.25, 0.45), 0.12, GOLD)
    # A-frame legs and the axle housing behind the disc
    for sx in (-1, 1):
        K.beam(b, (sx * 5.6, 0.9, 0.7), (sx * 1.2, 0.9, ZC - 0.2), 1.0, "Graphite", d=1.2)
        b.box((sx * 5.6, 0.9, 1.0), (2.0, 2.0, 0.8), "GraphiteDark", bevel=0.2)
        K.vine(b, [(sx * 5.4, 0.2, 0.8), (sx * 4.6, 0.25, 2.6), (sx * 3.9, 0.3, 4.0)], r=0.15, pods=2)
    b.box((0, 0.9, 3.6), (8.0, 0.8, 0.8), "Graphite", bevel=0.15)
    b.cyl((0, 0.0, ZC), 1.25, 1.8, "GraphiteDark", rot=(-90, 0, 0), segs=16, bevel=0.15)
    # pointer arm over the top
    b.tube(catmull([Vector((0, 1.3, ZC + 1.0)), Vector((0, 1.4, ZC + R + 0.4)), Vector((0, 0.6, ZC + R + 1.2)),
                    Vector((0, -1.0, ZC + R + 1.25))], 4), 0.32, "Graphite", sides=8)
    b.set_group("Lucky_Wheel_Pointer")
    b.extrude([(-0.8, 0.85), (0.8, 0.85), (0.0, -0.75)], 0.45, "Brass", loc=(0, -1.25, ZC + R + 0.55), rot=(90, 0, 0),
              bevel=0.1)
    b.ico((0, -1.25, ZC + R + 1.65), 0.45, MAG, cls="neon")
    b.set_group("Lucky_Wheel")
    # the disc (spins)
    b.set_group("Lucky_Wheel_Disc")
    b.cyl((0, -0.25, ZC), R + 0.25, 0.5, "Graphite", rot=(90, 0, 0), segs=48, bevel=0.15)
    cols = ("Crimson", "Aurum", "Teal", "Royal", "Orange", "Nebula", "Lime", "Rose")
    for i, c in enumerate(cols):
        a0 = 90 + 45 * i + 1.2
        b.extrude(_sector(1.2, R - 0.55, a0, a0 + 45 - 2.4, n=6), 0.3, c, loc=(0, -0.85, ZC), rot=(90, 0, 0),
                  bevel=0.06)
        am = math.radians(a0 + 21.3)
        b.sphere((math.cos(am) * (R - 2.2), -1.02, ZC + math.sin(am) * (R - 2.2)), (0.45, 0.12, 0.45), "OffWhite",
                 segs=10, rings=6)
    b.torus((0, -0.85, ZC), R - 0.25, 0.42, "Brass", rot=(90, 0, 0), segs=56, rsegs=8)
    for i in range(16):
        a = math.radians(90 + 22.5 * i + 11.25)
        b.cyl((math.cos(a) * (R - 0.2), -1.0, ZC + math.sin(a) * (R - 0.2)), 0.2, 0.55, "BrassDark", rot=(90, 0, 0),
              segs=8)
    b.cyl((0, -0.9, ZC), 1.2, 0.35, "Graphite", rot=(90, 0, 0), segs=20, bevel=0.1)
    b.sphere((0, -1.25, ZC), (0.8, 0.45, 0.8), "Brass", segs=16, rings=8)
    b.torus((0, -1.08, ZC), 1.05, 0.08, GOLD, rot=(90, 0, 0), segs=24, rsegs=4, cls="neon")
    b.set_group("Lucky_Wheel")
    # spin button
    b.box((5.4, -1.8, 1.4), (1.3, 1.3, 2.2), "Graphite", bevel=0.2)
    b.cyl((5.4, -1.8, 2.5), 0.75, 0.2, "Brass", segs=16, bevel=0.06)
    b.set_group("Lucky_Wheel_Button")
    b.cyl((5.4, -1.8, 2.7), 0.55, 0.3, MAG, segs=16, cls="neon")
    b.set_group("Lucky_Wheel")
    b.meta["render"] = dict(view=(0.4, -1.0, 0.2), margin=1.02)


def _kiosk(b, name, topper):
    """Shared Lucky kiosk, 6 x 4: plinth, counter, screen panel, topper on top."""
    _rbox(b, (0, 0, 0.2), (5.8, 3.8, 0.4), "GraphiteDark", r=0.7)
    _rbox(b, (0, 0, 0.42), (5.5, 3.5, 0.06), "Slab", r=0.6, bevel=0.02)
    _rbox(b, (0, 0.2, 0.45 + 1.4), (5.0, 2.6, 2.8), "Panel", r=0.6)
    _rbox(b, (0, 0.1, 3.4), (5.4, 3.1, 0.3), "Graphite", r=0.7)
    K.glow_strip(b, (-2.1, -1.12, 3.0), (2.1, -1.12, 3.0), 0.12, GOLD)
    for sx in (-1, 1):
        b.box((sx * 2.35, -1.0, 1.85), (0.35, 0.35, 2.8), "Brass", bevel=0.08)
    b.box((0, 1.2, 4.9), (4.8, 0.6, 2.8), "Graphite", bevel=0.18)
    K.board(b, (0, 0.85, 5.0), 4.2, 2.3, trim="Verdigris", group=name + "_Screen", face="Screen", depth=0.25)
    b.box((0, 1.1, 6.45), (5.0, 1.0, 0.3), "Brass", bevel=0.1)
    zt = 6.6
    if topper == "gem":
        b.cyl((0, 1.1, zt), 0.7, 0.4, "BrassDark", r2=0.95, segs=10)
        b.crystal((0, 1.1, zt + 0.3), 0.85, 2.3, "CrystalPink", cls="glass", alpha=0.55)
        b.ico((0, 1.1, zt + 1.2), 0.45, MAG, cls="neon")
    elif topper == "keypad":
        start = len(b.parts)
        b.box((0, 0, 0.15), (2.4, 2.0, 0.3), "Graphite", bevel=0.08)
        for j in range(9):
            b.box((-0.66 + (j % 3) * 0.66, -0.6 + (j // 3) * 0.6, 0.36), (0.5, 0.44, 0.14),
                  GOLD if j == 8 else "Panel", cls="neon" if j == 8 else "paint", bevel=0.04)
        K.rotate_parts(b, start, Matrix.Rotation(math.radians(55), 3, "X"))
        K.translate_parts(b, start, (0, 1.1, zt + 1.0))
        b.box((0, 1.4, zt + 0.35), (1.4, 0.8, 0.7), "GraphiteDark", bevel=0.1)
        K.rod(b, (0.9, 1.5, zt + 1.6), (1.05, 1.6, zt + 2.6), 0.05, "Graphite", segs=6)
        b.sphere((1.06, 1.6, zt + 2.65), 0.12, MAG, cls="neon", segs=8, rings=6)
    else:   # gift
        b.box((0, 1.1, zt + 0.8), (1.9, 1.7, 1.6), "Royal", bevel=0.15)
        b.box((0, 1.1, zt + 0.8), (0.4, 1.76, 1.66), "Aurum", bevel=0.05)
        b.box((0, 1.1, zt + 0.8), (1.96, 0.4, 1.66), "Aurum", bevel=0.05)
        for s in (-1, 1):
            b.torus((s * 0.38, 1.1, zt + 1.85), 0.38, 0.12, "Aurum", rot=(90, s * 35, 0), segs=14, rsegs=6)
        b.sphere((0, 1.1, zt + 1.72), 0.2, "AurumDark", segs=10, rings=6)
        b.ico((0, 0.2, zt + 0.8), 0.18, MAG, cls="neon")


@model("Lucky_StoreKiosk", CAT_L, "Robux Store kiosk, 6 x 4: screen (_Screen) under a pink gem.")
def store_kiosk(b):
    _kiosk(b, "Lucky_StoreKiosk", "gem")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Lucky_CodesKiosk", CAT_L, "Codes kiosk, 6 x 4: screen (_Screen) under a keypad.")
def codes_kiosk(b):
    _kiosk(b, "Lucky_CodesKiosk", "keypad")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Lucky_GiftKiosk", CAT_L, "Gift / Trade kiosk, 6 x 4: screen (_Screen) under a wrapped gift.")
def gift_kiosk(b):
    _kiosk(b, "Lucky_GiftKiosk", "gift")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Lucky_VIPLounge", CAT_L, "VIP Room, 20 x 16: a small lounge with velvet panels, brass trim and a gold glass "
                                 "front. Velvet rope across the door (_Rope: hide it for VIP owners). Replaces the gold "
                                 "statue.")
def vip_lounge(b):
    fz = K.plinth(b, (0, 0, 0), (20.0, 16.0, 0.6), color="Slab", trim="SlabDark")
    yf, yb = -3.6, 7.3
    H = 8.0
    K.panel_wall(b, -9.3, 9.3, yb, fz, H, t=0.7, frame="Graphite", panel="VelvetDark", seam="Brass", every=4.6)
    for sx in (-1, 1):
        start = len(b.parts)
        K.panel_wall(b, yf, yb, 0, fz, H, t=0.7, frame="Graphite", panel="VelvetDark", seam="Brass", every=3.7)
        K.rotate_parts(b, start, K.rotz(90))
        K.translate_parts(b, start, (sx * 9.3, 0, 0))
    K.glass_panel_wall(b, -9.3, 9.3, yf, fz, H, mullion=3.1, frame="BrassDark", glass="GoldLight", alpha=0.4,
                       gap=(-2.6, 2.6))
    for x in (-2.75, 2.75):
        b.box((x, yf, (fz + H) / 2), (0.7, 1.0, H - fz), "Brass", bevel=0.12)
    b.box((0, yf, H - 0.5), (6.2, 1.0, 1.0), "Brass", bevel=0.15)
    # roof with a brass cornice and a raised crown
    b.box((0, (yf + yb) / 2, H + 0.35), (19.6, yb - yf + 1.2, 0.7), "Graphite", bevel=0.2)
    b.box((0, (yf + yb) / 2, H + 0.78), (19.8, yb - yf + 1.4, 0.25), "Brass", bevel=0.08)
    b.box((0, (yf + yb) / 2 + 1.0, H + 1.6), (10.0, 6.0, 1.4), "Graphite", bevel=0.25)
    K.moss(b, (-7.6, 5.0, H + 0.9), 1.2, seed=3)
    K.moss(b, (7.8, 0.0, H + 0.9), 1.0, seed=8)
    # sign over the door
    b.box((0, yf - 0.4, H + 1.9), (6.4, 0.5, 2.2), "Graphite", bevel=0.15)
    K.neon_text(b, "VIP", (0, yf - 0.72, H + 1.9), 1.6, GOLD, depth=0.18)
    # canopy over the porch
    b.box((0, (yf - 7.5) / 2, H - 0.6), (8.4, 7.5 - (-yf) + 0.4, 0.45), "Graphite", bevel=0.15)
    b.box((0, (yf - 7.5) / 2, H - 0.9), (7.8, 7.5 - (-yf) - 0.2, 0.12), "Velvet", bevel=0.03)
    for sx in (-1, 1):
        b.cyl((sx * 3.7, -7.3, fz), 0.28, H - 1.0 - fz, "Brass", segs=10)
        b.cyl((sx * 3.7, -7.3, fz), 0.5, 0.3, "BrassDark", segs=10, bevel=0.06)
    K.glow_strip(b, (-3.9, -7.6, H - 0.6), (3.9, -7.6, H - 0.6), 0.12, GOLD)
    # carpet and stanchions
    b.box((0, -4.9, fz + 0.03), (3.4, 5.8, 0.06), "Velvet", bevel=0.01)
    for sx in (-1, 1):
        x = sx * 2.4
        b.cyl((x, -6.1, fz), 0.45, 0.15, "BrassDark", segs=12, bevel=0.04)
        b.cyl((x, -6.1, fz + 0.15), 0.1, 2.2, "Brass", segs=8)
        b.sphere((x, -6.1, fz + 2.45), 0.22, "Brass", segs=10, rings=6)
    b.set_group("Lucky_VIPLounge_Rope")
    b.tube(catmull([Vector((-2.3, -6.1, fz + 2.2)), Vector((0, -6.1, fz + 1.5)), Vector((2.3, -6.1, fz + 2.2))], 6),
           0.14, "Velvet", sides=8)
    for sx in (-1, 1):
        b.sphere((sx * 2.3, -6.1, fz + 2.22), 0.16, "BrassDark", segs=8, rings=6)
    b.set_group("Lucky_VIPLounge")
    # planters by the door
    for sx in (-1, 1):
        b.box((sx * 5.6, -5.0, fz + 0.6), (2.0, 2.0, 1.2), "Graphite", bevel=0.2)
        K.moss(b, (sx * 5.6, -5.0, fz + 1.2), 0.9, color="Frond", seed=sx + 4, flat=0.8)
    # inside: two velvet sofas, a low table, a gold light ring
    for sx in (-1, 1):
        x = sx * 5.2
        b.box((x, 5.6, fz + 0.5), (5.0, 1.8, 1.0), "Velvet", bevel=0.3)
        b.box((x, 6.3, fz + 1.3), (5.0, 0.5, 1.6), "Velvet", bevel=0.2)
    b.cyl((0, 3.4, fz), 0.3, 0.8, "Brass", segs=8)
    b.cyl((0, 3.4, fz + 0.8), 1.3, 0.2, "GraphiteDark", segs=16, bevel=0.06)
    b.torus((0, 2.0, H - 0.3), 2.2, 0.1, GOLD, segs=32, rsegs=4, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4), margin=1.0)


# =============================================================================================== FAME
@model("Fame_Colonnade", CAT_F, "Hall of Champions, 62 x 18: a curved colonnade opening toward the square, nine bone "
                                "columns, a continuous roof, banner niches on the back wall. Part: _Header "
                                "(SurfaceGui).")
def fame_colonnade(b):
    RW = 68.0
    YC = 8.2 - RW
    AM = math.degrees(math.asin(30.2 / RW))
    RC = RW - 7.0
    AC = math.degrees(math.asin(27.2 / RC))
    _arc_slab(b, RW - 9.6, RW + 0.6, YC, -AM, AM, 0, 0.45, "SlabDark", n=28)
    _arc_slab(b, RW - 9.2, RW + 0.3, YC, -AM, AM, 0.44, 0.06, "Slab", n=28, bevel=0.02)
    fz = 0.5
    ZT = 10.2
    # back wall segments with banner niches, pilasters between
    NW = 8
    for i in range(NW):
        a0 = -AM + 2 * AM * i / NW
        a1 = a0 + 2 * AM / NW
        am = (a0 + a1) / 2
        x, y = _arc_xy(RW, YC, am)
        seg = 2 * RW * math.sin(math.radians((a1 - a0) / 2))
        rot = K.rotz(-am)
        b.box((x, y, (fz + ZT) / 2), (seg + 0.1, 1.0, ZT - fz), "Panel", rot=rot, bevel=0.08)
        nx, ny = _arc_xy(RW - 0.55, YC, am)
        b.box((nx, ny, fz + 5.0), (seg - 2.4, 0.2, 7.2), "PanelDark", rot=rot, bevel=0.05)
        bx, by = _arc_xy(RW - 0.75, YC, am)
        b.box((bx, by, fz + 5.3), (2.6, 0.18, 5.6), "Nebula", rot=rot, bevel=0.06)
        b.box((bx, by, fz + 8.2), (3.0, 0.4, 0.3), "Brass", rot=rot, bevel=0.05)
        ex, ey = _arc_xy(RW - 0.9, YC, am)
        b.ico((ex, ey, fz + 6.2), 0.45, PURPLE, cls="neon")
        px, py = _arc_xy(RW - 0.2, YC, a0)
        b.box((px, py, (fz + ZT) / 2), (0.9, 1.6, ZT - fz + 0.2), "Graphite", rot=K.rotz(-a0), bevel=0.12)
    px, py = _arc_xy(RW - 0.2, YC, AM)
    b.box((px, py, (fz + ZT) / 2), (0.9, 1.6, ZT - fz + 0.2), "Graphite", rot=K.rotz(-AM), bevel=0.12)
    # columns
    NC = 9
    for i in range(NC):
        a = -AC + 2 * AC * i / (NC - 1)
        x, y = _arc_xy(RC, YC, a)
        b.box((x, y, fz + 0.4), (2.0, 2.0, 0.8), "GraphiteDark", rot=K.rotz(-a), bevel=0.2)
        b.cyl((x, y, fz + 0.8), 0.72, ZT - fz - 2.0, "Panel", segs=14)
        for zz in (fz + 2.2, ZT - 2.4):
            b.cyl((x, y, zz), 0.82, 0.3, "Graphite", segs=14, bevel=0.06)
        b.cyl((x, y, ZT - 1.2), 0.75, 0.8, "Verdigris", r2=1.1, segs=14)
        b.box((x, y, ZT - 0.2), (2.0, 2.0, 0.4), "Graphite", rot=K.rotz(-a), bevel=0.12)
        if i in (0, 8):
            K.vine(b, [(x + 0.7, y - 0.7, ZT), (x + 0.9, y - 0.8, 7.0), (x + 0.6, y - 0.8, 3.8), (x + 0.8, y - 0.9, 1.4)],
                   r=0.18, pods=3)
    # roof
    _arc_slab(b, RC - 1.6, RW + 0.5, YC, -AM + 0.1, AM - 0.1, ZT, 0.8, "Graphite", n=28, bevel=0.2)
    _arc_slab(b, RC - 1.3, RW + 0.2, YC, -AM + 0.3, AM - 0.3, ZT + 0.78, 0.2, "Panel", n=28, bevel=0.05)
    edge = [Vector((*_arc_xy(RC - 1.65, YC, -AM + 0.4 + (2 * AM - 0.8) * i / 30), ZT + 0.05)) for i in range(31)]
    b.tube(edge, 0.1, PURPLE, sides=6, cls="neon")
    K.moss(b, (*_arc_xy(RW - 3.0, YC, -AM * 0.7), ZT + 1.0), 1.3, seed=3)
    K.moss(b, (*_arc_xy(RW - 2.0, YC, AM * 0.45), ZT + 1.0), 1.0, seed=6)
    # header board with a small trophy on top
    yfr = YC + RC - 1.6
    for sx in (-1, 1):
        b.box((sx * 7.0, yfr + 0.3, ZT + 1.6), (0.5, 0.5, 1.6), "Graphite", bevel=0.08)
    K.board(b, (0, yfr - 0.1, ZT + 2.8), 17.0, 3.0, trim="Graphite", group="Fame_Colonnade_Header", face="Screen",
            depth=0.5)
    K.glow_strip(b, (-8.2, yfr - 0.4, ZT + 1.25), (8.2, yfr - 0.4, ZT + 1.25), 0.12, PURPLE)
    zt = ZT + 4.3
    b.box((0, yfr - 0.1, zt + 0.2), (1.4, 1.0, 0.4), "Graphite", bevel=0.1)
    b.lathe([(0.0, zt + 0.4), (0.3, zt + 0.4), (0.12, zt + 0.9), (0.2, zt + 1.1), (0.75, zt + 1.6), (0.82, zt + 2.3),
             (0.0, zt + 2.3)], "Aurum", loc=(0, yfr - 0.1, 0), segs=16)
    b.meta["render"] = dict(view=(0.35, -1.0, 0.5), margin=1.0)


@model("Fame_Leaderboard", CAT_F, "Leaderboard, 14 x 3: a tall board on two legs (_Board: SurfaceGui), purple trim, "
                                  "small trophy on top.")
def fame_leaderboard(b):
    K.plinth(b, (0, 0, 0), (13.6, 2.8, 0.4), color="Slab", trim="SlabDark")
    for sx in (-1, 1):
        b.box((sx * 6.2, 0.2, 5.5), (1.0, 1.4, 10.6), "Graphite", bevel=0.2)
        b.box((sx * 6.2, 0.2, 0.9), (1.6, 2.0, 1.0), "GraphiteDark", bevel=0.2)
        b.box((sx * 6.2, 0.2, 10.95), (1.4, 1.8, 0.4), "Verdigris", bevel=0.12)
    K.board(b, (0, 0.2, 6.6), 11.6, 7.4, trim="Graphite", group="Fame_Leaderboard_Board", face="Screen", depth=0.7)
    for zz in (2.82, 10.38):
        K.glow_strip(b, (-5.4, -0.2, zz), (5.4, -0.2, zz), 0.14, PURPLE)
    b.box((0, 0.2, 10.75), (11.4, 0.9, 0.5), "Graphite", bevel=0.12)
    zt = 11.0
    b.box((0, 0.2, zt + 0.3), (1.8, 1.2, 0.6), "GraphiteDark", bevel=0.12)
    b.lathe([(0.0, zt + 0.6), (0.4, zt + 0.6), (0.15, zt + 1.2), (0.25, zt + 1.4), (0.95, zt + 2.0), (1.0, zt + 2.9),
             (0.0, zt + 2.9)], "Aurum", loc=(0, 0.2, 0), segs=16)
    for sx in (-1, 1):
        b.torus((sx * 1.0, 0.2, zt + 2.35), 0.38, 0.1, "Aurum", rot=(90, 0, 0), segs=14, rsegs=5)
    b.ico((0, -0.85, zt + 2.3), 0.3, PURPLE, cls="neon")
    K.moss(b, (-6.2, 0.2, 11.15), 0.6, seed=2)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.25))


@model("Fame_PrestigePortal", CAT_F, "Prestige Portal, round, 12 across: a ring portal on a stepped plinth. "
                                     "Part: _Swirl (the portal face; may turn slowly, still in Reduced Motion).")
def prestige_portal(b):
    z = K.round_plinth(b, (0, 0, 0), 5.6, 0.5, segs=32)
    z = K.round_plinth(b, (0, 0, z - 0.02), 4.5, 0.45, color="SlabLight", segs=32)
    ZC, R = z + 4.6, 3.8
    for sx in (-1, 1):
        b.box((sx * 2.4, 0, z + 0.9), (2.0, 2.4, 1.8), "Graphite", bevel=0.3)
    b.torus((0, 0, ZC), R, 0.6, "Graphite", rot=(90, 0, 0), segs=40, rsegs=10)
    b.torus((0, -0.5, ZC), R - 0.55, 0.16, PURPLE, rot=(90, 0, 0), segs=40, rsegs=6, cls="neon")
    for k in range(6):
        a = math.radians(30 + 60 * k)
        p = Vector((math.cos(a) * R, 0, ZC + math.sin(a) * R))
        b.box(p, (1.1, 1.7, 1.1), "Verdigris", rot=(0, -math.degrees(a), 0), bevel=0.18)
    b.cone((0, 0, ZC + R + 0.4), 0.5, 1.6, "Verdigris", segs=8)
    b.set_group("Fame_PrestigePortal_Swirl")
    b.cyl((0, 0.12, ZC), R - 0.5, 0.12, "VoidPurple", rot=(90, 0, 0), segs=40, cls="glass", alpha=0.6)
    for k in range(3):
        a0 = k * 2 * math.pi / 3
        pts = []
        for i in range(17):
            t = i / 16
            r = 0.35 + (R - 1.0) * t
            a = a0 + t * 1.7 * math.pi
            pts.append(Vector((math.cos(a) * r, -0.05, ZC + math.sin(a) * r)))
        b.tube(pts, [0.16 - 0.08 * i / 16 for i in range(17)], (PURPLE, MAG, "NeonPink")[k], sides=6, cls="neon")
    b.ico((0, -0.08, ZC), 0.45, "NeonWhite", cls="neon")
    b.set_group("Fame_PrestigePortal")
    K.moss(b, (2.6, 1.2, z - 0.4), 0.8, seed=5)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.25))


@model("Fame_ShowcasePedestal", CAT_F, "Showcase pedestal (10 in an arc): a top-10 mutant stands on _Spot; its name "
                                       "goes on _Plate (SurfaceGui, front).")
def showcase_pedestal(b):
    z = K.round_plinth(b, (0, 0, 0), 2.5, 0.35, segs=24)
    b.lathe([(0.0, z - 0.05), (1.85, z - 0.05), (1.55, z + 0.35), (1.42, 2.35), (1.85, 2.7), (0.0, 2.7)], "Panel",
            segs=24)
    b.cyl((0, 0, 2.68), 2.05, 0.38, "Graphite", segs=28, bevel=0.12)
    b.torus((0, 0, 2.86), 2.07, 0.08, PURPLE, segs=36, rsegs=4, cls="neon")
    b.set_group("Fame_ShowcasePedestal_Spot")
    b.cyl((0, 0, 3.05), 1.75, 0.08, "Verdigris", segs=28, bevel=0.03)
    b.set_group("Fame_ShowcasePedestal")
    K.board(b, (0, -1.6, 1.55), 2.1, 0.8, trim="Brass", group="Fame_ShowcasePedestal_Plate", face="Screen",
            depth=0.25, inset=0.15)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


# =============================================================================================== DOCK
DECK = 2.4          # deck top above the model origin (the layout sets the origin 2.4 below the ground)
WATER = -1.6        # sea level in model space


def _planks(b, w, d, along_x=True, n_dark=4):
    """Deck planks across X, covering w x d, top at DECK."""
    n = int(round(d / 0.92))
    pd = d / n
    for i in range(n):
        y = -d / 2 + pd * (i + 0.5)
        col = "TimberDark" if i % n_dark == 2 else "Timber"
        b.box((0, y, DECK - 0.18), (w, pd - 0.08, 0.36), col, bevel=0.06)


def _pile(b, x, y, top, r=0.42):
    b.cyl((x, y, -6.0), r, top + 6.0, "TimberDark", segs=10)
    b.cyl((x, y, top), r + 0.06, 0.2, "Graphite", segs=10)
    b.torus((x, y, WATER + 0.1), r + 0.03, 0.1, "MossDark", segs=12, rsegs=4)


def _rope(b, p0, p1, sag=0.5, r=0.08):
    p0, p1 = Vector(p0), Vector(p1)
    mid = (p0 + p1) / 2 - Vector((0, 0, sag))
    b.tube(catmull([p0, mid, p1], 4), r, "ShoreDark", sides=6)


@model("Dock_Pier", CAT_D, "Pier segment, 8 x 18 (laid end to end): timber deck, deck top 2.4 above the origin, piles "
                           "down to -6, rope rails both sides.")
def dock_pier(b):
    W, L = 7.8, 18.0
    for sx in (-1, 1):
        b.box((sx * 2.6, 0, DECK - 0.58), (0.6, L, 0.45), "TimberDark", bevel=0.08)
    for y in (-8.5, 0.0, 8.5):
        b.box((0, y, DECK - 1.0), (W - 0.4, 0.6, 0.45), "TimberDark", bevel=0.08)
    _planks(b, W, L)
    RT = DECK + 2.2
    for y in (-8.4, 0.0, 8.4):
        for sx in (-1, 1):
            _pile(b, sx * 3.4, y, RT)
    for sx in (-1, 1):
        for y0, y1 in ((-8.4, 0.0), (0.0, 8.4)):
            _rope(b, (sx * 3.4, y0, RT - 0.3), (sx * 3.4, y1, RT - 0.3), sag=0.55)
            _rope(b, (sx * 3.4, y0, RT - 1.2), (sx * 3.4, y1, RT - 1.2), sag=0.4)
        b.sphere((sx * 3.4, 0.0, RT + 0.35), 0.22, BLUE, cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.7, -1.0, 0.55))


@model("Dock_PierEnd", CAT_D, "Pier end, 16 x 10: a wider platform at the end of the pier (the pier joins its back "
                              "edge), same deck height, rope rails, a lantern post, a coil of rope.")
def dock_pier_end(b):
    W, D = 15.8, 9.8
    for x in (-7.0, -2.6, 2.6, 7.0):
        b.box((x, 0, DECK - 0.58), (0.6, D, 0.45), "TimberDark", bevel=0.08)
    for y in (-4.4, 0.0, 4.4):
        b.box((0, y, DECK - 1.0), (W - 0.4, 0.6, 0.45), "TimberDark", bevel=0.08)
    _planks(b, W, D)
    RT = DECK + 2.2
    posts = [(-7.4, -4.4), (0.0, -4.4), (7.4, -4.4), (-7.4, 0.0), (7.4, 0.0), (-7.4, 4.4), (7.4, 4.4), (-4.0, 4.4),
             (4.0, 4.4)]
    for x, y in posts:
        _pile(b, x, y, RT)
    for a, c in (((-7.4, -4.4), (0.0, -4.4)), ((0.0, -4.4), (7.4, -4.4)), ((-7.4, -4.4), (-7.4, 0.0)),
                 ((-7.4, 0.0), (-7.4, 4.4)), ((7.4, -4.4), (7.4, 0.0)), ((7.4, 0.0), (7.4, 4.4)),
                 ((-7.4, 4.4), (-4.0, 4.4)), ((7.4, 4.4), (4.0, 4.4))):
        _rope(b, (a[0], a[1], RT - 0.3), (c[0], c[1], RT - 0.3), sag=0.5)
        _rope(b, (a[0], a[1], RT - 1.2), (c[0], c[1], RT - 1.2), sag=0.35)
    # lantern post on the front-left corner
    lx, ly = -6.6, -3.6
    b.cyl((lx, ly, DECK), 0.5, 0.4, "Graphite", segs=10, bevel=0.08)
    b.cyl((lx, ly, DECK + 0.4), 0.2, 5.0, "Graphite", segs=8)
    b.tube(catmull([Vector((lx, ly, DECK + 5.2)), Vector((lx + 0.4, ly, DECK + 5.9)),
                    Vector((lx + 1.2, ly, DECK + 5.8))], 4), 0.12, "Graphite", sides=6)
    b.cyl((lx + 1.2, ly, DECK + 4.95), 0.42, 0.8, "GlassTint", segs=10, cls="glass", alpha=0.45)
    b.sphere((lx + 1.2, ly, DECK + 5.35), 0.28, BLUE, cls="neon", segs=8, rings=6)
    b.cyl((lx + 1.2, ly, DECK + 5.72), 0.5, 0.18, "Graphite", r2=0.15, segs=10)
    # coil of rope and a crate
    for k in range(3):
        b.torus((4.8, -2.6, DECK + 0.12 + k * 0.18), 0.75 - k * 0.08, 0.12, "ShoreDark", segs=16, rsegs=5)
    b.box((5.6, 1.8, DECK + 0.6), (1.4, 1.4, 1.2), "Timber", bevel=0.12)
    b.box((5.6, 1.8, DECK + 1.22), (1.2, 1.2, 0.05), "TimberDark", bevel=0.02)
    b.meta["render"] = dict(view=(0.7, -1.0, 0.6))


@model("Dock_BaitShack", CAT_D, "Bait shack, 9 x 7: timber shack with a serving window, rod rack, bait cooler, the "
                                "fish log board (_Board: SurfaceGui) and a blue neon fish sign.")
def bait_shack(b):
    b.box((0, 0, 0.25), (9.0, 7.0, 0.5), "TimberDark", bevel=0.12)
    for i in range(8):
        b.box((0, -3.5 + 0.875 * (i + 0.5), 0.52), (8.7, 0.8, 0.06), "Timber", bevel=0.02)
    z0 = 0.55
    x0, x1, y0, y1 = -3.2, 3.2, -0.9, 3.2
    H = 5.8
    # walls (timber), corner posts
    for x in (x0, x1):
        b.box((x, (y0 + y1) / 2, z0 + H / 2), (0.4, y1 - y0, H), "Timber", bevel=0.08)
    b.box((0, y1, z0 + H / 2), (x1 - x0, 0.4, H), "Timber", bevel=0.08)
    b.box((0, y0, z0 + 1.3), (x1 - x0, 0.4, 2.6), "Timber", bevel=0.08)
    b.box((0, y0, z0 + H - 0.5), (x1 - x0, 0.4, 1.0), "Timber", bevel=0.08)
    for zz in (1.2, 2.2, 3.4, 4.6):
        b.box((x0 - 0.22, (y0 + y1) / 2, z0 + zz), (0.06, y1 - y0 - 0.2, 0.08), "TimberDark", bevel=0.01)
        b.box((x1 + 0.22, (y0 + y1) / 2, z0 + zz), (0.06, y1 - y0 - 0.2, 0.08), "TimberDark", bevel=0.01)
    for x in (x0, x1):
        for y in (y0, y1):
            b.box((x, y, z0 + H / 2), (0.6, 0.6, H + 0.1), "Graphite", bevel=0.1)
    b.box((0, y0 - 0.35, z0 + 2.65), (x1 - x0 - 0.4, 1.0, 0.2), "TimberDark", bevel=0.05)   # serving shelf
    b.cyl((1.4, y0 - 0.35, z0 + 2.75), 0.45, 0.45, "Verdigris", segs=12, bevel=0.06)          # bait tub
    b.cyl((1.4, y0 - 0.35, z0 + 3.1), 0.38, 0.06, "MossDark", segs=12)
    # shed roof: high at the front
    zf, zb = z0 + H + 0.9, z0 + H + 0.1
    yr0, yr1 = y0 - 1.6, y1 + 0.2
    L = math.hypot(yr1 - yr0, zf - zb)
    ang = math.degrees(math.atan2(zb - zf, yr1 - yr0))
    b.box((0, (yr0 + yr1) / 2, (zf + zb) / 2), (x1 - x0 + 1.4, L, 0.35), "Graphite", rot=(ang, 0, 0), bevel=0.1)
    for k in range(6):
        x = x0 - 0.4 + (x1 - x0 + 0.8) * (k + 0.5) / 6
        b.box((x, (yr0 + yr1) / 2, (zf + zb) / 2 + 0.2), (0.16, L, 0.12), "GraphiteDark", rot=(ang, 0, 0), bevel=0.03)
    for sx in (-1, 1):
        K.beam(b, (sx * (x1 - 0.3), y0, z0 + H - 1.2), (sx * (x1 - 0.3), yr0 + 0.3, zf - 0.3), 0.3, "Graphite")
    K.moss(b, (x1 - 0.8, y1 - 1.3, zb + 0.35), 0.8, seed=2)
    # neon fish sign on the roof front
    body = [(math.cos(2 * math.pi * i / 16) * 1.1, math.sin(2 * math.pi * i / 16) * 0.55) for i in range(16)]
    b.box((0, yr0 + 0.5, zf + 0.9), (3.6, 0.25, 1.6), "Graphite", bevel=0.08)
    b.extrude(body, 0.14, BLUE, loc=(-0.3, yr0 + 0.32, zf + 0.9), rot=(90, 0, 0), cls="neon")
    b.extrude([(0.0, 0.0), (0.8, 0.55), (0.8, -0.55)], 0.14, BLUE, loc=(0.6, yr0 + 0.32, zf + 0.9), rot=(90, 0, 0),
              cls="neon")
    # fish log board on posts (front left)
    _post_screen(b, -3.0, -2.6, z0, 2.4, 2.0, "Dock_BaitShack_Board", trim="Timber", color="TimberDark", lift=1.6)
    # rod rack on the right side
    b.box((4.0, 0.6, z0 + 0.3), (0.8, 3.6, 0.6), "TimberDark", bevel=0.08)
    b.box((4.0, 0.6, z0 + 3.4), (0.5, 3.6, 0.3), "TimberDark", bevel=0.06)
    for k in range(4):
        y = -0.7 + k * 0.9
        K.rod(b, (4.0, y, z0 + 0.5), (4.3, y + 0.15, z0 + 5.8), 0.06, "Graphite", segs=6)
        b.cyl((4.05, y + 0.02, z0 + 1.3), 0.18, 0.25, "Verdigris", rot=(0, 90, 0), segs=8)
    # bait cooler
    b.box((2.6, -2.5, z0 + 0.5), (1.8, 1.1, 1.0), "Royal", bevel=0.15)
    b.box((2.6, -2.5, z0 + 1.05), (1.9, 1.2, 0.18), "OffWhite", bevel=0.06)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Dock_FishingSpot", CAT_D, "Fishing spot marker, floats on the sea (origin = water level): a ring buoy with a "
                                  "small blue light, ripple rings, and the bobber (_Bobber) in the middle.")
def fishing_spot(b):
    b.torus((0, 0, 0.0), 2.6, 0.07, "Water", segs=40, rsegs=4, scale=(1, 1, 0.35), cls="glass", alpha=0.55)
    b.torus((0, 0, 0.0), 2.0, 0.06, "Water", segs=36, rsegs=4, scale=(1, 1, 0.35), cls="glass", alpha=0.45)
    b.torus((0, 0, 0.05), 1.4, 0.3, "Verdigris", segs=28, rsegs=8)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        b.box((math.cos(a) * 1.4, math.sin(a) * 1.4, 0.05), (0.3, 0.72, 0.68), "Graphite", rot=K.rotz(math.degrees(a)),
              bevel=0.08)
    mx, my = 1.4, 0.0
    b.cyl((mx, my, 0.3), 0.07, 1.2, "Graphite", segs=6)
    b.sphere((mx, my, 1.6), 0.2, BLUE, cls="neon", segs=8, rings=6)
    b.cyl((mx, my, 1.78), 0.24, 0.1, "Graphite", segs=8)
    b.set_group("Dock_FishingSpot_Bobber")
    b.sphere((0, 0, 0.05), 0.32, "OffWhite", segs=14, rings=8)
    b.sphere((0, 0, 0.05), 0.335, "Coral", segs=14, rings=8, cut_below=0.08)
    b.cyl((0, 0, 0.35), 0.04, 0.4, "Graphite", segs=6)
    b.sphere((0, 0, 0.78), 0.07, BLUE, cls="neon", segs=6, rings=4)
    b.set_group("Dock_FishingSpot")
    b.meta["render"] = dict(view=(0.6, -1.0, 0.7))


# =============================================================================================== HATCHERY
HATCH = {
    "Hatch_Sprout": dict(desc="Sprout stand: timber and leaves.", base="Timber", trim="TimberDark", main="Frond",
                         light="MossLight", cradle="Moss", glow="NeonGreen", style="leaf"),
    "Hatch_Bloom": dict(desc="Bloom stand: a fan of rose petals.", base="Panel", trim="PanelDark", main="Rose",
                        light="RoseLight", cradle="RoseDark", glow="NeonPink", style="petal"),
    "Hatch_Toxic": dict(desc="Toxic stand: graphite canopy, toxic barrels, green drips.", base="Graphite",
                        trim="GraphiteDark", main="ToxicGreen", light="SlimeGreen", cradle="ToxicDark",
                        glow="NeonGreen", style="toxic"),
    "Hatch_Gilded": dict(desc="Gilded stand: a brass vault canopy, gold coins.", base="Brass", trim="BrassDark",
                         main="Aurum", light="GoldLight", cradle="AurumDark", glow="NeonGold", style="gilded"),
    "Hatch_Glacier": dict(desc="Glacier stand: an ice canopy with icicles and crystals.", base="Frost",
                          trim="FrostDark", main="Ice", light="Snow", cradle="IceBlue", glow="NeonCyan", style="ice"),
    "Hatch_Void": dict(desc="Void stand: a dark canopy dotted with tiny lights, purple glass.", base="VoidBlack",
                       trim="Obsidian", main="VoidPurple", light="NebulaLight", cradle="NebulaDark",
                       glow="NeonPurple", style="void"),
}


def _hatch(b, name, th):
    fz = K.plinth(b, (0, 0, 0), (11.0, 9.0, 0.5), color="Slab", trim="SlabDark")
    # counter with the three egg cradles
    CY = -1.9
    _rbox(b, (0, CY, fz + 1.2), (10.0, 3.2, 2.4), th["base"], r=0.7)
    _rbox(b, (0, CY - 0.05, fz + 2.55), (10.4, 3.5, 0.32), th["trim"], r=0.8)
    K.glow_strip(b, (-4.6, CY - 1.62, fz + 2.15), (4.6, CY - 1.62, fz + 2.15), 0.13, PINK)
    for sx in (-1, 1):
        b.box((sx * 4.7, CY - 1.55, fz + 1.1), (0.45, 0.25, 2.0), th["trim"], bevel=0.08)
    zt = fz + 2.71
    eggs = []
    for i, x in enumerate((-3.3, 0.0, 3.3)):
        b.lathe([(0.0, zt), (0.85, zt), (1.12, zt + 0.32), (1.0, zt + 0.55), (0.78, zt + 0.42), (0.0, zt + 0.42)],
                th["cradle"], loc=(x, CY, 0), segs=20)
        b.torus((x, CY, zt + 0.5), 0.98, 0.06, th["glow"], segs=24, rsegs=4, cls="neon")
        b.set_group("%s_Egg%d" % (name, i + 1))
        b.cyl((x, CY, zt + 0.4), 0.68, 0.06, th["light"], segs=16)
        b.set_group(name)
        eggs.append((x, CY, zt + 0.46))
    # preview eggs (not exported: the game puts the real eggs on _Egg1..3)
    b.set_group(name + "_refEggs")
    for x, y, z in eggs:
        b.sphere((x, y, z + 0.95), (0.78, 0.78, 1.0), th["light"], segs=16, rings=10)
    b.set_group(name)
    b.meta["export_exclude_groups"] = [name + "_refEggs"]
    # back frame and sign
    PY = 2.7
    for sx in (-1, 1):
        b.box((sx * 4.8, PY, fz + 0.5), (1.3, 1.3, 1.0), th["trim"], bevel=0.2)
        b.box((sx * 4.8, PY, (fz + 8.4) / 2), (0.8, 0.8, 8.4 - fz), th["base"] if th["style"] != "void" else "Obsidian",
              bevel=0.15)
        if th["style"] != "petal":
            K.beam(b, (sx * 4.8, PY - 0.3, 5.0), (sx * 4.8, -3.0, 7.35), 0.42, th["trim"])
    b.box((0, PY, 8.6), (10.4, 0.9, 0.6), th["trim"], bevel=0.15)
    K.board(b, (0, PY - 0.1, 9.9), 7.6, 2.0, trim=th["trim"], group=name + "_Sign", face="Screen", depth=0.45)
    K.glow_strip(b, (-3.6, PY - 0.45, 8.95), (3.6, PY - 0.45, 8.95), 0.1, PINK)
    st = th["style"]
    # canopy (tilted down to the front)
    if st != "petal" and st != "gilded":
        cmat = {"leaf": "TimberDark", "toxic": "Graphite", "ice": "Ice", "void": "VoidBlack"}[st]
        b.box((0, -0.5, 7.75), (10.8, 7.4, 0.4), cmat, rot=(5, 0, 0), bevel=0.12)
    if st == "leaf":
        for k in range(7):
            b.box((-4.5 + k * 1.5, -0.5, 8.0), (0.3, 7.6, 0.18), "Timber", rot=(5, 0, 0), bevel=0.04)
        for k in range(9):
            a = k * 2.39996
            x = math.cos(a) * 3.3 * ((k % 3) + 1) / 3
            y = -0.4 + math.sin(a) * 1.8 * ((k % 3) + 1) / 3
            r = 1.35 + 0.3 * (k % 3)
            b.sphere((x, y, 8.15 - y * 0.08), (r, r * 0.9, r * 0.45), ("Frond", "FrondDark", "Moss")[k % 3], segs=12,
                     rings=7, cut_below=7.9 - y * 0.08)
        for x in (-4.2, 1.5):
            K.vine(b, [(x, -3.6, 7.4), (x + 0.3, -3.75, 6.4), (x - 0.1, -3.7, 5.5)], r=0.12, pods=2,
                   pod_color="NeonMint")
    elif st == "petal":
        hub = Vector((0, PY - 0.4, 8.2))
        for k in range(5):
            ang = -45 + k * 22.5
            start = len(b.parts)
            b.sphere((0, -2.7, 0), (1.9, 3.0, 0.4), ("Rose", "RoseLight")[k % 2], segs=16, rings=8)
            M = K.rotz(ang) @ Matrix.Rotation(math.radians(-15 + 6 * (k % 2)), 3, "X")
            K.rotate_parts(b, start, M)
            K.translate_parts(b, start, hub + Vector((0, 0, 0.2 * (k % 2))))
        b.sphere(hub + Vector((0, -0.2, 0.4)), 0.9, "Aurum", segs=14, rings=8)
        for k in range(6):
            a = math.radians(60 * k)
            b.sphere(hub + Vector((math.cos(a) * 0.75, -0.2 + math.sin(a) * 0.3, 0.9)), 0.18, "GoldLight", segs=8,
                     rings=6)
    elif st == "toxic":
        for k in range(6):
            b.box((-4.4 + k * 1.76, -0.5, 8.03), (0.9, 7.5, 0.2), "GraphiteDark", rot=(5, 0, 0), bevel=0.05)
        for k in range(7):
            x = -4.5 + k * 1.5
            dz = 0.25 + 0.3 * (k % 3)
            b.sphere((x, -4.0, 7.3 - dz), (0.2, 0.2, 0.28 + dz * 0.4), th["light"], segs=8, rings=6)
        for sx in (-1, 1):
            bx = sx * 3.3
            b.cyl((bx, 1.4, fz), 0.85, 2.2, th["main"], segs=16, bevel=0.12)
            for zz in (0.5, 1.6):
                b.torus((bx, 1.4, fz + zz), 0.86, 0.08, "GraphiteDark", segs=20, rsegs=4)
            b.cyl((bx, 1.4, fz + 2.2), 0.7, 0.06, th["glow"], segs=16, cls="neon")
    elif st == "gilded":
        n = 7
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            y0 = -3.9 + 7.0 * t0
            y1 = -3.9 + 7.0 * t1
            z0 = 7.0 + 1.6 * math.sin(math.pi * t0)
            z1 = 7.0 + 1.6 * math.sin(math.pi * t1)
            mid = Vector((0, (y0 + y1) / 2, (z0 + z1) / 2))
            L = math.hypot(y1 - y0, z1 - z0)
            ang = math.degrees(math.atan2(z1 - z0, y1 - y0))
            b.box(mid, (10.8, L + 0.05, 0.35), th["base"] if i % 2 == 0 else th["main"], rot=(ang, 0, 0), bevel=0.06)
        for sx in (-1, 1):
            b.box((sx * 5.25, -0.4, 7.4), (0.3, 7.2, 1.0), th["trim"], bevel=0.08)
        b.sphere((0, -0.4, 8.75), 0.45, "Aurum", segs=12, rings=8)
        for sx in (-1, 1):
            for k in range(4):
                b.cyl((sx * 4.4 + (k % 2) * 0.2 * sx, CY - 0.6, zt + k * 0.2), 0.45, 0.18, "Aurum", segs=14,
                      bevel=0.04)
    elif st == "ice":
        for k in range(9):
            x = -4.8 + k * 1.2
            h = 0.6 + 0.45 * ((k * 7) % 3)
            b.cone((x, -4.05, 7.45 - h), 0.25, h, "IceBlue", rot=(180, 0, 0), segs=6)
        for x, h, tilt in ((-3.6, 2.2, -12), (-2.6, 1.4, 10), (3.0, 2.6, 8), (4.0, 1.5, -10), (0.4, 1.2, 0)):
            b.crystal((x, 0.8, 8.0), 0.55, h, "IceBlue", rot=(tilt, tilt * 0.6, 0), cls="glass", alpha=0.6)
        b.box((0, -0.5, 8.0), (10.2, 6.8, 0.14), "FrostLight", rot=(5, 0, 0), bevel=0.04)
    elif st == "void":
        b.box((0, -0.5, 7.5), (10.4, 7.0, 0.1), "VoidPurple", rot=(5, 0, 0), cls="glass", alpha=0.6)
        pts = [(-4.3, -3.2), (-2.9, -1.0), (-1.2, -2.6), (0.6, -0.4), (2.2, -3.0), (3.9, -1.4), (-3.6, 1.4),
               (-0.6, 1.6), (1.9, 0.9), (4.2, 1.8), (0.0, -3.5), (-2.0, 0.4)]
        for i, (x, y) in enumerate(pts):
            b.ico((x, y, 7.42 + y * 0.087), 0.11 + 0.05 * (i % 2), ("NeonWhite", th["glow"])[i % 3 == 0], cls="neon",
                  subdiv=1)
        for sx in (-1, 1):
            for k in range(4):
                b.ico((sx * 4.8 - sx * 0.42, PY - 0.42, 2.0 + k * 1.6), 0.09, "NeonWhite", cls="neon", subdiv=1)
        b.torus((0, PY - 0.5, 8.6), 1.0, 0.12, th["glow"], rot=(90, 0, 0), segs=24, rsegs=4, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.42))


def _register_hatch(name, th):
    @model(name, CAT_H, "Egg stand, 11 x 9. %s Three egg cradles on the counter (_Egg1..3: the game puts the eggs "
                        "there), sign board above (_Sign: SurfaceGui), pink neon stand line." % th["desc"])
    def _build(b):
        _hatch(b, name, th)
    return _build


for _n, _th in HATCH.items():
    _register_hatch(_n, _th)
