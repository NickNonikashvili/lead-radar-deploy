"""
v0.3 bodies, tiers Legendary + Mythic:
    Legendary  Kraken, Griffin, Hydra
    Mythic     Kitsune, Unicorn, Dragon

Cool-creature style: see bodies_tier_a.py and the v0.3 section of mutant_base.py.
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, smoothstep, circle_poly, star_poly
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, head_dir, decal,
                          tangent_frame, clamp_z, body_slot)


# --------------------------------------------------------------------------
# local helpers
# --------------------------------------------------------------------------
def _frame(x_dir, y_hint):
    """Rotation whose local X = x_dir and local Y as close to y_hint as possible (Z = X x Y)."""
    X = Vector(x_dir).normalized()
    Y = Vector(y_hint)
    Y = (Y - X * Y.dot(X)).normalized()
    Z = X.cross(Y)
    return Matrix((X, Y, Z)).transposed()


def _sub_ctx(m, ctx, objs):
    """Copy of ctx whose bvh only sees objs (to place features on one of several heads)."""
    c = Ctx(ctx)
    c["bvh"] = m.bvh(objs)
    return c


def _rot2(poly, ang, ox=0.0, oy=0.0):
    a = math.radians(ang)
    c, s = math.cos(a), math.sin(a)
    return [(ox + x * c - y * s, oy + x * s + y * c) for x, y in poly]


def _blade_poly(L, w):
    """Pointed feather / blade along +x."""
    return [(0.0, -w * 0.42), (L * 0.55, -w * 0.5), (L * 0.88, -w * 0.22), (L, 0.0), (L * 0.7, w * 0.4),
            (L * 0.3, w * 0.5), (0.0, w * 0.4)]


def _scimitar_poly(L, w, curve=0.3):
    """Curved sword-like blade along +x, bending toward +y."""
    pts_top, pts_bot = [], []
    n = 5
    for i in range(n + 1):
        t = i / n
        x = L * t
        c = curve * L * t * t
        hw = w * (1 - t) ** 0.8 * (0.6 + 0.4 * math.sin(math.pi * min(1.0, t * 1.4)))
        pts_top.append((x, c + hw * 0.5))
        pts_bot.append((x, c - hw * 0.5))
    return pts_bot + list(reversed(pts_top[:-1]))


def _ear(m, base, sx, color, inner, h=0.5, w=0.17, lean_out=0.35, lean_back=0.3, turn=25.0, depth=0.08):
    """Tall sharp ear with its opening facing forward (turned out by `turn` degrees)."""
    up = (UP + SIDE * (sx * lean_out) + Vector((0, lean_back, 0))).normalized()
    a = math.radians(sx * turn)
    f = Vector((math.sin(a), -math.cos(a), 0.0))
    f = (f - up * f.dot(up)).normalized()
    side = up.cross(f).normalized()
    M = Matrix((side, up, f)).transposed()
    tri = [(-w, 0.0), (w, 0.0), (w * 0.35, h * 0.55), (w * 0.05, h)]
    m.extrude(tri, depth, color, loc=base, rot=M, bevel=0.02)
    m.extrude([(x * 0.6, y * 0.72 + h * 0.08) for x, y in tri], depth * 0.4, inner, loc=Vector(base) + f * depth * 0.45,
              rot=M)


def _flatten(ob, axis, value, side):
    """Push the vertices beyond a plane onto it (side +1: those above value, -1: below)."""
    for v in ob.data.vertices:
        if side > 0 and v.co[axis] > value:
            v.co[axis] = value
        elif side < 0 and v.co[axis] < value:
            v.co[axis] = value


def _spirit_flame(m, base, d, s, color="NeonCyan", bend=None, segs=10):
    """Teardrop flame tongue rising along d, its tip licking toward `bend`."""
    d = Vector(d).normalized()
    base = Vector(base)
    prof = [(0.0, -0.02 * s), (0.22 * s, 0.02 * s), (0.33 * s, 0.13 * s), (0.35 * s, 0.27 * s), (0.29 * s, 0.44 * s),
            (0.19 * s, 0.62 * s), (0.1 * s, 0.8 * s), (0.03 * s, 0.95 * s), (0.0, 1.0 * s)]
    ob = m.lathe(prof, color, loc=base, rot=align(d), segs=segs, cls="neon")
    if bend is not None:
        b = Vector(bend)
        for v in ob.data.vertices:
            h = max(0.0, (v.co - base).dot(d) / s)
            v.co += b * (s * 0.6 * h * h)
    return ob


def _flame_cluster(m, base, d, s, color="NeonCyan", lick=None):
    """Three flame tongues: a big one and two smaller ones licking outward."""
    d = Vector(d).normalized()
    t1, t2 = tangent_frame(d)
    lk = Vector(lick) if lick is not None else t1 * 0.4
    _spirit_flame(m, base, d, s, color, bend=lk)
    _spirit_flame(m, Vector(base) + t1 * 0.2 * s - d * 0.04 * s, (d + t1 * 0.5 + t2 * 0.1).normalized(), s * 0.66,
                  color, bend=-t1 * 0.7, segs=8)
    _spirit_flame(m, Vector(base) - t1 * 0.2 * s + t2 * 0.06 * s, (d - t1 * 0.5 + t2 * 0.15).normalized(), s * 0.56,
                  color, bend=t1 * 0.7, segs=8)


def _leg(m, hip, knee, foot, r, color, toes=3, toe_len=0.22, claw_color="Claw", toe_dir=None, sides=8):
    """Lighter copy of mutant_base.leg (fewer triangles) for the many-limbed bodies."""
    hip, knee, foot = Vector(hip), Vector(knee), Vector(foot)
    th = catmull([hip, (hip + knee) / 2 + (knee - hip).normalized() * 0.02, knee], 2)
    m.tube(th, taper(len(th), r, r * 0.72), color, sides=sides)
    m.tube([knee, (knee + foot) / 2, foot + Vector((0, 0, r * 0.35))], taper(3, r * 0.72, r * 0.5), color,
           sides=sides)
    m.sphere(knee, r * 0.74, color, segs=10, rings=6)
    fwd = Vector(toe_dir).normalized() if toe_dir else FWD
    side = fwd.cross(UP).normalized()
    m.sphere(foot + Vector((0, 0, r * 0.3)), (r * 0.62, r * 0.62, r * 0.42), color, segs=10, rings=6)
    for k in range(toes):
        a = (k - (toes - 1) / 2) * 0.55
        d = (fwd + side * a).normalized()
        claw(m, foot + d * r * 0.4 + Vector((0, 0, r * 0.32)), (d - UP * 0.15).normalized(), toe_len, r * 0.22,
             claw_color, sides=5)


def _slit_eye(m, P, N, r, sx, iris, lid, look=None, tilt=16.0, sink=0.42):
    """Low-poly fierce slit eye (same look as m.eye style="slit") for the Hydra's side heads."""
    P, N = Vector(P), Vector(N).normalized()
    c = P - N * (r * sink)
    d = Vector(look).normalized() if look is not None else N
    u = (UP - d * UP.dot(d)).normalized()
    side = u.cross(d).normalized()
    Rt = Matrix.Rotation(math.radians(sx * tilt), 3, d)
    sd, uu = Rt @ side, Rt @ u
    M = Matrix((sd, uu, d)).transposed()
    m.sphere(c, (r * 1.22, r * 0.66, r * 0.62), "Pupil", rot=M, segs=10, rings=6)
    m.sphere(c + d * (r * 0.1), (r * 1.08, r * 0.54, r * 0.56), iris, rot=M, cls="neon", segs=10, rings=6)
    m.sphere(c + d * (r * 0.5), (r * 0.12, r * 0.46, r * 0.14), "Pupil", rot=M, segs=6, rings=4)
    m.sphere(c + uu * (r * 0.42) + d * (r * 0.06), (r * 1.4, r * 0.42, r * 0.72), lid, rot=M, segs=10, rings=5)


# ==========================================================================
# KRAKEN (Legendary, power 180): abyssal octopus, bone beak, hooked tentacles
# ==========================================================================
def _kraken_tentacle(m, ang, uvw, r0, C, D, cy=0.0):
    a = math.radians(ang)
    R = Vector((math.sin(a), -math.cos(a), 0.0))
    T = UP.cross(R) * (1.0 if ang >= 0 else -1.0)       # mirrored lateral (+w = toward the back)
    base = Vector((0, cy, 0))
    pts = catmull([base + R * u + UP * v + T * w for (u, v, w) in uvw], 3)
    n = len(pts) - 1
    radii = [r0 * (1.0 - 0.84 * (i / n) ** 0.8) for i in range(n + 1)]
    ob = m.tube(pts, radii, C, sides=10)
    clamp_z(ob, 0.0)
    # hooked tip continues the curl
    t = (pts[-1] - pts[-2]).normalized()
    tu, tv = t.dot(R), t.dot(UP)
    inner = (R * (-tv) + UP * tu).normalized()
    claw(m, pts[-1] - t * 0.03, t, 0.26, radii[-1] * 1.3, "Bone", bend=inner, sides=6)
    # glowing suckers on the inner side of the curl, bone hooks on the outside
    for i in range(int(n * 0.28), n - 1):
        t = (pts[i + 1] - pts[i - 1]).normalized()
        tu, tv = t.dot(R), t.dot(UP)
        inner = (R * (-tv) + UP * tu).normalized()
        r = radii[i]
        if i % 2 == 0:
            p = pts[i] + inner * r * 0.84
            if p.z > 0.04:
                m.sphere(p, (r * 0.46, r * 0.46, r * 0.18), "NeonPink", rot=align(inner), segs=8, rings=3,
                         cls="neon")
        elif i % 4 == 1:
            out = (-inner + T * 0.25).normalized()
            p = pts[i] + out * r * 0.7
            if p.z > 0.06:
                m.cone(p, r * 0.3, r * 1.05, "Bone", rot=align((out - t * 0.75).normalized()), segs=5, smooth=False)


