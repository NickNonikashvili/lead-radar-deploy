"""
Grow a Mutant: a bright banner in the sunny "grow simulator" style, rendered from the game's own models.
A Dragon grows from tiny to giant across the frame under a glossy, chunky title; winged mutants fly through
a blue sky with fluffy clouds and sun rays. Original art: the game's own mutants and title, nothing copied.

    ../marketing/Thumbnail_Bright_1920x1080.png   1920 x 1080 banner / thumbnail
    ../marketing/Logo_Bright.png                  the bright title on its own (transparent)

    python make_banner_bright.py [--quick]

Reuses the scene helpers of make_marketing.py. Title font: Titan One (blender/fonts, SIL Open Font License).
"""
import math
import os
import random
import shutil
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_marketing as M  # noqa: E402
from make_marketing import hexc, fit  # noqa: E402
from sam import core  # noqa: E402

from PIL import Image, ImageChops, ImageDraw, ImageFilter  # noqa: E402

OUT = M.OUT
NAVY = "#1C0F47"          # outline colour of everything drawn: title, arrows, creatures

# ==========================================================================
# 3D: the glossy title
# ==========================================================================
TITLE = [  # text, size, top colour, bottom colour
    ("GROW A", 0.8, "#FFF7B0", "#FFA81F"),
    ("MUTANT", 1.5, "#E9FF73", "#2DBF1A"),
]
TITLE_FONT = "TitanOne-Regular.ttf"


def glossy_material(name, top, bottom, span):
    mat = M.gradient_material(name, top, bottom, rough=0.16, span=span)
    b = mat.node_tree.nodes.get("Principled BSDF")
    for k, v in (("Coat Weight", 0.55), ("Coat Roughness", 0.08), ("Specular IOR Level", 0.6)):
        if k in b.inputs:
            b.inputs[k].default_value = v
    return mat


def bright_title(seed=3):
    """Chunky rounded letters that bounce: each letter a little up or down and tilted."""
    rnd = random.Random(seed)
    z = 0.0
    for li, (text, size, top, bottom) in enumerate(TITLE):
        depth = size * 0.3
        glyphs = []
        for ch in text:
            if ch == " ":
                glyphs.append((None, size * 0.26, 0.0))
                continue
            me, w, tp = M._glyph_mesh(ch, size, depth, TITLE_FONT)
            glyphs.append((me, w, tp))
        cap = max(g[2] for g in glyphs)
        mat = glossy_material("BrightTitle_%d" % li, top, bottom, (0.0, cap))
        if li:
            z -= cap + 0.12 * size
        gap = size * 0.035
        total = sum(g[1] for g in glyphs) + gap * (len(text) - 1)
        x = -total / 2
        k = 0
        for me, w, _ in glyphs:
            if me is not None:
                bounce = (1 if k % 2 else -1) * size * 0.045
                M._letter(me, mat, (x + w / 2, 0, z + bounce), rnd.uniform(-5, 5))
                k += 1
            x += w + gap


def render_title(px_w, samples):
    M.clear_shot()
    bright_title()
    bpy.context.view_layer.update()
    mn, mx = core.bbox(M.SCENE)
    c = (mn + mx) / 2
    w, h = (mx.x - mn.x) * 1.06, (mx.z - mn.z) * 1.06
    M.aim(M.RIG["cam"], (c.x, -40, c.z), (c.x, 0, c.z), ortho=max(w, h))
    img = M.render(os.path.join(M.TMP, "title.png"), px_w, int(px_w * h / w), samples, shadow=False)
    M.clear_shot()
    return img.crop(img.getbbox())


