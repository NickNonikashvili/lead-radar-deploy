"""
AFTERSKY asset kit v2 (near-realistic) — Blender 4.0 helpers for procedural, Roblox-ready PBR models.

Pipeline per asset (export_asset):
  build parts with primitives (color="<material preset>")  ->  auto-bevel hard parts, smooth shading
  ->  join (glow_* parts split into <Name>_Glow meshes, set Neon in Roblox)
  ->  decimate if > 18.5k tris  ->  Smart-UV unwrap  ->  Cycles-bake procedural materials into PBR maps
  ->  FBX (+ embedded maps)  + <Name>_Color/_Normal/_Roughness/_Metalness.png  + EEVEE preview + manifest

Units: 1 Blender unit = 1 Roblox stud (Unit System None, FBX "FBX Units Scale"). Z up while modelling.
Run:   xvfb-run -a blender -b --factory-startup --python your_script.py
Env:   AK_TEX=256 for quick draft bakes, AK_ONLY="Name1,Name2" to rebuild some builders.
"""
import bpy, bmesh, math, os, json, random
from mathutils import Vector, Matrix, Euler
from . import materials as MAT

OUT_ROOT = os.environ.get("AK_OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets")
TRI_LIMIT = 20000          # Roblox per-mesh triangle limit
TRI_TARGET = 18500         # decimate above this
HARD_KINDS = {"metal", "rust", "painted", "patina", "wood", "plastic", "rubber", "enamel", "concrete", "asphalt",
              "stone", "glass", "gem", "bone", "leather", "ice", "ash"}


def define_material(name, kind, hex_color, **params):
    """Register a custom material preset, e.g. define_material("tow_paint", "painted", "b5651d", rust=0.6)."""
    return MAT.define(name, kind, hex_color, **params)


def color_names():
    return sorted(MAT.PRESETS)


def is_glow(name):
    return MAT.is_glow(name)


# ----------------------------------------------------------------------------------------
# Scene
# ----------------------------------------------------------------------------------------
def reset():
    """Start a clean scene. Called automatically by run_batch before every builder."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    us = bpy.context.scene.unit_settings
    us.system = 'NONE'
    us.scale_length = 1.0


def set_color(ob, name):
    ob.data.materials.clear()
    ob.data.materials.append(MAT.material(name))
    ob["ak_color"] = name
    return ob


recolor = set_color


# ----------------------------------------------------------------------------------------
# Primitive builders. Each returns a new mesh object with one material preset.
#   loc = (x,y,z) studs, rot = (x,y,z) DEGREES (XYZ euler); scale is applied before rotation.
#   Hard primitives (box/cyl/slab/lathe/wedge) get an automatic small bevel at export
#   unless bevel=... was given or ob["ak_nobevel"]=True.
# ----------------------------------------------------------------------------------------
def _xf_matrix(loc=(0, 0, 0), rot=(0, 0, 0), scale=None):
    M = Matrix.Translation(Vector(loc)) @ Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    if scale is not None:
        M = M @ Matrix.Diagonal((scale[0], scale[1], scale[2], 1.0))
    return M


def _finish(bm, name, color, loc, rot, scale=None, recalc=True, hard=True):
    bmesh.ops.transform(bm, matrix=_xf_matrix(loc, rot, scale), verts=bm.verts)
    if recalc:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob["ak_hard"] = bool(hard)
    return set_color(ob, color)


def box(size=(1, 1, 1), loc=(0, 0, 0), rot=(0, 0, 0), color="ash", bevel=0.0, name="box", taper=None, segments=2):
    """Box centered on loc. taper=(sx,sy) scales the TOP face (frustum). bevel=width in studs (0 = auto)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    if taper:
        for v in bm.verts:
            if v.co.z > 0:
                v.co.x *= taper[0]
                v.co.y *= taper[1]
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=segments, affect='EDGES', profile=0.5,
                        clamp_overlap=True)
    ob = _finish(bm, name, color, loc, rot)
    if bevel > 0:
        ob["ak_nobevel"] = True
    return ob


def cyl(r=0.5, h=1.0, loc=(0, 0, 0), rot=(0, 0, 0), color="ash", segs=16, r_top=None, caps=True, name="cyl", scale=None):
    """Cylinder along local Z, centered. r_top for taper (0 = cone)."""
    bm = bmesh.new()
    rt = r if r_top is None else r_top
    bmesh.ops.create_cone(bm, cap_ends=caps, cap_tris=False, segments=segs, radius1=r, radius2=max(rt, 0.0), depth=h)
    if rt <= 0:
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    return _finish(bm, name, color, loc, rot, scale)


def cone(r=0.5, h=1.0, **kw):
    return cyl(r=r, h=h, r_top=0.0, **kw)


def sphere(r=0.5, loc=(0, 0, 0), rot=(0, 0, 0), color="ash", segs=16, rings=10, scale=(1, 1, 1), name="sphere"):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=r)
    return _finish(bm, name, color, loc, rot, scale, hard=False)


def ico(r=0.5, loc=(0, 0, 0), rot=(0, 0, 0), color="ash", subdiv=2, scale=(1, 1, 1), name="ico"):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=r)
    return _finish(bm, name, color, loc, rot, scale, hard=False)


