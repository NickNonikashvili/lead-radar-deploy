"""AFTERSKY - Environment/Landmarks, below ground: the flooded theater in the Underway with its one working spotlight
(Houdini), the old computing hall in the Underway (Ada Lovelace) and the Lord Below's palace hall at the bottom of the
Endless Descent (The Lord Below).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_underway.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

K.define_material("lmk_cream", "concrete", "a39b88")
WLT = 2.5
THE = "Flooded Victorian theater in the Underway; stage deck z=4, stalls floor z=0.6, waterline z=2.5. "


def _theater_seat(x, y, z, rnd, rz=0.0):
    up = rnd.random() < 0.6
    out = [box((1.3, 1.0, 0.3), loc=(0, 0.1 if up else -0.1, 1.1 if not up else 1.0), rot=(70 if up else 0, 0, 0), color="lmk_velvet"),
           box((1.3, 0.25, 1.3), loc=(0, 0.55, 1.75), rot=(-8, 0, 0), color="lmk_velvet"),
           box((0.12, 1.0, 1.4), loc=(-0.7, 0.1, 0.7), color="lmk_iron"), box((0.12, 1.0, 1.4), loc=(0.7, 0.1, 0.7), color="lmk_iron")]
    for o in out:
        nob(o)
    return xf(out, rot=(0, 0, rz), loc=(x, y, z))


def theater_stage():
    W, Dp, H = 32, 20, 8
    p = [box((32, 20, 0.6), loc=(0, 0, 0.3), color="lmk_concrete_dk")]
    p.append(box((30, 14.0, 3.0), loc=(0, 3.0, 2.1), color="lmk_wood_dk"))
    rnd = random.Random(4)
    pl = []
    for k in range(18):
        x = -14.6 + k * (29.2 / 17)
        if k in (8, 9):
            pl.append(box(((29.2 / 17) - 0.06, 6.0, 0.35), loc=(x, 6.0, 3.82), color="lmk_wood"))
            pl.append(box(((29.2 / 17) - 0.06, 4.0, 0.35), loc=(x, -2.0, 3.82), color="lmk_wood"))
            continue
        if rnd.random() < 0.06:
            continue
        pl.append(box(((29.2 / 17) - 0.06, 14.0, 0.35), loc=(x, 3.0, 3.82 + rnd.uniform(-0.03, 0.03)), color="lmk_wood"))
    p.append(merge(pl, "boards"))
    p.append(box((3.4, 4.0, 0.3), loc=(0, 1.9, 3.1), rot=(-20, 0, 0), color="lmk_wood"))
    p.append(box((30.4, 0.5, 3.6), loc=(0, -4.1, 2.4), color="lmk_wood_dk"))
    pan = [box((2.6, 0.12, 2.4), loc=(-13.5 + k * 3.0, -4.4, 2.4), color="lmk_gilt") for k in range(10)]
    p.append(merge(pan, "apron_panels"))
    fl = []
    for k in range(14):
        x = -13 + k * 2.0
        fl.append(box((1.2, 0.8, 0.6), loc=(x, -3.6, 4.3), rot=(-30, 0, 0), color="lmk_iron"))
        fl.append(box((1.0, 0.05, 0.4), loc=(x, -3.25, 4.45), rot=(-30, 0, 0), color="glass_dark"))
    p.append(merge(fl, "footlights"))
    p.append(box((32, 0.8, 3.0), loc=(0, -9.6, 2.1), color="lmk_wood_dk"))
    p.append(box((32, 1.0, 0.3), loc=(0, -9.6, 3.75), color="lmk_gilt"))
    for sx in (-1, 1):
        p.append(stairs(3.0, 5, 0.68, 0.9, "lmk_wood_dk", loc=(sx * 13.6, -8.6, 0.6), worn=0.2, seed=sx))
    for i in range(5):
        ms = [cyl(0.05, 2.8, loc=(0, 0, 1.4), color="lmk_iron", segs=4), box((1.1, 0.05, 0.8), loc=(0, 0, 2.9), rot=(-20, 0, 0), color="lmk_iron")]
        tip = rnd.choice([0, 0, 80])
        p += xf(ms, rot=(tip, 0, rnd.uniform(-30, 30)), loc=(-9 + i * 4.0, -6.8 + rnd.uniform(-0.6, 0.6), 0.6 + (0.3 if tip else 0)))
    pia = [box((5.0, 2.0, 4.2), loc=(0, 0, 2.1), color="lmk_wood_dk"), box((5.0, 1.2, 0.3), loc=(0, -1.4, 2.6), color="lmk_wood_dk"),
           box((4.6, 0.6, 0.14), loc=(0, -1.3, 2.8), color="bone_white")]
    p += xf(pia, rot=(0, 8, 14), loc=(9.0, -6.6, 0.4))
    waterline(p, WLT, band=0.8)
    finish(p, "Underway_Flooded_Theater_Stage", W, Dp, H,
           THE + "Stage deck (30 x 14, boards with a gap and a sagging trapdoor) with a gilt-panelled apron, dead footlights, side "
                 "steps and a flooded orchestra pit in front (music stands, a sunk upright piano). Put "
                 "Missions/Historical/Houdini/Stage_Handcuffs centre stage at about (0, 2, 4.0). Proscenium sits on the stage's "
                 "back edge (+Y, y=10); Stalls in front of the pit (-Y).", enterable=True)


def theater_proscenium():
    W, Dp, H = 32, 6, 32
    p = []
    fw = wall(32, 32, 1.6, "lmk_cream", openings=[(0, 4.0, 24.0, 21.0, "segmental")], y=-0.6)
    p.append(fw)
    ol = [(px, 4.0 + pz) for (px, pz) in arch_pts(24.0, 21.0, "segmental", 16)]
    p.append(frame_outline(ol[2:] + [ol[0], ol[1], ol[2]], -1.5, 0.35, "lmk_gilt"))
    ol2 = [(px, 4.0 + pz) for (px, pz) in arch_pts(25.6, 22.0, "segmental", 16)]
    p.append(frame_outline(ol2[2:], -1.6, 0.25, "lmk_gilt"))
    p.append(lathe([(1.2, 0), (1.5, 0.25), (1.5, 0.35), (1.0, 0.5)], loc=(0, -1.4, 26.6), rot=(90, 0, 0), color="lmk_gilt", segs=16, scale=(1.0, 1.4, 1.0)))
    for sx in (-1, 1):
        p.append(box((1.8, 1.0, 24.0), loc=(sx * 14.2, -1.6, 12.0 + 4.0), color="lmk_cream"))
        p.append(box((2.4, 1.4, 1.2), loc=(sx * 14.2, -1.7, 28.4), color="lmk_gilt"))
        p.append(box((2.4, 1.4, 1.0), loc=(sx * 14.2, -1.7, 4.5), color="lmk_gilt"))
        for z in (9.0, 15.0, 21.0):
            p.append(nob(ico(0.45, loc=(sx * 14.2, -2.2, z), color="lmk_gilt", subdiv=1)))
    p.append(box((32, 2.2, 1.4), loc=(0, -1.0, 30.0), color="lmk_cream"))
    p.append(box((32, 2.6, 0.5), loc=(0, -1.2, 31.6), color="lmk_gilt"))
    rnd = random.Random(3)
    val = sheet(24.0, 3.2, nx=24, ny=4, thickness=0.08, color="lmk_curtain",
                shape=lambda u, v: (0, 0.3 * math.sin(u * 40) * v, 0.8 * abs(math.sin(u * math.pi * 6)) * v))
    move(val, loc=(0, 1.0, 25.2))
    p.append(val)
    cl = sheet(7.0, 18.5, nx=10, ny=18, thickness=0.08, color="lmk_curtain",
               shape=lambda u, v: (1.4 * v * v * (1 - u), 0.45 * math.sin(u * 14 + v), (0.0 if u < 0.6 else -2.5 * (u - 0.6) * v * 0)))
    move(cl, loc=(-8.6, 1.2, 23.6))
    p.append(cl)
    cr = sheet(5.0, 9.0, nx=8, ny=10, thickness=0.08, color="lmk_curtain",
               shape=lambda u, v: (-0.4 * v * u, 0.35 * math.sin(u * 12), 0))
    for v in cr.data.vertices:
        if v.co.z < -6.0:
            v.co.z += random.Random(int(v.co.x * 10)).uniform(0, 2.0)
    move(cr, loc=(9.8, 1.2, 23.6))
    p.append(cr)
    p.append(tube([(8.0, 1.6, 23.6), (8.6, 1.8, 18.0), (9.4, 1.6, 11.0), (9.8, 1.2, 5.6)], 0.05, color="lmk_curtain", segs=4, smooth=2))
    p.append(box((26.0, 0.3, 0.3), loc=(0, 2.4, 24.0), color="lmk_iron"))
    for k, x in enumerate((-9, -5, -1, 3, 7)):
        sp = [cyl(0.45, 1.2, loc=(0, 0, 0), rot=(70, 0, 0), color="lmk_iron", segs=10), cyl(0.4, 0.1, loc=(0, -0.55, -0.2), rot=(70, 0, 0), color="glass_dark", segs=10)]
        p += xf(sp, rot=(0, 0, rnd.uniform(-15, 15)), loc=(x, 2.4, 23.3))
    p.append(tube([(-3.0, 2.4, 23.6), (-2.6, 2.6, 19.0), (-2.9, 2.4, 15.5)], 0.05, color="rubber", segs=4, smooth=2))
    waterline(p, WLT, band=0.8)
    finish(p, "Underway_Flooded_Theater_Proscenium", W, Dp, H,
           THE + "Proscenium wall: 24 x 21 segmental arch (stage level z=4) in a gilt frame with a blank cartouche, pilasters, "
                 "torn red curtains (one drape ripped short), scalloped valance, a lighting batten of dead lamps behind the arch. "
                 "Faces -Y (the audience); stands on the back edge of Theater_Stage.")


def theater_stalls():
    W, Dp, H = 32, 24, 8
    p = []
    prof = [(-12.0, 0.0), (-12.0, 0.6)]
    nrow = 11
    for i in range(nrow):
        y1 = -12.0 + (i + 1) * 2.1
        prof.append((y1, 0.6 + i * 0.42))
        prof.append((y1, 0.6 + (i + 1) * 0.42))
    prof += [(12.0, 0.6 + nrow * 0.42), (12.0, 0.0)]
    body = extrude_x(prof, 32, "lmk_wood_dk")
    p.append(body)
    rnd = random.Random(6)
    seats = []
    for i in range(nrow):
        y = -12.0 + i * 2.1 + 1.0
        z = 0.6 + i * 0.42
        for k in range(20):
            x = -14.6 + k * 1.55
            if abs(abs(x) - 8.0) < 1.1:
                continue
            if rnd.random() < 0.18:
                continue
            seats += _theater_seat(x, y, z, rnd, rz=rnd.uniform(-4, 4))
    p.append(merge(seats, "seats"))
    lamps = []
    for sx in (-1, 1):
        for i in range(0, nrow, 3):
            lamps.append(box((0.3, 0.3, 0.6), loc=(sx * 8.0 + sx * 0.9, -12.0 + i * 2.1 + 1.0, 0.6 + i * 0.42 + 1.2), color="lmk_brass"))
    p.append(merge(lamps, "aisle_lamps"))
    waterline(p, WLT, band=0.8)
    finish(p, "Underway_Flooded_Theater_Stalls", W, Dp, H,
           THE + "Raked stalls: eleven rows of folding velvet seats on wooden tiers rising toward +Y (z=0.6 -> 5.2), aisles at "
                 "x=+-8, brass aisle lamps; the front rows are drowned (waterline z=2.5). Faces -Y: the orchestra pit / stage "
                 "is at its -Y edge. Theater_Balcony overhangs the back rows.", enterable=True)


def theater_balcony():
    W, Dp, H = 32, 12, 18
    p = []
    for x in (-10, 0, 10):
        p.append(cyl(0.3, 9.0, loc=(x, -3.6, 4.5), color="lmk_iron", segs=10))
        p.append(lathe([(0.5, 0), (0.6, 0.5), (0.3, 0.8)], loc=(x, -3.6, 8.2), color="lmk_gilt", segs=10))
    prof = [(-5.6, 8.6), (-5.6, 9.4)]
    for i in range(4):
        y1 = -5.6 + (i + 1) * 2.6
        prof += [(y1, 9.4 + i * 0.9), (y1, 9.4 + (i + 1) * 0.9)]
    prof += [(6.0, 9.4 + 4 * 0.9), (6.0, 8.6)]
    p.append(extrude_x(prof, 32, "lmk_cream"))
    front = box((32, 0.6, 2.6), loc=(0, -5.8, 10.4), color="lmk_cream")
    p.append(front)
    pan = [box((2.4, 0.12, 1.6), loc=(-14 + k * 3.1, -6.15, 10.4), color="lmk_gilt") for k in range(10)]
    pan += [box((32, 0.8, 0.3), loc=(0, -5.9, 11.75), color="lmk_velvet"), box((32, 0.8, 0.3), loc=(0, -5.9, 9.1), color="lmk_gilt")]
    p.append(merge(pan, "front_panels", nobevel=False))
    rnd = random.Random(8)
    seats = []
    for i in range(4):
        y = -5.6 + i * 2.6 + 1.3
        z = 9.4 + i * 0.9
        for k in range(20):
            x = -14.6 + k * 1.55
            if abs(x) < 1.0 or rnd.random() < 0.2:
                continue
            seats += _theater_seat(x, y, z, rnd)
    p.append(merge(seats, "seats"))
    p.append(wall(32, 4.2, 0.8, "lmk_cream", openings=[(-8, 0.0, 2.6, 3.4, "rect"), (8, 0.0, 2.6, 3.4, "rect")], y=5.6, z0=9.4 + 3.6))
    p.append(box((32, 12.0, 0.8), loc=(0, 0, 17.6), color="lmk_cream"))
    boolean(p[-1], [cutter_xy(jag([(4, -6.5), (12, -6.5), (11, -1.0), (5, -2.0)], 0.5, seed=4), 16, 19)])
    # the single working followspot on the balcony rail, aimed at the stage
    fs = [cyl(0.6, 2.4, loc=(0, 0, 0), rot=(90, 0, 0), color="lmk_iron", segs=14), cyl(0.68, 0.3, loc=(0, -1.25, 0), rot=(90, 0, 0), color="lmk_iron", segs=14),
          box((0.6, 0.8, 0.4), loc=(0, 0.9, 0.7), color="lmk_iron"), tube([(0, 1.25, 0), (0, 1.9, -0.3)], 0.06, color="lmk_iron", segs=5)]
    for sx in (-1, 1):
        fs.append(box((0.12, 0.3, 1.2), loc=(sx * 0.75, 0, -0.4), color="lmk_iron"))
    fs.append(cyl(0.12, 1.4, loc=(0, 0, -1.2), color="lmk_iron", segs=6))
    xf(fs, rot=(-22, 0, 0))
    lens = cyl(0.55, 0.06, loc=(0, -1.42, 0), rot=(90, 0, 0), color="glow_amber", segs=14)
    move(lens, rot=(-22, 0, 0))
    halo = torus(0.55, 0.05, loc=(0, -1.44, 0), rot=(90, 0, 0), color="glow_amber", seg=14, seg2=4)
    move(halo, rot=(-22, 0, 0))
    grp = fs + [lens, halo]
    xf(grp, loc=(0.0, -5.5, 13.6))
    p += grp
    p.append(box((1.6, 1.2, 0.3), loc=(0, -5.6, 11.95), color="lmk_iron"))
    p.append(tube([(0.0, -4.8, 13.4), (0.6, -3.0, 12.4), (1.6, -2.0, 11.6)], 0.06, color="rubber", segs=5, smooth=2))
    waterline(p, WLT, band=0.8)
    finish(p, "Underway_Flooded_Theater_Balcony", W, Dp, H,
           THE + "Dress-circle balcony on slender iron columns: raked balcony floor from z=9.4, gilt-panelled front, four rows "
                 "of velvet seats, back wall with doors, ceiling with a fallen patch. On the front rail sits the theater's ONE "
                 "WORKING SPOTLIGHT: a followspot whose lens is the _Glow mesh (amber, Neon) aimed down at the stage - add a "
                 "SpotLight in Studio pointing at the handcuffs. Faces -Y; overhangs the back of Theater_Stalls.", enterable=True)


# =====================================================================================================
# OLD COMPUTING HALL (Ada Lovelace)
# =====================================================================================================
def computing_hall_bay():
    W, Dp, H = 24, 24, 16
    p = [box((24, 24, 0.6), loc=(0, 0, 0.3), color="lmk_concrete_dk")]
    p += flagstones(21.6, 24, 2.0, "lmk_tile_dark", z=0.75, seed=5, missing=0.06, color2="lmk_tile_white", thick=0.15)
    for s in (-1, 1):
        wl = wall(24, 11.0, 1.2, "lmk_brick", z0=0.0)
        tl = box((24, 0.15, 4.0), loc=(0, s * 0.68, 2.6), color="lmk_tile_white")
        xf([wl, tl], rot=(0, 0, 90), loc=(s * 11.4, 0, 0))
        p += [wl, tl]
    vt = vault(22.8, 24, 0.8, "lmk_brick", kind="segmental", rise=4.0, z0=11.0)
    p.append(vt)
    for y in (-11.4, 0.0, 11.4):
        p.append(tube([(px * 0.98, y, 11.0 + pz - 0.25) for (px, pz) in vault_inner_z(22.8, "segmental", rise=4.0)[2:]], 0.35, color="lmk_truss", segs=6, flat=0.7))
    rnd = random.Random(3)
    for sx in (-1, 1):
        for k in range(4):
            y = -9.0 + k * 6.0
            cab = [box((2.4, 1.6, 6.4), loc=(0, 0, 3.95), color="enva_galv"), box((2.5, 1.7, 0.3), loc=(0, 0, 7.3), color="lmk_truss")]
            for dx in (-0.6, 0.6):
                cab.append(cyl(0.5, 0.15, loc=(dx, -0.85, 5.6), rot=(90, 0, 0), color="plastic_black", segs=12))
                cab.append(cyl(0.12, 0.2, loc=(dx, -0.9, 5.6), rot=(90, 0, 0), color="steel", segs=6))
            for i in range(6):
                cab.append(nob(box((0.14, 0.05, 0.14), loc=(-0.8 + i * 0.32, -0.82, 3.8), color="glass_dark")))
            cab.append(box((2.0, 0.06, 1.6), loc=(0, -0.82, 2.4), color="lmk_truss"))
            tip = 70 if (sx, k) == (1, 2) else 0
            p.append(merge(xf(cab, rot=(tip, 0, 90 * sx + 180), loc=(sx * 8.4, y, 0.75 + (0.8 if tip else 0))), "cabinet", nobevel=False))
    tray = []
    for sx in (-1, 1):
        tray.append(box((1.6, 24.0, 0.15), loc=(sx * 5.0, 0, 10.0), color="lmk_truss"))
        tray += [box((0.1, 24.0, 0.4), loc=(sx * 5.0 + dx, 0, 10.2), color="lmk_truss") for dx in (-0.8, 0.8)]
        for y in (-10, -4, 2, 8):
            tray.append(nob(cyl(0.05, 1.6, loc=(sx * 5.0, y, 11.0), color="lmk_iron", segs=4)))
    p.append(merge(tray, "trays", nobevel=False))
    cab = []
    for (x, y, L) in ((-5.0, -6.0, 5.0), (-4.6, 3.0, 7.0), (5.2, 5.0, 4.0), (5.0, -3.0, 6.0)):
        cab.append(tube([(x, y, 10.0), (x + 0.3, y + 0.5, 10.0 - L * 0.5), (x - 0.2, y + 0.8, 10.0 - L)], 0.08, color="rubber", segs=5, smooth=2))
    p.append(merge(cab, "cables"))
    dr = [box((1.2, 3.0, 4.0), loc=(10.4, -2.0 + k * 3.2, 2.75), color="lmk_wood_dk") for k in range(2)]
    dr += [box((0.05, 2.6, 0.08), loc=(9.78, -2.0 + k * 3.2, 1.4 + j * 0.9), color="lmk_brass") for k in range(2) for j in range(4)]
    p.append(merge(dr, "card_drawers", nobevel=False))
    cards = [nob(box((0.6, 0.3, 0.01), loc=(rnd.uniform(-4, 4), rnd.uniform(-10, 10), 0.77 + i * 0.002), rot=(0, 0, rnd.uniform(0, 180)), color="paper")) for i in range(20)]
    p.append(merge(cards, "punch_cards"))
    for y in (-6.0, 6.0):
        p += [tube([(0, y, 15.0), (0, y, 12.6)], 0.04, color="lmk_iron", segs=4), cone(0.9, 0.7, loc=(0, y, 12.3), color="enva_galv", segs=12)]
    p += puddles(-6, 6, -10, 10, 0.75, 3, seed=2)
    finish(p, "Underway_Computing_Hall_Bay", W, Dp, H,
           "Bay of the old computing hall in the Underway (Note G): brick vault on steel ribs, tiled walls, two rows of tape-"
           "reel computer cabinets (one toppled), overhead cable trays with cables hanging, punch-card drawers and cards on the "
           "floor. Open at +-Y: repeat along Y. Missions/Historical/Ada_Lovelace/Analytical_Engine stands in the central "
           "aisle; Gear_Wall_Puzzle against an end wall.", enterable=True)


# =====================================================================================================
# THE LORD BELOW'S PALACE (Endless Descent)
# =====================================================================================================
def underworld_palace_hall():
    W, Dp, H = 32, 24, 24
    BA = "lmk_basalt"
    p = [box((32, 24, 0.6), loc=(0, 0, 0.3), color=BA)]
    p += flagstones(32, 24, 3.0, "lmk_obsidian", z=0.75, seed=4, missing=0.0, color2=BA, thick=0.15, sink=0.0)
    for y in (-8.0, 0.0, 8.0):
        for sx in (-1, 1):
            p += column(1.3, 19.0, BA, loc=(sx * 8.0, y, 0.75), style="lotus", segs=12)
    for sx in (-1, 1):
        p.append(box((2.8, 24.0, 2.0), loc=(sx * 8.0, 0, 20.75), color=BA))
    p.append(box((32, 24, 1.2), loc=(0, 0, 22.4), color=BA))
    boolean(p[-1], [box((8.0, 24.0, 3.0), loc=(0, 0, 22.4))])
    p.append(wall(32, 21.2, 2.0, BA, openings=[(0, 0.0, 6.0, 11.0, "rect")], y=11.0, z0=0.75))
    p.append(box((10.0, 3.0, 1.2), loc=(0, 8.6, 1.35), color=BA))
    p.append(box((8.0, 2.0, 1.2), loc=(0, 9.1, 2.55), color=BA))
    for sx in (-1, 1):
        p.append(box((1.4, 1.4, 12.0), loc=(sx * 3.7, 9.6, 6.75), color="lmk_obsidian"))
    p.append(box((8.8, 1.6, 1.6), loc=(0, 9.6, 13.3), color="lmk_obsidian"))
    flames = []
    for (x, y) in ((-12.0, -10.0), (12.0, -10.0), (-12.0, 6.0), (12.0, 6.0)):
        p += [lathe([(0.8, 0), (0.25, 0.4), (0.18, 3.0), (1.2, 3.6), (1.4, 4.2), (1.2, 4.3)], loc=(x, y, 0.75), color="lmk_iron", segs=10)]
        p.append(drift((x, y, 4.9), 0.9, 0.9, 0.4, color="charcoal", seed=int(x + y)))
        for k in range(4):
            a = TAU * k / 4
            fl = cone(0.45, 1.8 - k * 0.2, loc=(x + math.cos(a) * 0.35, y + math.sin(a) * 0.35, 5.9), rot=(math.sin(a) * 12, math.cos(a) * 12, 0),
                      color="glow_ember", segs=6)
            flames.append(fl)
        flames.append(cone(0.6, 2.4, loc=(x, y, 6.2), color="glow_ember", segs=6))
    p += flames
    rnd = random.Random(5)
    flw = []
    for k in range(14):
        x = rnd.choice([-1, 1]) * rnd.uniform(11.0, 15.0)
        y = rnd.uniform(-11, 9)
        for j in range(3):
            st = tube([(x, y, 0.75), (x + rnd.uniform(-0.3, 0.3), y + rnd.uniform(-0.3, 0.3), 2.2 + j * 0.3)], 0.04, color="leaf_dead", segs=4)
            flw.append(st)
            flw.append(nob(ico(0.18, loc=(x + rnd.uniform(-0.3, 0.3), y + rnd.uniform(-0.3, 0.3), 2.3 + j * 0.3), color="ash_light", subdiv=1)))
    p.append(merge(flw, "asphodel"))
    finish(p, "Descent_Underworld_Palace_Hall", W, Dp, H,
           "Feast hall of the Lord Below's palace at floor 50 of the Endless Descent: polished obsidian-and-basalt floor, six "
           "lotus columns, an open strip in the ceiling, a dark dais and throne niche at +Y, grey asphodel along the walls, and "
           "four iron braziers whose fires still burn (_Glow mesh, ember Neon). Place "
           "Missions/God_Tier/The_Lord_Below/Pomegranate_Feast in the centre and the Lord Below on the dais. Open at -Y.",
           enterable=True)


K.run_batch([
    ("theater_stage", theater_stage),
    ("theater_proscenium", theater_proscenium),
    ("theater_stalls", theater_stalls),
    ("theater_balcony", theater_balcony),
    ("computing_hall_bay", computing_hall_bay),
    ("underworld_palace_hall", underworld_palace_hall),
])
