"""Update 3: the 25 swords (5 Sword Stands x 5 rarities).

Grip at the origin, blade forward (-Y = Roblox -Z), edge down. Markers: _Att_Grip, _Att_BladeBase, _Att_BladeTip
(tiny parts; the code turns them into Attachments for the Trail and hides them).
Commons are plain; Legendaries are big and glow. Sizes 3.6 (Common, stand 1) to 5.0 studs (Legendary)."""
import math
import random

from mathutils import Vector, Matrix

from .core import model, align, catmull, star_poly
from .kit_u3 import loft, ycyl, yring, marker, stations, blade, blade_point, grip, bar_guard

CAT = "Swords"


def dips(u, centres, depth, width):
    d = 0.0
    for c in centres:
        if abs(u - c) < width:
            d = max(d, depth * (1 - abs(u - c) / width))
    return d


def finish(b, y0, L, tip_z=0.0, base_z=0.0):
    marker(b, "Grip", (0, 0, 0))
    marker(b, "BladeBase", (0, y0 - 0.05, base_z))
    marker(b, "BladeTip", (0, y0 - L + 0.08, tip_z))


def pommel_ball(b, y, r, color, cap=None):
    b.sphere((0, y + r * 0.7, 0), r, color, segs=12, rings=8)
    if cap:
        b.sphere((0, y + r * 1.55, 0), r * 0.45, cap, segs=8, rings=6)


# ====================================================================== Stand 1: Crystal Field
@model("Sword_RustyBlade", CAT, "Common. A short, chipped, rusty sword with a plain iron guard and a leather grip.")
def rusty_blade(b):
    G = 0.85
    grip(b, G, 0.075, "Brown", wrap="TimberDark", n_wrap=5)
    pommel_ball(b, G / 2, 0.13, "DarkGrey")
    gy = -G / 2 - 0.07
    bar_guard(b, gy, 0.82, "DarkGrey", depth=0.14, thick=0.18)
    y0, L = gy - 0.07, 2.35
    ch = [0.22, 0.47, 0.71]
    st = stations(L, w=lambda u: 0.42 - 0.05 * u - dips(u, ch, 0.07, 0.035),
                  c=lambda u: dips(u, ch, 0.07, 0.035) / 2 - dips(u, [0.36, 0.83], 0.05, 0.03) / 2,
                  t=lambda u: 0.065, n=40, tip=0.32)
    blade(b, st, "Rust", y0, edge="Bronze")
    # rust blotches on both faces
    rnd = random.Random(3)
    for k in range(6):
        u = 0.1 + 0.75 * rnd.random()
        side = (-1, 1)[k % 2]
        p = blade_point(st, u, y0=y0, where="face", side=side, dz=rnd.uniform(-0.08, 0.08))
        b.sphere(p, (0.03, rnd.uniform(0.07, 0.13), rnd.uniform(0.05, 0.09)), "DirtDark", segs=8, rings=5)
    finish(b, y0, L)


@model("Sword_BoneKnife", CAT, "Uncommon. A curved bone blade with a jagged, tooth-like back, horn guard spurs and a "
                               "cord-wrapped grip.")
def bone_knife(b):
    G = 0.85
    grip(b, G, 0.08, "TimberDark", wrap="Wood", n_wrap=6, wrap_r=0.025)
    b.sphere((0, G / 2 + 0.1, 0), (0.12, 0.15, 0.12), "BoneDark", segs=10, rings=7)
    b.cone((0, G / 2 + 0.18, 0.05), 0.05, 0.22, "Bone", rot=(-60, 0, 0), segs=6)
    gy = -G / 2 - 0.06
    yring(b, gy, 0.1, 0.05, "BoneDark", segs=10)
    for sz in (-1, 1):
        pts = [Vector((0, gy, 0)), Vector((0, gy - 0.05, sz * 0.22)), Vector((0, gy - 0.2, sz * 0.36))]
        b.tube(catmull(pts, 3), [0.07, 0.05, 0.035, 0.022, 0.015, 0.008, 0.004], "Bone", sides=6)
    y0, L = gy - 0.05, 2.45
    st = stations(L, w=lambda u: 0.5 - 0.12 * u, c=lambda u: 0.2 * u * u, t=lambda u: 0.07,
                  sp=lambda u: 0.035, n=14, tip=0.4, tip_at="top")
    blade(b, st, "Bone", y0, edge="Cream")
    # teeth along the back
    for k in range(7):
        u = 0.08 + k * 0.11
        p = blade_point(st, u, y0=y0, where="top")
        b.cone(p - Vector((0, 0, 0.02)), 0.045, 0.12, "BoneDark", rot=(25, 0, 0), segs=5)
    finish(b, y0, L, tip_z=0.2)


@model("Sword_SlimeSaber", CAT, "Rare. A curved green slime blade with a glowing core and slime drips, on a lab-steel "
                                "guard with a small glowing vial.")
def slime_saber(b):
    G = 0.9
    grip(b, G, 0.08, "Graphite", wrap="LabTeal", n_wrap=4)
    b.cyl((0, G / 2 + 0.2, 0), 0.1, 0.2, "Steel", rot=(-90, 0, 0), segs=10, bevel=0.03)
    b.sphere((0, G / 2 + 0.24, 0), 0.09, "SlimeGreen", segs=10, rings=7)
    gy = -G / 2 - 0.06
    yring(b, gy, 0.2, 0.06, "Steel", segs=14)
    b.box((0, gy, 0), (0.16, 0.12, 0.62), "SteelDark", bevel=0.05)
    # vial on the guard (left side, shows in the icon)
    b.cyl((-0.13, gy + 0.02, -0.28), 0.06, 0.3, "GlassGreen", rot=(-10, 0, 0), cls="glass", alpha=0.45, segs=8)
    b.cyl((-0.13, gy + 0.02, -0.26), 0.04, 0.22, "NeonGreen", rot=(-10, 0, 0), cls="neon", segs=8)
    y0, L = gy - 0.06, 2.7
    st = stations(L, w=lambda u: 0.44 - 0.08 * u, c=lambda u: 0.22 * u * u, t=lambda u: 0.08,
                  sp=lambda u: 0.03, n=14, tip=0.38, tip_at="top")
    blade(b, st, "SlimeGreen", y0, edge="SlimeMintLight", core="NeonGreen")
    # drips hanging from the edge
    for u, ln in ((0.18, 0.18), (0.38, 0.28), (0.55, 0.14), (0.72, 0.22)):
        p = blade_point(st, u, y0=y0, where="bot") + Vector((0, 0, 0.03))
        b.tube([p, p - Vector((0, 0.02, ln * 0.6)), p - Vector((0, 0.03, ln))], [0.05, 0.035, 0.03],
               "SlimeGreen", sides=7)
        b.sphere(p - Vector((0, 0.03, ln + 0.02)), 0.055, "SlimeGreen", segs=8, rings=6)
    for u in (0.3, 0.62):
        p = blade_point(st, u, y0=y0, where="face", side=-1)
        b.sphere(p, 0.05, "SlimeMintLight", segs=8, rings=6)
    finish(b, y0, L, tip_z=0.2)


