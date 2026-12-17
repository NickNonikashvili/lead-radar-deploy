"""
Grow a Mutant: Mutant Reveal v3, the 3D preview renderer (Blender 5.x, Cycles on the CPU).

The reveal is one 3D shot list: a glowing specimen core sits on a launch pad, blasts up a shaft of tier gates
(one ring per tier, shattering as the core punches through), arcs over onto a summit platform, cracks open, and the
mutant drops out onto the platform. A 3D "1 in X" counter rides at the top of the screen and climbs gate by gate.

    python reveal3d.py LEVEL [--still 1.2,card+1.4] [--frames A:B] [--res 960x540] [--samples 12] [--out DIR]
                             [--nomb] [--threads N] [--every N/K]

--still takes seconds or a beat name plus an offset (card+1.4). --every 2/0 renders every 2nd frame starting at 0 (run
two processes, 2/0 and 2/1, to share the machine); frames that already exist are skipped. The previews were rendered
with --res 800x450 --samples 6 --nomb and scaled to 1280 x 720 by finish.py.

LEVEL is one of pop, shine, climb, ascend, legend, glitch. Frames go to DIR/f_0000.png ... and the timeline (all the
beat times, used by the sound and the end-card overlay) to DIR/timeline.json.
"""
import json
import math
import zlib
import os
import random
import sys

import bpy  # noqa: I001  (bpy first: it makes bmesh importable)
import bmesh
from mathutils import Euler, Matrix, Quaternion, Vector

BL = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "blender"))
sys.path.insert(0, BL)
import make_marketing as M  # noqa: E402
from sam import core  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_BOLD = os.path.join(HERE, "Fredoka-Bold.ttf")
FPS = 30

# name shown, main colour, second colour, the "1 in X" where the tier starts
TIERS = [None,
         ("Common", "#9EA3B8", "#6E7488", 1.0),
         ("Uncommon", "#5CC23A", "#3A8F22", 1e1),
         ("Rare", "#4FA8FF", "#2C74D6", 1e2),
         ("Epic", "#A27BFF", "#6F45E0", 1e3),
         ("Legendary", "#FFB020", "#E07A00", 1e4),
         ("Mythic", "#FF4F7B", "#C21F4E", 1e5),
         ("Chromatic", "#78FFEB", "#FF7AC8", 1e6),
         ("Divine", "#FFD54A", "#FFF6D6", 1e7),
         ("Celestial", "#8FE3FF", "#B9A2FF", 1e8),
         ("Cosmic", "#FF4FD8", "#1B1446", 1e10),
         ("Eternal", "#FF2E4D", "#FFB020", 1e12),
         ("?@$73.gndkx!", "#00F0FF", "#FF00D4", 1e15)]
CYAN, MAGENTA = "#00F0FF", "#FF00D4"
GLITCH_CHARS = "!@#$%&?0123456789abcdefghijklmnopqrstuvwxyz."

# --------------------------------------------------------------------------- the six preview levels
LEVELS = {
    "pop": dict(title="Pop", name="Crab", body="Crab", traits=[], aura="Normal", X=25, R=2,
                gaps=[0.62], launch=0.5, arc=0.62, roll=0.38, crack=0.32, hold=2.4, size=4.0,
                shots=[("launch", 1)], chips=[], source="Sprout Stand", again="Hatch again", rz=28),
    "shine": dict(title="Shine", name="Horned Wolf", body="Wolf", traits=["Horns"], aura="Normal", X=1600, R=4,
                  gaps=[0.66, 0.86, 1.12], launch=0.6, arc=0.8, roll=0.75, crack=0.5, hold=2.7, size=4.2,
                  shots=[("launch", 1), ("orbit", 1), ("flyby", 1)], chips=["Horns"], source="Bloom Stand",
                  again="Hatch again", rz=30),
    "climb": dict(title="Climb", name="Gold Dragon", body="Dragon", traits=[], aura="Gold", X=125000, R=6,
                  gaps=[0.62, 0.74, 0.9, 1.15, 1.45], launch=0.7, arc=0.95, roll=1.0, crack=0.7, hold=3.0,
                  size=4.6, shots=[("launch", 1), ("chase", 2), ("top", 1), ("flyby", 1)], chips=["Gold"],
                  source="Mythic Egg", again="Equip", rz=32),
    "ascend": dict(title="Ascend", name="Moonmoth", body="Moonmoth", traits=[], aura="Normal", X=4e8, R=9,
                   gaps=[0.6, 0.68, 0.78, 0.92, 1.1, 1.32, 1.58, 1.9], launch=0.75, arc=1.05, roll=1.3, crack=0.9,
                   hold=3.2, size=4.8, shots=[("launch", 1), ("chase", 3), ("orbit", 1), ("top", 1), ("chase", 1),
                                               ("flyby", 1)],
                   chips=[], source="Splice", again="Equip", rz=24, news="Tester got a Moonmoth!"),
    "legend": dict(title="Legend", name="Ouroboros", body="Ouroboros", traits=[], aura="Normal",
                   X=1.5e12, R=11, gaps=[0.58, 0.64, 0.72, 0.84, 0.98, 1.14, 1.32, 1.52, 1.76, 2.1],
                   launch=0.8, arc=1.1, roll=1.5, crack=1.1, hold=3.4, size=5.0,
                   shots=[("launch", 1), ("chase", 3), ("top", 1), ("orbit", 2), ("flyby", 1), ("chase", 1),
                          ("flyby", 1)],
                   chips=["Huge"], source="Splice", again="Equip", rz=30, news="Tester got an Ouroboros!"),
    "glitch": dict(title="Glitch", name="Glitch", body="Glitch", traits=[], aura="Normal", X=7.3e15, R=12,
                   gaps=[0.58, 0.64, 0.72, 0.84, 0.98, 1.14, 1.32, 1.52, 1.76, 2.05, 2.9],
                   launch=0.8, arc=1.15, roll=1.9, crack=1.35, hold=3.6, size=5.0,
                   shots=[("launch", 1), ("chase", 3), ("top", 1), ("orbit", 2), ("flyby", 1), ("chase", 2),
                          ("glitch", 1)],
                   chips=[], source="Splice", again="Equip", rz=30, news="Tester broke reality"),
}


# --------------------------------------------------------------------------- small maths
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def seg(t, a, b):
    return clamp((t - a) / (b - a)) if b > a else (1.0 if t >= b else 0.0)


def out_cubic(k):
    return 1 - (1 - k) ** 3


def in_cubic(k):
    return k ** 3


def in_quad(k):
    return k * k


def io_cubic(k):
    return 4 * k ** 3 if k < 0.5 else 1 - (-2 * k + 2) ** 3 / 2


def io_sine(k):
    return -(math.cos(math.pi * k) - 1) / 2


def out_back(k, s=1.7):
    return 1 + (s + 1) * (k - 1) ** 3 + s * (k - 1) ** 2


def lerp_log(a, b, k):
    return math.exp(lerp(math.log(a), math.log(b), k))


def srgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def lin(h, a=1.0):
    return tuple(core.srgb_to_linear(x) for x in srgb(h)) + (a,)


def mixh(a, b, k):
    A, B = srgb(a), srgb(b)
    return "#" + "".join("%02X" % round(255 * lerp(x, y, k)) for x, y in zip(A, B))


def tier_color(k):
    return TIERS[k][1]


def tier_name(k):
    return TIERS[k][0] if k == 12 else TIERS[k][0].upper()


