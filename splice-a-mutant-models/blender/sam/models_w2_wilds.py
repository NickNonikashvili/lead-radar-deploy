"""World redesign: the Feral Wilds. Level gates, the arrival map board, the egg stand, the three boss arenas and the
decor sets of the five areas.

The areas are never named on a model: the owner has not named them yet. Every sign is a blank board in its own
group for a SurfaceGui, where the code writes "Lv. 15" and so on.

Style: the same chunky, bevelled kit as the rest of the world, but feral rather than lab-clean. Basalt, timber,
bone and tusks, moss, with small NeonOrange accents (the Wilds district colour)."""
import math
import random

from mathutils import Vector, Matrix

from .core import model, align, catmull
from . import w2kit as K

CAT = "W2_Wilds"
CAT_DECOR = "W2_WildsDecor"
ORANGE = K.ACCENT["wilds"]          # NeonOrange


# ------------------------------------------------------------------------------------------------- helpers
def _rock(b, loc, size, color, seed=0, jitter=0.15, floor=0.0, tilt=10.0, subdiv=1):
    """A faceted low-poly rock: a jittered, squashed icosphere. Vertices below `floor` are flattened onto it."""
    rnd = random.Random(seed * 7919 + 17)
    if not hasattr(size, "__len__"):
        size = (size, size, size)
    ob = b.ico(loc, size, color, rot=(rnd.uniform(-tilt, tilt), rnd.uniform(-tilt, tilt), rnd.uniform(0, 360)),
               subdiv=subdiv)
    s = max(size)
    for vt in ob.data.vertices:
        vt.co.x += rnd.uniform(-jitter, jitter) * s
        vt.co.y += rnd.uniform(-jitter, jitter) * s
        vt.co.z += rnd.uniform(-jitter, jitter) * s * 0.6
        if floor is not None and vt.co.z < floor:
            vt.co.z = floor
    ob.data.update()
    return ob


def _horn(b, pts, r0, r1=0.06, color="Bone", sides=8, n=4):
    """A tapering curved tusk / horn / claw through the control points."""
    path = catmull([Vector(p) for p in pts], n)
    m = len(path) - 1
    b.tube(path, [r0 + (r1 - r0) * (i / m) ** 0.9 for i in range(m + 1)], color, sides=sides)
    return path


def _leaf(b, base, ang, length, rise, droop, width, color, thick=0.2, n=3):
    """A flat, pointed frond growing out from base towards compass-free maths angle `ang` (degrees)."""
    a = math.radians(ang)
    d = Vector((math.cos(a), math.sin(a), 0))
    base = Vector(base)
    pts = [base, base + d * length * 0.35 + Vector((0, 0, rise)),
           base + d * length * 0.72 + Vector((0, 0, rise * 0.7 - droop * 0.45)),
           base + d * length + Vector((0, 0, rise * 0.25 - droop))]
    path = catmull(pts, n)
    m = len(path) - 1
    radii = [width * math.sin(math.pi * (i / m) ** 0.75) for i in range(m + 1)]
    radii[0] = width * 0.12
    radii[-1] = 0.0
    b.tube(path, radii, color, sides=4, sx=1.0, sy=thick, smooth=False)
    return path


def _crack(b, start, ang, length, seed, z=0.2, r=0.13, color=ORANGE, segs=5, branch=True):
    """A glowing crack lying on a floor at height z (a flattened neon tube that wanders a little)."""
    rnd = random.Random(seed)
    a = math.radians(ang)
    pts = [Vector((start[0], start[1], z))]
    step = length / segs
    for _ in range(segs):
        a += math.radians(rnd.uniform(-34, 34))
        pts.append(pts[-1] + Vector((math.cos(a) * step, math.sin(a) * step, 0)))
    b.tube(pts, [r * (1.0 - 0.7 * i / segs) for i in range(segs + 1)], color, sides=4, sx=1.6, sy=0.5,
           cls="neon", smooth=False)
    if branch and segs >= 4:
        k = segs // 2
        d = pts[k + 1] - pts[k]
        a2 = math.degrees(math.atan2(d.y, d.x)) + rnd.choice((-1, 1)) * rnd.uniform(35, 60)
        _crack(b, pts[k], a2, length * 0.4, seed + 101, z, r * 0.7, color, 3, False)
    return pts


def _blob(r, n=14, seed=0, wob=0.16):
    rnd = random.Random(seed)
    return [(math.cos(2 * math.pi * i / n) * r * (1 + rnd.uniform(-wob, wob)),
             math.sin(2 * math.pi * i / n) * r * (1 + rnd.uniform(-wob, wob))) for i in range(n)]


def _sector(b, r_in, r_out, a0, a1, z0, h, color, bevel=0.25, step_deg=4.0):
    """An annular sector (maths angles a0..a1 in degrees) extruded from z0 up by h: one tier of an arena rim."""
    n = max(2, int(abs(a1 - a0) / step_deg))
    ang = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    poly = [(math.cos(a) * r_out, math.sin(a) * r_out) for a in ang]
    poly += [(math.cos(a) * r_in, math.sin(a) * r_in) for a in reversed(ang)]
    b.extrude(poly, h, color, loc=(0, 0, z0 + h / 2), bevel=bevel)


def _in_gap(ang, gaps):
    """True if maths angle `ang` (deg) falls in any (centre, half_width) opening."""
    return any(abs(((ang - c + 180) % 360) - 180) < hw for c, hw in gaps)


def _tilt(direction_deg, tilt_deg):
    """Rotation that leans +Z by tilt_deg towards maths angle direction_deg."""
    return (Matrix.Rotation(math.radians(direction_deg), 3, "Z") @ Matrix.Rotation(math.radians(tilt_deg), 3, "Y"))


def _shard(b, loc, r, h, color, direction=0.0, tilt=0.0, sides=5, tip=0.35, cls="paint", alpha=1.0):
    M = _tilt(direction, tilt)
    b.crystal(loc, r, h, color, rot=M, sides=sides, tip=tip, cls=cls, alpha=alpha)
    return M


def _vein(b, loc, M, r, h, face_deg, sides=5, color=ORANGE, z0=0.14, z1=0.62, wr=0.11, seed=0):
    """A glowing vein running up one face of a crystal()/shard made with the same loc, M, r, h and sides."""
    rnd = random.Random(seed)
    loc = Vector(loc)
    step = 360.0 / sides
    phi0 = math.floor(face_deg / step) * step + step / 2          # snap to a face centre
    apo = math.cos(math.radians(step / 2))
    pts = []
    k = 5
    for i in range(k):
        t = z0 + (z1 - z0) * i / (k - 1)
        # crystal profile: r at 0.12h -> 0.92r at (1-tip)h; tip 0.35 assumed
        rad = r * (1.0 - 0.08 * max(0.0, min(1.0, (t - 0.12) / 0.53)))
        phi = math.radians(phi0 + rnd.uniform(-9, 9))
        pts.append(loc + M @ Vector((math.cos(phi) * rad * apo, math.sin(phi) * rad * apo, t * h)))
    b.tube(pts, [wr * (1.0 - 0.5 * i / (k - 1)) for i in range(k)], color, sides=4, cls="neon", smooth=False)


