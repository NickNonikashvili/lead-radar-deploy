"""
Grow a Mutant v0.6 - build the Frozen Wild or the Abyss Wild in Blender from islands_layout.py and render the
concept shots (with the island's lighting, fog, snowfall / caustics and bubbles).

    nice -n 5 <blender-python> tools/assemble_islands.py --island FrozenWild --out 1_Concept [--shots a,b]
        [--res 1600] [--samples 24] [--threads 2] [--blend PATH]

Fog, snow, caustics and bubbles are done the cheap way: a beauty render, a 2-sample depth render and (Abyss) a
2-sample caustics render, mixed with numpy, then snow / bubbles / light shafts drawn on top with Pillow. The
Roblox look comes from the Lighting / Atmosphere presets in ISLANDS.md, not from these renders.
"""
import math
import os
import random
import sys
import time

import bpy
from mathutils import Matrix, Vector

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(TOOLS, "..", "..", ".."))
BLENDER = os.path.join(REPO, "blender")
for p in (BLENDER, os.path.join(BLENDER, "world2"), TOOLS):
    if p not in sys.path:
        sys.path.insert(0, p)

import build                      # noqa: E402
import assemble as A              # noqa: E402  (B, place_matrix, coll, offset_poly, to_b2, Protos, instance)
import islands_layout as IL       # noqa: E402

MODS = ["w2_hub", "v06_frost", "v06_abyss", "v06_portals", "v06_gear"]


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def lin(c):
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


# ---------------------------------------------------------------------------------------------------- looks
LOOK = {
    "FrozenWild": dict(
        sky=((0.86, 0.92, 0.98), (0.42, 0.60, 0.86)), world=0.95, sun=(3.0, (1.0, 0.96, 0.90), 34, -140),
        fog="#D8E8F5", fog_top=None, fog_start=90.0, fog_end=1100.0, fog_max=0.62, fog_pow=0.9,
        beach="Ice", skirt="FrostDark", crater="IceBlue", path=("Frost", "FrostDark"), sea_z=-2.6,
        snow=True, bubbles=False, caustics=False),
    "AbyssWild": dict(
        sky=((0.10, 0.36, 0.44), (0.03, 0.14, 0.22)), world=1.0, sun=(2.4, (0.62, 0.92, 1.0), 68, -120),
        fog="#1B5A7A", fog_top="#3C93AE", fog_start=14.0, fog_end=430.0, fog_max=0.9, fog_pow=0.75,
        beach="ShoreDark", skirt="SharkDark", crater="SharkDark", path=("Sand", "ShoreDark"), sea_z=-34.0,
        snow=False, bubbles=True, caustics=True),
}

# recolour sets: name -> (primary hex, dim) ; used for the renders and listed in ISLANDS.md
TINT = {
    "Frost Shore": ("#9ADFFF", 1.0), "Pine Drifts": ("#F7FCFF", 1.0), "Ice Caverns": ("#39C3E6", 0.9),
    "Aurora Fields": ("#E8DAFF", 1.0), "Blizzard Peak": ("#DCE6EE", 1.0), "Frost Colossus": ("#DCE6EE", 1.0),
    "Blizzard Wyrm": ("#F7FCFF", 1.0),
    "Kelp Forest": ("#3F7B54", 1.0), "Coral Maze": ("#FF8B6A", 1.0), "Sunken Wrecks": ("#2E7D78", 1.0),
    "Glow Trench": ("#1E2B6C", 0.8), "Abyss Rift": ("#34303D", 0.6), "Deep Leviathan": ("#1E2B6C", 0.9),
    "Abyss Sovereign": ("#40287F", 0.9),
}


def args():
    a = sys.argv
    a = a[a.index("--") + 1:] if "--" in a else a[1:]
    o = dict(island="FrozenWild", out=None, shots=None, res=1600, samples=24, threads=2, blend=None)
    i = 0
    while i < len(a):
        k = a[i]
        if k in ("--island", "--out", "--blend"):
            o[k[2:]] = a[i + 1]; i += 1
        elif k == "--shots":
            o["shots"] = a[i + 1].split(","); i += 1
        elif k in ("--res", "--samples", "--threads"):
            o[k[2:]] = int(a[i + 1]); i += 1
        i += 1
    if not o["out"]:
        raise SystemExit("--out DIR is required")
    return o


