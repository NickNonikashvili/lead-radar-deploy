"""AFTERSKY - Environment/Landmarks, the Glasslands: the great mud-brick library and the gate of the mirage golden city
(Mansa Musa), the palace half-buried in glass (Scheherazade), the black-glass Hall of Two Truths and its buried temple
(The Weigher of Hearts) and the buried stepped pyramid (The Feathered Serpent).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_glasslands.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

MUD, MUDL, MUDD = "lmk_mud", "lmk_mud_lt", "lmk_mud_dk"
DUNE = "lmk_sand_glass"
K.define_material("lmk_tile_blue", "enamel", "4c6470")
K.define_material("lmk_tile_cream", "enamel", "b0a68e")
K.define_material("lmk_fused", "glass", "2a2726", rough=0.12)
LIB = "Sudano-Sahelian mud-brick architecture of the mirage golden city (it becomes real at the end of the caravan route). "


def toron(x0, x1, y, z, n, face=-1, L=1.4, color="lmk_wood_grey", seed=0, axis="X"):
    """Row of protruding palm-wood stakes (toron) on a wall face. face=-1: wall faces -Y."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        t = (i + 0.5) / n
        a = x0 + (x1 - x0) * t
        ll = L * rnd.uniform(0.7, 1.1)
        if axis == "X":
            out.append(nob(box((0.16, ll, 0.16), loc=(a, y + face * ll / 2, z + rnd.uniform(-0.1, 0.1)), color=color)))
        else:
            out.append(nob(box((ll, 0.16, 0.16), loc=(y + face * ll / 2, a, z + rnd.uniform(-0.1, 0.1)), color=color)))
    return out


def mud_pinnacle(x, y, z0, h, r=0.9, color=MUD):
    o = lathe([(r, 0), (r * 0.9, h * 0.75), (r * 0.6, h * 0.92), (0.05, h)], color=color, segs=8)
    move(o, loc=(x, y, z0))
    return o


def dune_around(rx, ry, h, seed, exp=2.2, loc=(0, 0, 0), color=DUNE):
    return drift(loc, rx, ry, h, color=color, seed=seed, exp=exp, nr=6, nt=24)


# =====================================================================================================
# MUD-BRICK LIBRARY + CITY GATE (Mansa Musa)
# =====================================================================================================
def library_facade():
    W, Dp, H = 32, 8, 24
    p = []
    fw = box((28, 2.6, 15.0), loc=(0, 1.6, 7.5), color=MUD, taper=(1.0, 0.75))
    ops = [(x, 4.0, 1.6, 2.4, "rect") for x in (-11, -7, 7, 11)] + [(x, 10.0, 1.4, 2.0, "rect") for x in (-11, -7, 7, 11)]
    boolean(fw, [cutter_xz(arch_pts(w, h, k), y=1.6, depth=5, loc=(x, 0, zb)) for (x, zb, w, h, k) in ops])
    p.append(fw)
    tw = box((9.0, 5.0, 20.0), loc=(0, -0.6, 10.0), color=MUDL, taper=(0.85, 0.8))
    boolean(tw, [cutter_xz(arch_pts(4.2, 7.6, "rect"), y=-0.6, depth=8, loc=(0, 0, 0.0)), cutter_xz(arch_pts(1.6, 2.6, "pointed"), y=-0.6, depth=8, loc=(0, 0, 12.0))])
    p.append(tw)
    p.append(box((5.0, 0.6, 0.5), loc=(0, -3.0, 7.8), color="lmk_wood_grey"))
    for sx in (-1, 1):
        lf = door_leaf(2.1, 7.4, color="lmk_wood_dk", loc=(sx * 2.1, -1.4, 0.0), rotz=0 if sx < 0 else 180)
        p += lf
    stud = [nob(sphere(0.08, loc=(x, -1.7, z), color="lmk_gilt", segs=6, rings=4)) for x in (-1.6, -0.8, 0.8, 1.6) for z in (1.5, 3.0, 4.5, 6.0)]
    p.append(merge(stud, "studs"))
    for x in (-13.6, -9.0, -4.8, 4.8, 9.0, 13.6):
        b = box((1.6, 2.0, 17.0), loc=(x, 0.0, 8.5), color=MUD, taper=(0.75, 0.6))
        p.append(b)
        p.append(mud_pinnacle(x, 0.2, 17.0, 3.0, r=0.6))
    for sx in (-1, 1):
        p.append(mud_pinnacle(sx * 3.6, -0.8, 20.0, 3.4, r=0.9, color=MUDL))
    p.append(mud_pinnacle(0, -0.8, 20.0, 4.0, r=1.4, color=MUDL))
    mer = []
    for k in range(13):
        x = -13.0 + k * 2.17
        if abs(x) < 4.6:
            continue
        mer.append(lathe([(0.55, 0), (0.5, 0.8), (0.05, 1.3)], loc=(x, 1.6, 15.0), color=MUD, segs=6))
    p.append(merge(mer, "parapet", nobevel=True))
    tr = []
    for z in (5.0, 9.0, 13.0):
        tr += toron(-12.6, -5.6, 0.25, z, 4, seed=int(z)) + toron(5.6, 12.6, 0.25, z, 4, seed=int(z) + 1)
    for z in (9.0, 13.0, 16.5):
        tr += toron(-3.6, 3.6, -3.0, z, 5, seed=int(z) + 3)
    p.append(merge(tr, "toron"))
    sc = [nob(slab(jag([(-1.4, 0), (1.4, 0), (1.0, 3.0), (0, 4.2), (-1.1, 2.8)], 0.3, seed=k), 0.04, loc=(x, 0.32 - 0.02, 12.0), rot=(90, 0, 0),
                   color="lmk_soot")) for k, x in enumerate((-11, -7))]
    p.append(merge(sc, "scorch"))
    p.append(dune_around(6.0, 2.4, 2.2, 3, loc=(-9.5, -2.6, 0.0)))
    p.append(dune_around(6.0, 2.2, 1.6, 5, loc=(11.0, -2.8, 0.0)))
    finish(p, "Glasslands_Mudbrick_Library_Facade", W, Dp, H,
           LIB + "Front of the great mud-brick library: battered render walls (top z=15) with small grilled windows, buttress "
                 "pilasters ending in rounded pinnacles, a taller portal block with studded double doors (4.2 x 7.6, enterable), "
                 "rows of protruding palm-wood toron, scorch marks from the fire, glassy sand drifts at the foot. Front -Y; "
                 "Reading_Hall modules continue behind (+Y). Tower stands at a corner.", enterable=True)


