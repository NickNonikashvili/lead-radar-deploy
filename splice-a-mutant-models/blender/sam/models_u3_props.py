"""Update 3 props: Sword Stands (5 island variants), Pistol Stands (3 Feral Wild variants), the Essence Shop machine
(Mutant Arena) and the Monster Arena enemy gate.

Front -Y (Roblox -Z), pivot bottom-centre, studs. Parts the code uses are their own groups, so their names end in
_Slot1.._Slot5 (invisible markers: where a weapon floats or hangs), _Accent (neon trim, recolourable), _Sign (face
for a SurfaceGui), _Button (ProximityPrompt), and for the machine _Chamber, _Core, _Ring, _Orb_<Essence>, _Pipe_<Essence>;
for the gate _Door, _Trim, _Light1/_Light2, _Void. The weapons in the previews are preview-only (not exported)."""
import copy
import math
import random

from mathutils import Vector, Matrix

from .core import model, align, catmull, MODELS
from . import w2kit as K
from .v06kit import _rock, _horn, icicle, snowcap

CAT = "WeaponProps"


def slot(b, n, loc):
    b.set_group("%s_Slot%d" % (b.name, n))
    b.box(loc, (0.06, 0.06, 0.06), "Magenta", bevel=0.0)
    b.set_group(b.name)
    b.meta.setdefault("markers", {})["Slot%d" % n] = [round(float(c), 3) for c in loc]


def preview_weapon(b, name, M, loc, center=False):
    """Build weapon `name` into this builder as preview-only geometry, rotated (and scaled) by M and moved so that
    its grip (or, with center=True, its bounding-box centre) lands on loc."""
    start = len(b.parts)
    meta = copy.deepcopy(b.meta)
    g = b.group
    MODELS[name]["fn"](b)
    b.meta.clear()
    b.meta.update(meta)
    b.set_group(g)
    keep = []
    for ob in b.parts[start:]:
        if "_Att_" in ob["sam_group"]:
            continue
        keep.append(ob)
    for ob in b.parts[start:]:
        if ob not in keep:
            ob.data.clear_geometry()
    K.rotate_parts(b, start, M)
    off = Vector(loc)
    if center:
        mn = Vector((1e9, 1e9, 1e9))
        mx = -mn
        for ob in keep:
            for vt in ob.data.vertices:
                mn = Vector(map(min, mn, vt.co))
                mx = Vector(map(max, mx, vt.co))
        off = off - (mn + mx) / 2
    K.translate_parts(b, start, off)
    for ob in b.parts[start:]:
        ob["sam_group"] = "%s_Preview" % b.name
    ex = b.meta.setdefault("export_exclude_groups", [])
    if "%s_Preview" % b.name not in ex:
        ex.append("%s_Preview" % b.name)


UP = Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0)))       # weapon -Y (forward) -> +Z (blade up)


# ====================================================================== Sword Stands
SWORD_STANDS = [
    # (suffix, accent neon, theme, preview swords)
    ("Island1", "NeonCyan", "crystal", ["Sword_RustyBlade", "Sword_BoneKnife", "Sword_SlimeSaber",
                                        "Sword_ToxicKatana", "Sword_MutantCleaver"]),
    ("Island4", "NeonBlue", "ice", ["Sword_IronSword", "Sword_SporeBlade", "Sword_CrystalEdge", "Sword_VenomFang",
                                    "Sword_GeneSplitter"]),
    ("Island7", "NeonYellow", "storm", ["Sword_MagmaBrand", "Sword_ObsidianEdge", "Sword_FrostRapier",
                                        "Sword_PlasmaSaber", "Sword_DNAHelixBlade"]),
    ("Island10", "NeonOrange", "coral", ["Sword_StormBlade", "Sword_VoidCutter", "Sword_NeonKatana",
                                         "Sword_Dragonbone", "Sword_CelestialSword"]),
    ("Island12", "NeonPurple", "void", ["Sword_CosmicEdge", "Sword_NebulaSaber", "Sword_StarSplitter",
                                        "Sword_BlackHoleBlade", "Sword_OmegaMutantBlade"]),
]


