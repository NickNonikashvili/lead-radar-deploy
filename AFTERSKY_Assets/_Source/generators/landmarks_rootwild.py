"""AFTERSKY - Environment/Landmarks, the Rootwild: the narrow bridge (Tomoe Gozen), grandmother's cottage at the end of the
path (The Big Bad Wolf), the stone abutment for the old covered bridge and the old churchyard with its chapel and walls
(The Headless Horseman), and the ruined city gate at the bottom of the old main road (Boudica).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_rootwild.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

FS = "lmk_granite"          # field stone
WD, WDD, WDG = "lmk_wood", "lmk_wood_dk", "lmk_wood_grey"


def ferns(x, y, z, n=4, seed=0, size=1.6):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        f = frond(length=size * rnd.uniform(0.7, 1.2), width=size * 0.25, arch=size * 0.35, n=7, color="leaf_dark" if i % 2 else "leaf", serr=5)
        move(f, rot=(0, -rnd.uniform(20, 40), rnd.uniform(0, 360)), loc=(x, y, z))
        out.append(f)
    return [merge(out, "ferns")]


def root(points, r0=0.6, seed=0, color="bark"):
    rr = [r0 * (1 - 0.8 * i / max(1, len(points) - 1)) + 0.05 for i in range(len(points))]
    return tube(points, rr, color=color, segs=8, smooth=3)


def stone_wall_chunks(L, h, T, loc=(0, 0, 0), rotz=0.0, seed=0, color=FS, missing=0.05, course=0.8):
    """Dry-stone wall built from rough blocks (centred at loc, along X)."""
    rnd = random.Random(seed)
    out = []
    z = 0.0
    j = 0
    while z < h - 0.1:
        ch = course * rnd.uniform(0.8, 1.15)
        x = -L / 2 + (0.5 if j % 2 else 0.0)
        while x < L / 2 - 0.2:
            w = rnd.uniform(1.0, 1.9)
            w = min(w, L / 2 - x)
            if rnd.random() > missing or z < 1.0:
                out.append(chunk((w - 0.06, T * rnd.uniform(0.9, 1.05), ch - 0.05), loc=(x + w / 2, rnd.uniform(-0.05, 0.05), z + ch / 2),
                                 rot=(0, 0, rnd.uniform(-2, 2)), color=color, seed=seed * 101 + j * 13 + int(x * 7), noise_amt=0.05, cuts=1))
            x += w
        z += ch
        j += 1
    o = merge(out, "drystone")
    move(o, rot=(0, 0, rotz), loc=loc)
    return o


# =====================================================================================================
# NARROW BRIDGE (Tomoe Gozen)
# =====================================================================================================
def narrow_bridge_span():
    W, Dp, H = 8, 32, 11
    p = []
    arch = lambda y: 6.4 + 0.8 * (1 - (y / 16.0) ** 2)
    for sx in (-1, 1):
        pts = [(sx * 1.6, -16 + k * 4.0, arch(-16 + k * 4.0) - 0.5) for k in range(9)]
        p.append(tube(pts, 0.35, color=WDD, segs=6, flat=1.4, smooth=2))
    rnd = random.Random(3)
    pl = []
    for k in range(40):
        y = -15.6 + k * 0.8
        if rnd.random() < 0.08 or 13 < k < 17 and rnd.random() < 0.6:
            continue
        pl.append(box((4.0, 0.72, 0.22), loc=(rnd.uniform(-0.1, 0.1), y, arch(y) - 0.05), rot=(math.degrees(math.atan(-0.1 * y / 16.0)), 0, rnd.uniform(-2, 2)), color=WDG))
    p.append(merge(pl, "planks", nobevel=False))
    posts, rails = [], []
    for sx in (-1, 1):
        ys = [-16 + k * 4.0 for k in range(9)]
        for y in ys:
            if sx > 0 and y == 4.0:
                continue
            posts.append(box((0.3, 0.3, 2.6), loc=(sx * 1.9, y, arch(y) + 1.2), color=WDD))
            posts.append(lathe([(0.2, 0), (0.24, 0.15), (0.05, 0.45)], loc=(sx * 1.9, y, arch(y) + 2.5), color="lmk_brass", segs=8))
        for z0 in (1.1, 2.3):
            seg = [(sx * 1.9, y, arch(y) + z0) for y in ys if not (sx > 0 and 0 < y < 8)]
            if sx > 0:
                rails.append(tube([q for q in seg if q[1] <= 0.0], 0.09, color=WD, segs=5, smooth=2))
                rails.append(tube([q for q in seg if q[1] >= 8.0], 0.09, color=WD, segs=5, smooth=2))
            else:
                rails.append(tube(seg, 0.09, color=WD, segs=5, smooth=2))
    rails.append(tube([(1.9, 0.0, arch(0) + 2.3), (2.6, 2.5, arch(2.0) + 0.6), (3.0, 3.6, 1.0)], 0.09, color=WD, segs=5))
    p.append(merge(posts, "posts", nobevel=False))
    p.append(merge(rails, "rails"))
    for y in (-8.0, 8.0):
        bent = [cyl(0.4, arch(y) - 0.4, loc=(sx * 1.8, y, (arch(y) - 0.4) / 2), color=WDD, segs=8) for sx in (-1, 1)]
        bent.append(box((4.6, 0.6, 0.6), loc=(0, y, arch(y) - 0.8), color=WDD))
        bent.append(beam((-1.8, y, 0.6), (1.8, y, arch(y) - 1.2), 0.25, 0.3, color=WDD))
        p += bent
        p.append(drift((0, y, 0.0), 1.6, 1.0, 0.6, color="mud", seed=int(y)))
    p += moss_on([p[2]], thresh=0.7, thick=0.04, seed=2, ragged=0.6)
    for (x, y, z) in ((1.7, -12.0, 6.2), (-1.7, 6.0, 7.0), (1.6, 10.0, 6.7)):
        p += hanging_kelp(x, x + 0.01, y, z, n=1, seed=int(y), L=(1.5, 3.2), color="lmk_ivy")
    finish(p, "Rootwild_Narrow_Bridge_Span", W, Dp, H,
           "The narrow bridge Tomoe Gozen must hold (Worth a Thousand): a 4-wide plank deck arching gently over 32 studs (deck "
           "z=6.4 at the ends, 7.2 mid-span), bronze-capped rail posts, missing planks and a broken railing at +X, two timber "
           "pile bents standing in the stream bed (z=0). Snaps to Narrow_Bridge_End at either end (y=+-16).", enterable=True)


def narrow_bridge_end():
    W, Dp, H = 12, 12, 11
    p = [box((9.0, 6.0, 6.4), loc=(0, 3.0, 3.2), color=FS, taper=(0.92, 0.9))]
    p.append(stone_wall_chunks(9.2, 6.2, 0.6, loc=(0, -0.1, 0), seed=3))
    p.append(stairs(4.0, 9, 6.4 / 9, 0.62, FS, loc=(0, -5.6, 0), worn=0.3, seed=2))
    for sx in (-1, 1):
        p.append(cyl(0.35, 4.6, loc=(sx * 2.4, 4.0, 8.7), color=WDD, segs=10))
    p.append(box((6.4, 0.5, 0.5), loc=(0, 4.0, 10.6), color=WDD))
    p.append(box((5.4, 0.4, 0.4), loc=(0, 4.0, 9.6), color=WDD))
    rf = gable_roof(6.6, 2.0, 10.9, 20, "lmk_wood_grey", overhang=0.4, T=0.25, course=0.6, y=4.0)
    p += rf
    p += [lathe([(0.6, 0), (0.6, 0.3), (0.25, 0.4), (0.22, 1.6), (0.5, 1.7), (0.5, 1.9)], loc=(3.6, 1.2, 6.4), color=FS, segs=8),
          box((0.8, 0.8, 0.7), loc=(3.6, 1.2, 8.6), color=FS), cone(0.85, 0.6, loc=(3.6, 1.2, 9.25), rot=(0, 0, 45), color=FS, segs=4)]
    p += moss_on([p[0], p[2]], thresh=0.7, thick=0.05, seed=3, ragged=0.5)
    p += ferns(-4.2, -2.6, 0.0, n=5, seed=2) + ferns(4.4, -3.2, 0.0, n=4, seed=5)
    p.append(root([(-5.6, 5.4, 0.0), (-4.6, 4.6, 3.0), (-4.4, 2.0, 6.0), (-3.0, 0.8, 6.6)], r0=0.45, seed=3))
    finish(p, "Rootwild_Narrow_Bridge_End", W, Dp, H,
           "Stone abutment for Narrow_Bridge_Span: deck seat at z=6.4 (the span's end rests on its +Y edge), a stone stair up "
           "from the path at -Y, a simple roofed gate frame and a stone lantern, moss, ferns and a root over the side.")


# =====================================================================================================
# GRANDMOTHER'S COTTAGE (The Big Bad Wolf)
# =====================================================================================================
def grandmothers_cottage():
    W, Dp, H = 20, 16, 18
    p = [box((16.4, 12.4, 1.0), loc=(0, 0, 0.5), color=FS)]
    p.append(box((15.0, 11.0, 0.2), loc=(0, 0, 1.05), color=WDD))
    walls = []
    for (L, x, y, rz, ops) in ((16, 0, -5.6, 0, [(-2.0, 1.0, 3.2, 6.6, "round"), (3.8, 3.4, 2.4, 2.6, "rect")]),
                               (16, 0, 5.6, 0, [(-4.0, 3.4, 2.4, 2.6, "rect")]),
                               (10.4, -7.6, 0, 90, [(1.0, 3.4, 2.2, 2.4, "rect")]), (10.4, 7.6, 0, 90, [])):
        w_ = wall(L, 8.0, 1.0, FS, openings=ops, z0=1.0)
        move(w_, rot=(0, 0, rz), loc=(x, y, 0))
        walls.append(w_)
    p += walls
    p.append(box((17.0, 12.6, 0.6), loc=(0, 0, 9.3), color=WDD))
    rf = gable_roof(17.6, 12.0, 9.5, 52, "lmk_thatch", overhang=1.4, T=1.0, course=1.3)
    p += rf
    p.append(tube([(-9.6, 0, 9.5 + 6 * math.tan(math.radians(52)) + 0.2), (9.6, 0, 9.5 + 6 * math.tan(math.radians(52)) + 0.2)], 0.7, color="lmk_thatch", segs=8))
    for sx in (-1, 1):
        gab = panel([(-6.0, 0), (6.0, 0), (0, 6.0 * math.tan(math.radians(52)))], 0.8, "lmk_plaster", y=0)
        move(gab, rot=(0, 0, 90), loc=(sx * 7.6, 0, 9.5))
        p.append(gab)
        fr = [box((0.3, 0.9, 6.0), loc=(sx * 7.6, yy, 12.5), color=WDD) for yy in (-2.4, 2.4)]
        p += fr
    ch = box((2.4, 2.4, 16.0), loc=(7.2, 2.0, 8.6), color=FS, taper=(0.85, 0.85))
    p.append(ch)
    p.append(box((2.4, 2.4, 0.5), loc=(7.25, 2.0, 16.8), rot=(0, 6, 4), color=FS))
    p.append(cyl(0.5, 1.2, loc=(7.3, 2.0, 17.4), rot=(0, 8, 0), color="lmk_roof_tile", segs=8))
    p += door_leaf(3.0, 6.0, color=WDD, loc=(-3.5, -5.9, 1.1), rotz=-75)
    for (x, y, rz) in ((3.8 - 2.6, -6.2, 0), (3.8 + 1.3, -6.4, 25)):
        p.append(box((1.2, 0.15, 2.6), loc=(x, y, 4.7), rot=(0, 0, rz), color=WD))
    p.append(box((1.3, 0.15, 2.6), loc=(-9.0, 0.6, 4.2), rot=(14, 0, 90), color=WD))
    p.append(box((4.2, 1.6, 0.4), loc=(-2.0, -6.8, 8.0), rot=(-25, 0, 0), color="lmk_wood_grey"))
    p.append(box((3.6, 1.2, 0.3), loc=(-2.0, -7.4, 1.0), color=FS))
    p += [box((2.8, 2.0, 0.2), loc=(2.0, 1.0, 3.6), color=WD)] + [nob(box((0.2, 0.2, 2.5), loc=(2.0 + dx, 1.0 + dy, 2.3), color=WD))
                                                                   for dx in (-1.2, 1.2) for dy in (-0.8, 0.8)]
    p.append(box((3.0, 0.8, 0.2), loc=(-5.0, 4.9, 5.5), color=WD))
    p.append(box((2.6, 1.2, 3.4), loc=(6.4, 2.0, 2.8), color=FS))
    p.append(box((1.4, 1.0, 1.6), loc=(6.4, 1.8, 2.0), color="soot"))
    p += ivy_curtain(1.0, 7.0, -6.1, 9.0, 3.0, n=6, seed=3)
    for sx in (-1, 1):
        iv2 = ivy_curtain(-5.0, 5.0, 0, 9.0, 1.5, n=5, seed=10 + sx)
        xf(iv2, rot=(0, 0, 90 * sx), loc=(sx * 8.15, 0, 0))
        p += iv2
    iv = ivy_curtain(-5.0, 4.0, -6.1, 9.0, 2.0, n=3, seed=6)
    xf(iv, rot=(0, 0, 90), loc=(0, 0, 0))
    xf(iv, loc=(-2.0, 0, 0))
    p += iv
    p += moss_on(rf[:2], thresh=0.75, thick=0.08, seed=4, ragged=0.4)
    p += ferns(-8.6, -6.6, 0.0, n=5, seed=4) + ferns(8.4, -6.4, 0.0, n=4, seed=7) + ferns(-8.8, 6.6, 0.0, n=4, seed=9)
    p.append(root([(9.8, 7.6, 0.0), (8.8, 6.6, 1.0), (8.0, 6.4, 2.0)], r0=0.5))
    finish(p, "Rootwild_Grandmothers_Cottage", W, Dp, H,
           "Grandmother's cottage at the end of the Rootwild's overgrown path (Through the Woods): field-stone walls, a deep "
           "mossy thatch, crooked chimney, round-topped door standing open at -Y, a hanging shutter, ivy. One room inside "
           "(floor z=1.15): fireplace, table, shelf. Put Missions/Fable/The_Big_Bad_Wolf/Grandmothers_Bed in the +Y/-X corner "
           "at about (-3.5, 2.6, 1.15).", enterable=True)


# =====================================================================================================
# COVERED BRIDGE ABUTMENT + OLD CHURCHYARD (The Headless Horseman)
# =====================================================================================================
def covered_bridge_abutment():
    W, Dp, H = 16, 12, 8
    p = [box((15.0, 7.0, 6.0), loc=(0, 2.0, 3.0), color=FS, taper=(0.95, 0.9))]
    p.append(stone_wall_chunks(15.2, 6.0, 0.7, loc=(0, -1.4, 0), seed=4))
    for sx in (-1, 1):
        ww = stone_wall_chunks(5.0, 5.0, 0.8, loc=(0, 0, 0), seed=5 + sx)
        move(ww, rot=(0, 0, 90 + sx * 25), loc=(sx * 6.9, -3.4, 0))
        p.append(ww)
    p.append(box((14.6, 1.6, 0.6), loc=(0, 4.8, 6.3), color="lmk_wood_dk"))
    p.append(box((15.0, 4.0, 0.3), loc=(0, 1.6, 6.15), color="dirt"))
    p += moss_on([p[0]], thresh=0.7, thick=0.06, seed=2, ragged=0.4)
    p.append(root([(-7.5, 5.6, 6.0), (-6.0, 3.0, 6.4), (-6.6, -0.8, 4.0), (-6.0, -2.6, 0.0)], r0=0.55))
    p.append(root([(7.6, 4.0, 3.0), (6.8, 1.0, 5.6), (5.4, -0.6, 6.0)], r0=0.4))
    p += ferns(-4.0, -3.6, 0.0, n=4, seed=2) + ferns(5.0, -4.6, 0.0, n=3, seed=3)
    finish(p, "Rootwild_Covered_Bridge_Abutment", W, Dp, H,
           "Dry-stone abutment and approach for the old covered bridge where the headless rider crosses at midnight: a "
           "15-wide bridge seat (timber sill at z=6.6, y=+4.8) with splayed wing walls, mossy and root-bound. Use one at each "
           "end of Missions/Fable/The_Headless_Horseman/Covered_Bridge (14 wide): set the bridge's portal end on the sill.")


def churchyard_chapel():
    W, Dp, H = 16, 28, 36
    p = [box((13.2, 22.4, 0.6), loc=(0, 0, 0.3), color=FS)]
    for s in (-1, 1):
        wl = wall(22.4, 10.0, 1.2, FS, openings=[(y, 3.4, 2.4, 5.0, "round") for y in (-6.0, 0.0, 6.0)])
        move(wl, rot=(0, 0, 90), loc=(s * 6.0, 0, 0))
        p.append(wl)
    rise = 6.6 * math.tan(math.radians(48))
    fw = panel(gable_outline(13.2, 10.0, rise), 1.2, FS, y=-10.6, openings=[(0, 0.6, 3.6, 7.0, "round"), (0, 11.0, 1.6, 2.6, "round")])
    bw = panel(gable_outline(13.2, 10.0, rise), 1.2, FS, y=10.6, openings=[(0, 4.0, 2.6, 5.0, "round")])
    p += [fw, bw]
    rf = gable_roof(22.4, 13.2, 10.0, 48, "lmk_wood_grey", overhang=0.8, T=0.4, course=0.75, broken=(2.0, 8.0, 1), seed=2)
    xf(rf, rot=(0, 0, 90))
    p += rf
    raf = [beam((4.6, y, 10.0), (0.0, y, 10.0 + rise - 0.3), 0.3, 0.4, color=WDD) for y in (3.0, 5.0, 7.0)]
    p.append(merge(raf, "rafters", nobevel=False))
    zt = 10.0 + rise
    tw = box((4.4, 4.4, 5.6), loc=(0, -8.6, zt + 1.4), color=WDG)
    p.append(tw)
    p.append(box((5.0, 5.0, 0.4), loc=(0, -8.6, zt + 4.4), color=WDD))
    bel = revolve([(1.9, 0), (2.2, 0), (2.2, 4.0), (1.9, 4.0)], segs=8, color=WDG, loc=(0, -8.6, zt + 4.6))
    cuts = []
    for k in range(4):
        cuts += radial([cutter_xz(arch_pts(1.4, 2.6, "round"), y=0, depth=2, loc=(0, 0, zt + 5.2))], 45 + 90 * k + 22.5, 2.05, (0, -8.6, 0))
    boolean(bel, cuts)
    p.append(bel)
    p.append(cone(2.6, 9.0, loc=(0, -8.6, zt + 13.1), color="lmk_wood_grey", segs=8))
    p.append(cyl(0.06, 1.6, loc=(0.3, -8.6, zt + 18.2), rot=(0, 18, 0), color="lmk_iron", segs=4))
    p.append(box((0.9, 0.2, 0.1), loc=(0.5, -8.6, zt + 18.6), rot=(0, 18, 0), color="lmk_iron"))
    p += door_leaf(1.8, 6.4, color=WDD, loc=(-1.8, -11.2, 0.6), rotz=-40)
    rnd = random.Random(5)
    for i, y in enumerate((-6.0, -3.0, 0.0, 3.0)):
        for sx in (-1, 1):
            if rnd.random() < 0.3:
                continue
            p.append(pew(sx * 2.6, y, 0.6, L=4.2, rot=rnd.uniform(-8, 8), tilt=rnd.choice([0, 0, -80])))
    p += rubble(1.5, 5.0, 0.6, 2.2, 6, "lmk_wood_grey", seed=3)
    p += ivy_curtain(-5.5, 5.5, -11.3, 10.0, 1.0, n=6, seed=2)
    for s in (-1, 1):
        iv = ivy_curtain(-9, 9, 0, 9.5, 1.5, n=4, seed=5 + s)
        xf(iv, rot=(0, 0, 90 * s), loc=(s * 6.7, 0, 0))
        p += iv
    p += moss_on(rf[:2], thresh=0.8, thick=0.06, seed=4, ragged=0.35)
    p.append(tube([(4.0, 12.6, 0.0), (5.0, 11.0, 2.0), (6.0, 9.0, 7.0), (5.6, 6.0, 10.4)], [0.5, 0.4, 0.3, 0.12], color="bark", segs=8, smooth=3))
    p += ferns(-6.8, 12.0, 0.0, n=4, seed=3)
    finish(p, "Rootwild_Old_Churchyard_Chapel", W, Dp, H,
           "The old chapel behind the covered bridge: field-stone nave (13.2 x 22.4, walls to z=10), steep weathered shingle "
           "roof with a collapsed patch, white-grey timber belfry and spire over the west gable (to z~35), round-headed "
           "windows, a door hanging open at -Y, broken pews, ivy and a tree climbing the east end. Stands in the churchyard; "
           "lay out the nine Churchyard_Grave props in front of it inside the Churchyard_Wall.", enterable=True)


def churchyard_wall_gate():
    W, Dp, H = 16, 4, 9
    p = []
    for sx in (-1, 1):
        p.append(stone_wall_chunks(5.4, 3.6, 0.9, loc=(sx * 5.3, 0, 0), seed=3 + sx))
        p.append(box((5.6, 1.1, 0.35), loc=(sx * 5.3, 0, 3.8), color=FS))
    for (x, y) in ((-2.4, -1.4), (2.4, -1.4), (-2.4, 1.4), (2.4, 1.4)):
        p.append(box((0.45, 0.45, 6.0), loc=(x, y, 3.0), color=WDD))
    for y in (-1.4, 1.4):
        p.append(box((5.4, 0.45, 0.45), loc=(0, y, 6.1), color=WDD))
    rf = gable_roof(6.6, 3.2, 6.3, 45, "lmk_wood_grey", overhang=0.4, T=0.25, course=0.55)
    p += rf
    lf = [box((0.18, 0.18, 4.0), loc=(0.1 + i * 0.5, 0, 2.2), color=WD) for i in range(4)] + [box((2.2, 0.15, 0.3), loc=(1.1, 0, z), color=WD) for z in (1.0, 3.4)]
    p += xf(lf, rot=(0, 0, -55), loc=(-2.2, -0.8, 0.0))
    lf2 = [box((0.18, 0.18, 4.0), loc=(0.1 + i * 0.5, 0, 2.2), color=WD) for i in range(4)] + [box((2.2, 0.15, 0.3), loc=(1.1, 0, z), color=WD) for z in (1.0, 3.4)]
    p += xf(lf2, rot=(-84, 0, 160), loc=(1.4, -1.4, 0.3))
    p += moss_on(rf[:2], thresh=0.7, thick=0.05, seed=2)
    p += ferns(-7.0, -1.4, 0.0, n=3, seed=6)
    finish(p, "Rootwild_Old_Churchyard_Wall_Gate", W, Dp, H,
           "Lych-gate in the churchyard wall: timber posts and a small shingled roof over a 4-wide gateway, one wooden gate "
           "leaf hanging, the other fallen; dry-stone wall stubs to +-8. Line up with Churchyard_Wall segments.", enterable=True)


def churchyard_wall():
    W, Dp, H = 16, 2, 5
    p = [stone_wall_chunks(16.0, 3.4, 0.9, seed=11, missing=0.08)]
    p.append(box((16.0, 1.1, 0.3), loc=(0, 0, 3.55), color=FS))
    boolean(p[-1], [box((2.4, 2, 1), loc=(4.6, 0, 3.6))])
    p += railing(10.0, 1.4, loc=(-3.0, 0, 3.7), spacing=0.45, bent=10, seed=3, missing=((1.6, 2.6),))
    p += rubble(4.8, -0.2, 0.0, 0.6, 3, FS, seed=4)
    p += moss_on([p[1]], thresh=0.7, thick=0.05, seed=3)
    p.append(ivy([(-7.0, -0.5, 0.0), (-6.4, -0.6, 2.0), (-5.0, -0.5, 3.4), (-3.4, -0.4, 3.8)], seed=2, leaves=10)[0])
    finish(p, "Rootwild_Old_Churchyard_Wall", W, Dp, H,
           "Churchyard wall segment: mossy dry-stone wall (z=3.7 coping) with a bent wrought-iron railing, a gap where stones "
           "fell. Repeat around the nine graves; ends meet Churchyard_Wall_Gate.")


# =====================================================================================================
# RUINED CITY GATE (Boudica)
# =====================================================================================================
def ruined_city_gate():
    W, Dp, H = 32, 12, 28
    p = []
    gw = wall(16.0, 20.0, 8.0, "lmk_limestone", openings=[(-3.8, 0.0, 6.0, 11.0, "round"), (3.8, 0.0, 6.0, 11.0, "round"),
                                                           (-4.5, 14.0, 2.2, 3.6, "round"), (0, 14.0, 2.2, 3.6, "round"), (4.5, 14.0, 2.2, 3.6, "round")])
    p.append(gw)
    for x in (-3.8, 3.8):
        p.append(rib(6.0, 11.0, "round", 0.8, "lmk_limestone_lt", y=-4.1, z0=0.0))
        move(p[-1], loc=(x, 0, 0))
    p.append(box((16.4, 8.6, 0.8), loc=(0, 0, 12.6), color="lmk_limestone_lt"))
    for sx in (-1, 1):
        tw = cyl(6.0, 26.0, loc=(sx * 10.0, -0.5, 13.0), color="lmk_limestone", segs=20)
        cuts = [cutter_xz(arch_pts(1.0, 2.6, "round"), y=-6.0, depth=3, loc=(sx * 10.0, 0, z)) for z in (8.0, 16.0)]
        boolean(tw, cuts)
        if sx > 0:
            break_top(tw, 4, 16, [(4, 20.0), (7, 16.0), (10, 13.0), (13, 15.0), (16, 11.0)], y=-0.5, depth=14)
        p.append(tw)
        p.append(revolve([(6.0, 26.0 if sx < 0 else 10.0), (6.4, 26.0 if sx < 0 else 10.0), (6.4, 26.6 if sx < 0 else 10.6), (6.0, 26.6 if sx < 0 else 10.6)],
                         segs=20, color="lmk_limestone_lt", loc=(sx * 10.0, -0.5, 0)))
    break_top(gw, -8, 8, [(-8, 20.0), (-4, 19.0), (0, 20.0), (3, 17.0), (6, 13.6), (8, 12.0)], y=0, depth=10)
    for z in (8.0, 16.0):
        p.append(revolve([(6.0, z), (6.35, z), (6.35, z + 0.5), (6.0, z + 0.5)], segs=20, color="lmk_limestone_lt", loc=(-10.0, -0.5, 0)))
    p.append(revolve([(6.0, 8.0), (6.35, 8.0), (6.35, 8.5), (6.0, 8.5)], segs=20, color="lmk_limestone_lt", loc=(10.0, -0.5, 0)))
    tmer = []
    for k in range(10):
        if k in (3, 7):
            continue
        m = box((1.6, 1.0, 2.0), loc=(0, -6.0, 27.6), color="lmk_limestone")
        move(m, rot=(0, 0, 36 * k + 90), loc=(-10.0, -0.5, 0))
        tmer.append(m)
    p.append(merge(tmer, "tower_merlons", nobevel=False))
    p += ivy_curtain(-14.0, -6.5, -6.4, 26.0, 12.0, n=3, seed=9)
    mer = crenellations(10.0, 1.0, 2.0, "lmk_limestone", loc=(-10.0, -3.6, 26.6), merlon=1.4, gap=1.0, seed=3, broken=0.25)
    p += mer
    p += rubble_heap(11.0, -3.0, 0.0, 4.4, 2.8, 3.6, color="lmk_limestone", seed=6, n=12)
    p += flagstones(16.0, 12.0, 2.0, "lmk_limestone_dk", z=0.3, seed=3, missing=0.2, thick=0.3)
    p.append(root([(-15.5, 4.0, 22.0), (-12.0, 2.0, 21.0), (-6.0, -1.0, 20.5), (-2.0, -3.6, 17.0), (-1.0, -4.4, 12.0), (-1.6, -5.2, 6.0), (-2.4, -5.6, 0.0)],
                  r0=1.1, color="bark"))
    p.append(root([(-6.0, -1.0, 20.5), (-7.0, -4.4, 16.0), (-7.4, -5.0, 11.0)], r0=0.45, color="bark"))
    p += ivy_curtain(-14.5, -6.0, -6.2, 24.0, 6.0, n=5, seed=4)
    p += ivy_curtain(4.0, 8.0, -4.2, 18.0, 10.0, n=3, seed=7)
    p += moss_on([p[0]], thresh=0.6, thick=0.08, seed=2, ragged=0.5)
    p += ferns(-14.0, -5.2, 0.3, n=5, seed=2) + ferns(14.0, 3.4, 0.3, n=4, seed=8)
    finish(p, "Rootwild_Ruined_City_Gate", W, Dp, H,
           "Ruined Roman-style city gate at the bottom of the Rootwild's old main road (The Chariot Wheel): twin 6 x 11 "
           "carriageway arches with a gallery of windows above, two round flanking towers (the right one collapsed into a "
           "rubble heap), crenellations, broken paving, a giant root and ivy pouring over it. The road runs through along "
           "Y; front -Y.", enterable=True)


K.run_batch([
    ("narrow_bridge_span", narrow_bridge_span),
    ("narrow_bridge_end", narrow_bridge_end),
    ("grandmothers_cottage", grandmothers_cottage),
    ("covered_bridge_abutment", covered_bridge_abutment),
    ("churchyard_chapel", churchyard_chapel),
    ("churchyard_wall_gate", churchyard_wall_gate),
    ("churchyard_wall", churchyard_wall),
    ("ruined_city_gate", ruined_city_gate),
])
