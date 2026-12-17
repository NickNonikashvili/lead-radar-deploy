"""
Mutants (v0.3): 32 bodies in 12 rarity tiers (design/specs/Rarity_Tiers_and_Bodies.md), the trait
parts (10 core + 3 event + 12 mythic-pack traits), 7 aura effects, and one "kit" per body.

The bodies live in bodies_tier_a..e.py (Common/Uncommon, Rare/Epic, Legendary/Mythic,
Secret/Divine, Celestial..Glitched), the mythic-pack traits in traits_mythic.py; this file
loads them, keeps the core traits and auras, and registers every model.

A KIT is the body with every trait and every aura already fitted to it, each
as its own named MeshPart:
    Body, Trait_Horns, Trait_Glow, Trait_Glow__Neon_Star, ..., Aura_Gold__Neon_Gold, ...
MutantFactory clones the kit for a mutant's body and deletes every Trait_* /
Aura_* part the mutant's DNA does not have. Tiny / Giant are scale traits
(Model:ScaleTo), so they have no mesh.

Traits are fitted procedurally: anchor points are found by ray-casting onto
each body's surface, so the same trait hugs a slug, a spider or a leviathan.
"""
import math
import os
from mathutils import Vector, Matrix
from .core import (model, align, catmull, bezier, star_poly, circle_poly, heart_poly, lerp,
                   smoothstep)

from .elements import ELEMENTS, emblem
from .mutant_base import *  # noqa: F401,F403  (UP, FWD, SIDE, Ctx, surf, ...)

BODY_ORDER = []   # filled by _load_extras() from FULL_BODY_ORDER
TRAIT_ORDER = ["Horns", "ExtraEyes", "Tail", "Slime", "Glow", "Spikes", "Fungus", "Wings",
               "Crystal", "Void", "Pumpkin", "Frostbite", "Cosmic"]
# v0.2 auras in rank order (Config.Auras), then the two spares from the first GDD
AURA_ORDER = ["Gold", "Diamond", "Rainbow", "Shadow", "Cosmic", "Toxic", "Void"]



# ==========================================================================
# BODIES - v0.3: 32 bodies in the cool-creature style, one file per pair of tiers
# (bodies_tier_a.py ... bodies_tier_e.py). Each builder returns a Ctx (see mutant_base.py).
# ==========================================================================
BODIES = {}
BODY_DESC = {}


# ==========================================================================
# TRAITS - each fits itself to the body described by ctx
# ==========================================================================
def trait_horns(m, ctx):
    """Swept-back ridged horns: black with bone tips."""
    S = ctx.head_r
    th, ph = ctx.horn_ang or (48, 72)
    for sx in (-1, 1):
        P, N = head_anchor(ctx, th, sx * ph)
        out = Vector((sx, 0, 0))
        d = (N * 0.6 + UP * 0.65 + out * 0.15).normalized()
        pts = horn(m, P - N * 0.06 * S, d, 0.95 * S, 0.2 * S, "Claw",
                   curl=(out * 0.45 + Vector((0, 1, 0)) * 0.7 - UP * 0.15), amount=0.6, ridges=3,
                   ridge_color="Ash")
        m.tube(pts[-5:], taper(5, 0.072 * S, 0.0), "Bone", sides=10)


def trait_extra_eyes(m, ctx):
    """Three extra glowing eyes opened in the head: a vertical third eye and two side eyes."""
    S = ctx.head_r
    for i, (th, ph) in enumerate(ctx.eyes3 or [(44, 0), (50, -38), (50, 38)]):
        P, N = head_anchor(ctx, th, ph)
        r = (0.16 if i == 0 else 0.12) * S
        sx = 1 if ph >= 0 else -1
        m.sphere(P - N * r * 0.12, (r * 1.45, r * 1.45, r * 0.4), ctx.dark, rot=align(N), segs=14, rings=6)
        fierce_eye(m, ctx, P + N * r * 0.05, N, r, sx, iris="NeonMagenta", style="slit",
                   tilt=90 if i == 0 else 18, fwd=0.35, sink=0.3)


def trait_tail(m, ctx):
    """Armoured tail: plated segments, a ridge of bone spikes and a blade tip."""
    S = ctx.s
    core, d = ctx.tail
    P, N = surf(ctx, core, d)
    back = Vector((N.x * 0.3, max(N.y, 0.4), 0)).normalized()
    pts = catmull([P - back * 0.15 * S, P + back * 0.6 * S + UP * 0.08 * S, P + back * 1.05 * S + UP * 0.45 * S,
                   P + back * 1.2 * S + UP * 0.95 * S], 4)
    k = len(pts)
    rad = taper(k, 0.22 * S, 0.07 * S)
    m.tube(pts, rad, ctx.color, sides=12)
    for i in range(2, k - 2, 3):
        t = (pts[i + 1] - pts[i - 1]).normalized()
        m.torus(pts[i], rad[i] * 1.0, rad[i] * 0.24, ctx.dark, rot=align(t), segs=14, rsegs=5)
        upn = (UP - t * UP.dot(t)).normalized()
        out = t.cross(upn).normalized()
        spike(m, pts[i] + (upn - out * 0.0) * rad[i] * 0.75, (upn * 0.6 + t * 0.55).normalized(), rad[i] * 0.45,
              rad[i] * 1.9, "Bone")
    t = (pts[-1] - pts[-2]).normalized()
    upn = (UP - t * UP.dot(t)).normalized()
    side = t.cross(upn).normalized()
    M = Matrix((t, upn, side)).transposed()
    L = 0.62 * S
    m.extrude([(0, 0), (L * 0.3, L * 0.34), (L, 0), (L * 0.3, -L * 0.34)], 0.07 * S, "Bone",
              loc=pts[-1] - t * 0.06 * S, rot=M, bevel=0.015 * S)


