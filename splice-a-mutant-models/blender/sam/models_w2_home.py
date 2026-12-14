"""World redesign: the player labs (building, splicer, Dex terminal, incubator, pedestal, garden wall) and the
things players add to them (feeding boxes, lab upgrades, lab decor)."""
import math

from mathutils import Vector
import random

from .core import model, align, catmull
from . import w2kit as K

CAT = "W2_Home"
CAT_ADD = "W2_LabAddons"
GREEN = K.ACCENT["labs"]


# ----------------------------------------------------------------------------------------------- the lab
HW, HD = 46.0, 28.0          # house footprint
WALL_H = 9.0
VAULT_RISE = 5.2


@model("Home_Lab", CAT, "Player lab: a greenhouse lab with a glass barrel roof. 46 x 28 studs, 15 tall. Inside: "
                        "3 splicer bays on the back wall, a Dex niche on the left, 3 incubator nests on the right, "
                        "back door to the garden.")
def home_lab(b):
    top = K.plinth(b, (0, 0, 0), (HW, HD, 0.8))
    fz = top
    # side walls (build along X then turn)
    for sx in (-1, 1):
        start = len(b.parts)
        K.panel_wall(b, -HD / 2 + 0.3, HD / 2 - 0.3, 0, fz, WALL_H, t=0.7)
        K.rotate_parts(b, start, K.rotz(90))
        K.translate_parts(b, start, (sx * (HW / 2 - 0.35), 0, 0))
    # back wall with the garden door
    K.panel_wall(b, -HW / 2, -4.6, HD / 2 - 0.35, fz, WALL_H, t=0.7)
    K.panel_wall(b, 4.6, HW / 2, HD / 2 - 0.35, fz, WALL_H, t=0.7)
    b.box((0, HD / 2 - 0.35, WALL_H - 0.9), (9.2, 0.8, 1.8), "Panel", bevel=0.1)
    for x in (-4.6, 4.6):
        b.box((x, HD / 2 - 0.35, (fz + WALL_H) / 2), (0.8, 1.1, WALL_H - fz), "Graphite", bevel=0.12)
    b.set_group("Home_Lab_Door")
    for sx in (-1, 1):
        b.box((sx * 2.05, HD / 2 - 0.35, fz + 3.3), (4.0, 0.35, 6.6), "Verdigris", bevel=0.12)
        b.cyl((sx * 2.05, HD / 2 - 0.62, fz + 4.6), 0.75, 0.2, "GlassGreen", rot=(90, 0, 0), segs=16, cls="glass",
              alpha=0.45)
    b.set_group("Home_Lab")
    K.glow_strip(b, (-4.2, HD / 2 - 0.85, fz + 7.0), (4.2, HD / 2 - 0.85, fz + 7.0), 0.14, GREEN)
    # glass front with the entrance in the middle
    K.glass_panel_wall(b, -HW / 2, HW / 2, -HD / 2 + 0.35, fz, WALL_H, mullion=4.6, gap=(-5.0, 5.0))
    b.box((0, -HD / 2 + 0.35, WALL_H - 0.6), (10.6, 0.9, 1.2), "Graphite", bevel=0.15)
    for x in (-5.3, 5.3):
        b.box((x, -HD / 2 + 0.35, (fz + WALL_H) / 2), (1.0, 1.4, WALL_H - fz), "Graphite", bevel=0.15)
        K.glow_strip(b, (x, -HD / 2 - 0.4, fz + 0.6), (x, -HD / 2 - 0.4, WALL_H - 1.3), 0.16, GREEN)
    # entrance step / apron
    b.box((0, -HD / 2 - 1.6, 0.35), (11.0, 3.2, 0.7), "SlabDark", bevel=0.15)
    b.box((0, -HD / 2 - 1.6, 0.72), (10.4, 2.8, 0.06), "Slab", bevel=0.02)
    # barrel-vault roof: graphite ribs, green glass between, solid eaves
    n = 10
    arc = []
    for i in range(n + 1):
        t = i / n
        y = -HD / 2 - 0.4 + (HD + 0.8) * t
        z = WALL_H + 0.3 + VAULT_RISE * (1 - (2 * t - 1) ** 2)
        arc.append((y, z))
    for i in range(n):
        (y0, z0), (y1, z1) = arc[i], arc[i + 1]
        mid = Vector((0, (y0 + y1) / 2, (z0 + z1) / 2))
        L = math.hypot(y1 - y0, z1 - z0)
        ang = math.degrees(math.atan2(z1 - z0, y1 - y0))
        solid = i in (0, n - 1)
        if solid:
            b.box(mid, (HW + 0.6, L + 0.05, 0.4), "Graphite", rot=(ang, 0, 0), bevel=0.1)
        else:
            b.box(mid, (HW - 0.4, L + 0.05, 0.16), "GlassGreen", rot=(ang, 0, 0), cls="glass", alpha=0.42, bevel=0.02)
    for x in [-HW / 2 + 0.2 + i * (HW - 0.4) / 6 for i in range(7)]:
        b.tube([Vector((x, y, z + 0.15)) for y, z in arc], 0.28, "Graphite", sides=8)
    b.box((0, 0, WALL_H + VAULT_RISE + 0.55), (HW + 0.4, 1.2, 0.5), "Verdigris", bevel=0.15)   # ridge cap
    for sx in (-1, 1):                     # gable ends: bone panels under the vault
        pts = [(sx * (HW / 2 - 0.3), y, z) for y, z in arc]
        for i in range(n):
            (y0, z0), (y1, z1) = arc[i], arc[i + 1]
            hgt = (z0 + z1) / 2 - WALL_H
            if hgt > 0.2:
                b.box((sx * (HW / 2 - 0.3), (y0 + y1) / 2, WALL_H + hgt / 2), (0.6, abs(y1 - y0) + 0.02, hgt), "Panel",
                      bevel=0.02)
        b.cyl((sx * (HW / 2 + 0.05), 0, WALL_H + 2.6), 1.3, 0.35, "Graphite", rot=(0, 90, 0), segs=16)
        b.cyl((sx * (HW / 2 + 0.25), 0, WALL_H + 2.6), 0.95, 0.12, "NeonGreen", rot=(0, 90, 0), segs=16, cls="neon")
    # sign over the entrance (owner name goes on the face: SurfaceGui on Home_Lab_Sign)
    K.board(b, (0, -HD / 2 - 0.7, WALL_H + 1.9), 17.0, 3.0, group="Home_Lab_Sign", face="Screen")
    K.glow_strip(b, (-8.2, -HD / 2 - 1.05, WALL_H + 0.45), (8.2, -HD / 2 - 1.05, WALL_H + 0.45), 0.16, GREEN)
    # inside: splicer bays (the Home_Splicer models stand on these), Dex niche, incubator nests
    for i, x in enumerate((-14.0, 0.0, 14.0)):
        b.set_group("Home_Lab_Bay%d" % (i + 1))
        K.hex_pad(b, (x, 6.0, fz), 5.0, 0.3, color="Verdigris", ring=GREEN)
    b.set_group("Home_Lab_DexSpot")
    b.box((-HW / 2 + 3.2, -3.0, fz + 0.06), (4.6, 3.6, 0.12), "Verdigris", bevel=0.04)
    for i in range(3):
        b.set_group("Home_Lab_Nest%d" % (i + 1))
        b.cyl((HW / 2 - 3.4, -7.5 + i * 4.6, fz), 1.7, 0.18, "Verdigris", segs=16, bevel=0.05)
    b.set_group("Home_Lab")
    # walkway stripe from the door to the back door
    b.box((0, -2.0, fz + 0.03), (3.0, HD - 6, 0.06), "SlabLight", bevel=0.01)
    # outside: pipes from the gables into two goo vats at the back corners
    for sx in (-1, 1):
        vx = sx * (HW / 2 - 2.6)
        vy = HD / 2 + 2.2
        b.cyl((vx, vy, 0), 1.9, 0.6, "Graphite", segs=16, bevel=0.15)
        b.cyl((vx, vy, 0.6), 1.6, 4.4, "GlassGreen", segs=16, cls="glass", alpha=0.4)
        b.cyl((vx, vy, 0.7), 1.35, 2.8, "SlimeGreen", segs=16)
        b.cyl((vx, vy, 5.0), 1.85, 0.6, "Graphite", segs=16, bevel=0.15)
        K.pipe(b, [(vx, vy, 5.6), (vx, vy, 7.2), (vx, HD / 2 - 0.2, 8.4)], 0.32)
        K.moss(b, (vx, vy, 5.6), 0.9, seed=sx + 3)
    for sx in (-1, 1):
        K.moss(b, (sx * (HW / 2 - 1.5), -HD / 2 + 1.6, WALL_H + 0.7), 1.2, seed=sx + 7)
        K.vine(b, [(sx * (HW / 2 + 0.1), -HD / 2 + 2.5, WALL_H + 0.4), (sx * (HW / 2 + 0.4), -HD / 2 + 5.5, 6.5),
                   (sx * (HW / 2 + 0.2), -HD / 2 + 3.0, 2.6), (sx * (HW / 2 + 0.3), -HD / 2 + 6.0, 0.9)], r=0.2,
               pods=3)
    b.meta["render"] = dict(view=(0.62, -1.0, 0.55), margin=1.0)


