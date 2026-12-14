"""World redesign: the Mutant Simulator islands.

- W2_Zone: level gate, kiosk, bridge segment, the central Beacon.
- W2_SimDecor: decor that tells each zone apart from far away (Crystal Field, Goo Marsh, Treasure Vault,
  Frozen Mine, Cosmic Rift, Chest Island).
- W2_Smash: the breakables (one main part, at most one neon part each) and the shared Mega Chest.

Every model stands on z = 0, is centred on the origin and faces -Y.
"""
import math
import random

from mathutils import Vector, Matrix

from .core import model, align, catmull, circle_poly, rounded_rect_poly
from . import w2kit as K

CAT_ZONE = "W2_Zone"
CAT_DECOR = "W2_SimDecor"
CAT_SMASH = "W2_Smash"
CYAN = K.ACCENT["sim"]

# extrude helper: a profile drawn in (y, z) and extruded along world X
YZ_TO_WORLD = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))
# a profile drawn in (x, z) (front view) and extruded along world Y
XZ_TO_WORLD = Matrix(((1, 0, 0), (0, 0, 1), (0, 1, 0)))


def shard(b, base, direction, r, h, color, sides=6, tip=0.32, cls="paint"):
    """One faceted crystal standing on `base`, pointing along `direction`."""
    b.crystal(Vector(base), r, h, color, rot=align(Vector(direction)), sides=sides, tip=tip, cls=cls)


def rock(b, loc, size, color, rot=(0, 0, 0), subdiv=1):
    """A faceted low-poly rock (a squashed icosphere)."""
    b.ico(Vector(loc), size, color, rot=rot, subdiv=subdiv)


def tilt(az_deg, lean_deg):
    """Direction leaning `lean_deg` from vertical towards maths angle az_deg."""
    a, l = math.radians(az_deg), math.radians(lean_deg)
    return Vector((math.cos(a) * math.sin(l), math.sin(a) * math.sin(l), math.cos(l)))


def crystal_ring(b, rnd, c, n, r_ring, size, h, colors, lean=(18, 34), z=0.0, sides=6, phase=0.0):
    """n crystals around a centre, leaning outwards."""
    cx, cy = c
    for i in range(n):
        az = phase + 360.0 * i / n + rnd.uniform(-14, 14)
        a = math.radians(az)
        rr = r_ring * rnd.uniform(0.75, 1.1)
        base = Vector((cx + math.cos(a) * rr, cy + math.sin(a) * rr, z - 0.15))
        shard(b, base, tilt(az, rnd.uniform(*lean)), size * rnd.uniform(0.8, 1.15), h * rnd.uniform(0.7, 1.15),
              colors[i % len(colors)], sides=sides)


# =============================================================================================== zones
@model("Zone_Gate", CAT_ZONE, "Level gate at a bridge head: two pylons and a lintel, 16 x 4, 12 tall. The energy "
                              "curtain (Zone_Gate_Barrier) hides for players who unlocked the zone; the code writes "
                              "the zone name and level on Zone_Gate_Sign and can recolour the two lamps.")
def zone_gate(b):
    # threshold slab
    b.box((0, 0, 0.2), (16.0, 4.0, 0.4), "SlabDark", bevel=0.15)
    b.box((0, 0, 0.42), (15.4, 3.4, 0.06), "Slab", bevel=0.02)
    PX = 6.6
    for i, sx in enumerate((-1, 1)):
        x = sx * PX
        top = K.plinth(b, (x, 0, 0.4), (3.2, 3.8, 0.7), color="SlabLight")
        b.box((x, 0, top + 4.0), (2.6, 3.0, 8.0), "Graphite", bevel=0.25)
        b.box((x, -1.52, top + 4.2), (1.5, 0.12, 5.6), "Panel", bevel=0.05)
        b.box((x, 1.52, top + 4.2), (1.5, 0.12, 5.6), "Panel", bevel=0.05)
        b.box((x, 0, top + 0.5), (2.9, 3.3, 1.0), "Verdigris", bevel=0.2)
        b.box((x - sx * 1.38, 0, top + 4.0), (0.3, 2.2, 7.0), "GraphiteDark", bevel=0.08)   # inner channel
        # lamp: a front glow strip down the pylon and a beacon on the lintel end (recolourable per zone)
        b.set_group("Zone_Gate_Lamp%d" % (i + 1))
        K.glow_strip(b, (x + sx * 0.95, -1.56, top + 1.4), (x + sx * 0.95, -1.56, top + 7.4), 0.2, CYAN)
        b.sphere((x, 0, 12.25), 0.62, CYAN, cls="neon", segs=12, rings=8)
        b.set_group("Zone_Gate")
        b.cyl((x, 0, 11.35), 0.9, 0.55, "GraphiteDark", r2=1.05, segs=10, bevel=0.1)
    # lintel
    b.box((0, 0, 10.25), (16.4, 3.2, 1.9), "Graphite", bevel=0.3)
    b.box((0, 0, 11.2), (16.8, 3.5, 0.32), "Verdigris", bevel=0.12)
    b.box((0, 0, 9.2), (10.4, 2.6, 0.3), "Panel", bevel=0.08)
    K.moss(b, (-3.8, 0.6, 11.35), 0.9, seed=2, n=3)
    K.moss(b, (5.2, -0.4, 11.35), 0.7, seed=5, n=3)
    K.vine(b, [(-PX - 1.25, -1.0, 9.8), (-PX - 1.45, -0.6, 7.0), (-PX - 1.35, -1.2, 4.2)], r=0.14, pods=2, pod_r=0.22)
    # sign board on the lintel front
    b.box((0, -1.72, 10.25), (8.8, 0.34, 1.55), "Verdigris", bevel=0.1)
    b.set_group("Zone_Gate_Sign")
    b.box((0, -1.92, 10.25), (8.2, 0.08, 1.15), "Screen", bevel=0.02)
    # the energy curtain
    b.set_group("Zone_Gate_Barrier")
    b.box((0, 0, 4.85), (10.3, 0.22, 8.7), "Crystal", cls="glass", alpha=0.3, bevel=0.03)
    for z in (0.65, 9.0):
        K.glow_strip(b, (-5.15, 0, z), (5.15, 0, z), 0.16, CYAN)
    for z in (3.0, 5.4, 7.6):
        K.glow_strip(b, (-5.05, 0, z), (5.05, 0, z), 0.06, CYAN)
    b.set_group("Zone_Gate")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.3))


@model("Zone_Kiosk", CAT_ZONE, "Zone kiosk: a small terminal (upgrades / teleport) with a tilted screen "
                               "(Zone_Kiosk_Screen). 4 x 3, 6 tall.")
def zone_kiosk(b):
    top = K.plinth(b, (0, 0, 0), (3.6, 2.6, 0.4))
    b.box((0, 0.15, top + 1.6), (1.8, 1.4, 3.2), "Graphite", bevel=0.2)
    b.box((0, -0.58, top + 1.5), (1.1, 0.1, 2.2), "Panel", bevel=0.04)
    K.glow_strip(b, (-0.92, -0.58, top + 0.4), (-0.92, -0.58, top + 2.9), 0.1, CYAN)
    K.glow_strip(b, (0.92, -0.58, top + 0.4), (0.92, -0.58, top + 2.9), 0.1, CYAN)
    # tilted head
    hc = Vector((0, -0.1, top + 4.2))
    rot = Matrix.Rotation(math.radians(-22), 3, "X")
    b.box(hc, (3.3, 0.9, 2.3), "Graphite", rot=rot, bevel=0.22)
    b.box(hc + rot @ Vector((0, 0.1, 1.2)), (3.5, 1.2, 0.3), "Verdigris", rot=rot, bevel=0.1)
    n = rot @ Vector((0, -1, 0))
    b.set_group("Zone_Kiosk_Screen")
    b.box(hc + n * 0.47, (2.8, 0.08, 1.8), "Screen", rot=rot, bevel=0.02)
    b.set_group("Zone_Kiosk")
    # holo ring
    b.cyl((0, 0.3, top + 5.45), 0.35, 0.5, "GraphiteDark", segs=8)
    b.torus((0, 0.3, top + 6.2), 0.55, 0.08, CYAN, cls="neon", segs=16, rsegs=4, rot=(90, 0, 0))
    K.moss(b, (1.2, 0.8, top + 0.02), 0.5, seed=4, n=3)
    b.meta["render"] = dict(view=(0.6, -1.0, 0.35))


@model("Zone_Bridge", CAT_ZONE, "Bridge segment, 10 x 20, laid along Y. The deck is 0.6 up at both ends (flat "
                                "there, so segments line up end to end) and rises to 1.2 in the middle. "
                                "A pier under the middle reaches 8 studs below the deck.")
