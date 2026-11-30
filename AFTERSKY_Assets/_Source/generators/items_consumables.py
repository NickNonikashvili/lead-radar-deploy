"""AFTERSKY Star Shop consumables and service scrolls (GDD section 11) -> Items/Consumables/<Name>.
Every physical shop item: flasks, tonics, bombs, kits, torches, matches, feather, ward and the two reset scrolls.
Pivot at centre.
Run: AK_TEX=128 xvfb-run -a blender -b --factory-startup --python _Source/generators/items_consumables.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_lib import *  # noqa

CAT = "Items/Consumables"
TONIC_GLASS = mat("itm_tonic_glass", "glass", "4a5f86", rough=0.05)
TEA_TIN = mat("itm_tea_tin", "painted", "3f5f48", rust=0.25)
TEA_LEAF = mat("itm_tealeaf", "plant", "3d3a22")
WRAPPER = mat("itm_wrapper", "plastic", "d6cfe6", rough=0.18)
WRAPPER2 = mat("itm_wrapper2", "plastic", "e6d39c", rough=0.18)
ANTIDOTE = mat("itm_antidote", "water", "4e8f3c")
CAN_GREY = mat("itm_can_grey", "painted", "6a6d6e", rust=0.4)
MATCHBOX = mat("itm_matchbox", "painted", "a8402e", rust=0.0)
CARD = mat("itm_cardboard", "paper", "b89a6c", ink=0.0)
MATCHHEAD = mat("itm_matchhead", "painted", "8a2a22", rust=0.0)
SEALWAX = mat("itm_sealwax", "wax", "5c1a1e")
PARCH = mat("itm_parchment", "paper", "d9c9a0", ink=0.15)
TWINE = mat("itm_twine", "fabric", "8f7b55", weave=0.02, coarse=0.6)
LABEL = mat("itm_label", "paper", "d6c9a8", ink=0.2)
INK_GLASS = mat("itm_ink_glass", "glass", "17131f", rough=0.05)


def note(effect, extra=""):
    return f"Star Shop consumable ({effect}). Inventory / world model, pivot at centre." + (" " + extra if extra else "")


def ampoule(x, y, z, liquid, scale=1.0):
    s = scale
    prof = [(0, 0), (0.05 * s, 0.005 * s), (0.062 * s, 0.03 * s), (0.062 * s, 0.24 * s), (0.04 * s, 0.28 * s),
            (0.026 * s, 0.3 * s), (0.026 * s, 0.33 * s)]
    out = [o for o in vessel(prof, 0.2 * s, glass="glass", liquid=liquid, segs=16, loc=(x, y, z)) if o]
    out.append(cyl(0.032 * s, 0.05 * s, loc=(x, y, z + 0.345 * s), color="brass", segs=12))
    out.append(nb(cyl(0.02 * s, 0.012 * s, loc=(x, y, z + 0.375 * s), color="brass", segs=10)))
    return out


def ember_flask_refill():
    p = []
    for k, x in enumerate((-0.17, 0.0, 0.17)):
        p += ampoule(x, 0.0, 0.0, "glow_ember", 1.35)
        p.append(strap_ring(0.085, 0.07, 0.016, "leather_dark", loc=(x, 0.0, 0.17), segs=18))
    p.append(box((0.58, 0.05, 0.16), loc=(0, 0.085, 0.17), color="leather", bevel=0.01))
    p.append(box((0.64, 0.035, 0.05), loc=(0, 0.1, 0.17), color="leather_dark", bevel=0.008))
    p.append(ring_slab(0.02, 0.035, 0.012, "brass", loc=(0.3, 0.12, 0.17), rot=(90, 0, 0), segs=12))
    p.append(nb(cyl(0.02, 0.02, loc=(-0.3, 0.12, 0.17), rot=(90, 0, 0), color="brass", segs=10)))
    export(p, "Ember_Flask_Refill", CAT, note("refills all 3 Ember Flask charges",
                                              "Three ember ampoules in a leather clip; ember fill is _Glow (Neon)."))


def greater_ember_flask():
    p = []
    prof = [(0, 0), (0.15, 0.005), (0.28, 0.08), (0.32, 0.22), (0.28, 0.36), (0.14, 0.45), (0.07, 0.49), (0.065, 0.62),
            (0.08, 0.64), (0.08, 0.66)]
    p += [o for o in vessel(prof, 0.33, glass="glass", liquid="glow_fire", segs=28) if o]
    p.append(strap_ring(0.315, 0.09, 0.02, "leather", loc=(0, 0, 0.2), segs=28))
    for z in (0.16, 0.24):
        p.append(nb(torus(0.335, 0.008, loc=(0, 0, z), color="leather_dark", seg=28, seg2=4)))
    p.append(strap_ring(0.068, 0.07, 0.014, "brass", loc=(0, 0, 0.56), segs=18))
    p.append(cork(0.06, 0.07, 0.1, loc=(0, 0, 0.7)))
    for a in (0, 90):
        t = tube([(-0.075, 0, 0.6), (-0.075, 0, 0.72), (0, 0, 0.765), (0.075, 0, 0.72), (0.075, 0, 0.6)], 0.008,
                 color="brass", segs=5, smooth=2)
        move(t, rot=(0, 0, a))
        p.append(t)
    p.append(tube([(0.07, 0, 0.56), (0.18, -0.05, 0.5), (0.24, -0.08, 0.42)], 0.008, color=TWINE, segs=5, smooth=2))
    p.append(box((0.1, 0.006, 0.13), loc=(0.26, -0.09, 0.35), rot=(0, 0, 20), color=LABEL))
    p.append(nb(sparkle(0.03, "glow_fire", loc=(0.262, -0.095, 0.36), rot=(90, 0, 20), thick=0.004)))
    export(p, "Greater_Ember_Flask", CAT, note("heals 70% over 3 s, one use",
                                               "A large leather-banded flask of liquid ember (_Glow, Neon)."))


def starlit_tonic():
    p = []
    prof = [(0, 0), (0.1, 0.005), (0.12, 0.03), (0.12, 0.4), (0.1, 0.45), (0.045, 0.52), (0.035, 0.7), (0.045, 0.72),
            (0.045, 0.74)]
    p += [o for o in vessel(prof, 0.36, glass=TONIC_GLASS, liquid="glow_stardust", segs=24) if o]
    p.append(cyl(0.03, 0.06, loc=(0, 0, 0.77), color="gold", segs=12))
    st = slab(star_poly(5, 0.08, 0.035), thickness=0.03, color="gold", name="star")
    move(st, rot=(90, 0, 0), loc=(0, 0, 0.86))
    p.append(st)
    p.append(torus(0.042, 0.012, loc=(0, 0, 0.6), color="cloth_blue", seg=16, seg2=5))
    for sx in (-1, 1):
        p.append(tube([(0.04, 0, 0.6), (0.08, sx * 0.03, 0.55), (0.1, sx * 0.05, 0.45)], [0.014, 0.012, 0.01],
                      color="cloth_blue", segs=5, smooth=2, flat=0.3))
    p.append(box((0.13, 0.008, 0.16), loc=(0, -0.122, 0.2), color=LABEL))
    p.append(nb(sparkle(0.045, "gold", loc=(0, -0.128, 0.22), rot=(90, 0, 0), thick=0.004, points=5, inner=0.45)))
    p += scatter(p[0], lambda k, r: ico(r.uniform(0.006, 0.012), color="glow_star", subdiv=1), 10, seed=3, sink=-0.002)
    export(p, "Starlit_Tonic", CAT, note("+25% XP for 30 minutes",
                                         "A slim blue bottle of starlight with a gold star stopper (_Glow, Neon)."))


def fortune_tea():
    p = []
    p.append(cyl(0.2, 0.42, loc=(0, 0, 0.21), color=TEA_TIN, segs=24))
    for z in (0.03, 0.39):
        p.append(strap_ring(0.2, 0.03, 0.008, "gold", loc=(0, 0, z), segs=24))
    p.append(revolve([(0.17, 0.4), (0.2, 0.4), (0.2, 0.43), (0.17, 0.43)], TEA_TIN, segs=24))
    p.append(heap(0.17, 0.05, TEA_LEAF, seed=3, loc=(0, 0, 0.38), subdiv=2))
    lid = [cyl(0.21, 0.06, color=TEA_TIN, segs=24), strap_ring(0.21, 0.02, 0.008, "gold", segs=24),
           cyl(0.05, 0.03, loc=(0, 0, 0.04), color="gold", segs=12)]
    for o in lid:
        move(o, rot=(-62, 0, 0), loc=(0.0, -0.3, 0.22))
    p += lid
    p.append(box((0.16, 0.008, 0.22), loc=(0.0, -0.205, 0.22), color=LABEL))
    p.append(nb(ring_slab(0.04, 0.05, 0.004, "gold", loc=(0, -0.21, 0.24), rot=(90, 0, 0), segs=16)))
    p.append(tube([(0.05, 0.03, 0.43), (0.16, 0.1, 0.46), (0.26, 0.14, 0.38), (0.3, 0.16, 0.25)], 0.006, color=TWINE,
                  segs=4, smooth=2))
    slip = box((0.12, 0.006, 0.06), loc=(0.31, 0.17, 0.2), rot=(0, 10, 30), color="paper")
    p.append(slip)
    rnd = random.Random(4)
    for k in range(4):
        p.append(leaf(0.05, 0.02, TEA_LEAF, loc=(rnd.uniform(-0.3, 0.3), rnd.uniform(-0.35, -0.15), 0.004),
                      rot=(0, 0, rnd.uniform(0, 360)), curl=40))
    export(p, "Fortune_Tea", CAT, note("+25% Star Dust and drops for 30 minutes",
                                       "A gold-banded tea caddy, lid off, with a fortune slip on a string."))


def comet_candy():
    p = []

    def wrapped(loc, rot, col, core):
        out = [sphere(0.11, color=col, segs=16, rings=10, scale=(1.35, 1.0, 0.9))]
        for sx in (-1, 1):
            out.append(cyl(0.022, 0.09, r_top=0.075, loc=(sx * 0.18, 0, 0), rot=(0, 90 * sx, 0), color=col, segs=10))
            out.append(nb(torus(0.024, 0.008, loc=(sx * 0.14, 0, 0), rot=(0, 90, 0), color=col, seg=10, seg2=4)))
        out.append(sphere(0.06, loc=(0, -0.085, 0.02), color=core, segs=10, rings=6, scale=(1.3, 0.4, 1.0)))
        for o in out:
            move(o, rot=rot, loc=loc)
        return out
    p += wrapped((-0.12, 0.1, 0.1), (0, 0, 20), WRAPPER, "glow_pink")
    p += wrapped((0.2, 0.14, 0.1), (0, 0, -40), WRAPPER2, "glow_cyan")
    c = (0.02, -0.15, 0.08)
    p.append(sphere(0.08, loc=c, color="glow_cyan", segs=16, rings=10))
    for k in range(3):
        a = math.radians(160 + k * 14)
        p.append(tube([(c[0] + math.cos(a) * 0.05, c[1] + math.sin(a) * 0.05, 0.08 + 0.01 * (k - 1)),
                       (c[0] + math.cos(a) * 0.2, c[1] + math.sin(a) * 0.2, 0.06 + 0.02 * (k - 1)),
                       (c[0] + math.cos(a) * 0.32, c[1] + math.sin(a) * 0.32, 0.04 + 0.03 * (k - 1))],
                      [0.04, 0.022, 0.0], color="glow_cyan" if k != 1 else "glow_white", segs=6, smooth=2))
    p.append(ring_slab(0.09, 0.1, 0.01, "silver", loc=c, rot=(70, 0, 0), segs=20))
    export(p, "Comet_Candy", CAT, note("+15% move speed for 10 minutes",
                                       "Two twist-wrapped candies and one unwrapped comet candy trailing light "
                                       "(_Glow, Neon)."), view=HIGH)


def smelling_salts():
    p = []
    prof = [(0, 0), (0.12, 0.0), (0.13, 0.02), (0.13, 0.22), (0.1, 0.27), (0.05, 0.29), (0.045, 0.34)]
    p += [o for o in vessel(prof, 0.13, glass="glass_amber", liquid="frost", segs=8, rot=(0, 0, 22.5)) if o]
    p.append(lathe([(0.0, 0.32), (0.04, 0.32), (0.045, 0.36), (0.07, 0.4), (0.06, 0.45), (0.0, 0.46)],
                   color="glass_amber", segs=12))
    for sx in (-1, 1):
        p.append(tube([(sx * 0.12, 0, 0.22), (sx * 0.08, 0, 0.36), (sx * 0.04, 0, 0.46), (0, 0, 0.47)], 0.007,
                      color="steel", segs=4, smooth=2))
    ap = 0.13 * math.cos(math.radians(22.5))
    p.append(box((0.09, 0.006, 0.1), loc=(0, -ap - 0.002, 0.16), color=LABEL))
    p.append(nb(box((0.06, 0.004, 0.012), loc=(0, -ap - 0.006, 0.18), color="ink")))
    rnd = random.Random(2)
    for k in range(6):
        p.append(box((0.025,) * 3, loc=(0.18 + rnd.uniform(-0.04, 0.06), -0.12 + rnd.uniform(-0.06, 0.06), 0.012),
                     rot=(rnd.uniform(0, 40), rnd.uniform(0, 40), rnd.uniform(0, 90)), color="frost"))
    export(p, "Smelling_Salts", CAT, note("remove all debuffs", "A stoppered amber bottle of white salt crystals."))


def antidote():
    p = []
    prof = [(0, 0), (0.11, 0.0), (0.12, 0.02), (0.12, 0.25), (0.09, 0.3), (0.05, 0.32), (0.05, 0.36)]
    p += [o for o in vessel(prof, 0.19, glass="glass", liquid=ANTIDOTE, segs=20) if o]
    p.append(cyl(0.062, 0.06, loc=(0, 0, 0.38), color="plastic_black", segs=16))
    p.append(lathe([(0.0, 0.41), (0.04, 0.41), (0.05, 0.45), (0.045, 0.52), (0.025, 0.55), (0.0, 0.555)], color="rubber",
                   segs=14))
    p.append(box((0.14, 0.008, 0.12), loc=(0, -0.121, 0.13), color=LABEL))
    lf = leaf(0.08, 0.045, "leaf", loc=(0, -0.127, 0.09), rot=(90, 0, 0), curl=0)
    p.append(lf)
    p.append(nb(box((0.1, 0.004, 0.01), loc=(0, -0.127, 0.17), color="ink")))
    export(p, "Antidote", CAT, note("cure poison, immunity for 30 s", "A dropper bottle of green antidote."))


def warmth_draught():
    p = []
    prof = [(0, 0), (0.14, 0.0), (0.17, 0.04), (0.18, 0.2), (0.15, 0.3), (0.06, 0.36), (0.05, 0.44), (0.06, 0.45),
            (0.06, 0.47)]
    p += [o for o in vessel(prof, 0.29, glass="glass", liquid="glow_fire", segs=24) if o]
    sleeve = lathe([(0.17, 0.005), (0.185, 0.02), (0.195, 0.2), (0.18, 0.225), (0.165, 0.2), (0.165, 0.02)],
                   color="cloth_red", segs=24)
    p.append(sleeve)
    for z in (0.05, 0.09, 0.13, 0.17):
        p.append(torus(0.195, 0.01, loc=(0, 0, z), color="cloth_red", seg=24, seg2=4))
    for k in range(12):
        a = 2 * math.pi * k / 12
        p.append(nb(box((0.012, 0.012, 0.19), loc=(math.cos(a) * 0.198, math.sin(a) * 0.198, 0.11),
                        rot=(0, 0, math.degrees(a)), color="cloth_white")))
    p.append(cork(0.05, 0.058, 0.08, loc=(0, 0, 0.5)))
    p.append(tube([(0.0, 0, 0.54), (0.02, 0.0, 0.6), (-0.02, 0.0, 0.66), (0.01, 0, 0.72)], [0.012, 0.01, 0.007, 0.0],
                  color="glow_fire", segs=5, smooth=2))
    export(p, "Warmth_Draught", CAT, note("immune to cold for 10 minutes",
                                          "A fiery draught in a hand-knitted wool sleeve (_Glow, Neon)."))


def ash_bomb():
    p = []
    p.append(cyl(0.15, 0.32, loc=(0, 0, 0.16), color=CAN_GREY, segs=20))
    for z in (0.005, 0.315):
        p.append(torus(0.15, 0.012, loc=(0, 0, z), color=CAN_GREY, seg=20, seg2=4))
    for z in (0.1, 0.22):
        p.append(strap_ring(0.15, 0.05, 0.008, "tape_grey", loc=(0, 0, z), segs=20))
    for k in range(6):
        a = 2 * math.pi * k / 6
        p.append(nb(cyl(0.015, 0.006, loc=(math.cos(a) * 0.09, math.sin(a) * 0.09, 0.322), color="soot", segs=8)))
    p.append(nb(cyl(0.025, 0.02, loc=(0, 0, 0.325), color="brass", segs=10)))
    p.append(tube([(0, 0, 0.33), (0.0, 0.02, 0.42), (0.06, 0.05, 0.5), (0.14, 0.04, 0.52)], 0.012, color=TWINE, segs=5,
                  smooth=3))
    p.append(cone(0.016, 0.04, loc=(0.16, 0.04, 0.52), rot=(0, 90, 0), color="soot", segs=6))
    p += scatter(p[0], lambda k, r: rock(r.uniform(0.02, 0.04), color="soot", seed=k, subdiv=1, scale=(1, 1, 0.2)), 6,
                 seed=3, sink=0.004)
    export(p, "Ash_Bomb", CAT, note("thrown smoke cloud", "A taped tin can packed with ash, fused with twine."))


def glass_bomb():
    p = []
    p.append(sphere(0.2, color="glass", segs=24, rings=16))
    p.append(cyl(0.06, 0.12, loc=(0, 0, 0.23), color="glass", segs=14))
    p.append(cork(0.05, 0.06, 0.06, loc=(0, 0, 0.31)))
    rnd = random.Random(5)
    for k in range(10):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.8, 0.6))).normalized()
        c = crystal_point(rnd.uniform(0.04, 0.06), rnd.uniform(0.08, 0.14), ["glass_green", "crystal", "glass_amber"][k % 3],
                          sides=4, seed=k)
        orient_to(c, d, d * 0.18, spin=rnd.uniform(0, 3))
        p.append(c)
    hx = helix(0.065, 0.015, 3, z0=0.19, n_per_turn=12)
    p.append(tube(hx, 0.006, color="steel", segs=4))
    p.append(tube([(0, 0, 0.34), (0.03, 0.0, 0.42), (0.09, 0.02, 0.48), (0.16, 0.03, 0.46)], [0.02, 0.018, 0.016, 0.012],
                  color="cloth_white", segs=6, smooth=3, flat=0.5))
    export(p, "Glass_Bomb", CAT, note("thrown burst of slowing shards", "A glass flask bristling with shards, rag fuse."))


def thunder_jar():
    p = []
    prof = [(0.0, 0.0), (0.2, 0.0), (0.22, 0.02), (0.23, 0.1), (0.23, 0.42), (0.2, 0.5), (0.15, 0.55), (0.15, 0.6)]
    jar = lathe(prof, color="glass_dark", segs=24)
    jar["ak_nobevel"] = True
    p.append(jar)
    tree = bvh(jar)
    for k in range(4):
        a = 2 * math.pi * k / 4 + 0.3
        v = vein(jar, (math.cos(a) * 0.16, math.sin(a) * 0.16, 0.55), (0.2, 0.1, -1), 0.6, 0.011, "glow_cyan",
                 step=0.04, sink=0.3, wander=0.9, seed=k + 2, tree=tree, taper_end=True, segs=5)
        if v:
            p.append(v)
    p.append(cyl(0.17, 0.06, loc=(0, 0, 0.62), color=mat("itm_cur_copper", "metal", "b46a3c", rough=0.35, tarnish=0.35),
                 segs=24))
    for sx in (-1, 1):
        p.append(cyl(0.022, 0.1, loc=(sx * 0.08, 0, 0.7), color="brass", segs=10))
        p.append(nb(hex_nut(0.03, loc=(sx * 0.08, 0, 0.68), color="brass")))
        p.append(sphere(0.025, loc=(sx * 0.08, 0, 0.76), color="brass", segs=10, rings=6))
    hx = helix(0.02, 0.012, 5, z0=0.0, n_per_turn=10)
    coil = tube(hx, 0.006, color="itm_cur_copper", segs=4)
    move(coil, rot=(0, 90, 0), loc=(-0.03, 0, 0.73))
    p.append(coil)
    p.append(tube([(-0.08, 0, 0.73), (-0.035, 0, 0.73)], 0.006, color="itm_cur_copper", segs=4))
    p.append(tube([(0.03, 0, 0.73), (0.08, 0, 0.73)], 0.006, color="itm_cur_copper", segs=4))
    p.append(sparkle(0.05, "glow_cyan", loc=(0, -0.02, 0.8), rot=(90, 0, 0), thick=0.008))
    export(p, "Thunder_Jar", CAT, note("thrown 1 s stun",
                                       "A dark jar of trapped lightning with copper terminals (_Glow, Neon)."))


def wayfire_kit():
    p = []
    rnd = random.Random(3)
    sticks = [(0, 0)] + [(math.cos(a) * 0.09, math.sin(a) * 0.09) for a in [2 * math.pi * k / 6 for k in range(6)]]
    for k, (y, z) in enumerate(sticks):
        L = rnd.uniform(0.95, 1.1)
        p.append(cyl(rnd.uniform(0.04, 0.05), L, loc=(rnd.uniform(-0.04, 0.04), y, z + 0.14), rot=(0, 90, 0),
                     color="wood" if k % 2 else "driftwood", segs=8))
    for x in (-0.28, 0.28):
        p.append(strap_ring(0.14, 0.06, 0.014, "leather", loc=(x, 0, 0.14), rot=(0, 90, 0), segs=20))
        p.append(box((0.04, 0.05, 0.06), loc=(x, -0.15, 0.14), color="brass", bevel=0.006))
    p.append(cyl(0.085, 0.07, loc=(0.0, -0.05, 0.3), rot=(0, 0, 0), color="steel", segs=16))
    p.append(nb(cyl(0.088, 0.02, loc=(0.0, -0.05, 0.335), color="steel_dark", segs=16)))
    p.append(tube([(0.28, -0.15, 0.1), (0.32, -0.2, 0.0), (0.35, -0.22, -0.08)], 0.008, color=TWINE, segs=4, smooth=2))
    st = torus(0.07, 0.014, color="steel_dark", seg=14, seg2=5, arc=250)
    move(st, rot=(90, 0, 0), loc=(0.35, -0.23, -0.15))
    p.append(st)
    p.append(rock(0.05, loc=(0.2, -0.2, -0.08), color="stone_dark", seed=2, subdiv=1, scale=(1.3, 1, 0.8)))
    export(p, "Wayfire_Kit", CAT, note("build a campfire anywhere (respawn point)",
                                       "Strapped kindling bundle with a tinder tin and flint-and-steel."))


def torches_x5():
    p = []
    pos = [(0, 0)] + [(math.cos(a) * 0.08, math.sin(a) * 0.08) for a in [2 * math.pi * k / 4 + 0.4 for k in range(4)]]
    rnd = random.Random(6)
    for k, (y, z) in enumerate(pos):
        dx = rnd.uniform(-0.05, 0.05)
        p.append(cyl(0.032, 1.0, loc=(dx, y, z), rot=(0, 90, 0), color="wood", segs=8))
        head = cyl(0.062, 0.22, loc=(0.55 + dx, y, z), rot=(0, 90, 0), color="burlap", segs=10)
        subdivide(head, 1)
        add_noise(head, 0.008, scale=14, seed=k)
        p.append(head)
        p.append(cyl(0.064, 0.1, loc=(0.62 + dx, y, z), rot=(0, 90, 0), color="soot", segs=10))
        for xx in (0.47, 0.56):
            p.append(nb(torus(0.064, 0.01, loc=(xx + dx, y, z), rot=(0, 90, 0), color=TWINE, seg=12, seg2=4)))
    for x in (-0.3, 0.2):
        p.append(strap_ring(0.11, 0.04, 0.012, TWINE, loc=(x, 0, 0), rot=(0, 90, 0), segs=20))
    for o in p:
        move(o, rot=(0, 0, 20), loc=(0, 0, 0.12))
    export(p, "Torches_x5", CAT, note("light; pack of 5 torches", "Five pitch-dipped rag torches tied in a bundle."))


def matches_x10():
    p = []
    W, D, H = 0.36, 0.24, 0.09
    p.append(box((W, D, H), loc=(0, 0, H / 2), color=MATCHBOX, bevel=0.006))
    for y in (-D / 2 - 0.002, D / 2 + 0.002):
        p.append(nb(box((W * 0.8, 0.004, H * 0.6), loc=(0, y, H / 2), color="asphalt")))
    p.append(nb(box((W * 0.5, D * 0.5, 0.004), loc=(0, 0, H + 0.001), color=LABEL)))
    p.append(nb(sparkle(0.04, "ink", loc=(0, 0, H + 0.004), thick=0.004, points=5, inner=0.45)))
    ox = 0.17
    t = 0.008
    tray = [box((W, D - 0.02, t), loc=(ox, 0, t / 2 + 0.004), color=CARD),
            box((t, D - 0.02, H - 0.016), loc=(ox + W / 2 - t / 2, 0, H / 2), color=CARD)]
    for y in (-(D - 0.02) / 2 + t / 2, (D - 0.02) / 2 - t / 2):
        tray.append(box((W, t, H - 0.016), loc=(ox, y, H / 2), color=CARD))
    p += [nb(o) for o in tray]
    for k in range(9):
        y = -0.08 + k * 0.02
        z = 0.02 + 0.012 * (k % 2)
        p.append(nb(box((0.3, 0.012, 0.012), loc=(ox + 0.01, y, z), color="wood_light")))
        p.append(sphere(0.012, loc=(ox + 0.165, y, z), color=MATCHHEAD, segs=8, rings=5, scale=(1.4, 1, 1)))
    p.append(nb(box((0.3, 0.012, 0.012), loc=(0.05, -0.2, 0.006), rot=(0, 0, 25), color="wood_light")))
    p.append(sphere(0.012, loc=(0.19, -0.135, 0.006), color=MATCHHEAD, segs=8, rings=5, scale=(1.4, 1, 1)))
    export(p, "Matches_x10", CAT, note("light; box of 10 matches", "A matchbox with its drawer pushed open."),
           view=HIGH)


def revival_feather():
    p = []
    fp = feather(1.3, 0.34, color="feather_white", quill="gold", curve=16, seed=7)
    p += fp
    p.append(tube([(0, 0.004, 0.05), (0, 0.012, 0.6), (0, 0.02, 1.1), (0.0, 0.03, 1.25)], [0.012, 0.01, 0.007, 0.002],
                  color="glow_whitegold", segs=5, smooth=2))
    for side in (-1, 1):
        for k in range(5):
            z = 0.3 + 0.17 * k
            w = 0.28 * (0.6 + 0.4 * math.sin(math.pi * min(1, z / 1.3))) * (1 - (z / 1.3) ** 3) * (0.7 if side > 0 else 1)
            p.append(tube([(0, 0.012, z), (side * w * 0.55, 0.012, z + 0.06), (side * w * 0.92, 0.012, z + 0.1)],
                          [0.005, 0.004, 0.0], color="glow_whitegold", segs=4))
    p.append(cyl(0.03, 0.08, loc=(0, 0, -0.1), color="gold", segs=12))
    p.append(sparkle(0.07, "glow_star", loc=(0, 0.03, 1.32), rot=(90, 0, 0)))
    bend_all(p[len(fp):], "Z", "Y", 16, -0.12 * 1.3, 0.98 * 1.3)
    for o in p:
        move(o, rot=(-20, 30, 15))
    export(p, "Revival_Feather", CAT, note("revive in place once (monsters only, not PvP)",
                                           "A white feather veined with white-gold light (_Glow, Neon)."))


def descent_ward():
    p = []
    hexo = outline("hex", 6, 0.5, 0.56)
    plate = slab([(y, x) for x, y in hexo], thickness=0.05, color="bone", name="ward")
    move(plate, rot=(90, 0, 0))
    p.append(plate)
    p.append(revolve([(0.23, -0.03), (0.26, -0.03), (0.26, 0.03), (0.23, 0.03)], "wood_dark", segs=6, rot=(90, 0, 30)))
    sp = [(math.cos(a) * (0.17 - 0.15 * a / (5 * math.pi)), -0.03, math.sin(a) * (0.17 - 0.15 * a / (5 * math.pi)))
          for a in [5 * math.pi * k / 50 for k in range(51)]]
    p.append(tube(sp, 0.02, color="void", segs=5))
    p.append(tube([(x * 1.0, y - 0.006, z * 1.0) for x, y, z in sp], 0.006, color="glow_void_edge", segs=4))
    p.append(sphere(0.03, loc=(0, -0.03, 0), color="void", segs=10, rings=6))
    p.append(torus(0.05, 0.012, loc=(0, 0, 0.33), rot=(90, 0, 0), color="cloth_red", seg=14, seg2=5))
    p.append(tube([(0, 0, 0.38), (-0.06, 0, 0.5), (0, 0, 0.62), (0.06, 0, 0.5), (0, 0, 0.38)], 0.012, color="cloth_red",
                  segs=5, smooth=2))
    p.append(tube([(0, 0, -0.3), (0, 0, -0.36)], 0.012, color="cloth_red", segs=5))
    p.append(sphere(0.04, loc=(0, 0, -0.39), color="void", segs=10, rings=6))
    p.append(nb(torus(0.042, 0.004, loc=(0, 0, -0.39), color="glow_void_edge", seg=16, seg2=3)))
    p.append(cyl(0.05, 0.16, r_top=0.02, loc=(0, 0, -0.5), color="cloth_red", segs=10))
    for k in range(8):
        a = 2 * math.pi * k / 8
        p.append(nb(cyl(0.008, 0.12, loc=(math.cos(a) * 0.035, math.sin(a) * 0.035, -0.6), color="cloth_red", segs=4)))
    for o in p:
        move(o, rot=(0, 0, 25))
    export(p, "Descent_Ward", CAT, note("saves your Endless Descent floor if you die once",
                                        "A bone talisman with a descending black-light spiral (_Glow, Neon) on a red cord."))


def scroll(name, ribbon, knob, seal_emblem, flap, effect):
    p = []
    R, L = 0.1, 0.7
    p.append(cyl(R, L, rot=(0, 90, 0), color=PARCH, segs=18))
    for sx in (-1, 1):
        p.append(rolled_end_spiral(R * 0.9, "itm_label", loc=(sx * (L / 2 + 0.003), 0, 0), rot=(0, 90 * sx, 0), turns=2.5,
                                   wire=0.006))
        p.append(lathe([(0.0, 0.0), (0.03, 0.0), (0.03, 0.04), (0.05, 0.07), (0.045, 0.11), (0.0, 0.12)], color=knob,
                       segs=12, rot=(0, 90 * sx, 0), loc=(sx * (L / 2 - 0.005), 0, 0)))
    p.append(strap_ring(R, 0.05, 0.008, ribbon, rot=(0, 90, 0), segs=20))
    for sy in (-1, 1):
        p.append(tube([(0, -0.04, -0.09), (0.03, -0.12, -0.14 + 0.0 * sy), (0.06 * sy, -0.2, -0.2)], [0.025, 0.022, 0.02],
                      color=ribbon, segs=5, smooth=2, flat=0.25))
    p.append(cyl(0.06, 0.025, loc=(0, -R - 0.005, 0), rot=(90, 0, 0), color=SEALWAX, segs=14))
    em = slab(star_poly(*seal_emblem), thickness=0.012, color=SEALWAX)
    move(em, rot=(90, 0, 0), loc=(0, -R - 0.02, 0))
    p.append(em)
    if flap:
        sh = torn_sheet(L * 0.9, 0.3, PARCH, seed=3, crumple=0.004, tear=0.02, thick=0.006)
        move(sh, loc=(0, -0.15, -R + 0.004))
        p.append(sh)
        for k in range(4):
            p.append(nb(box((0.4 - 0.06 * k, 0.012, 0.003), loc=(-0.05, -0.08 - 0.05 * k, -R + 0.01), color="ink")))
        p.append(nb(ring_slab(0.05, 0.058, 0.003, "ink", loc=(0.22, -0.16, -R + 0.01), segs=20)))
        p.append(nb(box((0.1, 0.006, 0.003), loc=(0.22, -0.16, -R + 0.01), rot=(0, 0, 45), color="ink")))
    for o in p:
        move(o, loc=(0, 0, R))
    export(p, name, CAT, f"Star Shop service item ({effect}). Inventory / world model, pivot at centre.",
           view=HIGH if flap else None)


def stat_reset_scroll():
    scroll("Stat_Reset_Scroll", "cloth_blue", "wood_dark", (6, 0.04, 0.018, 90), False,
           "Stat Reset Scroll: 50,000 Star Dust, first reset free")


def skill_reset_scroll():
    scroll("Skill_Reset_Scroll", "cloth_purple", "brass", (4, 0.045, 0.014, 45), True,
           "Skill Reset Scroll: 50,000 Star Dust")


BUILDERS = [("Ember_Flask_Refill", ember_flask_refill), ("Greater_Ember_Flask", greater_ember_flask),
            ("Starlit_Tonic", starlit_tonic), ("Fortune_Tea", fortune_tea), ("Comet_Candy", comet_candy),
            ("Smelling_Salts", smelling_salts), ("Antidote", antidote), ("Warmth_Draught", warmth_draught),
            ("Ash_Bomb", ash_bomb), ("Glass_Bomb", glass_bomb), ("Thunder_Jar", thunder_jar),
            ("Wayfire_Kit", wayfire_kit), ("Torches_x5", torches_x5), ("Matches_x10", matches_x10),
            ("Revival_Feather", revival_feather), ("Descent_Ward", descent_ward),
            ("Stat_Reset_Scroll", stat_reset_scroll), ("Skill_Reset_Scroll", skill_reset_scroll)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
