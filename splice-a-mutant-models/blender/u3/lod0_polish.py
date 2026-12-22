"""
Update 3 - LOD0 polish pass for the 64 garden mutant kits.

    python u3/lod0_polish.py OUT_DIR [Body,Body,...|all] [--before-only] [--no-fbx] [--no-render]
                             [--res 320] [--samples 14] [--closeups Body,Body,...]

For every body it builds the same rigged kit as blender/anim/export_walks.py (same bones, same joints, same part
names <Group>@<Bone>[__Neon_..], same Rig_* markers), then
  1. renders BEFORE (base body: Body + BodySlot_* groups, old flat palette),
  2. hand-tunes a few bodies (TUNE: small scales about a bone's own joint; joints never move),
  3. bakes light into the UVs: every vertex gets a light value (ambient occlusion from 14 rays against the body,
     how much it faces up) and a small colour wobble (3D noise), and its UV moves to that spot inside its own
     colour cell of Palette_Gradient.png (lod0_palette.py). Same cell = same base colour, so it still works with
     the old flat palette,
  4. renders AFTER and exports Kit_<Body>_LOD0.fbx (gradient palette embedded).
Writes OUT_DIR/part_counts.json (merged per run file part_counts_<first>.json when run in batches).
"""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(BL, "anim"))
sys.path.insert(0, HERE)

import bpy  # noqa: E402
import bmesh  # noqa: E402
from mathutils import Matrix, Vector, noise  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402

import common as C  # noqa: E402
from rigbuild import build_rig  # noqa: E402
import lod0_palette as P  # noqa: E402

SCR = "/tmp/claude-0/s/617443534539/scratchpad/u3e"
PAL_DIR = os.path.join(SCR, "pal")

# ---- hand tuning: body -> [(bone or bone prefix*, (sx, sy, sz))], scale about the bone's joint in Blender axes
# (x = side, y = front/back, z = up). Small changes only; every group riding on that bone scales with it.
TUNE = {   # the 12 bodies with the thinnest limbs in the before sheet: limbs that vanish at garden distance
    "Wolf": [("thick", "Leg*", 1.16), ("thick", "Shin*", 1.16), ("scale", "Head", (1.06, 1.06, 1.06))],
    "Panther": [("thick", "Leg*", 1.2), ("thick", "Shin*", 1.2), ("scale", "Head", (1.05, 1.05, 1.05))],
    "Shark": [("thick", "Arm*", 1.18), ("thick", "Leg*", 1.14), ("thick", "Shin*", 1.14)],
    "Raptor": [("thick", "Arm*", 1.15), ("thick", "Leg*", 1.15), ("thick", "Shin*", 1.15)],
    "Beetle": [("thick", "Leg*", 1.22), ("thick", "Shin*", 1.22)],
    "Spider": [("thick", "Leg*", 1.2), ("thick", "Shin*", 1.2)],
    "Ant": [("thick", "Leg*", 1.2), ("thick", "Shin*", 1.2)],
    "Demon": [("thick", "Arm*", 1.15), ("thick", "Leg*", 1.15), ("thick", "Shin*", 1.15)],
    "Rat": [("thick", "Arm*", 1.15), ("thick", "Leg*", 1.12), ("thick", "Shin*", 1.12)],
    "Unicorn": [("thick", "Leg*", 1.12), ("thick", "Shin*", 1.12)],
    "Qilin": [("thick", "Leg*", 1.12), ("thick", "Shin*", 1.12)],
    "Mantis": [("thick", "Leg*", 1.2), ("thick", "Shin*", 1.2), ("thick", "Scythe*", 1.1)],
}

# ---- AO settings
N_RAYS = 14
CLOSE_RES = 720
SHADOW_MIN = 0.5      # studs: a paint part smaller than this in every direction casts no shadow


def fib_dirs(n):
    out = []
    ga = math.pi * (3 - math.sqrt(5))
    for i in range(n):
        z = 1 - (i + 0.5) / n                      # hemisphere, cosine-ish spread
        r = math.sqrt(max(0.0, 1 - z * z))
        a = i * ga
        out.append(Vector((r * math.cos(a), r * math.sin(a), z)))
    return out


HEMI = fib_dirs(N_RAYS)


def frame_of(n):
    n = n.normalized()
    a = Vector((1, 0, 0)) if abs(n.x) < 0.9 else Vector((0, 1, 0))
    t = n.cross(a).normalized()
    return t, n.cross(t), n


def is_body_group(g):
    base = g.split("@")[0].split("__")[0]
    return base == "Body" or base.startswith("BodySlot_")


def bone_of(ob):
    g = ob.name
    return g.split("@")[1].split("__")[0] if "@" in g else None