def _theme_deco(b, theme, spots, seed=0):
    rnd = random.Random(seed)
    for i, (x, y, z) in enumerate(spots):
        if theme == "crystal":
            for k in range(3):
                a = k * 2.1 + i
                b.crystal((x + 0.35 * math.cos(a), y + 0.35 * math.sin(a), z), 0.22 - 0.04 * k, 1.3 - 0.3 * k,
                          ("Crystal", "CrystalDark", "CrystalPink")[k], rot=align((0.3 * math.cos(a), 0.3 *
                                                                                    math.sin(a), 1)), sides=6)
        elif theme == "ice":
            _rock(b, (x, y, z - 0.1), (0.7, 0.6, 0.5), "FrostDark", seed=seed + i)
            snowcap(b, (x, y, z + 0.32), 0.55, h=0.25, seed=i)
            for k in range(2):
                b.crystal((x + 0.3 * (k - 0.5), y, z + 0.2), 0.16, 1.0 - 0.3 * k, ("Ice", "IceBlue")[k],
                          rot=align((0.3 * (k - 0.5), 0, 1)), sides=5)
        elif theme == "storm":
            _rock(b, (x, y, z - 0.1), (0.6, 0.6, 0.5), "Basalt", seed=seed + i)
            b.cyl((x, y, z + 0.2), 0.08, 2.2, "Steel", segs=8)
            b.cone((x, y, z + 2.4), 0.12, 0.4, "Steel", segs=8)
            b.sphere((x, y, z + 2.5), 0.12, "NeonYellow", cls="neon", segs=8, rings=6)
            for k in range(3):
                b.torus((x, y, z + 0.8 + k * 0.45), 0.16, 0.035, "Bronze", segs=10, rsegs=4)
        elif theme == "coral":
            for k in range(3):
                a = k * 2.0 + i
                base = Vector((x + 0.3 * math.cos(a), y + 0.3 * math.sin(a), z))
                top = base + Vector((0.25 * math.cos(a), 0.25 * math.sin(a), 1.1 - 0.25 * k))
                b.tube([base, (base + top) / 2 + Vector((0, 0, 0.1)), top], [0.13, 0.1, 0.06],
                       ("Coral", "Pink", "CoralDark")[k], sides=7)
                b.sphere(top, 0.09, ("Coral", "Pink", "CoralDark")[k], segs=8, rings=6)
            b.sphere((x + 0.4, y - 0.3, z + 0.08), (0.26, 0.22, 0.12), "Peach", segs=10, rings=6)
        elif theme == "void":
            for k in range(3):
                a = k * 2.1 + i
                b.crystal((x + 0.35 * math.cos(a), y + 0.35 * math.sin(a), z), 0.2 - 0.03 * k, 1.1 - 0.25 * k,
                          ("Obsidian", "ObsidianLight", "VoidPurple")[k],
                          rot=align((0.35 * math.cos(a), 0.35 * math.sin(a), 1)), sides=5)
            b.sphere((x, y, z + 1.7), 0.28, "VoidBlack", segs=12, rings=8)
            b.torus((x, y, z + 1.7), 0.45, 0.05, "NeonPurple", rot=(65, 10, 0), cls="neon", segs=18, rsegs=4)


