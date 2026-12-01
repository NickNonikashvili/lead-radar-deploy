"""
Extra scene helpers for location pictures 05-08 (Rootwild, Drowned Coast, Glasslands, Frostbound Reach).
Builds on scene_kit (which is not modified). Import after scene_kit:

    import sys; sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
    from scenes import scene_kit as S
    from scenes.locations import lockit_0508 as K
"""
import bpy, bmesh, math, random, os, sys
from mathutils import Vector, Matrix, Euler, noise
from scenes import scene_kit as S

OUT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs"

# ----------------------------------------------------------------------------------------------
# World layout (WORLD_LAYOUT.md): map positions in studs, x east, y north
# ----------------------------------------------------------------------------------------------
MAP = {
    "kindle": (0, 0), "wound": (0, 7500), "old_babel": (-3500, 1200), "rootwild": (3800, 800),
    "world_tree": (4200, 1200), "coast": (-6500, -500), "glasslands": (4500, 6000), "frostbound": (-4500, 6500),
}
MOON_AZ = 112.5


def bearing(frm, to):
    """Compass azimuth (deg clockwise from north) from map point frm to map point to."""
    a, b = MAP.get(frm, frm), MAP.get(to, to)
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def az_vec(az, el=0.0):
    return Vector((math.sin(math.radians(az)) * math.cos(math.radians(el)),
                   math.cos(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(el))))


def az_point(origin, az, dist, z=None):
    d = az_vec(az)
    return (origin[0] + d.x * dist, origin[1] + d.y * dist, origin[2] if z is None else z)


def view_az(cam, look):
    return math.degrees(math.atan2(look[0] - cam[0], look[1] - cam[1])) % 360


def rel(cam, look, daz, dist):
    """Map (x, y) at azimuth (camera heading + daz) and distance dist from the camera."""
    p = az_point(cam, view_az(cam, look) + daz, dist)
    return p[0], p[1]


