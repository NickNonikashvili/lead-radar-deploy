"""
Extra mutant bodies: Angel, Demon (a cute little devil) and Yeti.

Each builder follows the BODY CONTRACT in mutant_base.py and returns a Ctx, so
every trait and aura fits itself to these bodies automatically (see Kit_*).
"""
import math
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

from .mutant_base import *  # noqa: F401,F403  (UP, FWD, SIDE, Ctx, surf, front_hit, ...)
from .core import heart_poly, catmull


# --------------------------------------------------------------------------
# local helpers
# --------------------------------------------------------------------------
def _basis(x, y):
    """Rotation whose local X = x and local Y lies in the (x, y) plane."""
    x = Vector(x).normalized()
    z = x.cross(Vector(y)).normalized()
    y = z.cross(x).normalized()
    return Matrix((x, y, z)).transposed()


def _envelope_bvh(objs, offset):
    """Invisible ray-cast shell = the given meshes pushed out along their normals.
    Used for fluffy bodies so traits sit on top of the fur instead of inside it."""
    verts, polys = [], []
    for o in objs:
        me = o.data
        base = len(verts)
        verts.extend([v.co + v.normal * offset for v in me.vertices])
        polys.extend([[base + i for i in p.vertices] for p in me.polygons])
    return BVHTree.FromPolygons(verts, polys)


def _feather_wing(m, root, out, color, scale=1.0):
    """Small feathered wing: a fan of soft flattened feathers in the plane of
    `out` (pointing away from the body) and UP, plus a row of short coverts."""
    out = Vector(out).normalized()
    plane_n = out.cross(UP).normalized()
    front = plane_n if plane_n.y < 0 else -plane_n
    layers = (((80, 0.86, 0.19), (54, 0.94, 0.2), (28, 0.8, 0.19), (3, 0.58, 0.17)),
              ((66, 0.46, 0.2), (36, 0.46, 0.2), (8, 0.36, 0.18)))
    for li, feathers in enumerate(layers):
        for ang, L, w in feathers:
            a = math.radians(ang)
            d = (out * math.cos(a) + UP * math.sin(a)).normalized()
            L, w = L * scale, w * scale
            R = _basis(d, d.cross(plane_n))
            c = root + d * (L * 0.5) + front * (0.07 * scale * li)
            m.sphere(c, (L * 0.52, w, 0.07 * scale), color, rot=R, segs=12 if li else 14, rings=7)
    m.sphere(root, (0.24 * scale, 0.2 * scale, 0.24 * scale), color, rot=_basis(out, UP), segs=12, rings=7)


def _bat_nub_poly(s=1.0):
    pts = [(0.0, 0.25), (0.45, 0.42), (0.85, 0.62), (1.0, 0.5),
           (0.82, 0.05), (0.6, 0.2), (0.4, -0.12), (0.18, 0.02), (0.0, -0.2)]
    return [(x * s, y * s) for x, y in pts]


