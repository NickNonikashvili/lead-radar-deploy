"""
Mythic trait pack: angels, demons and mythic animals.

Halo, AngelWings, DemonHorns, DevilTail, DragonWings, UnicornHorn, Flame, Crown,
FoxTails, Mane, Tentacles, Cloud - each fits itself to any body through the Ctx
contract in mutant_base.py.
"""
import math
from mathutils import Vector, Matrix
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import UP, FWD, SIDE, surf, head_anchor, head_dir, tangent_frame, leaf_poly
from .core import align, catmull, heart_poly, star_poly


def _wing_frame(sx, tilt=-14, sweep=22):
    """Local XY plane (x = outward, y = up) -> wing plane behind the body."""
    return (Matrix.Rotation(math.radians(tilt), 3, "X") @ Matrix.Rotation(math.radians(sx * sweep), 3, "Z")
            @ Matrix.Rotation(math.radians(90), 3, "X"))


def _wing_root(ctx, sx):
    S = ctx.s
    core, d = ctx.wings
    P, N = surf(ctx, core, d)
    return P + Vector((sx * 0.2 * S, 0, 0)) + N * 0.05, S


# --------------------------------------------------------------------------
def trait_halo(m, ctx):
    S = ctx.head_r
    top, _ = surf(ctx, ctx.head_c, UP)
    c = top + UP * 0.5 * S
    R = Matrix.Rotation(math.radians(14), 3, "X")  # tipped toward the viewer so the ring reads
    m.torus(c, 0.58 * S, 0.11 * S, "Gold", rot=R, segs=36, rsegs=12, cls="neon")
    for a, z, r in ((30, 0.18, 0.13), (150, 0.1, 0.1), (260, 0.22, 0.11)):
        ang = math.radians(a)
        p = c + R @ Vector((math.cos(ang) * 0.82 * S, math.sin(ang) * 0.82 * S, z * S))
        m.extrude(star_poly(r * S, r * S * 0.3, 4), r * S * 0.4, "GoldLight", loc=p, rot=(90, 0, a + 90), cls="neon")


def trait_angel_wings(m, ctx):
    # an "arm" that rises up and out, with soft rounded feathers hanging from it
    arm = [(0.05, 0.05), (0.65, 0.7), (1.3, 1.12), (1.85, 1.22)]
    feathers = [  # (position along arm 0..3, angle deg in wing plane, length)
        (3.0, -28, 1.15), (2.55, -42, 1.2), (2.1, -56, 1.15), (1.6, -68, 1.05), (1.1, -78, 0.9),
        (0.6, -86, 0.7)]
    cols = ["Snow", "OffWhite"]
    for sx in (-1, 1):
        root, S = _wing_root(ctx, sx)
        R = _wing_frame(sx, tilt=-12, sweep=18)
        W = lambda x, y, z=0.0: root + R @ Vector((x * S * sx, y * S, z * S))  # noqa: E731
        apts = catmull([W(x, y) for x, y in arm], 6)
        m.tube(apts, [0.2 * S * (1 - 0.35 * i / (len(apts) - 1)) for i in range(len(apts))], "Snow", sides=12)
        for k, (u, ang, L) in enumerate(feathers):
            i0 = min(int(u), 2)
            f = u - i0
            x = arm[i0][0] + (arm[i0 + 1][0] - arm[i0][0]) * f
            y = arm[i0][1] + (arm[i0 + 1][1] - arm[i0][1]) * f
            a = math.radians(ang)
            dx, dy = math.cos(a), math.sin(a)
            c = W(x + dx * L * 0.5, y + dy * L * 0.5, 0.02 * (k % 2))
            Rf = R @ Matrix.Rotation(math.radians(ang if sx > 0 else 180 - ang), 3, "Z")
            m.sphere(c, (L * S * 0.52, 0.24 * S, 0.08 * S), cols[k % 2], rot=Rf, segs=18, rings=8)
        # soft covert layer over the top of the wing
        for k, (u, r) in enumerate(((0.6, 0.3), (1.4, 0.3), (2.2, 0.27), (2.9, 0.22))):
            i0 = min(int(u), 2)
            f = u - i0
            x = arm[i0][0] + (arm[i0 + 1][0] - arm[i0][0]) * f
            y = arm[i0][1] + (arm[i0 + 1][1] - arm[i0][1]) * f
            m.sphere(W(x, y - 0.18, -0.06), (r * S, r * S * 0.9, r * S * 0.45), "Snow", rot=R, segs=14, rings=8)
        m.sphere(root, 0.2 * S, "Snow", segs=12, rings=8)


