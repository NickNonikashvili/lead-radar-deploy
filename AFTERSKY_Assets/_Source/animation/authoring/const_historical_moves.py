"""Reusable, parametric move templates for the Historical constellation animations."""
import math
from const_historical_lib import Anim, Pose, mod, upper, stance

SIDE = {"R": 1, "L": -1}


def style_loop(C, weapon, length, fn, n=4, lag=0.1, **txt):
    """Upper-mask style overlay loop. fn(P, s, c) poses torso+arms for phase (s, c) = (sin, cos) of the cycle and
    must call P.head(..., upper_only=True)."""
    a = Anim(C, "Style_Stance", length, loop=True, priority="Action2", mask="upper", weapon=weapon, lag=lag,
             kind="style", **txt)
    for i in range(n):
        ang = 2 * math.pi * i / n
        P = Pose()
        fn(P, math.sin(ang), math.cos(ang))
        a.at(length * i / n, upper(P), "Cubic", "InOut")
    return a


def throw(C, short, B, length=1.0, wind=0.40, rel=0.46, weapon="none", hand="R", style="over", wd=None,
          keep_off=False, follow=0.16, extra_wind=None, lag=0.04, **txt):
    """Grounded throw: weight back and torso coiled away from the throwing side, off hand sighting the target,
    then hips -> chest -> arm whip through the release and a follow-through across the body."""
    s = SIDE[hand]
    O = "L" if hand == "R" else "R"
    a = Anim(C, short, length, weapon=weapon, lag=lag, phases=(rel, min(rel + 0.1, length)), **txt)
    a.at(0, B)
    g = {"over": (s * 1.6, 1.55, 0.7), "side": (s * 2.05, 0.35, 0.45), "under": (s * 1.65, -0.6, 0.8),
         "chest": (s * 1.15, 0.45, 0.25)}[style]
    w = wd[0] if wd else {"over": (0, 0.3, -1), "side": (s * 0.25, 0.05, -1), "under": (0, 0.5, -1),
                          "chest": (0, 0.2, -1)}[style]
    off = None if keep_off else ((-s * 0.5, 1.0, -2.1), None, "root")
    kw = {hand: dict(grip=g, wdir=w, wspace="root", pole=(s * 0.9, -0.6, 0.6)), O: off}
    P = mod(B, dy=-0.08, drx=3, dry=-s * 20, ut=(5, -s * 30, s * 5), R=kw.get("R"), L=kw.get("L"))
    if extra_wind:
        a.at(extra_wind, mod(B, dy=-0.04, drx=1, dry=-s * 8, ut=(2, -s * 12, 0)), "Cubic", "InOut")
    a.at(wind, P, "Cubic", "In")
    gr = {"over": (s * 0.55, 1.05, -2.05), "side": (0.0, 0.3, -2.15), "under": (s * 0.35, 0.55, -2.05),
          "chest": (s * 0.4, 0.6, -2.1)}[style]
    wr = wd[1] if wd else {"over": (0, 0.05, -1), "side": (-s * 0.25, 0, -1), "under": (0, 0.35, -1),
                           "chest": (0, 0.1, -1)}[style]
    kw = {hand: (gr, wr, "root"), O: None if keep_off else ((-s * 1.1, -0.2, -0.75),)}
    P = mod(B, dy=-0.28, drx=-5, dry=s * 12, ut=(-12, s * 24, 0), R=kw.get("R"), L=kw.get("L"), head=(-3, 0))
    a.at(rel, P, "Cubic", "Out").mark(rel, "Release")
    gf = {"over": (-s * 0.5, -0.4, -1.6), "side": (-s * 1.3, 0.2, -1.1), "under": (s * 0.4, 1.6, -1.6),
          "chest": (-s * 0.1, 0.2, -1.9)}[style]
    wf = {"over": (-s * 0.35, -0.3, -1), "side": (-s * 1, 0, -0.3), "under": (0, 0.9, -0.6),
          "chest": (0, 0, -1)}[style]
    kw = {hand: (gf, wf, "root")}
    P2 = mod(P, dy=-0.05, drx=-3, dry=s * 4, ut=(-18, s * 32, 0), R=kw.get("R"), L=kw.get("L"), head=(-4, 0))
    a.at(min(rel + follow, length - 0.15), P2, "Cubic", "InOut")
    a.at(length, B)
    return a


# ----------------------------------------------------------------------------------------- mounts and riding
def astride(y=-0.45, spread=32, hip=62, knee=-78, rx=0.0, ry=0.0, rz=0.0, ut=(0, 0, 0), rise=0.0):
    """Seated astride a horse/elephant/camel. In-place: the mount's seat weld places the character; the legs
    straddle (thighs spread and forward, shins down along the flanks). rise = standing in the stirrups (0..1)."""
    P = Pose()
    P.root(y + 0.45 * rise, rx, ry, rz)
    h = hip * (1 - 0.45 * rise)
    k = knee * (1 - 0.35 * rise)
    P.leg("R", (h, 0, spread), k, (-(h + k) * 0.6, 0, -spread * 0.5))
    P.leg("L", (h, 0, -spread), k, (-(h + k) * 0.6, 0, spread * 0.5))
    P.torso(*ut)
    return P


def jump_mount(C, short, B, seat, length=1.0, take=0.28, land=0.62, weapon="none", apex_y=1.3, **txt):
    """Crouch, spring up (apex), land into `seat` (the first pose of the ride loop) and absorb."""
    a = Anim(C, short, length, weapon=weapon, lag=0.04, phases=(take, land), **txt)
    a.at(0, B)
    P = mod(B, dy=-0.45, drx=-8, ut=(-12, 0, 0), head=(-6, 0))
    a.at(take - 0.1, P, "Cubic", "In")
    J = Pose(seat)
    J.root(apex_y, -4, seat.rargs["ry"], 0)
    J.leg("R", (85, 0, 30), -110, (20, 0, -10))
    J.leg("L", (85, 0, -30), -110, (20, 0, 10))
    J.torso(-6, 0, 0)
    for j in ("RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm", "LeftHand"):
        if j in seat.r:
            J.r[j] = seat.r[j]
    J.head(-4, 0)
    a.at(take + 0.12, J, "Cubic", "Out").mark(take, "SFX_Leap")
    S2 = Pose(seat)
    S2.root(seat.rargs["y"] - 0.25, seat.rargs["rx"] - 6, seat.rargs["ry"], seat.rargs["rz"])
    if seat.fargs is not None:
        S2.feet(**seat.fargs)
    S2.head(-6, 0)
    a.at(land, S2, "Cubic", "Out").mark(land, "SFX_Land")
    a.at(length, seat)
    return a
