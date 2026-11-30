"""AFTERSKY - Environment/Landmarks, the Skyfall Isles and the Wound: the floating Jade Palace (The Monkey King), the
giant's cloud-castle gate (Jack and the Beanstalk), a floating debris wall of the Labyrinth (Icarus), the throne room
of the twelve (The Thunder Sovereign) and the forge in the heart of the volcano (The Smith of the Burning Mountain).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_sky.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

K.define_material("lmk_cloud", "snow", "c9ccd0")
JADE = "The floating Jade Palace on the Skyfall Isles: white marble, faded vermilion lacquer, jade-glazed roofs. "
MB, MBD = "lmk_marble", "lmk_marble_dk"


def _lattice(w, h, loc, seed=0, broken=0.0):
    rnd = random.Random(seed)
    out = [box((w, 0.25, 0.3), loc=(0, 0, h - 0.15), color="lmk_wood_dk"), box((w, 0.25, 0.3), loc=(0, 0, 0.15), color="lmk_wood_dk"),
           box((w, 0.25, 0.3), loc=(0, 0, h * 0.3), color="lmk_wood_dk")]
    bars = []
    for i in range(int(w / 0.6)):
        x = -w / 2 + 0.3 + i * 0.6
        if rnd.random() < broken:
            continue
        bars.append(nob(box((0.08, 0.1, h * 0.7 - 0.3), loc=(x, 0, h * 0.3 + (h * 0.7) / 2), color="lmk_wood_dk")))
    for j in range(int(h * 0.7 / 0.6)):
        if rnd.random() < broken:
            continue
        bars.append(nob(box((w, 0.1, 0.08), loc=(0, 0, h * 0.3 + 0.3 + j * 0.6), color="lmk_wood_dk")))
    out.append(merge(bars, "lattice"))
    out.append(box((w - 0.2, 0.15, h * 0.3 - 0.3), loc=(0, 0, h * 0.15), color="lmk_lacquer"))
    return xf(out, loc=loc)


def _ridge_beasts(L, z, y=0.0, color="lmk_jade_dk"):
    out = [box((L, 0.9, 0.9), loc=(0, y, z), color=color)]
    for sx in (-1, 1):
        out.append(cone(0.6, 1.8, loc=(sx * L / 2, y, z + 0.9), rot=(0, sx * -25, 0), color=color, segs=6))
        out.append(torus(0.6, 0.18, loc=(sx * (L / 2 - 0.3), y, z + 1.2), rot=(90, 0, 0), arc=220, color=color, seg=10, seg2=4))
    out.append(sphere(0.6, loc=(0, y, z + 1.0), color="lmk_gilt", segs=10, rings=6))
    return out


def jade_palace_hall():
    W, Dp, H = 32, 20, 26
    p = [box((30.0, 18.0, 1.6), loc=(0, 0, 0.8), color=MB)]
    p.append(stairs(8.0, 3, 0.53, 0.6, MB, loc=(0, -10.0 + 0.0, 0.0)))
    xs = [-12.5 + 5 * k for k in range(6)]
    cols = []
    for y in (-6.5, 6.5):
        for x in xs:
            cols.append(cyl(0.6, 9.0, loc=(x, y, 6.1), color="lmk_lacquer", segs=12))
            cols.append(cyl(0.85, 0.5, loc=(x, y, 1.85), color=MBD, segs=12))
    for x in (-12.5, 12.5):
        cols.append(cyl(0.6, 9.0, loc=(x, 0.0, 6.1), color="lmk_lacquer", segs=12))
    p.append(merge(cols, "columns", nobevel=False))
    br = []
    for y in (-6.5, 6.5):
        br.append(box((28.0, 1.0, 0.8), loc=(0, y, 10.9), color="lmk_lacquer"))
        for x in xs:
            br.append(box((1.6, 1.6, 0.6), loc=(x, y, 11.6), color="lmk_jade_dk"))
            br.append(box((2.4, 1.2, 0.5), loc=(x, y, 12.15), color="lmk_lacquer"))
    p.append(merge(br, "brackets", nobevel=False))
    for i in range(5):
        x = (xs[i] + xs[i + 1]) / 2
        if i == 2:
            p += door_leaf(2.2, 8.6, color="lmk_lacquer", loc=(x - 2.2, -6.0, 1.6), rotz=-70)
            continue
        p += _lattice(4.4, 8.6, (x, -6.5, 1.6), seed=i, broken=0.25 if i in (1, 4) else 0.03)
    p.append(box((25.0, 0.6, 9.0), loc=(0, 6.5, 6.1), color="lmk_lacquer"))
    for x in (-12.5, 12.5):
        p.append(box((0.6, 13.0, 9.0), loc=(x, 0, 6.1), color="lmk_lacquer"))
    low = curved_roof(32.0, 20.0, 2.6, "lmk_jade", z0=11.8, lift=1.0, ridge_w=24.0, T=0.5, nseg=5, concave=1.4)
    p.append(low)
    p.append(box((24.0, 12.0, 3.2), loc=(0, 0, 14.6), color="lmk_lacquer"))
    up = curved_roof(30.0, 17.0, 7.0, "lmk_jade", z0=16.0, lift=1.4, ridge_w=16.0, T=0.6)
    boolean(up, [cutter_xy(jag_circle(1.6, 7.0, -4.0, n=8, amt=0.3, seed=3), 18, 30)])
    p.append(up)
    p += _ridge_beasts(16.4, 23.4)
    p.append(box((1.2, 0.5, 3.0), loc=(0, -6.5, 14.5), color="lmk_gilt"))
    p += moss_on([up, low], thresh=0.85, thick=0.05, seed=2, ragged=0.35)
    finish(p, "Skyfall_Jade_Palace_Hall", W, Dp, H,
           JADE + "Main hall: marble podium (floor z=1.6) with front steps, 6 x 3 vermilion columns with bracket sets, carved "
                  "lattice doors (two panels smashed, the centre door open), a double-eave jade-tiled roof with ridge beasts and "
                  "a gilt pearl, one hole in the upper roof. Sits on Jade_Palace_Terrace. Front -Y.", enterable=True)


def jade_palace_terrace():
    W, Dp, H = 36, 32, 20
    p = []
    rk = rock(1.0, color="lmk_granite", seed=11, subdiv=3, jitter=0.25)
    move(rk, scale=(17.0, 15.0, 13.0))
    for v in rk.data.vertices:
        if v.co.z > 0:
            v.co.z = min(v.co.z, 0.5) * 0.3
    rk.data.update()
    move(rk, loc=(0, 0, 13.0))
    p.append(rk)
    p.append(box((34.0, 30.0, 1.8), loc=(0, 0, 14.9), color=MB))
    p.append(box((34.6, 30.6, 0.5), loc=(0, 0, 14.0), color=MBD))
    p += flagstones(33.0, 29.0, 3.0, MB, z=16.0, seed=3, missing=0.03, color2="lmk_marble_dk", thick=0.15, sink=0.05)
    for (L, x, y, rz, miss) in ((34, 0, -14.6, 0, ((-3.5, 3.5),)), (34, 0, 14.6, 0, ()), (29.2, -16.6, 0, 90, ((4, 8),)), (29.2, 16.6, 0, 90, ())):
        p += balustrade(L, 2.4, MB, loc=(x, y, 15.8), rotz=rz, spacing=1.9, missing=miss, seed=int(x * 3 + y))
    rnd = random.Random(4)
    for k in range(5):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(3, 10)
        L = rnd.uniform(2.5, 4.0)
        x, y = math.cos(a) * r, math.sin(a) * r
        p.append(tube([(x, y, 4.5), (x + 0.4, y - 0.3, 4.5 - L * 0.5), (x - 0.2, y + 0.2, 4.5 - L * 0.95)], [0.4, 0.25, 0.05], color="bark", segs=6,
                      smooth=2))
    for (x, y) in ((-10.0, -9.0), (9.0, 8.0)):
        p += chain((x, y, 6.0), (x + 0.6, y - 0.4, 0.2), sag=0.1, r=0.22, color="lmk_iron")
    p += rubble(12.0, -10.5, 16.0, 1.6, 4, MB, seed=7)
    finish(p, "Skyfall_Jade_Palace_Terrace", W, Dp, H,
           JADE + "Floating isle chunk with the palace's marble terrace on top (deck z=16, 34 x 30), white balustrades with "
                  "gaps (front gap at the centre for a bridge or updraft landing), roots and broken chains hanging from the "
                  "rock underside. Put Jade_Palace_Hall on it (hall z=0 -> terrace z=16).", enterable=True)


def jade_palace_gate():
    W, Dp, H = 24, 12, 20
    p = [box((22.0, 10.0, 1.4), loc=(0, 0, 0.7), color=MB)]
    for x in (-9.0, -3.2, 3.2, 9.0):
        for y in (-3.0, 3.0):
            p.append(cyl(0.55, 8.0, loc=(x, y, 5.4), color="lmk_lacquer", segs=12))
    p.append(box((20.0, 6.6, 1.0), loc=(0, 0, 9.9), color="lmk_lacquer"))
    for sx in (-1, 1):
        p.append(box((5.4, 0.5, 8.0), loc=(sx * 6.1, 0, 5.4), color="lmk_lacquer"))
        nails = [nob(sphere(0.12, loc=(sx * 6.1 + dx, -0.3, z), color="lmk_gilt", segs=6, rings=4)) for dx in (-1.6, -0.6, 0.4, 1.4) for z in (3, 5, 7)]
        p.append(merge(nails, "nails"))
    for sx in (-1, 1):
        lf = box((3.0, 0.4, 7.6), loc=(0, 0, 0), color="lmk_lacquer")
        move(lf, loc=(sx * 1.5, 0, 3.8))
        move(lf, rot=(0, 0, sx * 55), loc=(sx * 1.6, -0.5, 1.4))
        p.append(lf)
    p.append(curved_roof(24.0, 12.0, 5.4, "lmk_jade", z0=10.4, lift=1.2, ridge_w=14.0, T=0.5))
    p += _ridge_beasts(14.4, 16.0)
    for sx in (-1, 1):
        li = [box((1.8, 2.4, 1.2), loc=(0, 0, 2.0), color=MB), sphere(0.9, loc=(0, -0.2, 3.3), color=MB, segs=10, rings=7, scale=(1, 0.9, 1.1)),
              sphere(0.75, loc=(0, -0.7, 4.3), color=MB, segs=10, rings=7), sphere(0.35, loc=(0, -1.3, 4.6), color=MB, segs=8, rings=5)]
        p += xf(li, loc=(sx * 9.5, -4.0, 0.0))
    p += patches(-10, 10, -4.5, 4.5, 1.4, 4, seed=2, size=(0.6, 1.6))
    finish(p, "Skyfall_Jade_Palace_Gate", W, Dp, H,
           JADE + "Gate pavilion: four pairs of vermilion columns, studded side panels, a central doorway with both leaves "
                  "swung open, a jade hip roof with ridge beasts, two marble guardian lions. Front -Y. Place at the head of the "
                  "chain bridges / updraft landing.", enterable=True)


def jade_palace_pagoda():
    W, Dp, H = 14, 14, 40
    p = [box((13.0, 13.0, 1.6), loc=(0, 0, 0.8), color=MB)]
    z = 1.6
    for i in range(5):
        s = 9.0 - i * 1.3
        h = 5.2 - i * 0.35
        body = box((s, s, h), loc=(0, 0, z + h / 2), color="lmk_lacquer")
        boolean(body, [cutter_xz(arch_pts(1.6, 2.6 - i * 0.1, "round"), y=-s / 2, depth=1.0, loc=(0, 0, z + 0.6))])
        p.append(body)
        p.append(curved_roof(s + 4.0, s + 4.0, 1.6, "lmk_jade", z0=z + h, lift=0.9, ridge_w=0.5, T=0.4, nseg=4, concave=1.2))
        p.append(box((s * 0.8, s * 0.8, 0.6), loc=(0, 0, z + h + 1.4), color="lmk_lacquer"))
        z += h + 1.6
    sp = lathe([(0.8, 0), (0.6, 0.6), (0.3, 1.0)] + [(0.45 - 0.05 * k, 1.4 + k * 0.7) for k in range(6)] + [(0.2, 6.0), (0.05, 7.0)],
               loc=(0, 0, z), color="lmk_gilt", segs=10)
    p.append(sp)
    br = cyl(0.05, 4.0, loc=(1.0, 0, z + 4.0), rot=(0, 35, 0), color="lmk_iron", segs=4)
    p.append(br)
    p += moss_on([p[2]], thresh=0.85, thick=0.04, seed=4)
    finish(p, "Skyfall_Jade_Palace_Pagoda", W, Dp, H,
           JADE + "Five-storey pagoda with shrinking vermilion storeys, upturned jade eaves and a gilt finial spire (40 tall). "
                  "Doors face -Y on every storey. Stand on a terrace corner or its own small isle.")


# =====================================================================================================
# THE GIANT'S CLOUD CASTLE (Jack and the Beanstalk)
# =====================================================================================================
def cloud_castle_gate():
    W, Dp, H = 40, 20, 40
    p = []
    for sx in (-1, 1):
        tw = cyl(6.0, 32.0, loc=(sx * 14.0, 0, 18.0), color="lmk_marble", segs=24)
        boolean(tw, [cutter_xz(arch_pts(1.6, 5.0, "round"), y=-6.0, depth=3, loc=(sx * 14.0, 0, z)) for z in (14.0, 24.0)])
        p.append(tw)
        p.append(revolve([(6.0, 33.6), (6.8, 33.6), (6.8, 34.6), (6.0, 34.6)], segs=24, color=MBD, loc=(sx * 14.0, 0, 0)))
        if sx < 0:
            p.append(cone(7.2, 6.0, loc=(sx * 14.0, 0, 37.6), color="lmk_slate", segs=24))
        else:
            rf = cone(7.2, 6.0, loc=(0, 0, 0), color="lmk_slate", segs=24)
            move(rf, rot=(0, 0, 0), loc=(sx * 14.0, 0, 37.6))
            boolean(rf, [cutter_xy(jag([(10.0, -8.0), (22.0, -8.0), (22.0, 2.0), (12.0, -1.0)], 0.6, seed=3), 34, 44)])
            p.append(rf)
    gw = wall(16.0, 36.0, 8.0, "lmk_marble", openings=[(0, 2.0, 16.0, 30.0, "round")], y=0.0, z0=0.0)
    p.append(gw)
    p.append(rib(16.0, 30.0, "round", 1.4, MBD, y=-4.2, z0=2.0))
    pc = []
    for k in range(9):
        x = -6.4 + k * 1.6
        pc.append(box((0.45, 0.45, 12.0), loc=(x, -1.0, 26.0), color="lmk_iron"))
        pc.append(cone(0.35, 1.2, loc=(x, -1.0, 19.4), rot=(180, 0, 0), color="lmk_iron", segs=5))
    for j in range(5):
        pc.append(box((14.0, 0.45, 0.45), loc=(0, -1.0, 21.0 + j * 2.4), color="lmk_iron"))
    p.append(merge(pc, "portcullis", nobevel=False))
    p += crenellations(16.0, 1.6, 3.0, "lmk_marble", loc=(0, -3.2, 36.0), merlon=2.6, gap=1.8, seed=2, broken=0.15)
    rnd = random.Random(7)
    cl = []
    for k in range(22):
        x = rnd.uniform(-19, 19)
        y = rnd.uniform(-9, 9)
        r = rnd.uniform(2.0, 4.2)
        o = ico(r, loc=(x, y, r * 0.55), color="lmk_cloud", subdiv=2, scale=(1.3, 1.0, 0.6))
        cl.append(o)
    cm = merge(cl, "clouds", nobevel=True)
    for v in cm.data.vertices:
        if v.co.z < 0:
            v.co.z = 0.0
        v.co.x = max(-20, min(20, v.co.x))
        v.co.y = max(-10, min(10, v.co.y))
    cm.data.update()
    p.append(cm)
    p += hanging_kelp(-17.0, -11.0, -6.1, 33.0, n=4, seed=2, L=(3.0, 8.0), color="leaf_dark")
    finish(p, "Skyfall_Cloud_Castle_Gate", W, Dp, H,
           "Gate of the giant's castle in the clouds above the Skyfall Isles, built to GIANT scale (the giant is ~41 tall): "
           "pale marble round towers (one slate cone roof torn), a 16 x 30 arched gateway with an iron portcullis half "
           "raised (players walk under it; the giant ducks), crenellations, all rising from solid cloud banks (walkable). "
           "Reached by the beanstalk.", enterable=True)


# =====================================================================================================
# THE LABYRINTH (Icarus)
# =====================================================================================================
def labyrinth_debris_wall():
    W, Dp, H = 32, 6, 16
    p = []
    rnd = random.Random(12)
    ch = []
    for i in range(26):
        x = rnd.uniform(-14.5, 14.5)
        z = rnd.uniform(3.0, 13.0)
        s = (rnd.uniform(2.5, 6.0), rnd.uniform(1.0, 2.4), rnd.uniform(1.8, 4.0))
        ch.append(chunk(s, loc=(x, rnd.uniform(-0.6, 0.6), z), rot=(rnd.uniform(-15, 15), rnd.uniform(-30, 30), rnd.uniform(-10, 10)),
                        color=rnd.choice(["lmk_concrete", "lmk_concrete_dk", "asphalt"]), seed=i, noise_amt=0.1))
    p.append(merge(ch, "slabs"))
    gd = [beam((-15.0, -1.6, 4.0), (14.0, -1.4, 11.0), 0.5, 1.4, color="lmk_truss"), beam((-12.0, 1.4, 14.0), (13.0, 1.2, 5.0), 0.5, 1.4, color="lmk_truss"),
          beam((2.0, -2.0, 1.5), (4.0, -1.0, 15.0), 0.5, 1.0, color="lmk_truss")]
    p.append(merge(gd, "girders", nobevel=False))
    door = box((4.0, 0.3, 3.0), loc=(-6.0, -2.4, 7.0), rot=(0, 12, 5), color="enva_cab_blue")
    boolean(door, [box((2.6, 1, 1.2), loc=(-6.2, -2.4, 7.8), rot=(0, 12, 5))])
    p.append(door)
    p.append(box((3.4, 0.15, 2.2), loc=(6.5, -2.5, 10.5), rot=(0, -20, 0), color="enva_sign_green"))
    p.append(cyl(0.08, 4.0, loc=(6.5, -2.6, 8.0), rot=(0, -20, 0), color="lmk_iron", segs=5))
    p.append(tube([(-14.0, 2.4, 8.0), (-6.0, 2.0, 9.0), (2.0, 2.4, 7.0), (10.0, 2.2, 8.5)], 0.5, color="rust", segs=10, smooth=2))
    for k in range(8):
        x = rnd.uniform(-13, 13)
        p.append(rebar((x, rnd.uniform(-1, 1), rnd.uniform(3, 12)), (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)), rnd.uniform(1.5, 3.0), seed=k))
    p.append(lathe([(0.0, 0), (0.6, 0.1), (0.8, 0.9), (0.6, 1.0)], loc=(10.0, -2.0, 3.0), rot=(70, 0, 20), color="traffic_cone", segs=10))
    finish(p, "Skyfall_Labyrinth_Debris_Wall", W, Dp, H,
           "One wall of the Labyrinth (Too Close): old-world debris - concrete and asphalt slabs, girders, a car door, a blank "
           "road sign, a big pipe, rebar - fused into a floating 32 x 16 wall with ragged top and bottom (no base: it "
           "floats). Scatter and rotate copies around Missions/Fable/Icarus/Labyrinth_Platform pieces; script them to shift "
           "when unobserved.")


# =====================================================================================================
# THRONE ROOM OF THE TWELVE (The Thunder Sovereign)
# =====================================================================================================
def throne_room_of_the_twelve():
    W, Dp, H = 40, 40, 16
    p = [cyl(19.6, 1.6, loc=(0, 0, 0.8), color=MB, segs=48)]
    p.append(cyl(19.9, 0.5, loc=(0, 0, 0.25), color=MBD, segs=48))
    p.append(torus(6.0, 0.12, loc=(0, 0, 1.62), color="lmk_gilt", seg=40, seg2=4, scale=(1, 1, 0.4)))
    p.append(torus(12.5, 0.12, loc=(0, 0, 1.62), color="lmk_gilt", seg=48, seg2=4, scale=(1, 1, 0.4)))
    rays = []
    for k in range(12):
        a = TAU * k / 12
        rays.append(nob(box((6.4, 0.2, 0.06), loc=(math.cos(a) * 9.2, math.sin(a) * 9.2, 1.62), rot=(0, 0, math.degrees(a)), color="lmk_gilt")))
    p.append(merge(rays, "rays"))
    disc = cyl(2.5, 0.1, loc=(0, 0, 1.65), color="lmk_gilt", segs=24)
    p.append(disc)
    pl = []
    for k in range(12):
        a = TAU * k / 12 + math.pi / 12
        pl.append(box((4.2, 4.2, 0.8), loc=(math.cos(a) * 15.0, math.sin(a) * 15.0, 2.0), rot=(0, 0, math.degrees(a)), color=MBD))
    p.append(merge(pl, "throne_plinths", nobevel=False))
    rnd = random.Random(12)
    for k in range(12):
        a = TAU * k / 12
        x, y = math.cos(a) * 18.4, math.sin(a) * 18.4
        br = None if k % 4 else rnd.uniform(3.0, 8.0)
        p += column(0.8, 13.0, MB, loc=(x, y, 1.6), style="tuscan", segs=12, broken=br, seed=k)
    ent = []
    for k in range(12):
        if k in (4, 5, 9):
            continue
        a0, a1 = 360 * k / 12, 360 * (k + 1) / 12
        ent.append(revolve([(17.4, 14.6), (19.4, 14.6), (19.4, 15.8), (17.4, 15.8)], a0, a1, segs=4, color=MB))
    p.append(merge(ent, "entablature", nobevel=False))
    for k in (4, 9):
        a = TAU * (k + 0.5) / 12
        d = cyl(0.8, 2.0, color=MB, segs=12)
        move(d, rot=(90, 0, math.degrees(a)), loc=(math.cos(a) * 14.0, math.sin(a) * 14.0, 2.4))
        p.append(d)
    cw = crack_web((0, 0), 16, 16, color="ash_light", rays=8, rings=3, seed=3, thick=0.05)
    xf(cw, rot=(90, 0, 0), loc=(5.0, -6.0, 1.63))
    p += cw
    finish(p, "Skyfall_Throne_Room_of_the_Twelve", W, Dp, H,
           "The throne room on the highest Skyfall Isle (The Climb): a 39-diameter marble disc (floor z=1.6) with a gilt "
           "sunburst inlay, twelve plinths on a ring of radius 15 for the twelve Missions/God_Tier/The_Thunder_Sovereign/"
           "Empty_Throne_of_the_Twelve props (face them inward, top z=2.4), and a ring of twelve columns (three snapped) under "
           "a broken entablature. Open to the storm sky. Sits on top of a Skyfall isle.", enterable=True)


# =====================================================================================================
# THE FORGE IN THE HEART OF THE VOLCANO (The Smith of the Burning Mountain)
# =====================================================================================================
def volcanic_forge_hall():
    W, Dp, H = 32, 32, 24
    BA = "lmk_basalt"
    p = [box((32, 32, 1.2), loc=(0, 0, 0.6), color=BA)]
    p += flagstones(30, 30, 3.0, "lmk_basalt", z=1.35, seed=4, missing=0.05, color2="stone_dark", thick=0.15)
    ch = []
    for (x0, y0, x1, y1) in ((-15.0, -6.0, -2.0, -6.0), (-2.0, -6.0, 6.0, 2.0), (6.0, 2.0, 15.0, 2.0), (-8.0, 15.0, -8.0, -6.0)):
        L = math.hypot(x1 - x0, y1 - y0)
        c = box((L + 1.8, 1.8, 0.4), loc=((x0 + x1) / 2, (y0 + y1) / 2, 1.3), rot=(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))), color="glow_ember")
        ch.append(c)
        for s in (-1, 1):
            lip = box((L + 1.8, 0.4, 0.6), loc=(0, s * 1.1, 1.55), color="stone_dark")
            move(lip, rot=(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))), loc=((x0 + x1) / 2, (y0 + y1) / 2, 0))
            p.append(lip)
    p += ch
    tiles_cut = [cutter_xy([(x0 - 0.9 + (0 if x0 != x1 else 0), y0 - 0.9), (x1 + 0.9, y0 - 0.9), (x1 + 0.9, y1 + 0.9), (x0 - 0.9, y1 + 0.9)], 1.0, 2.0)
                 for (x0, y0, x1, y1) in ((-15.0, -6.0, -2.0, -6.0), (6.0, 2.0, 15.0, 2.0))]
    for t in p[1:3]:
        boolean(t, [dup(c) for c in tiles_cut])
    for c in tiles_cut:
        K.delete(c)
    hearth = wall(14.0, 14.0, 6.0, BA, openings=[(0, 1.2, 7.0, 8.0, "round")], y=12.0)
    p.append(hearth)
    p.append(box((6.6, 4.0, 1.4), loc=(0, 12.0, 1.9), color="stone_dark"))
    p.append(box((5.8, 3.6, 0.3), loc=(0, 12.0, 2.75), color="glow_fire"))
    p.append(cone(2.4, 4.0, loc=(0, 13.0, 4.8), color="glow_ember", segs=8))
    p.append(box((10.0, 8.0, 8.0), loc=(0, 12.0, 18.0), color=BA, taper=(0.4, 0.5)))
    for x in (-11.0, 11.0):
        for y in (-11.0, 5.0):
            p.append(cyl(1.4, 22.0, loc=(x, y, 12.2), color=BA, segs=6))
    bel = [box((3.0, 5.0, 1.4), loc=(0, 0, 0.7), color="lmk_wood_dk"), box((2.8, 4.6, 1.2), loc=(0, 0, 1.9), rot=(10, 0, 0), color="leather_dark"),
           box((3.0, 5.0, 0.6), loc=(0, 0.3, 3.0), rot=(18, 0, 0), color="lmk_wood_dk"), cyl(0.4, 3.0, loc=(0, -3.6, 1.0), rot=(90, 0, 0), color="lmk_iron", segs=8)]
    p += xf(bel, rot=(0, 0, 90), loc=(-9.0, 10.0, 1.2))
    rack = [box((0.6, 0.6, 7.0), loc=(sx * 3.0, 0, 3.5), color="lmk_iron") for sx in (-1, 1)] + [box((6.6, 0.6, 0.6), loc=(0, 0, 6.6), color="lmk_iron")]
    hm = [cyl(0.25, 9.0, loc=(-1.2, -0.4, 4.0), rot=(0, 8, 0), color="lmk_wood_dk", segs=8), box((2.6, 1.8, 1.8), loc=(-0.6, -0.4, 8.4), rot=(0, 8, 0), color="lmk_iron")]
    p += xf(rack + hm, loc=(11.0, 12.0, 1.2))
    p += chain((-4.0, 12.0, 22.0), (-4.0, 9.0, 8.0), sag=0.4, r=0.25, color="lmk_iron")
    p += chain((5.0, 10.0, 22.0), (6.0, 6.0, 10.0), sag=0.6, r=0.25, color="lmk_iron")
    p.append(drift((-12.0, -12.0, 1.2), 2.6, 2.4, 1.0, color="charcoal", seed=3))
    p.append(drift((12.0, -12.0, 1.2), 3.0, 2.0, 1.2, color="lmk_soot", seed=5))
    finish(p, "Wound_Volcanic_Forge_Hall", W, Dp, H,
           "The smith-god's forge in the heart of the volcano under the Wound: a basalt floor (z=1.35) cut by channels of "
           "molten metal that still burn (_Glow mesh, ember), a great arched hearth with a live fire (_Glow2) under a "
           "tapering flue, hexagonal basalt pillars, giant bellows, a hammer rack, hanging chains. Place "
           "Missions/God_Tier/The_Smith_of_the_Burning_Mountain/Volcanic_Anvil at the centre and the Bronze_Giant here.",
           enterable=True)


K.run_batch([
    ("jade_palace_hall", jade_palace_hall),
    ("jade_palace_terrace", jade_palace_terrace),
    ("jade_palace_gate", jade_palace_gate),
    ("jade_palace_pagoda", jade_palace_pagoda),
    ("cloud_castle_gate", cloud_castle_gate),
    ("labyrinth_debris_wall", labyrinth_debris_wall),
    ("throne_room_of_the_twelve", throne_room_of_the_twelve),
    ("volcanic_forge_hall", volcanic_forge_hall),
])
