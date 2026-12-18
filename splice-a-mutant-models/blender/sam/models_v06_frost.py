"""v0.6: Frozen Wild (Feral Wild II). The same pie-shaped island as the Feral Wilds, five areas round a crater,
re-skinned as snow and ice: Frost Shore, Pine Drifts, Ice Caverns, Aurora Fields, Blizzard Peak, and the Frozen
Crater in the middle.

Style: the Feral Wilds kit (chunky, bevelled, low-poly) in ice, snow, frosted rock and dark pine, with NeonCyan as
the island's accent (NeonMint / NeonPurple only in the aurora). Signs are blank boards in their own group for a
SurfaceGui. Front -Y (Roblox -Z), pivot bottom-centre, studs."""
import math
import random

from mathutils import Vector, Matrix

from .core import model, align, catmull
from . import w2kit as K
from .v06kit import (_rock, _horn, _leaf, _crack, _blob, _sector, _in_gap, _tilt, _shard, _vein, snowcap, icicle,
                     spike, ribbon)

CAT = "FrozenWild"
CYAN = "NeonCyan"


def _lite(b):
    b.max_bseg = 1


def _ice_block_stack(b, x, rnd, z=1.1, tag=0):
    blocks = ((3.4, 3.2, 2.4), (3.1, 3.0, 2.2), (2.8, 2.8, 2.0), (2.5, 2.6, 1.8))
    for k, (w, d, h) in enumerate(blocks):
        b.box((x + rnd.uniform(-0.15, 0.15), rnd.uniform(-0.1, 0.1), z + h / 2), (w, d, h),
              ("IceBlue", "Ice", "Frost", "IceBlue")[(k + tag) % 4], rot=(0, 0, rnd.uniform(-8, 8)), bevel=0.32)
        z += h - 0.05
    return z


# ===================================================================================================== features
@model("FrostWild_AreaGate", CAT, "Level gate in a ridge gap: two pylons of stacked ice blocks on frosted rock, frozen "
                                  "timber posts with ice bands, a snowy log lintel hung with icicles, a snowflake crest, "
                                  "a blank sign board (the code writes the level) and a glowing barrier curtain the code "
                                  "hides for players who may pass. 18 x 5, about 13 tall.")
def area_gate(b):
    _lite(b)
    rnd = random.Random(11)
    PX = 7.0
    for i, sx in enumerate((-1, 1)):
        x = sx * PX
        _rock(b, (x - sx * 0.1, 0.1, 0.8), (1.8, 1.75, 1.3), "FrostDark", seed=i + 1)
        top = _ice_block_stack(b, x, rnd, tag=i)
        snowcap(b, (x, 0.05, top), 1.5, h=0.55, seed=i + 3)
        snowcap(b, (x - sx * 0.7, -0.5, 1.95), 0.8, h=0.3, seed=i + 7, n=2)
        px = x - sx * 1.75
        b.cyl((px, 0, 0), 0.48, 11.0, "TimberDark", segs=10, bevel=0.12)
        for zz in (2.2, 6.4):
            b.torus((px, 0, zz), 0.56, 0.15, "IceBlue", segs=10, rsegs=4)
        for s2 in (-1, 1):                         # two ice horns curling out of the pylon top
            _horn(b, [(x + s2 * 0.5, 0.0, top - 0.4), (x + s2 * 0.9 + sx * 0.6, -0.1, top + 1.1),
                      (x + sx * 1.3, -0.15, top + 2.1)], 0.32, 0.05, "Ice", sides=6)
        for k in range(3):                          # icicles off the front of the top block
            icicle(b, (x - 1.0 + k, -1.35, top - 1.8), 0.9 + 0.3 * (k % 2), 0.16, "Ice")
        ly = -2.05                                 # lantern on an ice bracket (own group: code lights it)
        K.rod(b, (x, -1.35, 6.9), (x, ly, 7.15), 0.13, "SteelDark", segs=6)
        b.cyl((x, ly, 6.95), 0.42, 0.28, "NavyDark", segs=8)
        b.cone((x, ly, 7.2), 0.48, 0.5, "FrostDark", segs=8)
        for k in range(3):
            a = math.radians(90 + 120 * k)
            K.rod(b, (x + math.cos(a) * 0.42, ly + math.sin(a) * 0.42, 6.0),
                  (x + math.cos(a) * 0.42, ly + math.sin(a) * 0.42, 6.98), 0.06, "SteelDark", segs=5)
        b.torus((x, ly, 6.0), 0.42, 0.07, "SteelDark", segs=10, rsegs=4)
        b.set_group("FrostWild_AreaGate_Lamp%d" % (i + 1))
        b.sphere((x, ly, 6.48), 0.36, CYAN, cls="neon", segs=10, rings=7)
        b.set_group(b.name)
    # lintel: a frozen log with a smaller one on top, snow along the top, icicles under it
    b.cyl((-8.8, 0, 10.2), 0.9, 17.6, "TimberDark", rot=(0, 90, 0), segs=12, bevel=0.25)
    b.cyl((-7.6, 0.25, 11.35), 0.6, 15.2, "Timber", rot=(0, 90, 0), segs=10, bevel=0.2)
    for x in (-6.0, -2.5, 2.8, 6.2):
        snowcap(b, (x, 0.2, 11.85), 1.3, h=0.35, seed=int(x * 3) % 11, n=2)
    for x in (-6.9, -5.3, 5.3, 6.9):
        b.torus((x, 0.08, 10.55), 1.05, 0.15, "IceBlue", rot=(0, 90, 0), segs=12, rsegs=4)
    for k in range(9):
        x = -4.2 + k * 1.05
        if abs(x) < 2.8:
            continue
        icicle(b, (x, -0.55, 9.45), 0.7 + 0.5 * ((k * 7) % 3) / 2, 0.17, "Ice")
    # snowflake crest over the middle
    crest = [(0, -1.25), (1.25, -0.45), (1.05, 0.95), (0, 1.45), (-1.05, 0.95), (-1.25, -0.45)]
    b.extrude(crest, 0.55, "FrostDark", loc=(0, -0.95, 11.0), rot=(90, 0, 0), bevel=0.15)
    for k in range(6):
        a = math.radians(90 + 60 * k)
        p0 = Vector((0, -1.3, 11.05))
        p1 = p0 + Vector((math.cos(a) * 1.15, 0, math.sin(a) * 1.15))
        K.beam(b, p0, p1, 0.2, "IceBlue", d=0.2, bevel=0.05)
        b.ico(p1, 0.17, "Ice", subdiv=1)
    b.ico((0, -1.4, 11.05), 0.42, CYAN, subdiv=1, cls="neon")
    for s2 in (-1, 1):
        _horn(b, [(s2 * 0.8, -0.8, 11.9), (s2 * 1.6, -0.75, 12.9), (s2 * 2.9, -0.6, 13.4), (s2 * 3.7, -0.5, 13.0)],
              0.34, 0.06, "Ice", sides=6)
    # the sign
    for x in (-2.0, 2.0):
        K.rod(b, (x, -0.42, 8.84), (x, -0.2, 9.5), 0.08, "SteelDark", segs=6)
    K.board(b, (0, -0.42, 7.9), 5.2, 1.9, trim="FrostDark", depth=0.35, group="FrostWild_AreaGate_Sign",
            face="NavyDark")
    # barrier curtain (own group: hidden for players who may pass)
    b.set_group("FrostWild_AreaGate_Barrier")
    b.box((0, 0, 3.45), (9.4, 0.16, 6.5), "IceBlue", cls="glass", alpha=0.3, bevel=0.04)
    b.box((0, 0, 0.12), (9.4, 0.34, 0.14), CYAN, cls="neon", bevel=0.04)
    for x in (-3.2, 0.0, 3.2):
        b.box((x, 0, 3.45), (0.08, 0.2, 6.4), CYAN, cls="neon", bevel=0.02)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.28))


