"""v0.6: Abyss Wild (Feral Wild III). The same pie-shaped island again, now a dry sea floor you walk on with an
underwater look: Kelp Forest, Coral Maze, Sunken Wrecks, Glow Trench, Abyss Rift, and The Maw in the middle.

Style: the Feral Wilds kit in blue-grey sea rock, pale sand, kelp greens, coral pinks and wreck timber. NeonCyan is
the island's accent, NeonMint for living glow (anemones, lamps), NeonBlue for the Abyss Rift. Signs are blank boards
in their own group for a SurfaceGui. Front -Y (Roblox -Z), pivot bottom-centre, studs."""
import math
import random

from mathutils import Vector, Matrix

from .core import model, align, catmull
from . import w2kit as K
from .v06kit import _rock, _horn, _crack, _blob, _sector, _in_gap, _tilt, _shard, _vein, ribbon

CAT = "AbyssWild"
CYAN = "NeonCyan"
MINT = "NeonMint"
RIFT = "NeonBlue"


def _lite(b):
    b.max_bseg = 1


# ------------------------------------------------------------------------------------------------- sea helpers
def _scallop(b, loc, r, color="Peach", rib="CoralDark", depth=0.35, n=7):
    """Fan-shaped scallop shell standing up, face towards -Y, hinge at loc."""
    x, y, z = loc
    poly = [(0.0, 0.0)]
    for i in range(n * 2 + 1):
        a = math.radians(12 + 156 * i / (n * 2))
        rr = r * (1.0 if i % 2 == 0 else 0.93)
        poly.append((math.cos(a) * rr, math.sin(a) * rr))
    b.extrude(poly, depth, color, loc=(x, y, z), rot=(90, 0, 0), bevel=0.08)
    for i in range(n):
        a = math.radians(12 + 156 * (i + 0.5) / n)
        p1 = Vector((x + math.cos(a) * r * 0.92, y - depth / 2 - 0.04, z + math.sin(a) * r * 0.92))
        K.beam(b, (x, y - depth / 2 - 0.04, z + 0.15), p1, 0.16, rib, d=0.14, bevel=0.04)
    b.box((x, y, z + 0.1), (r * 0.55, depth * 1.1, 0.42), rib, bevel=0.1)


def _clam(b, c, r, shell="Lilac", lining="LilacLight", open_deg=60, segs=14):
    """An open clam: a thick bowl and a domed lid hinged at the back (+Y). Returns the bowl centre top."""
    c = Vector(c)
    prof = [(0.0, 0.0), (r * 0.7, 0.04), (r, r * 0.34), (r * 0.92, r * 0.42), (r * 0.66, r * 0.22), (0.0, r * 0.18)]
    b.lathe(prof, shell, loc=c, scale=(1, 0.85, 1), segs=segs, smooth=False)
    b.cyl(c + Vector((0, 0, r * 0.17)), r * 0.62, 0.06, lining, segs=segs, rot=None)
    hinge = c + Vector((0, r * 0.8, r * 0.38))
    M = Matrix.Rotation(math.radians(-open_deg), 3, "X")
    lid = [(0.0, 0.0), (r * 0.98, 0.0), (r * 0.9, r * 0.22), (r * 0.6, r * 0.38), (0.0, r * 0.44)]
    b.lathe(lid, shell, loc=hinge + M @ Vector((0, -r * 0.8, 0)), rot=M, scale=(1, 0.85, 1), segs=segs, smooth=False)
    return c + Vector((0, 0, r * 0.2))


def _barnacles(b, rnd, centre, rad, z, n, color="OffWhite"):
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0.12, 0.22)
        p = (centre[0] + math.cos(a) * rad * rnd.uniform(0.6, 1.0),
             centre[1] + math.sin(a) * rad * rnd.uniform(0.6, 1.0), z + rnd.uniform(-0.3, 0.3))
        b.cyl(p, rr, rr * 1.1, color, r2=rr * 0.45, segs=6, smooth=False)


def _coral_branch(b, base, rnd, h, color, tip, depth=2, spread=28, r=0.22, sides=5):
    """Branching coral: a tube that splits a couple of times; tips get a little ball."""
    base = Vector(base)
    stack = [(base, Vector((0, 0, 1)), h, r, depth)]
    while stack:
        p, d, ln, rr, dp = stack.pop()
        end = p + d * ln
        mid = (p + end) / 2 + Vector((rnd.uniform(-0.15, 0.15), rnd.uniform(-0.15, 0.15), 0))
        b.tube([p, mid, end], [rr, rr * 0.85, rr * 0.7], color, sides=sides, smooth=False)
        if dp > 0:
            for k in range(2):
                ang = rnd.uniform(0, 2 * math.pi)
                nd = (d + Vector((math.cos(ang), math.sin(ang), 0)) * math.tan(math.radians(spread +
                                                                                          rnd.uniform(-8, 8)))).normalized()
                stack.append((end, nd, ln * 0.68, rr * 0.75, dp - 1))
        else:
            b.sphere(end, rr * 1.25, tip, segs=6, rings=4)


