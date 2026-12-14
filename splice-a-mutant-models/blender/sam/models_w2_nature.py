"""World redesign: street furniture, mutant flora, rocks and small props."""
import math
import random

from mathutils import Vector

from .core import model, align, catmull
from . import w2kit as K

CAT_STREET = "W2_Street"
CAT_FLORA = "W2_Flora"
CAT_PROP = "W2_Props"


@model("Street_Lamp", CAT_STREET, "Street lamp: a hooked graphite stalk with a glowing glass pod. 10 tall.")
def street_lamp(b):
    b.cyl((0, 0, 0), 0.9, 0.5, "SlabDark", segs=12, bevel=0.15)
    b.cyl((0, 0, 0.45), 0.65, 0.35, "Verdigris", segs=12, bevel=0.1)
    pts = [Vector((0, 0, 0.7)), Vector((0, 0, 5.5)), Vector((0.1, 0, 8.6)), Vector((0.9, 0, 9.9)), Vector((2.2, 0, 9.7)),
           Vector((2.6, 0, 9.0))]
    path = catmull(pts, 5)
    b.tube(path, [0.26 - 0.1 * i / (len(path) - 1) for i in range(len(path))], "Graphite", sides=8)
    # pod
    b.cyl((2.6, 0, 8.55), 0.42, 0.5, "Graphite", segs=10)
    b.sphere((2.6, 0, 7.85), (0.75, 0.75, 0.95), "GlassGreen", cls="glass", alpha=0.45, segs=14, rings=10)
    b.sphere((2.6, 0, 7.85), 0.45, "NeonMint", cls="neon", segs=10, rings=8)
    K.moss(b, (0, 0, 0.82), 0.55, seed=1, n=3)
    K.vine(b, [(0.2, 0.15, 1.0), (-0.25, 0.2, 3.0), (0.25, -0.1, 5.0), (0.05, 0.2, 6.5)], r=0.1, pods=2, pod_r=0.18)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Flora_GlowTree", CAT_FLORA, "Glow tree: a twisted trunk, an umbrella of dark fronds and hanging glowing pods. "
                                    "About 15 tall.")
