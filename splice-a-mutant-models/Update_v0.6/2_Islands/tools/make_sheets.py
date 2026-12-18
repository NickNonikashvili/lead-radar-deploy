"""Model sheets for the v0.6 island kits from previews/ and manifest.json (same look as World_Redesign's sheets).

    python tools/make_sheets.py 2_Islands
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

TOOLS = os.path.dirname(os.path.abspath(__file__))
TITAN = os.path.normpath(os.path.join(TOOLS, "..", "..", "..", "blender", "fonts", "TitanOne-Regular.ttf"))
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

SHEETS = [
    ("FrozenWild", "Frozen Wild (Feral Wild II): gate, signs, egg stand, arenas, decor", ("FrozenWild",)),
    ("AbyssWild", "Abyss Wild (Feral Wild III): gate, signs, egg stands, arenas, decor", ("AbyssWild",)),
    ("Portals_and_BossGear", "Portals (locked / open) and boss gear", ("Portals", "BossGear")),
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
    for key, title, cats in SHEETS:
        tiles = []
        for e in man:
            if e["folder"] not in cats:
                continue
            if e["folder"] == "Portals":
                for st in ("Locked", "Open"):
                    tiles.append(("%s  (%s)" % (e["name"], st.lower()),
                                  os.path.join(root, "previews", "states", "%s__%s.png" % (e["name"], st)), e))
            else:
                tiles.append((e["name"], os.path.join(root, "previews", e["name"] + ".png"), e))
        R = (len(tiles) + C - 1) // C
        head = 90
        img = Image.new("RGB", (T * C, head + R * (T + 46)), (34, 38, 46))
        d = ImageDraw.Draw(img)
        d.text((20, 22), title, font=font(TITAN, 36), fill=(240, 244, 248))
        for i, (label, p, e) in enumerate(tiles):
            x, y = (i % C) * T, head + (i // C) * (T + 46)
            if os.path.exists(p):
                ic = Image.open(p).convert("RGBA").resize((T, T))
                img.paste(ic, (x, y), ic)
            nm = label.replace("FrostWild_", "").replace("Abyss_", "").replace("BossGear_", "")
            d.text((x + 8, y + T + 1), nm, font=font(INTER, 16), fill=(220, 226, 232))
            sz = "x".join("%g" % round(v, 1) for v in e["size_studs"])
            d.text((x + 8, y + T + 21), "%s studs  %d tris" % (sz, e["tris"]), font=font(INTER, 13),
                   fill=(150, 160, 176))
        out = os.path.join(root, "Model_Sheet_%s.png" % key)
        img.save(out)
        print(out, len(tiles))


if __name__ == "__main__":
    main()
