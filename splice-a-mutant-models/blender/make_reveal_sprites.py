#!/usr/bin/env python3
"""Grow a Mutant: sprites for the Mutant Reveal (pet obtainment) animations.

Every sprite is white or grey on transparency, so the game tints it with ImageColor3
(a multiply), the same way the preview videos do. Untinted layers are marked "keep colour".

    ../Mutant_Reveal/2_Sprites/*.png

    python make_reveal_sprites.py        (needs Pillow and shapely)
"""
import math
import os
import random

from PIL import Image, ImageChops, ImageDraw, ImageFilter
from shapely.geometry import Point, Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Mutant_Reveal", "2_Sprites")
SS = 3  # supersampling
INK = (28, 15, 71, 255)  # #1C0F47, the logo's navy


def canvas(w, h):
    return Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))


def down(im):
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS)


def save(im, name):
    im.save(os.path.join(OUT, name + ".png"), optimize=True)
    print("wrote", name, im.size)


def alpha_white(alpha):
    """A white image whose alpha is the given L image."""
    im = Image.new("RGBA", alpha.size, (255, 255, 255, 0))
    im.putalpha(alpha)
    return im


def radial(size, fn):
    """L image whose value is fn(r) with r = 0 at the centre and 1 at the edge."""
    a = Image.new("L", (size, size))
    px = a.load()
    c = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            r = math.hypot(x - c, y - c) / c
            px[x, y] = max(0, min(255, int(255 * fn(r))))
    return a


# ---------------------------------------------------------------- soft light
def glow():
    save(alpha_white(radial(512, lambda r: math.exp(-(r * 2.3) ** 2) if r < 1 else 0)), "Glow")


def rays(n=16, size=1024):
    im = canvas(size, size)
    d = ImageDraw.Draw(im)
    c = size * SS / 2
    R = c * 1.0
    for k in range(n):
        a0 = (k / n) * 2 * math.pi
        half = math.pi / n * 0.55
        d.polygon([(c, c), (c + R * math.cos(a0 - half), c + R * math.sin(a0 - half)),
                   (c + R * math.cos(a0 + half), c + R * math.sin(a0 + half))], fill=(255, 255, 255, 255))
    im = down(im).filter(ImageFilter.GaussianBlur(3))
    fade = radial(size, lambda r: max(0.0, 1 - r) ** 1.3 * min(1.0, r * 6))
    a = ImageChops.multiply(im.getchannel("A"), fade)
    save(alpha_white(a), "Rays")


def beam():
    """A vertical pillar of light (the tunnel's gate beams)."""
    w, h = 256, 1024
    a = Image.new("L", (w, h))
    px = a.load()
    for y in range(h):
        v = min(1.0, (h - y) / (h * 0.15)) * (0.55 + 0.45 * (y / h))
        for x in range(w):
            u = abs(x - (w - 1) / 2) / ((w - 1) / 2)
            core = math.exp(-(u * 7) ** 2)
            soft = math.exp(-(u * 2.2) ** 2) * 0.55
            px[x, y] = int(255 * min(1.0, (core + soft)) * v)
    save(alpha_white(a), "Beam")


def line_glow():
    """The thin vertical line the blackout ring stretches into."""
    w, h = 96, 1024
    a = Image.new("L", (w, h))
    px = a.load()
    for y in range(h):
        v = math.sin(math.pi * y / (h - 1)) ** 0.6
        for x in range(w):
            u = abs(x - (w - 1) / 2) / ((w - 1) / 2)
            px[x, y] = int(255 * v * min(1.0, math.exp(-(u * 9) ** 2) + 0.45 * math.exp(-(u * 2.5) ** 2)))
    save(alpha_white(a), "Line_Glow")


def vignette():
    size = 1024
    save(alpha_white(radial(size, lambda r: max(0.0, min(1.0, (r - 0.62) / 0.55)) ** 1.6)), "Vignette")


