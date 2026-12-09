"""Environment decor: nature, street furniture and props for the lobby and labs."""
import math
import random
from mathutils import Vector
from .core import model, align, catmull, bezier, rounded_rect_poly, circle_poly

CAT = "Decor"


# --------------------------------------------------------------------------
# local helpers
# --------------------------------------------------------------------------
def flatten(ob, z0=0.0):
    """Clamp every vertex below z0 up to z0 (flat base that sits on the ground)."""
    for v in ob.data.vertices:
        if v.co.z < z0:
            v.co.z = z0
    ob.data.update()
    return ob


def blob_poly(r, n=28, seed=0, wob=0.13, sx=1.0, sy=1.0):
    rnd = random.Random(seed)
    p1, p2 = rnd.uniform(0, 6.28), rnd.uniform(0, 6.28)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + wob * math.sin(3 * a + p1) + wob * 0.6 * math.sin(5 * a + p2)
        pts.append((math.cos(a) * r * k * sx, math.sin(a) * r * k * sy))
    return pts


def flower_poly(R, lobes=5, n=40):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = R * (0.62 + 0.38 * abs(math.cos(lobes * a / 2)))
        pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


def on_sphere(c, r, d):
    d = Vector(d).normalized()
    return Vector(c) + d * r, d


# --------------------------------------------------------------------------
# Trees
# --------------------------------------------------------------------------
@model("Decor_TreeRound", CAT, "Round cloud tree (~11 studs) with chunky trunk and a few apples")
def tree_round(m):
    m.lathe([(1.25, 0.0), (0.98, 0.35), (0.74, 1.4), (0.64, 4.0), (0.6, 6.4), (0.0, 6.6)], "Wood", segs=12)
    # two short branch stubs into the canopy
    m.tube(catmull([(0.2, 0, 4.4), (1.0, 0, 5.4), (1.5, 0.1, 6.4)], 3), [0.32, 0.26, 0.22, 0.2, 0.18, 0.16, 0.15], "Wood", sides=8)
    m.tube(catmull([(-0.2, 0, 4.8), (-0.9, 0, 5.6), (-1.3, 0, 6.3)], 3), [0.3, 0.25, 0.22, 0.2, 0.18, 0.16, 0.15], "Wood", sides=8)
    blobs = [((0.0, 0.1, 8.0), 3.2, "Leaf"), ((-2.1, 0.5, 6.8), 2.3, "LeafDark"),
             ((2.2, 0.2, 7.0), 2.4, "Leaf"), ((0.4, 1.6, 6.6), 2.2, "LeafDark"),
             ((-0.6, -1.1, 9.1), 1.7, "LeafLight")]
    for c, r, col in blobs:
        m.sphere(c, r, col, segs=16, rings=10)
    for d in ((0.5, -1, 0.1), (-0.6, -1, -0.15), (0.95, -0.55, 0.45), (-0.95, -0.6, 0.55)):
        p, n = on_sphere((0, 0.1, 8.0), 3.15, d)
        m.sphere(p, 0.32, "Red", segs=10, rings=6)
        m.cyl(p + n * 0.22, 0.05, 0.25, "WoodDark", rot=align(Vector((0, 0, 1)) + n * 0.3), segs=6)


@model("Decor_TreePine", CAT, "Stylised stacked-cone pine tree (~12 studs)")
def tree_pine(m):
    m.lathe([(0.75, 0.0), (0.55, 0.3), (0.45, 1.0), (0.42, 3.0), (0.0, 3.1)], "WoodDark", segs=10)
    tiers = [(1.4, 3.4, 4.6, "LeafDark"), (4.4, 2.8, 4.1, "Leaf"), (7.2, 2.1, 3.7, "LeafDark")]
    for z0, r, h, col in tiers:
        m.lathe([(0.0, z0 + 0.25), (r * 0.82, z0), (r, z0 + 0.22), (r * 0.93, z0 + 0.5),
                 (r * 0.5, z0 + h * 0.55), (r * 0.12, z0 + h * 0.92), (0.0, z0 + h)], col, segs=14)
    m.sphere((0, 0, 11.0), 0.32, "LeafLight", segs=10, rings=6)
    # a few pine cones peeking out
    for a, z in ((30, 2.0), (200, 4.9), (110, 7.6)):
        rr = {2.0: 3.0, 4.9: 2.45, 7.6: 1.8}[z]
        x, y = math.cos(math.radians(a)) * rr, math.sin(math.radians(a)) * rr
        m.sphere((x, y, z), (0.24, 0.24, 0.34), "Brown", segs=8, rings=6)


