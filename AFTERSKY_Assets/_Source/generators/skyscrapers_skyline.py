"""AFTERSKY - Environment/Skyscrapers, full-height "Skyline" towers (one asset each, 150-400 studs tall) for distant
skylines and fast blockout. Low geometry (<= 18.5k tris) with the window grid, mullions, spandrels, broken panes,
grime and waterlines baked into the normal / colour maps by the sky_facade material (see skyscrapers_lib.py).
Origin bottom. Meant for distance / background: CollisionFidelity=Box.
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/skyscrapers_skyline.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skyscrapers_lib import *

RB = ("Anchored background / skyline tower for distance and blockout: set CollisionFidelity=Box (or CanCollide off "
      "beyond the play space). Facade detail is in the normal map.")

D("skyf_lean", "sky_facade", "33444b", style="curtain", broken=0.2, streak=0.6)
D("skyf_flood", "sky_facade", "34494a", style="curtain", broken=0.22, water_z=70.0, moss=0.25, spandrel="55605a")
D("skyf_over", "sky_facade", "a39a86", style="resi", broken=0.25, moss=1.0, streak=0.7)
D("skyf_fused_top", "sky_facade", "33444b", style="curtain", broken=0.35, soot=0.55)
D("skyf_frozen", "sky_facade", "7f7c74", style="brut", broken=0.12, frost=0.22, streak=0.5)
D("skyf_snap", "sky_facade", "33444b", style="curtain", broken=0.18, soot=0.2)
D("skyf_skel_low", "sky_facade", "2e3a3e", style="curtain", broken=0.7, soot=0.9)
D("skyf_giant_a", "sky_facade", "a9a089", style="deco", broken=0.15, streak=0.65)
D("skyf_giant_b", "sky_facade", "34494a", style="curtain", broken=0.25, spandrel="55605a")
D("skyf_brut_podium", "sky_facade", "6e6b64", style="plain", streak=0.6, water=8.0)
D("sky_frost_conc", "sky_wall", "7b7871", streak=0.4, frost=0.5)


# =====================================================================================================
# helpers
# =====================================================================================================
def ledge_rect(p, W, Dp, z, grow=1.5, thick=0.8, color="sky_concrete", notch=0.0):
    p.append(slab(plan_rect(W + 2 * grow, Dp + 2 * grow, notch=notch), thick, loc=(0, 0, z), color=color, name="ledge"))


def fins_rect(p, W, Dp, z0, z1, spacing=4.0, depth=1.0, width=0.45, color="sky_mullion", margin=0.0):
    for sd in sides(W, Dp):
        L = sd["L"] - 2 * margin
        n = int(round(L / spacing))
        o = []
        for i in range(1, n):
            o.append(bx((width, depth, z1 - z0), loc=(-L / 2 + i * spacing, -depth / 2 + 0.05, (z0 + z1) / 2), color=color, b=0))
        p += place(sd, o)


def parapet(p, W, Dp, z, h=2.0, t=0.8, color="sky_concrete"):
    for sd in sides(W, Dp):
        p += place(sd, [bx((sd["L"] + t, t, h), loc=(0, t / 2, z + h / 2), color=color, b=0)])


def mast(p, x, y, z, h, r=0.4, color="sky_rail", arms=4):
    p.append(nob(cyl(r, h, loc=(x, y, z + h / 2), color=color, segs=6, r_top=r * 0.4)))
    for k in range(arms):
        p.append(nob(cyl(0.06, 3.0, loc=(x, y, z + h * (0.3 + 0.15 * k)), rot=(0, 90, k * 45), color=color, segs=4)))


def penthouse(p, w, d, h, x, y, z, color="sky_concrete", louvre=True):
    p.append(bx((w, d, h), loc=(x, y, z + h / 2), color=color, b=0.1))
    p.append(bx((w + 1, d + 1, 0.6), loc=(x, y, z + h + 0.3), color="sky_mullion", b=0.04))
    if louvre:
        p.append(bx((w * 0.8, 0.3, h * 0.5), loc=(x, y - d / 2 - 0.1, z + h * 0.5), color="sky_mullion", b=0))


def water_tank(p, x, y, z, r=3.0, h=5.0, legs=4.0, color="sky_ac"):
    p.append(nob(cyl(r, h, loc=(x, y, z + legs + h / 2), color=color, segs=12)))
    p.append(nob(cone(r * 1.08, 1.6, loc=(x, y, z + legs + h + 0.8), color="sky_rail", segs=12)))
    for k in range(4):
        a = TAU * (k + 0.5) / 4
        p.append(bx((0.35, 0.35, legs), loc=(x + math.cos(a) * r * 0.7, y + math.sin(a) * r * 0.7, z + legs / 2), color="sky_rail", b=0))


def ground_to_zero(parts):
    mn, mx = K.bounds([o for o in parts if o is not None])
    xf(parts, loc=(0, 0, -mn.z))
    return parts


def broken_top(p, W, Dp, ztop, seed=0, color="sky_slab", jag=8.0):
    """Interior seen through a snapped top: dark core, storey slabs stepping down, rebar, bent mullions."""
    rnd = random.Random(seed)
    p.append(shaft(plan_rect(W - 1.0, Dp - 1.0), ztop - 40, ztop - jag * 0.7, "sky_char", cap_color="sky_rubble"))
    for k in range(3):
        z = ztop - jag * 0.4 - k * ST + rnd.uniform(-1, 1)
        ring, _ = bitten_outline(rect_ring(W - 0.4, Dp - 0.4, 3.0), Damage([Shear(z + 0.5, gx=rnd.uniform(-0.3, 0.3), gy=rnd.uniform(-0.3, 0.3), amp=2.0, seed=seed + k)]), z + 0.6, 0, 0, seed + k)
        if len(ring) > 2:
            p.append(slab(ring, 1.0, loc=(0, 0, z), color=color, name="bslab"))
    for i in range(14):
        sd = rnd.choice(sides(W, Dp))
        x = rnd.uniform(-sd["L"] / 2 + 2, sd["L"] / 2 - 2)
        q = to_world(sd, x, -0.3, ztop - rnd.uniform(0, jag))
        L = rnd.uniform(3, 9)
        m = bx((0.45, 0.8, L), loc=(0, 0, L / 2), color="sky_mullion", b=0)
        K.move(m, rot=(rnd.uniform(-40, 15), rnd.uniform(-20, 20), sd["rot"]))
        K.move(m, loc=q)
        p.append(m)
    for i in range(10):
        q = (rnd.uniform(-W / 2 + 2, W / 2 - 2), rnd.uniform(-Dp / 2 + 2, Dp / 2 - 2), ztop - jag * 0.6)
        p.append(EA.rebar(q, (rnd.uniform(-0.5, 0.5), rnd.uniform(-0.5, 0.5), 1), rnd.uniform(2, 4), seed=seed + i, r=0.12, color="sky_rebar"))


def roots_around(p, half, n, seed=0, top=(60, 140), r0=(2.5, 4.0), ground_r=30.0):
    """Giant roots that grip a square tower (half-width `half`), climbing in spirals from the ground."""
    rnd = random.Random(seed)
    for k in range(n):
        a0 = TAU * k / n + rnd.uniform(-0.3, 0.3)
        ztop = rnd.uniform(*top)
        rr = rnd.uniform(*r0)
        turn = rnd.uniform(0.6, 1.4) * rnd.choice([-1, 1])
        pts = [(math.cos(a0) * ground_r, math.sin(a0) * ground_r, -1.0)]
        steps = 12
        for s in range(1, steps + 1):
            t = s / steps
            a = a0 + turn * t * math.pi
            c, si = math.cos(a), math.sin(a)
            rs = half / max(abs(c), abs(si)) + rr * (1 - t) * 0.8 + 0.6
            pts.append((c * rs, si * rs, 4 + (ztop - 4) * t ** 1.15))
        p.append(root(pts, rr, 0.35, seed=seed + k, segs=8, smooth_n=2))
        for j in range(2):                      # side rootlets into the facade / ground
            q = pts[rnd.randrange(2, 9)]
            d = Vector((q[0], q[1], 0)).normalized()
            q2 = (q[0] + d.x * rnd.uniform(4, 8) + rnd.uniform(-3, 3), q[1] + d.y * rnd.uniform(4, 8) + rnd.uniform(-3, 3), max(0, q[2] - rnd.uniform(8, 20)))
            p.append(root([q, ((q[0] + q2[0]) / 2, (q[1] + q2[1]) / 2, (q[2] + q2[2]) / 2 + 2), q2], rr * 0.45, 0.2, seed=seed + 40 + k * 3 + j, segs=6, smooth_n=2))


# =====================================================================================================
# 1-6: intact tower of each type
# =====================================================================================================
def sk_glass():
    p = []
    p.append(shaft(plan_rect(44, 44), 0, 26, "skyf_curtain_teal", cap_color="sky_roof"))
    ledge_rect(p, 44, 44, 26.0, grow=1.0)
    p.append(shaft(plan_rect(36, 36, notch=4), 26, 250, "skyf_curtain", cap_color="sky_roof"))
    for sd in sides(36, 36):
        o = []
        for i in range(1, 7):
            o.append(bx((0.45, 1.0, 224), loc=(-14 + i * 4, -0.45, 138), color="sky_mullion", b=0))
        p += place(sd, o)
    for z in (91.0, 156.0, 221.0):
        ledge_rect(p, 36, 36, z, grow=1.2, thick=0.7, notch=4, color="sky_mullion_light")
    # crown screen + penthouse + mast + window-cleaning crane
    for sd in sides(36, 36):
        o = [bx((0.4, 1.4, 14.0), loc=(-14 + i * 4, -0.3, 257.0), color="sky_mullion_light", b=0) for i in range(8)]
        o.append(bx((32, 1.4, 0.6), loc=(0, -0.3, 263.7), color="sky_mullion_light", b=0))
        p += place(sd, o)
    penthouse(p, 20, 18, 10, 0, 2, 250)
    mast(p, 4, 4, 260.6, 34, r=0.6)
    p.append(bx((3, 3, 2.5), loc=(-8, -12, 251.25), color="sky_ac", b=0.05))
    p.append(beam((-8, -12, 252.5), (-8, -19.5, 255.5), 0.6, 0.6, color="sky_ac"))
    ex(p, "Sky_Skyline_Glass", "Skyline glass curtain-wall office tower, 44 x 44 lobby podium, 36 x 36 notched-corner shaft, "
       "roof at 250, crown screen to 264, mast to ~295. Baked curtain-wall facade (mullions, spandrels, a few blown panes).",
       roblox=RB)


def sk_resi():
    rnd = random.Random(501)
    p = []
    W, Dp, H = 40.0, 24.0, 182.0
    p.append(shaft(plan_rect(W, Dp), 0, 13, "skyf_brut_podium", cap_color="sky_roof"))
    p.append(shaft(plan_rect(W, Dp), 13, H, "skyf_resi", cap_color="sky_roof"))
    for sd in sides(W, Dp):
        if sd["k"] not in ("S", "N"):
            continue
        o = []
        for i in range(6):                                  # party-wall fins
            o.append(bx((0.6, 3.2, H - 13), loc=(-20 + i * 8, -1.5, (H + 13) / 2), color="sky_plaster", b=0))
        for st in range(1, 14):
            z0 = st * 13
            for b in range(5):
                xc = -16 + b * 8
                r = rnd.random()
                if r < 0.1:
                    continue                                 # balcony fallen
                o.append(bx((7.4, 3.2, 0.5), loc=(xc, -1.6, z0 + 0.25), color="sky_concrete", b=0))
                if r < 0.55:
                    o.append(bx((7.4, 0.25, 1.2), loc=(xc, -3.1, z0 + 1.1), color="sky_plaster", b=0))
                elif r < 0.8:
                    o.append(bx((7.4, 0.15, 0.2), loc=(xc, -3.1, z0 + 1.7), color="sky_rail", b=0))
                else:
                    o.append(bx((7.4, 0.25, 10.0), loc=(xc, -3.1, z0 + 5.5), color="sky_glass_grime", b=0))     # glazed-in
                if rnd.random() < 0.25:
                    o.append(bx((1.6, 0.9, 1.1), loc=(xc + rnd.uniform(-2.5, 2.5), -2.4, z0 + 1.05), color="sky_ac", b=0))
        p += place(sd, o)
    for sd in sides(W, Dp):                                  # AC units on the end walls
        if sd["k"] in ("S", "N"):
            continue
        o = []
        for k in range(18):
            o.append(bx((1.6, 0.9, 1.2), loc=(rnd.choice([-6, 6]) + rnd.uniform(-0.6, 0.6), -0.45, rnd.randrange(1, 14) * 13 + 3.2), color="sky_ac", b=0))
        o.append(nob(cyl(0.3, H, loc=(sd["L"] / 2 - 1.2, -0.3, H / 2), color="sky_rail", segs=6)))
        p += place(sd, o)
    parapet(p, W, Dp, H, 1.6, color="sky_plaster")
    water_tank(p, -10, 3, H, 2.6, 4.0, 3.0)
    water_tank(p, -3, 3, H, 2.6, 4.0, 3.0)
    p.append(bx((8, 7, 4.5), loc=(10, 2, H + 2.25), color="sky_plaster", b=0.06))
    for k in range(5):
        mast(p, rnd.uniform(-17, 17), rnd.uniform(-9, -4), H, rnd.uniform(4, 8), r=0.12, arms=2)
    ex(p, "Sky_Skyline_Residential", "Skyline concrete residential slab, 40 x 24, 14 storeys (182 studs) on a darker podium: "
       "real geometry balconies (railed, solid, glazed-in, some fallen) and party-wall fins on the long faces, AC units "
       "and downpipes on the ends, rooftop water tanks, stair hut and TV antennas. Windows, frames and stains are baked.",
       roblox=RB)


def deco_tier(p, W, z0, z1, preset="skyf_deco", piers=True):
    p.append(shaft(plan_rect(W, W), z0, z1, preset, cap_color="sky_roof"))
    for sd in sides(W, W):
        o = [bx((3.0, 1.6, z1 - z0), loc=(-W / 2 + 1.2, -0.6, (z0 + z1) / 2), color="sky_limestone_plain", b=0),
             bx((3.0, 1.6, z1 - z0), loc=(W / 2 - 1.2, -0.6, (z0 + z1) / 2), color="sky_limestone_plain", b=0)]
        if piers:
            for x in (-W / 6, W / 6):
                o.append(bx((1.6, 1.0, z1 - z0), loc=(x, -0.4, (z0 + z1) / 2), color="sky_limestone_plain", b=0))
        p += place(sd, o)
    parapet(p, W, W, z1, 1.8, 1.0, color="sky_limestone_plain")


def sk_deco():
    p = []
    p.append(shaft(plan_rect(46, 46), 0, 10, "skyf_brut_podium", cap_color="sky_roof"))
    deco_tier(p, 44, 10, 78)
    deco_tier(p, 36, 78, 156)
    deco_tier(p, 28, 156, 208)
    deco_tier(p, 20, 208, 247, piers=False)
    for (W, z) in ((44, 78), (36, 156), (28, 208)):          # corner gargoyles on each setback
        for sx in (-1, 1):
            for sy in (-1, 1):
                gargoyle_simple(p, sx * (W / 2 - 1.5), sy * (W / 2 - 1.5), z + 1.8, math.degrees(math.atan2(sy, sx)) + 90)
    p.append(bx((14, 14, 10), loc=(0, 0, 252), color="sky_limestone_plain", b=0.1))
    for sd in sides(14, 14):
        p += place(sd, [bx((2.0, 0.4, 7.0), loc=(x, -0.1, 252), color="soot", b=0) for x in (-3.5, 0, 3.5)])
    for k, s in enumerate((12.0, 9.5, 7.0, 4.5)):
        p.append(bx((s, s, 3.0), loc=(0, 0, 258.5 + k * 3.0), color="sky_verdigris", b=0.1))
    for k in range(16):
        a = TAU * k / 16
        f = slab([(0, 0), (3.0, 0), (0.4, 9.0), (0, 9.0)], 0.4, color="sky_deco_bronze", name="fin")
        K.move(f, rot=(90, 0, 0))
        K.move(f, rot=(0, 0, math.degrees(a)), loc=(math.cos(a) * 2.6, math.sin(a) * 2.6, 266.5))
        p.append(nob(f))
    p.append(nob(lathe([(1.5, 0.0), (1.0, 3.0), (0.4, 10.0), (0.15, 40.0), (0.0, 46.0)], loc=(0, 0, 270), color="sky_deco_bronze", segs=10)))
    ex(p, "Sky_Skyline_Deco", "Skyline art-deco stepped tower: 44-wide base to 78, setbacks to 36 (156), 28 (208), 20 (247), "
       "arcaded lantern, stepped verdigris-copper roof, bronze sunburst fins and needle spire (top ~316). Limestone corner "
       "piers and gargoyles on each setback; piers, windows and chevron spandrels baked.", roblox=RB)


def gargoyle_simple(p, x, y, z, ang):
    g = [bx((2.4, 2.4, 1.2), loc=(0, 0, 0.6), color="sky_limestone", b=0),
         box((1.4, 1.8, 2.4), loc=(0, -0.2, 2.4), color="sky_limestone_plain", bevel=0.1, segments=1, taper=(0.8, 0.7)),
         bx((0.9, 1.2, 0.9), loc=(0, -1.0, 3.8), color="sky_limestone_plain", b=0)]
    for sx in (-1, 1):
        g.append(bx((1.8, 0.3, 2.2), loc=(sx * 1.2, 0.1, 2.6), rot=(0, sx * 25, 0), color="sky_limestone_plain", b=0))
    p += xf(g, rot=(0, 0, ang), loc=(x, y, z))


def sk_brut():
    rnd = random.Random(503)
    p = []
    W, Dp = 48.0, 36.0
    p.append(shaft(plan_rect(W - 10, Dp - 10), 0, 13, "skyf_brut_podium", cap_color="sky_roof"))
    for sd in sides(W, Dp):
        n = int(sd["L"] / 8)
        p += place(sd, [box((3.4, 3.4, 12.0), loc=(-sd["L"] / 2 + i * 8 + (1.7 if i == 0 else (-1.7 if i == n else 0)), 1.7, 6.0),
                            color="sky_brut", bevel=0.1, segments=1, taper=(0.8, 0.8)) for i in range(n + 1)])
    p.append(shaft(plan_rect(W, Dp), 12, 130, "skyf_brut", cap_color="sky_roof"))
    p.append(shaft(plan_rect(W + 8, Dp + 4), 130, 156, "skyf_brut", cap_color="sky_roof"))
    p.append(bx((W + 8.4, Dp + 4.4, 2.0), loc=(0, 0, 130), color="sky_brut_dark", b=0.1))
    for sd in sides(W, Dp):                                   # brise-soleil fins / spandrel bands
        if sd["k"] in ("E", "W"):
            p += place(sd, [bx((0.8, 3.0, 118), loc=(x, -1.4, 71), color="sky_brut_dark", b=0) for x in (-12, -4, 4, 12)])
        else:
            p += place(sd, [bx((W, 1.6, 0.7), loc=(0, -0.7, 13 + k * 13), color="sky_brut_dark", b=0) for k in range(1, 9)])
    for x in (-W / 2 - 3, W / 2 + 3):                         # service towers
        p.append(bx((10, 12, 176), loc=(x, 4, 88), color="sky_brut", b=0.15))
        p.append(bx((2.0, 0.5, 150), loc=(x, -2.2, 90), color="soot", b=0))
    p.append(nob(cyl(6, 9, loc=(8, 4, 160.5), color="sky_brut", segs=18)))
    parapet(p, W + 8, Dp + 4, 156, 2.4, 1.2, color="sky_brut")
    p.append(bx((30, 4, 3.0), loc=(0, 4, 174), color="sky_brut", b=0.1))
    mast(p, -8, -8, 156, 14, r=0.3)
    ex(p, "Sky_Skyline_Brutalist", "Skyline brutalist block: pilotis podium, 48 x 36 board-formed concrete mass with deep "
       "baked coffers, cantilevered 56 x 40 top volume (130-156), two service towers rising to 176 joined by a bridge, "
       "concrete water tank, brise-soleil fins and spandrel bands.", roblox=RB)


def sk_skeleton():
    rnd = random.Random(504)
    p = []
    W, H = 32.0, 210.0
    p.append(shaft(plan_rect(W, W), 0, 39, "skyf_skel_low", cap_color="sky_char"))
    p.append(shaft(plan_rect(10, 10), 0, 192, "sky_concrete_burnt", cap_color="sky_char"))
    tops = {}
    for x in GRIDS:
        for y in GRIDS:
            if abs(x) < 15 and abs(y) < 15 and not (abs(x) == 8 and abs(y) == 8):
                continue
            ht = H - rnd.uniform(0, 30) if (abs(x) == 16 and abs(y) == 16) or rnd.random() < 0.6 else H - rnd.uniform(10, 50)
            tops[(x, y)] = ht
            p.append(bx((1.1, 1.1, ht - 39), loc=(x, y, (39 + ht) / 2), color=rnd.choice(["sky_steel_burnt", "sky_steel_char"]), b=0))
    for st in range(3, 16):
        z = st * 13 + 12.5
        for y in (-16, 16, -8, 8):
            if rnd.random() < 0.9 and z < H - 10:
                p.append(bx((W, 0.6, 0.9), loc=(0, y, z), color="sky_steel_burnt", b=0))
        for x in (-16, 16, -8, 8):
            if rnd.random() < 0.9 and z < H - 10:
                p.append(bx((0.6, W, 0.9), loc=(x, 0, z), color="sky_steel_burnt", b=0))
        for (qx, qy) in ((-8, -8), (8, -8), (-8, 8), (8, 8)):
            r = rnd.random()
            if z > H - 20 or r < 0.3:
                continue
            sl = bx((15.6, 15.6, 0.8), loc=(0, 0, 0), color="sky_concrete_burnt", b=0)
            if r < 0.45:
                K.move(sl, loc=(0, 7.8, 0))
                K.move(sl, rot=(rnd.uniform(-50, -20), 0, 0))
                K.move(sl, loc=(0, -7.8, 0))
            K.move(sl, rot=(0, 0, rnd.choice([0, 90, 180, 270])))
            K.move(sl, loc=(qx, qy, st * 13 + 0.4))
            p.append(sl)
    for sd in sides(W, W):                                    # X-bracing
        o = []
        for st in range(3, 15, 3):
            z0, z1 = st * 13 + 1, st * 13 + 12
            o.append(beam((-15, -0.0, z0), (-1, 0, z1), 0.4, 0.4, color="sky_steel_char"))
            o.append(beam((-1, 0, z0), (-15, 0, z1), 0.4, 0.4, color="sky_steel_char"))
        p += place(sd, o)
    for k in range(8):                                        # twisted beams at the top
        a = Vector((rnd.uniform(-16, 16), rnd.uniform(-16, 16), H - rnd.uniform(5, 25)))
        b = a + Vector((rnd.uniform(-10, 10), rnd.uniform(-10, 10), rnd.uniform(-12, 6)))
        p.append(nob(tube([tuple(a), tuple(a.lerp(b, 0.5) + Vector((0, 0, rnd.uniform(-2, 2)))), tuple(b)], radius=0.45,
                          color="sky_steel_burnt", segs=5, smooth=2)))
    mast_l = EB.lattice(26.0, w=4.0, h=4.0, bay=2.6, chord_r=0.25, lace_r=0.1, tri=False, color="sky_steel_burnt")
    xf(mast_l, rot=(0, -90, 0), loc=(2.1, 0, 13.0))
    xf(mast_l, rot=(0, 8, 0), loc=(6, 6, 192))
    p += mast_l
    ex(p, "Sky_Skyline_Skeleton", "Skyline steel-frame tower burnt to its skeleton, 32 x 32, ~210 studs: scorched glazed lower "
       "floors, then bare I-columns, beams and X-bracing with deck slabs missing or hanging, charred concrete core to 192, "
       "columns ending at ragged heights, twisted beams and a leaning crane mast on top.", roblox=RB)


GRIDS = [-16.0, -8.0, 0.0, 8.0, 16.0]


def sk_spire():
    p = []
    plan = plan_super(20.0, 28)
    H0, H1 = 26.0, 356.0
    tw = 90.0 / (H1 - H0)
    sc = lambda z: 1.0 - 0.38 * max(0.0, (z - H0) / (H1 - H0)) ** 1.3
    p.append(shaft([(x * 1.12, y * 1.12) for x, y in plan], 0, H0, "skyf_spire", cap_color="sky_roof"))
    p.append(shaft(plan, H0, H1, "skyf_spire", nz=24, twist=tw, scale_fn=sc, cap_color="sky_spire_fin"))
    for idx in (0, 7, 14, 21):                                # helical corner fins
        pts = []
        for s in range(25):
            z = H0 + (H1 - H0) * s / 24
            x, y = plan[idx]
            a = math.radians(tw * (z - H0))
            s_ = sc(z) * 1.035
            pts.append((s_ * (x * math.cos(a) - y * math.sin(a)), s_ * (x * math.sin(a) + y * math.cos(a)), z))
        p.append(nob(tube(pts, radius=0.9, color="sky_spire_fin", segs=6)))
    for k in range(1, 9):
        z = H0 + k * 36.0
        p.append(nob(plan_slab(plan, z, 0.6, "sky_spire_fin", grow=sc(z) * 1.06, twist_deg=tw * (z - H0))))
    zt = H1
    for k in range(8):                                        # crown fins converging to the needle
        a0 = math.radians(45 * k + 90 + 45)
        po, pi_ = [], []
        for s in range(4):
            t = s / 3
            a = a0 + math.radians(35 * t)
            ro, ri = 12.0 * (1 - t) + 1.5 * t, 8.5 * (1 - t) + 0.8 * t
            po.append(Vector((math.cos(a) * ro, math.sin(a) * ro, zt + 22 * t)))
            pi_.append(Vector((math.cos(a) * ri, math.sin(a) * ri, zt + 22 * t)))
        for s in range(3):
            p.append(quad_panel(po[s], pi_[s], pi_[s + 1], po[s + 1], 0.6, "sky_spire_fin"))
    p.append(nob(lathe([(1.6, 0.0), (1.0, 6.0), (0.3, 18.0), (0.0, 24.0)], loc=(0, 0, zt + 18), color="sky_spire_frame", segs=10)))
    p.append(nob(sphere(0.6, loc=(0, 0, zt + 40), color="glow_red", segs=8, rings=6)))
    ex(p, "Sky_Skyline_Spire", "Skyline twisted supertall landmark: 45-wide podium, rounded-square shaft twisting 90 deg "
       "and tapering to 62% from 26 to 356, helical corner fins, ledge rings every 36 studs, crown fins and needle "
       "(top ~398) with a still-burning red aviation lamp (_Glow, Neon).", roblox=RB)


# =====================================================================================================
# 7-13: situations
# =====================================================================================================
def sk_leaning():
    rnd = random.Random(507)
    p = []
    raft = shaft(plan_rect(40, 40), -5, 0, "skyf_plain", cap_color="sky_concrete_old")
    p.append(raft)
    p.append(shaft(plan_rect(36, 36, notch=4), 0, 13, "skyf_curtain_teal", cap_color="sky_roof"))
    p.append(shaft(plan_rect(36, 36, notch=4), 13, 104, "skyf_lean", cap_color="sky_roof"))
    p.append(shaft(plan_rect(36, 36, notch=4), 104, 143, "skyf_curtain_dmg", cap_color="sky_roof"))
    p.append(shaft(plan_rect(36, 36, notch=4), 143, 228, "skyf_lean", cap_color="sky_roof"))
    for z in (52.0, 117.0, 182.0):
        ledge_rect(p, 36, 36, z, grow=1.2, thick=0.7, notch=4, color="sky_mullion_light")
    penthouse(p, 18, 16, 9, 0, 2, 228)
    parapet(p, 36, 36, 228, 1.6, 0.8, color="sky_spandrel")
    mast(p, -6, 5, 237.6, 18, r=0.4)
    tower = list(p)
    xf(tower, loc=(0, -18, 0))
    xf(tower, rot=(-16, 0, 0))
    xf(tower, loc=(0, 18, 0))
    # heaved ground: pavement slabs tipped up, earth and rubble wedged under the lifted edge
    for i in range(14):
        sl = bx((rnd.uniform(5, 9), rnd.uniform(4, 7), 0.8), loc=(0, 0, 0), color="sky_concrete_old", b=0)
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(24, 34)
        K.move(sl, rot=(rnd.uniform(-25, 25), rnd.uniform(-25, 25), math.degrees(a)), loc=(math.cos(a) * r, math.sin(a) * r - 6, 1.0))
        p.append(sl)
    for i in range(7):
        p.append(rock(rnd.uniform(5, 9), loc=(rnd.uniform(-22, 22), -22 + rnd.uniform(-5, 5), 0), color=rnd.choice(["dirt", "sky_rubble"]),
                      seed=570 + i, subdiv=2, jitter=0.35, scale=(1.4, 1.0, 0.55)))
    ground_to_zero(p)
    ex(p, "Sky_Skyline_Leaning", "Skyline glass tower leaning 16 deg toward +Y (top ~63 studs over), roof ~228 along its axis. "
       "The -Y edge of its foundation raft has torn out of the ground: tipped pavement slabs, earth and rubble mound under it. "
       "A band of blown-out, scorched floors around 104-143.", roblox=RB)


def sk_tired_giants():
    rnd = random.Random(508)
    A, B = [], []
    # tower A: weathered art-deco office, leans +X
    A.append(shaft(plan_rect(30, 30), 0, 222, "skyf_giant_a", cap_color="sky_roof"))
    for sd in sides(30, 30):
        A += place(sd, [bx((2.6, 1.4, 222), loc=(x, -0.5, 111), color="sky_limestone_plain", b=0) for x in (-14.0, 14.0)])
    for z in (65.0, 130.0, 195.0):
        ledge_rect(A, 30, 30, z, grow=1.3, thick=1.2, color="sky_limestone_plain")
    parapet(A, 30, 30, 222, 2.0, 1.0, color="sky_limestone_plain")
    water_tank(A, -6, 4, 222, 3.0, 5, 3)
    # tower B: glass, leans -X
    B.append(shaft(plan_rect(34, 34, notch=3), 0, 244, "skyf_giant_b", cap_color="sky_roof"))
    for z in (78.0, 156.0, 234.0):
        ledge_rect(B, 34, 34, z, grow=1.0, thick=0.7, notch=3, color="sky_mullion_light")
    penthouse(B, 16, 14, 8, 2, 0, 244)
    mast(B, 6, -6, 252.6, 14, r=0.35)
    aA, aB = 9.0, -8.0
    xf(A, rot=(0, aA, 0))
    xf(B, rot=(0, aB, 0))
    # find the base separation where A's top +X corner meets B's -X face
    cA = Vector((15, 0, 222))
    cA.rotate(Euler((0, math.radians(aA), 0)))
    nB = Vector((-1, 0, 0))
    nB.rotate(Euler((0, math.radians(aB), 0)))
    pB = Vector((-17, 0, 0))
    pB.rotate(Euler((0, math.radians(aB), 0)))
    # plane of B's -X face: (X - (d + pB)) . nB = 0 with A at x=0 and B at x=d -> solve for d
    d = ((cA - pB).dot(nB)) / nB.x
    d -= 1.2                                                 # slight overlap (crushed contact)
    xf(B, loc=(d, 0, 0))
    p = A + B
    xf(p, loc=(-d / 2, 0, 0))
    contact = Vector((cA.x - d / 2, 0, cA.z))
    for i in range(12):                                       # crushed facade debris and cables at the contact
        q = contact + Vector((rnd.uniform(-2, 2), rnd.uniform(-12, 12), rnd.uniform(-8, 3)))
        p.append(rubble(tuple(q), rnd.uniform(0.8, 2.0), color=rnd.choice(["sky_limestone_plain", "sky_rubble"]), seed=580 + i))
    for i in range(4):
        y = rnd.uniform(-12, 12)
        p.append(nob(tube(EA.catenary((contact.x - 6, y, contact.z - rnd.uniform(10, 30)), (contact.x + 4, y + rnd.uniform(-3, 3), contact.z - rnd.uniform(5, 25)), rnd.uniform(3, 8), n=8),
                          radius=0.15, color="steel_dark", segs=4)))
    ground_to_zero(p)
    ex(p, "Sky_Skyline_Tired_Giants", "Skyline pair: two towers leaning against each other like tired giants. A weathered "
       "stone office (30 x 30, 222) leans 9 deg toward +X; a glass tower (34 x 34, 244) leans 8 deg toward -X; their "
       "crowns meet ~220 up in a crush of debris and slack cables. One asset, ~%d studs wide." % int(d + 40), roblox=RB)


def sk_flooded():
    rnd = random.Random(509)
    p = []
    W = 36.0
    p.append(shaft(plan_rect(W, W, notch=4), 0, 205, "skyf_flood", cap_color="sky_roof"))
    for z in (65.0, 130.0):
        ledge_rect(p, W, W, z, grow=1.0, thick=0.7, notch=4, color="sky_mullion_light")
    parapet(p, W, W, 205, 1.6, 0.8, color="sky_spandrel")
    penthouse(p, 16, 14, 8, -2, 2, 205)
    mast(p, 8, 8, 205, 12, r=0.3)
    for i in range(70):                                      # barnacle crust band (rest pose, just under the line)
        a = rnd.uniform(0, TAU)
        c, s_ = math.cos(a), math.sin(a)
        rr = (W / 2 + 0.2) / max(abs(c), abs(s_))
        p.append(nob(ico(rnd.uniform(0.3, 0.7), loc=(c * rr, s_ * rr, rnd.uniform(63.5, 69.5)), color="enva_barnacle", subdiv=1, scale=(1, 1, 0.6))))
    for i in range(10):
        a = rnd.uniform(0, TAU)
        c, s_ = math.cos(a), math.sin(a)
        rr = (W / 2 + 0.6) / max(abs(c), abs(s_))
        p.append(drip((c * rr, s_ * rr, 68.0), rnd.uniform(8, 16), r=0.35, color="sky_kelp", seed=590 + i))
    xf(p, rot=(5.5, -3.0, 0))
    mn, _ = K.bounds(p)
    ground_to_zero(p)
    axis = Vector((0, 0, 70.0))
    axis.rotate(Euler((math.radians(5.5), math.radians(-3.0), 0)))
    cx, cy_ = axis.x, axis.y
    for i in range(16):                                      # floating debris raft at the water surface
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(22, 30)
        pl = bx((rnd.uniform(3, 7), rnd.uniform(0.6, 1.4), 0.3), loc=(0, 0, 0), color=rnd.choice(["driftwood", "enva_plank", "plastic_grey"]), b=0)
        K.move(pl, rot=(rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(0, 180)), loc=(cx + math.cos(a) * r, cy_ + math.sin(a) * r, 70.1))
        p.append(pl)
    ex(p, "Sky_Skyline_Flooded", "Skyline half-sunk glass tower (36 x 36, ~207 tall, tilted ~6 deg). Put the Terrain water "
       "surface at z 70: below it the facade is algae-dark, a pale tide band and brown stain run just above, a barnacle crust "
       "rings the waterline with kelp below and a raft of floating debris around it.", roblox=RB)


def sk_overgrown():
    rnd = random.Random(510)
    p = []
    W, H = 30.0, 182.0
    p.append(shaft(plan_rect(W, W), 0, H, "skyf_over", cap_color="sky_roof"))
    for z in range(39, int(H), 39):
        ledge_rect(p, W, W, float(z), grow=1.0, thick=1.0, color="sky_concrete_old")
        for k in range(4):
            sd = sides(W, W)[k]
            q = to_world(sd, rnd.uniform(-10, 10), -1.0, z + 0.4)
            p.append(moss_pad(q, (rnd.uniform(5, 9), 2.4, 0.6), seed=600 + z + k, rot=(0, 0, sd["rot"])))
    parapet(p, W, W, H, 1.6, color="sky_concrete_old")
    roots_around(p, W / 2, 6, seed=601, top=(70, 150), r0=(2.6, 4.2), ground_r=30)
    # vines hanging from the ledges and roof
    for i in range(34):
        sd = rnd.choice(sides(W, W))
        z = rnd.choice([39, 78, 117, 156, H])
        q = to_world(sd, rnd.uniform(-W / 2 + 1, W / 2 - 1), -1.6, z)
        p.append(drip(q, rnd.uniform(8, 30), r=rnd.uniform(0.18, 0.35), color=rnd.choice(["sky_vine", "sky_leaf"]), seed=620 + i))
    # a tree has taken the roof
    p.append(root([(0, 0, H), (1, -1, H + 8), (-1, 1, H + 16), (0.5, 0, H + 22)], 2.0, 0.6, seed=640, segs=8))
    for k in range(4):
        a = TAU * k / 4 + 0.4
        p.append(root([(0, 0, H + 1), (math.cos(a) * 6, math.sin(a) * 6, H + 0.5), (math.cos(a) * 14, math.sin(a) * 14, H - 6)], 1.4, 0.3,
                      seed=650 + k, segs=6, smooth_n=2))
    for k in range(7):
        a = TAU * k / 7
        r = 7 if k else 0
        p.append(leaf_clump((math.cos(a) * r, math.sin(a) * r, H + 22 + rnd.uniform(-2, 4)), rnd.uniform(6, 9), seed=660 + k))
    for k in range(10):
        r = rnd.choice(sides(W, W))
        q = to_world(r, rnd.uniform(-12, 12), -1.0, rnd.uniform(5, 140))
        p.append(leaf_clump(q, rnd.uniform(1.5, 3.0), seed=680 + k, color="sky_moss", subdiv=1))
    ex(p, "Sky_Skyline_Overgrown", "Skyline tower swallowed by the Rootwild: 30 x 30 concrete office (182) gripped by six "
       "giant spiralling roots, mossy ledges every 3 storeys, vines hanging down the faces and a tree crowning the roof "
       "(top ~214). Moss and lichen baked into the facade.", roblox=RB)


def sk_fused():
    rnd = random.Random(511)
    p = []
    W = 34.0
    p.append(shaft(plan_rect(W, W, notch=3), 0, 196, "skyf_fused_top", cap_color="sky_roof"))
    penthouse(p, 14, 12, 7, 0, 0, 196)
    parapet(p, W, W, 196, 1.4, 0.7, color="sky_mullion")
    # the fused lower half: a melted glass flow wrapping the tower, slumping into a glass-sand skirt
    n, nz = 36, 11
    verts, faces = [], []
    off = Vector((5.1, 2.7, 1.3))
    for k in range(nz):
        t = k / (nz - 1)
        z = 92 * t
        for i in range(n):
            a = TAU * i / n
            c, s = math.cos(a), math.sin(a)
            sq = (W / 2) / max(abs(c), abs(s))
            base = sq + (1 - t) ** 1.6 * 26 + 1.2
            nn = mnoise.noise(Vector((c * 2.2, s * 2.2, z * 0.04)) + off)
            drip_ = max(0.0, mnoise.noise(Vector((c * 5, s * 5, 3.3)))) * 10 * t
            r = base + nn * (4.0 * (1 - t) + 1.0)
            verts.append((c * r, s * r, max(0.0, z - drip_ + nn * 3 * t)))
    for k in range(nz - 1):
        for i in range(n):
            j = (i + 1) % n
            faces.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
    fused = mesh(verts, faces, "sky_fused", name="fused", hard=False)
    p.append(fused)
    # glass drips down the upper facade, fulgurite spikes out of the flow
    for i in range(22):
        sd = rnd.choice(sides(W, W))
        x = rnd.uniform(-W / 2 + 2, W / 2 - 2)
        z0 = rnd.uniform(100, 175)
        L = rnd.uniform(12, 40)
        pts = [to_world(sd, x, -0.3, z0), to_world(sd, x + rnd.uniform(-1, 1), -0.8, z0 - L * 0.5), to_world(sd, x + rnd.uniform(-1, 1), -1.0, z0 - L)]
        p.append(nob(tube(pts, [0.3, 0.7, 1.1], color=rnd.choice(["sky_fused", "sky_fused_dark"]), segs=6, smooth=2)))
        p.append(nob(sphere(1.2, loc=pts[-1], color="sky_fused", segs=8, rings=5, scale=(1, 1, 1.4))))
    for i in range(16):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(24, 40)
        h = rnd.uniform(8, 26)
        cn = nob(cone(rnd.uniform(1.2, 2.6), h, loc=(0, 0, h / 2), color=rnd.choice(["sky_fused_dark", "crystal", "sky_fused"]), segs=5))
        K.move(cn, rot=(rnd.uniform(-30, 30), rnd.uniform(-30, 30), 0), loc=(math.cos(a) * r, math.sin(a) * r, rnd.uniform(0, 8)))
        p.append(cn)
    mound = rock(1.0, color="glass_sand", seed=690, subdiv=3, jitter=0.15, flat_bottom=True)
    K.move(mound, loc=(0, 0, 0.3))
    K.move(mound, scale=(62, 58, 9))
    p.append(mound)
    xf(p, rot=(0, 4.0, 0))
    ground_to_zero(p)
    ex(p, "Sky_Skyline_Glass_Fused", "Skyline tower half fused into glass by a fallen star (Glasslands): 34 x 34 glass office "
       "(~196) whose lower half is drowned in a slumped, melted glass flow spreading into a glass-sand skirt ~120 wide, glass "
       "drips running down the heat-scorched upper facade, fulgurite spikes jutting from the flow. Tilted 4 deg.", roblox=RB)


def sk_frozen():
    rnd = random.Random(512)
    p = []
    W, Dp, H = 40.0, 30.0, 170.0
    p.append(shaft(plan_rect(W, Dp), 0, H, "skyf_frozen", cap_color="snow"))
    ledges = [26.0, 52.0, 78.0, 104.0, 130.0, 156.0]
    for z in ledges:
        ledge_rect(p, W, Dp, z, grow=1.4, thick=1.0, color="sky_frost_conc")
        for sd in sides(W + 2.8, Dp + 2.8):
            o = [box((sd["L"] - 1, 2.0, 0.7), loc=(0, 0.6, z + 0.6), color="snow", bevel=0.3, segments=1)]
            p += place(sd, o)
            a = to_world(sd, -sd["L"] / 2 + 1, -0.4, z - 0.5)
            b = to_world(sd, sd["L"] / 2 - 1, -0.4, z - 0.5)
            p += icicles(a, b, 12, seed=int(z) + sd["rot"], Lmax=4.5, r=0.4)
    parapet(p, W, Dp, H, 1.6, color="sky_frost_conc")
    p.append(snow_cap(-W / 2, W / 2, -Dp / 2, Dp / 2, H + 0.5, seed=700, h=2.2))
    p += icicles((-W / 2, -Dp / 2 - 0.5, H + 1.0), (W / 2, -Dp / 2 - 0.5, H + 1.0), 16, seed=701, Lmax=6, r=0.5)
    # wind-driven ice crust plastered over the +X face and the +X/-Y corner
    nu, nv = 14, 30
    verts, faces = [], []
    for j in range(nv + 1):
        z = 6 + (H - 6) * j / nv
        for i in range(nu + 1):
            t = i / nu
            y = -Dp / 2 - 1.5 + (Dp + 3) * t
            th = 0.6 + 2.2 * max(0, mnoise.noise(Vector((y * 0.12, z * 0.05, 4.2)))) + 1.6 * (1 - t) ** 3
            verts.append((W / 2 + th, y, z + 2.0 * mnoise.noise(Vector((y * 0.2, z * 0.1, 1.0)))))
    for j in range(nv):
        for i in range(nu):
            a = j * (nu + 1) + i
            faces.append((a, a + 1, a + nu + 2, a + nu + 1))
    crust = mesh(verts, faces, "ice_dark", name="crust", hard=False)
    m = crust.modifiers.new("S", 'SOLIDIFY')
    m.thickness = 1.2
    K.apply_modifiers(crust)
    p.append(crust)
    p += icicles((W / 2 + 2, -Dp / 2, 40), (W / 2 + 2, Dp / 2, 40), 10, seed=702, Lmax=7, r=0.6)
    drift = rock(1.0, color="snow", seed=703, subdiv=2, jitter=0.2, flat_bottom=True)
    K.move(drift, loc=(0, 0, 0.3))
    K.move(drift, scale=(34, 28, 6), loc=(8, -4, 0))
    p.append(drift)
    mast(p, 10, 6, H, 14, r=0.35, color="sky_rail")
    p.append(nob(cyl(0.8, 9, loc=(10, 6, H + 6), color="ice", segs=6)))
    ground_to_zero(p)
    ex(p, "Sky_Skyline_Frozen", "Skyline brutalist tower locked in the Frostbound cold: 40 x 30, 170 tall, frost baked into "
       "the facade, snow drifts on every ledge and the roof, icicle fringes, a thick wind-driven ice crust plastered over the "
       "+X face, an iced-up mast and a snow drift banked against the base.", roblox=RB)


def sk_snapped():
    rnd = random.Random(513)
    p = []
    W, HA = 36.0, 150.0
    ring = rect_ring(W, W, 3.0)
    # tower A: stump with a jagged break
    p.append(shaft(ring, 0, HA, "skyf_snap", jag_top=9.0, seed=514, caps=(True, False)))
    broken_top(p, W, W, HA, seed=515, jag=9.0)
    for z in (52.0, 117.0):
        ledge_rect(p, W, W, z, grow=1.0, thick=0.7, color="sky_mullion_light")
    # building B: concrete residential block next door at +X
    xB, WB, HB = 66.0, 32.0, 110.0
    b = [shaft(plan_rect(WB, WB), 0, HB, "skyf_resi", cap_color="sky_roof")]
    parapet(b, WB, WB, HB, 2.4, 1.0, color="sky_plaster")
    water_tank(b, 8, 8, HB, 2.5, 4, 3)
    xf(b, loc=(xB, 0, 0))
    p += b
    # fallen top section: lies from A's stump down onto B's roof
    sec = [shaft(ring, 0, 80, "skyf_snap", jag_bot=7.0, seed=516, v0=HA, caps=(False, True), cap_color="sky_roof")]
    sec.append(shaft(plan_rect(W - 1, W - 1), 4, 30, "sky_char", cap_color="sky_rubble"))
    parapet(sec, W, W, 80, 1.6, 0.8, color="sky_spandrel")
    for i in range(8):
        sec.append(EA.rebar((rnd.uniform(-15, 15), rnd.uniform(-15, 15), 3), (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), -1), rnd.uniform(2, 4),
                            seed=518 + i, r=0.12, color="sky_rebar"))
    P1 = Vector((W / 2, 0, HA - 2.0))                       # A's top edge
    P2 = Vector((xB + 6.0, 0, HB + 0.4))                     # where the section's crown end strikes B's roof
    dvec = (P2 - P1).normalized()
    beta = math.degrees(math.atan2(dvec.x, dvec.z))
    nrm = Vector((-dvec.z, 0, dvec.x))                       # perpendicular, pointing up
    if nrm.z < 0:
        nrm = -nrm
    start = P1 + nrm * (W / 2) - dvec * (80.0 - (P2 - P1).length)
    xf(sec, rot=(0, beta, 0), loc=tuple(start))
    p += sec
    for i in range(14):
        q = P2 + Vector((rnd.uniform(-4, 10), rnd.uniform(-14, 14), rnd.uniform(-1, 2)))
        p.append(rubble(tuple(q), rnd.uniform(0.8, 2.2), seed=530 + i))
    for i in range(10):
        q = P1 + Vector((rnd.uniform(-6, 4), rnd.uniform(-14, 14), rnd.uniform(-6, 3)))
        p.append(rubble(tuple(q), rnd.uniform(0.8, 1.8), seed=545 + i))
    for i in range(3):
        y = rnd.uniform(-12, 12)
        p.append(nob(tube(EA.catenary((P1.x - 2, y, P1.z - 10), (P1.x + 18, y, P1.z - 14 - i * 4), 6, n=8), radius=0.15, color="steel_dark", segs=4)))
    ground_to_zero(p)
    ex(p, "Sky_Skyline_Snapped", "Skyline snapped tower: a 36 x 36 glass tower broken off at ~150 (jagged stump, exposed "
       "slabs, bent mullions, rebar) whose 80-stud top section, crown and all, fell sideways and lies on the 32 x 32 "
       "residential block next door (roof 110, +X), crushing its parapet; rubble and slack cables at both ends.", roblox=RB)


BUILDERS = [("Sky_Skyline_Glass", sk_glass), ("Sky_Skyline_Residential", sk_resi), ("Sky_Skyline_Deco", sk_deco),
            ("Sky_Skyline_Brutalist", sk_brut), ("Sky_Skyline_Skeleton", sk_skeleton), ("Sky_Skyline_Spire", sk_spire),
            ("Sky_Skyline_Leaning", sk_leaning), ("Sky_Skyline_Tired_Giants", sk_tired_giants),
            ("Sky_Skyline_Flooded", sk_flooded), ("Sky_Skyline_Overgrown", sk_overgrown),
            ("Sky_Skyline_Glass_Fused", sk_fused), ("Sky_Skyline_Frozen", sk_frozen), ("Sky_Skyline_Snapped", sk_snapped)]

if __name__ == "__main__":
    prune_manifest(BUILDERS)
    K.run_batch(BUILDERS)
