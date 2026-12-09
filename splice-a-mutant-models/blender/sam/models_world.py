"""Player lab plots (modular, 8-stud grid) and the social plaza / lobby.

Parts meant for a SurfaceGui (name signs, screens, nameplates) are built as
their OWN mesh part (group "<Model>_Sign" / "_Screen" / "_Nameplate") that is a
plain box, so a SurfaceGui can be put straight on its front side in Roblox.
"""
import math
from mathutils import Vector
from .core import (model, align, catmull, bezier, rounded_rect_poly, star_poly, circle_poly,
                   heart_poly)

PLOT = "Plot"
PLAZA = "Plaza"


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def helix(m, start, end, radius, turns, r_tube, col_a="DNA", col_b="DNAPink", rung="EyeWhite",
          rungs=6, flatten=1.0, up=(0, 0, 1), cls="paint", steps=40, flat_v=1.0):
    """DNA double helix between start and end."""
    s, e = Vector(start), Vector(end)
    ax = (e - s)
    L = ax.length
    ax.normalize()
    u = Vector(up) - ax * Vector(up).dot(ax)
    if u.length < 1e-6:
        u = ax.orthogonal()
    u.normalize()
    v = ax.cross(u).normalized()

    def pt(t, phase):
        th = 2 * math.pi * turns * t + phase
        return s + ax * (L * t) + (u * math.cos(th) * flatten + v * math.sin(th) * flat_v) * radius

    for phase, col in ((0.0, col_a), (math.pi, col_b)):
        pts = [pt(i / steps, phase) for i in range(steps + 1)]
        m.tube(pts, r_tube, col, sides=10, cls=cls)
        m.sphere(pts[0], r_tube, col, segs=10, rings=6, cls=cls)
        m.sphere(pts[-1], r_tube, col, segs=10, rings=6, cls=cls)
    for i in range(rungs):
        t = (i + 0.5) / rungs
        a, b = pt(t, 0.0), pt(t, math.pi)
        m.tube([a, b], r_tube * 0.6, rung, sides=8, caps=True)


def panel(m, group, loc, size, color):
    """Flat SurfaceGui target as its own part."""
    prev = m.group
    m.set_group(group)
    m.box(loc, size, color, bevel=0.03, bseg=1)
    m.set_group(prev)


def arrow_poly(length=2.4, shaft=0.5, head=1.2, head_len=0.9):
    hl = length / 2
    return [(-hl, shaft / 2), (hl - head_len, shaft / 2), (hl - head_len, head / 2), (hl, 0),
            (hl - head_len, -head / 2), (hl - head_len, -shaft / 2), (-hl, -shaft / 2)]


def crown(m, base, r=1.2, h=0.8, spikes=5, color="Gold", gem_cols=("HotPink", "Cyan", "Lime")):
    b = Vector(base)
    m.cyl(b, r, h, color, segs=28, bevel=0.12)
    m.torus(b + Vector((0, 0, 0.08)), r, 0.12, "GoldDark", segs=28, rsegs=8)
    for i in range(spikes):
        a = math.radians(90 + 360 * i / spikes)
        p = b + Vector((math.cos(a) * r * 0.86, math.sin(a) * r * 0.86, h - 0.05))
        m.cone(p, 0.36, 0.95, color, segs=12)
        m.sphere(p + Vector((0, 0, 1.0)), 0.2, "GoldLight", segs=12, rings=8)
    for i, gc in enumerate(gem_cols):
        a = math.radians(-90 + (i - 1) * 32)
        p = b + Vector((math.cos(a) * r * 1.0, math.sin(a) * r * 1.0, h * 0.5))
        m.sphere(p, (0.2, 0.12, 0.24), gc, rot=align(Vector((math.cos(a), math.sin(a), 0))), segs=12, rings=8)


