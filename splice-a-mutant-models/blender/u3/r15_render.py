"""
Render the player-animation preview frames in Blender (Cycles, 1 thread).
    python r15_render.py PLAN OUT_DIR [--res 854x480] [--samples 10] [--from N] [--to N] [--step 1]
    python r15_render.py --dummy-fbx OUT.fbx          (the R15 dummy at rest, parts only, for reference)
PLAN is one of Sword, Pistol, Fire, Lightning, Water, Acid. Frames: OUT_DIR/f_####.png at 30 fps.
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_draw as D  # noqa: E402
import r15_rig as R  # noqa: E402
import r15_timeline as TL  # noqa: E402

CAMS = {"Pistol": ((7.8, 4.5, -3.8), (0, 2.9, -1.3))}
M = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)     # Roblox -> Blender


def to_b(p):
    return Vector(M @ np.asarray(p, float))


def mat_b(Rm, c):
    Rb = M @ Rm @ M.T
    m = Matrix.Identity(4)
    for i in range(3):
        for j in range(3):
            m[i][j] = Rb[i, j]
        m[i][3] = (M @ c)[i]
    return m


def arg(name, default):
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


def srgb(c):
    if isinstance(c, str):
        c = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    return tuple((v / 255.0) ** 2.2 for v in c) + (1.0,)


MATS = {}


def mat_for(col, emit=0.0, rough=0.55):
    key = (tuple(col) if not isinstance(col, str) else col, emit, rough)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new("M%d" % len(MATS))
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(col)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = srgb(col)
        b.inputs["Emission Strength"].default_value = emit
    MATS[key] = m
    return m


def box_obj(name, size, col, bevel=0.05, metal=False):
    sx, sy, sz = size                       # Roblox local size -> Blender local (x, -z, y)
    me = bpy.data.meshes.new(name)
    hx, hy, hz = sx / 2, sz / 2, sy / 2
    v = [(x, y, z) for x in (-hx, hx) for y in (-hy, hy) for z in (-hz, hz)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me.from_pydata(v, [], f)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if bevel:
        md = ob.modifiers.new("bev", "BEVEL")
        md.width = min(bevel, min(size) * 0.3)
        md.segments = 2
    ob.data.materials.append(mat_for(col, rough=0.25 if metal else 0.55))
    return ob


def scene_setup(res, samples, plan=""):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 3
    sc.cycles.diffuse_bounces = 1
    sc.cycles.glossy_bounces = 1
    sc.cycles.transparent_max_bounces = 4
    sc.cycles.use_adaptive_sampling = True
    sc.render.use_persistent_data = True
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
    sc.cycles.denoising_quality = "FAST"
    sc.cycles.denoising_prefilter = "FAST"
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 1
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("W")
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.62, 0.68, 0.78, 1)
    bg.inputs[1].default_value = 0.85
    sc.world = w
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 3.0
    sun.angle = math.radians(8)
    so = bpy.data.objects.new("Sun", sun)
    so.rotation_euler = (math.radians(38), math.radians(-18), math.radians(28))
    sc.collection.objects.link(so)
    # floor: 1-stud checker so sliding feet show
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    fl = bpy.context.active_object
    m = bpy.data.materials.new("Floor")
    m.use_nodes = True
    nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ck = nt.nodes.new("ShaderNodeTexChecker")
    ck.inputs["Scale"].default_value = 1.0
    ck.inputs["Color1"].default_value = srgb((86, 92, 108))
    ck.inputs["Color2"].default_value = srgb((76, 82, 97))
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.5, 0.5, 0.5)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = 0.9
    fl.data.materials.append(m)
    # camera: front-right three-quarter, wide enough for the spin slash
    cam = bpy.data.cameras.new("Cam")
    cam.lens = 28
    co = bpy.data.objects.new("Cam", cam)
    sc.collection.objects.link(co)
    e, l = CAMS.get(plan, ((9.4, 5.3, -8.2), (-0.4, 3.1, -1.7)))
    eye, look = to_b(e), to_b(l)
    d = (look - eye).normalized()
    co.location = eye
    co.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.camera = co
    return sc


def build_rig():
    pose = {}
    body = D.boxes(pose, None)
    objs = []
    for i, (Rm, c, s, col, tag) in enumerate(body):
        # nest the limb boxes slightly so overlapping side faces never sit in the same plane
        k = 0.95 if "Lower" in tag else (0.9 if tag.endswith(("Hand", "Foot")) else 1.0)
        s = np.array([s[0] * k, s[1], s[2] * k])
        objs.append(box_obj("B%02d_%s" % (i, tag), s, col, bevel=0.06 if tag != "Face" else 0.01))
    weapons = {}
    for kind, spec in (("sword", D.SWORD_BOXES), ("pistol", D.PISTOL_BOXES)):
        weapons[kind] = [box_obj("W_%s_%d" % (kind, i), s, col, bevel=0.02, metal=True)
                         for i, (c, s, col) in enumerate(spec)]
    for ob in bpy.context.scene.objects:          # bake the bevels once: faster per-frame sync
        if ob.type == "MESH" and ob.modifiers:
            bpy.context.view_layer.objects.active = ob
            for md in list(ob.modifiers):
                bpy.ops.object.modifier_apply(modifier=md.name)
    # glow: sphere + ring + light
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=24, ring_count=12)
    sph = bpy.context.active_object
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.06, major_segments=48, minor_segments=8)
    ring = bpy.context.active_object
    lt = bpy.data.lights.new("GlowL", "POINT")
    lt.shadow_soft_size = 0.5
    lo = bpy.data.objects.new("GlowL", lt)
    bpy.context.scene.collection.objects.link(lo)
    return objs, weapons, (sph, ring, lo)


GLOW_MATS = {}


def glow_mat(col, strength, alpha=0.7):
    m = GLOW_MATS.get(col)
    if m is None:
        m = bpy.data.materials.new("G" + col)
        m.use_nodes = True
        nt = m.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        em = nt.nodes.new("ShaderNodeEmission")
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        em.inputs["Color"].default_value = srgb(col)
        nt.links.new(tr.outputs[0], mix.inputs[1])
        nt.links.new(em.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], out.inputs[0])
        GLOW_MATS[col] = m
    nt = m.node_tree
    mix = [n for n in nt.nodes if n.type == "MIX_SHADER"][0]
    em = [n for n in nt.nodes if n.type == "EMISSION"][0]
    mix.inputs[0].default_value = alpha
    em.inputs["Strength"].default_value = strength
    return m


def place(objs, weapons, glow, tl, t):
    pose = tl.pose(t)
    body = D.boxes(pose, None)
    for ob, (Rm, c, s, col, tag) in zip(objs, body):
        ob.matrix_world = mat_b(Rm, c)
    wpn = tl.weapon(t)
    W = R.fk(pose)
    Rh, ch = W["RightHand"]
    for kind, obs in weapons.items():
        spec = D.SWORD_BOXES if kind == "sword" else D.PISTOL_BOXES
        gp = R.SWORD_GRIP_POS if kind == "sword" else R.PISTOL_GRIP_POS
        g = ch + Rh @ gp
        for ob, (c, s, col) in zip(obs, spec):
            ob.matrix_world = mat_b(Rh, g + Rh @ np.array(c, float))
            ob.hide_render = kind != wpn
    sph, ring, lo = glow
    gl = tl.glows(t)
    sph.hide_render = ring.hide_render = True
    lo.data.energy = 0
    if gl:
        where, col, size, age = gl[-1]
        p = TL.glow_point(where, pose, wpn)
        k = math.sin(min(1.0, age) * math.pi) ** 0.6
        ob = ring if where == "around" else sph
        ob.hide_render = False
        small = where in ("tip", "muzzle", "rhand", "lhand", "hands")
        if where in ("tip", "muzzle"):
            grow = 0.18 + 0.32 * age
        elif small:
            grow = 0.34 + 0.5 * age
        else:
            grow = 0.45 + 0.75 * age
        r = size * grow * (1.0 if where == "around" else 0.8)
        ob.scale = (r, r, r * (0.35 if where == "around" else 1))
        ob.location = to_b(p)
        ob.data.materials.clear()
        ob.data.materials.append(glow_mat(col, 2.6 * k + 0.4, 0.15 + 0.5 * k))
        lo.location = to_b(p)
        lo.data.color = srgb(col)[:3]
        lo.data.energy = (700 if small else 1300) * k * size


def render_plan(plan, out, res, samples, f0, f1, step):
    scene_setup(res, samples, plan)
    objs, weapons, glow = build_rig()
    tl = TL.Timeline(plan)
    os.makedirs(out, exist_ok=True)
    f1 = min(f1, tl.frames - 1) if f1 >= 0 else tl.frames - 1
    for fr in range(f0, f1 + 1, step):
        path = os.path.join(out, "f_%04d.png" % fr)
        if os.path.exists(path):
            continue
        place(objs, weapons, glow, tl, fr / TL.FPS)
        bpy.context.scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print("frame", plan, fr, "/", tl.frames - 1, flush=True)


def dummy_fbx(path):
    """R15 dummy at rest: one box mesh per part, rigidly skinned to an armature whose bones carry the part
    names and sit on the Motor6D pivots. No animation, no weapons."""
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    W = R.fk({})
    arm = bpy.data.armatures.new("R15Dummy")
    ao = bpy.data.objects.new("R15Dummy", arm)
    bpy.context.scene.collection.objects.link(ao)
    bpy.context.view_layer.objects.active = ao
    bpy.ops.object.mode_set(mode="EDIT")
    pivot = {"HumanoidRootPart": np.array(R.PARTS["HumanoidRootPart"][0], float)}
    parent = {}
    for j, p0, p1, piv in R.JOINTS:
        pivot[p1] = np.array(piv, float)
        parent[p1] = p0
    bones = {}
    for name in R.PARTS:
        b = arm.edit_bones.new(name)
        head = pivot[name]
        centre = np.array(R.PARTS[name][0], float)
        tail = centre if np.linalg.norm(centre - head) > 0.15 else head + np.array([0, 0.4, 0])
        b.head, b.tail = to_b(head), to_b(tail)
        bones[name] = b
    for name, p in parent.items():
        bones[name].parent = bones[p]
        bones[name].use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")
    objs = [ao]
    for name, (Rm, c) in W.items():
        ob = box_obj(name, R.PARTS[name][1], D.part_colour(name), bevel=0)
        ob.matrix_world = mat_b(Rm, c)
        if name == "HumanoidRootPart":
            ob.data.materials[0].diffuse_color = (1, 1, 1, 0.3)
        vg = ob.vertex_groups.new(name=name)
        vg.add(list(range(len(ob.data.vertices))), 1.0, "REPLACE")
        ob.parent = ao
        ob.matrix_parent_inverse = ao.matrix_world.inverted()
        md = ob.modifiers.new("Armature", "ARMATURE")
        md.object = ao
        objs.append(ob)
    bpy.ops.object.select_all(action="DESELECT")
    for ob in objs:
        ob.select_set(True)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={"MESH", "ARMATURE"},
                             use_mesh_modifiers=False, mesh_smooth_type="FACE", axis_forward="-Z", axis_up="Y",
                             apply_unit_scale=True, apply_scale_options="FBX_SCALE_NONE", bake_space_transform=False,
                             add_leaf_bones=False, bake_anim=False, use_armature_deform_only=False,
                             primary_bone_axis="Y", secondary_bone_axis="X")
    print("wrote", path)


def main():
    if "--dummy-fbx" in sys.argv:
        dummy_fbx(sys.argv[sys.argv.index("--dummy-fbx") + 1])
        return
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags_with_values = {arg(n, None) for n in ("--res", "--samples", "--from", "--to", "--step")}
    args = [a for a in args if a not in flags_with_values]
    plan, out = args[0], args[1]
    rx, ry = (int(v) for v in arg("--res", "640x360").split("x"))
    render_plan(plan, out, (rx, ry), int(arg("--samples", "6")), int(arg("--from", "0")), int(arg("--to", "-1")),
                int(arg("--step", "1")))


if __name__ == "__main__":
    main()
