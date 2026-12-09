"""
Roblox page art, rendered from the game's own models:

    ../marketing/GameIcon.png              512 x 512   experience icon (with the title)
    ../marketing/GameIcon_1024.png        1024 x 1024  same, high-res
    ../marketing/GameIcon_NoText.png       512 x 512   icon without the title
    ../marketing/Thumbnail_1920x1080.png  1920 x 1080  banner / thumbnail
    ../marketing/Logo.png                 transparent title logo

    python make_marketing.py [--only icon,banner,logo] [--quick]

Needs Pillow (for the backgrounds and compositing). The title font is Titan One
(blender/fonts, SIL Open Font License).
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

from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

OUT = os.path.normpath(os.path.join(HERE, "..", "marketing"))
FONT_PATH = os.path.join(HERE, "fonts", "TitanOne-Regular.ttf")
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
# 3D title: chunky letters, each slightly tilted, thick dark outline, slime drips
# ==========================================================================
def gradient_material(name, top, bottom, rough=0.3):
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
    ramp.color_ramp.elements[0].position = 0.15
    ramp.color_ramp.elements[1].position = 0.85
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    for k, v in (("Coat Weight", 0.35), ("Coat Roughness", 0.15)):
        if k in bsdf.inputs:
            bsdf.inputs[k].default_value = v
    return mat


def flat_material(name, color, rough=0.45):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    b = mat.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = tuple(core.srgb_to_linear(x) for x in core.hex_rgb(color)) + (1.0,)
    b.inputs["Roughness"].default_value = rough
    return mat


_FONT = []


def font():
    if not _FONT:
        _FONT.append(bpy.data.fonts.load(FONT_PATH) if os.path.exists(FONT_PATH) else core._default_font())
    return _FONT[0]


def _letter(ch, size, depth, offset, mat, loc, tilt):
    cu = bpy.data.curves.new("T_" + ch, "FONT")
    cu.body = ch
    cu.font = font()
    cu.size = size
    cu.extrude = depth / 2
    cu.bevel_depth = size * 0.025
    cu.bevel_resolution = 3
    cu.offset = offset
    cu.resolution_u = 6
    cu.align_x = "CENTER"
    cu.align_y = "BOTTOM_BASELINE"
    ob = bpy.data.objects.new("T_" + ch, cu)
    COLL.objects.link(ob)
    ob.data.materials.append(mat)
    ob.rotation_euler = (math.radians(90), math.radians(tilt), 0)
    ob.location = loc
    SCENE.append(ob)
    return ob


def _glyph_size(ch, size):
    """(width, height) of one glyph (front layer, no outline) in Blender units."""
    cu = bpy.data.curves.new("w", "FONT")
    cu.body = ch
    cu.font = font()
    cu.size = size
    ob = bpy.data.objects.new("w", cu)
    COLL.objects.link(ob)
    bpy.context.view_layer.update()
    w, h = ob.dimensions.x, ob.dimensions.y
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cu)
    return w, h


def _drip(x, z, r, length, mat, mat_out, out_r, y_out):
    """A fat rounded slime drip hanging down from (x, z), with its outline behind."""
    for rad, m, y in ((r, mat, 0.0), (r + out_r, mat_out, y_out)):
        parts = []
        # tapered body: three overlapping blobs getting narrower, then a round drop
        for f, rr in ((0.0, 1.3), (0.4, 1.05), (0.75, 0.9)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1,
                                                 location=(x, y, z - length * f))
            a = bpy.context.active_object
            a.scale = (rad * rr, rad * 0.8, rad * rr * 1.25)
            parts.append(a)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=rad * 1.18,
                                             location=(x, y, z - length))
        parts.append(bpy.context.active_object)
        for o in parts:
            for poly in o.data.polygons:
                poly.use_smooth = True
            o.data.materials.append(m)
            for c in o.users_collection:
                c.objects.unlink(o)
            COLL.objects.link(o)
            SCENE.append(o)


def title(lines, center_z=0.0, seed=7, line_gap=0.16, outline="#3A1B6E"):
    """lines = [(text, size, top_color, bottom_color, drips{letter_index: (dx, length)})]
    Builds the logo around x = 0 facing -Y; returns its height."""
    rnd = random.Random(seed)
    out_mat = flat_material("Title_Outline", outline, rough=0.6)
    z = center_z
    for li, (text, size, top, bottom, drips) in enumerate(lines):
        mat = gradient_material("Title_%d" % li, top, bottom)
        dims = [(_glyph_size(ch, size) if ch != " " else (size * 0.28, 0)) for ch in text]
        widths = [d[0] for d in dims]
        cap = max(d[1] for d in dims)
        if li:
            z -= cap + line_gap * size
        gap = size * 0.035
        total = sum(widths) + gap * (len(text) - 1)
        x = -total / 2
        k = 0
        for i, ch in enumerate(text):
            w = widths[i]
            if ch != " ":
                cx = x + w / 2
                tilt = rnd.uniform(-7, 7)
                bob = rnd.uniform(-0.05, 0.05) * size
                depth = size * 0.22
                # neighbours are staggered in depth so tilted letters overlap instead of cutting into
                # each other; the outline layer sits behind every front letter
                stag = depth * 1.2 * (k % 2)
                _letter(ch, size, depth, 0.0, mat, (cx, -stag, z + bob), tilt)
                _letter(ch, size, depth, size * 0.085, out_mat,
                        (cx + size * 0.02, depth * 1.6 + stag, z + bob - size * 0.03), tilt)
                if k in drips:
                    dx, ln = drips[k]
                    _drip(cx + dx * w, z + bob + size * 0.1, size * 0.15, ln * size, mat, out_mat,
                          size * 0.085, depth * 1.6)
                k += 1
            x += w + gap


TITLE_LINES = [
    ("SPLICE A", 1.0, "#FFF27A", "#FFB21E", {}),
    ("MUTANT", 1.35, "#C8FF6A", "#39C43C", {}),  # drips: {letter_index: (x offset, length)}
]


# ==========================================================================
# 2D: sunburst backgrounds, sparkles, glow, compositing
# ==========================================================================
def hexc(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def sunburst(w, h, cx, cy, c_out, c_in, ray_a, ray_b, rays=22, spin=0.0):
    im = Image.new("RGBA", (w, h), hexc(c_out))
    # radial gradient
    R = math.hypot(max(cx, w - cx), max(cy, h - cy))
    grad = Image.new("L", (256, 1))
    grad.putdata([int(255 * (1 - (i / 255.0)) ** 1.4) for i in range(256)])
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    steps = 120
    for i in range(steps, 0, -1):
        r = R * i / steps
        v = int(255 * (1 - i / steps) ** 0.9)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=v)
    im = Image.composite(Image.new("RGBA", (w, h), hexc(c_in)), im, mask)
    # rays
    rl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(rl)
    for i in range(rays):
        a0 = 2 * math.pi * i / rays + spin
        a1 = a0 + math.pi / rays
        col = hexc(ray_a, 70) if i % 2 == 0 else hexc(ray_b, 45)
        d.polygon([(cx, cy), (cx + math.cos(a0) * R * 1.5, cy + math.sin(a0) * R * 1.5),
                   (cx + math.cos(a1) * R * 1.5, cy + math.sin(a1) * R * 1.5)], fill=col)
    rl = rl.filter(ImageFilter.GaussianBlur(max(1, w // 400)))
    im.alpha_composite(rl)
    return im


def sparkles(im, n, seed, area=None, size=(10, 28), color="#FFFFFF"):
    rnd = random.Random(seed)
    w, h = im.size
    x0, y0, x1, y1 = area or (0, 0, w, h)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        s = rnd.uniform(*size)
        a = rnd.randint(150, 235)
        pts = []
        for k in range(8):
            ang = math.pi / 4 * k
            r = s if k % 2 == 0 else s * 0.28
            pts.append((x + math.cos(ang) * r, y + math.sin(ang) * r))
        d.polygon(pts, fill=hexc(color, a))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(0.6)))
    return im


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


def render_icon_scene(px, samples, framing):
    clear_shot()
    prop("Item_DNAHelix", (0, 3.2, 0), 0, 1.75)
    mutant("Dragon", ["Crown"], "Gold", (-3.0, 1.4, 0), 28, 1.0)
    mutant("Unicorn", ["Wings"], "Normal", (3.1, 1.6, 0), -32, 1.0)
    mutant("Blob", ["Horns", "Wings", "Glow"], "Normal", (0, -0.9, 0), 6, 1.2)
    if framing == "text":
        aim(RIG["cam"], (0.2, -18.5, 5.6), (0, 0.6, 0.75), lens=50)
    else:
        aim(RIG["cam"], (0.2, -15.0, 5.0), (0, 0.6, 2.35), lens=50)
    img = render(os.path.join(TMP, "icon_%s.png" % framing), px, px, samples)
    clear_shot()
    return img


def render_banner_scene(w, h, samples):
    clear_shot()
    prop("Lab_Splicer", (0, 7.5, 0), 0, 0.82 / 0.75)   # the model is built at LAB_SCALE 0.75; same look as before
    mutant("Dragon", ["Crown"], "Gold", (-4.26, 7.5, 1.56), 15, 0.62)
    mutant("Unicorn", [], "Normal", (4.26, 7.5, 1.56), -15, 0.62)
    lineup = [  # body, traits, aura, x, y, rz, scale
        ("Angel", ["Cloud"], "Normal", -11.0, 0.6, 26, 1.05),
        ("Kitsune", ["Glow"], "Cosmic", -7.5, -1.6, 20, 1.0),
        ("Axolotl", ["Horns"], "Rainbow", -3.9, -2.6, 14, 1.0),
        ("Blob", ["Crown", "Wings"], "Normal", 0.0, -3.4, 0, 1.15),
        ("Frog", ["ExtraEyes"], "Toxic", 4.1, -2.6, -14, 1.0),
        ("Phoenix", ["Halo"], "Normal", 7.6, -1.2, -22, 1.0),
        ("Demon", ["Flame", "DragonWings"], "Normal", 10.2, 2.6, -26, 1.05),
    ]
    for body, traits, aura, x, y, rz, s in lineup:
        mutant(body, traits, aura, (x, y, 0), rz, s)
    aim(RIG["cam"], (0, -36, 11.5), (0, 0.5, 4.2), lens=50)
    img = render(os.path.join(TMP, "banner.png"), w, h, samples)
    clear_shot()
    return img


def compose_icon(scene, logo, size, with_text):
    W = scene.width
    bg = sunburst(W, W, W * 0.5, W * 0.42, "#7B4FE0", "#E2C9FF", "#FFFFFF", "#F2E6FF", rays=18, spin=0.08)
    sparkles(bg, 14, 3, (W * 0.05, W * 0.04, W * 0.95, W * 0.55), (W * 0.012, W * 0.03))
    bg.alpha_composite(glow_outline(scene, max(2, W // 110), "#FFFFFF"))
    bg.alpha_composite(scene)
    if with_text:
        lg = fit(logo, W * 0.9, W * 0.36)
        x, y = (W - lg.width) // 2, int(W * 0.955) - lg.height
        layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        layer.alpha_composite(lg, (x, y))
        bg.alpha_composite(drop_shadow(layer, (0, W // 90), W // 70, 130))
        bg.alpha_composite(layer)
    return bg.convert("RGB").resize((size, size), Image.LANCZOS)


def compose_banner(scene, logo):
    W, H = scene.size
    bg = sunburst(W, H, W * 0.5, H * 0.46, "#3FA9F5", "#E8F8FF", "#FFFFFF", "#DFF4FF", rays=26, spin=0.05)
    sparkles(bg, 26, 11, (W * 0.02, H * 0.03, W * 0.98, H * 0.6), (H * 0.012, H * 0.03))
    bg.alpha_composite(glow_outline(scene, max(2, W // 320), "#FFFFFF"))
    bg.alpha_composite(scene)
    lg = fit(logo, W * 0.56, H * 0.36)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(lg, ((W - lg.width) // 2, int(H * 0.035)))
    bg.alpha_composite(drop_shadow(layer, (0, H // 90), H // 80, 130))
    bg.alpha_composite(layer)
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

    logo = render_logo(1000 if q else 2400, 16 if q else 64)
    if "logo" in o["only"]:
        logo.save(os.path.join(OUT, "Logo.png"), optimize=True)
        print("wrote Logo.png", logo.size)
    if "icon" in o["only"]:
        px = 512 if q else 1024
        s_text = render_icon_scene(px, 16 if q else 96, "text")
        s_plain = render_icon_scene(px, 16 if q else 96, "plain")
        compose_icon(s_text, logo, 1024, True).save(os.path.join(OUT, "GameIcon_1024.png"), optimize=True)
        compose_icon(s_text, logo, 512, True).save(os.path.join(OUT, "GameIcon.png"), optimize=True)
        compose_icon(s_plain, logo, 512, False).save(os.path.join(OUT, "GameIcon_NoText.png"), optimize=True)
        print("wrote GameIcon*.png")
    if "banner" in o["only"]:
        w, h = (960, 540) if q else (1920, 1080)
        scene = render_banner_scene(w, h, 16 if q else 64)
        compose_banner(scene, logo).resize((1920, 1080), Image.LANCZOS).save(
            os.path.join(OUT, "Thumbnail_1920x1080.png"), optimize=True)
        print("wrote Thumbnail_1920x1080.png")
    shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
