"""
Mythic trait pack (v0.3 cool-creature style): angels, demons and mythic beasts.

Halo, AngelWings, DemonHorns, DevilTail, DragonWings, UnicornHorn, Flame, Crown,
FoxTails, Mane, Tentacles, Cloud - each fits itself to any body through the Ctx
contract in mutant_base.py.
"""
import math
from mathutils import Vector, Matrix
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import UP, FWD, SIDE, surf, head_anchor, head_dir, tangent_frame, leaf_poly
from .core import align, catmull, star_poly


def _wing_frame(sx, tilt=-14, sweep=22):
    """Local XY plane (x = outward, y = up) -> wing plane behind the body."""
    return (Matrix.Rotation(math.radians(tilt), 3, "X") @ Matrix.Rotation(math.radians(sx * sweep), 3, "Z")
            @ Matrix.Rotation(math.radians(90), 3, "X"))


def _wing_root(ctx, sx):
    S = ctx.s
    core, d = ctx.wings
    P, N = surf(ctx, core, d)
    return P + Vector((sx * 0.2 * S, 0, 0)) + N * 0.05, S


def _blade(L, w, n=8):
    """Long pointed blade / feather outline along +X (root at x = 0)."""
    up, dn = [], []
    for i in range(n + 1):
        s = i / n
        up.append((L * s, w * math.sin(math.pi * min(1.0, s * 1.15) ** 0.8) * (1 - s) ** 0.35))
        dn.append((L * s, -w * 0.55 * math.sin(math.pi * min(1.0, s * 1.15) ** 0.8) * (1 - s) ** 0.6))
    return up + list(reversed(dn[1:-1]))


# --------------------------------------------------------------------------
def trait_halo(m, ctx):
    """Burning halo: a thin neon ring with a crown of sharp rays, tipped toward the viewer."""
    S = ctx.head_r
    top, _ = surf(ctx, ctx.head_c, UP)
    c = top + UP * 0.55 * S
    R = Matrix.Rotation(math.radians(16), 3, "X")
    m.torus(c, 0.6 * S, 0.07 * S, "NeonGold", rot=R, segs=40, rsegs=10, cls="neon")
    m.torus(c, 0.6 * S, 0.1 * S, "GoldDark", rot=R, scale=(1, 1, 0.45), segs=40, rsegs=8)
    for i in range(12):
        a = 2 * math.pi * i / 12
        radial = R @ Vector((math.cos(a), math.sin(a), 0))
        L = (0.34 if i % 2 == 0 else 0.2) * S
        spike(m, c + radial * 0.62 * S, (radial * 0.85 + R @ UP * 0.35).normalized(), 0.05 * S, L, "NeonGold",
              sides=4, cls="neon")


def trait_angel_wings(m, ctx):
    """Armoured seraph wings: a gold-edged arm with long blade feathers."""
    arm = [(0.05, 0.05), (0.65, 0.75), (1.3, 1.2), (1.9, 1.35)]
    feathers = [  # (position along arm 0..3, angle deg in wing plane, length)
        (3.0, -30, 1.3), (2.6, -44, 1.3), (2.2, -57, 1.25), (1.75, -68, 1.12), (1.3, -78, 0.98),
        (0.85, -86, 0.8), (0.45, -92, 0.6)]
    for sx in (-1, 1):
        root, S = _wing_root(ctx, sx)
        R = _wing_frame(sx, tilt=-12, sweep=18)
        W = lambda x, y, z=0.0: root + R @ Vector((x * S * sx, y * S, z * S))  # noqa: E731
        apts = catmull([W(x, y) for x, y in arm], 6)
        m.tube(apts, taper(len(apts), 0.17 * S, 0.06 * S), "Seraph", sides=10)
        m.tube([p + R @ Vector((0, 0.1 * S, 0.06 * S)) for p in apts], taper(len(apts), 0.06 * S, 0.02 * S),
               "Gold", sides=6)
        for k, (u, ang, L) in enumerate(feathers):
            i0 = min(int(u), 2)
            f = u - i0
            x = arm[i0][0] + (arm[i0 + 1][0] - arm[i0][0]) * f
            y = arm[i0][1] + (arm[i0 + 1][1] - arm[i0][1]) * f
            a = ang if sx > 0 else 180 - ang
            Rf = R @ Matrix.Rotation(math.radians(a), 3, "Z")
            m.extrude(_blade(L * S, 0.2 * S), 0.05 * S, "Seraph" if k % 2 else "Snow",
                      loc=W(x, y, 0.03 * (k % 2)), rot=Rf, bevel=0.012 * S)
            tip = W(x, y) + Rf @ Vector((L * S * 0.97, 0, 0.0))
            m.cone(W(x, y) + Rf @ Vector((L * S * 0.7, 0, 0.03 * S)), 0.045 * S, L * S * 0.32, "Gold",
                   rot=align((tip - (W(x, y) + Rf @ Vector((L * S * 0.7, 0, 0)))).normalized()), segs=4,
                   smooth=False)
        m.sphere(root, 0.18 * S, "Gold", segs=12, rings=8)


