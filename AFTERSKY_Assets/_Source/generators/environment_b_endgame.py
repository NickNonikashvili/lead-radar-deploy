"""AFTERSKY - endgame environment kits: Environment/The_Wound, Environment/Skyfall_Isles, Environment/Endless_Descent,
Environment/Starfall_Rifts and Environment/Sky (the broken moon, shooting stars).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_b_endgame.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_b_lib import *

WOUND = "Environment/The_Wound"
ISLES = "Environment/Skyfall_Isles"
DESC = "Environment/Endless_Descent"
RIFT = "Environment/Starfall_Rifts"
SKY = "Environment/Sky"

K.define_material("wd_rock", "stone", "3d3936")
K.define_material("wd_rock_scorch", "stone", "2a2726")
K.define_material("wd_starglass", "glass", "2b2a33", rough=0.08)
K.define_material("wd_concrete", "concrete", "5c5953")
K.define_material("sk_rock", "stone", "6a655d")
K.define_material("sk_rock_dark", "stone", "4a4641")
K.define_material("sk_concrete", "concrete", "6b6962")
K.define_material("sk_soil", "soil", "4a4034")
K.define_material("ed_stone", "stone", "3b3938")
K.define_material("ed_stone_light", "stone", "57534d")
K.define_material("ed_tile", "concrete", "4a4744")
K.define_material("ed_bronze", "metal", "6e5236", rough=0.45, tarnish=0.5)
K.define_material("rf_shard", "glass", "1c1b22", rough=0.05)
K.define_material("sky_moon", "stone", "a9a69e")
K.define_material("sky_moon_mare", "stone", "7d7a74")
K.define_material("sky_moon_core", "stone", "4f4c48")


def arc_map(objs, R):
    """Bend objects built along +Y onto an arc of radius R around the point (-R, 0) (crater centre lies at -X)."""
    for ob in objs:
        for v in ob.data.vertices:
            a = v.co.y / R
            rr = R + v.co.x
            v.co.x = rr * math.cos(a) - R
            v.co.y = rr * math.sin(a)
        ob.data.update()


# ================================================================================================
# THE WOUND
# ================================================================================================
def rim_segment(seed, L=36.0, H=12.0, name="", notes=""):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, TAU) for _ in range(4)]

    def h(x, y):
        e = max(0.0, 1 - (2 * y / L) ** 6)                       # ends fall off so segments overlap
        crest = 1.2 * math.sin(y * 0.25 + ph[0])
        v = x - crest
        prof = math.exp(-(v / 3.2) ** 2) if v < 0 else math.exp(-(v / 6.5) ** 2)   # steep inner (-X) face
        n = 0.12 * math.sin(y * 0.9 + ph[1]) * math.cos(x * 0.8 + ph[2])
        return H * prof * e * (0.85 + 0.15 * math.sin(y * 0.4 + ph[3])) + n * H * prof

    R = lambda t: 1.0 / math.sqrt((math.cos(t) / 10.5) ** 2 + (math.sin(t) / (L / 2 + 0.5)) ** 2)
    ridge = mound(lambda x, y, u: h(x, y), R, nr=22, nt=72, color="wd_rock", name="rim")
    noise_world(ridge, 0.35, scale=0.45, seed=seed)
    set_face_colors(ridge, ["wd_rock", "wd_starglass", "wd_rock_scorch"],
                    lambda c, n: 1 if (n.x < -0.45 and c.z > 1.0) else (2 if n.x < -0.1 else 0))
    parts = [ridge]
    for i in range(7):   # boulders on the crest and slopes
        y = rnd.uniform(-L / 2 + 4, L / 2 - 4)
        x = rnd.uniform(-2, 4)
        r = rnd.uniform(1.4, 3.0)
        parts.append(rock(r, loc=(x, y, max(0.3, h(x, y) - r * 0.5)), color=rnd.choice(("wd_rock", "wd_rock_scorch")), seed=seed * 10 + i,
                          jitter=0.3, scale=(1, 1.2, 0.8)))
    for i in range(6):   # glowing fissures running down the inner face
        y = rnd.uniform(-L / 2 + 5, L / 2 - 5)
        pts = []
        x = 0.5
        for k in range(7):
            x -= rnd.uniform(0.8, 1.3)
            y += rnd.uniform(-1.2, 1.2)
            pts.append((x, y, h(x, y) - 0.05))
        parts.append(tube(pts, [0.28 - 0.03 * k for k in range(7)], color="glow_whitegold", segs=6))
        for k in range(1, 6, 2):   # branch cracks
            b0 = pts[k]
            b1 = (b0[0] - rnd.uniform(0.5, 1.5), b0[1] + rnd.uniform(-2, 2), 0)
            parts.append(tube([b0, (b1[0], b1[1], h(b1[0], b1[1]) - 0.05)], [0.14, 0.05], color="glow_whitegold", segs=5))
    for i in range(5):   # thinner glowing veins on the crest and outer slope
        y = rnd.uniform(-L / 2 + 5, L / 2 - 5)
        pts = []
        x = rnd.uniform(-0.5, 1.0)
        for k in range(5):
            x += rnd.uniform(0.6, 1.2)
            y += rnd.uniform(-1.0, 1.0)
            pts.append((x, y, h(x, y) - 0.04))
        parts.append(tube(pts, [0.16, 0.14, 0.11, 0.08, 0.03], color="glow_whitegold", segs=5))
    arc_map(parts, 70.0)
    export(parts, name, WOUND, notes=notes, view=(-0.9, -1.2, 0.8), roblox="Anchored. The crater centre lies toward -X (radius ~70). _Glow mesh = Neon white-gold.")


def wound_crater_rim_segment_a():
    rim_segment(3, name="Wound_Crater_Rim_Segment_A",
                notes="Crater rim ridge, ~36 long on a 70-stud arc, 12 tall. Steep glassy inner face (-X) veined with glowing "
                      "white-gold fissures; ends taper so segments overlap around the crater.")


def wound_crater_rim_segment_b():
    rim_segment(8, L=34.0, H=15.0, name="Wound_Crater_Rim_Segment_B",
                notes="Taller crater rim ridge variant, ~34 long on a 70-stud arc, 15 tall, with heavier boulders and fissures.")


def wound_star_fused_rubble():
    parts = []
    rnd = random.Random(4)
    melt = mound(lambda x, y, u: 1.2 * (1 - u ** 1.8) + 0.2 * math.sin(x * 1.3) * math.cos(y), lambda t: 6.5 + 1.2 * math.sin(3 * t + 1) + 0.6 * math.sin(7 * t),
                 nr=8, nt=40, color="wd_starglass")
    parts.append(melt)
    for i in range(14):   # concrete slabs and chunks fused into the star-melt
        sz = (rnd.uniform(1.5, 4.0), rnd.uniform(1.0, 3.0), rnd.uniform(0.6, 1.5))
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(0, 5)
        parts.append(chunk(sz, loc=(math.cos(a) * r, math.sin(a) * r, rnd.uniform(0.6, 2.2)), rot=(rnd.uniform(-40, 40), rnd.uniform(-40, 40),
                                                                                                    rnd.uniform(0, 180)),
                           color=rnd.choice(("wd_concrete", "wd_concrete", "wd_rock_scorch")), seed=i))
    for i in range(10):
        a = rnd.uniform(0, TAU)
        parts.append(rebar((math.cos(a) * rnd.uniform(0, 4), math.sin(a) * rnd.uniform(0, 4), 1.5),
                           (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0.3, 1.2)), rnd.uniform(2, 4), seed=i))
    for i in range(8):   # glowing cracks in the fused glass
        a = rnd.uniform(0, TAU)
        p0 = Vector((math.cos(a) * 1.0, math.sin(a) * 1.0, 1.15))
        p1 = Vector((math.cos(a + rnd.uniform(-0.3, 0.3)) * 5.5, math.sin(a) * 5.5, 0.35))
        mid = p0.lerp(p1, 0.5) + Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0.25))
        parts.append(tube([tuple(p0), tuple(mid), tuple(p1)], [0.14, 0.1, 0.03], color="glow_whitegold", segs=5))
    export(parts, "Wound_Star_Fused_Rubble", WOUND,
           notes="Heap of old-world concrete and rebar melted together by star-fire into dark glass with glowing cracks, ~15 across, ~4 tall.",
           roblox="Anchored. Pivot bottom-centre. _Glow mesh = Neon.")


def fissure(paths, seed, name, notes):
    rnd = random.Random(seed)
    parts = []
    for pi, path in enumerate(paths):
        P = [Vector(p) for p in path]
        for i in range(len(P) - 1):
            a, b = P[i], P[i + 1]
            d = (b - a)
            L = d.length
            dn = d.normalized()
            side = Vector((-dn.y, dn.x, 0))
            w = 1.1 - 0.5 * (i / max(1, len(P) - 2)) if pi == 0 else 0.7 - 0.3 * i / max(1, len(P) - 2)
            for s in (-1, 1):   # rock lips
                c = (a + b) / 2 + side * s * (w + 0.9)
                lip = rock(1.0, loc=(c.x, c.y, 0.35), color=rnd.choice(("wd_rock", "wd_rock_scorch")), seed=seed * 50 + i * 2 + pi * 7 + (s > 0),
                           jitter=0.35, scale=(L * 0.6, 1.3, 0.7))
                ang = math.degrees(math.atan2(dn.y, dn.x))
                lip.data.transform(Matrix.Translation(-c))
                lip.data.transform(Matrix.Rotation(math.radians(ang), 4, 'Z'))
                lip.data.transform(Matrix.Translation(c))
                clamp_z(lip, 0.0)
                parts.append(lip)
                wall = box((L + 0.4, 0.3, 0.7), loc=tuple((a + b) / 2 + side * s * (w + 0.25) + Vector((0, 0, 0.3))), rot=(-s * 30, 0, ang),
                           color="wd_starglass")
                parts.append(wall)
        outline_l, outline_r = [], []
        for i, p in enumerate(P):
            dn = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
            side = Vector((-dn.y, dn.x, 0))
            w = (1.0 if pi == 0 else 0.6) * (1 - 0.55 * i / (len(P) - 1)) + 0.08
            outline_l.append(tuple((p + side * w * rnd.uniform(0.7, 1.2)).to_2d()))
            outline_r.append(tuple((p - side * w * rnd.uniform(0.7, 1.2)).to_2d()))
        parts.append(slab(outline_l + outline_r[::-1], 0.3, loc=(0, 0, 0.3), color="glow_whitegold"))
    export(parts, name, WOUND, notes=notes, roblox="Anchored. Pivot bottom-centre. _Glow mesh = Neon (add a PointLight for real light).")


def wound_glowing_fissure_straight():
    rnd = random.Random(2)
    path = [(rnd.uniform(-0.6, 0.6), -12 + i * 3.0, 0) for i in range(9)]
    fissure([path], 2, "Wound_Glowing_Fissure_Straight",
            "Glowing ground fissure ~24 long: jagged rock lips, glassy walls and a white-gold molten seam. Lay end to end.")


def wound_glowing_fissure_branch():
    rnd = random.Random(5)
    main = [(rnd.uniform(-0.5, 0.5), -11 + i * 2.75, 0) for i in range(9)]
    br = [(0.0, 0.5, 0)] + [(1.6 + i * 2.2, 2.0 + i * 1.8 + rnd.uniform(-0.4, 0.4), 0) for i in range(5)]
    fissure([main, br], 5, "Wound_Glowing_Fissure_Branch",
            "Y-shaped glowing fissure ~22 long with a branch toward +X/+Y. Pairs with the straight piece.")


def wound_crater_debris():
    parts = []
    rnd = random.Random(9)
    # twisted, scorched steel girders
    for i in range(3):
        pts = [(rnd.uniform(-6, 6), rnd.uniform(-6, 6), 0.4)]
        for k in range(3):
            p = pts[-1]
            pts.append((p[0] + rnd.uniform(-3, 3), p[1] + rnd.uniform(2, 4), p[2] + rnd.uniform(-0.2, 1.5)))
        g = tube(pts, 0.35, color="rust_dark", segs=4, smooth=3, flat=2.2)
        parts.append(g)
    # car door, tyre, traffic light housing, sign pole
    door = box((4.0, 0.3, 2.6), color="rust", bevel=0.2, segments=2)
    move(door, rot=(70, 10, 30), loc=(-4, 3, 0.8))
    parts.append(door)
    parts.append(box((2.4, 0.2, 1.0), loc=(-4, 3.4, 1.25), rot=(70, 10, 30), color="glass_dark"))
    tyre = lathe([(0.0, -0.4), (0.9, -0.4), (1.2, -0.3), (1.25, 0.0), (1.2, 0.3), (0.9, 0.4), (0.0, 0.4)], color="rubber", segs=20)
    move(tyre, rot=(80, 0, 20), loc=(4, -3, 0.5))
    parts.append(tyre)
    tl = box((1.2, 1.0, 3.2), color="iron", bevel=0.1)
    move(tl, rot=(0, 85, 15), loc=(1.5, 5, 0.6))
    parts.append(tl)
    for k in range(3):
        parts.append(cyl(0.38, 0.3, loc=(1.5 - 1.0 + k * 1.0, 4.5, 0.65), rot=(0, 90, 15), color="glass_dark", segs=12))
    parts.append(tube([(-1, -5, 0.2), (2, -4, 0.5), (5, -2.5, 2.5)], 0.12, color="steel_dark", segs=6, smooth=2))
    for i in range(12):
        sz = (rnd.uniform(0.5, 1.6), rnd.uniform(0.5, 1.6), rnd.uniform(0.3, 0.8))
        parts.append(chunk(sz, loc=(rnd.uniform(-7, 7), rnd.uniform(-7, 7), 0.3), rot=(rnd.uniform(-30, 30), 0, rnd.uniform(0, 180)),
                           color=rnd.choice(("wd_concrete", "wd_rock_scorch", "soot")), seed=i + 20))
    parts.append(mound(lambda x, y, u: 0.25 * (1 - u * u), lambda t: 7.5 + 0.8 * math.sin(3 * t), nr=4, nt=24, color="ash_dark"))
    for i in range(5):   # embers still glowing in the ash
        parts.append(ico(rnd.uniform(0.12, 0.22), loc=(rnd.uniform(-6, 6), rnd.uniform(-6, 6), 0.22), color="glow_ember", subdiv=1))
    export(parts, "Wound_Crater_Debris", WOUND,
           notes="Scorched old-world debris field ~16 across: twisted girders, a car door, a tyre, a fallen traffic light, rubble, embers.",
           roblox="Anchored. Pivot bottom-centre.")


# ================================================================================================
# SKYFALL ISLES
# ================================================================================================
def isle_body(R, depth, seed, color="sk_rock"):
    rnd = random.Random(seed)
    b = rock(R, color=color, seed=seed, subdiv=4, jitter=0.22)
    top = R * 0.18
    for v in b.data.vertices:
        if v.co.z > top:
            v.co.z = top + 0.15 * math.sin(v.co.x * 0.7 + seed) * math.cos(v.co.y * 0.6)
        elif v.co.z < 0:
            t = min(1.0, -v.co.z / R)
            v.co.z *= depth / R
            k = 1 - 0.65 * t ** 1.3
            v.co.x *= k
            v.co.y *= k
    b.data.update()
    noise_world(b, R * 0.06, scale=0.8 / R ** 0.5, seed=seed)
    return b, top


def isle_dressing(R, depth, top, seed, items):
    rnd = random.Random(seed)
    out = []
    out.append(mound(lambda x, y, u: 0.35 * (1 - u * u), lambda t: R * 0.82 * (1 + 0.1 * math.sin(3 * t + seed)), nr=5, nt=32, color="sk_soil",
                     base=top - 0.2))
    if "road" in items:   # fused slab of highway
        o = jag([(-R * 0.7, -R * 0.28), (R * 0.6, -R * 0.32), (R * 0.65, R * 0.22), (-R * 0.6, R * 0.3)], R * 0.04, seed)
        rd = slab(o, 0.8, loc=(0, 0, top + 0.3), rot=(0, 3, 12), color="asphalt")
        out.append(rd)
        for k in range(-3, 4):
            out.append(box((R * 0.12, 0.25, 0.05), loc=(k * R * 0.18, 0, top + 0.72), rot=(0, 3, 12), color="paint_white"))
    if "building" in items:   # corner of a building
        bx, by = -R * 0.35, R * 0.3
        hgt = R * 0.7
        out.append(box((R * 0.55, 0.8, hgt), loc=(bx, by + R * 0.27, top + hgt / 2), color="sk_concrete", bevel=0.08))
        out.append(box((0.8, R * 0.55, hgt * 0.75), loc=(bx - R * 0.27, by, top + hgt * 0.375), color="sk_concrete", bevel=0.08))
        for k in range(int(hgt / 3.5)):
            out.append(box((R * 0.12, 0.3, 1.6), loc=(bx + R * 0.05, by + R * 0.27 - 0.45, top + 2.2 + k * 3.5), color="soot"))
        for k in range(5):
            out.append(rebar((bx + rnd.uniform(-2, 2), by + R * 0.27, top + hgt), (rnd.uniform(-0.3, 0.3), 0, 1), rnd.uniform(1, 2.5), seed=k))
    if "lamp" in items:
        lx, ly = R * 0.45, -R * 0.15
        out.append(tube([(lx, ly, top), (lx, ly, top + 9), (lx + 1.2, ly, top + 10.2), (lx + 2.2, ly, top + 10.0)], 0.16, color="steel", segs=8, smooth=2))
        out.append(box((1.4, 0.6, 0.3), loc=(lx + 2.4, ly, top + 9.85), color="steel_dark"))
    # star-gravity crystals glinting in the underside
    for i in range(int(4 + R / 3)):
        a = rnd.uniform(0, TAU)
        z = -rnd.uniform(0.2, 0.75) * depth
        rr = R * (1 - 0.65 * min(1, -z / depth * R / R) ** 1.3) * 0.62
        c = cone(rnd.uniform(0.3, 0.6), rnd.uniform(1.0, 2.2), color="glow_stardust", segs=5)
        orient(c, (math.cos(a), math.sin(a), -0.4), loc=(math.cos(a) * rr, math.sin(a) * rr, z))
        out.append(c)
    # dangling roots, cables and rebar under the island
    for i in range(int(5 + R / 2)):
        a = rnd.uniform(0, TAU)
        r0 = rnd.uniform(0.2, 0.6) * R
        z0 = -depth * rnd.uniform(0.15, 0.5)
        L = rnd.uniform(2, 6)
        out.append(tube([(math.cos(a) * r0, math.sin(a) * r0, z0 + 0.5), (math.cos(a) * r0 * 1.05, math.sin(a) * r0 * 1.05, z0 - L * 0.5),
                         (math.cos(a) * r0 * 1.1 + 0.4, math.sin(a) * r0 * 1.1, z0 - L)], [0.18, 0.12, 0.04],
                        color=rnd.choice(("bark_dark", "rubber", "rust")), segs=5, smooth=2))
    for i in range(int(3 + R / 6)):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(0.3, 0.75) * R
        out.append(rock(rnd.uniform(0.4, 1.2), loc=(math.cos(a) * r, math.sin(a) * r, top + 0.2), color="sk_rock_dark", seed=seed + i,
                        flat_bottom=True, scale=(1, 1, 0.6)))
    return out


def floating_isle(R, depth, seed, items, name, notes):
    body, top = isle_body(R, depth, seed)
    parts = [body] + isle_dressing(R, depth, top, seed, items)
    export(parts, name, ISLES, origin="center", notes=notes,
           roblox="Anchored, floating. Pivot at the centre. Bob slowly with a script if wanted. _Glow = faint stardust crystals.")


def skyfall_floating_isle_small():
    floating_isle(5.5, 7.0, 2, ("lamp",), "Skyfall_Floating_Isle_Small",
                  "Small floating debris island ~12 across, ~9 deep: rock with a mossy soil cap, a bent street lamp and dangling roots.")


def skyfall_floating_isle_medium():
    floating_isle(11.0, 12.0, 5, ("road", "lamp"), "Skyfall_Floating_Isle_Medium",
                  "Medium floating island ~24 across: rock fused with a slab of old highway (lane marks) and a street lamp.")


def skyfall_floating_isle_large():
    floating_isle(17.5, 18.0, 9, ("road", "building"), "Skyfall_Floating_Isle_Large",
                  "Large floating island ~38 across, ~30 tall: rock, a fused road slab and the corner of a ruined building with rebar.")


def skyfall_floating_road_chunk():
    parts = []
    L, W = 30.0, 14.0
    o = [(-W / 2, -L / 2 + 1.5), (-W / 4, -L / 2 - 0.5), (W / 6, -L / 2 + 1.0), (W / 2, -L / 2), (W / 2, L / 2 - 1.0), (W / 5, L / 2 + 0.5),
         (-W / 5, L / 2 - 1.5), (-W / 2, L / 2)]
    deck = slab(jag(o, 0.4, 3), 1.8, loc=(0, 0, 0.9), color="sk_concrete")
    top = slab(jag([(x * 0.97, y * 0.97) for x, y in o], 0.3, 4), 0.3, loc=(0, 0, 1.95), color="asphalt")
    parts += [deck, top]
    for y in range(-12, 13, 6):
        parts.append(box((0.3, 3.5, 0.05), loc=(0, y, 2.12), color="paint_yellow"))
    for x in (-W / 2 + 0.6,):
        for y in range(-13, 14, 4):
            parts.append(box((0.25, 0.25, 1.6), loc=(x, y, 2.9), color="steel_dark"))
        parts.append(box((0.15, 26, 0.6), loc=(x - 0.15, 0, 3.4), color="steel"))
    rnd = random.Random(6)
    for i in range(14):
        y = rnd.choice((-1, 1)) * (L / 2 - rnd.uniform(0, 1.0))
        parts.append(rebar((rnd.uniform(-W / 2 + 1, W / 2 - 1), y, rnd.uniform(0.3, 1.6)), (0, math.copysign(1, y), rnd.uniform(-0.4, 0.3)),
                           rnd.uniform(1.2, 3.0), seed=i))
    body, ttop = isle_body(9.0, 13.0, 12, color="sk_rock")
    move(body, loc=(1.0, 2.0, -ttop + 0.2))
    parts.append(body)
    for i in range(5):
        c = cone(rnd.uniform(0.3, 0.6), rnd.uniform(1.2, 2.0), color="glow_stardust", segs=5)
        a = rnd.uniform(0, TAU)
        orient(c, (math.cos(a), math.sin(a), -0.5), loc=(1 + math.cos(a) * 5, 2 + math.sin(a) * 5, -5))
        parts.append(c)
    for p in parts:
        move(p, rot=(6, -4, 0))
    export(parts, "Skyfall_Floating_Road_Chunk", ISLES, origin="center",
           notes="Snapped span of highway (14 wide, ~30 long along Y) with guardrail and rebar, fused onto a floating rock. Tilted ~7 deg.",
           roblox="Anchored, floating. Pivot at the centre.")


def skyfall_updraft_column_emitter():
    parts = []
    rnd = random.Random(3)
    for i in range(12):   # ring of fused rock and debris
        a = TAU * i / 12 + rnd.uniform(-0.1, 0.1)
        parts.append(rock(rnd.uniform(1.4, 2.2), loc=(math.cos(a) * 6.5, math.sin(a) * 6.5, 0.6), color=rnd.choice(("sk_rock", "sk_rock_dark")),
                          seed=i, flat_bottom=True, scale=(1.3, 1.0, 0.8), jitter=0.3))
    parts.append(revolve([(4.4, 0.0), (6.4, 0.0), (6.2, 0.6), (4.6, 0.8)], segs=40, color="sk_rock_dark", hard=False))
    parts.append(cyl(4.5, 0.3, loc=(0, 0, 0.15), color="soot", segs=40))
    for i in range(9):   # iron grate over the vent
        parts.append(box((0.25, 8.6 * math.sqrt(max(0.0, 1 - ((i - 4) / 4.6) ** 2)), 0.25), loc=(-4 + i, 0, 0.55), color="rust"))
    parts.append(torus(4.3, 0.18, loc=(0, 0, 0.45), color="glow_stardust", seg=48, seg2=6))
    for k in range(3):   # spiral glow ribbons rising from the vent (shows the updraft)
        pts = []
        for j in range(25):
            t = j / 24
            a = TAU * (k / 3 + t * 1.3)
            r = 3.6 - 1.4 * t
            pts.append((math.cos(a) * r, math.sin(a) * r, 0.7 + t * 12))
        parts.append(tube(pts, [0.16 * (1 - 0.8 * (j / 24)) + 0.02 for j in range(25)], color="glow_silverblue", segs=5, flat=0.35))
    export(parts, "Skyfall_Updraft_Column_Emitter", ISLES,
           notes="Updraft vent ~17 across: rock ring, iron grate, glowing stardust rim and three rising spiral ribbons (~13 tall). Put the "
                 "updraft force volume and particle emitter above the grate.", roblox="Anchored. Pivot bottom-centre. Glow meshes = Neon.")


def skyfall_grapple_anchor_point():
    parts = []
    parts.append(rock(2.2, loc=(0, 0, 1.0), color="sk_rock", seed=4, flat_bottom=True, scale=(1.1, 1.0, 0.9), jitter=0.25))
    parts.append(cyl(1.1, 0.35, loc=(0, 0, 2.3), color="iron", segs=8))
    for i in range(6):
        a = TAU * i / 6
        parts.append(cyl(0.14, 0.2, loc=(math.cos(a) * 0.85, math.sin(a) * 0.85, 2.52), color="steel_dark", segs=6))
    parts.append(cyl(0.3, 0.9, loc=(0, 0, 2.85), color="iron", segs=10))
    parts.append(torus(0.75, 0.2, rot=(90, 0, 0), loc=(0, 0, 3.95), color="iron", seg=24, seg2=8))
    parts.append(torus(1.25, 0.06, rot=(90, 0, 0), loc=(0, 0, 3.95), color="glow_silverblue", seg=32, seg2=5))
    parts.append(torus(1.35, 0.05, loc=(0, 0, 2.6), color="glow_silverblue", seg=32, seg2=5))
    export(parts, "Skyfall_Grapple_Anchor_Point", ISLES,
           notes="Forged iron eye-bolt on a bolted plate set into a rock knob (~4.5 tall), ringed with a thin silver-blue marker so players "
                 "can spot grapple points. Grapple target = the eye centre (0, 0, 3.95 above pivot).",
           roblox="Anchored. Pivot bottom-centre. Tag the eye as a grapple target. Glow = Neon.")


def chain_link(loc, rot, color="rust"):
    l = torus(1.25, 0.38, color=color, seg=20, seg2=8, scale=(1.55, 1.0, 1.0))
    move(l, rot=rot, loc=loc)
    return l


def skyfall_chain_span_segment():
    parts = []
    n = 7
    pitch = 3.35
    for i in range(n):
        y = (i - (n - 1) / 2) * pitch
        parts.append(chain_link((0, y, -0.02 * ((i - 3) ** 2)), (0, 90 if i % 2 else 0, 90)))
    export(parts, "Skyfall_Chain_Span_Segment", ISLES, origin="center",
           notes=f"Seven giant rusted chain links (~{n * pitch + 1.5:.0f} long along Y, link pitch {pitch}). Chain segments end to end "
                 "between islands (alternate links are rotated 90 deg; join with a 1-link overlap).", roblox="Anchored. Walkable/climbable chain.")


def skyfall_chain_mooring_bracket():
    parts = []
    parts.append(rock(3.0, loc=(0, 0, 1.6), color="sk_rock_dark", seed=7, flat_bottom=True, scale=(1.2, 1.0, 0.9), jitter=0.25))
    parts.append(box((3.6, 0.8, 3.6), loc=(0, -2.6, 2.6), color="iron", bevel=0.12))
    for (x, z) in ((-1.4, 1.2), (1.4, 1.2), (-1.4, 4.0), (1.4, 4.0)):
        parts.append(cyl(0.25, 0.4, loc=(x, -3.05, z), rot=(90, 0, 0), color="steel_dark", segs=6))
    for sx in (-1, 1):
        parts.append(box((0.5, 1.4, 1.6), loc=(sx * 0.9, -3.6, 2.6), color="iron", bevel=0.06))
    parts.append(cyl(0.3, 2.6, loc=(0, -3.9, 2.6), rot=(0, 90, 0), color="steel", segs=10))
    parts.append(torus(0.95, 0.32, arc=200, rot=(90, 90, 0), loc=(0, -4.6, 2.6), color="rust", seg=16, seg2=8))
    parts.append(chain_link((0, -7.4, 2.6), (0, 90, 90)))
    parts.append(chain_link((0, -10.7, 2.6), (0, 0, 90)))
    export(parts, "Skyfall_Chain_Mooring_Bracket", ISLES,
           notes="Bolted iron mooring plate and shackle on a rock chunk, with the first two links of a giant chain heading -Y. Embed in an "
                 "island side and continue with Skyfall_Chain_Span_Segment.", roblox="Anchored. Pivot bottom-centre.")


# ================================================================================================
# ENDLESS DESCENT
# ================================================================================================
def descent_floor_slab():
    parts = []
    S = 32.0
    parts.append(box((S, S, 1.6), loc=(0, 0, 0.8), color="ed_stone", bevel=0.1))
    rnd = random.Random(1)
    n = 8
    t = S / n
    for i in range(n):
        for j in range(n):
            x, y = -S / 2 + t / 2 + i * t, -S / 2 + t / 2 + j * t
            if max(abs(x), abs(y)) > S / 2 - 1:
                continue
            col = "ed_tile" if (i + j) % 2 else "ed_stone_light"
            parts.append(box((t - 0.12, t - 0.12, 0.35), loc=(x, y, 1.75 + rnd.uniform(-0.04, 0.04)),
                             rot=(rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0), color=col, bevel=0.06, segments=1))
    parts.append(revolve([(5.6, 1.7), (6.6, 1.7), (6.6, 2.05), (5.6, 2.05)], segs=48, color="ed_bronze"))
    parts.append(revolve([(2.0, 1.7), (2.6, 1.7), (2.6, 2.02), (2.0, 2.02)], segs=32, color="ed_bronze"))
    for k in range(10):
        a = TAU * k / 10
        parts.append(box((0.25, 3.0, 0.3), loc=(math.cos(a) * 4.1, math.sin(a) * 4.1, 1.86), rot=(0, 0, math.degrees(a) + 90), color="ed_bronze"))
    for side in range(4):   # border trim
        b = box((S, 1.0, 0.45), loc=(0, -S / 2 + 0.5, 1.8), color="ed_stone", bevel=0.06, segments=1)
        move(b, rot=(0, 0, side * 90))
        parts.append(b)
    for i in range(6):
        parts.append(chunk((rnd.uniform(0.4, 1.0),) * 2 + (0.3,), loc=(rnd.uniform(-14, 14), rnd.uniform(-14, 14), 2.1), color="ed_stone", seed=i))
    export(parts, "Descent_Floor_Slab", DESC,
           notes=f"Tower floor module {S}x{S}, walking surface at z~1.95: checker stone tiles, border trim, a bronze inlaid ring. Tile on a "
                 "32-stud grid.", roblox="Anchored. Pivot bottom-centre.")


def _descent_wall(L, H, T, door=False):
    parts = []
    parts.append(box((L, T + 0.6, 1.2), loc=(0, 0, 0.6), color="ed_stone", bevel=0.06, segments=1))            # plinth
    parts.append(box((L, T + 0.8, 1.4), loc=(0, 0, H - 0.7), color="ed_stone", bevel=0.06, segments=1))        # cornice
    if door:
        dw, dh = 8.0, 12.0
        parts.append(box(((L - dw) / 2, T, H - 2.6), loc=(-(L + dw) / 4, 0, 1.2 + (H - 2.6) / 2), color="ed_stone_light", bevel=0.05, segments=1))
        parts.append(box(((L - dw) / 2, T, H - 2.6), loc=((L + dw) / 4, 0, 1.2 + (H - 2.6) / 2), color="ed_stone_light", bevel=0.05, segments=1))
        # arch: voussoir blocks
        nv = 9
        for k in range(nv):
            a0 = math.pi * k / nv
            a1 = math.pi * (k + 1) / nv
            st = revolve([(dw / 2, -T / 2 - 0.15), (dw / 2 + 1.4, -T / 2 - 0.15), (dw / 2 + 1.4, T / 2 + 0.15), (dw / 2, T / 2 + 0.15)],
                         math.degrees(a0) + 0.6, math.degrees(a1) - 0.6, segs=3, color="ed_stone", hard=True)
            move(st, rot=(90, 0, 0), loc=(0, 0, dh - dw / 2))
            parts.append(st)
        top = dh   # infill above the arch (overlaps the voussoirs, closes the spandrels)
        parts.append(box((dw + 2.8, T, H - 1.4 - top), loc=(0, 0, top + (H - 1.4 - top) / 2), color="ed_stone_light"))
        parts.append(box((dw, 0.6, 0.4), loc=(0, 0, 1.0), color="ed_bronze"))   # threshold
    else:
        parts.append(box((L, T, H - 2.6), loc=(0, 0, 1.2 + (H - 2.6) / 2), color="ed_stone_light", bevel=0.05, segments=1))
        for x in (-L / 4 - 1.5, L / 4 + 1.5):   # recessed panels
            parts.append(box((L / 2 - 7, 0.3, H - 6), loc=(x, -T / 2 - 0.05, H / 2), color="ed_stone", bevel=0.05, segments=1))
            parts.append(box((L / 2 - 8, 0.3, H - 7), loc=(x, -T / 2 - 0.2, H / 2), color="ed_tile", bevel=0.04, segments=1))
        parts.append(box((3.0, 0.3, 1.8), loc=(0, -T / 2 - 0.15, H * 0.62), color="ed_bronze", bevel=0.05, segments=1))   # blank floor plaque
        # iron sconce with a small flame (one of the few lights that still burn)
        parts.append(box((0.5, 0.8, 0.5), loc=(0, -T / 2 - 0.4, H * 0.42), color="iron"))
        parts.append(lathe([(0.0, 0.0), (0.6, 0.15), (0.7, 0.5), (0.0, 0.4)], loc=(0, -T / 2 - 1.0, H * 0.42 + 0.2), color="iron", segs=12))
        parts.append(cone(0.35, 1.0, loc=(0, -T / 2 - 1.0, H * 0.42 + 1.05), color="glow_fire", segs=8))
    for x in (-L / 2 + 1.0, L / 2 - 1.0) + ((0.0,) if not door else ()):
        if door and abs(x) < 1:
            continue
        parts.append(box((2.0, T + 1.0, H - 2.4), loc=(x, 0, H / 2), color="ed_stone", bevel=0.08, segments=1))   # pilasters
        parts.append(box((2.6, T + 1.4, 0.8), loc=(x, 0, H - 2.0), color="ed_stone_light", bevel=0.05, segments=1))
    return [p for p in parts if p is not None]


def descent_wall_segment():
    export(_descent_wall(32.0, 18.0, 2.0), "Descent_Wall_Segment", DESC,
           notes="Tower wall module 32 long x 18 tall x 2 thick: plinth, pilasters, recessed panels, cornice, a blank bronze floor plaque "
                 "and a burning iron sconce (-Y face). Sits on the floor slab edge.", roblox="Anchored. Pivot bottom-centre. Flame = Neon (add a PointLight).")


def descent_wall_doorway():
    export(_descent_wall(32.0, 18.0, 2.0, door=True), "Descent_Wall_Doorway", DESC,
           notes="Tower wall module 32x18 with an 8-wide, 12-tall round-arched doorway. Same grid as Descent_Wall_Segment.",
           roblox="Anchored. Pivot bottom-centre.")


def descent_stairwell():
    parts = []
    H, Rin, Rout = 18.0, 1.6, 7.0
    nsteps = 24
    parts.append(cyl(Rin + 0.1, H + 1.0, loc=(0, 0, (H + 1.0) / 2), color="ed_stone", segs=20))
    for i in range(nsteps):
        a0 = 360 * i / nsteps * 1.0
        z = H - (i + 1) * (H / nsteps)
        st = revolve([(Rin, z), (Rout, z), (Rout, z + 0.5), (Rin, z + 0.5)], a0, a0 + 360 / nsteps + 2, segs=3,
                     color="ed_stone_light" if i % 2 else "ed_tile")
        parts.append(st)
        a = math.radians(a0 + 7)
        parts.append(cyl(0.1, 3.2, loc=(math.cos(a) * (Rout - 0.3), math.sin(a) * (Rout - 0.3), z + 2.1), color="iron", segs=6))
    rail = []
    for i in range(nsteps * 2 + 1):
        t = i / (nsteps * 2)
        a = math.radians(360 * t + 7)
        rail.append((math.cos(a) * (Rout - 0.3), math.sin(a) * (Rout - 0.3), H - t * H + 3.2 - (H / nsteps) * 0.5))
    parts.append(tube(rail, 0.12, color="iron", segs=6))
    parts.append(revolve([(Rout, H - 0.0), (Rout + 1.0, H), (Rout + 1.0, H + 0.6), (Rout, H + 0.6)], segs=40, color="ed_stone"))   # landing ring
    for side in range(4):   # square frame that fits a 16x16 hole in the floor grid
        b = box((16.0, 1.0, 1.0), loc=(0, -7.5, H + 0.5), color="ed_stone", bevel=0.06, segments=1)
        move(b, rot=(0, 0, side * 90))
        parts.append(b)
    export(parts, "Descent_Stairwell", DESC,
           notes=f"Spiral stair module descending one floor ({H} studs): 24 steps around a central column, iron railing, square 16x16 "
                 "frame at the top. Place under a 16x16 opening; stack to keep going down.", roblox="Anchored. Pivot bottom-centre.")


def descent_warden_gate():
    parts = []
    W, H, T = 30.0, 24.0, 4.0
    for sx in (-1, 1):   # pillars of stacked blocks
        for k in range(6):
            z = k * 3.4
            parts.append(box((4.6 - (k % 2) * 0.4, T + 1.0, 3.3), loc=(sx * (W / 2 - 2.3), 0, z + 1.65), color="ed_stone" if k % 2 else "ed_stone_light",
                             bevel=0.12, segments=1))
        parts.append(box((5.4, T + 1.6, 1.2), loc=(sx * (W / 2 - 2.3), 0, 20.9), color="ed_stone", bevel=0.08, segments=1))
        parts.append(lathe([(1.6, 0), (1.6, 0.4), (1.0, 0.8), (1.2, 1.6), (0.0, 1.8)], loc=(sx * (W / 2 - 2.3), 0, 21.5), color="ed_bronze", segs=16))
        parts.append(cone(0.5, 1.4, loc=(sx * (W / 2 - 2.3), 0, 24.0), color="glow_fire", segs=8))
    parts.append(box((W, T + 1.2, 2.6), loc=(0, 0, 19.5), color="ed_stone", bevel=0.1))
    parts.append(box((W - 6, T, 2.2), loc=(0, 0, 17.2), color="ed_stone_light", bevel=0.08))
    for sx in (-1, 1):   # the two iron door leaves (closed)
        cx = sx * (W / 2 - 4.6) / 2
        dw = W / 2 - 4.6
        parts.append(box((dw - 0.1, 1.0, 16.0), loc=(cx, 0, 8.1), color="iron", bevel=0.1))
        for z in (2.5, 8.0, 13.5):
            parts.append(box((dw - 0.3, 0.4, 0.8), loc=(cx, -0.6, z), color="steel_dark", bevel=0.05, segments=1))
            for k in range(5):
                parts.append(sphere(0.18, loc=(cx - dw / 2 + 1.0 + k * (dw - 2) / 4, -0.85, z), color="steel_dark", segs=8, rings=5))
        parts.append(torus(0.7, 0.12, rot=(90, 0, 0), loc=(sx * 1.2, -0.75, 7.0), color="ed_bronze", seg=16, seg2=6))
    # the Warden sigil split across both leaves
    parts.append(cyl(3.0, 0.3, loc=(0, -0.6, 9.5), rot=(90, 0, 0), color="ed_bronze", segs=40))
    parts.append(torus(2.6, 0.12, rot=(90, 0, 0), loc=(0, -0.8, 9.5), color="glow_whitegold", seg=48, seg2=6))
    for k in range(10):
        a = TAU * k / 10
        parts.append(box((0.18, 0.15, 1.6), loc=(math.cos(a) * 1.4, -0.8, 9.5 + math.sin(a) * 1.4), rot=(0, -math.degrees(a) + 90, 0),
                         color="glow_whitegold"))
    parts.append(box((0.12, 0.3, 16.0), loc=(0, -0.55, 8.1), color="soot"))   # seam between the leaves
    parts.append(box((W, T + 2.0, 0.6), loc=(0, 0, 0.3), color="ed_stone", bevel=0.06))
    export(parts, "Descent_Warden_Gate", DESC,
           notes=f"The gate that appears every 10 floors: {W} wide x {H + 1} tall, block pillars with bronze braziers, two iron door leaves "
                 "(16 tall) sealed by a glowing white-gold Warden sigil. Fits a 32-stud wall bay.",
           roblox="Anchored. Pivot bottom-centre. Script the leaves open (split at x=0). Glow = Neon.")


def descent_depth_lord_arena_centrepiece():
    parts = []
    for k, (r, z) in enumerate(((18.0, 0.0), (14.5, 1.0), (11.0, 2.0))):   # tiered dais
        parts.append(revolve([(0.5, z), (r, z), (r, z + 1.0), (0.5, z + 1.0)], segs=64, color="ed_stone" if k % 2 == 0 else "ed_stone_light"))
        parts.append(torus(r - 0.2, 0.12, loc=(0, 0, z + 1.02), color="ed_bronze", seg=64, seg2=5))
    rnd = random.Random(5)
    for i in range(8):   # ring of broken obelisks
        a = TAU * (i + 0.5) / 8
        h = rnd.uniform(5, 11)
        ob = lathe([(1.0, 0), (1.0, 0.5), (0.8, 0.7), (0.7, h)], color="ed_stone", segs=4)
        move(ob, rot=(0, 0, 45), loc=(math.cos(a) * 16.2, math.sin(a) * 16.2, 1.0))
        parts.append(ob)
        parts.append(rock(0.9, loc=(math.cos(a) * 16.2, math.sin(a) * 16.2, h + 1.0), color="ed_stone", seed=i, scale=(1, 1, 0.5), subdiv=2))
    # central spire with five faces (one per Depth Lord), white-gold seams, and a void pool around its foot
    sp = lathe([(3.2, 3.0), (3.2, 4.0), (2.4, 4.6), (1.8, 13.0), (0.0, 15.5)], color="ed_stone", segs=5)
    parts.append(sp)
    for k in range(5):
        a = TAU * k / 5
        p0 = (math.cos(a) * 2.45, math.sin(a) * 2.45, 4.6)
        p1 = (math.cos(a) * 1.85, math.sin(a) * 1.85, 12.9)
        parts.append(tube([p0, p1], 0.09, color="glow_whitegold", segs=5))
        parts.append(box((1.2, 0.3, 1.6), loc=(math.cos(a + TAU / 10) * 2.25, math.sin(a + TAU / 10) * 2.25, 7.5),
                         rot=(0, 0, math.degrees(a + TAU / 10) + 90), color="ed_bronze"))
    parts.append(revolve([(3.4, 2.98), (6.5, 2.98), (6.5, 3.05), (3.4, 3.05)], segs=48, color="void", hard=False))
    parts.append(torus(6.6, 0.1, loc=(0, 0, 3.06), color="glow_void_edge", seg=64, seg2=5))
    for i in range(6):   # crown pedestals for the Depth Lord Crown drop
        pass
    parts.append(lathe([(0.9, 3.0), (0.9, 3.3), (0.5, 3.6), (0.45, 5.2), (0.9, 5.5), (0.9, 5.7)], loc=(0, -8.5, 0), color="ed_bronze", segs=12))
    for sx in (-1, 1):   # stairs up the dais on -Y
        pass
    for k in range(3):
        parts.append(box((6.0, 1.6, 1.0), loc=(0, -18.6 - 0.0 + k * 3.5 + 0.8, 0.5 + k * 1.0), color="ed_stone_light", bevel=0.05, segments=1))
    export(parts, "Descent_Depth_Lord_Arena_Centrepiece", DESC,
           notes="Depth Lord arena centrepiece (every 100 floors): 36-wide tiered dais, ring of broken obelisks, a five-faced spire with "
                 "white-gold seams over a black void pool (thin white edge), and a bronze pedestal for the Depth Lord Crown (at -Y).",
           roblox="Anchored. Pivot bottom-centre. Glow meshes = Neon; the void ring stays unlit black.")


# ================================================================================================
# STARFALL RIFTS
# ================================================================================================
def rift_outline(h, w, seed, n=26, jag_amt=0.35):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        t = TAU * i / n
        x = math.sin(t) * w / 2 * (abs(math.sin(t)) ** 0.2)
        z = math.cos(t) * h / 2
        r = 1 + rnd.uniform(-jag_amt, jag_amt) * (0.4 + 0.6 * abs(math.sin(t)))
        pts.append((x * r, z * (1 + rnd.uniform(-0.06, 0.06))))
    return pts


def offset_outline(pts, d):
    out = []
    n = len(pts)
    for i in range(n):
        p0, p1, p2 = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[(i + 1) % n])
        t = (p2 - p0).normalized()
        nrm = Vector((t.y, -t.x))
        out.append(tuple(p1 + nrm * d))
    return out


def rift_tear(h, w, seed, name, notes):
    parts = []
    o = rift_outline(h, w, seed)
    core = slab(o, 0.9, rot=(90, 0, 0), color="void")
    for v in core.data.vertices:   # lens-shaped: thicker in the middle
        r = math.sqrt((v.co.x / (w / 2)) ** 2 + (v.co.z / (h / 2)) ** 2)
        v.co.y *= max(0.25, 1.4 - r)
    core.data.update()
    parts.append(core)
    rim = slab(offset_outline(o, -0.28), 0.35, rot=(90, 0, 0), color="glow_void_edge")
    parts.append(rim)
    rnd = random.Random(seed)
    # silver-blue cracks splitting the air around the tear
    for i in range(14):
        k = rnd.randrange(len(o))
        p = Vector((o[k][0], 0, o[k][1]))
        d = Vector((p.x, 0, p.z)).normalized()
        pts = [p]
        for j in range(3):
            d = (d + Vector((rnd.uniform(-0.6, 0.6), 0, rnd.uniform(-0.6, 0.6)))).normalized()
            pts.append(pts[-1] + d * rnd.uniform(0.6, 1.6) * (1 - j * 0.2))
        parts.append(tube([tuple(q) for q in pts], [0.09, 0.07, 0.05, 0.02], color="glow_silverblue", segs=4))
    for i in range(10):   # splinters of broken sky drifting around it
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(0.6, 1.0)
        s = slab([(0, 0), (rnd.uniform(0.3, 0.7), 0.1), (0.1, rnd.uniform(0.6, 1.4))], 0.08, color="rf_shard")
        move(s, rot=(rnd.uniform(0, 360), rnd.uniform(0, 360), rnd.uniform(0, 360)),
             loc=(math.sin(a) * (w / 2 + 1.5) * r, rnd.uniform(-1.2, 1.2), math.cos(a) * (h / 2 + 1.0) * r))
        parts.append(s)
        parts.append(dup(s, scale=(1.08, 1.0, 1.08), color="glow_void_edge")) if i % 3 == 0 else None
    parts = [p for p in parts if p is not None]
    export(parts, name, RIFT, origin="center", notes=notes,
           roblox="Anchored, floating. Pivot at the centre. Void core = matte black; _Glow meshes = Neon (white edge, silver-blue cracks).")


def starfall_rift_tear():
    rift_tear(14.0, 6.5, 3, "Starfall_Rift_Tear",
              "A tear in the air ~14 tall x 7 wide: a jagged lens of black void with a thin white edge, silver-blue cracks spreading "
              "into the air and drifting splinters. Faces -Y/+Y; the core is the entry trigger.")


def starfall_rift_tear_small():
    rift_tear(6.0, 3.2, 8, "Starfall_Rift_Tear_Small",
              "Small or closing rift ~6 tall: same void core, white edge and silver-blue cracks.")


def starfall_rift_debris_cluster():
    parts = []
    rnd = random.Random(12)
    for i in range(9):
        a = TAU * i / 9 + rnd.uniform(-0.2, 0.2)
        r = rnd.uniform(3, 7)
        c = (math.cos(a) * r, math.sin(a) * r, rnd.uniform(-3, 3))
        rk = rock(rnd.uniform(0.8, 1.8), loc=c, color=rnd.choice(("wd_rock", "rf_shard", "wd_rock_scorch")), seed=i + 30, jitter=0.4,
                  scale=(1, 0.7, 1.5), subdiv=2)
        move(rk, rot=(0, 0, 0))
        parts.append(rk)
        # void heart and white edge where the rock was torn from somewhere else
        parts.append(ico(rnd.uniform(0.35, 0.6), loc=(c[0] - math.cos(a) * 0.6, c[1] - math.sin(a) * 0.6, c[2]), color="void", subdiv=1))
        parts.append(torus(rnd.uniform(0.6, 0.9), 0.04, loc=(c[0] - math.cos(a) * 0.6, c[1] - math.sin(a) * 0.6, c[2]), rot=(90, 0, math.degrees(a) + 90),
                           color="glow_void_edge", seg=16, seg2=4))
        for k in range(2):
            p0 = Vector(c)
            d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized()
            parts.append(tube([tuple(p0 + d * 0.8), tuple(p0 + d * 1.8)], [0.06, 0.02], color="glow_silverblue", segs=4))
    export(parts, "Starfall_Rift_Debris_Cluster", RIFT, origin="center",
           notes="Ring of torn rock and black-glass shards floating around a rift (~15 across), each with a void heart edged in white "
                 "and silver-blue sparks. Spin slowly around the rift.", roblox="Anchored, floating. Pivot at the centre.")


# ================================================================================================
# SKY
# ================================================================================================
def moon_fragment(a0, a1, seed, tilt, name, notes, R=20.0):
    rnd = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1.0)
    craters = []
    crnd = random.Random(77)   # same crater field for all three pieces
    for i in range(70):
        c = Vector((crnd.uniform(-1, 1), crnd.uniform(-1, 1), crnd.uniform(-1, 1))).normalized()
        a = crnd.uniform(0.03, 0.09) if i > 8 else crnd.uniform(0.12, 0.25)
        craters.append((c, a, crnd.uniform(0.25, 0.5)))
    from mathutils import noise as mn2
    for v in bm.verts:
        d = v.co.normalized()
        h = 0.0
        for (c, a, dep) in craters:
            ang = d.angle(c)
            if ang < a * 1.8:
                x = ang / a
                if x < 1:
                    h += dep * a * (x * x - 1)
                h += dep * a * 0.45 * math.exp(-((x - 1) / 0.3) ** 2)
        h += 0.008 * mn2.noise(d * 6) + 0.004 * mn2.noise(d * 18)
        v.co = d * R * (1 + h)
    # fracture planes through (almost) the centre bound a wedge between azimuths a0..a1
    tx = Matrix.Rotation(math.radians(tilt[0]), 3, 'X') @ Matrix.Rotation(math.radians(tilt[1]), 3, 'Y')
    na = tx @ Vector((math.sin(math.radians(a0)), -math.cos(math.radians(a0)), 0))
    nb = tx @ Vector((-math.sin(math.radians(a1)), math.cos(math.radians(a1)), 0))
    cut = set()
    for it in range(2):
        for v in bm.verts:
            for nrm in (na, nb):
                dd = v.co.dot(nrm) - (-0.6)
                if dd > 0:
                    jag_ = 1.2 * mn2.noise(v.co * 0.09 + Vector((seed, 0, 0))) + 0.5 * mn2.noise(v.co * 0.3)
                    v.co -= nrm * (dd + jag_ * 1.6 + 0.6)
                    cut.add(v.index)
    bm.verts.index_update()
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob["ak_hard"] = False
    K.set_color(ob, "sky_moon")
    mare_c = Vector((0.3, -0.8, 0.4)).normalized()
    set_face_colors(ob, ["sky_moon", "sky_moon_mare", "sky_moon_core"], lambda c, n: 0)
    for p in ob.data.polygons:
        k = sum(1 for vi in p.vertices if vi in cut)
        if k >= 2:
            p.material_index = 2
        elif p.center.normalized().dot(mare_c) > 0.82 or p.center.normalized().dot(Vector((-0.7, 0.2, -0.3)).normalized()) > 0.88:
            p.material_index = 1
        else:
            p.material_index = 0
    # remove degenerate slivers from the projection
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.05)
    bm.to_mesh(ob.data)
    bm.free()
    parts = [ob]
    # a few faint silver-blue seams of whatever broke it, on the fracture faces
    for i in range(5):
        cands = [p for p in ob.data.polygons if p.material_index == 2]
        if not cands:
            break
        p = rnd.choice(cands)
        c = p.center + p.normal * 0.05
        pts = [tuple(c)]
        d = p.normal.orthogonal().normalized()
        for k in range(3):
            pts.append(tuple(Vector(pts[-1]) + (d + Vector((rnd.uniform(-0.5, 0.5),) * 3)).normalized() * rnd.uniform(1.5, 3.0)))
        parts.append(tube(pts, [0.12, 0.09, 0.06, 0.02], color="glow_silverblue", segs=4))
    export(parts, name, SKY, origin="center", notes=notes,
           roblox="Skybox prop: Anchored, CanCollide off, placed very far away and scaled up (e.g. x20-x50). Pivot at the piece's centre.")


def sky_broken_moon_fragment_a():
    moon_fragment(0, 128, 1, (6, -4), "Sky_Broken_Moon_Fragment_A",
                  "Largest of the three pieces of the broken moon: a cratered wedge (~40 across) with a jagged, darker fracture face and faint "
                  "silver-blue seams. The three fragments fit back together (azimuth wedges 0-128, 128-245, 245-360) before drifting apart.")


def sky_broken_moon_fragment_b():
    moon_fragment(128, 245, 2, (-5, 7), "Sky_Broken_Moon_Fragment_B", "Second broken-moon fragment (wedge 128-245 deg), ~40 across.")


def sky_broken_moon_fragment_c():
    moon_fragment(245, 360, 3, (4, 5), "Sky_Broken_Moon_Fragment_C", "Third broken-moon fragment (wedge 245-360 deg), ~38 across.")


def sky_shooting_star_streak():
    parts = []
    parts.append(sphere(0.9, loc=(0, 0, 0), color="glow_star", segs=16, rings=10))
    tail = lathe([(0.0, 0.0), (0.85, 0.5), (0.7, 6.0), (0.45, 16.0), (0.2, 28.0), (0.0, 38.0)], color="glow_whitegold", segs=12)
    move(tail, rot=(-90, 0, 0))
    parts.append(tail)
    rnd = random.Random(4)
    for i in range(3):   # wispy secondary trails
        pts = [(rnd.uniform(-0.3, 0.3), 1.0, rnd.uniform(-0.3, 0.3))]
        for k in range(1, 6):
            pts.append((rnd.uniform(-0.9, 0.9) * k / 5, 1.0 + k * rnd.uniform(4.5, 6.0), rnd.uniform(-0.9, 0.9) * k / 5))
        parts.append(tube(pts, [0.3, 0.25, 0.2, 0.14, 0.08, 0.0], color="glow_stardust", segs=6, smooth=2))
    export(parts, "Sky_Shooting_Star_Streak", SKY, origin=(0, 0, 0),
           notes="Shooting-star streak (~40 long): a white-hot head at the pivot with a tapering white-gold tail and stardust wisps trailing "
                 "along +Y. Glow meshes only: tween it across the sky (head first, toward -Y) during Starshowers.",
           roblox="Neon meshes, Anchored, CanCollide off. Pivot = the head.")


BUILDERS = [
    ("Wound_Crater_Rim_Segment_A", wound_crater_rim_segment_a),
    ("Wound_Crater_Rim_Segment_B", wound_crater_rim_segment_b),
    ("Wound_Star_Fused_Rubble", wound_star_fused_rubble),
    ("Wound_Glowing_Fissure_Straight", wound_glowing_fissure_straight),
    ("Wound_Glowing_Fissure_Branch", wound_glowing_fissure_branch),
    ("Wound_Crater_Debris", wound_crater_debris),
    ("Skyfall_Floating_Isle_Small", skyfall_floating_isle_small),
    ("Skyfall_Floating_Isle_Medium", skyfall_floating_isle_medium),
    ("Skyfall_Floating_Isle_Large", skyfall_floating_isle_large),
    ("Skyfall_Floating_Road_Chunk", skyfall_floating_road_chunk),
    ("Skyfall_Updraft_Column_Emitter", skyfall_updraft_column_emitter),
    ("Skyfall_Grapple_Anchor_Point", skyfall_grapple_anchor_point),
    ("Skyfall_Chain_Span_Segment", skyfall_chain_span_segment),
    ("Skyfall_Chain_Mooring_Bracket", skyfall_chain_mooring_bracket),
    ("Descent_Floor_Slab", descent_floor_slab),
    ("Descent_Wall_Segment", descent_wall_segment),
    ("Descent_Wall_Doorway", descent_wall_doorway),
    ("Descent_Stairwell", descent_stairwell),
    ("Descent_Warden_Gate", descent_warden_gate),
    ("Descent_Depth_Lord_Arena_Centrepiece", descent_depth_lord_arena_centrepiece),
    ("Starfall_Rift_Tear", starfall_rift_tear),
    ("Starfall_Rift_Tear_Small", starfall_rift_tear_small),
    ("Starfall_Rift_Debris_Cluster", starfall_rift_debris_cluster),
    ("Sky_Broken_Moon_Fragment_A", sky_broken_moon_fragment_a),
    ("Sky_Broken_Moon_Fragment_B", sky_broken_moon_fragment_b),
    ("Sky_Broken_Moon_Fragment_C", sky_broken_moon_fragment_c),
    ("Sky_Shooting_Star_Streak", sky_shooting_star_streak),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
