"""v0.2 content: Mutant Simulator island (breakables, zone gates, kiosk, zone decor),
the new items (essences, coins, spin tickets, boosts) and UI icon props.

Breakables follow Config.Breakables in the v0.2 code: `size` is roughly the overall
height. Each breakable has a `<Name>_Main` part: the body the game flashes / shakes
when pets hit it (set its Material to Glass for crystals and goo, as the code does).
"""
import math
import random

from mathutils import Matrix, Vector

from .core import model, align, catmull, circle_poly, rounded_rect_poly, star_poly, heart_poly
from .models_world import helix, panel
from .models_items import _text, _outlined_text, _sparkle, _liquid, ICON_VIEW
from .models_decor import blob_poly, flatten
from . import elements

BRK = "Breakables"
SIM = "SimIsland"
DECOR = "Decor"
ITEMS = "Items"
UI = "UIIcons"

RARITY_COLS = ("LightGrey", "Green", "Blue", "Purple", "Gold", "HotPink")   # Common .. Mythic


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def _rock(m, loc, r, color="Stone", rot=(0, 0, 0), z0=0.0):
    return flatten(m.ico(loc, r, color, rot=rot, subdiv=1), z0)


def _crystal_cluster(m, base, specs, rnd=None):
    """specs: (dx, dy, r, h, color, tilt_x, tilt_y)"""
    b = Vector(base)
    for dx, dy, r, h, col, tx, ty in specs:
        m.crystal(b + Vector((dx, dy, -0.12)), r, h, col, rot=(tx, ty, (dx * 37 + dy * 23) % 60), sides=6, tip=0.3)


def _glints(m, pts, r=0.22, color="Star"):
    for p in pts:
        _sparkle(m, p, r, color)


def _coin(m, loc, r, t, rot=None, segs=20, face="GoldLight", rim="Gold"):
    """Flat coin centred on loc; its axis is local Z (use rot to tilt)."""
    R = Matrix.Identity(3) if rot is None else (rot if isinstance(rot, Matrix) else
                                                  Matrix.Rotation(0, 3, "Z"))
    m.cyl(Vector(loc) - R @ Vector((0, 0, t / 2)), r, t, rim, rot=R, segs=segs, bevel=t * 0.3, bseg=1)
    m.cyl(Vector(loc) - R @ Vector((0, 0, t * 0.62)), r * 0.72, t * 1.24, face, rot=R, segs=segs)


def look_dir(nrm):
    return align(Vector(nrm))


def _tilt(nrm, roll=0.0):
    return align(Vector(nrm), roll)


def _goo_puddle(m, r, seed, z=0.0, col="SlimeGreen", light="Biomass", depth=0.16, glow=True):
    m.extrude(blob_poly(r, 32, seed=seed, sx=1.15), depth, col, loc=(0, 0, z + depth / 2), bevel=0.06, bseg=2)
    if glow:
        m.extrude(blob_poly(r * 0.55, 24, seed=seed + 5, sx=1.1), 0.05, light, loc=(r * 0.1, -r * 0.1, z + depth + 0.02),
                  cls="neon")


def _bubble(m, loc, r, col="SlimeMintLight"):
    m.sphere(loc, r, col, cls="glass", alpha=0.55, segs=12, rings=8)
    m.sphere(Vector(loc) + Vector((-r * 0.35, -r * 0.6, r * 0.35)), r * 0.22, "EyeWhite", segs=8, rings=4)


# --------------------------------------------------------------------------
# BREAKABLES
# --------------------------------------------------------------------------
@model("Breakable_Crystal", BRK,
       "Crystal Field breakable (Config.Breakables.Crystal: hp 8, size 2.6). Three chunky ice-blue crystals on a "
       "little rock, ~2.7 tall, 2.4 wide. Breakable_Crystal_Main = the crystals (flash / shake on hit; "
       "Material Glass like the code); the rock base is Breakable_Crystal. Pivot: base centre.")
def breakable_crystal(m):
    _rock(m, (0, 0.05, 0.28), (1.05, 0.85, 0.5), "StoneDark", rot=(6, -4, 20))
    _rock(m, (0.75, -0.45, 0.15), (0.42, 0.36, 0.3), "Stone", rot=(-8, 10, 40))
    m.set_group("Breakable_Crystal_Main")
    _crystal_cluster(m, (0, 0, 0.3), [
        (0.0, 0.05, 0.46, 2.35, "IceBlue", 4, -5),
        (-0.55, -0.12, 0.34, 1.55, "Crystal", -6, -24),
        (0.52, 0.1, 0.3, 1.35, "CrystalDark", 8, 26),
    ])
    m.set_group("Breakable_Crystal")
    _glints(m, [(-0.85, -0.5, 1.9), (0.75, -0.5, 2.3)], 0.2)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.45))


@model("Breakable_BigCrystal", BRK,
       "Crystal Field big breakable (Config.Breakables.BigCrystal: hp 70, size 4.5). Geode: a split rock bowl with "
       "five blue crystals, ~4.6 tall, 4.2 wide. Breakable_BigCrystal_Main = the crystals (flash on hit, Material "
       "Glass); the rock is Breakable_BigCrystal; a glowing core sits in the middle (Neon).")
def breakable_big_crystal(m):
    # rock bowl: ring of chunky rocks
    for i in range(7):
        a = 2 * math.pi * i / 7 + 0.3
        _rock(m, (1.45 * math.cos(a), 1.25 * math.sin(a), 0.4), (0.85, 0.7, 0.62),
              "StoneDark" if i % 2 else "Stone", rot=(10 * i, -8, 40 * i))
    m.cyl((0, 0, 0), 1.6, 0.35, "StoneDark", segs=20)
    m.sphere((0, 0, 0.55), 0.42, "Cyan", cls="neon", segs=14, rings=8)
    m.set_group("Breakable_BigCrystal_Main")
    _crystal_cluster(m, (0, 0, 0.35), [
        (0.0, 0.1, 0.78, 4.15, "Blue", 2, -3),
        (-0.95, -0.2, 0.52, 2.75, "CrystalDark", -6, -26),
        (0.95, 0.0, 0.55, 3.0, "IceBlue", 6, 24),
        (-0.3, -0.85, 0.42, 2.1, "Crystal", 26, -8),
        (0.45, 0.85, 0.45, 2.4, "CrystalDark", -22, 10),
    ])
    m.set_group("Breakable_BigCrystal")
    _glints(m, [(-1.4, -0.9, 3.3), (1.35, -0.8, 3.9), (0.2, -1.1, 4.7)], 0.26)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.45))


@model("Breakable_GooPod", BRK,
       "Goo Marsh breakable (Config.Breakables.GooPod: hp 220, size 3). A wobbly see-through green goo bulb with "
       "bubbles inside and a curly tip, on a goo puddle, ~3.1 tall, 3.2 wide. Breakable_GooPod_Main is the bulb "
       "(Glass part, ~45% see-through); the glowing core inside is Neon; puddle = Breakable_GooPod.")
