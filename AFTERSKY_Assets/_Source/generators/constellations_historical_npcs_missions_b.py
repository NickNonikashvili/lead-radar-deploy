"""AFTERSKY - Historical mission props, part B (Nzinga .. Tomoe Gozen).  Category: Missions/Historical/<Name>
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/constellations_historical_npcs_missions_b.py"""
import sys, os, math, random
import bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from constellations_historical_npcs_lib import *          # noqa
from constellations_historical_npcs_lib import _grid_mesh, _head_deform
from mathutils import Vector, Matrix

D("chn_straw", "fabric", "a8945e", weave=0.2, coarse=1.0)
D("chn_robe_red", "fabric", "6b2b26", weave=0.06)
D("chn_robe_gold", "fabric", "8a7340", weave=0.06)
D("chn_scrap_paint", "painted", "5a6e5a", rust=0.7)
D("chn_scrap_paint2", "painted", "8a5a2a", rust=0.7)
D("chn_oni_red", "painted", "8a2a22", rust=0.15)
D("chn_lacquer", "painted", "2a2420", rust=0.05)
D("chn_wood_bleached", "wood", "b8ad98", weathered=1.0)


def cat(m):
    return "Missions/Historical/" + m


def turned_leg(h, r=0.16, color="wood_dark", loc=(0, 0, 0)):
    return lathe([(0.0, 0.0), (r * 0.7, 0.0), (r * 0.8, h * 0.08), (r * 0.55, h * 0.2), (r * 1.0, h * 0.35),
                  (r * 0.55, h * 0.5), (r * 0.6, h * 0.8), (r * 0.9, h * 0.9), (r * 0.9, h), (0.0, h)], loc=loc,
                 color=color, segs=12)


def plate_set(c):
    return [lathe([(0.0, 0.0), (0.45, 0.02), (0.55, 0.08), (0.5, 0.1), (0.0, 0.05)], loc=c, color="chn_porcelain",
                  segs=18),
            lathe([(0.0, 0.0), (0.12, 0.0), (0.05, 0.05), (0.04, 0.35), (0.16, 0.45), (0.17, 0.7), (0.15, 0.7),
                   (0.0, 0.5)], loc=c + Vector((0.55, -0.2, 0)), color="brass", segs=12)]


# ================================================================================================
# NZINGA - The Chair
# ================================================================================================
def long_meeting_table():
    rnd = random.Random(2)
    L, W, H = 18.0, 3.8, 3.0
    P = [box((W, L, 0.22), loc=(0, 0, H), color="wood_dark", bevel=0.06),
         box((W - 0.4, L - 0.4, 0.3), loc=(0, 0, H - 0.25), color="wood_dark", bevel=0.03)]
    for sx in (-1, 1):
        for y in (-8.2, -2.8, 2.8, 8.2):
            P.append(turned_leg(H - 0.3, 0.18, loc=(sx * (W / 2 - 0.35), y, 0)))
    run = box((1.6, L - 1.0, 0.03), loc=(0, 0, H + 0.13), color="cloth_white")
    P.append(run)
    for k in range(10):
        y = -7.5 + k * (15.0 / 9)
        for sx in (-1, 1):
            P += plate_set(Vector((sx * 1.2, y, H + 0.12)))
    for y in (-4.0, 4.0):
        c = Vector((0, y, H + 0.12))
        P.append(lathe([(0.0, 0.0), (0.35, 0.0), (0.3, 0.1), (0.08, 0.2), (0.07, 1.1), (0.12, 1.2), (0.0, 1.25)],
                       loc=c, color="brass", segs=14))
        for a in (0, 120, 240):
            ar = math.radians(a)
            tip = c + Vector((math.cos(ar) * 0.6, math.sin(ar) * 0.6, 1.4))
            P.append(tube([c + Vector((0, 0, 1.05)), c + Vector((math.cos(ar) * 0.5, math.sin(ar) * 0.5, 1.1)), tip],
                          0.04, color="brass", smooth=3, segs=6))
            P.append(cyl(0.07, 0.5, loc=tip + Vector((0, 0, 0.27)), color="wax", segs=8))
        P.append(cyl(0.07, 0.6, loc=c + Vector((0, 0, 1.55)), color="wax", segs=8))
    for k in range(6):
        P.append(sphere(rnd.uniform(0.5, 1.0), loc=(rnd.uniform(-1.6, 1.6), rnd.uniform(-8, 8), H + 0.12),
                        color="mud", segs=10, rings=4, scale=(1, 1.4, 0.03)))
    K.export_asset(P, "Long_Meeting_Table", cat("Nzinga"), origin="bottom",
                   notes="The flooded mansion's long table set for a meeting (18 studs): porcelain, brass goblets and "
                         "candelabra on a stained runner. Only one chair (Mansion_Chair) at the head.",
                   roblox="Anchored. Place one Mansion_Chair at the head; the second one is dragged in from another room.")


def mansion_chair():
    P = [box((2.0, 2.0, 0.22), loc=(0, 0, 1.9), color="wood_dark", bevel=0.05),
         box((1.8, 1.8, 0.2), loc=(0, -0.02, 2.08), color="chn_robe_red", bevel=0.08)]
    for sx in (-1, 1):
        P.append(turned_leg(1.8, 0.13, loc=(sx * 0.82, -0.82, 0)))
        P.append(lathe([(0.0, 0.0), (0.12, 0.0), (0.12, 2.9), (0.16, 3.0), (0.14, 3.2), (0.07, 3.35), (0.0, 3.4)],
                       loc=(sx * 0.82, 0.85, 0.0), color="wood_dark", segs=12))
    for y in (-0.82, 0.85):
        P.append(tube([(-0.82, y, 0.5), (0.82, y, 0.5)], 0.06, color="wood_dark", segs=8))
    back = slab([(-0.75, 0.0), (0.75, 0.0), (0.72, 1.2), (0.45, 1.5), (0.0, 1.62), (-0.45, 1.5), (-0.72, 1.2)], 0.12,
                color="wood_dark")
    move(back, rot=(90, 0, 0), loc=(0, 0.88, 2.3))
    P.append(back)
    pad = slab([(-0.55, 0.15), (0.55, 0.15), (0.52, 1.1), (0.0, 1.35), (-0.52, 1.1)], 0.1, color="chn_robe_red")
    move(pad, rot=(90, 0, 0), loc=(0, 0.8, 2.3))
    P.append(pad)
    K.export_asset(P, "Mansion_Chair", cat("Nzinga"), origin="bottom",
                   notes="High-backed dining chair (~5.7 studs) used both as the head chair and as the second chair "
                         "dragged in and placed facing it at the same height.",
                   roblox="Unanchored physics object with a Seat part on the cushion (the trigger checks facing and "
                          "height).")


def faceless_governor():
    B = Body(H=6.2, sex="m", build=1.1, arm_out=12)
    s = B.s
    skin = "chn_paper_ash"
    hp = forgotten(B, skin, hair="short", hair_col="chn_paper_grey")
    c = B.head_c + Vector((0, 0, 0.24 * s))
    tri = lathe([(0.0, 0.0), (0.58 * s, 0.0), (0.6 * s, 0.05 * s), (0.3 * s, 0.1 * s), (0.27 * s, 0.32 * s),
                 (0.0, 0.36 * s)], loc=c, color="cloth_black", segs=3)
    move(tri, loc=-c); move(tri, rot=(0, 0, 90)); move(tri, loc=c)
    hp.append(tri)
    hp.append(torus(0.5 * s, 0.03 * s, loc=c + Vector((0, 0, 0.04 * s)), color="chn_gold_leaf", seg=3, seg2=4,
                    rot=(0, 0, 90)))
    P = list(hp)
    P += torso(B, "cloth_white", fit=1.05, collar=True)
    P += torso(B, "cloth_blue", fit=1.14, collar=False, z0=B.waist_z - 0.2 * s)
    P += sleeves(B, "cloth_blue", "long", fit=1.12, cuff="chn_gold_leaf")
    P.append(skirt(B, "cloth_blue", z_top=B.waist_z, z_bot=1.6 * s, top_r=0.55 * s, flare=1.35, front_open=24))
    for sx in (-1, 1):
        ep = cyl(0.2 * s, 0.06 * s, loc=B.L["Left" if sx > 0 else "Right"]["shoulder"] + Vector((sx * 0.05 * s, 0, 0.17 * s)),
                 color="chn_gold_leaf", segs=14)
        P.append(ep)
        for k in range(6):
            a = 2 * math.pi * k / 6
            P.append(tube([ep.location + Vector((sx * 0.05 * s + math.cos(a) * 0.17 * s, math.sin(a) * 0.17 * s,
                                                 4.55 * s)),
                           Vector((sx * (B.sw + 0.05 * s) + math.cos(a) * 0.19 * s, math.sin(a) * 0.19 * s, 4.38 * s))],
                          0.015 * s, color="chn_gold_leaf", segs=4))
    P.append(tube([(0.4 * s, -0.33 * s, 4.45 * s), (0.0, -0.4 * s, 3.8 * s), (-0.45 * s, -0.33 * s, 3.2 * s)],
                  0.08 * s, color="chn_robe_red", smooth=2, segs=8, flat=0.3))
    P.append(sphere(0.1 * s, loc=(0, -0.3 * s, 4.55 * s), color="cloth_white", segs=10, rings=6, scale=(1.3, 0.6, 1)))
    P += buttons([(0.3 * s * sx, -0.36 * s, z * s) for sx in (-1, 1) for z in (3.6, 3.9, 4.2)], "chn_gold_leaf",
                 r=0.035 * s)
    P += trousers(B, "cloth_white", fit=0.95, tuck=True)
    P += belt(B, "leather_dark", "chn_gold_leaf", r=0.6 * s)
    P.append(tube([(0.6 * s, 0.0, 3.2 * s), (0.75 * s, 0.25 * s, 2.0 * s)], 0.05 * s, color="steel", segs=8))
    P.append(cyl(0.1 * s, 0.06 * s, loc=(0.6 * s, 0.0, 3.25 * s), rot=(15, 10, 0), color="chn_gold_leaf", segs=12))
    lh = hand(B, "Left", skin, grip=0.3, glove="cloth_white")
    rh = hand(B, "Right", skin, grip=0.3, glove="cloth_white")
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.8 * s)
    export_human(B, P, "Faceless_Governor", cat("Nzinga"), head_parts=hp, rhand=rh, lhand=lh,
                 notes="The faceless governor who takes the head chair and makes demands: Forgotten official in a "
                       "faded blue coat with gold epaulettes, tricorne hat, sash and sword.")


# ================================================================================================
# ALEXANDER - The Knot
# ================================================================================================
def _disc_wheel(R=1.9, w=0.4, color="wood"):
    P = [cyl(R, w, rot=(0, 90, 0), color=color, segs=28), torus(R, 0.06, rot=(0, 90, 0), color="iron", seg=32,
                                                               seg2=5, scale=(1, 1, w / 0.12))]
    for z in (-0.6, 0.0, 0.6):
        P.append(box((w + 0.04, 2 * R * 0.95, 0.06), loc=(0, 0, z * R), color="wood_dark"))
    P.append(cyl(0.35, w + 0.4, rot=(0, 90, 0), color="wood_dark", segs=12))
    return P


def ox_cart():
    P = [box((3.4, 6.0, 0.22), loc=(0, 0.5, 2.3), color="wood", bevel=0.04)]
    for sx in (-1, 1):
        P.append(box((0.15, 6.0, 0.9), loc=(sx * 1.65, 0.5, 2.85), color="wood"))
        for y in (-2.2, -0.6, 1.0, 2.6):
            P.append(tube([(sx * 1.68, y, 2.3), (sx * 1.68, y, 3.5)], 0.07, color="wood_dark", segs=6))
        w = _disc_wheel()
        place(w, loc=(sx * 2.1, 0.8, 1.9))
        P += w
    P.append(box((3.4, 0.15, 0.9), loc=(0, 3.45, 2.85), color="wood"))
    P.append(tube([(-2.5, 0.8, 1.9), (2.5, 0.8, 1.9)], 0.15, color="wood_dark", segs=10))
    P.append(tube([(0, -2.4, 2.25), (0, -5.5, 2.4), (0, -8.0, 2.6)], 0.15, color="wood_dark", smooth=3, segs=10))
    P.append(tube([(-1.8, -8.0, 2.3), (-0.8, -8.0, 2.9), (0.8, -8.0, 2.9), (1.8, -8.0, 2.3)], 0.12, color="wood",
                  smooth=3, segs=8))
    P.append(box((0.3, 0.3, 1.0), loc=(0, -8.0, 2.0), color="wood_dark"))
    rnd = random.Random(3)
    for k in range(4):
        P.append(box((rnd.uniform(0.6, 1.0), rnd.uniform(0.6, 1.0), rnd.uniform(0.5, 0.8)),
                     loc=(rnd.uniform(-1, 1), rnd.uniform(-1.5, 2.5), 2.75), rot=(0, 0, rnd.uniform(0, 90)),
                     color="burlap", bevel=0.1))
    K.export_asset(P, "Ox_Cart", cat("Alexander"), origin="bottom",
                   notes="The old ox-cart tied to the mall-atrium pillar (~12 studs with pole). Stand on it to cut the "
                         "knot; it then becomes a war chariot.",
                   roblox="Anchored until the knot is cut; then swap to a driveable chariot (VehicleSeat + hinges).")


def gordian_cable_knot():
    rnd = random.Random(7)
    P = [cyl(1.3, 16.0, loc=(0, 0, 8.0), color="concrete", segs=24),
         box((3.2, 3.2, 0.6), loc=(0, 0, 0.3), color="concrete_dark", bevel=0.08),
         box((3.2, 3.2, 0.6), loc=(0, 0, 15.7), color="concrete_dark", bevel=0.08)]
    cols = ["rubber", "plastic_black", "rubber", "hivis_orange", "plastic_grey"]
    for k in range(22):
        c = Vector((rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.uniform(2.4, 5.0)))
        P.append(torus(rnd.uniform(1.45, 2.1), rnd.uniform(0.09, 0.16), loc=c,
                       rot=(rnd.uniform(-55, 55), rnd.uniform(-55, 55), rnd.uniform(0, 180)), color=rnd.choice(cols),
                       seg=26, seg2=6, scale=(1.0, rnd.uniform(0.75, 1.0), 1.0)))
    for k in range(6):
        a = rnd.uniform(-0.6, 0.6)
        start = Vector((math.sin(a) * 1.8, -math.cos(a) * 1.8, rnd.uniform(2.8, 4.4)))
        end = Vector((rnd.uniform(-1.2, 1.2), -6.0 - rnd.uniform(0, 1.0), 2.8 + rnd.uniform(-0.3, 0.3)))
        P.append(tube([start, (start + end) / 2 + Vector((0, 0, -1.6)), end], rnd.uniform(0.09, 0.14),
                      color=rnd.choice(cols), smooth=4, segs=8))
    K.export_asset(P, "Gordian_Cable_Knot", cat("Alexander"), origin="bottom",
                   notes="The huge knot of cables tying the ox-cart to the atrium pillar (pillar 16 studs). Cable ends "
                         "lead ~6 studs toward the cart's front. Untying loops forever; one heavy sword cut ends it.",
                   roblox="Anchored. On the cut, hide the knot loops/cables and play the fall.")