def rot2(x, y, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return x * c - y * s, x * s + y * c


def args():
    """Shots requested on the command line after '--' (default: A B C)."""
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return [x.upper() for x in a] or ["A", "B", "C"]


# ----------------------------------------------------------------------------------------------
# Noise
# ----------------------------------------------------------------------------------------------
def n2(x, y, sc, seed=0.0):
    return noise.noise(Vector((x * sc, y * sc, seed)))


def fbm(x, y, sc, octaves=4, seed=0.0):
    return noise.fractal(Vector((x * sc, y * sc, seed)), 0.5, 2.0, octaves, noise_basis='PERLIN_NEW')


def ridged(x, y, sc, octaves=6, seed=0.0):
    return noise.ridged_multi_fractal(Vector((x * sc, y * sc, seed)), 1.0, 2.1, octaves, 1.0, 2.0,
                                      noise_basis='PERLIN_NEW')


def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


# ----------------------------------------------------------------------------------------------
# Terrain / meshes
# ----------------------------------------------------------------------------------------------
def terrain_mesh(size, res, height, mat=None, loc=(0, 0, 0), name="FarTerrain"):
    """Like S.terrain but does NOT change S.ground_z (use for far backdrops)."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=res, y_segments=res, size=0.5)
    for v in bm.verts:
        v.co.x = v.co.x * size[0] + loc[0]
        v.co.y = v.co.y * size[1] + loc[1]
        v.co.z = height(v.co.x, v.co.y) + loc[2]
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if mat:
        ob.data.materials.append(mat)
    return ob


def ground_mat(preset, rough=None, bump=None, glow=None, macro=0.004, mid=0.05, cols=None, name=None):
    cols0, r0, b0 = S.GROUNDS[preset] if preset in S.GROUNDS else (cols, 0.9, 0.4)
    return S._ground_mat(name or preset, cols or cols0, r0 if rough is None else rough, b0 if bump is None else bump,
                         glow, macro, mid)


def assign(ob, mat):
    ob.data.materials.clear()
    ob.data.materials.append(mat)
    return ob


def ribbon_on_ground(points, width, mat, lift=0.25, name="Road", step=4.0):
    """A strip draped on S.ground_z along a polyline of (x, y)."""
    pts = []
    for (x0, y0), (x1, y1) in zip(points[:-1], points[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(L / step))
        for i in range(n):
            t = i / n
            pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    pts.append(points[-1])
    bm = bmesh.new()
    rows = []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        row = []
        for k in (-1, -0.5, 0, 0.5, 1):
            px, py = x + nx * width * 0.5 * k, y + ny * width * 0.5 * k
            row.append(bm.verts.new((px, py, S.ground_z(px, py) + lift)))
        rows.append(row)
    for r0, r1 in zip(rows[:-1], rows[1:]):
        for j in range(4):
            bm.faces.new((r0[j], r0[j + 1], r1[j + 1], r1[j]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(mat)
    return ob


# ----------------------------------------------------------------------------------------------
# Atmosphere
# ----------------------------------------------------------------------------------------------
def shadows(max_dist=1500.0, count=4, exponent=0.75):
    for l in bpy.data.lights:
        if l.type == 'SUN':
            l.shadow_cascade_max_distance = max_dist
            l.shadow_cascade_count = count
            l.shadow_cascade_exponent = exponent
            l.shadow_cascade_fade = 0.1
            l.use_contact_shadow = True


def atmosphere(cam, wound_az, fog=0.0005, fog_hex="8d95a3", fog_end=5000, zenith="06070b", horizon="262b35",
               glow=1.2, glow_width=0.22, moon_el=30.0, moon_scale=14.0, moon_glow=2.5, moon_energy=2.4,
               moon_dist=3000.0, wound_light=0.12, fill=0.08, sky_strength=1.0, shadow_dist=1500.0):
    """Night sky with the Wound glow in its true map direction, fog, the broken moon in the ESE,
    a faint white-gold light from the Wound and a weak cold sky fill."""
    S.night_sky(zenith=zenith, horizon=horizon, glow_dir=tuple(az_vec(wound_az)[:2]), glow_hex="fff1c1",
                glow_strength=glow, glow_width=glow_width, strength=sky_strength)
    if fog:
        S.fog(fog, fog_hex, 0.35, fog_end)
    S.broken_moon(cam_loc=cam, az=MOON_AZ, el=moon_el, distance=moon_dist, scale=moon_scale, glow=moon_glow,
                  light=True, light_energy=moon_energy)
    if wound_light:
        S.sun(wound_az, 6, wound_light, "ffe9b8", 3.0, name="WoundLight")
    if fill:
        S.sun((MOON_AZ + 180) % 360, 55, fill, "7d8aa6", 10.0, name="SkyFill")
    shadows(shadow_dist)


def mist(center, size, z0, height, density=0.004, hexcol="9aa3b0", falloff=2.0, name="Mist", anisotropy=0.2,
         noise_scale=0.004, noise_amt=0.6):
    """Height-limited ground mist: a volume box whose density fades toward its top, broken up by noise."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(center[0], center[1], z0 + height / 2))
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (size[0], size[1], height)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    vol = N.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*S.hex_rgb(hexcol), 1)
    vol.inputs["Anisotropy"].default_value = anisotropy
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])
    inv = N.new("ShaderNodeMath")
    inv.operation = 'SUBTRACT'
    inv.inputs[0].default_value = 1.0
    L.new(sep.outputs["Z"], inv.inputs[1])
    pw = N.new("ShaderNodeMath")
    pw.operation = 'POWER'
    L.new(inv.outputs[0], pw.inputs[0])
    pw.inputs[1].default_value = falloff
    nz = N.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.0
    nz.inputs["Detail"].default_value = 3
    mapn = N.new("ShaderNodeMapping")
    mapn.inputs["Scale"].default_value = (noise_scale, noise_scale, noise_scale * 2.5)
    L.new(tc.outputs["Object"], mapn.inputs[0])
    # object coords are scaled by the box; use world position instead
    geo = N.new("ShaderNodeNewGeometry")
    L.new(geo.outputs["Position"], mapn.inputs[0])
    L.new(mapn.outputs[0], nz.inputs["Vector"])
    nr = N.new("ShaderNodeMapRange")
    nr.inputs[1].default_value = 0.3
    nr.inputs[2].default_value = 0.7
    nr.inputs[3].default_value = 1.0 - noise_amt
    nr.inputs[4].default_value = 1.0
    L.new(nz.outputs["Fac"], nr.inputs[0])
    mul = N.new("ShaderNodeMath")
    mul.operation = 'MULTIPLY'
    L.new(pw.outputs[0], mul.inputs[0])
    L.new(nr.outputs[0], mul.inputs[1])
    mul2 = N.new("ShaderNodeMath")
    mul2.operation = 'MULTIPLY'
    L.new(mul.outputs[0], mul2.inputs[0])
    mul2.inputs[1].default_value = density
    L.new(mul2.outputs[0], vol.inputs["Density"])
    L.new(vol.outputs[0], out.inputs["Volume"])
    ob.data.materials.append(m)
    ob.visible_shadow = False
    return ob