def _canopy(b, c, r, hz, colors, n=6, seed=0.0, segs=12, rings=7):
    """A broad lumpy canopy that stays within about 1.05 r of its centre."""
    cx, cy, cz = c
    b.sphere((cx, cy, cz), (r, r, hz), colors[0], segs=segs + 2, rings=rings + 1)
    for i in range(n):
        a = seed + i * 2 * math.pi / n
        rr = r * (0.48 + 0.06 * (i % 3))
        b.sphere((cx + math.cos(a) * r * 0.56, cy + math.sin(a) * r * 0.56, cz + (0.25 if i % 2 else -0.35) * hz),
                 (rr, rr, hz * 0.75), colors[(i + 1) % len(colors)], segs=segs, rings=rings)
    b.sphere((cx, cy, cz + hz * 0.65), (r * 0.55, r * 0.55, hz * 0.6), colors[1 % len(colors)], segs=segs,
             rings=rings)


# ===================================================================================================== features
@model("Wild_AreaGate", CAT, "Level gate in a ridge gap: two basalt pylons with timber posts, a lashed log lintel, a "
                             "bone crest, a blank sign board (the code writes the level) and a glowing barrier "
                             "curtain the code hides when the player has the level. 18 x 5, about 13 tall.")
def area_gate(b):
    rnd = random.Random(11)
    PX = 7.0
    for i, sx in enumerate((-1, 1)):
        x = sx * PX
        _rock(b, (x - sx * 0.1, 0.1, 0.8), (1.8, 1.75, 1.3), "BasaltDark", seed=i + 1)
        z = 1.1
        blocks = ((3.4, 3.2, 2.4), (3.1, 3.0, 2.2), (2.8, 2.8, 2.0), (2.5, 2.6, 1.8))
        for k, (w, d, h) in enumerate(blocks):
            b.box((x + rnd.uniform(-0.15, 0.15), rnd.uniform(-0.1, 0.1), z + h / 2), (w, d, h),
                  ("Basalt", "BasaltLight")[k % 2], rot=(0, 0, rnd.uniform(-7, 7)), bevel=0.32)
            z += h - 0.05
        top = z
        K.moss(b, (x, 0.1, top), 1.0, seed=i * 3 + 1, n=3)
        K.moss(b, (x - sx * 0.6, -0.4, 1.9), 0.8, seed=i * 3 + 2, n=3)
        # inner timber post (frames the opening), lashed with rusty bands
        px = x - sx * 1.75
        b.cyl((px, 0, 0), 0.48, 11.0, "Timber", segs=10, bevel=0.12)
        for zz in (2.2, 6.4):
            b.torus((px, 0, zz), 0.55, 0.13, "Rust", segs=10, rsegs=4)
        # two claws curling out of the pylon top
        for s2 in (-1, 1):
            _horn(b, [(x + s2 * 0.5, 0.0, top - 0.6), (x + s2 * 0.9 + sx * 0.6, -0.1, top + 1.0),
                      (x + sx * 1.3, -0.15, top + 2.0)], 0.32, 0.06, "Bone", sides=7)
        # vine with ember pods down the front
        K.vine(b, [(x + 0.6, -1.55, top - 0.2), (x - 0.3, -1.65, top - 3.0), (x + 0.4, -1.7, 3.6), (x, -1.9, 1.4)],
               r=0.15, pods=3, pod_color=ORANGE, pod_r=0.26)
        # lamp: a bone bracket with a caged ember (own group: the code recolours / lights it)
        ly = -2.05
        K.rod(b, (x, -1.35, 6.9), (x, ly, 7.15), 0.13, "BoneDark", segs=6)
        b.cyl((x, ly, 6.95), 0.42, 0.28, "TimberDark", segs=8)
        b.cone((x, ly, 7.2), 0.48, 0.5, "Timber", segs=8)
        for k in range(3):
            a = math.radians(90 + 120 * k)
            K.rod(b, (x + math.cos(a) * 0.42, ly + math.sin(a) * 0.42, 6.0),
                  (x + math.cos(a) * 0.42, ly + math.sin(a) * 0.42, 6.98), 0.06, "BoneDark", segs=5)
        b.torus((x, ly, 6.0), 0.42, 0.07, "BoneDark", segs=10, rsegs=4)
        b.set_group("Wild_AreaGate_Lamp%d" % (i + 1))
        b.sphere((x, ly, 6.48), 0.36, ORANGE, cls="neon", segs=10, rings=7)
        b.set_group(b.name)
    # lintel: a big lashed log with a smaller one on top
    b.cyl((-8.8, 0, 10.2), 0.9, 17.6, "Timber", rot=(0, 90, 0), segs=12, bevel=0.25)
    b.cyl((-7.6, 0.25, 11.35), 0.6, 15.2, "TimberDark", rot=(0, 90, 0), segs=10, bevel=0.2)
    for x in (-6.9, -5.3, 5.3, 6.9):
        b.torus((x, 0.08, 10.55), 1.05, 0.14, "Rust", rot=(0, 90, 0), segs=12, rsegs=4)
    # bone crest over the middle: a horned plate with an ember gem
    crest = [(0, -1.25), (1.25, -0.45), (1.05, 0.95), (0, 1.45), (-1.05, 0.95), (-1.25, -0.45)]
    b.extrude(crest, 0.55, "Bone", loc=(0, -0.95, 11.0), rot=(90, 0, 0), bevel=0.15)
    b.ico((0, -1.3, 11.05), 0.42, ORANGE, subdiv=1, cls="neon")
    for s2 in (-1, 1):
        _horn(b, [(s2 * 0.8, -0.8, 11.9), (s2 * 1.6, -0.75, 12.9), (s2 * 2.9, -0.6, 13.4), (s2 * 3.7, -0.5, 13.0)],
              0.34, 0.06, "Bone", sides=8)
    # the sign: a blank board hung from the lintel on ropes (the code writes "Lv. 15" etc.)
    for x in (-2.0, 2.0):
        K.rod(b, (x, -0.42, 8.84), (x, -0.2, 9.5), 0.08, "Tan", segs=6)
    K.board(b, (0, -0.42, 7.9), 5.2, 1.9, trim="Timber", depth=0.35, group="Wild_AreaGate_Sign", face="TimberDark")
    # barrier curtain (own group: hidden for players who have the level)
    b.set_group("Wild_AreaGate_Barrier")
    b.box((0, 0, 3.45), (9.4, 0.16, 6.5), ORANGE, cls="glass", alpha=0.3, bevel=0.04)
    b.box((0, 0, 0.12), (9.4, 0.34, 0.14), ORANGE, cls="neon", bevel=0.04)
    for x in (-3.2, 0.0, 3.2):
        b.box((x, 0, 3.45), (0.08, 0.2, 6.4), ORANGE, cls="neon", bevel=0.02)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.28))


@model("Wild_ArrivalSign", CAT, "Arrival map board: a big blank board (the code draws the five areas with their "
                                "levels; names left blank) in a timber frame under a mossy plank roof. 10 x 3.")