_KR_GROUND = [(0.55, 0.85, 0.0), (0.95, 0.45, 0.0), (1.35, 0.24, 0.05), (1.75, 0.22, 0.12), (2.05, 0.38, 0.22),
              (2.12, 0.7, 0.28), (1.94, 0.9, 0.3), (1.76, 0.78, 0.26)]
_KR_FRONT = [(0.55, 0.85, 0.0), (0.92, 0.45, 0.05), (1.28, 0.24, 0.16), (1.6, 0.22, 0.32), (1.82, 0.38, 0.5),
             (1.84, 0.64, 0.62), (1.68, 0.78, 0.64), (1.56, 0.66, 0.58)]
_KR_RAISED = [(0.55, 1.0, 0.0), (1.0, 0.82, 0.0), (1.42, 0.94, -0.05), (1.72, 1.36, -0.1), (1.82, 1.92, -0.18),
              (1.66, 2.36, -0.25), (1.38, 2.48, -0.3), (1.24, 2.28, -0.3)]


def body_kraken(m):
    C, D, L = "Abyss", "AbyssDark", "AbyssLight"
    prof = [(0, 0.1), (0.62, 0.12), (0.96, 0.3), (1.1, 0.58), (1.08, 0.92), (1.0, 1.25), (0.93, 1.55),
            (0.95, 1.85), (0.95, 2.2), (0.88, 2.55), (0.72, 2.9), (0.5, 3.2), (0.26, 3.45), (0.08, 3.6), (0, 3.62)]
    body = m.lathe(prof, C, segs=32)
    for v in body.data.vertices:                   # the mantle sweeps up and back to a point
        z = v.co.z
        t = max(0.0, (z - 1.5) / 2.1)
        v.co.y += 0.85 * t * t
        v.co.x *= 1.0 - 0.06 * t
    bulges = [m.sphere((sx * 0.5, -0.68, 1.34), (0.35, 0.32, 0.37), C, segs=16, rings=10) for sx in (-1, 1)]
    shell = [body] + bulges
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, 0.25, 2.1)), head_r=0.95, s=1.0, foot=(0, 0.1, 1.95, 1.95), waist_z=0.7,
              waist_c=(0, 0.05))
    # fierce eyes in the bulges, heavy brows
    brow_ridge(m, ctx, 0.52, 1.46, 0.23, D)
    face_eyes(m, ctx, 0.52, 1.35, 0.2, iris="NeonYellow", style="slit", lid=D)
    # hooked bone beak in a dark maw
    P, N = front_hit(ctx, 0, 0.84)
    decal(m, ctx, P, N, (0.3, 0.26), "Maw", flat=0.35, lift=0.0, segs=16)
    m.torus(P + N * 0.02, 0.26, 0.06, D, rot=align(N), scale=(1, 0.85, 1), segs=20, rsegs=6)
    m.tube(catmull([P - N * 0.14 + UP * 0.1, P + N * 0.2 + UP * 0.1, P + N * 0.38 - UP * 0.07,
                    P + N * 0.33 - UP * 0.3], 3), taper(10, 0.17, 0.0, 0.9), "Bone", sides=10, sx=0.78)
    m.tube(catmull([P - N * 0.1 - UP * 0.12, P + N * 0.16 - UP * 0.17, P + N * 0.24 - UP * 0.07], 3),
           taper(7, 0.11, 0.0), "BoneDark", sides=8, sx=0.78)
    # ribbed mantle: hard ridges running down from the tip, glowing spots between them
    core = Vector((0, 0.35, 2.0))
    tipd = Vector((0, 0.42, 1.0))
    for ph in (-150, -110, -74, -42, 42, 74, 110, 150, 180):
        a = math.radians(ph)
        e = 0.12 if abs(ph) < 50 else 0.05
        low = Vector((math.sin(a), -math.cos(a), 0.0)) * math.cos(e) + UP * math.sin(e)
        pts = surf_line(ctx, core, tipd.lerp(low, 0.1), low, n=8, lift=0.05)
        m.tube(pts, [0.04, 0.09, 0.12, 0.13, 0.13, 0.12, 0.1, 0.03], D, sides=7)
    for ph in (-130, -92, -58, 58, 92, 130):
        for k, e in enumerate((0.75, 0.35)):
            a = math.radians(ph)
            d = Vector((math.sin(a), -math.cos(a), 0.0)) * math.cos(e) + UP * math.sin(e)
            P, N = surf(ctx, core, d.lerp(tipd, 0.15))
            decal(m, ctx, P, N, 0.1 - 0.02 * k, "NeonPink", flat=0.3, cls="neon", segs=10)
    # keel down the front of the mantle to the brow
    pts = surf_line(ctx, core, (0, -0.8, 0.75), tipd, n=7, lift=0.05)
    m.tube(pts, [0.05, 0.13, 0.15, 0.15, 0.13, 0.1, 0.04], D, sides=8)
    with body_slot(m, "spine"):
        for k, a in enumerate((52, 70, 88, 106, 124)):
            d = Vector((0, -math.cos(math.radians(a)), math.sin(math.radians(a))))
            P, N = surf(ctx, core, d)
            spike(m, P + N * 0.08, (N + Vector((0, 0.7, 0.1))).normalized(), 0.12, 0.5 - 0.05 * k, D)
    # eight hooked tentacles: two raised to strike, the rest coiled on the ground
    for ang, uvw, r0 in ((34, _KR_FRONT, 0.3), (-34, _KR_FRONT, 0.3), (76, _KR_RAISED, 0.3),
                         (-76, _KR_RAISED, 0.3), (120, _KR_GROUND, 0.33), (-120, _KR_GROUND, 0.33),
                         (162, _KR_GROUND, 0.34), (-162, _KR_GROUND, 0.34)):
        _kraken_tentacle(m, ang, uvw, r0, C, D)

    ctx.spine = [(core, (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (20, 45, 70, 95)]
    ctx.back_l = ((0, 0.3, 1.8), (-0.8, 0.7, 0.5))
    ctx.back_r = ((0, 0.3, 1.8), (0.8, 0.7, 0.5))
    ctx.wings = ((0, 0.3, 2.2), (0, 1, 0.2))
    ctx.tail = ((0, 0.2, 1.1), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0.1, 1.5), (-1, 0.2, 0.1)), ((0, 0.1, 1.5), (1, 0.2, 0.1)),
                      ((0, 0.3, 2.3), (-0.6, 0.7, 0.3)), ((0, 0.3, 2.3), (0.6, 0.7, 0.3))]
    ctx.horn_ang = (40, 55)
    ctx.eyes3 = [(58, 0), (66, -22), (66, 22)]
    ctx.antenna_ang = (40, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (48, 0)
    return ctx


# ==========================================================================
# GRIFFIN (Legendary, power 280): eagle head and wings on a lion body
# ==========================================================================
_GRIF_PRIM = [(1.0, -6, 1.3, 0.3), (0.75, -15, 1.2, 0.3), (0.5, -24, 1.1, 0.29), (0.25, -33, 1.0, 0.28),
              (0.0, -43, 0.92, 0.27)]
_GRIF_SEC = [(1.0, -53, 0.86, 0.28), (0.66, -62, 0.8, 0.27), (0.33, -71, 0.72, 0.26), (0.0, -80, 0.62, 0.24)]


def _griffin_wing(m, root, sx, C, D, L, s=1.0):
    """Big half-raised wing: wrist up high, primaries sweeping back past the rump."""
    R = _frame(Vector((sx * 0.42, 1.0, 0.22)), UP)
    out = R @ Vector((0, 0, 1))
    if out.x * sx < 0:
        out = -out
    W, H, B = (0.3, 1.0), (1.15, 1.12), (0.02, 0.2)
    for k, (t, ang, Lf, w) in enumerate(_GRIF_PRIM):
        ox, oy = W[0] + (H[0] - W[0]) * t, W[1] + (H[1] - W[1]) * t
        poly = _rot2(_blade_poly(Lf * s, w * s), ang, ox * s, oy * s)
        m.extrude(poly, 0.05 * s, D, loc=root - out * (0.012 * k), rot=R, bevel=0.015)
        tip = _rot2([(Lf * s * 0.84, 0.0)], ang, ox * s, oy * s)[0]
        m.sphere(root + R @ Vector((tip[0], tip[1], 0)) - out * (0.012 * k) + out * 0.022, (0.09, 0.035, 0.03),
                 "NeonOrange", rot=R @ Matrix.Rotation(math.radians(ang), 3, "Z"), segs=8, rings=4, cls="neon")
    for k, (t, ang, Lf, w) in enumerate(_GRIF_SEC):
        ox, oy = B[0] + (W[0] - B[0]) * t, B[1] + (W[1] - B[1]) * t
        poly = _rot2(_blade_poly(Lf * s, w * s), ang, ox * s, oy * s)
        m.extrude(poly, 0.05 * s, C if k % 2 else D, loc=root + out * (0.05 + 0.012 * k), rot=R, bevel=0.015)
    cov = [(-0.05, -0.1), (0.0, 0.45), (0.28, 1.08), (0.7, 1.24), (1.2, 1.24), (1.36, 1.06), (1.08, 0.84),
           (0.86, 0.72), (0.7, 0.5), (0.5, 0.38), (0.34, 0.12), (0.2, -0.12)]
    m.extrude([(x * s, y * s) for x, y in cov], 0.06 * s, C, loc=root + out * 0.12, rot=R, bevel=0.02)
    for k, (x, y, ang) in enumerate(((0.45, 0.5, -62), (0.75, 0.8, -45), (1.05, 0.95, -30))):
        poly = _rot2(_blade_poly(0.46 * s, 0.2 * s), ang, x * s, y * s)
        m.extrude(poly, 0.04 * s, D, loc=root + out * (0.16 + 0.01 * k), rot=R, bevel=0.012)
    edge = [root + R @ Vector((x * s, y * s, 0)) + out * 0.15 for x, y in ((0.0, 0.25), (0.12, 0.7), (0.3, 1.04),
                                                                           (0.72, 1.2), (1.2, 1.18))]
    m.tube(catmull(edge, 3), taper(13, 0.1 * s, 0.04 * s), C, sides=8)
    for k, (x, y) in enumerate(((0.2, 0.9), (0.55, 1.18), (0.95, 1.22))):    # bony spurs on the wrist
        spike(m, root + R @ Vector((x * s, y * s, 0)) + out * 0.15, R @ Vector((0.6, 1.0, 0)), 0.05, 0.2, L)


def body_griffin(m):
    C, D, L = "Talon", "TalonDark", "TalonLight"
    chest = m.sphere((0, -0.42, 1.66), (0.6, 0.76, 0.7), C, segs=22, rings=12)
    hips = m.sphere((0, 0.7, 1.6), (0.5, 0.62, 0.54), C, segs=20, rings=12)
    waist = m.tube(catmull([(0, -0.3, 1.64), (0, 0.15, 1.62), (0, 0.6, 1.6)], 3),
                   [0.56, 0.52, 0.48, 0.47, 0.48, 0.5, 0.5], C, sides=14)
    neck = m.tube(catmull([(0, -0.72, 1.92), (0, -0.98, 2.3), (0, -1.08, 2.62)], 3), taper(7, 0.44, 0.32), C,
                  sides=14)
    collar = m.tube(catmull([(0, -0.95, 2.22), (0, -1.05, 2.48), (0, -1.1, 2.7)], 2), [0.36, 0.35, 0.34, 0.33, 0.32],
                    L, sides=14)
    skull = m.sphere((0, -1.12, 2.82), (0.38, 0.44, 0.38), L, segs=18, rings=12)
    shell = [chest, hips, waist, neck, collar, skull]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -1.14, 2.82)), head_r=0.46, s=0.9, foot=(0, 0.1, 1.1, 1.95), waist_z=1.6,
              waist_c=(0, 0.1))
    # hooked gold beak
    bk = Vector((0, -1.42, 2.82))
    m.tube(catmull([bk + Vector((0, 0.1, 0.05)), bk + Vector((0, -0.22, 0.05)), bk + Vector((0, -0.4, -0.06)),
                    bk + Vector((0, -0.44, -0.27))], 3), taper(10, 0.18, 0.0, 0.85), "Gold", sides=10, sx=0.72)
    m.tube(catmull([bk + Vector((0, 0.08, -0.16)), bk + Vector((0, -0.14, -0.24)), bk + Vector((0, -0.27, -0.3))],
                   3), taper(7, 0.1, 0.0), "GoldDark", sides=8, sx=0.7)
    m.sphere(bk + Vector((0, -0.08, -0.13)), (0.09, 0.16, 0.07), "Maw", rot=(-25, 0, 0), segs=10, rings=6)
    m.tube(catmull([bk + Vector((0, 0.0, -0.16)), bk + Vector((0, -0.14, -0.17)), bk + Vector((0, -0.22, -0.12))],
                   2), [0.04, 0.035, 0.025, 0.015, 0.0], "Gum", sides=6)
    # dark eye stripe, slit eyes, a hard brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 74, sx * 44)
        pts = []
        for k in range(5):
            Q, NQ = head_anchor(ctx, lerp(76, 70, k / 4), sx * lerp(40, 100, k / 4))
            pts.append(Q + NQ * 0.01)
        m.tube(pts, [0.07, 0.08, 0.075, 0.06, 0.03], D, sides=6)
        fierce_eye(m, ctx, P, N, 0.1, sx, iris="NeonOrange", style="slit", lid=D, fwd=0.55)
        horn(m, P + UP * 0.1 - N * 0.03 + Vector((sx * 0.05, 0, 0)), (sx * -0.35, -1, 0.1), 0.24, 0.065, L,
             curl=(0, 0, 1), amount=0.1, sides=6, n=3)
    # swept-back crest feathers on the head
    for k, (th, ph, ln) in enumerate(((20, 180, 0.66), (36, 150, 0.56), (36, -150, 0.56), (56, 128, 0.46),
                                      (56, -128, 0.46))):
        P, N = head_anchor(ctx, th, ph)
        d = (N * 0.5 + Vector((0, 1, 0.25))).normalized()
        horn(m, P - N * 0.04, d, ln, 0.075, L if k else D, curl=(0, 0.3, 1), amount=0.25, sides=6, n=3)
    # sharp feather spikes where the white neck meets the gold body
    for i in range(11):
        a = math.radians(-125 + 25 * i)
        d = Vector((math.sin(a), -0.2, math.cos(a))).normalized()
        P, N = surf(ctx, (0, -1.0, 2.3), d)
        spike(m, P - N * 0.05, (N + Vector((0, 0.8, -0.55))).normalized(), 0.1, 0.4 - 0.1 * abs(i - 5) / 5, L)
    for i, a in enumerate((-60, -30, 0, 30, 60)):
        t = math.radians(a)
        d = Vector((math.sin(t), 0.25, math.cos(t))).normalized()
        P, N = surf(ctx, (0, -0.9, 2.15), d)
        spike(m, P - N * 0.04, (N + Vector((0, 1.0, 0.1))).normalized(), 0.09, 0.36, D)
    # eagle forelegs: feathered thighs, scaly gold shins, hooked talons
    for sx in (-1, 1):
        m.sphere((sx * 0.34, -0.5, 1.32), (0.27, 0.35, 0.45), C, segs=14, rings=8)
        m.tube(catmull([(sx * 0.35, -0.55, 1.2), (sx * 0.37, -0.6, 0.95), (sx * 0.38, -0.66, 0.68)], 2),
               taper(5, 0.22, 0.16), C, sides=10)
        for k, a in enumerate((-60, -20, 20, 60)):
            t = math.radians(a)
            spike(m, Vector((sx * 0.38, -0.66, 0.76)) + Vector((math.sin(t) * 0.13, math.cos(t) * 0.13, 0)),
                  (math.sin(t) * 0.45, math.cos(t) * 0.45, -1), 0.075, 0.24, D)
        ank = Vector((sx * 0.39, -0.72, 0.17))
        m.tube([Vector((sx * 0.38, -0.66, 0.72)), ank], [0.105, 0.09], "Gold", sides=8)
        for z in (0.34, 0.5):
            m.torus(Vector((sx * 0.385, -0.69 - (0.7 - z) * 0.05, z)), 0.1, 0.022, "GoldDark", segs=10, rsegs=4)
        m.sphere(ank, 0.11, "Gold", segs=10, rings=6)
        for a in (-38, 0, 38, 180):
            t = math.radians(a + sx * 8)
            dd = Vector((math.sin(t), -math.cos(t), 0))
            tip = ank + dd * (0.3 if a != 180 else 0.16) + Vector((0, 0, -0.08))
            m.tube([ank, ank + dd * 0.15 + Vector((0, 0, -0.04)), tip], [0.07, 0.06, 0.05], "Gold", sides=6)
            claw(m, tip, (dd - UP * 0.05).normalized(), 0.22, 0.05, "Claw", bend=(0, 0, -1), sides=5)
    # lion hind legs
    for sx in (-1, 1):
        m.sphere((sx * 0.34, 0.74, 1.36), (0.31, 0.47, 0.51), C, segs=14, rings=8)
        _leg(m, (sx * 0.36, 0.8, 1.12), (sx * 0.39, 1.08, 0.55), (sx * 0.38, 0.86, 0.0), 0.21, C, toes=3,
             toe_len=0.22)
    # big half-raised wings
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, -0.3, 1.7), (sx * 0.55, 0.1, 1))
            _griffin_wing(m, P - N * 0.12, sx, C, D, L, s=1.08)
    # lion tail with a spiky tuft
    with body_slot(m, "tail"):
        pts = catmull([(0, 1.14, 1.7), (0, 1.52, 1.5), (0.12, 1.86, 1.12), (0.24, 2.06, 1.22)], 3)
        m.tube(pts, taper(len(pts), 0.13, 0.08), C, sides=10)
        t = (pts[-1] - pts[-2]).normalized()
        t1, t2 = tangent_frame(t)
        m.sphere(pts[-1], 0.13, D, segs=12, rings=8)
        for k, (a, b) in enumerate(((0, 0), (0.6, 0), (-0.6, 0), (0, 0.6), (0, -0.6), (0.45, 0.45))):
            dd = (t + t1 * a + t2 * b).normalized()
            spike(m, pts[-1], dd, 0.08, 0.38 if k == 0 else 0.3, D)

    ctx.spine = [((0, y, 1.55), (0, 0.1, 1)) for y in (-0.3, 0.1, 0.5, 0.9)]
    ctx.back_l = ((0, 0.3, 1.6), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.3, 1.6), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.3, 1.75), (0, 0.3, 1))
    ctx.tail = ((0, 0.95, 1.62), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.2, 1.6), (-1, 0, 0.1)), ((0, -0.2, 1.6), (1, 0, 0.1)),
                      ((0, 0.5, 1.55), (-1, 0, 0.3)), ((0, 0.5, 1.55), (1, 0, 0.3))]
    ctx.horn_ang = (32, 50)
    ctx.eyes3 = [(14, 0), (26, -60), (26, 60)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (30, 0)
    return ctx


# ==========================================================================
# HYDRA (Legendary, power 420): three serpent heads on long necks
# ==========================================================================
def _serpent_head(m, ctx, c, f, s, C, D, L, main=False):
    """Serpent head centred at c looking along f: open fanged jaws, slit eyes, horns and a spined frill.
    main=True: full-detail eyes (m.eye, so feral brows find them) and the horns go in the "horns" slot."""
    c = Vector(c)
    f = Vector(f).normalized()
    u = (UP - f * UP.dot(f)).normalized()
    rt = u.cross(f).normalized()                     # the head's right
    M = Matrix((rt, -f, u)).transposed()
    skull = m.sphere(c, (0.27 * s, 0.36 * s, 0.24 * s), C, rot=M, segs=14, rings=9)
    snout = m.tube(catmull([c + f * 0.12 * s + u * 0.02 * s, c + f * 0.36 * s, c + f * 0.62 * s - u * 0.05 * s], 2),
                   taper(5, 0.21 * s, 0.11 * s), C, sides=10, sy=0.72)
    hc = _sub_ctx(m, ctx, [skull, snout])
    # open lower jaw + dark throat
    jaw0 = c - u * 0.12 * s + f * 0.02 * s
    jaw1 = c + f * 0.52 * s - u * 0.34 * s
    m.tube(catmull([jaw0, jaw0.lerp(jaw1, 0.5) - u * 0.02 * s, jaw1], 2), taper(5, 0.16 * s, 0.07 * s), D, sides=8,
           sy=0.6)
    m.sphere(c + f * 0.3 * s - u * 0.15 * s, (0.13 * s, 0.22 * s, 0.09 * s), "Maw",
             rot=M @ Matrix.Rotation(math.radians(-20), 3, "X"), segs=10, rings=6)
    # fangs and teeth
    for sx in (-1, 1):
        fang(m, c + f * 0.52 * s + rt * sx * 0.08 * s - u * 0.08 * s, (-u + f * 0.15).normalized(), 0.22 * s,
             0.04 * s, "Bone", sides=5)
        fang(m, c + f * 0.44 * s + rt * sx * 0.07 * s - u * 0.3 * s, (u + f * 0.25).normalized(), 0.11 * s,
             0.028 * s, "Bone", sides=4)
        teeth_row(m, [c + f * (0.22 + 0.09 * k) * s + rt * sx * 0.12 * s - u * 0.1 * s for k in range(3)], -u,
                  0.07 * s, sides=4)
    # slit eyes under bony brows
    for sx in (-1, 1):
        P, N = surf(hc, c, (f * 0.55 + rt * sx * 0.75 + u * 0.4))
        if main:
            fierce_eye(m, hc, P, N, 0.08 * s, sx, iris="NeonGreen", style="slit", lid=D, fwd=0.45)
        else:
            _slit_eye(m, P, N, 0.08 * s, sx, "NeonGreen", D, look=(N * 0.5 + f * 0.5))
        horn(m, P + u * 0.075 * s - N * 0.02 + rt * sx * 0.03 * s, (-rt * sx * 0.2 + f * 1.0 + u * 0.1), 0.17 * s,
             0.05 * s, D, curl=u, amount=0.1, sides=5, n=2)
    # swept-back horns
    hs = body_slot(m, "horns") if main else None
    if hs:
        hs.__enter__()
    for sx in (-1, 1):
        P, N = surf(hc, c, (-f * 0.35 + u * 0.8 + rt * sx * 0.45))
        horn(m, P - N * 0.04, (-f * 1.0 + u * 0.6 + rt * sx * 0.3), 0.56 * s, 0.08 * s, "Bone", curl=u,
             amount=0.35, ridges=1 if main else 0, ridge_color="BoneDark", sides=7 if main else 6, n=3 if main else 2)
    if hs:
        hs.__exit__(None, None, None)
    # spined fan frill flaring back behind the jaws
    fc = c - f * 0.2 * s - u * 0.02 * s
    R = _frame(rt, (u - f * 0.7).normalized())
    angs = list(range(-30, 211, 30))
    poly = []
    for i, a in enumerate(angs):
        r = (0.56 if i % 2 == 0 else 0.34) * s
        poly.append((math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r))
    for a in reversed(angs):
        poly.append((math.cos(math.radians(a)) * 0.14 * s, math.sin(math.radians(a)) * 0.14 * s))
    m.extrude(poly, 0.05 * s, D, loc=fc, rot=R)
    for i, a in enumerate(angs):
        if i % 2:
            continue
        dd = R @ Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        m.tube([fc + dd * 0.1 * s, fc + dd * 0.58 * s], [0.035 * s, 0.0], L, sides=5)
        m.sphere(fc + dd * 0.5 * s, (0.04 * s, 0.04 * s, 0.03 * s), "NeonGreen", rot=align(dd), segs=6, rings=4,
                 cls="neon")
    return [skull, snout]


def body_hydra(m):
    C, D, L = "Hydra", "HydraDark", "HydraLight"
    torso = m.sphere((0, 0.25, 1.02), (0.95, 1.1, 0.68), C, segs=20, rings=12)
    chest = m.sphere((0, -0.4, 1.28), (0.78, 0.58, 0.62), C, segs=16, rings=10)
    necks, heads = [], []
    for sx in (-1, 0, 1):
        if sx == 0:
            path = [(0, -0.45, 1.5), (0, -0.72, 2.15), (0, -0.6, 2.8), (0, -0.78, 3.28)]
        else:
            path = [(sx * 0.35, -0.5, 1.42), (sx * 0.85, -0.68, 1.92), (sx * 1.22, -0.6, 2.42),
                    (sx * 1.42, -0.82, 2.78)]
        pts = catmull(path, 3)
        rad = taper(len(pts), 0.33, 0.21)
        necks.append(m.tube(pts, rad, C, sides=11))
        # pale belly strip down the front of each neck
        strip = []
        for i in range(len(pts)):
            t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            n = (FWD + UP * 0.1 - t * (FWD + UP * 0.1).dot(t)).normalized()
            strip.append(pts[i] + n * rad[i] * 0.5)
        m.tube(strip[1:-1], [r * 0.58 for r in rad[1:-1]], L, sides=8, sx=1.0, sy=1.0)
    shell = [torso, chest] + necks
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=Vector((0, -0.95, 3.38)), head_r=0.42, s=0.95,
              foot=(0, 0.3, 1.45, 1.95), waist_z=1.0, waist_c=(0, 0.2))
    for sx in (-1, 0, 1):
        if sx == 0:
            heads += _serpent_head(m, ctx, (0, -0.95, 3.38), (0, -1, -0.3), 1.0, C, D, L, main=True)
        else:
            heads += _serpent_head(m, ctx, (sx * 1.48, -0.98, 2.86), (sx * 0.45, -1, -0.2), 0.9, C, D, L)
    ctx["bvh"] = m.bvh(shell + heads)
    # venom dripping from the middle fangs
    for sx in (-1, 1):
        m.sphere((sx * 0.08, -1.5, 3.0), (0.035, 0.035, 0.065), "NeonGreen", segs=8, rings=6, cls="neon")
    # squat, splayed clawed legs
    for sx in (-1, 1):
        for y0, yk, yf in ((-0.3, -0.45, -0.66), (0.78, 0.9, 0.72)):
            m.sphere((sx * 0.66, y0, 0.92), (0.34, 0.38, 0.38), C, segs=10, rings=6)
            _leg(m, (sx * 0.7, y0, 0.86), (sx * 1.1, yk, 0.68), (sx * 1.14, yf, 0.0), 0.24, C, toes=3, toe_len=0.28,
                 claw_color="Bone", toe_dir=(sx * 0.35, -1, 0), sides=7)
            spike(m, Vector((sx * 0.92, y0 + 0.04, 1.08)), (sx * 0.6, 0.3, 1), 0.07, 0.24, D)
    # glowing venom spots along the flanks
    for sx in (-1, 1):
        for k, (y, z) in enumerate(((-0.1, 1.15), (0.3, 1.2), (0.7, 1.1))):
            P, N = surf(ctx, (0, y, z), (sx, 0.1, 0.35))
            decal(m, ctx, P, N, (0.12 - 0.015 * k, 0.07), "NeonGreen", flat=0.3, cls="neon", segs=10)
    # back spikes (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for k, y in enumerate((-0.2, 0.15, 0.5, 0.85)):
            P, N = surf(ctx, (0, y, 1.0), (0, 0.1, 1))
            spike(m, P - N * 0.04, (N + Vector((0, 0.5, 0))).normalized(), 0.14 - 0.015 * k, 0.5 - 0.06 * k, D)
    # spiked tail curling round to the right
    with body_slot(m, "tail"):
        pts = catmull([(0, 1.1, 0.95), (0, 1.6, 0.6), (0.4, 2.05, 0.32), (1.0, 2.18, 0.24), (1.5, 1.92, 0.26)], 3)
        n = len(pts) - 1
        radii = [0.42 * (1 - 0.9 * (i / n) ** 0.9) for i in range(n + 1)]
        tl = m.tube(pts, radii, C, sides=10)
        clamp_z(tl, 0.0)
        for i in range(2, n, 2):
            t = (pts[i + 1] - pts[i - 1]).normalized()
            spike(m, pts[i] + UP * radii[i] * 0.7, (UP - t * 0.5).normalized(), radii[i] * 0.4, radii[i] * 1.2 + 0.08, D)
        t = (pts[-1] - pts[-2]).normalized()
        spike(m, pts[-1], t, 0.07, 0.36, "Bone")

    ctx.spine = [((0, 0.25, 0.9), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (10, 35, 60, 85)]
    ctx.back_l = ((0, 0.4, 1.0), (-0.8, 0.3, 0.7))
    ctx.back_r = ((0, 0.4, 1.0), (0.8, 0.3, 0.7))
    ctx.wings = ((0, 0.0, 1.2), (0, 0.3, 1))
    ctx.tail = ((0, 0.6, 0.95), (0, 1, 0.1))
    ctx.glow_spots = [((0, 0.2, 1.0), (-1, 0, 0.5)), ((0, 0.2, 1.0), (1, 0, 0.5)),
                      ((0, 0.6, 1.0), (-0.7, 0.5, 0.6)), ((0, 0.6, 1.0), (0.7, 0.5, 0.6))]
    ctx.horn_ang = (36, 52)
    ctx.eyes3 = [(18, 0), (28, -50), (28, 50)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (12, 180)
    ctx.unicorn_ang = (34, 0)
    return ctx


# ==========================================================================
# KITSUNE (Mythic, power 600): sleek spirit fox, three flame-tipped tails
# ==========================================================================
def _fox_tail(m, base, sx, height, C, R_):
    """Long plume tail: white, a red band, then a glowing tip that licks up like a flame."""
    rel = [(0, 0, 0), (sx * 0.34, 0.45, 0.2), (sx * 0.86, 0.84, 0.78), (sx * 1.14, 0.98, 1.46),
           (sx * 1.12, 0.84, height - 0.2), (sx * 0.95, 0.9, height + 0.25)] if sx else \
        [(0, 0, 0), (0, 0.5, 0.24), (0, 0.98, 0.92), (0, 1.1, 1.66), (0, 0.92, height - 0.2), (0.12, 0.98, height + 0.28)]
    pts = catmull([Vector(base) + Vector(p) for p in rel], 4)
    n = len(pts) - 1
    radii = [0.35 * math.sin(math.pi * (0.14 + 0.86 * i / n)) ** 0.62 for i in range(n + 1)]
    radii[-1] = 0.0
    a, b = int(n * 0.6), int(n * 0.68)
    m.tube(pts[:a + 2], radii[:a + 2], C, sides=12)
    m.tube(pts[a:b + 2], [r * 1.03 for r in radii[a:b + 2]], R_, sides=12)
    m.tube(pts[b:], [r * 1.05 for r in radii[b:]], "NeonCyan", sides=12, cls="neon")
    # sharp fur flicks along the tail
    for i in (int(n * 0.3), int(n * 0.48)):
        tt = (pts[i + 1] - pts[i - 1]).normalized()
        t1, t2 = tangent_frame(tt)
        for k in (-1, 1):
            d = (t1 * k + tt * 1.1).normalized()
            spike(m, pts[i] + d * radii[i] * 0.6, d, radii[i] * 0.35, radii[i] * 0.95, C, sides=4)
    # flame tongues licking off the glowing tip
    for f, side, s in ((0.74, 1, 0.42), (0.82, -1, 0.36)):
        i = int(n * f)
        tt = (pts[i + 1] - pts[i - 1]).normalized()
        out = Vector((side * (sx or 1), 0.3, 0)).normalized()
        out = (out - tt * out.dot(tt)).normalized()
        _spirit_flame(m, pts[i] + out * radii[i] * 0.5, (tt + out * 0.7).normalized(), s, "NeonCyan",
                      bend=tt * 0.5 - out * 0.2, segs=8)


def body_kitsune(m):
    C, D, R_ = "Spirit", "SpiritDark", "SpiritRed"
    chest = m.sphere((0, -0.42, 1.68), (0.44, 0.64, 0.58), C, segs=20, rings=12)
    hips = m.sphere((0, 0.55, 1.68), (0.4, 0.54, 0.47), C, segs=20, rings=12)
    waist = m.tube(catmull([(0, -0.25, 1.68), (0, 0.15, 1.64), (0, 0.5, 1.68)], 3),
                   [0.45, 0.4, 0.37, 0.36, 0.37, 0.39, 0.4], C, sides=14)
    neck = m.tube(catmull([(0, -0.62, 1.88), (0, -0.88, 2.26), (0, -1.0, 2.54)], 3), taper(7, 0.39, 0.29), C,
                  sides=14)
    skull = m.sphere((0, -1.08, 2.68), (0.38, 0.42, 0.35), C, segs=18, rings=12)
    snout = m.tube(catmull([(0, -1.3, 2.62), (0, -1.56, 2.52), (0, -1.82, 2.44)], 3), taper(7, 0.21, 0.07), C,
                   sides=12, sy=0.85)
    shell = [chest, hips, waist, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light="Snow",
              head_c=Vector((0, -1.1, 2.66)), head_r=0.44, s=0.85, foot=(0, 0.1, 1.0, 1.9), waist_z=1.62,
              waist_c=(0, 0.1))
    # nose, thin mouth line, small fangs
    m.sphere((0, -1.86, 2.47), (0.065, 0.055, 0.05), "Black", segs=10, rings=6)
    m.tube(catmull([(-0.16, -1.42, 2.44), (-0.08, -1.62, 2.38), (0, -1.76, 2.37), (0.08, -1.62, 2.38),
                    (0.16, -1.42, 2.44)], 3), 0.018, "Maw", sides=6)
    for sx in (-1, 1):
        fang(m, (sx * 0.06, -1.68, 2.39), (0, -0.2, -1), 0.11, 0.024, "Bone", sides=6)
    # narrow glowing eyes with red war paint sweeping back to the ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 76, sx * 40)
        fierce_eye(m, ctx, P, N, 0.09, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.55, tilt=24)
        pts = []
        for k in range(6):
            u = k / 5
            Q, NQ = head_anchor(ctx, lerp(80, 56, u), sx * lerp(54, 104, u))
            pts.append(Q + NQ * 0.012)
        m.tube(pts, [0.04, 0.05, 0.05, 0.045, 0.03, 0.0], R_, sides=6)
        pts = []
        for k in range(5):
            u = k / 4
            Q, NQ = surf(ctx, (0, -1.3, 2.55), (sx * lerp(0.6, 1.0, u), lerp(-0.9, 0.1, u), lerp(-0.1, -0.35, u)))
            pts.append(Q + NQ * 0.01)
        m.tube(pts, [0.035, 0.04, 0.035, 0.025, 0.0], R_, sides=6)
    # red stripe down the muzzle and a flame mark on the brow
    pts = []
    for k in range(6):
        Q, NQ = surf(ctx, (0, lerp(-1.1, -1.72, k / 5), lerp(2.6, 2.42, k / 5)), (0, -0.25, 1))
        pts.append(Q + NQ * 0.01)
    m.tube(pts, [0.06, 0.055, 0.045, 0.035, 0.025, 0.0], R_, sides=6)
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 46, sx * 24)
        decal(m, ctx, P, N, (0.035, 0.1), R_, flat=0.3, lift=0.0, segs=10)
    # tall sharp ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 30, sx * 62)
        _ear(m, P - N * 0.06, sx, C, R_, h=0.66, w=0.19, lean_out=0.3, lean_back=0.25, turn=20)
    # sharp cheek ruff + chest ruff
    for sx in (-1, 1):
        for k, (th, ph) in enumerate(((100, 70), (88, 92), (108, 100))):
            P, N = head_anchor(ctx, th, sx * ph)
            spike(m, P - N * 0.04, (N + Vector((sx * 0.3, 0.7, -0.35))).normalized(), 0.08, 0.32 - 0.04 * k, C)
    for k, (x, z) in enumerate(((0, 1.62), (-0.16, 1.72), (0.16, 1.72), (-0.08, 1.48), (0.08, 1.48))):
        P, N = front_hit(ctx, x, z)
        spike(m, P - N * 0.05, (N + Vector((x, 0.1, -0.9))).normalized(), 0.09, 0.32, C)
    # spirit rope collar with a gold clasp
    m.torus((0, -0.74, 2.0), 0.35, 0.055, R_, rot=(-36, 0, 0), segs=20, rsegs=6)
    m.sphere((0, -1.02, 1.8), (0.08, 0.05, 0.08), "Gold", segs=10, rings=6)
    m.sphere((0, -1.06, 1.8), (0.04, 0.03, 0.04), "NeonCyan", segs=8, rings=4, cls="neon")
    # red flame markings sweeping over the shoulders and haunches
    for sx in (-1, 1):
        for core, d0, d1, w in (((0, -0.42, 1.66), (sx * 0.2, -0.3, 1), (sx, 0.2, -0.15), 0.05),
                                ((0, 0.55, 1.66), (sx * 0.25, -0.2, 1), (sx, 0.45, -0.3), 0.055),
                                ((0, 0.15, 1.62), (sx * 0.25, 0.1, 1), (sx, 0.15, 0.05), 0.04)):
            pts = surf_line(ctx, core, d0, d1, n=6, lift=0.008)
            m.tube(pts, [w * 0.5, w, w, w * 0.85, w * 0.6, 0.0], R_, sides=6)
    # slender legs with red cuffs and spirit fire at the heels
    for sx in (-1, 1):
        m.sphere((sx * 0.27, -0.48, 1.32), (0.22, 0.3, 0.4), C, segs=14, rings=8)
        _leg(m, (sx * 0.28, -0.52, 1.25), (sx * 0.31, -0.58, 0.66), (sx * 0.3, -0.68, 0.0), 0.17, C, toes=3,
             toe_len=0.2)
        m.torus((sx * 0.303, -0.64, 0.3), 0.125, 0.035, R_, segs=12, rsegs=5)
        m.sphere((sx * 0.3, 0.6, 1.38), (0.26, 0.42, 0.46), C, segs=14, rings=8)
        _leg(m, (sx * 0.3, 0.65, 1.16), (sx * 0.33, 0.92, 0.56), (sx * 0.32, 0.72, 0.0), 0.17, C, toes=3,
             toe_len=0.2)
        m.torus((sx * 0.32, 0.75, 0.3), 0.125, 0.035, R_, segs=12, rsegs=5)
        for p in ((sx * 0.3, -0.6, 0.2), (sx * 0.32, 0.8, 0.2)):
            _spirit_flame(m, Vector(p), (sx * 0.3, 0.9, 0.7), 0.26, "NeonCyan", bend=Vector((0, 0.3, 0.2)), segs=8)
        # spirit sigils on the haunches
        neon_line(m, surf_line(ctx, (0, 0.55, 1.6), (sx, 0.35, 0.55), (sx, -0.2, 0.05), n=5, lift=0.014), 0.026,
                  "NeonCyan")
    # forehead spirit gem (the Glow trait replaces it)
    with body_slot(m, "forehead"):
        P, N = head_anchor(ctx, 24, 0)
        m.sphere(P + N * 0.02, (0.06, 0.06, 0.11), "NeonCyan", rot=align(N) @ Matrix.Rotation(math.radians(90), 3, "X"),
                 segs=10, rings=8, cls="neon")
    # spirit fire burning along the back of the neck (the Mane / Spikes traits replace it)
    with body_slot(m, "spine"):
        for k in range(5):
            t = k / 4
            c0 = Vector((0, -1.0, 2.58)).lerp(Vector((0, -0.45, 2.0)), t)
            P, N = surf(ctx, c0, (0, 0.75, 0.65))
            _spirit_flame(m, P - N * 0.06, (N + Vector((0, 0.9, 0.35))).normalized(), 0.5 - 0.06 * abs(k - 1.5),
                          "NeonCyan", bend=Vector((0, 0.25, 0.3)), segs=8)
    # three long tails burning with spirit fire
    with body_slot(m, "tail"):
        for sx, h in ((-1, 1.9), (1, 1.9), (0, 2.1)):
            _fox_tail(m, (0, 0.92, 1.72), sx, h, C, R_)
    # floating spirit flames (the Cosmic trait's orbiting planet replaces them)
    with body_slot(m, "orbit"):
        for p, s, b in (((-1.3, -0.95, 1.9), 0.52, (0.25, 0, 0)), ((1.25, -0.6, 2.75), 0.44, (-0.25, 0, 0)),
                        ((-1.0, 0.3, 3.05), 0.36, (0.25, 0, 0))):
            _flame_cluster(m, p, (0, 0, 1), s, "NeonCyan", lick=Vector(b))

    ctx.spine = [((0, y, 1.6), (0, 0.1, 1)) for y in (-0.35, 0.05, 0.45, 0.8)]
    ctx.back_l = ((0, 0.25, 1.62), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.25, 1.62), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.35, 1.75), (0, 0.3, 1))
    ctx.tail = ((0, 0.85, 1.66), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.2, 1.62), (-1, 0, 0.1)), ((0, -0.2, 1.62), (1, 0, 0.1)),
                      ((0, 0.4, 1.62), (-1, 0, 0.35)), ((0, 0.4, 1.62), (1, 0, 0.35))]
    ctx.horn_ang = (30, 40)
    ctx.eyes3 = [(14, 0), (24, -40), (24, 40)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (26, 0)
    return ctx


# ==========================================================================
# UNICORN (Mythic, power 850): armoured war unicorn, crystal horn, blade mane
# ==========================================================================
def _crystal_horn(m, base, d, length, r, color="Crystal", twist=150.0):
    base, d = Vector(base), Vector(d).normalized()
    R = align(d)
    prof = [(r * 0.85, -0.1 * length), (r, 0.04 * length), (r * 0.8, 0.32 * length), (r * 0.52, 0.62 * length),
            (r * 0.2, 0.88 * length), (0.0, length)]
    ob = m.lathe(prof, color, segs=6, smooth=False)
    for v in ob.data.vertices:
        a = math.radians(twist) * max(0.0, v.co.z) / length
        x, y = v.co.x, v.co.y
        v.co.x, v.co.y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        v.co = R @ v.co + base
    sp = []
    n = 22
    for i in range(n + 1):
        f = i / n
        h = length * (0.06 + 0.8 * f)
        rr = r * (1.0 - 0.9 * h / length) * 0.98
        a = 2 * math.pi * 2.2 * f
        sp.append(base + R @ Vector((math.cos(a) * rr, math.sin(a) * rr, h)))
    m.tube(sp, taper(n + 1, 0.032, 0.012), "NeonCyan", sides=6, cls="neon")
    m.torus(base + d * 0.02, r * 1.05, r * 0.3, "Gold", rot=R, segs=14, rsegs=6)


def _barding(m, c, r, color, cut_axis, cut_val, cut_side, z_min, rim_from, rim_to, rim_y, rim_r=0.05):
    """Faceted armour shell: an ellipsoid around a body part, cut by a plane, with a gold rim on the cut."""
    c, r = Vector(c), Vector(r)
    ob = m.sphere(c, r, color, segs=14, rings=9, smooth=False)
    _flatten(ob, cut_axis, cut_val, cut_side)
    _flatten(ob, 2, z_min, -1)
    k = math.sqrt(max(0.0, 1 - ((cut_val - c.y) / r.y) ** 2))
    rim = []
    for i in range(19):
        a = math.radians(rim_from + (rim_to - rim_from) * i / 18)
        rim.append(Vector((math.cos(a) * r.x * k, rim_y, max(z_min + 0.02, c.z + math.sin(a) * r.z * k))))
    m.tube(rim, rim_r, "Gold", sides=8)
    return rim


def body_unicorn(m):
    C, D = "Steed", "SteedDark"
    A, AD, AL = "Royal", "RoyalDark", "RoyalLight"
    chest = m.sphere((0, -0.5, 1.82), (0.52, 0.7, 0.6), C, segs=20, rings=12)
    hips = m.sphere((0, 0.72, 1.82), (0.5, 0.62, 0.55), C, segs=20, rings=12)
    barrel = m.tube(catmull([(0, -0.3, 1.8), (0, 0.2, 1.76), (0, 0.6, 1.8)], 3),
                    [0.56, 0.54, 0.52, 0.52, 0.52, 0.53, 0.54], C, sides=16)
    neck = m.tube(catmull([(0, -0.78, 2.05), (0, -1.02, 2.6), (0, -1.12, 2.98)], 3), taper(7, 0.42, 0.27), C,
                  sides=14)
    skull = m.sphere((0, -1.2, 3.14), (0.27, 0.34, 0.3), C, segs=18, rings=10)
    muzzle = m.tube(catmull([(0, -1.34, 3.08), (0, -1.56, 2.84), (0, -1.72, 2.62)], 3), taper(7, 0.23, 0.18), C,
                    sides=12)
    nose = m.sphere((0, -1.75, 2.58), (0.18, 0.18, 0.15), C, segs=14, rings=8)
    shell = [chest, hips, barrel, neck, skull, muzzle, nose]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light="FrostLight",
              head_c=Vector((0, -1.24, 3.1)), head_r=0.4, s=0.95, foot=(0, 0.1, 1.05, 1.95), waist_z=1.78,
              waist_c=(0, 0.1))
    # nostrils + mouth line
    for sx in (-1, 1):
        P, N = surf(ctx, (0, -1.72, 2.6), (sx * 0.5, -0.8, -0.2))
        decal(m, ctx, P, N, (0.045, 0.03), "Black", flat=0.4, lift=0.0, segs=8)
    m.tube(catmull([(-0.15, -1.6, 2.5), (0, -1.78, 2.46), (0.15, -1.6, 2.5)], 3), 0.02, "Maw", sides=6)
    # chanfron: royal face plate with a gold rim and a ridge
    pts = []
    fn = Vector((0, -0.62, 0.78)).normalized()  # face front
    for k in range(7):
        u = k / 6
        P, N = surf(ctx, (0, lerp(-1.15, -1.64, u), lerp(3.1, 2.72, u)), fn)
        pts.append(P - N * 0.03)
    m.tube(pts, taper(7, 0.21, 0.14), "Gold", sides=10, sy=0.35)
    m.tube([p + fn * 0.03 for p in pts], taper(7, 0.18, 0.11), A, sides=10, sy=0.35)
    m.tube([p + fn * 0.08 for p in pts[1:-1]], 0.025, AL, sides=6)
    for sx in (-1, 1):                                   # cheek guards
        P, N = surf(ctx, (0, -1.25, 3.0), (sx, -0.3, -0.25))
        plate(m, P, N, (0.14, 0.17), A, thick=0.06, sides=6)
    # glowing eyes
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 80, sx * 58)
        fierce_eye(m, ctx, P, N, 0.095, sx, iris="NeonCyan", style="glow", lid=AD, fwd=0.45, tilt=18)
    # ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 26, sx * 68)
        _ear(m, P - N * 0.05, sx, C, D, h=0.36, w=0.11, lean_out=0.25, lean_back=0.3, turn=30)
    # crystal horn (the Glow / UnicornHorn traits replace it)
    th_h, ph_h = 30, 0
    with body_slot(m, "forehead"):
        P, N = head_anchor(ctx, th_h, ph_h)
        _crystal_horn(m, P - N * 0.04, (N * 0.45 + UP * 0.75 + FWD * 0.35), 1.0, 0.11)
    # peytral (chest armour) and crupper (rump armour), faceted, with gold rims
    _barding(m, (0, -0.5, 1.84), (0.58, 0.76, 0.66), A, 1, -0.66, +1, 1.38, -12, 192, -0.67)
    P, N = front_hit(ctx, 0, 1.78)
    m.extrude(star_poly(0.17, 0.07, 4), 0.06, "Gold", loc=P + N * 0.1, rot=align(N), bevel=0.015)
    m.sphere(P + N * 0.14, (0.06, 0.06, 0.035), "NeonCyan", rot=align(N), segs=10, rings=6, cls="neon")
    _barding(m, (0, 0.72, 1.84), (0.57, 0.69, 0.62), A, 1, 0.68, -1, 1.48, -10, 190, 0.69, rim_r=0.045)
    for sx in (-1, 1):
        neon_line(m, surf_line(ctx, (0, 0.95, 1.85), (sx, -0.1, 0.55), (sx, 0.45, 0.0), n=5, lift=0.1), 0.024,
                  "NeonCyan")
    # crinet: overlapping plates down the neck sides
    for sx in (-1, 1):
        for k, t in enumerate((0.2, 0.5, 0.8)):
            c0 = Vector((0, -0.78, 2.05)).lerp(Vector((0, -1.12, 2.98)), t)
            P, N = surf(ctx, c0, (sx, -0.3, 0.25))
            plate(m, P, N, (0.21 - 0.03 * k, 0.16), A, thick=0.07, sides=6, roll=70)
            plate(m, P + N * 0.05, N, (0.07, 0.07), "Gold", thick=0.04, sides=6)
    # legs: long and straight, royal greaves, gold hooves; the left foreleg raised mid-stride
    def hoof(p):
        m.cyl(p, 0.16, 0.17, "Gold", r2=0.13, segs=12, bevel=0.03)
        m.torus(p + Vector((0, 0, 0.18)), 0.13, 0.035, AD, segs=12, rsegs=5)

    for sx in (-1, 1):
        m.sphere((sx * 0.32, -0.5, 1.5), (0.25, 0.32, 0.44), C, segs=14, rings=8)
        m.sphere((sx * 0.32, 0.78, 1.55), (0.31, 0.45, 0.52), C, segs=14, rings=8)
        if sx < 0:
            up_leg = [(sx * 0.32, -0.55, 1.42), (sx * 0.33, -0.92, 1.04), (sx * 0.33, -0.8, 0.62)]
            m.tube(catmull(up_leg, 2), taper(5, 0.21, 0.15), C, sides=10)
            m.sphere(up_leg[1], 0.15, C, segs=10, rings=6)
            hp = Vector((sx * 0.33, -0.74, 0.5))
            m.tube([Vector(up_leg[2]), hp + Vector((0, 0, 0.12))], [0.14, 0.12], C, sides=10)
            m.cyl(hp, 0.15, 0.16, "Gold", r2=0.12, rot=(-160, 0, 0), segs=12, bevel=0.03)
            plate(m, Vector((sx * 0.33, -1.0, 1.02)), (0, -0.8, 0.4), (0.14, 0.2), A, thick=0.06, sides=6)
        else:
            m.tube(catmull([(sx * 0.32, -0.55, 1.42), (sx * 0.33, -0.6, 0.95), (sx * 0.33, -0.62, 0.62)], 2),
                   taper(5, 0.21, 0.15), C, sides=10)
            m.sphere((sx * 0.33, -0.62, 0.62), 0.155, C, segs=10, rings=6)
            m.tube([Vector((sx * 0.33, -0.62, 0.62)), Vector((sx * 0.33, -0.66, 0.17))], [0.14, 0.12], C, sides=10)
            hoof(Vector((sx * 0.33, -0.68, 0.0)))
            plate(m, Vector((sx * 0.33, -0.75, 0.42)), (0, -1, 0.1), (0.13, 0.21), A, thick=0.06, sides=6, roll=90)
        hind = [(sx * 0.33, 0.8, 1.42), (sx * 0.36, 0.62, 1.0), (sx * 0.35, 0.98, 0.66)]
        m.tube(catmull(hind, 2), taper(5, 0.24, 0.16), C, sides=10)
        m.sphere(hind[2], 0.16, C, segs=10, rings=6)
        m.tube([Vector(hind[2]), Vector((sx * 0.35, 0.86, 0.17))], [0.14, 0.12], C, sides=10)
        hoof(Vector((sx * 0.35, 0.85, 0.0)))
        plate(m, Vector((sx * 0.35, 0.82, 0.42)), (0, -1, 0.05), (0.12, 0.19), A, thick=0.06, sides=6, roll=90)
    # blade mane down the neck (the Mane / Spikes traits replace it)
    with body_slot(m, "spine"):
        for k in range(9):
            t = k / 8
            c0 = Vector((0, -1.14, 3.04)).lerp(Vector((0, -0.6, 2.1)), t)
            P, N = surf(ctx, c0, (0, 0.85, 0.5))
            d = (Vector((0.12, 1, 0.6 - 0.45 * t))).normalized()
            R = _frame(d, Vector((0, -0.2, 1)))
            L = 0.66 + 0.2 * math.sin(math.pi * t)
            m.extrude(_scimitar_poly(L, 0.22, curve=-0.25), 0.09, AL if k % 2 else A, loc=P - N * 0.05, rot=R,
                      bevel=0.015)
        for k in range(4):                                 # a second row falling over the right side
            t = (k + 0.5) / 4.5
            c0 = Vector((0, -1.1, 2.95)).lerp(Vector((0, -0.66, 2.2)), t)
            P, N = surf(ctx, c0, (0.6, 0.7, 0.4))
            d = Vector((0.5, 1, -0.2 - 0.2 * t)).normalized()
            R = _frame(d, Vector((0.6, 0, 1)))
            m.extrude(_scimitar_poly(0.55, 0.2, curve=-0.3), 0.07, A if k % 2 else AL, loc=P - N * 0.04, rot=R,
                      bevel=0.012)
        P, N = head_anchor(ctx, 22, 180)
        R = _frame(Vector((0, -0.6, 0.8)), Vector((0, 1, 0.3)))
        m.extrude(_scimitar_poly(0.52, 0.2, curve=-0.3), 0.08, AL, loc=P - N * 0.02, rot=R, bevel=0.012)
    # blade tail
    with body_slot(m, "tail"):
        root = Vector((0, 1.28, 2.0))
        for k, (a, ln, col) in enumerate(((-28, 1.15, A), (-48, 1.3, AL), (-68, 1.2, A), (-38, 0.95, AL))):
            R = _frame(Vector((0, math.cos(math.radians(a)), math.sin(math.radians(a)))), Vector((0, 0.3, 1)))
            off = Vector(((k - 1.5) * 0.06, 0, 0))
            m.extrude(_scimitar_poly(ln, 0.26, curve=-0.25), 0.06, col, loc=root + off, rot=R, bevel=0.012)
        m.sphere(root, (0.13, 0.15, 0.13), C, segs=10, rings=6)

    ctx.spine = [((0, y, 1.7), (0, 0.1, 1)) for y in (-0.3, 0.1, 0.5, 0.85)]
    ctx.back_l = ((0, 0.3, 1.8), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.3, 1.8), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.3, 1.9), (0, 0.3, 1))
    ctx.tail = ((0, 1.0, 1.85), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.2, 1.8), (-1, 0, 0.1)), ((0, -0.2, 1.8), (1, 0, 0.1)),
                      ((0, 0.4, 1.8), (-1, 0, 0.35)), ((0, 0.4, 1.8), (1, 0, 0.35))]
    ctx.horn_ang = (40, 50)
    ctx.eyes3 = [(16, 40), (16, -40), (22, 180)]
    ctx.antenna_ang = (th_h, ph_h)
    ctx.hat_ang = (14, 180)
    ctx.unicorn_ang = (th_h, ph_h)
    return ctx