def _emit_alpha_material(name, build):
    """build(N, L, tc) -> (color_socket, strength_socket_or_value, alpha_socket)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    tc = N.new("ShaderNodeTexCoord")
    col, strength, alpha = build(N, L, tc)
    em = N.new("ShaderNodeEmission")
    if isinstance(col, tuple):
        em.inputs["Color"].default_value = col
    else:
        L.new(col, em.inputs["Color"])
    if isinstance(strength, (int, float)):
        em.inputs["Strength"].default_value = strength
    else:
        L.new(strength, em.inputs["Strength"])
    tr = N.new("ShaderNodeBsdfTransparent")
    mx = N.new("ShaderNodeMixShader")
    if isinstance(alpha, (int, float)):
        mx.inputs[0].default_value = alpha
    else:
        L.new(alpha, mx.inputs[0])
    L.new(tr.outputs[0], mx.inputs[1])
    L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs["Surface"])
    m.blend_method = 'BLEND'
    m.shadow_method = 'NONE'
    m.use_backface_culling = False
    try:
        m.show_transparent_back = True
    except Exception:
        pass
    return m


def _math(N, L, op, a, b=None, clamp=False):
    n = N.new("ShaderNodeMath")
    n.operation = op
    n.use_clamp = clamp
    for i, v in enumerate((a, b)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            L.new(v, n.inputs[i])
    return n.outputs[0]


def _ramp(N, L, fac, stops):
    r = N.new("ShaderNodeValToRGB")
    e = r.color_ramp.elements
    while len(e) < len(stops):
        e.new(0.5)
    for el, (p, c) in zip(e, stops):
        el.position = p
        el.color = c if len(c) == 4 else (*c, 1)
    L.new(fac, r.inputs[0])
    return r.outputs[0]


def _quad(name, center, normal_to, w, h, up=(0, 0, 1)):
    """A w x h plane centred at center, facing the point normal_to, uv 0..1."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [],
                   [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = center
    d = Vector(normal_to) - Vector(center)
    d.z = 0
    ob.rotation_euler = (0, 0, math.atan2(d.y, d.x) - math.pi / 2)  # plane normal -Y -> faces target
    ob.rotation_euler.z += math.pi
    ob.visible_shadow = False
    return ob


def glow_card(cam, az, dist=5000.0, width=6000.0, height=1400.0, z=None, hexcol="fff1c1", strength=3.0,
              falloff_up=2.6, name="WoundGlow"):
    """Soft white-gold glow rising from behind the horizon in direction az (the Wound)."""
    c = az_point(cam, az, dist, (z if z is not None else 0.0) + height * 0.5)
    ob = _quad(name, c, cam, width, height)

    def build(N, L, tc):
        sep = N.new("ShaderNodeSeparateXYZ")
        L.new(tc.outputs["UV"], sep.inputs[0])
        u = _math(N, L, 'ABSOLUTE', _math(N, L, 'SUBTRACT', sep.outputs["X"], 0.5))
        hx = _math(N, L, 'POWER', _math(N, L, 'SUBTRACT', 1.0, _math(N, L, 'MULTIPLY', u, 2.0), True), 1.6)
        vy = _math(N, L, 'POWER', _math(N, L, 'SUBTRACT', 1.0, sep.outputs["Y"], True), falloff_up)
        a = _math(N, L, 'MULTIPLY', hx, vy)
        return (*S.hex_rgb(hexcol), 1), strength, a
    ob.data.materials.append(_emit_alpha_material(name, build))
    return ob


def aurora(path_pts, base_z, height, seed=1, strength=2.5, colors=("6bffc8", "a8ffd8", "c9d6ff"), segs=160,
           name="Aurora", ray_scale=40.0, alpha=0.9):
    """Aurora curtain along a list of (x, y) control points (Catmull-Rom), from base_z up by height."""
    rnd = random.Random(seed)
    P = [Vector((p[0], p[1], 0)) for p in path_pts]

    def cr(t):
        n = len(P) - 1
        f = t * n
        i = min(int(f), n - 1)
        u = f - i
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n)]
        return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u +
                      (-p0 + 3 * p1 - 3 * p2 + p3) * u * u * u)
    verts, faces, uvs = [], [], []
    for i in range(segs + 1):
        t = i / segs
        p = cr(t)
        hh = height * (0.75 + 0.35 * noise.noise(Vector((t * 6, seed, 0.5))))
        bz = base_z + height * 0.08 * noise.noise(Vector((t * 9, seed, 2.5)))
        verts += [(p.x, p.y, bz), (p.x, p.y, bz + hh)]
        uvs += [(t, 0), (t, 1)]
        if i:
            a = 2 * (i - 1)
            faces.append((a, a + 2, a + 3, a + 1))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new()
    for poly in me.polygons:
        for li in poly.loop_indices:
            uv.data[li].uv = uvs[me.loops[li].vertex_index]
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.visible_shadow = False
    c0, c1, c2 = (S.hex_rgb(c) for c in colors)

    def build(N, L, tc):
        sep = N.new("ShaderNodeSeparateXYZ")
        L.new(tc.outputs["UV"], sep.inputs[0])
        u, v = sep.outputs["X"], sep.outputs["Y"]
        col = _ramp(N, L, v, [(0.0, (*c0, 1)), (0.35, (*c1, 1)), (1.0, (*c2, 1))])
        # vertical rays
        cm = N.new("ShaderNodeCombineXYZ")
        L.new(_math(N, L, 'MULTIPLY', u, ray_scale), cm.inputs[0])
        L.new(_math(N, L, 'MULTIPLY', v, 0.4), cm.inputs[1])
        nz = N.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 1.0
        nz.inputs["Detail"].default_value = 2
        L.new(cm.outputs[0], nz.inputs["Vector"])
        rays = _ramp(N, L, nz.outputs["Fac"], [(0.35, (0.15, 0.15, 0.15, 1)), (0.7, (1, 1, 1, 1))])
        bot = _math(N, L, 'MULTIPLY', _math(N, L, 'MINIMUM', _math(N, L, 'MULTIPLY', v, 12.0), 1.0),
                    _math(N, L, 'POWER', _math(N, L, 'SUBTRACT', 1.0, v, True), 1.8))
        ends = _math(N, L, 'POWER', _math(N, L, 'SINE', _math(N, L, 'MULTIPLY', u, math.pi)), 0.6)
        a = _math(N, L, 'MULTIPLY', _math(N, L, 'MULTIPLY', bot, ends), alpha)
        rr = N.new("ShaderNodeSeparateColor")
        L.new(rays, rr.inputs[0])
        a = _math(N, L, 'MULTIPLY', a, rr.outputs[0])
        return col, strength, a
    ob.data.materials.append(_emit_alpha_material(name, build))
    return ob


