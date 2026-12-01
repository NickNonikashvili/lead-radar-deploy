"""
Extra helpers for the end-game location pictures (09 The Wound .. 13 The Firmament Observatory).
Built on top of scene_kit (which is NOT modified). Import after scene_kit:

    from scenes.locations import endgame_kit as E
"""
import bpy, math, random
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree
from scenes import scene_kit as S

OUT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs"


# ----------------------------------------------------------------------------------------------
# small maths
# ----------------------------------------------------------------------------------------------
def dir_azel(az, el):
    """Unit vector for azimuth (deg clockwise from north) and elevation (deg)."""
    a, e = math.radians(az), math.radians(el)
    return Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))


def look_from(loc, az, el, dist=100.0):
    return tuple(Vector(loc) + dir_azel(az, el) * dist)


def smoothstep(e0, e1, x):
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


def fbm(x, y, f=0.01, oct=4, seed=0.0):
    return noise.fractal(Vector((x * f, y * f, seed)), 0.5, 2.0, oct) if hasattr(noise, "fractal") else \
        noise.noise(Vector((x * f, y * f, seed)))


def n2(x, y, f, seed=0.0):
    return noise.noise(Vector((x * f, y * f, seed)))


# ----------------------------------------------------------------------------------------------
# materials
# ----------------------------------------------------------------------------------------------
def emit_mat(hexcol, strength=8.0, name="EGlow"):
    return S._emit_mat(hexcol, strength, name)


def void_mat(name="Void"):
    """Black light: absorbs everything, reflects nothing."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N = m.node_tree.nodes
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (0, 0, 0, 1)
    e.inputs["Strength"].default_value = 0.0
    m.node_tree.links.new(e.outputs[0], out.inputs["Surface"])
    return m


def solid_mat(hexcol, rough=0.85, metal=0.0, name="Solid", emit_hex=None, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*S.hex_rgb(hexcol), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit_hex:
        b.inputs["Emission Color"].default_value = (*S.hex_rgb(emit_hex), 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def soft_beam_mat(hexcol, strength=4.0, alpha=0.6, power=2.0, name="Beam"):
    """Transparent emissive shell, brightest where the surface faces the camera (fake light shaft)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    lw = N.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.5
    inv = N.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    L.new(lw.outputs["Facing"], inv.inputs[1])
    pw = N.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = power
    L.new(inv.outputs[0], pw.inputs[0])
    # vertical fade using generated Z
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])
    vr = N.new("ShaderNodeValToRGB")
    el = vr.color_ramp.elements
    el[0].position, el[0].color = 0.0, (1, 1, 1, 1)
    el[1].position, el[1].color = 1.0, (0, 0, 0, 1)
    vr.color_ramp.elements.new(0.55).color = (0.55, 0.55, 0.55, 1)
    L.new(sep.outputs["Z"], vr.inputs["Fac"])
    mul = N.new("ShaderNodeMath"); mul.operation = 'MULTIPLY'
    L.new(pw.outputs[0], mul.inputs[0])
    L.new(vr.outputs["Color"], mul.inputs[1])
    mul2 = N.new("ShaderNodeMath"); mul2.operation = 'MULTIPLY'; mul2.inputs[1].default_value = alpha
    L.new(mul.outputs[0], mul2.inputs[0])
    tr = N.new("ShaderNodeBsdfTransparent")
    em = N.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*S.hex_rgb(hexcol), 1)
    em.inputs["Strength"].default_value = strength
    mix = N.new("ShaderNodeMixShader")
    L.new(mul2.outputs[0], mix.inputs[0])
    L.new(tr.outputs[0], mix.inputs[1])
    L.new(em.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], out.inputs["Surface"])
    m.blend_method = 'BLEND'
    m.shadow_method = 'NONE'
    m.show_transparent_back = False
    return m