def library_tower():
    W, Dp, H = 12, 12, 36
    p = [box((9.6, 9.6, 30.0), loc=(0, 0, 15.0), color=MUD, taper=(0.55, 0.55))]
    boolean(p[0], [cutter_xz(arch_pts(1.8, 3.6, "rect"), y=-4.6, depth=3, loc=(0, 0, 0)), cutter_xz(arch_pts(0.9, 1.6, "rect"), y=-3.6, depth=3, loc=(0, 0, 14))])
    p.append(box((5.0, 5.0, 3.0), loc=(0, 0, 31.5), color=MUDL, taper=(0.8, 0.8)))
    p.append(mud_pinnacle(0, 0, 33.0, 2.8, r=1.4, color=MUDL))
    p.append(nob(sphere(0.35, loc=(0, 0, 36.0), color="lmk_gilt", segs=8, rings=5)))
    for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        rib_ = box((1.4, 1.4, 31.0), loc=(sx * 4.3, sy * 4.3, 15.5), color=MUDD, taper=(0.4, 0.4))
        move(rib_, loc=(0, 0, 0))
        for v in rib_.data.vertices:
            f = (v.co.z) / 31.0
            v.co.x -= sx * 4.3 * 0.45 * f
            v.co.y -= sy * 4.3 * 0.45 * f
        rib_.data.update()
        p.append(rib_)
        p.append(mud_pinnacle(sx * 4.3 * 0.55, sy * 4.3 * 0.55, 31.0, 2.2, r=0.55))
    tr = []
    for ang in (0, 90, 180, 270):
        rows = []
        for j in range(8):
            z = 3.5 + j * 3.4
            hw = 4.8 * (1 - 0.45 * z / 30.0) - 0.8
            d = 4.8 * (1 - 0.45 * z / 30.0)
            rows += toron(-hw, hw, -d + 0.15, z, 3 if hw > 2 else 2, seed=j + ang)
        tr += xf(rows, rot=(0, 0, ang))
    p.append(merge(tr, "toron"))
    p.append(dune_around(5.8, 5.6, 2.0, 7))
    finish(p, "Glasslands_Mudbrick_Library_Tower", W, Dp, H,
           LIB + "Tapering mud-brick tower (9.6 square base, 36 tall): corner ribs, rows of toron stakes on every face, a crown "
                 "of pinnacles and a small gilt finial, a doorway at -Y. Stands at a corner of the library facade.")


