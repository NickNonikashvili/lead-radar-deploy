"""
Extra scene helpers for the location design pictures 01-04 (Graveyard of Trucks, Kindle, Old Babel, Underway).
Builds on scenes/scene_kit.py (which is not modified). Import after scene_kit:

    from scenes.locations import locart_helpers_01_04 as H
"""
import sys, math, random, os
import bpy, bmesh
from mathutils import Vector, noise

sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
from scenes import scene_kit as S

OUT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs"


def args():
    """Shots + preview flag from the command line after `--` (e.g. `-- A C --preview`)."""
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    shots = [x for x in a if not x.startswith("--")] or ["A", "B", "C"]
    return shots, ("--preview" in a)


def dirvec(az, el=0.0):
    """Unit vector for azimuth (deg clockwise from north) and elevation (deg)."""
    a, e = math.radians(az), math.radians(el)
    return Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))


# ----------------------------------------------------------------------------------------------
# Materials / primitives
# ----------------------------------------------------------------------------------------------
def mat_solid(hexcol, rough=0.85, metal=0.0, name="Solid"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*S.hex_rgb(hexcol), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m


def mat_emit(hexcol, strength=6.0, name="GlowH"):
    return S._emit_mat(hexcol, strength, name)


def _link(ob):
    bpy.context.scene.collection.objects.link(ob)
    return ob


def mesh_box(size, loc, rot=(0, 0, 0), mat=None, name="HBox"):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=[math.radians(a) for a in rot])
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = size
    if mat is not None:
        ob.data.materials.append(mat)
    return ob


def glow_panel(size, loc, rot=(0, 0, 0), hexcol="ffb347", strength=5.0, name="WinGlow"):
    """Thin emissive box: lit windows, signage, embers."""
    return mesh_box(size, loc, rot, mat_emit(hexcol, strength, name), name)


def lamp(loc, hexcol="ffb347", energy=500.0, radius=0.5, shadow=False, name="LampH"):
    ob = S.lamp(loc, hexcol, energy, radius, name)
    ob.data.use_shadow = shadow
    return ob


def flame(loc, scale=1.0, energy=900.0, hexcol="ff9a3c", light=True, shadow=False, seed=0):
    """Small campfire / brazier flame: emissive cones + ember orb + warm point light."""
    rnd = random.Random(seed)
    x, y, z = loc
    hot = mat_emit("ffcf7a", 14.0, "FlameCore")
    outer = mat_emit("ff7a1f", 9.0, "FlameOuter")
    for i in range(5):
        h = scale * rnd.uniform(1.2, 2.4)
        r = scale * rnd.uniform(0.35, 0.6)
        ox, oy = rnd.uniform(-0.5, 0.5) * scale, rnd.uniform(-0.5, 0.5) * scale
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=r, depth=h, location=(x + ox, y + oy, z + h / 2),
                                        rotation=(math.radians(rnd.uniform(-8, 8)), math.radians(rnd.uniform(-8, 8)), 0))
        bpy.context.active_object.data.materials.append(hot if i < 2 else outer)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.7 * scale, location=(x, y, z + 0.2 * scale), segments=10, ring_count=6)
    bpy.context.active_object.data.materials.append(mat_emit("ff5a1f", 10.0, "Embers"))
    if light:
        lamp((x, y, z + 2.5 * scale), hexcol, energy, 0.8 * scale, shadow, "FireLamp")


def ribbon(points, width, ground="asphalt", lift=0.12, seg=4.0, name="Road"):
    """A strip mesh draped on the terrain along a polyline (roads, rail beds, paths)."""
    pts = []
    for a, b in zip(points[:-1], points[1:]):
        a, b = Vector((a[0], a[1], 0)), Vector((b[0], b[1], 0))
        n = max(1, int((b - a).length / seg))
        for i in range(n):
            pts.append(a.lerp(b, i / n))
    pts.append(Vector((points[-1][0], points[-1][1], 0)))
    bm = bmesh.new()
    prev = None
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        side = Vector((-d.y, d.x, 0)) * (width / 2)
        l, r = p + side, p - side
        vl = bm.verts.new((l.x, l.y, S.ground_z(l.x, l.y) + lift))
        vr = bm.verts.new((r.x, r.y, S.ground_z(r.x, r.y) + lift))
        if prev:
            bm.faces.new((prev[0], prev[1], vr, vl))
        prev = (vl, vr)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = _link(bpy.data.objects.new(name, me))
    cols, rough, bump = S.GROUNDS[ground]
    ob.data.materials.append(S._ground_mat(name, cols, rough, bump))
    return ob, pts