@model("FrostWild_ArrivalSign", CAT, "Arrival map board: a big blank board (the code draws the five areas, names "
                                     "and levels) in a frozen timber frame under a snowy plank roof with icicles. 10 x 3.")
def arrival_sign(b):
    _lite(b)
    for i, sx in enumerate((-1, 1)):
        x = sx * 4.4
        _rock(b, (x, 0.0, 0.38), (0.6, 0.58, 0.62), "FrostDark", seed=20 + i)
        b.cyl((x, 0, 0), 0.42, 7.5, "TimberDark", segs=10, bevel=0.1)
        for zz in (1.5, 6.3):
            b.torus((x, 0, zz), 0.5, 0.13, "IceBlue", segs=10, rsegs=4)
    K.board(b, (0, -0.05, 4.2), 8.3, 4.6, trim="TimberDark", depth=0.45, group="FrostWild_ArrivalSign_Board",
            face="Frost")
    b.box((0, -0.05, 1.75), (8.6, 0.6, 0.35), "Timber", bevel=0.1)
    for sy in (-1, 1):
        b.box((0, sy * 0.6, 7.45), (9.6, 1.4, 0.24), "TimberDark", rot=(-sy * 24, 0, 0), bevel=0.08)
        b.box((0, sy * 0.62, 7.62), (9.4, 1.2, 0.2), "Snow", rot=(-sy * 24, 0, 0), bevel=0.08)
    b.cyl((-4.85, 0, 7.72), 0.24, 9.7, "Timber", rot=(0, 90, 0), segs=8)
    snowcap(b, (-2.4, 0.0, 7.95), 1.0, h=0.3, seed=4, n=2)
    snowcap(b, (2.6, 0.0, 7.95), 0.9, h=0.3, seed=8, n=2)
    for k in range(10):
        x = -4.3 + k * 0.95
        icicle(b, (x, -1.3, 6.98), 0.45 + 0.35 * ((k * 5) % 3) / 2, 0.12, "Ice")
    K.glow_strip(b, (-4.0, -0.62, 6.86), (4.0, -0.62, 6.86), 0.12, CYAN)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.22))


@model("FrostWild_EggStand", CAT, "Frost Egg stand (Blizzard Peak): an ice plinth on frosted rock, three ice-claw "
                                  "cradles with egg spots, a blank sign on two ice posts and two crystal arches with "
                                  "lamps the code recolours. 10 x 8.")