@model("Home_Splicer", CAT, "The splicer machine (one per bay): two glass pods feed a tall glass core with a DNA "
                            "helix on top. Parts: _PodL, _PodR, _Core, _Helix, _Screen, _Button.")
def home_splicer(b):
    K.plinth(b, (0, 0, 0), (10.0, 6.6, 0.7), color="Graphite", trim="GraphiteDark")
    K.hazard_band(b, (0, -3.32, 0.05), 9.4, 0.12, 0.55, n=12)
    for side, grp in ((-1, "Home_Splicer_PodL"), (1, "Home_Splicer_PodR")):
        x = side * 3.5
        b.set_group("Home_Splicer")
        b.cyl((x, 0.4, 0.9), 1.9, 0.8, "Verdigris", segs=20, bevel=0.15)
        b.set_group(grp)
        b.cyl((x, 0.4, 1.7), 1.55, 3.2, "GlassGreen", segs=20, cls="glass", alpha=0.38)
        b.cyl((x, 0.4, 1.75), 1.3, 1.6, "SlimeGreen", segs=20)
        b.set_group("Home_Splicer")
        b.cyl((x, 0.4, 4.9), 1.75, 0.5, "Graphite", segs=20, bevel=0.12)
        b.sphere((x, 0.4, 5.4), (1.55, 1.55, 0.7), "Graphite", segs=18, rings=8, cut_below=5.4)
        b.cyl((x, 0.4, 5.9), 0.75, 0.9, "GraphiteDark", r2=1.05, segs=14)           # intake funnel
        b.torus((x, 0.4, 6.8), 1.05, 0.12, GREEN, cls="neon", segs=24, rsegs=4)
        for k in range(3):
            a = math.radians(90 + 120 * k)
            p = Vector((x + math.cos(a) * 1.62, 0.4 + math.sin(a) * 1.62, 1.7))
            K.rod(b, p, p + Vector((0, 0, 3.2)), 0.12, "Graphite", segs=6)
        # pipe from the pod to the core
        K.pipe(b, [(x, 0.4, 5.6), (x * 0.75, 0.6, 7.2), (side * 1.9, 0.9, 7.0)], 0.3, couplings=True)
    # the core
    b.cyl((0, 0.9, 0.7), 2.3, 1.0, "Graphite", segs=24, bevel=0.2)
    b.set_group("Home_Splicer_Core")
    b.cyl((0, 0.9, 1.7), 1.9, 5.2, "GlassGreen", segs=24, cls="glass", alpha=0.35)
    b.ico((0, 0.9, 4.2), 0.95, "NeonGreen", subdiv=1, cls="neon")
    b.set_group("Home_Splicer")
    for k in range(4):
        a = math.radians(45 + 90 * k)
        p = Vector((math.cos(a) * 2.0, 0.9 + math.sin(a) * 2.0, 1.7))
        K.rod(b, p, p + Vector((0, 0, 5.2)), 0.16, "Graphite", segs=6)
    b.cyl((0, 0.9, 6.9), 2.35, 0.7, "Graphite", segs=24, bevel=0.2)
    b.torus((0, 0.9, 7.25), 2.4, 0.12, GREEN, cls="neon", segs=32, rsegs=4)
    # helix on top, in a verdigris ring
    b.torus((0, 0.9, 9.0), 1.7, 0.2, "Verdigris", rot=(90, 0, 0), segs=28, rsegs=6)
    b.set_group("Home_Splicer_Helix")
    K.helix(b, (0, 0.9, 7.6), 0.8, 2.8, 1.25, 0.16, rung_every=0.45, steps_per_turn=24,
            rung_cols=("NeonGreen", "NeonCyan"))
    b.set_group("Home_Splicer")
    # console at the front with the screen and the big button
    b.box((0, -2.55, 1.6), (3.4, 1.2, 1.9), "Graphite", bevel=0.2)
    b.box((0, -2.75, 3.25), (3.8, 0.5, 2.0), "Graphite", rot=(-18, 0, 0), bevel=0.15)
    b.set_group("Home_Splicer_Screen")
    b.box((0, -3.04, 3.3), (3.3, 0.06, 1.6), "Screen", rot=(-18, 0, 0), bevel=0.01)
    b.set_group("Home_Splicer_Button")
    b.cyl((1.25, -2.55, 2.55), 0.42, 0.25, "NeonGreen", segs=16, cls="neon")
    b.set_group("Home_Splicer")
    b.cyl((1.25, -2.55, 2.5), 0.55, 0.08, "GraphiteDark", segs=16)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Home_DexTerminal", CAT, "Mutant Dex terminal: a console with a big screen and a hologram projector on top. "
                                "Part _Screen. Replaces the old cartoon head.")
