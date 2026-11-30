"""AFTERSKY Starstones (GDD section 9): 8 gem types x 6 qualities -> Items/Starstones/<Type>_<Quality>.

Each type has its own cut:
  Ruby      marquise brilliant      Sapphire  trillion          Emerald  emerald (step) cut
  Topaz     pear brilliant          Amethyst  hexagonal crystal point (single -> double terminated)
  Onyx      banded square buff-top  Opal      oval cabochon with play-of-colour flecks
  Diamond   round brilliant
Quality: Chipped -> Flawed -> Clean -> Flawless -> Perfect -> Stellar
  size grows, cut gets more facets and exact symmetry (jitter -> 0), clarity goes from milky to vivid,
  chips (planar breaks with frosted faces), cracks (white fracture lines) and inclusions disappear.
  Stellar = Perfect + a glowing six-ray asterism star (glow_* -> <Name>_Glow, Neon).
Run: AK_TEX=128 xvfb-run -a blender -b --factory-startup --python _Source/generators/items_starstones.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_lib import *  # noqa

CAT = "Items/Starstones"
QUALITIES = ["Chipped", "Flawed", "Clean", "Flawless", "Perfect", "Stellar"]
TYPES = ["Ruby", "Sapphire", "Emerald", "Topaz", "Amethyst", "Onyx", "Opal", "Diamond"]
GLOW = {"Ruby": "glow_red", "Sapphire": "glow_silverblue", "Emerald": "glow_green", "Topaz": "glow_gold",
        "Amethyst": "glow_purple", "Onyx": "glow_void_edge", "Opal": "glow_aurora", "Diamond": "glow_star"}
BONUS = {"Ruby": "+attack", "Sapphire": "+cooldown reduction", "Emerald": "+max health", "Topaz": "+crit chance",
         "Amethyst": "+power damage", "Onyx": "+damage reduction", "Opal": "+Star Dust/material find",
         "Diamond": "+all of the above"}

SIZE = [0.42, 0.5, 0.58, 0.66, 0.76, 0.86]
CLARITY = [0, 1, 2, 3, 3, 3]
JIT = [0.05, 0.022, 0.007, 0.0, 0.0, 0.0]
CHIPS = [3, 1, 0, 0, 0, 0]
CRACKS = [3, 1, 0, 0, 0, 0]
INCL = [5, 3, 1, 0, 0, 0]

crack_light = mat("itm_gem_crack", "gem", "d9dcd8", rough=0.55)
crack_dark = mat("itm_gem_crack_dk", "gem", "4a4c50", rough=0.5)
incl_col = mat("itm_gem_incl", "gem", "1d1a18", rough=0.6)
onyx_band = mat("itm_onyx_band", "gem", "d6d0c4", rough=0.2)
onyx_band_c = mat("itm_onyx_band_c", "gem", "a29d94", rough=0.45)
OPAL_FL = [mat("itm_opal_fl_g", "gem", "7fdcb0", rough=0.04), mat("itm_opal_fl_b", "gem", "86b8f0", rough=0.04),
           mat("itm_opal_fl_p", "gem", "eaa2c8", rough=0.04), mat("itm_opal_fl_o", "gem", "efc27c", rough=0.04)]


def brilliant_rings(q, crown=0.16, pav=0.42, table=0.56, w=1.0):
    g = 0.018 * w
    c, p = crown * w, pav * w
    if q == 0:   # crude: point, girdle, table
        return [(0, 0, -p * 0.85, False), (1, 1, -g, False), (1, 1, g, False), (table + 0.08, table + 0.08, c * 0.9, True)]
    if q <= 2:
        return [(0, 0, -p, False), (0.5, 0.5, -p * 0.5, True), (1, 1, -g, False), (1, 1, g, False),
                (0.8, 0.8, c * 0.55, True), (table, table, c, False)]
    return [(0, 0, -p, False), (0.42, 0.42, -p * 0.58, True), (0.86, 0.86, -p * 0.14, False), (1, 1, -g, True),
            (1, 1, g, True), (0.9, 0.9, c * 0.38, False), (0.74, 0.74, c * 0.78, True), (table, table, c, False)]


def step_rings(q, w, crown=0.2, pav=0.5, table=0.62):
    g = 0.02 * w
    c, p = crown * w, pav * w
    ns_p = [1, 2, 2, 3, 3, 3][q]
    ns_c = [1, 1, 2, 2, 3, 3][q]
    rings = [(0.24, 0.62, -p * 0.92, False)]
    for i in range(ns_p, 0, -1):
        t = i / (ns_p + 1)
        s = 1 - t * 0.78
        rings.append((s, s * 0.97 + 0.03, -p * t ** 0.8, False))
    rings += [(1, 1, -g, False), (1, 1, g, False)]
    for i in range(1, ns_c + 1):
        t = i / (ns_c + 1)
        s = 1 - (1 - table) * t
        rings.append((s, s, c * (t ** 0.7), False))
    rings.append((table, table, c, False))
    return rings


def crystal_rings(q, w, L):
    """hexagonal quartz point: prism body + rhombohedral termination(s)"""
    tip = w * 0.75
    rings = []
    if q >= 3:      # double terminated
        rings += [(0, 0, -L / 2 - tip * 0.8, False)]
        if q >= 4:
            rings.append((0.5, 0.5, -L / 2 - tip * 0.42, True))
    else:           # broken base
        rings += [(0.92, 0.92, -L / 2 - w * 0.05, False)]
    rings += [(1, 1, -L / 2, False), (1, 1, L / 2, False)]
    if q >= 4:
        rings.append((0.5, 0.5, L / 2 + tip * 0.5, True))
    rings.append((0, 0, L / 2 + tip, False))
    return rings


def cabochon_rings(q, h, n_rings):
    rings = [(0.9, 0.9, 0.0, False), (0.985, 0.985, h * 0.03, False), (1, 1, h * 0.1, False)]
    for i in range(1, n_rings):
        th = (math.pi / 2) * i / n_rings
        s = math.cos(th)
        rings.append((s, s, h * 0.1 + h * 0.9 * math.sin(th), False))
    rings.append((0, 0, h, False))
    return rings


def build_starstone(gtype, q):
    w = SIZE[q]
    seed = TYPES.index(gtype) * 100 + q * 7 + 3
    rnd = random.Random(seed)
    clar = CLARITY[q]
    jit = JIT[q] * w
    parts = []
    flat = True
    if gtype == "Diamond":
        n = [8, 10, 16, 16, 24, 24][q]
        ob = gem(outline("round", n, w), brilliant_rings(q, 0.16, 0.43, 0.56, w), "diamond", clar, jitter=jit,
                 chips=CHIPS[q], size=w, seed=seed, name="diamond")
    elif gtype == "Ruby":
        n = [10, 12, 16, 20, 24, 28][q]
        ob = gem(outline("marquise", n, w * 0.78, w * 1.5), brilliant_rings(q, 0.15, 0.4, 0.5, w * 0.78), "ruby", clar,
                 jitter=jit, chips=CHIPS[q], size=w, seed=seed, name="ruby")
    elif gtype == "Sapphire":
        n = [9, 12, 15, 18, 24, 24][q]
        ob = gem(outline("trillion", n, w * 1.1), brilliant_rings(q, 0.13, 0.36, 0.55, w), "sapphire", clar,
                 jitter=jit, chips=CHIPS[q], size=w, seed=seed, name="sapphire")
    elif gtype == "Topaz":
        n = [10, 12, 16, 20, 24, 28][q]
        ob = gem(outline("pear", n, w * 0.8, w * 1.45), brilliant_rings(q, 0.15, 0.42, 0.52, w * 0.8), "topaz", clar,
                 jitter=jit, chips=CHIPS[q], size=w, seed=seed, name="topaz")
    elif gtype == "Emerald":
        ob = gem(outline("emerald", 8, w * 0.95, w * 1.3), step_rings(q, w), "emerald", clar, jitter=jit,
                 chips=CHIPS[q], size=w, seed=seed, name="emerald")
    elif gtype == "Amethyst":
        L = w * [0.8, 0.85, 0.9, 0.8, 0.85, 0.9][q]
        cw = w * 0.62
        ob = gem(outline("hex", 6, cw), crystal_rings(q, cw, L), "amethyst", clar, jitter=jit * 1.3,
                 chips=CHIPS[q], size=w * 0.6, seed=seed, name="amethyst")
        if q <= 1:      # a couple of smaller sibling crystals grown onto a chipped base
            for k in range(2 + (1 - q)):
                a = rnd.uniform(0, 360)
                cw2 = cw * rnd.uniform(0.38, 0.5)
                L2 = L * rnd.uniform(0.35, 0.55)
                c2 = gem(outline("hex", 6, cw2), crystal_rings(0, cw2, L2), "amethyst", clar, jitter=jit,
                         size=cw2, seed=seed + 11 * k, name="amethyst_small")
                move(c2, rot=(rnd.uniform(25, 45), 0, a),
                     loc=(math.cos(math.radians(a - 90)) * cw * 0.35, math.sin(math.radians(a - 90)) * cw * 0.35,
                          -L * 0.28))
                parts.append(c2)
            host = rock(cw * 0.55, loc=(0, 0, -L / 2 - cw * 0.1), color="stone_dark", seed=seed, subdiv=2, jitter=0.25,
                        scale=(1.25, 1.15, 0.5))
            parts.append(host)
    elif gtype == "Onyx":
        c, p, g = 0.2 * w, 0.24 * w, 0.025 * w
        if q <= 1:
            rings = [(0.7, 0.7, -p, False), (1, 1, -g, False), (1, 1, g, False), (0.78, 0.78, c * 0.85, False),
                     (0.55, 0.55, c, False)]
        else:
            k = [0, 0, 3, 4, 6, 6][q]
            rings = [(0.66, 0.66, -p, False), (0.9, 0.9, -p * 0.45, False), (1, 1, -g, False), (1, 1, g, False)]
            for i in range(1, k + 1):
                th = (math.pi / 2) * i / (k + 1)
                s = 0.55 + 0.45 * math.cos(th)
                rings.append((s, s, g + (c - g) * math.sin(th), False))
            rings.append((0.55, 0.55, c, False))
        ob = gem(outline("cushion" if q >= 3 else "square", [8, 8, 16, 20, 24, 24][q], w * 0.9, w * 0.9), rings,
                 "onyx", clar, jitter=jit, chips=CHIPS[q], size=w, seed=seed, name="onyx", smooth_gem=True)
        # sardonyx bands: faces whose centre falls in band slices of the pavilion / girdle
        bslot = add_materials(ob, [onyx_band if q >= 2 else onyx_band_c])[0]
        bands = [(-p * 0.62, -p * 0.48), (-p * 0.28, -p * 0.16), (-g * 1.01, g * 1.01)]
        me = ob.data
        for poly in me.polygons:
            z = poly.center.z
            if any(a <= z <= b for a, b in bands) and abs(poly.normal.z) < 0.9:
                poly.material_index = bslot
        me.update()
    elif gtype == "Opal":
        n = [12, 16, 20, 24, 32, 32][q]
        h = w * [0.3, 0.33, 0.36, 0.38, 0.4, 0.42][q]
        nr = [4, 5, 6, 7, 8, 8][q]
        flat = False
        ob = gem(outline("oval", n, w * 0.8, w * 1.05), cabochon_rings(q, h, nr), "opal", clar, jitter=jit * 0.7,
                 chips=CHIPS[q], size=w, seed=seed, flat=False, smooth_gem=True, name="opal")
        move(ob, loc=(0, 0, -h * 0.45))
        if q <= 1:
            add_noise(ob, w * 0.012, scale=6, seed=seed)
        # play of colour: irregular patches just breaking the dome surface
        nfl = [10, 14, 18, 22, 26, 26][q]
        for k, (pt, nn) in enumerate(surface_points(ob, nfl, seed=seed, zmin=-h * 0.38)):
            r = w * rnd.uniform(0.09, 0.16)
            f = rock(r, subdiv=2, jitter=0.4, seed=seed + k, color=OPAL_FL[k % 4] if q >= 2 else hmix_mat(k),
                     scale=(1, rnd.uniform(0.45, 0.8), 0.08))
            rot_q = Vector((0, 0, 1)).rotation_difference(nn)
            f.data.transform(Matrix.Rotation(rnd.uniform(0, 6.28), 4, 'Z'))
            f.data.transform(rot_q.to_matrix().to_4x4())
            f.data.transform(Matrix.Translation(pt - nn * r * 0.075))
            parts.append(f)
    ob_main = ob
    parts.append(ob_main)

    # ---- flaws ----
    dark_gem = gtype in ("Onyx", "Amethyst", "Sapphire", "Ruby", "Emerald")
    ccol = crack_light if dark_gem or gtype == "Topaz" else crack_dark
    if CRACKS[q]:
        parts += branching_cracks(ob_main, ccol, radius=0.0055 + 0.002 * (q == 0), count=CRACKS[q], length=w * 0.55,
                                  seed=seed, sink=0.35, segs=4, branch=(q == 0), wander=0.6)
    for k, (pt, nn) in enumerate(surface_points(ob_main, INCL[q], seed=seed + 5)):
        r = w * rnd.uniform(0.014, 0.026)
        sp = ico(r, subdiv=1, color=incl_col if gtype not in ("Onyx",) else onyx_band_c, scale=(1, 0.7, 0.35))
        rot_q = Vector((0, 0, 1)).rotation_difference(nn)
        sp.data.transform(rot_q.to_matrix().to_4x4())
        sp.data.transform(Matrix.Translation(pt - nn * r * 0.12))
        parts.append(sp)

    # ---- Stellar asterism ----
    if q == 5:
        gcol = GLOW[gtype]
        loc, nrm, tree = top_point(ob_main)
        nrays = 4 if gtype in ("Emerald", "Onyx") else 6
        rr = 0.009 if gtype != "Amethyst" else 0.011
        ray_len = w * 0.62 if gtype != "Amethyst" else w * 0.5
        for k in range(nrays):
            a = math.radians(360.0 * k / nrays + (0 if nrays == 6 else 45) + (90 if gtype in ("Ruby", "Topaz") else 0))
            v = vein(ob_main, loc, (math.cos(a), math.sin(a), 0), ray_len, rr, gcol,
                     sink=0.35, wander=0.0, seed=k, tree=tree, segs=6)
            if v:
                parts.append(v)
        if gtype == "Amethyst":    # glowing heart line through both terminations
            parts.append(ico(w * 0.045, loc=tuple(loc - nrm * 0.012), color=gcol, subdiv=2))
            lo, nlo, _, _ = tree.ray_cast(Vector((0, 0, -50)), Vector((0, 0, 1)))
            for k in range(nrays):
                a = math.radians(360.0 * k / nrays + 30)
                v = vein(ob_main, lo, (math.cos(a), math.sin(a), 0), w * 0.42, rr, gcol, sink=0.35, wander=0.0,
                         seed=k, tree=tree, segs=6)
                if v:
                    parts.append(v)
        else:
            parts.append(sparkle(w * 0.11, gcol, loc=tuple(loc - nrm * 0.004), points=4, thick=0.014,
                                 rot=(0, 0, 45)))
            parts.append(ico(w * 0.03, loc=tuple(loc), color=gcol, subdiv=2))
    note = (f"Starstone pickup / inventory model ({gtype}, {QUALITIES[q]}; socket bonus {BONUS[gtype]}). "
            f"Pivot at centre: spin/bob it as a world drop.")
    if q == 5:
        note += " _Glow mesh = Neon asterism star (inner starlight)."
    export(parts, f"{gtype}_{QUALITIES[q]}", CAT, note)


def hmix_mat(k):
    """dull play-of-colour for low-grade opal"""
    base = ["38d08a", "3a8cf0", "ee6aa8", "f0a040"][k % 4]
    return mat(f"itm_opal_fl_dull{k % 4}", "gem", hmix(base, "b0b4b0", 0.55), rough=0.3)


BUILDERS = []
for _t in TYPES:
    for _q in range(6):
        BUILDERS.append((f"{_t}_{QUALITIES[_q]}", (lambda t=_t, q=_q: build_starstone(t, q))))

if __name__ == "__main__":
    K.run_batch(BUILDERS)
