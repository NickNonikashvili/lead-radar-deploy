"""
Mutants: 7 bodies (6 shop bodies + the VIP-exclusive Axolotl), 13 trait parts
(10 core + 3 event traits), 5 aura effects, and one "kit" per body.

A KIT is the body with every trait and every aura already fitted to it, each
as its own named MeshPart:
    Body, Trait_Horns, Trait_Glow, Trait_Glow__Neon_Star, ..., Aura_Gold__Neon_Gold, ...
MutantFactory clones the kit for a mutant's body and deletes every Trait_* /
Aura_* part the mutant's DNA does not have. Tiny / Giant are scale traits
(Model:ScaleTo), so they have no mesh.

Traits are fitted procedurally: anchor points are found by ray-casting onto
each body's surface, so the same trait hugs a blob, a crab or a worm.
"""
import math
from mathutils import Vector, Matrix
from .core import (model, align, catmull, bezier, star_poly, circle_poly, heart_poly, lerp,
                   smoothstep)

from .elements import ELEMENTS, emblem
from .mutant_base import *  # noqa: F401,F403  (UP, FWD, SIDE, Ctx, surf, ...)

BODY_ORDER = ["Blob", "Slug", "Crab", "Frog", "Bat", "Worm", "Axolotl"]
TRAIT_ORDER = ["Horns", "ExtraEyes", "Tail", "Slime", "Glow", "Spikes", "Fungus", "Wings",
               "Crystal", "Void", "Pumpkin", "Frostbite", "Cosmic"]
# v0.2 auras in rank order (Config.Auras), then the two spares from the first GDD
AURA_ORDER = ["Gold", "Diamond", "Rainbow", "Shadow", "Cosmic", "Toxic", "Void"]



