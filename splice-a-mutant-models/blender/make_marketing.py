"""
Grow a Mutant: Roblox page art, rendered from the game's own models. The look is ominous: a dark lab, toxic
green haze, rim-lit creatures with glowing eyes and a dripping title.

    ../marketing/GameIcon.png              512 x 512   experience icon (with the title)
    ../marketing/GameIcon_1024.png        1024 x 1024  same, high-res
    ../marketing/GameIcon_NoText.png       512 x 512   icon without the title
    ../marketing/Thumbnail_1920x1080.png  1920 x 1080  banner / thumbnail
    ../marketing/Logo.png                 transparent title logo

    python make_marketing.py [--only icon,banner,logo] [--quick]

Needs Pillow (for the backgrounds and compositing). Title fonts (blender/fonts, SIL Open Font License):
Black Ops One for "GROW A", Rubik Wet Paint for "MUTANT".
"""
import math
import os
import random
import shutil
import sys
import tempfile

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from sam import core  # noqa: E402
from sam import models_mutants as mm  # noqa: E402,F401
from sam import models_lab, models_items  # noqa: E402,F401  (register the props)
import showcase  # noqa: E402

from PIL import Image, ImageChops, ImageDraw, ImageFilter  # noqa: E402

OUT = os.environ.get("SAM_MARKETING_OUT") or os.path.normpath(os.path.join(HERE, "..", "marketing"))
FONT_DIR = os.path.join(HERE, "fonts")
FONT_PATH = os.path.join(FONT_DIR, "TitanOne-Regular.ttf")   # label font for render_lab / render_hub
GAME_NAME = "Grow a Mutant"
TMP = tempfile.mkdtemp(prefix="sam_marketing_")


def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    o = dict(only={"icon", "banner", "logo"}, quick=False)
    i = 0
    while i < len(a):
        if a[i] == "--only":
            o["only"] = set(a[i + 1].split(",")); i += 1
        elif a[i] == "--quick":
            o["quick"] = True
        i += 1
    return o


# ==========================================================================
# Scene helpers
# ==========================================================================
SCENE = []   # objects of the current shot


def clear_shot():
    for ob in SCENE:
        if ob.name in bpy.data.objects:
            bpy.data.objects.remove(ob)
    SCENE.clear()


def build(name):
    b = core.Builder(name, COLL)
    core.MODELS[name]["fn"](b)
    objs = b.finalize()
    excl = set(b.meta.get("export_exclude_groups", []))
    for ob in [o for o in objs if o["sam_group"] in excl]:
        bpy.data.objects.remove(ob)
    return [o for o in objs if o.name in bpy.data.objects]


def place(objs, loc, rz=0.0, s=1.0):
    for ob in objs:
        ob.scale = (s, s, s)
        ob.rotation_euler = (0, 0, math.radians(rz))
        ob.location = loc
    SCENE.extend(objs)
    return objs


_AURA_MATS = {}