def trait_slime(m, ctx):
    """Toxic acid pool with glowing bubbles and drips running down the body."""
    cx, cy, rx, ry = ctx.foot
    blobs = [(0, 0, 1.18, 1.18)] + [(math.cos(a) * 1.0, math.sin(a) * 1.0, 0.42, 0.42)
                                    for a in [math.radians(x) for x in (20, 95, 160, 230, 300)]]
    for bx, by, sx, sy in blobs:
        m.sphere((cx + bx * rx, cy + by * ry, 0.0), (sx * rx * 1.0, sy * ry * 1.0, 0.12), "OozeDark",
                 segs=24, rings=8, cut_below=0.0)
    for bx, by, sx, sy in blobs[1:]:
        m.sphere((cx + bx * rx * 1.02, cy + by * ry * 1.02, 0.0), (sx * rx * 0.55, sy * ry * 0.55, 0.14), "Ooze",
                 segs=16, rings=6, cut_below=0.0)
    for a, ln in ((215, 0.42), (262, 0.55), (318, 0.38), (40, 0.45), (140, 0.5)):
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0.55))
        P, N = surf(ctx, (cx, cy, ctx.waist_z + 0.35), d)
        if P.z < 0.5:
            continue
        pts = []
        for k in range(5):
            Q, NQ = surf(ctx, (cx, cy, P.z - ln * k / 4), Vector((d.x, d.y, 0.0)))
            pts.append(Q + NQ * 0.04)
        m.tube(pts, [0.07, 0.08, 0.09, 0.1, 0.11], "Ooze", sides=10)
        m.sphere(pts[0], 0.07, "Ooze", segs=10, rings=6)
        m.cone(pts[-1] + Vector((0, 0, 0.02)), 0.12, 0.26, "Ooze", rot=(180, 0, 0), segs=10)
    for i, a in enumerate((40, 140, 260, 330, 200)):
        r = (0.13, 0.09, 0.11, 0.07, 0.08)[i]
        m.sphere((cx + math.cos(math.radians(a)) * rx * 1.05, cy + math.sin(math.radians(a)) * ry * 1.05,
                  0.12 + r * 0.5), r, "NeonGreen", cls="neon", segs=10, rings=6)


def trait_glow(m, ctx):
    """Angler lure: a jointed stalk ending in a glowing bulb with a hook, plus glowing spots."""
    S = ctx.head_r
    th, ph = ctx.antenna_ang or (22, 0)
    P, N = head_anchor(ctx, th, ph)
    pts = catmull([P - N * 0.1 * S, P + N * 0.35 * S, P + UP * 0.8 * S + FWD * 0.3 * S,
                   P + UP * 0.74 * S + FWD * 0.7 * S], 5)
    m.tube(pts, taper(len(pts), 0.07 * S, 0.045 * S), ctx.dark, sides=8)
    for i in (5, 10):
        m.sphere(pts[i], 0.075 * S, ctx.dark, segs=8, rings=6)
    bulb = pts[-1] + Vector((0, -0.05, -0.18)) * S
    m.sphere(bulb, 0.17 * S, "NeonCyan", cls="neon", segs=14, rings=10)
    m.cyl(pts[-1] + Vector((0, 0, -0.06)) * S, 0.09 * S, 0.08 * S, ctx.dark, rot=(180, 0, 0), segs=8)
    claw(m, bulb - UP * 0.15 * S, (0, -0.4, -1), 0.2 * S, 0.035 * S, "Bone", bend=(0, -1, 0.3))
    for core, d in ctx.glow_spots or []:
        P, N = surf(ctx, core, d)
        decal(m, ctx, P, N, 0.11 * ctx.s, "NeonCyan", flat=0.3, cls="neon", segs=10)
        t1, t2 = tangent_frame(N)
        for a, b, r in ((0.26, 0.1, 0.07), (-0.2, 0.2, 0.05)):
            P2, N2 = surf(ctx, core, Vector(d).normalized() + t1 * a + t2 * b)
            decal(m, ctx, P2, N2, r * ctx.s, "NeonCyan", flat=0.3, cls="neon", segs=8)


def trait_spikes(m, ctx):
    """Row of big bone spikes down the back, each on a dark collar, with smaller side spikes."""
    S = ctx.s
    for i, (core, d) in enumerate(ctx.spine):
        P, N = surf(ctx, core, d)
        f = 1.0 - 0.15 * i
        dd = (N + UP * 0.25 + Vector((0, 1, 0)) * 0.4).normalized()
        m.cyl(P - N * 0.06, 0.2 * S * f, 0.12 * S * f, "Claw", r2=0.15 * S * f, rot=align(N), segs=6,
              smooth=False)
        spike(m, P - N * 0.02, dd, 0.16 * S * f, 0.85 * S * f, "Bone", sides=5)
        for sgn in (-1, 1):
            Q, NQ = surf(ctx, core, (Vector(d).normalized() + SIDE * sgn * 0.45).normalized())
            spike(m, Q - NQ * 0.03, (NQ + Vector((0, 1, 0)) * 0.5 + UP * 0.2).normalized(), 0.07 * S * f,
                  0.36 * S * f, "BoneDark", sides=4)