def streaks(cam, look_at, count=4000, near=4.0, far=160.0, fov=80.0, length=(2.0, 5.0), width=0.05,
            tilt=(0.0, 0.15), hexcol="dfe8ff", strength=1.2, alpha=0.5, seed=7, name="Streaks", flake=False,
            zmin=None, zmax=None):
    """Falling rain/glass-rain streaks (or snow/ash flakes) in the camera frustum."""
    rnd = random.Random(seed)
    cv = Vector(cam)
    fwd = (Vector(look_at) - cv).normalized()
    right = fwd.cross(Vector((0, 0, 1))).normalized()
    up = right.cross(fwd).normalized()
    verts, faces = [], []
    half = math.tan(math.radians(fov / 2))
    for i in range(count):
        d = near + (far - near) * (rnd.random() ** 1.6)
        x = rnd.uniform(-1.1, 1.1) * half * d
        y = rnd.uniform(-0.75, 0.75) * half * d
        p = cv + fwd * d + right * x + up * y
        if zmin is not None and p.z < zmin:
            continue
        if zmax is not None and p.z > zmax:
            continue
        if flake:
            s = rnd.uniform(*length)
            a1, a2 = right * s, Vector((0, 0, s))
            b = len(verts)
            verts += [tuple(p - a1 - a2), tuple(p + a1 - a2), tuple(p + a1 + a2), tuple(p - a1 + a2)]
        else:
            L_ = rnd.uniform(*length)
            dirv = Vector((rnd.uniform(*tilt), rnd.uniform(*tilt) * 0.3, -1)).normalized()
            w = right * width * (0.6 + d / far)
            b = len(verts)
            verts += [tuple(p - w), tuple(p + w), tuple(p + w + dirv * L_), tuple(p - w + dirv * L_)]
        faces.append((b, b + 1, b + 2, b + 3))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new()
    for poly in me.polygons:
        for k, li in enumerate(poly.loop_indices):
            uv.data[li].uv = [(0, 0), (1, 0), (1, 1), (0, 1)][k]
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.visible_shadow = False

    def build(N, L, tc):
        sep = N.new("ShaderNodeSeparateXYZ")
        L.new(tc.outputs["UV"], sep.inputs[0])
        if flake:
            dx = _math(N, L, 'SUBTRACT', sep.outputs["X"], 0.5)
            dy = _math(N, L, 'SUBTRACT', sep.outputs["Y"], 0.5)
            r = _math(N, L, 'SQRT', _math(N, L, 'ADD', _math(N, L, 'MULTIPLY', dx, dx), _math(N, L, 'MULTIPLY', dy, dy)))
            a = _math(N, L, 'MULTIPLY', _math(N, L, 'SUBTRACT', 1.0, _math(N, L, 'MULTIPLY', r, 2.0), True), alpha)
        else:
            a = _math(N, L, 'MULTIPLY', _math(N, L, 'SINE', _math(N, L, 'MULTIPLY', sep.outputs["Y"], math.pi)),
                      alpha)
        return (*S.hex_rgb(hexcol), 1), strength, a
    ob.data.materials.append(_emit_alpha_material(name, build))
    return ob


