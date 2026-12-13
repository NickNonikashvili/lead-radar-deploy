"""
v0.3 bodies, tiers Secret + Divine:
    Secret  Reaper, Golem, Demon
    Divine  Angel, Phoenix

Cool-creature style: see bodies_tier_a.py and the v0.3 section of mutant_base.py.
Secret bodies are dark and mysterious; Divine bodies are radiant and holy-powerful.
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
def _hash(i, seed=0):
    x = math.sin(i * 12.9898 + seed * 78.233 + 0.5) * 43758.5453
    return x - math.floor(x)


def _basis(x, y):
    """Rotation whose local X = x and local Y lies in the (x, y) plane (local Z = x cross y)."""
    x = Vector(x).normalized()
    z = x.cross(Vector(y)).normalized()
    y = z.cross(x).normalized()
    return Matrix((x, y, z)).transposed()


def _flat(m, poly, depth, color, root, ex, ey, bevel=0.0, cls="paint"):
    """Extrude a 2D polygon (x along ex, y along ey) standing at root."""
    return m.extrude(poly, depth, color, loc=Vector(root), rot=_basis(ex, ey), bevel=bevel, cls=cls)


def _rock(m, loc, r, color, seed=0, rot=None, jag=0.14, subdiv=1, flat_below=None, cls="paint"):
    """Faceted rock: an icosphere with jittered vertices (flat shaded)."""
    ob = m.ico(loc, r, color, rot=rot, subdiv=subdiv, cls=cls)
    c = Vector(loc)
    for i, v in enumerate(ob.data.vertices):
        v.co = c + (v.co - c) * (1.0 + jag * (2.0 * _hash(i, seed) - 1.0))
    if flat_below is not None:
        clamp_z(ob, flat_below)
    return ob


def _blade_poly(L, w, tip=0.72, back=0.12):
    """Sharp feather / blade outline along +x, base at the origin."""
    return [(0.0, -w * 0.32), (L * back, -w * 0.5), (L * tip, -w * 0.42), (L, 0.0), (L * tip, w * 0.48),
            (L * back, w * 0.5), (0.0, w * 0.32)]


def _flame_poly(w, h, lean=0.0):
    """Stylised sharp flame: round base at (0, 0), main tongue at (lean*w, h), side tongues."""
    pts = [(0.0, -0.02), (0.3, 0.04), (0.48, 0.22), (0.46, 0.42), (0.62, 0.6), (0.3, 0.56), (0.3, 0.74),
           (0.1 + lean, 1.0), (-0.04, 0.74), (-0.18, 0.66), (-0.5, 0.86), (-0.34, 0.5), (-0.5, 0.3),
           (-0.36, 0.08)]
    return [(x * w, y * h) for x, y in pts]


def _flame(m, root, ex, ey, w, h, outer="NeonOrange", inner="NeonYellow", depth=0.06, lean=0.0):
    """Two-layer neon flame in the plane (ex, ey), base at root, rising along ey."""
    _flat(m, _flame_poly(w, h, lean), depth, outer, root, ex, ey, cls="neon")
    if inner:
        ey2 = Vector(ey).normalized()
        _flat(m, _flame_poly(w * 0.52, h * 0.58, lean * 0.6), depth * 1.6, inner, Vector(root) + ey2 * h * 0.06,
              ex, ey, cls="neon")


def _crack(m, ctx, core, d0, d1, n=6, jit=0.12, seed=0, r=0.03, color="NeonOrange", lift=0.012):
    """Jagged glowing crack running over the body surface from ray d0 to ray d1."""
    d0, d1 = Vector(d0).normalized(), Vector(d1).normalized()
    t1, t2 = tangent_frame(d0.lerp(d1, 0.5).normalized())
    pts = []
    for i in range(n):
        f = i / (n - 1)
        j = 0.0 if i in (0, n - 1) else jit * (2 * _hash(i, seed) - 1)
        d = (d0.lerp(d1, f) + t1 * j + t2 * j * 0.4).normalized()
        P, N = surf(ctx, core, d)
        pts.append(P + N * lift)
    m.tube(pts, taper(len(pts), r, r * 0.45), color, sides=6, cls="neon")
    return pts


def _chain(m, pts, link=0.1, r=0.022, color="SteelDark"):
    """Chain of alternating links along a polyline."""
    pts = [Vector(p) for p in pts]
    dense = catmull(pts, 6)
    acc, out = 0.0, [dense[0]]
    for a, b in zip(dense[:-1], dense[1:]):
        acc += (b - a).length
        if acc >= link * 1.3:
            out.append(b)
            acc = 0.0
    for i in range(len(out) - 1):
        a, b = out[i], out[i + 1]
        t = (b - a).normalized()
        c = (a + b) / 2
        side = t.cross(UP if abs(t.z) < 0.9 else SIDE).normalized()
        R = _basis(t, side) if i % 2 == 0 else _basis(t, t.cross(side))
        m.torus(c, link * 0.62, r, color, rot=R, scale=(1.0, 0.62, 1.0), segs=8, rsegs=4)


def _wing_axes(sx, back=0.45, lift=0.15, tilt=0.25):
    """Wing plane axes: ex points out (and back), ey up; works for both sides (sx = -1 / +1)."""
    ex = Vector((sx, back, lift)).normalized()
    ey = Vector((0, tilt, 1)).normalized()
    ey = (ey - ex * ey.dot(ex)).normalized()
    return ex, ey


def _feather_wing(m, root, ex, ey, arm, layers, S, arm_color, arm_r=0.08, depth=0.04):
    """Wing in the (ex, ey) plane from 2D arm control points. layers = [(feathers, colours, lift), ...] back to
    front; feathers = (u 0..1 along the arm, angle deg in the wing plane, length, width). Sharp blade feathers."""
    root = Vector(root)
    ez = ex.cross(ey).normalized()
    fz = ez if ez.y < 0 else -ez                     # the side that faces the front
    apts2 = catmull([Vector((x, y, 0)) for x, y in arm], 4)
    n = len(apts2) - 1

    def at(u):
        f = max(0.0, min(1.0, u)) * n
        i = min(int(f), n - 1)
        return apts2[i].lerp(apts2[i + 1], f - i)

    for li, (feathers, cols, lift) in enumerate(layers):
        for k, (u, ang, Lf, w) in enumerate(feathers):
            p = at(u)
            a = math.radians(ang)
            fx = ex * math.cos(a) + ey * math.sin(a)
            fy = ez.cross(fx).normalized()
            base = root + (ex * p.x + ey * p.y) * S + fz * (lift + 0.012 * (k % 2))
            _flat(m, _blade_poly(Lf * S, w * S), depth, cols[k % len(cols)], base, fx, fy)
    wpts = [root + (ex * p.x + ey * p.y) * S + fz * 0.03 for p in apts2]
    m.tube(wpts, taper(len(wpts), arm_r * S, arm_r * 0.4 * S), arm_color, sides=8)
    return wpts, at


# ==========================================================================
# REAPER (Secret, power 1,800): floating hooded wraith with a scythe
# ==========================================================================
def _bone_hand(m, wrist, fwd, up, size=1.0, curl=0.7, spread=1.0):
    """Skeletal claw hand: a bony palm and four long hooked fingers."""
    fwd = Vector(fwd).normalized()
    up = (Vector(up) - fwd * Vector(up).dot(fwd)).normalized()
    side = fwd.cross(up).normalized()
    palm = Vector(wrist) + fwd * 0.1 * size
    m.sphere(palm, (0.12 * size, 0.11 * size, 0.055 * size), "Bone", rot=Matrix((side, fwd, up)).transposed(),
             segs=10, rings=6)
    for k in range(4):
        o = (k - 1.5)
        base = palm + fwd * 0.08 * size + side * o * 0.07 * size
        d = (fwd + side * o * 0.22 * spread).normalized()
        p1 = base + d * 0.17 * size
        p2 = p1 + (d * (1 - curl * 0.5) - up * curl * 0.6).normalized() * 0.15 * size
        p3 = p2 + (d * 0.25 - up).normalized() * 0.13 * size
        pts = catmull([base, p1, p2, p3], 2)
        m.tube(pts, taper(len(pts), 0.032 * size, 0.0, 1.3), "Bone", sides=6)
        m.sphere(p1, 0.036 * size, "BoneDark", segs=8, rings=5)
    tb = palm - side * 0.1 * size
    tpts = catmull([tb, tb + (fwd * 0.5 - side * 0.8).normalized() * 0.13 * size,
                    tb + fwd * 0.2 * size - side * 0.12 * size - up * 0.1 * size], 2)
    m.tube(tpts, taper(len(tpts), 0.03 * size, 0.0, 1.3), "Bone", sides=6)


def _rag_poly(w, L, seed):
    """Tattered cloth strip hanging down from (0, 0): ragged pointed bottom."""
    a, b = _hash(1, seed), _hash(2, seed)
    return [(-w * 0.5, 0.0), (w * 0.5, 0.0), (w * 0.42, -L * (0.55 + 0.1 * a)), (w * 0.12, -L * (0.7 + 0.1 * b)),
            (w * 0.22, -L), (-w * 0.08, -L * 0.82), (-w * 0.3, -L * (0.92 - 0.1 * a)), (-w * 0.36, -L * 0.6)]


def body_reaper(m):
    C, D, L = "Wraith", "WraithDark", "WraithLight"
    # --- cloak: a flared robe with a jagged hem, leaning in, the bottom trailing back as it glides
    prof = [(0, 0.86), (1.0, 0.42), (0.93, 0.78), (0.83, 1.1), (0.72, 1.55), (0.66, 1.98), (0.69, 2.3),
            (0.8, 2.6), (0.74, 2.8), (0.5, 2.98), (0.22, 3.08), (0, 3.1)]
    segs = 30
    cloak = m.lathe(prof, C, segs=segs)
    for v in cloak.data.vertices:
        z = v.co.z
        a = math.atan2(v.co.y, v.co.x) % (2 * math.pi)
        i = int(round(a / (2 * math.pi) * segs)) % segs
        if z < 0.5 and (v.co.x ** 2 + v.co.y ** 2) > 0.2:      # hem ring: long ragged points and notches
            if i % 2 == 0:
                v.co.z = 0.3 + 0.14 * _hash(i, 3)
                v.co.x *= 1.08
                v.co.y *= 1.08
            else:
                v.co.z = 0.64 + 0.08 * _hash(i, 4)
        z = v.co.z
        v.co.x *= 1.0 + 0.18 * smoothstep((z - 1.9) / 0.66)    # broad shoulders
        v.co.y *= 0.86
        v.co.y += 0.36 * (1.0 - smoothstep((z - 0.3) / 1.8)) ** 1.5 - 0.22 * (z / 3.1) ** 2
    # --- hood: a deep cowl (a revolved shell open to the front), dark void inside
    head_c = Vector((0, -0.38, 3.32))
    ax = Vector((0, -1, -0.28)).normalized()
    hood_prof = [(0, -0.62), (0.3, -0.56), (0.5, -0.38), (0.58, -0.1), (0.57, 0.16), (0.5, 0.38), (0.43, 0.52),
                 (0.36, 0.53), (0.32, 0.42), (0.33, 0.15), (0.3, -0.12), (0.18, -0.3), (0, -0.34)]
    hood = m.lathe(hood_prof, C, loc=head_c, rot=align(ax), segs=24, scale=(0.95, 1.18, 1.0))
    shell = [cloak, hood]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=head_c + Vector((0, 0.05, 0.05)), head_r=0.6, s=0.95, foot=(0, 0.15, 1.15, 1.15),
              waist_z=1.62, waist_c=(0, 0.02))
    m.sphere(head_c + ax * 0.04, (0.3, 0.33, 0.3), "Black", rot=align(ax), segs=14, rings=8)
    m.torus(head_c + ax * 0.5, 0.39, 0.055, L, rot=align(ax), scale=(0.95, 1.18, 1.0), segs=24, rsegs=6)
    # pointed cowl peak, swept back
    pk = catmull([head_c + Vector((0, 0.1, 0.42)), head_c + Vector((0, 0.42, 0.66)), head_c + Vector((0, 0.78, 0.7)),
                  head_c + Vector((0, 1.08, 0.5))], 3)
    m.tube(pk, taper(len(pk), 0.34, 0.0, 0.8), C, sides=10)
    # glowing eyes deep inside the hood
    for sx in (-1, 1):
        c = head_c + ax * 0.33 + Vector((sx * 0.13, 0, 0.03))
        m.eye(c, 0.09, look=(sx * 0.12, -1, -0.12), style="glow", iris="NeonCyan", tilt=sx * 20)
    # --- tattered strips over the cloak (layers of rags)
    for k, (a, w, Lr, col) in enumerate(((-70, 0.34, 1.15, L), (-35, 0.3, 1.0, C), (-110, 0.32, 1.2, D),
                                         (-150, 0.3, 1.0, L), (5, 0.3, 1.1, D), (40, 0.34, 1.2, L),
                                         (85, 0.32, 1.05, C), (130, 0.3, 1.2, L), (175, 0.34, 1.1, D),
                                         (215, 0.3, 1.0, L), (255, 0.3, 1.15, C), (300, 0.32, 1.1, L))):
        t = math.radians(a)
        d = Vector((math.cos(t), math.sin(t), 0))
        P1, N1 = surf(ctx, (0, 0.1, 1.68), d)
        P0, _ = surf(ctx, (0, 0.1, 0.9), d)
        ey = (P1 - P0).normalized()
        ex = N1.cross(UP).normalized()
        _flat(m, _rag_poly(w, Lr + 0.3, k), 0.035, col, P1 + N1 * 0.03, ex, ey)
    # shoulder mantle: a ring of short jagged flaps
    for k in range(10):
        t = math.radians(k * 36 + 18)
        d = Vector((math.cos(t), math.sin(t), 0.9)).normalized()
        P, N = surf(ctx, (0, -0.1, 2.44), d)
        ex = N.cross(UP).normalized()
        ey = (UP * 0.4 + N).normalized().cross(ex).normalized() * -1
        _flat(m, _rag_poly(0.42, 0.62, k + 20), 0.04, L if k % 2 else C, P + N * 0.04, ex, -ey)
    # --- arms: bell sleeves with rags hanging under them, bony claws
    sh = Vector((-0.74, -0.14, 2.62))
    el = Vector((-1.06, -0.38, 2.04))
    wr = Vector((-0.9, -1.0, 1.92))
    pts = catmull([sh, el, wr], 3)
    m.tube(pts, [0.24, 0.23, 0.21, 0.2, 0.22, 0.26, 0.3], C, sides=12)
    ad = (wr - el).normalized()
    m.sphere(wr + ad * 0.01, (0.24, 0.24, 0.04), "Black", rot=align(ad), segs=12, rings=6)
    _bone_hand(m, wr - ad * 0.04, (wr - el) + Vector((0, -0.2, 0.15)), (0, -0.2, 1), size=1.25, curl=0.75)
    for k, f in enumerate((0.55, 0.85)):
        q = el.lerp(wr, f) - UP * 0.16
        _flat(m, _rag_poly(0.28, 0.55 + 0.1 * k, 50 + k), 0.03, L if k else C, q, ad, UP)
    # the scythe (right hand)
    B = Vector((1.1, -0.72, 0.34))
    T = Vector((0.96, -0.36, 4.2))
    s = (T - B).normalized()
    m.tube([B, T], 0.058, "Obsidian", sides=10)
    m.cone(B + s * 0.02, 0.07, 0.3, "Steel", rot=align(-s), segs=6, smooth=False)
    for f in (0.12, 0.5, 0.86):
        q = B.lerp(T, f)
        m.cyl(q - s * 0.05, 0.075, 0.1, "Bone", rot=align(s), segs=10)
    for f in (0.66, 0.72):
        m.torus(B.lerp(T, f), 0.066, 0.014, "NeonCyan", rot=align(s), segs=12, rsegs=4, cls="neon")
    G = B.lerp(T, (2.12 - B.z) / (T.z - B.z))
    u = (Vector((-1, 0.35, 0)) - s * Vector((-1, 0.35, 0)).dot(s)).normalized()
    v = s.cross(u)
    sh = Vector((0.74, -0.14, 2.62))
    el = Vector((1.12, 0.0, 2.06))
    wr = G + u * 0.19 - s * 0.02
    pts = catmull([sh, el, wr], 3)
    m.tube(pts, [0.24, 0.23, 0.21, 0.2, 0.22, 0.25, 0.28], C, sides=12)
    m.sphere(wr, (0.23, 0.23, 0.04), "Black", rot=align(wr - el), segs=12, rings=6)
    _flat(m, _rag_poly(0.28, 0.6, 60), 0.03, L, el.lerp(wr, 0.6) - UP * 0.16, (wr - el).normalized(), UP)
    m.sphere(G + u * 0.1, (0.07, 0.11, 0.12), "Bone", rot=Matrix((v, s, u)).transposed(), segs=10, rings=6)
    for k in range(4):
        c = G + s * (k - 1.2) * 0.075
        ring = [c + (u * math.cos(math.radians(a)) + v * math.sin(math.radians(a))) * 0.095
                for a in range(10, 290, 40)]
        m.tube(ring, taper(len(ring), 0.034, 0.012), "Bone", sides=6)
    # collar, skull and hooked blade
    m.cyl(T - s * 0.22, 0.085, 0.2, "SteelDark", rot=align(s), segs=8)
    m.cone(T - s * 0.03, 0.05, 0.22, "Steel", rot=align(s), segs=6, smooth=False)
    m.sphere(T - s * 0.32 - u * 0.02, (0.11, 0.1, 0.12), "Bone", segs=12, rings=8)
    for sx in (-1, 1):
        m.sphere(T - s * 0.31 + Vector((sx * 0.04, -0.09, 0.0)), 0.03, "NeonCyan", segs=8, rings=5, cls="neon")
    ex = Vector((1, 0.6, 0)).normalized()
    blade = [(-0.05, 0.12), (0.35, 0.26), (0.75, 0.27), (1.1, 0.12), (1.34, -0.14), (1.46, -0.48), (1.48, -0.76),
             (1.32, -0.42), (1.08, -0.16), (0.74, -0.03), (0.36, -0.03), (0.0, -0.12)]
    root = T - s * 0.2
    _flat(m, blade, 0.05, "Steel", root, ex, UP, bevel=0.015)
    edge = [root + ex * x + UP * (y - 0.012) for x, y in reversed(blade[6:])]
    m.tube(edge, taper(len(edge), 0.03, 0.016), "NeonCyan", sides=6, cls="neon")
    # --- chain belt sagging across the front
    belt = [surf(ctx, (0, 0.0, 1.62), (math.cos(math.radians(a)), math.sin(math.radians(a)), 0))[0]
            for a in range(180, 361, 20)]
    belt = [p + Vector((0, -0.03, -0.22 * math.sin(math.pi * i / (len(belt) - 1)))) for i, p in enumerate(belt)]
    _chain(m, belt, link=0.11, r=0.024, color="SteelDark")
    # --- smoky wisps trailing from the hem and curling over the ground (the ground traits replace them)
    with body_slot(m, "ground"):
        for k, (a, ln) in enumerate(((-150, 0.45), (-30, 0.45), (10, 0.9), (50, 0.75), (90, 0.7), (130, 0.75),
                                     (170, 0.9))):
            t = math.radians(a)
            d = Vector((math.cos(t), math.sin(t), 0))
            sd = d.cross(UP) * (1 if k % 2 else -1)
            P, N = surf(ctx, (0, 0.2, 0.5), d)
            S0 = P - UP * 0.02
            back = Vector((d.x * 0.5, 1.0, 0)).normalized() if d.y > -0.3 else d
            g1 = Vector((S0.x + d.x * 0.12, S0.y + d.y * 0.12 + 0.12, 0.07))
            g2 = g1 + back * ln * 0.6 + sd * 0.08 + Vector((0, 0, -0.03))
            g3 = g2 + back * ln * 0.4 + sd * 0.18 + Vector((0, 0, 0.04))
            pts = catmull([S0, S0 + d * 0.06 - UP * 0.14, g1, g2, g3], 3)
            m.tube(pts, taper(len(pts), 0.1, 0.0, 0.7), L if k % 2 else C, sides=8)
    ctx.spine = [((0, 0.0, z), (0, 1, 0.25)) for z in (2.62, 2.2, 1.78, 1.36)]
    ctx.back_l = ((0, 0.05, 2.05), (-0.7, 0.8, 0.35))
    ctx.back_r = ((0, 0.05, 2.05), (0.7, 0.8, 0.35))
    ctx.wings = ((0, 0.0, 2.5), (0, 1, 0.3))
    ctx.tail = ((0, 0.15, 1.05), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0.05, 1.4), (-1, -0.2, 0.1)), ((0, 0.05, 1.4), (1, -0.2, 0.1)),
                      ((0, 0.05, 2.05), (-0.8, 0.6, 0.2)), ((0, 0.05, 2.05), (0.8, 0.6, 0.2))]
    ctx.horn_ang = (36, 52)
    ctx.eyes3 = [(28, 0), (36, -40), (36, 40)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (30, 0)
    return ctx


# ==========================================================================
# GOLEM (Secret, power 2,600): hulking obsidian golem with lava cracks
# ==========================================================================
def body_golem(m):
    C, D, L = "ObsidianLight", "Obsidian", "Ash"
    torso = _rock(m, (0, 0.0, 2.05), (1.0, 0.78, 0.84), C, seed=1, subdiv=2, jag=0.07, rot=(14, 0, 0))
    cz = Vector((0, -0.78, 2.1))
    for v in torso.data.vertices:                       # a crater in the chest for the core
        dv = v.co - cz
        dd = math.sqrt(dv.x ** 2 + dv.z ** 2)
        if dv.y < 0.3 and dd < 0.46:
            v.co.y += (0.46 - dd) * 0.55
    pelvis = _rock(m, (0, 0.2, 1.2), (0.66, 0.52, 0.42), D, seed=2, jag=0.12)
    head_c = Vector((0, -0.86, 2.95))
    head = _rock(m, head_c, (0.4, 0.37, 0.35), C, seed=3, jag=0.1)
    jaw = _rock(m, (0, -1.0, 2.7), (0.33, 0.24, 0.15), D, seed=5, jag=0.1)
    shell = [torso, pelvis, head, jaw]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=head_c, head_r=0.5, s=1.1, foot=(0, -0.05, 1.55, 1.2), waist_z=1.3, waist_c=(0, 0.18))
    # glowing core with a broken rim
    m.ico(cz + Vector((0, 0.12, 0)), 0.28, "NeonOrange", subdiv=1, cls="neon")
    m.ico(cz, 0.15, "NeonYellow", subdiv=1, cls="neon")
    for k in range(7):
        t = math.radians(k * 360 / 7 + 10)
        o = Vector((math.cos(t), 0, math.sin(t)))
        P, N = surf(ctx, (0, 0, 2.1), (o.x * 0.5, -1, o.z * 0.5 + 0.02))
        spike(m, P - N * 0.05, (N + o * 0.9).normalized(), 0.1, 0.3 + 0.1 * _hash(k, 9), D, sides=4)
    # lava cracks running out of the core
    for k, (d0, d1) in enumerate((((-0.35, -1, 0.3), (-0.9, -0.5, 0.9)), ((0.35, -1, 0.35), (1.0, -0.4, 0.7)),
                                  ((-0.3, -1, -0.35), (-0.8, -0.6, -0.8)), ((0.3, -1, -0.4), (0.7, -0.7, -1.0)),
                                  ((0.9, 0.2, 0.3), (0.6, 0.8, -0.2)), ((-0.9, 0.2, 0.1), (-0.5, 0.9, 0.4)))):
        _crack(m, ctx, (0, 0, 2.05), d0, d1, n=6, jit=0.16, seed=k, r=0.035)
    # head: heavy brow, glowing eyes, a glowing mouth slit
    for sx in (-1, 1):                                  # brow blocks, inner ends low
        _rock(m, head_c + Vector((sx * 0.18, -0.26, 0.17)), (0.22, 0.12, 0.09), L, seed=4 + sx, jag=0.1,
              rot=(-10, sx * 20, 0))
    face_eyes(m, ctx, 0.16, 2.9, 0.12, iris="NeonOrange", style="glow", lid=D, fwd=0.85, tilt=24)
    mouth = []
    for k, dz in enumerate((-0.05, 0.0, 0.025, 0.0, -0.05)):     # a jagged scowling slit, corners down
        x = -0.2 + 0.1 * k
        P, N = front_hit(ctx, x, 2.74 + dz)
        mouth.append(P + N * 0.01)
    m.tube(mouth, [0.02, 0.035, 0.04, 0.035, 0.02], "NeonOrange", sides=6, cls="neon")
    # huge shoulders with obsidian shards
    for sx in (-1, 1):
        sc = Vector((sx * 1.06, -0.05, 2.58))
        _rock(m, sc, (0.62, 0.58, 0.5), L, seed=6 + sx, jag=0.16)
        m.ico(Vector((sx * 0.86, -0.2, 2.35)), 0.16, "NeonOrange", subdiv=1, cls="neon")
        for k, (dx, dy, dz, r, h, glow) in enumerate(((0.2, 0.15, 1, 0.16, 0.85, False), (0.7, 0.3, 0.8, 0.12, 0.58, True),
                                                       (-0.15, 0.5, 0.9, 0.12, 0.55, False), (0.5, -0.4, 0.8, 0.1, 0.45, False))):
            d = Vector((sx * dx, dy, dz)).normalized()
            base = sc + Vector((sx * dx * 0.3, dy * 0.3, 0.32))
            m.crystal(base, r, h, "NeonOrange" if glow else D, rot=align(d, roll=20 * k), sides=5,
                      cls="neon" if glow else "paint")
        # arms: rock segments with lava joints
        _rock(m, (sx * 1.36, -0.12, 1.92), (0.36, 0.36, 0.5), C, seed=10 + sx, jag=0.12)
        m.ico(Vector((sx * 1.44, -0.26, 1.55)), 0.2, "NeonOrange", subdiv=1, cls="neon")
        fa = _rock(m, (sx * 1.5, -0.42, 1.18), (0.44, 0.44, 0.52), L, seed=12 + sx, jag=0.12)
        actx = Ctx(bvh=m.bvh([fa]))
        _crack(m, actx, (sx * 1.5, -0.42, 1.18), (sx * 0.2, -1, 0.6), (sx * 0.6, -0.8, -0.6), n=5,
               jit=0.2, seed=20 + sx, r=0.03)
        _rock(m, (sx * 1.58, -0.62, 0.44), (0.54, 0.52, 0.46), C, seed=14 + sx, jag=0.1, flat_below=0.0)
        for k in range(4):
            _rock(m, (sx * 1.58 + (k - 1.5) * 0.2, -1.08, 0.5 - 0.03 * abs(k - 1.5)), (0.13, 0.12, 0.14), L,
                  seed=30 + k, jag=0.15)
        # legs: short pillars on flat feet
        _rock(m, (sx * 0.55, 0.28, 0.86), (0.36, 0.36, 0.42), C, seed=16 + sx, jag=0.12)
        m.ico(Vector((sx * 0.56, 0.18, 0.58)), 0.17, "NeonOrange", subdiv=1, cls="neon")
        _rock(m, (sx * 0.6, 0.08, 0.3), (0.44, 0.52, 0.34), L, seed=18 + sx, jag=0.1, flat_below=0.0)
        for k in range(3):
            _rock(m, (sx * 0.6 + (k - 1) * 0.2, -0.38, 0.1), (0.12, 0.14, 0.11), D, seed=40 + k, jag=0.15,
                  flat_below=0.0)
    # back shards (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for k, (x, z, h, glow) in enumerate(((0.0, 2.75, 0.9, False), (-0.35, 2.45, 0.7, True), (0.35, 2.4, 0.66, False),
                                             (0.0, 2.15, 0.6, False), (0.2, 1.85, 0.5, True))):
            P, N = surf(ctx, (x, 0.0, z), (0, 1, 0.55))
            m.crystal(P - N * 0.1, 0.13, h, "NeonOrange" if glow else D,
                      rot=align((N + Vector((x, 0.4, 0.7))).normalized(), roll=k * 30), sides=5,
                      cls="neon" if glow else "paint")
    ctx.spine = [((0, 0.0, 2.1), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (20, 45, 70, 95)]
    ctx.back_l = ((0, 0.0, 2.0), (-0.7, 0.75, 0.45))
    ctx.back_r = ((0, 0.0, 2.0), (0.7, 0.75, 0.45))
    ctx.wings = ((0, 0.0, 2.3), (0, 1, 0.4))
    ctx.tail = ((0, 0.2, 1.2), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0, 1.9), (-1, -0.1, -0.2)), ((0, 0, 1.9), (1, -0.1, -0.2)),
                      ((0, 0, 2.1), (-0.6, 0.8, 0.2)), ((0, 0, 2.1), (0.6, 0.8, 0.2))]
    ctx.horn_ang = (38, 58)
    ctx.eyes3 = [(22, 0), (32, -45), (32, 45)]
    ctx.antenna_ang = (12, 0)
    ctx.hat_ang = (6, 180)
    ctx.unicorn_ang = (28, 0)
    return ctx


# ==========================================================================
# DEMON (Secret, power 3,600): horned demon, bat wings, spade tail, hooves
# ==========================================================================
def _scallop(a, b, toward, depth, n=3):
    """Points from a to b (exclusive of a) sagging toward `toward` (membrane edge)."""
    a, b, t = Vector(a), Vector(b), Vector(toward)
    mid = (a + b) / 2
    mid = mid + (t - mid).normalized() * depth
    return [tuple(p) for p in catmull([a, mid, b], n)[1:]]


def body_demon(m):
    C, D, L = "Infernal", "InfernalDark", "InfernalLight"
    A = "Black"
    pelvis = m.sphere((0, 0.1, 1.6), (0.42, 0.32, 0.3), C, segs=16, rings=10)
    abdomen = m.tube(catmull([(0, 0.08, 1.58), (0, 0.02, 1.95), (0, -0.04, 2.22)], 3),
                     [0.36, 0.33, 0.31, 0.31, 0.34, 0.4, 0.46], C, sides=14)
    chest = m.sphere((0, -0.04, 2.5), (0.7, 0.44, 0.5), C, segs=22, rings=12)
    neck = m.tube([(0, -0.02, 2.75), (0, -0.14, 2.97), (0, -0.2, 3.08)], [0.21, 0.2, 0.19], C, sides=12)
    head_c = Vector((0, -0.27, 3.22))
    head = m.sphere(head_c, (0.28, 0.32, 0.32), C, segs=18, rings=12)
    jaw = m.sphere((0, -0.44, 3.03), (0.22, 0.22, 0.15), C, segs=14, rings=8)
    shell = [pelvis, abdomen, chest, neck, head, jaw]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=head_c, head_r=0.4, s=0.95, foot=(0, 0.1, 1.0, 1.05), waist_z=1.8, waist_c=(0, 0.04))
    # muscle: pecs, abs, traps
    for sx in (-1, 1):
        m.sphere((sx * 0.26, -0.33, 2.52), (0.3, 0.16, 0.22), C, rot=(0, sx * 12, 0), segs=12, rings=8)
        m.sphere((sx * 0.34, 0.0, 2.8), (0.22, 0.2, 0.16), C, segs=10, rings=7)
        for z in (2.12, 1.95, 1.78):
            P, N = front_hit(ctx, sx * 0.11, z)
            decal(m, ctx, P - N * 0.02, N, (0.1, 0.075), C, flat=0.55, segs=8)
    # face: brow, glowing eyes, maw, fangs, ears
    face_eyes(m, ctx, 0.12, 3.24, 0.075, iris="NeonOrange", style="glow", lid=D, fwd=0.6)
    brow_ridge(m, ctx, 0.12, 3.25, 0.09, D)
    maw(m, ctx, 3.02, 0.15, depth=0.035, gap=0.07, teeth=6, tooth=0.075, lip=D)
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * 0.1, 3.08)
        fang(m, P + N * 0.01, (0, -0.25, -1), 0.17, 0.032, "Bone", sides=6)
        P, N = head_anchor(ctx, 82, sx * 88)
        ey = (UP * 0.45 + Vector((sx, 0.9, 0))).normalized()
        _flat(m, [(-0.08, 0), (0.08, 0), (0.0, 0.36)], 0.05, C, P - N * 0.04, N.cross(ey).normalized(), ey,
              bevel=0.015)
    # horns (the Horns traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 30, sx * 58)
            horn(m, P - N * 0.04, (sx * 0.85, 0.1, 0.55), 0.85, 0.11, "Obsidian", curl=(sx * -0.2, 0.3, 1),
                 amount=0.75, ridges=3, ridge_color=D, sides=8)
    # shoulders: black spiked pauldrons
    for sx in (-1, 1):
        m.sphere((sx * 0.74, 0.0, 2.6), 0.25, C, segs=12, rings=8)
        pc = Vector((sx * 0.8, 0.0, 2.72))
        m.sphere(pc, (0.3, 0.3, 0.17), A, rot=align(Vector((sx * 0.55, 0, 1))), segs=14, rings=7)
        m.sphere(pc + Vector((sx * 0.08, 0, -0.12)), (0.27, 0.28, 0.12), A, rot=align(Vector((sx * 0.8, 0, 0.6))),
                 segs=12, rings=6)
        for k, (dx, dz, h) in enumerate(((0.3, 1, 0.36), (0.9, 0.6, 0.28), (0.1, 1, 0.22))):
            d = Vector((sx * dx, -0.1 + 0.25 * k, dz)).normalized()
            spike(m, pc + d * 0.12 + Vector((0, (k - 1) * 0.12, 0)), d, 0.07, h, "Obsidian", sides=5)
    # arms: muscular, black bracers, claws
    for sx in (-1, 1):
        sh = Vector((sx * 0.8, 0.02, 2.55))
        el = Vector((sx * 0.98, 0.14, 2.0))
        wr = Vector((sx * 1.0, -0.26, 1.55))
        m.tube(catmull([sh, (sh + el) / 2 + Vector((sx * 0.03, 0, 0)), el], 2), [0.19, 0.18, 0.17, 0.15, 0.14], C,
               sides=10)
        m.sphere((sh + el) / 2 + Vector((0, -0.07, 0)), (0.15, 0.15, 0.22), C, segs=10, rings=7)
        m.sphere(el, 0.15, C, segs=10, rings=7)
        m.tube([el, el.lerp(wr, 0.4), wr], [0.15, 0.16, 0.11], C, sides=10)
        m.tube([el.lerp(wr, 0.3), el.lerp(wr, 0.9)], [0.18, 0.14], A, sides=10)
        ad = (wr - el).normalized()
        for f in (0.45, 0.7):
            spike(m, el.lerp(wr, f) + Vector((sx * 0.13, 0.05, 0)), Vector((sx, 0.6, 0.3)), 0.05, 0.2, "Obsidian")
        neon_line(m, [el.lerp(wr, 0.32) + Vector((sx * 0.05, -0.15, 0)), el.lerp(wr, 0.88) + Vector((sx * 0.03, -0.12, 0))],
                  0.02, "NeonOrange")
        hand = wr + ad * 0.1
        m.sphere(hand, (0.12, 0.11, 0.14), C, segs=10, rings=7)
        for k in range(4):
            o = (k - 1.5) * 0.06
            b = hand + ad * 0.08 + Vector((sx * 0.02, o - 0.06, 0)) + Vector((sx * 0.03 * abs(k - 1.5), 0, 0))
            claw(m, b, (ad + Vector((sx * 0.1, -0.5 + o, 0))).normalized(), 0.24, 0.035, "Claw",
                 bend=(-sx * 0.2, -0.6, -0.4), sides=5)
    # belt and faulds
    belt = []
    for i in range(21):
        a = 2 * math.pi * i / 20
        P, N = surf(ctx, (0, 0.06, 1.72), (math.cos(a), math.sin(a), 0))
        belt.append(P + N * 0.03)
    m.tube(belt, 0.06, A, sides=8)
    P, N = front_hit(ctx, 0, 1.62)
    _flat(m, [(-0.2, 0.1), (0.2, 0.1), (0.16, -0.3), (0.0, -0.46), (-0.16, -0.3)], 0.06, A, P + N * 0.05, SIDE,
          (0, 0.12, 1), bevel=0.02)
    _flat(m, [(-0.06, 0.0), (0.06, 0.0), (0.0, -0.22)], 0.09, "NeonOrange", P + N * 0.07, SIDE, (0, 0.12, 1),
          cls="neon")
    for sx in (-1, 1):
        P, N = surf(ctx, (0, 0.06, 1.62), (sx, -0.3, 0))
        _flat(m, [(-0.14, 0.1), (0.14, 0.1), (0.1, -0.26), (0.0, -0.36), (-0.1, -0.26)], 0.05, A, P + N * 0.05,
              N.cross(UP).normalized() * -1, UP, bevel=0.02)
    # digitigrade legs: big thighs, knees forward, high hocks, cloven hooves
    for sx in (-1, 1):
        hip = Vector((sx * 0.3, 0.1, 1.55))
        knee = Vector((sx * 0.4, -0.32, 1.06))
        hock = Vector((sx * 0.43, 0.36, 0.62))
        fet = Vector((sx * 0.43, 0.14, 0.18))
        m.tube(catmull([hip, hip.lerp(knee, 0.5) + Vector((sx * 0.04, -0.05, 0)), knee], 2),
               [0.26, 0.25, 0.22, 0.18, 0.15], C, sides=12)
        m.sphere(hip.lerp(knee, 0.42) + Vector((sx * 0.02, -0.05, 0)), (0.23, 0.25, 0.33), C,
                 rot=align(knee - hip), segs=12, rings=8)
        m.sphere(knee, 0.15, C, segs=10, rings=7)
        m.tube(catmull([knee, knee.lerp(hock, 0.45) + Vector((0, 0.04, 0.03)), hock], 2),
               [0.16, 0.15, 0.13, 0.11, 0.1], C, sides=10)
        m.sphere(knee.lerp(hock, 0.3) + Vector((0, 0.05, 0.02)), (0.13, 0.15, 0.2), C, rot=align(hock - knee),
                 segs=10, rings=7)
        m.sphere(hock, 0.1, C, segs=10, rings=6)
        m.tube([hock, hock.lerp(fet, 0.5), fet], [0.1, 0.095, 0.105], D, sides=10)
        plate(m, knee + Vector((0, -0.12, 0.02)), Vector((0, -1, 0.15)), (0.1, 0.13), A, thick=0.06, sides=6)
        spike(m, knee + Vector((0, -0.16, 0.06)), (0, -1, 0.5), 0.05, 0.22, "Obsidian")
        # fur tuft over the hoof
        for k, a in enumerate((-70, -20, 30, 80, 140, 200, 250)):
            t = math.radians(a - 90)
            d = Vector((math.cos(t), math.sin(t), -0.6)).normalized()
            spike(m, fet + Vector((d.x, d.y, 0)) * 0.08 + UP * 0.05, d, 0.05, 0.16, D, sides=4)
        # cloven hoof
        for o in (-1, 1):
            m.cyl(Vector((sx * 0.43 + o * 0.07, 0.08, 0.0)), 0.11, 0.22, A, r2=0.075, segs=8, bevel=0.025)
    # bat wings (the Wings traits replace them)
    with body_slot(m, "wings"):
        S = 1.05
        arm = [(0.0, 0.0), (0.5, 0.75), (0.95, 1.4)]
        tips = [(1.95, 1.15), (1.85, 0.35), (1.35, -0.35), (0.72, -0.55)]
        wrist = Vector(arm[-1])
        for sx in (-1, 1):
            P, N = surf(ctx, (0, 0.0, 2.55), (sx * 0.45, 1, 0.25))
            root = P + N * 0.02
            ex, ey = _wing_axes(sx)
            W = lambda x, y: root + ex * x * S + ey * y * S  # noqa: E731
            poly = [(0.0, -0.32), (0.0, 0.15), arm[1], arm[2], tips[0]]
            prev = tips[0]
            for tp in tips[1:]:
                poly += _scallop(prev, tp, wrist, 0.22)
                prev = tp
            poly += _scallop(tips[-1], (0.05, -0.36), wrist, 0.1)[:-1]
            _flat(m, [(x * S, y * S) for x, y in poly], 0.035, D, root, ex, ey)
            apts = catmull([W(*p) for p in arm], 3)
            m.tube(apts, taper(len(apts), 0.09, 0.05), "Obsidian", sides=8)
            for tx, ty in tips:
                b = W(tx, ty)
                m.tube([W(*arm[2]), W(*arm[2]).lerp(b, 0.5) + ey * 0.04, b], [0.05, 0.035, 0.012], "Obsidian", sides=6)
            spike(m, W(*arm[2]), (ey + ex * 0.2).normalized(), 0.05, 0.28, "Obsidian")
            m.sphere(root, 0.12, C, segs=10, rings=6)
    # spade tail (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 0.38, 1.6), (0.12, 0.9, 1.32), (0.6, 1.42, 1.05), (1.1, 1.62, 1.25), (1.38, 1.5, 1.7),
                      (1.48, 1.32, 2.0)], 3)
        m.tube(tp, taper(len(tp), 0.11, 0.04), C, sides=10)
        t = (tp[-1] - tp[-2]).normalized()
        spade = [(0.0, 0.5), (0.22, 0.12), (0.2, -0.04), (0.07, 0.02), (0.0, -0.06), (-0.07, 0.02), (-0.2, -0.04),
                 (-0.22, 0.12)]
        face = Vector((0.5, -1, 0.1))
        ex = t.cross(face).normalized()
        _flat(m, spade, 0.07, A, tp[-1] - t * 0.03, ex, t, bevel=0.02)
        _flat(m, [(x * 0.45, y * 0.45 + 0.08) for x, y in spade], 0.1, "NeonOrange", tp[-1] - t * 0.03, ex, t,
              cls="neon")
    ctx.spine = [((0, 0.0, z), (0, 1, 0.2)) for z in (2.65, 2.35, 2.05, 1.8)]
    ctx.back_l = ((0, 0.0, 2.3), (-0.7, 0.75, 0.3))
    ctx.back_r = ((0, 0.0, 2.3), (0.7, 0.75, 0.3))
    ctx.wings = ((0, 0.0, 2.5), (0, 1, 0.25))
    ctx.tail = ((0, 0.1, 1.6), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0, 2.4), (-1, -0.2, 0.1)), ((0, 0, 2.4), (1, -0.2, 0.1)),
                      ((0, 0, 2.3), (-0.6, 0.8, 0.2)), ((0, 0, 2.3), (0.6, 0.8, 0.2))]
    ctx.horn_ang = (34, 56)
    ctx.eyes3 = [(20, 0), (30, -45), (30, 45)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (28, 0)
    return ctx


# ==========================================================================
# ANGEL (Divine, power 5,500): armoured seraph, four wings, halo
# ==========================================================================
def body_angel(m):
    C, D, L = "Seraph", "SeraphDark", "AurumLight"
    G, GD = "Aurum", "AurumDark"
    head_c = Vector((0, -0.06, 3.42))
    chest = m.sphere((0, -0.02, 2.62), (0.55, 0.37, 0.46), C, segs=22, rings=12)
    waist = m.tube([(0, 0.0, 1.8), (0, 0.0, 2.05), (0, -0.01, 2.32)], [0.3, 0.28, 0.36], C, sides=14)
    hips = m.sphere((0, 0.02, 1.8), (0.36, 0.28, 0.24), C, segs=16, rings=10)
    neck = m.tube([(0, 0.0, 2.95), (0, -0.04, 3.22)], [0.14, 0.13], C, sides=12)
    helm = m.sphere(head_c, (0.26, 0.29, 0.31), G, segs=20, rings=12)
    face = m.sphere(head_c + Vector((0, -0.14, -0.06)), (0.21, 0.17, 0.25), G, segs=16, rings=10)
    # long robe, open in front (the hem climbs toward the front), hem cut into broad points
    segs = 32

    def robe_z(x, y, z):
        a = math.degrees(math.atan2(y - 0.03, x))
        da = abs((a + 90 + 180) % 360 - 180)            # 0 at the front
        f = 0.3 + 0.7 * smoothstep((da - 22) / 80)
        if z < 0.56:
            i = int(round(((a % 360) / 360) * segs)) % segs
            z -= (0.22, 0.08, 0.0, 0.08)[i % 4] * (0.4 + 0.6 * f)
        return 1.98 - (1.98 - z) * f

    rprof = [(0, 1.99), (0.34, 1.98), (0.41, 1.78), (0.49, 1.5), (0.57, 1.15), (0.64, 0.8), (0.7, 0.5), (0.66, 0.48),
             (0.6, 0.8), (0.53, 1.15), (0.45, 1.5), (0.37, 1.78), (0.3, 1.95), (0, 1.96)]
    robe = m.lathe(rprof, C, segs=segs, loc=(0, 0.03, 0))
    for v in robe.data.vertices:
        v.co.z = robe_z(v.co.x, v.co.y, v.co.z)
    hem = []
    for i in range(segs + 1):
        a = 2 * math.pi * i / segs
        x, y = math.cos(a) * 0.69, 0.03 + math.sin(a) * 0.69
        hem.append(Vector((x, y, robe_z(x, y, 0.5))))
    m.tube(hem, 0.03, G, sides=6, caps=False)
    shell = [chest, waist, hips, neck, helm, face, robe]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=head_c, head_r=0.42, s=0.95, foot=(0, 0.0, 1.0, 1.0), waist_z=2.05, waist_c=(0, 0.0))
    # breastplate: keel ridge, sun sigil, abdomen band and belt with a glowing gem
    rid = [front_hit(ctx, 0, z)[0] + Vector((0, -0.01, 0)) for z in (2.3, 2.5, 2.72, 2.92)]
    m.tube(rid, [0.03, 0.045, 0.045, 0.03], G, sides=8)
    for sx in (-1, 1):                                  # gold V trim over the white breastplate
        vt = [front_hit(ctx, sx * x, z)[0] + Vector((0, -0.012, 0)) for x, z in ((0.44, 2.86), (0.3, 2.66),
                                                                                   (0.16, 2.44), (0.0, 2.3))]
        m.tube(catmull(vt, 2), 0.04, G, sides=8)
        P, N = surf(ctx, (0, 0, 2.6), (sx, -0.25, -0.35))
        plate(m, P, N, (0.2, 0.15), G, thick=0.07, sides=6, roll=0)
    P, N = front_hit(ctx, 0, 2.66)
    m.star(P + N * 0.03, 0.17, 0.05, "NeonGold", r_in=0.065, n=8, rot=align(N), cls="neon")
    m.torus(P + N * 0.02, 0.18, 0.025, GD, rot=align(N), segs=18, rsegs=5)
    m.torus((0, 0.0, 2.2), 0.34, 0.04, GD, segs=20, rsegs=5)
    m.torus((0, 0.01, 1.93), 0.31, 0.055, G, segs=20, rsegs=6)
    P, N = front_hit(ctx, 0, 1.93)
    m.ico(P + N * 0.04, 0.07, "NeonGold", subdiv=1, cls="neon")
    # tassets: gold plates flaring out from the belt
    for k in range(7):
        a = math.radians(-90 + (k - 3) * 30)
        d = Vector((math.cos(a), math.sin(a), 0))
        P, N = surf(ctx, (0, 0.02, 1.86), d)
        _flat(m, [(-0.13, 0.05), (0.13, 0.05), (0.14, -0.28), (0.0, -0.4), (-0.14, -0.28)], 0.05,
              G if k % 2 else GD, P + N * 0.05, N.cross(UP).normalized() * -1, (UP - N * 0.4).normalized(),
              bevel=0.015)
    # long front tabard, gold trimmed, with a glowing star
    P = Vector((0, -0.33, 1.9))
    ey = Vector((0, -0.14, 1)).normalized()
    poly = [(-0.21, 0.0), (0.21, 0.0), (0.2, -0.92), (0.0, -1.32), (-0.2, -0.92)]
    _flat(m, poly, 0.04, C, P, SIDE, ey)
    trim = [P + SIDE * x + ey * y + Vector((0, -0.025, 0)) for x, y in poly[1:] + poly[:1]]
    m.tube(trim, 0.024, G, sides=6)
    m.star(P + ey * -0.9 + Vector((0, -0.04, 0)), 0.12, 0.04, "NeonGold", r_in=0.04, n=4, rot=_basis(SIDE, ey),
           cls="neon")
    # gorget
    m.lathe([(0.3, 2.9), (0.31, 2.95), (0.22, 3.1), (0.17, 3.12)], G, segs=18, cap_bottom=False, cap_top=False)
    # helm: crest fin, glowing V visor, swept wing fins
    _flat(m, [(-0.28, 0.0), (0.26, 0.0), (0.3, 0.08), (0.12, 0.14), (-0.12, 0.17), (-0.42, 0.22), (-0.26, 0.08)],
          0.05, L, head_c + Vector((0, 0.0, 0.26)), (0, -1, 0.0), UP, bevel=0.015)
    for sx in (-1, 1):
        pts = []
        for k in range(4):
            t = k / 3
            P, N = front_hit(ctx, sx * (0.03 + 0.16 * t), head_c.z - 0.04 + 0.08 * t)
            pts.append(P + N * 0.004)
        m.tube(pts, 0.045, "Black", sides=8)
        m.tube([p + Vector((0, -0.026, 0)) for p in pts], 0.034, "NeonGold", sides=6, cls="neon")
        P, N = head_anchor(ctx, 66, sx * 88)
        for j, (ang, Lf) in enumerate(((62, 0.62), (42, 0.5), (22, 0.38))):
            a = math.radians(ang)
            fx = (Vector((0, 1, 0)) * math.cos(a) + UP * math.sin(a) + Vector((sx * 0.3, 0, 0))).normalized()
            _flat(m, _blade_poly(Lf, 0.13), 0.035, L if j != 1 else G, P + N * 0.02 - UP * 0.05 * j, fx, SIDE * sx,
                  bevel=0.01)
    P, N = front_hit(ctx, 0, head_c.z - 0.2)
    m.tube([P + N * 0.005 + UP * 0.08, P + N * 0.005 - UP * 0.04], 0.02, "NeonGold", sides=6, cls="neon")
    # layered pauldrons
    for sx in (-1, 1):
        for j in range(3):
            c = Vector((sx * (0.6 + 0.07 * j), 0.0, 2.98 - 0.13 * j))
            d = Vector((sx * (0.5 + 0.25 * j), 0, 1)).normalized()
            m.sphere(c, (0.29 - 0.02 * j, 0.31 - 0.02 * j, 0.12), G if j != 1 else GD, rot=align(d), segs=14, rings=7)
        m.cone(Vector((sx * 0.6, -0.02, 3.08)), 0.07, 0.3, L, rot=align((sx * 0.45, 0.15, 1)), segs=5, smooth=False)
    # arms: robe sleeves, gold vambraces and gauntlets
    hands = {}
    for sx in (-1, 1):
        sh = Vector((sx * 0.62, 0.02, 2.8))
        el = Vector((sx * 0.8, 0.12, 2.28))
        wr = Vector((sx * 0.86, -0.28, 1.92)) if sx > 0 else Vector((-0.98, -0.32, 2.08))
        m.tube([sh, sh.lerp(el, 0.5), el], [0.14, 0.14, 0.13], C, sides=10)
        m.sphere(el, 0.12, GD, segs=10, rings=7)
        m.tube([el.lerp(wr, 0.1), wr], [0.13, 0.11], G, sides=10)
        m.cone(el.lerp(wr, 0.5), 0.16, 0.28, G, rot=align(wr - el), segs=10)
        hands[sx] = wr + (wr - el).normalized() * 0.08
        m.sphere(hands[sx], (0.1, 0.1, 0.11), G, segs=10, rings=7)
    # left hand cradles an orb of holy light
    h = hands[-1]
    orb = h + Vector((-0.02, -0.12, 0.2))
    m.ico(orb, 0.14, "NeonGold", subdiv=2, cls="neon")
    m.ico(orb + Vector((0, -0.06, 0.02)), 0.08, "NeonWhite", subdiv=1, cls="neon")
    for k in range(4):
        a = math.radians(-60 + k * 40)
        d = Vector((math.sin(a) * 0.6, -math.cos(a) * 0.6, 0.8)).normalized()
        b = h + Vector((math.sin(a), -math.cos(a), 0)) * 0.08
        m.tube([b, b + d * 0.1, b + d * 0.18 + Vector((0, 0, 0.02))], [0.03, 0.025, 0.0], G, sides=6)
    # sword lowered in the right hand: steel blade with a glowing fuller
    h = hands[1]
    sd = Vector((0.05, -0.3, -1)).normalized()
    sside = (SIDE - sd * SIDE.dot(sd)).normalized()
    m.tube([h - sd * 0.2, h + sd * 0.1], 0.035, GD, sides=8)
    m.sphere(h - sd * 0.24, 0.06, L, segs=10, rings=6)
    guard = h + sd * 0.13
    _flat(m, [(-0.3, 0.06), (-0.1, -0.02), (0.1, -0.02), (0.3, 0.06), (0.38, 0.16), (0.12, 0.04), (-0.12, 0.04),
              (-0.38, 0.16)], 0.06, G, guard, sside, -sd, bevel=0.015)
    _flat(m, [(-0.09, 0.0), (0.09, 0.0), (0.08, 1.1), (0.0, 1.32), (-0.08, 1.1)], 0.04, "Steel", guard + sd * 0.02,
          sside, sd, bevel=0.012)
    m.tube([guard + sd * 0.08, guard + sd * 1.05], [0.026, 0.014], "NeonGold", sides=6, cls="neon")
    # armoured legs hanging (it floats), pointed sabatons
    for sx in (-1, 1):
        hip = Vector((sx * 0.19, 0.04, 1.74))
        knee = Vector((sx * 0.25, -0.14, 1.14)) if sx < 0 else Vector((sx * 0.25, -0.02, 1.16))
        ank = Vector((sx * 0.25, 0.0, 0.66)) if sx < 0 else Vector((sx * 0.25, 0.26, 0.74))
        toe = Vector((sx * 0.25, -0.22, 0.4)) if sx < 0 else Vector((sx * 0.25, 0.08, 0.48))
        m.tube([hip, knee], [0.16, 0.13], C, sides=12)
        m.sphere(hip.lerp(knee, 0.55) + (knee - hip).cross(SIDE).normalized() * 0.06, (0.13, 0.13, 0.22), G,
                 rot=align(knee - hip), segs=12, rings=7)
        m.sphere(knee, 0.13, G, segs=10, rings=7)
        m.cone(knee + Vector((0, -0.1, 0.02)), 0.09, 0.17, L, rot=align((0, -1, 0.35)), segs=5, smooth=False)
        m.tube([knee, knee.lerp(ank, 0.5), ank], [0.14, 0.13, 0.095], G, sides=12)
        tp = catmull([ank + Vector((0, 0.05, 0.02)), ank.lerp(toe, 0.5) + Vector((0, 0, -0.03)), toe], 2)
        m.tube(tp, [0.12, 0.11, 0.085, 0.045, 0.0], G, sides=10)
        m.torus(ank.lerp(toe, 0.25), 0.1, 0.022, GD, rot=align(toe - ank), segs=12, rsegs=4)
    # four wings (the Wings traits replace them)
    with body_slot(m, "wings"):
        big_arm = [(0.0, 0.0), (0.45, 0.45), (0.9, 0.85), (1.3, 1.1), (1.5, 1.2)]
        big_p = [(1.0, 44, 0.72, 0.36), (0.94, 30, 0.86, 0.38), (0.87, 15, 0.98, 0.4), (0.8, 0, 1.06, 0.4),
                 (0.72, -15, 1.12, 0.4), (0.64, -29, 1.14, 0.4), (0.56, -42, 1.12, 0.4), (0.48, -54, 1.08, 0.4),
                 (0.4, -65, 1.03, 0.4), (0.32, -75, 0.97, 0.4), (0.24, -84, 0.9, 0.39), (0.16, -92, 0.82, 0.38),
                 (0.08, -99, 0.74, 0.37), (0.02, -105, 0.66, 0.36)]
        big_c = [(0.97, 30, 0.48, 0.32), (0.87, 12, 0.56, 0.34), (0.76, -8, 0.6, 0.35), (0.65, -26, 0.62, 0.35),
                 (0.54, -43, 0.6, 0.35), (0.43, -58, 0.58, 0.35), (0.32, -72, 0.55, 0.34), (0.21, -85, 0.5, 0.33),
                 (0.1, -96, 0.46, 0.32)]
        big_s = [(u, a, 0.26, 0.2) for u, a in ((0.92, 16), (0.78, -8), (0.64, -30), (0.5, -50), (0.36, -68),
                                                (0.22, -84), (0.08, -98))]
        sm_arm = [(0.0, 0.0), (0.45, -0.1), (0.9, -0.3), (1.2, -0.45)]
        sm_p = [(1.0, -30, 0.62, 0.32), (0.87, -42, 0.7, 0.34), (0.74, -54, 0.73, 0.34), (0.61, -66, 0.72, 0.34),
                (0.48, -78, 0.68, 0.34), (0.35, -89, 0.62, 0.33), (0.22, -99, 0.56, 0.32), (0.09, -108, 0.48, 0.3)]
        sm_c = [(0.92, -42, 0.36, 0.26), (0.74, -58, 0.4, 0.27), (0.56, -72, 0.4, 0.27), (0.38, -86, 0.37, 0.26),
                (0.2, -98, 0.33, 0.25)]
        for sx in (-1, 1):
            P, N = surf(ctx, (0, 0.0, 2.78), (sx * 0.4, 1, 0.3))
            ex, ey = _wing_axes(sx, back=0.32, lift=0.06, tilt=0.3)
            _feather_wing(m, P + N * 0.02, ex, ey, big_arm,
                          [(big_p, ["Snow"], -0.03), (big_c, [C], 0.0), (big_s, [G], 0.025)],
                          1.0, G, arm_r=0.045)
            P2, N2 = surf(ctx, (0, 0.0, 2.32), (sx * 0.45, 1, -0.1))
            ex2, ey2 = _wing_axes(sx, back=0.45, lift=-0.1, tilt=0.15)
            _feather_wing(m, P2 + N2 * 0.02, ex2, ey2, sm_arm, [(sm_p, ["Snow"], -0.03), (sm_c, [C], 0.0)],
                          0.9, G, arm_r=0.04)
            m.sphere(P + N * 0.02, 0.12, G, segs=10, rings=6)
            m.sphere(P2 + N2 * 0.02, 0.1, G, segs=10, rings=6)
    # sun halo (the Halo traits replace it)
    with body_slot(m, "halo"):
        top, _ = surf(ctx, head_c, UP)
        c = top + Vector((0, 0.1, 0.38))
        R = Matrix.Rotation(math.radians(16), 3, "X")
        m.torus(c, 0.4, 0.045, "NeonGold", rot=R, segs=32, rsegs=6, cls="neon")
        for k in range(12):
            a = math.radians(k * 30)
            d = R @ Vector((math.cos(a), math.sin(a), 0))
            m.cone(c + d * 0.42, 0.035, 0.13 if k % 2 else 0.22, "NeonGold", rot=align(d), segs=4, smooth=False,
                   cls="neon")
    ctx.spine = [((0, 0.0, z), (0, 1, 0.25)) for z in (2.85, 2.6, 2.35, 2.1)]
    ctx.back_l = ((0, 0.0, 2.45), (-0.7, 0.75, 0.3))
    ctx.back_r = ((0, 0.0, 2.45), (0.7, 0.75, 0.3))
    ctx.wings = ((0, 0.0, 2.7), (0, 1, 0.3))
    ctx.tail = ((0, 0.02, 1.8), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0, 2.6), (-1, -0.2, 0.1)), ((0, 0, 2.6), (1, -0.2, 0.1)),
                      ((0, 0, 2.1), (-0.7, -0.7, 0.1)), ((0, 0, 2.1), (0.7, -0.7, 0.1))]
    ctx.horn_ang = (36, 58)
    ctx.eyes3 = [(26, 0), (34, -45), (34, 45)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (30, 0)
    return ctx


# ==========================================================================
# PHOENIX (Divine, power 8,000): fire bird with a flaming crest and burning tail
# ==========================================================================
def body_phoenix(m):
    C, D, L = "Blaze", "BlazeDark", "BlazeLight"
    torso = m.sphere((0, 0.17, 1.5), (0.52, 0.74, 0.68), C, rot=(-32, 0, 0), segs=22, rings=12)
    breast = m.sphere((0, -0.22, 1.74), (0.4, 0.36, 0.52), C, rot=(-18, 0, 0), segs=18, rings=10)
    neck = m.tube(catmull([(0, -0.25, 1.95), (0, -0.4, 2.38), (0, -0.5, 2.7)], 3), taper(7, 0.34, 0.24), C,
                  sides=14)
    head_c = Vector((0, -0.55, 2.9))
    head = m.sphere(head_c, (0.27, 0.34, 0.28), C, segs=18, rings=10)
    shell = [torso, breast, neck, head]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=head_c, head_r=0.42, s=1.0, foot=(0, 0.05, 1.0, 1.1), waist_z=1.35, waist_c=(0, 0.15))
    # hooked beak
    up_b = catmull([(0, -0.77, 2.95), (0, -0.98, 2.93), (0, -1.12, 2.85), (0, -1.16, 2.7)], 2)
    m.tube(up_b, [0.13, 0.12, 0.095, 0.065, 0.04, 0.018, 0.0], "Aurum", sides=10)
    m.tube([Vector((0, -0.74, 2.83)), Vector((0, -0.88, 2.8)), Vector((0, -0.99, 2.79))], [0.085, 0.055, 0.0],
           "AurumDark", sides=8)
    m.sphere((0, -0.76, 2.92), (0.13, 0.08, 0.11), D, segs=10, rings=6)
    # fierce glowing eyes, dark mask, brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 80, sx * 50)
        fierce_eye(m, ctx, P, N, 0.085, sx, iris="NeonYellow", style="glow", lid=D, fwd=0.45)
        mask = [P + N * 0.01 + Vector((sx * 0.02, -0.05, 0.03)), P + Vector((sx * 0.07, 0.15, 0.0)),
                P + Vector((sx * 0.09, 0.34, -0.1))]
        m.tube(mask, [0.045, 0.04, 0.0], D, sides=6)
        b0 = P + Vector((-sx * 0.07, -0.07, 0.09))
        m.tube([b0, P + Vector((sx * 0.04, 0.0, 0.12)), P + Vector((sx * 0.12, 0.12, 0.14))], [0.04, 0.045, 0.0], D,
               sides=6)
    # flaming crest (the hat traits replace it)
    with body_slot(m, "hat"):
        for k, (th, h, w) in enumerate(((12, 0.8, 0.36), (34, 0.95, 0.4), (58, 0.8, 0.36), (82, 0.6, 0.3))):
            P, N = surf(ctx, head_c, head_dir(th, 180) * 0.6 + UP * 0.4)
            d = (UP * 0.8 + Vector((0, 1, 0)) * (0.5 + 0.25 * k)).normalized()
            _flame(m, P - N * 0.06, d.cross(SIDE), d, w, h, lean=0.15)
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 30, sx * 120)
            d = (UP * 0.7 + Vector((sx * 0.45, 0.7, 0))).normalized()
            _flame(m, P - N * 0.05, d.cross(N).normalized(), d, 0.26, 0.55, lean=0.1)
    # breast armoured in rows of sharp overlapping feathers
    for row, (z, xs) in enumerate(((2.06, (-0.12, 0.12)), (1.87, (-0.22, 0.0, 0.22)), (1.66, (-0.12, 0.12)),
                                   (1.46, (-0.2, 0.0, 0.2)), (1.27, (-0.1, 0.1)))):
        for j, x in enumerate(xs):
            P, N = front_hit(ctx, x, z)
            fd = -UP - N * (-UP).dot(N)
            fd = (fd.normalized() + N * 0.05).normalized()
            _flat(m, _blade_poly(0.36, 0.24, tip=0.62), 0.03, L,
                  P + N * (0.005 + 0.01 * row), fd, N.cross(fd).normalized())
    # hackles: sharp feathers swept back over the neck and shoulders
    for k in range(7):
        a = math.radians(-90 + (k - 3) * 40)
        if k == 3:
            continue
        d = Vector((math.cos(a), math.sin(a), 0.1))
        P, N = surf(ctx, (0, -0.32, 2.3), d)
        fd = (N * 0.4 + Vector((0, 0.6, -0.55))).normalized()
        _flat(m, _blade_poly(0.46, 0.17), 0.03, D if k % 2 else C, P - N * 0.03, fd, N.cross(fd).normalized())
    # legs: feathered thighs, golden scaled shanks, black talons
    for sx in (-1, 1):
        tc = Vector((sx * 0.3, 0.08, 1.0))
        m.sphere(tc, (0.26, 0.29, 0.34), C, segs=12, rings=8)
        for j, a in enumerate((-150, -110, -70, -30, 10, 50)):   # feathered "trousers" of sharp plumes
            t = math.radians(a)
            o = Vector((math.cos(t) * sx, math.sin(t), 0))
            fd = (-UP + o * 0.3).normalized()
            _flat(m, _blade_poly(0.44, 0.17), 0.03, D if j % 2 else C, tc + o * 0.22 - UP * 0.12, fd,
                  o.cross(fd).normalized())
        top = Vector((sx * 0.31, 0.02, 0.72))
        ank = Vector((sx * 0.33, -0.12, 0.13))
        m.tube([top, top.lerp(ank, 0.5), ank], [0.1, 0.085, 0.08], "Aurum", sides=10)
        for f in (0.35, 0.6):
            m.torus(top.lerp(ank, f), 0.088, 0.02, "AurumDark", rot=align(ank - top), segs=10, rsegs=4)
        for a in (-35, 0, 35, 180):
            d = Matrix.Rotation(math.radians(a), 3, "Z") @ Vector((0, -1, 0))
            ln = 0.18 if a == 180 else 0.26
            tip = ank + d * ln + Vector((0, 0, -0.07))
            m.tube([ank, ank + d * ln * 0.5 + Vector((0, 0, -0.04)), tip], [0.065, 0.055, 0.045], "Aurum", sides=8)
            claw(m, tip, (d - UP * 0.3).normalized(), 0.17, 0.045, "Claw", bend=(0, 0, -1), sides=5)
    # swept burning wings (the Wings traits replace them)
    with body_slot(m, "wings"):
        arm = [(0.0, 0.0), (0.5, 0.42), (0.95, 0.98), (1.3, 1.62), (1.42, 1.92)]
        prim = [(1.0, 76, 0.6, 0.18), (0.93, 60, 0.8, 0.2), (0.85, 44, 0.95, 0.21), (0.76, 28, 1.0, 0.22),
                (0.66, 12, 1.0, 0.22), (0.56, -4, 0.95, 0.22), (0.46, -20, 0.88, 0.21), (0.36, -36, 0.8, 0.21),
                (0.26, -52, 0.72, 0.2), (0.16, -68, 0.62, 0.19), (0.07, -82, 0.52, 0.18)]
        cov = [(0.9, 48, 0.5, 0.16), (0.75, 26, 0.55, 0.17), (0.6, 4, 0.55, 0.17), (0.45, -18, 0.5, 0.17),
               (0.3, -40, 0.46, 0.16), (0.15, -62, 0.4, 0.15)]
        S = 0.9
        for sx in (-1, 1):
            P, N = surf(ctx, (0, 0.15, 1.85), (sx * 0.5, 1, 0.35))
            root = P + N * 0.02
            ex, ey = _wing_axes(sx, back=0.55, lift=0.0, tilt=0.35)
            ez = ex.cross(ey).normalized()
            fz = ez if ez.y < 0 else -ez
            wpts, at = _feather_wing(m, root, ex, ey, arm, [(prim, [D, C], -0.02), (cov, [C, L], 0.01)], S, D,
                                     arm_r=0.1)
            for k, (u, ang, Lf, w) in enumerate(prim[:8]):     # burning tips on the outer feathers
                p = at(u)
                a = math.radians(ang)
                fx = ex * math.cos(a) + ey * math.sin(a)
                base = root + (ex * p.x + ey * p.y) * S + fx * Lf * S * 0.62 + fz * 0.01
                _flame(m, base, ez.cross(fx).normalized(), fx, 0.24, 0.5 + 0.05 * (k % 3), depth=0.05,
                       lean=0.1 * sx)
            m.sphere(root, 0.15, C, segs=10, rings=6)
    # long burning tail (the Tail traits replace it)
    with body_slot(m, "tail"):
        rump = Vector((0, 0.66, 1.1))
        for k, x in enumerate((-1.0, -0.5, 0.0, 0.5, 1.0)):      # fanned, sweeping out to the model's right
            ln = 1.0 - 0.08 * abs(x)
            xo = 0.55 + 0.85 * x
            ctrl = [rump + Vector((x * 0.1, -0.1, 0.05)), rump + Vector((x * 0.25 + 0.05, 0.5, -0.25)),
                    rump + Vector((xo * 0.5, 1.0 * ln, -0.58)), rump + Vector((xo * 0.85, 1.38 * ln, -0.62)),
                    rump + Vector((xo * 1.12, 1.62 * ln, -0.32))]
            pts = catmull(ctrl, 4)
            nn = len(pts) - 1
            rad = [0.07 + 0.13 * math.sin(math.pi * min(1.0, i / nn * 1.15)) ** 0.8 for i in range(nn + 1)]
            rad[-1] = 0.0
            cut = int(nn * 0.5)
            m.tube(pts[:cut + 1], rad[:cut + 1], D if k % 2 else C, sides=10, sy=0.3)
            m.tube(pts[cut:], rad[cut:], "NeonOrange", sides=10, sy=0.34, cls="neon")
            m.tube(pts[cut + 2:-1], [r * 0.45 for r in rad[cut + 2:-1]], "NeonYellow", sides=8, sy=0.6, cls="neon")
        m.sphere(rump + Vector((0, 0.05, 0.02)), (0.3, 0.25, 0.2), C, segs=12, rings=8)
    ctx.spine = [((0, 0.1, 1.5), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (15, 40, 65, 90)]
    ctx.back_l = ((0, 0.1, 1.5), (-0.7, 0.75, 0.4))
    ctx.back_r = ((0, 0.1, 1.5), (0.7, 0.75, 0.4))
    ctx.wings = ((0, 0.15, 1.85), (0, 1, 0.4))
    ctx.tail = ((0, 0.25, 1.1), (0, 1, -0.35))
    ctx.glow_spots = [((0, 0.1, 1.45), (-1, 0.0, -0.1)), ((0, 0.1, 1.45), (1, 0.0, -0.1)),
                      ((0, 0.1, 1.6), (-0.6, 0.8, 0.3)), ((0, 0.1, 1.6), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (36, 56)
    ctx.eyes3 = [(22, 0), (32, -45), (32, 45)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (30, 0)
    return ctx


BODIES = dict(Reaper=body_reaper, Golem=body_golem, Demon=body_demon, Angel=body_angel, Phoenix=body_phoenix)
BODY_DESC = dict(
    Reaper="Secret, power 1,800 - floating hooded wraith in a tattered cloak, glowing eyes in the dark hood, "
           "bony claws and a scythe",
    Golem="Secret, power 2,600 - hulking obsidian golem of faceted rock, lava cracks, a glowing chest core and "
          "obsidian shards",
    Demon="Secret, power 3,600 - horned demon on hooves with bat wings, a spade tail, black armour and burning eyes",
    Angel="Divine, power 5,500 - armoured seraph with a glowing visor, four blade-feathered wings, a sun halo, "
          "a radiant sword and an orb of light",
    Phoenix="Divine, power 8,000 - fire bird with a flaming crest, swept burning wings and long blazing tail plumes",
)