def dex_terminal(b):
    K.plinth(b, (0, 0, 0), (4.6, 3.0, 0.4), color="Graphite", trim="GraphiteDark")
    b.box((0, 0.3, 1.6), (3.0, 1.8, 2.4), "Graphite", bevel=0.25)
    b.box((0, -0.55, 2.7), (3.6, 0.8, 0.4), "Verdigris", rot=(-25, 0, 0), bevel=0.12)
    b.box((0, 0.1, 4.3), (4.4, 0.7, 3.0), "Graphite", rot=(-8, 0, 0), bevel=0.2)
    b.set_group("Home_DexTerminal_Screen")
    b.box((0, -0.27, 4.32), (3.8, 0.06, 2.4), "Screen", rot=(-8, 0, 0), bevel=0.01)
    b.set_group("Home_DexTerminal")
    K.glow_strip(b, (-2.15, -0.35, 2.95), (2.15, -0.35, 2.95), 0.1, "NeonCyan")
    # hologram projector: dish, ring and a little helix in a glass dome
    b.cyl((0, 0.25, 5.8), 0.9, 0.5, "GraphiteDark", r2=1.3, segs=16)
    b.torus((0, 0.25, 6.45), 1.25, 0.1, "NeonCyan", cls="neon", segs=24, rsegs=4)
    K.dome(b, (0, 0.25, 6.3), 1.15, alpha=0.4, sz=1.2)
    K.helix(b, (0, 0.25, 6.4), 0.42, 1.1, 1.0, 0.09, rung_every=0.28, steps_per_turn=18,
            rung_cols=("NeonCyan", "NeonGreen"))
    K.pipe(b, [(1.3, 0.9, 0.5), (1.9, 1.2, 1.2), (1.6, 0.9, 3.4)], 0.18)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Home_Incubator", CAT, "Egg incubator (3 per lab, on the nests): a glass dome on a warm base with a timer "
                              "screen. Parts: _Egg (where the egg sits), _Glass, _Screen, _Glow.")