def zone_bridge(b):
    L = 20.0
    N = 16

    def ztop(y):
        return 0.6 + 0.6 * math.cos(math.pi * y / L) ** 2

    ys = [-L / 2 + L * i / N for i in range(N + 1)]
    top = [(y, ztop(y)) for y in ys]
    # deck body (graphite) and walking surface (slab)
    body = top + [(y, z - 1.1) for y, z in reversed(top)]
    b.extrude(body, 8.4, "Graphite", rot=YZ_TO_WORLD, bevel=0.15)
    walk = [(y, z + 0.08) for y, z in top] + [(y, z - 0.2) for y, z in reversed(top)]
    b.extrude(walk, 7.6, "Slab", rot=YZ_TO_WORLD)
    for y in (-6.0, -2.0, 2.0, 6.0):                    # expansion seams
        b.box((0, y, ztop(y) + 0.08), (7.6, 0.12, 0.06), "SlabDark", bevel=0.0)
    # side girders
    for sx in (-1, 1):
        g = [(y, z - 1.0) for y, z in top] + [(y, z - 2.3 - 0.9 * math.cos(math.pi * y / L) ** 2)
                                             for y, z in reversed(top)]
        b.extrude(g, 0.7, "GraphiteDark", loc=(sx * 3.3, 0, 0), rot=YZ_TO_WORLD, bevel=0.1)
    # central pier: two legs, cross brace, footing
    for sx in (-1, 1):
        b.box((sx * 3.0, 0, -4.4), (1.4, 1.8, 7.6), "Graphite", bevel=0.2)
        b.box((sx * 3.0, 0, -8.0), (2.0, 2.4, 0.8), "SlabDark", bevel=0.15)
        b.box((sx * 3.0, -0.95, -3.5), (0.7, 0.1, 4.0), "Panel", bevel=0.03)
    K.beam(b, (-3.0, 0, -7.0), (3.0, 0, -1.8), 0.45, "GraphiteDark")
    K.beam(b, (3.0, 0, -7.0), (-3.0, 0, -1.8), 0.45, "GraphiteDark")
    b.box((0, 0, -1.6), (7.4, 1.6, 0.8), "Graphite", bevel=0.15)
    # low railings with a verdigris top rail (continuous from end to end)
    for sx in (-1, 1):
        x = sx * 4.05
        for y in (-9.4, -6.3, -3.1, 0.0, 3.1, 6.3, 9.4):
            z = ztop(y)
            b.box((x, y, z + 0.95), (0.3, 0.3, 1.9), "Graphite", bevel=0.08)
        rail = [Vector((x, y, ztop(y) + 1.95)) for y in ys]
        b.tube(rail, 0.17, "Verdigris", sides=8, caps=True)
        mid = [Vector((x, y, ztop(y) + 1.05)) for y in ys]
        b.tube(mid, 0.1, "Graphite", sides=6, caps=True)
        # cyan edge strip along the deck edge
        strip = [Vector((sx * 4.22, y, ztop(y) - 0.35)) for y in ys]
        b.tube(strip, 0.1, CYAN, sides=4, cls="neon")
    b.meta["render"] = dict(view=(1.0, -0.75, 0.55))


@model("Zone_Beacon", CAT_ZONE, "The Beacon: a basalt sea stack in the middle of the Simulator ring, rising from "
                                "10 below the waterline to 33 tall, with a glowing cyan crystal cluster on top "
                                "(Zone_Beacon_Crystal). Seen from every zone.")