def scythed_chariot():
    P = [box((3.2, 2.8, 0.25), loc=(0, 0, 2.3), color="wood_dark", bevel=0.04)]
    for sx in (-1, 1):
        P.append(box((0.12, 2.8, 1.5), loc=(sx * 1.55, 0, 3.1), color="chn_gold_leaf", bevel=0.03))
        w = spoked_wheel(R=1.9, width=0.32, spokes=8, wood="wood_dark", tyre="iron", hub="chn_gold_leaf")
        place(w, loc=(sx * 2.0, 0.2, 1.9))
        P += w
        sc = blade([(0.0, -0.12), (1.6, -0.3), (3.0, 0.0), (1.6, 0.12), (0.0, 0.12)], thickness=0.07, color="steel",
                   spine=0.1, flat=0.4)
        move(sc, rot=(0, 0, -8 if sx > 0 else 188), loc=(sx * 2.4, 0.2, 1.9))
        P.append(sc)
    P.append(box((3.2, 0.12, 1.7), loc=(0, -1.4, 3.15), color="chn_gold_leaf", bevel=0.03))
    P.append(tube([(-2.4, 0.2, 1.9), (2.4, 0.2, 1.9)], 0.14, color="wood_dark", segs=10))
    P.append(tube([(0, -1.4, 2.3), (0, -4.5, 2.6), (0, -7.5, 3.1)], 0.14, color="wood_dark", smooth=3, segs=10))
    for k in range(3):
        sp = blade([(0.0, -0.08), (1.2, -0.15), (1.8, 0.0), (1.2, 0.08), (0.0, 0.08)], thickness=0.06, color="steel",
                   flat=0.4)
        move(sp, rot=(0, 0, -90), loc=(0, -7.5, 3.1))
        move(sp, loc=(0, 0, 0))
        if k:
            move(sp, loc=-Vector((0, -7.5, 3.1))); move(sp, rot=(0, 0, 35 * (1 if k == 1 else -1)))
            move(sp, loc=(0, -7.5, 3.1))
        P.append(sp)
    P.append(tube([(-2.0, -7.0, 2.7), (0, -7.0, 3.3), (2.0, -7.0, 2.7)], 0.12, color="wood", smooth=3, segs=8))
    for z in (2.7, 3.3, 3.75):
        P.append(box((3.26, 0.14, 0.08), loc=(0, -1.45, z), color="chn_bronze_old"))
    K.export_asset(P, "Scythed_Chariot", cat("Alexander"), origin="bottom",
                   notes="The Forgotten emperor's scythed chariot (~13 studs incl. pole): gilded car, scythe blades on "
                         "the hubs and pole.",
                   roblox="Vehicle body for the fleeing emperor; hinge the wheels, scythes are hit volumes.")


def forgotten_emperor():
    B = Body(H=7.0, sex="m", build=1.0, arm_out=13)
    s = B.s
    skin = "chn_paper_ash"
    hp = forgotten(B, skin, beard="long", hair="short", hair_col="chn_paper_dark")
    c = B.head_c + Vector((0, 0, 0.18 * s))
    hp.append(loft([(c.z, B.head_r.x * 1.1, B.head_r.y * 1.05), (c.z + 0.75 * s, B.head_r.x * 1.18, B.head_r.y * 1.12),
                    (c.z + 0.78 * s, B.head_r.x * 1.1, B.head_r.y * 1.05), (c.z + 0.79 * s, 0.0, 0.0)],
                   "cloth_purple", segs=22))
    for z in (0.1, 0.62):
        hp.append(torus(B.head_r.x * 1.17, 0.03 * s, loc=c + Vector((0, 0, z * s)), color="chn_gold_leaf", seg=24,
                        seg2=4, scale=(1.0, B.head_r.y / B.head_r.x, 1.0)))
    P = list(hp)
    P += torso(B, "chn_robe_gold", fit=1.1, collar=False)
    P += sleeves(B, "chn_robe_gold", "long", fit=1.45, cuff="cloth_purple")
    P.append(skirt(B, "cloth_purple", z_top=B.waist_z, z_bot=0.06 * s, top_r=0.56 * s, flare=1.5, ry=0.72,
                   ragged=0.15 * s, seed=4))
    P.append(loft([(4.25 * s, 0.62 * s, 0.36 * s), (4.62 * s, 0.4 * s, 0.25 * s), (4.72 * s, 0.24 * s, 0.17 * s)],
                  "chn_gold_leaf", segs=24))
    P += belt(B, "chn_gold_leaf", "chn_gold_leaf", r=0.58 * s)
    P += cape(B, "cloth_purple", length=4.8, width=1.6, ragged=0.3, seed=1)
    lh = hand(B, "Left", skin, grip=0.3)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    g = grip_point(B, "Right")
    sc = [cyl(0.045 * s, 3.4 * s, loc=g + Vector((0, 0, 0.9 * s)), color="chn_gold_leaf", segs=10),
          sphere(0.14 * s, loc=g + Vector((0, 0, 2.65 * s)), color="chn_gold_leaf", segs=12, rings=8)]
    P += sc
    for side in ("Left", "Right"):
        P += shoe(B, side, "chn_gold_leaf")
    export_human(B, P, "Forgotten_Emperor", cat("Alexander"), head_parts=hp, rhand=rh + sc, lhand=lh,
                 notes="Final trial: the Forgotten emperor (~7.8 studs with crown) who flees in the scythed chariot. "
                       "Tall purple crown, gold robes, square paper beard, sceptre.")


# ================================================================================================
# CLEOPATRA - The Carpet
# ================================================================================================
def rolled_carpet():
    L, R = 6.4, 0.62
    P = [cyl(R, L, rot=(0, 90, 0), color="chn_carpet", segs=24)]
    for x in (-2.6, -1.4, 0.0, 1.4, 2.6):
        P.append(cyl(R + 0.01, 0.3, loc=(x, 0, 0), rot=(0, 90, 0), color="chn_carpet2", segs=24))
    for sx in (-1, 1):
        pts = [(sx * (L / 2 + 0.01), math.cos(t) * (0.05 + 0.55 * t / 25), math.sin(t) * (0.05 + 0.55 * t / 25))
               for t in [k * 0.5 for k in range(51)]]
        P.append(tube(pts, 0.035, color="chn_carpet2", segs=5))
        for k in range(16):
            a = 2 * math.pi * k / 16
            P.append(tube([(sx * L / 2, math.cos(a) * R * 0.9, math.sin(a) * R * 0.9),
                           (sx * (L / 2 + 0.3), math.cos(a) * R * 0.95, math.sin(a) * R * 0.95 - 0.1)], 0.025,
                          color="cloth_white", segs=4))
    P.append(box((0.5, 1.2, 0.04), loc=(1.0, -0.4, -R + 0.05), rot=(0, 0, 10), color="chn_carpet"))
    xf(P, Matrix.Translation((0, 0, R)))
    K.export_asset(P, "Rolled_Carpet", cat("Cleopatra"), origin="bottom",
                   notes="Trigger: the rolled carpet on the throne-room steps (~7 studs). Heavy; carried across the "
                         "drowned city to the customs house, dropped on any hit.",
                   roblox="Carryable tool/model (weld to both hands, slows the carrier). Unroll animation releases "
                          "the Queens_Echo.")


def royal_barge():
    L, Bm, Dp = 32.0, 7.0, 2.2
    P = [hull(L, Bm, Dp, color="chn_gold_leaf", stations=24, sec=12, sheer=1.6, transom=0.2, thick=0.18,
              bow_curve=0.7, flat_floor=0.6)]
    P.append(box((Bm * 0.78, L * 0.72, 0.15), loc=(0, 0, -0.6), color="wood"))
    for sy in (-1, 1):
        P.append(tube([(0, sy * (L / 2 - 1.2), 1.0), (0, sy * (L / 2 + 0.4), 2.6), (0, sy * (L / 2 + 0.6), 5.0),
                       (0, sy * (L / 2 - 0.3), 6.4), (0, sy * (L / 2 - 0.9), 6.0)], [0.5, 0.45, 0.4, 0.35, 0.2],
                      color="chn_gold_leaf", smooth=4, segs=12))
        for k in range(5):
            a = math.radians(-50 + 25 * k)
            P.append(cone(0.25, 1.4, loc=(math.sin(a) * 0.6, sy * (L / 2 - 0.7), 6.6 + math.cos(a) * 0.3),
                          rot=(sy * -20, math.degrees(a), 0), color="chn_gold_leaf", segs=6))
    for x in (-2.0, 2.0):
        for y in (-3.5, 3.5):
            P.append(lathe([(0.0, 0.0), (0.18, 0.0), (0.14, 0.3), (0.14, 4.6), (0.3, 4.8), (0.0, 4.9)],
                           loc=(x, y, -0.55), color="chn_gold_leaf", segs=10))
    roof = sheet(5.0, 8.0, nx=8, ny=10, thickness=0.06, color="cloth_purple",
                 shape=lambda u, v: (0.0, 0.0, 0.0))
    move(roof, rot=(90, 0, 0), loc=(0, -4.0, 4.4))
    for v in roof.data.vertices:
        v.co.z += 0.5 * math.sin(math.pi * (v.co.x + 2.5) / 5.0)
    P.append(roof)
    for sx in (-1, 1):
        cur = sheet(8.0, 3.2, nx=10, ny=4, thickness=0.04, color="cloth_white",
                    shape=lambda u, v: (0.0, 0.12 * math.sin(u * 20), 0.0))
        move(cur, rot=(0, 0, 90), loc=(sx * 2.1, 0, 4.3))
        P.append(cur)
        for k in range(8):
            y = -10 + k * 2.6
            w = hull_width(L, Bm, y, 0.2, 0.7)
            P.append(tube([(sx * (w - 0.5), y, 0.8), (sx * (w + 4.0), y + 0.6, -2.8)], 0.08, color="chn_gold_leaf",
                          segs=6))
    P.append(tube([(1.8, -L / 2 + 2.0, 2.0), (2.5, -L / 2 - 1.0, -2.4)], 0.12, color="wood_dark", segs=8))
    P.append(box((0.1, 1.2, 2.4), loc=(2.6, -L / 2 - 1.2, -2.8), rot=(0, 0, 20), color="wood_dark"))
    K.export_asset(P, "Royal_Barge", cat("Cleopatra"), origin="bottom",
                   notes="The queen's golden barge for the naval battle (~33 studs): papyrus-curl prow and stern, "
                         "purple canopy pavilion, gilded oars and steering oar.",
                   roblox="Boat model (VehicleSeat at the steering oar). Large: consider splitting collision.")


def giant_asp():
    pts = []
    for k in range(34):
        t = k / 33
        a = t * 2.4 * 2 * math.pi
        r = 9.0 - 6.0 * t
        pts.append(Vector((math.cos(a) * r, math.sin(a) * r, 1.4)))
    neck0 = pts[-1]
    rise = [neck0 + Vector((-0.8, -1.0, 2.5)), neck0 + Vector((-0.6, -2.5, 6.5)), neck0 + Vector((0.0, -3.2, 10.0)),
            neck0 + Vector((0.0, -3.4, 12.6))]
    path = pts + rise
    rad = [0.3 + 1.1 * min(1.0, i / 6) for i in range(len(pts))] + [1.4, 1.35, 1.2, 1.0]
    body = tube(path, rad, color="chitin", smooth=3, segs=14)
    P = [body]
    head = neck0 + Vector((0.0, -3.4, 12.6))
    hood = sphere(1.0, loc=head + Vector((0, 0.6, -1.6)), color="chitin", segs=20, rings=12, scale=(2.6, 0.35, 2.6))
    hp = [hood]
    hp.append(sphere(1.0, loc=head + Vector((0, -0.6, 0.3)), color="chitin", segs=16, rings=10, scale=(0.9, 1.4, 0.65)))
    for sx in (-1, 1):
        hp.append(sphere(0.2, loc=head + Vector((sx * 0.55, -1.2, 0.55)), color="glow_amber", segs=10, rings=6))
        hp.append(cone(0.12, 0.6, loc=head + Vector((sx * 0.3, -1.6, -0.15)), rot=(180, 0, 0), color="tooth", segs=6))
    hp.append(sphere(0.9, loc=head + Vector((0, 0.32, -1.6)), color="chn_bronze_old", segs=14, rings=8,
                     scale=(1.8, 0.2, 1.8)))
    P += hp
    for k in range(0, len(path) - 4, 3):
        p = Vector(path[k])
        P.append(sphere(rad[k] * 0.55, loc=p + Vector((0, 0, rad[k] * 0.65)), color="chn_bronze_old", segs=10, rings=5,
                        scale=(1.0, 1.0, 0.3)))
    rig = []
    idx = [0, 6, 12, 18, 24, 30, 33]
    prev = None
    for n, (a, b) in enumerate(zip(idx[:-1], idx[1:])):
        nm = f"Spine{n + 1}"
        rig.append(make_bone(nm, tuple(path[a]), tuple(path[b]), parent=prev))
        prev = nm
    rig.append(make_bone("Neck1", tuple(path[33]), tuple(rise[1]), parent=prev))
    rig.append(make_bone("Neck2", tuple(rise[1]), tuple(rise[3]), parent="Neck1"))
    rig.append(make_bone("Head", tuple(rise[3]), tuple(head + Vector((0, -1.6, 0))), parent="Neck2", parts=hp))
    K.export_asset(P, "Giant_Asp", cat("Cleopatra"), origin="bottom", rig=rig, view=(1.0, -1.3, 0.6),
                   notes="Final trial: the giant asp coiling through the palace (~60 studs of body, rears 14 studs). "
                         "Bronze-scaled, amber eyes, hood spread.",
                   roblox="Rigged boss (Spine1-6, Neck1-2, Head). _Glow = eyes. Poison drain is a script effect.")