def ghost(rel, loc, rot=(0, 0, 0), scale=1.0, hexcol="ffd9a0", strength=0.6, alpha=0.25, name="Mirage",
          fade_z=None):
    """A translucent emissive copy of an asset (mirages, Fable apparitions)."""
    col = S.load(rel)

    def build(N, L, tc):
        a = alpha
        if fade_z is not None:
            geo = N.new("ShaderNodeNewGeometry")
            sep = N.new("ShaderNodeSeparateXYZ")
            L.new(geo.outputs["Position"], sep.inputs[0])
            f = _math(N, L, 'DIVIDE', _math(N, L, 'SUBTRACT', sep.outputs["Z"], fade_z[0]), fade_z[1] - fade_z[0])
            a = _math(N, L, 'MULTIPLY', _math(N, L, 'MINIMUM', _math(N, L, 'MAXIMUM', f, 0.0), 1.0), alpha)
        return (*S.hex_rgb(hexcol), 1), strength, a
    m = _emit_alpha_material(name, build)
    parent = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(parent)
    parent.location = loc
    parent.rotation_euler = [math.radians(a) for a in rot]
    parent.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    for o in col.objects:
        if o.type != 'MESH':
            continue
        c = o.copy()
        c.data = o.data
        bpy.context.scene.collection.objects.link(c)
        c.parent = parent
        for i in range(len(c.material_slots)):
            c.material_slots[i].link = 'OBJECT'
            c.material_slots[i].material = m
        c.visible_shadow = False
    return parent


def recolor(rel, mesh_hex=None, emit=None, strength=None, rough=None):
    """Tweak an already-loaded asset's materials (affects every instance of it)."""
    col = S.load(rel)
    for o in col.objects:
        if o.type != 'MESH':
            continue
        for m in o.data.materials:
            if not (m and m.use_nodes):
                continue
            b = m.node_tree.nodes.get("Principled BSDF")
            if not b:
                continue
            if emit is not None and "_Glow" in o.name:
                b.inputs["Emission Color"].default_value = (*S.hex_rgb(emit), 1)
                b.inputs["Base Color"].default_value = (*S.hex_rgb(emit), 1)
            if strength is not None and "_Glow" in o.name:
                b.inputs["Emission Strength"].default_value = strength
            if rough is not None and "_Glow" not in o.name:
                for l in list(b.inputs["Roughness"].links):
                    m.node_tree.links.remove(l)
                b.inputs["Roughness"].default_value = rough


# ----------------------------------------------------------------------------------------------
# LOD: decimated in-memory copies of heavy assets for mid/far instances (models on disk untouched)
# ----------------------------------------------------------------------------------------------
_LOD = {}


def new_scene():
    """S.new_scene() plus a reset of this module's caches."""
    _LOD.clear()
    return S.new_scene()


def lod_col(rel, ratio):
    key = (rel, round(ratio, 3))
    if key in _LOD:
        return _LOD[key]
    src = S.load(rel)
    col = bpy.data.collections.new(f"LOD{int(ratio * 100)}_" + os.path.basename(rel))
    bpy.data.collections["_LIB"].children.link(col)
    for o in src.objects:
        if o.type != 'MESH':
            continue
        c = o.copy()
        c.data = o.data.copy()
        col.objects.link(c)
        if "_Glow" not in o.name and len(c.data.polygons) > 400:
            bm = bmesh.new()
            bm.from_mesh(c.data)
            bm.to_mesh(c.data)
            bm.free()
            mod = c.modifiers.new("dec", 'DECIMATE')
            mod.ratio = ratio
            mod.use_collapse_triangulate = True
            sc = bpy.context.scene.collection
            sc.objects.link(c)                      # the library is excluded from the view layer: evaluate here
            bpy.context.view_layer.update()
            dg = bpy.context.evaluated_depsgraph_get()
            ev = c.evaluated_get(dg)
            me = bpy.data.meshes.new_from_object(ev)
            sc.objects.unlink(c)
            c.modifiers.clear()
            old = c.data
            c.data = me
            bpy.data.meshes.remove(old)
    _LOD[key] = col
    return col


def P(rel, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, dec=1.0, name=None):
    """S.place with optional decimation (dec < 1 uses a decimated copy)."""
    if dec >= 0.999:
        return S.place(rel, loc, rot, scale, name)
    col = lod_col(rel, dec)
    inst = bpy.data.objects.new(name or os.path.basename(rel), None)
    inst.instance_type = 'COLLECTION'
    inst.instance_collection = col
    bpy.context.scene.collection.objects.link(inst)
    inst.location = loc
    inst.rotation_euler = [math.radians(a) for a in rot]
    inst.scale = (scale, scale, scale) if isinstance(scale, (int, float)) else scale
    return inst