def library_reading_hall():
    W, Dp, H = 24, 24, 13
    p = [box((24, 24, 0.6), loc=(0, 0, 0.3), color=MUDD)]
    for y in (-6.0, 6.0):
        aw = wall(24, 10.0, 2.0, MUD, openings=[(x, 0.6, 5.0, 7.0, "pointed") for x in (-8, 0, 8)], y=y)
        p.append(aw)
    for sx in (-1, 1):
        sw = wall(24, 10.0, 2.0, MUD, z0=0.0)
        boolean(sw, [cutter_xz(arch_pts(2.8, 5.0, "rect"), y=sx * 1.0, depth=1.6, loc=(yy, 0, z)) for yy in (-8, -2, 4, 10) for z in (1.4, 6.4) if not (yy == 10)])
        move(sw, rot=(0, 0, 90), loc=(sx * 11.0, 0, 0))
        p.append(sw)
    p.append(wall(24, 10.0, 2.0, MUD, openings=[(0, 1.0, 4.0, 6.0, "pointed")], y=11.0))
    rnd = random.Random(5)
    books = []
    for sx in (-1, 1):
        for yy in (-8, -2, 4):
            for z in (1.4, 6.4):
                for k in range(rnd.randint(2, 5)):
                    if rnd.random() < 0.5:
                        books.append(nob(box((0.9, 0.7, rnd.uniform(0.2, 0.5)), loc=(sx * 10.5, yy - 1.0 + k * 0.6, z + 0.2 + rnd.uniform(0, 0.4)),
                                             rot=(0, 0, rnd.uniform(-10, 10)), color=rnd.choice(["leather", "leather_dark", "paper"]))))
                    else:
                        books.append(nob(cyl(0.18, 1.1, loc=(sx * 10.5, yy - 1.0 + k * 0.6, z + 0.25), rot=(0, 90, 0), color="paper", segs=6)))
    p.append(merge(books, "manuscripts"))
    jo = []
    for k in range(13):
        x = -11.6 + k * (23.2 / 12)
        jo.append(box((0.5, 24.0, 0.5), loc=(x, 0, 10.25), color="lmk_wood_grey"))
    p.append(merge(jo, "joists", nobevel=False))
    rf = box((24, 24, 1.2), loc=(0, 0, 11.1), color=MUD)
    boolean(rf, [cutter_xy([(x - 0.7, y - 0.7), (x + 0.7, y - 0.7), (x + 0.7, y + 0.7), (x - 0.7, y + 0.7)], 9, 13) for x in (-6, 6) for y in (-10, 0, 10)]
            + [cutter_xy(jag_circle(2.2, 7.0, -8.5, n=10, amt=0.3, seed=3), 9, 13)])
    p.append(rf)
    for (x, y) in ((-4, -2.5), (4, 2.5), (-4, 8.5)):
        p.append(box((5.0, 3.0, 0.06), loc=(x, y, 0.63), rot=(0, 0, rnd.uniform(-10, 10)), color="burlap"))
    for (x, y, rz) in ((-7.5, -9.0, 10), (7.6, 8.4, -20)):
        p.append(box((2.4, 1.4, 1.4), loc=(x, y, 1.3), rot=(0, 0, rz), color="lmk_wood_dk"))
    lec = [box((0.4, 0.4, 2.6), loc=(0, 9.0, 1.9), color="lmk_wood_dk"), box((1.6, 1.0, 0.15), loc=(0, 8.9, 3.2), rot=(25, 0, 0), color="lmk_wood_dk")]
    p += lec
    sc = drift((7.0, -8.5, 0.6), 2.4, 2.0, 0.5, color="charcoal", seed=2)
    p.append(sc)
    p += patches(4, 10.5, -11, -5, 0.6, 3, seed=5, color="lmk_soot", size=(1.0, 2.2), thick=0.03)
    p.append(beam((5.5, -9.5, 0.9), (9.0, -6.5, 3.2), 0.5, 0.5, color="lmk_wood_dk"))
    finish(p, "Glasslands_Mudbrick_Library_Reading_Hall", W, Dp, H,
           LIB + "Reading-hall bay: two arcades of pointed mud arches, wall niches packed with manuscripts and scrolls, a palm-"
                 "wood joist roof with light holes, mats, chests, a lectern; the fire has burnt through the roof in one corner "
                 "(charred joist, ash). Open at -Y (joins Library_Facade). Missions/Historical/Mansa_Musa/Library_Manuscripts "
                 "are the rescue pickups.", enterable=True)


