r"""AFTERSKY - God Tier constellation mission props, figures and final-trial avatars (GDD section 17).
Run (one Blender at a time):
  cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/missions_fable_god_godtier.py 2>&1 | grep -E "\[AK\]|Error|Traceback|line "
Art notes: God Tier light is white-gold (glow_whitegold, glow_star). Final-trial 'echoes' of gods are ash-stone
figures lit from within (glowing seams), with white-gold regalia. Trigger props look ordinary (no glow).
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from missions_fable_god_lib import *          # noqa: F401,F403
from missions_fable_god_lib import (K, V, Fig, humanoid, quadruped, bird, serpent, serpent_path, tree, chain, flame,
                                    candle, leaf_clump, cloth_strips, faceless_head, hood, cloak, belt, grip_point,
                                    export_fig, ripple, scale_xy, gcat, cloth, orient, rod, shift_fig, merge_figs,
                                    ground_disc, _wolf_head, _horse_head, feather_vane, straight_sword, glow_seams,
                                    _human_head)
from mathutils import Vector

WG = "glow_whitegold"
ST = "glow_star"
BUILDERS = []
K.define_material("msn_marble", "stone", "c9c4ba")
K.define_material("msn_basalt", "stone", "3a3634")
K.define_material("msn_moonrock", "stone", "b3b0a8")
K.define_material("msn_olive_leaf", "plant", "6f7a5a")
K.define_material("msn_pomegranate", "plant", "6e2a2c")
K.define_material("msn_croc_hide", "chitin", "4a4c3a")


def builder(fn):
    BUILDERS.append((fn.__name__, fn))
    return fn


def god_echo(H=8.0, **kw):
    """Ash-stone god echo lit from within: stone skin, white-gold seams, star-bright eyes."""
    args = dict(skin="msn_godash", shirt="msn_godash", pants="msn_godash", shoes="msn_godash_dark", eyes=ST, lumpy=0.02)
    args.update(kw)
    F = humanoid(H=H, **args)
    glow_seams(F, H / 6.0, WG, n=kw.pop("seams", 7) if "seams" in kw else 7, seed=int(H * 10))
    return F


def laurel(F, s, col="msn_whitegold"):
    c = F.j["head_c"]
    for k in range(14):
        a = math.radians(-160 + k * 23)
        lf = sphere(0.07 * s, color=col, segs=6, rings=4, scale=(1.0, 0.45, 2.0))
        move(lf, rot=(0, 30 if k % 2 else -30, math.degrees(a) + 90), loc=tuple(c + V(math.cos(a) * 0.33 * s, math.sin(a) * 0.35 * s, 0.18 * s)))
        F.add(lf, "Head")
    F.add(torus(0.33 * s, 0.02 * s, loc=tuple(c + V(0, 0, 0.18 * s)), color=col, seg=20, seg2=4, arc=300, rot=(0, 0, 120)), "Head")


# =====================================================================================================
# THE THUNDER SOVEREIGN - The Climb
# =====================================================================================================
@builder
def Storm_Cloud_Step():
    p = []
    rnd = random.Random(4)
    p.append(box((8.0, 5.5, 0.6), loc=(0, 0, 2.6), color="ash_light", bevel=0.25, segments=3))
    for i in range(18):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(1.5, 4.0)
        p.append(ico(rnd.uniform(1.2, 2.2), loc=(math.cos(a) * r * 1.1, math.sin(a) * r * 0.7, rnd.uniform(0.8, 2.2)), color="ash_light" if i % 3 else "ash",
                     subdiv=2, scale=(1.3, 1.0, 0.75)))
    for line in ([(-3, -1, 1.2), (-1, 0.5, 0.6), (0.5, -0.5, 1.0), (2.5, 0.8, 0.5)], [(1, 2, 1.5), (2, 0.5, 0.9), (3.5, 1.2, 1.3)]):
        p.append(tube(line, 0.08, color=WG, segs=4))
    K.export_asset(p, "Storm_Cloud_Step", gcat("The Thunder Sovereign"), origin="bottom",
                   roblox="Anchored cloud stair step (walk surface at z=2.9). Chain copies upward into the sky. "
                          "Lightning veins are _Glow (Neon).", notes="8 x 5.5 walk surface.")


@builder
def Empty_Throne_of_the_Twelve():
    p = []
    p.append(box((5.4, 4.6, 0.7), loc=(0, 0.3, 0.35), color="msn_marble", bevel=0.08))
    p.append(box((4.6, 3.8, 0.5), loc=(0, 0.4, 0.95), color="msn_marble", bevel=0.06))
    p.append(box((3.0, 2.4, 0.3), loc=(0, 0.4, 2.35), color="msn_marble", bevel=0.06))
    for (x, y) in ((-1.3, -0.6), (1.3, -0.6), (-1.3, 1.4), (1.3, 1.4)):
        p.append(lathe([(0.25, 0.0), (0.3, 0.1), (0.18, 0.3), (0.2, 1.0), (0.26, 1.15)], color="msn_marble", segs=12, loc=(x, y, 1.2)))
        p.append(sphere(0.22, loc=(x, y - 0.05, 1.25), color="msn_whitegold", segs=8, rings=6, scale=(1, 1.3, 0.6)))
    p.append(box((3.0, 0.45, 5.0), loc=(0, 1.55, 4.95), color="msn_marble", bevel=0.08))
    p.append(box((3.4, 0.6, 0.45), loc=(0, 1.55, 7.6), color="msn_marble", bevel=0.06))
    for x in (-1.6, 1.6):
        p.append(box((0.35, 2.2, 0.3), loc=(x, 0.4, 3.25), color="msn_marble", bevel=0.05))
        p.append(lathe([(0.0, 0.0), (0.22, 0.0), (0.2, 0.8), (0.0, 0.85)], color="msn_marble", segs=10, loc=(x, -0.55, 2.45)))
        p.append(lathe([(0.32, 0.0), (0.26, 0.3), (0.22, 5.3), (0.32, 5.6)], color="msn_marble", segs=14, loc=(x * 1.15, 1.6, 2.5)))
    bolt = slab([(0.0, 0.0), (0.35, 0.0), (0.1, 0.9), (0.45, 0.9), (-0.2, 2.2), (0.0, 1.2), (-0.35, 1.2)], 0.08, color="msn_whitegold", rot=(90, 0, 0),
                loc=(0.0, 1.3, 4.3))
    p.append(bolt)
    for k in range(3):
        p.append(tube([(-1.2 + k * 1.1, 1.3, 6.5), (-1.0 + k * 1.0, 1.3, 5.6), (-1.3 + k * 1.2, 1.3, 4.7)], 0.025, color="soot", segs=4))
    p.append(box((1.2, 0.9, 0.3), loc=(1.2, -1.5, 0.15), rot=(8, 4, 20), color="msn_marble", bevel=0.05))
    K.export_asset(p, "Empty_Throne_of_the_Twelve", gcat("The Thunder Sovereign"), origin="bottom",
                   roblox="Anchored, x12 in the sky throne room (each holds one old-god duel). No glow until a duel starts.")


@builder
def Chained_Titan():
    s = 40.0 / 6
    F = humanoid(H=40.0, shoulders=1.3, girth=1.3, hunch=35, skin="msn_paper_forgot", shirt="msn_paper_forgot", pants="msn_paper_forgot",
                 shoes="msn_paper_forgot", head=lambda F, nt, s: faceless_head(F, nt, s, glow=WG), arm_l=(40, 75, 40), arm_r=(35, 95, 25),
                 leg_l=(15, 40, 70), leg_r=(10, 10, 40), fists=(False, False), seed=50, limb=1.35, muscle=0.9, lumpy=0.2)
    j = F.j
    for nm in ("L", "R"):                                                  # shackles on wrists and ankles with broken chain runs
        for key, bone in (("wr", "Hand"), ("ankle", "LowerLeg")):
            p0 = j[key + nm]
            cuff = torus(0.36 * s, 0.12 * s, color="iron", seg=18, seg2=6)
            orient(cuff, (j["he" + nm] - j["wr" + nm]) if key == "wr" else V(0, 0, 1), p0)
            F.add(cuff, ("Left" if nm == "L" else "Right") + bone)
            F.add(chain([tuple(p0), tuple(p0 + V(0, 3 * s, -1.0 * s))], link=0.45 * s, wire=0.07 * s, color="rust", max_links=8),
                  ("Left" if nm == "L" else "Right") + bone)
    F.add(cloth_strips([tuple(j[k] + V(0, 0.2 * s, 0)) for k in ("shL", "shR", "waist", "elL", "elR", "kneeL")], length=2.0 * s, width=0.2 * s,
                       color="msn_paper_old", seed=4), "UpperTorso")
    glow_seams(F, s, WG, n=5, seed=50)
    export_fig(F, "Chained_Titan", gcat("The Thunder Sovereign"),
               "Rigged colossal boss (R15 bones), ~40 studs, climbing pose: a Forgotten Titan scaling the mountain. "
               "Break the four shackles (see Titan_Shackle). Eyes and seams are _Glow (Neon).", notes="Scale x2 in Studio if needed.")


@builder
def Titan_Shackle():
    p = []
    p.append(torus(1.6, 0.55, loc=(0, 0, 2.0), rot=(90, 0, 0), color="iron", seg=24, seg2=10))
    for k in range(8):
        a = 2 * math.pi * k / 8
        p.append(cyl(0.18, 1.3, loc=(math.cos(a) * 1.6, 0, 2.0 + math.sin(a) * 1.6), rot=(90, 0, 0), color="steel_dark", segs=8))
    p.append(box((1.2, 1.6, 1.0), loc=(0, 0, 0.35), color="iron", bevel=0.1))
    p += chain([(0, 0, 0.5), (0, -2.5, 0.5), (0, -6.0, 0.6)], link=1.0, wire=0.18, color="rust")
    p.append(box((0.4, 0.4, 0.8), loc=(0, -6.4, 0.6), rot=(30, 20, 0), color="rust_dark"))
    for k in range(4):
        p.append(box((0.08, 0.6, 0.12), loc=(math.cos(k) * 1.6, -0.6, 2.0 + math.sin(k) * 1.6), color=WG))
    K.export_asset(p, "Titan_Shackle", gcat("The Thunder Sovereign"), origin="bottom",
                   roblox="Breakable target (x4 on the Titan's wrists and ankles). Weak-point glints are _Glow (Neon).")


@builder
def Thunder_Sovereign_Echo():
    s = 8.0 / 6
    F = god_echo(H=8.0, shoulders=1.2, girth=1.15, beard=1.3, hair="wild", hair_col="msn_godash", robe="cloth_white", robe_flare=1.1,
                 arm_l=(30, 25, 50), arm_r=(25, 120, -20), fists=(False, True), muscle=0.6, seed=51)
    j = F.j
    laurel(F, s)
    him = cloth(1.6 * s, 3.6 * s, nx=6, ny=12, color="cloth_white", thickness=0.05 * s,
                shape=lambda u, v: (0.3 * s * v, -0.35 * s * math.sin(u * math.pi), 0))
    move(him, rot=(0, 0, -20), loc=tuple(j["shL"] + V(-0.2 * s, -0.1 * s, 0.25 * s)))
    F.add(him, "UpperTorso")
    F.add(torus(1.0, 0.06 * s, loc=(0, j["waist"].y, j["waist"].z - 0.1 * s), color="msn_whitegold", seg=24, seg2=4, scale=(0.62 * s, 0.45 * s, 1)), "LowerTorso")
    # storm-cloud aegis on the left forearm
    ag = []
    for k in range(7):
        a = 2 * math.pi * k / 7
        ag.append(ico(0.45 * s, loc=(math.cos(a) * 0.6 * s, 0, math.sin(a) * 0.6 * s), color="ash_dark", subdiv=2, scale=(1, 0.5, 1)))
    ag.append(cyl(0.75 * s, 0.25 * s, rot=(90, 0, 0), color="ash", segs=18))
    ag.append(tube([(-0.5 * s, -0.25 * s, 0.4 * s), (0.0, -0.3 * s, 0.0), (0.4 * s, -0.25 * s, -0.4 * s)], 0.04 * s, color=WG, segs=4))
    for o in ag:
        move(o, rot=(0, 0, 70), loc=tuple(j["elL"].lerp(j["wrL"], 0.55) + V(0.25 * s, -0.1 * s, 0)))
    F.add(ag, "LeftLowerArm")
    g = grip_point(F, "R")
    bolt = []
    pts = [V(0, 0, -1.4), V(0.25, 0, -0.5), V(-0.2, 0, 0.4), V(0.3, 0, 1.3), V(0, 0, 2.6)]
    bolt.append(tube([tuple(q * s) for q in pts], [0.12 * s, 0.1 * s, 0.1 * s, 0.08 * s, 0.01 * s], color=WG, segs=6))
    bolt.append(tube([tuple(q * s) for q in [V(0.25, 0, -0.5), V(0.7, 0, -0.1), V(0.9, 0, 0.5)]], [0.06 * s, 0.04 * s, 0.005 * s], color=ST, segs=5))
    for o in bolt:
        move(o, rot=(-15, 0, 0), loc=tuple(g))
    F.add(bolt, "RightHand")
    export_fig(F, "Thunder_Sovereign_Echo", gcat("The Thunder Sovereign"),
               "Rigged final-trial avatar (R15 bones), 8 studs: the Sovereign's echo on the storm peak. Lightning "
               "javelin (RightHand), eyes and seams are _Glow (Neon). Storm-cloud aegis on the left forearm.")


# =====================================================================================================
# THE ONE-EYED WANDERER - Nine Nights
# =====================================================================================================
@builder
def Root_Well():
    p = []
    p.append(lathe([(2.2, 0.0), (2.6, 0.0), (2.6, 1.6), (2.2, 1.6), (2.2, 0.3), (0.0, 0.3)], color="stone_dark", segs=26))
    rnd = random.Random(6)
    for k in range(16):
        a = 2 * math.pi * k / 16
        p.append(rock(0.5, loc=(math.cos(a) * 2.5, math.sin(a) * 2.5, 1.0 + rnd.uniform(-0.2, 0.3)), color="stone" if k % 4 else "moss", seed=k,
                      subdiv=2, scale=(1.0, 0.8, 0.9)))
    p.append(cyl(2.2, 0.1, loc=(0, 0, 0.9), color="water_dark", segs=24))
    for k in range(5):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(0.3, 1.6)
        p.append(sphere(0.06, loc=(math.cos(a) * r, math.sin(a) * r, 0.97), color=ST, segs=6, rings=4))
    for k in range(7):                                                      # World-Tree roots coiling over the rim
        a = k * 0.9 + 0.3
        st = V(math.cos(a) * 6.0, math.sin(a) * 6.0, 2.2)
        pts = [st, st * 0.7 + V(0, 0, 0.8), V(math.cos(a + 0.3) * 2.8, math.sin(a + 0.3) * 2.8, 1.9), V(math.cos(a + 0.5) * 2.0, math.sin(a + 0.5) * 2.0, 0.6),
               V(math.cos(a + 0.6) * 1.6, math.sin(a + 0.6) * 1.6, -0.3)]
        p.append(tube([tuple(q) for q in pts], [0.9, 0.75, 0.5, 0.35, 0.15], color="bark_dark" if k % 2 else "bark", segs=10, smooth=3))
    K.export_asset(p, "Root_Well", gcat("The One-Eyed Wanderer"), origin="bottom",
                   roblox="Anchored well hidden in the World Tree's roots; the branch lowers the player in. Star glints in "
                          "the water are _Glow (Neon).")


@builder
def Hidden_Rune_Stone():
    p = []
    st = box((2.2, 1.0, 5.0), loc=(0, 0, 2.3), color="stone", bevel=0.25, segments=3, taper=(0.75, 0.85))
    subdivide(st, 2)
    add_noise(st, 0.1, 1.2, seed=3)
    p.append(st)
    p.append(rock(0.6, loc=(0.7, 0.4, 4.3), color="moss", seed=1, subdiv=2, scale=(1, 0.7, 0.4)))
    strokes = [((0, 3.9), (0, 1.4)), ((0, 3.6), (0.6, 3.0)), ((0, 3.0), (0.6, 2.4)), ((0, 2.6), (-0.6, 2.0))]
    for (a, b) in strokes:
        p.append(tube([(a[0], -0.52, a[1]), (b[0], -0.52, b[1])], 0.07, color=WG, segs=5))
    p.append(ground_disc(1.8, 0.25, "dirt", seed=2))
    K.export_asset(p, "Hidden_Rune_Stone", gcat("The One-Eyed Wanderer"), origin="bottom",
                   roblox="Anchored (x24 across the world). The carved rune is _Glow (Neon): enable it only for the player "
                          "with half-sight; others see a plain stone.")


@builder
def Sun_Swallowing_Wolf():
    F = quadruped(L=13.0, H=11.0, W=1.15, fur="fur_dark", leg_col="fur_dark", eyes=ST, head=lambda F, nt, s: _wolf_head(F, nt, s, "fur_dark", ST, jaw_open=0.45),
                  tail=0.8, chest=1.2, leg_t=1.3, lumpy=0.2, seed=52, neck_up=0.4, head_scale=1.25, tail_r=1.3, crouch=0.15)
    s = 11.0 / 3.0
    j = F.j
    rnd = random.Random(52)
    for i in range(18):
        t = i / 17
        pnt = j["neck1"].lerp(j["hips"], t)
        for sx in (-1, 1):
            F.add(cone(0.2 * s, 0.6 * s * (1.2 - t * 0.6), loc=tuple(pnt + V(sx * rnd.uniform(0.1, 0.35) * s, 0, 0.55 * s)),
                       rot=(-70, sx * rnd.uniform(5, 25), 0), color="fur_dark", segs=5), "Spine" if t > 0.5 else "Chest")
    hc = j["head_c"]
    F.add(sphere(0.3 * s, loc=tuple(hc + V(0, -0.55 * s, -0.25 * s)), color=WG, segs=12, rings=8), "Head")
    F.add(cloth_strips([tuple(j["mid"] + V(x * s, 0, 0.4 * s)) for x in (-0.4, 0.4)], length=1.6 * s, width=0.12 * s, color="msn_paper_forgot",
                       seed=2), "Spine")
    export_fig(F, "Sun_Swallowing_Wolf", gcat("The One-Eyed Wanderer"),
               "Rigged boss (quadruped bones), ~11 studs at the shoulder: the Forgotten wolf large enough to swallow the "
               "sun, waiting at the World Tree's crown. Eyes and the sun-glow in its jaws are _Glow (Neon).")


@builder
def Wanderer_Echo():
    s = 7.6 / 6
    F = god_echo(H=7.6, shoulders=1.0, girth=0.95, hunch=6, beard=1.7, hair="long", hair_col="msn_godash", eyes=None, robe="cloth_grey",
                 robe_flare=1.15, arm_l=(20, 20, 35), arm_r=(15, 35, 30), fists=(False, True), seed=53)
    j = F.j
    c = j["head_c"]
    F.add(sphere(0.06 * s, loc=tuple(c + V(-0.12 * s, -0.27 * s, 0.03 * s)), color=ST, segs=8, rings=6), "Head")
    F.add(cyl(0.08 * s, 0.03 * s, loc=tuple(c + V(0.12 * s, -0.29 * s, 0.03 * s)), rot=(90, 0, 0), color="leather_dark", segs=10), "Head")
    F.add(torus(0.33 * s, 0.012 * s, loc=tuple(c + V(0, 0, 0.05 * s)), rot=(0, -20, 0), color="leather_dark", seg=20, seg2=3), "Head")
    hat = lathe([(0.0, 0.0), (0.85, 0.0), (0.88, 0.05), (0.38, 0.1), (0.34, 0.5), (0.0, 0.62)], color="cloth_grey", segs=22)
    for v in hat.data.vertices:
        if v.co.z < 0.08:
            v.co.z -= 0.12 * abs(math.sin(math.atan2(v.co.y, v.co.x)))
    move(hat, rot=(-8, 0, 0), loc=tuple(c + V(0, 0, 0.28 * s)))
    F.add(hat, "Head")
    cloak(F, s, "cloth_grey", length=6.0 * s, width=2.4, flare=0.8, wrap=0.6, seed=5, collar=True)
    g = grip_point(F, "R")
    sp = [cyl(0.08 * s, 9.5 * s, loc=(0, 0, 1.5 * s), color="wood_dark", segs=10)]
    sp.append(blade([(0.0, -0.18), (0.9, -0.2), (1.5, 0.0), (0.9, 0.2), (0.0, 0.18)], thickness=0.08, flat=0.4, color="msn_whitegold"))
    move(sp[-1], scale=(s, s, s), rot=(90, -90, 0), loc=(0, 0, 6.2 * s))
    for k in range(3):
        sp.append(box((0.03 * s, 0.06 * s, 0.2 * s), loc=(0, -0.05 * s, 6.5 * s + k * 0.3 * s), color=WG))
    for o in sp:
        move(o, rot=(-5, 0, 0), loc=tuple(g))
    F.add(sp, "RightHand")
    for nm, side in (("L", 1), ("R", -1)):                                 # two ravens on the shoulders
        R = bird(size=0.9, body_col="feather", wing_col="feather", head_col="feather", beak_col="soot", leg_col="soot", eyes=ST, neck=0.4,
                 tail_len=0.8)
        for o in R.parts:
            move(o, rot=(0, 0, side * 35), loc=tuple(j["sh" + nm] + V(side * 0.05 * s, 0.05 * s, 0.25 * s)))
        F.add(R.parts, "UpperTorso")
    export_fig(F, "Wanderer_Echo", gcat("The One-Eyed Wanderer"),
               "Rigged final-trial avatar (R15 bones): the one-eyed Wanderer with spear and two ravens (bound to "
               "UpperTorso). He sees your attacks first; beat him with feints. Eye, spear runes and seams are _Glow.")


# =====================================================================================================
# THE WEIGHER OF HEARTS - A Heart Lighter Than a Feather
# =====================================================================================================
@builder
def Hour_Gate():
    p = []
    for x in (-5.5, 5.5):
        p.append(box((3.6, 3.2, 15.0), loc=(x, 0, 7.5), color="obsidian", bevel=0.15, taper=(0.8, 0.85)))
        for k in range(6):
            p.append(box((2.4, 0.05, 0.12), loc=(x, -1.55 + 0.15 * (k / 6), 2.0 + k * 2.0), color=WG if k % 2 else "msn_whitegold"))
            for m in range(3):
                p.append(box((0.3, 0.05, 0.5), loc=(x - 0.8 + m * 0.8, -1.5, 3.0 + k * 2.0), color="msn_whitegold"))
    p.append(box((15.0, 3.4, 2.2), loc=(0, 0, 15.6), color="obsidian", bevel=0.12))
    p.append(lathe([(0.0, 0.0), (1.4, 0.0), (1.0, 0.1), (0.0, 0.1)], color=WG, segs=24, loc=(0, -1.75, 15.6), rot=(90, 0, 0)))
    for side in (-1, 1):
        wing = slab([(0, 0), (side * 4.5, 0.5), (side * 5.5, 0.0), (side * 4.0, -0.6), (side * 1.0, -0.4)], 0.1, color="msn_whitegold", rot=(90, 0, 0),
                    loc=(side * 1.3, -1.72, 15.8))
        p.append(wing)
    p.append(box((15.0, 4.0, 0.4), loc=(0, 0, 0.2), color="obsidian", bevel=0.06))
    K.export_asset(p, "Hour_Gate", gcat("The Weigher of Hearts"), origin="bottom",
                   roblox="Anchored (x12, one per hour of the night) in the Hall of Two Truths. Abstract glyph bands "
                          "(not text). Lit bands and sun disc are _Glow (Neon).", notes="Opening 7.4 wide x 14.5 tall.")


@builder
def Judge_Statue():
    s = 1.0
    F = humanoid(H=6.0, skin="obsidian", shirt="obsidian", pants="obsidian", shoes="obsidian", eyes=WG, leg_l=(4, 85, 85), leg_r=(4, 85, 85),
                 arm_l=(8, 5, 80), arm_r=(8, 5, 80), seed=54)
    j = F.j
    c = j["head_c"]
    hd = cloth(1.0, 1.6, nx=6, ny=8, color="msn_whitegold", thickness=0.05, shape=lambda u, v: (0, 0.35 * math.sin(u * math.pi) * 0, 0.0))
    for v in hd.data.vertices:
        x = v.co.x
        v.co.y += 0.25 * (1 - (2 * x) ** 2)
    move(hd, loc=tuple(c + V(0, 0.05, 0.32)))
    F.add(hd)
    for x in (-0.5, 0.5):
        F.add(cloth(0.35, 1.2, nx=3, ny=6, color="msn_whitegold", thickness=0.04, loc=tuple(c + V(x, -0.05, 0.25))))
    F.add(box((0.25, 0.05, 0.9), loc=tuple(grip_point(F, "R") + V(0, -0.1, 0.4)), color="msn_whitegold"))
    parts = list(F.parts)
    for o in parts:
        move(o, loc=(0, 0, 1.5 - (j["kneeL"].z - 1.85) * 0))
    base_z = j["pelvis"].z + 1.5
    parts.append(box((2.4, 2.8, base_z - 0.2), loc=(0, 0.3, (base_z - 0.2) / 2), color="obsidian", bevel=0.06))
    parts.append(box((3.0, 3.4, 0.5), loc=(0, 0.2, 0.25), color="msn_basalt", bevel=0.06))
    K.export_asset(parts, "Judge_Statue", gcat("The Weigher of Hearts"), origin="bottom",
                   roblox="Anchored seated judge (x42 lining the hall). Eyes are _Glow (Neon): light up when it questions.")


def _croc_head(F, nt, s):
    c = nt + V(0, -0.3 * s, 0.05 * s)
    tip = c + V(0, -1.6 * s, -0.15 * s)
    F.add(skin_body([tuple(nt), tuple(c), tuple(c.lerp(tip, 0.5)), tuple(tip)], [(0, 1), (1, 2), (2, 3)],
                    [(0.4 * s, 0.35 * s), (0.42 * s, 0.32 * s), (0.28 * s, 0.17 * s), (0.2 * s, 0.12 * s)], color="msn_croc_hide", subdiv=2, name="ch"), "Head")
    jaw = tube([tuple(c + V(0, -0.1 * s, -0.25 * s)), tuple(c.lerp(tip, 0.5) + V(0, 0, -0.45 * s)), tuple(tip + V(0, 0.1 * s, -0.5 * s))],
               [0.35 * s, 0.22 * s, 0.15 * s], color="msn_croc_hide", segs=10, flat=0.5)
    F.add(jaw, "Head")
    for k in range(9):
        t = 0.1 + k * 0.1
        for x in (-1, 1):
            q = c.lerp(tip, t)
            F.add(cone(0.035 * s, 0.16 * s, loc=tuple(q + V(x * (0.25 - 0.1 * t) * s, 0, -0.18 * s)), rot=(180, 0, 0), color="tooth", segs=5), "Head")
            F.add(cone(0.035 * s, 0.14 * s, loc=tuple(q + V(x * (0.22 - 0.1 * t) * s, 0, -0.32 * s - 0.15 * t * s)), color="tooth", segs=5), "Head")
    for x in (-1, 1):
        F.add(sphere(0.12 * s, loc=tuple(c + V(x * 0.25 * s, -0.25 * s, 0.25 * s)), color="msn_croc_hide", segs=8, rings=6), "Head")
        F.add(sphere(0.07 * s, loc=tuple(c + V(x * 0.27 * s, -0.3 * s, 0.3 * s)), color=WG, segs=8, rings=6), "Head")
    F.j["snout"] = tip
    F.j["head_c"] = c


@builder
def The_Devourer():
    F = quadruped(L=8.5, H=5.5, W=1.35, fur="msn_lionfur", leg_col="msn_lionfur", paw_col="msn_croc_hide", eyes=WG, head=_croc_head, tail=0.6,
                  tail_col="msn_croc_hide", chest=1.2, belly=1.35, leg_t=1.45, lumpy=0.06, seed=55, neck_up=0.2)
    s = 5.5 / 3.0
    j = F.j
    F.add(sphere(1.15 * s, loc=tuple(j["hips"] + V(0, 0.2 * s, -0.1 * s)), color="skin_dark", segs=16, rings=10, scale=(1.05, 1.1, 0.95)), "Spine")
    for nm in ("L", "R"):
        F.add(sphere(0.5 * s, loc=tuple(j["BU" + nm] + V(0, 0, -0.1 * s)), color="skin_dark", segs=12, rings=8, scale=(0.9, 1.1, 1.2)), "LegB%s_Upper" % nm)
    rnd = random.Random(55)
    for i in range(26):                                                     # lion's mane round the croc neck
        a = rnd.uniform(0, 2 * math.pi)
        t = rnd.uniform(0, 1)
        base = j["neck0"].lerp(j["chest"], t * 0.6)
        F.add(cone(0.22 * s, 0.7 * s, loc=tuple(base + V(math.cos(a) * 0.55 * s, 0.1 * s, math.sin(a) * 0.55 * s)),
                   rot=(math.degrees(math.sin(a)) * -0.6 - 20, math.degrees(math.cos(a)) * 0.6, 0), color="fur_red", segs=5), "Chest")
    export_fig(F, "The_Devourer", gcat("The Weigher of Hearts"),
               "Rigged guardian (quadruped bones): crocodile head, lion's forequarters, hippo's hindquarters. Guards the "
               "scales; its jaws gape under the final platforming trial. Eyes are _Glow (Neon).")


@builder
def Great_Scales():
    F = Fig()
    F.add(box((6.0, 6.0, 1.0), loc=(0, 0, 0.5), color="obsidian", bevel=0.1), "Base")
    F.add(lathe([(1.6, 0.0), (1.2, 0.6), (1.0, 20.0), (1.4, 20.6), (0.0, 21.2)], color="msn_whitegold", segs=20, loc=(0, 0, 1.0)), "Base")
    for k in range(5):
        F.add(torus(1.05, 0.12, loc=(0, 0, 4 + k * 3.5), color="msn_gold_old", seg=20, seg2=5), "Base")
    F.add(box((36.0, 1.2, 1.0), loc=(0, 0, 22.0), color="msn_whitegold", bevel=0.12), "Beam")
    F.add(sphere(1.5, loc=(0, 0, 22.0), color="msn_whitegold", segs=16, rings=10), "Beam")
    F.add(slab([(-1.0, 0), (1.0, 0), (0.0, 3.0)], 0.4, color="msn_whitegold", rot=(90, 0, 0), loc=(0, 0, 22.8)), "Beam")
    for side, nm in ((-1, "PanL"), (1, "PanR")):
        x = side * 17.0
        F.add(sphere(0.6, loc=(x, 0, 22.0), color="msn_whitegold", segs=10, rings=6), "Beam")
        for a in (0, 120, 240):
            ax = x + math.cos(math.radians(a)) * 4.0
            ay = math.sin(math.radians(a)) * 4.0
            F.add(chain([(x, 0, 21.5), (ax, ay, 10.6)], link=0.6, wire=0.1, color="msn_gold_old", max_links=24), nm)
        F.add(lathe([(0.0, 0.0), (4.6, 0.6), (4.8, 1.1), (4.5, 1.2), (0.0, 0.5)], color="msn_whitegold", segs=28, loc=(x, 0, 9.6)), nm)
        F.bone(nm, (x, 0, 22.0), (x, 0, 10.0), "Beam")
    for o in feather_vane(5.0, 1.4, "feather_white", seed=2):            # the feather of truth
        move(o, rot=(-70, 0, 30), loc=(-17.0, -0.5, 10.8))
        F.add(o, "PanL")
    hrt = sphere(1.0, color="msn_pomegranate", segs=14, rings=10, scale=(1.0, 0.85, 1.15))
    move(hrt, loc=(17.0, 0, 11.5))
    F.add(hrt, "PanR")
    F.add(sphere(0.45, loc=(17.0, -0.6, 11.6), color=WG, segs=10, rings=6), "PanR")
    F.bones.insert(0, ("Base", (0, 0, 0), (0, 0, 22.0), None))
    F.bones.insert(1, ("Beam", (0, 0, 22.0), (8, 0, 22.0), "Base"))
    K.export_asset(F.parts, "Great_Scales", gcat("The Weigher of Hearts"), origin="bottom", rig=F.rig(),
                   roblox="Rigged final-trial platform (bones Base/Beam/PanL/PanR): the balance tips with the player's "
                          "weight over the Devourer. Feather on the left pan, heart on the right (its core is _Glow).",
                   notes="36 wide, 23 tall. Pans are 9.6 across.")


# =====================================================================================================
# THE WORLD SERPENT - End Where You Began
# =====================================================================================================
@builder
def Flotsam_Raft():
    p = []
    roof = box((5.0, 9.0, 0.3), loc=(0, 0, 1.3), color="msn_teal_paint", bevel=0.25, segments=2)
    subdivide(roof, 2)
    for v in roof.data.vertices:
        v.co.z += 0.25 * (1 - (v.co.x / 2.5) ** 2)
    p.append(roof)
    for (x, y) in ((-1.8, -3.0), (1.8, -3.0), (-1.8, 3.0), (1.8, 3.0), (-1.8, 0.0), (1.8, 0.0)):
        p.append(cyl(0.65, 1.9, loc=(x, y, 0.55), rot=(90, 0, 0), color="rust" if x < 0 else "paint_blue", segs=14))
        p.append(torus(0.66, 0.04, loc=(x, y - 0.5, 0.55), rot=(90, 0, 0), color="rust_dark", seg=14, seg2=4))
    for y in (-3.8, 3.8):
        p.append(rod((-2.6, y, 1.2), (2.6, y, 1.2), 0.12, color="driftwood"))
    p.append(cyl(0.12, 6.0, loc=(0, -1.5, 4.4), color="steel_dark", segs=8))
    sail = cloth(3.6, 4.4, nx=8, ny=8, color="tarp_blue", thickness=0.03, shape=lambda u, v: (0, 0.5 * math.sin(u * math.pi) * math.sin(v * math.pi), 0),
                 loc=(0, -1.45, 7.0))
    p.append(sail)
    p.append(rod((-1.8, -1.45, 7.0), (1.8, -1.45, 7.0), 0.06, color="steel_dark"))
    for k in range(4):
        p.append(tube([(0, -1.5, 7.0), (2.4 * (1 if k % 2 else -1), -3.5 + k * 2.5, 1.45)], 0.025, color="burlap", segs=4))
    p.append(box((1.2, 1.0, 0.8), loc=(1.4, 2.6, 1.9), color="wood", bevel=0.05))
    p.append(cyl(0.35, 0.9, loc=(-1.4, 2.8, 1.95), color="plastic_white", segs=12))
    K.export_asset(p, "Flotsam_Raft", gcat("The World Serpent"), origin="bottom",
                   roblox="Physics boat (unanchored) that washes up when the Ash Sea rises: a car roof on oil drums. "
                          "Capsizable on simulated waves.", notes="9 long (Y), 5.2 wide.")


@builder
def Serpent_Maw():
    p = []
    col = "msn_snake"
    up = skin_body([(0, 10, 9), (0, 0, 10), (0, -10, 10.5), (0, -17, 9.0)], [(0, 1), (1, 2), (2, 3)], [(11, 6), (12, 5), (10, 4), (6, 3)], color=col,
                   subdiv=2, name="upper", lumpy=0.1)
    p.append(up)
    lo = skin_body([(0, 10, 2.5), (0, 0, 1.5), (0, -10, 1.0), (0, -16, 2.0)], [(0, 1), (1, 2), (2, 3)], [(10, 3), (10.5, 2.0), (9, 1.6), (5.5, 1.6)],
                   color="msn_snake_pale", subdiv=2, name="lower")
    p.append(lo)
    for k in range(9):
        t = k / 8
        for x in (-1, 1):
            q = V(x * (7.5 - 2.5 * t), 4 - 18 * t, 6.0)
            p.append(cone(0.6, 2.4 - 0.8 * t, loc=tuple(q + V(0, 0, 0.6)), rot=(180, 0, 0), color="tooth", segs=8))
            p.append(cone(0.5, 1.8 - 0.6 * t, loc=tuple(V(q.x * 0.95, q.y, 2.9)), color="tooth", segs=8))
    for x in (-1, 1):
        p.append(cone(1.2, 6.0, loc=(x * 4.5, -14.0, 5.5), rot=(180, 0, 0), color="tooth", segs=10))
        p.append(sphere(2.2, loc=(x * 8.5, -2.0, 13.0), color=col, segs=14, rings=10))
        p.append(sphere(1.4, loc=(x * 8.9, -3.2, 13.5), color=WG, segs=12, rings=8, scale=(0.7, 1, 1)))
    p.append(cyl(7.0, 0.2, loc=(0, 0, 3.0), color="void", segs=24, scale=(1.0, 1.4, 1.0)))
    p.append(tube([(0, 2, 2.6), (0, -6, 2.2), (0, -14, 3.0), (-1.5, -19, 4.0), (1.5, -21, 4.5)], [2.0, 1.8, 1.4, 0.6, 0.1], color="msn_rose", segs=10,
                  smooth=2, flat=0.4))
    K.export_asset(p, "Serpent_Maw", gcat("The World Serpent"), origin="bottom",
                   roblox="Anchored dungeon entrance at the edge of the world: walk in over the tongue. Eyes are _Glow "
                          "(Neon). Interior (its body) is built as level modules.", notes="~24 wide, 38 long, 16 tall.")


@builder
def Serpent_Ring_Segment():
    p = []
    R, W = 26.0, 10.0
    pts = []
    for i in range(13):
        a = math.radians(-22.5 + i * 45 / 12)
        pts.append((math.cos(a) * R, math.sin(a) * R, 3.0))
    body = tube(pts, 5.0, color="msn_snake", segs=18, caps=False, flat=0.75)
    p.append(body)
    for i in range(11):                                                     # walkable scutes along the top
        a = math.radians(-20 + i * 4)
        sc = box((W * 0.9, 3.4, 0.5), color="msn_snake_pale", bevel=0.15)
        move(sc, rot=(0, 0, math.degrees(a)), loc=(math.cos(a) * R, math.sin(a) * R, 6.75))
        p.append(sc)
    for i in range(6):
        a = math.radians(-18 + i * 7)
        for side in (-1, 1):
            r2 = R + side * 4.2
            p.append(cone(0.5, 1.8, loc=(math.cos(a) * r2, math.sin(a) * r2, 6.4), rot=(side * 0 + 0, 0, 0), color="horn", segs=6))
    for i in range(3):
        a = math.radians(-12 + i * 12)
        p.append(box((0.15, 2.4, 0.08), loc=(math.cos(a) * (R + 4.6), math.sin(a) * (R + 4.6), 4.0), rot=(0, 0, math.degrees(a)), color=WG))
    for o in p:
        move(o, loc=(-R, 0, 0))
    K.export_asset(p, "Serpent_Ring_Segment", gcat("The World Serpent"), origin=(0, 0, 0),
                   roblox="Modular final-arena piece: 8 copies rotated 45 deg about the ring centre (26 studs from the "
                          "pivot along -X) form the serpent-body ring that tightens. Walk on the scutes (z=7). Glints are _Glow.",
                   notes="45-degree arc, radius 26, ~10 wide walk path.")


@builder
def World_Serpent_Echo():
    path = serpent_path(n=46, coil=(7.0, 1.6, 3.0))
    path = [(x, y, z + 2.6) for (x, y, z) in path]
    path = list(reversed(path))
    head_pts = [(0, -9.0, 8.5), (2.0, -8.0, 7.0), (4.5, -6.0, 5.5)]
    F = serpent(head_pts + path, r=1.5, col="msn_snake", belly="msn_snake_pale", head_scale=1.3, eyes=ST, nbones=8, crest="horn", jaw_open=0.4)
    F.add(rock(2.0, loc=(0, 0, 0.3), color="ash_dark", seed=3, subdiv=2, scale=(4.5, 4.5, 0.25)))
    F.add(tube([(7.0, 0, 2.6), (8.5, 2.0, 1.5), (9.0, 4.0, 0.8)], [0.5, 0.3, 0.05], color="msn_snake", segs=8))
    export_fig(F, "World_Serpent_Echo", gcat("The World Serpent"),
               "Rigged final-trial avatar (Spine1-8, Head, Jaw), coiled, biting toward its own tail. Eyes are _Glow (Neon). "
               "In the arena its body is the Serpent_Ring_Segment ring.")


# =====================================================================================================
# THE BROKEN MOON - Turn Your Face Back
# =====================================================================================================
@builder
def Moon_Fragment_Platform():
    p = []
    base = rock(9.0, loc=(0, 0, -2.0), color="msn_moonrock", seed=60, subdiv=3, jitter=0.18, scale=(1.15, 0.9, 0.45), flat_bottom=True)
    move(base, rot=(180, 0, 0), loc=(0, 0, -1.6))
    p.append(base)
    top = cyl(9.5, 0.8, loc=(0, 0, -0.4), color="msn_moonrock", segs=32, scale=(1.1, 0.85, 1.0))
    subdivide(top, 2)
    add_noise(top, 0.15, 0.4, seed=2)
    p.append(top)
    rnd = random.Random(60)
    for k in range(7):                                                  # craters
        x, y = rnd.uniform(-7, 7), rnd.uniform(-5, 5)
        r = rnd.uniform(0.8, 2.2)
        p.append(torus(r, r * 0.22, loc=(x, y, 0.05), color="msn_moonrock", seg=20, seg2=6, scale=(1, 1, 0.5)))
        p.append(cyl(r * 0.9, 0.06, loc=(x, y, 0.02), color="ash", segs=16))
    for line in ([(-8, -2, 0.08), (-4, -1, 0.1), (0, -2.5, 0.1), (5, -1, 0.08)], [(-2, 3, 0.1), (1, 1, 0.1), (3, 3.5, 0.08)]):
        p.append(tube(line, 0.1, color=WG, segs=4))
    for k in range(4):
        p.append(rock(rnd.uniform(0.5, 1.2), loc=(rnd.uniform(-7, 7), rnd.uniform(-5, 5), 0.3), color="msn_moonrock", seed=k + 5, subdiv=2))
    K.export_asset(p, "Moon_Fragment_Platform", gcat("The Broken Moon"), origin=(0, 0, 0),
                   roblox="Floating debris platform from the belt between the three moon pieces (pivot = walk surface); "
                          "the Moon's echo arena. Cracks are _Glow (Neon).", notes="~21 x 16 walkable.")


@builder
def Moonbreaker_Engine():
    p = []
    p.append(box((14.0, 10.0, 6.0), loc=(0, 0, 3.0), color="gunmetal", bevel=0.4))
    p.append(cyl(6.0, 10.0, loc=(0, 1.0, 11.0), color="steel_dark", segs=24))
    for z in (7.0, 10.0, 13.0, 15.6):
        p.append(torus(6.05, 0.25, loc=(0, 1.0, z), color="rust_dark", seg=28, seg2=5))
    for side in (-1, 1):
        p.append(sphere(3.2, loc=(side * 7.0, 1.0, 14.0), color="gunmetal", segs=16, rings=10))
        p.append(rod((side * 7.5, 1.0, 13.0), (side * 9.5, -2.0, 6.0), 1.6, color="steel_dark"))
        p.append(rod((side * 9.5, -2.0, 6.0), (side * 9.0, -6.0, 9.0), 1.4, color="steel_dark"))
        p.append(box((3.6, 7.0, 6.0), loc=(side * 4.5, 0, 3.0), color="rust", bevel=0.3))
    bar = cyl(2.6, 22.0, loc=(0, 0, 0), color="gunmetal", segs=20, r_top=2.0)
    move(bar, rot=(-35, 0, 0), loc=(0, -6.0, 23.0))
    p.append(bar)
    for k in range(5):
        t = torus(2.7 - k * 0.12, 0.3, color="steel", seg=20, seg2=5)
        move(t, rot=(-35, 0, 0), loc=(0, -6.0 - (k - 2) * 3.6 * math.sin(math.radians(35)), 23.0 + (k - 2) * 3.6 * math.cos(math.radians(35))))
        p.append(t)
    muzzle = cyl(1.9, 0.6, loc=(0, 0, 11.2), color=WG, segs=20)
    move(muzzle, rot=(-35, 0, 0), loc=(0, -6.0, 23.0))
    p.append(muzzle)
    p.append(cyl(3.0, 0.6, loc=(0, -5.1, 10.0), rot=(90, 0, 0), color=WG, segs=20))
    p.append(box((2.4, 1.5, 1.2), loc=(0, -5.0, 16.4), color="glass_dark", bevel=0.2))
    K.export_asset(p, "Moonbreaker_Engine", gcat("The Broken Moon"), origin="bottom",
                   roblox="Set piece for reliving the moon's breaking: modelled at 40 studs, scale x8-10 in Studio to make it "
                          "'the size of a city'. Belief core and muzzle charge are _Glow (Neon).", notes="Scale up in Studio.")


@builder
def Moon_Echo():
    s = 8.0 / 6
    F = god_echo(H=8.0, shoulders=0.92, hips=0.95, girth=0.88, skin="msn_moonrock", shirt="cloth_white", pants="cloth_white", robe="cloth_white",
                 robe_flare=1.4, robe_folds=13, hair="long", hair_col="fur_white", arm_l=(40, 20, 30), arm_r=(45, 30, 20), seed=61, neck=1.2)
    j = F.j
    c = j["head_c"]
    for k, (a0, a1, off) in enumerate(((95, 175, 0.0), (185, 255, 0.12), (265, 345, -0.1))):   # crescent halo broken in three
        t = torus(1.15 * s, 0.1 * s, color="msn_whitegold", seg=14, seg2=6, arc=a1 - a0, rot=(90, 0, 0))
        move(t, rot=(0, a0 - 90 + 90, 0))
        move(t, loc=tuple(c + V(off * s, 0.55 * s, 0.1 * s + off * s)))
        F.add(t, "Head")
        F.add(torus(1.15 * s, 0.03 * s, color=WG, seg=14, seg2=4, arc=a1 - a0 - 6, rot=(90, 0, 0)), "Head")
        move(F.parts[-1], rot=(0, a0 - 90 + 90 + 3, 0))
        move(F.parts[-1], loc=tuple(c + V(off * s, 0.5 * s, 0.1 * s + off * s)))
    for k in range(5):
        F.add(cloth_strips([tuple(j["wr" + ("L" if k % 2 else "R")] + V(0, 0.1 * s, 0))], length=2.4 * s, width=0.12 * s, color="cloth_white",
                           seed=k, dir=(0.3 if k % 2 else -0.3, 0.6, -0.6)), "LeftLowerArm" if k % 2 else "RightLowerArm")
    belt(F, s, col="msn_whitegold", buckle="pearl", rx=0.55 * s, ry=0.42 * s)
    export_fig(F, "Moon_Echo", gcat("The Broken Moon"),
               "Rigged final-trial avatar (R15 bones): the Moon's echo on her broken surface, halo cracked in three. "
               "Halo rims, eyes and seams are _Glow (Neon). Gravity changes per phase (scripted).")


# =====================================================================================================
# THE FIRE-THIEF - The Gift
# =====================================================================================================
@builder
def Chained_Titan_on_Rock():
    p = []
    p.append(rock(5.0, loc=(0, 0, 1.2), color="stone_dark", seed=70, subdiv=3, jitter=0.2, scale=(1.6, 0.9, 0.55), flat_bottom=True))
    p.append(rock(2.6, loc=(-6.0, 1.0, 2.6), color="stone", seed=71, subdiv=2, scale=(1.0, 1.0, 1.4)))
    F = humanoid(H=9.0, shoulders=1.2, girth=1.15, skin="stone", shirt="stone", pants="stone", shoes="stone", eyes="stone", beard=1.2,
                 hair="wild", hair_col="stone", arm_l=(80, -10, 20), arm_r=(75, 0, 30), leg_l=(10, 5, 15), leg_r=(15, -5, 25), seed=72, muscle=0.6)
    for o in F.parts:
        move(o, rot=(-90, 0, 0))
        move(o, rot=(0, 0, 90), loc=(-1.0, 0.3, 4.2))
    p += F.parts
    cx = -1.0
    for (a, b) in (((cx - 6.6, 1.8, 3.6), (cx - 7.5, 3.5, 1.5)), ((cx - 6.6, -1.2, 3.6), (cx - 7.5, -3.5, 1.5)), ((cx + 7.5, 0.8, 3.4), (cx + 8.5, 3.0, 1.2)),
                   ((cx + 7.5, -0.6, 3.4), (cx + 8.5, -3.0, 1.2)), ((cx, 1.2, 4.6), (cx, 4.6, 1.0)), ((cx, -1.2, 4.6), (cx, -4.6, 1.0))):
        p += chain([a, b], link=0.5, wire=0.09, color="iron", max_links=12)
        p.append(box((0.4, 0.4, 0.6), loc=b, color="iron", bevel=0.05))
    K.export_asset(p, "Chained_Titan_on_Rock", gcat("The Fire-Thief"), origin="bottom",
                   roblox="Anchored trigger in the Glasslands (looks like a statue; no glow). Chains melt only to Lantern "
                          "fire; then the eagles swarm.", notes="~18 long.")


@builder
def Forgotten_Eagle():
    F = bird(size=3.2, body_col="msn_paper_forgot", wing_col="msn_paper_forgot", head_col="msn_paper_old", beak_col="horn", leg_col="horn",
             eyes=WG, spread=0.9, tail_len=1.0, tail_fan=0.5, neck=0.5, feather_n=10, upright=0.3)
    F.add(cloth_strips([tuple(F.j["body"] + V(x, 0.3, 0.2)) for x in (-0.3, 0.0, 0.3)], length=1.4, width=0.1, color="msn_paper_old", seed=3,
                       dir=(0, 1, -0.3)), "Body")
    F.add(sphere(0.2, loc=tuple(F.j["body"] + V(0, -0.3, 0.1)), color="ink", segs=8, rings=6, scale=(1.2, 0.3, 1)), "Body")
    export_fig(F, "Forgotten_Eagle", gcat("The Fire-Thief"),
               "Rigged (bird bones), wings spread. Lands on the titan at noon; swarms after the chains melt. Eyes are _Glow.")


@builder
def Fire_Thief_Echo():
    s = 7.6 / 6
    F = god_echo(H=7.6, shoulders=1.2, girth=1.15, beard=1.0, hair="wild", hair_col="msn_godash", pants="cloth_brown",
                 arm_l=(30, 25, 30), arm_r=(20, 70, 60), fists=(True, True), muscle=0.8, seed=73)
    j = F.j
    F.add(cloth(1.6 * s, 1.6 * s, nx=6, ny=6, color="cloth_brown", thickness=0.05 * s, shape=lambda u, v: (0, -0.35 * s * math.sin(u * math.pi), 0),
                loc=tuple(V(0, j["waist"].y - 0.5 * s, j["waist"].z - 0.1 * s))), "LowerTorso")
    for nm in ("L", "R"):                                                 # broken chains on both wrists
        cuff = torus(0.22 * s, 0.07 * s, color="iron", seg=14, seg2=5)
        orient(cuff, j["wr" + nm] - j["el" + nm], j["wr" + nm])
        F.add(cuff, ("Left" if nm == "L" else "Right") + "LowerArm")
        F.add(chain([tuple(j["wr" + nm]), tuple(j["wr" + nm] + V(0, 0.3 * s, -1.0 * s))], link=0.28 * s, wire=0.05 * s, color="iron", max_links=5),
              ("Left" if nm == "L" else "Right") + "LowerArm")
    g = grip_point(F, "R")
    stalk = [cyl(0.09 * s, 2.6 * s, loc=(0, 0, 0.5 * s), color="msn_hay", segs=10)]
    for k in range(5):
        stalk.append(torus(0.095 * s, 0.025 * s, loc=(0, 0, -0.5 * s + k * 0.45 * s), color="bark", seg=10, seg2=4))
    stalk.append(flame((0, 0, 1.8 * s), h=1.0 * s, r=0.22 * s, color="glow_fire"))
    stalk.append(flame((0, 0, 1.85 * s), h=0.6 * s, r=0.1 * s, color=WG))
    for o in stalk:
        move(o, rot=(-20, 0, 0), loc=tuple(g))
    F.add(stalk, "RightHand")
    export_fig(F, "Fire_Thief_Echo", gcat("The Fire-Thief"),
               "Rigged final-trial avatar (R15 bones): the titan's echo with the fire carried in a hollow fennel stalk "
               "and broken chains. Flame, eyes and seams are _Glow (Neon).")


# =====================================================================================================
# THE LORD BELOW - Eat Nothing Below
# =====================================================================================================
@builder
def Underworld_Ferry():
    p = []
    hull = lathe([(0.0, -8.0), (0.9, -7.0), (1.6, -4.0), (1.9, 0.0), (1.6, 4.0), (0.9, 7.0), (0.0, 8.0)], color="wood_dark", segs=16)
    move(hull, rot=(90, 0, 0), scale=(1.0, 1.0, 1.0))
    for v in hull.data.vertices:
        if v.co.z > 0.3:
            v.co.z = 0.3 + (v.co.z - 0.3) * 0.2
        v.co.z *= 0.8
    move(hull, loc=(0, 0, 1.2))
    p.append(hull)
    for side in (-1, 1):
        p.append(tube([(0, side * 7.5, 1.4), (0, side * 8.6, 2.6), (0, side * 8.4, 3.8), (0, side * 7.8, 4.2)], [0.3, 0.25, 0.2, 0.12], color="wood_dark",
                      segs=8, smooth=3))
    for k in range(5):
        p.append(box((2.8, 0.7, 0.12), loc=(0, -4.0 + k * 2.0, 1.5), color="driftwood"))
    p.append(rod((0, -8.2, 3.6), (0, -9.4, 4.6), 0.07, color="iron"))
    p.append(box((0.5, 0.5, 0.7), loc=(0, -9.5, 4.1), color=WG))
    p.append(cone(0.45, 0.45, loc=(0, -9.5, 4.65), color="iron", segs=4))
    p.append(cyl(0.08, 9.0, loc=(1.2, 3.0, 3.5), rot=(15, -10, 0), color="wood", segs=8))
    p.append(cyl(5.0, 0.1, loc=(0, 0, 0.6), color="water_dark", segs=24, scale=(0.9, 2.2, 1)))
    K.export_asset(p, "Underworld_Ferry", gcat("The Lord Below"), origin="bottom",
                   roblox="Mission boat waiting on floor 50 of the Endless Descent. Prow lantern is _Glow (Neon).",
                   notes="~19 long including the dark-water disc.")


@builder
def The_Ferryman():
    s = 7.0 / 6
    F = humanoid(H=7.0, shoulders=0.85, girth=0.7, hunch=18, skin="msn_godash_dark", shirt="cloth_black", pants="cloth_black", shoes="cloth_black",
                 hand_col="bone", head=lambda F, nt, s: faceless_head(F, nt, s, col="bone_dark", smear="void", glow=ST), robe="cloth_black",
                 robe_flare=1.2, arm_l=(15, 40, 50), arm_r=(15, 55, 40), fists=(True, True), seed=74, limb=0.8)
    hood(F, s, "cloth_black", depth=1.2, peak=0.3)
    j = F.j
    cloak(F, s, "cloth_black", length=5.6 * s, width=2.2, flare=0.6, wrap=0.7, seed=4)
    F.add(sphere(0.3 * s, loc=tuple(j["hipR"] + V(-0.35 * s, -0.2 * s, 0.0)), color="leather_dark", segs=10, rings=8, scale=(1, 0.8, 1.2)), "LowerTorso")
    for k in range(3):
        F.add(cyl(0.09 * s, 0.03 * s, loc=tuple(j["hipR"] + V(-0.35 * s + k * 0.08 * s, -0.45 * s, 0.25 * s)), rot=(70, 0, 0), color="msn_gold_old", segs=10),
              "LowerTorso")
    g = grip_point(F, "R")
    pole = [cyl(0.07 * s, 10.0 * s, loc=(0, 0, 1.0 * s), color="driftwood", segs=8)]
    for o in pole:
        move(o, rot=(-15, 10, 0), loc=tuple(g))
    F.add(pole, "RightHand")
    export_fig(F, "The_Ferryman", gcat("The Lord Below"),
               "Rigged NPC (R15 bones): pay him a coin (a Bottle-Cap Ring counts). Eyes are _Glow (Neon). Pole bound to RightHand.")


@builder
def Three_Headed_Hound():
    F = quadruped(L=8.0, H=6.0, W=1.3, fur="fur_dark", leg_col="fur_dark", eyes=WG, head=None, tail=0.8, chest=1.3, leg_t=1.35, lumpy=0.08,
                  seed=75, neck_up=0.6, tail_r=1.0)
    s = 6.0 / 3.0
    j = F.j
    n0 = j["neck0"]
    for k, side in enumerate((-1, 0, 1)):
        nk = n0 + V(side * 0.75 * s, -0.55 * s, (0.5 if side == 0 else 0.25) * s)
        F.add(skin_body([tuple(n0 + V(side * 0.3 * s, 0, 0)), tuple(nk)], [(0, 1)], [0.55 * s, 0.4 * s], color="fur_dark", subdiv=2, name="neck%d" % k))
        bone = "Head%d" % (k + 1)
        _wolf_head(F, nk, s * 0.85, "fur_dark", WG, jaw_open=0.15 * k, bone=bone)
        F.add(torus(0.42 * s, 0.07 * s, loc=tuple(n0.lerp(nk, 0.6)), rot=(-40, side * 20, 0), color="iron", seg=16, seg2=5), bone)
        for q in range(4):
            a = math.radians(q * 90 + 45)
            F.add(cone(0.06 * s, 0.2 * s, loc=tuple(n0.lerp(nk, 0.6) + V(math.cos(a) * 0.45 * s, 0, math.sin(a) * 0.45 * s)), color="steel", segs=5), bone)
        F.bone(bone, n0, F.j["snout"], "Neck")
    F.bones = [b for b in F.bones if b[0] != "Head"]
    export_fig(F, "Three_Headed_Hound", gcat("The Lord Below"),
               "Rigged guardian (quadruped bones + Head1-3, each head acts alone). Get past without killing it. "
               "Eyes are _Glow (Neon).")


@builder
def Pomegranate_Feast():
    p = []
    p.append(box((8.0, 3.2, 0.35), loc=(0, 0, 3.0), color="obsidian", bevel=0.06))
    for x in (-3.4, 3.4):
        p.append(box((0.5, 2.6, 2.8), loc=(x, 0, 1.4), color="obsidian", bevel=0.05))
    p.append(cloth(7.0, 1.6, nx=12, ny=4, color="cloth_purple", thickness=0.03, shape=lambda u, v: (0, 0, 0), loc=(0, -1.6, 3.18)))
    rnd = random.Random(5)
    for k in range(6):                                                  # tempting dishes, goblets, bread
        x = -3.0 + k * 1.2
        p.append(lathe([(0.0, 0.0), (0.45, 0.02), (0.55, 0.12), (0.0, 0.08)], color="msn_gold_old", segs=16, loc=(x, 0.4, 3.18)))
        if k % 2:
            for q in range(4):
                p.append(sphere(0.12, loc=(x + rnd.uniform(-0.2, 0.2), 0.4 + rnd.uniform(-0.2, 0.2), 3.35), color="msn_rose", segs=8, rings=6))
        else:
            p.append(sphere(0.35, loc=(x, 0.4, 3.4), color="wood_light", segs=12, rings=8, scale=(1.3, 1.0, 0.6)))
        p.append(lathe([(0.0, 0.0), (0.18, 0.0), (0.04, 0.05), (0.03, 0.4), (0.2, 0.55), (0.22, 0.85), (0.0, 0.8)], color="msn_gold_old", segs=12,
                       loc=(x + 0.5, -0.7, 3.18)))
    p.append(lathe([(0.0, 0.0), (0.6, 0.02), (0.7, 0.15), (0.0, 0.1)], color="msn_porcelain", segs=18, loc=(0, -0.3, 3.18)))
    pg = sphere(0.45, loc=(0, -0.3, 3.65), color="msn_pomegranate", segs=16, rings=10, scale=(1, 1, 0.92))
    p.append(pg)
    p.append(cone(0.12, 0.25, loc=(0, -0.3, 4.12), color="msn_pomegranate", segs=6))
    half = sphere(0.4, loc=(0.6, -0.2, 3.45), color="msn_pomegranate", segs=14, rings=8, scale=(1, 1, 0.5))
    p.append(half)
    for k in range(8):
        a = k * 0.8
        p.append(sphere(0.05, loc=(0.6 + math.cos(a) * 0.2, -0.2 + math.sin(a) * 0.2, 3.66), color=WG, segs=6, rings=4))
    K.export_asset(p, "Pomegranate_Feast", gcat("The Lord Below"), origin="bottom",
                   roblox="Anchored palace table: eating anything traps you below. The single pomegranate's seeds are _Glow.")


@builder
def Lord_Below():
    s = 8.0 / 6
    F = god_echo(H=8.0, shoulders=1.15, girth=1.1, skin="msn_godash_dark", shirt="cloth_black", pants="cloth_black", robe="cloth_black",
                 robe_flare=1.25, beard=1.2, hair_col="cloth_black", head=lambda F, nt, s: _helm_dark(F, nt, s), arm_l=(20, 20, 40),
                 arm_r=(18, 30, 45), fists=(False, True), seed=76)
    j = F.j
    cloak(F, s, "cloth_purple", length=6.5 * s, width=2.6, flare=0.7, wrap=0.6, seed=6, collar=True)
    rnd = random.Random(76)
    for k in range(10):                                                   # every jewel under the earth
        a = math.pi * (0.15 + 0.7 * k / 9)
        F.add(sphere(0.08 * s, loc=tuple(j["neck"] + V(math.cos(a) * 0.42 * s, -math.sin(a) * 0.38 * s, -0.3 * s)),
                     color=["ruby", "sapphire", "emerald", "amethyst", "topaz"][k % 5], segs=8, rings=6), "UpperTorso")
    belt(F, s, col="msn_whitegold", buckle="onyx")
    g = grip_point(F, "R")
    sc = [cyl(0.08 * s, 6.5 * s, loc=(0, 0, 1.2 * s), color="obsidian", segs=10)]
    for side in (-1, 1):
        sc.append(tube([(0, 0, 4.2 * s), (side * 0.35 * s, 0, 4.6 * s), (side * 0.38 * s, 0, 5.4 * s)], [0.06 * s, 0.05 * s, 0.01 * s], color="msn_whitegold",
                       segs=6, smooth=2))
    sc.append(sphere(0.18 * s, loc=(0, 0, 4.25 * s), color=WG, segs=10, rings=8))
    for o in sc:
        move(o, rot=(-10, 0, 0), loc=tuple(g))
    F.add(sc, "RightHand")
    export_fig(F, "Lord_Below", gcat("The Lord Below"),
               "Rigged final-trial avatar (R15 bones): the quiet king of the dead in the helm that makes him unseen, "
               "with a bident. Fights beside shades of players you've defeated. Jewel light, eyes, seams are _Glow.")


def _helm_dark(F, nt, s):
    c = _human_head(F, nt, s, "msn_godash_dark", ST, None, "fur_dark", 1.0, False, 1.0, 3)
    h = lathe([(0.0, -0.1), (0.36, -0.1), (0.38, 0.15), (0.32, 0.35), (0.0, 0.42)], color="obsidian", segs=20, scale=(s, s * 1.05, s))
    move(h, loc=tuple(c + V(0, 0.02 * s, 0.1 * s)))
    F.add(h, "Head")
    for x in (-1, 1):
        F.add(box((0.08 * s, 0.25 * s, 0.4 * s), loc=tuple(c + V(x * 0.3 * s, -0.12 * s, -0.12 * s)), color="obsidian"), "Head")
    crest = slab([(-0.05, 0), (0.6, 0.15), (0.9, 0.5), (0.4, 0.45), (-0.1, 0.3)], 0.06, color="msn_whitegold", rot=(90, 0, 90))
    move(crest, scale=(1, s, s), loc=tuple(c + V(0, -0.2 * s, 0.48 * s)))
    F.add(crest, "Head")
    return c


# =====================================================================================================
# THE GREY-EYED STRATEGIST - The Contest
# =====================================================================================================
@builder
def Rooftop_Olive_Tree():
    p = []
    for i, (x, y) in enumerate(((-2.2, -2.2), (2.2, -2.2), (-2.2, 2.2), (2.2, 2.2))):
        p.append(box((4.3, 4.3, 0.6), loc=(x, y, 0.3), rot=(0, 0, 2 * (i % 2)), color="concrete", bevel=0.08))
    p.append(box((9.0, 0.5, 1.2), loc=(0, -4.6, 0.6), color="concrete_dark", bevel=0.06))
    pts, tips = tree(height=8.5, trunk_r=0.55, col="bark_dark", leaf="msn_olive_leaf", seed=77, branches=6, crown=0.9, gnarl=0.9, roots=True,
                     spread=1.2)
    for o in pts:
        move(o, loc=(0.3, 0.4, 0.5))
    p += pts
    rnd = random.Random(77)
    for t in tips:
        for k in range(4):
            p.append(sphere(0.09, loc=tuple(t + V(0.3, 0.4, 0.5) + V(rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), rnd.uniform(-0.6, 0.4))),
                            color="msn_rose", segs=6, rings=4, scale=(1, 1, 1.3)))
    p.append(lathe([(0.0, 0.0), (0.35, 0.0), (0.45, 0.5), (0.4, 0.55), (0.0, 0.1)], color="steel", segs=14, loc=(-3.0, -2.5, 0.6)))
    K.export_asset(p, "Rooftop_Olive_Tree", gcat("The Grey-Eyed Strategist"), origin="bottom",
                   roblox="Anchored trigger on the ruined library roof (ordinary, no glow): water it once per in-game day "
                          "for 7 real days. A watering can sits by the parapet.")


@builder
def Riddle_Owl():
    F = bird(size=1.5, body_col="feather", wing_col="feather", head_col="feather", beak_col="horn", leg_col="horn", eyes=WG, neck=0.15,
             upright=1.0, tail_len=0.4, tail_fan=0.3, feather_n=7)
    hc = F.j["head"]
    F.add(sphere(0.32, loc=tuple(hc + V(0, 0, 0.02)), color="feather_white", segs=14, rings=10, scale=(1.1, 0.7, 0.95)), "Head")
    for x in (-1, 1):
        F.add(torus(0.1, 0.03, loc=tuple(hc + V(x * 0.13, -0.22, 0.04)), rot=(90, 0, 0), color="feather", seg=12, seg2=4), "Head")
        F.add(sphere(0.07, loc=tuple(hc + V(x * 0.13, -0.24, 0.04)), color=WG, segs=8, rings=6), "Head")
        F.add(cone(0.06, 0.2, loc=tuple(hc + V(x * 0.22, 0.0, 0.28)), rot=(0, x * 20, 0), color="feather", segs=5), "Head")
    export_fig(F, "Riddle_Owl", gcat("The Grey-Eyed Strategist"), tex=512,
               roblox="Rigged (bird bones). Sits in the olive tree on day seven and asks riddles. Eyes are _Glow (Neon).")


@builder
def Giant_Loom():
    p = []
    for x in (-4.5, 4.5):
        p.append(box((0.5, 0.5, 10.0), loc=(x, 0.6, 5.0), color="wood_dark"))
        p.append(box((0.5, 3.2, 0.5), loc=(x, 0.0, 0.25), color="wood_dark"))
        p.append(rod((x, -1.4, 0.4), (x, 0.4, 4.0), 0.18, color="wood_dark"))
    for z in (1.6, 9.6):
        p.append(cyl(0.35, 9.6, loc=(0, 0.6, z), rot=(0, 90, 0), color="wood", segs=12))
    for k in range(41):                                                   # warp threads
        x = -4.0 + k * 0.2
        p.append(cyl(0.015, 8.0, loc=(x, 0.6, 5.6), color="cloth_white" if k % 2 else "canvas", segs=4))
    wov = cloth(8.2, 3.6, nx=16, ny=8, color="cloth_blue", thickness=0.05, shape=lambda u, v: (0, 0.03 * math.sin(u * 40), 0), loc=(0, 0.62, 5.4))
    p.append(wov)
    for r in range(6):
        p.append(box((8.2, 0.07, 0.2), loc=(0, 0.55, 2.2 + r * 0.55), color=["msn_whitegold", "cloth_red", "cloth_white"][r % 3]))
    p.append(cyl(0.2, 9.4, loc=(0, 0.0, 5.6), rot=(0, 90, 0), color="wood_light", segs=10))
    sh = lathe([(0.0, -0.8), (0.15, -0.5), (0.18, 0.5), (0.0, 0.8)], color="wood_light", segs=10)
    move(sh, rot=(0, 90, 0), loc=(1.5, 0.3, 5.0))
    p.append(sh)
    K.export_asset(p, "Giant_Loom", gcat("The Grey-Eyed Strategist"), origin="bottom",
                   roblox="Anchored weaving-contest station (race a Forgotten weaver). Woven band is a separate pattern "
                          "row to reveal as the player completes it.")


@builder
def Wooden_Horse():
    p = []
    rnd = random.Random(8)
    for k in range(9):                                                    # body: pallet slats on a timber frame
        y = -5.0 + k * 1.25
        p.append(box((4.6, 1.15, 0.25), loc=(0, y, 7.6 + 0.1 * math.sin(k)), color="wood" if k % 3 else "driftwood", bevel=0.03))
        for side in (-1, 1):
            p.append(box((0.25, 1.15, 3.2), loc=(side * 2.35, y, 6.0), color="wood_light" if k % 2 else "wood", bevel=0.03))
        p.append(box((4.6, 1.15, 0.25), loc=(0, y, 4.4), color="wood_dark", bevel=0.03))
    for side in (-1, 1):
        for z in (4.6, 7.4):
            p.append(box((0.3, 11.5, 0.3), loc=(side * 2.5, -0.4, z), color="wood_dark"))
    for (x, y) in ((-1.8, -4.2), (1.8, -4.2), (-1.8, 3.6), (1.8, 3.6)):     # legs: lashed timbers
        p.append(rod((x, y, 4.6), (x * 1.1, y + 0.4, 0.0), 0.4, color="wood_dark", segs=10))
        p.append(box((1.2, 1.4, 0.4), loc=(x * 1.1, y + 0.4, 0.2), color="wood", bevel=0.05))
    for (x, y) in ((-2.3, -3.6), (2.3, -3.6), (-2.3, 3.0), (2.3, 3.0)):     # barrel-wheels on axles
        p.append(cyl(0.9, 0.6, loc=(x * 1.25, y, 0.9), rot=(0, 90, 0), color="wood", segs=16))
        p.append(torus(0.9, 0.06, loc=(x * 1.25, y, 0.9), rot=(0, 90, 0), color="rust", seg=16, seg2=4))
    p.append(box((2.4, 4.0, 3.4), loc=(0, -6.4, 9.6), rot=(-35, 0, 0), color="wood", bevel=0.1))   # neck: a stood-up door
    p.append(box((2.2, 4.4, 2.0), loc=(0, -8.4, 12.0), rot=(-15, 0, 0), color="wood_light", bevel=0.12))
    for x in (-0.7, 0.7):
        p.append(cone(0.5, 1.4, loc=(x, -7.4, 13.4), rot=(-10, 0, 0), color="wood", segs=4))
        p.append(cyl(0.15, 0.1, loc=(x * 1.6, -9.0, 12.4), rot=(0, 90, 0), color="soot", segs=10))
    for k in range(10):                                                   # rope mane and tail
        p.append(tube([(0, -6.0 - k * 0.3, 11.2 - k * 0.15), (rnd.uniform(-.3, .3), -5.6 - k * 0.3, 9.6 - k * 0.15)], 0.06, color="burlap", segs=4))
    for k in range(6):
        p.append(tube([(0, 6.0, 7.2), (rnd.uniform(-.6, .6), 7.0, 5.0), (rnd.uniform(-.6, .6), 6.8, 2.8)], 0.07, color="burlap", segs=4, smooth=2))
    p.append(box((1.6, 2.0, 0.15), loc=(0, 1.0, 4.25), color="wood_dark", bevel=0.03))   # belly hatch
    p.append(torus(0.18, 0.04, loc=(0, 1.6, 4.15), color="iron", seg=10, seg2=4))
    K.export_asset(p, "Wooden_Horse", gcat("The Grey-Eyed Strategist"), origin="bottom",
                   roblox="Mission vehicle: hide inside (belly hatch) to be carried into the Forgotten fortress. Built from "
                          "pallets, doors and barrels.", notes="~13 tall, 15 long.")


@builder
def Strategist_Echo():
    s = 7.6 / 6
    F = god_echo(H=7.6, shoulders=1.0, hips=0.95, girth=0.95, robe="cloth_white", robe_flare=1.15, robe_folds=12, hair="long",
                 hair_col="msn_godash", head=None, arm_l=(25, 45, 40), arm_r=(25, 70, -10), fists=(True, True), seed=78)
    j = F.j
    c = _human_head(F, j["neck_top"], s, "msn_godash", ST, "long", "msn_godash", None, True, 1.0, 5)
    helm = lathe([(0.0, -0.05), (0.36, -0.05), (0.38, 0.15), (0.3, 0.38), (0.0, 0.45)], color="msn_whitegold", segs=22, scale=(s, s * 1.05, s))
    move(helm, loc=tuple(c + V(0, 0.03 * s, 0.1 * s)))
    F.add(helm, "Head")
    F.add(box((0.08 * s, 0.1 * s, 0.4 * s), loc=tuple(c + V(0, -0.36 * s, 0.0)), color="msn_whitegold"), "Head")
    crest = slab([(-0.7, 0.0), (0.7, 0.0), (0.6, 0.45), (0.0, 0.7), (-0.6, 0.45)], 0.08, color="cloth_red", rot=(90, 0, 90))
    move(crest, scale=(1, s, s), loc=tuple(c + V(0, 0.05 * s, 0.5 * s)))
    F.add(crest, "Head")
    F.add(sphere(0.62 * s, loc=tuple(j["chest"] + V(0, -0.12 * s, 0.1 * s)), color="msn_whitegold", segs=16, rings=10, scale=(1.0, 0.7, 1.0)), "UpperTorso")
    sh = [cyl(1.15 * s, 0.18 * s, rot=(90, 0, 0), color="msn_whitegold", segs=28), torus(1.15 * s, 0.07 * s, rot=(90, 0, 0), color="msn_gold_old", seg=28, seg2=5)]
    owl = sphere(0.35 * s, loc=(0, -0.12 * s, 0), color="msn_gold_old", segs=12, rings=8, scale=(1, 0.3, 1.2))
    sh.append(owl)
    for x in (-0.12, 0.12):
        sh.append(sphere(0.07 * s, loc=(x * s, -0.2 * s, 0.12 * s), color=WG, segs=8, rings=6))
    for o in sh:
        move(o, rot=(0, 0, 75), loc=tuple(j["elL"].lerp(j["wrL"], 0.5) + V(0.3 * s, -0.15 * s, 0)))
    F.add(sh, "LeftLowerArm")
    g = grip_point(F, "R")
    sp = [cyl(0.07 * s, 8.0 * s, loc=(0, 0, 1.6 * s), color="wood_dark", segs=10)]
    sp.append(blade([(0.0, -0.15), (0.8, -0.18), (1.3, 0.0), (0.8, 0.18), (0.0, 0.15)], thickness=0.08, flat=0.4, color="msn_whitegold"))
    move(sp[-1], scale=(s, s, s), rot=(90, -90, 0), loc=(0, 0, 5.6 * s))
    for o in sp:
        move(o, rot=(-10, 0, 0), loc=tuple(g))
    F.add(sp, "RightHand")
    export_fig(F, "Strategist_Echo", gcat("The Grey-Eyed Strategist"),
               "Rigged final-trial avatar (R15 bones): the grey-eyed strategist in crested helm, owl-boss shield and "
               "spear. Sees every move first. Shield eyes, eyes and seams are _Glow (Neon).")


# =====================================================================================================
# THE SMITH OF THE BURNING MOUNTAIN - Thrown from Heaven
# =====================================================================================================
@builder
def Volcanic_Anvil():
    p = []
    blk = rock(2.4, loc=(0, 0, 0.9), color="msn_basalt", seed=80, subdiv=3, jitter=0.15, scale=(1.3, 1.0, 0.5), flat_bottom=True)
    p.append(blk)
    for line in ([(-2.5, -1.2, 0.6), (-1.0, -1.9, 0.8), (0.8, -1.8, 0.5), (2.4, -1.0, 0.7)], [(-1.5, 1.6, 0.9), (0.0, 2.0, 0.6), (1.8, 1.4, 0.9)]):
        p.append(tube(line, 0.09, color="glow_ember", segs=4))
    p.append(box((1.1, 0.8, 0.4), loc=(0, 0, 2.15), color="iron", bevel=0.05))
    p.append(box((0.6, 0.5, 0.5), loc=(0, 0, 2.55), color="iron", bevel=0.05, taper=(1.4, 1.2)))
    p.append(box((1.9, 0.75, 0.42), loc=(0.15, 0, 3.0), color="iron", bevel=0.06))
    horn = cone(0.36, 1.1, color="iron", segs=12)
    move(horn, rot=(0, -90, 0))
    scale_xy(horn, 1.0, 0.85)
    move(horn, loc=(-1.35, 0, 3.05))
    p.append(horn)
    p.append(box((1.0, 0.5, 0.1), loc=(0.4, 0, 3.26), color="glow_fire"))
    hm = [cyl(0.07, 1.8, loc=(0, 0, 0), color="wood_dark", segs=8), box((0.3, 0.3, 0.75), loc=(0, 0, 0.9), rot=(0, 90, 0), color="steel_dark", bevel=0.04)]
    for o in hm:
        move(o, rot=(0, 60, 15), loc=(1.4, 0.6, 2.6))
    p += hm
    for side in (-1, 1):
        p.append(rod((2.0, -0.6 + side * 0.08, 0.8), (2.6, -0.8 + side * 0.15, 2.6), 0.04, color="iron"))
    K.export_asset(p, "Volcanic_Anvil", gcat("The Smith of the Burning Mountain"), origin="bottom",
                   roblox="Anchored forging station for the shield, net and throne trials. Lava cracks and the hot "
                          "workpiece are _Glow (Neon).")


@builder
def Trap_Throne():
    p = []
    p.append(box((4.0, 3.6, 0.5), loc=(0, 0.2, 0.25), color="msn_whitegold", bevel=0.08))
    p.append(box((2.8, 2.4, 1.6), loc=(0, 0.3, 1.3), color="msn_whitegold", bevel=0.12))
    p.append(box((2.5, 2.1, 0.35), loc=(0, 0.25, 2.25), color="cloth_red", bevel=0.15, segments=3))
    back = slab([(-1.4, 0), (1.4, 0), (1.4, 3.4), (0.9, 4.2), (0.0, 4.8), (-0.9, 4.2), (-1.4, 3.4)], 0.4, color="msn_whitegold", rot=(90, 0, 0), loc=(0, 1.4, 2.1))
    p.append(back)
    for k in range(7):                                                   # sunburst inlay
        a = math.radians(15 + k * 25)
        p.append(box((0.06, 0.05, 1.2), loc=(math.cos(a) * 0.7, 1.15, 4.6 + math.sin(a) * 0.7 - 0.6), rot=(0, 90 - math.degrees(a), 0), color="topaz"))
    p.append(sphere(0.3, loc=(0, 1.15, 4.0), color="ruby", segs=12, rings=8))
    for x in (-1.5, 1.5):
        p.append(box((0.3, 2.2, 0.3), loc=(x, 0.3, 2.9), color="msn_whitegold", bevel=0.05))
        p.append(sphere(0.25, loc=(x, -0.8, 2.95), color="msn_whitegold", segs=10, rings=8))
        # hidden clamps (open) in the armrests
        cl = torus(0.4, 0.06, color="steel", seg=16, seg2=4, arc=200)
        move(cl, rot=(0, 90, 0), loc=(x, 0.2, 3.1))
        p.append(cl)
    for x in (-0.6, 0.6):
        cl = torus(0.35, 0.06, color="steel", seg=16, seg2=4, arc=200)
        move(cl, rot=(90, 0, 0), loc=(x, -0.9, 0.9))
        p.append(cl)
    p.append(box((0.1, 2.0, 0.05), loc=(0, 0.2, 2.45), color=WG))
    K.export_asset(p, "Trap_Throne", gcat("The Smith of the Burning Mountain"), origin="bottom",
                   roblox="Forged throne: seizes the first enemy who comes near (clamps in the arms and legs). Seat seam "
                          "light is _Glow (Neon). Used to trap the Forgotten god that mocked the smith.")


@builder
def Bronze_Giant():
    s = 18.0 / 6
    F = humanoid(H=18.0, shoulders=1.2, girth=1.15, skin="bronze", shirt="bronze", pants="bronze", shoes="bronze", hand_col="bronze",
                 head=lambda F, nt, s: _bronze_head(F, nt, s), arm_l=(20, 20, 30), arm_r=(18, 30, 40), leg_l=(6, 8, 10), leg_r=(6, -6, 6),
                 fists=(True, True), seed=81, muscle=0.7, limb=1.15)
    j = F.j
    for r in range(5):                                                   # segmented plate bands
        F.add(torus(0.62 * s - r * 0.02 * s, 0.07 * s, loc=tuple(V(0, j["waist"].y, j["waist"].z + 0.35 * s + r * 0.25 * s)), color="msn_bronze_old",
                    seg=24, seg2=5, scale=(1.05, 0.8, 1.0)), "UpperTorso")
    for nm in ("L", "R"):
        bn = "Left" if nm == "L" else "Right"
        for key, bone in (("sh", "UpperArm"), ("el", "LowerArm"), ("knee", "LowerLeg"), ("hip", "UpperLeg")):
            F.add(torus(0.28 * s, 0.06 * s, loc=tuple(j[key + nm]), color="msn_bronze_old", seg=16, seg2=4), bn + bone)
    # the single vein of ichor down the right leg (its weakness), and a bolt at the ankle
    F.add(tube([tuple(j["hipR"] + V(-0.15 * s, -0.25 * s, 0)), tuple(j["kneeR"] + V(-0.1 * s, -0.22 * s, 0)), tuple(j["ankleR"] + V(0, -0.18 * s, 0.1 * s))],
               0.05 * s, color=WG, segs=5, smooth=2), "RightLowerLeg")
    F.add(cyl(0.12 * s, 0.15 * s, loc=tuple(j["ankleR"] + V(0, -0.2 * s, 0.05 * s)), rot=(90, 0, 0), color="steel_dark", segs=10), "RightFoot")
    F.add(cyl(0.45 * s, 0.1 * s, loc=tuple(j["chest"] + V(0, -0.55 * s, 0.1 * s)), rot=(90, 0, 0), color=WG, segs=18), "UpperTorso")
    export_fig(F, "Bronze_Giant", gcat("The Smith of the Burning Mountain"),
               "Rigged final-trial boss (R15 bones), 18 studs: the bronze guardian of the forge. Weak point: the ichor "
               "vein and ankle bolt (vein, chest core and eyes are _Glow).")


def _bronze_head(F, nt, s):
    c = nt + V(0, -0.02 * s, 0.42 * s)
    h = lathe([(0.0, -0.4), (0.3, -0.38), (0.34, -0.1), (0.33, 0.2), (0.26, 0.38), (0.0, 0.45)], color="bronze", segs=20, scale=(s, s * 1.08, s))
    move(h, loc=tuple(c))
    F.add(h, "Head")
    F.add(box((0.5 * s, 0.08 * s, 0.08 * s), loc=tuple(c + V(0, -0.34 * s, 0.05 * s)), color=WG), "Head")
    F.add(box((0.06 * s, 0.1 * s, 0.8 * s), loc=tuple(c + V(0, -0.33 * s, 0.1 * s)), color="msn_bronze_old"), "Head")
    for k in range(5):
        F.add(box((0.05 * s, 0.06 * s, 0.03 * s), loc=tuple(c + V(-0.1 * s + k * 0.05 * s, -0.33 * s, -0.2 * s)), color="soot"), "Head")
    F.j["head_c"] = c


# =====================================================================================================
# THE FEATHERED SERPENT - The Fifth Sun
# =====================================================================================================
@builder
def Pyramid_Summit_Shrine():
    p = []
    for k, (w, h) in enumerate(((16.0, 1.6), (13.0, 1.6), (10.0, 1.6))):
        p.append(box((w, w, h), loc=(0, 0, k * 1.6 + h / 2), color="msn_egg_stone" if k % 2 else "stone", bevel=0.1))
    for k in range(5):                                                 # stair down the front
        p.append(box((3.0, 1.0, 0.5), loc=(0, -5.5 - k * 0.6, 4.6 - k * 0.5), color="stone", bevel=0.05))
    p.append(box((6.0, 5.0, 4.0), loc=(0, 1.0, 6.8), color="msn_egg_stone", bevel=0.1))
    p.append(box((2.0, 0.6, 3.0), loc=(0, -1.6, 6.3), color="soot"))
    p.append(box((6.8, 5.8, 0.8), loc=(0, 1.0, 9.2), color="stone", bevel=0.08))
    for k in range(6):
        p.append(box((1.0, 0.3, 1.0), loc=(-2.5 + k * 1.0, -1.6, 8.3), color="stone_dark", bevel=0.05))
    for x in (-2.2, 2.2):
        hd = skin_body([(x, -1.3, 4.9), (x, -2.4, 5.0)], [(0, 1)], [0.6, 0.45], color="stone", subdiv=2, name="snakehead")
        p.append(hd)
        p.append(cone(0.08, 0.3, loc=(x + 0.15, -2.6, 4.75), rot=(180, 0, 0), color="stone", segs=5))
    p.append(rock(5.0, loc=(5.0, -3.0, 0.0), color="sand", seed=8, subdiv=3, scale=(1.4, 1.0, 0.35)))
    rnd = random.Random(8)
    for k in range(8):
        c = cone(rnd.uniform(0.2, 0.4), rnd.uniform(1.0, 2.0), color="glass_sand", segs=5)
        move(c, rot=(rnd.uniform(-30, 30), rnd.uniform(-30, 30), 0), loc=(rnd.uniform(-8, 8), rnd.uniform(-8, -5), 1.0))
        p.append(c)
    K.export_asset(p, "Pyramid_Summit_Shrine", gcat("The Feathered Serpent"), origin="bottom",
                   roblox="Anchored trigger: the top of the stepped pyramid buried in the glass (ordinary, no glow). Stand "
                          "at the summit at dawn on five real days.", notes="16 x 16 base; the rest is buried in Terrain.")


@builder
def Ballcourt_Ring():
    p = []
    wall = box((12.0, 3.0, 9.0), loc=(0, 1.5, 4.5), color="stone", bevel=0.12)
    p.append(wall)
    p.append(wedge((12.0, 3.0, 3.0), loc=(0, -1.5, 1.5), rot=(0, 0, 180), color="msn_egg_stone"))
    ring = torus(1.4, 0.45, loc=(0, -0.3, 7.0), rot=(90, 0, 0), color="stone", seg=24, seg2=10)
    p.append(ring)
    for k in range(8):
        a = 2 * math.pi * k / 8
        p.append(box((0.2, 0.3, 0.5), loc=(math.cos(a) * 1.4, -0.8, 7.0 + math.sin(a) * 1.4), rot=(0, -math.degrees(a), 0), color="stone_dark"))
    p.append(box((12.4, 3.4, 0.6), loc=(0, 1.5, 9.3), color="stone_dark", bevel=0.06))
    K.export_asset(p, "Ballcourt_Ring", gcat("The Feathered Serpent"), origin="bottom",
                   roblox="Anchored ballgame wall: knock the heavy ball through the stone ring without hands.")


@builder
def Ballgame_Ball():
    p = [sphere(1.0, loc=(0, 0, 1.0), color="rubber", segs=24, rings=16)]
    for k in range(3):
        p.append(torus(1.0, 0.03, loc=(0, 0, 1.0), rot=(k * 60, 90, 0), color="soot", seg=30, seg2=3))
    K.export_asset(p, "Ballgame_Ball", gcat("The Feathered Serpent"), origin="bottom", tex=256,
                   roblox="Physics ball (unanchored, heavy). Hips, knees, shoulders and weapons only.")


@builder
def Bundle_of_Old_World_Bones():
    p = []
    for k, (x, y, a) in enumerate(((0, 0, 0), (0.25, 0.1, 8), (-0.25, 0.05, -6), (0.1, -0.2, 14))):
        b = lathe([(0.14, -1.2), (0.2, -1.1), (0.09, -0.9), (0.08, 0.9), (0.2, 1.1), (0.14, 1.2)], color="bone", segs=10)
        move(b, rot=(0, 90, a), loc=(x, y, 0.4 + 0.15 * (k % 2)))
        p.append(b)
        for sx in (-1.2, 1.2):
            p.append(sphere(0.18, loc=(x + sx * math.cos(math.radians(a)), y + sx * math.sin(math.radians(a)), 0.4 + 0.15 * (k % 2)), color="bone", segs=8, rings=6))
    for x in (-0.6, 0.6):
        p.append(torus(0.42, 0.05, loc=(x, 0, 0.5), rot=(0, 90, 0), color="burlap", seg=14, seg2=4))
    p.append(sphere(0.35, loc=(0.0, -0.35, 0.95), color="bone", segs=12, rings=8, scale=(0.9, 1.1, 0.9)))
    for x in (-0.12, 0.12):
        p.append(sphere(0.08, loc=(x, -0.62, 1.0), color="soot", segs=6, rings=4))
    K.export_asset(p, "Bundle_of_Old_World_Bones", gcat("The Feathered Serpent"), origin="bottom", tex=256,
                   roblox="Carryable (several scattered across the Wound); bring them back to the pyramid.")


@builder
def Maize_Sprout():
    p = [ground_disc(0.5, 0.15, "dirt", seed=3)]
    p.append(cyl(0.03, 0.6, loc=(0, 0, 0.35), color="msn_vine", segs=6))
    for k, (a, h) in enumerate(((0, 0.5), (140, 0.4), (260, 0.55))):
        lf = tube([(0, 0, 0.2 + k * 0.08), (math.cos(math.radians(a)) * 0.2, math.sin(math.radians(a)) * 0.2, 0.45 + k * 0.05),
                   (math.cos(math.radians(a)) * 0.35, math.sin(math.radians(a)) * 0.35, 0.3 + k * 0.05)], [0.05, 0.04, 0.005], color="leaf", segs=5, flat=0.2)
        p.append(lf)
    K.export_asset(p, "Maize_Sprout", gcat("The Feathered Serpent"), origin="bottom", tex=256,
                   roblox="Planted mission marker (x5, one per region); all must sprout on the same day.")


def _jaguar_head(F, nt, s):
    c = nt + V(0, -0.05 * s, 0.42 * s)
    tip = c + V(0, -0.45 * s, -0.12 * s)
    F.add(skin_body([tuple(nt), tuple(c), tuple(tip)], [(0, 1), (1, 2)], [(0.2 * s, 0.2 * s), (0.34 * s, 0.33 * s), (0.2 * s, 0.17 * s)],
                    color="msn_jaguar", subdiv=2, name="jh"), "Head")
    F.add(sphere(0.06 * s, loc=tuple(tip + V(0, -0.15 * s, 0.03 * s)), color="soot", segs=6, rings=4), "Head")
    for x in (-1, 1):
        F.add(sphere(0.06 * s, loc=tuple(c + V(x * 0.15 * s, -0.27 * s, 0.08 * s)), color=WG, segs=8, rings=6, scale=(1.3, 0.6, 0.8)), "Head")
        F.add(sphere(0.12 * s, loc=tuple(c + V(x * 0.26 * s, 0.05 * s, 0.28 * s)), color="msn_jaguar", segs=8, rings=6, scale=(1, 0.5, 1)), "Head")
        F.add(cone(0.035 * s, 0.18 * s, loc=tuple(tip + V(x * 0.08 * s, -0.05 * s, -0.17 * s)), rot=(180, 0, 0), color="tooth", segs=5), "Head")
    F.j["head_c"] = c


@builder
def Black_Jaguar_God():
    s = 7.8 / 6
    F = humanoid(H=7.8, shoulders=1.15, girth=1.0, hunch=14, skin="msn_jaguar", shirt="msn_jaguar", pants="msn_jaguar", shoes="msn_jaguar",
                 head=_jaguar_head, arm_l=(30, 35, 40), arm_r=(25, 45, 50), leg_l=(10, 20, 30), leg_r=(10, -5, 15), fists=(False, False),
                 seed=82, muscle=0.6, lumpy=0.03)
    j = F.j
    F.add(cyl(0.45 * s, 0.1 * s, loc=tuple(j["chest"] + V(0, -0.58 * s, 0.05 * s)), rot=(90, 0, 0), color="obsidian", segs=20), "UpperTorso")
    F.add(torus(0.46 * s, 0.05 * s, loc=tuple(j["chest"] + V(0, -0.6 * s, 0.05 * s)), rot=(90, 0, 0), color="msn_gold_old", seg=20, seg2=4), "UpperTorso")
    for k in range(4):                                                     # smoke curling off the mirror-heart
        a = k * 1.5
        st = j["chest"] + V(math.cos(a) * 0.2 * s, -0.65 * s, 0.1 * s)
        F.add(tube([tuple(st), tuple(st + V(math.cos(a) * 0.3 * s, -0.4 * s, 0.6 * s)), tuple(st + V(math.cos(a) * 0.1 * s, -0.6 * s, 1.3 * s))],
                   [0.06 * s, 0.1 * s, 0.01 * s], color="ash_dark", segs=6, smooth=2), "UpperTorso")
    rnd = random.Random(82)
    for k in range(30):                                                    # faint rosettes
        o = rnd.choice([j["chest"], j["waist"], j["shL"], j["shR"], j["hipL"], j["hipR"]])
        F.add(torus(0.08 * s, 0.02 * s, loc=tuple(o + V(rnd.uniform(-.4, .4) * s, -0.4 * s, rnd.uniform(-.3, .3) * s)), rot=(90, 0, 0), color="soot",
                    seg=8, seg2=3))
    for nm in ("L", "R"):
        for k in range(4):
            F.add(cone(0.03 * s, 0.22 * s, loc=tuple(j["he" + nm] + V((k - 1.5) * 0.06 * s, -0.08 * s, -0.12 * s)), rot=(160, 0, 0), color="obsidian", segs=5),
                  ("Left" if nm == "L" else "Right") + "Hand")
    t0 = j["pelvis"] + V(0, 0.45 * s, 0)
    F.add(tube([tuple(t0), tuple(t0 + V(0.2 * s, 1.0 * s, -0.8 * s)), tuple(t0 + V(0.5 * s, 1.8 * s, -1.0 * s)), tuple(t0 + V(0.6 * s, 2.4 * s, -0.4 * s))],
               [0.13 * s, 0.11 * s, 0.09 * s, 0.05 * s], color="msn_jaguar", segs=8, smooth=3), "LowerTorso")
    F.add(cloth(1.4 * s, 1.4 * s, nx=6, ny=6, color="cloth_white", thickness=0.04 * s, shape=lambda u, v: (0, -0.3 * s * math.sin(u * math.pi), 0),
                loc=tuple(V(0, j["waist"].y - 0.45 * s, j["waist"].z - 0.15 * s))), "LowerTorso")
    export_fig(F, "Black_Jaguar_God", gcat("The Feathered Serpent"),
               "Rigged final-trial boss (R15 bones + tail): the black jaguar god with a smoking obsidian mirror for a "
               "heart; steals the player's shadow. Eyes are _Glow (Neon).")


# =====================================================================================================
# THE SHAPESHIFTING TRICKSTER - The Binding
# =====================================================================================================
@builder
def Binding_Rock():
    p = []
    p.append(rock(4.0, loc=(0, 0, 0.8), color="stone_dark", seed=90, subdiv=3, jitter=0.2, scale=(1.4, 0.9, 0.4), flat_bottom=True))
    over = rock(3.5, loc=(0, 3.0, 7.5), color="stone_dark", seed=91, subdiv=3, jitter=0.25, scale=(1.4, 1.0, 0.45))
    p.append(over)
    p.append(rock(2.0, loc=(4.5, 3.0, 3.5), color="stone", seed=92, subdiv=2, scale=(0.8, 1.0, 1.8)))
    F = humanoid(H=6.6, skin="msn_godash", shirt="cloth_grey", pants="cloth_grey", shoes="leather_dark", eyes="ink", hair="wild", hair_col="fur_red",
                 arm_l=(80, -10, 10), arm_r=(80, -10, 10), leg_l=(8, 0, 5), leg_r=(8, 0, 5), seed=93)
    for o in F.parts:
        move(o, rot=(-90, 0, 0))
        move(o, rot=(0, 0, 90), loc=(-0.6, -0.2, 2.75))
    p += F.parts
    for (a, b) in (((-3.5, 1.6, 2.6), (-4.6, 2.6, 1.0)), ((-3.5, -1.6, 2.6), (-4.6, -2.6, 1.0)), ((3.6, 0.5, 2.6), (4.8, 1.8, 1.0)),
                   ((3.6, -0.5, 2.6), (4.8, -1.8, 1.0)), ((0.0, 0.0, 2.9), (0.0, -3.0, 0.8))):
        p += chain([a, b], link=0.4, wire=0.07, color="iron", max_links=10)
    path = [(-1.0, 1.8, 6.8), (0.5, 1.4, 6.4), (1.5, 2.2, 6.2), (3.0, 1.5, 6.6), (4.0, 2.6, 6.8), (4.6, 3.5, 6.0)]
    S = serpent([(-1.6, 0.4, 6.4)] + path, r=0.5, col="msn_snake", head_scale=1.2, eyes="glow_green", jaw_open=0.5)
    p += S.parts
    for k in range(4):
        p.append(sphere(0.07, loc=(-2.4, 0.0, 5.6 - k * 0.6), color="glow_green", segs=6, rings=4, scale=(1, 1, 1.5)))
    K.export_asset(p, "Binding_Rock", gcat("The Shapeshifting Trickster"), origin="bottom",
                   roblox="Anchored trigger in a Reach cave: the bound figure under a venom-dripping serpent. Hold the "
                          "Venom_Bowl under the drip all night. Venom drops are _Glow (Neon, green).")


@builder
def Venom_Bowl():
    p = [lathe([(0.0, 0.0), (0.3, 0.0), (0.45, 0.08), (0.7, 0.3), (0.78, 0.55), (0.72, 0.58), (0.62, 0.35), (0.0, 0.12)], color="bronze", segs=24)]
    p.append(cyl(0.58, 0.04, loc=(0, 0, 0.42), color="glow_green", segs=20))
    for x in (-0.82, 0.82):
        p.append(torus(0.12, 0.03, loc=(x, 0, 0.5), rot=(90, 0, 0), color="bronze", seg=10, seg2=4))
    K.export_asset(p, "Venom_Bowl", gcat("The Shapeshifting Trickster"), origin="bottom", tex=256,
                   roblox="Held trigger item (grip the handles). The caught venom is _Glow (Neon); tilt-spill on movement.")


@builder
def Giants_Stallion():
    F = quadruped(L=10.0, H=8.0, W=1.0, fur="fur_grey", leg_col="fur_grey", paw_col="horn", eyes="ink", head="horse", tail=0.0, hoof=True,
                  leg_t=0.95, chest=1.1, lumpy=0.04, seed=94, neck_up=1.0, stride=0.8)
    s = 8.0 / 3.0
    j = F.j
    rnd = random.Random(94)
    for i in range(14):
        t = i / 13
        p0 = j["neck0"].lerp(j["head_c"], t) + V(0, 0.15 * s, 0.3 * s)
        F.add(tube([tuple(p0), tuple(p0 + V(rnd.uniform(-0.2, 0.2), 0.4 * s, -0.5 * s))], [0.1 * s, 0.01 * s], color="fur_dark", segs=5, flat=0.4),
              "Neck" if t < 0.8 else "Head")
    t0 = j["hips"] + V(0, 1.0 * s, 0.1 * s)
    F.add(tube([tuple(t0), tuple(t0 + V(0, 0.6 * s, -0.6 * s)), tuple(t0 + V(0.1 * s, 0.9 * s, -1.8 * s))], [0.2 * s, 0.25 * s, 0.05 * s], color="fur_dark",
               segs=8, smooth=2, flat=0.5), "Spine")
    F.add(chain([tuple(j["head_c"] + V(0, -0.5 * s, -0.4 * s)), tuple(j["chest"] + V(0.3 * s, -0.6 * s, -0.6 * s))], link=0.3 * s, wire=0.04 * s,
                color="iron", max_links=8), "Head")
    export_fig(F, "Giants_Stallion", gcat("The Shapeshifting Trickster"),
               "Rigged (quadruped bones), 8 studs at the shoulder: the giant's horse that wrecks the wall overnight in "
               "the old wager.")


@builder
def Trickster_Echo():
    s = 7.0 / 6
    F = god_echo(H=7.0, shoulders=0.95, girth=0.85, hips=0.9, hair="wild", hair_col="fur_red", pants="cloth_green", shoes="leather_dark",
                 arm_l=(35, 30, 60), arm_r=(25, 60, 70), leg_l=(10, 15, 20), leg_r=(8, -10, 10), fists=(False, True), seed=95, nose=1.2)
    j = F.j
    c = j["head_c"]
    for x in (-1, 1):
        F.add(tube([tuple(c + V(x * 0.2 * s, 0.05 * s, 0.25 * s)), tuple(c + V(x * 0.45 * s, 0.1 * s, 0.55 * s)), tuple(c + V(x * 0.4 * s, 0.25 * s, 0.9 * s))],
                   [0.07 * s, 0.05 * s, 0.01 * s], color="horn", segs=6, smooth=2), "Head")
    patch = cloak(F, s, "msn_quilt", length=4.6 * s, width=2.2, flare=0.9, wrap=0.6, seed=7)
    for nm in ("L", "R"):
        cuff = torus(0.2 * s, 0.06 * s, color="iron", seg=14, seg2=5)
        orient(cuff, j["wr" + nm] - j["el" + nm], j["wr" + nm])
        F.add(cuff, ("Left" if nm == "L" else "Right") + "LowerArm")
        F.add(chain([tuple(j["wr" + nm]), tuple(j["wr" + nm] + V(0.2 * s, 0.2 * s, -0.8 * s))], link=0.25 * s, wire=0.04 * s, color="iron", max_links=4),
              ("Left" if nm == "L" else "Right") + "LowerArm")
    g = grip_point(F, "R")
    dart = [cyl(0.02 * s, 0.9 * s, loc=(0, 0, 0.3 * s), color="msn_olive_leaf", segs=5), cone(0.03 * s, 0.2 * s, loc=(0, 0, 0.85 * s), color=WG, segs=5)]
    for k in range(3):
        dart.append(sphere(0.05 * s, loc=(0.06 * s, 0, 0.1 * s + k * 0.12 * s), color="pearl", segs=6, rings=4))
    for o in dart:
        move(o, rot=(-60, 0, 0), loc=tuple(g))
    F.add(dart, "RightHand")
    F.add(sphere(0.15 * s, loc=tuple(F.j["heL"] + V(0, -0.1 * s, 0.1 * s)), color=WG, segs=10, rings=6), "LeftHand")
    export_fig(F, "Trickster_Echo", gcat("The Shapeshifting Trickster"),
               "Rigged final-trial avatar (R15 bones): the shapeshifter's echo with a mistletoe dart, broken chains and "
               "a patchwork cloak; surround him with silent illusions. Glints and seams are _Glow (Neon).")


# =====================================================================================================
# THE SUN WHO SAILS - The Serpent of Chaos
# =====================================================================================================
@builder
def Golden_Barque():
    p = []
    hull = lathe([(0.0, -16.0), (1.2, -14.0), (3.0, -9.0), (3.8, -3.0), (3.9, 2.0), (3.4, 9.0), (1.6, 14.0), (0.0, 16.0)], color="msn_whitegold", segs=20)
    move(hull, rot=(90, 0, 0))
    for v in hull.data.vertices:
        if v.co.z > 0.6:
            v.co.z = 0.6 + (v.co.z - 0.6) * 0.15
        v.co.z *= 0.75
    move(hull, loc=(0, 0, 2.2))
    p.append(hull)
    for side in (-1, 1):                                                   # curled bundle-prow and stern
        p.append(tube([(0, side * 15.0, 2.5), (0, side * 16.8, 5.0), (0, side * 16.6, 8.0), (0, side * 15.4, 9.4), (0, side * 14.6, 8.6)],
                      [0.9, 0.8, 0.6, 0.45, 0.3], color="msn_whitegold", segs=12, smooth=3))
        for k in range(6):
            t = torus(0.85 - k * 0.06, 0.08, color="msn_gold_old", seg=14, seg2=4)
            orient(t, V(0, side, 0.6), V(0, side * (15.2 + k * 0.25), 2.8 + k * 0.6))
            p.append(t)
    p.append(box((6.8, 26.0, 0.35), loc=(0, 0, 2.75), color="wood_light", bevel=0.05))
    p.append(box((4.0, 5.0, 3.2), loc=(0, 4.0, 4.5), color="msn_whitegold", bevel=0.12))     # deck shrine
    p.append(box((4.6, 5.6, 0.4), loc=(0, 4.0, 6.3), color="msn_gold_old", bevel=0.06))
    p.append(box((1.6, 0.2, 2.2), loc=(0, 1.45, 4.2), color="soot"))
    p.append(cyl(0.3, 10.0, loc=(0, -3.0, 7.8), color="msn_whitegold", segs=12))
    p.append(cyl(3.0, 0.5, loc=(0, -3.0, 13.6), rot=(90, 0, 0), color=WG, segs=32))
    p.append(torus(3.1, 0.25, loc=(0, -3.0, 13.6), rot=(90, 0, 0), color="msn_gold_old", seg=32, seg2=6))
    for side in (-1, 1):
        for k in range(4):
            a = 0.4 + k * 0.5
            p.append(slab([(0, 0), (1.8, 0.4), (3.0, 0.0), (1.8, -0.3)], 0.08, color="msn_gold_old", rot=(90, 0, side * 90 + side * 20),
                          loc=(side * 3.1, -3.0, 13.6 + (k - 1.5) * 0.6)))
    for k in range(6):                                                     # oars
        y = -9.0 + k * 3.2
        for side in (-1, 1):
            p.append(rod((side * 3.6, y, 3.0), (side * 7.5, y + 1.0, -0.4), 0.1, color="wood"))
            p.append(box((0.15, 0.7, 1.4), loc=(side * 7.6, y + 1.0, -0.8), rot=(0, side * 20, 0), color="wood"))
    p.append(rod((0, 13.0, 3.0), (0, 15.0, 6.0), 0.15, color="wood_dark"))
    p.append(box((0.2, 1.2, 2.5), loc=(0, 15.2, 4.5), color="wood_dark", bevel=0.04))
    K.export_asset(p, "Golden_Barque", gcat("The Sun Who Sails"), origin="bottom",
                   roblox="Mission vessel and final arena (the serpent coils round it; fight on the deck at z=2.9). Sails "
                          "the night sky from star to star. Sun disc is _Glow (Neon).", notes="~34 long (Y), 15 tall.")


@builder
def Serpent_of_Chaos():
    pts = []
    for i in range(52):
        t = i / 51
        a = t * 2.6 * 2 * math.pi
        R = 9.0 + 3.0 * t
        pts.append((math.cos(a) * R, math.sin(a) * R * 1.6, 3.0 + 7.0 * (1 - t) + 1.5 * math.sin(a * 2)))
    head = [(-2.0, -18.0, 16.0), (2.0, -17.0, 14.0), (6.0, -15.0, 12.0)]
    F = serpent(head + pts, r=1.7, col="obsidian", belly="msn_snake", head_scale=1.4, eyes=WG, nbones=9, crest="obsidian", jaw_open=0.55)
    export_fig(F, "Serpent_of_Chaos", gcat("The Sun Who Sails"),
               "Rigged final-trial boss (Spine1-9, Head, Jaw): the serpent of chaos, posed in a ring sized to coil round "
               "the Golden_Barque. Eyes are _Glow (Neon). Rises three times in the night; the last fight is on deck.")


K.run_batch(BUILDERS)