# ---------------------------------------------------------------- rings
def ring(name, width, soft, size=512):
    """width and soft are fractions of the radius."""
    r0 = 1 - width - soft

    def f(r):
        if r > 1:
            return 0
        if r < r0 - soft:
            return 0
        if r < r0:
            return (r - (r0 - soft)) / soft
        if r < 1 - soft:
            return 1
        return (1 - r) / soft
    save(alpha_white(radial(size, f)), name)


def ring_shock():
    """A shockwave: bright outer edge fading toward the centre."""
    save(alpha_white(radial(512, lambda r: 0 if r > 1 else (min(1, (1 - r) / 0.03) * (r ** 6)))), "Ring_Shock")


def ring_dashed(size=1024, segments=18):
    im = canvas(size, size)
    d = ImageDraw.Draw(im)
    c = size * SS / 2
    R, w = c * 0.9, c * 0.07
    for k in range(segments):
        a0 = k / segments * 360
        d.arc([c - R, c - R, c + R, c + R], a0 + 3, a0 + 360 / segments - 6, fill=(255, 255, 255, 255), width=int(w))
    R2 = c * 0.78
    for k in range(segments * 2):
        a = (k + 0.5) / (segments * 2) * 2 * math.pi
        x, y = c + R2 * math.cos(a), c + R2 * math.sin(a)
        rr = w * 0.28
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 200))
    save(down(im), "Ring_Dashed")


# ---------------------------------------------------------------- shapes
def star_poly(cx, cy, r, inner=0.0, n=4, steps=14):
    pts = []
    for k in range(n):
        a = k * 2 * math.pi / n - math.pi / 2
        b = (k + 1) * 2 * math.pi / n - math.pi / 2
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        nxt = (cx + r * math.cos(b), cy + r * math.sin(b))
        ctrl = (cx + inner * r * math.cos((a + b) / 2), cy + inner * r * math.sin((a + b) / 2))
        for i in range(steps):
            t = i / steps
            m = 1 - t
            pts.append((m * m * tip[0] + 2 * m * t * ctrl[0] + t * t * nxt[0],
                        m * m * tip[1] + 2 * m * t * ctrl[1] + t * t * nxt[1]))
    return pts


def sparkle():
    size = 256
    im = canvas(size, size)
    d = ImageDraw.Draw(im)
    c = size * SS / 2
    d.polygon(star_poly(c, c, c * 0.92, 0.12), fill=(255, 255, 255, 255))
    im = down(im)
    g = alpha_white(radial(size, lambda r: math.exp(-(r * 3.2) ** 2) * 0.8))
    g.alpha_composite(im)
    save(g, "Sparkle")


def bolt(seed, w=256, h=1024):
    """Lightning: Bolt_<n>_Glow (tint it) and Bolt_<n>_Core (keep colour, white)."""
    rng = random.Random(seed)
    pts = [(w / 2, 0.0), (w / 2, float(h))]
    for _ in range(6):
        new = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            new.append((x0, y0))
            off = (y1 - y0) * 0.35 * rng.uniform(-1, 1)
            new.append(((x0 + x1) / 2 + off, (y0 + y1) / 2))
        new.append(pts[-1])
        pts = new
    pts = [(min(w * 0.85, max(w * 0.15, x)), y) for x, y in pts]
    branches = []
    for _ in range(3):
        i = rng.randrange(len(pts) // 5, len(pts) * 3 // 4)
        x, y = pts[i]
        br = [(x, y)]
        dx = rng.choice((-1, 1))
        for k in range(8):
            x += dx * rng.uniform(4, 14)
            y += rng.uniform(10, 22)
            br.append((min(w - 4, max(4, x)), y))
        branches.append(br)
    core = canvas(w, h)
    d = ImageDraw.Draw(core)
    S = SS
    d.line([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 255), width=7 * S, joint="curve")
    for br in branches:
        d.line([(x * S, y * S) for x, y in br], fill=(255, 255, 255, 255), width=3 * S, joint="curve")
    core = down(core)
    a = core.getchannel("A")
    glow_a = ImageChops.lighter(a.filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, v * 3)),
                                a.filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(255, v * 2)))
    save(alpha_white(glow_a), "Bolt_%d_Glow" % seed)
    save(core, "Bolt_%d_Core" % seed)