UNITS = [(1e18, "Qi"), (1e15, "Qa"), (1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")]


def fmt(v):
    """1 in ... number: whole numbers under 1,000, then K, M, B, T, Qa, Qi with up to 3 significant digits."""
    if v < 999.5:
        return str(max(1, int(round(v))))
    for i, (u, s) in enumerate(UNITS):
        if v >= u * 0.9995:
            x = v / u
            txt = "%d" % round(x) if x >= 99.95 else ("%.1f" % x if x >= 9.995 else "%.2f" % x)
            if "." in txt:
                txt = txt.rstrip("0").rstrip(".")
            if txt == "1000" and i > 0:
                return "1" + UNITS[i - 1][1]
            return txt + s
    return str(int(v))


def scramble(text, t, amount, seed=0, step=0.08):
    r = random.Random(int(t / step) * 7919 + seed)
    return "".join((GLITCH_CHARS[r.randrange(len(GLITCH_CHARS))] if c not in " " and r.random() < amount else c)
                   for c in text)


def noise1(t, seed):
    return (math.sin(t * 13.1 + seed * 1.7) * 0.5 + math.sin(t * 29.3 + seed * 3.1) * 0.3
            + math.sin(t * 51.7 + seed * 0.7) * 0.2)


# --------------------------------------------------------------------------- the timeline of one level
def build_timeline(cfg):
    R = cfg["R"]
    n = R - 1
    gaps = cfg["gaps"][:n]
    T = dict(level=cfg["key"], R=R, X=cfg["X"], launch=cfg["launch"])
    hits, t = [], cfg["launch"]
    for g in gaps:
        t += g
        hits.append(round(t, 3))
    T["hits"] = hits
    # the core leans on the gate's skin before it punches through: only on the longer gaps
    T["strain"] = [round(clamp((g - 0.85) * 0.5, 0, 0.7), 3) if g > 1.05 else 0.0 for g in gaps]
    if R == 12:
        T["strain"][-1] = 1.2
    last = hits[-1] if hits else cfg["launch"]
    T["arc"] = [last, round(last + cfg["arc"], 3)]
    T["lock"] = round(T["arc"][1] + cfg["roll"], 3)            # the number stops on the species' X
    T["burst"] = round(T["lock"] + cfg["crack"], 3)            # the core bursts, the mutant appears
    T["land"] = round(T["burst"] + 0.42, 3)
    T["card"] = round(T["land"] + 0.5, 3)
    T["end"] = round(T["card"] + cfg["hold"], 3)
    # gate heights, the summit platform
    T["G"] = [12.0 + 17.0 * i for i in range(n)]
    top = T["G"][-1] if n else 4.0
    T["S"] = top + 6.0
    T["P"] = [0.0, 11.0, T["S"]]
    T["Z0"] = 1.6
    T["HOV"] = 5.2
    return T


def counter_value(T, t):
    """The 1-in-X number: climbs on a log scale, each gate exactly at its tier's number, then eases onto X."""
    V = [TIERS[k][3] for k in range(1, 13)]
    hits, X = T["hits"], T["X"]
    if t <= T["launch"]:
        return 1.0
    prev_t, prev_v = T["launch"], 1.0
    for i, h in enumerate(hits):
        target = V[i + 1]
        if t < h:
            return lerp_log(prev_v, target, io_sine(seg(t, prev_t, h)))
        prev_t, prev_v = h, target
    if t < T["lock"]:
        return lerp_log(prev_v, X, out_cubic(seg(t, prev_t, T["lock"])))
    return X


def tier_at(T, t):
    k = 1
    for i, h in enumerate(T["hits"]):
        if t >= h:
            k = i + 2
    return k


# --------------------------------------------------------------------------- materials
MATS = {}


def _new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    return m, nt, out


def mat_emit(name="M_Emit", k=5.0):
    """Opaque glow: colour = object colour, strength = k * object alpha."""
    if name in MATS:
        return MATS[name]
    m, nt, out = _new_mat(name)
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = k
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(oi.outputs["Color"], em.inputs["Color"])
    nt.links.new(oi.outputs["Alpha"], mul.inputs[0])
    nt.links.new(mul.outputs[0], em.inputs["Strength"])
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


def mat_add(name="M_Add", k=4.0, fade=None, soft=False):
    """Additive light (transparent + emission): colour = object colour, strength = k * object alpha.
    fade='gz' fades it along the object's generated Z (1 at the bottom, 0 at the top)."""
    if name in MATS:
        return MATS[name]
    m, nt, out = _new_mat(name)
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = k
    nt.links.new(oi.outputs["Alpha"], mul.inputs[0])
    strength = mul.outputs[0]
    if fade:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Generated"], sep.inputs[0])
        inv = nt.nodes.new("ShaderNodeMath")
        inv.operation = "SUBTRACT"
        inv.inputs[0].default_value = 1.0
        nt.links.new(sep.outputs["Z" if fade == "gz" else "Y"], inv.inputs[1])
        pw = nt.nodes.new("ShaderNodeMath")
        pw.operation = "POWER"
        pw.inputs[1].default_value = 1.6
        nt.links.new(inv.outputs[0], pw.inputs[0])
        m2 = nt.nodes.new("ShaderNodeMath")
        m2.operation = "MULTIPLY"
        nt.links.new(strength, m2.inputs[0])
        nt.links.new(pw.outputs[0], m2.inputs[1])
        strength = m2.outputs[0]
    if soft:  # a glow ball: bright where it faces the camera, nothing at its outline
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.5
        inv = nt.nodes.new("ShaderNodeMath")
        inv.operation = "SUBTRACT"
        inv.inputs[0].default_value = 1.0
        nt.links.new(lw.outputs["Facing"], inv.inputs[1])
        pw = nt.nodes.new("ShaderNodeMath")
        pw.operation = "POWER"
        pw.inputs[1].default_value = 2.4
        nt.links.new(inv.outputs[0], pw.inputs[0])
        m3 = nt.nodes.new("ShaderNodeMath")
        m3.operation = "MULTIPLY"
        nt.links.new(strength, m3.inputs[0])
        nt.links.new(pw.outputs[0], m3.inputs[1])
        strength = m3.outputs[0]
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(oi.outputs["Color"], em.inputs["Color"])
    nt.links.new(strength, em.inputs["Strength"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(tr.outputs[0], add.inputs[0])
    nt.links.new(em.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


def mat_metal(name="M_Metal", color="#1C1736", rough=0.33, metal=0.75):
    if name in MATS:
        return MATS[name]
    m, nt, out = _new_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = lin(color)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    nt.links.new(b.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


def mat_rim(name="M_Rim", base="#120C24", k=3.0, power=3.0):
    """Dark rock with edges that glow in the object's colour (strength = k * alpha)."""
    if name in MATS:
        return MATS[name]
    m, nt, out = _new_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = lin(base)
    b.inputs["Roughness"].default_value = 0.6
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = power
    nt.links.new(lw.outputs["Facing"], pw.inputs[0])
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = k
    nt.links.new(oi.outputs["Alpha"], mul.inputs[0])
    m2 = nt.nodes.new("ShaderNodeMath")
    m2.operation = "MULTIPLY"
    nt.links.new(pw.outputs[0], m2.inputs[0])
    nt.links.new(mul.outputs[0], m2.inputs[1])
    nt.links.new(oi.outputs["Color"], b.inputs["Emission Color"])
    nt.links.new(m2.outputs[0], b.inputs["Emission Strength"])
    nt.links.new(b.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


def mat_flat(name, color, k=1.0):
    """Unlit flat colour (UI pieces: text, ink, plate)."""
    if name in MATS:
        return MATS[name]
    m, nt, out = _new_mat(name)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = lin(color)
    em.inputs["Strength"].default_value = k
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


def mat_text(name="M_Text", top="#FFFFFF", bottom="#D9D2FF", side="#8C80D0", span=(-0.35, 0.35)):
    """Unlit 3D text: a top-to-bottom gradient on the face, a darker colour on the bevelled sides."""
    if name in MATS:
        return MATS[name]
    m, nt, out = _new_mat(name)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = span
    nt.links.new(sep.outputs["Y"], mr.inputs["Value"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = lin(bottom)
    ramp.color_ramp.elements[1].color = lin(top)
    nt.links.new(mr.outputs[0], ramp.inputs["Fac"])
    # the face points at the camera (+Z in the text's space): faces that turn away get the side colour
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    vt = nt.nodes.new("ShaderNodeVectorTransform")
    vt.vector_type = "NORMAL"
    vt.convert_from = "WORLD"
    vt.convert_to = "OBJECT"
    nt.links.new(geo.outputs["Normal"], vt.inputs[0])
    sep2 = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(vt.outputs[0], sep2.inputs[0])
    face = nt.nodes.new("ShaderNodeMapRange")
    face.inputs["From Min"].default_value, face.inputs["From Max"].default_value = 0.55, 0.9
    nt.links.new(sep2.outputs["Z"], face.inputs["Value"])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(face.outputs[0], mix.inputs["Factor"])
    sa = [x for x in mix.inputs if x.name == "A" and x.type == "RGBA"][0]
    sb = [x for x in mix.inputs if x.name == "B" and x.type == "RGBA"][0]
    sa.default_value = lin(side)
    nt.links.new(ramp.outputs["Color"], sb)
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new([x for x in mix.outputs if x.type == "RGBA"][0], em.inputs["Color"])
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


def mat_zone(name, T, k=4.0, add=True):
    """Glow whose colour follows the world height: each zone between two gates has its tier's colour."""
    if name in MATS:
        return MATS[name]
    m, nt, out = _new_mat(name)
    zmax = T["S"] + 60.0
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Position"], sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.0, zmax
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(mr.outputs[0], ramp.inputs["Fac"])
    ramp.color_ramp.interpolation = "CONSTANT"
    els = ramp.color_ramp.elements
    stops = [(0.0, tier_color(1))] + [(g / zmax, tier_color(i + 2) if i + 2 < 12 else CYAN)
                                      for i, g in enumerate(T["G"])]
    while len(els) < len(stops):
        els.new(0.5)
    for e, (pos, c) in zip(sorted(els, key=lambda e: e.position), stops):
        pass
    for i, (pos, c) in enumerate(stops):
        els[i].position = pos
    for e, (pos, c) in zip(sorted(els, key=lambda e: e.position), stops):
        e.color = lin(c)
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = k
    nt.links.new(oi.outputs["Alpha"], mul.inputs[0])
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    nt.links.new(mul.outputs[0], em.inputs["Strength"])
    if add:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        a = nt.nodes.new("ShaderNodeAddShader")
        nt.links.new(tr.outputs[0], a.inputs[0])
        nt.links.new(em.outputs[0], a.inputs[1])
        nt.links.new(a.outputs[0], out.inputs["Surface"])
    else:
        nt.links.new(em.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


def mat_zone_rock(name, T):
    if name in MATS:
        return MATS[name]
    m = mat_zone(name + "_tmp", T, k=1.0, add=False)
    m = m.copy()
    m.name = name
    nt = m.node_tree
    out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
    em = [n for n in nt.nodes if n.type == "EMISSION"][0]
    ramp = [n for n in nt.nodes if n.type == "VALTORGB"][0]
    mul = [n for n in nt.nodes if n.type == "MATH"][0]
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = lin("#15102A")
    b.inputs["Roughness"].default_value = 0.55
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.3
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = 2.5
    nt.links.new(lw.outputs["Facing"], pw.inputs[0])
    m2 = nt.nodes.new("ShaderNodeMath")
    m2.operation = "MULTIPLY"
    m2.inputs[1].default_value = 3.0
    nt.links.new(pw.outputs[0], m2.inputs[0])
    nt.links.new(ramp.outputs["Color"], b.inputs["Emission Color"])
    nt.links.new(m2.outputs[0], b.inputs["Emission Strength"])
    nt.nodes.remove(em)
    nt.nodes.remove(mul)
    nt.links.new(b.outputs[0], out.inputs["Surface"])
    MATS[name] = m
    return m


# --------------------------------------------------------------------------- mesh helpers
COLL = None


def obj(name, me, mats, parent=None):
    ob = bpy.data.objects.new(name, me)
    COLL.objects.link(ob)
    for mt in mats:
        me.materials.append(mt)
    if parent:
        ob.parent = parent
    return ob


def empty(name, parent=None):
    ob = bpy.data.objects.new(name, None)
    COLL.objects.link(ob)
    if parent:
        ob.parent = parent
    return ob


def bm_to_mesh(bm, name, smooth=False):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = smooth
    return me


def torus_arc(R, r, a0, a1, segs=6, ring=8, mat_index=0, bm=None, scale_z=1.0):
    """A piece of a torus round the Z axis from angle a0 to a1 (radians), with flat end caps."""
    bm = bm or bmesh.new()
    rows = []
    for i in range(segs + 1):
        a = lerp(a0, a1, i / segs)
        c, s = math.cos(a), math.sin(a)
        row = []
        for j in range(ring):
            b = 2 * math.pi * j / ring
            rr = R + r * math.cos(b)
            row.append(bm.verts.new((rr * c, rr * s, r * math.sin(b) * scale_z)))
        rows.append(row)
    for i in range(segs):
        for j in range(ring):
            f = bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][(j + 1) % ring], rows[i][(j + 1) % ring]))
            f.material_index = mat_index
    for row, rev in ((rows[0], True), (rows[-1], False)):
        f = bm.faces.new(list(reversed(row)) if rev else row)
        f.material_index = mat_index
    return bm


def annulus(r0, r1, n=64):
    bm = bmesh.new()
    inner = [bm.verts.new((r0 * math.cos(2 * math.pi * i / n), r0 * math.sin(2 * math.pi * i / n), 0)) for i in range(n)]
    outer = [bm.verts.new((r1 * math.cos(2 * math.pi * i / n), r1 * math.sin(2 * math.pi * i / n), 0)) for i in range(n)]
    for i in range(n):
        bm.faces.new((inner[i], outer[i], outer[(i + 1) % n], inner[(i + 1) % n]))
    return bm


def ico(r, subdiv=1, jitter=0.0, seed=0, scale=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=r)
    rnd = random.Random(seed)
    for v in bm.verts:
        v.co = Vector((v.co.x * scale[0], v.co.y * scale[1], v.co.z * scale[2]))
        if jitter:
            v.co *= 1 + rnd.uniform(-jitter, jitter)
    return bm


def box(sx, sy, sz):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz))
    return bm


def cyl(r, h, n=16, r2=None, z0=0.0, cap=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
    for v in bm.verts:
        v.co.z += h / 2 + z0
    return bm


def dome(r, n=32, rings=8):
    bm = bmesh.new()
    rows = [[bm.verts.new((0, 0, r))]]
    for j in range(1, rings + 1):
        phi = (math.pi / 2) * j / rings
        rows.append([bm.verts.new((r * math.sin(phi) * math.cos(2 * math.pi * i / n),
                                   r * math.sin(phi) * math.sin(2 * math.pi * i / n), r * math.cos(phi)))
                     for i in range(n)])
    for i in range(n):
        bm.faces.new((rows[0][0], rows[1][i], rows[1][(i + 1) % n]))
    for j in range(1, rings):
        for i in range(n):
            bm.faces.new((rows[j][i], rows[j + 1][i], rows[j + 1][(i + 1) % n], rows[j][(i + 1) % n]))
    return bm


def rounded_rect_mesh(w, h, r, depth, n=6):
    """A rounded rectangle slab centred on the origin, lying in XY, depth along Z (from -depth to 0)."""
    pts = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180),
                       (w / 2 - r, -h / 2 + r, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    bm = bmesh.new()
    top = [bm.verts.new((x, y, 0)) for x, y in pts]
    bot = [bm.verts.new((x, y, -depth)) for x, y in pts]
    bm.faces.new(top)
    bm.faces.new(list(reversed(bot)))
    m = len(pts)
    for i in range(m):
        bm.faces.new((bot[i], bot[(i + 1) % m], top[(i + 1) % m], top[i]))
    return bm


def rounded_frame_mesh(w, h, r, t, depth, n=6):
    """The outline of a rounded rectangle (a frame t wide), lying in XY, from z=0 to z=depth."""
    def ring(ww, hh, rr):
        pts = []
        for cx, cy, a0 in ((ww / 2 - rr, hh / 2 - rr, 0), (-ww / 2 + rr, hh / 2 - rr, 90),
                           (-ww / 2 + rr, -hh / 2 + rr, 180), (ww / 2 - rr, -hh / 2 + rr, 270)):
            for i in range(n + 1):
                a = math.radians(a0 + 90 * i / n)
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        return pts
    o, i_ = ring(w + t, h + t, r + t / 2), ring(w - t, h - t, max(0.01, r - t / 2))
    bm = bmesh.new()
    vo0 = [bm.verts.new((x, y, 0)) for x, y in o]
    vi0 = [bm.verts.new((x, y, 0)) for x, y in i_]
    vo1 = [bm.verts.new((x, y, depth)) for x, y in o]
    vi1 = [bm.verts.new((x, y, depth)) for x, y in i_]
    m = len(o)
    for k in range(m):
        k2 = (k + 1) % m
        bm.faces.new((vo1[k], vi1[k], vi1[k2], vo1[k2]))
        bm.faces.new((vo0[k2], vi0[k2], vi0[k], vo0[k]))
        bm.faces.new((vo0[k], vo0[k2], vo1[k2], vo1[k]))
        bm.faces.new((vi0[k2], vi0[k], vi1[k], vi1[k2]))
    return bm


def setc(ob, hexc, a=1.0):
    c = lin(hexc)
    ob.color = (c[0], c[1], c[2], a)


def seta(ob, a):
    c = ob.color
    ob.color = (c[0], c[1], c[2], a)


_FONT = {}


def font():
    if "b" not in _FONT:
        _FONT["b"] = bpy.data.fonts.load(FONT_BOLD)
    return _FONT["b"]


def text(name, body, size, mats, parent=None, extrude=0.06, bevel=0.012, offset=0.0, align="CENTER"):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body
    cu.font = font()
    cu.size = size
    cu.extrude = extrude
    cu.bevel_depth = bevel
    cu.bevel_resolution = 1
    cu.resolution_u = 4
    cu.offset = offset
    cu.align_x = align
    cu.align_y = "CENTER"
    ob = bpy.data.objects.new(name, cu)
    COLL.objects.link(ob)
    for mt in mats:
        cu.materials.append(mt)
    if parent:
        ob.parent = parent
    return ob


# --------------------------------------------------------------------------- the scene
class Scene:
    def __init__(self, key, res=(960, 540), samples=12):
        self.key = key
        cfg = dict(LEVELS[key])
        cfg["key"] = key
        self.cfg = cfg
        self.T = T = build_timeline(cfg)
        self.R = cfg["R"]
        self.glitch = self.R == 12
        self.rnd = random.Random(11)
        global COLL
        bpy.ops.wm.read_factory_settings(use_empty=True)
        core.PALETTE_IMAGE_PATH = core.save_palette_textures(M.TMP)["Normal"]
        core.setup_render(res=512, samples=samples)
        M.RIG = core._RIG
        sc = self.sc = bpy.context.scene
        for k in ("sun", "fill", "ground"):
            bpy.data.objects.remove(core._RIG[k])
        sc.render.film_transparent = False
        sc.render.resolution_x, sc.render.resolution_y = res
        sc.render.fps = FPS
        sc.render.use_persistent_data = True
        sc.cycles.samples = samples
        sc.cycles.use_adaptive_sampling = True
        sc.cycles.adaptive_threshold = 0.05
        sc.cycles.max_bounces = 3
        sc.cycles.diffuse_bounces = 1
        sc.cycles.glossy_bounces = 1
        sc.cycles.transmission_bounces = 2
        sc.cycles.transparent_max_bounces = 16
        sc.cycles.caustics_reflective = False
        sc.cycles.caustics_refractive = False
        sc.cycles.blur_glossy = 1.0
        sc.cycles.use_denoising = True
        try:
            sc.cycles.denoiser = "OPENIMAGEDENOISE"
        except Exception:
            pass
        sc.render.use_motion_blur = True
        sc.render.motion_blur_shutter = 0.45
        sc.render.image_settings.color_mode = "RGB"
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        sc.view_settings.exposure = 0.0
        COLL = M.COLL = core.ensure_collection("Reveal")
        self.world()
        self.compositor()
        self.cam = core._RIG["cam"]
        self.cam.data.lens = 24
        self.cam.data.clip_start = 0.05
        self.cam.data.clip_end = 600
        self.cam.data.sensor_fit = "HORIZONTAL"
        self.cam.data.sensor_width = 36
        self.build_mutant()
        self.build_stars()
        self.build_pad()
        self.build_shaft()
        self.build_gates()
        self.build_core()
        self.build_summit()
        self.build_counter()
        self.build_title()
        self.build_confetti()
        if self.glitch:
            self.build_glitch()
        for ob in self.hud.children_recursive:
            try:
                ob.cycles.use_deform_motion = False
            except Exception:
                pass
        self.shots = self.shot_list()
        bpy.app.handlers.frame_change_pre.clear()
        bpy.app.handlers.frame_change_pre.append(self._handler)

    # ------------------------------------------------------------------ world, compositor
    def world(self):
        w = self.sc.world
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputWorld")
        bg = nt.nodes.new("ShaderNodeBackground")
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Generated"], sep.inputs[0])
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.35
        ramp.color_ramp.elements[0].color = lin("#030208")
        ramp.color_ramp.elements[1].position = 0.75
        ramp.color_ramp.elements[1].color = lin("#1A0E3C" if not self.glitch else "#0B1426")
        nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
        bg.inputs["Strength"].default_value = 1.0
        nt.links.new(bg.outputs[0], out.inputs["Surface"])

    def compositor(self):
        sc = self.sc
        ng = bpy.data.node_groups.new("RevealComp", "CompositorNodeTree")
        sc.compositing_node_group = ng
        sc.render.compositor_device = "CPU"
        rl = ng.nodes.new("CompositorNodeRLayers")
        gl = ng.nodes.new("CompositorNodeGlare")
        gl.inputs["Type"].default_value = "Bloom"
        gl.inputs["Quality"].default_value = "Medium"
        gl.inputs["Threshold"].default_value = 1.0
        gl.inputs["Strength"].default_value = 0.42
        gl.inputs["Size"].default_value = 0.6
        out = ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        go = ng.nodes.new("NodeGroupOutput")
        ng.links.new(rl.outputs["Image"], gl.inputs["Image"])
        ng.links.new(gl.outputs["Image"], go.inputs[0])
        self.glare = gl

    # ------------------------------------------------------------------ the mutant
    def build_mutant(self):
        cfg = self.cfg
        objs = M.mutant(cfg["body"], cfg["traits"], cfg["aura"], (0, 0, 0), 0, 1.0)
        bpy.context.view_layer.update()
        mn, mx = core.bbox(objs)
        h = mx.z - mn.z
        wdt = max(mx.x - mn.x, mx.y - mn.y)
        s = cfg["size"] / max(h, 0.72 * wdt)
        self.mut_root = empty("MutantRoot")
        for ob in objs:
            ob.parent = self.mut_root
            ob.location = (0, 0, 0)
            ob.rotation_euler = (0, 0, 0)
            ob.scale = (1, 1, 1)
        self.mut_objs = objs
        self.mut_scale = s
        self.mut_h = h * s
        self.mut_root.scale = (0, 0, 0)
        # glitch ghosts: flat cyan and magenta copies that tear in either side of the real one
        self.ghosts = []
        if self.R == 12:
            for col in (CYAN, MAGENTA):
                g = empty("Ghost_" + col, None)
                mt = mat_add("M_Ghost" + col[1:], k=2.2)
                for ob in objs:
                    if ob.type != "MESH":
                        continue
                    c = bpy.data.objects.new(ob.name + "_g", ob.data.copy())
                    COLL.objects.link(c)
                    c.data.materials.clear()
                    c.data.materials.append(mt)
                    c.parent = g
                    c.matrix_parent_inverse = Matrix()
                    c.matrix_basis = ob.matrix_basis.copy()
                    setc(c, col, 0.0)
                g.scale = (0, 0, 0)
                self.ghosts.append((g, col))

    # ------------------------------------------------------------------ backdrop
    def build_stars(self):
        bm = bmesh.new()
        rnd = random.Random(3)
        for _ in range(420):
            d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1) * 0.8 + 0.3)).normalized()
            p = d * rnd.uniform(160, 220) + Vector((0, 0, self.T["S"] * 0.5))
            s = rnd.uniform(0.25, 0.7)
            ret = bmesh.ops.create_icosphere(bm, subdivisions=0, radius=s)
            for v in ret["verts"]:
                v.co += p
        st = obj("Stars", bm_to_mesh(bm, "Stars"), [mat_emit("M_Star", 3.0)])
        setc(st, "#DCD6FF", 1.0)

    def build_pad(self):
        pad = obj("Pad", bm_to_mesh(cyl(3.8, 0.7, 32, r2=3.4, z0=-0.7), "Pad"), [mat_metal()])
        under = obj("PadUnder", bm_to_mesh(cyl(3.4, 3.0, 24, r2=0.8, z0=0.0), "PadUnder"), [mat_metal()])
        under.rotation_euler = (math.pi, 0, 0)
        under.location = (0, 0, -0.7)
        self.pad_rings = []
        for i, (r0, r1) in enumerate(((0.9, 1.15), (1.9, 2.15), (2.95, 3.25))):
            o = obj("PadRing%d" % i, bm_to_mesh(annulus(r0, r1), "PadRing"), [mat_emit()])
            o.location = (0, 0, 0.02)
            setc(o, "#FFFFFF", 0.2)
            self.pad_rings.append(o)
        # specks of energy that spiral into the core while it charges
        self.charge = []
        rnd = random.Random(5)
        for i in range(26):
            o = obj("Charge%d" % i, bm_to_mesh(ico(0.07, 1), "Charge"), [mat_add()])
            setc(o, "#FFFFFF", 0.0)
            self.charge.append((o, rnd.uniform(0, 1), rnd.uniform(0, 6.283), rnd.uniform(-1.2, 1.6)))
        self.pad_wave = obj("PadWave", bm_to_mesh(annulus(0.9, 1.0, 96), "PadWave"), [mat_add()])
        self.pad_wave.location = (0, 0, 0.05)
        self.pad_wave.scale = (0, 0, 0)
        self.puffs = []
        for i in range(10):
            o = obj("Puff%d" % i, bm_to_mesh(ico(0.6, 1), "Puff", True), [mat_add("M_Puff", 1.0, soft=True)])
            setc(o, "#B9B2D8", 0.0)
            self.puffs.append((o, 2 * math.pi * i / 10 + rnd.uniform(-0.2, 0.2)))

    def build_shaft(self):
        T = self.T
        top = (T["G"][-1] if T["G"] else 4.0) + 4.0
        mz = mat_zone("M_Zone", T, k=4.0)
        self.rails = []
        for i in range(4):
            a = math.radians(45 + 90 * i)
            o = obj("Rail%d" % i, bm_to_mesh(box(0.16, 0.16, top + 3), "Rail"), [mz])
            o.location = (8.6 * math.cos(a), 8.6 * math.sin(a), (top - 3) / 2)
            o.rotation_euler = (0, 0, a)
            setc(o, "#FFFFFF", 0.9)
            self.rails.append(o)
        # horizontal hoops every few metres: the shaft's walls
        self.hoops = []
        z = 3.0
        while z < top:
            o = obj("Hoop", bm_to_mesh(torus_arc(8.6, 0.05, 0, 2 * math.pi, 48, 6), "Hoop"), [mz])
            o.location = (0, 0, z)
            setc(o, "#FFFFFF", 0.55)
            self.hoops.append(o)
            z += 5.5
        # long thin streaks: speed lines as the camera rushes up
        rnd = random.Random(9)
        self.streaks = []
        for i in range(90):
            a = rnd.uniform(0, 2 * math.pi)
            r = rnd.uniform(7.0, 10.5)
            ln = rnd.uniform(1.5, 6.0)
            o = obj("Streak%d" % i, bm_to_mesh(cyl(0.022, ln, 5), "Streak"), [mz])
            o.location = (r * math.cos(a), r * math.sin(a), rnd.uniform(-2, top + 6))
            setc(o, "#FFFFFF", rnd.uniform(0.35, 0.9))
            self.streaks.append(o)
        # floating rocks and crystals round the shaft
        self.rocks = []
        mr = mat_zone_rock("M_ZoneRock", T)
        P = Vector(T["P"])
        for i in range(85):
            for _ in range(20):
                a = rnd.uniform(0, 2 * math.pi)
                r = rnd.uniform(12, 32)
                z = rnd.uniform(-8, T["S"] + 22)
                p = Vector((r * math.cos(a), r * math.sin(a), z))
                if (p - P).length > 14 and not (z > T["S"] - 6 and p.y > 0 and abs(p.x) < 16):
                    break
            if i % 3 == 0:
                bm = ico(rnd.uniform(0.3, 0.7), 0, 0.0, i, (0.45, 0.45, 1.6))
            else:
                bm = ico(rnd.uniform(0.5, 1.9), 1, 0.25, i)
            o = obj("Rock%d" % i, bm_to_mesh(bm, "Rock"), [mr])
            o.location = p
            e = (rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3))
            o.rotation_euler = e
            self.rocks.append((o, Vector(p), Euler(e), Vector((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4),
                                                               rnd.uniform(-0.4, 0.4)))))

    # ------------------------------------------------------------------ gates
    def build_gates(self):
        T = self.T
        self.gates = []
        rnd = random.Random(21)
        for i, gz in enumerate(T["G"]):
            k = i + 2
            col = tier_color(k)
            g = dict(k=k, z=gz, col=col, segs=[], chunks=[], sparks=[])
            n = 16
            for j in range(n):
                a0 = 2 * math.pi * j / n + 0.02
                a1 = 2 * math.pi * (j + 1) / n - 0.02
                bm = torus_arc(6.0, 0.55, a0, a1, 4, 8, 0)
                torus_arc(5.42, 0.2, a0 + 0.01, a1 - 0.01, 4, 6, 1, bm)
                # a stud on the outside every other segment
                if j % 2 == 0:
                    am = (a0 + a1) / 2
                    st = bmesh.ops.create_cube(bm, size=1.0)
                    for v in st["verts"]:
                        v.co = Vector((v.co.x * 0.5, v.co.y * 0.5, v.co.z * 1.4))
                        v.co.rotate(Euler((0, 0, am)))
                        v.co += Vector((6.55 * math.cos(am), 6.55 * math.sin(am), 0))
                    for f in st["faces"] if "faces" in st else []:
                        f.material_index = 0
                me = bm_to_mesh(bm, "GateSeg")
                cols = [mat_metal("M_GateMetal", "#221A40" if k < 12 else "#0A0A10")]
                cols.append(mat_emit("M_GateNeon", 6.0))
                o = obj("Gate%d_Seg%d" % (k, j), me, cols)
                o.location = (0, 0, gz)
                am = (a0 + a1) / 2
                setc(o, (CYAN if j % 2 else MAGENTA) if k == 12 else col, 1.0)
                vel = Vector((math.cos(am), math.sin(am), 0)) * rnd.uniform(9, 16) + Vector((0, 0, rnd.uniform(2, 9)))
                spin = Vector((rnd.uniform(-7, 7), rnd.uniform(-7, 7), rnd.uniform(-4, 4)))
                g["segs"].append((o, vel, spin))
            for j in range(6):
                a = 2 * math.pi * j / 6 + 0.3
                o = obj("Gate%d_Chunk%d" % (k, j), bm_to_mesh(ico(0.45, 0, 0.0, j, (1, 1, 1.3)), "Chunk"),
                        [mat_rim("M_ChunkRim", k=4.0)])
                setc(o, col if k < 12 else CYAN, 1.0)
                vel = Vector((math.cos(a), math.sin(a), 0)) * rnd.uniform(10, 15) + Vector((0, 0, rnd.uniform(3, 8)))
                g["chunks"].append((o, a, vel))
            for j in range(22):
                o = obj("Gate%d_Spark%d" % (k, j), bm_to_mesh(box(0.06, 0.06, 0.7), "Spark"), [mat_add("M_Spark", 6.0)])
                setc(o, mixh(col, "#FFFFFF", 0.5) if k < 12 else (CYAN if j % 2 else MAGENTA), 0.0)
                d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), abs(rnd.gauss(0, 0.8)) + 0.2)).normalized()
                g["sparks"].append((o, d * rnd.uniform(14, 30)))
            mem = obj("Gate%d_Skin" % k, bm_to_mesh(dome(5.5), "Skin"), [mat_add("M_Skin", 0.9)])
            mem.location = (0, 0, gz)
            setc(mem, col, 0.22)
            g["skin"] = mem
            wave = obj("Gate%d_Wave" % k, bm_to_mesh(annulus(0.9, 1.0, 96), "Wave"), [mat_add("M_Wave", 5.0)])
            wave.location = (0, 0, gz)
            wave.scale = (0, 0, 0)
            setc(wave, mixh(col, "#FFFFFF", 0.3), 0.0)
            g["wave"] = wave
            flash = obj("Gate%d_Flash" % k, bm_to_mesh(ico(1.0, 2), "Flash", True), [mat_add("M_Flash", 3.5, soft=True)])
            flash.location = (0, 0, gz)
            flash.scale = (0, 0, 0)
            setc(flash, mixh(col, "#FFFFFF", 0.4), 0.0)
            g["flash"] = flash
            li = bpy.data.lights.new("GateLight%d" % k, "POINT")
            li.color = lin(col)[:3]
            li.energy = 400
            li.shadow_soft_size = 2.0
            lo = bpy.data.objects.new("GateLight%d" % k, li)
            COLL.objects.link(lo)
            lo.location = (0, 0, gz)
            g["light"] = lo
            self.gates.append(g)

    # ------------------------------------------------------------------ the core
    def build_core(self):
        self.core = empty("CoreRoot")
        self.core_spin = empty("CoreSpin", self.core)
        # crystal shell in 14 pieces
        base = ico(0.85, 1, 0.0, 0, (1, 1, 1.28))
        bm_src = base
        bm_src.faces.ensure_lookup_table()
        rnd = random.Random(4)
        seeds = [Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized() for _ in range(14)]
        groups = {}
        for f in bm_src.faces:
            c = f.calc_center_median().normalized()
            gi = max(range(len(seeds)), key=lambda q: c.dot(seeds[q]))
            groups.setdefault(gi, []).append([v.co.copy() for v in f.verts])
        bm_src.free()
        self.shell = []
        mshell = mat_rim("M_Shell", base="#2A1F55", k=3.5, power=1.6)
        for gi, faces in groups.items():
            bm = bmesh.new()
            cen = Vector()
            cnt = 0
            for fv in faces:
                for co in fv:
                    cen += co
                    cnt += 1
            cen /= cnt
            for fv in faces:
                outer = [bm.verts.new(co - cen) for co in fv]
                inner = [bm.verts.new(co * 0.86 - cen) for co in fv]
                bm.faces.new(outer)
                bm.faces.new(list(reversed(inner)))
                m = len(fv)
                for q in range(m):
                    bm.faces.new((outer[q], inner[q], inner[(q + 1) % m], outer[(q + 1) % m]))
            bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
            o = obj("Shell%d" % gi, bm_to_mesh(bm, "Shell"), [mshell], self.core_spin)
            o.location = cen
            setc(o, "#FFFFFF", 1.0)
            d = cen.normalized()
            self.shell.append((o, Vector(cen), d * rnd.uniform(9, 15) + Vector((0, 0, rnd.uniform(1, 5))),
                               Vector((rnd.uniform(-9, 9), rnd.uniform(-9, 9), rnd.uniform(-9, 9)))))
        self.heart = obj("CoreHeart", bm_to_mesh(ico(0.6, 2), "Heart"), [mat_emit("M_Heart", 8.0)], self.core_spin)
        setc(self.heart, "#FFFFFF", 1.0)
        self.halo = obj("CoreHalo", bm_to_mesh(ico(1.0, 2), "Halo", True), [mat_add("M_Halo", 2.2, soft=True)], self.core)
        self.halo.scale = (1.9, 1.9, 2.1)
        setc(self.halo, "#FFFFFF", 0.5)
        self.cage = []
        for i, rot in enumerate(((math.radians(70), 0, 0), (0, math.radians(70), 0), (math.radians(90), 0, math.radians(45)))):
            bm = torus_arc(1.25, 0.045, 0, 2 * math.pi, 40, 6, 0)
            o = obj("Cage%d" % i, bm_to_mesh(bm, "Cage"), [mat_emit()], self.core)
            setc(o, "#FFFFFF", 0.8)
            self.cage.append((o, Euler(rot)))
        self.beads = []
        for i in range(12):
            o = obj("Bead%d" % i, bm_to_mesh(ico(0.07, 1), "Bead"), [mat_add()], self.core)
            setc(o, "#FFFFFF", 1.0)
            self.beads.append(o)
        self.trail = obj("Trail", bm_to_mesh(cyl(0.7, 1.0, 20, r2=0.02, cap=False), "Trail"),
                         [mat_add("M_Trail", 5.0, fade="gz")], self.core)
        self.trail.rotation_euler = (math.pi, 0, 0)
        li = bpy.data.lights.new("CoreLight", "POINT")
        li.energy = 1400
        li.shadow_soft_size = 0.6
        self.core_light = bpy.data.objects.new("CoreLight", li)
        COLL.objects.link(self.core_light)
        self.core_light.parent = self.core
        # pixels that fall off the tier-12 core
        self.pixels = []
        if self.glitch:
            rnd = random.Random(8)
            for i in range(26):
                o = obj("Pixel%d" % i, bm_to_mesh(box(0.16, 0.16, 0.16), "Pixel"), [mat_emit()])
                setc(o, CYAN if i % 2 else MAGENTA, 0.0)
                self.pixels.append((o, rnd.uniform(0, 1), Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0))))

    # ------------------------------------------------------------------ the summit
    def build_summit(self):
        T = self.T
        P = Vector(T["P"])
        col = tier_color(self.R)
        self.summit = empty("Summit")
        self.summit.location = P
        plat = obj("Platform", bm_to_mesh(cyl(5.4, 0.9, 48, r2=5.0, z0=-0.9), "Platform"), [mat_metal()], self.summit)
        under = obj("PlatformUnder", bm_to_mesh(cyl(5.0, 5.0, 32, r2=0.9, z0=0), "PlatUnder"), [mat_metal()], self.summit)
        under.rotation_euler = (math.pi, 0, 0)
        under.location = (0, 0, -0.9)
        self.plat_rings = []
        for i, (r0, r1) in enumerate(((1.4, 1.62), (3.0, 3.22), (4.55, 4.9))):
            o = obj("PlatRing%d" % i, bm_to_mesh(annulus(r0, r1, 72), "PlatRing"), [mat_emit()], self.summit)
            o.location = (0, 0, 0.02)
            setc(o, col, 0.0)
            self.plat_rings.append(o)
        self.plat_lamps = []
        for i in range(12):
            a = 2 * math.pi * i / 12
            o = obj("PlatLamp%d" % i, bm_to_mesh(box(0.35, 0.35, 0.5), "Lamp"), [mat_emit()], self.summit)
            o.location = (5.25 * math.cos(a), 5.25 * math.sin(a), -0.45)
            o.rotation_euler = (0, 0, a)
            setc(o, col, 0.0)
            self.plat_lamps.append(o)
        # light pillars from the rim
        self.beams = []
        for i in range(7):
            a = math.radians(15 + 150 * i / 6)
            o = obj("Beam%d" % i, bm_to_mesh(cyl(0.22, 1.0, 12, cap=False), "Beam"),
                    [mat_add("M_Beam", 3.0, fade="gz")], self.summit)
            o.location = (6.2 * math.cos(a), 6.2 * math.sin(a), -0.6)
            o.scale = (1, 1, 0)
            setc(o, col if self.R < 12 else (CYAN if i % 2 else MAGENTA), 1.0)
            self.beams.append(o)
        # a 3D sunburst far behind the platform: long light blades that turn slowly (the end card's backdrop)
        self.burst_root = empty("SunburstRoot", self.summit)
        self.burst_root.location = (0, 26, 6)
        self.burst_root.rotation_euler = (math.radians(90), 0, 0)
        self.blades = []
        n = 20
        cols = [col, mixh(col, "#FFFFFF", 0.45)]
        if self.R == 7:
            cols = ["#4FF0FF", "#FF5FC8", "#FFE14A"]
        if self.R == 10:
            cols = ["#FF4FD8", "#8E6BFF"]
        if self.R == 11:
            cols = ["#FF2E4D", "#FFB020"]
        if self.R == 12:
            cols = [CYAN, MAGENTA]
        self.blade_spin = empty("BladeSpin", self.burst_root)
        for i in range(n):
            a = 2 * math.pi * i / n
            bm = bmesh.new()
            w = 0.09
            v0 = bm.verts.new((0, 0, 0))
            v1 = bm.verts.new((70 * math.cos(a - w), 70 * math.sin(a - w), 0))
            v2 = bm.verts.new((70 * math.cos(a + w), 70 * math.sin(a + w), 0))
            bm.faces.new((v0, v1, v2))
            o = obj("Blade%d" % i, bm_to_mesh(bm, "Blade"), [mat_add("M_Blade", 1.0)], self.blade_spin)
            setc(o, cols[i % len(cols)], 0.0)
            self.blades.append(o)
        self.glow_disc = obj("BurstGlow", bm_to_mesh(ico(1.0, 2), "BGlow", True), [mat_add("M_BGlow", 1.6, soft=True)], self.burst_root)
        self.glow_disc.scale = (0, 0, 0)
        setc(self.glow_disc, mixh(col, "#FFFFFF", 0.3), 0.0)
        # dashed rings that spin round the mutant
        self.dash = []
        for i in range(3):
            bm = bmesh.new()
            for j in range(18):
                torus_arc(1.0, 0.012, 2 * math.pi * j / 18, 2 * math.pi * (j + 0.55) / 18, 3, 4, 0, bm)
            o = obj("Dash%d" % i, bm_to_mesh(bm, "Dash"), [mat_add("M_Dash", 4.0)], self.summit)
            o.location = (0, 0, 0.9 + 0.75 * i)
            o.scale = (0, 0, 0)
            setc(o, cols[i % len(cols)], 0.0)
            self.dash.append(o)
        # landing: shockwave, dust, chunks of floor
        self.land_wave = obj("LandWave", bm_to_mesh(annulus(0.88, 1.0, 96), "LandWave"), [mat_add("M_Wave", 5.0)], self.summit)
        self.land_wave.location = (0, 0, 0.06)
        self.land_wave.scale = (0, 0, 0)
        setc(self.land_wave, mixh(col, "#FFFFFF", 0.4), 0.0)
        self.land_dust = []
        rnd = random.Random(12)
        for i in range(14):
            o = obj("Dust%d" % i, bm_to_mesh(ico(0.7, 1), "Dust", True), [mat_add("M_Puff", 1.0, soft=True)], self.summit)
            setc(o, "#CFC8F0", 0.0)
            self.land_dust.append((o, 2 * math.pi * i / 14 + rnd.uniform(-0.15, 0.15), rnd.uniform(0.8, 1.3)))
        self.land_bits = []
        for i in range(16):
            o = obj("Bit%d" % i, bm_to_mesh(ico(rnd.uniform(0.12, 0.3), 0, 0.2, i), "Bit"), [mat_rim("M_BitRim", k=3.0)],
                    self.summit)
            setc(o, col, 1.0)
            a = rnd.uniform(0, 2 * math.pi)
            self.land_bits.append((o, Vector((math.cos(a) * rnd.uniform(4, 9), math.sin(a) * rnd.uniform(4, 9),
                                              rnd.uniform(5, 11))), Vector((rnd.uniform(-9, 9), rnd.uniform(-9, 9), 0))))
            o.scale = (0, 0, 0)
        # power beams from the platform rim into the hovering core
        self.feeds = []
        for i in range(6):
            o = obj("Feed%d" % i, bm_to_mesh(cyl(0.06, 1.0, 6, cap=False), "Feed"), [mat_add("M_Feed", 6.0)])
            setc(o, mixh(col, "#FFFFFF", 0.35) if self.R < 12 else (CYAN if i % 2 else MAGENTA), 0.0)
            o.scale = (0, 0, 0)
            self.feeds.append((o, 2 * math.pi * i / 6))
        # lights for the mutant
        def area(name, energy, color, size):
            li = bpy.data.lights.new(name, "AREA")
            li.energy = energy
            li.color = lin(color)[:3]
            li.size = size
            lo = bpy.data.objects.new(name, li)
            COLL.objects.link(lo)
            return lo
        self.key = area("Key", 0, "#FFF4E8", 5.0)
        self.rim1 = area("Rim1", 0, mixh(col, "#FFFFFF", 0.2) if self.R < 12 else CYAN, 4.0)
        self.rim2 = area("Rim2", 0, mixh(col, "#FFFFFF", 0.2) if self.R < 12 else MAGENTA, 4.0)
        self.fill = area("Fill", 0, mixh(col, "#8A7CFF", 0.5), 8.0)

    # ------------------------------------------------------------------ 3D counter and title (fixed to the camera)
    def build_counter(self):
        self.hud = empty("HudRoot", self.cam)
        self.ctr = empty("Counter", self.hud)
        self.plate = obj("CounterPlate", bm_to_mesh(rounded_rect_mesh(1.08, 0.38, 0.08, 0.05), "Plate"),
                         [mat_text("M_Plate", "#2B1E5E", "#170E3A", "#0B0620", (-0.17, 0.17))], self.ctr)
        self.plate.location = (0, 0, -0.03)
        self.rim = obj("CounterRim", bm_to_mesh(rounded_frame_mesh(1.08, 0.38, 0.08, 0.018, 0.03), "Rim"),
                       [mat_emit("M_RimGlow", 2.5)], self.ctr)
        self.rim.location = (0, 0, -0.03)
        self.rim_ink = obj("CounterRimInk", bm_to_mesh(rounded_frame_mesh(1.12, 0.42, 0.095, 0.014, 0.02), "RimInk"),
                           [mat_flat("M_Ink", "#1C0F47")], self.ctr)
        self.rim_ink.location = (0, 0, -0.035)
        white = mat_text("M_Digits", "#FFFFFF", "#E2DCFF", "#7D70C8", (-0.06, 0.06))
        self.m_prefix = mat_emit("M_Prefix", 1.3)
        ink = mat_flat("M_Ink", "#1C0F47")
        self.num = text("CounterNum", "1 in 1", 0.165, [white, self.m_prefix], self.ctr, extrude=0.016, bevel=0.004)
        self.num.location = (0, 0.035, 0.0)
        self.num_ink = text("CounterNumInk", "1 in 1", 0.165, [ink], self.ctr, extrude=0.012, bevel=0.0, offset=0.012)
        self.num_ink.location = (0, 0.035, -0.012)
        self.tier = text("CounterTier", "COMMON", 0.082, [mat_emit("M_TierText", 1.4)], self.ctr, extrude=0.008, bevel=0.002)
        self.tier.location = (0, -0.118, 0.0)
        self.tier_ink = text("CounterTierInk", "COMMON", 0.082, [ink], self.ctr, extrude=0.006, bevel=0.0, offset=0.008)
        self.tier_ink.location = (0, -0.118, -0.008)
        self.tier_ghosts = []
        if self.glitch:
            for col in (CYAN, MAGENTA):
                g = text("CounterTierG" + col, "", 0.082, [mat_add("M_TG" + col[1:], 1.6)], self.ctr, extrude=0.004, bevel=0)
                setc(g, col, 0.0)
                self.tier_ghosts.append(g)
        self._last_text = {}

    def build_title(self):
        """The tier word for the end card: 3D letters that slam in one by one (no ribbon behind them)."""
        R = self.R
        word = (TIERS[12][0] if R == 12 else TIERS[R][0].upper() + ("!!" if R >= 9 else "!"))
        col = tier_color(R)
        if R == 7:
            tops = None
        top, mid, deep = mixh(col, "#FFFFFF", 0.55), col, mixh(col, "#000000", 0.35)
        if R == 11:
            top, mid, deep = "#FFE7A0", "#FF2E4D", "#8A0F25"
        if R == 10:
            top, mid, deep = "#FFD6F6", "#FF4FD8", "#5B1468"
        if R == 12:
            top, mid, deep = "#E8FFFF", CYAN, "#B0009A"
        self.title_root = empty("Title", self.hud)
        self.letters = []
        size = 0.25
        ink = mat_flat("M_Ink", "#1C0F47")
        widths = []
        objs = []
        for i, ch in enumerate(word):
            if R == 7:
                h = i / max(1, len(word) - 1) * 0.85
                import colorsys
                c1 = "#%02X%02X%02X" % tuple(round(255 * v) for v in colorsys.hsv_to_rgb(h, 0.35, 1))
                c2 = "#%02X%02X%02X" % tuple(round(255 * v) for v in colorsys.hsv_to_rgb(h, 0.8, 0.7))
                mt = mat_text("M_TitleC%d" % i, c1, c2, mixh(c2, "#000000", 0.3), (-0.07, 0.08))
            else:
                mt = mat_text("M_Title", top, mid, deep, (-0.07, 0.08))
            L = empty("Letter%d" % i, self.title_root)
            o = text("Letter%d_f" % i, ch, size, [mt], L, extrude=0.03, bevel=0.006)
            oi = text("Letter%d_i" % i, ch, size, [ink], L, extrude=0.024, bevel=0.0, offset=0.016)
            oi.location = (0, 0, -0.02)
            objs.append((L, o, oi, ch))
        bpy.context.view_layer.update()
        for L, o, oi, ch in objs:
            widths.append(o.dimensions.x if ch != " " else size * 0.3)
        gap = size * 0.05
        total = sum(widths) + gap * (len(widths) - 1)
        x = -total / 2
        for (L, o, oi, ch), w in zip(objs, widths):
            L["x"] = x + w / 2
            x += w + gap
            L.scale = (0, 0, 0)
            self.letters.append(L)
        self.title_word = word

    def build_confetti(self):
        R = self.R
        self.confetti = []
        if R < 4:
            return
        col = tier_color(R)
        pal = [col, TIERS[R][2], "#FFFFFF", "#FFD23F", mixh(col, "#FFFFFF", 0.5)]
        if R == 7:
            pal = ["#78FFEB", "#FF7AC8", "#FFE66B", "#FFFFFF", "#A27BFF"]
        if R == 12:
            pal = [CYAN, MAGENTA, "#FFFFFF"]
        rnd = random.Random(77)
        mt = mat_emit("M_Confetti", 1.6)
        for i in range(140):
            bm = box(0.22, 0.13, 0.01) if i % 3 else box(0.14, 0.14, 0.01)
            o = obj("Conf%d" % i, bm_to_mesh(bm, "Conf"), [mt], self.summit)
            setc(o, pal[i % len(pal)], 1.0)
            o.scale = (0, 0, 0)
            side = -1 if i % 2 else 1
            v = Vector((side * rnd.uniform(-2, 7), rnd.uniform(-5, 1), rnd.uniform(12, 20)))
            self.confetti.append((o, side, v, Vector((rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(-8, 8))),
                                  rnd.uniform(0, 0.35), rnd.uniform(0, 6.28)))

    def build_glitch(self):
        """Tier 12: thin torn bars in front of the camera, cyan and magenta (never full screen, never fast)."""
        self.bars = []
        rnd = random.Random(31)
        for i in range(8):
            o = obj("TearBar%d" % i, bm_to_mesh(box(1.0, 1.0, 0.002), "Bar"), [mat_add("M_Bar", 1.2)], self.hud)
            setc(o, CYAN if i % 2 else MAGENTA, 0.0)
            o.scale = (0, 0, 0)
            self.bars.append(o)

    # ------------------------------------------------------------------ the shot list (cuts on action)
    def shot_list(self):
        T = self.T
        hits = T["hits"]
        shots = []
        start, gi = 0.0, 0
        for kind, n in self.cfg["shots"]:
            g_last = min(gi + n, len(hits)) - 1
            end = hits[g_last] + 0.42 if g_last >= 0 else T["arc"][0] + 0.3
            shots.append(dict(kind=kind, t0=start, t1=end, g0=gi, g1=g_last))
            start, gi = end, g_last + 1
        if not shots:
            shots.append(dict(kind="launch", t0=0.0, t1=T["arc"][0] + 0.3, g0=0, g1=-1))
        shots.append(dict(kind="summit", t0=start, t1=999, g0=-1, g1=-1))
        return shots

    # ------------------------------------------------------------------ positions over time
    def core_z_climb(self, t):
        T = self.T
        G, hits, strain = T["G"], T["hits"], T["strain"]
        if t < T["launch"]:
            return T["Z0"] + 0.12 * math.sin(t * 3.0)
        for i, h in enumerate(hits):
            if t < h:
                ts = T["launch"] if i == 0 else hits[i - 1]
                zs = T["Z0"] if i == 0 else G[i - 1] - 0.5
                sd = strain[i]
                tm = h - sd
                zt = G[i] - 2.6 if sd > 0 else G[i] - 0.5
                if t < tm:
                    u = seg(t, ts, tm)
                    if i == 0:
                        e = in_quad(u) if sd == 0 else io_cubic(u)
                    else:
                        e = u if sd == 0 else out_cubic(u)
                    return lerp(zs, zt, e)
                v = seg(t, tm, h)
                return lerp(G[i] - 2.6, G[i] - 0.5, in_cubic(v))
        return None

    def core_pos(self, t):
        T = self.T
        z = self.core_z_climb(t)
        if z is not None:
            return Vector((0, 0, z))
        a0, a1 = T["arc"]
        zl = (T["G"][-1] - 0.5) if T["G"] else T["Z0"]
        P = Vector(T["P"])
        p0 = Vector((0, 0, zl))
        p2 = P + Vector((0, 0, T["HOV"]))
        p1 = Vector((0, 0, T["S"] + 15))
        if t < a1:
            s = out_cubic(seg(t, a0, a1)) if T["G"] else io_cubic(seg(t, a0, a1))
            return p0 * (1 - s) ** 2 + p1 * 2 * (1 - s) * s + p2 * s * s
        return p2 + Vector((0, 0, 0.18 * math.sin((t - a1) * 2.4)))

    def core_vel(self, t):
        d = 1 / 120
        return (self.core_pos(t + d) - self.core_pos(t - d)) / (2 * d)

    def shake(self, t):
        T = self.T
        ev = []
        for i, h in enumerate(T["hits"]):
            ev.append((h, 0.5, 0.18 + 0.025 * (i + 2)))
        ev.append((T["launch"], 0.4, 0.15))
        ev.append((T["burst"], 0.6, 0.42))
        ev.append((T["land"], 0.6, 0.5))
        amp = 0.0
        for t0, d, a in ev:
            if t0 <= t < t0 + d:
                k = (t - t0) / d
                amp = max(amp, a * (1 - k) ** 2)
        # trembling while the core strains against a gate, and while it cracks
        for i, h in enumerate(T["hits"]):
            sd = T["strain"][i]
            if sd > 0 and h - sd <= t < h:
                amp = max(amp, 0.05 + 0.08 * seg(t, h - sd, h))
        if T["lock"] <= t < T["burst"]:
            amp = max(amp, 0.04 + 0.1 * seg(t, T["lock"], T["burst"]))
        return Vector((noise1(t, 1) * amp, noise1(t, 2) * amp, noise1(t, 3) * amp * 0.5))

    def camera(self, t):
        T = self.T
        sh = None
        for s in self.shots:
            if s["t0"] <= t < s["t1"]:
                sh = s
                break
        if sh is None:
            sh = self.shots[-1]
        kind = sh["kind"]
        u = t - sh["t0"]
        cp = self.core_pos(t)
        lens = 24.0
        roll = 0.0
        if kind == "launch":
            a = math.radians(-112 + 14 * u)
            r = 8.0 - 1.2 * seg(t, 0, T["launch"])
            rise = max(0.0, cp.z - T["Z0"])
            pos = Vector((r * math.cos(a), r * math.sin(a), 1.4 + 0.42 * rise))
            tgt = Vector((0, 0, cp.z + 0.8 + 2.5 * seg(t, T["launch"], T["launch"] + 0.4)))
            lens = 26.0
        elif kind == "chase":
            th = math.radians(-60 + 48 * u + 37 * sh["g0"])
            zc = self.core_pos(max(0.0, t - 0.09)).z
            pos = Vector((3.3 * math.cos(th), 3.3 * math.sin(th), zc - 4.6))
            tgt = Vector((0.0, 0.0, cp.z + 6.5))
            roll = math.radians(8) * math.sin(u * 1.7)
            lens = 22.0
        elif kind == "orbit":
            th = math.radians(-30 + 62 * u + 50 * sh["g0"])
            pos = Vector((10.5 * math.cos(th), 10.5 * math.sin(th), cp.z + 1.4))
            tgt = cp + Vector((0, 0, 1.6))
            roll = math.radians(-6)
            lens = 24.0
        elif kind in ("flyby", "glitch"):
            gz = T["G"][sh["g1"]]
            a = math.radians(-95 + 23 * sh["g1"] + 6 * u)
            r = 15.5 - 1.3 * u
            pos = Vector((r * math.cos(a), r * math.sin(a), gz - 3.8 + 0.4 * u))
            tgt = Vector((0, 0, gz + 0.6)).lerp(cp, 0.3)
            lens = 26.0
            if kind == "glitch":
                tt = T["hits"][-1]
                # the camera stalls in blocky jumps once the last gate tears
                if t > tt - T["strain"][-1]:
                    st = int(t / 0.11)
                    rr = random.Random(st)
                    pos += Vector((rr.uniform(-0.25, 0.25), rr.uniform(-0.25, 0.25), rr.uniform(-0.2, 0.2))) * 0.6
        elif kind == "top":
            gz = T["G"][sh["g1"]]
            a = math.radians(-120 + 31 * sh["g1"])
            pos = Vector((3.2 * math.cos(a), 3.2 * math.sin(a), gz + 9.5 - 0.5 * u))
            tgt = Vector((0, 0, gz - 4.0)).lerp(cp, 0.35)
            roll = math.radians(12) * math.sin(u)
            lens = 22.0
        else:  # summit: wide while the core arcs in, then the hero framing on the platform
            P = Vector(T["P"])
            k = io_cubic(seg(t, T["burst"] - 0.25, T["land"] + 0.35))
            phi0 = math.radians(-58 + 10 * seg(t, sh["t0"], T["burst"]))
            phi1 = math.radians(-24 + 9 * seg(t, T["land"], T["end"]))
            phi = lerp(phi0, phi1, k)
            d = lerp(19.0, 12.8, k)
            hgt = lerp(6.5, 2.9, k)
            pos = P + Vector((d * math.sin(phi), -d * math.cos(phi), hgt))
            wide_tgt = P + Vector((0, 0, 3.5)) + (cp - P - Vector((0, 0, 3.5))) * 0.45
            tgt = wide_tgt.lerp(P + Vector((0, 0, 2.75)), k)
            lens = lerp(24.0, 30.0, k)
            # a push-in punch at the burst
            pb = seg(t, T["burst"], T["burst"] + 0.12) * (1 - seg(t, T["burst"] + 0.12, T["burst"] + 0.7))
            pos = pos.lerp(tgt, 0.12 * pb)
        pos = pos + self.shake(t)
        return pos, tgt, roll, lens

    # ------------------------------------------------------------------ per-frame update
    def _handler(self, scene, depsgraph=None):
        self.update(scene.frame_current / FPS + scene.frame_subframe / FPS)

    def update(self, t):
        T = self.T
        R = self.R
        cam = self.cam
        pos, tgt, roll, lens = self.camera(t)
        cam.location = pos
        q = (tgt - pos).to_track_quat("-Z", "Y")
        q = q @ Quaternion((0, 0, 1), roll)
        cam.rotation_mode = "QUATERNION"
        cam.rotation_quaternion = q
        cam.data.lens = lens
        k_now = tier_at(T, t)
        col_now = tier_color(k_now)
        # ---------------- launch pad
        ch = seg(t, 0.0, T["launch"])
        for i, o in enumerate(self.pad_rings):
            on = seg(t, 0.12 * i, 0.12 * i + 0.25)
            setc(o, mixh("#FFFFFF", tier_color(1), 0.3), 0.15 + 0.85 * on * (1 - 0.6 * seg(t, T["launch"] + 0.3, T["launch"] + 1.5)))
        for o, ph, a0, dz in self.charge:
            if t < T["launch"]:
                k = ((t * 1.6 + ph) % 1.0)
                r = lerp(5.5, 0.4, k ** 1.4)
                a = a0 + 5 * k
                o.location = (r * math.cos(a), r * math.sin(a), T["Z0"] + dz * (1 - k))
                o.scale = (1, 1, 1)
                seta(o, 1.0 * math.sin(k * math.pi))
            else:
                o.scale = (0, 0, 0)
        tl = t - T["launch"]
        if 0 <= tl < 0.8:
            k = out_cubic(tl / 0.8)
            s = lerp(0.5, 9.0, k)
            self.pad_wave.scale = (s, s, 1)
            setc(self.pad_wave, "#FFFFFF", 1 - tl / 0.8)
        else:
            self.pad_wave.scale = (0, 0, 0)
        for o, a in self.puffs:
            if 0 <= tl < 1.4:
                k = out_cubic(tl / 1.4)
                r = lerp(1.0, 5.0, k)
                o.location = (r * math.cos(a), r * math.sin(a), 0.4 + 0.6 * k)
                s = lerp(0.5, 1.6, k)
                o.scale = (s, s, s * 0.7)
                seta(o, 0.55 * (1 - k))
            else:
                o.scale = (0, 0, 0)
        # ---------------- shaft: rocks drift and turn; in tier 12 things jump in blocks once reality tears
        tear = 0.0
        if self.glitch:
            h12 = T["hits"][-1]
            tear = seg(t, h12 - T["strain"][-1], h12) * (1 - 0.7 * seg(t, T["land"], T["land"] + 1.0))
        for o, p, e, w in self.rocks:
            o.rotation_euler = (e.x + w.x * t, e.y + w.y * t, e.z + w.z * t)
            off = Vector()
            if tear > 0:
                rr = random.Random(int(t / 0.13) * 31 + zlib.crc32(o.name.encode()) % 1000)
                if rr.random() < 0.3 * tear:
                    off = Vector((rr.uniform(-1.5, 1.5), 0, rr.uniform(-0.5, 0.5)))
            o.location = p + Vector((0, 0, 0.3 * math.sin(t * 0.7 + p.x))) + off
        if tear > 0:
            for o in self.streaks[::3] + self.hoops[::2]:
                rr = random.Random(int(t / 0.13) * 17 + zlib.crc32(o.name.encode()) % 997)
                o.delta_location = (rr.uniform(-1, 1) * tear if rr.random() < 0.4 else 0, 0, 0)
        # ---------------- gates
        for i, g in enumerate(self.gates):
            h = T["hits"][i]
            sd = T["strain"][i]
            tau = t - h
            if tau < 0:
                st = seg(t, h - sd, h) if sd > 0 else 0.0
                near = seg(t, h - 1.2, h)
                for j, (o, vel, spin) in enumerate(g["segs"]):
                    o.location = (0, 0, g["z"])
                    o.rotation_euler = (0, 0, 0.25 * t * (1 if i % 2 else -1))
                    o.scale = (1, 1, 1)
                    wob = 0.0
                    if st > 0:
                        wob = 0.05 * st * math.sin(t * 60 + j)
                        o.location = (wob * math.cos(j), wob * math.sin(j), g["z"] + 0.15 * st * math.sin(t * 47 + j * 2))
                    c = (CYAN if j % 2 else MAGENTA) if g["k"] == 12 else g["col"]
                    if g["k"] == 12 and st > 0 and int(t / 0.2) % 3 == 0:
                        c = MAGENTA if j % 2 else CYAN
                    setc(o, c, 0.8 + 0.5 * near + 1.2 * st)
                for j, (o, a, vel) in enumerate(g["chunks"]):
                    aa = a + t * 0.6
                    o.location = (7.4 * math.cos(aa), 7.4 * math.sin(aa), g["z"] + 0.4 * math.sin(t * 2 + j))
                    o.rotation_euler = (t * 0.8 + j, t * 0.5, 0)
                    o.scale = (1, 1, 1)
                for o, v in g["sparks"]:
                    o.scale = (0, 0, 0)
                sk = g["skin"]
                sk.scale = (1, 1, 0.05 + 0.42 * in_quad(st))
                seta(sk, 0.12 + 0.12 * near + 0.4 * st)
                g["wave"].scale = (0, 0, 0)
                g["flash"].scale = (0, 0, 0)
                g["light"].data.energy = 250 + 900 * near + 2500 * st
            else:
                for o, vel, spin in g["segs"]:
                    p = Vector((0, 0, g["z"])) + vel * tau + Vector((0, 0, -9.0)) * tau * tau * 0.5
                    o.location = p
                    o.rotation_euler = (spin.x * tau, spin.y * tau, spin.z * tau)
                    s = max(0.0, 1 - seg(tau, 1.2, 2.6))
                    o.scale = (s, s, s)
                    c = o.color
                    o.color = (c[0], c[1], c[2], max(0.0, 2.2 * (1 - tau / 1.0)))
                for j, (o, a, vel) in enumerate(g["chunks"]):
                    p0 = Vector((7.4 * math.cos(a + h * 0.6), 7.4 * math.sin(a + h * 0.6), g["z"]))
                    o.location = p0 + vel * tau + Vector((0, 0, -9.0)) * tau * tau * 0.5
                    o.rotation_euler = (h * 0.8 + j + 6 * tau, h * 0.5 + 4 * tau, 0)
                    s = max(0.0, 1 - seg(tau, 1.0, 2.4))
                    o.scale = (s, s, s)
                for o, v in g["sparks"]:
                    if tau < 0.9:
                        p = Vector((0, 0, g["z"])) + v * tau + Vector((0, 0, -14.0)) * tau * tau * 0.5
                        vv = v + Vector((0, 0, -14.0)) * tau
                        o.location = p
                        o.rotation_mode = "QUATERNION"
                        o.rotation_quaternion = vv.to_track_quat("Z", "Y")
                        sc = 1.0 + 0.04 * vv.length
                        o.scale = (1, 1, sc)
                        seta(o, 1.0 - tau / 0.9)
                    else:
                        o.scale = (0, 0, 0)
                sk = g["skin"]
                if tau < 0.22:
                    s = lerp(1.0, 1.35, tau / 0.22)
                    sk.scale = (s, s, 0.47 * (1 - tau / 0.22))
                    seta(sk, 0.5 * (1 - tau / 0.22))
                else:
                    sk.scale = (0, 0, 0)
                if tau < 0.75:
                    k = out_cubic(tau / 0.75)
                    s = lerp(6.0, 30.0, k)
                    g["wave"].scale = (s, s, 1)
                    seta(g["wave"], 1.0 - tau / 0.75)
                else:
                    g["wave"].scale = (0, 0, 0)
                if tau < 0.3:
                    s = lerp(0.8, 3.2, out_cubic(tau / 0.3))
                    g["flash"].scale = (s, s, s * 0.6)
                    # tier 12 tears instead of flashing white
                    seta(g["flash"], (0.35 if g["k"] < 12 else 0.2) * (1 - tau / 0.3))
                else:
                    g["flash"].scale = (0, 0, 0)
                g["light"].data.energy = 5000 * max(0.0, 1 - tau / 0.5) ** 2 + 150 * max(0.0, 1 - tau / 2)
        # ---------------- the core
        cp = self.core_pos(t)
        vel = self.core_vel(t)
        self.core.location = cp
        burst = T["burst"]
        crack = seg(t, T["lock"], burst)
        if t < burst:
            self.core_spin.rotation_euler = (0.25 * math.sin(t * 1.3), 0.2 * math.cos(t * 1.1), t * (2.2 + 4 * crack))
            jit = Vector((noise1(t * 3, 4), noise1(t * 3, 5), noise1(t * 3, 6))) * 0.06 * crack
            self.core_spin.location = jit
            ccol = col_now
            if self.glitch and t >= T["hits"][-1] - T["strain"][-1]:
                ccol = CYAN if int(t / 0.17) % 2 else MAGENTA
            for o, cen, v, w in self.shell:
                gap = 0.06 * crack + 0.02 * crack * math.sin(t * 40 + cen.x * 9)
                o.location = cen + cen.normalized() * gap
                o.rotation_euler = (0, 0, 0)
                o.scale = (1, 1, 1)
                setc(o, ccol if not self.glitch or t < T["hits"][-1] else "#14161C", 1.0 + 1.5 * crack)
                if self.glitch and t >= T["hits"][-1]:
                    setc(o, ccol, 0.4 + 1.0 * crack)
            hs = 0.8 + 0.3 * crack + 0.04 * math.sin(t * 9)
            self.heart.scale = (hs, hs, hs * 1.25)
            setc(self.heart, mixh(ccol, "#FFFFFF", 0.65), 1.0 + 1.6 * crack)
            setc(self.halo, ccol, 0.3 + 0.5 * crack)
            self.halo.scale = (1.9 + 0.6 * crack, 1.9 + 0.6 * crack, 2.1 + 0.6 * crack)
            for i, (o, base) in enumerate(self.cage):
                o.rotation_euler = (base.x + t * (1.5 + i), base.y + t * (1.1 + 0.5 * i), base.z + t * 0.7)
                s = 1.0 + 0.25 * crack
                o.scale = (s, s, s)
                setc(o, mixh(ccol, "#FFFFFF", 0.3), 0.9 + crack)
            for i, o in enumerate(self.beads):
                a = t * 4.0 + 2 * math.pi * i / 12
                o.location = (1.5 * math.cos(a), 1.5 * math.sin(a), 1.4 * math.sin(a * 0.5 + i))
                o.scale = (1, 1, 1)
                setc(o, mixh(ccol, "#FFFFFF", 0.6), 1.0)
            sp = vel.length
            ln = clamp(sp * 0.16, 0.0, 10.0)
            if ln > 0.2:
                d = -vel.normalized()
                self.trail.rotation_mode = "QUATERNION"
                self.trail.rotation_quaternion = d.to_track_quat("Z", "Y")
                self.trail.scale = (1, 1, ln)
                setc(self.trail, ccol, 1.0)
            else:
                self.trail.scale = (0, 0, 0)
            self.core_light.data.color = lin(ccol)[:3]
            self.core_light.data.energy = 1200 + 2500 * crack
            self.core.scale = (1, 1, 1)
        else:
            tau = t - burst
            self.core_spin.rotation_euler = (0, 0, 0)
            self.core_spin.location = (0, 0, 0)
            for o, cen, v, w in self.shell:
                o.location = cen + v * tau + Vector((0, 0, -10.0)) * tau * tau * 0.5
                o.rotation_euler = (w.x * tau, w.y * tau, w.z * tau)
                s = max(0.0, 1 - seg(tau, 0.5, 1.4))
                o.scale = (s, s, s)
                setc(o, col_now if not self.glitch else (CYAN if zlib.crc32(o.name.encode()) % 2 else MAGENTA), 2.5 * max(0, 1 - tau / 0.8))
            k = seg(tau, 0, 0.35)
            hs = lerp(1.0, 5.0, out_cubic(k))
            self.heart.scale = (hs, hs, hs)
            setc(self.heart, mixh(col_now, "#FFFFFF", 0.5), 3.0 * (1 - k))
            if k >= 1:
                self.heart.scale = (0, 0, 0)
            self.halo.scale = (0, 0, 0)
            for o, base in self.cage:
                o.scale = (0, 0, 0)
            for o in self.beads:
                o.scale = (0, 0, 0)
            self.trail.scale = (0, 0, 0)
            self.core_light.data.energy = 20000 * max(0.0, 1 - tau / 0.45) ** 2
        for o, ph, d in self.pixels:
            if T["hits"] and t > T["hits"][-1] - T["strain"][-1] and t < T["land"] + 1.5:
                k = ((t * 0.9 + ph) % 1.0)
                base = cp if t < burst else Vector(T["P"]) + Vector((0, 0, self.mut_h * 0.6))
                o.location = base + d * (0.8 + 0.6 * k) + Vector((0, 0, -3.5 * k * k + 0.6))
                o.scale = (1, 1, 1)
                seta(o, 1.6 * (1 - k))
            else:
                o.scale = (0, 0, 0)
        # ---------------- summit
        P = Vector(T["P"])
        arrive = seg(t, T["arc"][0], T["arc"][1] + 0.4)
        powered = seg(t, T["arc"][0] + 0.2, T["arc"][1])
        for i, o in enumerate(self.plat_rings):
            seta(o, (0.2 + 1.0 * seg(t, T["arc"][0] + 0.1 * i, T["arc"][1] + 0.1 * i)) *
                 (1 + 0.8 * max(0, 1 - (t - T["land"]) / 0.6) * (t > T["land"])))
        for i, o in enumerate(self.plat_lamps):
            seta(o, 1.2 * seg(t, T["arc"][0] + 0.04 * i, T["arc"][0] + 0.04 * i + 0.3))
        for i, o in enumerate(self.beams):
            hgt = 34.0 * out_cubic(seg(t, T["arc"][1] - 0.3 + 0.05 * i, T["arc"][1] + 0.6 + 0.05 * i))
            boost = 1 + 1.2 * max(0.0, 1 - (t - burst) / 0.8) * (t > burst)
            o.scale = (1 + 0.6 * (boost - 1), 1 + 0.6 * (boost - 1), max(hgt, 0.0001))
            seta(o, 0.9 * boost if hgt > 0.01 else 0.0)
        # feeds: thin beams from the rim into the core while the number locks and the core cracks
        for o, a in self.feeds:
            fk = seg(t, T["arc"][1], T["arc"][1] + 0.3) * (1 - seg(t, burst - 0.02, burst + 0.05))
            if fk > 0.01:
                p0 = P + Vector((5.0 * math.cos(a + t * 0.8), 5.0 * math.sin(a + t * 0.8), 0.1))
                d = cp - p0
                o.location = p0
                o.rotation_mode = "QUATERNION"
                o.rotation_quaternion = d.to_track_quat("Z", "Y")
                o.scale = (1 + crack, 1 + crack, d.length * fk)
                seta(o, 0.8 + 1.5 * crack)
            else:
                o.scale = (0, 0, 0)
        # backdrop sunburst behind the platform
        bk = seg(t, burst - 0.1, burst + 0.6)
        self.blade_spin.rotation_euler = (0, 0, 0.12 * t)
        for i, o in enumerate(self.blades):
            seta(o, (0.13 if R == 12 else 0.15 if R in (1, 8, 9) else 0.24) * bk)
        gk = seg(t, burst, burst + 0.5)
        s = 14 * out_cubic(gk)
        self.glow_disc.scale = (s, s, 0.2)
        seta(self.glow_disc, 0.32 * gk * (1 + 1.2 * max(0, 1 - (t - burst) / 0.5)))
        for i, o in enumerate(self.dash):
            dk = out_back(seg(t, T["land"] + 0.05 * i, T["land"] + 0.5 + 0.05 * i), 1.4)
            s = (3.3 + 0.9 * i) * dk
            o.scale = (s, s, s)
            o.rotation_euler = (math.radians(10 + 7 * i), math.radians(-8 + 9 * i), t * (0.6 if i % 2 else -0.45))
            seta(o, 0.6 * min(1.0, dk))
        # ---------------- the mutant
        land = T["land"]
        mr = self.mut_root
        base_rz = math.radians(self.cfg["rz"])
        ms = self.mut_scale
        if t < burst:
            mr.scale = (0, 0, 0)
        else:
            tau = t - burst
            fall = seg(t, burst, land)
            ztop = T["HOV"] - self.mut_h * 0.45
            z = lerp(ztop, 0.0, in_quad(fall))
            pop = out_back(seg(tau, 0, 0.18), 2.2)
            s = ms * lerp(0.25, 1.0, pop)
            sx = sy = sz = s
            if t >= land:
                q = t - land
                sq = math.exp(-q * 7.0) * math.cos(q * 22)
                sz = s * (1 - 0.18 * sq)
                sx = sy = s * (1 + 0.12 * sq)
            mr.scale = (sx, sy, sz)
            spin = (1 - out_cubic(seg(t, burst, land + 0.25))) * math.radians(-540)
            mr.rotation_euler = (0, 0, base_rz + spin)
            mr.location = P + Vector((0, 0, z))
            if self.glitch:
                # the real one jitters in steps while it tears in
                jk = 1 - seg(t, land, land + 0.9)
                if jk > 0:
                    rr = random.Random(int(t / 0.09))
                    mr.location = mr.location + Vector((rr.uniform(-0.3, 0.3), 0, 0)) * jk
                    mr.scale = (sx * (1 + rr.uniform(-0.08, 0.12) * jk), sy, sz * (1 + rr.uniform(-0.06, 0.06) * jk))
        for gi, (g, col) in enumerate(self.ghosts):
            if t < burst:
                g.scale = (0, 0, 0)
                continue
            jk = 1 - seg(t, land - 0.1, land + 1.1)
            right = (cam.rotation_quaternion @ Vector((1, 0, 0)))
            side = -1 if gi == 0 else 1
            rr = random.Random(int(t / 0.08) * 3 + gi)
            kick = 0.35 if rr.random() < 0.06 else 0.0   # now and then a small jump, even at rest
            off = right * side * (0.05 + 0.9 * jk + rr.uniform(0, 0.25) * jk + kick)
            g.location = mr.location + off
            g.rotation_euler = mr.rotation_euler
            g.scale = mr.scale
            for c in g.children:
                seta(c, 0.65 * jk + (0.18 if kick else 0.0))
        # lights for the mutant turn on as it arrives
        lk = seg(t, burst - 0.1, burst + 0.3)
        right = Vector((math.cos(math.radians(-24)), math.sin(math.radians(-24)), 0))
        self.key.location = P + Vector((-6.5, -9.0, 8.5))
        self.key.rotation_mode = "QUATERNION"
        self.key.rotation_quaternion = (P + Vector((0, 0, 2)) - self.key.location).to_track_quat("-Z", "Y")
        self.key.data.energy = 2600 * lk
        for li, x in ((self.rim1, -1), (self.rim2, 1)):
            li.location = P + Vector((x * 6.5, 6.5, 6.5))
            li.rotation_mode = "QUATERNION"
            li.rotation_quaternion = (P + Vector((0, 0, 2)) - li.location).to_track_quat("-Z", "Y")
            li.data.energy = 3500 * lk
        self.fill.location = P + Vector((7, -6, 2.0))
        self.fill.rotation_mode = "QUATERNION"
        self.fill.rotation_quaternion = (P + Vector((0, 0, 2)) - self.fill.location).to_track_quat("-Z", "Y")
        self.fill.data.energy = 900 * lk
        # landing effects
        q = t - land
        if 0 <= q < 0.8:
            k = out_cubic(q / 0.8)
            s = lerp(1.0, 15.0, k)
            self.land_wave.scale = (s, s, 1)
            seta(self.land_wave, 1.2 * (1 - q / 0.8))
        else:
            self.land_wave.scale = (0, 0, 0)
        for o, a, sp in self.land_dust:
            if 0 <= q < 1.3:
                k = out_cubic(q / 1.3)
                r = lerp(1.2, 5.5 * sp, k)
                o.location = (r * math.cos(a), r * math.sin(a), 0.35 + 0.5 * k)
                s = lerp(0.5, 1.5, k) * sp
                o.scale = (s, s, s * 0.6)
                seta(o, 0.5 * (1 - k))
            else:
                o.scale = (0, 0, 0)
        for o, v, w in self.land_bits:
            if 0 <= q < 1.6:
                o.location = v * q * 0.5 + Vector((0, 0, -11.0)) * q * q * 0.5 + Vector((0, 0, 0.3))
                o.rotation_euler = (w.x * q, w.y * q, 0)
                s = 1 - seg(q, 1.0, 1.6)
                o.scale = (s, s, s)
            else:
                o.scale = (0, 0, 0)
        for o, side, v, w, delay, ph in self.confetti:
            qc = t - land - 0.15 - delay
            if qc >= 0:
                p0 = Vector((side * 5.6, -1.0, 0.6))
                drag = 1 - math.exp(-qc * 1.6)
                p = p0 + v * drag / 1.6 + Vector((0, 0, -3.0 * qc))
                p += Vector((math.sin(qc * 3 + ph) * 0.6, math.cos(qc * 2.6 + ph) * 0.4, 0))
                o.location = p
                o.rotation_euler = (w.x * qc, w.y * qc, w.z * qc)
                o.scale = (1, 1, 1)
            else:
                o.scale = (0, 0, 0)
        # ---------------- counter at the top of the screen
        self.update_counter(t, lens)
        self.update_title(t, lens)
        if self.glitch:
            self.update_bars(t, lens)

    def hud_place(self, lens):
        D = 1.0
        hh = D * (18.0 / lens) * (9.0 / 16.0)
        self.hud.location = (0, 0, -D)
        self.hud.scale = (hh, hh, hh)

    def update_counter(self, t, lens):
        T = self.T
        self.hud_place(lens)
        v = counter_value(T, t)
        k = tier_at(T, t)
        col = tier_color(k)
        # the number pops on each gate and on the lock
        pop = 0.0
        for h in T["hits"] + [T["lock"]]:
            if h <= t < h + 0.3:
                pop = max(pop, 1 - (t - h) / 0.3)
        card = seg(t, T["card"] - 0.1, T["card"] + 0.35)
        big = lerp(1.25, 0.82, io_cubic(card))
        y = lerp(0.70, 0.80, io_cubic(card))
        appear = out_back(seg(t, 0.05, 0.4), 1.6)
        s = big * (1 + 0.16 * pop) * appear
        self.ctr.scale = (s, s, s)
        self.ctr.location = (0, y, 0)
        tilt = 0.12 * pop * (1 if int(t * 3) % 2 else -1)
        self.ctr.rotation_euler = (0.1 * math.sin(t * 1.1) * (1 - card), 0.12 * math.sin(t * 0.8) * (1 - card), tilt)
        num = fmt(v)
        if self.glitch and t >= T["hits"][-1] - T["strain"][-1] and t < T["lock"] + 0.15:
            rr = random.Random(int(t / 0.07) * 59 + 3)
            num = "".join(("#%&?$"[rr.randrange(5)] if c.isdigit() and rr.random() < 0.35 else c) for c in num)
        body = "1 in " + num
        if self._last_text.get("num") != body:
            for ob in (self.num, self.num_ink):
                ob.data.body = body
            for i in range(len(body)):
                self.num.data.body_format[i].material_index = 1 if i < 4 else 0
            self._last_text["num"] = body
        setc(self.num, "#FFFFFF", 1.0)
        pre = mixh(col, "#FFFFFF", 0.25) if k < 12 else (CYAN if int(t / 0.25) % 2 else MAGENTA)
        self.num.color = lin(pre)[:3] + (1.0,)
        # the tier word flips over when the tier changes
        flip = None
        for i, h in enumerate(T["hits"]):
            if h <= t < h + 0.3:
                flip = (t - h) / 0.3
        shown_k = k if flip is None or flip >= 0.5 else max(1, k - 1)
        name = tier_name(shown_k)
        if shown_k == 12:
            name = scramble(name, t, 0.22, 5)
        if self._last_text.get("tier") != name:
            for ob in (self.tier, self.tier_ink):
                ob.data.body = name
            for g in self.tier_ghosts:
                g.data.body = name
            self._last_text["tier"] = name
        sy = abs(math.cos(math.pi * flip)) if flip is not None else 1.0
        for ob in (self.tier, self.tier_ink):
            ob.scale = (1, max(0.05, sy), 1)
        setc(self.tier, tier_color(shown_k) if shown_k < 12 else "#FFFFFF", 1.0)
        for gi, g in enumerate(self.tier_ghosts):
            if shown_k == 12:
                jx = 0.012 if int(t / 0.5) % 3 else 0.02
                g.location = (jx * (-1 if gi == 0 else 1), -0.118, 0.004)
                seta(g, 0.8)
            else:
                seta(g, 0.0)
        heat = k / 12
        rimc = col if k < 12 else (CYAN if int(t / 0.25) % 2 else MAGENTA)
        setc(self.rim, rimc, 1.0 + 0.8 * pop + 0.6 * heat)

    def update_title(self, t, lens):
        T = self.T
        t0 = T["card"] + 0.05
        self.title_root.location = (0, 0.535, 0.02)
        n = len(self.letters)
        for i, L in enumerate(self.letters):
            q = (t - t0 - i * 0.055) / 0.16
            if q < 0:
                L.scale = (0, 0, 0)
                continue
            k = out_back(clamp(q), 1.4)
            s = lerp(3.0, 1.0, k)
            settled = math.sin(t * 3 + i * 0.6) * 0.012 * clamp(q - 1)
            L.location = (L["x"], lerp(0.18, 0.0, k) + settled, lerp(0.3, 0.0, k))
            L.rotation_euler = (0.25 * math.sin(t * 1.6 + i) * 0.15, 0.3 * math.sin(t * 1.3 + i * 0.7) * 0.2,
                                lerp(0.45 if i % 2 else -0.45, 0, k))
            L.scale = (s, s, s)
            if self.R == 12:
                ch = self.title_word[i]
                rr = random.Random(int(t / 0.12) * 13 + i)
                locked = t > t0 + 0.12 + n * 0.055 + 0.3
                show = ch
                if not locked or rr.random() < 0.12:
                    show = GLITCH_CHARS[rr.randrange(len(GLITCH_CHARS))] if (not locked and q < 1) or rr.random() < 0.12 else ch
                for c in L.children:
                    if c.data.body != show:
                        c.data.body = show

    def update_bars(self, t, lens):
        T = self.T
        h12 = T["hits"][-1]
        # three slow pulses of torn bars: as the last gate strains, at its hit, and as the mutant tears in
        pulses = [(h12 - 0.8, 0.45), (h12, 0.55), (T["land"], 0.6)]
        live = 0.0
        for p0, d in pulses:
            if p0 <= t < p0 + d:
                live = math.sin(math.pi * (t - p0) / d)
        for i, o in enumerate(self.bars):
            if live <= 0.01:
                o.scale = (0, 0, 0)
                continue
            rr = random.Random(int(t / 0.1) * 7 + i)
            if rr.random() < 0.55:
                o.scale = (0, 0, 0)
                continue
            w = rr.uniform(0.6, 2.4)
            hgt = rr.uniform(0.008, 0.045)
            o.scale = (w, hgt, 1)
            o.location = (rr.uniform(-1.2, 1.2), rr.uniform(-0.85, 0.6), -0.02)
            seta(o, 0.9 * live)