def golden_city_gate():
    W, Dp, H = 24, 12, 22
    p = []
    for sx in (-1, 1):
        t = box((7.0, 9.0, 18.0), loc=(sx * 8.5, 0, 9.0), color=MUD, taper=(0.8, 0.8))
        p.append(t)
        for k in range(3):
            p.append(lathe([(0.7, 0), (0.6, 1.0), (0.05, 1.6)], loc=(sx * 8.5 - 2.0 + k * 2.0, -3.4, 18.0), color=MUD, segs=6))
        p.append(mud_pinnacle(sx * 8.5, 0, 18.0, 3.4, r=1.0, color=MUDL))
        p.append(cone(0.35, 1.0, loc=(sx * 8.5, 0, 21.7), color="lmk_gilt", segs=8))
        p.append(merge(toron(sx * 8.5 - 2.5, sx * 8.5 + 2.5, -4.4, 6.0, 3, seed=sx) + toron(sx * 8.5 - 2.3, sx * 8.5 + 2.3, -4.0, 11.0, 3, seed=sx + 4) +
                       toron(sx * 8.5 - 2.0, sx * 8.5 + 2.0, -3.7, 15.5, 3, seed=sx + 8), "toron"))
    gw = wall(10.0, 15.0, 6.0, MUDL, openings=[(0, 0.0, 6.0, 10.0, "pointed")])
    p.append(gw)
    p.append(rib(6.0, 10.0, "pointed", 0.6, MUDD, y=-3.1, z0=0.0))
    mer = [lathe([(0.55, 0), (0.5, 0.8), (0.05, 1.3)], loc=(x, -2.4, 15.0), color=MUDL, segs=6) for x in (-4, -2, 0, 2, 4)]
    p.append(merge(mer, "merlons", nobevel=True))
    for sx in (-1, 1):
        lf = door_leaf(3.0, 9.0, color="lmk_wood_dk", loc=(sx * 3.0, 0.4, 0.0), rotz=(0 if sx < 0 else 180) + sx * 30)
        p += lf
    p.append(dune_around(5.5, 3.4, 2.4, 3, loc=(-8.5, -3.4, 0.0)))
    p.append(dune_around(4.0, 3.0, 1.6, 6, loc=(9.0, -3.8, 0.0)))
    p.append(dune_around(3.2, 2.4, 0.7, 8, loc=(0.0, -3.6, 0.0)))
    finish(p, "Glasslands_Golden_City_Gate", W, Dp, H,
           LIB + "Gate of the mirage golden city: two tapering mud towers with gilt finials, toron, rounded merlons, a pointed "
                 "6 x 10 gateway with studded doors standing open, glassy sand banked against it. The three Forgotten beggars "
                 "wait in front (-Y).", enterable=True)


# =====================================================================================================
# THE PALACE HALF-BURIED IN GLASS (Scheherazade)
# =====================================================================================================
BP = "Palace half-buried in the Glasslands' glass. "


