"""v0.6 performance LODs for the 64 mutant bodies.

For every body (geometry from fbx/MutantBodies/Body_<X>.fbx, which is the same mesh as the base body of the
rigged kit Walk_Animations/2_Rigged_Kits/Kit_<X>.fbx):

    LOD1_<X>.fbx  every visible part merged into ONE mesh, hidden faces removed, decimated to about 42 % of the
                  body's triangles, colours kept on the shared palette texture (MutantPalette.png)
    LOD2_<X>.fbx  a very cheap silhouette (about 150-215 tris), built a few ways (voxel mass + thin parts,
                  welded thin clusters, flat wing panels, per-piece collapse); the one whose front/side/top outline
                  best matches the body is kept. Flat shaded, one palette colour per face.

    python make_lods_v06.py --out DIR [--only Wolf,Blob] [--no-kits]

Writes DIR/fbx/LOD1_<X>.fbx, DIR/fbx/LOD2_<X>.fbx, DIR/MutantPalette.png, DIR/lod_stats.json/.csv.
"""
import csv
import json
import os
import shutil
import sys
import time

import bpy  # noqa: I001  (bpy first: it makes bmesh importable)
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = os.path.normpath(os.path.join(HERE, ".."))
from sam import core  # noqa: E402

LOD1_RATIO = 0.42          # of the body's triangles
LOD2_TRIS = 170
LOD2_MAX = 200
LOD2_METHOD = os.environ.get("LOD2_METHOD", "best")
SMALL_ISLAND = 60          # islands up to this many tris keep at least 60 % of them
MANIFEST = os.path.join(REPO, "manifest.json")


def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    o = dict(out=None, only=None, kits=True, palettes_only=False, pivots_only=False)
    i = 0
    while i < len(a):
        if a[i] == "--out":
            o["out"] = a[i + 1]; i += 1
        elif a[i] == "--only":
            o["only"] = [x for x in a[i + 1].split(",") if x]; i += 1
        elif a[i] == "--no-kits":
            o["kits"] = False
        elif a[i] == "--palettes-only":
            o["palettes_only"] = True
        elif a[i] == "--pivots-only":
            o["pivots_only"] = True
        i += 1
    return o


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def import_fbx(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path, axis_forward="-Z", axis_up="Y")
    new = [o for o in bpy.data.objects if o not in before]
    meshes = []
    for o in new:
        if o.type == "MESH":
            meshes.append(o)
    return new, meshes


def colour_of(name):
    """Palette colour a neon / glass part should show in the LOD (None = keep its own UVs)."""
    base = name.split(".")[0]
    if "__Neon_" in base:
        c = base.split("__Neon_", 1)[1]
    elif "__Glass_" in base:
        c = base.split("__Glass_", 1)[1].rsplit("_", 1)[0]
    else:
        return None
    return c if c in core.PALETTE_INDEX else "NeonWhite"


def merged_bmesh(meshes):
    """All parts in one bmesh, in world space; neon / glass parts get their palette swatch UVs."""
    bm = bmesh.new()
    for o in meshes:
        me = o.data.copy()
        me.transform(o.matrix_world)
        tmp = bmesh.new()
        tmp.from_mesh(me)
        bmesh.ops.triangulate(tmp, faces=tmp.faces[:])
        uvl = tmp.loops.layers.uv.active or tmp.loops.layers.uv.new("UVMap")
        col = colour_of(o.name)
        if col:
            u, v = core.swatch_uv(col)
            for f in tmp.faces:
                for l in f.loops:
                    l[uvl].uv = (u, v)
        tmp.to_mesh(me)
        tmp.free()
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    for f in bm.faces:
        f.material_index = 0
    return bm


def sphere_dirs(subdiv=2):
    tmp = bmesh.new()
    bmesh.ops.create_icosphere(tmp, subdivisions=subdiv, radius=1.0)
    d = [v.co.normalized() for v in tmp.verts]
    tmp.free()
    return d


