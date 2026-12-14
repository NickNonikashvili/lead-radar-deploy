"""
End-to-end check of the Roblox side, without Studio:
  exported Kit_<Body>.fbx  ->  (re-imported, mapped to Roblox axes the way the 3D Importer does)
  ->  RigSetup.lua (run in Luau against rbxmock.lua)  ->  Walk_<Body> keyframes from MutantWalks.rbxmx played
  through the Motor6Ds  ->  planted feet must not slide.

    python anim/roblox_test/test_chain.py WALK_DIR LUAU_BIN [Body,Body,...]

WALK_DIR is the export (2_Rigged_Kits, 3_Animations) and must also hold 4_Tools/RigSetup.lua.
Variants: 'K' (Blender x, z, -y: the importer's usual mapping), 'yaw180' (the same turned half round),
'mirror' (left and right swapped: RigSetup must refuse it).
"""
import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
MAPS = {
    "K": lambda v: (v.x, v.z, -v.y),
    "yaw180": lambda v: (-v.x, v.z, v.y),
    "mirror": lambda v: (v.x, v.z, v.y),
}
FWD = {"K": (0, 0, 1), "yaw180": (0, 0, -1), "mirror": (0, 0, -1)}


def lua(v):
    if isinstance(v, dict):
        return "{" + ", ".join("[%s] = %s" % (json.dumps(k), lua(x)) for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple)):
        return "{" + ", ".join(lua(x) for x in v) + "}"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(float(v)) if isinstance(v, float) else str(v)
    return json.dumps(v)


def read_walks(path):
    seqs = {}
    root = ET.parse(path).getroot()

    def props(item):
        p = item.find("Properties")
        out = {}
        for c in p:
            out[c.get("name")] = c
        return out

    for kfs in root.iter("Item"):
        if kfs.get("class") != "KeyframeSequence":
            continue
        name = props(kfs)["Name"].text
        kfl = []
        for kf in kfs.findall("Item"):
            t = float(props(kf)["Time"].text)
            poses = {}

            def walk(item, parent):
                pp = props(item)
                nm = pp["Name"].text
                c = pp["CFrame"]
                vals = [float(c.find(k).text) for k in
                        ("X", "Y", "Z", "R00", "R01", "R02", "R10", "R11", "R12", "R20", "R21", "R22")]
                poses[nm] = dict(parent=parent, cf=vals, w=float(pp["Weight"].text))
                for ch in item.findall("Item"):
                    walk(ch, nm)

            for top in kf.findall("Item"):
                walk(top, "")
            kfl.append(dict(t=t, poses=poses))
        seqs[name] = kfl
    return seqs


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    wd, luau = args[0], args[1]
    data = json.load(open(os.path.join(wd, "3_Animations", "walk_data.json")))
    seqs = read_walks(os.path.join(wd, "3_Animations", "MutantWalks.rbxmx"))
    only = args[2].split(",") if len(args) > 2 else list(data)
    rigsetup = open(os.path.join(wd, "4_Tools", "RigSetup.lua")).read()
    mock = open(os.path.join(HERE, "rbxmock.lua")).read()
    check = open(os.path.join(HERE, "check.lua")).read()
    tmp = os.path.join(os.environ.get("TMPDIR", "/tmp"), "walk_chain")
    os.makedirs(tmp, exist_ok=True)
    fails = 0
    for body in only:
        d = data[body]
        for ob in list(bpy.data.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        bpy.ops.import_scene.fbx(filepath=os.path.join(wd, "2_Rigged_Kits", "Kit_%s.fbx" % body),
                                 axis_forward="-Z", axis_up="Y")
        objs = [o for o in bpy.data.objects if o.type == "MESH"]
        world = {o.name: [o.matrix_world @ v.co for v in o.data.vertices] for o in objs}
        legs = [b["name"] for b in d["bones"] if "foot" in b]
        for variant, mp in MAPS.items():
            parts, feet = [], {}
            for name, vs in world.items():
                pts = [Vector(mp(v)) for v in vs]
                mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
                mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
                parts.append(dict(name=name, pos=list((mn + mx) / 2), size=list(mx - mn)))
                bone = name.split("@")[1].split("__")[0].split(".")[0] if "@" in name else None
                if bone in legs and not name.startswith("Rig_"):
                    lo = min(p.y for p in pts)
                    band = [p for p in pts if p.y < lo + 0.02]
                    c = sum(band, Vector()) / len(band)
                    if bone not in feet or c.y < feet[bone][1]:
                        feet[bone] = (list(c), c.y)
            for b in d["bones"]:               # the solver's own foot point, where there is one
                if "foot" in b and b["name"] in legs:
                    kx, ky, kz = b["foot"]
                    feet[b["name"]] = (list(mp(Vector((kx, -kz, ky)))), 0)
            kfs = seqs["Walk_" + body]
            D = dict(body=body, variant=variant, expectFail=(variant == "mirror"), nbones=len(d["bones"]),
                     forward=list(FWD[variant]), speed=d["naturalSpeed"], kfs=kfs,
                     feet=[dict(bone=b, pt=p) for b, (p, _) in sorted(feet.items())])
            build = ["local kit = Instance.new('Model')", "kit.Name = 'Kit_%s'" % body,
                     "kit.Parent = workspace", "for _, p in ipairs(%s) do" % lua(parts),
                     "  local m = Instance.new('MeshPart'); m.Name = p.name",
                     "  m.CFrame = CFrame.new(p.pos[1], p.pos[2], p.pos[3])",
                     "  m.Size = Vector3.new(p.size[1], p.size[2], p.size[3]); m.Anchored = true; m.Parent = kit",
                     "end", "SELECTION = { kit }",
                     "local mw = Instance.new('Folder'); mw.Name = 'MutantWalks'; mw.Parent = game:GetService('ServerStorage')",
                     "local ks = Instance.new('KeyframeSequence'); ks.Name = 'Walk_%s'; ks.Parent = mw" % body]
            src = "\n".join([mock, "DATA = " + lua(D)] + build +
                            ["do", rigsetup, "end", check])
            fn = os.path.join(tmp, "%s_%s.lua" % (body, variant))
            open(fn, "w").write(src)
            r = subprocess.run([luau, fn], capture_output=True, text=True)
            res = [ln for ln in r.stdout.splitlines() if ln.startswith("RESULT")]
            if r.returncode != 0 or not res or "ok=true" not in res[0]:
                fails += 1
                print("FAIL", body, variant, r.stdout[-600:], r.stderr[-600:], flush=True)
            else:
                print(res[0], flush=True)
    print("CHAIN DONE fails=%d" % fails)


if __name__ == "__main__":
    main()
