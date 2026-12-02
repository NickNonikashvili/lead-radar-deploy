"""
AFTERSKY scene kit: compose location design pictures in Blender from the real asset pack.

    import sys; sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
    from scenes import scene_kit as S
    S.new_scene()
    S.terrain(size=(3000, 3000), res=200, height=lambda x, y: ..., ground="ash_ground")
    S.place("Environment/Graveyard_of_Trucks/Bus_On_Side", (10, 20, S.ground_z(10, 20)), rot=(0, 0, 35))
    S.night_sky(); S.broken_moon(cam_loc=(0, -60, 8)); S.fog(0.0012)
    S.camera((0, -60, 8), look_at=(0, 200, 20), lens=24)
    S.render(".../Location_Designs/01_Graveyard_of_Trucks/01_Graveyard_of_Trucks_A.png")

Run:  xvfb-run -a blender -b --factory-startup --python your_scene.py
Coordinates: Blender X = east, Y = north, Z = up, 1 unit = 1 stud. Asset paths are folders relative to
AFTERSKY_Assets (e.g. "Environment/Kindle/The_Lantern"); the FBX + PBR textures inside are used directly.
"""
import bpy, bmesh, math, os, json, random
from mathutils import Vector, Matrix, Euler

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"
_cache = {}
_HEIGHT = [lambda x, y: 0.0]
_MANIFEST = None


def _manifest():
    global _MANIFEST
    if _MANIFEST is None:
        try:
            _MANIFEST = {r["folder"]: r for r in json.load(open(os.path.join(ROOT, "manifest.json")))["assets"]}
        except Exception:
            _MANIFEST = {}
    return _MANIFEST


def new_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.unit_settings.system = 'NONE'
    _cache.clear()
    _HEIGHT[0] = lambda x, y: 0.0
    lib = bpy.data.collections.new("_LIB")
    s.collection.children.link(lib)
    bpy.context.view_layer.layer_collection.children["_LIB"].exclude = True
    return s


def hex_rgb(h):
    h = h.lstrip("#")
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(lin(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4))


# ----------------------------------------------------------------------------------------------
# Assets
# ----------------------------------------------------------------------------------------------
def _pbr_from_pngs(folder, name):
    d = os.path.join(ROOT, folder)
    col = os.path.join(d, f"{name}_Color.png")
    if not os.path.exists(col):
        return None
    m = bpy.data.materials.new(name + "_SCN")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get("Principled BSDF")

    def tex(fn, noncolor):
        p = os.path.join(d, fn)
        if not os.path.exists(p):
            return None
        t = N.new("ShaderNodeTexImage")
        t.image = bpy.data.images.load(p, check_existing=True)
        if noncolor:
            t.image.colorspace_settings.name = 'Non-Color'
        return t
    L.new(tex(f"{name}_Color.png", False).outputs[0], b.inputs["Base Color"])
    r = tex(f"{name}_Roughness.png", True)
    if r:
        L.new(r.outputs[0], b.inputs["Roughness"])
    mt = tex(f"{name}_Metalness.png", True)
    if mt:
        L.new(mt.outputs[0], b.inputs["Metallic"])
    n = tex(f"{name}_Normal.png", True)
    if n:
        nm = N.new("ShaderNodeNormalMap")
        L.new(n.outputs[0], nm.inputs["Color"])
        L.new(nm.outputs[0], b.inputs["Normal"])
    return m