def queens_echo():
    B = Body(H=5.6, sex="f", build=0.9, arm_out=11)
    s = B.s
    skin = "chn_skin_brown"
    hp = head(B, skin, hair="bob", hair_col="chn_hair_black", eye_col="chn_iris")
    c = B.head_c + Vector((0, 0, 0.2 * s))
    hp.append(torus(B.head_r.x * 1.13, 0.035 * s, loc=c, rot=(-8, 0, 0), color="chn_gold_leaf", seg=28, seg2=5,
                    scale=(1.0, B.head_r.y / B.head_r.x, 1.0)))
    ur = B.head_c + Vector((0, -0.34 * s, 0.32 * s))
    hp.append(tube([ur + Vector((0, 0.02 * s, -0.08 * s)), ur + Vector((0, -0.03 * s, 0.06 * s)),
                    ur + Vector((0, -0.07 * s, 0.13 * s))], [0.02 * s, 0.03 * s, 0.035 * s], color="chn_gold_leaf",
                   smooth=3, segs=8))
    hp.append(ico(0.022 * s, loc=ur + Vector((0, -0.1 * s, 0.13 * s)), color="glow_amber", subdiv=1))
    P = list(hp)
    P += torso(B, "cloth_white", fit=1.0, collar=False)
    P += arms_bare(B, skin, from_="shoulder")
    P.append(loft([(4.2 * s, 0.6 * s, 0.34 * s, -0.02 * s), (4.55 * s, 0.42 * s, 0.26 * s), (4.72 * s, 0.2 * s, 0.16 * s)],
                  "chn_gold_leaf", segs=26))
    for k, z in enumerate((4.28, 4.4, 4.52)):
        P.append(torus((0.6 - 0.07 * k) * s, 0.025 * s, loc=(0, 0, z * s), color="lapis" if False else "sapphire",
                       seg=28, seg2=4, scale=(1.0, 0.6, 1.0)))
    P.append(skirt(B, "cloth_white", z_top=B.waist_z, z_bot=0.08 * s, top_r=0.5 * s, flare=1.25, ry=0.72))
    P += belt(B, "chn_gold_leaf", None, r=0.53 * s)
    P.append(sheet(0.3 * s, 2.6 * s, nx=1, ny=6, thickness=0.02 * s, color="chn_gold_leaf"))
    move(P[-1], loc=(0, -0.42 * s, B.waist_z - 0.1 * s))
    glow = []
    for side in ("Left", "Right"):
        j = B.L[side]
        dd = (j["wrist"] - j["elbow"]).normalized()
        for k, t in enumerate((0.35, 0.85)):
            b = torus(0.1 * s, 0.022 * s, color="chn_gold_leaf" if k == 0 else "glow_amber", seg=14, seg2=4)
            b.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
            move(b, loc=j["elbow"] + (j["wrist"] - j["elbow"]) * t)
            (glow if k else P).append(b)
    hem = torus(0.5 * s * 1.25, 0.02 * s, loc=(0, 0, 0.12 * s), color="glow_amber", seg=36, seg2=4,
                scale=(1.0, 0.72, 1.0))
    glow.append(hem)
    P += glow
    lh = hand(B, "Left", skin, grip=0.2)
    rh = hand(B, "Right", skin, grip=0.2)
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "chn_gold_leaf")
    export_human(B, P, "Queens_Echo", cat("Cleopatra"), head_parts=hp, rhand=rh, lhand=lh,
                 notes="The queen's echo released from the carpet: asks you to win her war with wits. Linen dress, "
                       "broad gold collar, uraeus diadem; amber echo-light at the hem, wrists and diadem.",
                 roblox="Rigged friendly NPC (R15 bone names). Body can be semi-transparent (echo); _Glow = amber "
                        "trims (Neon).")


# ================================================================================================
# RASPUTIN - The Cellar
# ================================================================================================
def poisoned_cake_table():
    rnd = random.Random(4)
    P = [lathe([(0.0, 0.0), (1.1, 0.0), (1.1, 0.12), (0.3, 0.3), (0.18, 0.6), (0.25, 1.5), (0.16, 2.4), (0.3, 2.6),
                (0.0, 2.6)], color="wood_dark", segs=20)]
    P.append(cyl(1.9, 0.15, loc=(0, 0, 2.7), color="wood_dark", segs=32))
    cl = loft([(2.0, 2.05, 2.05), (2.75, 2.0, 2.0), (2.8, 1.92, 1.92)], "cloth_white", segs=32, caps=False)
    P.append(cl)
    P.append(cyl(1.93, 0.04, loc=(0, 0, 2.8), color="cloth_white", segs=32))
    st = Vector((0, 0, 2.82))
    P.append(lathe([(0.0, 0.0), (0.3, 0.0), (0.08, 0.1), (0.06, 1.3), (0.0, 1.4)], loc=st, color="silver", segs=14))
    for k, (z, r) in enumerate(((0.05, 0.85), (0.6, 0.6), (1.1, 0.4))):
        P.append(cyl(r, 0.04, loc=st + Vector((0, 0, z)), color="silver", segs=24))
        n = 7 - 2 * k
        for i in range(n):
            a = 2 * math.pi * i / n
            cc = st + Vector((math.cos(a) * r * 0.62, math.sin(a) * r * 0.62, z + 0.02))
            P.append(lathe([(0.0, 0.0), (0.13, 0.0), (0.14, 0.12), (0.12, 0.16), (0.07, 0.2), (0.0, 0.21)], loc=cc,
                           color="chn_porcelain" if i % 2 else "wax", segs=10))
            P.append(sphere(0.035, loc=cc + Vector((0, 0, 0.22)), color="ruby", segs=8, rings=4))
    for k in range(3):
        a = rnd.uniform(0, 2 * math.pi)
        c = Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, 2.82))
        P.append(lathe([(0.0, 0.0), (0.22, 0.0), (0.23, 0.6), (0.1, 0.8), (0.07, 1.1), (0.08, 1.15), (0.0, 1.15)], loc=c,
                       color="glass_dark" if k else "glass_green", segs=12))
    for k in range(2):
        a = 1.2 + k * 1.0
        c = Vector((math.cos(a) * 1.0, math.sin(a) * 1.0, 2.82))
        P.append(lathe([(0.0, 0.0), (0.16, 0.0), (0.03, 0.04), (0.025, 0.35), (0.14, 0.45), (0.16, 0.7), (0.14, 0.7),
                        (0.0, 0.5)], loc=c, color="glass", segs=12))
        P.append(cyl(0.12, 0.12, loc=c + Vector((0, 0, 0.55)), color="ruby", segs=10))
    for k in range(4):
        P.append(rock(rnd.uniform(0.3, 0.5), loc=(rnd.uniform(-1.8, 1.8), rnd.uniform(-1.8, 1.8), 2.85), color="snow",
                      seed=k, scale=(1.4, 1.0, 0.18), subdiv=2))
    K.export_asset(P, "Poisoned_Cake_Table", cat("Rasputin"), origin="bottom",
                   notes="Trigger: the half-buried palace cellar's table set with cakes and wine. Eat every cake "
                         "(poisoned: leaves you at 1 health).",
                   roblox="Anchored. Each cake can be a separate ClickDetector part; remove as eaten.")


def forgotten_mystic():
    B = Body(H=6.5, sex="m", build=0.9, arm_out=18)
    s = B.s
    set_arm(B, "Right", (-0.95 * s, -0.25 * s, 3.85 * s), (-0.75 * s, -0.75 * s, 4.25 * s))
    skin = "chn_paper_grey"
    hp = forgotten(B, skin, hair="long", hair_col="chn_hair_black", beard="long", eyes_glow="glow_amber")
    P = list(hp)
    P += torso(B, "cloth_black", fit=1.08, collar=True)
    P += sleeves(B, "cloth_black", "long", fit=1.3)
    P.append(skirt(B, "cloth_black", z_top=B.waist_z, z_bot=0.06 * s, top_r=0.55 * s, flare=1.45, ry=0.72,
                   ragged=0.15 * s, seed=8))
    P += belt(B, "cloth_purple", None, r=0.58 * s)
    P.append(tube([(-0.15 * s, -0.3 * s, 4.6 * s), (0.0, -0.42 * s, 3.85 * s), (0.15 * s, -0.3 * s, 4.6 * s)],
                  0.015 * s, color="silver", smooth=2, segs=4))
    P.append(cyl(0.13 * s, 0.04 * s, loc=(0, -0.44 * s, 3.75 * s), rot=(90, 0, 0), color="silver", segs=14))
    P.append(ico(0.05 * s, loc=(0, -0.47 * s, 3.75 * s), color="glow_amber", subdiv=1))
    lh = hand(B, "Left", skin, grip=0.3)
    rh = hand(B, "Right", skin, grip=0.0)
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.4 * s)
    export_human(B, P, "Forgotten_Mystic", cat("Rasputin"), head_parts=hp, rhand=rh, lhand=lh,
                 notes="Final trial: the Forgotten mystic whose hypnosis flips your controls. Long black cassock, wild "
                       "hair and beard, two amber eyes burning in the ink smudge, raised hand mid-gesture.")


# ================================================================================================
# HOUDINI - Locked In
# ================================================================================================
def stage_spotlight():
    P = []
    for k in range(3):
        a = 2 * math.pi * k / 3
        P.append(tube([(0, 0, 3.6), (math.cos(a) * 1.4, math.sin(a) * 1.4, 0.05)], 0.07, color="steel_dark", segs=8))
        P.append(cyl(0.12, 0.1, loc=(math.cos(a) * 1.4, math.sin(a) * 1.4, 0.05), color="rubber", segs=10))
    P.append(cyl(0.09, 2.2, loc=(0, 0, 4.6), color="steel", segs=10))
    P.append(tube([(-0.85, 0, 5.4), (-0.85, 0, 5.8), (0.85, 0, 5.8), (0.85, 0, 5.4)], 0.06, color="steel_dark",
                  segs=8))
    hous = lathe([(0.0, -1.3), (0.4, -1.3), (0.55, -1.1), (0.6, 0.6), (0.7, 0.7), (0.7, 0.9), (0.0, 0.9)],
                 color="paint_white", segs=24)
    move(hous, rot=(-90, 0, 0)); move(hous, rot=(-12, 0, 0), loc=(0, 0, 5.4))
    P.append(hous)
    lens = cyl(0.6, 0.08, color="glow_lantern", segs=24)
    move(lens, rot=(-90 - 12, 0, 0), loc=(0, -0.9 * math.cos(math.radians(12)), 5.4 - 0.9 * math.sin(math.radians(12))))
    P.append(lens)
    for k in range(4):
        P.append(torus(0.62, 0.03, color="steel_dark", seg=24, seg2=4))
        move(P[-1], rot=(-90 - 12, 0, 0), loc=(0, (0.3 - 0.35 * k) * math.cos(math.radians(12)) * -1 + 0.0,
                                                5.4 + (0.3 - 0.35 * k) * math.sin(math.radians(12))))
    for sx in (-1, 1):
        P.append(cyl(0.1, 0.2, loc=(sx * 0.72, 0, 5.4), rot=(0, 90, 0), color="steel_dark", segs=10))
    P.append(tube([(0, 0.95, 5.5), (0.3, 1.5, 4.0), (0.6, 1.4, 1.0), (1.2, 1.8, 0.05), (2.2, 1.6, 0.05)], 0.05,
                  color="rubber", smooth=3, segs=6))
    K.export_asset(P, "Stage_Spotlight", cat("Houdini"), origin="bottom",
                   notes="The flooded theatre's one working spotlight (~6 studs), aimed at the handcuffs on the stage.",
                   roblox="Anchored. Add a SpotLight inside the housing; _Glow = lens (Neon).")


def stage_handcuffs():
    P = []
    for sx in (-1, 1):
        c = Vector((sx * 0.42, 0, 0.05))
        P.append(torus(0.24, 0.045, loc=c, color="steel", seg=24, seg2=6, scale=(1, 1, 1.6)))
        P.append(box((0.22, 0.14, 0.12), loc=c + Vector((-sx * 0.26, 0, 0.0)), color="steel_dark", bevel=0.02))
        P.append(box((0.03, 0.05, 0.06), loc=c + Vector((-sx * 0.26, -0.075, 0.0)), color="soot"))
    P += chain([(-0.12, 0, 0.05), (0.12, 0, 0.05)], link=0.1, wire=0.02, color="steel")
    xf(P, Matrix.Translation((0, 0, 0.05)))
    K.export_asset(P, "Stage_Handcuffs", cat("Houdini"), origin="bottom",
                   notes="Trigger: the pair of handcuffs on the stage under the spotlight (~1.2 studs). Wearing them "
                         "disables attacks; picked with a hairpin in the flooding theatre.",
                   roblox="Pickup; worn version welds a cuff to each wrist attachment.")


def water_torture_cell():
    W, H = 3.4, 7.0
    P = [box((W + 0.6, W + 0.6, 0.5), loc=(0, 0, 0.25), color="steel_dark", bevel=0.05)]
    for x in (-1, 1):
        for y in (-1, 1):
            P.append(box((0.3, 0.3, H), loc=(x * W / 2, y * W / 2, H / 2 + 0.5), color="steel_dark", bevel=0.03))
    for z in (0.65, H * 0.5 + 0.5, H + 0.35):
        for (sx, sy, rx, ry) in ((0, -1, W, 0.25), (0, 1, W, 0.25), (-1, 0, 0.25, W), (1, 0, 0.25, W)):
            P.append(box((rx, ry, 0.2), loc=(sx * W / 2, sy * W / 2, z), color="steel_dark"))
    for (sx, sy, rx, ry) in ((0, -1, W - 0.3, 0.08), (0, 1, W - 0.3, 0.08), (-1, 0, 0.08, W - 0.3),
                             (1, 0, 0.08, W - 0.3)):
        P.append(box((rx, ry, H - 0.2), loc=(sx * (W / 2 - 0.02), sy * (W / 2 - 0.02), H / 2 + 0.5), color="glass"))
    P.append(box((W - 0.4, W - 0.4, H * 0.8), loc=(0, 0, H * 0.4 + 0.55), color="water"))
    P.append(box((W + 0.5, W + 0.5, 0.3), loc=(0, 0, H + 0.65), color="wood_dark", bevel=0.04))
    for sx in (-1, 1):
        P.append(box((0.5, 0.6, 0.4), loc=(sx * 0.9, -W / 2 - 0.2, H + 0.6), color="steel"))
        P.append(torus(0.18, 0.05, loc=(sx * 0.9, -W / 2 - 0.55, H + 0.4), rot=(90, 0, 0), color="brass", seg=12,
                       seg2=5, arc=200))
        P.append(box((0.3, 0.12, 0.35), loc=(sx * 0.9, -W / 2 - 0.55, H + 0.15), color="brass", bevel=0.03))
    for sx in (-1, 1):
        P.append(cyl(0.3, 0.32, loc=(sx * 0.6, 0, H + 0.82), color="wood", segs=16, rot=(90, 0, 0)))
    P += [cyl(0.05, 0.05, loc=(x * W / 2, -W / 2 - 0.16, z), rot=(90, 0, 0), color="steel", segs=8)
          for x in (-1, 1) for z in (1.5, 3.0, 4.5, 6.0)]
    K.export_asset(P, "Water_Torture_Cell", cat("Houdini"), origin="bottom",
                   notes="The Water Torture Cell (~8 studs): riveted steel frame, glass walls, filled with water, "
                         "stocks lid padlocked shut. Escape before your air runs out.",
                   roblox="Anchored. Set the glass panels Transparency ~0.6 and the water block ~0.4 in Studio.")


