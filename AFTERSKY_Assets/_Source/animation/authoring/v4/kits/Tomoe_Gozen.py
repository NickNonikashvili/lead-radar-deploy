"""Tomoe Gozen (Historical, a naginata held two-handed; one-handed when the left hand is busy): Worth a Thousand.

v5: every move plays her signature. Crowd (2+ enemies near) and Duel (one Challenged foe) are different techniques,
so X, C and V have a Duel variant (selector "worth"); Z's split or pin is decided by game code.
  M1   four: a wide flat slash from right to left, a spinning ankle-high return sweep, a reversed pole-butt jab
       driven straight ahead, and a hopping rising arc that pops the target up.
  Z    Kabura-ya: the naginata upright as a bow stave, a quick full draw, the whistling arrow loosed, the
       follow-through (stage 1) | tail: a flat twirl into a low guard.
  X    Down the Steepest Slope: the warhorse bursts from a petal swirl, she vaults on and charges 45 studs; Crowd:
       a rearing sweep that launches; Duel (variant): a couched thrust that knocks down | tail: leaps down into guard.
  C    Against the Saddle: lunge, seize, crushed against the ghostly saddle (stage 1) | Crowd recast on hit: Hurl
       into the densest group; Duel (variant): she swings down and slams the foe at her feet | tail: guard.
  V    Ikki Tosen: plants and roars her name (0.8 s), Crowd: a storm of two whirling turns (stage 1) | recast:
       Leaping Wheel, the knockdown; Duel (variant, also the Nanori hold's release): the white-line dash-cut and
       three returning cuts | tail: planted upright.
  F    The Charge at Awazu: ties back her hair (1.2 s), mounts the rearing horse, three passes through the ring,
       leaps to seize the healthiest foe and slams them down (super armour) | tail: rises with the naginata planted.
  Awaken  The Pine Grove at Awazu: kneels with the naginata across her lap, rises, leaps onto the white spectral
       horse (the change), rears with the blade high, charges, swings down into guard.
  Extras  CrowdSweep (M1 finisher at 3+ stacks), MountedRide and MountedSweep (X hold), Unbroken (passive Demon or
       God), Nanori (the challenge, upper body).
"""
from powers_v4_lib import *  # noqa: F401,F403
import powers_v4_lib as _V

HIP_L = (-0.35, -0.85, 0.2, 0.55)
# astride the horse: thighs spread forward, knees bent back
RIDE = {"RightUpperLeg": (58, 0, 26), "RightLowerLeg": (-78, 0, 0), "LeftUpperLeg": (58, 0, -26),
        "LeftLowerLeg": (-78, 0, 0)}
# standing with the naginata planted butt-down at her right side, upright
PLANTED = dict(R=(0.45, -0.4, -0.25, 0.72), aim=(0.02, 1, 0.05), one_hand=True)
GUARD = dict(lt=(-10, 26, 0), lt_p=(0, -0.65, 0), ut=(-4, 8, 0), R=(0.4, -0.45, -0.1, 0.72), aim=(-0.1, 0.3, -1),
             feet=lunge("L", 1.15))

# =========================================================================================== M1: naginata
M1 = [
    # 1. a wide flat slash at full reach: the naginata let out to the end of the shaft in her right hand,
    #    swept from right to left while her left arm flies back for balance
    Clip([
        K(0.14, S(lt=(2, -14, 0), lt_p=(0, -0.45, 0), ut=(2, -22, 0), R=(0.85, 0.25, 0.35, 0.95),
                  aim=(0.8, 0.3, 0.5), one_hand=True, L=(-0.3, 0.1, -0.8, 0.7), feet=lunge("L", 1.05))),
        K(0.08, S(lt=(-14, 16, 0), lt_p=(0, -0.85, 0), ut=(-6, 26, 0), head=(8, 0, 0), R=(-0.45, 0.1, -0.9, 1),
                  aim=(-0.85, 0.05, -0.5), one_hand=True, L=(-0.75, 0.1, 0.55, 0.95), feet=lunge("L", 1.45)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=14, arc=200, tilt=0, spin=1, width=1.4, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=1.2, count=10, dur=0.4, color="second", motif="petal")]),
        K(0.18, S(lt=(-10, 14, 0), lt_p=(0, -0.78, 0), ut=(-4, 22, 0), head=(6, 0, 0), R=(-0.4, 0.1, -0.9, 0.95),
                  aim=(-0.8, 0.1, -0.55), one_hand=True, L=(-0.7, 0.05, 0.5, 0.9), feet=lunge("L", 1.4)), hold=0.08),
    ], notes="A wide flat slash at full one-handed reach, right to left, the left arm flung back (14 studs)."),
    # 2. the return: she drops onto one knee and sweeps ankle-high from left to right
    Clip([
        K(0.12, S(lt=(-6, 30, 0), lt_p=(0, -0.55, 0), ut=(-2, 14, 0), R=(-0.3, -0.25, -0.75, 0.85),
                  aim=(-0.85, -0.25, -0.45), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-16, -28, 0), lt_p=(0, -1.25, 0), ut=(-6, -16, 0), head=(10, 0, 0), R=(0.75, -0.5, -0.4, 1),
                  aim=(0.85, -0.45, -0.3), feet=kneel("R")), ease="inout", snap=0.15, hitstop=0.07, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="feet", radius=14, arc=200, tilt=-6, spin=-1, width=1.4, dur=0.26, color="main",
                 particles=True),
              FX("burst", anchor="feet", dist=5, size=2.0, count=14, dur=0.5, color="second", motif="petal"),
              FX("burst", anchor="feet", dist=5, size=1.6, count=10, dur=0.6, color="accent", motif="dust")]),
        K(0.2, S(lt=(-12, -24, 0), lt_p=(0, -1.2, 0), ut=(-4, -12, 0), head=(8, 0, 0), R=(0.7, -0.5, -0.45, 0.95),
                 aim=(0.85, -0.45, -0.3), feet=kneel("R")), hold=0.1),
    ], notes="Drops onto one knee for an ankle-high return sweep from left to right."),
    # 3. the naginata reversed: a straight jab with the pole-butt
    Clip([
        K(0.12, S(lt=(6, -22, 0), lt_p=(0, -0.5, 0), ut=(4, -10, 0), R=(0.45, -0.4, 0.2, 0.62),
                  aim=(0.05, 0.35, 1), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-18, 12, 0), lt_p=(0, -0.8, 0), ut=(-8, 8, 0), head=(8, 0, 0), R=(0.1, -0.05, -1, 1),
                  aim=(0.0, 0.3, 1), feet=lunge("L", 1.45)), snap=0.2, hitstop=0.08, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="front", dist=4, size=1.6, count=14, dur=0.4, color="second", motif="spark"),
              FX("ring", anchor="front", dist=4, radius=6, width=0.9, dur=0.35, air=True, color="main")]),
        K(0.16, S(lt=(-12, 8, 0), lt_p=(0, -0.72, 0), ut=(-4, 6, 0), R=(0.15, -0.1, -0.9, 0.92),
                  aim=(0.0, 0.3, 1), feet=lunge("L", 1.4)), hold=0.08),
    ], notes="The naginata reversed for a straight pole-butt jab."),
    # 4. a hop and a rising arc from low behind to high in front: the target pops up
    Clip([
        K(0.12, S(lt=(-16, -24, 0), lt_p=(0, -0.9, 0), ut=(-6, -12, 0), R=(0.55, -0.6, 0.15, 0.9),
                  aim=(0.4, -0.55, 0.7), feet=lunge("L", 1.1))),
        K(0.06, S(lt=(-10, -6, 0), lt_p=(0, -0.6, 0), ut=(-2, -4, 0), R=(0.35, -0.55, -0.5, 0.95),
                  aim=(0.15, -0.45, -0.9), feet=lunge("L", 1.0)), ease="linear"),
        K(0.1, S(lt=(10, 8, 0), lt_p=(0, 1.0, 0), ut=(8, 4, 0), head=(-10, 0, 0), R=(0.15, 0.95, -0.3, 1),
                 aim=(0.05, 0.95, -0.3), feet=air(0.5, 0.6), air=True), snap=0.15, hitstop=0.08, hit=True,
          fx=[FX("slash", anchor="root", radius=14, arc=200, tilt=90, spin=1, width=1.4, dur=0.26, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=2.0, count=18, dur=0.5, color="second", motif="petal"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(-12, 20, 0), lt_p=(0, -0.7, 0), ut=(-4, 8, 0), R=(0.4, -0.4, -0.15, 0.75), aim=(-0.1, 0.3, -1),
                 feet=lunge("L", 1.15)), ease="in", hold=0.2),
    ], notes="A hop and a rising arc that pops the target up lightly."),
]

