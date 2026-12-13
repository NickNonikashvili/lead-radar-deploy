"""
v0.3 bodies, the four top tiers:
    Celestial  Moonmoth, Starwhale
    Cosmic     Leviathan, Sentinel
    Eternal    Ouroboros
    Glitched   Glitch (its tier name shows as ?@$73.gndkx!)

Cool-creature style: see bodies_tier_a.py and the v0.3 section of mutant_base.py.
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, smoothstep, circle_poly, star_poly, swatch_uv
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, head_dir, decal,
                          tangent_frame, clamp_z, body_slot)


# --------------------------------------------------------------------------
# shared helpers
# --------------------------------------------------------------------------
def _mframe(sx, out, normal):
    """Frame for a flat part on side sx (+1 = model's right). `out` / `normal` are given for the
    right side; the left side gets the mirror image (no reflection matrix, so normals stay out).
    Local +X runs along `out` (multiply local x by sx), local +Z is the face normal."""
    o, n = Vector(out), Vector(normal)
    if sx < 0:
        o = Vector((o.x, -o.y, -o.z))
        n = Vector((-n.x, n.y, n.z))
    X = o.normalized()
    Y = n.cross(X).normalized()
    Z = X.cross(Y).normalized()
    return Matrix((X, Y, Z)).transposed()


def _wp(root, R, sx, x, y, z=0.0):
    """World point of local (x, y, z) in a _mframe frame."""
    return Vector(root) + R @ Vector((sx * x, y, z))


def _flat(m, poly, sx, depth, color, root, R, z=0.0, cls="paint", bevel=0.0, **kw):
    pts = [(sx * x, y) for x, y in poly]
    return m.extrude(pts, depth, color, loc=Vector(root) + R @ Vector((0, 0, z)), rot=R, bevel=bevel,
                     cls=cls, **kw)


def _smooth_poly(ctrl, n=4):
    """Closed smooth outline through the control points."""
    pts = [Vector((x, y, 0)) for x, y in ctrl]
    loop = catmull(pts + [pts[0]], n)[:-1]
    return [(p.x, p.y) for p in loop]


def _crescent(r, ri=0.8, d=0.36, n=12, rot=0.0, cx=0.0, cy=0.0):
    """Crescent moon of radius r, its horns pointing along `rot` (degrees, 0 = +X)."""
    xs = (1 - ri * ri + d * d) / (2 * d)
    ys = math.sqrt(max(0.0, 1 - xs * xs))
    t0 = math.atan2(ys, xs)
    p0 = math.atan2(ys, xs - d)
    pts = []
    for i in range(n + 1):
        a = t0 + (2 * math.pi - 2 * t0) * i / n
        pts.append((math.cos(a), math.sin(a)))
    for i in range(1, n):
        a = (2 * math.pi - p0) - (2 * math.pi - 2 * p0) * i / n
        pts.append((d + ri * math.cos(a), ri * math.sin(a)))
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cx + r * (x * c - y * s), cy + r * (x * s + y * c)) for x, y in pts]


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


def _poly_pts(poly, root, R, sx, z=0.0):
    return [_wp(root, R, sx, x, y, z) for x, y in poly]


# --------------------------------------------------------------------------
# Moonmoth (Celestial, power 14,000): furry lunar moth, huge night wings with neon moons
# --------------------------------------------------------------------------
def _feather_antenna(m, pts, color, barb, tip=None):
    m.tube(pts, taper(len(pts), 0.04, 0.018), color, sides=6)
    n = len(pts)
    for i in range(1, n - 1):
        t = (pts[i + 1] - pts[i - 1]).normalized()
        side = t.cross(FWD).normalized()
        L = barb * math.sin(math.pi * (0.15 + 0.85 * i / (n - 1)) ** 0.9)
        for s in (-1, 1):
            d = (side * s + t * 0.75).normalized()
            m.cone(pts[i] - d * 0.01, 0.026, L, color, rot=align(d), segs=4, smooth=False)
    if tip:
        m.sphere(pts[-1], 0.05, tip, segs=8, rings=6, cls="neon")


def _insect_leg(m, hip, knee, ankle, foot, r, color, dark, fur=None):
    hip, knee, ankle, foot = map(Vector, (hip, knee, ankle, foot))
    th = catmull([hip, (hip + knee) / 2 + UP * 0.06, knee], 2)
    m.tube(th, taper(len(th), r, r * 0.8), color, sides=8)
    if fur:
        mid = hip.lerp(knee, 0.55) + UP * 0.05
        m.sphere(mid, (r * 1.6, r * 1.6, (knee - hip).length * 0.34), fur, rot=align(knee - hip), segs=10,
                 rings=6)
        m.cone(knee - (knee - hip).normalized() * 0.05, r * 0.95, r * 3.2, fur,
               rot=align(((knee - hip).normalized() + UP * 0.6).normalized()), segs=6)
    m.sphere(knee, r * 0.85, color, segs=10, rings=6)
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.78, r * 0.7, r * 0.56], color, sides=8)
    m.sphere(ankle, r * 0.56, dark, segs=8, rings=6)
    m.tube([ankle, foot + UP * 0.03], [r * 0.5, r * 0.34], dark, sides=6)
    d = (foot - ankle).normalized()
    side = d.cross(UP).normalized() if abs(d.z) < 0.95 else SIDE
    for k in (-1, 1):
        claw(m, foot + UP * 0.08, (d * 0.4 + side * k * 0.7).normalized(), 0.15, 0.034, "Claw")
        clamp_z(m.parts[-1], 0.0)
    # spurs on the shin
    for t in (0.35, 0.65):
        sp = knee.lerp(ankle, t)
        spike(m, sp, ((ankle - knee).normalized() * -0.5 + UP * 0.6 + (knee - hip).normalized() * 0.6).normalized(),
              0.035, 0.16, dark, sides=4)


def _xform_poly(poly, rot=0.0, scale=1.0):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [((x * c - y * s) * scale, (x * s + y * c) * scale) for x, y in poly]


def _moth_wing(m, sx, root, R, outline, color, edge, vein_color, veins, moons, stars):
    _flat(m, outline, sx, 0.05, color, root, R)
    pts = _poly_pts(outline, root, R, sx)
    m.tube(pts + [pts[0]], 0.04, edge, sides=5, caps=False)
    for v in veins:
        vp = catmull([Vector((x, y, 0)) for x, y in v], 2)
        m.tube([_wp(root, R, sx, p.x, p.y) for p in vp], taper(len(vp), 0.034, 0.016), vein_color, sides=5)
    for (cx, cy, r, rot, col) in moons:
        _flat(m, circle_poly(r * 1.18, 20), sx, 0.07, "NightDark", _wp(root, R, sx, cx, cy), R)
        _flat(m, _crescent(r, rot=rot, cx=0.0, cy=0.0), sx, 0.095, col, _wp(root, R, sx, cx, cy), R, cls="neon")
    for (cx, cy, r) in stars:
        m.star(_wp(root, R, sx, cx, cy), r, 0.08, "NeonWhite", r_in=r * 0.38, n=4, rot=R, cls="neon")


def body_moonmoth(m):
    C, D, L = "Lunar", "LunarDark", "Night"
    T = Vector((0, 0.05, 1.62))
    thorax = m.sphere(T, (0.52, 0.52, 0.56), C, segs=22, rings=14)
    head = m.sphere((0, -0.54, 1.98), (0.31, 0.28, 0.3), C, segs=20, rings=12)
    ab = catmull([(0, 0.4, 1.4), (0, 0.9, 1.18), (0, 1.22, 0.84), (0, 1.34, 0.46)], 3)
    abr = [0.44, 0.46, 0.46, 0.44, 0.4, 0.35, 0.3, 0.24, 0.17, 0.0]
    abdomen = m.tube(ab, abr, C, sides=16)
    shell = [thorax, head, abdomen]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light="Seraph",
              head_c=Vector((0, -0.54, 1.98)), head_r=0.44, s=0.9, foot=(0, 0.15, 1.25, 1.35), waist_z=1.55,
              waist_c=(0, 0.05))
    # abdomen segments + a stinger tip
    for i in range(2, len(ab) - 2, 2):
        t = (ab[i + 1] - ab[i - 1]).normalized()
        m.torus(ab[i], abr[i] * 0.96, 0.07, L, rot=align(t), scale=(1, 1, 1.6), segs=20, rsegs=6)
    m.cone(ab[-2] - UP * 0.02, 0.07, 0.34, "Claw", rot=align((0, 0.35, -1)), segs=6, smooth=False)
    # shaggy mane around the neck: fur locks sweeping out, back and down
    nc = Vector((0, -0.3, 1.8))
    ax = Vector((0, -0.62, 0.42)).normalized()
    t1, t2 = tangent_frame(ax)
    for row, (R0, h, rr, n, off, back) in enumerate(((0.46, 0.5, 0.15, 13, 0.0, 0.0),
                                                      (0.4, 0.42, 0.13, 11, 0.5, 0.14),
                                                      (0.34, 0.34, 0.11, 9, 0.25, 0.28))):
        for k in range(n):
            a = 2 * math.pi * (k + off) / n
            rad = t1 * math.cos(a) + t2 * math.sin(a)
            base = nc + rad * R0 + ax * back
            d = (rad * 0.9 + Vector((0, 0.45, 0)) - UP * 0.2 + ax * 0.15 * row).normalized()
            m.cone(base, rr, h * (1.0 if k % 2 else 0.8), C if row != 1 else "Seraph", rot=align(d), segs=6)
    # fur over the thorax and the top of the abdomen
    for sx in (-1, 1):
        for a, b in ((35, 15), (65, 5), (95, 0), (50, 40), (85, 35), (115, 20)):
            d = Vector((sx * math.sin(math.radians(a)), math.sin(math.radians(b)), math.cos(math.radians(a))))
            P, N = surf(ctx, T, d)
            m.cone(P - N * 0.1, 0.14, 0.34, C, rot=align((N + UP * 0.1 + Vector((0, 0.45, 0))).normalized()),
                   segs=6)
    for y, z in ((0.78, 1.44), (1.06, 1.16)):
        for sx in (-0.5, 0.5):
            P, N = surf(ctx, (0, y - 0.15, z - 0.3), (sx, 0.5, 1))
            m.cone(P - N * 0.08, 0.11, 0.26, C, rot=align((N + Vector((0, 0.5, 0))).normalized()), segs=7)
    # face: glowing almond compound eyes under a heavy brow, hooked bone mandibles
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 82, sx * 46)
        fierce_eye(m, ctx, P, N, 0.145, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.35, tilt=22)
        pts = []
        for k in range(5):
            t = k / 4.0
            Q, NQ = head_anchor(ctx, 70 - 12 * t, sx * (18 + 50 * t))
            pts.append(Q + NQ * 0.04)
        m.tube(pts, [0.055, 0.07, 0.07, 0.06, 0.035], D, sides=8)
        mb = Vector((sx * 0.17, -0.7, 1.84))
        pts = catmull([mb, mb + Vector((sx * 0.1, -0.18, -0.08)), mb + Vector((sx * 0.02, -0.34, -0.16)),
                       mb + Vector((sx * -0.14, -0.38, -0.18))], 2)
        m.tube(pts, taper(len(pts), 0.07, 0.0, 1.2), "Bone", sides=8)
        m.tube(catmull([(sx * 0.2, -0.66, 1.92), (sx * 0.3, -0.8, 1.8), (sx * 0.3, -0.86, 1.62)], 2),
               taper(5, 0.05, 0.022), D, sides=6)
    m.sphere((0, -0.78, 1.93), (0.14, 0.07, 0.1), D, segs=10, rings=6)
    # feathery antennae sweeping back like horns
    for sx in (-1, 1):
        pts = catmull([(sx * 0.1, -0.64, 2.2), (sx * 0.28, -0.78, 2.64), (sx * 0.6, -0.68, 3.05),
                       (sx * 1.0, -0.42, 3.25)], 3)
        _feather_antenna(m, pts, D, 0.3, tip="NeonCyan")
    # crescent sigil on the chest
    P, N = surf(ctx, T, (0, -1, -0.45))
    m.extrude(_crescent(0.15, rot=90), 0.05, "NeonYellow", loc=P + N * 0.01, rot=align(N), cls="neon")
    # raised hooked forelegs, four stout walking legs
    for sx in (-1, 1):
        f = lambda p: Vector((sx * p[0], p[1], p[2]))
        _insect_leg(m, f((0.26, -0.3, 1.32)), f((0.64, -0.74, 1.56)), f((0.62, -1.04, 1.1)),
                    f((0.5, -1.16, 0.8)), 0.09, D, "NightDark", fur=C)
        for hip, knee, ankle, foot in (((0.34, -0.02, 1.28), (0.92, -0.2, 1.36), (1.12, -0.32, 0.34),
                                        (1.2, -0.38, 0.0)),
                                       ((0.32, 0.32, 1.28), (0.86, 0.64, 1.36), (1.04, 1.0, 0.34),
                                        (1.1, 1.18, 0.0))):
            _insect_leg(m, f(hip), f(knee), f(ankle), f(foot), 0.1, D, "NightDark", fur=C)
    # huge night wings: hooked fore wings with crescent-moon eyespots, swallow-tailed hind wings
    fore = _smooth_poly([(0.0, -0.1), (0.25, 0.45), (0.65, 1.05), (1.1, 1.6), (1.52, 2.04), (1.84, 2.3),
                         (2.1, 2.36), (2.02, 2.18), (1.86, 2.02), (1.82, 1.72), (1.9, 1.36), (1.86, 1.0),
                         (1.62, 0.62), (1.2, 0.3), (0.7, 0.06), (0.3, -0.06)], 3)
    fore_in = _smooth_poly([(0.06, -0.04), (0.3, 0.5), (0.62, 0.92), (0.95, 0.95), (1.08, 0.58), (0.8, 0.22),
                            (0.36, 0.0)], 3)
    hind = _xform_poly(_smooth_poly([(0.05, -0.08), (0.7, 0.02), (1.3, -0.12), (1.62, -0.45), (1.6, -0.85),
                                     (1.42, -1.1), (1.4, -1.36), (1.52, -1.7), (1.66, -2.02), (1.72, -2.22),
                                     (1.52, -2.06), (1.22, -1.7), (1.0, -1.36), (0.74, -1.06), (0.42, -0.74),
                                     (0.15, -0.4)], 3), rot=18, scale=0.86)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            root = Vector((sx * 0.22, 0.36, 1.8))
            R = _mframe(sx, (1, 0.34, 0.05), (0.24, -1, 0.05))
            _moth_wing(m, sx, root, R, fore, L, "NightDark", D,
                       veins=[[(0.1, 0.0), (0.82, 1.0), (1.86, 2.22)], [(0.1, 0.0), (1.02, 0.7), (1.88, 1.3)],
                              [(0.1, 0.0), (0.95, 0.3), (1.7, 0.66)]],
                       moons=[(1.36, 1.42, 0.36, 25, "NeonYellow")],
                       stars=[(0.66, 0.84, 0.1), (1.72, 2.04, 0.08), (1.7, 0.82, 0.08), (1.18, 0.52, 0.07),
                              (1.94, 1.22, 0.06), (0.9, 1.5, 0.06)])
            _flat(m, fore_in, sx, 0.07, "NightDark", root, R)
            # furry leading edge
            ce = catmull([Vector((0.05, 0.05, 0)), Vector((0.4, 0.62, 0)), Vector((0.85, 1.24, 0))], 2)
            m.tube([_wp(root, R, sx, p.x, p.y) for p in ce], taper(len(ce), 0.1, 0.04), C, sides=8)
            hroot = root - R @ Vector((0, 0, 0.07)) - UP * 0.08
            _moth_wing(m, sx, hroot, R, hind, L, "NightDark", D,
                       veins=[[(0.1, -0.05), (0.85, -0.2), (1.55, -0.1)],
                              [(0.1, -0.05), (1.0, -0.6), (1.86, -1.2)]],
                       moons=[(1.2, -0.3, 0.2, 40, "NeonWhite")],
                       stars=[(0.6, -0.2, 0.07), (1.72, -1.02, 0.06), (1.0, -0.82, 0.05)])
            tip = _wp(hroot, R, sx, *_xform_poly([(1.66, -2.16)], rot=18, scale=0.86)[0])
            m.sphere(tip, 0.06, "NeonWhite", segs=8, rings=6, cls="neon")
            m.sphere(root + Vector((sx * 0.04, 0.02, -0.08)), (0.24, 0.2, 0.3), C, segs=12, rings=8)
    ctx.spine = [((0, y, 1.45), (0, 0.4, 1)) for y in (-0.15, 0.1, 0.35, 0.6)]
    ctx.back_l = ((0, 0.25, 1.55), (-0.85, 0.5, 0.4))
    ctx.back_r = ((0, 0.25, 1.55), (0.85, 0.5, 0.4))
    ctx.wings = ((0, 0.05, 1.7), (0, 1, 0.35))
    ctx.tail = ((0, 1.05, 0.95), (0, 1, -0.2))
    ctx.glow_spots = [((0, 0.05, 1.55), (-1, -0.2, -0.2)), ((0, 0.05, 1.55), (1, -0.2, -0.2)),
                      ((0, 0.95, 1.0), (-1, 0.2, 0.0)), ((0, 0.95, 1.0), (1, 0.2, 0.0))]
    ctx.horn_ang = (36, 40)
    ctx.eyes3 = [(30, 0), (40, -45), (40, 45)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (6, 180)
    return ctx


# --------------------------------------------------------------------------
# Starwhale (Celestial, power 20,000): floating whale with constellations and a stardust trail
# --------------------------------------------------------------------------
def _spine_at(pts, y):
    """Point on a spine polyline (monotonic in y) at the given y."""
    for a, b in zip(pts[:-1], pts[1:]):
        if a.y <= y <= b.y:
            t = (y - a.y) / max(1e-6, b.y - a.y)
            return a.lerp(b, t)
    return pts[0] if y < pts[0].y else pts[-1]


def _ring_dir(ang, sx):
    """Direction around a +Y body axis: ang 0 = top, 90 = side (sx), 180 = bottom."""
    a = math.radians(ang)
    return Vector((sx * math.sin(a), 0.0, math.cos(a)))


def _constellation(m, ctx, spine, stars, sx, lift=0.03, line="NeonCyan", dot="NeonWhite"):
    pts = []
    for y, ang, big in stars:
        P, N = surf(ctx, _spine_at(spine, y), _ring_dir(ang, sx))
        pts.append((y, ang, P, N))
        m.sphere(P + N * 0.02, 0.065 if big else 0.048, dot, segs=10, rings=6, cls="neon")
        if big:
            m.star(P + N * 0.025, 0.16, 0.025, dot, r_in=0.04, n=4, rot=align(N, 45 * big), cls="neon")
    for (y0, a0, _, _), (y1, a1, _, _) in zip(pts[:-1], pts[1:]):
        seg = []
        for k in range(6):
            t = k / 5.0
            P, N = surf(ctx, _spine_at(spine, lerp(y0, y1, t)), _ring_dir(lerp(a0, a1, t), sx))
            seg.append(P + N * lift)
        m.tube(seg, 0.021, line, sides=5, cls="neon")


def body_starwhale(m):
    C, D, L = "Starwhale", "StarwhaleDark", "StarwhaleLight"
    spine = catmull([(0, -2.16, 2.86), (0, -1.55, 2.54), (0, -0.75, 2.12), (0, 0.15, 1.88), (0, 0.98, 1.84),
                     (0, 1.62, 2.1), (0, 1.98, 2.62)], 4)
    n = len(spine)
    rad = []
    for i in range(n):
        u = i / (n - 1)
        front = max(0.1, min(u / 0.3, 1.0)) ** 0.55
        back = 1.0 if u < 0.36 else 1 - 0.86 * ((u - 0.36) / 0.64) ** 1.1
        rad.append(max(0.02, 0.96 * front * back))
    rad[0] = 0.0
    body = m.tube(spine, rad, C, sides=22, sx=1.0, sy=0.84)
    for v in body.data.vertices:                  # flatter brow, heavier jaw
        c = _spine_at(spine, v.co.y)
        dz = v.co.z - c.z
        k = smoothstep((-0.7 - v.co.y) / 1.1)
        if dz > 0:
            v.co.z = c.z + dz * (1 - 0.2 * k)
        else:
            v.co.z = c.z + dz * (1 + 0.08 * k)
            v.co.x *= 1 + 0.06 * k
    _recolor(body, lambda c, n: D if n.z > 0.5 - 0.25 * smoothstep((c.y - 0.6) / 1.2) else None)
    shell = [body]
    hf = (spine[0] - spine[6]).normalized()            # head forward (pitched up)
    hu = SIDE.cross(hf).normalized() * -1               # head up
    if hu.z < 0:
        hu = -hu
    hc = _spine_at(spine, -1.45)
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.66, s=1.0, foot=(0, 0.0, 1.15, 1.7), waist_z=1.25,
              waist_c=(0, 0.1))
    # ventral grooves under the chin and belly
    for k in range(7):
        ang = 180 + (k - 3) * 15
        pts = []
        for j in range(8):
            y = lerp(-1.98, -0.15 + 0.1 * abs(k - 3), j / 7)
            P, N = surf(ctx, _spine_at(spine, y), _ring_dir(ang, 1))
            pts.append(P + N * 0.005)
        m.tube(pts, [0.02, 0.035, 0.04, 0.04, 0.04, 0.035, 0.03, 0.015], L, sides=6)
    # stern jawline that drops toward the back, with a row of teeth
    mouth = []
    for k in range(17):
        u = -1 + 2 * k / 16
        th = math.radians(u * 82)
        d = SIDE * math.sin(th) + hf * math.cos(th) - hu * (0.3 + 0.34 * abs(u))
        P, N = surf(ctx, _spine_at(spine, -1.25), d)
        mouth.append((P, N, u))
    m.tube([P + N * 0.005 for P, N, u in mouth], [0.03 + 0.025 * (1 - abs(u)) for P, N, u in mouth], "Maw",
           sides=6)
    m.tube([P + N * 0.02 + UP * 0.04 for P, N, u in mouth], 0.03, D, sides=6)
    for P, N, u in mouth[2:-2]:
        if abs(u) < 0.8:
            m.cone(P + N * 0.02 + UP * 0.03, 0.035, 0.12, "Bone", rot=align((-UP + N * 0.4).normalized()), segs=5,
                   smooth=False)
    # small fierce glowing eyes under a heavy brow
    for sx in (-1, 1):
        ec = _spine_at(spine, -1.3)
        P, N = surf(ctx, ec, SIDE * sx * 0.9 + hf * 0.45 - hu * 0.02)
        fierce_eye(m, ctx, P, N, 0.135, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.45, tilt=18)
        pts = []
        for k in range(5):
            t = k / 4.0
            Q, NQ = surf(ctx, ec, SIDE * sx * 0.9 + hf * (0.75 - 0.6 * t) + hu * (0.22 + 0.1 * (1 - t)))
            pts.append(Q + NQ * 0.03)
        m.tube(pts, [0.04, 0.06, 0.065, 0.055, 0.03], D, sides=8)
    # constellations on the flanks and the back
    _constellation(m, ctx, spine, [(-0.95, 62, 1), (-0.5, 50, 0), (-0.05, 64, 0), (0.35, 52, 1), (0.8, 72, 0),
                                   (0.3, 92, 0), (-0.35, 98, 1)], 1)
    _constellation(m, ctx, spine, [(-0.9, 70, 1), (-0.35, 56, 0), (0.15, 72, 1), (0.65, 58, 0)], -1)
    _constellation(m, ctx, spine, [(-1.3, 18, 1), (-0.8, 8, 0), (-0.3, 22, 0)], 1)
    for y, ang, sx in ((-1.65, 40, 1), (-0.2, 30, -1), (0.55, 25, 1), (1.05, 50, -1), (1.15, 40, 1),
                       (0.1, 115, -1), (-1.1, 115, 1)):
        P, N = surf(ctx, _spine_at(spine, y), _ring_dir(ang, sx))
        m.sphere(P + N * 0.015, 0.04, "NeonWhite", segs=8, rings=4, cls="neon")
    # pectoral fins with a knobbly leading edge
    pfin = _smooth_poly([(0.0, -0.24), (0.5, -0.3), (1.0, -0.26), (1.42, -0.1), (1.52, 0.04), (1.22, 0.2),
                         (0.72, 0.34), (0.25, 0.4), (0.0, 0.3)], 3)
    for sx in (-1, 1):
        P, N = surf(ctx, _spine_at(spine, -0.75), _ring_dir(122, sx))
        R = _mframe(sx, (1, 0.45, -0.6), (0.35, -0.55, 0.8))
        _flat(m, pfin, sx, 0.09, D, P - N * 0.1, R, bevel=0.03)
        for k in range(5):
            t = 0.12 + 0.18 * k
            m.sphere(_wp(P - N * 0.1, R, sx, 1.45 * t, -0.2 - 0.06 * math.sin(math.pi * t)), 0.06, L, segs=8,
                     rings=6)
        m.sphere(_wp(P - N * 0.1, R, sx, 0.95, 0.0, 0.05), 0.05, "NeonWhite", segs=8, rings=4, cls="neon")
    # swept dorsal fin
    P, N = surf(ctx, _spine_at(spine, 0.75), UP)
    R = _mframe(1, (0, 1, 0), (1, 0, 0))
    _flat(m, [(-0.42, -0.14), (0.3, -0.14), (0.78, 0.46), (0.64, 0.52), (0.12, 0.32), (-0.3, 0.08)], 1, 0.11,
          D, P - N * 0.04, R, bevel=0.03)
    # crystal horn on the brow (the Glow and UnicornHorn traits replace it)
    with body_slot(m, "forehead"):
        P, N = surf(ctx, _spine_at(spine, -1.4), hu + hf * 0.15)
        d = (hu + hf * 0.5).normalized()
        m.crystal(P - d * 0.08, 0.13, 0.95, "Crystal", rot=align(d, 30), sides=6, tip=0.45)
        m.torus(P + d * 0.04, 0.14, 0.035, "NeonCyan", rot=align(d), segs=16, rsegs=6, cls="neon")
    # tail flukes (the Tail traits replace them)
    with body_slot(m, "tail"):
        E = spine[-1]
        t = (spine[-1] - spine[-3]).normalized()
        fl = _smooth_poly([(0.0, -0.2), (0.4, -0.12), (0.82, 0.08), (1.2, 0.42), (1.18, 0.56), (0.86, 0.44),
                           (0.5, 0.36), (0.16, 0.46), (0.0, 0.36)], 3)
        for sx in (-1, 1):
            R = _mframe(sx, (1, 0, 0), Vector((1, 0, 0)).cross(t))
            _flat(m, fl, sx, 0.1, D, E - t * 0.15, R, bevel=0.03)
            for x, y in ((0.55, 0.12), (0.95, 0.38)):
                m.sphere(_wp(E - t * 0.15, R, sx, x, y, 0.06), 0.05, "NeonWhite", segs=8, rings=4, cls="neon")
        m.sphere(E - t * 0.1, 0.17, C, segs=12, rings=8)
    # celestial crystals grown on the back
    for y, ang, r, h, roll in ((0.25, 22, 0.12, 0.62, 10), (0.42, 38, 0.09, 0.42, 40), (0.08, 40, 0.08, 0.36, 70),
                               (-0.3, -28, 0.08, 0.38, 20), (-0.15, -42, 0.06, 0.26, 50)):
        P, N = surf(ctx, _spine_at(spine, y), _ring_dir(abs(ang), 1 if ang > 0 else -1))
        m.crystal(P - N * 0.06, r, h, "Crystal", rot=align((N + Vector((0, 0.35, 0.3))).normalized(), roll), sides=5)
    # stardust trail spiralling from the belly down to a glowing pool on the ground
    for k in range(3):
        y0 = (-0.35, 0.1, 0.55)[k]
        bz = surf(ctx, _spine_at(spine, y0), (0, 0, -1))[0].z
        a0 = k * 2 * math.pi / 3
        pts = []
        for j in range(14):
            t = j / 13
            a = a0 + t * 3.4
            r = 0.1 + 0.5 * t
            pts.append(Vector((math.cos(a) * r, lerp(y0, 0.1, t) + math.sin(a) * r * 0.8, lerp(bz + 0.06, 0.06, t ** 0.85))))
        m.tube(pts, taper(14, 0.1, 0.035), "Crystal", sides=8, cls="glass", alpha=0.45)
        for j in (2, 5, 8, 11):
            m.star(pts[j] + Vector((0, 0, 0.02)), 0.12 - 0.015 * j / 3, 0.03, "NeonWhite", r_in=0.035, n=4,
                   rot=(90, 0, 30 * j + 40 * k), cls="neon")
    m.sphere((0, 0.1, 0.02), (0.78, 0.7, 0.04), "Crystal", segs=20, rings=6, cls="glass", alpha=0.35)
    m.torus((0, 0.1, 0.03), 0.72, 0.03, "NeonCyan", scale=(1, 0.9, 1), segs=32, rsegs=5, cls="neon")
    for a, r in ((20, 0.5), (110, 0.56), (200, 0.45), (290, 0.55), (65, 0.3), (245, 0.28)):
        m.star((math.cos(math.radians(a)) * r, 0.1 + math.sin(math.radians(a)) * r, 0.07), 0.08, 0.03, "NeonWhite",
               r_in=0.025, n=4, rot=(0, 0, a), cls="neon")
    ctx.spine = [((0, y, 1.6), (0, 0.15, 1)) for y in (-1.1, -0.45, 0.2, 0.85)]
    ctx.back_l = ((0, 0.1, 1.7), (-0.8, 0.1, 0.6))
    ctx.back_r = ((0, 0.1, 1.7), (0.8, 0.1, 0.6))
    ctx.wings = ((0, -0.4, 1.7), (0, 0.1, 1))
    ctx.tail = ((0, 1.55, 2.15), (0, 1, 0.35))
    ctx.glow_spots = [((0, -0.6, 1.65), (-1, 0, -0.2)), ((0, -0.6, 1.65), (1, 0, -0.2)),
                      ((0, 0.6, 1.75), (-1, 0, 0.1)), ((0, 0.6, 1.75), (1, 0, 0.1))]
    ctx.horn_ang = (40, 50)
    ctx.eyes3 = [(30, 0), (40, -40), (40, 40)]
    ctx.antenna_ang = (36, 0)
    ctx.hat_ang = (16, 180)
    ctx.unicorn_ang = (40, 0)
    return ctx


# --------------------------------------------------------------------------
# Leviathan (Cosmic, power 35,000): coiled cosmic sea-serpent rearing up, nebula fins
# --------------------------------------------------------------------------
def _basis(X, N):
    """Rotation with local X along X and local Z along N (made orthogonal)."""
    X = Vector(X).normalized()
    Y = Vector(N).cross(X).normalized()
    Z = X.cross(Y).normalized()
    return Matrix((X, Y, Z)).transposed()


def _slab(m, P, X, N, w, h, thick, color, sides=6, cls="paint"):
    """Flat hexagonal slab (scute / plate) at P: long axis X, facing N."""
    R = _basis(X, N)
    m.extrude(circle_poly(1.0, sides), thick, color, loc=Vector(P) + R @ Vector((0, 0, thick * 0.3)), rot=R,
              bevel=min(0.025, thick * 0.4), scale=(w, h, 1.0), cls=cls)


def _sail(m, base, back, up, h, length, membrane, spine_col, n_spines=3, alpha=0.5):
    """Spined fin sail standing on `base`, its spines raking toward `back`."""
    R = _basis(back, Vector(back).cross(up))
    poly = [(-length * 0.5, -0.05), (length * 0.55, -0.05), (length * 0.95, h * 0.55), (length * 0.7, h),
            (length * 0.2, h * 0.72), (-length * 0.2, h * 0.5)]
    m.extrude(poly, 0.04, membrane, loc=base, rot=R, cls="glass", alpha=alpha)
    for k in range(n_spines):
        t = k / max(1, n_spines - 1)
        x0 = lerp(-length * 0.35, length * 0.45, t)
        tipx, tipy = lerp(-length * 0.1, length * 0.85, t), h * lerp(0.62, 0.98, 1 - abs(t - 0.6))
        a = Vector(base) + R @ Vector((x0, -0.08, 0))
        b = Vector(base) + R @ Vector((tipx, tipy + 0.06, 0))
        m.tube([a, a.lerp(b, 0.5), b], [0.04, 0.03, 0.0], spine_col, sides=5, cls="neon")


def body_leviathan(m):
    C, D, L = "Nebula", "NebulaDark", "NebulaLight"
    cx, cy = 0.0, 0.3
    ctrl, a0, a1 = [], 300.0, 810.0
    for k in range(18):
        t = k / 17
        a = math.radians(lerp(a0, a1, t))
        R = lerp(1.72, 0.86, t)
        ctrl.append(Vector((cx + math.cos(a) * R, cy + math.sin(a) * R, 0.0)))
    n_sp = len(ctrl)
    ctrl += [Vector(p) for p in ((-0.5, 1.12, 0.0), (-0.68, 0.85, 0.75), (-0.4, 0.55, 1.6), (0.1, 0.32, 2.4),
                                 (0.18, 0.0, 3.06), (0.0, -0.3, 3.42))]
    pts = catmull(ctrl, 3)
    nsp = (n_sp - 1) * 3                    # index where the coil ends
    rad = []
    for i in range(len(pts)):
        if i <= nsp:
            f = i / nsp
            rad.append(0.035 + 0.355 * f ** 0.62)
        else:
            f = (i - nsp) / (len(pts) - 1 - nsp)
            rad.append(lerp(0.39, 0.29, f))
    for i in range(len(pts)):              # coil sits on the ground, the rest rises from it
        pts[i].z = max(pts[i].z, rad[i] - 0.01)
    body = m.tube(pts, rad, C, sides=16)
    _recolor(body, lambda c, n: D if n.z > 0.55 and c.z < 1.0 else None)
    tan = []
    for i in range(len(pts)):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        tan.append((b - a).normalized())

    def dorsal(i):
        if i <= nsp:
            w = UP
        else:
            f = min(1.0, (i - nsp) / 8)
            w = UP.lerp(Vector((0, 1, 0.35)).normalized(), f)
        d = w - tan[i] * w.dot(tan[i])
        return d.normalized()

    # head: long horned skull with an open fanged jaw
    neck = pts[-1]
    F = Vector((0, -1, -0.12)).normalized()
    U = SIDE.cross(F).normalized() * -1
    if U.z < 0:
        U = -U
    S = F.cross(U).normalized()
    H = neck + F * 0.2 + U * 0.06
    Mh = Matrix((S, F, U)).transposed()
    hp = lambda x, y, z: H + Mh @ Vector((x, y, z))
    skull = m.sphere(H, (0.38, 0.46, 0.32), C, rot=Mh, segs=20, rings=12)
    snout = m.sphere(hp(0, 0.48, 0.0), (0.25, 0.52, 0.17), C, rot=Mh, segs=18, rings=10)
    shell = [body, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=H.copy(), head_r=0.48, s=1.0,
              foot=(cx, cy, 1.75, 1.75), waist_z=1.6, waist_c=(0, 0))
    k = min(range(nsp, len(pts)), key=lambda i: abs(pts[i].z - 1.6))
    ctx.waist_c = (pts[k].x, pts[k].y)
    # keel ridge along the snout and a nose horn
    m.tube(catmull([hp(0, 0.92, 0.12), hp(0, 0.55, 0.19), hp(0, 0.15, 0.3), hp(0, -0.2, 0.33)], 2),
           [0.04, 0.06, 0.07, 0.07, 0.07, 0.06, 0.04], D, sides=6)
    spike(m, hp(0, 0.86, 0.12), (U * 1.0 + F * 0.55).normalized(), 0.07, 0.24, "Bone", sides=5)
    # lower jaw hanging open, gum, teeth and fangs
    Mj = Matrix.Rotation(math.radians(-28), 3, S) @ Mh
    jo = hp(0, -0.02, -0.14)
    jp = lambda x, y, z: jo + Mj @ Vector((x, y, z))
    m.sphere(jp(0, 0.42, -0.05), (0.21, 0.48, 0.1), D, rot=Mj, segs=16, rings=8)
    m.sphere(hp(0, 0.38, -0.16), (0.18, 0.44, 0.12), "Maw", rot=Mh, segs=14, rings=8)
    m.sphere(jp(0, 0.38, 0.03), (0.16, 0.4, 0.06), "Gum", rot=Mj, segs=12, rings=6)
    for sx in (-1, 1):
        teeth_row(m, [hp(sx * 0.18, y, -0.12) for y in (0.3, 0.46, 0.62, 0.78)], -U, 0.1)
        teeth_row(m, [jp(sx * 0.15, y, 0.04) for y in (0.32, 0.48, 0.64)], -(Mj @ Vector((0, 0, 1))), 0.09)
        fang(m, hp(sx * 0.15, 0.86, -0.08), (-U * 1.0 + F * 0.15), 0.3, 0.055, "Bone")
        fang(m, jp(sx * 0.13, 0.78, 0.04), (Mj @ Vector((0, 0.2, 1))), 0.2, 0.045, "Bone")
        m.sphere(hp(sx * 0.1, 0.98, 0.07), 0.035, "Black", segs=8, rings=4)
    # eyes under heavy brows, swept horns, a crown of spikes and finned frills
    for sx in (-1, 1):
        P, N = surf(ctx, hp(0, 0.2, 0.06), S * sx * 0.75 + F * 0.6 + U * 0.25)
        fierce_eye(m, ctx, P, N, 0.115, sx, iris="NeonPink", style="glow", lid=D, fwd=0.5, tilt=24)
        brow = [hp(sx * 0.1, 0.42, 0.2), hp(sx * 0.22, 0.26, 0.27), hp(sx * 0.33, 0.04, 0.24)]
        m.tube(catmull(brow, 2), [0.045, 0.065, 0.075, 0.07, 0.05], D, sides=8)
        horn(m, hp(sx * 0.2, -0.16, 0.2), (-F * 1.0 + U * 0.42 + S * sx * 0.32), 1.15, 0.13, "Bone",
             curl=(U * 0.7 + F * 0.3), amount=0.45, ridges=3, ridge_color="BoneDark")
        horn(m, hp(sx * 0.3, -0.22, -0.04), (-F * 0.9 + S * sx * 0.55 - U * 0.15), 0.6, 0.075, "BoneDark",
             curl=(U), amount=0.3)
        fp = hp(sx * 0.33, -0.12, -0.1)
        _sail(m, fp, (-F + S * sx * 0.6).normalized(), (S * sx + U * 0.3).normalized(), 0.5, 0.5, "NeonPink",
              "NeonPink", n_spines=3, alpha=0.45)
        # neon cheek slashes
        neon_line(m, [hp(sx * 0.3, 0.32, -0.04), hp(sx * 0.36, 0.12, -0.02), hp(sx * 0.38, -0.08, 0.04)],
                  0.024, "NeonPink")
    for k2, (y, z) in enumerate(((0.0, 0.32), (-0.24, 0.32), (-0.46, 0.22))):
        spike(m, hp(0, y, z - 0.04), (U * 1.0 - F * 0.8).normalized(), 0.075, 0.32 - 0.05 * k2, D)
    # nebula fins along the back, belly scutes, neon lateral markings, star specks
    for i in range(nsp - 5, len(pts) - 2, 3):
        P, d = pts[i], dorsal(i)
        h = 0.62 if (i - nsp) % 2 else 0.5
        _sail(m, P + d * rad[i] * 0.72, -tan[i], d, h, 0.5, "NeonPurple", "NeonPink", n_spines=3, alpha=0.42)
    for i in range(6, nsp - 6, 3):           # the ridge carries on along the coil as dark spikes
        d = dorsal(i)
        spike(m, pts[i] + d * rad[i] * 0.7, (d - tan[i] * 0.7).normalized(), rad[i] * 0.32, rad[i] * 0.85, D)
    for i in range(nsp + 1, len(pts) - 1):
        d = dorsal(i)
        if pts[i].z - rad[i] < 0.12:
            continue
        _slab(m, pts[i] - d * rad[i] * 0.9, d.cross(tan[i]), -d, rad[i] * 0.95, 0.12, 0.06, L)
    for sx in (-1, 1):
        for j0 in range(nsp - 34, len(pts) - 4, 7):
            seg = []
            for j in range(j0, j0 + 4):
                if j < 0 or j >= len(pts):
                    continue
                side = tan[j].cross(dorsal(j)).normalized() * sx
                d = (side + dorsal(j) * 0.25).normalized()
                seg.append(pts[j] + d * (rad[j] + 0.005))
            if len(seg) >= 2:
                neon_line(m, seg, 0.028, "NeonPink")
    for i in range(6, len(pts) - 3, 5):
        side = tan[i].cross(dorsal(i)).normalized() * (1 if i % 2 else -1)
        d = (side * 0.6 + dorsal(i) * 0.8).normalized()
        m.sphere(pts[i] + d * rad[i], 0.035, "NeonWhite", segs=8, rings=4, cls="neon")
    # tail-tip fin (the Tail traits replace it)
    with body_slot(m, "tail"):
        _sail(m, pts[2] + UP * 0.07, -tan[2], UP, 0.4, 0.45, "NeonPurple", "NeonPink", n_spines=3)
    i1, i2, i3 = nsp + 4, nsp + 9, nsp + 13
    ctx.spine = [(pts[i] - dorsal(i) * 0.1, dorsal(i)) for i in (len(pts) - 6, i3, i2, i1)]
    ctx.back_l = ((cx, cy, 0.3), (-0.75, 0.7, 0.6))
    ctx.back_r = ((cx, cy, 0.3), (0.75, 0.7, 0.6))
    ctx.wings = (pts[i3], dorsal(i3))
    ctx.tail = ((cx, cy, 0.3), (0.2, 1, 0.15))
    ctx.glow_spots = [((cx, cy, 0.3), (-1, -0.3, 0.2)), ((cx, cy, 0.3), (1, -0.3, 0.2)),
                      (pts[i2], (-1, -0.4, 0)), (pts[i2], (1, -0.4, 0))]
    ctx.horn_ang = (30, 42)
    ctx.eyes3 = [(26, 0), (34, -42), (34, 42)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (10, 180)
    return ctx


# --------------------------------------------------------------------------
# Sentinel (Cosmic, power 50,000): floating armoured titan around a black-hole core
# --------------------------------------------------------------------------
def _xz_plate(m, poly, depth, color, y, rot=None, loc=(0, 0, 0), bevel=0.04, cls="paint"):
    """A plate drawn in the front (X-Z) plane: poly is (x, z), extruded `depth` along Y."""
    R = Matrix.Rotation(math.radians(90), 3, "X")
    if rot is not None:
        R = rot @ R
    return m.extrude(poly, depth, color, loc=Vector(loc) + Vector((0, y, 0)), rot=R, bevel=bevel, cls=cls)


def _yz_plate(m, poly, depth, color, x, loc=(0, 0, 0), bevel=0.04, rot=None, cls="paint"):
    """A plate drawn in the side (Y-Z) plane: poly is (y, z), extruded `depth` along X."""
    R = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))       # local X->Y, Y->Z, Z->X
    if rot is not None:
        R = rot @ R
    return m.extrude(poly, depth, color, loc=Vector(loc) + Vector((x, 0, 0)), rot=R, bevel=bevel, cls=cls)


def _orb(m, p, r, color="NeonPurple"):
    m.sphere(p, r, color, segs=12, rings=8, cls="neon")


def _gauntlet(m, sx, wrist, C, D, L, k=1.0):
    w = Vector(wrist)
    v = lambda x, y, z: w + Vector((x, y, z)) * k
    m.box(v(0, -0.04, -0.22), (0.46 * k, 0.4 * k, 0.36 * k), C, bevel=0.07)
    m.box(v(sx * 0.02, -0.06, -0.06), (0.5 * k, 0.44 * k, 0.12 * k), D, bevel=0.04)
    neon_line(m, [v(x, -0.255, -0.16) for x in (-0.17, 0.0, 0.17)], 0.024, "NeonCyan")
    for x in (-0.15, 0.0, 0.15):
        b = v(x, -0.18, -0.36)
        j1 = b + Vector((0, -0.12, -0.16)) * k
        j2 = j1 + Vector((0, 0.02, -0.2)) * k
        m.box((b + j1) / 2, (0.12 * k, 0.13 * k, 0.22 * k), D, rot=(32, 0, 0), bevel=0.03)
        m.box((j1 + j2) / 2, (0.11 * k, 0.12 * k, 0.2 * k), C, rot=(-8, 0, 0), bevel=0.03)
        claw(m, j2 + Vector((0, 0, 0.02)) * k, (0, -0.25, -1), 0.22 * k, 0.05 * k, L, bend=(0, 1, 0))
    t0 = v(-sx * 0.25, -0.12, -0.24)
    m.box(t0 + Vector((-sx * 0.04, -0.06, -0.08)) * k, (0.12 * k, 0.13 * k, 0.22 * k), D, rot=(20, sx * 30, 0),
          bevel=0.03)
    claw(m, t0 + Vector((-sx * 0.07, -0.12, -0.18)) * k, (-sx * 0.3, -0.4, -1), 0.19 * k, 0.045 * k, L,
         bend=(sx, 0, 0))


def body_sentinel(m):
    C, D, L = "Titan", "TitanDark", "TitanLight"
    core_c = Vector((0, 0.0, 2.15))
    core = m.sphere(core_c, 0.42, "VoidBlack", segs=24, rings=16)
    # chest cage: collar plate above the core, rib plates beside it, back plate, belt below
    collar = _xz_plate(m, [(-1.0, 0.16), (-0.6, 0.34), (-0.2, 0.3), (0, 0.42), (0.2, 0.3), (0.6, 0.34),
                           (1.0, 0.16), (0.82, -0.12), (0.36, -0.14), (0.0, -0.36), (-0.36, -0.14),
                           (-0.82, -0.12)], 0.62, C, 0.02, loc=(0, 0, 2.9), bevel=0.06)
    ribs = []
    for sx in (-1, 1):
        ribs.append(m.box((sx * 0.68, 0.02, 2.2), (0.2, 0.62, 0.52), C, rot=(0, sx * -12, 0), bevel=0.05))
        ribs.append(m.box((sx * 0.56, 0.04, 1.74), (0.18, 0.54, 0.3), C, rot=(0, sx * -32, 0), bevel=0.05))
    back = m.box((0, 0.5, 2.35), (1.12, 0.24, 1.05), C, bevel=0.07)
    belt = _xz_plate(m, [(-0.62, 0.12), (0.62, 0.12), (0.5, -0.1), (0.14, -0.14), (0, -0.28), (-0.14, -0.14),
                         (-0.5, -0.1)], 0.7, C, 0.1, loc=(0, 0, 1.5), bevel=0.05)
    helm = m.box((0, 0.04, 3.74), (0.58, 0.62, 0.52), C, bevel=0.08)
    shell = [core, collar, back, belt, helm] + ribs
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=Vector((0, 0.0, 3.74)), head_r=0.44, s=1.05,
              foot=(0, -0.05, 0.95, 0.8), waist_z=1.5, waist_c=(0, 0.08))
    # the black hole: photon ring, tilted accretion disc, outer halo
    m.torus(core_c, 0.45, 0.03, "NeonWhite", rot=align((0.45, -1, 0.3)), segs=32, rsegs=6, cls="neon")
    disc = Matrix.Rotation(math.radians(-14), 3, "Y") @ Matrix.Rotation(math.radians(22), 3, "X")
    m.torus(core_c, 0.62, 0.07, "NeonPurple", rot=disc, scale=(1, 1, 0.55), segs=36, rsegs=8, cls="neon")
    m.torus(core_c, 0.8, 0.16, "NeonPurple", rot=disc, scale=(1, 1, 0.12), segs=36, rsegs=8, cls="glass",
            alpha=0.45)
    m.torus(core_c, 1.0, 0.026, "NeonMagenta", rot=disc, segs=40, rsegs=5, cls="neon")
    # trims and neon seams on the chest
    _xz_plate(m, [(-0.36, -0.14), (0.0, -0.36), (0.36, -0.14), (0.3, -0.05), (0.0, -0.22), (-0.3, -0.05)],
              0.66, D, 0.02, loc=(0, 0, 2.9), bevel=0.02)
    neon_line(m, [Vector((-0.78, -0.3, 2.96)), Vector((-0.3, -0.3, 2.96)), Vector((0, -0.3, 2.8)),
                  Vector((0.3, -0.3, 2.96)), Vector((0.78, -0.3, 2.96))], 0.026, "NeonCyan")
    for sx in (-1, 1):
        neon_line(m, [Vector((sx * 0.79, -0.3, 2.35)), Vector((sx * 0.75, -0.3, 2.05))], 0.024, "NeonCyan")
    # back reactor fins
    for k, (x, h) in enumerate(((-0.34, 0.75), (0.0, 1.0), (0.34, 0.75))):
        _yz_plate(m, [(-0.2, 0.0), (0.22, 0.0), (0.4, h * 0.7), (0.3, h), (0.0, h * 0.45)], 0.1, D, x,
                  loc=(0, 0.55, 2.7), bevel=0.03, rot=Matrix.Rotation(math.radians(-x * 30), 3, "Y"))
    # floating helm with one glowing visor, an angry brow, cheek guards, a crest and swept blades
    hz = 0.08
    _yz_plate(m, [(-0.36, -0.28), (0.3, -0.28), (0.36, 0.1), (0.2, 0.28), (-0.2, 0.28), (-0.42, 0.06)], 0.64,
              D, 0.0, loc=(0, -0.02, 3.62 + hz), bevel=0.05)
    _xz_plate(m, [(-0.34, 0.14), (0.0, 0.02), (0.34, 0.14), (0.3, -0.24), (0.12, -0.32), (-0.12, -0.32),
                  (-0.3, -0.24)], 0.14, C, -0.34, loc=(0, 0, 3.64 + hz), bevel=0.04)
    _xz_plate(m, [(-0.3, 0.1), (0.0, -0.02), (0.3, 0.1), (0.28, 0.04), (0.0, -0.08), (-0.28, 0.04)], 0.1,
              "NeonCyan", -0.42, loc=(0, 0, 3.7 + hz), bevel=0.0, cls="neon")
    for sx in (-1, 1):
        m.box((sx * 0.17, -0.42, 3.84 + hz), (0.3, 0.12, 0.08), D, rot=(0, sx * -20, 0), bevel=0.025)
        m.box((sx * 0.32, -0.2, 3.46 + hz), (0.09, 0.34, 0.3), L, rot=(-22, 0, sx * -12), bevel=0.03)
        spike(m, (sx * 0.33, -0.36, 3.34 + hz), (sx * 0.2, -0.5, -1), 0.05, 0.2, L, sides=4)
    _yz_plate(m, [(-0.42, 0.0), (0.3, 0.0), (0.12, 0.22), (-0.3, 0.42), (-0.5, 0.36)], 0.1, L, 0.0,
              loc=(0, 0.1, 3.88 + hz), bevel=0.03)
    for sx in (-1, 1):
        horn(m, (sx * 0.28, 0.1, 3.84 + hz), (sx * 0.45, 0.7, 0.55), 0.62, 0.08, L, curl=(0, 0.3, 1), amount=0.3,
             sides=6)
    _orb(m, (0, 0.04, 3.34), 0.12)
    # shoulders: stacked pauldrons with spikes and neon rims
    for sx in (-1, 1):
        f = lambda x, y, z: Vector((sx * x, y, z))
        m.box(f(1.12, 0.0, 3.02), (0.7, 0.74, 0.26), C, rot=(0, sx * 24, 0), bevel=0.08)
        m.box(f(1.24, 0.0, 2.8), (0.56, 0.68, 0.2), D, rot=(0, sx * 38, 0), bevel=0.06)
        neon_line(m, [f(0.84, -0.39, 3.18), f(1.2, -0.39, 3.02), f(1.42, -0.39, 2.84)], 0.024, "NeonCyan")
        spike(m, f(1.08, 0.0, 3.14), (sx * 0.35, 0.1, 1), 0.11, 0.48, L, sides=4)
        spike(m, f(1.34, 0.0, 2.98), (sx * 0.8, 0.1, 0.6), 0.08, 0.32, L, sides=4)
        _orb(m, f(1.04, 0.02, 2.72), 0.11)
        # floating arm: upper arm, elbow orb, gauntlet forearm, wrist orb, big clawed hand
        m.box(f(1.24, 0.02, 2.4), (0.34, 0.36, 0.46), D, rot=(0, sx * 12, 0), bevel=0.06)
        _orb(m, f(1.34, -0.02, 2.07), 0.11)
        m.box(f(1.44, -0.1, 1.7), (0.46, 0.5, 0.52), C, rot=(-10, sx * 8, 0), bevel=0.08)
        m.box(f(1.44, -0.1, 1.92), (0.5, 0.54, 0.11), D, rot=(0, sx * 8, 0), bevel=0.03)
        spike(m, f(1.66, -0.08, 1.76), (sx, 0.2, 0.3), 0.08, 0.34, L, sides=4)
        spike(m, f(1.66, -0.08, 1.56), (sx, 0.2, 0.05), 0.07, 0.28, L, sides=4)
        _orb(m, f(1.5, -0.2, 1.36), 0.1)
        _gauntlet(m, sx, f(1.52, -0.22, 1.3), C, D, L, k=1.38)
        # floating leg: hip orb, thigh, knee orb + guard, greave, hovering boot with a thruster
        _orb(m, f(0.44, 0.06, 1.36), 0.11)
        m.box(f(0.48, 0.04, 1.08), (0.44, 0.5, 0.4), D, rot=(0, sx * -6, 0), bevel=0.07)
        _orb(m, f(0.52, 0.0, 0.81), 0.1)
        m.box(f(0.52, -0.12, 0.84), (0.28, 0.12, 0.24), L, rot=(20, 0, 0), bevel=0.04)
        spike(m, f(0.52, -0.18, 0.9), (0, -1, 0.45), 0.07, 0.26, L, sides=4)
        m.box(f(0.54, 0.0, 0.54), (0.42, 0.48, 0.38), C, bevel=0.07)
        m.box(f(0.56, -0.1, 0.27), (0.48, 0.76, 0.18), C, bevel=0.06)
        m.box(f(0.56, -0.5, 0.25), (0.36, 0.18, 0.12), L, rot=(-15, 0, 0), bevel=0.03)
        neon_line(m, [f(0.33, -0.48, 0.3), f(0.79, -0.48, 0.3)], 0.022, "NeonCyan")
        m.sphere(f(0.56, -0.08, 0.15), (0.2, 0.28, 0.035), "NeonPurple", segs=12, rings=4, cls="neon")
    ctx.spine = [((0, 0.4, z), (0, 1, 0.15)) for z in (2.85, 2.6, 2.35, 2.1)]
    ctx.back_l = ((0, 0.4, 2.4), (-0.7, 1, 0.3))
    ctx.back_r = ((0, 0.4, 2.4), (0.7, 1, 0.3))
    ctx.wings = ((0, 0.4, 2.55), (0, 1, 0.1))
    ctx.tail = ((0, 0.2, 1.5), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0, 2.2), (-1, -0.2, 0.0)), ((0, 0, 2.2), (1, -0.2, 0.0)),
                      ((0, 0.3, 2.4), (-0.6, 1, 0.0)), ((0, 0.3, 2.4), (0.6, 1, 0.0))]
    ctx.horn_ang = (40, 50)
    ctx.eyes3 = [(40, 0), (48, -40), (48, 40)]
    ctx.antenna_ang = (20, 0)
    ctx.hat_ang = (8, 180)
    ctx.cosmic_side = 1
    return ctx


# --------------------------------------------------------------------------
# Ouroboros (Eternal, power 90,000): golden horned serpent biting its tail, an upright living ring
# --------------------------------------------------------------------------
_RUNES = [
    [[(0, -1), (0, 1)], [(0, 0.25), (0.6, 0.8)], [(0, -0.3), (0.6, 0.25)]],
    [[(-0.65, -0.7), (0, 0.75), (0.65, -0.7), (-0.65, -0.7)], [(0, -0.25), (0, 0.15)]],
    [[(-0.55, 0.85), (0.55, 0.85), (-0.55, -0.85), (0.55, -0.85)]],
    [[(0, 1), (0.6, 0), (0, -1), (-0.6, 0), (0, 1)], [(-0.6, 0), (0.6, 0)]],
    [[(0, -1), (0, 1)], [(-0.65, 0.35), (0, 1), (0.65, 0.35)]],
    [[(0, -1), (0, 1)], [(-0.65, 1), (0, 0.25), (0.65, 1)], [(-0.4, -1), (0.4, -1)]],
]


def body_ouroboros(m):
    C, D, L = "Aurum", "AurumDark", "AurumLight"
    Rr = 1.58
    a_head, a_tail = -32.0, -374.0

    def rad_at(a):
        s_ = (a_head - 8 - a) / (a_head - 8 - a_tail)
        s_ = min(1.0, max(0.0, s_))
        return 0.46 * (1 - 0.7 * max(0.0, (s_ - 0.22) / 0.78) ** 1.35)

    def bump(a):
        return 0.24 * smoothstep((a - (a_head - 46)) / 38.0)

    Oz = Rr + rad_at(-180) - 0.01
    O = Vector((0, 0, Oz))

    def radial(a):
        return Vector((math.sin(math.radians(a)), 0, math.cos(math.radians(a))))

    def ring_p(a):
        return O + radial(a) * (Rr + bump(a))

    angs = [lerp(a_tail, a_head - 8, k / 62) for k in range(63)]
    pts = [ring_p(a) for a in angs]
    rads = [rad_at(a) for a in angs]
    rads[0] = 0.0
    body = m.tube(pts, rads, C, sides=18)
    # pale belly strip on the inner edge, a row of dark diamond scales between the runes on both faces
    bp = [p_ - (p_ - O).normalized() * r * 0.8 for p_, r in zip(pts, rads)]
    m.tube(bp[3:-2], [r * 0.55 for r in rads[3:-2]], L, sides=8, sx=0.95, sy=0.4)
    sp = [p_ - (p_ - O).normalized() * (r * 1.02) for p_, r in zip(pts, rads)]
    m.tube(sp[4:-4], 0.028, "NeonGold", sides=5, cls="neon")
    for j in range(int(a_tail) + 53, int(a_head) - 30, 26):
        a = float(j)
        r = rad_at(a)
        T = Vector((math.cos(math.radians(a)), 0, -math.sin(math.radians(a))))
        for face in (-1, 1):
            Nf = Vector((0, face, 0))
            M = Matrix((radial(a), T, Nf)).transposed()
            m.sphere(ring_p(a) + Nf * (r - 0.03), (r * 0.5, 0.17, 0.07), D, rot=M, segs=4, rings=4)
    # head in profile along the ring, offset outward so the tail runs through its open jaws
    k = 1.2
    F = Vector((math.cos(math.radians(a_head)), 0, -math.sin(math.radians(a_head))))
    U = radial(a_head)
    S = F.cross(U).normalized()
    H = O + U * (Rr + 0.3) + F * 0.0
    Mh = Matrix((S, F, U)).transposed()
    hp = lambda x, y, z: H + Mh @ (Vector((x, y, z)) * k)
    skull = m.sphere(H, (0.42 * k, 0.5 * k, 0.36 * k), C, rot=Mh, segs=18, rings=10)
    snout = m.sphere(hp(0, 0.5, 0.02), (0.28 * k, 0.52 * k, 0.19 * k), C, rot=Mh, segs=16, rings=8)
    shell = [body, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=H.copy(), head_r=0.58, s=1.0,
              foot=(0, 0, 0.8, 0.55), waist_z=0.42, waist_c=(0, 0))
    # snout ridge, nostrils, lower jaw clamped around the tail, fangs biting in
    m.tube(catmull([hp(0, 0.95, 0.14), hp(0, 0.55, 0.22), hp(0, 0.1, 0.34), hp(0, -0.3, 0.36)], 2),
           [x * k for x in (0.04, 0.06, 0.07, 0.08, 0.08, 0.07, 0.05)], D, sides=6)
    Mj = Matrix.Rotation(math.radians(-24), 3, S) @ Mh
    jo = hp(0, -0.06, -0.2)
    jp = lambda x, y, z: jo + Mj @ (Vector((x, y, z)) * k)
    m.sphere(jp(0, 0.44, -0.1), (0.24 * k, 0.5 * k, 0.12 * k), D, rot=Mj, segs=16, rings=8)
    m.sphere(hp(0, 0.3, -0.2), (0.2 * k, 0.36 * k, 0.1 * k), "Maw", rot=Mh, segs=12, rings=6)
    for sx in (-1, 1):
        m.sphere(hp(sx * 0.1, 1.0, 0.08), 0.04, "Black", segs=8, rings=4)
        fang(m, hp(sx * 0.17, 0.72, -0.12), (-U), 0.34, 0.06, "Bone")
        fang(m, hp(sx * 0.2, 0.42, -0.14), (-U), 0.22, 0.045, "Bone")
        fang(m, jp(sx * 0.16, 0.74, 0.0), (Mj @ Vector((0, 0.1, 1))), 0.26, 0.05, "Bone")
        teeth_row(m, [hp(sx * 0.21, y, -0.13) for y in (0.2, 0.32, 0.56, 0.86)], -U, 0.09)
    # eyes, heavy brows, swept obsidian horns, cheek spikes
    for sx in (-1, 1):
        P, N = surf(ctx, hp(0, 0.12, 0.1), S * sx + F * 0.35 + U * 0.3)
        fierce_eye(m, ctx, P, N, 0.16, sx, iris="NeonRed", style="glow", lid=D, fwd=0.0, tilt=0)
        m.tube(catmull([hp(sx * 0.16, 0.42, 0.2), hp(sx * 0.3, 0.22, 0.27), hp(sx * 0.38, -0.02, 0.24)], 2),
               [x * k for x in (0.05, 0.07, 0.08, 0.075, 0.05)], D, sides=8)
        horn(m, hp(sx * 0.22, -0.16, 0.26), (-F * 0.3 + U * 1.0 + S * sx * 0.3), 1.05, 0.15, "Obsidian",
             curl=(-F), amount=0.45, ridges=2, ridge_color=L, sides=8)
        horn(m, hp(sx * 0.34, -0.3, -0.02), (-F * 1.0 + S * sx * 0.45 + U * 0.3), 0.55, 0.09, "Obsidian",
             curl=(U), amount=0.3, sides=8)
        for j, (y, z) in enumerate(((0.05, -0.12), (-0.2, -0.16))):
            spike(m, hp(sx * 0.36, y, z), (S * sx * 0.7 - F * 0.7 - U * 0.2), 0.06, 0.26 - 0.04 * j, D, sides=4)
    for j, (y, z) in enumerate(((-0.1, 0.36), (-0.36, 0.3))):
        spike(m, hp(0, y, z - 0.04), (U - F * 0.6).normalized(), 0.09, 0.4 - 0.06 * j, D)
    for j, a in enumerate((a_head - 30, a_head - 44, a_head - 58)):
        Rd = radial(a)
        T = Vector((math.cos(math.radians(a)), 0, -math.sin(math.radians(a))))
        for sx in (-1, 1):
            spike(m, ring_p(a) + Rd * rad_at(a) * 0.6 + S * sx * rad_at(a) * 0.55,
                  (Rd * 0.8 - T * 0.6 + S * sx * 0.45).normalized(), 0.07, 0.36 - 0.06 * j, D, sides=4)
    # dorsal scutes and spikes on the outer edge, ventral bands on the inner edge
    for j in range(int(a_tail) + 22, int(a_head) - 44, 10):
        a = float(j)
        r = rad_at(a)
        Pc = ring_p(a)
        Rd = radial(a)
        T = Vector((math.cos(math.radians(a)), 0, -math.sin(math.radians(a))))
        if abs(a + 180) > 16:
            _slab(m, Pc + Rd * r * 0.92, T, Rd, 0.13, r * 0.6, 0.07, D)
        if (j - int(a_tail)) % 20 == 2 and abs(a + 180) > 40:
            spike(m, Pc + Rd * r * 0.95, (Rd - T * 0.3).normalized(), r * 0.28, r * 1.0, L, sides=5)
    # glowing runes on the front and back faces
    ri = 0
    for j in range(int(a_tail) + 40, int(a_head) - 30, 26):
        g = _RUNES[ri % len(_RUNES)]
        ri += 1
        for face in (-1, 1):
            for stroke in g:
                spts = []
                for gu, gv in stroke:
                    a = j + math.degrees(gu * 0.17 / Rr) * (-face)
                    r = rad_at(a)
                    phi = gv * 0.56
                    Pc = ring_p(a)
                    q = Pc + (Vector((0, face, 0)) * math.cos(phi) + radial(a) * math.sin(phi)) * (r * 1.0 + 0.02)
                    spts.append(q)
                if len(spts) == 2:
                    spts = [spts[0], spts[0].lerp(spts[1], 0.5), spts[1]]
                m.tube(spts, 0.03, "NeonGold", sides=5, cls="neon")
    # the eternal orb in the middle of the ring
    m.sphere(O, 0.3, "NeonGold", segs=16, rings=10, cls="neon")
    m.sphere(O, 0.44, L, segs=16, rings=10, cls="glass", alpha=0.4)
    m.torus(O, 0.62, 0.03, "NeonGold", rot=(70, 20, 0), segs=28, rsegs=5, cls="neon")
    m.torus(O, 0.62, 0.03, "NeonGold", rot=(70, -50, 0), segs=28, rsegs=5, cls="neon")
    back = lambda a: (ring_p(a) - Vector((0, 0.3, 0)), Vector((0, 1, 0.25)))
    ctx.spine = [(O, radial(a) + Vector((0, 0.08, 0))) for a in (20, 50, 80, 110)]
    ctx.back_l = back(-118)
    ctx.back_r = back(118)
    ctx.wings = back(0)
    ctx.tail = back(150)
    ctx.glow_spots = [(ring_p(a), Vector((0, -1, 0.1))) for a in (-95, 95, -150, 150)]
    ctx.horn_ang = (30, 50)
    ctx.eyes3 = [(30, 0), (40, -40), (40, 40)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (10, 180)
    return ctx


# --------------------------------------------------------------------------
# Glitch (Glitched, power 250,000; shown as ?@$73.gndkx!): a corrupted voxel beast
# --------------------------------------------------------------------------
_GV = 0.16                                   # voxel size
_GS = 1.1                                    # shape scale


def _seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / max(1e-9, ab.dot(ab))))
    return (p - (a + ab * t)).length


def _glitch_shape():
    """The beast as primitives: (tag, test(p) -> bool). First match wins."""
    prims = []
    S = _GS
    V = lambda p: Vector(p) * S

    def ell(tag, c, r):
        c, r = V(c), V(r)
        prims.append((tag, lambda p: ((p.x - c.x) / r.x) ** 2 + ((p.y - c.y) / r.y) ** 2 + ((p.z - c.z) / r.z) ** 2 <= 1))

    def cap(tag, a, b, r):
        a, b, r = V(a), V(b), r * S
        prims.append((tag, lambda p: _seg_dist(p, a, b) <= r))

    def box(tag, c, h):
        c, h = V(c), V(h)
        prims.append((tag, lambda p: abs(p.x - c.x) <= h.x and abs(p.y - c.y) <= h.y and abs(p.z - c.z) <= h.z))

    box("head", (0, -1.38, 2.64), (0.33, 0.3, 0.25))
    box("head", (0, -1.92, 2.62), (0.21, 0.26, 0.13))
    box("jaw", (0, -1.7, 2.17), (0.19, 0.32, 0.08))
    box("head", (0, -1.16, 2.3), (0.27, 0.18, 0.14))
    for sx in (-1, 1):
        cap("ear", (sx * 0.2, -1.22, 2.86), (sx * 0.44, -0.86, 3.3), 0.1)
    cap("neck", (0, -0.7, 2.26), (0, -1.16, 2.46), 0.34)
    ell("torso", (0, -0.35, 2.36), (0.5, 0.5, 0.4))
    ell("torso", (0, -0.45, 1.92), (0.54, 0.62, 0.6))
    cap("torso", (0, -0.1, 1.94), (0, 0.6, 1.96), 0.38)
    ell("torso", (0, 0.8, 1.96), (0.46, 0.44, 0.46))
    for sx in (-1, 1):
        box("paw", (sx * 0.42, -0.84, 0.08), (0.15, 0.22, 0.08))
        box("paw", (sx * 0.42, 0.96, 0.08), (0.15, 0.2, 0.08))
        cap("leg", (sx * 0.36, -0.5, 1.66), (sx * 0.42, -0.62, 0.96), 0.2)
        cap("leg", (sx * 0.42, -0.62, 0.96), (sx * 0.42, -0.72, 0.14), 0.14)
        cap("leg", (sx * 0.38, 0.82, 1.68), (sx * 0.42, 1.24, 1.05), 0.21)
        cap("leg", (sx * 0.42, 1.24, 1.05), (sx * 0.42, 1.02, 0.46), 0.14)
        cap("leg", (sx * 0.42, 1.02, 0.46), (sx * 0.42, 1.0, 0.12), 0.13)
    return prims


def body_glitch(m):
    C, G = "Glitch", "GlitchGrey"
    v, S = _GV, _GS
    I, J, K = range(-7, 8), range(-16, 13), range(0, 27)
    prims = _glitch_shape()
    grid = {}
    for k in K:
        for i in I:
            for j in J:
                p = Vector((i * v, j * v, (k + 0.5) * v))
                for tag, test in prims:
                    if test(p):
                        grid[(i, j, k)] = tag
                        break
    # sideways-shifted bands (scanline tears)
    shift = {4: -0.09, 10: 0.13, 11: 0.13, 16: -0.1, 18: 0.12}

    def color(i, j, k, tag):
        if tag in ("paw", "jaw"):
            return G
        if tag == "leg" and k < 6:
            return G
        if tag in ("torso", "neck", "leg") and k % 3 == 2:
            return G
        return C

    shell_tags = ("head", "jaw", "neck", "torso")
    boxes = []                                # (center, size, color, tag, k)
    for k in K:
        for i in I:
            run = None
            for j in list(J) + [J[-1] + 1]:
                tag = grid.get((i, j, k))
                key = (color(i, j, k, tag), tag) if tag else None
                if run and key == run[2]:
                    run[1] = j
                    continue
                if run:
                    j0, j1, (col, tg) = run
                    c = Vector((i * v + shift.get(k, 0.0), (j0 + j1) * v / 2, (k + 0.5) * v))
                    boxes.append((c, Vector((v, (j1 - j0 + 1) * v, v)), col, tg, k, i, j0, j1))
                run = [j, j, key] if key else None
    shell = []
    for c, sz, col, tg, k, i, j0, j1 in boxes:
        ob = m.box(c, sz, col, bevel=0.0)
        if tg in shell_tags:
            shell.append(ob)
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=C, light=G,
              head_c=Vector((0, -1.45, 2.85)), head_r=0.55, s=1.0, foot=(0, 0.1, 1.05, 1.65), waist_z=2.1,
              waist_c=(0, 0.2))
    # neon caps on the torn edge of every shifted band (red-blue split)
    for c, sz, col, tg, k, i, j0, j1 in boxes:
        dx = shift.get(k, 0.0)
        side = 1 if dx > 0 else -1
        if dx and all((i + side, j, k) not in grid for j in range(j0, j1 + 1)):
            m.box(c + Vector((side * (v / 2 + 0.012), 0, 0)), (0.025, sz.y, v), "NeonMagenta" if dx > 0 else "NeonCyan",
                  bevel=0.0, cls="neon")
    # glowing scanline between two slices of the torso
    k = 13
    for i in I:
        js = [j for j in J if grid.get((i, j, k)) == "torso" and grid.get((i, j, k + 1)) == "torso"]
        if js:
            m.box((i * v, (min(js) + max(js)) * v / 2, (k + 1) * v), (v * 1.02, (max(js) - min(js) + 1) * v + 0.02, 0.035),
                  "NeonCyan", bevel=0.0, cls="neon")
    # RGB ghosts: cyan copy of the upper head and left foreleg, magenta copy of the jaw, snout and right foreleg
    for c, sz, col, tg, k, i, j0, j1 in boxes:
        g = None
        if tg in ("ear",) or (tg == "head" and k >= 18) or (tg == "leg" and i < 0 and j1 < 0 and 6 <= k <= 9):
            g = ("NeonCyan", Vector((-0.12, 0.03, 0.0)))
        elif tg == "jaw" or (tg == "head" and k <= 17 and j1 < -9) or (tg in ("leg", "paw") and i > 0 and j1 < 0 and k <= 5):
            g = ("NeonMagenta", Vector((0.12, 0.03, 0.0)))
        if g:
            m.box(c + g[1], (sz.x, sz.y - 0.02, sz.z - 0.02), g[0], bevel=0.0, cls="neon")
    # face: pixel eyes slanting down to the snout, brow blocks, jagged teeth
    def face_y(i, k):
        js = [j for j in J if (i, j, k) in grid]
        return min(js) * v - v / 2 if js else -1.7

    ke = 18
    dx = shift.get(ke, 0.0)
    for sx in (-1, 1):
        y = face_y(sx, ke)
        ze = (ke + 0.5) * v
        for ex, ez in ((0.1, -0.04), (0.2, 0.0), (0.29, 0.045)):
            m.box((sx * ex + dx, y - 0.015, ze + ez), (0.09, 0.04, 0.06), "NeonWhite", bevel=0.0, cls="neon")
        m.box((sx * 0.2 + dx, y - 0.03, ze + 0.13), (0.32, 0.07, 0.06), G, rot=(0, sx * 16, 0), bevel=0.0)
    kt = int(2.47 * S / v)                  # the upper jaw's bottom layer
    yt = face_y(0, kt)
    zt = kt * v
    for t, x in enumerate((-0.16, -0.08, 0.0, 0.08, 0.16)):
        m.box((x, yt + 0.06, zt - 0.07 - 0.04 * (t % 2)), (0.05, 0.05, 0.14 + 0.08 * (t % 2)), "Bone", bevel=0.0)
    kj = int(2.17 * S / v)
    yj = face_y(0, kj)
    for t, x in enumerate((-0.12, -0.04, 0.04, 0.12)):
        m.box((x, yj + 0.07, (kj + 1) * v + 0.05 + 0.03 * (t % 2)), (0.05, 0.05, 0.1 + 0.06 * (t % 2)), "Bone",
              bevel=0.0)
    m.box((0, yt + 0.4, (zt + (kj + 1) * v) / 2), (0.34, 0.34, zt - (kj + 1) * v + 0.02), "Maw", bevel=0.0)
    for sx in (-1, 1):
        for y in (-0.84 * S, 0.96 * S):
            for t in (-1, 0, 1):
                m.box((sx * 0.42 * S + t * 0.1, y - 0.28, 0.05), (0.05, 0.12, 0.06), "Bone", bevel=0.0)
    # the missing-texture patch on the right flank (checker of Glitch and NeonMagenta)
    kz, jy = [12, 13, 14, 15], [0, 1, 2, 3]
    xs = [i * v + v / 2 + shift.get(k, 0.0) for (i, j, k) in grid if k in kz and j in jy and i > 0]
    xp = max(xs) + 0.02
    n, q = 6, 4 * v / 6
    y0, z0 = -0.5 * v, 12 * v
    for a_ in range(n):
        for b_ in range(n):
            mag = (a_ + b_) % 2 == 1
            m.box((xp, y0 + (a_ + 0.5) * q, z0 + (b_ + 0.5) * q), (0.04, q, q), "NeonMagenta" if mag else C,
                  bevel=0.0, cls="neon" if mag else "paint")
    m.box((xp - 0.006, y0 + 2 * v, z0 + 2 * v), (0.03, 4 * v + 0.07, 4 * v + 0.07), G, bevel=0.0)
    # back spikes: stepped voxel stacks
    for n_, (y, z0, h) in enumerate(((-0.62, 2.86, 5), (-0.28, 2.84, 5), (0.08, 2.6, 4), (0.44, 2.6, 4), (0.78, 2.62, 3))):
        for q in range(h):
            s_ = v * (0.95 - 0.16 * q)
            m.box((0, y * S + q * 0.07, z0 * S + q * v * 0.8 - 0.1), (s_, s_, v * 0.8), C if q < h - 1 else G, bevel=0.0)
    # tail: a chain of cubes that comes apart (the Tail traits replace it)
    with body_slot(m, "tail"):
        for q, (y, z, sz) in enumerate(((1.3, 2.12, 0.22), (1.48, 2.26, 0.2), (1.64, 2.44, 0.18), (1.78, 2.66, 0.15),
                                        (1.92, 2.92, 0.13), (2.08, 3.2, 0.11), (2.24, 3.5, 0.09))):
            m.box((0.03 * (q % 2), y + 0.03 * max(0, q - 3), z + 0.04 * max(0, q - 3)), (sz, sz, sz),
                  C if q % 3 else G, rot=(0, 0, 9 * max(0, q - 3)), bevel=0.0)
        m.box((0.02, 1.9, 2.7), (0.15, 0.13, 0.13), "NeonCyan", bevel=0.0, cls="neon")
        m.box((0.14, 2.2, 3.75), (0.07, 0.07, 0.07), "NeonMagenta", rot=(20, 10, 30), bevel=0.0, cls="neon")
    # broken cubes streaming off the hips and the back
    for p_, sz, col, r_ in (((0.66, 0.78, 2.7), 0.16, C, (12, 20, 8)), ((0.9, 1.0, 3.05), 0.11, "NeonCyan", (30, 10, 45)),
                            ((-0.64, 0.6, 2.8), 0.13, G, (8, 30, 15)), ((-0.86, 0.9, 3.2), 0.09, "NeonMagenta", (40, 20, 10)),
                            ((1.0, 1.3, 3.35), 0.08, C, (25, 45, 0)), ((0.74, -0.24, 3.2), 0.1, G, (15, 0, 30)),
                            ((-0.8, -0.66, 3.3), 0.08, "NeonCyan", (0, 35, 20)), ((0.62, 1.55, 1.3), 0.12, C, (10, 15, 25))):
        m.box(p_, (sz, sz, sz), col, rot=r_, bevel=0.0, cls="neon" if col.startswith("Neon") else "paint")
    for p_ in ((1.08, 0.5, 2.15), (-1.06, 0.2, 2.45)):         # broken cubes: a cube with a corner missing
        q = Vector(p_)
        for o in ((0, 0, 0), (0.08, 0, 0), (0, 0.08, 0), (0, 0, 0.08)):
            m.box(q + Vector(o), (0.08, 0.08, 0.08), C, bevel=0.0)
    ctx.spine = [((0, y, 2.2), (0, 0.15, 1)) for y in (-0.5, -0.1, 0.3, 0.7)]
    ctx.back_l = ((0, 0.3, 2.1), (-0.85, 0.3, 0.6))
    ctx.back_r = ((0, 0.3, 2.1), (0.85, 0.3, 0.6))
    ctx.wings = ((0, -0.3, 2.3), (0, 0.3, 1))
    ctx.tail = ((0, 1.1, 2.15), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.4, 2.1), (-1, 0, -0.1)), ((0, -0.4, 2.1), (1, 0, -0.1)),
                      ((0, 0.6, 2.1), (-1, 0, 0.2)), ((0, 0.6, 2.1), (1, 0, 0.2))]
    ctx.horn_ang = (30, 50)
    ctx.eyes3 = [(20, 0), (32, -45), (32, 45)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (8, 180)
    return ctx


BODIES = dict(Moonmoth=body_moonmoth, Starwhale=body_starwhale, Leviathan=body_leviathan,
              Sentinel=body_sentinel, Ouroboros=body_ouroboros, Glitch=body_glitch)
BODY_DESC = dict(
    Moonmoth="Celestial, power 14,000 - furry lunar moth with huge night wings, neon crescent moons, "
             "feathery antennae and glowing compound eyes",
    Starwhale="Celestial, power 20,000 - floating whale with neon constellations, a crystal horn, "
              "stern toothy jaw and a stardust trail to the ground",
    Leviathan="Cosmic, power 35,000 - coiled cosmic sea-serpent rearing up, horned fanged head, "
              "nebula fins, neon pink markings and star specks",
    Sentinel="Cosmic, power 50,000 - floating armoured titan around a black-hole core, one cyan visor, "
             "big clawed gauntlets and hovering legs",
    Ouroboros="Eternal, power 90,000 - golden horned serpent biting its own tail, an upright living ring of "
              "scutes and glowing runes around a floating sun orb",
    Glitch="Glitched (?@$73.gndkx!), power 250,000 - corrupted voxel beast of shifted slices, cyan/magenta "
           "RGB ghosts, a missing-texture patch and broken cubes coming off it",
)