def _mushroom(m, base, d, s):
    """Pointed toadstool with a dark cap, glowing spots and glowing gills."""
    R = align(d)
    stem_h = 0.45 * s
    m.lathe([(0.13 * s, -0.08 * s), (0.15 * s, 0.0), (0.1 * s, stem_h * 0.7), (0.12 * s, stem_h)], "Bone",
            loc=base, rot=R, segs=10)
    top = base + R @ Vector((0, 0, stem_h * 0.92))
    m.torus(top + R @ Vector((0, 0, 0.02 * s)), 0.22 * s, 0.05 * s, "NeonCyan", rot=R, segs=16, rsegs=5,
            cls="neon")
    m.lathe([(0.0, -0.02 * s), (0.36 * s, 0.0), (0.4 * s, 0.06 * s), (0.3 * s, 0.18 * s), (0.17 * s, 0.34 * s),
             (0.06 * s, 0.5 * s), (0.0, 0.58 * s)], "Nudi", loc=top, rot=R, segs=14)
    for a, rr, z in ((30, 0.27, 0.13), (150, 0.27, 0.13), (260, 0.26, 0.13), (90, 0.15, 0.33), (210, 0.14, 0.34)):
        ang = math.radians(a)
        p = top + R @ Vector((math.cos(ang) * rr * s, math.sin(ang) * rr * s, z * s))
        n = (R @ Vector((math.cos(ang) * 0.8, math.sin(ang) * 0.8, 0.6))).normalized()
        m.sphere(p, (0.06 * s, 0.06 * s, 0.022 * s), "NeonCyan", rot=align(n), segs=8, rings=5, cls="neon")


def trait_fungus(m, ctx):
    S = ctx.s
    core, d = ctx.back_l
    P, N = surf(ctx, core, d)
    t1, t2 = tangent_frame(N)
    for off, s, tilt in (((0, 0), 1.0, (0, 0)), ((0.42, 0.18), 0.72, (0.35, 0.1)), ((-0.3, 0.32), 0.55, (-0.3, 0.2))):
        Q, NQ = surf(ctx, core, (Vector(d).normalized() + t1 * off[0] + t2 * off[1]).normalized())
        dd = (NQ + UP * 0.6 + t1 * tilt[0] + t2 * tilt[1]).normalized()
        _mushroom(m, Q - NQ * 0.05, dd, s * S * 1.05)


def trait_wings(m, ctx):
    """Two pairs of long, pointed insect wings: smoky glass with dark veins."""
    S = ctx.s
    core, d = ctx.wings
    P, N = surf(ctx, core, d)
    for sx in (-1, 1):
        root = P + Vector((sx * 0.16 * S, 0, 0)) + N * 0.05
        for ang, L, wu, wd in ((30, 1.75, 0.3, 0.2), (-16, 1.3, 0.24, 0.16)):
            poly = leaf_poly(L * S, wu * S, wd * S)
            Rl = Matrix.Rotation(math.radians(ang), 3, "Z")
            poly = [tuple((Rl @ Vector((x, y, 0)))[:2]) for x, y in poly]
            if sx < 0:
                poly = [(-x, y) for x, y in poly]
            R = Matrix.Rotation(math.radians(sx * 26), 3, "Z") @ Matrix.Rotation(math.radians(90), 3, "X")
            R = Matrix.Rotation(math.radians(-18), 3, "X") @ R
            m.extrude(poly, 0.05 * S, "GlassTint", loc=root, rot=R, cls="glass", alpha=0.35)
            outline = [root + R @ Vector((x, y, 0)) for x, y in poly] + [root + R @ Vector((poly[0][0], poly[0][1], 0))]
            m.tube(outline, 0.03 * S, "Claw", sides=6, caps=True)
            tip = Rl @ Vector((L * S, 0, 0))
            for f, yo in ((0.95, 0.0), (0.6, 0.4), (0.55, -0.35)):
                end = Vector((tip.x * f, tip.y * f + yo * wu * S, 0))
                if sx < 0:
                    end.x = -end.x
                m.tube([root, root + R @ end], 0.018 * S, "Claw", sides=5)
            m.sphere(root + R @ Vector((tip.x * 0.92 * (1 if sx > 0 else -1), tip.y * 0.92, 0)), 0.05 * S,
                     "NeonCyan", cls="neon", segs=8, rings=6)
        m.sphere(root, 0.14 * S, "Claw", segs=12, rings=8)


def trait_crystal(m, ctx):
    """Cluster of long dark crystals growing out of the back, one with a glowing core."""
    S = ctx.s
    core, d = ctx.back_r
    P, N = surf(ctx, core, d)
    t1, t2 = tangent_frame(N)
    spec = [((0, 0), 0.24, 1.2, "CrystalDark", (0, 0)), ((0.3, 0.1), 0.17, 0.85, "Crystal", (0.45, 0.1)),
            ((-0.25, 0.2), 0.15, 0.75, "CrystalDark", (-0.45, 0.15)), ((0.05, -0.3), 0.13, 0.6, "Crystal", (0.1, -0.5)),
            ((-0.1, 0.38), 0.11, 0.52, "CrystalDark", (-0.2, 0.5))]
    for i, (off, r, h, col, tilt) in enumerate(spec):
        Q, NQ = surf(ctx, core, (Vector(d).normalized() + t1 * off[0] + t2 * off[1]).normalized())
        dd = (NQ + UP * 0.5 + t1 * tilt[0] + t2 * tilt[1]).normalized()
        m.crystal(Q - NQ * 0.08, r * S, h * S, col, rot=align(dd, roll=17), tip=0.4)
        if i == 0:
            m.crystal(Q - NQ * 0.02 + dd * 0.15 * S, r * S * 0.5, h * S * 0.75, "NeonCyan", rot=align(dd, roll=47),
                      tip=0.4, cls="neon")