def rock(r=1.0, loc=(0, 0, 0), rot=(0, 0, 0), color="stone", seed=0, subdiv=3, jitter=0.18,
         scale=(1, 1, 1), name="rock", flat_bottom=False):
    """Natural rock/boulder: subdivided icosphere with layered noise displacement. Deterministic per seed."""
    from mathutils import noise as mn
    rnd = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=r)
    offs = [Vector((rnd.uniform(-9, 9), rnd.uniform(-9, 9), rnd.uniform(-9, 9))) for _ in range(3)]
    for v in bm.verts:
        d = v.co.normalized()
        f = 1.0 + jitter * (mn.noise(d * 1.2 + offs[0]) + 0.5 * mn.noise(d * 2.7 + offs[1]) + 0.25 * mn.noise(d * 6 + offs[2]))
        v.co = d * r * f
        if flat_bottom and v.co.z < -0.3 * r:
            v.co.z = -0.3 * r
    return _finish(bm, name, color, loc, rot, scale, hard=False)


def torus(R=1.0, r=0.2, loc=(0, 0, 0), rot=(0, 0, 0), color="ash", seg=24, seg2=8, arc=360.0, name="torus", scale=None):
    """Torus in local XY plane. arc < 360 makes an open ring (hooks, horseshoes)."""
    bm = bmesh.new()
    full = arc >= 359.9
    n = seg if full else seg + 1
    rings = []
    for i in range(n):
        a = math.radians(arc) * i / seg
        c = Vector((math.cos(a) * R, math.sin(a) * R, 0))
        radial = Vector((math.cos(a), math.sin(a), 0))
        rings.append([bm.verts.new(c + radial * (math.cos(2 * math.pi * j / seg2) * r)
                                   + Vector((0, 0, math.sin(2 * math.pi * j / seg2) * r))) for j in range(seg2)])
    for i in range(n if full else n - 1):
        a, b = rings[i], rings[(i + 1) % n]
        for j in range(seg2):
            bm.faces.new((a[j], a[(j + 1) % seg2], b[(j + 1) % seg2], b[j]))
    if not full:
        bm.faces.new(list(reversed(rings[0])))
        bm.faces.new(rings[-1])
    return _finish(bm, name, color, loc, rot, scale, hard=False)


def lathe(profile, loc=(0, 0, 0), rot=(0, 0, 0), color="ash", segs=20, name="lathe", scale=None):
    """Revolve a profile [(radius, z), ...] (bottom->top) around local Z. r==0 closes to a point."""
    bm = bmesh.new()
    rings = []
    for (rad, z) in profile:
        if rad <= 1e-6:
            rings.append([bm.verts.new((0, 0, z))])
        else:
            rings.append([bm.verts.new((math.cos(2 * math.pi * k / segs) * rad,
                                        math.sin(2 * math.pi * k / segs) * rad, z)) for k in range(segs)])
    for a, b in zip(rings[:-1], rings[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        if len(a) == 1:
            for k in range(segs):
                bm.faces.new((a[0], b[k], b[(k + 1) % segs]))
        elif len(b) == 1:
            for k in range(segs):
                bm.faces.new((a[k], a[(k + 1) % segs], b[0]))
        else:
            for k in range(segs):
                bm.faces.new((a[k], a[(k + 1) % segs], b[(k + 1) % segs], b[k]))
    if len(rings[0]) > 1:
        bm.faces.new(list(reversed(rings[0])))
    if len(rings[-1]) > 1:
        bm.faces.new(rings[-1])
    return _finish(bm, name, color, loc, rot, scale)


def _frames(points):
    pts = [Vector(p) for p in points]
    tans = []
    for i in range(len(pts)):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == len(pts) - 1:
            t = pts[-1] - pts[-2]
        else:
            t = (pts[i + 1] - pts[i]).normalized() + (pts[i] - pts[i - 1]).normalized()
        if t.length < 1e-9:
            t = Vector((0, 0, 1))
        tans.append(t.normalized())
    up = Vector((0, 0, 1)) if abs(tans[0].z) < 0.9 else Vector((1, 0, 0))
    n = tans[0].cross(up).normalized()
    frames = []
    for i, t in enumerate(tans):
        if i > 0:
            n = n - t * n.dot(t)
            if n.length < 1e-6:
                n = t.orthogonal()
            n.normalize()
        frames.append((pts[i], t, n, t.cross(n).normalized()))
    return frames


def smooth_path(points, subdiv=4):
    """Catmull-Rom resample of a polyline for smooth curves (tube(smooth=N) uses it)."""
    P = [Vector(p) for p in points]
    if len(P) < 3:
        return [tuple(p) for p in P]
    out = []
    for i in range(len(P) - 1):
        p0, p1, p2 = P[max(i - 1, 0)], P[i], P[i + 1]
        p3 = P[min(i + 2, len(P) - 1)]
        for s in range(subdiv):
            t = s / subdiv
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                                    + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)))
    out.append(tuple(P[-1]))
    return out


def tube(points, radius=0.1, color="ash", segs=10, caps=True, name="tube", loc=(0, 0, 0), rot=(0, 0, 0), flat=1.0,
         smooth=0):
    """Sweep a circle along a polyline. radius: float or list per point (tapering). flat<1 squashes the
    section (ribbons, limbs). smooth=N resamples the path with N subdivisions per segment."""
    rads = list(radius) if isinstance(radius, (list, tuple)) else [radius] * len(points)
    if smooth and len(points) >= 3:
        pts = smooth_path(points, smooth)
        rr = []
        for i in range(len(points) - 1):
            for s in range(smooth):
                t = s / smooth
                rr.append(rads[i] * (1 - t) + rads[i + 1] * t)
        rr.append(rads[-1])
        points, rads = pts, rr
    bm = bmesh.new()
    rings = []
    for (p, t, n, b), r in zip(_frames(points), rads):
        if r <= 1e-6:
            rings.append([bm.verts.new(p)])
            continue
        rings.append([bm.verts.new(p + n * (math.cos(2 * math.pi * k / segs) * r)
                                   + b * (math.sin(2 * math.pi * k / segs) * r * flat)) for k in range(segs)])
    for a, c in zip(rings[:-1], rings[1:]):
        if len(a) == 1 and len(c) == 1:
            continue
        if len(a) == 1:
            for k in range(segs):
                bm.faces.new((a[0], c[(k + 1) % segs], c[k]))
        elif len(c) == 1:
            for k in range(segs):
                bm.faces.new((a[k], a[(k + 1) % segs], c[0]))
        else:
            for k in range(segs):
                bm.faces.new((a[k], a[(k + 1) % segs], c[(k + 1) % segs], c[k]))
    if caps:
        if len(rings[0]) > 1:
            bm.faces.new(list(reversed(rings[0])))
        if len(rings[-1]) > 1:
            bm.faces.new(rings[-1])
    return _finish(bm, name, color, loc, rot, hard=False)