# ----------------------------------------------------------------------------------------------
# Atmosphere
# ----------------------------------------------------------------------------------------------
def world(glow_dir=(0, 1), glow_strength=0.6, fog_density=0.0004, fog_hex="8d94a0", fog_end=3000.0,
          zenith="050609", horizon="1b1f27", anisotropy=0.35):
    S.night_sky(zenith=zenith, horizon=horizon, glow_dir=glow_dir, glow_strength=glow_strength, glow_width=0.22)
    vol = S.fog(fog_density, fog_hex, anisotropy, fog_end)
    return vol


def ground_haze(center, size, height, density=0.004, hexcol="9ca3ad", noise_scale=0.01, falloff=2.0,
                anisotropy=0.3, name="Haze"):
    """Box of low-lying haze: densest at the box bottom, fading to zero at the top, patchy with noise."""
    cx, cy, z0 = center
    ob = mesh_box((size[0], size[1], height), (cx, cy, z0 + height / 2), name=name)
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
    inv = N.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    L.new(sep.outputs["Z"], inv.inputs[1])
    pw = N.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = falloff
    L.new(inv.outputs[0], pw.inputs[0])
    nz = N.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 4.0
    nz.inputs["Detail"].default_value = 3.0
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.3
    mr.inputs["From Max"].default_value = 0.7
    mr.inputs["To Min"].default_value = 0.35
    mr.inputs["To Max"].default_value = 1.4
    L.new(nz.outputs["Fac"], mr.inputs["Value"])
    mul = N.new("ShaderNodeMath"); mul.operation = 'MULTIPLY'
    L.new(pw.outputs[0], mul.inputs[0])
    L.new(mr.outputs[0], mul.inputs[1])
    mul2 = N.new("ShaderNodeMath"); mul2.operation = 'MULTIPLY'; mul2.inputs[1].default_value = density
    L.new(mul.outputs[0], mul2.inputs[0])
    L.new(mul2.outputs[0], vol.inputs["Density"])
    L.new(vol.outputs[0], out.inputs["Volume"])
    ob.data.materials.append(m)
    ob.visible_shadow = False
    return ob


def horizon_glow(cam_loc, az=0.0, dist=5000.0, width=9000.0, height=1400.0, hexcol="fff1c1", strength=2.5,
                 base_z=None, power_x=2.2, power_z=2.4, name="WoundGlow"):
    """Matte-painting style glow billboard on the horizon (the Wound's white-gold light), facing the camera."""
    d = dirvec(az)
    c = Vector(cam_loc) + d * dist
    bz = (cam_loc[2] - 200) if base_z is None else base_z
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        for lp in f.loops:
            lp[uv].uv = (lp.vert.co.x + 0.5, lp.vert.co.y + 0.5)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = _link(bpy.data.objects.new(name, me))
    ob.scale = (width, height, 1)
    ob.rotation_euler = (math.radians(90), 0, math.atan2(-d.x, d.y))
    ob.location = (c.x, c.y, bz + height / 2)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["UV"], sep.inputs[0])
    # horizontal falloff: 1 - |2u-1|
    a = N.new("ShaderNodeMath"); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = 2.0; a.inputs[2].default_value = -1.0
    L.new(sep.outputs["X"], a.inputs[0])
    ab = N.new("ShaderNodeMath"); ab.operation = 'ABSOLUTE'
    L.new(a.outputs[0], ab.inputs[0])
    hx = N.new("ShaderNodeMath"); hx.operation = 'SUBTRACT'; hx.inputs[0].default_value = 1.0
    L.new(ab.outputs[0], hx.inputs[1])
    px = N.new("ShaderNodeMath"); px.operation = 'POWER'; px.inputs[1].default_value = power_x
    L.new(hx.outputs[0], px.inputs[0])
    vz = N.new("ShaderNodeMath"); vz.operation = 'SUBTRACT'; vz.inputs[0].default_value = 1.0
    L.new(sep.outputs["Y"], vz.inputs[1])
    pz = N.new("ShaderNodeMath"); pz.operation = 'POWER'; pz.inputs[1].default_value = power_z
    L.new(vz.outputs[0], pz.inputs[0])
    mk = N.new("ShaderNodeMath"); mk.operation = 'MULTIPLY'
    L.new(px.outputs[0], mk.inputs[0])
    L.new(pz.outputs[0], mk.inputs[1])
    em = N.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*S.hex_rgb(hexcol), 1)
    st = N.new("ShaderNodeMath"); st.operation = 'MULTIPLY'; st.inputs[1].default_value = strength
    L.new(mk.outputs[0], st.inputs[0])
    L.new(st.outputs[0], em.inputs["Strength"])
    tr = N.new("ShaderNodeBsdfTransparent")
    add = N.new("ShaderNodeAddShader")
    L.new(tr.outputs[0], add.inputs[0])
    L.new(em.outputs[0], add.inputs[1])
    L.new(add.outputs[0], out.inputs["Surface"])
    m.blend_method = 'BLEND'
    m.shadow_method = 'NONE'
    ob.data.materials.append(m)
    ob.visible_shadow = False
    return ob