def buried_palace_dome():
    W, Dp, H = 32, 32, 26
    p = []
    drum = revolve([(10.2, 0), (11.4, 0), (11.4, 7.0), (10.2, 7.0)], segs=32, color="lmk_sandstone")
    cuts = []
    for k in range(8):
        cuts += radial([cutter_xz(arch_pts(2.0, 3.6, "pointed"), y=0, depth=4, loc=(0, 0, 2.6))], 22.5 + 45 * k, 10.8)
    boolean(drum, cuts)
    p.append(drum)
    p.append(revolve([(11.3, 1.0), (11.55, 1.0), (11.55, 1.8), (11.3, 1.8)], segs=32, color="lmk_tile_blue"))
    p.append(revolve([(11.3, 5.6), (11.55, 5.6), (11.55, 6.4), (11.3, 6.4)], segs=32, color="lmk_tile_blue"))
    p.append(revolve([(10.8, 6.8), (12.0, 6.8), (12.0, 7.6), (10.8, 7.6)], segs=32, color="lmk_sandstone"))
    dome = dome_shell(11.2, 0.7, "lmk_tile_blue", e0=0, e1=90, segs=32, n=12, z0=7.4, onion=0.45)
    p.append(dome)
    ribs = []
    for k in range(16):
        a = math.radians(360 * k / 16)
        pts = []
        for e in range(0, 91, 9):
            t = math.radians(e)
            rr = 11.25 * math.cos(t) * (1 + 0.45 * math.sin(t * 2) * 0.5)
            zz = 11.25 * math.sin(t) * (1 + 0.45 * 0.6 * (e / 90.0) ** 2)
            pts.append((math.cos(a) * max(rr, 0.1), math.sin(a) * max(rr, 0.1), 7.4 + zz))
        ribs.append(tube(pts, 0.12, color="lmk_sandstone", segs=5))
    p.append(merge(ribs, "dome_ribs"))
    p.append(lathe([(0.6, 0), (0.25, 0.8), (0.6, 1.4), (0.2, 2.2), (0.05, 3.0)], loc=(0, 0, 7.4 + 11.2 * 1.27 - 0.3), color="lmk_gilt", segs=10))
    cut_hole = cutter_xz(jag(circle_pts(2.6, 0, 0, 12), 0.4, seed=7), y=0, depth=6, loc=(0, 0, 0))
    radial([cut_hole], -70, 10.5)
    xf([cut_hole], loc=(0, 0, 12.0))
    boolean(dome, [cut_hole])
    p.append(mound(lambda x, y, u: 5.0 * (1 - u ** 1.6) + 0.6 * math.sin(x * 0.4) * math.cos(y * 0.3) * (1 - u),
                   lambda t: 15.6 + 0.4 * math.sin(3 * t), nr=8, nt=40, color=DUNE))
    boolean(p[-1], [cyl(10.2, 20, loc=(0, 0, 10), segs=32)])
    p += rubble(6.0, -10.5, 3.5, 1.4, 4, "lmk_tile_blue", seed=3)
    finish(p, "Glasslands_Buried_Palace_Dome", W, Dp, H,
           BP + "The palace's great onion dome on its drum, faded blue tiles with stone ribs and a gilt finial, rising out of a "
                "glass-sand dune (dune to z~5); a broken hole in the dome's flank lets players drop into the throne room "
                "below. Pivot bottom-centre; the throne room sits under/behind it.")


def buried_palace_iwan():
    W, Dp, H = 24, 12, 24
    p = []
    pf = wall(24, 22.0, 2.4, "lmk_sandstone", openings=[(0, 0.0, 12.0, 17.0, "pointed")], y=-4.6)
    p.append(pf)
    ins = []
    for sx in (-1, 1):
        for z in (3.0, 9.0, 15.0):
            ins.append(box((3.6, 0.2, 4.4), loc=(sx * 9.2, -5.85, z), color="lmk_tile_blue" if z != 9.0 else "lmk_tile_cream"))
    ins.append(box((22.0, 0.2, 2.6), loc=(0, -5.85, 20.2), color="lmk_tile_blue"))
    p.append(merge(ins, "tile_panels", nobevel=False))
    p.append(rib(12.0, 17.0, "pointed", 0.8, "lmk_tile_cream", y=-5.9, z0=0.0))
    vt = vault(11.0, 8.0, 1.0, "lmk_sandstone", kind="pointed", z0=8.0, y=0.6)
    p.append(vt)
    for sx in (-1, 1):
        p.append(box((1.6, 9.0, 8.0), loc=(sx * 6.3, 0.6, 4.0), color="lmk_sandstone"))
    p.append(box((14.0, 1.6, 22.0), loc=(0, 5.2, 11.0), color="lmk_sandstone"))
    boolean(p[-1], [cutter_xz(arch_pts(3.2, 6.0, "pointed"), y=5.2, depth=3, loc=(0, 0, 3.0))])
    mq = []
    for k in range(5):
        w_ = 9.0 - k * 1.6
        mq.append(box((w_, 1.0, 0.6), loc=(0, -2.6 + k * 0.6, 12.4 + k * 0.9), color="lmk_tile_cream"))
    p.append(merge(mq, "muqarnas", nobevel=False))
    for sx in (-1, 1):
        p.append(cyl(1.2, 14.0, loc=(sx * 11.0, -4.6, 7.0), color="lmk_sandstone", segs=12))
        mt = cyl(1.0, 6.0, loc=(sx * 11.0, -4.6, 17.0), color="lmk_tile_blue", segs=12)
        p.append(mt)
        p.append(revolve([(1.0, 14.0), (1.7, 14.0), (1.7, 14.6), (1.0, 14.6)], segs=12, color="lmk_sandstone", loc=(sx * 11.0, -4.6, 0)))
    break_top(p[-2], 9, 13, [(9, 20.0), (11, 22.5), (13, 19.5)], y=-4.6)
    d1 = drift((0, -3.0, 0.0), 12.0, 5.6, 6.5, color=DUNE, seed=4, exp=1.6, nr=6, nt=24)
    p.append(d1)
    finish(p, "Glasslands_Buried_Palace_Iwan", W, Dp, H,
           BP + "The palace's iwan portal: a 24-wide tiled pishtaq with a 12 x 17 pointed arch, muqarnas-stepped hood, a short "
                "pointed vault behind ending in a doorway, two broken minaret shafts; a glass-sand dune fills the lower 6 studs "
                "and ramps players up into the arch. Front -Y.", enterable=True)