def cute_blob(m, base, scale=1.0, color="SlimeMint", dark="SlimeMintDark", light="SlimeMintLight"):
    """The game's mascot blob (used as a statue)."""
    b = Vector(base)
    s = scale
    prof = [(0, 0), (1.2, 0.02), (1.42, 0.25), (1.45, 0.65), (1.3, 1.35), (0.95, 1.9), (0.5, 2.25),
            (0.15, 2.37), (0, 2.38)]
    m.lathe([(r * s, z * s) for r, z in prof], color, loc=b, segs=28)

    def surf_y(z, x):
        zz = z / s
        for (r0, z0), (r1, z1) in zip(prof[:-1], prof[1:]):
            if z0 <= zz <= z1:
                r = (r0 + (r1 - r0) * (zz - z0) / max(z1 - z0, 1e-6)) * s
                return -math.sqrt(max(r * r - x * x, 0.0))
        return 0.0

    # curl on top
    m.tube(catmull([b + Vector((0, 0, 2.3 * s)), b + Vector((0.12 * s, 0, 2.6 * s)),
                    b + Vector((0.32 * s, 0, 2.62 * s))], 4), [r * s for r in (0.24, 0.22, 0.2, 0.18, 0.16, 0.13, 0.1, 0.07, 0.0)], color)
    ez = 1.35 * s
    for sx in (-1, 1):
        x = 0.46 * s * sx
        y = surf_y(ez, x)
        m.eye(b + Vector((x, y + 0.14 * s, ez)), 0.34 * s, look=(sx * 0.12, -1, 0.05))
        cz = 0.95 * s
        cx = 0.86 * s * sx
        m.sphere(b + Vector((cx, surf_y(cz, cx) + 0.06 * s, cz)), (0.2 * s, 0.07 * s, 0.13 * s), "Blush",
                 rot=align(Vector((sx * 0.55, -1, 0))), segs=12, rings=8)
    # smile
    pts = []
    for i in range(9):
        t = i / 8.0
        x = (t - 0.5) * 0.62 * s
        z = 0.88 * s - 0.14 * s * (1 - (2 * t - 1) ** 2)
        pts.append(b + Vector((x, surf_y(z, x) - 0.02 * s, z)))
    m.tube(pts, [0.0, 0.05 * s, 0.07 * s, 0.075 * s, 0.075 * s, 0.075 * s, 0.07 * s, 0.05 * s, 0.0],
           "Mouth", sides=8)
    # gloss highlight
    m.sphere(b + Vector((-0.55 * s, surf_y(1.85 * s, -0.55 * s) + 0.12 * s, 1.85 * s)),
             (0.22 * s, 0.08 * s, 0.34 * s), light, rot=align(Vector((-0.5, -0.8, 0.5))), segs=12, rings=8)


# --------------------------------------------------------------------------
# PLOT
# --------------------------------------------------------------------------
@model("Plot_FloorTile", PLOT, "8x8 stud lab floor tile, top surface at 0.6 studs. Tile on an 8-stud grid "
       "to build each player's lab floor. Anchored, CanCollide on.")
def plot_floor_tile(m):
    m.box((0, 0, 0.27), (8.0, 8.0, 0.54), "LabTealLight", bevel=0.16, bseg=2)
    cols = ("LabWhite", "Ice", "Ice", "LabWhite")
    k = 0
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box((sx * 2.0, sy * 2.0, 0.53), (3.74, 3.74, 0.14), cols[k], bevel=0.06, bseg=2)
            k += 1
    # tiny teal stud where the four panels meet
    m.cyl((0, 0, 0.5), 0.22, 0.1, "LabTeal", segs=16)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.9))


def fence_post(m, x, h=3.0, w=0.72, cap="LabWhite", lamp=False):
    m.box((x, 0, h / 2), (w, w, h), "LabTeal", bevel=0.16)
    m.box((x, 0, 0.25), (w + 0.18, w + 0.18, 0.5), "LabTealDark", bevel=0.14)
    m.box((x, 0, h - 0.05), (w + 0.16, w + 0.16, 0.28), cap, bevel=0.1)
    if lamp:
        m.cyl((x, 0, h + 0.05), 0.2, 0.3, "Steel", segs=12)
        m.sphere((x, 0, h + 0.55), 0.38, "Biomass", cls="neon", segs=16, rings=10)
    else:
        m.sphere((x, 0, h + 0.28), 0.4, cap, segs=18, rings=10)


@model("Plot_Fence", PLOT, "8-stud lab fence segment (along X), ~3.4 tall. Posts sit exactly on both ends, "
       "so tiled segments share posts; cap a run with Plot_FenceCorner.")