def arrival_sign(b):
    for i, sx in enumerate((-1, 1)):
        x = sx * 4.4
        _rock(b, (x, 0.0, 0.38), (0.6, 0.58, 0.62), "Basalt", seed=20 + i)
        b.cyl((x, 0, 0), 0.42, 7.5, "Timber", segs=10, bevel=0.1)
        for zz in (1.5, 6.3):
            b.torus((x, 0, zz), 0.5, 0.12, "Rust", segs=10, rsegs=4)
    K.board(b, (0, -0.05, 4.2), 8.3, 4.6, trim="Timber", depth=0.45, group="Wild_ArrivalSign_Board", face="Shore")
    b.box((0, -0.05, 1.75), (8.6, 0.6, 0.35), "TimberDark", bevel=0.1)
    # little plank roof
    for sy in (-1, 1):
        b.box((0, sy * 0.6, 7.45), (9.6, 1.4, 0.24), "TimberDark", rot=(-sy * 24, 0, 0), bevel=0.08)
    b.cyl((-4.85, 0, 7.72), 0.24, 9.7, "Timber", rot=(0, 90, 0), segs=8)
    K.moss(b, (-2.6, -0.4, 7.45), 0.55, seed=4, n=3)
    K.moss(b, (2.9, 0.4, 7.45), 0.5, seed=8, n=3)
    K.glow_strip(b, (-4.0, -0.62, 6.86), (4.0, -0.62, 6.86), 0.12, ORANGE)
    for sx in (-1, 1):
        _horn(b, [(sx * 4.6, -0.1, 7.6), (sx * 4.7, -0.15, 8.6), (sx * 4.3, -0.2, 9.3)], 0.22, 0.05, "Bone",
              sides=7)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.22))


@model("Wild_EggStand", CAT, "Rugged egg stand (Mythic and Chromatic egg stands): a stacked-rock plinth, three claw "
                             "cradles with egg spots, a blank sign and two tusk arches with lamps the code recolours. "
                             "10 x 8.")
def egg_stand(b):
    b.box((0, 0, 0.45), (9.4, 7.2, 0.9), "BasaltDark", bevel=0.35)
    b.box((0, 0.1, 1.08), (8.6, 6.3, 0.46), "Basalt", bevel=0.2)
    top = 1.3
    b.box((0, -3.55, 0.22), (5.0, 0.9, 0.44), "BasaltLight", bevel=0.15)      # front step
    for i, (x, y) in enumerate(((-3.9, -2.9), (3.95, -2.85), (-3.85, 2.95), (3.9, 2.9))):
        _rock(b, (x, y, 0.55), (0.9, 0.85, 0.8), ("BasaltLight", "Basalt")[i % 2], seed=30 + i)
    K.glow_strip(b, (-4.0, -3.08, 1.22), (4.0, -3.08, 1.22), 0.12, ORANGE)
    K.moss(b, (-3.2, 2.2, top), 0.9, seed=2, n=3)
    K.moss(b, (3.4, -2.2, top), 0.7, seed=5, n=3)
    # three claw cradles; the middle one stands higher
    for i, x in enumerate((-2.9, 0.0, 2.9)):
        lift = 0.7 if i == 1 else 0.0
        cz = top + lift
        if lift:
            b.cyl((x, 0.2, top - 0.02), 1.45, lift + 0.02, "BasaltDark", segs=8, bevel=0.15)
        b.cyl((x, 0.2, cz), 1.05, 0.5, "BasaltLight", r2=1.25, segs=10, bevel=0.12)
        b.torus((x, 0.2, cz + 0.5), 1.15, 0.13, "BoneDark", segs=12, rsegs=4)
        for k in range(4):
            a = math.radians(45 + 90 * k)
            c, s = math.cos(a), math.sin(a)
            _horn(b, [(x + c * 0.95, 0.2 + s * 0.95, cz + 0.45), (x + c * 1.3, 0.2 + s * 1.3, cz + 1.4),
                      (x + c * 0.85, 0.2 + s * 0.85, cz + 2.4)], 0.2, 0.05, "Bone", sides=6)
        b.set_group("Wild_EggStand_Egg%d" % (i + 1))
        b.sphere((x, 0.2, cz + 0.55 + 1.15), (0.92, 0.92, 1.2), "Bone", segs=14, rings=10)
        b.set_group(b.name)
    # sign on two bone posts at the back
    for x in (-3.6, 3.6):
        b.cyl((x, 2.75, top - 0.05), 0.28, 5.4, "Bone", segs=8, bevel=0.08)
        b.sphere((x, 2.75, top + 5.4), 0.36, "BoneDark", segs=8, rings=6)
    K.board(b, (0, 2.75, 5.7), 7.0, 1.8, trim="Timber", depth=0.35, group="Wild_EggStand_Sign", face="TimberDark")
    # two tusk arches over the sides, a lamp hanging from each (own groups: recoloured per stand)
    for i, sx in enumerate((-1, 1)):
        x = sx * 4.45
        for sy in (-1, 1):
            _horn(b, [(x, sy * 2.75, 1.0), (x + sx * 0.15, sy * 3.0, 4.0), (x + sx * 0.05, sy * 1.9, 6.6),
                      (x, sy * 0.3, 7.45)], 0.5, 0.16, "Bone", sides=8)
        b.torus((x, 0, 7.4), 0.42, 0.14, "Rust", rot=(90, 0, 0), segs=10, rsegs=4)
        K.rod(b, (x, 0, 7.2), (x, 0, 6.65), 0.06, "Tan", segs=5)
        b.cone((x, 0, 6.45), 0.42, 0.4, "TimberDark", segs=8)
        b.set_group("Wild_EggStand_Lamp%d" % (i + 1))
        b.sphere((x, 0, 6.1), 0.4, ORANGE, cls="neon", segs=10, rings=7)
        b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Wild_Arena_BigGoo", CAT, "Boss arena (Lv. 5 area): a slightly sunken sand floor ringed by half-buried rocks "
                                 "and driftwood with three wide openings, goo puddles, and a spawn disc in the "
                                 "middle. Circle 19.")
def arena_big_goo(b):
    b.cyl((0, 0, 0), 15.2, 0.2, "Sand", segs=48)
    b.lathe([(14.6, 0.0), (18.6, 0.0), (17.5, 0.55), (16.5, 0.82), (15.5, 0.32), (14.6, 0.15)], "Shore", segs=48,
            cap_bottom=False, cap_top=False)
    gaps = ((270, 19), (30, 19), (150, 19))
    rnd = random.Random(5)
    ang = 0.0
    k = 0
    while ang < 360:
        if not _in_gap(ang, gaps):
            s = rnd.uniform(1.25, 1.85)
            a = math.radians(ang)
            r = 16.7 + rnd.uniform(-0.3, 0.3)
            _rock(b, (math.cos(a) * r, math.sin(a) * r, 0.35), (s * 1.15, s, s * 0.8),
                  ("Basalt", "BasaltLight", "BasaltDark")[k % 3], seed=100 + k)
            if k % 4 == 1:                     # a driftwood log lying along the ring
                a1, a2 = math.radians(ang + 3), math.radians(ang + 12)
                r2 = 15.9
                p0 = Vector((math.cos(a1) * r2, math.sin(a1) * r2, 0.55))
                p1 = Vector((math.cos(a2) * (r2 + 0.4), math.sin(a2) * (r2 + 0.4), 0.5))
                b.tube([p0, (p0 + p1) / 2 + Vector((0, 0, 0.12)), p1], [0.42, 0.38, 0.3], "Stalk", sides=8)
                stub = (p0 + p1) / 2
                K.rod(b, stub, stub + Vector((0, 0, 0.9)) + (p1 - p0).normalized() * 0.5, 0.14, "BoneDark", segs=6)
            k += 1
        ang += 9.5
    # driftwood stakes with ember lanterns either side of each opening
    for c, hw in gaps:
        for s2 in (-1, 1):
            a = math.radians(c + s2 * (hw - 2.5))
            p = Vector((math.cos(a) * 16.4, math.sin(a) * 16.4, 0))
            out = Vector((math.cos(a), math.sin(a), 0))
            top = p + out * 0.4 + Vector((0, 0, 3.4))
            b.tube([p, (p + top) / 2, top], [0.3, 0.26, 0.2], "Stalk", sides=7)
            b.sphere(top + Vector((0, 0, 0.25)), 0.36, ORANGE, cls="neon", segs=10, rings=7)
            b.cone(top + Vector((0, 0, 0.5)), 0.36, 0.4, "TimberDark", segs=8)
    # goo puddles and bubbles
    for i, (r, a, sx, sy) in enumerate(((7.5, 40, 2.2, 1.5), (10.5, 115, 1.6, 1.2), (8.0, 200, 2.6, 1.8),
                                       (11.5, 320, 1.8, 1.3), (5.5, 285, 1.3, 1.0))):
        aa = math.radians(a)
        x, y = math.cos(aa) * r, math.sin(aa) * r
        b.extrude(_blob(1.0, 12, seed=i), 0.08, "Ooze", loc=(x, y, 0.22), rot=(0, 0, a), scale=(sx, sy, 1.0))
        for j in range(2):
            ox = (j - 0.5) * sx * 0.7
            b.sphere((x + ox, y + (0.3 if j else -0.25), 0.26), 0.28 - j * 0.08, "NeonGreen", cls="neon", segs=8,
                     rings=5, cut_below=0.26)
    # spawn disc (own group)
    b.set_group("Wild_Arena_BigGoo_Spawn")
    b.cyl((0, 0, 0.19), 2.6, 0.07, "ShoreDark", segs=24)
    b.torus((0, 0, 0.27), 2.3, 0.08, ORANGE, cls="neon", segs=32, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.75), margin=1.0)