def egg_stand(b):
    _lite(b)
    b.box((0, 0, 0.45), (9.4, 7.2, 0.9), "FrostDark", bevel=0.35)
    b.box((0, 0.1, 1.08), (8.6, 6.3, 0.46), "Frost", bevel=0.2)
    top = 1.3
    b.box((0, -3.55, 0.22), (5.0, 0.9, 0.44), "IceBlue", bevel=0.15)
    for i, (x, y) in enumerate(((-3.9, -2.9), (3.95, -2.85), (-3.85, 2.95), (3.9, 2.9))):
        _rock(b, (x, y, 0.55), (0.9, 0.85, 0.8), ("FrostDark", "Basalt")[i % 2], seed=30 + i)
        snowcap(b, (x, y, 1.15), 0.6, h=0.22, seed=i, n=1)
    K.glow_strip(b, (-4.0, -3.08, 1.22), (4.0, -3.08, 1.22), 0.12, CYAN)
    snowcap(b, (-3.2, 2.2, top), 0.9, h=0.3, seed=2)
    snowcap(b, (3.4, -2.2, top), 0.7, h=0.25, seed=5)
    for i, x in enumerate((-2.9, 0.0, 2.9)):
        lift = 0.7 if i == 1 else 0.0
        cz = top + lift
        if lift:
            b.cyl((x, 0.2, top - 0.02), 1.45, lift + 0.02, "FrostDark", segs=8, bevel=0.15)
        b.cyl((x, 0.2, cz), 1.05, 0.5, "IceBlue", r2=1.25, segs=10, bevel=0.12)
        b.torus((x, 0.2, cz + 0.5), 1.15, 0.13, "Ice", segs=12, rsegs=4)
        for k in range(4):
            a = math.radians(45 + 90 * k)
            c, s = math.cos(a), math.sin(a)
            _horn(b, [(x + c * 0.95, 0.2 + s * 0.95, cz + 0.45), (x + c * 1.3, 0.2 + s * 1.3, cz + 1.4),
                      (x + c * 0.85, 0.2 + s * 0.85, cz + 2.4)], 0.2, 0.04, "Ice", sides=5)
        b.set_group("FrostWild_EggStand_Egg%d" % (i + 1))
        b.sphere((x, 0.2, cz + 0.55 + 1.15), (0.92, 0.92, 1.2), "Ice", segs=14, rings=10)
        b.set_group(b.name)
    for x in (-3.6, 3.6):
        b.crystal((x, 2.75, top - 0.05), 0.34, 5.7, "IceBlue", sides=6, tip=0.15)
    K.board(b, (0, 2.75, 5.7), 7.0, 1.8, trim="FrostDark", depth=0.35, group="FrostWild_EggStand_Sign",
            face="NavyDark")
    snowcap(b, (0, 2.75, 6.62), 1.6, h=0.25, seed=12, n=2)
    for i, sx in enumerate((-1, 1)):
        x = sx * 4.45
        for sy in (-1, 1):
            _horn(b, [(x, sy * 2.75, 1.0), (x + sx * 0.15, sy * 3.0, 4.0), (x + sx * 0.05, sy * 1.9, 6.6),
                      (x, sy * 0.3, 7.45)], 0.45, 0.14, "IceBlue", sides=6)
        b.ico((x, 0, 7.5), 0.5, "Ice", subdiv=1)
        K.rod(b, (x, 0, 7.2), (x, 0, 6.65), 0.06, "SteelDark", segs=5)
        b.cone((x, 0, 6.45), 0.42, 0.4, "NavyDark", segs=8)
        b.set_group("FrostWild_EggStand_Lamp%d" % (i + 1))
        b.sphere((x, 0, 6.1), 0.4, CYAN, cls="neon", segs=10, rings=7)
        b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