def gate(size=1024):
    """The tunnel gate: a rounded arch, neon frame with soft glow (tint it)."""
    W, H = size, size
    im = canvas(W, H)
    d = ImageDraw.Draw(im)
    S = SS
    t = 46 * S
    x0, x1, y0, y1 = 150 * S, (W - 150) * S, 170 * S, (H - 40) * S
    r = (x1 - x0) / 2
    d.rounded_rectangle([x0, y0, x1, y1 + r], radius=int(r), outline=(255, 255, 255, 255), width=t)
    d.rectangle([x0 - t, y1, x1 + t, y1 + r + t], fill=(0, 0, 0, 0))
    # studs along the arch
    cx, cy = (x0 + x1) / 2, y0 + r
    for k in range(9):
        a = math.pi + k / 8 * math.pi
        x, y = cx + (r + t * 0.0) * math.cos(a), cy + (r + t * 0.0) * math.sin(a)
        rr = t * 0.32
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(0, 0, 0, 0))
    frame = down(im)
    a = frame.getchannel("A")
    g = a.filter(ImageFilter.GaussianBlur(22)).point(lambda v: min(255, int(v * 1.6)))
    out = alpha_white(ImageChops.lighter(a, g))
    save(out, "Gate")


def puff():
    size = 256
    rng = random.Random(4)
    im = canvas(size, size)
    d = ImageDraw.Draw(im)
    S = SS
    blobs = [(128, 140, 70)] + [(128 + 70 * math.cos(a), 140 + 50 * math.sin(a), rng.uniform(42, 56))
                                for a in [k * math.pi / 3.5 for k in range(7)]]
    for x, y, r in blobs:
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=(196, 200, 214, 255))
    for x, y, r in blobs:
        r2 = r * 0.82
        d.ellipse([(x - r2 - r * 0.12) * S, (y - r2 - r * 0.2) * S, (x + r2 - r * 0.12) * S, (y + r2 - r * 0.2) * S],
                  fill=(255, 255, 255, 255))
    save(down(im), "Puff")


def shards():
    rng = random.Random(9)
    for n in range(1, 5):
        size = 160
        im = canvas(size, size)
        d = ImageDraw.Draw(im)
        S = SS
        k = rng.randint(4, 6)
        pts = []
        for i in range(k):
            a = i / k * 2 * math.pi + rng.uniform(-0.3, 0.3)
            r = rng.uniform(40, 70)
            pts.append((80 + r * math.cos(a), 80 + r * math.sin(a) * 0.8))
        sp = [(x * S, y * S) for x, y in pts]
        d.polygon(sp, fill=(255, 255, 255, 255), outline=INK, width=7 * S)
        inner = Polygon(pts).buffer(-12)
        if not inner.is_empty:
            ip = [(x * S, y * S + 8 * S) for x, y in inner.exterior.coords]
            d.polygon(ip, fill=(214, 216, 228, 255))
        save(down(im), "Shard_%d" % n)


def confetti():
    shapes = {
        "Confetti_Rect": lambda d, S: d.rounded_rectangle([18 * S, 6 * S, 46 * S, 58 * S], 5 * S, fill="white"),
        "Confetti_Circle": lambda d, S: d.ellipse([12 * S, 12 * S, 52 * S, 52 * S], fill="white"),
        "Confetti_Star": lambda d, S: d.polygon(_star5(32 * S, 32 * S, 30 * S), fill="white"),
    }
    for name, fn in shapes.items():
        im = canvas(64, 64)
        fn(ImageDraw.Draw(im), SS)
        save(down(im), name)


def _star5(cx, cy, r):
    pts = []
    for k in range(10):
        a = k * math.pi / 5 - math.pi / 2
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def speed_line():
    w, h = 48, 512
    a = Image.new("L", (w, h))
    px = a.load()
    for y in range(h):
        v = (y / h) ** 1.5
        for x in range(w):
            u = abs(x - (w - 1) / 2) / ((w - 1) / 2)
            px[x, y] = int(255 * v * max(0.0, 1 - u * (1.4 - 0.4 * y / h)) ** 1.5)
    save(alpha_white(a), "SpeedLine")