def zone_beacon(b):
    rnd = random.Random(11)
    # hexagonal basalt columns of different heights
    cols = [((0.0, 0.0), 3.0, 22.0), ((4.6, 1.2), 2.4, 15.5), ((-4.2, 2.2), 2.5, 17.5), ((1.4, 4.8), 2.2, 13.0),
            ((-1.8, -4.4), 2.6, 19.0), ((3.6, -3.4), 2.3, 11.0), ((-5.2, -1.8), 2.0, 9.0), ((5.8, 4.6), 1.8, 6.5),
            ((-4.6, 5.6), 1.8, 5.0)]
    for i, ((x, y), r, h) in enumerate(cols):
        b.cyl((x, y, -10.0), r, h + 10.0, ("Basalt", "BasaltDark", "BasaltLight")[i % 3], segs=6, bevel=0.15,
              rot=(0, 0, rnd.uniform(0, 60)), smooth=False)
        b.cyl((x, y, h - 0.25), r * 0.78, 0.3, "BasaltLight", segs=6, bevel=0.1, rot=(0, 0, rnd.uniform(0, 60)))
    # rubble at the waterline
    for i in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(6.5, 9.5)
        s = rnd.uniform(1.2, 2.2)
        rock(b, (math.cos(a) * rr, math.sin(a) * rr, rnd.uniform(-1.5, 0.2)), (s, s * 0.9, s * 0.7),
             ("BasaltDark", "Basalt")[i % 2], rot=(rnd.uniform(0, 40), 0, rnd.uniform(0, 90)))
    # mossy ledge on the south-west side with a vine
    b.box((-3.2, -4.8, 12.6), (4.6, 3.0, 0.7), "BasaltLight", bevel=0.25, rot=(0, 0, 18))
    K.moss(b, (-3.4, -4.8, 12.95), 1.4, seed=1, n=4)
    K.moss(b, (4.6, 1.2, 15.5), 1.1, seed=3, n=3)
    K.moss(b, (-4.2, 2.2, 17.5), 1.0, seed=6, n=3)
    K.vine(b, [(-2.0, -5.9, 12.8), (-1.6, -6.6, 9.0), (-2.4, -6.4, 5.0), (-1.9, -6.8, 1.0)], r=0.2, pods=3, pod_r=0.3)
    # the crystal crown
    b.set_group("Zone_Beacon_Crystal")
    b.cyl((0, 0, 21.6), 3.5, 0.9, "GraphiteDark", segs=6, bevel=0.2)
    shard(b, (0, 0, 21.9), (0, 0, 1), 2.5, 14.0, CYAN, sides=6, cls="neon")
    crystal_ring(b, rnd, (0, 0), 7, 2.0, 1.35, 8.5, ("Crystal", "CrystalDark", "Crystal"), lean=(14, 26), z=22.2)
    crystal_ring(b, rnd, (0, 0), 6, 3.2, 0.9, 4.6, ("CrystalDark", "Crystal"), lean=(34, 50), z=22.1, phase=30)
    b.torus((0, 0, 22.5), 3.7, 0.2, CYAN, cls="neon", segs=24, rsegs=4)
    b.set_group("Zone_Beacon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.18), margin=1.02)


# ======================================================================================= Crystal Field
@model("Crystal_Spire", CAT_DECOR, "Crystal Field: a tall cyan crystal shard on a rock, 9 tall.")
def crystal_spire(b):
    rnd = random.Random(3)
    rock(b, (0, 0, 0.3), (2.2, 2.0, 1.0), "BasaltLight", rot=(0, 0, 20))
    rock(b, (1.3, -0.9, 0.2), (1.0, 0.9, 0.7), "Basalt", rot=(10, 0, 50))
    shard(b, (0, 0, 0.4), tilt(70, 6), 1.25, 9.0, "Crystal")
    shard(b, (0.9, 0.5, 0.3), tilt(30, 24), 0.75, 5.0, "CrystalDark")
    shard(b, (-0.9, 0.2, 0.3), tilt(170, 22), 0.6, 4.0, "Crystal")
    shard(b, (-0.3, -1.0, 0.3), tilt(260, 35), 0.45, 2.4, CYAN, cls="neon")
    shard(b, (0.6, -0.8, 0.3), tilt(300, 40), 0.4, 2.0, "CrystalDark")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Crystal_Cluster", CAT_DECOR, "Crystal Field: a low cluster of cyan crystals, 4 tall.")
def crystal_cluster(b):
    rnd = random.Random(5)
    rock(b, (0, 0, 0.2), (2.4, 2.1, 0.7), "Basalt", rot=(0, 0, 35))
    shard(b, (0, 0, 0.3), tilt(90, 8), 0.95, 4.2, "Crystal")
    crystal_ring(b, rnd, (0, 0), 6, 1.2, 0.6, 2.8, ("CrystalDark", "Crystal"), lean=(26, 48), z=0.35)
    shard(b, (1.6, -1.0, 0.2), tilt(320, 40), 0.35, 1.5, CYAN, cls="neon")
    shard(b, (-1.7, -0.6, 0.2), tilt(200, 45), 0.32, 1.3, CYAN, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Crystal_Arch", CAT_DECOR, "Crystal Field landmark: a natural rock arch crusted with cyan crystals, 16 tall. "
                                  "Players walk through it along Y (7 wide, 11 clear).")
def crystal_arch(b):
    rnd = random.Random(8)
    pts = []
    n = 14
    for i in range(n + 1):
        t = i / n
        a = math.pi * (1 - t)
        pts.append(Vector((math.cos(a) * 5.0, 0.2 * math.sin(3 * a), 0.4 + math.sin(a) * 12.4)))
    radii = [2.0 - 0.7 * math.sin(math.pi * i / n) for i in range(n + 1)]
    b.tube(pts, radii, "BasaltLight", sides=7, smooth=False, sx=1.0, sy=1.25)
    # feet: boulders
    for sx in (-1, 1):
        rock(b, (sx * 5.2, 0, 0.6), (2.4, 2.5, 1.4), "Basalt", rot=(0, 0, 30 * sx))
        rock(b, (sx * 6.0, -1.6, 0.4), (1.2, 1.1, 0.9), "BasaltDark", rot=(15, 0, 10))
        rock(b, (sx * 4.5, 1.9, 0.4), (1.1, 1.0, 0.8), "BasaltDark", rot=(0, 20, 40))
    K.moss(b, (-5.0, 0.4, 1.6), 1.2, seed=2, n=3)
    # crystals sprouting from the arch (outwards from its curve)
    for i in range(2, n - 1):
        p = pts[i]
        out = Vector((p.x, 0, p.z - 0.4)).normalized()
        for k in range(2 if i % 3 == 0 else 1):
            side = rnd.choice((-1, 1)) * rnd.uniform(0.3, 0.9)
            d = (out + Vector((0, side, 0))).normalized()
            base = p + out * (radii[i] * 0.55) + Vector((0, side * 0.6, 0))
            col = (CYAN if (i + k) % 4 == 0 else ("Crystal", "CrystalDark")[(i + k) % 2])
            shard(b, base, d, rnd.uniform(0.45, 0.8), rnd.uniform(2.0, 3.6), col, cls="neon" if col == CYAN else "paint")
    # big clusters at both feet
    for sx in (-1, 1):
        shard(b, (sx * 5.7, -0.8, 0.8), tilt(180 if sx < 0 else 0, 14), 1.1, 6.0, "Crystal")
        shard(b, (sx * 6.1, 0.8, 0.6), tilt(150 if sx < 0 else 30, 24), 0.7, 3.8, "CrystalDark")
        shard(b, (sx * 4.7, -1.9, 0.4), tilt(240 if sx < 0 else 300, 30), 0.5, 2.6, CYAN, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


# ========================================================================================== Goo Marsh
@model("Goo_Mangrove", CAT_DECOR, "Goo Marsh: a mangrove on stilt roots over a goo puddle, dripping glowing goo. "
                                  "9 tall.")
def goo_mangrove(b):
    rnd = random.Random(21)
    b.cyl((0, 0, 0), 2.7, 0.18, "OozeDark", segs=16)
    b.cyl((0, 0, 0.12), 2.3, 0.12, "Ooze", segs=16)
    K.tapered_trunk(b, [(0, 0, 2.6), (0.3, 0.1, 4.6), (-0.2, 0.2, 6.4), (0.1, 0, 7.6)], 0.75, 0.4,
                    color="TimberDark", sides=6)
    for i in range(6):                         # stilt roots
        a = math.radians(i * 60 + 15)
        foot = Vector((math.cos(a) * 2.3, math.sin(a) * 2.3, 0.0))
        knee = Vector((math.cos(a) * 1.8, math.sin(a) * 1.8, 2.4))
        top = Vector((math.cos(a) * 0.45, math.sin(a) * 0.45, 3.6))
        path = catmull([foot, knee, top], 3)
        b.tube(path, [0.28 - 0.08 * j / (len(path) - 1) for j in range(len(path))], "TimberDark", sides=6)
    for i in range(3):                         # branches
        a = math.radians(i * 120 + 40)
        end = Vector((math.cos(a) * 2.0, math.sin(a) * 2.0, 8.4))
        b.tube([Vector((0, 0, 6.8)), Vector((math.cos(a) * 1.2, math.sin(a) * 1.2, 7.8)), end], [0.32, 0.24, 0.14],
               "TimberDark", sides=6)
    K.canopy(b, (0, 0, 8.5), 2.05, colors=("OozeDark", "Ooze", "MossDark"), n=5, flat=0.6, seed=0.7)
    b.sphere((0.3, -0.2, 9.5), (1.3, 1.3, 0.8), "Ooze", segs=12, rings=7)
    # glowing goo drips under the canopy
    for i in range(7):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(1.0, 2.4)
        L = rnd.uniform(0.6, 1.6)
        p = Vector((math.cos(a) * r, math.sin(a) * r, 7.9))
        b.cyl(p - Vector((0, 0, L)), 0.1, L, "OozeLight", r2=0.18, segs=6)
        b.sphere(p - Vector((0, 0, L + 0.2)), (0.24, 0.24, 0.34), "NeonGreen", cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Goo_BubblePool", CAT_DECOR, "Goo Marsh: a flat goo pool in a ring of mossy stones with glowing bubbles. "
                                    "Mostly at ground level (under 1.5 tall).")
def goo_bubble_pool(b):
    rnd = random.Random(23)
    b.cyl((0, 0, 0), 2.45, 0.22, "OozeDark", segs=20)
    b.cyl((0, 0, 0.18), 2.1, 0.1, "Ooze", segs=20)
    for i in range(11):
        a = 2 * math.pi * i / 11 + rnd.uniform(-0.1, 0.1)
        s = rnd.uniform(0.45, 0.75)
        rock(b, (math.cos(a) * 2.28, math.sin(a) * 2.28, 0.18), (s, s * 0.85, s * 0.6),
             ("Basalt", "BasaltLight", "MossDark")[i % 3], rot=(rnd.uniform(0, 30), 0, rnd.uniform(0, 90)))
    for i, (x, y, r) in enumerate([(0.3, -0.4, 0.55), (-0.9, 0.5, 0.4), (1.0, 0.7, 0.32), (-0.4, -1.2, 0.28),
                                   (1.3, -0.9, 0.22), (-1.4, -0.4, 0.2)]):
        b.sphere((x, y, 0.26), (r, r, r * 0.85), "NeonGreen" if i % 2 == 0 else "NeonMint", cls="neon", segs=12, rings=8,
                 cut_below=0.25)
    b.torus((0.3, -0.4, 0.29), 0.9, 0.06, "OozeLight", segs=16, rsegs=4)
    K.moss(b, (-2.2, 1.6, 0.25), 0.7, seed=9, n=3)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.7))


@model("Goo_Stalk", CAT_DECOR, "Goo Marsh: three tall goo stalks with glowing bulbs, on a goo mound. 8 tall.")
def goo_stalk(b):
    rnd = random.Random(25)
    b.sphere((0, 0, 0), (1.9, 1.7, 0.8), "OozeDark", segs=14, rings=7, cut_below=0.0)
    b.sphere((0.4, -0.3, 0.25), (1.1, 1.0, 0.5), "Ooze", segs=12, rings=6, cut_below=0.0)
    for i, (az, h, lean) in enumerate([(80, 8.0, 6), (210, 6.0, 16), (330, 4.8, 22)]):
        a = math.radians(az)
        d = Vector((math.cos(a), math.sin(a), 0))
        base = d * 0.5 + Vector((0, 0, 0.5))
        top = d * (0.5 + math.sin(math.radians(lean)) * h) + Vector((0, 0, h))
        mid = base.lerp(top, 0.5) + Vector((-d.y, d.x, 0)) * 0.5
        path = catmull([base, mid, top], 4)
        b.tube(path, [0.32 - 0.14 * j / (len(path) - 1) for j in range(len(path))],
               ("OozeLight", "Ooze", "OozeLight")[i], sides=7)
        b.sphere(top + Vector((0, 0, 0.55)), (0.62, 0.62, 0.8), "OozeLight", segs=12, rings=8)
        b.sphere(top + Vector((0, 0, 0.62)), (0.45, 0.45, 0.6), "NeonGreen", cls="neon", segs=10, rings=6)
        # a leaf half way up
        lp = base.lerp(top, 0.35)
        b.sphere(lp + d * 0.55, (0.7, 0.28, 0.12), "Moss", rot=(0, -25, az), segs=10, rings=5)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


# ===================================================================================== Treasure Vault
@model("Vault_Column", CAT_DECOR, "Treasure Vault: a broken sandstone column with a gold band and a fallen drum. "
                                  "6 tall.")