def _icy_ring(b, rnd, r0, gaps, step, seed0, tall=(2.6, 4.8)):
    ang, k = 0.0, 0
    while ang < 360:
        if not _in_gap(ang, gaps):
            a = math.radians(ang)
            r = r0 + rnd.uniform(-0.3, 0.3)
            p = (math.cos(a) * r, math.sin(a) * r, 0.0)
            if k % 2 == 0:
                h = rnd.uniform(*tall)
                rr = rnd.uniform(0.8, 1.2)
                M = _shard(b, p, rr, h, ("IceBlue", "Ice")[k % 4 // 2], direction=ang, tilt=rnd.uniform(6, 14),
                           sides=5)
                if k % 4 == 0:
                    _vein(b, p, M, rr, h, 180, sides=5, color=CYAN, seed=k)
            else:
                s = rnd.uniform(1.1, 1.6)
                _rock(b, (p[0], p[1], 0.35), (s * 1.1, s, s * 0.75), ("FrostDark", "Basalt")[k % 4 // 2],
                      seed=seed0 + k)
                snowcap(b, (p[0], p[1], 0.35 + s * 0.6), s * 0.7, h=0.25, seed=k, n=1)
            k += 1
        ang += step


@model("FrostWild_Arena_Den", CAT, "Area-boss arena (Snowball Goo in Frost Shore, The Frostbite Hydra in Ice "
                                   "Caverns): a packed-snow floor, a ring of snowdrifts, ice shards and frosted rocks "
                                   "with three wide openings, frozen puddles and a spawn disc. Circle 19.")
def arena_den(b):
    _lite(b)
    b.cyl((0, 0, 0), 15.2, 0.2, "Snow", segs=48)
    b.lathe([(14.6, 0.0), (18.6, 0.0), (17.5, 0.6), (16.5, 0.9), (15.5, 0.35), (14.6, 0.15)], "FrostDark", segs=48,
            cap_bottom=False, cap_top=False)
    gaps = ((270, 19), (30, 19), (150, 19))
    rnd = random.Random(5)
    _icy_ring(b, rnd, 16.7, gaps, 8.5, 100, tall=(2.8, 4.8))
    ang = 4.0
    while ang < 360:                               # snow mounds behind the ring
        if not _in_gap(ang, gaps):
            a = math.radians(ang)
            b.sphere((math.cos(a) * 18.2, math.sin(a) * 18.2, 0.0), (2.6, 2.1, 1.5), ("Snow", "FrostLight")[int(ang) % 2],
                     rot=(0, 0, ang), segs=8, rings=4, cut_below=0.0)
        ang += 16.0
    for c, hw in gaps:                             # ice lanterns either side of each opening
        for s2 in (-1, 1):
            a = math.radians(c + s2 * (hw - 2.5))
            p = Vector((math.cos(a) * 16.4, math.sin(a) * 16.4, 0))
            b.cyl(p, 0.4, 4.2, "TimberDark", segs=7)
            b.sphere(p + Vector((0, 0, 4.55)), 0.5, CYAN, cls="neon", segs=10, rings=7)
            b.cone(p + Vector((0, 0, 4.9)), 0.6, 0.6, "FrostDark", segs=8)
            snowcap(b, p + Vector((0, 0, 5.45)), 0.4, h=0.18, n=0)
    for i, (r, a, sx, sy) in enumerate(((7.5, 40, 2.2, 1.5), (10.5, 115, 1.6, 1.2), (8.0, 200, 2.6, 1.8),
                                       (11.5, 320, 1.8, 1.3))):
        aa = math.radians(a)
        b.extrude(_blob(1.0, 12, seed=i), 0.08, "IceBlue", loc=(math.cos(aa) * r, math.sin(aa) * r, 0.22),
                  rot=(0, 0, a), scale=(sx, sy, 1.0), cls="glass", alpha=0.6)
    b.set_group("FrostWild_Arena_Den_Spawn")
    b.cyl((0, 0, 0.19), 2.6, 0.07, "FrostDark", segs=24)
    b.torus((0, 0, 0.27), 2.3, 0.08, CYAN, cls="neon", segs=32, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.75), margin=1.0)


@model("FrostWild_Arena_BlizzardWyrm", CAT, "Final-boss arena on Blizzard Peak: a cracked blue-ice floor with "
                                            "glowing cracks, a ring of tall ice shards and frosted boulders with three "
                                            "openings, four ice pillars with cyan cores and a frozen throne wall at the "
                                            "back where The Blizzard Wyrm lands. Circle 24.")
def arena_wyrm(b):
    _lite(b)
    R = 20.0
    b.cyl((0, 0, 0), R, 0.2, "IceBlue", segs=56)
    b.lathe([(R - 0.6, 0.0), (R + 4.2, 0.0), (R + 3.0, 0.6), (R + 2.0, 0.95), (R + 0.8, 0.35), (R - 0.6, 0.15)],
            "Frost", segs=56, cap_bottom=False, cap_top=False)
    b.cyl((0, 0, 0.19), 9.0, 0.05, "Ice", segs=40)
    for i in range(8):
        a = i * 45 + 10
        aa = math.radians(a)
        _crack(b, (math.cos(aa) * 4.0, math.sin(aa) * 4.0), a, 11.0 + (i % 3) * 1.5, seed=200 + i, z=0.22,
               color=CYAN)
    gaps = ((270, 17), (30, 15), (150, 15))
    rnd = random.Random(9)
    _icy_ring(b, rnd, R + 1.8, gaps, 7.5, 300, tall=(3.2, 6.0))
    for i, a in enumerate((0, 60, 120, 180)):     # four ice pillars round the back half
        aa = math.radians(a + 0)
        if _in_gap(a, gaps):
            continue
        p = Vector((math.cos(aa) * (R - 3.0), math.sin(aa) * (R - 3.0), 0))
        b.cyl(p, 1.3, 0.6, "FrostDark", segs=8, bevel=0.15)
        b.crystal(p + Vector((0, 0, 0.5)), 1.0, 9.0, "IceBlue", sides=6, tip=0.25, cls="glass", alpha=0.55)
        b.crystal(p + Vector((0, 0, 0.5)), 0.42, 8.2, CYAN, sides=6, tip=0.35, cls="neon")
        b.crystal(p + Vector((0, 0, 0.4)), 1.1, 2.0, "Frost", sides=6, tip=0.05)
    # throne wall at the back (north = +Y): a curved ice wall with a perch
    for k in range(9):
        a = 55 + k * 8.75
        aa = math.radians(a)
        h = 7.0 + 4.0 * math.sin(math.pi * k / 8)
        p = (math.cos(aa) * (R + 5.5), math.sin(aa) * (R + 5.5), 0.0)
        b.crystal(p, 2.0, h, ("IceBlue", "Ice", "Frost")[k % 3], rot=_tilt(a + 180, 6), sides=6, tip=0.3)
    b.box((0, R + 2.0, 1.2), (8.0, 4.0, 2.4), "FrostDark", bevel=0.4)
    snowcap(b, (0, R + 2.0, 2.4), 3.2, h=0.4, seed=3, n=3)
    b.set_group("FrostWild_Arena_BlizzardWyrm_Spawn")
    b.cyl((0, 0, 0.24), 3.2, 0.07, "NavyDark", segs=28)
    b.torus((0, 0, 0.32), 2.9, 0.1, CYAN, cls="neon", segs=36, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.7), margin=1.0)