def trait_demon_horns(m, ctx):
    """Big ridged demon horns that sweep up and curl inward, black fading to red-hot tips."""
    S = ctx.head_r
    th, ph = ctx.horn_ang or (48, 72)
    for sx in (-1, 1):
        P, N = head_anchor(ctx, max(th - 10, 15), sx * min(ph, 62))
        d = (N * 0.55 + UP * 0.75 + Vector((sx * 0.2, 0, 0))).normalized()
        pts = horn(m, P - N * 0.08 * S, d, 1.05 * S, 0.21 * S, "Obsidian",
                   curl=(Vector((-sx * 0.6, 0.2, 0.4))), amount=0.6, ridges=4, ridge_color="InfernalDark")
        m.tube(pts[-5:], taper(5, 0.075 * S, 0.0), "NeonOrange", sides=8, cls="neon")


def trait_devil_tail(m, ctx):
    """Whip tail with a barbed arrowhead tip."""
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
    m.tube(pts, taper(len(pts), 0.11 * S, 0.06 * S), "InfernalDark", sides=10)
    tip = pts[-1]
    t = (pts[-1] - pts[-2]).normalized()
    z = (-FWD - t * t.dot(-FWD)).normalized()   # the arrowhead faces front/back
    x = t.cross(z).normalized()
    R = Matrix((x, t, z)).transposed()
    hs = 0.36 * S
    arrow = [(0, -0.05 * hs), (0.55 * hs, -0.25 * hs), (0.25 * hs, 0.25 * hs), (0, 1.15 * hs),
             (-0.25 * hs, 0.25 * hs), (-0.55 * hs, -0.25 * hs)]
    m.extrude(arrow, 0.12 * S, "Infernal", loc=tip, rot=R, bevel=0.03 * S)
    m.extrude([(x * 0.55, y * 0.55 + 0.12 * hs) for x, y in arrow], 0.14 * S, "NeonOrange", loc=tip, rot=R,
              cls="neon")


def trait_dragon_wings(m, ctx):
    """Bat-style dragon wings: dark membrane between clawed bone fingers."""
    for sx in (-1, 1):
        root, S = _wing_root(ctx, sx)
        R = _wing_frame(sx, tilt=-10, sweep=25)
        tips = [(0.95, 1.6), (1.75, 1.1), (2.0, 0.3)]
        mem = [(0.0, 0.35), tips[0], (1.1, 0.85), tips[1], (1.42, 0.38), tips[2], (1.15, 0.02), (0.75, 0.12),
               (0.42, -0.2), (0.0, -0.25)]
        poly = [(x * S * sx, y * S) for x, y in mem]
        m.extrude(poly, 0.05 * S, "Membrane", loc=root, rot=R, bevel=0.012 * S)
        for tx, ty in tips:
            a = root
            b = root + R @ Vector((tx * S * sx, ty * S, 0.04 * S))
            mid = a.lerp(b, 0.5) + R @ Vector((0, 0.1 * S, 0.03 * S))
            m.tube(catmull([a, mid, b], 3), taper(7, 0.1 * S, 0.035 * S), "VampDark", sides=8)
            claw(m, b, (b - a).normalized(), 0.22 * S, 0.045 * S, "Bone", bend=(R @ Vector((0, -1, 0))))
        thumb = root + R @ Vector((0.95 * S * sx, 1.6 * S, 0.05 * S))
        spike(m, thumb, (R @ Vector((0.2 * sx, 1, 0))).normalized(), 0.05 * S, 0.25 * S, "Bone", sides=4)
        m.sphere(root, 0.17 * S, "VampDark", segs=12, rings=8)


