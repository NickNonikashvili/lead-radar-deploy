"""Particle / texture images for the island effects (white, tint them with Color in Roblox).

    python tools/make_particles.py particles
Snowflake.png (64), Bubble.png (64), Caustics.png (512, tiles seamlessly; use on a Texture, StudsPerTile 24).
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def snowflake(path, S=64):
    im = Image.new("L", (S * 4, S * 4), 0)
    d = ImageDraw.Draw(im)
    c = S * 2
    for k in range(6):
        a = math.radians(90 + k * 60)
        x1, y1 = c + math.cos(a) * S * 1.5, c - math.sin(a) * S * 1.5
        d.line([(c, c), (x1, y1)], fill=255, width=int(S * 0.22))
        for f in (0.55, 0.85):
            bx, by = c + math.cos(a) * S * 1.5 * f, c - math.sin(a) * S * 1.5 * f
            for s in (-1, 1):
                b2 = a + s * math.radians(45)
                d.line([(bx, by), (bx + math.cos(b2) * S * 0.35, by - math.sin(b2) * S * 0.35)], fill=255,
                       width=int(S * 0.14))
    d.ellipse([c - S * 0.35, c - S * 0.35, c + S * 0.35, c + S * 0.35], fill=255)
    im = im.filter(ImageFilter.GaussianBlur(S * 0.12)).resize((S, S), Image.LANCZOS)
    glow = Image.new("L", (S, S), 0)
    ImageDraw.Draw(glow).ellipse([S * 0.18, S * 0.18, S * 0.82, S * 0.82], fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(S * 0.12))
    a = np.maximum(np.asarray(im), np.asarray(glow))
    out = Image.merge("RGBA", [Image.new("L", (S, S), 255)] * 3 + [Image.fromarray(a.astype(np.uint8))])
    out.save(path)


def bubble(path, S=64):
    big = S * 4
    im = Image.new("L", (big, big), 0)
    d = ImageDraw.Draw(im)
    m = big * 0.08
    d.ellipse([m, m, big - m, big - m], outline=235, width=int(big * 0.06))
    d.ellipse([big * 0.25, big * 0.2, big * 0.45, big * 0.38], fill=255)
    fill = Image.new("L", (big, big), 0)
    ImageDraw.Draw(fill).ellipse([m, m, big - m, big - m], fill=40)
    a = np.maximum(np.asarray(im.filter(ImageFilter.GaussianBlur(big * 0.012))), np.asarray(fill))
    a = Image.fromarray(a.astype(np.uint8)).resize((S, S), Image.LANCZOS)
    out = Image.merge("RGBA", [Image.new("L", (S, S), 255)] * 3 + [a])
    out.save(path)


def _cells(S, cells, seed, width):
    rng = np.random.default_rng(seed)
    pts = (np.stack(np.meshgrid(np.arange(cells), np.arange(cells)), -1).reshape(-1, 2) + rng.uniform(0.15, 0.85, (
        cells * cells, 2))) / cells
    yy, xx = np.mgrid[0:S, 0:S] / S
    best = np.full((S, S), 9.0)
    second = np.full((S, S), 9.0)
    for p in pts:
        for ox in (-1, 0, 1):
            for oy in (-1, 0, 1):
                dx = xx - (p[0] + ox)
                dy = yy - (p[1] + oy)
                dd = np.sqrt(dx * dx + dy * dy)
                second = np.where(dd < best, best, np.minimum(second, dd))
                best = np.minimum(best, dd)
    edge = second - best
    return np.clip(1.0 - edge / width, 0, 1) ** 2.2


def caustics(path, S=512):
    v = np.maximum(_cells(S, 8, 4, 0.022), 0.55 * _cells(S, 5, 9, 0.03))
    a = Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.4))
    out = Image.merge("RGBA", [Image.new("L", (S, S), 255)] * 3 + [a])
    out.save(path)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    snowflake(os.path.join(out, "Snowflake.png"))
    bubble(os.path.join(out, "Bubble.png"))
    caustics(os.path.join(out, "Caustics.png"))
    print("written", out)