def trait_demon_horns(m, ctx):
    S = ctx.head_r
    th, ph = ctx.horn_ang or (48, 72)
    for sx in (-1, 1):
        P, N = head_anchor(ctx, max(th - 12, 15), sx * min(ph, 62))
        inward = Vector((-sx, 0, 0))
        pts = catmull([P - N * 0.12 * S, P + N * 0.22 * S + UP * 0.08 * S,
                       P + N * 0.3 * S + UP * 0.38 * S + Vector((sx * 0.05, 0.05, 0)) * S,
                       P + N * 0.2 * S + UP * 0.62 * S + inward * 0.22 * S], 5)
        k = len(pts) - 1
        m.tube(pts, [0.2 * S * (1 - 0.92 * (i / k) ** 1.2) for i in range(k + 1)], "RedDark", sides=12)
        m.sphere(pts[-1], 0.035 * S, "RedDark", segs=8, rings=6)


def trait_devil_tail(m, ctx):
    S = ctx.s
    core, d = ctx.tail
    P, N = surf(ctx, core, d)
    back = Vector((N.x * 0.3, max(N.y, 0.4), 0)).normalized()
    side = UP.cross(back).normalized() * -1  # curls out to the +X side, so it peeks out in the 3/4 view
    if side.x < 0:
        side = -side
    pts = catmull([P - back * 0.12 * S, P + back * 0.45 * S + side * 0.1 * S,
                   P + back * 0.6 * S + side * 0.65 * S + UP * 0.2 * S,
                   P + back * 0.35 * S + side * 1.1 * S + UP * 0.7 * S,
                   P + back * 0.1 * S + side * 1.2 * S + UP * 1.2 * S], 5)
    m.tube(pts, 0.085 * S, "RedDark", sides=10)
    tip = pts[-1]
    t = (pts[-1] - pts[-2]).normalized()
    z = (-FWD - t * t.dot(-FWD)).normalized()   # heart faces front/back
    x = t.cross(z).normalized()
    R = Matrix((x, t, z)).transposed()          # heart stands on its point
    hs = 0.34 * S
    m.extrude(heart_poly(hs), 0.15 * S, "Red", loc=tip + t * 0.95 * hs, rot=R, bevel=0.045 * S, bseg=2)


def trait_dragon_wings(m, ctx):
    for sx in (-1, 1):
        root, S = _wing_root(ctx, sx)
        R = _wing_frame(sx, tilt=-10, sweep=25)
        tips = [(0.95, 1.45), (1.7, 1.05), (1.9, 0.35)]
        mem = [(0.0, 0.35), tips[0], (1.15, 0.95), tips[1], (1.45, 0.45), tips[2], (1.2, 0.15), (0.75, 0.15),
               (0.4, -0.15), (0.0, -0.25)]
        poly = [(x * S * sx, y * S) for x, y in mem]
        m.extrude(poly, 0.06 * S, "Violet", loc=root, rot=R, bevel=0.015 * S)
        for tx, ty in tips:
            a = root
            b = root + R @ Vector((tx * S * sx, ty * S, 0.04 * S))
            mid = a.lerp(b, 0.5) + R @ Vector((0, 0.08 * S, 0.03 * S))
            m.tube(catmull([a, mid, b], 3), [0.1 * S, 0.09 * S, 0.08 * S, 0.07 * S, 0.06 * S, 0.05 * S, 0.04 * S],
                   "PurpleDark", sides=8)
            m.cone(b - R @ Vector((0, 0.02, 0)), 0.06 * S, 0.18 * S, "PurpleDark",
                   rot=R @ align(Vector((0.3 * sx, 1, 0)).normalized()), segs=8)
        m.sphere(root, 0.17 * S, "PurpleDark", segs=12, rings=8)