def cull_hidden(bm):
    """Remove faces no outside ray can see (buried inside other parts). Keeps a one-face ring round every
    visible face so tiny visible faces the ray grid missed do not leave pinholes."""
    bm.faces.ensure_lookup_table()
    tree = BVHTree.FromBMesh(bm)
    vs = [v.co for v in bm.verts]
    mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    c = (mn + mx) / 2
    R = (mx - mn).length / 2 + 0.05
    step = max(R / 70.0, 0.02)
    n = int(2 * R / step) + 1
    hit = set()
    for d in sphere_dirs(2):
        if d.z < -0.25:          # nobody looks at a mutant from under the ground
            continue
        u = d.orthogonal().normalized()
        w = d.cross(u).normalized()
        o0 = c + d * (R * 2.2)
        for i in range(n):
            x = -R + i * step
            for j in range(n):
                y = -R + j * step
                loc, nrm, idx, dist = tree.ray_cast(o0 + u * x + w * y, -d, R * 4.5)
                if idx is not None:
                    hit.add(idx)
    keep = set(hit)
    for i in hit:
        for e in bm.faces[i].edges:
            for f in e.link_faces:
                keep.add(f.index)
    dead = [f for f in bm.faces if f.index not in keep]
    bmesh.ops.delete(bm, geom=dead, context="FACES")
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context="VERTS")
    return len(dead)


def islands(bm):
    bm.faces.ensure_lookup_table()
    seen = set()
    out = []
    for f in bm.faces:
        if f.index in seen:
            continue
        stack = [f]
        seen.add(f.index)
        comp = []
        while stack:
            g = stack.pop()
            comp.append(g.index)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen:
                        seen.add(h.index)
                        stack.append(h)
        out.append(comp)
    return out


def bm_to_object(bm, name):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def decimate_object(ob, ratio, symmetry=False):
    mod = ob.modifiers.new("Dec", "DECIMATE")
    mod.decimate_type = "COLLAPSE"
    mod.ratio = max(min(ratio, 1.0), 0.0)
    mod.use_collapse_triangulate = True
    if symmetry:
        mod.use_symmetry = True
        mod.symmetry_axis = "X"
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    return me


def lod1(bm_vis, target):
    """Per-island collapse decimation (small islands keep most of their shape) to about `target` tris."""
    comps = islands(bm_vis)
    sizes = [len(c) for c in comps]
    total = sum(sizes)
    if total <= target:
        r = 1.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(30):
            r = (lo + hi) / 2
            got = sum(max(r * s, min(s, 0.6 * s if s <= SMALL_ISLAND else 0)) for s in sizes)
            if got > target:
                hi = r
            else:
                lo = r
        r = lo
    out = bmesh.new()
    bm_vis.faces.ensure_lookup_table()
    for comp, s in zip(comps, sizes):
        sub = bmesh.new()
        # copy the island's faces into its own bmesh
        uv_src = bm_vis.loops.layers.uv.active
        uv_dst = sub.loops.layers.uv.new("UVMap")
        vmap = {}
        for fi in comp:
            f = bm_vis.faces[fi]
            vv = []
            for l in f.loops:
                if l.vert.index not in vmap:
                    vmap[l.vert.index] = sub.verts.new(l.vert.co)
                vv.append(vmap[l.vert.index])
            try:
                nf = sub.faces.new(vv)
            except ValueError:
                continue
            nf.smooth = f.smooth
            for l_src, l_dst in zip(f.loops, nf.loops):
                l_dst[uv_dst].uv = l_src[uv_src].uv
        keep = max(r * s, min(s, 0.6 * s if s <= SMALL_ISLAND else 0))
        ratio = keep / max(s, 1)
        if ratio < 0.999 and s > 8:
            ob = bm_to_object(sub, "isl")
            me = decimate_object(ob, ratio)
            bpy.data.objects.remove(ob)
            sub.free()
            sub = bmesh.new()
            sub.from_mesh(me)
            bpy.data.meshes.remove(me)
        tmp = bpy.data.meshes.new("tmp")
        sub.to_mesh(tmp)
        out.from_mesh(tmp)
        bpy.data.meshes.remove(tmp)
        sub.free()
    bmesh.ops.dissolve_degenerate(out, dist=1e-5, edges=out.edges[:])
    bmesh.ops.triangulate(out, faces=out.faces[:])
    return out