@model("Decor_MutantTree", CAT, "Whimsical mutated tree: curly purple trunk, mint canopy, glowing bulbs (neon)")
def tree_mutant(m):
    trunk = catmull([(0, 0, 0), (0.2, 0, 1.6), (-0.9, 0.1, 3.4), (0.3, 0, 5.2), (1.0, 0, 6.4), (0.2, 0, 7.6)], 5)
    n = len(trunk)
    m.tube(trunk, [lerp_r(0.95, 0.45, i / (n - 1)) for i in range(n)], "PlumDark", sides=12)
    m.lathe([(1.25, 0.0), (0.95, 0.25), (0.7, 0.8), (0.0, 0.9)], "PlumDark", segs=12)
    # canopy
    for c, r, col in (((0.2, 0, 8.6), 2.4, "SlimeMint"), ((-1.5, 0.3, 7.8), 1.6, "SlimeMintDark"),
                      ((1.7, 0.2, 8.0), 1.7, "SlimeMintDark"), ((0.3, 0.9, 9.7), 1.3, "SlimeMintLight")):
        m.sphere(c, r, col, segs=16, rings=10)
    # curly tendrils ending in glowing bulbs
    tendrils = [
        ([(-0.6, 0, 3.3), (-1.8, -0.1, 3.9), (-2.7, -0.2, 3.5), (-2.6, -0.3, 2.7)], "ToxicGreen"),
        ([(0.7, 0, 5.5), (1.9, -0.2, 5.9), (2.8, -0.3, 5.4), (2.8, -0.3, 4.6)], "Cyan"),
        ([(-1.2, 0.0, 7.5), (-2.6, -0.3, 7.4), (-3.2, -0.4, 6.6), (-3.0, -0.4, 5.9)], "Magenta"),
        ([(1.8, 0.0, 7.6), (3.1, -0.2, 7.6), (3.5, -0.3, 6.9), (3.3, -0.3, 6.3)], "ToxicGreen"),
    ]
    for pts, col in tendrils:
        path = catmull(pts, 4)
        k = len(path)
        m.tube(path, [lerp_r(0.24, 0.13, i / (k - 1)) for i in range(k)], "Plum", sides=8)
        end = Vector(pts[-1])
        m.cyl(end + Vector((0, 0, -0.05)), 0.2, 0.18, "PlumDark", rot=(180, 0, 0), segs=10)
        m.sphere(end + Vector((0, 0, -0.62)), 0.5, col, cls="neon", segs=14, rings=10)
    # spiral curl on top
    curl = [(0.3 + 0.55 * math.cos(t) * (1 - t / 9), 0, 10.6 + 0.45 * math.sin(t) * (1 - t / 9) + t * 0.05)
            for t in [i * 0.6 for i in range(12)]]
    m.tube([(0.3, 0, 10.4)] + curl, 0.16, "SlimeMintDark", sides=8)


def lerp_r(a, b, t):
    return a + (b - a) * t


# --------------------------------------------------------------------------
# Plants & rocks
# --------------------------------------------------------------------------
@model("Decor_Bush", CAT, "Round bush cluster with red berries")
def bush(m):
    blobs = [((0, 0, 1.3), 1.65, "Leaf"), ((-1.45, 0.25, 0.95), 1.25, "LeafDark"),
             ((1.5, 0.15, 1.0), 1.3, "Leaf"), ((0.2, 0.9, 1.0), 1.3, "LeafDark"),
             ((-0.5, -0.6, 2.35), 0.85, "LeafLight")]
    for c, r, col in blobs:
        flatten(m.sphere(c, r, col, segs=16, rings=10), 0.0)
    rnd = random.Random(4)
    for c, r, _ in blobs[:4]:
        for _ in range(3):
            a = rnd.uniform(-2.4, -0.7)
            e = rnd.uniform(0.15, 0.85)
            d = (math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))
            p, _ = on_sphere(c, r * 0.97, d)
            if p.z > 0.35:
                m.sphere(p, 0.19, "RedDark" if rnd.random() < 0.3 else "Red", segs=8, rings=6)