def home_incubator(b):
    b.cyl((0, 0, 0), 1.75, 0.35, "GraphiteDark", segs=20, bevel=0.1)
    b.cyl((0, 0, 0.33), 1.55, 0.7, "Graphite", r2=1.4, segs=20, bevel=0.12)
    b.set_group("Home_Incubator_Glow")
    b.torus((0, 0, 1.06), 1.32, 0.09, "NeonPink", cls="neon", segs=28, rsegs=4)
    b.set_group("Home_Incubator_Egg")
    b.cyl((0, 0, 1.0), 0.75, 0.16, "Verdigris", segs=16, bevel=0.04)
    b.set_group("Home_Incubator_Glass")
    K.dome(b, (0, 0, 1.08), 1.3, alpha=0.38, sz=1.35, segs=20)
    b.set_group("Home_Incubator")
    b.torus((0, 0, 1.1), 1.34, 0.12, "Graphite", segs=24, rsegs=6)
    b.cyl((0, 0, 2.78), 0.36, 0.3, "Graphite", segs=10)
    b.sphere((0, 0, 3.12), 0.2, "NeonPink", cls="neon", segs=8, rings=6)
    for k in range(3):                      # three warming arms over the dome
        a = math.radians(90 + 120 * k)
        p0 = Vector((math.cos(a) * 1.42, math.sin(a) * 1.42, 1.1))
        p1 = Vector((math.cos(a) * 1.25, math.sin(a) * 1.25, 2.2))
        p2 = Vector((0, 0, 2.85))
        b.tube([p0, p1, p2], [0.11, 0.1, 0.08], "Verdigris", sides=6)
    b.box((0, -1.55, 0.55), (1.3, 0.35, 0.62), "Graphite", rot=(-15, 0, 0), bevel=0.08)
    b.set_group("Home_Incubator_Screen")
    b.box((0, -1.73, 0.57), (1.06, 0.05, 0.42), "Screen", rot=(-15, 0, 0), bevel=0.01)
    b.set_group("Home_Incubator")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


@model("Home_Pedestal", CAT, "Front-yard pedestal for the owner's best mutant: a round stepped plinth with a name "
                             "plate. Parts: _Spot (top: the code stands the mutant here), _Plate (SurfaceGui), _Ring.")
def home_pedestal(b):
    z = K.round_plinth(b, (0, 0, 0), 3.15, 0.5, segs=24)
    b.cyl((0, 0, z - 0.02), 2.5, 1.5, "Graphite", r2=2.2, segs=24, bevel=0.2)
    b.set_group("Home_Pedestal_Ring")
    b.torus((0, 0, z + 1.1), 2.32, 0.1, GREEN, cls="neon", segs=40, rsegs=4)
    b.set_group("Home_Pedestal_Spot")
    b.cyl((0, 0, z + 1.46), 2.35, 0.3, "Verdigris", segs=24, bevel=0.1)
    b.set_group("Home_Pedestal")
    b.box((0, -2.55, z + 0.62), (2.6, 0.5, 0.95), "Graphite", rot=(-12, 0, 0), bevel=0.12)
    b.set_group("Home_Pedestal_Plate")
    b.box((0, -2.82, z + 0.64), (2.2, 0.05, 0.64), "Screen", rot=(-12, 0, 0), bevel=0.01)
    b.set_group("Home_Pedestal")
    K.moss(b, (2.1, 1.6, z), 0.7, seed=2, n=3)
    K.moss(b, (-2.3, 1.0, z), 0.55, seed=5, n=3)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


@model("Home_GardenWall", CAT, "Garden wall segment, 8.25 long, 2.6 high: a low concrete wall with a moss top and a "
                               "glow strip, low enough to see the mutants over it. Built along X.")
def garden_wall(b):
    L = 8.25
    b.box((0, 0, 0.25), (L, 1.2, 0.5), "SlabDark", bevel=0.12)
    b.box((0, 0, 1.4), (L - 0.05, 0.9, 1.9), "Slab", bevel=0.14)
    b.box((0, 0, 2.42), (L + 0.02, 1.1, 0.3), "Graphite", bevel=0.1)
    b.box((0, -0.47, 1.1), (L - 0.6, 0.06, 0.1), GREEN, cls="neon", bevel=0.02)
    b.box((0, 0.47, 1.1), (L - 0.6, 0.06, 0.1), GREEN, cls="neon", bevel=0.02)
    for x in (-2.1, 2.1):
        b.box((x, -0.46, 1.6), (0.1, 0.06, 1.4), "SlabDark", bevel=0.02)
        b.box((x, 0.46, 1.6), (0.1, 0.06, 1.4), "SlabDark", bevel=0.02)
    for i, x in enumerate((-2.9, -0.4, 2.3)):
        b.sphere((x, 0.05, 2.62), (1.2 + 0.25 * (i % 2), 0.62, 0.32), ("Moss", "MossDark", "MossLight")[i], segs=12,
                 rings=6, cut_below=2.55)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("Home_GardenPost", CAT, "Garden wall corner / gate post: a square pillar with a glowing cap, 3.6 tall.")
def garden_post(b):
    b.box((0, 0, 0.3), (1.9, 1.9, 0.6), "SlabDark", bevel=0.14)
    b.box((0, 0, 1.75), (1.5, 1.5, 2.4), "Graphite", bevel=0.16)
    b.box((0, 0, 3.05), (1.8, 1.8, 0.3), "Verdigris", bevel=0.1)
    b.sphere((0, 0, 3.4), (0.62, 0.62, 0.5), "GlassGreen", cls="glass", alpha=0.45, segs=14, rings=8, cut_below=3.2)
    b.sphere((0, 0, 3.4), 0.34, GREEN, cls="neon", segs=10, rings=6)
    for k in range(4):
        a = k * 90
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        b.box(d * 0.76 + Vector((0, 0, 1.9)), (0.08, 0.5, 1.6), GREEN, rot=K.rotz(a), cls="neon", bevel=0.02)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


# ------------------------------------------------------------------------------- feeding boxes (garden)
def _feed_base(b, w, d, h=0.5):
    return K.plinth(b, (0, 0, 0), (w, d, h), color="Slab", trim="SlabDark")


@model("Feed_NectarBox", CAT_ADD, "Nectar Box (feeding box tier 1): a timber planter box with nectar flowers and a "
                                  "small sipping tap. Part _Food (the nectar the code fills/empties). 4 x 3.")