def _sword_stand(b, accent, theme, swords):
    top = K.plinth(b, (0, 0, 0), (12.5, 8.0, 0.8), "Slab", "SlabDark", lip=0.28)
    b.box((0, -4.35, 0.22), (5.6, 1.0, 0.44), "SlabLight", bevel=0.15)
    b.set_group(b.name + "_Accent")
    K.glow_strip(b, (-5.6, -3.82, top - 0.12), (5.6, -3.82, top - 0.12), 0.12, accent)
    b.set_group(b.name)
    # five hover pads in a shallow arc, stepping up from Common (left) to Legendary (right)
    xs = [-4.4, -2.2, 0.0, 2.2, 4.4]
    ys = [0.9, 0.35, 0.1, 0.35, 0.9]
    for i, (x, y) in enumerate(zip(xs, ys)):
        lift = [0.0, 0.25, 0.5, 0.75, 1.05][i]          # Common (left, lowest) .. Legendary (right, highest)
        z = top
        if lift:
            b.cyl((x, y, z - 0.02), 1.0, lift + 0.02, "Graphite", segs=6, bevel=0.12)
            z += lift
        b.cyl((x, y, z), 0.85, 0.35, "GraphiteDark", segs=6, bevel=0.1)
        b.cyl((x, y, z + 0.33), 0.75, 0.14, "Verdigris", segs=6, bevel=0.05)
        b.set_group(b.name + "_Accent")
        b.torus((x, y, z + 0.5), 0.6, 0.07, accent, rot=(0, 0, 30), segs=6, rsegs=4, cls="neon")
        b.set_group(b.name + "_Beam%d" % (i + 1))
        b.cyl((x, y, z + 0.5), 0.5, 5.0, "GlassTint", segs=12, cls="glass", alpha=0.12, cap=False)
        b.set_group(b.name)
        g = (x, y, z + 1.3)
        slot(b, i + 1, g)
        if swords:
            # preview only: the sword floats blade-up, flat side to the front, shown 1.2x, its grip on the slot
            M = Matrix.Rotation(math.radians(-90), 3, "Z") @ UP @ Matrix.Diagonal((1.2, 1.2, 1.2))
            preview_weapon(b, swords[i], M, g)
    # back wall with the sign and a big glowing sword emblem
    for x in (-4.6, 4.6):
        K.post(b, (x, 3.3, top), 6.4, 0.7, "Graphite", "Verdigris")
    K.board(b, (0, 3.3, top + 5.3), 8.6, 2.2, trim="Graphite", depth=0.45, group=b.name + "_Sign", face="Screen")
    b.box((0, 3.45, top + 2.4), (8.6, 0.3, 3.4), "SlabDark", bevel=0.1)
    b.set_group(b.name + "_Accent")
    emb = [(-0.35, 0), (-0.2, 0.25), (-0.2, 2.6), (0, 3.2), (0.2, 2.6), (0.2, 0.25), (0.35, 0)]
    b.extrude(emb, 0.15, accent, loc=(0, 3.2, top + 6.45), rot=(90, 0, 0), cls="neon")
    b.box((0, 3.2, top + 7.1), (1.4, 0.15, 0.2), accent, cls="neon", bevel=0.04)
    b.set_group(b.name)
    # roll button on a console, front right
    b.box((3.9, -2.6, top + 0.55), (1.3, 1.0, 1.1), "Graphite", bevel=0.15)
    b.box((3.9, -2.6, top + 1.15), (1.4, 1.1, 0.16), "Verdigris", bevel=0.06)
    b.set_group(b.name + "_Button")
    b.cyl((3.9, -2.6, top + 1.2), 0.38, 0.2, "NeonRed", segs=16, cls="neon", bevel=0.05)
    b.set_group(b.name)
    _theme_deco(b, theme, [(-5.5, 2.8, top), (5.5, 2.6, top), (-5.6, -2.9, top)], seed=len(theme))
    b.meta["render"] = dict(view=(0.42, -1.0, 0.42))


for _sfx, _acc, _theme, _swords in SWORD_STANDS:
    def _mk(sfx=_sfx, acc=_acc, theme=_theme, swords=_swords):
        @model("Stand_Sword_%s" % sfx, CAT, "Sword Stand for %s: a slab plinth with five hover pads in an arc (glass "
               "light beams, _Slot1.._Slot5 = where each sword's grip floats, blade up, flat side to the front, shown 1.2x; Slot1 Common on the left and lowest pad .. Slot5 Legendary on the right and highest), a sign (_Sign), a glowing sword "
               "emblem and trim (_Accent, %s), a roll button (_Button) and %s decorations. 12.5 x 8, about 9.8 "
               "tall." % (sfx, acc, theme))
        def fn(b):
            _sword_stand(b, acc, theme, swords)
        return fn
    _mk()


# ====================================================================== Pistol Stands
PISTOL_STANDS = [
    ("Feral", "NeonOrange", ["Pistol_SlimePistol", "Pistol_SporeShooter", "Pistol_AcidBlaster",
                             "Pistol_ToxinRevolver", "Pistol_GeneGun"]),
    ("Frozen", "NeonCyan", ["Pistol_FrostPistol", "Pistol_IcicleLauncher", "Pistol_BlizzardBlaster",
                            "Pistol_CryoRevolver", "Pistol_AbsoluteZero"]),
    ("Abyss", "NeonPurple", ["Pistol_BubbleGun", "Pistol_CoralShooter", "Pistol_TideBlaster",
                             "Pistol_AbyssRevolver", "Pistol_LeviathanCannon"]),
]