def skyfall_isles(cam_loc, az=0.0, dist=4200.0, spread=1500.0, z0=500.0, count=7, scale=(9, 16), seed=4):
    """Dark Skyfall Isles silhouettes floating above the Wound on the northern horizon."""
    rnd = random.Random(seed)
    isles = ["Environment/Skyfall_Isles/Skyfall_Floating_Isle_Large", "Environment/Skyfall_Isles/Skyfall_Floating_Isle_Medium",
             "Environment/Skyfall_Isles/Skyfall_Floating_Road_Chunk", "Environment/Skyfall_Isles/Skyfall_Floating_Isle_Small"]
    d = dirvec(az)
    side = Vector((d.y, -d.x, 0))
    obs = []
    for i in range(count):
        t = (i / max(count - 1, 1) - 0.5) * 2
        p = Vector(cam_loc) + d * (dist + rnd.uniform(-500, 500)) + side * (t * spread + rnd.uniform(-150, 150))
        z = z0 + rnd.uniform(-0.35, 1.0) * z0 * 0.6
        obs.append(S.place(isles[i % len(isles)] if i else isles[0], (p.x, p.y, z), (rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(0, 360)),
                           rnd.uniform(*scale) * (1.4 if i == 0 else 1.0)))
    return obs


_MOON = []


def moon(cam_loc, az=112.5, el=30.0, distance=2600.0, scale=9.0, glow=1.0):
    """The broken moon for this camera (removes the previous shot's fragments). No light: call moonlight()."""
    for o in _MOON:
        try:
            bpy.data.objects.remove(o, do_unlink=True)
        except Exception:
            pass
    _MOON.clear()
    before = set(bpy.data.objects)
    S.broken_moon(cam_loc=cam_loc, az=az, el=el, distance=distance, scale=scale, glow=glow, light=False)
    for o in bpy.data.objects:
        if o not in before and o.instance_type == 'COLLECTION' and o.name in bpy.context.scene.collection.objects:
            o.visible_shadow = False
            _MOON.append(o)
    return _MOON


def moonlight(energy=1.6, el=30.0, hexcol="aebbd0", angle=2.0, cascade_dist=600.0):
    sn = S.sun(112.5, el, energy, hexcol, angle)
    sn.data.shadow_cascade_max_distance = cascade_dist
    sn.data.shadow_cascade_count = 4
    sn.data.shadow_cascade_fade = 0.15
    return sn


def ash_flakes(cam_loc, look_at, count=900, near=4.0, far=120.0, spread=0.8, size=0.03, hexcol="9d978e",
               emit=0.03, seed=11, name="AshFlakes"):
    """Drifting ash flakes in the camera frustum (tiny quads, faintly self-lit so they read at night)."""
    rnd = random.Random(seed)
    c = Vector(cam_loc)
    f = (Vector(look_at) - c).normalized()
    r = f.cross(Vector((0, 0, 1))).normalized()
    u = r.cross(f).normalized()
    bm = bmesh.new()
    for i in range(count):
        dd = near + (far - near) * (rnd.random() ** 1.7)
        p = c + f * dd + r * rnd.uniform(-1, 1) * dd * spread + u * rnd.uniform(-0.6, 0.6) * dd * spread
        s = size * rnd.uniform(0.5, 1.4) * (1 + dd / 400)
        a = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized() * s
        b = a.cross(Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)))).normalized() * s * 0.7
        vs = [bm.verts.new(p + a), bm.verts.new(p + b), bm.verts.new(p - a), bm.verts.new(p - b)]
        bm.faces.new(vs)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = _link(bpy.data.objects.new(name, me))
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    col = S.hex_rgb(hexcol)
    bsdf.inputs["Base Color"].default_value = (*col, 1)
    bsdf.inputs["Emission Color"].default_value = (*col, 1)
    bsdf.inputs["Emission Strength"].default_value = emit
    bsdf.inputs["Roughness"].default_value = 1.0
    ob.data.materials.append(m)
    ob.visible_shadow = False
    return ob


