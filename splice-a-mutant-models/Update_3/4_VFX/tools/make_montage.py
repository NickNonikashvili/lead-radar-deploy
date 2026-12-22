"""2D mock-up montage of the 20 Essence abilities, made only from this pack's textures, mesh renders and icons.

    python3 make_montage.py            -> ../previews/VFX_Montage.mp4 (1280x720, 30 fps, H.264)
    python3 make_montage.py Fire_3     -> one ability, plus a still at ../previews/_mock_Fire_3.png

It is a side-on 2.5D mock (flat ground things are squashed), not the real 3D effect. It shows the look: which
textures, colours, timing and rough sizes. Speeds are slowed so the eye can follow.
"""
import json
import math
import os
import random
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
TEX = os.path.join(ROOT, "textures")
PREV = os.path.join(ROOT, "previews")
FONTS = os.path.normpath(os.path.join(ROOT, "..", "..", "blender", "fonts"))
NUNITO = os.path.normpath(os.path.join(ROOT, "..", "..", "Update_v0.6", "4_UI", "html", "fonts", "Nunito.ttf"))
W, H, FPS = 1280, 720, 30
DUR = 2.6
GROUND = 560
FLAT = 0.36

FIRE = ["#FFF1B0", "#FFD23F", "#FF7A1A", "#C2260B"]
LIGHT = ["#FFFFFF", "#FFE83D", "#7FDBFF"]
WATER = ["#FFFFFF", "#BDF4FF", "#3DA9FF", "#1F6FD0"]
ACID = ["#E2FFB0", "#86FF3D", "#3FA81E", "#0E4A2B"]
ESS = {"Fire": "#FF7A1A", "Lightning": "#FFE83D", "Water": "#3DA9FF", "Acid": "#86FF3D"}


def hx(c):
    c = c.lstrip("#")
    return np.array([int(c[i:i + 2], 16) / 255.0 for i in (0, 2, 4)], np.float32)


def font(size, title=False):
    p = os.path.join(FONTS, "TitanOne-Regular.ttf") if title else NUNITO
    try:
        f = ImageFont.truetype(p, size)
        if not title:
            try:
                f.set_variation_by_axes([800])
            except Exception:
                pass
        return f
    except Exception:
        return ImageFont.load_default()


def lerp_seq(seq, t):
    if not isinstance(seq, (list, tuple)):
        return seq
    if t <= seq[0][0]:
        return seq[0][1]
    for (t0, v0), (t1, v1) in zip(seq, seq[1:]):
        if t <= t1:
            k = (t - t0) / max(1e-6, t1 - t0)
            if isinstance(v0, np.ndarray):
                return v0 * (1 - k) + v1 * k
            return v0 + (v1 - v0) * k
    return seq[-1][1]


# ------------------------------------------------------------------ textures and sprite cache
class Tex:
    def __init__(self, name, grid=1):
        im = Image.open(os.path.join(TEX, name + ".png")).convert("RGBA")
        self.name, self.grid = name, grid
        if grid == 1:
            self.frames = [im]
        else:
            cw, ch = im.width // grid, im.height // grid
            self.frames = [im.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)) for r in range(grid) for c in range(grid)]


TEXES = {}


def tex(name):
    if name not in TEXES:
        TEXES[name] = Tex(name, 4 if "_4x4" in name else 1)
    return TEXES[name]


def img_tex(path, key, crop_alpha=True):
    if key not in TEXES:
        im = Image.open(path).convert("RGBA")
        if crop_alpha:
            a = np.array(im)[..., 3]
            a = np.where(a > 200, a, 0).astype(np.uint8)
            arr = np.array(im)
            arr[..., 3] = a
            im = Image.fromarray(arr)
            bb = im.getbbox()
            if bb:
                im = im.crop(bb)
        t = Tex.__new__(Tex)
        t.name, t.grid, t.frames = key, 1, [im]
        TEXES[key] = t
    return TEXES[key]


CACHE = {}


def sprite(t, frame, w, h, rot):
    w = max(2, int(round(w / 3.0)) * 3)
    h = max(2, int(round(h / 3.0)) * 3)
    rot = int(round(rot / 8.0)) * 8 % 360
    key = (t.name, frame, w, h, rot)
    s = CACHE.get(key)
    if s is None:
        if len(CACHE) > 5000:
            CACHE.clear()
        im = t.frames[frame % len(t.frames)].resize((w, h), Image.BILINEAR)
        if rot:
            im = im.rotate(rot, resample=Image.BILINEAR, expand=True)
        s = np.asarray(im, dtype=np.uint8)
        CACHE[key] = s
    return s


def composite(canvas, spr, cx, cy, color, alpha, light):
    h, w = spr.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    x1, y1 = x0 + w, y0 + h
    sx0, sy0 = max(0, -x0), max(0, -y0)
    x0c, y0c, x1c, y1c = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x0c >= x1c or y0c >= y1c or alpha <= 0.003:
        return
    s = spr[sy0:sy0 + (y1c - y0c), sx0:sx0 + (x1c - x0c)].astype(np.float32) / 255.0
    rgb = s[..., :3] * color
    a = (s[..., 3] * alpha)[..., None]
    reg = canvas[y0c:y1c, x0c:x1c]
    if light >= 0.99:
        reg += rgb * a
    elif light <= 0.01:
        reg *= (1 - a)
        reg += rgb * a
    else:
        reg *= (1 - a * (1 - light))
        reg += rgb * a * (1 + light * 0.4)


# ------------------------------------------------------------------ particles
class P:
    __slots__ = ("x", "y", "vx", "vy", "ax", "ay", "drag", "life", "age", "size", "tr", "col", "tex", "mode", "fps",
                 "rot", "rs", "light", "flat", "vpar", "frame0", "squash", "follow")


PARTS = []


def emit(texname, x, y, n=1, life=(0.5, 0.5), speed=(0, 0), angle=(0, 360), size=((0, 20), (1, 20)),
         tr=((0, 0), (1, 1)), col="#FFFFFF", light=1.0, accel=(0, 0), drag=0.0, rot=(0, 360), rs=(0, 0),
         mode="oneshot", fps=24, flat=False, vpar=False, spread_xy=(0, 0), squash=1.0, follow=None):
    t = tex(texname) if isinstance(texname, str) else texname
    cols = col if isinstance(col, list) else [(0, col), (1, col)]
    cols = [(a, hx(c)) for a, c in cols]
    for _ in range(int(n)):
        p = P()
        a = math.radians(random.uniform(*angle))
        sp = random.uniform(*speed)
        p.x = x + random.uniform(-spread_xy[0], spread_xy[0])
        p.y = y + random.uniform(-spread_xy[1], spread_xy[1])
        p.vx, p.vy = math.cos(a) * sp, -math.sin(a) * sp
        p.ax, p.ay = accel
        p.drag = drag
        p.life = random.uniform(*life)
        p.age = 0.0
        p.size = size
        p.tr = tr
        p.col = cols
        p.tex = t
        p.mode = mode
        p.fps = fps
        p.rot = random.uniform(*rot)
        p.rs = random.uniform(*rs)
        p.light = light
        p.flat = flat
        p.vpar = vpar
        p.frame0 = random.randrange(16)
        p.squash = squash
        p.follow = follow
        PARTS.append(p)


def step(dt):
    keep = []
    for p in PARTS:
        p.age += dt
        if p.age >= p.life:
            continue
        p.vx += p.ax * dt
        p.vy += p.ay * dt
        if p.drag:
            k = math.exp(-p.drag * dt)
            p.vx *= k
            p.vy *= k
        p.x += p.vx * dt
        p.y += p.vy * dt
        p.rot += p.rs * dt
        keep.append(p)
    PARTS[:] = keep