def _kelp(b, base, h, color, rnd, w=0.42, sway=1.2, bladders="Moss"):
    pts = []
    ph = rnd.uniform(0, 6.28)
    for j in range(7):
        t = j / 6
        pts.append((base[0] + math.sin(ph + t * 3.2) * sway * t, base[1] + math.cos(ph + t * 2.1) * sway * 0.5 * t,
                    base[2] + t * h))
    path = ribbon(b, pts, w, color, thick=0.1, cls="paint", n=2)
    if bladders:
        for j in (len(path) // 3, 2 * len(path) // 3):
            b.sphere(path[j] + Vector((0.25, 0, 0)), 0.22, bladders, segs=6, rings=4)
    return path


def _anemone(b, base, r, n, stalk="Nudi", tipc=MINT, rnd=None, h=1.1):
    base = Vector(base)
    b.cyl(base, r, h * 0.55, stalk, r2=r * 1.15, segs=8)
    top = base + Vector((0, 0, h * 0.55))
    for k in range(n):
        a = 2 * math.pi * k / n + (rnd.uniform(-0.2, 0.2) if rnd else 0)
        out = Vector((math.cos(a), math.sin(a), 0))
        p0 = top + out * r * 0.7
        p1 = p0 + out * 0.35 + Vector((0, 0, h * 0.45))
        p2 = p1 + out * 0.3 + Vector((0, 0, h * 0.25))
        b.tube([p0, p1, p2], [0.1, 0.08, 0.05], stalk, sides=4, smooth=False)
        b.sphere(p2, 0.1, tipc, cls="neon", segs=6, rings=4)


# ===================================================================================================== features
@model("Abyss_AreaGate", CAT, "Level gate in a ridge gap: two pylons of stacked sea rock crusted with barnacles and "
                              "topped with coral, two old ship masts with brass bands, a broken-mast lintel with kelp "
                              "hanging off it, a scallop-shell crest with a glowing pearl, a blank sign board (the code "
                              "writes the level) and a water curtain the code hides for players who may pass. 18 x 5, "
                              "about 13 tall.")
def area_gate(b):
    _lite(b)
    rnd = random.Random(31)
    PX = 7.0
    for i, sx in enumerate((-1, 1)):
        x = sx * PX
        z = 0.0
        for k, (s, col) in enumerate(((1.9, "SharkDark"), (1.7, "Shark"), (1.5, "SharkDark"), (1.25, "Shark"))):
            h = s * 0.85
            _rock(b, (x + rnd.uniform(-0.2, 0.2), rnd.uniform(-0.15, 0.15), z + h * 0.62), (s, s * 0.95, h), col,
                  seed=40 + k + i * 7, floor=z)
            z += h * 1.15
        _barnacles(b, rnd, (x, 0), 1.6, 2.4, 6)
        _coral_branch(b, (x, 0.1, z - 0.2), rnd, 1.4, ("Coral", "Rose")[i], ("Peach", "RoseLight")[i], depth=2)
        b.sphere((x - sx * 0.8, -0.4, z - 0.35), (0.75, 0.7, 0.5), "Peach", segs=10, rings=6)
        px = x - sx * 1.8                         # an old mast
        b.cyl((px, 0, 0), 0.46, 11.0, "TimberDark", segs=9, bevel=0.1)
        for zz in (2.0, 6.0):
            b.cyl((px, 0, zz), 0.55, 0.32, "Verdigris", segs=9)
        ly = -1.9                                  # angler-style lamp on a curled stalk (own group: code lights it)
        _horn(b, [(x - sx * 0.2, -0.6, z - 0.6), (x, -1.4, z + 0.6), (x, ly, z + 0.2), (x, ly, z - 0.4)],
              0.16, 0.08, "Nudi", sides=6)
        b.set_group("Abyss_AreaGate_Lamp%d" % (i + 1))
        b.sphere((x, ly, z - 0.75), 0.42, CYAN, cls="neon", segs=10, rings=7)
        b.set_group(b.name)
    # lintel: a broken mast laid across with a cross-spar, rope wraps and kelp hanging off it
    b.cyl((-8.8, 0, 10.2), 0.85, 17.6, "Timber", rot=(0, 90, 0), segs=10, bevel=0.2)
    b.cyl((-7.4, 0.3, 11.25), 0.48, 14.8, "TimberDark", rot=(0, 90, 0), segs=8, bevel=0.15)
    for x in (-6.9, -5.4, 5.4, 6.9):
        b.torus((x, 0.05, 10.2), 0.95, 0.14, "ShoreDark", rot=(0, 90, 0), segs=10, rsegs=4)
    for x, h in ((-5.9, 3.2), (-4.6, 2.2), (4.4, 2.6), (6.1, 3.6)):
        pts = [(x, -0.75, 9.6), (x + 0.3, -0.85, 9.6 - h * 0.35), (x - 0.25, -0.8, 9.6 - h * 0.7),
               (x + 0.1, -0.85, 9.6 - h)]
        ribbon(b, pts, 0.3, ("Frond", "FrondDark")[int(abs(x)) % 2], thick=0.08, cls="paint", n=2)
    _barnacles(b, rnd, (0, 0), 7.0, 10.9, 8)
    # scallop crest with a glowing pearl
    _scallop(b, (0, -0.3, 10.7), 2.5, "Peach", "CoralDark", depth=0.4)
    b.sphere((0, -0.85, 11.3), 0.48, "NeonWhite", cls="neon", segs=12, rings=8)
    # the sign
    for x in (-2.0, 2.0):
        K.rod(b, (x, -0.42, 8.84), (x, -0.2, 9.4), 0.08, "Verdigris", segs=6)
    K.board(b, (0, -0.42, 7.9), 5.2, 1.9, trim="TimberDark", depth=0.35, group="Abyss_AreaGate_Sign", face="NavyDark")
    # barrier curtain (own group: hidden for players who may pass)
    b.set_group("Abyss_AreaGate_Barrier")
    b.box((0, 0, 3.45), (9.4, 0.16, 6.5), "Water", cls="glass", alpha=0.3, bevel=0.04)
    b.box((0, 0, 0.12), (9.4, 0.34, 0.14), CYAN, cls="neon", bevel=0.04)
    for x in (-3.2, 0.0, 3.2):
        b.box((x, 0, 3.45), (0.08, 0.2, 6.4), CYAN, cls="neon", bevel=0.02)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.28))


@model("Abyss_ArrivalSign", CAT, "Arrival map board: a big blank board (the code draws the five areas, names and "
                                 "levels) in a frame of sunken ship timber with brass corners, a scallop shell and "
                                 "coral on top and kelp at the sides. 10 x 3.")
def arrival_sign(b):
    _lite(b)
    rnd = random.Random(5)
    for i, sx in enumerate((-1, 1)):
        x = sx * 4.4
        _rock(b, (x, 0.0, 0.4), (0.75, 0.7, 0.62), "SharkDark", seed=60 + i)
        b.cyl((x, 0, 0), 0.4, 7.2, "TimberDark", segs=9, bevel=0.1)
        b.cyl((x, 0, 6.2), 0.5, 0.3, "Verdigris", segs=9)
        _kelp(b, (x + sx * 0.9, 0.3, 0.0), 6.5, "Frond", rnd, w=0.35, sway=0.6)
    K.board(b, (0, -0.05, 4.2), 8.3, 4.6, trim="TimberDark", depth=0.45, group="Abyss_ArrivalSign_Board",
            face="Shore")
    for sx in (-1, 1):
        for sz in (1.95, 6.45):
            b.box((sx * 4.05, -0.35, sz), (0.6, 0.2, 0.6), "Brass", bevel=0.08)
    b.box((0, -0.05, 1.75), (8.6, 0.6, 0.35), "Timber", bevel=0.1)
    b.box((0, 0, 6.85), (9.4, 0.9, 0.4), "Timber", bevel=0.12)
    _scallop(b, (0, 0.05, 7.0), 1.9, "Peach", "CoralDark", depth=0.36)
    _coral_branch(b, (-3.0, 0.1, 7.0), rnd, 0.9, "Rose", "RoseLight", depth=1)
    _coral_branch(b, (3.2, 0.1, 7.0), rnd, 0.8, "Coral", "Peach", depth=1)
    b.sphere((2.2, -0.1, 7.05), (0.5, 0.45, 0.35), "Plum", segs=8, rings=5)
    K.glow_strip(b, (-4.0, -0.5, 6.62), (4.0, -0.5, 6.62), 0.12, CYAN)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.22))