def render_frames(scn, frames, out, prefix="f_", skip=False):
    sc = scn.sc
    os.makedirs(out, exist_ok=True)
    for f in frames:
        path = os.path.join(out, "%s%04d.png" % (prefix, f))
        if skip and os.path.exists(path) and os.path.getsize(path) > 1000:
            continue
        sc.frame_set(f)
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)


def main():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    key = a[0]
    o = dict(res=(960, 540), samples=12, out=os.path.join(HERE, "out", key), still=None, frames=None,
             threads=0, every=1, part=0, mb=True)
    i = 1
    while i < len(a):
        if a[i] == "--res":
            w, h = a[i + 1].split("x")
            o["res"] = (int(w), int(h)); i += 1
        elif a[i] == "--samples":
            o["samples"] = int(a[i + 1]); i += 1
        elif a[i] == "--out":
            o["out"] = a[i + 1]; i += 1
        elif a[i] == "--still":
            o["still"] = a[i + 1].split(","); i += 1
        elif a[i] == "--threads":
            o["threads"] = int(a[i + 1]); i += 1
        elif a[i] == "--every":
            n_, k_ = a[i + 1].split("/")
            o["every"], o["part"] = int(n_), int(k_); i += 1
        elif a[i] == "--nomb":
            o["mb"] = False
        elif a[i] == "--frames":
            s0, s1 = a[i + 1].split(":")
            o["frames"] = (int(s0), int(s1)); i += 1
        i += 1
    scn = Scene(key, o["res"], o["samples"])
    if o["threads"]:
        scn.sc.render.threads_mode = "FIXED"
        scn.sc.render.threads = o["threads"]
    scn.sc.render.use_motion_blur = o["mb"]
    T = scn.T
    os.makedirs(o["out"], exist_ok=True)
    T2 = dict(T)
    T2.update(name=scn.cfg["name"], X_text=fmt(T["X"]), tier_name=tier_name(scn.R), chips=scn.cfg["chips"],
              source=scn.cfg["source"], again=scn.cfg["again"], news=scn.cfg.get("news"), title=scn.title_word,
              frames=int(round(T["end"] * FPS)) + 1, shots=scn.shots)
    with open(os.path.join(o["out"], "timeline.json"), "w") as f:
        json.dump(T2, f, indent=1)
    if o["still"]:
        for tok in o["still"]:
            if tok[0].isalpha():
                k_, _, off = tok.partition("+")
                t = T[k_] + (float(off) if off else 0.0)
            else:
                t = float(tok)
            f = int(round(t * FPS))
            render_frames(scn, [f], o["out"], prefix="still_")
    else:
        n = int(round(T["end"] * FPS)) + 1
        a0, a1 = o["frames"] or (0, n)
        fr = [f for f in range(a0, min(a1, n)) if f % o["every"] == o["part"]]
        render_frames(scn, fr, o["out"], skip=True)
    shutil_rm = __import__("shutil").rmtree
    shutil_rm(M.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