def buried_palace_throne_room():
    W, Dp, H = 32, 24, 20
    p = [box((32, 24, 0.6), loc=(0, 0, 0.3), color="lmk_sandstone")]
    p += flagstones(28, 22, 2.0, "lmk_tile_cream", z=0.75, seed=4, missing=0.04, color2="lmk_tile_blue", thick=0.15)
    p.append(wall(32, 18.0, 2.0, "lmk_sandstone", y=11.0, openings=[(0, 0.6, 9.0, 14.0, "pointed")]))
    p.append(box((10.0, 1.6, 15.0), loc=(0, 11.6 + 0.4, 7.5), color="lmk_tile_blue"))
    for sx in (-1, 1):
        ops = [(yy, 0.6, 3.6, 8.5, "pointed") for yy in (-6.0, 0.0, 6.0)] if sx > 0 else [(-4.0, 0.6, 4.0, 9.0, "horseshoe")]
        sw = wall(24, 18.0, 2.0, "lmk_sandstone", openings=ops)
        move(sw, rot=(0, 0, 90), loc=(sx * 15.0, 0, 0))
        p.append(sw)
    for yy in (-6.0, 0.0, 6.0):
        p.append(frame_outline([(px + yy, pz + 0.6) for (px, pz) in arch_pts(4.2, 9.0, "pointed", 10)][2:], 0.0, 0.25, "lmk_tile_cream"))
        move(p[-1], rot=(0, 0, 90), loc=(13.85, 0, 0))
    for i in range(3):
        p.append(box((9.0 - i * 1.6, 3.0 - i * 0.6, 0.6), loc=(0, 8.2 + i * 0.4, 1.05 + i * 0.6), color="lmk_marble"))
    arc = wall(32, 12.0, 1.4, "lmk_sandstone", openings=[(x, 0.0, 5.4, 9.0, "horseshoe") for x in (-12, -6, 0, 6, 12)], y=-2.0, z0=0.6)
    boolean(arc, [cutter_xz([(-16.5, 9.0), (16.5, 9.0), (16.5, 12.0), (-16.5, 12.0)], y=-2.0, depth=0.1)])
    p.append(arc)
    for x in (-9, -3, 3, 9):
        p += column(0.6, 9.0, "lmk_marble", loc=(x, -2.0, 0.75), style="slender", segs=10)
    p.append(box((32, 24, 1.2), loc=(0, 0, 18.6), color="lmk_sandstone"))
    boolean(p[-1], [cutter_xy(jag_circle(3.0, -4.0, -6.0, n=12, amt=0.3, seed=4), 17, 21)])
    p.append(drift((-4.0, -6.0, 0.75), 4.6, 4.2, 3.2, color=DUNE, seed=5))
    p.append(drift((10.0, -9.0, 0.75), 3.0, 2.0, 1.2, color=DUNE, seed=7))
    dado = []
    for (L, x, y, rz) in ((28, 0, 9.9, 0), (20, -13.9, 0, 90), (20, 13.9, 0, 90)):
        d = box((L, 0.2, 3.0), loc=(0, 0, 2.2), color="lmk_tile_blue")
        move(d, rot=(0, 0, rz), loc=(x, y, 0))
        dado.append(d)
    p.append(merge(dado, "dado"))
    finish(p, "Glasslands_Buried_Palace_Throne_Room", W, Dp, H,
           BP + "Throne room under the dome: tiled floor and dado, a horseshoe arcade on slender marble columns, a deep tiled "
                "throne niche on three marble steps at +Y (Missions/Fable/Scheherazade/Forgotten_Kings_Throne + "
                "Sleeping_Forgotten_King go there, at about (0, 9.6, 2.6)), THREE pointed door frames on the +X wall for the "
                "Story_Door props, a horseshoe doorway on -X, and glass sand poured in through a hole in the ceiling.",
           enterable=True)