def trait_unicorn_horn(m, ctx):
    """Long twisted crystal horn with a glowing core."""
    S = ctx.head_r
    th, ph = ctx.unicorn_ang or (34, 0)
    P, N = head_anchor(ctx, th, ph)
    d = (N + UP * 0.9 + FWD * 0.15).normalized()
    L, r0 = 1.15 * S, 0.17 * S
    base = P - N * 0.05 * S
    m.lathe([(r0, -0.1 * S), (r0, 0.0), (r0 * 0.7, L * 0.4), (r0 * 0.32, L * 0.8), (0.0, L)], "Crystal",
            loc=base, rot=align(d), segs=6, cls="glass", alpha=0.55)
    m.lathe([(r0 * 0.45, 0.0), (r0 * 0.3, L * 0.5), (0.0, L * 0.85)], "NeonCyan", loc=base, rot=align(d), segs=6,
            cls="neon")
    t1, t2 = tangent_frame(d)
    for ph0 in (0.0, math.pi):
        spiral = []
        n = 24
        for i in range(n + 1):
            f = i / n
            rr = (r0 * (1 - 0.7 * f)) * 1.03
            a = ph0 + 2 * math.pi * 2.2 * f
            spiral.append(base + d * (L * 0.88 * f) + (t1 * math.cos(a) + t2 * math.sin(a)) * rr)
        m.tube(spiral, taper(len(spiral), 0.035 * S, 0.012 * S), "CrystalDark", sides=5)
    m.cyl(base - d * 0.05 * S, r0 * 1.25, 0.12 * S, "Silver", rot=align(d), segs=6, smooth=False)


def _flame(m, base, d, s, outer="NeonOrange", inner="NeonYellow", side=None):
    """A sharp flame tongue: a pointed lathe that bends near the top."""
    R = align(d)
    prof = [(0.0, 0.0), (0.26 * s, 0.08 * s), (0.32 * s, 0.3 * s), (0.24 * s, 0.62 * s), (0.1 * s, 0.98 * s),
            (0.0, 1.35 * s)]
    m.lathe(prof, outer, loc=base, rot=R, segs=8, cls="neon")
    m.lathe([(0.0, 0.1 * s), (0.17 * s, 0.18 * s), (0.18 * s, 0.4 * s), (0.08 * s, 0.7 * s), (0.0, 0.95 * s)],
            inner, loc=base + R @ Vector((0, -0.1 * s, 0)), rot=R, segs=8, cls="neon")


def trait_flame(m, ctx):
    """Crown of fire: five sharp flame tongues on top of the head, on a charred base."""
    S = ctx.head_r
    th, ph = ctx.hat_ang or (14, 180)
    P, N = head_anchor(ctx, th * 0.4, ph)
    d = (N + UP * 2.0).normalized()
    side = Vector((1, 0, 0))
    m.sphere(P, (0.3 * S, 0.3 * S, 0.08 * S), "Obsidian", rot=align(N), segs=12, rings=6)
    _flame(m, P - N * 0.05 * S, d, 0.85 * S, "NeonOrange", "NeonYellow")
    for sx, k, sc in ((-1, 0.3, 0.62), (1, 0.3, 0.62), (-1, 0.62, 0.45), (1, 0.62, 0.45)):
        Q, NQ = surf(ctx, ctx.head_c, (head_dir(th * 0.4 + 16, ph) + side * sx * k).normalized())
        _flame(m, Q - NQ * 0.05 * S, (NQ + UP * 2.2 + side * sx * 0.6).normalized(), sc * S, "NeonRed",
               "NeonOrange")