_PS = dict(Feral=("BasaltDark", "Basalt", "BasaltLight", "Timber", "TimberDark"),
           Frozen=("FrostDark", "Frost", "Ice", "Navy", "NavyDark"),
           Abyss=("AbyssDark", "Abyss", "Sand", "StarwhaleDark", "Starwhale"))


def _pistol_stand(b, theme, accent, pistols):
    dark, mid, light, wood, wood_d = _PS[theme]
    b.box((0, 0, 0.4), (10.0, 7.0, 0.8), dark, bevel=0.3)
    b.box((0, 0.1, 0.95), (9.3, 6.2, 0.35), mid, bevel=0.14)
    top = 1.12
    b.box((0, -3.8, 0.22), (4.6, 0.9, 0.44), light, bevel=0.14)
    # the rack wall: a board with five pegs; pistols hang in front of it
    b.box((0, 2.2, top + 2.8), (8.4, 0.5, 5.6), wood_d, bevel=0.14)
    b.box((0, 1.92, top + 2.8), (7.8, 0.12, 5.0), wood, bevel=0.04)
    # top row: Common, Uncommon, Rare; bottom row: Epic, Legendary (more room for the big ones)
    spots = [(-2.7, top + 4.1), (0.0, top + 4.1), (2.7, top + 4.1), (-2.0, top + 1.9), (2.0, top + 1.9)]
    for i, (x, zz) in enumerate(spots):
        for dx in (-0.45, 0.45):
            b.cyl((x + dx, 1.86, zz - 0.55), 0.06, 0.42, "Steel", rot=(90, 0, 0), segs=8)
        b.set_group(b.name + "_Accent")
        b.box((x, 1.84, zz - 1.15), (1.7 if i < 3 else 2.8, 0.06, 0.08), accent, cls="neon", bevel=0.02)
        b.set_group(b.name)
        g = (x, 1.45, zz)
        slot(b, i + 1, g)
        if pistols:
            # barrel pointing +X (right), left side to the front, shown 1.5x, centred on the slot
            M = Matrix.Rotation(math.radians(90), 3, "Z") @ Matrix.Diagonal((1.5, 1.5, 1.5))
            preview_weapon(b, pistols[i], M, g, center=True)
    K.board(b, (0, 2.2, top + 6.4), 7.4, 1.6, trim=wood_d, depth=0.4, group=b.name + "_Sign", face="Screen")
    # counter crate with the roll button, front right (keeps the rack in view)
    cx, cy = 2.5, -1.9
    b.box((cx, cy, top + 0.55), (2.2, 1.3, 1.1), wood, bevel=0.12)
    for x in (-0.9, 0.9):
        b.box((cx + x, cy, top + 0.55), (0.22, 1.36, 1.16), wood_d, bevel=0.05)
    b.box((cx, cy, top + 1.14), (2.4, 1.45, 0.12), wood_d, bevel=0.04)
    b.set_group(b.name + "_Button")
    b.cyl((cx, cy, top + 1.18), 0.34, 0.18, "NeonRed", segs=16, cls="neon", bevel=0.05)
    b.set_group(b.name)
    b.set_group(b.name + "_Accent")
    K.glow_strip(b, (-4.4, -3.12, top - 0.05), (4.4, -3.12, top - 0.05), 0.11, accent)
    b.set_group(b.name)
    rnd = random.Random(len(theme))
    if theme == "Feral":
        for sx in (-1, 1):
            _horn(b, [(sx * 4.4, 2.1, top), (sx * 4.7, 1.8, top + 2.8), (sx * 4.1, 1.4, top + 5.2)], 0.3, 0.06,
                  "Bone", sides=7)
            _rock(b, (sx * 4.2, -2.4, top + 0.2), (0.8, 0.75, 0.6), "BasaltLight", seed=3 + sx)
        K.moss(b, (-2.6, 2.3, top + 5.65), 0.7, seed=2, n=3)
        K.moss(b, (3.0, -2.2, top), 0.6, seed=5, n=3)
    elif theme == "Frozen":
        for k in range(9):
            x = -3.9 + k * 0.97
            icicle(b, (x, 2.0, top + 5.55), 0.35 + 0.35 * rnd.random(), 0.1, "Ice")
        snowcap(b, (0, 2.2, top + 5.65), 1.4, h=0.25, seed=1)
        for sx in (-1, 1):
            _rock(b, (sx * 4.2, -2.4, top + 0.2), (0.8, 0.75, 0.6), "FrostDark", seed=7 + sx)
            b.crystal((sx * 4.3, 1.4, top), 0.28, 1.8, "IceBlue", rot=align((sx * 0.25, 0, 1)), sides=6)
            b.crystal((sx * 4.0, 1.0, top), 0.2, 1.2, "Ice", rot=align((sx * 0.4, -0.2, 1)), sides=5)
    else:
        for sx in (-1, 1):
            _rock(b, (sx * 4.2, -2.4, top + 0.2), (0.8, 0.75, 0.6), "Abyss", seed=11 + sx)
            for k in range(3):
                a = k * 2.1
                base = Vector((sx * 4.2 + 0.3 * math.cos(a), 1.3 + 0.3 * math.sin(a), top))
                tp = base + Vector((0.2 * math.cos(a), 0.2 * math.sin(a), 1.4 - 0.3 * k))
                b.tube([base, (base + tp) / 2 + Vector((0, 0, 0.1)), tp], [0.14, 0.1, 0.06],
                       ("Coral", "Pink", "CoralDark")[k], sides=7)
                b.sphere(tp, 0.1, ("Coral", "Pink", "CoralDark")[k], segs=8, rings=6)
        for k in range(5):
            x = -3.4 + k * 1.7
            b.sphere((x, 2.0, top + 5.65), 0.16, "NeonPurple", cls="neon", segs=8, rings=6)
        b.sphere((-3.0, -2.6, top + 0.1), (0.35, 0.3, 0.15), "Peach", segs=10, rings=6)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.38))


