"""
Intro video "The Mutant Revolution" (design/specs/Story_and_Intro.md, section 4): five cards, 19 s of 3D,
then a 2.5 s logo card.

    python make_intro_video.py portrait                    # Professor Helix portraits (smile + talking)
    python make_intro_video.py render [--quick] [--frames A-B] [--stills]
    python make_intro_video.py compose                     # text, portrait, sound -> mp4

render writes plain 3D frames to FRAMES; compose (no Blender needed) adds the text, the Professor, the
flash and the end card, synthesises the sound and encodes ../marketing/intro/Intro_Revolution.mp4.

Coordinates: Roblox (x, z) is Blender (x, -z); island tops are Blender z = 0 (Roblox y = 4).
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

OUT = os.path.normpath(os.path.join(HERE, "..", "marketing", "intro"))
WORK = os.environ.get("SAM_INTRO_WORK", os.path.join(__import__("tempfile").gettempdir(), "sam_intro"))
FRAMES = os.path.join(WORK, "frames")
FPS = 24
W, H = 1280, 720

# ---- timeline (seconds) ------------------------------------------------------------------------------
CARDS = [  # start, end
    (0.0, 3.0),     # 1 crater: title
    (3.0, 7.0),     # 2 fly over the Wilds
    (7.0, 11.0),    # 3 the Splice Lab, shield shimmer
    (11.0, 15.0),   # 4 your lab, Professor
    (15.0, 19.0),   # 5 you and your Slug, Professor
]
END_3D = 19.0
END_CARD = 2.6
N3D = int(END_3D * FPS)            # 456 rendered frames: 0 .. 455

# ---- the Feral Wilds (Blender XY) ---------------------------------------------------------------------
W_C = (360.0, 170.0)
_d = math.hypot(*W_C)
TO_LAB = (-W_C[0] / _d, -W_C[1] / _d)


def wpt(dist, side=0.0):
    """Point `dist` studs from the Wilds centre towards the Lab, `side` studs to the left of that line."""
    return (W_C[0] + TO_LAB[0] * dist - TO_LAB[1] * side, W_C[1] + TO_LAB[1] * dist + TO_LAB[0] * side)


SHORE, JUNGLE, CRATER = wpt(85), W_C, wpt(-85)

FERALS = [  # name, area, body, traits, scale   (08_Combat.md enemy table)
    ("GooSlime", "Shore", "Blob", ["Slime", "Element_Acid"], 1.0),
    ("LabRat", "Shore", "Slug", ["Tail", "Horns"], 1.0),
    ("Escapee", "Shore", "Frog", ["ExtraEyes", "Element_Water"], 1.05),
    ("AcidToad", "Jungle", "Frog", ["Slime", "Spikes", "Element_Acid"], 1.15),
    ("SparkBeetle", "Jungle", "Crab", ["Horns", "Spikes", "Element_Lightning"], 1.15),
    ("EmberImp", "Jungle", "Bat", ["Horns", "Element_Fire"], 1.1),
    ("TideSerpent", "Crater", "Worm", ["Tail", "Element_Water"], 1.2),
    ("StormBat", "Crater", "Bat", ["Wings", "ExtraEyes", "Element_Lightning"], 1.25),
    ("MagmaCrab", "Crater", "Crab", ["Spikes", "Crystal", "Element_Fire"], 1.35),
]
AREA_C = {"Shore": SHORE, "Jungle": JUNGLE, "Crater": CRATER}


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def ease_io(t):
    t = min(max(t, 0.0), 1.0)
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def lerp3(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


# ---- camera path: (eye, target, lens) for a time in seconds ------------------------------------------
def _crater_cam(push):
    """From the sea side of the Crater, looking back towards the Lab (so the pull-back shows it far away)."""
    d = 48 - 14 * push
    eye = (CRATER[0] - TO_LAB[0] * d - TO_LAB[1] * 13, CRATER[1] - TO_LAB[1] * d + TO_LAB[0] * 13, 14 - 3 * push)
    return eye, (CRATER[0], CRATER[1], 7.5)


WIDE_WILDS = (wpt(-245, 30) + (105.0,), wpt(25) + (0.0,))
LAB_WIDE_A = ((0.0, -168.0, 104.0), (0.0, 4.0, 0.0))
LAB_WIDE_B = ((0.0, -140.0, 84.0), (0.0, 8.0, 0.0))
CAM_CLEAR = [(_crater_cam(0.0)[0][:2], 22.0), (_crater_cam(0.5)[0][:2], 22.0), (_crater_cam(1.0)[0][:2], 22.0)]
LAB2 = (0.0, 43.4)                      # lab 2: north side, middle (Blender XY)
LAB_CAM = ((15.0, -9.0, 17.0), (1.0, 34.0, 2.0))
PLAYER_CAM_A = ((-17.0, -5.0, 9.0), (12.0, -0.5, 3.0))    # down the street behind you, towards the Wilds pad
PLAYER_CAM_B = ((-13.5, -3.6, 7.0), (12.0, -0.5, 3.2))


def camera_at(t):
    """Eye, target and lens at time t (s)."""
    if t < 3.0:                                     # 1: slow push in on the Abomination
        e, g = _crater_cam(ease(t / 3.0))
        return e, g, 32.0
    if t < 7.0:                                     # 2: rise and pull back over the whole Wilds, then drift
        e0, g0 = _crater_cam(1.0)
        k = ease_io((t - 3.0) / 1.9)
        e1, g1 = WIDE_WILDS
        drift = ease((t - 4.9) / 2.1) if t > 4.9 else 0.0
        e1 = (e1[0] + 16 * drift * -TO_LAB[1], e1[1] + 16 * drift * TO_LAB[0], e1[2] - 5 * drift)
        return lerp3(e0, e1, k), lerp3(g0, g1, k), 32.0 - 8.0 * k
    if t < 11.0:                                    # 3: the Splice Lab, slow push in
        k = ease((t - 7.0) / 4.0)
        return lerp3(LAB_WIDE_A[0], LAB_WIDE_B[0], k), lerp3(LAB_WIDE_A[1], LAB_WIDE_B[1], k), 26.0
    if t < 15.0:                                    # 4: swoop down to your lab
        k = ease_io((t - 11.0) / 1.6)
        e0, g0 = LAB_WIDE_B
        e1, g1 = LAB_CAM
        hold = ease((t - 12.6) / 2.4) if t > 12.6 else 0.0
        e1 = (e1[0] - 3.0 * hold, e1[1] + 2.0 * hold, e1[2] - 1.0 * hold)
        arc = math.sin(math.pi * k) * 18.0          # lift the path so it clears the labs
        e = lerp3(e0, e1, k)
        return (e[0], e[1], e[2] + arc), lerp3(g0, g1, k), 26.0 + 4.0 * k
    k = ease_io((t - 15.0) / 1.3)                   # 5: back to you at the spawn
    e0, g0 = LAB_CAM
    e0 = (e0[0] - 3.0, e0[1] + 2.0, e0[2] - 1.0)
    e1, g1 = PLAYER_CAM_A
    hold = ease((t - 16.3) / 2.7) if t > 16.3 else 0.0
    e1 = lerp3(e1, PLAYER_CAM_B[0], hold)
    g1 = lerp3(g1, PLAYER_CAM_B[1], hold)
    return lerp3(e0, e1, k), lerp3(g0, g1, k), 30.0 + 2.0 * k


# ============================================================================================
# Blender part
# ============================================================================================
def _blender():
    import bpy  # noqa: F401
    import make_marketing as mk
    import make_design_maps as dm
    import render_hub as rh
    import showcase
    from sam import core
    return bpy, mk, dm, rh, showcase, core


def setup(res_scale=1.0, samples=10):
    bpy, mk, dm, rh, showcase, core = _blender()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(mk.TMP)["Normal"]
    core.setup_render(res=512, samples=samples)
    mk.RIG = core._RIG
    sc = bpy.context.scene
    sc.render.film_transparent = False
    sc.render.resolution_x, sc.render.resolution_y = int(W * res_scale), int(H * res_scale)
    sc.render.fps = FPS
    sc.render.use_persistent_data = True
    sc.cycles.max_bounces = 3
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 4
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.04
    sc.render.image_settings.color_mode = "RGB"
    mk.COLL = core.ensure_collection("IntroVideo")
    mk.RIG["ground"].hide_render = True
    return sc


# ---- object helpers ----------------------------------------------------------------------------------
_TPL = {}


def _copy(objs):
    bpy, mk = _blender()[:2]
    out = []
    for ob in objs:
        c = ob.copy()                 # shares the mesh with the template
        c.parent = None
        mk.COLL.objects.link(c)
        out.append(c)
    return out


def rig(objs, loc, rz=0.0, s=1.0, name="rig"):
    """Parent parts (built at the origin) to an empty that carries the placement and the animation."""
    bpy, mk = _blender()[:2]
    e = bpy.data.objects.new(name, None)
    mk.COLL.objects.link(e)
    e.location = loc
    e.rotation_euler = (0, 0, math.radians(rz))
    e.scale = (s, s, s)
    for ob in objs:
        ob.parent = e
        ob.location = (0, 0, 0)
        ob.rotation_euler = (0, 0, 0)
        ob.scale = (1, 1, 1)
    mk.SCENE.extend(objs + [e])
    return e


def prop_tpl(name):
    """Build a prop once; later calls give linked copies (shared meshes). Returns (objs, (min, max))."""
    bpy, mk, dm, rh, showcase, core = _blender()
    if name not in _TPL:
        objs = mk.build(name)
        _TPL[name] = (objs, core.bbox(objs))
        return objs, _TPL[name][1]
    return _copy(_TPL[name][0]), _TPL[name][1]


def mutant_tpl(key, body, traits, aura="Normal"):
    bpy, mk, dm, rh, showcase, core = _blender()
    if key in _TPL:
        return _copy(_TPL[key][0])
    objs = mk.build("Kit_" + body)
    vis = showcase.visible_parts(objs, traits, aura)
    for ob in objs:
        if ob not in vis:
            bpy.data.objects.remove(ob)
    if aura != "Normal":
        mat = mk.aura_material(aura)
        for ob in vis:
            if ob["sam_cls"] == "paint" and not ob["sam_group"].startswith(("Aura_", "Element_")):
                ob.data.materials[0] = mat
    _TPL[key] = (vis, None)
    return vis


def stand(name, x, y, rz, s=1.0, ground=0.0):
    """A prop with its footprint centre on Blender (x, y), turned rz degrees, bottom on `ground`."""
    bpy, mk, dm, rh, showcase, core = _blender()
    objs, (mn, mx) = prop_tpl(name)
    c = ((mn.x + mx.x) / 2, (mn.y + mx.y) / 2)
    o = rh.rot(rz, c)
    return rig(objs, (x - o[0] * s, y - o[1] * s, ground - mn.z * s), rz, s, name)


def yaw_towards(x, y, fx, fy):
    """rz (degrees) that turns a model's front (-Y) from (x, y) towards (fx, fy)."""
    return math.degrees(math.atan2(fx - x, -(fy - y)))