def feed_nectar(b):
    z = _feed_base(b, 4.0, 3.0, 0.3)
    b.box((0, 0, z + 0.7), (3.6, 2.6, 1.4), "Timber", bevel=0.14)
    for x in (-1.2, 0, 1.2):
        b.box((x, -1.31, z + 0.7), (0.12, 0.06, 1.3), "TimberDark", bevel=0.02)
    b.set_group("Feed_NectarBox_Food")
    b.box((0, 0, z + 1.36), (3.2, 2.2, 0.12), "RoseLight", bevel=0.03)
    b.box((0, -1.12, z + 1.42), (3.0, 0.05, 0.08), "NeonPink", cls="neon", bevel=0.02)
    b.set_group("Feed_NectarBox")
    for i, (x, y) in enumerate(((-1.1, 0.4), (0.2, -0.3), (1.1, 0.5), (-0.4, 0.6))):
        top = Vector((x, y, z + 2.4 + 0.25 * (i % 2)))
        K.rod(b, (x, y, z + 1.4), top, 0.07, "Moss", segs=6)
        b.cone(top - Vector((0, 0, 0.1)), 0.45, 0.4, ("Rose", "CapLight", "Peach", "Rose")[i], segs=8,
               rot=(180, 0, 0))
        b.sphere(top, 0.16, "NeonYellow", cls="neon", segs=8, rings=6)
    K.pipe(b, [(1.9, 0, z + 1.0), (2.15, 0, z + 1.0), (2.15, 0, z + 0.55)], 0.12, coupling="Brass")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.5))


@model("Feed_GrowthTrough", CAT_ADD, "Growth Trough (tier 2): a long steel trough of green growth mash on legs, with a "
                                     "hopper. Part _Food. 6 x 2.6.")
def feed_trough(b):
    z = _feed_base(b, 6.0, 2.6, 0.3)
    for x in (-2.4, 2.4):
        b.box((x, 0, z + 0.4), (0.4, 2.0, 0.8), "Graphite", bevel=0.1)
    b.extrude([(-2.8, -1.1), (2.8, -1.1), (2.8, 1.1), (-2.8, 1.1)], 0.2, "Graphite", loc=(0, 0, z + 0.9), bevel=0.06)
    for sy in (-1, 1):
        b.box((0, sy * 1.05, z + 1.35), (5.6, 0.18, 1.0), "Panel", rot=(sy * -14, 0, 0), bevel=0.06)
    for sx in (-1, 1):
        b.box((sx * 2.82, 0, z + 1.35), (0.2, 2.2, 1.0), "Panel", bevel=0.06)
    b.set_group("Feed_GrowthTrough_Food")
    b.box((0, 0, z + 1.55), (5.3, 1.9, 0.14), "SlimeGreen", bevel=0.04)
    b.set_group("Feed_GrowthTrough")
    b.box((0, 0, z + 1.12), (5.8, 2.4, 0.08), GREEN, cls="neon", bevel=0.02)
    b.cyl((2.1, 0.55, z + 1.7), 0.35, 0.9, "Verdigris", r2=0.85, segs=12, bevel=0.06)
    b.cyl((2.1, 0.55, z + 2.6), 0.85, 0.25, "Graphite", segs=12, bevel=0.06)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.5))


@model("Feed_MutagenBarrel", CAT_ADD, "Mutagen Barrel (tier 3): a tapped barrel of glowing mutagen in a steel cradle with "
                                      "a drip bowl. Part _Food (the glass gauge). 3.6 x 3.")
def feed_barrel(b):
    z = _feed_base(b, 3.6, 3.0, 0.3)
    for x in (-1.0, 1.0):
        b.box((x, 0, z + 0.45), (0.35, 2.4, 0.9), "Graphite", bevel=0.1)
    b.lathe([(0.0, -1.3), (0.95, -1.3), (1.15, -0.6), (1.2, 0.0), (1.15, 0.6), (0.95, 1.3), (0.0, 1.3)], "Rust",
            loc=(0, 0, z + 1.85), rot=(0, 90, 0), segs=16)
    for xx in (-0.7, 0.7):
        b.torus((xx, 0, z + 1.85), 1.2, 0.08, "GraphiteDark", rot=(0, 90, 0), segs=24, rsegs=4)
    b.set_group("Feed_MutagenBarrel_Food")
    b.box((0, -1.17, z + 1.85), (1.6, 0.08, 0.5), "NeonGreen", cls="neon", bevel=0.03)
    b.set_group("Feed_MutagenBarrel")
    b.cyl((1.3, 0, z + 1.4), 0.18, 0.4, "Brass", rot=(0, 90, 0), segs=10)
    b.cyl((1.6, 0, z + 0.05), 0.5, 0.25, "Graphite", r2=0.62, segs=12)
    b.cyl((1.6, 0, z + 0.25), 0.48, 0.04, "NeonGreen", cls="neon", segs=12)
    b.box((0, 0, z + 3.1), (0.9, 0.9, 0.06), "Hazard", bevel=0.02)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.5))


@model("Feed_GiantChow", CAT_ADD, "Giant Chow (tier 4, for big mutants): a chunky hopper silo pouring into a wide "
                                  "bowl. Part _Food. 5 x 5, 6 tall.")