def slab(outline, thickness=0.1, loc=(0, 0, 0), rot=(0, 0, 0), color="ash", name="slab", scale=None):
    """Extrude a 2D polygon [(x,y),...] (local XY) by thickness along Z (centered). Concave is OK."""
    bm = bmesh.new()
    h = thickness / 2
    top = [bm.verts.new((x, y, h)) for x, y in outline]
    bot = [bm.verts.new((x, y, -h)) for x, y in outline]
    n = len(outline)
    bm.faces.new(top)
    bm.faces.new(list(reversed(bot)))
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((bot[i], bot[j], top[j], top[i]))
    return _finish(bm, name, color, loc, rot, scale)


def blade(outline, thickness=0.12, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", spine=0.0, flat=0.35,
          name="blade", scale=None):
    """Sharpened blade. outline [(x,y),...] in local XY (x = along blade, y = width) is the cutting edge
    (z=0); an inner flat pulled toward the spine line y=spine (float or f(x)) sits at z=+-thickness/2."""
    sp = spine if callable(spine) else (lambda x, s=spine: s)
    bm = bmesh.new()
    h = thickness / 2
    outer = [bm.verts.new((x, y, 0)) for x, y in outline]
    top, bot = [], []
    for x, y in outline:
        s = sp(x)
        yi = s + (y - s) * flat
        top.append(bm.verts.new((x, yi, h)))
        bot.append(bm.verts.new((x, yi, -h)))
    n = len(outline)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((outer[i], outer[j], top[j], top[i]))
        bm.faces.new((outer[j], outer[i], bot[i], bot[j]))
    bm.faces.new(top)
    bm.faces.new(list(reversed(bot)))
    ob = _finish(bm, name, color, loc, rot, scale)
    ob["ak_nobevel"] = True
    return ob


def sheet(width=2.0, height=3.0, nx=12, ny=16, shape=None, thickness=0.06, loc=(0, 0, 0), rot=(0, 0, 0),
          color="cloth_grey", name="sheet"):
    """Cloth-like panel hanging DOWN from its top edge: x in [-w/2,w/2], z in [0,-height], y=0.
    shape(u, v) -> (dx, dy, dz) offsets, u in [0,1] across, v in [0,1] top->bottom. Solidified."""
    bm = bmesh.new()
    grid = []
    for j in range(ny + 1):
        v = j / ny
        row = []
        for i in range(nx + 1):
            u = i / nx
            x, y, z = (u - 0.5) * width, 0.0, -v * height
            if shape:
                dx, dy, dz = shape(u, v)
                x, y, z = x + dx, y + dy, z + dz
            row.append(bm.verts.new((x, y, z)))
        grid.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
    ob = _finish(bm, name, color, loc, rot, hard=False)
    if thickness > 0:
        # Solidify modifier (bmesh.ops.solidify left the shell un-offset -> z-fighting / exploding verts)
        m = ob.modifiers.new("Solid", 'SOLIDIFY')
        m.thickness = thickness
        m.offset = 0.0
        m.use_even_offset = True
        apply_modifiers(ob)
    return ob


def wedge(size=(1, 1, 1), loc=(0, 0, 0), rot=(0, 0, 0), color="ash", name="wedge"):
    """Ramp: right-triangle prism; slope rises toward +Y, full height at y=+size.y/2."""
    sx, sy, sz = [s / 2 for s in size]
    bm = bmesh.new()
    a = bm.verts.new((-sx, -sy, -sz)); b = bm.verts.new((sx, -sy, -sz))
    c = bm.verts.new((sx, sy, -sz)); d = bm.verts.new((-sx, sy, -sz))
    e = bm.verts.new((-sx, sy, sz)); f = bm.verts.new((sx, sy, sz))
    bm.faces.new((a, d, c, b)); bm.faces.new((d, e, f, c)); bm.faces.new((a, b, f, e))
    bm.faces.new((a, e, d)); bm.faces.new((b, c, f))
    return _finish(bm, name, color, loc, rot)