def draw_parts(canvas, layer_filter=None):
    for p in PARTS:
        k = p.age / p.life
        size = lerp_seq(p.size, k)
        a = 1 - lerp_seq(p.tr, k)
        col = lerp_seq(p.col, k)
        g = p.tex.grid
        if g == 1:
            fr = 0
        elif p.mode == "oneshot":
            fr = min(15, int(k * 16))
        elif p.mode == "random":
            fr = (p.frame0 + int(p.age * p.fps)) % 16 if p.age * p.fps >= 1 else p.frame0
        else:
            fr = (p.frame0 + int(p.age * p.fps)) % 16
        x, y = p.x, p.y
        if p.follow is not None:
            fx_, fy_ = p.follow()
            x, y = x + fx_, y + fy_
        w = hgt = size
        rot = p.rot
        if p.vpar:
            rot = math.degrees(math.atan2(-p.vx, -p.vy))
            hgt = size
            w = size
        if p.squash != 1.0:
            hgt = size * p.squash
        if p.flat:
            hgt = size * FLAT
            spr = sprite(p.tex, fr, w, size, rot)
            spr = flat_sprite(spr, hgt)
        else:
            spr = sprite(p.tex, fr, w, hgt, rot)
        composite(canvas, spr, x, y, col, a, p.light)


FLATC = {}


def flat_sprite(spr, hgt):
    key = (id(spr), int(hgt))
    s = FLATC.get(key)
    if s is None:
        if len(FLATC) > 2000:
            FLATC.clear()
        im = Image.fromarray(spr).resize((spr.shape[1], max(2, int(hgt))), Image.BILINEAR)
        s = np.asarray(im)
        FLATC[key] = s
    return s


# ------------------------------------------------------------------ beams
def beam(canvas, pts, texname, w0, w1, col, light=1.0, alpha=1.0, uoff=0.0, urep=1.0, w_fn=None):
    """Draw a texture strip along a polyline. The texture's X runs along the beam."""
    t = tex(texname)
    im = t.frames[0]
    tw, th = im.size
    lens = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    total = sum(lens) or 1
    acc = 0.0
    c = hx(col) if isinstance(col, str) else col
    for (a, b), L in zip(zip(pts, pts[1:]), lens):
        if L < 1:
            continue
        u0, u1 = acc / total, (acc + L) / total
        acc += L
        wa = w0 + (w1 - w0) * (u0 + u1) / 2
        if w_fn:
            wa *= w_fn((u0 + u1) / 2)
        su0 = (u0 * urep + uoff) % 1.0
        px0 = int(su0 * tw)
        pw = max(2, int((u1 - u0) * urep * tw))
        strip = tiled(t, px0 + pw).crop((px0, 0, px0 + pw, th))
        seg = strip.resize((max(2, int(L + 2)), max(2, int(wa))), Image.BILINEAR)
        ang = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))
        seg = seg.rotate(ang, resample=Image.BILINEAR, expand=True)
        composite(canvas, np.asarray(seg), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, c, alpha, light)


TILED = {}


def tiled(t, width):
    """The texture repeated along X until it is at least `width` px wide."""
    im = t.frames[0]
    n = int(math.ceil(width / im.width)) + 1
    key = (t.name, n)
    if key not in TILED:
        out = Image.new("RGBA", (im.width * n, im.height))
        for i in range(n):
            out.paste(im, (i * im.width, 0))
        TILED[key] = out
    return TILED[key]