@model("Sword_ToxicKatana", CAT, "Epic. A long curved dark blade with a glowing toxic-green edge, a hexagon hazard "
                                 "guard, a wrapped grip and a hanging hazard tag.")
def toxic_katana(b):
    G = 1.1
    grip(b, G, 0.075, "OozeDark", wrap="Ooze", n_wrap=7, wrap_r=0.022)
    b.cyl((0, G / 2 + 0.07, 0), 0.085, 0.07, "Charcoal", rot=(-90, 0, 0), segs=8, bevel=0.02)
    gy = -G / 2 - 0.04
    b.cyl((0, gy + 0.04, 0), 0.3, 0.07, "ToxicDark", rot=RY_(), segs=6, bevel=0.02)
    b.cyl((0, gy + 0.05, 0), 0.24, 0.09, "Hazard", rot=RY_(), segs=6)
    b.cyl((0, gy + 0.06, 0), 0.13, 0.11, "Charcoal", rot=RY_(), segs=6)
    for sz in (-1, 1):
        b.box((0, gy + 0.01, sz * 0.21), (0.08, 0.05, 0.1), "ToxicGreen", cls="neon", bevel=0.01)
    # hazard tag on a short cord from the pommel
    pt = Vector((0, G / 2 + 0.08, -0.06))
    b.tube([pt, pt + Vector((0, 0.05, -0.18)), pt + Vector((0, 0.04, -0.3))], 0.012, "Black", sides=4)
    b.extrude([(-0.14, 0), (0.07, -0.12), (0.07, 0.12)], 0.025, "Hazard", loc=pt + Vector((0, 0.04, -0.38)),
              rot=(0, 90, 0), bevel=0.01)
    b.extrude([(-0.07, 0), (0.035, -0.06), (0.035, 0.06)], 0.03, "Black", loc=pt + Vector((0, 0.04, -0.385)),
              rot=(0, 90, 0))
    y0, L = gy - 0.03, 3.05
    st = stations(L, w=lambda u: 0.32 - 0.05 * u, c=lambda u: 0.32 * u * u, t=lambda u: 0.06,
                  sp=lambda u: 0.035, n=16, tip=0.32, tip_at="top")
    blade(b, st, "Charcoal", y0, edge="ToxicGreen", edge_cls="neon", edge_h=0.07)
    for side in (-1, 1):
        for k, (u, dz, r) in enumerate(((0.08, 0.0, 0.035), (0.13, 0.05, 0.026), (0.19, -0.02, 0.03),
                                        (0.26, 0.04, 0.02), (0.45, 0.0, 0.022))):
            p = blade_point(st, u, y0=y0, where="face", side=side, dz=dz)
            b.sphere(p, r, "ToxicGreen", cls="neon", segs=8, rings=5)
    for u, ln in ((0.3, 0.16), (0.52, 0.22), (0.7, 0.12)):
        p = blade_point(st, u, y0=y0, where="bot") + Vector((0, 0, 0.02))
        b.tube([p, p - Vector((0, 0.01, ln))], [0.03, 0.02], "ToxicGreen", cls="neon", sides=6)
        b.sphere(p - Vector((0, 0.01, ln + 0.015)), 0.032, "ToxicGreen", cls="neon", segs=8, rings=5)
    finish(b, y0, L, tip_z=0.32)


def RY_():
    return (90, 0, 0)


@model("Sword_MutantCleaver", CAT, "Legendary. A huge chipped cleaver overgrown with purple mutant flesh: watching "
                                   "eyes, bone spikes and glowing green veins.")
def mutant_cleaver(b):
    G = 1.0
    grip(b, G, 0.09, "BoneDark", wrap="Abyss", n_wrap=5)
    b.sphere((0, G / 2 + 0.16, 0), 0.17, "Abyss", segs=12, rings=8)
    b.eye((-0.06, G / 2 + 0.16, 0.02), 0.11, look=(-1, 0.2, 0.1), style="slit", iris="NeonGreen", tilt=0)
    gy = -G / 2 - 0.08
    b.box((0, gy, 0.1), (0.26, 0.16, 0.95), "Graphite", bevel=0.06)
    b.sphere((0, gy, 0.5), (0.18, 0.15, 0.18), "Abyss", segs=10, rings=7)
    y0, L = gy - 0.08, 3.1
    chips = [0.3, 0.52, 0.8]
    st = stations(L, w=lambda u: 1.05 - dips(u, chips, 0.06, 0.03) + 0.0 * u,
                  c=lambda u: 0.32 + dips(u, chips, 0.06, 0.03) / 2,
                  t=lambda u: 0.09, sp=lambda u: 0.07, n=36, tip=0.45, tip_at=0.62)
    blade(b, st, "Graphite", y0, edge="Steel")
    # cleaver hole
    hole = Vector((0, y0 - 0.42, 0.62))
    b.torus(hole, 0.1, 0.035, "SteelDark", rot=(0, 90, 0), segs=12, rsegs=4)
    b.cyl(hole - Vector((0.095, 0, 0)), 0.09, 0.19, "Black", rot=(0, 90, 0), segs=12)
    # flesh growing along the spine
    rnd = random.Random(11)
    for k in range(9):
        u = 0.18 + k * 0.08
        p = blade_point(st, u, y0=y0, where="top") + Vector((0, 0, -0.03))
        r = 0.13 + 0.06 * math.sin(k * 1.7)
        b.sphere(p, (r * 1.2, r * 1.3, r), ("Abyss", "AbyssLight")[k % 2], segs=10, rings=7)
    for u, rr in ((0.32, 0.11), (0.62, 0.09)):
        p = blade_point(st, u, y0=y0, where="top")
        b.eye(p + Vector((-0.12, 0, 0.0)), rr, look=(-1, 0, 0.35), style="slit", iris="NeonGreen")
    for u in (0.24, 0.48, 0.72, 0.86):
        p = blade_point(st, u, y0=y0, where="top")
        b.cone(p + Vector((0, 0, 0.02)), 0.06, 0.28 + 0.06 * rnd.random(), "Bone", rot=(-25, 0, 0), segs=6)
    # glowing veins on both faces
    for side in (-1, 1):
        for k, (u0, u1) in enumerate(((0.2, 0.55), (0.45, 0.82), (0.3, 0.68))):
            pts = []
            for j in range(6):
                u = u0 + (u1 - u0) * j / 5
                p = blade_point(st, u, y0=y0, where="face", side=side,
                                dz=0.28 - k * 0.18 + 0.07 * math.sin(j * 2.1 + k))
                pts.append(p)
            b.tube(pts, 0.022, "NeonGreen", cls="neon", sides=5)
    finish(b, y0, L, tip_z=0.62, base_z=0.32)


