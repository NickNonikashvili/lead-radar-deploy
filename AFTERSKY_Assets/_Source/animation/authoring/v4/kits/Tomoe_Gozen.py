"""Tomoe Gozen (Historical, a naginata held two-handed; one-handed when the left hand is busy): Worth a Thousand.

  M1   four: a wide flat slash from right to left, a spinning ankle-high return sweep, a reversed pole-butt jab
       driven straight ahead, and a hopping rising arc that pops the target up.
  Z    Kabura-ya: the naginata held upright in her right fist like a bow stave, she draws the phantom string to her
       cheek (left-handed archer, side-on), looses the whistling arrow, holds the archer's follow-through with both
       arms spread, then twirls the naginata down into a low guard.
  X    Down the Steepest Slope: calls her warhorse out of a petal swirl, vaults into the saddle, gallops bobbing with
       the blade levelled, rears back and lets loose a wide rearing sweep that launches, then leaps down into guard.
  C    Against the Saddle: crouched with her hand open, lunges 15 studs and seizes the foe, hoists them up against
       her saddle, crushes them there while the horse rears, twists and hurls them away, landing in guard.
  V    Ikki Tosen: plants the naginata upright and roars her name with her arm flung wide (a ring of war banners),
       a ground storm of two spins and a leaping spin, a white-line dash-cut and three returning cuts.
  F    The Charge at Awazu: ties back her hair (the ghost riders of Onda's band wheel in), mounts as the horse rears,
       rides three passes through the ring (cut right, cut left, levelled lance), leaps off to seize the strongest
       foe and slams them down on one knee in a pillar of blossoms, then rises with the naginata planted.
  Awaken  The Pine Grove at Awazu: kneels with the naginata across her lap as petals fall, rises holding it upright
       before her face, leaps onto the white spectral horse (the change), rears with the blade held high, and
       charges, then swings down into guard.
"""
from powers_v4_lib import *  # noqa: F401,F403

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
                  aim=(0.85, -0.45, -0.3), feet=kneel("R")), snap=0.15, hitstop=0.07, hit=True,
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
_BOW = dict(R=(0.0, 0.12, -1, 1), aim=(0.02, 1, 0.05), one_hand=True)      # the naginata upright as a bow stave
Z = Move(
    tap=Clip([
        # side-on, the naginata raised upright before her; the left hand finds the string
        K(0.3, S(lt=(4, 62, 0), lt_p=(0, -0.35, 0), ut=(4, 12, 0), R=(0.05, 0.5, -0.85, 0.9), aim=(0, 1, 0.05),
                 one_hand=True, L=(0.15, 0.5, -0.9, 0.78), feet=lunge("R", 1.0)), ease="inout",
          fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.5, color="main")]),
        # full draw to the cheek: the bulb-headed arrow screams
        K(0.28, S(lt=(2, 72, 0), lt_p=(0, -0.45, 0), ut=(2, 14, 0), L=(0.05, 0.3, -0.9, 0.38), feet=lunge("R", 1.1),
                  **_BOW), label="gather", hold=0.35, tremble=1.4,
          fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.6, color="main"),
              FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.6, color="second", motif="petal")]),
        # loosed: the string hand flies back
        K(0.07, S(lt=(-4, 74, 0), lt_p=(0, -0.5, 0), ut=(-2, 14, 0), L=(-0.1, 0.25, 0.95, 0.92),
                  feet=lunge("R", 1.15), **_BOW), snap=0.2, hit=(0.0, 0.45), mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=60, speed=200, trail=True, impact=True, color="main"),
              FX("burst", anchor="hand_r", size=1.8, count=16, dur=0.5, color="second", motif="petal"),
              FX("flash", intensity=0.2, dur=0.1, color="core"),
              FX("shake", intensity=0.25, dur=0.15)]),
        # the archer's follow-through: both arms spread, held; the arrow splits into silver petals far ahead
        K(0.3, S(lt=(6, 70, 0), lt_p=(0, -0.3, 0), ut=(6, 12, 0), head=(4, 0, 0), L=(-0.2, 0.2, 0.95, 0.95),
                 feet=lunge("R", 1.05), **_BOW), ease="out", hold=0.45,
          fx=[FX("burst", anchor="front", dist=60, size=3.4, count=26, dur=1.0, color="second", motif="petal",
                 delay=0.05),
              FX("ring", anchor="front", dist=60, radius=8, width=1.4, dur=0.6, color="main", delay=0.05),
              FX("cone", anchor="front", dist=60, length=24, angle=50, dur=0.5, color="second", delay=0.1)]),
        # a twirl to the right, the naginata whirled flat
        K(0.32, S(lt=(0, 0, 0), lt_p=(0, -0.4, 0), R=(0.6, 0.2, -0.5, 0.9), aim=(1, 0.1, -0.3), feet=stand(0.7)),
          spin=-360,
          fx=[FX("slash", anchor="root", radius=8, arc=340, tilt=4, spin=-1, width=0.9, dur=0.3, color="second",
                 delay=-0.25)]),
        # down into a low guard
        K(0.3, S(lt=(-14, 26, 0), lt_p=(0, -0.8, 0), ut=(-4, 8, 0), R=(0.4, -0.5, -0.15, 0.75),
                 aim=(-0.1, -0.05, -1), feet=lunge("R", 1.15)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="feet", size=2.0, count=12, dur=1.4, color="second", motif="petal")]),
    ], notes="The naginata upright as a bow stave: draws, looses the whistling arrow, holds, twirls into a guard."),
    strike=strike("line", knock="back", power=10, reach=100, width=7),
    hold_fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=1.0, count=6, dur=0.4, loop=True, color="second", motif="petal")],
)

