"""
Update 3 player animations (R15): swords, pistols and the 20 essence abilities.

Each animation is a list of keys (frame at 30 fps, controls, easing into the key). Controls (Roblox space,
X = right, Y = up, Z = back, character faces -Z, ground at Y = 0):
    hip   (x, y, z)        pelvis offset (Root joint translation)      hipr (pitch, yaw, roll)
    waist / neck (pitch, yaw, roll)                                     +pitch = bend forward, +yaw = turn left
    rf / lf (x, y, z, yaw, pitch)  ankle target and foot direction     (rest: (+-0.5, 0.3, 0))
    ra / la  arm: {"fk": (pitch, yaw, roll, elbow, wrist p, y, r)}  (left side mirrored: +roll = outwards)
              or  {"ik": grip point, "pole": elbow direction, and a hand direction:
                   "blade"+"edge" (sword), "aim"+"top" (pistol), "fingers"+"palm" (open hand) or none (straight wrist)}
Controls carry over from the key before. Easing names: io (smooth), i (accelerate into the key: strikes),
o (settle into the key: follow-through), l (linear).
"""
import numpy as np

import r15_rig as R
from r15_rig import Anim

FPS = 30


def f(n):
    return n / FPS


# ------------------------------------------------------------------ colours (DESIGN_DECISIONS.md)
FIRE, LIGHT, WATER, ACID = "#FF7A1A", "#FFE83D", "#3DA9FF", "#86FF3D"
SLASH, MUZZLE = "#BFF4FF", "#FFE08A"


# ------------------------------------------------------------------ helpers
def sw(grip, blade, edge=(0, 0, -1), pole=None):
    d = {"ik": grip, "blade": blade, "edge": edge}
    if pole is not None:
        d["pole"] = pole
    return d


def sw2(grip=None, blade=None, edge=None, off=0.42, pole=None):
    """Left hand on the handle, below the right fist (towards the pommel); follows the right hand every frame."""
    d = {"handle": off}
    if pole is not None:
        d["pole"] = pole
    return d


def gun(grip, aim=(0, 0, -1), top=(0, 1, 0), pole=(0.5, -1, 0.3)):
    return {"ik": grip, "aim": aim, "top": top, "pole": pole}


def hand(grip, fingers=None, palm=None, pole=None, side=1):
    d = {"ik": grip}
    if fingers is not None:
        d["fingers"] = fingers
        d["palm"] = palm if palm is not None else (-side, 0, 0)
    if pole is not None:
        d["pole"] = pole
    return d


def lh(grip, fingers=None, palm=None, pole=None):
    return hand(grip, fingers, palm, pole if pole is not None else (-0.5, -0.4, 0.8), side=-1)


def mx(p):
    """Mirror a point or direction to the other side (x -> -x)."""
    return (-p[0], p[1], p[2])


def fk(p=0, y=0, r=4, el=10, wp=0, wy=0, wr=0):
    return {"fk": (p, y, r, el, wp, wy, wr)}


RELAX = fk(0, 0, 5, 12)
REST_R, REST_L = (0.5, 0.3, 0.0, 0, 0), (-0.5, 0.3, 0.0, 0, 0)
NEUTRAL = {"hip": (0, 0, 0), "hipr": (0, 0, 0), "waist": (0, 0, 0), "neck": (0, 0, 0), "rf": REST_R, "lf": REST_L,
           "ra": RELAX, "la": RELAX}


def lift(foot, h=0.22, dz=0.0):
    x, y, z, yaw, p = foot
    return (x, y + h, z + dz, yaw, p)


def mid(a, b, h=0.22):
    m = tuple((np.array(a, float) + np.array(b, float)) / 2)
    return (m[0], m[1] + h, m[2], m[3], m[4])


# ------------------------------------------------------------------ sword
GUARD_GRIP, GUARD_BLADE = (0.95, 2.6, -1.05), (0.12, 0.78, -0.62)
SWORD_GUARD = dict(NEUTRAL, waist=(3, 0, 0), neck=(-3, 0, 0), ra=sw(GUARD_GRIP, GUARD_BLADE),
                   la=fk(14, 0, 14, 32))