def breakable_goo_pod(m):
    _goo_puddle(m, 1.45, seed=4)
    m.set_group("Breakable_GooPod_Main")
    prof = [(0.0, 0.1), (0.75, 0.14), (1.12, 0.45), (1.25, 0.95), (1.15, 1.55), (0.85, 2.05), (0.45, 2.45),
            (0.18, 2.7), (0.0, 2.78)]
    m.lathe(prof, "SlimeGreen", segs=24, cls="glass", alpha=0.55)
    m.set_group("Breakable_GooPod")
    core_prof = [(0.0, 0.2), (0.55, 0.3), (0.72, 0.8), (0.6, 1.35), (0.3, 1.7), (0.0, 1.8)]
    m.lathe(core_prof, "Biomass", segs=18, cls="neon")
    for x, y, z, r in ((0.6, -0.5, 1.6, 0.16), (-0.55, -0.6, 1.1, 0.13), (0.2, -0.8, 0.75, 0.11),
                       (-0.25, -0.5, 2.05, 0.1)):
        m.sphere((x, y, z), r, "SlimeMintLight", segs=10, rings=6)
    # curly tip
    pts = [Vector((0, 0, 2.7)), Vector((0.12, 0, 3.0)), Vector((0.35, 0, 3.12)), Vector((0.5, 0, 2.98)),
           Vector((0.42, 0, 2.84))]
    cp = catmull(pts, 4)
    m.tube(cp, [0.17 - 0.12 * i / (len(cp) - 1) for i in range(len(cp))], "SlimeGreen", sides=10)
    # gloss
    m.sphere((-0.5, -1.0, 1.75), (0.16, 0.06, 0.32), "EyeWhite", rot=(0, 18, -30), segs=10, rings=6)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.4))


@model("Breakable_GooMound", BRK,
       "Goo Marsh big breakable (Config.Breakables.GooMound: hp 1500, size 5.5). Big blobby goo mound with bubbles "
       "on its skin and three goo sprouts on top, ~5.4 tall, 6.2 wide. Breakable_GooMound_Main = the mound "
       "(flash on hit); bubbles are Glass; glowing sprout tips are Neon.")
def breakable_goo_mound(m):
    _goo_puddle(m, 2.9, seed=12, glow=False)
    m.set_group("Breakable_GooMound_Main")
    lobes = ((0.0, 0.1, 1.5, 2.3, 2.0), (-1.45, -0.2, 1.0, 1.5, 1.3), (1.5, -0.1, 1.05, 1.6, 1.4),
             (0.2, -0.45, 2.75, 1.45, 1.35))
    for x, y, z, rx, rz in lobes:
        m.sphere((x, y, z), (rx, rx * 0.92, rz), "SlimeGreen", segs=22, rings=14, cut_below=0.12)

    def front_y(px, pz):
        best = 0.0
        for x, y, z, rx, rz in lobes:
            q = 1 - ((px - x) / rx) ** 2 - ((pz - z) / rz) ** 2
            if q > 0:
                best = min(best, y - rx * 0.92 * math.sqrt(q))
        return best
    m.set_group("Breakable_GooMound")
    # drips down the front
    for x, zt in ((-1.75, 0.75), (-0.35, 0.55), (1.05, 0.6), (2.2, 0.7)):
        m.sphere((x, front_y(x, zt + 0.35) + 0.18, zt), (0.3, 0.26, 0.6), "SlimeGreen", segs=12, rings=8,
                 cut_below=0.12)
    # bubbles on the skin
    for x, y, z, r in ((-1.2, -1.15, 1.6, 0.32), (0.9, -1.35, 2.2, 0.38), (1.9, -0.85, 1.3, 0.26),
                       (-0.3, -1.25, 3.3, 0.3), (-2.2, -0.6, 0.9, 0.24)):
        _bubble(m, (x, front_y(x, z) + r * 0.45, z), r)
    # sprouts
    for x, y, h, lean in ((-0.6, 0.0, 1.5, -0.4), (0.55, 0.2, 1.9, 0.35), (0.05, -0.55, 1.2, 0.1)):
        base = Vector((x, y, 3.6))
        tip = base + Vector((lean, -0.1, h))
        mid = base.lerp(tip, 0.5) + Vector((-lean * 0.4, 0, 0))
        cp = catmull([base, mid, tip], 4)
        m.tube(cp, [0.3 - 0.15 * i / (len(cp) - 1) for i in range(len(cp))], "Frog", sides=10)
        m.sphere(tip + Vector((0, 0, 0.18)), 0.36, "Biomass", cls="neon", segs=14, rings=8)
    m.sphere((-1.0, front_y(-1.0, 2.4) - 0.02, 2.4), (0.25, 0.08, 0.5), "EyeWhite", rot=(0, 20, -25), segs=10, rings=6)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.45))


def _coin_heap(m, base_r, height, n, seed, z0=0.0, coin_r=0.42, coin_t=0.13, mound="Gold", rim="GoldDark"):
    """Lathe gold mound covered with tilted coins. Returns the mound profile height function."""
    prof = [(0.0, z0), (base_r, z0), (base_r * 0.92, z0 + height * 0.2), (base_r * 0.68, z0 + height * 0.55),
            (base_r * 0.36, z0 + height * 0.85), (0.0, z0 + height)]
    m.lathe(prof, mound, segs=24, smooth=True)
    rnd = random.Random(seed)

    def surf(rr):
        # height of the mound at radius rr (piecewise)
        for (r0, h0), (r1, h1) in zip(prof[1:-1], prof[2:]):
            if r1 <= rr <= r0:
                t = (rr - r1) / max(r0 - r1, 1e-6)
                return h1 + (h0 - h1) * t
        return prof[-1][1] if rr < prof[-2][0] else z0
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        rr = base_r * math.sqrt(rnd.uniform(0.02, 0.92))
        z = surf(rr)
        nrm = Vector((math.cos(a) * 0.6, math.sin(a) * 0.6, 1.0)).normalized()
        nrm = (nrm + Vector((rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), 0))).normalized()
        c = Vector((rr * math.cos(a), rr * math.sin(a), z + coin_t * 0.2))
        _coin(m, c, coin_r * rnd.uniform(0.85, 1.1), coin_t, rot=align(nrm, rnd.uniform(0, 90)), segs=14, rim=rim)
    return surf


@model("Breakable_CoinPile", BRK,
       "Treasure Vault breakable (Config.Breakables.CoinPile: hp 3500, size 3.5). Heap of chunky gold coins with a "
       "big pink gem on top, ~3.5 tall, 4.2 wide. Breakable_CoinPile_Main = the heap and coins (flash on hit, "
       "Material Metal like the code); the gem is a separate part (Breakable_CoinPile).")