@model("Wild_Arena_Abomination", CAT, "Boss arena (Lv. 20 area): a cracked dark basalt floor with glowing orange "
                                      "cracks, a broken rock ring with three openings, vents, and a spawn disc. "
                                      "Circle 19.")
def arena_abomination(b):
    b.cyl((0, 0, 0), 15.2, 0.2, "BasaltDark", segs=48)
    b.lathe([(14.6, 0.0), (18.6, 0.0), (17.5, 0.55), (16.5, 0.82), (15.5, 0.32), (14.6, 0.15)], "Basalt", segs=48,
            cap_bottom=False, cap_top=False)
    gaps = ((270, 19), (30, 19), (150, 19))
    # glowing cracks running out from the middle
    for i in range(7):
        a = i * (360 / 7) + 12
        aa = math.radians(a)
        _crack(b, (math.cos(aa) * 3.2, math.sin(aa) * 3.2), a, 9.5 + (i % 3) * 1.5, seed=200 + i, z=0.2)
    # broken rock ring: leaning shards and boulders
    rnd = random.Random(9)
    ang = 0.0
    k = 0
    while ang < 360:
        if not _in_gap(ang, gaps):
            a = math.radians(ang)
            r = 16.7 + rnd.uniform(-0.3, 0.3)
            p = (math.cos(a) * r, math.sin(a) * r, 0.0)
            if k % 2 == 0:
                h = rnd.uniform(2.6, 4.8)
                rr = rnd.uniform(0.9, 1.3)
                M = _shard(b, p, rr, h, ("Basalt", "BasaltDark")[k % 4 // 2], direction=ang, tilt=rnd.uniform(8, 16))
                if k % 4 == 0:
                    _vein(b, p, M, rr, h, 180, seed=k)       # faces the arena
            else:
                s = rnd.uniform(1.1, 1.6)
                _rock(b, (p[0], p[1], 0.35), (s * 1.1, s, s * 0.75), "BasaltDark", seed=300 + k)
            k += 1
        ang += 8.0
    # three vents just inside the rim
    for i, a in enumerate((0, 120, 240)):
        aa = math.radians(a)
        x, y = math.cos(aa) * 12.4, math.sin(aa) * 12.4
        b.lathe([(0, 0), (1.9, 0), (1.5, 0.5), (0.85, 1.3), (0.65, 1.25), (0.45, 1.0), (0, 1.0)], "Basalt",
                loc=(x, y, 0.0), segs=10, smooth=False)
        b.cyl((x, y, 0.95), 0.5, 0.1, ORANGE, cls="neon", segs=10)
        b.sphere((x, y, 1.15), 0.3, ORANGE, cls="neon", segs=8, rings=6)
    # spawn disc (own group)
    b.set_group("Wild_Arena_Abomination_Spawn")
    b.cyl((0, 0, 0.19), 2.6, 0.07, "Obsidian", segs=24)
    b.torus((0, 0, 0.27), 2.3, 0.08, ORANGE, cls="neon", segs=32, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.75), margin=1.0)


@model("Wild_Arena_Colossus", CAT, "World-boss crater in the island centre: a big round basalt floor with glowing "
                                   "cracks, a low stepped rim (2 tall, players see in) with four wide openings (the "
                                   "main one at the front, towards the causeway), four tall bone-and-rock pylons with "
                                   "ember tips at the diagonals, and a tusk arch over the north opening carrying a "
                                   "blank board for the health bar. Circle 40.")
def arena_colossus(b):
    b.cyl((0, 0, 0), 33.4, 0.3, "Basalt", segs=64)
    gaps = ((270, 13.0), (0, 9.5), (90, 9.5), (180, 9.5))
    secs = ((9.5, 80.5), (99.5, 170.5), (189.5, 257.0), (283.0, 350.5))
    for a0, a1 in secs:
        _sector(b, 33.2, 39.9, a0, a1, 0.0, 1.0, "BasaltDark", bevel=0.25)
        _sector(b, 35.0, 38.6, a0 + 0.6, a1 - 0.6, 0.0, 2.0, "Basalt", bevel=0.3)
    # glowing cracks from the middle
    for i in range(8):
        a = i * 45 + 22.5 + (7 if i % 2 else -5)
        aa = math.radians(a)
        _crack(b, (math.cos(aa) * 6.0, math.sin(aa) * 6.0), a, 13.0 + (i % 3) * 3.0, seed=400 + i, z=0.3, r=0.16)
    # rubble near the rim
    rnd = random.Random(21)
    for i in range(9):
        a = i * 40 + 18 + rnd.uniform(-8, 8)
        if _in_gap(a, gaps):
            a += 15
        aa = math.radians(a)
        r = rnd.uniform(25.0, 30.5)
        s = rnd.uniform(1.1, 1.9)
        _rock(b, (math.cos(aa) * r, math.sin(aa) * r, 0.5), (s * 1.15, s, s * 0.7),
              ("BasaltDark", "BasaltLight")[i % 2], seed=500 + i)
    # an inlaid darker band around the fight circle
    for a0 in (0.0, 180.0):
        _sector(b, 18.6, 20.2, a0, a0 + 180.0, 0.28, 0.06, "BasaltDark", bevel=0.0, step_deg=6.0)
    # four pylons at the diagonals
    PH = 17.0
    for i, a in enumerate((45, 135, 225, 315)):
        aa = math.radians(a)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        t = Vector((-d.y, d.x, 0))
        c = d * 36.6
        base = c + Vector((0, 0, 2.0))
        _rock(b, base + Vector((0, 0, 0.8)), (2.6, 2.4, 1.9), "BasaltDark", seed=600 + i, floor=2.0)
        M = _shard(b, base + Vector((0, 0, 0.6)), 2.0, PH, "Basalt", direction=a + 180, tilt=4, sides=6, tip=0.25)
        _vein(b, base + Vector((0, 0, 0.6)), M, 2.0, PH, 0, sides=6, seed=i, z0=0.1, z1=0.7, wr=0.16)
        for zz in (7.0, 11.5):
            b.torus(base + Vector((0, 0, zz)), 2.0 - zz * 0.025, 0.22, "Rust", segs=12, rsegs=4)
        for s2 in (-1, 1):
            _horn(b, [base + t * s2 * 2.4 + Vector((0, 0, 0.3)), base + t * s2 * 3.5 + Vector((0, 0, 5.8)),
                      base + t * s2 * 2.8 + Vector((0, 0, 11.5)), base + t * s2 * 1.1 + Vector((0, 0, 16.0))],
                  0.8, 0.16, "Bone", sides=8)
        tip = base + Vector((0, 0, 0.6 + PH * 0.8))
        b.crystal(tip, 0.95, 4.6, ORANGE, sides=6, tip=0.4, cls="neon")
        b.torus(tip + Vector((0, 0, 0.45)), 1.2, 0.2, "BoneDark", segs=12, rsegs=4)
    # tusk arch over the north opening, carrying the health-bar board (facing the middle)
    ends = []
    for a in (80.5, 99.5):
        aa = math.radians(a)
        ends.append(Vector((math.cos(aa) * 36.8, math.sin(aa) * 36.8, 2.0)))
    for p in ends:
        sx = 1 if p.x > 0 else -1
        _rock(b, p + Vector((0, 0, 0.5)), (1.4, 1.3, 1.1), "BasaltDark", seed=700 + (sx > 0), floor=2.0)
        _horn(b, [p + Vector((0, 0, 0.4)), p + Vector((sx * 0.6, 0, 5.0)), p + Vector((-sx * 1.2, 0, 10.2)),
                  Vector((sx * 0.4, p.y, 13.6))], 0.62, 0.2, "Bone", sides=8)
    b.torus((0, ends[0].y, 13.5), 0.55, 0.18, "Rust", rot=(0, 90, 0), segs=10, rsegs=4)
    for x in (-3.0, 3.0):
        K.rod(b, (x, ends[0].y - 0.2, 11.5), (x * 0.6, ends[0].y, 13.0), 0.09, "Tan", segs=6)
    K.board(b, (0, ends[0].y - 0.3, 10.7), 9.0, 1.6, trim="BoneDark", depth=0.35,
            group="Wild_Arena_Colossus_BarMount", face="Obsidian")
    # spawn disc (own group)
    b.set_group("Wild_Arena_Colossus_Spawn")
    b.cyl((0, 0, 0.29), 4.8, 0.07, "Obsidian", segs=32)
    b.torus((0, 0, 0.38), 4.4, 0.12, ORANGE, cls="neon", segs=40, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.7), margin=1.0)