def bezier(p0, p1, p2, n=16):
    out = []
    for i in range(n + 1):
        t = i / n
        out.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                    (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
    return out


# ------------------------------------------------------------------ scene
def make_background():
    yy = np.linspace(0, 1, H)[:, None]
    sky_top, sky_bot = hx("#151826"), hx("#2A3046")
    bg = np.zeros((H, W, 3), np.float32)
    hor = 330
    for i in range(H):
        if i < hor:
            k = i / hor
            bg[i] = sky_top * (1 - k) + sky_bot * k
        else:
            k = (i - hor) / (H - hor)
            bg[i] = hx("#3A4152") * (1 - k) + hx("#262B38") * k
    im = Image.fromarray((bg * 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    vp = (W / 2, hor - 260)
    for gx in range(-30, 31):
        x = W / 2 + gx * 70
        d.line([(vp[0] + (x - vp[0]) * (hor - vp[1]) / (H - vp[1]) * 1.0, hor), (x, H)], fill=(255, 255, 255, 12), width=1)
    yv = hor
    k = 1.0
    while yv < H:
        d.line([(0, yv), (W, yv)], fill=(255, 255, 255, 12), width=1)
        k *= 1.28
        yv += 6 * k
    d.line([(0, hor), (W, hor)], fill=(255, 255, 255, 30), width=2)
    # far hills
    rng = random.Random(3)
    pts = [(0, hor)]
    for x in range(0, W + 80, 80):
        pts.append((x, hor - rng.uniform(20, 70)))
    pts.append((W, hor))
    d.polygon(pts, fill=(32, 36, 54, 255))
    return np.asarray(im, np.float32) / 255.0


def make_caster():
    s = 4
    im = Image.new("RGBA", (90 * s, 150 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ol = (20, 18, 28, 255)
    body = (70, 92, 130, 255)
    # legs
    d.rounded_rectangle((28 * s, 98 * s, 42 * s, 148 * s), 6 * s, fill=body, outline=ol, width=3 * s)
    d.rounded_rectangle((48 * s, 98 * s, 62 * s, 148 * s), 6 * s, fill=body, outline=ol, width=3 * s)
    # torso
    d.rounded_rectangle((22 * s, 50 * s, 68 * s, 108 * s), 14 * s, fill=(88, 118, 168, 255), outline=ol, width=3 * s)
    # arm reaching forward
    d.rounded_rectangle((52 * s, 60 * s, 88 * s, 74 * s), 7 * s, fill=(88, 118, 168, 255), outline=ol, width=3 * s)
    # head
    d.ellipse((24 * s, 8 * s, 66 * s, 52 * s), fill=(236, 200, 160, 255), outline=ol, width=3 * s)
    d.ellipse((50 * s, 24 * s, 56 * s, 32 * s), fill=ol)
    im = im.resize((90, 150), Image.LANCZOS)
    return im


def make_dummy():
    s = 4
    im = Image.new("RGBA", (80 * s, 140 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ol = (20, 18, 28, 255)
    d.rectangle((36 * s, 80 * s, 44 * s, 138 * s), fill=(110, 78, 50, 255), outline=ol, width=3 * s)
    d.ellipse((8 * s, 20 * s, 72 * s, 100 * s), fill=(200, 168, 110, 255), outline=ol, width=3 * s)
    d.ellipse((22 * s, 38 * s, 58 * s, 82 * s), outline=(200, 60, 50, 255), width=5 * s)
    d.ellipse((34 * s, 52 * s, 46 * s, 68 * s), fill=(200, 60, 50, 255))
    d.ellipse((24 * s, 2 * s, 56 * s, 30 * s), fill=(200, 168, 110, 255), outline=ol, width=3 * s)
    return im.resize((80, 140), Image.LANCZOS)


CASTER = None
DUMMY = None


def paste_rgba(canvas, im, x, y, alpha=1.0, tint=None, light=0.0):
    arr = np.asarray(im, np.float32) / 255.0
    h, w = arr.shape[:2]
    x0, y0 = int(x), int(y)
    x0c, y0c, x1c, y1c = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if x0c >= x1c or y0c >= y1c:
        return
    s = arr[y0c - y0:y1c - y0, x0c - x0:x1c - x0]
    rgb = s[..., :3] if tint is None else s[..., :3] * 0 + tint
    a = s[..., 3:4] * alpha
    reg = canvas[y0c:y1c, x0c:x1c]
    if light:
        reg += rgb * a
    else:
        reg *= 1 - a
        reg += rgb * a


def shadow(canvas, x, w, alpha=0.35):
    spr = sprite(tex("VFX_SoftGlow"), 0, w, w * 0.3, 0)
    composite(canvas, spr, x, GROUND + 2, np.zeros(3, np.float32), alpha, 0)


class Scene:
    def __init__(self, eid):
        self.eid = eid
        self.caster_x = 250.0
        self.caster_alpha = 1.0
        self.caster_glow = None
        self.targets = [[930.0, 0.0]]  # x, hit-push offset
        self.shake = 0.0
        self.under = []   # callables drawn before characters (ground decals)
        self.over = []    # callables drawn after particles

    @property
    def hand(self):
        return (self.caster_x + 40, GROUND - 82)

    def tpos(self, i=0, h=70):
        return (self.targets[i][0] + self.targets[i][1], GROUND - h)


# ------------------------------------------------------------------ helpers for the abilities
def sparks(x, y, col, n=12, sp=(250, 450), size=26, life=(0.2, 0.35), angle=(0, 360)):
    emit("VFX_SparkStreak", x, y, n, life=life, speed=sp, angle=angle, size=((0, size), (1, 4)),
         tr=((0, 0), (1, 1)), col=col, light=1, drag=6, vpar=True)


def ring(x, col, s0, s1, life=0.35, texn="VFX_Shockwave", y=GROUND):
    emit(texn, x, y, 1, life=(life, life), size=((0, s0), (1, s1)), tr=((0, 0.1), (0.7, 0.5), (1, 1)), col=col,
         light=1, rot=(0, 0), flat=True)


def glow(x, y, col, s0, s1, life=0.2, a0=0.0):
    emit("VFX_SoftGlow", x, y, 1, life=(life, life), size=((0, s0), (1, s1)), tr=((0, a0), (1, 1)), col=col, light=1,
         rot=(0, 0))


def hitstar(x, y, col, size=70):
    emit("VFX_HitStar", x, y, 1, life=(0.13, 0.13), size=((0, size * 0.6), (1, size * 1.4)),
         tr=((0, 0), (0.6, 0.2), (1, 1)), col=col, light=1)


def fireburst(x, y, n=10, s=(40, 90), sp=(120, 260)):
    emit("VFX_Fire_4x4", x, y, n, life=(0.35, 0.55), speed=sp, size=((0, s[0]), (1, s[1])), tr=((0, 0), (1, 1)),
         light=0.8, drag=5)


def smoke(x, y, n, s=(40, 110), col="#4A4552", life=(0.9, 1.3), sp=(30, 80), spread=(0, 0)):
    emit("VFX_Smoke_4x4", x, y, n, life=life, speed=sp, size=((0, s[0]), (1, s[1])), tr=((0, 0.45), (1, 1)), col=col,
         light=0, drag=2, accel=(0, -60), rs=(-30, 30), spread_xy=spread)


def decal(sc, texn, x, w, life, col, t0, alpha=0.9, y=GROUND):
    t = tex(texn)
    c = hx(col)

    def draw(canvas, now):
        k = (now - t0) / life
        if k < 0 or k > 1:
            return
        a = alpha * (1 if k < 0.7 else 1 - (k - 0.7) / 0.3) * min(1, k * 12)
        spr = sprite(t, 0, w, w, 0)
        composite(canvas, flat_sprite(spr, w * FLAT), x, y, c, a, 0.6)
    sc.under.append(draw)


def mesh_sprite(name):
    return img_tex(os.path.join(PREV, "meshes", name + ".png"), "mesh_" + name)


def draw_mesh(canvas, name, x, y, w, rot=0, alpha=1.0):
    t = mesh_sprite(name)
    fr = t.frames[0]
    h = w * fr.height / fr.width
    composite(canvas, sprite(t, 0, w, h, rot), x, y, np.ones(3, np.float32), alpha, 0)


# ------------------------------------------------------------------ the 20 abilities
# each: setup(sc) once, then frame(sc, t, dt, canvas_over_list) per frame (emit/schedule); returns nothing.
def ab_Fire_1(sc, t, dt, f):
    hx_, hy = sc.hand
    tx, ty = sc.tpos()
    t0, speed = 0.35, 900
    if f == int(0.15 * FPS):
        glow(hx_, hy, FIRE[1], 30, 80, 0.2)
    dist = tx - hx_
    t_hit = t0 + dist / speed
    if t0 <= t < t_hit:
        x = hx_ + (t - t0) * speed
        y = hy + (ty - hy) * (x - hx_) / dist
        emit("VFX_FireMask_4x4", x, y, 2, life=(0.25, 0.35), speed=(10, 40), angle=(160, 200),
             size=((0, 38), (1, 6)), tr=((0, 0.05), (1, 1)), col=[(0, FIRE[1]), (0.5, FIRE[2]), (1, FIRE[3])],
             light=0.9, mode="loop", fps=28)
        if f % 2 == 0:
            smoke(x - 10, y, 1, (14, 44), life=(0.5, 0.8))
        sc.over.append(lambda c, now, x=x, y=y: (draw_mesh(c, "Proj_Fireball", x, y, 62, 90), glow_now(c, x, y, FIRE[2], 150, 0.45)))
    if f == int(t_hit * FPS):
        fireburst(tx, ty, 12)
        sparks(tx, ty, FIRE[1], 14)
        ring(tx, FIRE[2], 30, 220)
        hitstar(tx, ty, FIRE[1])
        decal(sc, "VFX_GroundCrackGlow", tx, 150, 1.5, FIRE[2], t)
        sc.targets[0][1] = 14
        sc.shake = 3


def glow_now(c, x, y, col, size, a):
    composite(c, sprite(tex("VFX_SoftGlow"), 0, size, size, 0), x, y, hx(col), a, 1)


def ab_Fire_2(sc, t, dt, f):
    t0, t1 = 0.4, 0.75
    x0, x1 = 200.0, 760.0
    if f == 0:
        sc.caster_x = x0
        sc.path = []
    if t0 <= t <= t1 + 0.4:
        k = min(1, max(0, (t - t0) / (t1 - t0)))
        k = 1 - (1 - k) ** 2
        sc.caster_x = x0 + (x1 - x0) * k
        if t <= t1:
            sc.path.append((sc.caster_x + 10, GROUND - 70))
            if f % 2 == 0:
                emit("VFX_FireMask_4x4", sc.caster_x, GROUND - 6, 2, life=(1.2, 1.8), speed=(10, 40), angle=(80, 100), rot=(-10, 10),
                     size=((0, 56), (1, 10)), tr=((0, 0.1), (1, 1)), col=[(0, FIRE[1]), (1, FIRE[3])], light=0.9,
                     mode="loop", fps=26, spread_xy=(10, 0))
    if f == int(t0 * FPS):
        smoke(x0 + 10, GROUND - 10, 5, (30, 80))
    path = list(sc.path)
    if len(path) > 1 and t < t1 + 0.35:
        fade = 1 - max(0, t - t1) / 0.35
        sc.over.append(lambda c, now, p=[path[max(0, len(path) - 12)], path[-1]], a=fade: beam(c, p, "VFX_EnergyBeam", 20, 70,
                                                                  hx(FIRE[2]), 1, a * 0.9))
    if f > int(t1 * FPS) and f % 3 == 0 and t < 2.2:
        for (px, py) in sc.path[::6]:
            emit("VFX_FireMask_4x4", px, GROUND - 8, 1, life=(0.5, 0.8), speed=(20, 50), angle=(80, 100), rot=(-10, 10),
                 size=((0, 46), (1, 8)), tr=((0, 0.1), (1, 1)), col=[(0, FIRE[1]), (1, FIRE[3])], light=0.9,
                 mode="loop", fps=26)


def ab_Fire_3(sc, t, dt, f):
    tx = sc.targets[0][0]
    if f == 0:
        ring(tx, FIRE[2], 230, 210, 0.45, "VFX_RingThin")
        for _ in range(4):
            emit("VFX_Mote", tx + random.uniform(-90, 90), GROUND - 4, 1, life=(0.4, 0.5), speed=(20, 50),
                 angle=(85, 95), size=((0, 10), (1, 2)), col=FIRE[1], light=1)
    if 0.45 <= t < 1.1:
        emit("VFX_Fire_4x4", tx, GROUND - 10, 6, life=(0.5, 0.6), speed=(640, 820), angle=(87, 93), rot=(-8, 8),
             size=((0, 110), (1, 46)), tr=((0, 0), (0.7, 0.2), (1, 1)), light=0.9, mode="loop", fps=28,
             spread_xy=(40, 0), drag=0.6)
        sc.over.append(lambda c, now: glow_now(c, tx, GROUND - 130, FIRE[2], 320, 0.35))
    if f == int(0.45 * FPS):
        sparks(tx, GROUND - 40, FIRE[1], 20, (400, 700), 34, angle=(40, 140))
        ring(tx, FIRE[2], 60, 300, 0.45)
        decal(sc, "VFX_GroundCrackGlow", tx, 240, 2.0, FIRE[2], t)
        sc.targets[0][1] = 0
        sc.shake = 6
    if f == int(1.1 * FPS):
        smoke(tx, GROUND - 120, 6, (60, 140), spread=(60, 40))


def ab_Fire_4(sc, t, dt, f):
    hx_, hy = sc.hand
    tx, ty = sc.tpos()
    if t < 1.9 and f % 2 == 0:
        emit("VFX_FireMask_4x4", hx_, hy, 1, life=(0.25, 0.4), speed=(10, 30), angle=(60, 120), rot=(-10, 10),
             size=((0, 30), (1, 6)), tr=((0, 0), (1, 1)), col=[(0, FIRE[1]), (1, FIRE[3])], light=1, mode="loop")
    if not hasattr(sc, "balls"):
        sc.balls = []
    if 0.2 <= t < 1.6 and f % 4 == 0:
        sc.balls.append([hx_, hy + random.uniform(-14, 14), random.uniform(-10, 10)])
    nb = []
    for b in sc.balls:
        b[0] += 1100 * dt
        b[1] += (ty + b[2] - b[1]) * 0.08
        if b[0] >= tx:
            fireburst(tx, b[1], 4, (24, 60))
            sparks(tx, b[1], FIRE[1], 6, size=20)
            sc.targets[0][1] = 8
            sc.shake = 1.2
            continue
        emit("VFX_FireMask_4x4", b[0], b[1], 1, life=(0.18, 0.26), speed=(10, 30), angle=(170, 190),
             size=((0, 26), (1, 4)), tr=((0, 0.05), (1, 1)), col=[(0, FIRE[1]), (0.5, FIRE[2]), (1, FIRE[3])],
             light=0.9, mode="loop")
        sc.over.append(lambda c, now, x=b[0], y=b[1]: (draw_mesh(c, "Proj_Fireball", x, y, 30, 90),
                                                      glow_now(c, x, y, FIRE[2], 70, 0.3)))
        nb.append(b)
    sc.balls = nb


def ab_Fire_5(sc, t, dt, f):
    tx = sc.targets[0][0] - 40
    t0, t1 = 0.35, 1.25
    sx, sy = tx + 420, -160
    if f == 0:
        sc.warn = True
    if t < t1:
        a = 0.25 + 0.6 * min(1, t / t1)
        sc.under.append(lambda c, now, a=a: composite(c, flat_sprite(sprite(tex("VFX_RingThin"), 0, 520, 520, 0),
                                                                     520 * FLAT), tx, GROUND, hx(FIRE[2]), a, 1))
    if t0 <= t < t1:
        k = (t - t0) / (t1 - t0)
        k = k ** 1.6
        x, y = sx + (tx - sx) * k, sy + (GROUND - 60 - sy) * k
        emit("VFX_FireMask_4x4", x, y, 4, life=(0.35, 0.55), speed=(60, 160), angle=(0, 360),
             size=((0, 120), (1, 20)), tr=((0, 0), (1, 1)), col=[(0, FIRE[1]), (0.5, FIRE[2]), (1, FIRE[3])],
             light=1, mode="loop", spread_xy=(30, 30))
        if f % 2 == 0:
            smoke(x + 20, y - 20, 2, (60, 160), life=(0.9, 1.3))
        sc.over.append(lambda c, now, x=x, y=y, k=k: (glow_now(c, x, y, FIRE[2], 360, 0.5),
                                                     draw_mesh(c, "Proj_Meteor", x, y, 130, -35 + 90 * k)))
    if f == int(t1 * FPS):
        ring(tx, FIRE[1], 80, 900, 0.5)
        fireburst(tx, GROUND - 50, 40, (90, 220), (200, 500))
        smoke(tx, GROUND - 60, 22, (120, 280), spread=(120, 30), sp=(60, 200))
        sparks(tx, GROUND - 40, FIRE[1], 40, (600, 1000), 50, angle=(10, 170))
        decal(sc, "VFX_GroundCrackGlow", tx, 560, 3.0, FIRE[2], t)
        sc.shake = 16
        sc.targets[0][1] = 40
    if t1 < t < 2.5 and f % 2 == 0:
        emit("VFX_FireMask_4x4", tx + random.uniform(-200, 200), GROUND - 6, 1, life=(0.6, 0.9), speed=(30, 60),
             angle=(85, 95), rot=(-10, 10), size=((0, 56), (1, 10)), tr=((0, 0.1), (1, 1)), col=[(0, FIRE[1]), (1, FIRE[3])],
             light=0.9, mode="loop")
    if t1 <= t < t1 + 0.5:
        a = 1 - (t - t1) / 0.5
        sc.over.append(lambda c, now, a=a: glow_now(c, tx, GROUND - 60, FIRE[1], 700, 0.6 * a))


def bolt_pts(a, b, seed, n=9, amp=26):
    rng = random.Random(seed)
    pts = [a]
    for i in range(1, n):
        k = i / n
        x = a[0] + (b[0] - a[0]) * k
        y = a[1] + (b[1] - a[1]) * k
        dx, dy = b[1] - a[1], -(b[0] - a[0])
        L = math.hypot(dx, dy) or 1
        o = rng.uniform(-amp, amp) * math.sin(math.pi * k)
        pts.append((x + dx / L * o, y + dy / L * o))
    pts.append(b)
    return pts


def ab_Lightning_1(sc, t, dt, f):
    hx_, hy = sc.hand
    tx, ty = sc.tpos()
    t0 = 0.4
    if f == int(0.25 * FPS):
        glow(hx_, hy, LIGHT[1], 20, 70, 0.15)
    if t0 <= t < t0 + 0.24:
        k = (t - t0) / 0.24
        texn = "VFX_BoltBeam_A" if (f // 2) % 2 == 0 else "VFX_BoltBeam_B"
        sc.over.append(lambda c, now, k=k, texn=texn: (beam(c, [(hx_, hy), (tx, ty)], texn, 80 * (1 - 0.7 * k),
                                                              40 * (1 - 0.7 * k), hx(LIGHT[1]), 1, 1 - k),
                                                         beam(c, [(hx_, hy), (tx, ty)], texn, 36 * (1 - 0.7 * k),
                                                              20, np.ones(3, np.float32), 1, 1 - k)))
    if f == int(t0 * FPS):
        for _ in range(3):
            emit("VFX_Electric_4x4", tx, ty, 1, life=(0.14, 0.2), size=((0, 110), (1, 140)), tr=((0, 0), (1, 1)),
                 col=[(0, "#FFFFFF"), (1, LIGHT[2])], light=1, mode="random", fps=30, spread_xy=(20, 20))
        sparks(tx, ty, LIGHT[1], 12, (300, 520))
        hitstar(tx, ty, "#FFFFFF", 80)
        glow(tx, ty, LIGHT[2], 120, 260, 0.15)
        sc.targets[0][1] = 10
        sc.shake = 2


def ab_Lightning_2(sc, t, dt, f):
    t0 = 0.5
    x0, x1 = 230.0, 800.0
    if f == 0:
        sc.caster_x = x0
        sc.ghosts = []
    if f == int(t0 * FPS):
        glow(x0 + 40, GROUND - 70, LIGHT[1], 140, 240, 0.18)
        for _ in range(4):
            emit("VFX_Electric_4x4", x0 + 40, GROUND - 70, 1, life=(0.12, 0.2), size=((0, 100), (1, 130)),
                 col=[(0, "#FFFFFF"), (1, LIGHT[2])], light=1, mode="random", spread_xy=(20, 40))
        sc.ghosts = [(x0 + (x1 - x0) * 0.35, t0 + 0.02), (x0 + (x1 - x0) * 0.7, t0 + 0.06)]
        sc.caster_x = x1
        sc.streak = t
        glow(x1 + 40, GROUND - 70, LIGHT[1], 140, 240, 0.18)
        sc.shake = 3
    if hasattr(sc, "streak") and t - sc.streak < 0.18:
        k = (t - sc.streak) / 0.18
        sc.over.append(lambda c, now, k=k: beam(c, bolt_pts((x0 + 40, GROUND - 70), (x1 + 40, GROUND - 70), 5, 10, 20),
                                                "VFX_BoltBeam_B", 70, 70, hx(LIGHT[1]), 1, 1 - k))
    if f == int((t0 + 0.05) * FPS):
        for _ in range(4):
            emit("VFX_Electric_4x4", x1 + 40, GROUND - 70, 1, life=(0.12, 0.2), size=((0, 100), (1, 130)),
                 col=[(0, "#FFFFFF"), (1, LIGHT[2])], light=1, mode="random", spread_xy=(20, 40))
    for gx, gt in getattr(sc, "ghosts", []):
        a = 1 - (t - gt) / 0.3
        if 0 < a <= 1:
            sc.under.append(lambda c, now, gx=gx, a=a: paste_rgba(c, CASTER, gx - 45, GROUND - 150, a * 0.55,
                                                                  hx(LIGHT[1]), light=True))


def ab_Lightning_3(sc, t, dt, f):
    if f == 0:
        sc.targets = [[560.0, 0], [760.0, 0], [940.0, 0], [1120.0, 0]]
    hx_, hy = sc.hand
    pts = [(hx_, hy)] + [sc.tpos(i) for i in range(4)]
    t0 = 0.4
    for j in range(4):
        tj = t0 + j * 0.1
        if tj <= t < tj + 0.3:
            k = (t - tj) / 0.3
            a_, b_ = pts[j], pts[j + 1]
            texn = "VFX_BoltBeam_A" if (f // 2 + j) % 2 == 0 else "VFX_BoltBeam_B"
            sc.over.append(lambda c, now, a_=a_, b_=b_, k=k, texn=texn: (
                beam(c, [a_, b_], texn, 110, 90, hx(LIGHT[1]), 1, 1 - k),
                beam(c, [a_, b_], texn, 44, 36, np.ones(3, np.float32), 1, 1 - k)))
        if f == int(tj * FPS):
            x, y = pts[j + 1]
            for _ in range(2):
                emit("VFX_Electric_4x4", x, y, 1, life=(0.14, 0.2), size=((0, 90), (1, 120)),
                     col=[(0, "#FFFFFF"), (1, LIGHT[2])], light=1, mode="random", spread_xy=(15, 15))
            sparks(x, y, LIGHT[1], 8)
            glow(x, y, LIGHT[2], 80, 180, 0.14)
            sc.targets[j][1] = 8
            sc.shake = 1.5


def ab_Lightning_4(sc, t, dt, f):
    tx = sc.targets[0][0]
    cy = 170
    if f % 3 == 0 and t < 2.3:
        emit("VFX_FogSheet", tx + random.uniform(-220, 220), cy + random.uniform(-25, 25), 1, life=(1.0, 1.4),
             speed=(5, 15), size=((0, 220), (1, 320)), tr=((0, 1), (0.25, 0.25), (0.75, 0.3), (1, 1)), col="#2A3670",
             light=0, rs=(-10, 10))
    if 0.45 <= t < 2.3 and f % 4 == 0:
        x = tx + random.uniform(-240, 240)
        sc.bolts = getattr(sc, "bolts", []) + [(x, t, random.randrange(999))]
        ring(x, LIGHT[2], 20, 140, 0.25)
        sparks(x, GROUND - 6, LIGHT[1], 6, (200, 380), angle=(20, 160))
        glow(x, GROUND - 30, LIGHT[2], 80, 200, 0.12)
        if abs(x - tx) < 80:
            sc.targets[0][1] = random.choice([-6, 6])
        sc.shake = 2
    for x, bt, sd in getattr(sc, "bolts", []):
        k = (t - bt) / 0.13
        if 0 <= k < 1:
            sc.over.append(lambda c, now, x=x, k=k, sd=sd: (
                beam(c, bolt_pts((x + 20, cy + 20), (x, GROUND), sd, 8, 30), "VFX_BoltBeam_B", 90, 64,
                     hx(LIGHT[2]), 1, 1 - k),
                beam(c, bolt_pts((x + 20, cy + 20), (x, GROUND), sd, 8, 30), "VFX_BoltBeam_B", 36, 28,
                     np.ones(3, np.float32), 1, 1 - k)))


def ab_Lightning_5(sc, t, dt, f):
    cx = sc.caster_x
    if f == int(0.3 * FPS):
        ring(cx, LIGHT[1], 60, 520, 0.5)
        glow(cx, GROUND - 75, LIGHT[1], 140, 360, 0.3, 0.3)
        sc.shake = 8
    if t > 0.3:
        sc.caster_glow = LIGHT[1]
        if f % 2 == 0:
            emit("VFX_Electric_4x4", cx + random.uniform(-30, 30), GROUND - 75 + random.uniform(-60, 60), 1,
                 life=(0.15, 0.25), size=((0, 70), (1, 100)), tr=((0, 0), (1, 1)),
                 col=[(0, "#FFFFFF"), (1, LIGHT[2])], light=1, mode="random")
        if f % 3 == 0:
            emit("VFX_Mote", cx + random.uniform(-40, 40), GROUND - random.uniform(10, 140), 1, life=(0.6, 1.0),
                 speed=(20, 60), angle=(70, 110), size=((0, 12), (1, 2)), col=LIGHT[1], light=1, accel=(0, -80))
    # one chained hit in the form
    hx_, hy = sc.hand
    tx, ty = sc.tpos()
    tj = 1.4
    if tj <= t < tj + 0.25:
        k = (t - tj) / 0.25
        sc.over.append(lambda c, now, k=k: (beam(c, bolt_pts((hx_, hy), (tx, ty), 3), "VFX_BoltBeam_A", 54, 40,
                                                  hx(LIGHT[1]), 1, 1 - k),))
    if f == int(tj * FPS):
        hitstar(tx, ty, "#FFFFFF", 80)
        sparks(tx, ty, LIGHT[1], 10)
        sc.targets[0][1] = 8


def ab_Water_1(sc, t, dt, f):
    hx_, hy = sc.hand
    tx, ty = sc.tpos()
    for j, (tj, sign) in enumerate(((0.35, 1), (0.95, -1))):
        if tj <= t < tj + 0.34:
            k = (t - tj) / 0.34
            reach = min(1, k / 0.55)
            end = (hx_ + (tx - hx_) * reach, hy + (ty - hy) * reach + sign * 30 * (1 - reach))
            ctrl = ((hx_ + end[0]) / 2, hy - sign * 170 * (1 - k) + sign * 40)
            a = 1 if k < 0.6 else 1 - (k - 0.6) / 0.4
            pts = bezier((hx_, hy), ctrl, end, 18)
            sc.over.append(lambda c, now, pts=pts, a=a, k=k: (
                beam(c, pts, "VFX_WaterTrailBeam", 46, 20, hx(WATER[1]), 0.3, a, uoff=-k * 2, urep=2.5),))
        if f == int((tj + 0.19) * FPS):
            emit("VFX_WaterSplash_4x4", tx, ty, 1, life=(0.32, 0.32), size=((0, 100), (1, 150)), tr=((0, 0), (1, 1)),
                 col=WATER[2], light=0.2, rot=(0, 0))
            emit("VFX_Bubble", tx, ty, 8, life=(0.3, 0.5), speed=(200, 380), angle=(20, 160), size=((0, 16), (1, 8)),
                 col=WATER[1], light=0.3, accel=(0, 900))
            hitstar(tx, ty, WATER[1], 60)
            sc.targets[0][1] = 10
            sc.shake = 1.5


def ab_Water_2(sc, t, dt, f):
    t0, t1 = 0.35, 1.25
    if t0 <= t < t1:
        x = sc.caster_x + 70 + (t - t0) * 760
        for _ in range(3):
            emit("VFX_WaterSplash_4x4", x + random.uniform(-10, 10), GROUND - random.uniform(10, 120), 1,
                 life=(0.3, 0.4), speed=(40, 100), angle=(30, 60), size=((0, 80), (1, 120)), tr=((0, 0), (1, 1)),
                 col=WATER[2], light=0.2, rot=(-20, 20))
        emit("VFX_SoftGlow", x, GROUND - random.uniform(10, 120), 2, life=(0.3, 0.4), speed=(20, 80), angle=(0, 90),
             size=((0, 40), (1, 10)), tr=((0, 0.3), (1, 1)), col="#FFFFFF", light=0.3)
        if x >= sc.targets[0][0] - 30:
            sc.targets[0][1] = min(120, sc.targets[0][1] + 900 * dt)
            if not getattr(sc, "puffed", False):
                sc.puffed = True
                smoke(sc.targets[0][0], GROUND - 8, 5, (40, 90), "#C9BFAE", (0.45, 0.65), (60, 120))
                sc.shake = 2.5


def ab_Water_3(sc, t, dt, f):
    x0 = sc.caster_x + 110
    if not hasattr(sc, "spikes"):
        sc.spikes = [(x0 + i * 95, 0.35 + i * 0.06, random.uniform(-14, 14), random.uniform(1.0, 1.5)) for i in range(8)]
    for i, (x, ts, tilt, sc_) in enumerate(sc.spikes):
        if t >= ts and f == int(ts * FPS):
            emit("VFX_FrostMist_4x4", x, GROUND - 20, 3, life=(0.6, 0.9), speed=(20, 60), angle=(40, 140),
                 size=((0, 60), (1, 120)), tr=((0, 0.35), (1, 1)), col=WATER[1], light=0)
            if abs(x - sc.targets[0][0]) < 70:
                sc.targets[0][1] = 6
                sc.shake = 1.5
        life_end = ts + 1.1
        if ts <= t < life_end:
            rise = min(1, (t - ts) / 0.1)
            hgt = 110 * sc_ * rise
            sc.over.append(lambda c, now, x=x, tilt=tilt, hgt=hgt: draw_mesh(c, "Proj_IceSpike", x, GROUND - hgt / 2,
                                                                            hgt, -90 + tilt))
        if f == int(life_end * FPS):
            emit("VFX_IceShard", x, GROUND - 50, 6, life=(0.4, 0.6), speed=(200, 380), angle=(20, 160),
                 size=((0, 30), (1, 14)), tr=((0, 0), (1, 1)), light=0.3, accel=(0, 1000), rs=(-300, 300))


def ab_Water_4(sc, t, dt, f):
    cx, cy = sc.caster_x, GROUND - 80
    tx, ty = sc.tpos()
    if not hasattr(sc, "orbs"):
        sc.orbs = []
    n_have = min(5, int(t / 0.22) + 1) if t < 1.2 else 5
    while len(sc.orbs) < n_have:
        sc.orbs.append({"i": len(sc.orbs), "fly": None, "x": 0, "y": 0})
    for o in sc.orbs:
        if o["fly"] is None:
            ang = t * 2 * math.pi * 0.9 + o["i"] * 2 * math.pi / 5
            o["x"], o["y"] = cx + math.cos(ang) * 80, cy + math.sin(ang) * 26
            front = math.sin(ang) > 0
            if t >= 1.3 + o["i"] * 0.09:
                o["fly"] = (o["x"], o["y"], t)
        else:
            x0_, y0_, ft = o["fly"]
            k = (t - ft) / 0.45
            if k >= 1:
                if not o.get("hit"):
                    o["hit"] = True
                    emit("VFX_WaterSplash_4x4", tx, ty, 1, life=(0.35, 0.35), size=((0, 90), (1, 130)),
                         tr=((0, 0), (1, 1)), col=WATER[2], light=0.2, rot=(0, 0))
                    emit("VFX_Bubble", tx, ty, 6, life=(0.3, 0.5), speed=(200, 360), angle=(20, 160),
                         size=((0, 16), (1, 8)), col=WATER[1], light=0.3, accel=(0, 900))
                    sc.targets[0][1] = 8
                    sc.shake = 1
                continue
            o["x"] = x0_ + (tx - x0_) * k
            o["y"] = y0_ + (ty - y0_) * k - math.sin(math.pi * k) * 60
            emit("VFX_Bubble", o["x"], o["y"], 1, life=(0.2, 0.3), speed=(10, 30), size=((0, 18), (1, 4)),
                 tr=((0, 0.2), (1, 1)), col=WATER[1], light=0.3)
        if not o.get("hit"):
            sc.over.append(lambda c, now, x=o["x"], y=o["y"]: (glow_now(c, x, y, WATER[2], 70, 0.35),
                                                              draw_mesh(c, "Proj_WaterOrb", x, y, 34)))
            if f % 4 == 0:
                emit("VFX_Bubble", o["x"], o["y"], 1, life=(0.4, 0.6), speed=(10, 30), angle=(60, 120),
                     size=((0, 10), (1, 3)), tr=((0, 0.2), (1, 1)), col=WATER[1], light=0.3)


def ab_Water_5(sc, t, dt, f):
    t0, t1 = 0.3, 1.9
    if t0 <= t < t1:
        k = (t - t0) / (t1 - t0)
        x = sc.caster_x + 40 + k * 1000
        hwall = 260 * min(1, k * 4)
        for _ in range(4):
            yy = GROUND - random.uniform(0, hwall * 0.85)
            emit("VFX_FogSheet", x + random.uniform(-60, 10), yy, 1, life=(0.4, 0.55), speed=(30, 80),
                 angle=(0, 40), size=((0, 150), (1, 220)), tr=((0, 0.15), (1, 1)), col=WATER[3], light=0.1)
        for _ in range(3):
            yy = GROUND - hwall * random.uniform(0.75, 1.0)
            emit("VFX_WaterSplash_4x4", x + random.uniform(-20, 20), yy, 1, life=(0.35, 0.5), speed=(80, 160),
                 angle=(30, 80), size=((0, 120), (1, 190)), tr=((0, 0), (1, 1)), col=WATER[1], light=0.3,
                 rot=(-15, 15))
        emit("VFX_WaterSplash_4x4", x + 10, GROUND - random.uniform(0, hwall * 0.6), 1, life=(0.3, 0.4),
             speed=(60, 120), angle=(10, 50), size=((0, 90), (1, 140)), tr=((0, 0.1), (1, 1)), col=WATER[2],
             light=0.2, rot=(-15, 15))
        emit("VFX_FogSheet", x - 40, GROUND - hwall, 1, life=(0.6, 0.8), speed=(60, 120), angle=(60, 120),
             size=((0, 120), (1, 240)), tr=((0, 0.45), (1, 1)), col="#FFFFFF", light=0, accel=(0, -60))
        emit("VFX_Bubble", x, GROUND - hwall * 0.9, 3, life=(0.4, 0.6), speed=(200, 380), angle=(30, 120),
             size=((0, 18), (1, 8)), col=WATER[1], light=0.3, accel=(0, 900))
        sc.shake = 5
        if x >= sc.targets[0][0] - 30:
            sc.targets[0][1] = min(260, sc.targets[0][1] + 900 * dt)


def ab_Acid_1(sc, t, dt, f):
    hx_, hy = sc.hand
    tx = sc.targets[0][0] - 40
    t0, t1 = 0.35, 0.95
    if t0 <= t < t1:
        k = (t - t0) / (t1 - t0)
        x = hx_ + (tx - hx_) * k
        y = hy + (GROUND - 10 - hy) * k - math.sin(math.pi * k) * 160
        if f % 2 == 0:
            emit("VFX_AcidBubble_4x4", x, y, 1, life=(0.3, 0.5), speed=(10, 30), size=((0, 26), (1, 12)),
                 tr=((0, 0.1), (1, 1)), col=ACID[1], light=0.4)
        sc.over.append(lambda c, now, x=x, y=y: (glow_now(c, x, y, ACID[1], 70, 0.3),
                                                draw_mesh(c, "Proj_AcidOrb", x, y, 34, 90 - 50 * (k - 0.5))))
    if f == int(t1 * FPS):
        emit("VFX_SlimeSplat", tx, GROUND, 1, life=(1.6, 1.6), size=((0, 60), (0.06, 260), (1, 260)),
             tr=((0, 0.1), (0.8, 0.2), (1, 1)), col=ACID[1], light=0.3, flat=True)
        emit("VFX_Bubble", tx, GROUND - 10, 10, life=(0.3, 0.5), speed=(150, 300), angle=(30, 150),
             size=((0, 16), (1, 8)), col=ACID[1], light=0.3, accel=(0, 900))
        sc.targets[0][1] = 4
        sc.shake = 1
    if t1 < t < 2.5 and f % 3 == 0:
        emit("VFX_AcidBubble_4x4", tx + random.uniform(-100, 100), GROUND - random.uniform(0, 12), 1,
             life=(0.5, 0.7), speed=(10, 20), angle=(80, 100), size=((0, 26), (1, 36)), tr=((0, 0.1), (1, 0.6)),
             col=ACID[1], light=0.4)


def ab_Acid_2(sc, t, dt, f):
    tx = sc.targets[0][0]
    if 0.3 <= t < 2.2 and f % 2 == 0:
        emit("VFX_PoisonCloud_4x4", tx + random.uniform(-200, 200), GROUND - random.uniform(20, 110), 1,
             life=(1.2, 1.6), speed=(10, 30), size=((0, 170), (1, 260)), tr=((0, 0.95), (0.25, 0.35), (0.8, 0.5), (1, 1)),
             col=[(0, ACID[1]), (1, ACID[2])], light=0.2, rs=(-20, 20))
    if 0.4 <= t < 2.3 and f % 3 == 0:
        emit("VFX_AcidBubble_4x4", tx + random.uniform(-200, 200), GROUND - random.uniform(10, 120), 1,
             life=(0.6, 0.9), speed=(20, 40), angle=(80, 100), size=((0, 18), (1, 26)), tr=((0, 0.1), (1, 1)),
             col=ACID[0], light=0.5, accel=(0, -40))
    if t > 0.8:
        sc.target_tint = ACID[1]


def ab_Acid_3(sc, t, dt, f):
    tx = sc.targets[0][0]
    if t < 0.45 and f % 3 == 0:
        emit("VFX_AcidBubble_4x4", tx + random.uniform(-50, 50), GROUND - 4, 1, life=(0.4, 0.4), speed=(10, 20),
             angle=(80, 100), size=((0, 26), (1, 34)), tr=((0, 0.1), (1, 0.5)), col=ACID[1], light=0.4)
    if 0.45 <= t < 1.0:
        for _ in range(3):
            emit("VFX_WaterSplash_4x4", tx + random.uniform(-25, 25), GROUND - 10, 1, life=(0.45, 0.6),
                 speed=(520, 680), angle=(84, 96), size=((0, 70), (1, 120)), tr=((0, 0), (1, 1)), col=ACID[1],
                 light=0.4, rot=(-10, 10), drag=1.5)
        sc.targets[0][1] = 0
        sc.lift = min(110, getattr(sc, "lift", 0) + 600 * dt)
    elif t >= 1.0:
        sc.lift = max(0, getattr(sc, "lift", 0) - 500 * dt)
    if f == int(0.45 * FPS):
        emit("VFX_Bubble", tx, GROUND - 40, 20, life=(0.6, 0.9), speed=(350, 600), angle=(55, 125),
             size=((0, 22), (1, 10)), col=ACID[1], light=0.3, accel=(0, 1100))
        emit("VFX_SlimeSplat", tx, GROUND, 1, life=(1.8, 1.8), size=((0, 80), (0.1, 240), (1, 240)),
             tr=((0, 0.1), (0.8, 0.2), (1, 1)), col=ACID[1], light=0.3, flat=True)
        sc.shake = 5


def ab_Acid_4(sc, t, dt, f):
    hx_, hy = sc.hand
    tx, ty = sc.tpos()
    t0, t1 = 0.3, 2.3
    if t0 <= t < t1:
        k = (t - t0) / (t1 - t0)
        wk = 1 + 0.6 * k
        sc.over.append(lambda c, now, wk=wk, t=t: (
            beam(c, [(hx_, hy), (tx, ty)], "VFX_EnergyBeam", 70 * wk, 70 * wk, hx(ACID[1]), 0.8, 0.5,
                 uoff=t * 1.5, urep=3),
            beam(c, [(hx_, hy), (tx, ty)], "VFX_EnergyBeam", 30 * wk, 30 * wk, hx(ACID[0]), 1, 1.0, uoff=-t * 2,
                 urep=4),
            glow_now(c, tx, ty, ACID[1], 150 * wk, 0.45)))
        emit("VFX_AcidBubble_4x4", tx, ty, 1, life=(0.3, 0.5), speed=(80, 160), size=((0, 30), (1, 44)),
             tr=((0, 0), (1, 1)), col=ACID[1], light=0.6)
        if f % 3 == 0:
            x = hx_ + random.uniform(0, 1) * (tx - hx_)
            emit("VFX_Bubble", x, hy + (ty - hy) * (x - hx_) / (tx - hx_), 1, life=(0.4, 0.6), speed=(0, 20),
                 size=((0, 12), (1, 7)), col=ACID[1], light=0.3, accel=(0, 700))
        sc.targets[0][1] = 6 * k + random.uniform(-2, 2)
        sc.shake = 0.8


def ab_Acid_5(sc, t, dt, f):
    tx = sc.targets[0][0] - 60
    cy = 160
    if f % 3 == 0 and t < 2.4:
        emit("VFX_FogSheet", tx + random.uniform(-320, 320), cy + random.uniform(-25, 25), 1, life=(1.0, 1.4),
             speed=(5, 15), size=((0, 260), (1, 360)), tr=((0, 1), (0.25, 0.3), (0.75, 0.3), (1, 1)), col="#1E5A2A",
             light=0, rs=(-8, 8))
    if 0.4 <= t < 2.4:
        for _ in range(4):
            x = tx + random.uniform(-340, 340)
            emit("VFX_SparkStreak", x, cy + 30, 1, life=(0.42, 0.46), speed=(900, 1000), angle=(268, 272),
                 size=((0, 50), (1, 50)), tr=((0, 0.2), (0.9, 0.3), (1, 1)), col=ACID[1], light=0.5, vpar=True)
        if f % 2 == 0:
            emit("VFX_AcidBubble_4x4", tx + random.uniform(-340, 340), GROUND - random.uniform(0, 10), 1,
                 life=(0.3, 0.5), speed=(10, 30), size=((0, 26), (1, 36)), tr=((0, 0.1), (1, 1)), col=ACID[1],
                 light=0.4)
    if f in (int(0.7 * FPS), int(1.0 * FPS), int(1.3 * FPS), int(1.6 * FPS), int(1.9 * FPS)):
        decal(sc, "VFX_SlimeSplat", tx + random.uniform(-260, 260), random.uniform(130, 200), 1.6, ACID[1], t, 0.8)
    if t > 0.6:
        sc.target_tint = ACID[1]
        sc.shake = 1.2


ABILITIES = [("Fire", i) for i in range(1, 6)] + [("Lightning", i) for i in range(1, 6)] + \
            [("Water", i) for i in range(1, 6)] + [("Acid", i) for i in range(1, 6)]
NAMES = json.load(open(os.path.join(HERE, "_icon_names.json")))["abilities"]
KEYS = "ZXCVF"


def overlay_label(img, ess, i, name, t, index):
    d = ImageDraw.Draw(img, "RGBA")
    col = tuple(int(c * 255) for c in hx(ESS[ess]))
    d.rounded_rectangle((20, 18, 560, 112), 18, fill=(12, 14, 22, 200), outline=col + (255,), width=3)
    ic = Image.open(os.path.join(ROOT, "icons", "abilities", "Icon_%s_%d.png" % (ess, i))).convert("RGBA")
    ic = ic.resize((78, 78), Image.LANCZOS)
    img.paste(ic, (28, 26), ic)
    d.text((118, 28), name, font=font(34, True), fill=(255, 255, 255))
    d.text((120, 72), "%s %d  ·  key %s  ·  id %s_%d" % (ess, i, KEYS[i - 1], ess, i), font=font(20),
           fill=col + (255,))
    d.text((W - 20, H - 16), "2D mock-up made from the pack's textures. The real effect is 3D in Roblox.",
           font=font(17), fill=(190, 196, 214), anchor="rb")
    d.text((W - 20, 22), "%d / 20" % index, font=font(22), fill=(190, 196, 214), anchor="ra")


def render_ability(ess, i, writer, index, still=None):
    eid = "%s_%d" % (ess, i)
    fn = globals()["ab_" + eid]
    random.seed(hash(eid) % 10007)
    PARTS.clear()
    sc = Scene(eid)
    bg = BG
    nf = int(DUR * FPS)
    dt = 1.0 / FPS
    for f in range(nf):
        t = f * dt
        sc.over, sc.under = [], []
        sc.caster_glow = None
        fn(sc, t, dt, f)
        step(dt)
        canvas = bg.copy()
        for u in sc.under:
            u(canvas, t)
        # characters
        shadow(canvas, sc.caster_x, 90)
        if sc.caster_glow:
            glow_now(canvas, sc.caster_x, GROUND - 75, sc.caster_glow, 260, 0.55)
        paste_rgba(canvas, CASTER, sc.caster_x - 45, GROUND - 150)
        for j, (tx, off) in enumerate(sc.targets):
            lift = getattr(sc, "lift", 0)
            shadow(canvas, tx + off, 80)
            paste_rgba(canvas, DUMMY, tx + off - 40, GROUND - 140 - lift)
            if getattr(sc, "target_tint", None):
                paste_rgba(canvas, DUMMY, tx + off - 40, GROUND - 140 - lift, 0.25, hx(sc.target_tint), light=False)
            sc.targets[j][1] = off * 0.86 if abs(off) < 100 else off
        draw_parts(canvas)
        for o in sc.over:
            o(canvas, t)
        if sc.shake > 0.2:
            dx, dy = int(random.uniform(-sc.shake, sc.shake)), int(random.uniform(-sc.shake, sc.shake))
            canvas = np.roll(canvas, (dy, dx), axis=(0, 1))
            sc.shake *= 0.8
        else:
            sc.shake = 0
        # soft tonemap so additive light does not clip hard
        c = canvas
        c = np.where(c > 0.8, 0.8 + (1 - np.exp(-(c - 0.8) * 2.5)) * 0.2, c)
        img = Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8))
        overlay_label(img, ess, i, NAMES[eid], t, index)
        if writer:
            writer.write(img.tobytes())
        if still is not None and f == still:
            img.save(os.path.join(PREV, "_mock_%s.png" % eid))


def title_card(writer, secs=1.6):
    img = Image.fromarray((np.clip(BG, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle((240, 220, 1040, 500), 28, fill=(12, 14, 22, 220), outline=(220, 255, 120, 255), width=4)
    d.text((W // 2, 280), "UPDATE 3 · ESSENCE ABILITIES", font=font(52, True), fill=(220, 255, 120), anchor="mt")
    d.text((W // 2, 362), "20 abilities · 2D mock-ups made from the VFX pack textures", font=font(26),
           fill=(230, 232, 240), anchor="mt")
    x = 330
    for e in ("Fire", "Lightning", "Water", "Acid"):
        ic = Image.open(os.path.join(ROOT, "icons", "essences", "Icon_Essence_%s.png" % e)).convert("RGBA")
        ic = ic.resize((64, 64), Image.LANCZOS)
        img.paste(ic, (x, 412), ic)
        d.text((x + 72, 432), e, font=font(22), fill=(230, 232, 240))
        x += 160
    for _ in range(int(secs * FPS)):
        writer.write(img.tobytes())


BG = None


def main():
    global BG, CASTER, DUMMY
    BG = make_background()
    CASTER = make_caster()
    DUMMY = make_dummy()
    only = sys.argv[1] if len(sys.argv) > 1 else None
    if only:
        ess, i = only.split("_")
        render_ability(ess, int(i), None, 1, still=int(float(sys.argv[2]) * FPS) if len(sys.argv) > 2 else 30)
        print("still written")
        return
    out = os.path.join(PREV, "VFX_Montage.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p",
           "-threads", "1", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    title_card(p.stdin)
    for n, (ess, i) in enumerate(ABILITIES, 1):
        render_ability(ess, i, p.stdin, n)
        print("done", ess, i, flush=True)
    p.stdin.close()
    p.wait()
    print("wrote", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