def trait_unicorn_horn(m, ctx):
    S = ctx.head_r
    th, ph = ctx.unicorn_ang or (34, 0)
    P, N = head_anchor(ctx, th, ph)
    d = (N + UP * 0.9 + FWD * 0.15).normalized()
    L, r0 = 1.0 * S, 0.19 * S
    m.lathe([(r0, -0.1 * S), (r0, 0.0), (r0 * 0.7, L * 0.4), (r0 * 0.35, L * 0.8), (0.0, L)], "GoldLight",
            loc=P - N * 0.04 * S, rot=align(d), segs=14)
    t1, t2 = tangent_frame(d)
    spiral = []
    n = 26
    for i in range(n + 1):
        f = i / n
        h = L * 0.9 * f
        rr = (r0 * (1 - 0.68 * f)) * 1.02
        a = 2 * math.pi * 3.0 * f
        spiral.append(P - N * 0.04 * S + d * h + (t1 * math.cos(a) + t2 * math.sin(a)) * rr)
    m.tube(spiral, 0.035 * S, "Gold", sides=6)
    m.extrude(star_poly(0.13 * S, 0.04 * S, 4), 0.05 * S, "EyeWhite", loc=P + d * (L + 0.12 * S),
              rot=(90, 0, 20), cls="neon")


def _flame(m, base, d, s, outer="Orange", inner="Yellow"):
    R = align(d)
    prof = [(0.0, 0.0), (0.3 * s, 0.08 * s), (0.4 * s, 0.3 * s), (0.34 * s, 0.6 * s), (0.18 * s, 0.92 * s),
            (0.0, 1.2 * s)]
    m.lathe(prof, outer, loc=base, rot=R, segs=12)
    m.lathe([(0.0, 0.1 * s), (0.2 * s, 0.18 * s), (0.22 * s, 0.38 * s), (0.12 * s, 0.68 * s), (0.0, 0.88 * s)],
            inner, loc=base + R @ Vector((0, -0.13 * s, 0)), rot=R, segs=10, cls="neon")


def trait_flame(m, ctx):
    S = ctx.head_r
    th, ph = ctx.hat_ang or (14, 180)
    P, N = head_anchor(ctx, th * 0.4, ph)
    d = (N + UP * 2.0).normalized()
    t1, _ = tangent_frame(d)
    side = Vector((1, 0, 0))
    _flame(m, P - N * 0.05 * S, d, 0.82 * S, "Red", "Yellow")
    for sx in (-1, 1):
        Q, NQ = surf(ctx, ctx.head_c, (head_dir(th * 0.4 + 18, ph) + side * sx * 0.35).normalized())
        _flame(m, Q - NQ * 0.05 * S, (NQ + UP * 2.2 + side * sx * 0.5).normalized(), 0.56 * S, "Orange", "Yellow")