# ==========================================================================
# ANGEL - chubby cherub with golden curls, a floating halo and flank wings
# ==========================================================================
def body_angel(m):
    col, dark, light = "Cream", "GoldLight", "OffWhite"
    shell = []
    prof = [(0, 0.05), (0.92, 0.05), (1.14, 0.22), (1.22, 0.58), (1.15, 0.98), (0.92, 1.32),
            (0.55, 1.58), (0, 1.66)]
    shell.append(m.lathe(prof, col, segs=26))
    head_c = Vector((0, -0.04, 2.32))
    shell.append(m.sphere(head_c, (1.02, 0.96, 0.98), col, segs=26, rings=13))
    ctx = Ctx(bvh=m.bvh(shell), color=col, dark=dark, light=light,
              head_c=head_c, head_r=1.0, s=0.92, foot=(0, 0, 1.25, 1.22), waist_z=0.62,
              waist_c=(0, 0))
    # face
    face_eye(m, ctx, -0.4, 2.3, 0.36)
    face_eye(m, ctx, 0.4, 2.3, 0.36)
    smile(m, ctx, 1.95, 0.22, 0.1, r=0.065)
    cheeks(m, ctx, 0.68, 2.0, 0.19)
    # golden curls (cherub hair) on top + one soft-serve curl
    for th, ph, r in ((10, 180, 0.3), (24, 140, 0.26), (24, -140, 0.26), (34, 100, 0.24), (34, -100, 0.24),
                      (20, 60, 0.22), (20, -60, 0.22)):
        P, N = head_anchor(ctx, th, ph)
        m.sphere(P - N * 0.06, r, "GoldLight", segs=12, rings=7)
    top, _ = surf(ctx, head_c, UP)
    curl = catmull([top + Vector((0, 0.05, -0.05)), top + Vector((0.0, -0.05, 0.28)),
                    top + Vector((0.22, -0.12, 0.42)), top + Vector((0.34, -0.2, 0.3))], 5)
    k = len(curl) - 1
    m.tube(curl, [0.22 - 0.2 * i / k for i in range(k + 1)], "GoldLight", sides=12)
    # floating halo, tilted back a little so it reads from the front
    with body_slot(m, "halo"):
        Rh = Matrix.Rotation(math.radians(16), 3, "X")
        m.torus(top + Vector((0, 0.1, 0.5)), 0.46, 0.075, "Gold", rot=Rh, segs=28, rsegs=6, cls="neon")
    # tummy: a little gold heart
    P, N = front_hit(ctx, 0, 0.82)
    m.extrude(heart_poly(0.3), 0.08, "GoldLight", loc=P + N * 0.01, rot=_heart_rot(UP, N), bevel=0.025, bseg=1)
    # stubby arms + hands
    for sx in (-1, 1):
        P, N = surf(ctx, (0, 0, 1.05), (sx, -0.35, 0.2))
        hand = P + Vector((sx * 0.22, -0.28, -0.42))
        m.tube(catmull([P - N * 0.15, P + N * 0.12 + Vector((0, -0.05, -0.12)), hand], 3), 0.15, col, sides=10)
        m.sphere(hand, 0.17, col, segs=12, rings=8)
    # little feet
    for sx in (-1, 1):
        m.sphere((sx * 0.46, -0.52, 0.13), (0.27, 0.34, 0.16), col, segs=14, rings=8)
    # feathered flank wings (the back stays free for the Wings / AngelWings traits)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, 0.1, 1.12), (sx, 0.3, 0.22))
            _feather_wing(m, P - N * 0.1, (sx, 0.1, 0.0), "Snow", scale=1.3)

    ctx.spine = [((0, 0, 2.0), (0, 0.55, 0.85)), ((0, 0, 1.45), (0, 0.95, 0.3)), ((0, 0, 1.0), (0, 1, 0.05)),
                 ((0, 0, 0.7), (0, 1, -0.15))]
    ctx.back_l = ((0, 0, 0.85), (-0.55, 0.85, 0.35))
    ctx.back_r = ((0, 0, 0.85), (0.55, 0.85, 0.35))
    ctx.wings = ((0, 0, 1.4), (0, 1, 0.25))
    ctx.tail = ((0, 0, 0.5), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0, 0.7), (-1, -0.1, 0.0)), ((0, 0, 0.7), (1, -0.1, 0.0)),
                      ((0, 0, 2.3), (-0.75, 0.6, 0.2)), ((0, 0, 2.3), (0.75, 0.6, 0.2))]
    ctx.horn_ang = (42, 66)
    ctx.eyes3 = [(36, 0), (44, -34), (44, 34)]
    ctx.antenna_ang = (30, 0)
    ctx.hat_ang = (14, 180)
    ctx.unicorn_ang = (34, 0)
    return ctx