def sword_set():
    A = []
    A.append(Anim("P_Sword_Equip", f(13), [
        (0, dict(NEUTRAL), "io"),
        (f(3), {"ra": sw((1.3, 2.2, -0.2), (0.25, -0.55, -0.8), (0, 0, 1)), "waist": (2, -6, 0)}, "io"),
        (f(8), {"ra": sw((0.85, 2.85, -1.2), (0.05, 0.92, -0.38)), "waist": (4, 4, 0), "neck": (-4, 0, 0),
                "la": fk(16, 0, 16, 36)}, "o"),
        (f(13), dict(SWORD_GUARD), "io"),
    ], priority="Action2", upper=True, markers=[("Show", f(3)), ("End", f(10))], uses="Sword",
        desc="Sword appears in the hand (Show) and swings up into guard."))

    idle = [(0, dict(SWORD_GUARD), "io"),
            (f(36), {"waist": (5, 1, 0), "neck": (-5, -1, 0),
                     "ra": sw((0.95, 2.66, -1.07), (0.16, 0.8, -0.58)), "la": fk(18, 0, 15, 36)}, "io")]
    A.append(Anim("P_Sword_Idle", f(72), idle, loop=True, priority="Action", upper=True, uses="Sword",
                  desc="Guard: blade up and forward, slow breathing. Upper body only."))

    # Slash 1: forehand, right to left, slightly descending. Left foot steps in, then back.
    lf_in = (-0.55, 0.3, -0.5, 6, 0)
    rf_piv = (0.5, 0.3, 0.0, -22, 0)
    s1 = [
        (0, dict(SWORD_GUARD), "io"),
        (f(2), {"lf": mid(REST_L, lf_in), "rf": rf_piv, "hip": (0.03, -0.1, 0.02)}, "io"),
        (f(4), {"lf": lf_in, "hip": (0.06, -0.2, 0.06), "hipr": (0, -18, 0), "waist": (2, -26, 0),
                "neck": (0, 30, 0), "ra": sw((1.5, 3.9, 0.3), (0.35, 0.55, 0.76), (-0.9, 0, -0.4)),
                "la": fk(40, 0, 25, 55)}, "io"),
        (f(6), {"hip": (-0.12, -0.32, -0.22), "hipr": (0, 14, 0), "waist": (8, 22, 0), "neck": (0, -24, 0),
                "ra": sw((0.1, 2.9, -1.75), (-0.76, -0.1, -0.64), (-0.6, 0, 0.8)),
                "la": fk(-22, 0, 35, 55)}, "i"),
        (f(9), {"hip": (-0.16, -0.34, -0.24), "hipr": (0, 22, 0), "waist": (12, 30, 0), "neck": (0, -28, 0),
                "ra": sw((-0.45, 2.55, -1.3), (-0.72, -0.36, 0.6), (0.2, 0, 1)),
                "la": fk(-28, 0, 40, 50)}, "o"),
        (f(11), {"lf": mid(lf_in, REST_L), "hip": (-0.06, -0.2, -0.1), "hipr": (0, 10, 0)}, "io"),
        (f(14), dict(SWORD_GUARD), "io"),
    ]
    A.append(Anim("P_Sword_Slash1", f(14), s1, priority="Action2", markers=[("Hit", f(6)), ("End", f(10))],
                  uses="Sword", glow=[(f(6), "tip", SLASH, 0.9)],
                  desc="Combo hit 1: forehand cut, right to left, with a step in."))

    rf_in = (0.48, 0.3, -0.48, -8, 0)
    lf_piv = (-0.5, 0.3, 0.0, 18, 0)
    s2 = [
        (0, dict(SWORD_GUARD), "io"),
        (f(2), {"rf": mid(REST_R, rf_in), "lf": lf_piv, "hip": (-0.03, -0.1, 0.02)}, "io"),
        (f(4), {"rf": rf_in, "hip": (-0.05, -0.22, 0.02), "hipr": (0, 14, 0), "waist": (4, 30, 0),
                "neck": (0, -28, 0), "ra": sw((-0.6, 2.35, -0.85), (-0.6, -0.3, 0.75), (1, 0.4, 0)),
                "la": fk(-15, 0, 35, 50)}, "io"),
        (f(6), {"hip": (0.12, -0.3, -0.2), "hipr": (0, -16, 0), "waist": (2, -26, 0), "neck": (0, 20, 0),
                "ra": sw((1.35, 3.25, -1.4), (0.75, 0.35, -0.56), (0.6, 0.5, 0.6)),
                "la": fk(25, 0, 40, 60)}, "i"),
        (f(9), {"hip": (0.15, -0.28, -0.18), "hipr": (0, -22, 0), "waist": (-4, -34, 0), "neck": (0, 26, 0),
                "ra": sw((1.65, 3.95, -0.3), (0.55, 0.72, 0.42), (0, 1, 1)), "la": fk(30, 0, 42, 60)}, "o"),
        (f(11), {"rf": mid(rf_in, REST_R), "hip": (0.06, -0.18, -0.08), "hipr": (0, -10, 0)}, "io"),
        (f(14), dict(SWORD_GUARD), "io"),
    ]
    A.append(Anim("P_Sword_Slash2", f(14), s2, priority="Action2", markers=[("Hit", f(6)), ("End", f(10))],
                  uses="Sword", glow=[(f(6), "tip", SLASH, 0.9)],
                  desc="Combo hit 2: rising backhand, left to right, right foot steps in."))

    lf_big = (-0.5, 0.3, -0.85, 0, 0)
    over_b = (0.05, 0.2, 1.0)
    s3 = [
        (0, dict(SWORD_GUARD), "io"),
        (f(3), {"lf": mid(REST_L, lf_big, 0.32), "hip": (0, -0.02, 0.08), "waist": (-10, -6, 0),
                "neck": (-6, 0, 0)}, "io"),
        (f(5), {"hip": (0, -0.04, 0.12), "waist": (-16, -8, 0), "neck": (-10, 4, 0),
                "ra": sw((0.4, 5.0, 0.3), over_b, (0, 1, 0)), "la": sw2((0.4, 5.0, 0.3), over_b, (0, 1, 0))},
         "io"),
        (f(7), {"lf": lf_big}, "i"),
        (f(8), {"hip": (0, -0.58, -0.45), "hipr": (6, 0, 0), "waist": (24, 4, 0), "neck": (-14, 0, 0),
                "ra": sw((0.2, 2.6, -1.95), (0, -0.45, -0.9), (0, -1, 0.3)),
                "la": sw2((0.2, 2.6, -1.95), (0, -0.45, -0.9), (0, -1, 0.3))}, "i"),
        (f(10), {"hip": (0, -0.62, -0.5), "ra": sw((0.15, 2.4, -1.9), (0, -0.62, -0.78), (0, -1, 0.5)),
                 "la": sw2((0.15, 2.4, -1.9), (0, -0.62, -0.78), (0, -1, 0.5))}, "o"),
        (f(13), {"lf": mid(lf_big, REST_L, 0.25), "hip": (0, -0.3, -0.25), "hipr": (2, 0, 0), "waist": (8, 0, 0),
                 "neck": (-4, 0, 0), "ra": sw((0.6, 2.7, -1.3), (0.1, 0.6, -0.8)), "la": fk(15, 0, 14, 30)},
         "io"),
        (f(15), dict(SWORD_GUARD), "io"),
    ]
    A.append(Anim("P_Sword_Slash3", f(15), s3, priority="Action2", markers=[("Hit", f(8)), ("End", f(12))],
                  uses="Sword", glow=[(f(8), "tip", SLASH, 1.3)],
                  desc="Combo finisher: two-hand overhead chop with a big lunge."))

    # heavy attack: hold to charge (loop), let go to spin
    ch_rf, ch_lf = (0.75, 0.3, 0.25, -35, 0), (-0.7, 0.3, -0.45, 10, 0)
    ch_b, ch_e = (0.3, -0.22, 1.0), (-1, 0, -0.3)

    def charge(dy=0.0, dz=0.0):
        g = (0.95, 2.05 + dy, 0.4 + dz)
        return {"hip": (0.1, -0.5 + dy * 0.5, 0.15), "hipr": (0, -30, 0), "rf": ch_rf, "lf": ch_lf,
                "waist": (16, -32, 0), "neck": (-8, 56, 0), "ra": sw(g, ch_b, ch_e), "la": sw2()}

    A.append(Anim("P_Sword_HeavyCharge", f(24), [
        (0, dict(NEUTRAL, **charge()), "io"),
        (f(6), charge(-0.03, 0.02), "io"),
        (f(12), charge(0.01, -0.01), "io"),
        (f(18), charge(-0.04, 0.03), "io"),
    ], loop=True, priority="Action2", uses="Sword", glow=[(0, "tip", SLASH, 0.5)],
        desc="Hold to charge: low two-hand wind-up, trembling. Loop. Slow the player while it plays."))

    def spin(yaw, up=0.0, tuck=0.0, arm=1.0):
        st_r = R.Ry(yaw) @ np.array([0.6, 0.3 + tuck, 0.15])
        st_l = R.Ry(yaw) @ np.array([-0.6, 0.3 + tuck, -0.15])
        g = R.Ry(yaw) @ np.array([1.95 * arm, 3.05, -0.35])
        b = R.Ry(yaw) @ np.array([0.95, 0.05, -0.3])
        e = R.Ry(yaw) @ np.array([0.2, 0, -1])
        return {"hip": (0, -0.3 + up, 0), "hipr": (0, yaw, 0), "waist": (6, 0, 0), "neck": (0, 0, 0),
                "rf": (*st_r, yaw, 0), "lf": (*st_l, yaw, 0), "ra": sw(tuple(g), tuple(b), tuple(e)),
                "la": fk(30, 0, 70, 60)}

    hr = [
        (0, charge(), "io"),
        (f(3), spin(45, 0.15, 0.25), "i"),
        (f(6), spin(135, 0.3, 0.45), "l"),
        (f(9), spin(225, 0.3, 0.45), "l"),
        (f(12), spin(315, 0.15, 0.25), "l"),
        (f(14), dict(spin(360, -0.2, 0.0), hip=(0, -0.48, 0), waist=(16, 0, 0)), "o"),
        (f(18), dict(SWORD_GUARD, hipr=(0, 360, 0)), "io"),
    ]
    A.append(Anim("P_Sword_HeavyRelease", f(18), hr, priority="Action2",
                  markers=[("Hit", f(6)), ("End", f(15))], uses="Sword", glow=[(f(6), "around", SLASH, 2.6)],
                  desc="Release: jumping 360 spin slash that hits all around (Hit)."))
    return A


