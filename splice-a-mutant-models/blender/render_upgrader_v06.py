"""v0.6 concept shots: two Upgraders on a Glowshroom Grove patch, a mutant in each chamber, some stars lit.

    python render_upgrader_v06.py --out DIR [--res 1600] [--samples 48]
"""
import math
import os
import random
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = os.path.normpath(os.path.join(HERE, ".."))
import build  # noqa: E402


def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    o = dict(out=None, res=1600, samples=48)
    for i, k in enumerate(a):
        if k == "--out":
            o["out"] = a[i + 1]
        elif k == "--res":
            o["res"] = int(a[i + 1])
        elif k == "--samples":
            o["samples"] = int(a[i + 1])
    return o


def build_model(core, name, coll):
    spec = core.MODELS[name]
    b = core.Builder(name, coll)
    spec["fn"](b)
    return b.finalize()


def copy_objs(objs, M, coll, tag):
    out = []
    for o in objs:
        n = o.copy()
        n.data = o.data.copy()
        n.name = "%s_%s" % (tag, o.name)
        coll.objects.link(n)
        n.matrix_world = M @ o.matrix_world
        n.hide_render = False
        n.hide_viewport = False
        out.append(n)
    return out


def dim_mat(name, rgb):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = rgb + (1.0,)
    b.inputs["Roughness"].default_value = 0.5
    return m


def set_lit(objs, prefix, lit):
    """Unlit neon parts look like the game will show them: plain dark plastic."""
    off = dim_mat("Dim_Off", (0.06, 0.06, 0.07))
    for o in objs:
        base = o.name.split("_", 1)[1]
        if base.startswith(prefix) and "__Neon_" in base and not lit:
            o.data.materials.clear()
            o.data.materials.append(off)


def import_body(core, body, coll):
    path = os.path.join(REPO, "fbx", "MutantBodies", "Body_%s.fbx" % body)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path, axis_forward="-Z", axis_up="Y")
    new = [o for o in bpy.data.objects if o not in before]
    paint = core.get_material("paint")
    out = []
    for o in new:
        if o.type != "MESH":
            bpy.data.objects.remove(o)
            continue
        for c in list(o.users_collection):
            c.objects.unlink(o)
        coll.objects.link(o)
        o.data.transform(o.matrix_world)
        o.matrix_world = Matrix.Identity(4)
        for i, slot in enumerate(o.data.materials):
            nm = slot.name if slot else ""
            if "Neon" in nm or "Glass" in nm:
                continue
            o.data.materials[i] = paint
        out.append(o)
    return out


def glowshroom(core, coll, loc, h, cap_r, cap_col, spot_col, seed):
    b = core.Builder("Shroom%d" % seed, coll)
    rnd = random.Random(seed)
    x, y, z = loc
    lean = Vector((rnd.uniform(-0.15, 0.15), rnd.uniform(-0.15, 0.15), 1.0))
    top = Vector((x, y, z)) + lean * h
    b.tube([Vector((x, y, z - 0.2)), Vector((x, y, z)) + lean * h * 0.5, top], [cap_r * 0.28, cap_r * 0.22, cap_r * 0.2],
           "Stalk", sides=10)
    b.lathe([(0.0, -0.05), (cap_r, 0.0), (cap_r * 0.95, cap_r * 0.25), (cap_r * 0.6, cap_r * 0.55),
             (0.0, cap_r * 0.68)], cap_col, loc=top, segs=18)
    b.cyl(top + Vector((0, 0, -0.08)), cap_r * 0.92, 0.08, spot_col, segs=18, cls="neon")
    for k in range(5):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0.3, 0.75) * cap_r
        zz = cap_r * (0.6 - 0.5 * (rr / cap_r) ** 2) * 0.68 / 0.6
        b.sphere(top + Vector((rr * math.cos(a), rr * math.sin(a), max(zz, 0.1))), cap_r * 0.12, spot_col,
                 segs=8, rings=5, cls="neon")
    return b.finalize()


def ground(core, coll):
    b = core.Builder("Ground", coll)
    b.cyl((0, 0, -1.5), 46.0, 1.5, "Moss", segs=48)
    rnd = random.Random(3)
    for k in range(26):       # mossy mounds
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(14, 40)
        b.sphere((r * math.cos(a), r * math.sin(a), -0.2), (rnd.uniform(2, 4.5), rnd.uniform(2, 4.5), rnd.uniform(0.6, 1.4)),
                 rnd.choice(["MossDark", "MossLight", "Moss"]), segs=12, rings=6)
    for k in range(10):       # stones
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(12, 30)
        b.ico((r * math.cos(a), r * math.sin(a), 0.2), rnd.uniform(0.6, 1.4), rnd.choice(["Basalt", "BasaltLight"]),
              subdiv=1)
    # a path between the two machines
    b.cyl((0, -4, 0.0), 9.5, 0.08, "Path", segs=40)
    return b.finalize()