# ==========================================================================
# 3D: the cast
# ==========================================================================
# body, traits, aura, location, turn, scale. The Dragon grows from left to right.
GROW = [
    ("Dragon", [], "Normal", (-11.0, -4.0, 0), 30, 0.45),
    ("Dragon", [], "Normal", (-4.6, -2.0, 0), 22, 1.1),
    ("Dragon", [], "Normal", (7.4, 0.0, 0), -18, 2.6),
]
# winged mutants flying in the sky, placed by where they show in the frame:
# body, (u, v) of their middle (0..1 from the top left), distance, (pitch, roll, turn), scale
FLYERS = [
    ("Phoenix", (0.915, 0.15), 34, (-10, 12, -35), 0.8),
    ("Bat", (0.075, 0.5), 30, (-8, -10, 35), 0.65),
    ("Moonmoth", (0.6, 0.08), 40, (-6, 8, -15), 0.6),
]
CAM = ((0.0, -31.0, 1.0), (0.0, 0.0, 6.0), 33)


def screen_to_world(u, v, depth, aspect=16 / 9):
    """The point `depth` in front of the camera that shows at (u, v) of the frame."""
    cam = M.RIG["cam"]
    bpy.context.view_layer.update()
    k = cam.data.sensor_width / cam.data.lens
    d = M.Vector(((u - 0.5) * k, (0.5 - v) * k / aspect, -1.0)) * depth
    return cam.matrix_world @ d


def render_grow(w, h, samples):
    M.clear_shot()
    for body, traits, aura, loc, rz, s in GROW:
        M.mutant(body, traits, aura, loc, rz, s)
    M.aim(M.RIG["cam"], *CAM[:2], lens=CAM[2])
    img = M.render(os.path.join(M.TMP, "grow.png"), w, h, samples, shadow=True)
    M.clear_shot()
    return img


def render_flyers(w, h, samples):
    M.clear_shot()
    M.aim(M.RIG["cam"], *CAM[:2], lens=CAM[2])
    for body, (u, v), depth, (pitch, roll, turn), s in FLYERS:
        loc = screen_to_world(u, v, depth, w / h) - M.Vector((0, 0, 2.2 * s))   # pivots are at the feet
        objs = M.mutant(body, [], "Normal", loc, 0, s)
        for ob in objs:
            ob.rotation_euler = (math.radians(pitch), math.radians(roll), math.radians(turn))
    img = M.render(os.path.join(M.TMP, "flyers.png"), w, h, samples, shadow=False)
    M.clear_shot()
    return img


def sunny_lights():
    """Friendly product lighting, a bit warmer, with a cool sky fill and a bright rim from behind."""
    sc = bpy.context.scene
    M.RIG["sun"].data.energy = 3.6
    M.RIG["sun"].data.color = (1.0, 0.95, 0.86)
    M.RIG["fill"].data.energy = 1.1
    M.RIG["fill"].data.color = (0.8, 0.9, 1.0)
    M.RIG["fill"].data.use_shadow = False     # its shadow fell towards the camera as a broad grey band
    bg = sc.world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.62, 0.8, 1.0, 1.0)
    bg.inputs[1].default_value = 0.9
    ld = bpy.data.lights.new("Rim", "AREA")
    ld.energy, ld.size = 9000, 10
    ld.color = (1.0, 0.97, 0.88)
    ob = bpy.data.objects.new("Rim", ld)
    sc.collection.objects.link(ob)
    ob.location = (2, 30, 18)
    ob.rotation_euler = ((M.Vector((0, 0, 4)) - ob.location).to_track_quat("-Z", "Y").to_euler())
    ob["sam_rig"] = True


# ==========================================================================
# 2D: sky, sun, clouds, meadow, arrows, sparkles, outlines
# ==========================================================================
def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def sky(w, h, horizon):
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    stops = [(0.0, hexc("#1565F2")), (0.45, hexc("#3FA4FF")), (horizon, hexc("#B9EEFF")), (1.0, hexc("#B9EEFF"))]
    for y in range(h):
        t = y / (h - 1)
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                d.line([(0, y), (w, y)], fill=lerp(c0, c1, (t - t0) / max(1e-6, t1 - t0)))
                break
    return im