EGG_STAND_ABYSS = dict(plinth="SharkDark", top="Shore", step="Shark", rocks=("SharkDark", "Shark"), strip=CYAN,
                       clams=("Lilac", "Plum", "Lilac"), clam_in="LilacLight", egg="Starwhale",
                       coral=("Coral", "Peach"), post="CoralDark", arch=("Frond", "FrondDark"), bud="Moss",
                       stem="Nudi", lamp=CYAN)
EGG_STAND_TRENCH = dict(plinth="NightDark", top="Navy", step="Night", rocks=("NavyDark", "Night"), strip="NeonPurple",
                        clams=("Royal", "VoidPurple", "Royal"), clam_in="RoyalLight", egg="LilacLight",
                        coral=("Purple", "Violet"), post="PurpleDark", arch=("VoidPurple", "PlumDark"),
                        bud="Violet", stem="Plum", lamp="NeonBlue")


def _egg_stand(b, P):
    _lite(b)
    rnd = random.Random(8)
    b.box((0, 0, 0.45), (9.4, 7.2, 0.9), P["plinth"], bevel=0.35)
    b.box((0, 0.1, 1.08), (8.6, 6.3, 0.46), P["top"], bevel=0.2)
    top = 1.3
    b.box((0, -3.55, 0.22), (5.0, 0.9, 0.44), P["step"], bevel=0.15)
    for i, (x, y) in enumerate(((-3.9, -2.9), (3.95, -2.85), (-3.85, 2.95), (3.9, 2.9))):
        _rock(b, (x, y, 0.55), (0.9, 0.85, 0.8), P["rocks"][i % 2], seed=70 + i)
    _barnacles(b, rnd, (0, 0), 4.2, 0.8, 8)
    K.glow_strip(b, (-4.0, -3.08, 1.22), (4.0, -3.08, 1.22), 0.12, P["strip"])
    for i, x in enumerate((-2.9, 0.0, 2.9)):
        lift = 0.7 if i == 1 else 0.0
        if lift:
            b.cyl((x, 0.2, top - 0.02), 1.45, lift + 0.02, P["plinth"], segs=8, bevel=0.15)
        c = _clam(b, (x, 0.2, top + lift), 1.3, P["clams"][i], P["clam_in"], open_deg=68, segs=12)
        b.set_group("%s_Egg%d" % (b.name, i + 1))
        b.sphere((x, 0.15, c.z + 1.05), (0.88, 0.88, 1.15), P["egg"], segs=14, rings=10)
        b.set_group(b.name)
    for x in (-3.6, 3.6):
        _coral_branch(b, (x, 2.75, top - 0.05), rnd, 2.2, P["coral"][0], P["coral"][1], depth=1, r=0.28)
        b.cyl((x, 2.75, top - 0.05), 0.3, 5.0, P["post"], segs=7)
    K.board(b, (0, 2.75, 5.7), 7.0, 1.8, trim="TimberDark", depth=0.35, group=b.name + "_Sign", face="NavyDark")
    for i, sx in enumerate((-1, 1)):
        x = sx * 4.45
        for sy in (-1, 1):
            b.tube([Vector((x, sy * 2.75, 1.0)), Vector((x + sx * 0.15, sy * 3.0, 4.0)),
                    Vector((x + sx * 0.05, sy * 1.9, 6.6)), Vector((x, sy * 0.3, 7.45))], [0.34, 0.3, 0.26, 0.2],
                   P["arch"][sy > 0], sides=6, smooth=False)
        b.sphere((x, 0, 7.5), 0.42, P["bud"], segs=8, rings=5)
        K.rod(b, (x, 0, 7.2), (x, 0, 6.65), 0.06, P["stem"], segs=5)
        b.set_group("%s_Lamp%d" % (b.name, i + 1))
        b.sphere((x, 0, 6.3), 0.42, P["lamp"], cls="neon", segs=10, rings=7)
        b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Abyss_EggStand", CAT, "Abyss Egg stand (Coral Maze): a sea-rock plinth with a sand top, three open giant "
                              "clams as egg cradles, a blank sign on two coral posts and two kelp arches with lamps "
                              "the code recolours. 10 x 8.")
def egg_stand(b):
    _egg_stand(b, EGG_STAND_ABYSS)


@model("Abyss_TrenchEggStand", CAT, "Trench Egg stand (Glow Trench): the Abyss Egg stand in deep-trench colours: a "
                                    "midnight-blue rock plinth, royal-blue and violet clams, purple coral posts and "
                                    "arches, blue lamps and a violet glow strip. Same parts and groups. 10 x 8.")
def trench_egg_stand(b):
    _egg_stand(b, EGG_STAND_TRENCH)


def _reef_ring(b, rnd, r0, gaps, step, seed0, tall=(1.6, 3.0)):
    ang, k = 0.0, 0
    while ang < 360:
        if not _in_gap(ang, gaps):
            a = math.radians(ang)
            r = r0 + rnd.uniform(-0.3, 0.3)
            p = Vector((math.cos(a) * r, math.sin(a) * r, 0.0))
            kind = k % 3
            if kind == 0:
                s = rnd.uniform(1.2, 1.7)
                _rock(b, (p.x, p.y, 0.45), (s * 1.1, s, s * 0.8), ("SharkDark", "Shark")[k % 2], seed=seed0 + k)
            elif kind == 1:
                s = rnd.uniform(1.0, 1.4)
                b.sphere(p, (s, s * 0.95, s * 0.75), ("Peach", "Plum", "Coral")[k % 3], segs=10, rings=6,
                         cut_below=0.0)
            else:
                _coral_branch(b, p, rnd, rnd.uniform(*tall) * 0.5, ("Rose", "Coral", "HotPink")[k % 3],
                              ("RoseLight", "Peach", "Pink")[k % 3], depth=1, r=0.26)
            k += 1
        ang += step


@model("Abyss_Arena_Den", CAT, "Area-boss arena (Old Clamjaw in Kelp Forest, The Gloom Angler in Sunken Wrecks): a "
                               "pale sand floor, a ring of coral heads, branch coral and sea rocks with three wide "
                               "openings, glowing anemone posts at each opening, loose shells and a spawn disc. "
                               "Circle 19.")