def trait_crown(m, ctx):
    S = ctx.head_r
    th, ph = ctx.hat_ang or (14, 180)
    P, N = head_anchor(ctx, th * 0.5, ph)
    d = (N * 0.35 + UP).normalized()
    R = align(d, roll=8)
    rr, h = 0.42 * S, 0.26 * S
    base = P - d * 0.04 * S
    m.lathe([(rr * 0.92, -0.02 * S), (rr, 0.0), (rr * 1.04, h), (rr * 0.9, h), (rr * 0.86, 0.02 * S)],
            "Gold", loc=base, rot=R, segs=24, cap_bottom=False, cap_top=False)
    for i in range(5):
        a = 2 * math.pi * i / 5 + math.radians(-90)
        p = base + R @ Vector((math.cos(a) * rr * 1.0, math.sin(a) * rr * 1.0, h * 0.9))
        m.cone(p, 0.11 * S, 0.3 * S, "Gold", rot=R, segs=8)
        m.sphere(p + R @ Vector((0, 0, 0.32 * S)), 0.055 * S, "GoldLight", segs=10, rings=6)
    gems = ["Red", "Blue", "Green", "HotPink", "Cyan"]
    for i in range(5):
        a = 2 * math.pi * (i + 0.5) / 5 + math.radians(-90)
        p = base + R @ Vector((math.cos(a) * rr * 1.05, math.sin(a) * rr * 1.05, h * 0.5))
        n = R @ Vector((math.cos(a), math.sin(a), 0))
        m.sphere(p, (0.07 * S, 0.07 * S, 0.04 * S), gems[i], rot=align(n), segs=10, rings=6)


def trait_fox_tails(m, ctx):
    S = ctx.s
    core, d = ctx.tail
    P, N = surf(ctx, core, d)
    back = Vector((N.x * 0.2, max(N.y, 0.5), 0)).normalized()
    side = UP.cross(back).normalized()
    for k, spread in enumerate((-1.25, 0.0, 1.25)):
        out = (back * 0.8 + side * spread).normalized()
        h = 1.0 if spread == 0 else 0.85
        pts = catmull([P - back * 0.1 * S, P + out * 0.55 * S + UP * 0.2 * S,
                       P + out * 1.0 * S + UP * 0.9 * h * S,
                       P + out * 0.95 * S + UP * 1.7 * h * S + back * 0.2 * S,
                       P + out * 0.6 * S + UP * 2.1 * h * S + back * 0.15 * S], 4)
        n = len(pts) - 1
        radii = [S * (0.12 + 0.3 * math.sin(math.pi * min(1.0, (i / n) * 1.0)) ** 0.7) for i in range(n + 1)]
        radii[-1] = 0.02 * S
        cut = int(n * 0.74)
        m.tube(pts[:cut + 1], radii[:cut + 1], ctx.color, sides=14, caps=True)
        m.tube(pts[cut:], radii[cut:], "Cream", sides=14, caps=True)


def trait_mane(m, ctx):
    S = ctx.head_r
    cols = ["HotPink", "Orange", "Yellow", "Lime", "Sky", "Violet"]
    spots = [(10, 0), (14, 180), (36, 180), (58, 180), (80, 180), (102, 180)]
    for i, (th, ph) in enumerate(spots):
        P, N = head_anchor(ctx, th, ph)
        col = cols[i % len(cols)]
        r = 0.27 * S * (1 - 0.06 * i)
        lean = (N + UP * 0.3 - FWD * 1.0).normalized()
        base = P - N * r * 0.25
        tip = base + lean * r * 2.3
        curl = tip + (-FWD * 0.9 - UP * 0.35).normalized() * r * 0.9
        pts = catmull([base, base + lean * r * 1.2, tip, curl], 4)
        n = len(pts) - 1
        m.tube(pts, [r * (1.0 - 0.85 * (j / n) ** 1.2) for j in range(n + 1)], col, sides=12)