def vault_column(b):
    b.box((0, 0, 0.4), (2.8, 2.8, 0.8), "SandstoneDark", bevel=0.2)
    b.box((0, 0, 0.95), (2.3, 2.3, 0.35), "Sandstone", bevel=0.12)
    b.cyl((0, 0, 1.1), 0.95, 4.2, "SandstoneLight", segs=12, bevel=0.1)
    b.cyl((0, 0, 2.2), 1.05, 0.35, "Aurum", segs=12, bevel=0.1)
    # broken top: a jagged slanted chunk
    b.cyl((0.05, 0, 5.15), 0.95, 0.9, "SandstoneLight", r2=0.75, segs=12, rot=(14, -8, 0))
    rock(b, (0.3, -0.2, 6.0), (0.6, 0.5, 0.35), "SandstoneLight", rot=(20, 10, 0))
    # fallen drum lying beside it
    b.cyl((0.9, -1.75, 0.82), 0.85, 1.5, "SandstoneLight", segs=12, rot=(0, 90, -12), bevel=0.08)
    b.cyl((1.6, -1.9, 0.82), 0.88, 0.25, "Aurum", segs=12, rot=(0, 90, -12))
    rock(b, (-1.6, 1.3, 0.25), (0.55, 0.45, 0.35), "Sandstone", rot=(10, 0, 30))
    # rune on the base front
    b.box((0, -1.42, 0.45), (0.9, 0.08, 0.3), "NeonGold", cls="neon", bevel=0.03)
    K.vine(b, [(0.7, -0.6, 1.2), (0.95, -0.2, 2.6), (0.7, 0.6, 3.8), (-0.2, 0.95, 4.6)], r=0.12, pods=2, pod_r=0.2,
           pod_color="NeonGold")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Vault_GoldHeap", CAT_DECOR, "Treasure Vault: a heap of gold coins with a goblet and a gem. 3 tall.")
def vault_gold_heap(b):
    rnd = random.Random(31)
    b.sphere((0, 0, 0), (2.4, 2.1, 1.5), "GoldDark", segs=16, rings=8, cut_below=0.0)
    b.sphere((0.4, -0.3, 0.6), (1.5, 1.3, 1.2), "Gold", segs=14, rings=8, cut_below=0.0)
    b.sphere((-1.1, 0.6, 0.2), (1.0, 0.9, 0.7), "Gold", segs=12, rings=6, cut_below=0.0)
    for i in range(18):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0.4, 2.6)
        z = max(0.05, 1.6 * (1 - (r / 2.6) ** 2)) + 0.05
        b.cyl((math.cos(a) * r, math.sin(a) * r, z), 0.32, 0.1, ("GoldLight", "Gold")[i % 2], segs=10,
              rot=(rnd.uniform(-35, 35), rnd.uniform(-35, 35), 0))
    # goblet
    prof = [(0.0, 0.0), (0.42, 0.0), (0.42, 0.1), (0.12, 0.2), (0.1, 0.7), (0.32, 0.85), (0.45, 1.25), (0.38, 1.3),
            (0.0, 1.05)]
    b.lathe(prof, "Aurum", loc=(0.5, -0.3, 1.55), segs=12, rot=(0, 10, 0))
    b.ico((-0.7, -0.7, 1.35), 0.32, "NeonMagenta", subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Vault_Idol", CAT_DECOR, "Treasure Vault landmark: a big abstract sandstone mask on a stepped plinth, gold "
                                "crest and glowing gold eyes. About 14 tall.")
def vault_idol(b):
    # stepped plinth
    b.box((0, 0, 0.5), (11.0, 8.0, 1.0), "SandstoneDark", bevel=0.25)
    b.box((0, 0.4, 1.45), (9.0, 6.4, 0.9), "Sandstone", bevel=0.22)
    b.box((0, 0.8, 2.25), (7.2, 4.6, 0.7), "SandstoneDark", bevel=0.2)
    b.box((0, -3.0, 1.45), (3.8, 2.0, 0.9), "Sandstone", bevel=0.2)       # a step up front
    z0 = 2.6
    # the mask: a rounded slab standing up
    face = rounded_rect_poly(6.4, 8.4, 2.4)
    b.extrude(face, 2.4, "SandstoneLight", loc=(0, 0.6, z0 + 4.2), rot=XZ_TO_WORLD, bevel=0.3)
    b.extrude(rounded_rect_poly(5.2, 7.0, 1.9), 0.4, "Sandstone", loc=(0, -0.7, z0 + 4.0), rot=XZ_TO_WORLD, bevel=0.1)
    # brow ridge, nose block, mouth slot
    b.box((0, -1.0, z0 + 5.6), (5.4, 0.9, 0.8), "SandstoneDark", bevel=0.25)
    b.extrude([(-0.55, 0.0), (0.55, 0.0), (0.35, 2.4), (-0.35, 2.4)], 1.0, "SandstoneLight", loc=(0, -1.1, z0 + 2.7),
              rot=XZ_TO_WORLD, bevel=0.12)
    b.box((0, -1.0, z0 + 1.6), (2.8, 0.7, 0.55), "SandstoneDark", bevel=0.2)
    b.box((0, -1.32, z0 + 1.6), (2.2, 0.1, 0.22), "AurumDark", bevel=0.04)
    # cheek bands in gold
    for sx in (-1, 1):
        b.box((sx * 2.3, -1.0, z0 + 3.4), (0.6, 0.5, 2.2), "Aurum", bevel=0.15)
        # ear plates
        b.extrude(rounded_rect_poly(1.4, 3.6, 0.6), 1.0, "Sandstone", loc=(sx * 3.7, 0.6, z0 + 4.0),
                  rot=XZ_TO_WORLD, bevel=0.15)
        b.cyl((sx * 3.7, 0.0, z0 + 3.0), 0.45, 0.4, "Aurum", rot=(90, 0, 0), segs=12)
    # glowing eyes: slanted almonds
    for sx in (-1, 1):
        b.sphere((sx * 1.35, -1.05, z0 + 4.7), (0.85, 0.3, 0.42), "NeonGold", rot=(0, sx * -12, 0), cls="neon",
                 segs=14, rings=8)
        b.box((sx * 1.35, -0.9, z0 + 4.7), (2.0, 0.3, 1.1), "SandstoneDark", rot=(0, sx * -12, 0), bevel=0.2)
    # crest: a half-ring fan of rounded gold blades behind the head
    for i in range(7):
        ang = -60 + 20 * i
        a = math.radians(90 + ang)
        d = Vector((math.cos(a), 0, math.sin(a)))
        base = Vector((0, 1.4, z0 + 6.4))
        blade = rounded_rect_poly(1.1, 3.2, 0.5)
        b.extrude(blade, 0.4, "Aurum" if i % 2 == 0 else "AurumDark",
                  loc=base + d * 3.4, rot=XZ_TO_WORLD @ Matrix.Rotation(-math.radians(ang), 3, "Z"), bevel=0.1)
    b.cyl((0, 1.6, z0 + 9.3), 0.6, 0.6, "Aurum", rot=(90, 0, 0), segs=12)
    b.ico((0, 1.15, z0 + 9.3), 0.42, "NeonGold", subdiv=1, cls="neon")
    K.moss(b, (-3.8, -2.6, 1.0), 1.0, seed=4, n=3)
    K.moss(b, (4.0, 2.4, 1.9), 0.8, seed=8, n=3)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.22))


# ======================================================================================== Frozen Mine
@model("Frost_IcePine", CAT_DECOR, "Frozen Mine: a frosted pine with snow caps and icicles. 9 tall.")
def frost_ice_pine(b):
    b.sphere((0, 0, 0), (2.0, 1.8, 0.55), "Snow", segs=14, rings=6, cut_below=0.0)
    b.cyl((0, 0, 0.2), 0.42, 2.4, "TimberDark", r2=0.32, segs=8)
    tiers = [(2.1, 1.6, 2.8), (1.7, 3.3, 2.5), (1.25, 4.9, 2.3), (0.8, 6.4, 2.4)]
    for i, (r, z, h) in enumerate(tiers):
        b.cone((0, 0, z), r * 1.15, h, ("FrostDark", "Frost")[i % 2], segs=8, rot=(0, 0, i * 22))
        b.cyl((0, 0, z + h * 0.35), r * 0.78, h * 0.18, "Snow", r2=r * 0.55, segs=8, rot=(0, 0, i * 22 + 11))
        # icicles under each tier's rim
        for k in range(4):
            a = math.radians(k * 90 + i * 40)
            p = Vector((math.cos(a) * r * 1.02, math.sin(a) * r * 1.02, z + 0.05))
            b.cone(p - Vector((0, 0, 0.55)), 0.12, 0.6, "Ice", segs=4, rot=(180, 0, 0))
    b.cone((0, 0, 8.6), 0.3, 0.8, "Snow", segs=6)
    b.ico((0.9, -1.1, 0.25), 0.3, "NeonBlue", subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Frost_IceSpire", CAT_DECOR, "Frozen Mine: a slim, pale ice spire with snow drifts at its foot. 8 tall.")
def frost_ice_spire(b):
    rnd = random.Random(41)
    b.sphere((0, 0, 0), (2.2, 1.9, 0.6), "Snow", segs=14, rings=6, cut_below=0.0)
    rock(b, (-1.0, 0.8, 0.3), (1.0, 0.9, 0.7), "FrostDark", rot=(0, 0, 20))
    shard(b, (0, 0, 0.2), tilt(100, 4), 0.8, 8.2, "Ice", sides=5, tip=0.42)
    shard(b, (0.6, -0.3, 0.2), tilt(330, 16), 0.55, 5.4, "IceBlue", sides=5, tip=0.42)
    shard(b, (-0.5, -0.5, 0.2), tilt(220, 20), 0.5, 4.2, "Ice", sides=5, tip=0.42)
    shard(b, (0.2, 0.7, 0.2), tilt(80, 26), 0.42, 3.4, "IceBlue", sides=5, tip=0.42)
    shard(b, (1.1, 0.4, 0.1), tilt(10, 48), 0.3, 1.6, "NeonBlue", sides=5, cls="neon")
    b.sphere((0.8, -0.9, 0.0), (0.8, 0.6, 0.35), "Snow", segs=10, rings=5, cut_below=0.0)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Frost_MineCart", CAT_DECOR, "Frozen Mine: an old mine cart on a short piece of track, loaded with ore and "
                                    "ice crystals. 3.5 tall, track along Y.")