def arena_den(b):
    _lite(b)
    b.cyl((0, 0, 0), 15.2, 0.2, "Shore", segs=48)
    b.lathe([(14.6, 0.0), (18.6, 0.0), (17.5, 0.55), (16.5, 0.85), (15.5, 0.35), (14.6, 0.15)], "ShoreDark", segs=48,
            cap_bottom=False, cap_top=False)
    gaps = ((270, 19), (30, 19), (150, 19))
    rnd = random.Random(15)
    _reef_ring(b, rnd, 16.7, gaps, 7.0, 120, tall=(2.4, 3.6))
    ang = 6.0
    while ang < 360:                               # kelp behind the ring
        if not _in_gap(ang, gaps):
            a = math.radians(ang)
            _kelp(b, (math.cos(a) * 18.6, math.sin(a) * 18.6, 0.0), rnd.uniform(4.5, 7.0),
                  ("Frond", "FrondDark", "Moss")[int(ang) % 3], rnd, w=0.45, sway=0.8, bladders=None)
        ang += 24.0
    for c, hw in gaps:
        for s2 in (-1, 1):
            a = math.radians(c + s2 * (hw - 2.5))
            p = Vector((math.cos(a) * 16.4, math.sin(a) * 16.4, 0))
            _anemone(b, p, 0.45, 7, rnd=rnd, h=2.4)
    for i in range(6):
        a = math.radians(i * 60 + 25)
        r = 6.0 + (i % 3) * 2.5
        p = (math.cos(a) * r, math.sin(a) * r, 0.2)
        _scallop(b, p, 0.45, ("Peach", "LilacLight", "Cream")[i % 3], "CoralDark", depth=0.12, n=4)
    b.set_group("Abyss_Arena_Den_Spawn")
    b.cyl((0, 0, 0.19), 2.6, 0.07, "SharkDark", segs=24)
    b.torus((0, 0, 0.27), 2.3, 0.08, CYAN, cls="neon", segs=32, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.75), margin=1.0)


@model("Abyss_Arena_AbyssSovereign", CAT, "Final-boss arena in the Abyss Rift: a black rock floor with glowing blue "
                                          "rune cracks, a ring of broken sunken-temple columns and dark rocks with "
                                          "three openings, and a ruined temple gate at the back with a big shell "
                                          "crest, where The Abyss Sovereign rises. Circle 24.")