def breakable_coin_pile(m):
    m.set_group("Breakable_CoinPile_Main")
    _coin_heap(m, 2.05, 2.35, 34, seed=5)
    # a few coins standing on edge around the foot
    for x, y, ang in ((1.75, -1.0, 20), (-1.6, -1.15, -30), (0.3, -2.0, 5)):
        _coin(m, (x, y, 0.45), 0.45, 0.14, rot=Matrix.Rotation(math.radians(90), 3, "X") @
              Matrix.Rotation(math.radians(ang), 3, "Y"), segs=14)
    m.set_group("Breakable_CoinPile")
    m.crystal((0, 0, 2.15), 0.42, 1.2, "HotPink", sides=6, tip=0.42)
    m.crystal((0, 0, 2.17), 0.42, 0.3, "Pink", rot=(180, 0, 0), sides=6, tip=0.9)
    _glints(m, [(-1.2, -1.2, 2.6), (1.0, -1.3, 3.2)], 0.22)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.45))


@model("Breakable_VaultChest", BRK,
       "Treasure Vault big breakable (Config.Breakables.VaultChest: hp 22000, size 5). Treasure chest with gold "
       "trim, a padlock and coins peeking out, ~5.0 wide, 3.4 deep, 4.6 tall. Breakable_VaultChest_Main = the box "
       "(flash on hit). Breakable_VaultChest_Lid = the lid: its hinge is the back top edge of the box (Blender "
       "y = +1.7, z = 2.6); rotate it about that edge (up to ~110 degrees) to pop it open when it breaks.")
def breakable_vault_chest(m):
    W, D, H = 5.0, 3.4, 2.6
    m.set_group("Breakable_VaultChest_Main")
    m.box((0, 0, H / 2), (W, D, H), "Wood", bevel=0.2)
    for x in (-W / 2 + 0.25, W / 2 - 0.25):
        m.box((x, 0, H / 2), (0.42, D + 0.12, H + 0.06), "Gold", bevel=0.12)
    m.box((0, 0, 0.22), (W + 0.1, D + 0.1, 0.44), "GoldDark", bevel=0.12)
    m.box((0, 0, H - 0.12), (W + 0.08, D + 0.08, 0.26), "Gold", bevel=0.1)
    for x in (-1.2, 1.2):
        m.box((x, -D / 2 - 0.02, H / 2), (0.08, 0.06, H - 0.6), "WoodDark", bevel=0.02)
    # treasure inside (visible when the lid opens)
    _coin_heap(m, 1.6, 0.55, 10, seed=9, z0=H - 0.25, coin_r=0.35, coin_t=0.11)
    # lock plate on the front
    m.box((0, -D / 2 - 0.1, H - 0.55), (1.1, 0.24, 1.2), "GoldLight", bevel=0.14)
    m.cyl((0, -D / 2 - 0.24, H - 0.5), 0.16, 0.1, "Black", rot=(90, 0, 0), segs=12)
    m.box((0, -D / 2 - 0.26, H - 0.72), (0.12, 0.08, 0.3), "Black", bevel=0.02)
    # gem studs
    for x in (-1.9, 1.9):
        m.ico((x, -D / 2 - 0.08, H * 0.48), 0.22, "HotPink" if x < 0 else "Blue", subdiv=1)
    m.set_group("Breakable_VaultChest_Lid")
    # curved lid: a cylinder along X, squashed and cut flat at the hinge height
    R = D / 2

    def half_cyl(x0, length, r, col):
        ob = m.cyl((x0, 0, H), r, length, col, rot=(0, 90, 0), segs=28, bevel=0.1, bseg=2)
        for v in ob.data.vertices:
            v.co.z = H + max(v.co.z - H, 0.0) * 0.62
        ob.data.update()
    half_cyl(-(W - 0.1) / 2, W - 0.1, R, "Wood")
    for x, w in ((-W / 2 + 0.25, 0.4), (W / 2 - 0.25, 0.4), (0.0, 0.32)):
        half_cyl(x - w / 2, w, R * 1.03, "Gold")
    m.box((0, -R - 0.06, H + 0.05), (0.9, 0.2, 0.5), "GoldLight", bevel=0.08)
    m.set_group("Breakable_VaultChest")
    _glints(m, [(-2.3, -1.9, 3.9), (2.2, -1.8, 4.3)], 0.26)
    # coins spilled on the ground
    for x, y, a in ((-2.0, -2.2, 10), (1.6, -2.3, 40), (2.4, -1.9, -20)):
        _coin(m, (x, y, 0.07), 0.4, 0.13, rot=Matrix.Rotation(math.radians(a), 3, "Z"), segs=14)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.45))


# --------------------------------------------------------------------------
# SIM ISLAND
# --------------------------------------------------------------------------
def _sim_pillar(m, x, h, w=2.6):
    m.box((x, 0, 0.6), (w + 0.6, w + 0.6, 1.2), "StoneDark", bevel=0.3)
    m.box((x, 0, h / 2 + 0.6), (w, w, h), "LabWhite", bevel=0.35)
    for z in (h * 0.35, h * 0.72):
        m.box((x, 0, z), (w + 0.2, w + 0.2, 0.5), "LabTeal", bevel=0.15)
    m.box((x, 0, h + 0.85), (w + 0.5, w + 0.5, 0.7), "LabTeal", bevel=0.25)


@model("Sim_ZoneGate", SIM,
       "Mutant Simulator zone entrance arch (~25 wide, 18 tall, opening 19 x 13). Put one at each paid zone "
       "border (Goo Marsh at z=-300, Treasure Vault at z=-385) in place of the code's plain wall; line the rest of "
       "the border with Sim_ZoneFence. Parts: Sim_ZoneGate_Barrier = the panel filling the opening (Glass in the "
       "FBX; set Material ForceField, CanCollide on until the zone is bought, then hide it). Sim_ZoneGate_Sign = "
       "flat board, SurfaceGui on Front (\"Goo Marsh - 2,500\"). Sim_ZoneGate_Lock = big padlock in front of the "
       "barrier: hide it on unlock (or tween it away). The crystals on the pillars are Neon.")