def disc(name, cx, cy, r, top, thick, color, verts=96):
    bpy, mk = _blender()[:2]
    import bmesh
    me = bpy.data.meshes.new(name)
    ob = bpy.data.objects.new(name, me)
    mk.COLL.objects.link(ob)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r, radius2=r, depth=thick)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = False
    ob.location = (cx, cy, top - thick / 2)
    me.materials.append(mk.flat_material(name, color, 0.7))
    mk.SCENE.append(ob)
    return ob


# ---- animation baking (one key per frame) --------------------------------------------------------------
def bake(ob, fn, frames=range(N3D)):
    """fn(frame) -> (loc, rot_euler_radians, scale)."""
    import bpy
    sc = bpy.context.scene
    for f in frames:
        loc, rot, scl = fn(f)
        ob.location, ob.rotation_euler, ob.scale = loc, rot, scl
        ob.keyframe_insert("location", frame=f)
        ob.keyframe_insert("rotation_euler", frame=f)
        ob.keyframe_insert("scale", frame=f)
    sc.frame_set(0)


def hopper(e, home, area_r, seed, hop_h=1.3, period=0.75, wander=6.0):
    """A feral that hops around a small circle near home, facing where it goes."""
    rnd = random.Random(seed)
    phase = rnd.random() * period
    a0 = rnd.random() * math.tau
    w = rnd.choice((-1, 1)) * rnd.uniform(0.12, 0.22)      # rad/s along the circle
    s0 = e.scale[0]

    def fn(f):
        t = f / FPS
        a = a0 + w * t
        x, y = home[0] + math.cos(a) * wander, home[1] + math.sin(a) * wander
        dx, dy = -math.sin(a) * w, math.cos(a) * w
        rz = math.atan2(dx, -dy)
        u = ((t + phase) % period) / period
        if u < 0.6:
            z = hop_h * math.sin(math.pi * u / 0.6)
            sq = 1.0 + 0.08 * math.sin(math.pi * u / 0.6)
        else:
            z = 0.0
            sq = 1.0 - 0.16 * math.sin(math.pi * (u - 0.6) / 0.4)
        sxy = 1.0 / math.sqrt(sq)
        return (x, y, z + 0.1), (0, 0, rz), (s0 * sxy, s0 * sxy, s0 * sq)
    bake(e, fn)