def glow_tree(b):
    rnd = random.Random(4)
    trunk = K.tapered_trunk(b, [(0, 0, 0), (0.5, 0.2, 3.5), (-0.4, 0.3, 7.0), (0.3, -0.2, 10.2), (0.0, 0.0, 12.0)],
                            1.15, 0.45)
    for i in range(3):                  # roots
        a = math.radians(30 + 120 * i)
        b.tube([Vector((math.cos(a) * 0.4, math.sin(a) * 0.4, 1.0)), Vector((math.cos(a) * 1.6, math.sin(a) * 1.6, 0.35)),
                Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, -0.1))], [0.45, 0.32, 0.16], "TimberDark", sides=6)
    top = Vector((0, 0, 12.0))
    for i in range(4):                  # branches
        a = math.radians(i * 90 + 20)
        end = top + Vector((math.cos(a) * 3.6, math.sin(a) * 3.6, 1.2))
        b.tube([top - Vector((0, 0, 1.2)), (top + end) / 2 + Vector((0, 0, 0.6)), end], [0.4, 0.28, 0.16],
               "TimberDark", sides=6)
    K.canopy(b, (0, 0, 13.6), 5.6, colors=("Frond", "FrondDark", "Moss"), n=6, flat=0.42, seed=1.3)
    # hanging glow pods under the canopy
    for i in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(2.2, 5.0)
        p = Vector((math.cos(a) * r, math.sin(a) * r, 12.6))
        L = rnd.uniform(1.0, 2.6)
        K.rod(b, p, p - Vector((0, 0, L)), 0.06, "MossDark", segs=5)
        b.sphere(p - Vector((0, 0, L + 0.3)), (0.32, 0.32, 0.42), ("NeonCyan", "NeonMint")[i % 2], cls="neon",
                 segs=8, rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


# ------------------------------------------------------------------------------------------ street furniture
@model("Street_Bench", CAT_STREET, "Bench: a concrete base with timber slats and a moss tuft. 6 x 2.")
def street_bench(b):
    for x in (-2.2, 2.2):
        b.box((x, 0, 0.55), (0.9, 1.7, 1.1), "Slab", bevel=0.15)
        b.box((x, 0, 1.12), (1.0, 1.8, 0.08), "SlabDark", bevel=0.03)
    for i in range(4):
        b.box((0, -0.62 + i * 0.42, 1.25), (5.9, 0.34, 0.2), "Timber", bevel=0.06)
    for i in range(2):
        b.box((0, 0.88, 1.75 + i * 0.45), (5.9, 0.16, 0.32), "Timber", rot=(-12, 0, 0), bevel=0.05)
    for x in (-2.2, 2.2):
        b.box((x, 0.9, 1.75), (0.3, 0.3, 1.4), "Graphite", bevel=0.06)
    K.moss(b, (2.5, 0.4, 1.15), 0.4, seed=3, n=2)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Street_Planter", CAT_STREET, "Planter: a round concrete planter with a glow fern and moss. 7 across.")
def street_planter(b):
    b.lathe([(0.0, 0.0), (3.4, 0.0), (3.45, 1.1), (3.0, 1.2), (2.95, 0.9), (0.0, 0.9)], "Slab", segs=20)
    b.torus((0, 0, 1.15), 3.22, 0.12, "SlabDark", segs=24, rsegs=4)
    b.cyl((0, 0, 0.85), 2.95, 0.2, "DirtDark", segs=20)
    K.moss(b, (0, 0, 1.05), 2.0, seed=1, n=5)
    for i in range(7):
        a = math.radians(i * 51)
        d = Vector((math.cos(a), math.sin(a), 0))
        pts = [Vector((0, 0, 1.0)), d * 0.7 + Vector((0, 0, 3.2)), d * 1.6 + Vector((0, 0, 3.6)), d * 2.1 + Vector((0, 0, 2.9))]
        path = catmull(pts, 3)
        b.tube(path, [0.26 * (1 - 0.65 * j / (len(path) - 1)) for j in range(len(path))], ("Frond", "FrondDark")[i % 2],
               sides=6, sy=0.5)
        b.sphere(pts[-1], 0.16, "NeonMint", cls="neon", segs=6, rings=4)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Street_Signpost", CAT_STREET, "Signpost: a post with three blank arrow boards. Parts _Arm1.._Arm3 (SurfaceGui: "
                                      "the code writes a district on each and turns it to point the way).")
def street_signpost(b):
    b.cyl((0, 0, 0), 0.75, 0.4, "SlabDark", segs=8, bevel=0.1)
    b.box((0, 0, 3.4), (0.45, 0.45, 6.4), "Graphite", bevel=0.08)
    b.cyl((0, 0, 6.6), 0.4, 0.5, "Verdigris", r2=0.15, segs=8)
    for i, z in enumerate((5.6, 4.6, 3.6)):
        b.set_group("Street_Signpost_Arm%d" % (i + 1))
        poly = [(0.3, -0.4), (3.0, -0.4), (3.5, 0.0), (3.0, 0.4), (0.3, 0.4)]
        b.extrude(poly, 0.22, ("Verdigris", "Graphite", "Verdigris")[i], loc=(0, 0, z), rot=(90, 0, 0), bevel=0.06)
        b.box((1.75, -0.13, z), (2.5, 0.04, 0.55), "Screen", bevel=0.01)
        b.set_group("Street_Signpost")
    b.box((0, -0.24, 2.2), (0.1, 0.06, 2.6), "NeonCyan", cls="neon", bevel=0.02)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.25))