def copy_faces(bm_src, comp, uv_src):
    """A new bmesh holding the faces `comp` (indices) of bm_src, with their UVs."""
    sub = bmesh.new()
    uv_dst = sub.loops.layers.uv.new("UVMap")
    vmap = {}
    for fi in comp:
        f = bm_src.faces[fi]
        vv = []
        for l in f.loops:
            if l.vert.index not in vmap:
                vmap[l.vert.index] = sub.verts.new(l.vert.co)
            vv.append(vmap[l.vert.index])
        try:
            nf = sub.faces.new(vv)
        except ValueError:
            continue
        for l_src, l_dst in zip(f.loops, nf.loops):
            l_dst[uv_dst].uv = l_src[uv_src].uv
    return sub


def paint_by_area(bm_out, bm_ref, uv_out=None):
    """Give every face of bm_out the palette swatch covering most of bm_ref's surface under it."""
    tree = BVHTree.FromBMesh(bm_ref)
    bm_ref.faces.ensure_lookup_table()
    uv_src = bm_ref.loops.layers.uv.active
    uvl = uv_out or bm_out.loops.layers.uv.active or bm_out.loops.layers.uv.new("UVMap")
    area = {}
    for f in bm_out.faces:
        c = f.calc_center_median()
        rad = max((v.co - c).length for v in f.verts) * 0.9 + 1e-4
        votes, seen = {}, set()
        for p in [c] + [c.lerp(v.co, 0.6) for v in f.verts]:
            hits = tree.find_nearest_range(p, rad * 0.6)
            if not hits:
                h = tree.find_nearest(p)
                hits = [h] if h[2] is not None else []
            for loc, nrm, idx, dist in hits:
                if idx in seen:
                    continue
                seen.add(idx)
                sf = bm_ref.faces[idx]
                if idx not in area:
                    area[idx] = sf.calc_area()
                key = tuple(round(x, 4) for x in sf.loops[0][uv_src].uv)
                votes[key] = votes.get(key, 0.0) + area[idx]
        uv = Vector(max(votes.items(), key=lambda kv: kv[1])[0]) if votes else Vector(core.swatch_uv("Grey"))
        for l in f.loops:
            l[uvl].uv = uv


def lod2_islands(bm_vis, dims, target=LOD2_TRIS, cap=LOD2_MAX):
    """Very cheap silhouette: every visible island is collapsed on its own to a share of `target` tris (shared by
    surface area, at least 4 each), so thin legs, wings and fins keep a shape instead of vanishing; specks
    (eyes, teeth, small claws) are dropped first when the budget is short. Flat shaded, one swatch per face."""
    bm_vis.faces.ensure_lookup_table()
    uv_src = bm_vis.loops.layers.uv.active
    comps = islands(bm_vis)
    big = max(dims)
    info = []
    for comp in comps:
        A = sum(bm_vis.faces[i].calc_area() for i in comp)
        pts = [v.co for i in comp for v in bm_vis.faces[i].verts]
        ext = max(max(p[k] for p in pts) - min(p[k] for p in pts) for k in range(3))
        info.append(dict(comp=comp, A=A, ext=ext, s=len(comp)))
    total_A = sum(i["A"] for i in info) or 1.0
    # keep the islands that matter for the silhouette: by area, or long thin ones (legs, antennae, wing struts)
    keep = [i for i in info if i["A"] >= 0.004 * total_A or i["ext"] >= 0.22 * big]
    keep.sort(key=lambda i: -(i["A"] / total_A + 0.5 * i["ext"] / big))

    def alloc(ks):
        w = [i["A"] ** 0.7 for i in ks]
        W = sum(w) or 1.0
        return [min(i["s"], max(4, int(round(target * wi / W)))) for i, wi in zip(ks, w)]

    n = alloc(keep)
    while sum(n) > cap and len(keep) > 1:
        keep = keep[:-1]
        n = alloc(keep)
    out = bmesh.new()
    uvo = out.loops.layers.uv.new("UVMap")
    for isl, ni in zip(keep, n):
        sub = copy_faces(bm_vis, isl["comp"], uv_src)
        ref = sub.copy()
        ratio = ni / max(len(sub.faces), 1)
        if ratio < 0.999:
            ob = bm_to_object(sub, "isl2")
            me = decimate_object(ob, ratio)
            bpy.data.objects.remove(ob)
            sub.free()
            sub = bmesh.new()
            sub.from_mesh(me)
            bpy.data.meshes.remove(me)
        bmesh.ops.triangulate(sub, faces=sub.faces[:])
        if not sub.loops.layers.uv.active:
            sub.loops.layers.uv.new("UVMap")
        paint_by_area(sub, ref)
        ref.free()
        tmp = bpy.data.meshes.new("tmp2")
        sub.to_mesh(tmp)
        out.from_mesh(tmp)
        bpy.data.meshes.remove(tmp)
        sub.free()
    bmesh.ops.dissolve_degenerate(out, dist=1e-5, edges=out.edges[:])
    bmesh.ops.triangulate(out, faces=out.faces[:])
    for f in out.faces:
        f.smooth = False
    return out