# ==========================================================================
# DEMON - a cute little devil: tiny horns, pointy ears, bat-wing nubs, heart tail
# ==========================================================================
def body_demon(m):
    col, dark, light = "Red", "RedDark", "Pink"
    shell = []
    prof = [(0, 0.05), (0.8, 0.05), (1.0, 0.2), (1.06, 0.52), (0.98, 0.9), (0.76, 1.22), (0.42, 1.42),
            (0, 1.48)]
    shell.append(m.lathe(prof, col, segs=26))
    head_c = Vector((0, -0.04, 2.15))
    shell.append(m.sphere(head_c, (1.1, 0.98, 0.95), col, segs=28, rings=14))
    ctx = Ctx(bvh=m.bvh(shell), color=col, dark=dark, light=light,
              head_c=head_c, head_r=1.0, s=0.88, foot=(0, 0.05, 1.12, 1.1), waist_z=0.55,
              waist_c=(0, 0))
    # face: big eyes, lopsided grin with one tiny fang
    face_eye(m, ctx, -0.42, 2.18, 0.37)
    face_eye(m, ctx, 0.42, 2.18, 0.37)
    pts = smile(m, ctx, 1.84, 0.28, 0.13, r=0.065, cx=0.04)
    p = pts[2]
    m.cone(p + Vector((0, -0.07, 0.04)), 0.08, 0.2, "EyeWhite", rot=(180, 0, 0), segs=8)
    cheeks(m, ctx, 0.74, 1.9, 0.18)
    # cheeky little eyebrows tilted up at the outer ends
    for sx in (-1, 1):
        a, _ = front_hit(ctx, sx * 0.24, 2.62)
        b, Nb = front_hit(ctx, sx * 0.58, 2.74)
        mid, _ = front_hit(ctx, sx * 0.41, 2.71)
        m.tube([a + Nb * 0.03, mid + Nb * 0.05, b + Nb * 0.03], [0.045, 0.055, 0.04], "VelvetDark", sides=8)
    # tiny stubby horns
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 24, sx * 36)
            d = (N + UP * 0.9 + SIDE * sx * 0.25).normalized()
            soft_spike(m, P - N * 0.06, d, 0.17, 0.42, "VelvetDark", segs=12)
    # pointy ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 82, sx * 92)
        d = (N + UP * 0.35).normalized()
        R = align(d)
        m.lathe([(0.2, -0.1), (0.19, 0.05), (0.12, 0.3), (0.04, 0.5), (0, 0.56)], col, loc=P - N * 0.06,
                rot=R, scale=(1, 0.5, 1), segs=12)
        m.lathe([(0.12, 0.0), (0.1, 0.12), (0.05, 0.32), (0, 0.4)], "Pink",
                loc=P - N * 0.02 + FWD * 0.05, rot=R, scale=(1, 0.32, 1), segs=10)
    # belly patch
    P, N = front_hit(ctx, 0, 0.72)
    decal(m, ctx, P - N * 0.03, N, (0.55, 0.46), "Pink", flat=0.25)
    # stubby arms, feet
    for sx in (-1, 1):
        P, N = surf(ctx, (0, 0, 0.95), (sx, -0.3, 0.2))
        hand = P + Vector((sx * 0.25, -0.22, -0.38))
        m.tube(catmull([P - N * 0.15, P + N * 0.12 + Vector((0, -0.05, -0.1)), hand], 3), 0.14, col, sides=10)
        m.sphere(hand, 0.16, col, segs=12, rings=8)
        m.sphere((sx * 0.42, -0.45, 0.12), (0.25, 0.32, 0.15), "RedDark", segs=14, rings=8)
    # bat-wing nubs on the shoulders
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, 0, 1.15), (sx * 0.65, 1.0, 0.3))
            poly = [(x * sx, y) for x, y in _bat_nub_poly(1.15)]
            R = Matrix.Rotation(math.radians(sx * 52), 3, "Z") @ Matrix.Rotation(math.radians(90), 3, "X")
            R = Matrix.Rotation(math.radians(-12), 3, "X") @ R
            m.extrude(poly, 0.1, "RedDark", loc=P - N * 0.04, rot=R, bevel=0.03)
    # thin tail with a heart tip, curling out to the right
    with body_slot(m, "tail"):
        tail = catmull([Vector((0.25, 0.7, 0.42)), Vector((0.45, 1.2, 0.3)), Vector((0.95, 1.45, 0.45)),
                        Vector((1.35, 1.2, 0.85)), Vector((1.42, 0.9, 1.25))], 4)
        m.tube(tail, 0.075, col, sides=8)
        tip = tail[-1]
        tdir = (tail[-1] - tail[-2]).normalized()
        face = Vector((0.55, -1.0, 0.0)).normalized()
        m.extrude(heart_poly(0.42), 0.12, "RedDark", loc=tip + tdir * 0.17, rot=_heart_rot(tdir, face),
                  bevel=0.035, bseg=1)

    ctx.spine = [((0, 0, 1.85), (0, 0.6, 0.8)), ((0, 0, 1.3), (0, 0.95, 0.25)), ((0, 0, 0.9), (0, 1, 0.05)),
                 ((0, 0, 0.6), (0, 1, -0.15))]
    ctx.back_l = ((0, 0, 0.8), (-0.6, 0.8, 0.3))
    ctx.back_r = ((0, 0, 0.8), (0.6, 0.8, 0.3))
    ctx.wings = ((0, 0, 1.6), (0, 1, 0.15))
    ctx.tail = ((0, 0, 0.45), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0, 0.65), (-1, -0.1, 0.0)), ((0, 0, 0.65), (1, -0.1, 0.0)),
                      ((0, 0, 2.2), (-0.7, 0.65, 0.25)), ((0, 0, 2.2), (0.7, 0.65, 0.25))]
    ctx.horn_ang = (44, 70)
    ctx.eyes3 = [(36, 0), (44, -40), (44, 40)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (16, 180)
    ctx.unicorn_ang = (30, 0)
    return ctx


def _heart_rot(up_dir, face):
    """Heart polygon (local XY, point at -Y) standing with its lobes along up_dir,
    its flat side facing `face`."""
    y = Vector(up_dir).normalized()
    z = (Vector(face) - y * Vector(face).dot(y)).normalized()
    x = y.cross(z).normalized()
    return Matrix((x, y, z)).transposed()


# ==========================================================================
# YETI - fluffy snow buddy made of fur puffs, with a big face patch and feet
# ==========================================================================
def body_yeti(m):
    col, dark, light = "IceBlue", "Blue", "Snow"
    prof = [(0, 0.08), (1.0, 0.08), (1.28, 0.32), (1.4, 0.85), (1.37, 1.45), (1.22, 2.05), (0.95, 2.55),
            (0.52, 2.86), (0, 2.95)]
    inner = m.lathe(prof, col, segs=24)
    head_c = Vector((0, 0, 1.95))
    ctx = Ctx(bvh=m.bvh([inner]), color=col, dark=dark, light=light,
              head_c=head_c, head_r=1.12, s=1.05, foot=(0, 0, 1.5, 1.45), waist_z=0.85,
              waist_c=(0, 0))
    # face patch + face (built on the inner shell)
    P, N = front_hit(ctx, 0, 1.92)
    patch = decal(m, ctx, P - N * 0.05, N, (0.92, 0.78), "Snow", flat=0.2, segs=24)
    ctx.bvh = m.bvh([inner, patch])  # face features sit on the patch
    face_eye(m, ctx, -0.38, 2.08, 0.35)
    face_eye(m, ctx, 0.38, 2.08, 0.35)
    P, N = front_hit(ctx, 0, 1.78)
    m.sphere(P + N * 0.02, (0.15, 0.1, 0.11), "Blue", segs=12, rings=8)
    pts = smile(m, ctx, 1.6, 0.26, 0.12, r=0.065)
    tq = pts[len(pts) // 2]
    m.sphere(tq + Vector((0.03, -0.02, -0.07)), (0.12, 0.06, 0.1), "Tongue", segs=10, rings=6)
    cheeks(m, ctx, 0.68, 1.7, 0.18)
    ctx.bvh = m.bvh([inner])
    # fur puffs all over (skip the face and the very bottom)
    core = Vector((0, 0, 1.45))
    n = 40
    golden = math.pi * (3 - math.sqrt(5))
    k = 0
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        rr = math.sqrt(max(0.0, 1 - z * z))
        a = golden * i
        d = Vector((math.cos(a) * rr, math.sin(a) * rr, z * 1.1))
        P, N = surf(ctx, core, d)
        if P.z < 0.4:
            continue
        if P.y < -0.35 and 1.15 < P.z < 2.75 and abs(P.x) < 1.02:
            continue
        r = (0.3, 0.36, 0.33, 0.28)[k % 4]
        k += 1
        m.sphere(P - N * 0.13, r * 1.06, col, segs=11, rings=7)
    # top tuft
    for x, y, z, r in ((0, 0.05, 2.98, 0.26), (-0.18, -0.1, 3.08, 0.17), (0.2, 0.08, 3.12, 0.15)):
        m.sphere((x, y, z), r, "Ice", segs=12, rings=7)
    # small hands poking out of the fur
    for sx in (-1, 1):
        P, N = surf(ctx, (0, 0, 1.05), (sx, -0.45, 0.0))
        m.sphere(P + N * 0.12 + Vector((0, 0, -0.08)), (0.25, 0.22, 0.3), "Ice", segs=12, rings=8)
        for j, o in enumerate((-0.12, 0.0, 0.12)):
            m.sphere(P + N * 0.18 + Vector((0, o * 0.8 - 0.05, -0.36)), 0.085, "Ice", segs=8, rings=5)
    # big round feet with toe pads
    for sx in (-1, 1):
        fc = Vector((sx * 0.66, -0.62, 0.2))
        m.sphere(fc, (0.5, 0.62, 0.23), "Ice", segs=16, rings=8)
        m.sphere(fc + Vector((0, -0.02, -0.02)), (0.24, 0.26, 0.2), "Sky", segs=12, rings=6)
        for o in (-0.24, 0.0, 0.24):
            m.sphere(fc + Vector((o, -0.5, 0.06)), (0.11, 0.1, 0.11), "Sky", segs=8, rings=5)

    # traits ride on the fur, not the inner shell
    ctx.bvh = _envelope_bvh([inner], 0.12)
    ctx.spine = [((0, 0, 1.6), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (35, 58, 82, 105)]
    ctx.back_l = ((0, 0, 1.2), (-0.75, 0.7, 0.45))
    ctx.back_r = ((0, 0, 1.2), (0.75, 0.7, 0.45))
    ctx.wings = ((0, 0, 1.85), (0, 1, 0.2))
    ctx.tail = ((0, 0, 0.55), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0, 1.0), (-1, 0.2, 0.1)), ((0, 0, 1.0), (1, 0.2, 0.1)),
                      ((0, 0, 1.6), (-0.6, 0.8, 0.3)), ((0, 0, 1.6), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (36, 58)
    ctx.eyes3 = [(28, 0), (36, -40), (36, 40)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (26, 0)
    return ctx


BODIES = dict(Angel=body_angel, Demon=body_demon, Yeti=body_yeti)
BODY_DESC = dict(
    Angel="EVENT body (limited-time event, pairs with the Demon) - chubby cream cherub with golden curls, a floating halo and feathered flank wings",
    Demon="EVENT body (limited-time event, pairs with the Angel) - cute little red devil with tiny horns, bat-wing nubs and a heart-tipped tail",
    Yeti="Tier 7 body (shop 550,000) - fluffy ice-blue snow buddy with a big white face patch and round feet",
)