@model("Street_Bollard", CAT_STREET, "Bollard: a short graphite post with a glow band. Marks lane edges. 2.2 tall.")
def street_bollard(b):
    b.cyl((0, 0, 0), 0.55, 0.25, "SlabDark", segs=12, bevel=0.06)
    b.cyl((0, 0, 0.2), 0.42, 1.8, "Graphite", segs=12, bevel=0.06)
    b.sphere((0, 0, 2.0), (0.42, 0.42, 0.22), "Verdigris", segs=12, rings=6, cut_below=2.0)
    b.cyl((0, 0, 1.55), 0.44, 0.16, "NeonCyan", cls="neon", segs=12)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Street_Railing", CAT_STREET, "Railing: a 12-stud segment of graphite railing with a verdigris top rail and a "
                                     "low glow strip. Built along X.")
def street_railing(b):
    b.box((0, 0, 0.2), (12.0, 0.8, 0.4), "SlabDark", bevel=0.1)
    K.railing(b, (-5.8, 0, 0.4), (5.8, 0, 0.4), h=2.4, post_every=2.9)
    b.box((0, -0.36, 0.48), (11.4, 0.06, 0.1), "NeonCyan", cls="neon", bevel=0.02)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


# ------------------------------------------------------------------------------------------ flora
@model("Flora_PodTree", CAT_FLORA, "Pod tree: a fat bottle trunk with clusters of big glowing seed pods. About 11 tall.")
def pod_tree(b):
    b.lathe([(0.0, 0.0), (1.6, 0.0), (1.9, 0.6), (1.8, 2.5), (1.25, 5.0), (0.7, 7.0), (0.55, 8.2), (0.0, 8.4)], "Timber",
            segs=14)
    for i in range(4):
        a = math.radians(i * 90 + 30)
        b.tube([Vector((math.cos(a) * 1.2, math.sin(a) * 1.2, 0.9)), Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, 0.2)),
                Vector((math.cos(a) * 2.6, math.sin(a) * 2.6, -0.1))], [0.5, 0.32, 0.18], "TimberDark", sides=6)
    for i in range(5):
        a = math.radians(i * 72 + 10)
        d = Vector((math.cos(a), math.sin(a), 0))
        end = d * 2.6 + Vector((0, 0, 9.6 + 0.4 * (i % 2)))
        b.tube([Vector((0, 0, 7.6)), d * 1.4 + Vector((0, 0, 8.9)), end], [0.32, 0.22, 0.14], "TimberDark", sides=6)
        b.sphere(end + Vector((0, 0, 0.6)), (1.6, 1.6, 0.9), ("Frond", "Moss", "FrondDark")[i % 3], segs=12, rings=7)
        for k in range(2):
            p = end + Vector((math.cos(a + k) * 0.7, math.sin(a + k) * 0.7, -0.5))
            b.sphere(p, (0.45, 0.45, 0.6), "NeonPink" if k == 0 else "NeonMint", cls="neon", segs=8, rings=6)
    K.moss(b, (0, 0, 0.1), 1.6, seed=2, n=4)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Flora_SpireTree", CAT_FLORA, "Spire tree: a tall narrow conifer-like stack of dark fronds with glowing tips. "
                                     "About 14 tall, 6 across.")
def spire_tree(b):
    b.cyl((0, 0, 0), 0.7, 3.0, "TimberDark", r2=0.5, segs=10)
    tiers = [(2.8, 2.2), (2.4, 4.6), (2.0, 7.0), (1.5, 9.3), (1.0, 11.4)]
    for i, (r, z) in enumerate(tiers):
        b.cone((0, 0, z), r, 3.0, ("FrondDark", "Frond")[i % 2], segs=9)
        for k in range(3):
            a = math.radians(k * 120 + i * 40)
            b.sphere((math.cos(a) * r * 0.92, math.sin(a) * r * 0.92, z + 0.25), 0.18, "NeonCyan", cls="neon", segs=6,
                     rings=4)
    b.cone((0, 0, 13.4), 0.5, 1.6, "Frond", segs=8)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.2))


