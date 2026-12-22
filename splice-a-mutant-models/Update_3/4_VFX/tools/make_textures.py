"""Update 3 VFX textures: particles, flipbooks, beams and decals.

    python3 make_textures.py            (writes ../textures/*.png)

All textures are original, made from maths and noise here. Most are white or grey so a ParticleEmitter / Beam
`Color` can tint them; a few are coloured (named in VFX.md). Flipbooks follow Roblox's grid order: left to right,
top to bottom; 4x4 in 1024 px (256 px cells), 8x8 in 1024 px (128 px cells).
Beam textures run along X: the image's left edge is at Attachment0 and the right edge at Attachment1.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vfxlib import (atlas, blur, bolt_points, draw_mask, fbm, glow_stack, grey, grid, hexrgb, polyline_mask,  # noqa
                    ramp, rgba, sample, save, smoothstep, value_noise)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "textures")
os.makedirs(OUT, exist_ok=True)
MADE = []


def out(name, arr):
    p = os.path.join(OUT, name + ".png")
    save(arr, p)
    MADE.append((name, arr.shape[1], arr.shape[0]))


# ------------------------------------------------------------------ simple sprites
def soft_glow():
    x, y = grid(256)
    r = np.hypot(x, y)
    a = np.exp(-(r ** 2) / (2 * 0.32 ** 2)) * np.clip(1 - r, 0, 1) ** 0.6
    out("VFX_SoftGlow", grey(np.ones_like(a), a))


def spark():
    x, y = grid(256)
    r = np.hypot(x, y)
    arm = lambda u, v: np.exp(-np.abs(u) / 0.025) * np.clip(1 - np.abs(v), 0, 1) ** 2.2  # noqa
    a = np.maximum(arm(x, y), arm(y, x))
    d1, d2 = (x + y) / math.sqrt(2), (x - y) / math.sqrt(2)
    a = np.maximum(a, 0.45 * np.maximum(arm(d1, d2 * 1.8), arm(d2, d1 * 1.8)))
    a = np.maximum(a, np.exp(-(r ** 2) / (2 * 0.09 ** 2)))
    out("VFX_Spark", grey(np.ones_like(a), np.clip(a, 0, 1)))


def spark_streak():
    """Long thin streak, long axis vertical (use Orientation = VelocityParallel). Square image: Roblox draws every
    particle on a square quad, so the thin shape lives inside a square texture (Size = streak length)."""
    x, y = grid(256, 256)
    a = np.exp(-np.abs(x) / 0.045) * np.clip(1 - np.abs(y), 0, 1) ** 1.2
    a *= np.clip(0.35 + 0.65 * (y + 1) / 2, 0, 1)  # brighter head at the top
    out("VFX_SparkStreak", grey(np.ones_like(a), np.clip(a * 1.3, 0, 1)))


def mote():
    x, y = grid(128)
    r = np.hypot(x, y)
    a = np.exp(-(r ** 2) / (2 * 0.12 ** 2))
    a = np.maximum(a, 0.5 * np.exp(-np.abs(x) / 0.03) * np.clip(1 - np.abs(y) * 1.4, 0, 1) ** 2)
    a = np.maximum(a, 0.5 * np.exp(-np.abs(y) / 0.03) * np.clip(1 - np.abs(x) * 1.4, 0, 1) ** 2)
    a = np.maximum(a, 0.25 * np.exp(-(r ** 2) / (2 * 0.35 ** 2)))
    out("VFX_Mote", grey(np.ones_like(a), np.clip(a, 0, 1)))


def hit_star():
    """Comic hit burst: 8 uneven sharp spikes, white core."""
    x, y = grid(256)
    r = np.hypot(x, y)
    th = np.arctan2(y, x)
    rng = np.random.default_rng(11)
    n = 8
    lens = rng.uniform(0.62, 0.98, n)
    lens[::2] = rng.uniform(0.85, 0.98, n // 2)
    offs = rng.uniform(-0.12, 0.12, n)
    edge = np.zeros_like(r) + 0.28
    for k in range(n):
        ang = 2 * math.pi * k / n + offs[k]
        d = np.angle(np.exp(1j * (th - ang)))
        spike = 0.28 + (lens[k] - 0.28) * np.clip(1 - np.abs(d) / 0.26, 0, 1)
        edge = np.maximum(edge, spike)
    body = smoothstep(edge + 0.015, edge - 0.015, r)
    core = smoothstep(0.5, 0.0, r / edge)
    v = 0.82 + 0.18 * core
    a = np.maximum(body, 0.0)
    out("VFX_HitStar", grey(v, a))


def shockwave():
    x, y = grid(512)
    r = np.hypot(x, y)
    ring = np.exp(-((r - 0.84) / 0.055) ** 2)
    inner = np.clip(r / 0.84, 0, 1) ** 4 * 0.38 * (r < 0.84)
    a = np.clip(np.maximum(ring, inner), 0, 1) * smoothstep(1.0, 0.95, r)
    out("VFX_Shockwave", grey(np.ones_like(a), a))


def ring_thin():
    x, y = grid(512)
    r = np.hypot(x, y)
    a = np.exp(-((r - 0.9) / 0.025) ** 2) + 0.35 * np.exp(-((r - 0.9) / 0.07) ** 2)
    out("VFX_RingThin", grey(np.ones_like(a), np.clip(a, 0, 1)))


def spike_sprite():
    W, H = 256, 256  # square: particles are drawn on square quads
    x, y = grid(W, H)
    half = 0.45 * np.clip((1 - (y + 1) / 2) ** 0.9, 0, 1) * (y > -0.95)
    half = np.where(y < -0.82, 0.45 * np.clip((y + 0.95) / 0.13, 0, 1) * 0.85 + 0.0, half)
    body = smoothstep(half + 0.03, half - 0.03, np.abs(x)) * (y < 0.97)
    shade = 0.62 + 0.38 * np.clip((x / (half + 1e-3) + 1) / 2, 0, 1)
    tipdark = 0.55 + 0.45 * smoothstep(0.98, 0.45, y)
    v = shade * tipdark
    out("VFX_Spike", grey(v, body))


def ice_shard():
    """Pale-cyan crystal shard with facets (coloured)."""
    S = 256
    poly = [(0.5, 0.02), (0.68, 0.30), (0.64, 0.86), (0.5, 0.98), (0.34, 0.84), (0.31, 0.32)]
    P = [(px * S, py * S) for px, py in poly]
    mask = draw_mask(S, lambda d, s: d.polygon([(px * s, py * s) for px, py in P], fill=255))
    left = draw_mask(S, lambda d, s: d.polygon([(px * s, py * s) for px, py in
                                                 [P[0], (0.5 * S, 0.55 * S), P[3], P[4], P[5]]], fill=255))
    hi = draw_mask(S, lambda d, s: d.line([(0.5 * S * s, 0.06 * S * s), (0.5 * S * s, 0.9 * S * s)], fill=255,
                                          width=int(3 * s)))
    col = np.zeros((S, S, 3), np.float32)
    c1, c2 = np.array(hexrgb("#BDF4FF")), np.array(hexrgb("#6FD6FF"))
    for k in range(3):
        col[..., k] = c2[k] + (c1[k] - c2[k]) * left
    col = np.clip(col + hi[..., None] * 0.6, 0, 1)
    edge = mask - blur(mask, 2.0)
    col = np.clip(col + np.clip(edge, 0, 1)[..., None] * 1.5, 0, 1)
    out("VFX_IceShard", rgba(col, mask * 0.95))


def bubble():
    x, y = grid(256)
    r = np.hypot(x, y)
    rim = np.exp(-((r - 0.82) / 0.07) ** 2)
    fill = 0.18 * (r < 0.84)
    hl = np.exp(-(((x + 0.32) / 0.16) ** 2 + ((y - 0.38) / 0.1) ** 2))
    a = np.clip(rim + fill + hl, 0, 1) * smoothstep(0.95, 0.88, r)
    out("VFX_Bubble", grey(np.ones_like(a), a))


# ------------------------------------------------------------------ flipbooks
def smoke_4x4(name="VFX_Smoke_4x4", seed=3, swirl=0.0, bumps=0.0):
    rng = np.random.default_rng(seed)
    C = 256
    n1 = fbm(C, rng, base=3, octaves=5)
    n2 = fbm(C, rng, base=6, octaves=4)
    x, y = grid(C)
    frames = []
    for i in range(16):
        t = i / 15
        r = np.hypot(x, y)
        th = np.arctan2(y, x)
        rad = 0.42 + 0.46 * (1 - (1 - t) ** 2)
        tw = th + swirl * (1 - r) * (0.6 + t)
        sx = (np.cos(tw) * r * 0.5 + 0.5) * C
        sy = (np.sin(tw) * r * 0.5 + 0.5) * C
        n = 0.6 * sample(n1, sx + t * 40, sy - t * 60) + 0.4 * sample(n2, sx * 1.3 - t * 30, sy + t * 25)
        if bumps:
            n = n + bumps * (sample(n2, sx * 2.0, sy * 2.0) - 0.5)
        edge = rad * (0.78 + 0.35 * n)
        m = smoothstep(edge, edge * 0.55, r)
        dens = (1 - t) ** 1.3 * 0.95 + 0.05
        thresh = 0.05 + 0.55 * t
        a = np.clip((m * (0.55 + 0.6 * n) - thresh) * 2.0, 0, 1) * dens
        v = np.clip(0.62 + 0.32 * (y + 0.4) * 0.6 + 0.3 * (n - 0.5) + 0.1 * (1 - r), 0.35, 1)
        frames.append(grey(v, a))
    out(name, atlas(frames, 4))


def fire_frames(coloured):
    rng = np.random.default_rng(7)
    C = 256
    nf = fbm(C, rng, base=3, octaves=5)
    nf2 = fbm(C, rng, base=6, octaves=4)
    x, y = grid(C)
    yy = (y + 1) / 2  # 0 bottom .. 1 top
    frames = []
    for i in range(16):
        t = i / 16  # loops: the noise moves one full tile per cycle
        dx = (sample(nf, x * C * 0.45 + 40, (yy - t) * C) - 0.5) * 0.6 * yy ** 1.2
        prof = 0.6 * np.clip(1 - yy / 0.97, 0, 1) ** 0.62 * smoothstep(0.0, 0.1, yy)
        n = sample(nf2, x * C * 0.8, (yy - 2 * t) * C)
        shape = np.abs(x - dx) - prof * (0.78 + 0.5 * n)
        m = smoothstep(0.05, -0.05, shape)
        a = m * smoothstep(1.0, 0.62, yy + 0.4 * (n - 0.5)) * smoothstep(0.0, 0.05, yy)
        core = np.exp(-((x - dx * 0.7) / (prof * 0.55 + 1e-3)) ** 2) * np.clip(1.1 - yy * 1.2, 0, 1)
        heat = np.clip(m * (1.0 - yy) * (0.6 + 0.45 * n) + 0.32 * core, 0, 1)
        a = np.clip(a * (0.9 + 0.25 * n), 0, 1)
        if coloured:
            col = ramp(heat, [(0, "#A3140A"), (0.3, "#FF4A12"), (0.55, "#FF9A1F"), (0.78, "#FFE15C"),
                              (1, "#FFF8DC")])
            frames.append(rgba(col, a))
        else:
            v = np.clip(0.5 + 0.5 * heat, 0, 1)
            frames.append(grey(v, a))
    out("VFX_Fire_4x4" if coloured else "VFX_FireMask_4x4", atlas(frames, 4))


def electric_4x4():
    rng = np.random.default_rng(21)
    C = 256
    frames = []
    for i in range(16):
        ang = rng.uniform(0, math.pi)
        r = C * 0.44
        p0 = (C / 2 - r * math.cos(ang), C / 2 - r * math.sin(ang))
        p1 = (C / 2 + r * math.cos(ang), C / 2 + r * math.sin(ang))
        main = bolt_points(p0, p1, rng, depth=6, rough=0.28)
        lines = [(main, 3.2)]
        for _ in range(rng.integers(1, 4)):
            k = rng.integers(len(main) // 5, len(main) * 4 // 5)
            s = np.array(main[k])
            d = np.array(main[min(k + 3, len(main) - 1)]) - s
            d = d / (np.linalg.norm(d) + 1e-6)
            rot = rng.uniform(-0.9, 0.9)
            c, sn = math.cos(rot), math.sin(rot)
            d = np.array([d[0] * c - d[1] * sn, d[0] * sn + d[1] * c])
            e = s + d * rng.uniform(40, 80)
            lines.append((bolt_points(tuple(s), tuple(e), rng, depth=4, rough=0.3), 1.6))
        core = polyline_mask(C, lines)
        a = glow_stack(core, radii=(2, 5, 12), weights=(0.8, 0.5, 0.3))
        v = np.clip(0.7 + 0.3 * core, 0, 1)
        frames.append(grey(v, a))
    out("VFX_Electric_4x4", atlas(frames, 4))


def splash_4x4():
    """Side view splash: tapered water petals that rise and fall, droplets thrown up and out, a pool."""
    rng = np.random.default_rng(5)
    C = 256
    drops = [(rng.uniform(-1, 1), rng.uniform(0.75, 1.35), rng.uniform(0.03, 0.06)) for _ in range(16)]
    petals = [(s * (0.4 + 0.15 * k + rng.uniform(-0.05, 0.05)), rng.uniform(0.45, 0.95)) for s in (-1, 1) for k in range(5)]
    x, y = grid(C)
    base_y = -0.78
    frames = []
    for i in range(16):
        t = (i + 0.5) / 16
        rise = math.sin(math.pi * min(t * 1.15, 1))
        rad = 0.22 + 0.5 * t

        def px(v):
            return (v + 1) / 2 * C

        def py(v):
            return (1 - v) / 2 * C
        lines = []
        for s, h in petals:
            hh = h * 1.05 * rise
            if hh < 0.03:
                continue
            x0 = np.sign(s) * 0.1 * (0.6 + t)
            x1 = s * (0.3 + 0.8 * t)
            pts = []
            for k in range(9):
                u = k / 8
                xx = x0 + (x1 - x0) * u ** 0.85
                yv = base_y + hh * u
                pts.append((px(xx), py(yv)))
            for k in range(8):
                lines.append(([pts[k], pts[k + 1]], 13 * (1 - k / 8) + 3))
        m = polyline_mask(C, lines) if lines else np.zeros((C, C), np.float32)
        a = m * 0.9
        for s, h in petals:  # droplet at each petal tip
            hh = h * 1.05 * rise
            if hh < 0.1:
                continue
            tx, ty = s * (0.3 + 0.8 * t) * 1.02, base_y + hh + 0.06
            a = np.maximum(a, np.exp(-(((x - tx) / 0.035) ** 2 + ((y - ty) / 0.05) ** 2)))
        pool = np.exp(-((x / (rad + 0.3)) ** 2 + ((y - base_y) / 0.06) ** 2))
        a = np.maximum(a, pool * 0.85 * (1 - t ** 2))
        for dx, sp, rr in drops:
            qx = dx * (0.25 + 0.8 * t) * sp
            qy = base_y + 2.4 * sp * t - 3.0 * t * t
            if qy < base_y - 0.05:
                continue
            d = ((x - qx) / rr) ** 2 + ((y - qy) / (rr * 1.4)) ** 2
            a = np.maximum(a, np.exp(-d) * (1 - t * 0.5))
        a = np.clip(a, 0, 1) * (1 - smoothstep(0.8, 1.0, t) * 0.7)
        v = np.clip(0.72 + 0.28 * (y + 1) / 2 + 0.15 * m, 0, 1)
        frames.append(grey(v, a))
    out("VFX_WaterSplash_4x4", atlas(frames, 4))


def bubble_4x4():
    C = 256
    x, y = grid(C)
    frames = []
    for i in range(16):
        t = i / 15
        if i < 12:
            s = 0.25 + 0.5 * (i / 11)
            cy = -0.35 + 0.35 * (i / 11)
            wob = 1 + 0.06 * math.sin(i * 1.7)
            r = np.hypot((x) / wob, (y - cy) * wob) / s
            rim = np.exp(-((r - 0.85) / 0.09) ** 2)
            fill = 0.22 * (r < 0.86)
            hl = np.exp(-(((x / s + 0.35) / 0.18) ** 2 + (((y - cy) / s - 0.38) / 0.11) ** 2))
            a = np.clip(rim + fill + hl, 0, 1) * smoothstep(1.0, 0.9, r)
        else:
            k = (i - 12) / 3
            cy = 0.0
            r = np.hypot(x, y - cy)
            ring = np.exp(-((r - (0.7 + 0.25 * k)) / (0.05 + 0.03 * k)) ** 2) * (1 - k) * 0.9
            a = np.zeros_like(r) + ring
            rng = np.random.default_rng(100 + i)
            for j in range(10):
                ang = 2 * math.pi * j / 10 + rng.uniform(-0.2, 0.2)
                d = 0.75 + 0.3 * k + rng.uniform(-0.05, 0.05)
                px, py = d * math.cos(ang), cy + d * math.sin(ang)
                a = np.maximum(a, np.exp(-(((x - px) ** 2 + (y - py) ** 2) / 0.003)) * (1 - k * 0.8))
        frames.append(grey(np.ones_like(a), np.clip(a, 0, 1)))
    out("VFX_AcidBubble_4x4", atlas(frames, 4))


def frost_mist_4x4():
    rng = np.random.default_rng(9)
    C = 256
    n1 = fbm(C, rng, base=2, octaves=5)
    x, y = grid(C)
    frames = []
    for i in range(16):
        t = i / 15
        sx = (x * 0.5 + 0.5) * C * 0.6 + t * 80
        sy = (y * 0.5 + 0.5) * C * 1.6
        n = sample(n1, sx, sy)
        env = smoothstep(1.0, 0.25, np.hypot(x * 0.8, y * 1.6))
        life = math.sin(math.pi * (0.1 + 0.8 * t))
        a = np.clip((n - 0.32) * 1.6, 0, 1) * env * life * 0.85
        frames.append(grey(np.ones_like(a), a))
    out("VFX_FrostMist_4x4", atlas(frames, 4))


def dissolve_4x4():
    rng = np.random.default_rng(13)
    C = 256
    n = fbm(C, rng, base=4, octaves=5)
    x, y = grid(C)
    disc = smoothstep(1.0, 0.85, np.hypot(x, y))
    frames = []
    for i in range(16):
        th = i / 15 * 1.05
        keep = smoothstep(th - 0.02, th + 0.02, n)
        edge = np.exp(-((n - th - 0.04) / 0.03) ** 2) * (th > 0.01)
        a = np.clip(keep * 0.85 + edge, 0, 1) * disc
        v = np.clip(0.6 + 0.4 * edge + 0.2 * n, 0, 1)
        frames.append(grey(v, a))
    out("VFX_Dissolve_4x4", atlas(frames, 4))


def dissolve_noise():
    rng = np.random.default_rng(14)
    n = fbm(256, rng, base=4, octaves=6)
    out("VFX_DissolveNoise", grey(n, np.ones_like(n)))


# ------------------------------------------------------------------ beams (X runs along the beam)
def bolt_beam(name, seed):
    rng = np.random.default_rng(seed)
    W, H = 1024, 128
    main = bolt_points((0, H / 2), (W, H / 2), rng, depth=7, rough=0.06)
    main = [(px, min(max(py, 18), H - 18)) for px, py in main]
    lines = [(main, 5)]
    for _ in range(4):
        k = rng.integers(10, len(main) - 10)
        s = np.array(main[k])
        e = s + np.array([rng.uniform(40, 120), rng.choice([-1, 1]) * rng.uniform(20, 45)])
        e[1] = min(max(e[1], 8), H - 8)
        lines.append((bolt_points(tuple(s), tuple(e), rng, depth=4, rough=0.25), 2.2))
    core = polyline_mask((W, H), lines)
    a = glow_stack(core, radii=(2, 6, 14), weights=(0.8, 0.5, 0.3))
    v = np.clip(0.75 + 0.25 * core, 0, 1)
    out(name, grey(v, a))


def water_trail():
    rng = np.random.default_rng(31)
    W, H = 512, 128
    x, y = grid(W, H)
    u = (x + 1) / 2
    n = value_noise(512, 8, rng)
    n_row = sample(n, u * 512, 40.0)
    wave = 0.18 * np.sin(2 * math.pi * 2 * u) + 0.12 * np.sin(2 * math.pi * 5 * u + 1.3)
    band = np.exp(-((y - wave * 0.6) / (0.45 + 0.15 * n_row)) ** 2)
    foam = np.exp(-((y - wave * 0.6 - 0.28) / 0.07) ** 2) * (0.6 + 0.4 * np.sin(2 * math.pi * 9 * u) ** 2)
    a = np.clip(band * 0.75 + foam * 0.8, 0, 1) * smoothstep(1.0, 0.75, np.abs(y))
    # bubbles
    bub = np.zeros_like(a)
    for _ in range(26):
        px, py, rr = rng.uniform(0, 1), rng.uniform(-0.5, 0.5), rng.uniform(0.008, 0.02)
        for off in (-1, 0, 1):  # wrap in X
            d = (((u - px - off) * W / H) ** 2 + (y - py) ** 2 / 4) / rr ** 2 * 0.25
            bub = np.maximum(bub, np.exp(-d) * 0.9)
    a = np.clip(a + bub * 0.6, 0, 1)
    v = np.clip(0.78 + 0.22 * (foam + bub), 0, 1)
    out("VFX_WaterTrailBeam", grey(v, a))


def web_strand():
    W, H = 512, 64
    x, y = grid(W, H)
    u = (x + 1) / 2
    a = np.exp(-(y / 0.08) ** 2)
    for k in range(4):
        cx = (k + 0.5) / 4
        d = (((u - cx) * W / H) ** 2 + (y / 1.0) ** 2) / 0.012
        a = np.maximum(a, np.exp(-d) * 0.95)
    a += 0.25 * np.exp(-(y / 0.3) ** 2)
    out("VFX_WebStrandBeam", grey(np.ones_like(a), np.clip(a, 0, 1)))


def tongue_beam():
    W, H = 512, 128
    rng = np.random.default_rng(41)
    x, y = grid(W, H)
    u = (x + 1) / 2
    half = 0.78
    body = smoothstep(half + 0.04, half - 0.04, np.abs(y))
    shade = np.sqrt(np.clip(1 - (y / half) ** 2, 0, 1))
    n = value_noise(512, 32, rng)
    bumps = sample(n, u * 512, (y + 1) * 64) - 0.5
    groove = 1 - 0.35 * np.exp(-(y / 0.06) ** 2)
    hl = np.exp(-((y - 0.38) / 0.07) ** 2) * 0.55
    lum = np.clip(0.45 + 0.55 * shade + 0.12 * bumps, 0, 1) * groove
    col = ramp(lum, [(0, "#8E1F3E"), (0.5, "#E0546F"), (0.85, "#FF7B93"), (1, "#FFC1CC")])
    col = np.clip(col + hl[..., None], 0, 1)
    out("VFX_TongueBeam", rgba(col, body))


def lightning_line_beam():
    """Simple soft energy beam (lasers, Melt Beam core): bright centre, soft edge, scroll with TextureSpeed."""
    W, H = 512, 128
    rng = np.random.default_rng(55)
    x, y = grid(W, H)
    u = (x + 1) / 2
    n = value_noise(512, 16, rng)
    flick = sample(n, u * 512, 30.0)
    a = np.exp(-(y / (0.18 + 0.08 * flick)) ** 2) + 0.45 * np.exp(-(y / 0.6) ** 2)
    v = np.clip(0.75 + 0.25 * np.exp(-(y / 0.12) ** 2), 0, 1)
    out("VFX_EnergyBeam", grey(v, np.clip(a, 0, 1)))


# ------------------------------------------------------------------ decals
def ground_crack():
    rng = np.random.default_rng(17)
    S = 512
    lines = []

    def branch(p, ang, length, width, depth):
        steps = max(2, int(length / 10))
        heading = ang
        pts = [p]
        for k in range(steps):
            heading = ang + rng.uniform(-0.65, 0.65)  # jagged zig-zag around the main direction
            p = (p[0] + 10 * math.cos(heading), p[1] + 10 * math.sin(heading))
            pts.append(p)
            ang += rng.uniform(-0.08, 0.08)
        for k in range(len(pts) - 1):  # taper to a hairline
            lines.append(([pts[k], pts[k + 1]], max(1.2, width * (1 - k / len(pts)) ** 1.2)))
        if depth > 0:
            for _ in range(rng.integers(1, 3)):
                k = rng.integers(1, max(2, len(pts) - 2))
                branch(pts[k], ang + rng.choice([-1, 1]) * rng.uniform(0.5, 1.0), length * 0.45,
                       width * (1 - k / len(pts)) * 0.8, depth - 1)

    for k in range(9):
        a0 = 2 * math.pi * k / 9 + rng.uniform(-0.2, 0.2)
        branch((S / 2 + 18 * math.cos(a0), S / 2 + 18 * math.sin(a0)), a0, rng.uniform(150, 230), 13, 2)
    m = polyline_mask(S, lines)
    x, y = grid(S)
    r = np.hypot(x, y)
    crater = np.exp(-(r / 0.16) ** 2) * 0.85
    fade = smoothstep(1.0, 0.7, r)
    a = np.clip(np.maximum(m, crater), 0, 1) * fade
    v = np.zeros_like(a) + 0.12
    out("VFX_GroundCrack", rgba(np.dstack([v * 0.9, v * 0.85, v]), a * 0.92))
    g = glow_stack(m * fade, radii=(2, 6), weights=(0.7, 0.4))
    g = np.maximum(g, crater * 0.6)
    out("VFX_GroundCrackGlow", grey(np.ones_like(g), np.clip(g, 0, 1)))


def web_splat():
    S = 512
    rng = np.random.default_rng(23)
    lines = []
    spokes = 11
    angs = [2 * math.pi * k / spokes + rng.uniform(-0.12, 0.12) for k in range(spokes)]
    lens = [rng.uniform(200, 245) for _ in range(spokes)]
    for a0, L in zip(angs, lens):
        lines.append(([(S / 2, S / 2), (S / 2 + L * math.cos(a0), S / 2 + L * math.sin(a0))], 4))
    for ring in range(1, 8):
        rr = ring * 30
        pts = []
        for a0, L in zip(angs + [angs[0]], lens + [lens[0]]):
            if rr < L:
                q = rr * rng.uniform(0.94, 1.04)
                pts.append((S / 2 + q * math.cos(a0), S / 2 + q * math.sin(a0)))
        if len(pts) > 3:
            lines.append((pts, 2.6))
    m = polyline_mask(S, lines)
    x, y = grid(S)
    blob = np.exp(-(np.hypot(x, y) / 0.12) ** 2)
    a = np.clip(np.maximum(m * 0.95, blob * 0.9), 0, 1)
    out("VFX_WebSplat", grey(np.ones_like(a), a))


def slime_splat():
    S = 512
    rng = np.random.default_rng(29)
    x, y = grid(S)
    r = np.hypot(x, y)
    th = np.arctan2(y, x)
    n = value_noise(512, 10, rng)
    rad = 0.48 + 0.16 * (sample(n, (th / (2 * math.pi) + 0.5) * 512, 100.0) - 0.5) * 2
    for k in range(7):  # finger blobs
        ang = rng.uniform(-math.pi, math.pi)
        d = np.angle(np.exp(1j * (th - ang)))
        rad = rad + 0.18 * np.exp(-(d / 0.12) ** 2)
    body = smoothstep(rad + 0.02, rad - 0.02, r)
    drops = np.zeros_like(r)
    for _ in range(14):
        ang, d, rr = rng.uniform(-math.pi, math.pi), rng.uniform(0.66, 0.92), rng.uniform(0.02, 0.05)
        px, py = d * math.cos(ang), d * math.sin(ang)
        drops = np.maximum(drops, smoothstep(rr + 0.01, rr - 0.01, np.hypot(x - px, y - py)))
    a = np.clip(body + drops, 0, 1)
    depth = blur(a, 10)
    hl = np.clip(blur(a, 4) - blur(np.roll(np.roll(a, 8, 0), 8, 1), 4), 0, 1)
    v = np.clip(0.55 + 0.35 * depth + 0.9 * hl, 0, 1)
    out("VFX_SlimeSplat", grey(v, a * 0.95))


def summon_circle():
    """Original summon ring for boss minion spawns (white, tint per island): double ring with teeth and a DNA-helix
    band running round it, a ring of 8 dots and a soft centre."""
    S = 512
    x, y = grid(S)
    r = np.hypot(x, y)
    th = np.arctan2(y, x)
    a = np.exp(-((r - 0.93) / 0.016) ** 2) + np.exp(-((r - 0.58) / 0.014) ** 2)
    teeth = (np.cos(th * 16) > 0.75) & (r > 0.93) & (r < 0.985)
    a += teeth * 0.95
    # helix band between r = 0.62 and 0.89: two strands crossing 8 times, with rungs
    mid, amp = 0.755, 0.105
    s1 = mid + amp * np.sin(th * 8)
    s2 = mid - amp * np.sin(th * 8)
    a += np.exp(-((r - s1) / 0.016) ** 2) + np.exp(-((r - s2) / 0.016) ** 2)
    rung = (np.cos(th * 48) > 0.85) & (r > np.minimum(s1, s2)) & (r < np.maximum(s1, s2))
    a += rung * 0.6
    for k in range(8):
        ang = 2 * math.pi * (k + 0.5) / 8
        px, py = 0.42 * math.cos(ang), 0.42 * math.sin(ang)
        a += smoothstep(0.045, 0.035, np.hypot(x - px, y - py))
    a = np.clip(a, 0, 1)
    a = np.maximum(a, 0.16 * (r < 0.93))
    a = np.maximum(a, 0.5 * np.exp(-(r / 0.2) ** 2))
    a = glow_stack(a, radii=(3,), weights=(0.5,))
    out("VFX_SummonCircle", grey(np.ones_like(a), np.clip(a, 0, 1)))


def fog_sheet():
    rng = np.random.default_rng(61)
    S = 512
    n = fbm(S, rng, base=3, octaves=5)
    x, y = grid(S)
    env = smoothstep(1.0, 0.35, np.hypot(x, y * 1.2))
    a = np.clip((n - 0.25) * 1.4, 0, 1) * env * 0.8
    out("VFX_FogSheet", grey(np.ones_like(a) * 0.95, a))


def lava_tile():
    """Tileable lava floor (coloured): dark crust plates with glowing cracks. Use as a Texture, scroll slowly."""
    rng = np.random.default_rng(71)
    S = 512
    # voronoi-ish crust with wrap
    pts = rng.uniform(0, S, (22, 2))
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    d1 = np.full((S, S), 1e9, np.float32)
    d2 = np.full((S, S), 1e9, np.float32)
    for px, py in pts:
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                d = np.hypot(xx - px - ox, yy - py - oy)
                d2 = np.where(d < d1, d1, np.minimum(d2, d))
                d1 = np.minimum(d1, d)
    crack = np.exp(-((d2 - d1) / 6.0) ** 2)
    n = fbm(S, rng, base=6, octaves=4)
    glow = np.clip(crack * 1.2 + 0.25 * (n - 0.5), 0, 1)
    crust = 0.25 + 0.3 * n
    col = ramp(glow, [(0, "#2A0F0A"), (0.35, "#6E1A08"), (0.6, "#FF4A12"), (0.85, "#FFA31F"), (1, "#FFE98A")])
    col = col * (0.6 + crust[..., None]) if False else col
    out("HZ_LavaTile", rgba(col, np.ones((S, S))))


def build_all():
    soft_glow(); spark(); spark_streak(); mote(); hit_star(); shockwave(); ring_thin(); spike_sprite()
    ice_shard(); bubble()
    smoke_4x4()
    smoke_4x4("VFX_PoisonCloud_4x4", seed=19, swirl=2.2, bumps=0.6)
    fire_frames(True); fire_frames(False)
    electric_4x4(); splash_4x4(); bubble_4x4(); frost_mist_4x4(); dissolve_4x4(); dissolve_noise()
    bolt_beam("VFX_BoltBeam_A", 101); bolt_beam("VFX_BoltBeam_B", 202)
    water_trail(); web_strand(); tongue_beam(); lightning_line_beam()
    ground_crack(); web_splat(); slime_splat(); summon_circle(); fog_sheet()
    for n, w, h in MADE:
        print("%-24s %4d x %4d" % (n, w, h))


if __name__ == "__main__":
    build_all()