for _theme, _acc, _pistols in PISTOL_STANDS:
    def _mkp(theme=_theme, acc=_acc, pistols=_pistols):
        @model("Stand_Pistol_%s" % theme, CAT, "Pistol Stand, %s theme: a plinth, a wooden rack wall with five pegs "
               "(_Slot1.._Slot5 = the centre of each displayed pistol, shown 1.5x, barrel to the right; top row Common, Uncommon, Rare, bottom row Epic, Legendary), a sign (_Sign), a counter crate "
               "with the roll button (_Button), glowing trim (_Accent, %s) and theme decorations. 10 x 7, about "
               "8.4 tall." % (theme, acc))
        def fn(b):
            _pistol_stand(b, theme, acc, pistols)
        return fn
    _mkp()


# ====================================================================== Essence Shop machine
ESSENCES = [("Fire", "NeonOrange", "Blaze"), ("Lightning", "NeonYellow", "Hazard"),
            ("Water", "NeonBlue", "Blue"), ("Acid", "ToxicGreen", "ToxicDark")]


@model("Machine_EssenceShop", CAT, "Essence Shop machine for the Mutant Arena: a round base, a glass spin chamber "
                                   "(_Chamber) with a floating core (_Core: the code spins it and tints it the rolled "
                                   "essence), a spinning top ring (_Ring), four orb sockets with glowing orbs "
                                   "(_Orb_Fire, _Orb_Lightning, _Orb_Water, _Orb_Acid) linked by glowing pipes "
                                   "(_Pipe_<Essence>), a console with the spin button (_Button) and a sign (_Sign). "
                                   "11 x 11, about 9.5 tall.")
