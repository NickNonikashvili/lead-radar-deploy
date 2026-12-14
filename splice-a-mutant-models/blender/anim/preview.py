"""
Walk previews: each body walks over a 1-stud checker floor at its natural speed (so sliding feet show),
camera following at 3/4 view.
    python anim/preview.py OUT_DIR [Body,Body,...] [--res 400] [--fps 24] [--secs 0] [--samples 8]
Writes OUT_DIR/<Body>/f_####.png; make the videos with anim/make_videos.py.
"""
import math
import os
import re
import sys

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
from rigbuild import build_rig  # noqa: E402
import walks as W  # noqa: E402


def arg(name, default):
    if name in sys.argv:
        return type(default)(sys.argv[sys.argv.index(name) + 1])
    return default


def checker_floor(size=60):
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
    ck.inputs["Color1"].default_value = (0.62, 0.66, 0.58, 1)
    ck.inputs["Color2"].default_value = (0.47, 0.52, 0.45, 1)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.5, 0.5, 0.5)       # checker squares = 1 stud
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.9
    fl.data.materials.append(m)
    return fl


def build_scene(core, mm, body, coll):
    rig = build_rig(core, mm, body, coll, traits=False)
    plan = W.make_plan(rig)          # reads the primitives: before they are joined
    rig.apply()
    objs = rig.b.finalize()
    empties = {}
    root = bpy.data.objects.new("J_Root", None)
    coll.objects.link(root)
    empties["Root"] = root
    for n, bn in rig.bones.items():
        e = bpy.data.objects.new("J_" + n, None)
        e.empty_display_size = 0.15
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
    for ob in objs:
        m = re.search(r"@(\w+?)(?:__|$)", ob.name)
        bone = m.group(1) if m else "Root"
        e = empties[bone]
        piv = rig.bones[bone].pivot if bone in rig.bones else Vector((0, 0, 0))
        ob.parent = e
        ob.matrix_parent_inverse = Matrix.Translation(piv).inverted()
    return rig, plan, empties, objs


def apply_pose(plan, empties, p, step):
    if step == "constant":
        n = plan.k["keys"]
        p = math.floor(p * n + 1e-6) / n
    for n, (Rc, tc) in W.matrices(plan, p).items():
        e = empties[n]
        Rb = C.C2B @ Rc @ C.B2C
        tb = C.C2B @ tc
        e.location = Vector(e["rest"]) + tb
        e.rotation_quaternion = Rb.to_quaternion()


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {"--res", "--fps", "--secs", "--samples"}
    clean = []
    skip = False
    for a in sys.argv[1:]:
        if skip:
            skip = False
            continue
        if a in flags:
            skip = True
            continue
        if not a.startswith("--"):
            clean.append(a)
    out = clean[0]
    only = clean[1].split(",") if len(clean) > 1 else None
    res, fps, secs, samples = arg("--res", 400), arg("--fps", 24), arg("--secs", 0.0), arg("--samples", 8)
    C.fresh_scene()
    core, mm = C.load_mutants()
    sc = C.setup_cycles(res, res, samples=samples, transparent=False)
    C.add_lights()
    checker_floor()
    for body in (only or C.body_order()):
        coll = bpy.data.collections.new(body)
        bpy.context.scene.collection.children.link(coll)
        rig, plan, empties, objs = build_scene(core, mm, body, coll)
        mn, mx = C.bbox_all(objs)
        span = max((mx - mn).x, (mx - mn).y, (mx - mn).z)
        T = plan.k["T"]
        dur = secs if secs > 0 else T * math.ceil(max(2 * T, 2.4) / T - 1e-6)     # whole cycles: loops cleanly
        nfr = int(round(dur * fps))
        # camera rides with the creature
        look = Vector((0.75, 0.55, -0.36)).normalized()
        ctr = Vector((0, (mn.y + mx.y) / 2, (mn.z + mx.z) / 2 * 0.9))
        cam = C.ortho_cam("Cam", ctr - look * 30, look, (0, 0, 1), span * 1.35)
        cam.parent = empties["Root"]
        sc.camera = cam
        d = os.path.join(out, body)
        os.makedirs(d, exist_ok=True)
        step = plan.k["step"]
        for f in range(nfr):
            t = f / fps
            p = (t / T) % 1.0
            empties["Root"].location = (0, -plan.speed * t, 0)
            apply_pose(plan, empties, p, step)
            bpy.context.view_layer.update()
            sc.render.filepath = os.path.join(d, "f_%04d.png" % f)
            bpy.ops.render.render(write_still=True)
        with open(os.path.join(d, "info.txt"), "w") as fh:
            fh.write("%s family=%s T=%.2f speed=%.2f studs/s frames=%d fps=%d\n" % (
                body, plan.family, T, plan.speed, nfr, fps))
        print("preview", body, "speed %.2f" % plan.speed, flush=True)
        bpy.data.objects.remove(cam, do_unlink=True)
        for ob in list(coll.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.collections.remove(coll)


if __name__ == "__main__":
    main()
