"""AFTERSKY - Environment/Landmarks, the Drowned Coast: the flooded palace and throne hall (Cleopatra), the ruined plaza
with the sword plinth (King Arthur), the flooded mansion meeting hall (Nzinga), the flooded power station (Tesla) and
the Ogre Island fortress gate (Momotaro).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_coast.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

SS, SSL = "lmk_sandstone", "lmk_limestone_lt"
K.define_material("lmk_paint_band", "painted", "6b5a45", rust=0.0)
K.define_material("lmk_paint_blue", "painted", "4a5a62", rust=0.0)
WLP = 5.0
PAL = "Ptolemaic palace drowned on the Coast, floor level z=0.6, waterline z=5 (fill Terrain water to 5). "


def papyrus_col(x, y, z0, h, r=1.3, broken=None, seed=0):
    out = column(r, h, SS, loc=(x, y, z0), style="papyrus", segs=16, broken=broken, seed=seed)
    if broken is None:
        out.append(box((r * 2.4, r * 2.4, 0.6), loc=(x, y, z0 + h + 0.3), color=SS))
    for f in (0.3, 0.5, 0.62):
        if broken is None or f * h < broken - 0.5:
            out.append(nob(torus(r * (1.0 - 0.15 * f) + 0.02, 0.08, loc=(x, y, z0 + h * f), color="lmk_paint_band", seg=16, seg2=4)))
    return out


def palace_gate():
    W, Dp, H = 32, 10, 26
    p = []
    for sx in (-1, 1):
        py = box((12, 8, 24), loc=(sx * 10, 0, 12), color=SS, taper=(0.833, 0.8))
        cuts = [cutter_xz([(-0.5, 0), (0.5, 0), (0.5, 18), (-0.5, 18)], y=-3.6, depth=1.6, loc=(sx * 10 + dx, 0, 2.0)) for dx in (-3.0, 3.0)]
        cuts += [cutter_xz([(-5.0, 0), (5.0, 0), (5.0, 0.25), (-5.0, 0.25)], y=-3.5, depth=1.2, loc=(sx * 10, 0, z)) for z in (8.0, 15.0)]
        if sx > 0:
            cuts.append(cutter_xz(jag([(3.0, 17.5), (17.0, 15.0), (17.0, 30.0), (3.0, 30.0)], 0.6, seed=4), y=0, depth=12))
        boolean(py, cuts)
        p.append(py)
        if sx < 0:
            p.append(box((10.8, 7.0, 1.0), loc=(sx * 10, 0, 24.5), color=SS, taper=(1.08, 1.12)))
            p.append(box((11.6, 7.8, 0.6), loc=(sx * 10, 0, 25.3), color=SSL))
            p.append(tube([(-15.0, -3.3, 24.0), (-5.0, -3.3, 24.0)], 0.3, color=SSL, segs=6))
    p.append(box((8.4, 6.0, 4.0), loc=(0, 0, 16.0), color=SS))
    p.append(box((9.0, 6.6, 0.9), loc=(0, 0, 18.45), color=SSL, taper=(1.05, 1.08)))
    for sx in (-1, 1):
        p.append(box((1.4, 6.0, 14.0), loc=(sx * 3.7, 0, 7.0), color=SS))
    wing = slab([(-4.0, 0.0), (-1.2, 0.4), (-0.8, 0.0), (-1.2, -0.4)], 0.2, color="lmk_gilt")
    wing2 = mirror(wing, "X")
    for w in (wing, wing2):
        move(w, rot=(90, 0, 0), loc=(0, -3.1, 16.4))
    p += [wing, wing2, cyl(0.8, 0.3, loc=(0, -3.15, 16.4), rot=(90, 0, 0), color="lmk_gilt", segs=16)]
    p += door_leaf(2.9, 10.0, color="lmk_wood_dk", loc=(-3.0, -1.0, 0.0), rotz=-75)
    p += rubble_heap(13.5, -2.0, 0.0, 2.2, 1.8, 1.6, color=SS, seed=5, n=8)
    waterline(p, WLP)
    p += barnacles(-15.5, 15.5, -4.1, 1.0, WLP - 0.2, 40, seed=3)
    p += hanging_kelp(-15, 15, -4.0, 8.2, n=8, seed=4, L=(0.8, 2.4))
    finish(p, "Coast_Flooded_Palace_Gate", W, Dp, H,
           PAL + "Pylon gateway: two battered towers (12 x 8 base, 24 tall, flagpole slots, carved bands) with a cavetto "
                 "cornice, a 6 x 14 portal with a gilt winged-disc lintel, one door leaf floating ajar; the right pylon's top "
                 "has collapsed. Front -Y. Colonnade modules follow behind (+Y).", enterable=True)


def palace_colonnade():
    W, Dp, H = 32, 16, 21
    p = [box((32, 16, 0.6), loc=(0, 0, 0.3), color=SS)]
    p += flagstones(32, 16, 2.6, SSL, z=0.85, seed=4, missing=0.06, color2=SS, thick=0.25)
    for y in (-4.0, 4.0):
        for x in (-12, -4, 4, 12):
            br = 9.0 if (x, y) == (12, 4.0) else None
            p += papyrus_col(x, y, 0.85, 16.8, broken=br, seed=x)
        L = 32 if y < 0 else 24
        p.append(box((L, 2.4, 1.8), loc=((32 - L) / -2 if y > 0 else 0, y, 19.15), color=SS))
    rnd = random.Random(3)
    for k in range(8):
        x = -14 + k * 4.0
        if k in (5, 7):
            continue
        p.append(box((3.9, 12.0, 0.9), loc=(x, 0, 20.5), color=SS))
    sl = box((3.9, 12.0, 0.9), loc=(0, 0, 0), color=SS)
    move(sl, rot=(38, 0, 6), loc=(10.0, 2.0, 4.2))
    p.append(sl)
    p += rubble(13.5, 6.5, 0.85, 1.6, 6, SS, seed=4)
    for x in (-12, -4, 4):
        p.append(box((2.4, 2.4, 0.3), loc=(x, 4.0, 18.3), color="lmk_paint_blue"))
    waterline(p, WLP)
    finish(p, "Coast_Flooded_Palace_Colonnade", W, Dp, H,
           PAL + "Hypostyle bay: two rows of four papyrus columns (painted bands, one snapped), architraves at z=18.25-20, "
                 "stone roof slabs with two gaps and one slab slid down across the floor. Open at all sides: repeat along Y "
                 "between Palace_Gate and Throne_Hall, or along X for a wider hall.", enterable=True)


def palace_throne_hall():
    W, Dp, H = 32, 24, 22
    p = [box((32, 24, 0.6), loc=(0, 0, 0.3), color=SS)]
    p += flagstones(28, 24, 2.6, SSL, z=0.85, seed=6, missing=0.05, color2=SS, thick=0.25)
    p.append(box((32, 2.0, 20.0), loc=(0, 11.0, 10.0), color=SS))
    for sx in (-1, 1):
        wl = wall(24, 20.0, 2.0, SS, openings=[(yy, 15.5, 3.0, 2.2, "rect") for yy in (-8, -2, 4)])
        move(wl, rot=(0, 0, 90), loc=(sx * 15.0, 0, 0))
        p.append(wl)
    p.append(stairs(14.0, 8, 0.72, 1.0, SSL, loc=(0, -3.0, 0.85), worn=0.4, seed=5))
    p.append(box((16.0, 5.0, 6.6), loc=(0, 7.5, 3.3), color=SS))
    p.append(box((16.4, 5.4, 0.4), loc=(0, 7.5, 6.8), color=SSL))
    th = [box((4.2, 3.0, 2.0), loc=(0, 8.0, 8.0), color=SSL), box((4.2, 0.8, 7.0), loc=(0, 9.3, 10.5), color=SSL),
          box((5.0, 0.9, 0.5), loc=(0, 9.3, 14.1), color="lmk_gilt")]
    for sx in (-1, 1):
        th.append(box((0.6, 2.8, 1.4), loc=(sx * 2.2, 7.9, 9.7), color="lmk_gilt"))
        th.append(sphere(0.45, loc=(sx * 2.2, 6.6, 9.4), color="lmk_gilt", segs=10, rings=6))
    th.append(cyl(1.4, 0.2, loc=(0, 9.0, 13.4), rot=(90, 0, 0), color="lmk_gilt", segs=20))
    th.append(box((3.0, 1.4, 0.5), loc=(0, 6.0, 7.25), color=SSL))
    p += th
    for sx in (-1, 1):
        p += papyrus_col(sx * 6.5, 7.5, 7.0, 12.0, r=0.9)
        ob = cone(0.9, 5.0, loc=(sx * 4.6, 5.8, 9.5), color="lmk_granite", segs=4, rot=(0, 0, 45))
        p.append(ob)
        p.append(tube([(sx * 3.4, 9.6, 7.0), (sx * 3.6, 9.4, 14.0)], 0.07, color="lmk_gilt", segs=5))
        fan = slab([(math.cos(a) * 1.2, math.sin(a) * 1.2 + 1.0) for a in [math.pi * (0.15 + 0.7 * i / 8) for i in range(9)]] + [(0, 0)], 0.08,
                   color="lmk_gilt")
        move(fan, rot=(90, 0, 0), loc=(sx * 3.6, 9.4, 13.4))
        p.append(fan)
    for y in (-8.0, -1.5):
        for sx in (-1, 1):
            p += papyrus_col(sx * 8.0, y, 0.85, 17.4, r=1.1)
    for sx in (-1, 1):
        p.append(box((2.4, 18.0, 1.6), loc=(sx * 8.0, 1.0, 19.1), color=SS))
    for k in range(5):
        p.append(box((14.0, 3.2, 0.9), loc=(0, 3.0 + k * 1.6 * 1.25, 20.4 + (k % 2) * 0.02), color=SS) if k < 4 else None)
    roof = [box((6.6, 12.0, 0.9), loc=(sx * 11.5, 4.0, 20.45), color=SS) for sx in (-1, 1)]
    p += roof
    fs = box((14.0, 3.2, 0.9), loc=(0, 0, 0), color=SS)
    move(fs, rot=(0, 24, 30), loc=(-5.0, -7.5, 2.8))
    p.append(fs)
    p += rubble(-7.0, -9.0, 0.85, 2.0, 6, SS, seed=8)
    p += patches(-12, 12, -11, -4, 0.85, 4, seed=3, color="lmk_tide")
    waterline(p, WLP)
    finish(p, "Coast_Flooded_Palace_Throne_Hall", W, Dp, H,
           PAL + "Throne room: eight worn steps rise out of the water (z=0.85 -> 6.6) to a dais with a stone-and-gilt throne, "
                 "sun disc, footstool, fans and two small obelisks; papyrus columns, clerestory slots, the front half of the "
                 "roof has fallen in. Missions/Historical/Cleopatra/Rolled_Carpet lies on the steps (about (0, 0.5, 4.5)). "
                 "Open at -Y to join Palace_Colonnade.", enterable=True)


# =====================================================================================================
# RUINED PLAZA + SWORD PLINTH (King Arthur)
# =====================================================================================================
WLA = 1.0
PLZ = "Ruined coastal plaza at the edge of the misty lake; ground z=0, tide line z=1. "


def plaza_plinth():
    W, Dp, H = 16, 16, 5
    p = []
    sizes = (16.0, 13.2, 10.6, 8.4)
    for i, s in enumerate(sizes):
        b = box((s, s, 1.2), loc=(0, 0, 0.6 + i * 1.2), color="lmk_granite" if i % 2 else "lmk_limestone")
        cuts = []
        rnd = random.Random(i + 3)
        for k in range(3):
            a = rnd.uniform(0, TAU)
            cuts.append(cutter_xy(jag_circle(rnd.uniform(0.6, 1.2), math.cos(a) * s / 2, math.sin(a) * s / 2, n=8, amt=0.4, seed=k + i),
                                  0.4 + i * 1.2 + 0.5, 2 + i * 1.2 + 1))
        boolean(b, cuts)
        p.append(b)
    p.append(drift((-5.5, -5.0, 0.0), 2.6, 1.8, 0.9, color="sand", seed=3))
    p.append(drift((5.0, 4.8, 1.2), 1.6, 2.0, 0.6, color="sand", seed=5))
    p += patches(-4, 4, -4, 4, 4.8, 3, seed=4, size=(0.6, 1.4), color="lmk_moss")
    p += patches(-7.5, 7.5, -7.5, 7.5, 1.2, 5, seed=6, size=(0.6, 1.6), color="lmk_moss")
    p.append(chunk((1.4, 1.0, 0.8), loc=(6.5, -6.6, 0.4), color="lmk_limestone", seed=7))
    waterline(p, WLA, band=0.6)
    p += hanging_kelp(-7.9, 7.9, -8.0, 1.1, n=5, seed=2, L=(0.3, 0.9))
    finish(p, "Coast_Ruined_Plaza_Plinth", W, Dp, H,
           PLZ + "Four-tier stepped stone plinth (16 -> 8.4 square, top at z=4.8), chipped edges, sand drifts and lichen. Put "
                 "Missions/Fable/King_Arthur/Sword_in_the_Anvil on the top (its paving base fits the 8.4 top). Centre of "
                 "Plaza_Paving.")


def plaza_paving():
    W, Dp, H = 32, 32, 5
    p = [box((32, 32, 0.4), loc=(0, 0, 0.2), color="lmk_limestone_dk")]
    p += flagstones(32, 32, 3.2, "lmk_limestone", z=0.6, seed=8, missing=0.12, color2="lmk_granite", thick=0.2, sink=0.2)
    for (x, y, r) in ((-9, 8, 3.6), (8, -10, 3.0), (11, 9, 2.6)):
        p.append(drift((x, y, 0.4), r, r * 0.7, 0.7, color="sand", seed=int(x)))
    for i, (x, y, rz) in enumerate(((-6, -6, 30), (-3.5, -8, 70))):
        d = cyl(1.1, 2.4, color="lmk_limestone", segs=14)
        move(d, rot=(90, 0, rz), loc=(x, y, 1.6))
        p.append(d)
    p += column(1.1, 4.5, "lmk_limestone", loc=(-10, -10, 0.6), style="tuscan", broken=4.5, seed=2)
    lp = [lathe([(0.35, 0), (0.25, 0.4), (0.12, 1.0), (0.1, 6.0)], color="lmk_iron", segs=8)]
    lp.append(cone(0.5, 0.6, loc=(0, 0, 6.2), color="lmk_iron", segs=6))
    xf(lp, rot=(0, 78, 25), loc=(9.0, 3.0, 1.0))
    p += lp
    p.append(lathe([(0.45, 0), (0.45, 0.5)], loc=(8.0, 2.6, 0.6), color="lmk_iron", segs=8))
    bench = [box((5.0, 1.2, 0.3), loc=(0, 0, 1.4), color="lmk_limestone"), box((0.8, 1.0, 1.3), loc=(-2.0, 0, 0.65), color="lmk_limestone"),
             box((0.8, 1.0, 1.3), loc=(2.0, 0, 0.65), color="lmk_limestone")]
    p += xf(bench, rot=(0, 0, 90), loc=(-13.0, 0.0, 0.6))
    p += patches(-15, 15, -15, 15, 0.62, 7, seed=4, size=(1.0, 2.6), color="lmk_tide")
    p += puddles(-14, 14, -14, 14, 0.62, 4, seed=7, size=(1.2, 2.6))
    p += rubble(12.0, -4.0, 0.6, 2.2, 7, "lmk_limestone", seed=5)
    finish(p, "Coast_Ruined_Plaza_Paving", W, Dp, H,
           PLZ + "Plaza paving tile: big flagstones (top z=0.6) with gaps and sunk slabs, sand drifts, tide pools, fallen column "
                 "drums and a broken column, a toppled iron lamp post, stone bench. Tile around Plaza_Plinth (which sits on the "
                 "centre tile, flagstones removed underneath is not needed: the plinth covers them).")


def plaza_arcade():
    W, Dp, H = 32, 8, 18
    p = []
    fw = wall(32, 15.0, 1.6, "lmk_limestone", openings=[(x, 0.0, 6.0, 11.0, "round") for x in (-12, -4, 4, 12)], y=-2.8)
    break_top(fw, -16, 16, ragged_line(-16, 16, 15.0, 0.3, seed=2)[:-6] + [(8.0, 14.6), (9.5, 10.5), (12.0, 8.0), (14.5, 9.0), (16, 6.5)], y=-2.8)
    p.append(fw)
    p.append(box((32, 2.0, 0.6), loc=(0, -2.8, 12.0), color="lmk_limestone_dk"))
    boolean(p[-1], [box((8.0, 4, 2), loc=(14.0, -2.8, 12.0))])
    bw = wall(32, 14.0, 1.2, "lmk_limestone", openings=[(-8, 0.0, 3.4, 8.0, "round"), (8, 0.0, 3.4, 8.0, "round")], y=3.4)
    break_top(bw, -16, 16, ragged_line(-16, 16, 11.0, 2.0, seed=5, step=2.5), y=3.4)
    p.append(bw)
    vt = vault(5.0, 32, 0.6, "lmk_limestone", kind="round", z0=10.0, axis="X", y=0.3)
    boolean(vt, [box((12, 10, 10), loc=(12.0, 0, 12))])
    p.append(vt)
    p += rubble_heap(12.5, -1.0, 0.0, 3.2, 2.6, 2.4, color="lmk_limestone", seed=4, n=10)
    p.append(box((32, 8, 0.4), loc=(0, 0, 0.2), color="lmk_limestone_dk"))
    p += ivy_curtain(-14, -6, -3.7, 14.6, 4.0, n=4, seed=3, color="lmk_moss")
    waterline(p, WLA, band=0.6)
    finish(p, "Coast_Ruined_Plaza_Arcade", W, Dp, H,
           PLZ + "Ruined arcade edging the plaza: four round arches (6 x 11) on piers with a barrel-vaulted walk behind, the "
                 "+X end collapsed into a rubble heap, moss curtains. Front -Y faces the plaza; line the plaza edges with it.",
           enterable=True)


# =====================================================================================================
# FLOODED MANSION (Nzinga)
# =====================================================================================================
def mansion_meeting_hall():
    W, Dp, H = 32, 24, 18
    WLN = 2.2
    p = [box((32, 24, 0.6), loc=(0, 0, 0.3), color="lmk_concrete_dk")]
    p += flagstones(30.4, 22.4, 2.4, "lmk_parquet", z=0.75, seed=3, missing=0.08, thick=0.15, color2="lmk_wood_dk")
    fw = wall(32, 16.6, 0.8, "lmk_plaster", openings=[(x, 2.0, 4.0, 10.0, "segmental") for x in (-10, 0, 10)], y=-11.6, z0=0.6)
    p.append(fw)
    for i, x in enumerate((-10, 0, 10)):
        p += window(x, 2.6, 4.0, 10.0, "segmental", -11.6, color="lmk_paint_white", glass="lmk_glass", mullions=1, broken=0.6, seed=i, r=0.1)
    bw = wall(32, 16.6, 0.8, "lmk_plaster", openings=[(-10, 0.0, 3.0, 8.0, "rect"), (10, 0.0, 3.0, 8.0, "rect")], y=11.6, z0=0.6)
    p.append(bw)
    for sx in (-1, 1):
        sw = wall(22.4, 16.6, 0.8, "lmk_plaster", openings=[(0, 0.0, 5.0, 9.0, "rect")] if sx < 0 else [], z0=0.6)
        move(sw, rot=(0, 0, 90), loc=(sx * 15.6, 0, 0))
        p.append(sw)
    pan = []
    for (L, x, y, rz) in ((32, 0, -11.1, 0), (32, 0, 11.1, 0), (22.4, -15.1, 0, 90), (22.4, 15.1, 0, 90)):
        a = box((L, 0.25, 4.0), loc=(0, 0, 2.6), color="lmk_wood_dk")
        b = box((L, 0.35, 0.3), loc=(0, 0, 4.7), color="lmk_wood_dk")
        xf([a, b], rot=(0, 0, rz), loc=(x, y, 0))
        pan += [a, b]
    p.append(merge(pan, "wainscot", nobevel=False))
    fp = [box((6.0, 1.6, 4.4), loc=(0, 10.4, 2.8), color="lmk_marble"), box((6.8, 2.0, 0.4), loc=(0, 10.3, 5.2), color="lmk_marble"),
          box((3.0, 1.0, 2.6), loc=(0, 10.2, 1.9), color="soot"), box((7.0, 1.6, 11.0), loc=(0, 11.0, 11.0), color="lmk_plaster")]
    p += fp
    for x in (-8, 8):
        p.append(box((3.4, 0.3, 4.4), loc=(x, 11.0, 9.0), color="lmk_gilt"))
        p.append(box((2.8, 0.15, 3.8), loc=(x, 10.85, 9.0), color="charcoal"))
    p.append(box((32, 24, 0.8), loc=(0, 0, 17.6), color="lmk_plaster"))
    for (L, x, y, rz) in ((32, 0, -11.0, 0), (32, 0, 11.0, 0), (22.4, -15.0, 0, 90), (22.4, 15.0, 0, 90)):
        c = box((L, 0.9, 0.7), loc=(0, 0, 16.8), color="lmk_plaster")
        move(c, rot=(0, 0, rz), loc=(x, y, 0))
        p.append(c)
    p.append(cyl(1.5, 0.3, loc=(0, 0, 17.05), color="lmk_plaster", segs=16))
    p += chandelier(0, 0, 16.9, R=2.2, arms=6, seed=6)
    p.append(box((5.0, 3.6, 0.8), loc=(8.0, -4.0, 1.2), rot=(14, 30, 8), color="lmk_plaster"))
    for i, (x, y, rz, tip) in enumerate(((-6.0, -7.0, 20, 90), (7.0, 6.5, 200, 0), (-11.0, 5.0, 80, 90))):
        c = [box((1.6, 1.6, 0.3), loc=(0, 0, 1.6), color="lmk_wood_dk"), box((1.6, 0.25, 2.2), loc=(0, 0.7, 2.8), color="lmk_wood_dk")]
        for (dx, dy) in ((-0.65, -0.65), (0.65, -0.65), (-0.65, 0.65), (0.65, 0.65)):
            c.append(nob(box((0.18, 0.18, 1.5), loc=(dx, dy, 0.75), color="lmk_wood_dk")))
        p += xf(c, rot=(tip, 0, rz), loc=(x, y, 0.75 + (0.8 if tip else 0)))
    waterline(p, WLN, band=0.7)
    finish(p, "Coast_Flooded_Mansion_Meeting_Hall", W, Dp, H,
           "Meeting hall of the flooded governor's mansion on the Coast: parquet (z=0.9) under ankle-deep water (waterline "
           "z=2.2), wainscot panelling, three tall windows (-Y), marble fireplace and two empty gilt picture frames on the +Y "
           "wall, double doorway on -X, plaster cornice, chandelier, fallen ceiling plaster, toppled chairs. Place "
           "Missions/Historical/Nzinga/Long_Meeting_Table along Y in the centre with the single Mansion_Chair at its head.",
           enterable=True)


# =====================================================================================================
# FLOODED POWER STATION (Tesla)
# =====================================================================================================
def power_station_turbine_hall():
    W, Dp, H = 32, 24, 26
    WLT = 4.0
    p = [box((32, 24, 0.6), loc=(0, 0, 0.3), color="lmk_concrete_dk")]
    bw = wall(32, 24.0, 1.2, "lmk_brick", openings=[(x, 6.0, 4.0, 12.0, "round") for x in (-10, 0, 10)], y=11.4, z0=0.6)
    p.append(bw)
    sw = wall(22.8, 24.0, 1.2, "lmk_brick", openings=[(-4.0, 6.0, 4.0, 12.0, "round"), (5.0, 0.0, 6.0, 9.0, "rect")], z0=0.6)
    move(sw, rot=(0, 0, 90), loc=(-15.4, -0.6, 0))
    p.append(sw)
    for i, x in enumerate((-10, 0, 10)):
        gl = []
        for k in range(3):
            for j in range(5):
                if random.Random(i * 31 + k * 7 + j).random() < 0.55:
                    continue
                gl.append(box((1.2, 0.05, 2.0), loc=(x - 1.3 + k * 1.3, 11.3, 7.2 + j * 2.1), color="lmk_glass"))
        frm = [box((0.12, 0.2, 11.5), loc=(x - 0.65 + k * 1.3, 11.3, 11.9), color="lmk_truss") for k in range(2)]
        frm += [box((3.8, 0.2, 0.12), loc=(x, 11.3, 7.0 + j * 2.1), color="lmk_truss") for j in range(6)]
        p.append(merge(gl + frm, "glazing"))
    for x in (-15.2, 0.0, 15.2):
        for y in (-11.2, 11.2):
            if (x, y) == (-15.2, 11.2):
                continue
            p.append(box((0.9, 0.9, 24.0), loc=(x, y, 12.6), color="lmk_truss"))
    for y in (-10.2, 10.2):
        p.append(box((32, 0.8, 0.9), loc=(0, y, 19.0), color="lmk_truss"))
        for x in (-15.2, 0.0, 15.2):
            p.append(wedge((0.8, 1.2, 1.2), loc=(x, y + (0.4 if y < 0 else -0.4), 17.9), rot=(180, 0, 0 if y < 0 else 180), color="lmk_truss"))
    p.append(box((1.6, 21.0, 1.4), loc=(-3.0, 0, 20.2), color="paint_yellow"))
    p.append(box((2.4, 1.6, 1.2), loc=(-3.0, 1.5, 19.0), color="lmk_truss"))
    p += chain((-3.0, 1.5, 18.4), (-2.6, 1.5, 9.0), sag=0.2, r=0.1, color="lmk_iron")
    p.append(torus(0.6, 0.15, loc=(-2.6, 1.5, 8.4), rot=(90, 0, 0), arc=270, color="lmk_iron", seg=12, seg2=5))
    p.append(box((18.0, 8.0, 2.6), loc=(0, -1.0, 1.9), color="lmk_concrete"))
    gen = [cyl(3.0, 9.0, loc=(-3.0, -1.0, 6.4), rot=(0, 90, 0), color="paint_green", segs=24),
           cyl(2.4, 6.0, loc=(4.5, -1.0, 5.8), rot=(0, 90, 0), color="paint_green", segs=24),
           cyl(1.0, 16.0, loc=(0.5, -1.0, 6.0), rot=(0, 90, 0), color="steel_dark", segs=12)]
    for x in (-7.5, -3.0, 1.5, 7.5):
        gen.append(cyl(3.3 if x < 2 else 2.7, 0.4, loc=(x, -1.0, 6.4 if x < 2 else 5.8), rot=(0, 90, 0), color="lmk_truss", segs=24))
    gen += EA.rivet_row((-7.3, -1.0, 9.6), (1.3, -1.0, 9.6), 9, axis="Z", r=0.1, h=0.12)
    p += gen
    p.append(tube([(6.0, -1.0, 8.0), (6.0, -1.0, 11.0), (6.0, 6.0, 11.0), (6.0, 10.6, 11.0)], 0.6, color="lmk_truss", segs=10))
    p.append(tube([(-14.0, -6.0, 0.6), (-14.0, -6.0, 8.0), (-8.0, -6.0, 8.0)], 0.4, color="lmk_truss", segs=8))
    for i in range(3):
        x = 9.5 + i * 2.2
        p.append(box((2.0, 1.0, 6.0), loc=(x, -10.0, 3.6), color="paint_green"))
        p.append(box((1.6, 0.1, 1.2), loc=(x, -10.55, 4.6), color="glass_dark"))
    for x in (-12, -6, 0, 6, 12):
        p.append(beam((x, -11.6, 24.0), (x, 11.6, 24.0), 0.5, 0.8, color="lmk_truss"))
    rnd = random.Random(4)
    sh = []
    for x in (-12, -6, 0, 6, 12):
        for y in (-8, 0, 8):
            if rnd.random() < 0.45:
                continue
            sh.append(box((5.8, 7.8, 0.12), loc=(x, y, 24.5), color="enva_galv_rusty"))
    p.append(merge(sh, "roof_sheets"))
    for (x, y, L) in ((-8, 3, 10), (2, -6, 14), (10, 5, 8)):
        p.append(tube([(x, y, 24.0), (x + 0.8, y + 0.3, 24 - L * 0.6), (x + 0.2, y - 0.4, 24 - L)], 0.12, color="rubber", segs=5, smooth=3))
    waterline(p, WLT)
    finish(p, "Coast_Flooded_Power_Station_Turbine_Hall", W, Dp, H,
           "Turbine hall of the flooded power station on the Coast (end of Wardenclyffe): brick walls with tall arched steel "
           "windows (+Y and -X, side door), steel frame, crane rails with a yellow gantry and hook, a green turbine-generator "
           "set on its plinth, switch cabinets, pipes, gaps in the roof sheets, loose cables hanging (the arena for the cable "
           "Forgotten). Floor z=0.6, flooded to z=4. Open at -Y and +X to extend the hall.", enterable=True)


# =====================================================================================================
# OGRE ISLAND FORTRESS GATE (Momotaro)
# =====================================================================================================
def ogre_fortress_gate():
    W, Dp, H = 32, 16, 24
    p = []
    for sx in (-1, 1):
        base = box((10.0, 14.0, 9.0), loc=(sx * 11.0, 0, 4.5), color="lmk_granite", taper=(0.86, 0.86))
        p.append(base)
        rnd = random.Random(sx + 4)
        stones = []
        for i in range(6):
            for j in range(4):
                z = 0.9 + j * 2.1
                f = 1 - 0.14 * z / 9.0
                x = sx * 11.0 + (-4.2 + i * 1.7) * f + rnd.uniform(-0.2, 0.2)
                stones.append(chunk((1.6, 0.6, 1.9), loc=(x, -7.0 * f - 0.2 + 0.63 * z / 9.0 * 0, z), rot=(-8, 0, 0), color="lmk_granite", seed=i * 7 + j,
                                    noise_amt=0.06))
        p.append(merge(stones, "ishigaki"))
    p.append(box((28.0, 10.0, 0.8), loc=(0, 0, 9.4), color="lmk_wood_dk"))
    yw = wall(28.0, 7.4, 0.6, "lmk_plaster", openings=[(x, 2.6, 1.0, 1.0, "rect") for x in (-10, -6, -2, 2, 6, 10)], y=-4.7, z0=9.8)
    p.append(yw)
    p.append(wall(28.0, 7.4, 0.6, "lmk_plaster", y=4.7, z0=9.8))
    for sx in (-1, 1):
        p.append(box((0.6, 9.4, 7.4), loc=(sx * 13.7, 0, 13.5), color="lmk_plaster"))
    posts = [box((0.6, 0.7, 7.4), loc=(x, -5.05, 13.5), color="lmk_wood_dk") for x in (-14, -8, -4, 0, 4, 8, 14)]
    posts += [box((28.4, 0.7, 0.6), loc=(0, -5.05, z), color="lmk_wood_dk") for z in (10.2, 17.0)]
    p.append(merge(posts, "timber", nobevel=False))
    roof = curved_roof(31.0, 13.0, 5.6, "lmk_roof_tile", z0=17.2, lift=1.2, ridge_w=20.0, T=0.6)
    p.append(roof)
    p.append(box((20.6, 0.6, 0.8), loc=(0, 0, 22.9), color="lmk_roof_tile"))
    for sx in (-1, 1):
        p.append(cone(0.45, 1.4, loc=(sx * 10.3, 0, 23.4), rot=(0, sx * -40, 0), color="lmk_iron", segs=6))
    for sx in (-1, 1):
        p.append(box((1.2, 1.2, 9.0), loc=(sx * 5.6, -3.0, 4.5), color="lmk_wood_dk"))
    p.append(box((12.4, 1.2, 1.2), loc=(0, -3.0, 9.0), color="lmk_wood_dk"))
    for k, (hx, rz) in enumerate(((-5.0, 0.0), (5.0, 180 + 35))):
        lf = [box((5.0, 0.6, 8.4), loc=(2.5, 0, 4.3), color="lmk_wood_dk")]
        sp = [nob(cone(0.18, 0.5, loc=(0.6 + i * 1.0, -0.5, 1.5 + j * 1.6), rot=(90, 0, 0), color="lmk_iron", segs=5)) for i in range(4) for j in range(5)]
        lf.append(merge(sp, "spikes"))
        lf += [box((5.0, 0.15, 0.35), loc=(2.5, -0.35, z), color="lmk_iron") for z in (1.4, 4.3, 7.2)]
        p += xf(lf, rot=(0, 0, rz), loc=(hx, -2.0, 0.0))
    p.append(box((12.0, 16.0, 0.4), loc=(0, 0, 0.2), color="lmk_granite"))
    p += rubble(-2.0, -6.0, 0.4, 2.0, 5, "lmk_granite", seed=3)
    waterline(p, 1.5, band=0.8)
    p += moss_on([roof], thresh=0.85, thick=0.05, seed=5, ragged=0.3)
    finish(p, "Coast_Ogre_Island_Fortress_Gate", W, Dp, H,
           "Main gate of the ogres' fortress on Ogre Island in the Ash Sea: battered dry-stone (ishigaki) bastions, a timber "
           "and white-plaster gatehouse with gun ports over the passage, sweeping tiled roof, huge spiked doors (one leaf "
           "forced open). Passage 10 wide x 9 tall; front -Y. Tide line z=1.5.", enterable=True)


K.run_batch([
    ("palace_gate", palace_gate),
    ("palace_colonnade", palace_colonnade),
    ("palace_throne_hall", palace_throne_hall),
    ("plaza_plinth", plaza_plinth),
    ("plaza_paving", plaza_paving),
    ("plaza_arcade", plaza_arcade),
    ("mansion_meeting_hall", mansion_meeting_hall),
    ("power_station_turbine_hall", power_station_turbine_hall),
    ("ogre_fortress_gate", ogre_fortress_gate),
])