def essence_shop(b):
    top = K.round_plinth(b, (0, 0, 0), 5.5, 0.8, "Slab", "Graphite", segs=24)
    b.cyl((0, 0, top), 2.3, 0.6, "GraphiteDark", segs=16, bevel=0.15)
    b.cyl((0, 0, top + 0.55), 2.0, 0.25, "Steel", segs=16, bevel=0.08)
    zc = top + 0.8
    b.set_group(b.name + "_Chamber")
    b.cyl((0, 0, zc), 1.7, 3.8, "GlassTint", segs=20, cls="glass", alpha=0.22, cap=False)
    b.set_group(b.name)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        b.box((1.78 * math.cos(a), 1.78 * math.sin(a), zc + 1.9), (0.25, 0.25, 3.8), "Graphite",
              rot=(0, 0, math.degrees(a)), bevel=0.06)
    b.cyl((0, 0, zc + 3.8), 2.1, 0.5, "GraphiteDark", segs=16, bevel=0.15)
    b.cyl((0, 0, zc + 4.25), 1.4, 0.35, "Steel", segs=16, bevel=0.1)
    b.set_group(b.name + "_Core")
    b.ico((0, 0, zc + 1.9), 0.75, "NeonWhite", subdiv=1, cls="neon")
    b.set_group(b.name)
    for k in range(3):
        b.torus((0, 0, zc + 1.9), 1.1, 0.05, "Steel", rot=(60 * k, 70, 0), segs=20, rsegs=4)
    b.set_group(b.name + "_Ring")
    b.torus((0, 0, zc + 5.0), 1.5, 0.14, "Verdigris", segs=24, rsegs=6)
    for k in range(4):
        a = math.radians(90 * k)
        b.box((1.5 * math.cos(a), 1.5 * math.sin(a), zc + 5.0), (0.4, 0.4, 0.4), "Graphite",
              rot=(0, 0, 90 * k), bevel=0.1)
    b.set_group(b.name)
    b.cyl((0, 0, zc + 4.55), 0.2, 0.5, "Graphite", segs=8)
    # four orb sockets on pillars
    for k, (ess, neon, trim) in enumerate(ESSENCES):
        a = math.radians(135 - 90 * k)
        p = Vector((3.7 * math.cos(a), 3.7 * math.sin(a), top))
        b.box(p + Vector((0, 0, 1.0)), (1.0, 1.0, 2.0), "Graphite", rot=(0, 0, math.degrees(a)), bevel=0.14)
        b.box(p + Vector((0, 0, 2.05)), (1.25, 1.25, 0.2), trim, rot=(0, 0, math.degrees(a)), bevel=0.06)
        for j in range(3):
            c = math.radians(j * 120)
            _horn(b, [p + Vector((0.45 * math.cos(c), 0.45 * math.sin(c), 2.1)),
                      p + Vector((0.6 * math.cos(c), 0.6 * math.sin(c), 2.6)),
                      p + Vector((0.35 * math.cos(c), 0.35 * math.sin(c), 3.2))], 0.12, 0.04, "Steel", sides=6)
        b.sphere(p + Vector((0, 0, 2.75)), 0.68, "GlassTint", cls="glass", alpha=0.25, segs=14, rings=10)
        b.set_group("%s_Orb_%s" % (b.name, ess))
        b.sphere(p + Vector((0, 0, 2.75)), 0.5, neon, cls="neon", segs=14, rings=10)
        b.set_group(b.name)
        q0 = p + Vector((0, 0, 0.5)) - Vector((math.cos(a), math.sin(a), 0)) * 0.5
        q1 = Vector((2.1 * math.cos(a), 2.1 * math.sin(a), top + 0.35))
        b.tube([q0, (q0 + q1) / 2 + Vector((0, 0, 0.3)), q1], 0.22, "Graphite", sides=8)
        b.set_group("%s_Pipe_%s" % (b.name, ess))
        b.tube([q0 + Vector((0, 0, 0.2)), (q0 + q1) / 2 + Vector((0, 0, 0.52)), q1 + Vector((0, 0, 0.2))], 0.08,
               neon, sides=6, cls="neon")
        b.set_group(b.name)
    # console with the spin button, front
    b.box((0, -4.3, top + 0.55), (2.4, 1.1, 1.1), "Graphite", bevel=0.15)
    b.box((0, -4.3, top + 1.13), (2.5, 1.2, 0.16), "Verdigris", rot=(-12, 0, 0), bevel=0.05)
    b.set_group(b.name + "_Button")
    b.cyl((0, -4.25, top + 1.2), 0.42, 0.22, "NeonRed", segs=16, cls="neon", bevel=0.05)
    b.set_group(b.name)
    # sign arch at the back
    for x in (-3.2, 3.2):
        K.post(b, (x, 3.9, top), 5.6, 0.6, "Graphite", "Verdigris")
    K.board(b, (0, 3.9, top + 5.9), 7.4, 1.8, trim="Graphite", depth=0.45, group=b.name + "_Sign", face="Screen")
    for k, (ess, neon, trim) in enumerate(ESSENCES):
        b.sphere((-2.4 + k * 1.6, 3.62, top + 7.05), 0.22, neon, cls="neon", segs=10, rings=6)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.5))


