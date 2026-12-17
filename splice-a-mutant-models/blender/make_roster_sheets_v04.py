"""
v0.4 presentation sheets from roster_v04.py and the rendered icons.

    python make_roster_sheets_v04.py ICON_DIR OUT_DIR [--cell 240] [--showcase DIR]

ICON_DIR holds Body_<Name>.png, Trait_<Id>.png and Mutation_<Id>.png (512 px renders from build.py --render).
Writes into OUT_DIR:
    Roster_64.png        all 64 bodies, weakest first, NEW on the 32 new ones
    Tier_Sheet_64.png    the 64 bodies in their 12 tiers, one tier per row
    New_Bodies_32.png    only the new bodies, in their tiers
    Traits_v04.png       the 16 new traits: rarity, bonus, slot, pet perk
    Mutations_v04.png    the 12 mutations: income multiplier and how to get each
    Mutations_Showcase.png  with --showcase DIR: each mutation on a few bodies, from DIR/<Body>__<Mutation>.png
                         (kit renders with only that mutation, e.g. from SAM_KIT_ONLY=Mutation_<Id>)
"""
import os
import sys
import textwrap

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sam import roster_v04 as R  # noqa: E402

ICONS, OUT = sys.argv[1], sys.argv[2]
CELL = int(sys.argv[sys.argv.index("--cell") + 1]) if "--cell" in sys.argv else 240
FONTS = os.path.join(HERE, "fonts") + os.sep
os.makedirs(OUT, exist_ok=True)

BG, CARD = "#07090C", "#11151C"
title_f = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 54)
sub_f = ImageFont.truetype(FONTS + "TitanOne-Regular.ttf", 24)
tier_f = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 20)
band_f = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 32)
name_f = ImageFont.truetype(FONTS + "TitanOne-Regular.ttf", 26 if CELL >= 240 else 22)
pow_f = ImageFont.truetype(FONTS + "TitanOne-Regular.ttf", 18)
small_f = ImageFont.truetype(FONTS + "TitanOne-Regular.ttf", 15)
new_f = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 18)
DARK_TIERS = ("Cosmic", "Glitched")
RARITY_COL = dict(common="#9EA3B8", uncommon="#5CC23A", rare="#4FA8FF", epic="#A27BFF", legendary="#FFB020")