def _emit_mat(hexcol, strength=8.0, name="Glow"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    c = hex_rgb(hexcol)
    b.inputs["Base Color"].default_value = (*c, 1)
    b.inputs["Emission Color"].default_value = (*c, 1)
    b.inputs["Emission Strength"].default_value = strength
    return m


def _glass_mat(alpha=0.35):
    m = bpy.data.materials.new("GlassSCN")
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (0.55, 0.65, 0.7, 1)
    b.inputs["Roughness"].default_value = 0.05
    b.inputs["Alpha"].default_value = alpha
    m.blend_method = 'BLEND'
    m.shadow_method = 'HASHED'
    return m


def load(rel, glow_strength=8.0):
    """Import an asset folder once into a hidden library collection; returns that collection."""
    if rel in _cache:
        return _cache[rel]
    name = os.path.basename(rel.rstrip("/"))
    path = os.path.join(ROOT, rel, name + ".fbx")
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path, use_image_search=False)
    new = [o for o in bpy.data.objects if o not in before]
    col = bpy.data.collections.new("LIB_" + name)
    bpy.data.collections["_LIB"].children.link(col)
    rec = _manifest().get(rel, {})
    glow = rec.get("glow_meshes", {}) or {}
    pbr = _pbr_from_pngs(rel, name)
    for o in new:
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)
        if o.type != 'MESH':
            continue
        base = o.name.split(".")[0]
        if "_Glow" in base:
            hx = glow.get(base) or next(iter(glow.values()), "#ffd27a")
            o.data.materials.clear()
            o.data.materials.append(_emit_mat(hx, glow_strength, base))
        elif "_Glass" in base:
            o.data.materials.clear()
            o.data.materials.append(_glass_mat())
        elif pbr is not None and base == name:
            o.data.materials.clear()
            o.data.materials.append(pbr)
    _cache[rel] = col
    return col


def place(rel, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, name=None):
    """Instance an asset. loc in studs (x east, y north, z up), rot in degrees, scale float or (sx,sy,sz)."""
    col = load(rel)
    inst = bpy.data.objects.new(name or os.path.basename(rel), None)
    inst.instance_type = 'COLLECTION'
    inst.instance_collection = col
    bpy.context.scene.collection.objects.link(inst)
    inst.location = loc
    inst.rotation_euler = [math.radians(a) for a in rot]
    inst.scale = (scale, scale, scale) if isinstance(scale, (int, float)) else scale
    return inst


def place_on_ground(rel, x, y, rot_z=0.0, scale=1.0, sink=0.0, tilt=(0, 0)):
    return place(rel, (x, y, ground_z(x, y) - sink), (tilt[0], tilt[1], rot_z), scale)


def scatter(rels, area, count, seed=0, min_dist=10.0, rot=(0, 360), scale=(1.0, 1.0), sink=0.0, tilt=0.0,
            avoid=None, keep=None):
    """Random placement on the terrain. area=(x0, x1, y0, y1). avoid(x,y)->True to skip. keep(x,y)->False to skip."""
    rnd = random.Random(seed)
    pts, tries = [], 0
    while len(pts) < count and tries < count * 40:
        tries += 1
        x, y = rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3])
        if avoid and avoid(x, y):
            continue
        if keep and not keep(x, y):
            continue
        if any((x - px) ** 2 + (y - py) ** 2 < min_dist ** 2 for px, py in pts):
            continue
        pts.append((x, y))
        rel = rnd.choice(rels) if isinstance(rels, (list, tuple)) else rels
        t = (rnd.uniform(-tilt, tilt), rnd.uniform(-tilt, tilt)) if tilt else (0, 0)
        place_on_ground(rel, x, y, rnd.uniform(*rot), rnd.uniform(*scale), sink, t)
    return pts