def feed_giant(b):
    z = _feed_base(b, 5.0, 5.0, 0.35)
    b.cyl((0, -0.6, z), 2.1, 0.9, "Graphite", r2=2.3, segs=20, bevel=0.15)
    b.set_group("Feed_GiantChow_Food")
    b.sphere((0, -0.6, z + 0.82), (1.85, 1.85, 0.45), "Biomass", segs=16, rings=6, cut_below=z + 0.8)
    b.set_group("Feed_GiantChow")
    b.torus((0, -0.6, z + 0.9), 2.2, 0.1, GREEN, cls="neon", segs=32, rsegs=4)
    for sx in (-1, 1):
        b.box((sx * 1.7, 1.5, z + 2.2), (0.4, 0.4, 4.4), "Graphite", bevel=0.1)
    b.cyl((0, 1.5, z + 3.2), 1.0, 1.0, "Panel", r2=1.7, segs=16, bevel=0.1)
    b.cyl((0, 1.5, z + 4.2), 1.7, 1.6, "Panel", segs=16, bevel=0.15)
    b.cyl((0, 1.5, z + 5.8), 1.8, 0.35, "Graphite", segs=16, bevel=0.1)
    K.pipe(b, [(0, 1.5, z + 3.2), (0, 0.6, z + 2.4), (0, -0.2, z + 1.9)], 0.35, couplings=False)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.5))


# ------------------------------------------------------------------------------- lab upgrades (room)
def _upgrade_base(b, accent):
    z = K.plinth(b, (0, 0, 0), (3.6, 3.6, 0.45), color="Graphite", trim="GraphiteDark")
    b.box((0, -1.82, 0.25), (2.6, 0.06, 0.1), accent, cls="neon", bevel=0.02)
    return z


@model("Upgrade_IncomeAmplifier", CAT_ADD, "Income Amplifier: a coil tower with a spinning brass ring and a gold core. "
                                           "Parts _Ring (may spin slowly), _Core.")
def up_income(b):
    z = _upgrade_base(b, "NeonGold")
    b.cyl((0, 0, z), 1.2, 3.2, "Graphite", r2=0.8, segs=16, bevel=0.1)
    for k in range(5):
        b.torus((0, 0, z + 0.6 + k * 0.55), 1.12 - k * 0.07, 0.12, "Brass", segs=20, rsegs=5)
    b.set_group("Upgrade_IncomeAmplifier_Core")
    b.ico((0, 0, z + 4.2), 0.7, "NeonGold", subdiv=1, cls="neon")
    b.set_group("Upgrade_IncomeAmplifier_Ring")
    b.torus((0, 0, z + 4.2), 1.35, 0.12, "BrassDark", rot=(70, 0, 0), segs=24, rsegs=5)
    b.set_group("Upgrade_IncomeAmplifier")
    b.cyl((0, 0, z + 3.2), 0.5, 0.4, "Verdigris", segs=12)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.4))


@model("Upgrade_LootMagnet", CAT_ADD, "Loot Magnet: a horseshoe magnet dish on a swivel post. Parts _Head (may turn "
                                      "slowly), _Glow.")
def up_magnet(b):
    z = _upgrade_base(b, "NeonBlue")
    b.cyl((0, 0, z), 0.5, 2.4, "Graphite", segs=12, bevel=0.08)
    b.cyl((0, 0, z + 2.3), 0.8, 0.35, "Verdigris", segs=14, bevel=0.08)
    b.set_group("Upgrade_LootMagnet_Head")
    pts = [Vector((math.cos(math.radians(a)) * 1.2, 0, z + 3.9 - math.sin(math.radians(a)) * 1.2))
           for a in range(0, 181, 15)]
    b.tube(pts, 0.42, "Red", sides=10)
    for p in (pts[0], pts[-1]):
        b.cyl(p + Vector((0, 0, -0.05)), 0.44, 0.5, "Silver", segs=12)
    b.set_group("Upgrade_LootMagnet_Glow")
    for p in (pts[0], pts[-1]):
        b.cyl(p + Vector((0, 0, 0.42)), 0.3, 0.12, "NeonBlue", segs=10, cls="neon")
    b.set_group("Upgrade_LootMagnet")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Upgrade_PetTrainer", CAT_ADD, "Pet Trainer: a small treadmill pad with a coach screen arm. Parts _Belt, "
                                      "_Screen.")
def up_trainer(b):
    z = _upgrade_base(b, "NeonOrange")
    b.box((0, 0.2, z + 0.35), (2.8, 3.0, 0.7), "Graphite", bevel=0.15)
    b.set_group("Upgrade_PetTrainer_Belt")
    b.box((0, 0.2, z + 0.73), (2.2, 2.7, 0.08), "Rubber", bevel=0.03)
    b.set_group("Upgrade_PetTrainer")
    for x in (-1.25, 1.25):
        b.box((x, 0.2, z + 0.78), (0.12, 2.8, 0.06), "NeonOrange", cls="neon", bevel=0.02)
    b.box((1.45, 1.4, z + 1.8), (0.3, 0.3, 2.4), "Verdigris", bevel=0.08)
    b.box((1.0, 1.4, z + 3.1), (1.4, 0.3, 0.3), "Verdigris", bevel=0.08)
    b.box((0.2, 1.3, z + 3.2), (1.7, 0.4, 1.1), "Graphite", rot=(-10, 0, 0), bevel=0.12)
    b.set_group("Upgrade_PetTrainer_Screen")
    b.box((0.2, 1.08, z + 3.22), (1.45, 0.05, 0.85), "Screen", rot=(-10, 0, 0), bevel=0.01)
    b.set_group("Upgrade_PetTrainer")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