# =========================================================================================== Z: Kabura-ya
# Stage 1 (lock 1.1 s): the naginata raised as a bow stave, a quick full draw (the bowstring creak is the warning),
# the whistling arrow loosed, the archer's follow-through while it splits (Crowd) or pins (Duel) far ahead.
# Tail: the twirl down into a low guard. The hold keeps the 0.7 s full draw (its Charge loop).
_BOW = dict(R=(0.0, 0.12, -1, 1), aim=(0.02, 1, 0.05), one_hand=True)      # the naginata upright as a bow stave
_FOLLOW = S(lt=(6, 70, 0), lt_p=(0, -0.3, 0), ut=(6, 12, 0), head=(4, 0, 0), L=(-0.2, 0.2, 0.95, 0.95),
            feet=lunge("R", 1.05), **_BOW)
Z = Move(
    tap=Clip([
        # side-on, the naginata raised upright before her; the left hand finds the string
        K(0.2, S(lt=(4, 62, 0), lt_p=(0, -0.35, 0), ut=(4, 12, 0), R=(0.05, 0.5, -0.85, 0.9), aim=(0, 1, 0.05),
                 one_hand=True, L=(0.15, 0.5, -0.9, 0.78), feet=lunge("R", 1.0)), ease="inout",
          fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.4, color="main")]),
        # full draw to the cheek: the bowstring creaks (the warning)
        K(0.22, S(lt=(2, 72, 0), lt_p=(0, -0.45, 0), ut=(2, 14, 0), L=(0.05, 0.3, -0.9, 0.38), feet=lunge("R", 1.1),
                  **_BOW), label="gather", hold=0.2, tremble=1.4, sfx=["tomoe_gozen/bowstring"],
          fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.4, color="main"),
              FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.5, color="second", motif="petal")]),
        # loosed: the string hand flies back and the turnip-headed arrow shrieks away
        K(0.07, S(lt=(-4, 74, 0), lt_p=(0, -0.5, 0), ut=(-2, 14, 0), L=(-0.1, 0.25, 0.95, 0.92),
                  feet=lunge("R", 1.15), **_BOW), snap=0.2, hit=(0.0, 0.3), tier="Medium", mark="Release",
          label="release", sfx=["tomoe_gozen/kabura_whistle"],
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=60, speed=200, trail=True, impact=True, color="main"),
              FX("burst", anchor="hand_r", size=1.8, count=16, dur=0.5, color="second", motif="petal"),
              FX("flash", intensity=0.2, dur=0.1, color="core"),
              FX("shake", intensity=0.25, dur=0.15)]),
        # the archer's follow-through, both arms spread; far ahead the arrow splits into silver petals
        K(0.22, _FOLLOW, ease="out", hold=0.12, sfx=[SFX("tomoe_gozen/petal_split", delay=0.06)],
          fx=[FX("burst", anchor="front", dist=60, size=3.4, count=26, dur=1.0, color="second", motif="petal",
                 delay=0.06),
              FX("ring", anchor="front", dist=60, radius=8, width=1.4, dur=0.6, color="main", delay=0.06),
              FX("cone", anchor="front", dist=60, length=24, angle=50, dur=0.5, color="second", delay=0.08)]),
        Tail("She holds the follow-through, then twirls the naginata flat and sinks into a low guard."),
        K(0.24, tweak(_FOLLOW, lt=(4, 66, 0), L=(-0.3, 0.0, 0.85, 0.85)), ease="inout", hold=0.15),
        # a twirl to the right, the naginata whirled flat
        K(0.32, S(lt=(0, 0, 0), lt_p=(0, -0.4, 0), R=(0.6, 0.2, -0.5, 0.9), aim=(1, 0.1, -0.3), feet=stand(0.7)),
          spin=-360,
          fx=[FX("slash", anchor="root", radius=8, arc=340, tilt=4, spin=-1, width=0.9, dur=0.3, color="second",
                 delay=-0.25)]),
        # down into a low guard
        K(0.3, S(lt=(-14, 26, 0), lt_p=(0, -0.8, 0), ut=(-4, 8, 0), R=(0.4, -0.5, -0.15, 0.75),
                 aim=(-0.1, -0.05, -1), feet=lunge("R", 1.15)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="feet", size=2.0, count=12, dur=1.4, color="second", motif="petal")]),
    ], notes="The naginata upright as a bow stave: a quick draw, the whistling arrow loosed, the follow-through "
             "(stage 1, 1.1 s); tail: a flat twirl into a low guard."),
    strike=strike("line", knock="back", power=10, reach=60, width=7),
    # the full-draw hold: the arrow pierces a 100-stud line and everyone it passes counts toward her stacks for 5 s
    release_strike=strike("line", knock="back", power=10, reach=100, width=7, pierce=True, counted=5.0),
    hold_fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=1.0, count=6, dur=0.4, loop=True, color="second", motif="petal")],
)

# =========================================================================================== X: the warhorse
# Stage 1 (lock 1.2 s): a hand raised and the warhorse bursts out of a petal swirl (hoofbeats are the warning), she
# vaults into the saddle and charges 45 studs, then the ending her state picks:
#   Crowd (tap): the horse rears and she lets loose a wide rearing sweep that launches 8 studs.
#   Duel (variant): low in the saddle, one straight naginata thrust through the Challenged foe that knocks down.
# Tail: she leaps down from the saddle into guard. Hold: she stays mounted 5 s (MountedRide, MountedSweep).
_GALLOP = dict(R=(0.3, -0.25, -0.75, 0.9), aim=(0.0, 0.0, -1), legs=RIDE, air=True)