def sim_zone_gate(m):
    H = 13.0
    for sx in (-1, 1):
        x = 11.0 * sx
        _sim_pillar(m, x, H + 1.0)
        m.crystal((x, 0, H + 2.15), 0.8, 2.4, "Crystal", sides=6, cls="neon")
        for k, (dx, dz) in enumerate(((-0.55, 0.3), (0.55, 0.0))):
            m.crystal((x + dx, 0.1, H + 2.0 + dz), 0.42, 1.3, "CrystalPink" if k else "CrystalDark",
                      rot=(0, 25 * (1 if dx > 0 else -1), 0), sides=6)
    # beam + sign
    m.box((0, 0, H + 1.0), (20.0, 2.2, 1.5), "LabTeal", bevel=0.3)
    m.box((0, 0, H + 1.85), (19.4, 2.3, 0.4), "SlimeGreen", bevel=0.15)
    for x, L in ((-7.5, 0.9), (-4.0, 0.6), (-0.5, 1.1), (3.2, 0.7), (6.8, 1.0)):
        top = Vector((x, -1.15, H + 1.9))
        m.tube([top, top + Vector((0, -0.02, -L))], [0.24, 0.2], "SlimeGreen", sides=10)
        m.sphere(top + Vector((0, -0.02, -L)), 0.27, "SlimeGreen", segs=12, rings=8)
    m.box((0, 0.2, H + 3.6), (13.0, 1.0, 3.6), "LabTeal", bevel=0.35)
    panel(m, "Sim_ZoneGate_Sign", (0, -0.4, H + 3.6), (12.0, 0.3, 2.8), "LabWhite")
    # inner frame lights
    for sx in (-1, 1):
        m.box((sx * 9.55, -0.1, H / 2 + 0.3), (0.3, 0.5, H - 0.2), "Cyan", cls="neon", bevel=0.08)
    m.box((0, -0.1, H + 0.15), (18.8, 0.5, 0.3), "Cyan", cls="neon", bevel=0.08)
    # force-field barrier
    m.set_group("Sim_ZoneGate_Barrier")
    m.box((0, 0, H / 2 + 0.3), (19.0, 0.3, H - 0.1), "Cyan", cls="glass", alpha=0.35, bevel=0.05)
    # padlock
    m.set_group("Sim_ZoneGate_Lock")
    lz = 6.8
    m.tube([Vector((-1.0, -0.6, lz + 0.6)), Vector((-1.0, -0.6, lz + 1.6))] +
           [Vector((-math.cos(math.pi * i / 10), -0.6, lz + 1.6 + math.sin(math.pi * i / 10))) for i in range(1, 10)] +
           [Vector((1.0, -0.6, lz + 1.6)), Vector((1.0, -0.6, lz + 0.6))], 0.32, "Silver", sides=14)
    m.box((0, -0.6, lz), (3.2, 1.1, 2.6), "Gold", bevel=0.4, bseg=3)
    m.box((0, -1.16, lz), (2.6, 0.06, 2.0), "GoldLight", bevel=0.03)
    m.cyl((0, -1.22, lz + 0.25), 0.36, 0.14, "Navy", rot=(90, 0, 0), segs=16)
    m.box((0, -1.24, lz - 0.3), (0.3, 0.1, 0.7), "Navy", bevel=0.04)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.3))


@model("Sim_ZoneFence", SIM,
       "16-stud Mutant Simulator border fence along X (~4.3 tall). Posts sit exactly on both ends, so segments "
       "tile end to end; use it to line zone borders and the island edge, with Sim_ZoneGate at the openings. "
       "Small crystals on the posts (Neon tips).")
def sim_zone_fence(m):
    for x in (-8.0, 8.0):
        m.box((x, 0, 0.3), (1.5, 1.5, 0.6), "StoneDark", bevel=0.2)
        m.box((x, 0, 1.9), (1.05, 1.05, 3.2), "LabWhite", bevel=0.25)
        m.box((x, 0, 3.55), (1.35, 1.35, 0.4), "LabTeal", bevel=0.14)
        m.crystal((x, 0, 3.7), 0.42, 1.0, "Crystal", sides=6, cls="neon")
    for z in (1.15, 2.65):
        m.box((0, 0.1, z), (14.9, 0.4, 0.5), "LabTeal", bevel=0.16)
    n = 10
    for i in range(n):
        x = -7.0 + 14.0 * (i + 0.5) / n
        m.extrude(rounded_rect_poly(0.75, 2.6, 0.36), 0.26, "LabWhite", loc=(x, -0.12, 1.9), rot=(90, 0, 0),
                  bevel=0.06, bseg=2)
    m.meta["render"] = dict(view=(0.3, -1.0, 0.35))


@model("Sim_UnlockKiosk", SIM,
       "Zone unlock pay terminal (~4.2 wide, 5.6 tall, 2.4 deep), placed just outside each zone gate (the code "
       "puts its kiosk at the gate's z + 4). Sim_UnlockKiosk_Screen = flat screen, SurfaceGui on Front (zone name "
       "and price). Sim_UnlockKiosk_Button = big green button: put the ProximityPrompt (\"Unlock\") on it. A gold "
       "coin sits half-way into the coin slot; the coin on top is decoration (spin it).")
def sim_unlock_kiosk(m):
    m.box((0, 0, 0.25), (4.2, 2.4, 0.5), "LabTealDark", bevel=0.2)
    m.box((0, 0.1, 2.3), (3.6, 1.9, 3.8), "LabWhite", bevel=0.45, bseg=3)
    m.box((0, -0.05, 4.35), (3.9, 2.1, 0.5), "LabTeal", bevel=0.2)
    m.box((0, -0.82, 3.1), (3.1, 0.3, 1.9), "LabTeal", bevel=0.18)
    panel(m, "Sim_UnlockKiosk_Screen", (0, -1.0, 3.1), (2.6, 0.12, 1.45), "Screen")
    # console ledge + button
    m.box((0, -1.05, 1.65), (3.2, 0.9, 0.35), "LabTealDark", bevel=0.12)
    m.set_group("Sim_UnlockKiosk_Button")
    m.cyl((-0.7, -1.15, 1.82), 0.5, 0.18, "LabWhite", segs=24, bevel=0.06)
    m.cyl((-0.7, -1.15, 1.95), 0.4, 0.25, "Green", segs=24, bevel=0.12)
    m.set_group("Sim_UnlockKiosk")
    # coin slot with a coin half inside
    m.box((0.85, -1.1, 1.95), (0.9, 0.5, 0.24), "Charcoal", bevel=0.06)
    _coin(m, (0.85, -1.1, 2.25), 0.36, 0.11, rot=Matrix.Rotation(math.radians(90), 3, "X"), segs=16)
    # big coin sign on top
    m.cyl((0, 0, 4.6), 0.12, 0.6, "Steel", segs=10)
    c = Vector((0, 0, 5.8))
    _coin(m, c, 0.85, 0.24, rot=Matrix.Rotation(math.radians(90), 3, "X"), segs=24)
    helix(m, c + Vector((0, -0.17, -0.42)), c + Vector((0, -0.17, 0.42)), 0.2, 1.0, 0.06, col_a="GoldDark",
          col_b="GoldDark", rung="GoldDark", rungs=3, up=(1, 0, 0), flatten=1.0, flat_v=0.2)
    _glints(m, [(1.3, -0.5, 6.3)], 0.22)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.3))