@model("Flora_CapMushroom", CAT_FLORA, "Cap mushrooms: a cluster of three purple-cap mushrooms with glowing gills. "
                                       "Up to 6 tall.")
def cap_mushroom(b):
    for (x, y, h, r) in ((0, 0.2, 5.6, 2.2), (1.6, -0.9, 3.4, 1.4), (-1.5, -0.8, 2.4, 1.0)):
        b.tube([Vector((x, y, 0)), Vector((x + 0.2, y, h * 0.5)), Vector((x, y, h))], [r * 0.32, r * 0.24, r * 0.22],
               "Stalk", sides=10)
        b.sphere((x, y, h), (r, r, r * 0.55), "Cap", segs=16, rings=7, cut_below=h - 0.05)
        b.cyl((x, y, h - 0.12), r * 0.92, 0.1, "NeonPurple", cls="neon", segs=16)
        for k in range(3):
            a = k * 2.1 + x
            b.sphere((x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55, h + r * 0.38), r * 0.13, "CapLight",
                     segs=8, rings=5)
    K.moss(b, (0, -0.3, 0.05), 1.4, seed=4, n=4)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Flora_Fern", CAT_FLORA, "Fern: a big fern clump, 2.5 tall, 4 across.")
def fern(b):
    for i in range(11):
        a = math.radians(i * 33)
        d = Vector((math.cos(a), math.sin(a), 0))
        L = 1.4 + 0.35 * (i % 3)
        pts = [Vector((0, 0, 0.1)), d * L * 0.35 + Vector((0, 0, 2.1)), d * L * 0.8 + Vector((0, 0, 2.0)),
               d * L + Vector((0, 0, 1.2))]
        path = catmull(pts, 3)
        b.tube(path, [0.26 * (1 - 0.7 * j / (len(path) - 1)) for j in range(len(path))],
               ("Frond", "FrondDark", "Moss")[i % 3], sides=6, sy=0.45)
    b.sphere((0, 0, 0.1), (0.7, 0.7, 0.4), "MossDark", segs=10, rings=5, cut_below=0.0)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Flora_Bush", CAT_FLORA, "Bush: a rounded mossy bush with a few glowing berries. 4 across, 2.5 tall.")
def bush(b):
    for i, (x, y, r) in enumerate(((0, 0, 1.6), (1.0, 0.5, 1.1), (-1.0, 0.4, 1.2), (0.3, -0.9, 1.0))):
        b.sphere((x, y, r * 0.75), (r, r, r * 0.85), ("Moss", "MossDark", "Frond", "MossLight")[i], segs=14, rings=8,
                 cut_below=0.0)
    for k in range(5):
        a = k * 1.26
        b.sphere((math.cos(a) * 1.5, math.sin(a) * 1.3, 1.2 + 0.3 * (k % 2)), 0.17, "NeonPink", cls="neon", segs=6,
                 rings=4)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Flora_GrassClump", CAT_FLORA, "Grass clump: tufts of tall grass blades. 3 across.")
def grass(b):
    rnd = random.Random(7)
    for i in range(14):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0, 1.0)
        x, y = math.cos(a) * r, math.sin(a) * r
        lean = Vector((math.cos(a) * 0.5, math.sin(a) * 0.5, 0))
        h = rnd.uniform(1.0, 2.0)
        b.cone((x, y, 0), 0.16, h, ("Moss", "MossLight", "Frond")[i % 3], segs=4,
               rot=align(lean + Vector((0, 0, h))))
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("Flora_Reeds", CAT_FLORA, "Reeds: shore reeds with seed heads, 3.5 tall. 4 across.")
def reeds(b):
    rnd = random.Random(3)
    for i in range(12):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0, 1.4)
        base = Vector((math.cos(a) * r, math.sin(a) * r, 0))
        h = rnd.uniform(2.2, 3.6)
        tip = base + Vector((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), h))
        K.rod(b, base, tip, 0.06, ("Moss", "MossLight")[i % 2], segs=5)
        if i % 2 == 0:
            b.cyl(tip - Vector((0, 0, 0.7)), 0.14, 0.6, "TimberDark", segs=6, bevel=0.05)
    b.sphere((0, 0, 0), (1.4, 1.4, 0.3), "MossDark", segs=10, rings=5, cut_below=0.0)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