def dec_for(d, near=450.0, mid=1300.0):
    """Decimation ratio by camera distance."""
    return 1.0 if d < near else (0.22 if d < mid else 0.07)


# ----------------------------------------------------------------------------------------------
# Kit assemblies
# ----------------------------------------------------------------------------------------------
RW = "Environment/Rootwild/"
SKY = "Environment/Skyscrapers/"


def giant_tree(x, y, sections=5, s=1.4, rot=0.0, z=None, sink=3.0, branches=(), crown=True, canopy=1.0,
               seed=0, hang=True, fungus=True, lod=0, dec=1.0):
    """Stacked Rootwild giant tree: root flare + trunk sections (+branch sections) + crown fork + leaf masses.
    branches: list of (section_index, az_deg) -> a Section_B with a Branch_Platform at that height.
    Returns dict with top z and branch tip positions."""
    rnd = random.Random(seed)

    def Pd(*a):
        return P(*a, dec=dec)
    z0 = (S.ground_z(x, y) if z is None else z) - sink * s
    Pd(RW + "Rootwild_Giant_Trunk_Root_Flare", (x, y, z0), (0, 0, rot), s)
    zc = z0 + 30 * s
    bdict = dict(branches)
    tips = []
    for i in range(sections):
        if i in bdict:
            az = bdict[i]
            Pd(RW + "Rootwild_Giant_Trunk_Section_B_Branch", (x, y, zc), (0, 0, az), s)
            ox, oy = rot2(15 * s, 0, az)
            Pd(RW + "Rootwild_Branch_Platform", (x + ox, y + oy, zc + 24 * s), (6, 0, az - 90), s * 1.1)
            tx, ty = rot2(15 * s + 44 * s * 1.1, 0, az)
            tips.append((x + tx, y + ty, zc + 24 * s))
            if canopy:
                Pd(RW + "World_Tree_Canopy_Cluster", (x + tx * 0.98, y + ty * 0.98, zc + 26 * s),
                        (0, 0, rnd.uniform(0, 360)), s * canopy * rnd.uniform(1.0, 1.4))
            if hang:
                for k in range(2):
                    f = rnd.uniform(0.45, 0.85)
                    hx, hy = rot2(15 * s + 44 * s * 1.1 * f, rnd.uniform(-3, 3) * s, az)
                    Pd(RW + rnd.choice(["Rootwild_Hanging_Roots", "Rootwild_Hanging_Vines"]),
                            (x + hx, y + hy, zc + 24 * s - 2 * s), (0, 0, az + rnd.uniform(-20, 20)),
                            s * rnd.uniform(0.9, 1.3))
        else:
            Pd(RW + "Rootwild_Giant_Trunk_Section_A", (x, y, zc), (0, 0, rot), s)
            if fungus and rnd.random() < 0.35:
                a = rnd.uniform(0, 360)
                fx, fy = rot2(0, -9.6 * s, a)
                Pd(RW + "Rootwild_Fungus_Shelf_Cluster", (x + fx, y + fy, zc + rnd.uniform(4, 24) * s),
                        (0, 0, a), s * 0.9)
        zc += 36 * s
    top = zc
    if crown:
        Pd(RW + "Rootwild_Giant_Trunk_Crown_Fork", (x, y, zc), (0, 0, rot), s)
        if canopy:
            cs = s * canopy
            Pd(RW + "World_Tree_Canopy_Cluster", (x, y, zc + 36 * s), (0, 0, rnd.uniform(0, 360)),
                    cs * (2.4 if lod < 2 else 3.0))
            n = (6, 4, 2)[lod]
            for k in range(n):
                a = rot + k * 360 / n + rnd.uniform(-15, 15)
                if lod == 0:
                    bx, by = rot2(0, 4 * s, a)
                    Pd(RW + "World_Tree_Crown_Bough", (x + bx, y + by, zc + rnd.uniform(10, 26) * s),
                            (rnd.uniform(-2, 14), 0, a), cs * rnd.uniform(1.05, 1.35))
                r = rnd.uniform(34, 50) * s
                cx, cy = rot2(0, r, a + rnd.uniform(-12, 12))
                Pd(RW + "World_Tree_Canopy_Cluster", (x + cx, y + cy, zc + rnd.uniform(18, 34) * s),
                        (0, 0, rnd.uniform(0, 360)), cs * rnd.uniform(1.7, 2.3) * (1.0 if lod == 0 else 1.25))
            top = zc + 56 * s
    return {"top": top, "tips": tips, "base": z0}


