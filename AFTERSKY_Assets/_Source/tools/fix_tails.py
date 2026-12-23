"""blender -b --python fix_tails.py -- <out_dir>
The wolves, the hound, the kitsune and the two horses shipped with the tail floating a little behind the body (visible from the side).
Moves the whole tail island forward until its root ring sits inside the rump, then exports with the pack's FBX settings
and checks that bones, weights, vertex count and UVs came through unchanged."""
import bpy, json, io, contextlib, os, sys, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
A = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = sys.argv[sys.argv.index("--") + 1]
M = {a["name"]: a for a in json.load(open(A + "/manifest.json"))["assets"] if not a["category"].startswith("Const")}
NAMES = ["The_Big_Bad_Wolf", "Ashborn_Alpha", "Great_Grey_Wolf", "Sun_Swallowing_Wolf", "Three_Headed_Hound", "The_Kitsune", "Giants_Stallion", "The_Headless_Horseman"]
HORSES = {"Giants_Stallion", "The_Headless_Horseman"}  # no tail bones: the tail is every loose piece behind the rump

def load(p):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with contextlib.redirect_stdout(io.StringIO()): bpy.ops.import_scene.fbx(filepath=p)
    return [o for o in bpy.data.objects if o.type == "ARMATURE"][0], sorted((o for o in bpy.data.objects if o.type == "MESH"), key=lambda o: o.name)

def islands(o):
    key, idx = {}, []
    for v in o.data.vertices: idx.append(key.setdefault(tuple(round(c, 4) for c in v.co), len(key)))
    p = list(range(len(key)))
    def f(a):
        while p[a] != a: p[a] = p[p[a]]; a = p[a]
        return a
    for q in o.data.polygons:
        for k in q.vertices: p[f(idx[k])] = f(idx[q.vertices[0]])
    r = {}
    for v in o.data.vertices: r.setdefault(f(idx[v.index]), []).append(v.index)
    return list(r.values())

def tail_verts(o):
    g = {v.index for v in o.vertex_groups if v.name.startswith("Tail")}
    out = []
    for isl in islands(o):
        n = sum(1 for i in isl if o.data.vertices[i].groups and max(o.data.vertices[i].groups, key=lambda q: q.weight).group in g)
        if n > .5 * len(isl): out += isl
    return out

def snap(arm, meshes):
    return {"bones": {b.name: [round(x, 3) for r in (arm.matrix_world @ b.matrix_local) for x in r] for b in arm.data.bones},
            "mesh": {o.name: (len(o.data.vertices), len(o.data.polygons), len(o.data.uv_layers),
                              [round(sum(d.uv[k] for l in o.data.uv_layers for d in l.data), 1) for k in (0, 1)],
                              round(sum(g.weight for v in o.data.vertices for g in v.groups), 1)) for o in meshes}}

for n in (sys.argv[sys.argv.index('--') + 2:] or NAMES):
    arm, meshes = load(f'{A}/{M[n]["folder"]}/{n}.fbx')
    before = snap(arm, meshes)
    body = next(o for o in meshes if o.name == n)
    V = [body.matrix_world @ v.co for v in body.data.vertices]
    if n in HORSES:
        rump = max(max(V[i].y for i in isl) for isl in islands(body) if min(V[i].y for i in isl) < 0)
        t = [i for isl in islands(body) if min(V[i].y for i in isl) > rump for i in isl]
        print("  tail pieces behind y", round(rump, 2), "verts", len(t))
    else: t = tail_verts(body)
    s = set(t)
    rest = BVHTree.FromPolygons(V, [tuple(p.vertices) for p in body.data.polygons if not any(k in s for k in p.vertices)])
    ymin, ymax = min(V[i].y for i in t), max(V[i].y for i in t)
    near = sorted(t, key=lambda i: rest.find_nearest(V[i])[3])[:max(6, len(t) // 12)] if n == "The_Kitsune" or n in HORSES else [i for i in t if V[i].y < ymin + .06 * (ymax - ymin)]
    c = sum((V[i] for i in near), Vector()) / len(near)
    r = max((V[i] - c).length for i in near)
    hit, _, _, gap = rest.find_nearest(c)
    d = hit - c
    move = d + d.normalized() * .5 * r if d.length > 1e-4 else Vector()
    for o in meshes:
        inv = o.matrix_world.to_3x3().inverted()
        for i in (t if o is body else [] if n in HORSES else tail_verts(o)): o.data.vertices[i].co += inv @ move
        o.data.update()
    print(f"FIX {n}: gap {gap:.2f}, root radius {r:.2f}, moved {[round(x, 2) for x in move]}, tail verts {len(t)}")
    bpy.ops.object.select_all(action="SELECT")
    dst = f"{OUT}/{n}.fbx"
    with contextlib.redirect_stdout(io.StringIO()):
        bpy.ops.export_scene.fbx(filepath=dst, use_selection=True, object_types={"MESH", "ARMATURE"}, apply_unit_scale=True,
            apply_scale_options="FBX_SCALE_UNITS", axis_forward="-Z", axis_up="Y", bake_space_transform=False, mesh_smooth_type="FACE",
            use_mesh_modifiers=False, use_tspace=True, add_leaf_bones=False, primary_bone_axis="Y", secondary_bone_axis="X",
            use_armature_deform_only=False, armature_nodetype="NULL", bake_anim=False, path_mode="STRIP", embed_textures=False)
    arm, meshes = load(dst)
    after = snap(arm, meshes)
    bd = max(abs(x - y) for b in before["bones"] for x, y in zip(before["bones"][b], after["bones"][b]))
    lo = [min((o.matrix_world @ v.co)[k] for o in meshes for v in o.data.vertices) for k in range(3)]
    hi = [max((o.matrix_world @ v.co)[k] for o in meshes for v in o.data.vertices) for k in range(3)]
    ok = bd < .005 and before["mesh"] == after["mesh"] and before["bones"].keys() == after["bones"].keys()
    print(f"CHECK {n}: {'same rig, weights, UVs' if ok else 'DIFFERENT'} (bone drift {bd:.4f}) size {[round(hi[k] - lo[k], 2) for k in range(3)]} materials {[m.name for o in meshes for m in o.data.materials]}")
    if not ok: print(before["mesh"], after["mesh"])
