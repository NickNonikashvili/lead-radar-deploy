"""Shared helpers for the AFTERSKY UI mockup backdrops (renders only, models are never modified)."""
import bpy, os, math, random, mathutils

A = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
GLOW = {"glow_amber": "ffb347", "glow_bronze": "cd7f32", "glow_silverblue": "9cc7ff", "glow_whitegold": "fff1c1",
        "glow_star": "fff8e0", "glow_void_edge": "ffffff", "glow_ember": "ff5a1f", "glow_fire": "ffa21f",
        "glow_lantern": "ffd27a", "glow_cyan": "39e6ff", "glow_stardust": "c9d8ff", "glow_red": "ff3b3b",
        "glow_purple": "b36bff", "glow_green": "7dff6b", "glow_ice": "bff4ff", "glow_ink": "6a5acd",
        "glow_gold": "ffd447", "glow_pink": "ff8fc8", "glow_aurora": "6bffc8", "glow_white": "f4f4ff"}


def lin(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)


_emit_cache = {}


def emission(hexcol, strength=8.0, name=None):
    key = (hexcol, strength)
    if key in _emit_cache:
        return _emit_cache[key]
    m = bpy.data.materials.new(name or ("E_%s_%s" % (hexcol, strength)))
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = lin(hexcol)
    em.inputs[1].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    _emit_cache[key] = m
    return m


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def imp(rel, loc=(0, 0, 0), rz=0.0, s=1.0, glow_strength=10.0, glow_override=None, rx=0.0, ry=0.0):
    base = os.path.basename(rel)
    f = A + rel + "/" + base + ".fbx"
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=f)
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(base + "_root", None)
    bpy.context.scene.collection.objects.link(root)
    for o in new:
        if o.parent is None:
            o.parent = root
    root.location = loc
    root.rotation_euler = (math.radians(rx), math.radians(ry), math.radians(rz))
    root.scale = (s, s, s)
    for o in new:
        if o.type == 'MESH':
            for i, m in enumerate(o.data.materials):
                if m and m.name.startswith("Glow_"):
                    k = m.name[5:].split(".")[0]
                    col = (glow_override or {}).get(k, GLOW.get(k, "ffffff"))
                    o.data.materials[i] = emission(col, glow_strength)
    return root, new


def instance(src_root, loc, rz=0.0, s=1.0, rx=0.0, ry=0.0):
    """Linked duplicate of an imported asset hierarchy."""
    root = bpy.data.objects.new(src_root.name + "_inst", None)
    bpy.context.scene.collection.objects.link(root)
    for ch in src_root.children:
        stack = [(ch, root)]
        while stack:
            o, par = stack.pop()
            c = o.copy()
            bpy.context.scene.collection.objects.link(c)
            c.parent = par
            for g in o.children:
                stack.append((g, c))
    root.location = loc
    root.rotation_euler = (math.radians(rx), math.radians(ry), math.radians(rz))
    root.scale = (s, s, s)
    return root


def point(loc, power, col="ffd27a", radius=0.5, name="pt"):
    l = bpy.data.lights.new(name, 'POINT')
    l.energy = power
    l.color = lin(col)[:3]
    l.shadow_soft_size = radius
    o = bpy.data.objects.new(name, l)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    return o


def spot(loc, target, power, col="ffffff", angle=60, blend=0.6, radius=0.5, name="spot"):
    l = bpy.data.lights.new(name, 'SPOT')
    l.energy = power
    l.color = lin(col)[:3]
    l.spot_size = math.radians(angle)
    l.spot_blend = blend
    l.shadow_soft_size = radius
    o = bpy.data.objects.new(name, l)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    d = mathutils.Vector(target) - mathutils.Vector(loc)
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o


def sun(direction_from, strength, col="9cb4ff", angle=2.0):
    l = bpy.data.lights.new("sun", 'SUN')
    l.energy = strength
    l.color = lin(col)[:3]
    l.angle = math.radians(angle)
    o = bpy.data.objects.new("sun", l)
    bpy.context.scene.collection.objects.link(o)
    d = -mathutils.Vector(direction_from)
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o


def camera(loc, target, lens=32, shift_y=0.0):
    c = bpy.data.cameras.new("cam")
    c.lens = lens
    c.shift_y = shift_y
    c.clip_end = 5000
    o = bpy.data.objects.new("cam", c)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    d = mathutils.Vector(target) - mathutils.Vector(loc)
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = o
    return o