@model("Decor_Rocks", CAT, "Cluster of three chunky faceted rocks with a moss cap")
def rocks(m):
    big = m.ico((0, 0.2, 0.75), (1.6, 1.3, 1.25), "Stone", rot=(8, -6, 20), subdiv=1)
    flatten(big)
    flatten(m.ico((1.7, -0.6, 0.45), (0.95, 0.8, 0.8), "StoneDark", rot=(-10, 12, 50), subdiv=1))
    flatten(m.ico((-1.55, -0.55, 0.3), (0.7, 0.6, 0.55), "Stone", rot=(15, 5, -30), subdiv=1))
    flatten(m.ico((0.6, -1.5, 0.12), (0.32, 0.28, 0.22), "StoneDark", rot=(0, 0, 10), subdiv=1))
    # moss cap on the big rock
    moss = m.sphere((-0.15, 0.35, 1.5), (1.0, 0.85, 0.42), "GrassDark", rot=(6, -4, 20), segs=12, rings=8)
    flatten(moss, 1.25)


@model("Decor_Flowers", CAT, "Flower patch: six cartoon flowers on a little grass mound")
def flowers(m):
    m.lathe([(2.4, 0.0), (2.3, 0.12), (1.7, 0.3), (0.0, 0.38)], "Grass", segs=20)
    specs = [((-1.1, -0.5), 1.5, "Pink", "Yellow"), ((0.2, -0.9), 1.15, "Sky", "Yellow"),
             ((1.2, -0.2), 1.75, "Violet", "Orange"), ((-0.3, 0.6), 2.0, "OffWhite", "Yellow"),
             ((0.9, 0.9), 1.3, "Orange", "Cream"), ((-1.5, 0.6), 1.25, "HotPink", "Yellow")]
    for (x, y), h, petal, centre in specs:
        top = Vector((x * 1.12, y * 1.12 - 0.15, h))
        stem = bezier((x, y, 0.3), (x, y, h * 0.5), (top.x, top.y, h * 0.75), top, 5)
        m.tube(stem, 0.07, "GreenDark", sides=6, caps=False)
        face = (Vector((x, y, 0)) * 0.25 + Vector((0, -0.55, 1))).normalized()
        m.extrude(flower_poly(0.5, n=25), 0.12, petal, loc=top, rot=align(face), bevel=0.04)
        m.sphere(top + face * 0.08, (0.2, 0.2, 0.11), centre, rot=align(face), segs=10, rings=6)
    # leaves
    for a in (20, 140, 260):
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        c = d * 1.3 + Vector((0, 0, 0.45))
        m.sphere(c, (0.55, 0.22, 0.08), "Leaf", rot=align(Vector((0, 0, 1)) + d * 0.5, roll=a + 90),
                 segs=10, rings=6)


@model("Decor_GrassTuft", CAT, "Small grass tuft clump")
def grass_tuft(m):
    rnd = random.Random(7)
    cols = ["Grass", "GrassDark", "LeafLight"]
    for i in range(9):
        a = 2 * math.pi * i / 9 + rnd.uniform(-0.2, 0.2)
        d = Vector((math.cos(a), math.sin(a), 0))
        h = rnd.uniform(1.0, 1.6)
        lean = rnd.uniform(0.35, 0.7)
        base = d * 0.22
        pts = bezier(base, base + Vector((0, 0, h * 0.5)), base + d * lean * 0.6 + Vector((0, 0, h * 0.9)),
                     base + d * lean + Vector((0, 0, h)), 4)
        m.tube(pts, [0.17, 0.15, 0.11, 0.06, 0.0], cols[i % 3], sides=6, sx=1.0, sy=0.45)
    m.lathe([(0.55, 0.0), (0.4, 0.15), (0.0, 0.2)], "GrassDark", segs=10)