def abomination_anim(e):
    base = tuple(e.location)
    s0 = e.scale[0]
    rz0 = e.rotation_euler[2]

    def fn(f):
        t = f / FPS
        lean, yaw, sz, rise = 0.0, 0.0, 1.0, 0.0
        if t < 0.45:                                  # crouch
            k = ease(t / 0.45)
            sz, lean = 1.0 - 0.08 * k, 0.05 * k
        elif t < 0.8:                                 # rear up
            k = ease((t - 0.45) / 0.35)
            sz, lean, rise = 0.92 + 0.18 * k, 0.05 - 0.3 * k, 1.6 * k
        elif t < 2.2:                                 # roar: head shake, decaying
            k = (t - 0.8) / 1.4
            sz = 1.1 - 0.04 * math.sin(k * 30)
            lean, rise = -0.25 + 0.1 * k, 1.6 - 0.6 * k
            yaw = math.radians(11) * math.sin(k * math.tau * 4.5) * (1 - k)
        elif t < 2.8:                                 # settle
            k = ease((t - 2.2) / 0.6)
            sz, lean, rise = 1.06 - 0.06 * k, -0.15 + 0.15 * k, 1.0 - 1.0 * k
        else:                                         # idle bob and sway
            sz = 1.0 + 0.03 * math.sin(t * 3.1)
            rise = 0.25 * (1 + math.sin(t * 3.1))
            yaw = math.radians(5) * math.sin(t * 1.3)
        sxy = 1.0 / math.sqrt(sz)
        return (base[0], base[1], base[2] + rise), (lean, 0.0, rz0 + yaw), (s0 * sxy, s0 * sxy, s0 * sz)
    bake(e, fn)


def wobble(e, speed=2.4, amount=0.05, bob=0.0, seed=0):
    base = tuple(e.location)
    s0 = e.scale[0]
    rz0 = e.rotation_euler[2]
    ph = random.Random(seed).random() * 6

    def fn(f):
        t = f / FPS + ph
        sz = 1.0 + amount * math.sin(t * speed * math.tau / 2)
        sxy = 1.0 / math.sqrt(sz)
        return ((base[0], base[1], base[2] + bob * (1 + math.sin(t * speed * math.tau / 2))),
                (0, 0, rz0 + 0.06 * math.sin(t * 0.9)), (s0 * sxy, s0 * sxy, s0 * sz))
    bake(e, fn)


# ---- scene ------------------------------------------------------------------------------------------
def wilds_island():
    bpy, mk, dm, rh, showcase, core = _blender()
    rnd = random.Random(7)
    disc("Wilds_Sand", W_C[0], W_C[1], 150, 0.0, 8.0, "#F4DFA6")
    gx, gy = wpt(-40)
    disc("Wilds_Grass", gx, gy, 112, 0.03, 1.0, "#7FD35B")
    disc("Wilds_JungleFloor", W_C[0], W_C[1], 52, 0.05, 0.5, "#62C653")
    disc("Wilds_CraterRim", CRATER[0], CRATER[1], 50, 0.07, 0.5, "#B07A4C")
    disc("Wilds_Crater", CRATER[0], CRATER[1], 44, 0.09, 0.5, "#959084")

    def far(p, pts, d):
        return all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > d * d for q in pts)

    used = [SHORE, CRATER, wpt(118), wpt(132, 10), wpt(132, -10), wpt(122, 22), wpt(126, -28)]
    keep_clear = [(SHORE, 20), (CRATER, 21), (wpt(125), 22)] + CAM_CLEAR

    def spot(center, r0, r1, sep=7.0, tries=60, avoid=()):
        for _ in range(tries):
            a = rnd.random() * math.tau
            r = rnd.uniform(r0, r1)
            p = (center[0] + math.cos(a) * r, center[1] + math.sin(a) * r)
            if math.hypot(p[0] - W_C[0], p[1] - W_C[1]) > 142:
                continue
            if any(math.hypot(p[0] - c[0], p[1] - c[1]) < rr for c, rr in list(keep_clear) + list(avoid)):
                continue
            if far(p, used, sep):
                used.append(p)
                return p
        return None

    def scatter(name, center, r0, r1, n, smin, smax, sep=7.0, ground=0.03, avoid=()):
        for _ in range(n):
            p = spot(center, r0, r1, sep, avoid=avoid)
            if p:
                stand(name, p[0], p[1], rnd.uniform(0, 360), rnd.uniform(smin, smax), ground)

    # placed props from the layout (signs, pads, quest board, the two arenas)
    for isl, what, model_, pos, note in dm.PLACEMENTS:
        if isl != "Wilds" or model_ == "-":
            continue
        x, y = pos[0], -pos[1]
        fx, fz = dm.face_point(isl, what, model_, pos)
        stand(model_, x, y, yaw_towards(x, y, fx, -fz), 1.0, 0.03 if "Altar" not in model_ else 0.1)
    # the Shore: palms along the beach, shells, rocks, goo puddles
    for k in range(18):
        a = math.atan2(TO_LAB[1], TO_LAB[0]) + math.radians(-80 + 160 * k / 17)
        r = rnd.uniform(122, 140)
        p = (W_C[0] + math.cos(a) * r, W_C[1] + math.sin(a) * r)
        if far(p, used, 9):
            used.append(p)
            stand("Decor_PalmTree", p[0], p[1], rnd.uniform(0, 360), rnd.uniform(1.5, 2.0), 0.0)
    scatter("Decor_BeachShells", SHORE, 18, 50, 10, 1.2, 1.6, 5)
    scatter("Decor_Rocks", SHORE, 18, 50, 7, 1.2, 1.8, 6)
    scatter("Decor_SlimePuddle", SHORE, 16, 42, 6, 1.0, 1.4, 6)
    # the Jungle: big trees, mutant trees, mushrooms, ferns, bushes
    no_crater = [(CRATER, 54)]
    scatter("Decor_JungleTree", JUNGLE, 10, 62, 30, 1.2, 1.7, 13, avoid=no_crater)
    scatter("Decor_MutantTree", JUNGLE, 10, 60, 8, 1.3, 1.7, 10, avoid=no_crater)
    scatter("Decor_MushroomBig", JUNGLE, 8, 55, 8, 1.0, 1.4, 8, avoid=no_crater)
    scatter("Decor_Fern", JUNGLE, 5, 60, 24, 1.2, 1.8, 5, avoid=no_crater)
    scatter("Decor_Bush", wpt(-40), 40, 105, 22, 1.2, 1.8, 9, avoid=no_crater)
    scatter("Decor_JungleTree", wpt(-40), 60, 108, 16, 1.2, 1.6, 14, avoid=no_crater)
    # the Crater: rim rocks, lava pools, smoking vents, glow
    for k in range(26):
        a = math.tau * k / 26 + rnd.uniform(-0.05, 0.05)
        r = rnd.uniform(45, 50)
        p = (CRATER[0] + math.cos(a) * r, CRATER[1] + math.sin(a) * r)
        if math.hypot(p[0] - W_C[0], p[1] - W_C[1]) < 145 and _clear_of_cam(p, 14):
            stand("Decor_VolcanicRock", p[0], p[1], rnd.uniform(0, 360), rnd.uniform(1.8, 2.8), 0.05)
    for k in range(8):
        p = spot(CRATER, 22, 40, 9)
        if p:
            stand("Decor_LavaPool", p[0], p[1], rnd.uniform(0, 360), rnd.uniform(1.4, 2.0), 0.09)
            if k < 5:
                lt = bpy.data.lights.new("LavaGlow%d" % k, "POINT")
                lt.energy = 2500
                lt.color = (1.0, 0.45, 0.12)
                lt.shadow_soft_size = 4
                lo = bpy.data.objects.new("LavaGlow%d" % k, lt)
                mk.COLL.objects.link(lo)
                lo.location = (p[0], p[1], 3.0)
                mk.SCENE.append(lo)
    scatter("Decor_SmokingVent", CRATER, 22, 40, 6, 1.3, 1.7, 8, 0.09)
    scatter("Decor_VolcanicRock", CRATER, 22, 40, 8, 1.0, 1.6, 6, 0.09)