# ---------------------------------------------------------------------------------------------------- terrain
def build_terrain(core, isl, look, parent):
    tc = A.coll("Terrain_" + isl["key"], parent)
    b = core.Builder("Terrain_" + isl["key"], tc)
    b.max_bseg = 1

    def slab(poly, top, depth, color):
        b.extrude(A.to_b2(poly), depth, color, loc=(0, 0, top - depth / 2))

    cx, cz = isl["centre"]
    coast = isl["coast"]
    b.box((cx, -cz, look["sea_z"]), (6000, 6000, 0.4), isl["sea"], bevel=0)
    if isl["key"] == "FrozenWild":                    # a frozen shelf with cracks round the island
        slab(A.offset_poly(coast, -26.0), -1.6, 0.6, "Frost")
        slab(A.offset_poly(coast, -60.0), -1.9, 0.4, "IceBlue")
    else:                                             # the sea floor drops away into the dark
        slab(A.offset_poly(coast, -30.0), -10.0, 4.0, "SharkDark")
    depth = 10.0 if isl["key"] == "FrozenWild" else 40.0
    slab(A.offset_poly(coast, -3.0), -0.8, depth, look["skirt"])
    slab(coast, -0.3, 2.0, look["beach"])

    def bearing(p):
        return math.degrees(math.atan2(p[0] - cx, -(p[1] - cz))) % 360

    def radius_at(a):
        best = min(coast, key=lambda p: abs(((bearing(p) - a + 180) % 360) - 180))
        return math.hypot(best[0] - cx, best[1] - cz)

    for aid, ar in isl["areas"].items():
        a0 = ar["a0"]
        a1 = ar["a1"] if ar["a1"] > a0 else ar["a1"] + 360
        pts = [(cx, cz)]
        a = a0
        while a <= a1 + 1e-6:
            pts.append(IL.compass((cx, cz), radius_at(a % 360) - 14.0, a))
            a += 4.0
        pts.append(IL.compass((cx, cz), radius_at(a1 % 360) - 14.0, a1))
        slab(pts, 0.0, 1.0, ar["ground"])
    b.cyl((cx, -cz, -0.4), isl["crater_r"], 0.5, look["crater"], segs=48)
    mat, trim = look["path"]
    for f in isl["floors"]:
        top = 0.2
        pts = f["pts"] if f["kind"] == "path" else [IL.compass(f["c"], f["r"], a) for a in
                                                    range(int(f["a0"]), int(f["a1"]) + 1, 4)]
        for (xa, za), (xb, zb) in zip(pts, pts[1:]):
            p0, p1 = A.B(xa, za), A.B(xb, zb)
            d = p1 - p0
            ang = math.atan2(d.y, d.x)
            mid = (p0 + p1) / 2
            b.box((mid.x, mid.y, top - 0.26), (d.length + 0.4, f["w"] + 2.0, 0.4), trim,
                  rot=Matrix.Rotation(ang, 3, "Z"), bevel=0)
            b.box((mid.x, mid.y, top - 0.2), (d.length + 0.4, f["w"], 0.4), mat, rot=Matrix.Rotation(ang, 3, "Z"),
                  bevel=0)
        for (xa, za) in pts[1:-1]:
            b.cyl((xa, -za, top - 0.455), f["w"] / 2 + 1.0, 0.4, trim, segs=16)
            b.cyl((xa, -za, top - 0.395), f["w"] / 2, 0.4, mat, segs=16)
    b.finalize()


# ---------------------------------------------------------------------------------------------------- materials
_TINTS = {}