@model("Decor_MushroomBig", CAT, "Giant cute mushroom (~6 studs) with a smiley stem, plus a small one")
def mushroom_big(m):
    def shroom(ox, oy, s, cap, spots, face):
        o = Vector((ox, oy, 0))
        m.lathe([(0.95 * s, 0.0), (1.08 * s, 0.3 * s), (0.98 * s, 1.5 * s), (0.82 * s, 3.2 * s), (0.0, 3.4 * s)],
                "Cream", loc=o, segs=18)
        prof = [(0.75 * s, 3.55 * s), (2.6 * s, 3.75 * s), (3.0 * s, 4.05 * s), (2.85 * s, 4.75 * s),
                (2.2 * s, 5.5 * s), (1.2 * s, 6.0 * s), (0.0, 6.15 * s)]
        m.lathe(prof, cap, loc=o, segs=20)
        m.lathe([(0.7 * s, 3.5 * s), (2.65 * s, 3.72 * s), (0.0, 3.85 * s)], "Tan", loc=o, segs=20)
        # spots
        for a, z, r in spots:
            zz = z * s
            # interpolate cap radius at height zz
            rr = 0.0
            for (r0, z0), (r1, z1) in zip(prof[:-1], prof[1:]):
                if z0 <= zz <= z1 and z1 > z0:
                    rr = r0 + (r1 - r0) * (zz - z0) / (z1 - z0)
            p = o + Vector((math.cos(math.radians(a)) * rr, math.sin(math.radians(a)) * rr, zz))
            nrm = Vector((math.cos(math.radians(a)) * 1.0, math.sin(math.radians(a)) * 1.0,
                          (zz - 4.0 * s) / (1.6 * s) + 0.25))
            m.sphere(p, (r * s, r * s, r * s * 0.32), "EyeWhite", rot=align(nrm), segs=10, rings=5)
        if face:
            fz = 1.7 * s
            for sx in (-1, 1):
                ang = math.radians(-90 + sx * 22)
                p = o + Vector((math.cos(ang) * 1.0 * s, math.sin(ang) * 1.0 * s, fz))
                nrm = Vector((math.cos(ang), math.sin(ang), 0))
                m.sphere(p, (0.17 * s, 0.17 * s, 0.07 * s), "Pupil", rot=align(nrm), segs=10, rings=6)
                m.sphere(p + nrm * 0.03 * s + Vector((0, 0, 0.06 * s)) - nrm.cross(Vector((0, 0, 1))) * 0.05 * s,
                         0.05 * s, "EyeWhite", segs=6, rings=4)
                pb = o + Vector((math.cos(ang + sx * 0.32) * 0.98 * s, math.sin(ang + sx * 0.32) * 0.98 * s, fz - 0.3 * s))
                m.sphere(pb, (0.17 * s, 0.17 * s, 0.05 * s), "Blush", rot=align(Vector((pb.x - o.x, pb.y - o.y, 0))),
                         segs=10, rings=6)
            smile = [o + Vector((math.sin(t) * 1.0 * s, -math.cos(t) * 1.0 * s, fz - 0.42 * s + 0.12 * s * (t / 0.3) ** 2))
                     for t in [i * 0.06 - 0.3 for i in range(11)]]
            m.tube(smile, [0.0, 0.04 * s, 0.05 * s, 0.055 * s, 0.06 * s, 0.06 * s, 0.06 * s, 0.055 * s, 0.05 * s, 0.04 * s, 0.0],
                   "Mouth", sides=6)

    shroom(0, 0, 1.0, "MushroomRed",
           [(-90, 5.0, 0.5), (-40, 4.4, 0.38), (-140, 4.5, 0.42), (30, 5.2, 0.4), (150, 5.1, 0.45),
            (90, 4.4, 0.4), (-95, 5.9, 0.3), (210, 4.3, 0.35), (-10, 5.6, 0.3)], True)
    shroom(3.2, -1.6, 0.42, "Violet", [(-90, 5.0, 0.55), (-20, 4.5, 0.45), (-160, 4.5, 0.45), (60, 5.2, 0.45)], False)


# --------------------------------------------------------------------------
# Street furniture
# --------------------------------------------------------------------------
@model("Decor_LampPost", CAT, "Teal lamppost (~9 studs) with a glowing bulb (neon)")
def lamp_post(m):
    m.cyl((0, 0, 0), 0.85, 0.45, "LabTealDark", bevel=0.15, segs=16)
    m.lathe([(0.62, 0.45), (0.6, 0.8), (0.32, 1.4), (0.26, 1.7), (0.0, 1.75)], "LabTealDark", segs=16)
    m.cyl((0, 0, 1.5), 0.22, 5.6, "LabTeal", segs=12)
    for z in (1.75, 4.2, 7.0):
        m.torus((0, 0, z), 0.27, 0.1, "LabTealDark", segs=16, rsegs=8)
    # lamp head
    m.lathe([(0.0, 7.05), (0.5, 7.1), (0.62, 7.3), (0.35, 7.45), (0.0, 7.5)], "LabTealDark", segs=16)
    m.sphere((0, 0, 8.05), 0.68, "Star", cls="neon", segs=18, rings=12)
    m.lathe([(0.0, 8.35), (0.95, 8.5), (1.0, 8.62), (0.55, 8.95), (0.15, 9.2), (0.0, 9.22)], "LabTeal",
            segs=16)
    m.sphere((0, 0, 9.35), 0.18, "LabTealDark", segs=10, rings=6)
    # little hanging flower basket for charm
    m.tube([(0.2, 0, 6.2), (1.0, 0, 6.35), (1.25, 0, 6.15)], 0.08, "LabTealDark", sides=6)
    m.lathe([(0.0, 5.45), (0.34, 5.5), (0.42, 5.8), (0.0, 5.85)], "WoodLight", loc=(1.3, 0, 0), segs=12)
    m.sphere((1.3, 0, 5.9), (0.42, 0.42, 0.22), "Leaf", segs=10, rings=6)
    for dx, dy, col in ((0.18, -0.2, "Pink"), (-0.15, -0.15, "Yellow"), (0.05, 0.2, "Violet")):
        m.sphere((1.3 + dx, dy, 6.07), 0.13, col, segs=8, rings=5)