def trait_crown(m, ctx):
    """Dark-gold crown of thorns with a burning red gem."""
    S = ctx.head_r
    th, ph = ctx.hat_ang or (14, 180)
    P, N = head_anchor(ctx, th * 0.5, ph)
    d = (N * 0.35 + UP).normalized()
    R = align(d, roll=8)
    rr, h = 0.42 * S, 0.22 * S
    base = P - d * 0.04 * S
    m.lathe([(rr * 0.92, -0.02 * S), (rr, 0.0), (rr * 1.04, h), (rr * 0.9, h), (rr * 0.86, 0.02 * S)],
            "GoldDark", loc=base, rot=R, segs=10, cap_bottom=False, cap_top=False, sharp=30)
    for i in range(7):
        a = 2 * math.pi * i / 7 + math.radians(-90)
        p = base + R @ Vector((math.cos(a) * rr, math.sin(a) * rr, h * 0.85))
        out = R @ Vector((math.cos(a), math.sin(a), 0))
        tall = 0.5 if i == 0 else (0.36 if i % 2 else 0.28)
        spike(m, p, (R @ UP + out * 0.18).normalized(), 0.08 * S, tall * S, "Gold", sides=4)
    a = math.radians(-90)
    p = base + R @ Vector((math.cos(a) * rr * 1.06, math.sin(a) * rr * 1.06, h * 0.5))
    n = R @ Vector((math.cos(a), math.sin(a), 0))
    m.ico(p, (0.09 * S, 0.09 * S, 0.11 * S), "NeonRed", rot=align(n), subdiv=1, cls="neon")
    for k in (-1, 1):
        a = math.radians(-90 + k * 40)
        p = base + R @ Vector((math.cos(a) * rr * 1.05, math.sin(a) * rr * 1.05, h * 0.5))
        m.ico(p, 0.05 * S, "Obsidian", subdiv=1)


def trait_fox_tails(m, ctx):
    """Three spirit-fox tails ending in cold blue flame."""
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
        radii = [S * (0.08 + 0.22 * math.sin(math.pi * (i / n)) ** 0.8) for i in range(n + 1)]
        radii[-1] = 0.0
        cut = int(n * 0.7)
        m.tube(pts[:cut + 1], radii[:cut + 1], ctx.color, sides=10, caps=True)
        m.tube(pts[cut:], radii[cut:], "NeonCyan", sides=10, caps=True, cls="neon")
        m.torus(pts[cut], radii[cut] * 1.02, radii[cut] * 0.18, ctx.dark,
                rot=align((pts[cut + 1] - pts[cut - 1]).normalized()), segs=12, rsegs=4)


def trait_mane(m, ctx):
    """Blade mane: dark swept-back spikes from the crown down the neck, edged with neon."""
    S = ctx.head_r
    spots = [(8, 0), (14, 180), (34, 180), (54, 180), (74, 180), (94, 180)]
    for i, (th, ph) in enumerate(spots):
        P, N = head_anchor(ctx, th, ph)
        r = 0.22 * S * (1 - 0.07 * i)
        lean = (N + UP * 0.25 - FWD * 1.1).normalized()
        base = P - N * r * 0.3
        tip = base + lean * r * 3.0 + UP * r * 0.4
        pts = catmull([base, base + lean * r * 1.3, tip], 4)
        m.tube(pts, taper(len(pts), r, 0.0, 1.2), "Night", sides=6, sharp=40)
        m.tube([p + UP * r * 0.35 for p in pts[2:]], taper(len(pts) - 2, r * 0.25, 0.0), "NeonPurple", sides=5,
               cls="neon")


def trait_tentacles(m, ctx):
    """Four hooked abyss tentacles with glowing suckers, rising from under the body."""
    S = ctx.s
    cx, cy, rx, ry = ctx.foot
    z0 = min(0.55 * S, ctx.waist_z or 0.6)
    for k, a in enumerate((40, 140, 220, 320)):
        ang = math.radians(a)
        dh = Vector((math.cos(ang), math.sin(ang), 0))
        P, N = surf(ctx, (cx, cy, z0), dh)
        out = Vector((N.x, N.y, 0)).normalized() if Vector((N.x, N.y, 0)).length > 0.2 else dh
        pts = catmull([P - out * 0.15 * S, P + out * 0.35 * S + Vector((0, 0, -z0 + 0.2 * S)),
                       P + out * 0.85 * S + Vector((0, 0, -z0 + 0.18 * S)),
                       P + out * 1.2 * S + Vector((0, 0, -z0 + 0.55 * S)),
                       P + out * 1.0 * S + Vector((0, 0, -z0 + 0.85 * S)),
                       P + out * 0.82 * S + Vector((0, 0, -z0 + 0.72 * S))], 4)
        n = len(pts) - 1
        m.tube(pts, [0.24 * S * (1 - 0.92 * i / n) for i in range(n + 1)], "Abyss", sides=10)
        for f in (0.25, 0.42, 0.58, 0.72):
            i = int(n * f)
            m.sphere(pts[i] + Vector((0, 0, 0.21 * S * (1 - 0.9 * f))), (0.055 * S, 0.055 * S, 0.025 * S),
                     "NeonPink", segs=8, rings=5, cls="neon")
        for f in (0.35, 0.55):
            i = int(n * f)
            t = (pts[i + 1] - pts[i - 1]).normalized()
            spike(m, pts[i] - Vector((0, 0, 0.0)), (t * -0.2 + Vector((0, 0, -0.3)) + out).normalized(),
                  0.05 * S, 0.2 * S, "Bone", sides=4)