def arena_sovereign(b):
    _lite(b)
    R = 20.0
    b.cyl((0, 0, 0), R, 0.2, "BasaltDark", segs=56)
    b.lathe([(R - 0.6, 0.0), (R + 4.2, 0.0), (R + 3.0, 0.55), (R + 2.0, 0.9), (R + 0.8, 0.35), (R - 0.6, 0.15)],
            "SharkDark", segs=56, cap_bottom=False, cap_top=False)
    b.cyl((0, 0, 0.19), 9.0, 0.05, "Obsidian", segs=40)
    b.torus((0, 0, 0.24), 9.0, 0.12, RIFT, cls="neon", segs=48, rsegs=4)
    for i in range(8):
        a = i * 45 + 22
        aa = math.radians(a)
        _crack(b, (math.cos(aa) * 9.2, math.sin(aa) * 9.2), a, 8.5 + (i % 3) * 1.2, seed=260 + i, z=0.22, color=RIFT)
    for k in range(6):                              # rune marks inside the ring
        a = math.radians(k * 60)
        p = Vector((math.cos(a) * 6.0, math.sin(a) * 6.0, 0.24))
        b.extrude([(0, 0.5), (0.35, 0), (0, -0.5), (-0.35, 0)], 0.05, RIFT, loc=p, rot=(0, 0, k * 60), cls="neon")
    gaps = ((270, 17), (30, 15), (150, 15))
    rnd = random.Random(19)
    ang, k = 0.0, 0
    while ang < 360:
        if not _in_gap(ang, gaps):
            a = math.radians(ang)
            p = Vector((math.cos(a) * (R + 1.8), math.sin(a) * (R + 1.8), 0))
            if k % 2 == 0:                          # broken column
                h = rnd.uniform(3.0, 7.5)
                b.cyl(p, 1.15, 0.6, "SlabDark", segs=8, bevel=0.1)
                b.cyl(p + Vector((0, 0, 0.6)), 0.85, h, ("Slab", "SlabDark")[k % 4 // 2], segs=8, bevel=0.08)
                b.cyl(p + Vector((0, 0, 0.6 + h)), 1.0, 0.35, "SlabDark", segs=8, bevel=0.08,
                      rot=(rnd.uniform(-12, 12), rnd.uniform(-12, 12), 0))
                b.sphere(p + Vector((0.5, -0.4, 0.6 + h * 0.4)), (0.45, 0.4, 0.8), "Verdigris", segs=6, rings=4)
            else:
                s = rnd.uniform(1.3, 1.8)
                _rock(b, (p.x, p.y, 0.45), (s * 1.1, s, s * 0.9), ("Obsidian", "BasaltDark")[k % 4 // 2],
                      seed=330 + k)
                if k % 4 == 1:
                    _crack(b, (p.x, p.y), ang + 180, 1.5, seed=k, z=s * 0.5, r=0.09, color=RIFT, segs=2,
                           branch=False)
            k += 1
        ang += 8.0
    # ruined temple gate at the back (north = +Y)
    gy = R + 3.5
    for sx in (-1, 1):
        x = sx * 6.0
        b.box((x, gy, 0.5), (3.0, 3.0, 1.0), "SlabDark", bevel=0.2)
        b.cyl((x, gy, 1.0), 1.1, 10.0, "Slab", segs=10, bevel=0.1)
        for zz in (3.5, 7.0):
            b.torus((x, gy, zz), 1.15, 0.15, "SlabDark", segs=10, rsegs=4)
        b.box((x, gy, 11.3), (2.8, 2.8, 0.8), "SlabDark", bevel=0.15)
        _horn(b, [(x - sx * 0.6, gy - 1.0, 0.8), (x - sx * 1.6, gy - 1.6, 4.0), (x - sx * 0.8, gy - 1.3, 7.0),
                  (x - sx * 1.4, gy - 1.6, 9.5)], 0.32, 0.06, "Frond", sides=5)
    b.box((0, gy, 12.2), (15.0, 2.4, 1.2), "Slab", rot=(0, 4, 0), bevel=0.2)
    _scallop(b, (0, gy - 0.4, 12.8), 3.4, "SlabLight", "SlabDark", depth=0.5, n=8)
    b.sphere((0, gy - 1.1, 13.9), 0.7, RIFT, cls="neon", segs=12, rings=8)
    b.set_group("Abyss_Arena_AbyssSovereign_Spawn")
    b.cyl((0, 0, 0.24), 3.2, 0.07, "NavyDark", segs=28)
    b.torus((0, 0, 0.32), 2.9, 0.1, RIFT, cls="neon", segs=36, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.7), margin=1.0)


@model("Abyss_Crater_TheMaw", CAT, "Server-boss crater in the island centre (Deep Leviathan): a round sea-floor "
                                   "with glowing cracks, a low stepped rock rim with four openings lined with huge "
                                   "pale fang rocks (the Maw), four tube-worm pylons with glowing plumes at the "
                                   "diagonals, and a fang arch over the north opening carrying a blank board for the "
                                   "health bar. Circle 40.")
def crater_maw(b):
    _lite(b)
    b.cyl((0, 0, 0), 33.4, 0.3, "ShoreDark", segs=64)
    b.cyl((0, 0, 0.28), 20.2, 0.05, "SharkDark", segs=56)
    secs = ((9.5, 80.5), (99.5, 170.5), (189.5, 257.0), (283.0, 350.5))
    for a0, a1 in secs:
        _sector(b, 33.2, 39.9, a0, a1, 0.0, 1.0, "SharkDark", bevel=0.25)
        _sector(b, 35.0, 38.6, a0 + 0.6, a1 - 0.6, 0.0, 2.0, "Shark", bevel=0.3)
    for i in range(8):
        a = i * 45 + 22.5 + (7 if i % 2 else -5)
        aa = math.radians(a)
        _crack(b, (math.cos(aa) * 6.0, math.sin(aa) * 6.0), a, 13.0 + (i % 3) * 3.0, seed=420 + i, z=0.34, r=0.16,
               color=CYAN)
    gaps = ((270, 13.0), (0, 9.5), (90, 9.5), (180, 9.5))
    rnd = random.Random(23)
    for a0, a1 in secs:                              # fangs along the rim, leaning in
        n = 4
        for j in range(n):
            a = a0 + (a1 - a0) * (j + 0.5) / n + rnd.uniform(-3, 3)
            aa = math.radians(a)
            d = Vector((math.cos(aa), math.sin(aa), 0))
            base = d * 34.6 + Vector((0, 0, 1.0))
            h = rnd.uniform(8.0, 12.5)
            _horn(b, [base, base - d * 1.2 + Vector((0, 0, h * 0.5)), base - d * 3.6 + Vector((0, 0, h))],
                  rnd.uniform(1.6, 2.1), 0.15, ("Bone", "BoneDark")[j % 2], sides=7)
    for i in range(7):
        a = i * 51 + 14 + rnd.uniform(-8, 8)
        if _in_gap(a, gaps):
            a += 14
        aa = math.radians(a)
        r = rnd.uniform(24.0, 29.5)
        s = rnd.uniform(1.0, 1.6)
        p = (math.cos(aa) * r, math.sin(aa) * r)
        if i % 2:
            _rock(b, (p[0], p[1], 0.5), (s * 1.15, s, s * 0.7), "Shark", seed=520 + i)
        else:
            b.sphere((p[0], p[1], 0.3), (s * 1.1, s, s * 0.8), ("Peach", "Plum")[i % 4 // 2], segs=10, rings=6,
                     cut_below=0.3)
    PH = 15.0
    for i, a in enumerate((45, 135, 225, 315)):     # tube-worm pylons
        aa = math.radians(a)
        d = Vector((math.cos(aa), math.sin(aa), 0))
        t = Vector((-d.y, d.x, 0))
        base = d * 36.6 + Vector((0, 0, 2.0))
        _rock(b, base + Vector((0, 0, 0.8)), (2.8, 2.6, 1.9), "SharkDark", seed=620 + i, floor=2.0)
        for k, (off, h, rr) in enumerate(((Vector((0, 0, 0)), PH, 0.85), (t * 1.4 + d * 0.3, PH * 0.72, 0.6),
                                          (-t * 1.3 + d * 0.4, PH * 0.6, 0.55), (-d * 1.2, PH * 0.45, 0.5))):
            p = base + off + Vector((0, 0, 0.6))
            b.cyl(p, rr, h, ("OffWhite", "Cream")[k % 2], r2=rr * 0.85, segs=8, bevel=0.1)
            for zz in (0.3, 0.6):
                b.torus(p + Vector((0, 0, h * zz)), rr * 0.95, 0.1, "BoneDark", segs=8, rsegs=3)
            tip = p + Vector((0, 0, h))
            b.cyl(tip, rr * 0.7, 0.9, ("NeonPink", MINT)[k % 2], r2=rr * 1.6, segs=8, cls="neon")
    ends = []
    for a in (80.5, 99.5):
        aa = math.radians(a)
        ends.append(Vector((math.cos(aa) * 36.8, math.sin(aa) * 36.8, 2.0)))
    for p in ends:
        sx = 1 if p.x > 0 else -1
        _rock(b, p + Vector((0, 0, 0.5)), (1.4, 1.3, 1.1), "SharkDark", seed=700 + (sx > 0), floor=2.0)
        _horn(b, [p + Vector((0, 0, 0.4)), p + Vector((sx * 0.6, 0, 5.0)), p + Vector((-sx * 1.2, 0, 10.2)),
                  Vector((sx * 0.4, p.y, 13.6))], 0.7, 0.2, "Bone", sides=8)
    for x in (-3.0, 3.0):
        K.rod(b, (x, ends[0].y - 0.2, 11.5), (x * 0.6, ends[0].y, 13.0), 0.09, "Verdigris", segs=6)
    K.board(b, (0, ends[0].y - 0.3, 10.7), 9.0, 1.6, trim="SharkDark", depth=0.35,
            group="Abyss_Crater_TheMaw_BarMount", face="NavyDark")
    b.set_group("Abyss_Crater_TheMaw_Spawn")
    b.cyl((0, 0, 0.32), 4.8, 0.07, "NavyDark", segs=32)
    b.torus((0, 0, 0.41), 4.4, 0.12, CYAN, cls="neon", segs=40, rsegs=4)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.7), margin=1.0)


# ===================================================================================================== decor
@model("Abyss_KelpStalk", CAT, "Kelp Forest clump: four tall swaying kelp ribbons with float bulbs on a rocky "
                               "holdfast. About 12 tall. (Sway it with a slow client-side tween; off in Reduced Motion.)")
def kelp_stalk(b):
    _lite(b)
    rnd = random.Random(3)
    _rock(b, (0, 0, 0.35), (1.3, 1.2, 0.65), "SharkDark", seed=80)
    for k, (dx, dy, h, col) in enumerate(((0.0, 0.0, 12.0, "Frond"), (0.7, 0.4, 9.5, "FrondDark"),
                                         (-0.6, 0.5, 10.5, "Moss"), (0.3, -0.6, 7.5, "Frond"))):
        _kelp(b, (dx, dy, 0.4), h, col, rnd, w=0.75, sway=1.6, bladders="MossLight")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.2))