@model("Decor_Bench", CAT, "Park bench: wooden planks on a teal metal frame")
def bench(m):
    # seat planks
    for y in (-0.55, 0.0, 0.55):
        m.box((0, y, 1.75), (5.0, 0.48, 0.22), "WoodLight", bevel=0.08)
    # back planks, leaning back
    for z, y in ((2.55, 0.92), (3.2, 1.03)):
        m.box((0, y, z), (5.0, 0.18, 0.48), "Wood", rot=(-12, 0, 0), bevel=0.07)
    for x in (-2.2, 2.2):
        m.box((x, -0.6, 0.85), (0.28, 0.3, 1.7), "LabTeal", bevel=0.08)        # front leg
        m.box((x, 0.85, 1.6), (0.28, 0.3, 3.3), "LabTeal", rot=(-12, 0, 0), bevel=0.08)  # back leg
        m.box((x, 0.1, 1.55), (0.3, 1.8, 0.22), "LabTeal", bevel=0.08)         # seat rail
        m.tube(catmull([(x, -0.95, 2.35), (x, -0.4, 2.45), (x, 0.4, 2.45), (x, 0.85, 2.3)], 3), 0.15,
               "LabTealDark", sides=8)
        m.cyl((x, -0.6, 1.75), 0.11, 0.62, "LabTeal", segs=8)
        for y in (-0.6, 0.85):
            m.cyl((x, y, 0), 0.28, 0.12, "LabTealDark", segs=10)


@model("Decor_Signpost", CAT, "Wooden signpost with three arrow boards (flat fronts for SurfaceGui: SHOP / LABS / PLAZA)")
def signpost(m):
    m.lathe([(0.9, 0.0), (0.8, 0.15), (0.0, 0.28)], "GrassDark", segs=12)
    m.box((0, 0, 3.6), (0.5, 0.5, 7.2), "WoodDark", bevel=0.1)
    m.cone((0, 0, 7.2), 0.42, 0.5, "WoodDark", segs=4, rot=(0, 0, 45), sharp=30)
    arrow = [(-1.7, -0.48), (1.25, -0.48), (1.8, 0.0), (1.25, 0.48), (-1.7, 0.48)]
    boards = [(6.2, 1, 8, "WoodLight"), (5.0, -1, -10, "Tan"), (3.8, 1, 5, "WoodLight")]
    for z, side, yaw, col in boards:
        poly = [(x * side, y) for x, y in arrow]
        cx = 1.35 * side
        m.extrude(poly, 0.22, col, loc=(cx * math.cos(math.radians(yaw)), cx * math.sin(math.radians(yaw)) - 0.36, z),
                  rot=(90, 0, yaw), bevel=0.05)
        # nail
        m.sphere((0, -0.5, z), 0.09, "SteelDark", segs=8, rings=5)


@model("Decor_Crate", CAT, "Wooden lab supply crate (3x3x3)")
def crate(m):
    m.box((0, 0, 1.5), (2.8, 2.8, 2.8), "WoodLight", bevel=0.1)
    e = 3.0 / 2 - 0.16
    # frame beams on the 12 edges
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box((sx * e, sy * e, 1.5), (0.36, 0.36, 3.0), "Wood", bevel=0.08)
    for sz in (0.18, 2.82):
        for s in (-1, 1):
            m.box((0, s * e, sz), (2.3, 0.34, 0.34), "Wood", bevel=0.08)
            m.box((s * e, 0, sz), (0.34, 2.3, 0.34), "Wood", bevel=0.08)
    # diagonal braces on the sides
    for s in (-1, 1):
        m.box((s * 1.43, 0, 1.5), (0.14, 3.1, 0.34), "Wood", rot=(45, 0, 0), bevel=0.05)
    # plank grooves on the front & label plate
    for z in (1.05, 1.95):
        m.box((0, -1.42, z), (2.4, 0.06, 0.07), "WoodDark", bevel=0.02)
    m.extrude(rounded_rect_poly(1.35, 0.85, 0.2), 0.08, "LabTeal", loc=(0, -1.46, 1.5), rot=(90, 0, 0), bevel=0.03)
    w, t = 0.32, 0.1
    plus = [(t, w), (-t, w), (-t, t), (-w, t), (-w, -t), (-t, -t), (-t, -w), (t, -w), (t, -t), (w, -t), (w, t), (t, t)]
    m.extrude(plus, 0.06, "EyeWhite", loc=(0, -1.52, 1.5), rot=(90, 0, 0))