def world_tree(x, y, s=3.0, sections=6, seed=11, rot=0.0, dec=1.0):
    rnd = random.Random(seed)

    def Pd(*a):
        return P(*a, dec=dec)
    z0 = S.ground_z(x, y) - 2 * s
    Pd(RW + "World_Tree_Root_Base", (x, y, z0), (0, 0, rot), s)
    for k in range(8):
        a = rot + k * 45 + rnd.uniform(-8, 8)
        gx, gy = rot2(0, 14 * s, a)
        Pd(RW + "World_Tree_Great_Root", (x + gx, y + gy, S.ground_z(x + gx, y + gy) - 1.5 * s), (0, 0, a),
                s * rnd.uniform(0.95, 1.25))
    zc = z0 + 26 * s
    for i in range(sections):
        Pd(RW + "World_Tree_Trunk_Section", (x, y, zc), (0, 0, rot + 24 * (i + 1)), s)
        if i == 1:
            for a in (40, 200):
                bx, by = rot2(0, 13 * s, a)
                Pd(RW + "World_Tree_Lowest_Branch", (x + bx, y + by, zc + 18 * s), (-8, 0, a), s * 1.3)
        zc += 36 * s
    # crown: rings of boughs + leaf masses
    for ring, (zoff, n, sc, tilt) in enumerate([(-30, 9, 1.6, -4), (0, 8, 1.45, 12), (25, 6, 1.2, 28)]):
        for k in range(n):
            a = rot + k * 360 / n + ring * 17 + rnd.uniform(-10, 10)
            bx, by = rot2(0, 10 * s, a)
            Pd(RW + "World_Tree_Crown_Bough", (x + bx, y + by, zc + zoff * s / 3 * 2),
                    (tilt + rnd.uniform(-6, 6), 0, a), s * sc)
    for k in range(22):
        a = rnd.uniform(0, 360)
        r = rnd.uniform(0.25, 1.0) ** 0.5 * 70 * s / 3 * 2.2
        cx, cy = rot2(0, r, a)
        zz = zc + rnd.uniform(0, 70) * s / 3 * 2 + (1 - r / (70 * s / 3 * 2.2)) * 30 * s / 3
        Pd(RW + "World_Tree_Canopy_Cluster", (x + cx, y + cy, zz), (0, 0, rnd.uniform(0, 360)),
                s * rnd.uniform(1.6, 2.4))
    return zc


def path_tiles(start, heading, turns, step=40.0):
    """Highway tile centres: start (x, y), heading az (deg), turns = per-tile heading change list."""
    x, y = start
    h = heading
    out = []
    for t in turns:
        h0 = h
        h += t
        hm = (h0 + h) / 2
        x += math.sin(math.radians(hm)) * step / 2
        y += math.cos(math.radians(hm)) * step / 2
        out.append((x, y, h))
        x += math.sin(math.radians(h)) * step / 2
        y += math.cos(math.radians(h)) * step / 2
    return out


def tower(style, x, y, mids, rot=0.0, z=None, top="Top_Broken", base=True, mid_kinds=("Mid_Intact",), seed=0,
          sink=0.0, tilt=(0, 0), scale=1.0):
    """Modular skyscraper stack: Sky_<style>_Base + mids + top (snap height 26)."""
    rnd = random.Random(seed)
    zc = (S.ground_z(x, y) if z is None else z) - sink
    objs = []
    if base:
        objs.append(S.place(SKY + f"Sky_{style}_Base", (x, y, zc), (tilt[0], tilt[1], rot), scale))
        zc += 26 * scale
    for i in range(mids):
        k = rnd.choice(mid_kinds)
        objs.append(S.place(SKY + f"Sky_{style}_{k}", (x, y, zc), (tilt[0], tilt[1], rot), scale))
        zc += 26 * scale
    if top:
        objs.append(S.place(SKY + f"Sky_{style}_{top}", (x, y, zc), (tilt[0], tilt[1], rot), scale))
    return zc


def skyfall_isles(cam, az, dist=4500.0, spread=14.0, count=7, el=(2.5, 7.0), scale=(5.0, 11.0), seed=3):
    """Dark debris islands floating above the Wound, seen from far away in direction az."""
    rnd = random.Random(seed)
    kinds = ["Environment/Skyfall_Isles/Skyfall_Floating_Isle_Large", "Environment/Skyfall_Isles/Skyfall_Floating_Isle_Medium",
             "Environment/Skyfall_Isles/Skyfall_Floating_Isle_Small", "Environment/Skyfall_Isles/Skyfall_Floating_Road_Chunk"]
    for i in range(count):
        a = az + rnd.uniform(-spread, spread)
        d = dist * rnd.uniform(0.85, 1.15)
        e = rnd.uniform(*el)
        p = Vector(cam) + az_vec(a, e) * d
        S.place(rnd.choice(kinds), tuple(p), (rnd.uniform(-10, 10), rnd.uniform(-10, 10), rnd.uniform(0, 360)),
                rnd.uniform(*scale))