def remove(obs):
    for o in obs if isinstance(obs, (list, tuple)) else [obs]:
        try:
            bpy.data.objects.remove(o, do_unlink=True)
        except Exception:
            pass


LAST_TIME = [0.0]
MAX_TIME = [0.0]


def c_allowed(limit=120.0):
    """Shot C only if the A/B renders of this run were fast enough to grab C in under ~2 minutes."""
    ok = MAX_TIME[0] < limit
    print("C_ALLOWED", ok, round(MAX_TIME[0], 1))
    return ok


def shot(path, cam_loc, look_at, lens=24.0, exposure=1.2, preview=False, bloom=0.08, gtao=4.0, fog_vol=None,
         fog_density=None, fog_end=None, roll=0.0, shift_y=0.0, cull_margin=18.0):
    hidden = cull(cam_loc, look_at, lens, cull_margin) if cull_margin is not None else []
    cam = S.camera(cam_loc, look_at, lens)
    if roll:
        cam.rotation_euler.rotate_axis('Z', math.radians(roll))
    cam.data.shift_y = shift_y
    if fog_vol is not None and fog_density is not None:
        fog_vol.inputs["Density"].default_value = fog_density
    if fog_end is not None:
        bpy.context.scene.eevee.volumetric_end = fog_end
    if preview:
        a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
        res, smp = (960, 540), 12
        for x in a:
            if x.startswith("--res="):
                res = tuple(int(v) for v in x[6:].split("x"))
            if x.startswith("--samples="):
                smp = int(x[10:])
        root, ext = os.path.splitext(path)
        p = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/locart/" + os.path.basename(root) + "_prev.png"
        import time as _t
        t = _t.time()
        S.render(p, res=res, samples=smp, bloom=bloom, exposure=exposure, gtao=gtao, vol_tile='8', vol_samples=32)
        print("RENDER_TIME", res, smp, round(_t.time() - t, 1))
    else:
        import time as _t
        t = _t.time()
        S.render(path, res=(1280, 720), samples=16, bloom=bloom, exposure=exposure, gtao=gtao, vol_tile='16', vol_samples=16)
        LAST_TIME[0] = _t.time() - t
        print("RENDER_TIME", path, round(LAST_TIME[0], 1))
    fe = bpy.context.scene.eevee.volumetric_end
    MAX_TIME[0] = max(MAX_TIME[0], LAST_TIME[0])
    bpy.data.objects.remove(cam, do_unlink=True)
    uncull(hidden)
    return fe


# ----------------------------------------------------------------------------------------------
# Kit arrangements
# ----------------------------------------------------------------------------------------------
def gz(x, y):
    return S.ground_z(x, y)


def put(rel, x, y, rz=0.0, sink=0.3, tilt=(0, 0), scale=1.0, z=None):
    """place on terrain (or at absolute z) with yaw rz and tilt (rx, ry) in degrees."""
    zz = (gz(x, y) - sink) if z is None else z
    return S.place(rel, (x, y, zz), (tilt[0], tilt[1], rz), scale)


def local(origin, yaw, dx, dy):
    """Rotate a local offset (dx, dy) by yaw degrees around origin -> world (x, y)."""
    a = math.radians(yaw)
    return origin[0] + dx * math.cos(a) - dy * math.sin(a), origin[1] + dx * math.sin(a) + dy * math.cos(a)


# ----------------------------------------------------------------------------------------------
# Kindle (shared by 01 Graveyard, seen on the ridge, and 02 Kindle)
# ----------------------------------------------------------------------------------------------
KI = "Environment/Kindle/"