def _x_charge():
    return [
        # a hand raised: the lacquer-black horse bursts from a petal swirl behind her
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.35, 0.9, -0.1, 0.92),
                  aim=(0.0, 1, -0.2), one_hand=True, L=(-0.35, 0.5, -0.6, 0.75), feet=stand(0.65)), ease="inout",
          hold=0.04, sfx=["tomoe_gozen/hooves"],
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=-4, size=14, strike=0.3, dur=2.4,
                 color="dark", color2="main"),
              FX("burst", anchor="feet", dist=-6, size=3.0, count=26, dur=1.0, color="second", motif="petal")]),
        # crouched for the vault
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), R=(0.45, -0.35, -0.4, 0.8), aim=(0, 0.25, -1),
                  feet=squat(0.85)), ease="inout", label="gather", hold=0.06, tremble=1.4,
          fx=[FX("charge", anchor="feet", size=2.4, dur=0.3, color="main")]),
        # into the saddle
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, 2.2, 0), ut=(-2, 0, 0), **_GALLOP), ease="out", mark="VFX_Dash",
          label="release",
          fx=[FX("trail", anchor="root", dur=0.8, width=4.0, afterimages=4, color="main"),
              FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="spark")]),
        # the gallop: bobbing in the saddle, the blade levelled, hooves striking sparks (trampled: light hits)
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, 1.9, 0), ut=(-6, 0, 0), head=(14, 0, 0), **_GALLOP), ease="inout",
          hit=(0.0, 0.34),
          fx=[FX("burst", anchor="feet", size=1.8, count=14, dur=0.4, color="accent", motif="spark")]),
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, 2.35, 0), ut=(-4, 0, 0), head=(10, 0, 0), **_GALLOP), ease="inout"),
        K(0.12, S(lt=(-28, 0, 0), lt_p=(0, 1.9, 0), ut=(-6, 0, 0), head=(14, 0, 0), **_GALLOP), ease="inout",
          fx=[FX("burst", anchor="feet", size=1.8, count=14, dur=0.4, color="accent", motif="spark")]),
    ]


def _x_dismount():
    return [
        Tail("She leaps down from the saddle and settles into guard while the horse dissolves into petals."),
        K(0.26, S(lt=(-16, 26, 0), lt_p=(0, -0.85, 0), ut=(-4, 8, 0), R=(0.4, -0.45, -0.1, 0.75),
                  aim=(-0.1, 0.3, -1), feet=lunge("L", 1.2)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=8, width=1.2, dur=0.5, color="second"),
              FX("burst", anchor="feet", size=2.4, count=16, dur=1.0, color="accent", motif="dust")]),
        K(0.26, S(**GUARD), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="root", size=2.0, count=12, dur=1.6, color="second", motif="petal")]),
    ]


X_CROWD = Clip(_x_charge() + [
    # the horse rears: she winds the naginata high over her right shoulder
    K(0.14, S(lt=(16, -24, 0), lt_p=(0, 2.9, 0), ut=(10, -14, 0), head=(-6, 0, 0), R=(0.6, 0.7, 0.3, 0.95),
              aim=(0.75, 0.45, 0.45), legs=RIDE, air=True), ease="out", hold=0.04, tremble=1.2),
    # the rearing sweep: a wide arc that launches
    K(0.09, S(lt=(-16, 36, 0), lt_p=(0, 2.2, 0), ut=(-6, 20, 0), head=(8, 0, 0), R=(-0.25, -0.05, -0.95, 1),
              aim=(-0.9, -0.1, -0.4), legs=RIDE, air=True), snap=0.2, tier="Heavy", hit=True, mark="VFX_Sweep",
      sfx=["tomoe_gozen/naginata_sweep"],
      fx=[FX("slash", anchor="root", radius=16, arc=300, tilt=8, spin=1, width=1.8, dur=0.32, color="main",
             particles=True),
          FX("ring", anchor="feet", radius=14, width=1.6, dur=0.5, color="second"),
          FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="second", motif="petal"),
          FX("shake", intensity=0.45, dur=0.25)]),
] + _x_dismount(), notes="Crowd: calls the warhorse, vaults on, gallops 45 studs, rears, a wide rearing sweep that "
                         "launches 8 studs (stage 1, 1.2 s); tail: leaps down into guard.")

X_DUEL = Move(tap=Clip(_x_charge() + [
    # low in the saddle, the naginata couched like a lance, drawn back along her side
    K(0.14, S(lt=(-34, 6, 0), lt_p=(0, 1.8, 0), ut=(-8, 10, 0), head=(18, 0, 0), R=(0.5, -0.35, 0.12, 0.6),
              aim=(0.03, -0.04, -1), one_hand=True, L=(-0.1, -0.25, -0.8, 0.62), legs=RIDE, air=True), ease="out",
      hold=0.04, tremble=1.0),
    # one straight thrust through the Challenged foe: it knocks them down
    K(0.08, S(lt=(-36, -6, 0), lt_p=(0, 1.75, 0), ut=(-10, -8, 0), head=(20, 0, 0), R=(0.12, -0.12, -1, 0.95),
              aim=(0.0, -0.08, -1), legs=RIDE, air=True), snap=0.2, tier="Heavy", hit=True, mark="VFX_Sweep",
      sfx=["tomoe_gozen/white_line"],
      fx=[FX("trail", anchor="tip", dur=0.3, width=1.6, afterimages=3, color="core"),
          FX("burst", anchor="front", dist=6, size=2.6, count=22, dur=0.6, color="core", motif="spark"),
          FX("ring", anchor="front", dist=6, radius=7, width=1.2, dur=0.4, air=True, color="main"),
          FX("shake", intensity=0.5, dur=0.25)]),
] + _x_dismount(), notes="Duel: calls the warhorse, vaults on, gallops 45 studs, one straight couched thrust that "
                         "knocks the Challenged foe down (stage 1, 1.2 s); tail: leaps down into guard."),
    strike=strike("line", knock="down", power=9, reach=45, width=6))