def frost_mine_cart(b):
    for y in (-2.4, -0.8, 0.8, 2.4):            # sleepers
        b.box((0, y, 0.12), (2.6, 0.5, 0.24), "TimberDark", bevel=0.06)
    for sx in (-1, 1):                          # rails
        b.box((sx * 0.85, 0, 0.34), (0.18, 6.0, 0.22), "SteelDark", bevel=0.04)
    # cart body: a tapered tub
    tub = [(-1.0, 0.0), (1.0, 0.0), (1.25, 1.6), (-1.25, 1.6)]
    b.extrude(tub, 3.0, "Rust", loc=(0, 0, 0.95), rot=XZ_TO_WORLD, bevel=0.12)
    b.box((0, 0, 2.62), (2.7, 3.2, 0.18), "SteelDark", bevel=0.06)     # rim
    for y in (-1.0, 1.0):
        b.box((0, y, 1.75), (2.45, 0.14, 1.5), "SteelDark", bevel=0.04)
    # wheels
    for sx in (-1, 1):
        for y in (-0.95, 0.95):
            b.cyl((sx * 1.0, y, 0.75), 0.42, 0.22, "Graphite", rot=(0, 90, 0), segs=10, bevel=0.06)
            b.cyl((sx * 1.12, y, 0.75), 0.18, 0.08, "SteelDark", rot=(0, 90, 0), segs=8)
    b.box((0, 0, 0.82), (1.6, 2.4, 0.3), "Graphite", bevel=0.08)
    # ore load
    rnd = random.Random(43)
    for i in range(6):
        s = rnd.uniform(0.45, 0.7)
        rock(b, (rnd.uniform(-0.7, 0.7), rnd.uniform(-1.0, 1.0), 2.65), (s, s, s * 0.75),
             ("BasaltLight", "Basalt")[i % 2], rot=(rnd.uniform(0, 40), 0, rnd.uniform(0, 90)))
    shard(b, (0.2, 0.2, 2.6), tilt(40, 10), 0.4, 1.4, "IceBlue", sides=5)
    shard(b, (-0.4, -0.6, 2.6), tilt(220, 24), 0.32, 1.1, "Ice", sides=5)
    b.ico((0.5, -0.7, 3.05), 0.26, CYAN, subdiv=1, cls="neon")
    b.sphere((1.6, 1.8, 0.0), (0.8, 0.7, 0.3), "Snow", segs=10, rings=5, cut_below=0.0)
    b.meta["render"] = dict(view=(0.9, -1.0, 0.45))


# ======================================================================================== Cosmic Rift
@model("Rift_Monolith", CAT_DECOR, "Cosmic Rift landmark: a tall dark monolith with glowing rune lines and a "
                                   "floating rune ring around it. 16 tall.")
def rift_monolith(b):
    rnd = random.Random(51)
    # shattered base
    b.cyl((0, 0, 0), 5.6, 0.6, "BasaltDark", segs=8, bevel=0.2)
    b.cyl((0, 0, 0.5), 4.2, 0.6, "ObsidianLight", segs=8, bevel=0.2, rot=(0, 0, 22.5))
    for i in range(7):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(4.6, 6.6)
        s = rnd.uniform(0.7, 1.3)
        rock(b, (math.cos(a) * rr, math.sin(a) * rr, 0.3), (s, s * 0.9, s * 0.7), ("Obsidian", "BasaltDark")[i % 2],
             rot=(rnd.uniform(0, 40), 0, rnd.uniform(0, 90)))
    # the monolith: a tapering slab with a chamfered point
    prof = [(-1.7, 0.0), (1.7, 0.0), (1.35, 12.2), (0.0, 14.2), (-1.35, 12.2)]
    b.extrude(prof, 1.6, "Obsidian", loc=(0, 0, 1.0), rot=XZ_TO_WORLD, bevel=0.2)
    b.extrude([(-1.2, 0.0), (1.2, 0.0), (0.95, 10.8), (0.0, 12.4), (-0.95, 10.8)], 0.2, "ObsidianLight",
              loc=(0, -0.82, 1.2), rot=XZ_TO_WORLD)
    # rune lines on the front: short glyph-like bars
    for i, (x, z, w, h) in enumerate([(0, 2.2, 1.2, 0.16), (-0.4, 3.2, 0.16, 1.0), (0.4, 3.4, 0.16, 0.6),
                                      (0, 4.6, 0.9, 0.16), (0, 5.8, 0.16, 1.4), (-0.45, 7.4, 0.7, 0.16),
                                      (0.35, 8.1, 0.16, 0.9), (0, 9.4, 1.0, 0.16), (0, 10.6, 0.16, 0.9)]):
        b.box((x, -0.95, 1.2 + z), (w, 0.08, h), "NeonPurple", cls="neon", bevel=0.03)
    # floating rune ring (tilted), with rune blocks
    R = 3.4
    ring_rot = Matrix.Rotation(math.radians(14), 3, "X") @ Matrix.Rotation(math.radians(8), 3, "Y")
    b.torus((0, 0, 9.0), R, 0.2, "NebulaLight", rot=ring_rot, segs=36, rsegs=6)
    for i in range(8):
        a = 2 * math.pi * i / 8
        p = ring_rot @ Vector((math.cos(a) * R, math.sin(a) * R, 0)) + Vector((0, 0, 9.0))
        b.box(p, (0.5, 0.5, 0.5), "NeonMagenta" if i % 2 else "Nebula", rot=ring_rot @ Matrix.Rotation(a, 3, "Z"),
              cls="neon" if i % 2 else "paint", bevel=0.08)
    # floating shards near the top
    for i, (x, y, z) in enumerate([(2.6, -0.8, 12.6), (-2.4, 0.6, 13.4), (0.8, 1.6, 15.0)]):
        b.crystal((x, y, z), 0.32, 1.2, "NebulaLight", rot=(rnd.uniform(-30, 30), rnd.uniform(-30, 30), 0), sides=4)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Rift_FloatRock", CAT_DECOR, "Cosmic Rift: a rock floating 4 studs up over a small shard, tied to it by a "
                                    "glow beam. 8 tall.")
def rift_float_rock(b):
    rnd = random.Random(53)
    # base shard on the ground
    rock(b, (0, 0, 0.25), (1.6, 1.4, 0.6), "BasaltDark", rot=(0, 0, 15))
    shard(b, (0, 0, 0.3), (0, 0, 1), 0.55, 1.9, "NebulaLight", sides=5)
    shard(b, (0.7, -0.3, 0.2), tilt(330, 30), 0.35, 1.1, "Abyss", sides=5)
    shard(b, (-0.6, 0.4, 0.2), tilt(150, 34), 0.3, 0.9, "NebulaLight", sides=5)
    # glow beam up to the rock
    for z0, z1 in ((2.3, 2.75), (3.0, 3.35), (3.55, 3.8)):
        b.cyl((0, 0, z0), 0.06, z1 - z0, "NeonPurple", cls="neon", segs=5)
    b.torus((0, 0, 2.95), 0.45, 0.045, "NeonPurple", cls="neon", segs=12, rsegs=4)
    b.torus((0, 0, 3.75), 0.32, 0.04, "NeonPurple", cls="neon", segs=12, rsegs=4)
    # the floating rock: a lumpy top, an upside-down spike under it, a little growth on top
    rock(b, (0, 0, 5.75), (1.75, 1.55, 0.85), "Abyss", rot=(0, 0, 12))
    rock(b, (0.6, -0.3, 6.1), (0.9, 0.8, 0.6), "AbyssLight", rot=(20, 0, 40))
    b.cyl((0, 0, 4.05), 0.05, 1.5, "AbyssDark", r2=1.3, segs=5, rot=(0, 0, 20))
    K.moss(b, (-0.3, 0.2, 6.35), 0.8, color="AbyssLight", seed=2, n=3)
    for i in range(3):
        a = math.radians(i * 120 + 30)
        p = Vector((math.cos(a) * 0.8, math.sin(a) * 0.8, 6.3))
        b.tube([p, p + Vector((0.1, 0, 0.6)), p + Vector((0.2, 0.1, 1.1))], [0.08, 0.06, 0.04], "AbyssLight", sides=5)
        b.sphere(p + Vector((0.2, 0.1, 1.25)), 0.18, "NeonMagenta", cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Rift_StarPlant", CAT_DECOR, "Cosmic Rift: an alien plant of curling purple stems with glowing bulbs. "
                                    "5 tall.")