def face(dx, dy):
    """Yaw (deg) that turns an asset whose front is -Y to face direction (dx, dy)."""
    return math.degrees(math.atan2(dx, -dy))


def shanty(x, y, yaw, storeys=1, mods=1, seed=0, light=True, z=None, lit_hex="ffb35a", lamp_e=260.0):
    """Shanty house from the Kindle kit: 12x12 wall modules, `mods` modules along local X, 1-2 storeys."""
    rnd = random.Random(seed)
    z0 = (min(gz(*local((x, y), yaw, dx, dy)) for dx in (-6, 6 * (2 * mods - 1)) for dy in (-6, 6)) - 0.4) if z is None else z
    walls = [KI + "Shanty_Wall_Plain", KI + "Shanty_Wall_Window", KI + "Shanty_Wall_Window", KI + "Shanty_Wall_Door"]
    for s in range(storeys):
        zz = z0 + 13 * s
        for m in range(mods):
            cx = 12 * m
            # front (-Y), back (+Y)
            for dy, rz, kind in ((-6, 0, None), (6, 180, None)):
                wx, wy = local((x, y), yaw, cx, dy)
                rel = (KI + "Shanty_Wall_Door") if (s == 0 and m == 0 and dy < 0) else rnd.choice(walls[:3])
                S.place(rel, (wx, wy, zz), (0, 0, yaw + rz + rnd.uniform(-1.5, 1.5)))
            if m == 0:
                wx, wy = local((x, y), yaw, cx - 6, 0)
                S.place(rnd.choice(walls[:3]), (wx, wy, zz), (0, 0, yaw - 90))
            if m == mods - 1:
                wx, wy = local((x, y), yaw, cx + 6, 0)
                S.place(rnd.choice(walls[:3]), (wx, wy, zz), (0, 0, yaw + 90))
            if light and s == 0:
                lx, ly = local((x, y), yaw, cx, 0)
                lamp((lx, ly, zz + 7), lit_hex, lamp_e * rnd.uniform(0.7, 1.2), 1.5, False, "ShantyLamp")
    for m in range(mods):
        rx, ry = local((x, y), yaw, 12 * m, 0)
        S.place(KI + "Shanty_Roof", (rx, ry, z0 + 13 * storeys), (0, 0, yaw + rnd.choice((0, 180)) + rnd.uniform(-2, 2)))
    if storeys > 1:
        sx, sy = local((x, y), yaw, 12 * mods - 6 + 2.6, -2)
        S.place(KI + "Shanty_Stairs", (sx, sy, z0), (0, 0, yaw))
    return z0