# ------------------------------------------------------------------ pistol
AIM_GRIP = (0.78, 3.38, -1.62)
PISTOL_HOLD = dict(NEUTRAL, waist=(2, 18, 0), neck=(0, -17, 0), ra=gun(AIM_GRIP), la=fk(-6, 0, 22, 42))


def mag_point(grip, aim, top, down=0.32):
    H = R._aim_frame(R.unit(aim), np.array(top, float))
    return tuple(np.array(grip, float) + H @ np.array([0, 0.05, down]))


def pistol_set():
    A = []
    A.append(Anim("P_Pistol_Equip", f(11), [
        (0, dict(NEUTRAL), "io"),
        (f(3), {"ra": gun((1.28, 2.2, 0.05), (0.05, -1, -0.25), (0, 0, -1), (0.6, 0, 1)), "waist": (0, 6, 0)},
         "io"),
        (f(8), {"ra": gun((0.8, 3.45, -1.55), (0, 0.14, -1)), "waist": (2, 18, 0), "neck": (0, -17, 0),
                "la": fk(-6, 0, 22, 42)}, "o"),
        (f(11), dict(PISTOL_HOLD), "io"),
    ], priority="Action2", upper=True, markers=[("Show", f(3)), ("End", f(9))], uses="Pistol",
        desc="Quick draw from the hip into aim."))

    A.append(Anim("P_Pistol_Hold", f(48), [
        (0, dict(PISTOL_HOLD), "io"),
        (f(24), {"ra": gun((0.78, 3.41, -1.63), (0, 0.02, -1)), "waist": (3, 18, 0), "la": fk(-4, 0, 24, 44)},
         "io"),
    ], loop=True, priority="Action", upper=True, uses="Pistol",
        desc="One-hand aim, the other arm out for balance. Upper body only; turn the Waist to aim."))

    A.append(Anim("P_Pistol_Shoot", f(6), [
        (0, dict(PISTOL_HOLD), "io"),
        (f(1), {"ra": gun((0.8, 3.55, -1.42), (0, 0.5, -1), pole=(0.5, -1, 0.5)), "waist": (-3, 19, 0),
                "neck": (-2, -17, 0), "la": fk(-8, 0, 24, 44)}, "o"),
        (f(6), dict(PISTOL_HOLD), "io"),
    ], priority="Action2", upper=True, markers=[("Release", f(1)), ("End", f(4))], uses="Pistol",
        glow=[(f(1), "muzzle", MUZZLE, 0.5)], desc="Recoil kick. 3 shots a second fits (0.2 s)."))

    tilt_g, tilt_a, tilt_t = (0.25, 3.0, -1.05), (-0.42, 0.5, -0.75), (0.7, 0.55, 0.25)
    tilt = {"ra": gun(tilt_g, tilt_a, tilt_t, (0.6, -1, 0.2)), "waist": (6, 10, 0), "neck": (16, -6, 0)}
    well = {"gun": (0, 0.05, 0.45), "gf": (0, -1, 0), "gp": (0, 0, -1)}
    below = {"gun": (0, 0.05, 0.8), "gf": (0, -1, 0), "gp": (0, 0, -1)}
    belt = (-0.95, 2.25, -0.3)
    rl = [
        (0, dict(PISTOL_HOLD), "io"),
        (f(6), dict(tilt, la=dict(well)), "io"),
        (f(9), {"la": dict(below)}, "o"),
        (f(15), {"la": lh(belt, (0.2, -1, -0.3), (1, 0, 0)), "neck": (18, 4, 0)}, "io"),
        (f(20), {"la": dict(below), "neck": (16, -6, 0)}, "io"),
        (f(22), {"la": dict(well)}, "i"),
        (f(26), {"la": {"gun": (0, -0.62, -0.5), "gf": (1, 0, 0), "gp": (0, 0, 1)}}, "io"),
        (f(30), {"la": {"gun": (0, -0.2, -0.5), "gf": (1, 0, 0), "gp": (0, 0, 1)}}, "i"),
        (f(36), dict(PISTOL_HOLD), "io"),
    ]
    A.append(Anim("P_Pistol_Reload", f(36), rl, priority="Action2", upper=True,
                  markers=[("MagOut", f(9)), ("MagIn", f(22)), ("Rack", f(30)), ("End", f(35))], uses="Pistol",
                  desc="1.2 s reload: tilt, mag out, new mag in, rack."))
    return A


# ------------------------------------------------------------------ essences
ESS_HOLD = dict(NEUTRAL, waist=(5, 0, 0), neck=(-4, 0, 0),
                ra=hand((0.72, 3.05, -1.0), pole=(0.6, -0.6, 0.6)), la=lh((-0.72, 3.0, -0.95), pole=(-0.6, -0.6, 0.6)))
LF_STEP = (-0.55, 0.3, -0.5, 4, 0)
WIDE_R, WIDE_L = (0.66, 0.3, 0.12, -10, 0), (-0.66, 0.3, -0.12, 10, 0)


def cast(name, frames, keys, release, end, ability, colour, glow, desc, priority="Action3", upper=False,
         loop=False, extra_markers=()):
    marks = [("Release", f(r)) for r in (release if isinstance(release, (list, tuple)) else [release])]
    marks += list(extra_markers)
    if end is not None:
        marks.append(("End", f(end)))
    return Anim(name, f(frames), keys, loop=loop, priority=priority, upper=upper, markers=marks, uses="Essence",
                ability=ability, glow=[(t, w, colour, s) for t, w, s in glow], desc=desc)


def step_in(k_lift, k_plant, foot=LF_STEP):
    return [(f(k_lift), {"lf": mid(REST_L, foot)}, "io"), (f(k_plant), {"lf": foot}, "io")]