# ==========================================================================
# DRAGON (Mythic, power 1200): royal dragon, gold horns, furnace chest, big wings
# ==========================================================================
_DR_TIPS = [(1.95, 1.78), (2.18, 0.92), (1.92, 0.05), (1.22, -0.42)]


def _dragon_wing(m, root, sx, C, D, s=1.0):
    R = _frame(Vector((sx * 0.84, 0.48, 0.16)), Vector((0, 0.3, 1)))
    W = lambda x, y, z=0.0: root + R @ Vector((x * s, y * s, z * s))  # noqa: E731
    elbow, wrist = (0.42, 0.62), (0.95, 1.36)
    mem = [(0.0, 0.2), elbow, wrist, _DR_TIPS[0], (1.66, 1.2), _DR_TIPS[1], (1.64, 0.48), _DR_TIPS[2],
           (1.38, 0.06), _DR_TIPS[3], (0.7, -0.14), (0.12, -0.34)]
    m.extrude([(x * s, y * s) for x, y in mem], 0.05 * s, D, loc=root, rot=R, bevel=0.012)
    m.tube(catmull([W(0, 0.1, 0.03), W(*elbow, 0.03), W(*wrist, 0.03)], 3), taper(7, 0.14 * s, 0.09 * s), C,
           sides=10)
    m.sphere(W(*wrist, 0.03), 0.11 * s, C, segs=10, rings=6)
    for tx, ty in _DR_TIPS:
        a, b = W(*wrist, 0.03), W(tx, ty, 0.03)
        m.tube(catmull([a, a.lerp(b, 0.5) + R @ Vector((0, 0.05, 0.02)), b], 2), taper(5, 0.075 * s, 0.025 * s), C,
               sides=7)
        m.cone(b - (b - a).normalized() * 0.04, 0.04 * s, 0.16 * s, "Gold", rot=align(b - a), segs=5, smooth=False)
    tt = (W(*wrist) - W(*elbow)).normalized()
    horn(m, W(*wrist, 0.03), tt, 0.34 * s, 0.075 * s, "Gold", curl=UP, amount=0.25, sides=7, n=3)