def tint_material(core, name):
    if name in _TINTS:
        return _TINTS[name]
    hx, dim = TINT[name]
    base = core.get_material("paint")
    m = base.copy()
    m.name = "Tint_" + name.replace(" ", "")
    nt = m.node_tree
    tex = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]
    bsdf = [n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"][0]
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MIX"
    mix.inputs["Factor"].default_value = 0.6
    ins = [s for s in mix.inputs if s.type == "RGBA"]
    outs = [s for s in mix.outputs if s.type == "RGBA"]
    ins[1].default_value = lin(hexrgb(hx)) + (1.0,)
    nt.links.new(tex.outputs["Color"], ins[0])
    last = outs[0]
    if dim < 1.0:
        mul = nt.nodes.new("ShaderNodeMix")
        mul.data_type = "RGBA"
        mul.blend_type = "MULTIPLY"
        mul.inputs["Factor"].default_value = 1.0
        mi = [s for s in mul.inputs if s.type == "RGBA"]
        nt.links.new(last, mi[0])
        mi[1].default_value = (dim, dim, dim, 1.0)
        last = [s for s in mul.outputs if s.type == "RGBA"][0]
    nt.links.new(last, bsdf.inputs["Base Color"])
    _TINTS[name] = m
    return m


def fix_materials(core, obj):
    """FBX materials -> the kit's palette / neon / glass materials."""
    for i, slot in enumerate(obj.data.materials):
        nm = slot.name if slot else ""
        try:
            if "Neon_" in nm:
                obj.data.materials[i] = core.get_material("neon", nm.split("Neon_")[1].split(".")[0])
                continue
            if "Glass_" in nm:
                rest = nm.split("Glass_")[1].split(".")[0]
                col, pct = rest.rsplit("_", 1)
                obj.data.materials[i] = core.get_material("glass", col, int(pct) / 100.0)
                continue
        except Exception:
            continue
        obj.data.materials[i] = core.get_material("paint")


# ---------------------------------------------------------------------------------------------------- monsters
ANCHORS = ("Trait_Crown@Head", "Trait_Spikes@Body", "Trait_Armor@Body", "Trait_Shell@Body", "Trait_Glow@Body",
           "Trait_UnicornHorn@Head", "Body@Body", "Body@Head")
_KIT_CACHE = {}


def load_kit(core, body, parent):
    """Import Kit_<body>.fbx once: keep the body parts as mesh data, read the gear anchors (kit space, 1x)."""
    if body in _KIT_CACHE:
        return _KIT_CACHE[body]
    path = os.path.join(REPO, "Walk_Animations", "2_Rigged_Kits", "Kit_%s.fbx" % body)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path, axis_forward="-Z", axis_up="Y")
    bpy.context.view_layer.update()
    new = [o for o in bpy.data.objects if o not in before]
    parts, anchors = [], {}
    for o in new:
        if o.type == "MESH":
            nm = o.name.split(".")[0]
            if nm in ANCHORS:
                cs = [o.matrix_world @ Vector(c) for c in o.bound_box]
                anchors[nm] = (Vector((min(c.x for c in cs), min(c.y for c in cs), min(c.z for c in cs))),
                               Vector((max(c.x for c in cs), max(c.y for c in cs), max(c.z for c in cs))))
            if nm.startswith(("Body@", "BodySlot_")):
                me = o.data.copy()
                me.transform(o.matrix_world)
                tmp = bpy.data.objects.new("tmp", me)
                fix_materials(core, tmp)
                bpy.data.objects.remove(tmp)
                parts.append((nm, me))
    for o in new:
        bpy.data.objects.remove(o)
    _KIT_CACHE[body] = (parts, anchors)
    return parts, anchors


def gear_proto(core, name, cache={}):
    if name not in cache:
        c = A.coll("GearProtos", None)
        b = core.Builder(name, A.coll("gp_" + name, c))
        b.max_bseg = 1
        core.MODELS[name]["fn"](b)
        objs = b.finalize()
        cache[name] = [(o.data, o.name) for o in objs]
    return cache[name]


def clampf(v, lo=0.6, hi=1.6):
    return max(lo, min(hi, v))


def gear_matrix(slot, anchors):
    """Where a gear piece goes on a 1x kit, as documented in ISLANDS.md (kit space, Z up, front -Y)."""
    def box(n):
        return anchors.get(n) or anchors["Body@Body"]
    if slot == "hat":
        mn, mx = box("Trait_Crown@Head")
        fit = clampf((mx.x - mn.x) / 0.9, 0.6, 1.3)
        p = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z + 0.2 * (mx.z - mn.z)))
        return Matrix.Translation(p) @ Matrix.Scale(fit, 4)
    if slot == "helm":
        mn, mx = box("Body@Head")
        fit = clampf(max(mx.x - mn.x, mx.z - mn.z) / 1.6, 0.6, 2.0)
        p = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z + 0.1 * (mx.z - mn.z)))
        return Matrix.Translation(p) @ Matrix.Scale(fit, 4)
    if slot == "back":
        mn, mx = box("Trait_Spikes@Body")
        fit = clampf((mx.y - mn.y) / 1.2)
        p = Vector(((mn.x + mx.x) / 2, mn.y + 0.15 * (mx.y - mn.y), mx.z - 0.45 * (mx.z - mn.z)))
        return Matrix.Translation(p) @ Matrix.Scale(fit, 4)
    if slot == "shell":
        mn, mx = box("Trait_Shell@Body")
        fit = clampf((mx.y - mn.y) / 1.2)
        p = Vector(((mn.x + mx.x) / 2, mn.y, mx.z - 0.3 * (mx.z - mn.z)))
        return Matrix.Translation(p) @ Matrix.Rotation(math.radians(-25), 4, "X") @ Matrix.Scale(fit, 4)
    if slot == "shoulders":
        mn, mx = box("Trait_Armor@Body")
        fit = clampf((mx.x - mn.x) / 1.4)
        p = Vector(((mn.x + mx.x) / 2, mn.y + 0.3 * (mx.y - mn.y), mx.z))
        return Matrix.Translation(p) @ Matrix.Scale(fit, 4)
    if slot in ("patchL", "patchR"):
        mn, mx = box("Body@Body")
        s = -1 if slot == "patchL" else 1
        p = Vector((mx.x if s > 0 else mn.x, (mn.y + mx.y) / 2, mn.z + 0.6 * (mx.z - mn.z)))
        fit = clampf((mx.z - mn.z) / 1.6)
        return Matrix.Translation(p) @ Matrix.Rotation(math.radians(s * 75), 4, "Y") @ Matrix.Scale(fit, 4)
    if slot == "patchTop":
        mn, mx = box("Body@Body")
        p = Vector(((mn.x + mx.x) / 2, mn.y + 0.65 * (mx.y - mn.y), mx.z - 0.05))
        return Matrix.Translation(p) @ Matrix.Scale(clampf((mx.x - mn.x) / 1.2), 4)
    if slot == "lure":
        mn, mx = box("Trait_UnicornHorn@Head")
        p = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z + 0.1 * (mx.z - mn.z)))
        return Matrix.Translation(p)
    if slot == "drape":
        mn, mx = box("Body@Body")
        p = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2 + 0.2, mx.z))
        return Matrix.Translation(p) @ Matrix.Scale(clampf((mx.x - mn.x) / 1.4), 4)
    if slot == "ring":
        mn, mx = box("Body@Body")
        return Matrix.Translation((0, 0, 0.04)) @ Matrix.Scale(clampf(max(mx.x - mn.x, mx.y - mn.y) / 1.6, 0.8, 2.0),
                                                              4)
    raise ValueError(slot)