def kindle(z0=None, detail="full", seed=7, lantern_rot=60.0):
    """Kindle around the Lantern at world (0, 0). detail 'far' = silhouettes and lights only (for distant views)."""
    rnd = random.Random(seed)
    full = detail == "full"
    Z = (lambda x, y: gz(x, y) - 0.3) if z0 is None else (lambda x, y: z0)
    lz = Z(0, 0)
    S.place(KI + "The_Lantern", (0, 0, lz - 0.4), (0, 0, lantern_rot))
    lamp((0, 0, lz + 26.5), "ffc46b", 60000 if full else 9e5, 2.0, True, "LanternLight")
    S.glow_orb((0, 0, lz + 26.0), 1.1 if full else 3.5, "ffd27a", 30.0)
    # landmarks round the plaza
    S.place(KI + "Star_Shop", (-22, -12, Z(-22, -12)), (0, 0, face(1, 0.5)))
    S.place(KI + "Hall_of_Classes", (6, 56, Z(6, 56)), (0, 0, face(-0.1, -1)))
    S.place(KI + "Lamplighters_Hall", (46, 22, Z(46, 22)), (0, 0, face(-1, -0.45)))
    S.place(KI + "Ozzie_Forge", (-52, 38, Z(-52, 38)), (0, 0, face(1, -0.7)))
    S.place(KI + "Noodle_Stall", (24, -22, Z(24, -22)), (0, 0, face(-1, 0.9)))
    S.place(KI + "Bounty_Board", (-11, -36, Z(-11, -36)), (0, 0, face(0.5, 1)))
    # warm light pools for the glowing assets
    if full:
        for (x, y, h, e) in ((-17, -7, 9, 2500), (6, 38, 6, 3500), (36, 12, 10, 3000), (52, 28, 38, 9000), (-46, 32, 4, 4000),
                             (22, -19, 6, 1800), (-9, -33, 8, 900)):
            lamp((x, y, Z(x, y) + h), "ffa040", e, 2.0, False, "KLight")
    else:   # distant view: a few big pools instead of every lamp
        for (x, y, h, e) in ((-30, 10, 14, 60000), (45, 20, 40, 50000), (-60, -40, 16, 40000), (60, -50, 16, 40000),
                             (-20, 100, 16, 30000), (80, 70, 16, 30000), (-150, 95, 30, 60000)):
            lamp((x, y, Z(x, y) + h), "ffa040", e, 6.0, False, "KFar")
    if full:
        lamp((-46, 33, Z(-46, 33) + 3), "ff6a1f", 5000, 1.0, True, "ForgeFire")
    # Colosseum of Ash: ring of 16 curved wall modules (r 64), gate to the south-east, stands inside
    cc = (-150, 95)
    cz = Z(*cc)
    for i in range(16):
        ang = i * 22.5
        if i == 3:
            gx, gy = local(cc, ang, 0, -66)
            S.place(KI + "Colosseum_Gate", (gx, gy, cz), (0, 0, ang))
            continue
        wx, wy = local(cc, ang, 0, -64)
        S.place(KI + "Colosseum_Wall_Curve", (wx, wy, cz - 0.3), (0, 0, ang))
        if full and i % 2 == 0:
            sx, sy = local(cc, ang, 0, -52)
            S.place(KI + "Colosseum_Stands", (sx, sy, cz), (0, 0, ang + 180))
        if i % 4 == 1:
            bx, by = local(cc, ang, 0, -72)
            S.place(KI + "Colosseum_Brazier", (bx, by, cz), (0, 0, ang))
            if full:
                lamp((bx, by, cz + 8), "ff8a2a", 2500, 1.0, False, "Brazier")
    if full:
        gx, gy = local(cc, 67.5, 0, -74)
        lamp((gx, gy, cz + 22), "ff7a1f", 6000, 1.5, False, "GateFire")
        lamp((cc[0], cc[1], cz + 30), "ffb060", 6000, 8.0, False, "ArenaGlow")
    # shanty quarters
    sh = [(-70, -20, 70, 2, 2), (-62, -56, 40, 1, 2), (-38, -78, 10, 2, 1), (40, -62, -30, 2, 2), (70, -24, -75, 1, 2),
          (82, 18, -95, 2, 1), (86, 58, -120, 1, 2), (52, 84, 165, 2, 1), (20, 100, 180, 1, 2), (-36, 92, 150, 2, 1),
          (-92, 4, 95, 1, 1), (-96, 46, 110, 2, 1), (108, -42, -70, 2, 1), (-14, 128, 175, 1, 2), (64, 120, 160, 2, 2),
          (118, 34, -100, 1, 2), (-60, 130, 150, 1, 1), (126, 86, -130, 2, 1), (-110, -50, 70, 2, 1), (30, -110, -10, 1, 2)]
    for i, (x, y, yaw, st, mods) in enumerate(sh):
        shanty(x, y, yaw + rnd.uniform(-6, 6), st, mods, seed=seed + i, light=full, lamp_e=260)
    # market street down to the south gate
    if full:
        for i, y in enumerate(range(-44, -150, -17)):
            for side in (-1, 1):
                x = side * rnd.uniform(13, 17)
                rel = KI + ("Market_Stall_Tarp" if (i + (side > 0)) % 2 else "Market_Stall_Hood")
                S.place(rel, (x, y, Z(x, y)), (0, 0, face(-side, 0) + rnd.uniform(-10, 10)))
                if rnd.random() < 0.7:
                    lamp((x - side * 1.5, y, Z(x, y) + 6.5), "ffb050", 450, 1.0, False, "StallLamp")
        # lamp posts along the plaza ring and street
        for i in range(12):
            if i == 6:
                continue
            a = math.radians(i * 30)
            x, y = 33 * math.sin(a), 33 * math.cos(a)
            S.place(KI + ("Lamp_Post_Pipe" if i % 2 else "Lamp_Post_Traffic"), (x, y, Z(x, y)), (0, 0, -i * 30))
            lamp((x * 0.94, y * 0.94, Z(x, y) + 11.5), "ffb347", 700, 0.6, False, "PostLamp")
        for y in range(-60, -170, -36):
            for side in (-1, 1):
                x = side * 22
                S.place(KI + "Lamp_Post_Pipe", (x, y, Z(x, y)), (0, 0, 90 * side))
                lamp((x - side * 2, y, Z(x, y) + 11.5), "ffb347", 600, 0.6, False, "PostLamp")
        # clutter
        props = [KI + n for n in ("Barrel_Cluster", "Crate_Stack", "Crate_Wooden", "Barrel_Drum", "Barrel_Drum")] + \
                ["Environment/Graveyard_of_Trucks/Tyre_Stack"]
        for i in range(70):
            a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(38, 120)
            x, y = r * math.sin(a), r * math.cos(a)
            if abs(x) < 11 and y < -30:
                continue
            if (x - cc[0]) ** 2 + (y - cc[1]) ** 2 < 75 ** 2:
                continue
            S.place(rnd.choice(props), (x, y, Z(x, y)), (0, 0, rnd.uniform(0, 360)))
        for i, (x, y) in enumerate([(14, 14), (-12, 18), (30, -32), (-30, -12), (-8, -48), (10, -78), (-12, -110),
                                    (38, 40), (-40, 58), (60, -6), (-84, 64)]):
            S.place(KI + "Barrel_Burn", (x, y, Z(x, y)), (0, 0, i * 40))
            lamp((x, y, Z(x, y) + 5.5), "ff8a2a", 900, 0.6, False, "BurnBarrel")
    # perimeter scrap fence with the south gate
    for i in range(44):
        ang = i * (360 / 44)
        if 165 < ang < 197:
            continue
        r = 175 + 10 * math.sin(i * 1.7)
        x, y = r * math.sin(math.radians(ang)), r * math.cos(math.radians(ang)) + 20
        S.place(KI + ("Fence_Scrap" if i % 3 else "Fence_Pallet"), (x, y, Z(x, y) - 0.2), (0, 0, -ang + rnd.uniform(-6, 6)))
    return lz


