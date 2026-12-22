"""
Render the Update 3 mutant animations.

    python u3/manim_preview.py poses OUT_DIR Body[,Body..] [--res 200] [--anims A,B] [--cols 5]
        OUT_DIR/<Body>/<Anim>_<i>.png      key poses of every animation (for contact sheets and checks)
    python u3/manim_preview.py sheet OUT_DIR Body[,Body..] [--res 180]
        OUT_DIR/<Body>/S_<Anim>.png        one telling pose per animation (body-type contact sheets)
    python u3/manim_preview.py clip OUT_DIR Body [--res 480] [--fps 20] [--anims A,B]
        OUT_DIR/<Body>/clip/f_####.png     every animation in a row (Walk and Run move over a 1-stud checker floor),
        OUT_DIR/<Body>/clip/captions.json  frame ranges per animation (for the captions)
Cycles, one thread, few samples + denoise.
"""
import json
import math
import os
import re
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import manim_core as K  # noqa: E402
import manim_gens as G  # noqa: E402
import common as C  # noqa: E402
from rigbuild import build_rig  # noqa: E402


BLADE_TILT = 35.0          # degrees the Sentinel blade's tip is raised above forward (see ANIMATIONS.md weld)


def arg(name, default):
    if name in sys.argv:
        return type(default)(sys.argv[sys.argv.index(name) + 1])
    return default


def floor(size=80):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, 0))
    fl = bpy.context.active_object
    fl.name = "Floor"
    m = bpy.data.materials.new("Floor")
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ck = nt.nodes.new("ShaderNodeTexChecker")
    ck.inputs["Scale"].default_value = 1.0
    ck.inputs["Color1"].default_value = (0.36, 0.42, 0.40, 1)
    ck.inputs["Color2"].default_value = (0.29, 0.34, 0.33, 1)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.5, 0.5, 0.5)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.9
    fl.data.materials.append(m)
    return fl


def setup(res_x, res_y, samples):
    sc = C.setup_cycles(res_x, res_y, samples=samples, transparent=False)
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 1
    sc.cycles.use_adaptive_sampling = False
    sc.cycles.max_bounces = 2
    sc.render.use_persistent_data = True
    C.add_lights()
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.11, 0.13, 0.17, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 1.4
    floor()
    return sc


def build(core, mm, body, coll):
    rig = build_rig(core, mm, body, coll, traits=False)
    M = K.Mut(rig, rig.ctx)
    rig.apply()
    objs = rig.b.finalize()
    empties = {}
    root = bpy.data.objects.new("J_Root", None)
    coll.objects.link(root)
    empties["Root"] = root
    for n in rig.bones:
        e = bpy.data.objects.new("J_" + n, None)
        coll.objects.link(e)
        empties[n] = e
    for n, bn in rig.bones.items():
        e = empties[n]
        par = rig.bones.get(bn.parent)
        e.parent = empties[bn.parent]
        ppv = par.pivot if par is not None else Vector((0, 0, 0))
        e["rest"] = tuple(bn.pivot - ppv)
        e.location = bn.pivot - ppv
        e.rotation_mode = "QUATERNION"
    if M.body == "Sentinel":
        import manim_prop
        import manim_export as EX
        grip = EX.attach_points(M, rig)["WeaponGrip"]
        g = Vector(grip["rest"])
        gb = Vector((g.x, -g.z, g.y))                   # kit frame -> Blender
        for ob in manim_prop.build(core, coll, marker=False):
            ob.name = ob.name.replace("Prop_Sentinel_Blade", "Blade@" + G.weapon_arm(M))
            ob.location = gb
            ob.rotation_euler = (math.radians(-BLADE_TILT), 0.0, 0.0)    # tip raised, as in the documented weld
            objs.append(ob)
    for img in bpy.data.images:
        if img.source == "FILE" and not img.packed_file:
            img.pack()
    for ob in objs:
        m = re.search(r"@(\w+?)(?:__|$)", ob.name)
        bone = m.group(1) if m else "Root"
        e = empties.get(bone, root)
        piv = rig.bones[bone].pivot if bone in rig.bones else Vector((0, 0, 0))
        ob.parent = e
        ob.matrix_parent_inverse = Matrix.Translation(piv).inverted()
    return M, empties, objs


def apply(empties, res):
    for n, (Rc, tc) in res.items():
        e = empties.get(n)
        if e is None:
            continue
        Rb = C.C2B @ Matrix(Rc) @ C.B2C
        tb = C.C2B @ Vector(tc)
        e.location = Vector(e["rest"]) + tb
        e.rotation_quaternion = Rb.to_quaternion()


def camera(M, objs, root, aspect=1.0, extra_up=0.0, zoom=1.0):
    mn, mx = C.bbox_all(objs)
    span = max((mx - mn).x, (mx - mn).y, (mx - mn).z + extra_up)
    look = Vector((0.72, 0.6, -0.34)).normalized()
    ctr = Vector((0, (mn.y + mx.y) / 2, (mn.z + mx.z + extra_up) / 2 * 0.95))
    cam = C.ortho_cam("Cam", ctr - look * 40, look, (0, 0, 1), span * 1.3 * zoom * max(1.0, aspect))
    cam.parent = root
    bpy.context.scene.camera = cam
    return cam


def pose_times(spec):
    L = spec.length
    if spec.loop:
        return [0.0, 0.25 * L, 0.5 * L, 0.75 * L]
    ts = [0.12 * L, 0.32 * L, 0.55 * L, 0.78 * L, L]
    for mk in spec.markers:
        if mk[0] in ("Hit", "Release", "Land"):
            j = min(range(len(ts) - 1), key=lambda i: abs(ts[i] - mk[1]))
            ts[j] = mk[1]
            break
    return sorted(ts)