def rift_star_plant(b):
    rnd = random.Random(57)
    b.sphere((0, 0, 0), (1.4, 1.3, 0.55), "AbyssDark", segs=12, rings=6, cut_below=0.0)
    for i in range(5):
        az = i * 72 + rnd.uniform(-12, 12)
        a = math.radians(az)
        d = Vector((math.cos(a), math.sin(a), 0))
        h = rnd.uniform(2.8, 5.0)
        p0 = d * 0.3 + Vector((0, 0, 0.3))
        p1 = d * 0.9 + Vector((0, 0, h * 0.5))
        p2 = d * 1.7 + Vector((0, 0, h * 0.9))
        p3 = d * 1.4 + Vector((0, 0, h))            # the tip curls back
        path = catmull([p0, p1, p2, p3], 4)
        b.tube(path, [0.22 - 0.14 * j / (len(path) - 1) for j in range(len(path))], ("Abyss", "AbyssLight")[i % 2],
               sides=6)
        b.sphere(p3 + Vector((0, 0, -0.1)), 0.34, ("NeonMagenta", "NeonCyan")[i % 2] if i % 3 else "NeonMagenta",
                 cls="neon", segs=10, rings=6)
        # a curled leaf low on the stem
        lp = path[len(path) // 3]
        b.sphere(lp + d * 0.4, (0.55, 0.22, 0.1), "NebulaLight", rot=(0, -30, az), segs=8, rings=5)
    b.sphere((0, 0, 0.55), 0.3, "NeonMagenta", cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


# ======================================================================================= Chest Island
@model("Chest_Torch", CAT_DECOR, "Chest Island: a brass brazier on a graphite post with a magenta flame. 6 tall.")
def chest_torch(b):
    b.box((0, 0, 0.3), (1.8, 1.8, 0.6), "GraphiteDark", bevel=0.15)
    b.box((0, 0, 0.66), (1.4, 1.4, 0.15), "Brass", bevel=0.05)
    b.cyl((0, 0, 0.7), 0.42, 3.4, "Graphite", r2=0.34, segs=8, bevel=0.08)
    b.cyl((0, 0, 2.0), 0.48, 0.25, "Brass", segs=8)
    prof = [(0.0, 0.0), (0.35, 0.0), (0.4, 0.2), (1.0, 0.75), (1.05, 0.95), (0.9, 0.95), (0.3, 0.45), (0.0, 0.45)]
    b.lathe(prof, "Brass", loc=(0, 0, 4.0), segs=12)
    b.torus((0, 0, 4.92), 0.98, 0.07, "BrassDark", segs=16, rsegs=4)
    # flame: magenta outer, gold core
    b.sphere((0, 0, 5.1), (0.72, 0.72, 0.45), "NeonMagenta", cls="neon", segs=10, rings=6)
    for i, (az, lean, h, r) in enumerate([(0, 4, 1.7, 0.42), (100, 24, 1.15, 0.32), (220, 22, 1.3, 0.34),
                                          (320, 26, 0.95, 0.28)]):
        d = tilt(az, lean)
        a = math.radians(az)
        base = Vector((math.cos(a) * (0.0 if i == 0 else 0.35), math.sin(a) * (0.0 if i == 0 else 0.35), 5.1))
        b.sphere(base + d * (h * 0.32), (r, r, r * 1.15), "NeonMagenta", cls="neon", segs=8, rings=6)
        b.cone(base + d * (h * 0.3), r * 0.95, h * 0.75, "NeonMagenta", cls="neon", segs=8, rot=align(d))
    b.sphere((0, 0, 5.35), (0.32, 0.32, 0.5), "NeonGold", cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.3))


@model("Chest_Banner", CAT_DECOR, "Chest Island: a magenta cloth banner with a gold border and key emblem, on a "
                                  "graphite pole. 9 tall.")
def chest_banner(b):
    b.box((0, 0, 0.25), (1.6, 1.6, 0.5), "GraphiteDark", bevel=0.15)
    b.cyl((0, 0, 0.45), 0.2, 8.4, "Graphite", segs=8)
    b.sphere((0, 0, 9.0), 0.32, "Brass", segs=10, rings=6)
    b.cone((0, 0, 9.2), 0.18, 0.6, "Brass", segs=6)
    # crossbar
    b.cyl((-1.5, 0, 8.4), 0.12, 3.0, "BrassDark", rot=(0, 90, 0), segs=8)
    for x in (-1.5, 1.5):
        b.sphere((x, 0, 8.4), 0.18, "Brass", segs=8, rings=5)
    # cloth: a swallowtail banner in the XZ plane, just in front of the pole
    cloth = [(-1.3, 0.0), (1.3, 0.0), (1.3, -4.6), (0.0, -3.7), (-1.3, -4.6)]
    b.extrude(cloth, 0.12, "Magenta", loc=(0, -0.3, 8.3), rot=XZ_TO_WORLD, bevel=0.03)
    for x in (-1.2, 1.2):                                   # gold side borders
        b.box((x, -0.38, 6.0), (0.16, 0.06, 4.5), "Aurum", bevel=0.02)
    b.box((0, -0.38, 8.2), (2.6, 0.06, 0.18), "Aurum", bevel=0.02)
    # emblem: a key-ring disc with a key bit
    b.extrude(circle_poly(0.62, 16), 0.08, "Aurum", loc=(0, -0.4, 6.6), rot=XZ_TO_WORLD)
    b.extrude(circle_poly(0.32, 12), 0.1, "Velvet", loc=(0, -0.42, 6.6), rot=XZ_TO_WORLD)
    b.box((0, -0.42, 5.6), (0.18, 0.08, 1.4), "Aurum", bevel=0.02)
    b.box((0.22, -0.42, 5.1), (0.3, 0.08, 0.16), "Aurum", bevel=0.02)
    b.box((0.18, -0.42, 5.4), (0.24, 0.08, 0.14), "Aurum", bevel=0.02)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.25))


@model("Chest_Ring", CAT_DECOR, "Chest Island: one straight segment of the low arena wall around the Mega Chest, "
                                "10 x 2, 3 tall. The layout sets 12 of them around a circle.")
def chest_ring(b):
    b.box((0, 0, 0.25), (10.0, 1.9, 0.5), "SlabDark", bevel=0.15)
    b.box((0, 0, 1.35), (8.6, 1.3, 1.8), "Graphite", bevel=0.2)
    for sy in (-1, 1):
        b.box((0, sy * 0.67, 1.35), (7.0, 0.1, 1.1), "AbyssDark", bevel=0.04)
    b.box((0, 0, 2.32), (8.8, 1.5, 0.22), "Brass", bevel=0.06)
    K.glow_strip(b, (-4.1, -0.77, 0.75), (4.1, -0.77, 0.75), 0.12, "NeonMagenta")
    for sx in (-1, 1):                       # chunky end caps
        x = sx * 4.25
        b.box((x, 0, 1.5), (1.5, 1.9, 3.0), "GraphiteDark", bevel=0.25)
        b.box((x, 0, 3.12), (1.7, 2.1, 0.3), "Brass", bevel=0.1)
        b.ico((x, 0, 3.45), 0.32, "NeonGold", subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.45, -1.0, 0.4))


