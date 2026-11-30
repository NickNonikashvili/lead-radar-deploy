"""AFTERSKY - Environment/Landmarks, Old Babel part B: the sunken museum and its statue gallery (Medusa), the grand
hotel with its ballroom, stairwell and kitchen (Cinderella), and the ruined library rooftop (Grey-Eyed Strategist).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_babel_b.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

MB, MBD = "lmk_marble", "lmk_marble_dk"
ST, STD, STL = "lmk_limestone", "lmk_limestone_dk", "lmk_limestone_lt"
WLM = 3.6
MUS = "Neoclassical museum, floor level z=4 above the street (podium); waterline z=3.6 just below it. "


# =====================================================================================================
# SUNKEN MUSEUM (Medusa)
# =====================================================================================================
def museum_portico():
    W, Dp, H = 32, 16, 31
    p = []
    p.append(stairs(31.4, 6, 0.66, 0.6, STD, loc=(0, -8.0, 0), worn=0.4, seed=3))
    p.append(box((32, 12.4, 4.0), loc=(0, 1.8, 2.0), color=STD))
    p.append(box((32, 12.6, 0.3), loc=(0, 1.8, 3.95), color=MB))
    xs = [-12.5 + 5 * k for k in range(6)]
    for k, x in enumerate(xs):
        if k == 4:
            p += column(1.1, 17.0, MB, loc=(x, -2.6, 4.0), style="tuscan", broken=8.5, seed=4, segs=16)
            continue
        p += column(1.1, 17.0, MB, loc=(x, -2.6, 4.0), style="tuscan", segs=16)
    for i, (dx, dy, rz) in enumerate(((1.4, 1.2, 70), (-1.4, 4.0, 10))):
        d = cyl(1.0, 2.6, loc=(0, 0, 0), color=MB, segs=16)
        move(d, rot=(90, 0, rz), loc=(xs[4] + dx, -2.6 + dy, 5.0))
        p.append(d)
    p.append(chunk((2.0, 1.6, 1.2), loc=(xs[4] + 0.6, -6.6, 2.6), color=MB, seed=5))
    ent = box((32, 3.4, 1.6), loc=(0, -1.8, 21.8), color=MB)
    boolean(ent, [cutter_xz(jag([(4.0, 0), (9.0, 0), (8.0, 2.0), (4.8, 2.0)], 0.3, seed=3), y=-1.8, depth=4, loc=(0, 0, 20.4))])
    p.append(ent)
    p.append(box((32, 3.2, 1.4), loc=(0, -1.8, 23.3), color=MBD))
    p.append(box((32, 4.0, 0.8), loc=(0, -2.0, 24.4), color=MB))
    tri = panel([(-16, 0), (16, 0), (0, 5.0)], 1.2, MB, y=-2.8)
    move(tri, loc=(0, 0, 24.8))
    p.append(tri)
    for sx in (-1, 1):
        ang = math.degrees(math.atan2(5.0, 16.0))
        p.append(box((16.8, 4.0, 0.7), loc=(sx * 8.0, -2.0, 27.6), rot=(0, sx * ang, 0), color=MB))
    roof = gable_roof(12.0, 31.6, 24.8, math.degrees(math.atan2(5.0, 16.0)), "lmk_leadroof", overhang=0.0, T=0.4, course=1.4)
    xf(roof, rot=(0, 0, 90), loc=(0, 2.0, 0))
    p += roof
    cella = wall(30, 20.8, 2.0, MBD, openings=[(0, 0.0, 6.0, 12.0, "rect"), (-9, 3.0, 3.0, 7.0, "round"), (9, 3.0, 3.0, 7.0, "round")],
                 y=6.0, z0=4.0)
    p.append(cella)
    p.append(box((7.6, 1.0, 1.0), loc=(0, 4.9, 16.5), color=MB))
    for sx in (-1, 1):
        p.append(box((1.6, 1.0, 12.0), loc=(sx * 3.8, 4.9, 10.0), color=MB))
        p.append(box((2.0, 10.2, 20.8), loc=(sx * 15.0, 1.9, 14.4), color=MBD))
    p.append(box((28.0, 8.6, 0.5), loc=(0, 1.0, 24.55), color=MBD))
    waterline(p, WLM, band=1.2)
    p += moss_on([ent, p[1]], thresh=0.7, thick=0.05, seed=2)
    p += hanging_kelp(-15, 15, -8.0 + 0.4, 3.4, n=6, seed=1, L=(0.6, 1.6))
    finish(p, "Babel_Sunken_Museum_Portico", W, Dp, H,
           MUS + "Hexastyle portico: drowned steps, podium, six marble columns (one snapped, drums on the floor), entablature with "
                 "a broken architrave, blank pediment, lead roof. Bronze-less doorway (6 x 12) in the cella wall at y=+6 leads "
                 "into Statue_Gallery modules placed behind it (+Y) at z=4.", enterable=True)


def _gallery_walls(p, end=False):
    for s in (-1, 1):
        wl = wall(16, 14.0, 2.0, MBD, x=0, y=0)
        boolean(wl, [cutter_xz(arch_pts(4.2, 9.0, "round"), y=s * 1.0, depth=1.6, loc=(yy, 0, 1.4)) for yy in (-4.0, 4.0)])
        parts = [wl]
        for yy in (-8 + 0.7, 0.0, 8 - 0.7):
            parts.append(box((1.4, 0.6, 13.0), loc=(yy, s * 1.2, 7.1), color=MB))
            parts.append(box((1.8, 0.9, 0.8), loc=(yy, s * 1.3, 13.2), color=MB))
        parts.append(box((16, 0.6, 1.0), loc=(0, s * 1.15, 1.1), color=MB))
        parts.append(box((16, 1.2, 0.8), loc=(0, s * 1.3, 14.0), color=MB))
        xf(parts, rot=(0, 0, 90), loc=(s * 11.0, 0, 0.6))
        p += parts
        for yy in (-4.0, 4.0):
            p.append(box((3.2, 3.2, 1.4), loc=(s * 7.8, yy, 1.3), color=MB))
            p.append(box((3.6, 3.6, 0.35), loc=(s * 7.8, yy, 2.15), color=MBD))
            p.append(box((3.7, 3.7, 0.3), loc=(s * 7.8, yy, 0.75), color=MBD))
    vt = vault(20.0, 16, 0.8, "lmk_plaster", kind="segmental", rise=5.0, z0=14.6)
    boolean(vt, [box((4.6, 18, 10), loc=(0, 0, 22))])
    p.append(vt)
    for s in (-1, 1):
        p.append(box((2.0, 16, 2.0), loc=(s * 11.0, 0, 15.6), color=MBD))
    lan = []
    for s in (-1, 1):
        lan.append(box((0.5, 16, 2.0), loc=(s * 2.55, 0, 20.6), color="lmk_truss"))
    for j in range(9):
        lan.append(box((5.6, 0.25, 0.3), loc=(0, -8 + j * 2.0, 21.7), color="lmk_truss"))
    p.append(merge(lan, "lantern", nobevel=False))
    rnd = random.Random(4 + end)
    gl = []
    for j in range(8):
        for s in (-1, 1):
            if rnd.random() < 0.5:
                continue
            gl.append(box((2.4, 1.9, 0.06), loc=(s * 1.25, -7 + j * 2.0, 22.0 - 0.25), rot=(0, s * 12, 0), color="lmk_glass"))
    if gl:
        p.append(merge(gl, "skylight_glass"))


def museum_statue_gallery():
    W, Dp, H = 24, 16, 23
    p = [box((20, 16, 0.6), loc=(0, 0, 0.3), color=MBD)]
    p += flagstones(20, 16, 2.0, MB, z=0.75, seed=7, missing=0.0, color2=MBD, thick=0.15, sink=0.0)
    _gallery_walls(p)
    p += puddles(-6, 6, -7.5, 7.5, 0.75, 5, seed=3, size=(0.9, 2.2))
    finish(p, "Babel_Sunken_Museum_Statue_Gallery", W, Dp, H,
           MUS + "One 16-long bay of the long statue gallery (module base = museum floor, z=4 in the world): polished marble "
                 "checker floor with reflective puddles, four plinths in arched niches (stand Missions/Fable/Medusa petrified "
                 "statues on them, top z=2.3), pilasters, plaster vault with a ridge skylight (most glass gone). Repeat along Y; "
                 "end with Gallery_End.", enterable=True)


def museum_gallery_end():
    W, Dp, H = 24, 16, 23
    p = [box((20, 16, 0.6), loc=(0, 0, 0.3), color=MBD)]
    p += flagstones(20, 16, 2.0, MB, z=0.75, seed=9, missing=0.0, color2=MBD, thick=0.15, sink=0.0)
    _gallery_walls(p, end=True)
    inner = vault_inner_z(20.0, "segmental", rise=5.0)
    out = [(-10, 0.6), (10, 0.6)] + [(x * 1.0, z + 14.6) for (x, z) in inner[2:]]
    ew = panel(out, 1.0, MBD, y=2.0, openings=[(-7.0, 0.6, 3.4, 8.0, "round"), (7.0, 0.6, 3.4, 8.0, "round"), (0, 0.6, 8.0, 12.5, "round")])
    p.append(ew)
    apse = revolve([(4.0, 0.6), (5.0, 0.6), (5.0, 13.4), (4.0, 13.4)], 0, 180, segs=10, color=MBD, loc=(0, 2.5, 0))
    p.append(apse)
    p.append(dome_shell(5.0, 1.0, "lmk_plaster", a0=0, a1=180, e0=0, e1=90, segs=10, n=6, z0=13.4, x=0, y=2.5))
    p.append(box((4.6, 3.6, 2.6), loc=(0, 5.0, 1.9), color=MB))
    p.append(box((5.2, 4.2, 0.4), loc=(0, 5.0, 3.4), color=MBD))
    p.append(box((5.4, 4.4, 0.4), loc=(0, 5.0, 0.8), color=MBD))
    p.append(lathe([(0.6, 0), (0.6, 0.3), (0.45, 0.4), (0.45, 1.6), (0.2, 1.8)], loc=(-0.8, 4.8, 3.6), color=MB, segs=10))
    p.append(lathe([(0.6, 0), (0.6, 0.3), (0.45, 0.4), (0.45, 1.3)], loc=(0.9, 5.2, 3.6), color=MB, segs=10))
    p.append(chunk((1.0, 0.8, 0.6), loc=(1.6, 3.0, 1.1), color=MB, seed=3))
    p += puddles(-6, 6, -7.5, 0.5, 0.75, 4, seed=5, size=(0.9, 2.0))
    finish(p, "Babel_Sunken_Museum_Gallery_End", W, Dp, H,
           MUS + "Closing bay of the statue gallery: an end wall with a tall apse holding the empty great plinth (only the "
                 "statue's feet remain), two side doorways at x=+-7 to the flooded east hall behind (+Y). Same walls, plinths "
                 "and vault as Statue_Gallery.", enterable=True)


def museum_east_hall():
    W, Dp, H = 24, 24, 22
    p = []
    zf = 6.0
    for s in (-1, 1):
        p.append(box((1.6, 24, zf), loc=(s * 11.2, 0, zf / 2), color=STD))
    p.append(box((24, 1.6, zf), loc=(0, 11.2, zf / 2), color=STD))
    p.append(box((24, 1.6, zf), loc=(0, -11.2, zf / 2), color=STD))
    p.append(box((21, 21, 0.6), loc=(0, 0, 0.3), color=STD))
    fl = box((24, 24, 0.8), loc=(0, 0, zf - 0.4), color=MBD)
    hole = jag([(1.0, -6.5), (9.0, -6.5), (9.5, 2.5), (5.0, 4.0), (0.5, 1.0)], 0.5, seed=3)
    boolean(fl, [cutter_xy(hole, zf - 2, zf + 2)])
    p.append(fl)
    tiles = flagstones(24, 24, 2.0, MB, z=zf + 0.15, seed=11, missing=0.05, color2=MBD, thick=0.15)
    for t in tiles:
        boolean(t, [cutter_xy(jag([(0.6, -7.0), (9.6, -7.0), (10.0, 3.0), (5.0, 4.6), (0.0, 1.4)], 0.5, seed=3), zf - 2, zf + 2)])
    p += tiles
    st = []
    for i in range(7):
        top = zf - 0.75 * (i + 1)
        h = top - 0.6
        st.append(box((3.0, 1.1, h), loc=(7.6, 1.2 - i * 1.1, 0.6 + h / 2), color=STD))
    p.append(merge(st, "stair_down", nobevel=False))
    for s in (-1, 1):
        wl = wall(24, 14.0, 1.2, STL, openings=[(-6, 3.0, 3.0, 7.0, "round"), (0, 3.0, 3.0, 7.0, "round"), (6, 3.0, 3.0, 7.0, "round")] if s > 0 else
                  [(0, 0.0, 4.0, 9.0, "round")], z0=zf)
        move(wl, rot=(0, 0, 90), loc=(s * 11.4, 0, 0))
        p.append(wl)
    p.append(wall(24, 14.0, 1.2, STL, openings=[(-7.0, 0.0, 3.4, 8.0, "round"), (7.0, 0.0, 3.4, 8.0, "round")], y=-11.4, z0=zf))
    bw = wall(24, 14.0, 1.2, STL, openings=[(0, 4.0, 7.0, 8.0, "round")], y=11.4, z0=zf)
    p.append(bw)
    cl = box((24, 24, 1.0), loc=(0, 0, zf + 14.5), color=STL)
    boolean(cl, [cutter_xy(jag_circle(3.6, -4.0, 3.0, n=12, amt=0.3, seed=6), zf + 13, zf + 17)])
    p.append(cl)
    p.append(box((5.0, 3.0, 0.9), loc=(-4.6, 2.6, zf + 9.5), rot=(55, 12, 0), color=STL))
    rnd = random.Random(5)
    for i, (x, y, tip) in enumerate(((-6.0, -5.0, 0), (-6.0, 4.5, 80), (3.0, 7.5, 0), (-1.0, -1.5, 25))):
        case = [box((3.0, 1.8, 2.4), loc=(0, 0, 1.2), color="lmk_wood_dk"), box((2.8, 1.6, 0.06), loc=(0, 0, 3.6), color="lmk_glass")]
        for sx in (-1, 1):
            case.append(box((0.06, 1.6, 1.2), loc=(sx * 1.4, 0, 3.0), color="lmk_glass"))
        xf(case, rot=(tip, 0, rnd.uniform(-20, 20)), loc=(x, y, zf + (0.9 if tip > 60 else 0.0)))
        p += case
    p += rubble(-4.0, 3.0, zf, 2.2, 7, STL, seed=7)
    waterline(p, zf + 1.6, band=0.8)
    finish(p, "Babel_Sunken_Museum_East_Hall", W, Dp, H,
           MUS.replace("floor level z=4", "this hall's floor at z=6 (sits 2 lower than the galleries)") +
           "The flooded east hall: water stands 1.6 deep on the floor (waterline z=7.6), toppled display cases, part of the "
           "ceiling has come down, and a ragged hole in the floor drops to an old stone stair leading down into Medusa's lair "
           "(bottom at z=0.6). Doors at -Y line up with Gallery_End's side doors.", enterable=True)


# =====================================================================================================
# GRAND HOTEL (Cinderella)
# =====================================================================================================
HC, HCD = "lmk_limestone_lt", "lmk_limestone"
WLH = 5.0
HOT = "Art-deco grand hotel, 60 storeys; storey height 13 (slab top +0.8). "


def _chair(loc, rz=0, tip=0):
    c = [box((1.3, 1.3, 0.2), loc=(0, 0, 1.4), color="lmk_velvet"), box((1.3, 0.15, 1.6), loc=(0, 0.6, 2.3), color="lmk_gilt")]
    for (x, y) in ((-0.55, -0.55), (0.55, -0.55), (-0.55, 0.55), (0.55, 0.55)):
        c.append(nob(cyl(0.07, 1.4, loc=(x, y, 0.7), color="lmk_gilt", segs=5)))
    return xf(c, rot=(tip, 0, rz), loc=loc)


def hotel_entrance():
    W, Dp, H = 32, 16, 26
    p = [box((32, 16, 0.6), loc=(0, 0, 0.3), color=HCD)]
    p += flagstones(29.6, 13.0, 2.0, MB, z=0.75, seed=3, missing=0.03, color2=MBD, thick=0.15)
    fac = wall(32, 25.0, 1.4, HC, openings=[(0, 0.6, 10.0, 15.0, "round"), (-11, 1.6, 5.0, 8.0, "rect"), (11, 1.6, 5.0, 8.0, "rect"),
                                           (-7.5, 17.0, 3.0, 5.0, "rect"), (7.5, 17.0, 3.0, 5.0, "rect"), (-12.5, 17.0, 3.0, 5.0, "rect"),
                                           (12.5, 17.0, 3.0, 5.0, "rect")], y=-2.7)
    p.append(fac)
    for z in (2.4, 3.6, 4.8, 6.0, 7.2, 8.4):
        for sx in (-1, 1):
            p.append(box((10.3, 0.3, 0.22), loc=(sx * 10.85, -3.45, z), color=HCD))
    for x in (-15.4, -5.6, 5.6, 15.4):
        p.append(box((1.2, 0.6, 24.0), loc=(x, -3.5, 12.6), color=HC))
    p.append(box((32, 2.0, 1.4), loc=(0, -3.2, 24.9), color=HCD))
    p.append(box((32, 1.0, 0.6), loc=(0, -3.6, 15.6), color=HCD))
    p.append(rib(10.0, 15.0, "round", 0.7, HCD, y=-3.5, z0=0.6))
    # marquee canopy
    can = [box((14.0, 5.8, 0.6), loc=(0, -5.0, 11.6), color="lmk_truss"), box((14.4, 0.3, 1.2), loc=(0, -7.85, 11.4), color="lmk_brass")]
    for sx in (-1, 1):
        can.append(box((0.3, 6.0, 1.2), loc=(sx * 7.1, -5.0, 11.4), color="lmk_brass"))
        can.append(tube([(sx * 6.0, -3.5, 18.5), (sx * 6.5, -7.6, 12.0)], 0.1, color="lmk_iron", segs=5))
    fr = [nob(box((0.25, 0.05, 0.6), loc=(-6.8 + k * 0.7, -8.0, 10.6), color="lmk_brass")) for k in range(20) if k % 4]
    can.append(merge(fr, "fringe"))
    p += can
    # revolving door
    p.append(cyl(3.2, 0.5, loc=(0, -0.6, 9.4), color="lmk_brass", segs=20))
    p.append(cyl(0.3, 8.6, loc=(0, -0.6, 5.0), color="lmk_brass", segs=8))
    drum = revolve([(3.0, 0.75), (3.15, 0.75), (3.15, 9.2), (3.0, 9.2)], 210, 330, segs=6, color="lmk_glass", loc=(0, -0.6, 0))
    p.append(drum)
    for k in range(4):
        if k == 1:
            continue
        wing = box((2.9, 0.12, 8.0), loc=(1.5, 0, 4.9), color="lmk_brass" if k == 3 else "lmk_glass")
        move(wing, rot=(0, 0, 35 + 90 * k), loc=(0, -0.6, 0))
        p.append(wing)
    # lobby
    for x in (-6.0, 6.0):
        p.append(cyl(0.9, 23.4, loc=(x, 3.0, 12.3), color=MB, segs=16))
        p.append(lathe([(1.4, 0), (1.4, 0.6), (0.9, 1.0)], loc=(x, 3.0, 0.75), color=MBD, segs=16))
    p.append(box((10.0, 2.0, 3.6), loc=(0, 5.4, 2.55), color="lmk_wood_dk", bevel=0.08))
    p.append(box((10.4, 2.4, 0.3), loc=(0, 5.4, 4.5), color=MBD))
    p.append(box((32, 4.6, 0.8), loc=(0, 5.7, 12.6), color=HCD))
    p += balustrade(32, 2.8, HC, loc=(0, 3.6, 13.0), spacing=0.9, missing=((-12, -8),), seed=4)
    p.append(box((32, 0.8, 25.0), loc=(0, 7.6, 13.1), color="lmk_plaster"))
    for sx in (-1, 1):
        p.append(wall(9.6, 25.0, 0.8, "lmk_plaster", openings=[(0.0, 0.6, 4.0, 9.0, "rect")], x=0, y=0, rotz=0))
        move(p[-1], rot=(0, 0, 90), loc=(sx * 15.6, 2.8, 0))
    p.append(box((32, 13.0, 0.8), loc=(0, 1.3, 25.6), color=HCD))
    p += chandelier(0.0, 0.0, 0.75, R=2.6, seed=2, fallen=True)
    waterline(p, WLH)
    p += barnacles(-15.5, 15.5, -3.5, 1.0, WLH - 0.2, 26, seed=4)
    finish(p, "Babel_Grand_Hotel_Entrance", W, Dp, H,
           HOT + "Two-storey street front: rusticated base, 10x15 arched entrance with a broken revolving door, blank marquee "
                 "canopy (no lettering), display windows, a marble lobby with columns, reception desk, fallen chandelier and "
                 "a mezzanine gallery at z=13.4. Flooded to z=5. Facade at y=-2.7; side walls have doors so the lobby can "
                 "continue. Stack Floor_Bay storeys above from z=26.", enterable=True)


def hotel_floor_bay():
    W, Dp, H = 24, 16, 13
    p = [box((24, 16, 0.8), loc=(0, 0, 0.4), color="lmk_concrete")]
    p += flagstones(24, 10.4, 2.0, "lmk_parquet", z=0.95, seed=2, missing=0.05, thick=0.15)
    xs = (-8.0, 0.0, 8.0)
    fac = wall(24, 12.2, 1.2, HC, openings=[(x, 2.6, 3.2, 6.8, "segmental") for x in xs], y=-6.0, z0=0.8)
    p.append(fac)
    for i, x in enumerate(xs):
        p += window(x, 3.4, 3.2, 6.8, "segmental", -6.0, color="lmk_wood_dk", glass="lmk_glass", mullions=1, broken=0.5 + 0.15 * i, seed=i, r=0.1)
        p.append(box((4.2, 1.6, 0.3), loc=(x, -7.2, 3.3), color=HCD))
        p += railing(4.0, 1.6, loc=(x, -7.9, 3.45), spacing=0.4, bent=6 if i == 2 else 0, seed=i)
        for sx in (-1, 1):
            p += railing(1.5, 1.6, loc=(x + sx * 2.0, -7.15, 3.45), rotz=90, spacing=0.4)
        p.append(box((4.0, 0.5, 0.7), loc=(x, -6.7, 10.6), color=HCD))
        p.append(box((1.0, 0.6, 1.4), loc=(x, -6.7, 11.2), color=HC))
    for x in (-12.0 + 0.4, -4.0, 4.0, 12.0 - 0.4):
        p.append(box((0.8, 0.5, 12.2), loc=(x, -6.75, 6.9), color=HCD))
    p.append(box((24, 0.7, 0.8), loc=(0, -6.85, 12.6), color=HCD))
    p.append(box((24, 0.6, 0.5), loc=(0, -6.85, 2.6), color=HCD))
    cw = wall(24, 12.2, 0.5, "lmk_plaster", openings=[(-8, 0.0, 2.6, 7.0, "rect"), (0, 0.0, 2.6, 7.0, "rect"), (8, 0.0, 2.6, 7.0, "rect")],
              y=3.0, z0=0.8)
    p.append(cw)
    for x in (-4.0, 4.0):
        p.append(box((0.4, 8.6, 12.2), loc=(x, -1.4, 6.9), color="lmk_plaster"))
    p.append(box((24, 0.8, 12.2), loc=(0, 7.6, 6.9), color="lmk_plaster_dk"))
    p.append(box((4.0, 0.2, 7.6), loc=(0, 7.1, 4.6), color="lmk_brass"))
    p.append(box((0.1, 0.25, 7.6), loc=(0, 7.0, 4.6), color="soot"))
    rnd = random.Random(3)
    for i, x in enumerate(xs):
        if i == 1:
            bed = [box((4.0, 5.6, 0.8), loc=(0, 0, 1.5), color="lmk_cloth_pale"), box((4.2, 0.3, 2.6), loc=(0, 2.8, 2.2), color="lmk_wood_dk")]
            xf(bed, rot=(0, 0, rnd.uniform(-8, 8)), loc=(x, -0.6, 0.0))
            p += bed
        else:
            fr = [box((4.0, 0.2, 1.0), loc=(0, y, 1.6), color="lmk_iron") for y in (-2.8, 2.8)] + [box((0.2, 5.6, 0.3), loc=(sx * 2.0, 0, 1.6), color="lmk_iron") for sx in (-1, 1)]
            xf(fr, rot=(0, 0, rnd.uniform(-10, 10)), loc=(x, -0.6, 0.0))
            p += fr
    p.append(box((2.8, 1.4, 5.2), loc=(10.6, 1.6, 1.85), rot=(78, 0, 4), color="lmk_wood_dk"))
    p += [EA.ash_drift((-9.0, -3.5, 0.95), (2.0, 1.4, 0.3), seed=3, color="lmk_ash"), EA.ash_drift((5.0, 5.5, 0.95), (3.0, 1.2, 0.25), seed=6, color="lmk_ash")]
    finish(p, "Babel_Grand_Hotel_Floor_Bay", W, Dp, H,
           HOT + "Typical guest storey bay: stone facade at y=-6 with three windows and small iron balconies (to y=-8), three "
                 "rooms behind (bed frames, a toppled wardrobe), corridor wall with doors at y=+3, lift doors on the core wall at "
                 "y=+7.6. Floor top z=0.95; the next storey stacks at z=13. Repeat along X (24) and Z (13) for the 60 floors.",
           enterable=True)


def hotel_ballroom():
    W, Dp, H = 32, 24, 26
    p = [box((32, 24, 0.8), loc=(0, 0, 0.4), color="lmk_concrete")]
    p += flagstones(29.6, 21.6, 2.95, "lmk_parquet", z=0.95, seed=6, missing=0.02, thick=0.15, color2="lmk_wood")
    fw = wall(32, 24.0, 1.2, HC, openings=[(x, 3.0, 6.0, 16.0, "round") for x in (-10, 0, 10)], y=-11.4, z0=0.8)
    p.append(fw)
    rnd = random.Random(2)
    for i, x in enumerate((-10, 0, 10)):
        p += window(x, 3.8, 6.0, 16.0, "round", -11.4, color="lmk_gilt", glass="lmk_glass", mullions=2, broken=0.55, seed=i, r=0.12)
        if i != 1:
            cur = sheet(3.2, 14.0, nx=6, ny=12, thickness=0.05, color="lmk_velvet",
                        shape=lambda u, v, ph=i: (0.4 * math.sin(u * 9 + ph) * v, 0.25 * math.sin(u * 12) + 0.3 * v * v, 0))
            move(cur, loc=(x - 3.3, -10.4, 18.6))
            p.append(cur)
    bw = wall(32, 24.0, 1.2, "lmk_plaster", openings=[(-9, 0.0, 3.6, 8.0, "rect"), (9, 0.0, 3.6, 8.0, "rect")], y=11.4, z0=0.8)
    p.append(bw)
    for sx in (-1, 1):
        sw = wall(21.6, 24.0, 1.2, "lmk_plaster", openings=[(0, 0.0, 4.0, 9.0, "rect")], z0=0.8)
        move(sw, rot=(0, 0, 90), loc=(sx * 15.4, 0, 0))
        p.append(sw)
        for y in (-6.5, 6.5):
            mi = box((0.1, 4.0, 9.0), loc=(sx * 14.75, y, 7.0), color="lmk_mirror")
            p.append(mi)
            p.append(box((0.25, 4.6, 0.4), loc=(sx * 14.7, y, 11.7), color="lmk_gilt"))
            p.append(box((0.25, 4.6, 0.4), loc=(sx * 14.7, y, 2.3), color="lmk_gilt"))
    pil = []
    for x in (-15.0, -5.0, 5.0, 15.0):
        for y, s in ((-10.6, 1), (10.6, -1)):
            pil.append(box((1.2, 0.5, 22.4), loc=(x, y, 12.0), color="lmk_plaster"))
            pil.append(box((1.6, 0.8, 1.0), loc=(x, y + s * 0.1, 22.9), color="lmk_gilt"))
    p.append(merge(pil, "pilasters", nobevel=False))
    p.append(box((32, 24, 1.0), loc=(0, 0, 25.5), color="lmk_plaster"))
    cof = [box((29.6, 0.8, 1.0), loc=(0, y, 24.5), color="lmk_plaster") for y in (-6.6, 0.0, 6.6)]
    cof += [box((0.8, 21.6, 1.0), loc=(x, 0, 24.5), color="lmk_plaster") for x in (-10, -5, 0, 5, 10)]
    cof += [box((29.6, 21.6, 0.3), loc=(0, 0, 24.85), color="lmk_gilt")]
    p.append(merge(cof, "coffers", nobevel=False))
    p.append(box((32, 3.0, 0.6), loc=(0, 9.3, 12.0), color="lmk_plaster"))
    p += balustrade(29.6, 2.4, "lmk_plaster", loc=(0, 8.0, 12.3), spacing=1.1, seed=5)
    for x in (-12, -4, 4, 12):
        p.append(wedge((0.6, 2.0, 2.0), loc=(x, 9.6, 10.7), rot=(180, 0, 0), color="lmk_plaster"))
    for i in range(3):
        p.append(box((10.0 - i * 1.6, 3.4 - i * 0.8, 0.45), loc=(0, 9.0 + i * 0.4, 1.17 + i * 0.45), color=MB))
    p += chandelier(-8.0, -1.0, 24.0, R=2.8, arms=10, seed=4)
    p += chandelier(8.0, 0.5, 0.95, R=2.8, arms=10, seed=7, fallen=True)
    for i in range(6):
        p += _chair((rnd.uniform(-13, 13), rnd.uniform(-8, 6), 0.95), rz=rnd.uniform(0, 360), tip=rnd.choice([0, 0, 90]))
    p += [EA.ash_drift((-11.0, 6.0, 0.95), (3.0, 2.0, 0.45), seed=3, color="lmk_ash"), EA.ash_drift((3.0, -7.5, 0.95), (4.0, 1.6, 0.35), seed=8, color="lmk_ash")]
    finish(p, "Babel_Grand_Hotel_Ballroom", W, Dp, H,
           HOT + "Double-height ballroom (two storeys, 26): three 16-tall arched windows with torn velvet curtains (-Y), mirrored "
                 "side walls with doors, gilt coffered ceiling, musicians' gallery at z=12.3, a marble dais at +Y for "
                 "Missions/Fable/Cinderella/Ballroom_Clock (stand it at (0, 10.2, 2.5)), one chandelier hanging, one crashed "
                 "on the parquet, toppled gilt chairs. Stack between Floor_Bay runs (it spans two storeys).", enterable=True)


def hotel_stairwell():
    W, Dp, H = 16, 16, 13
    p = []
    fl = box((16, 16, 0.8), loc=(0, 0, 0.4), color="lmk_concrete")
    boolean(fl, [cutter_xy([(0.4, -5.2), (7.4, -5.2), (7.4, 3.0), (0.4, 3.0)], -1, 2)])
    p.append(fl)
    p.append(box((15.6, 1.6, 0.15), loc=(0, -7.0, 0.88), color=MB))
    rise = (6.9 - 0.8) / 9
    p.append(stairs(6.2, 9, rise, 1.0, MB, loc=(-3.8, -6.0, 0.8), nosing=True))
    land = box((15.6, 4.2, 0.6), loc=(0, 5.1, 6.6), color="lmk_concrete")
    p.append(land)
    p.append(box((15.6, 4.2, 0.15), loc=(0, 5.1, 6.97), color=MB))
    st2 = stairs(6.2, 9, rise, 1.0, MB, loc=(3.8, 3.0, 6.9), rotz=180, nosing=True)
    p.append(st2)
    for sx, z0, y0, y1, z1 in ((-1, 0.8, -6.0, 3.0, 6.9), (1, 6.9, 3.0, -6.0, 13.0)):
        x = sx * 0.6 if sx < 0 else 0.6
        x = -0.75 if sx < 0 else 0.75
        p.append(tube([(x, y0, z0 + 3.0), (x, y1, z1 + 3.0)], 0.1, color="lmk_brass", segs=6))
        bal = []
        for i in range(10):
            t = i / 9
            y = y0 + (y1 - y0) * t
            z = z0 + (z1 - z0) * t
            bal.append(nob(cyl(0.05, 3.0, loc=(x, y, z + 1.5), color="lmk_iron", segs=4)))
            if i % 3 == 1:
                bal.append(nob(torus(0.35, 0.04, loc=(x, y, z + 1.6), rot=(0, 90, 0), color="lmk_iron", seg=8, seg2=3)))
        p.append(merge(bal, "balusters"))
    p += railing(15.0, 3.0, loc=(0, 3.4, 7.0), spacing=0.35)
    for sx in (-1, 1):
        p.append(box((0.8, 16, 12.2), loc=(sx * 7.6, 0, 6.9), color="lmk_plaster"))
        p.append(box((0.3, 15.0, 3.0), loc=(sx * 7.1, 0, 2.3), color="lmk_wood_dk"))
    p.append(wall(16, 12.2, 0.8, "lmk_plaster", openings=[], y=7.6, z0=0.8))
    for (x, y) in ((-7.0, 0.0), (7.0, -3.0)):
        sc = [box((0.2, 0.6, 0.9), loc=(x, y, 9.0), color="lmk_brass"), cone(0.35, 0.6, loc=(x + (0.3 if x < 0 else -0.3), y, 9.6), color="lmk_glass", segs=8)]
        p += sc
    p += [EA.ash_drift((-4.0, 5.6, 7.0), (2.0, 1.2, 0.3), seed=2, color="lmk_ash")]
    finish(p, "Babel_Grand_Hotel_Stairwell", W, Dp, 16.2,
           HOT + "One storey of the grand stair (switchback): flight 1 rises along +Y on the -X side, half landing at z=6.9 "
                 "across +Y, flight 2 returns along -Y on the +X side to the next storey (z=13), where this module's floor has "
                 "the matching stair opening. Brass handrails, iron balusters, dead sconces. Stack 60 high for the midnight "
                 "escape; the corridor connects at -Y.", enterable=True)


def hotel_kitchen():
    W, Dp, H = 24, 16, 13
    p = [box((24, 16, 0.8), loc=(0, 0, 0.4), color="lmk_concrete")]
    p += flagstones(22.4, 14.6, 1.4, "lmk_tile_white", z=0.95, seed=4, missing=0.05, color2="lmk_tile_dark", thick=0.12)
    for (L, x, y, rz) in ((24, 0, 7.6, 0), (16, -11.6, 0, 90), (16, 11.6, 0, 90)):
        wl = wall(L, 12.2, 0.8, "lmk_plaster_dk", openings=[(4.0, 0.0, 3.0, 7.5, "rect")] if x > 0 else [], z0=0.8)
        tl = box((L, 0.15, 5.0), loc=(0, -0.45, 3.3), color="lmk_tile_white")
        xf([wl, tl], rot=(0, 0, rz if x <= 0 else -rz), loc=(x, y, 0))
        p += [wl, tl]
    for i, x in enumerate((-6.0, 2.0)):
        rg = [box((6.0, 3.0, 3.2), loc=(0, 0, 2.55), color="lmk_iron"), box((6.2, 3.2, 0.25), loc=(0, 0, 4.25), color="gunmetal")]
        for k in range(3):
            rg.append(box((1.6, 0.1, 1.6), loc=(-2.0 + k * 2.0, -1.55, 2.2), color="steel_dark"))
            rg.append(nob(cyl(0.06, 1.4, loc=(-2.0 + k * 2.0, -1.65, 3.1), rot=(0, 90, 0), color="steel_light", segs=5)))
        for k in range(4):
            rg.append(nob(torus(0.5, 0.06, loc=(-2.2 + k * 1.45, 0, 4.4), color="lmk_iron", seg=12, seg2=4)))
        xf(rg, loc=(x, 5.6, 0))
        p += rg
    hood = box((16.0, 4.0, 2.0), loc=(-2.0, 5.4, 9.6), taper=(0.7, 0.5), color="steel")
    p += [hood, box((3.0, 3.0, 2.2), loc=(-2.0, 6.0, 11.7), color="steel")]
    for y in (-2.0, 0.6):
        tb = [box((9.0, 2.4, 0.2), loc=(0, 0, 3.0), color="steel"), box((8.6, 2.0, 0.1), loc=(0, 0, 1.0), color="steel_dark")]
        for (dx, dy) in ((-4.2, -1.0), (4.2, -1.0), (-4.2, 1.0), (4.2, 1.0)):
            tb.append(nob(cyl(0.1, 2.9, loc=(dx, dy, 1.5), color="steel_dark", segs=6)))
        xf(tb, loc=(-1.0, y, 0.95))
        p += tb
    p.append(box((10.0, 0.2, 0.2), loc=(-1.0, -0.7, 9.0), color="lmk_iron"))
    for k in range(7):
        x = -5.4 + k * 1.5
        p.append(tube([(x, -0.7, 9.0), (x, -0.7, 8.2)], 0.03, color="lmk_iron", segs=4))
        pot = lathe([(0.05, 0), (0.6, 0.05), (0.65, 0.8), (0.6, 0.85)], color="copper", segs=10)
        if k == 3:
            move(pot, rot=(100, 0, 30), loc=(x + 1.2, -4.0, 1.4))
        else:
            move(pot, loc=(x, -0.7, 7.2))
        p.append(pot)
    for y in (-5.0, -1.0):
        p.append(box((2.4, 3.4, 3.2), loc=(-10.0, y, 2.55), color="steel"))
        p.append(box((1.8, 2.6, 0.9), loc=(-10.0, y, 3.75), color="steel_dark"))
    sh = [box((1.4, 6.0, 0.15), loc=(-10.6, 4.4, 5.0 + k * 1.6), color="lmk_wood_dk") for k in range(3)]
    p.append(merge(sh, "shelves"))
    p += [EA.ash_drift((3.0, -4.5, 0.95), (6.0, 3.0, 1.2), seed=2, color="lmk_ash"), EA.ash_drift((-6.0, -5.5, 0.95), (4.0, 2.0, 0.8), seed=5, color="lmk_ash"),
          EA.ash_drift((7.5, 3.0, 0.95), (3.0, 3.0, 1.0), seed=9, color="lmk_ash"), EA.ash_drift((-2.0, 3.6, 4.4), (3.5, 1.0, 0.4), seed=11, color="lmk_ash")]
    p.append(drift((-2.0, 5.8, 0.95), 2.2, 1.2, 1.4, color="lmk_soot", seed=3))
    finish(p, "Babel_Grand_Hotel_Kitchen", W, Dp, H,
           HOT + "The ash-filled hotel kitchen (final trial of The Ball): two cast-iron ranges under a steel hood, prep tables, "
                 "a hanging pot rack, sinks, shelving, white tiles gone grey, waist-high drifts of ash. Walls on -X, +X (door) "
                 "and +Y; open at -Y to join a corridor or a second kitchen module.", enterable=True)


# =====================================================================================================
# RUINED LIBRARY ROOFTOP (Grey-Eyed Strategist)
# =====================================================================================================
def library_rooftop():
    W, Dp, H = 32, 32, 12
    p = []
    roof = box((32, 32, 1.2), loc=(0, 0, 0.6), color="lmk_concrete_dk")
    crack = jag([(-9.5, -1.0), (-6.0, -2.5), (-2.5, 0.5), (-4.5, 4.5), (-8.5, 4.0)], 0.5, seed=2)
    boolean(roof, [cutter_xy(crack, 0.3, 2.0)])
    p.append(roof)
    p.append(drift((-6.2, 1.4, 0.3), 2.8, 2.4, 1.3, color="dirt", seed=4))
    cw = crack_web((0, 0), 18, 18, color="soot", rays=8, rings=2, seed=5, thick=0.06)
    xf(cw, rot=(90, 0, 0), loc=(-2.0, 2.0, 1.22))
    p += cw
    for (L, x, y, rz, miss) in ((32, 0, -15.4, 0, ((-6, -1),)), (32, 0, 15.4, 0, ()), (30.8, -15.4, 0, 90, ((4, 9),)), (30.8, 15.4, 0, 90, ())):
        p += balustrade(L, 2.6, STL, loc=(x, y, 1.2), rotz=rz, spacing=1.7, missing=miss, seed=int(x + y))
    drum = revolve([(5.4, 0), (6.4, 0), (6.4, 4.0), (5.4, 4.0)], segs=24, color=STL, loc=(8.5, 8.5, 1.2))
    rnd = random.Random(4)
    for v in drum.data.vertices:
        if v.co.z > 4.0:
            v.co.z += rnd.uniform(-1.6, 0.6)
    drum.data.update()
    p.append(drum)
    p.append(dome_shell(6.4, 0.5, "lmk_copper", e0=0, e1=38, a0=140, a1=330, segs=14, n=5, z0=5.0, x=8.5, y=8.5))
    p.append(revolve([(6.3, 4.6), (6.9, 4.6), (6.9, 5.2), (6.3, 5.2)], 120, 360, segs=16, color=STD, loc=(8.5, 8.5, 0)))
    for k in range(4):
        a = math.radians(30 + 90 * k)
        p.append(box((1.2, 1.2, 4.0), loc=(8.5 + math.cos(a) * 6.9, 8.5 + math.sin(a) * 6.9, 3.2), color=STL))
    sk = [box((6.0, 0.3, 0.3), loc=(-8, -8 + d, 2.4), color="lmk_truss") for d in (-2.5, 2.5)] + \
         [box((0.3, 5.3, 0.3), loc=(-8 + d, -8, 2.4), color="lmk_truss") for d in (-3.0, 0, 3.0)]
    sk.append(box((6.4, 5.8, 1.2), loc=(-8, -8, 1.8), color="lmk_concrete"))
    p.append(merge(sk, "skylight", nobevel=False))
    p.append(box((2.8, 4.8, 0.06), loc=(-9.5, -8, 2.6), rot=(0, 8, 0), color="lmk_glass"))
    urn = lathe([(0.5, 0), (0.7, 0.3), (0.4, 0.6), (0.9, 1.4), (0.8, 1.6)], color=STL, segs=12)
    move(urn, rot=(90, 0, 40), loc=(2.0, -12.0, 2.0))
    p.append(urn)
    p += rubble(3.5, -10.5, 1.2, 2.0, 6, STL, seed=6)
    p += puddles(-12, 12, -12, 12, 1.2, 5, seed=4, size=(1.0, 2.4))
    p += patches(-14, 14, -14, 14, 1.2, 9, seed=3, size=(1.0, 2.6))
    p += patches(-14, 14, -14, 14, 1.2, 5, seed=8, size=(0.8, 1.8), color="lmk_soot", thick=0.03)
    p.append(box((4.0, 4.0, 3.6), loc=(-12.0, 11.0, 3.0), color="lmk_concrete"))
    p.append(box((1.6, 0.2, 2.8), loc=(-12.0, 8.95, 2.6), color="lmk_wood_dk"))
    finish(p, "Babel_Ruined_Library_Rooftop", W, Dp, H,
           "Roof of Old Babel's ruined library: cracked concrete (top z=1.2) with a broken-open seam full of soil where "
           "Missions/God_Tier/The_Grey_Eyed_Strategist/Rooftop_Olive_Tree grows (plant it at (-6.2, 1.4, 1.2)), stone "
           "balustrade with gaps, the stump of the reading-room dome with a shard of copper shell, a skylight frame, stair hut, "
           "puddles. Sits on any tower top.", enterable=True)


K.run_batch([
    ("museum_portico", museum_portico),
    ("museum_statue_gallery", museum_statue_gallery),
    ("museum_gallery_end", museum_gallery_end),
    ("museum_east_hall", museum_east_hall),
    ("hotel_entrance", hotel_entrance),
    ("hotel_floor_bay", hotel_floor_bay),
    ("hotel_ballroom", hotel_ballroom),
    ("hotel_stairwell", hotel_stairwell),
    ("hotel_kitchen", hotel_kitchen),
    ("library_rooftop", library_rooftop),
])