def skin_body(nodes, edges, radii, color="skin_pale", subdiv=2, name="body", lumpy=0.0, seed=0):
    """ORGANIC bodies (creatures, roots, tentacles, statues): a smooth skinned surface over a skeleton
    graph. nodes [(x,y,z)], edges [(i,j)], radii [r] or [(rx, ry)] per node (studs). Node 0 is the root.
    subdiv 2 = smooth. lumpy = organic surface noise in studs (e.g. 0.04)."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(n) for n in nodes], [tuple(e) for e in edges], [])
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    sk = ob.modifiers.new("Skin", 'SKIN')
    sk.use_smooth_shade = True
    sk.branch_smoothing = 0.5
    for i, r in enumerate(radii):
        rx, ry = (r, r) if isinstance(r, (int, float)) else r
        me.skin_vertices[0].data[i].radius = (rx, ry)
    me.skin_vertices[0].data[0].use_root = True
    if subdiv:
        ss = ob.modifiers.new("Sub", 'SUBSURF')
        ss.levels = subdiv
        ss.render_levels = subdiv
    apply_modifiers(ob)
    if lumpy > 0:
        add_noise(ob, lumpy, seed=seed)
    ob["ak_hard"] = False
    return set_color(ob, color)


def add_noise(ob, amount=0.05, scale=1.5, seed=0):
    """Displace vertices along their normals with smooth 3D noise (amount in studs)."""
    from mathutils import noise as mn
    off = Vector((seed * 1.7, seed * 3.1, seed * 0.7))
    me = ob.data
    me.update()
    for v in me.vertices:
        p = v.co * scale + off
        v.co += v.normal * (mn.noise(p) + 0.5 * mn.noise(p * 2.3)) * amount
    me.update()
    return ob


def smooth(ob, levels=1):
    """Subdivision-smooth an object (on ico/box/tube bases for organic or rounded shapes)."""
    ss = ob.modifiers.new("Sub", 'SUBSURF')
    ss.levels = levels
    ss.render_levels = levels
    apply_modifiers(ob)
    ob["ak_hard"] = False
    return ob


def _bake_xf(ob, loc, rot, scale=None):
    ob.data.transform(_xf_matrix(loc, rot, scale))
    ob.data.update()
    return ob


# ----------------------------------------------------------------------------------------
# Object helpers
# ----------------------------------------------------------------------------------------
def move(ob, loc=(0, 0, 0), rot=(0, 0, 0), scale=None):
    """Bake an extra transform into the mesh (scale, then rotate about the world origin, then translate)."""
    return _bake_xf(ob, loc, rot, scale)


def dup(ob, loc=(0, 0, 0), rot=(0, 0, 0), scale=None, color=None, name=None):
    me = ob.data.copy()
    o2 = bpy.data.objects.new(name or ob.name + "_d", me)
    bpy.context.scene.collection.objects.link(o2)
    for k in ("ak_color", "ak_hard", "ak_nobevel"):
        if k in ob.keys():
            o2[k] = ob[k]
    if color:
        set_color(o2, color)
    return _bake_xf(o2, loc, rot, scale)


def mirror(ob, axis="X", name=None):
    """Mirrored copy across the world axis plane through the origin."""
    s = {"X": (-1, 1, 1), "Y": (1, -1, 1), "Z": (1, 1, -1)}[axis]
    o2 = dup(ob, scale=s, name=name or ob.name + "_m")
    bm = bmesh.new()
    bm.from_mesh(o2.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(o2.data)
    bm.free()
    return o2


def jitter_verts(ob, amount=0.05, seed=0):
    rnd = random.Random(seed)
    for v in ob.data.vertices:
        v.co += Vector((rnd.uniform(-amount, amount), rnd.uniform(-amount, amount), rnd.uniform(-amount, amount)))
    return ob


def bend(ob, axis_len="Z", bend_axis="X", angle_deg=30.0):
    """Bend a mesh along its length axis (curved blades, horns, leaning towers). Needs enough segments."""
    li, bi = "XYZ".index(axis_len), "XYZ".index(bend_axis)
    coords = [v.co[li] for v in ob.data.vertices]
    lo, hi = min(coords), max(coords)
    L = max(hi - lo, 1e-6)
    ang = math.radians(angle_deg)
    if abs(ang) < 1e-6:
        return ob
    R = L / ang
    for v in ob.data.vertices:
        a = ang * (v.co[li] - lo) / L
        rr = R - v.co[bi]
        v.co[li] = lo + math.sin(a) * rr
        v.co[bi] = R - math.cos(a) * rr
    ob.data.update()
    return ob


def taper(ob, axis="Z", start=1.0, end=0.3, axes="XY"):
    li = "XYZ".index(axis)
    coords = [v.co[li] for v in ob.data.vertices]
    lo, hi = min(coords), max(coords)
    L = max(hi - lo, 1e-6)
    idx = ["XYZ".index(a) for a in axes]
    for v in ob.data.vertices:
        s = start + (end - start) * (v.co[li] - lo) / L
        for k in idx:
            v.co[k] *= s
    ob.data.update()
    return ob


def subdivide(ob, cuts=4):
    """Add geometry (needed before bend()/taper()/add_noise() on simple boxes)."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    bm.to_mesh(ob.data)
    bm.free()
    return ob