def sun_rays(im, cx, cy, n=18, seed=2):
    w, h = im.size
    R = max(w, h) * 1.3
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(seed)
    a = rnd.uniform(0, math.pi)
    for i in range(n):
        span = 2 * math.pi / n * 0.48
        a0, a1 = a + i * 2 * math.pi / n, a + i * 2 * math.pi / n + span
        d.polygon([(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R),
                   (cx + math.cos(a1) * R, cy + math.sin(a1) * R)], fill=(255, 255, 255, 40))
    # fade the rays out with distance from the sun
    fade = Image.new("L", (w, h), 0)
    fd = ImageDraw.Draw(fade)
    for i in range(60, 0, -1):
        r = R * 0.75 * i / 60
        fd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=int(255 * (1 - i / 60) ** 0.8))
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), fade.filter(ImageFilter.GaussianBlur(w * 0.02))))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(2)))
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, a in ((0.36, 70), (0.22, 90), (0.12, 120)):
        rr = h * r
        gd.ellipse([cx - rr * 1.5, cy - rr, cx + rr * 1.5, cy + rr], fill=(255, 250, 215, a))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(h * 0.08)))
    return im


def cloud(im, cx, cy, cw, ch, seed, shade="#C7DDF7", alpha=255):
    """A fluffy cumulus: a flat-bottomed heap of puffs, white on top, blue-grey underneath."""
    w, h = im.size
    rnd = random.Random(seed)
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    n = 9
    for i in range(n):
        t = i / (n - 1)
        x = cx - cw / 2 + cw * t
        top = math.sin(math.pi * t) ** 0.7
        r = ch * (0.32 + 0.38 * top) * rnd.uniform(0.85, 1.15)
        y = cy + ch * 0.5 - r * rnd.uniform(0.95, 1.25)
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    d.rectangle([cx - cw / 2, cy + ch * 0.1, cx + cw / 2, cy + ch * 0.5], fill=255)
    # round off the flat bottom's corners
    mask = mask.filter(ImageFilter.GaussianBlur(ch * 0.04)).point(lambda v: 255 if v > 128 else 0)
    mask = mask.filter(ImageFilter.GaussianBlur(1.5))
    body = Image.new("RGBA", (w, h), hexc("#FFFFFF", 0))
    body.putalpha(mask.point(lambda v: v * alpha // 255))
    # shade: the lower part, and a soft inner rim inside the outline
    shade_l = Image.new("L", (w, h), 0)
    sd = ImageDraw.Draw(shade_l)
    for y in range(int(cy - ch * 0.4), int(cy + ch * 0.55)):
        t = (y - (cy - ch * 0.2)) / (ch * 0.75)
        sd.line([(cx - cw, y), (cx + cw, y)], fill=int(255 * max(0.0, min(1.0, t)) ** 1.4))
    shade_l = ImageChops.multiply(shade_l, mask)
    sh = Image.new("RGBA", (w, h), hexc(shade, 0))
    sh.putalpha(shade_l.point(lambda v: v * 190 // 255))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.alpha_composite(body)
    out.alpha_composite(sh)
    im.alpha_composite(out)
    return im


def meadow(im, horizon):
    """Two rolling green hills from the horizon down, with tufts of grass along their crests."""
    w, h = im.size
    for base, amp, col, rim, seed in ((horizon - 0.035, 0.02, "#57B83A", "#7ED957", 1),
                                      (horizon + 0.02, 0.025, "#6CCB3F", "#9BE85F", 2)):
        rnd = random.Random(seed)
        ph = rnd.uniform(0, 6)
        pts = []
        for i in range(0, w + 41, 40):
            y = h * (base - amp * (0.6 * math.sin(i / w * 5.1 + ph) + 0.4 * math.sin(i / w * 11.3 + ph * 2)))
            pts.append((i, y))
        poly = [(0, h)] + pts + [(w, h)]
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(layer).polygon(poly, fill=hexc(col))
        # a lighter crest
        crest = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(crest).line(pts, fill=hexc(rim), width=max(3, h // 90))
        crest = crest.filter(ImageFilter.GaussianBlur(h * 0.004))
        crest.putalpha(ImageChops.multiply(crest.getchannel("A"), layer.getchannel("A")))
        layer.alpha_composite(crest)
        # darker towards the bottom
        dark = Image.new("L", (w, h), 0)
        dd = ImageDraw.Draw(dark)
        for y in range(int(h * base), h):
            dd.line([(0, y), (w, y)], fill=int(90 * max(0.0, (y - h * base) / (h * (1 - base))) ** 1.2))
        dl = Image.new("RGBA", (w, h), hexc("#1E6B2A", 0))
        dl.putalpha(ImageChops.multiply(dark, layer.getchannel("A")))
        layer.alpha_composite(dl)
        im.alpha_composite(layer)
    return im


def outline(layer, px, color=NAVY, alpha=235, cut=120):
    """A solid outline of `px` around the opaque parts of a transparent layer (shadows excluded)."""
    solid = layer.getchannel("A").point(lambda v: 255 if v >= cut else 0)
    grown = solid.filter(ImageFilter.MaxFilter(px * 2 + 1)).filter(ImageFilter.GaussianBlur(px * 0.35))
    o = Image.new("RGBA", layer.size, hexc(color, 0))
    o.putalpha(grown.point(lambda v: v * alpha // 255))
    return o


def chunky(logo, stroke, depth, color=NAVY, deep="#0E0628"):
    """The title with a thick navy outline and a solid 3D block underneath (the classic chunky look)."""
    pad = stroke * 2 + depth + 8
    big = Image.new("RGBA", (logo.width + pad * 2, logo.height + pad * 2), (0, 0, 0, 0))
    big.alpha_composite(logo, (pad, pad))
    solid = big.getchannel("A").point(lambda v: 255 if v > 110 else 0)
    grown = solid.filter(ImageFilter.GaussianBlur(stroke * 0.75)).point(lambda v: 255 if v > 14 else 0)
    grown = grown.filter(ImageFilter.GaussianBlur(1.0))
    out = Image.new("RGBA", big.size, (0, 0, 0, 0))
    block = Image.new("RGBA", big.size, hexc(deep, 0))
    block.putalpha(grown)
    for dy in range(depth, 0, -1):
        out.alpha_composite(block, (0, dy))
    ol = Image.new("RGBA", big.size, hexc(color, 0))
    ol.putalpha(grown)
    out.alpha_composite(ol)
    out.alpha_composite(big)
    return out.crop(out.getbbox())


def soft_shadow(layer, offset, blur, alpha, color="#0B2A66"):
    return M.drop_shadow(layer, offset, blur, alpha, color)


def arrow(w, h, p0, p1, lift, width, seed=0):
    """A chunky curved arrow from p0 to p1 bowing up by `lift`, yellow to orange, navy outline.
    Drawn at 3x and scaled down for smooth edges."""
    S = 3
    W, H = w * S, h * S
    (x0, y0), (x1, y1) = [(x * S, y * S) for x, y in (p0, p1)]
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - lift * S
    pts = []
    n = 40
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t ** 2 * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t ** 2 * y1
        pts.append((x, y))
    head_len = width * S * 1.25
    tip = pts[-1]
    dx, dy = 2 * (x1 - mx), 2 * (y1 - my)          # the curve's direction at its end
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    bx, by = tip[0] - ux * head_len, tip[1] - uy * head_len
    hw = width * S * 0.95
    head = [tip, (bx + nx * hw, by + ny * hw), (bx - nx * hw, by - ny * hw)]
    shaft = [p for p in pts if math.dist(p, tip) > head_len * 0.85] + [(bx, by)]
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    sw = int(width * S * 0.62)
    d.line(shaft, fill=255, width=sw, joint="curve")
    r = sw / 2
    d.ellipse([shaft[0][0] - r, shaft[0][1] - r, shaft[0][0] + r, shaft[0][1] + r], fill=255)
    d.polygon(head, fill=255)
    # yellow to orange along the arrow's height
    grad = Image.new("RGBA", (W, H))
    gd = ImageDraw.Draw(grad)
    ys = [p[1] for p in pts] + [q[1] for q in head]
    top, bot = min(ys) - hw, max(ys) + hw
    for y in range(int(top), int(bot) + 1):
        gd.line([(0, y), (W, y)], fill=lerp(hexc("#FFF15C"), hexc("#FF8A1F"), (y - top) / (bot - top)))
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    # glossy highlight stripe along the top of the shaft
    hl = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hl).line([(x - nx * 0, y - sw * 0.18) for x, y in shaft[2:-2]], fill=150, width=max(2, sw // 5),
                            joint="curve")
    hl = ImageChops.multiply(hl.filter(ImageFilter.GaussianBlur(sw * 0.05)), mask)
    white = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    white.putalpha(hl)
    body.alpha_composite(white)
    stroke = int(width * S * 0.13)
    o = mask.filter(ImageFilter.MaxFilter(stroke * 2 + 1 if stroke * 2 + 1 <= 101 else 101))
    if stroke * 2 + 1 > 101:
        o = mask.filter(ImageFilter.GaussianBlur(stroke * 0.6)).point(lambda v: 255 if v > 10 else 0)
    ol = Image.new("RGBA", (W, H), hexc(NAVY, 0))
    ol.putalpha(o)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(ol)
    out.alpha_composite(body)
    return out.resize((w, h), Image.LANCZOS)


def sparkle(d, x, y, r, color):
    """A four-pointed star."""
    k = r * 0.22
    d.polygon([(x, y - r), (x + k, y - k), (x + r, y), (x + k, y + k), (x, y + r), (x - k, y + k), (x - r, y),
               (x - k, y - k)], fill=color)


def sparkles(im, spots, seed=4):
    w, h = im.size
    S = 2
    layer = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(seed)
    for (x, y, r) in spots:
        sparkle(d, x * S, y * S, r * S, hexc(rnd.choice(["#FFFFFF", "#FFF6A8", "#FFFFFF"])))
    layer = layer.resize((w, h), Image.LANCZOS)
    glow = layer.filter(ImageFilter.GaussianBlur(h * 0.006))
    im.alpha_composite(glow)
    im.alpha_composite(layer)
    return im


# ==========================================================================
# Composition
# ==========================================================================
def grass(im, horizon, avoid, seed=6):
    """Tufts of grass and little flowers on the meadow, bigger towards the front. `avoid`: (x0, x1, y0, y1)
    boxes (fractions of the frame) kept clear, where the Dragons stand."""
    w, h = im.size
    S = 2
    layer = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(seed)
    clear = lambda fx, fy: any(a <= fx <= b and c <= fy <= e for a, b, c, e in avoid)  # noqa: E731
    spots = []
    while len(spots) < 140:
        fx, fy = rnd.uniform(-0.02, 1.02), horizon + 0.01 + (1 - horizon) * rnd.random() ** 0.8
        if not clear(fx, fy):
            spots.append((fy, fx))
    for fy, fx in sorted(spots):
        depth = (fy - horizon) / (1 - horizon)
        size = h * (0.012 + 0.045 * depth) * S
        x, y = fx * w * S, fy * h * S
        if rnd.random() < 0.22:          # a flower on a short stem
            col = hexc(rnd.choice(["#FFFFFF", "#FFE45C", "#FF8FC7", "#FFFFFF"]))
            d.line([(x, y), (x, y - size * 0.6)], fill=hexc("#3E9E2C"), width=max(1, int(size * 0.08)))
            cy = y - size * 0.6
            r = size * 0.16
            for k in range(5):
                a = k * 2 * math.pi / 5 + rnd.uniform(0, 1)
                px, py = x + math.cos(a) * r, cy + math.sin(a) * r
                d.ellipse([px - r, py - r, px + r, py + r], fill=col)
            d.ellipse([x - r * 0.7, cy - r * 0.7, x + r * 0.7, cy + r * 0.7], fill=hexc("#FFB21E"))
        else:                            # a tuft of three blades
            dark = rnd.random() < 0.6
            col = hexc("#3E9E2C" if dark else "#8EE05A")
            for k in (-1, 0, 1):
                bw = size * 0.14
                tipx = x + k * size * 0.32 + rnd.uniform(-0.1, 0.1) * size
                tipy = y - size * (0.8 if k == 0 else 0.55) * rnd.uniform(0.8, 1.1)
                d.polygon([(x + k * bw * 1.4 - bw, y), (x + k * bw * 1.4 + bw, y), (tipx, tipy)], fill=col)
    im.alpha_composite(layer.resize((w, h), Image.LANCZOS))
    return im


def tag(text, height, top, bottom):
    """A size tag in the title's style: Titan One, a top-to-bottom gradient, navy outline and block."""
    from PIL import ImageFont
    fnt = ImageFont.truetype(os.path.join(M.FONT_DIR, TITLE_FONT), 220)
    l, t, r, b = fnt.getbbox(text)
    mask = Image.new("L", (r - l + 20, b - t + 20), 0)
    ImageDraw.Draw(mask).text((10 - l, 10 - t), text, font=fnt, fill=255)
    grad = Image.new("RGBA", mask.size)
    gd = ImageDraw.Draw(grad)
    for y in range(mask.height):
        gd.line([(0, y), (mask.width, y)], fill=lerp(hexc(top), hexc(bottom), y / (mask.height - 1)))
    img = Image.new("RGBA", mask.size, (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)
    img = chunky(img, 16, 12)
    return img.resize((int(img.width * height / img.height), int(height)), Image.LANCZOS)


SIZE_TAGS = [  # text, centre (fractions of the frame), height (fraction), top colour, bottom colour
    ("TINY", (0.122, 0.9), 0.055, "#F2FFB8", "#5FD13A"),
    ("HUGE", (0.36, 0.905), 0.075, "#FFF7B0", "#FF9A1F"),
    ("TITAN", (0.71, 0.915), 0.11, "#FFC2F0", "#B648FF"),
]


def clean_shadows(layer, keep_from=60, gain=1.8, color="#1D5A26"):
    """Split a render with a shadow catcher: the solid creatures, and only their darker contact shadows
    (the faint film the sky light leaves over the whole floor is dropped), tinted meadow-dark."""
    a = layer.getchannel("A")
    solid = a.point(lambda v: 255 if v >= 250 else 0)
    shadow_a = a.point(lambda v: 0 if v >= 250 else max(0, min(255, int((v - keep_from) * gain))))
    sh = Image.new("RGBA", layer.size, hexc(color, 0))
    sh.putalpha(shadow_a.filter(ImageFilter.GaussianBlur(1)))
    body = layer.copy()
    body.putalpha(ImageChops.multiply(a, solid.filter(ImageFilter.GaussianBlur(0.6))))
    return body, sh


def compose(grow, flyers, title, W=1920, H=1080):
    horizon = 0.79
    if grow.width != W:
        grow = grow.resize((W, H), Image.LANCZOS)
        flyers = flyers.resize((W, H), Image.LANCZOS)
    bg = sky(W, H, horizon)
    tx, ty = W * 0.3, H * 0.195             # title centre
    sun_rays(bg, tx, ty + H * 0.05)
    # clouds: far small ones, then the big banks along the horizon
    for cx, cy, cw, ch, seed, a in ((0.84, 0.05, 0.2, 0.07, 2, 200), (0.47, 0.47, 0.12, 0.045, 3, 170),
                                    (0.12, 0.4, 0.13, 0.05, 4, 170)):
        cloud(bg, W * cx, H * cy, W * cw, H * ch, seed, alpha=a)
    for cx, cy, cw, ch, seed in ((0.1, 0.71, 0.42, 0.16, 11), (0.47, 0.73, 0.36, 0.12, 12),
                                 (0.86, 0.68, 0.46, 0.2, 13)):
        cloud(bg, W * cx, H * cy, W * cw, H * ch, seed)
    meadow(bg, horizon)
    grass(bg, horizon, [(0.08, 0.17, 0.7, 0.86), (0.27, 0.45, 0.62, 0.86), (0.52, 0.9, 0.55, 0.88),
                     (0.07, 0.18, 0.86, 0.95), (0.29, 0.43, 0.86, 0.95), (0.6, 0.82, 0.85, 0.98)])
    # flyers, outlined
    fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fl.alpha_composite(outline(flyers, max(2, W // 640)))
    fl.alpha_composite(flyers)
    bg.alpha_composite(soft_shadow(fl, (0, H // 120), H // 90, 70))
    bg.alpha_composite(fl)
    # the growing Dragons: contact shadows, then the outlined creatures
    body, sh = clean_shadows(grow)
    bg.alpha_composite(sh)
    gr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gr.alpha_composite(outline(body, max(3, W // 480)))
    gr.alpha_composite(body)
    bg.alpha_composite(gr)
    # arrows between the sizes
    for p0, p1, lift, wd in (((0.17, 0.705), (0.262, 0.625), 0.03, 0.026),
                             ((0.43, 0.585), (0.545, 0.47), 0.035, 0.034)):
        a = arrow(W, H, (W * p0[0], H * p0[1]), (W * p1[0], H * p1[1]), H * lift, W * wd)
        bg.alpha_composite(soft_shadow(a, (0, H // 150), H // 120, 90))
        bg.alpha_composite(a)
    # size tags under the Dragons
    for text, (cx, cy), th, top, bottom in SIZE_TAGS:
        t = tag(text, H * th, top, bottom)
        tl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tl.alpha_composite(t, (int(W * cx - t.width / 2), int(H * cy - t.height / 2)))
        bg.alpha_composite(soft_shadow(tl, (0, H // 150), H // 150, 100))
        bg.alpha_composite(tl)
    # title
    lg = fit(chunky(title, max(8, W // 150), max(6, H // 90)), W * 0.53, H * 0.35)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(lg, (int(tx - lg.width / 2), int(ty - lg.height / 2)))
    bg.alpha_composite(soft_shadow(layer, (0, H // 70), H // 60, 120))
    bg.alpha_composite(layer)
    sparkles(bg, [(W * 0.035, H * 0.07, H * 0.03), (W * 0.585, H * 0.3, H * 0.022), (W * 0.97, H * 0.42, H * 0.026),
                  (W * 0.36, H * 0.47, H * 0.016), (W * 0.035, H * 0.62, H * 0.018), (W * 0.74, H * 0.13, H * 0.02),
                  (W * 0.52, H * 0.03, H * 0.016)])
    return bg.convert("RGB")


def main():
    quick = "--quick" in sys.argv
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(M.TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    M.RIG = core._RIG
    bpy.context.scene.render.film_transparent = True
    M.COLL = core.ensure_collection("Marketing")
    os.makedirs(OUT, exist_ok=True)
    sunny_lights()
    w, h = (960, 540) if quick else (1920, 1080)
    title = render_title(1000 if quick else 2400, 16 if quick else 64)
    grow = render_grow(w, h, 16 if quick else 96)
    flyers = render_flyers(w, h, 16 if quick else 64)
    name = "Thumbnail_Bright_1920x1080.png"
    if quick:
        name = name.replace(".png", "_quick.png")
        for n, im in (("title", title), ("grow", grow), ("flyers", flyers)):
            im.save(os.path.join(OUT, "_bright_%s.png" % n))
    compose(grow, flyers, title).save(os.path.join(OUT, name), optimize=True)
    if not quick:
        chunky(title, 30, 22).save(os.path.join(OUT, "Logo_Bright.png"), optimize=True)
    print("wrote", name)
    shutil.rmtree(M.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