# =========================================================================================== X: the warhorse
_GALLOP = dict(R=(0.3, -0.25, -0.75, 0.9), aim=(0.0, 0.0, -1), legs=RIDE, air=True)
X = Move(
    tap=Clip([
        # a hand raised: the lacquer-black horse bursts from a petal swirl behind her
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.35, 0.9, -0.1, 0.92),
                  aim=(0.0, 1, -0.2), one_hand=True, L=(-0.35, 0.5, -0.6, 0.75), feet=stand(0.65)), ease="inout",
          hold=0.15,
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=-4, size=14, strike=0.6, dur=3.2,
                 color="dark", color2="main"),
              FX("burst", anchor="feet", dist=-6, size=3.0, count=26, dur=1.0, color="second", motif="petal")]),
        # crouched for the vault
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), R=(0.45, -0.35, -0.4, 0.8), aim=(0, 0.25, -1),
                 feet=squat(0.85)), label="gather", hold=0.3, tremble=1.4,
          fx=[FX("charge", anchor="feet", size=2.4, dur=0.5, color="main")]),
        # into the saddle
        K(0.18, S(lt=(-10, 0, 0), lt_p=(0, 2.2, 0), ut=(-2, 0, 0), **_GALLOP), ease="out", mark="VFX_Dash",
          label="release",
          fx=[FX("trail", anchor="root", dur=0.9, width=4.0, afterimages=4, color="main"),
              FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="spark")]),
        # the gallop: bobbing in the saddle, the blade levelled, hooves striking sparks
        K(0.15, S(lt=(-26, 0, 0), lt_p=(0, 1.9, 0), ut=(-6, 0, 0), head=(14, 0, 0), **_GALLOP), ease="inout",
          hit=(0.0, 0.45),
          fx=[FX("burst", anchor="feet", size=1.8, count=14, dur=0.4, color="accent", motif="spark")]),
        K(0.15, S(lt=(-16, 0, 0), lt_p=(0, 2.35, 0), ut=(-4, 0, 0), head=(10, 0, 0), **_GALLOP), ease="inout"),
        K(0.15, S(lt=(-28, 0, 0), lt_p=(0, 1.9, 0), ut=(-6, 0, 0), head=(14, 0, 0), **_GALLOP), ease="inout",
          fx=[FX("burst", anchor="feet", size=1.8, count=14, dur=0.4, color="accent", motif="spark")]),
        # the horse rears: she winds the naginata high over her right shoulder
        K(0.2, S(lt=(16, -24, 0), lt_p=(0, 2.9, 0), ut=(10, -14, 0), head=(-6, 0, 0), R=(0.6, 0.7, 0.3, 0.95),
                 aim=(0.75, 0.45, 0.45), legs=RIDE, air=True), ease="out", hold=0.12, tremble=1.2),
        # the rearing sweep: a wide arc that launches
        K(0.1, S(lt=(-16, 36, 0), lt_p=(0, 2.2, 0), ut=(-6, 20, 0), head=(8, 0, 0), R=(-0.25, -0.05, -0.95, 1),
                 aim=(-0.9, -0.1, -0.4), legs=RIDE, air=True), snap=0.2, hitstop=0.12, hit=True, mark="VFX_Sweep",
          fx=[FX("slash", anchor="root", radius=16, arc=300, tilt=8, spin=1, width=1.8, dur=0.32, color="main",
                 particles=True),
              FX("ring", anchor="feet", radius=14, width=1.6, dur=0.5, color="second"),
              FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="second", motif="petal"),
              FX("shake", intensity=0.45, dur=0.25)]),
        # leaping down from the saddle into guard
        K(0.26, S(lt=(-16, 26, 0), lt_p=(0, -0.85, 0), ut=(-4, 8, 0), R=(0.4, -0.45, -0.1, 0.75),
                  aim=(-0.1, 0.3, -1), feet=lunge("L", 1.2)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=8, width=1.2, dur=0.5, color="second"),
              FX("burst", anchor="feet", size=2.4, count=16, dur=1.0, color="accent", motif="dust")]),
        K(0.26, S(**GUARD), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=2.0, count=12, dur=1.6, color="second", motif="petal")]),
    ], notes="Calls the warhorse, vaults on, gallops bobbing, rears, a wide rearing sweep, leaps down into guard."),
    strike=strike("line", knock="up", power=8, reach=45, width=8),
    motion=dash("VFX_Dash", "VFX_Sweep", 45),
    hold_fx=[FX("burst", anchor="feet", size=2.0, count=8, dur=0.4, loop=True, color="second", motif="petal"),
             FX("charge", anchor="feet", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: against the saddle
C = Move(
    tap=Clip([
        # crouched, the naginata trailed back in her right hand, the left hand open
        K(0.3, S(lt=(-18, 16, 0), lt_p=(0, -0.95, 0), ut=(-6, 10, 0), head=(12, 0, 0), R=(0.5, -0.45, 0.3, 0.85),
                 aim=(0.25, -0.35, 0.9), one_hand=True, L=(-0.15, -0.05, -0.9, 0.8), feet=lunge("L", 1.25)),
          ease="inout", label="gather", hold=0.3, tremble=1.5,
          fx=[FX("charge", anchor="hand_l", size=2.2, dur=0.6, color="main")]),
        # the 15-stud lunge: she seizes them
        K(0.1, S(lt=(-26, 20, 0), lt_p=(0, -0.9, 0), ut=(-8, 12, 0), head=(14, 0, 0), R=(0.5, -0.45, 0.3, 0.85),
                 aim=(0.25, -0.35, 0.9), one_hand=True, L=(0.0, 0.0, -1, 1), feet=lunge("L", 1.75)), snap=0.2,
          hitstop=0.1, hit=True, mark="GrabStart", label="release",
          fx=[FX("tether", anchor="hand_l", dist=15, width=1.2, dur=0.4, hand=True, color="main"),
              FX("trail", anchor="root", dur=0.3, width=3.0, afterimages=3, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="petal")]),
        # hoisted up against her saddle: the ghostly horse rises under her
        K(0.28, S(lt=(8, -10, 0), lt_p=(0, 2.0, 0), ut=(6, -6, 0), R=(0.55, 0.5, 0.2, 0.9), aim=(0.2, 1, 0.2),
                  one_hand=True, L=(-0.3, -0.45, -0.35, 0.55), legs=RIDE, air=True), ease="out",
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=12, strike=0.2, dur=2.2,
                 color="dark", color2="main"),
              FX("burst", anchor="feet", size=2.6, count=20, dur=0.7, color="second", motif="petal")]),
        # crushed there as the horse rears
        K(0.2, S(lt=(18, -10, 0), lt_p=(0, 2.4, 0), ut=(10, -6, 0), head=(-6, 0, 0), R=(0.55, 0.6, 0.25, 0.95),
                 aim=(0.2, 1, 0.25), one_hand=True, L=(-0.2, -0.4, -0.2, 0.45), legs=RIDE, air=True),
          hold=0.45, tremble=1.6, hitstop=0.1, hit=True,
          fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=6, width=1.0, dur=0.5, air=True, color="second")]),
        # a twist to the left and the hurl
        K(0.1, S(lt=(-20, 50, 0), lt_p=(0, 1.8, 0), ut=(-6, 20, 0), head=(6, 0, 0), R=(0.6, 0.3, 0.4, 0.9),
                 aim=(0.4, 0.6, 0.7), one_hand=True, L=(-0.85, 0.25, -0.5, 1), legs=RIDE, air=True), snap=0.2,
          hitstop=0.12, mark="Throw",
          fx=[FX("slash", anchor="root", radius=9, arc=180, tilt=20, spin=1, width=1.2, dur=0.26, color="main"),
              FX("burst", anchor="hand_l", size=2.0, count=16, dur=0.5, color="second", motif="petal")]),
        # down from the saddle as they hit the ground 20 studs off in a burst of petals and dust
        K(0.24, S(lt=(-12, 30, 0), lt_p=(0, -0.75, 0), ut=(-4, 12, 0), head=(8, 0, 0), R=(0.4, -0.45, -0.1, 0.75),
                  aim=(-0.25, 0.25, -1), L=(-0.4, -0.5, 0.1, 0.7), feet=lunge("L", 1.2)), ease="in", hitstop=0.12,
          hit=True, mark=["Land", "GrabEnd"],
          fx=[FX("burst", anchor="front", dist=20, size=5.0, count=40, dur=1.2, color="second", motif="petal"),
              FX("burst", anchor="front", dist=20, size=4.0, count=20, dur=1.2, color="accent", motif="dust",
                 delay=0.05),
              FX("ring", anchor="front", dist=20, radius=10, width=1.8, dur=0.6, color="main"),
              FX("debris", anchor="front", dist=20, count=14, size=1.6, dur=1.2),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.3, S(**GUARD), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=18, dur=1.8, color="second", motif="petal")]),
    ], notes="Lunges and seizes, hoists the foe against her saddle, crushes them as the horse rears, hurls them."),
    strike=strike("circle", knock="down", power=8, radius=10, centre=20),
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.4, count=6, dur=0.4, loop=True, color="second", motif="petal")],
)

