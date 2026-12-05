"""The One-Eyed Wanderer (God Tier, the spear that never misses, also his walking staff): the grey king who pays for
every power.

An old traveller's economy until the bargain is struck, then the whole sky answers: the spear thrown and caught, the
grey steed ridden, the Tree hung from, the shieldmaidens called by horn, the charms chanted.
  M1   five-hit spear-and-staff string: a short high staff jab, a low jab at the knee, a spinning low sweep, a long
       one-handed spear thrust, and a reversed rune-lit butt-strike that knocks them 8 studs.
  Z    Thrown Over the Host: he cocks the spear like a javelin, two crossover steps, hurls it, follows through on one
       leg, reaches back and catches it as it flies home, twirls it and leans on it like a staff.
  X    Eight Hooves Over the Gate: a whistle with the spear upright, he vaults onto the grey steed, gallops four
       strides with the spear couched like a lance, and dismounts with a spinning leap into a low guard.
  C    Nine Nights on the Windy Tree: he kneels and drives the spear into the earth, the branch tears up and he rises
       hanging from it, arms spread, swaying three times in a wind of his own, then drops and seizes the runes in a
       fist as the branch whips down.
  V    Choosers of the Slain: a horn call at his lips, the spear circled overhead to call the riders, the spear
       pointed down at the Chosen, three driving pumps as they dive, and a salute to the sky.
  F    Song of the Eighteen Charms: the spear planted, both hands on it, he chants; carves three runes in the air,
       wheels the spear overhead, rises with it held up in offering, and hurls the Eighteenth down from the sky; he
       kneels in the blast, head bowed.
  Awaken  The Allfather on the High Seat: seated on the high seat, a hand over his missing eye; he lowers it and the
       eye burns like a star, spreads his arms for the ravens, stands and strikes the spear-butt down, and turns a slow
       full circle looking over all nine worlds.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


def stand_l(x=-0.2, z=0.0):
    """On the left foot only; the right leg is posed by `legs`."""
    return {"L": (x, z, 0), "R": (0.45, z + 0.6, 0.8, -25)}


GUARD = S(lt=(-6, 20, 0), lt_p=(0, -0.45, 0), ut=(0, 6, 0), R=(0.3, -0.3, -0.8, 0.72), aim=(0, 0.2, -1),
          feet=lunge("L", 1.0))
STAFF = S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.35, -0.25, -0.35, 0.6),
          aim=(0.05, 1, 0.05), one_hand=True, L=(-0.3, -0.85, 0.05, 0.9), feet=stand(0.6))   # leaning on his staff
# riding the eight-legged steed: thighs forward and splayed round its barrel, shins hanging
RIDE = {"RightUpperLeg": (62, 0, 26), "RightLowerLeg": (-75, 0, 0), "RightFoot": (-10, 0, 0),
        "LeftUpperLeg": (62, 0, -26), "LeftLowerLeg": (-75, 0, 0), "LeftFoot": (-10, 0, 0)}

# =========================================================================================== M1: spear-and-staff string
M1 = [
    # 1. a short, high staff jab off the front foot
    Clip([
        K(0.1, S(lt=(2, 25, 0), lt_p=(0, -0.35, 0), ut=(4, 8, 0), R=(0.35, -0.2, -0.4, 0.62), aim=(0, 0.3, -1),
                 feet=lunge("L", 0.9))),
        K(0.07, S(lt=(-10, 18, 0), lt_p=(0, -0.45, 0), ut=(-4, 4, 0), R=(0.25, 0.15, -0.95, 0.95), aim=(0, 0.25, -1),
                  feet=lunge("L", 1.25)), snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="tip", size=1.0, count=10, dur=0.3, color="main", motif="dust"),
              FX("ring", anchor="tip", radius=4, dur=0.3, width=0.6, air=True, color="second")]),
        K(0.14, S(lt=(-4, 22, 0), lt_p=(0, -0.4, 0), ut=(0, 6, 0), R=(0.3, -0.05, -0.7, 0.75), aim=(0, 0.25, -1),
                  feet=lunge("L", 1.2)), hold=0.1),
    ], notes="A short high staff jab."),
    # 2. down low, a jab at the knee from a crouch
    Clip([
        K(0.1, S(lt=(-10, -20, 0), lt_p=(0, -0.55, 0), ut=(-4, -10, 0), R=(0.4, -0.25, -0.3, 0.6),
                 aim=(0, -0.3, -1), feet=lunge("R", 1.0))),
        K(0.07, S(lt=(-26, -25, 0), lt_p=(0, -0.85, 0), ut=(-10, -10, 0), head=(10, 0, 0), R=(0.2, -0.45, -0.85, 0.95),
                  aim=(0, -0.5, -0.85), feet=lunge("R", 1.45)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="tip", size=1.0, count=10, dur=0.3, color="main", motif="dust"),
              FX("slash", anchor="root", radius=8, arc=60, tilt=-20, spin=1, width=0.8, dur=0.18, color="second")]),
        K(0.15, S(lt=(-20, -22, 0), lt_p=(0, -0.8, 0), ut=(-8, -8, 0), R=(0.25, -0.4, -0.7, 0.85),
                  aim=(0, -0.45, -0.9), feet=lunge("R", 1.4)), hold=0.1),
    ], notes="A low jab at the knee from a crouch."),
    # 3. a full turn to the right, the spear swept round flat at shin height
    Clip([
        K(0.11, S(lt=(-14, 30, 0), lt_p=(0, -0.6, 0), ut=(-4, 20, 0), R=(-0.4, -0.3, -0.7, 0.8), aim=(-0.8, -0.3, -0.5),
                  feet=wide(0.9)),
          fx=[FX("slash", anchor="root", radius=11, arc=350, tilt=-6, spin=-1, width=1.4, dur=0.3, color="main",
                 particles=True, delay=0.05)]),
        K(0.26, S(lt=(-18, -10, 0), lt_p=(0, -0.65, 0), ut=(-6, -10, 0), R=(0.8, -0.35, -0.4, 0.95), aim=(1, -0.35, -0.2),
                  feet=wide(0.95)), spin=-360, hit=(-0.18, 0.04), mark="ComboWindow@+0.1"),
        K(0.1, S(lt=(-16, -26, 0), lt_p=(0, -0.8, 0), ut=(-4, -12, 0), R=(0.7, -0.4, -0.2, 0.9), aim=(0.9, -0.3, 0.3),
                 feet=wide(1.05)), hitstop=0.05,
          fx=[FX("burst", anchor="feet", size=1.4, count=12, dur=0.4, color="second", motif="dust")]),
        K(0.14, S(lt=(-10, -20, 0), lt_p=(0, -0.7, 0), R=(0.6, -0.35, -0.2, 0.85), aim=(0.8, -0.25, 0.4),
                  feet=wide(1.05)), hold=0.06),
    ], notes="A full turn to the right with the spear swept flat at shin height."),
    # 4. the long thrust: one hand, the whole body behind it, the left arm flung back
    Clip([
        K(0.13, S(lt=(4, 30, 0), lt_p=(0, -0.4, 0), ut=(6, 10, 0), R=(0.45, 0.05, 0.3, 0.55), aim=(0, 0.05, -1),
                  one_hand=True, L=(-0.3, 0.1, -0.85, 0.85), feet=lunge("L", 0.8)), hold=0.05, tremble=1.0),
        K(0.08, S(lt=(-30, 10, 0), lt_p=(0, -0.75, 0), ut=(-10, -10, 0), head=(14, 0, 0), R=(0.05, 0.0, -1, 0.97),
                  aim=(0, 0, -1), one_hand=True, L=(-0.6, 0.25, 0.6, 0.9), feet=lunge("L", 1.8)),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("beam", anchor="tip", length=22, width=3.5, dur=0.3, color="second"),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.4, color="main", motif="glyph")]),
        K(0.16, S(lt=(-24, 10, 0), lt_p=(0, -0.7, 0), ut=(-8, -6, 0), R=(0.1, -0.05, -0.95, 0.92), aim=(0, -0.05, -1),
                  one_hand=True, L=(-0.6, 0.1, 0.6, 0.85), feet=lunge("L", 1.75)), hold=0.1),
    ], notes="A long one-handed spear thrust with the body flat behind it."),
    # 5. the spear swung point-up behind him: its rune-lit butt driven up and into them (knocks 8 studs)
    Clip([
        K(0.15, S(lt=(6, 35, 0), lt_p=(0, -0.4, 0), ut=(6, 18, 0), R=(0.5, -0.15, 0.2, 0.62), aim=(0.5, 0.6, 0.6),
                  feet=lunge("L", 1.0)), hold=0.05,
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.25, color="second")]),
        K(0.09, S(lt=(-16, -30, 0), lt_p=(0, -0.7, 0), ut=(-8, -14, 0), head=(8, 0, 0), R=(0.15, 0.05, -0.95, 0.85),
                  aim=(0.2, 0.85, 0.5), feet=lunge("L", 1.55)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=4, size=2.0, count=20, dur=0.5, color="second", motif="glyph"),
              FX("ring", anchor="front", dist=4, radius=8, dur=0.45, width=1.4, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.18, S(lt=(-10, -20, 0), lt_p=(0, -0.6, 0), ut=(-4, -8, 0), R=(0.4, -0.3, -0.6, 0.75),
                  aim=(0.6, 0.2, -0.7), feet=lunge("L", 1.45)), hold=0.12),
    ], notes="The spear reversed: a rune-lit butt-strike stepping through; knocks 8 studs."),
]

# =========================================================================================== Z: Thrown Over the Host
Z = Move(
    tap=Clip([
        # the javelin cocked: turned side-on, weight back, the left hand sighting the target
        K(0.32, S(lt=(6, -35, 0), lt_p=(0, -0.4, 0), ut=(4, -10, 0), head=(0, 6, 0),
                  R=turned(-45, (0.5, 0.4, 0.6, 0.85)), aim=(0, 0.3, -1), one_hand=True,
                  L=(-0.15, 0.25, -1, 0.95), feet=wide(1.0, 0.45)), ease="inout", label="gather", hold=0.35,
          tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.2, dur=0.6, color="second"),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.6, color="main", motif="glyph")]),
        # two crossover steps of the run-up
        K(0.16, S(lt=(4, -45, 0), lt_p=(0, -0.2, 0), ut=(2, -10, 0), head=(0, 10, 0),
                  R=turned(-55, (0.5, 0.42, 0.6, 0.87)), aim=(0, 0.3, -1), one_hand=True,
                  L=(-0.1, 0.2, -1, 0.9), feet=lunge("R", 0.8)), ease="inout", label="release"),
        K(0.14, S(lt=(10, -40, 0), lt_p=(0, -0.45, 0), ut=(8, -12, 0), head=(-4, 12, 0),
                  R=turned(-52, (0.45, 0.5, 0.6, 0.9)), aim=(0, 0.35, -1), one_hand=True,
                  L=(-0.1, 0.3, -1, 0.9), feet=wide(1.1, 0.5)), ease="inout"),
        # the throw: the arm comes over the top and the whole body whips round behind it; it flies 110 studs
        K(0.06, S(lt=(-6, -10, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), R=(0.4, 0.8, 0.25, 0.95), aim=(0, 0.3, -1),
                  one_hand=True, L=(-0.5, -0.1, 0.1, 0.8), feet=lunge("L", 1.3)), ease="in"),
        K(0.07, S(lt=(-26, 30, 0), lt_p=(0, -0.65, 0), ut=(-10, 15, 0), head=(14, 0, 0), R=(0.05, 0.2, -1, 0.97),
                  aim=(0, 0.05, -1), one_hand=True, L=(-0.6, -0.3, 0.45, 0.85), feet=lunge("L", 1.6)),
          hitstop=0.12, hit=(0.2, 0.45), mark=["Release", "PropDetach"],
          fx=[FX("projectile", anchor="tip", size=3.0, range=110, speed=110, trail=True, impact=True,
                 color="second"),
              FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.5, color="main", motif="glyph"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # follow-through up onto the front foot, the back leg swinging up behind
        K(0.18, S(lt=(-34, 22, 0), lt_p=(0, -0.25, 0), ut=(-10, 10, 0), head=(16, 0, 0), R=(-0.4, -0.5, -0.7, 0.9),
                  one_hand=True, L=(-0.55, 0.0, 0.6, 0.85), feet=stand_l(-0.55, -1.1),
                  legs={"RightUpperLeg": (-45, 0, 6), "RightLowerLeg": (-40, 0, 0)}), hold=0.3),
        # he straightens and reaches back over his shoulder: the spear flies home and slaps into his palm
        K(0.3, S(lt=(6, -15, 0), lt_p=(0, -0.2, 0), ut=(8, -10, 0), head=(-4, 0, 0), R=(0.45, 0.55, 0.65, 0.9),
                 aim=(0, 0.3, -1), one_hand=True, L=(-0.4, -0.5, -0.4, 0.7), feet=stand(0.75)), ease="inout",
          hold=0.15),
        K(0.08, S(lt=(-6, -10, 0), lt_p=(0, -0.4, 0), ut=(-2, -6, 0), R=(0.5, 0.35, 0.55, 0.85), aim=(0.1, 0.2, -1),
                  one_hand=True, L=(-0.4, -0.5, -0.4, 0.7), feet=stand(0.8)),
          snap=0.15, hitstop=0.1, hit=True, mark="PropAttach",
          fx=[FX("burst", anchor="hand_r", size=1.8, count=18, dur=0.5, color="second", motif="glyph"),
              FX("ring", anchor="hand_r", radius=5, dur=0.4, width=0.8, air=True, color="main")]),
        # a twirl over his head, then planted beside him as his staff
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.2, 0.95, -0.15, 0.85), aim=(1, 0.05, 0.1),
                 one_hand=True, L=(-0.4, -0.6, -0.1, 0.7), feet=stand(0.7))),
        K(0.18, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.2, 0.95, -0.15, 0.85), aim=(0.1, 0.05, -1),
                  one_hand=True, L=(-0.4, -0.6, -0.1, 0.7), feet=stand(0.7)), ease="linear"),
        K(0.24, STAFF, ease="in", hitstop=0.06, hold=0.5,
          fx=[FX("ring", anchor="feet", radius=8, dur=0.6, width=1.0, color="second"),
              FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="main", motif="dust")]),
    ], notes="Javelin cocked, two crossover steps, the throw, a one-leg follow-through, the catch, a twirl, the staff."),
    strike=strike("line", knock="back", power=10, reach=110, width=5),
    hold_fx=[FX("zone", anchor="front", dist=40, radius=25, dur=0.4, loop=True, runes=True, color="second"),
             FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Eight Hooves Over the Gate
X = Move(
    tap=Clip([
        # a whistle, two fingers at his lips, the spear upright: the grey steed bursts out of the mist
        K(0.3, S(lt=(4, 10, 0), lt_p=(0, -0.1, 0), ut=(6, 6, 0), head=(-4, 0, 0), R=(0.45, -0.3, -0.25, 0.6),
                 aim=(0, 1, 0.1), one_hand=True, L=(0.1, 0.75, -0.55, 0.45), feet=stand(0.7)), ease="inout",
          label="gather", hold=0.35, tremble=0.8,
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=14, strike=0.65, dur=3.4,
                 color="rim", color2="main"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=1.0, color="rim", motif="smoke")]),
        # he vaults up onto its back
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, 2.0, 0), ut=(-4, 0, 0), R=(0.45, 0.4, -0.3, 0.8), aim=(0, 1, -0.3),
                  one_hand=True, L=(-0.3, -0.3, -0.7, 0.7), feet=air(0.6, 1.0), air=True), label="release",
          mark="IFrameStart"),
        # four galloping strides, the spear couched like a lance, trampling the line
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, 1.4, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.35, -0.2, -0.85, 0.8),
                  aim=(0, 0.02, -1), one_hand=True, L=(-0.15, -0.25, -0.7, 0.6), legs=RIDE, air=True),
          ease="in", hit=(0.0, 0.95), mark=["VFX_Dash", "IFrameEnd"],
          fx=[FX("trail", anchor="root", dur=1.1, width=4.0, afterimages=6, color="rim"),
              FX("burst", anchor="feet", size=1.6, count=12, dur=0.4, color="main", motif="glyph")]),
        K(0.15, S(lt=(-12, 0, 0), lt_p=(0, 1.9, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.35, -0.15, -0.85, 0.8),
                  aim=(0, 0.08, -1), one_hand=True, L=(-0.15, -0.2, -0.7, 0.6), legs=RIDE, air=True), ease="out"),
        K(0.15, S(lt=(-24, 0, 0), lt_p=(0, 1.4, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.35, -0.2, -0.85, 0.8),
                  aim=(0, 0.0, -1), one_hand=True, L=(-0.15, -0.25, -0.7, 0.6), legs=RIDE, air=True), ease="in",
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.4, color="main", motif="glyph")]),
        K(0.15, S(lt=(-12, 0, 0), lt_p=(0, 1.9, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.35, -0.15, -0.85, 0.8),
                  aim=(0, 0.08, -1), one_hand=True, L=(-0.15, -0.2, -0.7, 0.6), legs=RIDE, air=True), ease="out"),
        K(0.15, S(lt=(-26, 0, 0), lt_p=(0, 1.4, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.35, -0.2, -0.85, 0.85),
                  aim=(0, -0.05, -1), one_hand=True, L=(-0.15, -0.25, -0.7, 0.6), legs=RIDE, air=True), ease="in",
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.4, color="main", motif="glyph")]),
        # the last stride rears: the lance swept up, every one in the path knocked into the air
        K(0.14, S(lt=(16, 0, 0), lt_p=(0, 2.4, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.4, 0.75, -0.45, 0.95),
                  aim=(0, 0.8, -0.6), one_hand=True, L=(-0.3, -0.1, -0.7, 0.6), legs=RIDE, air=True),
          snap=0.15, hitstop=0.14, hit=True, mark="VFX_Dismount",
          fx=[FX("burst", anchor="front", dist=6, size=2.6, count=26, dur=0.7, color="second", motif="glyph"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="rim"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he leaps off with a spinning dismount
        K(0.34, S(lt=(-4, 0, 0), lt_p=(0, 2.6, 0), ut=(0, 0, 0), R=(0.8, 0.3, -0.2, 0.9), aim=(1, 0.3, 0),
                  one_hand=True, L=(-0.8, 0.3, -0.2, 0.9), feet=air(0.6, 0.8), air=True), spin=-360,
          fx=[FX("slash", anchor="root", radius=10, arc=340, tilt=10, spin=-1, width=1.6, dur=0.35, color="rim",
                 delay=-0.3)]),
        # and lands low in a spear guard while the steed fades into mist
        K(0.2, S(lt=(-16, 20, 0), lt_p=(0, -0.85, 0), ut=(-4, 6, 0), R=(0.3, -0.35, -0.8, 0.75), aim=(0, 0.1, -1),
                 feet=lunge("L", 1.3)), ease="in", hitstop=0.08, mark="Land",
          fx=[FX("ring", anchor="feet", radius=9, dur=0.5, width=1.4, color="main"),
              FX("burst", anchor="feet", size=2.4, count=18, dur=1.4, color="rim", motif="smoke")]),
        K(0.3, GUARD, ease="inout", hold=0.4),
    ], notes="A whistle, a vault onto the grey steed, four galloping strides with a couched lance, a rearing sweep, a "
             "spinning dismount, a low guard."),
    strike=strike("line", knock="up", power=10, reach=60, width=8),
    motion=dash("VFX_Dash", "VFX_Dismount", 60),
    hold_fx=[FX("burst", anchor="feet", size=1.2, count=6, dur=0.4, loop=True, color="rim", motif="smoke"),
             FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Nine Nights on the Windy Tree
HANG = S(lt=(0, 0, 0), lt_p=(0, 1.8, 0), ut=(2, 0, 0), head=(-30, 0, 0), R=(1, 0.25, -0.05, 0.92),
         aim=(0.1, -1, 0), one_hand=True, L=(-1, 0.25, -0.05, 0.92), legs=DIVE_AIR, air=True)
C = Move(
    tap=Clip([
        # down on one knee, he drives the spear point-first into the earth: a rune circle opens
        K(0.35, S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.15, -0.3, -0.75, 0.7),
                  aim=(0, -1, -0.15), feet=kneel("R")), ease="in", hitstop=0.12, label="gather", hold=0.3,
          tremble=1.4,
          fx=[FX("zone", anchor="front", dist=20, radius=10, dur=2.4, runes=True, color="main"),
              FX("cracks", anchor="front", dist=20, radius=10, dur=1.4, color="dark")]),
        # the branch tears up out of the circle and he rises with it, hanging, arms spread on the wind
        K(0.6, HANG, ease="inout", hit=(0.0, 1.0), label="release",
          fx=[FX("hero", shape="tree", species="ash", anchor="feet", dist=20, size=40, strike=0.3, dur=3.4,
                 color="main", color2="second"),
              FX("pillar", anchor="front", dist=20, radius=10, height=60, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=20, size=3.0, count=24, dur=0.8, color="second", motif="glyph"),
              FX("shake", intensity=0.5, dur=0.4)]),
        # he sways in a wind that blows only round him, three times
        K(0.4, tweak(HANG, lt=(0, 8, 10), lt_p=(0.3, 1.9, 0), head=(-30, 0, 6)), ease="inout",
          fx=[FX("cyclone", anchor="root", radius=8, height=14, dur=1.6, color="second")]),
        K(0.4, tweak(HANG, lt=(0, -8, -10), lt_p=(-0.3, 2.0, 0), head=(-30, 0, -6)), ease="inout",
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.2, color="main", motif="drop")]),
        K(0.4, tweak(HANG, lt=(0, 4, 6), lt_p=(0.15, 2.1, 0), head=(-34, 0, 4)), ease="inout", hold=0.15,
          tremble=0.8),
        # he drops and seizes the runes: one fist slammed to the ground, the spear stabbed down; the branch whips
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(14, 0, 0), L=(-0.2, -1, -0.45, 0.95),
                  R=(0.5, -0.4, 0.0, 0.75), aim=(0.1, -1, -0.2), one_hand=True, feet=squat(1.15)),
          ease="in", hitstop=0.18, hit=True, mark=["Land", "Impact"],
          fx=[FX("ring", anchor="feet", radius=20, dur=0.7, width=3.0, count=2, color="main"),
              FX("burst", anchor="hand_l", size=3.0, count=30, dur=0.8, color="second", motif="glyph"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # he rises with the fist held up before his face: the runes are his
        K(0.45, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), L=(-0.1, 0.6, -0.65, 0.55),
                  R=(0.35, -0.25, -0.35, 0.6), aim=(0.05, 1, 0.05), one_hand=True, feet=stand(0.7)), ease="inout",
          hold=0.55,
          fx=[FX("aura", anchor="hand_l", size=1.4, dur=1.4, color="second"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=1.4, color="main", motif="glyph")]),
    ], notes="Kneel and drive the spear in, rise hanging from the branch, sway three times, drop and seize the runes."),
    strike=strike("circle", knock="up", power=10, radius=10, centre=20),
    hold_fx=[FX("zone", anchor="feet", radius=12, dur=0.4, loop=True, runes=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Choosers of the Slain
V = Move(
    tap=Clip([
        # the horn at his lips, head back, the spear upright in his fist
        K(0.32, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.45, -0.2, -0.25, 0.6),
                  aim=(0, 1, 0.1), one_hand=True, L=(0.05, 0.72, -0.6, 0.45), feet=lunge("L", 0.7)), ease="inout",
          label="gather", hold=0.45, tremble=1.2,
          fx=[FX("ring", anchor="feet", radius=40, dur=1.0, width=1.4, color="accent"),
              FX("rays", anchor="feet", radius=30, count=7, height=150, dur=1.8, color="accent")]),
        # the spear wheeled round over his head: the riders spiral down
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), R=(0.15, 1, -0.1, 0.92), aim=(1, 0.15, 0),
                  one_hand=True, L=(-0.5, 0.3, -0.5, 0.7), feet=wide(0.9)), label="release",
          fx=[FX("hero", shape="army", species="riders", anchor="feet", dist=40, size=40, strike=1.2, dur=3.2,
                 color="accent", color2="main")]),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), R=(0.15, 1, -0.1, 0.92), aim=(0, 0.15, -1),
                  one_hand=True, L=(-0.5, 0.3, -0.5, 0.7), feet=wide(0.9)), ease="linear"),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), R=(0.15, 1, -0.1, 0.92), aim=(-1, 0.15, 0),
                  one_hand=True, L=(-0.5, 0.3, -0.5, 0.7), feet=wide(0.9)), ease="linear"),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), R=(0.15, 1, -0.1, 0.92), aim=(0, 0.15, 1),
                  one_hand=True, L=(-0.5, 0.3, -0.5, 0.7), feet=wide(0.9)), ease="linear"),
        # he points it down at the Chosen: a single shaft of light
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, -0.3, -0.95, 0.97),
                  aim=(0, -0.55, -0.85), one_hand=True, L=(-0.55, 0.2, 0.55, 0.85), feet=lunge("L", 1.5)),
          snap=0.15, hold=0.2,
          fx=[FX("pillar", anchor="front", dist=40, radius=4, height=140, dur=1.0, sky=True, color="accent")]),
        # three driving pumps as they dive, the last two-handed
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), R=(0.3, 0.1, -0.5, 0.7), aim=(0, -0.3, -1),
                 feet=lunge("L", 1.4))),
        K(0.08, S(lt=(-30, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), R=(0.15, -0.35, -0.95, 0.97), aim=(0, -0.6, -0.8),
                  feet=lunge("L", 1.6)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("meteor", anchor="front", dist=40, radius=20, count=11, size=3, dur=0.9, color="accent"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), R=(0.3, 0.1, -0.5, 0.7), aim=(0, -0.3, -1),
                 feet=lunge("L", 1.4))),
        K(0.08, S(lt=(-32, 0, 0), lt_p=(0, -0.75, 0), ut=(-12, 0, 0), R=(0.15, -0.35, -0.95, 0.97), aim=(0, -0.6, -0.8),
                  feet=lunge("L", 1.65)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("meteor", anchor="front", dist=40, radius=20, count=11, size=3, dur=0.9, color="main"),
              FX("shake", intensity=0.4, dur=0.2)]),
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.4, 0), ut=(0, 0, 0), R=(0.3, 0.3, -0.4, 0.75), aim=(0, -0.2, -1),
                  feet=lunge("L", 1.4))),
        K(0.09, S(lt=(-36, 0, 0), lt_p=(0, -0.85, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.15, -0.4, -0.95, 0.97),
                  aim=(0, -0.65, -0.75), feet=lunge("L", 1.75)), snap=0.2, hitstop=0.2, hit=True,
          fx=[FX("pillar", anchor="front", dist=40, radius=10, height=140, dur=0.9, sky=True, color="accent"),
              FX("ring", anchor="front", dist=40, radius=20, dur=0.8, width=3.0, count=2, color="main"),
              FX("burst", anchor="front", dist=40, size=5.0, count=40, dur=1.2, color="accent", motif="star"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # the salute: he stands and lifts the spear straight to the sky for the chosen one
        K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.15, 1, -0.05, 0.95),
                 aim=(0, 1, -0.05), one_hand=True, L=(-0.45, -0.6, 0.0, 0.7), feet=stand(0.75)), ease="inout",
          hold=0.5,
          fx=[FX("rays", anchor="front", dist=40, radius=20, count=7, height=150, dur=1.6, color="accent")]),
    ], notes="Horn call, the spear wheeled overhead, pointed at the Chosen, three driving pumps, a salute to the sky."),
    strike=strike("circle", knock="down", power=12, radius=20, centre=40),
    hold_fx=[FX("ring", anchor="feet", radius=20, dur=0.4, width=1.2, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Song of the Eighteen Charms
CHANT = S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(14, 0, 0), R=(0.15, -0.05, -0.6, 0.55),
          aim=(0, 1, -0.08), feet=wide(0.95))
F = Move(
    tap=Clip([
        # the spear planted upright before him, both hands on it, head back: the chant begins
        K(0.5, CHANT, ease="inout", hold=0.6, tremble=1.0, mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.6, dur=8.0),
              FX("hero", shape="tree", species="world", anchor="feet", dist=0, size=160, strike=4.6, dur=6.0,
                 color="main", color2="second"),
              FX("field", anchor="feet", radius=120, dur=6.0, color="main"),
              FX("ring", anchor="feet", radius=120, dur=1.2, width=2.0, color="second")]),
        # three runes carved in the air with the spear-point
        K(0.22, S(lt=(2, 25, 0), lt_p=(0, -0.35, 0), ut=(6, 15, 0), R=(0.6, 0.6, -0.5, 0.95), aim=(0.6, 0.6, -0.6),
                  feet=wide(1.0)), ease="inout"),
        K(0.16, S(lt=(-12, -20, 0), lt_p=(0, -0.55, 0), ut=(-6, -10, 0), R=(-0.3, -0.4, -0.85, 0.95),
                  aim=(-0.6, -0.4, -0.7), feet=wide(1.05)), snap=0.12, hit=True,
          fx=[FX("meteor", anchor="front", dist=30, radius=40, count=12, size=3, dur=1.0, color="second"),
              FX("slash", anchor="root", radius=12, arc=120, tilt=50, spin=-1, width=1.4, dur=0.3, color="main")]),
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), R=(0.2, 0.95, -0.3, 0.95), aim=(0, 1, -0.3),
                  feet=wide(1.0)), snap=0.12, hit=True,
          fx=[FX("meteor", anchor="front", dist=50, radius=40, count=12, size=3, dur=1.0, color="main"),
              FX("slash", anchor="root", radius=12, arc=120, tilt=88, spin=-1, width=1.4, dur=0.3, color="second")]),
        K(0.16, S(lt=(-10, 25, 0), lt_p=(0, -0.55, 0), ut=(-6, 10, 0), R=(-0.4, -0.35, -0.8, 0.95),
                  aim=(-0.5, -0.5, -0.7), feet=wide(1.05)), snap=0.12, hit=True,
          fx=[FX("meteor", anchor="front", dist=40, radius=40, count=12, size=3, dur=1.0, color="second"),
              FX("slash", anchor="root", radius=12, arc=120, tilt=-50, spin=1, width=1.4, dur=0.3, color="main")]),
        # the spear wheeled flat over his head as he turns: the runes rain
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.1, 1, -0.1, 0.92),
                 aim=(1, 0.05, 0), one_hand=True, L=(-0.5, 0.4, -0.4, 0.7), feet=wide(0.95)), spin=360,
          hit=(-0.3, 0.0),
          fx=[FX("meteor", anchor="feet", dist=0, radius=48, count=15, size=3, dur=1.2, color="main", delay=-0.4),
              FX("slash", anchor="head", radius=10, arc=360, tilt=0, spin=1, width=1.4, dur=0.45, color="second",
                 delay=-0.4)]),
        # he rises from the ground with the spear held up flat in both hands, an offering
        K(0.6, S(lt=(8, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.35, 0.95, -0.1, 0.9),
                 aim=(-1, 0.05, 0), feet=air(0.3, 0.4), legs=DIVE_AIR, air=True), ease="inout",
          mark="VFX_Windup", label="gather", hold=0.5, tremble=2.0,
          fx=[FX("rays", anchor="feet", radius=50, count=9, height=160, dur=2.0, color="second"),
              FX("charge", anchor="hands", size=6.0, dur=1.0, color="accent")]),
        # the Eighteenth: he swings the point round to the target and hurls it down two-handed out of the sky
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.2, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.2, 0.95, 0.15, 0.9),
                 aim=(0, 0.25, -1), feet=air(0.5, 0.6), air=True), ease="inout", hold=0.12, tremble=1.5,
          label="release"),
        K(0.1, S(lt=(-40, 0, 0), lt_p=(0, 2.8, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.1, -0.3, -0.95, 0.97),
                 aim=(0, -0.45, -0.9), feet=air(0.5, 0.8), air=True),
          snap=0.2, hitstop=0.3, hit=True, mark=["Release", "Impact", "VFX_Ultimate", "SuperArmorEnd"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("pillar", anchor="front", dist=30, radius=12, height=160, dur=1.0, color="accent"),
              FX("ring", anchor="front", dist=30, radius=40, dur=1.0, width=5.0, count=4, color="main"),
              FX("zone", anchor="front", dist=30, radius=40, dur=2.4, runes=True, color="second"),
              FX("burst", anchor="front", dist=30, size=8.0, count=55, dur=1.2, color="second", motif="glyph"),
              FX("cracks", anchor="front", dist=30, radius=40, dur=2.4, color="main"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # he comes down to one knee in the blast, head bowed: the charm told to no one
        K(0.35, S(lt=(-12, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(-24, 0, 0), R=(0.25, -0.45, -0.75, 0.8),
                  aim=(0, -0.35, -1), feet=kneel("R")), ease="in",
          mark="Land", hold=0.9,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="main", motif="glyph")]),
        K(0.5, STAFF, ease="inout", hold=0.35),
    ], notes="Spear planted and chanting, three runes carved, the spear wheeled overhead, raised in offering in the "
             "air, the Eighteenth hurled down; kneeling, head bowed."),
    strike=strike("circle", knock="back", power=16, at="VFX_Ultimate", radius=40, centre=30),
    motion=rise("VFX_Windup", "VFX_Ultimate", 14, 0.8),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=4.0, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== Awakening: the High Seat
SEAT = S(lt=(-2, 0, 0), lt_p=(0, -1.05, 0), ut=(2, 0, 0), head=(-14, 0, 0), R=(0.5, -0.25, -0.35, 0.62),
         aim=(0, 1, 0.05), one_hand=True, L=(0.05, 0.65, -0.6, 0.42), legs=SEATED)
AWAKEN = Clip([
    # seated on the high seat, the spear upright in his fist, a hand over his missing eye
    K(0.6, SEAT, ease="inout", hold=0.9,
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("zone", anchor="feet", radius=14, dur=3.0, runes=True, color="main")]),
    # he lowers the hand: the empty socket burns like a blue star
    K(0.6, tweak(SEAT, head=(-2, 0, 0), L=(-0.35, -0.3, -0.6, 0.6)), ease="inout", hold=0.4,
      fx=[FX("burst", anchor="head", size=2.2, count=20, dur=1.0, color="accent", motif="star"),
          FX("flash", intensity=0.3, dur=0.15, color="accent")]),
    # he spreads his arms: Thought and Memory come down to his shoulders
    K(0.5, tweak(SEAT, head=(-4, 0, 0), ut=(6, 0, 0), R=(0.85, 0.15, -0.2, 0.9), aim=(0, 1, 0.1),
                 L=(-0.9, 0.2, -0.2, 0.9)), ease="inout", hold=0.6, tremble=0.6,
      fx=[FX("hero", shape="bird", species="raven", anchor="feet", dist=0, size=18, strike=0.7, dur=3.6,
             color="dark", color2="main"),
          FX("burst", anchor="root", size=3.0, count=20, dur=1.4, color="dark", motif="dust")]),
    # the change: he stands from the seat and strikes the spear-butt down
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, 0.3, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.3, 0.2, -0.45, 0.6), aim=(0, 1, 0),
             feet=tiptoe(0.6)), ease="inout", mark="VFX_Windup"),
    K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(2, 0, 0), head=(-4, 0, 0), R=(0.3, -0.35, -0.45, 0.6),
             aim=(0, 1, 0), feet=wide(0.9)), ease="in", hitstop=0.25, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("ring", anchor="feet", radius=90, dur=1.2, width=4.0, count=5, color="main"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="accent"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="accent", motif="star"),
          FX("shake", intensity=1.0, dur=0.7)]),
    # he turns a slow full circle, looking out over all nine worlds
    K(1.4, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.3, -0.3, -0.45, 0.6),
             aim=(0, 1, 0), one_hand=True, L=(-0.5, 0.1, -0.6, 0.7), feet=stand(0.7)), spin=360, ease="inout",
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.2, color="accent")]),
    # the wanderer's stance, leaning on the spear, the star-eye burning
    K(0.5, STAFF, ease="inout", hold=0.8,
      fx=[FX("burst", anchor="head", size=1.4, count=12, dur=1.6, color="accent", motif="star")]),
], notes="Seated on the high seat, hand over the eye; the eye burns, ravens land, he stands, strikes the spear down, "
         "turns a slow circle over the nine worlds.")

KIT = Kit("The One-Eyed Wanderer", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