# ====================================================================== Stand 2: Frozen Mine
@model("Sword_IronSword", CAT, "Common. A plain straight iron sword: double edge, dark fuller, simple cross-guard.")
def iron_sword(b):
    G = 0.9
    grip(b, G, 0.075, "Brown", wrap="WoodDark", n_wrap=5)
    b.cyl((0, G / 2 + 0.12, 0), 0.13, 0.08, "SteelDark", rot=(-90, 0, 0), segs=12, bevel=0.03)
    gy = -G / 2 - 0.07
    bar_guard(b, gy, 0.95, "SteelDark", depth=0.14, thick=0.18, end_r=0.07)
    y0, L = gy - 0.07, 2.6
    st = stations(L, w=lambda u: 0.4 - 0.08 * u, t=lambda u: 0.06, n=6, tip=0.34)
    blade(b, st, "Steel", y0, edge="Silver", top_edge="Silver", core="SteelDark", core_cls="paint")
    finish(b, y0, L)


@model("Sword_SporeBlade", CAT, "Uncommon. A wavy purple fungus blade with spore pods, a red mushroom-cap guard and a "
                                "stalk grip.")
def spore_blade(b):
    G = 0.9
    grip(b, G, 0.08, "Stalk", wrap="DirtDark", n_wrap=3)
    b.sphere((0, G / 2 + 0.08, 0), (0.15, 0.1, 0.15), "MushroomRed", segs=12, rings=7, cut_below=None)
    gy = -G / 2 - 0.02
    # mushroom cap guard, opening towards the blade
    b.sphere((0, gy, 0), (0.36, 0.2, 0.36), "MushroomRed", segs=14, rings=8)
    b.cyl((0, gy - 0.05, 0), 0.3, 0.06, "Stalk", rot=RY_(), segs=14)
    for k in range(7):
        a = k * 2 * math.pi / 7 + 0.3
        b.sphere((0.2 * math.cos(a) * 1.2, gy + 0.12, 0.22 * math.sin(a)), 0.045, "OffWhite", segs=6, rings=4)
    y0, L = gy - 0.1, 2.6
    st = stations(L, w=lambda u: 0.42 - 0.1 * u + 0.07 * math.sin(u * 18), c=lambda u: 0.03 * math.sin(u * 18),
                  t=lambda u: 0.065, n=30, tip=0.3)
    blade(b, st, "Cap", y0, edge="CapLight", top_edge="CapLight")
    rnd = random.Random(5)
    for k in range(10):
        u = 0.12 + 0.68 * rnd.random()
        side = (-1, 1)[k % 2]
        p = blade_point(st, u, y0=y0, where="face", side=side, dz=rnd.uniform(-0.07, 0.07))
        b.sphere(p, 0.035 + 0.02 * rnd.random(), ("LeafLight", "Bubble")[k % 2], segs=7, rings=5)
    finish(b, y0, L)


@model("Sword_CrystalEdge", CAT, "Rare. A blade of stacked cyan crystal shards with a glowing core, a rock guard that "
                                 "sprouts crystals and a crystal pommel.")
def crystal_edge(b):
    G = 0.9
    grip(b, G, 0.08, "Charcoal", wrap="CrystalDark", n_wrap=3)
    b.crystal((0, G / 2, 0), 0.1, 0.32, "Crystal", rot=(-90, 0, 0), sides=6)
    gy = -G / 2 - 0.08
    b.ico((0, gy, 0), (0.2, 0.16, 0.34), "StoneDark", subdiv=1)
    for sz in (-1, 1):
        b.crystal((0, gy, sz * 0.2), 0.08, 0.32, "CrystalDark", rot=align((0, -0.3, sz)), sides=5)
    y0 = gy - 0.1
    segs = [(0.0, 0.85, 0.46), (0.75, 0.8, 0.42), (1.45, 0.75, 0.38), (2.1, 0.75, 0.34)]
    for i, (s0, ln, w) in enumerate(segs):
        last = i == len(segs) - 1
        st = stations(ln, w=lambda u, w=w: w * (1 - 0.3 * u) if not last else w * (1 - 0.2 * u),
                      t=lambda u: 0.075, n=2, tip=0.3 if last else 0.12)
        blade(b, st, ("Crystal", "CrystalDark")[i % 2], y0 - s0, z0=0.02 * ((-1) ** i))
    L = 2.85
    core_st = stations(L - 0.3, w=lambda u: 0.06, t=lambda u: 0.082, n=4, tip=0.05)
    blade(b, core_st, "NeonCyan", y0 - 0.05, cls="neon")
    finish(b, y0, L)


@model("Sword_VenomFang", CAT, "Epic. A blade shaped like a giant curved fang with a glowing venom groove, a snake-head "
                               "guard and a scaled grip.")
def venom_fang(b):
    G = 0.95
    grip(b, G, 0.08, "Hydra", wrap="HydraDark", n_wrap=6, wrap_r=0.03)
    # tail-curl pommel
    b.torus((0, G / 2 + 0.12, 0), 0.1, 0.04, "Hydra", rot=(0, 90, 0), segs=12, rsegs=5)
    gy = -G / 2 - 0.05
    # snake head guard: the fang comes out of its mouth
    b.sphere((0, gy - 0.05, 0.14), (0.22, 0.32, 0.2), "Hydra", segs=12, rings=8)
    b.sphere((0, gy - 0.18, 0.07), (0.18, 0.2, 0.1), "HydraLight", segs=10, rings=6)
    for sx in (-1, 1):
        b.eye((sx * 0.16, gy - 0.12, 0.24), 0.06, look=(sx, -0.5, 0.2), style="slit", iris="NeonYellow")
    y0 = gy - 0.25
    L = 2.75
    pts = [Vector((0, y0 + 0.05, 0.05)), Vector((0, y0 - 0.9, 0.0)), Vector((0, y0 - 1.8, 0.15)),
           Vector((0, y0 - L, 0.55))]
    path = catmull(pts, 5)
    n = len(path)
    radii = [0.24 * (1 - (i / (n - 1)) ** 1.4) + 0.008 for i in range(n)]
    b.tube(path, radii, "Bone", sides=10, sx=0.38, sy=1.0, smooth=True)
    # purple tip
    tip = path[-5:]
    b.tube(tip, [radii[-5] * 1.06, radii[-4] * 1.06, radii[-3] * 1.06, radii[-2] * 1.06, 0.01], "NeonPurple",
           cls="neon", sides=10, sx=0.4)
    # venom groove on both faces
    for side in (-1, 1):
        gp = [p + Vector((side * 0.085, 0, 0.0)) for p in path[2:-5]]
        b.tube(gp, [0.03] * len(gp), "NeonMagenta", cls="neon", sides=5)
    b.sphere(path[-1] + Vector((0, -0.02, -0.08)), 0.04, "NeonMagenta", cls="neon", segs=8, rings=6)
    finish(b, y0, L, tip_z=0.5, base_z=0.05)


