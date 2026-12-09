"""
Mythic bodies, part A: Dragon, Unicorn, Phoenix.

Each builder follows the BODY CONTRACT in mutant_base.py and returns a Ctx so
every trait / aura fits itself to the body.
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, face_eye, decal, cheeks,
                          smile, soft_spike, leaf_poly, clamp_z)


# --------------------------------------------------------------------------
# local helpers
# --------------------------------------------------------------------------
def _frame_y(y, z_hint):
    """Rotation with local +Y along y and local +Z as close to z_hint as possible."""
    y = Vector(y).normalized()
    z = Vector(z_hint)
    z = (z - y * z.dot(y)).normalized()
    x = y.cross(z)
    return Matrix((x, y, z)).transposed()


def _frame_z(z, y_hint):
    """Rotation with local +Z along z and local +Y as close to y_hint as possible."""
    z = Vector(z).normalized()
    y = Vector(y_hint)
    y = (y - z * y.dot(z)).normalized()
    x = y.cross(z)
    return Matrix((x, y, z)).transposed()


def _frame_x(x, z_hint):
    """Rotation with local +X along x and local +Z as close to z_hint as possible."""
    x = Vector(x).normalized()
    z = Vector(z_hint)
    z = (z - x * z.dot(x)).normalized()
    y = z.cross(x)
    return Matrix((x, y, z)).transposed()


def _flame_poly(w, h, bend=0.16, n=3):
    """Cartoon flame / flame-feather outline: round bottom at (0, 0), tip at (bend*w, h)."""
    ctrl = [(0.0, 0.0), (0.4, 0.08), (0.5, 0.34), (0.38, 0.62), (0.2 + bend * 0.5, 0.84), (bend, 1.0),
            (-0.04 + bend * 0.3, 0.82), (-0.28, 0.62), (-0.47, 0.36), (-0.4, 0.09), (0.0, 0.0)]
    pts = catmull(ctrl, n)[:-1]
    return [(p[0] * w, p[1] * h) for p in pts]


def _flame(m, base, R, w, h, col, core_col=None, depth=0.12, bend=0.16):
    """Puffy extruded flame standing on `base` in the plane of R (local Y = up the flame)."""
    m.extrude(_flame_poly(w, h, bend), depth, col, loc=base, rot=R, bevel=depth * 0.35, bseg=1)
    if core_col:
        m.extrude(_flame_poly(w * 0.5, h * 0.55, bend * 0.6), depth * 1.35, core_col,
                  loc=base + R @ Vector((bend * w * 0.12, h * 0.1, 0)), rot=R, cls="neon")


# ==========================================================================
# DRAGON - chubby baby dragon sitting up
# ==========================================================================
_DRAGON_WING = [(0.0, 0.18), (0.3, 0.42), (0.68, 0.72), (0.92, 0.88), (0.84, 0.42), (0.66, 0.52),
                (0.5, 0.16), (0.3, 0.26), (0.1, -0.08), (0.0, -0.08)]


def body_dragon(m):
    C, D, L = "Teal", "LabTealDark", "LabTealLight"
    head_c = Vector((0, -0.12, 2.5))
    shell = []
    prof = [(0, 0.03), (0.9, 0.03), (1.15, 0.15), (1.27, 0.45), (1.27, 0.85), (1.15, 1.25),
            (0.92, 1.62), (0.6, 1.9), (0.25, 2.05), (0, 2.08)]
    shell.append(m.lathe(prof, C, loc=(0, 0.15, 0), segs=24))
    shell.append(m.sphere(head_c, (0.98, 0.86, 0.84), C, segs=26, rings=14))
    shell.append(m.sphere((0, -0.86, 2.2), (0.56, 0.4, 0.36), C, segs=20, rings=10))
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=head_c, head_r=0.95, s=0.95,
              foot=(0, 0.1, 1.5, 1.45), waist_z=0.85, waist_c=(0, 0.15))
    # cream belly
    P, N = front_hit(ctx, 0, 0.92)
    bc, (brx, bry), bflat = P - N * 0.04, (0.74, 0.68), 0.18
    decal(m, ctx, bc, N, (brx, bry), "GoldLight", flat=bflat, segs=20, lift=0.0)
    Rb = align(N)
    ax, ay = Rb @ Vector((1, 0, 0)), Rb @ Vector((0, 1, 0))
    brz = max(brx, bry) * bflat
    for v in (-0.34, -0.04, 0.26):
        w = brx * math.sqrt(max(0.0, 1 - (v / bry) ** 2)) * 0.8
        pts = []
        for i in range(9):
            u = -w + 2 * w * i / 8
            h = brz * math.sqrt(max(0.0, 1 - (u / brx) ** 2 - (v / bry) ** 2))
            pts.append(bc + ax * u + ay * v + N * (h - 0.012))
        m.tube(pts, 0.032, "Gold", sides=6)
    # face
    face_eye(m, ctx, -0.4, 2.72, 0.34)
    face_eye(m, ctx, 0.4, 2.72, 0.34)
    smile(m, ctx, 2.1, 0.2, 0.07, r=0.055)
    cheeks(m, ctx, 0.72, 2.34, 0.17)
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * 0.15, 2.36)
        decal(m, ctx, P, N, (0.065, 0.05), D, flat=0.45, segs=10)
    # little nub horns (top-back of the head, clear of the trait horn spots)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 34, sx * 118)
            soft_spike(m, P - N * 0.05, (N + UP * 0.7).normalized(), 0.15, 0.4, "Cream", segs=10)
    # chubby legs, feet with toe beans
    for sx in (-1, 1):
        m.sphere((sx * 0.82, -0.3, 0.48), (0.46, 0.56, 0.44), C, segs=18, rings=10)
        m.sphere((sx * 0.62, -0.92, 0.17), (0.34, 0.44, 0.18), C, segs=16, rings=8)
        for dx in (-0.15, 0.0, 0.15):
            m.sphere((sx * 0.62 + dx, -1.3, 0.15), (0.085, 0.085, 0.07), "Cream", segs=8, rings=6)
    # stubby arms resting on the belly
    for sx in (-1, 1):
        arm = catmull([(sx * 0.85, -0.45, 1.45), (sx * 0.85, -0.85, 1.25), (sx * 0.55, -1.1, 1.08)], 3)
        m.tube(arm, [0.19, 0.18, 0.17, 0.16, 0.15, 0.15, 0.15], C, sides=10)
        m.sphere((sx * 0.5, -1.13, 1.05), 0.19, C, segs=12, rings=8)
    # small folded wings on the shoulders
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            poly = [(x * sx, y) for x, y in _DRAGON_WING]
            R = Matrix.Rotation(math.radians(sx * 40), 3, "Z") @ Matrix.Rotation(math.radians(90), 3, "X")
            root = Vector((sx * 0.55, 0.78, 1.62))
            m.extrude(poly, 0.09, L, loc=root, rot=R, bevel=0.03)
            edge = [root + R @ Vector((x * sx, y, 0)) for x, y in _DRAGON_WING[:4]]
            m.tube(edge, [0.07, 0.065, 0.055, 0.04], D, sides=8)
    # chunky tail curling round to the front
    with body_slot(m, "tail"):
        path = catmull([(0.3, 0.9, 0.55), (0.9, 1.3, 0.38), (1.45, 0.95, 0.3), (1.62, 0.2, 0.26),
                        (1.45, -0.5, 0.26), (1.1, -0.92, 0.36)], 3)
        n = len(path)
        radii = [lerp(0.42, 0.1, (i / (n - 1)) ** 0.9) for i in range(n)]
        tail = m.tube(path, radii, C, sides=12)
        clamp_z(tail, 0.02)
        soft_spike(m, path[-1] - (path[-1] - path[-2]).normalized() * 0.05, (path[-1] - path[-2]).normalized(),
                   0.12, 0.3, D, segs=10)
        for i in (3, 6, 9, 12):
            out = Vector((path[i].x, path[i].y - 0.1, 0)).normalized()
            soft_spike(m, path[i] + UP * radii[i] * 0.75, (UP + out * 0.35).normalized(), 0.1 * (1.2 - i / n),
                       0.24 * (1.2 - i / n), D, segs=8)

    ctx.spine = [((0, 0.15, 1.0), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (35, 55, 75, 95)]
    # soft back nubs (hidden inside the Spikes trait when it is shown)
    with body_slot(m, "spine"):
        for i, (core, d) in enumerate(ctx.spine):
            P, N = surf(ctx, core, d)
            f = 1.0 - 0.12 * i
            soft_spike(m, P - N * 0.04, (N + UP * 0.35).normalized(), 0.13 * f, 0.27 * f, D, segs=10)

    ctx.back_l = ((0, 0.15, 0.85), (-0.8, 0.7, 0.25))
    ctx.back_r = ((0, 0.15, 0.85), (0.8, 0.7, 0.25))
    ctx.wings = ((0, 0.15, 1.55), (0, 1, 0.3))
    ctx.tail = ((0, 0.15, 0.8), (0, 1, 0.05))
    ctx.glow_spots = [((0, 0.15, 1.0), (-1, 0.3, 0.1)), ((0, 0.15, 1.0), (1, 0.3, 0.1)),
                      ((0, 0.15, 1.3), (-0.6, 0.8, 0.25)), ((0, 0.15, 1.3), (0.6, 0.8, 0.25))]
    ctx.horn_ang = (46, 72)
    ctx.eyes3 = [(26, 0), (40, -40), (40, 40)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (6, 180)
    ctx.unicorn_ang = (34, 0)
    return ctx


# ==========================================================================
# UNICORN - pastel pony lying down, rainbow mane + tail, golden horn
# ==========================================================================
RAINBOW_PASTEL = ["Pink", "Orange", "Yellow", "SlimeMint", "Sky", "Violet"]


def body_unicorn(m):
    C, D, L = "OffWhite", "Lilac", "LilacLight"
    head_c = Vector((0, -0.8, 1.98))
    chest_c = Vector((0, -0.35, 1.0))
    shell = [m.sphere((0, 0.4, 0.74), (0.95, 1.3, 0.72), C, segs=22, rings=12, cut_below=0.03),
             m.sphere(chest_c, (0.78, 0.68, 0.78), C, segs=18, rings=10),
             m.sphere(head_c, (0.92, 0.85, 0.85), C, segs=24, rings=12),
             m.sphere((0, -1.38, 1.62), (0.55, 0.4, 0.37), L, segs=18, rings=9)]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=head_c, head_r=0.9, s=0.95,
              foot=(0, 0.3, 1.3, 1.8), waist_z=0.55, waist_c=(0, 0.35))
    # face: big lashy eyes, muzzle smile, nostrils, blush
    for sx in (-1, 1):
        r = 0.34
        c = face_eye(m, ctx, sx * 0.38, 2.08, r)
        for a, ln in ((62, 0.2), (32, 0.17)):
            ang = math.radians(a)
            base = c + FWD * (0.4 * r) + Vector((sx * math.cos(ang), 0, math.sin(ang))) * (0.92 * r)
            tip = base + Vector((sx * math.cos(ang) * 0.8, -0.2, math.sin(ang) * 0.8 + 0.35)).normalized() * ln
            m.tube([base, base.lerp(tip, 0.5) + UP * 0.02, tip], [0.035, 0.03, 0.014], "Pupil", sides=6)
    smile(m, ctx, 1.5, 0.17, 0.06, r=0.05)
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * 0.17, 1.7)
        decal(m, ctx, P, N, (0.06, 0.045), "LilacDark", flat=0.45, segs=10)
    cheeks(m, ctx, 0.66, 1.78, 0.17)
    # ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 36, sx * 100)
        d = (N + UP * 0.9).normalized()
        R = _frame_z(d, FWD)
        base = P - N * 0.05
        m.lathe([(0.24, -0.15), (0.23, 0.05), (0.16, 0.3), (0.07, 0.5), (0, 0.58)], C, loc=base, rot=R,
                scale=(1, 0.55, 1), segs=12)
        m.lathe([(0.15, -0.05), (0.14, 0.08), (0.09, 0.28), (0.03, 0.42), (0, 0.46)], "Pink",
                loc=base + R @ Vector((0, -0.07, 0.04)), rot=R, scale=(1, 0.3, 1), segs=10)
    # golden spiral horn (the UnicornHorn trait lands on the same spot)
    with body_slot(m, "forehead"):
        th, ph = 28, 0
        P, N = head_anchor(ctx, th, ph)
        d = (N * 0.6 + UP * 0.8).normalized()
        hb = P - N * 0.08
        R = align(d)
        H = 0.8
        m.lathe([(0.17, -0.06), (0.16, 0.04), (0.125, 0.25), (0.085, 0.47), (0.045, 0.66), (0, H)], "Gold",
                loc=hb, rot=R, segs=12)
        sp = []
        for i in range(21):
            t = i / 20
            h = 0.04 + 0.62 * t
            r = 0.165 * (1 - h / 0.82) + 0.012
            a = t * 2 * math.pi * 2.5
            sp.append(hb + R @ Vector((math.cos(a) * r, math.sin(a) * r, h)))
        m.tube(sp, [0.035 * (1 - 0.5 * i / 20) for i in range(21)], "GoldLight", sides=6)
    # rainbow mane: puffs along the back of the head and the neck
    with body_slot(m, "spine"):
        k = 0
        # (centre row down the back of the head, then a cascade falling over the right side of the neck)
        puffs = [(head_anchor(ctx, t, 180), 0.32) for t in (8, 34, 60, 86)]
        puffs += [(head_anchor(ctx, 52, 124), 0.3), (head_anchor(ctx, 80, 116), 0.3)]
        puffs += [(surf(ctx, chest_c, d), 0.28) for d in ((0.55, 0.45, 0.7), (0.62, 0.55, 0.35))]
        puffs += [(head_anchor(ctx, 14, s * 32), 0.22) for s in (-1, 1)]
        for (P, N), r in puffs:
            m.sphere(P + N * (r * 0.35), r, RAINBOW_PASTEL[k % 6], segs=12, rings=7)
            k += 1
    # rainbow tail
    with body_slot(m, "tail"):
        root = Vector((0, 1.55, 0.95))
        for i in range(5):
            ox = (i - 2) * 0.11
            pts = catmull([root + Vector((ox * 0.5, 0, 0)), root + Vector((ox, 0.38, 0.22)),
                           root + Vector((ox * 1.6 + 0.12, 0.72, 0.02)), root + Vector((ox * 2 + 0.4, 0.82, -0.48)),
                           root + Vector((ox * 2 + 0.72, 0.55, -0.74))], 3)
            nn = len(pts)
            m.tube(pts, [0.15 - 0.08 * j / (nn - 1) for j in range(nn)], RAINBOW_PASTEL[(i + 1) % 6], sides=7)
    # legs + golden hooves
    for sx in (-1, 1):
        leg = catmull([(sx * 0.42, -0.55, 0.42), (sx * 0.45, -0.9, 0.22), (sx * 0.46, -1.16, 0.2)], 3)
        m.tube(leg, 0.16, C, sides=10)
        m.cyl((sx * 0.46, -1.14, 0.2), 0.18, 0.16, "Gold", rot=(90, 0, 0), segs=12, bevel=0.04)
        m.sphere((sx * 0.8, 0.85, 0.48), (0.4, 0.62, 0.44), C, segs=16, rings=10)
        lower = catmull([(sx * 0.9, 0.6, 0.22), (sx * 0.95, 0.2, 0.17), (sx * 0.95, -0.1, 0.17)], 3)
        m.tube(lower, 0.14, C, sides=10)
        m.cyl((sx * 0.95, -0.08, 0.17), 0.16, 0.14, "Gold", rot=(90, 0, 0), segs=12, bevel=0.04)
    # cutie-mark stars on the haunches
    for sx, col in ((1, "Pink"), (-1, "Sky")):
        n = Vector((sx, 0, 0.25)).normalized()
        m.star(Vector((sx * 1.2, 0.85, 0.56)), 0.16, 0.05, col, r_in=0.075, rot=align(n))

    ctx.spine = [((0, y, 0.5), (0, 0.15, 1)) for y in (0.3, 0.65, 1.0, 1.3)]
    ctx.back_l = ((0, 0.7, 0.6), (-0.85, 0.1, 0.65))
    ctx.back_r = ((0, 0.7, 0.6), (0.85, 0.1, 0.65))
    ctx.wings = ((0, 0.2, 0.8), (0, 0.35, 1))
    ctx.tail = ((0, 1.0, 0.45), (0, 1, 0.05))
    ctx.glow_spots = [((0, 0.5, 0.7), (-1, 0.1, 0.2)), ((0, 0.5, 0.7), (1, 0.1, 0.2)),
                      ((0, 0.9, 0.7), (-0.7, 0.3, 0.6)), ((0, 0.9, 0.7), (0.7, 0.3, 0.6))]
    ctx.horn_ang = (42, 60)
    ctx.eyes3 = [(14, -52), (14, 52), (26, 180)]
    ctx.antenna_ang = (24, -62)
    ctx.hat_ang = (12, 180)
    ctx.unicorn_ang = (th, ph)
    return ctx


# ==========================================================================
# PHOENIX - round chick-like firebird
# ==========================================================================
def body_phoenix(m):
    C, D, L = "Orange", "OrangeDark", "Yellow"
    head_c = Vector((0, 0.05, 1.5))
    shell = [m.sphere((0, 0.05, 1.3), (1.22, 1.12, 1.26), C, segs=28, rings=16, cut_below=0.06)]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L, head_c=head_c, head_r=1.1, s=1.0,
              foot=(0, 0.05, 1.4, 1.35), waist_z=0.95, waist_c=(0, 0.05))
    # belly, face, beak
    P, N = front_hit(ctx, 0, 0.62)
    decal(m, ctx, P - N * 0.04, N, (0.66, 0.46), "GoldLight", flat=0.18, segs=20)
    face_eye(m, ctx, -0.43, 1.66, 0.36)
    face_eye(m, ctx, 0.43, 1.66, 0.36)
    cheeks(m, ctx, 0.8, 1.32, 0.18)
    P, N = front_hit(ctx, 0, 1.34)
    bd = (N + Vector((0, 0, -0.3))).normalized()
    m.lathe([(0.16, -0.08), (0.155, 0.02), (0.115, 0.11), (0.055, 0.2), (0, 0.24)], "Gold", loc=P - N * 0.06,
            rot=align(bd), segs=12)
    # crest of three flame feathers
    with body_slot(m, "hat"):
        for th, ph, w, h, col, bend in ((4, 0, 0.5, 0.95, "Red", 0.14), (20, -40, 0.38, 0.68, "Red", -0.2),
                                        (20, 40, 0.38, 0.68, "Red", 0.2)):
            P, N = head_anchor(ctx, th, ph)
            d = (N + UP * 0.9).normalized()
            R = _frame_y(d, FWD)
            _flame(m, P - N * 0.12, R, w, h, col, "Yellow", depth=0.12, bend=bend)
    # little feather wings on the sides
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            root = Vector((sx * 1.08, 0.2, 1.38))
            nrm = Vector((sx, -0.3, 0.1)).normalized()
            base = Vector((sx * 0.15, 0.45, -0.88))
            for k, (a, ln, w, col) in enumerate(((-30, 0.9, 0.24, "Red"), (0, 1.08, 0.28, D), (30, 0.88, 0.24, "Red"))):
                dvec = Matrix.Rotation(math.radians(a * sx), 3, nrm) @ base
                R = _frame_x(dvec, nrm)
                m.extrude(leaf_poly(ln, w, w, 10), 0.09 + 0.02 * k, col, loc=root + nrm * (0.03 * k), rot=R,
                          bevel=0.03)
    # fan of flame-feather tail plumes
    with body_slot(m, "tail"):
        root = Vector((0, 1.0, 1.2))
        cdir = Vector((0, 0.5, 0.866))
        axis = Vector((0, -0.866, 0.5))
        for a, ln, w, col, core in ((-62, 1.35, 0.46, "Yellow", None), (-31, 1.55, 0.5, "Red", "Yellow"),
                                    (0, 1.75, 0.56, "OrangeDark", "Yellow"), (31, 1.55, 0.5, "Red", "Yellow"),
                                    (62, 1.35, 0.46, "Yellow", None)):
            d = Matrix.Rotation(math.radians(a), 3, axis) @ cdir
            R = _frame_y(d, axis)
            off = -axis * (0.05 * abs(a) / 31)
            _flame(m, root + off - d * 0.2, R, w, ln, col, core, depth=0.12, bend=-0.12 if a > 0 else 0.12)
    # little bird feet
    for sx in (-1, 1):
        base = Vector((sx * 0.42, -0.45, 0.1))
        for a in (-30, 0, 30):
            dd = Matrix.Rotation(math.radians(a), 3, "Z") @ Vector((0, -1, 0))
            m.tube([base, base + dd * 0.22 + Vector((0, 0, -0.015)), base + dd * 0.38], [0.085, 0.08, 0.07],
                   "Gold", sides=8)

    ctx.spine = [((0, 0.05, 1.2), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (30, 50, 70, 88)]
    ctx.back_l = ((0, 0.05, 1.2), (-0.7, 0.75, 0.45))
    ctx.back_r = ((0, 0.05, 1.2), (0.7, 0.75, 0.45))
    ctx.wings = ((0, 0.05, 1.75), (0, 1, 0.35))
    ctx.tail = ((0, 0.05, 0.75), (0, 1, -0.15))
    ctx.glow_spots = [((0, 0.05, 1.0), (-1, 0.2, -0.2)), ((0, 0.05, 1.0), (1, 0.2, -0.2)),
                      ((0, 0.05, 1.6), (-0.5, 0.85, 0.2)), ((0, 0.05, 1.6), (0.5, 0.85, 0.2))]
    ctx.horn_ang = (42, 72)
    ctx.eyes3 = [(50, 0), (44, -36), (44, 36)]
    ctx.antenna_ang = (30, 0)
    ctx.hat_ang = (24, 180)
    ctx.unicorn_ang = (36, 0)
    return ctx


BODIES = dict(Dragon=body_dragon, Unicorn=body_unicorn, Phoenix=body_phoenix)
BODY_DESC = dict(
    Dragon="Tier 11 body (shop 700M) - chubby teal baby dragon with nub horns, little wings and a curled tail",
    Unicorn="MYTHIC body (rare shop restock or Robux) - pastel unicorn pony with a rainbow mane and tail and a golden horn",
    Phoenix="MYTHIC body (rare shop restock or Robux) - round orange firebird chick with a flame crest and flame tail fan",
)