GEAR_SLOT = {
    "BossGear_Ice_FrostCrown": "hat", "BossGear_Ice_SnowCap": "hat", "BossGear_Abyss_CoralCrown": "hat",
    "BossGear_Final_BlizzardWyrmCrown": "hat", "BossGear_Final_AbyssSovereignCrown": "hat",
    "BossGear_Abyss_BubbleHelm": "helm", "BossGear_Ice_IcicleSpikes": "back", "BossGear_Abyss_ShellArmour": "shell",
    "BossGear_Ice_ShoulderPlates": "shoulders", "BossGear_Abyss_GlowSpots": "patchL",
    "BossGear_Abyss_BarnaclePatch": "patchR", "BossGear_Abyss_AnglerLure": "lure",
    "BossGear_Abyss_KelpDrape": "drape", "BossGear_Ice_FrostRing": "ring",
}


def put_monster(core, parent, body, x, z, yaw, scale, tint, gear=(), label="m", y=0.0):
    parts, anchors = load_kit(core, body, parent)
    M = A.place_matrix(x, z, yaw, y) @ Matrix.Scale(scale, 4)
    tm = tint_material(core, tint) if tint else None
    objs = []
    for nm, me in parts:
        o = bpy.data.objects.new("%s|%s" % (label, nm), me)
        o.matrix_world = M
        parent.objects.link(o)
        if tm:
            for i, slot in enumerate(o.material_slots):
                if slot.material and slot.material.name.startswith("SAM_Palette"):
                    slot.link = "OBJECT"
                    slot.material = tm
        objs.append(o)
    for g in gear:
        gname, slot = (g if isinstance(g, tuple) else (g, GEAR_SLOT[g]))
        G = M @ gear_matrix(slot, anchors)
        for me, nm in gear_proto(core, gname):
            o = bpy.data.objects.new("%s|%s" % (label, nm), me)
            o.matrix_world = G
            parent.objects.link(o)
            objs.append(o)
    return objs


# ---------------------------------------------------------------------------------------------------- dressing
def area_point(isl, aid, r, da=0.0):
    ar = isl["areas"][aid]
    return IL.compass(isl["centre"], r, ar["mid"] + da)