X = Move(
    tap=X_CROWD,
    variants={"Duel": X_DUEL}, selector="worth", tap_variant="Crowd",
    strike=strike("line", knock="up", power=8, reach=45, width=8),
    motion=dash("VFX_Dash", "VFX_Sweep", 45),
    hold_fx=[FX("burst", anchor="feet", size=2.0, count=8, dur=0.4, loop=True, color="second", motif="petal"),
             FX("charge", anchor="feet", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: against the saddle
# Stage 1 (lock 1.2 s): crouched with the gauntlet flaring (the warning), the 15-stud lunge, the seize, hoisted
# against her ghostly saddle and crushed there (the 1.0 s stun).
#   Crowd recast, on hit (0.6 s): Hurl - a twist and the throw into the densest group within 25 studs. If she
#   doesn't recast she drops them stunned at her feet (the rest of the stun is hers) and keeps the 20% refund.
#   Duel (variant, no recast): she swings down off the saddle and slams the foe at her feet (+1 tier).
_C_CROUCH = S(lt=(-18, 16, 0), lt_p=(0, -0.95, 0), ut=(-6, 10, 0), head=(12, 0, 0), R=(0.5, -0.45, 0.3, 0.85),
              aim=(0.25, -0.35, 0.9), one_hand=True, L=(-0.15, -0.05, -0.9, 0.8), feet=lunge("L", 1.25))
_CRUSH = S(lt=(18, -10, 0), lt_p=(0, 2.4, 0), ut=(10, -6, 0), head=(-6, 0, 0), R=(0.55, 0.6, 0.25, 0.95),
           aim=(0.2, 1, 0.25), one_hand=True, L=(-0.2, -0.4, -0.2, 0.45), legs=RIDE, air=True)


def _c_seize(crush_hold):
    return [
        K(0.22, _C_CROUCH, ease="inout", label="gather", hold=0.12, tremble=1.5, mark="VFX_Lunge@+0.12",
          sfx=["tomoe_gozen/gauntlet"],
          fx=[FX("charge", anchor="hand_l", size=2.2, dur=0.34, color="main")]),
        # the 15-stud lunge: she seizes them
        K(0.1, S(lt=(-26, 20, 0), lt_p=(0, -0.9, 0), ut=(-8, 12, 0), head=(14, 0, 0), R=(0.5, -0.45, 0.3, 0.85),
                 aim=(0.25, -0.35, 0.9), one_hand=True, L=(0.0, 0.0, -1, 0.95), feet=lunge("L", 1.75)), snap=0.2,
          tier="Heavy", hit=True, mark="GrabStart", label="release",
          fx=[FX("tether", anchor="hand_l", dist=15, width=1.2, dur=0.4, hand=True, color="main"),
              FX("trail", anchor="root", dur=0.3, width=3.0, afterimages=3, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="petal")]),
        # hoisted up against her saddle: the ghostly horse rises under her
        K(0.22, S(lt=(8, -10, 0), lt_p=(0, 2.0, 0), ut=(6, -6, 0), R=(0.55, 0.5, 0.2, 0.9), aim=(0.2, 1, 0.2),
                  one_hand=True, L=(-0.3, -0.45, -0.35, 0.55), legs=RIDE, air=True), ease="out",
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=12, strike=0.15, dur=2.0,
                 color="dark", color2="main"),
              FX("burst", anchor="feet", size=2.6, count=20, dur=0.7, color="second", motif="petal")]),
        # crushed there as the horse rears
        K(0.16, _CRUSH, hold=crush_hold, tremble=1.6, hitstop=0.1, hit=True, sfx=["tomoe_gozen/saddle_crush"],
          fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=6, width=1.0, dur=0.5, air=True, color="second")]),
    ]


C_CROWD = Clip(_c_seize(0.3) + [
    Cut("Hurl", window=0.6, on_hit=True,
        strike=strike("circle", knock="down", power=10, radius=10, centre=20),
        notes="On hit (0.6 s): twist in the saddle and hurl them into the densest group within 25 studs, knocking "
              "down everyone they hit. Skip it to drop them stunned at your feet instead."),
    # a twist to the left and the hurl
    K(0.1, S(lt=(-20, 50, 0), lt_p=(0, 1.8, 0), ut=(-6, 20, 0), head=(6, 0, 0), R=(0.6, 0.3, 0.4, 0.9),
             aim=(0.4, 0.6, 0.7), one_hand=True, L=(-0.85, 0.25, -0.5, 0.95), legs=RIDE, air=True), snap=0.2,
      hitstop=0.12, mark="Throw",
      fx=[FX("slash", anchor="root", radius=9, arc=180, tilt=20, spin=1, width=1.2, dur=0.26, color="main"),
          FX("burst", anchor="hand_l", size=2.0, count=16, dur=0.5, color="second", motif="petal")]),
    # down from the saddle as they hit the pack 20 studs off in a burst of petals and dust
    K(0.24, S(lt=(-12, 30, 0), lt_p=(0, -0.75, 0), ut=(-4, 12, 0), head=(8, 0, 0), R=(0.4, -0.45, -0.1, 0.75),
              aim=(-0.25, 0.25, -1), L=(-0.4, -0.5, 0.1, 0.7), feet=lunge("L", 1.2)), ease="in", tier="Heavy",
      payoff=True, hit=True, mark=["Land", "GrabEnd"],
      fx=[FX("burst", anchor="front", dist=20, size=5.0, count=40, dur=1.2, color="second", motif="petal"),
          FX("burst", anchor="front", dist=20, size=4.0, count=20, dur=1.2, color="accent", motif="dust",
             delay=0.05),
          FX("ring", anchor="front", dist=20, radius=10, width=1.8, dur=0.6, color="main"),
          FX("debris", anchor="front", dist=20, count=14, size=1.6, dur=1.2),
          FX("shake", intensity=0.5, dur=0.3)]),
    Tail("Guard, while the petals settle over the pack she threw them into."),
    K(0.3, S(**GUARD), ease="inout", hold=0.45,
      fx=[FX("burst", anchor="front", dist=20, size=4.0, count=18, dur=1.8, color="second", motif="petal")]),
], notes="Crowd: lunge and seize, hoisted against her saddle and crushed (stage 1, 1.2 s); recast on hit: Hurl into "
         "the densest group; tail: guard.")

C_DUEL = Move(tap=Clip(_c_seize(0.18) + [
    # she hauls the foe high in the saddle...
    K(0.12, S(lt=(20, 14, 0), lt_p=(0, 2.6, 0), ut=(12, 8, 0), head=(-8, 0, 0), R=(0.6, 0.55, 0.3, 0.9),
              aim=(0.25, 1, 0.25), one_hand=True, L=(-0.35, 0.75, -0.25, 0.8), legs=RIDE, air=True), ease="out"),
    # ...and swings down off the horse, slamming them at her feet in a wide stance (+1 tier)
    K(0.14, S(lt=(-36, -8, 0), lt_p=(0, -0.7, 0), ut=(-14, -6, 0), head=(16, 0, 0), R=(0.6, 0.15, 0.3, 0.8),
              aim=(0.3, 0.9, 0.35), one_hand=True, L=(-0.1, -0.75, -0.65, 0.95), feet=wide(1.15, 0.15)), ease="in",
      tier="Heavy", hit=True, mark=["Impact", "GrabEnd", "Land"], sfx=["tomoe_gozen/saddle_crush"],
      fx=[FX("burst", anchor="front", dist=2.5, size=4.4, count=36, dur=1.0, color="second", motif="petal"),
          FX("ring", anchor="front", dist=2.5, radius=9, width=1.8, dur=0.5, color="main"),
          FX("cracks", anchor="front", dist=2.5, radius=10, dur=1.4, color="main"),
          FX("shake", intensity=0.6, dur=0.3)]),
    K(0.12, S(lt=(-30, -6, 0), lt_p=(0, -0.65, 0), ut=(-12, -4, 0), head=(14, 0, 0), R=(0.6, 0.1, 0.3, 0.8),
              aim=(0.3, 0.9, 0.35), one_hand=True, L=(-0.1, -0.7, -0.6, 0.9), feet=wide(1.15, 0.15)), hold=0.04),
    Tail("She rises off the downed foe into guard."),
    K(0.32, S(**GUARD), ease="inout", hold=0.45,
      fx=[FX("burst", anchor="root", size=2.4, count=14, dur=1.6, color="second", motif="petal")]),
], notes="Duel: lunge and seize, crushed against the saddle, then she swings down and slams the foe at her feet "
         "(+1 tier; stage 1, 1.4 s); tail: guard."),
    strike=strike("point", knock="down", power=12))