# ----------------------------------------------------------------------------------------------
# Terrain, water, primitives
# ----------------------------------------------------------------------------------------------
def _ground_mat(name, cols, rough=0.9, bump=0.4, glow=None, macro=0.004, mid=0.05):
    """Large-scale ground: macro patches (~1/macro studs) + mid variation + fine bump. cols = list of hex."""
    from aftersky_kit.materials import G
    m = bpy.data.materials.new("GROUND_" + name)
    g = G(m)
    n1 = g.noise(macro, 4, 0.55)
    n2 = g.noise(mid, 6, 0.6)
    n3 = g.noise(0.6, 4, 0.6)
    stops = [(i / max(len(cols) - 1, 1) * 0.8 + 0.1, hex_rgb(c)) for i, c in enumerate(cols)]
    col = g.ramp(g.math('ADD', g.math('MULTIPLY', n1, 0.65), g.math('MULTIPLY', n2, 0.35)), stops)
    col = g.mix(g.math('MULTIPLY', g.ramp(n3, [(0.3, 0.0), (0.7, 1.0)]), 0.25), col, (0.02, 0.02, 0.02))
    g.out_color(col)
    g.out_rough(rough)
    g.out_metal(0.0)
    g.bump(g.math('ADD', g.math('MULTIPLY', n2, 0.6), g.math('MULTIPLY', n3, 0.4)), bump, 1.0)
    if glow:
        cr = g.ramp(g.voronoi(0.02, "DISTANCE_TO_EDGE", "Distance"), [(0.0, 1.0), (0.012, 0.0)])
        e = g.N.new("ShaderNodeEmission")
        g.link(g.mix(1.0, (0, 0, 0), hex_rgb(glow)), e.inputs["Color"])
        e.inputs["Strength"].default_value = 6.0
        add = g.N.new("ShaderNodeAddShader")
        mixf = g.N.new("ShaderNodeMixShader")
        g.link(cr, mixf.inputs[0])
        g.link(g.bsdf.outputs[0], mixf.inputs[1])
        g.link(e.outputs[0], mixf.inputs[2])
        g.link(mixf.outputs[0], g.out.inputs["Surface"])
    return m


GROUNDS = {
    "ash_ground": (["2c2b2a", "4a4743", "6b6560", "8a847c"], 0.92, 0.5),
    "dirt": (["2f261d", "4a3b2c", "5e4c39", "6f6252"], 0.95, 0.6),
    "asphalt": (["1c1d20", "2a2b2f", "3a3b3f", "55555a"], 0.9, 0.3),
    "moss_forest": (["1f2a1a", "2e3d24", "3f5230", "514a36"], 0.95, 0.7),
    "beach_ash": (["4d4a45", "6e6a62", "8d877c", "a59f92"], 0.9, 0.35),
    "mud_flats": (["1d1a16", "2c2720", "3d362c", "4b4a44"], 0.6, 0.3),
    "glass_desert": (["8d8a80", "b9b3a3", "d6d0c0", "e9e4d6"], 0.25, 0.25),
    "snow": (["9aa4ad", "c3cbd1", "dfe5ea", "f2f5f7"], 0.7, 0.4),
    "rock_dark": (["1e1d1c", "34312e", "4a4642", "5d5853"], 0.9, 0.9),
    "crater": (["0f0e0e", "211d1b", "3a302a", "5a4636"], 0.85, 0.9),
}


def terrain(size=(2000, 2000), res=160, height=lambda x, y: 0.0, ground="ash_ground", loc=(0, 0, 0), name="Terrain",
            glow=None):
    """Heightfield terrain centred at loc. height(x, y) uses WORLD x, y. Sets the height used by ground_z()."""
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
    if ground in GROUNDS:
        cols, rough, bump = GROUNDS[ground]
        ob.data.materials.append(_ground_mat(ground, cols, rough, bump, glow))
    _HEIGHT[0] = lambda x, y, h=height, z0=loc[2]: h(x, y) + z0
    return ob


def ground_z(x, y):
    return _HEIGHT[0](x, y)


def water(size=(4000, 4000), loc=(0, 0, 0), hexcol="1c2a2e", rough=0.06, name="Water", ripple=0.15):
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    for v in bm.verts:
        v.co.x = v.co.x * size[0] + loc[0]
        v.co.y = v.co.y * size[1] + loc[1]
        v.co.z = loc[2]
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*hex_rgb(hexcol), 1)
    b.inputs["Roughness"].default_value = rough
    nz = N.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.08
    nz.inputs["Detail"].default_value = 6
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = ripple
    L.new(nz.outputs["Fac"], bp.inputs["Height"])
    L.new(bp.outputs[0], b.inputs["Normal"])
    ob.data.materials.append(m)
    return ob