def glow_volume_mat(hexcol, density=0.02, emission=0.5, radial=True, fall=2.0, top_fade=True, name="GlowVol",
                    noise_scale=0.0):
    """Principled Volume restricted to a soft cylinder inside the object's box (EEVEE renders volumes in the bbox)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])  # 0..1 in bbox
    # radial distance from axis in xy (0 at centre, 1 at box edge mid)
    sx = N.new("ShaderNodeMath"); sx.operation = 'SUBTRACT'; sx.inputs[1].default_value = 0.5
    sy = N.new("ShaderNodeMath"); sy.operation = 'SUBTRACT'; sy.inputs[1].default_value = 0.5
    L.new(sep.outputs["X"], sx.inputs[0]); L.new(sep.outputs["Y"], sy.inputs[0])
    comb = N.new("ShaderNodeCombineXYZ")
    L.new(sx.outputs[0], comb.inputs[0]); L.new(sy.outputs[0], comb.inputs[1])
    ln = N.new("ShaderNodeVectorMath"); ln.operation = 'LENGTH'
    L.new(comb.outputs[0], ln.inputs[0])
    sc = N.new("ShaderNodeMath"); sc.operation = 'MULTIPLY'; sc.inputs[1].default_value = 2.0
    L.new(ln.outputs["Value"], sc.inputs[0])
    one = N.new("ShaderNodeMath"); one.operation = 'SUBTRACT'; one.inputs[0].default_value = 1.0; one.use_clamp = True
    L.new(sc.outputs[0], one.inputs[1])
    pw = N.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = fall
    L.new(one.outputs[0], pw.inputs[0])
    mask = pw.outputs[0]
    if top_fade:
        vr = N.new("ShaderNodeValToRGB")
        el = vr.color_ramp.elements
        el[0].position, el[0].color = 0.0, (1, 1, 1, 1)
        el[1].position, el[1].color = 1.0, (0, 0, 0, 1)
        L.new(sep.outputs["Z"], vr.inputs["Fac"])
        mm = N.new("ShaderNodeMath"); mm.operation = 'MULTIPLY'
        L.new(mask, mm.inputs[0]); L.new(vr.outputs["Color"], mm.inputs[1])
        mask = mm.outputs[0]
    if noise_scale:
        nz = N.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = noise_scale
        nz.inputs["Detail"].default_value = 3
        L.new(tc.outputs["Object"], nz.inputs["Vector"])
        rr = N.new("ShaderNodeMapRange")
        rr.inputs["From Min"].default_value = 0.35
        rr.inputs["From Max"].default_value = 0.7
        L.new(nz.outputs["Fac"], rr.inputs["Value"])
        mm2 = N.new("ShaderNodeMath"); mm2.operation = 'MULTIPLY'
        L.new(mask, mm2.inputs[0]); L.new(rr.outputs["Result"], mm2.inputs[1])
        mask = mm2.outputs[0]
    dens = N.new("ShaderNodeMath"); dens.operation = 'MULTIPLY'; dens.inputs[1].default_value = density
    L.new(mask, dens.inputs[0])
    emi = N.new("ShaderNodeMath"); emi.operation = 'MULTIPLY'; emi.inputs[1].default_value = emission
    L.new(mask, emi.inputs[0])
    vol = N.new("ShaderNodeVolumePrincipled")
    c = S.hex_rgb(hexcol)
    vol.inputs["Color"].default_value = (*c, 1)
    vol.inputs["Emission Color"].default_value = (*c, 1)
    L.new(dens.outputs[0], vol.inputs["Density"])
    L.new(emi.outputs[0], vol.inputs["Emission Strength"])
    L.new(vol.outputs[0], out.inputs["Volume"])
    return m


# ----------------------------------------------------------------------------------------------
# geometry helpers
# ----------------------------------------------------------------------------------------------
def _link(ob):
    bpy.context.scene.collection.objects.link(ob)
    return ob


def glow_volume(loc, size, hexcol="fff1c1", density=0.01, emission=0.6, fall=2.0, top_fade=True, name="GlowVol",
                noise_scale=0.0):
    """Soft glowing haze column. loc = centre of the box BASE, size=(sx, sy, h)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(loc[0], loc[1], loc[2] + size[2] / 2))
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = size
    ob.data.materials.append(glow_volume_mat(hexcol, density, emission, True, fall, top_fade, name, noise_scale))
    return ob