def dress(core, isl, parent):
    dc = A.coll("Monsters_" + isl["key"], parent)
    P = {q["id"]: q for q in isl["place"]}
    C = isl["centre"]
    if isl["key"] == "FrozenWild":
        bosses = [("arena_F1", "Blob", 4.0, "Frost Shore", ["BossGear_Ice_SnowCap", "BossGear_Ice_FrostRing"]),
                  ("arena_F3", "Hydra", 4.0, "Ice Caverns", ["BossGear_Ice_FrostCrown", "BossGear_Ice_IcicleSpikes",
                                                             "BossGear_Ice_FrostRing"]),
                  ("arena_F5", "Wyvern", 4.5, "Blizzard Wyrm", ["BossGear_Final_BlizzardWyrmCrown",
                                                                "BossGear_Ice_IcicleSpikes",
                                                                "BossGear_Ice_ShoulderPlates",
                                                                "BossGear_Ice_FrostRing"]),
                  ("crater", "Mammoth", 5.0, "Frost Colossus", ["BossGear_Ice_FrostCrown", "BossGear_Ice_ShoulderPlates",
                                                                 "BossGear_Ice_IcicleSpikes", "BossGear_Ice_FrostRing"])]
        mobs = [("F2", "Wolf", "Pine Drifts", ["BossGear_Ice_IcicleSpikes", "BossGear_Ice_ShoulderPlates"], 150, 10),
                ("F2", "Owl", "Pine Drifts", ["BossGear_Ice_SnowCap"], 166, 16),
                ("F2", "Spider", "Pine Drifts", ["BossGear_Ice_IcicleSpikes"], 160, 6),
                ("F2", "Wolf", "Pine Drifts", ["BossGear_Ice_IcicleSpikes", "BossGear_Ice_ShoulderPlates"], 178, 12),
                ("F5", "Yeti", "Blizzard Peak", ["BossGear_Ice_SnowCap", "BossGear_Ice_ShoulderPlates"], 150, -16),
                ("F5", "Griffin", "Blizzard Peak", ["BossGear_Ice_IcicleSpikes", "BossGear_Ice_FrostCrown"], 140, -4),
                ("F5", "Phoenix", "Blizzard Peak", ["BossGear_Ice_FrostCrown", "BossGear_Ice_FrostRing"], 160, 10),
                ("F1", "Blob", "Frost Shore", ["BossGear_Ice_SnowCap"], 160, 0),
                ("F1", "Crab", "Frost Shore", ["BossGear_Ice_ShoulderPlates"], 150, 10),
                ("F4", "Kitsune", "Aurora Fields", ["BossGear_Ice_FrostCrown", "BossGear_Ice_FrostRing"], 158, 0)]
    else:
        bosses = [("arena_B1", "Crab", 4.0, "Kelp Forest", ["BossGear_Abyss_ShellArmour", "BossGear_Abyss_CoralCrown",
                                                            "BossGear_Abyss_BarnaclePatch"]),
                  ("arena_B3", "Piranha", 4.0, "Glow Trench", ["BossGear_Abyss_AnglerLure",
                                                                 "BossGear_Abyss_GlowSpots",
                                                                 "BossGear_Abyss_BarnaclePatch"]),
                  ("arena_B5", "Kraken", 4.2, "Abyss Sovereign", ["BossGear_Final_AbyssSovereignCrown",
                                                                  "BossGear_Abyss_ShellArmour",
                                                                  ("BossGear_Abyss_GlowSpots", "patchL"),
                                                                  ("BossGear_Abyss_GlowSpots", "patchR")]),
                  ("crater", "Leviathan", 4.5, "Deep Leviathan", ["BossGear_Abyss_CoralCrown",
                                                                  "BossGear_Abyss_BarnaclePatch",
                                                                  "BossGear_Abyss_GlowSpots"])]
        mobs = [("B2", "Jellyfish", "Coral Maze", ["BossGear_Abyss_CoralCrown"], 150, 8),
                ("B2", "Porcupine", "Coral Maze", ["BossGear_Abyss_CoralCrown", "BossGear_Abyss_BarnaclePatch"], 166,
                 14),
                ("B2", "Shark", "Coral Maze", ["BossGear_Abyss_BarnaclePatch"], 158, 2),
                ("B2", "Jellyfish", "Coral Maze", ["BossGear_Abyss_CoralCrown"], 172, 6),
                ("B5", "Kraken", "Abyss Rift", ["BossGear_Abyss_ShellArmour", "BossGear_Abyss_GlowSpots"], 150, -14),
                ("B5", "Sentinel", "Abyss Rift", ["BossGear_Abyss_BubbleHelm", "BossGear_Abyss_BarnaclePatch"], 140,
                 -2),
                ("B5", "Starwhale", "Abyss Rift", ["BossGear_Abyss_GlowSpots", "BossGear_Abyss_KelpDrape"], 162, 10),
                ("B1", "Slug", "Kelp Forest", ["BossGear_Abyss_KelpDrape"], 160, 0),
                ("B1", "Frog", "Kelp Forest", ["BossGear_Abyss_BubbleHelm"], 150, 10),
                ("B4", "Worm", "Glow Trench", ["BossGear_Abyss_AnglerLure"], 158, 0)]
    for pid, body, sc, tint, gear in bosses:
        q = P[pid]
        put_monster(core, dc, body, q["x"], q["z"], q["yaw"], sc, tint, gear, label="boss_" + pid,
                    y=0.3 if pid != "crater" else 0.45)
    rnd = random.Random(7)
    for k, (aid, body, tint, gear, r, da) in enumerate(mobs):
        x, z = area_point(isl, aid, r, da)
        put_monster(core, dc, body, x, z, rnd.uniform(0, 360), 1.4, tint, gear, label="mob%d" % k)


