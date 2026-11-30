"""AFTERSKY - Environment/Frostbound_Reach kit (crashed sky-ship, the pass of frozen helmets, the empty observatory).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_b_frostbound.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_b_lib import *

CAT = "Environment/Frostbound_Reach"
K.define_material("fr_hull_wood", "wood", "4a3a2c")
K.define_material("fr_deck_wood", "wood_lowao", "6a5a47")
K.define_material("fr_pine", "plant", "2c3a2a")
K.define_material("fr_dome_paint", "painted", "a9aaa6", rust=0.35)
K.define_material("fr_obs_stone", "stone", "77746d")
K.define_material("fr_tele_paint", "painted", "3d4a55", rust=0.15)
K.define_material("fr_dusty_wood", "wood", "7d7366", weathered=0.6)
K.define_material("fr_dust_cloth", "fabric", "8a8478")
K.define_material("fr_thermos_paint", "painted", "46594a", rust=0.2)
K.define_material("fr_sail", "fabric", "a8a08c", weave=0.08)
K.define_material("fr_rope", "fabric", "7d6a4e", weave=0.05, coarse=1.0)

DECK = 12.0     # deck height above the keel for every hull section
BEAM = 11.0     # half-beam at the section joints
SEC = 34.0      # hull section length (along Y)


# ------------------------------------------------------------------------------------------------
# sky-ship hull
# ------------------------------------------------------------------------------------------------
def hull_pt(w, keel, D, phi):
    c = math.cos(phi)
    x = -math.copysign(abs(c) ** 0.5, c) * w
    z = keel + (D - keel) * (1 - math.sin(phi) ** 1.15)
    return x, z


def hull_loop(w, keel, D, y, M=24, bul=2.4):
    w = max(w, 0.35)
    pts = [(-w - 0.15, y, D + bul)]
    for j in range(M + 1):
        x, z = hull_pt(w, keel, D, math.pi * j / M)
        pts.append((x, y, z))
    wi = max(w - 0.5, 0.1)
    pts += [(w + 0.15, y, D + bul), (wi, y, D + bul), (wi, y, D - 0.3), (-wi, y, D - 0.3), (-wi, y, D + bul)]
    return pts


def hull_section(y0, y1, wf, kf, df, n=14):
    secs = []
    for i in range(n + 1):
        t = i / n
        y = y0 + (y1 - y0) * t
        secs.append(hull_loop(wf(t), kf(t), df(t), y))
    return loft(secs, color="fr_hull_wood", name="hull", hard=False)


def hull_dressing(y0, y1, wf, kf, df, seed=0, n=14, portholes=0, rail=True):
    """Wales, rails, iron straps, portholes, snow drifts and icicles along a hull section."""
    rnd = random.Random(seed)
    out = []
    for phi, r, col in ((0.22, 0.22, "wood_dark"), (0.5, 0.2, "wood_dark"), (0.85, 0.18, "fr_hull_wood")):
        for side in (-1, 1):
            pts = []
            for i in range(n + 1):
                t = i / n
                x, z = hull_pt(max(wf(t), 0.35), kf(t), df(t), phi)
                pts.append((x * side * -1 if side == 1 else x, y0 + (y1 - y0) * t, z))
            pts = [(p[0] * (1.0 + 0.02), p[1], p[2]) for p in pts]
            out.append(tube(pts, r, color=col, segs=6, smooth=1))
    if rail:
        for side in (-1, 1):
            pts = [(side * (max(wf(i / n), 0.35) - 0.17), y0 + (y1 - y0) * i / n, df(i / n) + 2.5) for i in range(n + 1)]
            out.append(tube(pts, 0.3, color="wood_dark", segs=6, flat=0.6))
            for i in range(0, n + 1, 2):   # icicles under the rail
                p = pts[i]
                for k in range(2):
                    L = rnd.uniform(0.6, 1.8)
                    out.append(cone(0.1, L, rot=(180, 0, 0), loc=(p[0] + side * 0.25, p[1] + rnd.uniform(-0.8, 0.8), p[2] - 0.3 - L / 2),
                                    color="ice", segs=5))
    for i in range(1, n, 3):   # iron straps
        t = i / n
        pts = [(*(lambda xz: (xz[0], y0 + (y1 - y0) * t, xz[1]))(hull_pt(max(wf(t), 0.35), kf(t), df(t), math.pi * j / 10)),)
               for j in range(11)]
        pts = [(p[0] * 1.025, p[1], p[2] - (0.05 if 0 < j < 10 else 0)) for j, p in enumerate(pts)]
        out.append(tube(pts, 0.1, color="iron", segs=5, flat=0.5))
    for k in range(portholes):
        t = (k + 0.5) / portholes
        y = y0 + (y1 - y0) * t
        for side in (-1, 1):
            x, z = hull_pt(wf(t), kf(t), df(t), 0.32)
            x = abs(x) * side
            ring = torus(0.55, 0.12, rot=(0, 90, 0), loc=(x + side * 0.12, y, z), color="brass", seg=16, seg2=6)
            gl = cyl(0.5, 0.2, rot=(0, 90, 0), loc=(x + side * 0.02, y, z), color="glass_dark", segs=14)
            out += [ring, gl]
    for i in range(int(abs(y1 - y0) / 5)):   # snow drifts against the bulwarks
        t = rnd.uniform(0.05, 0.95)
        y = y0 + (y1 - y0) * t
        side = rnd.choice((-1, 1))
        w = max(wf(t), 1.5)
        m = mound(lambda x, yy, u: 0.9 * (1 - u * u), lambda a: 2.2 + 0.6 * math.sin(3 * a + i), nr=4, nt=16, color="snow")
        move(m, loc=(side * (w - 1.6), y, df(t) - 0.05))
        out.append(m)
    return out


def deck_planks(y0, y1, wf, df, n=14, gap=0.06):
    out = []
    W = max(wf(0.5), 1)
    k = int(2 * W / 0.9)
    for i in range(k):
        x = -W + 0.45 + i * 0.9
        ts = [t / n for t in range(n + 1) if abs(x) < max(wf(t / n), 0.4) - 0.6]
        if len(ts) < 2:
            continue
        ya, yb = y0 + (y1 - y0) * ts[0], y0 + (y1 - y0) * ts[-1]
        z = df(0.5) - 0.15
        out.append(box((0.9 - gap, abs(yb - ya), 0.3), loc=(x, (ya + yb) / 2, z), color="fr_deck_wood", bevel=0.03, segments=1))
    return out


def sky_ship_hull_midship():
    wf = lambda t: BEAM
    kf = lambda t: 0.0
    df = lambda t: DECK
    y0, y1 = -SEC / 2, SEC / 2
    parts = [hull_section(y0, y1, wf, kf, df, n=10)]
    parts += hull_dressing(y0, y1, wf, kf, df, seed=1, n=10, portholes=4)
    parts += deck_planks(y0, y1, wf, df, n=10)
    # cargo hatch with iron grating + mast step for Broken_Mast
    parts.append(box((6.0, 8.0, 0.6), loc=(0, 6, DECK + 0.2), color="wood_dark", bevel=0.05, segments=1))
    for i in range(9):
        parts.append(box((5.4, 0.18, 0.15), loc=(0, 2.4 + i * 0.9, DECK + 0.55), color="iron"))
    parts.append(cyl(2.0, 0.5, loc=(0, -6, DECK + 0.2), color="wood_dark", segs=20))
    # storm damage: a stove-in hole on the starboard side
    x, z = hull_pt(BEAM, 0, DECK, 0.45)
    parts.append(sphere(2.2, loc=(abs(x) - 0.3, -2, z), scale=(0.5, 1.4, 1.0), color="soot", segs=14, rings=8))
    rnd = random.Random(3)
    for i in range(9):   # splintered planks around the hole
        a = TAU * i / 9
        sp = cone(0.18, rnd.uniform(1.0, 2.0), color="fr_hull_wood", segs=4)
        orient(sp, (0.5, math.cos(a) * 0.7, math.sin(a) * 0.7), loc=(abs(x) + 0.1, -2 + math.cos(a) * 2.4, z + math.sin(a) * 1.7))
        parts.append(sp)
    export(parts, "Frostbound_Sky_Ship_Hull_Midship", CAT,
           notes=f"Crashed sky-ship midship hull, {SEC} long (Y), beam {2 * BEAM}, deck at z={DECK} above the keel, bulwarks "
                 f"to z={DECK + 2.4}. Joins Bow at y=-{SEC / 2} and Stern at y=+{SEC / 2}. Mast step at (0,-6,{DECK + 0.45}).",
           roblox="Anchored. Pivot bottom-centre (keel). Tilt the assembled ship in Studio for the crash pose.")


def sky_ship_hull_bow():
    y0, y1 = -SEC / 2, SEC / 2
    wf = lambda t: BEAM * (1 - (1 - t) ** 2.2)
    kf = lambda t: 4.5 * (1 - t) ** 2
    df = lambda t: DECK + 2.2 * (1 - t) ** 2
    parts = [hull_section(y0, y1, wf, kf, df, n=16)]
    parts += hull_dressing(y0, y1, wf, kf, df, seed=2, n=16, portholes=2)
    parts += deck_planks(y0, y1, wf, df, n=16)
    # stem post + broken bowsprit + a frost-rimed figurehead stump
    stem = [(0, y0 + 0.2, kf(0) + (df(0) - kf(0)) * f) for f in (0.0, 0.5, 1.0)]
    stem = [(0, -SEC / 2 - 0.3, 4.6), (0, -SEC / 2 - 0.6, 10), (0, -SEC / 2 - 0.4, DECK + 4.4)]
    parts.append(tube(stem, 0.6, color="wood_dark", segs=8, smooth=2))
    parts.append(tube([(0, -SEC / 2 + 1, DECK + 3.0), (0, -SEC / 2 - 5, DECK + 6.5), (0.3, -SEC / 2 - 8.2, DECK + 8.3)],
                      [0.7, 0.55, 0.45], color="fr_hull_wood", segs=10, smooth=2))
    for i in range(6):
        a = TAU * i / 6
        sp = cone(0.15, 0.9, color="fr_hull_wood", segs=4)
        orient(sp, (0, -0.6, 0.4), loc=(math.cos(a) * 0.3 + 0.3, -SEC / 2 - 8.2, DECK + 8.3 + math.sin(a) * 0.3))
        parts.append(sp)
    parts.append(rock(0.9, loc=(0, -SEC / 2 - 0.8, DECK + 1.5), color="brass", seed=3, scale=(0.8, 1.2, 1.4)))
    for z in (DECK + 1.0, 6.0):   # anchor hawse + anchor hanging from its chain
        pass
    parts.append(torus(0.5, 0.15, rot=(0, 90, 0), loc=(-wf(0.25) - 0.1, y0 + SEC * 0.25, DECK - 1.5), color="iron", seg=14, seg2=6))
    anc = [lathe([(0.15, 0), (0.15, 4.0), (0.3, 4.2), (0.0, 4.5)], color="iron", segs=8),
           torus(1.4, 0.18, arc=180, rot=(90, 180, 90), loc=(0, 0, 0.6), color="iron", seg=14, seg2=6)]
    for p in anc:
        move(p, rot=(0, 8, 0), loc=(-wf(0.25) - 0.6, y0 + SEC * 0.25, DECK - 7.0))
    parts += anc
    export(parts, "Frostbound_Sky_Ship_Hull_Bow", CAT,
           notes=f"Bow section, {SEC} long; clean joint at y=+{SEC / 2} matching Midship. Rising keel and sheer, stem post, "
                 "snapped bowsprit, anchor at the cathead.", roblox="Anchored. Pivot bottom-centre.")


def sky_ship_hull_stern():
    y0, y1 = -SEC / 2, SEC / 2
    wf = lambda t: BEAM - 2.6 * t ** 1.6
    kf = lambda t: 3.0 * t ** 2.2
    df = lambda t: DECK + (3.0 if t > 0.45 else 3.0 * (t / 0.45) ** 3)
    parts = [hull_section(y0, y1, wf, kf, df, n=14)]
    parts += hull_dressing(y0, y1, wf, kf, df, seed=4, n=14, portholes=2)
    parts += deck_planks(y0, y0 + SEC * 0.45, lambda t: wf(t * 0.45), lambda t: DECK, n=8)
    parts += deck_planks(y0 + SEC * 0.5, y1, lambda t: wf(0.5 + t * 0.5), lambda t: DECK + 3.0, n=8)
    # quarterdeck front wall + stairs, stern gallery windows on the transom
    parts.append(box((2 * BEAM - 2.2, 0.6, 3.4), loc=(0, y0 + SEC * 0.47, DECK + 1.5), color="wood_dark", bevel=0.05, segments=1))
    for k in range(5):
        parts.append(box((3.0, 0.8, 0.3), loc=(BEAM - 4, y0 + SEC * 0.47 - 0.8 - k * 0.75, DECK + 2.9 - k * 0.6), color="fr_deck_wood"))
    wt = wf(1.0)
    for i in range(5):
        x = -wt + 2.0 + i * (2 * wt - 4) / 4
        parts.append(box((1.3, 0.4, 2.0), loc=(x, y1 + 0.1, DECK - 2.5), color="glass_dark"))
        parts.append(box((1.6, 0.5, 0.25), loc=(x, y1 + 0.15, DECK - 3.6), color="brass"))
    parts.append(box((2 * wt - 1, 0.5, 0.4), loc=(0, y1 + 0.2, DECK - 1.2), color="wood_dark"))
    # rudder + the sky-ship's rusted stern propeller and a broken sky-fin
    parts.append(box((0.6, 3.2, 9.0), loc=(0, y1 + 1.4, 6.5), rot=(-6, 0, 0), color="fr_hull_wood", bevel=0.1))
    parts.append(cyl(0.45, 4.0, loc=(0, y1 + 2.0, 3.0), rot=(90, 0, 0), color="iron", segs=12))
    parts.append(cyl(0.9, 1.2, loc=(0, y1 + 4.0, 3.0), rot=(90, 0, 0), color="rust", segs=14))
    for i in range(4):
        bl = slab([(0, -0.4), (3.0, -0.7), (3.6, 0), (3.0, 0.6), (0, 0.4)], 0.18, color="rust")
        move(bl, rot=(0, 25, 0))
        move(bl, rot=(90, 90 * i + 20, 0))
        move(bl, rot=(0, 0, 0), loc=(0, y1 + 4.0, 3.0))
        if i == 2:
            move(bl, scale=None)
        parts.append(bl)
    for side in (-1, 1):
        fin = slab(jag([(0, 0), (7.0, -1.0), (8.5, 1.0), (5.0, 3.2), (0, 3.0)], 0.3, seed=side + 5) if side > 0 else
                   [(0, 0), (4.0, -0.6), (4.6, 1.2), (3.5, 2.8), (0, 3.0)], 0.35, color="rust")
        move(fin, rot=(0, -10 * side, 0))
        move(fin, rot=(0, 0, 90 if side > 0 else 270), loc=(side * (wf(0.7) - 0.2), y0 + SEC * 0.7, DECK - 4))
        if side < 0:
            move(fin, scale=None)
        parts.append(fin)
    export(parts, "Frostbound_Sky_Ship_Hull_Stern", CAT,
           notes=f"Stern section, {SEC} long; joint at y=-{SEC / 2} matches Midship. Raised quarterdeck (+3) where Captain "
                 "Hoarfrost's wheel stands, gallery windows, rudder, rusted propeller and a torn sky-fin.",
           roblox="Anchored. Pivot bottom-centre.")


def sky_ship_deck_section():
    parts = []
    rnd = random.Random(5)
    W, L = 16.0, 16.0
    for i in range(int(W / 0.9)):
        x = -W / 2 + 0.45 + i * 0.9
        ya = -L / 2 + rnd.uniform(0, 2.5) if i % 3 else -L / 2
        yb = L / 2 - rnd.uniform(0, 3.0) if i % 2 else L / 2
        parts.append(box((0.84, yb - ya, 0.3), loc=(x, (ya + yb) / 2, 1.35), color="fr_deck_wood", bevel=0.03, segments=1))
    for y in (-6, 0, 6):
        parts.append(box((W, 0.9, 1.2), loc=(0, y, 0.6), color="wood_dark", bevel=0.05, segments=1))
    # capstan, barrel, rope coil, hatch grating
    parts.append(lathe([(1.4, 1.5), (1.4, 1.9), (0.9, 2.1), (0.8, 3.4), (1.2, 3.6), (1.2, 4.0), (0.0, 4.1)], loc=(3.5, 3.0, 0),
                       color="wood_dark", segs=16))
    for i in range(6):
        a = TAU * i / 6
        parts.append(cyl(0.12, 2.4, loc=(3.5 + math.cos(a) * 1.9, 3.0 + math.sin(a) * 1.9, 3.75), rot=(0, 90, math.degrees(a)),
                         color="fr_hull_wood", segs=6))
    parts.append(lathe([(0.9, 1.5), (1.05, 2.3), (1.05, 2.9), (0.9, 3.7)], loc=(-4.5, -4.0, 0), color="fr_hull_wood", segs=16))
    for z in (1.8, 3.4):
        parts.append(torus(1.0, 0.06, loc=(-4.5, -4.0, z), color="iron", seg=16, seg2=4))
    for k in range(4):
        parts.append(torus(0.9 - k * 0.15, 0.12, loc=(-3.0, 4.0, 1.6 + k * 0.2), color="fr_rope", seg=16, seg2=6))
    parts.append(box((4.0, 4.0, 0.4), loc=(-1, -1, 1.6), color="wood_dark"))
    for i in range(5):
        parts.append(box((3.6, 0.15, 0.12), loc=(-1, -2.6 + i * 0.8, 1.85), color="iron"))
    for i in range(5):
        m = mound(lambda x, y, u: 0.6 * (1 - u * u), lambda a: rnd.uniform(1.4, 2.4) + 0.4 * math.sin(3 * a), nr=4, nt=14, color="snow")
        move(m, loc=(rnd.uniform(-6, 6), rnd.uniform(-6, 6), 1.5))
        parts.append(m)
    export(parts, "Frostbound_Sky_Ship_Deck_Section", CAT,
           notes=f"Torn-off deck fragment {W}x{L} on three beams (deck top z~1.5): capstan, barrel, rope coil, hatch, snow.",
           roblox="Anchored. Pivot bottom-centre. Scatter around the wreck.")


def sky_ship_broken_mast():
    parts = []
    parts.append(cyl(2.2, 0.5, loc=(0, 0, 0.25), color="wood_dark", segs=20))
    parts.append(lathe([(1.25, 0.4), (1.2, 8.0), (1.1, 15.0), (1.05, 17.2)], color="fr_hull_wood", segs=20))
    rnd = random.Random(6)
    for i in range(10):   # splintered break
        a = TAU * i / 10
        h = rnd.uniform(0.8, 2.6)
        sp = cone(0.32, h, color="fr_hull_wood", segs=4)
        move(sp, rot=(rnd.uniform(-12, 12), rnd.uniform(-12, 12), 0), loc=(math.cos(a) * 0.7, math.sin(a) * 0.7, 17.0 + h / 2))
        parts.append(sp)
    for z in (3, 6.5, 10, 13.5):
        parts.append(torus(1.2, 0.12, loc=(0, 0, z), color="iron", seg=20, seg2=5))
    # yard with a frozen, torn sail
    parts.append(tube([(-8.5, -1.3, 13.2), (0, -1.3, 13.0), (8.5, -1.3, 12.6)], [0.3, 0.42, 0.28], color="fr_hull_wood", segs=10, smooth=2))
    parts.append(box((0.9, 0.9, 1.4), loc=(0, -1.0, 13.0), color="iron"))

    def sail_shape(u, v):
        hole = 0
        return (0.0, -0.4 * math.sin(math.pi * u) * v + 0.15 * math.sin(u * 13) * v, 0.6 * v * v * (0.5 - abs(u - 0.5)))
    s = sheet(15.0, 8.0, nx=18, ny=10, shape=sail_shape, color="fr_sail", thickness=0.08)
    for v in s.data.vertices:   # torn lower edge
        if v.co.z < -5.5:
            v.co.z += 2.2 * abs(math.sin(v.co.x * 0.9)) * (abs(v.co.z) - 5.5) / 2.5
    s.data.update()
    move(s, loc=(0, -1.5, 12.8))
    parts.append(s)
    parts.append(cap_layer(s, "snow", thresh=0.4, thick=0.1, lift=0.05))
    for x in (-8.0, 8.0):   # frayed ropes
        parts.append(tube([(x, -1.3, 13), (x * 0.95, -0.5, 8), (x * 0.85, 0.5, 4.5)], 0.07, color="fr_rope", segs=5, smooth=2))
    parts.append(cap_layer(parts[2], "snow", thresh=0.5, thick=0.1))
    for i in range(10):
        L = rnd.uniform(0.5, 1.6)
        x = rnd.uniform(-8, 8)
        parts.append(cone(0.08, L, rot=(180, 0, 0), loc=(x, -1.3, 12.7 - L / 2), color="ice", segs=5))
    export(parts, "Frostbound_Sky_Ship_Broken_Mast", CAT,
           notes="Mainmast snapped at ~18, with its yard and a frozen torn sail (~17 wide). Stands on the Midship mast step.",
           roblox="Anchored. Pivot bottom-centre.")


def sky_ship_wheel_helm():
    parts = []
    parts.append(box((1.6, 1.2, 3.6), loc=(0, 0, 1.8), color="wood_dark", bevel=0.08))
    parts.append(box((2.0, 1.6, 0.3), loc=(0, 0, 0.15), color="wood_dark", bevel=0.05))
    parts.append(box((1.8, 1.4, 0.25), loc=(0, 0, 3.7), color="brass", bevel=0.04))
    parts.append(cyl(0.12, 1.6, loc=(0, -0.9, 3.0), rot=(90, 0, 0), color="iron", segs=8))
    W = []
    W.append(torus(2.0, 0.13, rot=(90, 0, 0), loc=(0, -1.5, 3.0), color="wood_dark", seg=40, seg2=8))
    W.append(torus(0.8, 0.09, rot=(90, 0, 0), loc=(0, -1.5, 3.0), color="wood_dark", seg=24, seg2=6))
    W.append(cyl(0.4, 0.5, rot=(90, 0, 0), loc=(0, -1.5, 3.0), color="brass", segs=14))
    for i in range(8):
        a = TAU * i / 8
        ca, sa = math.cos(a), math.sin(a)
        W.append(strut((0, -1.5, 3.0), (ca * 2.0, -1.5, 3.0 + sa * 2.0), 0.08, color="wood_dark", segs=6))
        h = lathe([(0.08, 0), (0.13, 0.15), (0.1, 0.3), (0.14, 0.5), (0.0, 0.62)], color="wood_dark", segs=8)
        orient(h, (ca, 0, sa), loc=(ca * 2.1, -1.5, 3.0 + sa * 2.1))
        W.append(h)
    parts += W
    # binnacle with the compass
    parts.append(lathe([(0.6, 0), (0.6, 0.2), (0.4, 0.4), (0.35, 2.8), (0.6, 3.0), (0.6, 3.3)], loc=(2.6, 0.4, 0), color="wood_dark", segs=10))
    parts.append(lathe([(0.6, 3.3), (0.62, 3.6), (0.5, 3.95), (0.2, 4.15), (0.0, 4.2)], loc=(2.6, 0.4, 0), color="brass", segs=16))
    parts.append(box((0.5, 0.05, 0.3), loc=(2.6, -0.17, 3.7), color="glass_dark"))
    for p in list(parts):
        pass
    parts.append(cap_layer(parts[0], "frost", thresh=0.5, thick=0.06))
    parts.append(cap_layer(W[0], "frost", thresh=0.55, thick=0.04, lift=0.02))
    export(parts, "Frostbound_Sky_Ship_Wheel_Helm", CAT,
           notes="Ship's wheel (4.2 across) on its wooden helm pedestal with a brass binnacle compass, rimed with frost. "
                 "Captain Hoarfrost stands at -Y. Place on the Stern's quarterdeck.", roblox="Anchored. Pivot bottom-centre.")


def sky_ship_rigging():
    parts = []
    rnd = random.Random(7)
    base = [(-3.6, 0, 0.9), (-1.2, 0, 0.9), (1.2, 0, 0.9), (3.6, 0, 0.9)]
    top = (0, 0.3, 19.0)
    parts.append(box((8.6, 0.8, 0.5), loc=(0, 0, 0.25), color="wood_dark", bevel=0.05))   # channel board
    shrouds = []
    for b in base:
        parts.append(lathe([(0.0, -0.35), (0.3, -0.3), (0.35, 0.0), (0.3, 0.3), (0.0, 0.35)], rot=(90, 0, 0), loc=b, color="wood_dark", segs=10))
        pts = [b, tuple((Vector(b) * 0.5 + Vector(top) * 0.5) + Vector((0, 0.15, -0.3))), top]
        parts.append(tube(pts, 0.11, color="fr_rope", segs=6, smooth=3))
        shrouds.append(pts)
    for k in range(1, 13):   # ratlines
        t = k / 13.5
        row = [Vector(b).lerp(Vector(top), t) for b in base]
        for i in range(3):
            a, c = row[i], row[i + 1]
            mid = (a + c) / 2 - Vector((0, 0, 0.12))
            parts.append(tube([tuple(a), tuple(mid), tuple(c)], 0.05, color="fr_rope", segs=4, smooth=2))
            if rnd.random() < 0.35:
                L = rnd.uniform(0.3, 0.9)
                parts.append(cone(0.05, L, rot=(180, 0, 0), loc=(mid.x, mid.y, mid.z - L / 2 - 0.04), color="ice", segs=4))
    export(parts, "Frostbound_Sky_Ship_Rigging", CAT,
           notes="Frozen shroud ladder (four shrouds, ratlines, deadeyes on a channel board), 8.6 wide at the base converging to "
                 "a point 19 up. Climbable. Run from the hull side to the mast.", roblox="Anchored, use as a TrussPart-like climb (add a climbable hitbox).")


# ------------------------------------------------------------------------------------------------
# frozen helmets
# ------------------------------------------------------------------------------------------------
def helmet(kind, seed=0, s=1.0):
    rnd = random.Random(seed)
    out = []
    if kind == 0:   # hoplite / corinthian
        out.append(lathe([(0.0, 0.62), (0.3, 0.6), (0.48, 0.42), (0.52, 0.1), (0.5, -0.35), (0.42, -0.6), (0.36, -0.62), (0.4, -0.3),
                          (0.42, 0.1), (0.0, 0.25)], color="bronze", segs=16))
        out.append(box((0.08, 0.12, 0.45), loc=(0, -0.5, -0.1), color="bronze"))
        out.append(box((0.6, 0.2, 0.08), loc=(0, -0.47, 0.05), color="soot"))       # eye slots
        out.append(slab([(-0.05, 0.6), (0.45, 0.85), (0.9, 0.55), (0.8, 0.45), (0.4, 0.68), (-0.05, 0.5)], 0.12, rot=(90, 0, 90),
                        color="cloth_brown"))
    elif kind == 1:   # modern army helmet
        out.append(lathe([(0.0, 0.5), (0.3, 0.47), (0.5, 0.3), (0.58, 0.0), (0.66, -0.12), (0.62, -0.16), (0.5, -0.05), (0.0, 0.0)],
                         color="gunmetal", segs=18))
        out.append(torus(0.6, 0.03, loc=(0, 0, -0.1), color="leather_dark", seg=18, seg2=4))
    else:           # medieval great helm
        out.append(lathe([(0.0, 0.55), (0.38, 0.52), (0.45, 0.4), (0.45, -0.55), (0.0, -0.55)], color="iron", segs=12))
        out.append(box((0.62, 0.15, 0.06), loc=(0, -0.42, 0.12), color="soot"))
        out.append(box((0.06, 0.12, 0.6), loc=(0, -0.46, -0.15), color="iron"))
    for o in out:
        move(o, scale=(s, s, s))
    return out


def frozen_helmet_wall():
    parts = []
    L, D, H = 22.0, 5.0, 9.0
    wall = box((L, D, H), loc=(0, 0, H / 2), color="ice_dark")
    subdivide(wall, 8)
    noise_world(wall, 0.45, scale=0.25, seed=2)
    add_noise(wall, 0.15, scale=1.2, seed=3)
    wall["ak_hard"] = False
    clamp_z(wall, 0.0)
    parts.append(wall)
    parts.append(cap_layer(wall, "snow", thresh=0.6, thick=0.25, noise_amt=0.2, seed=1))
    rnd = random.Random(4)
    for i in range(34):
        side = -1 if i < 26 else 1
        x = rnd.uniform(-L / 2 + 1, L / 2 - 1)
        z = rnd.uniform(0.8, H - 1.2)
        hs = helmet(rnd.choice((0, 0, 1, 2)), seed=i, s=rnd.uniform(0.95, 1.15))
        rx, ry, rz = rnd.uniform(-40, 40), rnd.uniform(-60, 60), rnd.uniform(-40, 40)
        for h in hs:
            move(h, rot=(rx + (90 if rnd.random() < 0.2 else 0), ry, rz + (180 if side > 0 else 0)),
                 loc=(x, side * (D / 2 + 0.05) - side * rnd.uniform(0.1, 0.35), z))
            parts.append(h)
    for i in range(6):   # broken spear shafts frozen in
        x = rnd.uniform(-L / 2 + 2, L / 2 - 2)
        a = Vector((rnd.uniform(-0.6, 0.6), -1, rnd.uniform(-0.3, 0.6))).normalized()
        p0 = Vector((x, -D / 2 + 0.5, rnd.uniform(2, 7)))
        parts.append(tube([tuple(p0), tuple(p0 + a * rnd.uniform(2, 4))], 0.08, color="wood_dark", segs=6))
    for i in range(14):   # icicles along the top lip
        x = rnd.uniform(-L / 2 + 1, L / 2 - 1)
        Lc = rnd.uniform(0.6, 1.8)
        parts.append(cone(0.14, Lc, rot=(180, 0, 0), loc=(x, -D / 2 - 0.25, H - 0.6 - Lc / 2), color="ice", segs=5))
    export(parts, "Frostbound_Frozen_Helmet_Wall", CAT,
           notes=f"Ice wall {L} long x {H} tall lining the narrow pass, studded with dozens of broken helmets (hoplite, modern, "
                 "great helm) and spear shafts frozen into its faces (mostly -Y). Mirror/rotate for both sides of The Hot Gates.",
           roblox="Anchored. Pivot bottom-centre.")


def frozen_helmet_cluster():
    parts = []
    rnd = random.Random(8)
    m = mound(lambda x, y, u: 2.2 * (1 - u ** 1.6) + 0.3 * math.sin(x * 0.9) * math.cos(y * 0.7) * (1 - u),
              lambda a: 6.0 + 1.0 * math.sin(3 * a + 1) + 0.6 * math.sin(5 * a), nr=8, nt=40, color="ice")
    parts.append(m)
    parts.append(cap_layer(m, "snow", thresh=0.82, thick=0.15, noise_amt=0.1, seed=3, ragged=0.15))
    for i in range(24):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(0, 5.2)
        u = r / 6.0
        z = 2.2 * (1 - u ** 1.6) - rnd.uniform(0.2, 0.45)
        hs = helmet(rnd.choice((0, 0, 0, 1, 2)), seed=i + 50, s=rnd.uniform(0.95, 1.2))
        rot = (rnd.uniform(-70, 70), rnd.uniform(-70, 70), rnd.uniform(0, 360))
        for h in hs:
            move(h, rot=rot, loc=(math.cos(a) * r, math.sin(a) * r, z + 0.3))
            parts.append(h)
    for i in range(2):   # bronze shield rims half buried
        sh = lathe([(0.0, 0.0), (1.4, 0.1), (1.6, 0.2), (1.6, 0.35), (1.3, 0.3), (0.0, 0.25)], color="bronze", segs=24)
        move(sh, rot=(rnd.uniform(50, 75), 0, rnd.uniform(0, 360)), loc=(rnd.uniform(-3, 3), rnd.uniform(-3, 3), 0.9))
        parts.append(sh)
    for i in range(3):
        a = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0.6, 1.4))).normalized()
        p0 = Vector((rnd.uniform(-3, 3), rnd.uniform(-3, 3), 1.2))
        parts.append(tube([tuple(p0), tuple(p0 + a * rnd.uniform(3, 5))], 0.08, color="wood_dark", segs=6))
        parts.append(cone(0.18, 0.7, loc=tuple(p0 + a * 5.0), color="bronze", segs=5)) if i == 0 else None
    parts = [p for p in parts if p is not None]
    export(parts, "Frostbound_Frozen_Helmet_Cluster", CAT,
           notes="Ice mound (~13 across, ~2.5 tall) heaped with frozen helmets, shields and spears. Scatter along the pass floor.",
           roblox="Anchored. Pivot bottom-centre.")


# ------------------------------------------------------------------------------------------------
# observatory
# ------------------------------------------------------------------------------------------------
OBS_R = 12.0
OBS_H = 12.0


def observatory_base():
    parts = []
    T = 1.0
    door = (-14, 14)   # degrees around -Y (270 deg)
    wins = [(30, 0), (150, 0), (210, 0), (330, 0), (90, 0)]
    # wall ring split around the door gap; windows are lintel-bridged gaps
    gaps = [(270 + door[0], 270 + door[1], 0.0, 8.0)] + [(a - 6, a + 6, 4.0, 8.0) for a, _ in wins]
    gaps.sort()
    a_prev = gaps[-1][1] - 360
    for (a0, a1, z0, z1) in gaps:
        parts.append(revolve([(OBS_R - T, 0), (OBS_R, 0), (OBS_R, OBS_H), (OBS_R - T, OBS_H)], a_prev, a0, segs=max(3, int((a0 - a_prev) / 5)),
                             color="fr_obs_stone"))
        if z0 > 0:
            parts.append(revolve([(OBS_R - T, 0), (OBS_R, 0), (OBS_R, z0), (OBS_R - T, z0)], a0, a1, segs=3, color="fr_obs_stone"))
            sill = revolve([(OBS_R - 0.2, z0 - 0.3), (OBS_R + 0.35, z0 - 0.3), (OBS_R + 0.35, z0), (OBS_R - 0.2, z0)], a0 - 1, a1 + 1, segs=3,
                           color="stone_dark")
            parts.append(sill)
            parts.append(revolve([(OBS_R - T * 0.5 - 0.05, z0), (OBS_R - T * 0.5 + 0.05, z0), (OBS_R - T * 0.5 + 0.05, z1),
                                  (OBS_R - T * 0.5 - 0.05, z1)], a0, a1, segs=3, color="glass_dark"))
        parts.append(revolve([(OBS_R - T, z1), (OBS_R, z1), (OBS_R, OBS_H), (OBS_R - T, OBS_H)], a0, a1, segs=3, color="fr_obs_stone"))
        a_prev = a1
    parts.append(revolve([(OBS_R - 0.2, 0), (OBS_R + 0.6, 0), (OBS_R + 0.6, 1.2), (OBS_R - 0.2, 1.2)], segs=48, color="stone_dark"))   # plinth
    parts.append(revolve([(OBS_R - 0.2, OBS_H - 0.6), (OBS_R + 0.7, OBS_H - 0.4), (OBS_R + 0.7, OBS_H), (OBS_R - T - 0.3, OBS_H)], segs=48,
                         color="stone_dark"))   # cornice / dome seat
    parts.append(cyl(OBS_R - 0.5, 0.6, loc=(0, 0, 0.3), color="concrete_dark", segs=48))    # interior floor
    parts.append(torus(OBS_R - 0.6, 0.15, loc=(0, 0, OBS_H + 0.15), color="rust", seg=48, seg2=6))   # dome rail track
    # doorway: frame, open door, steps under snow
    parts.append(box((4.8, 1.6, 0.6), loc=(0, -OBS_R + 0.3, 8.3), color="stone_dark"))
    parts.append(box((2.6, 0.25, 7.0), loc=(-2.2, -OBS_R - 0.4, 3.9), rot=(0, 0, 60), color="wood_dark", bevel=0.04))
    for k in range(3):
        parts.append(box((6.0 - k * 0.8, 1.2, 0.4), loc=(0, -OBS_R - 1.6 + k * 0.6, 0.2 + k * 0.4), color="stone"))
    rnd = random.Random(2)
    for i in range(8):   # snow banked against the walls
        a = rnd.uniform(0, TAU)
        if abs(math.degrees(a) - 270) < 25:
            continue
        m = mound(lambda x, y, u: 1.4 * (1 - u * u), lambda t: 3.0 + 0.6 * math.sin(3 * t + i), nr=4, nt=16, color="snow")
        move(m, loc=(math.cos(a) * (OBS_R + 1.0), math.sin(a) * (OBS_R + 1.0), 0))
        parts.append(m)
    parts.append(revolve([(OBS_R - 0.1, OBS_H), (OBS_R + 0.7, OBS_H), (OBS_R + 0.5, OBS_H + 0.25), (OBS_R + 0.1, OBS_H + 0.3)], segs=48,
                         color="snow", hard=False))
    export(parts, "Frostbound_Observatory_Base", CAT,
           notes=f"Round masonry drum of the abandoned peak observatory: radius {OBS_R}, {OBS_H} tall, walls 1 thick, open door "
                 "at -Y, five windows, interior floor at z=0.6. Observatory_Dome sits on top (z=12). Empty inside except the "
                 "chair and thermos assets.", roblox="Anchored. Pivot bottom-centre. Interior is walkable.")


def observatory_dome():
    parts = []
    R, T = OBS_R + 0.3, 0.45
    prof = []
    n = 14
    for i in range(n + 1):
        a = math.pi / 2 * i / n
        prof.append((max(R * math.cos(a), 0.05), R * math.sin(a)))
    for i in range(n, -1, -1):
        a = math.pi / 2 * i / n
        prof.append((max((R - T) * math.cos(a), 0.05), (R - T) * math.sin(a)))
    dome = revolve(prof, segs=56, color="fr_dome_paint", hard=False)
    # cut the observing slit: |x| < 1.8 on the +Y half, over the zenith
    bm = bmesh.new()
    bm.from_mesh(dome.data)
    kill = [f for f in bm.faces if abs(f.calc_center_median().x) < 1.8 and f.calc_center_median().y > -2.5]
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    bm.to_mesh(dome.data)
    bm.free()
    parts.append(dome)
    for sx in (-1, 1):   # slit rails cover the cut edges
        pts = []
        for i in range(13):
            a = math.pi / 2 * i / 12
            y = (R - T / 2) * math.cos(a)
            z = (R - T / 2) * math.sin(a)
            pts.append((sx * 1.9, y * math.sqrt(max(0.0, 1 - (1.9 / R) ** 2)), z * math.sqrt(max(0.0, 1 - (1.9 / R) ** 2))))
        pts.append((sx * 1.9, -2.6, pts[-1][2] - 0.25))
        parts.append(tube(pts, 0.35, color="rust", segs=6, flat=1.6, smooth=2))
    # one shutter half-closed over the lower slit
    sh = []
    for i in range(7):
        a = math.pi / 2 * i / 12
        rr = R + 0.15
        sh.append((rr * math.cos(a), rr * math.sin(a)))
    shutter = loft([[(x, y * math.cos(0), z) for (x, y, z) in [(-1.6, yy, zz), (1.6, yy, zz), (1.6, yy - 0.0, zz + 0.25), (-1.6, yy, zz + 0.25)]]
                    for (yy, zz) in sh], color="fr_dome_paint", hard=True)
    parts.append(shutter)
    for i in range(16):   # ribs
        a = TAU * (i + 0.5) / 16
        if abs(math.sin(a)) > 0 and math.sin(a) > 0 and abs(math.cos(a)) * R < 2.5:
            continue
        pts = []
        for k in range(9):
            e = math.pi / 2 * k / 9
            pts.append((math.cos(a) * (R + 0.1) * math.cos(e), math.sin(a) * (R + 0.1) * math.cos(e), (R + 0.1) * math.sin(e)))
        parts.append(tube(pts, 0.12, color="fr_dome_paint", segs=5, smooth=1))
    parts.append(torus(R + 0.05, 0.3, loc=(0, 0, 0.2), color="rust", seg=56, seg2=6))
    parts.append(cap_layer(dome, "snow", thresh=0.55, thick=0.2, noise_amt=0.15, seed=4))
    rnd = random.Random(3)
    for i in range(18):
        a = rnd.uniform(0, TAU)
        if math.sin(a) > 0 and abs(math.cos(a)) * R < 2.5:
            continue
        L = rnd.uniform(0.4, 1.4)
        parts.append(cone(0.1, L, rot=(180, 0, 0), loc=(math.cos(a) * (R + 0.4), math.sin(a) * (R + 0.4), 0.0 - L / 2 + 0.05), color="ice",
                          segs=5))
    export(parts, "Frostbound_Observatory_Dome", CAT,
           notes=f"Observatory dome (radius {R:.1f}) with an observing slit facing +Y over the zenith, slit rails, one shutter, "
                 "snow and icicles. Seats on Observatory_Base at z=12.", roblox="Anchored. Pivot bottom-centre (bottom of the icicles: "
                 "place by its rim ring at z=12 on the base).")


def observatory_telescope():
    parts = []
    parts.append(lathe([(1.6, 0), (1.6, 0.4), (1.1, 0.7), (0.9, 4.0), (1.1, 4.3), (1.1, 4.6)], color="iron", segs=20))   # pier
    parts.append(box((1.6, 1.6, 1.0), loc=(0, 0, 5.1), rot=(0, -20, 0), color="fr_tele_paint", bevel=0.08))
    for sx in (-1, 1):   # fork
        parts.append(box((0.35, 1.0, 3.0), loc=(sx * 1.4, 0, 6.6), color="fr_tele_paint", bevel=0.06))
    tube_parts = []
    tube_parts.append(lathe([(0.0, -4.5), (0.7, -4.5), (0.85, -4.2), (0.85, 4.8), (1.0, 5.0), (1.0, 7.6), (0.92, 7.6), (0.92, 5.2), (0.0, 5.2)],
                            color="fr_tele_paint", segs=24))
    tube_parts.append(cyl(0.88, 0.1, loc=(0, 0, 7.2), color="glass_dark", segs=24))
    for z in (-3.0, 0.0, 3.5):
        tube_parts.append(torus(0.88, 0.07, loc=(0, 0, z), color="brass", seg=24, seg2=5))
    tube_parts.append(cyl(0.95, 0.5, loc=(0, 0, 0), rot=(0, 90, 0), color="brass", segs=16))   # trunnion
    tube_parts.append(lathe([(0.25, -6.0), (0.25, -4.4), (0.4, -4.4), (0.4, -4.6)], color="brass", segs=12))   # focuser / eyepiece
    tube_parts.append(cyl(0.12, 0.8, loc=(0.4, 0, -5.6), rot=(0, 90, 0), color="brass", segs=8))
    tube_parts.append(cyl(0.25, 3.0, loc=(0, 1.1, 2.0), color="fr_tele_paint", segs=12))   # finder scope
    tube_parts.append(box((0.2, 0.5, 0.25), loc=(0, 0.9, 1.0), color="brass"))
    tube_parts.append(box((0.2, 0.5, 0.25), loc=(0, 0.9, 3.0), color="brass"))
    for p in tube_parts:
        move(p, rot=(-50, 0, 0), loc=(0, 0, 7.2))
    parts += tube_parts
    parts.append(cyl(0.12, 2.5, loc=(0, 0.6, 5.0), rot=(70, 0, 0), color="steel", segs=8))
    parts.append(cyl(0.6, 0.7, loc=(0, 1.8, 4.6), rot=(70, 0, 0), color="iron", segs=14))   # counterweight
    parts.append(cap_layer(tube_parts[0], "dust", thresh=0.6, thick=0.04, lift=0.02, noise_amt=0.03))
    export(parts, "Frostbound_Observatory_Telescope", CAT,
           notes="Large brass-fitted refractor on a fork mount and iron pier (~12 tall), aimed up toward the dome slit (+Y). Dusty.",
           roblox="Anchored. Pivot bottom-centre. Place at the observatory centre.")


def observatory_dusty_chair():
    parts = []
    parts.append(box((1.8, 1.7, 0.2), loc=(0, 0, 1.8), color="fr_dusty_wood", bevel=0.05))
    parts.append(box((1.6, 1.5, 0.22), loc=(0, -0.02, 1.98), color="fr_dust_cloth", bevel=0.08, segments=2))   # cushion
    for sx in (-1, 1):
        parts.append(box((0.14, 0.14, 1.9), loc=(sx * 0.75, 0.75, 2.85), rot=(-8, 0, 0), color="fr_dusty_wood"))
        parts.append(box((0.14, 1.4, 0.12), loc=(sx * 0.9, 0.0, 2.6), color="fr_dusty_wood"))     # armrests
        parts.append(box((0.1, 0.1, 0.7), loc=(sx * 0.9, -0.55, 2.2), color="fr_dusty_wood"))
    for z in (2.4, 2.95, 3.5):
        parts.append(box((1.5, 0.1, 0.32), loc=(0, 0.78 + (z - 2.4) * 0.14, z), rot=(-8, 0, 0), color="fr_dusty_wood"))
    parts.append(box((1.7, 0.14, 0.3), loc=(0, 0.92, 3.85), rot=(-8, 0, 0), color="fr_dusty_wood"))
    parts.append(cyl(0.12, 0.9, loc=(0, 0, 1.25), color="iron", segs=10))
    parts.append(cyl(0.28, 0.25, loc=(0, 0, 1.6), color="iron", segs=12))
    for i in range(5):
        a = TAU * i / 5
        parts.append(strut((0, 0, 0.85), (math.cos(a) * 1.0, math.sin(a) * 1.0, 0.35), 0.07, color="iron", segs=6))
        parts.append(sphere(0.13, loc=(math.cos(a) * 1.0, math.sin(a) * 1.0, 0.18), color="rubber", segs=8, rings=6))
    parts.append(cap_layer(parts[1], "dust", thresh=0.6, thick=0.05, lift=0.02, noise_amt=0.02))
    parts.append(cap_layer(parts[0], "dust", thresh=0.6, thick=0.03, lift=0.01))
    export(parts, "Frostbound_Observatory_Dusty_Chair", CAT,
           notes="The night-shift archivist's old swivel chair, grey with dust (~4 tall). One of only two things in the observatory.",
           roblox="Anchored. Pivot bottom-centre. Facing -Y.")


def observatory_thermos():
    parts = []
    parts.append(lathe([(0.0, 0.0), (0.2, 0.0), (0.22, 0.04), (0.22, 0.7), (0.19, 0.78), (0.15, 0.82)], color="fr_thermos_paint", segs=24))
    parts.append(lathe([(0.15, 0.8), (0.155, 0.9), (0.0, 0.92)], color="steel", segs=20))
    parts.append(lathe([(0.0, 0.88), (0.2, 0.88), (0.21, 0.92), (0.21, 1.12), (0.0, 1.12)], color="fr_thermos_paint", segs=24))   # cup
    for z in (0.06, 0.66):
        parts.append(torus(0.222, 0.02, loc=(0, 0, z), color="steel", seg=24, seg2=4))
    h = torus(0.2, 0.035, arc=180, rot=(90, 0, 90), loc=(0.22, 0, 0.42), color="plastic_black", seg=12, seg2=5)
    parts.append(h)
    dent = sphere(0.05, loc=(-0.21, -0.05, 0.4), color="steel", segs=8, rings=5, scale=(0.4, 1.2, 1))
    parts.append(dent)
    parts.append(cap_layer(parts[2], "dust", thresh=0.6, thick=0.01, lift=0.005))
    export(parts, "Frostbound_Observatory_Thermos", CAT,
           notes="Dented steel vacuum flask with cup lid (~1.1 tall). The pickup for the Night-Shift Thermos relic / Night Shift title.",
           roblox="Anchored pickup with a ProximityPrompt. Pivot bottom-centre.")


# ------------------------------------------------------------------------------------------------
# ice, rock, pines
# ------------------------------------------------------------------------------------------------
def ice_spike(h, r, seed, loc, lean=(0, 0), color="ice"):
    rnd = random.Random(seed)
    secs = []
    sides = rnd.choice((5, 6, 7))
    jit = [rnd.uniform(0.8, 1.2) for _ in range(sides)]
    for (t, s) in ((0, 1.0), (0.3, 0.8), (0.6, 0.5), (0.85, 0.22), (1.0, 0.02)):
        loop = []
        for k in range(sides):
            a = TAU * k / sides
            loop.append((math.cos(a) * r * s * jit[k] + lean[0] * t * h, math.sin(a) * r * s * jit[k] + lean[1] * t * h, t * h - 0.3))
        secs.append(loop)
    ob = loft(secs, color=color, hard=False)
    smooth(ob, 1)
    move(ob, loc=loc)
    return ob


def ice_spike_cluster():
    parts = []
    rnd = random.Random(3)
    for i in range(11):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(0, 5) if i else 0
        h = rnd.uniform(5, 16) if i else 18
        parts.append(ice_spike(h, rnd.uniform(0.9, 2.0), i, (math.cos(a) * r, math.sin(a) * r, 0),
                               lean=(math.cos(a) * rnd.uniform(0, 0.3), math.sin(a) * rnd.uniform(0, 0.3)),
                               color=rnd.choice(("ice", "ice", "ice_dark", "frost"))))
    m = mound(lambda x, y, u: 1.0 * (1 - u * u), lambda t: 6.5 + 0.8 * math.sin(3 * t), nr=5, nt=24, color="snow")
    parts.append(m)
    export(parts, "Frostbound_Ice_Spike_Cluster", CAT, notes="Cluster of jagged ice spikes (5-18 tall) on a snow drift, ~14 across.",
           roblox="Anchored. Pivot bottom-centre.")


def frozen_ice_fall():
    parts = []
    rnd = random.Random(5)
    ledge = rock(5.5, loc=(0, 1.5, 15.5), color="stone_dark", seed=2, scale=(1.5, 0.7, 0.5), jitter=0.25)
    parts.append(ledge)
    parts.append(cap_layer(ledge, "snow", thresh=0.5, thick=0.3, noise_amt=0.2, seed=1))
    for i in range(22):   # rippled ice columns cascading over the ledge
        x = rnd.uniform(-7, 7)
        L = rnd.uniform(9, 16)
        pts = [(x, 0.5, 15.5)]
        for k in range(1, 6):
            t = k / 5
            pts.append((x + 0.3 * math.sin(t * 5 + i), -0.6 - 1.2 * t - 0.3 * math.sin(t * 3 + i), 15.5 - L * t))
        rr = [rnd.uniform(0.6, 1.1) * (1 - 0.5 * k / 5) + 0.2 * math.sin(k * 2.0 + i) for k in range(6)]
        if pts[-1][2] < 0.6:
            rr[-1] = rr[-2] * 1.3
        tb = tube(pts, rr, color=rnd.choice(("ice", "ice", "ice_dark")), segs=8, smooth=3)
        add_noise(tb, 0.12, scale=1.5, seed=i)
        parts.append(tb)
    for i in range(16):
        x = rnd.uniform(-7.5, 7.5)
        Lc = rnd.uniform(1.0, 3.5)
        parts.append(cone(0.25, Lc, rot=(180, 0, 0), loc=(x, rnd.uniform(-1.6, 0.5), 13.0 - Lc / 2 - rnd.uniform(0, 3)), color="ice", segs=6))
    pool = mound(lambda x, y, u: 1.2 * (1 - u ** 2), lambda t: 1.0 / math.sqrt((math.cos(t) / 9.0) ** 2 + (math.sin(t) / 4.5) ** 2),
                 nr=6, nt=32, color="ice_dark")
    move(pool, loc=(0, -2.5, 0))
    parts.append(pool)
    export(parts, "Frostbound_Frozen_Ice_Fall", CAT,
           notes="Frozen waterfall ~17 wide, ~18 tall: rippled ice columns pouring off a snowy rock ledge into a frozen pool. Back (+Y) "
                 "goes against a cliff.", roblox="Anchored. Pivot bottom-centre. Climbable.")


def frozen_rock_outcrop():
    parts = []
    rnd = random.Random(7)
    rocks = [rock(5.5, loc=(0, 0, 3.5), color="stone_dark", seed=11, scale=(1.3, 1.0, 0.9), jitter=0.28),
             rock(3.8, loc=(5.5, 2.0, 2.5), color="stone_dark", seed=12, scale=(1.0, 1.0, 1.1), jitter=0.3),
             rock(3.0, loc=(-5.5, -1.5, 1.8), color="stone", seed=13, scale=(1.2, 0.9, 0.8), jitter=0.3)]
    for r in rocks:
        clamp_z(r, 0.0)
        noise_world(r, 0.5, scale=0.35, seed=rnd.randint(0, 99))
        parts.append(r)
        parts.append(cap_layer(r, "snow", thresh=0.55, thick=0.35, noise_amt=0.25, seed=rnd.randint(0, 99)))
    for i in range(18):   # icicles along the overhangs
        a = rnd.uniform(0, TAU)
        L = rnd.uniform(0.6, 2.0)
        parts.append(cone(0.15, L, rot=(180, 0, 0), loc=(math.cos(a) * 6.4, math.sin(a) * 5.0, 3.6 - L / 2), color="ice", segs=5))
    for i in range(4):
        a = rnd.uniform(0, TAU)
        m = mound(lambda x, y, u: 1.0 * (1 - u * u), lambda t: 2.5 + 0.5 * math.sin(3 * t), nr=4, nt=14, color="snow")
        move(m, loc=(math.cos(a) * 7.5, math.sin(a) * 6.0, 0))
        parts.append(m)
    export(parts, "Frostbound_Frozen_Rock_Outcrop", CAT, notes="Snow-capped rock outcrop with icicles, ~20 across, ~8 tall.",
           roblox="Anchored. Pivot bottom-centre.")


def pine_tier(r, h, z, points=11, droop=0.6, seed=0):
    rnd = random.Random(seed)
    verts = [(0, 0, z + h)]
    n = points * 2
    for k in range(n):
        a = TAU * k / n + rnd.uniform(-0.05, 0.05)
        rr = r * (rnd.uniform(0.95, 1.1) if k % 2 == 0 else 0.62)
        dz = -droop if k % 2 == 0 else -droop * 0.3
        verts.append((math.cos(a) * rr, math.sin(a) * rr, z + dz))
    # mid ring for curvature
    for k in range(n):
        a = TAU * k / n
        verts.append((math.cos(a) * r * 0.5, math.sin(a) * r * 0.5, z + h * 0.45))
    verts.append((0, 0, z - droop * 0.2 - 0.3))
    faces = []
    mid0 = 1 + n
    for k in range(n):
        k2 = (k + 1) % n
        faces.append((0, mid0 + k, mid0 + k2))
        faces.append((mid0 + k, 1 + k, 1 + k2, mid0 + k2))
        faces.append((1 + k2, 1 + k, len(verts) - 1))
    ob = mesh_obj(verts, faces, "fr_pine", "tier")
    add_noise(ob, 0.08 * r, scale=1.2, seed=seed)
    return ob


def snowy_pine(H, R, tiers, seed, name, notes):
    rnd = random.Random(seed)
    parts = [tube([(0, 0, -0.2), (0.1, 0, H * 0.5), (0, 0.1, H * 0.95)], [R * 0.09, R * 0.06, 0.05], color="bark_dark", segs=10)]
    for i in range(tiers):
        t = i / (tiers - 1)
        z = H * (0.12 + 0.8 * t)
        r = R * (1 - t) ** 0.9 + 0.5
        h = (H / tiers) * 1.5
        tr = pine_tier(r, h, z, points=rnd.randint(9, 12), droop=0.35 * r, seed=seed * 31 + i)
        parts.append(tr)
        parts.append(cap_layer(tr, "snow", thresh=0.42, thick=0.12, lift=0.04, noise_amt=0.06, seed=i, ragged=0.15))
    parts.append(mound(lambda x, y, u: 0.6 * (1 - u * u), lambda t: R * 0.6 + 0.3 * math.sin(3 * t), nr=4, nt=16, color="snow"))
    export(parts, name, CAT, notes=notes, roblox="Anchored. Pivot bottom-centre.")


def snowy_pine_tall():
    snowy_pine(32, 6.5, 11, 1, "Frostbound_Snowy_Pine_Tall", "Snow-laden pine, ~32 tall, ~14 across.")


def snowy_pine_small():
    snowy_pine(14, 3.4, 7, 2, "Frostbound_Snowy_Pine_Small", "Young snow-laden pine, ~14 tall.")


BUILDERS = [
    ("Frostbound_Sky_Ship_Hull_Bow", sky_ship_hull_bow),
    ("Frostbound_Sky_Ship_Hull_Midship", sky_ship_hull_midship),
    ("Frostbound_Sky_Ship_Hull_Stern", sky_ship_hull_stern),
    ("Frostbound_Sky_Ship_Deck_Section", sky_ship_deck_section),
    ("Frostbound_Sky_Ship_Broken_Mast", sky_ship_broken_mast),
    ("Frostbound_Sky_Ship_Wheel_Helm", sky_ship_wheel_helm),
    ("Frostbound_Sky_Ship_Rigging", sky_ship_rigging),
    ("Frostbound_Frozen_Helmet_Wall", frozen_helmet_wall),
    ("Frostbound_Frozen_Helmet_Cluster", frozen_helmet_cluster),
    ("Frostbound_Observatory_Base", observatory_base),
    ("Frostbound_Observatory_Dome", observatory_dome),
    ("Frostbound_Observatory_Telescope", observatory_telescope),
    ("Frostbound_Observatory_Dusty_Chair", observatory_dusty_chair),
    ("Frostbound_Observatory_Thermos", observatory_thermos),
    ("Frostbound_Ice_Spike_Cluster", ice_spike_cluster),
    ("Frostbound_Frozen_Ice_Fall", frozen_ice_fall),
    ("Frostbound_Frozen_Rock_Outcrop", frozen_rock_outcrop),
    ("Frostbound_Snowy_Pine_Tall", snowy_pine_tall),
    ("Frostbound_Snowy_Pine_Small", snowy_pine_small),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