@model("FrostWild_Crater_FrostColossus", CAT, "Server-boss crater in the island centre (Frost Colossus): a round "
                                              "frozen floor with glowing cracks, a low stepped snow rim (players see "
                                              "in) with four openings, four ice-crystal pylons wrapped in giant tusks "
                                              "at the diagonals, and a tusk arch over the north opening carrying a "
                                              "blank board for the health bar. Circle 40.")
def crater_colossus(b):
    _lite(b)
    b.cyl((0, 0, 0), 33.4, 0.3, "Snow", segs=64)
    b.cyl((0, 0, 0.28), 20.2, 0.05, "IceBlue", segs=56)
    secs = ((9.5, 80.5), (99.5, 170.5), (189.5, 257.0), (283.0, 350.5))
    rr = random.Random(77)
    for a0, a1 in secs:
        _sector(b, 33.2, 39.9, a0, a1, 0.0, 1.0, "BasaltLight", bevel=0.25)
        _sector(b, 35.0, 38.6, a0 + 0.6, a1 - 0.6, 0.0, 2.0, "FrostDark", bevel=0.3)
        n = 3
        for j in range(n):                         # ice shards and snow along the rim top
            a = a0 + (a1 - a0) * (j + 0.5) / n + rr.uniform(-3, 3)
            aa = math.radians(a)
            p = (math.cos(aa) * 37.4, math.sin(aa) * 37.4, 1.9)
            if j % 2 == 0:
                _shard(b, p, rr.uniform(1.0, 1.4), rr.uniform(3.5, 6.5), ("IceBlue", "Ice")[j % 4 // 2],
                       direction=a + 180, tilt=rr.uniform(8, 16), sides=5)
            else:
                snowcap(b, p, 1.6, h=0.55, seed=j, n=0)
    for i in range(8):
        a = i * 45 + 22.5 + (7 if i % 2 else -5)
        aa = math.radians(a)
        _crack(b, (math.cos(aa) * 6.0, math.sin(aa) * 6.0), a, 13.0 + (i % 3) * 3.0, seed=400 + i, z=0.34, r=0.16,
               color=CYAN)
    gaps = ((270, 13.0), (0, 9.5), (90, 9.5), (180, 9.5))
    rnd = random.Random(21)
    for i in range(9):
        a = i * 40 + 18 + rnd.uniform(-8, 8)
        if _in_gap(a, gaps):
            a += 15
        aa = math.radians(a)
        r = rnd.uniform(25.0, 30.5)
        s = rnd.uniform(1.1, 1.9)
        _rock(b, (math.cos(aa) * r, math.sin(aa) * r, 0.5), (s * 1.15, s, s * 0.7), ("FrostDark", "Basalt")[i % 2],
              seed=500 + i)
        snowcap(b, (math.cos(aa) * r, math.sin(aa) * r, 0.5 + s * 0.55), s * 0.8, h=0.3, seed=i, n=0)
    PH = 17.0
    for i, a in enumerate((45, 135, 225, 315)):
        aa = math.radians(a)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        t = Vector((-d.y, d.x, 0))
        base = d * 36.6 + Vector((0, 0, 2.0))
        _rock(b, base + Vector((0, 0, 0.8)), (2.6, 2.4, 1.9), "FrostDark", seed=600 + i, floor=2.0)
        M = _shard(b, base + Vector((0, 0, 0.6)), 2.0, PH, "IceBlue", direction=a + 180, tilt=4, sides=6, tip=0.25)
        _vein(b, base + Vector((0, 0, 0.6)), M, 2.0, PH, 0, sides=6, color=CYAN, seed=i, z0=0.1, z1=0.7, wr=0.16)
        for zz in (7.0, 11.5):
            b.torus(base + Vector((0, 0, zz)), 2.0 - zz * 0.025, 0.22, "SteelDark", segs=12, rsegs=4)
        for s2 in (-1, 1):                         # mammoth tusks
            _horn(b, [base + t * s2 * 2.4 + Vector((0, 0, 0.3)), base + t * s2 * 3.6 + Vector((0, 0, 5.8)),
                      base + t * s2 * 2.8 + Vector((0, 0, 11.5)), base + t * s2 * 1.1 + Vector((0, 0, 16.0))],
                  0.8, 0.16, "Bone", sides=8)
        tip = base + Vector((0, 0, 0.6 + PH * 0.8))
        b.crystal(tip, 0.95, 4.6, CYAN, sides=6, tip=0.4, cls="neon")
        b.torus(tip + Vector((0, 0, 0.45)), 1.2, 0.2, "FrostDark", segs=12, rsegs=4)
        snowcap(b, base + Vector((0, 0, 1.9)), 2.2, h=0.4, seed=i + 20, n=1)
    ends = []
    for a in (80.5, 99.5):
        aa = math.radians(a)
        ends.append(Vector((math.cos(aa) * 36.8, math.sin(aa) * 36.8, 2.0)))
    for p in ends:
        sx = 1 if p.x > 0 else -1
        _rock(b, p + Vector((0, 0, 0.5)), (1.4, 1.3, 1.1), "FrostDark", seed=700 + (sx > 0), floor=2.0)
        _horn(b, [p + Vector((0, 0, 0.4)), p + Vector((sx * 0.6, 0, 5.0)), p + Vector((-sx * 1.2, 0, 10.2)),
                  Vector((sx * 0.4, p.y, 13.6))], 0.62, 0.2, "Bone", sides=8)
    b.torus((0, ends[0].y, 13.5), 0.55, 0.18, "IceBlue", rot=(0, 90, 0), segs=10, rsegs=4)
    for x in (-3.0, 3.0):
        K.rod(b, (x, ends[0].y - 0.2, 11.5), (x * 0.6, ends[0].y, 13.0), 0.09, "SteelDark", segs=6)
    K.board(b, (0, ends[0].y - 0.3, 10.7), 9.0, 1.6, trim="FrostDark", depth=0.35,
            group="FrostWild_Crater_FrostColossus_BarMount", face="NavyDark")
    b.set_group("FrostWild_Crater_FrostColossus_Spawn")
    b.cyl((0, 0, 0.32), 4.8, 0.07, "NavyDark", segs=32)
    b.torus((0, 0, 0.41), 4.4, 0.12, CYAN, cls="neon", segs=40, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.7), margin=1.0)