def box(size, loc, hexcol="3a3a3e", rough=0.9, emit=None, name="Block", rot=(0, 0, 0)):
    """Plain blockout box (distant silhouettes, filler). emit=hex for a glowing box."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=[math.radians(a) for a in rot])
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = size
    if emit:
        ob.data.materials.append(_emit_mat(emit, 6.0))
    else:
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        b = m.node_tree.nodes.get("Principled BSDF")
        b.inputs["Base Color"].default_value = (*hex_rgb(hexcol), 1)
        b.inputs["Roughness"].default_value = rough
        ob.data.materials.append(m)
    return ob


def glow_orb(loc, radius=1.0, hexcol="ffd27a", strength=12.0, light=0.0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc, segments=16, ring_count=8)
    ob = bpy.context.active_object
    ob.data.materials.append(_emit_mat(hexcol, strength))
    if light:
        lamp(loc, hexcol, light, radius)
    return ob


# ----------------------------------------------------------------------------------------------
# Sky, fog, lights
# ----------------------------------------------------------------------------------------------
def night_sky(zenith="07080d", horizon="2d323d", glow_dir=(0, 1), glow_hex="fff1c1", glow_strength=0.8,
              glow_width=0.25, strength=1.0):
    """Starless black sky. glow_dir = (x, y) map direction of the Wound's glow on the horizon (north = (0,1))."""
    s = bpy.context.scene
    w = s.world or bpy.data.worlds.new("World")
    s.world = w
    w.use_nodes = True
    nt = w.node_tree
    N, L = nt.nodes, nt.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputWorld")
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = N.new("ShaderNodeValToRGB")
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, (*hex_rgb(horizon), 1)
    e[1].position, e[1].color = 0.35, (*hex_rgb(zenith), 1)
    L.new(sep.outputs["Z"], ramp.inputs["Fac"])
    # glow toward glow_dir near the horizon
    gd = Vector((glow_dir[0], glow_dir[1], 0)).normalized()
    dp = N.new("ShaderNodeVectorMath")
    dp.operation = 'DOT_PRODUCT'
    dp.inputs[1].default_value = (gd.x, gd.y, 0)
    L.new(tc.outputs["Generated"], dp.inputs[0])
    gr = N.new("ShaderNodeValToRGB")
    ge = gr.color_ramp.elements
    ge[0].position, ge[0].color = 1.0 - glow_width, (0, 0, 0, 1)
    ge[1].position, ge[1].color = 1.0, (1, 1, 1, 1)
    L.new(dp.outputs["Value"], gr.inputs["Fac"])
    hz = N.new("ShaderNodeValToRGB")
    he = hz.color_ramp.elements
    he[0].position, he[0].color = 0.0, (1, 1, 1, 1)
    he[1].position, he[1].color = 0.18, (0, 0, 0, 1)
    L.new(sep.outputs["Z"], hz.inputs["Fac"])
    mul = N.new("ShaderNodeMix")
    mul.data_type = 'RGBA'
    mul.blend_type = 'MULTIPLY'
    mul.inputs[0].default_value = 1.0
    L.new(gr.outputs["Color"], mul.inputs[6])
    L.new(hz.outputs["Color"], mul.inputs[7])
    tint = N.new("ShaderNodeMix")
    tint.data_type = 'RGBA'
    tint.blend_type = 'MULTIPLY'
    tint.inputs[0].default_value = 1.0
    L.new(mul.outputs[2], tint.inputs[6])
    gc = hex_rgb(glow_hex)
    tint.inputs[7].default_value = (gc[0] * glow_strength, gc[1] * glow_strength, gc[2] * glow_strength, 1)
    add = N.new("ShaderNodeMix")
    add.data_type = 'RGBA'
    add.blend_type = 'ADD'
    add.inputs[0].default_value = 1.0
    L.new(ramp.outputs["Color"], add.inputs[6])
    L.new(tint.outputs[2], add.inputs[7])
    bg = N.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = strength
    L.new(add.outputs[2], bg.inputs["Color"])
    L.new(bg.outputs[0], out.inputs["Surface"])
    return w