def step_back(k_lift, k_plant, foot=LF_STEP):
    return [(f(k_lift), {"lf": mid(foot, REST_L)}, "io"), (f(k_plant), {"lf": REST_L}, "io")]


def merge(keys):
    """Merge keys that share a frame (later controls win) and sort by time."""
    out = {}
    eases = {}
    for t, c, e in keys:
        k = round(t * FPS)
        out.setdefault(k, {}).update(c)
        eases[k] = e
    return [(k / FPS, out[k], eases[k]) for k in sorted(out)]


def fire_set():
    A = []
    A.append(cast("P_Fire_1", 15, merge([
        (0, dict(ESS_HOLD), "io"),
        *step_in(3, 5),
        (f(5), {"hip": (0.05, -0.2, 0.1), "hipr": (0, -25, 0), "rf": (0.5, 0.3, 0, -25, 0), "waist": (0, -15, 0),
                "neck": (0, 38, 0), "ra": hand((1.2, 3.0, 0.45), pole=(0.6, -0.5, 1)),
                "la": lh((-0.4, 3.35, -1.3))}, "io"),
        (f(7), {"hip": (-0.08, -0.28, -0.3), "hipr": (0, 18, 0), "waist": (6, 12, 0), "neck": (0, -28, 0),
                "ra": hand((0.3, 3.4, -2.2), pole=(0.5, -1, 0.2)), "la": lh((-1.15, 2.85, 0.35), pole=(-0.5, -0.4, 1))},
         "i"),
        (f(10), {"hip": (-0.1, -0.3, -0.34)}, "o"),
        *step_back(12, 15),
        (f(15), dict(ESS_HOLD), "io"),
    ]), 7, 12, "Fire_1", FIRE, [(f(7), "rhand", 0.8)], "Blaze Shot: step-in straight punch, fireball leaves the fist."))

    dash = {"hip": (0, -0.38, -0.3), "hipr": (14, 0, 0), "waist": (20, 0, 0), "neck": (-26, 0, 0),
            "ra": fk(-62, 0, 24, 14), "la": fk(-62, 0, 24, 14), "lf": (-0.5, 0.5, -0.75, 0, 10),
            "rf": (0.5, 0.65, 0.85, 0, -30)}
    A.append(cast("P_Fire_2", 14, [
        (0, dict(ESS_HOLD), "io"),
        (f(3), {"hip": (0, -0.5, 0.1), "waist": (26, 0, 0), "neck": (-12, 0, 0), "ra": fk(-35, 0, 20, 25),
                "la": fk(-35, 0, 20, 25)}, "io"),
        (f(5), dash, "o"),
        (f(10), dict(dash, hip=(0, -0.34, -0.32), ra=fk(-66, 0, 26, 12), la=fk(-66, 0, 26, 12)), "l"),
        (f(14), {"hip": (0, -0.4, 0.05), "hipr": (0, 0, 0), "waist": (6, 0, 0), "neck": (0, 0, 0),
                 "rf": REST_R, "lf": REST_L, "ra": fk(22, 0, 30, 40), "la": fk(22, 0, 30, 40)}, "o"),
    ], 3, 12, "Fire_2", FIRE, [(f(3), "feet", 1.2)],
        "Flame Dash: crouch, then a low dash pose with the arms swept back. The code moves the player from "
        "Release to DashEnd.", extra_markers=[("DashEnd", f(11))]))

    A.append(cast("P_Fire_3", 21, [
        (0, dict(ESS_HOLD), "io"),
        (f(8), {"rf": (0.5, 1.45, -0.55, 0, 0), "hip": (-0.08, -0.1, 0.05), "waist": (-8, 0, 0), "neck": (-4, 0, 0),
                "ra": fk(10, 0, 78, 40), "la": fk(10, 0, 78, 40)}, "io"),
        (f(11), {"rf": (0.55, 0.3, -0.2, 0, 0), "hip": (0, -0.58, -0.1), "waist": (26, 0, 0), "neck": (-18, 0, 0),
                 "ra": fk(12, 0, 34, 8), "la": fk(12, 0, 34, 8)}, "i"),
        (f(15), {"hip": (0, -0.64, -0.12)}, "o"),
        (f(21), dict(ESS_HOLD), "io"),
    ], 11, 17, "Fire_3", FIRE, [(f(11), "ground", 1.6)], "Fire Pillar: knee up, big stomp, eruption ahead."))

    bar_st = {"hip": (0, -0.35, 0), "rf": (0.62, 0.3, 0.25, -15, 0), "lf": (-0.6, 0.3, -0.45, 5, 0), "waist": (8, 0, 0),
              "neck": (-6, 0, 0)}
    A.append(cast("P_Fire_4", 11, [
        (0, dict(ESS_HOLD), "io"),
        (f(3), {"lf": mid(REST_L, (-0.6, 0.3, -0.45, 5, 0))}, "io"),
        (f(6), dict(bar_st, ra=hand((0.65, 3.2, -1.1)), la=lh((-0.65, 3.2, -1.1))), "io"),
        (f(11), {"ra": hand((0.6, 3.25, -1.2)), "la": lh((-0.62, 3.22, -1.15))}, "o"),
    ], [], 9, "Fire_4", FIRE, [], "Blaze Barrage start: wide stance, fists up. Then loop P_Fire_4_Hold."))

    jr = {"ra": hand((0.3, 3.3, -2.05), pole=(0.5, -1, 0.2)), "la": lh((-0.8, 3.05, -0.55)), "waist": (8, 10, 0)}
    jl = {"la": lh((-0.3, 3.3, -2.05), pole=(-0.5, -1, 0.2)), "ra": hand((0.8, 3.05, -0.55)), "waist": (8, -10, 0)}
    mid_k = {"ra": hand((0.6, 3.15, -1.2)), "la": lh((-0.6, 3.15, -1.2)), "waist": (8, 0, 0)}
    A.append(cast("P_Fire_4_Hold", 12, [
        (0, dict(bar_st, **mid_k), "io"),
        (f(2), jr, "o"),
        (f(6), mid_k, "io"),
        (f(8), jl, "o"),
    ], [2, 8], None, "Fire_4", FIRE, [(f(2), "rhand", 0.6), (f(8), "lhand", 0.6)],
        "Blaze Barrage hold: alternating jabs, a fireball at each Release (5 a second). Loop.", loop=True))

    over = {"ra": hand((0.5, 5.25, -0.4), (0, 1, 0), (-1, 0, 0)), "la": lh((-0.5, 5.25, -0.4), (0, 1, 0), (1, 0, 0))}
    A.append(cast("P_Fire_5", 36, [
        (0, dict(ESS_HOLD), "io"),
        (f(6), {"rf": WIDE_R, "lf": WIDE_L, "hip": (0, -0.2, 0)}, "io"),
        (f(15), dict(over, hip=(0, 0.02, 0.1), waist=(-14, 0, 0), neck=(-22, 0, 0)), "io"),
        (f(20), {"ra": hand((0.48, 5.32, -0.3), (0, 1, 0), (-1, 0, 0)),
                 "la": lh((-0.48, 5.32, -0.3), (0, 1, 0), (1, 0, 0)), "waist": (-17, 0, 0)}, "io"),
        (f(24), {"ra": hand((0.42, 3.15, -1.75), pole=(0.6, -1, 0.3)),
                 "la": lh((-0.42, 3.15, -1.75), pole=(-0.6, -1, 0.3)), "waist": (28, 0, 0),
                 "hip": (0, -0.48, -0.25), "neck": (-10, 0, 0)}, "i"),
        (f(28), {"hip": (0, -0.55, -0.3), "waist": (32, 0, 0)}, "o"),
        (f(36), dict(ESS_HOLD), "io"),
    ], 24, 32, "Fire_5", FIRE, [(f(10), "overhead", 1.0), (f(24), "front", 2.2)],
        "Inferno Meteor: both hands overhead to call the meteor, then throw it down ahead."))
    return A