def apply_modifiers(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(ev)
    old = ob.data
    ob.modifiers.clear()
    ob.data = me
    if old.users == 0:
        bpy.data.meshes.remove(old)
    return ob


def bake_world(ob):
    ob.data.transform(ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    return ob


def delete(ob):
    me = ob.data
    bpy.data.objects.remove(ob, do_unlink=True)
    if me and me.users == 0:
        bpy.data.meshes.remove(me)


def join(objs, name):
    objs = [o for o in objs if o is not None]
    if not objs:
        return None
    for o in objs:
        bake_world(o)
    if len(objs) > 1:
        with bpy.context.temp_override(active_object=objs[0], object=objs[0],
                                       selected_objects=objs, selected_editable_objects=objs):
            bpy.ops.object.join()
    ob = objs[0]
    ob.name = name
    ob.data.name = name
    return ob


def bounds(objs):
    mn = Vector((1e9, 1e9, 1e9))
    mx = Vector((-1e9, -1e9, -1e9))
    for o in objs:
        for v in o.data.vertices:
            p = o.matrix_world @ v.co
            for k in range(3):
                mn[k] = min(mn[k], p[k])
                mx[k] = max(mx[k], p[k])
    return mn, mx


def safe_name(s):
    """GDD item name -> Roblox/file-safe asset name. "Clerk's Letter Opener" -> "Clerks_Letter_Opener"."""
    import re
    s = s.replace("'", "").replace("’", "").replace("???", "Unknown")
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")


# ----------------------------------------------------------------------------------------
# Geometry finishing
# ----------------------------------------------------------------------------------------
def _obj_colors(ob):
    return [(m.get("ak_color") if m else "ash") or "ash" for m in ob.data.materials]


def _auto_bevel(ob):
    if not ob.get("ak_hard") or ob.get("ak_nobevel"):
        return
    dims = sorted(ob.dimensions)
    if dims[0] <= 1e-4:
        return
    cols = _obj_colors(ob)
    if cols and MAT.PRESETS[cols[0]][0] not in HARD_KINDS:
        return
    w = min(0.12 * dims[0], 0.012 + 0.006 * dims[2], 0.12)
    if w < 0.004:
        return
    m = ob.modifiers.new("AutoBevel", 'BEVEL')
    m.width = w
    m.segments = 2
    m.limit_method = 'ANGLE'
    m.angle_limit = math.radians(35)
    m.use_clamp_overlap = True
    apply_modifiers(ob)


def _shade_smooth(ob, angle=38):
    me = ob.data
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    if hasattr(me, "use_auto_smooth"):
        me.use_auto_smooth = True
        me.auto_smooth_angle = math.radians(angle)
    me.update()


def _tri_count(ob):
    return sum(len(p.vertices) - 2 for p in ob.data.polygons)


def _limit_tris(ob, target=TRI_TARGET):
    t = _tri_count(ob)
    if t <= target:
        return t
    m = ob.modifiers.new("Dec", 'DECIMATE')
    m.ratio = target / t * 0.98
    m.use_collapse_triangulate = True
    apply_modifiers(ob)
    t2 = _tri_count(ob)
    print(f"[AK] decimated {ob.name}: {t} -> {t2} tris")
    return t2


def _clear_custom_normals(ob):
    me = ob.data
    if getattr(me, "has_custom_normals", False):
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob],
                                       selected_editable_objects=[ob]):
            bpy.ops.mesh.customdata_custom_splitnormals_clear()


def _triangulate(ob):
    """Triangulate WITHOUT baking normals: normals come from smooth shading + 38deg auto-smooth afterwards,
    so flat faces stay flat and hard edges stay crisp (keeping custom normals here rounded every hard edge)."""
    _clear_custom_normals(ob)
    m = ob.modifiers.new("Tri", 'TRIANGULATE')
    m.quad_method = 'BEAUTY'
    m.ngon_method = 'BEAUTY'
    m.keep_custom_normals = False
    apply_modifiers(ob)
    _clear_custom_normals(ob)
    return len(ob.data.polygons)


def _split_glow(objs):
    """-> body objects, {glow_color: [objects]}"""
    body, glow = [], {}
    for o in objs:
        cols = _obj_colors(o)
        if cols and all(is_glow(c) for c in cols):
            glow.setdefault(cols[0], []).append(o)
        else:
            body.append(o)
    return body, glow


def _origin_point(mn, mx, origin):
    c = (mn + mx) / 2
    if origin == "bottom":
        return Vector((c.x, c.y, mn.z))
    if origin == "center":
        return c
    if origin in (None, "world", "keep"):
        return Vector((0, 0, 0))
    return Vector(origin)


# ----------------------------------------------------------------------------------------
# UV + PBR baking
# ----------------------------------------------------------------------------------------
def _uv_unwrap(ob):
    for o in bpy.context.scene.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004, area_weight=0.0,
                             correct_aspect=True, scale_to_bounds=False)
    bpy.ops.object.mode_set(mode='OBJECT')


def _src(inp):
    return (inp.links[0].from_socket if inp.is_linked else None), inp.default_value


def _bake_emit(ob, mode):
    """Temporarily route Base Color (mode 'color') or Roughness/Metallic packed RG (mode 'rm') to Emission."""
    tmp = []
    for m in ob.data.materials:
        nt = m.node_tree
        N, L = nt.nodes, nt.links
        bsdf = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
        out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
        em = N.new('ShaderNodeEmission')
        em.inputs['Strength'].default_value = 1.0
        made = [em]
        if mode == 'color':
            s, v = _src(bsdf.inputs['Base Color'])
            if s:
                L.new(s, em.inputs['Color'])
            else:
                em.inputs['Color'].default_value = v
        else:
            cc = N.new('ShaderNodeCombineColor')
            made.append(cc)
            for i, key in ((0, 'Roughness'), (1, 'Metallic')):
                s, v = _src(bsdf.inputs[key])
                if s:
                    L.new(s, cc.inputs[i])
                else:
                    cc.inputs[i].default_value = v
            cc.inputs[2].default_value = 0.0
            L.new(cc.outputs[0], em.inputs['Color'])
        L.new(em.outputs[0], out.inputs['Surface'])
        tmp.append((m, bsdf, out, made))
    bpy.ops.object.bake(type='EMIT', margin=bpy.context.scene.render.bake.margin, use_clear=True)
    for m, bsdf, out, made in tmp:
        m.node_tree.links.new(bsdf.outputs[0], out.inputs['Surface'])
        for n in made:
            m.node_tree.nodes.remove(n)