@model("Sword_GeneSplitter", CAT, "Legendary. A forked lab blade: two white prongs with teal edges and a glowing DNA "
                                  "ladder between them, a capsule guard and a hex pommel.")
def gene_splitter(b):
    G = 1.0
    grip(b, G, 0.085, "LabWhite", wrap="LabTealDark", n_wrap=4)
    b.cyl((0, G / 2 + 0.03, 0), 0.13, 0.12, "LabTeal", rot=(-90, 0, 0), segs=6, bevel=0.03)
    b.sphere((0, G / 2 + 0.16, 0), 0.06, "NeonCyan", cls="neon", segs=8, rings=6)
    gy = -G / 2 - 0.08
    b.box((0, gy, 0), (0.24, 0.18, 1.0), "LabWhite", bevel=0.07)
    for sz in (-1, 1):
        b.cyl((0, gy, sz * 0.5), 0.1, 0.24, "GlassTint", rot=RY_(), cls="glass", alpha=0.4, segs=10)
        b.sphere((0, gy - 0.12, sz * 0.5), 0.06, ("NeonCyan", "NeonPink")[sz > 0], cls="neon", segs=8, rings=6)
    y0, L = gy - 0.1, 3.25
    gap = 0.18
    for sz in (-1, 1):
        st = stations(L, w=lambda u: 0.26 - 0.08 * u, c=lambda u, sz=sz: sz * (gap + 0.13 - 0.03 * u),
                      t=lambda u: 0.07, n=6, tip=0.45, tip_at=sz * (gap + 0.03))
        if sz < 0:
            blade(b, st, "LabWhite", y0, edge="NeonCyan", edge_cls="neon")
        else:
            blade(b, st, "LabWhite", y0, top_edge="NeonPink", top_edge_cls="neon")
    # DNA ladder between the prongs
    n = 9
    for k in range(n):
        y = y0 - 0.25 - k * (L - 0.9) / (n - 1)
        a = k * 0.8
        za, zb = 0.12 * math.sin(a), -0.12 * math.sin(a)
        xa, xb = 0.08 * math.cos(a), -0.08 * math.cos(a)
        b.sphere((xa, y, za), 0.05, "NeonCyan", cls="neon", segs=8, rings=6)
        b.sphere((xb, y, zb), 0.05, "NeonPink", cls="neon", segs=8, rings=6)
        b.tube([Vector((xa, y, za)), Vector((xb, y, zb))], 0.018, "LabTealLight", sides=5)
    finish(b, y0, L)


# ====================================================================== Stand 3: Thunder Peak
@model("Sword_MagmaBrand", CAT, "Common. A broad, rough basalt blade with thin glowing magma cracks and a rock guard.")
def magma_brand(b):
    G = 0.9
    grip(b, G, 0.08, "Charcoal", wrap="BasaltDark", n_wrap=4)
    b.ico((0, G / 2 + 0.12, 0), 0.14, "Basalt", subdiv=1)
    gy = -G / 2 - 0.08
    b.ico((0, gy, 0), (0.2, 0.14, 0.45), "BasaltDark", subdiv=1)
    y0, L = gy - 0.08, 2.7
    rough = [0.2, 0.44, 0.69]
    st = stations(L, w=lambda u: 0.52 - 0.1 * u - dips(u, rough, 0.05, 0.05), c=lambda u: dips(u, rough, 0.05, 0.05) / 2,
                  t=lambda u: 0.085, n=24, tip=0.4)
    blade(b, st, "Basalt", y0, edge="BasaltLight", top_edge="BasaltLight")
    for side in (-1, 1):
        for k, (u0, z0) in enumerate(((0.12, 0.05), (0.42, -0.06))):
            pts = []
            for j in range(5):
                u = u0 + j * 0.07
                p = blade_point(st, u, y0=y0, where="face", side=side, dz=z0 + (0.06 if j % 2 else -0.06))
                pts.append(p)
            b.tube(pts, 0.016, "NeonOrange", cls="neon", sides=4)
    finish(b, y0, L)


@model("Sword_ObsidianEdge", CAT, "Uncommon. A black glassy blade with a jagged knapped edge, bound to a leather grip "
                                  "with cord.")
def obsidian_edge(b):
    G = 0.9
    grip(b, G, 0.08, "Brown", wrap="TimberDark", n_wrap=5)
    b.crystal((0, G / 2 - 0.02, 0), 0.1, 0.3, "Obsidian", rot=(-90, 0, 0), sides=5)
    gy = -G / 2 - 0.06
    for k in range(3):
        yring(b, gy - 0.02 - k * 0.06, 0.12, 0.03, "Wood", segs=8, rsegs=4)
    b.box((0, gy - 0.05, 0), (0.18, 0.2, 0.5), "ObsidianLight", bevel=0.04)
    y0, L = gy - 0.15, 2.7
    jag = lambda u: 0.05 * abs(math.sin(u * 40))
    st = stations(L, w=lambda u: 0.44 - 0.12 * u - jag(u), c=lambda u: jag(u) / 2 - 0.03 * abs(math.sin(u * 31)),
                  t=lambda u: 0.07, n=34, tip=0.42)
    blade(b, st, "Obsidian", y0, edge="VampLight", top_edge="VampLight")
    for side in (-1, 1):
        for u in (0.15, 0.38, 0.6):
            p = blade_point(st, u, y0=y0, where="face", side=side, dz=0.06)
            b.sphere(p, (0.02, 0.14, 0.035), "WidowLight", segs=6, rings=4)
    finish(b, y0, L)


@model("Sword_FrostRapier", CAT, "Rare. A thin, long ice rapier with a silver swept hilt, a cup guard with a cyan gem "
                                 "and an icicle pommel.")
