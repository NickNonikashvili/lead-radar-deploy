"""
v0.3 bodies, tiers Common + Uncommon:
    Common    Blob, Beetle, Rat, Slug
    Uncommon  Scorpion, Crab, Axolotl, Spider

Cool-creature style (see the v0.3 section of mutant_base.py and
design/specs/Rarity_Tiers_and_Bodies.md): small fierce eyes (slit or glowing), fangs, claws,
horns, armour plates, sharp spikes, deep colours with a few neon accents. No blush, no smiles.
Every body follows the BODY CONTRACT at the top of mutant_base.py.
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, smoothstep, circle_poly, star_poly
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, head_dir, decal,
                          tangent_frame, clamp_z, body_slot)


# --------------------------------------------------------------------------
# Blob (Common, power 1): toxic ooze leaning forward, jagged maw, glowing cracks
# --------------------------------------------------------------------------
def body_blob(m):
    prof = [(0, 0.02), (1.25, 0.02), (1.62, 0.1), (1.74, 0.34), (1.66, 0.72), (1.5, 1.2), (1.28, 1.7),
            (1.0, 2.15), (0.7, 2.5), (0.38, 2.78), (0.12, 2.92), (0, 2.95)]
    body = m.lathe(prof, "Ooze", segs=36)
    for v in body.data.vertices:                   # lumpy, and the top leans forward
        z = v.co.z
        a = math.atan2(v.co.y, v.co.x)
        k = 1.0 + (0.06 * math.sin(3 * a + z * 2.2) + 0.035 * math.sin(5 * a - z * 3.1)) * smoothstep(z / 0.6)
        v.co.x *= k
        v.co.y *= k
        v.co.y -= 0.32 * (z / 2.95) ** 2
    shell = [body]
    ctx = Ctx(bvh=m.bvh(shell), color="Ooze", dark="OozeDark", light="OozeLight",
              head_c=Vector((0, -0.2, 1.6)), head_r=1.25, s=1.0, foot=(0, 0, 1.74, 1.74), waist_z=0.62,
              waist_c=(0, 0))
    face_eyes(m, ctx, 0.52, 2.0, 0.25, iris="NeonYellow", style="slit", lid="OozeDark")
    maw(m, ctx, 1.3, 0.74, depth=0.14, gap=0.15, teeth=8, tooth=0.2)
    # glowing cracks (the core shows through) and toxic pustules
    for core, d, size in (((0, 0, 1.2), (-1, -0.35, 0.25), (0.34, 0.09)), ((0, 0, 1.0), (1, -0.2, 0.1), (0.3, 0.08)),
                          ((0, 0, 1.5), (0.75, 0.6, 0.5), (0.36, 0.09)), ((0, 0, 0.9), (-0.7, 0.75, 0.2), (0.3, 0.08))):
        P, N = surf(ctx, core, d)
        decal(m, ctx, P, N, size, "NeonGreen", flat=0.3, cls="neon")
    for core, d, r in (((0, 0, 1.4), (-0.9, -0.1, 0.6), 0.13), ((0, 0, 1.1), (0.95, 0.35, 0.3), 0.11),
                       ((0, 0, 2.0), (0.4, 0.5, 0.9), 0.1), ((0, 0, 0.7), (-0.4, -0.9, 0.1), 0.1)):
        P, N = surf(ctx, core, d)
        m.sphere(P + N * r * 0.3, r, "OozeLight", segs=12, rings=8)
    # drips that run down the body into little puddles
    for a in (205, 250, 292, 335, 30, 150):
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        pts = []
        for k in range(4):
            P, N = surf(ctx, (0, 0, 0.95 - 0.3 * k), d)
            pts.append(P + N * 0.005)
        m.tube(pts, [0.05, 0.07, 0.09, 0.1], "OozeDark", sides=10)
        m.sphere(pts[-1] + Vector((d.x, d.y, 0)) * 0.1 + Vector((0, 0, -0.04)), (0.24, 0.24, 0.06), "OozeDark",
                 segs=14, rings=6)
    # two ooze arms reaching forward, tipped with bone claws
    for sx in (-1, 1):
        P, N = surf(ctx, (0, 0, 0.95), (sx, -0.55, 0.1))
        pts = catmull([P - N * 0.25, P + N * 0.3 + FWD * 0.15, P + N * 0.45 + FWD * 0.55 + UP * -0.25,
                       P + N * 0.35 + FWD * 0.85 + UP * -0.6], 3)
        m.tube(pts, taper(len(pts), 0.28, 0.15), "Ooze", sides=12)
        tip = pts[-1]
        m.sphere(tip, 0.17, "Ooze", segs=12, rings=8)
        for k in (-1, 0, 1):
            claw(m, tip + FWD * 0.1 + Vector((sx * 0.08 + k * 0.1, 0, 0)), (k * 0.25, -1, -0.15), 0.26, 0.05, "Bone")
    # bone shards it swallowed, poking out of its back (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for core, d, h in (((0, 0.2, 1.7), (0.15, 0.7, 0.8), 0.55), ((0, 0.4, 1.2), (-0.35, 0.9, 0.4), 0.45),
                           ((0, 0.1, 2.2), (-0.1, 0.5, 1), 0.4)):
            P, N = surf(ctx, core, d)
            spike(m, P, (N + Vector(d).normalized()) * 0.5, 0.11, h, "Bone", sides=5)
    ctx.spine = [((0, 0, 1.1), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (30, 50, 70, 90)]
    ctx.back_l = ((0, 0, 1.2), (-0.8, 0.75, 0.6))
    ctx.back_r = ((0, 0, 1.2), (0.8, 0.75, 0.6))
    ctx.wings = ((0, 0, 1.55), (0, 1, 0.3))
    ctx.tail = ((0, 0, 0.55), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0, 0.9), (-1, 0.25, 0.1)), ((0, 0, 0.9), (1, 0.25, 0.1)),
                      ((0, 0, 1.2), (-0.8, 0.6, 0.2)), ((0, 0, 1.2), (0.8, 0.6, 0.2))]
    ctx.horn_ang = (34, 52)
    ctx.eyes3 = [(30, 0), (38, -40), (38, 40)]
    ctx.antenna_ang = (18, 0)
    return ctx


# --------------------------------------------------------------------------
# shared helpers for this file
# --------------------------------------------------------------------------
def _hit(tree, core, d):
    """surf() on any ray-cast tree (a single head or claw, not the whole shell)."""
    return surf(Ctx(bvh=tree), core, d)


def _seg_leg(m, pts, radii, color, joint=None, sides=8, tip=None):
    """Jointed arthropod leg through pts (hip ... tip), one tube per segment, a knob at every joint.
    tip = colour of the last segment (pointed)."""
    pts = [Vector(p) for p in pts]
    n = len(pts)
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]
        ra, rb = radii[i], radii[i + 1]
        col = tip if (tip and i == n - 2) else color
        m.tube([a, a.lerp(b, 0.45), b], [ra, max(ra, rb) * 1.08, rb], col, sides=sides)
        if i > 0:
            m.sphere(a, ra * 1.18, joint or color, segs=10, rings=6)
    return pts


def _conform(ob, tree, P, N, lift=0.012):
    """Wrap a flat part (built at P, facing N) onto the shell under it."""
    P, N = Vector(P), Vector(N).normalized()
    for v in ob.data.vertices:
        off = (v.co - P).dot(N)
        base = v.co - N * off
        hit = tree.ray_cast(base + N * 1.2, -N, 3.0)[0]
        if hit is not None:
            v.co = hit + N * (off + lift)


def _yz_rot():
    """Rotation for m.extrude: local x -> world +Y, local y -> world +Z, depth along world X."""
    return Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))


# --------------------------------------------------------------------------
# Beetle (Common, power 1.5): armoured rhino beetle, glossy split elytra, big horn
# --------------------------------------------------------------------------
def body_beetle(m):
    C, D, L = "Carapace", "CarapaceDark", "CarapaceLight"
    ec = Vector((0, 0.45, 1.0))                        # elytra centre
    er = (0.98, 1.32, 0.95)
    seam_core = m.sphere(ec, (0.5, er[1] - 0.05, er[2] - 0.05), D, segs=16, rings=10)
    halves = []
    for sx in (-1, 1):                               # two glossy half-domes with a slit between them
        e = m.sphere(ec, er, C, segs=26, rings=13)
        for v in e.data.vertices:
            p = v.co - ec
            if p.x * sx < 0:
                p.x *= 0.02
            k = smoothstep((p.y / er[1] - 0.1) / 0.9)       # rear: narrower and lower
            p.x *= 1.0 - 0.2 * k
            if p.z > 0:
                p.z *= 1.0 - 0.14 * k
            p.x += sx * 0.05
            p.z = max(p.z, -0.3)                        # shell lip, the dark belly shows below
            v.co = ec + p
        halves.append(e)
    belly = m.sphere((0, 0.38, 0.76), (0.8, 1.16, 0.42), D, segs=20, rings=10)
    pron = m.sphere((0, -0.58, 1.1), (0.86, 0.6, 0.62), C, rot=(-16, 0, 0), segs=24, rings=12, cut_below=0.66)
    hc = Vector((0, -1.18, 0.9))
    head = m.sphere(hc, (0.44, 0.46, 0.36), D, segs=18, rings=10)
    shell = halves + [seam_core, pron, head]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -0.7, 1.28)), head_r=0.6, s=0.85, foot=(0, 0.05, 1.45, 1.65), waist_z=0.85,
              waist_c=(0, 0.25))
    htree = m.bvh([head])
    # the neon seam down the middle of the elytra
    seam = surf_line(ctx, ec, (0, -0.3, 1), (0, 1, -0.5), n=10, lift=0.0)
    neon_line(m, seam, 0.045, "NeonGreen")
    # glossy streaks and a ridge on each wing case
    for sx in (-1, 1):
        P, N = surf(ctx, ec, (sx * 0.4, -0.25, 1))
        decal(m, ctx, P, N, (0.05, 0.36), L, flat=0.12)
        P, N = surf(ctx, ec, (sx * 0.62, 0.15, 0.8))
        decal(m, ctx, P, N, (0.035, 0.22), L, flat=0.12)
        ridge = surf_line(ctx, ec, (sx * 0.95, -0.4, 0.5), (sx * 0.95, 0.75, 0.05), n=7, lift=0.0)
        m.tube(ridge, taper(len(ridge), 0.04, 0.02), D, sides=6)
    # the big horn on the head: forward, then up, forked tip and a tooth on top
    hb, hn = _hit(htree, hc, (0, -0.55, 0.85))
    hp = horn(m, hb - hn * 0.08, (0, -0.8, 0.6), 1.95, 0.25, C, curl=(0, 0.45, 1), amount=0.65, ridges=0,
              sides=12)
    tipd = (hp[-1] - hp[-4]).normalized()
    for sx in (-1, 1):
        horn(m, hp[-5], (tipd + Vector((sx * 0.8, 0.15, 0.1))).normalized(), 0.34, 0.07, C, curl=(0, 0.3, 1),
             amount=0.3, sides=8)
    tn = (hp[8] - hp[6]).normalized()
    spike(m, hp[7], (Vector((0, 0.6, 1)) - tn * 0.2).normalized(), 0.08, 0.3, D, sides=4)
    for k in (3, 5):
        t = (hp[k + 1] - hp[k - 1]).normalized()
        m.torus(hp[k], 0.21 - 0.03 * (k - 3), 0.035, D, rot=align(t), segs=14, rsegs=4)
    # small horns on the front of the shield (the Horns trait replaces them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, -0.58, 1.1), (sx * 0.45, -0.75, 0.75))
            horn(m, P - N * 0.05, (sx * 0.3, -1, 0.5), 0.45, 0.085, D, curl=(0, 0, 1), amount=0.25, sides=8)
    # glowing eyes under the shield edge, mandibles, clubbed antennae
    for sx in (-1, 1):
        P, N = _hit(htree, hc, (sx * 0.85, -0.55, 0.25))
        fierce_eye(m, ctx, P, N, 0.09, sx, iris="NeonGreen", style="glow", lid=C, fwd=0.5)
        pts = catmull([(sx * 0.2, -1.4, 0.78), (sx * 0.38, -1.66, 0.72), (sx * 0.16, -1.9, 0.68)], 3)
        m.tube(pts, taper(len(pts), 0.09, 0.0, 1.2), "Claw", sides=7)
        spike(m, pts[3], (-sx, -0.3, 0), 0.035, 0.14, "Claw", sides=4)
        a0 = Vector((sx * 0.32, -1.48, 0.98))
        ant = catmull([a0, a0 + Vector((sx * 0.22, -0.2, 0.14)), a0 + Vector((sx * 0.42, -0.26, 0.1))], 2)
        m.tube(ant, 0.024, D, sides=6)
        for k in range(3):
            m.sphere(ant[-1] + Vector((sx * 0.03, -0.025 * k, 0.05 - 0.05 * k)), (0.055, 0.022, 0.035), D,
                     segs=8, rings=4)
    # six stout hooked legs: spiny flat shins, beaded feet, hooks
    for sx in (-1, 1):
        for hip, kn, an, toe in (((0.5, -0.6, 0.62), (1.0, -0.82, 0.98), (1.3, -1.22, 0.3), (1.42, -1.52, 0.08)),
                                 ((0.62, -0.05, 0.6), (1.18, 0.0, 0.96), (1.52, 0.12, 0.3), (1.7, 0.24, 0.08)),
                                 ((0.56, 0.45, 0.6), (1.08, 0.76, 0.96), (1.4, 1.16, 0.3), (1.52, 1.45, 0.08))):
            hip, kn, an, toe = [Vector((sx * p[0], p[1], p[2])) for p in (hip, kn, an, toe)]
            m.tube([hip, hip.lerp(kn, 0.5), kn], [0.13, 0.14, 0.12], D, sides=8)
            m.sphere(kn, 0.13, C, segs=10, rings=6)
            m.tube([kn, kn.lerp(an, 0.5), an], [0.12, 0.13, 0.09], D, sides=8, sx=1.0, sy=1.0)
            tib = (an - kn).normalized()
            out = Vector((sx, 0, 0))
            for f in (0.3, 0.6, 0.9):
                spike(m, kn.lerp(an, f) + out * 0.06, (out - tib * 0.5).normalized(), 0.045, 0.2, "Claw", sides=4)
            ft = [an.lerp(toe, f) for f in (0.0, 0.33, 0.66, 1.0)]
            for k, p in enumerate(ft[1:3]):
                m.sphere(p, 0.065 - 0.008 * k, D, segs=8, rings=5)
            m.tube(ft, [0.07, 0.06, 0.055, 0.05], D, sides=6)
            d = (toe - an)
            d = Vector((d.x, d.y, 0)).normalized()
            for k in (-1, 1):
                claw(m, toe + d * 0.03, (d + Vector((-d.y, d.x, 0)) * k * 0.45).normalized(), 0.17, 0.032, "Claw",
                     bend=(0, 0, -1), sides=5)
    ctx.spine = [((0, -0.6, 0.9), (0, -0.15, 1)), ((0, 0.05, 1.0), (0, 0.05, 1)), ((0, 0.5, 1.0), (0, 0.3, 1)),
                 ((0, 0.95, 0.95), (0, 0.6, 1))]
    ctx.back_l = ((0, 0.45, 1.0), (-0.85, 0.2, 0.6))
    ctx.back_r = ((0, 0.45, 1.0), (0.85, 0.2, 0.6))
    ctx.wings = ((0, 0.1, 1.0), (0, 0.1, 1))
    ctx.tail = ((0, 1.3, 0.9), (0, 1, 0.1))
    ctx.glow_spots = [((0, 0.2, 1.0), (-1, 0, 0.4)), ((0, 0.2, 1.0), (1, 0, 0.4)),
                      ((0, 0.9, 1.0), (-0.9, 0.3, 0.4)), ((0, 0.9, 1.0), (0.9, 0.3, 0.4))]
    ctx.horn_ang = (40, 52)
    ctx.eyes3 = [(48, 0), (55, -32), (55, 32)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (10, 180)
    ctx.cosmic_side = -1
    return ctx


# --------------------------------------------------------------------------
# Rat (Common, power 2): hunched sewer rat, yellow incisors, torn ear, whip tail
# --------------------------------------------------------------------------
def _rat_ear(m, base, sx, color, inner, torn=False):
    out = Vector((sx, 0, 0))
    up = (UP * 1.0 + out * 0.6 + Vector((0, 0.35, 0))).normalized()
    side = out.cross(up).normalized()
    face = up.cross(side).normalized()
    M = Matrix((side * sx, up, face)).transposed()
    if torn:      # a bite taken out of the top, ragged edge
        poly = [(-0.2, 0.0), (-0.28, 0.15), (-0.27, 0.33), (-0.19, 0.47), (-0.1, 0.53), (-0.05, 0.3),
                (0.02, 0.36), (0.05, 0.17), (0.12, 0.24), (0.16, 0.1), (0.24, 0.12), (0.2, 0.0)]
    else:
        poly = [(-0.2, 0.0), (-0.28, 0.15), (-0.27, 0.33), (-0.18, 0.47), (-0.03, 0.56), (0.13, 0.48),
                (0.25, 0.34), (0.28, 0.15), (0.2, 0.0)]
    m.extrude(poly, 0.06, color, loc=base, rot=M, bevel=0.02)
    m.extrude([(x * 0.7, y * 0.76 + 0.05) for x, y in poly], 0.03, inner, loc=Vector(base) - face * 0.035,
              rot=M, bevel=0.0)


def body_rat(m):
    C, D, L, K = "Rat", "RatDark", "RatLight", "RatSkin"
    hips = m.sphere((0, 0.38, 0.86), (0.56, 0.6, 0.56), C, segs=22, rings=12)
    sp = catmull([(0, 0.38, 0.9), (0, 0.34, 1.4), (0, 0.02, 1.86), (0, -0.48, 2.08)], 3)
    torso = m.tube(sp, [0.55, 0.56, 0.57, 0.56, 0.54, 0.51, 0.47, 0.42, 0.38, 0.35], C, sides=20, sx=0.88)
    hc = Vector((0, -0.8, 2.14))
    skull = m.sphere(hc, (0.4, 0.46, 0.37), C, segs=22, rings=12)
    snout = m.tube(catmull([(0, -1.02, 2.12), (0, -1.34, 2.02), (0, -1.66, 1.88)], 3), taper(7, 0.29, 0.12), C,
                   sides=14)
    shell = [hips, torso, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.46, s=0.85, foot=(0, 0.15, 1.05, 1.25), waist_z=1.2, waist_c=(0, 0.25))
    # nose, jaw, the long yellowed incisors
    m.sphere((0, -1.73, 1.9), (0.1, 0.08, 0.075), K, segs=12, rings=8)
    m.sphere((0, -1.42, 1.93), (0.16, 0.26, 0.09), L, segs=12, rings=8)
    m.tube(catmull([(0, -1.0, 1.92), (0, -1.28, 1.8), (0, -1.5, 1.73)], 3), taper(7, 0.19, 0.08), C, sides=12)
    m.sphere((0, -1.32, 1.85), (0.12, 0.22, 0.04), "Maw", segs=12, rings=6)
    for sx in (-1, 1):
        m.box((sx * 0.043, -1.66, 1.71), (0.078, 0.05, 0.32), "BoneDark", rot=(8, 0, 0), bevel=0.018)
        m.box((sx * 0.043, -1.688, 1.7), (0.06, 0.012, 0.27), "Bone", rot=(8, 0, 0), bevel=0.005)
        m.box((sx * 0.032, -1.53, 1.75), (0.05, 0.04, 0.14), "BoneDark", rot=(-10, 0, 0), bevel=0.012)
    # glowing eyes under spiky brows, stiff whiskers
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 72, sx * 42)
        fierce_eye(m, ctx, P, N, 0.095, sx, iris="NeonRed", style="glow", lid=D, fwd=0.55)
        horn(m, P + UP * 0.11 - N * 0.03 + Vector((sx * 0.04, 0, 0)), (sx * 0.55, -0.6, 0.4), 0.22, 0.05, D,
             curl=(0, 0.3, 1), amount=0.2, sides=6)
        for k in range(3):
            b = Vector((sx * 0.15, -1.52 + 0.04 * k, 1.98 - 0.04 * k))
            m.cone(b, 0.016, 0.5, D, rot=align((sx, 0.3 + 0.12 * k, 0.12 - 0.14 * k)), segs=5)
    # ears: the left one is torn
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 36, sx * 62)
        _rat_ear(m, P - N * 0.04, sx, C, K, torn=sx < 0)
    # a scar slashed across the snout
    scar = [P + N * 0.012 for P, N in (surf(ctx, (0, -1.25, 1.95), d) for d in
                                        ((0.9, 0.45, 0.7), (0.05, 0.0, 1.0), (-0.75, -0.45, 0.75)))]
    scar = catmull(scar, 3)
    m.tube(scar, [0.022, 0.032, 0.036, 0.036, 0.034, 0.03, 0.02], K, sides=6)
    for i in (1, 3, 5):
        t = (scar[i + 1] - scar[i - 1]).normalized()
        c = t.cross(UP).normalized()
        m.tube([scar[i] - c * 0.06, scar[i] + c * 0.06], 0.011, D, sides=4)
    # pale chest, a ridge of spiky fur down the hunched back, cheek tufts
    m.sphere((0, -0.3, 1.3), (0.27, 0.2, 0.36), L, rot=(-20, 0, 0), segs=14, rings=8)
    ridge = (((0, -0.5, 2.1), (0, 0.2, 1), 0.3), ((0, -0.2, 2.0), (0, 0.45, 1), 0.42),
             ((0, 0.05, 1.85), (0, 0.85, 1), 0.5), ((0, 0.25, 1.6), (0, 1, 0.6), 0.46),
             ((0, 0.35, 1.3), (0, 1, 0.25), 0.38), ((0, 0.4, 1.0), (0, 1, 0.0), 0.28))
    with body_slot(m, "spine"):                     # the Spikes trait replaces the middle ridge
        for core, d, h in ridge:
            P, N = surf(ctx, core, d)
            spike(m, P - N * 0.05, (N + Vector((0, 0.8, 0.25))).normalized(), 0.12, h, D, sides=4)
    for core, d, h in ridge[1:5]:
        for sx in (-1, 1):
            Q, NQ = surf(ctx, core, Vector(d).normalized() + Vector((sx * 0.55, 0, 0)))
            spike(m, Q - NQ * 0.05, (NQ + Vector((0, 0.8, 0.2))).normalized(), 0.09, h * 0.62, D, sides=4)
    for sx in (-1, 1):
        for th, ph, h in ((98, 80, 0.26), (114, 70, 0.2)):
            P, N = head_anchor(ctx, th, sx * ph)
            spike(m, P - N * 0.03, (N + Vector((0, 0.9, -0.2))).normalized(), 0.07, h, C, sides=4)
    # long arms with clawed paws, reaching forward
    for sx in (-1, 1):
        sh = Vector((sx * 0.42, -0.42, 1.82))
        el = Vector((sx * 0.64, -0.5, 1.32))
        wr = Vector((sx * 0.5, -1.08, 1.05))
        m.sphere(sh, 0.19, C, segs=12, rings=8)
        m.tube(catmull([sh, el + Vector((0, 0.05, 0.12)), el], 2), [0.17, 0.16, 0.14, 0.13, 0.12], C, sides=10)
        m.sphere(el, 0.12, C, segs=10, rings=6)
        m.tube([el, el.lerp(wr, 0.5), wr], [0.12, 0.11, 0.09], C, sides=10)
        m.sphere(wr + Vector((0, -0.05, 0)), (0.12, 0.14, 0.09), K, segs=12, rings=8)
        for k in (-1.5, -0.5, 0.5, 1.5):
            claw(m, wr + Vector((k * 0.055, -0.14, -0.02)), (k * 0.18, -0.6, -1), 0.3, 0.035, "Claw",
                 bend=(0, 1, 0))
    # crouched hind legs, long pink feet
    for sx in (-1, 1):
        m.sphere((sx * 0.48, 0.25, 0.7), (0.3, 0.46, 0.4), C, segs=16, rings=10)
        kn = Vector((sx * 0.58, -0.05, 0.48))
        he = Vector((sx * 0.6, 0.45, 0.13))
        m.tube([kn, kn.lerp(he, 0.5), he], [0.14, 0.12, 0.1], C, sides=10)
        ft = catmull([he + Vector((0, 0.04, -0.04)), Vector((sx * 0.62, 0.0, 0.08)), Vector((sx * 0.66, -0.42, 0.07))],
                     2)
        m.tube(ft, [0.11, 0.11, 0.1, 0.09, 0.08], K, sides=10, sy=0.65)
        for k in (-1.5, -0.5, 0.5, 1.5):
            claw(m, Vector((sx * 0.66 + k * 0.055, -0.46, 0.1)), (k * 0.25, -1, 0.05), 0.22, 0.034, "Claw")
    # whip tail (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 0.9, 0.66), (0, 1.38, 0.3), (0.35, 1.9, 0.13), (1.0, 2.14, 0.1), (1.62, 1.9, 0.1),
                      (1.95, 1.32, 0.14), (1.9, 0.8, 0.42), (1.66, 0.6, 0.84)], 3)
        tr = taper(len(tp), 0.16, 0.012, 0.85)
        for i, p in enumerate(tp):
            if tr[i] > p.z:
                tp[i] = Vector((p.x, p.y, tr[i]))
        m.tube(tp, tr, K, sides=10)
        for i in range(2, len(tp) - 4, 2):
            t = (tp[i + 1] - tp[i - 1]).normalized()
            m.torus(tp[i], tr[i] * 0.98, tr[i] * 0.14, "Gum", rot=align(t), segs=12, rsegs=4)
    ctx.spine = [((0, -0.4, 2.0), (0, 0.3, 1)), ((0, 0.0, 1.8), (0, 0.9, 1)), ((0, 0.3, 1.45), (0, 1, 0.3)),
                 ((0, 0.38, 1.1), (0, 1, 0.0))]
    ctx.back_l = ((0, 0.25, 1.55), (-0.7, 0.8, 0.35))
    ctx.back_r = ((0, 0.25, 1.55), (0.7, 0.8, 0.35))
    ctx.wings = ((0, 0.05, 1.8), (0, 0.8, 0.6))
    ctx.tail = ((0, 0.45, 0.8), (0, 1, -0.15))
    ctx.glow_spots = [((0, 0.2, 1.35), (-1, 0.2, 0.1)), ((0, 0.2, 1.35), (1, 0.2, 0.1)),
                      ((0, 0.1, 1.7), (-0.8, 0.6, 0.2)), ((0, 0.1, 1.7), (0.8, 0.6, 0.2))]
    ctx.horn_ang = (30, 38)
    ctx.eyes3 = [(26, 0), (40, -28), (40, 28)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (12, 180)
    ctx.cosmic_side = -1
    return ctx


# --------------------------------------------------------------------------
# Slug (Common, power 2.5): spiny sea-slug, glowing cerata, stalk eyes, rhinophores
# --------------------------------------------------------------------------
def body_slug(m):
    C, D, L = "Nudi", "NudiDark", "NudiLight"
    path = catmull([(0, 2.3, 0.14), (0, 1.55, 0.28), (0, 0.75, 0.4), (0, -0.05, 0.54), (0, -0.6, 0.86),
                    (0, -1.0, 1.3), (0, -1.2, 1.76)], 4)
    n = len(path)
    rad = []
    for i in range(n):
        t = i / (n - 1)
        if t < 0.42:
            r = 0.44 * smoothstep(t / 0.42) ** 0.5
        elif t < 0.72:
            r = 0.44 - 0.12 * (t - 0.42) / 0.3
        else:
            r = 0.32 + 0.07 * math.sin(math.pi * (t - 0.72) / 0.28)
        if t > 0.88:
            r *= math.sqrt(max(0.0, 1 - ((t - 0.88) / 0.12) ** 2))
        rad.append(r)
    body = m.tube(path, rad, C, sides=20, sx=1.18, sy=0.9)
    clamp_z(body, 0.05)
    for v in body.data.vertices:                   # a narrower, wedge-shaped head
        k = smoothstep((v.co.z - 0.7) / 0.7) * smoothstep((-v.co.y - 0.5) / 0.4)
        v.co.x *= 1.0 - 0.16 * k
    shell = [body]
    hc = Vector((0, -1.08, 1.52))
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.45, s=0.8, foot=(0, 0.55, 0.85, 1.9), waist_z=0.42, waist_c=(0, 0.5))
    # thin frill along the foot
    sk = catmull([(0, 2.15, 0.06), (0, 1.5, 0.06), (0, 0.7, 0.06), (0, -0.1, 0.06), (0, -0.5, 0.06),
                  (0, -0.72, 0.06)], 3)
    skr = [0.08, 0.28, 0.4, 0.47, 0.52, 0.56, 0.58, 0.6, 0.6, 0.6, 0.59, 0.57, 0.53, 0.46, 0.34, 0.15][:len(sk)]
    skirt = m.tube(sk, [r * 0.88 for r in skr], D, sides=22, sy=0.06)
    for v in skirt.data.vertices:
        if abs(v.co.x) > 0.2:
            v.co.z += 0.04 * math.sin(v.co.y * 10.0)
        v.co.z = max(v.co.z, 0.0)
    # a pale stripe down the back
    stripe = []
    for i in range(int(n * 0.08), int(n * 0.8)):
        tng = (path[min(n - 1, i + 1)] - path[max(0, i - 1)]).normalized()
        up = Vector((0, tng.z, -tng.y)).normalized()
        P, N = surf(ctx, path[i], up)
        stripe.append(P + N * 0.005)
    m.tube(stripe, 0.05, L, sides=6)
    # a crown of cerata spikes with glowing tips, all along the back
    ts = [0.09 + 0.058 * i for i in range(12)]
    for i, t in enumerate(ts):
        k = int(t * (n - 1))
        c = path[k]
        tng = (path[min(n - 1, k + 1)] - path[max(0, k - 1)]).normalized()
        back = Vector((0, tng.z, -tng.y)).normalized()
        g = math.sin(math.pi * min(1.0, max(0.0, (t - 0.0) / 0.84))) ** 0.7
        rows = ((78, 1.0, L), (50, 0.82, C), (22, 0.6, L)) if i % 2 == 0 else ((64, 0.92, C), (36, 0.72, L))
        for sx in (-1, 1):
            for ang, h, col in rows:
                a = math.radians(ang)
                d = Vector((sx * math.cos(a), 0, 0)) + back * math.sin(a)
                P, N = surf(ctx, c, d)
                dd = (N * 0.9 + back * 0.35 - tng * 0.3).normalized()
                hh = h * (0.35 + 0.65 * g)
                pts = catmull([P - N * 0.06, P + dd * hh * 0.55, P + dd * hh - tng * hh * 0.15], 2)
                rr = taper(len(pts), 0.1 * (0.7 + 0.3 * g), 0.0, 1.5)
                m.tube(pts[:4], rr[:4], col, sides=6)
                m.tube(pts[3:], rr[3:], "NeonOrange", sides=6, cls="neon")
    # eye stalks with slit eyes, ridged rhinophore horns, oral tentacles, a small toothy mouth
    for sx in (-1, 1):
        out = Vector((sx, 0, 0))
        P, N = surf(ctx, hc, head_dir(30, sx * 46))
        tip = P + N * 0.1 + UP * 0.58 + FWD * 0.1 + out * 0.12
        m.tube(catmull([P - N * 0.08, P + N * 0.08 + UP * 0.22, tip], 3), taper(7, 0.09, 0.065), C, sides=10)
        bulb = tip + UP * 0.03
        m.sphere(bulb, 0.13, C, segs=14, rings=8)
        look = (FWD * 0.85 + out * 0.3 + UP * 0.02).normalized()
        fierce_eye(m, ctx, bulb + look * 0.13, look, 0.09, sx, iris="NeonOrange", style="slit", lid=D, sink=0.3,
                   fwd=0.75)
        P, N = surf(ctx, hc, head_dir(40, sx * 100))
        horn(m, P - N * 0.04, (N * 0.2 + UP + Vector((0, 0.05, 0))).normalized(), 1.38, 0.105, D,
             curl=(sx * 0.5, 0.8, 0), amount=0.28, ridges=5, ridge_color=L, sides=8)
        P, N = surf(ctx, hc, head_dir(108, sx * 40))
        horn(m, P - N * 0.03, (sx * 0.7, -0.8, -0.6), 0.36, 0.06, C, curl=(sx * 0.3, 0, -1), amount=0.4, sides=8)
    maw(m, ctx, hc.z - 0.1, 0.2, depth=-0.03, gap=0.085, teeth=6, tooth=0.1, lip=D)
    ctx.spine = [((0, y, 0.35), (0, 0.15, 1)) for y in (-0.35, 0.25, 0.85, 1.45)]
    ctx.back_l = ((0, 1.6, 0.25), (-0.8, 0.25, 0.6))
    ctx.back_r = ((0, 1.6, 0.25), (0.8, 0.25, 0.6))
    ctx.wings = ((0, -0.95, 1.3), (0, 1, 0.45))
    ctx.tail = ((0, 1.95, 0.22), (0, 1, 0.35))
    ctx.glow_spots = [((0, 0.3, 0.42), (-1, 0, 0.15)), ((0, 0.3, 0.42), (1, 0, 0.15)),
                      ((0, 1.2, 0.32), (-1, 0, 0.15)), ((0, 1.2, 0.32), (1, 0, 0.15))]
    ctx.horn_ang = (34, 62)
    ctx.eyes3 = [(58, 0), (52, -32), (52, 32)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (12, 180)
    ctx.cosmic_side = -1
    return ctx


# --------------------------------------------------------------------------
# Scorpion (Uncommon, power 4): sand scorpion, pincers, plated back, neon stinger
# --------------------------------------------------------------------------
def body_scorpion(m):
    C, D, L = "Sandstone", "SandstoneDark", "SandstoneLight"
    pc = Vector((0, -0.45, 0.92))
    pro = m.sphere(pc, (0.64, 0.68, 0.38), C, segs=24, rings=12)
    for v in pro.data.vertices:
        f = smoothstep(-(v.co.y - pc.y) / 0.66)
        v.co.x *= 1.0 - 0.25 * f
    mc = Vector((0, 0.6, 0.9))
    meso = m.sphere(mc, (0.7, 0.88, 0.4), C, segs=24, rings=12)
    shell = [pro, meso]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=pc + Vector((0, -0.05, 0.05)), head_r=0.55, s=0.9, foot=(0, 0.1, 1.6, 1.9), waist_z=0.85,
              waist_c=(0, 0.3))
    # tergite plates down the back, each with a small keel
    for i in range(6):
        y = 0.0 + i * 0.235
        w = math.sqrt(max(0.05, 1 - ((y - mc.y) / 0.9) ** 2))
        cap = m.sphere((0, y, mc.z + 0.02), (0.7 * w + 0.04, 0.16, 0.4 * w + 0.04), D, rot=(-12, 0, 0),
                       segs=18, rings=8, cut_below=mc.z + 0.06)
        P, N = surf(Ctx(bvh=m.bvh([cap])), (0, y, mc.z), (0, 0.2, 1))
        with body_slot(m, "spine"):                 # the Spikes trait replaces the keels
            spike(m, P - N * 0.03, (N + Vector((0, 0.6, 0))).normalized(), 0.05, 0.16, L, sides=4)
    for sx in (-1, 1):
        P, N = surf(ctx, pc, (sx * 0.6, 0.15, 1))
        plate(m, P, N, (0.2, 0.26), D, thick=0.06, sides=6, roll=sx * 20)
    # eyes: a glowing pair on top, little clusters at the front corners
    m.sphere(pc + Vector((0, -0.2, 0.32)), (0.17, 0.14, 0.08), D, segs=12, rings=6)
    for sx in (-1, 1):
        P, N = surf(ctx, pc, (sx * 0.2, -0.65, 1))
        fierce_eye(m, ctx, P + UP * 0.04, N, 0.085, sx, iris="NeonGreen", style="glow", lid=D, fwd=0.35)
        for k, d in enumerate(((0.55, -0.85, 0.35), (0.7, -0.7, 0.3), (0.45, -0.95, 0.2))):
            P, N = surf(ctx, pc, (sx * d[0], d[1], d[2]))
            m.sphere(P - N * 0.01, 0.05 - 0.008 * k, "Black", segs=8, rings=6)
            m.sphere(P + N * 0.012, 0.036 - 0.006 * k, "NeonGreen", segs=8, rings=6, cls="neon")
    # chelicerae
    for sx in (-1, 1):
        P, N = surf(ctx, pc, (sx * 0.15, -1, -0.15))
        m.tube([P - N * 0.05, P + Vector((sx * 0.02, -0.12, -0.04)), P + Vector((sx * 0.0, -0.2, -0.1))],
               [0.07, 0.065, 0.05], D, sides=8)
        claw(m, P + Vector((0, -0.2, -0.1)), (-sx * 0.4, -1, -0.3), 0.12, 0.035, "Claw", bend=(-sx, 0, 0))
    # pincers
    for sx in (-1, 1):
        sh = surf(ctx, pc, (sx * 0.5, -0.85, 0.0))[0]
        el = Vector((sx * 1.02, -0.88, 1.05))
        wr = Vector((sx * 1.12, -1.3, 1.02))
        m.tube(catmull([sh, sh.lerp(el, 0.5) + UP * 0.08, el], 2), [0.1, 0.11, 0.11, 0.11, 0.1], C, sides=10)
        m.sphere(el, 0.12, D, segs=12, rings=8)
        m.tube([el, el.lerp(wr, 0.5), wr], [0.11, 0.13, 0.12], C, sides=10)
        m.sphere(wr, 0.13, D, segs=12, rings=8)
        hd = Vector((-sx * 0.25, -1, 0.08)).normalized()
        side = hd.cross(UP).normalized() * -sx            # points to the outside
        hcen = wr + hd * 0.34
        m.sphere(hcen, (0.31, 0.26, 0.4), C, rot=align(hd), segs=18, rings=10)
        m.sphere(hcen + side * 0.04 + UP * 0.02, (0.26, 0.22, 0.32), L, rot=align(hd), segs=16, rings=8)
        for k in range(4):
            spike(m, hcen + UP * 0.2 + hd * (0.22 - 0.14 * k) + side * 0.08, (side * 0.3 + UP).normalized(), 0.04,
                  0.14, D, sides=4)
        F = hcen + hd * 0.32
        fx = catmull([F + side * 0.12, F + hd * 0.28 + side * 0.13, F + hd * 0.5 - side * 0.02], 3)
        m.tube(fx, taper(len(fx), 0.13, 0.0, 1.1), D, sides=8)
        mv = catmull([F - side * 0.12 + UP * 0.04, F + hd * 0.25 - side * 0.17 + UP * 0.05,
                      F + hd * 0.47 - side * 0.0 + UP * 0.02], 3)
        m.tube(mv, taper(len(mv), 0.12, 0.0, 1.1), D, sides=8)
        for f in (fx, mv):
            for k in (2, 4):
                spike(m, f[k], (F + hd * 0.25 - f[k]).normalized(), 0.025, 0.07, "Bone", sides=4)
    # eight legs
    for sx in (-1, 1):
        for k, (yh, a) in enumerate(((-0.55, -32), (-0.3, -8), (-0.02, 16), (0.24, 40))):
            ar = math.radians(a)
            h = Vector((sx * math.cos(ar), math.sin(ar), 0))
            hip = Vector((sx * 0.48, yh, 0.78))
            kn = hip + h * 0.62 + UP * 0.5
            an = kn + h * 0.5 - UP * 0.72
            tp = an + h * 0.3 - UP * (an.z - 0.03)
            _seg_leg(m, [hip, kn, an, tp], [0.085, 0.08, 0.065, 0.0], C, joint=D, sides=8, tip=D)
    # segmented tail arching over the back, glowing stinger (the Tail traits replace it)
    with body_slot(m, "tail"):
        path = catmull([(0, 1.28, 0.95), (0, 1.72, 1.32), (0, 1.9, 2.0), (0, 1.66, 2.68), (0, 1.12, 3.08),
                        (0, 0.62, 3.06)], 6)
        cum = [0.0]
        for a, b in zip(path[:-1], path[1:]):
            cum.append(cum[-1] + (b - a).length)
        tot = cum[-1]

        def at(s):
            for j in range(len(cum) - 1):
                if cum[j + 1] >= s:
                    f = (s - cum[j]) / max(1e-6, cum[j + 1] - cum[j])
                    return path[j].lerp(path[j + 1], f), (path[j + 1] - path[j]).normalized()
            return path[-1], (path[-1] - path[-2]).normalized()
        nseg = 5
        ctr = Vector((0, 1.15, 2.0))
        for k in range(nseg):
            s0, s1 = tot * k / nseg, tot * (k + 1) / nseg
            p, t = at((s0 + s1) / 2)
            ln = (s1 - s0)
            r = 0.28 - 0.024 * k
            m.sphere(p, (r, r * 0.92, ln * 0.64), C, rot=align(t), segs=16, rings=9)
            q, tq = at(s1)
            m.torus(q, r * 0.78, r * 0.16, D, rot=align(tq), segs=14, rsegs=5)
            o = p - ctr
            o = (o - t * o.dot(t)).normalized()
            spike(m, p + o * r * 0.8, (o + t * 0.3).normalized(), 0.06, 0.2, D, sides=4)
        p, t = path[-1], (path[-1] - path[-2]).normalized()
        down = -UP
        bulb = p + t * 0.2
        m.sphere(bulb, (0.26, 0.26, 0.33), C, rot=align(t), segs=16, rings=10)
        for a in (0, 120, 240):                         # glowing venom glands
            r_ = Matrix.Rotation(math.radians(a), 3, t) @ t.cross(SIDE).normalized()
            decal(m, ctx, bulb + r_ * 0.245, r_, (0.06, 0.17), "NeonGreen", flat=0.3, cls="neon", segs=10)
        st = catmull([bulb + t * 0.24, bulb + t * 0.5 + down * 0.08, bulb + t * 0.64 + down * 0.42], 3)
        m.tube(st, taper(len(st), 0.11, 0.0, 1.0), "NeonGreen", sides=8, cls="neon")
    ctx.spine = [((0, y, 0.8), (0, 0.1, 1)) for y in (-0.5, 0.05, 0.5, 0.95)]
    ctx.back_l = ((0, 0.6, 0.9), (-0.9, 0.2, 0.42))
    ctx.back_r = ((0, 0.6, 0.9), (0.9, 0.2, 0.42))
    ctx.wings = ((0, 0.15, 0.95), (0, 0.0, 1))
    ctx.tail = ((0, 1.1, 0.95), (0, 1, 0.25))
    ctx.glow_spots = [((0, 0.3, 0.9), (-1, 0.1, 0.3)), ((0, 0.3, 0.9), (1, 0.1, 0.3)),
                      ((0, 0.9, 0.9), (-1, 0.2, 0.4)), ((0, 0.9, 0.9), (1, 0.2, 0.4))]
    ctx.horn_ang = (40, 45)
    ctx.eyes3 = [(30, 0), (42, -40), (42, 40)]
    ctx.antenna_ang = (34, 0)
    ctx.hat_ang = (12, 180)
    ctx.cosmic_side = -1
    return ctx


# --------------------------------------------------------------------------
# Crab (Uncommon, power 6): armoured crab, one huge crusher claw, spiked shell edge
# --------------------------------------------------------------------------
_CAM = Vector((0.45, -0.82, 0.34)).normalized()      # roughly the 3/4 preview camera


def _crab_claw(m, wrist, a, size, C, D, dside=-1, crusher=True, glow=None):
    """Crab pincer from the wrist along a. The flat of the palm turns toward the 3/4 camera so the
    open V of the fingers reads in profile. dside picks the side of the movable finger."""
    a = Vector(a).normalized()
    w = (_CAM - a * a.dot(_CAM)).normalized()
    u = a.cross(w).normalized() * dside             # movable-finger side
    s = size
    pc = wrist + a * 0.5 * s
    M = Matrix((w, u, a)).transposed()
    m.sphere(pc, (0.3 * s, 0.46 * s, 0.62 * s) if crusher else (0.26 * s, 0.36 * s, 0.6 * s), C, rot=M, segs=22,
             rings=12)
    F = pc + a * 0.5 * s
    if crusher:
        fx = catmull([F - u * 0.2 * s, F + a * 0.36 * s - u * 0.25 * s, F + a * 0.72 * s - u * 0.06 * s], 3)
        mv = catmull([F + u * 0.22 * s, F + a * 0.38 * s + u * 0.3 * s, F + a * 0.74 * s + u * 0.06 * s], 3)
    else:                                             # slim cutter: long, nearly straight blades
        fx = catmull([F - u * 0.16 * s, F + a * 0.45 * s - u * 0.16 * s, F + a * 0.95 * s - u * 0.02 * s], 3)
        mv = catmull([F + u * 0.16 * s, F + a * 0.45 * s + u * 0.2 * s, F + a * 0.92 * s + u * 0.06 * s], 3)
    thick = 0.2 if crusher else 0.14
    m.tube(fx, taper(len(fx), thick * s, 0.05 * s, 1.0), C, sides=12, sx=0.8)
    m.tube(mv, taper(len(mv), thick * 0.95 * s, 0.05 * s, 1.0), C, sides=12, sx=0.8)
    for f in (fx, mv):                                # dark hooked tips
        t = (f[-1] - f[-3]).normalized()
        m.cone(f[-2], 0.07 * s, 0.2 * s, "Obsidian", rot=align(t), segs=8)
    if crusher:                                       # molar knobs on the inner edges
        for k in (2, 4):
            m.sphere(fx[k] + u * 0.13 * s, 0.07 * s, "BoneDark", segs=8, rings=6)
            m.sphere(mv[k] - u * 0.13 * s, 0.065 * s, "BoneDark", segs=8, rings=6)
        for k in range(4):                            # spiky ridge along the palm
            spike(m, pc - u * 0.4 * s + a * (0.38 - 0.24 * k) * s, (-u + a * 0.25).normalized(), 0.06 * s,
                  0.24 * s, D, sides=5)
            spike(m, pc + w * 0.24 * s + u * 0.18 * s + a * (0.3 - 0.25 * k) * s, (w + u * 0.4).normalized(),
                  0.04 * s, 0.14 * s, D, sides=4)
    if glow:
        neon_line(m, [pc + w * 0.29 * s + a * t * s + u * (0.1 - 0.12 * abs(t) + 0.08 * math.sin(9 * t)) * s
                      for t in (-0.42, -0.25, -0.08, 0.1, 0.28, 0.44)], 0.028 * s, glow)
    return pc


def body_crab(m):
    C, D, L = "Crimson", "CrimsonDark", "CrimsonLight"
    cc = Vector((0, 0.15, 1.45))
    cara = m.sphere(cc, (1.3, 1.0, 0.56), C, segs=30, rings=14)
    for v in cara.data.vertices:
        p = v.co - cc
        fy = p.y / 1.0
        p.x *= 1.0 + 0.12 * max(0.0, -fy) - 0.22 * max(0.0, fy) ** 2
        if p.z < 0:
            p.z *= 0.72
        v.co = cc + p
    belly = m.sphere((0, 0.15, 1.12), (1.0, 0.78, 0.32), D, segs=22, rings=10)
    shell = [cara]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -0.15, 1.5)), head_r=0.9, s=1.0, foot=(0, 0.15, 1.85, 1.55), waist_z=1.3,
              waist_c=(0, 0.15))
    # spiked shell edge (the last spike on each side is the big one) and rostrum teeth
    for sx in (-1, 1):
        for i, a in enumerate((14, 32, 50, 68, 88)):
            ar = math.radians(a)
            P, N = surf(ctx, cc, (sx * math.sin(ar), -math.cos(ar), 0.1))
            big = i == 4
            spike(m, P - N * 0.06, (N + FWD * (0.2 if not big else -0.05) + UP * 0.12).normalized(),
                  0.1 if not big else 0.14, 0.32 if not big else 0.6, D, sides=5)
        P, N = surf(ctx, cc, (sx * 0.08, -1, 0.3))
        spike(m, P - N * 0.04, (sx * 0.2, -1, 0.15), 0.06, 0.2, D, sides=4)
    # grooves and tubercles on the shell
    for sx in (-1, 1):
        g = surf_line(ctx, cc, (sx * 0.55, -0.75, 0.7), (sx * 0.28, 0.4, 1), n=6, lift=0.0)
        m.tube(g, 0.035, D, sides=6)
    m.tube(surf_line(ctx, cc, (-0.4, -0.1, 1), (0.4, -0.1, 1), n=6, lift=0.0), 0.035, D, sides=6)
    for d in ((-0.62, 0.1, 0.8), (0.62, 0.1, 0.8), (0, 0.45, 1), (-0.25, -0.5, 1), (0.25, -0.5, 1),
              (-0.45, 0.55, 0.8), (0.45, 0.55, 0.8)):
        P, N = surf(ctx, cc, d)
        spike(m, P - N * 0.03, N, 0.07, 0.16, L, sides=5)
    crack = [surf(ctx, cc, d)[0] for d in ((0.15, -0.35, 1), (0.32, -0.1, 1), (0.25, 0.12, 1), (0.48, 0.3, 0.9),
                                            (0.62, 0.5, 0.7))]
    neon_line(m, crack, 0.03, "NeonOrange")
    # eyes on short stalks, with a spike guarding each
    for sx in (-1, 1):
        P, N = surf(ctx, cc, (sx * 0.3, -0.9, 0.5))
        tip = P + UP * 0.36 + FWD * 0.08 + Vector((sx * 0.06, 0, 0))
        m.tube(catmull([P - N * 0.05, P + UP * 0.15 + FWD * 0.02, tip], 2), [0.09, 0.08, 0.075, 0.075, 0.08], D,
               sides=10)
        m.sphere(tip, 0.13, D, segs=14, rings=8)
        look = (FWD + Vector((sx * 0.25, 0, 0.05))).normalized()
        fierce_eye(m, ctx, tip + look * 0.13, look, 0.1, sx, iris="NeonYellow", style="slit", lid=C, sink=0.3,
                   fwd=0.8)
        Q, NQ = surf(ctx, cc, (sx * 0.55, -0.8, 0.5))
        spike(m, Q - NQ * 0.03, (NQ + UP * 0.6 + Vector((sx * 0.3, 0, 0))).normalized(), 0.06, 0.26, D, sides=4)
    maw(m, ctx, 1.16, 0.34, depth=-0.04, gap=0.1, teeth=7, tooth=0.12, lip=D)
    # the huge crusher claw (model's left), raised, and a slim cutter (model's right)
    sh = surf(ctx, cc, (-0.8, -0.65, -0.2))[0]
    el = Vector((-1.62, -0.5, 1.3))
    wr = Vector((-1.55, -0.8, 1.6))
    m.tube(catmull([sh, sh.lerp(el, 0.5) + UP * 0.06, el], 2), [0.22, 0.23, 0.23, 0.22, 0.21], C, sides=12)
    m.sphere(el, 0.23, D, segs=14, rings=8)
    m.tube([el, el.lerp(wr, 0.5), wr], [0.21, 0.25, 0.23], C, sides=12)
    m.sphere(wr, 0.24, D, segs=14, rings=8)
    spike(m, el + Vector((-0.12, 0, 0.12)), (-0.5, 0.2, 1), 0.06, 0.22, D, sides=4)
    _crab_claw(m, wr, (-0.12, -0.42, 0.9), 1.22, C, D, dside=-1, crusher=True, glow="NeonOrange")
    sh = surf(ctx, cc, (0.8, -0.65, -0.2))[0]
    el = Vector((1.5, -0.6, 1.12))
    wr = Vector((1.42, -1.0, 1.06))
    m.tube(catmull([sh, sh.lerp(el, 0.5) + UP * 0.05, el], 2), taper(5, 0.13, 0.12), C, sides=10)
    m.sphere(el, 0.13, D, segs=12, rings=8)
    m.tube([el, el.lerp(wr, 0.5), wr], [0.12, 0.13, 0.12], C, sides=10)
    m.sphere(wr, 0.13, D, segs=12, rings=8)
    _crab_claw(m, wr, (-0.2, -1, 0.35), 0.52, C, D, dside=1, crusher=False)
    # eight plated legs with dark pointed tips
    for sx in (-1, 1):
        for k, (y, a) in enumerate(((-0.3, 28), (0.08, 6), (0.46, -18), (0.82, -42))):
            ar = math.radians(a)
            h = Vector((sx * math.cos(ar), -math.sin(ar), 0))
            hip = Vector((sx * 0.98, y, 1.2))
            kn = hip + h * 0.66 + UP * 0.36
            an = kn + h * 0.42 - UP * 0.98
            tp = an + h * 0.16 - UP * (an.z - 0.02)
            _seg_leg(m, [hip, kn, an, tp], [0.12, 0.11, 0.085, 0.0], C, joint=D, sides=8, tip=D)
            spike(m, hip.lerp(kn, 0.6) + UP * 0.08, (h * 0.3 + UP).normalized(), 0.04, 0.15, D, sides=4)
    ctx.spine = [((0, 0.15, 1.2), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (-25, 5, 35, 62)]
    ctx.back_l = ((0, 0.2, 1.3), (-0.75, 0.6, 0.6))
    ctx.back_r = ((0, 0.2, 1.3), (0.75, 0.6, 0.6))
    ctx.wings = ((0, 0.2, 1.4), (0, 0.6, 0.8))
    ctx.tail = ((0, 0.15, 1.3), (0, 1, -0.05))
    ctx.glow_spots = [((0, 0.15, 1.4), (-1, 0.2, 0.2)), ((0, 0.15, 1.4), (1, 0.2, 0.2)),
                      ((0, 0.15, 1.4), (-0.6, 0.8, 0.3)), ((0, 0.15, 1.4), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (42, 50)
    ctx.eyes3 = [(30, 0), (40, -35), (40, 35)]
    ctx.antenna_ang = (22, 0)
    ctx.hat_ang = (8, 180)
    ctx.cosmic_side = -1
    return ctx


# --------------------------------------------------------------------------
# Axolotl (Uncommon, power 8, VIP): sleek axolotl, neon gill fronds, finned tail
# --------------------------------------------------------------------------
def _yz_poly_at(path, y):
    """Height (z) of a path in the YZ plane at y (path sorted by y)."""
    for a, b in zip(path[:-1], path[1:]):
        if (a.y - y) * (b.y - y) <= 0 and abs(b.y - a.y) > 1e-6:
            f = (y - a.y) / (b.y - a.y)
            return a.z + (b.z - a.z) * f
    return path[-1].z if y > path[-1].y else path[0].z


def body_axolotl(m):
    C, D, L = "Rose", "RoseDark", "RoseLight"
    hc = Vector((0, -1.32, 1.6))
    head = m.sphere(hc, (0.72, 0.62, 0.4), C, segs=26, rings=13)
    for v in head.data.vertices:                    # broad flat skull, squared jaw
        p = v.co - hc
        if p.y < 0:
            p.x *= 1.0 + 0.1 * (-p.y / 0.62)
        if p.z > 0:
            p.z *= 0.82
        v.co = hc + p
    bp = catmull([(0, -1.05, 1.45), (0, -0.55, 1.16), (0, 0.05, 0.92), (0, 0.64, 0.76)], 3)
    body = m.tube(bp, [0.42, 0.46, 0.49, 0.5, 0.5, 0.49, 0.47, 0.45, 0.42, 0.4], C, sides=20, sy=0.9)
    hips = m.sphere((0, 0.66, 0.75), (0.42, 0.46, 0.38), C, segs=18, rings=10)
    shell = [head, body, hips]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.62, s=0.9, foot=(0, 0.2, 1.25, 2.0), waist_z=1.0, waist_c=(0, -0.1))
    # pale belly and throat, dark spots, glowing lateral dots
    m.sphere((0, -0.35, 0.86), (0.38, 0.78, 0.2), L, rot=(-24, 0, 0), segs=16, rings=8)
    m.sphere((0, -1.38, 1.36), (0.5, 0.42, 0.14), L, segs=16, rings=8)
    for core, d, r in (((0, -0.45, 1.2), (-0.4, 0.2, 1), 0.08), ((0, 0.1, 0.95), (0.45, 0.1, 1), 0.07),
                       ((0, 0.45, 0.8), (-0.3, 0.2, 1), 0.06), ((0, -0.75, 1.35), (0.5, 0.2, 1), 0.06),
                       ((0, -0.1, 1.0), (-0.6, 0.1, 0.8), 0.05), ((0, 0.35, 0.85), (0.55, 0.1, 0.8), 0.05),
                       ((0, -1.4, 1.6), (-0.4, 0.3, 1), 0.06), ((0, -1.4, 1.6), (0.35, 0.4, 1), 0.05)):
        P, N = surf(ctx, core, d)
        decal(m, ctx, P, N, r, D, flat=0.2)
    for sx in (-1, 1):
        for y in (-0.62, -0.25, 0.12, 0.45):
            P, N = surf(ctx, (0, y, _yz_poly_at(bp, y)), (sx, 0, 0.1))
            decal(m, ctx, P, N, 0.055 if y < 0.3 else 0.045, "NeonPink", flat=0.35, cls="neon", segs=10)
    # small fierce eyes under bony brows, wide mouth full of small teeth and two fangs
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 60, sx * 46)
        fierce_eye(m, ctx, P, N, 0.09, sx, iris="NeonYellow", style="slit", lid=D, fwd=0.55)
        horn(m, P + UP * 0.09 - N * 0.03 + Vector((sx * 0.03, 0, 0)), (sx * 0.6, -0.6, 0.3), 0.2, 0.045, D,
             curl=(0, 0.3, 1), amount=0.15, sides=6)
    cz = hc.z - 0.13
    maw(m, ctx, cz, 0.52, depth=-0.05, gap=0.1, teeth=11, tooth=0.1, lip=D)
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * 0.2, cz + 0.02)
        fang(m, P + N * 0.02, (0, -0.25, -1), 0.2, 0.04, "Bone")
    # three neon gill fronds a side
    for sx in (-1, 1):
        root = hc + Vector((sx * 0.58, 0.3, 0.08))
        m.sphere(root, 0.15, C, segs=12, rings=8)
        for d, ln in (((sx * 0.3, 0.35, 1.0), 1.28), ((sx * 1.0, 0.42, 0.5), 1.02), ((sx * 1.0, 0.4, -0.12), 0.86)):
            d = Vector(d).normalized()
            tip = root + d * ln + Vector((0, 0.24, 0))
            pts = catmull([root - d * 0.06, root + d * ln * 0.5 + UP * 0.06, tip], 4)
            rr = taper(len(pts), 0.08, 0.024)
            m.tube(pts, rr, "NeonPink", sides=8, cls="neon")
            for j in range(2, len(pts) - 1, 2):
                t = (pts[j + 1] - pts[j - 1]).normalized()
                u = t.cross(FWD)
                if u.length < 1e-3:
                    u = t.cross(SIDE)
                u.normalize()
                fl = 0.25 * (1.0 - 0.5 * j / len(pts))
                for s in (-1, 1):
                    m.cone(pts[j] - t * 0.02, 0.034, fl, "NeonPink", rot=align(u * s * 0.85 + t * 0.55), segs=5,
                           cls="neon")
    # jagged dorsal crest (the Spikes trait replaces it)
    with body_slot(m, "spine"):
        top, bot = [], []
        ys = [-0.88 + 0.1 * i for i in range(17)]
        for i, y in enumerate(ys):
            P, N = surf(ctx, (0, y, 0.9), (0, 0, 1))
            hgt = 0.08 + 0.24 * smoothstep((y + 0.88) / 0.9)
            top.append((y, P.z + hgt * (1.0 if i % 2 == 0 else 0.5)))
            bot.append((y, P.z - 0.12))
        m.extrude(top + list(reversed(bot)), 0.05, D, loc=(0, 0, 0), rot=_yz_rot(), bevel=0.015)
    # long finned tail sweeping to the side, glowing spots (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 0.6, 0.78), (0.12, 1.2, 0.7), (0.6, 1.72, 0.68), (1.3, 1.96, 0.8), (1.75, 1.85, 0.95)], 3)
        nt = len(tp)
        tr = taper(nt, 0.38, 0.04, 1.1)
        m.tube(tp, tr, C, sides=16, sx=0.55)
        fr = []
        for i in range(nt):
            f = i / (nt - 1)
            h = 0.1 + 0.32 * math.sin(math.pi * min(1.0, 0.12 + f * 0.88)) ** 0.7
            fr.append(max(tr[i] + 0.06, h * (1.0 if i % 2 == 0 else 0.82)) if 0 < i < nt - 1 else 0.05)
        m.tube(tp, fr, D, sides=10, sx=0.09)
        for i in (3, 6, 9):
            t = (tp[i + 1] - tp[i - 1]).normalized()
            side = t.cross(UP).normalized()
            for s_ in (-1, 1):
                decal(m, ctx, tp[i] + side * s_ * tr[i] * 0.53, side * s_, 0.05 * (1.2 - i / 12), "NeonPink",
                      flat=0.35, cls="neon", segs=10)
    # splayed legs with webbed, clawed feet
    for sx in (-1, 1):
        for hip, kn, ft in (((sx * 0.36, -0.66, 1.0), (sx * 0.88, -0.62, 0.66), (sx * 0.92, -0.9, 0.1)),
                            ((sx * 0.3, 0.62, 0.68), (sx * 0.84, 0.74, 0.52), (sx * 0.9, 0.52, 0.1))):
            hip, kn, ft = Vector(hip), Vector(kn), Vector(ft)
            m.tube(catmull([hip, hip.lerp(kn, 0.5) + UP * 0.06, kn], 2), [0.18, 0.17, 0.16, 0.15, 0.15], C, sides=10)
            m.sphere(kn, 0.15, C, segs=10, rings=8)
            m.tube([kn, kn.lerp(ft, 0.5), ft], [0.14, 0.12, 0.11], C, sides=10)
            palm = Vector((ft.x, ft.y - 0.06, 0.07))
            m.sphere(palm, (0.16, 0.17, 0.07), C, segs=12, rings=8)
            tips = []
            for a in (-50, -18, 14, 46):
                ar = math.radians(a + sx * 8)
                d = Vector((math.sin(ar), -math.cos(ar), 0))
                t0 = palm + d * 0.32 + Vector((0, 0, 0.01))
                m.tube([palm, palm.lerp(t0, 0.5), t0], [0.055, 0.05, 0.042], C, sides=6)
                claw(m, t0, (d + UP * 0.05).normalized(), 0.14, 0.032, "Claw", sides=5)
                tips.append(t0)
            poly = [(0.0, 0.0)] + [((t.x - palm.x) * 0.88, (t.y - palm.y) * 0.88) for t in tips]
            m.extrude(poly, 0.025, D, loc=(palm.x, palm.y, 0.045))
    ctx.spine = [((0, -0.75, 1.3), (0, 0.4, 1)), ((0, -0.25, 1.05), (0, 0.3, 1)), ((0, 0.25, 0.85), (0, 0.2, 1)),
                 ((0, 0.65, 0.75), (0, 0.2, 1))]
    ctx.back_l = ((0, -0.05, 0.95), (-0.85, 0.1, 0.6))
    ctx.back_r = ((0, -0.05, 0.95), (0.85, 0.1, 0.6))
    ctx.wings = ((0, -0.4, 1.15), (0, 0.25, 1))
    ctx.tail = ((0, 0.9, 0.78), (0, 1, 0.2))
    ctx.glow_spots = [((0, -0.35, 1.1), (-1, 0, 0.5)), ((0, -0.35, 1.1), (1, 0, 0.5)),
                      ((0, 0.35, 0.82), (-1, 0, 0.6)), ((0, 0.35, 0.82), (1, 0, 0.6))]
    ctx.horn_ang = (34, 38)
    ctx.eyes3 = [(30, 0), (40, -28), (40, 28)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (14, 180)
    ctx.cosmic_side = -1
    return ctx


# --------------------------------------------------------------------------
# Spider (Uncommon, power 10): long-legged widow, neon hourglass, eye cluster, fangs
# --------------------------------------------------------------------------
def body_spider(m):
    C, D, L = "Widow", "WidowDark", "WidowLight"
    cc = Vector((0, -0.5, 1.58))
    ceph = m.sphere(cc, (0.58, 0.72, 0.44), C, rot=(-10, 0, 0), segs=24, rings=12)
    ac = Vector((0, 1.05, 2.2))
    abd = m.sphere(ac, (0.8, 0.98, 0.84), C, rot=(18, 0, 0), segs=28, rings=16)
    shell = [ceph, abd]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=cc.copy(), head_r=0.55, s=0.9, foot=(0, -0.1, 1.9, 2.0), waist_z=1.58, waist_c=(0, -0.4))
    m.tube(catmull([cc + Vector((0, 0.5, 0.05)), Vector((0, 0.28, 1.76)), ac + Vector((0, -0.75, -0.35))], 2), 0.15,
           D, sides=10)
    # neon hourglass on the front of the abdomen, facing the viewer
    P, N = surf(ctx, ac, (0.1, -0.6, 0.8))
    hg = [(-0.25, 0.4), (0.25, 0.4), (0.05, 0.02), (0.25, -0.36), (-0.25, -0.36), (-0.05, 0.02)]
    ob = m.extrude(hg, 0.05, "NeonRed", loc=P, rot=align(N), cls="neon")
    _conform(ob, ctx.bvh, P, N, lift=0.02)
    # glossy highlight and bristle spikes on the abdomen
    P2, N2 = surf(ctx, ac, (0.55, -0.1, 0.8))
    decal(m, ctx, P2, N2, (0.12, 0.28), L, flat=0.15)
    for d in ((-0.85, 0.2, 0.4), (0.85, 0.2, 0.4), (-0.7, 0.6, 0.2), (0.7, 0.6, 0.2), (-0.5, 0.75, 0.6),
              (0.5, 0.75, 0.6), (0, 1, 0.35), (-0.75, -0.1, 0.0), (0.75, -0.1, 0.0)):
        P, N = surf(ctx, ac, d)
        spike(m, P - N * 0.03, (N + Vector((0, 0.5, 0.2))).normalized(), 0.065, 0.3, L, sides=4)
    P, N = surf(ctx, ac, (0, 1, -0.3))
    m.cone(P - N * 0.05, 0.1, 0.18, D, rot=align(N), segs=8)
    # eye cluster: two big + four small, all glowing
    for sx in (-1, 1):
        P, N = surf(ctx, cc, (sx * 0.24, -0.9, 0.42))
        fierce_eye(m, ctx, P, N, 0.13, sx, iris="NeonRed", style="glow", lid=D, fwd=0.5)
        for d, r in (((sx * 0.52, -0.75, 0.5), 0.065), ((sx * 0.16, -0.6, 0.8), 0.06)):
            P, N = surf(ctx, cc, d)
            m.sphere(P - N * 0.012, r * 1.25, "Black", segs=10, rings=6)
            m.sphere(P + N * 0.01, r, "NeonRed", segs=10, rings=6, cls="neon")
    for sx in (-1, 1):
        P, N = surf(ctx, cc, (sx * 0.45, 0.25, 1))
        plate(m, P, N, (0.22, 0.3), D, thick=0.06, sides=6, roll=sx * 25)
    P, N = surf(ctx, cc, (0, 0.35, 1))
    spike(m, P - N * 0.03, (0, 0.6, 1), 0.07, 0.22, L, sides=4)
    # chelicerae with fangs, pedipalps
    for sx in (-1, 1):
        P, N = surf(ctx, cc, (sx * 0.25, -1, -0.25))
        b = P + Vector((sx * 0.01, -0.1, -0.38))
        m.tube(catmull([P - N * 0.08, P + Vector((0, -0.12, -0.18)), b], 2), [0.13, 0.13, 0.12, 0.11, 0.09], C,
               sides=10)
        fang(m, b + Vector((0, -0.03, 0.02)), (-sx * 0.45, -0.5, -1), 0.32, 0.06, "Bone", bend=(-sx, 0.4, 0))
        p0 = surf(ctx, cc, (sx * 0.6, -0.8, -0.2))[0]
        pp = [p0, p0 + Vector((sx * 0.2, -0.3, 0.12)), p0 + Vector((sx * 0.28, -0.5, -0.35))]
        _seg_leg(m, pp, [0.06, 0.055, 0.04], D, joint=C, sides=6)
        claw(m, pp[-1], (sx * 0.2, -0.4, -1), 0.1, 0.03, "Claw")
    # eight long jointed legs with bristles and a red band at each knee
    angs = (36, 66, 96, 124)
    lens = (1.0, 0.94, 0.9, 0.98)
    lift = (1.2, 1.34, 1.46, 1.4)
    for sx in (-1, 1):
        for i, a in enumerate(angs):
            ar = math.radians(a)
            h = Vector((sx * math.sin(ar), -math.cos(ar), 0))
            s = lens[i]
            hip = cc + h * 0.36 + Vector((0, 0, -0.06))
            kn = hip + h * 0.66 * s + UP * lift[i]
            mid = kn + h * 0.62 * s - UP * 1.0
            an = mid + h * 0.42 * s - UP * (mid.z - 0.45)
            tp = an + h * 0.14 * s - UP * (an.z - 0.03)
            _seg_leg(m, [hip, kn, mid, an, tp], [0.1, 0.09, 0.075, 0.055, 0.0], C, joint=D, sides=8, tip=D)
            t = (mid - kn).normalized()
            m.torus(kn + t * 0.13, 0.085, 0.024, "NeonRed", rot=align(t), segs=14, rsegs=5, cls="neon")
            for f in (0.35, 0.7):
                q = hip.lerp(kn, f)
                spike(m, q, (h + UP * 0.3).normalized(), 0.03, 0.15, L, sides=4)
            spike(m, kn.lerp(mid, 0.5), (h + UP * 0.6).normalized(), 0.028, 0.13, L, sides=4)
    ctx.spine = [((0, -0.5, 1.5), (0, -0.2, 1)), ((0, 1.05, 2.2), (0, 0.05, 1)), ((0, 1.05, 2.2), (0, 0.5, 1)),
                 ((0, 1.05, 2.2), (0, 0.9, 0.5))]
    ctx.back_l = ((0, 1.05, 2.2), (-0.85, 0.25, 0.45))
    ctx.back_r = ((0, 1.05, 2.2), (0.85, 0.25, 0.45))
    ctx.wings = ((0, 1.0, 2.2), (0, 0.1, 1))
    ctx.tail = ((0, 1.1, 2.05), (0, 1, -0.15))
    ctx.glow_spots = [((0, 1.05, 2.2), (-1, 0.1, 0.1)), ((0, 1.05, 2.2), (1, 0.1, 0.1)),
                      ((0, 1.05, 2.2), (-0.6, 0.7, 0.3)), ((0, 1.05, 2.2), (0.6, 0.7, 0.3))]
    ctx.horn_ang = (36, 40)
    ctx.eyes3 = [(20, 0), (30, -40), (30, 40)]
    ctx.antenna_ang = (28, 0)
    ctx.hat_ang = (14, 180)
    ctx.cosmic_side = -1
    return ctx


BODIES = dict(Blob=body_blob, Beetle=body_beetle, Rat=body_rat, Slug=body_slug, Scorpion=body_scorpion,
              Crab=body_crab, Axolotl=body_axolotl, Spider=body_spider)
BODY_DESC = dict(
    Blob="Common, power 1 - toxic ooze leaning forward, jagged maw, glowing cracks, swallowed bones",
    Beetle="Common, power 1.5 - armoured rhino beetle, glossy split wing cases with a neon seam, big forked horn",
    Rat="Common, power 2 - hunched sewer rat, yellowed incisors, torn ear, red glowing eyes, whip tail",
    Slug="Common, power 2.5 - spiny sea-slug, rows of neon-tipped cerata, stalk eyes, ridged rhinophores",
    Scorpion="Uncommon, power 4 - sand scorpion, plated back, big pincers, arched tail with a neon stinger",
    Crab="Uncommon, power 6 - armoured crab, one huge crusher claw, spiked shell edge, eyes on stalks",
    Axolotl="Uncommon, power 8 - sleek axolotl, neon gill fronds, jagged crest, finned tail, toothy mouth",
    Spider="Uncommon, power 10 - long-legged widow, neon hourglass, glowing eye cluster, fangs, bristles",
)