def _clear_of_cam(p, r):
    return all(math.hypot(p[0] - c[0], p[1] - c[1]) > max(r, rr) for c, rr in CAM_CLEAR)


def ferals():
    rnd = random.Random(11)
    for i, (key, area, body, traits, s) in enumerate(FERALS):
        c = AREA_C[area]
        for j in range(3 if area != "Crater" else 4):
            for _ in range(80):
                a = rnd.random() * math.tau
                r = rnd.uniform(14 if area != "Jungle" else 8, 36)
                p = (c[0] + math.cos(a) * r, c[1] + math.sin(a) * r)
                if area in ("Shore", "Crater") and r < 22:
                    continue
                if math.hypot(p[0] - W_C[0], p[1] - W_C[1]) < 135 and _clear_of_cam(p, 24):
                    break
            objs = mutant_tpl(key, body, traits + ["Feral"])
            e = rig(objs, (p[0], p[1], 0.1), 0, s * 1.15, "Feral_" + key)
            hopper(e, p, 6, seed=100 * i + j, hop_h=rnd.uniform(0.9, 1.5), period=rnd.uniform(0.6, 0.85),
                   wander=rnd.uniform(3, 7))


def bosses():
    ab = mutant_tpl("Abomination", "Worm", ["Giant", "Spikes", "ExtraEyes", "Horns", "Feral"], "Diamond")
    rz = yaw_towards(CRATER[0], CRATER[1], CRATER[0] - TO_LAB[0], CRATER[1] - TO_LAB[1])   # faces the camera
    e = rig(ab, (CRATER[0], CRATER[1], 0.35), rz + 14, 1.9 * 1.45 * 1.15, "Boss_Abomination")
    abomination_anim(e)
    bg = mutant_tpl("BigGoo", "Blob", ["Slime", "Giant", "Feral", "Element_Acid"], "Diamond")
    rz = yaw_towards(SHORE[0], SHORE[1], SHORE[0] + TO_LAB[0], SHORE[1] + TO_LAB[1])
    e = rig(bg, (SHORE[0], SHORE[1], 0.3), rz, 2.0 * 1.45, "Boss_BigGoo")
    wobble(e, speed=1.6, amount=0.07, bob=0.2, seed=3)


def player_and_pet():
    """A stand-in Roblox player at the spawn, facing north (+Y), and the starter Slug beside them."""
    bpy, mk, dm, rh, showcase, core = _blender()
    b = core.Builder("Video_Player", mk.COLL)
    for sx in (-1, 1):
        b.box((sx * 0.5, 0, 1.0), (0.95, 0.95, 2.0), "Navy", bevel=0.12)
        b.box((sx * 1.5, 0, 3.0), (0.95, 0.95, 2.0), "LabTeal", bevel=0.12)
        b.box((sx * 1.5, 0, 1.75), (0.9, 0.9, 0.55), "Peach", bevel=0.12)
    b.box((0, 0, 3.0), (2.0, 1.0, 2.0), "LabTeal", bevel=0.14)
    b.box((0, 0.52, 3.1), (1.3, 0.2, 1.3), "LabTealDark", bevel=0.1)        # back logo patch
    b.box((0, 0, 4.62), (1.25, 1.2, 1.2), "Peach", bevel=0.3, bseg=3)
    b.box((0, 0.08, 5.05), (1.34, 1.3, 0.5), "Brown", bevel=0.2, bseg=3)     # hair
    b.box((0, 0.5, 4.75), (1.3, 0.35, 0.9), "Brown", bevel=0.15)
    for sx in (-1, 1):
        b.sphere((sx * 0.25, -0.6, 4.7), (0.09, 0.05, 0.14), "Pupil", segs=10, rings=6)
    objs = b.finalize()
    e = rig(objs, (0.0, 0.0, 0.1), 90.0, 1.0, "Player")    # front (-Y) turned to face +X: the Wilds travel pad
    base = tuple(e.location)

    def breathe(f):
        t = f / FPS
        return ((base[0], base[1], base[2]), (0, 0, math.radians(90 + 4 * math.sin(t * 0.8))),
                (1.0, 1.0, 1.0 + 0.012 * math.sin(t * 2.4)))
    bake(e, breathe)
    slug = mutant_tpl("StarterSlug", "Slug", [])
    e = rig(slug, (1.2, -3.8, 0.1), 90.0 + 20, 0.62, "Pet_Slug")
    home = (1.2, -3.8)

    def pet(f):
        t = f / FPS
        u = (t % 0.62) / 0.62
        if u < 0.55:
            z, sq = 1.0 * math.sin(math.pi * u / 0.55), 1.06
        else:
            z, sq = 0.0, 1.0 - 0.15 * math.sin(math.pi * (u - 0.55) / 0.45)
        s = 0.62
        return ((home[0] + 0.4 * math.sin(t * 1.1), home[1], 0.1 + z),
                (0, 0, math.radians(110 + 10 * math.sin(t * 1.7))), (s / math.sqrt(sq), s / math.sqrt(sq), s * sq))
    bake(e, pet)