# ===================================================================================================== decor: shore (Lv. 5)
@model("Shore_Palm", CAT_DECOR, "Curved palm on a sand mound, with a glowing fruit. About 11 tall.")
def shore_palm(b):
    b.sphere((0, 0, 0), (1.9, 1.8, 0.55), "Shore", segs=14, rings=6, cut_below=0.0)
    pts = [(0, 0, 0.1), (0.25, 0.1, 3.5), (0.7, 0.2, 7.0), (0.85, 0.25, 9.6), (0.8, 0.25, 10.5)]
    path = catmull([Vector(p) for p in pts], 4)
    m = len(path) - 1
    radii = [0.6 - 0.28 * i / m for i in range(m + 1)]
    b.tube(path, radii, "Timber", sides=8)
    for i in range(2, m - 1, 2):
        tng = (path[i + 1] - path[i - 1]).normalized()
        b.torus(path[i], radii[i] + 0.03, 0.1, "TimberDark", rot=align(tng), segs=8, rsegs=3)
    crown = path[-1]
    cols = ("Frond", "FrondDark", "MossLight")
    for k in range(8):
        _leaf(b, crown + Vector((0, 0, -0.05)), k * 45 + 12, 3.1, 0.75, 2.0, 0.78, cols[k % 3], thick=0.2)
    for k in range(3):
        a = math.radians(k * 120 + 40)
        b.sphere(crown + Vector((math.cos(a) * 0.42, math.sin(a) * 0.42, -0.5)), 0.33, "TimberDark", segs=8, rings=6)
    b.sphere(crown + Vector((0.1, -0.45, -0.75)), 0.3, "NeonMint", cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Shore_Driftwood", CAT_DECOR, "Pile of bleached driftwood with seaweed and a pebble. Low.")
def shore_driftwood(b):
    for pts, r0, r1, col in ((((-2.8, -0.6, 0.42), (-0.5, -0.2, 0.5), (2.7, 0.5, 0.32)), 0.44, 0.28, "SlabDark"),
                             (((-1.2, 1.7, 0.3), (0.3, 0.3, 0.78), (1.5, -1.7, 0.26)), 0.34, 0.22, "BoneDark")):
        path = catmull([Vector(p) for p in pts], 4)
        m = len(path) - 1
        b.tube(path, [r0 + (r1 - r0) * j / m for j in range(m + 1)], col, sides=8, smooth=False)
        for end, nxt, rr in ((path[0], path[1], r0), (path[-1], path[-2], r1)):
            b.cyl(end, rr * 0.8, 0.06, "Timber", rot=align(end - nxt), segs=8)
    for p0, p1 in (((-1.6, -0.45, 0.6), (-2.0, -1.4, 1.3)), ((1.4, 0.25, 0.55), (1.9, 1.2, 1.1)),
                   ((0.5, -0.9, 0.9), (0.9, -1.5, 1.6))):
        K.rod(b, p0, p1, 0.13, "Stalk", segs=6)
    for k, (x, y, a) in enumerate(((-0.4, -0.45, 120), (1.0, 0.1, 300), (-1.7, 0.8, 60))):
        _leaf(b, (x, y, 0.55), a, 1.8, 0.2, 0.55, 0.32, ("Frond", "MossDark", "FrondDark")[k], thick=0.25)
    _rock(b, (2.1, -1.2, 0.3), (0.7, 0.6, 0.45), "BasaltLight", seed=41)
    _rock(b, (-2.3, 1.1, 0.2), (0.45, 0.4, 0.3), "Basalt", seed=42)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Shore_TidePool", CAT_DECOR, "Rock pool: a ring of flat rocks around clear water with a small glowing "
                                    "anemone. Ground level.")