def trait_void(m, ctx):
    S = ctx.head_r
    top, N = surf(ctx, ctx.head_c, UP)
    c = top + UP * 0.62 * S + FWD * 0.05
    R = Matrix.Rotation(math.radians(-12), 3, "X")
    m.torus(c, 0.6 * S, 0.1 * S, "VoidPurple", rot=R, segs=32, rsegs=10)
    m.torus(c + UP * 0.005, 0.6 * S, 0.055 * S, "Magenta", rot=R, scale=(1, 1, 1.35), segs=32, rsegs=8, cls="neon")
    for i in range(5):
        a = math.radians(i * 72 + 15)
        radial = R @ Vector((math.cos(a), math.sin(a), 0))
        p = c + radial * 0.6 * S + UP * 0.06 * S
        m.crystal(p, 0.075 * S, 0.24 * S, "Violet", rot=align(radial * 0.7 + UP), sides=4, tip=0.5)
    for a, z in ((40, -0.35), (200, -0.1)):
        a = math.radians(a)
        p = c + Vector((math.cos(a) * 0.95 * S, math.sin(a) * 0.95 * S, z * S))
        m.sphere(p, 0.13 * S, "VoidBlack", segs=12, rings=8)
        m.sphere(p + Vector((0, -0.06, 0.03)) * S, 0.06 * S, "Magenta", cls="neon", segs=8, rings=6)


def trait_pumpkin(m, ctx):
    """Jack-o'-lantern helmet with a carved, glowing face."""
    S = ctx.head_r
    th, ph = ctx.hat_ang or (14, 180)
    P, N = head_anchor(ctx, th, ph)
    d = (N + UP * 1.5).normalized()
    R = align(d, roll=10)
    s = 0.5 * S
    c = P + d * s * 0.55
    for i in range(8):
        a = math.radians(i * 45)
        loc = c + R @ Vector((math.cos(a) * 0.42 * s, math.sin(a) * 0.42 * s, 0))
        m.sphere(loc, (0.55 * s, 0.55 * s, 0.66 * s), "Pumpkin" if i % 2 == 0 else "PumpkinDark",
                 rot=R @ Matrix.Rotation(a, 3, "Z"), segs=14, rings=10)
    m.sphere(c, (0.62 * s, 0.62 * s, 0.68 * s), "Pumpkin", rot=R, segs=14, rings=10)
    # carved face toward the front: two slanted eyes and a jagged grin, glowing from inside
    F = Matrix.Rotation(math.radians(90), 3, "X")
    face = c + FWD * 0.93 * s
    for sx in (-1, 1):
        tri = [(-0.17 * s, -0.08 * s), (0.17 * s, -0.08 * s), (sx * 0.12 * s, 0.13 * s)]
        m.extrude([(x + sx * 0.25 * s, y + 0.14 * s) for x, y in tri], 0.12 * s, "NeonOrange", loc=face, rot=F,
                  cls="neon")
    grin = [(-0.42, 0.0), (-0.3, -0.08), (-0.22, 0.02), (-0.12, -0.1), (0.0, 0.0), (0.12, -0.1), (0.22, 0.02),
            (0.3, -0.08), (0.42, 0.0), (0.3, -0.24), (0.0, -0.3), (-0.3, -0.24)]
    m.extrude([(x * s, y * s - 0.12 * s) for x, y in grin], 0.12 * s, "NeonOrange", loc=face + UP * -0.02 * s,
              rot=F, cls="neon")
    stem_base = c + R @ Vector((0, 0, 0.6 * s))
    st = catmull([stem_base, stem_base + R @ Vector((0.05, 0, 0.35)) * s, stem_base + R @ Vector((0.28, 0, 0.6)) * s], 3)
    m.tube(st, taper(len(st), 0.15 * s, 0.05 * s), "Claw", sides=6)
    vine = [stem_base + R @ Vector((0.1 + 0.25 * math.cos(t), 0.25 * math.sin(t), 0.15 + 0.05 * t)) * s
            for t in [i * 0.6 for i in range(9)]]
    m.tube(vine, 0.035 * s * 2, "LeafDark", sides=6)


def trait_frostbite(m, ctx):
    S = ctx.s
    cx, cy = ctx.waist_c
    z = ctx.waist_z
    ring = []
    for i in range(28):
        a = 2 * math.pi * i / 28
        P, N = surf(ctx, (cx, cy, z), (math.cos(a), math.sin(a), 0.0))
        ring.append(P + N * 0.06)
    pts = catmull(ring + [ring[0], ring[1]], 2)[: 2 * 28 + 1]
    m.tube(pts, 0.17 * S, "Snow", sides=10, caps=False)
    for i in range(0, 28, 2):
        p = ring[i]
        m.sphere(p + Vector((0, 0, 0.08)), 0.15 * S if i % 4 else 0.19 * S, "Snow", segs=10, rings=6)
    for i in range(1, 28, 3):
        p = ring[i]
        ln = (0.42 if i % 2 else 0.3) * S
        m.cone(p + Vector((0, 0, -0.05)), 0.1 * S, ln, "IceBlue", rot=(180, 0, 0), segs=6)
    # snowflake sparkles
    for i in (4, 13, 22):
        p = ring[i]
        n = (p - Vector((cx, cy, z))).normalized()
        m.star(p + n * 0.22 + Vector((0, 0, 0.35)) * S, 0.17 * S, 0.05 * S, "Ice", r_in=0.06 * S, n=6,
               rot=look_rot_face(n))



def trait_cosmic(m, ctx):
    S = ctx.head_r
    side = ctx.cosmic_side or 1
    c = ctx.head_c + Vector((side * 1.25 * S, 0.15 * S, 0.95 * S))
    m.sphere(c, 0.26 * S, "Purple", segs=18, rings=12)
    m.sphere(c + Vector((-0.08, -0.12, 0.1)) * S, (0.09 * S, 0.09 * S, 0.04 * S), "Violet",
             rot=align((-0.4, -0.6, 0.6)), segs=10, rings=6)
    m.torus(c, 0.42 * S, 0.05 * S, "Star", rot=(70, 18, 0), scale=(1, 1, 0.5), segs=28, rsegs=6)
    for off, r in (((-side * 2.1, -0.2, 0.55), 0.17), ((-side * 0.6, -0.3, 1.25), 0.14), ((side * 0.4, 0.2, 1.5), 0.11)):
        p = ctx.head_c + Vector(off) * S
        m.star(p, r * S, r * S * 0.5, "Star", rot=(90, 0, 15), cls="neon")