# ----------------------------------------------------------------------------------------------
# Per-shot helpers: culling, sightlines, halos, road paint
# ----------------------------------------------------------------------------------------------
SKY_NAMES = ("Sky_", "Skyfall_")


def cull(cam_loc, look_at, lens, margin=18.0, keep_r=70.0, max_d=9000.0):
    """Hide asset instances outside the camera's horizontal view wedge (saves render time). Returns hidden list."""
    c = Vector((cam_loc[0], cam_loc[1]))
    f = Vector((look_at[0] - cam_loc[0], look_at[1] - cam_loc[1])).normalized()
    half = math.degrees(math.atan(18.0 / lens)) + margin
    hidden = []
    for o in bpy.context.scene.collection.objects:
        if o.instance_type != 'COLLECTION' or o.name.startswith(SKY_NAMES) or o.hide_render:
            continue
        v = Vector((o.location.x, o.location.y)) - c
        d = v.length
        if d < keep_r:
            continue
        ang = math.degrees(f.angle(v.normalized())) if d > 1e-3 else 0
        if ang > half or d > max_d:
            o.hide_render = True
            hidden.append(o)
    return hidden


def uncull(hidden):
    for o in hidden:
        o.hide_render = False


def clear_sightline(cam_loc, target, width=10.0, top=16.0, start=8.0, names_keep=("Monsters",)):
    """Delete asset instances whose top would block the line from cam_loc to target (keeps a view of a focal point)."""
    c, t = Vector(cam_loc), Vector(target)
    d2 = Vector((t.x - c.x, t.y - c.y))
    L = d2.length
    d2.normalize()
    slope = (t.z - c.z) / L
    gone = 0
    for o in list(bpy.context.scene.collection.objects):
        if o.instance_type != 'COLLECTION' or o.name.startswith(SKY_NAMES):
            continue
        v = Vector((o.location.x - c.x, o.location.y - c.y))
        fwd = v.dot(d2)
        side = abs(v.x * d2.y - v.y * d2.x)
        if start < fwd < L - 150 and side < width and o.location.z + top > c.z + slope * fwd:
            bpy.data.objects.remove(o, do_unlink=True)
            gone += 1
    return gone