def build_tree(objs):
    bm = bmesh.new()
    for o in objs:
        bm.from_mesh(o.data)
    tree = BVHTree.FromBMesh(bm)
    bm.free()
    return tree


def _bone_axis_end(bn, objs, rig=None):
    """Far end of a bone: its only child's joint (thigh -> knee), else the path point farthest from its joint,
    else its farthest vertex."""
    pv = Vector(bn.pivot)
    kids = [c for c in rig.bones.values() if c.parent == bn.name] if rig else []
    if len(kids) == 1 and (Vector(kids[0].pivot) - pv).length > 0.05:
        return Vector(kids[0].pivot)
    pts = [Vector(p) for pl in (bn.paths or []) for p in pl]
    if pts:
        e = max(pts, key=lambda q: (q - pv).length)
        if (e - pv).length > 0.05:
            return e
    best, e = 0.0, pv + Vector((0, 0, -0.5))
    for o in objs:
        if o.name.startswith("Rig_") or bone_of(o) != bn.name:
            continue
        for v in o.data.vertices:
            d = (v.co - pv).length
            if d > best:
                best, e = d, v.co.copy()
    return e


def apply_tune(body, objs, rig):
    """TUNE ops: ("scale", bone, (sx, sy, sz)) about the bone's joint; ("thick", bone, f) widens a limb around
    the line from its joint to its far end (the joint and the foot stay where they are)."""
    done = []
    for op, pat, val in TUNE.get(body, []):
        for bn in rig.bones.values():
            if not (bn.name == pat or (pat.endswith("*") and bn.name.startswith(pat[:-1]))):
                continue
            pv = Vector(bn.pivot)
            mine = [o for o in objs if not o.name.startswith("Rig_") and bone_of(o) == bn.name]
            if op == "scale":
                M = Matrix.Translation(pv) @ Matrix.Diagonal((*val, 1.0)) @ Matrix.Translation(-pv)
                for o in mine:
                    o.data.transform(M)
                    o.data.update()
            elif op == "thick":
                e = _bone_axis_end(bn, objs, rig)
                d = (e - pv).normalized()
                for o in mine:
                    for v in o.data.vertices:
                        q = v.co - pv
                        a = pv + d * q.dot(d)
                        v.co = a + (v.co - a) * val
                    o.data.update()
            done.append("%s:%s" % (op, bn.name))
    return done


def bake_light_uvs(objs, height):
    """Move every paint loop's UV inside its colour cell by baked light + colour wobble."""
    body = [o for o in objs if not o.name.startswith("Rig_") and is_body_group(o.name)]
    body_tree = build_tree(body)
    reach = max(0.25, 0.22 * height)
    nfreq = 1.7 / max(height, 1.0) * 3.0
    for o in objs:
        if o.name.startswith("Rig_") or o.get("sam_cls") != "paint":
            continue
        me = o.data
        own = None if is_body_group(o.name) else build_tree([o])
        uvl = me.uv_layers.active
        light = [0.0] * len(me.vertices)
        wob = [0.0] * len(me.vertices)
        for v in me.vertices:
            p, n = v.co, v.normal
            if n.length < 0.5:
                light[v.index] = 0.8
                continue
            t1, t2, nn = frame_of(n)
            org = p + nn * 0.012
            open_ = 0.0
            for d in HEMI:
                w = t1 * d.x + t2 * d.y + nn * d.z
                hit = body_tree.ray_cast(org, w, reach)
                if hit[0] is None and own is not None:
                    hit = own.ray_cast(org, w, reach)
                if hit[0] is None:
                    open_ += d.z            # cosine weight
                else:
                    open_ += d.z * min(1.0, hit[3] / reach) * 0.6
            ao = open_ / sum(d.z for d in HEMI)
            up = 0.5 + 0.5 * nn.z
            h = max(0.0, min(1.0, p.z / max(height, 0.01)))
            t = ao ** 1.5 * (0.46 + 0.34 * up + 0.20 * h)
            light[v.index] = max(0.0, min(1.0, t * 1.08))
            wob[v.index] = noise.noise(p * nfreq) * 1.6
        for poly in me.polygons:
            for li in poly.loop_indices:
                vi = me.loops[li].vertex_index
                u, vv = uvl.data[li].uv
                cell = P.cell_of_uv(u, vv)
                uvl.data[li].uv = P.uv_for(cell, light[vi], wob[vi])


def set_palette(path, linear):
    img = bpy.data.images.get(os.path.basename(path)) or bpy.data.images.load(path)
    for m in bpy.data.materials:
        if not m.name.startswith("SAM_Palette") or not m.node_tree:
            continue
        for nd in m.node_tree.nodes:
            if nd.type == "TEX_IMAGE":
                nd.image = img
                nd.interpolation = "Linear" if linear else "Closest"
    return img