TRAITS = dict(Horns=trait_horns, ExtraEyes=trait_extra_eyes, Tail=trait_tail, Slime=trait_slime,
              Glow=trait_glow, Spikes=trait_spikes, Fungus=trait_fungus, Wings=trait_wings,
              Crystal=trait_crystal, Void=trait_void, Pumpkin=trait_pumpkin, Frostbite=trait_frostbite,
              Cosmic=trait_cosmic)
TRAIT_DESC = dict(
    Horns="common +15% - swept-back black ridged horns with bone tips",
    ExtraEyes="common +20% - three extra glowing eyes opened in the head (a vertical third eye)",
    Tail="common +22% - armoured tail with bone spikes and a blade tip",
    Slime="common +25% - toxic acid pool, drips and glowing bubbles",
    Glow="uncommon +30% - angler lure with a glowing hooked bulb and glowing spots (Neon)",
    Spikes="uncommon +35% - big bone spikes down the back",
    Fungus="uncommon +40% - three dark toadstools with glowing spots and gills",
    Wings="rare +45% - two pairs of pointed insect wings (smoky Glass, dark veins)",
    Crystal="rare +60% - dark crystal cluster with a glowing core",
    Void="legendary +120% - floating void halo with shards",
    Pumpkin="EVENT - jack-o'-lantern helmet with a glowing carved face",
    Frostbite="EVENT - snowy icicle ring",
    Cosmic="EVENT - orbiting mini planet and stars",
)


# Where each trait sits and how rare it is. Two traits in the same SLOT would
# overlap, so a mutant only SHOWS the highest-ranked one per slot (rarity, then
# bonus); every trait still counts for income. Bonus = suggested income bonus.
RARITY_RANK = dict(common=1, uncommon=2, rare=3, epic=4, legendary=5, event=6)
TRAIT_INFO = dict(  # name: (slot, rarity, bonus %)
    Horns=("horns", "common", 15), ExtraEyes=("eyes", "common", 20), Tail=("tail", "common", 22),
    Slime=("ground", "common", 25), Glow=("forehead", "uncommon", 30), Spikes=("spine", "uncommon", 35),
    Fungus=("back_left", "uncommon", 40), Wings=("wings", "rare", 45), Crystal=("back_right", "rare", 60),
    Void=("halo", "legendary", 120), Pumpkin=("hat", "event", 0), Frostbite=("waist", "event", 0),
    Cosmic=("orbit", "event", 0),
)


def trait_rank(t):
    slot, rarity, bonus = TRAIT_INFO[t]
    return (RARITY_RANK[rarity], bonus, -TRAIT_ORDER.index(t) if t in TRAIT_ORDER else 0)


def visible_traits(traits):
    """The traits a mutant actually shows: the best one per slot (keeps input order)."""
    best = {}
    for t in traits:
        if t not in TRAIT_INFO:
            continue
        slot = TRAIT_INFO[t][0]
        if slot not in best or trait_rank(t) > trait_rank(best[slot]):
            best[slot] = t
    shown = set(best.values())
    return [t for t in traits if t in shown or t not in TRAIT_INFO]

# ==========================================================================
# AURAS - effect rings at the feet (spin them + add ParticleEmitters in Roblox)
# ==========================================================================

def _sparkle(m, p, r, color, cls="neon", facing=None):
    rot = Matrix.Rotation(math.radians(90), 3, "X") if facing is None else align(facing)
    m.extrude(star_poly(r, r * 0.2, 4, rot=90), r * 0.3, color, loc=p, rot=rot, cls=cls)


def aura_gold(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.12, "Gold", sides=10, caps=False, cls="neon")
    m.tube(ring_pts(cx, cy, rx * 0.86, ry * 0.86, 0.06), 0.06, "GoldLight", sides=8, caps=False, cls="neon")
    for i, (a, z, s) in enumerate(((20, 0.9, 0.32), (95, 2.3, 0.24), (160, 1.4, 0.3), (225, 3.0, 0.2),
                                   (318, 1.9, 0.26), (345, 0.6, 0.2))):
        ang = math.radians(a)
        _sparkle(m, (cx + math.cos(ang) * rx * 0.95, cy + math.sin(ang) * ry * 0.95, z), s, "GoldLight")


