"""v0.5 luck items: Luck Potions, Clover Leaf, Clover Charms, Luck Totems and the Potion Mixer.

Front faces -Y in Blender (= -Z in Roblox after export). Glowing parts are
separate pieces named <group>__Neon_<Colour>, glass is <group>__Glass_<Colour>_<alpha>.
"""
import math
from mathutils import Vector
from . import core
from .core import model, heart_poly, circle_poly, star_poly
from .models_items import _liquid, _sparkle, _text, ICON_VIEW


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def clover_poly(s=1.0, n=22):
    """One clover leaf (a heart whose point sits on the origin, lobes up)."""
    pts = heart_poly(s, n)
    # heart_poly: lobes at +y, point at -y ~ -s. Move the point to the origin.
    ymin = min(p[1] for p in pts)
    return [(x, y - ymin) for x, y in pts]


def _clover(m, loc, size, depth, color, rot_x=90.0, cls="paint", stem=True, stem_col="LeafDark", spin=45.0):
    """Four-leaf clover standing up and facing the front (-Y). loc = centre."""
    leaf = clover_poly(size * 0.62)
    for k in range(4):
        a = spin + 90 * k
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        # rotate the leaf in its own plane, then stand it up (rot_x)
        pts = [(x * ca - y * sa, x * sa + y * ca) for x, y in leaf]
        m.extrude(pts, depth, color, loc=loc, rot=(rot_x, 0, 0), bevel=depth * 0.35, bseg=1, cls=cls)
    if stem:
        x, y, z = loc
        m.tube([(x, y, z), (x + 0.08 * size, y, z - 0.45 * size), (x + 0.22 * size, y, z - 0.85 * size)],
               0.07 * size, stem_col, sides=8)


def _bubbles(m, pts, color, cls="neon"):
    for x, y, z, r in pts:
        m.sphere((x, y, z), r, color, segs=10, rings=6, cls=cls)


# --------------------------------------------------------------------------
# Luck Potions
# --------------------------------------------------------------------------
POTIONS = [
    # name, liquid colour, glow core (neon), label colour, text, rim, extra, size
    ("Item_LuckPotion_x2", "Green", "NeonGreen", "GreenDark", "x2", "Silver", None, 0.86),
    ("Item_LuckPotion_x5", "BlueDark", "NeonBlue", "BlueDark", "x5", "Silver", None, 0.93),
    ("Item_LuckPotion_x10", "Purple", "NeonPurple", "PurpleDark", "x10", "Gold", "stars", 1.0),
    ("Item_LuckPotion_x25", "Gold", "NeonGold", "GoldDark", "x25", "Gold", "crown", 1.08),
    ("Item_LuckPotion_x100", "Glitch", "NeonCyan", "Glitch", "x100", "Glitch", "glitch", 1.16),
]

GLASS = [(0.0, 0.0), (0.55, 0.02), (0.98, 0.22), (1.2, 0.6), (1.22, 1.0), (1.05, 1.45),
         (0.62, 1.78), (0.4, 1.95), (0.38, 2.45), (0.48, 2.56)]