# ==========================================================================
# BODIES  - each returns a Ctx describing where traits go
# ==========================================================================
def body_blob(m):
    shell = []
    prof = [(0, 0.03), (1.2, 0.03), (1.5, 0.12), (1.64, 0.42), (1.62, 0.85), (1.5, 1.35),
            (1.27, 1.85), (0.95, 2.25), (0.57, 2.52), (0.22, 2.66), (0, 2.69)]
    shell.append(m.lathe(prof, "SlimeMint", segs=28))
    # soft-serve curl on top
    curl = catmull([(0, 0, 2.5), (0.05, 0, 2.82), (0.28, 0, 3.02), (0.48, 0, 2.95)], 5)
    m.tube(curl, [0.3, 0.24, 0.16, 0.08, 0.0][:1] + [0.3 - 0.3 * i / (len(curl) - 1) for i in range(1, len(curl))],
           "SlimeMint", sides=12)
    ctx = Ctx(bvh=m.bvh(shell), color="SlimeMint", dark="SlimeMintDark", light="SlimeMintLight",
              head_c=Vector((0, 0, 1.45)), head_r=1.3, s=1.0, foot=(0, 0, 1.64, 1.64), waist_z=0.62,
              waist_c=(0, 0))
    face_eye(m, ctx, -0.55, 1.6, 0.44)
    face_eye(m, ctx, 0.55, 1.6, 0.44)
    smile(m, ctx, 1.12, 0.3, 0.14, r=0.075)
    cheeks(m, ctx, 0.98, 1.18, 0.22)
    # glossy slime highlight + little drips at the base
    P, N = surf(ctx, ctx.head_c, (-0.55, -0.5, 0.8))
    decal(m, ctx, P, N, (0.34, 0.17), "SlimeMintLight", flat=0.25)
    for a in (205, 250, 300, 335):
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        P, N = surf(ctx, (0, 0, 0.75), d)
        m.sphere(P + N * 0.02 + Vector((0, 0, -0.08)), (0.16, 0.16, 0.3), "SlimeMintDark", segs=12, rings=8)
    ctx.spine = [((0, 0, 1.1), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (30, 50, 70, 90)]
    ctx.back_l = ((0, 0, 1.2), (-0.8, 0.75, 0.6))
    ctx.back_r = ((0, 0, 1.2), (0.8, 0.75, 0.6))
    ctx.wings = ((0, 0, 1.55), (0, 1, 0.3))
    ctx.tail = ((0, 0, 0.55), (0, 1, 0.0))
    ctx.glow_spots = [((0, 0, 0.9), (-1, 0.25, 0.1)), ((0, 0, 0.9), (1, 0.25, 0.1)),
                      ((0, 0, 1.2), (-0.8, 0.6, 0.2)), ((0, 0, 1.2), (0.8, 0.6, 0.2))]
    return ctx


def body_slug(m):
    shell = []
    path = catmull([(0, 2.35, 0.32), (0, 1.5, 0.48), (0, 0.45, 0.68), (0, -0.55, 0.95),
                    (0, -1.15, 1.5), (0, -1.25, 2.05), (0, -1.2, 2.32)], 4)
    n = len(path)
    radii = []
    for i in range(n):
        t = i / (n - 1)
        r = 0.2 + 0.85 * smoothstep(t / 0.55) if t < 0.55 else 1.05 - 0.15 * (t - 0.55) / 0.3
        if t > 0.85:
            r = (1.0 - 0.15) * math.sqrt(max(0.0, 1 - ((t - 0.85) / 0.15) ** 2)) * 1.0
        radii.append(r)
    radii[-1] = 0.0
    radii[0] = 0.0
    body = m.tube(path, radii, "Lilac", sides=24)
    clamp_z(body, 0.04)
    shell.append(body)
    ctx = Ctx(bvh=m.bvh(shell), color="Lilac", dark="LilacDark", light="LilacLight",
              head_c=Vector((0, -1.12, 1.55)), head_r=0.9, s=0.95, foot=(0, 0.45, 1.15, 2.4),
              waist_z=0.55, waist_c=(0, 0.3))
    # eye stalks
    for sx in (-1, 1):
        P, N = surf(ctx, ctx.head_c, head_dir(28, sx * 38))
        tip = P + N * 0.55 + UP * 0.45 + FWD * 0.05
        m.tube(catmull([P - N * 0.1, P + N * 0.35 + UP * 0.2, tip], 4), 0.14, "Lilac", sides=10)
        m.eye(tip + UP * 0.1, 0.36, look=(FWD + UP * 0.05 + SIDE * sx * 0.12).normalized())
    smile(m, ctx, 1.45, 0.28, 0.12, r=0.07)
    cheeks(m, ctx, 0.62, 1.55, 0.17)
    # back spots
    for core, d, r in (((0, 0.2, 0.6), (-0.4, 0.1, 1), 0.22), ((0, 1.1, 0.5), (0.4, 0.1, 1), 0.18),
                       ((0, 0.7, 0.6), (-0.7, 0, 0.7), 0.15), ((0, -0.3, 0.8), (0.6, -0.1, 0.8), 0.17)):
        P, N = surf(ctx, core, d)
        decal(m, ctx, P, N, r, "LilacDark", flat=0.2)
    ctx.spine = [((0, y, 0.55), (0, 0.15, 1)) for y in (-0.25, 0.35, 0.95, 1.5)]
    ctx.back_l = ((0, 0.6, 0.5), (-0.85, 0.1, 0.6))
    ctx.back_r = ((0, 0.6, 0.5), (0.85, 0.1, 0.6))
    ctx.wings = ((0, -0.35, 0.95), (0, 0.45, 1))
    ctx.tail = ((0, 2.0, 0.35), (0, 1, 0.25))
    ctx.glow_spots = [((0, 0.3, 0.6), (-1, 0, 0.3)), ((0, 0.3, 0.6), (1, 0, 0.3)),
                      ((0, 1.2, 0.45), (-1, 0, 0.3)), ((0, 1.2, 0.45), (1, 0, 0.3))]
    ctx.horn_ang = (40, 70)
    ctx.eyes3 = [(62, 0), (55, -28), (55, 28)]
    ctx.antenna_ang = (12, 0)
    ctx.hat_ang = (25, 180)
    return ctx


def body_crab(m):
    shell = [m.sphere((0, 0.1, 1.22), (1.58, 1.28, 0.98), "Coral", segs=28, rings=14)]
    belly = m.sphere((0, 0.05, 0.9), (1.36, 1.08, 0.55), "Peach", segs=24, rings=10)
    ctx = Ctx(bvh=m.bvh(shell), color="Coral", dark="CoralDark", light="Peach",
              head_c=Vector((0, 0.05, 1.25)), head_r=1.12, s=1.0, foot=(0, 0, 2.0, 1.6),
              waist_z=1.0, waist_c=(0, 0.1))
    # eye stalks
    for sx in (-1, 1):
        P, N = surf(ctx, ctx.head_c, head_dir(42, sx * 28))
        tip = P + UP * 0.55 + FWD * 0.08 + SIDE * sx * 0.1
        m.tube(catmull([P - N * 0.1, P + UP * 0.25, tip], 3), 0.13, "Coral", sides=10)
        m.eye(tip + UP * 0.12, 0.36, look=(FWD + UP * 0.08 + SIDE * sx * 0.1).normalized())
    smile(m, ctx, 1.08, 0.3, 0.13, r=0.07)
    cheeks(m, ctx, 0.78, 1.15, 0.19)
    # shell spots
    for d, r in (((-0.45, 0.1, 1), 0.24), ((0.5, 0.35, 1), 0.2), ((0.1, 0.8, 0.8), 0.18), ((-0.7, 0.6, 0.6), 0.15)):
        P, N = surf(ctx, ctx.head_c, d)
        decal(m, ctx, P, N, r, "Peach", flat=0.2)
    # claws
    for sx in (-1, 1):
        arm = catmull([(sx * 1.2, -0.35, 1.0), (sx * 1.85, -0.65, 1.15), (sx * 2.05, -1.2, 1.4)], 4)
        m.tube(arm, [0.22, 0.2, 0.18, 0.17, 0.16, 0.15, 0.15, 0.15, 0.15], "Coral", sides=12)
        base = Vector((sx * 2.05, -1.38, 1.5))
        m.sphere(base, (0.5, 0.46, 0.42), "Coral", segs=20, rings=12)
        m.sphere(base + Vector((sx * 0.05, -0.38, -0.12)), (0.34, 0.42, 0.24), "Coral",
                 rot=(-18, 0, 0), segs=18, rings=10)
        m.sphere(base + Vector((sx * 0.05, -0.35, 0.3)), (0.3, 0.42, 0.22), "CoralDark",
                 rot=(28, 0, 0), segs=18, rings=10)
    # legs
    for sx in (-1, 1):
        for y in (-0.15, 0.35, 0.85):
            leg = catmull([(sx * 1.15, y, 0.85), (sx * 1.75, y + 0.1, 0.75), (sx * 1.95, y + 0.2, 0.12)], 3)
            m.tube(leg, [0.15, 0.14, 0.13, 0.12, 0.11, 0.1, 0.1], "CoralDark", sides=10)
            m.sphere((sx * 1.97, y + 0.2, 0.1), 0.13, "CoralDark", segs=10, rings=6)
    ctx.spine = [((0, 0.1, 0.9), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (20, 42, 64, 86)]
    ctx.back_l = ((0, 0.1, 1.0), (-0.75, 0.65, 0.6))
    ctx.back_r = ((0, 0.1, 1.0), (0.75, 0.65, 0.6))
    ctx.wings = ((0, 0.1, 1.3), (0, 0.85, 0.55))
    ctx.tail = ((0, 0.1, 0.85), (0, 1, -0.05))
    ctx.glow_spots = [((0, 0.1, 1.1), (-1, 0.2, 0.15)), ((0, 0.1, 1.1), (1, 0.2, 0.15)),
                      ((0, 0.1, 1.1), (-0.6, 0.8, 0.2)), ((0, 0.1, 1.1), (0.6, 0.8, 0.2))]
    ctx.horn_ang = (40, 62)
    ctx.eyes3 = [(58, 0), (62, -50), (62, 50)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (14, 180)
    return ctx


def body_frog(m):
    shell = [m.sphere((0, 0.15, 1.22), (1.36, 1.2, 1.15), "Frog", segs=28, rings=14)]
    bumps = []
    for sx in (-1, 1):
        bumps.append(m.sphere((sx * 0.62, -0.35, 2.05), 0.52, "Frog", segs=20, rings=12))
    ctx = Ctx(bvh=m.bvh(shell), color="Frog", dark="FrogDark", light="FrogBelly",
              head_c=Vector((0, 0.0, 1.5)), head_r=1.1, s=1.0, foot=(0, 0.1, 1.7, 1.6),
              waist_z=0.85, waist_c=(0, 0.15))
    for sx in (-1, 1):
        m.eye((sx * 0.64, -0.62, 2.12), 0.4, look=(FWD + UP * 0.12 + SIDE * sx * 0.12).normalized())
    P, N = front_hit(ctx, 0, 0.78)
    decal(m, ctx, P - N * 0.05, N, (0.78, 0.52), "FrogBelly", flat=0.35)
    smile(m, ctx, 1.55, 0.72, 0.22, r=0.075)
    cheeks(m, ctx, 0.95, 1.5, 0.2)
    for d, r in (((-0.5, 0.6, 0.8), 0.22), ((0.55, 0.45, 0.85), 0.18), ((0.2, 0.9, 0.4), 0.2), ((-0.85, 0.3, 0.3), 0.15)):
        P, N = surf(ctx, (0, 0.15, 1.2), d)
        decal(m, ctx, P, N, r, "FrogDark", flat=0.2)
    # front legs + toes
    for sx in (-1, 1):
        leg = catmull([(sx * 0.68, -0.55, 0.85), (sx * 0.8, -0.9, 0.45), (sx * 0.85, -1.0, 0.14)], 3)
        m.tube(leg, 0.19, "Frog", sides=12)
        for a in (-35, 0, 35):
            d = Matrix.Rotation(math.radians(a), 3, "Z") @ Vector((0, -1, 0))
            m.sphere(Vector((sx * 0.85, -1.0, 0.1)) + d * 0.2, (0.13, 0.13, 0.09), "FrogDark", segs=10, rings=6)
    # haunches + back feet
    for sx in (-1, 1):
        m.sphere((sx * 1.05, 0.45, 0.6), (0.55, 0.82, 0.5), "Frog", segs=20, rings=12)
        m.sphere((sx * 1.18, -0.3, 0.1), (0.38, 0.55, 0.11), "FrogDark", segs=16, rings=8)
    ctx.spine = [((0, 0.15, 1.1), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (35, 55, 75, 95)]
    ctx.back_l = ((0, 0.15, 1.1), (-0.8, 0.75, 0.55))
    ctx.back_r = ((0, 0.15, 1.1), (0.8, 0.75, 0.55))
    ctx.wings = ((0, 0.15, 1.6), (0, 1, 0.4))
    ctx.tail = ((0, 0.15, 0.6), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0.15, 1.0), (-1, 0.3, 0.2)), ((0, 0.15, 1.0), (1, 0.3, 0.2)),
                      ((0, 0.15, 1.4), (-0.6, 0.8, 0.3)), ((0, 0.15, 1.4), (0.6, 0.8, 0.3))]
    ctx.horn_ang = (50, 95)
    ctx.eyes3 = [(30, 0), (40, -30), (40, 30)]
    ctx.antenna_ang = (8, 0)
    ctx.hat_ang = (20, 180)
    return ctx


def _bat_wing_poly():
    pts = [(0.0, 0.42), (0.55, 0.62), (1.15, 0.9), (1.55, 0.72)]
    # scalloped trailing edge back to the body
    sc = [(1.55, 0.72), (1.3, 0.05), (1.0, 0.28), (0.72, -0.18), (0.42, 0.05), (0.12, -0.35), (0.0, -0.3)]
    return pts + sc[1:]


def body_bat(m):
    shell = [m.sphere((0, 0, 1.55), (1.15, 1.05, 1.1), "Plum", segs=28, rings=14)]
    ctx = Ctx(bvh=m.bvh(shell), color="Plum", dark="PlumDark", light="PlumLight",
              head_c=Vector((0, 0, 1.6)), head_r=1.1, s=1.0, foot=(0, 0, 1.35, 1.25),
              waist_z=1.1, waist_c=(0, 0))
    P, N = front_hit(ctx, 0, 1.2)
    decal(m, ctx, P - N * 0.04, N, (0.72, 0.62), "PlumLight", flat=0.3)
    face_eye(m, ctx, -0.44, 1.78, 0.38)
    face_eye(m, ctx, 0.44, 1.78, 0.38)
    pts = smile(m, ctx, 1.4, 0.24, 0.1, r=0.06)
    for i in (2, len(pts) - 3):
        p = pts[i]
        m.cone(p + Vector((0, -0.02, 0.02)), 0.075, 0.2, "EyeWhite", rot=(180, 0, 0), segs=8)
    cheeks(m, ctx, 0.75, 1.45, 0.17)
    # ears
    for sx in (-1, 1):
        base = Vector((sx * 0.58, 0.05, 2.3))
        rot = Matrix.Rotation(math.radians(-sx * 24), 3, "Y")
        m.lathe([(0.48, -0.3), (0.46, 0.1), (0.32, 0.55), (0.12, 0.92), (0, 1.02)], "Plum", loc=base,
                rot=rot, scale=(1, 0.5, 1), segs=16)
        m.lathe([(0.3, -0.1), (0.28, 0.15), (0.18, 0.5), (0.05, 0.78), (0, 0.84)], "Pink",
                loc=base + rot @ Vector((0, -0.17, 0.02)), rot=rot, scale=(1, 0.3, 1), segs=14)
    # folded bat wings
    for sx in (-1, 1):
        poly = [(x * sx, y) for x, y in _bat_wing_poly()]
        R = Matrix.Rotation(math.radians(sx * 28), 3, "Z") @ Matrix.Rotation(math.radians(90), 3, "X")
        m.extrude(poly, 0.12, "PlumDark", loc=(sx * 0.9, 0.25, 1.55), rot=R, bevel=0.03)
    # feet
    for sx in (-1, 1):
        m.sphere((sx * 0.42, -0.25, 0.32), (0.24, 0.3, 0.3), "PlumDark", segs=14, rings=8)
    # head tuft
    for x, z, r in ((-0.12, 2.62, 0.16), (0.1, 2.66, 0.18), (0.0, 2.75, 0.13)):
        m.sphere((x, -0.15, z), r, "PlumLight", segs=12, rings=8)
    ctx.spine = [((0, 0, 1.5), (0, math.sin(math.radians(t)), math.cos(math.radians(t))))
                 for t in (50, 70, 90, 110)]
    ctx.back_l = ((0, 0, 1.5), (-0.6, 0.8, 0.45))
    ctx.back_r = ((0, 0, 1.5), (0.6, 0.8, 0.45))
    ctx.wings = ((0, 0, 1.75), (0, 1, 0.35))
    ctx.tail = ((0, 0, 0.95), (0, 1, -0.2))
    ctx.glow_spots = [((0, 0, 1.3), (-1, 0.1, -0.3)), ((0, 0, 1.3), (1, 0.1, -0.3)),
                      ((0, 0, 1.9), (-0.5, 0.85, 0.1)), ((0, 0, 1.9), (0.5, 0.85, 0.1))]
    ctx.horn_ang = (30, 62)
    ctx.eyes3 = [(48, 0), (52, -34), (52, 34)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (8, 180)
    return ctx


def body_worm(m):
    shell = []
    path = catmull([(0, 2.35, 0.3), (0, 1.55, 0.36), (0, 0.75, 0.45), (0, 0.05, 0.75),
                    (0, -0.32, 1.4), (0, -0.4, 2.1), (0, -0.35, 2.55)], 4)
    n = len(path)
    radii = [0.0] + [lerp(0.2, 0.62, smoothstep(i / (n - 1) / 0.75)) for i in range(1, n)]
    shell.append(m.tube(path, radii, "Worm", sides=20))
    shell.append(m.sphere((0, -0.38, 2.72), (1.0, 0.92, 0.92), "Worm", segs=28, rings=16))
    for o in shell:
        clamp_z(o, 0.03)
    ctx = Ctx(bvh=m.bvh(shell), color="Worm", dark="WormDark", light="WormLight",
              head_c=Vector((0, -0.38, 2.75)), head_r=0.96, s=0.95, foot=(0, 0.9, 1.15, 2.2),
              waist_z=1.45, waist_c=(0, -0.3))
    # rings around the body
    for i in (5, 9, 13, 17, 20):
        if i >= n - 1:
            continue
        t = (path[i + 1] - path[i - 1]).normalized()
        m.torus(path[i], radii[i] * 0.98, 0.075, "WormDark", rot=align(t), segs=24, rsegs=8)
    face_eye(m, ctx, -0.36, 2.92, 0.36)
    face_eye(m, ctx, 0.36, 2.92, 0.36)
    smile(m, ctx, 2.48, 0.26, 0.1, r=0.065)
    cheeks(m, ctx, 0.66, 2.55, 0.17)
    P, N = surf(ctx, ctx.head_c, (-0.5, -0.45, 0.75))
    decal(m, ctx, P, N, (0.26, 0.13), "WormLight", flat=0.25)
    ctx.spine = [((0, 0.05, 0.55), (0, 0.3, 1)), ((0, 0.7, 0.4), (0, 0.1, 1)),
                 ((0, 1.35, 0.35), (0, 0.05, 1)), ((0, 1.9, 0.3), (0, 0.05, 1))]
    ctx.back_l = ((0, 0.4, 0.5), (-1, 0.15, 0.7))
    ctx.back_r = ((0, 0.4, 0.5), (1, 0.15, 0.7))
    ctx.wings = ((0, -0.3, 1.7), (0, 1, 0.15))
    ctx.tail = ((0, 2.15, 0.3), (0, 1, 0.3))
    ctx.glow_spots = [((0, 0.6, 0.45), (-1, 0, 0.4)), ((0, 0.6, 0.45), (1, 0, 0.4)),
                      ((0, -0.2, 1.1), (-1, 0.3, 0.2)), ((0, -0.2, 1.1), (1, 0.3, 0.2))]
    ctx.horn_ang = (45, 72)
    ctx.eyes3 = [(42, 0), (48, -36), (48, 36)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (16, 180)
    return ctx


def body_axolotl(m):
    shell = [m.sphere((0, -0.5, 1.45), (1.22, 1.0, 0.92), "Axo", segs=28, rings=14),
             m.sphere((0, 0.65, 0.82), (0.86, 1.15, 0.7), "Axo", segs=22, rings=12)]
    ctx = Ctx(bvh=m.bvh(shell), color="Axo", dark="AxoDark", light="WormLight",
              head_c=Vector((0, -0.5, 1.5)), head_r=1.0, s=0.95, foot=(0, 0.3, 1.45, 2.0),
              waist_z=0.85, waist_c=(0, 0.5))
    P, N = surf(ctx, (0, 0.6, 0.8), (0, -0.1, -1))
    face_eye(m, ctx, -0.5, 1.62, 0.32, spread=0.45)
    face_eye(m, ctx, 0.5, 1.62, 0.32, spread=0.45)
    smile(m, ctx, 1.22, 0.55, 0.16, r=0.07)
    cheeks(m, ctx, 0.82, 1.25, 0.18)
    # gills - three feathery fronds per side
    for sx in (-1, 1):
        root = Vector((sx * 0.95, -0.35, 1.75))
        for tip, ln in (((sx * 1.55, -0.25, 2.75), 1.0), ((sx * 1.95, -0.3, 2.2), 0.95), ((sx * 1.9, -0.35, 1.55), 0.85)):
            tip = Vector(tip)
            mid = root.lerp(tip, 0.5) + Vector((0, 0, 0.15))
            pts = catmull([root, mid, tip], 4)
            m.tube(pts, [0.15 - 0.07 * i / (len(pts) - 1) for i in range(len(pts))], "Gill", sides=10)
            m.sphere(tip, 0.13, "Gill", segs=12, rings=8)
            for k in (0.4, 0.7):
                p = root.lerp(tip, k) + Vector((0, 0, 0.1))
                d = (tip - root).normalized()
                side = d.cross(FWD).normalized()
                for s in (-1, 1):
                    m.sphere(p + side * s * 0.13, (0.1, 0.1, 0.16), "Gill", rot=align(side * s + d * 0.6),
                             segs=10, rings=6)
    # tail fin
    fin = [(0.0, 0.25), (0.6, 0.4), (1.3, 0.55), (1.8, 0.45), (2.0, 0.15), (1.7, -0.1), (1.0, -0.25), (0.0, -0.2)]
    R = Matrix.Rotation(math.radians(90), 3, "Z") @ Matrix.Rotation(math.radians(90), 3, "X")
    m.extrude(fin, 0.22, "Axo", loc=(0, 1.35, 0.85), rot=R, bevel=0.06, bseg=2)
    m.tube(catmull([(0, 1.3, 1.25), (0, 2.1, 1.38), (0, 3.15, 1.15)], 4),
           [0.08, 0.1, 0.11, 0.1, 0.09, 0.07, 0.05, 0.03, 0.0], "AxoDark", sides=8)
    # stubby legs
    for sx in (-1, 1):
        for y in (-0.05, 1.05):
            m.cyl((sx * 0.72, y, 0.0), 0.2, 0.5, "Axo", r2=0.24, segs=12, bevel=0.08)
            for a in (-30, 0, 30):
                d = Matrix.Rotation(math.radians(a + sx * 20), 3, "Z") @ Vector((sx * 0.4, -1, 0)).normalized()
                m.sphere(Vector((sx * 0.72, y, 0.07)) + d * 0.2, 0.08, "AxoDark", segs=8, rings=6)
    # belly
    P, N = surf(ctx, (0, 0.5, 0.8), (0, -0.2, -1))
    ctx.spine = [((0, -0.4, 1.4), (0, 0.6, 1)), ((0, 0.3, 0.8), (0, 0.2, 1)), ((0, 0.75, 0.8), (0, 0.1, 1)),
                 ((0, 1.2, 0.8), (0, 0.2, 1))]
    ctx.back_l = ((0, 0.6, 0.8), (-0.85, 0.1, 0.65))
    ctx.back_r = ((0, 0.6, 0.8), (0.85, 0.1, 0.65))
    ctx.wings = ((0, 0.25, 0.9), (0, 0.25, 1))
    ctx.tail = ((0, 2.0, 1.1), (0, 1, 0.5))
    ctx.glow_spots = [((0, 0.6, 0.8), (-1, 0.2, 0.2)), ((0, 0.6, 0.8), (1, 0.2, 0.2)),
                      ((0, -0.5, 1.5), (-0.4, 0.2, 1)), ((0, -0.5, 1.5), (0.4, 0.2, 1))]
    ctx.horn_ang = (28, 42)
    ctx.eyes3 = [(30, 0), (40, -24), (40, 24)]
    ctx.antenna_ang = (8, 0)
    ctx.hat_ang = (28, 180)
    ctx.cosmic_side = -1
    return ctx


BODIES = dict(Blob=body_blob, Slug=body_slug, Crab=body_crab, Frog=body_frog, Bat=body_bat,
              Worm=body_worm, Axolotl=body_axolotl)
BODY_DESC = dict(
    Blob="v0.2 body 1 (power 1) - mint gumdrop slime",
    Slug="v0.2 body 2 (power 2.5) - lilac slug with eye stalks",
    Crab="v0.2 body 3 (power 6) - coral crab with big mitten claws",
    Frog="v0.2 body 4 (power 15) - chubby green frog",
    Bat="v0.2 body 5 (power 40) - round plum bat with tiny fangs",
    Worm="v0.2 body 6 (power 100) - pink banded worm rising up",
    Axolotl="VIP Lab exclusive body - pink axolotl with feathery gills",
)


# ==========================================================================
# TRAITS - each fits itself to the body described by ctx
# ==========================================================================
def trait_horns(m, ctx):
    S = ctx.head_r
    th, ph = ctx.horn_ang or (48, 72)
    for sx in (-1, 1):
        P, N = head_anchor(ctx, th, sx * ph)
        out = Vector((sx, 0, 0))
        pts = catmull([P - N * 0.12 * S, P + N * 0.3 * S, P + N * 0.5 * S + out * 0.2 * S + UP * 0.25 * S,
                       P + N * 0.48 * S + out * 0.42 * S + UP * 0.62 * S], 5)
        k = len(pts) - 1
        m.tube(pts, [0.24 * S * (1 - 0.82 * (i / k) ** 1.1) for i in range(k + 1)], "Cream", sides=14)
        m.sphere(pts[-1], 0.045 * S, "Cream", segs=8, rings=6)
        for i in (2, 5):
            t = (pts[i + 1] - pts[i - 1]).normalized()
            r = 0.24 * S * (1 - 0.82 * (i / k) ** 1.1)
            m.torus(pts[i], r * 0.98, 0.04 * S, "Tan", rot=align(t), segs=16, rsegs=6)


def trait_extra_eyes(m, ctx):
    S = ctx.head_r
    for i, (th, ph) in enumerate(ctx.eyes3 or [(44, 0), (50, -38), (50, 38)]):
        P, N = head_anchor(ctx, th, ph)
        r = (0.2 if i == 0 else 0.17) * S
        tip = P + N * (0.32 * S) + UP * 0.12 * S
        m.tube(catmull([P - N * 0.1 * S, P + N * 0.18 * S, tip], 3), 0.075 * S, ctx.color, sides=10)
        look = (FWD * 0.75 + N * 0.25 + UP * 0.1).normalized()
        m.eye(tip + N * r * 0.6, r, look=look)


def trait_tail(m, ctx):
    S = ctx.s
    core, d = ctx.tail
    P, N = surf(ctx, core, d)
    back = Vector((N.x * 0.3, max(N.y, 0.4), 0)).normalized()
    pts = catmull([P - back * 0.15 * S, P + back * 0.55 * S + UP * 0.05 * S, P + back * 1.0 * S + UP * 0.45 * S,
                   P + back * 0.85 * S + UP * 0.95 * S, P + back * 0.5 * S + UP * 0.85 * S], 5)
    k = len(pts) - 1
    m.tube(pts, [0.22 * S * (1 - 0.45 * i / k) for i in range(k + 1)], ctx.color, sides=12)
    m.sphere(pts[-1] + Vector((0, -0.05, 0.05)) * S, 0.23 * S, ctx.dark, segs=16, rings=10)


def trait_slime(m, ctx):
    cx, cy, rx, ry = ctx.foot
    blobs = [(0, 0, 1.18, 1.18)] + [(math.cos(a) * 1.0, math.sin(a) * 1.0, 0.42, 0.42)
                                    for a in [math.radians(x) for x in (20, 95, 160, 230, 300)]]
    for bx, by, sx, sy in blobs:
        m.sphere((cx + bx * rx, cy + by * ry, 0.0), (sx * rx * 1.0, sy * ry * 1.0, 0.16), "SlimeGreen",
                 segs=24, rings=8, cut_below=0.0)
    # short drips hugging the body
    for a, ln in ((215, 0.42), (262, 0.55), (318, 0.38), (40, 0.45), (140, 0.5)):
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0.55))
        P, N = surf(ctx, (cx, cy, ctx.waist_z + 0.35), d)
        if P.z < 0.5:
            continue
        pts = []
        for k in range(5):
            Q, NQ = surf(ctx, (cx, cy, P.z - ln * k / 4), Vector((d.x, d.y, 0.0)))
            pts.append(Q + NQ * 0.04)
        m.tube(pts, [0.09, 0.1, 0.11, 0.12, 0.13], "SlimeGreen", sides=10)
        m.sphere(pts[0], 0.09, "SlimeGreen", segs=10, rings=6)
        m.sphere(pts[-1] + Vector((0, 0, -0.06)), (0.16, 0.16, 0.2), "SlimeGreen", segs=12, rings=8)
    for i, a in enumerate((40, 140, 260)):
        r = (0.18, 0.12, 0.15)[i]
        m.sphere((cx + math.cos(math.radians(a)) * rx * 1.15, cy + math.sin(math.radians(a)) * ry * 1.15, 0.15 + r * 0.6),
                 r, "Bubble", cls="glass", alpha=0.45, segs=12, rings=8)


def trait_glow(m, ctx):
    S = ctx.head_r
    th, ph = ctx.antenna_ang or (22, 0)
    P, N = head_anchor(ctx, th, ph)
    pts = catmull([P - N * 0.1 * S, P + N * 0.35 * S, P + UP * 0.78 * S + FWD * 0.3 * S,
                   P + UP * 0.72 * S + FWD * 0.68 * S], 5)
    m.tube(pts, [0.075 * S] * (len(pts) - 1) + [0.06 * S], ctx.dark, sides=10)
    bulb = pts[-1] + Vector((0, -0.05, -0.18)) * S
    m.sphere(bulb, 0.2 * S, "Star", cls="neon", segs=16, rings=10)
    m.cyl(pts[-1] + Vector((0, 0, -0.08)) * S, 0.1 * S, 0.1 * S, ctx.dark, rot=(180, 0, 0), segs=12)
    # glowing freckles on the body
    for core, d in ctx.glow_spots or []:
        P, N = surf(ctx, core, d)
        decal(m, ctx, P, N, 0.14 * ctx.s, "Star", flat=0.3, cls="neon", segs=12)
        t1, t2 = tangent_frame(N)
        P2, N2 = surf(ctx, core, Vector(d).normalized() + t1 * 0.28 + t2 * 0.12)
        decal(m, ctx, P2, N2, 0.09 * ctx.s, "Star", flat=0.3, cls="neon", segs=10)


def trait_spikes(m, ctx):
    S = ctx.s
    n = len(ctx.spine)
    for i, (core, d) in enumerate(ctx.spine):
        P, N = surf(ctx, core, d)
        f = 1.0 - 0.18 * i
        soft_spike(m, P - N * 0.06, (N + UP * 0.35).normalized(), 0.24 * S * f, 0.62 * S * f, "Yellow")


def _mushroom(m, base, d, s):
    R = align(d)
    stem_h = 0.45 * s
    m.lathe([(0.15 * s, -0.08 * s), (0.17 * s, 0.0), (0.13 * s, stem_h * 0.7), (0.15 * s, stem_h)], "Cream",
            loc=base, rot=R, segs=12)
    top = base + R @ Vector((0, 0, stem_h * 0.92))
    m.lathe([(0.0, -0.02 * s), (0.36 * s, 0.0), (0.42 * s, 0.08 * s), (0.38 * s, 0.2 * s), (0.25 * s, 0.33 * s),
             (0.0, 0.38 * s)], "MushroomRed", loc=top, rot=R, segs=18)
    for a, rr in ((30, 0.22), (150, 0.24), (260, 0.2), (0, 0.0)):
        if rr == 0:
            p = top + R @ Vector((0, 0, 0.375 * s))
            n = R @ Vector((0, 0, 1))
        else:
            ang = math.radians(a)
            loc = Vector((math.cos(ang) * rr * s, math.sin(ang) * rr * s, 0.3 * s))
            p = top + R @ loc
            n = (R @ Vector((math.cos(ang) * 0.6, math.sin(ang) * 0.6, 1))).normalized()
        m.sphere(p, (0.075 * s, 0.075 * s, 0.025 * s), "EyeWhite", rot=align(n), segs=10, rings=6)


def trait_fungus(m, ctx):
    S = ctx.s
    core, d = ctx.back_l
    P, N = surf(ctx, core, d)
    t1, t2 = tangent_frame(N)
    for off, s, tilt in (((0, 0), 1.0, (0, 0)), ((0.42, 0.18), 0.72, (0.35, 0.1)), ((-0.3, 0.32), 0.55, (-0.3, 0.2))):
        Q, NQ = surf(ctx, core, (Vector(d).normalized() + t1 * off[0] + t2 * off[1]).normalized())
        dd = (NQ + UP * 0.6 + t1 * tilt[0] + t2 * tilt[1]).normalized()
        _mushroom(m, Q - NQ * 0.05, dd, s * S * 1.05)



def trait_wings(m, ctx):
    S = ctx.s
    core, d = ctx.wings
    P, N = surf(ctx, core, d)
    for sx in (-1, 1):
        root = P + Vector((sx * 0.18 * S, 0, 0)) + N * 0.05
        for ang, L, wu, wd in ((38, 1.55, 0.5, 0.32), (-22, 1.0, 0.3, 0.22)):
            poly = leaf_poly(L * S, wu * S, wd * S)
            Rl = Matrix.Rotation(math.radians(ang), 3, "Z")
            poly = [tuple((Rl @ Vector((x, y, 0)))[:2]) for x, y in poly]
            if sx < 0:
                poly = [(-x, y) for x, y in poly]
            R = Matrix.Rotation(math.radians(sx * 22), 3, "Z") @ Matrix.Rotation(math.radians(90), 3, "X")
            R = Matrix.Rotation(math.radians(-14), 3, "X") @ R
            m.extrude(poly, 0.07 * S, "Sky", loc=root, rot=R, cls="glass", alpha=0.5)
            outline = [root + R @ Vector((x, y, 0)) for x, y in poly] + [root + R @ Vector((poly[0][0], poly[0][1], 0))]
            m.tube(outline, 0.065 * S, "EyeWhite", sides=8, caps=True)
        m.sphere(root, 0.16 * S, "EyeWhite", segs=12, rings=8)


def trait_crystal(m, ctx):
    S = ctx.s
    core, d = ctx.back_r
    P, N = surf(ctx, core, d)
    t1, t2 = tangent_frame(N)
    spec = [((0, 0), 0.24, 1.0, "Crystal", (0, 0)), ((0.3, 0.1), 0.17, 0.7, "CrystalPink", (0.45, 0.1)),
            ((-0.25, 0.2), 0.15, 0.62, "Crystal", (-0.45, 0.15)), ((0.05, -0.3), 0.13, 0.5, "CrystalPink", (0.1, -0.5)),
            ((-0.1, 0.38), 0.11, 0.42, "Crystal", (-0.2, 0.5))]
    for off, r, h, col, tilt in spec:
        Q, NQ = surf(ctx, core, (Vector(d).normalized() + t1 * off[0] + t2 * off[1]).normalized())
        dd = (NQ + UP * 0.5 + t1 * tilt[0] + t2 * tilt[1]).normalized()
        m.crystal(Q - NQ * 0.08, r * S, h * S, col, rot=align(dd, roll=17))


def trait_void(m, ctx):
    S = ctx.head_r
    top, N = surf(ctx, ctx.head_c, UP)
    c = top + UP * 0.62 * S + FWD * 0.05
    R = Matrix.Rotation(math.radians(-12), 3, "X")
    m.torus(c, 0.6 * S, 0.1 * S, "VoidPurple", rot=R, segs=32, rsegs=10)
    m.torus(c + UP * 0.005, 0.6 * S, 0.055 * S, "Magenta", rot=R, scale=(1, 1, 1.35), segs=32, rsegs=8, cls="neon")
    for i in range(5):
        a = math.radians(i * 72 + 15)
        radial = R @ Vector((math.cos(a), math.sin(a), 0))
        p = c + radial * 0.6 * S + UP * 0.06 * S
        m.crystal(p, 0.075 * S, 0.24 * S, "Violet", rot=align(radial * 0.7 + UP), sides=4, tip=0.5)
    for a, z in ((40, -0.35), (200, -0.1)):
        a = math.radians(a)
        p = c + Vector((math.cos(a) * 0.95 * S, math.sin(a) * 0.95 * S, z * S))
        m.sphere(p, 0.13 * S, "VoidBlack", segs=12, rings=8)
        m.sphere(p + Vector((0, -0.06, 0.03)) * S, 0.06 * S, "Magenta", cls="neon", segs=8, rings=6)


def trait_pumpkin(m, ctx):
    S = ctx.head_r
    th, ph = ctx.hat_ang or (14, 180)
    P, N = head_anchor(ctx, th, ph)
    d = (N + UP * 1.5).normalized()
    R = align(d, roll=10)
    s = 0.5 * S
    c = P + d * s * 0.55
    for i in range(8):
        a = math.radians(i * 45)
        loc = c + R @ Vector((math.cos(a) * 0.42 * s, math.sin(a) * 0.42 * s, 0))
        m.sphere(loc, (0.55 * s, 0.55 * s, 0.68 * s), "Pumpkin" if i % 2 == 0 else "PumpkinDark",
                 rot=R @ Matrix.Rotation(a, 3, "Z"), segs=16, rings=10)
    m.sphere(c, (0.62 * s, 0.62 * s, 0.7 * s), "Pumpkin", rot=R, segs=16, rings=10)
    stem_base = c + R @ Vector((0, 0, 0.6 * s))
    m.tube(catmull([stem_base, stem_base + R @ Vector((0.05, 0, 0.35)) * s,
                    stem_base + R @ Vector((0.25, 0, 0.55)) * s], 3),
           [0.16 * s, 0.14 * s, 0.12 * s, 0.11 * s, 0.1 * s, 0.09 * s, 0.08 * s], "Stem", sides=8)
    leaf = leaf_poly(0.75 * s, 0.3 * s, 0.3 * s, 10)
    m.extrude(leaf, 0.06 * s, "Leaf", loc=stem_base + R @ Vector((-0.05, 0, 0.1)) * s,
              rot=R @ Matrix.Rotation(math.radians(160), 3, "Z") @ Matrix.Rotation(math.radians(-25), 3, "Y"))
    vine = [stem_base + R @ Vector((0.1 + 0.25 * math.cos(t), 0.25 * math.sin(t), 0.15 + 0.05 * t)) * s
            for t in [i * 0.6 for i in range(9)]]
    m.tube(vine, 0.035 * s * 2, "Leaf", sides=6)


def trait_frostbite(m, ctx):
    S = ctx.s
    cx, cy = ctx.waist_c
    z = ctx.waist_z
    ring = []
    for i in range(28):
        a = 2 * math.pi * i / 28
        P, N = surf(ctx, (cx, cy, z), (math.cos(a), math.sin(a), 0.0))
        ring.append(P + N * 0.06)
    pts = catmull(ring + [ring[0], ring[1]], 2)[: 2 * 28 + 1]
    m.tube(pts, 0.17 * S, "Snow", sides=10, caps=False)
    for i in range(0, 28, 2):
        p = ring[i]
        m.sphere(p + Vector((0, 0, 0.08)), 0.15 * S if i % 4 else 0.19 * S, "Snow", segs=10, rings=6)
    for i in range(1, 28, 3):
        p = ring[i]
        ln = (0.42 if i % 2 else 0.3) * S
        m.cone(p + Vector((0, 0, -0.05)), 0.1 * S, ln, "IceBlue", rot=(180, 0, 0), segs=6)
    # snowflake sparkles
    for i in (4, 13, 22):
        p = ring[i]
        n = (p - Vector((cx, cy, z))).normalized()
        m.star(p + n * 0.22 + Vector((0, 0, 0.35)) * S, 0.17 * S, 0.05 * S, "Ice", r_in=0.06 * S, n=6,
               rot=look_rot_face(n))



def trait_cosmic(m, ctx):
    S = ctx.head_r
    side = ctx.cosmic_side or 1
    c = ctx.head_c + Vector((side * 1.25 * S, 0.15 * S, 0.95 * S))
    m.sphere(c, 0.26 * S, "Purple", segs=18, rings=12)
    m.sphere(c + Vector((-0.08, -0.12, 0.1)) * S, (0.09 * S, 0.09 * S, 0.04 * S), "Violet",
             rot=align((-0.4, -0.6, 0.6)), segs=10, rings=6)
    m.torus(c, 0.42 * S, 0.05 * S, "Star", rot=(70, 18, 0), scale=(1, 1, 0.5), segs=28, rsegs=6)
    for off, r in (((-side * 2.1, -0.2, 0.55), 0.17), ((-side * 0.6, -0.3, 1.25), 0.14), ((side * 0.4, 0.2, 1.5), 0.11)):
        p = ctx.head_c + Vector(off) * S
        m.star(p, r * S, r * S * 0.5, "Star", rot=(90, 0, 15), cls="neon")


TRAITS = dict(Horns=trait_horns, ExtraEyes=trait_extra_eyes, Tail=trait_tail, Slime=trait_slime,
              Glow=trait_glow, Spikes=trait_spikes, Fungus=trait_fungus, Wings=trait_wings,
              Crystal=trait_crystal, Void=trait_void, Pumpkin=trait_pumpkin, Frostbite=trait_frostbite,
              Cosmic=trait_cosmic)
TRAIT_DESC = dict(
    Horns="common +15% - ivory horns", ExtraEyes="common +20% - three extra eyes on stalks",
    Tail="common +22% - curly tail with a tuft", Slime="common +25% - slime puddle, drips and bubbles",
    Glow="uncommon +30% - glowing angler lure and glowing freckles (Neon)",
    Spikes="uncommon +35% - soft yellow back spikes", Fungus="uncommon +40% - three red mushrooms",
    Wings="rare +45% - fairy wings (Glass membrane)", Crystal="rare +60% - crystal cluster",
    Void="legendary +120% - floating void halo with shards",
    Pumpkin="EVENT - pumpkin hat", Frostbite="EVENT - snowy icicle ring",
    Cosmic="EVENT - orbiting mini planet and stars",
)


# Where each trait sits and how rare it is. Two traits in the same SLOT would
# overlap, so a mutant only SHOWS the highest-ranked one per slot (rarity, then
# bonus); every trait still counts for income. Bonus = suggested income bonus.
RARITY_RANK = dict(common=1, uncommon=2, rare=3, epic=4, legendary=5, event=6)
TRAIT_INFO = dict(  # name: (slot, rarity, bonus %)
    Horns=("horns", "common", 15), ExtraEyes=("eyes", "common", 20), Tail=("tail", "common", 22),
    Slime=("ground", "common", 25), Glow=("forehead", "uncommon", 30), Spikes=("spine", "uncommon", 35),
    Fungus=("back_left", "uncommon", 40), Wings=("wings", "rare", 45), Crystal=("back_right", "rare", 60),
    Void=("halo", "legendary", 120), Pumpkin=("hat", "event", 0), Frostbite=("waist", "event", 0),
    Cosmic=("orbit", "event", 0),
)


def trait_rank(t):
    slot, rarity, bonus = TRAIT_INFO[t]
    return (RARITY_RANK[rarity], bonus, -TRAIT_ORDER.index(t) if t in TRAIT_ORDER else 0)


def visible_traits(traits):
    """The traits a mutant actually shows: the best one per slot (keeps input order)."""
    best = {}
    for t in traits:
        if t not in TRAIT_INFO:
            continue
        slot = TRAIT_INFO[t][0]
        if slot not in best or trait_rank(t) > trait_rank(best[slot]):
            best[slot] = t
    shown = set(best.values())
    return [t for t in traits if t in shown or t not in TRAIT_INFO]

# ==========================================================================
# AURAS - effect rings at the feet (spin them + add ParticleEmitters in Roblox)
# ==========================================================================

def _sparkle(m, p, r, color, cls="neon", facing=None):
    rot = Matrix.Rotation(math.radians(90), 3, "X") if facing is None else align(facing)
    m.extrude(star_poly(r, r * 0.3, 4, rot=90), r * 0.35, color, loc=p, rot=rot, cls=cls)


def aura_gold(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.12, "Gold", sides=10, caps=False, cls="neon")
    m.tube(ring_pts(cx, cy, rx * 0.86, ry * 0.86, 0.06), 0.06, "GoldLight", sides=8, caps=False, cls="neon")
    for i, (a, z, s) in enumerate(((20, 0.9, 0.32), (95, 2.3, 0.24), (160, 1.4, 0.3), (225, 3.0, 0.2),
                                   (318, 1.9, 0.26), (345, 0.6, 0.2))):
        ang = math.radians(a)
        _sparkle(m, (cx + math.cos(ang) * rx * 0.95, cy + math.sin(ang) * ry * 0.95, z), s, "GoldLight")


def aura_rainbow(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    cols = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple"]
    for i, col in enumerate(cols):
        m.tube(ring_pts(cx, cy, rx, ry, 0.12, 8, i * 60 + 2, i * 60 + 58), 0.13, col, sides=10, cls="neon")
    for i, (a, z) in enumerate(((20, 1.0), (95, 2.4), (165, 1.6), (220, 2.9), (330, 1.3))):
        ang = math.radians(a)
        p = (cx + math.cos(ang) * rx * 0.95, cy + math.sin(ang) * ry * 0.95, z)
        if i % 2 == 0:
            m.extrude(heart_poly(0.3), 0.16, cols[(i * 2) % 6], loc=p, rot=(90, 0, a + 90), cls="neon")
        else:
            m.star(p, 0.3, 0.16, cols[(i * 2 + 1) % 6], rot=(90, 0, a + 90), cls="neon")


def aura_toxic(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.13, "ToxicGreen", sides=10, caps=False, cls="neon")
    for i, (a, z, r) in enumerate(((15, 0.5, 0.22), (60, 1.6, 0.15), (110, 0.9, 0.18), (165, 2.4, 0.12),
                                   (205, 1.2, 0.2), (255, 2.0, 0.14), (300, 0.7, 0.24), (340, 2.8, 0.11))):
        ang = math.radians(a)
        p = (cx + math.cos(ang) * rx * 0.92, cy + math.sin(ang) * ry * 0.92, z)
        m.sphere(p, r, "ToxicGreen", cls="glass", alpha=0.4, segs=12, rings=8)
        m.sphere(Vector(p) + Vector((-0.3, -0.3, 0.45)) * r, r * 0.22, "EyeWhite", segs=6, rings=4)


def aura_void(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.16, "VoidBlack", sides=10, caps=False)
    m.tube(ring_pts(cx, cy, rx * 0.9, ry * 0.9, 0.08), 0.07, "Magenta", sides=8, caps=False, cls="neon")
    m.tube(ring_pts(cx, cy, rx * 1.1, ry * 1.1, 0.06), 0.05, "Purple", sides=8, caps=False, cls="neon")
    for i in range(5):
        a = math.radians(i * 72 + 30)
        z = 1.2 + (i % 3) * 0.75
        p = Vector((cx + math.cos(a) * rx * 0.95, cy + math.sin(a) * ry * 0.95, z))
        r, h = (0.2, 0.34) if i % 2 == 0 else (0.15, 0.26)
        m.lathe([(0, -h), (r, 0), (0, h * 1.25)], "Violet", loc=p, rot=(0, 0, i * 25), segs=4, smooth=False)
        m.sphere(p, r * 0.5, "Magenta", cls="neon", segs=8, rings=6)


def aura_cosmic(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.16, "Navy", sides=10, caps=False)
    m.tube(ring_pts(cx, cy, rx * 0.9, ry * 0.9, 0.08), 0.07, "Cyan", sides=8, caps=False, cls="neon")
    for i, (a, z, s) in enumerate(((10, 1.0, 0.3), (75, 2.6, 0.22), (140, 1.6, 0.26), (200, 3.1, 0.2),
                                   (232, 0.9, 0.28), (325, 2.2, 0.24))):
        ang = math.radians(a)
        m.star((cx + math.cos(ang) * rx * 0.95, cy + math.sin(ang) * ry * 0.95, z), s, s * 0.5, "Star",
               rot=(90, 0, a + 90), cls="neon")
    for a, z, col, rc in ((145, 2.0, "Orange", "Star"), (35, 1.5, "Blue", "EyeWhite")):
        ang = math.radians(a)
        p = Vector((cx + math.cos(ang) * rx * 1.05, cy + math.sin(ang) * ry * 1.05, z))
        m.sphere(p, 0.25, col, segs=16, rings=10)
        m.torus(p, 0.42, 0.075, rc, rot=(65, 15, a), scale=(1, 1, 0.6), segs=24, rsegs=6)


def _gem(m, p, r, color, spin=0.0, cls="paint"):
    """Brilliant-cut gem, point down."""
    m.lathe([(0, -r * 1.15), (r, 0), (r * 0.62, r * 0.42), (0, r * 0.42)], color, loc=p, rot=(0, 0, spin),
            segs=8, smooth=False, cls=cls)


def aura_diamond(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.12), 0.11, "Ice", sides=10, caps=False, cls="neon")
    m.tube(ring_pts(cx, cy, rx * 0.88, ry * 0.88, 0.07), 0.05, "EyeWhite", sides=8, caps=False, cls="neon")
    for i in range(8):     # small gems sitting on the ring
        a = math.radians(i * 45 + 22.5)
        _gem(m, (cx + math.cos(a) * rx, cy + math.sin(a) * ry, 0.34), 0.17, "IceBlue", spin=i * 17)
    for i, (a, z, r) in enumerate(((35, 1.3, 0.28), (110, 2.6, 0.2), (190, 1.8, 0.26), (260, 3.0, 0.18),
                                   (330, 2.2, 0.24))):
        ang = math.radians(a)
        p = (cx + math.cos(ang) * rx * 0.98, cy + math.sin(ang) * ry * 0.98, z)
        _gem(m, p, r, "Ice" if i % 2 else "Crystal", spin=a)
        _sparkle(m, (p[0], p[1], p[2] + r * 1.1), r * 0.55, "EyeWhite")


def _flame(m, p, h, color, core=None, tilt=(0.0, 0.0)):
    prof = [(0, 0), (0.2, 0.12), (0.25, 0.32), (0.2, 0.55), (0.1, 0.8), (0, 1.0)]
    m.lathe([(x * h, z * h) for x, z in prof], color, loc=p, rot=(tilt[0], tilt[1], 0), segs=10)
    if core:
        q = (p[0], p[1], p[2] + 0.04 * h)
        m.lathe([(x * h * 0.55, z * h * 0.62) for x, z in prof], core, loc=q, rot=(tilt[0], tilt[1], 0),
                segs=8, cls="neon")


def aura_shadow(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.3, ry * 1.3
    m.tube(ring_pts(cx, cy, rx, ry, 0.1), 0.13, "VoidBlack", sides=10, caps=False)
    m.tube(ring_pts(cx, cy, rx * 0.88, ry * 0.88, 0.06), 0.05, "Purple", sides=8, caps=False, cls="neon")
    for i in range(10):     # ring of purple "shadow fire"
        a = math.radians(i * 36 + 18)
        h = (0.95, 1.35, 0.8, 1.15, 1.5)[i % 5]
        p = (cx + math.cos(a) * rx, cy + math.sin(a) * ry, 0.02)
        out = Vector((math.cos(a), math.sin(a), 0))
        tilt = (-out.y * 12, out.x * 12)      # lean a little outward
        _flame(m, p, h, "PurpleDark", core="Violet", tilt=tilt)


AURAS = dict(Gold=aura_gold, Diamond=aura_diamond, Rainbow=aura_rainbow, Shadow=aura_shadow,
             Cosmic=aura_cosmic, Toxic=aura_toxic, Void=aura_void)
AURA_DESC = dict(Gold="v0.2 aura 2 (power x1.8) - gold sparkle ring",
                 Diamond="v0.2 aura 3 (power x3) - ice ring with floating diamonds",
                 Rainbow="v0.2 aura 4 (power x5) - rainbow ring with hearts and stars",
                 Shadow="v0.2 aura 5 (power x8) - dark ring with purple flames",
                 Cosmic="v0.2 aura 6 (power x13) - cosmic ring with stars and planets",
                 Toxic="Spare aura from the first GDD (not in v0.2) - toxic bubble ring",
                 Void="Spare aura from the first GDD (not in v0.2) - void ring with floating shards")


# ==========================================================================
# FERAL - grumpy brows for wild enemies (Feral Wilds), so they don't read as pets
# ==========================================================================
class eye_recorder:
    """Records every m.eye() call made while building a body: [(centre, r, look), ...]."""

    def __init__(self, m):
        self.m, self.eyes = m, []

    def __enter__(self):
        orig = self.orig = self.m.eye

        def rec(center, r, look=(0, -1, 0), *a, **kw):
            self.eyes.append((Vector(center), r, Vector(look).normalized()))
            return orig(center, r, look, *a, **kw)
        self.m.eye = rec
        return self

    def __exit__(self, *exc):
        self.m.eye = self.orig
        return False


def feral_brows(m, ctx, eyes):
    """Thick slanted brows over the two biggest eyes (inner ends low = grumpy)."""
    if not eyes:
        return
    main = sorted(eyes, key=lambda e: -e[1])[:2]
    mid_x = sum(e[0].x for e in main) / len(main)
    for c, r, L in main:
        u = (Vector((0, 0, 1)) - L * L.z).normalized()
        sd = L.cross(u).normalized()
        inner = -1.0 if c.x > mid_x else 1.0         # which end of the brow points to the face centre
        if len(main) == 1:
            inner = 1.0
        if (sd.x > 0) != (inner > 0):
            sd = -sd                                  # +sd now points to the inner end
        pts = []
        for k in range(6):
            t = -1.0 + 2.0 * k / 5.0                  # -1 outer .. +1 inner
            q = c + u * (r * (1.22 - 0.3 * t + 0.07 * (1 - t * t))) + sd * (t * r * 0.78)
            hit = ctx.bvh.ray_cast(q + L * 6.0, -L, 12.0)[0] if ctx.bvh else None
            pts.append((hit if hit is not None else q + L * r * 0.5) + L * (r * 0.1))
        m.tube(pts, [r * w for w in (0.1, 0.16, 0.19, 0.19, 0.17, 0.12)], "Charcoal", sides=8)


# ==========================================================================
# Extension modules: extra bodies (bodies_*.py) and extra traits (traits_*.py)
# Each may define BODIES / BODY_DESC or TRAITS / TRAIT_DESC / TRAIT_ORDER.
# ==========================================================================
import importlib  # noqa: E402

EXTRA_MODULES = ["bodies_angelic", "bodies_mythic_a", "bodies_mythic_b", "traits_mythic"]
FULL_BODY_ORDER = ["Blob", "Slug", "Crab", "Frog", "Bat", "Worm", "Axolotl",
                   "Yeti", "Kraken", "Griffin", "Kitsune", "Dragon", "Unicorn", "Phoenix", "Angel", "Demon"]


EXTRA_BODIES, EXTRA_TRAITS = set(), set()   # names that came from extension modules


def _load_extras():
    for name in EXTRA_MODULES:
        full = "%s.%s" % (__package__, name)
        try:
            mod = importlib.import_module(full)
        except ModuleNotFoundError as e:
            if e.name == full:
                continue
            raise
        mod = importlib.reload(mod)
        EXTRA_BODIES.update(getattr(mod, "BODIES", {}))
        EXTRA_TRAITS.update(getattr(mod, "TRAITS", {}))
        BODIES.update(getattr(mod, "BODIES", {}))
        BODY_DESC.update(getattr(mod, "BODY_DESC", {}))
        TRAITS.update(getattr(mod, "TRAITS", {}))
        TRAIT_DESC.update(getattr(mod, "TRAIT_DESC", {}))
        TRAIT_INFO.update(getattr(mod, "TRAIT_INFO", {}))
        for t in getattr(mod, "TRAIT_ORDER", []):
            if t not in TRAIT_ORDER:
                TRAIT_ORDER.append(t)
    BODY_ORDER[:] = [b for b in FULL_BODY_ORDER if b in BODIES] + [b for b in BODIES if b not in FULL_BODY_ORDER]


_load_extras()


def element_badge(m, ctx, element):
    """v0.2 element badge: a small coin floating beside the head (model's right = +X),
    a bit in front, turned 20 degrees toward the front-right so it reads in 3/4 views.
    The server shows only the mutant's own element (Water / Fire / Acid / Lightning)."""
    S = ctx.head_r
    size = 0.4 + 0.08 * S
    c = ctx.head_c + Vector((1.12 * S + 0.55, -0.45 * S, 0.55 * S))
    if ctx.bvh:
        # keep clear of wide bodies (crab shell, slug back): find the shell's side at this height
        hit = ctx.bvh.ray_cast(Vector((c.x + 12.0, c.y, c.z)), Vector((-1, 0, 0)), 24.0)[0]
        if hit is not None:
            c.x = max(c.x, hit.x + size + 0.4)
    rot = Matrix.Rotation(math.radians(-20), 3, "Z")
    emblem(m, element, c, size=size, rot=rot, lowpoly=True)


# ==========================================================================
# Registration
# ==========================================================================
def _register():
    for b in BODY_ORDER:
        def make_body(m, b=b):
            BODIES[b](m)
            m.meta["render"] = dict(view=(0.55, -1.0, 0.42))
        model("Body_" + b, "MutantBodies", BODY_DESC[b])(make_body)

    for t in TRAIT_ORDER:
        def make_trait(m, t=t):
            m.set_group("_ref_body")
            ctx = BODIES["Blob"](m)
            m.set_group("Trait_" + t)
            TRAITS[t](m, ctx)
            m.meta["export_exclude_groups"] = ["_ref_body"]
            m.meta["render"] = dict(view=(0.75, -0.75 if t not in ("Tail", "Wings", "Fungus", "Crystal", "Spikes")
                                          else 0.9, 0.45))
        model("Trait_" + t, "MutantTraits",
              TRAIT_DESC[t] + " (fitted to the Blob; use the Kit_* files to get it fitted to every body)")(make_trait)

    for a in AURA_ORDER:
        def make_aura(m, a=a):
            m.set_group("_ref_body")
            ctx = BODIES["Blob"](m)
            m.set_group("Aura_" + a)
            AURAS[a](m, ctx)
            m.meta["export_exclude_groups"] = ["_ref_body"]
        model("Aura_" + a, "MutantAuras", AURA_DESC[a] + " (sized for the Blob)")(make_aura)

    for b in BODY_ORDER:
        def make_kit(m, b=b):
            m.set_group("Body")
            with eye_recorder(m) as rec:
                ctx = BODIES[b](m)
            m.set_group("Feral")
            feral_brows(m, ctx, rec.eyes)
            for t in TRAIT_ORDER:
                m.set_group("Trait_" + t)
                TRAITS[t](m, ctx)
            for a in AURA_ORDER:
                m.set_group("Aura_" + a)
                AURAS[a](m, ctx)
            for e in ELEMENTS:
                m.set_group("Element_" + e)
                element_badge(m, ctx, e)
            m.meta["kit"] = dict(body=b, traits=TRAIT_ORDER, auras=AURA_ORDER, elements=list(ELEMENTS))
            m.meta["render"] = dict(view=(0.75, -0.85, 0.5))
        model("Kit_" + b, "MutantKits",
              "%s with every trait, aura and element badge pre-fitted as separate named parts (delete what "
              "the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). "
              "Feral = grumpy brows, shown only on wild enemies and bosses." % b)(make_kit)


_register()