def shore_tidepool(b):
    b.extrude(_blob(2.75, 14, seed=3), 0.12, "ShoreDark", loc=(0, 0, 0.06))
    b.extrude(_blob(2.45, 14, seed=3), 0.07, "Water", loc=(0, 0, 0.22), cls="glass", alpha=0.55)
    b.extrude(_blob(1.4, 10, seed=6), 0.06, "Sand", loc=(-0.6, 0.2, 0.15))
    for k in range(9):
        a = k * 40 + (k * 13) % 17
        aa = math.radians(a)
        r = 2.75 + (0.12 if k % 2 else -0.1)
        s = 0.65 + 0.3 * ((k * 7) % 5) / 4
        _rock(b, (math.cos(aa) * r, math.sin(aa) * r, 0.18), (s, s * 0.85, s * 0.55),
              ("BasaltLight", "Basalt")[k % 2], seed=50 + k)
    # glowing anemone
    ax, ay = 0.55, 0.35
    b.cyl((ax, ay, 0.1), 0.42, 0.4, "CoralDark", r2=0.32, segs=10)
    for k in range(8):
        a = math.radians(k * 45)
        c, s = math.cos(a), math.sin(a)
        b.tube([Vector((ax + c * 0.18, ay + s * 0.18, 0.45)), Vector((ax + c * 0.42, ay + s * 0.42, 0.85)),
                Vector((ax + c * 0.55, ay + s * 0.55, 1.05))], [0.09, 0.07, 0.04], "NeonPink", sides=5, cls="neon")
    _rock(b, (-1.1, -0.7, 0.15), (0.3, 0.28, 0.2), "BasaltLight", seed=61)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.7))


# ===================================================================================================== decor: jungle (Lv. 15)
@model("Jungle_Giant", CAT_DECOR, "Giant jungle tree: buttress roots, a thick trunk, a broad layered canopy and "
                                  "hanging vines with glowing pods. About 16 tall.")
def jungle_giant(b):
    for k in range(5):
        ang = k * 72 + 10
        aa = math.radians(ang)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        b.extrude([(0, 0), (2.5, 0), (1.5, 0.45), (0.75, 1.4), (0.3, 2.6), (0, 3.8)], 0.55, "TimberDark",
                  loc=d * 0.85, rot=K.rotz(ang) @ Matrix.Rotation(math.radians(90), 3, "X"), bevel=0.12)
    K.tapered_trunk(b, [(0, 0, 0), (0.2, 0.1, 3.5), (-0.2, 0.2, 7.0), (0.1, 0.0, 9.8)], 1.35, 0.75, sides=10)
    for k in range(4):
        aa = math.radians(k * 90 + 35)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        b.tube([Vector((0, 0, 8.4)), d * 1.5 + Vector((0, 0, 9.8)), d * 2.6 + Vector((0, 0, 10.6))],
               [0.45, 0.32, 0.2], "TimberDark", sides=6)
    _canopy(b, (0, 0, 11.3), 3.5, 1.5, ("FrondDark", "Moss", "Frond"), n=7, seed=0.4, segs=10, rings=6)
    _canopy(b, (0.25, -0.15, 13.3), 2.5, 1.25, ("Frond", "FrondDark", "MossLight"), n=4, seed=1.1, segs=9, rings=5)
    for k in range(3):
        aa = math.radians(k * 120 + 70)
        r = 2.6 + (k % 2) * 0.5
        p = Vector((math.cos(aa) * r, math.sin(aa) * r, 10.4))
        L = 2.6 + (k % 3) * 0.9
        K.vine(b, [p, p + Vector((0.15, 0.1, -L * 0.5)), p + Vector((-0.1, 0.05, -L))], r=0.08, pods=1,
               pod_color="NeonMint", pod_r=0.22, n=3)
    K.moss(b, (0.6, -0.9, 0.6), 0.9, seed=1, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Jungle_Vines", CAT_DECOR, "Broken stump draped in vines with glowing pods and big leaves. About 4 tall.")
def jungle_vines(b):
    b.cyl((0, 0, 0), 1.55, 2.7, "TimberDark", r2=1.25, segs=10, bevel=0.1)
    b.cyl((0, 0, 2.62), 1.18, 0.12, "Timber", segs=10)
    for k in range(6):
        aa = math.radians(k * 60 + 15)
        h = 0.7 + 0.25 * ((k * 5) % 4)
        b.crystal((math.cos(aa) * 0.95, math.sin(aa) * 0.95, 2.45), 0.3, h, "TimberDark", sides=4, tip=0.5)
    for k in range(3):
        aa = math.radians(k * 120 + 50)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        b.tube([d * 1.0 + Vector((0, 0, 0.7)), d * 1.9 + Vector((0, 0, 0.25)), d * 2.4 + Vector((0, 0, 0.0))],
               [0.45, 0.3, 0.12], "TimberDark", sides=6)
    K.moss(b, (0.3, -0.2, 2.7), 0.9, seed=3, n=3)
    for k in range(4):
        aa = math.radians(k * 90 + 30)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        K.vine(b, [d * 1.0 + Vector((0, 0, 2.75)), d * 1.6 + Vector((0, 0, 2.0)), d * 1.75 + Vector((0, 0, 0.8)),
                   d * 2.6 + Vector((0, 0, 0.05))], r=0.12, pods=2, pod_color="NeonMint", pod_r=0.2, n=3)
    for k in range(4):
        _leaf(b, (0, 0, 0.3), k * 90 + 75, 3.4, 0.7, 1.0, 0.75, ("Frond", "FrondDark")[k % 2], thick=0.2)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Jungle_Fern", CAT_DECOR, "Big fern clump with two curled fiddleheads. About 2.6 tall.")
def jungle_fern(b):
    b.cyl((0, 0, 0), 0.6, 0.45, "MossDark", r2=0.4, segs=8)
    cols = ("Frond", "FrondDark", "MossLight")
    for k in range(11):
        a = k * (360 / 11) + (k * 17) % 11
        _leaf(b, (0, 0, 0.35), a, 3.2 + 0.4 * (k % 3) / 2, 1.25 + 0.3 * (k % 2), 1.5, 0.62, cols[k % 3], thick=0.18)
    for k, (x, y) in enumerate(((0.25, -0.15), (-0.3, 0.2))):
        pts = [Vector((x, y, 0.3)), Vector((x * 1.4, y * 1.4, 1.6)), Vector((x * 1.6, y * 1.6, 2.35))]
        cx, cy = x * 1.6 + 0.3 * (1 if x > 0 else -1), y * 1.6
        for j in range(6):
            t = j / 5 * 1.6 * math.pi
            rr = 0.35 * (1 - j / 7)
            pts.append(Vector((cx - math.cos(t) * rr * (1 if x > 0 else -1), cy, 2.35 + math.sin(t) * rr)))
        b.tube(catmull(pts, 2), 0.09, "MossLight", sides=5)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


# ===================================================================================================== decor: ember (Lv. 20)
@model("Ember_Rock", CAT_DECOR, "Jagged basalt shards with glowing orange veins and cracks. About 5 tall.")
def ember_rock(b):
    _rock(b, (0, 0, 0.55), (2.4, 2.1, 1.1), "BasaltDark", seed=70)
    shards = (((0.2, 0.1, 0.3), 1.15, 5.2, 30, 8), ((-1.35, 0.6, 0.2), 0.85, 3.6, 160, 18),
              ((1.3, -0.85, 0.2), 0.78, 3.0, 320, 20), ((-0.45, -1.25, 0.2), 0.6, 2.2, 250, 22))
    for i, (p, r, h, d, t) in enumerate(shards):
        M = _shard(b, p, r, h, ("Basalt", "BasaltDark")[i % 2], direction=d, tilt=t)
        _vein(b, p, M, r, h, 270 - d, seed=i)              # faces the front
        if i < 2:
            _vein(b, p, M, r, h, 90 - d, seed=i + 10)      # and the back
    for i, a in enumerate((250, 20, 140)):
        aa = math.radians(a)
        _crack(b, (math.cos(aa) * 1.9, math.sin(aa) * 1.7), a, 1.8, seed=80 + i, z=0.03, r=0.1, segs=4,
               branch=False)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Ember_Vent", CAT_DECOR, "Volcanic vent: a faceted basalt cone with a glowing crater and cracks down its "
                                "sides. About 2.6 tall.")