# =====================================================================================================
# HALL OF TWO TRUTHS + BURIED TEMPLE (The Weigher of Hearts)
# =====================================================================================================
def hall_of_two_truths_bay():
    W, Dp, H = 24, 24, 20
    OB, BA = "lmk_obsidian", "lmk_fused"
    p = [box((24, 24, 0.6), loc=(0, 0, 0.3), color=BA)]
    p += flagstones(24, 24, 3.0, OB, z=0.75, seed=3, missing=0.0, color2=BA, thick=0.15, sink=0.0)
    for s in (-1, 1):
        wl = wall(24, 18.0, 2.0, OB)
        bands = [box((24, 0.15, 0.6), loc=(0, s * 1.05, z), color="lmk_basalt") for z in (3.0, 9.0, 15.0)]
        boolean(wl, [cutter_xz(arch_pts(4.0, 12.0, "rect"), y=s * 1.0, depth=1.2, loc=(yy, 0, 2.0)) for yy in (-6.0, 6.0)])
        xf([wl] + bands, rot=(0, 0, 90), loc=(s * 11.0, 0, 0))
        p += [wl] + bands
    for y in (-6.0, 6.0):
        for sx in (-1, 1):
            p += column(1.2, 16.0, OB, loc=(sx * 5.0, y, 0.75), style="papyrus", segs=12)
    for sx in (-1, 1):
        p.append(box((2.6, 24.0, 1.6), loc=(sx * 5.0, 0, 17.55), color=BA))
    p.append(box((24, 24, 1.2), loc=(0, 0, 19.0), color=OB))
    for s in (-1, 1):
        for yy in (-6.0, 6.0):
            sh = [box((0.5, 2.6, 0.12), loc=(s * 9.95, yy, 5.0 + k * 2.6), color="lmk_basalt") for k in range(4)]
            p.append(merge(sh, "glyph_bars"))
    p.append(box((7.0, 1.2, 0.3), loc=(0, 10.8, 0.9), color="lmk_basalt"))
    cw = crack_web((0, 0), 8, 8, color="ash_light", rays=6, rings=2, seed=5, thick=0.03)
    xf(cw, rot=(90, 0, 0), loc=(-3.0, -4.0, 0.92))
    p += cw
    finish(p, "Glasslands_Hall_of_Two_Truths_Bay", W, Dp, H,
           "Bay of the Hall of Two Truths, the black-glass underworld beneath the Glasslands (A Heart Lighter Than a Feather): "
           "polished obsidian floor, black-glass walls with recessed panels and carved bands, four papyrus columns of fused "
           "glass, a heavy ceiling. Open at +-Y: chain bays for the 12 gate rooms; stand "
           "Missions/God_Tier/The_Weigher_of_Hearts/Hour_Gate on the threshold sill at the +Y edge, Great_Scales in the last "
           "bay.", enterable=True)


def buried_temple_pylon():
    W, Dp, H = 32, 10, 22
    p = []
    for sx in (-1, 1):
        py = box((12, 8, 22), loc=(sx * 10, 0, 11), color="lmk_fused", taper=(0.82, 0.78))
        boolean(py, [cutter_xz([(-5.0, 0), (5.0, 0), (5.0, 0.3), (-5.0, 0.3)], y=-3.6, depth=1.4, loc=(sx * 10, 0, z)) for z in (12.0, 17.0)])
        if sx < 0:
            boolean(py, [cutter_xz(jag([(-17.0, 16.0), (-8.0, 22.0), (-17.0, 30.0)], 0.6, seed=2), y=0, depth=12)])
        p.append(py)
    p.append(box((8.4, 6.0, 4.0), loc=(0, 0, 14.0), color="lmk_obsidian"))
    for sx in (-1, 1):
        p.append(box((1.4, 6.0, 12.0), loc=(sx * 3.7, 0, 6.0), color="lmk_obsidian"))
    p.append(box((9.0, 6.6, 0.9), loc=(0, 0, 16.45), color="lmk_obsidian", taper=(1.05, 1.08)))
    p.append(box((5.6, 6.0, 12.0), loc=(0, 1.0, 6.0), color="void"))
    dn = mound(lambda x, y, u: 9.0 * (1 - u ** 1.5) + 0.5 * math.sin(x * 0.3), lambda t: 1.0, nr=8, nt=32, color=DUNE)
    move(dn, scale=(16.0, 5.0, 1.0), loc=(0, -0.5, 0))
    boolean(dn, [box((5.6, 14, 6.0), loc=(0, -2.0, 7.0), rot=(14, 0, 0))])
    p.append(dn)
    finish(p, "Glasslands_Buried_Temple_Pylon", W, Dp, H,
           "Entrance pylon of the buried temple of the Weigher of Hearts: two battered pylons of fused black glass with incised "
           "bands, one top sheared off, a dark doorway, all buried to ~z=9 in a glass-sand dune with a trench dug down to the "
           "door. The doorway (black void) leads to Hall_of_Two_Truths_Bay modules underground.", enterable=True)