def plot_fence(m):
    for x in (-4.0, 4.0):
        fence_post(m, x)
    for z in (0.95, 2.25):
        m.box((0, 0.16, z), (7.4, 0.28, 0.42), "LabTeal", bevel=0.12)
    n = 6
    for i in range(n):
        x = -3.62 + 7.24 * (i + 0.5) / n
        m.extrude(rounded_rect_poly(0.66, 2.75, 0.32), 0.22, "LabWhite", loc=(x, -0.08, 1.52),
                  rot=(90, 0, 0), bevel=0.05, bseg=2)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.45))


@model("Plot_FenceCorner", PLOT, "Corner / end post for Plot_Fence with a glowing Biomass lamp on top.")
def plot_fence_corner(m):
    fence_post(m, 0.0, h=3.2, w=0.92, lamp=True)
    m.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Plot_Gate", PLOT, "Lab entrance arch (12.7 wide, opening 8.8 x 7.6). Plot_Gate_Sign is a flat board "
       "part: put a SurfaceGui on its front side for the owner's name.")
def plot_gate(m):
    H = 7.6           # opening height (under the beam)
    for sx in (-1, 1):
        x = 5.3 * sx
        m.box((x, 0, 0.5), (2.4, 2.4, 1.0), "LabTeal", bevel=0.25)
        m.box((x, 0, (H + 1.6) / 2 + 0.5), (1.8, 1.8, H + 1.6), "LabWhite", bevel=0.28)
        for z in (3.2, 6.0):
            m.box((x, 0, z), (1.96, 1.96, 0.36), "LabTeal", bevel=0.12)
        # top cap + lamp
        top = H + 2.1
        m.box((x, 0, top + 0.2), (2.3, 2.3, 0.5), "LabTeal", bevel=0.2)
        m.cyl((x, 0, top + 0.4), 0.3, 0.35, "Steel", segs=14)
        m.sphere((x, 0, top + 1.15), 0.62, "Biomass", cls="neon", segs=18, rings=12)
        # DNA badge on the pillar front
        m.cyl((x, -0.9, 4.6), 0.72, 0.2, "LabTeal", rot=(90, 0, 0), segs=24, bevel=0.06)
        m.cyl((x, -1.0, 4.6), 0.6, 0.12, "LabWhite", rot=(90, 0, 0), segs=24)
        helix(m, (x, -1.15, 4.12), (x, -1.15, 5.08), 0.24, 1.0, 0.07, rungs=3, up=(1, 0, 0), flatten=1.0)
    # beam between pillars
    m.box((0, 0, H + 0.6), (9.2, 1.7, 1.2), "LabTeal", bevel=0.22)
    # slime oozing over the beam
    m.box((0, -0.02, H + 1.25), (9.0, 1.78, 0.3), "SlimeGreen", bevel=0.14)
    for x, L in ((-3.5, 0.9), (-2.1, 0.55), (-0.6, 1.1), (1.0, 0.6), (2.4, 0.95), (3.7, 0.5)):
        top = Vector((x, -0.9, H + 1.25))
        bot = top + Vector((0, -0.02, -L))
        m.tube([top, top.lerp(bot, 0.5), bot], [0.2, 0.18, 0.2], "SlimeGreen", sides=10)
        m.sphere(bot, 0.25, "SlimeGreen", segs=12, rings=8)
    # sign board above the beam
    m.box((0, 0, H + 2.75), (8.6, 0.7, 2.7), "LabTeal", bevel=0.25)
    for sx in (-1, 1):
        m.cyl((sx * 3.4, 0, H + 1.3), 0.2, 0.3, "Steel", segs=10)
    panel(m, "Plot_Gate_Sign", (0, -0.42, H + 2.75), (7.8, 0.24, 2.0), "LabWhite")
    m.meta["render"] = dict(view=(0.4, -1.0, 0.3))


@model("Plot_NameSign", PLOT, "Standalone sign post. Plot_NameSign_Sign is a flat board part: SurfaceGui "
       "on its front side (player name, lab rank...).")