@model("Upgrade_NestWarmer", CAT_ADD, "Nest Warmer: a heat lamp hood over a straw nest ring. Parts _Lamp (glow).")
def up_warmer(b):
    z = _upgrade_base(b, "NeonPink")
    b.torus((0, -0.1, z + 0.35), 1.1, 0.42, "Tan", segs=20, rsegs=8)
    b.cyl((0, -0.1, z), 0.95, 0.3, "WoodDark", segs=16)
    b.box((1.4, 1.4, z + 1.9), (0.35, 0.35, 3.8), "Graphite", bevel=0.08)
    b.tube([Vector((1.4, 1.4, z + 3.7)), Vector((1.2, 1.0, z + 4.2)), Vector((0.3, 0.2, z + 4.0))], 0.16, "Graphite",
           sides=8)
    b.cyl((0.1, -0.05, z + 3.0), 1.05, 1.0, "Verdigris", r2=0.45, segs=16)
    b.set_group("Upgrade_NestWarmer_Lamp")
    b.cyl((0.1, -0.05, z + 2.95), 0.85, 0.08, "NeonOrange", cls="neon", segs=16)
    b.set_group("Upgrade_NestWarmer")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.4))


# ------------------------------------------------------------------------------- lab decor (garden)
@model("LabDecor_FlowerPatch", CAT_ADD, "Flower Patch: a low bed of mutant flowers in a concrete edge. 4 x 4.")
def decor_flowers(b):
    rnd = random.Random(11)
    b.cyl((0, 0, 0), 1.95, 0.4, "SlabDark", segs=10, bevel=0.1)
    b.cyl((0, 0, 0.38), 1.75, 0.08, "DirtDark", segs=10)
    for i in range(9):
        a = i * 2.39996
        r = 0.4 + 1.1 * ((i * 37) % 9) / 9
        x, y = math.cos(a) * r, math.sin(a) * r
        h = rnd.uniform(0.9, 1.7)
        K.rod(b, (x, y, 0.4), (x, y, 0.4 + h), 0.05, "Moss", segs=5)
        col = ("Rose", "CapLight", "Peach", "IceBlue")[i % 4]
        b.sphere((x, y, 0.45 + h), (0.38, 0.38, 0.18), col, segs=10, rings=5)
        b.sphere((x, y, 0.58 + h), 0.11, "NeonYellow", cls="neon", segs=6, rings=4)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.55))


@model("LabDecor_GlowFern", CAT_ADD, "Glow Fern: a fern clump with glowing tips. 3 across.")
def decor_glowfern(b):
    for i in range(9):
        a = math.radians(i * 40)
        d = Vector((math.cos(a), math.sin(a), 0))
        L = 1.4 + 0.3 * (i % 3)
        pts = [Vector((0, 0, 0.1)), d * L * 0.35 + Vector((0, 0, 1.9)), d * L * 0.8 + Vector((0, 0, 1.8)),
               d * L + Vector((0, 0, 1.1))]
        path = catmull(pts, 3)
        b.tube(path, [0.24 * (1 - 0.7 * j / (len(path) - 1)) for j in range(len(path))],
               ("Frond", "FrondDark")[i % 2], sides=6, sy=0.5, twist=0.0)
        b.sphere(pts[-1], 0.14, "NeonMint", cls="neon", segs=6, rings=4)
    b.cyl((0, 0, 0), 0.5, 0.3, "MossDark", segs=8)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("LabDecor_LabBench", CAT_ADD, "Lab Bench: a steel bench with flasks, a microscope and a little goo jar. 5 x 2.")
def decor_bench(b):
    b.box((0, 0, 2.0), (5.0, 2.0, 0.25), "Panel", bevel=0.08)
    for x in (-2.2, 2.2):
        for y in (-0.75, 0.75):
            b.box((x, y, 1.0), (0.22, 0.22, 1.9), "Graphite", bevel=0.05)
    b.box((0, 0, 0.6), (4.6, 1.6, 0.12), "Graphite", bevel=0.04)
    for i, x in enumerate((-1.6, -1.0)):
        b.cyl((x, 0.2, 2.12), 0.3, 0.5, "GlassGreen", r2=0.12, segs=10, cls="glass", alpha=0.45)
        b.cyl((x, 0.2, 2.12), 0.22, 0.25, ("NeonGreen", "NeonPink")[i], r2=0.15, segs=10, cls="neon")
    b.box((1.2, 0.1, 2.3), (0.7, 0.6, 0.3), "Graphite", bevel=0.06)
    b.box((1.25, 0.25, 2.85), (0.22, 0.22, 0.9), "Graphite", rot=(-15, 0, 0), bevel=0.05)
    b.cyl((1.25, 0.05, 3.1), 0.14, 0.5, "Verdigris", rot=(20, 0, 0), segs=8)
    b.cyl((0.0, -0.3, 2.12), 0.35, 0.6, "GlassGreen", segs=12, cls="glass", alpha=0.45)
    b.cyl((0.0, -0.3, 2.14), 0.28, 0.35, "SlimeGreen", segs=12)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("LabDecor_GooLily", CAT_ADD, "Goo Lily: a little goo pond with glowing lily pads. 4 across.")
def decor_goolily(b):
    b.cyl((0, 0, 0), 2.0, 0.45, "Basalt", segs=12, bevel=0.15)
    b.cyl((0, 0, 0.3), 1.7, 0.2, "SlimeGreen", segs=16)
    for i, (x, y, r) in enumerate(((-0.6, 0.3, 0.55), (0.6, -0.4, 0.45), (0.4, 0.8, 0.35))):
        b.cyl((x, y, 0.5), r, 0.06, "Frond", segs=12)
        b.sphere((x + 0.1, y, 0.62), 0.16, ("NeonPink", "NeonMint", "NeonPink")[i], cls="neon", segs=8, rings=5)
    for k in range(5):
        a = k * 1.3
        b.sphere((math.cos(a) * 1.95, math.sin(a) * 1.95, 0.45), (0.45, 0.4, 0.25), "MossDark", segs=8, rings=5)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.6))