@model("Decor_CrystalRock", DECOR,
       "Crystal Field decor (not breakable): mossy rock with a big blue and pink crystal cluster, ~4.4 tall, "
       "4.6 wide. Scatter around the Crystal Field edges.")
def decor_crystal_rock(m):
    _rock(m, (0, 0.2, 0.8), (2.1, 1.7, 1.25), "Stone", rot=(8, -6, 20))
    _rock(m, (1.8, -0.7, 0.4), (0.9, 0.8, 0.7), "StoneDark", rot=(-10, 12, 50))
    flatten(m.sphere((-0.6, 0.6, 1.75), (1.1, 0.9, 0.4), "GrassDark", rot=(6, -4, 20), segs=12, rings=8), 1.45)
    _crystal_cluster(m, (0.5, -0.1, 1.5), [
        (0.0, 0.0, 0.5, 2.9, "CrystalDark", 6, 8),
        (0.55, 0.1, 0.36, 2.0, "CrystalPink", 0, 30),
        (-0.45, -0.2, 0.32, 1.6, "Crystal", -12, -24),
    ])
    m.crystal((-1.7, -0.9, 0.0), 0.3, 1.2, "CrystalPink", rot=(0, -20, 0))
    m.meta["render"] = dict(view=(0.5, -1.0, 0.4))


@model("Decor_GooLily", DECOR,
       "Goo Marsh decor: a bulb flower on a curly stem dripping goo over lily pads in a small goo pool, ~4.2 tall. "
       "Bulb glow is Neon.")
def decor_goo_lily(m):
    _goo_puddle(m, 1.9, seed=21, glow=True)
    for x, y, r, a in ((1.0, -0.6, 0.75, 20), (-1.1, -0.3, 0.6, -40), (0.2, 0.9, 0.55, 80)):
        notch = blob_poly(r, 20, seed=int(r * 10), wob=0.05)
        m.extrude(notch, 0.08, "Leaf", loc=(x, y, 0.22), rot=(0, 0, a))
    stem = catmull([(0, 0.2, 0.15), (0.25, 0.1, 1.5), (-0.15, 0.0, 2.6), (0.1, -0.1, 3.4)], 6)
    m.tube(stem, 0.14, "LeafDark", sides=10)
    c = Vector((0.1, -0.1, 3.35))
    m.lathe([(0.0, 0.0), (0.3, 0.04), (0.58, 0.3), (0.72, 0.68), (0.7, 0.9)], "SlimeGreen", loc=c, segs=20,
            cap_top=False)
    m.cyl(c + Vector((0, 0, 0.74)), 0.64, 0.08, "Biomass", segs=20, cls="neon")
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.3
        d = Vector((math.cos(a), math.sin(a), 1.4)).normalized()
        m.sphere(c + Vector((0.55 * math.cos(a), 0.55 * math.sin(a), 0.78)), (0.24, 0.15, 0.5), "Lime",
                 rot=align(d, math.degrees(a) + 90), segs=12, rings=8)
    for x, L in ((-0.32, 0.55), (0.3, 0.85)):
        top = c + Vector((x, -0.62, 0.72))
        m.tube([top, top + Vector((0, -0.06, -L))], [0.11, 0.08], "SlimeGreen", sides=8)
        m.sphere(top + Vector((0, -0.06, -L - 0.04)), 0.12, "SlimeGreen", segs=10, rings=6)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.35))


@model("Decor_TreasurePillar", DECOR,
       "Treasure Vault decor: sandstone column with gold bands and a bowl of coins and a gem on top, ~7.6 tall. "
       "Line the vault path with them.")
def decor_treasure_pillar(m):
    m.box((0, 0, 0.35), (2.8, 2.8, 0.7), "StoneDark", bevel=0.2)
    m.cyl((0, 0, 0.7), 1.1, 5.0, "Sand", r2=0.95, segs=16, bevel=0.1)
    for z in (1.0, 3.2, 5.4):
        m.torus((0, 0, z), 1.08 - 0.03 * z, 0.14, "Gold", segs=20, rsegs=6)
    m.lathe([(0.9, 5.6), (1.4, 5.9), (1.6, 6.3), (1.55, 6.5), (0.0, 6.5)], "Gold", segs=24)
    _coin_heap(m, 1.35, 0.6, 9, seed=31, z0=6.45, coin_r=0.3, coin_t=0.1)
    m.crystal((0, 0, 6.85), 0.32, 0.85, "Blue", sides=6, tip=0.42)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.35))


@model("Decor_GemPile", DECOR,
       "Treasure Vault floor scatter: a few gems and coins, ~0.9 tall, 3.2 wide. Sprinkle on the vault floor.")
def decor_gem_pile(m):
    rnd = random.Random(7)
    for i in range(8):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0.2, 1.5)
        _coin(m, (r * math.cos(a), r * math.sin(a), 0.07), 0.32, 0.11,
              rot=align(Vector((rnd.uniform(-0.2, 0.2), rnd.uniform(-0.2, 0.2), 1)), rnd.uniform(0, 90)), segs=14)
    for x, y, col, h in ((-0.6, -0.2, "HotPink", 0.8), (0.5, 0.3, "Blue", 0.65), (0.2, -0.6, "Green", 0.5),
                         (-0.1, 0.6, "Purple", 0.55)):
        m.crystal((x, y, 0.0), h * 0.42, h, col, rot=(rnd.uniform(-15, 15), rnd.uniform(-15, 15), 0), tip=0.42)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.7))


# --------------------------------------------------------------------------
# ITEMS
# --------------------------------------------------------------------------
FLASK = [(0.0, 0.0), (0.55, 0.03), (0.92, 0.28), (1.04, 0.72), (0.94, 1.18), (0.62, 1.48), (0.34, 1.62),
         (0.3, 2.02), (0.38, 2.1)]


def _essence_flask(m, element, loc=(0, 0, 0), s=1.0, label=True):
    col, dark, face, hi, liquid = elements.ELEMENT_COLORS[element]
    o = Vector(loc)
    g = [(r * s, z * s) for r, z in FLASK]
    m.lathe(g, "GlassTint", loc=o, segs=24, cls="glass", alpha=0.15, cap_top=False)
    _liquid(m, g, 0.06 * s, 1.25 * s, liquid, loc=o)
    for x, y, z, r in ((0.3, -0.1, 1.38, 0.09), (-0.2, -0.1, 1.5, 0.07), (0.45, -0.55, 0.5, 0.08)):
        m.sphere(o + Vector((x, y, z)) * s, r * s, hi, cls="neon", segs=8, rings=5)
    m.torus(o + Vector((0, 0, 1.96)) * s, 0.36 * s, 0.07 * s, "Gold", segs=20, rsegs=6)
    m.cyl(o + Vector((0, 0, 1.9)) * s, 0.27 * s, 0.5 * s, "WoodLight", r2=0.34 * s, segs=16, bevel=0.08 * s)
    if label:
        elements.emblem(m, element, o + Vector((0, -0.98, 0.78)) * s, size=0.46 * s)