def plot_name_sign(m):
    for sx in (-1, 1):
        x = 2.1 * sx
        m.cyl((x, 0, 0), 0.5, 0.4, "LabTealDark", segs=16, bevel=0.12)
        m.cyl((x, 0, 0.3), 0.26, 3.4, "LabTeal", segs=16)
        m.sphere((x, 0, 6.05), 0.34, "LabWhite", segs=16, rings=10)
    m.box((0, 0, 4.5), (5.6, 0.5, 2.9), "LabTeal", bevel=0.24)
    m.box((0, 0, 5.95), (4.6, 0.46, 0.3), "LabTealDark", bevel=0.12)
    m.sphere((0, 0, 6.3), 0.32, "Biomass", cls="neon", segs=14, rings=8)
    panel(m, "Plot_NameSign_Sign", (0, -0.3, 4.5), (4.9, 0.18, 2.2), "LabWhite")
    m.meta["render"] = dict(view=(0.45, -1.0, 0.3))


# --------------------------------------------------------------------------
# PLAZA
# --------------------------------------------------------------------------
@model("Plaza_SpawnPad", PLAZA, "Round spawn platform (16 wide, 1 tall) with a DNA logo inlay and a glowing ring. "
       "Put the SpawnLocation (invisible) on top.")
def plaza_spawn_pad(m):
    m.cyl((0, 0, 0), 8.0, 0.5, "LabTealDark", segs=48, bevel=0.2)
    m.cyl((0, 0, 0.2), 7.4, 0.8, "LabWhite", segs=48, bevel=0.3)
    m.cyl((0, 0, 0.98), 5.6, 0.05, "LabTeal", segs=48)
    m.torus((0, 0, 0.98), 6.45, 0.16, "Cyan", segs=56, rsegs=8, cls="neon")
    for i in range(8):
        a = math.radians(22.5 + 45 * i)
        m.cyl((math.cos(a) * 7.0, math.sin(a) * 7.0, 0.92), 0.28, 0.12, "Cyan", segs=12, cls="neon")
    m.cyl((0, 0, 1.0), 4.4, 0.06, "LabWhite", segs=48)
    helix(m, (-3.4, 0, 1.3), (3.4, 0, 1.3), 1.3, 1.5, 0.34, rungs=7, up=(0, 1, 0), flatten=1.0,
          flat_v=0.12, steps=48)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.95))


@model("Plaza_TradeBooth", PLAZA, "Trading table for two players (stand at the front and back). Each player's offer "
       "is shown on a pedestal on the table (left = player A, right = player B).")
def plaza_trade_booth(m):
    # counter
    m.box((0, 0, 1.45), (6.6, 2.8, 2.9), "WoodLight", bevel=0.22)
    m.box((0, 0, 3.08), (7.2, 3.4, 0.42), "Wood", bevel=0.16)
    m.box((0, 0, 0.18), (6.9, 3.1, 0.36), "WoodDark", bevel=0.12)
    # swap arrows on the front
    m.extrude(arrow_poly(), 0.2, "Green", loc=(0, -1.45, 1.95), rot=(90, 0, 0), bevel=0.05, bseg=1)
    m.extrude([(-x, y) for x, y in arrow_poly()], 0.2, "Blue", loc=(0, -1.45, 0.95), rot=(90, 0, 0),
              bevel=0.05, bseg=1)
    # offer pedestals
    for sx in (-1, 1):
        m.cyl((sx * 1.9, 0, 3.28), 0.8, 0.45, "LabTeal", segs=24, bevel=0.1)
        m.cyl((sx * 1.9, 0, 3.7), 0.92, 0.14, "Gold", segs=24, bevel=0.05)
    # posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.cyl((sx * 3.85, sy * 1.95, 3.25), 0.24, 4.1, "LabWhite", segs=14)
            m.sphere((sx * 3.85, sy * 1.95, 3.25), 0.3, "LabWhite", segs=12, rings=8)
    # striped gable roof
    n = 7
    w = 8.6 / n
    ang = math.degrees(math.atan2(1.2, 2.7))
    for i in range(n):
        x = -4.3 + w * (i + 0.5)
        col = "Coral" if i % 2 == 0 else "Cream"
        for sy in (-1, 1):
            m.box((x, sy * 1.36, 7.92), (w + 0.01, 2.95, 0.26), col, rot=(-ang * sy, 0, 0), bevel=0.08, bseg=1)
        for sy in (-1, 1):
            m.sphere((x, sy * 2.75, 7.2), (w * 0.5, 0.2, 0.5), col, segs=14, rings=8, cut_below=None)
    m.cyl((-4.45, 0, 8.52), 0.2, 8.9, "Wood", rot=(0, 90, 0), segs=12)
    # TRADE sign on the ridge
    for sx in (-1, 1):
        m.cyl((sx * 1.4, -0.2, 8.4), 0.14, 0.7, "Wood", segs=8)
    m.box((0, -0.2, 9.6), (4.8, 0.45, 1.5), "Yellow", bevel=0.2)
    m.text("TRADE", (0, -0.55, 9.6), 0.95, 0.24, "OrangeDark")
    m.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Plaza_Leaderboard", PLAZA, "Big leaderboard (12.4 wide). Plaza_Leaderboard_Screen is a flat dark board part: "
       "SurfaceGui on its front side for the top-10 list.")
