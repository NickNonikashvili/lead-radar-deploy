"""
Splice preview video (design/specs/Splice_Animation.md): three splices in the lab, each a step more
dramatic, then a card with the 12 rarity tiers.

    1. Frog x Bat            -> Bat, Epic                    (a normal splice)
    2. Dragon x Kitsune      -> BODY MUTATION -> Reaper, Secret
    3. Ouroboros x Ouroboros -> BODY MUTATION -> Glitch, Glitched ("?@$73.gndkx!")

    python make_splice_video.py render [--quick] [--frames A-B] [--stills 30,120,...]
    python make_splice_video.py compose     # text, glitch post, sound -> ../marketing/splice/Splice_Toss.mp4

render writes plain 3D frames to FRAMES; compose (no Blender needed) adds the text, the glitch effect,
the end card and synthesised sound. Blender coordinates: Z up, models face -Y, the camera looks from -Y.
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

OUT = os.path.normpath(os.path.join(HERE, "..", "marketing", "splice"))
WORK = os.environ.get("SAM_SPLICE_WORK", os.path.join(__import__("tempfile").gettempdir(), "sam_splice"))
FRAMES = os.path.join(WORK, "frames")
FPS = 24
W, H = 1280, 720
END_CARD = 3.0

# ---- tiers (design/specs/Rarity_Tiers_and_Bodies.md, section 2) -------------------------------------
TIERS = [  # name, main, edge
    ("Common", "#9EA3B8", "#6E7488"), ("Uncommon", "#5CC23A", "#3A8F22"), ("Rare", "#4FA8FF", "#2C74D6"),
    ("Epic", "#A27BFF", "#6F45E0"), ("Legendary", "#FFB020", "#E07A00"), ("Mythic", "#FF4F7B", "#C21F4E"),
    ("Secret", "#3DFFB5", "#0E0E14"), ("Divine", "#FFE17A", "#FFF6D6"), ("Celestial", "#8FE3FF", "#B9A2FF"),
    ("Cosmic", "#FF4FD8", "#1B1446"), ("Eternal", "#FF2E4D", "#FFB020"), ("Glitched", "#00F0FF", "#FF00D4"),
]
GLITCH_REST = "?@$73.gndkx!"
GLITCH_POOL = "?@$73.gndkx!,&/)#%*<>{}|~"

# ---- timing (seconds; Splice_Animation.md section 3) -------------------------------------------------
T_POP, T_WIND, T_TOSS, T_GAP, T_SUCK, T_PIPE = 0.35, 0.25, 0.85, 0.3, 0.22, 0.45
T_CHARGE0, T_CHARGE_STEP, T_CHARGE_MAX, T_OVERLOAD = 1.7, 0.22, 4.2, 1.2
T_FLIGHT, T_REVEAL = 0.8, 2.7


def charge_time(stop_at):
    return min(T_CHARGE0 + T_CHARGE_STEP * (stop_at - 1), T_CHARGE_MAX)


SPLICES = [  # parents (body, traits), child (body, traits), tier 1..12, body mutation, power
    dict(a=("Frog", ["Horns"]), b=("Bat", []), child=("Bat", ["Horns", "Spikes"]), tier=4, mut=False,
         power=60, label="FROG  x  BAT"),
    dict(a=("Dragon", ["Glow"]), b=("Kitsune", ["Crystal"]), child=("Reaper", ["Glow", "Crystal"]), tier=7,
         mut=True, power=3420, label="DRAGON  x  KITSUNE"),
    dict(a=("Ouroboros", ["Void"]), b=("Ouroboros", ["Crown"]), child=("Glitch", ["Void"]), tier=12, mut=True,
         power=550000, label="OUROBOROS  x  OUROBOROS"),
]
if os.environ.get("SAM_SPLICE_TEST"):      # bodies that exist before the whole roster is built
    for s in SPLICES:
        s["a"] = ("Blob", s["a"][1])
        s["b"] = ("Wolf", s["b"][1])
        s["child"] = ("Wolf", s["child"][1])


def plan():
    """Absolute start times and key moments of every splice."""
    t, out = 0.4, []
    for s in SPLICES:
        stop_at = s["tier"] - 1 if s["mut"] else s["tier"]
        k = dict(s)
        k["t0"] = t
        k["a_throw"] = t + T_POP + 0.1                     # wind-up starts
        k["b_throw"] = k["a_throw"] + T_GAP
        k["a_in"] = k["a_throw"] + T_WIND + T_TOSS          # reaches the nozzle
        k["b_in"] = k["b_throw"] + T_WIND + T_TOSS
        k["charge"] = k["b_in"] + T_SUCK + T_PIPE * 0.6
        k["stop_at"] = stop_at
        k["charge_dur"] = charge_time(stop_at)
        k["overload"] = k["charge"] + k["charge_dur"] if s["mut"] else None
        k["burst"] = k["charge"] + k["charge_dur"] + (T_OVERLOAD if s["mut"] else 0.0)
        k["land"] = k["burst"] + T_FLIGHT
        k["end"] = k["land"] + T_REVEAL + (0.8 if s["tier"] >= 12 else 0.0)
        out.append(k)
        t = k["end"] + 0.35
    return out, t


PLAN, END_3D = plan()
N3D = int(math.ceil(END_3D * FPS))


def tick_times(k):
    """When the core light steps to each tier (accelerating ticks; the last at 85 % of the charge)."""
    n, acc, ts = k["stop_at"], 0.0, []
    for i in range(n):
        acc += 1.0 / (1.0 + i * 0.35)
        ts.append(acc)
    span = max(ts[-1] - ts[0], 1e-6)
    out = [k["charge"] + (x - ts[0]) / span * k["charge_dur"] * 0.85 for x in ts]
    if k["mut"]:
        out.append(k["overload"] + T_OVERLOAD - 0.05)          # the overload pushes it the last step
    return out


def tier_at(k, t):
    """Tier index (1-based) the core shows at time t, 0 before the climb."""
    shown = 0
    for i, tt in enumerate(tick_times(k)):
        if t >= tt:
            shown = i + 1
    return shown


# ---- scene layout -------------------------------------------------------------------------------------
SPLICER_XY = (0.0, 6.0)
PLAYER_XY = (-3.6, -7.8)
LAND = (1.0, -2.6)
MUT_S = 0.78                      # mutant scale in the scene (the player is ~5.3 studs tall)


def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 2


def ease_in(t):
    t = max(0.0, min(1.0, t))
    return t * t


def ease_back(t):
    t = max(0.0, min(1.0, t))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


def qbez(p0, p1, p2, t):
    u = 1 - t
    return tuple(p0[i] * u * u + p1[i] * 2 * u * t + p2[i] * t * t for i in range(3))


def hexlin(h):
    from sam.core import srgb_to_linear
    h = h.lstrip("#")
    return tuple(srgb_to_linear(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4))


def win(t, a, b):
    return a <= t < b


# ============================================================================================
# Blender part
# ============================================================================================
def _bl():
    import bpy  # noqa: F401
    import make_intro_video as iv
    iv.FPS, iv.W, iv.H = FPS, W, H
    return bpy, iv


def fx_mat(name, hexcol, strength=4.0, alpha=1.0):
    """Emission mixed with transparency; returns (mat, emission node, mix node) for keyframing."""
    bpy, _ = _bl()
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    em.inputs["Color"].default_value = hexlin(hexcol) + (1.0,)
    em.inputs["Strength"].default_value = strength
    mix.inputs[0].default_value = alpha
    for attr, val in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
        if hasattr(mat, attr):
            try:
                setattr(mat, attr, val)
            except Exception:
                pass
    return mat, em, mix


def fx_obj(name, kind, mat):
    """Unit primitive at the origin with its own material: ball, ring, disc, beam (base at 0), spark."""
    bpy, iv = _bl()
    from sam import core
    mk = iv._blender()[1]
    b = core.Builder(name, mk.COLL)
    if kind == "ball":
        b.sphere((0, 0, 0), 1.0, "EyeWhite", segs=20, rings=12)
    elif kind == "ring":
        b.torus((0, 0, 0), 1.0, 0.05, "EyeWhite", segs=48, rsegs=6)
    elif kind == "disc":
        b.cyl((0, 0, -0.02), 1.0, 0.04, "EyeWhite", segs=48)
    elif kind == "beam":
        b.cyl((0, 0, 0), 1.0, 1.0, "EyeWhite", segs=32, cap=False)
    elif kind == "spark":
        b.ico((0, 0, 0), 1.0, "EyeWhite", subdiv=0)
    ob = b.finalize()[0]
    ob.data.materials.clear()
    ob.data.materials.append(mat)
    ob.name = name
    ob.location = (0, 0, -60)
    ob.scale = (0.0001, 0.0001, 0.0001)
    mk.SCENE.append(ob)
    return ob


def key_input(sock, value, f):
    sock.default_value = value
    sock.keyframe_insert("default_value", frame=f)


def bake_fn(ob, fn, frames):
    """fn(t) -> (loc, rot_euler_radians, scale) or None (= hidden: scale 0)."""
    for f in frames:
        r = fn(f / FPS)
        if r is None:
            loc, rot, scl = ob.location[:], (0, 0, 0), (0.0001, 0.0001, 0.0001)
        else:
            loc, rot, scl = r
            if not hasattr(scl, "__len__"):
                scl = (scl, scl, scl)
        ob.location, ob.rotation_euler, ob.scale = loc, rot, scl
        ob.keyframe_insert("location", frame=f)
        ob.keyframe_insert("rotation_euler", frame=f)
        ob.keyframe_insert("scale", frame=f)


def frames_between(a, b):
    return range(max(0, int(a * FPS) - 1), min(N3D, int(math.ceil(b * FPS)) + 2))


def setup_world():
    """Bright light for the models, a dark lab backdrop for the camera (so the neon pops)."""
    bpy, _ = _bl()
    sc = bpy.context.scene
    wd = sc.world
    nt = wd.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    light = nt.nodes.new("ShaderNodeBackground")
    light.inputs[0].default_value = (0.62, 0.74, 1.0, 1.0)
    light.inputs[1].default_value = 0.42
    back = nt.nodes.new("ShaderNodeBackground")
    back.inputs[1].default_value = 1.0
    grad = nt.nodes.new("ShaderNodeTexGradient")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Window"], sep.inputs[0])
    nt.links.new(sep.outputs[1], ramp.inputs[0])
    ramp.color_ramp.elements[0].color = hexlin("#05070D") + (1.0,)
    ramp.color_ramp.elements[1].color = hexlin("#141D33") + (1.0,)
    nt.links.new(ramp.outputs[0], back.inputs[0])
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(light.outputs[0], mix.inputs[1])
    nt.links.new(back.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    del grad
    return light


def build_stage():
    bpy, iv = _bl()
    from sam import core
    mk = iv._blender()[1]
    b = core.Builder("Video_Floor", mk.COLL)
    b.cyl((0, 0, -0.3), 34.0, 0.3, "Charcoal", segs=96)
    b.cyl((SPLICER_XY[0], SPLICER_XY[1] - 1.0, 0.0), 9.5, 0.04, "LabTealDark", segs=96)
    b.torus((SPLICER_XY[0], SPLICER_XY[1] - 1.0, 0.04), 9.5, 0.07, "NeonCyan", segs=96, rsegs=6, cls="neon")
    for i in range(-5, 6):                                       # floor tile seams
        b.box((i * 4.0, -2.0, 0.005), (0.07, 44.0, 0.02), "DarkGrey", bevel=0.0)
        b.box((0.0, -2.0 + i * 4.0, 0.005), (44.0, 0.07, 0.02), "DarkGrey", bevel=0.0)
    b.cyl((LAND[0], LAND[1], 0.0), 2.0, 0.05, "Obsidian", segs=64)                  # landing pad
    b.torus((LAND[0], LAND[1], 0.05), 2.0, 0.06, "NeonCyan", segs=64, rsegs=6, cls="neon")
    b.torus((LAND[0], LAND[1], 0.05), 1.3, 0.03, "NeonCyan", segs=64, rsegs=6, cls="neon")
    mk.SCENE.extend(b.finalize())
    for name, x, y, rz, s in (("Lab_PipeSet", -12.5, 12.0, 0, 1.4), ("Lab_GooBarrel", -10.5, 7.5, 30, 1.0),
                              ("Lab_FloorLamp", 10.5, 9.0, 0, 1.2), ("Lab_BeakerTable", 12.0, 3.5, -60, 1.0),
                              ("Lab_GooBarrel", 9.5, 12.5, -20, 0.9), ("Lab_FloorLamp", -9.0, 13.0, 0, 1.2)):
        try:
            iv.stand(name, x, y, rz, s)
        except Exception as e:  # a missing decor model must not stop the video
            print("  (skipped %s: %s)" % (name, e))


def build_player():
    bpy, iv = _bl()
    from sam import core
    mk = iv._blender()[1]
    b = core.Builder("Video_Player", mk.COLL)
    for sx in (-1, 1):
        b.box((sx * 0.5, 0, 1.0), (0.95, 0.95, 2.0), "Navy", bevel=0.12)
        b.box((sx * 1.5, 0, 3.0), (0.95, 0.95, 2.0), "LabTeal", bevel=0.12)
        b.box((sx * 1.5, 0, 1.75), (0.9, 0.9, 0.55), "Peach", bevel=0.12)
    b.box((0, 0, 3.0), (2.0, 1.0, 2.0), "LabTeal", bevel=0.14)
    b.box((0, -0.52, 3.1), (1.3, 0.2, 1.3), "LabTealDark", bevel=0.1)
    b.box((0, 0, 4.62), (1.25, 1.2, 1.2), "Peach", bevel=0.3, bseg=3)
    b.box((0, 0.08, 5.05), (1.34, 1.3, 0.5), "Brown", bevel=0.2, bseg=3)
    b.box((0, 0.5, 4.75), (1.3, 0.35, 0.9), "Brown", bevel=0.15)
    objs = b.finalize()
    # faces the Splicer (+Y): the player is seen from behind-right, like a Roblox camera
    e = iv.rig(objs, (PLAYER_XY[0], PLAYER_XY[1], 0.02), 180.0 - 15.0, 1.0, "Player")
    base = tuple(e.location)

    def fn(t):
        throw = 0.0
        for k in PLAN:   # a little arm-swing lean at each throw
            for tt in (k["a_throw"], k["b_throw"]):
                u = (t - tt) / 0.45
                if 0 <= u <= 1:
                    throw = max(throw, math.sin(u * math.pi))
        return ((base[0], base[1], base[2]), (math.radians(-8 * throw), 0, math.radians(165 + 6 * math.sin(t * 0.7))),
                (1.0, 1.0, 1.0 + 0.012 * math.sin(t * 2.4)))
    bake_fn(e, fn, range(N3D))


class Splicer:
    def __init__(self):
        bpy, iv = _bl()
        self.rig = iv.stand("Lab_Splicer", SPLICER_XY[0], SPLICER_XY[1], 0.0, 1.0)
        bpy.context.view_layer.update()
        self.o = tuple(self.rig.location)
        o = self.o
        S = 0.75
        self.pod = {-1: (o[0] - 5.2 * S, o[1], o[2] + 6.3 * S + 0.25), 1: (o[0] + 5.2 * S, o[1], o[2] + 6.3 * S + 0.25)}
        self.core = (o[0], o[1] + 0.6 * S, o[2] + 3.4)
        self.top = (o[0], o[1] + 0.6 * S, o[2] + 7.6)
        # pipes (models_lab.lab_splicer), in world space
        from sam.core import catmull
        self.pipes = {}
        for side in (-1, 1):
            cx = 5.2 * side
            pts = catmull([(cx, 0, 6.3), (cx, 0.1, 7.6), (cx * 0.72, 0.4, 8.4), (cx * 0.45, 0.55, 7.6),
                           (side * 2.6, 0.6, 7.0)], 5)
            self.pipes[side] = [(o[0] + p[0] * S, o[1] + p[1] * S, o[2] + p[2] * S) for p in pts]
        # spin the helix about its own axis
        self.helix = bpy.data.objects.new("HelixSpin", None)
        iv._blender()[1].COLL.objects.link(self.helix)
        self.helix.parent = self.rig
        self.helix.location = (0, 0.6 * S, 0)
        for ob in list(self.rig.children):
            if str(ob.get("sam_group", "")) == "Lab_Splicer_Helix":
                ob.parent = self.helix
                ob.location = (0, -0.6 * S, 0)

    def animate(self):
        o = self.o
        rnd = random.Random(7)
        jit = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(N3D)]

        def fn(t):
            dx = dy = dz = 0.0
            sc = 1.0
            for k in PLAN:
                for tin in (k["a_in"] + T_SUCK, k["b_in"] + T_SUCK):       # gulps
                    u = (t - tin) / 0.32
                    if 0 <= u <= 1:
                        sc += 0.035 * math.sin(u * math.pi)
                if win(t, k["charge"], k["burst"]):
                    a = (t - k["charge"]) / k["charge_dur"]
                    amp = (0.05 + 0.02 * tier_at(k, t)) * min(a, 1.0) ** 2
                    if k["mut"] and t >= k["overload"]:
                        amp = 0.25 * (0.5 + (t - k["overload"]) / T_OVERLOAD)
                    j = jit[min(int(t * FPS), N3D - 1)]
                    dx, dy, dz = j[0] * amp, j[1] * amp, abs(j[2]) * amp * 0.3
                u = (t - k["burst"]) / 0.3
                if 0 <= u <= 1:
                    sc += 0.06 * math.sin(u * math.pi)
            return ((o[0] + dx, o[1] + dy, o[2] + dz), (0, 0, 0), (sc, sc, sc))
        bake_fn(self.rig, fn, range(N3D))

        def spin(t):
            ang = 0.3 * t
            for k in PLAN:
                if t >= k["charge"]:
                    a = min(t, k["burst"]) - k["charge"]
                    dur = k["burst"] - k["charge"]
                    ang += 2.0 * a + 22.0 * (a ** 3) / (3 * dur * dur)            # speed 2 + 22 (a/dur)^2
            return ((0, 0.6 * 0.75, 0), (0, 0, ang), (1, 1, 1))
        bake_fn(self.helix, spin, range(N3D))


def mutant(key, body, traits, aura="Normal"):
    bpy, iv = _bl()
    objs = iv.mutant_tpl(key, body, traits, aura)
    return iv.rig(objs, (0, 0, -50), 0.0, MUT_S, key)


def anim_parent(e, k, side, start_xy):
    """Pop in beside the player, wind up, fly into a pod, get sucked into the nozzle."""
    sp = k["_splicer"]
    t_throw = k["a_throw"] if side < 0 else k["b_throw"]
    t_in = k["a_in"] if side < 0 else k["b_in"]
    mouth = sp.pod[side]
    p0 = (start_xy[0], start_xy[1], 0.0)
    p2 = (mouth[0], mouth[1], mouth[2] + 1.2)
    apex = ((p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2, max(p0[2], p2[2]) + 6.5)
    face = math.atan2(mouth[0] - p0[0], -(mouth[1] - p0[1]))      # turn the front (-Y) toward the pod

    def fn(t):
        if t < k["t0"] or t > t_in + T_SUCK:
            return None
        if t < t_throw:                                   # pop in, then idle bob
            u = (t - k["t0"]) / T_POP
            s = MUT_S * ease_back(u)
            return (p0, (0, 0, face), max(s, 0.0001))
        if t < t_throw + T_WIND:                          # crouch
            u = (t - t_throw) / T_WIND
            q = 1 - 0.14 * math.sin(u * math.pi)
            return (p0, (0, 0, face), (MUT_S / math.sqrt(q), MUT_S / math.sqrt(q), MUT_S * q))
        if t < t_in:                                      # flight: one forward flip
            u = (t - t_throw - T_WIND) / T_TOSS
            p = qbez(p0, apex, p2, u)
            s = MUT_S * (1 - 0.3 * u)
            return (p, (-u * 2 * math.pi, 0, face), s)
        u = (t - t_in) / T_SUCK                           # sucked in: squeeze and drop into the nozzle
        z = mouth[2] + 1.2 - 2.0 * ease_in(u)
        s = MUT_S * 0.7 * (1 - 0.97 * u)
        return ((mouth[0], mouth[1], z), (0, 0, face), (s * (1 - 0.5 * u), s * (1 - 0.5 * u), s * (1 + 1.2 * u)))
    bake_fn(e, fn, frames_between(k["t0"] - 0.1, t_in + T_SUCK + 0.1))


def anim_child(e, k):
    sp = k["_splicer"]
    top = sp.top
    land = (LAND[0], LAND[1], 0.06)
    apex = ((top[0] + land[0]) / 2, (top[1] + land[1]) / 2, top[2] + 5.5)
    face = math.radians(24)             # toward the reveal camera

    def fn(t):
        if t < k["burst"] or t > k["end"]:
            return None
        if t < k["land"]:
            u = (t - k["burst"]) / T_FLIGHT
            p = qbez(top, apex, land, u)
            return (p, (0, 0, face + (1 - u) * 2 * math.pi), MUT_S * (0.4 + 0.6 * ease_out(u)))
        u = (t - k["land"])
        sq = 1.0
        if u < 0.36:                                       # squash and settle
            sq = 1 + 0.16 * math.sin(u / 0.36 * 2 * math.pi) * (1 - u / 0.36)
        roar = 0.0
        if 0.45 < u < 0.95:
            roar = 0.08 * math.sin((u - 0.45) / 0.5 * 2 * math.pi)
        s = MUT_S * (1 + roar)
        out = 0.0
        if t > k["end"] - 0.3:                             # shrink away at the end of the shot
            out = (t - (k["end"] - 0.3)) / 0.3
        s *= (1 - ease_in(out))
        return (land, (0, 0, face + 0.15 * math.sin(u * 1.3)), (s / math.sqrt(sq), s / math.sqrt(sq), s * sq))
    bake_fn(e, fn, frames_between(k["burst"] - 0.1, k["end"] + 0.1))
    return fn


class FX:
    """Every effect object of one splice."""

    def __init__(self, k, idx):
        self.k, self.i = k, idx
        tier_hex = TIERS[k["tier"] - 1][1]
        n = "S%d_" % idx
        self.portal = {}
        for side, col in ((-1, "#FF8CC6"), (1, "#5BB8FF")):
            m, em, mix = fx_mat(n + "PortalMat%d" % side, col, 6.0, 0.8)
            self.portal[side] = (fx_obj(n + "Portal%d" % side, "disc", m), em, mix)
            m, em, mix = fx_mat(n + "PulseMat%d" % side, col, 8.0, 1.0)
            self.portal[(side, "pulse")] = fx_obj(n + "Pulse%d" % side, "ball", m)
            m, em, mix = fx_mat(n + "PodGlowMat%d" % side, col, 3.0, 0.5)
            self.portal[(side, "glow")] = (fx_obj(n + "PodGlow%d" % side, "ball", m), em, mix)
        self.core_mat = fx_mat(n + "CoreMat", "#9EA3B8", 6.0, 0.9)
        self.core = fx_obj(n + "Core", "ball", self.core_mat[0])
        self.motes = [fx_obj(n + "Mote%d" % j, "ball", self.core_mat[0]) for j in range(5)]
        self.flash_mat = fx_mat(n + "FlashMat", tier_hex, 3.0, 0.55)
        self.flash = fx_obj(n + "Flash", "ball", self.flash_mat[0])
        self.shock_mat = fx_mat(n + "ShockMat", tier_hex, 6.0, 1.0)
        self.shock = fx_obj(n + "Shock", "ring", self.shock_mat[0])
        self.dust_mat = fx_mat(n + "DustMat", "#E8E1CF", 1.5, 0.7)
        self.dust = fx_obj(n + "Dust", "ring", self.dust_mat[0])
        self.beam_mat = fx_mat(n + "BeamMat", tier_hex, 3.0, 0.4)
        self.beam = fx_obj(n + "Beam", "beam", self.beam_mat[0])
        self.floor_mat = fx_mat(n + "FloorRingMat", tier_hex, 6.0, 1.0)
        self.floor_ring = fx_obj(n + "FloorRing", "ring", self.floor_mat[0])
        self.spark_mat = fx_mat(n + "SparkMat", tier_hex, 8.0, 1.0)
        self.sparks = [fx_obj(n + "Spark%d" % j, "spark", self.spark_mat[0]) for j in range(22)]
        self.steam_mat = fx_mat(n + "SteamMat", "#FFC9D2", 0.8, 0.16)
        self.smoke_mat = fx_mat(n + "SmokeMat", "#3DFFB5", 0.9, 0.13)
        self.smoke = [fx_obj(n + "Steam%d" % j, "ball", self.steam_mat[0]) for j in range(8)]
        self.smoke += [fx_obj(n + "Smoke%d" % j, "ball", self.smoke_mat[0]) for j in range(10)]

    def animate(self, splicer):
        k = self.k
        rnd = random.Random(100 + self.i)
        # portal discs over the nozzles, open while the parent is in the air
        for side in (-1, 1):
            ob, em, mix = self.portal[side]
            t_in = k["a_in"] if side < 0 else k["b_in"]
            mouth = splicer.pod[side]
            a0 = t_in - T_TOSS * 0.4

            def pf(t, a0=a0, mouth=mouth, t_in=t_in):
                if not (a0 <= t <= t_in + T_SUCK + 0.25):
                    return None
                if t < t_in:
                    s = 1.6 * ease_back((t - a0) / (t_in - a0))
                else:
                    s = 1.6 * (1 - ease_in((t - t_in) / (T_SUCK + 0.25)))
                return ((mouth[0], mouth[1], mouth[2] + 0.35), (0, 0, 0), (s, s, 1.0))
            bake_fn(ob, pf, frames_between(a0 - 0.1, t_in + T_SUCK + 0.4))
            # glow inside the pod after the gulp
            gob = self.portal[(side, "glow")][0]
            pod_c = (mouth[0], mouth[1], 2.6)

            def gf(t, t_in=t_in, pod_c=pod_c):
                u = (t - t_in - T_SUCK) / 0.9
                if not (0 <= u <= 1):
                    return None
                s = 1.3 * math.sin(u * math.pi) ** 0.6
                return (pod_c, (0, 0, 0), (s, s, s * 1.4))
            bake_fn(gob, gf, frames_between(t_in, t_in + T_SUCK + 1.0))
            # DNA pulse down the pipe into the centre chamber
            pob = self.portal[(side, "pulse")]
            pts = splicer.pipes[side]

            def puf(t, t_in=t_in, pts=pts):
                u = (t - t_in - T_SUCK) / T_PIPE
                if not (0 <= u <= 1):
                    return None
                x = ease_in(u) * (len(pts) - 1)
                i = min(int(x), len(pts) - 2)
                f = x - i
                p = tuple(pts[i][j] + (pts[i + 1][j] - pts[i][j]) * f for j in range(3))
                return (p, (0, 0, 0), 0.42)
            bake_fn(pob, puf, frames_between(t_in, t_in + T_SUCK + T_PIPE + 0.1))
        # the core: grows and steps through the tier colours; motes orbit faster and faster
        em = self.core_mat[1]
        fr = frames_between(k["charge"] - 0.1, k["burst"] + 0.1)
        for f in fr:
            t = f / FPS
            shown = tier_at(k, t)
            col = TIERS[max(shown, 1) - 1][1]
            if k["mut"] and k["overload"] <= t < k["burst"] - 0.1 and int(t * 9) % 2 == 0:
                col = "#FF2846"
            key_input(em.inputs["Color"], hexlin(col) + (1.0,), f)
            key_input(em.inputs["Strength"], 8.0 + 1.5 * shown, f)
        c = splicer.core

        def cf(t):
            if not (k["charge"] <= t < k["burst"]):
                return None
            shown = tier_at(k, t)
            s = 0.75 + 0.08 * shown + 0.1 * math.sin(t * 30)
            return (c, (0, 0, 0), s)
        bake_fn(self.core, cf, fr)
        for j, mo in enumerate(self.motes):
            def mf(t, j=j):
                if not (k["charge"] <= t < k["burst"]):
                    return None
                a = (t - k["charge"])
                dur = k["burst"] - k["charge"]
                ang = j * 2 * math.pi / 5 + 2.0 * a + 14.0 * a ** 3 / (3 * dur * dur)
                r = 1.25 - 0.4 * (a / dur)
                z = c[2] - 1.2 + 2.4 * ((j * 0.37 + a * 0.6) % 1.0)
                return ((c[0] + math.cos(ang) * r, c[1] + math.sin(ang) * r, z), (0, 0, 0), 0.2)
            bake_fn(mo, mf, fr)
        # overload steam at the pods
        if k["mut"]:
            for j, sm in enumerate(self.smoke[:8]):
                side = -1 if j % 2 == 0 else 1
                t0 = k["overload"] + j * T_OVERLOAD / 8.0
                base = splicer.pod[side]

                def sf(t, t0=t0, base=base, j=j):
                    u = (t - t0) / 0.9
                    if not (0 <= u <= 1):
                        return None
                    s = 0.25 + 0.6 * u
                    return ((base[0] + 0.3 * math.sin(j), base[1] - 0.3, base[2] + 0.3 + 2.4 * ease_out(u)),
                            (0, 0, 0), s * (1 - u * 0.3))
                bake_fn(sm, sf, frames_between(t0, t0 + 0.95))
        # burst: flash, shockwave, sparks
        tb = k["burst"]
        top = splicer.top

        def flf(t):
            u = (t - tb) / 0.35
            if not (0 <= u <= 1):
                return None
            return (top, (0, 0, 0), 0.3 + 2.2 * ease_out(u))
        bake_fn(self.flash, flf, frames_between(tb - 0.05, tb + 0.4))
        for f in frames_between(tb - 0.05, tb + 0.4):
            u = max(0.0, min(1.0, (f / FPS - tb) / 0.35))
            key_input(self.flash_mat[2].inputs[0], 0.55 * (1.0 - u) ** 3, f)
        ground = (splicer.o[0], splicer.o[1] - 1.0, 0.15)

        def shf(t):
            u = (t - tb) / 0.7
            if not (0 <= u <= 1):
                return None
            s = 2.0 + 16.0 * ease_out(u)
            return (ground, (0, 0, 0), (s, s, 1.0 + 2.0 * (1 - u)))
        bake_fn(self.shock, shf, frames_between(tb - 0.05, tb + 0.75))
        for f in frames_between(tb - 0.05, tb + 0.75):
            u = max(0.0, min(1.0, (f / FPS - tb) / 0.7))
            key_input(self.shock_mat[2].inputs[0], 1.0 - u, f)
        dirs = []
        for j in range(len(self.sparks)):
            a = rnd.uniform(0, 2 * math.pi)
            up = rnd.uniform(0.3, 1.0)
            sp = rnd.uniform(7.0, 13.0)
            dirs.append((math.cos(a) * sp * (1 - up * 0.5), math.sin(a) * sp * (1 - up * 0.5), up * sp))
        for j, spk in enumerate(self.sparks):
            v = dirs[j]
            t0 = tb if j < 14 else k["land"] + 0.05      # the rest burst at the landing reveal
            origin = top if j < 14 else (LAND[0], LAND[1], 1.2)
            if j >= 14 and k["tier"] < 5:
                continue

            def spf(t, v=v, t0=t0, origin=origin):
                u = t - t0
                if not (0 <= u <= 0.9):
                    return None
                p = (origin[0] + v[0] * u, origin[1] + v[1] * u, origin[2] + v[2] * u - 9.0 * u * u)
                if p[2] < 0.05:
                    return None
                return (p, (u * 7, u * 5, 0), 0.13 * (1 - u / 0.9))
            bake_fn(spk, spf, frames_between(t0, t0 + 0.95))
        # landing: dust ring, beam, tier floor ring
        tl = k["land"]
        land = (LAND[0], LAND[1], 0.1)

        def df(t):
            u = (t - tl) / 0.55
            if not (0 <= u <= 1):
                return None
            s = 1.0 + 5.0 * ease_out(u)
            return (land, (0, 0, 0), (s, s, 3.0 * (1 - u) + 0.5))
        bake_fn(self.dust, df, frames_between(tl - 0.05, tl + 0.6))
        for f in frames_between(tl - 0.05, tl + 0.6):
            u = max(0.0, min(1.0, (f / FPS - tl) / 0.55))
            key_input(self.dust_mat[2].inputs[0], 0.7 * (1 - u), f)
        wmax = 1.2 + 0.09 * k["tier"]

        def bf(t):
            u = (t - tl - 0.05) / 1.5
            if not (0 <= u <= 1):
                return None
            w = wmax * (0.6 + 0.4 * math.sin(min(u * 3.0, 1.0) * math.pi * 0.5)) * (1 - u * 0.5)
            return (land, (0, 0, 0), (w, w, 40.0 * ease_out(min(1.0, u * 5.0))))
        bake_fn(self.beam, bf, frames_between(tl, tl + 1.8))
        for f in frames_between(tl, tl + 1.8):
            u = max(0.0, min(1.0, (f / FPS - tl - 0.05) / 1.5))
            key_input(self.beam_mat[2].inputs[0], 0.4 * (1 - u) ** 1.5, f)

        def rf(t):
            u = (t - tl - 0.05) / 0.9
            if not (0 <= u <= 1):
                return None
            s = 1.5 + 5.5 * ease_out(u)
            return (land, (0, 0, 0), (s, s, 2.0))
        bake_fn(self.floor_ring, rf, frames_between(tl, tl + 1.0))
        for f in frames_between(tl, tl + 1.0):
            u = max(0.0, min(1.0, (f / FPS - tl - 0.05) / 0.9))
            key_input(self.floor_mat[2].inputs[0], 1 - u, f)
        # Secret: mint smoke rolling out at the landing
        if k["tier"] == 7:
            for j, sm in enumerate(self.smoke[8:]):
                a = j * 2 * math.pi / 10 + 0.3

                def smf(t, a=a):
                    u = (t - tl) / 1.8
                    if not (0 <= u <= 1):
                        return None
                    r = 0.8 + 2.6 * ease_out(u)
                    w = 0.45 + 0.6 * u
                    return ((land[0] + math.cos(a) * r, land[1] + math.sin(a) * r, 0.15 + 0.25 * u), (0, 0, 0),
                            (w, w, w * 0.45))
                bake_fn(sm, smf, frames_between(tl, tl + 1.85))


def glitch_ghosts(e_child, k, child_fn):
    """Cyan and magenta copies of the Glitch child that jitter around it during the reveal."""
    bpy, iv = _bl()
    out = []
    for i, col in enumerate(("#00F0FF", "#FF00D4")):
        mat = fx_mat("GhostMat%d" % i, col, 3.0, 0.5)[0]
        parts = iv._copy(list(e_child.children))
        for ob in parts:
            ob.data = ob.data.copy()
            ob.data.materials.clear()
            ob.data.materials.append(mat)
        g = iv.rig(parts, (0, 0, -50), 0.0, MUT_S, "Ghost%d" % i)
        rnd = random.Random(31 + i)
        jit = [rnd.uniform(0.08, 0.4) * (1 if rnd.random() < 0.5 else -1) for _ in range(N3D)]
        sgn = -1 if i == 0 else 1

        def gf(t, sgn=sgn, jit=jit):
            if not (k["land"] <= t <= k["end"] - 0.25):
                return None
            r = child_fn(t)
            if r is None:
                return None
            loc, rot, scl = r
            j = jit[min(int(t * FPS), N3D - 1)]
            off = sgn * (0.16 + (abs(j) if int(t * FPS) % 5 == 0 else 0.0))
            return ((loc[0] + off, loc[1], loc[2] + (0.05 if int(t * FPS) % 7 == 0 else 0.0)), rot, scl)
        bake_fn(g, gf, frames_between(k["land"], k["end"]))
        out.append(g)
    return out


BASE_POS, BASE_LOOK = (2.6, -19.0, 8.2), (-0.6, 2.5, 3.2)
CHARGE_POS, CHARGE_LOOK = (1.0, -8.0, 6.0), (0.0, 5.6, 4.4)
REVEAL_POS, REVEAL_LOOK = (LAND[0] + 3.4, LAND[1] - 7.2, 2.9), (LAND[0], LAND[1], 2.0)


def camera_anim(cam):
    """Behind the player toward the Splicer; pushes in on the charge, shakes on the overload, follows the
    child out and swings round to its front for the reveal."""
    from mathutils import Vector
    rnd = random.Random(3)
    jit = [Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) for _ in range(N3D)]

    def key(t, f):
        base_pos, base_look = Vector(BASE_POS), Vector(BASE_LOOK)
        pos, look, lens = base_pos.copy(), base_look.copy(), 30.0
        for k in PLAN:
            if not win(t, k["t0"] - 0.2, k["end"] + 0.5):
                continue
            if t >= k["charge"] - 0.3:
                a = min(1.0, (t - k["charge"] + 0.3) / (k["burst"] - k["charge"] + 0.3))
                push = 0.55 * ease_io(a)
                pos = base_pos.lerp(Vector(CHARGE_POS), push)
                look = base_look.lerp(Vector(CHARGE_LOOK), push)
                shake = 0.0
                if t < k["burst"]:
                    shake = 0.04 * a * a + (0.14 if k["mut"] and t >= k["overload"] else 0.0)
                elif t < k["burst"] + 0.3:
                    shake = 0.3 * (1 - (t - k["burst"]) / 0.3)
                pos = pos + jit[f] * shake
            if t >= k["burst"]:
                u = ease_io((t - k["burst"]) / (T_FLIGHT + 0.25))
                pos = pos.lerp(Vector(REVEAL_POS), u)
                look = look.lerp(Vector(REVEAL_LOOK), u)
                lens = 30.0 + 4.0 * u
            if t >= k["end"] - 0.1:
                u = ease_io((t - k["end"] + 0.1) / 0.6)
                pos = pos.lerp(base_pos, u)
                look = look.lerp(base_look, u)
                lens = lens + (30.0 - lens) * u
        pos += Vector((math.sin(t * 0.35) * 0.35, 0.0, math.sin(t * 0.5) * 0.15))
        d = (look - pos).normalized()
        return tuple(pos), d.to_track_quat("-Z", "Y").to_euler(), lens
    for f in range(N3D):
        p, r, lens = key(f / FPS, f)
        cam.location, cam.rotation_euler = p, r
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        cam.data.keyframe_insert("lens", frame=f)


def ease_io(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def build_lights(splicer):
    """Tier-coloured light from the core while it charges, a burst flash, and a reveal light on the child."""
    bpy, iv = _bl()
    mk = iv._blender()[1]

    def point(name, loc, radius):
        ld = bpy.data.lights.new(name, "POINT")
        ld.shadow_soft_size = radius
        ob = bpy.data.objects.new(name, ld)
        mk.COLL.objects.link(ob)
        ob.location = loc
        mk.SCENE.append(ob)
        return ld

    core = point("CoreLight", splicer.core, 0.6)
    burst = point("BurstLight", splicer.top, 1.0)
    reveal = point("RevealLight", (LAND[0] + 1.5, LAND[1] - 2.2, 3.2), 1.2)
    for f in range(N3D):
        t = f / FPS
        ce, cc, be, bc, re, rc = 0.0, "#FFFFFF", 0.0, "#FFFFFF", 0.0, "#FFFFFF"
        for k in PLAN:
            tier_hex = TIERS[k["tier"] - 1][1]
            if win(t, k["charge"], k["burst"]):
                shown = tier_at(k, t)
                a = (t - k["charge"]) / (k["burst"] - k["charge"])
                ce = (250 + 90 * shown) * (0.3 + 0.7 * a) * (1 + 0.15 * math.sin(t * 40))
                cc = TIERS[max(shown, 1) - 1][1]
                if k["mut"] and t >= k["overload"]:
                    cc = "#FF2846" if int(t * 9) % 2 == 0 else cc
            u = (t - k["burst"]) / 0.45
            if 0 <= u <= 1:
                be, bc = 6000 * (1 - u) ** 2, tier_hex
            u = (t - k["land"]) / 2.2
            if 0 <= u <= 1:
                re, rc = 500 * (1 - u) ** 1.5 + 120, tier_hex
            elif win(t, k["land"] + 2.2, k["end"]):
                re, rc = 120, tier_hex
        for ld, e, c in ((core, ce, cc), (burst, be, bc), (reveal, re, rc)):
            ld.energy = e
            ld.color = hexlin(c)
            ld.keyframe_insert("energy", frame=f)
            ld.keyframe_insert("color", frame=f)





def build_world():
    bpy, iv = _bl()
    mk = iv._blender()[1]
    mk.clear_shot()
    setup_world()
    build_stage()
    build_player()
    sp = Splicer()
    sp.animate()
    for i, k in enumerate(PLAN):
        k["_splicer"] = sp
        ea = mutant("S%d_A" % i, *k["a"])
        eb = mutant("S%d_B" % i, *k["b"])
        anim_parent(ea, k, -1, (PLAYER_XY[0] - 1.8, PLAYER_XY[1] + 2.4))
        anim_parent(eb, k, 1, (PLAYER_XY[0] + 2.4, PLAYER_XY[1] + 1.6))
        ec = mutant("S%d_C" % i, *k["child"])
        fn = anim_child(ec, k)
        if k["tier"] >= 12:
            glitch_ghosts(ec, k, fn)
        FX(k, i).animate(sp)
    build_lights(sp)
    sun = mk.RIG.get("sun")
    if sun:
        sun.data.energy = 1.6
        mk.RIG["fill"].data.energy = 0.45
    cam = mk.RIG["cam"]
    cam.data.clip_end = 400
    camera_anim(cam)
    bpy.context.scene.frame_set(0)


def cmd_render(argv):
    bpy, iv = _bl()
    quick = "--quick" in argv
    sc = iv.setup(0.5 if quick else 1.0, 5 if quick else 8)
    sc.render.fps = FPS
    build_world()
    sc.camera = iv._blender()[1].RIG["cam"]
    if "--stills" in argv:
        out = os.path.join(WORK, "stills")
        os.makedirs(out, exist_ok=True)
        for f in [int(x) for x in argv[argv.index("--stills") + 1].split(",")]:
            sc.frame_set(f)
            sc.render.filepath = os.path.join(out, "s_%04d.png" % f)
            bpy.ops.render.render(write_still=True)
        return
    a, b = 0, N3D - 1
    if "--frames" in argv:
        a, b = (int(x) for x in argv[argv.index("--frames") + 1].split("-"))
    os.makedirs(FRAMES, exist_ok=True)
    sc.frame_start, sc.frame_end = a, b
    sc.render.filepath = os.path.join(FRAMES, "f_####")
    sc.render.use_overwrite = False
    sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)


# ============================================================================================
# Compose part (PIL + numpy + ffmpeg)
# ============================================================================================
FONT = os.path.join(HERE, "fonts", "TitanOne-Regular.ttf")
INK = (35, 26, 48)
SR = 44100


def _font(size):
    from PIL import ImageFont
    return ImageFont.truetype(FONT, size)


def _hex(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def _text(draw, xy, s, font, fill, stroke=6, stroke_fill=INK, anchor="mm"):
    draw.text(xy, s, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill, anchor=anchor)


def _scramble(f, seed=0):
    rnd = random.Random(f // 2 * 7919 + seed)
    if (f / FPS) % 1.2 < 0.15:
        return GLITCH_REST
    chars = list(GLITCH_REST)
    for _ in range(rnd.randint(1, 3)):
        chars[rnd.randrange(len(chars))] = rnd.choice(GLITCH_POOL)
    return "".join(chars)


def _pop_scale(u, dur=0.35, peak=1.25):
    if u <= 0:
        return 0.0
    if u >= dur:
        return 1.0
    x = u / dur
    return 1 + (peak - 1) * math.sin(x * math.pi) * (1 - x) * 2.2 if x > 0.35 else x / 0.35 * peak


def _layer():
    from PIL import Image
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def _paste_scaled(base, layer, cx, cy, s, dx=0):
    from PIL import Image
    if s <= 0.01:
        return
    bb = layer.getbbox()
    if not bb:
        return
    crop = layer.crop(bb)
    w, h = max(1, int(crop.width * s)), max(1, int(crop.height * s))
    crop = crop.resize((w, h), Image.LANCZOS)
    ox = int(cx + (bb[0] - cx) * s) + dx
    oy = int(cy + (bb[1] - cy) * s)
    if ox < 0 or oy < 0:
        crop = crop.crop((max(0, -ox), max(0, -oy), crop.width, crop.height))
    base.alpha_composite(crop, (max(0, ox), max(0, oy)))


def overlay(fr, f):
    from PIL import Image, ImageDraw
    t = f / FPS
    img = fr.convert("RGBA")
    for k in PLAN:
        if not win(t, k["t0"], k["end"] + 0.3):
            continue
        tier = k["tier"]
        name, main, edge = TIERS[tier - 1]
        # splice label (top left)
        lay = _layer()
        d = ImageDraw.Draw(lay)
        a = int(255 * min(1.0, (t - k["t0"]) / 0.3, max(0.0, (k["end"] + 0.3 - t) / 0.3)))
        d.rounded_rectangle((28, 26, 28 + 22 + d.textlength(k["label"], font=_font(28)) + 22, 80), 18,
                            fill=(35, 26, 48, int(a * 0.78)))
        d.text((50, 53), k["label"], font=_font(28), fill=(255, 255, 255, a), anchor="lm")
        img.alpha_composite(lay)
        # the core's tier name while it climbs (small, under the label)
        if win(t, k["charge"], k["burst"]):
            shown = tier_at(k, t)
            if shown:
                nm, mc, _ = TIERS[shown - 1]
                if k["mut"] and t >= k["overload"] and int(t * 9) % 2 == 0:
                    mc = "#FF2846"
                lay = _layer()
                d = ImageDraw.Draw(lay)
                ff = _font(34)
                label = nm.upper() if shown < 12 else _scramble(f)
                _text(d, (50, 112), label + "…", ff, _hex(mc), 5, INK, "lm")
                img.alpha_composite(lay)
        # BODY MUTATION banner during the overload
        if k["mut"] and win(t, k["overload"], k["overload"] + 1.6):
            u = t - k["overload"]
            lay = _layer()
            d = ImageDraw.Draw(lay)
            by = int(H * 0.2)
            _text(d, (W // 2, by), "BODY MUTATION!", _font(84), _hex("#FF2846"), 9, INK)
            shake = 0 if u > 1.2 else int(6 * math.sin(f * 2.1))
            s = _pop_scale(u, 0.3, 1.35) * (1 - max(0.0, (u - 1.3) / 0.3))
            _paste_scaled(img, lay, W // 2, by, s, shake)
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 40, 70, int(40 * max(0.0, math.sin(u * 9))))))
        # the reveal card
        if win(t, k["land"] + 0.05, k["end"] - 0.05):
            u = t - k["land"] - 0.05
            out = max(0.0, (t - (k["end"] - 0.35)) / 0.3)
            s = _pop_scale(u) * (1 - ease_in(out))
            lay = _layer()
            d = ImageDraw.Draw(lay)
            cy = int(H * 0.15)
            label = name.upper() if tier < 12 else _scramble(f, 3)
            ft = _font(88)
            plate = edge if tier in (7, 10, 12) else None
            if tier >= 12:     # RGB split
                _text(d, (W // 2 - 6, cy), label, ft, _hex("#00F0FF", 200), 0)
                _text(d, (W // 2 + 6, cy), label, ft, _hex("#FF00D4", 200), 0)
                _text(d, (W // 2, cy), label, ft, (255, 255, 255, 255), 8, (5, 5, 7))
            else:
                if plate:
                    tw = d.textlength(label, font=ft)
                    d.rounded_rectangle((W // 2 - tw / 2 - 36, cy - 66, W // 2 + tw / 2 + 36, cy + 62), 30,
                                        fill=_hex(plate, 235), outline=_hex(main), width=5)
                _text(d, (W // 2, cy), label, ft, _hex(main), 9, INK if not plate else (5, 5, 8))
            body = k["child"][0].upper()
            _text(d, (W // 2, cy + 86), body, _font(40), (255, 255, 255, 255), 6)
            pw = int(k["power"] * ease_out(min(1.0, u / 0.9)))
            _text(d, (W // 2, cy + 134), "POWER  " + format(pw, ","), _font(34), _hex("#FFE58A"), 6)
            _paste_scaled(img, lay, W // 2, cy, s)
    return img.convert("RGB")


def glitch_post(img, f, amount):
    """RGB split, scanlines and torn slices."""
    import numpy as np
    from PIL import Image
    a = np.asarray(img).copy()
    rnd = random.Random(f * 31)
    sh = int(6 + 10 * amount)
    out = a.copy()
    out[:, :, 0] = np.roll(a[:, :, 0], -sh, axis=1)
    out[:, :, 2] = np.roll(a[:, :, 2], sh, axis=1)
    for _ in range(int(2 + 6 * amount)):
        y = rnd.randrange(0, H - 40)
        hgt = rnd.randint(6, 40)
        dx = rnd.randint(-60, 60)
        out[y:y + hgt] = np.roll(out[y:y + hgt], dx, axis=1)
    out[::3] = (out[::3] * 0.78).astype(out.dtype)
    if rnd.random() < 0.25 * amount:
        y = rnd.randrange(0, H - 8)
        out[y:y + rnd.randint(2, 8)] = (0, 240, 255) if rnd.random() < 0.5 else (255, 0, 212)
    return Image.fromarray(out)


_LOGO = []


def _logo():
    """marketing/Logo.png (make_marketing.py), cropped; None if it has not been made yet."""
    if not _LOGO:
        from PIL import Image
        p = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "marketing", "Logo.png"))
        _LOGO.append(Image.open(p).convert("RGBA") if os.path.exists(p) else None)
    return _LOGO[0]


def end_card(last, t):
    from PIL import Image, ImageDraw, ImageFilter
    bg = last.filter(ImageFilter.GaussianBlur(14)).convert("RGBA")
    bg.alpha_composite(Image.new("RGBA", (W, H), (5, 9, 7, 205)))
    d = ImageDraw.Draw(bg)
    u = min(1.0, t / 0.4)
    pop = 0.8 + 0.2 * ease_back(u)
    logo = _logo()
    if logo is not None:   # the game logo (marketing/Logo.png), popping in
        lh = int(150 * pop)
        lg = logo.resize((max(1, int(logo.width * lh / logo.height)), lh), Image.LANCZOS)
        bg.alpha_composite(lg, ((W - lg.width) // 2, 112 - lh // 2))
    else:
        _text(d, (W // 2, 112), "GROW A MUTANT", _font(int(74 * pop)), (255, 255, 255, 255), 9)
    _text(d, (W // 2, 228), "12 RARITIES  ·  32 MUTANTS", _font(36), _hex("#FFE58A"), 6)
    bw, bh, gap = 180, 64, 14
    x0 = (W - (6 * bw + 5 * gap)) // 2
    for i, (nm, main, edge) in enumerate(TIERS):
        appear = (t - 0.3 - i * 0.12) / 0.25
        if appear <= 0:
            continue
        r, c = divmod(i, 6)
        x, y = x0 + c * (bw + gap), 290 + r * (bh + 26)
        dark = i in (6, 9, 11)
        fill = _hex(edge if dark else main)
        d.rounded_rectangle((x, y, x + bw, y + bh), 16, fill=fill, outline=_hex(main if dark else edge), width=4)
        label = nm.upper() if i < 11 else _scramble(int(t * FPS), 9)
        size = 26 if len(label) < 10 else 21
        _text(d, (x + bw // 2, y + bh // 2), label, _font(size), _hex(main) if dark else (255, 255, 255, 255), 4,
              (5, 5, 8) if dark else INK)
    _text(d, (W // 2, H - 70), "Toss them in. See what comes out.", _font(30), (255, 255, 255, 230), 5)
    return bg.convert("RGB")


def synth_audio(total):
    import numpy as np
    n = int(total * SR) + SR
    out = np.zeros(n)
    rnd = np.random.default_rng(5)

    def add(sig, at, gain=1.0):
        i = int(at * SR)
        if i >= n:
            return
        j = min(n, i + len(sig))
        out[i:j] += sig[:j - i] * gain

    def env(length, a=0.005, r=0.15):
        m = int(length * SR)
        e = np.ones(m)
        ai, ri = min(m, max(1, int(a * SR))), min(m, max(1, int(r * SR)))
        e[:ai] = np.linspace(0, 1, ai)
        e[-ri:] *= np.linspace(1, 0, ri)
        return e

    def sweep(f0, f1, length, kind="sine"):
        m = int(length * SR)
        f = np.linspace(f0, f1, m)
        ph = 2 * np.pi * np.cumsum(f) / SR
        return np.sin(ph) if kind == "sine" else 2 * ((ph / (2 * np.pi)) % 1.0) - 1

    def noise(length):
        return rnd.standard_normal(int(length * SR))

    def lowpass(sig, a):
        y = np.zeros_like(sig)
        acc = 0.0
        for i in range(len(sig)):
            acc += a * (sig[i] - acc)
            y[i] = acc
        return y

    whoosh = lowpass(noise(0.6), 0.08) * np.hanning(int(0.6 * SR)) * 1.6
    gulp = sweep(320, 90, 0.22) * env(0.22, 0.004, 0.1) * 0.7
    boom = (lowpass(noise(0.9), 0.05) * 1.8 + sweep(90, 35, 0.9) * 0.9) * env(0.9, 0.002, 0.7)
    thud = sweep(120, 45, 0.3) * env(0.3, 0.002, 0.25) * 0.9 + lowpass(noise(0.3), 0.1) * env(0.3, 0.001, 0.25) * 0.6
    for k in PLAN:
        add(sweep(500, 900, 0.12) * env(0.12) * 0.25, k["t0"])                       # pop in
        for tt in (k["a_throw"], k["b_throw"]):
            add(whoosh, tt + T_WIND - 0.1, 0.5)
        for tt in (k["a_in"], k["b_in"]):
            add(gulp, tt + 0.05, 0.8)
        dur = k["burst"] - k["charge"]
        hum = sweep(70, 70 + 30 * k["tier"], dur, "saw") * env(dur, 0.3, 0.05)
        add(lowpass(hum, 0.08) * 0.35, k["charge"])
        for i, tt in enumerate(tick_times(k)):
            fq = 440 * 2 ** (i * 2 / 12.0)
            add(np.sin(2 * np.pi * fq * np.arange(int(0.09 * SR)) / SR) * env(0.09, 0.002, 0.07) * 0.32, tt)
        if k["mut"]:
            for j in range(5):
                add(np.sign(np.sin(2 * np.pi * 660 * np.arange(int(0.12 * SR)) / SR)) * env(0.12) * 0.12,
                    k["overload"] + j * 0.24)
        add(boom, k["burst"], 0.8)
        add(thud, k["land"], 0.9)
        root = 262 * 2 ** ((k["tier"] - 4) / 12.0)
        for i, mul in enumerate((1.0, 1.26, 1.5, 2.0)):
            add(np.sin(2 * np.pi * root * mul * np.arange(int(1.2 * SR)) / SR) * env(1.2, 0.01, 1.0) * 0.16,
                k["land"] + 0.06 + i * 0.07)
        if k["tier"] >= 12:
            g = np.sign(noise(1.8)) * (rnd.random(int(1.8 * SR)) < 0.3) * 0.15
            g = np.repeat(g[::40], 40)[:int(1.8 * SR)]
            add(g, k["land"] + 0.05)
    out = out / max(1.0, np.max(np.abs(out)) / 0.9)
    return out


def write_wav(path, sig):
    import wave
    import numpy as np
    data = (np.clip(sig, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


def cmd_compose(argv):
    import subprocess
    from PIL import Image
    os.makedirs(OUT, exist_ok=True)
    comp = os.path.join(WORK, "comp")
    os.makedirs(comp, exist_ok=True)
    last = None
    n_end = int(END_CARD * FPS)
    for f in range(N3D + n_end):
        t = f / FPS
        if f < N3D:
            fr = Image.open(os.path.join(FRAMES, "f_%04d.png" % f)).convert("RGB")
            if fr.size != (W, H):
                fr = fr.resize((W, H), Image.LANCZOS)
            last = fr
            out = overlay(fr, f)
            for k in PLAN:
                if k["tier"] >= 12 and win(t, k["land"] - 0.1, k["end"] - 0.3):
                    u = t - k["land"]
                    amt = 1.0 if u < 0.5 else (0.35 if (f % 6) < 2 else 0.0)
                    if amt > 0:
                        out = glitch_post(out, f, amt)
        else:
            out = end_card(last, t - END_3D)
        out.save(os.path.join(comp, "c_%04d.png" % f))
    total = (N3D + n_end) / FPS
    wav = os.path.join(WORK, "splice.wav")
    write_wav(wav, synth_audio(total))
    mp4 = os.path.join(OUT, "Splice_Toss.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i",
                    os.path.join(comp, "c_%04d.png"), "-i", wav, "-c:v", "libx264", "-preset", "slow", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                    mp4], check=True)
    print("wrote", mp4)
    # storyboard: toss, charge, overload, landing and reveal of each splice
    picks = []
    for k in PLAN:
        picks += [k["a_in"] - 0.3, (k["charge"] + k["burst"]) / 2, k["land"] + 0.6]
    picks.append(END_3D + 2.2)
    tw, th = 420, 236
    cols = 5
    rows = (len(picks) + cols - 1) // cols
    sheet = Image.new("RGB", (tw * cols + 10 * (cols + 1), th * rows + 10 * (rows + 1)), INK)
    for i, t in enumerate(picks):
        f = min(int(t * FPS), N3D + n_end - 1)
        im = Image.open(os.path.join(comp, "c_%04d.png" % f)).resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (10 + (i % cols) * (tw + 10), 10 + (i // cols) * (th + 10)))
    sheet.save(os.path.join(OUT, "Splice_Storyboard.png"), optimize=True)
    print("wrote Splice_Storyboard.png")


if __name__ == "__main__":
    argv = sys.argv[1:]
    cmd = argv[0] if argv else "compose"
    {"render": cmd_render, "compose": cmd_compose}[cmd](argv)
