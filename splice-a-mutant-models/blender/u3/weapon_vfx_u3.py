"""Update 3: weapon effect textures (white, tintable: the colour lives in alpha and brightness only).

    python u3/weapon_vfx_u3.py OUT_DIR

Writes OUT_DIR/vfx/*.png (power of two, <= 1024 px, alpha) and OUT_DIR/vfx/VFX_Weapons_Sheet.png (a preview, each
texture shown tinted with a sample weapon colour)."""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SS = 2   # supersampling


def grid(w, h):
    y, x = np.mgrid[0:h * SS, 0:w * SS].astype(np.float32)
    return (x + 0.5) / (w * SS), (y + 0.5) / (h * SS)


def to_img(alpha, w, h, rgb=None):
    """alpha: HxW in 0..1 (supersampled). rgb: optional HxWx3 in 0..1 (defaults to white)."""
    a = np.clip(alpha, 0, 1)
    if rgb is None:
        rgb = np.ones(a.shape + (3,), np.float32)
    arr = np.dstack([np.clip(rgb, 0, 1), a])
    im = Image.fromarray((arr * 255).astype(np.uint8), "RGBA")
    return im.resize((w, h), Image.LANCZOS)


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ sword arcs
def arc(x, y, cx, cy, R, a0, a1, width, head=1.0, fade=1.0, thin=1.0):
    """A swoosh along a circle of radius R from angle a0 (tail) to a1 (head), drawn up to `head` (0..1)."""
    dx, dy = x - cx, cy - y
    r = np.sqrt(dx * dx + dy * dy)
    ang = np.arctan2(dy, dx)
    t = (ang - a0) / (a1 - a0)                      # 0 tail .. 1 head
    tt = t / max(head, 1e-3)
    inside = (t >= 0) & (tt <= 1)
    w = width * thin * np.power(np.clip(np.sin(np.pi * np.clip(tt, 0, 1) * 0.5 + 0.0), 0, 1), 0.8)
    w = np.maximum(w, 1e-4)
    u = (r - (R - w)) / w                          # 0 inner .. 1 outer edge
    band = smooth(0.0, 0.35, u) * (1 - smooth(0.92, 1.04, u))
    prof = np.power(np.clip(u, 0, 1), 1.6)
    tail = np.power(np.clip(tt, 0, 1), 0.7)
    head_round = 1 - smooth(0.93, 1.0, tt)
    a = band * (0.25 + 0.75 * prof) * tail * head_round * fade
    a = np.where(inside, a, 0)
    # hot rim
    rim = np.exp(-((r - (R - w * 0.08)) / (0.012 + 0.0 * w)) ** 2) * tail * head_round * fade
    a = np.maximum(a, np.where(inside, rim * 0.95, 0))
    return a