def forgotten_spirit_medium():
    B = Body(H=5.7, sex="f", build=0.9, arm_out=12)
    s = B.s
    set_arm(B, "Left", (0.8 * s, -0.3 * s, 3.65 * s), (0.35 * s, -0.75 * s, 3.65 * s))
    set_arm(B, "Right", (-0.8 * s, -0.3 * s, 3.65 * s), (-0.35 * s, -0.75 * s, 3.65 * s))
    skin = "chn_paper_ash"
    hp = forgotten(B, skin, hair="bob", hair_col="chn_paper_dark")
    hp.append(torus(B.head_r.x * 1.1, 0.03 * s, loc=B.head_c + Vector((0, 0, 0.25 * s)), color="chn_gold_leaf",
                    seg=26, seg2=4, scale=(1.0, B.head_r.y / B.head_r.x, 1.0)))
    veil = _grid_mesh(B, lambda u: smoothstep((u[2] + 0.9) / 0.15), 1.16, "cloth_black", "veil", segs=32, rings=22,
                      thick=0.015 * s, inner=0.99)
    hp.append(veil)
    back = sheet(0.62 * s, 1.0 * s, nx=6, ny=6, thickness=0.015 * s, color="cloth_black",
                 shape=lambda u, v: (0.0, 0.12 * s * v, 0.0))
    move(back, loc=B.head_c + Vector((0, 0.3 * s, -0.1 * s)))
    hp.append(back)
    P = list(hp)
    P += torso(B, "cloth_purple", fit=1.0, collar=True)
    P += sleeves(B, "cloth_purple", "long", fit=1.1)
    P.append(skirt(B, "cloth_purple", z_top=B.waist_z, z_bot=0.06 * s, top_r=0.5 * s, flare=1.5, ry=0.72,
                   ragged=0.1 * s, seed=3))
    sh = sheet(1.6 * s, 1.2 * s, nx=10, ny=6, thickness=0.02 * s, color="chn_wool_cream",
               shape=lambda u, v: (0.0, -0.45 * s * math.sin(u * math.pi) + 0.1 * s, -0.3 * s * (1 - math.sin(u * math.pi)) * v))
    move(sh, loc=(0, 0.25 * s, 4.65 * s))
    P.append(sh)
    for k in range(9):
        a = math.radians(-60 + 15 * k)
        P.append(sphere(0.045 * s, loc=(math.sin(a) * 0.3 * s, -0.36 * s - math.cos(a) * 0.05 * s,
                                        4.1 * s - abs(math.sin(a)) * 0.2 * s), color="onyx", segs=8, rings=5))
    lh = hand(B, "Left", skin, grip=0.6)
    rh = hand(B, "Right", skin, grip=0.6)
    P += lh + rh
    orb_c = (grip_point(B, "Left") + grip_point(B, "Right")) / 2 + Vector((0, -0.12 * s, 0.22 * s))
    orb = [sphere(0.28 * s, loc=orb_c, color="crystal", segs=18, rings=12),
           ico(0.1 * s, loc=orb_c, color="glow_purple", subdiv=2)]
    P += orb
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark")
    export_human(B, P, "Forgotten_Spirit_Medium", cat("Houdini"), head_parts=hp, lhand=lh + orb, rhand=rh,
                 notes="Final trial: the Forgotten 'spirit medium' whose powers are stage tricks. Black veil, shawl, "
                       "bead necklace, a crystal ball with a faint purple core. Clone it for the illusions.")


# ================================================================================================
# LEONARDO - The Notebook
# ================================================================================================
def notebook_and_stand():
    P = [box((5.0, 2.6, 0.2), loc=(0, 0, 3.0), color="wood", bevel=0.04)]
    for x in (-2.2, 2.2):
        for y in (-1.0, 1.0):
            P.append(box((0.25, 0.25, 2.9), loc=(x, y, 1.45), color="wood_dark", bevel=0.03))
    P.append(box((4.6, 0.15, 0.3), loc=(0, -1.0, 0.6), color="wood_dark"))
    for sx in (-1, 1):
        cov = box((0.95, 1.3, 0.05), loc=(sx * 0.48, 0, 3.13), rot=(0, -sx * 6, 0), color="leather")
        pg = box((0.9, 1.22, 0.08), loc=(sx * 0.46, 0, 3.19), rot=(0, -sx * 6, 0), color="paper")
        P += [cov, pg]
        for k in range(6):
            P.append(box((0.6, 0.025, 0.01), loc=(sx * 0.48, -0.4 + 0.15 * k, 3.24 + 0.02 * (0.9 - abs(sx * 0.48))),
                         rot=(0, -sx * 6, 0), color="chn_ink_smudge"))
    P.append(tube([(1.5, -0.6, 3.12), (2.1, -0.3, 3.5)], 0.02, color="feather_white", segs=5))
    P.append(lathe([(0.0, 0.0), (0.15, 0.0), (0.16, 0.18), (0.08, 0.24), (0.0, 0.24)], loc=(1.6, -0.75, 3.1),
                   color="glass_dark", segs=12))
    st = Vector((-1.8, 0.2, 3.1))
    P.append(cyl(0.35, 0.1, loc=st + Vector((0, 0, 0.05)), color="wood_dark", segs=16))
    P.append(cyl(0.06, 0.8, loc=st + Vector((0, 0, 0.5)), color="brass", segs=8))
    P.append(torus(0.32, 0.04, loc=st + Vector((0, 0, 1.15)), rot=(90, 0, 0), color="brass", seg=20, seg2=5))
    P.append(tube([st + Vector((0, 0, 0.85)), st + Vector((0, 0, 0.84))], 0.06, color="brass", segs=6))
    for k in range(3):
        P.append(box((0.8, 0.4, 0.06), loc=(1.4 - 0.1 * k, 0.7, 3.13 + 0.06 * k), rot=(0, 0, 10 * k), color="paper"))
    K.export_asset(P, "Notebook_and_Stand", cat("Leonardo"), origin="bottom",
                   notes="Trigger: the overgrown workshop's workbench with a mirror-writing notebook open beside an empty "
                         "ring stand. Place Crow Glass on the stand.",
                   roblox="Anchored. The ring stand is the socket for the Crow Glass item (owned by the items team).")


def scrap_ornithopter():
    P = [tube([(0, -2.5, 3.0), (0, 0, 3.2), (0, 2.5, 3.0)], 0.12, color="wood_dark", segs=8),
         tube([(0, -2.5, 3.0), (0, -1.0, 1.6), (0, 1.0, 1.6), (0, 2.5, 3.0)], 0.1, color="wood_dark", smooth=2, segs=8)]
    for y in (-1.5, 0.0, 1.5):
        P.append(tube([(0, y, 3.2), (0, y, 1.6)], 0.06, color="wood_dark", segs=6))
    P.append(tube([(-0.6, -0.5, 2.0), (0.6, -0.5, 2.0)], 0.05, color="leather", segs=6))
    P.append(tube([(-0.6, 0.6, 2.0), (0.6, 0.6, 2.0)], 0.05, color="leather", segs=6))
    for sx in (-1, 1):
        ribs = []
        spar = [(sx * 0.2, -0.8, 3.3), (sx * 3.0, -1.2, 4.2), (sx * 6.0, -0.6, 4.8), (sx * 8.0, 0.4, 4.6)]
        P.append(tube(spar, [0.12, 0.1, 0.08, 0.05], color="wood", smooth=3, segs=8))
        for k, (x, y0) in enumerate(((2.0, 2.2), (3.6, 2.8), (5.2, 3.0), (6.6, 2.6), (7.6, 1.6))):
            sp = K.smooth_path(spar, 6)
            idx = min(len(sp) - 1, int((k + 1) / 5.5 * len(sp)))
            a = Vector(sp[idx])
            P.append(tube([a, a + Vector((sx * 0.3, y0 * 0.6, -0.3)), Vector((sx * x, y0, 3.2))], 0.05, color="wood",
                          smooth=2, segs=6))
        mem = sheet(7.8, 3.0, nx=14, ny=6, thickness=0.04, color="canvas",
                    shape=lambda u, v: (0.0, 0.0, 0.35 * math.sin(u * 5 * math.pi) * v * v))
        move(mem, rot=(90, 0, 0))
        for v in mem.data.vertices:
            x = v.co.x + 3.9
            v.co.x = x
            v.co.z = 3.2 + (1.4 * math.sin(min(x, 7.8) / 7.8 * math.pi * 0.9)) * (1 - max(0.0, v.co.y) / 3.5) * 0.9 + 0.4
            v.co.y = -1.0 + v.co.y + 0.15 * x
        if sx < 0:
            for v in mem.data.vertices:
                v.co.x = -v.co.x
            bmf = bmesh.new(); bmf.from_mesh(mem.data)
            bmesh.ops.reverse_faces(bmf, faces=bmf.faces); bmf.to_mesh(mem.data); bmf.free()
        P.append(mem)
    P.append(sheet(2.4, 1.8, nx=4, ny=3, thickness=0.04, color="canvas"))
    move(P[-1], rot=(90, 0, 0), loc=(0, 2.5, 3.1))
    for x in (-1.2, 1.2):
        P.append(tube([(0, 2.5, 3.1), (x, 4.3, 3.0)], 0.04, color="wood", segs=5))
    for k in range(3):
        P.append(cyl(0.18, 0.08, loc=(0.3, -1.5 + k, 3.3), rot=(0, 90, 0), color="brass", segs=12))
    P.append(tube([(0.3, -1.5, 3.3), (2.5, -1.0, 4.0)], 0.02, color="burlap", segs=4))
    P.append(tube([(-0.3, -1.5, 3.3), (-2.5, -1.0, 4.0)], 0.02, color="burlap", segs=4))
    K.export_asset(P, "Scrap_Ornithopter", cat("Leonardo"), origin="bottom",
                   notes="Design 1 of 3, built from scrap in the workshop: a bat-winged ornithopter (~16-stud span) with "
                         "a canvas membrane, pulleys and a pilot harness. Flown off the cliff to the canopy.",
                   roblox="Glider: weld to the player (harness at the centre) and drive with a VectorForce.")


def scrap_armored_cart():
    rnd = random.Random(5)
    P = [lathe([(0.0, 0.6), (4.0, 0.6), (4.1, 0.9), (3.6, 2.4), (2.4, 4.2), (1.0, 5.4), (0.0, 5.6)],
               color="chn_scrap_paint", segs=10)]
    for k in range(18):
        a = rnd.uniform(0, 2 * math.pi)
        z = rnd.uniform(1.0, 4.6)
        r = 4.0 - (z - 0.8) * 0.75
        n = Vector((math.cos(a), math.sin(a), 0.55)).normalized()
        pl = box((rnd.uniform(1.0, 1.8), 0.08, rnd.uniform(0.8, 1.3)),
                 color=rnd.choice(("rust", "chn_scrap_paint2", "steel_dark", "rust_dark")), bevel=0.03)
        pl.data.transform(n.to_track_quat('Y', 'Z').to_matrix().to_4x4())
        move(pl, loc=Vector((math.cos(a) * r, math.sin(a) * r, z)) + n * 0.12)
        P.append(pl)
        for d in (-0.4, 0.4):
            P.append(cyl(0.05, 0.06, loc=Vector((math.cos(a) * r, math.sin(a) * r, z)) + n * 0.17 +
                         Vector((-math.sin(a) * d, math.cos(a) * d, 0)), color="steel", segs=6))
    for k in range(8):
        a = 2 * math.pi * k / 8
        c = Vector((math.cos(a) * 3.85, math.sin(a) * 3.85, 1.3))
        bar = cyl(0.25, 1.6, r_top=0.2, color="iron", segs=12)
        along(bar, c + Vector((math.cos(a), math.sin(a), 0)) * 0.5, c + Vector((math.cos(a), math.sin(a), 0)) * 2)
        P.append(bar)
        P.append(torus(0.24, 0.06, loc=c + Vector((math.cos(a), math.sin(a), 0)) * 1.25, rot=(0, 90, math.degrees(a)),
                       color="iron", seg=12, seg2=5))
    P.append(cyl(0.9, 0.9, loc=(0, 0, 5.8), color="steel_dark", segs=16))
    P.append(box((1.0, 0.1, 0.25), loc=(0, -0.92, 5.9), color="soot"))
    for k in range(4):
        a = 2 * math.pi * k / 4 + 0.785
        P.append(cyl(0.7, 0.4, loc=(math.cos(a) * 2.6, math.sin(a) * 2.6, 0.7), rot=(0, 90, math.degrees(a) + 90),
                     color="rubber", segs=16))
    K.export_asset(P, "Scrap_Armored_Cart", cat("Leonardo"), origin="bottom",
                   notes="Design 2 of 3: Leonardo's round armoured cart rebuilt from car panels and pipe (~9 studs "
                         "across), eight cannon barrels round the rim, viewport hatch on top.",
                   roblox="Slow vehicle: VehicleSeat inside; cannons fire from the 8 barrel ends.")