# ---------------------------------------------------------------------------------------------------- shots
def shots_for(isl):
    C = isl["centre"]
    P = {q["id"]: q for q in isl["place"]}

    def cp(r, a, h):
        x, z = IL.compass(C, r, a)
        return (x, z, h)
    if isl["key"] == "FrozenWild":
        arena = P["arena_F5"]
        portal = P["portal_next"]
        ax, az = arena["x"], arena["z"]
        return {
            "frozen_overview": (cp(430, 152, 270), cp(10, 200, 0), 28),
            "frozen_pines": (cp(212, 302, 17), cp(150, 338, 3), 22),
            "frozen_peak": (cp(118, 186, 30), ((ax + portal["x"]) / 2, (az + portal["z"]) / 2, 4), 24),
            "gear_wyrm": (IL.compass((ax, az), 40, arena["yaw"] - 32) + (15,), (ax, az, 11), 32),
            "portal_compare": (IL.compass((portal["x"], portal["z"]), 27, portal["yaw"] + 18) + (7,),
                               (portal["x"], portal["z"], 6.8), 30),
        }
    arena = P["arena_B5"]
    ax, az = arena["x"], arena["z"]
    return {
        "abyss_overview": (cp(430, 152, 270), cp(10, 200, 0), 28, dict(fog_start=160.0, fog_end=1500.0, fog_max=0.7)),
        "abyss_reef": (cp(190, 309, 8), cp(158, 321, 3.5), 24),
        "abyss_rift": (cp(126, 178, 28), (ax, az, 6), 24),
        "gear_sovereign": (IL.compass((ax, az), 36, arena["yaw"] - 30) + (13,), (ax, az, 10), 32),
    }


def setup_render(look, res, samples, threads):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
    sc.cycles.transparent_max_bounces = 8
    sc.render.threads_mode = "FIXED"
    sc.render.threads = threads
    sc.render.film_transparent = False
    sc.render.resolution_x = res
    sc.render.resolution_y = int(res * 9 / 16)
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.view_settings.view_transform = "Standard"
    worlds = {}
    w = bpy.data.worlds.new("W_main")
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes.get("Background")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.5, lin(look["sky"][0]) + (1,)
    els[1].position, els[1].color = 0.9, lin(look["sky"][1]) + (1,)
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs[1].default_value = look["world"]
    worlds["main"] = w
    for k, v in (("white", 1.0), ("black", 0.0)):
        w2 = bpy.data.worlds.new("W_" + k)
        w2.use_nodes = True
        b2 = w2.node_tree.nodes.get("Background")
        b2.inputs[0].default_value = (v, v, v, 1)
        b2.inputs[1].default_value = 1.0
        worlds[k] = w2
    sc.world = w
    energy, col, elev, az = look["sun"]
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
    sc.collection.objects.link(sun)
    sun.data.energy = energy
    sun.data.color = col
    sun.data.angle = math.radians(8)
    sun.rotation_euler = (math.radians(90 - elev), 0, math.radians(az))
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.clip_end = 8000
    return cam, worlds


def override_material(kind, look):
    m = bpy.data.materials.new("OV_" + kind)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    if kind == "mist":
        cd = nt.nodes.new("ShaderNodeCameraData")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = look["fog_start"]
        mr.inputs["From Max"].default_value = look["fog_end"]
        mr.clamp = True
        nt.links.new(cd.outputs["View Distance"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], em.inputs["Color"])
    else:
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(geo.outputs["Normal"], sep.inputs[0])
        up = nt.nodes.new("ShaderNodeMapRange")
        up.inputs["From Min"].default_value = 0.35
        up.inputs["From Max"].default_value = 0.95
        up.clamp = True
        nt.links.new(sep.outputs["Z"], up.inputs["Value"])
        total = None
        for k, (scale, w) in enumerate(((0.11, 1.0), (0.23, 0.6))):
            vor = nt.nodes.new("ShaderNodeTexVoronoi")
            vor.feature = "DISTANCE_TO_EDGE"
            vor.inputs["Scale"].default_value = scale
            mp = nt.nodes.new("ShaderNodeMapping")
            mp.inputs["Location"].default_value = (k * 13.7, k * 5.3, 0)
            nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
            nt.links.new(mp.outputs["Vector"], vor.inputs["Vector"])
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["From Min"].default_value = 0.0
            mr.inputs["From Max"].default_value = 0.09
            mr.inputs["To Min"].default_value = w
            mr.inputs["To Max"].default_value = 0.0
            mr.clamp = True
            nt.links.new(vor.outputs["Distance"], mr.inputs["Value"])
            if total is None:
                total = mr.outputs["Result"]
            else:
                mx = nt.nodes.new("ShaderNodeMath")
                mx.operation = "MAXIMUM"
                nt.links.new(total, mx.inputs[0])
                nt.links.new(mr.outputs["Result"], mx.inputs[1])
                total = mx.outputs[0]
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        nt.links.new(total, mul.inputs[0])
        nt.links.new(up.outputs["Result"], mul.inputs[1])
        nt.links.new(mul.outputs[0], em.inputs["Strength"])
    return m