def trait_cloud(m, ctx):
    """Storm cloud: dark rolling cloud underfoot with neon lightning forks."""
    cx, cy, rx, ry = ctx.foot
    rx, ry = rx * 1.05, ry * 1.05
    n = 10
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 0.5 if i % 2 == 0 else 0.4
        m.sphere((cx + math.cos(a) * rx, cy + math.sin(a) * ry, 0.22), (r, r, r * 0.72),
                 "DarkGrey" if i % 2 else "Charcoal", segs=12, rings=8, cut_below=0.0)
    for i in range(5):
        a = 2 * math.pi * (i + 0.5) / 5
        m.sphere((cx + math.cos(a) * rx * 1.25, cy + math.sin(a) * ry * 1.25, 0.12), (0.32, 0.32, 0.2), "Charcoal",
                 segs=10, rings=6, cut_below=0.0)
    m.sphere((cx, cy, 0.05), (rx * 1.05, ry * 1.05, 0.18), "Charcoal", segs=20, rings=8, cut_below=0.0)
    for i, a in enumerate((30, 160, 270)):
        a = math.radians(a)
        p0 = Vector((cx + math.cos(a) * rx * 1.15, cy + math.sin(a) * ry * 1.15, 0.5))
        out = Vector((math.cos(a), math.sin(a), 0))
        side = UP.cross(out)
        bolt = [p0, p0 + out * 0.18 + side * 0.12 + UP * 0.3, p0 + out * 0.3 - side * 0.08 + UP * 0.5,
                p0 + out * 0.45 + side * 0.1 + UP * 0.85]
        m.tube(bolt, taper(4, 0.06, 0.015), "NeonCyan", sides=5, cls="neon")


TRAITS = dict(Halo=trait_halo, AngelWings=trait_angel_wings, DemonHorns=trait_demon_horns,
              DevilTail=trait_devil_tail, DragonWings=trait_dragon_wings, UnicornHorn=trait_unicorn_horn,
              Flame=trait_flame, Crown=trait_crown, FoxTails=trait_fox_tails, Mane=trait_mane,
              Tentacles=trait_tentacles, Cloud=trait_cloud)
TRAIT_ORDER = ["DevilTail", "DemonHorns", "Mane", "Tentacles", "Halo", "Cloud", "DragonWings", "Flame",
               "FoxTails", "UnicornHorn", "AngelWings", "Crown"]
TRAIT_DESC = dict(
    DevilTail="common +18% - whip tail with a barbed, glowing arrowhead",
    DemonHorns="uncommon +32% - big ridged black horns with red-hot tips",
    Mane="uncommon +38% - swept-back blade mane with neon edges",
    Tentacles="uncommon +34% - four hooked abyss tentacles with glowing suckers",
    Halo="rare +50% - burning gold halo with sharp rays (Neon)",
    Cloud="rare +48% - rides a dark storm cloud with neon lightning",
    DragonWings="rare +55% - dark membrane dragon wings with bone claws",
    Flame="rare +50% - crown of sharp neon flames",
    FoxTails="epic +75% - three spirit-fox tails with cold blue flame tips",
    UnicornHorn="epic +85% - twisted crystal horn with a glowing core",
    AngelWings="epic +90% - armoured seraph wings with gold-edged blade feathers",
    Crown="legendary +110% - dark-gold crown of thorns with a burning gem",
)

TRAIT_INFO = dict(  # name: (slot, rarity, suggested income bonus %) - see models_mutants.TRAIT_INFO
    DevilTail=("tail", "common", 18), DemonHorns=("horns", "uncommon", 32), Mane=("spine", "uncommon", 38),
    Tentacles=("ground", "uncommon", 34), Halo=("halo", "rare", 50), Cloud=("ground", "rare", 48),
    DragonWings=("wings", "rare", 55), Flame=("hat", "rare", 50), FoxTails=("tail", "epic", 75),
    UnicornHorn=("forehead", "epic", 85), AngelWings=("wings", "epic", 90), Crown=("hat", "legendary", 110),
)