# ===================================================================================================== decor
@model("FrostWild_SnowPine", CAT, "Snowy pine (Pine Drifts): a dark trunk with four stacked needle tiers, each "
                                  "capped with snow, a snow mound at the foot and two frost berries. About 11 tall.")
def snow_pine(b):
    _lite(b)
    b.sphere((0, 0, 0), (2.0, 1.9, 0.55), "Snow", segs=14, rings=6, cut_below=0.0)
    b.cyl((0, 0, 0), 0.55, 4.0, "TimberDark", r2=0.4, segs=8)
    tiers = ((2.3, 3.2, 3.6), (4.6, 2.6, 3.2), (6.6, 2.0, 2.8), (8.4, 1.35, 2.6))
    for i, (z, r, h) in enumerate(tiers):
        b.cyl((0, 0, z), r, h, ("FrondDark", "Frond")[i % 2], r2=0.12, segs=9, smooth=False,
              rot=(0, 0, i * 17))
        b.cyl((0, 0, z + h * 0.35), r * 0.72, h * 0.6, "Snow", r2=0.1, segs=9, smooth=False, rot=(0, 0, i * 17 + 20))
        for k in range(3):                          # snow lumps on the tier edge
            a = math.radians(k * 120 + i * 40)
            b.sphere((math.cos(a) * r * 0.82, math.sin(a) * r * 0.82, z + 0.15), (0.45, 0.4, 0.2), "Snow", segs=8,
                     rings=4)
    b.cone((0, 0, 10.6), 0.3, 0.8, "Snow", segs=8)
    for k, a in enumerate((210, 330)):
        aa = math.radians(a)
        b.sphere((math.cos(aa) * 1.6, math.sin(aa) * 1.6, 2.2), 0.2, CYAN, cls="neon", segs=8, rings=5)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("FrostWild_IceFloe", CAT, "Ice floes on the frozen shore (Frost Shore): three cracked ice slabs at slight "
                                 "tilts with snow patches and faint cyan cracks, and loose ice chunks. Ground level.")
def ice_floe(b):
    _lite(b)
    slabs = (((0.0, 0.0), 2.6, 0.5, 4, (2, -3)), ((3.3, 1.6), 1.7, 0.42, 7, (-4, 2)), ((-3.1, 1.9), 1.5, 0.38, 9,
                                                                                         (3, 4)))
    for i, ((x, y), r, h, seed, (tx, ty)) in enumerate(slabs):
        b.extrude(_blob(r, 9, seed=seed, wob=0.22), h, ("Ice", "IceBlue", "Ice")[i], loc=(x, y, h / 2 + 0.02),
                  rot=(tx, ty, seed * 23), bevel=0.12)
        b.extrude(_blob(r * 0.55, 8, seed=seed + 1, wob=0.3), 0.12, "Snow", loc=(x + r * 0.2, y - r * 0.15, h + 0.08),
                  rot=(tx, ty, seed * 23))
        _crack(b, (x - r * 0.5, y), seed * 40, r * 1.1, seed=seed, z=h + 0.05, r=0.07, color=CYAN, segs=3,
               branch=False)
    for k in range(5):
        a = math.radians(k * 72 + 20)
        _rock(b, (math.cos(a) * 3.6, math.sin(a) * 3.2 - 0.6, 0.2), (0.35, 0.3, 0.25), ("Ice", "IceBlue")[k % 2],
              seed=80 + k)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.7))


@model("FrostWild_Snowdrift", CAT, "Wind-swept snowdrift with a half-buried frosted boulder, a dead twig and a cyan "
                                   "frost glint. About 2.6 tall.")