def halo(loc, cam_loc, radius=40.0, hexcol="ffc46b", strength=4.0, power=2.5, name="Halo"):
    """Soft radial glow billboard facing the camera (a light's bloom in the haze, readable at any distance)."""
    bpy.ops.mesh.primitive_plane_add(size=2 * radius, location=loc)
    ob = bpy.context.active_object
    ob.name = name
    ob.rotation_euler = (Vector(cam_loc) - Vector(loc)).to_track_quat('Z', 'Y').to_euler()
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    tc = N.new("ShaderNodeTexCoord")
    vm = N.new("ShaderNodeVectorMath"); vm.operation = 'LENGTH'
    L.new(tc.outputs["Object"], vm.inputs[0])
    sc = N.new("ShaderNodeMath"); sc.operation = 'DIVIDE'; sc.inputs[1].default_value = radius
    L.new(vm.outputs["Value"], sc.inputs[0])
    inv = N.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; inv.use_clamp = True
    L.new(sc.outputs[0], inv.inputs[1])
    pw = N.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = power
    L.new(inv.outputs[0], pw.inputs[0])
    st = N.new("ShaderNodeMath"); st.operation = 'MULTIPLY'; st.inputs[1].default_value = strength
    L.new(pw.outputs[0], st.inputs[0])
    em = N.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*S.hex_rgb(hexcol), 1)
    L.new(st.outputs[0], em.inputs["Strength"])
    tr = N.new("ShaderNodeBsdfTransparent")
    add = N.new("ShaderNodeAddShader")
    L.new(tr.outputs[0], add.inputs[0])
    L.new(em.outputs[0], add.inputs[1])
    L.new(add.outputs[0], out.inputs["Surface"])
    m.blend_method = 'BLEND'
    m.shadow_method = 'NONE'
    ob.data.materials.append(m)
    ob.visible_shadow = False
    return ob


def lane_marks(rpts, offsets=(-9.5, 0.0, 9.5), dash=7.0, gap=11.0, width=0.5, hexcol="8f8a7d", lift=0.32, seed=3,
               name="LaneMarks"):
    """Faded dashed lane paint along a ribbon road (one mesh); some dashes missing."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    acc = 0.0
    for i in range(1, len(rpts) - 1):
        p = rpts[i]
        d = (rpts[i + 1] - rpts[i - 1]).normalized()
        r = Vector((d.y, -d.x, 0))
        seglen = (rpts[i + 1] - rpts[i]).length
        acc += seglen
        if (acc % (dash + gap)) > dash:
            continue
        for off in offsets:
            if rnd.random() < 0.3:
                continue
            c = p + r * off
            a = c - d * seglen * 0.5 - r * width / 2
            b = c + d * seglen * 0.5 - r * width / 2
            vs = []
            for q in (a, b, b + r * width, a + r * width):
                vs.append(bm.verts.new((q.x, q.y, S.ground_z(q.x, q.y) + lift)))
            bm.faces.new(vs)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = _link(bpy.data.objects.new(name, me))
    ob.data.materials.append(mat_solid(hexcol, 0.8, 0.0, name))
    return ob


def polar_scatter(rels, cam_xy, az0, az1, r0, r1, count, seed=0, min_dist=16.0, sink=0.6, tilt=5.0, avoid=None,
                  far_scale=1.0):
    """Scatter pieces inside a view wedge from cam_xy (azimuths in degrees, clockwise from north)."""
    rnd = random.Random(seed)
    pts, tries = [], 0
    while len(pts) < count and tries < count * 30:
        tries += 1
        r = math.sqrt(rnd.uniform(r0 * r0, r1 * r1))
        a = math.radians(rnd.uniform(az0, az1))
        x, y = cam_xy[0] + r * math.sin(a), cam_xy[1] + r * math.cos(a)
        md = min_dist * (1 + (far_scale - 1) * (r - r0) / max(r1 - r0, 1))
        if avoid and avoid(x, y):
            continue
        if any((x - px) ** 2 + (y - py) ** 2 < md * md for px, py in pts[-400:]):
            continue
        pts.append((x, y))
        t = (rnd.uniform(-tilt, tilt), rnd.uniform(-tilt, tilt))
        S.place_on_ground(rnd.choice(rels), x, y, rnd.uniform(0, 360), 1.0, sink, t)
    return pts