def _essence_model(element):
    def build(m):
        _essence_flask(m, element)
        _sparkle(m, (0.95, -0.35, 1.95), 0.24, elements.ELEMENT_COLORS[element][3])
        _sparkle(m, (-0.95, -0.3, 1.45), 0.16)
        m.meta["render"] = ICON_VIEW
    return build


for _el, _desc in (("Water", "droplet"), ("Fire", "flame"), ("Acid", "acid splat"), ("Lightning", "lightning bolt")):
    model("Item_Essence_%s" % _el, ITEMS,
          "%s Essence (~2.4 tall): round glass flask of %s-coloured liquid with glowing bubbles (Neon) and a %s "
          "badge. Dropped by "
          "%s enemies; put into a splice it forces the %s element. Use as the world drop and the inventory icon."
          % (_el, _el.lower(), _desc, _el, _el))(_essence_model(_el))


@model("Item_EssencePack", ITEMS,
       "Essence Pack (dev product: 3 random essences): open wooden crate with three essence flasks and an 'x3' "
       "badge, ~3 tall. Store icon.")
def item_essence_pack(m):
    m.box((0, 0, 0.6), (3.2, 2.0, 1.2), "WoodLight", bevel=0.12)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box((sx * 1.5, sy * 0.9, 0.6), (0.24, 0.24, 1.24), "Wood", bevel=0.06)
    for z in (0.12, 1.12):
        for s in (-1, 1):
            m.box((0, s * 0.9, z), (2.9, 0.22, 0.22), "Wood", bevel=0.06)
    m.box((0, 0, 0.95), (2.9, 1.8, 0.1), "WoodDark", bevel=0.02)
    for x, el in ((-0.95, "Water"), (0.0, "Fire"), (0.95, "Lightning")):
        _essence_flask(m, el, (x, 0.05 if x else 0.2, 0.75), s=0.52, label=False)
    elements.emblem(m, "Acid", (-1.05, -1.08, 0.6), size=0.36)
    _outlined_text(m, "x3", (1.0, -1.25, 0.6), 0.8, 0.28, "Yellow", "OrangeDark", back=0.1)
    m.meta["render"] = ICON_VIEW


def _gold_coin(m, c, r=1.0, t=0.32):
    """Upright currency coin (face toward -Y) with a DNA helix emblem on both faces."""
    c = Vector(c)
    rot = Matrix.Rotation(math.radians(90), 3, "X")
    m.cyl(c + Vector((0, t / 2, 0)), r, t, "Gold", rot=rot, segs=32, bevel=t * 0.35, bseg=2)
    m.torus(c + Vector((0, -t / 2 - 0.01, 0)), r * 0.8, 0.05 * r, "GoldDark", rot=(90, 0, 0), segs=32, rsegs=6)
    m.torus(c + Vector((0, t / 2 + 0.01, 0)), r * 0.8, 0.05 * r, "GoldDark", rot=(90, 0, 0), segs=32, rsegs=6)
    for side in (-1, 1):
        y = c.y + side * (t / 2 + 0.04 * r)
        helix(m, (c.x, y, c.z - 0.52 * r), (c.x, y, c.z + 0.52 * r), 0.24 * r, 1.0, 0.075 * r,
              col_a="GoldLight", col_b="GoldLight", rung="GoldDark", rungs=3, up=(1, 0, 0), flatten=1.0,
              flat_v=0.15, steps=24)


@model("Item_Coin", ITEMS,
       "Coin, the v0.2 currency (~2 studs across): chunky gold coin with a DNA-helix emblem on both faces. Use for "
       "the HUD coin icon, coin pickups / burst effects from breakables (spin it) and price tags.")
def item_coin(m):
    _gold_coin(m, (0, 0, 1.05), 1.0, 0.34)
    _sparkle(m, (0.95, -0.5, 1.95), 0.22)
    m.meta["render"] = ICON_VIEW


@model("Item_CoinBag", ITEMS,
       "Sack of coins (~2.8 tall): tied cloth bag with a coin badge and coins spilling out. Use for coin rewards, "
       "the 2x Coins boost product and quest coin rewards.")
def item_coin_bag(m):
    prof = [(0.0, 0.0), (0.85, 0.05), (1.25, 0.45), (1.35, 1.0), (1.18, 1.55), (0.75, 1.95), (0.45, 2.08)]
    m.lathe(prof, "Tan", segs=24)
    m.torus((0, 0, 2.05), 0.47, 0.12, "Brown", segs=20, rsegs=8)
    m.lathe([(0.42, 2.12), (0.62, 2.35), (0.78, 2.6), (0.55, 2.66), (0.0, 2.5)], "Tan", segs=20)
    for a in (-30, 40):
        p0 = Vector((0.3, -0.35, 2.05))
        m.tube(catmull([p0, p0 + Vector((0.25 * math.cos(math.radians(a)), -0.25, -0.3)),
                        p0 + Vector((0.4 * math.cos(math.radians(a)), -0.32, -0.62))], 4), 0.06, "Brown", sides=6)
    _gold_coin(m, (0, -1.28, 1.0), 0.52, 0.16)
    for x, z in ((-0.55, 2.62), (0.1, 2.72), (0.5, 2.6)):
        _coin(m, (x, 0.0, z), 0.3, 0.1, rot=align(Vector((x, -0.3, 1)), 20), segs=14)
    for x, y in ((1.3, -0.9), (-1.35, -0.7), (0.8, -1.5)):
        _coin(m, (x, y, 0.06), 0.3, 0.1, segs=14)
    m.meta["render"] = ICON_VIEW


def _ticket_shape(w=2.6, h=1.4, notch=0.24, n=8):
    hw, hh = w / 2, h / 2
    r = 0.18
    pts = []
    # right side: from bottom-right corner up, with notch
    def corner(cx, cy, a0):
        return [(cx + r * math.cos(math.radians(a0 + 90 * i / 4)), cy + r * math.sin(math.radians(a0 + 90 * i / 4)))
                for i in range(5)]
    pts += corner(hw - r, -hh + r, 270)
    for i in range(n + 1):
        a = -math.pi / 2 + math.pi * i / n
        pts.append((hw - notch * math.cos(a), notch * math.sin(a)))
    pts += corner(hw - r, hh - r, 0)
    pts += corner(-hw + r, hh - r, 90)
    for i in range(n + 1):
        a = math.pi / 2 + math.pi * i / n
        pts.append((-hw - notch * math.cos(a), notch * math.sin(a)))
    pts += corner(-hw + r, -hh + r, 180)
    return pts


