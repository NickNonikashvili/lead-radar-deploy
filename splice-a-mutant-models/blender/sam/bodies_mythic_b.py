"""
Mythic bodies, part B: Kitsune (spirit fox), Griffin (baby griffin), Kraken (little kraken).

Each body builder follows the BODY CONTRACT in mutant_base.py and returns a Ctx
that tells the traits where to sit. Picked up by models_mutants._load_extras().
"""
import math
from mathutils import Vector, Matrix

from .mutant_base import *  # noqa: F401,F403  (UP, FWD, SIDE, Ctx, surf, face_eye, ...)


def _frame(x_dir, z_dir):
    """Rotation whose local X points along x_dir and local Z (roughly) along z_dir."""
    X = Vector(x_dir).normalized()
    Y = Vector(z_dir).cross(X).normalized()
    Z = X.cross(Y).normalized()
    return Matrix((X, Y, Z)).transposed()


# ==========================================================================
# KITSUNE - white spirit fox sitting, pink markings, three fluffy tails
# ==========================================================================
def _fox_tail(m, base, fan, length=1.0):
    """Fluffy tail rising behind the body; fan = sideways lean in degrees."""
    R = Matrix.Rotation(math.radians(fan), 3, "Y")
    o = 1 if fan > 0 else -1 if fan < 0 else 0
    rel = [(0, 0, 0), (0, 0.55, 0.1), (0, 0.98, 0.55), (0.06 * o, 1.12, 1.22), (0.22 * o, 1.08, 1.86),
           (0.5 * o, 0.92, 2.22)]
    pts = catmull([Vector(base) + R @ (Vector(p) * length) for p in rel], 3)
    n = len(pts) - 1
    radii = []
    for i in range(n + 1):
        t = i / n
        r = 0.5 * math.sin(math.pi * t ** 1.15) ** 0.7 + 0.1 * (1 - t)
        radii.append(r * length)
    radii[-1] = 0.0
    split = int(n * 0.7)
    m.tube(pts[:split + 1], radii[:split + 1], "OffWhite", sides=12, caps=True)
    m.tube(pts[split:], radii[split:], "Pink", sides=12, caps=True)