@model("LabDecor_LampPost", CAT_ADD, "Lamp Post (garden): a short twin-pod lamp, 6 tall. Part _Light.")
def decor_lamp(b):
    b.cyl((0, 0, 0), 0.75, 0.4, "SlabDark", segs=10, bevel=0.1)
    b.cyl((0, 0, 0.4), 0.22, 4.8, "Graphite", segs=8)
    b.box((0, 0, 4.9), (2.6, 0.3, 0.3), "Verdigris", bevel=0.08)
    b.set_group("LabDecor_LampPost_Light")
    for x in (-1.1, 1.1):
        b.sphere((x, 0, 4.35), (0.42, 0.42, 0.55), "NeonMint", cls="neon", segs=10, rings=6)
    b.set_group("LabDecor_LampPost")
    for x in (-1.1, 1.1):
        b.cyl((x, 0, 4.7), 0.3, 0.2, "Graphite", segs=10)
    K.moss(b, (0, 0, 0.42), 0.5, seed=4, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("LabDecor_GiantMushroom", CAT_ADD, "Giant Mushroom: a purple cap mushroom with glowing gills, 6 tall.")
def decor_mushroom(b):
    b.tube([Vector((0, 0, 0)), Vector((0.3, 0, 2.2)), Vector((0.1, 0, 4.6))], [0.8, 0.55, 0.5], "Stalk", sides=10)
    b.sphere((0.1, 0, 4.6), (2.6, 2.6, 1.3), "Cap", segs=18, rings=8, cut_below=4.5)
    b.cyl((0.1, 0, 4.42), 2.4, 0.12, "NeonPurple", segs=18, cls="neon")
    for k in range(6):
        a = k * 1.05
        b.sphere((0.1 + math.cos(a) * 1.5, math.sin(a) * 1.5, 5.5 - 0.2 * (k % 2)), 0.3, "CapLight", segs=8, rings=5)
    K.moss(b, (0, 0, 0.05), 0.9, seed=6, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("LabDecor_MutantTree", CAT_ADD, "Mutant Tree: a small spiral-trunk tree with pod fruit, 7 tall.")
def decor_tree(b):
    pts = [(math.sin(t * 1.3) * 0.45, math.cos(t * 1.3) * 0.45 - 0.45, t * 1.0) for t in range(0, 6)]
    path = K.tapered_trunk(b, pts, 0.8, 0.42, color="Timber")
    top = path[-1]
    K.canopy(b, (top.x, top.y, top.z + 1.0), 2.6, colors=("Moss", "MossDark", "Frond"), n=4, flat=0.6, seed=2.2)
    for k in range(4):
        a = k * 1.57 + 0.4
        b.sphere((math.cos(a) * 2.0, math.sin(a) * 2.0, 5.0), (0.32, 0.32, 0.42), "NeonPink", cls="neon", segs=8,
                 rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("LabDecor_CrystalRock", CAT_ADD, "Crystal Rock: a basalt rock with cyan crystals. 3 across.")
def decor_crystalrock(b):
    b.ico((0, 0, 0.6), (1.5, 1.2, 0.9), "Basalt", subdiv=1)
    for i, (x, y, h, ax, ay) in enumerate(((0.2, 0.1, 2.4, 0, 8), (-0.6, 0.2, 1.6, -15, -20), (0.7, -0.3, 1.4, 20, 15))):
        b.crystal((x, y, 0.9), 0.38, h, ("Crystal", "CrystalDark", "Crystal")[i], rot=(ax, ay, 0))
    b.cyl((0, 0, 1.25), 0.2, 0.6, "NeonCyan", cls="neon", segs=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("LabDecor_TreasurePillar", CAT_ADD, "Treasure Pillar: a short bone-and-brass column with a glowing gem, 5 tall.")
def decor_pillar(b):
    K.plinth(b, (0, 0, 0), (2.2, 2.2, 0.4))
    b.cyl((0, 0, 0.6), 0.75, 3.3, "Panel", segs=12, bevel=0.1)
    for z in (0.7, 3.6):
        b.cyl((0, 0, z), 0.92, 0.35, "Brass", segs=12, bevel=0.08)
    b.cyl((0, 0, 3.95), 0.6, 0.3, "Brass", r2=0.8, segs=12)
    b.ico((0, 0, 4.75), (0.5, 0.5, 0.7), "NeonGold", subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("LabDecor_GooFountain", CAT_ADD, "Goo Fountain: a round two-tier fountain with green goo. Part _Goo (may "
                                        "bob gently; Reduced Motion keeps it still). 5 across.")
def decor_fountain(b):
    b.lathe([(0.0, 0.0), (2.45, 0.0), (2.5, 0.75), (2.15, 0.85), (2.05, 0.45), (0.0, 0.45)], "Slab", segs=20)
    b.set_group("LabDecor_GooFountain_Goo")
    b.cyl((0, 0, 0.44), 2.08, 0.24, "SlimeGreen", segs=20)
    b.sphere((0, 0, 2.7), (0.85, 0.85, 0.35), "SlimeGreen", segs=14, rings=6, cut_below=2.6)
    b.sphere((0, 0, 3.4), 0.35, "NeonGreen", cls="neon", segs=10, rings=6)
    b.set_group("LabDecor_GooFountain")
    b.cyl((0, 0, 0.7), 0.4, 1.9, "Graphite", segs=10)
    b.cyl((0, 0, 2.4), 1.05, 0.35, "Slab", r2=1.1, segs=16, bevel=0.1)
    b.cyl((0, 0, 2.75), 0.18, 0.5, "Verdigris", segs=8)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.5))