def _potion(m, liquid, core_col, label, txt, rim, extra):
    m.set_group("Bottle")
    m.lathe(GLASS, "GlassTint", segs=28, cls="glass", alpha=0.3, cap_top=False)
    m.torus((0, 0, 2.5), 0.47, 0.09, rim, segs=24, rsegs=8)
    m.set_group("Liquid")
    if extra == "glitch":
        # two glitch colours in layers + floating pixels
        _liquid(m, GLASS, 0.08, 0.8, "NeonMagenta", inset=0.08, samples=3, cls="neon")
        _liquid(m, GLASS, 0.8, 1.55, "NeonCyan", inset=0.08, samples=3, cls="neon")
    else:
        _liquid(m, GLASS, 0.08, 1.55, liquid, inset=0.08, samples=4)
        # a glowing core inside the liquid (Neon) so it shines in the dark
        m.sphere((0, -0.2, 0.85), (0.42, 0.3, 0.42), core_col, segs=16, rings=10, cls="neon")
    _bubbles(m, [(0.35, -0.25, 1.75, 0.09), (-0.22, 0.1, 1.95, 0.07), (0.05, -0.1, 2.15, 0.06)],
             core_col)
    m.set_group("Cork")
    m.cyl((0, 0, 2.38), 0.36, 0.42, "WoodLight", r2=0.44, segs=20, bevel=0.08)
    m.set_group("Clover")
    _clover(m, (0, 0, 3.25), 0.95, 0.16, "Leaf" if extra != "glitch" else "Glitch", stem=False)
    m.cyl((0, 0, 2.78), 0.08, 0.35, "LeafDark" if extra != "glitch" else "GlitchGrey", segs=8)
    # label: a round badge on the front with the multiplier
    m.set_group("Label")
    m.extrude(circle_poly(0.66, 32), 0.1, "EyeWhite", loc=(0, -1.12, 0.92), rot=(90, 0, 0))
    m.extrude(circle_poly(0.58, 32), 0.14, label, loc=(0, -1.18, 0.92), rot=(90, 0, 0), bevel=0.04)
    size = 0.62 if len(txt) <= 2 else (0.5 if len(txt) == 3 else 0.4)
    _text(m, txt, (0, -1.27, 0.9), size, 0.12, "EyeWhite" if extra != "glitch" else "NeonCyan", bevel=0.02,
          cls="paint" if extra != "glitch" else "neon")
    m.set_group("Extra")
    if extra == "stars":
        _sparkle(m, (1.2, -0.45, 2.3), 0.3, "Star")
        _sparkle(m, (-1.25, -0.4, 1.5), 0.24, "Star")
        _sparkle(m, (1.15, -0.4, 0.45), 0.18, "Star")
    elif extra == "crown":
        for k in range(5):
            a = 2 * math.pi * k / 5
            m.cone((0.47 * math.cos(a), 0.47 * math.sin(a), 2.52), 0.1, 0.32, "Gold", segs=8)
        _sparkle(m, (1.15, -0.45, 2.45), 0.3, "Star")
        _sparkle(m, (-1.2, -0.4, 1.6), 0.22, "Star")
    elif extra == "glitch":
        for x, y, z, s, c in ((1.25, -0.2, 2.1, 0.22, "NeonCyan"), (-1.3, -0.1, 1.6, 0.18, "NeonMagenta"),
                              (1.0, 0.3, 0.55, 0.15, "NeonMagenta"), (-0.9, -0.5, 2.55, 0.14, "NeonCyan"),
                              (0.55, -0.6, 2.85, 0.12, "NeonCyan")):
            m.box((x, y, z), (s, s, s), c, bevel=0.0, cls="neon")
    m.meta["render"] = ICON_VIEW


def _make_potion(row):
    name, liquid, core_col, label, txt, rim, extra, size = row

    @model(name, "LuckItems",
           "Luck Potion %s (v0.5): chunky round flask, glowing liquid, clover on the cork, %s badge on the front."
           % (txt, txt))
    def _fn(m):
        _potion(m, liquid, core_col, label, txt, rim, extra)
        m.meta["bake_scale"] = size     # bigger bottle = stronger potion
    return _fn


for _row in POTIONS:
    _make_potion(_row)


# --------------------------------------------------------------------------
# Clover Leaf (crafting drop) and Clover Charms
# --------------------------------------------------------------------------
@model("Item_CloverLeaf", "LuckItems",
       "Clover Leaf (v0.5 crafting drop from the Feral Wilds): one glowing four-leaf clover with a stem.")
def item_clover_leaf(m):
    m.set_group("Clover")
    _clover(m, (0, 0, 1.6), 1.5, 0.2, "Leaf", stem=True, stem_col="LeafDark")
    m.set_group("Glow")
    m.extrude(circle_poly(0.16, 16), 0.24, "NeonGreen", loc=(0, -0.05, 1.6), rot=(90, 0, 0), cls="neon")
    _sparkle(m, (1.0, -0.3, 2.35), 0.25, "Star")
    _sparkle(m, (-1.05, -0.3, 1.0), 0.18, "Star")
    m.meta["render"] = ICON_VIEW


CHARMS = [
    ("Item_CloverCharm_Bronze", "Bronze", "Bronze", None),
    ("Item_CloverCharm_Silver", "Silver", "Silver", None),
    ("Item_CloverCharm_Gold", "Gold", "Gold", "NeonYellow"),
    ("Item_CloverCharm_Rainbow", "Rainbow", "EyeWhite", "rainbow"),
]
RAINBOW = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple"]