def scrap_giant_crossbow():
    P = [box((1.0, 13.0, 0.9), loc=(0, 0, 2.6), color="wood_dark", bevel=0.06)]
    for sx in (-1, 1):
        for y in (-4.0, 0.0, 4.0):
            P.append(cyl(0.8, 0.4, loc=(sx * 1.6, y, 0.85), rot=(0, 90, 0), color="rubber", segs=16))
            P.append(cyl(0.35, 0.45, loc=(sx * 1.6, y, 0.85), rot=(0, 90, 0), color="rust", segs=10))
        P.append(box((0.4, 10.5, 0.4), loc=(sx * 1.2, 0, 1.3), color="wood"))
    for y in (-4.0, 0.0, 4.0):
        P.append(tube([(-1.8, y, 0.85), (1.8, y, 0.85)], 0.12, color="steel_dark", segs=8))
        P.append(box((2.4, 0.3, 0.25), loc=(0, y, 1.5), color="wood"))
        P.append(tube([(0, y, 1.6), (0, y, 2.2)], 0.2, color="wood_dark", segs=8))
    # bow arms from stacked car leaf springs
    for sx in (-1, 1):
        for k in range(3):
            pts = [(0, -6.0 - 0.05 * k, 2.8), (sx * 2.5, -5.6 - 0.05 * k, 2.85), (sx * 4.8, -4.6 - 0.05 * k, 2.9),
                   (sx * 6.4, -3.2, 2.9)]
            P.append(tube(pts, 0.14 - 0.03 * k, color="steel_dark" if k else "rust", smooth=3, segs=8, flat=0.4))
        P.append(tube([(sx * 6.4, -3.2, 2.9), (sx * 0.4, 3.2, 3.0)], 0.04, color="burlap", segs=5))
    P.append(box((1.3, 1.0, 1.2), loc=(0, -6.0, 2.8), color="iron", bevel=0.05))
    P.append(box((0.9, 0.6, 0.7), loc=(0, 3.4, 3.2), color="iron"))
    bolt = [cyl(0.12, 9.0, loc=(0, -1.2, 3.25), rot=(90, 0, 0), color="wood"),
            cone(0.3, 1.0, loc=(0, -6.2, 3.25), rot=(90, 0, 0), color="steel", segs=6)]
    for a in (0, 120, 240):
        fin = slab([(0, 0), (0.6, 0.2), (0.6, 1.0), (0, 0.6)], 0.03, color="canvas")
        move(fin, rot=(90, 0, 0)); move(fin, rot=(0, a, 0)); move(fin, loc=(0, 3.0, 3.25))
        bolt.append(fin)
    P += bolt
    P.append(cyl(0.4, 2.4, loc=(0, 5.6, 3.0), rot=(0, 90, 0), color="wood_dark", segs=12))
    for sx in (-1, 1):
        P.append(tube([(sx * 1.2, 5.6, 3.0), (sx * 1.3, 5.6, 3.8), (sx * 1.3, 6.4, 3.8)], 0.07, color="iron", segs=6))
    K.export_asset(P, "Scrap_Giant_Crossbow", cat("Leonardo"), origin="bottom",
                   notes="Design 3 of 3: a giant crossbow on a six-wheeled carriage (~13 studs) with leaf-spring bow "
                         "arms, winch and a loaded bolt. One massive bolt every 3 s.",
                   roblox="Turret: a Seat at the winch; the bolt is a separate projectile.")