# ====================================================================== Monster Arena gate
@model("Arena_Gate", CAT, "Monster Arena enemy spawn gate: two heavy pillars with hazard stripes, a lintel with claw "
                          "marks and spikes, a heavy shutter (_Door: the code slides it up 7 studs to let enemies "
                          "out), a dark opening behind it (_Void), glowing red trim around the opening (_Trim) and two "
                          "warning lamps (_Light1, _Light2: a slow pulse when a wave starts, never a strobe). "
                          "12 x 3.4, about 11 tall.")
def arena_gate(b):
    W, H = 8.0, 7.0
    for sx in (-1, 1):
        x = sx * (W / 2 + 1.0)
        b.box((x, 0, 0.5), (2.6, 3.4, 1.0), "BasaltDark", bevel=0.2)
        b.box((x, 0, 4.6), (2.0, 2.8, 7.4), "Graphite", bevel=0.2)
        for k in range(4):
            b.box((x, -1.42, 1.4 + k * 0.5), (2.02, 0.06, 0.25), ("Hazard", "Black")[k % 2], rot=(0, 25, 0),
                  bevel=0.0)
        b.box((x, 0, 8.45), (2.4, 3.1, 0.5), "BasaltDark", bevel=0.15)
        b.set_group(b.name + "_Light%d" % (1 if sx < 0 else 2))
        b.sphere((x, -0.6, 9.15), 0.42, "NeonRed", cls="neon", segs=12, rings=8)
        b.set_group(b.name)
        b.cyl((x, -0.6, 8.7), 0.5, 0.2, "Graphite", segs=12, bevel=0.05)
        b.torus((x, -0.6, 9.15), 0.48, 0.06, "Graphite", rot=(90, 0, 0), segs=12, rsegs=4)
    # lintel
    b.box((0, 0, H + 0.9), (W + 2.0, 2.6, 1.8), "Basalt", bevel=0.25)
    for k in range(3):
        x = -1.2 + k * 0.9
        b.box((x, -1.31, H + 0.9), (0.18, 0.05, 1.2), "BasaltDark", rot=(0, 18, 0), bevel=0.0)
    for k in range(7):
        x = -W / 2 + 0.3 + k * (W - 0.6) / 6
        b.cone((x, -0.5, H + 1.75), 0.28, 0.9 + 0.3 * (k % 2), ("Bone", "BoneDark")[k % 2], segs=6)
    b.set_group(b.name + "_Void")
    b.box((0, 0.9, H / 2), (W, 0.2, H), "Black", bevel=0.0)
    b.set_group(b.name + "_Trim")
    K.glow_strip(b, (-W / 2 - 0.05, -1.25, 0.2), (-W / 2 - 0.05, -1.25, H), 0.16, "NeonRed")
    K.glow_strip(b, (W / 2 + 0.05, -1.25, 0.2), (W / 2 + 0.05, -1.25, H), 0.16, "NeonRed")
    K.glow_strip(b, (-W / 2, -1.25, H + 0.05), (W / 2, -1.25, H + 0.05), 0.16, "NeonRed")
    b.set_group(b.name + "_Door")
    b.box((0, -0.2, H / 2), (W - 0.1, 0.5, H - 0.05), "GraphiteDark", bevel=0.1)
    for k in range(6):
        b.box((0, -0.5, 0.7 + k * 1.1), (W - 0.4, 0.18, 0.3), "SteelDark", bevel=0.06)
    for k in range(8):
        b.box((-W / 2 + 0.5 + k * (W - 1.0) / 7, -0.5, 0.25), (0.45, 0.2, 0.4), ("Hazard", "Black")[k % 2],
              bevel=0.04)
    b.set_group(b.name)
    b.box((0, 0, 0.1), (W + 2.0, 3.0, 0.2), "BasaltDark", bevel=0.05)
    b.meta["render"] = dict(view=(0.35, -1.0, 0.3))