def render_to(path, samples=None, denoise=True):
    sc = bpy.context.scene
    keep = (sc.cycles.samples, sc.cycles.use_denoising)
    if samples:
        sc.cycles.samples = samples
        sc.cycles.use_denoising = denoise
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    sc.cycles.samples, sc.cycles.use_denoising = keep


def point_camera(cam, loc, tgt, lens):
    cam.location = A.B(*loc)
    d = A.B(*tgt) - A.B(*loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens


def shoot(cam, worlds, look, name, shot, tmp, out, extra_hide=(), lights=()):
    sc = bpy.context.scene
    vl = bpy.context.view_layer
    if len(shot) > 3:                                   # per-shot fog override (e.g. the overviews)
        look = dict(look, **shot[3])
    point_camera(cam, *shot[:3])
    for o in extra_hide:
        o.hide_render = True
    t = time.time()
    beauty = os.path.join(tmp, name + "_beauty.png")
    render_to(beauty)
    for o in lights:
        o.hide_render = True
    sc.world = worlds["white"]
    vl.material_override = override_material("mist", look)
    mist = os.path.join(tmp, name + "_mist.png")
    render_to(mist, samples=2, denoise=False)
    caus = None
    if look["caustics"]:
        sc.world = worlds["black"]
        vl.material_override = override_material("caustic", look)
        caus = os.path.join(tmp, name + "_caustic.png")
        render_to(caus, samples=2, denoise=False)
    vl.material_override = None
    sc.world = worlds["main"]
    for o in list(extra_hide) + list(lights):
        o.hide_render = False
    post(beauty, mist, caus, look, os.path.join(out, name + ".png"), seed=sum(map(ord, name)))
    print("  shot %-18s %.0fs" % (name, time.time() - t))


# ---------------------------------------------------------------------------------------------------- post
def post(beauty, mist, caus, look, outpath, seed=0):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    col = np.asarray(Image.open(beauty).convert("RGB"), dtype=np.float32) / 255.0
    m = np.asarray(Image.open(mist).convert("L"), dtype=np.float32) / 255.0
    H, W = m.shape
    f = look["fog_max"] * np.power(m, look["fog_pow"])
    fog = np.array(hexrgb(look["fog"]), dtype=np.float32)
    if look["fog_top"]:
        top = np.array(hexrgb(look["fog_top"]), dtype=np.float32)
        yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
        fogc = top * (1 - yy) + fog * yy
    else:
        fogc = fog[None, None, :]
    if caus is not None:
        c = np.asarray(Image.open(caus).convert("L"), dtype=np.float32) / 255.0
        tint = np.array((0.55, 1.0, 0.95), dtype=np.float32)
        col = col + c[..., None] * tint * 0.32 * (1 - f[..., None])
    out = col * (1 - f[..., None]) + fogc * f[..., None]
    img = Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8))
    rnd = random.Random(seed)
    if look["bubbles"]:                                   # light shafts from above, then bubbles
        rays = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(rays)
        for k in range(6):
            x0 = rnd.uniform(-0.1, 1.0) * W
            w0 = rnd.uniform(0.03, 0.08) * W
            sk = rnd.uniform(0.15, 0.3) * W
            d.polygon([(x0, 0), (x0 + w0, 0), (x0 + w0 + sk + w0 * 2, H), (x0 + sk, H)], fill=int(rnd.uniform(18, 34)))
        rays = rays.filter(ImageFilter.GaussianBlur(W / 60))
        ra = np.asarray(rays, dtype=np.float32)[..., None] / 255.0
        yy = np.linspace(1.0, 0.25, H, dtype=np.float32)[:, None, None]
        arr = np.asarray(img, dtype=np.float32) / 255.0
        arr = arr + ra * yy * np.array((0.7, 1.0, 1.0), dtype=np.float32)
        img = Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for k in range(150):
            x, y = rnd.uniform(0, W), rnd.uniform(0, H)
            r = rnd.choice((1.5, 2, 2.5, 3, 4, 5, 7, 10)) * W / 1600
            a = int(rnd.uniform(70, 150))
            d.ellipse((x - r, y - r, x + r, y + r), outline=(220, 250, 255, a), width=max(1, int(r / 4)))
            d.ellipse((x - r * 0.45, y - r * 0.55, x - r * 0.05, y - r * 0.15), fill=(255, 255, 255, a))
        img = Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")
    if look["snow"]:                                      # snowfall: far small flakes sharp, near big ones soft
        for layer, (n, r0, r1, blur, a0) in enumerate(((420, 1.0, 2.2, 0, 200), (90, 3.0, 5.5, 2.2, 220))):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            for k in range(n):
                x, y = rnd.uniform(0, W), rnd.uniform(0, H)
                r = rnd.uniform(r0, r1) * W / 1600
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rnd.uniform(0.6, 1.0) * a0)))
            if blur:
                lay = lay.filter(ImageFilter.GaussianBlur(blur * W / 1600))
            img = Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")
    img.save(outpath)