def _bake_pbr(ob, name, out_dir, res):
    import numpy as np
    scn = bpy.context.scene
    scn.render.engine = 'CYCLES'
    scn.cycles.device = 'CPU'
    scn.cycles.samples = 1
    scn.cycles.use_denoising = False
    scn.render.bake.margin = max(4, res // 64)
    scn.render.bake.use_clear = True
    for o in scn.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob

    imgs = {}
    for key, noncolor in (("Color", False), ("RM", True), ("Normal", True)):
        im = bpy.data.images.new(f"{name}_{key}", res, res, alpha=False)
        if noncolor:
            im.colorspace_settings.name = 'Non-Color'
        imgs[key] = im
    nodes = []
    for m in ob.data.materials:
        nodes.append((m, m.node_tree.nodes.new('ShaderNodeTexImage')))

    def target(img):
        for m, n in nodes:
            n.image = img
            for nn in m.node_tree.nodes:
                nn.select = False
            n.select = True
            m.node_tree.nodes.active = n

    scn.cycles.samples = 4
    target(imgs["Color"]); _bake_emit(ob, 'color')
    scn.cycles.samples = 2
    target(imgs["RM"]); _bake_emit(ob, 'rm')
    scn.cycles.samples = 4
    target(imgs["Normal"])
    bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', margin=scn.render.bake.margin, use_clear=True)
    for m, n in nodes:
        m.node_tree.nodes.remove(n)

    os.makedirs(out_dir, exist_ok=True)

    def save(img, key):
        p = os.path.join(out_dir, f"{name}_{key}.png")
        img.filepath_raw = p
        img.file_format = 'PNG'
        img.save()
        return img

    save(imgs["Color"], "Color")
    save(imgs["Normal"], "Normal")
    px = np.empty(res * res * 4, dtype=np.float32)
    imgs["RM"].pixels.foreach_get(px)
    px = px.reshape(-1, 4)
    has_metal = float(px[:, 1].max()) > 0.03
    for key, ch in (("Roughness", 0), ("Metalness", 1)):
        if key == "Metalness" and not has_metal:
            continue
        im = bpy.data.images.new(f"{name}_{key}", res, res, alpha=False)
        im.colorspace_settings.name = 'Non-Color'
        g = np.repeat(px[:, ch:ch + 1], 4, axis=1)
        g[:, 3] = 1.0
        im.pixels.foreach_set(g.ravel())
        save(im, key)
        imgs[key] = im
    bpy.data.images.remove(imgs.pop("RM"))
    return imgs


def _pbr_material(name, imgs):
    m = bpy.data.materials.new(name + "_PBR")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    bsdf = N.get("Principled BSDF")

    def tex(img):
        t = N.new('ShaderNodeTexImage')
        t.image = img
        return t
    L.new(tex(imgs["Color"]).outputs[0], bsdf.inputs["Base Color"])
    L.new(tex(imgs["Roughness"]).outputs[0], bsdf.inputs["Roughness"])
    if "Metalness" in imgs:
        L.new(tex(imgs["Metalness"]).outputs[0], bsdf.inputs["Metallic"])
    else:
        bsdf.inputs["Metallic"].default_value = 0.0
    nm = N.new('ShaderNodeNormalMap')
    L.new(tex(imgs["Normal"]).outputs[0], nm.inputs["Color"])
    L.new(nm.outputs[0], bsdf.inputs["Normal"])
    return m


def _glow_material(color):
    m = bpy.data.materials.new("Glow_" + color)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    rgb = MAT.hex_rgb(MAT.PRESETS[color][1])
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = 5.0
    return m


# ----------------------------------------------------------------------------------------
# Preview
# ----------------------------------------------------------------------------------------
def _render_preview(objs, path, view=None, res=512):
    scn = bpy.context.scene
    mn, mx = bounds(objs)
    c = (mn + mx) / 2
    rad = max((mx - mn).length / 2, 0.05)
    d = Vector(view or (1.0, -1.3, 0.6)).normalized()
    cam_data = bpy.data.cameras.new("PreviewCam")
    cam_data.lens = 50
    fov = 2 * math.atan(18 / 50)
    dist = rad / math.sin(fov / 2) * 1.02
    cam_data.clip_start = max(dist / 1000, 0.01)
    cam_data.clip_end = dist * 10
    cam = bpy.data.objects.new("PreviewCam", cam_data)
    scn.collection.objects.link(cam)
    cam.location = c + d * dist
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scn.camera = cam
    lights = []
    for nm, energy, rot, size in (("Key", 3.2, (50, 10, 35), 3.0), ("Rim", 2.0, (-60, 0, 200), 2.0)):
        ld = bpy.data.lights.new(nm, 'SUN')
        ld.energy = energy
        ld.angle = math.radians(size)
        lo = bpy.data.objects.new(nm, ld)
        lo.rotation_euler = [math.radians(a) for a in rot]
        scn.collection.objects.link(lo)
        lights.append(lo)
    w = scn.world or bpy.data.worlds.new("PreviewWorld")
    scn.world = w
    w.use_nodes = True
    # Camera sees a dark backdrop; lighting/reflections see a soft studio gradient so metals read correctly.
    wn, wl = w.node_tree.nodes, w.node_tree.links
    for n in list(wn):
        wn.remove(n)
    wout = wn.new("ShaderNodeOutputWorld")
    tc = wn.new("ShaderNodeTexCoord")
    sep = wn.new("ShaderNodeSeparateXYZ")
    wl.new(tc.outputs["Generated"], sep.inputs[0])
    mz = wn.new("ShaderNodeMath"); mz.operation = 'MULTIPLY_ADD'
    mz.inputs[1].default_value = 0.5; mz.inputs[2].default_value = 0.5
    wl.new(sep.outputs["Z"], mz.inputs[0])
    ramp = wn.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.0, (0.02, 0.02, 0.022, 1)
    els[1].position, els[1].color = 1.0, (0.32, 0.34, 0.38, 1)
    e = els.new(0.5); e.color = (0.16, 0.16, 0.17, 1)
    e = els.new(0.8); e.color = (0.55, 0.57, 0.62, 1)
    wl.new(mz.outputs[0], ramp.inputs["Fac"])
    env = wn.new("ShaderNodeBackground"); env.inputs[1].default_value = 1.0
    wl.new(ramp.outputs["Color"], env.inputs[0])
    cam_bg = wn.new("ShaderNodeBackground")
    cam_bg.inputs[0].default_value = (0.045, 0.048, 0.055, 1)
    cam_bg.inputs[1].default_value = 1.6
    lp = wn.new("ShaderNodeLightPath")
    mixs = wn.new("ShaderNodeMixShader")
    wl.new(lp.outputs["Is Camera Ray"], mixs.inputs[0])
    wl.new(env.outputs[0], mixs.inputs[1])
    wl.new(cam_bg.outputs[0], mixs.inputs[2])
    wl.new(mixs.outputs[0], wout.inputs["Surface"])
    scn.render.engine = 'BLENDER_EEVEE'
    ee = scn.eevee
    ee.use_gtao = True
    ee.gtao_distance = rad * 0.2
    ee.use_bloom = True
    ee.bloom_intensity = 0.04
    ee.use_soft_shadows = True
    ee.taa_render_samples = 32
    scn.view_settings.view_transform = 'AgX'
    try:
        scn.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        pass
    scn.render.resolution_x = res
    scn.render.resolution_y = res
    scn.render.film_transparent = False
    scn.render.image_settings.file_format = 'PNG'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    scn.render.filepath = path
    bpy.ops.render.render(write_still=True)
    for lo in lights:
        bpy.data.objects.remove(lo, do_unlink=True)
    bpy.data.objects.remove(cam, do_unlink=True)


# ----------------------------------------------------------------------------------------
# Export
# ----------------------------------------------------------------------------------------
def export_asset(objs, name, category, origin="bottom", notes="", meta=None, rig=None,
                 preview=True, view=None, roblox=None, tex=None):
    """Finish, bake and export one asset into <OUT>/<category>/<name>/.

    objs     : objects built with the primitives above
    name     : Roblox-friendly name (use safe_name(gdd_name))
    category : output folder, e.g. "Weapons/Swords"
    origin   : "bottom" | "center" | "world" | (x,y,z)  -> mesh pivot
    rig      : list of make_bone(...) for creatures (see make_bone)
    roblox   : short usage note (attachment, Tool grip, anchored...) stored in the manifest
    tex      : texture size (512/1024; Roblox max 1024). Default: 512 if the asset is < 6 studs, else 1024.
    view     : preview camera direction, default (1, -1.3, 0.6) = front-right-above (front is -Y)
    """
    objs = [o for o in objs if o is not None]
    for o in objs:
        if o.modifiers:
            apply_modifiers(o)
        bake_world(o)
        _auto_bevel(o)

    body_objs, glow_groups = _split_glow(objs)
    if rig:
        _assign_rig_groups(body_objs + [g for gs in glow_groups.values() for g in gs], rig)
    mn, mx = bounds(objs)
    org = _origin_point(mn, mx, origin)
    size_max = max(mx - mn)

    out_dir = os.path.join(OUT_ROOT, category, name)
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".png") or f.endswith(".fbx"):
            os.remove(os.path.join(out_dir, f))
    meshes, tris, glow_info = [], {}, {}
    body = join(body_objs, name) if body_objs else None
    if body:
        body.data.transform(Matrix.Translation(-org))
        _limit_tris(body)
        _triangulate(body)
        _shade_smooth(body)
        tris[body.name] = len(body.data.polygons)
        _uv_unwrap(body)
        res = int(os.environ.get("AK_TEX", 0)) or tex or (512 if size_max < 6.0 else 1024)
        imgs = _bake_pbr(body, name, out_dir, res)
        body.data.materials.clear()
        body.data.materials.append(_pbr_material(name, imgs))
        meshes.append(body)
    for gi, (gcol, gobjs) in enumerate(sorted(glow_groups.items())):
        gname = name + "_Glow" + ("" if len(glow_groups) == 1 else f"{gi + 1}")
        g = join(gobjs, gname)
        g.data.transform(Matrix.Translation(-org))
        _limit_tris(g, 8000)
        _triangulate(g)
        _shade_smooth(g)
        g.data.materials.clear()
        g.data.materials.append(_glow_material(gcol))
        tris[g.name] = len(g.data.polygons)
        glow_info[gname] = "#" + MAT.PRESETS[gcol][1]
        meshes.append(g)
    for k, v in tris.items():
        if v > TRI_LIMIT:
            raise RuntimeError(f"{k}: {v} triangles exceeds Roblox limit {TRI_LIMIT}")

    arm = _build_armature(rig, org, meshes, name) if rig else None
    mn2, mx2 = bounds(meshes)
    dims = [round(x, 2) for x in (mx2 - mn2)]

    fbx_path = os.path.join(out_dir, name + ".fbx")
    for o in bpy.context.scene.objects:
        o.select_set(False)
    for o in meshes + ([arm] if arm else []):
        o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.export_scene.fbx(
        filepath=fbx_path, use_selection=True,
        object_types={'MESH', 'ARMATURE'} if arm else {'MESH'},
        apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS',
        axis_forward='-Z', axis_up='Y', bake_space_transform=False,
        mesh_smooth_type='FACE', use_mesh_modifiers=True, use_tspace=True,
        add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X',
        use_armature_deform_only=False, armature_nodetype='NULL', bake_anim=False,
        path_mode='STRIP', embed_textures=False)

    if preview:
        _render_preview(meshes, os.path.join(OUT_ROOT, "_Previews", category, name + ".png"), view=view)

    bone_names = []
    if rig:
        bone_names = ([] if "Root" in [b["name"] for b in rig] else ["Root"]) + [b["name"] for b in rig]
    rec = {"name": name, "category": category, "folder": os.path.relpath(out_dir, OUT_ROOT),
           "triangles": sum(tris.values()), "meshes": tris, "size_studs": dims,
           "glow_meshes": glow_info, "rigged": bool(rig), "bones": bone_names,
           "textures": sorted(p for p in os.listdir(out_dir) if p.endswith(".png")),
           "notes": notes, "roblox": roblox or ""}
    if meta:
        rec.update(meta)
    mdir = os.path.join(OUT_ROOT, "_Source", "manifest_parts")
    os.makedirs(mdir, exist_ok=True)
    with open(os.path.join(mdir, category.replace("/", "__") + ".jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(f"[AK] exported {name}: {rec['triangles']} tris, size {dims} studs -> {out_dir}")
    return rec


# ----------------------------------------------------------------------------------------
# Creature rigs
# ----------------------------------------------------------------------------------------
def make_bone(name, head, tail, parent=None, parts=()):
    """Bone spec for export_asset(rig=[...]).
    parts = objects RIGIDLY bound 100% to this bone (armour plates, eyes, horns, separate limbs...).
    Objects not listed in any bone (e.g. one skin_body for torso+legs+tail) get smooth AUTOMATIC
    weights from their distance to every bone segment. A 'Root' bone at the pivot is added automatically."""
    return {"name": name, "head": tuple(head), "tail": tuple(tail), "parent": parent, "parts": list(parts)}


def _seg_dist(P, a, b):
    import numpy as np
    ab = b - a
    t = np.clip(((P - a) @ ab) / max(float(ab @ ab), 1e-9), 0.0, 1.0)
    return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)


def _assign_rig_groups(objs, rig):
    import numpy as np
    owner = {}
    for b in rig:
        for p in b["parts"]:
            owner[p.name] = b["name"]
    heads = [np.array(b["head"], dtype=float) for b in rig]
    tails = [np.array(b["tail"], dtype=float) for b in rig]
    for o in objs:
        if o.name in owner:
            vg = o.vertex_groups.new(name=owner[o.name])
            vg.add(list(range(len(o.data.vertices))), 1.0, 'REPLACE')
            continue
        P = np.array([tuple(o.matrix_world @ v.co) for v in o.data.vertices], dtype=float)
        if len(P) == 0:
            continue
        D = np.stack([_seg_dist(P, h, t) for h, t in zip(heads, tails)], axis=1)
        W = 1.0 / (D ** 4 + 1e-6)
        k = min(4, W.shape[1])
        idx = np.argsort(-W, axis=1)[:, :k]
        groups = {b["name"]: o.vertex_groups.new(name=b["name"]) for b in rig}
        for vi in range(len(P)):
            ws = W[vi, idx[vi]]
            ws = ws / ws.sum()
            for bi, w in zip(idx[vi], ws):
                if w > 0.01:
                    groups[rig[bi]["name"]].add([int(vi)], float(w), 'REPLACE')


def _build_armature(rig, org, mesh_objs, name):
    names = [b["name"] for b in rig]
    bones = [dict(b) for b in rig]
    if "Root" not in names:
        bones = [{"name": "Root", "head": tuple(org), "tail": tuple(org + Vector((0, 0, 1))), "parent": None}] + bones
        for b in bones[1:]:
            if b["parent"] is None:
                b["parent"] = "Root"
    arm_data = bpy.data.armatures.new(name + "_Rig")
    arm = bpy.data.objects.new(name + "_Rig", arm_data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    eb = {}
    for b in bones:
        e = arm_data.edit_bones.new(b["name"])
        e.head = Vector(b["head"]) - org
        e.tail = Vector(b["tail"]) - org
        if (e.tail - e.head).length < 1e-3:
            e.tail = e.head + Vector((0, 0, 0.5))
        eb[b["name"]] = e
    for b in bones:
        if b["parent"]:
            eb[b["name"]].parent = eb[b["parent"]]
    bpy.ops.object.mode_set(mode='OBJECT')
    for ob in mesh_objs:
        ob.parent = arm
        mod = ob.modifiers.new("Armature", 'ARMATURE')
        mod.object = arm
    return arm


def run_batch(builders, only=None):
    """builders: list of (name, fn); each fn() builds + calls export_asset. Errors are logged, not fatal.
    Env AK_ONLY="A,B" limits which builders run."""
    env_only = os.environ.get("AK_ONLY")
    if env_only:
        only = set(x.strip() for x in env_only.split(","))
    ok, bad = 0, []
    for nm, fn in builders:
        if only and nm not in only:
            continue
        try:
            reset()
            fn()
            ok += 1
        except Exception as e:
            import traceback
            traceback.print_exc()
            bad.append((nm, repr(e)))
    print(f"[AK] batch done: {ok} ok, {len(bad)} failed")
    for nm, e in bad:
        print(f"[AK] FAILED {nm}: {e}")
    return ok, bad