def ground(size=1400, base=(0.035, 0.034, 0.033), puddles=0.55, name="Ground", tint=(0.06, 0.055, 0.05)):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, 0))
    g = bpy.context.active_object
    g.name = name
    m = bpy.data.materials.new(name + "_mat")
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.06, 0.06, 0.06)
    nt.links.new(tc.outputs["Object"], mp.inputs[0])
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 3.0
    n1.inputs["Detail"].default_value = 8.0
    n1.inputs["Roughness"].default_value = 0.6
    nt.links.new(mp.outputs[0], n1.inputs[0])
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 40.0
    n2.inputs["Detail"].default_value = 4.0
    nt.links.new(mp.outputs[0], n2.inputs[0])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.35
    cr.color_ramp.elements[0].color = base + (1,)
    cr.color_ramp.elements[1].position = 0.75
    cr.color_ramp.elements[1].color = tint + (1,)
    nt.links.new(n2.outputs["Fac"], cr.inputs[0])
    nt.links.new(cr.outputs[0], bsdf.inputs["Base Color"])
    # puddles: low roughness where the large noise is high
    pr = nt.nodes.new("ShaderNodeValToRGB")
    pr.color_ramp.elements[0].position = puddles
    pr.color_ramp.elements[0].color = (0.85, 0.85, 0.85, 1)
    pr.color_ramp.elements[1].position = puddles + 0.04
    pr.color_ramp.elements[1].color = (0.08, 0.08, 0.08, 1)
    nt.links.new(n1.outputs["Fac"], pr.inputs[0])
    nt.links.new(pr.outputs[0], bsdf.inputs["Roughness"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.25
    nt.links.new(n2.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs[0], bsdf.inputs["Normal"])
    g.data.materials.append(m)
    return g


def night_world(zenith=(0.0016, 0.0019, 0.004), horizon=(0.012, 0.013, 0.02), fog=0.004, fog_col=(0.55, 0.58, 0.66), aniso=0.35):
    w = bpy.data.worlds.new("World")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    out = nt.nodes["World Output"]
    bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.5
    ramp.color_ramp.elements[0].color = horizon + (1,)
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = zenith + (1,)
    nt.links.new(sep.outputs["Z"], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = 1.0
    if fog > 0:
        vol = nt.nodes.new("ShaderNodeVolumePrincipled")
        vol.inputs["Density"].default_value = fog
        vol.inputs["Color"].default_value = fog_col + (1,)
        vol.inputs["Anisotropy"].default_value = aniso
        nt.links.new(vol.outputs[0], out.inputs["Volume"])
    return w


def stars(n=40, radius=1500, seed=3, palette=None, min_el=12, max_el=70, az_range=(-60, 60), size=(1.2, 3.2), strength=30):
    random.seed(seed)
    palette = palette or ["fff8e0", "ffb347", "9cc7ff", "fff1c1", "f4f4ff"]
    for i in range(n):
        az = math.radians(random.uniform(*az_range))
        el = math.radians(random.uniform(min_el, max_el))
        p = (radius * math.cos(el) * math.sin(az), radius * math.cos(el) * math.cos(az), radius * math.sin(el))
        r = random.uniform(*size)
        bpy.ops.mesh.primitive_ico_sphere_add(radius=r, subdivisions=2, location=p)
        o = bpy.context.active_object
        o.data.materials.append(emission(random.choice(palette), strength * random.uniform(0.5, 1.4)))


def eevee(res=(1920, 1080), samples=64, bloom=0.06, vol_end=400, vol_tile='4', gtao=6.0):
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'
    e = s.eevee
    e.taa_render_samples = samples
    e.use_gtao = True
    e.gtao_distance = gtao
    e.use_bloom = True
    e.bloom_intensity = bloom
    e.bloom_threshold = 0.9
    e.bloom_radius = 6.5
    e.use_soft_shadows = True
    e.shadow_cube_size = '2048'
    e.shadow_cascade_size = '2048'
    e.use_ssr = True
    e.use_ssr_refraction = False
    e.ssr_quality = 0.5
    e.volumetric_start = 0.5
    e.volumetric_end = vol_end
    e.volumetric_tile_size = vol_tile
    e.volumetric_samples = 64
    e.use_volumetric_lights = True
    e.use_volumetric_shadows = True
    s.render.resolution_x, s.render.resolution_y = res
    s.render.resolution_percentage = 100
    s.view_settings.view_transform = 'AgX'
    try:
        s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        pass
    s.render.image_settings.file_format = 'PNG'


def render(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