def plaza_leaderboard(m):
    for sx in (-1, 1):
        x = 4.9 * sx
        m.box((x, 0, 0.3), (1.8, 1.8, 0.6), "LabTealDark", bevel=0.2)
        m.cyl((x, 0, 0.5), 0.5, 2.2, "Steel", segs=16)
    m.box((0, 0, 6.4), (12.4, 1.0, 8.2), "LabTeal", bevel=0.35)
    m.box((0, -0.1, 6.4), (11.6, 1.0, 7.4), "LabWhite", bevel=0.2)
    panel(m, "Plaza_Leaderboard_Screen", (0, -0.55, 6.35), (11.0, 0.22, 6.9), "Screen")
    # crest: ribbon + trophy + stars
    m.box((0, 0, 10.75), (5.4, 0.7, 1.1), "Gold", bevel=0.25)
    for sx in (-1, 1):
        m.extrude([(0, 0.55), (1.0, 0.55), (0.65, 0), (1.0, -0.55), (0, -0.55)], 0.5, "GoldDark",
                  loc=(sx * 2.55, 0.05, 10.75), rot=(90, 0, 0 if sx > 0 else 180), bevel=0.06)
    prof = [(0, 0), (0.95, 0), (0.95, 0.25), (0.45, 0.42), (0.24, 0.8), (0.28, 1.05), (0.85, 1.25),
            (1.18, 1.75), (1.24, 2.35), (0.0, 2.36)]
    m.lathe(prof, "Gold", loc=(0, 0, 11.25), segs=28, sharp=60)
    for sx in (-1, 1):
        m.torus((sx * 1.22, 0, 12.85), 0.42, 0.13, "Gold", rot=(90, 0, 0), segs=20, rsegs=8)
    m.star((0, -1.18, 12.85), 0.5, 0.16, "GoldLight", rot=(90, 0, 0))
    for sx in (-1, 1):
        m.star((sx * 4.0, -0.05, 11.55), 0.75, 0.3, "Yellow", rot=(90, 0, 12 * sx), bevel=0.04)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.25))


@model("Plaza_Podium", PLAZA, "Showcase Arena top-3 podium: 1st centre (top at 4.3), 2nd left, 3rd right. "
       "Each step is 5.6 wide for a mutant on display.")
def plaza_podium(m):
    m.box((0, 0, 0.25), (17.6, 6.4, 0.5), "PurpleDark", bevel=0.2)
    steps = ((0.0, 3.8, "Gold", "1"), (-5.75, 2.8, "Silver", "2"), (5.75, 2.1, "Bronze", "3"))
    for x, h, col, num in steps:
        m.box((x, 0, 0.5 + h / 2), (5.6, 5.4, h), "Purple", bevel=0.28)
        m.box((x, 0, 0.5 + h + 0.18), (5.8, 5.6, 0.4), col, bevel=0.16)
        rd = min(1.45, h * 0.42)
        zc = 0.5 + h * 0.5
        m.cyl((x, -2.6, zc), rd, 0.3, col, rot=(90, 0, 0), segs=32, bevel=0.1)
        m.torus((x, -2.9, zc), rd - 0.12, 0.1, "EyeWhite", rot=(90, 0, 0), segs=32, rsegs=6)
        m.text(num, (x, -2.98, zc - rd * 0.04), rd * 1.35, 0.22, "PurpleDark", bevel=0.03)
    for sx in (-1, 1):
        m.star((sx * 2.05, -2.78, 3.4), 0.42, 0.2, "GoldLight", rot=(90, 0, 0))
    m.meta["render"] = dict(view=(0.35, -1.0, 0.45))