@model("Abyss_CoralBush", CAT, "Coral Maze bush: three branching coral trees in coral, rose and pink on a rock, with "
                               "a little brain coral at the foot. About 5 tall.")
def coral_bush(b):
    _lite(b)
    rnd = random.Random(12)
    _rock(b, (0, 0, 0.4), (1.7, 1.5, 0.75), "Shark", seed=90)
    for k, (p, h, col, tip) in enumerate((((0, 0, 0.7), 2.0, "Coral", "Peach"), ((1.1, 0.5, 0.5), 1.5, "Rose",
                                                                                  "RoseLight"),
                                          ((-1.0, 0.4, 0.5), 1.4, "HotPink", "Pink"))):
        _coral_branch(b, p, rnd, h, col, tip, depth=2, r=0.3)
    b.sphere((0.6, -1.2, 0.0), (0.7, 0.65, 0.5), "Plum", segs=10, rings=6, cut_below=0.0)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Abyss_CoralFan", CAT, "Coral Maze sea fan: a big flat lattice fan in rose and pink standing on a rock. "
                              "About 6 tall, 5 wide, thin.")
def coral_fan(b):
    _lite(b)
    _rock(b, (0, 0, 0.35), (1.2, 0.9, 0.6), "SharkDark", seed=95)
    base = Vector((0, 0, 0.6))
    R = 4.8
    n = 9
    tips = []
    for k in range(n):
        a = math.radians(30 + 120 * k / (n - 1))
        p1 = base + Vector((math.cos(a) * R * 0.55, 0, math.sin(a) * R * 0.55))
        p2 = base + Vector((math.cos(a) * R * (0.95 + 0.06 * (k % 2)), 0, math.sin(a) * R * (0.95 + 0.06 * (k % 2))))
        b.tube([base, p1, p2], [0.2, 0.14, 0.09], ("Rose", "RoseDark")[k % 2], sides=4, smooth=False)
        tips.append((p1, p2))
    for j, f in enumerate((0.4, 0.7, 0.95)):        # cross arcs make the lattice
        pts = []
        for k in range(n):
            a = math.radians(30 + 120 * k / (n - 1))
            pts.append(base + Vector((math.cos(a) * R * f, 0, math.sin(a) * R * f)))
        b.tube(catmull(pts, 2), 0.07, ("RoseLight", "Rose", "RoseLight")[j], sides=4, smooth=False, caps=True)
    for k in range(0, n, 2):
        b.sphere(tips[k][1], 0.16, "Pink", segs=6, rings=4)
    b.meta["render"] = dict(view=(0.35, -1.0, 0.2))


@model("Abyss_BrainCoral", CAT, "Coral Maze brain coral: a big round coral boulder with winding grooves, a smaller "
                                "one beside it. About 3 tall.")
def brain_coral(b):
    _lite(b)
    rnd = random.Random(7)
    for (c, r, col, groove) in (((0, 0, 0), 1.9, "Peach", "CoralDark"), ((2.3, 0.8, 0), 1.0, "Plum", "Nudi")):
        c = Vector(c)
        b.sphere(c, (r, r * 0.95, r * 0.8), col, segs=14, rings=8, cut_below=0.0)
        for k in range(5):                          # meandering grooves over the top
            ph = rnd.uniform(0, 6.28)
            pts = []
            for j in range(7):
                u = -0.85 + 1.7 * j / 6
                v = 0.55 * math.sin(ph + j * 1.3) * 0.5 + (k - 2) * 0.33
                v = max(-0.9, min(0.9, v))
                x, y = u * r * 0.9, v * r * 0.9
                rr = (x * x + y * y) / (r * r)
                z = r * 0.8 * math.sqrt(max(0.0, 1.0 - rr)) + 0.02
                pts.append(c + Vector((x, y, z)))
            if all(p.z - c.z > 0.25 for p in pts):
                b.tube(pts, 0.09 * r, groove, sides=4, smooth=False)
            else:
                pts = [p for p in pts if p.z - c.z > 0.25]
                if len(pts) >= 2:
                    b.tube(pts, 0.09 * r, groove, sides=4, smooth=False)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Abyss_GiantClam", CAT, "A giant open clam on the sand with a glowing pearl (pearl in its own group, so the "
                               "code can hide it or make it a pickup). About 4 wide.")
def giant_clam(b):
    _lite(b)
    rnd = random.Random(2)
    c = _clam(b, (0, 0, 0), 2.0, "Lilac", "LilacLight", open_deg=55, segs=14)
    _barnacles(b, rnd, (0, 0), 1.9, 0.45, 6)
    b.set_group("Abyss_GiantClam_Pearl")
    b.sphere((0, -0.2, c.z + 0.55), 0.6, "NeonWhite", cls="neon", segs=12, rings=8)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.45))


@model("Abyss_WreckHull", CAT, "Sunken Wrecks hull: the round hull of an old wooden ship lying half-buried in the "
                               "sand, plank bands, a broken hole with the ribs showing, a brass porthole, a snapped "
                               "mast, a rudder, barnacles and kelp. 16 long, about 6 tall.")