def do_poses(core, mm, body, out, res, only):
    sc = bpy.context.scene
    coll = bpy.data.collections.new(body)
    sc.collection.children.link(coll)
    M, empties, objs = build(core, mm, body, coll)
    cam = camera(M, objs, empties["Root"], extra_up=M.hover_h)
    d = os.path.join(out, body)
    os.makedirs(d, exist_ok=True)
    info = []
    for spec in G.specs(M):
        if only and spec.name not in only:
            continue
        for i, t in enumerate(pose_times(spec)):
            apply(empties, K.pose_at(M, spec, t))
            bpy.context.view_layer.update()
            sc.render.filepath = os.path.join(d, "%s_%d.png" % (spec.name, i))
            bpy.ops.render.render(write_still=True)
            info.append((spec.name, i, round(t, 3)))
    with open(os.path.join(d, "poses.json"), "w") as fh:
        json.dump(info, fh)
    bpy.data.objects.remove(cam, do_unlink=True)
    for ob in list(coll.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.collections.remove(coll)
    print("poses", body, len(info), flush=True)


def sheet_time(spec):
    L = spec.length
    first = [m[1] for m in spec.markers if m[0] in ("Hit", "Release", "Land")]
    if spec.name.startswith("Attack") and first:
        return first[0]
    return {"Idle": 0.3 * L, "Fidget": 0.45 * L, "Walk": 0.25 * L, "Run": 0.25 * L, "Fall": 0.5 * L,
            "Jump": 0.5 * L, "Land": first[0] if first else 0.13 * L, "Happy": 0.3 * L, "Hit": 0.3 * L,
            "Death": L, "Dodge": 0.4 * L, "Hover": 0.25 * L, "Fly": 0.25 * L}.get(spec.name, 0.5 * L)


def do_sheet(core, mm, body, out, only):
    sc = bpy.context.scene
    coll = bpy.data.collections.new(body)
    sc.collection.children.link(coll)
    M, empties, objs = build(core, mm, body, coll)
    cam = camera(M, objs, empties["Root"], extra_up=M.hover_h)
    d = os.path.join(out, body)
    os.makedirs(d, exist_ok=True)
    for spec in G.specs(M):
        if only and spec.name not in only:
            continue
        apply(empties, K.pose_at(M, spec, sheet_time(spec)))
        bpy.context.view_layer.update()
        sc.render.filepath = os.path.join(d, "S_%s.png" % spec.name)
        bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam, do_unlink=True)
    for ob in list(coll.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.collections.remove(coll)
    print("sheet", body, flush=True)


def do_clip(core, mm, body, out, fps, only):
    sc = bpy.context.scene
    coll = bpy.data.collections.new(body)
    sc.collection.children.link(coll)
    M, empties, objs = build(core, mm, body, coll)
    cam = camera(M, objs, empties["Root"], aspect=16 / 9, extra_up=M.hover_h)
    d = os.path.join(out, body, "clip")
    os.makedirs(d, exist_ok=True)
    caps = []
    f = 0
    for spec in G.specs(M):
        if only and spec.name not in only:
            continue
        if spec.loop:
            reps = max(1, int(math.ceil(1.2 / spec.length - 1e-6)))
            dur = spec.length * reps
        else:
            dur = spec.length + 0.35                  # hold the last pose a moment
        n = int(round(dur * fps))
        speed = 0.0
        if spec.name == "Walk":
            speed = M.plan.speed
        elif spec.name == "Run":
            speed = M.run.speed
        elif spec.name == "Fly":
            speed = 0.0
        f0 = f
        for i in range(n):
            t = i / fps
            tt = (t % spec.length) if spec.loop else min(t, spec.length)
            empties["Root"].location = (0, -speed * t, 0)
            apply(empties, K.pose_at(M, spec, tt))
            bpy.context.view_layer.update()
            sc.render.filepath = os.path.join(d, "f_%04d.png" % f)
            bpy.ops.render.render(write_still=True)
            f += 1
        empties["Root"].location = (0, 0, 0)
        caps.append(dict(name=spec.name, start=f0, end=f - 1, length=round(spec.length, 3), loop=spec.loop,
                         markers=[list(m[:2]) for m in spec.markers]))
    with open(os.path.join(d, "captions.json"), "w") as fh:
        json.dump(dict(body=body, fps=fps, family=M.fam, bodyType=M.type, attack=M.attack, clips=caps), fh)
    bpy.data.objects.remove(cam, do_unlink=True)
    for ob in list(coll.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.collections.remove(coll)
    print("clip", body, f, "frames", flush=True)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    clean = []
    skip = False
    for a in sys.argv[1:]:
        if skip:
            skip = False
            continue
        if a in ("--res", "--fps", "--samples", "--anims", "--cols"):
            skip = True
            continue
        if not a.startswith("--"):
            clean.append(a)
    mode, out, bodies = clean[0], clean[1], clean[2].split(",")
    only = arg("--anims", "").split(",") if "--anims" in sys.argv else None
    C.fresh_scene()
    core, mm = C.load_mutants()
    # own copy of the palette textures: other jobs rewrite the shared folder while we render
    own = os.path.join(os.path.dirname(os.path.abspath(out)), "_tex_%d" % os.getpid())
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(own)["Normal"]
    if mode in ("poses", "sheet"):
        r = arg("--res", 200)
        setup(r, r, arg("--samples", 6))
        for b in bodies:
            if mode == "poses":
                do_poses(core, mm, b, out, r, only)
            else:
                do_sheet(core, mm, b, out, only)
    else:
        r = arg("--res", 480)
        setup(int(r * 16 / 9) // 2 * 2, r, arg("--samples", 6))
        for b in bodies:
            do_clip(core, mm, b, out, arg("--fps", 20), only)


if __name__ == "__main__":
    main()