@model("Plaza_ShowcasePedestal", PLAZA, "Showcase Arena pedestal for places 4-10 (top at 3.45). "
       "Plaza_ShowcasePedestal_Nameplate is a flat part: SurfaceGui on its front side.")
def plaza_showcase_pedestal(m):
    m.box((0, 0, 0.3), (4.8, 4.8, 0.6), "PurpleDark", bevel=0.22)
    m.box((0, 0, 1.7), (3.8, 3.8, 2.2), "Purple", bevel=0.32)
    m.box((0, 0, 2.95), (5.0, 5.0, 0.3), "Gold", bevel=0.12)
    m.box((0, 0, 3.27), (4.7, 4.7, 0.36), "Purple", bevel=0.14)
    m.torus((0, 0, 3.45), 1.9, 0.09, "Violet", segs=40, rsegs=6, cls="neon")
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.sphere((sx * 2.2, sy * 2.2, 3.35), 0.26, "GoldLight", segs=12, rings=8)
    m.box((0, -1.92, 1.72), (3.0, 0.16, 1.05), "Gold", bevel=0.07)
    panel(m, "Plaza_ShowcasePedestal_Nameplate", (0, -2.04, 1.72), (2.7, 0.1, 0.8), "Cream")
    m.meta["render"] = dict(view=(0.5, -1.0, 0.55))


@model("Plaza_ShowcaseArch", PLAZA, "Showcase Arena entrance arch (16.6 wide, 14 tall, walk-through opening "
       "13 wide x 8.4 tall under the banner). Yellow marquee bulbs are Neon.")
def plaza_showcase_arch(m):
    R_out, R_in, zc = 8.3, 6.6, 6.2
    for sx in (-1, 1):
        x = 7.45 * sx
        m.box((x, 0, 0.45), (2.5, 2.5, 0.9), "PurpleDark", bevel=0.25)
        m.box((x, 0, (zc + 0.3) / 2 + 0.3), (1.65, 1.65, zc + 0.3), "LabWhite", bevel=0.26)
        m.box((x, 0, 2.6), (1.8, 1.8, 0.35), "Gold", bevel=0.12)
        m.star((x, -0.9, 4.3), 0.55, 0.2, "Gold", rot=(90, 0, 0))
    # semicircular arch band
    n = 40
    poly = [(math.cos(math.pi * i / n) * R_out, math.sin(math.pi * i / n) * R_out) for i in range(n + 1)]
    poly += [(math.cos(math.pi * i / n) * R_in, math.sin(math.pi * i / n) * R_in) for i in range(n, -1, -1)]
    m.extrude(poly, 1.6, "Purple", loc=(0, 0, zc), rot=(90, 0, 0), bevel=0.2, bseg=2)
    # marquee bulbs
    for i in range(1, 14):
        a = math.pi * i / 14
        r = (R_out + R_in) / 2
        m.sphere((math.cos(a) * r, -0.85, zc + math.sin(a) * r), 0.24, "Yellow", cls="neon", segs=12, rings=8)
    # banner
    m.box((0, 0, 9.7), (11.6, 0.6, 2.3), "Gold", bevel=0.28)
    m.box((0, -0.12, 9.7), (11.0, 0.5, 1.8), "GoldLight", bevel=0.16)
    m.text("SHOWCASE", (0, -0.5, 9.7), 1.35, 0.24, "PurpleDark", bevel=0.03)
    # stars on top
    m.star((0, 0, zc + R_out + 0.75), 1.25, 0.5, "Gold", rot=(90, 0, 0), bevel=0.06)
    for sx in (-1, 1):
        a = math.radians(90 - 42 * sx)
        m.star((math.cos(a) * (R_out + 0.5), 0, zc + math.sin(a) * (R_out + 0.5)), 0.8, 0.4, "Yellow",
               rot=(90, 0, -20 * sx), bevel=0.04)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.25))


@model("Plaza_VIPDoor", PLAZA, "VIP Lab entrance with crown sign and red carpet. Plaza_VIPDoor_Doors is its own "
       "part so a script can open it (CanCollide off / tween) for VIP pass owners.")