def wreck_hull(b):
    _lite(b)
    rnd = random.Random(44)
    L = 15.0
    prof = [(0.0, 0.0), (2.0, 0.15), (2.7, 1.8), (3.0, 5.0), (2.9, 8.5), (2.3, 11.5), (1.2, 13.8), (0.0, L)]

    def rad(z):
        for (r0, z0), (r1, z1) in zip(prof[:-1], prof[1:]):
            if z0 <= z <= z1:
                return r0 + (r1 - r0) * (z - z0) / max(z1 - z0, 1e-6)
        return 0.0
    X0, ZC = -L / 2, 1.2                            # hull axis along +X at height ZC (lower part is under the sand)
    R = Matrix.Rotation(math.radians(90), 3, "Y")
    b.lathe(prof, "Timber", loc=(X0, 0, ZC), rot=R, scale=(0.95, 1.0, 1.0), segs=10, smooth=False)
    for z in (2.2, 4.6, 7.0, 9.4, 11.6):           # plank bands round the hull
        r = rad(z)
        b.torus((X0 + z, 0, ZC), r * 0.97, 0.12, "TimberDark", rot=(0, 90, 0), scale=(1.0, 1.0, 0.25), segs=10,
                rsegs=3)
    b.box((X0 + L * 0.47, 0, ZC + 2.85), (L * 0.78, 0.5, 0.4), "TimberDark", bevel=0.1)   # top rail
    # the broken hole on the front side, with ribs across it
    hole = [(-2.2, -0.9), (-1.2, -1.5), (0.4, -1.2), (1.9, -1.6), (2.4, -0.2), (1.6, 1.1), (0.2, 1.4), (-1.5, 1.0)]
    b.extrude(hole, 0.3, "NightDark", loc=(X0 + 8.2, -2.85, ZC + 0.9), rot=(90, 0, 0))
    for k in range(3):
        x = X0 + 6.8 + k * 1.3
        pts = [Vector((x, -2.6, ZC + 2.6)), Vector((x + 0.1, -3.15, ZC + 1.1)), Vector((x, -2.75, ZC - 0.4))]
        b.tube(pts, 0.17, "TimberDark", sides=5, smooth=False)
    for k in range(5):                              # splintered plank ends round the hole
        a = math.radians(k * 72 + 20)
        p = Vector((X0 + 8.2 + math.cos(a) * 2.2, -2.95, ZC + 0.9 + math.sin(a) * 1.4))
        b.box(p, (0.9, 0.18, 0.3), "Timber", rot=(0, k * 37 % 50 - 25, 0), bevel=0.04)
    pp = Vector((X0 + 3.6, -2.95, ZC + 1.3))
    b.torus(pp, 0.5, 0.13, "Brass", rot=(90, 0, 0), segs=12, rsegs=4)
    b.cyl(pp + Vector((0, 0.05, 0)), 0.42, 0.08, "Water", rot=(90, 0, 0), segs=12, cls="glass", alpha=0.5)
    b.cyl((X0 + 9.0, 0.2, ZC + 2.8), 0.42, 4.8, "TimberDark", rot=(-28, 12, 0), segs=8, bevel=0.08)   # snapped mast
    b.cyl((X0 + 9.0, 0.2, ZC + 2.8), 0.52, 0.32, "Verdigris", segs=8)
    b.box((X0 - 0.4, 0, ZC + 0.6), (0.5, 1.7, 2.6), "TimberDark", bevel=0.12)     # rudder
    b.sphere((0.5, 0.2, 0), (L * 0.6, 3.9, 0.9), "Shore", segs=16, rings=6, cut_below=0.0)   # sand drift
    _barnacles(b, rnd, (2.0, -2.0), 3.0, ZC + 1.6, 10)
    for x in (-4.5, 4.8):
        _kelp(b, (x, -3.4, 0.4), 5.5, "Frond", rnd, w=0.45, sway=0.7)
    b.meta["render"] = dict(view=(0.6, -1.0, 0.4))


@model("Abyss_Anchor", CAT, "Sunken Wrecks anchor: a big rusty anchor stuck in the sand at a lean, with a few chain "
                            "links, barnacles and a coral tuft. About 7 tall.")
def anchor(b):
    _lite(b)
    rnd = random.Random(14)
    start = len(b.parts)
    b.cyl((0, 0, 0.0), 0.38, 6.2, "Rust", segs=8, bevel=0.08)
    b.torus((0, 0, 6.6), 0.55, 0.16, "Rust", rot=(90, 0, 0), segs=12, rsegs=4)
    b.box((0, 0, 5.3), (3.2, 0.42, 0.42), "Rust", bevel=0.12)
    b.sphere((-1.6, 0, 5.3), 0.3, "Rust", segs=8, rings=5)
    b.sphere((1.6, 0, 5.3), 0.3, "Rust", segs=8, rings=5)
    arm = [Vector((-2.6, 0, 1.9)), Vector((-2.0, 0, 0.6)), Vector((-0.9, 0, 0.05)), Vector((0, 0, -0.1)),
           Vector((0.9, 0, 0.05)), Vector((2.0, 0, 0.6)), Vector((2.6, 0, 1.9))]
    b.tube(arm, [0.22, 0.32, 0.38, 0.4, 0.38, 0.32, 0.22], "Rust", sides=7, smooth=False)
    for sx in (-1, 1):
        b.extrude([(0, 0.0), (0.6, -0.2), (0.0, 1.0)], 0.25, "Rust", loc=(sx * 2.55, 0, 1.75),
                  rot=(90, 0, 0 if sx > 0 else 180), bevel=0.05)
    K.rotate_parts(b, start, Matrix.Rotation(math.radians(16), 3, "Y"), pivot=(0, 0, 0))
    K.translate_parts(b, start, (0, 0, 0.5))
    for k in range(4):                              # chain links lying in the sand
        p = Vector((1.4 + k * 0.75, -0.7 - k * 0.35, 0.18))
        b.torus(p, 0.38, 0.1, "BrassDark", rot=(90 * (k % 2), 0, 30), segs=8, rsegs=4)
    b.sphere((0, 0, 0), (2.2, 1.7, 0.7), "Shore", segs=14, rings=6, cut_below=0.0)
    _barnacles(b, rnd, (0.8, 0), 0.6, 3.5, 5)
    _coral_branch(b, (-0.3, 0.3, 5.6), rnd, 0.6, "Coral", "Peach", depth=1, r=0.12)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.3))


@model("Abyss_BubbleVent", CAT, "Bubble vent: a low rock cone with a glowing cyan mouth and a few glass bubbles "
                                "rising. The `_Emitter` part marks where the code puts the bubble ParticleEmitter. "
                                "About 4 tall with bubbles.")
def bubble_vent(b):
    _lite(b)
    b.lathe([(2.2, 0.0), (1.8, 0.5), (1.0, 1.3), (0.6, 1.45), (0.45, 1.2), (0.0, 1.15)], "SharkDark", segs=12,
            smooth=False)
    _rock(b, (1.6, 0.6, 0.3), (0.6, 0.5, 0.45), "Shark", seed=101)
    _rock(b, (-1.5, -0.7, 0.25), (0.5, 0.45, 0.4), "Shark", seed=102)
    b.torus((0, 0, 1.42), 0.55, 0.1, CYAN, cls="neon", segs=16, rsegs=4)
    for i, (dx, dy, z, r) in enumerate(((0.1, 0.0, 2.1, 0.32), (-0.2, 0.1, 2.9, 0.24), (0.25, -0.1, 3.6, 0.18),
                                        (0.0, 0.15, 4.2, 0.13))):
        b.sphere((dx, dy, z), r, "Water", cls="glass", alpha=0.35, segs=10, rings=6)
    b.set_group("Abyss_BubbleVent_Emitter")
    b.cyl((0, 0, 1.18), 0.4, 0.06, "SharkDark", segs=10)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Abyss_GlowAnemone", CAT, "Glow Trench anemones: a cluster of soft violet anemones with mint glowing tips on a "
                                 "dark rock. About 3 tall.")
