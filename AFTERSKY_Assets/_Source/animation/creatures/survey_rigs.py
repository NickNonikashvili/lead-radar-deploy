"""Survey every rigged creature/NPC/mission FBX: bone rest data + per-bone mesh extents -> rig_survey.json.
  xvfb-run -a blender -b --factory-startup --python _Source/animation/creatures/survey_rigs.py [-- Name1,Name2]
"""
import bpy, os, sys, json, glob, time, math
from mathutils import Vector
ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "rig_survey.json")


def rig_records():
    recs = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "_Source", "manifest_parts", "*.jsonl"))):
        for line in open(f):
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("rigged") and r["folder"].split("/")[0] in ("Monsters", "NPCs", "Missions"):
                recs[r["folder"]] = r
    return recs


def import_fbx(path, tries=6):
    for i in range(tries):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        us = bpy.context.scene.unit_settings
        us.system = 'NONE'
        us.scale_length = 1.0
        try:
            bpy.ops.import_scene.fbx(filepath=path)
            arms = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE']
            if arms:
                return arms[0]
        except Exception as e:
            print("[SURVEY] import failed, retry", path, e)
        time.sleep(20)
    return None


def survey(arm):
    mw = arm.matrix_world
    bones = {}
    for b in arm.data.bones:
        h = mw @ b.head_local
        m = (mw.to_3x3() @ b.matrix_local.to_3x3()).normalized()
        bones[b.name] = {"parent": b.parent.name if b.parent else None,
                         "head": list(h), "y": list(m.col[1]), "x": list(m.col[0]),
                         "len": b.length, "children": [c.name for c in b.children]}
    # per-bone vertex extents (vertices whose dominant weight is this bone)
    ext = {}
    allmn = Vector((1e9, 1e9, 1e9)); allmx = -allmn
    meshes = []
    for o in bpy.context.scene.objects:
        if o.type != 'MESH':
            continue
        meshes.append(o.name)
        gi = {g.index: g.name for g in o.vertex_groups}
        M = o.matrix_world
        for v in o.data.vertices:
            co = M @ v.co
            for k in range(3):
                allmn[k] = min(allmn[k], co[k]); allmx[k] = max(allmx[k], co[k])
            if not v.groups:
                continue
            g = max(v.groups, key=lambda g: g.weight)
            nm = gi.get(g.group)
            if nm is None or g.weight < 0.5:
                continue
            e = ext.setdefault(nm, {"n": 0, "mn": [1e9] * 3, "mx": [-1e9] * 3, "far": 0.0})
            e["n"] += 1
            for k in range(3):
                e["mn"][k] = min(e["mn"][k], co[k]); e["mx"][k] = max(e["mx"][k], co[k])
            if nm in bones:
                hb = Vector(bones[nm]["head"]); yb = Vector(bones[nm]["y"])
                e["far"] = max(e["far"], (co - hb).dot(yb))
    for nm, e in ext.items():
        if nm in bones:
            bones[nm]["ext"] = e
    return {"bones": bones, "bbox": [list(allmn), list(allmx)], "meshes": meshes}


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    only = set(argv[0].split(",")) if argv else None
    data = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for folder, r in sorted(rig_records().items()):
        name = r["name"]
        if only and name not in only:
            continue
        path = os.path.join(ROOT, folder, name + ".fbx")
        if not os.path.exists(path):
            print("[SURVEY] missing", path)
            continue
        arm = import_fbx(path)
        if not arm:
            print("[SURVEY] FAILED", name)
            continue
        d = survey(arm)
        d.update({"folder": folder, "name": name, "size": r.get("size_studs"), "roblox": r.get("roblox", ""),
                  "notes": r.get("notes", ""), "arm_name": arm.name})
        data[name] = d
        print("[SURVEY] ok", name, len(d["bones"]))
    json.dump(data, open(OUT, "w"), indent=0)
    print("[SURVEY] wrote", len(data))


main()
