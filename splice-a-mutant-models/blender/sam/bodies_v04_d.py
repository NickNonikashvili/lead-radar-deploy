"""
v0.4 bodies (roster expansion, part d), the four top tiers:
    Celestial  Orbweaver, Skyserpent, Moonbear
    Cosmic     Singularity, Quasar
    Eternal    Chronowyrm, Worldroot
    tier 12    Null (its tier name shows as ?@$73.gndkx!)

Cool-creature style (see bodies_tier_a.py and the v0.3 section of mutant_base.py); every body follows
the BODY CONTRACT at the top of mutant_base.py. Design data: roster_v04.NEW_BODIES.
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, smoothstep, circle_poly, star_poly, swatch_uv
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, head_dir, decal,
                          tangent_frame, clamp_z, body_slot)
from .bodies_tier_a import _conform  # noqa: F401
from .bodies_tier_b import _ell, _frame, _ground, _tufts, _dleg, _ear  # noqa: F401
from .bodies_tier_d import _rock, _crack  # noqa: F401
from .bodies_tier_e import (_mframe, _wp, _flat, _smooth_poly, _crescent, _recolor, _spine_at, _ring_dir,
                            _basis, _slab, _sail, _xz_plate, _yz_plate)  # noqa: F401


# --------------------------------------------------------------------------
# shared helpers
# --------------------------------------------------------------------------
def _hash(i, seed=0):
    """Deterministic 0..1 noise."""
    x = math.sin(i * 12.9898 + seed * 78.233) * 43758.5453
    return x - math.floor(x)


def _star_dot(m, P, N, big=False, dot="NeonWhite", lift=0.02):
    """A glowing star on the surface: a dot, and a four-point sparkle for the big ones."""
    m.sphere(P + N * lift, 0.062 if big else 0.042, dot, segs=8, rings=5, cls="neon")
    if big:
        m.star(P + N * (lift + 0.005), 0.15, 0.025, dot, r_in=0.04, n=4, rot=align(N, 45.0 * big), cls="neon")


def _sky_lines(m, ctx, core, stars, line="NeonCyan", dot="NeonWhite", lift=0.022, r=0.02):
    """A constellation on the shell around `core`: stars = [(direction, big)], joined by neon lines
    that follow the surface."""
    core = Vector(core)
    dirs = [Vector(d).normalized() for d, _ in stars]
    for d, (_, big) in zip(dirs, stars):
        P, N = surf(ctx, core, d)
        _star_dot(m, P, N, big, dot)
    for d0, d1 in zip(dirs[:-1], dirs[1:]):
        seg = []
        for k in range(6):
            P, N = surf(ctx, core, d0.lerp(d1, k / 5.0).normalized())
            seg.append(P + N * lift)
        m.tube(seg, r, line, sides=5, cls="neon")


def _seg_leg(m, pts, radii, color, joint=None, sides=8, tip=None, jsegs=8):
    """Jointed leg through pts (hip ... tip), one tube per segment, a knob at every joint (a lighter copy of
    bodies_tier_a._seg_leg; the rig tool finds legs by this name)."""
    pts = [Vector(p) for p in pts]
    n = len(pts)
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]
        ra, rb = radii[i], radii[i + 1]
        col = tip if (tip and i == n - 2) else color
        m.tube([a, a.lerp(b, 0.45), b], [ra, max(ra, rb) * 1.08, rb], col, sides=sides)
        if i > 0:
            m.sphere(a, ra * 1.18, joint or color, segs=jsegs, rings=max(4, jsegs // 2 + 1))
    return pts


def _gear_poly(r, teeth=10, depth=0.18, hole=0.0):
    """Outline of a cog: `teeth` square teeth of relative depth `depth`."""
    pts = []
    n = teeth * 4
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        rr = r if (i % 4) in (0, 1) else r * (1 - depth)
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    return pts


# --------------------------------------------------------------------------
# Orbweaver (Celestial, power 13,000): night-sky spider, silver needle legs, a ring of glowing web
# --------------------------------------------------------------------------
def body_orbweaver(m):
    n0 = len(m.parts)
    C, D, L = "Starwhale", "StarwhaleDark", "StarwhaleLight"
    S, SD = "Silver", "Steel"
    cc = Vector((0, -0.62, 1.6))
    ceph = m.sphere(cc, (0.56, 0.68, 0.42), C, rot=(-8, 0, 0), segs=22, rings=12)
    ac = Vector((0, 0.66, 2.2))
    arot = Matrix.Rotation(math.radians(24), 3, "X")
    abd = m.sphere(ac, (0.96, 1.08, 0.92), C, rot=arot, segs=28, rings=16)
    band = Vector((0.78, 0.25, -0.58)).normalized()          # the milky way across the abdomen

    def sky(c, n):
        o = c - ac
        if n.z > 0.62 and abs(o.normalized().dot(band)) > 0.2:
            return D
        w = 0.17 + 0.06 * math.sin(7.0 * math.atan2(o.y, o.x))
        if abs(o.normalized().dot(band)) < w:
            return L
        if n.z < -0.5:
            return D
        return None
    _recolor(abd, sky)
    shell = [ceph, abd]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=cc.copy(), head_r=0.55, s=0.95, foot=(0, -0.2, 1.95, 1.85), waist_z=1.6, waist_c=(0, -0.55))
    # pedicel and spinnerets
    m.tube(catmull([cc + Vector((0, 0.55, 0.05)), Vector((0, 0.05, 1.78)), ac + Vector((0, -0.8, -0.42))], 2), 0.15,
           D, sides=10)
    P, N = surf(ctx, ac, (0, 1, -0.35))
    for sx in (-1, 0, 1):
        m.cone(P - N * 0.06 + Vector((sx * 0.1, 0, 0)), 0.08, 0.2, S, rot=align((N + Vector((sx * 0.3, 0, 0))).normalized()),
               segs=7)
    # constellations and star specks on the night-sky abdomen
    _sky_lines(m, ctx, ac, [((0.55, -0.1, 0.9), 2), ((0.82, 0.3, 0.55), 0), ((0.6, 0.7, 0.45), 1),
                            ((0.25, 0.95, 0.45), 0), ((0.1, 0.55, 0.9), 0)])
    _sky_lines(m, ctx, ac, [((-0.35, -0.2, 0.95), 1), ((-0.75, 0.1, 0.65), 0), ((-0.9, 0.45, 0.2), 1),
                            ((-0.55, 0.85, 0.35), 0)])
    _sky_lines(m, ctx, ac, [((0.95, -0.25, 0.0), 0), ((0.85, 0.35, -0.1), 1), ((0.55, 0.85, -0.15), 0)])
    for k, d in enumerate(((0.3, 0.3, 1.0), (-0.15, 0.85, 0.75), (0.95, 0.0, 0.3), (-0.95, -0.1, 0.25),
                           (0.35, -0.75, 0.55), (-0.7, 0.55, -0.35), (0.7, 0.6, -0.4), (0.0, 1.0, 0.0),
                           (-0.4, 0.2, 0.9), (0.75, -0.55, 0.2))):
        P, N = surf(ctx, ac, d)
        m.sphere(P + N * 0.015, 0.03 + 0.012 * (k % 3), "NeonWhite", segs=6, rings=4, cls="neon")
    # crescent moon on the front of the abdomen
    P, N = surf(ctx, ac, (0.42, -0.5, 0.78))
    disc = m.extrude(circle_poly(0.34, 24), 0.04, "NightDark", loc=P, rot=align(N))
    _conform(disc, ctx.bvh, P, N, lift=0.012)
    moon = m.extrude(_crescent(0.3, rot=125), 0.05, "NeonWhite", loc=P, rot=align(N), cls="neon")
    _conform(moon, ctx.bvh, P, N, lift=0.03)
    # silver plates and a star crest on the head
    for sx in (-1, 1):
        P, N = surf(ctx, cc, (sx * 0.45, 0.2, 1))
        plate(m, P, N, (0.2, 0.3), S, thick=0.05, sides=6, roll=sx * 25)
    P, N = surf(ctx, cc, (0, 0.15, 1))
    m.star(P + N * 0.05, 0.16, 0.05, "NeonCyan", r_in=0.05, n=4, rot=align(N, 45), cls="neon")
    for k, y in enumerate((-0.15, 0.25)):
        P, N = surf(ctx, cc, (0, y, 1))
        spike(m, P - N * 0.03, (N + Vector((0, 0.7, 0.2))).normalized(), 0.06, 0.26 - 0.06 * k, S, sides=4)
    # eye cluster: two big glowing eyes and a ring of small star eyes
    for sx in (-1, 1):
        P, N = surf(ctx, cc, (sx * 0.26, -0.9, 0.42))
        fierce_eye(m, ctx, P, N, 0.15, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.5)
        for d, r in (((sx * 0.55, -0.72, 0.5), 0.06), ((sx * 0.18, -0.62, 0.8), 0.055), ((sx * 0.42, -0.5, 0.78), 0.045)):
            P, N = surf(ctx, cc, d)
            m.sphere(P - N * 0.012, r * 1.3, "Black", segs=10, rings=6)
            m.sphere(P + N * 0.012, r, "NeonWhite", segs=10, rings=6, cls="neon")
    # chelicerae with silver fangs, pedipalps
    for sx in (-1, 1):
        P, N = surf(ctx, cc, (sx * 0.25, -1, -0.25))
        b = P + Vector((sx * 0.01, -0.1, -0.38))
        m.tube(catmull([P - N * 0.08, P + Vector((0, -0.12, -0.18)), b], 2), [0.12, 0.12, 0.11, 0.1, 0.08], D,
               sides=10)
        m.torus(b + Vector((0, 0, 0.07)), 0.09, 0.022, "NeonCyan", rot=(12, 0, 0), segs=12, rsegs=4, cls="neon")
        fang(m, b + Vector((0, -0.03, 0.02)), (-sx * 0.4, -0.55, -1), 0.42, 0.065, S, bend=(-sx, 0.5, 0))
        p0 = surf(ctx, cc, (sx * 0.7, -0.7, -0.15))[0]
        pp = [p0, p0 + Vector((sx * 0.26, -0.22, 0.16)), p0 + Vector((sx * 0.34, -0.42, -0.22))]
        m.tube([pp[0], pp[1]], [0.05, 0.042], D, sides=6)
        m.tube([pp[1], pp[2]], [0.042, 0.0], S, sides=6)
        m.sphere(pp[1], 0.05, L, segs=8, rings=5)
    # eight thin silver needle legs, glowing knee rings
    angs = (40, 68, 100, 131)
    lens = (0.98, 0.94, 0.9, 0.98)
    lift = (1.3, 1.42, 1.5, 1.4)
    for sx in (-1, 1):
        for i, a in enumerate(angs):
            ar = math.radians(a)
            h = Vector((sx * math.sin(ar), -math.cos(ar), 0))
            s = lens[i]
            hip = cc + h * 0.34 + Vector((0, 0, -0.06))
            kn = hip + h * 0.64 * s + UP * lift[i]
            mid = kn + h * 0.66 * s - UP * 1.05
            an = mid + h * 0.44 * s - UP * (mid.z - 0.42)
            tp = an + h * 0.16 * s - UP * (an.z - 0.02)
            _seg_leg(m, [hip, kn, mid, an, tp], [0.07, 0.058, 0.046, 0.034, 0.0], S, joint=D, sides=6, tip=SD,
                     jsegs=8)
            t = (mid - kn).normalized()
            m.torus(kn + t * 0.11, 0.058, 0.02, "NeonCyan", rot=align(t), segs=10, rsegs=4, cls="neon")
    # ring of glowing web spun from the spinnerets (the Tail traits replace it)
    with body_slot(m, "tail"):
        W = Vector((0, 1.86, 2.5))
        ex = Vector((1, 0, 0))
        ey = Vector((0, math.sin(math.radians(14)), math.cos(math.radians(14))))
        nw = ex.cross(ey)
        R = 1.46
        wp = lambda r, a: W + (ex * math.cos(a) + ey * math.sin(a)) * r
        m.torus(W, R, 0.05, "NeonCyan", rot=align(nw), segs=64, rsegs=5, cls="neon")
        m.torus(W - nw * 0.02, R + 0.08, 0.035, S, rot=align(nw), segs=64, rsegs=4)
        nsp = 16
        for k in range(nsp):
            a = 2 * math.pi * (k + 0.5) / nsp
            m.tube([wp(0.1, a), wp(R * 0.5, a), wp(R, a)], 0.016, "NeonWhite", sides=4, cls="neon")
        spiral = []
        turns = 5.2
        for j in range(int(turns * nsp) + 1):
            a = 2 * math.pi * (j + 0.5) / nsp
            r = 0.26 + (R - 0.36) * j / (turns * nsp)
            spiral.append(wp(r, a))
        m.tube(spiral, 0.017, "NeonCyan", sides=4, cls="neon")
        for j in range(3, len(spiral) - 1, 7):
            m.sphere(spiral[j] - nw * 0.01, 0.04, "NeonWhite", segs=6, rings=4, cls="neon")
        for a, r in ((40, 1.08), (155, 0.82), (250, 1.25), (310, 0.62)):
            m.star(wp(r, math.radians(a)) - nw * 0.02, 0.12, 0.03, "NeonWhite", r_in=0.035, n=4,
                   rot=align(nw, a), cls="neon")
        m.torus(W, 0.12, 0.03, S, rot=align(nw), segs=16, rsegs=5)
        P, N = surf(ctx, ac, (0, 1, -0.35))
        m.tube([P, P.lerp(W, 0.5) + Vector((0, 0, -0.08)), W], 0.018, "NeonWhite", sides=4, cls="neon")
        for k in range(8):                                    # silver anchor needles on the rim
            a = 2 * math.pi * k / 8 + 0.2
            d = (ex * math.cos(a) + ey * math.sin(a))
            spike(m, wp(R + 0.06, a), d, 0.04, 0.26, S, sides=4)
    ctx.spine = [((0, -0.66, 1.5), (0, -0.2, 1)), (ac, (0, 0.05, 1)), (ac, (0, 0.5, 1)), (ac, (0, 0.9, 0.5))]
    ctx.back_l = (ac, (-0.85, 0.25, 0.45))
    ctx.back_r = (ac, (0.85, 0.25, 0.45))
    ctx.wings = (ac, (0, 0.1, 1))
    ctx.tail = (ac - Vector((0, 0, 0.1)), (0, 1, -0.15))
    ctx.glow_spots = [(ac, (-1, 0.1, 0.1)), (ac, (1, 0.1, 0.1)), (ac, (-0.6, 0.7, 0.3)), (ac, (0.6, 0.7, 0.3))]
    ctx.horn_ang = (36, 40)
    ctx.eyes3 = [(20, 0), (30, -40), (30, 40)]
    ctx.antenna_ang = (28, 0)
    ctx.hat_ang = (14, 180)
    ctx.cosmic_side = -1
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Skyserpent (Celestial, power 17,000): cloud-white sky dragon floating in S-curves, holding a moon pearl
# --------------------------------------------------------------------------
def _path_frames(pts):
    """Tangent, dorsal (up, square to the tangent) and side (+X when the tangent runs back) per point."""
    out = []
    n = len(pts)
    for i in range(n):
        t = (pts[min(n - 1, i + 1)] - pts[max(0, i - 1)]).normalized()
        d = UP - t * UP.dot(t)
        d = d.normalized() if d.length > 1e-4 else Vector((0, -1, 0))
        out.append((t, d, t.cross(d).normalized()))
    return out


def _puff(m, P, N, r, c1="Snow", c2="Lunar", c3="Sky", seed=0):
    """A cloud puff: three overlapping balls sitting on the surface at P (normal N)."""
    t1, t2 = tangent_frame(N)
    a = 2 * math.pi * _hash(seed, 3)
    o = t1 * math.cos(a) + t2 * math.sin(a)
    m.sphere(P + N * r * 0.55, r, c1, segs=9, rings=6)
    m.sphere(P + N * r * 0.3 + o * r * 0.85, r * 0.72, c2, segs=8, rings=6)
    m.sphere(P + N * r * 0.25 - o * r * 0.8 + (t1 * o.y - t2 * o.x) * r * 0.2, r * 0.6, c3, segs=8, rings=5)


def body_skyserpent(m):
    n0 = len(m.parts)
    C, D, L = "Lunar", "LunarDark", "Sky"
    ox = 0.08                      # the body trails back and to its left in vertical S-curves
    ctrl = [(ox - 0.74, -1.16, 2.9), (ox - 0.52, -0.82, 2.42), (ox - 0.24, -0.5, 1.76), (ox - 0.02, -0.12, 1.36),
            (ox + 0.24, 0.12, 1.5), (ox + 0.44, 0.24, 2.14), (ox + 0.82, 0.48, 2.64), (ox + 1.2, 0.82, 2.48),
            (ox + 1.36, 1.14, 1.92), (ox + 1.26, 1.3, 1.44), (ox + 1.02, 1.2, 1.2)]
    pts = catmull([Vector(p) for p in ctrl], 5)
    n = len(pts)
    rad = []
    for i in range(n):
        u = i / (n - 1)
        if u < 0.22:
            rad.append(0.3 + 0.08 * smoothstep(u / 0.22))
        else:
            rad.append(0.38 * (1 - 0.84 * ((u - 0.22) / 0.78) ** 1.15))
    fr = _path_frames(pts)

    def scales(c, nn):
        i = min(range(n), key=lambda k: (pts[k] - c).length_squared)
        dd = nn.dot(fr[i][1])
        if dd < -0.55:
            return L
        if dd > 0.62:
            return D
        return None
    body = []                      # four overlapping pieces (neck, then three tail lengths) so the walk rig can wave it
    for a, b in ((0, 15), (15, 25), (25, 35), (35, n - 1)):
        i0, i1 = max(0, a - 2), min(n - 1, b + 1)
        seg = m.tube(pts[i0:i1 + 1], [rad[i] * (0.97 if (i < a or i > b) else 1.0) for i in range(i0, i1 + 1)], C,
                     sides=14)
        _recolor(seg, scales)
        body.append(seg)
    # head: long snout, bulbous nose, heavy brows
    F = Vector((0, -1, -0.14)).normalized()
    U = SIDE.cross(F).normalized() * -1
    if U.z < 0:
        U = -U
    Sd = F.cross(U).normalized()
    H = Vector((ox - 0.76, -1.52, 3.04))
    Mh = Matrix((Sd, F, U)).transposed()
    hk = 1.12
    hp = lambda x, y, z: H + Mh @ (Vector((x, y, z)) * hk)
    skull = m.sphere(H, (0.34 * hk, 0.4 * hk, 0.3 * hk), C, rot=Mh, segs=18, rings=10)
    snout = m.sphere(hp(0, 0.44, -0.05), (0.23 * hk, 0.42 * hk, 0.17 * hk), C, rot=Mh, segs=16, rings=10)
    shell = body + [skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=H.copy(), head_r=0.46, s=0.9,
              foot=(ox + 0.25, 0.1, 1.45, 1.4), waist_z=2.6, waist_c=(ox - 0.58, -0.92))
    m.sphere(hp(0, 0.84, 0.03), (0.17 * hk, 0.1 * hk, 0.11 * hk), D, rot=Mh, segs=12, rings=8)
    for sx in (-1, 1):
        m.sphere(hp(sx * 0.08, 0.92, 0.06), 0.035, "Black", segs=8, rings=4)
    m.tube(catmull([hp(0, 0.78, 0.13), hp(0, 0.45, 0.18), hp(0, 0.1, 0.28), hp(0, -0.2, 0.31)], 2),
           [0.035, 0.05, 0.06, 0.06, 0.06, 0.05, 0.035], D, sides=6)
    # open jaw with fangs and a row of teeth
    Mj = Matrix.Rotation(math.radians(-22), 3, Sd) @ Mh
    jo = hp(0, -0.02, -0.13)
    jp = lambda x, y, z: jo + Mj @ (Vector((x, y, z)) * hk)
    m.sphere(jp(0, 0.4, -0.04), (0.19 * hk, 0.42 * hk, 0.09 * hk), D, rot=Mj, segs=14, rings=8)
    m.sphere(hp(0, 0.36, -0.15), (0.16 * hk, 0.38 * hk, 0.1 * hk), "Maw", rot=Mh, segs=12, rings=6)
    m.sphere(jp(0, 0.36, 0.03), (0.14 * hk, 0.34 * hk, 0.05 * hk), "Gum", rot=Mj, segs=10, rings=6)
    for sx in (-1, 1):
        teeth_row(m, [hp(sx * 0.17, y, -0.12) for y in (0.3, 0.44, 0.58)], -U, 0.08)
        fang(m, hp(sx * 0.15, 0.72, -0.08), -U + F * 0.15, 0.26, 0.05, "Bone")
        fang(m, jp(sx * 0.12, 0.7, 0.03), Mj @ Vector((0, 0.2, 1)), 0.17, 0.04, "Bone")
        for k, y in enumerate((0.1, 0.32)):                          # chin beard
            spike(m, jp(sx * 0.08, y, -0.08), (-U * 1.0 - F * 0.5 + Sd * sx * 0.2), 0.05, 0.24 - 0.05 * k, C,
                  sides=4)
    # glowing eyes under heavy brows
    for sx in (-1, 1):
        P, N = surf(ctx, hp(0, 0.2, 0.06), Sd * sx * 0.8 + F * 0.55 + U * 0.3)
        fierce_eye(m, ctx, P, N, 0.105, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.5, tilt=22)
        m.tube(catmull([hp(sx * 0.08, 0.4, 0.17), hp(sx * 0.21, 0.24, 0.25), hp(sx * 0.32, 0.02, 0.22)], 2),
               [0.04, 0.06, 0.065, 0.055, 0.035], D, sides=8)
        neon_line(m, [hp(sx * 0.28, 0.3, -0.06), hp(sx * 0.33, 0.1, -0.04), hp(sx * 0.33, -0.12, 0.04)], 0.022,
                  "NeonCyan")
    # long whiskers flowing back from the snout
    for sx in (-1, 1):
        b = hp(sx * 0.18, 0.76, -0.02)
        w = catmull([b, b + Sd * sx * 0.28 + F * 0.06, b + Sd * sx * 0.62 - F * 0.3 - U * 0.16,
                     b + Sd * sx * 0.8 - F * 0.92 - U * 0.5, b + Sd * sx * 0.66 - F * 1.45 - U * 0.72], 4)
        m.tube(w, taper(len(w), 0.04, 0.012), L, sides=5)
        m.sphere(w[-1], 0.045, "NeonCyan", segs=8, rings=5, cls="neon")
        b2 = jp(sx * 0.1, 0.55, -0.06)
        w2 = catmull([b2, b2 - U * 0.25 + Sd * sx * 0.12, b2 - U * 0.5 + Sd * sx * 0.05 - F * 0.2,
                      b2 - U * 0.62 - F * 0.42], 3)
        m.tube(w2, taper(len(w2), 0.03, 0.01), L, sides=5)
    # cheek frills
    for sx in (-1, 1):
        for k, (y, z, ln) in enumerate(((-0.02, -0.08, 0.42), (-0.16, 0.02, 0.5), (-0.28, 0.14, 0.4))):
            spike(m, hp(sx * 0.27, y, z), (Sd * sx * 0.8 - F * 0.75 + U * (0.1 + 0.15 * k)).normalized(), 0.06,
                  ln, L, sides=4)
    # antler horns (the Horns traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            b = hp(sx * 0.16, -0.12, 0.24)
            pts_h = horn(m, b, (-F * 0.8 + U * 0.75 + Sd * sx * 0.3), 1.0, 0.09, "Night", curl=(-F * 0.6 + U * 0.4),
                         amount=0.35, ridges=2, ridge_color="NeonCyan", sides=8, n=4)
            tb = pts_h[len(pts_h) // 3]
            horn(m, tb, (U * 1.0 - F * 0.1 + Sd * sx * 0.25), 0.38, 0.05, "Night", curl=(-F), amount=0.3, n=3,
                 sides=6)
            tb2 = pts_h[len(pts_h) * 2 // 3]
            horn(m, tb2, (U * 0.8 - F * 0.3 + Sd * sx * 0.55), 0.28, 0.04, "Night", curl=(-F), amount=0.3, n=3,
                 sides=6)
    # cloud mane behind the head
    for k, (y, z, sx) in enumerate(((-0.3, 0.12, 0), (-0.34, -0.05, 1), (-0.34, -0.05, -1))):
        P, N = surf(ctx, hp(0, y, 0), (U * 0.7 - F * 0.6 + Sd * sx * 0.8).normalized())
        _puff(m, P - N * 0.06, N, 0.17, seed=40 + k)
    # belly scutes and neon flank markings
    for i in range(3, n - 6, 4):
        t, d, sd = fr[i]
        _slab(m, pts[i] - d * rad[i] * 0.93, sd, -d, rad[i] * 0.8, 0.15, 0.05, L)
    for sx in (-1, 1):
        for j0 in range(5, n - 10, 8):
            seg = []
            for j in range(j0, j0 + 4):
                t, d, sd = fr[j]
                seg.append(pts[j] + (sd * sx * 0.9 + d * 0.42).normalized() * (rad[j] + 0.004))
            m.tube(seg, 0.022, "NeonCyan", sides=4, cls="neon")
    for i in range(4, n - 4, 4):
        t, d, sd = fr[i]
        q = (sd * (1 if i % 8 else -1) * 0.7 + d * 0.7).normalized()
        m.sphere(pts[i] + q * rad[i], 0.03, "NeonWhite", segs=6, rings=4, cls="neon")
    # two small clawed arms, the left one holding a moon pearl
    ia = 9
    t, d, sd = fr[ia]
    for sx in (-1, 1):
        sh = pts[ia] + (sd * sx * 0.75 - d * 0.45).normalized() * rad[ia] * 0.85
        el = sh + sd * sx * 0.3 - UP * 0.22 + Vector((0, 0.06, 0))
        wr = el + Vector((sx * 0.02, -0.34, -0.06))
        _ell(m, sh, el, 0.1, 0.1, C, pad=0.06, segs=10, rings=7)
        m.tube([el, el.lerp(wr, 0.5), wr], [0.085, 0.08, 0.07], C, sides=8)
        m.sphere(el, 0.085, D, segs=8, rings=6)
        spike(m, el + Vector((sx * 0.04, 0.04, 0)), (sx * 0.4, 0.8, 0.3), 0.04, 0.2, L, sides=4)
        m.sphere(wr + Vector((0, -0.05, -0.02)), (0.1, 0.11, 0.08), D, segs=10, rings=6)
        hand = wr + Vector((0, -0.08, -0.02))
        for k in range(4):
            a = math.radians(-60 + 40 * k)
            dd = Vector((math.sin(a) * 0.6, -math.cos(a) * 0.8, 0.25 if sx > 0 else -0.35)).normalized()
            claw(m, hand + dd * 0.06, dd, 0.17, 0.03, "Claw", bend=(0, 0, 1) if sx > 0 else (0, 0, -1), sides=5)
        if sx > 0:
            pc = hand + Vector((0.02, -0.16, 0.1))
            m.sphere(pc, 0.13, "NeonCyan", segs=12, rings=8, cls="neon")
            m.sphere(pc, 0.17, "Sky", segs=12, rings=8, cls="glass", alpha=0.45)
            m.extrude(_crescent(0.1, rot=40), 0.03, "NeonWhite", loc=pc + Vector((0.04, -0.17, 0.02)),
                      rot=align((0.25, -1, 0.1)), cls="neon")
    # cloud puffs along the spine (the Spikes traits replace them)
    with body_slot(m, "spine"):
        for k, i in enumerate(range(7, n - 8, 7)):
            t, d, sd = fr[i]
            _puff(m, pts[i] + d * rad[i] * 0.72, d, 0.1 + 0.36 * rad[i], seed=k)
            spike(m, pts[i + 2] + d * rad[i + 2] * 0.85, (d - t * 0.7).normalized(), 0.05, 0.12 + 0.3 * rad[i + 2],
                  D, sides=4)
    # cloud tuft and fin at the tail tip (the Tail traits replace them)
    with body_slot(m, "tail"):
        t, d, sd = fr[n - 2]
        E = pts[-1]
        for k, (a, ln) in enumerate(((-40, 0.42), (0, 0.55), (40, 0.42))):
            q = (t * 0.6 + sd * math.sin(math.radians(a)) + d * 0.3).normalized()
            spike(m, E - t * 0.06, q, 0.06, ln, L, sides=4)
        for k in range(3):
            q = (d * 0.6 + sd * (k - 1) * 0.8 + t * 0.3).normalized()
            _puff(m, E + q * 0.08, q, 0.12, seed=60 + k)
        m.sphere(E + t * 0.04, 0.07, "NeonCyan", segs=8, rings=6, cls="neon")
    # a cloud bank on the ground under it, with a misty swirl (the ground traits replace it)
    with body_slot(m, "ground"):
        gc = Vector((ox + 0.05, -0.02, 0.0))
        for k, (a, r, s_, col) in enumerate(((0, 0.0, 0.46, C), (30, 0.5, 0.28, "Snow"), (110, 0.52, 0.3, L),
                                             (190, 0.5, 0.27, "Snow"), (270, 0.52, 0.3, C))):
            q = gc + Vector((math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r, 0))
            m.sphere(q, (s_ * 1.3, s_ * 1.2, s_ * 0.5), col, segs=10, rings=5, cut_below=0.0)
        m.torus(gc + Vector((0, 0, 0.04)), 0.92, 0.035, "NeonCyan", segs=32, rsegs=4, cls="neon")
        m.sphere(gc, (0.98, 0.98, 0.04), L, segs=24, rings=6, cls="glass", alpha=0.35)
        bz = pts[15]
        sw = []
        for j in range(14):
            tt = j / 13
            a = tt * 4.0
            r = 0.12 + 0.42 * tt
            sw.append(Vector((bz.x * (1 - tt) + gc.x * tt + math.cos(a) * r, bz.y * (1 - tt) + gc.y * tt + math.sin(a) * r,
                              lerp(bz.z - rad[15] * 0.8, 0.32, tt ** 0.9))))
        m.tube(sw, taper(14, 0.08, 0.03), L, sides=8, cls="glass", alpha=0.45)
        for j in (3, 7, 11):
            m.star(sw[j], 0.09, 0.025, "NeonWhite", r_in=0.03, n=4, rot=(90, 0, 40 * j), cls="neon")
    ib, iw = 30, 6
    ctx.spine = [(pts[i] - fr[i][1] * 0.1, fr[i][1]) for i in (8, 14, 28, 34)]
    ctx.back_l = (pts[ib], (-0.7, 0.2, 0.7))
    ctx.back_r = (pts[ib], (0.7, 0.2, 0.7))
    ctx.wings = (pts[iw], (fr[iw][1] + UP).normalized())
    ctx.tail = (pts[n - 8], fr[n - 8][0])
    ctx.glow_spots = [(pts[12], (-1, 0, 0)), (pts[12], (1, 0, 0)), (pts[24], (-1, 0, 0.2)), (pts[24], (1, 0, 0.2))]
    ctx.horn_ang = (34, 44)
    ctx.eyes3 = [(26, 0), (36, -40), (36, 40)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (12, 180)
    ctx.unicorn_ang = (36, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Moonbear (Celestial, power 26,000): huge night-blue bear, glowing crescent on the chest, starry fur tips
# --------------------------------------------------------------------------
def _star_tuft(m, P, d, r, h, color, tip="NeonWhite", star=True):
    """Angular fur tuft (three hard spikes); the main spike ends in a little glowing star."""
    d = Vector(d).normalized()
    t1, t2 = tangent_frame(d)
    spike(m, P, d, r, h, color, sides=4)
    spike(m, P + t1 * r * 0.9, (d + t1 * 0.45).normalized(), r * 0.75, h * 0.7, color, sides=4)
    spike(m, P - t1 * r * 0.9, (d - t1 * 0.45).normalized(), r * 0.75, h * 0.7, color, sides=4)
    if star:                                   # the tip of the main spike glows
        m.cone(P + d * h * 0.6, r * 0.36, h * 0.3, tip, rot=align(d), segs=4, smooth=False, cls="neon")


def _leg(m, hip, knee, foot, r, color, paw=None, claw_color="Lunar", toes=4, claw_len=0.22, sides=12, roots=0,
         root_color=None, seed=0):
    """Heavy leg: a thick thigh, a shin and a broad paw on the ground with long claws. roots > 0 gives a
    tree-trunk leg instead: the shin flares out and splits into that many roots gripping the ground."""
    hip, knee, foot = Vector(hip), Vector(knee), Vector(foot)
    _ell(m, hip, knee, r * 1.15, r * 1.2, color, pad=r * 0.5, segs=12, rings=8)
    if roots:
        rc = root_color or color
        m.tube([knee, knee.lerp(foot, 0.45), foot + UP * r * 0.7, foot + UP * r * 0.2],
               [r * 0.9, r * 0.82, r * 1.0, r * 1.25], color, sides=sides)
        m.sphere(knee, r * 0.92, color, segs=10, rings=6)
        for k in range(roots):
            a = 2 * math.pi * (k + 0.5 * _hash(k, seed)) / roots + 0.4
            d = Vector((math.sin(a), -math.cos(a), 0))
            b = foot + UP * r * 0.5 + d * r * 0.7
            ln = r * (1.6 + 0.8 * _hash(k, seed + 3))
            pts = catmull([b, b + d * ln * 0.45 - UP * r * 0.2, b + d * ln * 0.85 - UP * r * 0.45,
                           b + d * ln * 1.05 - UP * r * 0.7], 2)
            m.tube(pts, taper(len(pts), r * 0.42, r * 0.06), rc, sides=6)
            if k % 2 == 0:
                q = pts[3]
                d2 = (d + Vector((d.y, -d.x, 0)) * 0.9).normalized()
                m.tube([q, q + d2 * ln * 0.3 - UP * r * 0.25], [r * 0.16, r * 0.03], rc, sides=5)
        return
    m.tube([knee, knee.lerp(foot, 0.5), foot + UP * r * 0.55], [r * 0.86, r * 0.8, r * 0.72], color, sides=sides)
    m.sphere(knee, r * 0.86, color, segs=10, rings=6)
    pc = foot + Vector((0, -r * 0.3, r * 0.4))
    m.sphere(pc, (r * 0.98, r * 1.25, r * 0.46), paw or color, segs=12, rings=7)
    for k in range(toes):
        a = (k - (toes - 1) / 2) * 0.36
        d = Vector((math.sin(a), -math.cos(a), 0))
        tip = pc + d * r * 1.0 - UP * r * 0.12
        m.sphere(tip, r * 0.27, paw or color, segs=8, rings=5)
        claw(m, tip + d * r * 0.16, (d - UP * 0.3).normalized(), claw_len, r * 0.13, claw_color, sides=6)


def body_moonbear(m):
    n0 = len(m.parts)
    C, D, L = "Night", "NightDark", "Lunar"
    H = Vector((0, -0.86, 2.72))
    core = Vector((0, 0.02, 2.08))
    chest = m.sphere(core, (1.06, 0.82, 0.94), C, rot=(24, 0, 0), segs=22, rings=12)
    for v in chest.data.vertices:                    # massive shoulders, narrower belly
        v.co.x *= 0.84 + 0.22 * max(-1.0, min(1.0, (v.co.z - 2.0) / 0.9))
    _recolor(chest, lambda c, nn: D if nn.z < -0.45 else None)
    hips = m.sphere((0, 0.3, 1.22), (0.78, 0.64, 0.64), C, segs=18, rings=10)
    head = m.sphere(H, (0.5, 0.46, 0.46), C, segs=18, rings=12)
    muzzle = m.sphere(H + Vector((0, -0.36, -0.12)), (0.27, 0.3, 0.22), "LunarDark", rot=(-8, 0, 0), segs=16,
                      rings=10)
    shell = [chest, hips, head, muzzle]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=H.copy(), head_r=0.5, s=1.1, foot=(0, 0.0, 1.7, 1.4), waist_z=1.35, waist_c=(0, 0.22))
    # muzzle: black nose, snarl with fangs
    m.sphere(H + Vector((0, -0.66, -0.04)), (0.12, 0.08, 0.08), "Black", segs=12, rings=8)
    m.tube([H + Vector((0, -0.62, -0.1)), H + Vector((0, -0.64, -0.2))], 0.022, D, sides=6)
    mo = H + Vector((0, -0.55, -0.27))
    m.sphere(mo, (0.2, 0.08, 0.07), "Maw", rot=(-10, 0, 0), segs=12, rings=6)
    m.sphere(mo + Vector((0, 0.04, -0.08)), (0.18, 0.16, 0.08), "LunarDark", rot=(-10, 0, 0), segs=12, rings=6)
    for sx in (-1, 1):
        fang(m, mo + Vector((sx * 0.12, -0.03, 0.04)), (sx * 0.1, -0.2, -1), 0.2, 0.042, "Bone")
        fang(m, mo + Vector((sx * 0.15, -0.01, -0.05)), (sx * 0.15, -0.25, 1), 0.16, 0.036, "Bone", bend=(sx, 0, 0))
    teeth_row(m, [mo + Vector((x, -0.06, 0.05)) for x in (-0.06, 0.0, 0.06)], (0, 0, -1), 0.07)
    # glowing eyes under a heavy brow
    for sx in (-1, 1):
        P, N = surf(ctx, H, head_dir(84, sx * 32))
        fierce_eye(m, ctx, P + N * 0.04, N, 0.085, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.6, tilt=24)
        pts = [H + Vector((sx * 0.05, -0.47, 0.1)), H + Vector((sx * 0.22, -0.44, 0.19)),
               H + Vector((sx * 0.4, -0.32, 0.22))]
        m.tube(catmull(pts, 2), [0.06, 0.085, 0.09, 0.075, 0.045], D, sides=8)
    # round ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 34, sx * 62)
        m.sphere(P + N * 0.06, (0.17, 0.09, 0.17), C, rot=_frame((sx, 0.3, 0), N), segs=12, rings=8)
        m.sphere(P + N * 0.08 + Vector((0, -0.05, 0)), (0.11, 0.05, 0.11), D, rot=_frame((sx, 0.3, 0), N), segs=10,
                 rings=6)
    # starry fur: cheek ruff, crown, shoulders, back and flanks
    for sx in (-1, 1):
        for d, h in (((sx * 0.9, -0.2, -0.5), 0.28), ((sx * 1.0, 0.1, -0.1), 0.3)):
            P, N = surf(ctx, H, d)
            _star_tuft(m, P - N * 0.05, (N + Vector((sx * 0.2, 0.3, -0.2))).normalized(), 0.08, h, C)
    for d in ((0, 0.25, 1), (0, 0.7, 0.7)):
        P, N = surf(ctx, H, d)
        _star_tuft(m, P - N * 0.05, (N + Vector((0, 0.5, 0.2))).normalized(), 0.08, 0.26, C)
    for a, el in ((-70, 50), (-35, 68), (35, 68), (70, 50), (-55, 25), (55, 25), (-18, 40), (18, 40)):
        t, e = math.radians(a), math.radians(el)
        d = Vector((math.sin(t) * math.cos(e), 0.55 * math.cos(t) * math.cos(e) + 0.4, math.sin(e)))
        P, N = surf(ctx, core, d)
        _star_tuft(m, P - N * 0.05, (N + Vector((0, 0.6, 0.1))).normalized(), 0.13, 0.5,
                   "StarwhaleLight" if a % 35 else C)
    for sx in (-1, 1):
        for d in ((sx, 0.15, -0.25), (sx * 0.8, 0.6, -0.1), (sx * 0.7, 0.8, -0.5)):
            P, N = surf(ctx, (0, 0.2, 1.5), d)
            _star_tuft(m, P - N * 0.05, (N + Vector((0, 0.3, -0.6))).normalized(), 0.09, 0.3, "StarwhaleLight",
                       star=d[1] > 0.5)
    # the glowing crescent moon on the chest
    P, N = surf(ctx, core, (0, -1, -0.12))
    rim = m.extrude(_crescent(0.5, ri=0.78, d=0.34, n=16, rot=-30), 0.05, L, loc=P, rot=align(N, 0))
    _conform(rim, ctx.bvh, P, N, lift=0.015)
    moon = m.extrude(_crescent(0.44, ri=0.8, d=0.34, n=16, rot=-30), 0.06, "NeonWhite", loc=P, rot=align(N, 0),
                     cls="neon")
    _conform(moon, ctx.bvh, P, N, lift=0.035)
    for k, (x, z) in enumerate(((0.36, 0.32), (0.5, 0.06), (0.22, 0.48))):
        Q, NQ = surf(ctx, core, (x, -1, -0.12 + z))
        m.star(Q + NQ * 0.03, 0.1 - 0.02 * k, 0.03, "NeonWhite", r_in=0.03, n=4, rot=align(NQ, 20 * k), cls="neon")
    # crescent-moon blades rising from the shoulders
    for sx in (-1, 1):
        P, N = surf(ctx, core, (sx, -0.05, 0.75))
        Xa = Vector((sx, 0.12, 0.3)).normalized()
        Ya = Vector((0, 0.15, 1.0))
        Za = Xa.cross(Ya).normalized()
        Ya = Za.cross(Xa).normalized()
        R = Matrix((Xa, Ya, Za)).transposed()
        base = P + N * 0.02
        poly = [(x + 0.04, y + 0.36) for x, y in _crescent(0.58, ri=0.8, d=0.38, n=14, rot=72)]
        m.extrude(poly, 0.1, L, loc=base, rot=R, bevel=0.03)
        edge = [(x + 0.04, y + 0.36) for x, y in _crescent(0.58, ri=0.8, d=0.38, n=14, rot=72)[:15]]
        m.tube([base + R @ Vector((x, y, 0.0)) for x, y in edge], 0.028, "NeonCyan", sides=4, cls="neon")
        m.sphere(base, (0.28, 0.22, 0.16), D, rot=_frame((0, 1, 0), N), segs=10, rings=6)
    # long heavy arms with huge clawed paws
    for sx in (-1, 1):
        sh, el, wr = Vector((sx * 1.0, -0.14, 2.24)), Vector((sx * 1.46, 0.02, 1.4)), Vector((sx * 1.34, -0.42, 0.66))
        _ell(m, sh, el, 0.38, 0.4, C, pad=0.2, segs=14, rings=9)
        m.tube([el, el.lerp(wr, 0.5) + Vector((sx * 0.04, 0, 0)), wr], [0.33, 0.35, 0.28], C, sides=12)
        m.sphere(el, 0.32, C, segs=12, rings=7)
        _star_tuft(m, el + Vector((sx * 0.22, 0.18, 0.0)), (sx * 0.5, 0.8, 0.1), 0.1, 0.32, "StarwhaleLight")
        _star_tuft(m, sh.lerp(el, 0.5) + Vector((sx * 0.3, 0.1, 0)), (sx * 1, 0.4, 0.2), 0.1, 0.3, "StarwhaleLight")
        _star_tuft(m, el.lerp(wr, 0.5) + Vector((sx * 0.28, 0.12, 0)), (sx * 1, 0.5, -0.2), 0.09, 0.28,
                   "StarwhaleLight")
        m.torus(el.lerp(wr, 0.72), 0.3, 0.04, "NeonWhite", rot=align(wr - el), segs=18, rsegs=4, cls="neon")
        hand = wr + Vector((sx * 0.02, -0.14, -0.3))
        m.sphere(hand, (0.32, 0.34, 0.26), D, segs=12, rings=7)
        for k in range(4):
            a = (k - 1.5) * 0.34
            d = Vector((math.sin(a) + sx * 0.08, -math.cos(a), 0)).normalized()
            kn = hand + d * 0.24 + Vector((0, 0, -0.08))
            m.sphere(kn, 0.1, D, segs=6, rings=4)
            claw(m, kn + d * 0.05, (d - UP * 0.45).normalized(), 0.42, 0.07, L, bend=(0, 0, -1), sides=6)
    # short thick legs, broad paws
    for sx in (-1, 1):
        _leg(m, (sx * 0.52, 0.3, 1.05), (sx * 0.68, 0.02, 0.6), (sx * 0.64, 0.1, 0.0), 0.3, C, paw=D)
    # forehead star (the Glow traits replace it)
    with body_slot(m, "forehead"):
        P, N = head_anchor(ctx, 52, 0)
        m.star(P + N * 0.03, 0.15, 0.04, "NeonWhite", r_in=0.045, n=4, rot=align(N), cls="neon")
        m.sphere(P + N * 0.01, (0.1, 0.1, 0.03), "NeonCyan", rot=align(N), segs=10, rings=4, cls="neon")
    # moon phases inlaid down the spine (the Spikes traits replace them)
    with body_slot(m, "spine"):
        for i, (t, ph) in enumerate(((20, 0.5), (46, None), (72, 0.5))):
            d = Vector((0, math.sin(math.radians(t)), math.cos(math.radians(t))))
            P, N = surf(ctx, core, d)
            r = 0.2 if ph is None else 0.15
            disc = m.extrude(circle_poly(r * 1.18, 16), 0.04, D, loc=P, rot=align(N))
            _conform(disc, ctx.bvh, P, N, lift=0.012)
            if ph is None:
                g = m.extrude(circle_poly(r, 16), 0.05, "NeonWhite", loc=P, rot=align(N), cls="neon")
            else:
                g = m.extrude(_crescent(r, ri=0.86, d=ph, n=10, rot=0 if i < 2 else 180), 0.05, "NeonWhite", loc=P,
                              rot=align(N), cls="neon")
            _conform(g, ctx.bvh, P, N, lift=0.03)
    # short tail tuft (the Tail traits replace it)
    with body_slot(m, "tail"):
        P, N = surf(ctx, (0, 0.3, 1.25), (0, 1, 0.1))
        m.sphere(P + N * 0.08, (0.18, 0.16, 0.2), C, segs=10, rings=7)
        _star_tuft(m, P + N * 0.12, (N + UP * 0.4).normalized(), 0.09, 0.28, C)
    ctx.spine = [(core, (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (25, 48, 72, 96)]
    ctx.back_l = (core, (-0.7, 0.75, 0.35))
    ctx.back_r = (core, (0.7, 0.75, 0.35))
    ctx.wings = ((0, 0.05, 2.2), (0, 0.85, 0.55))
    ctx.tail = ((0, 0.3, 1.15), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0.1, 1.5), (-1, -0.1, 0.1)), ((0, 0.1, 1.5), (1, -0.1, 0.1)),
                      ((0, 0.05, 2.0), (-0.6, 0.8, 0.3)), ((0, 0.05, 2.0), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (34, 54)
    ctx.eyes3 = [(30, 0), (40, -36), (40, 36)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (40, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Singularity (Cosmic, power 42,000): a floating horror built around a black hole, one-eyed mask, three claws
# --------------------------------------------------------------------------
def _claw_hand(m, wrist, fwd, up, size, color, claw_color, fingers=3, spread=0.5, curl=0.6):
    """Big open hand: a palm and long hooked fingers spread like a grab."""
    fwd = Vector(fwd).normalized()
    up = (Vector(up) - fwd * Vector(up).dot(fwd)).normalized()
    side = fwd.cross(up).normalized()
    palm = Vector(wrist) + fwd * 0.1 * size
    m.sphere(palm, (0.17 * size, 0.15 * size, 0.09 * size), color, rot=Matrix((side, fwd, up)).transposed(),
             segs=10, rings=6)
    for k in range(fingers):
        o = k - (fingers - 1) / 2
        base = palm + fwd * 0.1 * size + side * o * 0.1 * size
        d = (fwd + side * o * spread).normalized()
        p1 = base + d * 0.2 * size
        p2 = p1 + (d * (1 - curl * 0.4) - up * curl * 0.5).normalized() * 0.18 * size
        m.tube([base, p1, p2], [0.05 * size, 0.045 * size, 0.04 * size], color, sides=6)
        m.sphere(p1, 0.05 * size, color, segs=6, rings=4)
        claw(m, p2, (d - up * curl).normalized(), 0.28 * size, 0.04 * size, claw_color, bend=-up, sides=5)
    tb = palm - up * 0.04 * size
    claw(m, tb, (-up + fwd * 0.6).normalized(), 0.26 * size, 0.04 * size, claw_color, bend=fwd, sides=5)


def body_singularity(m):
    n0 = len(m.parts)
    C, D, L = "Nebula", "NebulaDark", "NebulaLight"
    Mk, MkD = "Lunar", "LunarDark"
    Cc = Vector((0, -0.12, 2.08))
    hc = Vector((0, 0.02, 3.2))
    torso = m.sphere((0, 0.36, 2.28), (0.74, 0.5, 0.8), C, segs=20, rings=12)
    for v in torso.data.vertices:                      # broad at the shoulders, a keel down the back
        k = max(0.0, min(1.0, (v.co.z - 1.9) / 0.9))
        v.co.x *= 0.78 + 0.34 * k
    hood = m.sphere(hc, (0.38, 0.4, 0.42), C, segs=18, rings=10)
    mask = m.sphere(hc + Vector((0, -0.3, -0.08)), (0.4, 0.17, 0.5), Mk, segs=18, rings=10)
    shell = [torso, hood, mask]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=hc.copy(), head_r=0.46, s=0.95,
              foot=(0, -0.1, 1.2, 1.1), waist_z=2.05, waist_c=(0, 0.2))
    _recolor(torso, lambda c, nn: L if (nn.y < -0.3 and abs(nn.x) > 0.5) else (D if nn.z > 0.7 else None))
    # the black hole: core, photon ring, lensing halo
    m.sphere(Cc, 0.46, "Black", segs=20, rings=12)
    m.torus(Cc, 0.5, 0.035, "NeonWhite", rot=align((0.25, -1, 0.12)), segs=32, rsegs=5, cls="neon")
    m.torus(Cc, 0.58, 0.018, "NeonPurple", rot=align((0.25, -1, 0.12)), segs=32, rsegs=4, cls="neon")
    # accretion disc: spiral arms falling in, a glass disc and a thin outer ring
    Rd = Matrix.Rotation(math.radians(-14), 3, "Y") @ Matrix.Rotation(math.radians(20), 3, "X")
    nd = Rd @ UP
    dp = lambda u, v, w=0.0: Cc + Rd @ Vector((u, v, w))
    m.torus(Cc, 0.98, 0.3, L, rot=Rd, scale=(1, 1, 0.1), segs=40, rsegs=8, cls="glass", alpha=0.4)
    m.torus(Cc, 1.4, 0.028, "NeonCyan", rot=Rd, segs=48, rsegs=4, cls="neon")
    m.torus(Cc, 0.66, 0.06, "NeonPink", rot=Rd, scale=(1, 1, 0.5), segs=36, rsegs=6, cls="neon")
    for k in range(4):
        a0 = k * math.pi / 2
        arm = []
        for j in range(13):
            t = j / 12
            r = lerp(1.36, 0.64, t)
            a = a0 + t * 2.4
            arm.append(dp(math.cos(a) * r, math.sin(a) * r, 0.02 * math.sin(t * 6)))
        m.tube(arm, taper(13, 0.03, 0.065, 0.8), "NeonPurple" if k % 2 else "NeonPink", sides=5, cls="neon")
    for k, (a, r, sz) in enumerate(((20, 1.18, 0.11), (95, 1.05, 0.08), (160, 1.24, 0.12), (230, 0.92, 0.07),
                                    (300, 1.2, 0.09), (345, 0.86, 0.06))):
        q = dp(math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r, 0.04)
        _rock(m, q, sz, D if k % 2 else "ObsidianLight", seed=k + 7, jag=0.25)
    # rib cage of curved blades wrapping the core
    for sx in (-1, 1):
        for k, (z, ln) in enumerate(((2.5, 1.0), (2.12, 1.08), (1.74, 0.9))):
            a = Vector((sx * 0.42, 0.42, z + 0.04))
            pts = catmull([a, a + Vector((sx * 0.38, -0.3, -0.02)), a + Vector((sx * 0.36, -0.78, -0.08)) * ln,
                           a + Vector((sx * 0.08, -1.0, -0.1)) * ln], 3)
            m.tube(pts, taper(len(pts), 0.09, 0.0, 1.1), L, sides=7)
            m.sphere(pts[len(pts) // 2], 0.035, "NeonPink", segs=6, rings=4, cls="neon")
    # one-eyed mask: a huge slit eye, a scowling brow, neon war marks, a fanged slit mouth
    P, N = front_hit(ctx, 0, hc.z + 0.02)
    m.torus(P - N * 0.03, 0.25, 0.05, D, rot=align(N), scale=(1.25, 0.8, 1), segs=20, rsegs=6)
    fierce_eye(m, ctx, P, N, 0.22, 1, iris="NeonCyan", style="slit", lid=MkD, fwd=0.9, tilt=0, sink=0.5)
    for sx in (-1, 1):
        pts = [front_hit(ctx, sx * x, hc.z + z)[0] + Vector((0, -0.04, 0)) for x, z in ((0.04, 0.2), (0.18, 0.27),
                                                                                       (0.33, 0.33))]
        m.tube(catmull(pts, 2), [0.05, 0.07, 0.075, 0.06, 0.035], D, sides=8)
        tear = [front_hit(ctx, sx * x, hc.z + z)[0] + Vector((0, -0.012, 0)) for x, z in ((0.2, -0.16), (0.23, -0.3),
                                                                                         (0.22, -0.44))]
        m.tube(tear, [0.03, 0.025, 0.012], "NeonPink", sides=5, cls="neon")
    fh = [front_hit(ctx, 0, hc.z + z)[0] + Vector((0, -0.012, 0)) for z in (0.36, 0.48)]
    m.tube(fh, [0.03, 0.015], "NeonPink", sides=5, cls="neon")
    maw(m, ctx, hc.z - 0.34, 0.2, depth=-0.08, gap=0.08, teeth=6, tooth=0.12, lip=MkD)
    for sx in (-1, 1):
        P, N = surf(ctx, hc, (sx, -0.3, -0.1))
        spike(m, P - N * 0.04, (N + Vector((0, 0.5, -0.3))).normalized(), 0.06, 0.34, MkD, sides=4)
    # corona of spikes fanning out behind the mask (the Horns traits replace it)
    with body_slot(m, "horns"):
        for k, a in enumerate((-64, -36, -12, 12, 36, 64)):
            ar = math.radians(a)
            d = Vector((math.sin(ar), 0.42, math.cos(ar))).normalized()
            P, N = surf(ctx, hc + Vector((0, 0.08, 0)), (d.x, 0.25, d.z))
            ln = 0.95 - 0.2 * abs(a) / 64
            pts_h = horn(m, P - N * 0.05, d, ln, 0.085, D, curl=Vector((0, 1, 0.2)), amount=0.25, sides=6, n=3)
            m.cone(pts_h[-4], 0.03, ln * 0.3, "NeonPurple", rot=align(pts_h[-1] - pts_h[-4]), segs=4, smooth=False,
                   cls="neon")
    # shoulders: domed pauldrons with star specks
    for sx in (-1, 1):
        sp = Vector((sx * 0.76, 0.24, 2.84))
        m.sphere(sp, (0.36, 0.38, 0.3), C, rot=(0, sx * -22, 0), segs=14, rings=8)
        m.sphere(sp + Vector((sx * 0.06, 0, -0.1)), (0.38, 0.4, 0.2), D, rot=(0, sx * -30, 0), segs=14, rings=7)
        for k, (dx, dz, h) in enumerate(((0.1, 0.3, 0.42), (0.32, 0.12, 0.32))):
            spike(m, sp + Vector((sx * dx, 0.05, dz)), (sx * (0.3 + dx), 0.25, 1), 0.07, h, L, sides=4)
        for d in ((sx * 0.3, -0.5, 0.7), (sx * 0.8, 0.0, 0.5)):
            Q = sp + Vector(d).normalized() * 0.37
            m.sphere(Q, 0.03, "NeonWhite", segs=6, rings=4, cls="neon")
    # two long arms reaching out, big clawed hands
    for sx in (-1, 1):
        sh, el, wr = Vector((sx * 0.9, 0.22, 2.7)), Vector((sx * 1.42, 0.12, 2.32)), Vector((sx * 1.5, -0.42, 2.02))
        _ell(m, sh, el, 0.16, 0.16, C, pad=0.08, segs=10, rings=7)
        m.sphere(el, 0.13, D, segs=10, rings=6)
        m.torus(el, 0.15, 0.03, "NeonPurple", rot=align(wr - sh), segs=14, rsegs=4, cls="neon")
        m.tube([el, el.lerp(wr, 0.5), wr], [0.12, 0.13, 0.11], C, sides=10)
        spike(m, el + Vector((sx * 0.05, 0.1, 0.05)), (sx * 0.4, 0.8, 0.4), 0.05, 0.3, L, sides=4)
        m.sphere(wr, 0.1, D, segs=8, rings=6)
        _claw_hand(m, wr, (sx * 0.25, -1, -0.35), (sx * 0.2, 0, 1), 1.35, D, Mk, fingers=3, spread=0.45)
    # third arm hanging under the core, its claws open over the ground
    a3 = [Vector((0, 0.3, 1.66)), Vector((0, 0.14, 1.2)), Vector((0, -0.28, 0.92)), Vector((0, -0.5, 0.8))]
    m.tube(catmull(a3[:3], 2), [0.16, 0.15, 0.14, 0.13, 0.12], C, sides=10)
    m.tube([a3[2], a3[3]], [0.12, 0.1], C, sides=10)
    for p_ in a3[1:3]:
        m.sphere(p_, 0.15, D, segs=10, rings=6)
        m.torus(p_, 0.16, 0.03, "NeonPurple", rot=align((0, -0.6, -1)), segs=14, rsegs=4, cls="neon")
    _claw_hand(m, a3[3], (0, -0.6, -1), (0, -1, 0.35), 1.45, D, Mk, fingers=3, spread=0.6, curl=0.3)
    # nebula wisps trailing under the body
    for k, (x, y, ln) in enumerate(((-0.42, 0.5, 0.9), (0.42, 0.5, 0.9), (0.0, 0.72, 1.1))):
        b = Vector((x, y, 1.72))
        pts = catmull([b, b + Vector((x * 0.4, 0.2, -0.4)), b + Vector((x * 0.7, 0.42, -0.8)) * 1.0,
                       b + Vector((x * 0.5, 0.5, -ln - 0.2))], 3)
        m.tube(pts, taper(len(pts), 0.17, 0.02, 0.9), C if k != 2 else D, sides=8)
        m.sphere(pts[-1], 0.05, "NeonPink", segs=6, rings=4, cls="neon")
    # gravity well on the ground, debris falling in (the ground traits replace it)
    with body_slot(m, "ground"):
        g = Vector((0, -0.2, 0.02))
        m.torus(g, 0.95, 0.045, "NeonPurple", segs=40, rsegs=5, cls="neon")
        m.torus(g, 0.62, 0.03, "NeonPink", segs=32, rsegs=4, cls="neon")
        m.sphere(g, (1.0, 1.0, 0.04), "Black", segs=24, rings=6, cls="glass", alpha=0.45)
        for k in range(6):
            a = 2 * math.pi * k / 6 + 0.3
            m.star(g + Vector((math.cos(a) * 0.8, math.sin(a) * 0.8, 0.06)), 0.07, 0.025, "NeonWhite", r_in=0.025,
                   n=4, rot=(0, 0, 30 * k), cls="neon")
    ctx.spine = [((0, 0.3, z), (0, 1, 0.3)) for z in (2.75, 2.5, 2.25, 2.0)]
    ctx.back_l = ((0, 0.3, 2.45), (-0.7, 0.8, 0.35))
    ctx.back_r = ((0, 0.3, 2.45), (0.7, 0.8, 0.35))
    ctx.wings = ((0, 0.3, 2.6), (0, 1, 0.3))
    ctx.tail = ((0, 0.3, 1.9), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0.3, 2.4), (-1, -0.1, 0.1)), ((0, 0.3, 2.4), (1, -0.1, 0.1)),
                      ((0, 0.3, 2.1), (-0.6, 0.8, 0.0)), ((0, 0.3, 2.1), (0.6, 0.8, 0.0))]
    ctx.horn_ang = (34, 52)
    ctx.eyes3 = [(22, 0), (34, -40), (34, 40)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (26, 0)
    ctx.cosmic_side = -1
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Quasar (Cosmic, power 62,000): deep-space lynx, a spiral galaxy on each flank, twin light beams
# --------------------------------------------------------------------------
def _galaxy(m, ctx, sx, y0, z0, R, arms=("NeonCyan", "NeonPink"), seed=0):
    """Spiral galaxy wrapped onto the flank on side sx: a glowing bulge, two log-spiral arms with thinner
    purple lanes beside them, and bright stars strung along the arms."""
    def on(u, v, lift):
        P, N = surf(ctx, Vector((0, y0 + u, z0 + v)), (sx, 0, 0))
        return P + N * lift, N
    for k, col in enumerate(arms):
        for lane in (0, 1):
            a0 = k * math.pi + lane * 0.5
            pts, rad = [], []
            nn = 16 if lane == 0 else 11
            for j in range(nn):
                t = j / (nn - 1)
                r = R * (0.1 + 0.92 * t) * (1 if lane == 0 else 0.84)
                a = a0 + 3.6 * t
                pts.append(on(r * math.cos(a) * sx, r * math.sin(a) * 0.84, 0.03)[0])
                rad.append(lerp(0.07, 0.016, t) if lane == 0 else lerp(0.035, 0.01, t))
            m.tube(pts, rad, col if lane == 0 else "NeonPurple", sides=4, cls="neon")
            if lane == 0:
                for j in (4, 8, 11, 14):
                    m.sphere(pts[j] + (pts[j] - on(0, 0, 0)[0]).normalized() * 0.05, 0.026, "NeonWhite", segs=6,
                             rings=4, cls="neon")
    P, N = on(0, 0, 0.03)
    m.sphere(P, (0.13, 0.13, 0.06), "NeonWhite", rot=align(N), segs=10, rings=6, cls="neon")
    m.torus(P, 0.17, 0.025, "NeonCyan", rot=align(N), segs=16, rsegs=4, cls="neon")
    for k in range(5):
        a = 2 * math.pi * _hash(k, seed + 5)
        r = R * (0.5 + 0.5 * _hash(k, seed + 9))
        Q, NQ = on(math.cos(a) * r, math.sin(a) * r * 0.84, 0.02)
        m.star(Q, 0.06, 0.02, "NeonWhite", r_in=0.02, n=4, rot=align(NQ, 30 * k), cls="neon")


def body_quasar(m):
    n0 = len(m.parts)
    C, D, L = "Navy", "NavyDark", "StarwhaleLight"
    chest = m.sphere((0, -0.36, 1.86), (0.58, 0.66, 0.66), C, segs=18, rings=11)
    hips = m.sphere((0, 0.56, 1.94), (0.52, 0.56, 0.56), C, segs=18, rings=11)
    waist = m.tube(catmull([(0, -0.15, 1.86), (0, 0.2, 1.86), (0, 0.45, 1.92)], 2),
                   [0.52, 0.48, 0.48, 0.5, 0.52], C, sides=14)
    neck = m.tube(catmull([(0, -0.62, 2.08), (0, -0.86, 2.38), (0, -0.98, 2.58)], 2),
                  [0.44, 0.41, 0.38, 0.35, 0.34], C, sides=12)
    skull = m.sphere((0, -1.1, 2.66), (0.54, 0.48, 0.46), C, segs=18, rings=11)
    snout = m.sphere((0, -1.46, 2.5), (0.26, 0.22, 0.18), C, segs=12, rings=8)
    shell = [chest, hips, waist, neck, skull, snout]
    hc = Vector((0, -1.12, 2.66))
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=hc.copy(), head_r=0.52, s=0.88,
              foot=(0, 0.05, 1.1, 1.6), waist_z=1.86, waist_c=(0, 0.1))
    _recolor(chest, lambda c, nn: L if (nn.z < -0.35 and nn.y < 0.2) else None)
    # pale muzzle, nose, snarling jaw and fangs
    m.sphere((0, -1.57, 2.44), (0.18, 0.16, 0.1), L, segs=12, rings=6)
    m.sphere((0, -1.65, 2.56), (0.08, 0.06, 0.05), "Black", segs=10, rings=6)
    m.tube(catmull([(0, -1.26, 2.34), (0, -1.46, 2.28), (0, -1.58, 2.26)], 2), taper(5, 0.15, 0.08), D, sides=10)
    m.sphere((0, -1.5, 2.34), (0.11, 0.1, 0.035), "Maw", segs=10, rings=5)
    for sx in (-1, 1):
        fang(m, (sx * 0.09, -1.61, 2.4), (0, -0.2, -1), 0.18, 0.034, "Bone")
        fang(m, (sx * 0.08, -1.5, 2.3), (0, -0.1, 1), 0.08, 0.024, "Bone")
    # glowing slit eyes, scowling brows, neon tear lines like lynx markings
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 72, sx * 36)
        fierce_eye(m, ctx, P, N, 0.12, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.6, sink=0.36)
        horn(m, P + UP * 0.11 - N * 0.04 + Vector((sx * 0.05, 0, 0)), (sx * -0.45, -1, 0.2), 0.21, 0.05, D,
             curl=(0, 0, 1), amount=0.15, sides=6)
        neon_line(m, surf_line(ctx, hc, head_dir(86, sx * 44), head_dir(104, sx * 62), n=4, lift=0.015), 0.018,
                  "NeonCyan")
    # tall ears with long tufts
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 34, sx * 64)
        _ear(m, P - N * 0.05, (sx, 0, 0), C, L, h=0.62, w=0.2)
        up = (UP + Vector((sx, 0, 0)) * 0.35 + Vector((0, 0.35, 0))).normalized()
        tip = P - N * 0.05 + up * 0.58
        tuft = catmull([tip, tip + up * 0.2 + Vector((sx * 0.03, 0.02, 0)), tip + up * 0.4 + Vector((sx * 0.1,
                                                                                                   0.06, 0))], 2)
        m.tube(tuft, taper(len(tuft), 0.055, 0.0), "Black", sides=5)
        m.sphere(tuft[-2], 0.03, "NeonCyan", segs=6, rings=4, cls="neon")
    # cheek ruff: flared pale fur spikes along the jaw
    for sx in (-1, 1):
        for k in range(8):
            t = k / 7
            P, N = surf(ctx, hc + Vector((0, -0.05, -0.1)), (sx, -0.2 + 0.25 * t, 0.1 - 0.9 * t))
            d = (N * 0.6 + Vector((sx * 0.6, 0.45, -0.55 - 0.3 * t))).normalized()
            spike(m, P - N * 0.06, d, 0.1, 0.56 - 0.16 * abs(t - 0.35), L, sides=4)
    # lynx spots and star specks scattered over the coat
    for k in range(18):
        u = _hash(k, 3)
        v = _hash(k, 7)
        sx = 1 if k % 2 else -1
        y = lerp(-0.7, 0.85, u)
        d = Vector((sx, 0.0, lerp(-0.3, 1.0, v)))
        P, N = surf(ctx, (0, y, 1.9), d)
        if k % 3 == 0:
            m.sphere(P, (0.07, 0.05, 0.02), D, rot=align(N), segs=8, rings=4)
        else:
            m.sphere(P + N * 0.01, 0.022, "NeonWhite", segs=6, rings=4, cls="neon")
    # a spiral galaxy on each flank
    for sx in (-1, 1):
        _galaxy(m, ctx, sx, 0.1, 1.86, 0.6, arms=("NeonCyan", "NeonPink") if sx > 0 else ("NeonPink", "NeonCyan"))
    # neon diamond on the brow (the forehead traits replace it)
    with body_slot(m, "forehead"):
        P, N = head_anchor(ctx, 50, 0)
        m.star(P + N * 0.02, 0.13, 0.03, "NeonCyan", r_in=0.04, n=4, rot=align(N, 0), cls="neon")
    # the quasar core on top of the head: two light beams shoot out of it in a V, with knots along them
    # (the Horns traits replace it)
    with body_slot(m, "horns"):
        P, N = head_anchor(ctx, 24, 0)
        O = P + N * 0.06
        m.sphere(P, (0.16, 0.16, 0.1), D, rot=align(N), segs=12, rings=6)
        m.sphere(O, 0.09, "NeonWhite", segs=10, rings=6, cls="neon")
        m.torus(O, 0.17, 0.03, "NeonPink", rot=align((0, -0.35, 1)), scale=(1, 1, 0.6), segs=18, rsegs=4,
                cls="neon")
        m.torus(O, 0.24, 0.016, "NeonCyan", rot=align((0, -0.35, 1)), segs=18, rsegs=3, cls="neon")
        for sx in (-1, 1):
            d = Vector((sx * 0.33, 0.12, 1)).normalized()
            ln = 1.15
            m.tube([O + d * 0.05, O + d * ln * 0.5, O + d * ln], [0.04, 0.035, 0.0], "NeonWhite", sides=6, cls="neon")
            m.tube([O + d * 0.08, O + d * ln * 0.55, O + d * (ln + 0.08)], [0.05, 0.12, 0.17], "Sky", sides=10,
                   cls="glass", alpha=0.35)
            for k, t in enumerate((0.32, 0.6, 0.86)):
                m.torus(O + d * ln * t, 0.08 + 0.06 * t, 0.018, "NeonCyan", rot=align(d), segs=10, rsegs=3,
                        cls="neon")
            m.star(O + d * (ln + 0.1), 0.15, 0.04, "NeonWhite", r_in=0.05, n=4, rot=align((0, -1, 0)), cls="neon")
    # dark crystal ridge with neon tips down the spine (the spine traits replace it)
    with body_slot(m, "spine"):
        for k, y in enumerate((-0.5, -0.2, 0.12, 0.44, 0.76)):
            P, N = surf(ctx, (0, y, 1.9), (0, 0.15, 1))
            h = 0.34 - 0.03 * abs(k - 2)
            d = (N + Vector((0, 0.6, 0))).normalized()
            spike(m, P - N * 0.04, d, 0.09, h, D, sides=4)
            m.cone(P + d * h * 0.62, 0.035, h * 0.36, "NeonCyan", rot=align(d), segs=4, smooth=False, cls="neon")
    # legs: big furry paws, neon bands, hooked claws
    for sx in (-1, 1):
        m.sphere((sx * 0.36, -0.4, 1.56), (0.28, 0.34, 0.5), C, segs=12, rings=8)
        leg(m, (sx * 0.37, -0.42, 1.5), (sx * 0.4, -0.5, 0.8), (sx * 0.4, -0.62, 0.05), 0.26, C, toes=3,
            toe_len=0.2, claw_color="Bone", sides=9)
        m.sphere((sx * 0.37, 0.6, 1.62), (0.32, 0.46, 0.56), C, segs=12, rings=8)
        leg(m, (sx * 0.39, 0.66, 1.4), (sx * 0.43, 1.0, 0.78), (sx * 0.41, 0.72, 0.05), 0.25, C, toes=3,
            toe_len=0.2, claw_color="Bone", sides=9)
        for f in ((sx * 0.4, -0.62, 0.12), (sx * 0.41, 0.72, 0.12)):
            m.sphere(Vector(f) + Vector((0, -0.05, 0)), (0.22, 0.25, 0.12), D, segs=9, rings=5)
        for a, b in (((sx * 0.4, -0.48, 0.66), (0, -0.15, -1)), ((sx * 0.42, 0.92, 0.6), (0, 0.4, -1))):
            m.torus(a, 0.2, 0.025, "NeonCyan", rot=align(b), segs=12, rsegs=3, cls="neon")
    # short bobtail with a pulsar star at the tip (the Tail traits replace it)
    with body_slot(m, "tail"):
        pts = catmull([(0, 1.0, 2.12), (0, 1.26, 2.24), (0, 1.44, 2.18)], 3)
        m.tube(pts, taper(len(pts), 0.17, 0.11), C, sides=10)
        m.sphere(pts[-1], 0.13, D, segs=10, rings=6)
        m.star(pts[-1] + Vector((0, 0.12, 0.02)), 0.18, 0.05, "NeonCyan", r_in=0.06, n=4, rot=align((0, 1, 0.1)),
               cls="neon")
        m.torus(pts[-1], 0.2, 0.02, "NeonWhite", rot=align((0, 0.3, 1)), segs=18, rsegs=4, cls="neon")
    ctx.spine = [((0, y, 1.9), (0, 0.15, 1)) for y in (-0.4, 0.0, 0.35, 0.7)]
    ctx.back_l = ((0, 0.25, 1.9), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.25, 1.9), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.3, 1.95), (0, 0.3, 1))
    ctx.tail = ((0, 0.9, 2.02), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.4, 1.86), (-1, 0, 0.35)), ((0, -0.4, 1.86), (1, 0, 0.35)),
                      ((0, 0.62, 1.94), (-1, 0, 0.6)), ((0, 0.62, 1.94), (1, 0, 0.6))]
    ctx.horn_ang = (26, 40)
    ctx.eyes3 = [(16, 0), (28, -58), (28, 58)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (34, 0)
    ctx.cosmic_side = -1
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Chronowyrm (Eternal, power 120,000): clockwork dragon of time
# --------------------------------------------------------------------------
def _gear(m, P, N, r, color, teeth=10, depth=0.2, thick=0.07, hub="Brass", glow="NeonGold", roll=0.0,
          inner=None):
    """A flat cog lying on P facing N: toothed disc, a recessed inner ring, a hub and a glowing pin."""
    P, N = Vector(P), Vector(N).normalized()
    R = align(N, roll)
    m.extrude(_gear_poly(r, teeth, depth), thick, color, loc=P, rot=R)
    if inner:
        m.extrude(circle_poly(r * 0.62, 14), thick * 1.3, inner, loc=P, rot=R)
    m.cyl(P, r * 0.3, thick * 0.5 + 0.04, hub, rot=R, segs=10)
    if glow:
        m.cyl(P + N * (thick * 0.5 + 0.03), r * 0.13, 0.03, glow, rot=R, segs=8, cls="neon")


def _dragon_wing(m, root, sx, s=1.0, C="Brass", D="BrassDark", T="Titan", W="Rust"):
    """Clockwork dragon wing swept up and back: a brass arm with gears at the elbow and wrist, clock-hand
    ribs (a bar, an open ring and an arrow tip) fanning back from the wrist, a dark bronze membrane with a
    gold neon trailing edge."""
    root = Vector(root)
    A = Vector((sx * 0.66, 0.18, 0.74)).normalized()
    B = Vector((0, 0.7, -0.7))
    B = (B - A * B.dot(A)).normalized()
    Nn = A.cross(B).normalized()
    M = Matrix((A, B, Nn)).transposed()
    Out = Nn if Nn.x * sx > 0 else -Nn                    # the outer face of the wing
    Wp = lambda a, b, c=0.0: root + (A * a + B * b + Nn * c) * s  # noqa: E731
    E, Wr = (0.8, -0.06), (1.42, 0.14)
    tips = [(1.98, 0.22), (1.8, 0.86), (1.3, 1.36), (0.66, 1.5)]
    scal = []
    for t0, t1 in zip(tips[:-1], tips[1:]):
        mx, my = (t0[0] + t1[0]) / 2, (t0[1] + t1[1]) / 2
        scal.append((mx + (Wr[0] - mx) * 0.34, my + (Wr[1] - my) * 0.34))
    tail_pt = (0.06, 0.92)
    mem = [(0.0, -0.02), E, Wr, tips[0], scal[0], tips[1], scal[1], tips[2], scal[2], tips[3], (0.3, 1.12),
           tail_pt]
    m.extrude([(a * s, b * s) for a, b in mem], 0.03 * s, W, loc=root, rot=M)
    edge = [tips[0], scal[0], tips[1], scal[1], tips[2], scal[2], tips[3], (0.3, 1.12), tail_pt]
    m.tube([Wp(a, b) + Out * 0.02 * s for a, b in edge], 0.016 * s, "NeonGold", sides=4, cls="neon")
    # the arm: shoulder -> elbow -> wrist, brass, gears on the joints and a titan thumb claw
    m.tube(catmull([Wp(0, 0, 0.0), Wp(*E, 0.0), Wp(*Wr, 0.0)], 2), taper(5, 0.11 * s, 0.07 * s), C, sides=7)
    _gear(m, Wp(*E) + Out * 0.07 * s, Out, 0.17 * s, T, teeth=9, thick=0.04, hub=C, glow="NeonGold")
    _gear(m, Wp(*Wr) + Out * 0.06 * s, Out, 0.12 * s, D, teeth=7, thick=0.04, hub=C, glow=None)
    claw(m, Wp(*Wr, 0.0), (A * 0.6 - B * 0.8).normalized(), 0.26 * s, 0.04 * s, T, bend=-B, sides=5)
    # clock-hand ribs from the wrist out to every tip
    for k, t in enumerate(tips):
        a, b = Wp(*Wr, 0.0), Wp(*t, 0.0)
        d = (b - a).normalized()
        m.tube([a, a.lerp(b, 0.5), b - d * 0.08 * s], [0.038 * s, 0.03 * s, 0.022 * s], D if k % 2 else T, sides=5)
        m.torus(a.lerp(b, 0.72), 0.055 * s, 0.016 * s, D if k % 2 else T, rot=align(Nn), segs=8, rsegs=3)
        Ma = Matrix((Nn.cross(d), d, Nn)).transposed()
        m.extrude([(0, 0.15 * s), (0.055 * s, 0), (0, -0.04 * s), (-0.055 * s, 0)], 0.045 * s,
                  "NeonGold" if k in (0, 2) else C, loc=b - d * 0.1 * s, rot=Ma, cls="neon" if k in (0, 2) else "paint")


def body_chronowyrm(m):
    n0 = len(m.parts)
    C, D, L = "Brass", "BrassDark", "Titan"
    chest = m.sphere((0, -0.25, 1.5), (0.72, 0.78, 0.7), C, segs=18, rings=11)
    hips = m.sphere((0, 0.72, 1.42), (0.6, 0.62, 0.58), C, segs=16, rings=10)
    belly = m.tube(catmull([(0, -0.05, 1.48), (0, 0.32, 1.42), (0, 0.62, 1.42)], 2), [0.64, 0.6, 0.58, 0.57, 0.56],
                   C, sides=14)
    npts = catmull([(0, -0.62, 1.82), (0, -1.02, 2.14), (0, -1.24, 2.44), (0, -1.38, 2.6)], 3)
    neck = m.tube(npts, taper(len(npts), 0.46, 0.3), C, sides=10)
    hc = Vector((0, -1.5, 2.66))
    skull = m.sphere(hc, (0.36, 0.4, 0.31), C, rot=(-8, 0, 0), segs=16, rings=10)
    snout = m.tube(catmull([(0, -1.72, 2.64), (0, -2.02, 2.56), (0, -2.32, 2.46)], 2), taper(5, 0.27, 0.13), C,
                   sides=12, sy=0.62)
    shell = [chest, hips, belly, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=hc.copy(), head_r=0.44, s=1.0,
              foot=(0, 0.15, 1.35, 1.9), waist_z=1.45, waist_c=(0, 0.2))
    for ob in (chest, belly, hips, neck):
        _recolor(ob, lambda c, nn: L if nn.z < -0.5 else (D if nn.z > 0.55 else None))
    # wedge snout: titan nose plates, a nose horn, a long toothy lower jaw open on a furnace glow
    for k, (y, z, w, ln) in enumerate(((-2.12, 2.53, 0.12, 0.26), (-1.82, 2.62, 0.16, 0.24))):
        P, N = surf(ctx, (0, y, z - 0.1), (0, -0.2, 1))
        plate(m, P, N, (w, ln), L, thick=0.05, sides=6)
    P, N = surf(ctx, (0, -2.22, 2.42), (0, -0.4, 1))
    spike(m, P - N * 0.02, (0, -0.35, 1), 0.06, 0.2, D, sides=4)
    jaw = catmull([(0, -1.62, 2.44), (0, -1.94, 2.27), (0, -2.24, 2.14)], 2)
    m.tube(jaw, taper(5, 0.2, 0.09), D, sides=10, sy=0.55)
    m.sphere((0, -1.94, 2.42), (0.13, 0.32, 0.06), "NeonOrange", rot=(-14, 0, 0), segs=12, rings=6, cls="neon")
    for sx in (-1, 1):
        fang(m, (sx * 0.11, -2.26, 2.4), (0, -0.2, -1), 0.24, 0.04, "Bone", sides=6)
        fang(m, (sx * 0.08, -2.17, 2.18), (0, -0.25, 1), 0.15, 0.03, "Bone", sides=4)
        teeth_row(m, [Vector((sx * 0.16, y, 2.53 + (y + 2.1) * 0.25)) for y in (-1.76, -1.9, -2.04)], (0, 0, -1),
                  0.09, sides=4)
        teeth_row(m, [Vector((sx * 0.12, y, 2.3 + (y + 1.94) * 0.5)) for y in (-1.82, -1.98)], (0, 0, 1), 0.07,
                  sides=4)
    # heavy brow ridges sloping down to the snout, burning gold eyes under them
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 74, sx * 46)
        fierce_eye(m, ctx, P, N, 0.09, sx, iris="NeonGold", style="glow", lid=D, fwd=0.5)
        bpts = [P + Vector((sx * -0.08, -0.1, 0.06)), P + Vector((sx * 0.04, 0.06, 0.12)),
                P + Vector((sx * 0.12, 0.3, 0.16))]
        m.tube(catmull(bpts, 2), [0.05, 0.07, 0.07, 0.06, 0.03], L, sides=6)
        spike(m, bpts[-1], (sx * 0.3, 1, 0.2), 0.05, 0.22, L, sides=4)
    # cheek frills: brass blades fanning back from the jaw hinge
    for sx in (-1, 1):
        P, N = surf(ctx, hc + Vector((0, 0.0, -0.08)), (sx, 0.25, -0.25))
        for k, d in enumerate(((sx * 0.5, 1, 0.3), (sx * 0.6, 1, -0.15), (sx * 0.5, 0.9, -0.55))):
            spike(m, P - N * 0.04, d, 0.06, 0.36 - 0.06 * k, C if k != 1 else D, sides=4)
    # great swept-back brass horns with titan gear rings, small cheek horns (the Horns traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 30, sx * 46)
            pts = horn(m, P - N * 0.05, (sx * 0.28, 1, 0.42), 1.0, 0.1, C, curl=(sx * 0.15, 0.4, -0.3),
                       amount=0.4, sides=7)
            q = pts[int(0.25 * (len(pts) - 1))]
            d = pts[int(0.25 * (len(pts) - 1)) + 1] - q
            _gear(m, q, d, 0.14, L, teeth=7, thick=0.05, hub=D, glow=None)
            P, N = head_anchor(ctx, 82, sx * 104)
            horn(m, P - N * 0.04, (sx * 0.4, 1, -0.05), 0.45, 0.06, L, curl=(0, 0.3, 0.6), amount=0.3, sides=6, n=3)
    # titan collar at the base of the neck, plates and spikes down the back of the neck
    m.torus(npts[2], 0.42, 0.06, L, rot=align(npts[3] - npts[1]), segs=18, rsegs=4)
    for i in range(3, len(npts) - 1, 2):
        q = npts[i]
        d = (npts[i + 1] - npts[i - 1]).normalized()
        back = (Vector((0, 1, 0)) - d * d.y).normalized()
        P, N = surf(ctx, q, back)
        plate(m, P, N, (0.13, 0.17), L, thick=0.05, sides=6)
        spike(m, P + N * 0.02, (N - d * 0.35).normalized(), 0.06, 0.26, D, sides=4)
    # the clock face on the chest: cream dial, ticks, hands, a red jewel and a glass cover
    P, N = surf(ctx, (0, -0.25, 1.42), (0, -1, -0.42))
    R = align(N, 0)
    Xc = R @ Vector((1, 0, 0))
    Yc = R @ Vector((0, 1, 0))
    O = P + N * 0.06
    m.cyl(P - N * 0.05, 0.4, 0.12, D, rot=R, segs=20)
    m.torus(O + N * 0.02, 0.39, 0.045, C, rot=R, segs=20, rsegs=4)
    m.extrude(circle_poly(0.35, 20), 0.03, "Cream", loc=O, rot=R)
    m.torus(O + N * 0.02, 0.34, 0.014, "NeonGold", rot=R, segs=20, rsegs=3, cls="neon")
    for k in range(12):
        a = 2 * math.pi * k / 12
        dirv = Xc * math.cos(a) + Yc * math.sin(a)
        big = k % 3 == 0
        ln = 0.09 if big else 0.05
        m.box(O + N * 0.02 + dirv * (0.28 - ln * 0.5), (0.03 if big else 0.018, ln, 0.02), "TitanDark",
              rot=align(N, math.degrees(a) - 90), bevel=0)
    for ang, ln, w in ((-35, 0.28, 0.035), (60, 0.19, 0.05)):
        a = math.radians(ang)
        dirv = Xc * math.cos(a) + Yc * math.sin(a)
        Mh = Matrix((N.cross(dirv), dirv, N)).transposed()
        m.extrude([(0, ln), (w, ln - 0.08), (w * 0.4, ln - 0.08), (w * 0.4, -0.04), (-w * 0.4, -0.04),
                   (-w * 0.4, ln - 0.08), (-w, ln - 0.08)], 0.02, "TitanDark", loc=O + N * 0.035, rot=Mh)
    m.sphere(O + N * 0.05, 0.05, "NeonRed", segs=10, rings=6, cls="neon")
    m.sphere(O + N * 0.02, (0.35, 0.35, 0.08), "Sky", rot=R, segs=12, rings=5, cls="glass", alpha=0.25)
    # titan scale plates on the flanks, gears on the shoulders and hips
    for sx in (-1, 1):
        for k, (c, d, sz) in enumerate((((0, 0.25, 1.45), (sx, 0.0, 0.7), (0.21, 0.25)),
                                         ((0, 0.25, 1.45), (sx, 0.0, 0.2), (0.18, 0.21)))):
            P, N = surf(ctx, c, d)
            plate(m, P, N, sz, L if k % 2 == 0 else D, thick=0.05, sides=6, roll=20)
        P, N = surf(ctx, (0, -0.25, 1.5), (sx, -0.1, 0.1))
        _gear(m, P + N * 0.02, N, 0.3, L, teeth=11, thick=0.07, hub=C)
        P, N = surf(ctx, (0, 0.72, 1.42), (sx, 0.25, -0.05))
        _gear(m, P + N * 0.02, N, 0.24, L, teeth=9, thick=0.07, hub=C, glow="NeonRed")
    # legs: thick plated legs, gear knees, splayed titan claws
    for sx in (-1, 1):
        m.sphere((sx * 0.46, -0.36, 1.22), (0.32, 0.38, 0.46), C, segs=10, rings=7)
        leg(m, (sx * 0.48, -0.4, 1.12), (sx * 0.58, -0.5, 0.6), (sx * 0.58, -0.68, 0.04), 0.27, C, toes=3,
            toe_len=0.28, claw_color=L, sides=7, joint=False)
        m.sphere((sx * 0.46, 0.76, 1.18), (0.36, 0.5, 0.5), C, segs=10, rings=7)
        leg(m, (sx * 0.48, 0.8, 1.0), (sx * 0.56, 1.06, 0.54), (sx * 0.54, 0.86, 0.04), 0.27, C, toes=3,
            toe_len=0.28, claw_color=L, sides=7, joint=False)
        for kn, ny in (((sx * 0.58, -0.5, 0.6), -0.5),):
            m.sphere(kn, 0.2, C, segs=8, rings=6)
            plate(m, Vector(kn) + Vector((sx * 0.12, ny * 0.12, 0.02)), (sx * 0.6, ny, 0.15), (0.15, 0.17), L,
                  thick=0.05, sides=6)
    # dorsal gear fins and a steam stack down the back, a wind-up key on the rump (the spine traits replace them)
    with body_slot(m, "spine"):
        for k, (y, r) in enumerate(((-0.42, 0.3), (0.02, 0.27))):
            P, N = surf(ctx, (0, y, 1.45), (0, 0.05, 1))
            _gear(m, P + N * (r * 0.4), (1, 0, 0), r, L, teeth=10 - k, thick=0.08, hub=C,
                  glow="NeonGold" if k == 0 else "NeonRed", roll=12 * k)
        P, N = surf(ctx, (0, 0.38, 1.42), (0, 0.1, 1))
        d = (N + Vector((0, 0.5, 0.2))).normalized()
        m.cyl(P - N * 0.05, 0.08, 0.36, D, rot=align(d), segs=10)
        m.torus(P - N * 0.05 + d * 0.36, 0.085, 0.025, L, rot=align(d), segs=10, rsegs=3)
        for j, (t, rr) in enumerate(((0.14, 0.1), (0.4, 0.15))):
            m.sphere(P + d * (0.36 + t) + Vector((0, 0.05 * j, 0.02 * j)), rr, "Snow", segs=7, rings=4, cls="glass",
                     alpha=0.5)
        P, N = surf(ctx, (0, 0.78, 1.42), (0, 0.3, 1))
        m.cyl(P - N * 0.05, 0.06, 0.3, L, rot=align(N), segs=8)
        K = P + N * 0.36
        for sxk in (-1, 1):
            m.torus(K + Vector((sxk * 0.15, 0, 0.02)), 0.12, 0.04, C, rot=align((0, 1, 0)), scale=(1, 0.75, 1),
                    segs=12, rsegs=4)
            m.sphere(K + Vector((sxk * 0.15, 0, 0.02)), 0.035, "NeonGold", segs=6, rings=4, cls="neon")
        m.sphere(K, 0.07, D, segs=8, rings=5)
    # steam vents behind the shoulders (the back traits replace them)
    for slot, sx in (("back_left", -1), ("back_right", 1)):
        with body_slot(m, slot):
            P, N = surf(ctx, (0, 0.3, 1.45), (sx * 0.8, 0.25, 0.7))
            for k, (off, ln, r) in enumerate((((0, -0.08, 0), 0.4, 0.075), ((0, 0.12, -0.04), 0.3, 0.06))):
                b = P + Vector(off) - N * 0.04
                d = (N + Vector((0, 0.7, 0.7))).normalized()
                m.cyl(b, r, ln, L, rot=align(d), segs=10)
                m.torus(b + d * ln, r * 1.05, 0.025, D, rot=align(d), segs=10, rsegs=3)
                m.sphere(b + d * (ln + 0.14), 0.11 + 0.02 * (1 - k), "Snow", segs=7, rings=4, cls="glass", alpha=0.5)
    # clockwork wings swept up and back (the Wings traits replace them)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, -0.3, 1.6), (sx * 0.5, 0.0, 1))
            _dragon_wing(m, P - N * 0.05, sx, s=1.15)
    # long dragon tail sweeping round to the left, an hourglass at the tip (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 1.18, 1.5), (0.08, 1.55, 1.22), (0.42, 1.86, 0.98), (0.98, 1.92, 0.92),
                      (1.44, 1.66, 1.06), (1.62, 1.28, 1.36)], 3)
        tob = m.tube(tp, taper(len(tp), 0.27, 0.08), C, sides=8)
        _recolor(tob, lambda c, nn: L if nn.z < -0.5 else None)
        for i in range(2, len(tp) - 1, 2):
            t_ = (tp[i + 1] - tp[i - 1]).normalized()
            r_ = 0.27 - 0.19 * i / (len(tp) - 1)
            if i in (4, 10):
                m.torus(tp[i], r_ * 1.02, 0.03, L, rot=align(t_), segs=10, rsegs=3)
            up = (UP - t_ * t_.z).normalized()
            spike(m, tp[i] + up * r_ * 0.7, (up - t_ * 0.5).normalized(), 0.06, 0.12 + r_ * 0.5, D, sides=4)
        e = tp[-1]
        Hc = e + Vector((0.02, -0.04, 0.46))
        Rh = align(UP)
        m.tube([e, e + Vector((0.01, -0.02, 0.12))], [0.09, 0.09], D, sides=8)
        for sgn in (-1, 1):
            m.cyl(Hc + UP * (sgn * 0.33 - 0.03), 0.24, 0.06, C, segs=14)
            m.torus(Hc + UP * sgn * 0.33, 0.24, 0.02, "NeonGold", segs=10, rsegs=3, cls="neon")
        for k in range(3):
            a = 2 * math.pi * k / 3 + 0.5
            off = Vector((math.cos(a) * 0.2, math.sin(a) * 0.2, 0))
            m.tube([Hc + off - UP * 0.31, Hc + off + UP * 0.31], 0.025, D, sides=5)
        prof = [(0.0, -0.31), (0.16, -0.27), (0.18, -0.14), (0.04, 0.0), (0.18, 0.14), (0.16, 0.27), (0.0, 0.31)]
        m.lathe(prof, "Sky", loc=Hc, rot=Rh, segs=10, cls="glass", alpha=0.3)
        m.lathe([(0.0, -0.3), (0.15, -0.26), (0.13, -0.14), (0.0, -0.06)], "NeonGold", loc=Hc, rot=Rh, segs=10,
                cls="neon")
        m.lathe([(0.0, 0.05), (0.1, 0.13), (0.09, 0.22), (0.0, 0.23)], "NeonGold", loc=Hc, rot=Rh, segs=8,
                cls="neon")
        m.tube([Hc + UP * 0.04, Hc - UP * 0.1], 0.01, "NeonGold", sides=4, cls="neon")
    ctx.spine = [((0, y, 1.45), (0, 0.1, 1)) for y in (-0.45, -0.05, 0.35, 0.72)]
    ctx.back_l = ((0, 0.3, 1.45), (-0.8, 0.25, 0.7))
    ctx.back_r = ((0, 0.3, 1.45), (0.8, 0.25, 0.7))
    ctx.wings = ((0, -0.3, 1.6), (0, 0.15, 1))
    ctx.tail = ((0, 1.0, 1.45), (0, 1, 0.05))
    ctx.glow_spots = [((0, 0.2, 1.42), (-1, 0, 0.1)), ((0, 0.2, 1.42), (1, 0, 0.1)),
                      ((0, -0.3, 1.5), (-0.6, -0.6, -0.3)), ((0, -0.3, 1.5), (0.6, -0.6, -0.3))]
    ctx.horn_ang = (34, 50)
    ctx.eyes3 = [(34, 0), (50, -36), (50, 36)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (12, 180)
    ctx.unicorn_ang = (44, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Worldroot (Eternal, power 160,000): ancient walking tree giant with a mountain on its back
# --------------------------------------------------------------------------
def _pine(m, base, h, colors=("FrondDark", "Frond"), trunk="TimberDark", lean=(0, 0, 1)):
    """Small stacked-cone pine tree."""
    d = Vector(lean).normalized()
    m.cyl(Vector(base) - d * 0.04, h * 0.07, h * 0.32, trunk, rot=align(d), segs=5)
    for k in range(3):
        t = 0.22 + 0.24 * k
        m.cone(Vector(base) + d * h * t, h * (0.3 - 0.07 * k), h * (0.42 - 0.04 * k), colors[k % 2], rot=align(d),
               segs=7, smooth=False)


def _bark_lines(m, pts, r, color, n=3, seed=0):
    """Raised bark ridges running along a limb path (pts) of radius r."""
    pts = [Vector(p) for p in pts]
    for k in range(n):
        a = 2 * math.pi * (k + 0.3 * _hash(k, seed)) / n
        out = []
        for i, p in enumerate(pts):
            t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            u, v = tangent_frame(t)
            out.append(p + (u * math.cos(a) + v * math.sin(a)) * r * (0.92 + 0.1 * math.sin(i * 1.7 + k)))
        m.tube(out, taper(len(out), r * 0.16, r * 0.08), color, sides=4)


def _shroom(m, base, d, h, r, cap="NeonGreen", stem="Stalk"):
    """Glowing mushroom: a pale stem and a neon cap with a dark rim underneath."""
    d = Vector(d).normalized()
    top = Vector(base) + d * h
    m.tube([Vector(base) - d * 0.03, Vector(base) + d * h * 0.5 + Vector((0.01, 0, 0)), top],
           [r * 0.32, r * 0.26, r * 0.22], stem, sides=6)
    m.sphere(top + d * r * 0.06, (r, r, r * 0.4), cap, rot=align(d), segs=10, rings=5, cls="neon")
    m.cyl(top - d * r * 0.04, r * 0.92, r * 0.1, "MossDark", rot=align(d), segs=10)


def body_worldroot(m):
    n0 = len(m.parts)
    C, D, L = "Timber", "TimberDark", "Moss"
    H = Vector((0, -0.74, 2.66))
    tc = Vector((0, 0.06, 2.22))
    torso = m.sphere(tc, (1.0, 0.8, 0.94), C, rot=(18, 0, 0), segs=24, rings=14)
    for v in torso.data.vertices:                    # bark ridges and heavy shoulders
        dv = v.co - tc
        th = math.atan2(dv.x, dv.y)
        f = 1.0 + 0.05 * math.sin(11 * th + 2.2 * dv.z) + 0.03 * math.sin(5 * th - 3 * dv.z)
        k = max(0.0, min(1.0, (dv.z + 0.2) / 0.9))
        v.co = tc + Vector((dv.x * f * (0.9 + 0.18 * k), dv.y * f, dv.z))
    pelvis = m.sphere((0, 0.2, 1.38), (0.72, 0.56, 0.5), C, segs=16, rings=10)
    _recolor(pelvis, lambda c, nn: D if math.sin(9 * math.atan2(c.x, c.y - 0.2) + 1.5 * c.z) < -0.5 else None)
    head = m.sphere(H, (0.44, 0.4, 0.42), C, segs=16, rings=10)
    hump = _rock(m, (0, 0.52, 2.86), (0.8, 0.62, 0.6), "Basalt", seed=4, subdiv=2, jag=0.12, rot=(10, 0, 0))
    _recolor(hump, lambda c, nn: L if nn.z > 0.5 else ("BasaltLight" if nn.y > 0.5 else None))
    _recolor(torso, lambda c, nn: D if (nn.z < -0.5 or math.sin(11 * math.atan2(c.x - tc.x, c.y - tc.y)
                                                              + 2.2 * (c.z - tc.z)) < -0.55) else None)
    shell = [torso, pelvis, head, hump]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=H.copy(), head_r=0.46, s=1.1,
              foot=(0, 0.05, 1.6, 1.25), waist_z=1.45, waist_c=(0, 0.18))
    # mountain peaks on the back
    for k, (loc, r, sd) in enumerate((((-0.46, 0.5, 3.08), (0.38, 0.34, 0.42), 11), ((0.42, 0.62, 3.0),
                                      (0.34, 0.3, 0.36), 12), ((0.05, 0.78, 3.36), (0.3, 0.28, 0.46), 13))):
        rk = _rock(m, loc, r, "BasaltLight" if k != 2 else "Basalt", seed=sd, subdiv=1, jag=0.16)
        _recolor(rk, lambda c, nn: L if nn.z > 0.62 else ("MossDark" if nn.z > 0.4 else None))
    # face: heavy bark brow, deep glowing eyes, a knot nose, a split mouth with splinter teeth
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 78, sx * 34)
        fierce_eye(m, ctx, P, N, 0.1, sx, iris="NeonGreen", style="glow", lid=D, fwd=0.6, sink=0.5)
    brow_ridge(m, ctx, 0.17, H.z + 0.02, 0.12, D, w=1.3)
    P, N = front_hit(ctx, 0, H.z - 0.1)
    m.sphere(P + N * 0.02, (0.08, 0.1, 0.12), D, rot=align(N), segs=8, rings=6)
    maw(m, ctx, H.z - 0.26, 0.24, depth=-0.06, gap=0.1, teeth=7, tooth=0.13, gum="Maw", tooth_color="Stalk", lip=D)
    for sx in (-1, 1):
        P, N = surf(ctx, H, (sx, -0.55, -0.05))
        spike(m, P - N * 0.05, (N + Vector((sx * 0.5, 0.6, 0.3))).normalized(), 0.07, 0.3, D, sides=4)
    # moss beard and hanging roots under the jaw
    for k in range(7):
        x = (k - 3) * 0.08
        P, N = front_hit(ctx, x, H.z - 0.38)
        ln = 0.24 + 0.16 * _hash(k, 5) - 0.03 * abs(k - 3)
        tip = P + Vector((x * 0.3, -0.06, -ln))
        m.tube(catmull([P - N * 0.04, P + Vector((0, -0.08, -ln * 0.5)), tip], 2), taper(5, 0.07, 0.01),
               L if k % 2 else "MossDark", sides=5)
    # branch antlers with glowing buds and leaves (the Horns traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 32, sx * 48)
            a = P - N * 0.05
            b = a + Vector((sx * 0.3, 0.1, 0.5))
            c = b + Vector((sx * 0.32, 0.18, 0.38))
            m.tube(catmull([a, b, c], 2), taper(5, 0.09, 0.03), D, sides=6)
            tips = [c + Vector((sx * 0.08, 0.04, 0.12))]
            for f, d in ((0.5, (sx * -0.1, -0.1, 0.42)), (0.8, (sx * 0.38, -0.05, 0.12))):
                q = a.lerp(b, f) if f < 0.6 else b.lerp(c, f - 0.5)
                e = q + Vector(d)
                m.tube([q, e], [0.045, 0.012], D, sides=5)
                tips.append(e)
            for e in tips:
                m.sphere(e, 0.04, "NeonGreen", segs=6, rings=4, cls="neon")
            m.ico(b + Vector((sx * 0.08, 0.06, 0.06)), (0.16, 0.12, 0.1), "Gold", subdiv=1)
            m.ico(c + Vector((sx * -0.04, 0.08, -0.02)), (0.12, 0.1, 0.08), "Crimson", subdiv=1)
    # the glowing heart in a hollow of the trunk, sap veins running out of it
    P, N = surf(ctx, (0, 0.06, 1.8), (0, -1, -0.1))
    hol = m.extrude(_smooth_poly([(math.cos(a) * 0.26, math.sin(a) * 0.36) for a in
                                  [2 * math.pi * k / 14 for k in range(14)]]), 0.04, "Maw", loc=P, rot=align(N))
    _conform(hol, ctx.bvh, P, N, lift=0.01)
    m.torus(P + N * 0.02, 0.3, 0.07, D, rot=align(N), scale=(0.95, 1.25, 1), segs=16, rsegs=5)
    m.ico(P + N * 0.06, (0.14, 0.12, 0.18), "NeonGreen", rot=align(N), subdiv=1, cls="neon")
    m.ico(P + N * 0.12, 0.07, "NeonMint", subdiv=1, cls="neon")
    for k, (d0, d1) in enumerate((((-0.3, -1, 0.3), (-0.8, -0.6, 0.8)), ((0.3, -1, 0.3), (0.85, -0.5, 0.7)),
                                  ((-0.3, -1, -0.3), (-0.75, -0.7, -0.75)), ((0.3, -1, -0.35), (0.7, -0.75, -0.8)))):
        _crack(m, ctx, (0, 0.06, 1.8), d0, d1, n=5, jit=0.14, seed=k + 3, r=0.03, color="NeonGreen")
    # moss on the shoulders
    for sx in (-1, 1):
        for d, r in (((sx * 0.8, -0.1, 0.75), 0.3), ((sx * 0.95, 0.25, 0.35), 0.22)):
            P, N = surf(ctx, tc, d)
            m.sphere(P, (r, r * 0.8, r * 0.3), L if r > 0.25 else "MossLight", rot=align(N), segs=10, rings=5)
    # long branch arms with root fingers
    for sx in (-1, 1):
        sh, el, wr = Vector((sx * 0.98, -0.02, 2.56)), Vector((sx * 1.34, -0.22, 1.8)), Vector((sx * 1.4, -0.5,
                                                                                               1.08))
        m.sphere(sh, 0.32, C, segs=12, rings=8)
        up_arm = catmull([sh, sh.lerp(el, 0.5) + Vector((sx * 0.06, 0, 0)), el], 2)
        m.tube(up_arm, [0.27, 0.25, 0.22, 0.21, 0.2], C, sides=9)
        _bark_lines(m, up_arm[1:], 0.23, D, n=3, seed=sx + 2)
        m.sphere(el, 0.21, D, segs=10, rings=6)
        fore = catmull([el, el.lerp(wr, 0.5) + Vector((sx * 0.04, -0.04, 0)), wr], 2)
        m.tube(fore, [0.2, 0.19, 0.17, 0.16, 0.15], C, sides=9)
        _bark_lines(m, fore[1:], 0.17, D, n=3, seed=sx + 4)
        hand = m.sphere(wr + Vector((0, -0.05, -0.08)), (0.19, 0.2, 0.17), D, segs=10, rings=6)
        for k in range(4):
            a = (k - 1.5) * 0.45
            d = Vector((sx * math.sin(a) * 0.9, -math.cos(a), 0)).normalized()
            b0 = wr + Vector((0, -0.05, -0.12)) + d * 0.1
            pts = catmull([b0, b0 + d * 0.2 - UP * 0.15, b0 + d * 0.28 - UP * 0.42, b0 + d * 0.22 - UP * 0.62], 2)
            m.tube(pts, taper(len(pts), 0.065, 0.012), D, sides=5)
        for k, (t, d) in enumerate(((0.35, (sx, 0.4, 0.5)), (0.7, (sx * 0.6, 0.6, -0.2)))):
            q = sh.lerp(el, t)
            m.tube([q, q + Vector(d) * 0.3], [0.05, 0.01], D, sides=4)
            m.ico(q + Vector(d) * 0.32, 0.1, "Crimson" if k else "Gold", subdiv=1)
        q = el.lerp(wr, 0.4)
        m.tube(catmull([q, q + Vector((sx * 0.12, 0.05, -0.3)), q + Vector((sx * 0.1, 0.06, -0.6))], 2),
               taper(5, 0.05, 0.01), L, sides=4)
        m.sphere(el + Vector((sx * 0.08, 0.05, 0.1)), (0.16, 0.12, 0.08), L, rot=(0, sx * 50, 0), segs=8, rings=4)
    # bare branches growing out of the shoulders, autumn leaves
    for sx in (-1, 1):
        a = Vector((sx * 0.78, 0.22, 2.95))
        b = a + Vector((sx * 0.3, 0.1, 0.42))
        c = b + Vector((sx * 0.3, 0.12, 0.2))
        m.tube(catmull([a, b, c], 2), taper(5, 0.08, 0.02), D, sides=5)
        e = b + Vector((sx * -0.05, 0.12, 0.34))
        m.tube([b, e], [0.04, 0.012], D, sides=4)
        for q, col, r in ((c, "Gold", 0.13), (e, "Crimson", 0.11), (b + Vector((sx * 0.12, -0.05, 0.1)), "GoldDark",
                                                                    0.09)):
            m.ico(q, (r * 1.2, r, r * 0.85), col, subdiv=1)
    # root legs
    for sx in (-1, 1):
        _leg(m, (sx * 0.46, 0.2, 1.22), (sx * 0.58, 0.06, 0.66), (sx * 0.62, 0.02, 0.0), 0.3, C, roots=5,
             root_color=D, seed=sx + 5)
    # small pine trees on the mountain (the spine traits replace them)
    with body_slot(m, "spine"):
        for k, (d, h, lean) in enumerate((((-0.45, 0.25, 1), 0.62, (-0.2, 0, 1)), ((0.45, 0.4, 1), 0.52, (0.25, 0.1, 1)),
                                          ((0.05, 0.75, 1), 0.72, (0, 0.1, 1)), ((-0.2, 0.9, 0.6), 0.44, (-0.1, 0.5, 1)),
                                          ((0.25, 0.1, 1), 0.4, (0.1, -0.1, 1)))):
            P, N = surf(ctx, (0, 0.5, 2.7), d)
            _pine(m, P - N * 0.04, h, lean=lean)
    # glowing mushrooms on the back (the back traits replace them)
    for slot, sx in (("back_left", -1), ("back_right", 1)):
        with body_slot(m, slot):
            P, N = surf(ctx, (0, 0.3, 2.4), (sx * 0.75, 0.7, 0.35))
            t1, t2 = tangent_frame(N)
            for k, (o1, o2, h, r) in enumerate(((0, 0, 0.3, 0.2), (0.2, 0.1, 0.2, 0.14), (-0.14, 0.17, 0.16, 0.1))
                                               [:3 if sx < 0 else 2]):
                b = P + t1 * o1 + t2 * o2
                _shroom(m, b - N * 0.03, (N * 0.45 + UP).normalized(), h, r)
    # a trailing root dragging behind (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 0.62, 1.38), (0, 1.0, 1.0), (0.1, 1.3, 0.45), (0.05, 1.62, 0.12)], 2)
        m.tube(tp, taper(len(tp), 0.2, 0.04), D, sides=7)
        m.tube([tp[3], tp[3] + Vector((0.25, 0.2, -0.3))], [0.07, 0.01], D, sides=5)
        m.sphere(tp[2] + Vector((0, 0.04, 0.12)), (0.14, 0.12, 0.06), L, rot=(30, 0, 0), segs=8, rings=4)
    # fireflies
    for k, q in enumerate(((-1.0, 0.6, 3.3), (0.9, 0.9, 3.5), (-0.6, 1.1, 2.4), (1.15, 0.2, 2.9))):
        m.sphere(q, 0.035, "NeonGreen", segs=6, rings=4, cls="neon")
    ctx.spine = [((0, 0.2, 2.3), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (10, 35, 60, 85)]
    ctx.back_l = ((0, 0.3, 2.4), (-0.75, 0.7, 0.35))
    ctx.back_r = ((0, 0.3, 2.4), (0.75, 0.7, 0.35))
    ctx.wings = ((0, 0.2, 2.5), (0, 0.85, 0.6))
    ctx.tail = ((0, 0.4, 1.35), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0.06, 2.2), (-1, -0.3, 0.1)), ((0, 0.06, 2.2), (1, -0.3, 0.1)),
                      ((0, 0.2, 1.4), (-1, -0.2, 0.0)), ((0, 0.2, 1.4), (1, -0.2, 0.0))]
    ctx.horn_ang = (34, 46)
    ctx.eyes3 = [(36, 0), (46, -36), (46, 36)]
    ctx.antenna_ang = (22, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (40, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# Null (tier 12, power 210,000): a floating voxel cube with one huge eye, dissolving into drifting pixels
# --------------------------------------------------------------------------
def _kraken_tentacle(m, base, out, steps, s0, s1, color, tip, seed=0, curl=24.0):
    """Stepped pixel tendril: a staircase of shrinking cubes, alternating a step down and a step out, the
    outward direction curling as it goes; a neon voxel at the tip."""
    p = Vector(base)
    a = math.atan2(out[1], out[0])
    for k in range(steps):
        t = k / max(steps - 1, 1)
        sz = lerp(s0, s1, t)
        if k % 2 == 0 or _hash(k, seed) < 0.15:
            p = p + Vector((0, 0, -sz * 0.9))
        else:
            a += math.radians(curl) * (1 if seed % 2 else -1)
            p = p + Vector((math.cos(a), math.sin(a), 0)) * sz * 0.9 + Vector((0, 0, -sz * 0.15))
        col = "GlitchGrey" if (k % 5 == 4) else color
        m.box(p, (sz, sz, sz), col, bevel=0.0)
    q = p + Vector((0, 0, -s1 * 0.95))
    m.box(q, (s1 * 1.05, s1 * 1.05, s1 * 1.05), tip, bevel=0.0, cls="neon")
    return q


def body_null(m):
    n0 = len(m.parts)
    C, D, L = "Glitch", "Black", "GlitchGrey"
    v, NV = 0.1, 16
    C0 = Vector((0, 0, 2.55))
    half = v * NV / 2
    pos = lambda i, j, k: C0 + Vector(((i + 0.5) * v - half, (j + 0.5) * v - half, (k + 0.5) * v - half))  # noqa
    ic, kc = 7.5, 9.0
    sock = [(6.2, 3.9), (5.6, 3.4), (5.0, 2.9)]

    def in_socket(i, j, k, grow=0.0):
        if j > 2:
            return False
        rx, rz = sock[j]
        return ((i - ic) / (rx + grow)) ** 2 + ((k - kc) / (rz + grow)) ** 2 < 1.0

    def mouth_k(i):
        e = abs(i - 7.5)
        return 3 - (e > 2.5) - (e > 4.5)

    def in_mouth(i, j, k):
        return j <= 1 and abs(i - 7.5) <= 5.6 and mouth_k(i) <= k <= mouth_k(i) + 1

    def hole(i, j, k, cx, cj, ck, r):
        return (j - cj) ** 2 + (k - ck) ** 2 < r * r and (i == cx)

    def occ(i, j, k):
        if (15 - i) + j + (15 - k) < 6 + 3 * _hash(i * 7 + j * 3 + k, 2):        # dissolving top-right-front corner
            return False
        if i + (15 - j) + k < 4 + 2 * _hash(i + j * 5 + k * 11, 4):              # bitten bottom-left-back corner
            return False
        if i + (15 - j) + (15 - k) < 3 + 2 * _hash(i * 3 + j + k * 5, 6):
            return False
        if in_socket(i, j, k) or in_mouth(i, j, k):
            return False
        if hole(i, j, k, 15, 7, 5, 2.3) or hole(i, j, k, 0, 9, 10, 2.0):          # dead-pixel wounds on the sides
            return False
        return True

    def color(i, j, k):
        if j == 0 and in_socket(i, 0, k, grow=1.1):
            return "NeonCyan"
        if j == 2 and in_mouth(i, 1, k):
            return "NeonMagenta"
        if i == 14 and hole(i, j, k, 14, 7, 5, 2.3):
            return "NeonMagenta"
        if i == 1 and hole(i, j, k, 1, 9, 10, 2.0):
            return "NeonCyan"
        surface = i in (0, 15) or j in (0, 15) or k in (0, 15)
        hsh = _hash(i * 131 + j * 17 + k * 7, 9)
        if surface and hsh < 0.035:
            return "NeonCyan" if hsh < 0.018 else "NeonMagenta"
        if k % 5 == 0 or (surface and hsh > 0.86):
            return L
        return C

    shell = []
    for k in range(NV):
        for j in range(NV):
            run = None
            for i in list(range(NV)) + [NV]:
                key = color(i, j, k) if (i < NV and occ(i, j, k)) else None
                if run and key == run[2]:
                    run[1] = i
                    continue
                if run:
                    i0, i1, col = run
                    c = (pos(i0, j, k) + pos(i1, j, k)) / 2
                    ob = m.box(c, ((i1 - i0 + 1) * v, v, v), col, bevel=0.0,
                               cls="neon" if col.startswith("Neon") else "paint")
                    if not col.startswith("Neon"):
                        shell.append(ob)
                run = [i, i, key] if key else None
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=C0.copy(), head_r=0.82, s=1.0,
              foot=(0, 0, 1.0, 1.0), waist_z=1.82, waist_c=(0, 0))
    # the one huge eye, deep in a stepped socket
    E = pos(ic, 2, kc) + Vector((0, v * 0.5, 0))
    m.eye(E, 0.44, look=(0, -1, 0), style="slit", iris="NeonCyan")
    # stepped scowling brow over the eye
    for i in range(1, 15):
        kb = 13 + int(abs(i - ic) / 2.6)
        m.box(pos(i, -1, kb), (v, v * 1.2, v), L if i % 3 else C, bevel=0.0)
        if kb + 1 < NV:
            m.box(pos(i, -1, kb + 1), (v, v * 1.0, v), C, bevel=0.0)
    # pixel teeth in the mouth slot
    for i in range(2, 14):
        kb = mouth_k(i)
        if i % 2 == 0:
            m.box(pos(i, 0.4, kb + 0.9), (v * 0.92, v * 1.4, v * 1.2), "Bone", bevel=0.0)
            m.box(pos(i, 0.4, kb + 0.1), (v * 0.45, v * 1.3, v * 0.5), "Bone", bevel=0.0)
        elif i in (3, 7, 9, 12):
            m.box(pos(i, 0.4, kb - 0.1), (v * 0.8, v * 1.4, v * 0.9), "Bone", bevel=0.0)
    # chromatic fringes on two edges
    m.box(C0 + Vector((-half - 0.03, -half - 0.02, -0.1)), (0.025, 0.025, NV * v * 0.8), "NeonCyan", bevel=0.0,
          cls="neon")
    m.box(C0 + Vector((half + 0.03, -half - 0.02, -0.32)), (0.025, 0.025, NV * v * 0.5), "NeonMagenta", bevel=0.0,
          cls="neon")
    m.box(C0 + Vector((-0.1, -half - 0.03, -half - 0.03)), (NV * v * 0.8, 0.025, 0.025), "NeonMagenta", bevel=0.0,
          cls="neon")
    # voxels breaking off the dissolving corner and drifting away
    corner = pos(15, 0, 15)
    for k in range(30):
        h1, h2, h3 = _hash(k, 21), _hash(k, 22), _hash(k, 23)
        d = Vector((0.55 + 0.6 * h1, -0.3 - 0.5 * h2, 0.6 + 0.5 * h3)).normalized()
        dist = 0.05 + 0.95 * (k / 29) ** 0.8
        sz = lerp(0.1, 0.035, k / 29)
        q = corner + d * dist + Vector((-0.25 * h2, 0.2 * h1, -0.25 * h1))
        col = ("NeonCyan", C, "NeonMagenta", L, C)[k % 5]
        m.box(q, (sz, sz, sz), col, bevel=0.0, cls="neon" if col.startswith("Neon") else "paint")
    for k in range(10):
        h1, h2 = _hash(k, 31), _hash(k, 32)
        q = pos(0, 15, 0) + Vector((-0.1 - 0.5 * h1, 0.1 + 0.4 * h2, -0.1 - 0.3 * h2 + 0.2 * h1))
        sz = lerp(0.09, 0.04, k / 9)
        col = ("NeonMagenta", L, C)[k % 3]
        m.box(q, (sz, sz, sz), col, bevel=0.0, cls="neon" if col.startswith("Neon") else "paint")
    # stepped pixel tendrils hanging under the cube
    for k, (x, y, ox, oy, n) in enumerate(((-0.5, -0.45, -1, -0.6, 14), (0.5, -0.45, 1, -0.7, 13),
                                           (-0.6, 0.15, -1, 0.1, 17), (0.6, 0.2, 1, 0.2, 16),
                                           (-0.25, 0.55, -0.4, 1, 19), (0.3, 0.55, 0.5, 1, 18))):
        base = Vector((x, y, C0.z - half - 0.04))
        _kraken_tentacle(m, base, (ox, oy), n, 0.17, 0.07, C, "NeonCyan" if k % 2 else "NeonMagenta", seed=k + 40)
    # glitch shards jutting from the top: thin stepped pixel columns (the Horns traits replace them)
    with body_slot(m, "horns"):
        for n_, (x, y, h, dx, tipc) in enumerate(((-0.55, -0.35, 6, -1, "NeonCyan"), (-0.15, 0.25, 8, 0, "NeonMagenta"),
                                                   (0.3, -0.1, 5, 1, "NeonCyan"), (-0.5, 0.45, 4, -1, "NeonMagenta"))):
            for k in range(h):
                w = v * (1.6 - 0.9 * k / h)
                q = Vector((x + dx * v * 0.5 * (k // 2), y, C0.z + half + v * (k + 0.5)))
                m.box(q, (w, w, v), C if k % 3 else L, bevel=0.0)
            m.box(Vector((x + dx * v * 0.5 * (h // 2), y, C0.z + half + v * (h + 0.5))), (v * 0.7, v * 0.7, v),
                  tipc, bevel=0.0, cls="neon")
    # a square ring of pixels circling under the cube (the orbit traits replace it)
    with body_slot(m, "orbit"):
        Rr = Matrix.Rotation(math.radians(7), 3, "X") @ Matrix.Rotation(math.radians(45), 3, "Z")
        Oc = C0 - Vector((0, 0, 1.0))
        for side in range(4):
            Rz = Rr @ Matrix.Rotation(math.radians(90 * side), 3, "Z")
            for k in range(9):
                if (k + side) % 4 == 2:
                    continue
                x = -0.96 + 0.24 * k
                col = "NeonCyan" if side % 2 == 0 else "NeonMagenta"
                m.box(Oc + Rz @ Vector((x, -1.12, 0)), (0.17, 0.05, 0.05), col, rot=Rz, bevel=0.0, cls="neon")
            m.box(Oc + Rz @ Vector((-1.12, -1.12, 0)), (0.11, 0.11, 0.11), L, rot=Rz, bevel=0.0)
    # a square pixel ring and a black shadow on the ground (the ground traits replace them)
    with body_slot(m, "ground"):
        m.box((0, 0, 0.012), (1.9, 1.9, 0.02), D, bevel=0.0, cls="glass", alpha=0.55)
        for side in range(4):
            Rz = Matrix.Rotation(math.radians(90 * side), 3, "Z")
            for k in range(7):
                if k == 3:
                    continue
                x = -0.84 + 0.28 * k
                m.box(Rz @ Vector((x, -1.08, 0.03)), (0.2, 0.06, 0.05), "NeonCyan", bevel=0.0, cls="neon")
            m.box(Rz @ Vector((-1.08, -1.08, 0.04)), (0.1, 0.1, 0.07), "NeonMagenta", bevel=0.0, cls="neon")
            m.box(Rz @ Vector((-0.7, -0.7, 0.03)), (0.08, 0.08, 0.05), "NeonMagenta", bevel=0.0, cls="neon")
    ctx.spine = [(C0, (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (20, 48, 76, 104)]
    ctx.back_l = (C0, (-0.7, 0.6, 0.4))
    ctx.back_r = (C0, (0.7, 0.6, 0.4))
    ctx.wings = (C0, (0, 0.8, 0.6))
    ctx.tail = (C0 - Vector((0, 0, 0.3)), (0, 1, -0.2))
    ctx.glow_spots = [(C0, (-1, -0.2, 0.3)), (C0, (1, -0.2, -0.3)), (C0, (-1, 0.5, -0.4)), (C0, (1, 0.5, 0.2))]
    ctx.horn_ang = (30, 50)
    ctx.eyes3 = [(22, 0), (40, -44), (40, 44)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (6, 180)
    ctx.unicorn_ang = (26, 0)
    ctx.cosmic_side = -1
    _ground(m, n0)
    return ctx


BODIES = dict(Orbweaver=body_orbweaver, Skyserpent=body_skyserpent,
              Moonbear=body_moonbear, Singularity=body_singularity,
              Quasar=body_quasar, Chronowyrm=body_chronowyrm, Worldroot=body_worldroot,
              Null=body_null)
BODY_DESC = dict(
    Orbweaver="Celestial, power 13,000 - night-sky spider: a milky way and neon constellations on the abdomen, "
              "a crescent moon, thin silver needle legs and a glowing orb-web ring behind it",
    Skyserpent="Celestial, power 17,000 - cloud-white sky dragon floating in S-curves: long whiskers, dark "
               "antlers, cloud puffs along the spine, small clawed arms holding a glowing moon pearl",
    Moonbear="Celestial, power 26,000 - huge night-blue bear with a glowing crescent moon on the chest, star-tipped "
             "fur, crescent-moon blades rising from the shoulders, moon phases down the back and heavy pale claws",
    Singularity="Cosmic, power 42,000 - floating horror built around a black hole: a spiral accretion disc, a rib "
                "cage of blades, a one-eyed lunar mask with a corona of spikes and three big clawed arms",
    Quasar="Cosmic, power 62,000 - deep-blue space lynx with a spiral galaxy glowing on each flank, two beams of "
           "light shooting up from its head, tufted ears, a pale cheek ruff and a pulsar bobtail",
    Chronowyrm="Eternal, power 120,000 - brass clockwork dragon of time: a wedge snout full of teeth, swept-back "
               "horns, a glass-covered clock face on the chest, gear plates and steam vents down the back, "
               "bronze wings on clock-hand ribs with gold neon edges and a glowing hourglass at the tip of its "
               "long tail",
    Worldroot="Eternal, power 160,000 - ancient walking tree giant: a mossy mountain with little pines on its "
              "back, glowing mushrooms, branch antlers, a bark face with glowing eyes, long branch arms, root "
              "legs and a glowing green heart in a hollow of its trunk",
    Null="?@$73.gndkx!, power 210,000 - a floating black voxel cube with one huge cyan eye in a stepped socket, "
         "a pixel-toothed mouth, a corner dissolving into drifting cyan and magenta voxels, stepped pixel "
         "tendrils and an orbiting ring of pixels",
)