# ---------------------------------------------------------------- the egg
def egg():
    """Egg_Fill (grey shading, tint with the egg colour), Egg_Spots (tint with a second colour),
    Egg_Line (keep colour: navy outline and white shine), Egg_Crack_1..3 (keep colour)."""
    W, H = 512, 640
    S = SS
    cx, cy = W / 2, H * 0.55
    pts = []
    for i in range(240):
        a = i / 240 * 2 * math.pi
        ry = H * 0.43
        rx = W * 0.38 * (0.84 if math.sin(a) < 0 else 1.0) ** abs(math.sin(a))
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a) * (1.06 if math.sin(a) < 0 else 0.88)))
    shape = Polygon(pts)
    sp = [(x * S, y * S) for x, y in pts]

    fill = canvas(W, H)
    d = ImageDraw.Draw(fill)
    d.polygon(sp, fill=(255, 255, 255, 255))
    a = fill.getchannel("A")
    shade = Image.new("L", fill.size, 255)
    spx = shade.load()
    for y in range(0, fill.height, 2):
        for x in range(0, fill.width, 2):
            u = (x / S - cx) / (W * 0.38)
            v = (y / S - cy) / (H * 0.43)
            light = 1 - 0.38 * max(0.0, min(1.0, (u * 0.55 + v * 0.85 + 0.35)))
            val = int(255 * max(0.55, light))
            spx[x, y] = val
            if x + 1 < fill.width:
                spx[x + 1, y] = val
            if y + 1 < fill.height:
                spx[x, y + 1] = val
                if x + 1 < fill.width:
                    spx[x + 1, y + 1] = val
    fill = Image.merge("RGBA", (shade, shade, shade, a))
    fill_im = down(fill)
    save(fill_im, "Egg_Fill")

    rng = random.Random(3)
    spots = canvas(W, H)
    d = ImageDraw.Draw(spots)
    placed = []
    for _ in range(400):
        if len(placed) >= 9:
            break
        x, y = rng.uniform(cx - 150, cx + 150), rng.uniform(cy - 210, cy + 200)
        r = rng.uniform(22, 46)
        c = Point(x, y).buffer(r)
        if shape.buffer(-16).contains(c) and all(c.distance(p) > 18 for p in placed):
            placed.append(c)
            d.ellipse([(x - r) * S, (y - r * 0.85) * S, (x + r) * S, (y + r * 0.85) * S], fill=(255, 255, 255, 255))
            d.ellipse([(x - r * 0.45) * S, (y - r * 0.55) * S, (x - r * 0.05) * S, (y - r * 0.2) * S],
                      fill=(255, 255, 255, 0))
    spots_im = down(spots)
    save(spots_im, "Egg_Spots")

    line = canvas(W, H)
    d = ImageDraw.Draw(line)
    d.line(sp + [sp[0]], fill=INK, width=14 * S, joint="curve")
    # shine
    sh = []
    for i in range(30):
        a = math.radians(200 + i * 2.2)
        sh.append(((cx + W * 0.27 * math.cos(a)) * S, (cy - 40 + H * 0.3 * math.sin(a)) * S))
    d.line(sh, fill=(255, 255, 255, 230), width=22 * S, joint="curve")
    d.ellipse([(cx - 118) * S, (cy - 236) * S, (cx - 96) * S, (cy - 214) * S], fill=(255, 255, 255, 230))
    line_im = down(line)
    save(line_im, "Egg_Line")
    egg_halves(fill_im, spots_im, line_im, cx, cy, W, H)

    # cracks, growing in three steps
    crack_paths = [
        [(cx - 30, cy - 120), (cx - 6, cy - 90), (cx - 28, cy - 60), (cx + 4, cy - 30)],
        [(cx + 4, cy - 30), (cx - 14, cy + 6), (cx + 22, cy + 30), (cx + 2, cy + 64), (cx + 34, cy + 96)],
        [(cx - 6, cy - 90), (cx + 40, cy - 104), (cx + 62, cy - 80), (cx + 100, cy - 92)],
        [(cx - 14, cy + 6), (cx - 62, cy + 18), (cx - 84, cy - 6), (cx - 126, cy + 8)],
        [(cx + 22, cy + 30), (cx + 70, cy + 22), (cx + 96, cy + 46), (cx + 132, cy + 36)],
    ]
    steps = {1: crack_paths[:1], 2: crack_paths[:3], 3: crack_paths}
    for n, paths in steps.items():
        im = canvas(W, H)
        d = ImageDraw.Draw(im)
        for p in paths:
            d.line([(x * S, y * S) for x, y in p], fill=INK, width=15 * S, joint="curve")
            d.line([(x * S + 3 * S, y * S + 4 * S) for x, y in p], fill=(255, 255, 255, 160), width=4 * S,
                   joint="curve")
        save(down(im), "Egg_Crack_%d" % n)


