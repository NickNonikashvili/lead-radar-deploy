"""
Before/after sheets for the Update 3 LOD0 polish (PIL only, no Blender).

    python u3/lod0_sheets.py RENDER_DIR OUT_DIR [Body,Body,... for the close-ups]

RENDER_DIR holds before/<Body>.png, after/<Body>.png, close_before/<Body>.png, close_after/<Body>.png.
Writes OUT_DIR/Before_After_Sheet.png (all bodies, small) and OUT_DIR/closeups/<Body>_Before_After.png.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

FONT = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
BG = (118, 142, 116)          # garden grass, so the shading reads the way it will on the island
PANEL = (28, 31, 38)


def font(sz):
    try:
        return ImageFont.truetype(FONT, sz)
    except Exception:
        return ImageFont.load_default()


def tile(path, size):
    im = Image.new("RGBA", (size, size), BG + (255,))
    if os.path.exists(path):
        r = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS)
        im.alpha_composite(r)
    return im


def order():
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import ast
    src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sam",
                            "models_mutants.py")).read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "BODY_ORDER" for t in node.targets):
            try:
                return ast.literal_eval(node.value)
            except Exception:
                break
    return sorted(f[:-4] for f in os.listdir(os.path.join(sys.argv[1], "after")))


def sheet(rd, out, bodies):
    T = 150
    cols = 8
    cw, ch = T * 2 + 14, T + 34
    rows = (len(bodies) + cols - 1) // cols
    W, H = cols * cw + 20, rows * ch + 110
    im = Image.new("RGB", (W, H), PANEL)
    d = ImageDraw.Draw(im)
    d.text((20, 18), "GROW A MUTANT  -  LOD0 POLISH  (left: before, right: after)", font=font(34),
           fill=(190, 255, 120))
    d.text((20, 62), "Roblox-like light: sun + flat ambient, no ambient occlusion, no bounce light. "
                     "The after shading is baked into the UVs (one shared texture).", font=font(18),
           fill=(200, 205, 215))
    for i, b in enumerate(bodies):
        x = 10 + (i % cols) * cw
        y = 100 + (i // cols) * ch
        im.paste(tile(os.path.join(rd, "before", b + ".png"), T), (x, y))
        im.paste(tile(os.path.join(rd, "after", b + ".png"), T), (x + T + 4, y))
        d.text((x + 2, y + T + 4), b.upper(), font=font(20), fill=(240, 240, 240))
    os.makedirs(out, exist_ok=True)
    im.save(os.path.join(out, "Before_After_Sheet.png"), optimize=True)


def closeups(rd, out, bodies):
    od = os.path.join(out, "closeups")
    os.makedirs(od, exist_ok=True)
    for b in bodies:
        S = 900
        im = Image.new("RGB", (S * 2 + 30, S + 80), PANEL)
        im.paste(tile(os.path.join(rd, "close_before", b + ".png"), S), (10, 70))
        im.paste(tile(os.path.join(rd, "close_after", b + ".png"), S), (S + 20, 70))
        d = ImageDraw.Draw(im)
        d.text((20, 14), b.upper() + "  -  BEFORE", font=font(40), fill=(230, 230, 230))
        d.text((S + 30, 14), "AFTER (LOD0)", font=font(40), fill=(190, 255, 120))
        im.save(os.path.join(od, "%s_Before_After.png" % b), optimize=True)


def main():
    rd, out = sys.argv[1], sys.argv[2]
    bodies = [b for b in order() if os.path.exists(os.path.join(rd, "after", b + ".png"))]
    sheet(rd, out, bodies)
    if len(sys.argv) > 3:
        closeups(rd, out, sys.argv[3].split(","))


if __name__ == "__main__":
    main()
