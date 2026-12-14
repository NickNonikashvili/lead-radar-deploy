"""Contact sheets of the world kit, one per group, from the build's icons and manifest.

    python world2/make_sheets.py MODELS_DIR      (the --out folder of the world build)
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITAN = os.path.join(HERE, "fonts", "TitanOne-Regular.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

GROUPS = [
    ("Hub_and_Labs", "Hub and labs", ("W2_Hub", "W2_Home")),
    ("Lab_Addons", "Feeding boxes, lab upgrades, lab decor", ("W2_LabAddons",)),
    ("Market_Square", "Market Hall, Lucky Pavilion, Hall of Champions, dock, egg stands",
     ("W2_Market", "W2_Lucky", "W2_Fame", "W2_Dock", "W2_Hatch")),
    ("Street_and_Nature", "Street furniture, plants, rocks, props", ("W2_Street", "W2_Flora", "W2_Props")),
    ("Simulator", "Mutant Simulator: gates, bridges, zone decor, breakables", ("W2_Zone", "W2_SimDecor", "W2_Smash")),
    ("Feral_Wilds", "Feral Wilds: gates, arenas, egg stand, area decor", ("W2_Wilds", "W2_WildsDecor")),
]


def font(p, s):
    try:
        return ImageFont.truetype(p, s)
    except Exception:
        return ImageFont.load_default()


def main():
    root = sys.argv[1]
    man = json.load(open(os.path.join(root, "manifest.json")))
    T, C = 240, 6
    for key, title, cats in GROUPS:
        items = [e for e in man if e["category"] in cats]
        if not items:
            continue
        R = (len(items) + C - 1) // C
        head = 90
        img = Image.new("RGB", (T * C, head + R * (T + 30)), (34, 38, 46))
        d = ImageDraw.Draw(img)
        d.text((20, 22), title, font=font(TITAN, 40), fill=(240, 244, 248))
        for i, e in enumerate(items):
            p = os.path.join(root, "previews", "icons", e["name"] + ".png")
            x, y = (i % C) * T, head + (i // C) * (T + 30)
            if os.path.exists(p):
                ic = Image.open(p).convert("RGBA").resize((T, T))
                img.paste(ic, (x, y), ic)
            d.text((x + 8, y + T + 2), e["name"], font=font(INTER, 17), fill=(220, 226, 232))
        out = os.path.join(root, "Model_Sheet_%s.png" % key)
        img.save(out)
        print(out, len(items))


if __name__ == "__main__":
    main()