def _charm(m, metal, gem):
    m.set_group("Ring")
    m.torus((0, 0, 3.05), 0.32, 0.08, metal, rot=(90, 0, 0), segs=20, rsegs=8)
    m.set_group("Medal")
    m.extrude(circle_poly(1.25, 40), 0.28, metal, loc=(0, 0, 1.55), rot=(90, 0, 0), bevel=0.08, bseg=2)
    m.torus((0, -0.12, 1.55), 1.22, 0.09, metal, rot=(90, 0, 0), segs=40, rsegs=8)
    m.set_group("Clover")
    if gem == "rainbow":
        leaf = clover_poly(0.62 * 1.05)
        for k in range(4):
            a = 45 + 90 * k
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            pts = [(x * ca - y * sa, x * sa + y * ca) for x, y in leaf]
            col = ["NeonPink", "NeonYellow", "NeonCyan", "NeonPurple"][k]
            m.extrude(pts, 0.12, col, loc=(0, -0.2, 1.55), rot=(90, 0, 0), bevel=0.04, cls="neon")
        for k, c in enumerate(RAINBOW):
            a = 2 * math.pi * k / len(RAINBOW)
            m.sphere((1.05 * math.cos(a), -0.2, 1.55 + 1.05 * math.sin(a)), 0.13, c, segs=10, rings=6)
    elif gem:
        _clover(m, (0, -0.2, 1.55), 1.05, 0.12, gem, stem=False, cls="neon")
    else:
        _clover(m, (0, -0.2, 1.55), 1.05, 0.12, "Leaf", stem=False)
    m.set_group("Bail")
    m.box((0, 0, 2.82), (0.3, 0.24, 0.3), metal, bevel=0.06)
    _sparkle(m, (1.25, -0.4, 2.5), 0.24, "Star")
    m.meta["render"] = ICON_VIEW


def _make_charm(row):
    name, shown, metal, gem = row

    @model(name, "LuckItems",
           "%s Clover charm (v0.5, equipped, permanent luck): a medal with a four-leaf clover." % shown)
    def _fn(m):
        _charm(m, metal, gem)
    return _fn


for _row in CHARMS:
    _make_charm(_row)


# --------------------------------------------------------------------------
# Luck Totems (placed in the world; luck for the whole server)
# --------------------------------------------------------------------------
TOTEMS = [
    ("Lucky_LuckTotem", "Luck Totem (x2)", "Stone", "StoneDark", "Leaf", "NeonGreen", "NeonMint"),
    ("Lucky_GoldenTotem", "Golden Totem (x3)", "Aurum", "AurumDark", "Gold", "NeonGold", "NeonYellow"),
    ("Lucky_GlitchTotem", "Glitch Totem (x5)", "Glitch", "GlitchGrey", "Glitch", "NeonCyan", "NeonMagenta"),
]


def _totem(m, stone, stone_dark, leaf, glow, glow2):
    # base slab, pivot at the bottom centre
    m.set_group("Base")
    m.cyl((0, 0, 0), 2.1, 0.45, stone_dark, segs=8, bevel=0.12)
    m.cyl((0, 0, 0.45), 1.7, 0.35, stone, segs=8, bevel=0.1)
    # pole: three stacked carved blocks
    m.set_group("Pole")
    for i, z in enumerate((0.8, 2.25, 3.7)):
        w = 1.25 - 0.12 * i
        m.box((0, 0, z + 0.7), (w, w, 1.35), stone if i % 2 == 0 else stone_dark, rot=(0, 0, 45 * (i % 2)),
              bevel=0.14)
    # glowing rune band on each block (front)
    m.set_group("Runes")
    for z in (1.5, 2.95, 4.4):
        m.extrude(clover_poly(0.24), 0.08, glow, loc=(0, -0.68, z - 0.18), rot=(90, 0, 0), cls="neon")
        m.extrude(clover_poly(0.24), 0.08, glow, loc=(0, -0.68, z - 0.18), rot=(90, 0, 180), cls="neon")
    # top: big clover in a ring
    m.set_group("Clover")
    _clover(m, (0, 0, 6.5), 2.6, 0.32, leaf, stem=False)
    m.set_group("Ring")
    m.torus((0, 0, 6.5), 1.75, 0.12, glow2, rot=(90, 0, 0), segs=40, rsegs=8, cls="neon")
    m.torus((0, 0, 6.5), 1.75, 0.07, glow, rot=(90, 0, 90), segs=40, rsegs=8, cls="neon")
    m.set_group("Core")
    m.sphere((0, -0.05, 6.5), 0.42, glow, segs=16, rings=10, cls="neon")
    # floating sparks around the ring
    m.set_group("Sparks")
    for k in range(6):
        a = 2 * math.pi * k / 6
        m.sphere((2.25 * math.cos(a), 0.0, 6.5 + 2.25 * math.sin(a)), 0.14, glow2, segs=8, rings=6, cls="neon")