def slash_textures(out):
    w = h = 512
    x, y = grid(w, h)
    a = arc(x, y, 0.5, 0.84, 0.44, math.radians(172), math.radians(8), 0.17)
    to_img(a, w, h).save(os.path.join(out, "Slash_Arc.png"))
    # 4x4 flipbook: the arc opens over 10 frames, then fades and thins over 6
    cell = 256
    fb = Image.new("RGBA", (cell * 4, cell * 4))
    x, y = grid(cell, cell)
    for f in range(16):
        if f < 10:
            head, fade, thin = (f + 1) / 10, 1.0, 1.0
        else:
            head, fade, thin = 1.0, 1 - (f - 9) / 7, 1 - 0.5 * (f - 9) / 7
        a = arc(x, y, 0.5, 0.84, 0.44, math.radians(172), math.radians(8), 0.17, head, fade, thin)
        fb.paste(to_img(a, cell, cell), ((f % 4) * cell, (f // 4) * cell))
    fb.save(os.path.join(out, "Slash_Arc_4x4.png"))
    # heavy slash: a wide 220-degree arc with a thicker body and spark streaks
    w, h = 1024, 512
    x, y = grid(w, h)
    xa = (x - 0.5) * 2 + 0.5                       # square-ish units on a 2:1 canvas
    a = arc(xa, y, 0.5, 0.98, 0.9, math.radians(200), math.radians(-20), 0.3)
    rng = np.random.default_rng(3)
    for k in range(26):
        ang = math.radians(rng.uniform(-10, 190))
        r0 = 0.93 + rng.uniform(0, 0.05)
        ln = rng.uniform(0.04, 0.1)
        px0, py0 = 0.5 + r0 * math.cos(ang), 0.98 - r0 * math.sin(ang)
        px1, py1 = 0.5 + (r0 + ln) * math.cos(ang), 0.98 - (r0 + ln) * math.sin(ang)
        a = np.maximum(a, segment(xa, y, px0, py0, px1, py1, 0.006) * rng.uniform(0.5, 1.0))
    to_img(a, w, h).save(os.path.join(out, "Slash_Heavy_Arc.png"))
    # trail: bright at the blade edge (top, v = 0), fading to clear (bottom), soft streaks along the length
    w, h = 512, 128
    x, y = grid(w, h)
    streak = 0.85 + 0.15 * np.sin(y * 28.0 + np.sin(x * 5) * 1.5)
    a = (1 - smooth(0.0, 1.0, y)) ** 1.6 * streak
    a = np.maximum(a, np.exp(-((y - 0.03) / 0.04) ** 2))
    to_img(a, w, h).save(os.path.join(out, "Sword_Trail.png"))


def segment(x, y, x0, y0, x1, y1, r):
    vx, vy = x1 - x0, y1 - y0
    L2 = vx * vx + vy * vy + 1e-9
    t = np.clip(((x - x0) * vx + (y - y0) * vy) / L2, 0, 1)
    d = np.sqrt((x - (x0 + t * vx)) ** 2 + (y - (y0 + t * vy)) ** 2)
    return np.exp(-(d / r) ** 2) * (0.35 + 0.65 * (1 - t))


# ------------------------------------------------------------------ pistols
def muzzle(x, y, seed, scale=1.0):
    rng = np.random.default_rng(seed)
    dx, dy = x - 0.5, y - 0.5
    r = np.sqrt(dx * dx + dy * dy)
    th = np.arctan2(dy, dx)
    a = np.exp(-(r / (0.11 * scale)) ** 2)
    n = 7
    rot = rng.uniform(0, 2 * math.pi)
    for k in range(n):
        ang = rot + 2 * math.pi * k / n + rng.uniform(-0.15, 0.15)
        L = rng.uniform(0.25, 0.46) * scale
        along = dx * math.cos(ang) + dy * math.sin(ang)
        perp = -dx * math.sin(ang) + dy * math.cos(ang)
        wdt = 0.05 * scale * np.clip(1 - along / L, 0, 1) + 1e-4
        petal = np.exp(-(perp / wdt) ** 2) * np.clip(1 - along / L, 0, 1) * (along > 0)
        a = np.maximum(a, petal * 0.95)
    rgb = np.ones(x.shape + (3,), np.float32)
    grey = 0.78 + 0.22 * np.exp(-(r / 0.14) ** 2)      # white-hot core, slightly greyer petals (tint stays strong)
    rgb *= grey[..., None]
    return a, rgb


def pistol_textures(out):
    cell = 256
    fb = Image.new("RGBA", (cell * 2, cell * 2))
    x, y = grid(cell, cell)
    for f in range(4):
        a, rgb = muzzle(x, y, 10 + f, scale=1.0 - 0.06 * f)
        fb.paste(to_img(a, cell, cell, rgb), ((f % 2) * cell, (f // 2) * cell))
    fb.save(os.path.join(out, "Muzzle_Flash_2x2.png"))
    # tracer: a bright core line with a soft glow; head at the right (u = 1), tail fading to the left
    w, h = 256, 32
    x, y = grid(w, h)
    core = np.exp(-((y - 0.5) / 0.09) ** 2)
    glow = np.exp(-((y - 0.5) / 0.3) ** 2) * 0.45
    along = np.power(x, 0.8) * (1 - smooth(0.96, 1.0, x))
    to_img(np.maximum(core, glow) * along, w, h).save(os.path.join(out, "Tracer.png"))
    # impact sparks 4x4: streaks fly out and fade, with a flash in the first frames
    cell = 256
    fb = Image.new("RGBA", (cell * 4, cell * 4))
    x, y = grid(cell, cell)
    rng = np.random.default_rng(7)
    sparks = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.28, 0.46), rng.uniform(0.75, 1.0)) for _ in range(16)]
    for f in range(16):
        t = (f + 1) / 16
        a = np.exp(-(((x - 0.5) ** 2 + (y - 0.5) ** 2) / (0.12 * max(0.0, 1 - t * 2.5) + 1e-4) ** 2)) \
            if t < 0.4 else np.zeros_like(x)
        for ang, reach, br in sparks:
            head = reach * (1 - (1 - t) ** 2)
            tail = max(0.0, head - 0.16 * (1 - t) - 0.05)
            x0, y0 = 0.5 + tail * math.cos(ang), 0.5 + tail * math.sin(ang)
            x1, y1 = 0.5 + head * math.cos(ang), 0.5 + head * math.sin(ang)
            a = np.maximum(a, segment(x, y, x1, y1, x0, y0, 0.022 * (1 - 0.5 * t)) * br * min(1.0, 1.6 * (1 - t)) ** 0.7)
        fb.paste(to_img(a, cell, cell), ((f % 4) * cell, (f // 4) * cell))
    fb.save(os.path.join(out, "Impact_Sparks_4x4.png"))


# ------------------------------------------------------------------ level up
def star4(x, y, cx, cy, size, sharp=9.0, w=0.025):
    dx, dy = np.abs(x - cx) / size, np.abs(y - cy) / size
    s = np.exp(-dx * sharp) * np.exp(-(dy / w) ** 2 * 0.5) + np.exp(-dy * sharp) * np.exp(-(dx / w) ** 2 * 0.5)
    core = np.exp(-((dx ** 2 + dy ** 2) / 0.012))
    return np.clip(s + core, 0, 1)


def levelup_textures(out):
    w = h = 256
    x, y = grid(w, h)
    star4(x, y, 0.5, 0.5, 1.0)
    to_img(star4(x, y, 0.5, 0.5, 1.0), w, h).save(os.path.join(out, "LevelUp_Sparkle.png"))
    cell = 256
    fb = Image.new("RGBA", (cell * 4, cell * 4))
    for f in range(16):
        t = (f + 1) / 16
        a = star4(x, y, 0.5, 0.5, 1.0 * (1 - t) ** 1.2 + 1e-3) * (1 - t) ** 0.5
        R = 0.08 + 0.34 * (1 - (1 - t) ** 2)
        for k in range(8):
            ang = 2 * math.pi * k / 8 + t * 0.8
            a = np.maximum(a, star4(x, y, 0.5 + R * math.cos(ang), 0.5 + R * math.sin(ang),
                                    0.35 * (1 - t) + 0.02, w=0.03) * (1 - t))
        ring = np.exp(-((np.sqrt((x - 0.5) ** 2 + (y - 0.5) ** 2) - R) / 0.015) ** 2) * (1 - t) * 0.6
        a = np.maximum(a, ring)
        fb.paste(to_img(a, cell, cell), ((f % 4) * cell, (f // 4) * cell))
    fb.save(os.path.join(out, "LevelUp_Burst_4x4.png"))


# ------------------------------------------------------------------ preview sheet
def sheet(out):
    items = [("Slash_Arc.png", "#86FF3D", "Slash arc"), ("Slash_Arc_4x4.png", "#2EF2FF", "Slash arc 4x4 flipbook"),
             ("Slash_Heavy_Arc.png", "#FF7A1A", "Heavy slash"), ("Sword_Trail.png", "#FF3DB8", "Sword trail"),
             ("Muzzle_Flash_2x2.png", "#86FF3D", "Muzzle flash 2x2"), ("Tracer.png", "#2EF2FF", "Tracer"),
             ("Impact_Sparks_4x4.png", "#FFC93D", "Impact sparks 4x4"), ("LevelUp_Sparkle.png", "#FFB020",
                                                                         "Level-up sparkle"),
             ("LevelUp_Burst_4x4.png", "#FFB020", "Level-up burst 4x4")]
    cw, chh = 420, 330
    W, H = cw * 3 + 40, 110 + chh * 3 + 20
    im = Image.new("RGB", (W, H), (17, 19, 26))
    d = ImageDraw.Draw(im)
    fonts = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts"))
    f1 = ImageFont.truetype(os.path.join(fonts, "TitanOne-Regular.ttf"), 40)
    f2 = ImageFont.truetype(os.path.join(fonts, "TitanOne-Regular.ttf"), 22)
    d.text((W // 2, 50), "WEAPON VFX TEXTURES (white, tinted in the game)", font=f1, fill=(196, 255, 92), anchor="mm")
    for i, (fn, col, label) in enumerate(items):
        x0, y0 = 20 + (i % 3) * cw, 100 + (i // 3) * chh
        d.rounded_rectangle((x0 + 6, y0, x0 + cw - 6, y0 + chh - 14), 14, fill=(27, 30, 40))
        tex = Image.open(os.path.join(out, fn)).convert("RGBA")
        s = min((cw - 40) / tex.width, (chh - 70) / tex.height)
        tex = tex.resize((max(1, int(tex.width * s)), max(1, int(tex.height * s))), Image.LANCZOS)
        rgb = tuple(int(col[k:k + 2], 16) for k in (1, 3, 5))
        tint = Image.new("RGBA", tex.size, rgb + (255,))
        arr = np.asarray(tex).astype(np.float32) / 255
        t = np.asarray(tint).astype(np.float32) / 255
        mixed = arr.copy()
        mixed[..., :3] = arr[..., :3] * t[..., :3]
        # brighten the hot core towards white the way Neon / LightEmission does
        hot = np.clip(arr[..., 3] - 0.75, 0, 1)[..., None] * 3
        mixed[..., :3] = np.clip(mixed[..., :3] + hot * 0.6, 0, 1)
        tex = Image.fromarray((mixed * 255).astype(np.uint8), "RGBA")
        im.paste(tex, (x0 + (cw - tex.width) // 2, y0 + 12 + (chh - 70 - tex.height) // 2), tex)
        d.text((x0 + cw // 2, y0 + chh - 40), label, font=f2, fill=(235, 235, 245), anchor="mm")
    im.save(os.path.join(out, "VFX_Weapons_Sheet.png"))


if __name__ == "__main__":
    out = os.path.join(sys.argv[1], "vfx")
    os.makedirs(out, exist_ok=True)
    slash_textures(out)
    pistol_textures(out)
    levelup_textures(out)
    sheet(out)
    for fn in sorted(os.listdir(out)):
        print(fn, Image.open(os.path.join(out, fn)).size)
