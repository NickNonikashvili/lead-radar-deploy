"""AFTERSKY - Environment/Landmarks, the Frostbound Reach: the palace cellar half-buried in snow and the palace ruin above
it (Rasputin), the Snow Queen's ice palace under the great lake (The Snow Queen) and the old mill (Rumpelstiltskin).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_reach.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

K.define_material("lmk_baroque", "concrete", "8b968f")
K.define_material("lmk_baroque_trim", "concrete", "b3b0a6")
BR, BRD = "lmk_brick", "lmk_brick_dk"
ICE, ICED = "lmk_ice", "lmk_ice_deep"


# =====================================================================================================
# PALACE CELLAR (Rasputin)
# =====================================================================================================
def palace_cellar():
    W, Dp, H = 24, 16, 12
    p = [box((24, 16, 0.6), loc=(0, 0, 0.3), color=BRD)]
    p += flagstones(21.6, 14.4, 1.8, "lmk_granite", z=0.75, seed=3, missing=0.05, thick=0.15)
    for s in (-1, 1):
        p.append(box((1.2, 16, 6.5), loc=(s * 11.4, 0, 3.25), color=BRD))
    vt = vault(21.6, 16, 0.8, BR, kind="segmental", rise=4.5, z0=6.5)
    boolean(vt, [cutter_xy(jag_circle(1.0, 6.0, -3.0, n=8, amt=0.3, seed=2), 6, 14)])
    p.append(vt)
    inner = vault_inner_z(21.6, "segmental", rise=4.5)
    end = [(-12.0, 0.6), (12.0, 0.6), (12.0, 6.5)] + [(x * 1.05, z + 6.6 + 0.6) for (x, z) in inner[2:]] + [(-12.0, 6.5)]
    fw = panel(end, 1.2, BRD, y=-7.4, openings=[(-6.0, 0.6, 3.6, 7.0, "round"), (5.0, 7.0, 3.0, 2.2, "segmental")])
    bw = panel(end, 1.2, BRD, y=7.4)
    p += [fw, bw]
    bars = [nob(cyl(0.06, 2.4, loc=(4.0 + k * 0.6, -7.4, 8.2), color="lmk_iron", segs=4)) for k in range(4)]
    bars[2] = None
    p.append(merge([b for b in bars if b], "bars"))
    p += door_leaf(3.4, 6.6, color="lmk_wood_dk", loc=(-7.7, -6.6, 0.6), rotz=70)
    p.append(drift((4.6, -5.2, 0.75), 3.6, 2.6, 3.2, color="snow", seed=3))
    p.append(drift((5.0, -6.6, 6.9), 1.6, 0.6, 0.4, color="snow", seed=5))
    rack = []
    for k in range(4):
        x = -9.0 + k * 3.0
        if k == 2:
            continue
        rack += [box((0.2, 1.6, 5.4), loc=(x + dx, 6.0, 3.45), color="lmk_wood_dk") for dx in (-1.3, 1.3)]
        rack += [box((2.8, 1.6, 0.15), loc=(x, 6.0, 1.2 + j * 1.2), color="lmk_wood_dk") for j in range(5)]
        for j in range(4):
            for i in range(4):
                if (i + j + k) % 3 == 0:
                    continue
                rack.append(nob(cyl(0.18, 1.3, loc=(x - 0.9 + i * 0.6, 6.0, 1.75 + j * 1.2), rot=(90, 0, 0), color="glass_dark", segs=6)))
    p.append(merge(rack, "wine_racks"))
    for i, (x, y, rz) in enumerate(((9.0, 3.0, 0), (9.0, -0.4, 0), (8.6, 5.6, 80))):
        b = lathe([(1.1, 0), (1.35, 0.9), (1.4, 1.5), (1.35, 2.1), (1.1, 3.0)], color="lmk_wood", segs=14)
        move(b, rot=(0, 90, rz), loc=(x - 1.5, y, 2.2 if i < 2 else 1.6))
        p.append(b)
        for f in (0.4, 2.6):
            hp = torus(1.3, 0.06, color="lmk_iron", seg=16, seg2=4)
            move(hp, loc=(0, 0, f))
            move(hp, rot=(0, 90, rz), loc=(x - 1.5, y, 2.2 if i < 2 else 1.6))
            p.append(nob(hp))
    for (x, y) in ((-10.6, -3.0), (-10.6, 3.0)):
        p.append(box((0.4, 1.0, 1.0), loc=(x, y, 4.6), color="lmk_iron"))
        p += candles_dead(x + 0.1, y, 4.9, n=2, seed=int(y))
    p += icicles((-6.0, -3.0, 10.6), (6.0, 3.0, 10.6), 5, length=(0.3, 0.9), seed=2)
    p += patches(-9, 9, -6, 4, 0.76, 6, seed=4, size=(0.8, 2.0), color="frost", thick=0.03)
    p += icicles((3.6, -6.9, 7.0), (6.4, -6.9, 7.0), 6, length=(0.4, 1.2), seed=5)
    finish(p, "Reach_Snowbound_Palace_Cellar", W, Dp, 13,
           "Brick-vaulted wine cellar under the snowbound palace (The Cellar): floor z=0.9, segmental vault to z=11.8, wine "
           "racks with bottles, barrels on their sides, iron candle brackets, frost on the floor and icicles from cracks; "
           "snow pours in through a barred window at -Y and heaps on the floor. Arched door at (-6, -8) meets "
           "Palace_Cellar_Entrance. Place Missions/Historical/Rasputin/Poisoned_Cake_Table in the middle.", enterable=True)


def palace_cellar_entrance():
    W, Dp, H = 16, 16, 11
    p = [box((16, 16, 0.6), loc=(0, 0, 0.3), color=BRD)]
    for s in (-1, 1):
        p.append(box((1.6, 16.0, 7.6), loc=(s * 3.2, 0, 3.8), color="lmk_granite"))
    p.append(stairs(4.8, 10, 0.68, 1.2, "lmk_granite", loc=(0, 4.0, 0.6), rotz=180, worn=0.4, seed=3))
    gate = panel([(-4.0, 0.6), (4.0, 0.6), (4.0, 10.6), (-4.0, 10.6)], 1.4, "lmk_baroque", y=7.2,
                 openings=[(0, 0.6, 3.6, 7.0, "round")])
    break_top(gate, -4, 4, ragged_line(-4, 4, 9.4, 0.8, seed=4), y=7.2)
    p.append(gate)
    p.append(rib(3.6, 7.0, "round", 0.5, "lmk_baroque_trim", y=6.4, z0=0.6))
    for sx in (-1, 1):
        stub = box((4.6, 3.0, 10.0), loc=(sx * 6.6, 6.2, 5.6), color="lmk_baroque")
        break_top(stub, sx * 6.6 - 2.3, sx * 6.6 + 2.3, ragged_line(sx * 6.6 - 2.3, sx * 6.6 + 2.3, 8.0 + sx, 1.0, seed=sx + 5), y=6.2)
        p.append(stub)
    for (x, y, rx, ry, h, sd) in ((-6.0, -3.5, 2.0, 4.3, 7.8, 1), (6.0, -3.0, 2.0, 4.8, 7.6, 2), (-6.0, 2.6, 1.9, 2.6, 8.2, 3),
                                  (6.0, 2.4, 1.9, 2.6, 8.0, 4)):
        p.append(drift((x, y, 0.6), rx, ry, h, color="snow", seed=sd, exp=5.0, nr=6))
    for y in (-6.0, -2.0):
        p.append(drift((0.4, y, 0.6 + (8 - y) * 0.0 + max(0.0, (4.0 - y) * 0.6) - 0.6), 1.8, 1.4, 0.6, color="snow", seed=int(y) + 9))
    p += snow_on([o for o in p[:3]], thresh=0.6, thick=0.35, noise=0.25, seed=2)
    p += icicles((-1.8, 6.4, 7.6), (1.8, 6.4, 7.6), 6, length=(0.4, 1.4), seed=6)
    finish(p, "Reach_Snowbound_Palace_Cellar_Entrance", W, Dp, H,
           "Sunken stone stair (10 steps, 6.8 down) between snow-capped retaining walls, ending at the cellar's arched doorway "
           "in a broken stub of the palace wall; snow drifts bury both sides to ~z=7.6, so in the world only the gap of the "
           "stair shows. Module base = cellar floor level. The doorway (y=+7.2, x=0) lines up with Palace_Cellar's -Y door "
           "(shift the cellar 6 along X).", enterable=True)


def palace_ruin_facade():
    W, Dp, H = 32, 8, 26
    p = []
    rust_ops = [(x, 2.0, 3.0, 6.0, "round") for x in (-12, -6, 0, 6, 12)]
    nob_ops = [(x, 11.0, 3.0, 7.0, "rect") for x in (-12, -6, 0, 6, 12)]
    fw = wall(32, 24.0, 1.6, "lmk_baroque", openings=rust_ops + nob_ops, y=1.0)
    break_top(fw, -16, 16, ragged_line(-16, 4, 24.0, 0.2, seed=1)[:-1] + [(4, 23.5), (7.0, 18.5), (10.0, 15.0), (13.0, 16.5), (16.0, 12.0)], y=1.0)
    p.append(fw)
    for z in (2.0, 4.0, 6.0, 8.0):
        p.append(box((32, 0.4, 0.3), loc=(0, 0.05, z), color="lmk_baroque_trim"))
    p.append(box((32, 1.2, 0.8), loc=(0, -0.2, 9.6), color="lmk_baroque_trim"))
    cols = []
    for x in (-15, -9, -3, 3, 9, 15):
        if x > 6:
            cols += column(0.6, 7.0 if x < 12 else 4.0, "lmk_baroque_trim", loc=(x, 0.0, 10.0), style="tuscan", broken=(7.0 if x < 12 else 4.0), seed=x)
        else:
            cols += column(0.6, 9.4, "lmk_baroque_trim", loc=(x, 0.0, 10.0), style="tuscan")
    p += cols
    p.append(box((20.0, 1.6, 1.2), loc=(-6.0, -0.4, 20.0), color="lmk_baroque_trim"))
    for i, x in enumerate((-12, -6, 0)):
        if i % 2 == 0:
            tri = panel([(-2.0, 0), (2.0, 0), (0, 1.3)], 0.8, "lmk_baroque_trim", y=0.0)
            move(tri, loc=(x, 0, 18.4))
            p.append(tri)
        else:
            p.append(box((4.0, 0.8, 0.5), loc=(x, 0.0, 18.6), color="lmk_baroque_trim"))
        p.append(box((3.6, 1.0, 0.3), loc=(x, -0.1, 10.9), color="lmk_baroque_trim"))
    for x in (-12, -6, 0, 6, 12):
        p += window(x, 11.0, 3.0, 7.0, "rect", 1.0, color="lmk_paint_white", glass="lmk_glass", mullions=1, broken=0.8, seed=x, r=0.1)
    p += balustrade(14.0, 2.2, "lmk_baroque_trim", loc=(-9.0, -0.4, 20.6), spacing=1.0, missing=((5, 7),), seed=3)
    for (x, rx, h, sd) in ((-10.5, 4.6, 4.0, 1), (-1, 5.0, 3.2, 2), (8.5, 5.4, 4.6, 3)):
        p.append(drift((x, -1.8, 0.0), rx, 1.9, h, color="snow", seed=sd, exp=2.6))
    p += rubble_heap(11.0, -2.2, 0.0, 3.6, 1.6, 2.6, color="lmk_baroque", seed=5, n=8)
    p += snow_on([o for o in p if o.get("ak_color") == "lmk_baroque_trim" and o.dimensions.z < 2.0] + [fw], thresh=0.6, thick=0.3, noise=0.2, seed=4)
    p += icicles((-16, -1.0, 19.4), (4, -1.0, 19.4), 16, length=(0.6, 2.0), seed=7)
    p += icicles((-16, -0.8, 9.2), (16, -0.8, 9.2), 20, length=(0.4, 1.4), seed=8)
    finish(p, "Reach_Snowbound_Palace_Ruin_Facade", W, Dp, H,
           "Front of the snowbound palace in the Reach: rusticated ground floor with arched windows, piano nobile with tall "
           "windows, pediments and engaged columns, a cornice and attic balustrade; the right third has collapsed into a "
           "rubble heap. Snow on every ledge, icicles, drifts burying the base to ~z=4. The cellar lies beneath it; set "
           "Palace_Cellar_Entrance in front.")


# =====================================================================================================
# THE SNOW QUEEN'S PALACE (The Snow Queen)
# =====================================================================================================
SQ = "The Snow Queen's ice palace under the Reach's great lake. Floor of the great hall z=2. "


def _crystal(r, h, loc, tip=0.35, color=ICE, tilt=(0, 0), segs=6):
    x, y, z = loc
    c = lathe([(r, 0), (r, h * (1 - tip)), (0.0, h)], color=color, segs=segs)
    move(c, rot=(tilt[0], tilt[1], random.Random(int(x * 13 + y * 7)).uniform(0, 60)), loc=(x, y, z))
    return c


def sq_great_hall_floor():
    W, Dp, H = 32, 32, 3
    p = [box((32, 32, 1.6), loc=(0, 0, 0.8), color=ICED)]
    p.append(box((30.4, 30.4, 0.4), loc=(0, 0, 1.8), color=ICE))
    pat = [torus(r, 0.05, loc=(0, 0, 2.0), color="frost", seg=48, seg2=3, scale=(1, 1, 0.3)) for r in (4.0, 9.0, 13.5)]
    for k in range(16):
        a = TAU * k / 16
        L = 13.5 if k % 2 == 0 else 9.0
        pat.append(nob(box((L - 4.0, 0.1, 0.04), loc=(math.cos(a) * (L + 4.0) / 2, math.sin(a) * (L + 4.0) / 2, 2.0), rot=(0, 0, math.degrees(a)), color="frost")))
    for k in range(8):
        a = TAU * k / 8 + TAU / 16
        star = slab([(0, 0.9), (0.25, 0.25), (0.9, 0), (0.25, -0.25), (0, -0.9), (-0.25, -0.25), (-0.9, 0), (-0.25, 0.25)], 0.04, color="frost",
                    loc=(math.cos(a) * 11.3, math.sin(a) * 11.3, 2.0))
        pat.append(nob(star))
    p.append(merge(pat, "frost_inlay"))
    rim = []
    for (L, x, y, rz) in ((32, 0, -15.6, 0), (32, 0, 15.6, 0), (31.2, -15.6, 0, 90), (31.2, 15.6, 0, 90)):
        b = box((L, 0.8, 0.9), loc=(0, 0, 2.45), color=ICE)
        move(b, rot=(0, 0, rz), loc=(x, y, 0))
        rim.append(b)
    p.append(merge(rim, "rim", nobevel=False))
    for (x, y) in ((-14.5, -14.5), (14.5, -14.5), (-14.5, 14.5), (14.5, 14.5)):
        p.append(_crystal(0.7, 2.6, (x, y, 2.0), color=ICE))
    cw = crack_web((0, 0), 10, 10, color="frost", rays=7, rings=2, seed=3, thick=0.04)
    xf(cw, rot=(90, 0, 0), loc=(-7.0, 6.0, 2.02))
    p += cw
    finish(p, "Reach_Snow_Queen_Palace_Great_Hall_Floor", W, Dp, 5,
           SQ + "Great-hall floor tile: polished, frictionless ice (top z=2.0) with an inlaid frost compass and stars, a low "
                "ice curb, a hairline crack. The ETERNITY puzzle's Ice_Letter pieces slide here: give it zero friction. Tile 2x2 "
                "(64 x 64) for the hall.")


def sq_hall_wall():
    W, Dp, H = 32, 8, 36
    p = []
    wl = wall(32, 30.0, 2.0, ICED, openings=[(x, 4.0, 5.0, 20.0, "pointed") for x in (-9, 0, 9)], y=1.5, z0=0.0)
    break_top(wl, -16, 16, [(-16, 30), (-12, 33.0), (-8, 30.5), (-4, 34.0), (0, 31.0), (4, 35.0), (8, 31.5), (12, 33.5), (16, 30)], y=1.5)
    p.append(wl)
    for x in (-9, 0, 9):
        p.append(rib(5.0, 20.0, "pointed", 0.6, ICE, y=0.3, z0=4.0))
        move(p[-1], loc=(x, 0, 0))
        shard = [box((4.4, 0.08, 6.0), loc=(x + 0.3, 1.5, 7.0 + k * 6.0), rot=(0, 3 * (k - 1), 0), color="frost") for k in range(2)]
        p.append(merge(shard, "panes"))
    rnd = random.Random(3)
    cr = []
    for x in (-15.0, -4.5, 4.5, 15.0):
        for k in range(4):
            r = rnd.uniform(0.5, 0.9)
            h = rnd.uniform(24, 33)
            cr.append(_crystal(r, h, (x + rnd.uniform(-0.8, 0.8), rnd.uniform(-1.5, -0.2), 0.0), tilt=(rnd.uniform(-3, 3), rnd.uniform(-3, 3))))
    p.append(merge(cr, "columns", nobevel=True))
    sp = []
    for k in range(11):
        x = -15 + k * 3.0
        sp.append(_crystal(rnd.uniform(0.3, 0.6), rnd.uniform(1.5, 3.5), (x, 1.5, 29.5 + abs(math.sin(k * 1.3)) * 2.0), tilt=(rnd.uniform(-12, 12), rnd.uniform(-12, 12))))
    p.append(merge(sp, "spikes"))
    p.append(box((32, 3.6, 1.2), loc=(0, 0.6, 0.6), color=ICE))
    p += icicles((-16, -0.4, 24.0), (16, -0.4, 24.0), 18, length=(0.5, 2.2), seed=4, color=ICE)
    finish(p, "Reach_Snow_Queen_Palace_Hall_Wall", W, Dp, H,
           SQ + "Wall bay of the great hall: translucent blue ice 2 thick with three 20-tall pointed openings glazed with frost "
                "sheets, clusters of hexagonal ice-crystal columns, a crown of crystal spikes and icicles. Inner face -Y. Base "
                "plinth top z=1.2; set on the hall edge (the floor tiles are 2 thick).")


def sq_throne():
    W, Dp, H = 16, 16, 18
    p = []
    for i, r in enumerate((7.6, 6.0, 4.6)):
        p.append(cyl(r, 1.0, loc=(0, 1.0, 0.5 + i * 1.0), color=ICE if i % 2 else ICED, segs=6, rot=(0, 0, 30)))
    p.append(box((3.6, 2.8, 2.0), loc=(0, 1.6, 4.0), color=ICE))
    p.append(box((3.8, 3.0, 0.3), loc=(0, 1.5, 5.15), color="frost"))
    rnd = random.Random(5)
    back = []
    for k in range(9):
        a = math.radians(-60 + 15 * k)
        h = 6.0 + 6.0 * math.cos(a) ** 3 + rnd.uniform(-0.6, 0.6)
        b = blade([(0, -0.5), (h * 0.85, -0.35), (h, 0.0), (h * 0.85, 0.35), (0, 0.5)], thickness=0.35, color=ICE, flat=0.4)
        move(b, rot=(0, -90, 0))
        move(b, rot=(0, math.degrees(a) * 0.6, 0), loc=(math.sin(a) * 1.2, 3.0, 5.0))
        back.append(b)
    p.append(merge(back, "throne_back"))
    for sx in (-1, 1):
        p.append(box((0.8, 2.6, 1.2), loc=(sx * 2.0, 1.4, 5.6), color=ICE))
    cl = []
    for k in range(7):
        a = TAU * (k + 0.5) / 7 + 0.3
        r = rnd.uniform(6.2, 7.2)
        cl.append(_crystal(rnd.uniform(0.4, 0.8), rnd.uniform(4, 9), (math.cos(a) * r, 1.0 + math.sin(a) * r * 0.9, 1.0),
                           tilt=(rnd.uniform(-10, 10), rnd.uniform(-10, 10))))
    p.append(merge(cl, "crystals"))
    p.append(box((4.0, 5.0, 0.15), loc=(0, -2.6, 3.0), color="frost"))
    finish(p, "Reach_Snow_Queen_Palace_Throne", W, Dp, H,
           SQ + "The Snow Queen's throne: three hexagonal ice tiers, an ice seat with a fanned backrest of crystal blades, "
                "frost carpet, a ring of crystals. Faces -Y. Put it at the end of the great hall on the floor tiles.")


def sq_spire():
    W, Dp, H = 22, 22, 40
    p = [cyl(7.0, 2.0, loc=(0, 0, 1.0), color=ICED, segs=6)]
    rnd = random.Random(9)
    main = _crystal(3.0, 39.0, (0, 0, 0.5), tip=0.25, color=ICE)
    win = []
    for z in (8.0, 16.0, 24.0):
        c = cutter_xz(arch_pts(1.6, 3.4, "pointed"), y=0, depth=2, loc=(0, 0, 0))
        radial([c], -90 + z * 7, 2.7)
        xf([c], loc=(0, 0, z))
        win.append(c)
    boolean(main, win)
    cr = []
    for k in range(9):
        a = TAU * k / 9 + rnd.uniform(-0.2, 0.2)
        r = rnd.uniform(4.0, 5.2)
        h = rnd.uniform(8, 22)
        tl = rnd.uniform(9, 15)
        cr.append(_crystal(rnd.uniform(1.1, 2.0), h, (math.cos(a) * r, math.sin(a) * r, 1.0), tilt=(math.sin(a) * tl, -math.cos(a) * tl),
                           color=ICE if k % 3 else ICED))
    p += [main, merge(cr, "spire_cluster")]
    p += icicles((-5, -5.5, 2.0), (5, -5.5, 2.0), 7, length=(0.4, 1.2), seed=3, color=ICE)
    p.append(drift((4.0, 3.0, 2.0), 2.2, 1.6, 0.8, color="snow", seed=4))
    finish(p, "Reach_Snow_Queen_Palace_Spire", W, Dp, H,
           SQ + "Crystal spire of the ice palace: a 39-tall hexagonal ice crystal wrapped by nine leaning lesser crystals on a "
                "hexagonal plinth, slit windows. Stand them along the hall walls / around the palace; they pierce up through "
                "the lake ice.")


# =====================================================================================================
# OLD MILL (Rumpelstiltskin)
# =====================================================================================================
def old_mill():
    W, Dp, H = 20, 16, 24
    p = [box((14.0, 10.0, 0.6), loc=(-2.0, 0, 0.3), color="lmk_granite")]
    gw = []
    for (L, x, y, rz, ops) in ((14.0, -2.0, -4.5, 0, [(-3.0, 0.0, 3.0, 6.5, "rect"), (3.5, 2.6, 2.0, 2.6, "rect")]),
                               (14.0, -2.0, 4.5, 0, [(0.0, 2.6, 2.0, 2.6, "rect")]),
                               (10.0, -8.5, 0.0, 90, [(1.5, 2.6, 2.0, 2.6, "rect")]), (10.0, 4.5, 0.0, 90, [(0.0, 3.0, 1.6, 1.6, "round")])):
        w_ = wall(L, 8.0, 1.0, "lmk_granite", openings=ops, z0=0.6)
        move(w_, rot=(0, 0, rz), loc=(x, y, 0))
        gw.append(w_)
    p += gw
    p.append(box((14.4, 10.4, 0.6), loc=(-2.0, 0, 8.9), color="lmk_wood_dk"))
    up = []
    for (L, x, y, rz) in ((14.0, -2.0, -4.7, 0), (14.0, -2.0, 4.7, 0), (9.4, -8.7, 0, 90), (9.4, 4.7, 0, 90)):
        pl = box((L, 0.5, 5.2), loc=(0, 0, 11.8), color="lmk_plaster")
        frame = [box((0.4, 0.6, 5.2), loc=(-L / 2 + 0.2 + i * (L - 0.4) / 4, 0, 11.8), color="lmk_wood_dk") for i in range(5)]
        frame += [box(((L - 0.4) / 4 * 1.25, 0.6, 0.35), loc=(-L / 2 + (i + 0.5) * (L - 0.4) / 4, 0, 11.8), rot=(0, 50 if i % 2 else -50, 0), color="lmk_wood_dk") for i in range(4)]
        frame.append(box((L, 0.6, 0.4), loc=(0, 0, 14.2), color="lmk_wood_dk"))
        xf([pl] + frame, rot=(0, 0, rz), loc=(x, y, 0))
        up.append(pl)
        p.append(merge(frame, "timber", nobevel=False))
    p += up
    boolean(up[0], [box((2.0, 2, 1.8), loc=(1.0, -4.7, 11.8))])
    for (x, y, z) in ((1.0, -4.95, 11.8),):
        p.append(box((2.2, 0.15, 2.0), loc=(x, y, z), color="lmk_wood_grey"))
    roof = gable_roof(16.0, 10.4, 14.4, 48, "lmk_wood_grey", overhang=1.0, T=0.4, course=0.8, x=-2.0, ridge_cap="lmk_wood_dk")
    p += roof
    for y in (-4.7, 4.7):
        tri = panel([(-5.2, 0), (5.2, 0), (0, 5.6)], 0.5, "lmk_wood_lowao", y=0)
        move(tri, rot=(0, 0, 90), loc=(-8.7 if y < 0 else 4.7, 0, 14.4))
        p.append(tri)
    p.append(box((1.6, 1.6, 6.0), loc=(-7.0, 2.6, 19.8), color="lmk_granite"))
    p += snow_on(roof[:2], thresh=0.5, thick=0.45, noise=0.25, seed=3)
    # waterwheel (frozen)
    wh = [torus(5.2, 0.22, loc=(0, 0, -0.6), color="lmk_wood_dk", seg=28, seg2=5), torus(5.2, 0.22, loc=(0, 0, 0.6), color="lmk_wood_dk", seg=28, seg2=5),
          cyl(0.6, 2.0, color="lmk_wood_dk", segs=10)]
    for k in range(16):
        a = TAU * k / 16
        wh.append(box((1.6, 0.18, 1.5), loc=(math.cos(a) * 4.7, math.sin(a) * 4.7, 0), rot=(0, 0, math.degrees(a)), color="lmk_wood"))
        if k % 2 == 0:
            wh.append(box((4.6, 0.25, 0.25), loc=(math.cos(a) * 2.6, math.sin(a) * 2.6, 0.6), rot=(0, 0, math.degrees(a)), color="lmk_wood_dk"))
    whm = merge(wh, "wheel", nobevel=True)
    move(whm, rot=(0, 90, 0), loc=(7.0, 0.0, 5.8))
    p.append(whm)
    p.append(box((2.4, 0.8, 0.8), loc=(5.6, 0, 5.8), color="lmk_iron"))
    fl = [box((1.8, 9.0, 0.3), loc=(7.0, 3.0, 11.8), color="lmk_wood_grey")]
    fl += [box((0.25, 9.0, 1.0), loc=(7.0 + sx * 0.9, 3.0, 12.3), color="lmk_wood_grey") for sx in (-1, 1)]
    fl += [box((0.4, 0.4, 11.6), loc=(7.0 + sx * 0.8, 7.0, 5.8), color="lmk_wood_dk") for sx in (-1, 1)]
    p.append(merge(fl, "flume", nobevel=False))
    p.append(box((1.4, 8.6, 0.25), loc=(7.0, 3.2, 12.0), color="lmk_ice"))
    p += icicles((6.3, -1.0, 11.6), (7.7, 7.0, 11.6), 9, length=(0.6, 2.4), seed=4)
    icw = []
    for k in range(10):
        a = TAU * k / 10
        icw.append(cone(0.12, 1.2, loc=(7.0 + random.Random(k).uniform(-0.6, 0.6), math.cos(a) * 5.2, 5.8 + math.sin(a) * 5.2 - 0.6), rot=(180, 0, 0), color=ICE, segs=5))
    p.append(merge(icw, "wheel_ice"))
    p += [drift((-2.0, 0.0, 0.6), 3.4, 2.6, 2.2, color="lmk_thatch", seed=6), drift((-6.0, 2.4, 0.6), 1.6, 1.4, 1.2, color="lmk_thatch", seed=7)]
    p.append(cyl(1.6, 0.6, loc=(2.0, 2.4, 1.0), color="lmk_granite", segs=16))
    p.append(cyl(1.6, 0.6, loc=(2.0, 2.4, 1.65), color="lmk_granite", segs=16))
    lad = [box((0.15, 0.15, 8.4), loc=(-7.4 + dx, -2.5, 4.8), rot=(12, 0, 0), color="lmk_wood") for dx in (0, 1.2)]
    lad += [box((1.3, 0.12, 0.12), loc=(-6.8, -2.5 + (i - 4) * 0.2, 1.2 + i * 0.95), color="lmk_wood") for i in range(8)]
    p.append(merge(lad, "ladder"))
    for (x, y, rx, ry, h, sd) in ((-8.0, -6.2, 2.0, 1.4, 1.8, 1), (2.0, 6.4, 3.0, 1.4, 2.2, 2), (-9.2, 4.0, 0.8, 3.0, 2.4, 3), (8.6, -6.0, 1.2, 1.8, 1.2, 4)):
        p.append(drift((x, y, 0.0), rx, ry, h, color="snow", seed=sd))
    finish(p, "Reach_Old_Mill", W, Dp, H,
           "Old watermill in the Reach (Guess My Name): stone ground floor (14 x 10, floor z=0.6) with an open door at -Y, "
           "half-timbered upper storey, steep snow-loaded shingle roof, chimney; a frozen 10.4-wide waterwheel and iced flume "
           "on the +X side. Inside: millstones, a loft floor at z=9.2 with ladder, a room half full of straw. Put "
           "Missions/Fable/Rumpelstiltskin/Spinning_Wheel inside near (-5, -1, 0.6).", enterable=True)


K.run_batch([
    ("palace_cellar", palace_cellar),
    ("palace_cellar_entrance", palace_cellar_entrance),
    ("palace_ruin_facade", palace_ruin_facade),
    ("sq_great_hall_floor", sq_great_hall_floor),
    ("sq_hall_wall", sq_hall_wall),
    ("sq_throne", sq_throne),
    ("sq_spire", sq_spire),
    ("old_mill", old_mill),
])