C = Move(
    tap=C_CROWD,
    variants={"Duel": C_DUEL}, selector="worth", tap_variant="Crowd",
    strike=strike("line", knock="none", power=6, reach=15, width=5),
    motion=dash("VFX_Lunge", "GrabStart", 15),
    # the hold: she hauls the foe onto the horse and rides 30 studs before the throw
    release_motion=dash("GrabStart", "Throw", 30),
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.4, count=6, dur=0.4, loop=True, color="second", motif="petal")],
)

# =========================================================================================== V: Ikki Tosen
# The 0.8 s windup is the design's own: she plants the naginata and roars her name (a war conch and a text cue; no
# voice), the ring of war banners flares. The first hit lands at 0.8 s.
#   Crowd (tap), stage 1 (lock 1.3 s): two whirling turns, a 25-stud storm that strikes each enemy once per enemy
#   caught (max 6). Recast (0.7 s): Leaping Wheel - one leaping turn over the crowd, the last hit, knockdown 0.6 s.
#   Without it the banner ring stays 3 s: enemies inside it keep counting toward her Thousand stacks.
#   Duel (variant, lock 1.4 s): the white-line dash-cut 30 studs through the Challenged foe, three returning cuts.
# The hold (Nanori) challenges the strongest foe even in a crowd, so its release is the Duel version.
_ROAR = S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(16, 0, 0), L=(-0.9, 0.35, -0.15, 0.95),
          feet=wide(0.9), **PLANTED)
_ROAR_HELD = S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(14, 0, 0), head=(18, 0, 0), L=(-0.9, 0.45, -0.1, 0.95),
               feet=wide(0.92), **PLANTED)


def _v_roar(hold=0.3):
    return [
        # the naginata planted upright, her free arm flung wide: she roars her name; the war banners flare
        K(0.24, _ROAR, ease="out", sfx=["tomoe_gozen/conch"],
          fx=[FX("spikes", anchor="feet", pattern="ring", length=25, count=10, height=12, dur=1.2, color="main"),
              FX("ring", anchor="feet", radius=25, width=2.0, dur=0.8, color="main"),
              FX("shake", intensity=0.35, dur=0.3)]),
        K(0.16, _ROAR_HELD, label="gather", hold=hold, tremble=1.6, sfx=["tomoe_gozen/banners"],
          fx=[FX("burst", anchor="head", size=2.0, count=14, dur=0.8, color="accent", motif="spark")]),
    ]


def _return_cut(lt, R, aim, tilt, spin, last=False):
    return K(0.1, S(lt=lt, lt_p=(0, -0.8, 0), ut=(-6, lt[1] * 0.5, 0), R=R, aim=aim, feet=wide(1.1, 0.2)),
             snap=0.15 if last else 0.0, hitstop=0.06, tier="Heavy" if last else None, hit=True,
             sfx=["tomoe_gozen/white_line"] if last else None,
             fx=[FX("slash", anchor="front", dist=12, radius=10, arc=180, tilt=tilt, spin=spin, width=0.9, dur=0.22,
                    color="second", particles=True),
                 FX("burst", anchor="front", dist=12, size=2.4 if last else 1.6, count=22 if last else 12, dur=0.5,
                    color="main", motif="spark")]
             + ([FX("shake", intensity=0.5, dur=0.3)] if last else []))


V_CROWD = Clip(_v_roar() + [
    # the storm: two flat whirling turns low on the ground (hits from 0.8 s)
    K(0.34, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), R=(0.75, 0.05, -0.45, 0.95), aim=(1, 0.0, -0.25),
              feet=wide(1.05)), spin=720, hitstop=0.06, hit=(-0.24, 0.05), label="release",
      sfx=[SFX("tomoe_gozen/naginata_sweep", delay=-0.24)],
      fx=[FX("slash", anchor="root", radius=25, arc=360, tilt=0, spin=1, width=2.0, dur=0.3, color="second",
             particles=True, delay=-0.24),
          FX("slash", anchor="root", radius=25, arc=360, tilt=8, spin=1, width=2.0, dur=0.3, color="main",
             particles=True, delay=-0.1),
          FX("cyclone", anchor="root", radius=12, height=14, dur=0.9, color="second", delay=-0.24)]),
    # the storm settles: the blade held flat and low at her side, eyes on the crowd
    K(0.14, S(lt=(-10, -14, 0), lt_p=(0, -0.65, 0), ut=(-4, -8, 0), R=(0.65, -0.2, -0.45, 0.9),
              aim=(0.9, -0.2, -0.4), feet=wide(1.05)), hold=0.1),
    Cut("Leaping Wheel", window=0.7,
        strike=strike("circle", knock="down", power=8, radius=25, centre=0),
        notes="One leaping turn over the crowd: the storm's last hit on everyone in 25 studs, knockdown 0.6 s. "
              "Skip it and the banner ring stands 3 s, holding her Thousand stacks."),
    # a leaping turn, the blade tilted high: the last hit knocks everyone down
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, 1.5, 0), ut=(4, 0, 0), R=(0.8, 0.45, -0.3, 0.95), aim=(0.9, 0.4, -0.2),
             feet=air(0.5, 0.5), air=True), spin=360, tier="Heavy", hit=(-0.2, 0.05), mark="VFX_Jump",
      sfx=[SFX("tomoe_gozen/naginata_sweep", delay=-0.2)],
      fx=[FX("slash", anchor="root", radius=25, arc=360, tilt=22, spin=1, width=2.4, dur=0.3, color="main",
             particles=True, delay=-0.22),
          FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="second", motif="petal")]),
    # landing crouched, the blade drawn low behind
    K(0.18, S(lt=(-16, -30, 0), lt_p=(0, -0.9, 0), ut=(-6, -12, 0), R=(0.55, -0.35, 0.35, 0.82),
              aim=(0.5, -0.25, 0.8), feet=lunge("L", 1.2)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=25, width=2.4, dur=0.6, color="main"),
          FX("shake", intensity=0.5, dur=0.3)]),
    Tail("Upright again, the naginata planted, petals falling round the banner ring."),
    K(0.34, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(8, 0, 0), L=HIP_L, feet=wide(0.85),
              **PLANTED), ease="inout", hold=0.5,
      fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.8, color="second", motif="petal")]),
], notes="Crowd: plants and roars her name (0.8 s), a 25-stud storm of two whirling turns (stage 1, 1.3 s); recast: "
         "Leaping Wheel, the knockdown; tail: planted upright.")