# ------------------------------------------------------------------------------------------ rocks
def _crag(b, loc, size, color, seed=0, n=4, flat=1.0):
    """A craggy rock from a few overlapping faceted lumps."""
    rnd = random.Random(seed)
    x, y, z = loc
    sx, sy, sz = size
    for i in range(n):
        ox, oy = rnd.uniform(-0.35, 0.35) * sx, rnd.uniform(-0.35, 0.35) * sy
        s = rnd.uniform(0.55, 0.85)
        b.ico((x + ox, y + oy, z + sz * 0.45 * s), (sx * s * 0.6, sy * s * 0.6, sz * s * 0.6 * flat),
              color if i % 2 == 0 else color + "Dark" if color in ("Basalt",) else color,
              rot=(rnd.uniform(-12, 12), rnd.uniform(-12, 12), rnd.uniform(0, 360)), subdiv=1)


@model("Rock_Boulder", CAT_PROP, "Boulder: a faceted basalt boulder with moss on top. 4 across.")
def boulder(b):
    _crag(b, (0, 0, -0.3), (3.6, 3.0, 2.8), "Basalt", seed=1, n=3)
    K.moss(b, (0.2, 0.1, 2.0), 0.9, seed=1, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("Rock_Cluster", CAT_PROP, "Rock cluster: three low stones. 5 across.")
def rock_cluster(b):
    _crag(b, (0, 0.3, -0.2), (2.6, 2.2, 1.8), "Basalt", seed=2, n=2)
    _crag(b, (1.6, -0.9, -0.2), (1.6, 1.4, 1.2), "BasaltLight", seed=3, n=2)
    _crag(b, (-1.6, -0.6, -0.2), (1.3, 1.2, 1.0), "Basalt", seed=4, n=2)
    K.moss(b, (0, 0.3, 1.1), 0.6, seed=2, n=2)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Rock_Cliff", CAT_PROP, "Sea cliff chunk for the north coast: a stack of basalt columns rising from the water "
                               "(base 8 below the ground) to 10 above, mossy on top. 14 across.")
def rock_cliff(b):
    rnd = random.Random(5)
    cols = []
    for i in range(11):
        a = i * 2.39996
        r = 1.5 + 4.6 * ((i * 7) % 11) / 11
        x, y = math.cos(a) * r, math.sin(a) * r * 0.75
        h = 18.0 - r * 1.3 + rnd.uniform(-1.5, 1.5)
        cols.append((x, y, h))
        b.cyl((x, y, -8.0), 1.7 + rnd.uniform(-0.2, 0.3), h, ("Basalt", "BasaltDark", "BasaltLight")[i % 3], segs=6,
              rot=(0, 0, rnd.uniform(0, 60)), smooth=False)
    for (x, y, h) in cols[:5]:
        K.moss(b, (x, y, h - 8.0), 1.2, seed=int(x * 10) % 7, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Rock_Ridge", CAT_PROP, "Rock ridge segment for the Feral Wilds borders: a 26-long, 12-high jagged basalt wall "
                               "nobody can climb over. Built along X.")