def snowdrift(b):
    _lite(b)
    _rock(b, (0.8, 0.4, 0.6), (1.4, 1.2, 1.2), "FrostDark", seed=33)
    b.sphere((0, 0, 0), (3.2, 2.2, 1.2), "Snow", segs=16, rings=7, cut_below=0.0)
    b.sphere((-1.6, -0.6, 0), (1.8, 1.5, 1.0), "FrostLight", segs=12, rings=6, cut_below=0.0)
    b.sphere((1.9, 0.9, 0), (1.5, 1.2, 0.8), "Snow", segs=12, rings=6, cut_below=0.0)
    snowcap(b, (0.8, 0.4, 1.7), 0.9, h=0.35, seed=1, n=2)
    K.rod(b, (-1.2, 0.5, 0.8), (-1.6, 0.9, 2.6), 0.07, "TimberDark", segs=5)
    K.rod(b, (-1.45, 0.75, 2.0), (-0.9, 1.0, 2.5), 0.05, "TimberDark", segs=5)
    b.crystal((0.2, -1.6, 0.4), 0.22, 0.8, CYAN, rot=_tilt(250, 30), sides=5, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("FrostWild_IcicleCluster", CAT, "Ice Caverns floor growth: a cluster of pale ice spikes with glowing cyan "
                                       "cores on a frosted rock base. About 6.5 tall.")
def icicle_cluster(b):
    _lite(b)
    _rock(b, (0, 0, 0.4), (2.2, 2.0, 0.85), "FrostDark", seed=140)
    spires = (((0.0, 0.2, 0.25), 0.95, 6.4, 80, 6), ((-1.3, -0.4, 0.15), 0.72, 4.4, 200, 18),
              ((1.2, -0.6, 0.15), 0.66, 3.6, 330, 22), ((0.35, 1.35, 0.15), 0.52, 2.7, 100, 25),
              ((-0.8, 1.0, 0.15), 0.4, 2.0, 150, 30))
    for i, (p, r, h, d, t) in enumerate(spires):
        M = _tilt(d, t)
        b.crystal(p, r, h, "IceBlue", rot=M, sides=6, tip=0.4, cls="glass", alpha=0.45)
        b.crystal(p, r * 0.42, h * 0.86, CYAN, rot=M, sides=6, tip=0.45, cls="neon")
        b.crystal(p, r * 1.08, h * 0.24, "Ice", rot=M, sides=6, tip=0.05)
    snowcap(b, (-1.0, -1.2, 0.5), 0.6, h=0.2, seed=2, n=1)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("FrostWild_IceArch", CAT, "Ice Caverns arch: a chunky arch of blue ice blocks you can walk under, with snow on "
                                 "top, icicles hanging inside and glowing cyan veins. 13 wide, about 10 tall.")
def ice_arch(b):
    _lite(b)
    R = 5.6
    n = 9
    rnd = random.Random(4)
    for k in range(n):
        t0 = math.pi * k / n
        t1 = math.pi * (k + 1) / n
        tm = (t0 + t1) / 2
        c = Vector((math.cos(tm) * R, 0, math.sin(tm) * R + 0.9))
        w = R * (t1 - t0) * 1.15
        b.box(c, (w, 3.0 + rnd.uniform(-0.3, 0.3), 2.3 + rnd.uniform(-0.2, 0.3)),
              ("IceBlue", "Ice", "IceBlue", "Frost")[k % 4], rot=Matrix.Rotation(-(tm - math.pi / 2), 3, "Y"),
              bevel=0.35)
    for sx in (-1, 1):
        _rock(b, (sx * R, 0, 0.7), (1.8, 1.9, 1.3), "FrostDark", seed=10 + sx)
    for k in range(5):                              # snow along the top
        t = math.pi * (0.2 + 0.15 * k)
        snowcap(b, (math.cos(t) * (R + 0.6), 0.0, math.sin(t) * (R + 0.6) + 1.6), 1.1, h=0.35, seed=k, n=1)
    for k in range(7):                              # icicles under the arch
        t = math.pi * (0.22 + 0.093 * k)
        top = Vector((math.cos(t) * (R - 1.15), rnd.uniform(-0.8, 0.8), math.sin(t) * (R - 1.15) + 0.9))
        icicle(b, top, 0.8 + 0.6 * (k % 3) / 2, 0.2, "Ice")
    for sy in (-1, 1):                              # cyan veins along both faces
        pts = [Vector((math.cos(math.pi * t) * R, sy * 1.55, math.sin(math.pi * t) * R + 0.9))
               for t in (0.12, 0.3, 0.5, 0.7, 0.88)]
        b.tube(pts, [0.07, 0.1, 0.12, 0.1, 0.07], CYAN, sides=4, cls="neon", smooth=False)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.25))


@model("FrostWild_AuroraCrystal", CAT, "Aurora Fields crystal: a tall pale ice crystal with a mint core and two soft "
                                       "aurora ribbons (mint and violet) curling up around it, on a snowy base. About "
                                       "10 tall.")