def _wheel_emblem(m, c, r, rot, depth=0.08):
    """Little six-colour spin wheel (rarity colours) facing -Y in `rot` space."""
    n = len(RARITY_COLS)
    for i, col in enumerate(RARITY_COLS):
        a0 = 2 * math.pi * i / n + math.pi / 2
        pts = [(0.0, 0.0)] + [(r * math.cos(a0 + 2 * math.pi / n * k / 4), r * math.sin(a0 + 2 * math.pi / n * k / 4))
                              for k in range(5)]
        m.extrude(pts, depth, col, loc=c, rot=rot)
    m.extrude(circle_poly(r * 1.1, 28), depth * 0.8, "EyeWhite", loc=Vector(c) + rot @ Vector((0, 0, -depth * 0.6)),
              rot=rot)
    m.extrude(circle_poly(r * 0.2, 14), depth * 1.6, "Gold", loc=c, rot=rot)


def _ticket(m, loc, tilt_x=12.0, rz=0.0, label=True, s=1.0):
    R = (Matrix.Rotation(math.radians(rz), 3, "Z") @ Matrix.Rotation(math.radians(90 - tilt_x), 3, "X"))
    o = Vector(loc)
    m.extrude([(x * s, y * s) for x, y in _ticket_shape()], 0.12 * s, "HotPink", loc=o, rot=R, bevel=0.03 * s)
    m.extrude([(x * s * 0.9, y * s * 0.82) for x, y in _ticket_shape(notch=0.2)], 0.04 * s, "Pink",
              loc=o + R @ Vector((0, 0, 0.07 * s)), rot=R)
    # dashed tear line
    for k in range(5):
        y = -0.5 + k * 0.25
        m.box(o + R @ Vector((-0.62 * s, y * s, 0.1 * s)), (0.05 * s, 0.13 * s, 0.03 * s), "EyeWhite", rot=R,
              bevel=0.01)
    _wheel_emblem(m, o + R @ Vector((-0.98 * s, 0, 0.11 * s)), 0.36 * s, R, 0.05 * s)
    if label:
        _text(m, "SPIN", o + R @ Vector((0.32 * s, 0.0, 0.11 * s)), 0.5 * s, 0.07 * s, "EyeWhite",
              rot=R @ Matrix.Rotation(math.radians(0), 3, "Z"), bevel=0.0)


@model("Item_SpinTicket", ITEMS,
       "Spin ticket (dev product '1 Spin', also the free daily spin / spin credit icon): pink ticket with a "
       "rarity-colour wheel and 'SPIN', ~2.7 wide.")
def item_spin_ticket(m):
    _ticket(m, (0, 0, 0.75), tilt_x=10, rz=-6)
    _sparkle(m, (1.35, -0.4, 1.55), 0.22)
    m.meta["render"] = ICON_VIEW


@model("Item_SpinTicket10", ITEMS,
       "Ten spins bundle (dev product '10 Spins'): fanned stack of spin tickets with a big 'x10', ~3.4 wide.")
def item_spin_ticket10(m):
    for k, (rz, dx, dz) in enumerate(((14, -0.45, 0.95), (4, -0.15, 0.85), (-6, 0.15, 0.78))):
        _ticket(m, (dx, 0.25 - 0.18 * k, dz), tilt_x=8, rz=rz, label=(k == 2))
    _outlined_text(m, "x10", (1.25, -0.95, 0.42), 0.82, 0.3, "Yellow", "OrangeDark", back=0.1)
    m.meta["render"] = ICON_VIEW


@model("Item_StatReset", ITEMS,
       "Stat Reset potion (dev product: re-spend every stat point): swirly violet potion with a circular "
       "'rewind' arrow badge, ~2.6 tall.")
def item_stat_reset(m):
    glass = [(0.5, 0.0), (0.9, 0.15), (1.05, 0.55), (1.0, 1.1), (0.7, 1.5), (0.36, 1.68), (0.32, 2.15), (0.4, 2.22)]
    m.lathe(glass, "GlassTint", segs=24, cls="glass", alpha=0.28, cap_top=False)
    _liquid(m, glass, 0.06, 1.3, "Violet")
    # swirl in the liquid
    pts = [Vector((0.8 * math.cos(t) * (1 - 0.15 * t / 6), 0.8 * math.sin(t) * (1 - 0.15 * t / 6), 0.25 + t * 0.15))
           for t in [i * 0.35 for i in range(18)]]
    m.tube(pts, 0.07, "Magenta", sides=8)
    m.torus((0, 0, 2.05), 0.4, 0.08, "Gold", segs=20, rsegs=6)
    m.cyl((0, 0, 2.0), 0.3, 0.5, "WoodLight", r2=0.38, segs=16, bevel=0.08)
    # rewind arrow badge
    c = Vector((0, -1.12, 0.82))
    m.extrude(circle_poly(0.62, 28), 0.16, "PurpleDark", loc=c + Vector((0, 0.06, 0)), rot=(90, 0, 0), bevel=0.04)
    m.extrude(circle_poly(0.52, 28), 0.08, "EyeWhite", loc=c + Vector((0, -0.04, 0)), rot=(90, 0, 0))
    arc = [c + Vector((0.3 * math.cos(math.radians(a)), -0.1, 0.3 * math.sin(math.radians(a))))
           for a in range(60, 360, 25)]
    m.tube(arc, 0.065, "Purple", sides=8)
    tip = c + Vector((0.3 * math.cos(math.radians(60)), -0.1, 0.3 * math.sin(math.radians(60))))
    m.extrude([(0.0, 0.2), (-0.18, -0.08), (0.18, -0.08)], 0.08, "Purple", loc=tip + Vector((-0.05, 0, 0.02)),
              rot=(90, 0, 125))
    _sparkle(m, (1.0, -0.35, 1.9), 0.22, "Violet")
    m.meta["render"] = ICON_VIEW


@model("Item_XPBoost", ITEMS,
       "2x XP boost potion (dev product '2x XP (30m)', also the code reward WILDS): same bottle as Item_Boost2x "
       "so they read as a pair, blue glowing liquid, '2X' label band and a gold XP star. ~3.4 tall.")