def lightning_set():
    A = []
    A.append(cast("P_Lightning_1", 12, [
        (0, dict(ESS_HOLD), "io"),
        (f(3), {"ra": hand((1.05, 3.95, -0.25), pole=(0.6, -0.3, 0.6)), "waist": (0, -12, 0), "hip": (0, -0.1, 0.02),
                "neck": (0, 10, 0)}, "io"),
        (f(5), {"ra": hand((0.55, 3.75, -2.05), (0, 0, -1), (0, -1, 0), (0.5, -1, 0.2)), "waist": (4, 10, 0),
                "neck": (0, -10, 0), "hip": (0, -0.18, -0.12)}, "i"),
        (f(7), {"ra": hand((0.6, 3.9, -1.95), (0, 0.15, -1), (0, -1, 0), (0.5, -1, 0.2))}, "o"),
        (f(12), dict(ESS_HOLD), "io"),
    ], 5, 9, "Lightning_1", LIGHT, [(f(5), "rhand", 0.6)], "Spark Bolt: quick finger point, instant bolt."))

    tuck = {"hip": (0, -0.45, 0), "waist": (22, 0, 0), "neck": (-8, 0, 0), "ra": fk(-20, 0, 25, 95),
            "la": fk(-20, 0, 25, 95)}
    after = {"lf": (-0.5, 0.3, -0.75, 0, 0), "rf": (0.5, 0.5, 0.8, 0, -28), "hip": (0, -0.55, -0.25),
             "waist": (22, 0, 0), "neck": (-18, 0, 0), "ra": fk(-56, 0, 30, 20), "la": fk(-56, 0, 30, 20)}
    A.append(cast("P_Lightning_2", 11, [
        (0, dict(ESS_HOLD), "io"),
        (f(2), tuck, "io"),
        (f(4), after, "o"),
        (f(7), dict(after, hip=(0, -0.5, -0.22)), "l"),
        (f(9), {"lf": mid(after["lf"], REST_L, 0.15), "rf": mid(after["rf"], REST_R, 0.05)}, "io"),
        (f(11), dict(ESS_HOLD), "io"),
    ], 3, 9, "Lightning_2", LIGHT, [(f(3), "around", 1.4)],
        "Thunder Step: crouch, flash (Release: the code teleports the player), land low."))

    A.append(cast("P_Lightning_3", 18, merge([
        (0, dict(ESS_HOLD), "io"),
        *step_in(4, 6),
        (f(6), {"ra": hand((0.6, 3.2, -0.5)), "la": lh((-0.2, 3.25, -0.6)), "waist": (0, -20, 0),
                "hip": (0, -0.2, 0.08), "neck": (0, 18, 0)}, "io"),
        (f(8), {"ra": hand((0.45, 3.45, -2.0), (0, 0.15, -1), (0, 0, -1), (0.5, -1, 0.2)),
                "la": lh((-0.45, 3.45, -2.0), (0, 0.15, -1), (0, 0, -1), (-0.5, -1, 0.2)), "waist": (8, 8, 0),
                "hip": (0, -0.3, -0.25), "neck": (0, -8, 0)}, "i"),
        (f(12), {"ra": hand((0.47, 3.4, -2.02), (0, 0.1, -1), (0, 0, -1), (0.5, -1, 0.2)), "hip": (0, -0.32, -0.27)},
         "o"),
        *step_back(15, 18),
        (f(18), dict(ESS_HOLD), "io"),
    ]), 8, 14, "Lightning_3", LIGHT, [(f(8), "hands", 0.9)], "Chain Lightning: both hands thrust forward."))

    A.append(cast("P_Lightning_4", 27, [
        (0, dict(ESS_HOLD), "io"),
        (f(10), {"ra": hand((0.95, 5.35, -0.3), (0, 1, 0), (0, 0, -1)), "la": fk(0, 0, 32, 20), "waist": (-10, -5, 0),
                 "neck": (-28, 0, 0), "hip": (0, 0.0, 0.05), "rf": WIDE_R, "lf": WIDE_L}, "io"),
        (f(13), {"ra": hand((0.92, 5.42, -0.25), (0, 1, 0), (0, 0, -1)), "waist": (-12, -5, 0)}, "io"),
        (f(16), {"ra": hand((0.6, 3.4, -1.8), (0, -0.35, -1), (-1, 0, 0), (0.5, -1, 0.2)), "waist": (16, 8, 0),
                 "hip": (0, -0.35, -0.2), "neck": (-5, 0, 0), "la": fk(-20, 0, 30, 35)}, "i"),
        (f(20), {"hip": (0, -0.4, -0.22)}, "o"),
        (f(27), dict(ESS_HOLD), "io"),
    ], 16, 22, "Lightning_4", LIGHT, [(f(9), "sky", 1.0), (f(16), "far", 2.4)],
        "Storm Strike: raise a hand to the sky, then point down at the area."))

    A.append(cast("P_Lightning_5", 33, [
        (0, dict(ESS_HOLD), "io"),
        (f(12), {"hip": (0, -0.55, 0), "waist": (26, 0, 0), "neck": (10, 0, 0), "rf": WIDE_R, "lf": WIDE_L,
                 "ra": hand((0.45, 2.75, -0.8), pole=(0.6, -0.8, 0.3)), "la": lh((-0.45, 2.75, -0.8), pole=(-0.6, -0.8, 0.3))},
         "io"),
        (f(18), {"hip": (0, 0.0, 0), "waist": (-18, 0, 0), "neck": (-26, 0, 0),
                 "ra": hand((2.35, 4.6, -0.25), (1, 0.45, 0), (0, 0, -1)),
                 "la": lh((-2.35, 4.6, -0.25), (-1, 0.45, 0), (0, 0, -1))}, "i"),
        (f(24), {"waist": (-12, 0, 0), "neck": (-14, 0, 0), "ra": hand((2.25, 4.4, -0.3), (1, 0.35, 0), (0, 0, -1)),
                 "la": lh((-2.25, 4.4, -0.3), (-1, 0.35, 0), (0, 0, -1))}, "o"),
        (f(33), dict(NEUTRAL, waist=(-4, 0, 0), ra=hand((1.4, 2.85, -0.5), pole=(0.6, -0.3, 0.7)),
                     la=lh((-1.4, 2.85, -0.5), pole=(-0.6, -0.3, 0.7))), "io"),
    ], 18, 27, "Lightning_5", LIGHT, [(f(18), "around", 2.4)],
        "Storm Form: crouch, then burst with arms wide. Then loop P_Lightning_5_Form for 6 s."))

    def form(dx=0.0, dy=0.0, w=0.0):
        return dict(NEUTRAL, waist=(-4 + w, 0, 0), ra=hand((1.4 + dx, 2.85 + dy, -0.5), pole=(0.6, -0.3, 0.7)),
                    la=lh((-1.4 - dy, 2.85 + dx, -0.5), pole=(-0.6, -0.3, 0.7)))

    A.append(cast("P_Lightning_5_Form", 36, [
        (0, form(), "io"), (f(5), form(0.04, 0.03, 1), "l"), (f(9), form(-0.02, -0.02, 0), "l"),
        (f(14), form(0.03, -0.03, 1), "l"), (f(18), form(0, 0.02, 0), "io"), (f(23), form(-0.04, 0.03, 1), "l"),
        (f(28), form(0.02, -0.02, 0), "l"), (f(32), form(-0.02, 0.01, 1), "l"),
    ], [], None, "Lightning_5", LIGHT, [], "Storm Form idle: arms out, hands open, crackling jitter. "
        "Upper body only. Loop for the 6 s form.", priority="Action", upper=True, loop=True))
    return A