def aurora_crystal(b):
    _lite(b)
    b.sphere((0, 0, 0), (2.0, 1.8, 0.5), "Snow", segs=14, rings=6, cut_below=0.0)
    _rock(b, (0.9, -0.6, 0.35), (0.7, 0.6, 0.5), "FrostDark", seed=7)
    b.crystal((0, 0, 0.2), 1.0, 7.5, "Crystal", sides=6, tip=0.3, cls="glass", alpha=0.45)
    b.crystal((0, 0, 0.2), 0.42, 6.8, "NeonMint", sides=6, tip=0.35, cls="neon")
    for i, (p, r, h, d, t) in enumerate((((-0.9, 0.5, 0.1), 0.45, 3.2, 150, 20), ((0.8, 0.6, 0.1), 0.38, 2.4, 40, 25))):
        b.crystal(p, r, h, "Ice", rot=_tilt(d, t), sides=5, tip=0.35)
    for k, col in enumerate(("NeonMint", "NeonPurple")):
        pts = []
        for j in range(7):
            t = j / 6
            a = math.radians(k * 180 + t * 320)
            r = 1.6 + 0.6 * math.sin(t * math.pi)
            pts.append((math.cos(a) * r, math.sin(a) * r, 1.4 + t * 8.2))
        ribbon(b, pts, 0.32, col, thick=0.05, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("FrostWild_IcicleSpire", CAT, "Blizzard Peak spire: a tall wind-carved rock column with snow ledges, icicles "
                                     "under the ledges and an ice crown with a cyan tip. About 14 tall.")
def icicle_spire(b):
    _lite(b)
    _rock(b, (0, 0, 0.55), (2.2, 2.0, 1.05), "FrostDark", seed=160)
    _rock(b, (1.6, 0.9, 0.3), (0.7, 0.6, 0.5), "Basalt", seed=161)
    segs = (((0.0, 0.0, 0.5), 1.25, 0.95, 3.6, "Basalt"), ((0.3, 0.05, 4.0), 1.0, 0.75, 3.3, "FrostDark"),
            ((0.1, 0.25, 7.2), 0.8, 0.55, 3.0, "Basalt"))
    for i, (p, r0, r1, h, col) in enumerate(segs):
        b.cyl(p, r0, h, col, r2=r1, segs=6, smooth=False, bevel=0.08, rot=(0, 0, i * 25))
        ledge = Vector(p) + Vector((0, 0, h))
        b.cyl(ledge - Vector((0, 0, 0.1)), r1 * 1.55, 0.3, "Frost", segs=7, smooth=False)
        snowcap(b, ledge + Vector((0, 0, 0.18)), r1 * 1.3, h=0.3, seed=i, n=2)
        for k in range(4):
            a = math.radians(k * 90 + 45 + i * 20)
            icicle(b, ledge + Vector((math.cos(a) * r1 * 1.35, math.sin(a) * r1 * 1.35, -0.15)),
                   0.7 + 0.25 * (k % 2), 0.13, "Ice")
    top = Vector((0.1, 0.25, 10.3))
    b.crystal(top, 0.55, 2.6, "IceBlue", sides=6, tip=0.4)
    for k in range(3):
        a = math.radians(k * 120 + 30)
        b.crystal(top + Vector((math.cos(a) * 0.35, math.sin(a) * 0.35, 0.3)), 0.2, 1.5, "Ice",
                  rot=_tilt(k * 120 + 30, 28), sides=4)
    b.ico(top + Vector((0, 0, 2.75)), 0.35, CYAN, subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("FrostWild_FrozenRock", CAT, "Frosted boulder with a snow cap and blue ice crystals growing out of it. About "
                                    "3.5 tall.")
def frozen_rock(b):
    _lite(b)
    _rock(b, (0, 0, 1.0), (2.2, 1.8, 1.5), "Basalt", seed=150)
    _rock(b, (1.5, -0.9, 0.45), (1.0, 0.9, 0.7), "FrostDark", seed=151)
    _rock(b, (-1.6, 0.6, 0.35), (0.8, 0.7, 0.55), "FrostDark", seed=152)
    snowcap(b, (0.0, 0.1, 2.1), 1.6, h=0.45, seed=3, n=3)
    for i, (x, y, z, r, h, d, t) in enumerate(((0.9, -0.8, 1.2, 0.4, 1.5, 300, 35), (-0.9, -0.6, 1.1, 0.35, 1.2, 230, 40),
                                               (1.6, -1.1, 0.8, 0.3, 1.0, 320, 30))):
        M = _tilt(d, t)
        b.crystal((x, y, z), r, h, "IceBlue", rot=M, sides=6)
        b.crystal((x, y, z), r * 0.45, h * 1.1, CYAN, rot=M, sides=6, tip=0.45, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("FrostWild_Ridge", CAT, "Area border ridge (and coast wall): a 26-long, 13-high wall of frosted rock with snow "
                               "on every peak and ice crystals between them. Nobody climbs over it. Built along X.")
def ridge(b):
    _lite(b)
    rnd = random.Random(9)
    for i, x in enumerate((-8.0, 0.0, 8.0)):
        b.ico((x, 0, 2.2), (7.5, 4.8, 4.6), ("FrostDark", "Basalt", "FrostDark")[i], rot=(0, 0, rnd.uniform(-10, 10)),
              subdiv=1)
    peaks = []
    for i in range(7):
        x = -11.0 + i * 3.7 + rnd.uniform(-0.5, 0.5)
        h = 9.5 + rnd.uniform(0, 3.5)
        w = rnd.uniform(4.6, 6.0)
        b.ico((x, rnd.uniform(-0.8, 0.8), h * 0.42), (w * 0.55, 4.2, h * 0.62), ("Basalt", "FrostDark")[i % 2],
              rot=(rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(0, 360)), subdiv=1)
        peaks.append((x, h))
    for i, (x, h) in enumerate(peaks):
        snowcap(b, (x, 0.0, h * 0.95), 1.9, h=0.6, seed=i, n=2)
    for i in range(4):
        x = -9.0 + i * 6.0 + rnd.uniform(-1, 1)
        b.crystal((x, -2.4, 3.5), 1.0, rnd.uniform(4.0, 6.0), "IceBlue", rot=_tilt(270, 15), sides=5, tip=0.45)
    for i in range(4):
        snowcap(b, (-9 + i * 6.0, -3.2, 0.5), 1.6, h=0.5, seed=i + 9, n=2)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.3))