def item_xp_boost(m):
    glass = [(0.6, 0.0), (0.88, 0.08), (0.98, 0.35), (0.98, 1.55), (0.82, 1.85), (0.45, 2.05),
             (0.4, 2.45), (0.48, 2.55)]
    m.lathe(glass, "GlassTint", segs=28, cls="glass", alpha=0.18, cap_top=False)
    _liquid(m, glass, 0.06, 1.6, "Blue", cls="neon")
    m.cyl((0, 0, 0.5), 1.0, 0.72, "Cream", segs=28, cap=False)
    m.torus((0, 0, 0.5), 1.0, 0.05, "BlueDark", segs=28, rsegs=6)
    m.torus((0, 0, 1.22), 1.0, 0.05, "BlueDark", segs=28, rsegs=6)
    _text(m, "2X", (0, -1.05, 0.86), 0.74, 0.18, "BlueDark", bevel=0.02)
    m.torus((0, 0, 2.08), 0.47, 0.09, "Gold", segs=24, rsegs=8)
    m.cyl((0, 0, 2.3), 0.37, 0.5, "WoodLight", r2=0.45, segs=20, bevel=0.1)
    m.star((0.95, -0.45, 2.45), 0.48, 0.2, "Gold", rot=(90, 0, -12), bevel=0.05)
    _text(m, "XP", (0.95, -0.6, 2.42), 0.26, 0.06, "OrangeDark", rot=(90, 0, -12), bevel=0.0)
    _sparkle(m, (-1.0, -0.3, 2.0), 0.22, "Sky")
    m.meta["render"] = ICON_VIEW


# --------------------------------------------------------------------------
# UI ICONS
# --------------------------------------------------------------------------
@model("Icon_Stat_Power", UI,
       "Stat icon: Power (+punch, +pet damage). A chunky red boxing glove punching out of an impact star. For "
       "the Stats panel (Config.Stats.Power is coral red).")
def icon_stat_power(m):
    # star burst behind
    m.star((1.0, 0.75, 1.6), 1.6, 0.16, "Yellow", r_in=0.95, n=8, rot=(90, 0, 0))
    m.star((1.0, 0.66, 1.6), 1.25, 0.12, "Orange", r_in=0.75, n=8, rot=(90, 0, 0))
    # boxing glove punching toward the right / the viewer
    d = Vector((1.0, -0.2, 0.12)).normalized()
    side = d.cross(Vector((0, 0, 1))).normalized()
    up = side.cross(d).normalized()
    c = Vector((0.45, -0.1, 1.5))
    rot = align(d)
    m.sphere(c, (0.95, 0.88, 1.18), "Red", rot=rot, segs=28, rings=16)                 # fist
    m.sphere(c + d * 0.25 + up * 0.62 - side * 0.12, (0.5, 0.42, 0.85), "Red", rot=rot, segs=18, rings=10)
    tc = c + side * 0.62 + d * 0.05 + up * 0.05
    m.sphere(tc, (0.4, 0.34, 0.72), "Red", rot=rot, segs=16, rings=8)                  # thumb
    m.tube([tc - d * 0.62 + up * 0.32 + side * 0.08, tc + up * 0.4 + side * 0.1, tc + d * 0.66 + up * 0.18],
           0.045, "RedDark", sides=6)
    m.tube([c - d * 0.55 + up * 0.75, c + d * 0.65 + up * 0.72], 0.05, "RedDark", sides=6)   # seam
    cuff = c - d * 1.0
    m.cyl(cuff - d * 0.55, 0.78, 0.75, "EyeWhite", rot=rot, segs=24, bevel=0.2)
    m.torus(cuff - d * 0.12, 0.8, 0.09, "Red", rot=rot, segs=24, rsegs=6)
    m.sphere(c + d * 0.2 + up * 0.62 + side * 0.62, (0.14, 0.3, 0.07), "EyeWhite",
             rot=look_dir(side), segs=10, rings=6)                                    # shine
    for p in ((1.45, -0.4, 2.3), (1.55, -0.3, 0.75)):
        _sparkle(m, p, 0.2, "EyeWhite")
    m.meta["render"] = ICON_VIEW


@model("Icon_Stat_Vitality", UI,
       "Stat icon: Vitality (+max health). A big glossy red heart with a green plus badge (Config.Stats.Vitality "
       "green).")
def icon_stat_vitality(m):
    m.extrude(heart_poly(1.35, 40), 0.7, "Red", loc=(0, 0, 1.45), rot=(90, 0, 0), bevel=0.25, bseg=3)
    m.sphere((-0.55, -0.42, 1.95), (0.3, 0.08, 0.2), "EyeWhite", rot=(0, 30, 0), segs=12, rings=6)
    c = Vector((0.85, -0.55, 0.85))
    m.extrude(circle_poly(0.55, 28), 0.2, "EyeWhite", loc=c + Vector((0, 0.05, 0)), rot=(90, 0, 0), bevel=0.04)
    m.extrude(circle_poly(0.46, 28), 0.26, "Green", loc=c + Vector((0, -0.02, 0)), rot=(90, 0, 0), bevel=0.05)
    w, t = 0.3, 0.1
    plus = [(t, w), (-t, w), (-t, t), (-w, t), (-w, -t), (-t, -t), (-t, -w), (t, -w), (t, -t), (w, -t), (w, t),
            (t, t)]
    m.extrude(plus, 0.12, "EyeWhite", loc=c + Vector((0, -0.18, 0)), rot=(90, 0, 0), bevel=0.02)
    m.meta["render"] = ICON_VIEW


@model("Icon_Stat_Fortune", UI,
       "Stat icon: Fortune (+coins, +luck). A four-leaf clover with a gold coin in front (Config.Stats.Fortune "
       "gold).")
def icon_stat_fortune(m):
    c = Vector((-0.15, 0.1, 1.55))
    for k in range(4):
        a = 45 + 90 * k
        d = Vector((math.cos(math.radians(a)), 0, math.sin(math.radians(a))))
        # heart_poly points down: rotate so the tip points to the centre
        m.extrude(heart_poly(0.62, 32), 0.22, "Leaf" if k % 2 else "Green", loc=c + d * 0.52,
                  rot=Matrix.Rotation(math.radians(90), 3, "X") @ Matrix.Rotation(math.radians(a - 90), 3, "Z"),
                  bevel=0.07, bseg=2)
    m.sphere(c + Vector((0, -0.12, 0)), 0.16, "LeafDark", segs=12, rings=8)
    m.tube(catmull([c + Vector((0, 0, -0.1)), c + Vector((0.15, 0, -0.8)), c + Vector((0.45, 0, -1.4))], 4), 0.08,
           "LeafDark", sides=8)
    _gold_coin(m, (0.8, -0.6, 0.75), 0.62, 0.2)
    _sparkle(m, (-1.2, -0.3, 2.4), 0.2)
    m.meta["render"] = ICON_VIEW


def _element_icon(element):
    def build(m):
        elements.emblem(m, element, (0, 0, 1.35), size=1.3)
        m.meta["render"] = dict(view=(0.2, -1.0, 0.15))
    return build


for _el in elements.ELEMENTS:
    model("Icon_Element_%s" % _el, UI,
          "Element badge: %s (round badge with its symbol, ~2.6 across). Use in the UI next to a mutant's name, "
          "on enemy nameplates and in the element-cycle help. Same geometry as the badges fitted to the mutant "
          "kits (sam/elements.py)." % _el)(_element_icon(_el))
