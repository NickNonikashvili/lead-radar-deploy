"""
v0.4 bodies (set c), the high tiers:
    Mythic     Thunderbird, Wyvern
    Chromatic  Prismstag, Shardback, Glasswing   (rainbow and prism light)
    Divine     Qilin, Haloray, Sunscarab          (gold and white, holy and regal)

Cool-creature style: see bodies_tier_a.py and the v0.3 section of mutant_base.py.
Every builder returns a Ctx (the BODY CONTRACT in mutant_base.py).
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, smoothstep, circle_poly, star_poly
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, front_hit, head_anchor, head_dir, decal,
                          tangent_frame, clamp_z, body_slot)
from .bodies_tier_d import _feather_wing, _wing_axes, _blade_poly, _basis, _hash, _flame_poly
from .bodies_tier_d import _flat as _pflat
from .bodies_tier_b import _wing_membrane
from .bodies_tier_e import _recolor, _smooth_poly, _mframe, _wp
from .bodies_tier_e import _flat as _mflat


# --------------------------------------------------------------------------
# shared helpers
# --------------------------------------------------------------------------
def _offset_poly(center, half):
    """Closed outline of a ribbon around a 2D polyline `center` with half widths `half` (mitred corners)."""
    c = [Vector((x, y, 0)) for x, y in center]
    n = len(c)
    left, right = [], []
    for i in range(n):
        if i == 0:
            t = (c[1] - c[0]).normalized()
            nn = Vector((-t.y, t.x, 0))
        elif i == n - 1:
            t = (c[-1] - c[-2]).normalized()
            nn = Vector((-t.y, t.x, 0))
        else:
            t0 = (c[i] - c[i - 1]).normalized()
            t1 = (c[i + 1] - c[i]).normalized()
            n0, n1 = Vector((-t0.y, t0.x, 0)), Vector((-t1.y, t1.x, 0))
            nn = (n0 + n1).normalized()
            nn = nn / max(0.35, nn.dot(n0))
        left.append(c[i] + nn * half[i])
        right.append(c[i] - nn * half[i])
    out = left + list(reversed(right))
    res = []
    for p in out:
        q = (p.x, p.y)
        if not res or (abs(res[-1][0] - q[0]) + abs(res[-1][1] - q[1])) > 1e-5:
            res.append(q)
    return res


def _bolt_poly(L, w, kinks=((0.34, 0.55), (0.6, -0.5))):
    """Lightning bolt along +x (root at 0, point at L): a zigzag ribbon tapering to a sharp tip."""
    cen = [(0.0, 0.0)] + [(L * u, w * v) for u, v in kinks] + [(L, 0.0)]
    k = len(cen)
    half = [w * 0.5 * (1 - i / (k - 1)) ** 0.75 for i in range(k)]
    half[-1] = 0.0
    return _offset_poly(cen, half)


def _jag_poly(L, w, teeth=3):
    """Jagged feather: pointed blade along +x with saw teeth on its upper edge."""
    top = []
    for i in range(teeth * 2 + 1):
        t = i / (teeth * 2)
        x = L * (0.08 + 0.8 * t)
        env = w * (0.55 + 0.45 * math.sin(math.pi * min(1.0, t * 1.1)))
        top.append((x, env * (1.0 if i % 2 == 0 else 0.45)))
    return [(0.0, -w * 0.3), (L * 0.5, -w * 0.42), (L, 0.0)] + list(reversed(top)) + [(0.0, w * 0.3)]


def _spark(m, p, r, color="NeonYellow", face=None, roll=0.0):
    """Four-point sparkle floating in the air (Neon)."""
    rot = align(face, roll) if face is not None else Matrix.Rotation(math.radians(90), 3, "X") @ \
        Matrix.Rotation(math.radians(roll), 3, "Z")
    m.extrude(star_poly(r, r * 0.22, 4, rot=90), r * 0.3, color, loc=Vector(p), rot=rot, cls="neon")


def _zap(m, a, b, r=0.035, color="NeonYellow", jit=0.22, n=4, seed=0):
    """Small crackling bolt between two points (Neon zigzag tube)."""
    a, b = Vector(a), Vector(b)
    d = b - a
    t1, t2 = tangent_frame(d.normalized())
    pts = [a]
    for i in range(1, n):
        f = i / n
        s = 1 if i % 2 else -1
        pts.append(a + d * f + (t1 * s + t2 * (_hash(i, seed) - 0.5)) * d.length * jit * 0.5)
    pts.append(b)
    m.tube(pts, taper(len(pts), r, r * 0.3), color, sides=4, cls="neon")


def _dleg(m, hip, knee, ankle, foot, r, color, shank="Gold", ring="GoldDark", claw_color="Claw", fwd=None,
          toe_len=0.28, kind="raptor", joint=None):
    """Digitigrade leg: thigh to the knee, shank down to the ankle, toes gripping the ground at `foot`.
    kind="raptor": feathered thigh, ringed scaly shank, three hooked front toes and a hind toe.
    kind="dragon": heavy scaled shin, three big clawed toes and a dew claw."""
    hip, knee, ankle, foot = Vector(hip), Vector(knee), Vector(ankle), Vector(foot)
    f0 = Vector(fwd).normalized() if fwd else FWD
    if kind == "dragon":
        d = knee - hip
        m.sphere((hip + knee) / 2, (r * 1.35, r * 1.45, d.length / 2 + r * 0.55), color, rot=align(d), segs=14,
                 rings=9)
        m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.85, r * 0.7, r * 0.55], color, sides=10)
        m.tube([ankle, ankle.lerp(foot, 0.5), foot + UP * r * 0.4], [r * 0.55, r * 0.5, r * 0.52], color, sides=10)
        for p, rr in ((knee, r * 0.9), (ankle, r * 0.58)):
            m.sphere(p, rr, joint or color, segs=10, rings=6)
        m.sphere(foot + UP * r * 0.38, (r * 0.75, r * 0.85, r * 0.48), color, segs=12, rings=7)
        side = f0.cross(UP).normalized()
        for k in range(3):
            a = (k - 1) * 0.5
            d = (f0 + side * a).normalized()
            tip = foot + d * toe_len
            tip.z = r * 0.32
            m.tube([foot + UP * r * 0.35, tip], [r * 0.4, r * 0.3], color, sides=8)
            claw(m, tip, (d - UP * 0.3).normalized(), toe_len * 0.8, r * 0.3, claw_color, sides=6)
        sp = ankle.lerp(foot, 0.3) - f0 * r * 0.4
        claw(m, sp, (-f0 - UP * 0.6).normalized(), toe_len * 0.5, r * 0.22, claw_color, sides=5)
        return
    m.tube(catmull([hip, hip.lerp(knee, 0.5) + Vector((0, -0.03, 0)), knee], 2), taper(5, r * 1.15, r * 0.8),
           color, sides=10)
    m.sphere(knee, r * 0.82, color, segs=10, rings=6)
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.62, r * 0.55, r * 0.5], shank, sides=8)
    for f in (0.3, 0.55, 0.8):
        m.torus(knee.lerp(ankle, f), r * 0.6 - 0.1 * r * f, r * 0.14, ring, rot=align(ankle - knee), segs=10,
                rsegs=4)
    m.tube([ankle, foot + UP * r * 0.35], [r * 0.5, r * 0.5], shank, sides=8)
    m.sphere(foot + UP * r * 0.35, r * 0.56, shank, segs=10, rings=6)
    for a in (-38, 0, 38, 180):
        d = Matrix.Rotation(math.radians(a), 3, "Z") @ f0
        ln = toe_len * (0.62 if a == 180 else (1.0 if a == 0 else 0.88))
        tip = foot + d * ln + UP * r * 0.22
        m.tube([foot + UP * r * 0.35, foot + d * ln * 0.5 + UP * r * 0.3, tip], [r * 0.4, r * 0.34, r * 0.28],
               shank, sides=6)
        claw(m, tip, (d - UP * 0.25).normalized(), toe_len * 0.62, r * 0.27, claw_color, bend=(0, 0, -1), sides=5)


def _leg(m, hip, knee, ankle, foot, r, color, low=None, hoof="Crystal", hoof_glow=None, cuff=None, sides=10,
         kind="hoof", nail="BoneDark"):
    """kind="hoof": slender hoofed leg: upper leg to the knee (or hock), cannon bone to the fetlock (ankle),
    short pastern and a faceted hoof standing on the ground at `foot`.
    kind="stomp": thick pillar leg of a heavy beast, a broad round foot with blunt nails."""
    hip, knee, ankle, foot = Vector(hip), Vector(knee), Vector(ankle), Vector(foot)
    low = low or color
    if kind == "stomp":
        d = knee - hip
        m.sphere((hip + knee) / 2, (r * 1.15, r * 1.2, d.length / 2 + r * 0.45), color, rot=align(d), segs=14,
                 rings=8)
        m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.9, r * 0.82, r * 0.86], low, sides=12)
        m.sphere(knee, r * 0.9, low, segs=12, rings=7)
        m.lathe([(r * 1.08, 0.0), (r * 1.12, r * 0.12), (r * 1.0, r * 0.42), (r * 0.86, (ankle.z - foot.z) * 1.05)],
                low, loc=foot, segs=14, cap_top=False)
        f0 = Vector((foot.x - hip.x * 0.0, -1.0, 0.0)).normalized() if True else FWD
        for k in range(4):
            a = math.radians((k - 1.5) * 34)
            d = Vector((math.sin(a) + (0.25 if foot.x > 0 else -0.25), -math.cos(a), 0)).normalized()
            m.sphere(foot + d * r * 1.02 + UP * r * 0.2, (r * 0.26, r * 0.3, r * 0.22), nail, rot=align(d) @
                     Matrix.Rotation(math.radians(90), 3, "X"), segs=8, rings=5)
        if cuff:
            m.torus(ankle.lerp(knee, 0.15), r * 0.9, r * 0.14, cuff, rot=align(knee - ankle), segs=14, rsegs=4)
        return
    m.tube(catmull([hip, hip.lerp(knee, 0.5), knee], 2), taper(5, r, r * 0.62), color, sides=sides)
    m.sphere(knee, r * 0.62, color, segs=8, rings=5)
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.52, r * 0.44, r * 0.46], low, sides=sides)
    m.sphere(ankle, r * 0.52, low, segs=8, rings=5)
    top = foot + UP * r * 0.95
    m.tube([ankle, top], [r * 0.44, r * 0.5], low, sides=sides)
    if cuff:
        m.torus(ankle.lerp(top, 0.2), r * 0.5, r * 0.13, cuff, rot=align(top - ankle), segs=12, rsegs=4)
    m.lathe([(r * 0.62, 0.0), (r * 0.7, r * 0.1), (r * 0.56, r * 0.75), (r * 0.4, r * 1.0), (0.0, r * 1.02)], hoof,
            loc=foot, segs=6, smooth=False)
    if hoof_glow:
        m.torus(foot + UP * r * 0.82, r * 0.47, r * 0.09, hoof_glow, segs=12, rsegs=4, cls="neon")


def _leaf_ear(m, base, sx, color, inner, L=0.5, w=0.2, up=0.35, back=0.25):
    """Broad leaf-shaped deer ear sticking out sideways, its opening turned forward."""
    out = Vector((sx, back, up)).normalized()
    fwd = (FWD - out * FWD.dot(out)).normalized()
    side = fwd.cross(out).normalized()
    M = Matrix((out, side, fwd)).transposed()
    m.extrude(leaf_poly(L, w * 0.5, w * 0.5, n=8), 0.06, color, loc=Vector(base), rot=M, bevel=0.015)
    m.extrude(leaf_poly(L * 0.78, w * 0.3, w * 0.3, n=6), 0.03, inner, loc=Vector(base) + out * L * 0.1 + fwd * 0.03,
              rot=M)


RAINBOW = ["NeonPink", "NeonOrange", "NeonYellow", "NeonMint", "NeonCyan", "NeonPurple"]


def _crystal_antler(m, base, sx, s=1.0):
    """Huge branching crystal antler: a pale faceted beam whose tines split into the colours of the rainbow."""
    base = Vector(base)
    ctrl = [base, base + Vector((sx * 0.36, 0.1, 0.36)) * s, base + Vector((sx * 0.78, 0.2, 0.66)) * s,
            base + Vector((sx * 1.08, 0.42, 0.92)) * s, base + Vector((sx * 1.18, 0.72, 1.12)) * s]
    pts = catmull(ctrl, 3)
    n = len(pts) - 1
    m.tube(pts, taper(n + 1, 0.1 * s, 0.03 * s), "CrystalDark", sides=6, sharp=30)
    m.tube(pts[1:-1], taper(n - 1, 0.035 * s, 0.012 * s), "NeonWhite", sides=5, cls="neon")
    m.torus(pts[0] + (pts[1] - pts[0]) * 0.3, 0.11 * s, 0.035 * s, "SpiritDark", rot=align(pts[1] - pts[0]),
            segs=12, rsegs=5)
    # tines: (fraction along the beam, direction, length) - each its own colour
    tines = [(0.18, (sx * 0.1, -1.0, 0.5), 0.58), (0.38, (sx * 0.3, -0.6, 1.0), 0.72),
             (0.56, (sx * 0.15, -0.3, 1.0), 0.7),
             (0.72, (sx * 0.7, -0.05, 0.9), 0.6), (0.86, (sx * 0.05, 0.2, 1.0), 0.55)]
    for k, (f, d, ln) in enumerate(tines):
        i = min(n - 1, int(f * n))
        q = pts[i]
        d = Vector(d).normalized()
        sub = catmull([q, q + d * ln * 0.5 * s + UP * 0.05 * s, q + d * ln * s + UP * 0.12 * s], 2)
        m.tube(sub[:3], [0.07 * s * (1 - 0.12 * k), 0.055 * s, 0.05 * s], "CrystalDark", sides=6, sharp=30)
        tip_d = (sub[-1] - sub[2]).normalized()
        m.crystal(sub[2] - tip_d * 0.02 * s, 0.065 * s * (1 - 0.1 * k), (sub[-1] - sub[2]).length + 0.18 * s,
                  RAINBOW[k], rot=align(tip_d, 15 * k), sides=6, tip=0.42, cls="neon")
    td = (pts[-1] - pts[-3]).normalized()
    m.crystal(pts[-2], 0.05 * s, 0.4 * s, RAINBOW[5], rot=align(td, 20), sides=6, tip=0.45, cls="neon")
    return pts


def _ground(m, start=0):
    """Nothing may poke below the ground plane."""
    for ob in m.parts[start:]:
        clamp_z(ob, 0.0)


# ==========================================================================
# THUNDERBIRD (Mythic, power 1,500): storm eagle, lightning-bolt wings, jagged crest
# ==========================================================================
def body_thunderbird(m):
    n0 = len(m.parts)
    C, D, L = "Royal", "RoyalDark", "RoyalLight"
    Y = "NeonYellow"
    torso = m.sphere((0, 0.18, 1.55), (0.6, 0.76, 0.74), C, rot=(-30, 0, 0), segs=22, rings=12)
    breast = m.sphere((0, -0.22, 1.82), (0.5, 0.42, 0.58), C, rot=(-16, 0, 0), segs=18, rings=10)
    neck = m.tube(catmull([(0, -0.22, 2.02), (0, -0.4, 2.42), (0, -0.5, 2.72)], 3), taper(7, 0.38, 0.27), C,
                  sides=14)
    head_c = Vector((0, -0.56, 2.94))
    head = m.sphere(head_c, (0.27, 0.35, 0.26), C, segs=18, rings=12)
    for v in head.data.vertices:                     # flat brow, a heavier jaw line
        if v.co.z > head_c.z + 0.12:
            v.co.z = head_c.z + 0.12 + (v.co.z - head_c.z - 0.12) * 0.45
    shell = [torso, breast, neck, head]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=head_c, head_r=0.44, s=1.0, foot=(0, 0.05, 1.05, 1.15), waist_z=1.4, waist_c=(0, 0.15))
    # hooked gold beak
    up_b = catmull([(0, -0.8, 3.0), (0, -1.02, 2.99), (0, -1.18, 2.9), (0, -1.22, 2.72)], 2)
    m.tube(up_b, [0.15, 0.135, 0.11, 0.075, 0.045, 0.02, 0.0], "Gold", sides=10, sx=0.85)
    m.tube([Vector((0, -0.76, 2.86)), Vector((0, -0.92, 2.83)), Vector((0, -1.04, 2.82))], [0.09, 0.06, 0.0],
           "GoldDark", sides=8)
    m.sphere((0, -0.8, 2.97), (0.15, 0.09, 0.12), "GoldDark", segs=10, rings=6)
    for sx in (-1, 1):
        m.sphere((sx * 0.07, -0.98, 3.04), (0.025, 0.035, 0.018), "Black", segs=6, rings=4)
    # glowing eyes under a heavy storm brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 78, sx * 48)
        decal(m, ctx, P + N * 0.005 + Vector((0, 0.04, -0.02)), N, (0.16, 0.12), L, flat=0.25, lift=0.0, segs=12)
        fierce_eye(m, ctx, P, N, 0.1, sx, iris=Y, style="glow", lid=D, fwd=0.5, tilt=24)
        b0 = P + Vector((-sx * 0.08, -0.06, 0.07))
        bp = catmull([b0, P + Vector((sx * 0.03, 0.0, 0.11)), P + Vector((sx * 0.12, 0.14, 0.13)),
                      P + Vector((sx * 0.16, 0.3, 0.08))], 2)
        m.tube(bp, [0.04, 0.05, 0.055, 0.052, 0.045, 0.03, 0.0], D, sides=6)
        mask = [P + N * 0.01 + Vector((sx * 0.03, 0.06, -0.04)), P + Vector((sx * 0.08, 0.2, -0.06)),
                P + Vector((sx * 0.1, 0.38, -0.14))]
        neon_line(m, mask, 0.022, Y)
    # cheek and throat feathers: light, sharp, swept back
    for sx in (-1, 1):
        for k, (th, ph, ln) in enumerate(((104, 62, 0.32), (96, 92, 0.36), (112, 100, 0.3), (88, 118, 0.3))):
            P, N = head_anchor(ctx, th, sx * ph)
            fd = (N * 0.3 + Vector((sx * 0.15, 0.8, -0.35))).normalized()
            _pflat(m, _blade_poly(ln, 0.12), 0.03, L if k % 2 == 0 else "Lunar", P - N * 0.03, fd,
                   N.cross(fd).normalized())
    # crest of jagged storm feathers (the hat traits replace it)
    with body_slot(m, "hat"):
        for k, (th, ln, w) in enumerate(((10, 0.82, 0.2), (30, 0.95, 0.22), (52, 0.82, 0.2), (74, 0.62, 0.17))):
            P, N = surf(ctx, head_c, head_dir(th, 180) * 0.7 + UP * 0.3)
            d = (UP * (0.9 - 0.18 * k) + Vector((0, 1, 0)) * (0.55 + 0.2 * k)).normalized()
            _pflat(m, _jag_poly(ln, w), 0.05, D if k % 2 else C, P - N * 0.05, d, d.cross(SIDE).normalized() * -1,
                   bevel=0.01)
            if k == 1:
                _pflat(m, _bolt_poly(ln * 0.62, w * 0.7), 0.08, Y, P - N * 0.02 + d * ln * 0.32, d,
                       d.cross(SIDE).normalized() * -1, cls="neon")
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 34, sx * 118)
            d = (UP * 0.55 + Vector((sx * 0.45, 0.8, 0))).normalized()
            _pflat(m, _jag_poly(0.6, 0.16, teeth=2), 0.04, L, P - N * 0.04, d, d.cross(N).normalized(), bevel=0.01)
    # flank and shoulder feathers: overlapping dark blades
    for sx in (-1, 1):
        for row, (z, angs) in enumerate(((1.95, (70, 100, 130)), (1.68, (60, 88, 116, 144)),
                                         (1.4, (66, 94, 122, 150)), (1.14, (80, 110, 140)))):
            for j, a in enumerate(angs):
                t = math.radians(a)
                d = Vector((sx * math.sin(t), -math.cos(t), 0.0))
                P, N = surf(ctx, (0, 0.15, z), d)
                fd = (Vector((0, 0.45, -1)) - N * Vector((0, 0.45, -1)).dot(N)).normalized()
                _pflat(m, _blade_poly(0.36, 0.22, tip=0.64), 0.03, D if (row + j) % 2 else C,
                       P + N * (0.008 + 0.006 * row), fd, N.cross(fd).normalized())
    # storm ruff: dark sharp feathers round the base of the neck
    for k in range(9):
        a = math.radians(-160 + k * 40)
        d = Vector((math.cos(a), math.sin(a) * 0.8 - 0.1, 0.15))
        P, N = surf(ctx, (0, -0.3, 2.22), d)
        fd = (N * 0.45 + Vector((0, 0.55, -0.6))).normalized()
        _pflat(m, _blade_poly(0.5, 0.18), 0.035, D if k % 2 else C, P - N * 0.04, fd, N.cross(fd).normalized())
    # breast armoured in rows of light feathers, with a lightning bolt sigil
    for row, (z, xs) in enumerate(((2.02, (-0.13, 0.13)), (1.82, (-0.24, 0.0, 0.24)), (1.6, (-0.14, 0.14)),
                                   (1.38, (-0.22, 0.0, 0.22)), (1.18, (-0.1, 0.1)))):
        for j, x in enumerate(xs):
            P, N = front_hit(ctx, x, z)
            fd = -UP - N * (-UP).dot(N)
            fd = (fd.normalized() + N * 0.05).normalized()
            _pflat(m, _blade_poly(0.34, 0.24, tip=0.62), 0.03, L, P + N * (0.005 + 0.01 * row), fd,
                   N.cross(fd).normalized())
    P, N = front_hit(ctx, 0.02, 1.62)
    bd = (Vector((0.25, 0, -1)) - N * Vector((0.25, 0, -1)).dot(N)).normalized()
    _pflat(m, _bolt_poly(0.78, 0.3), 0.06, Y, P + N * 0.1 - bd * 0.36, bd, N.cross(bd).normalized(), cls="neon")
    # legs: feathered thighs, gold scaled shanks, black talons
    for sx in (-1, 1):
        tc = Vector((sx * 0.3, 0.08, 1.0))
        m.sphere(tc, (0.27, 0.3, 0.34), C, segs=12, rings=8)
        for j, a in enumerate((-150, -110, -70, -30, 10, 50)):
            t = math.radians(a)
            o = Vector((math.cos(t) * sx, math.sin(t), 0))
            fd = (-UP + o * 0.3).normalized()
            _pflat(m, _blade_poly(0.42, 0.17), 0.03, D if j % 2 else C, tc + o * 0.23 - UP * 0.12, fd,
                   o.cross(fd).normalized())
        _dleg(m, (sx * 0.3, 0.06, 0.92), (sx * 0.32, 0.0, 0.7), (sx * 0.34, -0.1, 0.16), (sx * 0.34, -0.14, 0.0),
              0.12, C, fwd=(sx * 0.12, -1, 0))
    # storm wings spread wide and high, a big lightning bolt across each (the Wings traits replace them)
    with body_slot(m, "wings"):
        arm = [(0.0, 0.0), (0.55, 0.48), (1.05, 0.92), (1.36, 1.3), (1.46, 1.5)]
        fingers = [(1.0, 80, 0.78, 0.16), (0.96, 64, 0.9, 0.17), (0.92, 48, 0.96, 0.18), (0.88, 32, 0.96, 0.19),
                   (0.84, 16, 0.94, 0.2)]
        second = [(0.78, -4, 0.98, 0.34), (0.69, -20, 1.06, 0.36), (0.6, -35, 1.12, 0.37), (0.5, -49, 1.14, 0.37),
                  (0.4, -62, 1.12, 0.37), (0.3, -74, 1.06, 0.36), (0.2, -85, 0.98, 0.35), (0.1, -95, 0.88, 0.33),
                  (0.02, -104, 0.76, 0.3)]
        cov = [(0.92, 40, 0.48, 0.2), (0.8, 14, 0.55, 0.24), (0.67, -10, 0.58, 0.25), (0.54, -32, 0.56, 0.25),
               (0.41, -52, 0.54, 0.24), (0.28, -70, 0.5, 0.23), (0.15, -86, 0.45, 0.22), (0.03, -100, 0.4, 0.2)]
        S = 0.77
        for sx in (-1, 1):
            P, N = surf(ctx, (0, 0.12, 1.95), (sx * 0.6, 1, 0.45))
            root = P + N * 0.02
            ex, ey = _wing_axes(sx, back=0.14, lift=0.0, tilt=0.18)
            ez = ex.cross(ey).normalized()
            fz = ez if ez.y < 0 else -ez
            wpts, at = _feather_wing(m, root, ex, ey, arm, [(fingers + second, [D, C], -0.02),
                                                            (cov, [C, L], 0.015)], S, D, arm_r=0.11)
            W = lambda x, y, z=0.0: root + (ex * x + ey * y) * S + fz * z  # noqa: E731
            # the big bolt striking down across the secondaries
            p = at(0.74)
            bd = (ex * math.cos(math.radians(-62)) + ey * math.sin(math.radians(-62))).normalized()
            _pflat(m, _bolt_poly(1.45 * S, 0.5 * S, kinks=((0.3, 0.7), (0.55, -0.6), (0.78, 0.35))), 0.13, Y,
                   W(p.x, p.y) + bd * 0.08, bd, ez.cross(bd).normalized(), cls="neon")
            m.sphere(root, 0.17, C, segs=10, rings=6)
            # sparks crackling round the wingtips
            tp = at(1.0)
            for j, (dx, dy, r) in enumerate(((0.45, 1.0, 0.14), (0.8, 0.6, 0.11), (0.05, 1.22, 0.1),
                                             (0.92, 0.05, 0.09))):
                _spark(m, W(tp.x + dx, tp.y + dy, 0.12), r, Y, face=fz, roll=25 * j)
            _zap(m, W(tp.x + 0.25, tp.y + 1.05, 0.1), W(tp.x + 0.72, tp.y + 0.8, 0.1), 0.032, Y, seed=sx + 3)
            _zap(m, W(tp.x + 0.85, tp.y + 0.35, 0.1), W(tp.x + 0.9, tp.y - 0.2, 0.1), 0.028, Y, seed=sx + 7)
    # fanned tail of broad feathers with a bolt band (the Tail traits replace it)
    with body_slot(m, "tail"):
        rump = Vector((0, 0.72, 1.12))
        for k in range(7):
            a = math.radians(-90 + (k - 3) * 17)
            fx = (Vector((math.cos(a) * 0.55, 0.9, -0.42))).normalized()
            fx = Vector((math.sin(math.radians((k - 3) * 17)) * 0.7, 0.8, -0.5)).normalized()
            fy = UP.cross(fx).normalized()
            fy = (fy - fx * fy.dot(fx)).normalized()
            ln = 1.05 - 0.05 * abs(k - 3)
            _pflat(m, _blade_poly(ln, 0.3, tip=0.7), 0.04, D if k % 2 else C, rump + UP * 0.005 * k, fx, fy,
                   bevel=0.008)
            _pflat(m, _bolt_poly(ln * 0.5, 0.18), 0.09, Y, rump + fx * ln * 0.42, fx, fy, cls="neon")
        m.sphere(rump + Vector((0, -0.02, 0.04)), (0.3, 0.26, 0.2), C, segs=12, rings=8)
    _ground(m, n0)
    ctx.spine = [((0, 0.12, 1.55), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (15, 40, 65, 90)]
    ctx.back_l = ((0, 0.12, 1.55), (-0.7, 0.75, 0.4))
    ctx.back_r = ((0, 0.12, 1.55), (0.7, 0.75, 0.4))
    ctx.wings = ((0, 0.12, 1.88), (0, 1, 0.4))
    ctx.tail = ((0, 0.28, 1.15), (0, 1, -0.35))
    ctx.glow_spots = [((0, 0.12, 1.5), (-1, 0.0, -0.1)), ((0, 0.12, 1.5), (1, 0.0, -0.1)),
                      ((0, 0.12, 1.65), (-0.6, 0.8, 0.3)), ((0, 0.12, 1.65), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (36, 56)
    ctx.eyes3 = [(22, 0), (32, -45), (32, 45)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (30, 0)
    return ctx


# ==========================================================================
# WYVERN (Mythic, power 2,000): two-legged dragon, wing-arms, horned crest, barbed tail, glowing throat
# ==========================================================================
def body_wyvern(m):
    n0 = len(m.parts)
    C, D, L = "Frond", "FrondDark", "Moss"
    B, W, G = "MossLight", "FrondDark", "NeonMint"
    torso = m.sphere((0, 0.12, 1.78), (0.52, 0.78, 0.6), C, rot=(-24, 0, 0), segs=22, rings=12)
    hips = m.sphere((0, 0.55, 1.55), (0.46, 0.5, 0.48), C, segs=18, rings=10)
    npts = catmull([(0, -0.42, 2.12), (0, -0.74, 2.6), (0, -0.74, 3.1), (0, -0.9, 3.4)], 3)
    neck = m.tube(npts, taper(len(npts), 0.4, 0.22), C, sides=14)
    hc = Vector((0, -1.0, 3.52))
    skull = m.sphere(hc, (0.26, 0.34, 0.24), C, segs=18, rings=12)
    snout = m.tube(catmull([(0, -1.2, 3.52), (0, -1.46, 3.46), (0, -1.7, 3.36)], 3), taper(7, 0.22, 0.12), C,
                   sides=12, sy=0.7)
    shell = [torso, hips, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc + Vector((0, -0.04, 0.0)), head_r=0.4, s=0.95, foot=(0, 0.2, 1.1, 1.25), waist_z=1.7,
              waist_c=(0, 0.2))
    # jaws: open lower jaw with mint fire in the throat, fangs
    m.tube(catmull([(0, -1.08, 3.3), (0, -1.36, 3.18), (0, -1.6, 3.1)], 3), taper(7, 0.17, 0.08), D, sides=10,
           sy=0.6)
    m.sphere((0, -1.36, 3.3), (0.12, 0.26, 0.06), G, rot=(-12, 0, 0), segs=12, rings=8, cls="neon")
    for sx in (-1, 1):
        fang(m, (sx * 0.1, -1.62, 3.3), (0, -0.15, -1), 0.2, 0.036, "Bone", sides=6)
        fang(m, (sx * 0.08, -1.54, 3.14), (0, -0.2, 1), 0.11, 0.026, "Bone", sides=5)
        teeth_row(m, [Vector((sx * 0.13, y, 3.33)) for y in (-1.26, -1.36, -1.46)], (0, 0, -1), 0.06, sides=4)
        P, N = surf(ctx, (0, -1.66, 3.42), (sx * 0.5, -0.6, 0.6))
        decal(m, ctx, P, N, (0.035, 0.022), "Black", flat=0.4, lift=0.0, segs=8)
    # slit eyes under bony brows, cheek spikes
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 72, sx * 50)
        fierce_eye(m, ctx, P, N, 0.085, sx, iris=G, style="slit", lid=D, fwd=0.5, tilt=20)
        horn(m, P + UP * 0.08 - N * 0.03 + Vector((sx * 0.04, 0, 0)), (sx * -0.25, -1, 0.25), 0.22, 0.055, D,
             curl=(0, 0, 1), amount=0.15, sides=6, n=3)
        for k, th in enumerate((96, 108)):
            P, N = head_anchor(ctx, th, sx * 104)
            spike(m, P - N * 0.03, (N + Vector((0, 0.9, -0.15))).normalized(), 0.055, 0.26 - 0.06 * k, B)
    # horned crest: a crown of swept-back horns (the Horns traits replace it)
    th_h, ph_h = 34, 140
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            for k, (th, ph, ln, r) in enumerate(((th_h, ph_h, 0.82, 0.1), (56, 120, 0.6, 0.075),
                                                 (76, 112, 0.42, 0.06))):
                P, N = head_anchor(ctx, th, sx * ph)
                horn(m, P - N * 0.04, (N * 0.35 + Vector((sx * 0.25, 1, 0.42 - 0.12 * k))), ln, r, "Bone",
                     curl=(0, 0.2, 1), amount=0.35, ridges=2 if k == 0 else 0, ridge_color="BoneDark", sides=8, n=3)
        P, N = head_anchor(ctx, 18, 180)
        horn(m, P - N * 0.04, (0, 1, 0.75), 0.62, 0.085, "Bone", curl=(0, 0.3, 1), amount=0.3, sides=7, n=3)
    # glowing mint throat: light belly scutes over a neon glow, from the chin down to the chest
    for k, i in enumerate(range(1, len(npts) - 1)):
        t = (npts[i + 1] - npts[i - 1]).normalized()
        dn = (Vector((0, -1, -0.2)) - t * t.dot(Vector((0, -1, -0.2)))).normalized()
        P, N = surf(ctx, npts[i], dn)
        m.sphere(P - N * 0.06, (0.17, 0.2, 0.1), G, rot=_basis(N.cross(t), t) if False else align(N),
                 segs=10, rings=6, cls="neon")
        if k % 2 == 0:
            plate(m, P + N * 0.02, N, (0.2, 0.07), B, thick=0.05, sides=6, roll=0)
    for z in (1.5, 1.7, 1.9, 2.1):
        w = 0.32 * math.sqrt(max(0.0, 1 - ((z - 1.8) / 0.55) ** 2)) + 0.06
        pts = []
        for i in range(7):
            x = -w + 2 * w * i / 6
            Q, NQ = front_hit(ctx, x, z - 0.04 * (1 - (x / w) ** 2))
            pts.append(Q + NQ * 0.03)
        m.tube(pts, [0.03, 0.055, 0.065, 0.065, 0.065, 0.055, 0.03], B, sides=6, sy=0.6)
    P, N = front_hit(ctx, 0, 1.8)
    decal(m, ctx, P, N, (0.3, 0.42), G, flat=0.1, lift=-0.015, cls="neon", segs=16)
    # back ridge of dark spines down the neck
    for k, i in enumerate(range(2, len(npts) - 1, 2)):
        t = (npts[i + 1] - npts[i - 1]).normalized()
        n = (Vector((0, 1, 0.3)) - t * t.dot(Vector((0, 1, 0.3)))).normalized()
        P, N = surf(ctx, npts[i], n)
        spike(m, P - N * 0.03, (N + Vector((0, 0.6, 0.2))).normalized(), 0.07, 0.24 + 0.02 * k, D, sides=4)
    # back plates (the Spikes / Mane traits replace them)
    with body_slot(m, "spine"):
        for k, y in enumerate((-0.25, 0.08, 0.4, 0.72)):
            P, N = surf(ctx, (0, y, 1.6), (0, 0.2, 1))
            R = _basis(Vector((0, -1, 0.15 * (k - 1.5))), N)
            h = 0.48 - 0.07 * k
            _pflat(m, [(-0.22, -0.08), (0.22, -0.08), (0.08, h * 0.55), (-0.1, h)], 0.08, D, P - N * 0.03,
                   Vector((0, -1, 0)), N, bevel=0.02)
            _pflat(m, [(-0.06, h * 0.5), (0.05, h * 0.45), (-0.08, h * 0.9)], 0.1, G, P - N * 0.03,
                   Vector((0, -1, 0)), N, cls="neon")
    # strong digitigrade legs with big talons
    for sx in (-1, 1):
        _dleg(m, (sx * 0.44, 0.45, 1.42), (sx * 0.56, -0.08, 0.92), (sx * 0.56, 0.42, 0.34), (sx * 0.56, 0.0, 0.0),
              0.22, C, claw_color="Bone", fwd=(sx * 0.15, -1, 0), toe_len=0.34, kind="dragon", joint=D)
    # wing-arms raised half open: arm bones, thumb claws, long finger bones, membrane (Wings traits replace them)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            sh = Vector((sx * 0.44, -0.08, 2.18))
            el = Vector((sx * 1.0, 0.12, 2.72))
            wr = Vector((sx * 1.42, -0.05, 3.42))
            tips = [Vector((sx * 2.08, 0.3, 3.08)), Vector((sx * 2.08, 0.62, 2.0)), Vector((sx * 1.68, 0.85, 1.05))]
            mids = [wr.lerp(tips[0], 0.5) + Vector((0, -0.05, 0.2)),
                    wr.lerp(tips[1], 0.5) + Vector((sx * 0.14, 0, 0.1)),
                    wr.lerp(tips[2], 0.5) + Vector((sx * 0.16, 0.0, 0.0))]
            hip = Vector((sx * 0.46, 0.7, 1.5))
            ctrls = [[wr, mids[k], tips[k]] for k in range(3)]
            ctrls.append([wr, wr.lerp(hip, 0.5) + Vector((sx * 0.14, 0.12, 0)), hip])
            ctrls.append([wr, el, sh])
            _wing_membrane(m, ctrls, [0.18, 0.2, 0.18, 0.0], W, thick=0.05)
            m.tube([sh, sh.lerp(el, 0.5), el], [0.16, 0.13, 0.11], C, sides=10)
            m.tube([el, el.lerp(wr, 0.5), wr], [0.11, 0.09, 0.08], C, sides=10)
            m.sphere(el, 0.12, C, segs=10, rings=6)
            m.sphere(wr, 0.1, D, segs=10, rings=6)
            for k in range(3):
                m.tube([wr, mids[k], tips[k]], [0.06, 0.045, 0.022], B, sides=6)
                m.sphere(mids[k], 0.05, B, segs=8, rings=4)
                neon_line(m, [wr.lerp(mids[k], 0.3) + Vector((0, -0.04, 0)), mids[k] + Vector((0, -0.04, 0)),
                              mids[k].lerp(tips[k], 0.7) + Vector((0, -0.04, 0))], 0.018, G)
            thumb = wr + Vector((sx * 0.04, -0.14, 0.1))
            m.tube([wr, thumb], [0.07, 0.055], D, sides=6)
            claw(m, thumb, (sx * 0.1, -0.6, 0.6), 0.3, 0.06, "Bone", bend=(0, -1, -0.4))
            claw(m, tips[0], (sx * 0.8, -0.1, -0.3), 0.18, 0.035, "Bone")
            spike(m, el + Vector((0, 0.05, 0.08)), (sx * 0.3, 0.6, 0.6), 0.05, 0.22, "Bone", sides=4)
    # long barbed tail curling round to the right (the Tail traits replace it)
    with body_slot(m, "tail"):
        pts = catmull([(0, 0.9, 1.6), (0, 1.4, 1.2), (0.3, 1.85, 0.7), (0.95, 2.05, 0.4), (1.5, 1.7, 0.42),
                       (1.75, 1.15, 0.62)], 3)
        n = len(pts) - 1
        radii = [0.34 * (1 - 0.85 * (i / n) ** 0.8) for i in range(n + 1)]
        tl = m.tube(pts, radii, C, sides=10)
        clamp_z(tl, 0.0)
        for i in range(2, n - 1, 2):
            t = (pts[i + 1] - pts[i - 1]).normalized()
            spike(m, pts[i] + UP * radii[i] * 0.7, (UP - t * 0.45).normalized(), radii[i] * 0.4,
                  radii[i] * 0.9 + 0.08, D)
            if i % 4 == 0:
                q = pts[i] - UP * radii[i] * 0.55
                m.sphere(q, (radii[i] * 0.6, radii[i] * 0.6, radii[i] * 0.3), B, rot=align(t), segs=8, rings=5)
        t = (pts[-1] - pts[-2]).normalized()
        R = _basis(t, UP)
        _pflat(m, [(0.0, -0.08), (0.12, -0.3), (0.2, -0.12), (0.52, 0.0), (0.2, 0.12), (0.12, 0.3), (0.0, 0.08)],
               0.08, "Bone", pts[-1] - t * 0.06, t, UP, bevel=0.015)
        _pflat(m, [(0.08, -0.05), (0.36, 0.0), (0.08, 0.05)], 0.11, G, pts[-1] - t * 0.04, t, UP, cls="neon")
        for k in (-1, 1):
            spike(m, pts[-3], (t * 0.5 + t.cross(UP) * k).normalized(), 0.05, 0.22, "Bone", sides=4)
    _ground(m, n0)
    ctx.spine = [((0, y, 1.7), (0, 0.15, 1)) for y in (-0.3, 0.05, 0.4, 0.75)]
    ctx.back_l = ((0, 0.35, 1.7), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.35, 1.7), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.05, 1.95), (0, 0.4, 1))
    ctx.tail = ((0, 0.75, 1.6), (0, 1, -0.05))
    ctx.glow_spots = [((0, 0.0, 1.75), (-1, 0, 0.0)), ((0, 0.0, 1.75), (1, 0, 0.0)),
                      ((0, 0.5, 1.6), (-1, 0, 0.35)), ((0, 0.5, 1.6), (1, 0, 0.35))]
    ctx.horn_ang = (th_h, ph_h)
    ctx.eyes3 = [(16, 0), (24, -50), (24, 50)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (24, 0)
    return ctx


# ==========================================================================
# PRISMSTAG (Chromatic, power 2,800): white stag, rainbow crystal antlers, prism hooves, glowing rune
# ==========================================================================
def body_prismstag(m):
    n0 = len(m.parts)
    C, D, L = "Spirit", "SpiritDark", "Steed"
    chest = m.sphere((0, -0.44, 1.62), (0.44, 0.6, 0.53), C, segs=20, rings=12)
    hips = m.sphere((0, 0.58, 1.64), (0.4, 0.5, 0.45), C, segs=20, rings=12)
    barrel = m.tube(catmull([(0, -0.25, 1.6), (0, 0.15, 1.55), (0, 0.5, 1.6)], 3),
                    [0.46, 0.43, 0.4, 0.39, 0.4, 0.42, 0.43], C, sides=16)
    npts = catmull([(0, -0.7, 1.82), (0, -0.95, 2.28), (0, -1.04, 2.66)], 3)
    neck = m.tube(npts, taper(len(npts), 0.36, 0.21), C, sides=14)
    hc = Vector((0, -1.1, 2.8))
    skull = m.sphere(hc, (0.23, 0.29, 0.23), C, segs=18, rings=12)
    muzzle = m.tube(catmull([(0, -1.26, 2.75), (0, -1.5, 2.6), (0, -1.68, 2.48)], 3), taper(7, 0.17, 0.11), C,
                    sides=12, sy=0.9)
    shell = [chest, hips, barrel, neck, skull, muzzle]
    for ob in (chest, hips, barrel, neck):            # a soft lavender saddle over the back and neck
        _recolor(ob, lambda c, nn: D if nn.z > 0.62 else None)
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc + Vector((0, -0.04, 0.0)), head_r=0.38, s=0.9, foot=(0, 0.1, 1.0, 1.7), waist_z=1.58,
              waist_c=(0, 0.1))
    # dark nose, mouth line, chin
    m.sphere((0, -1.72, 2.48), (0.09, 0.07, 0.07), D, segs=12, rings=8)
    for sx in (-1, 1):
        P, N = surf(ctx, (0, -1.68, 2.48), (sx * 0.5, -0.8, 0.1))
        decal(m, ctx, P, N, (0.03, 0.02), "Black", flat=0.4, lift=0.01, segs=8)
    m.tube(catmull([(-0.1, -1.54, 2.42), (0, -1.66, 2.4), (0.1, -1.54, 2.42)], 2), 0.016, "Maw", sides=6)
    # glowing cyan eyes with dark tear lines down the face
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 84, sx * 56)
        fierce_eye(m, ctx, P, N, 0.08, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.45, tilt=20)
        pts = []
        for k in range(5):
            u = k / 4
            Q, NQ = surf(ctx, (0, -1.28, 2.65), (sx * lerp(0.9, 0.6, u), lerp(-0.25, -0.75, u), lerp(0.25, -0.55, u)))
            pts.append(Q + NQ * 0.008)
        m.tube(pts, [0.03, 0.035, 0.03, 0.022, 0.0], D, sides=6)
    # broad leaf ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 50, sx * 100)
        _leaf_ear(m, P - N * 0.04, sx, C, D, L=0.5, w=0.22, up=0.3, back=0.35)
    # huge rainbow crystal antlers (the Horns traits replace them)
    th_h, ph_h = 26, 62
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, th_h, sx * ph_h)
            _crystal_antler(m, P - N * 0.04, sx, s=0.86)
    # glowing rune on the forehead (the forehead traits replace it)
    with body_slot(m, "forehead"):
        P, N = head_anchor(ctx, 30, 0)
        t1 = (Vector((0, 1, 0)) - N * N.y).normalized()
        t2 = N.cross(t1).normalized()
        lift = N * 0.015
        neon_line(m, [P + lift - t1 * 0.1, P + lift + t1 * 0.1], 0.016, "NeonCyan")
        for k in (-1, 1):
            neon_line(m, [P + lift - t1 * 0.02 + t2 * k * 0.07, P + lift - t1 * 0.09], 0.013, "NeonCyan")
            neon_line(m, [P + lift + t1 * 0.06 + t2 * k * 0.06, P + lift + t1 * 0.01], 0.013, "NeonCyan")
        m.torus(P + lift * 0.5 - t1 * 0.11, 0.035, 0.012, "NeonCyan", rot=align(N), segs=12, rsegs=4, cls="neon")
    # chest ruff of white fur spikes
    for k, (x, z, ln) in enumerate(((0, 1.62, 0.36), (-0.17, 1.72, 0.32), (0.17, 1.72, 0.32), (-0.1, 1.46, 0.34),
                                    (0.1, 1.46, 0.34), (-0.26, 1.54, 0.26), (0.26, 1.54, 0.26), (0, 1.84, 0.28))):
        P, N = front_hit(ctx, x, z)
        spike(m, P - N * 0.05, (N + Vector((x * 1.2, 0.05, -0.9))).normalized(), 0.085, ln, L if k % 2 else C)
    # prism mark on each shoulder, splitting light into a rainbow fan across the flank
    for sx in (-1, 1):
        P, N = surf(ctx, (0, -0.42, 1.62), (sx, -0.3, 0.2))
        t1 = (UP - N * UP.dot(N)).normalized()
        m.extrude([(0.0, 0.24), (-0.21, -0.13), (0.21, -0.13)], 0.08, "Crystal", loc=P + N * 0.03,
                  rot=_basis(N.cross(t1), t1), bevel=0.02)
        m.extrude([(0.0, 0.12), (-0.1, -0.06), (0.1, -0.06)], 0.1, "NeonWhite", loc=P + N * 0.04,
                  rot=_basis(N.cross(t1), t1), cls="neon")
        for k, col in enumerate(RAINBOW):
            pts = []
            for j in range(9):
                t = j / 8
                y = lerp(-0.36, 0.78, t)
                z = lerp(1.66, 2.0 - 0.16 * k, t ** 0.8)
                core = Vector((0, y, 1.6))
                Q, NQ = surf(ctx, core, Vector((sx * 0.9, 0, (z - 1.6) * 1.6)))
                pts.append(Q + NQ * 0.02)
            m.tube(pts, [0.02, 0.028, 0.034, 0.038, 0.04, 0.042, 0.04, 0.032, 0.0], col, sides=6, cls="neon")
    # long slender legs on prism hooves
    for sx in (-1, 1):
        m.sphere((sx * 0.25, -0.48, 1.36), (0.2, 0.28, 0.36), C, segs=14, rings=8)
        _leg(m, (sx * 0.26, -0.5, 1.26), (sx * 0.28, -0.55, 0.72), (sx * 0.28, -0.59, 0.22), (sx * 0.28, -0.62, 0.0),
             0.15, C, low=D, hoof="Crystal", hoof_glow=RAINBOW[2 + sx], cuff="NeonWhite")
        m.sphere((sx * 0.27, 0.62, 1.4), (0.25, 0.4, 0.42), C, segs=14, rings=8)
        _leg(m, (sx * 0.29, 0.7, 1.18), (sx * 0.31, 0.94, 0.66), (sx * 0.3, 0.78, 0.22), (sx * 0.3, 0.74, 0.0),
             0.16, C, low=D, hoof="Crystal", hoof_glow=RAINBOW[3 - sx], cuff="NeonWhite")
    # short spiky mane down the neck (the Mane / Spikes traits replace it)
    with body_slot(m, "spine"):
        for k in range(7):
            t = k / 6
            c0 = Vector((0, -1.04, 2.7)).lerp(Vector((0, -0.6, 1.84)), t)
            P, N = surf(ctx, c0, (0, 0.85, 0.5))
            spike(m, P - N * 0.04, (N + Vector((0, 0.9, 0.2))).normalized(), 0.08, 0.3 - 0.02 * abs(k - 3), D,
                  sides=4)
    # tail: a short white flag with a rainbow crystal tuft (the Tail traits replace it)
    with body_slot(m, "tail"):
        root = Vector((0, 1.03, 1.76))
        tp = catmull([root, root + Vector((0, 0.18, 0.12)), root + Vector((0, 0.3, 0.32))], 2)
        m.tube(tp, taper(len(tp), 0.12, 0.07), C, sides=10)
        for k, col in enumerate(RAINBOW):
            a = math.radians(-60 + k * 24)
            d = Vector((math.sin(a) * 0.8, 0.45, math.cos(a))).normalized()
            m.crystal(tp[-1] - d * 0.04, 0.05, 0.36 - 0.03 * abs(k - 2.5), col, rot=align(d, 10 * k), sides=5,
                      tip=0.45, cls="neon")
    # floating prism shards (the Cosmic trait's planet replaces them)
    with body_slot(m, "orbit"):
        for k, (p, col, r, h, tilt) in enumerate((((-1.05, -1.2, 2.9), "NeonCyan", 0.08, 0.4, (20, 10, 0)),
                                                  ((1.0, -0.9, 3.3), "NeonPink", 0.07, 0.34, (-25, 5, 30)),
                                                  ((-0.95, 0.1, 3.35), "NeonYellow", 0.06, 0.28, (15, -20, 60)))):
            ob = m.crystal(Vector(p) - Vector((0, 0, h * 0.5)), r, h, "Crystal", rot=tilt, sides=6, tip=0.45)
            m.crystal(Vector(p) - Vector((0, 0, h * 0.35)), r * 0.55, h * 0.75, col, rot=tilt, sides=6, tip=0.45,
                      cls="neon")
    _ground(m, n0)
    ctx.spine = [((0, y, 1.55), (0, 0.1, 1)) for y in (-0.35, 0.05, 0.45, 0.8)]
    ctx.back_l = ((0, 0.25, 1.6), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.25, 1.6), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.35, 1.7), (0, 0.3, 1))
    ctx.tail = ((0, 0.85, 1.64), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.2, 1.6), (-1, 0, 0.1)), ((0, -0.2, 1.6), (1, 0, 0.1)),
                      ((0, 0.4, 1.6), (-1, 0, 0.35)), ((0, 0.4, 1.6), (1, 0, 0.35))]
    ctx.horn_ang = (th_h, ph_h)
    ctx.eyes3 = [(16, 0), (24, -40), (24, 40)]
    ctx.antenna_ang = (40, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (40, 0)
    return ctx


# ==========================================================================
# SHARDBACK (Chromatic, power 3,100): armoured ankylosaur, a field of rainbow crystal spikes, crystal club
# ==========================================================================
SHARD_PAINT = ["Crystal", "CrystalPink", "GoldLight", "Violet", "SlimeMint", "Peach"]
SHARD_NEON = ["NeonCyan", "NeonPink", "NeonYellow", "NeonPurple", "NeonMint", "NeonOrange"]


def _shard(m, base, d, r, h, k, roll=0.0, glow=True):
    """One rainbow crystal spike: a see-through faceted crystal around a glowing core of the same hue."""
    d = Vector(d).normalized()
    k = k % len(SHARD_PAINT)
    m.crystal(Vector(base), r, h, SHARD_PAINT[k], rot=align(d, roll), sides=6, tip=0.38, cls="glass", alpha=0.55)
    if glow:
        m.crystal(Vector(base) + d * h * 0.06, r * 0.5, h * 0.82, SHARD_NEON[k], rot=align(d, roll + 30), sides=5,
                  tip=0.4, cls="neon")


def body_shardback(m):
    n0 = len(m.parts)
    C, D, L = "Basalt", "BasaltDark", "BasaltLight"
    G = "NeonPink"
    dome = m.sphere((0, 0.22, 1.18), (1.04, 1.18, 0.66), C, segs=26, rings=14)
    for v in dome.data.vertices:                      # flat belly, flared armour skirt
        if v.co.z < 0.86:
            v.co.z = 0.86 - (0.86 - v.co.z) * 0.35
    chest = m.sphere((0, -0.62, 1.02), (0.72, 0.5, 0.5), C, segs=20, rings=12)
    neck = m.tube([(0, -0.82, 1.04), (0, -0.98, 1.08), (0, -1.12, 1.1)], [0.44, 0.43, 0.42], C, sides=14)
    hc = Vector((0, -1.3, 1.12))
    skull = m.sphere(hc, (0.52, 0.44, 0.34), C, segs=20, rings=12)
    snout = m.sphere(hc + Vector((0, -0.36, -0.08)), (0.34, 0.28, 0.24), C, segs=16, rings=10)
    shell = [dome, chest, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc + Vector((0, -0.05, 0.02)), head_r=0.5, s=1.1, foot=(0, 0.15, 1.35, 1.85), waist_z=1.0,
              waist_c=(0, 0.2))
    # armoured head: brow plates, beak, teeth
    for sx in (-1, 1):
        P, N = surf(ctx, hc, (sx * 0.55, -0.35, 0.75))
        plate(m, P, N, (0.2, 0.16), L, thick=0.07, sides=6, roll=20)
    P, N = surf(ctx, hc, (0, 0.1, 1))
    plate(m, P, N, (0.24, 0.2), L, thick=0.07, sides=6)
    P, N = surf(ctx, hc, (0, -0.6, 0.8))
    plate(m, P, N, (0.18, 0.14), L, thick=0.06, sides=6)
    bk = hc + Vector((0, -0.6, -0.04))
    m.tube(catmull([bk + Vector((0, 0.1, 0.1)), bk + Vector((0, -0.06, 0.04)), bk + Vector((0, -0.1, -0.12))], 2),
           [0.17, 0.15, 0.11, 0.05, 0.0], D, sides=10, sx=1.4)
    jaw = [hc + Vector((x, -0.5 + 0.55 * x * x, -0.25)) for x in (-0.34, -0.2, 0.0, 0.2, 0.34)]
    m.tube(catmull(jaw, 2), 0.06, "Maw", sides=6)
    m.sphere(hc + Vector((0, -0.45, -0.22)), (0.2, 0.1, 0.05), G, segs=12, rings=6, cls="neon")
    m.tube(catmull([p + Vector((0, 0.02, -0.07)) for p in jaw], 2), 0.07, D, sides=6)
    teeth_row(m, [hc + Vector((x, -0.53 + 0.55 * x * x, -0.2)) for x in (-0.27, -0.15, -0.05, 0.05, 0.15, 0.27)],
              (0, 0, -1), 0.1, sides=4)
    # small fierce glowing eyes under heavy brows
    for sx in (-1, 1):
        P, N = surf(ctx, hc, (sx * 0.8, -0.55, 0.12))
        fierce_eye(m, ctx, P, N, 0.075, sx, iris=G, style="glow", lid=D, fwd=0.5, tilt=22)
        P, N = surf(ctx, hc, (sx * 0.72, -0.5, 0.42))
        spike(m, P - N * 0.02, (N + Vector((sx * 0.3, 0.2, 0.4))).normalized(), 0.06, 0.16, L, sides=4)
    # head horns pointing back from the corners of the skull (the Horns traits replace them)
    th_h, ph_h = 62, 128
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            for k, (th, ph, ln, r) in enumerate(((th_h, ph_h, 0.72, 0.14), (92, 108, 0.52, 0.11))):
                P, N = head_anchor(ctx, th, sx * ph)
                horn(m, P - N * 0.05, (N * 0.5 + Vector((sx * 0.6, 0.7, -0.05 - 0.1 * k))), ln, r, L,
                     curl=(0, 1, 0.2), amount=0.25, ridges=1, ridge_color=D, sides=7, n=3)
                m.crystal(P + (N * 0.5 + Vector((sx * 0.6, 0.7, -0.1))).normalized() * ln * 0.7, r * 0.45, ln * 0.4,
                          SHARD_NEON[1 + k], rot=align(N * 0.5 + Vector((sx * 0.6, 0.7, 0))), sides=5, cls="neon")
    # hexagonal armour plates over the shell, glowing pink seams between rows
    for sx in (-1, 1):
        for row, (el, ys) in enumerate(((10, (-0.75, -0.35, 0.05, 0.45, 0.85, 1.2)),
                                        (32, (-0.55, -0.15, 0.25, 0.65, 1.05)),
                                        (55, (-0.7, -0.3, 0.1, 0.5, 0.9, 1.25)))):
            for y in ys:
                e = math.radians(el)
                d = Vector((sx * math.cos(e), 0.0, math.sin(e)))
                P, N = surf(ctx, (0, y, 1.0), d)
                plate(m, P, N, (0.19, 0.17), L if (row + int(y * 10)) % 3 else D, thick=0.08, sides=6, roll=30)
        neon_line(m, surf_line(ctx, (0, 0.25, 1.0), (sx, -1.1, 0.42), (sx, 1.1, 0.42), n=9, lift=0.005), 0.024, G)
    # side spikes along the armour skirt
    for sx in (-1, 1):
        for k, y in enumerate((-0.6, -0.15, 0.3, 0.75, 1.15)):
            P, N = surf(ctx, (0, y, 0.95), (sx, 0, -0.05))
            spike(m, P - N * 0.04, (N + Vector((0, 0.35, 0.1))).normalized(), 0.12, 0.42 - 0.05 * abs(k - 2), L,
                  sides=5)
    # the field of rainbow crystal spikes over the flanks
    k = 0
    for sx in (-1, 1):
        for el, ys, h0 in ((36, (-0.45, 0.0, 0.42, 0.85), 0.5), (58, (-0.65, -0.2, 0.22, 0.64, 1.02), 0.66),
                           (74, (-0.42, 0.02, 0.44, 0.86), 0.78)):
            for j, y in enumerate(ys):
                e = math.radians(el + 6 * _hash(k, 3))
                d = Vector((sx * math.cos(e), 0.08 * (_hash(k, 5) - 0.5), math.sin(e)))
                P, N = surf(ctx, (0, y, 1.0), d)
                h = h0 * (0.75 + 0.4 * _hash(k, 7))
                dd = (N * 0.75 + UP * 0.5 + Vector((0, 0.25, 0))).normalized()
                _shard(m, P - N * 0.1, dd, 0.1 + 0.05 * h, h, k + sx, roll=40 * _hash(k, 9))
                k += 1
    # a ridge of big rainbow crystals down the middle of the back (the Spikes / Mane traits replace it)
    with body_slot(m, "spine"):
        for j, (y, h) in enumerate(((-0.62, 0.8), (-0.22, 1.15), (0.2, 1.38), (0.6, 1.2), (0.98, 0.9))):
            P, N = surf(ctx, (0, y, 1.0), (0, 0.05, 1))
            for sx, f in ((0, 1.0), (-1, 0.55), (1, 0.6)):
                dd = (UP + Vector((sx * 0.45, 0.18, 0))).normalized()
                _shard(m, P - N * 0.12 + Vector((sx * 0.12, 0.06 * sx, 0)), dd, 0.17 * (0.7 + 0.3 * f), h * f,
                       j * 2 + sx, roll=25 * j)
    # four thick pillar legs, armoured knees
    for sx in (-1, 1):
        for y0, yk in ((-0.55, -0.6), (0.95, 0.98)):
            _leg(m, (sx * 0.66, y0, 1.0), (sx * 0.78, yk, 0.6), (sx * 0.8, yk - 0.02, 0.32), (sx * 0.8, yk - 0.04, 0.0),
                 0.27, C, low=D, kind="stomp")
            P = Vector((sx * 0.84, yk - 0.18, 0.66))
            plate(m, P, (sx * 0.5, -1, 0.2), (0.17, 0.15), L, thick=0.07, sides=6)
    # heavy tail swinging to the right, ending in a crystal club (the Tail traits replace it)
    with body_slot(m, "tail"):
        pts = catmull([(0, 1.2, 1.05), (0.1, 1.55, 0.85), (0.5, 1.78, 0.62), (1.05, 1.74, 0.55)], 3)
        n = len(pts) - 1
        radii = [0.42 * (1 - 0.62 * (i / n) ** 0.9) for i in range(n + 1)]
        m.tube(pts, radii, C, sides=12)
        for i in range(1, n, 2):
            t = (pts[i + 1] - pts[i - 1]).normalized()
            m.torus(pts[i], radii[i] * 1.0, radii[i] * 0.2, L, rot=align(t), segs=14, rsegs=5)
            for sgn in (-1, 1):
                side = t.cross(UP).normalized() * sgn
                spike(m, pts[i] + side * radii[i] * 0.8, (side + UP * 0.2 + t * 0.3).normalized(), radii[i] * 0.35,
                      radii[i] * 0.9, L, sides=4)
        club = pts[-1] + (pts[-1] - pts[-2]).normalized() * 0.2
        m.ico(club, (0.34, 0.3, 0.28), D, subdiv=2)
        for j, (dx, dy, dz) in enumerate(((1, 0, 0.2), (-0.2, 0.2, 1), (0.5, 0.8, 0.4), (0.4, -0.6, 0.5),
                                          (0.9, 0.3, -0.3), (-0.3, 0.9, 0.1), (0.2, -0.2, 1.0))):
            dd = Vector((dx, dy, dz)).normalized()
            Q = club + dd * 0.24
            _shard(m, Q - dd * 0.08, dd, 0.11, 0.42 + 0.12 * (j % 3), j + 1, roll=30 * j)
        m.ico(club, 0.2, G, subdiv=1, cls="neon")
    _ground(m, n0)
    ctx.spine = [((0, y, 1.1), (0, 0.1, 1)) for y in (-0.55, -0.1, 0.35, 0.8)]
    ctx.back_l = ((0, 0.25, 1.1), (-0.75, 0.15, 0.65))
    ctx.back_r = ((0, 0.25, 1.1), (0.75, 0.15, 0.65))
    ctx.wings = ((0, -0.35, 1.2), (0, 0.2, 1))
    ctx.tail = ((0, 1.2, 1.05), (0, 1, 0.05))
    ctx.glow_spots = [((0, -0.3, 1.0), (-1, 0, 0.0)), ((0, -0.3, 1.0), (1, 0, 0.0)),
                      ((0, 0.6, 1.0), (-1, 0, 0.1)), ((0, 0.6, 1.0), (1, 0, 0.1))]
    ctx.horn_ang = (th_h, ph_h)
    ctx.eyes3 = [(20, 0), (32, -40), (32, 40)]
    ctx.antenna_ang = (22, 0)
    ctx.hat_ang = (14, 180)
    ctx.unicorn_ang = (40, 0)
    return ctx


# ==========================================================================
# GLASSWING (Chromatic, power 4,000): giant butterfly, stained-glass wings in rainbow panes, curled antennae
# ==========================================================================
GLASS_RAIN = ["Red", "Orange", "Yellow", "Lime", "Cyan", "Blue", "Purple", "HotPink"]


def _radius_at(prof, a):
    """Piecewise-smooth radius of a wing outline given as [(angle deg, radius), ...] (angles increasing)."""
    if a <= prof[0][0]:
        return prof[0][1]
    for (a0, r0), (a1, r1) in zip(prof[:-1], prof[1:]):
        if a0 <= a <= a1:
            t = smoothstep((a - a0) / max(1e-6, a1 - a0))
            return r0 + (r1 - r0) * t
    return prof[-1][1]


def _moth_wing(m, sx, root, R, prof, a0, a1, sectors, bands, lead, shift=0, inner=None, rim_glow="NeonWhite"):
    """Stained-glass wing (a rose window): radial lead lines from the root, arcs across them, and a pane of
    coloured glass in every cell. prof = outline radius by angle (degrees in the wing plane, 0 = straight out,
    90 = straight up, mirrored by sx). bands = fractions of the outline radius where the arcs run."""
    root = Vector(root)

    def P2(a, r):
        t = math.radians(a)
        return (math.cos(t) * r, math.sin(t) * r)

    angs = [a0 + (a1 - a0) * i / sectors for i in range(sectors + 1)]
    for i in range(sectors):
        for j in range(len(bands) - 1):
            poly = []
            for q in range(4):
                a = angs[i] + (angs[i + 1] - angs[i]) * q / 3
                poly.append(P2(a, bands[j] * _radius_at(prof, a)))
            for q in range(4):
                a = angs[i + 1] - (angs[i + 1] - angs[i]) * q / 3
                poly.append(P2(a, bands[j + 1] * _radius_at(prof, a)))
            if j == 0 and inner:
                _mflat(m, poly, sx, 0.07, inner, root, R)
            else:
                col = GLASS_RAIN[(i + 2 * j + shift) % len(GLASS_RAIN)]
                _mflat(m, poly, sx, 0.035, col, root, R, cls="glass", alpha=0.7)
    W = lambda x, y: _wp(root, R, sx, x, y)  # noqa: E731
    for i, a in enumerate(angs):                     # radial lead lines
        r1 = _radius_at(prof, a)
        pts = [W(*P2(a, r1 * f)) for f in (bands[0], (bands[0] + 1) / 2, 1.0)]
        m.tube(pts, [0.05, 0.04, 0.035], lead, sides=5)
        m.sphere(pts[-1], 0.05, rim_glow, segs=6, rings=4, cls="neon")
    for j, f in enumerate(bands[1:-1]):              # arcs
        pts = []
        for q in range(sectors * 2 + 1):
            a = a0 + (a1 - a0) * q / (sectors * 2)
            pts.append(W(*P2(a, f * _radius_at(prof, a))))
        m.tube(pts, 0.03, lead, sides=5)
    rim = []                                         # the heavy outer frame
    for q in range(sectors * 4 + 1):
        a = a0 + (a1 - a0) * q / (sectors * 4)
        rim.append(W(*P2(a, _radius_at(prof, a))))
    m.tube(rim, 0.055, lead, sides=6)
    return rim


def _insect_leg(m, hip, knee, ankle, foot, r, color, dark, joint=None, spurs=2, rake=0):
    """Jointed insect leg: femur up to the knee, tibia down to the ankle, a short tarsus and two hooks on the
    ground at `foot`. rake = teeth along the tibia (digging legs)."""
    hip, knee, ankle, foot = map(Vector, (hip, knee, ankle, foot))
    th = catmull([hip, (hip + knee) / 2 + UP * 0.05, knee], 2)
    m.tube(th, taper(len(th), r, r * 0.8), color, sides=8)
    m.sphere(knee, r * 0.88, joint or color, segs=10, rings=6)
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.78, r * 0.72, r * 0.56], color, sides=8)
    m.sphere(ankle, r * 0.56, joint or dark, segs=8, rings=6)
    m.tube([ankle, ankle.lerp(foot, 0.5) + UP * 0.02, foot + UP * 0.03], [r * 0.5, r * 0.4, r * 0.34], dark, sides=6)
    d = (foot - ankle)
    d = Vector((d.x, d.y, 0)).normalized()
    side = d.cross(UP).normalized()
    for k in (-1, 1):
        claw(m, foot + UP * 0.06, (d * 0.5 + side * k * 0.7).normalized(), 0.14, 0.032, "Claw")
        clamp_z(m.parts[-1], 0.0)
    tib = (ankle - knee).normalized()
    out = Vector((knee.x - hip.x, knee.y - hip.y, 0)).normalized()
    for t in [(k + 1) / (spurs + 1) for k in range(spurs)]:
        spike(m, knee.lerp(ankle, t) + out * r * 0.4, (out * 0.6 - tib * 0.4 + UP * 0.2).normalized(), r * 0.32,
              r * 1.6, dark, sides=4)
    for k in range(rake):
        t = 0.3 + 0.6 * k / max(1, rake - 1)
        spike(m, knee.lerp(ankle, t) - out * r * 0.2, (out * 0.9 - tib * 0.2).normalized(), r * 0.35, r * 1.4,
              dark, sides=4)


def body_glasswing(m):
    n0 = len(m.parts)
    C, D, L = "Obsidian", "Black", "ObsidianLight"
    G = "NeonWhite"
    T = Vector((0, 0.05, 1.6))
    thorax = m.sphere(T, (0.4, 0.46, 0.44), C, segs=22, rings=14)
    hc = Vector((0, -0.48, 1.84))
    head = m.sphere(hc, (0.27, 0.25, 0.25), C, segs=20, rings=12)
    ab = catmull([(0, 0.38, 1.46), (0, 0.82, 1.26), (0, 1.12, 0.98), (0, 1.26, 0.66)], 3)
    abr = [0.32, 0.34, 0.33, 0.31, 0.28, 0.25, 0.21, 0.17, 0.12, 0.0]
    abdomen = m.tube(ab, abr, C, sides=16)
    shell = [thorax, head, abdomen]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.4, s=0.85, foot=(0, 0.15, 1.2, 1.3), waist_z=1.5, waist_c=(0, 0.05))
    # abdomen bands glowing white between dark plates, and a stinger tip
    for i in range(2, len(ab) - 2, 2):
        t = (ab[i + 1] - ab[i - 1]).normalized()
        m.torus(ab[i], abr[i] * 0.98, 0.05, L, rot=align(t), scale=(1, 1, 1.4), segs=18, rsegs=6)
        m.torus(ab[i] + t * 0.07, abr[i] * 0.95, 0.018, G, rot=align(t), segs=18, rsegs=4, cls="neon")
    m.cone(ab[-2] - UP * 0.02, 0.06, 0.28, "Claw", rot=align((0, 0.35, -1)), segs=6, smooth=False)
    # furry collar and thorax tufts
    nc = Vector((0, -0.28, 1.74))
    ax = Vector((0, -0.6, 0.45)).normalized()
    t1, t2 = tangent_frame(ax)
    for k in range(12):
        a = 2 * math.pi * k / 12
        rad = t1 * math.cos(a) + t2 * math.sin(a)
        d = (rad * 0.9 + Vector((0, 0.45, 0)) - UP * 0.15).normalized()
        m.cone(nc + rad * 0.36, 0.12, 0.36 if k % 2 else 0.28, L if k % 2 else C, rot=align(d), segs=6)
    for sx in (-1, 1):
        for a, b in ((40, 15), (70, 5), (100, 0), (60, 40)):
            d = Vector((sx * math.sin(math.radians(a)), math.sin(math.radians(b)), math.cos(math.radians(a))))
            P, N = surf(ctx, T, d)
            m.cone(P - N * 0.08, 0.11, 0.28, L, rot=align((N + UP * 0.1 + Vector((0, 0.45, 0))).normalized()), segs=6)
    # face: big glowing white eyes, a dark brow, a coiled proboscis
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 80, sx * 50)
        fierce_eye(m, ctx, P, N, 0.13, sx, iris=G, style="glow", lid=D, fwd=0.35, tilt=24)
        pts = []
        for k in range(5):
            t = k / 4.0
            Q, NQ = head_anchor(ctx, 66 - 10 * t, sx * (16 + 52 * t))
            pts.append(Q + NQ * 0.035)
        m.tube(pts, [0.045, 0.06, 0.06, 0.05, 0.03], D, sides=8)
        mb = Vector((sx * 0.12, -0.64, 1.72))
        pts = catmull([mb, mb + Vector((sx * 0.06, -0.12, -0.08)), mb + Vector((sx * 0.0, -0.22, -0.14)),
                       mb + Vector((sx * -0.08, -0.24, -0.16))], 2)
        m.tube(pts, taper(len(pts), 0.04, 0.0, 1.2), "Claw", sides=6)
    coil = []
    for k in range(22):
        a = k * 0.5
        r = 0.11 * (1 - k / 26)
        coil.append(Vector((0, -0.7 - math.sin(a) * r, 1.6 - 0.06 - math.cos(a) * r + 0.03)))
    m.tube([Vector((0, -0.66, 1.72))] + coil, 0.022, L, sides=6)
    # curled antennae, glowing white clubs
    for sx in (-1, 1):
        a0 = Vector((sx * 0.1, -0.62, 2.02))
        pts = catmull([a0, a0 + Vector((sx * 0.14, -0.14, 0.42)), a0 + Vector((sx * 0.38, -0.12, 0.88)),
                       a0 + Vector((sx * 0.66, 0.0, 1.16))], 3)
        c = pts[-1] + Vector((sx * 0.12, 0.0, -0.02))
        for k in range(1, 12):                          # the curl at the tip
            a = math.pi - k * 0.5
            r = 0.13 * (1 - k / 15)
            pts.append(c + Vector((sx * math.cos(a) * r, 0, math.sin(a) * r)))
        m.tube(pts, taper(len(pts), 0.035, 0.018), D, sides=6)
        m.sphere(pts[-1], 0.05, G, segs=8, rings=6, cls="neon")
        m.sphere(pts[9], (0.055, 0.04, 0.04), G, segs=8, rings=5, cls="neon")
    # small forelegs folded under the head
    for sx in (-1, 1):
        a = Vector((sx * 0.2, -0.3, 1.38))
        pts = [a, a + Vector((sx * 0.18, -0.2, -0.08)), a + Vector((sx * 0.12, -0.38, -0.3))]
        m.tube(pts, [0.06, 0.05, 0.03], D, sides=6)
    # four long walking legs
    for sx in (-1, 1):
        f = lambda p: Vector((sx * p[0], p[1], p[2]))  # noqa: E731
        for hip, knee, ankle, foot in (((0.24, -0.06, 1.32), (0.82, -0.36, 1.46), (1.02, -0.5, 0.4), (1.1, -0.58, 0.0)),
                                       ((0.24, 0.28, 1.32), (0.8, 0.6, 1.42), (0.98, 0.96, 0.38), (1.04, 1.12, 0.0))):
            _insect_leg(m, f(hip), f(knee), f(ankle), f(foot), 0.075, C, D, joint=L)
    # stained-glass wings raised in a V: rainbow panes, dark lead lines, glowing rim beads (Wings traits replace them)
    fore = [(6, 1.42), (20, 1.86), (36, 2.32), (48, 2.5), (60, 2.3), (72, 1.78), (80, 1.26)]
    hind = [(-84, 1.06), (-70, 1.66), (-56, 1.84), (-40, 1.68), (-24, 1.5), (-8, 1.3), (4, 1.08)]
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            root = Vector((sx * 0.22, 0.28, 1.86))
            R = _mframe(sx, (1, 0.36, 0.08), (0.3, -1, 0.05))
            _moth_wing(m, sx, root, R, fore, 6, 80, 6, [0.12, 0.3, 0.58, 0.82, 1.0], D, shift=0, inner=C)
            hroot = root - R @ Vector((0, 0, 0.06)) - UP * 0.06
            _moth_wing(m, sx, hroot, R, hind, -84, 4, 5, [0.14, 0.34, 0.68, 1.0], D, shift=3, inner=C)
            # swallow tail streamer off the hind wing
            tb = _wp(hroot, R, sx, *[math.cos(math.radians(-62)) * 1.72, math.sin(math.radians(-62)) * 1.72])
            tt = _wp(hroot, R, sx, *[math.cos(math.radians(-67)) * 2.2, math.sin(math.radians(-67)) * 2.2])
            m.tube([tb, tb.lerp(tt, 0.5) + UP * 0.02, tt], [0.07, 0.06, 0.03], D, sides=6)
            m.sphere(tt, 0.07, G, segs=8, rings=6, cls="neon")
            m.sphere(root + Vector((sx * 0.02, 0.02, -0.06)), (0.2, 0.18, 0.24), C, segs=12, rings=8)
    _ground(m, n0)
    ctx.spine = [((0, y, 1.45), (0, 0.4, 1)) for y in (-0.15, 0.1, 0.35, 0.6)]
    ctx.back_l = ((0, 0.25, 1.5), (-0.85, 0.5, 0.4))
    ctx.back_r = ((0, 0.25, 1.5), (0.85, 0.5, 0.4))
    ctx.wings = ((0, 0.05, 1.65), (0, 1, 0.35))
    ctx.tail = ((0, 1.0, 1.0), (0, 1, -0.2))
    ctx.glow_spots = [((0, 0.05, 1.55), (-1, -0.2, -0.2)), ((0, 0.05, 1.55), (1, -0.2, -0.2)),
                      ((0, 0.9, 1.1), (-1, 0.2, 0.0)), ((0, 0.9, 1.1), (1, 0.2, 0.0))]
    ctx.horn_ang = (36, 40)
    ctx.eyes3 = [(30, 0), (40, -45), (40, 45)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (6, 180)
    ctx.unicorn_ang = (34, 0)
    return ctx


# ==========================================================================
# QILIN (Divine, power 5,500): regal golden-scaled beast, white flame mane, jade antlers, clouds round its hooves
# ==========================================================================
def _holy_flame(m, root, ex, ey, w, h, outer="Seraph", inner="NeonGold", depth=0.07, lean=0.0):
    """Two-layer flat flame in the plane (ex, ey): a white outer flame around a glowing gold heart."""
    _pflat(m, _flame_poly(w, h, lean), depth, outer, root, ex, ey, cls="neon" if outer.startswith("Neon") else "paint")
    if inner:
        _pflat(m, _flame_poly(w * 0.5, h * 0.56, lean * 0.6), depth * 1.7, inner,
               Vector(root) + Vector(ey).normalized() * h * 0.05, ex, ey, cls="neon")


SCALE_POLY = [(-0.5, 0.0), (0.5, 0.0), (0.48, 0.48), (0.3, 0.8), (0.0, 1.0), (-0.3, 0.8), (-0.48, 0.48)]


def _scale(m, P, N, size, color, flow=(0, 0.5, -1), lift=0.3):
    """One overlapping dragon scale lying on the surface at P, its rounded tip pointing along `flow`."""
    P, N = Vector(P), Vector(N).normalized()
    t = Vector(flow)
    t = (t - N * t.dot(N)).normalized()
    ey = (t + N * lift).normalized()
    ex = N.cross(t).normalized()
    poly = [(x * size, y * size * 1.1) for x, y in SCALE_POLY]
    _pflat(m, poly, 0.035, color, P - t * size * 0.35 + N * 0.005, ex, ey)


def _cloud(m, c, r, sx, color="Seraph", curl="NeonGold"):
    """Little auspicious cloud: three flattened puffs with a glowing gold curl on the outer face."""
    c = Vector(c)
    for k, (dx, dy, dz, f) in enumerate(((0, 0, 0, 1.0), (-0.85, 0.35, -0.12, 0.7), (0.75, 0.3, -0.1, 0.66))):
        m.sphere(c + Vector((dx * sx, dy, dz)) * r, (r * f * 1.1, r * f, r * f * 0.7), color, segs=8, rings=4)
    out = Vector((sx * 0.35, -1, 0)).normalized()
    t1 = Vector((-out.y, out.x, 0)).normalized()
    pts = []
    for k in range(7):
        a = k * 0.95
        rr = r * 0.62 * (1 - k / 9)
        pts.append(c + out * r * 1.0 + (t1 * math.cos(a) + UP * math.sin(a) * 0.8) * rr)
    m.tube(pts, taper(7, r * 0.13, r * 0.06), curl, sides=4, cls="neon")


def body_qilin(m):
    n0 = len(m.parts)
    C, D, L = "Aurum", "AurumDark", "Seraph"
    J, JD = "HydraLight", "Hydra"
    G = "NeonGold"
    # deep regal chest, haunches and barrel
    chest = m.sphere((0, -0.48, 1.78), (0.52, 0.62, 0.6), C, segs=18, rings=10)
    hips = m.sphere((0, 0.66, 1.78), (0.47, 0.56, 0.52), C, segs=18, rings=10)
    barrel = m.tube(catmull([(0, -0.25, 1.74), (0, 0.18, 1.68), (0, 0.52, 1.74)], 3),
                    [0.53, 0.5, 0.48, 0.47, 0.48, 0.49, 0.5], C, sides=16)
    # proud arched neck and dragon head
    npts = catmull([(0, -0.74, 2.0), (0, -0.98, 2.5), (0, -1.02, 2.92)], 3)
    neck = m.tube(npts, taper(len(npts), 0.44, 0.27), C, sides=14)
    hc = Vector((0, -1.12, 3.06))
    skull = m.sphere(hc, (0.28, 0.33, 0.27), C, segs=18, rings=12)
    snout = m.tube(catmull([(0, -1.3, 3.02), (0, -1.58, 2.92), (0, -1.82, 2.86)], 3), taper(7, 0.22, 0.16), C,
                   sides=12, sy=0.76)
    shell = [chest, hips, barrel, neck, skull, snout]
    for ob in (hips, barrel):                         # pale gold belly
        _recolor(ob, lambda c, nn: "AurumLight" if nn.z < -0.75 and c.y > -0.3 else None)
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc + Vector((0, -0.04, 0.0)), head_r=0.42, s=1.0, foot=(0, 0.1, 1.05, 1.8), waist_z=1.74,
              waist_c=(0, 0.1))
    # dragon muzzle: flared nostrils, open fanged mouth, long gold-tipped whiskers
    m.sphere((0, -1.86, 2.88), (0.17, 0.11, 0.11), C, segs=12, rings=8)
    for sx in (-1, 1):
        m.sphere((sx * 0.09, -1.93, 2.92), (0.075, 0.055, 0.055), D, segs=10, rings=6)
        m.sphere((sx * 0.09, -1.97, 2.92), (0.035, 0.02, 0.03), "Black", segs=8, rings=4)
    m.tube(catmull([(0, -1.32, 2.86), (0, -1.6, 2.74), (0, -1.8, 2.7)], 3), taper(7, 0.14, 0.09), D, sides=10,
           sy=0.6)
    m.sphere((0, -1.58, 2.82), (0.11, 0.21, 0.04), "Maw", rot=(-10, 0, 0), segs=10, rings=6)
    for sx in (-1, 1):
        fang(m, (sx * 0.09, -1.8, 2.82), (0, -0.2, -1), 0.15, 0.03, "Bone", sides=5)
        fang(m, (sx * 0.07, -1.74, 2.72), (0, -0.2, 1), 0.08, 0.02, "Bone", sides=5)
        wh = catmull([Vector((sx * 0.13, -1.9, 2.86)), Vector((sx * 0.42, -1.94, 2.84)),
                      Vector((sx * 0.74, -1.74, 2.64)), Vector((sx * 0.88, -1.5, 2.76)),
                      Vector((sx * 0.92, -1.38, 2.94))], 3)
        m.tube(wh, taper(len(wh), 0.03, 0.01), D, sides=4)
        m.sphere(wh[-1], 0.04, G, segs=8, rings=5, cls="neon")
    # glowing gold eyes under heavy brows, short dark brow horns
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 78, sx * 52)
        fierce_eye(m, ctx, P, N, 0.09, sx, iris=G, style="glow", lid=D, fwd=0.45, tilt=22)
        horn(m, P + UP * 0.08 - N * 0.03 + Vector((sx * 0.04, 0, 0)), (sx * -0.25, -1, 0.25), 0.2, 0.05, D,
             curl=(0, 0, 1), amount=0.15, sides=6, n=3)
    # white flame beard under the jaw
    for x, y, z, h in ((0, -1.64, 2.64, 0.52), (-0.11, -1.5, 2.68, 0.42), (0.11, -1.5, 2.68, 0.42)):
        _holy_flame(m, Vector((x, y, z)), SIDE, Vector((x * 2, 0.35, -1)).normalized(), 0.22, h, lean=0.1,
                    inner=G if x == 0 else None)
    # flame tufts at the cheeks
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 100, sx * 96)
        d = (N * 0.4 + Vector((0, 0.9, 0.15))).normalized()
        _holy_flame(m, P - N * 0.03, d.cross(N).normalized(), d, 0.24, 0.5, lean=0.15)
    # jade antlers, ringed in gold at the base (the Horns traits replace them)
    th_h, ph_h = 30, 64
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, th_h, sx * ph_h)
            base = P - N * 0.04
            beam = catmull([base, base + Vector((sx * 0.18, 0.12, 0.34)), base + Vector((sx * 0.26, 0.38, 0.68)),
                            base + Vector((sx * 0.22, 0.72, 0.92))], 3)
            m.tube(beam, taper(len(beam), 0.09, 0.022), J, sides=8)
            m.torus(beam[1], 0.08, 0.03, C, rot=align(beam[2] - beam[0]), segs=12, rsegs=5)
            for f, d, ln in ((0.35, (sx * 0.2, -0.6, 0.8), 0.32), (0.62, (sx * 0.35, -0.3, 0.9), 0.36),
                             (0.82, (sx * 0.5, 0.1, 0.8), 0.26)):
                q = beam[int(f * (len(beam) - 1))]
                horn(m, q, d, ln, 0.05, J, curl=(0, 0.3, 1), amount=0.3, sides=6, n=3)
            m.sphere(beam[2], 0.042, JD, segs=8, rings=5)
    # glowing pearl on the brow (the forehead traits replace it)
    with body_slot(m, "forehead"):
        P, N = head_anchor(ctx, 40, 0)
        m.sphere(P + N * 0.04, 0.075, "NeonWhite", segs=12, rings=8, cls="neon")
        m.torus(P + N * 0.02, 0.09, 0.022, C, rot=align(N), segs=14, rsegs=5)
        t1, t2 = tangent_frame(N)
        for k in range(4):
            a = math.radians(45 + 90 * k)
            d = t1 * math.cos(a) + t2 * math.sin(a)
            m.cone(P + N * 0.02 + d * 0.1, 0.025, 0.09, G, rot=align(d), segs=4, smooth=False, cls="neon")
    # golden dragon scales in overlapping rows over the back and flanks, brighter toward the spine
    rows = ((48, "GoldLight", 0.0), (31, "Gold", 0.5), (14, "Gold", 0.0), (-3, D, 0.5))
    for sx in (-1, 1):
        for row, (el, col, off) in enumerate(rows):
            e = math.radians(el)
            for j in range(8 if row < 3 else 6):
                y = -0.86 + (j + off + (row == 3)) * 0.26
                P, N = surf(ctx, (0, y, 1.76), (sx * math.cos(e), 0, math.sin(e)))
                _scale(m, P, N, 0.21, col)
        for k, i in enumerate(range(2, len(npts) - 1, 2)):
            t = (npts[i + 1] - npts[i - 1]).normalized()
            for el, col in ((35, "GoldLight"), (0, "Gold")):
                e = math.radians(el)
                d0 = Vector((sx * math.cos(e), 0, math.sin(e)))
                P, N = surf(ctx, npts[i], (d0 - t * t.dot(d0)).normalized())
                _scale(m, P, N, 0.17, col, flow=t * -1 + Vector((0, 0, -0.3)))
    # gold neon filigree swirling over the shoulders and haunches
    for sx in (-1, 1):
        for core, d0, d1 in (((0, -0.48, 1.78), (sx, -0.75, -0.1), (sx * 0.6, 0.2, -0.75)),
                             ((0, 0.66, 1.78), (sx * 0.5, 0.8, 0.1), (sx * 0.6, 0.2, -0.75))):
            neon_line(m, surf_line(ctx, core, d0, d1, n=6, lift=0.03), 0.03, G)
    # strong legs, gold hooves ringed with light, white flame tufts at the elbows and heels
    for sx in (-1, 1):
        m.sphere((sx * 0.3, -0.52, 1.52), (0.24, 0.32, 0.4), C, segs=12, rings=7)
        _leg(m, (sx * 0.3, -0.54, 1.4), (sx * 0.32, -0.6, 0.82), (sx * 0.32, -0.64, 0.26), (sx * 0.32, -0.68, 0.0),
             0.2, C, low=C, hoof=D, hoof_glow=G, sides=8)
        m.sphere((sx * 0.31, 0.7, 1.54), (0.29, 0.44, 0.46), C, segs=12, rings=7)
        _leg(m, (sx * 0.33, 0.78, 1.32), (sx * 0.35, 1.02, 0.74), (sx * 0.34, 0.84, 0.26), (sx * 0.34, 0.8, 0.0),
             0.21, C, low=C, hoof=D, hoof_glow=G, sides=8)
        for p, h in (((sx * 0.33, -0.55, 0.34), 0.42), ((sx * 0.35, 0.94, 0.34), 0.42)):
            _holy_flame(m, Vector(p), SIDE, Vector((0, 0.8, 0.6)).normalized(), 0.18, h, lean=0.2, inner=None)
    # little clouds round the hooves (the ground traits replace them)
    with body_slot(m, "ground"):
        for sx in (-1, 1):
            for x, y in ((sx * 0.32, -0.68), (sx * 0.34, 0.8)):
                _cloud(m, (x + sx * 0.16, y - 0.12, 0.12), 0.15, sx)
    # flowing white flame mane from the poll down the neck to the withers (the Mane / Spikes traits replace it)
    with body_slot(m, "spine"):
        for k in range(9):
            t = k / 8
            c0 = Vector((0, -1.1, 3.06)).lerp(Vector((0, -0.5, 2.02)), t)
            P, N = surf(ctx, c0, (0, 0.75, 0.66))
            d = (N * 0.45 + Vector((0, 0.9, 0.3))).normalized()
            ex = d.cross(SIDE).normalized() * -1
            h = 0.72 + 0.2 * math.sin(math.pi * t)
            _holy_flame(m, P - N * 0.06, ex, d, 0.34, h, lean=0.25, outer="NeonWhite")
            if k % 2 == 1:
                for sx in (-1, 1):
                    dd = (d + Vector((sx * 0.7, 0, 0))).normalized()
                    _holy_flame(m, P - N * 0.06 + Vector((sx * 0.12, 0, 0)), dd.cross(SIDE).normalized() * -1, dd,
                                0.28, h * 0.8, lean=0.3, inner=None)
        for k, y in enumerate((-0.2, 0.3)):
            P, N = surf(ctx, (0, y, 1.74), (0, 0.15, 1))
            d = (UP + Vector((0, 0.8, 0))).normalized()
            _holy_flame(m, P - N * 0.05, SIDE, d, 0.26, 0.5 - 0.07 * k, lean=0.2)
    # ox tail ending in a big white flame plume (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 1.12, 1.94), (0, 1.46, 1.74), (0.08, 1.7, 1.86), (0.12, 1.8, 2.16)], 3)
        m.tube(tp, taper(len(tp), 0.12, 0.08), C, sides=10)
        for k in range(3):
            m.torus(tp[2 + 2 * k], 0.1 - 0.008 * k, 0.026, D, rot=align(tp[3 + 2 * k] - tp[1 + 2 * k]), segs=10,
                    rsegs=4)
        tip = tp[-1]
        for j, (dx, lean, h) in enumerate(((0.0, 0.2, 0.74), (0.3, -0.3, 0.58), (-0.3, 0.4, 0.58),
                                           (0.0, 0.1, 0.46))):
            d = Vector((dx, 0.5 + 0.4 * (j == 3), 1)).normalized()
            _holy_flame(m, tip + Vector((dx * 0.2, 0, -0.08)), Vector((1, 0, -dx)).normalized(), d, 0.34 - 0.03 * j,
                        h, lean=lean)
    _ground(m, n0)
    ctx.spine = [((0, y, 1.74), (0, 0.1, 1)) for y in (-0.35, 0.05, 0.45, 0.8)]
    ctx.back_l = ((0, 0.25, 1.76), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.25, 1.76), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.35, 1.9), (0, 0.3, 1))
    ctx.tail = ((0, 0.9, 1.8), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.2, 1.74), (-1, 0, 0.1)), ((0, -0.2, 1.74), (1, 0, 0.1)),
                      ((0, 0.4, 1.74), (-1, 0, 0.35)), ((0, 0.4, 1.74), (1, 0, 0.35))]
    ctx.horn_ang = (th_h, ph_h)
    ctx.eyes3 = [(16, 0), (24, -40), (24, 40)]
    ctx.antenna_ang = (40, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (40, 0)
    return ctx

# ==========================================================================
# HALORAY (Divine, power 7,500): giant hovering manta ray, gold halo, gold wing patterns, gold-tipped whip tail
# ==========================================================================
def _loft(m, rings, color, cls="paint", alpha=1.0, close0=True, close1=True):
    """Closed skin through a list of rings (each a closed loop of Vectors, all of the same length).
    The two open ends are closed with a fan to the ring centre."""
    import bmesh
    bm = bmesh.new()
    V = [[bm.verts.new(p) for p in ring] for ring in rings]
    n = len(rings[0])
    for i in range(len(V) - 1):
        for j in range(n):
            bm.faces.new((V[i][j], V[i][(j + 1) % n], V[i + 1][(j + 1) % n], V[i + 1][j]))
    for idx, on in ((0, close0), (-1, close1)):
        if on:
            c = bm.verts.new(sum((Vector(p) for p in rings[idx]), Vector()) / n)
            for j in range(n):
                bm.faces.new((V[idx][j], V[idx][(j + 1) % n], c))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return m._emit(bm, color, cls, alpha, True)


def _keys(keys, t):
    """Piecewise-smooth interpolation of tuples keyed by their first value."""
    if t <= keys[0][0]:
        return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            f = smoothstep((t - a[0]) / (b[0] - a[0]))
            return tuple(lerp(x, y, f) for x, y in zip(a[1:], b[1:]))
    return keys[-1][1:]


RAY_Z = 2.1                                     # hover height of the ray's mid-plane
RAY_WING_V = [0.0, 0.025, 0.08, 0.17, 0.3, 0.45, 0.6, 0.75, 0.88, 1.0]


def _ray_le_chord(u):
    return -0.8 + 1.18 * u ** 1.6, 1.58 * (1 - u) ** 0.72 + 0.015


def _ray_uv(c):
    """(u, v) on a wing from a world point (inverse of _ray_wing_pt in the plan view)."""
    u = max(0.0, min(1.0, (abs(c.x) - 0.15) / 2.0))
    yle, chord = _ray_le_chord(u)
    return u, (c.y - yle) / chord


def _ray_wing_pt(sx, u, v, side=1.0):
    """Point on the pectoral wing: u = 0 root .. 1 tip, v = 0 leading .. 1 trailing edge, side +1 top, -1 bottom."""
    x = 0.15 + 2.0 * u
    yle, chord = _ray_le_chord(u)
    zc = RAY_Z + 0.72 * u ** 2.0 - 0.04 * math.sin(math.pi * v) * u
    tt = 0.25 * (1 - u) ** 1.1 + 0.012
    f = math.sqrt(v) * (1 - v) ** 1.2 / 0.357
    h = tt * f * (1.0 if side > 0 else 0.55)
    return Vector((sx * x, yle + chord * v, zc + side * h))


def _ray_wing(m, sx, color, under):
    """One broad pectoral wing of the manta: an aerofoil loft swept back to a pointed, raised tip."""
    rings = []
    nu = 26
    for i in range(nu):
        u = (i / (nu - 1)) ** 0.92
        top = [_ray_wing_pt(sx, u, v, 1) for v in RAY_WING_V]
        bot = [_ray_wing_pt(sx, u, v, -1) for v in RAY_WING_V[-2:0:-1]]
        rings.append(top + bot)
    ob = _loft(m, rings, color)

    def paint(c, nn):
        if nn.z < -0.25:
            return under
        u, v = _ray_uv(c)
        if u > 0.82:
            return "Aurum"                             # gold wing tips
        if v > 0.86 and u > 0.1:
            return "AurumLight"                        # gold trailing-edge fringe
        return None
    _recolor(ob, paint)
    return ob


def _ray_plate(m, sx, u, v, L, W, color, lift=0.012, cls="paint"):
    """Flat gold diamond lying on the wing top at (u, v), its long axis pointing out along the span."""
    P = _ray_wing_pt(sx, u, v, 1)
    du = (_ray_wing_pt(sx, min(1, u + 0.02), v, 1) - _ray_wing_pt(sx, max(0, u - 0.02), v, 1)).normalized()
    dv = (_ray_wing_pt(sx, u, min(1, v + 0.02), 1) - _ray_wing_pt(sx, u, max(0, v - 0.02), 1)).normalized()
    nrm = du.cross(dv).normalized()
    if nrm.z < 0:
        nrm = -nrm
    ey = nrm.cross(du).normalized()
    poly = [(-L * 0.35, 0), (0, -W * 0.5), (L * 0.65, 0), (0, W * 0.5)]
    _pflat(m, poly, 0.03, color, P + nrm * lift, du, ey, cls=cls)


def _ray_line(m, sx, uv, r, color, lift=0.018, n=None):
    """Neon line drawn on the top of a wing through (u, v) control points."""
    pts = catmull([Vector(p) for p in [(a, b, 0) for a, b in uv]], 3)
    out = [_ray_wing_pt(sx, max(0.0, min(1.0, p.x)), max(0.0, min(1.0, p.y)), 1) + UP * lift for p in pts]
    m.tube(out, r if not isinstance(r, (tuple, list)) else taper(len(out), *r), color, sides=5, cls="neon")
    return out


def body_haloray(m):
    n0 = len(m.parts)
    C, D, L = "Seraph", "SeraphDark", "AurumLight"
    G = "NeonGold"
    Z = RAY_Z
    # body: flat domed disc, blunt head between the horn fins, tapering to the tail root
    keys = [(-1.04, 0.42, 0.1, 0.08, Z - 0.04), (-0.9, 0.54, 0.2, 0.13, Z - 0.02), (-0.6, 0.62, 0.3, 0.17, Z + 0.01),
            (-0.2, 0.64, 0.35, 0.19, Z + 0.02), (0.3, 0.54, 0.31, 0.17, Z + 0.01), (0.7, 0.33, 0.2, 0.12, Z - 0.02),
            (1.02, 0.12, 0.08, 0.06, Z - 0.04)]
    rings = []
    for i in range(16):
        y = lerp(-1.04, 1.02, i / 15)
        w, ht, hb, zc = _keys(keys, y)
        ring = []
        for j in range(18):
            a = 2 * math.pi * j / 18
            ca, sa = math.cos(a), math.sin(a)
            ex = 0.6                                  # superellipse: flat sides, broad back
            x = w * math.copysign(abs(ca) ** ex, ca)
            z = zc + (ht if sa > 0 else hb) * math.copysign(abs(sa) ** 0.9, sa)
            ring.append(Vector((x, y, z)))
        rings.append(ring)
    body = _loft(m, rings, C)
    _recolor(body, lambda c, nn: "AurumLight" if nn.z < -0.3 else None)
    hc = Vector((0, -0.66, Z + 0.06))
    ctx = Ctx(bvh=m.bvh([body]), color=C, dark=D, light=L,
              head_c=hc, head_r=0.42, s=1.0, foot=(0, 0.1, 1.1, 1.3), waist_z=Z, waist_c=(0, 0.0))
    # pectoral wings: broad aerofoils with gold banded tips
    for sx in (-1, 1):
        _ray_wing(m, sx, C, "AurumLight")
    # gold wing patterns: leading-edge piping, sweeping rays, rows of gold diamonds
    for sx in (-1, 1):
        _ray_line(m, sx, [(0.08, 0.1), (0.35, 0.1), (0.62, 0.12), (0.84, 0.18)], 0.026, G)
        for u0, du, ln in ((0.16, 0.14, 0.82), (0.38, 0.13, 0.8), (0.6, 0.1, 0.76)):
            _ray_line(m, sx, [(u0, 0.2), (u0 + du * 0.45, 0.45), (u0 + du, ln)], (0.028, 0.012), G)
        for u, v, L_, W_ in ((0.27, 0.36, 0.34, 0.16), (0.49, 0.34, 0.3, 0.14), (0.69, 0.3, 0.24, 0.12),
                             (0.32, 0.62, 0.22, 0.12), (0.53, 0.6, 0.2, 0.1)):
            _ray_plate(m, sx, u, v, L_, W_, "Aurum")
            _ray_plate(m, sx, u, v, L_ * 0.45, W_ * 0.4, G, lift=0.03, cls="neon")
        tip = _ray_wing_pt(sx, 1.0, 0.0, 1)
        m.sphere(tip, 0.045, G, segs=8, rings=5, cls="neon")
    # back: gold scute ridge, a glowing sun sigil between the shoulders
    for k, y in enumerate((-0.42, -0.12, 0.2, 0.48, 0.72)):
        P, N = surf(ctx, (0, y, Z), (0, 0.15, 1))
        m.cone(P - N * 0.03, 0.08 - 0.008 * k, 0.16 - 0.015 * k, L, rot=align((N + Vector((0, 0.9, 0))).normalized()),
               segs=5, smooth=False)
    P, N = surf(ctx, (0, -0.2, Z), (0, 0, 1))
    m.star(P + N * 0.02, 0.24, 0.03, "Aurum", r_in=0.1, n=8, rot=align(N))
    m.star(P + N * 0.04, 0.14, 0.03, G, r_in=0.06, n=8, rot=align(N, 22.5), cls="neon")
    for sx in (-1, 1):
        neon_line(m, surf_line(ctx, (0, 0.1, Z), (sx * 0.35, -0.6, 1), (sx * 0.5, 0.8, 0.6), n=6, lift=0.02),
                  0.022, G)
    # head: horn fins curling forward, a wide fanged maw, small glowing eyes under gold brows
    for sx in (-1, 1):
        fp = catmull([Vector((sx * 0.42, -0.9, Z)), Vector((sx * 0.5, -1.12, Z + 0.02)),
                      Vector((sx * 0.47, -1.3, Z + 0.1)), Vector((sx * 0.34, -1.36, Z + 0.24))], 3)
        m.tube(fp, taper(len(fp), 0.12, 0.025), C, sides=8, sy=0.7)
        m.tube(fp[-4:], taper(4, 0.05, 0.02), "Aurum", sides=6, sy=0.7)
        m.sphere(fp[-1], 0.035, G, segs=8, rings=5, cls="neon")
    m.sphere((0, -1.0, Z - 0.05), (0.32, 0.08, 0.06), "Maw", segs=14, rings=6)
    lip = [Vector((x, -1.05, Z - 0.0)) for x in (-0.24, -0.16, -0.08, 0.0, 0.08, 0.16, 0.24)]
    teeth_row(m, lip, (0, 0, -1), 0.07, "Bone", every=1, sides=4)
    for sx in (-1, 1):
        fang(m, (sx * 0.3, -1.04, Z - 0.02), (0, -0.25, -1), 0.13, 0.025, "Bone", sides=5)
        P, N = head_anchor(ctx, 62, sx * 50)
        fierce_eye(m, ctx, P, N, 0.095, sx, iris=G, style="glow", lid="AurumDark", fwd=0.55, tilt=20)
        horn(m, P + UP * 0.07 + Vector((sx * 0.02, 0.04, 0)), (sx * 0.4, 0.5, 0.35), 0.24, 0.045, "Aurum",
             curl=(0, 1, 0), amount=0.3, sides=6, n=3)
    # gill slits underneath
    for sx in (-1, 1):
        for k in range(4):
            P, N = surf(ctx, (sx * 0.3, -0.62 + k * 0.13, Z), (0, 0, -1))
            m.box(P - N * 0.005, (0.18, 0.025, 0.02), "AurumDark", rot=(0, 0, sx * 20),
                  bevel=0.008, bseg=1)
    # rear: small dorsal fin and pelvic claspers
    P, N = surf(ctx, (0, 0.82, Z), (0, 0, 1))
    _pflat(m, [(0, 0), (0.3, 0), (0.06, 0.26)], 0.05, C, P - N * 0.03, Vector((0, 1, 0)), UP)
    for sx in (-1, 1):
        m.sphere((sx * 0.22, 0.88, Z - 0.06), (0.1, 0.24, 0.04), C, rot=(0, 0, sx * -18), segs=10, rings=5)
    # halo of gold light above the head (the Halo traits replace it)
    with body_slot(m, "halo"):
        hp = Vector((0, -0.42, Z + 1.1))
        R = Matrix.Rotation(math.radians(14), 3, "X")
        m.torus(hp, 0.5, 0.045, G, rot=R, segs=36, rsegs=6, cls="neon")
        m.torus(hp, 0.4, 0.02, "Aurum", rot=R, segs=28, rsegs=4)
        for k in range(12):
            a = 2 * math.pi * (k + 0.5) / 12
            d = R @ Vector((math.cos(a), math.sin(a), 0))
            ln = 0.16 if k % 2 == 0 else 0.1
            m.cone(hp + d * 0.53, 0.03, ln, G, rot=align(d), segs=4, smooth=False, cls="neon")
    # long whip tail ending in a gold spear (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([Vector((0, 0.94, Z - 0.03)), Vector((0, 1.36, Z - 0.14)), Vector((0.16, 1.76, Z - 0.4)),
                      Vector((0.46, 2.02, Z - 0.46)), Vector((0.7, 2.12, Z - 0.26))], 4)
        m.tube(tp, taper(len(tp), 0.075, 0.025), C, sides=7)
        for i in range(3, len(tp) - 3, 3):
            m.torus(tp[i], 0.065 * (1 - i / len(tp)) + 0.024, 0.014, L, rot=align(tp[i + 1] - tp[i - 1]), segs=8,
                    rsegs=3)
        d = (tp[-1] - tp[-3]).normalized()
        m.crystal(tp[-2], 0.07, 0.34, "Aurum", rot=align(d), sides=4, tip=0.4)
        m.crystal(tp[-2] + d * 0.02, 0.035, 0.28, G, rot=align(d, 45), sides=4, tip=0.4, cls="neon")
    # pillar of holy light falling from the belly to a glowing pool (the ground traits replace the pool)
    bz = surf(ctx, (0, -0.1, Z), (0, 0, -1))[0].z
    m.lathe([(0.78, 0.02), (0.52, 0.5), (0.34, 1.1), (0.28, bz - 0.05)], "GoldLight", segs=20, cls="glass",
            alpha=0.18, cap_bottom=False, cap_top=False, loc=(0, -0.1, 0))
    for k in range(9):
        a = k * 2.1
        zz = 0.3 + k * (bz - 0.5) / 8
        r = lerp(0.62, 0.26, zz / bz)
        P = Vector((math.cos(a) * r, -0.1 + math.sin(a) * r, zz))
        m.star(P, 0.07, 0.02, G if k % 2 == 0 else "NeonWhite", r_in=0.022, n=4, rot=(90, 0, math.degrees(a) + 90),
               cls="neon")
    with body_slot(m, "ground"):
        m.sphere((0, -0.1, 0.02), (0.86, 0.86, 0.035), "GoldLight", segs=24, rings=5, cls="glass", alpha=0.4)
        m.torus((0, -0.1, 0.03), 0.82, 0.03, G, segs=36, rsegs=4, cls="neon")
        m.torus((0, -0.1, 0.03), 0.5, 0.018, G, segs=28, rsegs=4, cls="neon")
        for k in range(8):
            a = 2 * math.pi * k / 8
            m.cone((math.cos(a) * 0.62, -0.1 + math.sin(a) * 0.62, 0.02), 0.04, 0.14, G,
                   rot=(90, 0, math.degrees(a) - 90), segs=4, smooth=False, cls="neon")
    _ground(m, n0)
    ctx.spine = [((0, y, Z), (0, 0.15, 1)) for y in (-0.5, -0.1, 0.3, 0.65)]
    ctx.back_l = ((0, 0.1, Z + 0.05), (-0.8, 0.1, 0.6))
    ctx.back_r = ((0, 0.1, Z + 0.05), (0.8, 0.1, 0.6))
    ctx.wings = ((0, -0.1, Z + 0.1), (0, 0.1, 1))
    ctx.tail = ((0, 0.9, Z), (0, 1, 0.0))
    ctx.glow_spots = [((0, -0.35, Z), (-1, 0, 0.35)), ((0, -0.35, Z), (1, 0, 0.35)),
                      ((0, 0.35, Z), (-1, 0, 0.45)), ((0, 0.35, Z), (1, 0, 0.45))]
    ctx.horn_ang = (42, 40)
    ctx.eyes3 = [(36, 0), (46, -36), (46, 36)]
    ctx.antenna_ang = (30, 0)
    ctx.hat_ang = (14, 180)
    ctx.unicorn_ang = (46, 0)
    return ctx

# ==========================================================================
# SUNSCARAB (Divine, power 9,000): giant golden scarab, lapis-blue wing cases edged in gold, a sun disc on its horn
# ==========================================================================
def body_sunscarab(m):
    n0 = len(m.parts)
    C, D, L = "Aurum", "AurumDark", "AurumLight"
    B, BD, BL = "Royal", "RoyalDark", "RoyalLight"
    G = "NeonGold"
    # wing cases: two lapis-blue half-domes meeting at a gold seam, a gold belly below
    ec = Vector((0, 0.42, 1.2))
    er = (0.94, 1.14, 0.8)
    halves = []
    for sx in (-1, 1):
        e = m.sphere(ec, er, B, segs=22, rings=11)
        for v in e.data.vertices:
            p = v.co - ec
            if p.x * sx < 0:
                p.x *= 0.02
            k = smoothstep((p.y / er[1] - 0.1) / 0.9)           # rear: narrower and lower
            p.x *= 1.0 - 0.22 * k
            if p.z > 0:
                p.z *= 1.0 - 0.16 * k
            p.x += sx * 0.035
            p.z = max(p.z, -0.26)
            v.co = ec + p
        halves.append(e)
    belly = m.sphere((0, 0.32, 0.94), (0.74, 1.04, 0.34), D, segs=18, rings=9)
    PC = Vector((0, -0.56, 1.26))
    pron = m.sphere(PC, (0.82, 0.54, 0.6), C, rot=(-18, 0, 0), segs=22, rings=11, cut_below=0.88)
    hc = Vector((0, -1.04, 1.18))
    head = m.sphere(hc, (0.42, 0.38, 0.3), C, segs=18, rings=10)
    shell = halves + [pron, head]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, -0.86, 1.32)), head_r=0.5, s=0.95, foot=(0, 0.1, 1.5, 1.8), waist_z=0.98,
              waist_c=(0, 0.25))
    pctx = Ctx(bvh=m.bvh([pron]))
    ectx = Ctx(bvh=m.bvh(halves))
    # gold rims round the wing cases, a glowing seam, rows of gold studs and blue grooves
    sc0 = ec + Vector((0.035, 0, 0))
    seam = surf_line(ectx, sc0, (0, -1, 0.5), (0, 0, 1), n=6, lift=0.0)[:-1]
    seam += surf_line(ectx, sc0, (0, 0, 1), (0, 1, -0.45), n=7, lift=0.0)
    seam = [p + Vector((-0.035, 0, 0.035)) for p in seam]          # the halves part along x = 0
    m.tube(seam, 0.06, C, sides=8)
    neon_line(m, [p + UP * 0.03 for p in seam], 0.032, G)
    for sx in (-1, 1):
        rim = surf_line(ectx, ec, (sx * 1, -0.45, -0.32), (sx * 0.2, 1, -0.3), n=11, lift=0.0)
        m.tube(rim, 0.055, C, sides=8)
        front = surf_line(ectx, ec, (sx * 0.06, -0.8, 0.45), (sx * 1, -0.6, -0.3), n=6, lift=0.0)
        m.tube(front, 0.05, C, sides=8)
        for row, (a, b) in enumerate((((sx * 0.35, -0.4, 1), (sx * 0.32, 0.7, 0.4)),
                                      ((sx * 0.75, -0.35, 0.6), (sx * 0.72, 0.6, 0.1)))):
            groove = surf_line(ectx, ec, a, b, n=6, lift=0.0)
            m.tube(groove, 0.022, BD, sides=5)
            for j in (1, 3):
                m.sphere(groove[j], 0.05, L, segs=8, rings=5)
        for y in (0.66, 0.82):                         # gold bands across the rear of the wing case
            band = surf_line(ectx, ec, (sx * 0.05, y, 1 - y * 0.6), (sx * 1, y * 0.8, -0.25), n=6, lift=0.0)
            m.tube(band, 0.04, C, sides=6)
        P, N = surf(ectx, ec, (sx * 0.5, -0.1, 0.8))
        decal(m, ctx, P, N, (0.07, 0.3), BL, flat=0.1, segs=12)
    # gold shield over the shoulders with raised ribs and a glowing sun sigil
    for sx in (-1, 1):
        rib = surf_line(pctx, PC, (sx * 0.15, -0.8, 0.6), (sx * 0.9, -0.2, 0.3), n=6, lift=0.0)
        m.tube(rib, taper(6, 0.045, 0.02), L, sides=6)
        rib = surf_line(pctx, PC, (sx * 0.3, -0.3, 1), (sx * 0.75, 0.3, 0.6), n=5, lift=0.0)
        m.tube(rib, taper(5, 0.04, 0.02), D, sides=6)
    rib = surf_line(pctx, PC, (0, -0.8, 0.6), (0, 0.4, 1), n=6, lift=0.0)
    m.tube(rib, 0.05, L, sides=6)
    # sun-ray rake: a fan of gold teeth on the front of the head
    for k in range(6):
        a = math.radians(-62 + k * 24.8)
        d = Vector((math.sin(a), -math.cos(a) * 0.9, 0.18)).normalized()
        P, N = surf(ctx, hc, (math.sin(a) * 0.8, -1, -0.1))
        spike(m, P - d * 0.04, d, 0.06, 0.24, L, sides=4)
    # glowing gold eyes under the shield edge, lamellate antennae
    hb = m.bvh([head])
    for sx in (-1, 1):
        hit, nrm, _, _ = hb.ray_cast(hc + Vector((sx * 0.85, -0.45, 0.25)) * 4, -Vector((sx * 0.85, -0.45, 0.25)), 9)
        P, N = hit, (nrm if nrm.dot(Vector((sx, -0.45, 0.25))) > 0 else -nrm)
        fierce_eye(m, ctx, P, N, 0.085, sx, iris=G, style="glow", lid=D, fwd=0.45)
        a0 = P + Vector((0, -0.06, -0.08))
        ant = catmull([a0, a0 + Vector((sx * 0.16, -0.18, -0.04)), a0 + Vector((sx * 0.3, -0.26, 0.04))], 2)
        m.tube(ant, 0.022, D, sides=5)
        for k in range(3):
            d = Vector((sx * 0.4, -0.6, 0.5 - 0.35 * k)).normalized()
            m.sphere(ant[-1] + d * 0.06, (0.075, 0.02, 0.04), L, rot=align(d) @ Matrix.Rotation(1.57, 3, "X"),
                     segs=8, rings=4)
    # the great horn: up from the brow, forked at the top to cradle the sun
    hp = catmull([Vector((0, -1.0, 1.3)), Vector((0, -1.3, 1.72)), Vector((0, -1.34, 2.16)),
                  Vector((0, -1.2, 2.46))], 3)
    m.tube(hp, taper(len(hp), 0.24, 0.11), C, sides=10)
    for k in (2, 4, 6):
        m.torus(hp[k], 0.21 - 0.02 * k, 0.035, D, rot=align(hp[k + 1] - hp[k - 1]), segs=12, rsegs=4)
    spike(m, hp[3] + Vector((0, 0.12, 0.02)), (0, 1, 0.5), 0.06, 0.26, D, sides=4)
    for sx in (-1, 1):
        fk = catmull([hp[-1], hp[-1] + Vector((sx * 0.22, 0.0, 0.12)), hp[-1] + Vector((sx * 0.4, 0.0, 0.4)),
                      hp[-1] + Vector((sx * 0.36, 0.0, 0.7))], 3)
        m.tube(fk, taper(len(fk), 0.1, 0.025), C, sides=7)
        spike(m, fk[3], (sx, 0, -0.4), 0.035, 0.16, D, sides=4)
    # sun disc held up on the horn (the Halo traits replace it)
    with body_slot(m, "halo"):
        sc = hp[-1] + Vector((0, -0.04, 0.58))
        R = align(FWD)
        m.cyl(sc + Vector((0, 0.05, 0)), 0.5, 0.1, G, rot=R, segs=28, cls="neon")
        m.cyl(sc + Vector((0, 0.12, 0)), 0.84, 0.02, "GoldLight", rot=R, segs=28, cls="glass", alpha=0.28)
        m.torus(sc, 0.52, 0.055, C, rot=R, segs=28, rsegs=6)
        m.torus(sc + Vector((0, -0.04, 0)), 0.28, 0.03, C, rot=R, segs=20, rsegs=4)
        m.sphere(sc + Vector((0, -0.04, 0)), (0.16, 0.05, 0.16), "NeonWhite", segs=14, rings=6, cls="neon")
        for k in range(16):
            a = 2 * math.pi * (k + 0.5) / 16
            d = Vector((math.cos(a), 0, math.sin(a)))
            ln = 0.2 if k % 2 == 0 else 0.12
            m.cone(sc + d * 0.54, 0.05, ln + 0.04, G if k % 2 == 0 else L, rot=align(d), segs=4, smooth=False,
                   cls="neon" if k % 2 == 0 else "paint")
    # six legs: gold digging forelegs with rake teeth, long walking legs, blue joints
    for sx in (-1, 1):
        for hip, kn, an, ft, rake, sp in (((0.44, -0.64, 0.86), (0.98, -0.98, 1.12), (1.18, -1.38, 0.36),
                                           (1.24, -1.66, 0.0), 4, 0),
                                          ((0.56, 0.04, 0.82), (1.12, 0.08, 1.14), (1.44, 0.38, 0.36),
                                           (1.58, 0.54, 0.0), 0, 2),
                                          ((0.5, 0.6, 0.8), (1.02, 0.96, 1.1), (1.28, 1.4, 0.34),
                                           (1.38, 1.7, 0.0), 0, 2)):
            _insect_leg(m, (sx * hip[0], hip[1], hip[2]), (sx * kn[0], kn[1], kn[2]), (sx * an[0], an[1], an[2]),
                        (sx * ft[0], ft[1], ft[2]), 0.14, C, D, joint=B, spurs=sp, rake=rake)
    _ground(m, n0)
    ctx.spine = [((0, -0.5, 1.2), (0, -0.1, 1)), ((0, 0.1, 1.2), (0, 0.05, 1)), ((0, 0.55, 1.2), (0, 0.3, 1)),
                 ((0, 0.95, 1.1), (0, 0.6, 1))]
    ctx.back_l = ((0, 0.45, 1.2), (-0.85, 0.2, 0.6))
    ctx.back_r = ((0, 0.45, 1.2), (0.85, 0.2, 0.6))
    ctx.wings = ((0, 0.15, 1.25), (0, 0.1, 1))
    ctx.tail = ((0, 1.3, 1.05), (0, 1, 0.1))
    ctx.glow_spots = [((0, 0.2, 1.2), (-1, 0, 0.4)), ((0, 0.2, 1.2), (1, 0, 0.4)),
                      ((0, 0.85, 1.15), (-0.9, 0.3, 0.4)), ((0, 0.85, 1.15), (0.9, 0.3, 0.4))]
    ctx.horn_ang = (52, 52)
    ctx.eyes3 = [(56, 0), (50, -38), (50, 38)]
    ctx.antenna_ang = (40, 30)
    ctx.hat_ang = (30, 180)
    ctx.unicorn_ang = (70, 0)
    return ctx

BODIES = dict(Thunderbird=body_thunderbird, Wyvern=body_wyvern, Prismstag=body_prismstag,
              Shardback=body_shardback, Glasswing=body_glasswing, Qilin=body_qilin,
              Haloray=body_haloray, Sunscarab=body_sunscarab)
BODY_DESC = dict(
    Thunderbird="Mythic - huge royal-blue storm eagle with wings spread high, neon lightning bolts down every "
                "flight feather, a jagged crest, glowing yellow eyes and sparks crackling round the wingtips",
    Wyvern="Mythic - two-legged forest-green dragon whose wings are its arms, a long neck, a crown of bone "
           "horns, a barbed tail and a throat glowing neon mint",
    Prismstag="Chromatic - white stag with huge crystal antlers whose tines split into rainbow colours, prism "
              "hooves, a glowing rune on the brow and a rainbow fan of light across its flanks",
    Shardback="Chromatic - armoured basalt ankylosaur whose back is a field of rainbow crystal spikes, with "
              "glowing pink seams, back-swept head horns and a crystal club on its tail",
    Glasswing="Chromatic - giant black butterfly whose raised wings are stained glass: rainbow panes in dark "
              "lead lines with glowing rim beads, white glowing eyes and curled antennae",
    Qilin="Divine - regal hooved beast in golden dragon scales with a flowing white flame mane, jade antlers, a "
          "glowing pearl on its brow, long whiskers and little clouds round its hooves",
    Haloray="Divine - giant manta ray hovering on a pillar of holy light, a gold halo above its head, glowing gold "
            "patterns on its wings, curled horn fins and a whip tail tipped with a gold spear",
    Sunscarab="Divine - giant golden scarab with lapis-blue wing cases edged in gold, a fan of sun-ray teeth on its "
              "head and a glowing sun disc held high in the fork of its great horn",
)
