"""Boss telegraph decals and hazard pools / floor tiles.

    python3 make_decals.py      (writes ../telegraphs/*.png and ../hazards/*.png)

Telegraphs: <Shape>_Outline shows the whole danger area (faint fill + bright edge); <Shape>_Fill is the part that
grows during the wind-up. Red #FF3B3B by default; *_CB is the colour-blind-safe set (yellow-white stripes, dark edge).
Shapes: Circle, Ring (safe hole in the middle, inner radius = 45% of the outer), Line (long axis = image Y, the far
end at the top, chevrons point that way), Cone90 (724 x 512) and Cone60 (512 x 512): apex at the bottom centre of the
image, radius = image height.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vfxlib import blur, fbm, grid, hexrgb, ramp, rgba, sample, save, smoothstep, value_noise  # noqa

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TG = os.path.join(ROOT, "telegraphs")
HZ = os.path.join(ROOT, "hazards")
os.makedirs(TG, exist_ok=True)
os.makedirs(HZ, exist_ok=True)

RED = hexrgb("#FF3B3B")
RED_HOT = hexrgb("#FF8A7A")
YEL = hexrgb("#FFE14D")
WHITE = (1.0, 1.0, 1.0)
DARK = hexrgb("#1A1A22")
RING_IN = 0.45


# ------------------------------------------------------------------ shape fields: signed distance in pixels (<0 inside)
M = 6  # margin in pixels


def pix(W, H):
    xs = np.arange(W) + 0.5
    ys = np.arange(H) + 0.5
    return np.meshgrid(xs, ys)  # px right, py down


def sd_circle(W, H):
    px, py = pix(W, H)
    R = W / 2 - M
    return np.hypot(px - W / 2, py - H / 2) - R


def sd_ring(W, H):
    px, py = pix(W, H)
    R = W / 2 - M
    r = np.hypot(px - W / 2, py - H / 2)
    return np.maximum(r - R, RING_IN * R - r)


def sd_line(W, H):
    px, py = pix(W, H)
    return np.maximum(np.abs(px - W / 2) - (W / 2 - M * 2), np.abs(py - H / 2) - (H / 2 - M))


def sd_cone(deg):
    half = math.radians(deg / 2)

    def f(W, H):
        px, py = pix(W, H)
        R = H - M - 2  # apex at the bottom centre, radius = image height
        ax, ay = W / 2, H - 2
        dx, dy = px - ax, ay - py  # dy up
        r = np.hypot(dx, dy)
        ang = np.arctan2(np.abs(dx), dy)
        d_arc = r - R
        d_side = r * np.sin(np.clip(ang - half, -math.pi / 2, math.pi / 2))
        return np.maximum(d_arc, d_side)
    return f


SHAPES = {
    "Circle": (sd_circle, (512, 512)),
    "Ring": (sd_ring, (512, 512)),
    "Line": (sd_line, (256, 1024)),
    "Cone90": (sd_cone(90), (724, 512)),  # 90 degree cone: width = 1.414 x height
    "Cone60": (sd_cone(60), (512, 512)),
}


def field(shape):
    fn, (W, H) = SHAPES[shape]
    x, y = grid(W, H)
    return x, y, fn(W, H), (W, H)


def stripes(x, y, W, H, period=34):
    u = (x + 1) / 2 * W + (1 - y) / 2 * H
    return (np.mod(u, period) < period / 2).astype(np.float32)


def chevrons(x, y, W, H):
    """Arrow chevrons along the line pointing to the far end (top)."""
    py = (1 - y) / 2 * H  # 0 at the top
    px = (x + 1) / 2 * W - W / 2
    m = np.zeros_like(x)
    for c in range(4):
        cy = H * (0.2 + 0.2 * c)
        v = py - cy - np.abs(px) * 0.55
        m = np.maximum(m, ((v > 0) & (v < 26) & (np.abs(px) < W * 0.32)).astype(np.float32))
    return blur(m, 1.0)


def make_telegraph(shape):
    x, y, d, (W, H) = field(shape)
    inside = smoothstep(1.0, -1.0, d)
    edge_w = 14 if shape != "Line" else 10
    edge = smoothstep(1.0, -1.0, d) * smoothstep(-edge_w - 1, -edge_w + 1, d)
    inner_glow = np.exp(-(np.maximum(-d, 0) / 40.0)) * inside
    extra = chevrons(x, y, W, H) * inside if shape == "Line" else 0

    # red outline: faint fill, brighter near the edge, solid edge band
    a = np.clip(0.2 * inside + 0.3 * inner_glow + 0.95 * edge + 0.35 * extra, 0, 1)
    col = np.ones((H, W, 3), np.float32) * np.array(RED, np.float32)
    col = col + (np.array(RED_HOT) - np.array(RED)) * edge[..., None] * 0.6
    save(rgba(col, a), os.path.join(TG, "TG_%s_Outline.png" % shape))

    # red fill: solid, a bright rim so the growing front reads
    a = np.clip(0.5 * inside + 0.4 * edge, 0, 1)
    col = np.ones((H, W, 3), np.float32) * np.array(RED, np.float32)
    col = col + (np.array(RED_HOT) - np.array(RED)) * edge[..., None]
    save(rgba(col, a), os.path.join(TG, "TG_%s_Fill.png" % shape))

    # colour-blind safe: yellow / white stripes, dark outer line + yellow edge
    st = stripes(x, y, W, H)
    dark_line = smoothstep(1.0, -1.0, d) * smoothstep(-5, -3, d)
    ybar = smoothstep(-5, -3, -d - 0) * 0  # placeholder (kept for clarity)
    edge2 = smoothstep(-3, -1, d) * smoothstep(-edge_w - 4, -edge_w - 2, d) * 0 + \
        smoothstep(-4.0, -6.0, d) * smoothstep(-edge_w - 6, -edge_w - 4, d)
    col = np.ones((H, W, 3), np.float32) * np.array(YEL, np.float32)
    col = col * (1 - st[..., None] * inside[..., None] * (1 - edge2[..., None])) + \
        np.array(WHITE) * st[..., None] * inside[..., None] * (1 - edge2[..., None])
    col = col * (1 - dark_line[..., None]) + np.array(DARK) * dark_line[..., None]
    a = np.clip(0.28 * inside + 0.95 * np.maximum(edge2, dark_line) + 0.4 * extra, 0, 1)
    if shape == "Line":
        col = col * (1 - extra[..., None] * 0.0)
    save(rgba(col, a), os.path.join(TG, "TG_%s_Outline_CB.png" % shape))
    a = np.clip(0.55 * inside + 0.4 * np.maximum(edge2, dark_line), 0, 1)
    save(rgba(col, a), os.path.join(TG, "TG_%s_Fill_CB.png" % shape))
    del ybar


# ------------------------------------------------------------------ hazards
def pool_mask(S, rng, rough=0.08):
    x, y = grid(S)
    r = np.hypot(x, y)
    th = np.arctan2(y, x)
    n = value_noise(512, 9, rng)
    rad = 0.86 + rough * (sample(n, (th / (2 * math.pi) + 0.5) * 512, 64.0) - 0.5) * 2
    return x, y, r, smoothstep(rad + 0.03, rad - 0.03, r), rad


def fire_pool():
    rng = np.random.default_rng(81)
    S = 512
    x, y, r, m, rad = pool_mask(S, rng)
    n = fbm(S, rng, base=5, octaves=5)
    heat = np.clip(0.35 + 0.65 * n * (1 - (r / rad) ** 3) + 0.35 * np.exp(-((r - rad * 0.92) / 0.05) ** 2), 0, 1)
    col = ramp(heat, [(0, "#3A0D06"), (0.35, "#A3200B"), (0.6, "#FF4A12"), (0.82, "#FF9A1F"), (1, "#FFE15C")])
    save(rgba(col, m * 0.92), os.path.join(HZ, "HZ_FirePool.png"))


def fire_tile():
    rng = np.random.default_rng(82)
    S = 512
    n = fbm(S, rng, base=4, octaves=5)
    n2 = fbm(S, rng, base=8, octaves=3)
    heat = np.clip(n * 0.8 + n2 * 0.35 - 0.1, 0, 1)
    col = ramp(heat, [(0, "#2A0B06"), (0.4, "#8E1A0A"), (0.62, "#FF4A12"), (0.82, "#FF9A1F"), (1, "#FFE15C")])
    save(rgba(col, np.ones((S, S))), os.path.join(HZ, "HZ_FireTile.png"))


def ice_pool():
    rng = np.random.default_rng(83)
    S = 512
    x, y, r, m, rad = pool_mask(S, rng, rough=0.05)
    n = fbm(S, rng, base=4, octaves=5)
    # cracks: thin lines from a ridged noise
    n2 = fbm(S, rng, base=6, octaves=4)
    ridge = np.exp(-((n2 - 0.5) / 0.025) ** 2)
    rim = np.exp(-((r - rad * 0.93) / 0.06) ** 2)
    v = np.clip(0.35 + 0.4 * n + 0.6 * ridge + 0.7 * rim, 0, 1)
    col = ramp(v, [(0, "#3D8FD6"), (0.45, "#8FD8FF"), (0.8, "#DDF6FF"), (1, "#FFFFFF")])
    save(rgba(col, m * 0.9), os.path.join(HZ, "HZ_IcePool.png"))


def ice_tile():
    rng = np.random.default_rng(84)
    S = 512
    n = fbm(S, rng, base=4, octaves=5)
    n2 = fbm(S, rng, base=6, octaves=4)
    ridge = np.exp(-((n2 - 0.5) / 0.025) ** 2)
    v = np.clip(0.35 + 0.45 * n + 0.6 * ridge, 0, 1)
    col = ramp(v, [(0, "#3D8FD6"), (0.45, "#8FD8FF"), (0.8, "#DDF6FF"), (1, "#FFFFFF")])
    save(rgba(col, np.ones((S, S))), os.path.join(HZ, "HZ_IceTile.png"))


def acid_pool():
    rng = np.random.default_rng(85)
    S = 512
    x, y, r, m, rad = pool_mask(S, rng, rough=0.1)
    n = fbm(S, rng, base=5, octaves=5)
    rim = np.exp(-((r - rad * 0.9) / 0.05) ** 2)
    v = np.clip(0.3 + 0.5 * n + 0.6 * rim, 0, 1)
    col = ramp(v, [(0, "#0E4A2B"), (0.4, "#1E8A50"), (0.7, "#86FF3D"), (1, "#E2FFB0")])
    bub = np.zeros_like(r)
    for _ in range(30):
        ang, d, rr = rng.uniform(-math.pi, math.pi), rng.uniform(0, 0.75), rng.uniform(0.015, 0.045)
        px, py = d * math.cos(ang), d * math.sin(ang)
        q = np.hypot(x - px, y - py)
        bub = np.maximum(bub, np.exp(-((q - rr) / 0.006) ** 2) + 0.35 * (q < rr))
    col = np.clip(col + bub[..., None] * np.array(hexrgb("#E2FFB0")) * 0.6, 0, 1)
    save(rgba(col, m * 0.9), os.path.join(HZ, "HZ_AcidPool.png"))


def acid_tile():
    rng = np.random.default_rng(86)
    S = 512
    n = fbm(S, rng, base=4, octaves=5)
    n2 = fbm(S, rng, base=10, octaves=3)
    v = np.clip(0.25 + 0.55 * n + 0.3 * np.exp(-((n2 - 0.5) / 0.04) ** 2), 0, 1)
    col = ramp(v, [(0, "#0E4A2B"), (0.4, "#1E8A50"), (0.7, "#86FF3D"), (1, "#E2FFB0")])
    save(rgba(col, np.ones((S, S))), os.path.join(HZ, "HZ_AcidTile.png"))


def lava_tile():
    """Monster Arena 'lava floor' event: dark crust plates with glowing cracks (tileable)."""
    rng = np.random.default_rng(71)
    S = 512
    pts = []
    while len(pts) < 20:  # keep seeds apart (with wrap) so no cell is a thin sliver
        p = rng.uniform(0, S, 2)
        ok = True
        for q in pts:
            d = np.abs(p - q)
            d = np.minimum(d, S - d)
            if np.hypot(*d) < 70:
                ok = False
                break
        if ok:
            pts.append(p)
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    d1 = np.full((S, S), 1e9, np.float32)
    d2 = np.full((S, S), 1e9, np.float32)
    for px, py in pts:
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                d = np.hypot(xx - px - ox, yy - py - oy)
                d2 = np.where(d < d1, d1, np.minimum(d2, d))
                d1 = np.minimum(d1, d)
    crack = np.exp(-((d2 - d1) / 7.0) ** 2)
    n = fbm(S, rng, base=6, octaves=4)
    glow = np.clip(crack * 1.15 + 0.2 * (n - 0.5), 0, 1)
    col = ramp(glow, [(0, "#24100C"), (0.3, "#4A1A10"), (0.55, "#D8320F"), (0.8, "#FF9A1F"), (1, "#FFE98A")])
    crust = (0.85 + 0.3 * (n - 0.5))[..., None]
    col = np.where(glow[..., None] < 0.3, col * crust, col)
    save(rgba(np.clip(col, 0, 1), np.ones((S, S))), os.path.join(HZ, "HZ_LavaTile.png"))


if __name__ == "__main__":
    for s in SHAPES:
        make_telegraph(s)
    fire_pool(); fire_tile(); ice_pool(); ice_tile(); acid_pool(); acid_tile(); lava_tile()
    print(sorted(os.listdir(TG)))
    print(sorted(os.listdir(HZ)))