# ========================================================================================= breakables
@model("Smash_Crystal", CAT_SMASH, "Breakable (Crystal Field): a cyan crystal cluster on a rock. 3.5 tall.")
def smash_crystal(b):
    rnd = random.Random(61)
    rock(b, (0, 0, 0.25), (1.8, 1.6, 0.6), "Basalt", rot=(0, 0, 25))
    shard(b, (0, 0, 0.3), tilt(90, 6), 0.75, 3.5, "Crystal")
    shard(b, (0.6, -0.3, 0.25), tilt(330, 28), 0.5, 2.4, "CrystalDark")
    shard(b, (-0.6, -0.2, 0.25), tilt(210, 30), 0.48, 2.2, "Crystal")
    shard(b, (0.1, 0.7, 0.25), tilt(95, 32), 0.45, 2.0, "CrystalDark")
    shard(b, (-0.2, -0.75, 0.2), tilt(270, 42), 0.3, 1.2, CYAN, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Smash_BigCrystal", CAT_SMASH, "Breakable (Crystal Field): a big crystal cluster. 6 tall.")
def smash_big_crystal(b):
    rnd = random.Random(63)
    rock(b, (0, 0, 0.35), (2.4, 2.2, 0.9), "BasaltDark", rot=(0, 0, 10))
    rock(b, (-1.3, 0.9, 0.3), (1.0, 0.9, 0.7), "Basalt", rot=(10, 0, 30))
    K.moss(b, (-1.2, 1.0, 0.85), 0.6, seed=3, n=3)
    shard(b, (-0.45, 0.1, 0.5), tilt(160, 9), 1.15, 6.4, "CrystalDark")
    shard(b, (0.55, -0.1, 0.5), tilt(10, 15), 1.0, 5.2, "Crystal")
    crystal_ring(b, rnd, (0, 0), 6, 1.25, 0.6, 3.0, ("Crystal", "CrystalDark"), lean=(30, 48), z=0.5)
    shard(b, (0.2, -1.3, 0.3), tilt(280, 40), 0.4, 1.8, CYAN, cls="neon")
    shard(b, (1.4, 0.6, 0.3), tilt(20, 44), 0.34, 1.5, CYAN, cls="neon")
    shard(b, (-1.4, -0.6, 0.3), tilt(200, 46), 0.3, 1.3, CYAN, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("Smash_GooPod", CAT_SMASH, "Breakable (Goo Marsh): a veined goo pod on a puddle, glowing spots. 3.5 tall.")
def smash_goo_pod(b):
    b.cyl((0, 0, 0), 1.9, 0.16, "OozeDark", segs=14)
    b.sphere((0, 0, 1.55), (1.25, 1.2, 1.7), "OozeLight", segs=16, rings=10, cut_below=0.1)
    b.sphere((0, 0, 0.35), (1.4, 1.35, 0.5), "Ooze", segs=14, rings=6, cut_below=0.1)
    for i in range(4):                       # veins
        a = math.radians(i * 90 + 20)
        pts = []
        for k in range(6):
            t = k / 5
            ang = math.pi * (0.92 - 0.8 * t)
            r = math.sin(ang)
            pts.append(Vector((math.cos(a) * r * 1.27, math.sin(a) * r * 1.22, 1.55 + math.cos(ang) * 1.72)))
        b.tube(pts, 0.09, "Ooze", sides=5)
    b.cone((0, 0, 3.15), 0.35, 0.5, "Ooze", segs=8)
    for x, y, z in [(0.6, -1.0, 1.9), (-0.7, -0.95, 1.3), (0.15, -1.15, 0.9), (1.1, -0.2, 1.5)]:
        b.sphere((x, y, z), 0.2, "NeonGreen", cls="neon", segs=8, rings=5)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Smash_GooMound", CAT_SMASH, "Breakable (Goo Marsh): a big goo mound with three pods. 4.5 tall.")
def smash_goo_mound(b):
    b.sphere((0, 0, 0), (2.4, 2.2, 1.7), "OozeDark", segs=16, rings=8, cut_below=0.0)
    b.sphere((-0.6, 0.4, 0.8), (1.5, 1.4, 1.4), "Ooze", segs=14, rings=8, cut_below=0.0)
    for (x, y, z, s) in [(0.3, -0.2, 2.2, 1.0), (-1.2, -0.7, 1.2, 0.75), (1.3, -0.9, 0.9, 0.7)]:
        b.sphere((x, y, z + s * 0.6), (s * 0.75, s * 0.72, s * 1.05), "OozeLight", segs=12, rings=8)
        b.sphere((x, y - s * 0.5, z + s * 0.75), s * 0.2, "NeonGreen", cls="neon", segs=8, rings=5)
    b.cone((0.3, -0.2, 3.7), 0.25, 0.5, "Ooze", segs=6)
    b.sphere((1.6, 1.2, 0.0), (0.6, 0.5, 0.35), "OozeLight", segs=10, rings=5, cut_below=0.0)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Smash_CoinPile", CAT_SMASH, "Breakable (Treasure Vault): a pile of gold coins with a glinting coin. 3 tall.")
def smash_coin_pile(b):
    rnd = random.Random(65)
    b.sphere((0, 0, 0), (2.0, 1.8, 1.4), "GoldDark", segs=14, rings=7, cut_below=0.0)
    b.sphere((0.2, -0.2, 0.7), (1.3, 1.2, 1.25), "Gold", segs=12, rings=7, cut_below=0.0)
    for i in range(12):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0.3, 2.0)
        z = max(0.05, 1.5 * (1 - (r / 2.0) ** 2)) + 0.05
        b.cyl((math.cos(a) * r, math.sin(a) * r, z), 0.32, 0.1, ("GoldLight", "Gold")[i % 2], segs=10,
              rot=(rnd.uniform(-30, 30), rnd.uniform(-30, 30), 0))
    b.cyl((0.1, -0.6, 2.0), 0.42, 0.12, "NeonGold", cls="neon", segs=12, rot=(70, 0, 15))
    b.meta["render"] = dict(view=(0.55, -1.0, 0.45))


@model("Smash_VaultChest", CAT_SMASH, "Breakable (Treasure Vault): a small timber chest with gold bands and a "
                                      "glowing keyhole, on spilled coins. 3 tall.")
def smash_vault_chest(b):
    b.box((0, 0, 0.85), (3.0, 2.0, 1.5), "Timber", bevel=0.15)
    b.cyl((-1.45, 0, 1.6), 1.0, 2.9, "TimberDark", rot=(0, 90, 0), segs=12)
    b.box((0, 0, 1.6), (2.9, 2.0, 0.1), "TimberDark", bevel=0.0)
    for x in (-1.0, 1.0):                    # bands
        b.box((x, 0, 0.85), (0.3, 2.08, 1.56), "Aurum", bevel=0.06)
        b.cyl((x - 0.16, 0, 1.6), 1.05, 0.32, "Aurum", rot=(0, 90, 0), segs=12)
    for sx in (-1, 1):                       # corners
        for sy in (-1, 1):
            b.box((sx * 1.42, sy * 0.92, 0.85), (0.3, 0.3, 1.6), "AurumDark", bevel=0.06)
    b.box((0, -1.04, 1.4), (0.8, 0.14, 0.9), "Aurum", bevel=0.08)
    b.box((0, -1.12, 1.35), (0.18, 0.06, 0.4), "NeonGold", cls="neon", bevel=0.02)
    for (x, y) in [(1.7, -0.9), (-1.6, -1.1), (0.4, -1.4)]:
        b.cyl((x, y, 0.0), 0.3, 0.1, "Gold", segs=10)
    b.meta["render"] = dict(view=(0.6, -1.0, 0.45))


@model("Smash_IceShard", CAT_SMASH, "Breakable (Frozen Mine): angular ice shards on a snow drift. 4.5 tall.")
def smash_ice_shard(b):
    b.sphere((0, 0, 0), (1.9, 1.7, 0.5), "Snow", segs=12, rings=6, cut_below=0.0)
    shard(b, (0, 0, 0.1), tilt(60, 14), 0.85, 4.6, "Ice", sides=4, tip=0.45)
    shard(b, (0.5, -0.4, 0.1), tilt(320, 32), 0.6, 3.2, "IceBlue", sides=4, tip=0.45)
    shard(b, (-0.6, -0.1, 0.1), tilt(190, 36), 0.55, 2.8, "Ice", sides=4, tip=0.45)
    shard(b, (0.1, 0.6, 0.1), tilt(110, 40), 0.5, 2.2, "IceBlue", sides=4, tip=0.45)
    shard(b, (-0.1, -0.6, 0.05), tilt(260, 50), 0.3, 1.3, "NeonBlue", sides=4, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Smash_FrostGeode", CAT_SMASH, "Breakable (Frozen Mine): a frosted rock geode cracked open at the front, ice "
                                      "crystals showing inside. 3.5 tall.")
def smash_frost_geode(b):
    rock(b, (0, 0.15, 1.5), (1.95, 1.8, 1.55), "FrostDark", rot=(0, 0, 18))
    b.sphere((0, 0.2, 2.75), (1.2, 1.1, 0.4), "Snow", segs=10, rings=5, cut_below=2.6)
    # the cracked front: a dark hollow with crystals pointing out
    b.sphere((0, -1.3, 1.45), (1.25, 0.5, 1.05), "BasaltDark", segs=12, rings=6)
    for (x, z, az, lean, s, col) in [(0, 1.4, 270, 70, 0.42, "Ice"), (-0.55, 1.75, 240, 60, 0.32, "IceBlue"),
                                     (0.55, 1.1, 300, 62, 0.34, "IceBlue"), (0.45, 1.85, 285, 55, 0.28, "Ice"),
                                     (-0.5, 1.05, 255, 66, 0.3, "Ice")]:
        shard(b, (x, -1.25, z), tilt(az, lean), s, 1.3 + s, col, sides=5)
    b.ico((0.0, -1.55, 1.45), 0.22, CYAN, subdiv=1, cls="neon")
    b.ico((-0.35, -1.5, 1.85), 0.14, CYAN, subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.45, -1.0, 0.35))


