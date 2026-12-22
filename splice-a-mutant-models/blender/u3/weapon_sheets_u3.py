"""Update 3: labelled weapon sheets from the icons.

    python u3/weapon_sheets_u3.py OUT_DIR [--quick]

Writes OUT_DIR/Swords_Sheet.png and OUT_DIR/Pistols_Sheet.png (rows = stands, columns = rarities)."""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))
sys.path.insert(0, HERE)
from weapons_data_u3 import WEAPONS, RARITY_COLOURS, RARITIES, STANDS  # noqa: E402

BG = (17, 19, 26)
CARD = (27, 30, 40)


def font(size, name="TitanOne-Regular.ttf"):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def sheet(out, kind, title):
    stands = [s for s in STANDS if s["kind"] == kind]
    cw, ch, lw = 300, 340, 320
    W = lw + 5 * cw + 40
    H = 150 + len(stands) * (ch + 22) + 30
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((W // 2, 60), title, font=font(54), fill=(196, 255, 92), anchor="mm")
    d.text((W // 2, 112), "rows = stands, columns = rarity (odds Common 60 / Uncommon 28 / Rare 9 / Epic 2.7 / "
                          "Legendary 0.3 %)", font=font(22), fill=(170, 176, 196), anchor="mm")
    for r, st in enumerate(stands):
        y0 = 150 + r * (ch + 22)
        d.text((24, y0 + ch // 2 - 22), st["label"], font=font(28), fill=(240, 240, 250), anchor="lm")
        d.text((24, y0 + ch // 2 + 18), st["place"], font=font(20), fill=(150, 156, 176), anchor="lm")
        for c, rar in enumerate(RARITIES):
            w = next(x for x in WEAPONS if x["stand"] == st["id"] and x["rarity"] == rar)
            x0 = lw + c * cw
            col = tuple(int(RARITY_COLOURS[rar][i:i + 2], 16) for i in (1, 3, 5))
            d.rounded_rectangle((x0 + 6, y0, x0 + cw - 6, y0 + ch), 18, fill=CARD, outline=col, width=5)
            d.rounded_rectangle((x0 + 6, y0, x0 + cw - 6, y0 + 38), 18, fill=col)
            d.rectangle((x0 + 6, y0 + 20, x0 + cw - 6, y0 + 38), fill=col)
            d.text((x0 + cw // 2, y0 + 20), rar.upper(), font=font(22), fill=(20, 20, 26), anchor="mm")
            p = os.path.join(out, "icons", "Icon_%s.png" % w["id"])
            if os.path.exists(p):
                ic = Image.open(p).convert("RGBA")
                bb = ic.getbbox()
                if bb:
                    ic = ic.crop(bb)
                s = min(250 / ic.width, 230 / ic.height)
                ic = ic.resize((max(1, int(ic.width * s)), max(1, int(ic.height * s))), Image.LANCZOS)
                im.paste(ic, (x0 + (cw - ic.width) // 2, y0 + 44 + (236 - ic.height) // 2), ic)
            d.text((x0 + cw // 2, y0 + ch - 34), w["name"], font=font(25), fill=(250, 250, 255), anchor="mm")
            key = "trail" if kind == "Sword" else "tracer"
            for k, hx in enumerate(w[key]):
                cc = tuple(int(hx[i:i + 2], 16) for i in (1, 3, 5))
                d.rounded_rectangle((x0 + cw // 2 - 40 + k * 42, y0 + ch - 14, x0 + cw // 2 - 2 + k * 42, y0 + ch - 6),
                                    3, fill=cc)
    im.save(os.path.join(out, "%ss_Sheet.png" % kind))
    print("wrote", os.path.join(out, "%ss_Sheet.png" % kind), im.size)


if __name__ == "__main__":
    out = sys.argv[1]
    sheet(out, "Sword", "SWORDS · 5 SWORD STANDS · 25 SWORDS")
    sheet(out, "Pistol", "PISTOLS · 3 PISTOL STANDS · 15 PISTOLS")