def palette_material(path):
    mat = bpy.data.materials.get("MutantPalette")
    if mat:
        return mat
    mat = bpy.data.materials.new("MutantPalette")
    mat.use_nodes = True
    nt = mat.node_tree
    b = nt.nodes.get("Principled BSDF")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(path, check_existing=True)
    tex.interpolation = "Closest"
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.55
    return mat


def write_lod(bm, name, mat, path):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    bpy.context.view_layer.update()  # temp objects were removed: refresh the layer's object list
    core.export_fbx([ob], path)
    me.calc_loop_triangles()
    return ob, len(me.loop_triangles)


def add_pivots(out, stats):
    """Re-import every exported LOD and store where its bounding box sits relative to the kit's pivot.

    Roblox centres a MeshPart on its bounding box, so the LOD needs PivotOffset = CFrame.new(pivot_offset) to put its
    pivot on the kit's pivot (bottom centre of the body, the FBX origin). Export axes (same as every kit FBX):
    Roblox (X, Y, Z) = (-x, z, y) of Blender, so the front (-Y in Blender) is -Z in Roblox."""
    for row in stats:
        for lod in ("lod1", "lod2"):
            reset()
            new, meshes = import_fbx(os.path.join(out, "fbx", "%s_%s.fbx" % (lod.upper(), row["body"])))
            mn, mx = core.bbox(meshes)
            c = (mn + mx) / 2
            rbx_centre = (-c.x, c.z, c.y)
            row["%s_size_rbx" % lod] = [round(v, 3) for v in (mx.x - mn.x, mx.z - mn.z, mx.y - mn.y)]
            row["%s_pivot_offset" % lod] = [round(-v, 3) + 0.0 for v in rbx_centre]


def aura_palettes(out):
    """MutantPalette_<Aura>.png for the LOD meshes: like Palette_<Aura>, but the Neon swatches keep their colour
    (on the full model neon parts are separate Neon parts and never take the aura)."""
    folder = os.path.join(out, "aura_palettes")
    tmp = os.path.join(out, "_tex_aura")
    keep = set(core.AURA_KEEP)
    core.AURA_KEEP.update(n for n, _ in core.PALETTE if n.startswith("Neon"))
    try:
        paths = core.save_palette_textures(tmp)
    finally:
        core.AURA_KEEP.clear()
        core.AURA_KEEP.update(keep)
    os.makedirs(folder, exist_ok=True)
    for aura, p in paths.items():
        if aura != "Normal":
            shutil.copyfile(p, os.path.join(folder, "MutantPalette_%s.png" % aura))
    shutil.rmtree(tmp, ignore_errors=True)


def kit_counts(body):
    """Parts of the rigged kit: base body parts (Body@*, BodySlot_*@*), base tris, and every mesh part."""
    path = os.path.join(REPO, "Walk_Animations", "2_Rigged_Kits", "Kit_%s.fbx" % body)
    if not os.path.exists(path):
        return None
    reset()
    new, meshes = import_fbx(path)
    base = [o for o in meshes if o.name.startswith("Body@") or o.name.startswith("BodySlot_")]
    tris = 0
    for o in base:
        o.data.calc_loop_triangles()
        tris += len(o.data.loop_triangles)
    return dict(kit_parts_total=len(meshes), kit_base_parts=len(base), kit_base_tris=tris)


