"""Round-trip check: re-import exported animation FBX files and verify they drive the model's own bones.

  xvfb-run -a blender -b --factory-startup --python _Source/animation/creatures/verify_roundtrip.py -- <anim.fbx> [<anim.fbx> ...]

For each file: import the animation FBX (armature + action) and the matching model FBX, check that every animated bone
exists in the model with the same rest transform, then play the imported action on the MODEL's armature and compare
posed bone positions against the animation armature at several frames.
"""
import bpy, os, sys, json
from mathutils import Vector
ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"


def import_fbx(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    return [o for o in new if o.type == 'ARMATURE'][0], new


def check(anim_path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    us = bpy.context.scene.unit_settings
    us.system = 'NONE'
    us.scale_length = 1.0
    rel = os.path.relpath(anim_path, os.path.join(ROOT, "Animations", "Creatures"))
    cat, asset = os.path.dirname(os.path.dirname(rel)), os.path.basename(os.path.dirname(rel))
    model_path = os.path.join(ROOT, cat, asset, asset + ".fbx")
    B, _ = import_fbx(anim_path)
    act = B.animation_data.action if B.animation_data else None
    A_, objs = import_fbx(model_path)
    res = {"file": rel, "action": act.name if act else None}
    if act is None:
        res["ok"] = False
        res["error"] = "no action"
        return res
    animated = sorted({fc.data_path.split('"')[1] for fc in act.fcurves if fc.data_path.startswith("pose.bones")})
    model_bones = {b.name for b in A_.data.bones}
    missing = [b for b in animated if b not in model_bones]
    rest_err = 0.0
    for b in B.data.bones:
        if b.name in model_bones:
            m1 = B.matrix_world @ b.matrix_local
            m2 = A_.matrix_world @ A_.data.bones[b.name].matrix_local
            rest_err = max(rest_err, max(abs(m1[i][j] - m2[i][j]) for i in range(3) for j in range(4)))
    if A_.animation_data is None:
        A_.animation_data_create()
    A_.animation_data.action = act
    fr = act.frame_range
    scn = bpy.context.scene
    pose_err = 0.0
    moved = 0.0
    for f in [int(fr[0]), int((fr[0] + fr[1]) / 2), int(fr[1])]:
        scn.frame_set(f)
        for pb in B.pose.bones:
            if pb.name not in model_bones:
                continue
            pa = A_.pose.bones[pb.name]
            h1 = B.matrix_world @ pb.head
            h2 = A_.matrix_world @ pa.head
            t1 = B.matrix_world @ pb.tail
            t2 = A_.matrix_world @ pa.tail
            d1 = (t1 - h1).normalized(); d2 = (t2 - h2).normalized()
            pose_err = max(pose_err, (h1 - h2).length, (d1 - d2).length)
            moved = max(moved, (h2 - A_.matrix_world @ A_.data.bones[pb.name].head_local).length)
    res.update({"frames": [fr[0], fr[1]], "fps": scn.render.fps, "animated_bones": len(animated), "model_bones": len(model_bones),
                "missing_in_model": missing, "rest_err": round(rest_err, 6), "pose_err": round(pose_err, 6), "max_bone_travel": round(moved, 3),
                "ok": (not missing) and rest_err < 1e-3 and pose_err < 1e-3})
    return res


argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = []
for p in argv:
    p = p if os.path.isabs(p) else os.path.join(ROOT, p)
    try:
        r = check(p)
    except Exception as e:
        r = {"file": p, "ok": False, "error": repr(e)}
    out.append(r)
    print("[VERIFY]", json.dumps(r))
print("[VERIFY] summary:", sum(1 for r in out if r.get("ok")), "ok of", len(out))