def body_dragon(m):
    C, D, L = "Royal", "RoyalDark", "RoyalLight"
    chest = m.sphere((0, -0.35, 1.56), (0.64, 0.76, 0.68), C, segs=22, rings=14)
    hips = m.sphere((0, 0.78, 1.36), (0.56, 0.62, 0.56), C, segs=20, rings=12)
    belly = m.tube(catmull([(0, -0.2, 1.5), (0, 0.3, 1.42), (0, 0.72, 1.38)], 3),
                   [0.62, 0.6, 0.57, 0.56, 0.55, 0.54, 0.53], C, sides=16)
    npts = catmull([(0, -0.72, 1.85), (0, -1.0, 2.42), (0, -0.92, 2.96), (0, -1.08, 3.3)], 3)
    neck = m.tube(npts, taper(len(npts), 0.44, 0.27), C, sides=14)
    hc = Vector((0, -1.2, 3.42))
    skull = m.sphere(hc, (0.34, 0.42, 0.31), C, segs=18, rings=12)
    snout = m.tube(catmull([(0, -1.42, 3.42), (0, -1.72, 3.36), (0, -1.98, 3.27)], 3), taper(7, 0.25, 0.15), C,
                   sides=12, sy=0.72)
    shell = [chest, hips, belly, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -1.24, 3.42)), head_r=0.42, s=1.0, foot=(0, 0.25, 1.3, 2.05), waist_z=1.45,
              waist_c=(0, 0.2))
    # open jaws with fire in the throat
    m.tube(catmull([(0, -1.3, 3.22), (0, -1.6, 3.08), (0, -1.88, 2.98)], 3), taper(7, 0.2, 0.1), D, sides=10,
           sy=0.6)
    m.sphere((0, -1.6, 3.2), (0.15, 0.3, 0.08), "NeonOrange", rot=(-12, 0, 0), segs=12, rings=8, cls="neon")
    for sx in (-1, 1):
        fang(m, (sx * 0.12, -1.9, 3.18), (0, -0.15, -1), 0.26, 0.045, "Bone", sides=6)
        fang(m, (sx * 0.1, -1.82, 3.03), (0, -0.2, 1), 0.14, 0.032, "Bone", sides=6)
        teeth_row(m, [Vector((sx * 0.15, y, 3.22)) for y in (-1.5, -1.6, -1.7, -1.8)], (0, 0, -1), 0.08, sides=4)
        P, N = surf(ctx, (0, -1.95, 3.3), (sx * 0.5, -0.6, 0.6))
        decal(m, ctx, P, N, (0.045, 0.03), "Black", flat=0.4, lift=0.0, segs=8)
    # slit eyes under heavy brows
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 70, sx * 46)
        fierce_eye(m, ctx, P, N, 0.105, sx, iris="NeonOrange", style="slit", lid=D, fwd=0.5)
        horn(m, P + UP * 0.1 - N * 0.03 + Vector((sx * 0.05, 0, 0)), (sx * -0.3, -1, 0.2), 0.26, 0.065, D,
             curl=(0, 0, 1), amount=0.15, sides=6, n=3)
    # gold horns (the Horns trait replaces them)
    th_h, ph_h = 38, 128
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, th_h, sx * ph_h)
            horn(m, P - N * 0.05, (N * 0.4 + Vector((sx * 0.2, 1, 0.45))), 0.9, 0.13, "Gold", curl=(0, 0.3, 1),
                 amount=0.45, ridges=3, ridge_color="GoldDark", sides=9, n=4)
            P, N = head_anchor(ctx, 66, sx * 118)
            horn(m, P - N * 0.04, (N * 0.5 + Vector((sx * 0.3, 1, 0.1))), 0.48, 0.075, "Gold", curl=(0, 0, 1),
                 amount=0.2, sides=7, n=3)
    for sx in (-1, 1):                                 # cheek spikes
        for k, th in enumerate((96, 110)):
            P, N = head_anchor(ctx, th, sx * 100)
            spike(m, P - N * 0.03, (N + Vector((0, 0.9, -0.1))).normalized(), 0.065, 0.28 - 0.06 * k, D)
    # furnace chest: pale belly plates with fire glowing through the seams
    P, N = front_hit(ctx, 0, 1.5)
    decal(m, ctx, P, N, (0.4, 0.62), "NeonOrange", flat=0.1, lift=-0.01, cls="neon", segs=18)
    for z in (1.0, 1.2, 1.4, 1.6, 1.8, 2.0):
        w = 0.42 * math.sqrt(max(0.0, 1 - ((z - 1.5) / 0.68) ** 2)) + 0.05
        pts = []
        for i in range(9):
            x = -w + 2 * w * i / 8
            Q, NQ = front_hit(ctx, x, z - 0.05 * (1 - (x / w) ** 2))
            pts.append(Q + NQ * 0.04)
        m.tube(pts, [0.03, 0.06, 0.075, 0.08, 0.08, 0.08, 0.075, 0.06, 0.03], L, sides=6, sy=0.6)
    # shoulder and hip armour, with glowing seams
    for sx in (-1, 1):
        P, N = surf(ctx, (0, -0.35, 1.6), (sx, -0.2, 0.5))
        plate(m, P, N, (0.36, 0.3), D, thick=0.1, sides=6)
        plate(m, P + N * 0.08, N, (0.12, 0.12), "Gold", thick=0.05, sides=6)
        P, N = surf(ctx, (0, 0.78, 1.4), (sx, 0.1, 0.5))
        plate(m, P, N, (0.32, 0.28), D, thick=0.09, sides=6)
        neon_line(m, surf_line(ctx, (0, 0.2, 1.45), (sx, -0.3, 0.1), (sx, 0.3, -0.25), n=4, lift=0.015), 0.024,
                  "NeonOrange")
    # neck plates (always) + back plates (the Spikes trait replaces those)
    for k, i in enumerate(range(2, len(npts) - 1, 2)):
        t = (npts[i + 1] - npts[i - 1]).normalized()
        n = (Vector((0, 1, 0)) - t * t.dot(Vector((0, 1, 0)))).normalized()
        P, N = surf(ctx, npts[i], n)
        R = _frame(-t, N)
        h = 0.22 + 0.03 * k
        m.extrude([(-0.15, -0.05), (0.15, -0.05), (0.06, h * 0.6), (-0.06, h)], 0.07, D, loc=P, rot=R, bevel=0.015)
    with body_slot(m, "spine"):
        for k, y in enumerate((-0.45, -0.1, 0.25, 0.6, 0.95)):
            P, N = surf(ctx, (0, y, 1.4), (0, 0.15, 1))
            R = _frame(Vector((0, -1, 0.1 * (k - 2))), N)
            h = 0.52 - 0.06 * abs(k - 1)
            m.extrude([(-0.24, -0.08), (0.24, -0.08), (0.1, h * 0.55), (-0.1, h)], 0.09, D, loc=P, rot=R, bevel=0.02)
            m.extrude([(-0.07, h * 0.58), (0.06, h * 0.5), (-0.08, h * 0.95)], 0.11, "Gold", loc=P, rot=R, bevel=0.0)
    # powerful legs with bone claws
    for sx in (-1, 1):
        m.sphere((sx * 0.45, -0.42, 1.32), (0.32, 0.4, 0.52), C, segs=14, rings=8)
        _leg(m, (sx * 0.47, -0.46, 1.2), (sx * 0.53, -0.56, 0.64), (sx * 0.53, -0.75, 0.0), 0.25, C, toes=3,
             toe_len=0.3, claw_color="Bone", sides=10)
        m.sphere((sx * 0.45, 0.82, 1.2), (0.36, 0.52, 0.56), C, segs=14, rings=8)
        _leg(m, (sx * 0.47, 0.88, 0.98), (sx * 0.51, 1.12, 0.5), (sx * 0.5, 0.86, 0.0), 0.25, C, toes=3, toe_len=0.3,
             claw_color="Bone", sides=10)
    # big wings, half spread
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, -0.25, 1.6), (sx * 0.5, 0.15, 1))
            _dragon_wing(m, P - N * 0.08, sx, C, D, s=1.05)
    # long spiked tail sweeping round to the right, ending in a gold blade
    with body_slot(m, "tail"):
        pts = catmull([(0, 1.2, 1.35), (0, 1.7, 0.85), (0.45, 2.12, 0.38), (1.2, 2.26, 0.26), (1.85, 1.8, 0.3),
                       (2.05, 1.15, 0.42)], 3)
        n = len(pts) - 1
        radii = [0.42 * (1 - 0.86 * (i / n) ** 0.85) for i in range(n + 1)]
        tl = m.tube(pts, radii, C, sides=10)
        clamp_z(tl, 0.0)
        for i in range(2, n - 1, 2):
            t = (pts[i + 1] - pts[i - 1]).normalized()
            spike(m, pts[i] + UP * radii[i] * 0.7, (UP - t * 0.4).normalized(), radii[i] * 0.45, radii[i] * 1.1 + 0.1,
                  D)
        t = (pts[-1] - pts[-2]).normalized()
        R = _frame(t, UP)
        m.extrude([(0.0, -0.24), (0.32, -0.13), (0.55, 0.0), (0.32, 0.13), (0.0, 0.24), (0.08, 0.0)], 0.08, "Gold",
                  loc=pts[-1] - t * 0.08, rot=R, bevel=0.02)

    ctx.spine = [((0, y, 1.4), (0, 0.15, 1)) for y in (-0.3, 0.1, 0.5, 0.85)]
    ctx.back_l = ((0, 0.4, 1.4), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.4, 1.4), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.25, 1.6), (0, 0.3, 1))
    ctx.tail = ((0, 1.0, 1.35), (0, 1, 0.1))
    ctx.glow_spots = [((0, 0.0, 1.5), (-1, 0, 0.1)), ((0, 0.0, 1.5), (1, 0, 0.1)),
                      ((0, 0.6, 1.4), (-1, 0, 0.35)), ((0, 0.6, 1.4), (1, 0, 0.35))]
    ctx.horn_ang = (th_h, ph_h)
    ctx.eyes3 = [(14, 0), (22, -50), (22, 50)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (26, 0)
    return ctx


BODIES = dict(Kraken=body_kraken, Griffin=body_griffin, Hydra=body_hydra, Kitsune=body_kitsune,
              Unicorn=body_unicorn, Dragon=body_dragon)
BODY_DESC = dict(
    Kraken="Legendary, power 180 - abyssal octopus with a bone beak, hooked tentacles and glowing pink suckers",
    Griffin="Legendary, power 280 - eagle-headed lion with a hooked gold beak, big folded wings and gold talons",
    Hydra="Legendary, power 420 - three fanged serpent heads with frills and horns on a squat clawed body",
    Kitsune="Mythic, power 600 - sleek spirit fox, red war paint, three tails tipped with cyan spirit flames",
    Unicorn="Mythic, power 850 - armoured war unicorn in royal and gold barding with a crystal horn and blade mane",
    Dragon="Mythic, power 1,200 - royal-blue dragon with gold horns, a glowing furnace chest and huge wings",
)