def body_kitsune(m):
    body = m.lathe([(0, 0.03), (0.8, 0.03), (0.98, 0.15), (1.05, 0.45), (1.0, 0.85), (0.86, 1.25),
                    (0.64, 1.6), (0.4, 1.85), (0, 1.95)], "OffWhite", loc=(0, 0.25, 0),
                   scale=(1, 0.95, 1), segs=26)
    head = m.sphere((0, -0.15, 2.3), (1.0, 0.88, 0.86), "OffWhite", segs=28, rings=14)
    shell = [body, head]
    ctx = Ctx(bvh=m.bvh(shell), color="OffWhite", dark="Pink", light="Snow",
              head_c=Vector((0, -0.15, 2.3)), head_r=0.92, s=0.95, foot=(0, 0.45, 1.35, 1.65),
              waist_z=0.75, waist_c=(0, 0.25))
    # muzzle bump (snow white) - face features are placed on head + muzzle
    P, N = front_hit(ctx, 0, 2.0)
    muzzle = decal(m, ctx, P - N * 0.04, N, (0.4, 0.28), "Snow", flat=0.5, lift=0.0, segs=16)
    fctx = Ctx(ctx)
    fctx["bvh"] = m.bvh(shell + [muzzle])
    face_eye(m, fctx, -0.42, 2.4, 0.36)
    face_eye(m, fctx, 0.42, 2.4, 0.36)
    P, N = front_hit(fctx, 0, 2.12)
    m.sphere(P + N * 0.02, (0.11, 0.08, 0.075), "Pupil", rot=align(N), segs=12, rings=8)
    smile(m, fctx, 1.96, 0.14, 0.06, r=0.05, n=7)
    cheeks(m, fctx, 0.6, 2.06, 0.15)
    # forehead flame mark
    P, N = front_hit(ctx, 0, 2.86)
    decal(m, ctx, P, N, (0.075, 0.17), "HotPink", flat=0.3, lift=0.0, segs=12)
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * 0.19, 2.78)
        decal(m, ctx, P, N, (0.05, 0.11), "HotPink", flat=0.3, lift=0.0, segs=12)
    # cheek swooshes on the side of the face
    for sx in (-1, 1):
        for th0, th1 in ((80, 72), (96, 93)):
            pts = []
            for k in range(6):
                u = k / 5
                Q, NQ = head_anchor(ctx, lerp(th0, th1, u), sx * lerp(56, 84, u))
                pts.append(Q + NQ * 0.015)
            m.tube(pts, [0.06, 0.06, 0.055, 0.045, 0.03, 0.0], "HotPink", sides=6)
    # big pointy ears
    for sx in (-1, 1):
        base = Vector((sx * 0.5, -0.05, 2.88))
        R = align((sx * 0.36, 0.08, 1.0))
        m.lathe([(0.42, -0.3), (0.42, 0.08), (0.3, 0.52), (0.13, 0.92), (0, 1.08)], "OffWhite",
                loc=base, rot=R, scale=(1, 0.45, 1), segs=16)
        m.lathe([(0.27, -0.05), (0.26, 0.15), (0.18, 0.5), (0.06, 0.8), (0, 0.88)], "Pink",
                loc=base + R @ Vector((0, -0.12, 0.04)), rot=R, scale=(1, 0.3, 1), segs=14)
    # chest fluff
    P, N = front_hit(ctx, 0, 1.4)
    decal(m, ctx, P - N * 0.02, N, (0.48, 0.42), "Snow", flat=0.3, lift=0.0, segs=14)
    # front legs + paws
    for sx in (-1, 1):
        leg = catmull([(sx * 0.36, -0.42, 1.05), (sx * 0.38, -0.66, 0.55), (sx * 0.4, -0.74, 0.16)], 3)
        m.tube(leg, 0.19, "OffWhite", sides=12)
        m.sphere((sx * 0.4, -0.82, 0.13), (0.23, 0.28, 0.14), "OffWhite", segs=12, rings=6)
        for a in (-0.1, 0.0, 0.1):
            m.sphere((sx * 0.4 + a, -1.05, 0.12), 0.05, "Pink", segs=8, rings=4)
    # haunches + back feet
    for sx in (-1, 1):
        m.sphere((sx * 0.78, 0.3, 0.48), (0.42, 0.62, 0.45), "OffWhite", segs=16, rings=8)
        m.sphere((sx * 0.78, -0.32, 0.1), (0.24, 0.36, 0.11), "OffWhite", segs=12, rings=6)
    # three fanned fluffy tails
    with body_slot(m, "tail"):
        for fan, ln in ((-42, 1.0), (42, 1.0), (0, 1.2)):
            _fox_tail(m, (0, 0.95, 0.42), fan, ln)

    ctx.spine = [((0, 0.3, 1.0), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (40, 55, 70, 85)]
    ctx.back_l = ((0, 0.3, 1.0), (-0.85, 0.55, 0.45))
    ctx.back_r = ((0, 0.3, 1.0), (0.85, 0.55, 0.45))
    ctx.wings = ((0, 0.25, 1.45), (0, 1, 0.35))
    ctx.tail = ((0, 0.25, 0.5), (0.65, 1, -0.1))
    ctx.glow_spots = [((0, 0.25, 0.8), (-1, 0.2, 0.1)), ((0, 0.25, 0.8), (1, 0.2, 0.1)),
                      ((0, 0.25, 1.2), (-0.7, 0.6, 0.3)), ((0, 0.25, 1.2), (0.7, 0.6, 0.3))]
    ctx.horn_ang = (26, 32)
    ctx.eyes3 = [(22, 0), (30, -32), (30, 32)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (30, 0)
    return ctx


# ==========================================================================
# GRIFFIN - chubby baby griffin: feathery head + beak, lion body, folded wings
# ==========================================================================
def _baby_wing(m, root, sx):
    """Small feathered wing raised up and back from the shoulder (feathers fan in the wing plane)."""
    X = Vector((sx * 0.62, 0.6, 0.5))
    R = _frame(X, Vector((0.0, -sx, 0.15)))
    out = R @ Vector((0, 0, sx))           # wing face pointing front/out on both sides
    for i, (ang, L, w) in enumerate(((34, 0.88, 0.23), (14, 1.15, 0.26), (-6, 1.25, 0.26), (-26, 1.08, 0.23))):
        poly = leaf_poly(L, w, w * 0.8, 8)
        Rl = Matrix.Rotation(math.radians(ang), 3, "Z")
        poly = [tuple((Rl @ Vector((x, y, 0)))[:2]) for x, y in poly]
        m.extrude(poly, 0.07, "OffWhite", loc=root - out * 0.03 * i, rot=R)
    # covert feathers over the root
    m.sphere(root + R @ Vector((0.26, 0.04, 0)) + out * 0.08, (0.44, 0.3, 0.11), "GoldLight", rot=R,
             segs=14, rings=6)
    for x, y in ((0.58, 0.18), (0.6, -0.12)):
        m.sphere(root + R @ Vector((x, y, 0)) + out * 0.08, (0.24, 0.14, 0.08), "GoldLight", rot=R,
                 segs=10, rings=6)


def body_griffin(m):
    body = m.sphere((0, 0.4, 0.95), (0.95, 1.2, 0.8), "Tan", segs=28, rings=14)
    head = m.sphere((0, -0.5, 2.08), (0.95, 0.86, 0.86), "Cream", segs=28, rings=14)
    shell = [body, head]
    ctx = Ctx(bvh=m.bvh(shell), color="Tan", dark="Brown", light="Cream",
              head_c=Vector((0, -0.5, 2.08)), head_r=0.9, s=0.95, foot=(0, 0.35, 1.3, 1.75),
              waist_z=0.85, waist_c=(0, 0.45))
    # eyes + rounded beak
    face_eye(m, ctx, -0.44, 2.3, 0.35)
    face_eye(m, ctx, 0.44, 2.3, 0.35)
    P, N = front_hit(ctx, 0, 1.92)
    d = (FWD + Vector((0, 0, -0.42))).normalized()
    m.lathe([(0.27, -0.1), (0.27, 0.06), (0.22, 0.22), (0.12, 0.34), (0.03, 0.4), (0, 0.41)], "Gold",
            loc=P - N * 0.12, rot=align(d), scale=(1, 0.82, 1), segs=18)
    m.sphere(P + Vector((0, -0.05, -0.2)), (0.17, 0.12, 0.08), "GoldDark", segs=12, rings=6)
    P2, N2 = front_hit(ctx, 0, 2.03)
    m.sphere(P2 + d * 0.16 + Vector((-0.08, 0, 0.05)), (0.06, 0.04, 0.03), "GoldLight",
             rot=align(N2), segs=8, rings=4)
    cheeks(m, ctx, 0.66, 1.96, 0.16)
    # scalloped feather ruff where the head meets the body
    for a in range(180, 361, 20):
        dd = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), -0.9))
        Q, NQ = surf(ctx, ctx.head_c, dd)
        m.sphere(Q - NQ * 0.02 + Vector((0, 0, -0.06)), (0.27, 0.27, 0.12), "Cream", rot=align(NQ),
                 segs=10, rings=5)
    # ear tufts + crest
    for sx in (-1, 1):
        Q, NQ = head_anchor(ctx, 52, sx * 84)
        dd = (NQ + UP * 1.4 + Vector((0, 0.3, 0))).normalized()
        m.lathe([(0.2, -0.1), (0.18, 0.12), (0.1, 0.32), (0.03, 0.46), (0, 0.5)], "Cream",
                loc=Q - NQ * 0.04, rot=align(dd), scale=(1, 0.55, 1), segs=12)
    BACK = Vector((0, 1, 0))
    for ph, ln in ((150, 0.75), (180, 1.0), (210, 0.75)):
        Q, NQ = head_anchor(ctx, 42, ph)
        side = Vector((math.sin(math.radians(ph)), 0, 0))
        crest = catmull([Q - NQ * 0.08, Q + NQ * 0.2 * ln + BACK * 0.1 * ln,
                         Q + NQ * 0.3 * ln + BACK * 0.38 * ln + side * 0.1,
                         Q + NQ * 0.26 * ln + BACK * 0.68 * ln + UP * 0.12 * ln + side * 0.2], 3)
        k = len(crest) - 1
        m.tube(crest, [0.13 * (1 - 0.85 * (i / k) ** 1.2) for i in range(k + 1)], "GoldLight", sides=8)
    # folded wings on the body sides
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            Q, NQ = surf(ctx, (0, 0.25, 1.2), (sx, 0.0, 0.6))
            _baby_wing(m, Q - NQ * 0.05, sx)
    # paws
    for sx in (-1, 1):
        m.cyl((sx * 0.48, -0.32, 0.05), 0.22, 0.5, "Tan", r2=0.24, segs=12)
        m.sphere((sx * 0.48, -0.44, 0.12), (0.26, 0.32, 0.15), "Cream", segs=12, rings=6)
        m.sphere((sx * 0.72, 0.95, 0.55), (0.38, 0.55, 0.45), "Tan", segs=16, rings=8)
        m.sphere((sx * 0.66, 0.72, 0.12), (0.25, 0.32, 0.14), "Cream", segs=12, rings=6)
        for a in (-0.1, 0.0, 0.1):
            m.sphere((sx * 0.48 + a, -0.72, 0.11), 0.055, "Tan", segs=8, rings=4)
    # lion tail with a brown tuft
    with body_slot(m, "tail"):
        tail = catmull([(0, 1.45, 0.95), (0, 1.85, 1.0), (0, 2.08, 1.4), (0, 1.95, 1.85)], 4)
        m.tube(tail, [0.11 - 0.03 * i / (len(tail) - 1) for i in range(len(tail))], "Tan", sides=10)
        tip = tail[-1]
        m.sphere(tip + Vector((0, -0.02, 0.1)), (0.22, 0.2, 0.26), "Brown", segs=12, rings=8)
        for off in ((0.1, 0.05, 0.28), (-0.1, 0.06, 0.26), (0, -0.05, 0.36)):
            m.sphere(tip + Vector(off), 0.12, "Brown", segs=8, rings=5)
    # belly patch
    P, N = surf(ctx, (0, 0.4, 0.95), (0, -0.25, -1))
    decal(m, ctx, P, N, (0.55, 0.7), "Cream", flat=0.2, lift=0.0, segs=12)

    ctx.spine = [((0, 0.45, 0.9), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (25, 45, 65, 85)]
    ctx.back_l = ((0, 0.5, 0.9), (-0.4, 0.55, 0.85))
    ctx.back_r = ((0, 0.5, 0.9), (0.4, 0.55, 0.85))
    ctx.wings = ((0, 0.25, 1.1), (0, 0.3, 1))
    ctx.tail = ((0, 0.45, 0.85), (0.55, 1, 0.05))
    ctx.glow_spots = [((0, 0.45, 0.85), (-1, 0.5, -0.3)), ((0, 0.45, 0.85), (1, 0.5, -0.3)),
                      ((0, 0.45, 0.9), (-0.3, 0.8, 0.6)), ((0, 0.45, 0.9), (0.3, 0.8, 0.6))]
    ctx.horn_ang = (30, 40)
    ctx.eyes3 = [(18, 0), (28, -32), (28, 32)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (14, 180)
    ctx.unicorn_ang = (32, 0)
    return ctx


# ==========================================================================
# KRAKEN - round little kraken with curly tentacles and suction-cup dots
# ==========================================================================
def _tentacle(m, ang, length, cy):
    R = Vector((math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0))
    C = Vector((0, cy, 0))
    uv = [(0.72, 0.68), (1.12, 0.36), (1.45, 0.19), (1.74, 0.21), (1.92, 0.42), (1.88, 0.68),
          (1.7, 0.78), (1.58, 0.62)]
    uv = [(0.72 + (u - 0.72) * length, v) for u, v in uv]
    pts = catmull([C + R * u + UP * v for u, v in uv], 3)
    n = len(pts) - 1
    radii = [0.3 - 0.23 * (i / n) ** 0.85 for i in range(n + 1)]
    ob = m.tube(pts, radii, "Blue", sides=9)
    clamp_z(ob, 0.0)
    m.sphere(pts[-1], radii[-1] * 1.05, "Blue", segs=8, rings=6)
    # suction cups on the curled tip (outer side of the curl)
    for i in range(n // 2 + 1, n - 1, 2):
        t = (pts[i + 1] - pts[i - 1]).normalized()
        tu, tv = t.dot(R), t.z
        nrm = (R * tv - UP * tu).normalized()
        if nrm.z < -0.3:
            continue
        rr = radii[i] * 0.42
        m.sphere(pts[i] + nrm * radii[i] * 0.92, (rr, rr, rr * 0.4), "Sky", rot=align(nrm), segs=8, rings=3)


def body_kraken(m):
    mantle = m.lathe([(0, 0.45), (0.85, 0.45), (1.15, 0.6), (1.32, 0.95), (1.38, 1.45), (1.31, 2.0),
                      (1.1, 2.5), (0.78, 2.88), (0.4, 3.08), (0, 3.14)], "Blue", loc=(0, 0.1, 0), segs=28)
    shell = [mantle]
    ctx = Ctx(bvh=m.bvh(shell), color="Blue", dark="BlueDark", light="Sky",
              head_c=Vector((0, 0.1, 1.75)), head_r=1.2, s=1.05, foot=(0, 0.1, 1.85, 1.85),
              waist_z=0.85, waist_c=(0, 0.1))
    face_eye(m, ctx, -0.5, 1.6, 0.42)
    face_eye(m, ctx, 0.5, 1.6, 0.42)
    smile(m, ctx, 1.12, 0.26, 0.11, r=0.07)
    cheeks(m, ctx, 0.92, 1.18, 0.2)
    # glossy highlight + sky spots on the dome
    P, N = head_anchor(ctx, 38, -40)
    decal(m, ctx, P, N, (0.3, 0.15), "Sky", flat=0.25)
    for th, ph, r in ((24, 150, 0.24), (40, 215, 0.18), (50, 128, 0.16), (62, 70, 0.13), (62, -70, 0.12),
                      (70, 165, 0.15)):
        P, N = head_anchor(ctx, th, ph)
        decal(m, ctx, P, N, r, "Sky", flat=0.2, segs=12)
    # eight curly tentacles
    for k in range(8):
        ang = 22.5 + 45 * k
        front = math.sin(math.radians(ang)) < 0
        _tentacle(m, ang, 0.88 if front else 1.0, 0.1)

    ctx.spine = [((0, 0.1, 1.6), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (25, 45, 65, 85)]
    ctx.back_l = ((0, 0.1, 1.6), (-0.75, 0.65, 0.4))
    ctx.back_r = ((0, 0.1, 1.6), (0.75, 0.65, 0.4))
    ctx.wings = ((0, 0.1, 1.9), (0, 1, 0.25))
    ctx.tail = ((0, 0.1, 0.95), (0, 1, -0.05))
    ctx.glow_spots = [((0, 0.1, 1.4), (-1, 0.2, 0.1)), ((0, 0.1, 1.4), (1, 0.2, 0.1)),
                      ((0, 0.1, 2.2), (-0.5, 0.8, 0.4)), ((0, 0.1, 2.2), (0.5, 0.8, 0.4))]
    ctx.horn_ang = (34, 55)
    ctx.eyes3 = [(16, 0), (26, -34), (26, 34)]
    ctx.antenna_ang = (10, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (28, 0)
    return ctx


BODIES = dict(Kitsune=body_kitsune, Griffin=body_griffin, Kraken=body_kraken)
BODY_DESC = dict(
    Kitsune="Tier 10 body (shop 120M) - white spirit fox with pink markings and three fluffy tails",
    Griffin="Tier 9 body (shop 20M) - chubby baby griffin: feathery head, round beak, lion body, folded wings",
    Kraken="Tier 8 body (shop 3.3M) - round little kraken with eight curly tentacles",
)