def hexc(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def fmt(p):
    return ("%g" % p) if p < 1000 else format(int(p), ",")


def tier_col(tier):
    return R.TIER_COLOR[R.TIERS.index(tier)]


def tier_label(tier):
    return R.TIER12_NAME if tier == "Glitched" else tier.upper()


def card(icon, col, label, name, lines, new=False, dark=False, extra_h=0):
    """A dark rounded card: optional top label band, the icon, the name and up to two short lines."""
    H = CELL + 64 + extra_h
    c = Image.new("RGBA", (CELL, H), hexc(CARD))
    d = ImageDraw.Draw(c)
    glow = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([CELL * 0.1, CELL * 0.25, CELL * 0.9, CELL * 0.95], fill=hexc(col, 70))
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(CELL * 0.12)))
    top = 30 if label else 12
    if icon and os.path.exists(icon):
        art = Image.open(icon).convert("RGBA").resize((CELL - 16, CELL - 16), Image.LANCZOS)
        c.alpha_composite(art, (8, top))
    else:
        d.text((CELL // 2, CELL // 2), "missing", font=pow_f, fill=hexc("#FF4F4F"), anchor="mm")
    if label:
        d.rectangle([0, 0, CELL, 28], fill=hexc("#05060A", 235) if dark else hexc(col, 235))
        d.text((CELL // 2, 15), label, font=tier_f, fill=hexc(col) if dark else hexc("#0B0D10"), anchor="mm")
    if new:
        d.rounded_rectangle([8, top + 6, 66, top + 30], 8, fill=hexc("#FF4F7B"))
        d.text((37, top + 18), "NEW", font=new_f, fill=hexc("#FFFFFF"), anchor="mm")
    y = CELL + 6 + (top - 30)
    d.text((CELL // 2, y + 16), name.upper(), font=name_f, fill=hexc("#FFFFFF"), anchor="mm",
           stroke_width=3, stroke_fill=hexc("#000000"))
    for i, (txt, fcol, f) in enumerate(lines):
        d.text((CELL // 2, y + 42 + i * 20), txt, font=f, fill=hexc(fcol), anchor="mm")
    border = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(border).rounded_rectangle([1, 1, CELL - 2, H - 2], 14, outline=hexc(col), width=3)
    c.alpha_composite(border)
    mask = Image.new("L", c.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CELL - 1, H - 1], 14, fill=255)
    return c, mask


def body_card(b, label=True):
    col = tier_col(b["tier"])
    return card(os.path.join(ICONS, "Body_%s.png" % b["name"]), col, tier_label(b["tier"]) if label else None,
                b["name"], [("POWER " + fmt(b["power"]), "#FFE58A", pow_f)], new=b["new"],
                dark=b["tier"] in DARK_TIERS)


PAD, HEAD = 14, 120


def header(im, text, sub=None):
    d = ImageDraw.Draw(im)
    W = im.size[0]
    d.text((W // 2, 50), text, font=title_f, fill=hexc("#C6FF4D"), anchor="mm", stroke_width=3,
           stroke_fill=hexc("#000000"))
    if sub:
        d.text((W // 2, 98), sub, font=sub_f, fill=hexc("#B8C0D0"), anchor="mm")


def grid(cards, cols, title, sub, path):
    rows = (len(cards) + cols - 1) // cols
    ch = cards[0][0].size[1]
    W = cols * CELL + (cols + 1) * PAD
    H = HEAD + rows * ch + (rows + 1) * PAD
    im = Image.new("RGBA", (W, H), hexc(BG))
    header(im, title, sub)
    for i, (c, m) in enumerate(cards):
        r, k = divmod(i, cols)
        im.paste(c, (PAD + k * (CELL + PAD), HEAD + PAD + r * (ch + PAD)), m)
    im.convert("RGB").save(path, optimize=True)
    print("wrote", path, im.size)


def tier_rows(bodies, title, sub, path, slots=8):
    """One band + row of cards per tier."""
    BAND, GAP = 50, 26
    tiers = [t for t in R.TIERS if any(b["tier"] == t for b in bodies)]
    block_w = slots * CELL + (slots - 1) * PAD
    W = block_w + 2 * 40
    row_h = BAND + 10 + CELL + 64
    H = HEAD + 20 + len(tiers) * row_h + (len(tiers) - 1) * GAP + 40
    im = Image.new("RGBA", (W, H), hexc(BG))
    header(im, title, sub)
    d = ImageDraw.Draw(im)
    for r, tier in enumerate(tiers):
        col, dark = tier_col(tier), tier in DARK_TIERS
        y0 = HEAD + 20 + r * (row_h + GAP)
        band = Image.new("RGBA", (block_w, BAND), (0, 0, 0, 0))
        bd = ImageDraw.Draw(band)
        for x in range(block_w):
            a = int(235 * max(0.0, 1 - x / block_w) ** 1.4) + 20
            bd.line([(x, 0), (x, BAND)], fill=hexc("#05060A" if dark else col, min(a, 255)))
        bd.rounded_rectangle([0, 0, block_w - 1, BAND - 1], 12, outline=hexc(col), width=3)
        mk = Image.new("L", band.size, 0)
        ImageDraw.Draw(mk).rounded_rectangle([0, 0, block_w - 1, BAND - 1], 12, fill=255)
        im.paste(band, (40, y0), ImageChops.multiply(mk, band.getchannel("A")))
        n = R.TIERS.index(tier) + 1
        d.text((62, y0 + BAND // 2 + 1), "%d  %s" % (n, tier_label(tier)), font=band_f,
               fill=hexc(col) if dark else hexc("#0B0D10"), anchor="lm")
        tb = [b for b in bodies if b["tier"] == tier]
        nn = sum(1 for b in tb if b["new"])
        txt = "%d BODIES" % len(tb) + ("  (%d NEW)" % nn if nn and nn != len(tb) else "")
        d.text((40 + block_w - 20, y0 + BAND // 2 + 1), txt, font=tier_f, fill=hexc(col), anchor="rm")
        for j, b in enumerate(tb):
            c, m = body_card(b, label=False)
            im.paste(c, (40 + j * (CELL + PAD), y0 + BAND + 10), m)
    im.convert("RGB").save(path, optimize=True)
    print("wrote", path, im.size)


bodies = R.ALL_BODIES
grid([body_card(b) for b in bodies], 8, "GROW A MUTANT  ·  64 MUTANTS  ·  12 TIERS",
     "the 32 new bodies are marked NEW", os.path.join(OUT, "Roster_64.png"))
tier_rows(bodies, "GROW A MUTANT  ·  THE 12 TIERS", "64 bodies, weakest first in each tier",
          os.path.join(OUT, "Tier_Sheet_64.png"))
tier_rows([b for b in bodies if b["new"]], "32 NEW MUTANTS", "v0.4 roster expansion",
          os.path.join(OUT, "New_Bodies_32.png"), slots=3)

trait_cards = []
for tid, name, rarity, slot, bonus, perk, look in R.NEW_TRAITS:
    col = RARITY_COL[rarity]
    trait_cards.append(card(os.path.join(ICONS, "Trait_%s.png" % tid), col, rarity.upper(), name,
                            [("+%d%%  ·  %s" % (bonus, perk), "#FFE58A", pow_f),
                             ("slot: %s" % slot.replace("_", " "), "#9AA4B8", small_f)], extra_h=20))
grid(trait_cards, 8, "16 NEW TRAITS", "rarity, income and power bonus, pet perk, slot",
     os.path.join(OUT, "Traits_v04.png"))

mut_cards = []
MUT_COL = dict(Frozen="#9ADFFF", Overgrown="#7BAF5B", Fossilized="#C2BDB1", Shocked="#FFE83D", Moonlit="#D8DBEF",
               Molten="#FF7A1A", Crystallized="#F7A8FF", Ghostly="#C9F4FF", Cursed="#B04DFF", Radiant="#FFC93D",
               Galactic="#6A2DB8", Corrupted="#00F0FF")
for mid, name, mult, how, look in R.MUTATIONS:
    col = MUT_COL.get(mid, "#FFFFFF")
    short = how.split(":")[0].split(" (")[0]
    lines = [("x%g income" % mult, "#FFE58A", pow_f)]
    for ln in textwrap.wrap(short, 26)[:2]:
        lines.append((ln, "#9AA4B8", small_f))
    mut_cards.append(card(os.path.join(ICONS, "Mutation_%s.png" % mid), col, "MUTATION", name, lines, extra_h=40))
grid(mut_cards, 6, "12 MUTATIONS", "a look the mutant catches in the world, with an income bonus",
     os.path.join(OUT, "Mutations_v04.png"))


def showcase(src, path, bodies=("Wolf", "Owl", "Mammoth", "Minotaur"), cols=3, sc=210):
    """Each mutation on the same few bodies: one block per mutation, 3 blocks across."""
    pad, band = 10, 46
    bw = len(bodies) * sc + (len(bodies) + 1) * pad
    bh = band + sc + 2 * pad
    rows = (len(R.MUTATIONS) + cols - 1) // cols
    W = cols * bw + (cols + 1) * PAD
    H = HEAD + 40 + rows * bh + (rows + 1) * PAD
    im = Image.new("RGBA", (W, H), hexc(BG))
    header(im, "12 MUTATIONS ON ANY BODY", "every mutation fits every one of the 64 bodies; shown here on "
           + ", ".join(bodies[:-1]) + " and " + bodies[-1])
    for i, (mid, name, mult, how, look) in enumerate(R.MUTATIONS):
        col = MUT_COL.get(mid, "#FFFFFF")
        r, k = divmod(i, cols)
        x0, y0 = PAD + k * (bw + PAD), HEAD + 40 + PAD + r * (bh + PAD)
        blk = Image.new("RGBA", (bw, bh), hexc(CARD))
        d = ImageDraw.Draw(blk)
        d.rectangle([0, 0, bw, band], fill=hexc(col, 235))
        txt_col = "#FFFFFF" if mid in ("Galactic", "Cursed") else "#0B0D10"
        d.text((16, band // 2), name.upper(), font=band_f, fill=hexc(txt_col), anchor="lm")
        d.text((bw - 16, band // 2), "x%g INCOME" % mult, font=tier_f, fill=hexc(txt_col), anchor="rm")
        for j, b in enumerate(bodies):
            f = os.path.join(src, "%s__%s.png" % (b, mid))
            cx = pad + j * (sc + pad)
            glow = Image.new("RGBA", (sc, sc), (0, 0, 0, 0))
            ImageDraw.Draw(glow).ellipse([sc * 0.1, sc * 0.2, sc * 0.9, sc * 0.95], fill=hexc(col, 55))
            blk.alpha_composite(glow.filter(ImageFilter.GaussianBlur(sc * 0.12)), (cx, band + pad))
            if os.path.exists(f):
                art = Image.open(f).convert("RGBA")
                box = art.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()   # skip the faint shadow
                if box:
                    side = int(max(box[2] - box[0], box[3] - box[1]) * 1.1)
                    cxm, cym = (box[0] + box[2]) // 2, (box[1] + box[3]) // 2
                    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
                    sq.alpha_composite(art.crop((cxm - side // 2, cym - side // 2, cxm - side // 2 + side,
                                                 cym - side // 2 + side)))
                    art = sq
                art = art.resize((sc, sc), Image.LANCZOS)
                fade = Image.new("L", (sc, sc), 0)      # fade the cut-off shadow out toward the edges
                ImageDraw.Draw(fade).rectangle([sc * 0.1, sc * 0.1, sc * 0.9, sc * 0.9], fill=255)
                fade = fade.filter(ImageFilter.GaussianBlur(sc * 0.05))
                art.putalpha(ImageChops.multiply(art.getchannel("A"), fade))
                blk.alpha_composite(art, (cx, band + pad))
            else:
                d.text((cx + sc // 2, band + pad + sc // 2), "missing", font=pow_f, fill=hexc("#FF4F4F"), anchor="mm")
        border = Image.new("RGBA", blk.size, (0, 0, 0, 0))
        ImageDraw.Draw(border).rounded_rectangle([1, 1, bw - 2, bh - 2], 14, outline=hexc(col), width=3)
        blk.alpha_composite(border)
        mask = Image.new("L", blk.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], 14, fill=255)
        im.paste(blk, (x0, y0), mask)
    im.convert("RGB").save(path, optimize=True)
    print("wrote", path, im.size)


if "--showcase" in sys.argv:
    showcase(sys.argv[sys.argv.index("--showcase") + 1], os.path.join(OUT, "Mutations_Showcase.png"))