def egg_halves(fill, spots, line, cx, cy, W, H):
    """The egg cut along a zigzag into a cap (Egg_Top_*) and a bottom shell (Egg_Bottom_*), for the pop:
    the cap flies off and the mutant jumps out of the bottom. Same tinting rules as the whole egg."""
    zig = []
    x, k = 0.0, 0
    while x <= W:
        zig.append((x, cy - 70 + (18 if k % 2 else -18)))
        x += 36
        k += 1
    top = Polygon([(0, -10)] + zig + [(W, -10)])
    bot = Polygon([(0, H + 10)] + zig + [(W, H + 10)])
    for name, poly in (("Top", top), ("Bottom", bot)):
        m = Image.new("L", (W * SS, H * SS), 0)
        ImageDraw.Draw(m).polygon([(x * SS, y * SS) for x, y in poly.exterior.coords], fill=255)
        m = m.resize((W, H), Image.LANCZOS)
        for layer, lname in ((fill, "Fill"), (spots, "Spots")):
            im = layer.copy()
            im.putalpha(ImageChops.multiply(layer.getchannel("A"), m))
            save(im, "Egg_%s_%s" % (name, lname))
        # the outline, plus the jagged edge along the cut (only where the egg is)
        edge = canvas(W, H)
        ImageDraw.Draw(edge).line([(x * SS, y * SS) for x, y in zig], fill=INK, width=12 * SS, joint="curve")
        edge = down(edge)
        edge.putalpha(ImageChops.multiply(edge.getchannel("A"), fill.getchannel("A").point(lambda v: 255 if v > 128 else 0)))
        ln = line.copy()
        ln.putalpha(ImageChops.multiply(line.getchannel("A"), m))
        ln.alpha_composite(edge)
        save(ln, "Egg_%s_Line" % name)


# ---------------------------------------------------------------- showcase pieces
def pedestal(w=1024, h=420):
    """A round stage the egg and the mutant stand on (tint it). Light grey top, darker side, navy outline."""
    S = SS
    im = canvas(w, h)
    d = ImageDraw.Draw(im)
    cx, top_y, rx, ry, depth = w / 2, 150, 470, 120, 120
    # side (a cylinder band) then the top face
    d.rectangle([(cx - rx) * S, top_y * S, (cx + rx) * S, (top_y + depth) * S], fill=(150, 154, 170, 255))
    d.ellipse([(cx - rx) * S, (top_y + depth - ry) * S, (cx + rx) * S, (top_y + depth + ry) * S], fill=(150, 154, 170, 255))
    d.ellipse([(cx - rx) * S, (top_y - ry) * S, (cx + rx) * S, (top_y + ry) * S], fill=(236, 238, 246, 255))
    d.ellipse([(cx - rx * 0.78) * S, (top_y - ry * 0.78) * S, (cx + rx * 0.78) * S, (top_y + ry * 0.78) * S], fill=(250, 251, 255, 255))
    d.ellipse([(cx - rx * 0.78) * S, (top_y - ry * 0.78) * S, (cx + rx * 0.78) * S, (top_y + ry * 0.78) * S],
              outline=(206, 210, 224, 255), width=8 * S)
    im = down(im)
    # outline around the whole silhouette and along the top edge
    a = im.getchannel("A")
    ol = a.filter(ImageFilter.MaxFilter(9))
    out = Image.new("RGBA", im.size, INK[:3] + (0,))
    out.putalpha(ol)
    out.alpha_composite(im)
    d2 = ImageDraw.Draw(out)
    d2.arc([cx - rx, top_y - ry, cx + rx, top_y + ry], 0, 180, fill=INK, width=5)
    save(out, "Pedestal")