def tris(objs):
    n = 0
    for o in objs:
        o.data.calc_loop_triangles()
        n += len(o.data.loop_triangles)
    return n


def count_parts(objs):
    body = [o for o in objs if not o.name.startswith("Rig_") and is_body_group(o.name)]
    neon = [o for o in body if "__Neon_" in o.name]
    glass = [o for o in body if "__Glass_" in o.name]
    bones_neon = {bone_of(o) for o in neon}
    shadow = 0
    for o in body:
        if "__Neon_" in o.name or "__Glass_" in o.name or not o.data.vertices:
            continue
        xs = [v.co for v in o.data.vertices]
        ext = max(max(c[i] for c in xs) - min(c[i] for c in xs) for i in range(3))
        shadow += ext >= SHADOW_MIN
    return dict(parts=len(body), paint=len(body) - len(neon) - len(glass), neon=len(neon), glass=len(glass),
                cast_shadow=shadow,
                neon_if_one_per_bone=len(bones_neon),
                parts_if_neon_merged=len(body) - len(neon) + len(bones_neon),
                tris=tris(body))


def fast_finalize(b):
    """Same result as core.Builder.finalize (same buckets, names, materials, triangulate modifier), but joins
    with bmesh instead of bpy.ops.object.join, which gets very slow with a few hundred objects in the scene."""
    from sam import core
    buckets = {}
    for ob in b.parts:
        key = (ob["sam_group"], ob["sam_cls"],
               ob["sam_color"] if ob["sam_cls"] != "paint" else None,
               round(ob["sam_alpha"], 2) if ob["sam_cls"] == "glass" else None)
        buckets.setdefault(key, []).append(ob)
    result = []
    for (group, cls, color, alpha), obs in buckets.items():
        if cls == "paint":
            nm = group
        elif cls == "neon":
            nm = "%s__Neon_%s" % (group, color)
        else:
            nm = "%s__Glass_%s_%02d" % (group, color, int(round(alpha * 100)))
        bm = bmesh.new()
        for o in obs:
            if o.matrix_world == Matrix.Identity(4):
                bm.from_mesh(o.data)
            else:
                tmp = o.data.copy()
                tmp.transform(o.matrix_world)
                bm.from_mesh(tmp)
                bpy.data.meshes.remove(tmp)
        me = bpy.data.meshes.new(nm)
        bm.to_mesh(me)
        bm.free()
        target = obs[0]
        old = target.data
        target.data = me
        target.matrix_world = Matrix.Identity(4)
        for o in obs[1:]:
            bpy.data.objects.remove(o, do_unlink=True)
        if old.users == 0:
            bpy.data.meshes.remove(old)
        target.name = nm
        me.name = nm
        me.materials.clear()
        me.materials.append(core.get_material(cls, color, alpha if alpha is not None else 1.0))
        for k in ("sam_color", "sam_alpha"):
            if k in target:
                del target[k]
        target["sam_group"] = group
        target["sam_cls"] = cls
        target["sam_model"] = b.name
        mod = target.modifiers.new("Triangulate", "TRIANGULATE")
        mod.quad_method = "BEAUTY"
        result.append(target)
    bake = b.meta.get("bake_scale")
    if bake and bake != 1.0:
        M = Matrix.Scale(bake, 4)
        for ob in result:
            ob.data.transform(M)
            ob.data.update()
        bpy.context.view_layer.update()
    b.objects = result
    b.parts = []
    return result


def render(objs, path, res, view=(0.55, -1.0, 0.42)):
    vis = [o for o in objs if not o.name.startswith("Rig_") and is_body_group(o.name)]
    C_render_objects(vis, path, view, res)


def setup_roblox_light():
    """Roblox-like light for the before/after pictures (Cycles, no GPU here): albedo x (flat ambient + sun with a
    shadow + a shadowless fill), no ambient occlusion and no bounce light - Roblox has neither on meshes - so the
    pictures show what the baked light adds in the game."""
    from sam import core
    sc = bpy.context.scene
    sc.cycles.max_bounces = 0
    sc.cycles.diffuse_bounces = 0
    sc.cycles.glossy_bounces = 0
    w = sc.world
    bg = w.node_tree.nodes.get("Background")
    bg.inputs[1].default_value = 0.0
    sun, fill = core._RIG["sun"], core._RIG["fill"]
    sun.data.energy = 2.6
    sun.data.angle = math.radians(4)
    fill.data.energy = 0.55
    fill.data.use_shadow = False
    for m in bpy.data.materials:
        if not m.name.startswith("SAM_Palette") or not m.node_tree or m.get("u3_amb"):
            continue
        nt = m.node_tree
        tex = next(n for n in nt.nodes if n.type == "TEX_IMAGE")
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
        mul = nt.nodes.new("ShaderNodeMix")
        mul.data_type = "RGBA"
        mul.blend_type = "MULTIPLY"
        mul.inputs[0].default_value = 1.0
        nt.links.new(tex.outputs["Color"], mul.inputs[6])
        mul.inputs[7].default_value = (0.40, 0.42, 0.46, 1.0)
        em = nt.nodes.new("ShaderNodeEmission")
        nt.links.new(mul.outputs[2], em.inputs["Color"])
        add = nt.nodes.new("ShaderNodeAddShader")
        nt.links.new(bsdf.outputs[0], add.inputs[0])
        nt.links.new(em.outputs[0], add.inputs[1])
        nt.links.new(add.outputs[0], out.inputs["Surface"])
        m["u3_amb"] = 1