def beam(loc, radius, height, hexcol="9cc7ff", strength=4.0, alpha=0.6, power=2.0, r_top=None, name="Beam", segs=48):
    bpy.ops.mesh.primitive_cone_add(vertices=segs, radius1=radius, radius2=r_top if r_top is not None else radius,
                                    depth=height, location=(loc[0], loc[1], loc[2] + height / 2), end_fill_type='NOTHING')
    ob = bpy.context.active_object
    ob.name = name
    for p in ob.data.polygons:
        p.use_smooth = True
    ob.data.materials.append(soft_beam_mat(hexcol, strength, alpha, power, name))
    ob.visible_shadow = False
    return ob


def disc(loc, radius, mat, rot=(0, 0, 0), name="Disc", segs=64):
    bpy.ops.mesh.primitive_circle_add(vertices=segs, radius=radius, fill_type='NGON', location=loc,
                                      rotation=[math.radians(a) for a in rot])
    ob = bpy.context.active_object
    ob.name = name
    ob.data.materials.append(mat)
    return ob


def plane(loc, size, mat, rot=(0, 0, 0), name="Plane"):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=[math.radians(a) for a in rot])
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (size[0], size[1], 1)
    ob.data.materials.append(mat)
    return ob


def sphere(loc, radius, mat, name="Sphere", segs=32, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc, segments=segs, ring_count=segs // 2)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = scale
    for p in ob.data.polygons:
        p.use_smooth = True
    ob.data.materials.append(mat)
    return ob


def area_light(loc, look_at, size=100.0, energy=1e6, hexcol="fff1c1", name="Area", shape='DISK'):
    ld = bpy.data.lights.new(name, 'AREA')
    ld.energy = energy
    ld.color = S.hex_rgb(hexcol)
    ld.shape = shape
    ld.size = size
    ld.use_shadow = False
    ob = bpy.data.objects.new(name, ld)
    ob.location = loc
    ob.rotation_euler = (Vector(look_at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return _link(ob)


def lamp(loc, hexcol="ffb347", energy=500.0, radius=0.5, name="Lamp", vol=1.0, spec=1.0, shadow=False):
    """Point light; shadowless by default (dozens of shadowed lamps make EEVEE re-render the scene per sample)."""
    ob = S.lamp(loc, hexcol, energy, radius, name)
    ob.data.volume_factor = vol
    ob.data.specular_factor = spec
    ob.data.use_shadow = shadow
    try:
        ob.data.use_custom_distance = True
        ob.data.cutoff_distance = max(50.0, math.sqrt(energy) * 2.0)
    except Exception:
        pass
    return ob


# ----------------------------------------------------------------------------------------------
# asset helpers
# ----------------------------------------------------------------------------------------------
def preload(rel, glow=8.0):
    """Load an asset with a chosen _Glow emission strength (must run before the first place())."""
    return S.load(rel, glow_strength=glow)


def set_glow(rel, strength, hexcol=None):
    col = S.load(rel)
    for o in col.all_objects:
        if o.type == 'MESH' and "_Glow" in o.name:
            for m in o.data.materials:
                b = m.node_tree.nodes.get("Principled BSDF")
                if b:
                    b.inputs["Emission Strength"].default_value = strength
                    if hexcol:
                        c = (*S.hex_rgb(hexcol), 1)
                        b.inputs["Emission Color"].default_value = c
                        b.inputs["Base Color"].default_value = c


def override_body(rel, mat):
    """Replace the material on every non-glow mesh of an asset."""
    col = S.load(rel)
    for o in col.all_objects:
        if o.type == 'MESH' and "_Glow" not in o.name and "_Glass" not in o.name:
            o.data.materials.clear()
            o.data.materials.append(mat)


def darken(rel, k=0.6, rough=None):
    """Multiply an asset's base colour (via a node) e.g. to char/scorch it."""
    col = S.load(rel)
    done = set()
    for o in col.all_objects:
        if o.type != 'MESH' or "_Glow" in o.name:
            continue
        for m in o.data.materials:
            if m is None or m.name in done or not m.use_nodes:
                continue
            done.add(m.name)
            nt = m.node_tree
            b = nt.nodes.get("Principled BSDF")
            if not b:
                continue
            inp = b.inputs["Base Color"]
            mix = nt.nodes.new("ShaderNodeMix")
            mix.data_type = 'RGBA'
            mix.blend_type = 'MULTIPLY'
            mix.inputs[0].default_value = 1.0
            if inp.is_linked:
                nt.links.new(inp.links[0].from_socket, mix.inputs[6])
            else:
                mix.inputs[6].default_value = inp.default_value
            mix.inputs[7].default_value = (k, k, k, 1)
            nt.links.new(mix.outputs[2], inp)
            if rough is not None and not b.inputs["Roughness"].is_linked:
                b.inputs["Roughness"].default_value = rough


def bbox(rel):
    col = S.load(rel)
    mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
    for o in col.all_objects:
        if o.type == 'MESH':
            for c in o.bound_box:
                w = o.matrix_world @ Vector(c)
                mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    return mn, mx


_bvh = {}


def top_z(rel, x, y, z_from=500.0):
    """Highest surface z of an asset (at scale 1, unrotated) at local (x, y). None if missed."""
    if rel not in _bvh:
        col = S.load(rel)
        verts, polys = [], []
        for o in col.all_objects:
            if o.type != 'MESH' or "_Glow" in o.name:
                continue
            off = len(verts)
            mw = o.matrix_world
            verts += [mw @ v.co for v in o.data.vertices]
            polys += [[off + i for i in p.vertices] for p in o.data.polygons]
        _bvh[rel] = BVHTree.FromPolygons(verts, polys)
    hit = _bvh[rel].ray_cast(Vector((x, y, z_from)), Vector((0, 0, -1)))
    return hit[0].z if hit[0] is not None else None


def place_on(rel_base, base_loc, base_rot_z, base_scale, rel, lx, ly, rot_z=0.0, scale=1.0, sink=0.0, rot=None):
    """Place `rel` on top of an instance of `rel_base` (placed at base_loc, rot z, uniform scale) at base-local (lx, ly)."""
    z = top_z(rel_base, lx, ly)
    if z is None:
        z = 0.0
    a = math.radians(base_rot_z)
    wx = base_loc[0] + base_scale * (lx * math.cos(a) - ly * math.sin(a))
    wy = base_loc[1] + base_scale * (lx * math.sin(a) + ly * math.cos(a))
    wz = base_loc[2] + base_scale * z - sink
    r = rot if rot is not None else (0, 0, rot_z)
    return S.place(rel, (wx, wy, wz), r, scale)


def lay_along(rel, p0, p1, piece_len, scale=1.0, sink=0.15, jitter=0.0, seed=0, roll=0.0):
    """Lay a Y-long asset (e.g. a fissure) end to end on the ground from p0 to p1 (x, y), following the slope."""
    rnd = random.Random(seed)
    p0, p1 = Vector((p0[0], p0[1])), Vector((p1[0], p1[1]))
    d = p1 - p0
    total = d.length
    n = max(1, int(total / (piece_len * scale * 0.92)))
    out = []
    cur = p0.copy()
    for i in range(n):
        dirv = (p1 - cur).normalized()
        if jitter:
            ang = rnd.uniform(-jitter, jitter)
            ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            dirv = Vector((dirv.x * ca - dirv.y * sa, dirv.x * sa + dirv.y * ca))
        step = piece_len * scale * 0.92
        a = cur
        b = cur + dirv * step
        mid = (a + b) / 2
        za, zb = S.ground_z(a.x, a.y), S.ground_z(b.x, b.y)
        pitch = math.degrees(math.atan2(zb - za, step))
        yaw = math.degrees(math.atan2(dirv.y, dirv.x)) - 90.0
        out.append(S.place(rel, (mid.x, mid.y, (za + zb) / 2 - sink), (pitch, roll, yaw), scale))
        cur = b
    return out


def chain_between(p0, p1, rel="Environment/Skyfall_Isles/Skyfall_Chain_Span_Segment", sag=0.08, seg_len=25.1 - 3.35,
                  scale=1.0):
    """Hang giant chain segments from p0 to p1 (3D) with a slight catenary sag."""
    p0, p1 = Vector(p0), Vector(p1)
    L = (p1 - p0).length
    n = max(1, int(round(L / (seg_len * scale))))
    pts = []
    for i in range(n + 1):
        t = i / n
        p = p0.lerp(p1, t)
        p.z -= sag * L * 4 * t * (1 - t)
        pts.append(p)
    obs = []
    for i in range(n):
        a, b = pts[i], pts[i + 1]
        d = (b - a)
        q = d.to_track_quat('Y', 'Z')
        e = q.to_euler()
        ob = S.place(rel, tuple((a + b) / 2), (0, 0, 0), scale)
        ob.rotation_euler = e
        # alternate roll for link look
        if i % 2:
            ob.rotation_euler.rotate_axis('Y', math.radians(90))
        obs.append(ob)
    return obs


def figure(rel, loc, rot_z=0.0, scale=1.0, ground=True):
    z = S.ground_z(loc[0], loc[1]) if ground else loc[2]
    return S.place(rel, (loc[0], loc[1], z if ground else loc[2]), (0, 0, rot_z), scale)


def face_to(src, dst):
    """rot_z (deg) so an asset whose FRONT is -Y faces from src toward dst."""
    dx, dy = dst[0] - src[0], dst[1] - src[1]
    return math.degrees(math.atan2(dy, dx)) + 90.0


def crater_glow_boost(ob, center=(0, 0), r0=60.0, r1=520.0, inner=40.0, outer=3.0, hexcol=None):
    """Make the terrain's glowing cracks (scene_kit glow=) stronger toward the crater centre."""
    for m in ob.data.materials:
        nt = m.node_tree
        em = next((n for n in nt.nodes if n.type == 'EMISSION'), None)
        if em is None:
            continue
        N, L = nt.nodes, nt.links
        tc = N.new("ShaderNodeTexCoord")
        sub = N.new("ShaderNodeVectorMath"); sub.operation = 'SUBTRACT'
        sub.inputs[1].default_value = (center[0] - ob.location.x, center[1] - ob.location.y, 0)
        L.new(tc.outputs["Object"], sub.inputs[0])
        sep = N.new("ShaderNodeSeparateXYZ")
        L.new(sub.outputs[0], sep.inputs[0])
        cmb = N.new("ShaderNodeCombineXYZ")
        L.new(sep.outputs[0], cmb.inputs[0]); L.new(sep.outputs[1], cmb.inputs[1])
        ln = N.new("ShaderNodeVectorMath"); ln.operation = 'LENGTH'
        L.new(cmb.outputs[0], ln.inputs[0])
        mr = N.new("ShaderNodeMapRange")
        mr.interpolation_type = 'SMOOTHSTEP'
        mr.inputs["From Min"].default_value = r0
        mr.inputs["From Max"].default_value = r1
        mr.inputs["To Min"].default_value = inner
        mr.inputs["To Max"].default_value = outer
        L.new(ln.outputs["Value"], mr.inputs["Value"])
        L.new(mr.outputs["Result"], em.inputs["Strength"])
        if hexcol:
            for l in list(em.inputs["Color"].links):
                nt.links.remove(l)
            em.inputs["Color"].default_value = (*S.hex_rgb(hexcol), 1)


def add_crack_layer(ob, scale=0.006, width=0.02, strength=10.0, hexcol="fff1c1", center=(0, 0), r1=600.0):
    """Second, larger crack network (wide fissures) mixed over the terrain shader, fading out at r1 from centre."""
    for m in ob.data.materials:
        nt = m.node_tree
        N, L = nt.nodes, nt.links
        out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
        cur = out.inputs["Surface"].links[0].from_socket
        tc = N.new("ShaderNodeTexCoord")
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale * 6; nz.inputs["Detail"].default_value = 2
        L.new(tc.outputs["Object"], nz.inputs["Vector"])
        mixv = N.new("ShaderNodeMix"); mixv.data_type = 'VECTOR'; mixv.inputs[0].default_value = 0.25
        L.new(tc.outputs["Object"], mixv.inputs[4])
        sc = N.new("ShaderNodeVectorMath"); sc.operation = 'SCALE'; sc.inputs["Scale"].default_value = 60.0
        L.new(nz.outputs["Color"], sc.inputs[0])
        L.new(sc.outputs[0], mixv.inputs[5])
        vo = N.new("ShaderNodeTexVoronoi"); vo.feature = 'DISTANCE_TO_EDGE'
        vo.inputs["Scale"].default_value = scale
        L.new(mixv.outputs[1], vo.inputs["Vector"])
        rp = N.new("ShaderNodeMapRange")
        rp.inputs["From Min"].default_value = width
        rp.inputs["From Max"].default_value = 0.0
        L.new(vo.outputs["Distance"], rp.inputs["Value"])
        # radial fade
        sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
        cmb = N.new("ShaderNodeCombineXYZ")
        sx = N.new("ShaderNodeMath"); sx.operation = 'SUBTRACT'; sx.inputs[1].default_value = center[0] - ob.location.x
        sy = N.new("ShaderNodeMath"); sy.operation = 'SUBTRACT'; sy.inputs[1].default_value = center[1] - ob.location.y
        L.new(sep.outputs[0], sx.inputs[0]); L.new(sep.outputs[1], sy.inputs[0])
        L.new(sx.outputs[0], cmb.inputs[0]); L.new(sy.outputs[0], cmb.inputs[1])
        ln = N.new("ShaderNodeVectorMath"); ln.operation = 'LENGTH'; L.new(cmb.outputs[0], ln.inputs[0])
        fr = N.new("ShaderNodeMapRange"); fr.interpolation_type = 'SMOOTHSTEP'
        fr.inputs["From Min"].default_value = r1; fr.inputs["From Max"].default_value = r1 * 0.3
        L.new(ln.outputs["Value"], fr.inputs["Value"])
        fac = N.new("ShaderNodeMath"); fac.operation = 'MULTIPLY'
        L.new(rp.outputs["Result"], fac.inputs[0]); L.new(fr.outputs["Result"], fac.inputs[1])
        em = N.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*S.hex_rgb(hexcol), 1)
        em.inputs["Strength"].default_value = strength
        mx = N.new("ShaderNodeMixShader")
        L.new(fac.outputs[0], mx.inputs[0])
        L.new(cur, mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
        L.new(mx.outputs[0], out.inputs["Surface"])


def ring(cx, cy, r, n, start=0.0):
    return [(cx + r * math.cos(math.radians(start + 360 * i / n)), cy + r * math.sin(math.radians(start + 360 * i / n)))
            for i in range(n)]


def out_path(folder, shot):
    return f"{OUT}/{folder}/{folder}_{shot}.png"


def shot_arg(default="A"):
    """Which shot to render: blender ... --python x.py -- B"""
    import sys
    if "--" in sys.argv:
        rest = sys.argv[sys.argv.index("--") + 1:]
        if rest:
            return rest[0]
    return default


def quick():
    """-- A quick  -> low-res preview into the scratchpad."""
    import sys
    return "--" in sys.argv and "quick" in sys.argv[sys.argv.index("--"):]


# ----------------------------------------------------------------------------------------------
# the Wound's crater (shared by 09, 10, 11 so the crater below the isles matches the crater shot)
# ----------------------------------------------------------------------------------------------
def crater_h(R=560.0, D=175.0):
    def h(x, y):
        r = math.hypot(x, y)
        th = math.atan2(y, x)
        rr = r / R
        base = 28 * math.exp(-max(r - R, 0) / 320) - D * max(0.0, 1 - rr ** 3.2)
        rim = 46 * math.exp(-((r - R) / 70) ** 2)
        mound = 26 * math.exp(-(r / 95) ** 2) - 16 * math.exp(-(r / 34) ** 2)
        wall = smoothstep(0.45, 0.97, rr) * (1 - smoothstep(1.0, 1.1, rr))
        terr = wall * 7 * math.sin(r * 0.06 + 3 * noise.noise(Vector((x * 0.004, y * 0.004, 2.0))))
        gully = wall * 9 * noise.noise(Vector((math.cos(th) * 9, math.sin(th) * 9, r * 0.004)))
        big = 14 * noise.noise(Vector((x * 0.0028, y * 0.0028, 0.7)))
        mid = 4.5 * noise.noise(Vector((x * 0.012, y * 0.012, 1.3)))
        fine = 1.4 * noise.noise(Vector((x * 0.05, y * 0.05, 4.1)))
        return base + rim + mound + terr + gully + big + mid + fine
    return h


def wound_below(R=560.0, D=175.0, res=300, far=True, heart=True, glow_rel_strength=1.0, column=True,
                up_energy=2.6e7, crater_size=1700):
    """Build the glowing crater (terrain + cracks + heart light + haze column). Returns (terrain, heart_z)."""
    h = crater_h(R, D)
    if far:
        S.terrain(size=(9000, 9000), res=160, height=lambda x, y: h(x, y) - 2.5, ground="rock_dark", name="FarGround")
    ter = S.terrain(size=(crater_size, crater_size), res=res, height=h, ground="crater", glow="fff1c1", name="CraterGround")
    crater_glow_boost(ter, (0, 0), r0=20, r1=280, inner=8.0 * glow_rel_strength, outer=0.0)
    add_crack_layer(ter, scale=0.0045, width=0.012, strength=6.0 * glow_rel_strength, hexcol="fff1c1", r1=420)
    hz = S.ground_z(0, 0)
    if heart:
        S.load("Monsters/The_Wound/The_Crater_Heart", glow_strength=30)
        S.place("Monsters/The_Wound/The_Crater_Heart", (0, 0, hz - 2), (0, 0, 200), 1.6)
        lamp((0, 0, hz + 22), "fff8e0", 2.5e6, 8, "HeartLight", vol=0.5, shadow=True)
    if up_energy:
        area_light((0, 0, hz + 40), (0, 0, hz + 800), size=260, energy=up_energy, hexcol="fff1c1", name="WoundUpGlow")
    if column:
        glow_volume((0, 0, hz - 10), (280, 280, 1400), "fff1c1", density=0.0015, emission=0.014, fall=2.4,
                    name="HeartColumn", noise_scale=0.006)
    return ter, hz


def heading_rot(rel, front_bone, back_bone, az):
    """rot_z (deg) that points a rigged asset's back->front bone axis toward map azimuth az (deg clockwise from N)."""
    col = S.load(rel)
    arm = next((o for o in col.all_objects if o.type == 'ARMATURE'), None)
    if arm is None:
        return 0.0
    bf = arm.data.bones.get(front_bone)
    bb = arm.data.bones.get(back_bone)
    if bf is None or bb is None:
        print("[heading_rot] bones", [b.name for b in arm.data.bones][:30])
        return 0.0
    v = (arm.matrix_world @ bf.head_local) - (arm.matrix_world @ bb.head_local)
    phi0 = math.degrees(math.atan2(v.y, v.x))
    want = math.degrees(math.atan2(math.cos(math.radians(az)), math.sin(math.radians(az))))
    return want - phi0


def hits_z(rel, x, y, z_from=500.0):
    """All surface heights of an asset (scale 1, unrotated) along a vertical ray at local (x, y), top first."""
    top_z(rel, x, y, z_from)  # builds the BVH
    t = _bvh[rel]
    out, z = [], z_from
    for _ in range(40):
        hit = t.ray_cast(Vector((x, y, z)), Vector((0, 0, -1)))
        if hit[0] is None:
            break
        out.append(round(hit[0].z, 2))
        z = hit[0].z - 0.02
    return out


def light_figure_mat(hexcol="fff1c1", strength=3.0, alpha=0.55, name="LightFigure"):
    """A body made more of light than of matter: emissive, see-through, brighter at the silhouette."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.35
    mr = N.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = alpha * 0.45
    mr.inputs["To Max"].default_value = min(1.0, alpha * 1.6)
    L.new(lw.outputs["Facing"], mr.inputs["Value"])
    em = N.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*S.hex_rgb(hexcol), 1)
    em.inputs["Strength"].default_value = strength
    tr = N.new("ShaderNodeBsdfTransparent")
    mx = N.new("ShaderNodeMixShader")
    L.new(mr.outputs["Result"], mx.inputs[0])
    L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs["Surface"])
    m.blend_method = 'BLEND'
    m.shadow_method = 'NONE'
    m.show_transparent_back = False
    return m


# ----------------------------------------------------------------------------------------------
# one Blender run per location: build everything once, then switch cameras between renders
# ----------------------------------------------------------------------------------------------
FAST = dict(res=(1280, 720), samples=16, vol_tile='16', vol_samples=16)
_moon_objs = []


def moon(cam_loc, energy=1.0):
    """(Re)place the broken moon for this camera (ESE, el 30) and its moonlight; removes the previous one."""
    for o in _moon_objs:
        try:
            bpy.data.objects.remove(o, do_unlink=True)
        except Exception:
            pass
    _moon_objs.clear()
    before = set(bpy.context.scene.objects)
    S.broken_moon(cam_loc=tuple(cam_loc), az=112.5, el=30, distance=5000, scale=23, light_energy=energy)
    _moon_objs.extend(o for o in bpy.context.scene.objects if o not in before)


def set_fog(density):
    w = bpy.context.scene.world
    for n in w.node_tree.nodes:
        if n.type == 'PRINCIPLED_VOLUME':
            n.inputs["Density"].default_value = density


def show(objs, on):
    for o in objs:
        o.hide_render = not on
        o.hide_viewport = not on


class Track:
    """Collect the objects created inside a `with Track() as t:` block (to toggle them per shot)."""
    def __enter__(self):
        self.before = set(bpy.context.scene.objects)
        self.objs = []
        return self

    def __exit__(self, *a):
        self.objs = [o for o in bpy.context.scene.objects if o not in self.before]


def run_shots(folder, specs, c_budget=120.0, t0=None):
    """specs: list of (name, dict(cam, look, lens, exp, moon=None, fog=None, pre=callable)).
    Renders in order with FAST settings; C only if the previous render took under c_budget seconds."""
    import time
    last = None
    for name, sp in specs:
        if name == "C" and last is not None and last > c_budget:
            print("SKIP C (previous render took", round(last, 1), "s)", flush=True)
            continue
        if sp.get("pre"):
            sp["pre"]()
        if sp.get("moon") is not None:
            moon(sp["cam"], sp["moon"])
        if sp.get("fog") is not None:
            set_fog(sp["fog"])
        S.camera(tuple(sp["cam"]), tuple(sp["look"]), lens=sp.get("lens", 24))
        t = time.time()
        S.render(out_path(folder, name), exposure=sp.get("exp", 1.0), bloom=0.1, gtao=sp.get("gtao", 4.0), **FAST)
        last = time.time() - t
        print("RENDER", name, round(last, 1), "total", round(time.time() - (t0 or t), 1), flush=True)
