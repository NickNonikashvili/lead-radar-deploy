"""Presentation sheet of the 32 bodies: dark cards in tier order with tier colour, name and power.
usage: python make_tier_sheet.py ../previews/icons ../marketing/Tier_Sheet.png --by-tier --cell 240
       python make_tier_sheet.py ICON_DIR OUT.png [--cols 8] [--cell 300] [--by-tier]"""
import os
import sys
import random
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ICONS, OUT = sys.argv[1], sys.argv[2]
COLS = int(sys.argv[sys.argv.index("--cols") + 1]) if "--cols" in sys.argv else 8
CELL = int(sys.argv[sys.argv.index("--cell") + 1]) if "--cell" in sys.argv else 300
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts") + os.sep

TIERS = [  # name, glow colour, bodies with power
    ("Common", "#9EA3B8", [("Blob", 1), ("Beetle", 1.5), ("Rat", 2), ("Slug", 2.5)]),
    ("Uncommon", "#5CC23A", [("Scorpion", 4), ("Crab", 6), ("Axolotl", 8), ("Spider", 10)]),
    ("Rare", "#4FA8FF", [("Frog", 15), ("Mantis", 22), ("Shark", 30), ("Bat", 40)]),
    ("Epic", "#A27BFF", [("Wolf", 60), ("Worm", 100), ("Yeti", 130)]),
    ("Legendary", "#FFB020", [("Kraken", 180), ("Griffin", 280), ("Hydra", 420)]),
    ("Mythic", "#FF4F7B", [("Kitsune", 600), ("Unicorn", 850), ("Dragon", 1200)]),
    ("Secret", "#3DFFB5", [("Reaper", 1800), ("Golem", 2600), ("Demon", 3600)]),
    ("Divine", "#FFE17A", [("Angel", 5500), ("Phoenix", 8000)]),
    ("Celestial", "#8FE3FF", [("Moonmoth", 14000), ("Starwhale", 20000)]),
    ("Cosmic", "#FF4FD8", [("Leviathan", 35000), ("Sentinel", 50000)]),
    ("Eternal", "#FF2E4D", [("Ouroboros", 90000)]),
    ("?@$73.gndkx!", "#00F0FF", [("Glitch", 250000)]),
]


def hexc(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def fmt(p):
    return ("%g" % p) if p < 1000 else format(int(p), ",")


cells = [(t, c, b, p) for t, c, bs in TIERS for b, p in bs]
BY_TIER = "--by-tier" in sys.argv
title = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 54)
tier_f = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 22)
band_f = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 34)
name_f = ImageFont.truetype(FONTS + "TitanOne-Regular.ttf", 30 if CELL >= 280 else 26)
pow_f = ImageFont.truetype(FONTS + "TitanOne-Regular.ttf", 20)
DARK = ("Secret", "Cosmic", "?@$73.gndkx!")