V_DUEL = Clip(_v_roar(0.13) + [
    # the blade drawn low behind as she drops for the dash
    K(0.1, S(lt=(-14, -26, 0), lt_p=(0, -0.7, 0), ut=(-6, -12, 0), R=(0.55, -0.35, 0.35, 0.82),
             aim=(0.5, -0.25, 0.8), feet=lunge("L", 1.45)), ease="inout", mark="VFX_Dash", label="release"),
    # the white-line dash-cut, 30 studs straight through the Challenged foe (at 0.8 s)
    K(0.1, S(lt=(-24, 20, 0), lt_p=(0, -0.78, 0), ut=(-8, 20, 0), head=(10, 0, 0), R=(-0.3, -0.1, -0.9, 0.95),
             aim=(-0.85, 0.05, -0.5), feet=lunge("L", 1.5)), snap=0.15, hitstop=0.12, hit=True, mark="VFX_DashCut",
      sfx=["tomoe_gozen/white_line"],
      fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=6, color="second"),
          FX("slash", anchor="root", radius=30, arc=200, tilt=0, spin=1, width=0.7, dur=0.3, color="second"),
          FX("burst", anchor="root", size=2.4, count=20, dur=0.6, color="second", motif="petal")]),
    # three returning cuts flash across the foe; the last stuns 0.8 s
    _return_cut((-12, -24, 0), (0.7, 0.35, -0.5, 0.95), (0.8, 0.45, -0.3), 45, -1),
    _return_cut((-14, 24, 0), (-0.25, 0.4, -0.85, 0.95), (-0.8, 0.45, -0.35), -45, 1),
    _return_cut((-20, 0, 0), (0.25, -0.2, -0.95, 0.95), (0.1, -0.35, -1), 85, 1, last=True),
    Tail("Upright again, the naginata planted, while the single white line fades."),
    K(0.26, S(**GUARD), ease="inout", hold=0.1),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(8, 0, 0), L=HIP_L, feet=wide(0.85),
              **PLANTED), ease="inout", hold=0.5,
      fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.6, color="second", motif="petal")]),
], notes="Duel: plants and roars her name (0.8 s), the white-line dash-cut 30 studs through the foe, three returning "
         "cuts, the last stuns (stage 1, 1.4 s); tail: planted upright.")

# the Nanori hold's release: the Duel version from the held roar, with a slower drop into the dash crouch
_V_REL = _V._auto_release(V_DUEL)
_V_REL.beats.insert(0, K(0.14, S(lt=(-6, 10, 0), lt_p=(0, -0.6, 0), ut=(-2, 6, 0), R=(0.45, -0.3, -0.4, 0.75),
                                 aim=(0.2, 0.1, -1), feet=wide(1.0, 0.1)), ease="inout"))

V = Move(
    tap=V_CROWD,
    variants={"Duel": Move(tap=V_DUEL, strike=strike("line", knock="none", power=9, reach=30, width=6),
                           motion=dash("VFX_Dash", "VFX_DashCut", 30))},
    selector="worth", tap_variant="Crowd",
    release=_V_REL,
    strike=strike("circle", knock="none", power=6, radius=25, centre=0),
    # the Nanori hold ends in the Duel dash-cut through the foe she just Challenged
    release_strike=strike("line", knock="none", power=9, reach=30, width=6),
    release_motion=dash("VFX_Dash", "VFX_DashCut", 30),
    hold_fx=[FX("ring", anchor="feet", radius=25, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="head", size=1.4, count=6, dur=0.4, loop=True, color="accent", motif="spark")],
)

# =========================================================================================== F: the charge at Awazu
# Committed under super armour. The 1.2 s windup is the design's: she ties back her hair (a rising taiko roll, the
# riders' ring forming) until the horse rears under her at 1.2 s. Three passes through the ring (one per wave of
# riders), the leap, the seize, the slam at 3.4 s. Tail: she rises with the naginata planted.


def _pass(lt, R, aim, spin, lp, fx_tilt):
    return K(0.4, S(lt=lt, lt_p=(0, lp, 0), ut=(lt[0] * 0.3, lt[1] * 0.4, 0), head=(10, 0, 0), R=R, aim=aim,
                    legs=RIDE, air=True), ease="inout", spin=spin, hitstop=0.1, hit=(-0.15, 0.05),
             sfx=[SFX("tomoe_gozen/naginata_sweep", delay=-0.15)],
             fx=[FX("slash", anchor="root", radius=16, arc=220, tilt=fx_tilt, spin=1 if spin >= 0 else -1, width=1.8,
                    dur=0.32, color="main", particles=True, delay=-0.12),
                 FX("trail", anchor="root", dur=0.5, width=4.0, afterimages=4, color="main", delay=-0.3),
                 FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="spark"),
                 FX("ring", anchor="feet", radius=16, width=1.4, dur=0.5, color="second")])