def main():
    o = args()
    out = os.path.abspath(o["out"])
    os.makedirs(out, exist_ok=True)
    build.fresh_scene()
    core = build.load_modules(["v06_upgrader"])
    paths = core.save_palette_textures(os.path.join(out, "_tex"))
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    root = core.ensure_collection("Scene06")
    protos = core.ensure_collection("Protos")
    upg = build_model(core, "Sim_Upgrader", protos)
    beam = build_model(core, "Sim_UpgraderBeam", protos)
    star = build_model(core, "Sim_UpgradeStar", protos)
    for ob in upg + beam + star:
        ob.hide_render = True
        ob.hide_viewport = True

    A = Matrix.Translation((-9.5, 0, 0)) @ Matrix.Rotation(math.radians(12), 4, "Z")
    Bm = Matrix.Translation((9.5, 1.5, 0)) @ Matrix.Rotation(math.radians(-14), 4, "Z")
    ua = copy_objs(upg, A, root, "A")
    ub = copy_objs(upg, Bm, root, "B")
    # machine A: 6 stars lit, Catalyst used (its glow and flow on), the others off
    for i in range(10):
        set_lit(ua, "Star%02d" % (i + 1), i < 6)
        set_lit(ub, "Star%02d" % (i + 1), i < 3)
    for nm, lit_a, lit_b in (("Socket_Catalyst", True, False), ("Socket_RainbowSerum", False, True),
                             ("Socket_Essence", False, True)):
        set_lit(ua, nm, lit_a)
        set_lit(ub, nm, lit_b)
    # B is mid-upgrade: beam up through the chamber and a star popping out
    copy_objs(beam, Bm @ Matrix.Translation((0, 0, 1.95)) @ Matrix.Scale(1.0, 4), root, "Bbeam")
    copy_objs(star, Bm @ Matrix.Translation((1.2, -1.0, 12.6)) @ Matrix.Rotation(math.radians(-20), 4, "Z"), root,
              "Bstar")

    bodies = core.ensure_collection("Bodies", root)
    for body, M in (("Wolf", A @ Matrix.Translation((0, 0, 1.95)) @ Matrix.Rotation(math.radians(-30), 4, "Z")),
                    ("Kitsune", Bm @ Matrix.Translation((0, 0, 1.95)) @ Matrix.Rotation(math.radians(25), 4, "Z"))):
        parts = import_body(core, body, bodies)
        for p in parts:
            p.matrix_world = M
    ground(core, root)
    rnd = random.Random(11)
    k = 0
    for i in range(34):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(13.5, 34)
        x, y = r * math.cos(a), r * math.sin(a)
        if y < -18 and abs(x) < 12:
            continue
        big = rnd.random() < 0.3
        h = rnd.uniform(4.5, 8.5) if big else rnd.uniform(1.4, 3.2)
        cr = h * rnd.uniform(0.38, 0.5)
        col, spot = rnd.choice([("Teal", "NeonMint"), ("Verdigris", "NeonMint"), ("Cap", "NeonCyan"),
                                ("CapLight", "NeonMint")])
        glowshroom(core, root, (x, y, 0.0), h, cr, col, spot, 100 + k)
        k += 1
    # a few small shrooms right round the machines
    for cx, cy in ((-9.5, 0), (9.5, 1.5)):
        for j in range(4):
            a = rnd.uniform(0, 2 * math.pi)
            glowshroom(core, root, (cx + 8.6 * math.cos(a), cy + 8.6 * math.sin(a), 0), 1.6, 0.8, "Teal", "NeonMint",
                       300 + k)
            k += 1

    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = o["samples"]
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 2
    sc.render.resolution_x = o["res"]
    sc.render.resolution_y = int(o["res"] * 9 / 16)
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "Standard"
    world = sc.world or bpy.data.worlds.new("World")
    sc.world = world
    world.use_nodes = True
    nt = world.node_tree
    bg = nt.nodes.get("Background")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.5, (0.30, 0.55, 0.56, 1)
    els[1].position, els[1].color = 0.85, (0.07, 0.17, 0.26, 1)
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs[1].default_value = 0.55
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
    sc.collection.objects.link(sun)
    sun.data.energy = 1.6
    sun.data.angle = math.radians(8)
    sun.data.color = (1.0, 0.86, 0.72)
    sun.rotation_euler = (math.radians(62), 0, math.radians(-140))
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.clip_end = 2000
    shots = {
        "Concept_Upgraders_Wide": ((6.0, -38.0, 17.0), (0.0, 1.0, 4.5), 30),
        "Concept_Upgrader_Close": ((-1.0, -19.0, 11.5), (-9.5, 0.0, 4.6), 34),
    }
    for name, (loc, tgt, lens) in shots.items():
        cam.location = Vector(loc)
        cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens
        sc.render.filepath = os.path.join(out, name + ".png")
        bpy.ops.render.render(write_still=True)
        print("rendered", name)


if __name__ == "__main__":
    main()