def frost_rapier(b):
    G = 0.85
    grip(b, G, 0.065, "Navy", wrap="Silver", n_wrap=7, wrap_r=0.016)
    b.crystal((0, G / 2 - 0.02, 0), 0.08, 0.36, "Ice", rot=(-90, 0, 0), sides=6)
    gy = -G / 2 - 0.05
    # cup guard opening towards the blade
    b.lathe([(0.05, 0.0), (0.18, 0.04), (0.27, 0.12), (0.3, 0.2)], "Silver", loc=(0, gy + 0.1, 0), rot=(90, 0, 0),
            segs=14, cap_bottom=True, cap_top=False)
    b.sphere((0, gy - 0.1, 0.0), 0.06, "NeonCyan", cls="neon", segs=8, rings=6)
    # swept bars from the cup to the pommel
    for k, a in enumerate((-50, 0, 50)):
        ar = math.radians(a)
        pts = [Vector((0.25 * math.sin(ar), gy - 0.06, -0.25 * math.cos(ar))),
               Vector((0.2 * math.sin(ar), gy + 0.35, -0.3 * math.cos(ar))),
               Vector((0.08 * math.sin(ar), G / 2 - 0.05, -0.1 * math.cos(ar)))]
        b.tube(catmull(pts, 4), 0.025, "IceBlue" if k == 1 else "Silver", sides=6)
    y0, L = gy - 0.1, 3.05
    st = stations(L, w=lambda u: 0.17 - 0.07 * u, t=lambda u: 0.05, n=4, tip=0.3)
    blade(b, st, "Ice", y0, edge="Snow", top_edge="Snow")
    for k, u in enumerate((0.02, 0.05, 0.08)):
        p = blade_point(st, u, y0=y0)
        for sz in (-1, 1):
            b.crystal(p + Vector((0, 0, sz * 0.06)), 0.035, 0.16 - 0.04 * k, "IceBlue",
                      rot=align((0, -0.4, sz)), sides=4)
    finish(b, y0, L)


@model("Sword_PlasmaSaber", CAT, "Epic. A curved open-frame blade: a dark metal spine and edge rail with hot pink "
                                 "plasma between them, and a coil-wrapped hilt.")
def plasma_saber(b):
    G = 1.0
    grip(b, G, 0.085, "Graphite", segs=10)
    for k in range(5):
        yring(b, G / 2 - 0.12 - k * 0.17, 0.09, 0.03, "Bronze", segs=10, rsegs=4)
    b.cyl((0, G / 2 + 0.14, 0), 0.11, 0.14, "GraphiteDark", rot=(-90, 0, 0), segs=8, bevel=0.03)
    b.sphere((0, G / 2 + 0.16, 0), 0.05, "NeonPink", cls="neon", segs=8, rings=6)
    gy = -G / 2 - 0.08
    b.box((0, gy, 0.12), (0.22, 0.2, 0.62), "Graphite", bevel=0.05)
    b.box((-0.11, gy, 0.12), (0.02, 0.12, 0.44), "NeonPink", cls="neon", bevel=0.01)
    y0, L = gy - 0.1, 3.0
    cv = lambda u: 0.28 * u * u
    # plasma body
    st = stations(L, w=lambda u: 0.4 - 0.1 * u, c=lambda u: cv(u) + 0.02, t=lambda u: 0.05, n=14, tip=0.35,
                  tip_at="top")
    blade(b, st, "HotPink", y0, cls="neon")
    # metal spine on top and a rail along the edge
    top = [blade_point(st, u, y0=y0, where="top") + Vector((0, 0, 0.02)) for u in [k / 12 for k in range(13)]]
    b.tube(top, [0.075] * 12 + [0.02], "Graphite", sides=6, sx=0.9, sy=0.8)
    bot = [blade_point(st, u, y0=y0, where="bot") for u in [k / 12 for k in range(12)]]
    b.tube(bot, [0.035] * 11 + [0.015], "SteelDark", sides=6)
    for u in (0.25, 0.5, 0.75):
        p1 = blade_point(st, u, y0=y0, where="top")
        p0 = blade_point(st, u, y0=y0, where="bot")
        b.tube([p0, p1], 0.022, "SteelDark", sides=5)
    finish(b, y0, L, tip_z=0.28)


@model("Sword_DNAHelixBlade", CAT, "Legendary. Two golden and pink strands twist around a glowing core into a crystal "
                                   "point; glowing rungs; a gold double-ring guard with small wings.")