F = Move(
    tap=Clip([
        # she ties back her hair, both hands behind her head, the naginata standing up behind her
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.3, 0.85, 0.35, 0.55),
                 aim=(0.05, 1, 0.15), one_hand=True, L=(-0.3, 0.85, 0.35, 0.55), feet=stand(0.6)), ease="inout",
          mark="SuperArmorStart", sfx=["tomoe_gozen/taiko_roll"],
          fx=[FX("darken", intensity=0.55, dur=6.5),
              FX("field", anchor="feet", radius=50, dur=6.0, color="main"),
              FX("hero", shape="army", species="ghosts", anchor="feet", dist=0, size=50, strike=2.9, dur=5.5,
                 color="second", color2="main")]),
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.25, 0.8, 0.4, 0.5),
                 aim=(0.05, 1, 0.15), one_hand=True, L=(-0.25, 0.8, 0.4, 0.5), feet=stand(0.6)), hold=0.2,
          tremble=1.0,
          fx=[FX("ring", anchor="feet", radius=50, width=2.0, dur=1.0, color="main"),
              FX("burst", anchor="feet", size=4.0, count=30, dur=1.4, color="second", motif="petal")]),
        # onto the rearing horse at 1.2 s, the blade high: the riders start to wheel
        K(0.3, S(lt=(20, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.35, 0.95, -0.05, 0.95),
                 aim=(0.1, 0.9, -0.4), one_hand=True, L=(-0.25, -0.1, -0.85, 0.75), legs=RIDE, air=True),
          ease="out", hold=0.3, tremble=1.2, sfx=["tomoe_gozen/riders"],
          fx=[FX("summon", anchor="feet", count=1, size=9, dur=4.0, color="dark"),
              FX("flash", intensity=0.3, dur=0.15, color="main"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=0.8, color="accent", motif="spark")]),
        # three passes through the ring: cut to the right, wheel round and cut left, then the levelled lance
        _pass((-14, -30, 0), (0.85, 0.1, -0.35, 0.95), (1, 0.05, -0.2), -120, 2.2, 6),
        _pass((-14, 30, 0), (-0.35, 0.05, -0.85, 0.95), (-0.95, 0.05, -0.25), 240, 2.4, -6),
        _pass((-30, 0, 0), (0.25, -0.15, -0.95, 0.95), (0.0, -0.05, -1), -120, 2.1, 0),
        # off the horse in a leap, reaching for the healthiest foe
        K(0.26, S(lt=(-14, 0, 0), lt_p=(0, 3.6, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.55, 0.5, 0.3, 0.9),
                  aim=(0.3, 0.9, 0.3), one_hand=True, L=(0.0, 0.05, -1, 0.95), feet=air(0.5, 0.9), air=True),
          ease="out", hold=0.2, tier="Heavy", hit=True, mark="GrabStart",
          fx=[FX("tether", anchor="hand_l", dist=12, width=1.2, dur=0.5, hand=True, color="main"),
              FX("rays", anchor="feet", radius=40, count=8, height=160, dur=1.8, color="main")]),
        # slammed down on one knee: a pillar of blossoms and the riders wheel in
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -1.25, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.55, 0.45, 0.35, 0.9),
                 aim=(0.3, 0.9, 0.3), one_hand=True, L=(-0.05, -0.8, -0.6, 0.95), feet=kneel("R")), ease="in",
          hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate", "GrabEnd", "SuperArmorEnd@+0.3"],
          sfx=["tomoe_gozen/saddle_crush"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("pillar", anchor="front", dist=3, radius=10, height=150, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=3, size=9.0, count=55, dur=1.6, color="second", motif="petal"),
              FX("ring", anchor="feet", radius=50, width=5.0, count=4, dur=1.1, color="main"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="main"),
              FX("debris", anchor="feet", count=24, size=2.2, dur=1.6),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -1.2, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.55, 0.45, 0.35, 0.9),
                 aim=(0.3, 0.9, 0.3), one_hand=True, L=(-0.05, -0.75, -0.6, 0.95), feet=kneel("R")), hold=0.5,
          tremble=1.0),
        Tail("She rises with the naginata planted, petals falling round her while the riders ride on."),
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(8, 0, 0), L=HIP_L, feet=wide(0.8),
                 **PLANTED), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="feet", size=7.0, count=45, dur=2.2, color="second", motif="petal"),
              FX("zone", anchor="feet", radius=50, dur=2.4, color="main")]),
    ], notes="Ties back her hair (1.2 s), mounts the rearing horse, three passes, leaps to seize the healthiest, slams "
             "them down (under super armour); tail: rises with the naginata planted."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=50, centre=0),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # kneeling, the naginata across her lap, head bowed; the first petals fall
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.3, 0), head=(-18, 0, 0), R=(0.35, -0.75, -0.3, 0.6), aim=(-1, 0, -0.05),
             feet=kneel("R")), ease="inout", hold=0.6, sfx=["tomoe_gozen/pines"],
      fx=[FX("darken", intensity=0.4, dur=7.5),
          FX("burst", anchor="root", size=5.0, count=30, dur=1.8, color="second", motif="petal")]),
    K(0.4, S(lt=(-2, 0, 0), lt_p=(0, -1.25, 0), head=(-8, 0, 0), R=(0.35, -0.7, -0.3, 0.62), aim=(-1, 0, -0.05),
             feet=kneel("R")), hold=0.5,
      fx=[FX("zone", anchor="feet", radius=30, dur=2.4, color="main")]),
    # she rises, the naginata held upright before her face
    K(0.5, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.1, 0.25, -0.65, 0.62),
             aim=(0, 1, 0.02), one_hand=True, L=(-0.15, 0.1, -0.6, 0.5), feet=stand(0.6)), ease="inout", hold=0.5,
      sfx=["tomoe_gozen/taiko_roll"],
      fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="core", motif="petal")]),
    # crouch, and a leap onto the white spectral horse: the change
    K(0.25, S(lt=(-18, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), R=(0.45, -0.35, -0.4, 0.8), aim=(0, 0.25, -1),
              feet=squat(0.85)), ease="inout", hold=0.15, tremble=1.2,
      fx=[FX("charge", anchor="feet", size=3.0, dur=0.6, color="second")]),
    K(0.26, S(lt=(-6, 0, 0), lt_p=(0, 2.6, 0), ut=(-2, 0, 0), R=(0.35, -0.25, -0.75, 0.9), aim=(0, 0.1, -1),
              legs=RIDE, air=True), ease="out", mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=16, strike=0.3, dur=4.0,
             color="second", color2="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.2, color="second", motif="petal"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # the horse rears: the blade held high, the ghost army of the Kiso clan behind her
    K(0.4, S(lt=(22, 0, 0), lt_p=(0, 3.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.3, 1, 0.05, 0.95),
             aim=(0.1, 0.95, 0.3), one_hand=True, L=(-0.25, -0.05, -0.85, 0.75), legs=RIDE, air=True), ease="out",
      hold=0.8, tremble=0.8, sfx=["tomoe_gozen/conch"],
      fx=[FX("summon", anchor="feet", dist=-12, count=5, size=7, dur=3.0, color="second"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # the charge: low in the saddle, the naginata levelled
    K(0.4, S(lt=(-28, 0, 0), lt_p=(0, 2.2, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.3, -0.25, -0.75, 0.9),
             aim=(0, 0, -1), legs=RIDE, air=True), ease="inout", hold=0.3, sfx=["tomoe_gozen/hooves"],
      fx=[FX("trail", anchor="root", dur=0.8, width=4.0, afterimages=5, color="second"),
          FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="spark")]),
    # she swings down into guard
    K(0.5, S(**GUARD), ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="second"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="petal")]),
], notes="Kneels with the naginata across her lap, rises, leaps onto the white horse (the change), rears, charges.")


# =========================================================================================== v5 extras
# M1 finisher at 3+ Thousand stacks: the rising arc becomes a full-circle sweep at knee height.
CROWD_SWEEP = Extra("CrowdSweep", Clip([
    K(0.12, S(lt=(-8, 40, 0), lt_p=(0, -0.7, 0), ut=(-2, 18, 0), head=(6, 0, 0), R=(-0.55, -0.35, -0.65, 0.9),
              aim=(-0.9, -0.25, -0.35), one_hand=True, L=(0.45, 0.25, -0.55, 0.7), feet=wide(1.0)), ease="inout",
      sfx=["tomoe_gozen/taiko"]),
    # the full circle: her arm and the whole shaft out at knee height, turning on wide feet
    K(0.3, S(lt=(-14, -10, 0), lt_p=(0, -0.85, 0), ut=(-6, -6, 0), R=(0.95, -0.3, -0.2, 0.95),
             aim=(1, -0.3, -0.15), one_hand=True, L=(-0.85, 0.3, 0.25, 0.85), feet=wide(1.1)), spin=-360,
      hit=(-0.24, 0.02), hitstop=0.06, sfx=[SFX("tomoe_gozen/naginata_sweep", delay=-0.24)],
      fx=[FX("slash", anchor="feet", radius=16, arc=360, tilt=-4, spin=-1, width=1.6, dur=0.32, color="main",
             particles=True, delay=-0.26),
          FX("burst", anchor="feet", size=3.0, count=24, dur=0.7, color="second", motif="petal", delay=-0.1)]),
    # the shaft flicked up out of the circle: everyone round her pops up lightly
    K(0.1, S(lt=(10, -16, 0), lt_p=(0, -0.2, 0), ut=(8, -10, 0), head=(-8, 0, 0), R=(0.5, 0.85, -0.2, 0.95),
             aim=(0.35, 0.9, -0.2), one_hand=True, L=(-0.7, 0.1, 0.3, 0.8), feet=tiptoe(0.7)), snap=0.15,
      hitstop=0.1, hit=True,
      fx=[FX("ring", anchor="feet", radius=16, width=1.6, dur=0.5, color="second"),
          FX("burst", anchor="root", size=2.2, count=16, dur=0.6, color="accent", motif="spark")]),
    K(0.22, S(**GUARD), ease="inout", hold=0.12),
], notes="M1 finisher at 3+ Thousand stacks: a full-circle sweep at knee height, the shaft flicked up to pop "
         "everyone round her."), role="outcome", key="M1",
    strike=strike("circle", knock="up", power=4, radius=16))