def water_set():
    A = []
    la_bal = fk(18, 0, 34, 50)
    A.append(cast("P_Water_1", 21, [
        (0, dict(ESS_HOLD), "io"),
        (f(4), {"ra": hand((1.85, 3.6, 0.45), (0.4, 0, 1), (0, 0, -1)), "waist": (0, -30, 0), "hipr": (0, -12, 0),
                "hip": (0, -0.2, 0.05), "neck": (0, 36, 0), "la": la_bal}, "io"),
        (f(6), {"ra": hand((0.2, 3.3, -1.95), (-0.7, 0, -0.7), (-0.6, 0, 0.7)), "waist": (5, 20, 0),
                "hipr": (0, 10, 0), "hip": (-0.08, -0.28, -0.15), "neck": (0, -20, 0)}, "i"),
        (f(9), {"ra": hand((-0.85, 3.0, -1.1), (-1, 0, 0.3), (0, 0, 1)), "waist": (8, 28, 0)}, "o"),
        (f(12), {"ra": hand((-0.6, 3.05, -1.3), (-1, 0.1, 0.2), (0, 0, 1)), "waist": (4, 30, 0)}, "io"),
        (f(14), {"ra": hand((1.2, 3.55, -1.8), (0.7, 0.1, -0.7), (0.6, 0, 0.7)), "waist": (2, -18, 0),
                 "hipr": (0, -10, 0), "hip": (0.08, -0.26, -0.12), "neck": (0, 18, 0)}, "i"),
        (f(17), {"ra": hand((1.85, 3.4, -0.35), (0.9, 0.1, 0.3), (0.2, 0, -1)), "waist": (0, -26, 0)}, "o"),
        (f(21), dict(ESS_HOLD), "io"),
    ], [6, 14], 18, "Water_1", WATER, [(f(6), "rhand", 0.7), (f(14), "rhand", 0.7)],
        "Water Whip: two lashes, right to left, then back."))

    A.append(cast("P_Water_2", 18, merge([
        (0, dict(ESS_HOLD), "io"),
        *step_in(3, 6, (-0.55, 0.3, -0.45, 4, 0)),
        (f(6), {"ra": hand((1.45, 2.6, 0.55), (0, -1, 0.4), (0, 0, -1)), "la": lh((-1.45, 2.6, 0.55), (0, -1, 0.4), (0, 0, -1)),
                "hip": (0, -0.3, 0.12), "waist": (-5, 0, 0)}, "io"),
        (f(8), {"ra": hand((0.55, 3.25, -2.0), (0, 1, -0.2), (0, 0, -1)),
                "la": lh((-0.55, 3.25, -2.0), (0, 1, -0.2), (0, 0, -1)), "hip": (0, -0.38, -0.32),
                "waist": (12, 0, 0)}, "i"),
        (f(12), {"hip": (0, -0.4, -0.35)}, "o"),
        *step_back(15, 18, (-0.55, 0.3, -0.45, 4, 0)),
        (f(18), dict(ESS_HOLD), "io"),
    ]), 8, 14, "Water_2", WATER, [(f(8), "front", 1.6)], "Tidal Push: both palms shove forward, a wave knocks back."))

    kneel_rf = (0.55, 0.36, 0.78, 0, -62)
    A.append(cast("P_Water_3", 20, merge([
        (0, dict(ESS_HOLD), "io"),
        *step_in(4, 7, (-0.55, 0.3, -0.6, 2, 0)),
        (f(7), {"ra": hand((1.0, 4.45, -0.7), (0, 0.3, -1), (0, -1, 0)), "hip": (0, -0.1, 0.05), "waist": (-6, 0, 0)},
         "io"),
        (f(10), {"hip": (0, -1.12, -0.3), "waist": (40, 0, 0), "neck": (-28, 0, 0), "rf": kneel_rf,
                 "ra": hand((0.62, 0.7, -1.75), (0, -0.1, -1), (0, -1, 0)), "la": fk(-25, 0, 40, 30)}, "i"),
        (f(14), {"hip": (0, -1.15, -0.32)}, "o"),
        (f(17), {"hip": (0, -0.4, -0.1), "rf": mid(kneel_rf, REST_R, 0.1), "waist": (10, 0, 0), "neck": (-6, 0, 0),
                 "lf": mid((-0.55, 0.3, -0.6, 2, 0), REST_L)}, "io"),
        (f(20), dict(ESS_HOLD), "io"),
    ]), 10, 16, "Water_3", WATER, [(f(10), "line", 1.2)], "Ice Spikes: drop to a knee and slam a palm, spikes run ahead."))

    orbs = {"ra": hand((0.85, 3.6, -1.0), (0, 0.1, -1), (0, 1, 0)), "la": lh((-0.85, 3.6, -1.0), (0, 0.1, -1), (0, 1, 0)),
            "waist": (-6, 0, 0), "neck": (-6, 0, 0)}
    A.append(cast("P_Water_4", 15, [
        (0, dict(ESS_HOLD), "io"),
        (f(6), {"ra": hand((0.6, 2.45, -0.95), (0, 0, -1), (0, 1, 0)), "la": lh((-0.6, 2.45, -0.95), (0, 0, -1), (0, 1, 0)),
                "hip": (0, -0.25, 0), "waist": (10, 0, 0)}, "io"),
        (f(9), dict(orbs, hip=(0, 0, 0)), "o"),
        (f(15), dict(orbs), "io"),
    ], 9, 12, "Water_4", WATER, [(f(9), "around", 1.6)],
        "Water Orbs: palms up, orbs appear. Then loop P_Water_4_Hold; let go = P_Water_4_Fire."))

    def orbit(a):
        import math
        dx, dz = 0.12 * math.cos(math.radians(a)), 0.12 * math.sin(math.radians(a))
        return dict(NEUTRAL, waist=(-6, 0, 0), neck=(-6, 0, 0),
                    ra=hand((0.85 + dx, 3.6 + dz * 0.4, -1.0 + dz), (0, 0.1, -1), (0, 1, 0)),
                    la=lh((-0.85 + dx, 3.6 - dz * 0.4, -1.0 - dz), (0, 0.1, -1), (0, 1, 0)))

    A.append(cast("P_Water_4_Hold", 36, [(f(k), orbit(k * 10), "l") for k in range(0, 36, 6)], [], None,
                  "Water_4", WATER, [], "Water Orbs hold: palms up, hands circle slowly. Upper body only. Loop.",
                  upper=True, loop=True))

    A.append(cast("P_Water_4_Fire", 11, [
        (0, orbit(0), "io"),
        (f(2), {"ra": hand((0.8, 3.45, -0.6), (0, 0.6, -1), (0, 0, -1)), "la": lh((-0.8, 3.45, -0.6), (0, 0.6, -1), (0, 0, -1)),
                "hip": (0, -0.12, 0.08), "waist": (-4, 0, 0)}, "io"),
        (f(4), {"ra": hand((0.5, 3.35, -2.0), (0, 1, -0.2), (0, 0, -1)), "la": lh((-0.5, 3.35, -2.0), (0, 1, -0.2), (0, 0, -1)),
                "hip": (0, -0.25, -0.22), "waist": (10, 0, 0), "neck": (0, 0, 0)}, "i"),
        (f(11), dict(ESS_HOLD), "io"),
    ], 4, 8, "Water_4", WATER, [(f(4), "hands", 0.9)], "Water Orbs fire: both palms push, the orbs fly."))

    A.append(cast("P_Water_5", 36, [
        (0, dict(ESS_HOLD), "io"),
        (f(12), {"ra": hand((1.3, 1.95, 0.95), (0.2, -0.6, 1), (0, 0, -1)), "la": lh((-1.3, 1.95, 0.95), (-0.2, -0.6, 1), (0, 0, -1)),
                 "hip": (0, -0.6, 0.2), "waist": (30, 0, 0), "neck": (-20, 0, 0), "rf": WIDE_R, "lf": WIDE_L}, "io"),
        (f(20), {"ra": hand((0.8, 5.45, -1.0), (0, 1, -0.4), (0, -0.3, -1)), "la": lh((-0.8, 5.45, -1.0), (0, 1, -0.4), (0, -0.3, -1)),
                 "hip": (0, 0.04, -0.1), "waist": (-15, 0, 0), "neck": (-16, 0, 0)}, "i"),
        (f(24), {"ra": hand((0.6, 3.0, -2.0), (0, -0.4, -1), (0, -1, -0.3)), "la": lh((-0.6, 3.0, -2.0), (0, -0.4, -1), (0, -1, -0.3)),
                 "hip": (0, -0.45, -0.3), "waist": (30, 0, 0), "neck": (-12, 0, 0)}, "i"),
        (f(28), {"hip": (0, -0.5, -0.32)}, "o"),
        (f(36), dict(ESS_HOLD), "io"),
    ], 24, 32, "Water_5", WATER, [(f(20), "overhead", 1.2), (f(24), "front", 2.6)],
        "Tsunami: scoop low behind, lift the wave overhead, crash it forward."))
    return A