def main():
    o = args()
    out = os.path.abspath(o["out"])
    os.makedirs(os.path.join(out, "fbx"), exist_ok=True)
    reset()
    paths = core.save_palette_textures(os.path.join(out, "_tex"))
    pal = os.path.join(out, "MutantPalette.png")
    shutil.copyfile(paths["Normal"], pal)
    shutil.rmtree(os.path.join(out, "_tex"), ignore_errors=True)
    aura_palettes(out)
    if o["palettes_only"]:
        return
    if o["pivots_only"]:
        stats = json.load(open(os.path.join(out, "lod_stats.json")))
        add_pivots(out, stats)
        with open(os.path.join(out, "lod_stats.json"), "w") as f:
            json.dump(stats, f, indent=1)
        write_csv(out, stats)
        return
    man = json.load(open(MANIFEST))
    bodies = [e["name"][5:] for e in man if e["category"] == "MutantBodies"]
    kits = {e["name"][4:]: e for e in man if e["category"] == "MutantKits"}
    if o["only"]:
        bodies = [b for b in bodies if b in o["only"]]
    stats = []
    stats_path = os.path.join(out, "lod_stats.json")
    if os.path.exists(stats_path) and o["only"]:
        stats = [s for s in json.load(open(stats_path)) if s["body"] not in bodies]
    for body in bodies:
        t0 = time.time()
        row = dict(body=body)
        if o["kits"]:
            kc = kit_counts(body)
            if kc:
                row.update(kc)
        reset()
        mat = palette_material(pal)
        new, meshes = import_fbx(os.path.join(REPO, "fbx", "MutantBodies", "Body_%s.fbx" % body))
        row["body_parts"] = len(meshes)
        bm = merged_bmesh(meshes)
        for ob in new:
            bpy.data.objects.remove(ob)
        bpy.context.view_layer.update()
        row["body_tris"] = len(bm.faces)
        vs = [v.co for v in bm.verts]
        mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
        mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
        dims = mx - mn
        row["dims"] = [round(x, 2) for x in dims]
        row["hidden_tris_removed"] = cull_hidden(bm)
        row["visible_tris"] = len(bm.faces)
        b1 = lod1(bm, LOD1_RATIO * row["body_tris"])
        ob1, row["lod1_tris"] = write_lod(b1, "LOD1_%s" % body, mat, os.path.join(out, "fbx", "LOD1_%s.fbx" % body))
        b2 = LOD2_METHODS[LOD2_METHOD](bm, dims)
        if LOD2_METHOD == "best":
            row["lod2_method"], row["lod2_silhouette_match"] = LAST_LOD2
        ob2, row["lod2_tris"] = write_lod(b2, "LOD2_%s" % body, mat, os.path.join(out, "fbx", "LOD2_%s.fbx" % body))
        # the LOD must keep the body's size: compare bounding boxes
        for key, ob in (("lod1_dims", ob1), ("lod2_dims", ob2)):
            mn2, mx2 = core.bbox([ob])
            row[key] = [round(x, 2) for x in (mx2 - mn2)]
        b1.free(); b2.free(); bm.free()
        k = kits.get(body)
        if k:
            row["kit_all_options_tris"] = k["tris"]
        row["lod1_pct"] = round(100.0 * row["lod1_tris"] / row["body_tris"], 1)
        stats.append(row)
        print("%-12s body %5d tris (%2d parts)  hidden -%5d  LOD1 %5d (%4.1f%%)  LOD2 %4d %s  %.1fs" % (
            body, row["body_tris"], row["body_parts"], row["hidden_tris_removed"], row["lod1_tris"], row["lod1_pct"],
            row["lod2_tris"], row.get("lod2_method", ""), time.time() - t0), flush=True)
        order = {b: i for i, b in enumerate(e["name"][5:] for e in man if e["category"] == "MutantBodies")}
        stats.sort(key=lambda s: order.get(s["body"], 999))
        with open(stats_path, "w") as f:
            json.dump(stats, f, indent=1)
    add_pivots(out, stats)
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=1)
    write_csv(out, stats)