def fog(density=0.0008, hexcol="9aa1ad", anisotropy=0.4, end=6000):
    """Global volumetric haze (EEVEE). Typical: 0.0005 (clear) .. 0.004 (thick ash storm)."""
    s = bpy.context.scene
    w = s.world
    nt = w.node_tree
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Density"].default_value = density
    vol.inputs["Color"].default_value = (*hex_rgb(hexcol), 1)
    vol.inputs["Anisotropy"].default_value = anisotropy
    out = next(n for n in nt.nodes if n.type == 'OUTPUT_WORLD')
    nt.links.new(vol.outputs[0], out.inputs["Volume"])
    s.eevee.volumetric_end = end
    return vol


def sun(az=112.5, el=30, energy=0.5, hexcol="aab8d0", angle=1.0, name="Moonlight"):
    """Directional light coming FROM azimuth az (degrees clockwise from north) and elevation el."""
    ld = bpy.data.lights.new(name, 'SUN')
    ld.energy = energy
    ld.color = hex_rgb(hexcol)
    ld.angle = math.radians(angle)
    ob = bpy.data.objects.new(name, ld)
    bpy.context.scene.collection.objects.link(ob)
    d = Vector((math.sin(math.radians(az)) * math.cos(math.radians(el)),
                math.cos(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(el))))
    ob.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    return ob


def lamp(loc, hexcol="ffb347", energy=500.0, radius=0.5, name="Lamp"):
    ld = bpy.data.lights.new(name, 'POINT')
    ld.energy = energy
    ld.color = hex_rgb(hexcol)
    ld.shadow_soft_size = radius
    ob = bpy.data.objects.new(name, ld)
    ob.location = loc
    bpy.context.scene.collection.objects.link(ob)
    return ob