# ---------------------------------------------------------------------------------------------------- main
def main():
    o = args()
    key = o["island"]
    look = LOOK[key]
    isl = dict(IL.ISLANDS[key])
    isl["key"] = key
    out = os.path.abspath(o["out"])
    tmp = os.path.join(out, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    t0 = time.time()
    build.fresh_scene()
    core = build.load_modules(MODS)
    paths = core.save_palette_textures(os.path.join(tmp, "textures"))
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    root = A.coll("Islands_" + key)
    protos = A.Protos(core, root)
    build_terrain(core, isl, look, root)
    placed = {}
    for p in isl["place"]:
        c = A.coll("%s_%s" % (key, p["area"]), root)
        placed[p["id"]] = A.instance(protos, p["model"], A.place_matrix(p["x"], p["z"], p["yaw"], p["y"]), c, p["id"])
    dress(core, isl, root)
    for cname in ("W2_Prototypes", "GearProtos"):
        for lc in bpy.context.view_layer.layer_collection.children:
            for sub in [lc] + list(lc.children):
                if sub.name == cname:
                    sub.exclude = True
    print("placed %d models in %.0fs; missing: %s" % (len(isl["place"]), time.time() - t0, sorted(protos.missing)))
    cam, worlds = setup_render(look, o["res"], o["samples"], o["threads"])
    shots = shots_for(isl)
    # one look per portal in the island shots: the next-island portal locked (its boss is still there),
    # the return portals open (they always are)
    state_hide = []
    for p in isl["place"]:
        if p["model"].startswith("Portal_"):
            drop = "__Open" if p["id"] == "portal_next" else "__Locked"
            state_hide += [x for x in placed[p["id"]] if drop in x.name]
    for name in (o["shots"] or list(shots)):
        if name == "portal_compare":
            objs = placed["portal_next"]
            locked = [x for x in objs if "__Locked" in x.name]
            opened = [x for x in objs if "__Open" in x.name]
            q = [p for p in isl["place"] if p["id"] == "portal_next"][0]
            lamp = bpy.data.objects.new("PortalGlow", bpy.data.lights.new("PortalGlow", "POINT"))
            lamp.data.energy = 9000
            lamp.data.color = (0.35, 0.95, 1.0)
            lamp.data.shadow_soft_size = 4
            lamp.location = A.B(*IL.compass((q["x"], q["z"]), 3.0, q["yaw"])) + Vector((0, 0, 6.6))
            bpy.context.scene.collection.objects.link(lamp)
            lamp.hide_render = True
            shoot(cam, worlds, look, "portal_locked", shots[name], tmp, tmp, extra_hide=opened)
            lamp.hide_render = False
            shoot(cam, worlds, look, "portal_open", shots[name], tmp, tmp, extra_hide=locked, lights=[lamp])
            lamp.hide_render = True
            compare(os.path.join(tmp, "portal_locked.png"), os.path.join(tmp, "portal_open.png"),
                    os.path.join(out, "Concept_Portal_ToAbyss_LockedVsOpen.png"))
            continue
        shoot(cam, worlds, look, name, shots[name], tmp, out, extra_hide=state_hide)
        os.replace(os.path.join(out, name + ".png"), os.path.join(out, "Concept_%s.png" % name))
    if o["blend"]:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(o["blend"]), compress=True)
    print("done in %.0fs" % (time.time() - t0))


def compare(a, b, outpath):
    from PIL import Image, ImageDraw, ImageFont
    A_, B_ = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    W, H = A_.size
    cw = W // 2
    left = A_.crop((W // 4, 0, W // 4 + cw, H))
    right = B_.crop((W // 4, 0, W // 4 + cw, H))
    im = Image.new("RGB", (cw * 2 + 12, H + 80), (24, 28, 36))
    im.paste(left, (0, 80))
    im.paste(right, (cw + 12, 80))
    d = ImageDraw.Draw(im)
    try:
        ft = ImageFont.truetype(os.path.join(BLENDER, "fonts", "TitanOne-Regular.ttf"), 40)
        fs = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 22)
    except Exception:
        ft = fs = ImageFont.load_default()
    d.text((24, 16), "LOCKED", font=ft, fill=(170, 190, 220))
    d.text((210, 30), "Calm The Blizzard Wyrm to unlock  (__Open parts hidden)", font=fs, fill=(150, 165, 190))
    d.text((cw + 36, 16), "OPEN", font=ft, fill=(90, 240, 255))
    d.text((cw + 170, 30), "Enter Abyss Wild  (__Locked parts hidden)", font=fs, fill=(150, 165, 190))
    im.save(outpath)


if __name__ == "__main__":
    main()
