"""
v0.3 bodies, tiers Rare + Epic:
    Rare  Frog, Mantis, Shark, Bat
    Epic  Wolf, Worm, Yeti

Cool-creature style: see bodies_tier_a.py and the v0.3 section of mutant_base.py.
Epic bodies carry more armour and more neon than the Rare ones (molten seams on the Worm,
ice armour and glowing crystals on the Yeti).
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, smoothstep, circle_poly, star_poly
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, head_dir, decal,
                          tangent_frame, clamp_z, body_slot)


# --------------------------------------------------------------------------
# Wolf (Epic, power 60): dire wolf, spiked mane, glowing eyes, shoulder plates
# --------------------------------------------------------------------------
def _ear(m, base, out, color, inner, h=0.5, w=0.17):
    """Tall pointed ear standing on `base`, leaning out/back along `out`."""
    up = (UP * 1.0 + Vector(out) * 0.35 + Vector((0, 0.35, 0))).normalized()
    side = Vector(out).cross(up).normalized()
    face = up.cross(side).normalized()           # ear opening faces roughly forward
    M = Matrix((side, up, face)).transposed()
    tri = [(-w, 0.0), (w, 0.0), (w * 0.15, h), (-w * 0.1, h * 0.92)]
    m.extrude(tri, 0.07, color, loc=base, rot=M, bevel=0.02)
    m.extrude([(x * 0.6, y * 0.75 + 0.05) for x, y in tri], 0.03, inner, loc=Vector(base) - face * 0.04,
              rot=M, bevel=0.0)


def body_wolf(m):
    n0 = len(m.parts)
    C, D, L = "Dire", "DireDark", "DireLight"
    chest = m.sphere((0, -0.5, 1.58), (0.58, 0.76, 0.74), C, segs=20, rings=12)
    hips = m.sphere((0, 0.62, 1.52), (0.5, 0.62, 0.54), C, segs=20, rings=12)
    waist = m.tube(catmull([(0, -0.3, 1.6), (0, 0.15, 1.6), (0, 0.55, 1.56)], 3), [0.56, 0.5, 0.47, 0.48, 0.5,
                                                                                     0.5, 0.5], C, sides=14)
    neck = m.tube(catmull([(0, -0.7, 1.78), (0, -0.98, 2.1), (0, -1.12, 2.36)], 3), [0.48, 0.46, 0.42, 0.39, 0.36,
                                                                                    0.34, 0.33], C, sides=14)
    skull = m.sphere((0, -1.2, 2.44), (0.45, 0.5, 0.41), C, segs=20, rings=12)
    snout = m.tube(catmull([(0, -1.4, 2.42), (0, -1.68, 2.34), (0, -1.92, 2.26)], 3), taper(7, 0.28, 0.15), C,
                   sides=14)
    shell = [chest, hips, waist, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -1.25, 2.42)), head_r=0.5, s=0.85, foot=(0, 0.1, 1.05, 1.9), waist_z=1.55,
              waist_c=(0, 0.1))
    # lighter muzzle + chest ruff
    m.sphere((0, -1.62, 2.24), (0.2, 0.28, 0.13), L, segs=14, rings=8)
    m.sphere((0, -1.08, 1.62), (0.33, 0.26, 0.44), L, segs=14, rings=10)
    # nose, lower jaw, mouth, fangs
    m.sphere((0, -1.98, 2.32), (0.1, 0.08, 0.075), "Black", segs=12, rings=8)
    m.tube(catmull([(0, -1.38, 2.2), (0, -1.66, 2.12), (0, -1.86, 2.08)], 3), taper(7, 0.17, 0.08), D, sides=12)
    m.sphere((0, -1.72, 2.17), (0.14, 0.2, 0.045), "Maw", segs=12, rings=6)
    for sx in (-1, 1):
        fang(m, (sx * 0.1, -1.84, 2.2), (0, -0.25, -1), 0.17, 0.035, "Bone")
        fang(m, (sx * 0.12, -1.7, 2.12), (0, -0.1, 1), 0.09, 0.025, "Bone")
        teeth_row(m, [Vector((sx * 0.13, y, 2.2)) for y in (-1.5, -1.58, -1.66)], (0, 0, -1), 0.06)
    # glowing eyes under a heavy brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 74, sx * 42)
        fierce_eye(m, ctx, P, N, 0.095, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.55)
        horn(m, P + UP * 0.1 - N * 0.04 + Vector((sx * 0.06, 0, 0)), (sx * -0.4, -1, 0.15), 0.2, 0.05, D,
             curl=(0, 0, 1), amount=0.15)
    # ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 28, sx * 70)
        _ear(m, P - N * 0.05, (sx, 0, 0), C, "Gum")
    # spiked mane around the neck and shoulders
    for i, a in enumerate((-80, -55, -30, -10, 10, 30, 55, 80)):
        t = math.radians(a)
        d = Vector((math.sin(t), 0.35, math.cos(t))).normalized()
        P, N = surf(ctx, (0, -0.72, 1.85), d)
        spike(m, P - N * 0.05, (N + Vector((0, 0.9, 0.2))).normalized(), 0.15, 0.58 - 0.12 * abs(a) / 80, D)
    for i, a in enumerate((-60, -25, 25, 60)):
        t = math.radians(a)
        d = Vector((math.sin(t), 0.1, math.cos(t))).normalized()
        P, N = surf(ctx, (0, -0.9, 2.05), d)
        spike(m, P - N * 0.04, (N + Vector((0, 0.8, 0.3))).normalized(), 0.1, 0.36, D)
    # shoulder armour with a neon rune
    for sx in (-1, 1):
        P, N = surf(ctx, (0, -0.5, 1.6), (sx, -0.15, 0.45))
        plate(m, P, N, (0.32, 0.26), D, thick=0.1, sides=6)
        neon_line(m, surf_line(ctx, (0, -0.5, 1.6), (sx, -0.35, 0.3), (sx, 0.05, 0.6), n=4, lift=0.12), 0.025,
                  "NeonCyan")
        for y in (0.25, 0.55):                       # flank scars
            neon_line(m, surf_line(ctx, (0, y, 1.5), (sx, -0.1, 0.55), (sx, 0.12, -0.1), n=4, lift=0.015), 0.02,
                      "NeonCyan")
    # legs: straight front legs, dog-leg back legs, hooked claws
    for sx in (-1, 1):
        m.sphere((sx * 0.36, -0.5, 1.25), (0.29, 0.36, 0.48), C, segs=16, rings=10)
        leg(m, (sx * 0.37, -0.55, 1.2), (sx * 0.4, -0.6, 0.66), (sx * 0.4, -0.74, 0.05), 0.25, C, toes=3,
            toe_len=0.22)
        m.sphere((sx * 0.36, 0.66, 1.3), (0.33, 0.48, 0.52), C, segs=16, rings=10)
        leg(m, (sx * 0.38, 0.72, 1.08), (sx * 0.41, 1.02, 0.54), (sx * 0.4, 0.8, 0.05), 0.24, C, toes=3,
            toe_len=0.22)
    # tail (the Tail traits replace it)
    with body_slot(m, "tail"):
        pts = catmull([(0, 1.02, 1.66), (0, 1.45, 1.6), (0, 1.85, 1.35), (0, 2.15, 1.35)], 4)
        m.tube(pts, taper(len(pts), 0.17, 0.06), C, sides=12)
        for k, d in enumerate(((0, 1, 0.6), (0.6, 0.8, 0.1), (-0.6, 0.8, 0.1), (0, 0.9, -0.3))):
            spike(m, pts[-2], d, 0.07, 0.36 - 0.04 * k, D)
    ctx.spine = [((0, y, 1.5), (0, 0.1, 1)) for y in (-0.35, 0.05, 0.45, 0.85)]
    ctx.back_l = ((0, 0.25, 1.55), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.25, 1.55), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.35, 1.7), (0, 0.3, 1))
    ctx.tail = ((0, 0.9, 1.6), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.2, 1.55), (-1, 0, 0.1)), ((0, -0.2, 1.55), (1, 0, 0.1)),
                      ((0, 0.5, 1.5), (-1, 0, 0.3)), ((0, 0.5, 1.5), (1, 0, 0.3))]
    ctx.horn_ang = (30, 48)
    ctx.eyes3 = [(14, 0), (26, -60), (26, 60)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (8, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# shared helpers for this file
# --------------------------------------------------------------------------
def _ell(m, a, b, rx, ry, color, pad=0.0, segs=16, rings=10, roll=0.0, cls="paint"):
    """Ellipsoid stretched from point a to point b (a limb muscle, a fin root, ...)."""
    a, b = Vector(a), Vector(b)
    d = b - a
    return m.sphere((a + b) / 2, (rx, ry, d.length / 2 + pad), color, rot=align(d, roll), segs=segs, rings=rings,
                    cls=cls)


def _frame(fwd, up):
    """Rotation with local +Y = fwd, local +Z ~ up, local +X = fwd x up."""
    f = Vector(fwd).normalized()
    x = f.cross(Vector(up)).normalized()
    z = x.cross(f).normalized()
    return Matrix((x, f, z)).transposed()


def _flat(m, origin, ax, ay, poly, depth, color, bevel=0.0, cls="paint"):
    """Extrude a 2D polygon lying in the plane spanned by ax (local x) and ay (local y) at origin."""
    ax = Vector(ax).normalized()
    az = ax.cross(Vector(ay)).normalized()
    ay = az.cross(ax).normalized()
    M = Matrix((ax, ay, az)).transposed()
    return m.extrude(poly, depth, color, loc=Vector(origin), rot=M, bevel=bevel, cls=cls)


def _smooth_tube(m, ctrl, radii, color, n=4, sides=16, caps=True, cls="paint"):
    """Tube along a catmull curve through ctrl with catmull-interpolated radii (one per control point)."""
    pts = catmull(ctrl, n)
    rr = [v.x for v in catmull([Vector((r, 0, 0)) for r in radii], n)]
    return m.tube(pts, rr, color, sides=sides, caps=caps, cls=cls), pts, rr


def _sheet(m, grid, color, thick=0.05, cls="paint"):
    """Thick curved membrane from a grid of points (list of columns, each a list of Vectors of the same
    length). Used for leathery wings."""
    import bmesh
    nc, nr = len(grid), len(grid[0])
    nrm = [[None] * nr for _ in range(nc)]
    for i in range(nc):
        for j in range(nr):
            du = grid[min(i + 1, nc - 1)][j] - grid[max(i - 1, 0)][j]
            dv = grid[i][min(j + 1, nr - 1)] - grid[i][max(j - 1, 0)]
            n = du.cross(dv)
            nrm[i][j] = n.normalized() if n.length > 1e-9 else Vector((0, 0, 1))
    bm = bmesh.new()
    top = [[bm.verts.new(grid[i][j] + nrm[i][j] * thick * 0.5) for j in range(nr)] for i in range(nc)]
    bot = [[bm.verts.new(grid[i][j] - nrm[i][j] * thick * 0.5) for j in range(nr)] for i in range(nc)]
    for i in range(nc - 1):
        for j in range(nr - 1):
            bm.faces.new((top[i][j], top[i + 1][j], top[i + 1][j + 1], top[i][j + 1]))
            bm.faces.new((bot[i][j + 1], bot[i + 1][j + 1], bot[i + 1][j], bot[i][j]))
    border = ([(i, 0) for i in range(nc)] + [(nc - 1, j) for j in range(1, nr)] +
              [(i, nr - 1) for i in range(nc - 2, -1, -1)] + [(0, j) for j in range(nr - 2, 0, -1)])
    for k in range(len(border)):
        (i0, j0), (i1, j1) = border[k], border[(k + 1) % len(border)]
        bm.faces.new((top[i0][j0], bot[i0][j0], bot[i1][j1], top[i1][j1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return m._emit(bm, color, cls, 1.0, True)


def _ground(m, start=0):
    """Nothing may poke below the ground plane: flatten claw tips that dip under z = 0."""
    for ob in m.parts[start:]:
        clamp_z(ob, 0.0)


def _pads(m, base, fwd, n, length, r, color, pad_color, claw_color="Claw", spread=0.5, lift=0.0):
    """Splayed toes lying on the ground from `base`, each ending in a pad and a hooked claw."""
    fwd = Vector(fwd).normalized()
    side = fwd.cross(UP).normalized()
    for k in range(n):
        a = (k - (n - 1) / 2) * spread
        d = (fwd + side * a).normalized()
        ln = length * (1.0 - 0.18 * abs(k - (n - 1) / 2))
        tip = base + d * ln
        tip.z = r * 0.9 + lift
        m.tube([base, base.lerp(tip, 0.55) + UP * r * 0.6, tip], [r, r * 0.85, r * 0.8], color, sides=7)
        m.sphere(tip + d * r * 0.4, (r * 1.45, r * 1.45, r * 0.85), pad_color, segs=8, rings=5)
        claw(m, tip + d * r * 1.2 + UP * r * 0.2, (d - UP * 0.25).normalized(), r * 2.6, r * 0.55, claw_color,
             sides=5)


# --------------------------------------------------------------------------
# Frog (Rare, power 15): crouched poison-dart frog, slit eyes on bumps, neon stripes
# --------------------------------------------------------------------------
def body_frog(m):
    n0 = len(m.parts)
    C, D, L = "Dart", "DartDark", "DartLight"
    torso = m.sphere((0, 0.3, 1.14), (0.78, 1.02, 0.74), C, rot=(-38, 0, 0), segs=20, rings=12)
    head = m.sphere((0, -0.72, 2.1), (0.9, 0.7, 0.45), C, rot=(-8, 0, 0), segs=22, rings=12)
    for v in head.data.vertices:                    # wide wedge-shaped head, snout dipping down, flat brow
        f = max(0.0, (-0.72 - v.co.y) / 0.7)
        v.co.x *= 1.0 - 0.5 * f ** 1.3
        v.co.z -= 0.1 * f * f
        if v.co.z > 2.22:
            v.co.z = 2.22 + (v.co.z - 2.22) * 0.6
    EB = [Vector((sx * 0.5, -0.76, 2.47)) for sx in (-1, 1)]
    bumps = [m.sphere(c, (0.3, 0.31, 0.3), C, segs=16, rings=10) for c in EB]
    shell = [torso, head] + bumps
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -0.74, 2.16)), head_r=0.64, s=0.85, foot=(0, 0.05, 1.55, 1.4), waist_z=1.0,
              waist_c=(0, 0.3))
    # eyes on top of the bumps under a heavy angular brow plate with a backswept spike
    for sx in (-1, 1):
        c = EB[(sx + 1) // 2]
        P, N = surf(ctx, c, (sx * 0.55, -0.8, 0.3))
        fierce_eye(m, ctx, P, N, 0.19, sx, iris="NeonYellow", style="slit", lid=D, fwd=0.55, tilt=22, sink=0.38)
        brow = [c + Vector((sx * -0.24, -0.2, 0.06)), c + Vector((sx * -0.02, -0.21, 0.2)),
                c + Vector((sx * 0.25, -0.06, 0.25)), c + Vector((sx * 0.36, 0.14, 0.2))]
        m.tube(catmull(brow, 3), [0.05, 0.075, 0.085, 0.08, 0.07, 0.06, 0.05, 0.04, 0.03, 0.02], D, sides=8)
        spike(m, c + Vector((sx * 0.22, 0.06, 0.18)), (sx * 0.45, 0.75, 0.5), 0.08, 0.38, D)
    # wide hard mouth line, corners turned down
    pts = []
    for i in range(13):
        ph = -108 + 216 * i / 12
        th = 103 + 16 * (abs(ph) / 108) ** 2
        P, N = surf(ctx, ctx.head_c, head_dir(th, ph))
        pts.append(P + N * 0.012)
    m.tube(pts, [0.025] + [0.042] * 11 + [0.025], "Black", sides=8)
    # nostrils
    for sx in (-1, 1):
        P, N = surf(ctx, ctx.head_c, head_dir(70, sx * 12))
        decal(m, ctx, P, N, (0.04, 0.026), "Black", flat=0.5)
    # toxin glands behind the eyes, glowing pores
    for sx in (-1, 1):
        P, N = surf(ctx, ctx.head_c, (sx * 0.85, 0.5, 0.2))
        m.sphere(P - N * 0.05, (0.22, 0.36, 0.16), D, rot=_frame((0, 1, -0.3), N), segs=14, rings=8)
        for k in range(3):
            Q, NQ = surf(ctx, ctx.head_c, (sx * 0.85, 0.32 + 0.18 * k, 0.26 + 0.04 * k))
            m.sphere(Q + NQ * 0.1, 0.045, "NeonYellow", cls="neon", segs=8, rings=6)
    # black spots
    for core, d, r in (((0, 0.25, 1.2), (-0.5, 0.5, 0.75), 0.16), ((0, 0.25, 1.2), (0.45, 0.2, 0.9), 0.13),
                       ((0, 0.25, 1.2), (0.15, 0.85, 0.5), 0.15), ((0, 0.25, 1.2), (-0.85, 0.1, 0.25), 0.12),
                       ((0, 0.25, 1.2), (0.9, 0.45, 0.1), 0.14), ((0, 0.25, 1.2), (-0.3, 0.95, 0.0), 0.11),
                       ((0, 0.25, 1.2), (0.7, -0.5, 0.2), 0.1), ((0, -0.72, 2.12), (0.1, 0.4, 1.0), 0.08)):
        P, N = surf(ctx, core, d)
        decal(m, ctx, P, N, (r, r * 0.8), "Black", flat=0.2, segs=8)
    for sx in (-1, 1):
        P, N = surf(ctx, ctx.head_c, head_dir(80, sx * 75))
        decal(m, ctx, P, N, (0.1, 0.08), "Black", flat=0.2, segs=10)
    # neon dorsolateral stripes from behind the eyes to the rump
    for sx in (-1, 1):
        neon_line(m, surf_line(ctx, (0, 0.2, 1.25), (sx * 0.62, -0.55, 0.75), (sx * 0.5, 0.95, -0.05), n=8,
                               lift=0.01), 0.04, "NeonYellow")
    # front legs: elbows out, braced on splayed clawed toe pads
    for sx in (-1, 1):
        sh, el, wr = Vector((sx * 0.52, -0.68, 1.32)), Vector((sx * 1.06, -0.86, 0.8)), Vector((sx * 0.92, -1.26, 0.14))
        _ell(m, sh, el, 0.19, 0.19, D, pad=0.08, segs=12, rings=8)
        m.tube([el, el.lerp(wr, 0.5), wr], [0.15, 0.12, 0.1], D, sides=10)
        m.sphere(el, 0.15, D, segs=12, rings=8)
        spike(m, el + Vector((sx * 0.08, 0.05, 0)), (sx * 0.6, 0.8, 0.1), 0.06, 0.28, "Black")
        m.torus(el.lerp(wr, 0.5), 0.122, 0.024, "NeonYellow", rot=align(wr - el), segs=14, rsegs=5, cls="neon")
        _pads(m, wr + Vector((0, 0, -0.07)), (sx * 0.35, -1, 0), 3, 0.36, 0.055, D, "Black", spread=0.6)
    # folded hind legs: big thigh forward, shin back, long foot forward
    for sx in (-1, 1):
        hip, knee, ank = Vector((sx * 0.62, 0.74, 0.72)), Vector((sx * 1.26, -0.16, 0.74)), Vector((sx * 1.16, 0.88, 0.28))
        thigh = _ell(m, hip, knee, 0.36, 0.38, D, pad=0.2, segs=16, rings=10)
        tctx = Ctx(bvh=m.bvh([thigh]))
        for d, r in (((sx, -0.5, 0.6), 0.11), ((sx * 0.6, 0.4, 1), 0.09)):
            P, N = surf(tctx, (hip + knee) / 2, d)
            decal(m, tctx, P, N, (r, r * 0.8), "Black", flat=0.2, segs=10)
        m.tube([knee, knee.lerp(ank, 0.5) + Vector((sx * 0.05, 0, 0)), ank], [0.25, 0.2, 0.14], D, sides=12)
        m.sphere(knee, 0.25, D, segs=12, rings=8)
        spike(m, knee + Vector((sx * 0.08, -0.12, 0.05)), (sx * 0.3, -0.75, 0.5), 0.08, 0.32, "Black")
        m.torus(knee.lerp(ank, 0.45), 0.2, 0.028, "NeonYellow", rot=align(ank - knee), segs=16, rsegs=5, cls="neon")
        foot0 = ank + Vector((sx * 0.06, -0.25, -0.18))
        m.tube([ank, foot0], [0.13, 0.1], D, sides=10)
        _pads(m, foot0, (sx * 0.25, -1, 0), 4, 0.62, 0.06, D, "Black", spread=0.32)
    # toxic spines down the back (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for i, t in enumerate((20, 42, 64, 86)):
            d = Vector((0, math.sin(math.radians(t)), math.cos(math.radians(t))))
            P, N = surf(ctx, (0, 0.25, 1.2), d)
            spike(m, P - N * 0.04, (N + Vector((0, 0.7, 0.2))).normalized(), 0.1 - 0.01 * i, 0.42 - 0.05 * i, D)
    ctx.spine = [((0, 0.25, 1.2), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (18, 42, 66, 90)]
    ctx.back_l = ((0, 0.3, 1.2), (-0.8, 0.55, 0.6))
    ctx.back_r = ((0, 0.3, 1.2), (0.8, 0.55, 0.6))
    ctx.wings = ((0, -0.05, 1.5), (0, 0.35, 1))
    ctx.tail = ((0, 0.3, 0.9), (0, 1, -0.15))
    ctx.glow_spots = [((0, 0.25, 1.2), (-1, 0.1, 0.0)), ((0, 0.25, 1.2), (1, 0.1, 0.0)),
                      ((0, 0.25, 1.2), (-0.5, 0.8, 0.4)), ((0, 0.25, 1.2), (0.5, 0.8, 0.4))]
    ctx.horn_ang = (40, 70)
    ctx.eyes3 = [(30, 0), (44, -28), (44, 28)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (6, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Mantis (Rare, power 22): tall upright mantis, serrated scythe arms, glowing compound eyes
# --------------------------------------------------------------------------
def _scythe(m, knee, tip_dir, back_dir, length, color, tooth_color="Bone", width=0.2, sx=1):
    """Flat curved scythe blade from `knee` along tip_dir, its spine bulging toward back_dir,
    the cutting edge serrated with teeth."""
    ax, ay = Vector(tip_dir).normalized(), Vector(back_dir).normalized()
    ay = (ay - ax * ay.dot(ax)).normalized()
    ay = Matrix.Rotation(math.radians(sx * 50), 3, ax) @ ay    # turn the flat of the blade to face out-front
    outer, inner = [], []
    n = 9
    for i in range(n + 1):
        t = i / n
        x = length * t
        curl = -0.55 * width * t ** 2.2          # the tip hooks toward the cutting edge
        outer.append((x, width * (0.55 + 0.25 * math.sin(math.pi * t)) * (1 - t) ** 0.7 + curl))
        inner.append((x, -width * 0.45 * (1 - t) ** 1.2 + curl))
    poly = outer + list(reversed(inner[1:-1]))
    _flat(m, knee, ax, ay, poly, 0.07, color, bevel=0.015)
    edge = [Vector(knee) + ax * x + ay * (y - 0.01) for x, y in inner[1:]]
    m.tube(edge, taper(len(edge), 0.03, 0.012), "NeonGreen", sides=6, cls="neon")
    for i in range(1, n - 1):                     # saw teeth along the cutting edge
        x, y = inner[i]
        p = Vector(knee) + ax * x + ay * y
        d = (-ay * 1.0 - ax * 0.35).normalized()
        m.cone(p - d * 0.02, 0.04, 0.14 * (1.15 - 0.5 * i / n), tooth_color, rot=align(d), segs=4, smooth=False)


def body_mantis(m):
    n0 = len(m.parts)
    C, D, L = "Mantis", "MantisDark", "MantisLight"
    abd, apts, arr = _smooth_tube(m, [(0, 0.15, 1.3), (0, 0.75, 1.12), (0, 1.45, 1.02), (0, 1.98, 1.18)],
                                  [0.25, 0.46, 0.4, 0.1], C, n=4, sides=16)
    thorax = m.sphere((0, 0.12, 1.32), (0.28, 0.42, 0.27), C, segs=16, rings=10)
    pro, ppts, prr = _smooth_tube(m, [(0, 0.0, 1.38), (0, -0.2, 1.92), (0, -0.36, 2.48), (0, -0.44, 2.82)],
                                  [0.22, 0.16, 0.2, 0.16], C, n=3, sides=12)
    head = m.sphere((0, -0.54, 3.04), (0.58, 0.26, 0.4), C, rot=(-12, 0, 0), segs=18, rings=12)
    for v in head.data.vertices:                    # triangle head: wide on top, pointed jaw below
        f = max(0.0, (3.12 - v.co.z) / 0.46)
        v.co.x *= max(0.16, 1.0 - 0.8 * f)
    bulges = [m.sphere((sx * 0.45, -0.57, 3.2), (0.2, 0.18, 0.21), C, rot=(0, sx * -20, 0), segs=14, rings=10)
              for sx in (-1, 1)]
    shell = [abd, thorax, pro, head] + bulges
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -0.54, 3.08)), head_r=0.45, s=0.75, foot=(0, 0.25, 1.35, 1.55), waist_z=1.3,
              waist_c=(0, 0.25))
    # abdomen segments
    for i in range(3, len(apts) - 2, 2):
        t = (apts[i + 1] - apts[i - 1]).normalized()
        m.torus(apts[i], arr[i] * 0.98, 0.028, D, rot=align(t), segs=20, rsegs=5)
    # prothorax: ridge rings and serrated side edges
    for i in (2, 5):
        t = (ppts[i + 1] - ppts[i - 1]).normalized()
        m.torus(ppts[i], prr[i] * 1.0, 0.03, D, rot=align(t), segs=14, rsegs=5)
    for sx in (-1, 1):
        for i in (3, 5, 7):
            t = (ppts[i + 1] - ppts[i - 1]).normalized()
            side = t.cross(Vector((1, 0, 0))).cross(t).normalized() * sx
            spike(m, ppts[i] + side * prr[i] * 0.85, (side + UP * 0.3).normalized(), 0.04, 0.13, D, sides=4)
    # big glowing compound eyes, a dark brow plate, antennae, mandibles
    for sx in (-1, 1):
        P, N = surf(ctx, Vector((sx * 0.45, -0.57, 3.2)), (sx * 0.5, -0.85, 0.15))
        fierce_eye(m, ctx, P, N, 0.17, sx, iris="NeonGreen", style="glow", lid=D, fwd=0.45, tilt=26, sink=0.3)
        brow = [Vector((sx * 0.08, -0.74, 3.12)), Vector((sx * 0.28, -0.74, 3.32)), Vector((sx * 0.55, -0.62, 3.4))]
        m.tube(catmull(brow, 2), [0.04, 0.065, 0.065, 0.05, 0.03], D, sides=6)
        ant = catmull([(sx * 0.07, -0.68, 3.32), (sx * 0.16, -0.64, 3.66), (sx * 0.4, -0.37, 3.98),
                       (sx * 0.72, 0.03, 4.08)], 3)
        m.tube(ant, taper(len(ant), 0.035, 0.012), D, sides=6)
        claw(m, Vector((sx * 0.07, -0.68, 2.7)), (sx * 0.3, -0.6, -1), 0.22, 0.045, "Claw", bend=(-sx, 0, 0))
    m.sphere((0, -0.62, 2.78), (0.09, 0.06, 0.09), D, segs=10, rings=6)
    # pointed head crest (a hat trait replaces it)
    with body_slot(m, "hat"):
        P, N = surf(ctx, ctx.head_c, (0, 0.3, 1))
        _flat(m, P - N * 0.05, (0, 0.45, 1), (0, 1, -0.4),
              [(-0.04, -0.12), (0.5, -0.05), (0.62, 0.2), (0.3, 0.12), (0.0, 0.18)], 0.06, D, bevel=0.015)
    # raptorial forelegs: coxa down, femur raised with spines, serrated scythe blade
    for sx in (-1, 1):
        sh = Vector((sx * 0.16, -0.36, 2.4))
        el = Vector((sx * 0.5, -0.64, 1.98))
        kn = Vector((sx * 0.7, -0.98, 2.84))
        m.tube([sh, sh.lerp(el, 0.5), el], [0.13, 0.12, 0.1], C, sides=10)
        m.sphere(el, 0.11, D, segs=10, rings=6)
        fem = [el, el.lerp(kn, 0.5) + Vector((sx * 0.03, -0.05, 0)), kn]
        m.tube(fem, [0.1, 0.14, 0.1], C, sides=10)
        m.sphere(kn, 0.1, D, segs=10, rings=6)
        for k in range(4):                          # femur spines along the inner edge
            p = el.lerp(kn, 0.2 + 0.18 * k)
            spike(m, p + Vector((0, 0.06, -0.05)), (0, 0.6, -1), 0.035, 0.17 + 0.03 * (k % 2), "Bone", sides=4)
        P = el.lerp(kn, 0.4) + Vector((-sx * 0.11, 0, 0))
        m.sphere(P, (0.035, 0.08, 0.08), "NeonGreen", cls="neon", segs=8, rings=6)
        _scythe(m, kn, (sx * 0.22, -0.5, -1), (0, -1, 0.45), 1.12, D, width=0.3, sx=sx)
    # four walking legs, knees high
    for sx in (-1, 1):
        for hip, knee, foot in (((sx * 0.18, 0.05, 1.22), (sx * 0.8, -0.3, 1.7), (sx * 1.12, -0.7, 0.07)),
                                ((sx * 0.18, 0.32, 1.2), (sx * 0.84, 0.8, 1.66), (sx * 1.1, 1.3, 0.07))):
            leg(m, hip, knee, foot, 0.09, C, toes=2, toe_len=0.16, claw_color="Claw", sides=8,
                toe_dir=(sx * 0.3, -1 if foot[1] < 0.5 else 0.6, 0))
    # folded wings hugging the top of the abdomen (the Wings trait replaces them)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            cols = []
            nu, nv = 10, 5
            for i in range(nu + 1):
                u = i / nu
                y = 0.08 + 1.8 * u
                half = 0.12 + 0.88 * math.sin(math.pi * min(1.0, 0.12 + 0.88 * u) ** 1.3) * (1 - 0.15 * u)
                col = []
                for j in range(nv + 1):
                    v = j / nv
                    ang = math.radians(sx * (-14 + 92 * v * half))
                    d = Vector((math.sin(ang), 0.0, math.cos(ang)))
                    P, N = surf(ctx, (0, y, 1.1), d)
                    col.append(P + N * (0.045 + (0.03 if sx > 0 else 0.0) * (1 - v)))
                cols.append(col)
            _sheet(m, cols, D, thick=0.035)
            vein = [cols[i][2] + UP * 0.03 for i in range(1, nu)]
            m.tube(vein, 0.016, L, sides=5)
    ctx.spine = [((0, y, 1.1), (0, 0.15, 1)) for y in (0.35, 0.8, 1.25, 1.7)]
    ctx.back_l = ((0, 0.7, 1.1), (-0.9, 0.2, 0.6))
    ctx.back_r = ((0, 0.7, 1.1), (0.9, 0.2, 0.6))
    ctx.wings = ((0, 0.0, 1.6), (0, 0.6, 1))
    ctx.tail = ((0, 1.85, 1.12), (0, 1, 0.1))
    ctx.glow_spots = [((0, 0.9, 1.1), (-1, 0, 0.1)), ((0, 0.9, 1.1), (1, 0, 0.1)),
                      ((0, -0.2, 1.9), (-1, -0.3, 0)), ((0, -0.2, 1.9), (1, -0.3, 0))]
    ctx.horn_ang = (30, 52)
    ctx.eyes3 = [(16, 0), (26, -36), (26, 36)]
    ctx.antenna_ang = (10, 0)
    ctx.hat_ang = (6, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Shark (Rare, power 30): walking land shark, open toothy jaw, gills, clawed fin-arms
# --------------------------------------------------------------------------
def _dleg(m, hip, knee, ankle, ball, r, color, toes=3, toe_len=0.3, claw_color="Claw", fwd=None, joint=None):
    """Digitigrade leg: thigh forward to the knee, shin back to the ankle, long foot to the toes."""
    hip, knee, ankle, ball = Vector(hip), Vector(knee), Vector(ankle), Vector(ball)
    _ell(m, hip, knee, r * 1.25, r * 1.3, color, pad=r * 0.6, segs=14, rings=10)
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.85, r * 0.72, r * 0.55], color, sides=10)
    m.tube([ankle, ankle.lerp(ball, 0.5), ball], [r * 0.55, r * 0.5, r * 0.5], color, sides=10)
    for p, rr in ((knee, r * 0.88), (ankle, r * 0.56), (ball, r * 0.55)):
        m.sphere(p, rr, joint or color, segs=10, rings=6)
    f = Vector(fwd).normalized() if fwd else FWD
    side = f.cross(UP).normalized()
    for k in range(toes):
        a = (k - (toes - 1) / 2) * 0.5
        d = (f + side * a).normalized()
        tip = ball + d * toe_len
        tip.z = r * 0.35
        m.tube([ball, tip], [r * 0.42, r * 0.32], color, sides=8)
        claw(m, tip, (d - UP * 0.3).normalized(), toe_len * 0.75, r * 0.3, claw_color, sides=6)


def body_shark(m):
    n0 = len(m.parts)
    C, D, L = "Shark", "SharkDark", "SharkLight"
    torso = m.sphere((0, 0.05, 1.9), (0.74, 0.66, 1.1), C, rot=(18, 0, 0), segs=22, rings=14)
    belly = m.sphere((0, -0.08, 1.82), (0.6, 0.6, 1.0), L, rot=(18, 0, 0), segs=20, rings=12)
    for ob in (torso, belly):                        # broad shoulders, narrower hips
        for v in ob.data.vertices:
            v.co.x *= 0.86 + 0.2 * max(-1.0, min(1.0, (v.co.z - 1.9) / 1.1))
    nape = _ell(m, (0, -0.25, 3.02), (0, 0.42, 2.25), 0.5, 0.42, C, pad=0.1, segs=16, rings=10)
    head = m.sphere((0, -0.52, 3.02), (0.6, 1.0, 0.52), C, rot=(-4, 0, 0), segs=22, rings=14)
    for v in head.data.vertices:                     # long pointed snout, flatter underside
        f = max(0.0, (-0.4 - v.co.y) / 1.1)
        k = 1.0 - 0.55 * f ** 1.5
        v.co.x *= k
        v.co.z = 3.04 + (v.co.z - 3.04) * (k if v.co.z > 3.04 else k * 0.7)
        v.co.z += 0.12 * f * f
    shell = [torso, belly, head, nape]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -0.5, 3.06)), head_r=0.55, s=0.9, foot=(0, 0.1, 1.05, 1.15), waist_z=1.45,
              waist_c=(0, 0.05))
    hb = m.bvh([head])
    # open jaw: tooth rows under the snout, a hinged lower jaw, a dark throat
    def under(x, y):
        hit = hb.ray_cast(Vector((x, y, 0.5)), Vector((0, 0, 1)), 10.0)[0]
        return hit if hit is not None else Vector((x, y, 2.75))
    arc = []
    for i in range(11):
        u = -1 + 2 * i / 10
        arc.append(under(0.44 * math.sin(u * math.pi / 2), -0.36 - 0.74 * math.cos(u * math.pi / 2)))
    m.sphere((0, -0.58, 2.55), (0.37, 0.42, 0.26), "Maw", rot=(-20, 0, 0), segs=16, rings=10)
    m.tube([p + Vector((0, 0.02, 0.0)) for p in arc], 0.07, "Gum", sides=8)
    teeth_row(m, arc[1:-1], (0, -0.15, -1), 0.19)
    teeth_row(m, [p + Vector((-p.x * 0.16, 0.13, 0.02)) for p in arc[2:-2]], (0, 0.2, -1), 0.13)
    low = []
    for i in range(11):
        u = -1 + 2 * i / 10
        cu = 1 - abs(u) ** 1.25
        low.append(Vector((0.44 * u, -0.36 - 0.68 * cu, 2.5 - 0.4 * cu)))
    m.tube(low, [0.1] + [0.13] * 9 + [0.1], C, sides=10)
    m.tube([p + Vector((0, 0.03, -0.07)) for p in low[1:-1]], [0.1] + [0.115] * 7 + [0.1], L, sides=8)
    m.sphere((0, -0.6, 2.32), (0.32, 0.36, 0.1), L, rot=(-28, 0, 0), segs=14, rings=8)
    m.sphere((0, -0.58, 2.4), (0.27, 0.3, 0.07), "Gum", rot=(-28, 0, 0), segs=12, rings=6)
    for i, p in enumerate(low[1:-1]):
        d = Vector((-p.x * 0.5, 0.2, 1)).normalized()
        m.cone(p + Vector((0, 0, 0.07)), 0.065, 0.2 if i % 2 == 0 else 0.15, "Bone", rot=align(d), segs=4,
               smooth=False)
    # small cold eyes with a heavy lid, a jagged scar across the right eye
    for sx in (-1, 1):
        P, N = surf(ctx, ctx.head_c, head_dir(76, sx * 46))
        m.sphere(P - N * 0.065, (0.14, 0.14, 0.05), D, rot=align(N), segs=12, rings=6)
        fierce_eye(m, ctx, P, N, 0.095, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.35, tilt=18)
    scar = []
    for th, ph in ((50, 34), (66, 44), (84, 52), (98, 60)):
        P, N = surf(ctx, ctx.head_c, head_dir(th, ph))
        scar.append(P + N * 0.012)
    m.tube(catmull(scar, 2), [0.01, 0.02, 0.026, 0.028, 0.028, 0.024, 0.01], L, sides=6)
    # gill slits
    for sx in (-1, 1):
        for k in range(4):
            a = math.radians(sx * (62 + 11 * k))
            d0 = Vector((math.sin(a), -math.cos(a), 0.75))
            d1 = Vector((math.sin(a), -math.cos(a), 0.15))
            pts = surf_line(ctx, (0, 0.0, 2.0), d0, d1, n=4, lift=0.01)
            m.tube(pts, [0.02, 0.035, 0.035, 0.02], D, sides=6)
    # dorsal fin with a dark tip (the Spikes trait replaces it)
    with body_slot(m, "spine"):
        P1, N1 = surf(ctx, (0, 0.05, 1.9), (0, 1, 0.15))
        P2, N2 = surf(ctx, (0, 0.05, 1.9), (0, 0.85, 0.8))
        a, b = P1 - N1 * 0.12, P2 - N2 * 0.12
        tip = b + Vector((0, 0.72, 0.62))
        mid = a.lerp(b, 0.35) + Vector((0, 0.35, 0.18))
        fin = [(a.y, a.z), (b.y, b.z), ((b.y + tip.y) / 2 - 0.05, (b.z + tip.z) / 2 + 0.06), (tip.y, tip.z),
               (mid.y + 0.22, mid.z + 0.22), (mid.y, mid.z)]
        _flat(m, (0, 0, 0), (0, 1, 0), (0, 0, 1), fin, 0.13, C, bevel=0.035)
        t0 = tip.lerp(b, 0.3)
        t1 = tip.lerp(mid, 0.3)
        _flat(m, (0, 0, 0), (0, 1, 0), (0, 0, 1), [(t0.y, t0.z), (tip.y, tip.z), (t1.y, t1.z)], 0.14, D, bevel=0.03)
    # pectoral fins as clawed arms
    for sx in (-1, 1):
        P, N = surf(ctx, (0, 0.0, 2.3), (sx, -0.15, 0.0))
        root = P - N * 0.14
        m.sphere(root + N * 0.05, (0.26, 0.32, 0.3), C, segs=14, rings=8)
        ax = Vector((sx * 0.6, -0.5, -0.7)).normalized()
        ay = Vector((sx * 0.5, 0.85, 0.3))
        fin = [(-0.05, -0.2), (0.3, -0.22), (0.8, -0.14), (1.12, -0.02), (1.0, 0.14), (0.66, 0.32), (0.32, 0.5),
               (0.0, 0.42)]
        _flat(m, root, ax, ay, fin, 0.13, C, bevel=0.04)
        tipp = root + ax * 1.06
        for k, o in enumerate((-0.09, 0.0, 0.09)):
            claw(m, tipp + Vector((sx * 0.02, o - 0.03, 0.02)), (ax + Vector((0, -0.3 + o, 0))).normalized(), 0.22,
                 0.04, "Claw", bend=(0, -0.4, -1))
    # digitigrade legs
    for sx in (-1, 1):
        _dleg(m, (sx * 0.38, 0.18, 1.12), (sx * 0.5, -0.32, 0.72), (sx * 0.52, 0.16, 0.3),
              (sx * 0.52, -0.22, 0.1), 0.22, C, toes=3, toe_len=0.3, fwd=(sx * 0.15, -1, 0))
    # tail with a crescent caudal fin (Tail traits replace it)
    with body_slot(m, "tail"):
        pts = catmull([(0, 0.35, 1.15), (0, 0.85, 0.85), (0, 1.35, 0.58), (0, 1.7, 0.5)], 3)
        m.tube(pts, taper(len(pts), 0.38, 0.1), C, sides=14)
        e = pts[-1]
        fin = [(e.y - 0.12, e.z - 0.04), (e.y + 0.25, e.z + 0.35), (e.y + 0.55, e.z + 0.92), (e.y + 0.42, e.z + 0.3),
               (e.y + 0.34, e.z + 0.02), (e.y + 0.4, e.z - 0.3), (e.y + 0.3, e.z - 0.42), (e.y + 0.05, e.z - 0.12)]
        _flat(m, (0, 0, 0), (0, 1, 0), (0, 0, 1), fin, 0.1, C, bevel=0.03)
    ctx.spine = [((0, 0.05, 1.86), (0, 1, z)) for z in (0.95, 0.55, 0.15, -0.25)]
    ctx.back_l = ((0, 0.05, 1.9), (-0.75, 0.75, 0.3))
    ctx.back_r = ((0, 0.05, 1.9), (0.75, 0.75, 0.3))
    ctx.wings = ((0, 0.0, 2.35), (0, 1, 0.35))
    ctx.tail = ((0, 0.1, 1.15), (0, 1, -0.2))
    ctx.glow_spots = [((0, 0.05, 1.7), (-1, 0.1, 0.0)), ((0, 0.05, 1.7), (1, 0.1, 0.0)),
                      ((0, 0.05, 2.0), (-0.6, 0.8, 0.2)), ((0, 0.05, 2.0), (0.6, 0.8, 0.2))]
    ctx.horn_ang = (34, 62)
    ctx.eyes3 = [(22, 0), (34, -34), (34, 34)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (14, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Bat (Rare, power 40): crouched vampire bat, raised leathery wings, huge ears, fangs
# --------------------------------------------------------------------------
def _resample(poly, k):
    """k points spaced evenly by arc length along a polyline."""
    poly = [Vector(p) for p in poly]
    seg = [(poly[i + 1] - poly[i]).length for i in range(len(poly) - 1)]
    tot = sum(seg)
    out = []
    for j in range(k):
        d = tot * j / (k - 1)
        i = 0
        while i < len(seg) - 1 and d > seg[i]:
            d -= seg[i]
            i += 1
        out.append(poly[i].lerp(poly[i + 1], min(1.0, d / seg[i]) if seg[i] > 1e-9 else 0.0))
    return out


def _sample(pts, s):
    f = s * (len(pts) - 1)
    i = min(int(f), len(pts) - 2)
    return pts[i].lerp(pts[i + 1], f - i)


def _wing_membrane(m, ctrls, sags, color, thick=0.045, steps=4, k=7, s0=0.05):
    """Leathery membrane spanned between finger polylines that all start at the wrist.
    sags[i] = how far the edge between finger i and i+1 scallops in toward the wrist."""
    R = [_resample(c, 12) for c in ctrls]
    cols = []
    for i in range(len(R) - 1):
        for q in range(steps + (1 if i == len(R) - 2 else 0)):
            t = q / steps
            sag = sags[i] * math.sin(math.pi * t)
            col = []
            for j in range(k):
                sj = s0 + (1 - s0) * (j / (k - 1)) * (1 - sag)
                col.append(_sample(R[i], sj).lerp(_sample(R[i + 1], sj), t))
            cols.append(col)
    return _sheet(m, cols, color, thick=thick)


def body_bat(m):
    n0 = len(m.parts)
    C, D, L, W = "Vamp", "VampDark", "VampLight", "Membrane"
    H = Vector((0, -0.5, 2.06))                       # head centre
    torso = m.sphere((0, 0.12, 1.3), (0.56, 0.52, 0.78), C, rot=(30, 0, 0), segs=20, rings=12)
    for v in torso.data.vertices:                    # broad hunched shoulders, lean waist
        v.co.x *= 0.82 + 0.24 * max(-1.0, min(1.0, (v.co.z - 1.3) / 0.8))
    head = m.sphere(H, (0.48, 0.44, 0.43), C, segs=20, rings=12)
    snout = m.sphere(H + Vector((0, -0.4, -0.12)), (0.26, 0.2, 0.2), C, rot=(-10, 0, 0), segs=16, rings=10)
    neck = _ell(m, H + Vector((0, 0.15, -0.1)), (0, 0.05, 1.6), 0.36, 0.34, C, segs=14, rings=8)
    shell = [torso, head, snout, neck]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=H.copy(), head_r=0.48, s=0.85, foot=(0, 0.05, 1.15, 1.05), waist_z=1.05,
              waist_c=(0, 0.2))
    # darker chest and a high spiky fur collar framing the head
    P, N = surf(ctx, (0, 0.1, 1.35), (0, -1, 0.1))
    m.sphere(P - N * 0.16, (0.38, 0.26, 0.5), D, rot=_frame((0, 0.45, 1), (0, -1, 0)), segs=14, rings=8)
    for a in (-110, -80, -50, -20, 20, 50, 80, 110):
        t = math.radians(a)
        d = Vector((math.sin(t), 0.35, math.cos(t) * 0.5)).normalized()
        P, N = surf(ctx, (0, 0.0, 1.75), d)
        spike(m, P - N * 0.08, (N * 0.5 + Vector((0, 0.25, 0.9))).normalized(), 0.12, 0.48 - 0.1 * abs(a) / 110, L)
    # leaf nose, snarling mouth, big fangs
    sn = H + Vector((0, -0.4, -0.12))
    m.sphere(sn + Vector((0, -0.17, 0.06)), (0.12, 0.06, 0.08), D, segs=12, rings=6)
    for sx in (-1, 1):
        m.sphere(sn + Vector((sx * 0.05, -0.22, 0.06)), (0.03, 0.02, 0.025), "Black", segs=8, rings=4)
    _flat(m, sn + Vector((0, -0.15, 0.11)), (1, 0, 0), (0, 0.2, 1),
          [(-0.07, 0), (0.07, 0), (0.02, 0.2), (0, 0.27), (-0.02, 0.2)], 0.04, D, bevel=0.01)
    m.sphere(sn + Vector((0, -0.04, -0.14)), (0.21, 0.12, 0.08), "Maw", rot=(-15, 0, 0), segs=14, rings=8)
    m.sphere(sn + Vector((0, 0.0, -0.2)), (0.16, 0.12, 0.05), D, rot=(-15, 0, 0), segs=12, rings=6)
    for sx in (-1, 1):
        fang(m, sn + Vector((sx * 0.1, -0.12, -0.08)), (sx * 0.05, -0.3, -1), 0.26, 0.048, "Bone", bend=(0, 0.3, 0))
        fang(m, sn + Vector((sx * 0.15, -0.04, -0.2)), (0, -0.3, 1), 0.1, 0.03, "Bone")
    teeth_row(m, [sn + Vector((x, -0.13, -0.07)) for x in (-0.04, 0.04)], (0, 0, -1), 0.07)
    # glowing red eyes under a heavy brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 74, sx * 36)
        fierce_eye(m, ctx, P, N, 0.1, sx, iris="NeonRed", style="glow", lid=D, fwd=0.55, tilt=22)
    brow_ridge(m, ctx, 0.2, H.z + 0.1, 0.13, D)
    # huge pointed ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 32, sx * 60)
        base = P - N * 0.08
        up = Vector((sx * 0.4, 0.15, 1)).normalized()
        side = Vector((sx, -0.25, -sx * 0.4)).normalized()
        ear = [(-0.28, 0.0), (0.3, 0.0), (0.36, 0.34), (0.22, 0.82), (0.05, 1.32), (-0.08, 0.9), (-0.22, 0.66),
               (-0.3, 0.32)]
        _flat(m, base, side, up, ear, 0.08, C, bevel=0.025)
        az = side.cross(up).normalized()
        if az.y > 0:
            az = -az
        _flat(m, base + az * 0.045 + up * 0.08, side, up, [(x * 0.66, y * 0.8) for x, y in ear], 0.03, W)
        for f in (-0.09, 0.09):
            m.tube([base + az * 0.07 + side * f + up * 0.22, base + az * 0.07 + side * (f * 0.5) + up * 0.75], 0.02,
                   D, sides=5)
    # crouched hind legs with hooked feet
    for sx in (-1, 1):
        hip, knee, foot = Vector((sx * 0.42, 0.35, 0.8)), Vector((sx * 0.72, 0.0, 0.62)), Vector((sx * 0.5, -0.3, 0.04))
        _ell(m, hip, knee, 0.22, 0.24, C, pad=0.12, segs=14, rings=8)
        m.tube([knee, knee.lerp(foot, 0.5), foot + UP * 0.08], [0.13, 0.1, 0.08], D, sides=10)
        m.sphere(foot + UP * 0.08, (0.12, 0.15, 0.08), D, segs=10, rings=6)
        for k in range(4):
            a = (k - 1.5) * 0.35
            d = Vector((math.sin(a) + sx * 0.2, -math.cos(a), 0)).normalized()
            claw(m, foot + UP * 0.08 + d * 0.08, (d - UP * 0.2).normalized(), 0.2, 0.035, "Claw")
    # wings raised like a cape: arm bones, thumb claws, finger bones, membrane (Wings traits replace them)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            sh = Vector((sx * 0.48, 0.12, 1.86))
            el = Vector((sx * 1.0, 0.32, 2.5))
            wr = Vector((sx * 1.5, 0.12, 3.12))
            tips = [Vector((sx * 2.18, 0.22, 2.62)), Vector((sx * 2.12, 0.48, 1.62)), Vector((sx * 1.6, 0.52, 0.72))]
            mids = [wr.lerp(tips[0], 0.5) + Vector((0, -0.05, 0.22)), wr.lerp(tips[1], 0.5) + Vector((sx * 0.12, -0.02, 0.1)),
                    wr.lerp(tips[2], 0.5) + Vector((sx * 0.14, 0.0, 0.0))]
            ank = Vector((sx * 0.62, 0.35, 0.55))
            ctrls = [[wr, mids[k], tips[k]] for k in range(3)]
            ctrls.append([wr, wr.lerp(ank, 0.5) + Vector((sx * 0.1, 0.05, 0)), ank])
            ctrls.append([wr, el, sh])
            _wing_membrane(m, ctrls, [0.2, 0.2, 0.16, 0.0], W, thick=0.045)
            m.tube([sh, sh.lerp(el, 0.5), el], [0.14, 0.12, 0.1], C, sides=10)
            m.tube([el, el.lerp(wr, 0.5), wr], [0.1, 0.08, 0.07], C, sides=10)
            m.sphere(el, 0.11, C, segs=10, rings=6)
            m.sphere(wr, 0.09, D, segs=10, rings=6)
            for k in range(3):
                m.tube([wr, mids[k], tips[k]], [0.055, 0.04, 0.02], D, sides=6)
                m.sphere(mids[k], 0.045, D, segs=8, rings=4)
            thumb = wr + Vector((sx * 0.05, -0.12, 0.12))
            m.tube([wr, thumb], [0.06, 0.05], D, sides=6)
            claw(m, thumb, (sx * 0.1, -0.6, 0.6), 0.26, 0.055, "Claw", bend=(0, -1, -0.4))
            claw(m, tips[0], (sx * 0.8, -0.1, -0.4), 0.14, 0.03, "Claw")
    ctx.spine = [((0, 0.15, 1.35), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (25, 50, 75, 100)]
    ctx.back_l = ((0, 0.15, 1.3), (-0.7, 0.75, 0.3))
    ctx.back_r = ((0, 0.15, 1.3), (0.7, 0.75, 0.3))
    ctx.wings = ((0, 0.1, 1.75), (0, 1, 0.45))
    ctx.tail = ((0, 0.2, 0.85), (0, 1, -0.25))
    ctx.glow_spots = [((0, 0.15, 1.2), (-1, 0.1, -0.2)), ((0, 0.15, 1.2), (1, 0.1, -0.2)),
                      ((0, 0.15, 1.5), (-0.6, 0.8, 0.2)), ((0, 0.15, 1.5), (0.6, 0.8, 0.2))]
    ctx.horn_ang = (52, 24)
    ctx.eyes3 = [(30, 0), (42, -26), (42, 26)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (6, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Worm (Epic, power 100): armoured sandworm rearing out of the sand, round maw of teeth
# --------------------------------------------------------------------------
def _arc_plate(m, c, t, back, r, half_ang, half_len, color, thick=0.08, flare=0.12, nu=7, nv=3):
    """Curved armour plate wrapped around an axis (centre c, tangent t) on the side `back`,
    its front (head-side) edge flaring out."""
    t = Vector(t).normalized()
    b = (Vector(back) - t * Vector(back).dot(t)).normalized()
    sd = t.cross(b).normalized()
    cols = []
    for i in range(nu + 1):
        a = math.radians(-half_ang + 2 * half_ang * i / nu)
        radial = b * math.cos(a) + sd * math.sin(a)
        col = []
        for j in range(nv + 1):
            v = -1 + 2 * j / nv
            rr = r * (1.0 + flare * (v + 1) / 2) * (1 - 0.06 * abs(math.sin(a)))
            col.append(Vector(c) + t * (v * half_len) + radial * rr)
        cols.append(col)
    return _sheet(m, cols, color, thick=thick)


def body_worm(m):
    n0 = len(m.parts)
    C, D, L = "Dune", "DuneDark", "DuneLight"
    ctrl = [(0, 0.66, -0.3), (0, 0.5, 0.7), (0, 0.14, 1.6), (0, -0.1, 2.36), (0, -0.52, 2.86), (0, -0.98, 2.88)]
    pts = catmull(ctrl, 4)
    rr = [v.x for v in catmull([Vector((r, 0, 0)) for r in (0.9, 0.86, 0.76, 0.68, 0.66, 0.7)], 4)]
    core = m.tube(pts[:-4], rr[:-4], D, sides=20)
    clamp_z(core, 0.0)
    tang = [(pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized() for i in range(len(pts))]
    shell = [core]
    # body segments: a band per segment with a heavy dark plate over the back
    seg = []
    for i in range(2, len(pts) - 2, 2):
        r = rr[i]
        prof = [(r * 0.96, -0.17), (r * 1.06, -0.08), (r * 1.12, 0.08), (r * 1.13, 0.13), (r * 0.98, 0.16)]
        ob = m.lathe(prof, C, loc=pts[i], rot=align(tang[i]), segs=20, cap_top=False, cap_bottom=False)
        shell.append(ob)
        seg.append(i)
    e, te = pts[-1], tang[-1]
    hc = m.lathe([(0.6, -0.42), (0.78, -0.2), (0.88, 0.02), (0.86, 0.12), (0.74, 0.16)], C, loc=e - te * 0.12,
                 rot=align(te), segs=24, cap_top=False)
    shell.append(hc)
    for ob in shell:
        clamp_z(ob, 0.0)
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=e - te * 0.38, head_r=0.72, s=1.0, foot=(0, 0.35, 1.45, 1.45), waist_z=1.15,
              waist_c=(0, 0.4))
    def back_of(i):
        bk = Vector((0, 1, 0.25))
        return (bk - tang[i] * bk.dot(tang[i])).normalized()
    for k, i in enumerate(seg):
        _arc_plate(m, pts[i] + tang[i] * 0.02, tang[i], back_of(i), rr[i] * 1.17, 75, 0.17, D, thick=0.07)
    for i in seg[2:]:                                # molten seams glowing between the upper segments
        j = i - 1
        m.torus(pts[j], rr[j] * 1.02, 0.045, "NeonOrange", rot=align(tang[j]), segs=20, rsegs=5, cls="neon")
    # the maw: a gum funnel ringed with teeth, glowing throat
    mc = e + te * 0.04
    t1, t2 = tangent_frame(te)
    funnel = m.lathe([(0, -0.6), (0.72, -0.5), (0.74, 0.0), (0.66, 0.03), (0.45, -0.1), (0.24, -0.3), (0.0, -0.42)],
                     "Gum", loc=mc, rot=align(te), segs=24)
    ctx.bvh = m.bvh(shell + [funnel])                # trait rays must not slip into the open maw
    m.torus(mc + te * 0.02, 0.7, 0.085, D, rot=align(te), segs=28, rsegs=8)
    m.sphere(mc - te * 0.4, 0.17, "Maw", segs=12, rings=8)
    m.sphere(mc - te * 0.34, 0.1, "NeonOrange", cls="neon", segs=12, rings=8)
    for ring, (rad, depth, nt, size) in enumerate(((0.58, 0.0, 14, 0.24), (0.42, 0.11, 11, 0.2),
                                                   (0.27, 0.25, 8, 0.15))):
        for k in range(nt):
            a = 2 * math.pi * (k + 0.5 * ring) / nt
            radial = t1 * math.cos(a) + t2 * math.sin(a)
            p = mc + radial * rad - te * depth
            d = (-radial * 0.8 + te * 0.35).normalized()
            m.cone(p - d * 0.04, size * 0.34, size, "Bone", rot=align(d), segs=5, smooth=False)
    # armoured jaw plates around the maw, hooked inward
    for k in range(4):
        a = math.radians(45 + 90 * k)
        radial = (t1 * math.cos(a) + t2 * math.sin(a)).normalized()
        base = mc + radial * 0.72 - te * 0.2
        out = (radial * 0.3 + te * 0.95).normalized()
        petal = [(-0.26, 0.0), (0.26, 0.0), (0.24, 0.34), (0.12, 0.66), (0.02, 0.8), (-0.1, 0.62), (-0.22, 0.3)]
        side = te.cross(radial).normalized()
        _flat(m, base, side, out, petal, 0.1, D, bevel=0.035)
        claw(m, base + out * 0.72 - radial * 0.02, (out * 0.3 - radial).normalized(), 0.32, 0.065, "Bone",
             bend=-te)
    # a small ring of glowing eyes over the maw (the Extra Eyes trait replaces them)
    with body_slot(m, "eyes"):
        for k in range(5):
            a = math.radians(50 + 20 * k)
            radial = t1 * math.cos(a) + t2 * math.sin(a)
            if radial.z < 0:
                radial = -radial
            P, N = surf(ctx, mc - te * 0.35, (radial * 0.8 + te * 0.4).normalized())
            m.sphere(P + N * 0.01, (0.075, 0.075, 0.045), "Black", rot=align(N), segs=10, rings=6)
            m.sphere(P + N * 0.04, (0.052, 0.052, 0.03), "NeonOrange", rot=align(N), cls="neon", segs=10, rings=6)
    # back spikes on the plates (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for i in seg[1:]:
            bk = back_of(i)
            P, N = surf(ctx, pts[i], bk)
            P = pts[i] + bk * rr[i] * 1.22
            spike(m, P, (bk - tang[i] * 0.35).normalized(), 0.13, 0.62 - 0.22 * (i / len(pts)), "BoneDark", sides=5)
            for sx in (-1, 1):
                sd = (bk * 0.6 + Vector((sx, 0, 0))).normalized()
                sd = (sd - tang[i] * sd.dot(tang[i])).normalized()
                spike(m, pts[i] + sd * rr[i] * 1.2, (sd - tang[i] * 0.3).normalized(), 0.07, 0.25, "BoneDark", sides=4)
    # sand mound and rocks where it bursts out of the ground
    with body_slot(m, "ground"):
        mound = m.lathe([(0, 0.0), (1.5, 0.0), (1.3, 0.1), (1.05, 0.26), (0.9, 0.34), (0.6, 0.32), (0, 0.32)], L,
                        loc=(0, 0.6, 0), segs=28)
        for v in mound.data.vertices:
            a = math.atan2(v.co.y - 0.6, v.co.x)
            if v.co.z > 0.01:
                v.co.z *= 1.0 + 0.35 * math.sin(3 * a) + 0.2 * math.sin(5 * a + 1)
        for k, (a, r) in enumerate(((10, 0.26), (115, 0.2), (160, 0.3), (230, 0.22), (300, 0.27))):
            t = math.radians(a)
            ob = m.ico((math.cos(t) * 1.15, 0.6 + math.sin(t) * 1.15, 0.1), (r, r * 0.85, r * 0.8), D, rot=(0, 15, a),
                       subdiv=1)
            clamp_z(ob, 0.0)
    # the tail breaking the sand behind it (Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 1.5, -0.1), (0, 1.66, 0.5), (0, 1.98, 0.92), (0, 2.32, 0.98)], 3)
        tob = m.tube(tp, taper(len(tp), 0.36, 0.06), C, sides=14)
        clamp_z(tob, 0.0)
        for i in range(1, len(tp) - 2, 2):
            tt = (tp[i + 1] - tp[i - 1]).normalized()
            r = 0.36 - 0.3 * i / (len(tp) - 1)
            m.torus(tp[i], r, 0.04, D, rot=align(tt), segs=16, rsegs=5)
            spike(m, tp[i] + Vector((0, 0.0, r * 0.9)), (0, 0.3, 1), 0.07, 0.26, "BoneDark", sides=4)
        ob = m.ico((0, 1.45, 0.06), (0.48, 0.42, 0.16), L, subdiv=1)
        clamp_z(ob, 0.0)
    ctx.spine = [(pts[i], back_of(i)) for i in (5, 9, 13, 17)]
    ctx.back_l = (pts[8], (-0.8, 0.6, 0.2))
    ctx.back_r = (pts[8], (0.8, 0.6, 0.2))
    ctx.wings = (pts[13], (0, 0.85, 0.5))
    ctx.tail = (pts[4], (0, 1, -0.1))
    ctx.glow_spots = [(pts[6], (-1, 0, 0.1)), (pts[6], (1, 0, 0.1)), (pts[11], (-1, -0.3, 0)), (pts[11], (1, -0.3, 0))]
    ctx.horn_ang = (30, 55)
    ctx.eyes3 = [(30, 0), (37, -30), (37, 30)]
    ctx.antenna_ang = (10, 0)
    ctx.hat_ang = (8, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Yeti (Epic, power 130): hulking hunched yeti, dark horns, ice-crystal shoulder armour
# --------------------------------------------------------------------------
def _tufts(m, pts_dirs, r, h, color, sides=4):
    """Angular fur tufts: small clusters of hard spikes."""
    for P, d in pts_dirs:
        d = Vector(d).normalized()
        t1, t2 = tangent_frame(d)
        spike(m, P, d, r, h, color, sides=sides)
        spike(m, P + t1 * r * 0.9, (d + t1 * 0.45).normalized(), r * 0.75, h * 0.7, color, sides=sides)
        spike(m, P - t1 * r * 0.9, (d - t1 * 0.45).normalized(), r * 0.75, h * 0.7, color, sides=sides)


def body_yeti(m):
    n0 = len(m.parts)
    C, D, L = "Frost", "FrostDark", "FrostLight"
    H = Vector((0, -0.74, 2.56))
    chest = m.sphere((0, 0.02, 2.05), (1.02, 0.78, 0.9), C, rot=(24, 0, 0), segs=24, rings=14)
    for v in chest.data.vertices:                    # massive shoulders, narrower belly
        v.co.x *= 0.84 + 0.22 * max(-1.0, min(1.0, (v.co.z - 2.0) / 0.9))
    hips = m.sphere((0, 0.26, 1.2), (0.74, 0.6, 0.62), C, segs=20, rings=12)
    head = m.sphere(H, (0.47, 0.44, 0.44), C, segs=20, rings=12)
    jaw = m.sphere(H + Vector((0, -0.12, -0.26)), (0.36, 0.32, 0.2), D, rot=(-12, 0, 0), segs=16, rings=10)
    shell = [chest, hips, head, jaw]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=H.copy(), head_r=0.46, s=1.05, foot=(0, 0.0, 1.6, 1.35), waist_z=1.3, waist_c=(0, 0.2))
    # dark face mask, deep brow, glowing eyes, snarl with fangs and tusks
    P, N = surf(ctx, H, (0, -1, 0.05))
    m.sphere(P - N * 0.12, (0.38, 0.17, 0.3), D, rot=_frame((1, 0, 0), N), segs=16, rings=10)
    for sx in (-1, 1):
        P, N = surf(ctx, H, head_dir(86, sx * 30))
        fierce_eye(m, ctx, P + N * 0.06, N, 0.085, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.6, tilt=24)
    for sx in (-1, 1):                               # heavy dark brow ridge, inner end low, fur above
        pts = [H + Vector((sx * 0.03, -0.5, 0.1)), H + Vector((sx * 0.2, -0.47, 0.19)),
               H + Vector((sx * 0.38, -0.36, 0.24))]
        m.tube(catmull(pts, 2), [0.06, 0.085, 0.09, 0.075, 0.045], D, sides=8)
        _tufts(m, [(H + Vector((sx * 0.3, -0.3, 0.3)), (sx * 0.6, -0.2, 0.8))], 0.07, 0.24, L)
    m.sphere(H + Vector((0, -0.48, -0.06)), (0.09, 0.06, 0.06), "Black", segs=10, rings=6)
    mo = H + Vector((0, -0.43, -0.25))
    m.sphere(mo, (0.26, 0.09, 0.1), "Maw", rot=(-10, 0, 0), segs=14, rings=8)
    for sx in (-1, 1):
        fang(m, mo + Vector((sx * 0.13, -0.03, 0.06)), (0, -0.2, -1), 0.17, 0.04, "Bone")
        fang(m, mo + Vector((sx * 0.21, -0.01, -0.07)), (sx * 0.15, -0.25, 1), 0.27, 0.055, "Bone", bend=(sx, 0, 0))
    teeth_row(m, [mo + Vector((x, -0.06, 0.07)) for x in (-0.07, 0.0, 0.07)], (0, 0, -1), 0.08)
    teeth_row(m, [mo + Vector((x, -0.06, -0.07)) for x in (-0.1, -0.035, 0.035, 0.1)], (0, 0, 1), 0.07)
    _tufts(m, [(H + Vector((sx * 0.3, -0.25, -0.38)), (sx * 0.4, -0.3, -1)) for sx in (-1, 1)] +
           [(H + Vector((0, -0.3, -0.42)), (0, -0.3, -1))], 0.07, 0.22, L)
    # dark curved horns (a Horns trait replaces them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 40, sx * 68)
            horn(m, P - N * 0.06, (sx * 1.0, 0.15, 0.45), 0.95, 0.13, "Obsidian", curl=(sx * -0.2, -0.6, 0.8),
                 amount=0.75, ridges=3, ridge_color="ObsidianLight")
    # head fur crest
    _tufts(m, [surf(ctx, H, (0, 0.2, 1)), surf(ctx, H, (0, 0.6, 0.8))], 0.08, 0.26, C)
    # shaggy angular fur over the shoulders and back
    core = Vector((0, 0.02, 2.05))
    for a, el in ((-70, 55), (-40, 70), (0, 80), (40, 70), (70, 55), (-55, 30), (55, 30), (-20, 40), (20, 40)):
        t, e = math.radians(a), math.radians(el)
        d = Vector((math.sin(t) * math.cos(e), 0.55 * math.cos(t) * math.cos(e) + 0.35, math.sin(e)))
        P, N = surf(ctx, core, d)
        _tufts(m, [(P - N * 0.05, (N + Vector((0, 0.6, 0.1))).normalized())], 0.1, 0.34, L if a % 40 else C)
    # ice-crystal shoulder armour
    for sx in (-1, 1):
        P, N = surf(ctx, core, (sx, -0.1, 0.62))
        m.ico(P + N * 0.02, (0.56, 0.5, 0.28), "IceBlue", rot=_frame((0, 1, 0), N), subdiv=1)
        m.ico(P + N * 0.14 + Vector((sx * 0.05, -0.05, 0)), (0.4, 0.36, 0.18), "Ice", rot=_frame((0, 1, 0.2), N),
              subdiv=1)
        t1, t2 = tangent_frame(N)
        for k, (o1, o2, r, h, col) in enumerate(((0.0, 0.0, 0.16, 0.78, "Ice"), (0.24, 0.14, 0.12, 0.55, "IceBlue"),
                                                 (-0.2, 0.17, 0.12, 0.62, "NeonCyan"), (0.12, -0.24, 0.1, 0.45, "Ice"),
                                                 (-0.2, -0.18, 0.1, 0.4, "IceBlue"), (0.3, -0.05, 0.08, 0.36, "NeonCyan"))):
            base = P + t1 * o1 + t2 * o2
            d = (N * 1.0 + t1 * o1 * 1.6 + t2 * o2 * 1.6 + Vector((sx * 0.25, 0, 0.25))).normalized()
            m.crystal(base, r, h, col, rot=align(d, roll=20 * k), sides=6, cls="neon" if col.startswith("Neon") else "paint")
    # shaggy flanks
    for sx in (-1, 1):
        for d in ((sx, 0.1, -0.2), (sx, 0.5, 0.1), (sx * 0.7, 0.7, -0.5)):
            P, N = surf(ctx, (0, 0.15, 1.5), d)
            _tufts(m, [(P - N * 0.05, (N + Vector((0, 0.3, -0.6))).normalized())], 0.09, 0.28, C)
    # long heavy arms reaching down to big clawed hands
    for sx in (-1, 1):
        sh, el, wr = Vector((sx * 0.98, -0.12, 2.25)), Vector((sx * 1.42, 0.02, 1.38)), Vector((sx * 1.3, -0.42, 0.62))
        _ell(m, sh, el, 0.36, 0.38, C, pad=0.2, segs=16, rings=10)
        m.tube([el, el.lerp(wr, 0.5) + Vector((sx * 0.04, 0, 0)), wr], [0.32, 0.34, 0.26], C, sides=14)
        m.sphere(el, 0.31, C, segs=14, rings=8)
        _tufts(m, [(el + Vector((sx * 0.22, 0.18, 0.0)), (sx * 0.5, 0.8, 0.1)),
                   (el + Vector((sx * 0.05, 0.28, 0.2)), (sx * 0.2, 1, 0.3)),
                   (sh.lerp(el, 0.5) + Vector((sx * 0.3, 0.1, 0)), (sx * 1, 0.4, 0.2))], 0.1, 0.32, L)
        # ice bracer on the forearm
        fa = el.lerp(wr, 0.55)
        ax = (wr - el).normalized()
        for k in range(5):
            a = math.radians(-100 + 50 * k)
            t1, t2 = tangent_frame(ax)
            radial = (t1 * math.cos(a) + t2 * math.sin(a))
            if radial.x * sx < -0.3:
                continue
            m.ico(fa + radial * 0.33, (0.17, 0.12, 0.24), "IceBlue" if k % 2 else "Ice",
                  rot=_frame(ax, radial), subdiv=1)
        out = Vector((sx, 0.1, 0.25)).normalized()
        m.crystal(fa + out * 0.34, 0.09, 0.42, "NeonCyan", rot=align((out + ax * -0.4).normalized()), sides=5,
                  cls="neon")
        m.crystal(fa + out * 0.32 + ax * 0.16, 0.08, 0.32, "Ice", rot=align((out - ax * 0.1).normalized()), sides=5)
        hand = wr + Vector((sx * 0.02, -0.12, -0.28))
        m.sphere(hand, (0.28, 0.3, 0.24), D, segs=14, rings=8)
        for k in range(4):
            a = (k - 1.5) * 0.32
            d = Vector((math.sin(a) + sx * 0.1, -math.cos(a), 0)).normalized()
            kn = hand + d * 0.22 + Vector((0, 0, -0.08))
            m.sphere(kn, 0.09, D, segs=10, rings=6)
            claw(m, kn + d * 0.05, (d - UP * 0.55).normalized(), 0.34, 0.06, "Claw", bend=(0, 0, -1))
    # short thick legs, big dark feet
    for sx in (-1, 1):
        hip, knee, foot = Vector((sx * 0.5, 0.3, 1.02)), Vector((sx * 0.66, 0.02, 0.58)), Vector((sx * 0.62, 0.08, 0.0))
        _ell(m, hip, knee, 0.34, 0.36, C, pad=0.18, segs=14, rings=10)
        m.tube([knee, knee.lerp(foot, 0.5), foot + UP * 0.14], [0.27, 0.25, 0.22], C, sides=12)
        f = foot + Vector((0, -0.1, 0.11))
        m.sphere(f, (0.27, 0.36, 0.13), D, segs=14, rings=8)
        for k in range(3):
            a = (k - 1) * 0.4
            d = Vector((math.sin(a), -math.cos(a), 0)).normalized()
            claw(m, f + d * 0.3 + UP * 0.02, (d - UP * 0.3).normalized(), 0.18, 0.045, "Claw")
        _tufts(m, [(knee + Vector((sx * 0.2, -0.12, -0.05)), (sx * 0.6, -0.4, -0.5))], 0.08, 0.22, L)
    # ice shards along the spine (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for i, t in enumerate((28, 50, 72, 94)):
            d = Vector((0, math.sin(math.radians(t)), math.cos(math.radians(t))))
            P, N = surf(ctx, core, d)
            m.crystal(P - N * 0.06, 0.12 - 0.015 * i, 0.55 - 0.08 * i, "IceBlue" if i % 2 else "Ice",
                      rot=align((N + Vector((0, 0.5, 0.3))).normalized(), roll=30 * i), sides=5)
    ctx.spine = [(core, (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (25, 48, 72, 96)]
    ctx.back_l = (core, (-0.7, 0.75, 0.35))
    ctx.back_r = (core, (0.7, 0.75, 0.35))
    ctx.wings = ((0, 0.05, 2.2), (0, 0.85, 0.55))
    ctx.tail = ((0, 0.25, 1.1), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0.1, 1.5), (-1, -0.1, 0.1)), ((0, 0.1, 1.5), (1, -0.1, 0.1)),
                      ((0, 0.05, 2.0), (-0.6, 0.8, 0.3)), ((0, 0.05, 2.0), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (40, 68)
    ctx.eyes3 = [(26, 0), (36, -36), (36, 36)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    _ground(m, n0)
    return ctx


BODIES = dict(Wolf=body_wolf, Frog=body_frog, Mantis=body_mantis, Shark=body_shark, Bat=body_bat,
              Worm=body_worm, Yeti=body_yeti)
BODY_DESC = dict(
    Wolf="Epic, power 60 - dire wolf with a spiked mane, glowing eyes, shoulder plates and neon scars",
    Frog="Rare, power 15 - crouched poison-dart frog with slit eyes, toxin glands, black spots and neon stripes",
    Mantis="Rare, power 22 - tall mantis with serrated scythe arms, a triangle head and glowing compound eyes",
    Shark="Rare, power 30 - land shark on two clawed legs, open jaw with rows of teeth, gills and a scar",
    Bat="Rare, power 40 - crouched vampire bat with raised leathery wings, huge ears, fangs and red glowing eyes",
    Worm="Epic, power 100 - armoured sandworm rearing out of the sand, round maw ringed with teeth, back spikes",
    Yeti="Epic, power 130 - hulking horned yeti with ice-crystal shoulder armour, long clawed arms and glowing eyes",
)