def spot(loc, look_at, hexcol="ffffff", energy=2000.0, angle=40.0, name="Spot"):
    ld = bpy.data.lights.new(name, 'SPOT')
    ld.energy = energy
    ld.color = hex_rgb(hexcol)
    ld.spot_size = math.radians(angle)
    ob = bpy.data.objects.new(name, ld)
    ob.location = loc
    ob.rotation_euler = (Vector(look_at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(ob)
    return ob


def broken_moon(cam_loc, az=112.5, el=30.0, distance=3000.0, scale=14.0, glow=2.0, light=True, light_energy=2.6):
    """The moon broken into three drifting pieces, placed in the sky in direction (az, el) from the camera."""
    d = Vector((math.sin(math.radians(az)) * math.cos(math.radians(el)),
                math.cos(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(el))))
    c = Vector(cam_loc) + d * distance
    right = d.cross(Vector((0, 0, 1))).normalized()
    up = right.cross(d).normalized()
    sep = scale * 30
    offs = [(-0.9, 0.25), (0.15, -0.35), (1.0, 0.45)]
    for frag, (ox, oy), rz in zip("ABC", offs, (10, 140, 260)):
        p = c + right * (ox * sep) + up * (oy * sep)
        inst = place(f"Environment/Sky/Sky_Broken_Moon_Fragment_{frag}", tuple(p), (rz * 0.3, rz, rz * 0.5), scale)
    for o in _cache[f"Environment/Sky/Sky_Broken_Moon_Fragment_A"].objects:
        pass
    for frag in "ABC":
        for o in _cache[f"Environment/Sky/Sky_Broken_Moon_Fragment_{frag}"].objects:
            if o.type == 'MESH':
                for m in o.data.materials:
                    if m and m.use_nodes:
                        b = m.node_tree.nodes.get("Principled BSDF")
                        if b:
                            col = b.inputs["Base Color"]
                            if col.is_linked:
                                m.node_tree.links.new(col.links[0].from_socket, b.inputs["Emission Color"])
                            else:
                                b.inputs["Emission Color"].default_value = (0.85, 0.83, 0.78, 1)
                            b.inputs["Emission Strength"].default_value = glow
    if light:
        sun(az, el, light_energy, "aeb9cc", 2.0)
    return c


# ----------------------------------------------------------------------------------------------
# Camera + render
# ----------------------------------------------------------------------------------------------
def camera(loc, look_at, lens=24.0, clip_end=40000.0, name="Cam"):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_start = 0.5
    cd.clip_end = clip_end
    ob = bpy.data.objects.new(name, cd)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = (Vector(look_at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = ob
    return ob


def render(path, res=(1920, 1080), samples=48, bloom=0.08, exposure=1.2, gtao=4.0, vol_tile='8', vol_samples=48):
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'
    e = s.eevee
    e.taa_render_samples = samples
    e.use_gtao = True
    e.gtao_distance = gtao
    e.use_bloom = True
    e.bloom_intensity = bloom
    e.bloom_threshold = 1.0
    e.use_ssr = True
    e.use_soft_shadows = True
    e.shadow_cascade_size = '4096'
    e.shadow_cube_size = '1024'
    e.use_volumetric_lights = True
    e.use_volumetric_shadows = True
    e.volumetric_tile_size = vol_tile
    e.volumetric_samples = vol_samples
    e.volumetric_start = 1.0
    s.render.resolution_x, s.render.resolution_y = res
    s.render.film_transparent = False
    s.view_settings.view_transform = 'AgX'
    try:
        s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        pass
    s.view_settings.exposure = exposure
    s.render.image_settings.file_format = 'PNG'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    s.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print(f"[SCENE] rendered {path}")


def cam_keys(cam, keys, shake=0.0, seed=3):
    """Animate a camera: keys = [(frame, loc, look_at), ...]. Optional handheld shake (studs) on every frame."""
    import random as _r
    rnd = _r.Random(seed)
    for f, loc, look in keys:
        cam.location = loc
        cam.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    if shake > 0:
        f0, f1 = keys[0][0], keys[-1][0]
        for f in range(f0, f1 + 1, 2):
            bpy.context.scene.frame_set(f)
            base = cam.matrix_world.to_translation()
            cam.location = base + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * shake
            cam.keyframe_insert("location", frame=f)
    return cam


def render_anim(out_dir, frame_end, res=(1280, 720), samples=12, bloom=0.08, exposure=1.0, gtao=4.0, vol_tile='16',
                vol_samples=16, fps=24, motion_blur=True):
    """Render frames 1..frame_end as PNGs into out_dir (same look as render())."""
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'
    e = s.eevee
    e.taa_render_samples = samples
    e.use_gtao = True
    e.gtao_distance = gtao
    e.use_bloom = True
    e.bloom_intensity = bloom
    e.bloom_threshold = 1.0
    e.use_ssr = True
    e.use_soft_shadows = True
    e.shadow_cascade_size = '2048'
    e.shadow_cube_size = '512'
    e.use_volumetric_lights = True
    e.use_volumetric_shadows = True
    e.volumetric_tile_size = vol_tile
    e.volumetric_samples = vol_samples
    e.volumetric_start = 1.0
    try:
        e.use_motion_blur = motion_blur
        e.motion_blur_shutter = 0.5
    except Exception:
        pass
    s.render.resolution_x, s.render.resolution_y = res
    s.render.fps = fps
    s.frame_start, s.frame_end = 1, frame_end
    s.view_settings.view_transform = 'AgX'
    try:
        s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        pass
    s.view_settings.exposure = exposure
    s.render.image_settings.file_format = 'PNG'
    os.makedirs(out_dir, exist_ok=True)
    s.render.filepath = os.path.join(out_dir, "f_")
    bpy.ops.render.render(animation=True)
    print(f"[SCENE] rendered animation {out_dir} ({frame_end} frames)")