# =========================================================================================== V: Ikki Tosen


def _return_cut(lt, R, aim, tilt, spin, last=False):
    return K(0.1, S(lt=lt, lt_p=(0, -0.8, 0), ut=(-6, lt[1] * 0.5, 0), R=R, aim=aim, feet=wide(1.1, 0.2)),
             snap=0.2, hitstop=0.16 if last else 0.06, hit=True,
             fx=[FX("slash", anchor="front", dist=12, radius=10, arc=180, tilt=tilt, spin=spin, width=0.9, dur=0.22,
                    color="second", particles=True),
                 FX("burst", anchor="front", dist=12, size=2.4 if last else 1.6, count=22 if last else 12, dur=0.5,
                    color="main", motif="spark")]
             + ([FX("shake", intensity=0.5, dur=0.3)] if last else []))


V = Move(
    tap=Clip([
        # the naginata planted upright, her free arm flung wide: she roars her name; the war banners flare
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(16, 0, 0), L=(-0.9, 0.35, -0.15, 1),
                 feet=wide(0.9), **PLANTED), ease="out",
          fx=[FX("spikes", anchor="feet", pattern="ring", length=25, count=10, height=12, dur=1.2, color="main"),
              FX("ring", anchor="feet", radius=25, width=2.0, dur=0.8, color="main"),
              FX("shake", intensity=0.35, dur=0.3)]),
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(14, 0, 0), head=(18, 0, 0), L=(-0.9, 0.45, -0.1, 1),
                 feet=wide(0.92), **PLANTED), label="gather", hold=0.35, tremble=1.6,
          fx=[FX("burst", anchor="head", size=2.0, count=14, dur=0.8, color="accent", motif="spark")]),
        # the storm: two flat whirling turns low on the ground...
        K(0.34, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), R=(0.75, 0.05, -0.45, 1), aim=(1, 0.0, -0.25),
                  feet=wide(1.05)), spin=720, hitstop=0.06, hit=(-0.28, 0.05), label="release",
          fx=[FX("slash", anchor="root", radius=25, arc=360, tilt=0, spin=1, width=2.0, dur=0.3, color="second",
                 particles=True, delay=-0.3),
              FX("slash", anchor="root", radius=25, arc=360, tilt=8, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True, delay=-0.14),
              FX("cyclone", anchor="root", radius=12, height=14, dur=0.9, color="second", delay=-0.3)]),
        # ...and a leaping turn, the blade tilted high
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, 1.5, 0), ut=(4, 0, 0), R=(0.8, 0.45, -0.3, 1), aim=(0.9, 0.4, -0.2),
                 feet=air(0.5, 0.5), air=True), spin=360, hitstop=0.06, hit=(-0.2, 0.05),
          fx=[FX("slash", anchor="root", radius=25, arc=360, tilt=22, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True, delay=-0.22),
              FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="second", motif="petal")]),
        # landing crouched, the blade drawn low behind
        K(0.14, S(lt=(-16, -30, 0), lt_p=(0, -0.9, 0), ut=(-6, -12, 0), R=(0.55, -0.35, 0.35, 0.82),
                  aim=(0.5, -0.25, 0.8), feet=lunge("L", 1.2)), ease="in", hold=0.12, tremble=1.2),
        # the white-line dash-cut, 30 studs straight through
        K(0.1, S(lt=(-24, 30, 0), lt_p=(0, -0.85, 0), ut=(-8, 16, 0), head=(10, 0, 0), R=(-0.3, -0.1, -0.9, 1),
                 aim=(-0.85, 0.05, -0.5), feet=lunge("L", 1.65)), snap=0.2, hitstop=0.12, hit=True,
          mark="VFX_DashCut",
          fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=6, color="second"),
              FX("slash", anchor="root", radius=30, arc=200, tilt=0, spin=1, width=0.7, dur=0.3, color="second"),
              FX("burst", anchor="root", size=2.4, count=20, dur=0.6, color="second", motif="petal")]),
        K(0.14, S(lt=(-18, 26, 0), lt_p=(0, -0.85, 0), ut=(-6, 12, 0), R=(-0.25, -0.1, -0.9, 0.95),
                  aim=(-0.8, 0.0, -0.55), feet=lunge("L", 1.55)), hold=0.12),
        # three returning cuts flash across the foe
        _return_cut((-12, -24, 0), (0.7, 0.35, -0.5, 1), (0.8, 0.45, -0.3), 45, -1),
        _return_cut((-14, 24, 0), (-0.25, 0.4, -0.85, 1), (-0.8, 0.45, -0.35), -45, 1),
        _return_cut((-20, 0, 0), (0.25, -0.2, -0.95, 1), (0.1, -0.35, -1), 85, 1, last=True),
        # upright again, the naginata planted
        K(0.34, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(8, 0, 0), L=HIP_L, feet=wide(0.85),
                  **PLANTED), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.8, color="second", motif="petal")]),
    ], notes="Plants and roars her name, a 25-stud storm of two spins and a leaping spin, a dash-cut, three return cuts."),
    strike=strike("circle", knock="down", power=8, radius=25, centre=0),
    hold_fx=[FX("ring", anchor="feet", radius=25, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="head", size=1.4, count=6, dur=0.4, loop=True, color="accent", motif="spark")],
)