def dna_helix_blade(b):
    G = 1.0
    grip(b, G, 0.09, "AurumDark", wrap="Aurum", n_wrap=5)
    b.sphere((0, G / 2 + 0.17, 0), 0.15, "GlassTint", cls="glass", alpha=0.35, segs=12, rings=8)
    b.sphere((0, G / 2 + 0.17, 0), 0.09, "NeonPink", cls="neon", segs=10, rings=6)
    gy = -G / 2 - 0.08
    for k, (R, col) in enumerate(((0.28, "Aurum"), (0.2, "DNAPink"))):
        b.torus((0, gy - k * 0.06, 0), R, 0.045, col, rot=(0, 90, 0), segs=16, rsegs=5)
    for sz in (-1, 1):
        pts = [Vector((0, gy, sz * 0.25)), Vector((0, gy + 0.12, sz * 0.48)), Vector((0, gy + 0.05, sz * 0.62))]
        b.tube(catmull(pts, 3), [0.07, 0.06, 0.05, 0.04, 0.03, 0.02, 0.01], "AurumLight", sides=6, sx=0.5)
    y0, L = gy - 0.12, 3.3
    # glowing core
    core = stations(L - 0.5, w=lambda u: 0.08, t=lambda u: 0.04, n=3, tip=0.05)
    blade(b, core, "NeonWhite", y0, cls="neon")
    # two strands
    n = 40
    sa, sb = [], []
    for i in range(n + 1):
        u = i / n
        y = y0 - u * (L - 0.55)
        a = u * 5.2 * math.pi
        R = 0.2 * (1 - 0.35 * u)
        sa.append(Vector((R * math.sin(a), y, R * math.cos(a))))
        sb.append(Vector((-R * math.sin(a), y, -R * math.cos(a))))
    b.tube(sa, 0.045, "Aurum", sides=6)
    b.tube(sb, 0.045, "DNAPink", sides=6)
    for i in range(2, n, 3):
        col = ("NeonCyan", "NeonPink")[(i // 3) % 2]
        b.tube([sa[i], sb[i]], 0.022, col, cls="neon", sides=4)
    # crystal point
    tipy = y0 - (L - 0.55)
    b.crystal((0, tipy + 0.05, 0), 0.13, 0.6, "AurumLight", rot=RY_(), sides=6, tip=0.6)
    finish(b, y0, L)


# ====================================================================== Stand 4: Coral Kingdom
@model("Sword_StormBlade", CAT, "Common. A navy steel blade with a zig-zag lightning edge, a thin yellow stripe and a "
                                "storm-cloud guard.")
def storm_blade(b):
    G = 0.9
    grip(b, G, 0.08, "Navy", wrap="NavyDark", n_wrap=5)
    b.sphere((0, G / 2 + 0.1, 0), 0.12, "DarkGrey", segs=10, rings=7)
    gy = -G / 2 - 0.08
    for k, (x, z, r) in enumerate(((0, 0, 0.18), (0, 0.22, 0.14), (0, -0.22, 0.14), (0, 0.38, 0.1), (0, -0.38, 0.1))):
        b.sphere((x, gy, z), (r, r * 0.8, r), ("DarkGrey", "Grey")[k % 2], segs=10, rings=7)
    y0, L = gy - 0.12, 2.75
    zz = lambda u: 0.07 * (1 - abs(((u * 7) % 1.0) * 2 - 1))
    st = stations(L, w=lambda u: 0.42 - 0.08 * u - zz(u), c=lambda u: zz(u) / 2, t=lambda u: 0.065,
                  sp=lambda u: 0.03, n=42, tip=0.36, tip_at="top")
    blade(b, st, "Navy", y0, edge="Steel")
    for side in (-1, 1):
        pts = [blade_point(st, u, y0=y0, where="face", side=side, dz=0.05, lift=0.004)
               for u in (0.05, 0.3, 0.55, 0.8)]
        b.tube(pts, 0.014, "Yellow", sides=4)
    finish(b, y0, L, tip_z=0.18)


@model("Sword_VoidCutter", CAT, "Uncommon. A wide black blade with a ring opening that shows a purple void, and a "
                                "sharp angular guard.")
def void_cutter(b):
    G = 0.9
    grip(b, G, 0.08, "VoidBlack", wrap="VoidPurple", n_wrap=4)
    b.extrude([(0, 0.16), (-0.12, 0), (0, -0.16), (0.12, 0)], 0.12, "VoidPurple", loc=(0, G / 2 + 0.1, 0),
              rot=(0, 90, 0), bevel=0.02)
    gy = -G / 2 - 0.06
    b.extrude([(0.55, -0.12), (0.3, 0.1), (-0.3, 0.1), (-0.55, -0.12), (0.0, -0.02)], 0.2, "VoidBlack",
              loc=(0, gy, 0), rot=(0, 90, 0), bevel=0.03)
    y0 = gy - 0.1
    ringy = y0 - 0.95
    st1 = stations(0.8, w=lambda u: 0.56 + 0.05 * u, t=lambda u: 0.075, n=2, tip=0.0001)
    blade(b, st1[:-1], "VoidBlack", y0, edge="VoidPurple", top_edge="VoidPurple")
    b.torus((0, ringy, 0), 0.3, 0.09, "VoidBlack", rot=(0, 90, 0), segs=16, rsegs=6)
    b.cyl((-0.04, ringy, 0), 0.25, 0.08, "VoidPurple", rot=(0, 90, 0), segs=16)
    b.sphere((0, ringy, 0), (0.05, 0.12, 0.12), "Violet", segs=8, rings=6)
    st2 = stations(1.65, w=lambda u: 0.58 - 0.18 * u, t=lambda u: 0.075, n=3, tip=0.42)
    blade(b, st2, "VoidBlack", ringy - 0.32, edge="VoidPurple", top_edge="VoidPurple")
    L = (y0 - ringy) + 0.32 + 1.65
    finish(b, y0, L)


@model("Sword_NeonKatana", CAT, "Rare. A long, almost straight dark blade with a chisel tip, a hot pink glowing edge, "
                                "cyan spine marks, a square tech guard and a see-through cyan tassel.")
def neon_katana(b):
    G = 1.1
    grip(b, G, 0.075, "Titan", wrap="HotPink", n_wrap=7, wrap_r=0.018)
    b.box((0, G / 2 + 0.05, 0), (0.15, 0.1, 0.15), "TitanLight", bevel=0.03)
    pt = Vector((0, G / 2 + 0.1, -0.02))
    b.tube([pt, pt + Vector((0, 0.08, -0.2)), pt + Vector((0, 0.06, -0.42))], [0.03, 0.05, 0.02], "Cyan",
           cls="glass", alpha=0.5, sides=6)
    gy = -G / 2 - 0.04
    b.box((0, gy, 0.05), (0.2, 0.07, 0.4), "Graphite", bevel=0.03)
    b.box((0, gy, 0.05), (0.22, 0.03, 0.44), "NeonCyan", cls="neon", bevel=0.01)
    y0, L = gy - 0.05, 3.2
    st = stations(L, w=lambda u: 0.3, c=lambda u: 0.06 * u * u, t=lambda u: 0.058, sp=lambda u: 0.03, n=8,
                  tip=0.38, tip_at="top")
    blade(b, st, "Titan", y0, edge="NeonPink", edge_cls="neon", edge_h=0.06)
    for side in (-1, 1):
        for k in range(4):
            u0 = 0.1 + k * 0.17
            p0 = blade_point(st, u0, y0=y0, where="face", side=side, dz=0.04, lift=0.004)
            p1 = blade_point(st, u0 + 0.08, y0=y0, where="face", side=side, dz=0.04, lift=0.004)
            b.tube([p0, p1], 0.014, "NeonCyan", cls="neon", sides=4)
    finish(b, y0, L, tip_z=0.17)


@model("Sword_Dragonbone", CAT, "Epic. A bone greatsword with a vertebra ridge, curved claw guards and a dragon-skull "
                                "pommel with glowing orange eyes.")
def dragonbone(b):
    G = 1.05
    grip(b, G, 0.09, "CrimsonDark", wrap="Crimson", n_wrap=6, wrap_r=0.022)
    # skull pommel
    sp = Vector((0, G / 2 + 0.2, 0.0))
    b.sphere(sp, (0.15, 0.22, 0.14), "Bone", segs=12, rings=8)
    b.sphere(sp + Vector((0, 0.12, -0.04)), (0.1, 0.12, 0.08), "BoneDark", segs=10, rings=6)
    for sx in (-1, 1):
        b.sphere(sp + Vector((sx * 0.1, 0.0, 0.05)), 0.04, "NeonOrange", cls="neon", segs=6, rings=4)
        pts = [sp + Vector((sx * 0.08, -0.05, 0.1)), sp + Vector((sx * 0.14, 0.05, 0.25)),
               sp + Vector((sx * 0.1, 0.2, 0.32))]
        b.tube(catmull(pts, 3), [0.04, 0.033, 0.026, 0.02, 0.014, 0.008, 0.003], "BoneDark", sides=5)
    gy = -G / 2 - 0.08
    b.box((0, gy, 0), (0.24, 0.16, 0.5), "BoneDark", bevel=0.06)
    for sz in (-1, 1):
        pts = [Vector((0, gy, sz * 0.2)), Vector((0, gy - 0.12, sz * 0.5)), Vector((0, gy - 0.4, sz * 0.62))]
        b.tube(catmull(pts, 3), [0.09, 0.08, 0.065, 0.05, 0.035, 0.02, 0.005], "Claw", sides=6)
    y0, L = gy - 0.1, 3.3
    st = stations(L, w=lambda u: 0.68 - 0.14 * u, t=lambda u: 0.09, sp=lambda u: 0.06, n=8, tip=0.55,
                  tip_at=0.12)
    blade(b, st, "Bone", y0, edge="BlazeDark", core="NeonOrange")
    for side in (-1, 1):
        for u0, dz in ((0.18, 0.12), (0.5, -0.1)):
            pts = [blade_point(st, u0 + j * 0.06, y0=y0, where="face", side=side, dz=dz + (0.05 if j % 2 else -0.05))
                   for j in range(4)]
            b.tube(pts, 0.016, "NeonOrange", cls="neon", sides=4)
    for k in range(10):
        u = 0.04 + k * 0.085
        p = blade_point(st, u, y0=y0, where="top")
        r = 0.1 * (1 - 0.5 * u)
        b.box(p + Vector((0, 0, 0.02)), (r * 1.6, r * 1.2, r * 1.3), "BoneDark", bevel=r * 0.4)
        b.cone(p + Vector((0, 0, r * 0.6)), r * 0.6, r * 1.8, "Bone", rot=(-30, 0, 0), segs=5)
    finish(b, y0, L, tip_z=0.12)


@model("Sword_CelestialSword", CAT, "Legendary. A white and gold blade with glowing star inlays, a floating gold halo, "
                                    "feathered wing guards and a star pommel.")
def celestial_sword(b):
    G = 1.05
    grip(b, G, 0.085, "Seraph", wrap="Aurum", n_wrap=5)
    b.star((0, G / 2 + 0.2, 0), 0.2, 0.08, "Aurum", r_in=0.09, n=5, rot=(0, 90, 0), bevel=0.02)
    b.sphere((0, G / 2 + 0.2, 0), 0.06, "NeonGold", cls="neon", segs=8, rings=6)
    gy = -G / 2 - 0.07
    b.box((0, gy, 0), (0.22, 0.16, 0.36), "Aurum", bevel=0.06)
    b.sphere((-0.1, gy, 0), 0.07, "NeonCyan", cls="neon", segs=8, rings=6)
    for sz in (-1, 1):
        for k in range(4):
            ln = 0.6 - k * 0.1
            a = math.radians(15 + k * 18)
            base = Vector((0, gy + 0.04 * k, sz * 0.16))
            d = Vector((0, math.sin(a) * 0.6, sz * math.cos(a)))
            pts = [base, base + d * ln * 0.5, base + d * ln]
            b.tube(pts, [0.06, 0.05, 0.01], ("Seraph", "SeraphDark")[k % 2], sides=6, sx=0.35)
    y0, L = gy - 0.09, 3.4
    st = stations(L, w=lambda u: 0.44 - 0.1 * u, t=lambda u: 0.07, n=6, tip=0.42)
    blade(b, st, "Seraph", y0, edge="Aurum", top_edge="Aurum", core="NeonGold")
    for side in (-1, 1):
        for u, r in ((0.2, 0.09), (0.45, 0.075), (0.68, 0.06)):
            p = blade_point(st, u, y0=y0, where="face", side=side, lift=0.004)
            b.star(p, r, 0.02, "NeonWhite", r_in=r * 0.45, n=4, rot=(0, 90, 0), cls="neon")
    halo = blade_point(st, 0.1, y0=y0)
    b.torus(halo, 0.36, 0.035, "NeonGold", rot=(70, 0, 0), segs=24, rsegs=5, cls="neon")
    finish(b, y0, L)


# ====================================================================== Stand 5: Black Hole
@model("Sword_CosmicEdge", CAT, "Common. A deep navy blade with a lighter edge and a few tiny glowing stars; a simple "
                                "dark guard.")
def cosmic_edge(b):
    G = 0.9
    grip(b, G, 0.08, "StarwhaleDark", wrap="Starwhale", n_wrap=5)
    b.sphere((0, G / 2 + 0.11, 0), 0.12, "StarwhaleLight", segs=10, rings=7)
    gy = -G / 2 - 0.07
    bar_guard(b, gy, 0.85, "StarwhaleDark", depth=0.14, thick=0.2)
    y0, L = gy - 0.07, 2.85
    st = stations(L, w=lambda u: 0.42 - 0.08 * u, t=lambda u: 0.065, n=4, tip=0.4)
    blade(b, st, "Starwhale", y0, edge="StarwhaleLight", top_edge="StarwhaleLight")
    rnd = random.Random(2)
    for k in range(8):
        side = (-1, 1)[k % 2]
        p = blade_point(st, 0.1 + 0.75 * rnd.random(), y0=y0, where="face", side=side, dz=rnd.uniform(-0.08, 0.08))
        b.sphere(p, 0.018, "NeonWhite", cls="neon", segs=6, rings=4)
    finish(b, y0, L)


@model("Sword_NebulaSaber", CAT, "Uncommon. A curved saber banded in swirling purple, violet and rose, with a swirl "
                                 "guard.")
def nebula_saber(b):
    G = 0.95
    grip(b, G, 0.08, "NebulaDark", wrap="Violet", n_wrap=4)
    b.sphere((0, G / 2 + 0.1, 0), 0.12, "NebulaLight", segs=10, rings=7)
    gy = -G / 2 - 0.06
    b.torus((0, gy, 0.0), 0.2, 0.05, "Violet", rot=(0, 90, 0), segs=14, rsegs=5)
    b.torus((0, gy - 0.05, 0.12), 0.12, 0.04, "NebulaLight", rot=(0, 90, 0), segs=12, rsegs=5)
    y0, L = gy - 0.1, 2.9
    cv = lambda u: 0.26 * u * u
    cols = ["NebulaLight", "Nebula", "Rose", "Nebula", "Violet", "NebulaLight"]
    nseg = len(cols)
    for i, col in enumerate(cols):
        u0, u1 = i / nseg, (i + 1) / nseg
        last = i == nseg - 1
        s0 = u0 * L
        ln = (u1 - u0) * L
        st = stations(ln + (0.0 if last else 0.02),
                      w=lambda v, u0=u0, u1=u1: 0.4 - 0.1 * (u0 + (u1 - u0) * v),
                      c=lambda v, u0=u0, u1=u1: cv(u0 + (u1 - u0) * v) - cv(u0) + cv(u0),
                      t=lambda v: 0.065, sp=lambda v: 0.03, n=3, tip=0.3 if last else 0.0001, tip_at="top")
        if not last:
            st = st[:-1]
        blade(b, st, col, y0 - s0, edge="LilacLight")
    finish(b, y0, L, tip_z=0.22)


@model("Sword_StarSplitter", CAT, "Rare. A royal blue blade with a gold edge that ends in a big gold star, plus a star "
                                  "guard and small glowing stars.")
def star_splitter(b):
    G = 0.95
    grip(b, G, 0.08, "RoyalDark", wrap="Gold", n_wrap=5)
    b.star((0, G / 2 + 0.16, 0), 0.16, 0.07, "Gold", r_in=0.07, n=5, rot=(0, 90, 0), bevel=0.02)
    gy = -G / 2 - 0.08
    b.star((0, gy, 0), 0.42, 0.14, "Gold", r_in=0.18, n=5, rot=(0, 90, 0), bevel=0.03)
    y0, L = gy - 0.12, 2.65
    st = stations(L, w=lambda u: 0.38 - 0.06 * u, t=lambda u: 0.065, n=4, tip=0.2)
    blade(b, st, "Royal", y0, edge="Gold", top_edge="Gold")
    tipc = Vector((0, y0 - L - 0.12, 0))
    b.star(tipc, 0.36, 0.13, "Gold", r_in=0.15, n=5, rot=(0, 90, 0), bevel=0.03)
    b.star(tipc + Vector((-0.07, 0, 0)), 0.18, 0.03, "NeonYellow", r_in=0.08, n=5, rot=(0, 90, 0), cls="neon")
    b.star(tipc + Vector((0.07, 0, 0)), 0.18, 0.03, "NeonYellow", r_in=0.08, n=5, rot=(0, 90, 0), cls="neon")
    for side in (-1, 1):
        for u in (0.25, 0.55):
            p = blade_point(st, u, y0=y0, where="face", side=side, lift=0.004)
            b.star(p, 0.06, 0.02, "NeonYellow", r_in=0.025, n=4, rot=(0, 90, 0), cls="neon")
    L2 = L + 0.48
    finish(b, y0, L2)


@model("Sword_BlackHoleBlade", CAT, "Epic. A dark blade with a glowing purple edge; at its base a black sphere inside a "
                                    "swirling orange and gold disc, with small orbiting stones.")
def black_hole_blade(b):
    G = 1.0
    grip(b, G, 0.085, "VoidBlack", wrap="NebulaLight", n_wrap=5)
    b.sphere((0, G / 2 + 0.12, 0), 0.12, "Obsidian", segs=10, rings=7)
    b.torus((0, G / 2 + 0.12, 0), 0.16, 0.025, "NeonOrange", rot=(60, 0, 0), cls="neon", segs=16, rsegs=4)
    gy = -G / 2 - 0.05
    b.box((0, gy + 0.02, 0), (0.18, 0.1, 0.42), "ObsidianLight", bevel=0.04)
    y0 = gy - 0.05
    hole = Vector((0, y0 - 0.35, 0.0))
    y1, L1 = hole.y - 0.15, 2.75
    st = stations(L1, w=lambda u: 0.42 - 0.08 * u, t=lambda u: 0.07, n=5, tip=0.42)
    blade(b, st, "VoidBlack", y1, edge="NeonPurple", edge_cls="neon", top_edge="NeonPurple", top_edge_cls="neon",
          edge_h=0.05)
    st0 = stations(0.4, w=lambda u: 0.3, t=lambda u: 0.07, n=1, tip=0.0001)
    blade(b, st0[:-1], "VoidBlack", y0)
    b.sphere(hole, 0.23, "Black", segs=14, rings=10)
    for k, (R, r, col) in enumerate(((0.48, 0.045, "NeonOrange"), (0.37, 0.04, "NeonGold"), (0.58, 0.025,
                                                                                          "NeonOrange"))):
        b.torus(hole, R, r, col, rot=(18, 62, 0), scale=(1, 1, 0.4), cls="neon", segs=24, rsegs=4)
    for k in range(3):
        a = k * 2.1
        p = hole + Vector((0.2 * math.sin(a), 0.5 * math.cos(a), 0.35 * math.sin(a + 1)))
        b.ico(p, 0.05, "AbyssLight", subdiv=1)
    L = (y0 - y1) + L1
    finish(b, y0, L)


@model("Sword_OmegaMutantBlade", CAT, "Legendary. The top blade: a huge dark blade with a magenta edge, cyan veins, "
                                      "mutant flesh with a big eye on its back, floating crystal shards and an "
                                      "omega-shaped guard.")
def omega_mutant_blade(b):
    G = 1.1
    grip(b, G, 0.095, "TitanDark", wrap="NeonMagenta", n_wrap=4, wrap_r=0.02)
    b.crystal((0, G / 2 + 0.0, 0), 0.12, 0.4, "NeonCyan", rot=(-90, 0, 0), sides=6, cls="neon")
    yring(b, G / 2, 0.12, 0.035, "Titan", segs=10)
    gy = -G / 2 - 0.08
    # omega guard: an open ring with feet, in the blade plane
    om = Vector((0, gy + 0.05, 0))
    pts = []
    for k in range(15):
        a = math.radians(-130 + k * 260 / 14)
        pts.append(om + Vector((0, 0.3 * math.cos(a) * -1 + 0.0, 0.3 * math.sin(a))))
    b.tube(pts, 0.08, "Titan", sides=6)
    for sx in (-1, 1):
        b.tube([p + Vector((sx * 0.065, 0, 0)) for p in pts], 0.03, "NeonMagenta", cls="neon", sides=5)
    for sz in (-1, 1):
        f0 = pts[0] if sz < 0 else pts[-1]
        b.box(f0 + Vector((0, 0.03, sz * 0.12)), (0.14, 0.1, 0.24), "TitanLight", bevel=0.03)
    y0, L = gy - 0.25, 3.35
    st = stations(L, w=lambda u: 0.75 - 0.2 * u + 0.08 * math.sin(u * 3.1), c=lambda u: 0.1 * math.sin(u * 3.0),
                  t=lambda u: 0.09, sp=lambda u: 0.06, n=12, tip=0.55, tip_at=0.12)
    blade(b, st, "Titan", y0, edge="NeonMagenta", edge_cls="neon", edge_h=0.07)
    for k in range(7):
        u = 0.1 + k * 0.1
        p = blade_point(st, u, y0=y0, where="top")
        r = 0.14 - 0.008 * k
        b.sphere(p + Vector((0, 0, -0.02)), (r * 1.1, r * 1.3, r), ("Abyss", "AbyssLight")[k % 2], segs=10, rings=7)
    p = blade_point(st, 0.28, y0=y0, where="top")
    b.eye(p + Vector((-0.12, 0, 0.02)), 0.14, look=(-1, 0, 0.3), style="slit", iris="NeonCyan")
    for side in (-1, 1):
        for k in range(2):
            pts = []
            for j in range(7):
                u = 0.12 + j * 0.11
                q = blade_point(st, u, y0=y0, where="face", side=side,
                                dz=(0.15 if k else -0.12) + 0.06 * math.sin(j * 1.9 + k))
                pts.append(q)
            b.tube(pts, 0.02, "NeonCyan", cls="neon", sides=4)
    # floating shards around the tip
    tip = blade_point(st, 0.92, y0=y0)
    for k, (dy, dz) in enumerate(((0.1, 0.45), (-0.25, -0.42), (0.35, -0.35))):
        b.crystal(tip + Vector((0, dy, dz)), 0.07, 0.3, ("NeonCyan", "NeonMagenta")[k % 2],
                  rot=align((0, -0.6, 1 if dz > 0 else -1)), sides=5, cls="neon")
    finish(b, y0, L, tip_z=0.12)
