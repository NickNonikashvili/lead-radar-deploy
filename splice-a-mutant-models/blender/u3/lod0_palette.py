"""
Gradient palette for the Update 3 LOD0 mutant models.

Same 16 x 16 grid and the same colour in every cell as the shared palette (sam/core.py PALETTE), so a LOD0 part
still shows the right colour with the old flat palette. Inside each 32 px cell:
  rows    (top -> bottom)  = light: lit top surfaces -> creases and undersides (baked ambient occlusion)
  columns (left -> right)  = a small colour wobble (-1 .. +1) for subtle skin variation
The gradient sits in the middle 16 x 16 px of each cell (an 8 px flat border of the cell's own colour around it),
so texture filtering and mipmaps never mix in a neighbouring colour.

    python u3/lod0_palette.py OUT_DIR       -> Palette_Gradient.png (+ Palette_Gradient_<Aura>.png for 12 auras)
"""
import colorsys
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from PIL import Image  # noqa: E402

from sam import core  # noqa: E402

GRID, TEX, CELL = core.GRID, core.TEX_SIZE, core.TEX_SIZE // core.GRID
IN0, IN1 = 8, 23            # inner gradient rows / columns (inclusive) inside a 32 px cell
SPAN = IN1 - IN0            # 15

# colours that stay flat (eyes read clean) and colours that never get very dark (teeth, horn tips)
FLAT = {"EyeWhite", "Pupil", "Black"}
LIGHT_RANGE = {             # name -> (darkest factor, brightest factor)
    "Bone": (0.82, 1.08), "OffWhite": (0.80, 1.06), "Cream": (0.80, 1.06), "Snow": (0.78, 1.04),
    "Mouth": (0.70, 1.02), "Maw": (0.62, 1.0), "Gum": (0.70, 1.05), "Tongue": (0.72, 1.05),
}
DEFAULT_RANGE = (0.52, 1.14)
# dark claws and talons get a lighter sheen on their lit side so they read against dark fur
SHEEN = {"Claw": 0.34, "Talon": 0.18, "TalonDark": 0.22, "Black": 0.0, "Obsidian": 0.2, "VoidBlack": 0.14}


def light_factor(name, t):
    lo, hi = LIGHT_RANGE.get(name, DEFAULT_RANGE)
    return lo + (hi - lo) * t


def shade(rgb, name, t, wob):
    """rgb in 0..1, t = light 0 (occluded underside) .. 1 (open top), wob = -1 .. 1 colour wobble."""
    if name in FLAT:
        return rgb
    h, s, v = colorsys.rgb_to_hsv(*rgb)
    f = light_factor(name, t)
    v2 = v * f * (1.0 + 0.045 * wob)
    if v < 0.35:                                           # very dark skins: a little lift on the lit side
        v2 += 0.08 * max(0.0, t - 0.5) / 0.5 * (1.0 - v / 0.35)
    s2 = s * (1.0 + 0.20 * (1.0 - t)) * (1.0 - 0.10 * max(0.0, t - 0.75) / 0.25)   # richer shade, softer top
    if s > 0.08:
        h = (h + 0.010 * wob + 0.012 * (0.5 - t)) % 1.0     # shade leans a touch cooler, wobble shifts hue
    if v2 > 1.0:                                           # over-bright: spend it on a paler colour instead
        s2 *= max(0.0, 1.0 - (v2 - 1.0) * 1.6)
        v2 = 1.0
    r, g, b = colorsys.hsv_to_rgb(h, max(0.0, min(1.0, s2)), max(0.0, min(1.0, v2)))
    sh = SHEEN.get(name, 0.0) * max(0.0, t - 0.6) / 0.4    # glossy lit edge on dark claws
    return (r + (1 - r) * sh * 0.5, g + (1 - g) * sh * 0.5, b + (1 - b) * sh * 0.55)


def make(aura="Normal"):
    frame = 0
    a = aura
    if a.startswith("Rainbow"):
        frame, a = int(a[7:]) - 1, "Rainbow"
    img = Image.new("RGB", (TEX, TEX), (255, 0, 255))
    px = img.load()
    for i in range(GRID * GRID):
        cx, cy = i % GRID, i // GRID
        if i >= len(core.PALETTE):
            continue
        name, hx = core.PALETTE[i]
        base = core.aura_color(core.hex_rgb(hx), a, frame, name)
        for y in range(CELL):
            t = 1.0 - (min(max(y, IN0), IN1) - IN0) / SPAN          # top row = 1 (lit)
            for x in range(CELL):
                w = (min(max(x, IN0), IN1) - IN0) / SPAN * 2 - 1     # -1 .. 1
                r, g, b = shade(base, name, t, w)
                px[cx * CELL + x, cy * CELL + y] = (round(r * 255), round(g * 255), round(b * 255))
    return img


def uv_for(cell_index, t, wob):
    """UV (Blender, v up) inside a cell for light t (0..1) and wobble (-1..1): pixel centres of the inner block."""
    cx, cy = cell_index % GRID, cell_index // GRID
    row = IN0 + round((1.0 - max(0.0, min(1.0, t))) * SPAN) + 0.5          # texel centres: 16 x 16 steps
    col = IN0 + round((max(-1.0, min(1.0, wob)) + 1) / 2 * SPAN) + 0.5
    return ((cx * CELL + col) / TEX, 1.0 - (cy * CELL + row) / TEX)


def cell_of_uv(u, v):
    cx = min(GRID - 1, max(0, int(u * GRID)))
    cy = min(GRID - 1, max(0, int((1.0 - v) * GRID)))
    return cy * GRID + cx


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for aura in core.AURA_TEXTURES:
        nm = "Palette_Gradient.png" if aura == "Normal" else "Palette_Gradient_%s.png" % aura
        make(aura).save(os.path.join(out, nm))
        print("wrote", nm)


if __name__ == "__main__":
    main()