def plaza_vip_door(m):
    H = 9.0
    for sx in (-1, 1):
        x = 5.0 * sx
        m.box((x, 0, 0.45), (2.2, 2.2, 0.9), "Gold", bevel=0.22)
        m.box((x, 0, H / 2), (1.6, 1.6, H), "Cream", bevel=0.25)
        for z in (3.0, 6.0):
            m.box((x, 0, z), (1.75, 1.75, 0.3), "Gold", bevel=0.1)
        m.sphere((x, -0.85, 7.5), 0.3, "HotPink", segs=14, rings=8)
    m.box((0, 0, H + 0.8), (11.8, 2.0, 1.6), "Velvet", bevel=0.3)
    for z in (H + 0.08, H + 1.52):
        m.box((0, 0, z), (11.9, 2.06, 0.22), "Gold", bevel=0.08)
    # doors (own part)
    m.set_group("Plaza_VIPDoor_Doors")
    for sx in (-1, 1):
        cx = 2.1 * sx
        m.box((cx, 0, H / 2), (4.15, 0.5, H - 0.1), "Velvet", bevel=0.16)
        m.box((cx, -0.18, 0.5), (3.7, 0.3, 0.6), "Gold", bevel=0.1)
        for ix in (-1, 1):
            for iz in range(4):
                m.sphere((cx + ix * 0.95, -0.25, 2.0 + iz * 1.7), (0.2, 0.1, 0.2), "VelvetDark", segs=10, rings=6)
        m.sphere((sx * 0.45, -0.4, 4.6), 0.28, "Gold", segs=14, rings=8)
    m.set_group("Plaza_VIPDoor")
    # carpet
    m.box((0, -3.5, 0.06), (4.2, 5.4, 0.12), "Velvet", bevel=0.05, bseg=1)
    for sx in (-1, 1):
        m.box((sx * 2.0, -3.5, 0.08), (0.2, 5.4, 0.14), "Gold", bevel=0.05, bseg=1)
    # VIP plaque + crown
    m.box((0, 0, H + 2.75), (5.2, 0.7, 2.3), "Gold", bevel=0.25)
    m.box((0, -0.12, H + 2.75), (4.6, 0.6, 1.75), "Velvet", bevel=0.18)
    m.text("VIP", (0, -0.5, H + 2.72), 1.45, 0.26, "GoldLight", bevel=0.04)
    crown(m, (0, 0, H + 3.9), r=1.25, h=0.85)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.3))


@model("Plaza_VelvetRope", PLAZA, "Two gold stanchions with a sagging velvet rope (posts 5.2 apart). "
       "Chain several for queues around the VIP door or showcase.")
def plaza_velvet_rope(m):
    half = 2.6
    top = 3.1
    for sx in (-1, 1):
        x = half * sx
        m.lathe([(0, 0), (0.75, 0), (0.8, 0.12), (0.6, 0.28), (0.26, 0.42), (0, 0.45)], "Gold",
                loc=(x, 0, 0), segs=24, sharp=50)
        m.cyl((x, 0, 0.4), 0.2, top - 0.2, "Gold", segs=14)
        m.sphere((x, 0, top + 0.25), 0.38, "GoldLight", segs=16, rings=10)
        m.cyl((x, 0, top - 0.35), 0.26, 0.3, "GoldDark", segs=14)
    pts = []
    n = 16
    for i in range(n + 1):
        t = i / n
        x = -half + 0.3 + (2 * half - 0.6) * t
        z = top - 0.2 - 1.0 * (1 - (2 * t - 1) ** 2)
        pts.append((x, 0, z))
    m.tube(pts, 0.2, "Velvet", sides=12)
    for p in (pts[0], pts[-1]):
        m.sphere(p, 0.27, "GoldDark", segs=12, rings=8)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.35))


@model("Plaza_CodesTerminal", PLAZA, "Friendly 'CODES' redeem kiosk with a gift on top. "
       "Plaza_CodesTerminal_Screen is a flat part: SurfaceGui (or ProximityPrompt + GUI) on its front side.")