def aura_material(aura):
    """A copy of the palette material showing the aura's palette (eyes/mouths keep their colours)."""
    if aura in _AURA_MATS:
        return _AURA_MATS[aura]
    base = bpy.data.materials["SAM_Palette"]
    mat = base.copy()
    mat.name = "SAM_Palette_" + aura
    tex = [n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE"][0]
    name = "Rainbow1" if aura == "Rainbow" else aura
    tex.image = bpy.data.images.load(os.path.join(TMP, "Palette_%s.png" % name))
    _AURA_MATS[aura] = mat
    return mat


def mutant(body, traits, aura, loc, rz=0.0, s=1.0):
    objs = build("Kit_" + body)
    vis = showcase.visible_parts(objs, traits, aura)
    for ob in objs:
        if ob not in vis:
            bpy.data.objects.remove(ob)
    if aura != "Normal":
        mat = aura_material(aura)
        for ob in vis:
            if ob["sam_cls"] == "paint" and not ob["sam_group"].startswith(("Aura_", "Element_")):
                ob.data.materials[0] = mat
    return place(vis, loc, rz, s)


def prop(name, loc, rz=0.0, s=1.0):
    return place(build(name), loc, rz, s)


def aim(cam, loc, target, lens=50.0, ortho=None):
    cam.location = Vector(loc)
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if ortho:
        cam.data.type = "ORTHO"
        cam.data.ortho_scale = ortho
    else:
        cam.data.type = "PERSP"
        cam.data.lens = lens
    cam.data.clip_end = 500


def render(path, w, h, samples, shadow=True):
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.cycles.samples = samples
    shown = set(o.name for o in SCENE)
    for o in sc.objects:
        if o.get("sam_rig"):
            continue
        o.hide_render = o.name not in shown
    g = RIG["ground"]
    g.hide_render = not shadow
    g.location = (0, 0, 0)
    g.scale = (200, 200, 1)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return Image.open(path).convert("RGBA")


# ==========================================================================
# 3D title: heavy letters, grimy gradient, toxic glow on MUTANT (outline added in 2D)
# ==========================================================================
def gradient_material(name, top, bottom, rough=0.3, span=(0.0, 1.0)):
    """span: local Y (glyph units, baseline 0) where the bottom colour ends and the top colour starts."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    lin = lambda c: tuple(core.srgb_to_linear(x) for x in core.hex_rgb(c)) + (1.0,)  # noqa: E731
    ramp.color_ramp.elements[0].color = lin(bottom)
    ramp.color_ramp.elements[1].color = lin(top)
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[1].position = 1.0
    # Object Y runs up the glyph (Z is the extrude depth once the text stands up)
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = span
    nt.links.new(sep.outputs["Y"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    for k, v in (("Coat Weight", 0.08), ("Coat Roughness", 0.3)):
        if k in bsdf.inputs:
            bsdf.inputs[k].default_value = v
    return mat


def grime_material(name, top, bottom, glow=0.0, rough=0.4, span=(0.0, 1.0)):
    """gradient_material with dark grime specks multiplied in, and optionally glowing in its own colour."""
    mat = gradient_material(name, top, bottom, rough, span)
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    grad = bsdf.inputs["Base Color"].links[0].from_socket
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 16.0
    noise.inputs["Detail"].default_value = 8.0
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    mask = nt.nodes.new("ShaderNodeValToRGB")
    mask.color_ramp.elements[0].position = 0.56   # mostly clean...
    mask.color_ramp.elements[0].color = (1.0, 1.0, 1.0, 1.0)
    mask.color_ramp.elements[1].position = 0.7    # ...with dark contaminated specks
    mask.color_ramp.elements[1].color = (0.35, 0.35, 0.35, 1.0)
    nt.links.new(noise.outputs["Fac"], mask.inputs["Fac"])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 1.0
    sock_a = [x for x in mix.inputs if x.name == "A" and x.type == "RGBA"][0]
    sock_b = [x for x in mix.inputs if x.name == "B" and x.type == "RGBA"][0]
    out = [x for x in mix.outputs if x.type == "RGBA"][0]
    nt.links.new(grad, sock_a)
    nt.links.new(mask.outputs["Color"], sock_b)
    nt.links.new(out, bsdf.inputs["Base Color"])
    if glow > 0:
        nt.links.new(out, bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = glow
    return mat


def flat_material(name, color, rough=0.45):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    b = mat.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = tuple(core.srgb_to_linear(x) for x in core.hex_rgb(color)) + (1.0,)
    b.inputs["Roughness"].default_value = rough
    return mat


_FONTS = {}


def font(name):
    if name not in _FONTS:
        path = os.path.join(FONT_DIR, name)
        _FONTS[name] = bpy.data.fonts.load(path) if os.path.exists(path) else core._default_font()
    return _FONTS[name]


def _glyph_mesh(ch, size, depth, fnt):
    """One glyph as a mesh, standing on the baseline and centred on its own ink (not its advance width).
    Tiny loose islands (the paint font's splatter specks) are removed. Returns (mesh, width, top)."""
    import bmesh
    cu = bpy.data.curves.new("g_" + ch, "FONT")
    cu.body = ch
    cu.font = font(fnt)
    cu.size = size
    cu.extrude = depth / 2
    # no bevel on the paint-drip font: its tiny splat points get stretched into long needles
    cu.bevel_depth = 0.0 if "WetPaint" in fnt else size * 0.010
    cu.bevel_resolution = 2
    cu.resolution_u = 6
    cu.align_y = "BOTTOM_BASELINE"
    ob = bpy.data.objects.new("g_" + ch, cu)
    COLL.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cu)
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    parent = list(range(len(bm.verts)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for e in bm.edges:
        parent[find(e.verts[0].index)] = find(e.verts[1].index)
    groups = {}
    for v in bm.verts:
        groups.setdefault(find(v.index), []).append(v)
    kill = []
    for g in groups.values():
        xs, ys = [v.co.x for v in g], [v.co.y for v in g]
        if max(max(xs) - min(xs), max(ys) - min(ys)) < size * 0.12:
            kill += g
    if kill:
        bmesh.ops.delete(bm, geom=kill, context="VERTS")
    xs = [v.co.x for v in bm.verts]
    cx = (min(xs) + max(xs)) / 2
    for v in bm.verts:
        v.co.x -= cx
    width = max(xs) - min(xs)
    top = max(v.co.y for v in bm.verts)
    bm.to_mesh(me)
    bm.free()
    return me, width, top


def _letter(me, mat, loc, tilt):
    me.materials.append(mat)
    ob = bpy.data.objects.new("T_" + me.name, me)
    COLL.objects.link(ob)
    ob.rotation_euler = (math.radians(90), math.radians(tilt), 0)
    ob.location = loc
    SCENE.append(ob)
    return ob


def title(lines, center_z=0.0, seed=7, line_gap=0.1, max_tilt=2.5):
    """lines = [(text, size, top_color, bottom_color, font_file, glow)]
    Builds the logo around x = 0 facing -Y, one line under the other (baselines), letters spaced by their ink.
    The thick dark outline is added in 2D afterwards (logo_glow)."""
    rnd = random.Random(seed)
    z = center_z
    prev_size = 0.0
    for li, (text, size, top, bottom, fnt, glow) in enumerate(lines):
        depth = size * 0.24
        glyphs = [(_glyph_mesh(ch, size, depth, fnt) if ch != " " else (None, size * 0.22, 0.0)) for ch in text]
        widths = [g[1] for g in glyphs]
        cap = max(g[2] for g in glyphs)
        # dark at the drip tips (about 0.3 cap below the baseline), full colour from 70 % of the cap up
        mat = grime_material("Title_%d" % li, top, bottom, glow, span=(-0.3 * cap, 0.7 * cap))
        if li:
            z -= cap + line_gap * size + prev_size * 0.08   # room for the line above's drips
        prev_size = size
        gap = size * 0.06
        total = sum(widths) + gap * (len(text) - 1)
        x = -total / 2
        k = 0
        for (me, w, _), ch in zip(glyphs, text):
            if me is not None:
                tilt = rnd.uniform(-max_tilt, max_tilt)
                stag = depth * 1.2 * (k % 2)
                _letter(me, mat, (x + w / 2, -stag, z), tilt)
                k += 1
            x += w + gap


TITLE_LINES = [  # text, size, top colour, bottom colour, font, glow
    ("GROW A", 0.78, "#D8DBCF", "#3B4237", "BlackOpsOne-Regular.ttf", 0.0),
    ("MUTANT", 1.55, "#B2F531", "#0B3306", "RubikWetPaint-Regular.ttf", 0.5),
]


# ==========================================================================
# 2D: glow, shadows, the dark lab backdrop, compositing
# ==========================================================================
def hexc(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def glow_outline(layer, radius, color, alpha_cut=200, blur=None):
    """Soft halo behind the solid parts of a transparent render (shadows excluded)."""
    a = layer.getchannel("A").point(lambda v: 255 if v >= alpha_cut else 0)
    a = a.filter(ImageFilter.MaxFilter(radius * 2 + 1)).filter(ImageFilter.GaussianBlur(blur or radius * 0.6))
    halo = Image.new("RGBA", layer.size, hexc(color, 0))
    halo.putalpha(a)
    return halo


def drop_shadow(layer, offset, blur, alpha=110, color="#2A1450"):
    a = layer.getchannel("A").point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", layer.size, hexc(color, 0))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(blur)))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(sh, offset)
    return out


def fit(img, box_w, box_h):
    bb = img.getbbox()
    img = img.crop(bb)
    s = min(box_w / img.width, box_h / img.height)
    return img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS)


def toxic_bg(w, h, cx, cy, seed=5):
    """Dark lab backdrop: near-black, a low sickly-green haze behind the subject, faint rays, fog, spores."""
    rnd = random.Random(seed)
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    top, bot = hexc("#030405"), hexc("#07110A")
    for y in range(h):
        t = y / max(1, h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))
    R = max(w, h)
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for rx, ry, col in ((0.5, 0.2, (12, 40, 12, 170)), (0.32, 0.12, (26, 80, 20, 140)), (0.16, 0.06, (60, 150, 36, 90))):
        gd.ellipse([cx - R * rx, cy - R * ry, cx + R * rx, cy + R * ry], fill=col)
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(R * 0.06)))
    rays = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rays)
    for i in range(9):
        a0 = rnd.uniform(-math.pi * 0.85, -math.pi * 0.15)
        a1 = a0 + rnd.uniform(0.02, 0.05)
        rd.polygon([(cx, cy), (cx + math.cos(a0) * R * 1.4, cy + math.sin(a0) * R * 1.4),
                    (cx + math.cos(a1) * R * 1.4, cy + math.sin(a1) * R * 1.4)], fill=(110, 255, 80, rnd.randint(5, 10)))
    im.alpha_composite(rays.filter(ImageFilter.GaussianBlur(R * 0.008)))
    fog(im, 0.62, seed, color=(34, 60, 38), alpha=90)
    spores(im, int(45 * w / 1920 + 14), seed + 1)
    vignette(im, 0.85)
    return im