def C_render_objects(objs, path, view, res):
    from sam import core
    setup_roblox_light()
    core.render_objects(objs, path, view=view, res=res)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = sys.argv[1:]

    def opt(name, default):
        return flags[flags.index(name) + 1] if name in flags else default

    out = args[0]
    only = None if len(args) < 2 or args[1] == "all" else args[1].split(",")
    before_only = "--before-only" in flags
    close_only = "--close-only" in flags
    do_fbx = "--no-fbx" not in flags and not before_only and not close_only
    do_render = "--no-render" not in flags
    res = int(opt("--res", "320"))
    samples = int(opt("--samples", "14"))
    closeups = set(opt("--closeups", "").split(",")) - {""}
    os.makedirs(out, exist_ok=True)
    C.fresh_scene()
    core, mm = C.load_mutants()
    old_pal = core.PALETTE_IMAGE_PATH
    grad_pal = os.path.join(PAL_DIR, "Palette_Gradient.png")
    sc = bpy.context.scene
    core.setup_render(res, samples)
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 1
    rdir = os.path.join(SCR, "renders")
    counts = {}
    bodies = only or C.body_order()
    for body in bodies:
        t0 = time.time()
        coll = bpy.data.collections.new(body)
        sc.collection.children.link(coll)
        rig = build_rig(core, mm, body, coll, traits=True)
        rig.apply()
        rig.add_markers()
        objs = fast_finalize(rig.b)
        bodyobjs = [o for o in objs if not o.name.startswith("Rig_") and is_body_group(o.name)]
        before = count_parts(objs)
        kit_tris_before = tris([o for o in objs if not o.name.startswith("Rig_")])
        if do_render:
            set_palette(old_pal, False)
            bp = os.path.join(rdir, "before", body + ".png")
            if not close_only and (not os.path.exists(bp) or "--rerender" in flags):
                render(objs, bp, res)
            if body in closeups:
                render(objs, os.path.join(rdir, "close_before", body + ".png"), CLOSE_RES)
        if before_only:
            counts[body] = dict(before=before)
        else:
            tuned = apply_tune(body, objs, rig)
            mn, mx = core.bbox(bodyobjs)
            bake_light_uvs(objs, mx.z - mn.z)
            after = count_parts(objs)
            counts[body] = dict(bones=len(rig.bones), base_body=after,
                                kit_tris=tris([o for o in objs if not o.name.startswith("Rig_")]),
                                kit_tris_old=kit_tris_before, tuned=tuned,
                                size_studs=[round(mx.x - mn.x, 2), round(mx.z - mn.z, 2), round(mx.y - mn.y, 2)])
            if do_render:
                set_palette(grad_pal, True)
                if not close_only:
                    render(objs, os.path.join(rdir, "after", body + ".png"), res)
                if body in closeups:
                    render(objs, os.path.join(rdir, "close_after", body + ".png"), CLOSE_RES)
            if do_fbx:
                set_palette(grad_pal, True)
                core.export_fbx(objs, os.path.join(out, "fbx", "Kit_%s_LOD0.fbx" % body))
        print("lod0 %-11s parts=%2d neon=%2d tris=%6d %s %.1fs" % (
            body, before["parts"], before["neon"], before["tris"],
            "tuned=%d" % len(counts[body].get("tuned", [])) if counts[body].get("tuned") else "",
            time.time() - t0), flush=True)
        for ob in list(coll.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.collections.remove(coll)
        for me in list(bpy.data.meshes):
            if me.users == 0:
                bpy.data.meshes.remove(me)
    tag = "before" if before_only else "lod0"
    with open(os.path.join(SCR, "counts_%s_%s.json" % (tag, bodies[0])), "w") as fh:
        json.dump(counts, fh, indent=1)


if __name__ == "__main__":
    main()