def gene_shield():
    """A shimmering dome over the Splice Lab; visible in card 3 only."""
    bpy, mk = _blender()[:2]
    import bmesh
    me = bpy.data.meshes.new("GeneShield")
    ob = bpy.data.objects.new("GeneShield", me)
    mk.COLL.objects.link(ob)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1.0)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.02], context="VERTS")
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob.scale = (132, 108, 62)
    mat = bpy.data.materials.new("GeneShield")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.35, 1.0, 0.95, 1.0)
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(lw.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mul.inputs[0])
    nt.links.new(mul.outputs[0], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    em.inputs["Strength"].default_value = 1.6
    me.materials.append(mat)
    mk.SCENE.append(ob)
    s0, s1 = int(7.0 * FPS), int(11.0 * FPS) - 1
    for f in range(N3D):
        t = f / FPS
        vis = s0 <= f <= s1
        ob.hide_render = not vis
        ob.keyframe_insert("hide_render", frame=f)
        k = (t - 7.6) / 1.6
        a = 0.0 if not vis else (0.06 + 0.6 * math.sin(math.pi * min(max(k, 0), 1)) if 0 <= k <= 1 else 0.06)
        mul.inputs[1].default_value = a
        mul.inputs[1].keyframe_insert("default_value", frame=f)


def clouds():
    rnd = random.Random(5)
    for k in range(9):
        a = rnd.uniform(0, math.tau)
        r = rnd.uniform(230, 420)
        x, y = 180 + math.cos(a) * r, 90 + math.sin(a) * r
        stand("Decor_Cloud", x, y, rnd.uniform(0, 360), rnd.uniform(2.5, 4.0), rnd.uniform(55, 85))


def camera_anim(cam):
    import bpy
    from mathutils import Vector
    cam.rotation_mode = "QUATERNION"
    cam.data.clip_end = 3000
    cam.data.sensor_width = 36
    prev = None
    for f in range(N3D):
        t = f / FPS
        eye, tgt, lens = camera_at(t)
        if 0.7 < t < 2.0:                          # roar shake
            k = (t - 0.7) / 1.3
            amp = 0.35 * (1 - k)
            eye = (eye[0] + amp * math.sin(f * 2.1), eye[1] + amp * math.cos(f * 1.7), eye[2] + amp * math.sin(f * 2.9))
        q = (Vector(tgt) - Vector(eye)).to_track_quat("-Z", "Y")
        if prev is not None and q.dot(prev) < 0:
            q.negate()
        prev = q
        cam.location = eye
        cam.rotation_quaternion = q
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
    bpy.context.scene.frame_set(0)


def build_world(quick=False):
    bpy, mk, dm, rh, showcase, core = _blender()
    import time
    t0 = time.time()
    mk.clear_shot()
    rh.scene()                       # the Splice Lab island as World_Layout.md lays it out (sea included)
    print("lab island %.0fs" % (time.time() - t0))
    wilds_island()
    print("wilds %.0fs" % (time.time() - t0))
    for ob in [o for o in bpy.data.objects if o.get("sam_group") == "Wilds_BossAltar_Abomination_Timer"]:
        bpy.data.objects.remove(ob)          # the countdown board would hide the boss's feet from the camera
    ferals()
    bosses()
    player_and_pet()
    gene_shield()
    clouds()
    camera_anim(mk.RIG["cam"])
    sun = mk.RIG.get("sun")
    if sun:
        sun.data.energy = 3.4
    print("world %.0fs, %d objects" % (time.time() - t0, len(bpy.context.scene.objects)))


def cmd_render(argv):
    import bpy
    quick = "--quick" in argv
    stills = "--stills" in argv
    a, b = 0, N3D - 1
    if "--frames" in argv:
        a, b = (int(x) for x in argv[argv.index("--frames") + 1].split("-"))
    sc = setup(0.5 if quick else 1.0, 6 if quick else 8)
    build_world(quick)
    sc.camera = _blender()[1].RIG["cam"]
    out = os.path.join(WORK, "stills" if stills else "frames")
    os.makedirs(out, exist_ok=True)
    if stills:
        for f in [int(x) for x in os.environ.get("SAM_STILLS", "20,40,120,200,236,330,440").split(",")]:
            sc.frame_set(f)
            sc.render.filepath = os.path.join(out, "s_%04d.png" % f)
            bpy.ops.render.render(write_still=True)
        return
    sc.frame_start, sc.frame_end = a, b
    sc.render.filepath = os.path.join(out, "f_####")
    sc.render.use_overwrite = False                # resume where a stopped render left off
    sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)


def cmd_portrait(argv):
    """Professor Helix head-and-shoulders portraits on transparent backgrounds (smile and talking)."""
    import bpy
    bpy_, mk, dm, rh, showcase, core = _blender()
    from sam import models_story  # noqa: F401  (registers the model)
    sc = setup(1.0, 64)
    sc.render.film_transparent = True
    sc.render.image_settings.color_mode = "RGBA"
    os.makedirs(OUT, exist_ok=True)
    cam = mk.RIG["cam"]
    for talk in (False, True):
        mk.clear_shot()
        objs = mk.build("NPC_ProfessorHelix")
        if talk:
            mouth = [o for o in objs if o["sam_group"] == "NPC_ProfessorHelix_Mouth"]
            objs = [o for o in objs if o not in mouth]
            for ob in mouth:
                bpy.data.objects.remove(ob)
            b = core.Builder("NPC_ProfessorHelix_Mouth", mk.COLL)
            models_story.professor_mouth(b, open_mouth=True)
            objs += b.finalize()
        mk.place(objs, (0, 0, 0), 14)
        mk.aim(cam, (-4.6, -13.5, 6.0), (-0.25, 0, 4.45), lens=55)
        img = mk.render(os.path.join(mk.TMP, "prof.png"), 720, 720, 64, shadow=False)
        name = "Professor_Helix_Portrait%s.png" % ("_Talk" if talk else "")
        img.save(os.path.join(OUT, name))
        print("wrote", name)


# ============================================================================================
# Compose part (PIL + numpy + ffmpeg)
# ============================================================================================
FONT = os.path.join(HERE, "fonts", "TitanOne-Regular.ttf")
INK = "#2A1450"
MINT = "#6EE6A0"
GOLD = "#FFD84A"

