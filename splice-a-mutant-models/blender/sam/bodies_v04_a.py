"""
v0.4 roster expansion, bodies set A (the low tiers):
    Common    Ant, Gecko, Mole
    Uncommon  Hornet, Piranha, Porcupine
    Rare      Owl, Cobra

Cool-creature style (see the v0.3 section of mutant_base.py): small fierce eyes (slit or glowing),
fangs, claws, horns, armour plates, sharp spikes, deep colours with a few neon accents. No blush,
no smiles. Concepts, palettes and walk families: NEW_BODIES in roster_v04.py.
Every body follows the BODY CONTRACT at the top of mutant_base.py. Limb helpers keep the names the
rig tool looks for (_insect_leg, _leg, _dleg, _moth_wing, _feather_wing).
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, smoothstep, circle_poly, star_poly, swatch_uv
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, head_dir, decal,
                          tangent_frame, clamp_z, body_slot)
from .bodies_tier_d import _feather_wing, _wing_axes, _blade_poly


# --------------------------------------------------------------------------
# shared helpers
# --------------------------------------------------------------------------
def _hit(tree, core, d):
    """surf() on any ray-cast tree (one head or one part, not the whole shell)."""
    return surf(Ctx(bvh=tree), core, d)


def _ground(m, start=0):
    """Nothing may poke below the ground plane: flatten tips that dip under z = 0."""
    for ob in m.parts[start:]:
        clamp_z(ob, 0.0)


def _ell(m, a, b, rx, ry, color, pad=0.0, segs=16, rings=10, roll=0.0, cls="paint"):
    """Ellipsoid stretched from point a to point b (a limb muscle, a fin root, ...)."""
    a, b = Vector(a), Vector(b)
    d = b - a
    return m.sphere((a + b) / 2, (rx, ry, d.length / 2 + pad), color, rot=align(d, roll), segs=segs, rings=rings,
                    cls=cls)


def _basis(x, y):
    """Rotation whose local X = x and local Y lies in the (x, y) plane (local Z = x cross y)."""
    x = Vector(x).normalized()
    z = x.cross(Vector(y)).normalized()
    y = z.cross(x).normalized()
    return Matrix((x, y, z)).transposed()


def _flat(m, poly, depth, color, root, ex, ey, bevel=0.0, cls="paint", alpha=1.0):
    """Extrude a 2D polygon (x along ex, y along ey) standing at root."""
    return m.extrude(poly, depth, color, loc=Vector(root), rot=_basis(ex, ey), bevel=bevel, cls=cls, alpha=alpha)


def _smooth_poly(ctrl, n=4):
    """Closed smooth outline through the control points."""
    pts = [Vector((x, y, 0)) for x, y in ctrl]
    loop = catmull(pts + [pts[0]], n)[:-1]
    return [(p.x, p.y) for p in loop]


def _smooth_tube(m, ctrl, radii, color, n=4, sides=16, caps=True, cls="paint", sx=1.0, sy=1.0):
    """Tube along a catmull curve through ctrl with catmull-interpolated radii (one per control point)."""
    pts = catmull([Vector(p) for p in ctrl], n)
    rr = [v.x for v in catmull([Vector((r, 0, 0)) for r in radii], n)]
    ob = m.tube(pts, rr, color, sides=sides, caps=caps, cls=cls, sx=sx, sy=sy)
    return ob, pts, rr


def _recolor(ob, pick):
    """Repaint single faces of a palette part: pick(centre, normal) -> palette name or None."""
    me = ob.data
    uv = me.uv_layers.active.data
    for f in me.polygons:
        col = pick(f.center, f.normal)
        if col:
            u = swatch_uv(col)
            for li in f.loop_indices:
                uv[li].uv = u


def _sheet(m, grid, color, thick=0.05, cls="paint", alpha=1.0):
    """Thick curved sheet from a grid of points (list of columns, each a list of Vectors of the same length)."""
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
    return m._emit(bm, color, cls, alpha, True)


def _hash(i, seed=0):
    x = math.sin(i * 12.9898 + seed * 78.233 + 0.5) * 43758.5453
    return x - math.floor(x)


def _bead_chain(m, pts, r, color, joint=None, sides=7):
    """Segmented feeler / tarsus: one short tube per segment with a bead at every joint."""
    pts = [Vector(p) for p in pts]
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        ra, rb = r[i], r[i + 1]
        m.tube([a, a.lerp(b, 0.5), b], [ra, max(ra, rb) * 1.12, rb], color, sides=sides)
        if 0 < i:
            m.sphere(a, ra * 1.25, joint or color, segs=6, rings=4)


def _insect_leg(m, hip, knee, ankle, foot, r, color, dark, claw_color="Claw", spurs=2, tarsi=3):
    """Thin jointed insect leg: coxa, femur up to the knee, tibia down to the ankle, a beaded tarsus on
    the ground ending in two hooked claws. Spurs on the tibia."""
    hip, knee, ankle, foot = map(Vector, (hip, knee, ankle, foot))
    m.sphere(hip, r * 1.5, dark, segs=8, rings=5)
    fe = catmull([hip, hip.lerp(knee, 0.5) + UP * 0.05, knee], 2)
    m.tube(fe, [r * 1.15, r * 1.35, r * 1.25, r * 1.05, r * 0.9], color, sides=8)
    m.sphere(knee, r * 1.0, dark, segs=8, rings=6)
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.85, r * 0.8, r * 0.62], dark, sides=8)
    tib = (ankle - knee).normalized()
    out = Vector((ankle.x - hip.x, ankle.y - hip.y, 0)).normalized()
    for k in range(spurs):
        q = knee.lerp(ankle, 0.35 + 0.4 * k / max(1, spurs - 1))
        spike(m, q + out * r * 0.5, (out * 0.8 - tib * 0.5 + UP * 0.2).normalized(), r * 0.42, r * 2.2, dark,
              sides=4)
    ts = [ankle.lerp(foot + UP * r * 0.55, k / tarsi) for k in range(tarsi + 1)]
    _bead_chain(m, ts, taper(tarsi + 1, r * 0.6, r * 0.42), dark, sides=6)
    d = Vector((foot.x - ankle.x, foot.y - ankle.y, 0))
    d = d.normalized() if d.length > 1e-6 else out
    side = d.cross(UP).normalized()
    for k in (-1, 1):
        claw(m, ts[-1] + d * r * 0.2, (d + side * k * 0.5 - UP * 0.3).normalized(), r * 2.2, r * 0.36,
             claw_color, bend=(0, 0, -1), sides=5)


def _leg(m, hip, knee, foot, r, color, toes=4, toe_len=0.26, toe_dir=None, spread=0.5, pad=None,
         claw_color="Claw", claw_len=None, joint=None, sides=10):
    """Limb from the hip (shoulder) through the knee (elbow) down to a foot on the ground, splayed toes.
    pad = palette colour of round sticky toe pads (gecko), else hooked claws."""
    hip, knee, foot = Vector(hip), Vector(knee), Vector(foot)
    _ell(m, hip, knee, r * 1.18, r * 1.12, color, pad=r * 0.45, segs=12, rings=8)
    m.sphere(knee, r * 0.88, joint or color, segs=10, rings=6)
    wrist = foot + UP * r * 0.55
    m.tube([knee, knee.lerp(wrist, 0.5), wrist], [r * 0.84, r * 0.72, r * 0.62], color, sides=sides)
    m.sphere(foot + UP * r * 0.4, (r * 0.8, r * 0.8, r * 0.48), color, segs=10, rings=6)
    if toe_dir is not None:
        fwd = Vector(toe_dir)
    else:
        fwd = Vector((foot.x - knee.x, foot.y - knee.y, 0))
        if fwd.length < 1e-3:
            fwd = FWD.copy()
    fwd = Vector((fwd.x, fwd.y, 0)).normalized()
    side = fwd.cross(UP).normalized()
    for k in range(toes):
        a = (k - (toes - 1) / 2) * spread
        d = (fwd + side * a).normalized()
        ln = toe_len * (1.0 - 0.15 * abs(k - (toes - 1) / 2))
        base = foot + UP * r * 0.35 + d * r * 0.4
        tip = foot + d * (r * 0.4 + ln)
        tip.z = r * 0.32 if pad else r * 0.4
        m.tube([base, base.lerp(tip, 0.5) + UP * r * 0.12, tip], [r * 0.34, r * 0.3, r * 0.26], color, sides=5)
        if pad:
            m.sphere(tip + d * r * 0.2 + UP * (-r * 0.12), (r * 0.46, r * 0.46, r * 0.16), pad, segs=8, rings=4)
            claw(m, tip + d * r * 0.5, (d - UP * 0.2).normalized(), r * 0.9, r * 0.12, claw_color, sides=4)
        else:
            claw(m, tip + d * r * 0.1, (d - UP * 0.25).normalized(), claw_len or ln * 0.85, r * 0.24, claw_color,
                 sides=5)


# --------------------------------------------------------------------------
# Ant (Common, power 1.2): soldier ant, wedge head, serrated mandibles, glowing acid sac
# --------------------------------------------------------------------------
def _mandible(m, base, sx, D, tooth="BoneDark"):
    """Huge curved, serrated mandible: a flattened blade sweeping forward and in, teeth on the inner edge."""
    base = Vector(base)
    ctrl = [base, base + Vector((sx * 0.2, -0.3, -0.1)), base + Vector((sx * 0.17, -0.64, -0.26)),
            base + Vector((-sx * 0.02, -0.88, -0.34)), base + Vector((-sx * 0.2, -0.95, -0.3))]
    pts = catmull(ctrl, 3)
    n = len(pts)
    rad = [0.14 * (1 - (i / (n - 1)) ** 1.5) + 0.012 for i in range(n)]
    cut = n - 4
    m.tube(pts[:cut + 1], rad[:cut + 1], D, sides=10, sy=0.45)
    m.tube(pts[cut:], rad[cut:], "Claw", sides=10, sy=0.45)
    m.sphere(base, (0.15, 0.15, 0.11), D, segs=10, rings=6)
    for i in range(2, n - 2):                        # serrated inner edge, the big teeth near the tip
        t = (pts[i + 1] - pts[i - 1]).normalized()
        inner = UP.cross(t).normalized()
        if inner.x * sx > 0:
            inner = -inner
        big = i >= n - 6 and i % 2 == 0
        h = 0.17 if big else 0.08
        m.cone(pts[i] + inner * rad[i] * 0.55, rad[i] * 0.45 + 0.02, h, tooth if big else "Claw",
               rot=align((inner + t * 0.4).normalized()), segs=4, smooth=False)
    return pts


def body_ant(m):
    n0 = len(m.parts)
    C, D, L = "Crimson", "CrimsonDark", "CrimsonLight"
    # --- shell: wedge head, humped thorax, two petiole nodes, big round gaster
    hc = Vector((0, -1.02, 1.92))
    head = m.sphere(hc, (0.66, 0.58, 0.52), C, rot=(-16, 0, 0), segs=24, rings=14)
    for v in head.data.vertices:                     # wedge: wide lobed crown, narrow jaw, a groove on top
        p = v.co - hc
        up = smoothstep((p.z + 0.2) / 0.6)
        p.x *= 0.78 + 0.32 * up
        f = smoothstep((-p.y - 0.1) / 0.45)
        if p.z < 0:
            p.z *= 1.0 - 0.3 * f
        b = smoothstep((p.y + 0.2) / 0.5)
        if p.z > 0:
            p.z -= 0.16 * math.exp(-(p.x / 0.16) ** 2) * (0.3 + 0.7 * b) * smoothstep(p.z / 0.3)
        v.co = hc + p
    neck = m.tube([(0, -0.6, 1.78), (0, -0.5, 1.74), (0, -0.38, 1.7)], [0.16, 0.15, 0.17], D, sides=10)
    tp = [Vector(p) for p in ((0, -0.46, 1.68), (0, -0.24, 1.84), (0, 0.0, 1.78), (0, 0.22, 1.68), (0, 0.36, 1.66))]
    thorax, tpts, trad = _smooth_tube(m, tp, [0.24, 0.32, 0.27, 0.24, 0.21], C, n=3, sides=16, sx=0.85)
    gc = Vector((0, 1.3, 1.45))
    gaster = m.sphere(gc, (0.76, 0.88, 0.7), C, rot=(-12, 0, 0), segs=24, rings=14)
    ga = Vector((0, 0.78, -0.62)).normalized()       # the acid window at the rear-bottom tip
    for v in gaster.data.vertices:
        p = v.co - gc
        k = p.dot(ga)
        if k > 0.6:
            v.co -= ga * (k - 0.6)
    shell = [head, thorax, gaster]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.58, s=0.85, foot=(0, 0.05, 1.5, 1.8), waist_z=1.12,
              waist_c=(0, 1.28))
    htree = m.bvh([head])
    # petiole: two spined nodes between the thorax and the gaster
    for y, z, r in ((0.5, 1.62, 0.16), (0.68, 1.54, 0.18)):
        m.sphere((0, y, z), (r * 0.95, r, r * 1.1), D, segs=12, rings=8)
    spike(m, (0, 0.5, 1.72), (0, 0.3, 1), 0.07, 0.24, D, sides=4)
    # acid sac glowing through a glass window at the gaster tip, acid veins and a drip
    tip = gc + ga * 0.6
    m.sphere(tip - ga * 0.03, (0.4, 0.4, 0.2), "NeonOrange", rot=align(ga), cls="neon", segs=16, rings=8)
    cap = m.sphere(tip, (0.45, 0.45, 0.15), "GlassTint", rot=align(ga), cls="glass", alpha=0.25, segs=18, rings=8)
    ctx.bvh = m.bvh(shell + [cap])
    m.torus(tip, 0.45, 0.04, D, rot=align(ga), segs=22, rsegs=6)
    for sx in (-1, 0, 1):
        vein = surf_line(ctx, gc, (sx * 0.5, 0.55, -0.7), (sx * 0.75, -0.1, -0.5), n=4, lift=0.005)
        m.tube(vein, [0.028, 0.024, 0.018, 0.01], "NeonOrange", sides=5, cls="neon")
    drip = tip + ga * 0.1 + Vector((0, 0.0, -0.05))
    m.tube([drip, drip + Vector((0, 0.02, -0.14))], [0.045, 0.035], "NeonOrange", sides=8, cls="neon")
    m.sphere(drip + Vector((0, 0.02, -0.2)), 0.055, "NeonOrange", segs=10, rings=6, cls="neon")
    # gaster armour: overlapping tergite bands with a pale rim, glossy streaks
    a = Vector((0, 0.98, 0.2)).normalized()
    for k, f in enumerate((-0.42, -0.08, 0.26)):
        c = gc + a * f * 0.88
        rr = math.sqrt(max(0.05, 1 - (f + 0.06) ** 2)) * 0.76
        m.torus(c, rr, 0.055, D, rot=align(a), scale=(1, 0.93, 1), segs=24, rsegs=5)
    for sx in (-1, 1):
        P, N = surf(ctx, gc, (sx * 0.45, -0.25, 0.85))
        decal(m, ctx, P, N, (0.07, 0.28), L, flat=0.12)
    # thorax armour: pronotum shield, side plates, propodeal spines
    for sx in (-1, 1):
        P, N = surf(ctx, (0, -0.25, 1.78), (sx * 0.6, -0.1, 0.8))
        plate(m, P, N, (0.2, 0.15), D, thick=0.06, sides=6, roll=sx * 20)
        P, N = surf(ctx, (0, 0.24, 1.68), (sx * 0.35, 0.35, 0.85))
        spike(m, P - N * 0.03, (sx * 0.3, 0.6, 1), 0.065, 0.36, D, sides=4)
    P, N = surf(ctx, (0, -0.25, 1.8), (0, -0.1, 1))
    plate(m, P, N, (0.2, 0.26), D, thick=0.06, sides=6)
    # the wedge head: frontal ridges (a scowl), dark groove, a scar, glowing compound eyes
    for sx in (-1, 1):
        ridge = []
        for k in range(6):
            t = k / 5.0
            P, N = _hit(htree, hc, (sx * (0.12 + 0.5 * t), -1.0 + 0.55 * t, 0.12 + 0.75 * t))
            ridge.append(P + N * 0.02)
        m.tube(ridge, [0.04, 0.06, 0.065, 0.06, 0.05, 0.03], D, sides=7)
    groove = surf_line(ctx, hc, (0, -0.4, 0.9), (0, 0.7, 0.75), n=6, lift=0.0)
    m.tube(groove, [0.02, 0.035, 0.04, 0.04, 0.035, 0.02], D, sides=6)
    for sx in (-1, 1):
        P, N = _hit(htree, hc, head_dir(80, sx * 64))
        m.sphere(P - N * 0.06, (0.18, 0.2, 0.07), "Black", rot=align(N), segs=12, rings=6)
        fierce_eye(m, ctx, P, N, 0.13, sx, iris="NeonOrange", style="glow", lid=D, fwd=0.5, tilt=22)
        # occipital spines on the back lobes
        Q, NQ = _hit(htree, hc, (sx * 0.55, 0.6, 0.6))
        spike(m, Q - NQ * 0.03, (NQ + Vector((0, 0.8, 0.4))).normalized(), 0.08, 0.34, D, sides=5)
        Q, NQ = _hit(htree, hc, (sx * 0.8, 0.3, 0.2))
        spike(m, Q - NQ * 0.03, (NQ + Vector((0, 0.6, 0.1))).normalized(), 0.055, 0.2, D, sides=4)
    scar = [_hit(htree, hc, d)[0] for d in ((-0.62, -0.55, 0.55), (-0.42, -0.42, 0.8), (-0.2, -0.2, 0.95))]
    m.tube(catmull(scar, 2), [0.012, 0.024, 0.028, 0.024, 0.012], L, sides=5)
    # huge serrated mandibles
    for sx in (-1, 1):
        _mandible(m, (sx * 0.27, -1.36, 1.7), sx, D)
    # elbowed antennae (the horn traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            s0 = Vector((sx * 0.2, -1.44, 2.02))
            el = Vector((sx * 0.52, -1.28, 2.82))
            m.sphere(s0, 0.08, D, segs=8, rings=5)
            m.tube([s0, s0.lerp(el, 0.5) + Vector((sx * 0.04, 0, 0)), el], [0.055, 0.05, 0.045], C, sides=7)
            fun = catmull([el, el + Vector((sx * 0.2, -0.3, 0.06)), el + Vector((sx * 0.34, -0.66, -0.06)),
                           el + Vector((sx * 0.36, -0.9, -0.28))], 2)
            _bead_chain(m, fun, taper(len(fun), 0.046, 0.038), D, sides=6)
            m.sphere(fun[-1] + Vector((sx * 0.01, -0.05, -0.04)), (0.065, 0.065, 0.1), D, segs=8, rings=5)
    # stinger under the acid window (the Tail traits replace it)
    with body_slot(m, "tail"):
        P, N = surf(ctx, gc, (0, 0.5, -0.85))
        m.cone(P - N * 0.04, 0.07, 0.3, "Claw", rot=align((N + Vector((0, 0.5, -0.2))).normalized()), segs=6,
               smooth=False)
    # six hooked legs
    for sx in (-1, 1):
        f = lambda p: Vector((sx * p[0], p[1], p[2]))
        for hip, knee, ankle, foot in (((0.17, -0.34, 1.6), (0.74, -0.86, 2.02), (1.0, -1.26, 0.36),
                                        (1.08, -1.52, 0.0)),
                                       ((0.2, -0.02, 1.58), (0.92, -0.1, 2.06), (1.32, -0.06, 0.36),
                                        (1.5, -0.02, 0.0)),
                                       ((0.18, 0.26, 1.56), (0.84, 0.64, 2.02), (1.18, 1.14, 0.36),
                                        (1.3, 1.44, 0.0))):
            _insect_leg(m, f(hip), f(knee), f(ankle), f(foot), 0.085, C, D)
    ctx.spine = [((0, -0.2, 1.65), (0, -0.05, 1)), ((0, 1.3, 1.45), (0, -0.4, 1)), ((0, 1.3, 1.45), (0, 0.15, 1)),
                 ((0, 1.3, 1.45), (0, 0.65, 0.8))]
    ctx.back_l = ((0, 1.3, 1.5), (-0.85, 0.15, 0.55))
    ctx.back_r = ((0, 1.3, 1.5), (0.85, 0.15, 0.55))
    ctx.wings = ((0, -0.1, 1.7), (0, 0.15, 1))
    ctx.tail = ((0, 1.3, 1.52), (0, 1, 0.2))
    ctx.glow_spots = [((0, 1.25, 1.45), (-1, -0.1, 0.1)), ((0, 1.25, 1.45), (1, -0.1, 0.1)),
                      ((0, 1.4, 1.45), (-0.7, 0.6, 0.3)), ((0, 1.4, 1.45), (0.7, 0.6, 0.3))]
    ctx.horn_ang = (40, 50)
    ctx.eyes3 = [(30, 0), (42, -32), (42, 32)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (12, 180)
    ctx.cosmic_side = -1
    _ground(m, n0)
    return ctx


def _tail_s(pts, c):
    """Arc length along a polyline to the point nearest c (for painting bands on a tube)."""
    best, acc, s_best = 1e9, 0.0, 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        ab = b - a
        L = ab.length
        t = 0.0 if L < 1e-9 else max(0.0, min(1.0, (c - a).dot(ab) / (L * L)))
        d = (c - (a + ab * t)).length
        if d < best:
            best, s_best = d, acc + L * t
        acc += L
    return s_best


# --------------------------------------------------------------------------
# Gecko (Common, power 1.8): sprawling gecko, wide flat head, lidless slit eyes, curled tail
# --------------------------------------------------------------------------
def body_gecko(m):
    n0 = len(m.parts)
    C, D, L = "Moss", "MossDark", "MossLight"
    # --- shell: a flat sprawling body sloping up to the shoulders, wide flat head on a short neck
    bp = [Vector(p) for p in ((0, 0.95, 0.6), (0, 0.6, 0.63), (0, 0.15, 0.7), (0, -0.3, 0.84), (0, -0.62, 0.98))]
    body, bpts, brad = _smooth_tube(m, bp, [0.3, 0.44, 0.5, 0.48, 0.38], C, n=3, sides=16, sx=1.22, sy=0.7)
    hc = Vector((0, -1.22, 1.32))
    head = m.sphere(hc, (0.58, 0.7, 0.34), C, rot=(-10, 0, 0), segs=24, rings=14)
    for v in head.data.vertices:                     # flat crown, wide jaw corners, a wedge snout
        p = v.co - hc
        if p.z > 0:
            p.z *= 0.8
        f = smoothstep((p.y + 0.1) / 0.5)
        p.x *= 1.0 + 0.14 * f
        g = smoothstep((-p.y - 0.15) / 0.5)
        p.x *= 1.0 - 0.34 * g
        if p.z > 0:
            p.z *= 1.0 - 0.3 * g
        v.co = hc + p
    neck = m.tube(catmull([(0, -0.55, 0.96), (0, -0.8, 1.11), (0, -0.98, 1.22)], 2), [0.36, 0.34, 0.33, 0.33, 0.34],
                  C, sides=16, sx=1.2, sy=0.85)
    shell = [body, head, neck]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.58, s=0.9, foot=(0, 0.1, 1.4, 1.65), waist_z=0.7, waist_c=(0, 0.15))
    htree = m.bvh([head])
    # dark crossbands over the back and the crown
    band = lambda c, n: D if n.z > 0.25 and math.sin(c.y * 8.5 + 0.6) > -0.1 else None
    _recolor(body, band)
    _recolor(neck, band)
    _recolor(head, lambda c, n: D if n.z > 0.45 and c.y > hc.y - 0.12 else None)
    # pale belly and throat
    m.sphere((0, 0.15, 0.5), (0.5, 0.78, 0.14), L, rot=(-10, 0, 0), segs=16, rings=8)
    m.sphere((0, -0.82, 0.97), (0.34, 0.36, 0.12), L, rot=(-24, 0, 0), segs=14, rings=8)
    m.sphere(hc + Vector((0, 0.12, -0.28)), (0.36, 0.36, 0.07), L, segs=12, rings=6)
    # wide mouth line with small teeth and two front fangs
    lip = []
    for k in range(11):
        u = -1 + 2 * k / 10
        P, N = _hit(htree, hc, head_dir(112 - 16 * (1 - u * u), u * 90))
        lip.append((P, N))
    m.tube([P + N * 0.01 for P, N in lip], [0.02] + [0.05] * 9 + [0.02], "Maw", sides=6)
    m.tube([P + N * 0.035 + UP * 0.045 for P, N in lip], [0.02] + [0.032] * 9 + [0.02], D, sides=6)
    teeth_row(m, [P + N * 0.025 + UP * 0.01 for P, N in lip[1:-1]], (0, 0, -1), 0.1, color="BoneDark", sides=4)
    for sx in (-1, 1):
        P, N = lip[5 + sx * 3]
        fang(m, P + N * 0.02 + UP * 0.02, (-sx * 0.2, -0.2, -1), 0.22, 0.042, "Bone")
    for sx in (-1, 1):
        P, N = _hit(htree, hc, (sx * 0.18, -1, 0.25))
        m.sphere(P, 0.03, "Black", segs=6, rings=4)
    # big lidless slit eyes on bony bumps, spiky brows
    for sx in (-1, 1):
        P, N = _hit(htree, hc, head_dir(70, sx * 60))
        m.sphere(P - N * 0.03, (0.21, 0.21, 0.12), C, rot=align(N), segs=14, rings=8)
        m.torus(P + N * 0.05, 0.155, 0.032, D, rot=align((N + FWD * 0.5).normalized()), segs=16, rsegs=5)
        fierce_eye(m, ctx, P + N * 0.08, N, 0.14, sx, iris="NeonYellow", style="slit", lid=None, fwd=0.6,
                   tilt=22, sink=0.2)
        brow = [_hit(htree, hc, head_dir(th, sx * ph)) for th, ph in ((60, 32), (52, 46), (50, 62), (56, 78))]
        m.tube([Q + NQ * 0.05 for Q, NQ in brow], [0.06, 0.085, 0.08, 0.04], D, sides=7)
        for k, (th, ph, h) in enumerate(((38, 44, 0.2), (36, 60, 0.26), (42, 76, 0.2))):
            Q, NQ = _hit(htree, hc, head_dir(th, sx * ph))
            spike(m, Q - NQ * 0.02, (NQ + Vector((sx * 0.2, 0.7, 0.3))).normalized(), 0.05, h, D, sides=4)
    for sx in (-1, 1):                               # spiky frill at the back of the jaw, a crown of horns
        for k, (th, ph) in enumerate(((88, 100), (100, 112), (76, 112))):
            Q, NQ = _hit(htree, hc, head_dir(th, sx * ph))
            spike(m, Q - NQ * 0.03, (NQ + Vector((0, 0.8, 0))).normalized(), 0.06, 0.24 - 0.04 * k, D, sides=4)
        for k, (th, ph, h) in enumerate(((52, 128, 0.36), (66, 116, 0.3), (40, 150, 0.32))):
            Q, NQ = _hit(htree, hc, head_dir(th, sx * ph))
            spike(m, Q - NQ * 0.04, (NQ * 0.6 + Vector((sx * 0.2, 0.9, 0.35))).normalized(), 0.075, h, "BoneDark",
                  sides=5)
    # dark crossbands and bumpy scales over the back
    for y in (-0.5, -0.05, 0.4, 0.8):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, y, 0.7), (sx * 0.55, 0, 1))
            decal(m, ctx, P, N, (0.2, 0.09), D, flat=0.18, segs=10)
    for k in range(14):
        y = -0.55 + 1.45 * _hash(k, 2)
        a = (_hash(k, 5) - 0.5) * 2.0
        P, N = surf(ctx, (0, y, 0.7), (a, 0.1, 1))
        m.sphere(P, 0.05 + 0.03 * _hash(k, 7), L if k % 3 else D, segs=6, rings=4)
    # glowing yellow spots along the flanks
    for sx in (-1, 1):
        for k, (y, z, r) in enumerate(((-0.42, 0.78, 0.075), (-0.08, 0.68, 0.065), (0.28, 0.6, 0.07),
                                       (0.62, 0.57, 0.055), (-0.25, 0.88, 0.045), (0.45, 0.7, 0.045))):
            P, N = surf(ctx, (0, y, z), (sx, 0, 0.35 if k < 4 else 0.9))
            decal(m, ctx, P, N, r, "NeonYellow", flat=0.3, cls="neon", segs=10)
    # ridge of small spikes down the back (the Spikes trait replaces the middle of it)
    rays = [((0, y, 0.7), (0, 0.1, 1)) for y in (-0.95, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75)]
    for i, (core, d) in enumerate(rays):
        P, N = surf(ctx, core, d) if i > 0 else _hit(htree, hc, (0, 0.6, 0.8))
        h = 0.26 - 0.012 * i
        if 2 <= i <= 6:
            continue
        spike(m, P - N * 0.03, (N + Vector((0, 0.7, 0))).normalized(), 0.07, h, D, sides=4)
    with body_slot(m, "spine"):
        for core, d in rays[2:7]:
            P, N = surf(ctx, core, d)
            spike(m, P - N * 0.03, (N + Vector((0, 0.7, 0))).normalized(), 0.08, 0.3, D, sides=4)
    # sprawled legs: elbows out, sticky round toe pads
    for sx in (-1, 1):
        f = lambda p: Vector((sx * p[0], p[1], p[2]))
        _leg(m, f((0.4, -0.4, 0.8)), f((1.02, -0.46, 0.86)), f((1.22, -0.8, 0.0)), 0.19, C, toes=5,
             toe_len=0.32, toe_dir=f((0.35, -1, 0)), spread=0.42, pad=L)
        _leg(m, f((0.4, 0.72, 0.6)), f((1.08, 0.74, 0.72)), f((1.34, 1.1, 0.0)), 0.2, C, toes=5,
             toe_len=0.34, toe_dir=f((0.6, 0.4, 0)), spread=0.42, pad=L)
        for kn, d in ((f((1.02, -0.46, 0.86)), f((0.5, 0.6, 0.6))), (f((1.08, 0.74, 0.72)), f((0.4, 0.8, 0.5)))):
            spike(m, kn, d, 0.07, 0.26, D, sides=4)

    # thick tail curled up in a spiral over the hips (the Tail traits replace it)
    with body_slot(m, "tail"):
        tc = [(0, 0.85, 0.58), (0, 1.42, 0.5), (0, 2.02, 0.78), (0, 2.32, 1.42), (0, 2.2, 2.18), (0, 1.76, 2.66),
              (0, 1.24, 2.64), (0, 0.92, 2.24), (0, 0.98, 1.82), (0, 1.34, 1.68), (0, 1.58, 1.98), (0, 1.42, 2.24)]
        tc = [(x, 0.85 + (y - 0.85) * 0.87, z) for x, y, z in tc]          # keep the depth under 4.6 studs
        tob, tpts, trad = _smooth_tube(m, tc, [0.34, 0.33, 0.3, 0.27, 0.24, 0.21, 0.18, 0.16, 0.13, 0.11, 0.08,
                                              0.03], C, n=3, sides=14)
        nt = len(tpts)
        _recolor(tob, lambda c, n: D if math.sin(_tail_s(tpts, c) * 10.0) > 0.0 else None)
        for i in range(2, nt - 4, 3):
            t = (tpts[i + 1] - tpts[i - 1]).normalized()
            out = t.cross(SIDE).normalized()
            if out.dot(Vector((0, 0.6, 0.8))) < 0 and i < nt * 0.55:
                out = -out
            elif i >= nt * 0.55 and out.dot(tpts[i] - Vector((0, 1.4, 2.0))) < 0:
                out = -out
            spike(m, tpts[i] + out * trad[i] * 0.8, (out + t * 0.4).normalized(), trad[i] * 0.3, trad[i] * 1.2, D,
                  sides=4)
        for i in (4, 10, 16):
            t = (tpts[i + 1] - tpts[i - 1]).normalized()
            for sx in (-1, 1):
                decal(m, ctx, tpts[i] + SIDE * sx * trad[i] * 0.95, SIDE * sx, trad[i] * 0.3, "NeonYellow", flat=0.3,
                      cls="neon", segs=10)
    ctx.spine = [((0, y, 0.7), (0, 0.15, 1)) for y in (-0.5, -0.15, 0.2, 0.55)]
    ctx.back_l = ((0, 0.1, 0.7), (-0.85, 0.1, 0.6))
    ctx.back_r = ((0, 0.1, 0.7), (0.85, 0.1, 0.6))
    ctx.wings = ((0, -0.3, 0.85), (0, 0.2, 1))
    ctx.tail = ((0, 0.85, 0.6), (0, 1, 0.0))
    ctx.glow_spots = [((0, -0.2, 0.75), (-1, 0, 0.3)), ((0, -0.2, 0.75), (1, 0, 0.3)),
                      ((0, 0.45, 0.62), (-1, 0, 0.4)), ((0, 0.45, 0.62), (1, 0, 0.4))]
    ctx.horn_ang = (40, 40)
    ctx.eyes3 = [(26, 0), (36, -28), (36, 28)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (14, 180)
    ctx.cosmic_side = -1
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Mole (Common, power 2.8): stocky upright star-nosed mole, shovel hands, bony skull plate
# --------------------------------------------------------------------------
def _cap_sheet(m, tree, c, xs, ys, width, color, lift=0.03, thick=0.09, up=UP):
    """Shield-shaped plate draped over the top of a part: a grid of downward ray hits over (x, y) offsets
    from c. width(v) (v 0 = front edge .. 1 = back edge) narrows the shield toward the back."""
    cols = []
    nx, ny = len(xs), len(ys)
    for i, x in enumerate(xs):
        col = []
        for j, y in enumerate(ys):
            v = j / (ny - 1)
            q = Vector(c) + Vector((x * width(v), y, 0))
            P, N = _hit(tree, q, up)
            col.append(P + N * lift)
        cols.append(col)
    return _sheet(m, cols, color, thick=thick)


def _shovel_hand(m, wrist, out, fwd, size, C, palm, claw_col="Bone", tip_col="Claw"):
    """Huge flat digging hand turned palm-out, five long bone claws raking forward and down."""
    wrist, out, fwd = Vector(wrist), Vector(out).normalized(), Vector(fwd).normalized()
    up = out.cross(fwd).normalized()
    if up.z < 0:
        up = -up
    fwd = up.cross(out).normalized()
    M = Matrix((fwd, up, out)).transposed()
    pc = wrist + fwd * 0.18 * size
    m.sphere(pc, (0.3 * size, 0.36 * size, 0.13 * size), C, rot=M, segs=16, rings=10)
    m.sphere(pc + out * 0.06 * size, (0.24 * size, 0.28 * size, 0.08 * size), palm, rot=M, segs=14, rings=8)
    for k in range(5):
        o = (k - 2) * 0.13 * size
        base = pc + fwd * 0.22 * size + up * o + out * 0.02 * size
        d = (fwd * 1.0 - up * 0.25 + up * (k - 2) * 0.08).normalized()
        ln = (0.5 - 0.06 * abs(k - 2)) * size
        knuckle = base + d * 0.04 * size
        m.sphere(knuckle, 0.07 * size, C, segs=8, rings=6)
        pts = catmull([base, base + d * ln * 0.5 - up * 0.02 * size, base + d * ln * 0.88 - up * 0.16 * size,
                       base + d * ln - up * 0.32 * size], 2)
        rad = taper(len(pts), 0.06 * size, 0.0, 1.0)
        m.tube(pts[:5], rad[:5], claw_col, sides=7)
        m.tube(pts[4:], rad[4:], tip_col, sides=7)


def body_mole(m):
    n0 = len(m.parts)
    C, D, L = "Graphite", "GraphiteDark", "BasaltLight"
    # --- shell: a stocky pear-shaped body, the head pushed forward with a long snout
    torso = m.sphere((0, 0.05, 1.38), (0.82, 0.74, 0.96), C, segs=24, rings=14)
    for v in torso.data.vertices:                    # heavy belly, narrower shoulders, a hunched back
        p = v.co - Vector((0, 0.05, 1.38))
        t = p.z / 0.96
        k = 1.0 + 0.1 * (1 - t) * 0.5 - 0.12 * smoothstep(t)
        p.x *= k
        if p.y > 0:
            p.y *= 1.0 + 0.12 * smoothstep(t + 0.3)
        v.co = Vector((0, 0.05, 1.38)) + p
    hc = Vector((0, -0.36, 2.4))
    head = m.sphere(hc, (0.52, 0.58, 0.46), C, rot=(-12, 0, 0), segs=22, rings=12)
    snout = m.tube(catmull([(0, -0.7, 2.38), (0, -1.02, 2.3), (0, -1.3, 2.18)], 2), [0.27, 0.24, 0.2, 0.17, 0.15],
                   C, sides=14)
    shell = [torso, head, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.55, s=0.95, foot=(0, 0.0, 1.15, 1.05), waist_z=1.28, waist_c=(0, 0.05))
    htree = m.bvh([head])
    # pale belly and chest fur, a coarse fur ridge on the shoulders
    m.sphere((0, -0.4, 1.3), (0.4, 0.34, 0.6), L, rot=(-8, 0, 0), segs=14, rings=8)
    for k in range(12):
        a = math.radians(-100 + k * (200 / 11))
        d = Vector((math.sin(a), 0.35, math.cos(a) * 0.8 + 0.25)).normalized()
        P, N = surf(ctx, (0, 0.0, 1.95), d)
        spike(m, P - N * 0.04, (N + Vector((0, 0.6, -0.1))).normalized(), 0.09, 0.26 + 0.06 * (k % 2), D, sides=4)
    # coarse fur tufts on the cheeks, flanks and hips
    for sx in (-1, 1):
        for th, ph, h in ((100, 78, 0.24), (112, 96, 0.2), (88, 100, 0.2)):
            P, N = _hit(htree, hc, head_dir(th, sx * ph))
            spike(m, P - N * 0.03, (N + Vector((0, 0.5, -0.3))).normalized(), 0.07, h, D, sides=4)
        for z, y, h in ((1.4, 0.0, 0.3), (1.05, 0.1, 0.26), (1.75, 0.05, 0.26), (0.75, 0.25, 0.22)):
            P, N = surf(ctx, (0, y, z), (sx, 0.35, 0.05))
            spike(m, P - N * 0.04, (N + Vector((0, 0.7, -0.25))).normalized(), 0.09, h, D, sides=4)
    # the star nose: a ring of fleshy feelers around the nostrils
    nt = Vector((0, -1.36, 2.16))
    nd = Vector((0, -1, -0.32)).normalized()
    t1, t2 = tangent_frame(nd)
    m.sphere(nt, (0.15, 0.15, 0.08), "Gum", rot=align(nd), segs=12, rings=6)
    for sx in (-1, 1):
        m.sphere(nt + nd * 0.06 + t1 * sx * 0.05, 0.03, "Maw", segs=6, rings=4)
    for k in range(18):
        a = 2 * math.pi * (k + 0.5) / 18
        rad = t1 * math.cos(a) + t2 * math.sin(a)
        ln = 0.24 if k % 2 else 0.19
        pts = [nt + rad * 0.1, nt + rad * (0.1 + ln * 0.55) + nd * 0.06, nt + rad * (0.1 + ln) + nd * 0.16]
        m.tube(pts, [0.04, 0.034, 0.016], "WormDark", sides=6)
        m.sphere(pts[-1], 0.022, "Worm", segs=6, rings=4)
    # bony skull plate over the head, a keel and brow spikes, glowing studs
    hw = lambda y: 0.5 * math.sqrt(max(0.0, 1 - ((y + 0.04) / 0.6) ** 2))
    ys = [-0.5 + 0.8 * j / 6 for j in range(7)]
    cols = []
    for i in range(7):
        u = -1 + 2 * i / 6
        col = []
        for y in ys:
            q = hc + Vector((u * hw(y) * 0.82, y, -0.12))
            hit = htree.ray_cast(q + UP * 5.0, -UP, 10.0)[0]
            col.append((hit if hit is not None else q) + UP * 0.03)
        cols.append(col)
    skull = _sheet(m, cols, "BoneDark", thick=0.11)
    ctx.bvh = m.bvh(shell + [skull])                 # head traits sit on the skull plate
    keel = [_hit(htree, hc + Vector((0, y, 0)), UP)[0] + UP * 0.09 for y in (-0.36, -0.14, 0.08, 0.28)]
    m.tube(keel, [0.04, 0.065, 0.06, 0.035], "Bone", sides=6)
    for sx in (-1, 1):
        for k, u in enumerate((0.2, 0.55, 0.9)):
            y = -0.5
            P, N = _hit(htree, hc + Vector((sx * u * hw(y) * 0.82, y, -0.12)), UP)
            spike(m, P + N * 0.03, (Vector((sx * 0.3 * u, -1, -0.2)) + N * 0.2).normalized(), 0.055,
                  0.22 - 0.03 * k, "Bone", sides=4)
        P, N = _hit(htree, hc + Vector((sx * 0.24, -0.12, -0.1)), UP)
        m.sphere(P + N * 0.1, 0.045, "NeonCyan", segs=8, rings=5, cls="neon")
    # tiny glowing eyes under the plate edge
    for sx in (-1, 1):
        P, N = _hit(htree, hc, head_dir(80, sx * 42))
        fierce_eye(m, ctx, P, N, 0.07, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.55, tilt=20)
    # small fanged mouth under the snout
    mp = [_hit(m.bvh([snout]), Vector((x, -1.05, 2.3)), (x * 1.5, -0.2, -1))[0] for x in (-0.14, -0.07, 0.0, 0.07,
                                                                                        0.14)]
    m.tube(mp, [0.02, 0.035, 0.04, 0.035, 0.02], "Maw", sides=6)
    for sx in (-1, 1):
        fang(m, mp[2 + sx] + Vector((0, -0.01, -0.01)), (0, -0.2, -1), 0.13, 0.025, "Bone")
    # stout arms and oversized shovel hands
    for sx in (-1, 1):
        sh = Vector((sx * 0.62, -0.3, 1.95))
        el = Vector((sx * 1.0, -0.5, 1.62))
        wr = Vector((sx * 0.86, -1.0, 1.66))
        m.sphere(sh, 0.3, C, segs=14, rings=8)
        m.tube(catmull([sh, el, wr], 2), [0.28, 0.27, 0.25, 0.21, 0.18], C, sides=12)
        P, N = surf(ctx, (0, -0.3, 1.95), (sx, -0.25, 0.55))
        plate(m, P, N, (0.26, 0.2), D, thick=0.08, sides=6, lift=0.08)
        spike(m, P + N * 0.08, (N + Vector((0, 0.3, 0.5))).normalized(), 0.07, 0.3, "BoneDark", sides=4)
        _shovel_hand(m, wr, (sx * 0.75, -0.45, -0.25), (sx * 0.3, -1, 0.15), 1.3, C, D)
    # short clawed legs
    for sx in (-1, 1):
        _leg(m, (sx * 0.4, 0.12, 0.72), (sx * 0.54, -0.1, 0.36), (sx * 0.58, -0.3, 0.0), 0.2, C, toes=5,
             toe_len=0.24, toe_dir=(sx * 0.25, -1, 0), spread=0.42, claw_color="Bone", claw_len=0.2)
    # stubby bristled tail (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 0.62, 0.68), (0, 0.84, 0.56), (0, 1.0, 0.52)], 2)
        m.tube(tp, [0.15, 0.14, 0.12, 0.1, 0.07], "RatSkin", sides=10)
        for k in range(5):
            a = math.radians(k * 72)
            d = Vector((math.cos(a), 0.6, math.sin(a))).normalized()
            m.cone(tp[-1] - d * 0.02, 0.02, 0.18, D, rot=align(d), segs=4)
    ctx.spine = [((0, 0.05, z), (0, 1, 0.35)) for z in (2.15, 1.8, 1.45, 1.1)]
    ctx.back_l = ((0, 0.1, 1.65), (-0.7, 0.75, 0.35))
    ctx.back_r = ((0, 0.1, 1.65), (0.7, 0.75, 0.35))
    ctx.wings = ((0, 0.05, 1.95), (0, 1, 0.4))
    ctx.tail = ((0, 0.3, 0.8), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0.05, 1.3), (-1, -0.1, 0.0)), ((0, 0.05, 1.3), (1, -0.1, 0.0)),
                      ((0, 0.1, 1.7), (-0.75, 0.6, 0.2)), ((0, 0.1, 1.7), (0.75, 0.6, 0.2))]
    ctx.horn_ang = (34, 46)
    ctx.eyes3 = [(26, 0), (38, -34), (38, 34)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    ctx.cosmic_side = -1
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Hornet (Uncommon, power 5): giant hovering hornet, striped abdomen, long stinger, smoky wings
# --------------------------------------------------------------------------
def _moth_wing(m, sx, root, R, outline, color, edge, vein_color, veins, alpha=0.4, tip=None):
    """Flat glass insect wing in the frame R (local x out along the wing, mirrored by sx), a dark rim,
    dark veins and an optional glowing spot near the tip."""
    root = Vector(root)
    poly = [(sx * x, y) for x, y in outline]
    m.extrude(poly, 0.035, color, loc=root, rot=R, cls="glass", alpha=alpha)
    pts = [root + R @ Vector((x, y, 0)) for x, y in poly]
    m.tube(pts + [pts[0]], 0.026, edge, sides=5, caps=False)
    for v in veins:
        vp = catmull([Vector((sx * x, y, 0)) for x, y in v], 2)
        m.tube([root + R @ p for p in vp], taper(len(vp), 0.024, 0.012), vein_color, sides=5)
    if tip:
        x, y, r = tip
        m.sphere(root + R @ Vector((sx * x, y, 0.0)), (r, r * 0.7, 0.03), "NeonYellow", rot=R, cls="neon", segs=10,
                 rings=5)


def body_hornet(m):
    C, D, L = "Hazard", "Obsidian", "Yellow"
    # --- shell: armoured thorax, a wide head, a thin waist and a big striped abdomen hanging back and down
    T = Vector((0, 0.0, 2.38))
    thorax = m.sphere(T, (0.5, 0.58, 0.5), D, rot=(-10, 0, 0), segs=22, rings=12)
    hc = Vector((0, -0.74, 2.46))
    head = m.sphere(hc, (0.46, 0.34, 0.44), D, rot=(-8, 0, 0), segs=22, rings=12)
    ab = [Vector(p) for p in ((0, 0.5, 2.2), (0, 0.78, 2.08), (0, 1.12, 1.82), (0, 1.32, 1.46), (0, 1.36, 1.1),
                              (0, 1.28, 0.86))]
    abd, apts, arad = _smooth_tube(m, ab, [0.14, 0.46, 0.6, 0.55, 0.36, 0.05], C, n=3, sides=20)
    _recolor(abd, lambda c, n: D if math.sin(_tail_s(apts, c) * 7.2 - 0.9) > 0.15 else None)
    shell = [thorax, head, abd]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.45, s=0.85, foot=(0, 0.25, 1.05, 1.2), waist_z=1.7, waist_c=(0, 1.0))
    htree = m.bvh([head])
    m.tube([Vector((0, 0.36, 2.26)), Vector((0, 0.5, 2.2))], [0.13, 0.12], D, sides=10)
    # thorax: yellow scutum marks, armour plates, a neon seam
    for sx in (-1, 1):
        P, N = surf(ctx, T, (sx * 0.5, -0.45, 0.6))
        decal(m, ctx, P, N, (0.16, 0.08), C, flat=0.2, segs=12)
        P, N = surf(ctx, T, (sx * 0.75, 0.2, 0.35))
        plate(m, P, N, (0.2, 0.16), "ObsidianLight", thick=0.06, sides=6)
        P, N = surf(ctx, T, (sx * 0.35, 0.75, 0.55))
        decal(m, ctx, P, N, (0.12, 0.07), C, flat=0.2, segs=12)
    P, N = surf(ctx, T, (0, 0.6, 0.8))
    decal(m, ctx, P, N, (0.2, 0.08), C, flat=0.2, segs=12)
    seam = surf_line(ctx, T, (0, -0.6, 0.8), (0, 0.4, 0.9), n=6, lift=0.0)
    neon_line(m, seam, 0.03, "NeonYellow")
    for k in range(10):                              # short bristles over the thorax
        a = math.radians(k * 36)
        P, N = surf(ctx, T, (math.cos(a) * 0.7, math.sin(a) * 0.5 - 0.1, 0.7))
        m.cone(P - N * 0.02, 0.02, 0.12, "ObsidianLight", rot=align(N), segs=4)
    # abdomen: black chevrons on the yellow bands, glowing dots
    for k, s_ in enumerate((0.75, 1.55)):
        for sx in (-1, 1):
            i = min(len(apts) - 2, max(1, int(round(s_ / 0.16))))
            P, N = surf(ctx, apts[i], (sx * 0.6, 0.35, 0.75))
            decal(m, ctx, P, N, (0.1, 0.06), D, flat=0.2, segs=10)
    for i in (6, 10):
        for sx in (-1, 1):
            P, N = surf(ctx, apts[i], (sx, 0.1, 0.1))
            decal(m, ctx, P, N, 0.05, "NeonYellow", flat=0.3, cls="neon", segs=10)
    # face: yellow face plate with a dark anchor mark, big compound eyes, ocelli
    P, N = _hit(htree, hc, (0, -1, -0.25))
    shield = [(-0.26, 0.16), (0.26, 0.16), (0.2, -0.04), (0.06, -0.26), (-0.06, -0.26), (-0.2, -0.04)]
    _flat(m, shield, 0.08, C, P + N * 0.0, Vector((1, 0, 0)), (UP - N * UP.dot(N)).normalized(), bevel=0.025)
    m.tube([P + N * 0.06 + UP * 0.12, P + N * 0.07 + UP * 0.02, P + N * 0.06 - UP * 0.12], [0.035, 0.045, 0.015],
           D, sides=6)
    for sx in (-1, 1):
        m.tube([P + N * 0.06 + UP * 0.02, P + N * 0.06 + UP * 0.1 + SIDE * sx * 0.1], [0.03, 0.012], D, sides=5)
    for sx in (-1, 1):
        P, N = _hit(htree, hc, head_dir(74, sx * 54))
        m.sphere(P - N * 0.07, (0.2, 0.3, 0.12), "ObsidianLight", rot=align(N, sx * 10), segs=14, rings=8)
        fierce_eye(m, ctx, P + N * 0.03, N, 0.17, sx, iris="NeonYellow", style="glow", lid=D, fwd=0.45, tilt=30)
        brow = [_hit(htree, hc, head_dir(th, sx * ph)) for th, ph in ((62, 18), (54, 40), (52, 62), (58, 80))]
        m.tube([Q + NQ * 0.05 for Q, NQ in brow], [0.05, 0.075, 0.07, 0.035], D, sides=7)
    for k, (th, ph) in enumerate(((20, 0), (26, -24), (26, 24))):
        P, N = _hit(htree, hc, head_dir(th, ph))
        m.sphere(P, 0.035, "NeonYellow", segs=6, rings=4, cls="neon")
    # toothed mandibles
    for sx in (-1, 1):
        b0 = hc + Vector((sx * 0.18, -0.24, -0.32))
        pts = catmull([b0, b0 + Vector((sx * 0.14, -0.16, -0.1)), b0 + Vector((sx * 0.04, -0.34, -0.2)),
                       b0 + Vector((-sx * 0.14, -0.38, -0.22))], 2)
        n = len(pts)
        rad = taper(n, 0.09, 0.01)
        m.tube(pts[:4], rad[:4], C, sides=8, sy=0.55)
        m.tube(pts[3:], rad[3:], "Claw", sides=8, sy=0.55)
        for k in (2, 4, 5):
            t = (pts[k + 1] - pts[k - 1]).normalized()
            inner = UP.cross(t).normalized()
            if inner.x * sx > 0:
                inner = -inner
            m.cone(pts[k] + inner * rad[k] * 0.5, 0.025, 0.1, "Bone", rot=align((inner + t * 0.3).normalized()),
                   segs=4, smooth=False)
    # elbowed antennae (the horn traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            s0 = hc + Vector((sx * 0.1, -0.3, 0.12))
            el = s0 + Vector((sx * 0.16, -0.12, 0.42))
            m.tube([s0, el], [0.04, 0.035], D, sides=6)
            fun = catmull([el, el + Vector((sx * 0.14, -0.22, 0.08)), el + Vector((sx * 0.28, -0.44, -0.02))], 2)
            _bead_chain(m, fun, taper(len(fun), 0.034, 0.026), D, sides=6)
            m.sphere(fun[-1], 0.04, C, segs=6, rings=4)
    # long stinger with a venom drop (the Tail traits replace it)
    with body_slot(m, "tail"):
        st = catmull([Vector((0, 1.26, 0.92)), Vector((0, 1.18, 0.62)), Vector((0, 1.0, 0.36)),
                      Vector((0, 0.82, 0.24))], 2)
        m.tube(st, taper(len(st), 0.08, 0.0, 0.9), D, sides=8)
        m.sphere(st[-1] + Vector((0, -0.02, -0.05)), 0.045, "NeonYellow", segs=8, rings=6, cls="neon")
    # legs dangling under the thorax (it hovers)
    for sx in (-1, 1):
        f = lambda p: Vector((sx * p[0], p[1], p[2]))
        for hip, knee, ankle, foot in (((0.2, -0.3, 2.0), (0.5, -0.5, 1.78), (0.5, -0.62, 1.16), (0.42, -0.74, 0.86)),
                                       ((0.24, 0.0, 1.96), (0.66, -0.02, 1.62), (0.66, 0.0, 1.0), (0.58, -0.08, 0.7)),
                                       ((0.2, 0.22, 1.98), (0.6, 0.48, 1.58), (0.62, 0.62, 0.92),
                                        (0.54, 0.62, 0.58))):
            hip, knee, ankle, foot = f(hip), f(knee), f(ankle), f(foot)
            m.sphere(hip, 0.08, D, segs=8, rings=5)
            m.tube([hip, hip.lerp(knee, 0.5), knee], [0.07, 0.075, 0.06], D, sides=7)
            m.sphere(knee, 0.06, D, segs=8, rings=5)
            m.tube([knee, knee.lerp(ankle, 0.5), ankle], [0.055, 0.05, 0.045], C, sides=7)
            ts = [ankle.lerp(foot, k / 3) for k in range(4)]
            _bead_chain(m, ts, [0.042, 0.036, 0.032, 0.026], D, sides=6)
            d = (foot - ankle).normalized()
            for k in (-1, 1):
                claw(m, foot, (d + Vector((sx * 0.3 * k, -0.3, 0))).normalized(), 0.1, 0.02, "Claw",
                     bend=(0, -0.3, 1), sides=4)
    # four smoky wings raised over the back (the Wings traits replace them)
    fore = _smooth_poly([(0.0, -0.06), (0.4, 0.04), (0.95, 0.12), (1.5, 0.16), (1.86, 0.1), (1.94, -0.02),
                         (1.7, -0.14), (1.2, -0.22), (0.6, -0.22), (0.2, -0.14)], 3)
    hind = _smooth_poly([(0.0, -0.04), (0.4, 0.04), (0.9, 0.08), (1.24, 0.04), (1.3, -0.06), (1.1, -0.16),
                         (0.6, -0.2), (0.2, -0.12)], 3)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            root = T + Vector((sx * 0.22, 0.05, 0.38))
            Rm = _basis(Vector((0.62 * sx, 0.45, 0.65)), Vector((0, -0.6, 0.6)))
            _moth_wing(m, 1, root, Rm, fore, "Charcoal", D, D,
                       veins=[[(0.05, 0.0), (0.8, 0.08), (1.6, 0.1)], [(0.05, -0.02), (0.7, -0.1), (1.3, -0.14)]],
                       alpha=0.4, tip=(1.62, 0.04, 0.09))
            root2 = T + Vector((sx * 0.2, 0.22, 0.3))
            R2m = _basis(Vector((0.7 * sx, 0.72, 0.3)), Vector((0, -0.3, 0.8)))
            _moth_wing(m, 1, root2, R2m, hind, "Charcoal", D, D,
                       veins=[[(0.05, 0.0), (0.6, 0.02), (1.1, 0.0)]], alpha=0.4)
            m.sphere(root, 0.09, D, segs=8, rings=6)
    # buzzing air ring and shadow under it (the ground traits replace them)
    with body_slot(m, "ground"):
        m.sphere((0, 0.2, 0.015), (0.9, 1.0, 0.02), "Charcoal", segs=24, rings=6, cls="glass", alpha=0.25)
        for k in range(3):
            a0 = k * 120 + 20
            arc = [Vector((math.cos(math.radians(a0 + t)) * (0.62 + 0.0025 * t),
                           0.2 + math.sin(math.radians(a0 + t)) * (0.7 + 0.0025 * t), 0.035))
                   for t in range(0, 91, 10)]
            m.tube(arc, taper(len(arc), 0.03, 0.006), "NeonYellow", sides=5, cls="neon")
    ctx.spine = [((0, 0.0, 2.38), (0, -0.15, 1)), ((0, 0.95, 1.85), (0, 0.0, 1)), ((0, 0.95, 1.85), (0, 0.55, 0.85)),
                 ((0, 0.95, 1.85), (0, 1, 0.3))]
    ctx.back_l = ((0, 0.95, 1.85), (-0.85, 0.35, 0.45))
    ctx.back_r = ((0, 0.95, 1.85), (0.85, 0.35, 0.45))
    ctx.wings = ((0, 0.0, 2.38), (0, 0.25, 1))
    ctx.tail = ((0, 1.1, 1.5), (0, 1, -0.1))
    ctx.glow_spots = [((0, 1.0, 1.8), (-1, -0.1, 0.0)), ((0, 1.0, 1.8), (1, -0.1, 0.0)),
                      ((0, 1.1, 1.5), (-0.8, 0.5, -0.2)), ((0, 1.1, 1.5), (0.8, 0.5, -0.2))]
    ctx.horn_ang = (36, 46)
    ctx.eyes3 = [(30, 0), (40, -34), (40, 34)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (10, 180)
    ctx.cosmic_side = -1
    return ctx


# --------------------------------------------------------------------------
# Piranha (Uncommon, power 8): deep-bodied piranha swimming in the air, huge underbite, spiny fins
# --------------------------------------------------------------------------
def _curve(keys, n=8):
    """Smooth profile through (y, value) keys (y increasing) -> f(y)."""
    pts = catmull([Vector((y, v, 0)) for y, v in keys], n)

    def f(y):
        if y <= pts[0].x:
            return pts[0].y
        for a, b in zip(pts[:-1], pts[1:]):
            if y <= b.x:
                return a.y + (b.y - a.y) * (y - a.x) / max(1e-9, b.x - a.x)
        return pts[-1].y
    return f


def _spiny_fin(m, base, tips, color, ray_color, O, ex, ey, depth=0.05, web=0.8, sag=0.82, ray_r=0.028,
               spike="Bone"):
    """Spiny fin in the plane (O, ex, ey): one ray from every base point to its tip and a membrane that
    stops short of the tips (scalloped between the rays), so every ray ends in a bare spike."""
    O, ex = Vector(O), Vector(ex).normalized()
    ey = Vector(ey)
    ey = (ey - ex * ey.dot(ex)).normalized()
    base, tips = [Vector(p) for p in base], [Vector(p) for p in tips]
    webs = [b.lerp(t, web) for b, t in zip(base, tips)]
    rim = [webs[-1]]
    for i in range(len(base) - 1, 0, -1):
        rim.append(base[i].lerp(base[i - 1], 0.5).lerp(webs[i].lerp(webs[i - 1], 0.5), sag))
        rim.append(webs[i - 1])
    poly = [((p - O).dot(ex), (p - O).dot(ey)) for p in base + rim]
    _flat(m, poly, depth, color, O, ex, ey, bevel=depth * 0.3)
    for b, w, t in zip(base, webs, tips):
        m.tube([b, b.lerp(w, 0.5), w], [ray_r, ray_r * 0.9, ray_r * 0.75], ray_color, sides=5)
        d = t - w
        m.cone(w - d.normalized() * 0.02, ray_r * 0.8, d.length + 0.02, spike, rot=align(d), segs=5, smooth=False)


def body_piranha(m):
    n0 = len(m.parts)
    C, D, L = "Shark", "SharkDark", "CrimsonLight"
    # --- shell: a deep flat-sided body with a high back, a blunt head and a heavy jutting lower jaw
    Tp = _curve([(-1.64, 0.05), (-1.56, 0.24), (-1.42, 0.4), (-1.15, 0.66), (-0.75, 0.96), (-0.25, 1.14),
                 (0.25, 1.08), (0.75, 0.7), (1.1, 0.36), (1.42, 0.24)])
    Bp = _curve([(-1.64, 0.05), (-1.56, 0.2), (-1.42, 0.3), (-1.1, 0.58), (-0.6, 0.95), (-0.1, 1.08), (0.4, 0.92),
                 (0.85, 0.5), (1.15, 0.3), (1.42, 0.22)])
    Wp = _curve([(-1.64, 0.05), (-1.56, 0.17), (-1.42, 0.27), (-1.0, 0.45), (-0.4, 0.56), (0.3, 0.5), (0.85, 0.32),
                 (1.42, 0.15)])
    Zp = _curve([(-1.64, 2.2), (-1.0, 2.12), (0.0, 2.1), (1.42, 2.22)])
    ys = []
    for k in range(44):
        u = k / 43
        ys.append(lerp(-1.64, 1.42, 0.55 * u + 0.45 * (0.5 - 0.5 * math.cos(math.pi * u))))
    body = m.tube([Vector((0, y, 2.0)) for y in ys], [0.0] + [1.0] * 43, C, sides=24)
    for v in body.data.vertices:
        y, ox, oz = v.co.y, v.co.x, v.co.z - 2.0
        v.co.x = ox * Wp(y)
        v.co.z = Zp(y) + oz * (Tp(y) if oz > 0 else Bp(y))

    def paint(c, n):
        zc = Zp(c.y)
        if c.y < 1.05 and c.z < zc - Bp(c.y) * (0.4 + 0.08 * math.sin(c.y * 6.0)):
            return L
        if n.z > 0.62:
            return D
        return None
    _recolor(body, paint)
    jaw = m.sphere((0, -1.3, 1.5), (0.38, 0.56, 0.24), C, rot=(-16, 0, 0), segs=18, rings=10)
    _recolor(jaw, lambda c, n: L if n.z < -0.25 else None)
    shell = [body, jaw]
    hc = Vector((0, -0.95, 2.3))
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=hc.copy(), head_r=0.62, s=0.9,
              foot=(0, 0.1, 0.95, 1.3), waist_z=1.72, waist_c=(0, 0.1))
    jt, bt = m.bvh([jaw]), m.bvh([body])

    def flank(y, el, sx):
        return surf(ctx, (0, y, Zp(y)), (sx * math.cos(math.radians(el)), 0, math.sin(math.radians(el))))
    # underbite: big triangular teeth standing on the jutting lower jaw, smaller ones hanging from the snout
    low = []
    for i in range(13):
        u = -1 + 2 * i / 12
        x, y = 0.3 * math.sin(u * math.pi / 2), -1.14 - 0.62 * math.cos(u * math.pi / 2)
        h = jt.ray_cast(Vector((x, y, 3.5)), Vector((0, 0, -1)), 10.0)[0]
        low.append(h if h is not None else Vector((x, y, 1.72)))
    m.sphere((0, -1.36, 1.8), (0.27, 0.3, 0.09), "Maw", rot=(-10, 0, 0), segs=14, rings=8)
    m.tube([p + Vector((0, 0, -0.03)) for p in low], 0.05, D, sides=8)
    m.tube([p + Vector((-p.x * 0.12, 0.06, 0.0)) for p in low[1:-1]], 0.045, "Gum", sides=6)
    for i, p in enumerate(low[1:-1]):
        out = Vector((p.x, p.y + 1.2, 0)).normalized()
        d = (UP + out * 0.22).normalized()
        h = 0.22 if 3 <= i <= 7 else 0.17
        m.cone(p - d * 0.04, 0.07, h, "Bone", rot=align(d, 30), segs=3, smooth=False)
    up = []
    for i in range(9):
        u = -1 + 2 * i / 8
        x, y = 0.2 * math.sin(u * math.pi / 2), -1.16 - 0.4 * math.cos(u * math.pi / 2)
        h = bt.ray_cast(Vector((x, y, 0.8)), Vector((0, 0, 1)), 10.0)[0]
        up.append(h if h is not None else Vector((x, y, 1.9)))
    m.tube(up, 0.035, D, sides=6)
    for p in up[1:-1]:
        m.cone(p + Vector((0, 0, 0.03)), 0.045, 0.13, "Bone", rot=align(Vector((0, -0.15, -1))), segs=3, smooth=False)
    # glowing red eyes set high, a heavy bony brow sloping down to the snout
    for sx in (-1, 1):
        P, N = surf(ctx, hc, (sx, -0.3, 0.42))
        m.sphere(P - N * 0.05, (0.2, 0.2, 0.06), D, rot=align(N), segs=12, rings=6)
        fierce_eye(m, ctx, P, N, 0.17, sx, iris="NeonRed", style="glow", lid=D, fwd=0.3, tilt=24)
        brow = [surf(ctx, hc, (sx, by, bz)) for by, bz in ((0.05, 0.7), (-0.22, 0.68), (-0.48, 0.55), (-0.7, 0.36))]
        m.tube([Q + NQ * 0.03 for Q, NQ in brow], [0.045, 0.07, 0.065, 0.03], D, sides=7)
    # bony forehead keel and scutes
    keel = surf_line(ctx, (0, -0.9, 2.05), (0, -1, 0.3), (0, 0.25, 1), n=7, lift=0.0)
    m.tube(keel, [0.03, 0.05, 0.06, 0.06, 0.05, 0.04, 0.02], D, sides=7)
    for sx in (-1, 1):
        for by, bz in ((-0.6, 0.85), (-0.25, 0.95)):
            P, N = surf(ctx, hc, (sx * 0.45, by, bz))
            plate(m, P, N, (0.11, 0.08), D, thick=0.03, sides=6, roll=20 * sx)
    # gill covers: a dark rim and a glowing gill slit behind it
    for sx in (-1, 1):
        rim = []
        for k in range(7):
            t = k / 6
            y = -0.72 + 0.18 * math.sin(math.pi * t)
            P, N = flank(y, 58 - 112 * t, sx)
            rim.append(P + N * 0.01)
        m.tube(catmull(rim, 2), 0.032, D, sides=6)
        gl = []
        for k in range(5):
            t = k / 4
            y = -0.56 + 0.14 * math.sin(math.pi * t)
            P, N = flank(y, 34 - 70 * t, sx)
            gl.append(P + N * 0.006)
        neon_line(m, catmull(gl, 2), 0.022, "NeonRed")
    # fine scale lattice, dark speckles and silver flecks on the flanks
    for sx in (-1, 1):
        for fam in (-1, 1):
            for k in range(8):
                y0 = -0.5 + 0.2 * k
                pts = []
                for j in range(7):
                    t = j / 6
                    y = y0 + fam * 0.42 * (t - 0.5)
                    if -0.5 < y < 1.0:
                        P, N = flank(y, 56 - 86 * t, sx)
                        pts.append(P + N * 0.005)
                if len(pts) >= 3:
                    m.tube(pts, 0.011, D, sides=3)
        for k in range(7):
            y, el = -0.4 + 1.3 * _hash(k, 3 + sx), 30 + 30 * _hash(k, 7 + sx)
            P, N = flank(y, el, sx)
            m.sphere(P + N * 0.005, (0.045, 0.045, 0.012), D, rot=align(N), segs=8, rings=4)
            P, N = flank(y + 0.13, el - 32, sx)
            m.sphere(P + N * 0.005, (0.03, 0.03, 0.01), "SharkLight", rot=align(N), segs=6, rings=4)
    # spiny dorsal fin (the Spikes trait replaces it)
    with body_slot(m, "spine"):
        base, tips = [], []
        for k in range(6):
            t = k / 5
            y = lerp(-0.42, 0.42, t)
            P, N = surf(ctx, (0, y, 2.1), UP)
            b = P - Vector((0, 0, 0.08))
            base.append(b)
            tips.append(b + Vector((0, 0.3 + 0.12 * t, lerp(0.74, 0.38, t))))
        _spiny_fin(m, base, tips, D, D, (0, 0, 0), (0, 1, 0), (0, 0, 1), depth=0.06, ray_r=0.032)
    # small fatty fin behind the dorsal
    P, N = surf(ctx, (0, 0.92, 2.2), UP)
    _flat(m, _smooth_poly([(-0.14, -0.06), (0.12, -0.06), (0.2, 0.1), (0.04, 0.16)], 2), 0.06, D, P - UP * 0.04,
          (0, 1, 0), (0, 0, 1), bevel=0.02)
    # long spiny anal fin under the tail end
    base, tips = [], []
    for k in range(6):
        t = k / 5
        y = lerp(0.3, 1.0, t)
        P, N = surf(ctx, (0, y, 2.15), -UP)
        b = P + Vector((0, 0, 0.07))
        base.append(b)
        tips.append(b + Vector((0, 0.26, -lerp(0.5, 0.26, t))))
    _spiny_fin(m, base, tips, "Crimson", D, (0, 0, 0), (0, 1, 0), (0, 0, 1), depth=0.05)
    # small pelvic fins under the belly
    for sx in (-1, 1):
        P, N = surf(ctx, (0, -0.1, 2.0), (sx * 0.35, 0, -1))
        b0 = P - N * 0.06
        ex = Vector((sx * 0.35, 1, -0.4)).normalized()
        ey = Vector((sx * 0.8, 0, -0.6))
        base = [b0 + ex * 0.05 * k for k in range(3)]
        tips = [base[k] + ex * 0.36 + Vector(ey).normalized() * (0.18 - 0.07 * k) for k in range(3)]
        _spiny_fin(m, base, tips, L, D, b0, ex, ey, depth=0.04, ray_r=0.022)
    # pectoral fins
    for sx in (-1, 1):
        P, N = flank(-0.44, -30, sx)
        b0 = P - N * 0.05
        ex = Vector((sx * 0.45, 1, -0.15)).normalized()
        ey = Vector((sx * 0.55, 0.0, -0.8))
        eyn = (ey - ex * ey.dot(ex)).normalized()
        base = [b0 + eyn * (0.05 * k - 0.08) for k in range(5)]
        tips = [base[k] + ex * (0.48 - 0.04 * abs(k - 1)) + eyn * (0.08 * k - 0.1) for k in range(5)]
        _spiny_fin(m, base, tips, L, D, b0, ex, ey, depth=0.04, ray_r=0.022)
        m.sphere(b0 + ex * 0.04, (0.1, 0.13, 0.08), C, rot=align(ex), segs=10, rings=6)
    # forked tail with a dark band and spiked lobes (the Tail traits replace it)
    with body_slot(m, "tail"):
        E = Vector((0, 1.42, Zp(1.42)))
        lobe = [(1.28, 2.44), (1.62, 2.64), (2.0, 2.92), (2.32, 3.12), (2.24, 2.82), (2.08, 2.5), (1.95, 2.22),
                (2.08, 1.94), (2.24, 1.62), (2.32, 1.32), (2.0, 1.52), (1.62, 1.8), (1.28, 2.0)]
        _flat(m, lobe, 0.06, C, (0, 0, 0), (0, 1, 0), (0, 0, 1), bevel=0.02)
        band = [(1.22, 2.5), (1.6, 2.7), (1.74, 2.56), (1.7, 2.22), (1.74, 1.88), (1.6, 1.74), (1.22, 1.94)]
        _flat(m, band, 0.09, D, (0, 0, 0), (0, 1, 0), (0, 0, 1), bevel=0.025)
        for tip, mid in (((2.32, 3.12), (2.08, 2.5)), ((2.32, 1.32), (2.08, 1.94))):
            m.tube([Vector((0, 2.0 if tip[1] > 2.2 else 2.0, 2.92 if tip[1] > 2.2 else 1.52)), Vector((0, *tip))],
                   [0.03, 0.01], D, sides=5)
        for k in range(5):
            a = math.radians(-50 + 25 * k)
            d = Vector((0, math.cos(a), math.sin(a) * 1.1))
            m.tube([E + d * 0.32, E + d * (0.62 + 0.3 * abs(math.sin(a)))], [0.022, 0.012], D, sides=4)
        for tip, d in (((2.32, 3.12), (0, 0.6, 0.55)), ((2.32, 1.32), (0, 0.6, -0.55))):
            dv = Vector(d).normalized()
            m.cone(Vector((0, *tip)) - dv * 0.05, 0.035, 0.22, "Bone", rot=align(dv), segs=5, smooth=False)
        m.sphere(E, (0.13, 0.16, 0.22), C, segs=12, rings=8)
    # rippling water pool and a bubble trail under it (the ground traits replace them)
    with body_slot(m, "ground"):
        m.sphere((0, 0.15, 0.015), (0.95, 1.05, 0.02), "GlassTint", segs=28, rings=6, cls="glass", alpha=0.22)
        for R_, a in ((0.42, 0.5), (0.72, 0.38), (0.98, 0.26)):
            m.torus((0, 0.15, 0.03), R_, 0.02, "Water", scale=(1, 1.08, 1), segs=36, rsegs=5, cls="glass", alpha=a)
        for k in range(11):
            t = k / 10
            a = t * 5.0 + 0.6
            r = 0.08 + 0.22 * t
            p = Vector((math.cos(a) * r, -0.55 + 0.4 * t + math.sin(a) * r, lerp(1.3, 0.16, t)))
            m.sphere(p, lerp(0.11, 0.05, t), "GlassTint", segs=8, rings=5, cls="glass", alpha=0.45)
    ctx.spine = [((0, y, 2.1), (0, 0.1, 1)) for y in (-0.55, -0.1, 0.35, 0.8)]
    ctx.back_l = ((0, 0.0, 2.2), (-0.8, 0.15, 0.6))
    ctx.back_r = ((0, 0.0, 2.2), (0.8, 0.15, 0.6))
    ctx.wings = ((0, -0.35, 2.3), (0, 0.1, 1))
    ctx.tail = ((0, 1.3, 2.2), (0, 1, 0))
    ctx.glow_spots = [((0, -0.2, 2.0), (-1, 0, 0.1)), ((0, -0.2, 2.0), (1, 0, 0.1)),
                      ((0, 0.5, 2.1), (-1, 0.1, 0.2)), ((0, 0.5, 2.1), (1, 0.1, 0.2))]
    ctx.horn_ang = (38, 48)
    ctx.eyes3 = [(28, 0), (40, -34), (40, 34)]
    ctx.antenna_ang = (22, 0)
    ctx.hat_ang = (10, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Porcupine (Uncommon, power 11): low round porcupine, a mass of long bone quills, long snout, claws
# --------------------------------------------------------------------------
def _quill(m, base, d, length, r, color, tip, tip_frac=0.32, sides=5):
    """Long tapered quill from base along d: light shaft, dark (or glowing) tip."""
    base, d = Vector(base), Vector(d).normalized()
    mid = base + d * length * (1 - tip_frac)
    m.tube([base, mid], [r, r * 0.78], color, sides=sides)
    m.cone(mid - d * 0.01, r * 0.8, length * tip_frac + 0.01, tip, rot=align(d), segs=sides,
           cls="neon" if tip.startswith("Neon") else "paint")


def _fib_dirs(n):
    """n directions spread evenly over the sphere."""
    out = []
    ga = math.pi * (3 - math.sqrt(5))
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(max(0.0, 1 - z * z))
        out.append(Vector((math.cos(ga * i) * r, math.sin(ga * i) * r, z)))
    return out


def body_porcupine(m):
    n0 = len(m.parts)
    C, D, L = "Brown", "DirtDark", "Tan"
    # --- shell: a low round mound of a body, a small head and a long tapering snout
    TC = Vector((0, 0.15, 1.0))
    torso = m.sphere(TC, (0.86, 1.12, 0.7), C, segs=20, rings=12)
    for v in torso.data.vertices:                   # heavier rump, flatter belly
        v.co.x *= 1 + 0.08 * (v.co.y - 0.15) / 1.1
        if v.co.z < 0.85:
            v.co.z = 0.85 + (v.co.z - 0.85) * 0.8
    head = m.sphere((0, -0.98, 0.95), (0.44, 0.5, 0.42), C, segs=18, rings=10)
    snout, sp, sr = _smooth_tube(m, [(0, -1.15, 0.92), (0, -1.5, 0.8), (0, -1.84, 0.7)], [0.3, 0.21, 0.13], C,
                                 n=3, sides=12)
    _recolor(snout, lambda c, n: L if n.z < 0.3 else None)
    _recolor(torso, lambda c, n: L if n.z < -0.7 else (D if n.z > 0.55 else None))
    _recolor(head, lambda c, n: L if n.y < -0.3 and n.z < -0.2 else (D if n.y < -0.2 and n.z > 0.0 else None))
    shell = [torso, head, snout]
    hc = Vector((0, -1.0, 0.98))
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=hc.copy(), head_r=0.46, s=0.85,
              foot=(0, 0.05, 1.05, 1.4), waist_z=0.85, waist_c=(0, 0.15))
    # pale throat and chest
    m.sphere((0, -0.74, 0.62), (0.38, 0.28, 0.28), L, segs=12, rings=8)
    # black nose, a mouth line, long chisel incisors and stiff whiskers
    tipc = sp[-1]
    m.sphere(tipc + Vector((0, -0.08, 0.04)), (0.12, 0.08, 0.09), "Black", segs=12, rings=8)
    for sx in (-1, 1):
        m.sphere(tipc + Vector((sx * 0.05, -0.15, 0.03)), 0.025, "Maw", segs=6, rings=4)
    mouth = [Vector((sx * 0.11, y, 0.6 + 0.06 * (y + 1.8))) for sx, y in
             ((-1, -1.42), (-0.7, -1.62), (0, -1.76), (0.7, -1.62), (1, -1.42))]
    m.tube(catmull(mouth, 2), 0.025, "Maw", sides=6)
    for sx in (-1, 1):
        fang(m, (sx * 0.045, -1.78, 0.62), (0, -0.3, -1), 0.26, 0.05, "Bone")
        for k in range(3):
            a = math.radians(-20 + 22 * k)
            w0 = tipc + Vector((sx * 0.1, 0.08, 0.0))
            w1 = w0 + Vector((sx * 0.5 * math.cos(a), 0.15, 0.5 * math.sin(a)))
            m.tube([w0, w0.lerp(w1, 0.5) + Vector((0, 0.04, 0.03)), w1], [0.012, 0.009, 0.004], D, sides=4)
    # small glowing eyes under heavy brows, round ears
    for sx in (-1, 1):
        P, N = surf(ctx, hc, (sx * 0.85, -0.7, 0.3))
        m.sphere(P - N * 0.03, (0.13, 0.09, 0.04), "Obsidian", rot=align(N, sx * 25), segs=10, rings=6)
        fierce_eye(m, ctx, P, N, 0.08, sx, iris="NeonPink", style="glow", lid=D, fwd=0.5, tilt=30)
        brow = [surf(ctx, hc, (sx * bx, by, bz)) for bx, by, bz in ((0.3, -0.85, 0.5), (0.65, -0.72, 0.56),
                                                                  (0.95, -0.42, 0.56))]
        m.tube([Q + NQ * 0.035 for Q, NQ in brow], [0.035, 0.06, 0.04], D, sides=7)
        P, N = surf(ctx, hc, (sx, 0.25, 0.35))
        m.sphere(P, (0.12, 0.05, 0.1), D, rot=align(N), segs=10, rings=6)
        m.sphere(P + N * 0.02, (0.07, 0.03, 0.06), "Gum", rot=align(N), segs=8, rings=4)
    # stout legs with long hooked claws, heavy haunches
    for sx in (-1, 1):
        m.sphere((sx * 0.58, 0.72, 0.75), (0.32, 0.44, 0.36), C, segs=12, rings=8)
        _leg(m, (sx * 0.52, -0.55, 0.62), (sx * 0.7, -0.7, 0.32), (sx * 0.72, -0.88, 0.0), 0.19, C, toes=4,
             toe_len=0.2, toe_dir=(sx * 0.2, -1, 0), spread=0.38, claw_color="Claw", claw_len=0.28, sides=8)
        _leg(m, (sx * 0.6, 0.72, 0.62), (sx * 0.78, 0.6, 0.32), (sx * 0.78, 0.8, 0.0), 0.2, C, toes=4,
             toe_len=0.2, toe_dir=(sx * 0.2, -1, 0), spread=0.38, claw_color="Claw", claw_len=0.26, sides=8)
    # a mass of long bone quills with dark tips swept back over the body, a few glowing pink
    k = 0
    for d in _fib_dirs(230):
        if d.z < -0.12 or d.y < -0.62 or abs(d.x) < 0.14 and d.z > 0.75:
            continue
        P, N = surf(ctx, TC, d)
        k += 1
        h = _hash(k, 11)
        lean = (N * 0.7 + Vector((0, 0.8, 0.2 + 0.4 * max(0.0, d.z)))).normalized()
        ln = (0.55 + 0.8 * max(0.0, d.z) + 0.25 * h) * (0.75 if d.y < -0.3 else 1.0)
        tip = "NeonPink" if h > 0.9 else D
        _quill(m, P - N * 0.05, lean, ln, 0.042, "Bone", tip, sides=4)
    # short dark guard hairs between the quills
    for i, d in enumerate(_fib_dirs(90)):
        if d.z < -0.25 or d.y < -0.7:
            continue
        P, N = surf(ctx, TC, d)
        m.cone(P - N * 0.03, 0.05, 0.3, D, rot=align((N + Vector((0, 0.9, 0.2))).normalized()), segs=4)
    # quills over the crown and the nape
    for i, (th, ph) in enumerate(((20, 0), (30, -40), (30, 40), (44, -70), (44, 70), (14, -90), (14, 90))):
        P, N = surf(ctx, hc, head_dir(th, ph))
        _quill(m, P - N * 0.04, (N * 0.6 + Vector((0, 0.9, 0.35))).normalized(), 0.42 + 0.06 * (i % 2), 0.035,
               "Bone", D, sides=4)
    # tall crest quills along the spine (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for i in range(9):
            t = i / 8
            y = lerp(-0.55, 0.95, t)
            for sx in (-1, 1):
                P, N = surf(ctx, TC, (sx * 0.12, y - 0.15, 1.0))
                ln = 1.05 + 0.45 * math.sin(math.pi * min(1.0, t * 1.3))
                tip = "NeonPink" if i in (3, 6) and sx > 0 else D
                _quill(m, P - N * 0.05, (N * 0.55 + Vector((sx * 0.15, 0.75 + 0.3 * t, 0.65))).normalized(), ln,
                       0.045, "Bone", tip)
    # short club tail bristling with quills (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 1.05, 0.85), (0, 1.38, 0.75), (0, 1.62, 0.64)], 2)
        m.tube(tp, [0.26, 0.24, 0.22, 0.2, 0.14], C, sides=12)
        for j in range(14):
            a = math.radians(j * 360 / 14)
            d = Vector((math.cos(a) * 0.8, 0.7, math.sin(a) * 0.8 + 0.25)).normalized()
            _quill(m, tp[2 + j % 3] + Vector((math.cos(a) * 0.12, 0, math.sin(a) * 0.12)), d,
                   0.42 + 0.1 * (j % 3), 0.035, "Bone", "NeonPink" if j == 4 else D, sides=4)
    ctx.spine = [((0, y, 1.0), (0, 0.1, 1)) for y in (-0.5, -0.05, 0.4, 0.85)]
    ctx.back_l = ((0, 0.2, 1.1), (-0.8, 0.2, 0.6))
    ctx.back_r = ((0, 0.2, 1.1), (0.8, 0.2, 0.6))
    ctx.wings = ((0, -0.3, 1.2), (0, 0.2, 1))
    ctx.tail = ((0, 1.1, 0.85), (0, 1, 0.1))
    ctx.glow_spots = [((0, -0.2, 0.95), (-1, 0, 0.1)), ((0, -0.2, 0.95), (1, 0, 0.1)),
                      ((0, 0.5, 0.95), (-1, 0.1, 0.3)), ((0, 0.5, 0.95), (1, 0.1, 0.3))]
    ctx.horn_ang = (30, 45)
    ctx.eyes3 = [(20, 0), (32, -40), (32, 40)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (8, 180)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Owl (Rare, power 18): horned owl, glowing eyes in a pale facial disc, ear tufts, cloak wings, talons
# --------------------------------------------------------------------------
def _dleg(m, hip, knee, ankle, foot, r, color, shin_color=None, toes=((0, -1, 0),), toe_len=0.26,
          claw_color="Claw", claw_len=0.24, fluff=None):
    """Bird leg: a thick (feathered) thigh to the knee, a short shin to the ankle, toes spreading from the
    foot on the ground, each ending in a big hooked talon. toes = directions (back toe included)."""
    hip, knee, ankle, foot = map(Vector, (hip, knee, ankle, foot))
    _ell(m, hip, knee, r * 1.35, r * 1.3, fluff or color, pad=r * 0.7, segs=14, rings=8)
    sc = shin_color or color
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.95, r * 0.85, r * 0.75], fluff or sc, sides=10)
    m.tube([ankle, ankle.lerp(foot, 0.5), foot], [r * 0.7, r * 0.62, r * 0.55], sc, sides=8)
    m.sphere(foot, r * 0.62, sc, segs=10, rings=6)
    for d in toes:
        d = Vector(d)
        d = Vector((d.x, d.y, 0)).normalized()
        ln = toe_len * (0.7 if d.y > 0.3 else 1.0)
        tip = foot + d * ln
        tip.z = r * 0.32
        m.tube([foot, foot.lerp(tip, 0.5) + UP * r * 0.15, tip], [r * 0.4, r * 0.36, r * 0.3], sc, sides=6)
        claw(m, tip + d * 0.02, (d - UP * 0.15).normalized(), claw_len * (0.8 if d.y > 0.3 else 1.0), r * 0.26,
             claw_color, bend=(0, 0, -1), sides=6)


def body_owl(m):
    n0 = len(m.parts)
    C, D, L = "Talon", "TalonDark", "TalonLight"
    # --- shell: an upright egg-shaped body, a big round head with a flat face
    torso = m.sphere((0, 0.12, 1.5), (0.74, 0.66, 0.88), C, rot=(-6, 0, 0), segs=22, rings=14)
    hc = Vector((0, -0.12, 2.74))
    head = m.sphere(hc, (0.6, 0.54, 0.52), C, segs=22, rings=14)
    for v in head.data.vertices:                      # flat face, wide cheeks
        if v.co.y < hc.y - 0.2:
            v.co.y = hc.y - 0.2 + (v.co.y - hc.y + 0.2) * 0.62
    face = m.sphere(hc + Vector((0, -0.3, -0.06)), (0.52, 0.12, 0.44), L, segs=20, rings=12)
    _recolor(torso, lambda c, n: L if n.y < -0.45 and n.z < 0.6 else None)
    shell = [torso, head, face]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=hc.copy(), head_r=0.55, s=0.95,
              foot=(0, 0.0, 0.95, 0.95), waist_z=1.3, waist_c=(0, 0.1))
    ht = m.bvh([head, face])
    # facial disc: dark heart-shaped rim, a ruff of short feathers around it
    rim = []
    for k in range(25):
        a = math.radians(-180 + 15 * k)
        x = 0.5 * math.sin(a)
        z = hc.z - 0.02 + 0.4 * math.cos(a) - 0.14 * max(0.0, -math.cos(a)) ** 2 + 0.07 * abs(math.sin(a))
        P, N = front_hit(ctx, x, z)
        rim.append((P, N, a))
    m.tube([P + N * 0.02 for P, N, a in rim], 0.045, D, sides=7, caps=False)
    for P, N, a in rim[1:-1:2]:
        out = Vector((math.sin(a), 0, math.cos(a))).normalized()
        fd = (out + Vector((0, 0.5, 0))).normalized()
        _flat(m, _blade_poly(0.22, 0.12), 0.03, D if (a > 0) == (abs(a) > 1.6) else C, P + N * 0.0, fd,
              N.cross(fd).normalized())
    # huge glowing eyes in dark sockets, angry brows rising into the ear tufts
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * 0.22, 2.8)
        ey = (UP - N * UP.dot(N)).normalized()
        sock = [(-0.2, -0.06), (0.02, -0.15), (0.2, -0.08), (0.27, 0.16), (0.02, 0.1), (-0.2, 0.05)]
        _flat(m, [(sx * x, y) for x, y in sock], 0.05, "Obsidian", P - N * 0.005, ey.cross(N).normalized(), ey,
              bevel=0.015)
        fierce_eye(m, ctx, P + N * 0.02, N, 0.16, sx, iris="NeonOrange", style="glow", lid=D, fwd=0.7, tilt=26)
        brow = []
        for k in range(6):
            t = k / 5
            Q, NQ = front_hit(ctx, sx * lerp(0.03, 0.38, t), lerp(2.86, 3.02, t) + 0.04 * math.sin(math.pi * t))
            brow.append(Q + NQ * 0.05)
        m.tube(brow, [0.05, 0.07, 0.075, 0.07, 0.06, 0.04], D, sides=8)
    # dark streaks over the crown and the back of the head
    for k, (th, ph) in enumerate(((30, 150), (40, 180), (30, -150), (55, 125), (60, 160), (60, -160), (55, -125),
                                  (78, 140), (80, 180), (78, -140), (45, 100), (45, -100))):
        P, N = _hit(ht, hc, head_dir(th, ph))
        fd = (-UP - N * (-UP).dot(N)).normalized()
        _flat(m, _blade_poly(0.24, 0.14), 0.025, D if k % 2 else C, P - N * 0.004, fd, N.cross(fd).normalized())
    # hooked beak between the eyes
    bk = catmull([Vector((0, -0.62, 2.8)), Vector((0, -0.74, 2.72)), Vector((0, -0.78, 2.6)), Vector((0, -0.72, 2.5))], 3)
    m.tube(bk, [0.09, 0.085, 0.07, 0.05, 0.035, 0.02, 0.008, 0.0, 0.0, 0.0][:len(bk)], "Claw", sides=8, sy=0.85)
    m.sphere((0, -0.62, 2.82), (0.1, 0.06, 0.08), "ObsidianLight", segs=10, rings=6)
    # sharp ear tufts (the horn traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = _hit(ht, hc, head_dir(26, sx * 62))
            for k, (ln, sp) in enumerate(((0.72, 0.0), (0.58, 0.22), (0.46, -0.2))):
                fd = Vector((sx * (0.35 + sp), 0.12 + 0.15 * k, 1)).normalized()
                side = fd.cross(Vector((0, 1, 0))).normalized()
                _flat(m, _blade_poly(ln, 0.17, tip=0.6), 0.04, D if k == 0 else C, P - N * 0.06 + side * 0.04 * k,
                      fd, Vector((0, -1, 0)).cross(fd).normalized())
    # breast armoured in rows of sharp pale feathers, dark barring between the rows
    for row, (z, xs) in enumerate(((2.18, (-0.16, 0.16)), (2.0, (-0.32, 0.0, 0.32)), (1.82, (-0.18, 0.18)),
                                   (1.64, (-0.36, 0.0, 0.36)), (1.46, (-0.2, 0.2)), (1.28, (-0.34, 0.0, 0.34)),
                                   (1.1, (-0.16, 0.16)))):
        for j, x in enumerate(xs):
            P, N = front_hit(ctx, x, z)
            fd = -UP - N * (-UP).dot(N)
            fd = (fd.normalized() + N * 0.06).normalized()
            _flat(m, _blade_poly(0.34, 0.26, tip=0.6), 0.03, L, P + N * (0.005 + 0.012 * row), fd,
                  N.cross(fd).normalized())
    for row, z in enumerate((1.96, 1.78, 1.6, 1.42, 1.24, 1.06)):
        for x0 in (-0.36, -0.12, 0.12, 0.36):
            if abs(x0) > 0.3 and z > 1.9:
                continue
            pts = []
            for k in range(3):
                Q, NQ = front_hit(ctx, x0 + (k - 1) * 0.08, z - 0.03 * (1 - abs(k - 1)))
                pts.append(Q + NQ * (0.05 + 0.012 * row))
            m.tube(pts, [0.012, 0.02, 0.012], D, sides=4)
    # rows of dark-edged feathers down the back
    for row, z in enumerate((1.95, 1.72, 1.49, 1.26, 1.03)):
        for x in ((-0.3, 0.0, 0.3) if row % 2 == 0 else (-0.15, 0.15)):
            P, N = surf(ctx, (0, 0.1, z), (x, 1, 0))
            fd = -UP - N * (-UP).dot(N)
            fd = (fd.normalized() + N * 0.06).normalized()
            _flat(m, _blade_poly(0.36, 0.26, tip=0.6), 0.03, C if row % 2 else D, P + N * (0.005 + 0.012 * row), fd,
                  N.cross(fd).normalized())
    # mantle of feathers over the nape and shoulders
    for k in range(9):
        a = math.radians(-120 + k * 30)
        d = Vector((math.sin(a), math.cos(a) * 0.4 + 0.75, 0.55)).normalized()
        P, N = surf(ctx, (0, 0.05, 2.05), d)
        fd = (N * 0.3 + Vector((0, 0.45, -1))).normalized()
        _flat(m, _blade_poly(0.42, 0.2), 0.03, D if k % 2 else C, P - N * 0.02, fd, N.cross(fd).normalized())
    # heavy feathered legs with huge black talons
    for sx in (-1, 1):
        _dleg(m, (sx * 0.32, 0.05, 0.86), (sx * 0.36, -0.2, 0.56), (sx * 0.36, -0.1, 0.24), (sx * 0.38, -0.22, 0.08),
              0.15, C, shin_color="BoneDark", fluff=L,
              toes=((sx * 0.35, -1, 0), (-sx * 0.25, -1, 0), (sx * 1, -0.2, 0), (0, 1, 0)), toe_len=0.26,
              claw_len=0.26)
        for j in range(4):                             # fluffy feathered trousers
            a = math.radians(-160 + 70 * j)
            o = Vector((math.cos(a) * sx, math.sin(a), 0))
            fd = (-UP + o * 0.35).normalized()
            _flat(m, _blade_poly(0.34, 0.16), 0.03, L if j % 2 else C, Vector((sx * 0.34, -0.06, 0.7)) + o * 0.17,
                  fd, o.cross(fd).normalized())
    # wings folded down the sides like a cloak (the Wings traits replace them)
    with body_slot(m, "wings"):
        arm = [(0.0, 0.0), (0.42, -0.1), (0.85, -0.04), (1.12, 0.22)]
        prim = [(1.0, 62, 1.15, 0.26), (0.92, 64, 1.12, 0.27), (0.82, 66, 1.06, 0.28), (0.7, 70, 1.0, 0.28),
                (0.58, 74, 0.94, 0.28), (0.46, 78, 0.88, 0.28), (0.34, 82, 0.82, 0.28), (0.22, 86, 0.74, 0.27),
                (0.1, 90, 0.64, 0.26)]
        cov = [(0.9, 62, 0.58, 0.24), (0.74, 68, 0.6, 0.25), (0.58, 74, 0.6, 0.25), (0.42, 80, 0.56, 0.25),
               (0.26, 84, 0.52, 0.24), (0.1, 88, 0.46, 0.22)]
        sc = [(0.62, 70, 0.32, 0.18), (0.4, 78, 0.32, 0.18), (0.18, 86, 0.3, 0.17)]
        for sx in (-1, 1):
            P, N = surf(ctx, (0, 0.1, 1.95), (sx, -0.4, 0.4))
            root = P - N * 0.04
            ex = Vector((sx * 0.3, -0.02, -1)).normalized()
            ey = Vector((sx * 0.25, 1, 0.0))
            ey = (ey - ex * ey.dot(ex)).normalized()
            ez = ex.cross(ey).normalized()
            out = ez if ez.x * sx > 0 else -ez
            m.sphere(root + ex * 0.6 + ey * 0.4 - out * 0.08, (0.56, 0.44, 0.05), D, rot=_basis(ex, ey), segs=16,
                     rings=8)
            _feather_wing(m, root, ex, ey, arm, [(prim, [D, C], -0.02), (cov, [C, D], 0.015), (sc, [L, C], 0.045)],
                          1.0, D, arm_r=0.1)
            m.sphere(root + N * 0.02, (0.2, 0.24, 0.24), C, segs=12, rings=8)
    # short barred tail fan (the Tail traits replace it)
    with body_slot(m, "tail"):
        rump = Vector((0, 0.62, 0.92))
        for k in range(7):
            a = math.radians(-36 + 12 * k)
            fd = Vector((math.sin(a), math.cos(a) * 0.75, -0.62)).normalized()
            side = fd.cross(UP).normalized()
            _flat(m, _blade_poly(0.62 - 0.04 * abs(k - 3), 0.2), 0.04, D if k % 2 else C, rump, fd, side)
        m.sphere(rump, (0.24, 0.18, 0.16), C, segs=12, rings=8)
    ctx.spine = [((0, 0.1, 1.6), (0, 1, z)) for z in (0.9, 0.5, 0.15, -0.2)]
    ctx.back_l = ((0, 0.1, 1.6), (-0.6, 0.8, 0.3))
    ctx.back_r = ((0, 0.1, 1.6), (0.6, 0.8, 0.3))
    ctx.wings = ((0, 0.1, 2.0), (0, 1, 0.45))
    ctx.tail = ((0, 0.5, 1.0), (0, 1, -0.4))
    ctx.glow_spots = [((0, 0.1, 1.45), (-1, 0.0, -0.1)), ((0, 0.1, 1.45), (1, 0.0, -0.1)),
                      ((0, 0.1, 1.6), (-0.6, 0.8, 0.3)), ((0, 0.1, 1.6), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (30, 55)
    ctx.eyes3 = [(26, 0), (36, -40), (36, 40)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (32, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Cobra (Rare, power 26): rearing cobra, wide hood with glowing eye markings, coils on the ground, fangs
# --------------------------------------------------------------------------
def _slab(m, P, X, N, w, h, thick, color, sides=6):
    """Flat rounded scute at P: long axis X, facing N."""
    N = Vector(N).normalized()
    X = Vector(X)
    X = (X - N * X.dot(N)).normalized()
    R = Matrix((X, N.cross(X).normalized(), N)).transposed()
    m.extrude(circle_poly(1.0, sides), thick, color, loc=Vector(P) + N * thick * 0.3, rot=R,
              bevel=min(0.025, thick * 0.4), scale=(w, h, 1.0))


def body_cobra(m):
    n0 = len(m.parts)
    C, D, L = "Hydra", "HydraDark", "Bone"
    cx, cy = 0.0, 0.32
    # --- shell: coils resting on the ground, the front of the body rearing up, a wedge head
    ctrl, a0, a1 = [], 246.0, 810.0
    for k in range(20):
        t = k / 19
        a = lerp(a0, a1, t)
        R = lerp(1.48, 0.66, t)
        lift = 0.3 * smoothstep((a - a0 - 300.0) / 120.0)    # the inner turn rides up on the outer one
        ctrl.append(Vector((cx + math.cos(math.radians(a)) * R, cy + math.sin(math.radians(a)) * R, lift)))
    n_sp = len(ctrl)
    ctrl += [Vector(p) for p in ((-0.28, cy + 0.66, 0.62), (-0.1, cy + 0.42, 1.2), (0.0, cy + 0.12, 1.9),
                                 (0.0, cy - 0.1, 2.5), (0.0, cy - 0.2, 3.0), (0.0, cy - 0.38, 3.32))]
    pts = catmull(ctrl, 3)
    nsp = (n_sp - 1) * 3
    rad = []
    for i in range(len(pts)):
        if i <= nsp:
            rad.append(0.03 + 0.34 * (i / nsp) ** 0.5)
        else:
            f = (i - nsp) / (len(pts) - 1 - nsp)
            rad.append(lerp(0.37, 0.23, f))
    for i in range(len(pts)):
        pts[i].z = max(pts[i].z + rad[i] - 0.01, rad[i] - 0.01) if i <= nsp else max(pts[i].z, rad[i] - 0.01)
    tan = []
    for i in range(len(pts)):
        tan.append((pts[min(len(pts) - 1, i + 1)] - pts[max(0, i - 1)]).normalized())
    s_len = [0.0]
    for i in range(1, len(pts)):
        s_len.append(s_len[-1] + (pts[i] - pts[i - 1]).length)
    kt = 12                                           # the thin tail tip (the Tail traits replace it)
    body = m.tube(pts[kt:], rad[kt:], C, sides=16)

    def band(c, n):
        i = min(range(kt, len(pts)), key=lambda j: (pts[j] - c).length_squared)
        if i > nsp - 2 and pts[i].z > 0.45 and n.dot(Vector((0, -1, -0.1)).normalized()) > 0.42:
            return L
        return D if math.sin(s_len[i] * 5.2) > 0.45 else None
    _recolor(body, band)
    F = Vector((0, -1, -0.18)).normalized()
    U = SIDE.cross(F).normalized() * -1
    if U.z < 0:
        U = -U
    S = F.cross(U).normalized()
    neck = pts[-1]
    H = neck + F * 0.26 + U * 0.04
    Mh = Matrix((S, F, U)).transposed()
    hp = lambda x, y, z: H + Mh @ Vector((x, y, z))
    skull = m.sphere(H, (0.4, 0.56, 0.25), C, rot=Mh, segs=20, rings=12)
    for v in skull.data.vertices:                    # wedge head: narrower toward the snout, flat on top
        lv = Mh.transposed() @ (v.co - H)
        f = max(0.0, lv.y / 0.5)
        lv.x *= 1 - 0.38 * f
        if lv.z > 0:
            lv.z *= 0.75
        v.co = H + Mh @ lv
    shell = [body, skull]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=H.copy(), head_r=0.42, s=1.0,
              foot=(cx, cy, 1.6, 1.6), waist_z=1.5, waist_c=(0, 0))
    k = min(range(nsp, len(pts)), key=lambda i: abs(pts[i].z - 1.5))
    ctx.waist_c = (pts[k].x, pts[k].y)
    st = m.bvh([skull])

    def dorsal(i):
        if i <= nsp:
            w = UP
        else:
            w = UP.lerp(Vector((0, 1, 0.2)).normalized(), min(1.0, (i - nsp) / 6))
        d = w - tan[i] * w.dot(tan[i])
        return d.normalized()
    # the hood: a wide curved sheet spread around the raised neck, ribbed in front
    rows = [i for i in range(nsp, len(pts)) if 1.95 <= pts[i].z <= 3.22]
    grid = []
    nc = 13
    for c in range(nc):
        x = -1 + 2 * c / (nc - 1)
        col = []
        for r, i in enumerate(rows):
            u = r / (len(rows) - 1)
            w = 0.92 * math.sin(math.pi * min(1.0, 0.1 + 0.9 * u ** 0.8)) ** 0.7 + 0.22
            col.append(pts[i] + SIDE * x * w + Vector((0, 0.06 - 0.26 * x * x, 0.04 * x * x)))
        grid.append(col)
    hood = _sheet(m, grid, C, thick=0.08)
    _recolor(hood, lambda c, n: D if n.y > 0.2 else None)
    for sx in (-1, 1):
        for x in (0.3, 0.55, 0.8):
            rib = [grid[int(round((sx * x + 1) / 2 * (nc - 1)))][r] for r in range(1, len(rows) - 1)]
            m.tube([p + Vector((0, -0.05, 0)) for p in rib], 0.022, D, sides=5)
    # glowing eye markings on the back of the hood
    zc = lerp(pts[rows[0]].z, pts[rows[-1]].z, 0.55)
    ic = min(rows, key=lambda i: abs(pts[i].z - zc))
    ht = m.bvh([hood])
    for sx in (-1, 1):
        P, N = _hit(ht, pts[ic] + SIDE * sx * 0.44, (0, 1, 0))
        X = SIDE - N * SIDE.dot(N)
        rot = Matrix((X.normalized(), N.cross(X).normalized(), N)).transposed()
        m.sphere(P + N * 0.01, (0.19, 0.16, 0.025), "Obsidian", rot=rot, segs=16, rings=6)
        m.torus(P + N * 0.03, 0.16, 0.032, "NeonGold", rot=rot, scale=(1.18, 1, 1), segs=24, rsegs=5, cls="neon")
        m.sphere(P + N * 0.035, (0.035, 0.1, 0.015), "NeonGold", rot=rot, segs=10, rings=4, cls="neon")
    for sx in (-1, 1):                                # angry slashes over the false eyes
        br = []
        for k2 in range(4):
            t = k2 / 3
            P, N = _hit(ht, pts[ic] + Vector((sx * lerp(0.7, 0.3, t), 0, lerp(0.3, 0.17, t))), (0, 1, 0))
            br.append(P + N * 0.03)
        m.tube(br, [0.02, 0.035, 0.035, 0.02], "NeonGold", sides=6, cls="neon")
    # pale belly scutes up the front of the raised body
    for i in range(nsp - 1, len(pts) - 2):
        d = dorsal(i)
        if pts[i].z < 0.5:
            continue
        side = d.cross(tan[i]).normalized()
        arc = [pts[i] + (-d * math.cos(math.radians(a)) + side * math.sin(math.radians(a))) * rad[i] * 1.01
               for a in range(-70, 71, 20)]
        m.tube(arc, 0.014, "BoneDark", sides=4)
    # open mouth with long fangs and a forked tongue
    Mj = Matrix.Rotation(math.radians(-32), 3, S) @ Mh
    jo = hp(0, -0.12, -0.1)
    jp = lambda x, y, z: jo + Mj @ Vector((x, y, z))
    m.sphere(jp(0, 0.34, -0.03), (0.22, 0.4, 0.07), C, rot=Mj, segs=14, rings=8)
    m.sphere(jp(0, 0.32, 0.03), (0.17, 0.34, 0.04), "Gum", rot=Mj, segs=12, rings=6)
    m.sphere(hp(0, 0.24, -0.15), (0.2, 0.34, 0.08), "Maw", rot=Mh, segs=12, rings=6)
    for sx in (-1, 1):
        fang(m, hp(sx * 0.12, 0.38, -0.12), (-U + F * 0.25), 0.34, 0.04, "Bone")
        teeth_row(m, [jp(sx * 0.13, y, 0.04) for y in (0.2, 0.34, 0.48)], -(Mj @ Vector((0, 0, -1))), 0.06)
    tg = catmull([jp(0, 0.2, 0.06), jp(0, 0.55, 0.08), jp(0, 0.86, 0.14)], 2)
    m.tube(tg, [0.035, 0.034, 0.03, 0.028, 0.024], "Gum", sides=6)
    for sx in (-1, 1):
        m.tube([tg[-1], tg[-1] + Mj @ Vector((sx * 0.08, 0.16, 0.04))], [0.022, 0.004], "Gum", sides=5)
    # fierce glowing eyes under heavy brow scales, head plates
    for sx in (-1, 1):
        P, N = _hit(st, hp(0, 0.12, 0.0), S * sx * 0.8 + F * 0.55 + U * 0.3)
        fierce_eye(m, ctx, P, N, 0.1, sx, iris="NeonGold", style="glow", lid=D, fwd=0.55, tilt=28)
        bn = (N + U * 1.2).normalized()
        _slab(m, P + U * 0.07 + N * 0.0 - F * 0.02, (F - U * 0.45 + S * sx * 0.1), bn, 0.17, 0.055, 0.05, D)
        m.tube([hp(sx * 0.33, -0.05, 0.02), hp(sx * 0.3, -0.3, -0.04)], [0.03, 0.012], D, sides=5)
    for y, w in ((-0.2, 0.16), (0.02, 0.13), (0.22, 0.1)):
        P, N = _hit(st, hp(0, y, 0.0), U)
        _slab(m, P - N * 0.025, F, N, w, 0.085, 0.03, D)
    for sx in (-1, 1):
        m.sphere(hp(sx * 0.08, 0.47, 0.06), 0.022, "Black", segs=6, rings=4)
    # dark crossbands carried by scales: a row of keeled dorsal scales over the coils
    for i in range(kt + 3, len(pts) - 4, 4):
        d = dorsal(i)
        if pts[i].z > 2.0:
            continue
        _slab(m, pts[i] + d * rad[i] * 0.82, tan[i], d, rad[i] * 0.42, rad[i] * 0.26, 0.04, D, sides=4)
    # thin tail tip with a horny spike (the Tail traits replace it)
    with body_slot(m, "tail"):
        m.tube(pts[:kt + 1], rad[:kt + 1], C, sides=12)
        m.cone(pts[0] + tan[0] * 0.02, 0.035, 0.16, "BoneDark", rot=align(-tan[0]), segs=6)
    i1, i2, i3 = nsp + 4, nsp + 8, nsp + 11
    ctx.spine = [(pts[i] - dorsal(i) * 0.1, dorsal(i)) for i in (nsp - 12, nsp - 4, i1, i2)]
    ctx.back_l = ((cx, cy, 0.3), (-0.75, 0.7, 0.6))
    ctx.back_r = ((cx, cy, 0.3), (0.75, 0.7, 0.6))
    ctx.wings = (pts[i2], dorsal(i2))
    ctx.tail = (pts[kt + 1], -tan[kt + 1])
    ctx.glow_spots = [((cx, cy, 0.3), (-1, -0.3, 0.2)), ((cx, cy, 0.3), (1, -0.3, 0.2)),
                      (pts[i1], (-1, -0.4, 0)), (pts[i1], (1, -0.4, 0))]
    ctx.horn_ang = (30, 42)
    ctx.eyes3 = [(26, 0), (36, -40), (36, 40)]
    ctx.antenna_ang = (22, 0)
    ctx.hat_ang = (8, 180)
    _ground(m, n0)
    return ctx


BODIES = dict(Ant=body_ant, Gecko=body_gecko, Mole=body_mole, Hornet=body_hornet, Piranha=body_piranha,
              Porcupine=body_porcupine, Owl=body_owl, Cobra=body_cobra)
BODY_DESC = dict(
    Ant="Common - soldier ant with a big wedge head, huge serrated mandibles, elbowed antennae, six thin hooked "
        "legs and a glowing orange acid sac showing through the gaster tip",
    Gecko="Common - sprawling gecko with a wide flat head, big lidless slit eyes, a ridge of small spikes, sticky "
          "round toe pads, a thick tail curled up in a spiral and glowing yellow spots along the flanks",
    Mole="Common - stocky star-nosed mole standing upright, oversized shovel hands with long bone claws, a pink "
         "star of feelers on the nose, tiny glowing eyes under a bony skull plate, short clawed legs",
    Hornet="Uncommon - giant hornet hovering off the ground, black and yellow striped abdomen with a long stinger, "
           "armoured thorax, big glowing compound eyes, toothed mandibles, four smoky glass wings, dangling legs",
    Piranha="Uncommon - deep-bodied piranha swimming in the air over a rippling pool, a huge underbite full of "
            "triangular teeth, a red belly, spiny fins, a forked tail and glowing red eyes",
    Porcupine="Uncommon - low round porcupine whose back is a mass of long bone quills with dark tips, a few "
              "glowing pink, a long snout with chisel teeth, small glowing eyes and long hooked claws",
    Owl="Rare - horned owl with huge glowing orange eyes in a pale facial disc, angry brows rising into sharp ear "
        "tufts, barred breast feathers, wings folded like a cloak, a hooked beak and heavy black talons",
    Cobra="Rare - rearing cobra over coils resting on the ground, a wide hood with glowing gold eye markings on "
          "the back, an open mouth with long fangs and a forked tongue, banded body and pale belly scutes",
)
