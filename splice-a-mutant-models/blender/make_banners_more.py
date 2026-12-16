"""
Grow a Mutant: two more bright banners to go with Thumbnail_Bright (make_banner_bright.py), same style,
each selling one more part of the game. Rendered from the game's own models.

    ../marketing/Thumbnail_Splice_1920x1080.png   SPLICE MUTANTS!  Wolf + Kitsune = a bigger Rainbow Kitsune
                                                  with both parents' traits (the game's real splice rules)
    ../marketing/Thumbnail_Boss_1920x1080.png     BATTLE BOSSES!   a pet team charges the Feral Colossus
                                                  (the Yeti world boss, Lv 35) at sunset

    python make_banners_more.py [--only splice,boss] [--quick]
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
import make_banner_bright as B  # noqa: E402
from make_marketing import hexc, fit  # noqa: E402
from sam import core  # noqa: E402

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont  # noqa: E402

OUT = M.OUT
NAVY = B.NAVY
CAM = B.CAM

# ==========================================================================
# 3D: headlines (glossy, bouncy, a colour pair per letter if wanted)
# ==========================================================================
RAINBOW = [("#FFB8E8", "#FF3FA8"), ("#FFDDB0", "#FF7A1F"), ("#FFF8B0", "#FFC21F"), ("#DDFFB0", "#3FCB2A"),
           ("#B0F6FF", "#1FA8FF"), ("#DCC0FF", "#8A3FFF")]


def headline(lines, seed=5):
    """lines = [(text, size, colours)]: colours is one (top, bottom) pair, or a list cycled per letter."""
    rnd = random.Random(seed)
    z = 0.0
    mats = {}
    for li, (text, size, cols) in enumerate(lines):
        depth = size * 0.3
        glyphs = [(M._glyph_mesh(ch, size, depth, B.TITLE_FONT) if ch != " " else (None, size * 0.26, 0.0))
                  for ch in text]
        cap = max(g[2] for g in glyphs)
        if li:
            z -= cap + 0.14 * size
        gap = size * 0.035
        total = sum(g[1] for g in glyphs) + gap * (len(text) - 1)
        x = -total / 2
        k = 0
        for me, w, _ in glyphs:
            if me is not None:
                pair = cols[k % len(cols)] if isinstance(cols, list) else cols
                key = (li, pair)
                if key not in mats:
                    mats[key] = B.glossy_material("Head_%d_%s" % (li, pair[0]), pair[0], pair[1], (0.0, cap))
                bounce = (1 if k % 2 else -1) * size * 0.045
                M._letter(me, mats[key], (x + w / 2, 0, z + bounce), rnd.uniform(-5, 5))
                k += 1
            x += w + gap


def render_headline(lines, px_w, samples, name):
    M.clear_shot()
    headline(lines)
    bpy.context.view_layer.update()
    mn, mx = core.bbox(M.SCENE)
    c = (mn + mx) / 2
    w, h = (mx.x - mn.x) * 1.06, (mx.z - mn.z) * 1.06
    M.aim(M.RIG["cam"], (c.x, -40, c.z), (c.x, 0, c.z), ortho=max(w, h))
    img = M.render(os.path.join(M.TMP, name + ".png"), px_w, int(px_w * h / w), samples, shadow=False)
    M.clear_shot()
    return img.crop(img.getbbox())


# ==========================================================================
# 3D: casts
# ==========================================================================
def render_cast(cast, w, h, samples, name, shadow=True):
    """cast entries: dict(body, traits, aura, s, and either loc=(x, y, z) + rz, or uv=(u, v) + depth;
    rot=(pitch, roll, turn) tilts the whole creature, e.g. in flight)."""
    M.clear_shot()
    M.aim(M.RIG["cam"], *CAM[:2], lens=CAM[2])
    for c in cast:
        s = c.get("s", 1.0)
        if "uv" in c:
            loc = B.screen_to_world(*c["uv"], c["depth"], w / h) - M.Vector((0, 0, 2.2 * s))
        else:
            loc = c["loc"]
        objs = M.mutant(c["body"], c.get("traits", []), c.get("aura", "Normal"), loc, c.get("rz", 0), s)
        if "rot" in c:
            p, r, t = c["rot"]
            for ob in objs:
                ob.rotation_euler = (math.radians(p), math.radians(r), math.radians(t))
    img = M.render(os.path.join(M.TMP, name + ".png"), w, h, samples, shadow=shadow)
    M.clear_shot()
    return img


# ==========================================================================
# 2D helpers on top of make_banner_bright's
# ==========================================================================
def sky(w, h, stops):
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    stops = [(t, hexc(c)) for t, c in stops]
    for y in range(h):
        t = y / (h - 1)
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                d.line([(0, y), (w, y)], fill=B.lerp(c0, c1, (t - t0) / max(1e-6, t1 - t0)))
                break
    return im


def cloud(im, cx, cy, cw, ch, seed, top="#FFFFFF", shade="#C7DDF7", alpha=255):
    """make_banner_bright.cloud, tinted: drawn on its own layer, then its white recoloured."""
    w, h = im.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    B.cloud(layer, cx, cy, cw, ch, seed, shade=shade, alpha=alpha)
    if top.upper() != "#FFFFFF":
        layer = _tint(layer, top)
    im.alpha_composite(layer)
    return im


def _tint(layer, color):
    r, g, b, a = layer.split()
    c = hexc(color)
    r = r.point(lambda v: v * c[0] // 255)
    g = g.point(lambda v: v * c[1] // 255)
    b = b.point(lambda v: v * c[2] // 255)
    return Image.merge("RGBA", (r, g, b, a))


def rays(im, cx, cy, colors, n=20, alpha=60, reach=0.8, seed=2, blur=2):
    """Sun rays / a burst of coloured rays from (cx, cy), fading out with distance."""
    w, h = im.size
    R = max(w, h) * 1.3
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(seed)
    a = rnd.uniform(0, math.pi)
    for i in range(n):
        span = 2 * math.pi / n * 0.5
        a0 = a + i * 2 * math.pi / n
        c = hexc(colors[i % len(colors)])
        d.polygon([(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R),
                   (cx + math.cos(a0 + span) * R, cy + math.sin(a0 + span) * R)], fill=c[:3] + (alpha,))
    fade = Image.new("L", (w, h), 0)
    fd = ImageDraw.Draw(fade)
    for i in range(60, 0, -1):
        r = R * reach * i / 60
        fd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=int(255 * (1 - i / 60) ** 0.8))
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), fade.filter(ImageFilter.GaussianBlur(w * 0.02))))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))
    return im


def glow(im, cx, cy, rx, ry, color, alpha):
    w, h = im.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(layer)
    c = hexc(color)[:3]
    for k, a in ((1.0, alpha * 0.5), (0.6, alpha * 0.75), (0.32, alpha)):
        gd.ellipse([cx - rx * k, cy - ry * k, cx + rx * k, cy + ry * k], fill=c + (int(a),))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(max(rx, ry) * 0.35)))
    return im


def ground(im, horizon, hills, dark="#1E6B2A", seed=1):
    """make_banner_bright.meadow with other colours: hills = [(colour, crest colour), ...] back to front."""
    w, h = im.size
    for n, (col, rim) in enumerate(hills):
        base, amp = horizon - 0.035 + n * 0.055, 0.02 + 0.005 * n
        rnd = random.Random(seed + n)
        ph = rnd.uniform(0, 6)
        pts = []
        for i in range(0, w + 41, 40):
            y = h * (base - amp * (0.6 * math.sin(i / w * 5.1 + ph) + 0.4 * math.sin(i / w * 11.3 + ph * 2)))
            pts.append((i, y))
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(layer).polygon([(0, h)] + pts + [(w, h)], fill=hexc(col))
        crest = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(crest).line(pts, fill=hexc(rim), width=max(3, h // 90))
        crest = crest.filter(ImageFilter.GaussianBlur(h * 0.004))
        crest.putalpha(ImageChops.multiply(crest.getchannel("A"), layer.getchannel("A")))
        layer.alpha_composite(crest)
        shade = Image.new("L", (w, h), 0)
        sd = ImageDraw.Draw(shade)
        for y in range(int(h * base), h):
            sd.line([(0, y), (w, y)], fill=int(90 * max(0.0, (y - h * base) / (h * (1 - base))) ** 1.2))
        dl = Image.new("RGBA", (w, h), hexc(dark, 0))
        dl.putalpha(ImageChops.multiply(shade, layer.getchannel("A")))
        layer.alpha_composite(dl)
        im.alpha_composite(layer)
    return im


def cracks(im, horizon, avoid, seed=8, n=9):
    """Glowing lava cracks in the rocky ground (the Feral Wilds' dark rock with orange cracks)."""
    w, h = im.size
    rnd = random.Random(seed)
    core_l = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    halo_l = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dc, dh = ImageDraw.Draw(core_l), ImageDraw.Draw(halo_l)
    made = 0
    while made < n:
        fx, fy = rnd.uniform(0.02, 0.98), rnd.uniform(horizon + 0.06, 0.97)
        if any(a <= fx <= b and c <= fy <= e for a, b, c, e in avoid):
            continue
        made += 1
        depth = (fy - horizon) / (1 - horizon)
        x, y = fx * w, fy * h
        ang = rnd.uniform(-0.3, 0.3) + (0 if rnd.random() < 0.5 else math.pi)
        pts = [(x, y)]
        for _ in range(rnd.randint(3, 5)):
            ang += rnd.uniform(-0.5, 0.5)
            L = w * (0.015 + 0.035 * depth) * rnd.uniform(0.7, 1.1)
            x, y = x + math.cos(ang) * L, y + math.sin(ang) * L * 0.3
            pts.append((x, y))
        wd = max(3, int(h * (0.003 + 0.007 * depth)))
        dh.line(pts, fill=hexc("#FF7A1F"), width=wd * 3, joint="curve")
        dc.line(pts, fill=hexc("#FFE07A"), width=wd, joint="curve")
        # a short branch
        k = rnd.randint(1, len(pts) - 2)
        bx, by = pts[k]
        ba = ang + rnd.choice([-1, 1]) * rnd.uniform(0.8, 1.3)
        br = [(bx, by), (bx + math.cos(ba) * w * 0.02 * (0.5 + depth), by + math.sin(ba) * w * 0.006 * (0.5 + depth))]
        dh.line(br, fill=hexc("#FF7A1F"), width=wd * 2)
        dc.line(br, fill=hexc("#FFE07A"), width=max(2, wd // 2))
    im.alpha_composite(halo_l.filter(ImageFilter.GaussianBlur(h * 0.008)))
    im.alpha_composite(core_l.filter(ImageFilter.GaussianBlur(1.2)))
    return im


def rocks(im, spots, seed=12):
    """Rounded boulders with a warm top light and a navy outline: (x, y, radius) in pixels, y = their base."""
    w, h = im.size
    S = 2
    layer = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    rnd = random.Random(seed)
    for x, y, r in sorted(spots, key=lambda q: q[1]):
        x, y, r = x * S, y * S, r * S
        n = 9
        pts = []
        for i in range(n):
            a = math.pi + i * math.pi / (n - 1)
            rr = r * rnd.uniform(0.8, 1.1)
            pts.append((x + math.cos(a) * rr * 1.25, y + math.sin(a) * rr * 0.9))
        mask = Image.new("L", layer.size, 0)
        ImageDraw.Draw(mask).polygon(pts, fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(r * 0.12)).point(lambda v: 255 if v > 120 else 0)
        grad = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(grad)
        for yy in range(int(y - r * 1.0), int(y + 2)):
            t = (yy - (y - r)) / r
            gd.line([(x - r * 1.5, yy), (x + r * 1.5, yy)], fill=B.lerp(hexc("#B88A6E"), hexc("#4E3328"), t))
        ol = mask.filter(ImageFilter.MaxFilter(5))
        o = Image.new("RGBA", layer.size, hexc(NAVY, 0))
        o.putalpha(ol)
        layer.alpha_composite(o)
        body = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        body.paste(grad, (0, 0), mask)
        layer.alpha_composite(body)
    layer = layer.resize((w, h), Image.LANCZOS)
    im.alpha_composite(B.soft_shadow(layer, (0, h // 200), h // 200, 70, "#2A1410"))
    im.alpha_composite(layer)
    return im


def place_layer(W, H, img, cx, cy):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))
    return layer


def add(bg, layer, shadow=(0, 0, 0)):
    """Composite a layer with a soft navy drop shadow (dy, blur, alpha)."""
    dy, blur, a = shadow
    if a:
        bg.alpha_composite(B.soft_shadow(layer, (0, dy), blur, a))
    bg.alpha_composite(layer)


def creatures(bg, render, px):
    """A cast render on the background: its contact shadows, then the creatures with a navy outline."""
    body, sh = B.clean_shadows(render)
    bg.alpha_composite(sh)
    lay = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    lay.alpha_composite(B.outline(body, px))
    lay.alpha_composite(body)
    bg.alpha_composite(lay)


def confetti(im, n, box, seed=9):
    """Confetti: small tilted paper bits in the rarity colours (the game throws confetti from Epic up)."""
    w, h = im.size
    S = 2
    layer = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(seed)
    cols = ["#FF4F7B", "#FFB020", "#5CC23A", "#4FA8FF", "#A27BFF", "#78FFEB", "#FFFFFF", "#FFD54A"]
    x0, x1, y0, y1 = box
    for _ in range(n):
        x, y = rnd.uniform(x0, x1) * w * S, rnd.uniform(y0, y1) * h * S
        L, T = h * S * rnd.uniform(0.012, 0.022), h * S * rnd.uniform(0.005, 0.009)
        a = rnd.uniform(0, math.pi)
        ca, sa = math.cos(a), math.sin(a)
        pts = [(x + ca * dx - sa * dy, y + sa * dx + ca * dy) for dx, dy in
               ((-L / 2, -T / 2), (L / 2, -T / 2), (L / 2, T / 2), (-L / 2, T / 2))]
        d.polygon(pts, fill=hexc(rnd.choice(cols)))
    layer = layer.resize((w, h), Image.LANCZOS)
    im.alpha_composite(B.soft_shadow(layer, (0, h // 300), 2, 60))
    im.alpha_composite(layer)
    return im


def burst(r_out, r_in, n, fill_top, fill_bottom, stroke, seed=1):
    """A comic impact star: a spiky burst with a gradient fill and a navy outline."""
    S = 3
    size = int(r_out * 2 * S + stroke * 4 * S)
    c = size / 2
    rnd = random.Random(seed)
    pts = []
    for i in range(n * 2):
        a = i * math.pi / n + rnd.uniform(-0.06, 0.06)
        r = (r_out if i % 2 == 0 else r_in) * S * rnd.uniform(0.9, 1.08)
        pts.append((c + math.cos(a) * r, c + math.sin(a) * r))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    grad = Image.new("RGBA", (size, size))
    gd = ImageDraw.Draw(grad)
    for y in range(size):
        gd.line([(0, y), (size, y)], fill=B.lerp(hexc(fill_top), hexc(fill_bottom), y / size))
    body = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    o = mask.filter(ImageFilter.GaussianBlur(stroke * S * 0.6)).point(lambda v: 255 if v > 10 else 0)
    ol = Image.new("RGBA", (size, size), hexc(NAVY, 0))
    ol.putalpha(o)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.alpha_composite(ol)
    out.alpha_composite(body)
    return out.resize((size // S, size // S), Image.LANCZOS)


def speed_lines(im, spots, seed=3):
    """White motion streaks trailing behind charging pets: (x, y, length) in pixels, pointing left."""
    w, h = im.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(seed)
    for x, y, L in spots:
        for _ in range(5):
            yy = y + rnd.uniform(-0.5, 0.5) * L * 0.5
            ll = L * rnd.uniform(0.5, 1.0)
            xx = x - rnd.uniform(0, L * 0.3)
            d.line([(xx - ll, yy), (xx, yy)], fill=(255, 255, 255, 170), width=max(2, int(h * 0.005)))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.2)))
    return im


def text_img(text, height, color="#FFFFFF", stroke=None, font_px=160):
    """Plain chunky text (Titan One) with a navy outline, for the boss bar."""
    fnt = ImageFont.truetype(os.path.join(M.FONT_DIR, B.TITLE_FONT), font_px)
    l, t, r, b = fnt.getbbox(text)
    sw = stroke if stroke is not None else font_px // 9
    img = Image.new("RGBA", (r - l + sw * 2 + 8, b - t + sw * 2 + 8), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((sw + 4 - l, sw + 4 - t), text, font=fnt, fill=hexc(color), stroke_width=sw,
                             stroke_fill=hexc(NAVY))
    img = img.crop(img.getbbox())
    return img.resize((int(img.width * height / img.height), int(height)), Image.LANCZOS)


def boss_bar(W, H, x0, y0, x1, name, level, frac):
    """A boss health bar like the game's: name and level over a red bar, navy outline, glossy shine."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    S = 2
    bw, bh = int((x1 - x0) * S), int(H * 0.05 * S)
    bar = Image.new("RGBA", (bw + 24, bh + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(bar)
    r = bh // 2
    d.rounded_rectangle([4, 4, bw + 20, bh + 20], r + 8, fill=hexc(NAVY))
    d.rounded_rectangle([12, 12, bw + 12, bh + 12], r, fill=hexc("#3A1426"))
    fw = int(12 + (bw) * frac)
    fill = Image.new("RGBA", bar.size, (0, 0, 0, 0))
    fd = ImageDraw.Draw(fill)
    for y in range(12, bh + 13):
        fd.line([(12, y), (fw, y)], fill=B.lerp(hexc("#FF6A6A"), hexc("#D0162E"), (y - 12) / bh))
    m = Image.new("L", bar.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([12, 12, fw, bh + 12], r, fill=255)
    bar.paste(fill, (0, 0), m)
    shine = Image.new("L", bar.size, 0)
    ImageDraw.Draw(shine).rounded_rectangle([12 + r // 2, 12 + bh * 0.14, fw - r // 2, 12 + bh * 0.38], r // 3,
                                            fill=120)
    white = Image.new("RGBA", bar.size, (255, 255, 255, 0))
    white.putalpha(shine)
    bar.alpha_composite(white)
    bar = bar.resize((bar.width // S, bar.height // S), Image.LANCZOS)
    by = int(y0 + H * 0.062)
    layer.alpha_composite(bar, (int(x0), by))
    nm = text_img(name, H * 0.05)
    layer.alpha_composite(nm, (int(x0 + H * 0.01), int(y0)))
    lv = text_img(level, H * 0.042, color="#FFD54A")
    layer.alpha_composite(lv, (int(x1 - lv.width), int(y0 + H * 0.006)))
    hp = text_img("2.2M", H * 0.03)
    layer.alpha_composite(hp, (int(x0 + (x1 - x0) / 2 - hp.width / 2), int(by + bar.height / 2 - hp.height / 2)))
    return layer


# ==========================================================================
# Banner 2: SPLICE MUTANTS!
# ==========================================================================
SPLICE_HEAD = [("SPLICE MUTANTS!", 1.0, RAINBOW)]
SPLICE_CAST = [
    dict(body="Wolf", traits=["Horns"], aura="Diamond", loc=(-11.6, -3.0, 0), rz=32, s=1.25),
    dict(body="Kitsune", traits=["Wings"], aura="Normal", loc=(-3.6, -2.0, 0), rz=22, s=1.15),
    dict(body="Kitsune", traits=["Horns", "Wings"], aura="Rainbow", loc=(7.8, 0.5, 0), rz=-14, s=2.0),
]


def compose_splice(cast, head, logo, W=1920, H=1080):
    horizon = 0.79
    if cast.width != W:
        cast = cast.resize((W, H), Image.LANCZOS)
    bg = sky(W, H, [(0.0, "#4C2BD9"), (0.38, "#A65CFF"), (0.62, "#FF8AD8"), (horizon, "#FFD6F2"), (1.0, "#FFD6F2")])
    # a rainbow burst behind the child, and a soft white glow
    cx, cy = W * 0.72, H * 0.52
    rays(bg, cx, cy, ["#FF5FB4", "#FFB020", "#FFF15C", "#7CFF5A", "#5AD8FF", "#B57BFF"], n=22, alpha=85, reach=0.75)
    glow(bg, cx, cy, W * 0.2, H * 0.3, "#FFFFFF", 150)
    for x, y, cw, ch, seed, a in ((0.1, 0.36, 0.14, 0.05, 4, 200), (0.42, 0.42, 0.1, 0.04, 3, 170)):
        cloud(bg, W * x, H * y, W * cw, H * ch, seed, shade="#F0B8E6", alpha=a)
    for x, y, cw, ch, seed in ((0.12, 0.71, 0.44, 0.16, 21), (0.5, 0.74, 0.34, 0.12, 22), (0.88, 0.7, 0.42, 0.19, 23)):
        cloud(bg, W * x, H * y, W * cw, H * ch, seed, top="#FFE0F3", shade="#E89AD8")
    B.meadow(bg, horizon)
    B.grass(bg, horizon, [(0.04, 0.22, 0.7, 0.88), (0.3, 0.46, 0.62, 0.88), (0.55, 0.92, 0.5, 0.9),
                          (0.6, 0.84, 0.86, 0.99), (0.0, 0.25, 0.86, 1.0)], seed=16)
    creatures(bg, cast, max(3, W // 480))
    # + and =
    for sym, (x, y), hgt in (("+", (0.262, 0.64), 0.15), ("=", (0.545, 0.6), 0.13)):
        t = B.tag(sym, H * hgt, "#FFF7B0", "#FF9A1F")
        add(bg, place_layer(W, H, t, W * x, H * y), (H // 150, H // 120, 100))
    # what the child is: Mythic, in the rarity's colours
    t = B.tag("MYTHIC!", H * 0.1, "#FFB3C8", "#E0245A")
    add(bg, place_layer(W, H, t, W * 0.73, H * 0.915), (H // 150, H // 150, 100))
    confetti(bg, 70, (0.5, 0.98, 0.18, 0.62))
    # headline and the small logo
    hd = fit(B.chunky(head, max(8, W // 160), max(6, H // 100)), W * 0.86, H * 0.21)
    add(bg, place_layer(W, H, hd, W * 0.5, H * 0.135), (H // 70, H // 60, 120))
    lg = fit(logo, W * 0.2, H * 0.12)
    add(bg, place_layer(W, H, lg, W * 0.115, H * 0.925), (H // 150, H // 150, 90))
    B.sparkles(bg, [(W * 0.04, H * 0.3, H * 0.026), (W * 0.96, H * 0.3, H * 0.03), (W * 0.6, H * 0.33, H * 0.02),
                    (W * 0.9, H * 0.56, H * 0.022), (W * 0.33, H * 0.36, H * 0.016), (W * 0.2, H * 0.5, H * 0.018)])
    return bg.convert("RGB")


# ==========================================================================
# Banner 3: BATTLE BOSSES!
# ==========================================================================
BOSS_HEAD = [("BATTLE", 1.0, ("#FFF6A0", "#FF8A1F")), ("BOSSES!", 1.0, ("#FFD9A8", "#E8202E"))]
BOSS_CAST = [
    # the Feral Colossus: the Yeti kit with the Feral brows, big
    dict(body="Yeti", traits=["Feral", "Horns", "Spikes"], aura="Normal", loc=(7.2, 3.0, 0), rz=-38, s=2.7),
    # the player's pets
    dict(body="Wolf", traits=["Horns"], aura="Gold", loc=(-11.4, -4.0, 0), rz=62, s=1.2),
    dict(body="Dragon", traits=[], aura="Normal", loc=(-6.8, -1.6, 0), rz=58, s=1.05),
    dict(body="Golem", traits=[], aura="Normal", loc=(-1.6, -3.4, 0), rz=55, s=0.95),
]
BOSS_FLYERS = [
    dict(body="Phoenix", traits=[], aura="Normal", uv=(0.47, 0.43), depth=30, rot=(-18, 8, 55), s=0.9),
]


def compose_boss(cast, flyers, head, logo, W=1920, H=1080):
    horizon = 0.79
    if cast.width != W:
        cast = cast.resize((W, H), Image.LANCZOS)
        flyers = flyers.resize((W, H), Image.LANCZOS)
    bg = sky(W, H, [(0.0, "#C93A6E"), (0.35, "#FF7A45"), (0.6, "#FFB35C"), (horizon, "#FFE7A6"), (1.0, "#FFE7A6")])
    sx, sy = W * 0.74, H * 0.5                        # the low sun, behind the boss
    rays(bg, sx, sy, ["#FFF4C8"], n=18, alpha=55, reach=0.8)
    glow(bg, sx, sy, W * 0.16, H * 0.24, "#FFF2B8", 190)
    for x, y, cw, ch, seed, a in ((0.1, 0.42, 0.15, 0.05, 4, 210), (0.55, 0.14, 0.14, 0.05, 2, 190)):
        cloud(bg, W * x, H * y, W * cw, H * ch, seed, top="#FFF3E2", shade="#F2A27E", alpha=a)
    for x, y, cw, ch, seed in ((0.12, 0.72, 0.44, 0.15, 31), (0.48, 0.745, 0.34, 0.11, 32), (0.88, 0.7, 0.42, 0.18, 33)):
        cloud(bg, W * x, H * y, W * cw, H * ch, seed, top="#FFF1DE", shade="#F0A07C")
    ground(bg, horizon, [("#6B4436", "#9A6650"), ("#7E4F3C", "#B07658")], dark="#2A1410")
    cracks(bg, horizon, [(0.0, 0.52, 0.76, 0.9), (0.54, 0.9, 0.74, 0.9), (0.0, 0.22, 0.86, 1.0)])
    rocks(bg, [(W * 0.95, H * 0.97, H * 0.06), (W * 0.86, H * 1.0, H * 0.045), (W * 0.47, H * 0.99, H * 0.04),
               (W * 0.99, H * 0.86, H * 0.035), (W * 0.31, H * 0.82, H * 0.018), (W * 0.52, H * 0.8, H * 0.014)])
    # the flying Phoenix, outlined
    fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fl.alpha_composite(B.outline(flyers, max(2, W // 640)))
    fl.alpha_composite(flyers)
    speed_lines(bg, [(W * 0.43, H * 0.43, W * 0.08)], seed=5)
    add(bg, fl, (H // 120, H // 90, 70))
    # pets charging in from the left: streaks behind them
    speed_lines(bg, [(W * 0.06, H * 0.76, W * 0.07), (W * 0.24, H * 0.66, W * 0.08), (W * 0.4, H * 0.74, W * 0.07)])
    for x, y, cw, seed in ((0.02, 0.83, 0.09, 41), (0.2, 0.82, 0.1, 42), (0.4, 0.835, 0.08, 43)):
        cloud(bg, W * x, H * y, W * cw, H * 0.035, seed, top="#F3D8C4", shade="#C99A80", alpha=220)
    creatures(bg, cast, max(3, W // 480))
    # hits on the boss
    for (x, y), r, seed in (((0.565, 0.48), 0.07, 1), ((0.6, 0.73), 0.05, 2)):
        b = burst(H * r, H * r * 0.55, 9, "#FFFBD0", "#FFB020", max(3, H // 160), seed)
        add(bg, place_layer(W, H, b, W * x, H * y), (H // 200, H // 200, 80))
    # the boss bar
    add(bg, boss_bar(W, H, W * 0.53, H * 0.035, W * 0.97, "FERAL COLOSSUS", "Lv 35", 0.62), (H // 150, H // 150, 90))
    # headline and logo
    hd = fit(B.chunky(head, max(8, W // 160), max(6, H // 100)), W * 0.44, H * 0.4)
    add(bg, place_layer(W, H, hd, W * 0.245, H * 0.225), (H // 70, H // 60, 120))
    lg = fit(logo, W * 0.2, H * 0.12)
    add(bg, place_layer(W, H, lg, W * 0.115, H * 0.925), (H // 150, H // 150, 90))
    B.sparkles(bg, [(W * 0.03, H * 0.48, H * 0.022), (W * 0.47, H * 0.08, H * 0.02), (W * 0.97, H * 0.55, H * 0.024)])
    return bg.convert("RGB")


def main():
    a = sys.argv[1:]
    quick = "--quick" in a
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else {"splice", "boss"}
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(M.TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    M.RIG = core._RIG
    bpy.context.scene.render.film_transparent = True
    M.COLL = core.ensure_collection("Marketing")
    os.makedirs(OUT, exist_ok=True)
    B.sunny_lights()
    w, h = (960, 540) if quick else (1920, 1080)
    sm = 16 if quick else 96
    logo = B.chunky(B.render_title(800 if quick else 1600, 16 if quick else 48), 20, 14)
    sfx = "_quick" if quick else ""
    if "splice" in only:
        head = render_headline(SPLICE_HEAD, 1000 if quick else 2400, 16 if quick else 64, "splice_head")
        cast = render_cast(SPLICE_CAST, w, h, sm, "splice_cast")
        if quick:
            cast.save(os.path.join(OUT, "_splice_cast.png"))
            head.save(os.path.join(OUT, "_splice_head.png"))
        compose_splice(cast, head, logo).save(os.path.join(OUT, "Thumbnail_Splice_1920x1080%s.png" % sfx),
                                              optimize=True)
        print("wrote Thumbnail_Splice")
    if "boss" in only:
        head = render_headline(BOSS_HEAD, 1000 if quick else 2000, 16 if quick else 64, "boss_head")
        cast = render_cast(BOSS_CAST, w, h, sm, "boss_cast")
        flyers = render_cast(BOSS_FLYERS, w, h, 16 if quick else 64, "boss_fly", shadow=False)
        if quick:
            cast.save(os.path.join(OUT, "_boss_cast.png"))
            flyers.save(os.path.join(OUT, "_boss_fly.png"))
            head.save(os.path.join(OUT, "_boss_head.png"))
        compose_boss(cast, flyers, head, logo).save(os.path.join(OUT, "Thumbnail_Boss_1920x1080%s.png" % sfx),
                                                    optimize=True)
        print("wrote Thumbnail_Boss")
    shutil.rmtree(M.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