def write_csv(out, stats):
    cols = ["body", "body_parts", "body_tris", "hidden_tris_removed", "visible_tris", "lod1_tris", "lod1_pct",
            "lod2_tris", "kit_base_parts", "kit_base_tris", "kit_parts_total", "kit_all_options_tris"]
    with open(os.path.join(out, "lod_stats.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols + ["lod1_size_rbx", "lod1_pivot_offset", "lod2_size_rbx", "lod2_pivot_offset"])
        for s in stats:
            w.writerow([s.get(c, "") for c in cols] +
                       [" ".join("%g" % v for v in s.get(k, [])) for k in
                        ("lod1_size_rbx", "lod1_pivot_offset", "lod2_size_rbx", "lod2_pivot_offset")])


def voxel_mass(bm_vis, dims, vox):
    """Voxel remesh of the visible body (closed shell, no interior bubbles or specks)."""
    src = bm_to_object(bm_vis.copy(), "lod2src")
    rm = src.modifiers.new("Rem", "REMESH")
    rm.mode = "VOXEL"
    rm.voxel_size = vox
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(src.evaluated_get(dg))
    bpy.data.objects.remove(src)
    rb = bmesh.new()
    rb.from_mesh(me)
    bpy.data.meshes.remove(me)
    rb.faces.ensure_lookup_table()
    comps = islands(rb)
    total = len(rb.faces)
    big = max(dims)
    dead = []
    for comp in comps:
        if len(comp) >= 0.015 * total:
            continue
        pts = [v.co for i in comp for v in rb.faces[i].verts]
        ext = max(max(p[k] for p in pts) - min(p[k] for p in pts) for k in range(3))
        if ext < 0.15 * big:
            dead.extend(rb.faces[i] for i in comp)
    bmesh.ops.delete(rb, geom=dead, context="FACES")
    return rb


def collapse_bm(bm, ratio, symmetry=False):
    """Collapse-decimate a bmesh (returns a new triangulated bmesh, UVs kept)."""
    if ratio >= 0.999:
        out = bm.copy()
    else:
        ob = bm_to_object(bm, "dec")
        me = decimate_object(ob, ratio, symmetry=symmetry)
        bpy.data.objects.remove(ob)
        out = bmesh.new()
        out.from_mesh(me)
        bpy.data.meshes.remove(me)
    bmesh.ops.triangulate(out, faces=out.faces[:])
    if not out.loops.layers.uv.active:
        out.loops.layers.uv.new("UVMap")
    return out


def append_bm(dst, src):
    tmp = bpy.data.meshes.new("tmp3")
    src.to_mesh(tmp)
    dst.from_mesh(tmp)
    bpy.data.meshes.remove(tmp)


def lod2_hybrid(bm_vis, dims, target=LOD2_TRIS, cap=LOD2_MAX):
    """Very cheap silhouette in two pieces:
    * the body mass: a voxel remesh of the visible body, collapsed with X symmetry;
    * thin islands the remesh loses (legs, antennae, fins, crests): each one is collapsed on its own (a thin
      part needs only a few tris), so they keep their shape and colour instead of vanishing.
    Flat shaded, one palette swatch per face (the colour covering most of the surface under it)."""
    bm_vis.faces.ensure_lookup_table()
    uv_src = bm_vis.loops.layers.uv.active
    big = max(dims)
    vox = max(big / 34.0, 0.06)
    mass = voxel_mass(bm_vis, dims, vox)
    tree = BVHTree.FromBMesh(mass)
    infos = []
    total_A = 0.0
    for comp in islands(bm_vis):
        A = sum(bm_vis.faces[i].calc_area() for i in comp)
        total_A += A
        step = max(1, len(comp) // 40)
        far = n = 0
        for i in comp[::step]:
            loc, nrm, idx, d = tree.find_nearest(bm_vis.faces[i].calc_center_median())
            n += 1
            if idx is None or d > 0.9 * vox:
                far += 1
        pts = [v.co for i in comp for v in bm_vis.faces[i].verts]
        ext = max(max(p[k] for p in pts) - min(p[k] for p in pts) for k in range(3))
        infos.append(dict(comp=comp, A=A, ext=ext, lost=far / max(n, 1)))
    thin = [i for i in infos if i["lost"] > 0.5 and (i["A"] >= 0.002 * total_A or i["ext"] >= 0.12 * big)]
    thin.sort(key=lambda i: -(i["A"] / max(total_A, 1e-9) + 0.4 * i["ext"] / big))
    thin_budget = int(target * 0.45)
    pieces, used = [], 0
    w_all = sum(i["A"] ** 0.7 for i in thin) or 1.0
    for isl in thin:
        sub = copy_faces(bm_vis, isl["comp"], uv_src)
        want = max(4, int(round(thin_budget * isl["A"] ** 0.7 / w_all)))
        dec = collapse_bm(sub, want / max(len(sub.faces), 1))
        if used + len(dec.faces) > thin_budget + 12:
            sub.free()
            dec.free()
            continue
        paint_by_area(dec, sub)
        sub.free()
        used += len(dec.faces)
        pieces.append(dec)
    n_mass = len(mass.faces) * 2
    body = collapse_bm(mass, max(target - used, int(target * 0.5)) / max(n_mass, 1), symmetry=True)
    mass.free()
    paint_by_area(body, bm_vis)
    out = bmesh.new()
    out.loops.layers.uv.new("UVMap")
    append_bm(out, body)
    body.free()
    for pc in pieces:
        append_bm(out, pc)
        pc.free()
    bmesh.ops.dissolve_degenerate(out, dist=1e-5, edges=out.edges[:])
    bmesh.ops.triangulate(out, faces=out.faces[:])
    for f in out.faces:
        f.smooth = False
    return out


def silhouettes(bm, mn, mx, res=128):
    """Filled outlines of a mesh seen from the front (XZ), the side (YZ) and above (XY), as numpy masks."""
    import numpy as np
    from PIL import Image, ImageDraw
    span = max(mx - mn) or 1.0
    out = []
    for a, b in ((0, 2), (1, 2), (0, 1)):
        img = Image.new("L", (res, res), 0)
        d = ImageDraw.Draw(img)
        for f in bm.faces:
            pts = [((v.co[a] - mn[a]) / span * (res - 1), (res - 1) - (v.co[b] - mn[b]) / span * (res - 1))
                   for v in f.verts]
            d.polygon(pts, fill=255)
        out.append(np.asarray(img) > 0)
    return out


def silhouette_match(ref, cand):
    """Mean intersection-over-union of the three outlines (1.0 = same silhouette)."""
    vals = []
    for r, c in zip(ref, cand):
        u = (r | c).sum()
        vals.append(float((r & c).sum()) / u if u else 1.0)
    return sum(vals) / len(vals)


def lod2_best(bm_vis, dims, target=LOD2_TRIS, cap=LOD2_MAX):
    """Build LOD2 a few ways and keep the one whose outline (front, side, top) best matches the visible body."""
    vs = [v.co for v in bm_vis.verts]
    mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    ref = silhouettes(bm_vis, mn, mx)
    best = None
    for name in ("hybrid", "hybrid2", "hulls", "islands"):
        cand = LOD2_METHODS[name](bm_vis, dims, target)
        n = len(cand.faces)
        score = silhouette_match(ref, silhouettes(cand, mn, mx)) - (1.0 if n > cap + 30 else 0.0)
        if best is None or score > best[0] + 0.01:
            if best:
                best[2].free()
            best = (score, name, cand)
        else:
            cand.free()
    LAST_LOD2[:] = [best[1], round(best[0], 3)]
    return best[2]


LAST_LOD2 = ["", 0.0]


def flat_hull(sub, k):
    """A flat cluster (a wing made of cells, a fin, a crest) as a two-sided fan over its outline: k triangles a
    side, each painted with the colour under it. None when the cluster is not flat."""
    import numpy as np
    from mathutils import geometry
    pts = np.array([v.co[:] for v in sub.verts])
    if len(pts) < 4:
        return None
    c = pts.mean(axis=0)
    u, sv, vt = np.linalg.svd(pts - c, full_matrices=False)
    if sv[0] <= 1e-9 or sv[2] / sv[0] > 0.12:
        return None
    ax1, ax2 = Vector(vt[0]), Vector(vt[1])
    cv = Vector(c)
    p2 = [((Vector(p) - cv).dot(ax1), (Vector(p) - cv).dot(ax2)) for p in pts]
    hull = geometry.convex_hull_2d(p2)
    ring = [p2[i] for i in hull]
    if len(ring) > k:
        ring = [ring[int(round(j * len(ring) / k)) % len(ring)] for j in range(k)]
    if len(ring) < 3:
        return None
    out = bmesh.new()
    uvl = out.loops.layers.uv.new("UVMap")
    for side in (0, 1):  # two separate sheets (front and back), so it shows from both sides
        centre = out.verts.new(cv)
        rim = [out.verts.new(cv + ax1 * a + ax2 * b) for a, b in ring]
        for j in range(len(rim)):
            a, b = rim[j], rim[(j + 1) % len(rim)]
            out.faces.new((centre, a, b) if side == 0 else (centre, b, a))
    paint_by_area(out, sub, uvl)
    return out


def lod2_hybrid2(bm_vis, dims, target=LOD2_TRIS, cap=LOD2_MAX, flat_hulls=False):
    """Very cheap silhouette in two pieces:
    * the body mass: a voxel remesh of the visible body, collapsed with X symmetry;
    * thin parts the cheap mass loses (wings, legs, antennae, fins, crests): those faces are welded into
      clusters (a wing made of many cells becomes one surface) and each cluster is collapsed on its own, so
      they keep their outline and main colours instead of vanishing.
    Flat shaded, one palette swatch per face (the colour covering most of the surface under it)."""
    bm_vis.faces.ensure_lookup_table()
    uv_src = bm_vis.loops.layers.uv.active
    big = max(dims)
    vox = max(big / 34.0, 0.06)
    mass = voxel_mass(bm_vis, dims, vox)
    n_mass = len(mass.faces) * 2
    # 1. a first cheap mass, to see which parts it loses
    probe = collapse_bm(mass, (0.6 * target) / max(n_mass, 1), symmetry=True)
    tree = BVHTree.FromBMesh(probe)
    probe.free()
    infos = []
    total_A = 0.0
    for comp in islands(bm_vis):
        A = sum(bm_vis.faces[i].calc_area() for i in comp)
        total_A += A
        step = max(1, len(comp) // 40)
        far = n = 0
        for i in comp[::step]:
            loc, nrm, idx, d = tree.find_nearest(bm_vis.faces[i].calc_center_median())
            n += 1
            if idx is None or d > 1.4 * vox:
                far += 1
        infos.append(dict(comp=comp, A=A, lost=far / max(n, 1)))
    lost_faces = [i for isl in infos if isl["lost"] > 0.5 and isl["A"] >= 0.0008 * total_A for i in isl["comp"]]
    # 2. weld the lost faces into clusters and collapse each one
    pieces, used = [], 0
    if lost_faces:
        thin = copy_faces(bm_vis, lost_faces, uv_src)
        bmesh.ops.remove_doubles(thin, verts=thin.verts[:], dist=vox * 0.35)
        thin.faces.ensure_lookup_table()
        clusters = []
        for comp in islands(thin):
            A = sum(thin.faces[i].calc_area() for i in comp)
            pts = [v.co for i in comp for v in thin.faces[i].verts]
            ext = max(max(p[k] for p in pts) - min(p[k] for p in pts) for k in range(3))
            if A >= 0.003 * total_A or ext >= 0.12 * big:
                clusters.append(dict(comp=comp, A=A, ext=ext))
        clusters.sort(key=lambda c: -(c["A"] / max(total_A, 1e-9) + 0.4 * c["ext"] / big))
        budget = cap - int(0.5 * target)
        w_all = sum(c["A"] ** 0.7 for c in clusters) or 1.0
        for c in clusters:
            sub = copy_faces(thin, c["comp"], thin.loops.layers.uv.active)
            want = max(4, int(round(budget * 0.8 * c["A"] ** 0.7 / w_all)))
            dec = flat_hull(sub, max(5, want // 2)) if flat_hulls else None
            if dec is None:
                dec = collapse_bm(sub, want / max(len(sub.faces), 1))
            if used + len(dec.faces) > budget:
                sub.free()
                dec.free()
                continue
            paint_by_area(dec, sub)
            sub.free()
            used += len(dec.faces)
            pieces.append(dec)
        thin.free()
    # 3. the final mass gets the rest of the budget
    body = collapse_bm(mass, max(target - used, int(target * 0.5)) / max(n_mass, 1), symmetry=True)
    mass.free()
    paint_by_area(body, bm_vis)
    out = bmesh.new()
    out.loops.layers.uv.new("UVMap")
    append_bm(out, body)
    body.free()
    for pc in pieces:
        append_bm(out, pc)
        pc.free()
    bmesh.ops.dissolve_degenerate(out, dist=1e-5, edges=out.edges[:])
    bmesh.ops.triangulate(out, faces=out.faces[:])
    for f in out.faces:
        f.smooth = False
    return out

LOD2_METHODS = {"best": lod2_best, "hybrid": lod2_hybrid, "hybrid2": lod2_hybrid2,
                "hulls": lambda bm, dims, target=LOD2_TRIS: lod2_hybrid2(bm, dims, target, flat_hulls=True),
                "islands": lod2_islands}


if __name__ == "__main__":
    main()
