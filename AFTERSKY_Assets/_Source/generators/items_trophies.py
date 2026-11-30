"""AFTERSKY boss trophies (GDD section 10 Materials table + Endless Descent drops) -> Items/Boss_Trophies/<Name>.
Hero props of ~1.5-3 studs used in high-end forging; pivot at centre.
Run: AK_TEX=128 xvfb-run -a blender -b --factory-startup --python _Source/generators/items_trophies.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_lib import *  # noqa

CAT = "Items/Boss_Trophies"
TOW_YELLOW = mat("itm_tow_yellow", "painted", "c49a34", rust=0.55)
SANDSTONE = mat("itm_sandstone", "stone", "b39a72")
BELL_BRONZE = mat("itm_bell_bronze", "metal", "9c7a3e", rough=0.32, tarnish=0.45)
SKYWHALE = mat("itm_skywhale_ivory", "bone", "cfc8b2")
CRUST = mat("itm_meteor_crust", "stone", "3a302a")
CHITIN_RED = mat("itm_queen_chitin", "chitin", "7c3b2f")
CHITIN_PALE = mat("itm_queen_belly", "chitin", "c2a48e")
DEEP_IRON = mat("itm_deep_iron", "metal", "2c2d33", rough=0.45)


def note(boss, extra=""):
    return (f"Boss trophy (guaranteed from {boss}); used in high-end forging. Hero pickup / inventory model, "
            f"pivot at centre." + (" " + extra if extra else ""))


def tow_kings_hook():
    p = []
    path = [(0, 0, 0.75), (0, 0, 0.35), (0.0, 0, 0.0), (0.06, 0, -0.32), (0.3, 0, -0.5), (0.55, 0, -0.38), (0.66, 0, -0.1),
            (0.62, 0, 0.12)]
    rad = [0.12, 0.125, 0.135, 0.15, 0.15, 0.13, 0.09, 0.045]
    hk = tube(path, rad, color=TOW_YELLOW, segs=14, smooth=4, flat=0.72)
    p.append(hk)
    p.append(cyl(0.155, 0.26, loc=(0, 0, 0.82), color="steel_dark", segs=16))
    p.append(cyl(0.18, 0.06, loc=(0, 0, 0.98), color="steel_dark", segs=6))
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.5
        p.append(cone(0.04, 0.16, loc=(math.cos(a) * 0.15, math.sin(a) * 0.15, 1.06), color="rust", segs=6))
    p.append(torus(0.16, 0.055, loc=(0, 0, 1.24), rot=(90, 0, 0), color="steel", seg=24, seg2=10))
    # safety latch: spring bar from shank to the tip
    p.append(box((0.04, 0.07, 0.55), loc=(0.32, 0, 0.27), rot=(0, 72, 0), color="steel_light", bevel=0.01))
    p.append(cyl(0.035, 0.1, loc=(0.08, 0, 0.2), rot=(90, 0, 0), color="steel_dark", segs=10))
    # weld beads + scrap plates on the back of the hook
    p.append(box((0.24, 0.2, 0.32), loc=(-0.12, 0, 0.0), rot=(0, 8, 0), color="rust_dark", bevel=0.02))
    for k in range(5):
        p.append(nb(sphere(0.022, loc=(-0.24, -0.08 + 0.04 * k, -0.13 + 0.06 * k), color="steel_dark", segs=8, rings=5)))
    for k in range(4):
        p.append(nb(cyl(0.025, 0.03, loc=(-0.25, -0.06 + 0.04 * (k % 2) * 3, -0.08 + 0.15 * (k // 2)), rot=(0, 90, 0),
                        color="steel", segs=6)))
    # thimble + wire rope loop + ferrule + frayed tail
    p.append(torus(0.12, 0.03, loc=(0, 0, 1.32), rot=(90, 0, 0), color="steel_light", seg=20, seg2=6,
                   scale=(0.8, 1.25, 1)))
    lp = [(-0.11, 0, 1.38), (-0.13, 0, 1.5), (-0.03, 0, 1.62), (0.0, 0, 1.75)]
    lp2 = [(0.11, 0, 1.38), (0.13, 0, 1.5), (0.03, 0, 1.62), (0.0, 0, 1.75)]
    p += rope(lp, 0.035, "steel", strands=3, twist=4, segs=5, smooth_n=3)
    p += rope(lp2, 0.035, "steel", strands=3, twist=4, segs=5, smooth_n=3)
    p.append(cyl(0.07, 0.14, loc=(0, 0, 1.73), color="steel_dark", segs=12))
    p += rope([(0, 0, 1.78), (0.02, 0, 1.95), (0.08, 0, 2.1)], 0.045, "steel", strands=3, twist=4, segs=5, smooth_n=3)
    rnd = random.Random(3)
    for k in range(7):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), 2.5)).normalized()
        o = Vector((0.08, 0, 2.1))
        p.append(tube([tuple(o), tuple(o + d * 0.08), tuple(o + d * 0.15 + Vector((rnd.uniform(-.05, .05), 0, 0)))],
                      [0.012, 0.01, 0.004], color="steel", segs=4, smooth=2))
    export(p, "Tow_Kings_Hook", CAT, note("The Tow-King (Graveyard of Trucks)",
                                         "A crowned, weld-patched tow hook on a frayed wire rope."))


def wardens_keystone():
    p = []
    ks = box((0.85, 0.6, 1.3), color="stone", bevel=0.03, taper=(1.5, 1.0))
    subdivide(ks, 1)
    chip_object(ks, 4, 0.9, seed=3, depth=(0.04, 0.1), zrange=(-0.6, 0.6))
    p.append(ks)
    # carved frame on the front face (-Y), tapered with the stone
    fy = -0.3
    zb, zt = -0.5, 0.5
    for (x0, z0, x1, z1) in ((-0.33, zb, -0.47, zt), (0.33, zb, 0.47, zt)):
        p.append(tube([(x0, fy - 0.01, z0), (x1, fy - 0.01, z1)], 0.03, color="stone_dark", segs=6))
    p.append(tube([(-0.47, fy - 0.01, zt), (0.47, fy - 0.01, zt)], 0.03, color="stone_dark", segs=6))
    p.append(tube([(-0.33, fy - 0.01, zb), (0.33, fy - 0.01, zb)], 0.03, color="stone_dark", segs=6))
    # bronze spire emblem with lit windows
    spire = [(-0.16, -0.38), (0.16, -0.38), (0.12, 0.0), (0.08, 0.18), (0.05, 0.3), (0.0, 0.46), (-0.05, 0.3),
             (-0.08, 0.18), (-0.12, 0.0)]
    em = slab(spire, thickness=0.05, color="bronze")
    move(em, rot=(90, 0, 0), loc=(0, fy - 0.015, 0.0))
    p.append(em)
    for (wx, wz) in ((-0.05, -0.26), (0.05, -0.26), (-0.05, -0.14), (0.05, -0.14), (0.0, -0.02), (0.0, 0.12)):
        p.append(nb(box((0.035, 0.02, 0.05), loc=(wx, fy - 0.042, wz), color="glow_amber")))
    for sx in (-1, 1):
        p.append(tube([(sx * 0.14, fy - 0.03, 0.05), (sx * 0.32, fy - 0.03, 0.2), (sx * 0.4, fy - 0.03, 0.35)],
                      [0.025, 0.02, 0.008], color="bronze", segs=6, smooth=2))
    # iron clamp straps over the top corners
    for sx in (-1, 1):
        x = sx * 0.5
        p.append(box((0.12, 0.68, 0.035), loc=(x, 0, 0.665), color="iron", bevel=0.008))
        for y in (-0.32, 0.32):
            p.append(box((0.12, 0.035, 0.22), loc=(x * 0.98, y * 1.06, 0.56), color="iron", bevel=0.008))
            p.append(nb(cyl(0.022, 0.03, loc=(x * 0.98, y * 1.06 + (0.02 if y > 0 else -0.02), 0.5), rot=(90, 0, 0),
                            color="steel_dark", segs=8)))
    ks_tree = bvh(ks)
    for k in range(3):
        v = vein(ks, (0.3 - 0.3 * k, 0.31, 0.6 - 0.3 * k), (0.2, 0, -1), 0.6, 0.012, "stone_dark", sink=0.3, wander=0.5,
                 seed=k, tree=ks_tree)
        if v:
            p.append(v)
    p += scatter(ks, lambda k, r: rock(r.uniform(0.04, 0.07), color="concrete", seed=k, subdiv=1), 5, seed=4,
                 sink=0.02, zmax=-0.4)
    export(p, "Wardens_Keystone", CAT, note("The Spire Warden (Old Babel)",
                                           "The arch keystone of the Spire, clamped in iron; its spire emblem's windows "
                                           "still burn (_Glow, Neon)."))


def unwritten_antler():
    p = []
    nodes = [(0, 0, 0), (0.08, 0.06, 0.32), (0.24, 0.16, 0.75), (0.42, 0.18, 1.2), (0.5, 0.12, 1.62), (0.45, 0.02, 2.0),
             (0.08, -0.3, 0.5), (0.12, -0.55, 0.72),                            # 6,7 brow tine
             (0.3, -0.18, 0.95), (0.36, -0.42, 1.16),                            # 8,9 bez tine
             (0.66, -0.06, 1.42), (0.86, -0.18, 1.66),                            # 10,11 trez tine
             (0.3, 0.05, 2.3), (0.66, 0.1, 2.22), (0.48, -0.22, 2.3),              # 12-14 crown
             (0.5, 0.42, 1.0), (0.62, 0.56, 1.18)]                              # 15,16 back twig
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (1, 6), (6, 7), (2, 8), (8, 9), (3, 10), (10, 11), (5, 12),
             (5, 13), (5, 14), (2, 15), (15, 16)]
    radii = [0.17, 0.15, 0.13, 0.11, 0.095, 0.08, 0.075, 0.025, 0.065, 0.022, 0.06, 0.02, 0.022, 0.022, 0.022, 0.045,
             0.015]
    ant = skin_body(nodes, edges, radii, color="bark", subdiv=1, lumpy=0.012, seed=2, name="antler")
    p.append(ant)
    p.append(rock(0.21, loc=(0.0, 0.0, 0.03), color="bone_dark", seed=4, subdiv=2, jitter=0.35, scale=(1.1, 1.1, 0.42)))
    skull = rock(0.32, loc=(-0.08, 0.0, -0.12), color="bone", seed=7, subdiv=2, jitter=0.18, scale=(1.3, 1.0, 0.45))
    p.append(skull)
    rnd = random.Random(5)
    tips = [7, 9, 11, 12, 13, 14, 16]
    for k, ti in enumerate(tips):
        x, y, z = nodes[ti]
        p.append(leaf(0.2, 0.11, "paper", loc=(x, y, z - 0.02), rot=(rnd.uniform(140, 200), rnd.uniform(-30, 30),
                                                                     rnd.uniform(0, 360)), curl=25))
        p.append(tube([(x, y, z), (x, y, z - 0.03)], 0.006, color="bark_dark", segs=4))
    p += scatter(ant, lambda k, r: leaf(r.uniform(0.12, 0.17), 0.08, "paper", curl=20), 8, seed=8, sink=-0.005,
                 zmin=0.5)
    v = vein(ant, (0.06, -0.12, 0.3), (0, -0.2, -1), 0.3, 0.022, "ink", sink=0.3, wander=0.2, seed=2, gravity=0.5)
    if v:
        p.append(v)
    export(p, "Unwritten_Antler", CAT, note("The Antlered Unwritten (Rootwild)",
                                           "A branch-grown antler with blank paper leaves, broken off with a piece of "
                                           "the skull."))


def queens_carapace():
    p = []
    sh = shell_bowl(1.1, 0.85, 0.5, 0.06, CHITIN_RED, inner_color=CHITIN_PALE, segs=32, rings=14)
    move(sh, rot=(180, 0, 0))
    p.append(sh)
    tree = bvh(sh)
    for k in range(11):
        a = math.radians(-70 + k * 14)
        x, y = math.sin(a) * 1.1, -math.cos(a) * 0.85
        h = 0.18 + 0.07 * (k % 2)
        o = nb(cone(0.055, h, color=CHITIN_RED, segs=6))
        d = Vector((math.sin(a), -math.cos(a), 0.35)).normalized()
        orient_to(o, d, Vector((x * 0.97, y * 0.97, 0.04)) + d * h * 0.4)
        p.append(o)
    for k in range(5):
        a = math.radians(-44 + 22 * k)
        h = 0.62 if k == 2 else (0.48 if k in (1, 3) else 0.38)
        q = Vector((math.sin(a) * 0.34, -0.12 - math.cos(a) * 0.1, 2.0))
        loc, n, _, _ = tree.ray_cast(q, Vector((0, 0, -1)))
        d = Vector((math.sin(a) * 0.45, -0.25, 1.0)).normalized()
        o = cone(0.09, h, color=CHITIN_RED, segs=8)
        orient_to(o, d, loc + d * h * 0.42)
        p.append(o)
    loc, n, _, _ = tree.ray_cast(Vector((0, -0.42, 2.0)), Vector((0, 0, -1)))
    pearl = mat("itm_queen_pearl", "gem", "efe8da", rough=0.2)
    p.append(sphere(0.1, loc=tuple(loc + n * 0.05), color=pearl, segs=16, rings=10))
    p.append(orient_to(torus(0.1, 0.024, color="gold", seg=18, seg2=6), n, loc + n * 0.02))
    for sx in (-1, 1):
        p.append(sphere(0.075, loc=(sx * 0.24, -0.83, 0.1), color="obsidian", segs=12, rings=8))
        p.append(tube([(sx * 0.32, -0.72, 0.26), (sx * 0.52, -0.2, 0.45), (sx * 0.54, 0.4, 0.34)], [0.04, 0.05, 0.03],
                      color=CHITIN_RED, segs=8, smooth=3))
    p += scatter(sh, lambda k, r: nb(cyl(r.uniform(0.03, 0.055), 0.05, r_top=0.02, color="stone", segs=8)), 14, seed=2,
                 sink=0.005, normal_min_z=0.4)
    p.append(tube([(-0.9, 0.3, 0.22), (-0.6, 0.55, 0.34), (-0.2, 0.7, 0.3), (0.1, 0.8, 0.12)], [0.02, 0.025, 0.02, 0.01],
                  color="kelp", segs=6, smooth=3, flat=0.4))
    for o in p:
        move(o, rot=(34, 0, 0))
    export(p, "Queens_Carapace", CAT, note("The Deep Crab Queen (Drowned Coast)",
                                          "Her crowned red carapace, barnacled, with a brine pearl set in the crown."))


def last_train_bell():
    p = []
    bell = lathe([(0.0, 1.0), (0.2, 0.98), (0.3, 0.88), (0.34, 0.6), (0.38, 0.35), (0.48, 0.12), (0.57, 0.02),
                  (0.58, -0.02), (0.53, -0.02), (0.47, 0.05), (0.34, 0.35), (0.3, 0.6), (0.25, 0.86), (0.0, 0.9)],
                 color=BELL_BRONZE, segs=36)
    p.append(bell)
    p.append(torus(0.345, 0.02, loc=(0, 0, 0.6), color=BELL_BRONZE, seg=36, seg2=6))
    p.append(torus(0.5, 0.018, loc=(0, 0, 0.1), color=BELL_BRONZE, seg=36, seg2=6))
    p.append(cyl(0.12, 0.12, loc=(0, 0, 1.03), color=BELL_BRONZE, segs=16))
    # yoke + trunnions
    for sx in (-1, 1):
        p.append(cyl(0.06, 0.16, loc=(sx * 0.4, 0, 0.82), rot=(0, 90, 0), color="iron", segs=12))
        p.append(box((0.08, 0.18, 1.2), loc=(sx * 0.5, 0, 0.32), color="iron", bevel=0.015))
        p.append(box((0.18, 0.4, 0.06), loc=(sx * 0.5, 0, -0.3), color="iron", bevel=0.012))
        for y in (-0.13, 0.13):
            p.append(nb(cyl(0.025, 0.04, loc=(sx * 0.5, y, -0.25), color="steel_dark", segs=6)))
    p.append(box((1.18, 0.32, 0.06), loc=(0, 0, -0.36), color="iron", bevel=0.015))
    # crank lever + pull rope
    p.append(box((0.06, 0.5, 0.06), loc=(0.6, 0.22, 0.82), rot=(25, 0, 0), color="iron", bevel=0.01))
    p.append(tube([(0.6, 0.45, 0.93), (0.62, 0.5, 0.7), (0.6, 0.52, 0.4), (0.56, 0.5, 0.15)], 0.022, color="burlap",
                  segs=6, smooth=3))
    # ghost-lit clapper
    p.append(tube([(0, 0, 0.88), (0, 0, 0.3)], 0.03, color="iron", segs=8))
    p.append(sphere(0.1, loc=(0, 0, 0.22), color="glow_silverblue", segs=16, rings=10))
    p.append(torus(0.515, 0.008, loc=(0, 0, 0.0), color="glow_silverblue", seg=40, seg2=4))
    export(p, "Last_Train_Bell", CAT, note("The Last Train (Underway)",
                                          "The ghost train's bronze bell in its iron yoke; the spectral clapper and rim "
                                          "light are _Glow (Neon)."))


def sphinx_riddle_stone():
    p = []
    prof = [(-0.45, -0.85), (0.45, -0.85), (0.42, 0.55)]
    for k in range(9):
        a = math.radians(k * 180 / 8)
        prof.append((0.42 * math.cos(a), 0.55 + 0.42 * math.sin(a)))
    prof.append((-0.42, 0.55))
    seen = []
    for q in prof:
        if not seen or (abs(q[0] - seen[-1][0]) > 1e-4 or abs(q[1] - seen[-1][1]) > 1e-4):
            seen.append(q)
    st = slab(seen[:-1] if seen[-1] == seen[0] else seen, thickness=0.28, color=SANDSTONE, name="stela")
    move(st, rot=(90, 0, 0))
    chip_object(st, 3, 0.8, seed=6, depth=(0.03, 0.08), zrange=(-0.5, 0.6))
    p.append(st)
    p.append(box((1.1, 0.48, 0.18), loc=(0, 0, -0.93), color=SANDSTONE, bevel=0.03))
    fy = -0.14
    p.append(revolve([(0.2, -0.03), (0.27, -0.03), (0.27, 0.03), (0.2, 0.03)], "gold", segs=32,
                     loc=(0, fy - 0.01, 0.55), rot=(90, 0, 0)))
    p.append(cyl(0.205, 0.03, loc=(0, fy - 0.005, 0.55), rot=(90, 0, 0), color="mirror", segs=32))
    for k in range(12):
        a = 2 * math.pi * k / 12
        p.append(nb(box((0.03, 0.02, 0.07), loc=(math.cos(a) * 0.31, fy - 0.012, 0.55 + math.sin(a) * 0.31),
                        rot=(0, -math.degrees(a) + 90, 0), color="gold")))
    rnd = random.Random(7)
    for row in range(5):
        z = 0.12 - row * 0.17
        x = -0.32
        while x < 0.3:
            w = rnd.choice((0.05, 0.08, 0.12))
            kind = rnd.random()
            col = "glow_amber" if (row + int(x * 10)) % 4 == 0 else "stone_dark"
            if kind < 0.4:
                p.append(nb(box((w, 0.02, 0.025), loc=(x + w / 2, fy - 0.005, z), color=col)))
            elif kind < 0.7:
                p.append(nb(box((0.022, 0.02, 0.1), loc=(x + 0.02, fy - 0.005, z), color=col)))
                w = 0.04
            else:
                p.append(nb(revolve([(0.025, -0.01), (0.04, -0.01), (0.04, 0.01), (0.025, 0.01)], col, segs=10,
                                    loc=(x + 0.04, fy - 0.005, z), rot=(90, 0, 0))))
                w = 0.08
            x += w + 0.04
    for sx in (-1, 1):
        p.append(box((0.08, 0.06, 1.25), loc=(sx * 0.36, fy - 0.0, -0.15), color="stone_dark", bevel=0.01))
    p += scatter(st, lambda k, r: rock(r.uniform(0.03, 0.06), color="sand", seed=k, subdiv=1, scale=(1, 1, 0.5)), 6,
                 seed=3, sink=0.01, normal_min_z=0.5)
    export(p, "Sphinx_Riddle_Stone", CAT, note("The Mirror Sphinx (Glasslands)",
                                              "A sandstone stela with a gold-ringed mirror and carved riddle-glyphs; a few "
                                              "glyphs still glow (_Glow, Neon)."))


def hoarfrost_compass():
    p = []
    p.append(lathe([(0.0, -0.9), (0.32, -0.9), (0.34, -0.84), (0.22, -0.7), (0.18, -0.3), (0.2, -0.05), (0.3, 0.05),
                    (0.0, 0.05)], color="wood_dark", segs=24))
    for z in (-0.78, -0.15):
        p.append(strap_ring(0.2 if z > -0.5 else 0.27, 0.05, 0.015, "brass", loc=(0, 0, z), segs=24))
    p.append(torus(0.52, 0.035, loc=(0, 0, 0.3), rot=(90, 0, 0), color="brass", seg=36, seg2=8))
    for sx in (-1, 1):
        p.append(tube([(sx * 0.3, 0, 0.05), (sx * 0.48, 0, 0.12), (sx * 0.52, 0, 0.3)], 0.035, color="brass", segs=8,
                      smooth=2))
        p.append(cyl(0.04, 0.12, loc=(sx * 0.47, 0, 0.3), rot=(0, 90, 0), color="brass", segs=10))
    p.append(torus(0.44, 0.03, loc=(0, 0, 0.3), rot=(0, 90, 0), color="brass", seg=36, seg2=8))
    bowl = lathe([(0.0, 0.08), (0.2, 0.09), (0.36, 0.18), (0.4, 0.32), (0.37, 0.36), (0.0, 0.36)], color="brass", segs=32)
    p.append(bowl)
    p.append(nb(cyl(0.34, 0.012, loc=(0, 0, 0.365), color="paper", segs=32)))
    p.append(nb(slab(star_poly(8, 0.3, 0.08, rot=90), thickness=0.008, color="ink", name="rose")))
    move(p[-1], loc=(0, 0, 0.373))
    p.append(nb(slab(star_poly(4, 0.33, 0.06, rot=90), thickness=0.01, color="paint_red", name="rose4")))
    move(p[-1], loc=(0, 0, 0.378))
    for k in range(16):
        a = 2 * math.pi * k / 16
        p.append(nb(box((0.008, 0.03 if k % 2 else 0.05, 0.004), loc=(math.cos(a) * 0.32, math.sin(a) * 0.32, 0.373),
                        rot=(0, 0, math.degrees(a) - 90), color="ink")))
    needle = slab([(0, -0.28), (0.035, 0), (0, 0.28), (-0.035, 0)], thickness=0.014, color="steel_light")
    move(needle, rot=(0, 0, -20), loc=(0, 0, 0.392))
    p.append(nb(needle))
    p.append(nb(cyl(0.025, 0.03, loc=(0, 0, 0.395), color="brass", segs=10)))
    nt = Vector((math.sin(math.radians(20)) * 0.27, math.cos(math.radians(20)) * 0.27, 0.4))
    p.append(sphere(0.02, loc=tuple(nt), color="glow_ice", segs=8, rings=6))
    p.append(revolve([(0.37, 0.33), (0.41, 0.33), (0.41, 0.4), (0.37, 0.4)], "brass", segs=32))
    # hoarfrost: ice crust, rime spikes, icicles
    p += scatter(bowl, lambda k, r: rock(r.uniform(0.04, 0.08), color="ice", seed=k, subdiv=2, scale=(1, 1, 0.45)), 8,
                 seed=3, sink=0.015, zmin=0.2)
    for k in range(9):
        a = math.radians(200 + k * 15)
        p.append(nb(cone(0.025, 0.12 + 0.05 * (k % 3), loc=(math.cos(a) * 0.52, 0.0, 0.3 + math.sin(a) * 0.52 - 0.04),
                         rot=(180, 0, 0), color="ice", segs=6)))
    for k in range(7):
        a = math.radians(-60 + k * 20)
        p.append(nb(cone(0.03, 0.14 + 0.04 * (k % 2), loc=(math.sin(a) * 0.3, -math.cos(a) * 0.3, 0.04), rot=(180, 0, 0),
                         color="ice", segs=6)))
    p += scatter(p[0], lambda k, r: nb(cone(r.uniform(0.012, 0.02), r.uniform(0.04, 0.07), color="frost", segs=5)), 18,
                 seed=5, sink=0.006, normal_min_z=0.2)
    export(p, "Hoarfrost_Compass", CAT, note("Captain Hoarfrost (Frostbound Reach)",
                                            "The sky-ship's binnacle compass, gimballed in brass and rimed with ice; "
                                            "the needle's north tip glows (_Glow, Neon)."))


def heart_of_the_crater():
    p = []
    p.append(ico(0.5, color="glow_whitegold", subdiv=3))
    rnd = random.Random(9)
    dirs = [Vector(d).normalized() for d in ((0, 0, 1), (0, 0, -1), (1, 0, 0.2), (-1, 0, 0.2), (0, 1, 0.1), (0, -1, 0.1),
                                             (0.7, 0.7, -0.6), (-0.7, -0.7, -0.6), (0.7, -0.7, 0.7), (-0.7, 0.7, 0.7),
                                             (0.75, -0.65, -0.5), (-0.6, 0.7, -0.5), (0.7, 0.7, 0.6), (-0.7, -0.6, 0.6))]
    for k, d in enumerate(dirs):
        pl = rock(0.3, color=CRUST if k % 3 else METEOR_D, seed=k + 2, subdiv=2, jitter=0.25,
                  scale=(1.0, 0.9, 0.35))
        orient_to(pl, d, d * 0.52, spin=rnd.uniform(0, 6.28))
        p.append(pl)
    for (a, b, r) in (((-0.12, 0.0, 0.45), (-0.2, 0.05, 0.85), 0.11), ((0.14, -0.02, 0.45), (0.25, -0.05, 0.8), 0.09),
                      ((0.0, 0.18, 0.42), (0.05, 0.3, 0.72), 0.07)):
        av, bv = Vector(a), Vector(b)
        p.append(tube([a, tuple((av + bv) / 2 + Vector((0.02, 0, 0.02))), b], [r * 1.2, r, r * 0.95], color=CRUST,
                      segs=12, smooth=2))
        d = (bv - av).normalized()
        p.append(orient_to(cyl(r * 0.72, 0.014, color="glow_fire", segs=12), d, bv - d * 0.002))
    for k in range(7):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.6, 1))).normalized()
        c = crystal_point(rnd.uniform(0.07, 0.11), rnd.uniform(0.28, 0.42), "crystal", seed=k)
        orient_to(c, d, d * 0.45, spin=rnd.uniform(0, 3))
        p.append(c)
    export(p, "Heart_of_the_Crater", CAT, note("The Crater Heart (The Wound)",
                                              "The first fallen star's still-beating core: white-gold light through a "
                                              "broken meteor crust (_Glow, Neon). Add a slow pulse to the glow."))


METEOR_D = mat("itm_meteor_dark", "stone", "221c19")


def star_eater_fang():
    p = []
    path = [(0, 0, -1.15), (0, 0.0, -0.7), (0, -0.05, -0.1), (0, -0.2, 0.5), (0, -0.45, 1.0), (0, -0.62, 1.25)]
    fang = tube(path, [0.3, 0.32, 0.27, 0.17, 0.06, 0.005], color=SKYWHALE, segs=16, smooth=4, flat=0.85)
    p.append(fang)
    p.append(rock(0.3, loc=(0, 0.02, -1.2), color="bone_dark", seed=3, subdiv=2, jitter=0.3, scale=(1.05, 0.95, 0.5)))
    tree = bvh(fang)
    # star-lit scrimshaw: a small constellation engraved and glowing
    stars = [(0.05, -0.28, 0.3), (0.12, -0.25, -0.05), (0.2, -0.2, -0.4), (0.24, -0.1, -0.7), (0.1, -0.27, 0.6)]
    prevp = None
    for k, s in enumerate(stars):
        loc, n, _, _ = tree.find_nearest(Vector(s))
        p.append(orient_to(sparkle(0.045, "glow_star", points=4, thick=0.02), n, loc + n * 0.002))
        if prevp is not None:
            pts = [tuple(prevp + (loc - prevp) * t) for t in [i / 6 for i in range(7)]]
            pts2 = []
            for q in pts:
                lq, nq, _, _ = tree.find_nearest(Vector(q))
                pts2.append(tuple(lq - nq * 0.002))
            p.append(tube(pts2, 0.008, color="glow_star", segs=4))
        prevp = loc
    p += scatter(fang, lambda k, r: crystal_point(0.04, r.uniform(0.06, 0.12), "crystal", seed=k), 6, seed=4,
                 sink=0.02, zmin=0.2, zmax=0.9)
    for z in (-0.85, -0.72):
        p.append(strap_ring(0.315, 0.07, 0.02, "leather_dark", loc=(0, 0, z), segs=24))
    p.append(tube([(0.32, 0, -0.78), (0.42, -0.05, -0.95), (0.4, -0.1, -1.15)], 0.018, color="leather", segs=6,
                  smooth=2))
    p.append(sphere(0.04, loc=(0.4, -0.1, -1.19), color="bone_white", segs=10, rings=6))
    for o in p:
        move(o, rot=(0, -20, 0))
    export(p, "Star_Eater_Fang", CAT, note("The Star-Eater (Skyfall Isles)",
                                          "A sky-whale fang with swallowed star shards and a glowing constellation "
                                          "scrimshaw (_Glow, Neon)."))


def warden_sigil():
    p = []
    R = 0.6
    p.append(lathe([(0.0, -0.06), (R, -0.06), (R + 0.03, -0.03), (R + 0.03, 0.03), (R, 0.06), (R - 0.07, 0.06),
                    (R - 0.08, 0.03), (0.0, 0.03)], color=DEEP_IRON, segs=40))
    for k in range(10):
        a = 2 * math.pi * k / 10
        p.append(box((0.08, 0.06, 0.13), loc=(math.cos(a) * (R + 0.04), math.sin(a) * (R + 0.04), 0),
                     rot=(0, 0, math.degrees(a)), color="steel_dark", bevel=0.01))
    for i, (w, h) in enumerate(((0.5, 0.1), (0.4, 0.1), (0.3, 0.1), (0.2, 0.1), (0.1, 0.1))):
        z = 0.22 - i * 0.12
        p.append(box((w, h * 0.85, 0.05), loc=(0, z, 0.05), color="void"))
        p.append(nb(box((w + 0.03, h * 0.85 + 0.03, 0.03), loc=(0, z, 0.04), color="glow_void_edge")))
    p.append(slab([(-0.05, -0.38), (0.05, -0.38), (0.0, -0.48)], thickness=0.05, color="void"))
    move(p[-1], loc=(0, 0, 0.05))
    p.append(nb(revolve([(R - 0.12, 0.035), (R - 0.105, 0.035), (R - 0.105, 0.055), (R - 0.12, 0.055)], "glow_void_edge",
                        segs=40)))
    p.append(torus(0.1, 0.03, loc=(0, R + 0.12, 0), rot=(0, 90, 0), color="steel_dark", seg=18, seg2=6))
    p.append(box((0.12, 0.08, 0.1), loc=(0, R + 0.02, 0), color=DEEP_IRON, bevel=0.012))
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        p.append(nb(cyl(0.025, 0.03, loc=(math.cos(a) * (R - 0.04), math.sin(a) * (R - 0.04), 0.065), color="silver",
                        segs=8)))
    for o in p:
        move(o, rot=(70, 0, 20))
    export(p, "Warden_Sigil", CAT, note("a Descent Warden (every 10 floors of the Endless Descent)",
                                       "An iron sigil of the descending tower; black-light inlay with thin white "
                                       "edges (_Glow, Neon)."))


def depth_lord_crown():
    p = []
    p.append(revolve([(0.42, 0.0), (0.5, 0.0), (0.52, 0.06), (0.5, 0.22), (0.44, 0.24), (0.42, 0.22)], DEEP_IRON, segs=40))
    p.append(nb(revolve([(0.505, 0.04), (0.53, 0.05), (0.53, 0.08), (0.505, 0.09)], "silver", segs=40)))
    p.append(nb(revolve([(0.505, 0.16), (0.53, 0.17), (0.53, 0.2), (0.505, 0.21)], "silver", segs=40)))
    tines = []
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        c, s = math.cos(a), math.sin(a)
        base = Vector((c * 0.47, s * 0.47, 0.2))
        tip_z = 0.85 if k == 0 else 0.68
        blade_ = slab([(-0.09, 0), (0.09, 0), (0.035, tip_z * 0.7), (0.0, tip_z), (-0.035, tip_z * 0.7)], thickness=0.05,
                      color=DEEP_IRON)
        move(blade_, rot=(90, 0, math.degrees(a) + 90), loc=tuple(base))
        p.append(blade_)
        top = base + Vector((0, 0, tip_z))
        if k == 0:     # The Nameless: a blank void orb
            orb = sphere(0.075, loc=tuple(top + Vector((0, 0, 0.05))), color="void", segs=14, rings=10)
            p.append(orb)
            p.append(torus(0.08, 0.006, loc=tuple(top + Vector((0, 0, 0.05))), rot=(90, 0, math.degrees(a)),
                           color="glow_void_edge", seg=24, seg2=4))
        elif k == 1:   # The Hollow Choir: a small bell
            p.append(lathe([(0.0, 0.1), (0.04, 0.09), (0.05, 0.03), (0.07, -0.02), (0.0, -0.02)], color="silver",
                           segs=12, loc=tuple(top + Vector((0, 0, 0.02)))))
        elif k == 2:   # The Ink Leviathan: a curled hook
            hp = [(0, 0, 0), (0.02, 0, 0.08), (0.08, 0, 0.13), (0.12, 0, 0.08), (0.09, 0, 0.03)]
            t = tube(hp, [0.03, 0.028, 0.022, 0.015, 0.004], color="ink", segs=8, smooth=3)
            move(t, rot=(0, 0, math.degrees(a) + 90), loc=tuple(top - Vector((0, 0, 0.03))))
            p.append(t)
        elif k == 3:   # The Clockless: a broken clock hand over a dial
            d = cyl(0.07, 0.025, color="silver", segs=16)
            move(d, rot=(90, 0, math.degrees(a) + 90), loc=tuple(top + Vector((0, 0, 0.03))))
            p.append(d)
            h = box((0.012, 0.02, 0.1), color="void")
            move(h, rot=(0, 0, math.degrees(a) + 90), loc=tuple(top + Vector((c * 0.015, s * 0.015, 0.06))))
            p.append(nb(h))
        else:          # The Mirror Legion: a diamond mirror
            m = slab([(0, -0.08), (0.06, 0), (0, 0.08), (-0.06, 0)], thickness=0.02, color="mirror")
            move(m, rot=(90, 0, math.degrees(a) + 90), loc=tuple(top + Vector((0, 0, 0.04))))
            p.append(m)
        gem_ = sphere(0.045, loc=tuple(base + Vector((c * 0.03, s * 0.03, 0.12))), color="void", segs=12, rings=8)
        p.append(gem_)
        rg = torus(0.05, 0.008, color="glow_void_edge", seg=20, seg2=4)
        orient_to(rg, (c, s, 0), base + Vector((c * 0.055, s * 0.055, 0.12)))
        p.append(rg)
    for k in range(10):
        a = 2 * math.pi * (k + 0.5) / 10
        p.append(nb(cone(0.03, 0.12, loc=(math.cos(a) * 0.47, math.sin(a) * 0.47, 0.26), color=DEEP_IRON, segs=6)))
    export(p, "Depth_Lord_Crown", CAT, note("a Depth Lord (every 100 floors of the Endless Descent)",
                                           "Black-iron crown with a tine for each of the five Depth Lords; void gems "
                                           "edged in white light (_Glow, Neon)."))


BUILDERS = [("Tow_Kings_Hook", tow_kings_hook), ("Wardens_Keystone", wardens_keystone),
            ("Unwritten_Antler", unwritten_antler), ("Queens_Carapace", queens_carapace),
            ("Last_Train_Bell", last_train_bell), ("Sphinx_Riddle_Stone", sphinx_riddle_stone),
            ("Hoarfrost_Compass", hoarfrost_compass), ("Heart_of_the_Crater", heart_of_the_crater),
            ("Star_Eater_Fang", star_eater_fang), ("Warden_Sigil", warden_sigil), ("Depth_Lord_Crown", depth_lord_crown)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