# =========================================================================================== F: the charge at Awazu


def _pass(lt, R, aim, spin, lp, fx_tilt):
    return K(0.4, S(lt=lt, lt_p=(0, lp, 0), ut=(lt[0] * 0.3, lt[1] * 0.4, 0), head=(10, 0, 0), R=R, aim=aim,
                    legs=RIDE, air=True), ease="inout", spin=spin, hitstop=0.08, hit=(-0.15, 0.05),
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
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("field", anchor="feet", radius=50, dur=6.0, color="main"),
              FX("hero", shape="army", species="ghosts", anchor="feet", dist=0, size=50, strike=4.6, dur=5.5,
                 color="second", color2="main")]),
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.25, 0.8, 0.4, 0.5),
                 aim=(0.05, 1, 0.15), one_hand=True, L=(-0.25, 0.8, 0.4, 0.5), feet=stand(0.6)), hold=0.45,
          tremble=1.0,
          fx=[FX("ring", anchor="feet", radius=50, width=2.0, dur=1.0, color="main"),
              FX("burst", anchor="feet", size=4.0, count=30, dur=1.4, color="second", motif="petal")]),
        # onto the rearing horse, the blade high
        K(0.32, S(lt=(20, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.35, 0.95, -0.05, 0.98),
                  aim=(0.1, 0.9, -0.4), one_hand=True, L=(-0.25, -0.1, -0.85, 0.75), legs=RIDE, air=True),
          ease="out", hold=0.3, tremble=1.2,
          fx=[FX("summon", anchor="feet", count=1, size=9, dur=4.0, color="dark"),
              FX("flash", intensity=0.3, dur=0.15, color="main"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=0.8, color="accent", motif="spark")]),
        # three passes through the ring: cut to the right, wheel round and cut left, then the levelled lance
        _pass((-14, -30, 0), (0.85, 0.1, -0.35, 1), (1, 0.05, -0.2), -120, 2.2, 6),
        _pass((-14, 30, 0), (-0.35, 0.05, -0.85, 1), (-0.95, 0.05, -0.25), 240, 2.4, -6),
        _pass((-30, 0, 0), (0.25, -0.15, -0.95, 1), (0.0, -0.05, -1), -120, 2.1, 0),
        # off the horse in a leap, reaching for the strongest foe
        K(0.26, S(lt=(-14, 0, 0), lt_p=(0, 3.6, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.55, 0.5, 0.3, 0.9),
                  aim=(0.3, 0.9, 0.3), one_hand=True, L=(0.0, 0.05, -1, 1), feet=air(0.5, 0.9), air=True),
          ease="out", hold=0.2, hit=True, mark="GrabStart",
          fx=[FX("tether", anchor="hand_l", dist=12, width=1.2, dur=0.5, hand=True, color="main"),
              FX("rays", anchor="feet", radius=40, count=8, height=160, dur=1.8, color="main")]),
        # slammed down on one knee: a pillar of blossoms and the riders wheel in
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -1.25, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.55, 0.45, 0.35, 0.9),
                 aim=(0.3, 0.9, 0.3), one_hand=True, L=(-0.05, -0.8, -0.6, 1), feet=kneel("R")), ease="in",
          hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate", "GrabEnd"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("pillar", anchor="front", dist=3, radius=10, height=150, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=3, size=9.0, count=55, dur=1.6, color="second", motif="petal"),
              FX("ring", anchor="feet", radius=50, width=5.0, count=4, dur=1.1, color="main"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="main"),
              FX("debris", anchor="feet", count=24, size=2.2, dur=1.6),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -1.2, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.55, 0.45, 0.35, 0.9),
                 aim=(0.3, 0.9, 0.3), one_hand=True, L=(-0.05, -0.75, -0.6, 0.95), feet=kneel("R")), hold=0.6,
          tremble=1.0),
        # she rises with the naginata planted, petals falling round her
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(8, 0, 0), L=HIP_L, feet=wide(0.8),
                 **PLANTED), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="feet", size=7.0, count=45, dur=2.2, color="second", motif="petal"),
              FX("zone", anchor="feet", radius=50, dur=2.4, color="main")]),
    ], notes="Ties back her hair, mounts the rearing horse, three passes, leaps to seize the strongest, slams them down."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=50, centre=0),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # kneeling, the naginata across her lap, head bowed; the first petals fall
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.3, 0), head=(-18, 0, 0), R=(0.35, -0.75, -0.3, 0.6), aim=(-1, 0, -0.05),
             feet=kneel("R")), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.4, dur=7.5),
          FX("burst", anchor="root", size=5.0, count=30, dur=1.8, color="second", motif="petal")]),
    K(0.4, S(lt=(-2, 0, 0), lt_p=(0, -1.25, 0), head=(-8, 0, 0), R=(0.35, -0.7, -0.3, 0.62), aim=(-1, 0, -0.05),
             feet=kneel("R")), hold=0.5,
      fx=[FX("zone", anchor="feet", radius=30, dur=2.4, color="main")]),
    # she rises, the naginata held upright before her face
    K(0.5, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.1, 0.25, -0.65, 0.62),
             aim=(0, 1, 0.02), one_hand=True, L=(-0.15, 0.1, -0.6, 0.5), feet=stand(0.6)), ease="inout", hold=0.5,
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
    K(0.4, S(lt=(22, 0, 0), lt_p=(0, 3.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.3, 1, 0.05, 1),
             aim=(0.1, 0.95, 0.3), one_hand=True, L=(-0.25, -0.05, -0.85, 0.75), legs=RIDE, air=True), ease="out",
      hold=0.8, tremble=0.8,
      fx=[FX("summon", anchor="feet", dist=-12, count=5, size=7, dur=3.0, color="second"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # the charge: low in the saddle, the naginata levelled
    K(0.4, S(lt=(-28, 0, 0), lt_p=(0, 2.2, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.3, -0.25, -0.75, 0.9),
             aim=(0, 0, -1), legs=RIDE, air=True), ease="inout", hold=0.3,
      fx=[FX("trail", anchor="root", dur=0.8, width=4.0, afterimages=5, color="second"),
          FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="spark")]),
    # she swings down into guard
    K(0.5, S(**GUARD), ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="second"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="petal")]),
], notes="Kneels with the naginata across her lap, rises, leaps onto the white horse (the change), rears, charges.")

KIT = Kit("Tomoe Gozen", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