def aura_rainbow(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    cols = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple"]
    for i, col in enumerate(cols):
        m.tube(ring_pts(cx, cy, rx, ry, 0.12, 8, i * 60 + 2, i * 60 + 58), 0.13, col, sides=10, cls="neon")
    for i, (a, z) in enumerate(((20, 1.0), (95, 2.4), (165, 1.6), (220, 2.9), (330, 1.3))):
        ang = math.radians(a)
        p = (cx + math.cos(ang) * rx * 0.95, cy + math.sin(ang) * ry * 0.95, z)
        # prism shards: long thin crystals tumbling around the mutant
        m.crystal(p, 0.11, 0.62, cols[(i * 2 + i % 2) % 6], rot=(25 * (1 if i % 2 else -1), 15, a), sides=4,
                  tip=0.4, cls="neon")


def aura_toxic(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.13, "ToxicGreen", sides=10, caps=False, cls="neon")
    for i, (a, z, r) in enumerate(((15, 0.5, 0.22), (60, 1.6, 0.15), (110, 0.9, 0.18), (165, 2.4, 0.12),
                                   (205, 1.2, 0.2), (255, 2.0, 0.14), (300, 0.7, 0.24), (340, 2.8, 0.11))):
        ang = math.radians(a)
        p = (cx + math.cos(ang) * rx * 0.92, cy + math.sin(ang) * ry * 0.92, z)
        m.sphere(p, r, "ToxicGreen", cls="glass", alpha=0.4, segs=12, rings=8)
        m.sphere(p, r * 0.45, "NeonGreen", cls="neon", segs=8, rings=6)


def aura_void(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.16, "VoidBlack", sides=10, caps=False)
    m.tube(ring_pts(cx, cy, rx * 0.9, ry * 0.9, 0.08), 0.07, "Magenta", sides=8, caps=False, cls="neon")
    m.tube(ring_pts(cx, cy, rx * 1.1, ry * 1.1, 0.06), 0.05, "Purple", sides=8, caps=False, cls="neon")
    for i in range(5):
        a = math.radians(i * 72 + 30)
        z = 1.2 + (i % 3) * 0.75
        p = Vector((cx + math.cos(a) * rx * 0.95, cy + math.sin(a) * ry * 0.95, z))
        r, h = (0.2, 0.34) if i % 2 == 0 else (0.15, 0.26)
        m.lathe([(0, -h), (r, 0), (0, h * 1.25)], "Violet", loc=p, rot=(0, 0, i * 25), segs=4, smooth=False)
        m.sphere(p, r * 0.5, "Magenta", cls="neon", segs=8, rings=6)


def aura_cosmic(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.16, "Navy", sides=10, caps=False)
    m.tube(ring_pts(cx, cy, rx * 0.9, ry * 0.9, 0.08), 0.07, "Cyan", sides=8, caps=False, cls="neon")
    for i, (a, z, s) in enumerate(((10, 1.0, 0.3), (75, 2.6, 0.22), (140, 1.6, 0.26), (200, 3.1, 0.2),
                                   (232, 0.9, 0.28), (325, 2.2, 0.24))):
        ang = math.radians(a)
        _sparkle(m, (cx + math.cos(ang) * rx * 0.95, cy + math.sin(ang) * ry * 0.95, z), s * 1.2, "Star")
    for a, z, col, rc in ((145, 2.0, "Orange", "Star"), (35, 1.5, "Blue", "EyeWhite")):
        ang = math.radians(a)
        p = Vector((cx + math.cos(ang) * rx * 1.05, cy + math.sin(ang) * ry * 1.05, z))
        m.sphere(p, 0.25, col, segs=16, rings=10)
        m.torus(p, 0.42, 0.075, rc, rot=(65, 15, a), scale=(1, 1, 0.6), segs=24, rsegs=6)


def _gem(m, p, r, color, spin=0.0, cls="paint"):
    """Brilliant-cut gem, point down."""
    m.lathe([(0, -r * 1.15), (r, 0), (r * 0.62, r * 0.42), (0, r * 0.42)], color, loc=p, rot=(0, 0, spin),
            segs=8, smooth=False, cls=cls)


def aura_diamond(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.11, "Ice", sides=10, caps=False, cls="neon")
    m.tube(ring_pts(cx, cy, rx * 0.88, ry * 0.88, 0.07), 0.05, "EyeWhite", sides=8, caps=False, cls="neon")
    for i in range(8):     # small gems sitting on the ring
        a = math.radians(i * 45 + 22.5)
        _gem(m, (cx + math.cos(a) * rx, cy + math.sin(a) * ry, 0.34), 0.17, "IceBlue", spin=i * 17)
    for i, (a, z, r) in enumerate(((35, 1.3, 0.28), (110, 2.6, 0.2), (190, 1.8, 0.26), (260, 3.0, 0.18),
                                   (330, 2.2, 0.24))):
        ang = math.radians(a)
        p = (cx + math.cos(ang) * rx * 0.98, cy + math.sin(ang) * ry * 0.98, z)
        _gem(m, p, r, "Ice" if i % 2 else "Crystal", spin=a)
        _sparkle(m, (p[0], p[1], p[2] + r * 1.1), r * 0.55, "EyeWhite")


def _flame(m, p, h, color, core=None, tilt=(0.0, 0.0)):
    prof = [(0, 0), (0.2, 0.12), (0.25, 0.32), (0.2, 0.55), (0.1, 0.8), (0, 1.0)]
    m.lathe([(x * h, z * h) for x, z in prof], color, loc=p, rot=(tilt[0], tilt[1], 0), segs=10)
    if core:
        q = (p[0], p[1], p[2] + 0.04 * h)
        m.lathe([(x * h * 0.55, z * h * 0.62) for x, z in prof], core, loc=q, rot=(tilt[0], tilt[1], 0),
                segs=8, cls="neon")


def aura_shadow(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.1), 0.13, "VoidBlack", sides=10, caps=False)
    m.tube(ring_pts(cx, cy, rx * 0.88, ry * 0.88, 0.06), 0.05, "Purple", sides=8, caps=False, cls="neon")
    for i in range(10):     # ring of purple "shadow fire"
        a = math.radians(i * 36 + 18)
        h = (0.95, 1.35, 0.8, 1.15, 1.5)[i % 5]
        p = (cx + math.cos(a) * rx, cy + math.sin(a) * ry, 0.02)
        out = Vector((math.cos(a), math.sin(a), 0))
        tilt = (-out.y * 12, out.x * 12)      # lean a little outward
        _flame(m, p, h, "PurpleDark", core="Violet", tilt=tilt)


AURAS = dict(Gold=aura_gold, Diamond=aura_diamond, Rainbow=aura_rainbow, Shadow=aura_shadow,
             Cosmic=aura_cosmic, Toxic=aura_toxic, Void=aura_void)
AURA_DESC = dict(Gold="v0.2 aura 2 (power x1.8) - gold sparkle ring",
                 Diamond="v0.2 aura 3 (power x3) - ice ring with floating diamonds",
                 Rainbow="v0.2 aura 4 (power x5) - rainbow ring with tumbling prism shards",
                 Shadow="v0.2 aura 5 (power x8) - dark ring with purple flames",
                 Cosmic="v0.2 aura 6 (power x13) - cosmic ring with stars and planets",
                 Toxic="Spare aura from the first GDD (not in v0.2) - toxic bubble ring",
                 Void="Spare aura from the first GDD (not in v0.2) - void ring with floating shards")