def trait_tentacles(m, ctx):
    S = ctx.s
    cx, cy, rx, ry = ctx.foot
    z0 = min(0.55 * S, ctx.waist_z or 0.6)
    for k, a in enumerate((40, 140, 220, 320)):
        ang = math.radians(a)
        dh = Vector((math.cos(ang), math.sin(ang), 0))
        P, N = surf(ctx, (cx, cy, z0), dh)
        out = Vector((N.x, N.y, 0)).normalized() if Vector((N.x, N.y, 0)).length > 0.2 else dh
        pts = catmull([P - out * 0.15 * S, P + out * 0.35 * S + Vector((0, 0, -z0 + 0.2 * S)),
                       P + out * 0.85 * S + Vector((0, 0, -z0 + 0.18 * S)), P + out * 1.15 * S + Vector((0, 0, -z0 + 0.45 * S)),
                       P + out * 0.98 * S + Vector((0, 0, -z0 + 0.7 * S))], 4)
        n = len(pts) - 1
        m.tube(pts, [0.24 * S * (1 - 0.75 * i / n) for i in range(n + 1)], ctx.dark, sides=12)
        for f in (0.3, 0.5, 0.68):
            i = int(n * f)
            p = pts[i]
            m.sphere(p + Vector((0, 0, 0.2 * S * (1 - 0.75 * f))), (0.06 * S, 0.06 * S, 0.03 * S), ctx.light,
                     segs=8, rings=5)


def trait_cloud(m, ctx):
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.05, ry * 1.05
    n = 10
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 0.5 if i % 2 == 0 else 0.4
        m.sphere((cx + math.cos(a) * rx, cy + math.sin(a) * ry, 0.22), (r, r, r * 0.8), "Snow", segs=14, rings=8,
                 cut_below=0.0)
    for i in range(5):
        a = 2 * math.pi * (i + 0.5) / 5
        m.sphere((cx + math.cos(a) * rx * 1.25, cy + math.sin(a) * ry * 1.25, 0.12), (0.32, 0.32, 0.22), "Snow",
                 segs=12, rings=6, cut_below=0.0)
    m.sphere((cx, cy, 0.05), (rx * 1.05, ry * 1.05, 0.18), "Snow", segs=24, rings=8, cut_below=0.0)


TRAITS = dict(Halo=trait_halo, AngelWings=trait_angel_wings, DemonHorns=trait_demon_horns,
              DevilTail=trait_devil_tail, DragonWings=trait_dragon_wings, UnicornHorn=trait_unicorn_horn,
              Flame=trait_flame, Crown=trait_crown, FoxTails=trait_fox_tails, Mane=trait_mane,
              Tentacles=trait_tentacles, Cloud=trait_cloud)
TRAIT_ORDER = ["DevilTail", "DemonHorns", "Mane", "Tentacles", "Halo", "Cloud", "DragonWings", "Flame",
               "FoxTails", "UnicornHorn", "AngelWings", "Crown"]
TRAIT_DESC = dict(
    DevilTail="common +18% - thin devil tail with a heart tip",
    DemonHorns="uncommon +32% - curled little demon horns",
    Mane="uncommon +38% - rainbow pony mane",
    Tentacles="uncommon +34% - four curly tentacles",
    Halo="rare +50% - glowing golden halo (Neon)",
    Cloud="rare +48% - sits on a fluffy cloud",
    DragonWings="rare +55% - violet dragon wings",
    Flame="rare +50% - flame hair (Neon core)",
    FoxTails="epic +75% - three fluffy fox tails",
    UnicornHorn="epic +85% - golden spiral unicorn horn",
    AngelWings="epic +90% - fluffy feathered angel wings",
    Crown="legendary +110% - golden jewelled crown",
)

TRAIT_INFO = dict(  # name: (slot, rarity, suggested income bonus %) - see models_mutants.TRAIT_INFO
    DevilTail=("tail", "common", 18), DemonHorns=("horns", "uncommon", 32), Mane=("spine", "uncommon", 38),
    Tentacles=("ground", "uncommon", 34), Halo=("halo", "rare", 50), Cloud=("ground", "rare", 48),
    DragonWings=("wings", "rare", 55), Flame=("hat", "rare", 50), FoxTails=("tail", "epic", 75),
    UnicornHorn=("forehead", "epic", 85), AngelWings=("wings", "epic", 90), Crown=("hat", "legendary", 110),
)
