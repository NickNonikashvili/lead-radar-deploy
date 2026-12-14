"""
Grow a Mutant - world redesign: build the three islands in Blender from layout.py and render concept shots.

    python world2/assemble.py --out DIR [--shots a,b] [--res 1600] [--samples 32] [--blend PATH] [--no-render]
    (or: blender -b -P world2/assemble.py -- --out DIR ...)

Every model is built once from the model registry and placed as linked copies, exactly where layout.py says.
Coordinates: layout/Roblox x = east, z = south. Blender here: X = east, Y = north, Z = up, so a layout
point (x, z, y-up) sits at Blender (x, -z, y). A model's front (-Y in its own space) is turned to face its yaw
(compass degrees, 0 = north).

Render-only dressing (not part of the placement data): splicers, Dex and incubators inside the labs, a few
mutants, feeding boxes and lab decor in the gardens, sea and sky.
"""
import math
import os
import random
import sys
import time

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # .../blender
REPO = os.path.dirname(HERE)                                            # .../splice-a-mutant-models
for p in (HERE, os.path.join(HERE, "world2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import build                      # noqa: E402  (load_modules / fresh_scene)
import layout as L                # noqa: E402

MODS = ["w2_hub", "w2_home", "w2_nature", "w2_market", "w2_sim", "w2_wilds"]

GROUND = dict(Main="Moss", Crystal="VerdigrisLight", Goo="OozeDark", Vault="SandstoneLight", Frost="Snow",
              Rift="NebulaDark", Chest="Moss", Shore="Shore", Jungle="Frond", Ember="BasaltDark",
              Bog="OozeDark", Storm="Navy")


def args():
    a = sys.argv
    a = a[a.index("--") + 1:] if "--" in a else a[1:]
    o = dict(out=None, shots=None, res=1600, samples=32, blend=None, render=True, mutants=True)
    i = 0
    while i < len(a):
        k = a[i]
        if k == "--out":
            o["out"] = a[i + 1]; i += 1
        elif k == "--shots":
            o["shots"] = a[i + 1].split(","); i += 1
        elif k == "--res":
            o["res"] = int(a[i + 1]); i += 1
        elif k == "--samples":
            o["samples"] = int(a[i + 1]); i += 1
        elif k == "--blend":
            o["blend"] = a[i + 1]; i += 1
        elif k == "--no-render":
            o["render"] = False
        elif k == "--no-mutants":
            o["mutants"] = False
        i += 1
    if not o["out"]:
        raise SystemExit("--out DIR is required")
    return o


# ---------------------------------------------------------------------------------------------- helpers
def B(x, z, y=0.0):
    """layout (x, z, up) -> Blender vector"""
    return Vector((x, -z, y))


def place_matrix(x, z, yaw, y=0.0):
    return Matrix.Translation(B(x, z, y)) @ Matrix.Rotation(math.radians(180.0 - yaw), 4, "Z")


def coll(name, parent=None):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(c)
    return c


def offset_poly(poly, d):
    """Offset a closed (x, z) polygon inwards by d (positive) along vertex normals. Good enough for smooth coasts."""
    n = len(poly)
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    sgn = 1.0 if area > 0 else -1.0
    out = []
    for i in range(n):
        x0, z0 = poly[i - 1]
        x1, z1 = poly[i]
        x2, z2 = poly[(i + 1) % n]
        tx, tz = x2 - x0, z2 - z0
        ln = math.hypot(tx, tz) or 1.0
        nx, nz = -tz / ln * sgn, tx / ln * sgn          # left normal for CCW = inward
        out.append((x1 + nx * d, z1 + nz * d))
    return out


def to_b2(poly):
    return [(x, -z) for x, z in poly]


# ---------------------------------------------------------------------------------------------- prototypes
class Protos:
    def __init__(self, core, parent):
        self.core = core
        self.coll = coll("W2_Prototypes", parent)
        self.meshes = {}
        self.missing = set()

    def get(self, name):
        if name in self.meshes:
            return self.meshes[name]
        core = self.core
        b = core.Builder(name, coll("proto_" + name, self.coll))
        b.max_bseg = 1
        if name in core.MODELS:
            core.MODELS[name]["fn"](b)
        else:
            self.missing.add(name)
            b.box((0, 0, 1.5), (4, 4, 3), "Hazard")
        objs = b.finalize()
        self.meshes[name] = [(o.data, o.name) for o in objs]
        return self.meshes[name]

    def hide(self):
        lc = bpy.context.view_layer.layer_collection.children.get("World2")
        if lc and lc.children.get(self.coll.name):
            lc.children[self.coll.name].exclude = True


def instance(protos, name, M, c, label):
    objs = []
    for me, nm in protos.get(name):
        o = bpy.data.objects.new("%s|%s" % (label, nm), me)
        o.matrix_world = M
        c.objects.link(o)
        objs.append(o)
    return objs


# ---------------------------------------------------------------------------------------------- terrain
def build_terrain(core, parent):
    tc = coll("W2_Terrain", parent)
    b = core.Builder("Terrain", tc)
    b.max_bseg = 1

    def slab(poly, top, depth, color):
        b.extrude(to_b2(poly), depth, color, loc=(0, 0, top - depth / 2))

    # sea
    b.box((300, 300, -2.6), (24000, 24000, 0.4), "LabTealDark", bevel=0)
    # main island: rock skirt, beach, grass
    coast = L.ISLANDS["Main"]["coast"]
    slab(offset_poly(coast, -3.0), -1.0, 9.0, "Basalt")
    slab(coast, -0.3, 2.0, "Shore")
    slab(offset_poly(coast, L.ISLANDS["Main"]["beach"]), 0.0, 1.0, GROUND["Main"])
    # garden lawns (slightly lighter grass)
    for z_ in L.ZONES:
        if z_["kind"] == "garden":
            cx, cz = z_["c"]
            w, d = (z_["d"] + 4, z_["w"] + 4)            # yaw 90/270: depth runs along x
            slab([(cx - w / 2, cz - d / 2), (cx + w / 2, cz - d / 2), (cx + w / 2, cz + d / 2), (cx - w / 2, cz + d / 2)],
                 0.06, 0.5, "MossLight")
    # simulator ring islands
    for zid, part in L.ISLANDS["Sim"]["parts"].items():
        slab(offset_poly(part["coast"], -2.0), -0.8, 10.0, "Basalt")
        slab(part["coast"], -0.3, 2.0, "Shore")
        slab(offset_poly(part["coast"], 5.0), 0.0, 1.0, GROUND.get(part["ground"], "Moss"))
    # wilds: rock base, one wedge per area, crater
    w = L.ISLANDS["Wilds"]
    wc = w["coast"]
    cx, cz = w["centre"]
    slab(offset_poly(wc, -3.0), -0.8, 10.0, "Basalt")
    slab(wc, -0.3, 2.0, "Shore")                      # a beach all round, as on the map

    def bearing(p):
        return math.degrees(math.atan2(p[0] - cx, -(p[1] - cz))) % 360

    def radius_at(a):
        best = min(wc, key=lambda p: abs(((bearing(p) - a + 180) % 360) - 180))
        return math.hypot(best[0] - cx, best[1] - cz)

    for aid, ar in w["areas"].items():
        a0 = ar["a0"]
        a1 = ar["a1"] if ar["a1"] > a0 else ar["a1"] + 360
        pts = [(cx, cz)]
        a = a0
        while a <= a1 + 1e-6:
            r = radius_at(a % 360) - 14.0
            pts.append(L.compass((cx, cz), r, a))
            a += 4.0
        pts.append(L.compass((cx, cz), radius_at(a1 % 360) - 14.0, a1))
        slab(pts, 0.0, 1.0, GROUND.get(ar["ground"], "Moss"))
    b.cyl((cx, -cz, -0.4), w["crater_r"], 0.5, "BasaltDark", segs=48)
    # floors (paved)
    for f in L.FLOORS:
        k = f["kind"]
        top = 0.2 + 0.04 * f.get("layer", 0)      # slab top above the land, as floors.json top_y - 4
        if k == "circle" and f["r"] > 1:
            x, z = f["c"]
            if f.get("half") == "north":
                arc = [L.compass((x, z), f["r"], a) for a in range(-90, 91, 6)]
                arc2 = [L.compass((x, z), f["r"] + 1.2, a) for a in range(-90, 91, 6)]
                slab(arc2, top - 0.06, 0.4, f.get("trim", "SlabDark"))
                slab(arc, top, 0.4, f["material"])
            else:
                b.cyl((x, -z, top - 0.46), f["r"] + 1.2, 0.4, f.get("trim", "SlabDark"), segs=64)
                b.cyl((x, -z, top - 0.4), f["r"], 0.4, f["material"], segs=64)
                if f.get("inlay"):
                    b.torus((x, -z, top + 0.01), f["r"] * 0.42, 0.35, f["inlay"], segs=64, rsegs=4,
                            scale=(1, 1, 0.25))
        elif k == "rect":
            x0, x1, z0, z1 = f["x0"], f["x1"], f["z0"], f["z1"]
            b.box(((x0 + x1) / 2, -(z0 + z1) / 2, top - 0.26), (x1 - x0 + 2.0, z1 - z0 + 2.0, 0.4),
                  f.get("trim", "SlabDark"), bevel=0)
            b.box(((x0 + x1) / 2, -(z0 + z1) / 2, top - 0.2), (x1 - x0, z1 - z0, 0.4), f["material"], bevel=0)
        elif k in ("path", "ring"):
            if k == "path":
                pts = f["pts"]
            else:
                pts = [L.compass(f["c"], f["r"], a) for a in range(int(f["a0"]), int(f["a1"]) + 1, 4)]
            for (xa, za), (xb, zb) in zip(pts, pts[1:]):
                p0, p1 = B(xa, za), B(xb, zb)
                d = p1 - p0
                L_ = d.length
                ang = math.atan2(d.y, d.x)
                mid = (p0 + p1) / 2
                b.box((mid.x, mid.y, top - 0.26), (L_ + 0.4, f["w"] + 2.0, 0.4), f.get("trim", "SlabDark"),
                      rot=Matrix.Rotation(ang, 3, "Z"), bevel=0)
                b.box((mid.x, mid.y, top - 0.2), (L_ + 0.4, f["w"], 0.4), f["material"],
                      rot=Matrix.Rotation(ang, 3, "Z"), bevel=0)
            for (xa, za) in pts[1:-1]:       # joints a hair higher so they never share a plane with the segments
                b.cyl((xa, -za, top - 0.455), f["w"] / 2 + 1.0, 0.4, f.get("trim", "SlabDark"), segs=20)
                b.cyl((xa, -za, top - 0.395), f["w"] / 2, 0.4, f["material"], segs=20)
    b.finalize()


# ---------------------------------------------------------------------------------------------- dressing
def lab_local(lab_p, lx, ly, lz=0.0, rot=0.0):
    """Matrix for something at (lx, ly, lz) in the lab model's own space (front -Y), turned rot deg (CCW)."""
    return place_matrix(lab_p["x"], lab_p["z"], lab_p["yaw"]) @ Matrix.Translation((lx, ly, lz)) @ \
        Matrix.Rotation(math.radians(rot), 4, "Z")


def import_bodies(core, names, parent):
    c = coll("W2_MutantProtos", parent)
    out = {}
    paint = core.get_material("paint")
    for n in names:
        path = os.path.join(REPO, "fbx", "MutantBodies", "Body_%s.fbx" % n)
        if not os.path.exists(path):
            continue
        before = set(bpy.data.objects)
        bpy.ops.import_scene.fbx(filepath=path, axis_forward="-Z", axis_up="Y")
        new = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
        for o in list(bpy.data.objects):
            if o not in before and o.type != "MESH":
                bpy.data.objects.remove(o)
        parts = []
        for o in new:
            for cc in list(o.users_collection):
                cc.objects.unlink(o)
            c.objects.link(o)
            o.data.transform(o.matrix_world)
            o.matrix_world = Matrix.Identity(4)
            for i, slot in enumerate(o.data.materials):
                mname = slot.name if slot else ""
                if "Neon" in mname or "Glass" in mname:
                    continue
                o.data.materials[i] = paint
            parts.append(o.data)
        if parts:
            out[n] = parts
    return out


def top_z(protos, name):
    return max(v.co.z for me, _ in protos.get(name) for v in me.vertices)


def dress(protos, core, parent, mutants):
    dc = coll("W2_Dressing", parent)
    labs = [p for p in L.PLACE if p["model"] == "Home_Lab"]
    rnd = random.Random(42)
    fz = 1.05
    bodies = import_bodies(core, ["Frog", "Slug", "Axolotl", "Crab", "Wolf", "Kitsune", "Golem", "Moonmoth",
                                  "Griffin", "Yeti", "Mantis", "Dragon"], parent) if mutants else {}
    bnames = list(bodies)

    def put_body(n, M, label):
        for me in bodies[n]:
            o = bpy.data.objects.new(label, me)
            o.matrix_world = M
            dc.objects.link(o)

    for i, lab in enumerate(labs):
        tag = lab["id"]
        for k, x in enumerate((-14.0, 0.0)):
            instance(protos, "Home_Splicer", lab_local(lab, x, 6.0, fz + 0.32), dc, "%s_splicer%d" % (tag, k))
        instance(protos, "Home_DexTerminal", lab_local(lab, -L_HW / 2 + 3.2, -3.0, fz + 0.12, 90), dc, tag + "_dex")
        for k in range(3):
            instance(protos, "Home_Incubator", lab_local(lab, L_HW / 2 - 3.4, -7.5 + k * 4.6, fz + 0.18), dc,
                     "%s_inc%d" % (tag, k))
        # garden: lab-local +Y is behind the lab; the garden runs from 39 to 84 behind the plot front, the
        # lab centre is 22 behind it, so the garden is local y 17..62, x -32..32
        items = ["Feed_NectarBox", "Feed_GrowthTrough", "LabDecor_GlowFern", "LabDecor_GiantMushroom",
                 "LabDecor_FlowerPatch", "LabDecor_GooLily", "LabDecor_MutantTree", "LabDecor_LampPost",
                 "LabDecor_CrystalRock", "LabDecor_GooFountain", "Upgrade_IncomeAmplifier", "LabDecor_TreasurePillar"]
        rnd.shuffle(items)
        for k, it in enumerate(items[:5 + (i % 3)]):
            lx = -26 + (k % 4) * 17 + rnd.uniform(-3, 3)
            ly = 22 + (k // 4) * 30 + rnd.uniform(-3, 3)
            instance(protos, it, lab_local(lab, lx, ly, 0.06, rnd.uniform(0, 360)), dc, "%s_g%d" % (tag, k))
        if bnames:
            for k in range(3):
                n = bnames[(i * 3 + k) % len(bnames)]
                lx, ly = rnd.uniform(-22, 22), rnd.uniform(28, 56)
                put_body(n, lab_local(lab, lx, ly, 0.06, rnd.uniform(0, 360)), "%s_mut%d" % (tag, k))
            n = bnames[(i * 5 + 2) % len(bnames)]
            ped = [p for p in L.PLACE if p["id"] == tag + "_pedestal"][0]
            put_body(n, place_matrix(ped["x"], ped["z"], ped["yaw"], top_z(protos, "Home_Pedestal")), tag + "_showmut")
    if bnames:
        for k, p in enumerate([p for p in L.PLACE if p["model"] == "Fame_ShowcasePedestal"]):
            put_body(bnames[(k * 7 + 3) % len(bnames)],
                     place_matrix(p["x"], p["z"], p["yaw"], top_z(protos, "Fame_ShowcasePedestal")), "fame_mut%d" % k)


L_HW = 46.0


# ---------------------------------------------------------------------------------------------- shots
SHOTS = {
    # name: (camera location (layout x, z, up), target (x, z, up), lens mm)
    "main_overview": ((235, 330, 250), (0, 15, 0), 30),
    "main_compare": ((-250, 290, 205), (15, -5, 0), 28),
    "main_hub": ((14, 62, 7), (0, -20, 22), 22),
    "main_market": ((70, 30, 34), (-10, 120, 0), 24),
    "main_labs": ((93, 125, 18), (120, -40, 4), 24),
    "main_gateway": ((-30, -40, 14), (0, -100, 8), 24),
    "sim_overview": ((150, -430, 170), (0, -705, 0), 28),
    "sim_crystal": ((-14, -478, 9), (0, -700, 22), 24),
    "wilds_overview": ((660 + 230, -150 + 300, 230), (660, -150, 0), 28),
    "wilds_crater": ((556, -90, 11), (660, -150, 6), 24),
}


def setup_shot_render(res, samples):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
    sc.cycles.transparent_max_bounces = 8
    sc.render.film_transparent = False
    sc.render.resolution_x = res
    sc.render.resolution_y = int(res * 9 / 16)
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.view_settings.view_transform = "Standard"
    world = sc.world or bpy.data.worlds.new("World")
    sc.world = world
    try:
        world.use_nodes = True
    except Exception:
        pass
    nt = world.node_tree
    bg = nt.nodes.get("Background")
    # simple gradient sky: pale at the horizon, deeper blue overhead
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.5, (0.78, 0.88, 0.96, 1)
    els[1].position, els[1].color = 0.85, (0.26, 0.50, 0.86, 1)
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs[1].default_value = 0.8
    sun = bpy.data.objects.new("W2_Sun", bpy.data.lights.new("W2_Sun", "SUN"))
    sc.collection.objects.link(sun)
    sun.data.energy = 2.6
    sun.data.angle = math.radians(6)
    sun.rotation_euler = (math.radians(50), 0, math.radians(-150))
    cam = bpy.data.objects.new("W2_Cam", bpy.data.cameras.new("W2_Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.clip_end = 6000
    return cam


def shoot(cam, name, out):
    loc, tgt, lens = SHOTS[name]
    cam.location = B(*loc)
    d = B(*tgt) - B(*loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    sc = bpy.context.scene
    sc.render.filepath = os.path.join(out, "Concept_%s.png" % name)
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print("  shot %-16s %.0fs" % (name, time.time() - t))


# ---------------------------------------------------------------------------------------------- main
def main():
    o = args()
    out = os.path.abspath(o["out"])
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    build.fresh_scene()
    core = build.load_modules(MODS)
    paths = core.save_palette_textures(os.path.join(out, "textures"))
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    root = coll("World2")
    protos = Protos(core, root)
    build_terrain(core, root)
    cols = {}
    n = 0
    for p in L.PLACE:
        c = cols.get((p["island"], p["district"]))
        if c is None:
            c = cols[(p["island"], p["district"])] = coll("W2_%s_%s" % (p["island"], p["district"]), root)
        instance(protos, p["model"], place_matrix(p["x"], p["z"], p["yaw"], p["y"]), c, p["id"])
        n += 1
    dress(protos, core, root, o["mutants"])
    protos.hide()
    print("placed %d models (%d kinds) in %.0fs" % (n, len(protos.meshes), time.time() - t0))
    if protos.missing:
        print("MISSING (placeholder boxes):", ", ".join(sorted(protos.missing)))
    if o["render"]:
        cam = setup_shot_render(o["res"], o["samples"])
        for s in (o["shots"] or list(SHOTS)):
            shoot(cam, s, out)
    if o["blend"]:
        for img in bpy.data.images:
            if img.name.startswith("Palette_") and not img.packed_file:
                img.pack()
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(o["blend"]), compress=True)
    print("done in %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