def card_of(tier, col, body, power, label=True):
    """One body card (CELL x CELL+64) and its rounded mask."""
    card = Image.new("RGBA", (CELL, CELL + 64), hexc("#11151C"))
    cd = ImageDraw.Draw(card)
    glow = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([CELL * 0.1, CELL * 0.25, CELL * 0.9, CELL * 0.95], fill=hexc(col, 70))
    card.alpha_composite(glow.filter(ImageFilter.GaussianBlur(CELL * 0.12)))
    p = os.path.join(ICONS, "Body_%s.png" % body)
    if os.path.exists(p):
        art = Image.open(p).convert("RGBA").resize((CELL - 16, CELL - 16), Image.LANCZOS)
        card.alpha_composite(art, (8, 30 if label else 14))
    else:
        cd.text((CELL // 2, CELL // 2), "missing", font=pow_f, fill=hexc("#FF4F4F"), anchor="mm")
    if label:
        cd.rectangle([0, 0, CELL, 30], fill=hexc(col, 235) if tier not in DARK else hexc("#05060A", 235))
        tcol = hexc("#0B0D10") if tier not in DARK else hexc(col)
        cd.text((CELL // 2, 16), tier.upper() if not tier.startswith("?") else tier, font=tier_f, fill=tcol, anchor="mm")
    cd.text((CELL // 2, CELL + 22), body.upper(), font=name_f, fill=hexc("#FFFFFF"), anchor="mm",
            stroke_width=3, stroke_fill=hexc("#000000"))
    cd.text((CELL // 2, CELL + 50), "POWER " + fmt(power), font=pow_f, fill=hexc("#FFE58A"), anchor="mm")
    border = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(border).rounded_rectangle([1, 1, CELL - 2, CELL + 62], 14, outline=hexc(col), width=3)
    card.alpha_composite(border)
    mask = Image.new("L", card.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, CELL - 1, CELL + 63], 14, fill=255)
    return card, mask


PAD, HEAD = 14, 110
if not BY_TIER:
    # roster: every body in tier order, COLS per row
    rows = (len(cells) + COLS - 1) // COLS
    W = COLS * CELL + (COLS + 1) * PAD
    H = HEAD + rows * (CELL + 64) + (rows + 1) * PAD
    im = Image.new("RGBA", (W, H), hexc("#07090C"))
    d = ImageDraw.Draw(im)
    d.text((W // 2, HEAD // 2 + 4), "GROW A MUTANT  ·  32 MUTANTS  ·  12 TIERS", font=title, fill=hexc("#C6FF4D"),
           anchor="mm", stroke_width=3, stroke_fill=hexc("#000000"))
    for i, (tier, col, body, power) in enumerate(cells):
        r, c = divmod(i, COLS)
        card, mask = card_of(tier, col, body, power)
        im.paste(card, (PAD + c * (CELL + PAD), HEAD + PAD + r * (CELL + 64 + PAD)), mask)
else:
    # tier sheet: each tier is a block with its own band (name, odds-free, body count), two tiers per row
    BAND, GAP = 52, 34
    SLOTS = 4                                   # widest tier has 4 bodies
    block_w = SLOTS * CELL + (SLOTS - 1) * PAD
    W = 2 * block_w + GAP + 2 * 40
    row_h = BAND + 10 + CELL + 64
    pairs = [TIERS[i:i + 2] for i in range(0, len(TIERS), 2)]
    H = HEAD + 30 + len(pairs) * row_h + (len(pairs) - 1) * GAP + 50
    im = Image.new("RGBA", (W, H), hexc("#07090C"))
    d = ImageDraw.Draw(im)
    d.text((W // 2, HEAD // 2 + 8), "GROW A MUTANT  ·  THE 12 TIERS", font=title, fill=hexc("#C6FF4D"),
           anchor="mm", stroke_width=3, stroke_fill=hexc("#000000"))
    for r, pair in enumerate(pairs):
        y0 = HEAD + 30 + r * (row_h + GAP)
        for k, (tier, col, bodies) in enumerate(pair):
            x0 = 40 + k * (block_w + GAP)
            # tier band: a coloured bar fading to the right, tier number + name
            band = Image.new("RGBA", (block_w, BAND), (0, 0, 0, 0))
            bd = ImageDraw.Draw(band)
            dark = tier in DARK
            for x in range(block_w):
                a = int(235 * max(0.0, 1 - x / block_w) ** 1.4) + 20
                bd.line([(x, 0), (x, BAND)], fill=hexc("#05060A" if dark else col, min(a, 255)))
            ImageDraw.Draw(band).rounded_rectangle([0, 0, block_w - 1, BAND - 1], 12, outline=hexc(col), width=3)
            m = Image.new("L", band.size, 0)
            ImageDraw.Draw(m).rounded_rectangle([0, 0, block_w - 1, BAND - 1], 12, fill=255)
            im.paste(band, (x0, y0), ImageChops.multiply(m, band.getchannel("A")))
            n = TIERS.index((tier, col, bodies)) + 1
            label = ("%d  " % n) + (tier.upper() if not tier.startswith("?") else tier)
            d.text((x0 + 22, y0 + BAND // 2 + 1), label, font=band_f, fill=hexc(col) if dark else hexc("#0B0D10"),
                   anchor="lm", stroke_width=0)
            d.text((x0 + block_w - 20, y0 + BAND // 2 + 1), "%d BODIES" % len(bodies) if len(bodies) > 1 else "1 BODY",
                   font=tier_f, fill=hexc(col), anchor="rm")
            for j, (body, power) in enumerate(bodies):
                card, mask = card_of(tier, col, body, power, label=False)
                im.paste(card, (x0 + j * (CELL + PAD), y0 + BAND + 10), mask)
im.convert("RGB").save(OUT, optimize=True)
print("wrote", OUT, im.size)