def mechanical_lion():
    nodes = [(0, 0, 18.0), (0, -9.0, 19.5), (0, 9.0, 17.5), (0, -14.0, 24.0), (0, -18.0, 23.0),
             (-4.5, -9.0, 12.0), (-4.6, -9.5, 5.0), (-4.6, -10.5, 1.2), (4.5, -9.0, 12.0), (4.6, -9.5, 5.0),
             (4.6, -10.5, 1.2), (-4.5, 9.5, 12.5), (-4.6, 11.0, 5.5), (-4.6, 10.5, 1.2), (4.5, 9.5, 12.5),
             (4.6, 11.0, 5.5), (4.6, 10.5, 1.2), (0, 13.0, 18.0), (0, 18.0, 15.0), (0, 21.0, 9.0)]
    edges = [(0, 1), (0, 2), (1, 3), (3, 4), (1, 5), (5, 6), (6, 7), (1, 8), (8, 9), (9, 10), (2, 11), (11, 12),
             (12, 13), (2, 14), (14, 15), (15, 16), (2, 17), (17, 18), (18, 19)]
    radii = [5.5, 6.0, 5.0, 4.6, 3.0, 2.2, 1.7, 2.0, 2.2, 1.7, 2.0, 2.6, 1.8, 2.0, 2.6, 1.8, 2.0, 0.7, 0.5, 0.4]
    body = skin_body(nodes, edges, radii, color="chn_brass_bright", subdiv=1)
    P = [body]
    rnd = random.Random(10)
    for k in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        y = rnd.uniform(-6, 12)
        z = 18 + math.sin(a) * 5.2
        x = math.cos(a) * 5.0
        if z < 14:
            continue
        pl = box((2.4, 2.8, 0.25), color=rnd.choice(("chn_bronze_old", "brass", "chn_brass_bright")), bevel=0.06)
        n = Vector((x, 0, z - 18)).normalized()
        pl.data.transform(n.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(pl, loc=(x * 1.05, y, 18 + (z - 18) * 1.05))
        P.append(pl)
    head_p = []
    for k in range(30):
        a = 2 * math.pi * k / 30
        d = Vector((math.cos(a), 0.15, math.sin(a)))
        c = Vector((0, -14.5, 23.5))
        w = cone(1.3, 6.5, color="chn_bronze_old" if k % 2 else "brass", segs=4, scale=(1.0, 0.35, 1.0))
        along(w, c + d * 3.2, c + d * 8.0 + Vector((0, 2.0, 0)))
        head_p.append(w)
    head_p.append(sphere(2.6, loc=(0, -18.6, 22.4), color="chn_brass_bright", segs=16, rings=10, scale=(1.0, 1.2, 0.9)))
    head_p.append(box((3.2, 1.6, 1.2), loc=(0, -21.0, 21.0), color="chn_brass_bright", bevel=0.4))
    for sx in (-1, 1):
        head_p.append(sphere(0.5, loc=(sx * 1.4, -20.8, 23.6), color="glow_amber", segs=12, rings=8))
        head_p.append(cone(0.25, 1.0, loc=(sx * 0.9, -21.6, 20.3), rot=(180, 0, 0), color="steel_light", segs=6))
        head_p.append(cone(1.1, 1.8, loc=(sx * 2.3, -16.5, 26.2), color="chn_bronze_old", segs=6))
    # chest doors that swing open on a stun, revealing a core of lilies
    doors = {}
    for sx in (-1, 1):
        dp = box((3.4, 0.4, 6.0), color="chn_bronze_old", bevel=0.15)
        move(dp, loc=(sx * 1.75, -15.1, 17.5))
        g = gear(1.1, 0.25, 14, color="brass", loc=(sx * 1.75, -15.35, 17.5), axis="Y")
        doors[sx] = [dp] + g
        P += doors[sx]
    core = [sphere(2.6, loc=(0, -13.0, 17.5), color="steel_dark", segs=14, rings=8)]
    for k in range(7):
        a = 2 * math.pi * k / 7
        c = Vector((math.cos(a) * 1.2, -14.4, 17.5 + math.sin(a) * 1.2))
        for p in range(5):
            pa = 2 * math.pi * p / 5
            pet = sphere(0.55, color="chn_lily", segs=8, rings=5, scale=(0.35, 1.0, 0.18))
            move(pet, rot=(0, 0, 90))
            move(pet, rot=(0, math.degrees(pa), 0), loc=c + Vector((math.cos(pa) * 0.35, -0.25, math.sin(pa) * 0.35)))
            core.append(pet)
        core.append(ico(0.22, loc=c + Vector((0, -0.4, 0)), color="glow_amber", subdiv=1))
    P += head_p + core
    for leg in ((5, 6, 7), (8, 9, 10), (11, 12, 13), (14, 15, 16)):
        for n_i in leg[:2]:
            P += gear(1.6, 0.4, 12, color="steel_dark", loc=Vector(nodes[n_i]) + Vector((math.copysign(2.0, nodes[n_i][0]), 0, 0)),
                      axis="X")
        f = Vector(nodes[leg[2]])
        for t in (-1, 0, 1):
            P.append(cone(0.4, 1.2, loc=f + Vector((t * 0.9, -2.0, -0.4)), rot=(-80, 0, 0), color="steel_light", segs=6))
    rig = [make_bone("Spine", nodes[2], nodes[1]), make_bone("Neck", nodes[1], nodes[3], parent="Spine"),
           make_bone("Head", nodes[3], nodes[4], parent="Neck", parts=head_p),
           make_bone("ChestDoorL", (3.5, -15.1, 17.5), (3.5, -15.1, 20.5), parent="Spine", parts=doors[1]),
           make_bone("ChestDoorR", (-3.5, -15.1, 17.5), (-3.5, -15.1, 20.5), parent="Spine", parts=doors[-1]),
           make_bone("Core", (0, -13.0, 17.5), (0, -14.5, 17.5), parent="Spine", parts=core),
           make_bone("Tail1", nodes[17], nodes[18], parent="Spine"), make_bone("Tail2", nodes[18], nodes[19], parent="Tail1")]
    for nm, (a, b, c) in (("FL", (5, 6, 7)), ("FR", (8, 9, 10)), ("BL", (11, 12, 13)), ("BR", (14, 15, 16))):
        par = "Spine"
        rig += [make_bone(f"Leg{nm}_Upper", nodes[a], nodes[b], parent=par),
                make_bone(f"Leg{nm}_Lower", nodes[b], nodes[c], parent=f"Leg{nm}_Upper")]
    K.export_asset(P, "Mechanical_Lion", cat("Leonardo"), origin="bottom", rig=rig, view=(1.2, -1.3, 0.5),
                   notes="Final trial: Leonardo's mechanical lion at ten times life size (~33 studs tall, ~40 long). "
                         "Brass plates, bronze mane, gear joints; chest doors open on a stun to reveal a core of lilies.",
                   roblox="Rigged boss: Spine, Neck, Head, Leg??_Upper/Lower, Tail1-2, ChestDoorL/R (rotate about Z to "
                          "open), Core (weak point). _Glow = eyes + lily hearts.")


# ================================================================================================
# GALILEO - The Leaning Tower
# ================================================================================================
def rooftop_telescope():
    P = []
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.5
        P.append(tube([(0, 0, 4.0), (math.cos(a) * 1.7, math.sin(a) * 1.7, 0.05)], 0.09, color="wood_dark", segs=8))
        P.append(cyl(0.11, 0.12, loc=(math.cos(a) * 1.7, math.sin(a) * 1.7, 0.06), color="brass", segs=8))
    P.append(cyl(0.3, 0.5, loc=(0, 0, 4.1), color="brass", segs=14))
    P.append(tube([(0, 0, 4.3), (0, 0, 4.9)], 0.12, color="brass", segs=10))
    tel = lathe([(0.0, -1.6), (0.12, -1.6), (0.13, -1.3), (0.18, -1.25), (0.2, 0.0), (0.24, 0.1), (0.25, 2.4),
                 (0.3, 2.5), (0.3, 2.7), (0.0, 2.7)], color="chn_brass_bright", segs=18)
    for z in (-0.4, 0.8, 1.9):
        tel = tel
    tel_parts = [tel] + [torus(0.24, 0.035, loc=(0, 0, z), color="leather_dark", seg=16, seg2=4) for z in (-0.4, 0.8, 1.9)]
    tel_parts.append(cyl(0.27, 0.05, loc=(0, 0, 2.72), color="glass_dark", segs=16))
    tel_parts.append(tube([(0.3, 0, 0.6), (0.3, 0, 1.6)], 0.06, color="brass", segs=8))
    tel_parts.append(cyl(0.05, 0.8, loc=(0, 0, -1.9), color="brass", segs=8))
    xf(tel_parts, rotm(-58, 0, 25))
    xf(tel_parts, Matrix.Translation((0, 0, 5.1)))
    P += tel_parts
    P.append(cyl(0.12, 0.6, loc=(0, 0, 5.1), rot=(0, 90, 25), color="brass", segs=10))
    K.export_asset(P, "Rooftop_Telescope", cat("Galileo"), origin="bottom",
                   notes="The brass telescope that assembles itself on top of the leaning tower (~7 studs). Track four "
                         "moving lights through it.",
                   roblox="Anchored; the tube can be separated and rotated by script for the tracking minigame.")


def clockwork_orrery():
    P = [cyl(17.0, 0.6, loc=(0, 0, 0.3), color="iron", segs=64)]
    for k in range(48):
        a = 2 * math.pi * k / 48
        P.append(box((1.0, 0.8, 0.6), loc=(math.cos(a) * 17.3, math.sin(a) * 17.3, 0.3), rot=(0, 0, math.degrees(a)),
                     color="iron"))
    for r in (5.0, 8.0, 11.0, 14.0):
        P.append(torus(r, 0.12, loc=(0, 0, 0.62), color="brass", seg=56, seg2=4, scale=(1, 1, 0.4)))
    P.append(lathe([(0.0, 0.6), (2.2, 0.6), (2.0, 1.2), (0.8, 1.6), (0.6, 7.0), (1.0, 7.6), (0.0, 7.8)],
                   color="chn_brass_bright", segs=24))
    sun = [sphere(2.6, loc=(0, 0, 10.0), color="glow_amber", segs=24, rings=14)]
    for k in range(12):
        a = 2 * math.pi * k / 12
        sun.append(cone(0.6, 2.0, color="chn_brass_bright", segs=6))
        along(sun[-1], Vector((math.cos(a) * 2.6, math.sin(a) * 2.6, 10.0)), Vector((math.cos(a) * 4.6, math.sin(a) * 4.6, 10.0)))
    P += sun
    arms = []
    planets = [(4.5, 0.6, "copper", 4.2), (7.0, 0.9, "steel_light", 5.0), (9.5, 1.0, "verdigris", 5.8),
               (12.0, 0.8, "rust_light", 6.6), (14.5, 1.8, "chn_bronze_old", 7.4), (16.2, 1.5, "brass", 8.2)]
    rig = []
    for k, (R, pr, col, z) in enumerate(planets):
        a = math.radians(k * 67)
        arm = [tube([(0, 0, z), (math.cos(a) * R, math.sin(a) * R, z)], 0.15, color="chn_brass_bright", segs=8),
               tube([(math.cos(a) * R, math.sin(a) * R, z), (math.cos(a) * R, math.sin(a) * R, z + pr + 0.8)], 0.12,
                    color="chn_brass_bright", segs=8),
               sphere(pr, loc=(math.cos(a) * R, math.sin(a) * R, z + 2 * pr + 0.6), color=col, segs=20, rings=12),
               torus(0.9, 0.2, loc=(0, 0, z), color="chn_brass_bright", seg=16, seg2=6)]
        if k == 4:
            arm.append(torus(pr * 1.7, 0.12, loc=(math.cos(a) * R, math.sin(a) * R, z + 2 * pr + 0.6), rot=(20, 10, 0),
                             color="brass", seg=32, seg2=4, scale=(1, 1, 0.3)))
        arms.append(arm)
        P += arm
        rig.append(make_bone(f"Orbit{k + 1}", (0, 0, z), (math.cos(a) * R, math.sin(a) * R, z), parts=arm))
    P += gear(3.0, 0.5, 20, color="chn_brass_bright", loc=(0, 0, 1.4), axis="Z")
    K.export_asset(P, "Clockwork_Orrery", cat("Galileo"), origin="bottom", rig=rig, view=(1.0, -1.3, 0.7),
                   notes="Final-trial arena centrepiece: a giant clockwork model of the planets (~35 studs across). Six "
                         "orbiting worlds on brass arms round an amber sun; dodge them while fighting the chief judge.",
                   roblox="Rigged: rotate bones Orbit1-6 about the vertical axis at different speeds. Base is an arena "
                          "floor (anchored). _Glow = the sun.")


def forgotten_judge():
    B = Body(H=6.7, sex="m", build=0.95, arm_out=13)
    s = B.s
    set_arm(B, "Right", (-0.9 * s, -0.15 * s, 3.6 * s), (-0.75 * s, -0.6 * s, 3.2 * s))
    skin = "chn_paper_grey"
    hp = forgotten(B, skin)
    hood = _grid_mesh(B, lambda u: 1 - smoothstep((1 - ((u[0] / 0.82) ** 2 + ((u[2] + 0.1) / 0.75) ** 2)) / 0.25)
                      * smoothstep((-u[1] - 0.05) / 0.2), 1.32, "cloth_grey", "hood", segs=34, rings=22,
                      thick=0.04 * s, inner=0.97)
    move(hood, loc=(0, 0.04 * s, 0.03 * s))
    hp.append(hood)
    P = list(hp)
    P += torso(B, "cloth_grey", fit=1.12, collar=False)
    P += sleeves(B, "cloth_grey", "long", fit=1.5)
    P.append(skirt(B, "cloth_grey", z_top=B.waist_z, z_bot=0.06 * s, top_r=0.56 * s, flare=1.5, ry=0.72,
                   ragged=0.12 * s, seed=11))
    P.append(tube([(-0.2 * s, -0.25 * s, 4.65 * s), (-0.25 * s, -0.42 * s, 3.6 * s), (-0.25 * s, -0.5 * s, 1.0 * s)],
                  0.09 * s, color="cloth_black", smooth=2, segs=8, flat=0.25))
    P.append(tube([(0.2 * s, -0.25 * s, 4.65 * s), (0.25 * s, -0.42 * s, 3.6 * s), (0.25 * s, -0.5 * s, 1.0 * s)],
                  0.09 * s, color="cloth_black", smooth=2, segs=8, flat=0.25))
    P += belt(B, "cloth_black", None, r=0.6 * s)
    lh = hand(B, "Left", skin, grip=0.4)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    g = grip_point(B, "Right")
    gav = [cyl(0.04 * s, 0.8 * s, loc=g + Vector((0, 0, 0.1 * s)), color="wood_dark", segs=8)]
    gav.append(cyl(0.12 * s, 0.4 * s, loc=g + Vector((0, 0, 0.55 * s)), rot=(0, 90, 0), color="wood_dark", segs=12))
    P += gav
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark")
    export_human(B, P, "Forgotten_Judge", cat("Galileo"), head_parts=hp, rhand=rh + gav, lhand=lh,
                 notes="The grey-robed Forgotten judges who demand you take it back (and the chief judge of the final "
                       "trial): deep grey hood, black stole, gavel.")


# ================================================================================================
# ADA LOVELACE - Note G
# ================================================================================================
def analytical_engine():
    P = [box((13.0, 5.0, 0.6), loc=(0, 0, 0.3), color="iron", bevel=0.06)]
    for x in (-6.2, 6.2):
        for y in (-2.2, 2.2):
            P.append(box((0.5, 0.5, 9.0), loc=(x, y, 5.0), color="iron", bevel=0.04))
    P.append(box((13.0, 5.0, 0.4), loc=(0, 0, 9.6), color="iron", bevel=0.05))
    for k, x in enumerate((-4.6, -2.3, 0.0, 2.3, 4.6)):
        P.append(cyl(0.12, 8.6, loc=(x, 0, 5.0), color="steel", segs=8))
        for j in range(5):
            z = 1.5 + j * 1.6
            P += gear(0.85 if (j + k) % 2 else 0.7, 0.2, 10, color="chn_brass_bright",
                      loc=(x, 0, z), axis="Z", spokes=2)
    P.append(box((2.6, 1.4, 1.6), loc=(0, -2.6, 10.6), color="chn_brass_bright", bevel=0.08))
    P.append(box((1.8, 0.3, 0.1), loc=(0, -3.32, 11.0), color="soot"))
    for k in range(6):
        P.append(box((1.7, 0.03, 0.9), loc=(0, -3.4 - 0.05 * k, 12.0 + 0.4 * k), rot=(-15, 0, 0), color="paper"))
    P.append(cyl(0.7, 0.3, loc=(7.0, 0, 5.0), rot=(0, 90, 0), color="chn_brass_bright", segs=16))
    P.append(tube([(7.2, 0, 5.0), (7.4, 0.0, 3.8), (7.9, 0, 3.8)], 0.08, color="steel", segs=6))
    for k in range(4):
        P.append(cyl(0.55, 0.1, loc=(-5.0 + 3.3 * k, -2.55, 9.0), rot=(90, 0, 0), color="chn_porcelain", segs=18))
        P.append(box((0.04, 0.03, 0.45), loc=(-5.0 + 3.3 * k, -2.62, 9.1), rot=(0, 30 * k, 0), color="soot"))
    K.export_asset(P, "Analytical_Engine", cat("Ada_Lovelace"), origin="bottom",
                   notes="Trigger: the giant brass engine in the Underway computing hall (~13x5x12 studs): five columns "
                         "of figure wheels, dials and a card hopper. Feed it exactly 12 Ticket Stubs.",
                   roblox="Anchored. The hopper slot is the insert point; spin the gear columns while it plays music.")


def gear_wall_puzzle():
    P = [box((16.0, 0.8, 12.0), loc=(0, 0.4, 6.0), color="iron", bevel=0.08)]
    for x in (-7.6, 7.6):
        P.append(box((0.6, 1.2, 12.0), loc=(x, 0.0, 6.0), color="steel_dark"))
    layout = [(-5.5, 9.0, 1.6, 16), (-3.2, 9.0, 0.9, 10), (-1.2, 8.0, 1.4, 14), (1.9, 8.6, 1.9, 18), (5.2, 9.2, 1.2, 12),
              (-5.0, 4.6, 2.0, 18), (-1.6, 4.4, 1.2, 12), (1.0, 4.0, 1.5, 14), (4.6, 4.6, 2.2, 20),
              (-3.0, 1.6, 1.0, 10), (2.8, 1.6, 1.1, 10)]
    for (x, z, r, t) in layout:
        P += gear(r, 0.35, t, color="chn_brass_bright" if r > 1.3 else "chn_bronze_old", loc=(x, -0.3, z), axis="Y")
    for (x, z) in ((6.3, 1.8), (-6.3, 1.8), (0.0, 1.0)):
        P.append(cyl(0.22, 0.9, loc=(x, -0.3, z), rot=(90, 0, 0), color="steel", segs=10))
    P.append(box((0.6, 0.6, 2.5), loc=(7.0, -0.6, 7.0), color="steel_dark"))
    P.append(tube([(7.0, -0.8, 7.5), (7.0, -1.8, 8.6)], 0.1, color="steel", segs=8))
    P.append(sphere(0.25, loc=(7.0, -1.85, 8.7), color="paint_red", segs=10, rings=6))
    K.export_asset(P, "Gear_Wall_Puzzle", cat("Ada_Lovelace"), origin="bottom",
                   notes="The engine's program: a 16x12 stud wall of interlocking gears with three empty axles to fill "
                         "(logic puzzle) and a power lever.",
                   roblox="Anchored wall module; spawn loose gear parts to place on the empty axles.")


def brass_automaton():
    B = Body(H=6.4, sex="m", build=1.0, arm_out=14)
    s = B.s
    m = "chn_brass_bright"
    hp = [_grid_mesh(B, lambda u: 1.0, 1.05, m, "head")]
    hp.append(box((0.38 * s, 0.05 * s, 0.05 * s), loc=B.head_c + Vector((0, -0.31 * s, 0.05 * s)), color="glow_amber"))
    hp.append(box((0.03 * s, 0.05 * s, 0.32 * s), loc=B.head_c + Vector((0, -0.32 * s, -0.12 * s)), color="soot"))
    hp.append(cyl(0.13 * s, 0.4 * s, loc=(0, 0.02 * s, 4.7 * s), color="steel_dark", segs=12))
    for sx in (-1, 1):
        hp.append(cyl(0.08 * s, 0.06 * s, loc=B.head_c + Vector((sx * 0.28 * s, 0, 0)), rot=(0, 90, 0), color="steel",
                      segs=12))
    P = list(hp)
    P += torso(B, m, fit=1.0, collar=False)
    P += gear(0.25 * s, 0.06 * s, 12, color="steel_dark", loc=(0.12 * s, -0.4 * s, 3.95 * s), axis="Y")
    P += gear(0.18 * s, 0.06 * s, 10, color="copper", loc=(-0.15 * s, -0.4 * s, 3.7 * s), axis="Y")
    P.append(box((0.6 * s, 0.05 * s, 0.6 * s), loc=(0, -0.36 * s, 3.85 * s), color="soot"))
    for side in ("Left", "Right"):
        j = B.L[side]
        P.append(tube([j["shoulder"], j["elbow"]], [0.15 * s, 0.12 * s], color=m, segs=12))
        P.append(tube([j["elbow"], j["wrist"]], [0.11 * s, 0.085 * s], color=m, segs=12))
        P.append(sphere(0.16 * s, loc=j["elbow"], color="steel_dark", segs=12, rings=8))
        P.append(sphere(0.2 * s, loc=j["shoulder"], color="steel_dark", segs=12, rings=8))
        P.append(tube([j["hip"] + Vector((0, 0, 0.1 * s)), j["knee"]], [0.2 * s, 0.15 * s], color=m, segs=12))
        P.append(tube([j["knee"], j["ankle"]], [0.14 * s, 0.1 * s], color=m, segs=12))
        P.append(sphere(0.18 * s, loc=j["knee"], color="steel_dark", segs=12, rings=8))
        P += shoe(B, side, m, sole="steel_dark")
    P.append(loft([(B.crotch_z, 0.38 * s, 0.25 * s), (B.waist_z, 0.42 * s, 0.27 * s)], "steel_dark", segs=20))
    for k in range(4):
        P.append(torus(0.45 * s, 0.03 * s, loc=(0, 0, (3.0 + 0.12 * k) * s), color=m, seg=24, seg2=4,
                       scale=(1.0, 0.65, 1.0)))
    lh = hand(B, "Left", m, grip=0.3, glove=m)
    rh = hand(B, "Right", m, grip=0.3, glove=m)
    P += lh + rh
    export_human(B, P, "Brass_Automaton", cat("Ada_Lovelace"), head_parts=hp, rhand=rh, lhand=lh,
                 notes="Final trial: the perfect opponent the engine builds, a brass automaton (~6.4 studs) that learns "
                       "your most-used move. Open chest shows its gears; amber eye slit.",
                 roblox="Rigged enemy (R15 bone names). _Glow = eye slit (Neon).")


# ================================================================================================
# MANSA MUSA - The Pilgrimage
# ================================================================================================
def caravan_post():
    rnd = random.Random(9)
    P = [cyl(0.32, 8.4, loc=(0, 0, 4.4), r_top=0.26, color="chn_wood_bleached", segs=10)]
    add_noise(P[0], 0.03, scale=2.0, seed=1)
    P.append(box((2.4, 0.3, 0.35), loc=(0, 0, 7.6), rot=(0, 4, 0), color="chn_wood_bleached", bevel=0.05))
    for sx in (-1, 1):
        st = sheet(0.35, 1.6, nx=2, ny=5, thickness=0.02, color="cloth_red" if sx > 0 else "canvas",
                   shape=lambda u, v: (0.0, 0.25 * v * v, 0.0))
        move(st, loc=(sx * 1.0, 0, 7.4))
        P.append(st)
    P.append(torus(0.35, 0.05, loc=(0, 0, 6.2), color="burlap", seg=14, seg2=4))
    for k in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        P.append(rock(rnd.uniform(0.4, 0.7), loc=(math.cos(a) * rnd.uniform(0.4, 1.0), math.sin(a) * rnd.uniform(0.4, 1.0),
                                                 rnd.uniform(0.2, 0.7)), color="sand", seed=k, subdiv=2))
    P.append(skin_body([(1.2, -0.6, 0.35), (2.0, -0.7, 0.45), (0.8, -0.5, 0.6)], [(0, 1), (0, 2)], [0.35, 0.18, 0.2],
                       color="bone_white", subdiv=2))
    K.export_asset(P, "Caravan_Post", cat("Mansa_Musa"), origin="bottom",
                   notes="One of the sun-bleached posts marking the caravan route across the Glasslands (~8 studs): rag "
                         "streamers, stone cairn, an old camel skull.",
                   roblox="Anchored. Place a line of them across the Glasslands; first and last posts are the route "
                          "trigger volumes.")


def library_manuscripts():
    rnd = random.Random(3)
    P = []
    for k in range(5):
        w, d, h = rnd.uniform(0.9, 1.2), rnd.uniform(0.7, 0.9), rnd.uniform(0.18, 0.3)
        z = 0.15 + sum([0.0]) + k * 0.26
        rot = (0, 0, rnd.uniform(-12, 12))
        P.append(box((w, d, h), loc=(0, 0, z), rot=rot, color="leather" if k % 2 else "leather_dark", bevel=0.03))
        P.append(box((w - 0.08, d + 0.02, h - 0.06), loc=(0.02, 0, z), rot=rot, color="paper", bevel=0.01))
    P.append(torus(0.62, 0.025, loc=(0, 0, 0.7), rot=(0, 90, 0), color="burlap", seg=16, seg2=4, scale=(1, 0.8, 1.2)))
    for k in range(3):
        P.append(cyl(0.16, 1.4, loc=(1.0 + 0.1 * k, -0.2 + 0.35 * k, 0.16), rot=(90, 0, 20 + 10 * k), color="paper",
                     segs=12))
        P.append(torus(0.17, 0.02, loc=(1.0 + 0.1 * k, -0.2 + 0.35 * k, 0.16), rot=(90, 0, 20 + 10 * k),
                       color="cloth_red", seg=12, seg2=4))
    P.append(cyl(0.22, 1.5, loc=(-1.1, 0.2, 0.22), rot=(90, 0, -15), color="leather_dark", segs=12))
    P.append(sphere(0.25, loc=(0.3, 0.3, 1.45), color="soot", segs=8, rings=4, scale=(1.4, 1, 0.2)))
    K.export_asset(P, "Library_Manuscripts", cat("Mansa_Musa"), origin="bottom",
                   notes="Manuscripts saved from the burning mud-brick library: a corded stack of leather-bound folios, "
                         "scrolls and a scroll case (~2.5 studs).",
                   roblox="Carryable pickup (several per fire); scorch mark on top.")


def forgotten_beggar():
    B = Body(H=5.4, sex="m", build=0.8, arm_out=10)
    s = B.s
    set_arm(B, "Left", (0.75 * s, -0.35 * s, 3.5 * s), (0.45 * s, -0.85 * s, 3.3 * s))
    skin = "chn_paper_grey"
    hp = forgotten(B, skin)
    hood = _grid_mesh(B, lambda u: 1 - smoothstep((1 - ((u[0] / 0.8) ** 2 + ((u[2] + 0.1) / 0.72) ** 2)) / 0.25)
                      * smoothstep((-u[1] - 0.05) / 0.2), 1.3, "burlap", "hood", segs=30, rings=20, thick=0.04 * s,
                      inner=0.97)
    move(hood, loc=(0, 0.04 * s, 0.02 * s))
    add_noise(hood, 0.015 * s, scale=5.0, seed=6)
    hp.append(hood)
    xf(hp, Matrix.Translation((0, -0.12 * s, -0.08 * s)))
    P = list(hp)
    P += torso(B, "burlap", fit=1.15, collar=False, belly=0.3)
    P += sleeves(B, "burlap", "long", fit=1.3)
    P.append(skirt(B, "burlap", z_top=B.waist_z, z_bot=0.3 * s, top_r=0.55 * s, flare=1.35, ragged=0.35 * s, seed=2))
    P += cape(B, "canvas", length=2.4, width=1.4, ragged=0.5, seed=5)
    P += legs_bare(B, skin)
    lh = hand(B, "Left", skin, grip=0.8)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    bowl = [lathe([(0.0, 0.0), (0.12 * s, 0.0), (0.25 * s, 0.12 * s), (0.27 * s, 0.18 * s), (0.24 * s, 0.18 * s),
                   (0.1 * s, 0.05 * s), (0.0, 0.05 * s)], loc=grip_point(B, "Left") + Vector((0, -0.05 * s, 0.05 * s)),
                  color="wood", segs=16)]
    P += bowl
    g = grip_point(B, "Right")
    cane = [tube([Vector((g.x, g.y, 0.05)), g + Vector((0, 0, 0.3 * s)), g + Vector((0.12 * s, 0, 0.45 * s))], 0.04 * s,
                 color="driftwood", smooth=2, segs=8)]
    P += cane
    for side in ("Left", "Right"):
        P += shoe(B, side, "burlap", sole="leather_dark")
    export_human(B, P, "Forgotten_Beggar", cat("Mansa_Musa"), head_parts=hp, lhand=lh + bowl, rhand=rh + cane,
                 notes="One of the three Forgotten beggars at the golden city's gate: ragged burlap hood and robe, alms "
                       "bowl held out, driftwood cane. Give each an Epic-or-better item.")


def the_price():
    rnd = random.Random(21)
    B = Body(H=10.5, sex="m", build=1.6, arm_out=24)
    s = B.s
    P = []
    nodes, edges, radii = [], [], []

    def add(p, r):
        nodes.append(tuple(p)); radii.append(r); return len(nodes) - 1
    pel = add((0, 0, B.pelvis_z), 0.9 * s)
    ch = add((0, -0.1 * s, B.chest_z), 1.0 * s)
    nk = add(B.neck_b, 0.45 * s)
    hd = add(B.head_c, 0.5 * s)
    edges += [(pel, ch), (ch, nk), (nk, hd)]
    for side in ("Left", "Right"):
        j = B.L[side]
        a = add(j["shoulder"], 0.4 * s); b = add(j["elbow"], 0.33 * s); c = add(j["wrist"], 0.3 * s)
        d = add(j["hand"], 0.42 * s)
        edges += [(ch, a), (a, b), (b, c), (c, d)]
        h = add(j["hip"], 0.45 * s); k = add(j["knee"], 0.36 * s); an = add(j["ankle"], 0.34 * s)
        edges += [(pel, h), (h, k), (k, an)]
    body = skin_body(nodes, edges, radii, color="chn_gold_leaf", subdiv=1, lumpy=0.06)
    P.append(body)
    coins = []
    for k in range(160):
        i = rnd.randrange(len(edges))
        a, b = Vector(nodes[edges[i][0]]), Vector(nodes[edges[i][1]])
        t = rnd.random()
        c = a + (b - a) * t
        r = radii[edges[i][0]] * (1 - t) + radii[edges[i][1]] * t
        d = (b - a).normalized()
        n = d.orthogonal().normalized()
        n = (Matrix.Rotation(rnd.uniform(0, 2 * math.pi), 3, d) @ n).normalized()
        cn = cyl(rnd.uniform(0.18, 0.32), 0.05, color=rnd.choice(("chn_gold_leaf", "gold", "brass")), segs=10)
        cn.data.transform(n.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        cn.data.transform(rotm(rnd.uniform(-30, 30), rnd.uniform(-30, 30), 0))
        move(cn, loc=c + n * r * 0.95)
        cn["ak_nobevel"] = True
        coins.append(cn)
    P += coins
    for side in ("Left", "Right"):
        j = B.L[side]
        for k in range(6):
            P.append(cyl(0.38, 0.12, loc=j["ankle"] + Vector((0, 0, -0.2 - 0.0 * k)), color="gold", segs=12))
    hp = []
    for sx in (-1, 1):
        hp.append(sphere(0.18 * s, loc=B.head_c + Vector((sx * 0.22 * s, -0.42 * s, 0.1 * s)), color="glow_gold",
                         segs=10, rings=6))
    hp.append(sphere(0.25 * s, loc=B.head_c + Vector((0, -0.4 * s, -0.25 * s)), color="soot", segs=12, rings=6,
                     scale=(1.4, 0.5, 0.8)))
    P += hp
    rig = B.rig(head_parts=hp)
    K.export_asset(P, "The_Price", cat("Mansa_Musa"), origin="bottom", rig=rig,
                   notes="Final trial: The Price, a hulking creature of coins (~10.5 studs) that steals carried Star "
                         "Dust with every hit. Gold body clad in coins, burning gold eyes.",
                   roblox="Rigged boss (R15 bone names for easy animation reuse). _Glow = eyes. Drop coin particles "
                          "on hit.")


# ================================================================================================
# CHING SHIH - The Red Flag
# ================================================================================================
def red_flag_broken_mast():
    rnd = random.Random(4)
    P = [cyl(0.42, 10.0, loc=(0, 0, 5.0), r_top=0.36, color="wood_dark", segs=12)]
    for k in range(6):
        a = 2 * math.pi * k / 6
        P.append(cone(0.14, rnd.uniform(0.4, 1.0), loc=(math.cos(a) * 0.22, math.sin(a) * 0.22, 10.2), color="wood_dark",
                      segs=5, rot=(rnd.uniform(-15, 15), rnd.uniform(-15, 15), 0)))
    for z in (2.0, 5.0, 8.0):
        P.append(torus(0.42, 0.06, loc=(0, 0, z), color="iron", seg=16, seg2=5))
    P.append(tube([(-0.2, 0.3, 8.4), (2.0, 0.6, 7.0), (4.2, 1.2, 4.4)], 0.16, color="wood_dark", smooth=2, segs=8))
    for k in range(10):
        a = rnd.uniform(0, 2 * math.pi)
        P.append(rock(rnd.uniform(0.7, 1.3), loc=(math.cos(a) * rnd.uniform(0.6, 1.8), math.sin(a) * rnd.uniform(0.6, 1.8),
                                                 0.3), color="stone_dark", seed=k, subdiv=2, scale=(1, 1, 0.7)))

    def shp(u, v):
        rag = max(0.0, math.sin(u * 31.0 + v * 7)) * 0.5 * u ** 2
        return (0.0, 0.3 * math.sin(u * 4 + v * 2) * u, -rag if v > 0.85 else 0.0)
    flag = sheet(3.4, 2.2, nx=14, ny=8, shape=shp, thickness=0.04, color="chn_flag_red")
    move(flag, rot=(0, 0, 0), loc=(1.75, 0.0, 9.6))
    P.append(flag)
    for z in (9.6, 7.45):
        P.append(tube([(0.3, 0, z), (0.05, -0.4, z), (-0.3, 0, z)], 0.04, color="burlap", smooth=2, segs=5))
    P.append(tube([(0, 0, 9.9), (1.2, -1.5, 5.0), (2.8, -2.0, 0.3)], 0.04, color="burlap", smooth=3, segs=5))
    K.export_asset(P, "Red_Flag_Broken_Mast", cat("Ching_Shih"), origin="bottom",
                   notes="Trigger: the tattered red flag on a broken mast on the Ash Sea shore (~10 studs). Take the "
                         "flag and fly it from any boat on open sea.",
                   roblox="Anchored mast; the flag is a pickup (separate it into its own part for the take animation).")


def ship_cannon():
    P = [lathe([(0.0, -0.3), (0.42, -0.3), (0.46, 0.0), (0.4, 0.2), (0.36, 2.8), (0.42, 2.9), (0.42, 3.2),
                (0.2, 3.2), (0.2, 3.0), (0.0, 3.0)], color="chn_bronze_old", segs=20)]
    P.append(sphere(0.2, loc=(0, 0, -0.45), color="chn_bronze_old", segs=10, rings=6))
    for z in (0.5, 1.4, 2.4):
        P.append(torus(0.42, 0.04, loc=(0, 0, z), color="chn_bronze_old", seg=20, seg2=4))
    P.append(cyl(0.12, 1.2, loc=(0, 0, 1.0), rot=(0, 90, 0), color="chn_bronze_old", segs=10))
    xf(P, rotm(-90 + 5, 0, 0))
    xf(P, Matrix.Translation((0, 0.6, 1.25)))
    for sx in (-1, 1):
        P.append(slab([(-1.6, 0.0), (1.3, 0.0), (1.3, 0.5), (0.4, 0.8), (-0.6, 1.0), (-1.6, 0.6)], 0.2,
                      color="wood_dark", loc=(0, 0, 0), rot=(90, 0, 90)))
        move(P[-1], loc=(sx * 0.6, 0.0, 0.35))
        for y in (-1.1, 0.9):
            P.append(cyl(0.3, 0.2, loc=(sx * 0.8, y, 0.3), rot=(0, 90, 0), color="wood", segs=14))
    P.append(box((1.2, 2.8, 0.25), loc=(0, -0.15, 0.4), color="wood_dark"))
    P.append(tube([(-0.7, 1.2, 0.9), (0, 1.9, 1.25), (0.7, 1.2, 0.9)], 0.05, color="burlap", smooth=2, segs=5))
    for k, (x, y) in enumerate(((1.4, 0.8), (1.75, 0.8), (1.58, 1.1))):
        P.append(sphere(0.18, loc=(x, y, 0.18 + (0.25 if k == 2 else 0)), color="iron", segs=10, rings=6))
    K.export_asset(P, "Ship_Cannon", cat("Ching_Shih"), origin="bottom",
                   notes="Physics deck cannon for the ship battles (~4 studs): bronze barrel on a wheeled carriage with "
                         "breeching rope and shot.",
                   roblox="Mount on ship decks; barrel points -Y. Fires physics cannonballs.")


def forgotten_pirate_junk():
    L, Bm, Dp = 34.0, 8.0, 3.2
    P = [hull(L, Bm, Dp, color="wood_dark", stations=24, sec=12, sheer=1.4, transom=0.7, thick=0.2, bow_curve=0.55,
              flat_floor=0.5)]
    P.append(box(((Bm - 0.6), L * 0.8, 0.18), loc=(0, 0.5, -0.2), color="wood"))
    P.append(box((Bm * 0.68, 7.5, 3.2), loc=(0, -L / 2 + 4.0, 1.4), color="wood_dark", bevel=0.1))
    P.append(box((Bm * 0.72, 7.7, 0.25), loc=(0, -L / 2 + 4.0, 3.05), color="wood"))
    for k in range(3):
        P.append(box((0.9, 0.1, 0.7), loc=(-1.8 + 1.8 * k, -L / 2 + 0.2, 1.4), color="glass_amber"))
    for (y, h, w) in ((7.0, 17.0, 9.0), (-1.0, 21.0, 11.0), (-9.5, 15.0, 8.0)):
        P.append(cyl(0.3, h, loc=(0, y, h / 2 - 0.3), color="wood_dark", segs=10))
        ns = 6

        def shp(u, v, w=w):
            return (0.0, -0.4 * math.sin(u * math.pi) - 0.15 * math.sin(v * ns * math.pi), 0.0)
        sail = sheet(w, h * 0.72, nx=10, ny=12, shape=shp, thickness=0.05, color="chn_paper_sail")
        move(sail, loc=(0, y - 0.5, h - 0.8))
        P.append(sail)
        for k in range(ns + 1):
            z = h - 0.8 - k * h * 0.72 / ns
            P.append(tube([(-w / 2 - 0.2, y - 0.6, z), (w / 2 + 0.2, y - 0.6, z)], 0.07, color="wood_dark", segs=6))
        for k in range(3):
            P.append(ink_patch((random.Random(int(y) + k).uniform(-w / 3, w / 3), y - 0.85,
                                h - 2.0 - random.Random(k).uniform(0, h * 0.5)), 0.8, seed=k))
    for sx in (-1, 1):
        y = L / 2 - 4.0
        w = hull_width(L, Bm, y, 0.7, 0.55)
        P.append(cyl(0.7, 0.06, loc=(sx * (w + 0.05), y, -0.5), rot=(0, 90, 0), color="paint_white", segs=16))
        P.append(cyl(0.35, 0.07, loc=(sx * (w + 0.08), y, -0.5), rot=(0, 90, 0), color="chn_ink_smudge", segs=12))
    P.append(box((0.3, 2.4, 4.0), loc=(0, -L / 2 - 0.6, -1.4), color="wood_dark", bevel=0.05))
    for y in (-L / 2 + 0.6, -L / 2 + 7.4):
        P.append(lathe([(0.0, 0.0), (0.3, 0.1), (0.35, 0.5), (0.25, 0.8), (0.0, 0.85)], loc=(Bm * 0.3, y, 3.2),
                       color="cloth_red", segs=10))
    K.export_asset(P, "Forgotten_Pirate_Junk", cat("Ching_Shih"), origin="bottom",
                   notes="Forgotten pirate junk (~34 studs) answering the red flag: three battened ink-stained paper "
                         "sails, stern castle, painted bow eyes. Scale x1.6-2 for the armada's giant flagship.",
                   roblox="Ship model for the cannon battles; mount Ship_Cannon on the deck.")


def forgotten_pirate_captain():
    B = Body(H=6.3, sex="m", build=1.05, arm_out=14)
    s = B.s
    set_arm(B, "Right", (-0.9 * s, -0.1 * s, 3.55 * s), (-0.8 * s, -0.55 * s, 3.05 * s))
    skin = "chn_paper_ash"
    hp = forgotten(B, skin)
    hp.append(_grid_mesh(B, lambda u: smoothstep((u[2] - 0.12) / 0.1), 1.1, "chn_flag_red", "wrap", segs=30, rings=20,
                         inner=0.97))
    hp.append(tube([B.head_c + Vector((0.1 * s, 0.3 * s, 0.15 * s)), B.head_c + Vector((0.18 * s, 0.45 * s, -0.2 * s)),
                    B.head_c + Vector((0.2 * s, 0.45 * s, -0.6 * s))], 0.05 * s, color="chn_flag_red", smooth=2, segs=6,
                   flat=0.4))
    hat = lathe([(0.0, 0.3 * s), (0.65 * s, 0.0), (0.68 * s, -0.03 * s), (0.0, 0.2 * s)],
                loc=B.head_c + Vector((0, 0, 0.3 * s)), color="chn_straw", segs=24)
    hp.append(hat)
    P = list(hp)
    P += torso(B, "cloth_black", fit=1.06, collar=True)
    P += sleeves(B, "cloth_black", "long", fit=1.3)
    P.append(skirt(B, "chn_lamp_coat", z_top=B.waist_z, z_bot=1.3 * s, top_r=0.56 * s, flare=1.35, front_open=18,
                   ragged=0.15 * s, seed=3))
    P += torso(B, "chn_lamp_coat", fit=1.14, collar=False, z0=B.waist_z - 0.1 * s)
    P.append(torus(0.58 * s, 0.09 * s, loc=(0, 0, B.waist_z - 0.05 * s), color="chn_flag_red", seg=26, seg2=6,
                   scale=(1.0, 0.64, 1.0)))
    P.append(tube([(0.3 * s, -0.36 * s, B.waist_z - 0.05 * s), (0.36 * s, -0.4 * s, B.waist_z - 0.6 * s)], 0.06 * s,
                  color="chn_flag_red", smooth=2, segs=6, flat=0.4))
    P += trousers(B, "cloth_grey", fit=1.1, tuck=True)
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.6 * s)
    lh = hand(B, "Left", skin, grip=0.3)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    dao = sword_simple(3.4, curve=0.35, color="steel", guard="brass", grip="cloth_red", grip_len=0.8, width=0.18)
    xf(dao, rotm(-70, 0, 0))
    xf(dao, Matrix.Translation(grip_point(B, "Right")))
    P += dao
    export_human(B, P, "Forgotten_Pirate_Captain", cat("Ching_Shih"), head_parts=hp, rhand=rh + dao, lhand=lh,
                 notes="One of the three Forgotten captains duelled on their own decks: red head wrap under a straw hat, "
                       "dark coat, red sash, curved dao.")


# ================================================================================================
# TOMOE GOZEN - Worth a Thousand
# ================================================================================================
def grove_shrine():
    P = [box((3.6, 3.0, 0.8), loc=(0, 0, 0.4), color="stone", bevel=0.08),
         box((2.6, 2.2, 0.6), loc=(0, 0, 1.1), color="stone", bevel=0.06),
         box((2.0, 1.6, 2.0), loc=(0, 0.1, 2.4), color="wood", bevel=0.04)]
    for sx in (-1, 1):
        roof = box((1.5, 2.6, 0.12), color="chn_lacquer", bevel=0.02)
        move(roof, rot=(0, sx * 32, 0), loc=(sx * 0.62, 0.1, 3.85))
        P.append(roof)
        P.append(box((0.12, 0.12, 2.2), loc=(sx * 0.95, -0.7, 2.5), color="wood_dark"))
    P.append(box((0.2, 2.7, 0.2), loc=(0, 0.1, 4.28), color="chn_lacquer"))
    P.append(box((1.6, 0.06, 1.5), loc=(0, -0.72, 2.45), color="wood_dark"))
    P.append(tube([(-1.1, -0.85, 3.3), (0, -0.95, 3.15), (1.1, -0.85, 3.3)], 0.08, color="chn_straw", smooth=3,
                  segs=8))
    for x in (-0.6, 0.0, 0.6):
        z = sheet(0.15, 0.45, nx=1, ny=3, thickness=0.01, color="paper",
                  shape=lambda u, v: (0.0, 0.0, 0.08 * math.sin(v * 6)))
        move(z, loc=(x, -0.93, 3.15))
        P.append(z)
    P.append(box((3.0, 1.0, 0.12), loc=(0, -1.25, 1.45), color="wood", bevel=0.02))
    for sx in (-1, 1):
        P.append(box((0.12, 0.12, 0.6), loc=(sx * 1.35, -1.25, 1.15), color="wood_dark"))
    # the broken naginata laid on the offering shelf
    P.append(tube([(-1.45, -1.25, 1.58), (0.2, -1.2, 1.6)], 0.06, color="chn_lacquer", segs=8))
    P.append(tube([(0.35, -1.3, 1.6), (0.7, -1.45, 1.6)], 0.06, color="chn_lacquer", segs=8))
    P.append(cyl(0.08, 0.15, loc=(0.75, -1.47, 1.6), rot=(0, 90, -20), color="brass", segs=8))
    bl = blade([(0.0, -0.08), (0.9, -0.12), (1.5, 0.0), (1.4, 0.09), (0.0, 0.07)], thickness=0.05, color="steel",
               flat=0.4, spine=lambda x: 0.05 + 0.1 * (x / 1.5) ** 2)
    move(bl, rot=(0, 0, -20), loc=(0.8, -1.5, 1.6))
    P.append(bl)
    for x in (-1.4, 1.4):
        P.append(lathe([(0.0, 0.0), (0.3, 0.0), (0.25, 0.4), (0.35, 0.5), (0.0, 0.55)], loc=(x, -1.9, 0.8),
                       color="stone_dark", segs=8))
    K.export_asset(P, "Grove_Shrine", cat("Tomoe_Gozen"), origin="bottom",
                   notes="Trigger: the small wooden shrine in the grove of tall straight trees, with a broken naginata "
                         "laid on its offering shelf (~4.4 studs tall).",
                   roblox="Anchored. The grove itself (trees) is environment; this is the shrine at its centre.")


def _samurai(name, H, mask, weapon, notes):
    B = Body(H=H, sex="m", build=1.3, arm_out=16)
    s = B.s
    set_arm(B, "Right", (-0.95 * s, -0.1 * s, 3.55 * s), (-0.85 * s, -0.55 * s, 3.05 * s))
    skin = "chn_paper_dark"
    hp = forgotten(B, skin)
    hp += helm(B, "chn_lacquer", "kabuto")
    if mask:
        mk = _grid_mesh(B, lambda u: smoothstep((-u[1] - 0.25) / 0.15) * smoothstep((0.3 - u[2]) / 0.1), 1.08,
                        "chn_oni_red", "mask", segs=32, rings=22, inner=0.98)
        hp.append(mk)
        for sx in (-1, 1):
            hp.append(tube([B.head_c + Vector((sx * 0.2 * s, -0.15 * s, 0.35 * s)),
                            B.head_c + Vector((sx * 0.45 * s, -0.25 * s, 0.75 * s)),
                            B.head_c + Vector((sx * 0.4 * s, -0.2 * s, 1.05 * s))], [0.07 * s, 0.05 * s, 0.0],
                           color="bone", smooth=3, segs=8))
            hp.append(cone(0.03 * s, 0.12 * s, loc=B.head_c + Vector((sx * 0.1 * s, -0.36 * s, -0.25 * s)),
                           rot=(0, 0, 0), color="tooth", segs=6))
            hp.append(ico(0.03 * s, loc=B.head_c + Vector((sx * 0.11 * s, -0.33 * s, 0.06 * s)), color="glow_ember",
                          subdiv=1))
    else:
        hp.append(_grid_mesh(B, lambda u: smoothstep((-u[1] - 0.3) / 0.15) * smoothstep((-0.25 - u[2]) / 0.1), 1.07,
                             "chn_lacquer", "menpo", segs=30, rings=20, inner=0.98))
        hp.append(slab([(-0.25 * s, 0), (0.25 * s, 0), (0.0, 0.45 * s)], 0.03 * s, color="chn_gold_leaf",
                       loc=B.head_c + Vector((0, -0.36 * s, 0.45 * s)), rot=(90, 0, 0)))
    P = list(hp)
    P += torso(B, "chn_robe_red", fit=1.05, collar=False)
    P += cuirass(B, "chn_lacquer", fit=1.2, z_bot=B.waist_z - 0.2 * s, rim="chn_gold_leaf")
    for row in range(5):
        P.append(torus(0.62 * s * (1 + 0.04 * row), 0.02 * s, loc=(0, -0.01 * s, B.waist_z + row * 0.2 * s),
                       color="chn_robe_red", seg=28, seg2=4, scale=(1.0, 0.62, 1.0)))
    for side in ("Left", "Right"):
        j = B.L[side]
        sd = box((0.7 * s, 0.06 * s, 0.85 * s), color="chn_lacquer", bevel=0.02 * s)
        move(sd, rot=(0, j["sx"] * 18, 90), loc=j["shoulder"] + Vector((j["sx"] * 0.25 * s, 0, -0.25 * s)))
        P.append(sd)
        for k in range(3):
            P.append(box((0.72 * s, 0.07 * s, 0.025 * s), loc=j["shoulder"] + Vector((j["sx"] * 0.25 * s, 0,
                                                                                     (-0.0 - 0.25 * k) * s)),
                         rot=(0, j["sx"] * 18, 90), color="chn_robe_red"))
    P += sleeves(B, "chn_robe_red", "long", fit=1.25)
    P += plate_skirt(B, "chn_lacquer", B.waist_z - 0.2 * s, 1.9 * s, n=8, r=0.62, width=0.42)
    P += trousers(B, "chn_robe_red", fit=1.25, tuck=True, flare=1.2)
    P += greaves(B, "chn_lacquer")
    for side in ("Left", "Right"):
        P += shoe(B, side, "chn_straw", sole="wood_dark")
    lh = hand(B, "Left", skin, grip=0.4, glove="leather_dark")
    rh = hand(B, "Right", skin, grip=1.0, glove="leather_dark")
    P += lh + rh
    g = grip_point(B, "Right")
    if weapon == "kanabo":
        w = [lathe([(0.0, -0.6 * s), (0.08 * s, -0.6 * s), (0.07 * s, 0.2 * s), (0.2 * s, 0.6 * s),
                    (0.24 * s, 2.4 * s), (0.12 * s, 2.6 * s), (0.0, 2.62 * s)], color="iron", segs=8)]
        rnd = random.Random(2)
        for k in range(30):
            z = rnd.uniform(0.7, 2.35) * s
            a = rnd.uniform(0, 2 * math.pi)
            w.append(cone(0.05 * s, 0.14 * s, loc=(math.cos(a) * 0.23 * s, math.sin(a) * 0.23 * s, z),
                          rot=(0, 90, math.degrees(a)), color="steel", segs=5))
            w[-1].data.transform(Matrix.Identity(4))
        xf(w, rotm(-35, 0, 0))
    else:
        w = sword_simple(5.6 if H > 9 else 3.8, curve=0.3, color="steel", guard="iron", grip="cloth_black",
                         grip_len=1.2, width=0.2)
        xf(w, rotm(-60, 0, 0))
    xf(w, Matrix.Translation(g))
    P += w
    export_human(B, P, name, cat("Tomoe_Gozen"), head_parts=hp, rhand=rh + w, lhand=lh, notes=notes)


def forgotten_giant_champion():
    _samurai("Forgotten_Giant_Champion", 11.0, False, "tachi",
             "The Forgotten champion twice your size (~11 studs): lacquered o-yoroi, kabuto with gold crest, menpo, "
             "great curved tachi.")


def forgotten_demon_general():
    _samurai("Forgotten_Demon_General", 8.4, True, "kanabo",
             "Final trial: the Forgotten demon general amid a thousand soldiers (~9 studs with horns): oni mask with "
             "horns and ember eyes, lacquered armour, studded iron kanabo.")


BUILDERS = [
    ("Long_Meeting_Table", long_meeting_table), ("Mansion_Chair", mansion_chair),
    ("Faceless_Governor", faceless_governor),
    ("Ox_Cart", ox_cart), ("Gordian_Cable_Knot", gordian_cable_knot), ("Scythed_Chariot", scythed_chariot),
    ("Forgotten_Emperor", forgotten_emperor),
    ("Rolled_Carpet", rolled_carpet), ("Royal_Barge", royal_barge), ("Giant_Asp", giant_asp),
    ("Queens_Echo", queens_echo),
    ("Poisoned_Cake_Table", poisoned_cake_table), ("Forgotten_Mystic", forgotten_mystic),
    ("Stage_Spotlight", stage_spotlight), ("Stage_Handcuffs", stage_handcuffs),
    ("Water_Torture_Cell", water_torture_cell), ("Forgotten_Spirit_Medium", forgotten_spirit_medium),
    ("Notebook_and_Stand", notebook_and_stand), ("Scrap_Ornithopter", scrap_ornithopter),
    ("Scrap_Armored_Cart", scrap_armored_cart), ("Scrap_Giant_Crossbow", scrap_giant_crossbow),
    ("Mechanical_Lion", mechanical_lion),
    ("Rooftop_Telescope", rooftop_telescope), ("Clockwork_Orrery", clockwork_orrery),
    ("Forgotten_Judge", forgotten_judge),
    ("Analytical_Engine", analytical_engine), ("Gear_Wall_Puzzle", gear_wall_puzzle),
    ("Brass_Automaton", brass_automaton),
    ("Caravan_Post", caravan_post), ("Library_Manuscripts", library_manuscripts),
    ("Forgotten_Beggar", forgotten_beggar), ("The_Price", the_price),
    ("Red_Flag_Broken_Mast", red_flag_broken_mast), ("Ship_Cannon", ship_cannon),
    ("Forgotten_Pirate_Junk", forgotten_pirate_junk), ("Forgotten_Pirate_Captain", forgotten_pirate_captain),
    ("Grove_Shrine", grove_shrine), ("Forgotten_Giant_Champion", forgotten_giant_champion),
    ("Forgotten_Demon_General", forgotten_demon_general),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