# ==========================================================================
# FERAL - grumpy brows for wild enemies (Feral Wilds), so they don't read as pets
# ==========================================================================
class eye_recorder:
    """Records every m.eye() call made while building a body: [(centre, r, look), ...]."""

    def __init__(self, m):
        self.m, self.eyes = m, []

    def __enter__(self):
        orig = self.orig = self.m.eye

        def rec(center, r, look=(0, -1, 0), *a, **kw):
            self.eyes.append((Vector(center), r, Vector(look).normalized()))
            return orig(center, r, look, *a, **kw)
        self.m.eye = rec
        return self

    def __exit__(self, *exc):
        self.m.eye = self.orig
        return False


def feral_brows(m, ctx, eyes):
    """Thick slanted brows over the two biggest eyes (inner ends low = grumpy)."""
    if not eyes:
        return
    main = sorted(eyes, key=lambda e: -e[1])[:2]
    mid_x = sum(e[0].x for e in main) / len(main)
    for c, r, L in main:
        u = (Vector((0, 0, 1)) - L * L.z).normalized()
        sd = L.cross(u).normalized()
        inner = -1.0 if c.x > mid_x else 1.0         # which end of the brow points to the face centre
        if len(main) == 1:
            inner = 1.0
        if (sd.x > 0) != (inner > 0):
            sd = -sd                                  # +sd now points to the inner end
        pts = []
        for k in range(6):
            t = -1.0 + 2.0 * k / 5.0                  # -1 outer .. +1 inner
            q = c + u * (r * (1.22 - 0.3 * t + 0.07 * (1 - t * t))) + sd * (t * r * 0.78)
            hit = ctx.bvh.ray_cast(q + L * 6.0, -L, 12.0)[0] if ctx.bvh else None
            pts.append((hit if hit is not None else q + L * r * 0.5) + L * (r * 0.1))
        m.tube(pts, [r * w for w in (0.1, 0.16, 0.19, 0.19, 0.17, 0.12)], "Charcoal", sides=8)


# ==========================================================================
# Extension modules: extra bodies (bodies_*.py) and extra traits (traits_*.py)
# Each may define BODIES / BODY_DESC or TRAITS / TRAIT_DESC / TRAIT_ORDER.
# ==========================================================================
import importlib  # noqa: E402

EXTRA_MODULES = ["bodies_tier_a", "bodies_tier_b", "bodies_tier_c", "bodies_tier_d", "bodies_tier_e",
                 "traits_mythic",
                 # v0.4 roster expansion: 32 new bodies, 16 new traits, 12 mutations (see roster_v04.py)
                 "bodies_v04_a", "bodies_v04_b", "bodies_v04_c", "bodies_v04_d", "traits_v04", "mutations_v04"]
# v0.4: all 64 bodies, weakest first, with the live game's tiers and power (roster_v04.py)
from . import roster_v04 as _roster  # noqa: E402
FULL_BODY_ORDER = list(_roster.BODY_ORDER_V04)
TIERS = list(_roster.TIERS)                                  # tier 12 is shown as ?@$73.gndkx!
BODY_TIER = dict(_roster.BODY_TIER_V04)
# auras fitted into the kits: the game's five (Toxic and Void stay as stand-alone spare models only)
KIT_AURAS = ["Gold", "Diamond", "Rainbow", "Shadow", "Cosmic"]
# v0.4 mutations: looks with an income bonus (filled from mutations_v04.py)
MUTATION_ORDER = []
MUTATIONS = {}
MUTATION_DESC = {}
# traits whose stand-alone icon reads best from behind (extension modules add theirs as TRAIT_ICON_BACK)
TRAIT_ICON_BACK = {"Tail", "Wings", "Fungus", "Crystal", "Spikes"}


EXTRA_BODIES, EXTRA_TRAITS = set(), set()   # names that came from extension modules
LOAD_ERRORS = []                             # extension modules that failed to load (build.py refuses a full build)


def _load_extras():
    for name in EXTRA_MODULES:
        full = "%s.%s" % (__package__, name)
        try:
            mod = importlib.import_module(full)
            mod = importlib.reload(mod)
        except ModuleNotFoundError as e:
            if e.name == full:
                continue
            raise
        except Exception as e:  # a half-written body file must not stop every other build
            import traceback
            print("!!! SAM: could not load %s: %s" % (name, e))
            traceback.print_exc()
            LOAD_ERRORS.append(name)
            continue
        EXTRA_BODIES.update(getattr(mod, "BODIES", {}))
        EXTRA_TRAITS.update(getattr(mod, "TRAITS", {}))
        BODIES.update(getattr(mod, "BODIES", {}))
        BODY_DESC.update(getattr(mod, "BODY_DESC", {}))
        TRAITS.update(getattr(mod, "TRAITS", {}))
        TRAIT_DESC.update(getattr(mod, "TRAIT_DESC", {}))
        TRAIT_INFO.update(getattr(mod, "TRAIT_INFO", {}))
        for t in getattr(mod, "TRAIT_ORDER", []):
            if t not in TRAIT_ORDER:
                TRAIT_ORDER.append(t)
        TRAIT_ICON_BACK.update(getattr(mod, "TRAIT_ICON_BACK", ()))
        MUTATIONS.update(getattr(mod, "MUTATIONS", {}))
        MUTATION_DESC.update(getattr(mod, "MUTATION_DESC", {}))
        for t in getattr(mod, "MUTATION_ORDER", []):
            if t not in MUTATION_ORDER:
                MUTATION_ORDER.append(t)
    BODY_ORDER[:] = [b for b in FULL_BODY_ORDER if b in BODIES] + [b for b in BODIES if b not in FULL_BODY_ORDER]


