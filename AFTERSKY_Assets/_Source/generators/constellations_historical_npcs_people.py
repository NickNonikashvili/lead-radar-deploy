"""AFTERSKY - rigged human NPCs (R15 bone names).  Category: NPCs
Kindle: Two-Hands Ozzie (Forge welder), Lamplighters (male + female), the noodle stall cook, the Collector
(Star Shop keeper). Story characters met in person: Wren (final mission, a figure 'made more of light than of
body') and the Cantor (Rust Choir leader, a Stray who sings; also fought on Choir Nights).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/constellations_historical_npcs_people.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from constellations_historical_npcs_lib import *          # noqa
from constellations_historical_npcs_lib import _grid_mesh, _head_deform
from mathutils import Vector

CAT = "NPCs"


def apron(B, color, top_z, bot_z, width, strap=None, fit=1.0, depth=None):
    """Closed (box-based) apron panel in front of the body, gently curved round the sides."""
    s = B.s
    yf = -(depth if depth is not None else 0.33 * s * fit)
    h = top_z - bot_z
    a = box((width, 0.035 * s, h), loc=(0, 0, -h / 2), color=color)
    subdivide(a, 8)
    for v in a.data.vertices:
        u = v.co.x / (width / 2)
        t = -v.co.z / h
        v.co.y += 0.09 * s * u * u - 0.07 * s * t + 0.012 * s * math.sin(u * 4 + t * 3) * t
        v.co.x *= 1 + 0.12 * t
    a["ak_nobevel"] = True
    a["ak_hard"] = False
    move(a, loc=(0, yf, top_z))
    P = [a]
    if strap:
        P.append(tube([(-width * 0.38, yf + 0.02 * s, top_z), (-0.17 * s, -0.05 * s, 4.66 * s),
                       (0, 0.12 * s, 4.8 * s), (0.17 * s, -0.05 * s, 4.66 * s), (width * 0.38, yf + 0.02 * s, top_z)],
                      0.025 * s, color=strap, smooth=3, segs=6, flat=0.4))
    return P


def peaked_cap(B, color, band="leather_dark", badge="brass", tilt=0.0):
    s = B.s
    c = B.head_c + Vector((0, 0.0, 0.2 * s))
    rx, ry = B.head_r.x * 1.12, B.head_r.y * 1.08
    crown = loft([(c.z, rx, ry), (c.z + 0.12 * s, rx * 1.04, ry * 1.03), (c.z + 0.26 * s, rx * 1.1, ry * 1.08,
                                                                           0.02 * s),
                  (c.z + 0.31 * s, rx * 0.95, ry * 0.95, 0.02 * s), (c.z + 0.33 * s, 0.0, 0.0, 0.02 * s)],
                 color, segs=26, name="cap")
    P = [crown, loft([(c.z - 0.01 * s, rx * 1.01, ry * 1.01), (c.z + 0.09 * s, rx * 1.01, ry * 1.01)], band, segs=26)]
    vis = slab([(-0.24 * s, 0.0), (0.24 * s, 0.0), (0.2 * s, -0.16 * s), (0.0, -0.21 * s), (-0.2 * s, -0.16 * s)],
               0.025 * s, color=band)
    move(vis, rot=(-14, 0, 0), loc=(0, c.y - ry + 0.02 * s, c.z + 0.01 * s))
    P.append(vis)
    if badge:
        P.append(cyl(0.045 * s, 0.02 * s, loc=(0, c.y - ry * 1.04 - 0.01 * s, c.z + 0.17 * s), rot=(90, 0, 0),
                     color=badge, segs=12))
    if tilt:
        for o in P:
            move(o, loc=-B.head_c); move(o, rot=(0, tilt, 0)); move(o, loc=B.head_c)
    return P


def long_coat(B, color, length_z=None, fit=1.12, collar_up=True, button_col="brass", lapel=True, open_deg=9):
    s = B.s
    P = torso(B, color, fit=fit, collar=False)
    P += sleeves(B, color, "long", fit=1.12, cuff=color)
    P.append(skirt(B, color, z_top=B.waist_z + 0.05 * s, z_bot=length_z or 1.45 * s,
                   top_r=(0.5 if B.sex == "f" else 0.53) * s * fit, flare=1.32, ry=0.64, front_open=open_deg))
    if collar_up:
        P.append(loft([(4.55 * s, 0.24 * s, 0.2 * s, 0.03 * s), (4.85 * s, 0.22 * s, 0.19 * s, 0.04 * s),
                       (4.95 * s, 0.235 * s, 0.205 * s, 0.045 * s)], color, segs=22, caps=False))
    if lapel:
        for sx in (-1, 1):
            lp = slab([(0, 0), (sx * 0.2 * s, -0.05 * s), (sx * 0.12 * s, -0.55 * s), (0, -0.62 * s)], 0.03 * s,
                      color=color)
            move(lp, rot=(90, 0, 0))
            move(lp, rot=(-8, 0, 0), loc=(sx * 0.05 * s, -0.35 * s * fit, 4.48 * s))
            P.append(lp)
    if button_col:
        P += buttons([(0.0, -0.37 * s * fit + 0.0, z * s) for z in (3.55, 3.85, 4.15)], color=button_col,
                     r=0.04 * s)
    return P


def lantern_pendant(B, chain_col="brass"):
    s = B.s
    c = Vector((0.12 * s, -0.4 * s, 3.92 * s))
    P = [tube([(-0.16 * s, -0.17 * s, 4.62 * s), (0.0, -0.36 * s, 4.25 * s), c + Vector((0, 0, 0.14 * s))],
              0.012 * s, color=chain_col, smooth=3, segs=6),
         lathe([(0.0, -0.1 * s), (0.06 * s, -0.1 * s), (0.065 * s, -0.08 * s), (0.065 * s, 0.07 * s),
                (0.04 * s, 0.1 * s), (0.015 * s, 0.13 * s), (0.0, 0.14 * s)], loc=c, color=chain_col, segs=12)]
    P.append(cyl(0.05 * s, 0.13 * s, loc=c, color="glow_lantern", segs=10))
    for a in range(4):
        P.append(box((0.012 * s, 0.012 * s, 0.17 * s), loc=c + Vector((math.cos(a * 1.571 + 0.78) * 0.064 * s,
                                                                         math.sin(a * 1.571 + 0.78) * 0.064 * s, 0)),
                     color=chain_col))
    return P


def lamplighter_pole(B, side="Right"):
    s = B.s
    g = grip_point(B, side)
    x, y = g.x, g.y
    P = [cyl(0.045 * s, 6.9 * s, loc=(x, y, 3.55 * s), color="wood_dark", segs=10),
         cyl(0.055 * s, 0.25 * s, loc=(x, y, 0.2 * s), color="brass", segs=10),
         cyl(0.05 * s, 0.3 * s, loc=(x, y, 6.95 * s), color="brass", segs=10)]
    # hook for the lamp door + wick cage
    P.append(tube([(x, y, 7.05 * s), (x, y, 7.4 * s), (x + 0.12 * s, y, 7.52 * s), (x + 0.2 * s, y, 7.42 * s),
                   (x + 0.17 * s, y, 7.3 * s)], 0.02 * s, color="iron", smooth=3, segs=6))
    P.append(lathe([(0.0, 7.05 * s), (0.06 * s, 7.06 * s), (0.07 * s, 7.15 * s), (0.04 * s, 7.22 * s)], loc=(x - 0.1 * s,
                                                                                                    y, 0),
                   color="brass", segs=10))
    P.append(tube([(x, y, 6.95 * s), (x - 0.1 * s, y, 7.05 * s)], 0.018 * s, color="brass", segs=6))
    P.append(cone(0.03 * s, 0.1 * s, loc=(x - 0.1 * s, y, 7.27 * s), color="glow_fire", segs=8))
    return P


def hand_lantern(B, side="Left"):
    s = B.s
    g = grip_point(B, side)
    c = g + Vector((0, 0, -0.45 * s))
    P = [torus(0.1 * s, 0.015 * s, loc=g + Vector((0, 0, -0.05 * s)), rot=(90, 0, 0), color="iron", arc=180, seg=12,
               seg2=5)]
    P.append(rod(g + Vector((0, 0, -0.05 * s)), c + Vector((0, 0, 0.2 * s)), 0.012 * s, "iron"))
    P.append(lathe([(0.0, -0.22 * s), (0.13 * s, -0.22 * s), (0.13 * s, -0.17 * s), (0.11 * s, -0.15 * s),
                    (0.11 * s, 0.1 * s), (0.13 * s, 0.12 * s), (0.08 * s, 0.2 * s), (0.0, 0.22 * s)], loc=c,
                   color="iron", segs=8))
    P.append(cyl(0.1 * s, 0.24 * s, loc=c + Vector((0, 0, -0.02 * s)), color="glass_amber", segs=8))
    P.append(ico(0.05 * s, loc=c + Vector((0, 0, -0.03 * s)), color="glow_lantern", subdiv=2))
    return P


def forge_hammer(B, side="Right"):
    s = B.s
    g = grip_point(B, side)
    j = B.L[side]
    P = [cyl(0.04 * s, 1.05 * s, loc=g + Vector((0, -0.0, -0.25 * s)), color="wood", segs=10)]
    hc = g + Vector((0, 0, -0.75 * s))
    P.append(box((0.13 * s, 0.38 * s, 0.13 * s), loc=hc, color="steel_dark", bevel=0.015 * s))
    P.append(box((0.15 * s, 0.07 * s, 0.15 * s), loc=hc + Vector((0, -0.2 * s, 0)), color="steel", bevel=0.01 * s))
    return P


def ladle(B, side="Right"):
    s = B.s
    g = grip_point(B, side)
    P = [tube([g + Vector((0, 0, 0.25 * s)), g + Vector((0, -0.02 * s, -0.4 * s)), g + Vector((0, -0.12 * s, -0.75 * s))],
              0.025 * s, color="steel_light", smooth=2, segs=8)]
    bowl = sphere(0.14 * s, loc=g + Vector((0, -0.2 * s, -0.82 * s)), color="steel_light", segs=14, rings=8,
                  scale=(1, 1, 0.6))
    P.append(bowl)
    return P


# ================================================================================================
def two_hands_ozzie():
    B = Body(H=5.6, sex="f", build=1.3, arm_out=13)
    s = B.s
    skin = "chn_skin_brown"
    hp = head(B, skin, hair="bun", hair_col="chn_hair_dark", jaw=1.05)
    # welding goggles pushed up on the forehead + strap
    gc = B.head_c + Vector((0, -0.22 * s, 0.24 * s))
    gog = []
    for sx in (-1, 1):
        gog.append(cyl(0.075 * s, 0.07 * s, loc=gc + Vector((sx * 0.1 * s, -0.035 * s, 0)), rot=(70, 0, 0),
                       color="brass", segs=14))
        gog.append(cyl(0.06 * s, 0.075 * s, loc=gc + Vector((sx * 0.1 * s, -0.045 * s, 0.005 * s)), rot=(70, 0, 0),
                       color="glass_green", segs=14))
    gog.append(torus(B.head_r.x * 1.1, 0.025 * s, loc=B.head_c + Vector((0, 0.0, 0.22 * s)), rot=(-12, 0, 0),
                     color="rubber", seg=28, seg2=5, scale=(1.0, B.head_r.y / B.head_r.x * 1.02, 1.0)))
    hp += gog
    P = list(hp)
    P += torso(B, "chn_coverall", fit=1.06, collar=True)
    P += sleeves(B, "chn_coverall", "rolled", fit=1.05)
    P += arms_bare(B, skin)
    P += trousers(B, "chn_coverall", fit=1.08, tuck=True)
    P += belt(B, "leather", "steel", r=0.53 * s)
    # heavy welding gauntlets (Two-Hands)
    lh = hand(B, "Left", skin, glove="leather", grip=0.2)
    rh = hand(B, "Right", skin, glove="leather", grip=1.0)
    for side in ("Left", "Right"):
        j = B.L[side]
        dd = (j["wrist"] - j["elbow"]).normalized()
        g = lathe([(0.1 * s, -0.32 * s), (0.135 * s, -0.3 * s), (0.12 * s, -0.05 * s), (0.085 * s, 0.03 * s)],
                  color="leather", segs=14)
        g.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(g, loc=j["wrist"])
        t = torus(0.13 * s, 0.015 * s, color="leather_dark", seg=14, seg2=4)
        t.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(t, loc=j["wrist"] - dd * 0.25 * s)
        (lh if side == "Left" else rh).extend([g, t])
    P += lh + rh
    # leather welding apron with neck strap, scorched
    P += apron(B, "chn_apron", 4.2 * s, 1.75 * s, 0.9 * s, strap="leather_dark", depth=0.49 * s)
    P += [sphere(0.06 * s, loc=(x * s, -0.43 * s, z * s), color="soot", segs=8, rings=5, scale=(1.4, 0.3, 1))
          for x, z in ((-0.2, 3.1), (0.25, 2.6), (0.05, 2.2))]
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.45 * s)
    hammer = forge_hammer(B, "Right")
    P += hammer
    # tongs hanging from the belt
    tg = [tube([(0.5 * s, -0.2 * s, 3.3 * s), (0.56 * s, -0.24 * s, 2.6 * s), (0.6 * s, -0.25 * s, 2.3 * s)],
               0.018 * s, color="iron", smooth=2, segs=6),
          tube([(0.53 * s, -0.16 * s, 3.3 * s), (0.6 * s, -0.18 * s, 2.6 * s), (0.66 * s, -0.17 * s, 2.32 * s)],
               0.018 * s, color="iron", smooth=2, segs=6)]
    P += tg
    export_human(B, P, "Two_Hands_Ozzie", CAT, head_parts=hp, rhand=rh + hammer, view=(0.75, -1.3, 0.45),
                 lhand=lh, notes="Kindle Forge keeper: a Stray who was a welder. ~5.6 studs, R15 bones. Welding goggles"
                                 " on the brow, leather apron and gauntlets, forging hammer in the right hand.")


def _lamplighter(name, sex):
    f = sex == "f"
    B = Body(H=5.45 if f else 5.85, sex=sex, build=0.95 if f else 1.05)
    s = B.s
    skin = "chn_skin_fair" if not f else "chn_skin_olive"
    hp = head(B, skin, hair="bun" if f else "short", hair_col="chn_hair_red" if f else "chn_hair_brown",
              beard=None if f else "stache", jaw=0.95 if f else 1.05)
    if not f:
        hp = [o for o in hp]
    hp += peaked_cap(B, "chn_lamp_coat", band="leather_dark", badge="brass")
    P = list(hp)
    coat = "chn_lamp_coat2" if f else "chn_lamp_coat"
    P += long_coat(B, coat, length_z=(1.25 if f else 1.4) * s, fit=1.1)
    P += trousers(B, "cloth_black" if not f else "chn_wool_grey", fit=1.0, tuck=True)
    P += belt(B, "leather_dark", "brass", z=B.waist_z - 0.02 * s, r=0.58 * s)
    # scarf
    P.append(torus(0.2 * s, 0.07 * s, loc=(0, -0.02 * s, 4.68 * s), rot=(-15, 0, 0), color="chn_wool_cream", seg=20,
                   seg2=8, scale=(1.05, 0.95, 1.0)))
    P.append(tube([(0.12 * s, -0.25 * s, 4.6 * s), (0.17 * s, -0.4 * s, 4.2 * s), (0.2 * s, -0.42 * s, 3.75 * s)],
                  [0.07 * s, 0.07 * s, 0.065 * s], color="chn_wool_cream", smooth=2, segs=8, flat=0.35))
    P += lantern_pendant(B)
    lh = hand(B, "Left", skin, grip=1.0 if f else 0.15, glove="leather_dark")
    rh = hand(B, "Right", skin, grip=1.0, glove="leather_dark")
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark", boot=0.55 * s)
    pole = lamplighter_pole(B, "Right")
    P += pole
    extra_l = []
    if f:
        extra_l = hand_lantern(B, "Left")
        P += extra_l
    else:
        # the Ledger strapped at the hip
        led = [box((0.36 * s, 0.1 * s, 0.48 * s), loc=(-0.62 * s, -0.05 * s, 3.0 * s), rot=(0, 0, 8),
                   color="leather_dark", bevel=0.02 * s),
               box((0.33 * s, 0.09 * s, 0.45 * s), loc=(-0.625 * s, -0.04 * s, 3.0 * s), rot=(0, 0, 8), color="paper",
                   bevel=0.005 * s)]
        P += led
        P.append(tube([(-0.62 * s, -0.12 * s, 3.25 * s), (-0.5 * s, -0.3 * s, 3.4 * s), (-0.3 * s, -0.36 * s,
                                                                                         3.36 * s)],
                      0.02 * s, color="leather", smooth=2, segs=6))
    export_human(B, P, name, CAT, head_parts=hp, rhand=rh + pole, lhand=lh + extra_l, view=(0.75, -1.3, 0.45),
                 notes=f"Lamplighter ({'female' if f else 'male'}), keeper of the Lantern and the Ledger. Wears the "
                       "Lamplighter's Cap, long coat and Lantern Pendant; carries a lamplighter's pole"
                       + (" and a hand lantern." if f else " with the Ledger at the hip."))


def lamplighter_male():
    _lamplighter("Lamplighter_Male", "m")


def lamplighter_female():
    _lamplighter("Lamplighter_Female", "f")


def noodle_stall_cook():
    B = Body(H=5.65, sex="m", build=1.45, arm_out=15)
    s = B.s
    skin = "chn_skin_olive"
    hp = head(B, skin, hair="crop", hair_col="chn_hair_black", beard="stubble", jaw=1.12, chin=0.8)
    # rolled towel headband
    hp.append(torus(B.head_r.x * 1.08, 0.045 * s, loc=B.head_c + Vector((0, 0.01 * s, 0.17 * s)), rot=(-8, 0, 0),
                    color="cloth_white", seg=28, seg2=7, scale=(1.0, B.head_r.y / B.head_r.x * 1.03, 1.0)))
    hp.append(tube([B.head_c + Vector((0.05 * s, 0.3 * s, 0.18 * s)), B.head_c + Vector((0.12 * s, 0.4 * s, 0.1 * s)),
                    B.head_c + Vector((0.16 * s, 0.42 * s, -0.02 * s))], 0.035 * s, color="cloth_white", smooth=2,
                   segs=6, flat=0.5))
    P = list(hp)
    P += torso(B, "chn_linen", fit=1.05, belly=1.4, collar=True)
    P += sleeves(B, "chn_linen", "rolled", fit=1.15)
    P += arms_bare(B, skin)
    P += trousers(B, "cloth_brown", fit=1.1)
    # long canvas apron tied at the waist + chest bib
    P += apron(B, "canvas", 4.05 * s, 1.1 * s, 1.08 * s, strap="canvas", depth=0.62 * s)
    P.append(torus(0.6 * s, 0.03 * s, loc=(0, -0.03 * s, B.waist_z), color="canvas", seg=28, seg2=4,
                   scale=(1.0, 0.7, 1.0)))
    P.append(tube([(0.05 * s, 0.42 * s, B.waist_z), (0.1 * s, 0.48 * s, B.waist_z - 0.3 * s),
                   (0.08 * s, 0.46 * s, B.waist_z - 0.6 * s)], 0.03 * s, color="canvas", smooth=2, segs=5, flat=0.4))
    # small towel tucked at the hip
    tw = sheet(0.3 * s, 0.55 * s, nx=4, ny=6, thickness=0.02 * s, color="cloth_white",
               shape=lambda u, v: (0, 0.03 * math.sin(u * 3.1), 0))
    move(tw, rot=(0, 0, 80), loc=(0.62 * s, -0.12 * s, B.waist_z + 0.05 * s))
    P.append(tw)
    lh = hand(B, "Left", skin, grip=0.1)
    rh = hand(B, "Right", skin, grip=1.0)
    P += lh + rh
    ld = ladle(B, "Right")
    P += ld
    for side in ("Left", "Right"):
        P += shoe(B, side, "wood_dark", boot=0.0, sole="wood_dark")
    export_human(B, P, "Noodle_Stall_Cook", CAT, head_parts=hp, rhand=rh + ld, lhand=lh,
                 notes="Kindle's noodle stall cook ('the guy at the noodle stand'). Towel headband, canvas apron, "
                       "ladle in the right hand. Sells fried tofu and millet dumplings (mission ingredients).")


def the_collector():
    B = Body(H=5.75, sex="m", build=0.85, arm_out=12)
    s = B.s
    skin = "chn_skin_weather"
    hp = head(B, skin, hair="receding", hair_col="chn_hair_grey", beard="goatee", jaw=0.92, nose=1.12,
              eye_col="chn_iris_grey")
    # wide-brim hat with a band of bottle caps
    hc = B.head_c + Vector((0, 0.01 * s, 0.2 * s))
    rx, ry = B.head_r.x * 1.1, B.head_r.y * 1.06
    hp.append(loft([(hc.z, rx, ry), (hc.z + 0.24 * s, rx * 1.0, ry * 0.98), (hc.z + 0.3 * s, rx * 0.8, ry * 0.75),
                    (hc.z + 0.31 * s, 0.0, 0.0)], "chn_wool_grey", segs=26))
    brim = cyl(0.62 * s, 0.03 * s, loc=hc + Vector((0, 0, 0.0)), color="chn_wool_grey", segs=32, scale=(1, 1.08, 1))
    bend(subdivide(brim, 2), "X", "Z", 0.0)
    hp.append(brim)
    for k in range(14):
        a = 2 * math.pi * k / 14
        p = hc + Vector((math.cos(a) * rx * 1.02, math.sin(a) * ry * 1.02, 0.07 * s))
        cc = cyl(0.035 * s, 0.015 * s, color=("chn_bottlecap", "chn_bottlecap2", "chn_bottlecap3")[k % 3], segs=12)
        cc.data.transform(Vector((math.cos(a), math.sin(a), 0)).to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(cc, loc=p)
        hp.append(cc)
    P = list(hp)
    coat = long_coat(B, "chn_lamp_coat2", length_z=1.0 * s, fit=1.1, collar_up=False, button_col=None, lapel=True)
    P += coat
    P += trousers(B, "cloth_grey", fit=1.0)
    # the coat stitched with bottle caps: scatter caps over the coat front, sleeves and tails
    rnd = random.Random(7)
    caps = []
    for k in range(70):
        z = rnd.uniform(1.15, 4.3) * s
        ang = rnd.uniform(-1.35, 1.35) + (math.pi if rnd.random() < 0.25 else 0.0)
        if abs(ang) < 0.12:
            ang += 0.2
        if z > B.waist_z:
            rr = 0.62 * s * 1.1 if z > B.chest_z - 0.2 * s else 0.5 * s * 1.1
            ryy = 0.33 * s * 1.1
        else:
            t = (B.waist_z - z) / (B.waist_z - 1.0 * s)
            rr = 0.53 * s * 1.1 * (1 + 0.32 * t ** 1.3)
            ryy = rr * 0.64
        n = Vector((math.sin(ang) / rr, -math.cos(ang) / ryy, 0)).normalized()
        p = Vector((math.sin(ang) * rr, -math.cos(ang) * ryy, z)) + n * 0.035 * s
        cc = cyl(0.045 * s, 0.018 * s, color=("chn_bottlecap", "chn_bottlecap2", "chn_bottlecap3")[k % 3], segs=9)
        cc.data.transform(n.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(cc, loc=p)
        cc["ak_nobevel"] = True
        caps.append(cc)
    P += caps
    # satchel across the body
    P.append(tube([(-0.3 * s, -0.3 * s, 4.45 * s), (0.1 * s, -0.42 * s, 3.8 * s), (0.5 * s, -0.3 * s, 3.1 * s)],
                  0.03 * s, color="leather", smooth=2, segs=6, flat=0.4))
    P.append(box((0.45 * s, 0.18 * s, 0.38 * s), loc=(0.7 * s, -0.05 * s, 2.95 * s), color="leather", bevel=0.04 * s))
    P.append(box((0.47 * s, 0.05 * s, 0.22 * s), loc=(0.7 * s, -0.15 * s, 3.04 * s), color="leather_dark",
                 bevel=0.02 * s))
    lh = hand(B, "Left", skin, glove="cloth_black", grip=0.2)
    rh = hand(B, "Right", skin, grip=0.6)
    P += lh + rh
    # a single star shard held up in the right hand (a Star Shop curio)
    shard = [ico(0.06 * s, loc=grip_point(B, "Right") + Vector((0, -0.08 * s, 0.02 * s)), color="glow_stardust",
                 subdiv=1, scale=(0.7, 0.7, 1.4))]
    P += shard
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather", boot=0.2 * s)
    export_human(B, P, "The_Collector", CAT, head_parts=hp, rhand=rh + shard, lhand=lh,
                 notes="Star Shop keeper: a long-time Stray in a coat stitched with bottle caps. Wide hat with a "
                       "bottle-cap band, satchel, a star shard curio in hand.")


def wren():
    B = Body(H=5.45, sex="f", build=0.72, arm_out=10)
    s = B.s
    skin = "chn_skin_fair"
    hp = head(B, skin, hair="messy", hair_col="chn_hair_brown", jaw=0.95, chin=0.9, eye_col="chn_iris_grey")
    P = list(hp)
    P += torso(B, "chn_linen", fit=0.95, chest=0.9, collar=True)
    # oversized cardigan: open, long, slightly lower than the hips
    cg = torso(B, "chn_cardigan", fit=1.12, collar=False, z0=B.pelvis_z - 0.5 * s)
    P += cg
    P += sleeves(B, "chn_cardigan", "long", fit=1.12, cuff="chn_cardigan")
    P.append(skirt(B, "chn_cardigan", z_top=B.waist_z - 0.3 * s, z_bot=2.25 * s, top_r=0.54 * s, flare=1.12, ry=0.64,
                   front_open=14))
    P += trousers(B, "chn_denim", fit=0.95)
    # lanyard + blank ID badge (night-shift archivist)
    P.append(tube([(-0.13 * s, -0.12 * s, 4.66 * s), (-0.08 * s, -0.36 * s, 4.1 * s), (0.0, -0.37 * s, 3.85 * s),
                   (0.08 * s, -0.36 * s, 4.1 * s), (0.13 * s, -0.12 * s, 4.66 * s)], 0.012 * s, color="cloth_blue",
                  smooth=2, segs=5))
    P.append(box((0.2 * s, 0.02 * s, 0.28 * s), loc=(0.0, -0.39 * s, 3.7 * s), color="plastic_white", bevel=0.01 * s))
    P.append(box((0.08 * s, 0.025 * s, 0.09 * s), loc=(-0.04 * s, -0.4 * s, 3.74 * s), color="glass_dark"))
    lh = hand(B, "Left", skin, grip=0.15)
    rh = hand(B, "Right", skin, grip=0.15)
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "plastic_grey", boot=0.0, sole="rubber")
    # 'made more of light than of body': Engine leads at the nape and wrists, light leaking at the edges
    glow = []
    nape = B.head_c + Vector((0, 0.24 * s, -0.42 * s))
    glow.append(tube([nape, nape + Vector((0, 0.25 * s, -0.25 * s)), nape + Vector((0.05 * s, 0.35 * s, -0.9 * s)),
                      nape + Vector((0.12 * s, 0.32 * s, -1.6 * s))], [0.02 * s, 0.018 * s, 0.014 * s, 0.0],
                     color="glow_white", smooth=3, segs=6))
    for side in ("Left", "Right"):
        j = B.L[side]
        glow.append(torus(0.075 * s, 0.012 * s, color="glow_white", seg=14, seg2=4))
        dd = (j["wrist"] - j["elbow"]).normalized()
        glow[-1].data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(glow[-1], loc=j["wrist"] + dd * 0.02 * s)
    rnd = random.Random(11)
    motes = []
    for k in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        z = rnd.uniform(3.6, 5.9) * s
        r = rnd.uniform(0.45, 0.85) * s * (1.0 if z < 5.0 * s else 0.6)
        motes.append(ico(rnd.uniform(0.015, 0.04) * s, loc=(math.cos(a) * r, math.sin(a) * r * 0.8 + 0.05 * s, z),
                         color="glow_white", subdiv=1))
    glow += motes
    P += glow
    export_human(B, P, "Wren", CAT, head_parts=hp + motes, rhand=rh, lhand=lh,
                 notes="Wren, the Last Witness (final mission only): a thin 24-year-old night-shift archivist, written "
                       "without pronouns, so the design is deliberately androgynous. Oversized cardigan, lanyard with a "
                       "blank badge, glowing Engine leads at the nape and wrists, light motes drifting off.",
                 roblox="Rigged character (R15 bone names). 'Made more of light than of body': set the body mesh "
                        "Transparency 0.35-0.5 and fade it out during the ending; _Glow = Neon leads and motes.")


def the_cantor():
    B = Body(H=6.0, sex="m", build=0.85, arm_out=16)
    s = B.s
    skin = "chn_skin_weather"
    hp = head(B, skin, hair="short", hair_col="chn_hair_dark", beard="stubble", jaw=0.95, nose=1.1, mouth_open=0.8,
              eye_col="chn_iris_grey")
    # deep hood
    hood = _grid_mesh(B, lambda u: 1 - smoothstep((1 - ((u[0] / 0.8) ** 2 + ((u[2] + 0.08) / 0.72) ** 2)) / 0.25)
                      * smoothstep((-u[1] - 0.05) / 0.2), 1.32, "chn_robe_rust", "hood", segs=36, rings=24,
                      thick=0.04 * s, inner=0.97)
    move(hood, loc=(0, 0.04 * s, 0.02 * s))
    add_noise(hood, 0.012 * s, scale=6.0, seed=4)
    hp.append(hood)
    P = list(hp)
    robe = "chn_robe_rust"
    P += torso(B, robe, fit=1.12, collar=False)
    P += sleeves(B, robe, "long", fit=1.35)
    P.append(skirt(B, robe, z_top=B.waist_z + 0.1 * s, z_bot=0.06 * s, top_r=0.56 * s, flare=1.55, ry=0.7,
                   ragged=0.22 * s, seed=3))
    # wide sleeve mouths (bell sleeves)
    for side in ("Left", "Right"):
        j = B.L[side]
        dd = (j["wrist"] - j["elbow"]).normalized()
        bl = lathe([(0.17 * s, -0.3 * s), (0.26 * s, 0.0), (0.27 * s, 0.03 * s)], color=robe, segs=16)
        bl.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        move(bl, loc=j["wrist"] - dd * 0.12 * s)
        P.append(bl)
    # rusted choir collar (a ring of riveted scrap plates) and hanging tuning-fork pendant
    for k in range(9):
        a = math.radians(-160 + 40 * k)
        p = Vector((math.cos(a) * 0.34 * s, math.sin(a) * 0.26 * s, 4.58 * s))
        pl = box((0.17 * s, 0.03 * s, 0.22 * s), color="rust", bevel=0.01 * s)
        move(pl, rot=(-25, 0, 0))
        move(pl, rot=(0, 0, math.degrees(a) + 90))
        move(pl, loc=p)
        P.append(pl)
    P.append(tube([(-0.1 * s, -0.3 * s, 4.5 * s), (0.0, -0.42 * s, 4.1 * s), (0.1 * s, -0.3 * s, 4.5 * s)], 0.012 * s,
                  color="iron", smooth=2, segs=5))
    P.append(tube([(0.0, -0.43 * s, 4.05 * s), (0.0, -0.43 * s, 3.85 * s)], 0.025 * s, color="rust_light", segs=6))
    for sx in (-1, 1):
        P.append(tube([(0.0, -0.43 * s, 3.85 * s), (sx * 0.06 * s, -0.43 * s, 3.8 * s), (sx * 0.06 * s, -0.43 * s,
                                                                                         3.45 * s)],
                      0.02 * s, color="rust_light", smooth=2, segs=6))
    # stole with tally marks (ledger of the songs)
    for sx in (-1, 1):
        P.append(tube([(sx * 0.18 * s, -0.12 * s, 4.68 * s), (sx * 0.24 * s, -0.4 * s, 4.2 * s),
                       (sx * 0.24 * s, -0.48 * s, 3.0 * s), (sx * 0.25 * s, -0.55 * s, 2.0 * s)],
                      0.08 * s, color="cloth_black", smooth=2, segs=8, flat=0.25))
    lh = hand(B, "Left", skin, grip=0.0)
    rh = hand(B, "Right", skin, grip=0.0)
    P += lh + rh
    for side in ("Left", "Right"):
        P += shoe(B, side, "leather_dark")
    export_human(B, P, "The_Cantor", CAT, head_parts=hp, rhand=rh, lhand=lh,
                 notes="The Cantor, leader of the Rust Choir: a Stray who sings (mouth open mid-song). Deep rust hood "
                       "and ragged robe, riveted scrap collar, tuning-fork pendant. Ambiguous on purpose.",
                 roblox="Rigged character (R15 bone names). Kindle/world-event NPC and the Choir Night fight: drive "
                        "a Humanoid with this rig. Faces -Y, feet at origin.")


BUILDERS = [("Two_Hands_Ozzie", two_hands_ozzie), ("Lamplighter_Male", lamplighter_male),
            ("Lamplighter_Female", lamplighter_female), ("Noodle_Stall_Cook", noodle_stall_cook),
            ("The_Collector", the_collector), ("Wren", wren)]
# the_cantor() is kept but not run: the Cantor is exported as a world boss by monsters_b3.py ("The_Cantor").
# Add ("The_Cantor", the_cantor) back here only if the lead wants a separate non-combat NPC version.

if __name__ == "__main__":
    K.run_batch(BUILDERS)