def ember_vent(b):
    prof = [(0, 0), (2.9, 0), (2.4, 0.6), (1.5, 1.8), (1.05, 2.6), (0.85, 2.55), (0.6, 2.05), (0, 2.05)]
    b.lathe(prof, "Basalt", segs=12, smooth=False)
    b.cyl((0, 0, 2.0), 0.72, 0.1, ORANGE, cls="neon", segs=12)
    b.sphere((0, 0, 2.2), 0.42, ORANGE, cls="neon", segs=8, rings=6)
    surf = [(1.08, 2.58), (1.55, 1.82), (2.0, 1.2), (2.45, 0.62), (2.85, 0.06)]
    rnd = random.Random(90)
    for k in range(4):
        base_a = k * 90 + 30
        pts = []
        for j, (r, z) in enumerate(surf):
            a = math.radians(base_a + rnd.uniform(-7, 7))
            pts.append(Vector((math.cos(a) * (r + 0.03), math.sin(a) * (r + 0.03), z + 0.02)))
        b.tube(pts, [0.12, 0.11, 0.1, 0.08, 0.05], ORANGE, sides=4, cls="neon", smooth=False)
    for i, (a, s) in enumerate(((200, 0.8), (330, 0.65), (90, 0.55))):
        aa = math.radians(a)
        _rock(b, (math.cos(aa) * 2.9, math.sin(aa) * 2.9, 0.3), (s, s * 0.9, s * 0.7), "BasaltDark", seed=91 + i)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Ember_LavaPool", CAT_DECOR, "Glowing lava pool with floating crust and a rim of dark rocks. Ground level.")
def ember_lavapool(b):
    b.extrude(_blob(3.0, 14, seed=11), 0.12, "BasaltDark", loc=(0, 0, 0.06))
    b.extrude(_blob(2.55, 14, seed=11), 0.08, ORANGE, loc=(0, 0, 0.15), cls="neon")
    for i, (x, y, r) in enumerate(((0.6, 0.4, 0.6), (-0.9, -0.5, 0.45), (0.2, -1.2, 0.35), (-0.7, 1.1, 0.3))):
        b.extrude(_blob(r, 8, seed=20 + i, wob=0.25), 0.07, ("BasaltDark", "Basalt")[i % 2], loc=(x, y, 0.2))
    for k in range(10):
        a = k * 36 + (k * 11) % 13
        aa = math.radians(a)
        r = 2.85 + (0.1 if k % 2 else -0.1)
        s = 0.55 + 0.32 * ((k * 3) % 5) / 4
        _rock(b, (math.cos(aa) * r, math.sin(aa) * r, 0.2), (s, s * 0.85, s * 0.6), ("BasaltDark", "Basalt")[k % 2],
              seed=120 + k)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.75))


# ===================================================================================================== decor: bog (Lv. 25)
@model("Bog_Tree", CAT_DECOR, "Twisted dead bog tree with hanging moss and glowing toxic shelf fungus. About 9 "
                              "tall.")
def bog_tree(b):
    b.extrude(_blob(2.4, 12, seed=5), 0.08, "OozeDark", loc=(0, 0, 0.04))
    K.tapered_trunk(b, [(0, 0, 0), (0.6, 0.2, 2.5), (-0.3, 0.5, 5.0), (0.4, -0.2, 7.4), (0.1, 0.1, 8.6)], 0.95, 0.28,
                    color="Ash", sides=8)
    for k in range(4):
        aa = math.radians(k * 90 + 20)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        b.tube([d * 0.5 + Vector((0, 0, 0.8)), d * 1.5 + Vector((0, 0, 0.35)), d * 2.3 + Vector((0, 0, 0.0))],
               [0.38, 0.24, 0.1], "ObsidianLight", sides=6)
    rnd = random.Random(14)
    branches = ((5.2, 30, 3.0), (6.3, 150, 2.8), (7.2, 260, 3.2), (8.0, 340, 2.4), (6.8, 95, 2.2))
    for i, (z, a, L) in enumerate(branches):
        aa = math.radians(a)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        p0 = Vector((0.1, 0.1, z))
        p1 = p0 + d * L * 0.5 + Vector((0, 0, 0.9))
        p2 = p0 + d * L + Vector((0.2, -0.2, 0.6 + rnd.uniform(-0.4, 0.6)))
        b.tube(catmull([p0, p1, p2], 3), [0.3, 0.26, 0.2, 0.16, 0.12, 0.09, 0.06], "Ash", sides=6)
        twig = p1 + d * 0.2
        K.rod(b, twig, twig + Vector((0, 0, 0.9)) + Vector((-d.y, d.x, 0)) * 0.5, 0.07, "Ash", segs=5)
        for j, t in enumerate((0.55, 0.95)):
            hp = p0 + (p2 - p0) * t + Vector((0, 0, 0.35 if t < 0.7 else 0.4))
            L2 = rnd.uniform(1.3, 2.3)
            b.tube([hp, hp + Vector((0.08, 0.05, -L2 * 0.5)), hp + Vector((-0.05, 0.08, -L2))], [0.13, 0.09, 0.03],
                   ("MossLight", "OozeLight")[(i + j) % 2], sides=5)
    for i, (z, a) in enumerate(((2.2, 250), (3.4, 300), (4.6, 200))):
        aa = math.radians(a)
        b.sphere((math.cos(aa) * 0.75 + 0.15, math.sin(aa) * 0.75 + 0.3, z), (0.55, 0.55, 0.16), "NeonGreen",
                 cls="neon", segs=10, rings=5)
    K.moss(b, (-0.8, 0.9, 0.08), 0.8, color="MossDark", seed=2, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Bog_Stalk", CAT_DECOR, "Three tall purple-capped stalks with glowing toxic undersides and spots, on a bog "
                               "mound. About 8 tall.")