def rock_ridge(b):
    rnd = random.Random(9)
    for i, x in enumerate((-8.0, 0.0, 8.0)):          # one continuous mass under the peaks
        b.ico((x, 0, 2.2), (7.5, 4.8, 4.6), ("BasaltDark", "Basalt", "BasaltDark")[i],
              rot=(0, 0, rnd.uniform(-10, 10)), subdiv=1)
    for i in range(7):
        x = -11.0 + i * 3.7 + rnd.uniform(-0.5, 0.5)
        h = 9.5 + rnd.uniform(0, 3.5)
        w = rnd.uniform(4.6, 6.0)
        b.ico((x, rnd.uniform(-0.8, 0.8), h * 0.42), (w * 0.55, 4.2, h * 0.62), ("Basalt", "BasaltDark")[i % 2],
              rot=(rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(0, 360)), subdiv=1)
    for i in range(5):
        x = -10.0 + i * 5.0 + rnd.uniform(-1, 1)
        b.crystal((x, rnd.uniform(-0.6, 0.6), 6.0), 1.4, rnd.uniform(5.0, 7.0), "BasaltLight",
                  rot=(rnd.uniform(-10, 10), rnd.uniform(-10, 10), 0), sides=5, tip=0.45)
    for i in range(4):
        K.moss(b, (-9 + i * 6.0, -3.0, 0.6), 1.4, seed=i, n=3)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.3))


# ------------------------------------------------------------------------------------------ props
@model("Prop_LostSpecimen", CAT_PROP, "Lost Specimen (hidden collectible): a small glowing jar with a curled mutant "
                                      "shadow inside. Part _Glow. 2.3 tall.")
def lost_specimen(b):
    b.cyl((0, 0, 0), 0.8, 0.3, "Graphite", segs=14, bevel=0.08)
    b.cyl((0, 0, 0.28), 0.7, 1.5, "GlassGreen", segs=16, cls="glass", alpha=0.35)
    b.set_group("Prop_LostSpecimen_Glow")
    b.cyl((0, 0, 0.3), 0.6, 1.1, "NeonMint", segs=14, cls="neon")
    b.set_group("Prop_LostSpecimen")
    b.cyl((0, 0, 1.75), 0.78, 0.3, "Graphite", segs=14, bevel=0.08)
    b.cyl((0, 0, 2.02), 0.3, 0.25, "Verdigris", segs=10)
    K.moss(b, (0.3, 0.2, 2.03), 0.35, seed=5, n=2)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Prop_Meteor", CAT_PROP, "Meteor (falls on the island lawns during a meteor shower): a dark rock with glowing "
                                "orange cracks. Part _Glow. 5 across.")
def meteor(b):
    _crag(b, (0, 0, 0), (4.6, 4.0, 4.0), "Obsidian", seed=11, n=3)
    b.set_group("Prop_Meteor_Glow")
    rnd = random.Random(8)
    for i in range(7):                      # glowing shards burst out through the crust
        a = math.radians(i * 51 + 10)
        el = rnd.uniform(15, 60)
        d = Vector((math.cos(a) * math.cos(math.radians(el)), math.sin(a) * math.cos(math.radians(el)),
                    math.sin(math.radians(el))))
        b.crystal(Vector((0, 0, 1.7)) + d * 1.2, 0.42, rnd.uniform(1.4, 2.0), "NeonOrange", rot=align(d), cls="neon")
    b.set_group("Prop_Meteor")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Prop_MeteorCrater", CAT_PROP, "Meteor landing mark: a shallow scorched ring with glowing shards, 10 across. "
                                      "Shown under a landed meteor, then fades.")
def meteor_crater(b):
    b.lathe([(0.0, 0.02), (3.4, 0.02), (4.4, 0.5), (5.0, 0.3), (5.1, 0.0), (0.0, 0.0)], "BasaltDark", segs=16)
    b.cyl((0, 0, 0.0), 3.3, 0.06, "Ash", segs=16)
    rnd = random.Random(2)
    for i in range(6):
        a = math.radians(i * 60 + 20)
        r = rnd.uniform(3.4, 4.4)
        b.crystal((math.cos(a) * r, math.sin(a) * r, 0.2), 0.3, rnd.uniform(0.9, 1.5), "NeonOrange",
                  rot=(rnd.uniform(-25, 25), rnd.uniform(-25, 25), 0), cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.6))