def acid_set():
    A = []
    A.append(cast("P_Acid_1", 15, merge([
        (0, dict(ESS_HOLD), "io"),
        *step_in(3, 6),
        (f(6), {"ra": hand((1.4, 4.25, 0.75), (0.2, 1, 0.6), (0, 0, -1), (0.6, 0.2, 0.8)),
                "la": lh((-0.6, 3.7, -1.65), (0, 0, -1), (0, -1, 0)), "waist": (-8, -30, 0), "hipr": (0, -15, 0),
                "neck": (0, 40, 0), "hip": (0.05, -0.15, 0.12)}, "io"),
        (f(8), {"ra": hand((0.5, 3.95, -1.75), (0, -0.3, -1), (0, -1, 0), (0.6, -1, 0.2)),
                "la": lh((-1.2, 2.85, 0.3), pole=(-0.5, -0.4, 1)), "waist": (12, 18, 0), "hipr": (0, 12, 0),
                "hip": (-0.05, -0.28, -0.3), "neck": (0, -25, 0)}, "i"),
        (f(11), {"ra": hand((-0.2, 2.65, -1.3), pole=(0.6, -0.6, 0.6)), "waist": (22, 25, 0)}, "o"),
        *step_back(13, 15),
        (f(15), dict(ESS_HOLD), "io"),
    ]), 8, 12, "Acid_1", ACID, [(f(8), "rhand", 0.6)], "Acid Spit: overhand lob, a glob of acid flies."))

    A.append(cast("P_Acid_2", 18, [
        (0, dict(ESS_HOLD), "io"),
        (f(6), {"ra": hand((0.2, 3.25, -0.85), (0, 0.3, -1), (-1, 0, 0)), "la": lh((-0.2, 3.25, -0.85), (0, 0.3, -1), (1, 0, 0)),
                "hip": (0, -0.2, 0.05), "waist": (8, 0, 0), "neck": (5, 0, 0)}, "io"),
        (f(9), {"ra": hand((2.1, 3.0, -0.6), (1, -0.2, -0.3), (0, -1, 0)), "la": lh((-2.1, 3.0, -0.6), (-1, -0.2, -0.3), (0, -1, 0)),
                "hip": (0, -0.35, 0), "waist": (-6, 0, 0), "neck": (-4, 0, 0)}, "o2"),
        (f(13), {"hip": (0, -0.37, 0)}, "o"),
        (f(18), dict(ESS_HOLD), "io"),
    ], 9, 14, "Acid_2", ACID, [(f(9), "around", 2.2)], "Corrosion Cloud: cup the hands, then fling them wide."))

    A.append(cast("P_Acid_3", 21, [
        (0, dict(ESS_HOLD), "io"),
        (f(8), {"ra": hand((0.55, 1.75, -1.0), pole=(0.6, 0, 1)), "la": lh((-0.55, 1.75, -1.0), pole=(-0.6, 0, 1)),
                "hip": (0, -0.65, 0.05), "waist": (28, 0, 0), "neck": (-12, 0, 0), "rf": WIDE_R, "lf": WIDE_L}, "io"),
        (f(11), {"ra": hand((0.6, 4.95, -0.9), (0, 1, -0.3), (0, 0, -1)), "la": lh((-0.6, 4.95, -0.9), (0, 1, -0.3), (0, 0, -1)),
                 "hip": (0, 0.0, 0), "waist": (-12, 0, 0), "neck": (-20, 0, 0)}, "i"),
        (f(15), {"waist": (-14, 0, 0)}, "o"),
        (f(21), dict(ESS_HOLD), "io"),
    ], 11, 17, "Acid_3", ACID, [(f(11), "ground", 1.4)], "Toxic Geyser: palms down low, then lift sharply."))

    beam_st = {"rf": (0.66, 0.3, 0.25, -20, 0), "lf": (-0.6, 0.3, -0.45, 0, 0), "hip": (0, -0.4, -0.1), "waist": (6, 5, 0),
               "neck": (-4, -5, 0)}

    def beam(j=0.0, w=0.0):
        return dict(beam_st, waist=(6 + w, 5, 0),
                    ra=hand((0.45, 3.3 + j, -2.0 - abs(j)), (0, 0.1, -1), (0, 0, -1), (0.5, -1, 0.2)),
                    la=lh((0.38, 3.08 + j, -1.55), (1, 0.4, -0.3), (0, 1, 0), (-0.4, -1, 0.3)))

    A.append(cast("P_Acid_4", 12, [
        (0, dict(ESS_HOLD), "io"),
        (f(3), {"lf": mid(REST_L, beam_st["lf"]), "rf": mid(REST_R, beam_st["rf"], 0.1)}, "io"),
        (f(6), dict(beam_st, ra=hand((1.0, 2.75, 0.1), pole=(0.6, -0.6, 0.6)), la=lh((0.65, 2.7, 0.0), pole=(-0.3, -0.8, 0.6))),
         "io"),
        (f(10), beam(), "i"),
        (f(12), beam(0.02), "o"),
    ], 10, 12, "Acid_4", ACID, [(f(10), "rhand", 0.8)],
        "Melt Beam start: wide stance, right palm out, left hand steadies the wrist. Then loop P_Acid_4_Channel."))

    A.append(cast("P_Acid_4_Channel", 18, [
        (0, beam(0.0, 0), "l"), (f(3), beam(0.04, 1.5), "l"), (f(6), beam(-0.02, -0.5), "l"),
        (f(9), beam(0.03, 1.0), "l"), (f(12), beam(-0.03, 0), "l"), (f(15), beam(0.02, 1.5), "l"),
    ], [], None, "Acid_4", ACID, [(0, "rhand", 0.8)], "Melt Beam channel: braced, the arm shakes. Loop.",
        loop=True))

    A.append(cast("P_Acid_5", 33, [
        (0, dict(ESS_HOLD), "io"),
        (f(12), {"ra": hand((1.35, 5.1, -0.3), (0.4, 1, 0), (0, 0, -1)), "la": lh((-1.35, 5.1, -0.3), (-0.4, 1, 0), (0, 0, -1)),
                 "waist": (-16, 0, 0), "neck": (-30, 0, 0), "hip": (0, 0.0, 0.1), "rf": WIDE_R, "lf": WIDE_L}, "io"),
        (f(18), {"ra": hand((1.45, 5.2, -0.2), (0.45, 1, 0), (0, 0, -1)), "la": lh((-1.45, 5.2, -0.2), (-0.45, 1, 0), (0, 0, -1)),
                 "waist": (-20, 0, 0)}, "io"),
        (f(21), {"ra": hand((2.1, 2.65, -0.45), (1, -0.4, 0), (0, -1, 0)), "la": lh((-2.1, 2.65, -0.45), (-1, -0.4, 0), (0, -1, 0)),
                 "hip": (0, -0.42, 0), "waist": (12, 0, 0), "neck": (5, 0, 0)}, "i"),
        (f(25), {"hip": (0, -0.46, 0)}, "o"),
        (f(33), dict(ESS_HOLD), "io"),
    ], 21, 28, "Acid_5", ACID, [(f(8), "sky", 1.6), (f(21), "rain", 3.0)],
        "Acid Apocalypse: arms to the sky, then sweep down: acid rain."))
    return A