def glow_anemone(b):
    _lite(b)
    rnd = random.Random(17)
    _rock(b, (0, 0, 0.4), (1.6, 1.4, 0.7), "SharkDark", seed=111)
    for (p, r, n, stalk, tip, h) in (((0, 0, 0.75), 0.55, 9, "Nudi", MINT, 1.8),
                                     ((1.1, 0.5, 0.45), 0.4, 7, "NudiLight", CYAN, 1.3),
                                     ((-1.1, 0.3, 0.45), 0.38, 7, "Nudi", "NeonPink", 1.2),
                                     ((0.3, -1.0, 0.25), 0.3, 6, "NudiLight", MINT, 0.9)):
        _anemone(b, p, r, n, stalk=stalk, tipc=tip, rnd=rnd, h=h)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.4))


@model("Abyss_RiftVent", CAT, "Abyss Rift vent: a black rock chimney with glowing blue cracks and a glowing mouth. "
                              "The `_Emitter` part marks where the code puts the dark-bubble ParticleEmitter. About 7 "
                              "tall.")
def rift_vent(b):
    _lite(b)
    _rock(b, (0, 0, 0.6), (2.2, 2.0, 1.1), "Obsidian", seed=120)
    b.cyl((0, 0, 0.6), 1.3, 3.2, "BasaltDark", r2=0.95, segs=7, smooth=False, bevel=0.1)
    b.cyl((0.1, 0.05, 3.7), 0.95, 2.4, "Obsidian", r2=0.75, segs=7, smooth=False, rot=(4, -3, 15), bevel=0.08)
    b.cyl((0.15, 0.1, 6.0), 0.8, 0.45, "ObsidianLight", r2=0.95, segs=7, smooth=False)
    b.cyl((0.15, 0.1, 6.0), 0.55, 0.5, RIFT, segs=10, cls="neon")
    for k in range(4):
        a = k * 90 + 20
        aa = math.radians(a)
        p0 = Vector((math.cos(aa) * 1.32, math.sin(aa) * 1.32, 0.9))
        p1 = Vector((math.cos(aa + 0.2) * 1.05, math.sin(aa + 0.2) * 1.05, 3.1))
        p2 = Vector((math.cos(aa - 0.1) * 0.85, math.sin(aa - 0.1) * 0.85, 5.2))
        b.tube([p0, p1, p2], [0.11, 0.09, 0.06], RIFT, sides=4, cls="neon", smooth=False)
    for i, (x, y, s) in enumerate(((1.9, -0.9, 0.55), (-1.8, 0.8, 0.6), (-0.6, -1.9, 0.4))):
        b.crystal((x, y, 0.1), s * 0.6, s * 3.0, "ObsidianLight", rot=_tilt(i * 120, 20), sides=5)
    b.set_group("Abyss_RiftVent_Emitter")
    b.cyl((0.15, 0.1, 6.48), 0.35, 0.06, "BasaltDark", segs=10)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.3))


@model("Abyss_Ridge", CAT, "Area border ridge (and coast wall): a 26-long, 13-high wall of blue-grey sea rock with "
                           "coral heads and kelp along it. Nobody climbs over it. Built along X.")
def ridge(b):
    _lite(b)
    rnd = random.Random(29)
    for i, x in enumerate((-8.0, 0.0, 8.0)):
        b.ico((x, 0, 2.2), (7.5, 4.8, 4.6), ("SharkDark", "Shark", "SharkDark")[i], rot=(0, 0, rnd.uniform(-10, 10)),
              subdiv=1)
    for i in range(7):
        x = -11.0 + i * 3.7 + rnd.uniform(-0.5, 0.5)
        h = 9.5 + rnd.uniform(0, 3.5)
        w = rnd.uniform(4.6, 6.0)
        b.ico((x, rnd.uniform(-0.8, 0.8), h * 0.42), (w * 0.55, 4.2, h * 0.62), ("Shark", "BasaltDark")[i % 2],
              rot=(rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(0, 360)), subdiv=1)
    for i in range(4):
        x = -9.0 + i * 6.0 + rnd.uniform(-1, 1)
        b.sphere((x, -3.4, 0.3), (1.1, 1.0, 0.8), ("Peach", "Plum", "Coral", "Peach")[i], segs=10, rings=6,
                 cut_below=0.3)
    for x in (-6.0, 1.0, 7.5):
        _kelp(b, (x, -3.6, 0.2), rnd.uniform(5.5, 8.0), "Frond", rnd, w=0.4, sway=0.8)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.3))


@model("Abyss_StaticEgg", CAT, "Static Egg: the rare drop from The Abyss Sovereign. A dark egg split into glitchy "
                               "offset slices, with cyan and magenta glowing seams, a few floating pixel cubes and a "
                               "small rock base. About 3 tall.")
def static_egg(b):
    _lite(b)
    b.cyl((0, 0, 0), 0.95, 0.3, "GlitchGrey", segs=8, bevel=0.08)
    slices = ((0.3, 0.9, 0.00), (0.9, 1.4, 0.10), (1.4, 1.95, -0.08), (1.95, 2.5, 0.06), (2.5, 3.05, -0.04))
    rx, rz, cz = 0.95, 1.4, 1.55
    for i, (z0, z1, dx) in enumerate(slices):
        prof = []
        for j in range(4):
            z = z0 + (z1 - z0) * j / 3
            t = (z - cz) / rz
            r = rx * math.sqrt(max(0.0, 1.0 - t * t)) * (1.0 if t < 0 else 1.0 - 0.12 * t)
            prof.append((max(r, 0.0), z - z0))
        if prof[-1][0] < 0.05:
            prof[-1] = (0.0, prof[-1][1])
        b.lathe(prof, ("Glitch", "GlitchGrey")[i % 2], loc=(dx, dx * -0.5, z0), segs=12, smooth=False)
        if i < len(slices) - 1:                     # glowing seam between slices
            r = rx * math.sqrt(max(0.0, 1.0 - ((z1 - cz) / rz) ** 2)) * 0.97
            b.cyl((dx * 0.5, 0, z1 - 0.04), r, 0.08, ("NeonCyan", "NeonMagenta")[i % 2], segs=12, cls="neon")
    for k, (p, s, c) in enumerate((((1.3, -0.3, 2.3), 0.22, "NeonCyan"), ((-1.25, 0.2, 1.4), 0.18, "NeonMagenta"),
                                   ((0.9, 0.5, 3.2), 0.15, "NeonMagenta"), ((-0.8, -0.6, 2.9), 0.13, "NeonCyan"))):
        b.box(p, (s, s, s), c, cls="neon", bevel=0.01)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.3))
