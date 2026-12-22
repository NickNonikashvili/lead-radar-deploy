"""Small numpy + PIL helpers for the Update 3 VFX textures (no other libraries needed)."""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def grid(w, h=None):
    """x, y in [-1, 1] (y up), pixel centres."""
    h = h or w
    xs = (np.arange(w) + 0.5) / w * 2 - 1
    ys = 1 - (np.arange(h) + 0.5) / h * 2
    return np.meshgrid(xs, ys)


def value_noise(size, cells, rng, tile=True):
    """Smooth noise in [0, 1], size x size, `cells` random cells across. Tileable when tile=True."""
    g = rng.random((cells, cells)).astype(np.float32)
    if tile:
        g3 = np.tile(g, (3, 3))
        im = Image.fromarray(g3, "F").resize((size * 3, size * 3), Image.BICUBIC)
        a = np.asarray(im)[size:2 * size, size:2 * size]
    else:
        a = np.asarray(Image.fromarray(g, "F").resize((size, size), Image.BICUBIC))
    return np.clip(a, 0, 1)


def fbm(size, rng, base=4, octaves=5, persistence=0.5, tile=True):
    out = np.zeros((size, size), np.float32)
    amp, total = 1.0, 0.0
    for o in range(octaves):
        cells = base * 2 ** o
        if cells > size:
            break
        out += amp * value_noise(size, cells, rng, tile)
        total += amp
        amp *= persistence
    out /= total
    lo, hi = np.percentile(out, 1), np.percentile(out, 99)
    return np.clip((out - lo) / (hi - lo + 1e-6), 0, 1)


def sample(field, x, y):
    """Bilinear sample of a tileable field at float pixel coords (wraps)."""
    h, w = field.shape
    x = np.mod(x, w)
    y = np.mod(y, h)
    x0 = np.floor(x).astype(int)
    y0 = np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    x1, y1 = (x0 + 1) % w, (y0 + 1) % h
    x0 %= w
    y0 %= h
    a = field[y0, x0] * (1 - fx) + field[y0, x1] * fx
    b = field[y1, x0] * (1 - fx) + field[y1, x1] * fx
    return a * (1 - fy) + b * fy


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def rgba(rgb, a):
    """rgb: (h,w,3) or tuple in 0..1; a: (h,w) 0..1 -> uint8 RGBA array."""
    a = np.clip(a, 0, 1)
    h, w = a.shape
    if not hasattr(rgb, "shape"):
        rgb = np.ones((h, w, 3), np.float32) * np.array(rgb, np.float32)
    out = np.dstack([np.clip(rgb, 0, 1), a])
    return (out * 255 + 0.5).astype(np.uint8)


def grey(v, a):
    return rgba(np.dstack([v, v, v]), a)


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ramp(t, stops):
    """t (array 0..1) -> rgb via [(pos, '#hex'), ...]."""
    t = np.clip(t, 0, 1)
    pos = np.array([p for p, _ in stops])
    cols = np.array([hexrgb(c) for _, c in stops])
    out = np.zeros(t.shape + (3,), np.float32)
    for k in range(3):
        out[..., k] = np.interp(t, pos, cols[:, k])
    return out


def save(arr, path):
    Image.fromarray(arr, "RGBA").save(path, optimize=True)


def atlas(frames, n):
    """frames: list of n*n RGBA uint8 arrays (same size) -> one grid image, left-to-right, top-to-bottom."""
    h, w = frames[0].shape[:2]
    out = np.zeros((h * n, w * n, 4), np.uint8)
    for i, f in enumerate(frames):
        r, c = divmod(i, n)
        out[r * h:(r + 1) * h, c * w:(c + 1) * w] = f
    return out


def blur(a, radius):
    """Gaussian blur of a float array in 0..1 (or any range)."""
    if radius <= 0:
        return a.copy()
    p = int(math.ceil(radius * 3))
    h, w = a.shape
    pad = np.pad(a.astype(np.float64), p, mode="constant")
    H, W = pad.shape
    fy = np.fft.fftfreq(H)[:, None]
    fx = np.fft.fftfreq(W)[None, :]
    g = np.exp(-2 * (math.pi ** 2) * (radius ** 2) * (fx ** 2 + fy ** 2))
    outp = np.real(np.fft.ifft2(np.fft.fft2(pad) * g))
    return outp[p:p + h, p:p + w].astype(np.float32)


def draw_mask(size, fn, ss=4):
    """Supersampled PIL drawing -> float mask 0..1. fn(draw, scale) draws in white on black."""
    W, H = (size, size) if not hasattr(size, "__len__") else size
    im = Image.new("L", (W * ss, H * ss), 0)
    d = ImageDraw.Draw(im)
    fn(d, ss)
    im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255


def bolt_points(p0, p1, rng, depth=6, rough=0.32):
    """Midpoint-displacement lightning between two points (lists of (x, y))."""
    pts = [np.array(p0, float), np.array(p1, float)]
    disp = rough * np.linalg.norm(pts[1] - pts[0])
    for _ in range(depth):
        new = [pts[0]]
        for a, b in zip(pts[:-1], pts[1:]):
            m = (a + b) / 2
            d = b - a
            n = np.array([-d[1], d[0]])
            n /= (np.linalg.norm(n) + 1e-9)
            m = m + n * rng.uniform(-disp, disp)
            new += [m, b]
        pts = new
        disp *= 0.55
    return [tuple(p) for p in pts]


def polyline_mask(size, lines, ss=4):
    """lines: list of (points, width) in pixel units -> mask with round joints."""
    def fn(d, s):
        for pts, wdt in lines:
            P = [(x * s, y * s) for x, y in pts]
            ww = max(1, int(round(wdt * s)))
            d.line(P, fill=255, width=ww, joint="curve")
            r = ww / 2
            for x, y in (P[0], P[-1]):
                d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return draw_mask(size, fn, ss)


def glow_stack(core, radii=(2, 6, 16), weights=(0.9, 0.6, 0.35)):
    """Add soft glow around a 0..1 mask."""
    out = core.copy()
    for r, w in zip(radii, weights):
        out = np.maximum(out, np.clip(blur(core, r) * w * 2.2, 0, 1))
    return np.clip(out, 0, 1)


def tri_wave(t):
    return 1 - abs((t % 1.0) * 2 - 1)


def lerp(a, b, t):
    return a + (b - a) * t


def ease_out(t):
    return 1 - (1 - t) ** 3


def hard_alpha_edges(a, lo=0.02):
    a = a.copy()
    a[a < lo] = 0
    return a


def rotate_xy(x, y, ang):
    c, s = math.cos(ang), math.sin(ang)
    return x * c - y * s, x * s + y * c