# X hold: mounted for 5 s. The riding loop and the mounted M1 (a wide sweep from the saddle).
_RIDE_A = S(lt=(-14, 0, 0), lt_p=(0, 2.0, 0), ut=(-2, 0, 0), head=(8, 0, 0), R=(0.55, 0.25, 0.15, 0.62),
            aim=(0.35, 0.6, 0.65), one_hand=True, L=(-0.1, -0.25, -0.8, 0.62), legs=RIDE, air=True)
_RIDE_B = tweak(_RIDE_A, lt=(-6, 0, 0), lt_p=(0, 2.3, 0), head=(4, 0, 0), R=(0.55, 0.3, 0.12, 0.62))
MOUNTED_RIDE = Extra("MountedRide", Clip([
    K(0, _RIDE_A, sfx=["tomoe_gozen/hooves"]),
    K(0.2, _RIDE_B, ease="inout"),
    K(0.2, _RIDE_A, ease="inout"),
], loop=True, notes="X hold: riding the warhorse for 5 s, the naginata shouldered, reins in the left hand (loop)."),
    role="form", key="X")
MOUNTED_SWEEP = Extra("MountedSweep", Clip([
    K(0, _RIDE_A),
    # the naginata wound out wide to the right, low over the horse's flank
    K(0.14, S(lt=(-6, -34, 0), lt_p=(0, 2.1, 0), ut=(0, -20, 0), head=(6, 10, 0), R=(0.9, 0.15, 0.4, 0.95),
              aim=(0.85, -0.2, 0.45), one_hand=True, L=(-0.1, -0.25, -0.8, 0.62), legs=RIDE, air=True),
      ease="inout"),
    # swept across in front of the horse's head, 14 studs wide
    K(0.1, S(lt=(-18, 30, 0), lt_p=(0, 2.0, 0), ut=(-6, 22, 0), head=(6, -10, 0), R=(-0.55, 0.0, -0.8, 0.95),
             aim=(-0.95, 0.12, -0.2), one_hand=True, L=(-0.1, -0.25, -0.8, 0.62), legs=RIDE, air=True),
      snap=0.18, hitstop=0.08, hit=True, sfx=["tomoe_gozen/naginata_sweep"],
      fx=[FX("slash", anchor="root", radius=14, arc=220, tilt=-10, spin=1, width=1.6, dur=0.26, color="main",
             particles=True),
          FX("burst", anchor="front", dist=8, size=1.6, count=12, dur=0.5, color="second", motif="petal")]),
    K(0.26, _RIDE_A, ease="inout", hold=0.06),
], end_rest=False, notes="X hold, mounted M1: a wide 14-stud naginata sweep from the saddle, right to left."),
    role="form", key="X", strike=strike("cone", knock="back", power=4, reach=14, angle=120))

# Passive Demon or God: at 4+ stacks a knockdown on her becomes a 0.3 s stagger - she plants the butt and stays up.
UNBROKEN = Extra("Unbroken", Clip([
    K(0.07, S(lt=(16, -12, 0), lt_p=(0, -0.3, 0), ut=(10, -8, 0), head=(-12, 0, 0), R=(0.55, -0.35, 0.25, 0.72),
              aim=(0.1, 1, 0.2), one_hand=True, L=(-0.75, 0.35, 0.25, 0.8), feet=lunge("L", 0.9)), snap=0.15),
    # the butt slams into the ground behind her: braced on the shaft, she does not go down
    K(0.14, S(lt=(-8, 6, 0), lt_p=(0, -0.65, 0), ut=(-4, 4, 0), head=(6, 0, 0), R=(0.5, -0.45, 0.1, 0.68),
              aim=(0.06, 1, 0.12), one_hand=True, L=(-0.45, -0.35, -0.35, 0.62), feet=wide(1.05, 0.1)),
      mark="SuperArmorStart", hold=0.12, tremble=1.2, sfx=["tomoe_gozen/unbroken"],
      fx=[FX("ring", anchor="feet", radius=6, width=1.0, dur=0.4, color="main"),
          FX("burst", anchor="feet", size=1.8, count=12, dur=0.6, color="accent", motif="dust")]),
    K(0.24, S(**GUARD), ease="inout", mark="SuperArmorEnd", hold=0.06),
], notes="Passive Demon or God (4+ stacks): knocked, she plants the naginata's butt and stays on her feet: a 0.3 s "
         "stagger instead of a knockdown."), role="passive")

# Signature: the name-call when a single foe within 40 studs becomes Challenged (upper body, over walking).
NANORI = Extra("Nanori", Clip([
    K(0.14, S(lt=(4, 0, 0), ut=(8, 10, 0), head=(6, 0, 0), R=(0.25, 0.15, -0.95, 0.95), aim=(0.05, 0.12, -1),
              one_hand=True, L=(-0.15, 0.05, -0.45, 0.42), feet=stand(0.62)), snap=0.12,
      sfx=["tomoe_gozen/challenge"],
      fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=0.7, color="core", motif="petal"),
          FX("ring", anchor="feet", radius=5, width=0.8, dur=0.5, color="main")]),
    K(0.3, S(lt=(6, 0, 0), ut=(10, 12, 0), head=(8, 0, 0), R=(0.25, 0.18, -0.95, 0.95), aim=(0.05, 0.15, -1),
             one_hand=True, L=(-0.15, 0.05, -0.45, 0.42), feet=stand(0.62)), ease="inout", hold=0.3, tremble=0.6),
    K(0.25, S(lt=(0, 0, 0), ut=(2, 4, 0), R=(0.4, -0.45, -0.1, 0.72), aim=(-0.1, 0.3, -1),
              L=(-0.3, -0.7, 0.05, 0.85), feet=stand(0.62)), ease="inout"),
], mask="upper", notes="Nanori (upper body): the naginata levelled at the one foe while she calls her name (a text "
                       "cue), the left fist at her chest: the Challenge begins."), role="overlay")

KIT = Kit("Tomoe Gozen", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[CROWD_SWEEP, MOUNTED_RIDE, MOUNTED_SWEEP, UNBROKEN, NANORI],
          notes="v5: Crowd/Duel variants of X, C and V; recasts Hurl (C) and Leaping Wheel (V); extras for the "
                "3+ stack M1 finisher, the mounted hold, the Demon or God stagger and the Nanori challenge.")