LINES = [  # card, text segments [(text, colour)], kind
    (0, [("THE MUTANTS STARTED", "#FFFFFF"), ("\nA REVOLUTION!", GOLD)], "title"),
    (1, [("Led by ", "#FFFFFF"), ("The Abomination", "#FF9E40"), (", Feral mutants took over every island…", "#FFFFFF")], "sub"),
    (2, [("…except this one. ", "#FFFFFF"), ("The Splice Lab", MINT), (" is the last safe place!", "#FFFFFF")], "sub"),
    (3, [("Welcome, Splicer! Splice friendly mutants to make them ", "#FFFFFF"), ("stronger", GOLD), ("…", "#FFFFFF")], "prof"),
    (4, [("…then lead them into the Wilds and ", "#FFFFFF"), ("win our islands back!", GOLD)], "prof"),
]
TYPE_CPS = 38.0          # typewriter speed, characters per second


def _font(size):
    from PIL import ImageFont
    return ImageFont.truetype(FONT, size)


def _wrap_segments(segs, font, max_w, draw):
    """Lay coloured segments out into lines of words. A word is a list of (text, colour) runs, so a
    segment that starts without a space (",", "...") sticks to the word before it."""
    words = []
    prev = " "
    for text, col in segs:
        glue = not prev.endswith((" ", "\n")) and not text.startswith((" ", "\n"))
        prev = text
        parts = text.replace("\n", " \n ").split(" ")
        for i, part in enumerate(parts):
            if not part:
                continue
            if i == 0 and glue and words and words[-1] != "\n":
                words[-1].append((part, col))
            elif part == "\n":
                words.append("\n")
            else:
                words.append([(part, col)])
    lines, cur, cur_w = [], [], 0
    space = draw.textlength(" ", font=font)
    for w_ in words:
        if w_ == "\n":
            lines.append(cur)
            cur, cur_w = [], 0
            continue
        ww = sum(draw.textlength(t, font=font) for t, _ in w_)
        if cur and cur_w + space + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0
        cur.append(w_)
        cur_w += (space if len(cur) > 1 else 0) + ww
    if cur:
        lines.append(cur)
    return lines


def _draw_rich(img, lines, font, x, y, shown, align="left", stroke=6, line_h=None, max_w=None):
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    line_h = line_h or int(font.size * 1.22)
    space = d.textlength(" ", font=font)
    n = 0
    for li, line in enumerate(lines):
        lw = sum(d.textlength(t, font=font) for w_ in line for t, _ in w_) + space * (len(line) - 1)
        cx = x if align == "left" else x - lw / 2
        for w_ in line:
            for t, col in w_:
                vis = t[:max(0, min(len(t), shown - n))]
                if vis:
                    d.text((cx, y + li * line_h), vis, font=font, fill=col, stroke_width=stroke, stroke_fill=INK)
                cx += d.textlength(t, font=font)
                n += len(t)
            cx += space
            n += 1
    return n


def _count_chars(lines):
    return sum(sum(len(t) for t, _ in w_) + 1 for line in lines for w_ in line)


def _rounded(img, box, r, fill, outline=None, width=0):
    from PIL import ImageDraw
    ImageDraw.Draw(img).rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def _pop(t, dur=0.32):
    """0 -> 1.12 -> 1 scale over dur seconds (the toy 'pop' from Art_Style_Guide.md)."""
    if t <= 0:
        return 0.0
    if t >= dur:
        return 1.0
    k = t / dur
    if k < 0.65:
        return 1.12 * ease(k / 0.65)
    return 1.12 - 0.12 * ease((k - 0.65) / 0.35)


def overlay(frame_img, t, assets):
    """Text, Professor and effects for time t over one 3D frame (RGBA)."""
    from PIL import Image, ImageDraw, ImageFilter
    img = frame_img.convert("RGBA")
    ci = next(i for i, (a, b) in enumerate(CARDS) if a <= t < b) if t < END_3D else 4
    c0, c1 = CARDS[ci]
    lt = t - c0
    _, segs, kind = LINES[ci]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if kind == "title":
        k = _pop(lt - 0.35, 0.4)
        fade = 1.0 - ease((lt - 2.65) / 0.35)
        if k > 0 and fade > 0:
            f = _font(int(84 * max(k, 0.01)))
            tl = Image.new("RGBA", img.size, (0, 0, 0, 0))
            lines = _wrap_segments(segs, f, 2000, ImageDraw.Draw(tl))
            wob = math.sin(lt * 9) * 3 * (1 - min(lt / 2, 1))
            _draw_rich(tl, lines, f, W / 2 + wob, 92, 9999, align="center", stroke=max(2, int(11 * k)),
                       line_h=int(f.size * 1.08))
            sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
            sh.paste((42, 20, 80, 150), (0, 0), tl.split()[3])
            sh = sh.filter(ImageFilter.GaussianBlur(6))
            layer.alpha_composite(sh, (0, 8))
            layer.alpha_composite(tl)
            if fade < 1:
                layer.putalpha(layer.split()[3].point(lambda a: int(a * fade)))
    elif kind == "sub":
        f = _font(40)
        lines = _wrap_segments(segs, f, 1000, d)
        shown = int(max(0.0, lt - 0.45) * TYPE_CPS)
        a_in = ease((lt - 0.25) / 0.25)
        a_out = 1.0 - ease((lt - 3.7) / 0.3) if ci == 1 else 1.0
        a = a_in * a_out
        if a > 0:
            bh = 30 + len(lines) * 49 + 10
            box = (W / 2 - 560, H - 58 - bh, W / 2 + 560, H - 58)
            _rounded(layer, box, 26, (30, 18, 60, int(185 * a)))
            tl = Image.new("RGBA", img.size, (0, 0, 0, 0))
            _draw_rich(tl, lines, f, W / 2, box[1] + 22, shown, align="center", stroke=5, line_h=49)
            tl.putalpha(tl.split()[3].point(lambda v: int(v * a)))
            layer.alpha_composite(tl)
    else:   # Professor: portrait slides in on the left, a dialogue box with his name tag
        talk_t = max(0.0, lt - (0.55 if ci == 3 else 0.3))
        f = _font(36)
        box = (300, H - 196, W - 70, H - 46)
        lines = _wrap_segments(segs, f, box[2] - box[0] - 70, d)
        total = _count_chars(lines)
        shown = int(talk_t * TYPE_CPS)
        slide = ease((t - 11.25) / 0.45)
        bx = int(-340 + 340 * slide)
        a = ease((t - 11.35) / 0.3)
        _rounded(layer, box, 30, (24, 16, 52, int(225 * a)), outline=MINT + "ff" if a > 0.99 else None, width=5)
        if a > 0.99:
            tag = (box[0] + 34, box[1] - 26, box[0] + 34 + 310, box[1] + 22)
            _rounded(layer, tag, 22, MINT)
            d.text(((tag[0] + tag[2]) / 2, (tag[1] + tag[3]) / 2 + 1), "PROFESSOR HELIX", font=_font(28),
                   fill=INK, anchor="mm")
            tl = Image.new("RGBA", img.size, (0, 0, 0, 0))
            _draw_rich(tl, lines, f, box[0] + 40, box[1] + 38, shown, stroke=4, line_h=46)
            layer.alpha_composite(tl)
            if shown >= total and ci == 4 and lt > 3.1:
                # tap-to-continue arrow bobbing in the corner
                yy = box[3] - 30 + 5 * math.sin(lt * 9)
                d.polygon([(box[2] - 52, yy - 9), (box[2] - 30, yy - 9), (box[2] - 41, yy + 6)], fill=MINT)
        talking = shown < total and int(t * 9) % 2 == 0
        por = assets["talk" if talking else "smile"]
        bob = 4 * math.sin(t * 5.5) if shown < total else 2 * math.sin(t * 2)
        layer.alpha_composite(por, (bx + 6, int(H - por.height + 14 + bob)))
    img.alpha_composite(layer)
    # white flash on the cut from the Wilds to the Lab
    if 7.0 <= t < 7.4:
        k = 1.0 - (t - 7.0) / 0.4
        img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(255 * k))))
    if 6.85 <= t < 7.0:
        k = (t - 6.85) / 0.15
        img.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, int(255 * k))))
    # fade in from black at the very start
    if t < 0.4:
        img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, int(255 * (1 - t / 0.4)))))
    return img.convert("RGB")