def fog(im, from_y, seed, color=(70, 120, 70), alpha=110):
    """Rolling low fog from from_y (fraction of the height) to the bottom."""
    w, h = im.size
    rnd = random.Random(seed)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for _ in range(60):
        x = rnd.uniform(-0.1, 1.1) * w
        y = rnd.uniform(from_y, 1.05) * h
        rx, ry = rnd.uniform(0.08, 0.22) * w, rnd.uniform(0.03, 0.08) * h
        d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=color + (rnd.randint(18, 40),))
    layer = layer.filter(ImageFilter.GaussianBlur(h * 0.03))
    a = layer.getchannel("A").point(lambda v: min(255, v * alpha // 60))
    layer.putalpha(a)
    im.alpha_composite(layer)
    return im


def spores(im, n, seed, colors=("#9BFF5A", "#6CFFC8", "#D4FF7A")):
    """Floating glowing spores: small sharp dots and a few big blurred bokeh."""
    w, h = im.size
    rnd = random.Random(seed)
    sharp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    soft = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ds, db = ImageDraw.Draw(sharp), ImageDraw.Draw(soft)
    for i in range(n):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h) ** 1.0
        c = hexc(rnd.choice(colors))
        if i % 6 == 0:
            r = rnd.uniform(0.01, 0.025) * h
            db.ellipse([x - r, y - r, x + r, y + r], fill=c[:3] + (rnd.randint(18, 40),))
        else:
            r = rnd.uniform(0.0015, 0.004) * h
            ds.ellipse([x - r, y - r, x + r, y + r], fill=c[:3] + (rnd.randint(90, 190),))
    im.alpha_composite(soft.filter(ImageFilter.GaussianBlur(h * 0.006)))
    halo = sharp.filter(ImageFilter.GaussianBlur(h * 0.004))
    im.alpha_composite(halo)
    im.alpha_composite(halo)
    im.alpha_composite(sharp)
    return im


def vignette(im, strength):
    w, h = im.size
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    steps = 40
    for i in range(steps):
        t = i / steps
        d.ellipse([-w * 0.25 + w * 0.2 * t, -h * 0.35 + h * 0.25 * t, w * 1.25 - w * 0.2 * t, h * 1.35 - h * 0.25 * t],
                  fill=int(255 * t))
    m = m.filter(ImageFilter.GaussianBlur(min(w, h) * 0.08)).point(lambda v: int((255 - v) * strength))
    dark = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dark.putalpha(m)
    im.alpha_composite(dark)
    return im


def logo_glow(logo, radius, color="#7CFF3A", alpha=150, stroke=None, stroke_color="#050407"):
    """The logo with a thick near-black outline and a soft toxic glow, on a bigger transparent canvas."""
    stroke = stroke if stroke is not None else max(3, logo.width // 110)
    pad = radius * 3 + stroke * 2
    big = Image.new("RGBA", (logo.width + pad * 2, logo.height + pad * 2), (0, 0, 0, 0))
    big.alpha_composite(logo, (pad, pad))
    solid = big.getchannel("A").point(lambda v: 255 if v > 110 else 0)
    # dilate by about `stroke` px: blur, then keep everything the blur reached
    grown = solid.filter(ImageFilter.GaussianBlur(stroke * 0.75)).point(lambda v: 255 if v > 14 else 0)
    grown = grown.filter(ImageFilter.GaussianBlur(1.2))
    outline = Image.new("RGBA", big.size, hexc(stroke_color, 0))
    outline.putalpha(grown)
    halo = Image.new("RGBA", big.size, hexc(color, 0))
    halo.putalpha(grown.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: v * alpha // 255))
    out = Image.new("RGBA", big.size, (0, 0, 0, 0))
    out.alpha_composite(halo)
    out.alpha_composite(outline)
    out.alpha_composite(big)
    return out.crop(out.getbbox())


# ==========================================================================
# Lights: low key, strong coloured rims, dim world
# ==========================================================================
_LIGHTS = []


def ominous_lights(on=True):
    """Swap the friendly product lighting for a dark, rim-lit one (and back)."""
    sc = bpy.context.scene
    bg = sc.world.node_tree.nodes.get("Background") if sc.world and sc.world.node_tree else None
    if not on:
        for ob in _LIGHTS:
            bpy.data.objects.remove(ob)
        _LIGHTS.clear()
        RIG["sun"].data.energy, RIG["fill"].data.energy = 3.2, 0.9
        if bg:
            bg.inputs[1].default_value = 0.85
        return
    RIG["sun"].data.energy, RIG["fill"].data.energy = 0.22, 0.04
    if bg:
        bg.inputs[0].default_value = (0.45, 0.62, 0.5, 1.0)
        bg.inputs[1].default_value = 0.05
    for name, loc, color, energy, size in (
        ("RimGreen", (-14, 16, 9), "#7CFF3A", 14000, 7),
        ("RimPurple", (15, 15, 10), "#9A4DFF", 12000, 7),
        ("KeyLow", (6, -22, 1.2), "#B9CCE6", 1000, 9),     # low and from the side: faces lit from below
        ("Under", (0, -7, -2.5), "#4DFF6A", 2600, 10),     # toxic glow from the floor
        ("TopRed", (0, 6, 22), "#FF2E4D", 2500, 6),        # a thin red edge on heads and horns
    ):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy = energy
        ld.size = size
        ld.color = tuple(core.srgb_to_linear(x) for x in core.hex_rgb(color))
        ob = bpy.data.objects.new(name, ld)
        sc.collection.objects.link(ob)
        ob.location = loc
        ob.rotation_euler = (Vector((0, 2, 3)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        ob["sam_rig"] = True
        _LIGHTS.append(ob)


def darken(objs, color="#0B0D10"):
    """Silhouette pass: every painted part goes near-black; neon (eyes, runes) keeps glowing."""
    mat = bpy.data.materials.get("SAM_Silhouette") or flat_material("SAM_Silhouette", color, rough=0.9)
    mat.name = "SAM_Silhouette"
    for ob in objs:
        if ob.get("sam_cls") in ("paint", "glass") and ob.type == "MESH":
            for i in range(len(ob.data.materials)):
                ob.data.materials[i] = mat


# ==========================================================================
# Shots
# ==========================================================================
def render_logo(px_w, samples):
    """Transparent title logo, rendered front-on."""
    clear_shot()
    title(TITLE_LINES)
    bpy.context.view_layer.update()
    mn, mx = core.bbox(SCENE)
    c = (mn + mx) / 2
    w, h = (mx.x - mn.x) * 1.06, (mx.z - mn.z) * 1.06
    aim(RIG["cam"], (c.x, -40, c.z), (c.x, 0, c.z), ortho=max(w, h))
    px_h = int(px_w * h / w) if w >= h else px_w
    img = render(os.path.join(TMP, "logo.png"), px_w, px_h, samples, shadow=False)
    clear_shot()
    return img.crop(img.getbbox())


ICON_CAST = [  # body, traits, aura, loc, rz, scale
    ("Demon", [], "Normal", (0, 0.6, 0), 4, 1.25),
    ("Reaper", [], "Normal", (-3.5, 2.4, 0), 24, 1.0),
    ("Dragon", [], "Normal", (3.6, 2.4, 0), -26, 0.95),
]
BANNER_CAST = [
    ("Spider", [], "Normal", (-12.0, 2.2, 0), 28, 1.0),
    ("Golem", [], "Normal", (-8.2, -0.6, 0), 22, 1.0),
    ("Dragon", [], "Normal", (-4.4, -2.0, 0), 12, 1.05),
    ("Demon", [], "Normal", (0.0, -2.8, 0), 0, 1.3),
    ("Bat", [], "Normal", (4.7, -2.0, 0), -12, 1.1),
    ("Kraken", [], "Normal", (8.4, -0.6, 0), -22, 1.0),
    ("Hydra", [], "Normal", (12.2, 2.2, 0), -28, 1.05),
]
# a giant hooded Reaper behind the title: hood cropped by the frame, glowing eyes just above the logo
BANNER_GIANT = ("Reaper", (0, 46, 2.9), 0, 6.5)
BANNER_CAM = ((0, -34, 3.2), (0, 0.5, 5.6), 42)


def render_cast(cast, path, w, h, samples, cam):
    clear_shot()
    for body, traits, aura, loc, rz, sc in cast:
        mutant(body, traits, aura, loc, rz, sc)
    aim(RIG["cam"], cam[0], cam[1], lens=cam[2])
    img = render(path, w, h, samples)
    clear_shot()
    return img


def render_giant(w, h, samples, cam):
    clear_shot()
    body, loc, rz, sc = BANNER_GIANT
    darken(mutant(body, [], "Normal", loc, rz, sc))
    aim(RIG["cam"], cam[0], cam[1], lens=cam[2])
    img = render(os.path.join(TMP, "giant.png"), w, h, samples, shadow=False)
    clear_shot()
    return img


def compose_icon(scene, logo, size, with_text):
    W = scene.width
    bg = toxic_bg(W, W, W * 0.5, W * 0.62, seed=3)
    bg.alpha_composite(drop_shadow(scene, (0, 0), max(3, W // 60), 150, "#000000"))
    bg.alpha_composite(scene)
    if with_text:
        fog(bg, 0.72, 9, alpha=90)
        lg = fit(logo_glow(logo, max(4, W // 60)), W * 0.94, W * 0.4)
        x, y = (W - lg.width) // 2, int(W * 0.985) - lg.height
        layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        layer.alpha_composite(lg, (x, y))
        bg.alpha_composite(drop_shadow(layer, (0, W // 90), W // 70, 170, "#000000"))
        bg.alpha_composite(layer)
    vignette(bg, 0.5)
    return bg.convert("RGB").resize((size, size), Image.LANCZOS)


def compose_banner(scene, giant, logo):
    W, H = scene.size
    bg = toxic_bg(W, H, W * 0.5, H * 0.7, seed=11)
    if giant is not None:
        # a sick backlight behind the giant so its silhouette reads against the dark
        haze = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(haze).ellipse([W * 0.28, -H * 0.3, W * 0.72, H * 0.5], fill=(38, 92, 34, 120))
        bg.alpha_composite(haze.filter(ImageFilter.GaussianBlur(W * 0.05)))
        g = giant.copy()
        fade = Image.new("L", (W, H), 0)   # solid above 35 % of the height, gone by 70 %
        fd = ImageDraw.Draw(fade)
        for y in range(H):
            fd.line([(0, y), (W, y)], fill=int(235 * max(0.0, min(1.0, (0.7 - y / H) / 0.35))))
        g.putalpha(ImageChops.multiply(g.getchannel("A"), fade))
        bg.alpha_composite(g)
        # the eyes (its only bright parts) bloom
        hot = giant.convert("L").point(lambda v: 255 if v > 110 else 0)
        hot = ImageChops.multiply(hot, giant.getchannel("A"))
        bloom = Image.new("RGBA", (W, H), hexc("#7FF6FF", 0))
        bloom.putalpha(hot.filter(ImageFilter.GaussianBlur(max(3, W // 160))).point(lambda v: min(255, v * 3)))
        bg.alpha_composite(bloom)
        fog(bg, 0.3, 4, color=(26, 46, 30), alpha=95)
    bg.alpha_composite(drop_shadow(scene, (0, 0), max(4, W // 160), 150, "#000000"))
    bg.alpha_composite(scene)
    fog(bg, 0.82, 12, alpha=70)
    lg = fit(logo_glow(logo, max(6, H // 70)), W * 0.5, H * 0.31)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(lg, ((W - lg.width) // 2, int(H * 0.12)))
    bg.alpha_composite(drop_shadow(layer, (0, H // 90), H // 80, 170, "#000000"))
    bg.alpha_composite(layer)
    vignette(bg, 0.45)
    return bg.convert("RGB")


def main():
    global COLL, RIG
    o = args()
    q = o["quick"]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    RIG = core._RIG
    bpy.context.scene.render.film_transparent = True
    COLL = core.ensure_collection("Marketing")
    os.makedirs(OUT, exist_ok=True)

    logo_raw = render_logo(1000 if q else 2400, 16 if q else 64)
    logo = logo_glow(logo_raw, 10 if q else 24)
    if "logo" in o["only"]:
        logo.save(os.path.join(OUT, "Logo.png"), optimize=True)
        print("wrote Logo.png", logo.size)
    ominous_lights(True)
    if "icon" in o["only"]:
        px = 512 if q else 1024
        cam_text = ((0.0, -15.5, 2.6), (0, 1.0, 2.9), 42)
        cam_plain = ((0.0, -13.0, 2.6), (0, 1.0, 3.3), 42)
        s_text = render_cast(ICON_CAST, os.path.join(TMP, "icon_text.png"), px, px, 16 if q else 96, cam_text)
        s_plain = render_cast(ICON_CAST, os.path.join(TMP, "icon_plain.png"), px, px, 16 if q else 96, cam_plain)
        compose_icon(s_text, logo_raw, 1024, True).save(os.path.join(OUT, "GameIcon_1024.png"), optimize=True)
        compose_icon(s_text, logo_raw, 512, True).save(os.path.join(OUT, "GameIcon.png"), optimize=True)
        compose_icon(s_plain, logo_raw, 512, False).save(os.path.join(OUT, "GameIcon_NoText.png"), optimize=True)
        print("wrote GameIcon*.png")
    if "banner" in o["only"]:
        w, h = (960, 540) if q else (1920, 1080)
        scene = render_cast(BANNER_CAST, os.path.join(TMP, "banner.png"), w, h, 16 if q else 64, BANNER_CAM)
        giant = render_giant(w, h, 16 if q else 48, BANNER_CAM)
        compose_banner(scene, giant, logo_raw).resize((1920, 1080), Image.LANCZOS).save(
            os.path.join(OUT, "Thumbnail_1920x1080.png"), optimize=True)
        print("wrote Thumbnail_1920x1080.png")
    shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