def plaza_codes_terminal(m):
    m.box((0, 0, 0.2), (3.8, 2.8, 0.4), "LabTealDark", bevel=0.15)
    m.box((0, 0, 2.7), (3.2, 2.2, 4.6), "LabTeal", bevel=0.45)
    m.box((0, -1.0, 3.75), (2.75, 0.4, 2.0), "Charcoal", bevel=0.14)
    panel(m, "Plaza_CodesTerminal_Screen", (0, -1.22, 3.75), (2.4, 0.12, 1.62), "Screen")
    cols = ["Red", "Yellow", "Green", "Blue", "Pink", "Orange", "Purple", "Cyan", "Lime"]
    for i in range(3):
        for j in range(3):
            m.box((-0.6 + 0.6 * j, -1.12, 2.35 - 0.42 * i), (0.46, 0.2, 0.32), cols[i * 3 + j], bevel=0.08)
    m.box((0, -1.08, 0.95), (1.7, 0.18, 0.3), "Charcoal", bevel=0.06)
    # sign
    m.box((0, 0, 5.6), (3.9, 0.6, 1.2), "Purple", bevel=0.25)
    m.text("CODES", (0, -0.35, 5.6), 0.72, 0.2, "EyeWhite", bevel=0.025)
    # gift on top
    m.box((0, 0, 6.65), (1.2, 1.2, 0.9), "HotPink", bevel=0.12)
    m.box((0, 0, 6.65), (0.28, 1.24, 0.94), "Yellow", bevel=0.05)
    m.box((0, 0, 6.65), (1.24, 0.28, 0.94), "Yellow", bevel=0.05)
    for sx in (-1, 1):
        m.torus((sx * 0.3, 0, 7.3), 0.26, 0.1, "Yellow", rot=(90, sx * 35, 0), segs=16, rsegs=6)
    m.sphere((0, 0, 7.17), 0.14, "Yellow", segs=10, rings=6)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.3))


@model("Plaza_Fountain", PLAZA, "Lobby centrepiece: slime fountain (15 wide) with the mascot blob statue. "
       "Slime water is Glass; the streams and bubbles are Neon.")
def plaza_fountain(m):
    # plinth + rounded basin wall
    m.cyl((0, 0, 0), 7.7, 0.32, "LabTeal", segs=56, bevel=0.12)
    m.torus((0, 0, 0.85), 6.9, 0.55, "LabWhite", scale=(1, 1, 1.0), segs=56, rsegs=12)
    m.cyl((0, 0, 0.3), 7.45, 0.55, "LabWhite", segs=56, bevel=0.1)
    m.cyl((0, 0, 0.3), 6.5, 0.45, "BiomassDark", segs=48)
    m.cyl((0, 0, 0.74), 6.45, 0.48, "SlimeGreen", segs=48, cls="glass", alpha=0.45)
    # column + upper bowl
    m.lathe([(1.4, 0.7), (1.2, 1.05), (0.85, 1.6), (0.7, 2.6), (0.78, 3.2), (1.1, 3.55), (0, 3.56)],
            "LabWhite", segs=32)
    m.torus((0, 0, 2.1), 0.76, 0.14, "LabTeal", segs=28, rsegs=8)
    m.lathe([(0, 3.4), (0.9, 3.42), (1.9, 3.62), (2.75, 4.1), (2.95, 4.45), (2.75, 4.62), (0, 4.63)],
            "LabTeal", segs=36, sharp=70)
    m.cyl((0, 0, 4.5), 2.62, 0.14, "SlimeGreen", segs=36)
    # slime curtain pouring off the bowl into the basin + splash ring
    m.cyl((0, 0, 1.2), 3.25, 3.3, "SlimeGreen", r2=2.92, cap=False, segs=40, cls="glass", alpha=0.45)
    m.torus((0, 0, 1.24), 3.3, 0.2, "Biomass", segs=48, rsegs=8, cls="neon")
    for i in range(10):
        a = math.radians(18 + 36 * i)
        d = Vector((math.cos(a), math.sin(a), 0))
        m.sphere(d * 2.93 + Vector((0, 0, 4.42)), (0.32, 0.32, 0.42), "SlimeGreen", segs=12, rings=8)
    # bubbles
    for (x, y, r) in ((-4.2, -3.1, 0.32), (3.6, -3.9, 0.26), (-1.6, -5.2, 0.22), (4.9, 1.8, 0.3),
                      (-5.1, 2.0, 0.24), (1.2, 5.3, 0.28)):
        m.sphere((x, y, 1.25), r, "Bubble", cls="neon", segs=12, rings=8)
    # statue
    m.cyl((0, 0, 4.55), 1.25, 0.35, "LabWhite", segs=28, bevel=0.1)
    cute_blob(m, (0, 0, 4.85), scale=1.4)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.55))