def essence_hold():
    def h(dy=0.0, w=0.0):
        return dict(ESS_HOLD, waist=(5 + w, 0, 0), ra=hand((0.72, 3.05 + dy, -1.0), pole=(0.6, -0.6, 0.6)),
                    la=lh((-0.72, 3.0 - dy * 0.6, -0.95), pole=(-0.6, -0.6, 0.6)))
    return [Anim("P_Essence_Hold", f(60), [(0, h(), "io"), (f(30), h(0.05, 1.5), "io")], loop=True,
                 priority="Action", upper=True, uses="Essence",
                 desc="Ready stance with an essence: hands up at the chest, slow bob. Upper body only.")]


ABILITY_NAMES = {
    "Fire_1": "Blaze Shot", "Fire_2": "Flame Dash", "Fire_3": "Fire Pillar", "Fire_4": "Blaze Barrage",
    "Fire_5": "Inferno Meteor", "Lightning_1": "Spark Bolt", "Lightning_2": "Thunder Step",
    "Lightning_3": "Chain Lightning", "Lightning_4": "Storm Strike", "Lightning_5": "Storm Form",
    "Water_1": "Water Whip", "Water_2": "Tidal Push", "Water_3": "Ice Spikes", "Water_4": "Water Orbs",
    "Water_5": "Tsunami", "Acid_1": "Acid Spit", "Acid_2": "Corrosion Cloud", "Acid_3": "Toxic Geyser",
    "Acid_4": "Melt Beam", "Acid_5": "Acid Apocalypse",
}
ABILITY_KEYS = {1: "Z", 2: "X", 3: "C", 4: "V", 5: "F"}


def all_anims():
    A = sword_set() + pistol_set() + essence_hold() + fire_set() + lightning_set() + water_set() + acid_set()
    # upper-body copies of the sword combo, for slashing while running
    extra = []
    for a in A:
        if a.name in ("P_Sword_Slash1", "P_Sword_Slash2", "P_Sword_Slash3"):
            u = Anim(a.name + "_Upper", a.length, [(t, c, e) for t, c, e in a.keys], priority=a.priority,
                     upper=True, markers=a.markers, uses=a.uses, glow=a.glow,
                     desc="Same as %s, upper body only: play this one while the player is moving." % a.name)
            u.fold_root = True
            extra.append(u)
    return A + extra


BY_NAME = None


def get(name):
    global BY_NAME
    if BY_NAME is None:
        BY_NAME = {a.name: a for a in all_anims()}
    return BY_NAME[name]