# =====================================================================================================
# BURIED STEPPED PYRAMID (The Feathered Serpent)
# =====================================================================================================
def buried_pyramid_tier():
    W, Dp, H = 40, 20, 10
    p = []
    prof = [(-1.4, 0.0), (-1.4, 0.8), (-0.2, 6.6), (-0.2, 9.2), (0.4, 9.2), (0.4, 10.0), (10.0, 10.0), (10.0, 0.0)]
    body = extrude_x(prof, 40, "lmk_limestone")
    p.append(body)
    pan = []
    for k in range(5):
        x = -16 + k * 8
        if abs(x) < 6:
            continue
        pan.append(box((6.6, 0.4, 2.0), loc=(x, -0.35, 7.9), color="lmk_limestone_dk"))
        pan.append(box((5.4, 0.2, 1.2), loc=(x, -0.6, 7.9), color="lmk_sandstone"))
    p.append(merge(pan, "tablero_panels", nobevel=False))
    n = 13
    rise = 10.0 / n
    fl = []
    for i in range(n):
        top = (i + 1) * rise
        fl.append(nob(box((7.6, 0.77, top), loc=(0, -10.0 + 0.385 + i * 0.77, top / 2), color="lmk_limestone_dk")))
    p.append(merge(fl, "stair"))
    for sx in (-1, 1):
        alf = extrude_x([(-10.0, 0.0), (-10.0, 1.4), (0.2, 11.0), (0.2, 0.0)], 1.2, "lmk_limestone", x=sx * 4.4)
        p.append(alf)
        hd = [box((1.6, 2.0, 1.5), loc=(0, 0, 0.75), color="lmk_limestone_dk"), sphere(0.55, loc=(0, -1.0, 1.0), color="lmk_limestone_dk", segs=8, rings=5),
              box((1.2, 0.8, 0.3), loc=(0, -1.0, 0.35), color="lmk_limestone_dk")]
        for ex in (-0.45, 0.45):
            hd.append(nob(sphere(0.18, loc=(ex, -0.8, 1.35), color="obsidian", segs=6, rings=4)))
        p += xf(hd, loc=(sx * 4.4, -9.0, 0.0))
    p.append(drift((14.0, -3.0, 0.0), 6.0, 6.0, 8.0, color=DUNE, seed=3, exp=1.6))
    p.append(drift((-15.0, -2.5, 0.0), 4.6, 2.2, 3.0, color=DUNE, seed=5))
    p += rubble(-9.0, -4.0, 0.0, 1.4, 4, "lmk_limestone", seed=4)
    finish(p, "Glasslands_Buried_Pyramid_Tier", W, Dp, H,
           "One 10-tall tier of the stepped pyramid buried in the Glasslands' glass (The Fifth Sun): sloped talud and framed "
           "tablero face at y=0 (front -Y), the terrace behind (top z=10), and the central 7.6-wide stair projecting 10 in "
           "front between balustrade ramps ending in serpent heads; glass sand drifted over one end. Stack tiers each 10 up "
           "and set back so the stairs line up (or scale them down), turn copies 90 deg for the other faces, and crown it "
           "with Missions/God_Tier/The_Feathered_Serpent/Pyramid_Summit_Shrine.")


K.run_batch([
    ("library_facade", library_facade),
    ("library_tower", library_tower),
    ("library_reading_hall", library_reading_hall),
    ("golden_city_gate", golden_city_gate),
    ("buried_palace_dome", buried_palace_dome),
    ("buried_palace_iwan", buried_palace_iwan),
    ("buried_palace_throne_room", buried_palace_throne_room),
    ("hall_of_two_truths_bay", hall_of_two_truths_bay),
    ("buried_temple_pylon", buried_temple_pylon),
    ("buried_pyramid_tier", buried_pyramid_tier),
])