# --------------------------------------------------------------------------
# Ground pieces & sky
# --------------------------------------------------------------------------
@model("Decor_SlimePuddle", CAT, "Glowing green slime puddle with bubbles (flat ground decal)")
def slime_puddle(m):
    m.extrude(blob_poly(2.2, 36, seed=3, sx=1.2), 0.16, "SlimeGreen", loc=(0, 0, 0.08), bevel=0.06, bseg=2)
    m.extrude(blob_poly(1.3, 28, seed=8, sx=1.15), 0.06, "Biomass", loc=(-0.2, 0.1, 0.17), cls="neon")
    for x, y, r in ((1.9, -0.9, 0.5), (2.3, 0.8, 0.35), (-2.2, -0.4, 0.4)):
        m.extrude(blob_poly(r, 14, seed=int(x * 10)), 0.12, "SlimeGreen", loc=(x * 1.05, y * 1.05, 0.06), bevel=0.04)
    for x, y, r in ((0.6, -0.4, 0.32), (-0.7, 0.5, 0.22), (1.0, 0.5, 0.16)):
        m.sphere((x, y, 0.14 + r * 0.6), r, "SlimeMintLight", cls="glass", alpha=0.6, segs=12, rings=8, cut_below=0.16)
    for x, y in ((-1.4, -0.6), (0.2, -1.2)):
        m.sphere((x, y, 0.2), (0.22, 0.12, 0.03), "EyeWhite", segs=8, rings=4)
    m.meta["render"] = dict(view=(0.35, -1.0, 1.1))


@model("Decor_PathTile", CAT, "8x8 path tile with rounded stepping stones (tiles seamlessly)")
def path_tile(m):
    m.box((0, 0, 0.12), (8.0, 8.0, 0.24), "Path", bevel=0.06)
    rnd = random.Random(11)
    stones = [(-2.3, -2.4, 1.3), (1.0, -2.6, 1.15), (-0.6, -0.2, 1.4), (2.4, 0.4, 1.1), (-2.6, 1.8, 1.05),
              (0.6, 2.5, 1.3), (3.0, 2.9, 0.7), (-3.2, -0.3, 0.6), (3.2, -2.9, 0.55)]
    for i, (x, y, r) in enumerate(stones):
        col = "Stone" if i % 3 else "StoneDark"
        m.extrude(blob_poly(r, 16, seed=i, wob=0.1), 0.2, col, loc=(x, y, 0.3), rot=(0, 0, rnd.uniform(0, 90)),
                  bevel=0.07, bseg=2)
    for x, y in ((-1.3, 1.1), (1.9, -1.1), (-1.4, -3.4), (2.2, 1.8)):
        m.sphere((x, y, 0.24), (0.18, 0.15, 0.1), "StoneDark", segs=8, rings=5)
    m.meta["render"] = dict(view=(0.4, -1.0, 1.3))


@model("Decor_Cloud", CAT, "Puffy floating cloud for the sky (~16 wide, flat bottom at z=0)")
def cloud(m):
    puffs = [((0, 0, 2.0), 3.6), ((-3.6, 0.3, 1.4), 2.7), ((3.8, 0.2, 1.5), 2.8), ((-6.4, 0.2, 0.9), 1.8),
             ((6.6, 0.0, 0.9), 1.7), ((-1.5, -0.8, 3.6), 2.3), ((1.9, 0.6, 3.5), 2.4)]
    for i, (c, r) in enumerate(puffs):
        col = "Snow" if i % 3 else "EyeWhite"
        flatten(m.sphere(c, r, col, segs=16, rings=10), 0.0)
    m.sphere((0, 0, 0.35), (7.8, 2.6, 0.45), "Sky", segs=20, rings=6, cut_below=0.0)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.25))