def sunburst(size=1024, n=20):
    """Wide alternating wedges, soft at the rim: the turning burst behind reveals (tint it)."""
    im = canvas(size, size)
    d = ImageDraw.Draw(im)
    c = size * SS / 2
    R = c * 1.0
    for k in range(n):
        a0, a1 = k * 2 * math.pi / n, (k + 0.5) * 2 * math.pi / n
        pts = [(c, c)] + [(c + R * math.cos(a0 + (a1 - a0) * i / 8), c + R * math.sin(a0 + (a1 - a0) * i / 8)) for i in range(9)]
        d.polygon(pts, fill=(255, 255, 255, 255))
    im = down(im).filter(ImageFilter.GaussianBlur(1.5))
    fade = radial(size, lambda r: max(0.0, 1 - r) ** 0.9 * min(1.0, r * 4))
    save(alpha_white(ImageChops.multiply(im.getchannel("A"), fade)), "Sunburst")


def crack_beam(w=128, h=1024):
    """A beam of light shooting out of a crack. Its origin is the bottom centre (tint it)."""
    a = Image.new("L", (w, h))
    px = a.load()
    for y in range(h):
        t = (h - 1 - y) / (h - 1)          # 0 at the crack, 1 at the far end
        half = 0.18 + 0.82 * t ** 0.55     # widens as it goes
        v = (1 - t) ** 0.85 * min(1.0, t * 30 + 0.2)
        for x in range(w):
            u = abs(x - (w - 1) / 2) / ((w - 1) / 2) / half
            px[x, y] = int(255 * v * max(0.0, 1 - u) ** 1.4) if u < 1 else 0
    save(alpha_white(a), "Crack_Beam")


def ribbon(w=1024, h=240):
    """The banner behind the rarity title (tint it): a light band with folded, notched tails."""
    S = SS
    im = canvas(w, h)
    d = ImageDraw.Draw(im)
    band = [(150, 40), (w - 150, 40), (w - 150, 170), (150, 170)]
    tails = [[(30, 80), (170, 80), (170, 210), (30, 210), (80, 145)],
             [(w - 30, 80), (w - 170, 80), (w - 170, 210), (w - 30, 210), (w - 80, 145)]]
    folds = [[(150, 170), (170, 210), (170, 170)], [(w - 150, 170), (w - 170, 210), (w - 170, 170)]]
    for t in tails:
        d.polygon([(x * S, y * S) for x, y in t], fill=(176, 180, 196, 255), outline=INK, width=8 * S)
    for f in folds:
        d.polygon([(x * S, y * S) for x, y in f], fill=(110, 114, 132, 255), outline=INK, width=6 * S)
    d.rounded_rectangle([150 * S, 40 * S, (w - 150) * S, 170 * S], 14 * S, fill=(240, 242, 250, 255), outline=INK, width=8 * S)
    d.rectangle([162 * S, 52 * S, (w - 162) * S, 74 * S], fill=(255, 255, 255, 255))
    save(down(im), "Ribbon")


def main():
    os.makedirs(OUT, exist_ok=True)
    glow()
    rays()
    beam()
    line_glow()
    vignette()
    ring("Ring", 0.06, 0.02)
    ring("Ring_Thick", 0.16, 0.05)
    ring_shock()
    ring_dashed()
    sparkle()
    for s in (1, 2, 3):
        bolt(s)
    gate()
    puff()
    shards()
    confetti()
    speed_line()
    egg()
    pedestal()
    sunburst()
    crack_beam()
    ribbon()


if __name__ == "__main__":
    main()