def bog_stalk(b):
    b.sphere((0, 0, 0), (2.2, 2.0, 0.5), "OozeDark", segs=14, rings=6, cut_below=0.0)
    K.moss(b, (-1.2, 0.8, 0.25), 0.7, seed=6, n=3)
    stalks = (((0.2, 0.3), 7.0, (0.4, 0.1), 1.6, 0.38), ((-1.3, -0.6), 5.0, (-0.5, -0.3), 1.2, 0.3),
              ((1.15, -1.0), 3.4, (0.35, -0.35), 0.9, 0.24))
    for i, ((x, y), h, (lx, ly), rc, rs) in enumerate(stalks):
        p0 = Vector((x, y, 0.2))
        top = Vector((x + lx, y + ly, h))
        mid = (p0 + top) / 2 + Vector((-lx * 0.35, -ly * 0.35, 0))
        path = catmull([p0, mid, top], 3)
        m = len(path) - 1
        b.tube(path, [rs * (1.0 - 0.3 * j / m) for j in range(m + 1)], "Stalk", sides=8)
        b.cyl(top - Vector((0, 0, 0.22)), rc * 0.86, 0.12, "NeonGreen", cls="neon", segs=14)
        b.sphere(top, (rc, rc, rc * 0.55), ("Cap", "CapLight", "Cap")[i], segs=16, rings=7, cut_below=top.z - 0.1)
        for k in range(4):
            a = math.radians(k * 90 + 25 * i)
            sp = top + Vector((math.cos(a) * rc * 0.55, math.sin(a) * rc * 0.55, rc * 0.4))
            b.sphere(sp, 0.13 + 0.04 * (k % 2) + rc * 0.04, "NeonGreen", cls="neon", segs=6, rings=4)
        if i == 0:
            b.torus(path[m // 2 + 1], 0.48, 0.1, "Stalk", rot=align(path[m // 2 + 2] - path[m // 2]), segs=10,
                    rsegs=3)
    for k, (x, y) in enumerate(((1.4, 0.9), (-0.4, 1.3), (-1.7, -1.4))):
        b.cyl((x, y, 0.15), 0.1, 0.6, "Stalk", segs=6)
        b.sphere((x, y, 0.75), (0.28, 0.28, 0.16), "CapLight", segs=8, rings=5, cut_below=0.7)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Bog_Bubbles", CAT_DECOR, "Flat toxic puddle with glowing bubbles, a mud rim and dead reeds. Ground level.")
def bog_bubbles(b):
    b.extrude(_blob(3.0, 14, seed=31), 0.12, "OozeDark", loc=(0, 0, 0.06))
    b.extrude(_blob(2.5, 14, seed=31), 0.06, "ToxicGreen", loc=(0, 0, 0.15))
    for i, (x, y, r) in enumerate(((0.4, 0.3, 0.6), (-0.9, -0.4, 0.42), (1.2, -0.9, 0.3), (-0.4, 1.2, 0.34),
                                   (0.9, 1.0, 0.22), (-1.4, 0.6, 0.18))):
        if r > 0.3:
            b.sphere((x, y, 0.17), r, "GlassGreen", cls="glass", alpha=0.45, segs=12, rings=6, cut_below=0.17)
        else:
            b.sphere((x, y, 0.17), r, "NeonGreen", cls="neon", segs=8, rings=5, cut_below=0.17)
    for k, a in enumerate((40, 160, 290)):
        aa = math.radians(a)
        x, y = math.cos(aa) * 2.75, math.sin(aa) * 2.75
        for j in range(3):
            b.cone((x + (j - 1) * 0.22, y + (j % 2) * 0.18, 0.1), 0.07, 1.0 + 0.35 * j, "Ash", segs=5)
        K.moss(b, (x, y, 0.1), 0.45, seed=k, n=2)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.75))


# ===================================================================================================== decor: storm (Lv. 30)
@model("Storm_Crystal", CAT_DECOR, "Dark blue crystal spires with electric-blue glowing cores. About 7 tall.")
def storm_crystal(b):
    _rock(b, (0, 0, 0.4), (2.2, 2.0, 0.85), "BasaltDark", seed=140)
    spires = (((0.0, 0.2, 0.25), 1.0, 7.0, 80, 6), ((-1.3, -0.4, 0.15), 0.75, 4.6, 200, 20),
              ((1.2, -0.6, 0.15), 0.7, 3.8, 330, 22), ((0.35, 1.35, 0.15), 0.55, 2.8, 100, 25))
    for i, (p, r, h, d, t) in enumerate(spires):
        M = _tilt(d, t)
        b.crystal(p, r, h, "Navy", rot=M, sides=6, tip=0.32, cls="glass", alpha=0.5)
        b.crystal(p, r * 0.4, h * 0.88, "NeonBlue", rot=M, sides=6, tip=0.4, cls="neon")
        b.crystal(p, r * 1.08, h * 0.26, "NightDark", rot=M, sides=6, tip=0.05)
    for i, (x, y, a) in enumerate(((-0.5, -1.5, 250), (1.6, 0.8, 30), (-1.6, 1.0, 140))):
        M = _tilt(a, 35)
        b.crystal((x, y, 0.1), 0.25, 1.1, "BlueDark", rot=M, sides=5)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Storm_Rock", CAT_DECOR, "Dark rock with dark blue crystal growth and glowing tips. About 3.5 tall.")
def storm_rock(b):
    _rock(b, (0, 0, 1.1), (2.3, 1.9, 1.6), "Basalt", seed=150)
    _rock(b, (1.55, -0.95, 0.45), (1.05, 0.95, 0.75), "BasaltDark", seed=151)
    _rock(b, (-1.7, 0.6, 0.35), (0.8, 0.7, 0.55), "BasaltDark", seed=152)
    for i, (x, y, z, r, h, d, t) in enumerate(((0.2, 0.1, 2.0, 0.5, 1.9, 60, 12), (-0.7, -0.3, 1.8, 0.4, 1.4, 200, 30),
                                               (0.9, 0.5, 1.6, 0.35, 1.2, 40, 35), (-0.2, -0.8, 1.4, 0.32, 1.0, 270, 45),
                                               (1.6, -1.0, 0.9, 0.3, 0.9, 320, 30))):
        M = _tilt(d, t)
        b.crystal((x, y, z), r, h, "Navy", rot=M, sides=6)
        b.crystal((x, y, z), r * 0.45, h * 1.12, "NeonBlue", rot=M, sides=6, tip=0.45, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("Storm_Rod", CAT_DECOR, "Natural lightning-rod spire: stacked dark rock with glowing blue veins and a crown "
                               "of glowing prongs. About 12 tall.")
def storm_rod(b):
    _rock(b, (0, 0, 0.55), (2.0, 1.8, 1.05), "BasaltDark", seed=160)
    _rock(b, (1.6, 0.9, 0.3), (0.7, 0.6, 0.5), "Basalt", seed=161)
    _rock(b, (-1.4, -1.1, 0.25), (0.6, 0.55, 0.4), "Basalt", seed=162)
    segs = (((0.0, 0.0, 0.5), 1.0, 0.75, 3.3, "Basalt"), ((0.12, 0.05, 3.7), 0.78, 0.56, 3.0, "BasaltDark"),
            ((0.05, 0.15, 6.6), 0.58, 0.36, 2.7, "Basalt"))
    for p, r0, r1, h, col in segs:
        b.cyl(p, r0, h, col, r2=r1, segs=6, smooth=False, bevel=0.08)
    tip_base = Vector((0.08, 0.12, 9.25))
    b.crystal(tip_base, 0.4, 1.9, "NightDark", sides=6, tip=0.5)
    # glowing veins spiralling up
    for k in range(2):
        pts = []
        for j in range(9):
            t = j / 8
            z = 0.9 + t * 8.2
            r = 1.0 - 0.62 * t + 0.03
            a = math.radians(k * 180 + t * 300)
            pts.append(Vector((math.cos(a) * r + 0.08 * t, math.sin(a) * r + 0.12 * t, z)))
        b.tube(pts, [0.1 - 0.05 * j / 8 for j in range(9)], "NeonBlue", sides=4, cls="neon", smooth=False)
    b.ico(tip_base + Vector((0, 0, 2.15)), 0.5, "NeonBlue", subdiv=1, cls="neon")
    for k in range(3):
        a = math.radians(k * 120 + 30)
        p = tip_base + Vector((math.cos(a) * 0.35, math.sin(a) * 0.35, 0.6))
        M = _tilt(k * 120 + 30, 28)
        b.crystal(p, 0.16, 1.3, "NeonBlue", rot=M, sides=4, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))
