"""Rounded rarity cards for inventory icons (v3 UI): rarity glow, glass panel, thin glowing border, rarity gem.
    python3 _Source/redesign/make_icon_cards.py
Reads Redesign_v3/Art/Icons/raw/*.png, writes Redesign_v3/Art/Icons/cards/<Item>.png (512x512) + a contact sheet."""
import os, glob, json
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/Art/Icons/"
os.makedirs(R + "cards", exist_ok=True)
RARITY = {"Common": (170, 170, 178), "Uncommon": (92, 200, 110), "Rare": (70, 150, 255), "Epic": (176, 100, 255),
          "Legendary": (255, 160, 40), "Mythic": (255, 70, 80), "Celestial": (255, 226, 140)}
ITEM_RARITY = {
    "Antidote": "Common", "Matches_x10": "Common", "Torches_x5": "Common", "Ember_Flask_Refill": "Common",
    "Smelling_Salts": "Uncommon", "Warmth_Draught": "Uncommon", "Ash_Bomb": "Uncommon", "Comet_Candy": "Uncommon",
    "Glass_Bomb": "Rare", "Thunder_Jar": "Rare", "Wayfire_Kit": "Rare", "Greater_Ember_Flask": "Rare",
    "Starlit_Tonic": "Epic", "Fortune_Tea": "Epic", "Stat_Reset_Scroll": "Epic", "Skill_Reset_Scroll": "Epic",
    "Revival_Feather": "Legendary", "Descent_Ward": "Legendary",
}
SS = 2
N = 512 * SS


def card(item_png, rarity):
    col = RARITY[rarity]
    base = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    mask = Image.new("L", (N, N), 0)
    ImageDraw.Draw(mask).rounded_rectangle([8 * SS, 8 * SS, N - 8 * SS, N - 8 * SS], radius=96 * SS, fill=255)
    # glass panel: deep ink with a rarity glow rising from the bottom
    panel = Image.new("RGBA", (N, N), (20, 22, 30, 255))
    glow = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([N * 0.05, N * 0.45, N * 0.95, N * 1.35], fill=col + (170,))
    glow = glow.filter(ImageFilter.GaussianBlur(70 * SS))
    panel.alpha_composite(glow)
    top = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    ImageDraw.Draw(top).ellipse([-N * 0.2, -N * 0.9, N * 1.2, N * 0.35], fill=(255, 255, 255, 26))
    panel.alpha_composite(top.filter(ImageFilter.GaussianBlur(20 * SS)))
    base.paste(panel, (0, 0), mask)
    # item, with a soft drop shadow and a rarity halo
    it = Image.open(item_png).convert("RGBA").resize((int(N * 0.8), int(N * 0.8)), Image.LANCZOS)
    a = it.split()[3]
    halo = Image.new("RGBA", it.size, col + (0,))
    halo.putalpha(a.filter(ImageFilter.GaussianBlur(14 * SS)).point(lambda v: int(v * 0.55)))
    shadow = Image.new("RGBA", it.size, (0, 0, 0, 0))
    shadow.putalpha(a.filter(ImageFilter.GaussianBlur(10 * SS)).point(lambda v: int(v * 0.6)))
    ox, oy = (N - it.width) // 2, int(N * 0.08)
    lay = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    lay.alpha_composite(shadow, (ox + 6 * SS, oy + 14 * SS))
    lay.alpha_composite(halo, (ox, oy))
    lay.alpha_composite(it, (ox, oy))
    lay.putalpha(ImageChops.multiply(lay.split()[3], mask))
    base.alpha_composite(lay)
    # border: rarity rim with an inner highlight
    bd = ImageDraw.Draw(base)
    bd.rounded_rectangle([8 * SS, 8 * SS, N - 8 * SS, N - 8 * SS], radius=96 * SS, outline=col + (255,), width=6 * SS)
    bd.rounded_rectangle([16 * SS, 16 * SS, N - 16 * SS, N - 16 * SS], radius=88 * SS, outline=(255, 255, 255, 40), width=2 * SS)
    # rarity gem, top-right
    gx, gy, gr = N - 70 * SS, 70 * SS, 18 * SS
    gem = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    ImageDraw.Draw(gem).polygon([(gx, gy - gr), (gx + gr, gy), (gx, gy + gr), (gx - gr, gy)], fill=col + (255,), outline=(255, 255, 255, 200))
    base.alpha_composite(gem.filter(ImageFilter.GaussianBlur(0.6)))
    return base.resize((512, 512), Image.LANCZOS)


cards = []
for f in sorted(glob.glob(R + "raw/*.png")):
    name = os.path.basename(f)[:-4]
    r = ITEM_RARITY.get(name, "Common")
    c = card(f, r)
    c.save(R + "cards/%s.png" % name)
    cards.append((name, r, c))
json.dump(ITEM_RARITY, open(R + "cards/rarity.json", "w"), indent=1)
cols = 6
sheet = Image.new("RGBA", (cols * 200 + 20, ((len(cards) + cols - 1) // cols) * 200 + 20), (14, 15, 20, 255))
for i, (n, r, c) in enumerate(cards):
    sheet.alpha_composite(c.resize((180, 180), Image.LANCZOS), (20 + (i % cols) * 200, 20 + (i // cols) * 200))
sheet.convert("RGB").save(R + "Consumable_Cards_Sheet.png")
print(len(cards), "cards")