def end_card(last, t, logo):
    """Logo card over a blurred, darkened last frame."""
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
    k = ease(t / 0.4)
    bg = last.filter(ImageFilter.GaussianBlur(10 * k))
    bg = ImageEnhance.Brightness(bg).enhance(1.0 - 0.35 * k).convert("RGBA")
    s = _pop(t - 0.2, 0.45)
    if s > 0:
        lw = int(760 * s)
        lg = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
        bg.alpha_composite(lg, (int(W / 2 - lg.width / 2), int(300 - lg.height / 2)))
    a = ease((t - 0.8) / 0.35)
    if a > 0:
        f = _font(46)
        tl = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(tl)
        d.text((W / 2, 560), "Splice. Train. Win the islands back!", font=f, fill="#FFFFFF", anchor="mm",
               stroke_width=6, stroke_fill=INK)
        tl.putalpha(tl.split()[3].point(lambda v: int(v * a)))
        bg.alpha_composite(tl)
    if t > END_CARD - 0.35:
        bg.alpha_composite(Image.new("RGBA", bg.size, (0, 0, 0, int(255 * ease((t - END_CARD + 0.35) / 0.35)))))
    return bg.convert("RGB")


# ---- sound -------------------------------------------------------------------------------------------------
SR = 44100


def synth_audio(total):
    import numpy as np
    n = int(total * SR)
    out = np.zeros(n)
    rng = np.random.default_rng(3)

    def add(sig, at, gain=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if i < n:
            out[i:j] += sig[:j - i] * gain

    def env(length, a=0.005, r=0.2):
        m = int(length * SR)
        e = np.ones(m)
        ai = max(1, int(a * SR))
        e[:ai] = np.linspace(0, 1, ai)
        e *= np.exp(-np.arange(m) / (r * SR))
        return e

    def tone(freq, length, kind="sine"):
        tt = np.arange(int(length * SR)) / SR
        ph = 2 * np.pi * np.cumsum(np.broadcast_to(freq, tt.shape)) / SR
        if kind == "sine":
            return np.sin(ph)
        if kind == "tri":
            return 2 / np.pi * np.arcsin(np.sin(ph))
        if kind == "square":
            return np.tanh(4 * np.sin(ph))
        return ((ph / (2 * np.pi)) % 1.0) * 2 - 1       # saw

    def lowpass(sig, a):
        y = np.empty_like(sig)
        acc = 0.0
        for i, v in enumerate(sig):
            acc += a * (v - acc)
            y[i] = acc
        return y

    def pluck(freq, length=0.9, bright=0.5):
        """Karplus-Strong string: a ukulele-ish pluck."""
        N = max(2, int(SR / freq))
        buf = rng.uniform(-1, 1, N) * bright + rng.uniform(-1, 1, N) * (1 - bright) * 0.3
        m = int(length * SR)
        y = np.empty(m)
        idx = 0
        for i in range(m):
            v = buf[idx]
            nxt = buf[(idx + 1) % N]
            buf[idx] = 0.497 * (v + nxt)
            y[i] = v
            idx = (idx + 1) % N
        return y * env(length, 0.002, length * 0.6)

    def noise(length):
        return rng.uniform(-1, 1, int(length * SR))

    # 1. drum hit + silly roar
    tt = np.arange(int(0.9 * SR)) / SR
    boom = np.sin(2 * np.pi * np.cumsum(45 + 90 * np.exp(-tt * 9)) / SR) * np.exp(-tt * 4.5)
    add(boom, 0.38, 0.9)
    add(lowpass(noise(0.15), 0.25) * env(0.15, 0.001, 0.04), 0.38, 0.5)
    L = 1.5
    tt = np.arange(int(L * SR)) / SR
    pitch = 120 + 60 * np.sin(np.pi * np.minimum(tt / L, 1)) - 25 * tt
    vib = 1 + 0.09 * np.sin(2 * np.pi * 7.5 * tt)
    roar = tone(pitch * vib, L, "saw") * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * tt))
    roar = lowpass(roar, 0.12) * 1.6
    gro = lowpass(noise(L), 0.08) * 1.2
    e = np.minimum(tt / 0.12, 1) * np.minimum((L - tt) / 0.5, 1)
    add((roar + gro * 0.5) * e, 0.72, 0.55)
    # 2. whoosh as the camera flies up
    L = 1.6
    tt = np.arange(int(L * SR)) / SR
    wn = noise(L)
    y = np.empty_like(wn)
    acc = 0.0
    for i, v in enumerate(wn):
        a = 0.02 + 0.25 * math.sin(math.pi * tt[i] / L) ** 2
        acc += a * (v - acc)
        y[i] = acc
    add(y * np.sin(np.pi * tt / L) * 1.6, 3.0, 0.5)
    # 3. flash + shield shimmer
    add(lowpass(noise(0.5), 0.6) * env(0.5, 0.002, 0.12), 6.9, 0.35)
    for k, fr in enumerate((1046.5, 1318.5, 1568.0, 2093.0, 2637.0, 3136.0)):
        add(tone(fr, 1.2) * env(1.2, 0.004, 0.35) * 0.18, 7.55 + 0.07 * k)
        add(tone(fr * 1.003, 1.2) * env(1.2, 0.004, 0.35) * 0.12, 7.55 + 0.07 * k + 0.012)
    # 4. Professor talk blips while the text types
    for ci, start in ((3, 11.0 + 0.55), (4, 15.0 + 0.3)):
        chars = _count_chars(_wrap_segments(LINES[ci][1], _font(36), 840, _dummy_draw()))
        dur = chars / TYPE_CPS
        tb = start
        while tb < start + dur:
            fr = rng.uniform(520, 820)
            add(tone(fr, 0.05, "square") * env(0.05, 0.003, 0.02), tb, 0.07)
            tb += rng.uniform(0.07, 0.1)
    # 5. music: bouncy ukulele chords, bass and claps, 120 bpm, from after the roar to the end card
    beat = 0.5
    prog = [(261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]
    bass = [130.81, 110.0, 87.31, 98.0]
    m0, m1 = 2.3, END_3D + 0.6
    tb, step = m0, 0
    while tb < m1:
        bar = int((tb - m0) / (beat * 4)) % 4
        ch = prog[bar]
        strum = [0, 1, 0, 1, 1, 0, 1, 1][step % 8]
        if strum:
            for k, fr in enumerate(ch):
                add(pluck(fr * (2 if step % 2 else 1), 0.7, 0.6), tb + 0.012 * k, 0.13)
        if step % 2 == 0:
            add(tone(bass[bar], 0.42, "tri") * env(0.42, 0.005, 0.18), tb, 0.32)
        if step % 4 == 2:
            add(lowpass(noise(0.12), 0.5) * env(0.12, 0.001, 0.03), tb, 0.22)
        if step % 2 == 1:
            add(noise(0.04) * env(0.04, 0.001, 0.01), tb, 0.05)
        tb += beat / 2
        step += 1
    # 6. heroic sting + logo pop
    for k, fr in enumerate((523.25, 659.25, 783.99, 1046.5)):
        add(pluck(fr, 1.6, 0.7), 18.2 + 0.09 * k, 0.24)
    add(tone(523.25 / 2, 1.6, "tri") * env(1.6, 0.01, 0.6), 18.5, 0.3)
    swell = lowpass(noise(1.0), 0.5) * np.linspace(0, 1, SR) ** 2
    add(swell, 17.5, 0.12)
    tt = np.arange(int(0.18 * SR)) / SR
    add(np.sin(2 * np.pi * np.cumsum(300 + 1400 * tt / 0.18) / SR) * env(0.18, 0.002, 0.06), END_3D + 0.25, 0.4)
    for k, fr in enumerate((1568.0, 2093.0, 2637.0)):
        add(tone(fr, 0.6) * env(0.6, 0.003, 0.2), END_3D + 0.3 + 0.06 * k, 0.12)
    # a warm final chord that rings under the logo card
    L = END_CARD + 0.4
    tt = np.arange(int(L * SR)) / SR
    pad = sum(np.sin(2 * np.pi * fr * tt) * g for fr, g in ((261.63, 1.0), (329.63, 0.8), (392.0, 0.8), (523.25, 0.5)))
    pad *= np.minimum(tt / 0.25, 1) * np.exp(-tt / 1.6) * (1 + 0.15 * np.sin(2 * np.pi * 5 * tt))
    add(pad, END_3D + 0.05, 0.09)
    for k, fr in enumerate((2093.0, 2637.0, 3136.0, 4186.0)):
        add(tone(fr, 0.5) * env(0.5, 0.003, 0.15), END_3D + 0.9 + 0.11 * k, 0.07)
    # gentle limiter and fade out
    out = np.tanh(out * 1.1) * 0.85
    fo = int(0.5 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)
    return out


def _dummy_draw():
    from PIL import Image, ImageDraw
    return ImageDraw.Draw(Image.new("RGB", (4, 4)))


def write_wav(path, sig):
    import wave
    import numpy as np
    data = (np.clip(sig, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


def load_portraits(ph=300, keep=0.64):
    """Head-and-shoulders crops of the two portraits (same crop for both, so the mouth swap lines up)."""
    from PIL import Image
    ims = [Image.open(os.path.join(OUT, n)).convert("RGBA")
           for n in ("Professor_Helix_Portrait.png", "Professor_Helix_Portrait_Talk.png")]
    box = ims[0].getbbox()
    box = (box[0], box[1], box[2], box[1] + int((box[3] - box[1]) * keep))
    out = {}
    for key, im in zip(("smile", "talk"), ims):
        im = im.crop(box)
        out[key] = im.resize((int(im.width * ph / im.height), ph), Image.LANCZOS)
    return out


def cmd_compose(argv):
    import subprocess
    from PIL import Image
    os.makedirs(OUT, exist_ok=True)
    comp = os.path.join(WORK, "comp")
    os.makedirs(comp, exist_ok=True)
    assets = load_portraits()
    logo = Image.open(os.path.join(HERE, "..", "marketing", "Logo.png")).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    last = None
    n_end = int(END_CARD * FPS)
    for f in range(N3D + n_end):
        t = f / FPS
        if f < N3D:
            src = os.path.join(FRAMES, "f_%04d.png" % f)
            fr = Image.open(src).convert("RGB")
            if fr.size != (W, H):
                fr = fr.resize((W, H), Image.LANCZOS)
            last = fr
            out = overlay(fr, t, assets)
        else:
            out = end_card(last, t - END_3D, logo)
        out.save(os.path.join(comp, "c_%04d.png" % f))
    total = (N3D + n_end) / FPS
    wav = os.path.join(WORK, "intro.wav")
    write_wav(wav, synth_audio(total))
    mp4 = os.path.join(OUT, "Intro_Revolution.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i",
                    os.path.join(comp, "c_%04d.png"), "-i", wav, "-c:v", "libx264", "-preset", "slow", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                    mp4], check=True)
    print("wrote", mp4)
    # a storyboard: one frame from each card and the end card
    picks = [int(1.6 * FPS), int(5.5 * FPS), int(9.0 * FPS), int(14.2 * FPS), int(18.4 * FPS), int(20.6 * FPS)]
    tw, th = 640, 360
    sheet = Image.new("RGB", (tw * 3 + 40, th * 2 + 30), "#2A1450")
    for i, f in enumerate(picks):
        im = Image.open(os.path.join(comp, "c_%04d.png" % f)).resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (10 + (i % 3) * (tw + 10), 10 + (i // 3) * (th + 10)))
    sheet.save(os.path.join(OUT, "Intro_Storyboard.png"), optimize=True)
    print("wrote Intro_Storyboard.png")


if __name__ == "__main__":
    argv = sys.argv[1:]
    cmd = argv[0] if argv else "compose"
    {"render": cmd_render, "portrait": cmd_portrait, "compose": cmd_compose}[cmd](argv)
