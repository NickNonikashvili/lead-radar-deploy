"""AFTERSKY crafting materials (GDD section 10, Materials table) -> Items/Materials/<Name>.
Every common and rare material of every region (boss trophies are in items_trophies.py; Starshard,
Fallen Star Fragment and Stardust Ingot are in items_currency.py). Pickups of ~0.5-1.5 studs, pivot at centre.
Run: AK_TEX=128 xvfb-run -a blender -b --factory-startup --python _Source/generators/items_materials.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_lib import *  # noqa

CAT = "Items/Materials"
FLAT = {"Paper_Scrap", "Copper_Cable", "Kelp_Rope", "Ticket_Stub", "Tunnel_Fur", "Starburnt_Ash", "Ash_Shell"}
_export = export


def export(parts, name, cat, note_, **kw):
    """flat-lying piles get a higher preview camera (the model itself stays flat on the ground)"""
    if name in FLAT and "view" not in kw:
        kw["view"] = HIGH
    return _export(parts, name, cat, note_, **kw)


# ---- presets (itm_ prefix) ----
TWINE = mat("itm_twine", "fabric", "8f7b55", weave=0.02, coarse=0.6)
PAPER_OLD = mat("itm_paper_old", "paper", "cdbf9c", ink=0.45)
PAPER_GREY = mat("itm_paper_grey", "paper", "bdb7a8", ink=0.25)
CARD = mat("itm_card_tan", "paper", "c4a272", ink=0.0)
BAKELITE = mat("itm_bakelite", "plastic", "1e1a18", rough=0.3)
LABEL = mat("itm_label", "paper", "d6c9a8", ink=0.2)
INK_GLASS = mat("itm_ink_glass", "glass", "17131f", rough=0.05)
GLASS_EMPTY = mat("itm_glass_empty", "glass", "7d8f90", rough=0.08)
COPPER = mat("itm_copper", "metal", "c46d3c", rough=0.28, tarnish=0.2)
INSUL = mat("itm_insul", "plastic", "2e2b28", rough=0.6)
PORCELAIN = mat("itm_porcelain", "enamel", "e7e2d8")
CROW_FEATHER = mat("itm_crow_feather", "feather", "1d1d24")
CROW_QUILL = mat("itm_crow_quill", "bone", "3e3a3a")
MOTHWING = mat("itm_mothwing", "feather", "8b7b63")
MOTHVEIN = mat("itm_mothvein", "feather", "4a3e30")
MOTHEYE = mat("itm_motheye", "feather", "d9c8a0")
DRYAD_PAPER = mat("itm_dryad_paper", "paper", "d2dbb2", ink=0.0)
LEAFVEIN = mat("itm_leafvein", "plant", "8fae62")
VINE = mat("itm_vine", "plant", "56743a")
ASHSHELL = mat("itm_ashshell", "chitin", "6f6b67")
ASHSHELL_IN = mat("itm_ashshell_in", "chitin", "a79e90")
CLAM = mat("itm_clam_out", "stone", "69635d")
KELP_DRY = mat("itm_kelp_dry", "plant", "5c5a34")
KELP_BULB = mat("itm_kelp_bulb", "plant", "6b6a3a")
FUR_BROWN = mat("itm_fur_brown", "fur", "5f554b")
CERAMIC = mat("itm_ceramic", "plastic", "ddd6c8", rough=0.25)
TICKET = [mat("itm_ticket_a", "paper", "d8c48c", ink=0.05), mat("itm_ticket_b", "paper", "c99d8e", ink=0.05),
          mat("itm_ticket_c", "paper", "a9b89a", ink=0.05), mat("itm_ticket_d", "paper", "e0d8c4", ink=0.05)]
RUBBERBAND = mat("itm_rubberband", "rubber", "9a5a3a")
WATCH_CASE = mat("itm_watch_case", "metal", "b9a265", rough=0.24, tarnish=0.25)
DIAL = mat("itm_dial", "enamel", "ebe5d4")
BLUED = mat("itm_blued", "metal", "24324e", rough=0.25)
GLASSFANG = mat("itm_glassfang", "glass", "a8c8c2", rough=0.04)
SILK = mat("itm_silk", "fabric", "d6bb84", rough=0.36, weave=0.008)
SILK2 = mat("itm_silk2", "fabric", "a9b3d6", rough=0.34, weave=0.008)
EYEGLASS = mat("itm_eyeglass", "glass", "caa66a", rough=0.05)
IRIS = mat("itm_iris_sun", "gem", "c27c18", rough=0.08)
IRIS_DK = mat("itm_iris_dark", "gem", "5a3a10", rough=0.1)
SCORCH_BRASS = mat("itm_scorched_brass", "metal", "6e5432", rough=0.5, tarnish=0.5)
RAMHORN = mat("itm_ramhorn", "bone", "75695a")
METEOR = mat("itm_meteor", "stone", "2e2622")
RAYSKIN = mat("itm_rayskin", "skin", "8a9aa4")
RAYVEIN = mat("itm_rayvein", "skin", "5d6c78")
SENTINEL = mat("itm_sentinel_steel", "metal", "a2a9a4", rough=0.42)
MYTH_BRONZE = mat("itm_myth_bronze", "patina", "6f8f78")
SEALWAX = mat("itm_sealwax", "wax", "5c1a1e")
CRACK_W = mat("itm_crack_white", "glass", "dfe4e4", rough=0.5)


def note(region, tier, extra=""):
    return (f"Crafting material pickup ({region}, {tier}). World drop + inventory model; pivot at centre, "
            f"spin/bob as a drop." + (" " + extra if extra else ""))


# ======================================================================================
# Graveyard of Trucks
# ======================================================================================
def rusted_bolt():
    p = []
    p += hex_bolt(0.6, 0.13, loc=(-0.3, -0.02, 0.115), rot=(0, 85, 12), color="rust")
    p.append(hex_nut(0.13, loc=(0.25, 0.1, 0.135), rot=(0, 85, 12), color="rust_dark"))
    p += hex_bolt(0.48, 0.11, loc=(-0.12, 0.3, 0.2), rot=(-6, 80, -62), color="rust_dark")
    p += hex_bolt(0.34, 0.1, loc=(0.3, -0.12, 0.095), rot=(0, 92, 160), color="iron", threads=False)
    p.append(hex_nut(0.14, loc=(0.06, -0.26, 0.05), color="rust"))
    p.append(hex_nut(0.12, loc=(-0.34, 0.24, 0.1), rot=(70, 0, 20), color="iron"))
    p.append(washer(0.12, loc=(0.24, 0.26, 0.012), color="steel_dark"))
    p.append(washer(0.1, loc=(-0.12, -0.24, 0.03), rot=(12, 8, 0), color="rust_light"))
    export(p, "Rusted_Bolt", CAT, note("Graveyard of Trucks", "common", "A loose pile of rusted bolts, nuts and washers."),
           view=HIGH)


def paper_scrap():
    p = []
    rnd = random.Random(2)
    cols = ["paper", PAPER_OLD, PAPER_GREY, "paper", PAPER_OLD]
    for k in range(5):
        sh = torn_sheet(0.95 - k * 0.035, 0.68 - k * 0.025, cols[k], seed=k + 1, crumple=0.007, tear=0.05,
                        thick=0.008, curl=0.0)
        move(sh, rot=(0, 0, rnd.uniform(-10, 10)), loc=(rnd.uniform(-0.03, 0.03), rnd.uniform(-0.03, 0.03), 0.02 * k))
        p.append(sh)
    top = torn_sheet(0.5, 0.36, "paper", seed=9, crumple=0.01, tear=0.04, thick=0.008, curl=0.06)
    move(top, rot=(0, 0, 32), loc=(0.12, -0.06, 0.13))
    p.append(top)
    # twine cross tie + knot
    p.append(tube(stadium_loop(0.02, 0, 0.055, 0.37, 0.075, "YZ", 28), 0.012, color=TWINE, segs=6))
    p.append(tube(stadium_loop(0.0, 0.0, 0.055, 0.49, 0.077, "XZ", 28), 0.012, color=TWINE, segs=6))
    p.append(torus(0.035, 0.012, loc=(0.0, 0.0, 0.14), rot=(90, 0, 30), color=TWINE, seg=12, seg2=6))
    p.append(tube([(0.01, 0.0, 0.14), (0.08, -0.08, 0.135), (0.16, -0.12, 0.12)], [0.011, 0.01, 0.006],
                  color=TWINE, segs=6, smooth=3))
    p.append(tube([(-0.01, 0.0, 0.14), (-0.1, -0.05, 0.14), (-0.17, -0.1, 0.125)], [0.011, 0.01, 0.006],
                  color=TWINE, segs=6, smooth=3))
    export(p, "Paper_Scrap", CAT, note("Graveyard of Trucks", "common", "Torn sheets tied with twine."))


def crow_glass():
    p = []
    cols = ["glass_green", "glass_amber", "glass", "glass_green", "glass_dark", "glass_amber"]
    pos = [(0, 0, 0.07, 0), (0.2, -0.1, 0.06, 70), (-0.2, 0.06, 0.07, 150), (0.04, 0.18, 0.11, 210),
           (-0.1, -0.18, 0.06, 290), (0.16, 0.12, 0.15, 25)]
    for k, (x, y, z, yaw) in enumerate(pos):
        sh = curved_shard(0.24 + 0.03 * (k % 3), 0.026, 72 + 10 * (k % 3), 0.36 - 0.03 * (k % 2), cols[k], seed=k + 3)
        move(sh, rot=(0, 90 + (k * 13) % 30 - 15, yaw), loc=(x, y, z))
        p.append(sh)
    neck = nb(revolve([(0.055, 0.0), (0.072, 0.0), (0.072, 0.17), (0.084, 0.19), (0.084, 0.23), (0.055, 0.23)],
                      "glass_green", segs=14))
    move(neck, rot=(0, 78, 30), loc=(-0.24, -0.14, 0.1))
    p.append(neck)
    for o in feather(0.78, 0.17, color=CROW_FEATHER, quill=CROW_QUILL, curve=10, seed=4):
        move(o, rot=(90, 0, 125), loc=(0.12, 0.08, 0.02))
        p.append(o)
    export(p, "Crow_Glass", CAT, note("Graveyard of Trucks", "common",
                                      "Bottle-glass shards hoarded by Glass Crows, with a crow feather."), view=HIGH)


def hollowed_tag():
    p = []
    w, h, c = 0.44, 0.82, 0.13

    def shp(u, v):
        x = (u - 0.5) * w
        zt = v * h
        hw = w / 2 - max(0.0, c - zt)
        nx = max(-hw, min(hw, x))
        return (nx - x, 0.03 * (v - 0.5) ** 2 * 4 - 0.03 * (u - 0.5) ** 2, 0.0)
    card = sheet(w, h, nx=8, ny=12, shape=shp, thickness=0.01, color=CARD, name="card")
    move(card, rot=(90, 0, 0), loc=(0, -0.05, 0))
    p.append(card)
    ey = 0.06
    p.append(ring_slab(0.036, 0.064, 0.012, "brass", loc=(0, ey, 0.009), segs=20))
    p.append(cyl(0.036, 0.008, loc=(0, ey, 0.01), color="soot", segs=16))
    path = [(0.0, ey, 0.02), (0.0, -0.04, 0.03), (-0.03, -0.12, 0.02), (-0.09, -0.2, 0.015), (-0.14, -0.24, 0.012)]
    p += rope(path, 0.012, "steel", strands=2, twist=7, segs=5, smooth_n=4)
    p.append(torus(0.05, 0.008, loc=(0.0, ey - 0.01, 0.018), rot=(80, 0, 0), color="steel", seg=16, seg2=5))
    for r in range(3):
        for k in range(5 - r):
            p.append(nb(box((0.035, 0.012, 0.004), loc=(-0.12 + k * 0.05, 0.3 + r * 0.06, 0.009), color="ink")))
    p.append(nb(box((0.3, 0.006, 0.004), loc=(0, 0.24, 0.009), color="ink")))
    red = mat("itm_stamp_red", "painted", "8a2f2a", rust=0.0)
    p.append(ring_slab(0.07, 0.085, 0.004, red, loc=(0.08, 0.52, 0.01), segs=24))
    p.append(nb(box((0.12, 0.012, 0.004), loc=(0.08, 0.52, 0.01), rot=(0, 0, 20), color=red)))
    for o in p:
        move(o, rot=(0, 0, 25))
    export(p, "Hollowed_Tag", CAT, note("Graveyard of Trucks", "rare",
                                        "A Hollowed's toe-tag: card, brass eyelet, twisted wire."), view=HIGH)


# ======================================================================================
# Old Babel
# ======================================================================================
def office_ink():
    p = []
    prof = [(0.0, 0.0), (0.2, 0.0), (0.215, 0.015), (0.215, 0.24), (0.2, 0.27), (0.11, 0.31), (0.075, 0.325),
            (0.075, 0.37)]
    liq, gl = vessel(prof, 0.19, glass=GLASS_EMPTY, liquid=INK_GLASS, segs=8, rot=(0, 0, 22.5))
    p += [liq, gl]
    p.append(cyl(0.092, 0.1, loc=(0, 0, 0.41), color=BAKELITE, segs=24))
    p.append(lathe([(0.092, 0.46), (0.085, 0.47), (0.0, 0.472)], color=BAKELITE, segs=24))
    for k in range(18):
        a = 2 * math.pi * k / 18
        p.append(box((0.012, 0.014, 0.085), loc=(math.cos(a) * 0.093, math.sin(a) * 0.093, 0.41), rot=(0, 0, math.degrees(a)),
                     color=BAKELITE))
    ap = 0.215 * math.cos(math.radians(22.5))
    p.append(box((0.19, 0.008, 0.13), loc=(0, -ap - 0.002, 0.125), color=LABEL, bevel=0.002))
    p.append(box((0.15, 0.004, 0.012), loc=(0, -ap - 0.007, 0.16), color="ink"))
    p.append(box((0.1, 0.004, 0.008), loc=(0, -ap - 0.007, 0.13), color="ink"))
    p.append(box((0.12, 0.004, 0.008), loc=(0, -ap - 0.007, 0.105), color="ink"))
    v = vein(gl, (0.03, -0.07, 0.33), (0.2, -1, -0.4), 0.2, 0.014, "ink", sink=0.3, wander=0.1, seed=2, gravity=0.6)
    if v:
        p.append(v)
    puddle = cyl(0.11, 0.01, loc=(0.12, -0.2, 0.005), color="ink", segs=20, scale=(1.3, 0.8, 1))
    p.append(puddle)
    export(p, "Office_Ink", CAT, note("Old Babel", "common", "An octagonal office ink bottle, still half full."))


def gargoyle_ash():
    p = []
    hp = heap(0.4, 0.2, "ash", seed=3)
    p.append(hp)
    p.append(heap(0.22, 0.06, "ash_light", seed=5, loc=(-0.08, 0.05, 0.14)))
    knuckle = rock(0.13, loc=(0.14, 0.08, 0.16), color="stone", seed=5, scale=(1.3, 1, 0.8))
    p.append(knuckle)
    for k, (dy, dz) in enumerate(((-0.07, 0.0), (0.03, 0.03), (0.12, -0.01))):
        p.append(tube([(0.2, 0.08 + dy, 0.17 + dz), (0.32, 0.07 + dy * 1.4, 0.26 + dz), (0.43, 0.05 + dy * 1.6, 0.24 + dz),
                       (0.5, 0.03 + dy * 1.7, 0.13 + dz)], [0.055, 0.045, 0.028, 0.004], color="stone", segs=10, smooth=3))
    wing = [(0, 0)]
    for k in range(6):
        x = 0.08 * (k + 1)
        wing += [(x - 0.04, -0.1 - 0.035 * k), (x, -0.06 - 0.035 * k)]
    wing += [(0.52, 0.04), (0.28, 0.1), (0.05, 0.09)]
    wg = slab(wing, thickness=0.07, color="stone", name="wing")
    grooves = []
    for k in range(5):
        grooves.append(tube([(0.08 * (k + 1) - 0.01, 0.05, 0.036), (0.08 * (k + 1) - 0.04, -0.08 - 0.03 * k, 0.036)],
                            0.009, color="stone_dark", segs=5))
    for o in [wg] + grooves:
        move(o, rot=(70, 0, 180), loc=(-0.0, -0.06, 0.12))
        move(o, rot=(0, 0, -25))
        p.append(o)
    p += scatter(hp, lambda k, r: rock(r.uniform(0.03, 0.06), color="stone_dark" if k % 2 else "stone", seed=k,
                                         subdiv=2), 7, seed=4, sink=0.015, normal_min_z=0.3)
    export(p, "Gargoyle_Ash", CAT, note("Old Babel", "common", "Grey gargoyle ash with a broken stone talon and wing."),
           view=HIGH)


def copper_cable():
    p = []
    R, pitch, turns, z0 = 0.3, 0.072, 2.6, 0.04
    hx = helix(R, pitch, turns, z0=z0, n_per_turn=22)
    a_end = 2 * math.pi * turns
    e = Vector(hx[-1])
    t_end = Vector((-math.sin(a_end), math.cos(a_end), 0))
    o_end = Vector((math.cos(a_end), math.sin(a_end), 0))
    start = [(0.62, -0.42, 0.035), (0.45, -0.2, 0.038)]
    endp = [tuple(e + t_end * 0.12 + o_end * 0.05 + Vector((0, 0, 0.01))), tuple(e + t_end * 0.25 + o_end * 0.18)]
    path = start + hx + endp
    path = K.smooth_path(path, 2)
    p.append(tube(path, 0.034, color=INSUL, segs=8))
    rnd = random.Random(5)
    for (pt, d) in ((Vector(path[0]), (Vector(path[0]) - Vector(path[1])).normalized()),
                    (Vector(path[-1]), (Vector(path[-1]) - Vector(path[-2])).normalized())):
        p.append(tube([tuple(pt - d * 0.01), tuple(pt + d * 0.045)], 0.022, color=COPPER, segs=8))
        for k in range(7):
            side = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.3, 0.6)))
            side -= d * side.dot(d)
            q0 = pt + d * 0.04
            p.append(tube([tuple(q0), tuple(q0 + d * 0.06 + side * 0.03), tuple(q0 + d * 0.12 + side * 0.08)],
                          [0.0075, 0.0065, 0.004], color=COPPER, segs=5, smooth=2))
    # electrical tape band around the coil bundle
    p.append(tube(stadium_loop(0, R, z0 + pitch * turns / 2, 0.06, pitch * turns / 2 + 0.05, "YZ", 24), 0.014,
                  color="tape_grey", segs=6, flat=0.5))
    export(p, "Copper_Cable", CAT, note("Old Babel", "common", "A coil of copper cable with stripped, frayed ends."))


def faceless_mask():
    p = []
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=22, radius=1.0)
    for v in bm.verts:
        x, y, z = v.co.x * 0.34, v.co.y * 0.2, v.co.z * 0.47
        x *= 1.0 + 0.22 * max(-1.0, min(1.0, z / 0.47)) - 0.08     # broad brow, narrow chin
        if y < 0:
            nose = math.exp(-((x / 0.05) ** 2 + ((z + 0.0) / 0.12) ** 2))
            brow = math.exp(-((z - 0.13) / 0.05) ** 2) * math.exp(-(x / 0.22) ** 2)
            eyes = math.exp(-(((abs(x) - 0.12) / 0.07) ** 2 + ((z - 0.06) / 0.05) ** 2))
            cheek = math.exp(-(((abs(x) - 0.17) / 0.08) ** 2 + ((z + 0.1) / 0.08) ** 2))
            mouth = math.exp(-(((z + 0.2) / 0.016) ** 2 + (x / 0.07) ** 2))
            chin = math.exp(-((z + 0.34) / 0.07) ** 2) * math.exp(-(x / 0.1) ** 2)
            y -= 0.085 * nose + 0.03 * brow - 0.06 * eyes + 0.015 * cheek - 0.014 * mouth + 0.02 * chin
        v.co = Vector((x, y, z))
    geom = list(bm.verts) + list(bm.edges) + list(bm.faces)
    bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-6, plane_co=(0, 0.02, 0), plane_no=(0, 1, 0), clear_outer=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.03)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    chip_cuts(bm, 1, 0.5, seed=12, depth=(0.06, 0.08), zrange=(-0.9, -0.5))
    mk = from_bm(bm, PORCELAIN, "mask", hard=False, recalc=False)
    # inside of the shell is darker (unglazed bisque) so the hollow reads
    sl = add_materials(mk, [mat("itm_bisque", "stone", "a8a196")])[0]
    for poly in mk.data.polygons:
        if poly.normal.y > 0.25 and poly.center.y > -0.12:
            poly.material_index = sl
    p.append(mk)
    tree = bvh(mk)
    v = vein(mk, (0.05, -0.2, 0.42), (0.3, 0, -1), 0.55, 0.009, "gold", sink=0.3, wander=0.45, seed=3, tree=tree)
    if v:
        p.append(v)
        mid = v.data.vertices[len(v.data.vertices) // 2].co.copy()
        v2 = vein(mk, mid, (-1, 0, -0.3), 0.18, 0.007, "gold", sink=0.3, wander=0.4, seed=8, tree=tree)
        if v2:
            p.append(v2)
    p.append(tube([(-0.33, 0.0, 0.08), (-0.31, 0.18, 0.09), (-0.17, 0.32, 0.1), (0.0, 0.36, 0.1), (0.17, 0.32, 0.1),
                   (0.31, 0.18, 0.09), (0.33, 0.0, 0.08)], 0.014, color="cloth_black", segs=6, smooth=3, flat=0.45))
    for x in (-0.335, 0.335):
        p.append(cyl(0.026, 0.02, loc=(x, 0.0, 0.08), rot=(0, 90, 0), color="brass", segs=10))
    for o in p:
        move(o, rot=(-18, 0, 58))
    export(p, "Faceless_Mask", CAT, note("Old Babel", "rare",
                                         "A blank porcelain clerk's mask, its crack mended in gold. (Material version of "
                                         "the drop; the wearable is a separate catalog item.)"))


# ======================================================================================
# Rootwild
# ======================================================================================
def barkhide():
    p = []
    L, R = 0.86, 0.2
    p.append(cyl(R, L, rot=(0, 90, 0), color="bark", segs=22))
    for sx in (-1, 1):
        p.append(cyl(R * 0.93, 0.014, loc=(sx * L / 2, 0, 0), rot=(0, 90, 0), color="leather", segs=22))
        p.append(rolled_end_spiral(R * 0.9, "bark_dark", loc=(sx * (L / 2 + 0.008), 0, 0), rot=(0, 90 * sx, 0),
                                   turns=3.0, wire=0.009))

    def flap(u, v):
        x = (u - 0.5) * L * 0.98
        ph = 0.3 + v * 1.7
        rr = R + 0.012 + max(0.0, v - 0.55) * 0.22
        tx, ty, tz = x, -math.sin(ph) * rr, math.cos(ph) * rr
        return (tx - x, ty, tz + v * 0.35)
    fl = sheet(0.35 * 0 + L * 0.98, 0.35, nx=10, ny=8, shape=flap, thickness=0.028, color="bark")
    p.append(fl)
    for x in (-0.24, 0.24):
        p.append(torus(R + 0.02, 0.017, loc=(x, 0, 0), rot=(0, 90, 0), color="leather_dark", seg=24, seg2=6))
    p.append(sphere(0.03, loc=(0.24, -0.05, R + 0.03), color="leather_dark", segs=8, rings=6))
    p.append(tube([(0.24, -0.05, R + 0.03), (0.3, -0.12, R + 0.0), (0.33, -0.2, R - 0.08)], [0.014, 0.012, 0.008],
                  color="leather_dark", segs=6, smooth=2))
    for k in range(6):
        a = math.radians(40 + k * 35)
        p.append(cone(0.02, 0.07, loc=(-0.34 + k * 0.13, math.sin(a) * R * 0.98, math.cos(a) * R * 0.98),
                      rot=(-math.degrees(a), 0, 0), color="fur_dark", segs=6))
    export(p, "Barkhide", CAT, note("Rootwild", "common", "A rolled Barkback Boar hide, bark side out, tied with thongs."))


def lantern_dust():
    p = []
    fw = [(0, 0), (0.18, 0.1), (0.42, 0.2), (0.66, 0.26), (0.78, 0.22), (0.76, 0.1), (0.66, -0.06), (0.48, -0.16),
          (0.26, -0.16), (0.08, -0.08)]
    wing = slab(fw, thickness=0.014, color=MOTHWING, name="forewing")
    hw = [(0, 0), (0.12, -0.05), (0.3, -0.2), (0.42, -0.36), (0.36, -0.46), (0.2, -0.44), (0.06, -0.3), (-0.02, -0.12)]
    hwing = slab(hw, thickness=0.012, color=MOTHWING, name="hindwing")
    move(hwing, loc=(0.06, 0.02, -0.01))
    p += [wing, hwing]
    for (ex, ey) in [(0.62, 0.08), (0.22, -0.3)]:
        p.append(ring_slab(0.035, 0.07, 0.004, MOTHEYE, loc=(ex, ey, 0.0085), segs=20))
        p.append(cyl(0.036, 0.004, loc=(ex, ey, 0.0085), color=MOTHVEIN, segs=16))
    for (tx, ty) in [(0.7, 0.24), (0.76, 0.12), (0.68, -0.04), (0.5, -0.14), (0.3, -0.15)]:
        p.append(tube([(0.04, 0.0, 0.008), (tx * 0.5, ty * 0.6 + 0.02, 0.009), (tx * 0.94, ty * 0.94, 0.008)],
                      [0.006, 0.005, 0.002], color=MOTHVEIN, segs=4, smooth=2))
    p.append(tube([(0.0, 0.0, 0.012), (-0.05, 0.01, 0.015), (-0.1, 0.0, 0.012)], [0.03, 0.025, 0.012], color="fur_dark",
                  segs=8, smooth=2))
    p.append(heap(0.085, 0.045, "glow_lantern", seed=2, loc=(0.4, 0.04, 0.006)))
    rnd = random.Random(3)
    for k in range(18):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0.1, 0.28)
        x, y = 0.4 + math.cos(a) * r, 0.04 + math.sin(a) * r * 0.6
        p.append(ico(rnd.uniform(0.007, 0.013), loc=(x, y, 0.008), color="glow_lantern", subdiv=1))
    for o in p:
        move(o, loc=(-0.38, 0.08, 0))
    export(p, "Lantern_Dust", CAT, note("Rootwild", "common",
                                        "A Lantern Moth wing with a pinch of its glowing dust (_Glow = Neon)."), view=HIGH)


def thorn_fang():
    p = []
    fang = tube([(0, 0, -0.32), (0, 0.0, -0.12), (0, -0.04, 0.12), (0, -0.12, 0.36), (0, -0.2, 0.48)],
                [0.1, 0.105, 0.08, 0.035, 0.004], color="tooth", segs=14, smooth=3)
    p.append(fang)
    p.append(torus(0.1, 0.018, loc=(0, 0.0, -0.18), color="bone_dark", seg=20, seg2=6))
    for sx in (-1, 1):
        p.append(tube([(sx * 0.03, 0.0, -0.28), (sx * 0.05, 0.01, -0.42), (sx * 0.07, 0.03, -0.52)],
                      [0.065, 0.045, 0.012], color="bone_dark", segs=10, smooth=2))
    hx = []
    N = 44
    for k in range(N + 1):
        a = 2.6 * 2 * math.pi * k / N
        z = -0.42 + 0.56 * k / N
        r = 0.122 - max(0.0, z + 0.05) * 0.16
        cy = -max(0.0, z + 0.12) * 0.17
        hx.append((math.cos(a) * r, cy + math.sin(a) * r, z))
    p.append(tube(hx, 0.017, color="bark_dark", segs=6))
    for k in range(2, N, 4):
        x, y, z = hx[k]
        o = cone(0.016, 0.075, color="thorn", segs=6)
        orient_to(o, (x, y + 0.02, 0.35), (x * 1.08, y * 1.08, z))
        p.append(o)
    p += scatter(fang, lambda k, r: cone(0.024, r.uniform(0.08, 0.13), color="bark_dark", segs=6), 7, seed=7,
                 sink=0.01, zmin=0.0, zmax=0.3)
    export(p, "Thorn_Fang", CAT, note("Rootwild", "common", "A Thorn Wolf fang with briars growing out of it."))


def dryad_paper():
    p = []
    R, L = 0.12, 0.72
    p.append(cyl(R, L, loc=(0, 0, R), rot=(0, 90, 0), color=DRYAD_PAPER, segs=20))
    for sx in (-1, 1):
        p.append(rolled_end_spiral(R * 0.92, "itm_paper_old", loc=(sx * (L / 2 + 0.004), 0, R), rot=(0, 90 * sx, 0),
                                   turns=3.0, wire=0.007))
    sh = torn_sheet(L * 0.96, 0.46, DRYAD_PAPER, seed=4, crumple=0.003, tear=0.03, thick=0.008)
    move(sh, loc=(0, -0.24, 0.006))
    p.append(sh)
    p.append(tube([(0, -0.03, 0.014), (0.0, -0.25, 0.015), (0.02, -0.44, 0.013)], [0.008, 0.007, 0.003], color=LEAFVEIN,
                  segs=5, smooth=2))
    for k in range(5):
        y0 = -0.07 - k * 0.075
        for sx in (-1, 1):
            p.append(tube([(0, y0, 0.014), (sx * 0.12, y0 - 0.06, 0.014), (sx * 0.25, y0 - 0.08, 0.012)],
                          [0.006, 0.005, 0.002], color=LEAFVEIN, segs=4, smooth=2))
    vp = [(-0.3 + 0.6 * k / 30, math.cos(3 * math.pi * k / 30) * (R + 0.012), R + math.sin(3 * math.pi * k / 30) * (R + 0.012))
          for k in range(31)]
    vp += [(0.33, 0.05, R + 0.15), (0.36, 0.0, R + 0.22)]
    p.append(tube(vp, [0.013] * 28 + [0.011, 0.009, 0.007, 0.005, 0.003], color=VINE, segs=6))
    p.append(leaf(0.16, 0.08, "leaf", loc=(-0.1, 0.1, R + 0.1), rot=(-30, 0, 40)))
    p.append(leaf(0.13, 0.07, "leaf", loc=(0.15, -0.05, R + 0.12), rot=(30, 0, -120)))
    p.append(leaf(0.1, 0.06, "leaf_dark", loc=(0.36, 0.0, R + 0.2), rot=(20, 0, 160)))
    p.append(sphere(0.022, loc=(0.36, 0.0, R + 0.23), color="glow_green", segs=10, rings=6))
    export(p, "Dryad_Paper", CAT, note("Rootwild", "rare",
                                       "A living leaf-veined scroll with a sprouting tendril; bud = _Glow (Neon)."))


# ======================================================================================
# Drowned Coast
# ======================================================================================
def ash_shell():
    p = []
    sh = shell_bowl(0.5, 0.38, 0.19, 0.035, ASHSHELL, inner_color=ASHSHELL_IN, segs=28, rings=14, ribs=0)
    move(sh, rot=(180, 0, 0))
    chip_object(sh, 2, 0.5, seed=4, depth=(0.08, 0.14), zrange=(-0.2, 0.2))
    p.append(sh)
    for k in range(9):
        a = math.radians(-60 + k * 15)
        x, y = math.sin(a) * 0.5, -math.cos(a) * 0.38
        o = cone(0.03, 0.09 + 0.03 * (k % 2), color=ASHSHELL, segs=6)
        orient_to(o, (math.sin(a), -math.cos(a), 0.5), (x * 0.97, y * 0.97, 0.03))
        p.append(o)
    for sx in (-1, 1):
        p.append(tube([(sx * 0.12, -0.3, 0.13), (sx * 0.16, -0.05, 0.18), (sx * 0.12, 0.22, 0.14)], [0.025, 0.03, 0.02],
                      color="chitin", segs=8, smooth=3))
    p += scatter(sh, lambda k, r: cyl(r.uniform(0.02, 0.035), 0.03, r_top=0.012, color="stone", segs=8), 6, seed=2,
                 sink=0.004, normal_min_z=0.55)
    p += scatter(sh, lambda k, r: rock(r.uniform(0.02, 0.04), color="ash_light", seed=k, subdiv=1, scale=(1, 1, 0.4)),
                 6, seed=9, sink=0.008, normal_min_z=0.6)
    export(p, "Ash_Shell", CAT, note("Drowned Coast", "common", "A broken Ash Crab carapace plate, spiked and barnacled."))


def brine_pearl():
    p = []
    nacre = mat("itm_nacre", "gem", "c8c4cf", rough=0.15)
    sh = shell_bowl(0.42, 0.36, 0.15, 0.03, CLAM, inner_color=nacre, segs=32, rings=12, ribs=14, rib_amp=0.06)
    p.append(sh)
    p.append(sphere(0.06, loc=(0, 0.33, -0.01), color=CLAM, segs=10, rings=6, scale=(1.4, 0.8, 0.8)))
    pearl = mat("itm_pearl_bright", "gem", "f1ebdf", rough=0.18)
    p.append(sphere(0.12, loc=(0.0, -0.03, -0.0), color=pearl, segs=24, rings=14))
    p.append(sphere(0.04, loc=(0.16, 0.1, -0.075), color=pearl, segs=12, rings=8))
    p += scatter(sh, lambda k, r: box((r.uniform(0.02, 0.035),) * 3, color="frost"), 9, seed=3, sink=0.008, zmin=-0.06,
                 normal_min_z=-0.2)
    p.append(tube([(-0.38, -0.1, 0.0), (-0.3, 0.1, 0.03), (-0.1, 0.25, 0.04), (0.05, 0.4, -0.06), (0.1, 0.5, -0.13)],
                  [0.012, 0.014, 0.012, 0.01, 0.006], color="kelp", segs=6, smooth=3, flat=0.4))
    export(p, "Brine_Pearl", CAT, note("Drowned Coast", "common", "A brine pearl in an open, salt-crusted clam shell."),
           view=HIGH)


def kelp_rope():
    p = []
    pts = []
    turns = 2.1
    N = 72
    for k in range(N + 1):
        a = 2 * math.pi * turns * k / N
        r = 0.11 + 0.11 * a / (2 * math.pi)
        pts.append((math.cos(a) * r, math.sin(a) * r, 0.05))
    end = Vector(pts[-1])
    pts += [tuple(end + Vector((0.06, 0.12, 0.02))), tuple(end + Vector((0.1, 0.25, 0.06))),
            tuple(end + Vector((0.16, 0.36, 0.04)))]
    strands = rope(pts, 0.05, KELP_DRY, strands=3, twist=2.6, segs=5, smooth_n=1)
    K.set_color(strands[1], "kelp")
    p += strands
    tip = Vector(pts[-1])
    for k, a in enumerate((-30, 10, 50)):
        p.append(leaf(0.32, 0.07, "kelp", loc=tuple(tip + Vector((0, 0.02, 0))), rot=(10, 0, -a), curl=35))
    p.append(sphere(0.05, loc=tuple(tip + Vector((0.03, 0.05, 0.02))), color=KELP_BULB, segs=12, rings=8))
    p.append(sphere(0.035, loc=tuple(Vector(pts[0]) + Vector((0, 0, 0.03))), color=KELP_BULB, segs=10, rings=6))
    export(p, "Kelp_Rope", CAT, note("Drowned Coast", "common", "A coil of braided dried kelp rope with fronds."))


def lighthouse_lens():
    p = []
    R = 0.45
    prof = [(0.0, -0.03), (R, -0.03), (R, 0.02)]
    n = 5
    for i in range(n):
        r_out = R - i * (R - 0.13) / n
        r_in = R - (i + 1) * (R - 0.13) / n
        prof += [(r_in + 0.004, 0.065 + 0.004 * i), (r_in, 0.02)]
    prof += [(0.11, 0.05), (0.07, 0.075), (0.0, 0.09)]
    ln = lathe(prof, color="crystal", segs=40, name="lens")
    ln["ak_nobevel"] = True
    p.append(ln)
    p.append(revolve([(R - 0.012, -0.05), (R + 0.05, -0.05), (R + 0.05, 0.05), (R - 0.012, 0.05)], "brass", segs=40))
    for k in range(3):
        a = math.radians(90 + k * 120)
        c = Vector((math.cos(a) * (R + 0.08), math.sin(a) * (R + 0.08), 0))
        lug = box((0.1, 0.07, 0.07), loc=tuple(c), rot=(0, 0, math.degrees(a)), color="brass", bevel=0.01)
        p.append(lug)
        p.append(cyl(0.022, 0.1, loc=tuple(c), color="steel_dark", segs=6))
    tree = bvh(ln)
    v = vein(ln, (0.2, 0.12, 0.08), (-1, -0.6, 0), 0.4, 0.008, CRACK_W, sink=0.2, wander=0.3, seed=5, tree=tree)
    if v:
        p.append(v)
    p.append(ico(0.035, loc=(0, 0, 0.085), color="glow_lantern", subdiv=2))
    for o in p:
        move(o, rot=(72, 0, 0))
    export(p, "Lighthouse_Lens", CAT, note("Drowned Coast", "rare",
                                           "A cracked Fresnel lens in its brass bezel; a trapped spark of the "
                                           "Lighthouse Echo (_Glow, Neon) at the bullseye."))


# ======================================================================================
# Underway
# ======================================================================================
def tunnel_fur():
    p = []
    rnd = random.Random(11)
    cols = ["fur_grey", "fur_dark", FUR_BROWN]
    for k in range(20):
        a = rnd.uniform(0, 2 * math.pi)
        r0 = rnd.uniform(0, 0.06)
        root = Vector((-0.12, math.cos(a) * r0, math.sin(a) * r0))
        spread = Vector((0, math.cos(a), math.sin(a) * 0.7)) * rnd.uniform(0.08, 0.2)
        L = rnd.uniform(0.6, 0.85)
        pts = [root, root + Vector((L * 0.35, 0, 0)) + spread * 0.4,
               root + Vector((L * 0.7, 0, -0.02)) + spread * 0.9 + Vector((0, rnd.uniform(-0.04, 0.04), 0)),
               root + Vector((L, 0, -0.05)) + spread * 1.2 + Vector((0, rnd.uniform(-0.08, 0.08), rnd.uniform(-0.05, 0.03)))]
        p.append(tube([tuple(q) for q in pts], [0.05, 0.045, 0.03, 0.0], color=cols[k % 3], segs=5, smooth=2))
    hx = [(-0.16 + 0.14 * t / 40, math.cos(t * 0.75) * 0.085, math.sin(t * 0.75) * 0.085) for t in range(41)]
    p.append(tube(hx, 0.009, color="steel_dark", segs=5))
    p.append(cyl(0.075, 0.12, loc=(-0.1, 0, 0), rot=(0, 90, 0), color="leather_dark", segs=12))
    p.append(torus(0.06, 0.012, loc=(-0.22, 0, 0.0), rot=(0, 90, 0), color="leather", seg=14, seg2=5))
    p.append(tube([(-0.16, 0, 0.07), (-0.26, 0.0, 0.12), (-0.34, 0.0, 0.1), (-0.36, 0.0, 0.04)], 0.012,
                  color="leather", segs=6, smooth=2))
    export(p, "Tunnel_Fur", CAT, note("Underway", "common", "A bundle of matted tunnel-rat fur bound with wire."))


def signal_coil():
    p = []
    p.append(cyl(0.065, 0.62, rot=(0, 90, 0), color="gunmetal", segs=14))
    for x in (-0.24, 0.24):
        p.append(cyl(0.19, 0.04, loc=(x, 0, 0), rot=(0, 90, 0), color=CERAMIC, segs=24))
    p.append(cyl(0.12, 0.44, rot=(0, 90, 0), color=COPPER, segs=20))
    hx = helix(0.13, 0.034, 12.5, z0=-0.215, n_per_turn=14)
    t = tube(hx, 0.016, color=COPPER, segs=5)
    move(t, rot=(0, 90, 0))
    p.append(t)
    p.append(strap_ring(0.142, 0.07, 0.008, "tape_grey", rot=(0, 90, 0), segs=24))
    leads = []
    for sx in (-1, 1):
        pts = [(sx * 0.2, 0.0, 0.14), (sx * 0.26, -0.02, 0.22), (sx * 0.3, -0.12, 0.26), (sx * 0.36, -0.2, 0.2)]
        p.append(tube(pts, 0.012, color=COPPER, segs=6, smooth=3))
        p.append(torus(0.026, 0.009, loc=(sx * 0.37, -0.215, 0.19), rot=(60, 0, 0), color="brass", seg=12, seg2=5))
        leads.append(Vector((sx * 0.35, -0.22, 0.19)))
    rnd = random.Random(4)
    a, b = leads
    zz = [tuple(a)]
    for k in range(1, 8):
        q = a + (b - a) * (k / 8)
        zz.append(tuple(q + Vector((0, rnd.uniform(-0.03, 0.03), rnd.uniform(-0.04, 0.05) + 0.08 * math.sin(math.pi * k / 8)))))
    zz.append(tuple(b))
    p.append(tube(zz, 0.007, color="glow_cyan", segs=5))
    for x in (-0.12, 0.05):
        p.append(sparkle(0.03, "glow_cyan", loc=(x, -0.22, 0.27), rot=(90, 0, 0)))
    export(p, "Signal_Coil", CAT, note("Underway", "common",
                                       "A wound copper signal coil; a Signal Wraith arc jumps its leads (_Glow, Neon)."))


def ticket_stub():
    p = []
    w, h = 0.62, 0.28
    outl = [(-w / 2, -h / 2), (w / 2, -h / 2)]
    for k in range(9):
        y = -h / 2 + h * (k + 0.5) / 9
        outl += [(w / 2 + 0.0, y - h / 18 * 0.9), (w / 2 + 0.014, y)]
    outl += [(w / 2, h / 2), (0.13, h / 2), (0.1, h / 2 - 0.04), (0.07, h / 2), (-w / 2, h / 2)]
    for k in range(5):
        t = slab(outl, thickness=0.006, color=TICKET[k % 4], name="ticket")
        move(t, loc=(0.25, 0, 0), rot=(0, 0, 0))
        move(t, rot=(0, 0, -14 + k * 7), loc=(-0.25, 0, 0.008 * k))
        p.append(t)
    top_z = 0.008 * 4 + 0.004
    deco = []
    deco.append(box((0.07, h - 0.02, 0.002), loc=(-0.2, 0, top_z), color=mat("itm_ticket_band", "painted", "7a3a34", rust=0.0)))
    for r in range(3):
        deco.append(box((0.24 - r * 0.05, 0.016, 0.002), loc=(0.02 - r * 0.025, 0.06 - r * 0.045, top_z), color="ink"))
    deco.append(cyl(0.025, 0.004, loc=(0.2, -0.07, top_z), color="soot", segs=14))
    deco.append(box((0.12, 0.01, 0.002), loc=(0.02, -0.09, top_z), color="ink"))
    for d in deco:
        move(d, loc=(0.25, 0, 0))
        move(d, rot=(0, 0, 14), loc=(-0.25, 0, 0))
    p += deco
    p.append(tube(stadium_loop(-0.12, 0.0, 0.016, 0.19, 0.03, "YZ", 24), 0.01, color=RUBBERBAND, segs=6))
    export(p, "Ticket_Stub", CAT, note("Underway", "common", "A fanned stack of punched train ticket stubs in a rubber band."))


def stationmasters_watch():
    p = []
    p.append(lathe([(0, -0.05), (0.27, -0.05), (0.3, -0.03), (0.31, 0.0), (0.3, 0.03), (0.285, 0.045), (0, 0.045)],
                   color=WATCH_CASE, segs=32))
    p.append(revolve([(0.25, 0.04), (0.292, 0.04), (0.292, 0.062), (0.25, 0.062)], WATCH_CASE, segs=32))
    p.append(nb(cyl(0.255, 0.012, loc=(0, 0, 0.048), color=DIAL, segs=32)))
    dz = 0.057
    for k in range(12):
        a = math.radians(90 - 30 * k)
        big = k % 3 == 0
        p.append(nb(box((0.016 if big else 0.01, 0.045 if big else 0.03, 0.005),
                        loc=(math.cos(a) * 0.205, math.sin(a) * 0.205, dz), rot=(0, 0, math.degrees(a) - 90), color="ink")))
    p.append(nb(ring_slab(0.226, 0.232, 0.004, "ink", loc=(0, 0, dz), segs=32)))
    p.append(nb(ring_slab(0.036, 0.045, 0.004, "ink", loc=(0, -0.11, dz), segs=16)))
    p.append(nb(box((0.006, 0.035, 0.004), loc=(0.006, -0.1, dz + 0.002), rot=(0, 0, -30), color=BLUED)))
    hour = slab([(-0.012, -0.03), (0.012, -0.03), (0.01, 0.08), (0.026, 0.1), (0.0, 0.14), (-0.026, 0.1), (-0.01, 0.08)],
                thickness=0.006, color=BLUED)
    move(hour, rot=(0, 0, 60), loc=(0, 0, dz + 0.006))
    minute = slab([(-0.008, -0.035), (0.008, -0.035), (0.006, 0.17), (0.0, 0.2), (-0.006, 0.17)], thickness=0.005,
                  color=BLUED)
    move(minute, rot=(0, 0, -60), loc=(0, 0, dz + 0.011))
    p += [nb(hour), nb(minute), nb(cyl(0.016, 0.02, loc=(0, 0, dz + 0.01), color="brass", segs=10))]
    p.append(cyl(0.028, 0.06, loc=(0, 0.33, 0), rot=(90, 0, 0), color=WATCH_CASE, segs=10))
    p.append(cyl(0.045, 0.055, loc=(0, 0.385, 0), rot=(90, 0, 0), color=WATCH_CASE, segs=16))
    for k in range(10):
        a = 2 * math.pi * k / 10
        p.append(nb(box((0.008, 0.05, 0.012), loc=(math.cos(a) * 0.046, 0.385, math.sin(a) * 0.046),
                        rot=(0, -math.degrees(a), 0), color=WATCH_CASE)))
    p.append(torus(0.075, 0.012, loc=(0, 0.4, 0), color=WATCH_CASE, seg=20, seg2=6, arc=240, rot=(0, 0, -30)))
    p += chain([(0, 0.475, 0), (0.1, 0.56, -0.01), (0.28, 0.6, -0.02), (0.44, 0.5, -0.03), (0.5, 0.32, -0.04)], 0.03,
               0.007, WATCH_CASE, spacing=0.062)
    p.append(cyl(0.012, 0.12, loc=(0.5, 0.28, -0.04), rot=(0, 90, 0), color=WATCH_CASE, segs=8))
    for o in p:
        move(o, rot=(38, 0, 0))
    export(p, "Stationmasters_Watch", CAT, note("Underway", "rare",
                                                "A brass station pocket watch on its chain. (Material version; the "
                                                "amulet is a separate catalog item.)"))


# ======================================================================================
# Glasslands
# ======================================================================================
def glass_fang():
    p = []
    fang = tube([(0, 0, -0.25), (0, 0, -0.05), (0, -0.05, 0.2), (0, -0.15, 0.42), (0, -0.25, 0.52)],
                [0.1, 0.1, 0.075, 0.03, 0.002], color=GLASSFANG, segs=6, smooth=3)
    p.append(fang)
    base = rock(0.13, loc=(0, 0.01, -0.3), color="glass_sand", seed=3, jitter=0.25, scale=(1.1, 1.0, 0.8))
    p.append(base)
    for sx in (-1, 1):
        p.append(tube([(sx * 0.03, 0, -0.32), (sx * 0.06, 0.02, -0.45), (sx * 0.075, 0.04, -0.52)], [0.05, 0.035, 0.01],
                      color="glass_sand", segs=6, smooth=2))
    rnd = random.Random(8)
    for k in range(4):
        c = crystal_point(0.05, rnd.uniform(0.1, 0.18), "crystal", seed=k)
        orient_to(c, (rnd.uniform(-1, 1), rnd.uniform(0.3, 1), rnd.uniform(-0.2, 0.6)), (0, 0.04, -0.2 + 0.09 * k))
        p.append(c)
    export(p, "Glass_Fang", CAT, note("Glasslands", "common", "A faceted glass fang from a Glass-backed Wolf."))


def mirage_silk():
    p = []
    p.append(lathe([(0.0, -0.25), (0.22, -0.25), (0.23, -0.23), (0.22, -0.21), (0.08, -0.21), (0.08, 0.21), (0.22, 0.21),
                    (0.23, 0.23), (0.22, 0.25), (0.0, 0.25)], color="wood_light", segs=28))
    p.append(lathe([(0.08, -0.21), (0.17, -0.205), (0.185, -0.15), (0.19, 0.0), (0.185, 0.15), (0.17, 0.205), (0.08, 0.21)],
                   color=SILK, segs=28))
    for d in (1, -1):
        hx = helix(0.19, 0.4, 1.0, z0=-0.2, n_per_turn=28, phase=0.5 if d > 0 else 2.0)
        if d < 0:
            hx = [(x, -y, z) for x, y, z in hx]
        p.append(tube(hx, 0.007, color=SILK2 if d > 0 else SILK, segs=5))
    rib = [(0.185, -0.04, 0.0), (0.3, -0.12, -0.1), (0.36, -0.2, -0.22), (0.3, -0.36, -0.25), (0.12, -0.4, -0.25),
           (0.0, -0.3, -0.25), (-0.1, -0.4, -0.25)]
    p.append(tube(rib, 0.028, color=SILK2, segs=8, smooth=3, flat=0.18))
    p.append(cyl(0.03, 0.52, color="wood_dark", segs=10))
    export(p, "Mirage_Silk", CAT, note("Glasslands", "common", "A spool of shimmering Mirage Stalker silk, unwinding."))


def shard_core():
    p = []
    core = rock(0.2, color="obsidian", seed=6, jitter=0.18, subdiv=3)
    p.append(core)
    p += branching_cracks(core, "glow_amber", 0.012, count=4, length=0.35, seed=3, sink=0.4, segs=5, wander=0.6)
    rnd = random.Random(5)
    dirs = [(1, 0.2, 0.3), (-0.8, 0.4, 0.5), (0.2, -1, 0.4), (-0.3, 0.9, 0.2), (0.6, 0.6, 0.9), (-0.5, -0.6, 0.8),
            (0.1, 0.1, 1), (0.9, -0.5, -0.3), (-0.9, -0.2, -0.4)]
    for k, d in enumerate(dirs):
        dv = Vector(d).normalized()
        c = crystal_point(rnd.uniform(0.07, 0.11), rnd.uniform(0.22, 0.38), "glass_sand" if k % 3 else "crystal",
                          seed=k, jitter=0.004)
        orient_to(c, dv, dv * 0.1, spin=rnd.uniform(0, 3))
        p.append(c)
    export(p, "Shard_Core", CAT, note("Glasslands", "common",
                                      "A Shard Golem core: fused obsidian ringed with glass spikes, faint heat in its "
                                      "cracks (_Glow, Neon)."))


def sunglass_eye():
    p = []
    R = 0.26
    p.append(sphere(R, color=EYEGLASS, segs=28, rings=18))

    def cap(r0, r1, off, n=6):
        return [(r0 + (r1 - r0) * i / n, math.sqrt(max(0.0, (R + off) ** 2 - (r0 + (r1 - r0) * i / n) ** 2)))
                for i in range(n + 1)]
    iris = lathe([(0.0, R + 0.004)] + cap(0.02, 0.135, 0.004)[1:] + [(0.135, math.sqrt(R ** 2 - 0.135 ** 2) - 0.01),
                                                                      (0.0, R - 0.05)], color=IRIS, segs=28)
    p.append(iris)
    for k in range(16):
        a = 2 * math.pi * k / 16
        pts = [(math.cos(a) * rr, math.sin(a) * rr, math.sqrt((R + 0.006) ** 2 - rr * rr)) for rr in (0.06, 0.1, 0.13)]
        p.append(tube(pts, 0.006, color=IRIS_DK, segs=4))
    p.append(lathe([(0.0, R + 0.009)] + cap(0.01, 0.052, 0.009, 3)[1:] + [(0.052, R - 0.02), (0.0, R - 0.02)],
                   color="obsidian", segs=20))
    p.append(revolve([(0.052, math.sqrt((R) ** 2 - 0.052 ** 2) + 0.006), (0.066, math.sqrt(R ** 2 - 0.066 ** 2) + 0.006),
                      (0.066, math.sqrt(R ** 2 - 0.066 ** 2) - 0.01), (0.052, math.sqrt(R ** 2 - 0.052 ** 2) - 0.01)],
                     "glow_gold", segs=24))
    p.append(sparkle(0.025, "glow_gold", loc=(0.022, 0.022, R + 0.011)))
    zb = math.sqrt(R ** 2 - 0.15 ** 2)
    p.append(revolve([(0.135, zb + 0.012), (0.175, zb - 0.01), (0.175, zb - 0.04), (0.135, zb - 0.02)], SCORCH_BRASS,
                     segs=28))
    sand = rock(0.2, loc=(0, 0, -0.14), color="glass_sand", seed=2, jitter=0.3, scale=(1.05, 1.05, 0.7))
    p.append(sand)
    d = Vector((0.55, -1.0, 0.35)).normalized()
    q = Vector((0, 0, 1)).rotation_difference(d)
    for o in p:
        o.data.transform(q.to_matrix().to_4x4())
    export(p, "Sunglass_Eye", CAT, note("Glasslands", "rare",
                                        "A sun-scorched glass eye in a brass bezel; the burning pupil ring is _Glow (Neon)."))


# ======================================================================================
# Frostbound Reach
# ======================================================================================
def rime_horn():
    p = []
    N = 96
    pts, rr = [], []
    for k in range(N + 1):
        t = k / N
        a = t * 2.35 * math.pi
        r = 0.46 * math.exp(-0.16 * a)
        pts.append((math.cos(a) * r, 0.55 * t - 0.27 + 0.12 * math.sin(a * 0.5), math.sin(a) * r))
        rr.append((0.115 * (1 - t) ** 0.85 + 0.01) * (1 + 0.09 * math.cos(2 * math.pi * 17 * t) * (1 - t)))
    hn = tube(pts, rr, color=RAMHORN, segs=10, flat=0.8)
    p.append(hn)
    d = (Vector(pts[0]) - Vector(pts[1])).normalized()
    p.append(orient_to(cyl(0.113, 0.014, color="bone_white", segs=12), d, Vector(pts[0]) + d * 0.002))
    p.append(orient_to(cyl(0.07, 0.016, color="bone_dark", segs=10), d, Vector(pts[0]) + d * 0.006))
    p += scatter(hn, lambda k, r: cone(r.uniform(0.01, 0.018), r.uniform(0.035, 0.07), color="frost", segs=5), 44,
                 seed=3, sink=0.008, normal_min_z=0.35)
    p += scatter(hn, lambda k, r: rock(r.uniform(0.035, 0.06), color="ice", seed=k, subdiv=2, scale=(1, 0.8, 0.3)), 5,
                 seed=7, sink=0.01, normal_min_z=0.5)
    for o in p:
        move(o, rot=(-10, 0, 38))
    export(p, "Rime_Horn", CAT, note("Frostbound Reach", "common", "A curled Rimehorn Ram horn furred with rime frost."))


def frozen_feather():
    p = []
    fp = feather(1.0, 0.3, color="feather_white", quill="bone_white", curve=18, seed=2)
    for o in fp:
        move(o, rot=(90, 0, 30), loc=(0, 0, 0.02))
    p += fp
    ice = rock(0.16, color="ice", seed=5, subdiv=1, jitter=0.3, scale=(1.0, 1.25, 0.7))
    ice["ak_hard"] = True
    move(ice, rot=(0, 0, 30), loc=(0.03, 0.05, 0.07))
    p.append(ice)
    rnd = random.Random(4)
    for k in range(4):
        c = crystal_point(0.07, rnd.uniform(0.16, 0.26), "ice_dark" if k % 2 else "ice", seed=k)
        orient_to(c, (rnd.uniform(-0.7, 0.7), rnd.uniform(-0.7, 0.7), 1.0), (0.03 + rnd.uniform(-0.08, 0.08),
                                                                             0.05 + rnd.uniform(-0.1, 0.1), 0.06))
        p.append(c)
    for v in fp[1:]:
        p += scatter(v, lambda k, r: ico(r.uniform(0.012, 0.02), color="frost", subdiv=1), 12, seed=len(p),
                     sink=0.004, normal_min_z=0.4)
    export(p, "Frozen_Feather", CAT, note("Frostbound Reach", "common", "An Ice Wraith feather, its quill locked in ice."),
           view=HIGH)


def avalanche_core():
    p = []
    core = rock(0.3, color="ice_dark", seed=8, jitter=0.3, subdiv=2)
    p.append(core)
    cap = rock(0.2, loc=(0.03, 0.02, 0.2), color="snow", seed=3, jitter=0.25, scale=(1.2, 1.1, 0.55))
    p.append(cap)
    p += scatter(core, lambda k, r: rock(r.uniform(0.04, 0.075), color="stone_dark" if k % 2 else "stone", seed=k,
                                         subdiv=2), 7, seed=5, sink=0.025, zmax=0.1)
    p += branching_cracks(core, "glow_cyan", 0.013, count=5, length=0.45, seed=6, sink=0.4, segs=5, wander=0.5,
                          zmax=0.12)
    export(p, "Avalanche_Core", CAT, note("Frostbound Reach", "common",
                                          "A dense core of packed ice and stone; cold light in its cracks (_Glow, Neon)."))


def aurora_pelt():
    p = []
    for k in range(3):
        b = box((0.8 - k * 0.06, 0.52 - k * 0.04, 0.07), loc=(0, 0, 0.035 + 0.065 * k), rot=(0, 0, k * 4),
                color="fur_white", bevel=0.03, segments=1)
        subdivide(b, 1)
        add_noise(b, 0.012, scale=8, seed=k)
        p.append(b)
    tail = [(0.38, 0.2, 0.12), (0.5, 0.05, 0.16), (0.48, -0.2, 0.2), (0.3, -0.34, 0.22), (0.05, -0.36, 0.24),
            (-0.18, -0.3, 0.26)]
    tl = tube(tail, [0.07, 0.1, 0.11, 0.1, 0.075, 0.025], color="fur_white", segs=10, smooth=3)
    add_noise(tl, 0.01, scale=10)
    p.append(tl)
    tree = bvh(tl)
    for k in range(5):
        v = vein(tl, (0.48 - 0.02 * k, -0.15 + 0.07 * k, 0.32), (-0.6, -0.8, 0.0), 0.55, 0.01, "glow_aurora", sink=0.3,
                 wander=0.15, seed=k, tree=tree)
        if v:
            p.append(v)
    p.append(cone(0.035, 0.1, loc=(-0.2, -0.29, 0.26), rot=(0, -90, -20), color="glow_aurora", segs=8))
    band = strap_ring(0.3, 0.04, 0.015, "leather", rot=(0, 90, 0), segs=24)
    band.data.transform(Matrix.Diagonal((1, 1, 0.42, 1)))
    band.data.transform(Matrix.Translation((-0.1, 0, 0.12)))
    p.append(band)
    export(p, "Aurora_Pelt", CAT, note("Frostbound Reach", "rare",
                                       "A folded Aurora Fox pelt; its tail still shimmers with aurora (_Glow, Neon)."),
           view=HIGH)


# ======================================================================================
# The Wound
# ======================================================================================
def starburnt_ash():
    p = []
    hp = heap(0.44, 0.2, "ash_black", seed=7)
    p.append(hp)
    p += branching_cracks(hp, "glow_ember", 0.011, count=5, length=0.35, seed=2, sink=0.4, segs=5, wander=0.6,
                          normal_min_z=0.3)
    p += scatter(hp, lambda k, r: ico(r.uniform(0.01, 0.018), color="glow_ember", subdiv=1), 12, seed=5, sink=0.004)
    p += scatter(hp, lambda k, r: sparkle(r.uniform(0.02, 0.03), "glow_star"), 3, seed=8, sink=-0.006,
                 normal_min_z=0.6)
    p += scatter(hp, lambda k, r: rock(r.uniform(0.03, 0.06), color="charcoal", seed=k, subdiv=1), 6, seed=11,
                 sink=0.012)
    export(p, "Starburnt_Ash", CAT, note("The Wound", "common", "Black star-burnt ash, still smouldering (_Glow, Neon)."))


def myth_gear():
    p = []
    rim = nb(holed_slab(gear_outline(16, 0.42, 0.5), 0.33, 0.12, "bronze"))
    p.append(rim)
    p.append(cyl(0.12, 0.17, color="gunmetal", segs=20))
    p.append(nb(cyl(0.05, 0.172, color="soot", segs=12)))
    for k in range(5):
        a = 2 * math.pi * k / 5
        p.append(box((0.24, 0.07, 0.07), loc=(math.cos(a) * 0.225, math.sin(a) * 0.225, 0), rot=(0, 0, math.degrees(a)),
                     color=MYTH_BRONZE, bevel=0.012, segments=1))
        p.append(nb(cyl(0.022, 0.18, loc=(math.cos(a + 0.63) * 0.085, math.sin(a + 0.63) * 0.085, 0), color="steel_dark",
                        segs=6)))
    for z in (0.061, -0.061):
        p.append(nb(ring_slab(0.35, 0.37, 0.006, "gold", loc=(0, 0, z), segs=40)))
        for k in range(8):
            a = 2 * math.pi * (k + 0.5) / 8
            p.append(nb(box((0.03, 0.012, 0.006), loc=(math.cos(a) * 0.39, math.sin(a) * 0.39, z),
                            rot=(0, 0, math.degrees(a)), color="gold")))
    for o in p:
        move(o, rot=(70, 0, 20))
    export(p, "Myth_Gear", CAT, note("The Wound", "common", "A heavy bronze cog from a Myth Engine, gold-chased."))


def unwritten_ink():
    p = []
    prof = [(0, 0), (0.12, 0.008), (0.19, 0.07), (0.205, 0.14), (0.18, 0.22), (0.12, 0.3), (0.065, 0.37), (0.048, 0.42),
            (0.055, 0.44), (0.055, 0.46)]
    liq, gl = vessel(prof, 0.26, glass=GLASS_EMPTY, liquid=INK_GLASS, segs=24)
    p += [liq, gl]
    p.append(lathe([(0.06, 0.44), (0.075, 0.46), (0.07, 0.5), (0.03, 0.525), (0.0, 0.53)], color=SEALWAX, segs=16))
    tree_g = bvh(gl)
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.4
        v = vein(gl, (math.cos(a) * 0.06, math.sin(a) * 0.06, 0.44), (math.cos(a), math.sin(a), -1.2), 0.12, 0.013,
                 SEALWAX, sink=0.3, wander=0.1, seed=k, tree=tree_g, gravity=0.7)
        if v:
            p.append(v)
    tree_l = bvh(liq)
    for k in range(4):
        a = 2 * math.pi * k / 4
        v = vein(liq, (math.cos(a) * 0.2, math.sin(a) * 0.2, 0.08 + 0.04 * k), (-math.sin(a), math.cos(a), 0.25), 0.4,
                 0.008, "glow_ink", sink=0.3, wander=0.35, seed=k + 3, tree=tree_l)
        if v:
            p.append(v)
    v = vein(gl, (0.05, -0.04, 0.4), (0.3, -1, -0.6), 0.3, 0.012, "ink", sink=0.3, wander=0.15, seed=9, gravity=0.6)
    if v:
        p.append(v)
    export(p, "Unwritten_Ink", CAT, note("The Wound", "common",
                                         "A wax-sealed flask of Unwritten ink; half-formed script glows in it (_Glow)."))


def crater_heartstone():
    p = []
    nodes = [(0, 0, 0), (-0.13, 0, 0.1), (0.13, 0.02, 0.08), (0.02, 0, -0.22)]
    edges = [(0, 1), (0, 2), (0, 3)]
    radii = [(0.2, 0.17), (0.16, 0.14), (0.15, 0.13), 0.05]
    hs = skin_body(nodes, edges, radii, color=METEOR, subdiv=2, lumpy=0.018, seed=3, name="heart")
    p.append(hs)
    for (a, b, r) in (((-0.06, 0.02, 0.14), (-0.12, 0.04, 0.28), 0.045), ((0.06, -0.02, 0.14), (0.12, -0.04, 0.26), 0.04),
                      ((0.0, 0.08, 0.14), (0.02, 0.14, 0.25), 0.032)):
        av, bv = Vector(a), Vector(b)
        p.append(tube([a, tuple((av + bv) / 2 + Vector((0.01, 0, 0.01))), b], [r * 1.15, r, r * 0.95], color=METEOR,
                      segs=10, smooth=2))
        d = (bv - av).normalized()
        p.append(orient_to(cyl(r * 0.7, 0.012, color="glow_ember", segs=12), d, bv - d * 0.002))
    p += branching_cracks(hs, "glow_fire", 0.013, count=6, length=0.4, seed=4, sink=0.45, segs=5, wander=0.5)
    p += scatter(hs, lambda k, r: crystal_point(0.03, r.uniform(0.05, 0.09), "obsidian", sides=5, seed=k), 5, seed=6,
                 sink=0.01)
    export(p, "Crater_Heartstone", CAT, note("The Wound", "rare",
                                             "A heart-shaped lump of meteorite with a molten core (_Glow, Neon). "
                                             "(Material version; the amulet is a separate catalog item.)"))


# ======================================================================================
# Skyfall Isles
# ======================================================================================
def sky_ray_membrane():
    p = fan_membrane(0.1, 0.78, 105, 5, 0.035, RAYSKIN, rib_color="bone_white", rib_r=0.011)
    fan = p[0]
    tree = bvh(fan)
    for k in range(6):
        a = math.radians(-45 + 18 * k)
        v = vein(fan, (math.sin(a) * 0.4, math.cos(a) * 0.4, 0.05), (math.sin(a + 0.4), math.cos(a + 0.4), 0), 0.3, 0.006,
                 RAYVEIN, sink=0.2, wander=0.4, seed=k, tree=tree)
        if v:
            p.append(v)
    p.append(cyl(0.07, 0.1, loc=(0, 0.06, 0.0), rot=(90, 0, 0), color="leather", segs=12))
    p.append(torus(0.075, 0.014, loc=(0, 0.06, 0.0), rot=(90, 0, 0), color="leather_dark", seg=14, seg2=5))
    for o in p:
        move(o, loc=(0, -0.38, 0))
    export(p, "Sky_Ray_Membrane", CAT, note("Skyfall Isles", "common", "A fan-folded Sky Ray wing membrane on cartilage ribs."),
           view=HIGH)


def wisp_essence():
    p = []
    prof = [(0, 0), (0.1, 0.006), (0.2, 0.06), (0.25, 0.16), (0.24, 0.26), (0.18, 0.34), (0.075, 0.39), (0.055, 0.42),
            (0.055, 0.55), (0.07, 0.56), (0.07, 0.58)]
    liq, gl = vessel(prof, 0.24, glass="glass", liquid="glow_silverblue", segs=28)
    p += [liq, gl]
    p.append(cork(0.05, 0.058, 0.08, loc=(0, 0, 0.6)))
    wp = [(math.cos(a) * (0.015 + 0.03 * a / 9.4), math.sin(a) * (0.015 + 0.03 * a / 9.4), 0.64 + 0.15 * a / 9.4)
          for a in [9.4 * k / 24 for k in range(25)]]
    p.append(tube(wp, [0.014 * (1 - k / 25) + 0.002 for k in range(25)], color="glow_silverblue", segs=6))
    p.append(torus(0.12, 0.03, loc=(0, 0, 0.012), color="itm_cork", seg=20, seg2=6))
    p.append(tube([(0.055, 0, 0.5), (0.2, 0.0, 0.48), (0.26, -0.05, 0.4)], 0.006, color="twine" if False else TWINE,
                  segs=5, smooth=2))
    p.append(box((0.08, 0.004, 0.11), loc=(0.27, -0.06, 0.34), rot=(0, 0, 20), color=LABEL))
    export(p, "Wisp_Essence", CAT, note("Skyfall Isles", "common",
                                        "A corked flask of Gravity Wisp essence, a wisp curling from the stopper "
                                        "(_Glow, Neon)."))


def sentinel_plate():
    p = []
    W, H = 0.95, 0.68
    pl = sheet(W, H, nx=14, ny=3, thickness=0.05, color=SENTINEL, name="plate")
    move(pl, rot=(90, 0, 0), loc=(0, -H / 2, 0))
    xs = [-W / 2 + W * k / 14 for k in range(15)]
    trims = [tube([(x, y, 0.02) for x in xs], 0.034, color="bronze", segs=8) for y in (-H / 2 + 0.03, H / 2 - 0.03)]
    rune = tube([(x, 0.0, 0.026) for x in xs[1:-1]], 0.011, color="glow_silverblue", segs=6)
    chevs = []
    for k in range(4):
        x0 = -0.3 + k * 0.2
        chevs.append(tube([(x0 - 0.04, -0.08, 0.026), (x0 + 0.02, 0.0, 0.026), (x0 - 0.04, 0.08, 0.026)], 0.009,
                          color="glow_silverblue", segs=5))
    rivets = []
    for y in (-H / 2 + 0.03, H / 2 - 0.03):
        for k in range(6):
            rivets.append(nb(sphere(0.022, loc=(-0.4 + k * 0.16, y, 0.052), color="brass", segs=8, rings=5)))
    allp = [pl] + trims + [rune] + chevs + rivets
    bend_all(allp, "X", "Z", -60, -W / 2, W / 2)
    add_noise(pl, 0.005, scale=5)
    p += allp
    p.append(tube([(0.44, 0.12, -0.12), (0.5, 0.12, -0.2), (0.6, 0.14, -0.24), (0.7, 0.16, -0.24)], 0.02,
                  color="leather", segs=6, smooth=2, flat=0.3))
    p.append(ring_slab(0.03, 0.05, 0.012, "brass", loc=(0.72, 0.16, -0.24), rot=(0, 90, 0), segs=6))
    export(p, "Sentinel_Plate", CAT, note("Skyfall Isles", "common",
                                          "A curved Skyfall Sentinel armour plate; sky-rune inlay is _Glow (Neon)."),
           view=HIGH)


def driftstone():
    p = []
    st = rock(0.42, color="stone", seed=12, jitter=0.18, subdiv=3)
    for v in st.data.vertices:
        if v.co.z > 0.06:
            v.co.z = 0.06 + (v.co.z - 0.06) * 0.12
        elif v.co.z < 0:
            f = 1 + v.co.z / 0.62 * 0.75
            v.co.z *= 1.5
            v.co.x *= f
            v.co.y *= f
    st.data.update()
    p.append(st)
    p.append(heap(0.36, 0.05, "moss", seed=4, loc=(0.0, 0.0, 0.075)))
    rnd = random.Random(3)
    for k in range(12):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0.05, 0.3)
        p.append(cone(0.012, rnd.uniform(0.06, 0.12), loc=(math.cos(a) * r, math.sin(a) * r, 0.12),
                      rot=(rnd.uniform(-20, 20), rnd.uniform(-20, 20), 0), color="grass", segs=4))
    p.append(rock(0.06, loc=(0.12, -0.1, 0.14), color="stone_dark", seed=2, subdiv=2))
    p += branching_cracks(st, "glow_silverblue", 0.011, count=5, length=0.45, seed=7, sink=0.4, segs=5, wander=0.4,
                          zmax=-0.05)
    export(p, "Driftstone", CAT, note("Skyfall Isles", "rare",
                                      "A palm-sized floating isle; levitation veins underneath are _Glow (Neon). "
                                      "Let it hover."))


# ======================================================================================
# The Endless Descent
# ======================================================================================
def deep_ink():
    p = []
    p.append(sphere(0.2, color="ink", segs=28, rings=18))
    for k in range(4):
        p.append(torus(0.21, 0.014, rot=(90, 0, 45 * k), color="iron", seg=32, seg2=6))
    p.append(lathe([(0.0, 0.17), (0.09, 0.17), (0.1, 0.2), (0.07, 0.24), (0.0, 0.25)], color="iron", segs=16))
    p.append(torus(0.05, 0.012, loc=(0, 0, 0.29), rot=(90, 0, 0), color="iron", seg=16, seg2=5))
    p.append(lathe([(0.0, -0.26), (0.03, -0.25), (0.08, -0.2), (0.09, -0.17), (0.0, -0.17)], color="iron", segs=16))
    p.append(tube([(0.0, 0.0, -0.25), (0.0, 0.0, -0.3), (0.0, 0.0, -0.34)], [0.02, 0.016, 0.0], color="ink", segs=8))
    p.append(sphere(0.022, loc=(0, 0, -0.37), color="ink", segs=10, rings=6, scale=(1, 1, 1.3)))
    p.append(torus(0.212, 0.005, rot=(0, 0, 0), color="glow_void_edge", seg=40, seg2=5))
    p.append(sparkle(0.03, "glow_void_edge", loc=(0.0, -0.205, 0.05), rot=(90, 0, 0)))
    export(p, "Deep_Ink", CAT, note("The Endless Descent", "common (every floor)",
                                    "A bead of Deep Ink held in an iron cage; the thin white rim is _Glow (Neon)."))


BUILDERS = [
    ("Rusted_Bolt", rusted_bolt), ("Paper_Scrap", paper_scrap), ("Crow_Glass", crow_glass),
    ("Hollowed_Tag", hollowed_tag),
    ("Office_Ink", office_ink), ("Gargoyle_Ash", gargoyle_ash), ("Copper_Cable", copper_cable),
    ("Faceless_Mask", faceless_mask),
    ("Barkhide", barkhide), ("Lantern_Dust", lantern_dust), ("Thorn_Fang", thorn_fang), ("Dryad_Paper", dryad_paper),
    ("Ash_Shell", ash_shell), ("Brine_Pearl", brine_pearl), ("Kelp_Rope", kelp_rope),
    ("Lighthouse_Lens", lighthouse_lens),
    ("Tunnel_Fur", tunnel_fur), ("Signal_Coil", signal_coil), ("Ticket_Stub", ticket_stub),
    ("Stationmasters_Watch", stationmasters_watch),
    ("Glass_Fang", glass_fang), ("Mirage_Silk", mirage_silk), ("Shard_Core", shard_core), ("Sunglass_Eye", sunglass_eye),
    ("Rime_Horn", rime_horn), ("Frozen_Feather", frozen_feather), ("Avalanche_Core", avalanche_core),
    ("Aurora_Pelt", aurora_pelt),
    ("Starburnt_Ash", starburnt_ash), ("Myth_Gear", myth_gear), ("Unwritten_Ink", unwritten_ink),
    ("Crater_Heartstone", crater_heartstone),
    ("Sky_Ray_Membrane", sky_ray_membrane), ("Wisp_Essence", wisp_essence), ("Sentinel_Plate", sentinel_plate),
    ("Driftstone", driftstone),
    ("Deep_Ink", deep_ink),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