@model("Smash_StarShard", CAT_SMASH, "Breakable (Cosmic Rift): a deep-blue cosmic shard (a twisted bipyramid) with "
                                     "small satellite shards and glowing chips. 5 tall.")
def smash_star_shard(b):
    rock(b, (0, 0, 0.25), (1.5, 1.4, 0.55), "StarwhaleDark", rot=(0, 0, 30))
    prof = [(0.0, 0.0), (0.95, 1.6), (0.8, 3.0), (0.0, 4.9)]
    b.lathe(prof, "StarwhaleLight", loc=(0, 0, 0.4), segs=4, smooth=False, rot=(4, 6, 20))
    prof2 = [(0.0, 0.0), (0.6, 1.0), (0.5, 1.8), (0.0, 2.8)]
    b.lathe(prof2, "Starwhale", loc=(0.05, 0, 1.6), segs=4, smooth=False, rot=(0, 0, 65), scale=(1.15, 1.15, 1.0))
    for (x, y, z, s) in [(1.2, -0.5, 0.4, 0.35), (-1.1, -0.4, 0.35, 0.3), (0.2, 1.1, 0.35, 0.28)]:
        b.crystal((x, y, z), s, s * 3.2, "RoyalLight", rot=align(tilt(math.degrees(math.atan2(y, x)), 28)), sides=4)
    for (x, y, z) in [(0.35, -0.75, 2.4), (-0.3, -0.7, 3.3), (0.2, -0.55, 1.4)]:
        b.ico((x, y, z), 0.14, "NeonMagenta", subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))


@model("Smash_VoidGeode", CAT_SMASH, "Breakable (Cosmic Rift): a dark obsidian geode split in two, purple crystals "
                                     "bursting up from the cleft. 4 tall.")
def smash_void_geode(b):
    for sx in (-1, 1):                         # two halves leaning apart
        rock(b, (sx * 0.85, 0, 1.15), (1.15, 1.6, 1.3), "Obsidian", rot=(0, sx * 14, 10 * sx))
    rock(b, (0, 0, 0.3), (1.6, 1.5, 0.45), "ObsidianLight", rot=(0, 0, 40))
    for (x, y, az, lean, s, h, col) in [(0, 0, 90, 4, 0.5, 3.6, "NebulaLight"), (0.1, -0.6, 270, 22, 0.38, 2.6, "AbyssLight"),
                                        (-0.1, 0.6, 90, 22, 0.36, 2.4, "NebulaLight"),
                                        (0.0, -1.1, 270, 40, 0.28, 1.6, "AbyssLight"),
                                        (0.05, 1.1, 90, 40, 0.26, 1.4, "Abyss")]:
        shard(b, (x, y, 0.6), tilt(az, lean), s, h, col, sides=5)
    b.ico((0, -0.5, 1.2), 0.2, "NeonPurple", subdiv=1, cls="neon")
    b.ico((0.05, 0.4, 1.7), 0.16, "NeonPurple", subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("Smash_MegaChest", CAT_SMASH, "Chest Island: the huge shared chest (1.2M health), 12 x 9, 10 tall. Lid "
                                     "(Smash_MegaChest_Lid) hinges at the back top edge; the health bar goes on "
                                     "Smash_MegaChest_BarMount above it.")
def smash_mega_chest(b):
    # stepped plinth
    b.box((0, 0, 0.4), (12.0, 9.0, 0.8), "GraphiteDark", bevel=0.25)
    b.box((0, 0, 0.92), (11.0, 8.0, 0.3), "Brass", bevel=0.1)
    z0 = 1.05
    W, D, H = 9.6, 5.8, 4.6
    # body: deep purple panels in a gold frame
    b.box((0, 0, z0 + H / 2), (W, D, H), "Abyss", bevel=0.3)
    for sy in (-1, 1):
        for x in (-2.4, 2.4):
            b.box((x, sy * (D / 2 + 0.02), z0 + H / 2), (3.6, 0.1, H - 1.4), "AbyssDark", bevel=0.05)
    for x in (-W / 2 + 0.25, -1.6, 1.6, W / 2 - 0.25):          # vertical bands
        b.box((x, 0, z0 + H / 2), (0.55, D + 0.16, H + 0.08), "Aurum", bevel=0.1)
    b.box((0, 0, z0 + 0.3), (W + 0.16, D + 0.16, 0.6), "AurumDark", bevel=0.12)
    b.box((0, 0, z0 + H - 0.2), (W + 0.16, D + 0.16, 0.4), "Aurum", bevel=0.12)
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.box((sx * (W / 2 - 0.1), sy * (D / 2 - 0.1), z0 + H / 2), (0.9, 0.9, H + 0.3), "AurumDark", bevel=0.15)
            b.ico((sx * (W / 2 - 0.1), sy * (D / 2 + 0.3), z0 + 0.9), 0.3, "NeonMagenta", subdiv=1, cls="neon")
    # lock plate with a glowing keyhole (body side; the lid closes over it)
    b.box((0, -D / 2 - 0.22, z0 + H - 1.3), (2.0, 0.45, 2.0), "Aurum", bevel=0.2)
    b.cyl((0, -D / 2 - 0.47, z0 + H - 1.0), 0.32, 0.08, "NeonGold", rot=(90, 0, 0), segs=12, cls="neon")
    b.box((0, -D / 2 - 0.47, z0 + H - 1.6), (0.26, 0.08, 0.7), "NeonGold", cls="neon", bevel=0.03)
    # the lid: a rounded barrel top with bands
    zl = z0 + H
    b.set_group("Smash_MegaChest_Lid")
    b.cyl((-W / 2 - 0.05, 0, zl), D / 2 + 0.05, W + 0.1, "Abyss", rot=(0, 90, 0), segs=20, bevel=0.2)
    for x in (-W / 2 + 0.25, -1.6, 1.6, W / 2 - 0.25):
        b.cyl((x - 0.28, 0, zl), D / 2 + 0.2, 0.56, "Aurum", rot=(0, 90, 0), segs=20, bevel=0.08)
    b.box((0, -D / 2 - 0.05, zl + 0.15), (W + 0.2, 0.3, 0.4), "Aurum", bevel=0.1)
    b.box((0, -D / 2 - 0.2, zl - 0.25), (1.2, 0.35, 1.0), "Aurum", bevel=0.12)       # hasp
    K.glow_strip(b, (-W / 2 + 0.6, -D / 2 - 0.25, zl + 0.15), (-2.0, -D / 2 - 0.25, zl + 0.15), 0.12, "NeonMagenta")
    K.glow_strip(b, (2.0, -D / 2 - 0.25, zl + 0.15), (W / 2 - 0.6, -D / 2 - 0.25, zl + 0.15), 0.12, "NeonMagenta")
    b.ico((0, 0, zl + D / 2 + 0.35), 0.6, "NeonMagenta", subdiv=1, cls="neon")
    b.set_group("Smash_MegaChest")
    # health bar mount: two posts at the back corners and a board above the chest
    for sx in (-1, 1):
        b.box((sx * 5.4, 3.6, 5.6), (0.6, 0.6, 9.6), "Graphite", bevel=0.15)
        b.box((sx * 5.4, 3.6, 0.95), (1.0, 1.0, 0.4), "Brass", bevel=0.1)
    b.box((0, 3.6, 10.35), (11.6, 0.8, 0.5), "Graphite", bevel=0.15)
    b.box((0, 3.6, 9.55), (11.2, 0.5, 0.18), "Brass", bevel=0.05)
    b.set_group("Smash_MegaChest_BarMount")
    b.box((0, 3.6, 11.15), (8.0, 0.3, 1.1), "Screen", bevel=0.06)
    b.set_group("Smash_MegaChest")
    b.meta["render"] = dict(view=(0.55, -1.0, 0.35))