_load_extras()


def element_badge(m, ctx, element):
    """v0.2 element badge: a small coin floating beside the head (model's right = +X),
    a bit in front, turned 20 degrees toward the front-right so it reads in 3/4 views.
    The server shows only the mutant's own element (Water / Fire / Acid / Lightning)."""
    S = ctx.head_r
    size = 0.4 + 0.08 * S
    c = ctx.head_c + Vector((1.12 * S + 0.55, -0.45 * S, 0.55 * S))
    if ctx.bvh:
        # keep clear of wide bodies (crab shell, slug back): find the shell's side at this height
        hit = ctx.bvh.ray_cast(Vector((c.x + 12.0, c.y, c.z)), Vector((-1, 0, 0)), 24.0)[0]
        if hit is not None:
            c.x = max(c.x, hit.x + size + 0.4)
    rot = Matrix.Rotation(math.radians(-20), 3, "Z")
    emblem(m, element, c, size=size, rot=rot, lowpoly=True)


# ==========================================================================
# Registration
# ==========================================================================
def _register():
    for b in BODY_ORDER:
        def make_body(m, b=b):
            BODIES[b](m)
            m.meta["render"] = dict(view=(0.55, -1.0, 0.42))
        model("Body_" + b, "MutantBodies", BODY_DESC[b])(make_body)

    for t in TRAIT_ORDER:
        def make_trait(m, t=t):
            m.set_group("_ref_body")
            ctx = BODIES["Blob"](m)
            ctx["name"] = "Blob"
            ctx["prims"] = [o for o in m.parts if o["sam_group"] == "_ref_body"]
            ref_groups = sorted({o["sam_group"] for o in m.parts})   # _ref_body and its BodySlot_* parts
            m.set_group("Trait_" + t)
            TRAITS[t](m, ctx)
            m.meta["export_exclude_groups"] = ref_groups
            m.meta["render"] = dict(view=(0.75, 0.9 if t in TRAIT_ICON_BACK else -0.75, 0.45))
        model("Trait_" + t, "MutantTraits",
              TRAIT_DESC[t] + " (fitted to the Blob; use the Kit_* files to get it fitted to every body)")(make_trait)

    # the icon body for a mutation: the Blob, unless the look would not show on green
    mut_ref = {"Overgrown": "Rat"}
    for mu in MUTATION_ORDER:
        def make_mutation(m, mu=mu):
            ref = mut_ref.get(mu, "Blob")
            m.set_group("_ref_body")
            ctx = BODIES[ref](m)
            ctx["name"] = ref
            ctx["prims"] = [o for o in m.parts if o["sam_group"] == "_ref_body"]
            ref_groups = sorted({o["sam_group"] for o in m.parts})
            m.set_group("Mutation_" + mu)
            MUTATIONS[mu](m, ctx)
            m.meta["export_exclude_groups"] = ref_groups
            m.meta["render"] = dict(view=(0.75, -0.85, 0.5))
        model("Mutation_" + mu, "MutantMutations",
              MUTATION_DESC[mu] + " (fitted to the %s; use the Kit_* files to get it fitted to every body)"
              % mut_ref.get(mu, "Blob"))(
            make_mutation)

    for a in AURA_ORDER:
        def make_aura(m, a=a):
            m.set_group("_ref_body")
            ctx = BODIES["Blob"](m)
            ref_groups = sorted({o["sam_group"] for o in m.parts})
            m.set_group("Aura_" + a)
            AURAS[a](m, ctx)
            m.meta["export_exclude_groups"] = ref_groups
        model("Aura_" + a, "MutantAuras", AURA_DESC[a] + " (sized for the Blob)")(make_aura)

    for b in BODY_ORDER:
        def make_kit(m, b=b):
            m.set_group("Body")
            with eye_recorder(m) as rec:
                ctx = BODIES[b](m)
            ctx["name"] = b
            ctx["prims"] = [o for o in m.parts if o["sam_group"] == "Body"]   # the body's own primitives
            # SAM_KIT_ONLY="Trait_Horns,Mutation_Frozen,..." builds only those parts (for test renders);
            # SAM_KIT_ONLY="none" builds the bare body. Unset = the full kit.
            only = os.environ.get("SAM_KIT_ONLY")
            want = (lambda g: True) if not only else (lambda g, s=set(only.split(",")): g in s)
            if want("Feral"):
                m.set_group("Feral")
                feral_brows(m, ctx, rec.eyes)
            for t in TRAIT_ORDER:
                if want("Trait_" + t):
                    m.set_group("Trait_" + t)
                    TRAITS[t](m, ctx)
            for a in KIT_AURAS:
                if want("Aura_" + a):
                    m.set_group("Aura_" + a)
                    AURAS[a](m, ctx)
            for e in ELEMENTS:
                if want("Element_" + e):
                    m.set_group("Element_" + e)
                    element_badge(m, ctx, e)
            for mu in MUTATION_ORDER:
                if want("Mutation_" + mu):
                    m.set_group("Mutation_" + mu)
                    MUTATIONS[mu](m, ctx)
            m.meta["kit"] = dict(body=b, traits=TRAIT_ORDER, auras=KIT_AURAS, elements=list(ELEMENTS),
                                 mutations=list(MUTATION_ORDER))
            m.meta["render"] = dict(view=(0.75, -0.85, 0.5))
        model("Kit_" + b, "MutantKits",
              "%s with every trait, aura, mutation and element badge pre-fitted as separate named parts (delete "
              "what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's "
              "element). Mutation_<M> = the look of a mutation (keep the mutant's own). "
              "Feral = grumpy brows, shown only on wild enemies and bosses." % b)(make_kit)


_register()