def _make_totem(row):
    name, shown, stone, stone_dark, leaf, glow, glow2 = row

    @model(name, "LuckWorld",
           "%s (v0.5): stone totem with a big glowing clover; placed by a player, gives luck to everyone in "
           "the server while it glows (~9 studs tall)." % shown)
    def _fn(m):
        _totem(m, stone, stone_dark, leaf, glow, glow2)
        m.meta["render"] = dict(view=(0.45, -1.0, 0.35))
    return _fn


for _row in TOTEMS:
    _make_totem(_row)


# --------------------------------------------------------------------------
# Potion Mixer (Market Hall station)
# --------------------------------------------------------------------------
@model("Market_PotionMixer", "LuckWorld",
       "Potion Mixer (v0.5, Market Hall): a bubbling cauldron fed by three glass funnels, with an output tap "
       "and a shelf of potions. Put in 3 potions, get 1 stronger one (~8 studs wide).")
def market_potion_mixer(m):
    m.set_group("Base")
    m.cyl((0, 0, 0), 3.4, 0.4, "Slab", segs=10, bevel=0.12)
    for k in range(3):
        a = math.radians(90 + 120 * k)
        m.box((1.6 * math.cos(a), 1.6 * math.sin(a), 0.85), (0.5, 0.5, 1.1), "Graphite", bevel=0.1)
    m.set_group("Cauldron")
    prof = [(0.0, 0.9), (1.4, 0.95), (2.05, 1.4), (2.3, 2.2), (2.2, 3.0), (2.35, 3.25), (2.15, 3.32)]
    m.lathe(prof, "Graphite", segs=28)
    m.torus((0, 0, 3.25), 2.22, 0.16, "Brass", segs=32, rsegs=8)
    m.set_group("Goo")
    m.cyl((0, 0, 3.0), 2.05, 0.2, "NeonGreen", segs=28, cls="neon")
    _bubbles(m, [(0.6, -0.4, 3.25, 0.3), (-0.7, 0.3, 3.2, 0.24), (0.1, 0.8, 3.3, 0.2), (-0.3, -0.9, 3.35, 0.16)],
             "NeonMint")
    # three funnels (input) on brass arms
    m.set_group("Funnels")
    for k, (col, ang) in enumerate((("NeonGreen", 150), ("NeonBlue", 30), ("NeonPurple", 270))):
        a = math.radians(ang)
        x, y = 2.9 * math.cos(a), 2.9 * math.sin(a)
        m.cyl((x, y, 0.4), 0.16, 4.2, "Brass", segs=10)
        fun = [(0.18, 4.6), (0.24, 4.9), (1.05, 5.75), (1.1, 5.9)]
        m.lathe(fun, "GlassTint", loc=(x, y, 0), segs=20, cls="glass", alpha=0.35, cap_bottom=False,
                cap_top=False)
        m.lathe([(0.0, 4.95), (0.75, 5.5), (0.8, 5.58), (0.0, 5.58)], col, loc=(x, y, 0), segs=16, cls="neon")
        # glass pipe from the funnel down into the cauldron
        m.tube([(x, y, 4.6), (x * 0.8, y * 0.8, 4.3), (x * 0.45, y * 0.45, 3.9), (x * 0.3, y * 0.3, 3.4)],
               0.12, "GlassTint", sides=10, cls="glass", alpha=0.35)
    # output tap at the front with a potion under it
    m.set_group("Tap")
    m.tube([(0, -2.2, 2.4), (0, -2.75, 2.45), (0, -3.0, 2.2)], 0.16, "Brass", sides=12)
    m.cyl((0, -3.0, 1.85), 0.2, 0.35, "Brass", segs=12)
    m.set_group("Drip")
    m.sphere((0, -3.0, 1.62), 0.12, "NeonGreen", segs=10, rings=6, cls="neon")
    # a small output stand with a waiting bottle
    m.set_group("Stand")
    m.cyl((0, -3.0, 0.4), 0.55, 0.3, "Brass", segs=16, bevel=0.06)
    m.set_group("OutBottle")
    small = [(0.0, 0.7), (0.3, 0.72), (0.48, 0.85), (0.52, 1.05), (0.42, 1.25), (0.2, 1.35), (0.18, 1.55)]
    m.lathe(small, "GlassTint", segs=20, cls="glass", alpha=0.3, cap_top=False, loc=(0, -3.0, 0))
    m.lathe([(0.0, 0.76), (0.42, 0.8), (0.45, 1.0), (0.0, 1.0)], "NeonBlue", segs=16, cls="neon", loc=(0, -3.0, 0))
    m.meta["render"] = dict(view=(0.5, -1.0, 0.45))