def in_view(cam, look, lens, x, y, margin=12.0, maxd=1e9, mind=0.0):
    """Horizontal frustum test (with margin in degrees) for culling scenery per shot."""
    dx, dy = x - cam[0], y - cam[1]
    d = math.hypot(dx, dy)
    if d > maxd or d < mind:
        return False
    if d < 60:
        return True
    fx, fy = look[0] - cam[0], look[1] - cam[1]
    a = math.degrees(math.atan2(dx, dy) - math.atan2(fx, fy))
    a = (a + 180) % 360 - 180
    return abs(a) < math.degrees(math.atan(18.0 / lens)) + margin


def monster(region, name, x, y, rot=0.0, scale=1.0, z=None, lamp=0.0, lamp_hex=None, lamp_z=3.0):
    rel = f"Monsters/{region}/{name}"
    zz = S.ground_z(x, y) if z is None else z
    o = S.place(rel, (x, y, zz), (0, 0, rot), scale)
    if lamp:
        S.lamp((x, y, zz + lamp_z * scale), lamp_hex or "ffd27a", lamp, 1.0)
    return o


def lights_cheap(keep=("Moonlight",)):
    """llvmpipe-friendly lights: only the moon casts (cascaded) shadows; point lights get no cube shadows and a
    cutoff distance from their energy."""
    for o in bpy.context.scene.objects:
        if o.type != 'LIGHT':
            continue
        l = o.data
        if any(o.name.startswith(k) for k in keep) or "KeepShadow" in o.name:
            continue
        l.use_shadow = False
        if l.type in ('POINT', 'SPOT'):
            l.use_custom_distance = True
            l.cutoff_distance = max(15.0, min(160.0, (l.energy ** 0.5) * 0.9))


def stats():
    """Print instance and triangle counts (per asset) of the current scene."""
    tri = {}
    for col in bpy.data.collections:
        if col.name.startswith("LIB_") or col.name.startswith("LOD"):
            tri[col.name] = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in col.objects if o.type == 'MESH')
    use = {}
    other = 0
    for o in bpy.context.scene.objects:
        if o.instance_type == 'COLLECTION' and o.instance_collection:
            n = o.instance_collection.name
            use[n] = use.get(n, 0) + 1
        elif o.type == 'MESH':
            other += sum(len(p.vertices) - 2 for p in o.data.polygons)
    tot = sum(tri[n] * c for n, c in use.items())
    print(f"[STATS] instances {sum(use.values())}  instanced tris {tot / 1e6:.1f}M  other mesh tris {other / 1e6:.2f}M")
    for n, c in sorted(use.items(), key=lambda kv: -tri[kv[0]] * kv[1])[:15]:
        print(f"[STATS]   {n:50s} x{c:4d}  {tri[n] * c / 1e6:6.2f}M")


PREVIEW_DIR = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/locart2"


def render(path, shot, exposure=1.2, bloom=0.08, samples=16, res=(1280, 720)):
    """Render per the lead's fast settings: 1280x720, 16 samples, coarse volumetrics (tile 16, 16 samples).
    With env LOCKIT_PREVIEW=1 renders a quick 640x360 preview to the scratchpad instead."""
    import time
    t = time.time()
    lights_cheap()
    if os.environ.get("LOCKIT_STATS"):
        stats()
        return
    if os.environ.get("LOCKIT_PREVIEW"):
        path = os.path.join(PREVIEW_DIR, "prev_" + os.path.basename(path))
        res, samples = (640, 360), 8
    S.render(path, res=res, samples=samples, exposure=exposure, bloom=bloom, vol_tile='16', vol_samples=16)
    print(f"[LOCKIT] shot {shot} rendered in {time.time() - t:.0f}s")


class Views:
    """Several cameras sharing one scene build: culling and LOD use the union / nearest camera."""
    def __init__(self, views):
        self.v = views                      # list of (cam, look, lens)

    def vis(self, x, y, m=14, md=3000):
        return any(in_view(c, l, ln, x, y, m, md) for c, l, ln in self.v)

    def dist(self, x, y):
        return min(math.hypot(x - c[0], y - c[1]) for c, l, ln in self.v)


def rig_begin():
    """Remember existing objects; everything created until rig_end() goes into a camera-relative sky rig."""
    return set(bpy.context.scene.objects)


def rig_end(before, name="SkyRig"):
    rig = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(rig)
    for o in bpy.context.scene.objects:
        if any(c.name.startswith(("LIB_", "LOD", "_LIB")) for c in o.users_collection):
            continue                          # asset library sources (instanced), never move these
        if o not in before and o is not rig and o.parent is None and o.type != 'LIGHT':
            o.parent = rig
    return rig


def shot_only(objs_by_shot, shot):
    """Show only this shot's camera-local objects (rain/snow/ash streaks)."""
    for k, objs in objs_by_shot.items():
        for o in objs:
            o.hide_render = (k != shot)
