"""Cinderella (Fable, staff = her hearth broom, two-handed; one_hand=True frees the left hand for slippers and wands).

  M1   Hearth-broom sweeps that puff ash: a low floor sweep right to left, a backhand rising sweep, a push-broom
       thrust on a long lunge, and the finisher: a full-turn spinning sweep that flicks a blinding cloud of ash up.
  Z    Lentils in the Ashes: three short sweeps gather a pile, a big scoop flings it into a 25-stud cone, she
       points the broom at the sky and calls the white doves, two pecking points, then leans on the broom.
  X    It Would Not Fit the Sisters: hopping on one foot she pulls the glass slipper off, a skater's spin, a side-arm
       fling with her left hand, a mock hobble like the stepsisters, and a laugh behind her hand.
  C    You Shall Go to the Ball!: the broom raised like a wand on tiptoe, the sparkling flick down (the change), a
       double pirouette in a glitter whirl, and a ta-da with the broom held high.
  V    Twelve Strokes of the Palace Clock: the broom held up as the clock hand, swept round the dial chime by chime,
       the twelfth stroke slammed into the floor, hands to her cheeks, and a tiptoe run looking back over her shoulder.
  F    If the Slipper Fits: the broom raised as a herald's trumpet, six quick points as the slipper tries each foe,
       she sits and holds out her foot, draws the twin slipper from her pocket and holds it high, and rises in a
       double spin as a princess with the crown of stars.
  Awaken  Kind as She Was Beautiful: kneeling at the hearth sweeping, rising as the ash turns to glitter, a spinning
       lift-off (the change) under a rain of stars, a hand offered in kindness, a deep curtsy, and her ready stance.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ready stance: broom held diagonally across the body, bristles low and forward
READY = S(lt=(-6, -12, 0), lt_p=(0, -0.45, 0), ut=(-2, -6, 0), R=(0.35, -0.2, -0.6, 0.6), aim=(-0.3, -0.75, -0.55),
          feet=lunge("L", 0.95))
# floor sit with both legs out straight, and with the right foot raised for the slipper
FLOOR_SIT = {"RightUpperLeg": (92, 0, 6), "RightLowerLeg": (-6, 0, 0), "RightFoot": (10, 0, 0),
             "LeftUpperLeg": (92, 0, -6), "LeftLowerLeg": (-6, 0, 0), "LeftFoot": (10, 0, 0)}
KNEES_UP = {"RightUpperLeg": (128, 0, 12), "RightLowerLeg": (-112, 0, 0), "RightFoot": (-10, 0, 0),
            "LeftUpperLeg": (128, 0, -12), "LeftLowerLeg": (-112, 0, 0), "LeftFoot": (-10, 0, 0)}
FOOT_UP = {"RightUpperLeg": (125, 0, 6), "RightLowerLeg": (-4, 0, 0), "RightFoot": (30, 0, 0),
           "LeftUpperLeg": (92, 0, -6), "LeftLowerLeg": (-6, 0, 0), "LeftFoot": (10, 0, 0)}


def _clock(deg, **kw):
    """The broom as the clock hand at `deg` degrees clockwise from twelve (her view), right hand only."""
    import math
    a = math.radians(deg)
    s, c = math.sin(a), math.cos(a)
    spec = S(lt=(-4, -6 * s, 0), lt_p=(0, -0.4, 0), ut=(2, -10 * s, 0), head=(4 + 6 * c, -10 * s, 0),
             R=(0.12 + 0.5 * s, 0.15 + 0.5 * c, -0.8, 0.92), aim=(s, c, -0.3), one_hand=True,
             L=(-0.75, -0.2, -0.35, 0.9), lw=(0, 0, 0), feet=wide(0.9))
    spec.update(kw)
    return spec


# =========================================================================================== M1: hearth-broom sweeps
M1 = [
    # 1. low floor sweep, right to left
    Clip([
        K(0.12, S(lt=(-10, -22, 0), lt_p=(0, -0.55, 0), ut=(-6, -20, 0), R=(0.5, -0.35, -0.5, 0.7),
                  aim=(0.6, -0.75, -0.15), feet=wide(1.0))),
        K(0.09, S(lt=(-18, 18, 0), lt_p=(0, -0.7, 0), ut=(-8, 24, 0), R=(-0.25, -0.45, -0.65, 0.8),
                  aim=(-0.65, -0.7, -0.3), feet=wide(1.05)),
          snap=0.14, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=6, spin=1, width=1.2, dur=0.22, color="main"),
              FX("burst", anchor="front", dist=5, size=1.8, count=16, dur=0.5, color="main", motif="smoke")]),
        K(0.16, S(lt=(-16, 16, 0), lt_p=(0, -0.7, 0), ut=(-6, 20, 0), R=(-0.2, -0.5, -0.6, 0.8),
                  aim=(-0.6, -0.75, -0.25), feet=wide(1.05)), hold=0.08),
    ], notes="Low floor sweep from her right to her left, puffing ash."),
    # 2. down on one knee: a fast scrubbing sweep along the hearth, left to right
    Clip([
        K(0.12, S(lt=(-14, 26, 0), lt_p=(0, -0.95, 0), ut=(-10, 24, 0), head=(14, -10, 0), R=(-0.25, -0.55, -0.6, 0.8),
                  aim=(-0.6, -0.75, -0.25), feet=kneel("L"))),
        K(0.09, S(lt=(-22, -22, 0), lt_p=(0, -1.0, 0), ut=(-12, -28, 0), head=(16, 12, 0), R=(0.65, -0.5, -0.4, 0.85),
                  aim=(0.75, -0.6, -0.25), feet=kneel("L")),
          snap=0.13, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=2, spin=-1, width=1.0, dur=0.22, color="main"),
              FX("burst", anchor="front", dist=5, size=2.0, count=18, dur=0.55, color="main", motif="dust")]),
        K(0.16, S(lt=(-20, -20, 0), lt_p=(0, -1.0, 0), ut=(-10, -24, 0), head=(14, 10, 0), R=(0.6, -0.55, -0.4, 0.85),
                  aim=(0.7, -0.65, -0.25), feet=kneel("L")), hold=0.08),
    ], notes="Drops to one knee for a fast scrubbing sweep along the floor, left to right."),
    # 3. a skipping push-broom shove: a hop forward and the broom driven along the floor on landing
    Clip([
        K(0.11, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0.15), ut=(-2, 0, 0), R=(0.3, -0.4, -0.2, 0.6),
                  aim=(0.0, -0.6, -0.8), feet=squat(0.85))),
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, 0.75, -0.2), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.25, -0.4, -0.5, 0.7),
                 aim=(0.0, -0.65, -0.75), feet=air(0.6, 0.6), legs=TUCK, air=True), ease="inout"),
        K(0.08, S(lt=(-26, -30, 0), lt_p=(0, -1.0, -0.2), ut=(-12, -14, 0), head=(14, 30, 0), R=(0.3, -0.5, -0.8, 1),
                  aim=(0.05, -0.55, -0.85), feet=lunge("R", 1.3, w=0.9)),
          ease="in", snap=0.18, hitstop=0.07, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("cone", anchor="front", dist=1, length=12, angle=45, dur=0.4, color="main"),
              FX("burst", anchor="front", dist=7, size=2.2, count=20, dur=0.55, color="main", motif="smoke"),
              FX("ring", anchor="feet", radius=6, dur=0.35, width=0.9, color="second")]),
        K(0.16, S(lt=(-22, -28, 0), lt_p=(0, -0.95, -0.2), ut=(-10, -12, 0), head=(12, 28, 0), R=(0.3, -0.55, -0.75, 0.95),
                  aim=(0.05, -0.6, -0.8), feet=lunge("R", 1.3, w=0.9)), hold=0.14),
    ], notes="A skipping hop forward that lands low and shoves the broom along the floor like a push-broom."),
    # 4. finisher: a full-turn spinning sweep that flicks a blinding ash cloud up
    Clip([
        K(0.12, S(lt=(-16, -24, 0), lt_p=(0, -0.75, 0), ut=(-6, -20, 0), R=(0.6, -0.45, 0.2, 0.8),
                  aim=(0.55, -0.8, 0.2), feet=squat(1.0))),
        K(0.2, S(lt=(-10, -10, 0), lt_p=(0, -0.45, 0), ut=(-4, -10, 0), R=(0.55, -0.45, -0.45, 0.85),
                 aim=(0.6, -0.75, -0.25), feet=tiptoe(0.6)), spin=360, ease="inout",
          fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=4, spin=1, width=1.4, dur=0.3, color="main"),
              FX("burst", anchor="feet", size=1.6, count=14, dur=0.5, color="main", motif="smoke")]),
        K(0.08, S(lt=(6, 10, 0), lt_p=(0, -0.3, 0), ut=(8, 12, 0), head=(-6, 0, 0), R=(0.2, 0.4, -0.85, 0.95),
                  aim=(0.1, 0.8, -0.55), feet=lunge("L", 1.1)),
          snap=0.18, hitstop=0.08, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("cone", anchor="front", dist=1, length=12, angle=60, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=6, size=3.2, count=30, dur=0.9, color="main", motif="smoke"),
              FX("burst", anchor="front", dist=8, size=2.0, count=16, dur=0.8, color="second", motif="dust")]),
        K(0.16, S(lt=(4, 8, 0), lt_p=(0, -0.35, 0), ut=(6, 10, 0), head=(-4, 0, 0), R=(0.2, 0.35, -0.85, 0.95),
                  aim=(0.1, 0.75, -0.6), feet=lunge("L", 1.1)), hold=0.1),
    ], notes="A spinning sweep round on her toes that flicks a blinding ash cloud up at the target."),
]

# =========================================================================================== Z: Lentils in the Ashes
Z = Move(
    tap=Clip([
        # three short sweeps gathering the pile in front of her
        K(0.2, S(lt=(-14, -16, 0), lt_p=(0, -0.55, 0), ut=(-6, -14, 0), head=(10, 0, 0), R=(0.45, -0.4, -0.5, 0.7),
                 aim=(0.45, -0.85, -0.25), feet=wide(0.95)), ease="inout"),
        K(0.18, S(lt=(-16, 12, 0), lt_p=(0, -0.6, 0), ut=(-8, 14, 0), head=(10, 0, 0), R=(-0.05, -0.45, -0.7, 0.75),
                  aim=(-0.35, -0.85, -0.4), feet=wide(0.95)), ease="inout",
          fx=[FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="main", motif="dust")]),
        K(0.16, S(lt=(-14, -12, 0), lt_p=(0, -0.55, 0), ut=(-6, -12, 0), head=(10, 0, 0), R=(0.4, -0.4, -0.55, 0.7),
                  aim=(0.4, -0.85, -0.3), feet=wide(0.95)), ease="inout"),
        K(0.16, S(lt=(-16, 10, 0), lt_p=(0, -0.6, 0), ut=(-8, 12, 0), head=(10, 0, 0), R=(0.0, -0.45, -0.7, 0.75),
                  aim=(-0.3, -0.85, -0.42), feet=wide(0.95)), ease="inout",
          fx=[FX("burst", anchor="front", dist=3, size=1.6, count=14, dur=0.6, color="main", motif="dust")]),
        # gather: down low, the broom slid under the pile
        K(0.24, S(lt=(-28, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.3, -0.55, -0.55, 0.75),
                  aim=(0.0, -0.7, -0.7), feet=squat(1.0)), ease="inout", label="gather", hold=0.15, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.5, color="main")]),
        # the big scoop: ash and lentils flung into a 25-stud cone
        K(0.1, S(lt=(6, 0, 0), lt_p=(0, -0.4, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.2, 0.45, -0.85, 0.95),
                 aim=(0.0, 0.8, -0.6), feet=lunge("L", 1.3)),
          snap=0.18, hitstop=0.1, hit=True, label="release",
          fx=[FX("cone", anchor="front", dist=1, length=25, angle=70, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=10, size=4.5, count=40, dur=1.2, color="main", motif="smoke"),
              FX("burst", anchor="front", dist=14, size=2.6, count=24, dur=1.2, color="core", motif="rock",
                 delay=0.05),
              FX("shake", intensity=0.35, dur=0.2)]),
        # the broom points at the sky: she calls the white doves
        K(0.28, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-24, 0, 0), R=(0.4, 0.75, -0.25, 0.85),
                  aim=(0.1, 0.95, -0.25), one_hand=True, L=(0.2, 0.5, -0.7, 0.4), lw=(0, 0, 0), feet=tiptoe(0.6)),
          ease="inout", hold=0.15,
          fx=[FX("hero", shape="bird", species="dove", anchor="front", dist=14, size=10, strike=0.55, dur=2.4,
                 color="second", color2="accent"),
              FX("burst", anchor="tip", size=2.0, count=18, dur=1.0, color="second", motif="feather")]),
        # two pecking points: there, and there
        K(0.12, S(lt=(-10, 12, 0), lt_p=(0, -0.5, 0), ut=(-4, 14, 0), head=(6, -10, 0), R=(0.15, 0.05, -0.95, 0.95),
                  aim=(-0.2, -0.1, -1), feet=lunge("L", 1.15)),
          snap=0.12, hitstop=0.05, hit=True,
          fx=[FX("burst", anchor="front", dist=18, size=2.2, count=20, dur=0.6, color="second", motif="feather"),
              FX("ring", anchor="front", dist=18, radius=6, dur=0.4, width=1.0, color="accent")]),
        K(0.14, S(lt=(-10, -14, 0), lt_p=(0, -0.5, 0), ut=(-4, -16, 0), head=(6, 10, 0), R=(0.45, 0.0, -0.85, 0.95),
                  aim=(0.3, -0.1, -0.95), feet=lunge("L", 1.15)),
          snap=0.12, hitstop=0.05, hit=True,
          fx=[FX("burst", anchor="front", dist=24, size=2.2, count=20, dur=0.6, color="second", motif="feather"),
              FX("ring", anchor="front", dist=24, radius=6, dur=0.4, width=1.0, color="accent")]),
        # she leans on the planted broom, chin on her hands
        K(0.35, S(lt=(-6, 10, 8), lt_p=(0, -0.4, 0), ut=(-8, 8, 6), head=(6, -6, 12), R=(0.3, -0.05, -0.55, 0.5),
                  aim=(0.1, -0.95, -0.25), feet={"R": (0.3, 0.1, 0), "L": (-0.65, -0.15, 0)}), ease="inout",
          hold=0.5,
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.8, color="second", motif="feather")]),
    ], notes="Three short sweeps gather a pile, a scoop flings it into a 25-stud cone, the broom calls the doves, two "
             "pecking points, she leans on the broom."),
    strike=strike("cone", knock="none", power=0, reach=25, angle=70),
    hold_fx=[FX("ring", anchor="root", radius=12, dur=0.4, width=0.8, loop=True, color="second"),
             FX("burst", anchor="root", size=1.0, count=4, dur=0.4, loop=True, color="second", motif="feather")],
)

# =========================================================================================== X: It Would Not Fit the Sisters
X = Move(
    tap=Clip([
        # hopping on one foot, she tugs the glass slipper off her raised foot
        K(0.22, S(lt=(-16, 0, 0), lt_p=(0, -0.3, 0), ut=(-12, 10, 0), head=(16, 0, 0), R=(0.65, 0.3, -0.1, 0.75),
                  aim=(0.3, 0.9, 0.1), one_hand=True, L=(0.2, -0.75, -0.45, 0.85), lw=(0, 0, 0),
                  feet=one_leg("L", 1.0), legs=knee_lift("R", 100, -90)), ease="inout"),
        K(0.14, S(lt=(-12, 0, -6), lt_p=(0, 0.3, 0), ut=(-10, 10, 0), head=(14, 0, 0), R=(0.7, 0.35, -0.1, 0.75),
                  aim=(0.35, 0.9, 0.1), one_hand=True, L=(0.2, -0.7, -0.5, 0.8), lw=(0, 0, 0),
                  feet=one_leg("L", 1.0), legs=knee_lift("R", 100, -90)), ease="inout", tremble=1.0),
        K(0.14, S(lt=(-16, 0, 6), lt_p=(0, -0.3, 0), ut=(-12, 10, 0), head=(16, 0, 0), R=(0.65, 0.3, -0.1, 0.75),
                  aim=(0.3, 0.9, 0.1), one_hand=True, L=(0.15, -0.5, -0.55, 0.7), lw=(0, 0, 0),
                  feet=one_leg("L", 1.0), legs=knee_lift("R", 100, -90)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.5, color="main", motif="shard")]),
        # gather: the slipper cocked back in her left hand, body coiled
        K(0.22, S(lt=(-4, 20, 0), lt_p=(0, -0.45, 0), ut=(0, 26, 0), head=(0, -26, 0), R=(0.6, 0.2, -0.3, 0.7),
                  aim=(0.3, 0.9, -0.1), one_hand=True, L=(-0.75, 0.2, 0.55, 0.9), lw=(0, 0, 0), feet=wide(0.9)),
          ease="inout", label="gather", hold=0.15, tremble=1.2,
          fx=[FX("charge", anchor="hand_l", size=1.8, dur=0.5, color="main")]),
        # a skater's spin on her toes
        K(0.26, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.3, 0.35, -0.5, 0.55), aim=(0.1, 1, 0),
                  one_hand=True, L=(-0.3, 0.1, -0.5, 0.5), lw=(0, 0, 0), feet=tiptoe(0.45)), spin=360, ease="inout",
          label="release",
          fx=[FX("cyclone", anchor="root", radius=8, height=10, dur=0.6, color="main")]),
        K(0.12, S(lt=(-4, 26, 0), lt_p=(0, -0.45, 0), ut=(0, 30, 0), head=(0, -30, 0), R=(0.6, 0.2, -0.3, 0.7),
                  aim=(0.3, 0.9, -0.1), one_hand=True, L=(-0.8, 0.1, 0.45, 0.95), lw=(0, 0, 0), feet=wide(0.95)),
          ease="inout"),
        # and the side-arm fling with her left
        K(0.08, S(lt=(-12, -22, 0), lt_p=(0, -0.55, 0), ut=(-6, -26, 0), head=(4, 22, 0), R=(0.65, 0.1, 0.2, 0.75),
                  aim=(0.3, 0.9, 0.2), one_hand=True, L=(0.1, 0.05, -1, 1), lw=(0, 0, -30), feet=lunge("L", 1.3)),
          snap=0.15, hitstop=0.08, hit=True, mark="Release",
          fx=[FX("projectile", anchor="hand_l", size=3.2, range=40, speed=170, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="core", motif="star")]),
        K(0.14, S(lt=(-10, -20, 0), lt_p=(0, -0.5, 0), ut=(-4, -22, 0), head=(4, 20, 0), R=(0.65, 0.1, 0.2, 0.75),
                  aim=(0.3, 0.9, 0.2), one_hand=True, L=(0.15, -0.05, -0.95, 0.95), lw=(0, 0, -30),
                  feet=lunge("L", 1.25)), hold=0.1),
        # the mock hobble: limping like a stepsister with a pinched foot
        K(0.22, S(lt=(-6, 0, 12), lt_p=(0, -0.45, 0), ut=(-4, 0, -6), head=(0, 0, -10), R=(0.7, 0.1, -0.2, 0.8),
                  aim=(0.35, 0.9, 0.0), one_hand=True, L=(-0.8, 0.1, -0.3, 0.9), lw=(0, 0, 0),
                  feet={"R": (0.6, -0.2, 0.0), "L": (-0.55, 0.15, 0.3, 30)}), ease="inout"),
        K(0.22, S(lt=(-6, 0, -12), lt_p=(0, -0.35, 0), ut=(-4, 0, 6), head=(0, 0, 10), R=(0.8, 0.2, -0.2, 0.85),
                  aim=(0.35, 0.9, 0.0), one_hand=True, L=(-0.7, 0.3, -0.3, 0.85), lw=(0, 0, 0),
                  feet={"R": (0.55, 0.1, 0.0), "L": (-0.55, -0.3, 0.3, 30)}), ease="inout"),
        # and a laugh behind her hand
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-16, 0, 6), R=(0.6, 0.05, -0.35, 0.65),
                  aim=(0.2, 0.95, -0.1), one_hand=True, L=(0.3, 0.55, -0.7, 0.4), lw=(0, 0, 0), feet=stand(0.6)),
          ease="inout", hold=0.45, tremble=1.0,
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=1.0, color="core", motif="star")]),
    ], notes="Hops on one foot tugging the slipper off, a skater's spin, a side-arm fling with her left, a mock hobble, "
             "a laugh behind her hand."),
    strike=strike("point", knock="back", power=6, radius=8, centre=40),
    hold_fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=0.8, count=4, dur=0.4, loop=True, color="core", motif="star")],
)

# =========================================================================================== C: You Shall Go to the Ball!
C = Move(
    tap=Clip([
        # the broom raised like a wand, up on her toes
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-18, 0, 0), R=(0.35, 0.82, -0.25, 0.85),
                 aim=(0.1, 0.6, -0.8), one_hand=True, L=(-0.75, 0.2, -0.3, 0.9), lw=(0, 0, 0), feet=tiptoe(0.55)),
          ease="inout", label="gather", hold=0.2, tremble=1.0,
          fx=[FX("charge", anchor="tip", size=3.0, dur=0.6, color="main"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.8, color="second", motif="star")]),
        # the sparkling flick down: the change
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.25, -0.1, -0.95, 1),
                 aim=(0.1, -0.5, -0.85), one_hand=True, L=(-0.85, 0.35, 0.1, 0.95), lw=(0, 0, 0),
                 feet=lunge("L", 1.2)),
          snap=0.2, hitstop=0.12, hit=True, label="release", mark=["ModelSwap", "VFX_Transform"],
          fx=[FX("flash", intensity=0.5, dur=0.25, color="core"),
              FX("ring", anchor="feet", radius=16, dur=0.7, width=2.6, count=2, color="main"),
              FX("burst", anchor="root", size=5.0, count=45, dur=1.2, color="main", motif="star"),
              FX("burst", anchor="feet", size=3.0, count=30, dur=1.4, color="second", motif="dust"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # a double pirouette inside a whirl of glitter
        K(0.55, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.3, 0.4, -0.45, 0.6),
                  aim=(0.05, 1, 0.0), one_hand=True, L=(-0.3, 0.85, -0.1, 0.85), lw=(0, 0, 0), feet=tiptoe(0.45)),
          spin=720, ease="inout",
          fx=[FX("cyclone", anchor="root", radius=9, height=14, dur=0.9, color="main"),
              FX("burst", anchor="root", size=3.4, count=36, dur=1.4, color="second", motif="star", delay=0.2)]),
        # ta-da: the broom high, a toe pointed
        K(0.25, S(lt=(10, -10, 0), lt_p=(0, -0.3, 0), ut=(12, -12, 0), head=(-16, 10, 0), R=(0.5, 0.8, -0.1, 0.9),
                  aim=(0.25, 0.9, -0.3), one_hand=True, L=(-0.85, 0.25, -0.2, 0.95), lw=(0, 0, 0),
                  feet={"R": (0.4, 0.1, 0), "L": (-0.55, -0.6, 0.0, -20)}), snap=0.12, hold=0.5,
          fx=[FX("burst", anchor="tip", size=2.6, count=26, dur=1.4, color="main", motif="star"),
              FX("zone", anchor="feet", radius=16, dur=2.0, color="main")]),
    ], notes="The broom raised like a wand, the sparkling flick down (swap), a double pirouette in glitter, ta-da."),
    strike=strike("circle", knock="back", power=10, radius=16),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.0, count=5, dur=0.4, loop=True, color="second", motif="star")],
)

# =========================================================================================== V: Twelve Strokes of the Palace Clock
_CHIMES = []
for _i in range(1, 12):
    _CHIMES.append(K(0.165, _clock(30 * _i), ease="inout", hit=True, label=("release" if _i == 1 else None),
                     fx=[FX("ring", anchor="feet", radius=10 + 2.5 * _i, dur=0.45, width=1.0, color="main"),
                         FX("burst", anchor="tip", size=1.2, count=10, dur=0.4, color="second", motif="shard")]))
V = Move(
    tap=Clip([
        # the broom held straight up: the clock hand at twelve, as the clock face towers over the field
        K(0.35, _clock(0, lt_p=(0, -0.3, 0), head=(-10, 0, 0)), ease="inout", label="gather", hold=0.2, tremble=1.0,
          fx=[FX("hero", shape="emblem", species="clock", anchor="front", dist=20, size=48, strike=2.37, dur=4.0,
                 color="main", color2="second"),
              FX("zone", anchor="root", radius=40, dur=3.0, runes=True, color="second"),
              FX("darken", intensity=0.4, dur=4.0)]),
    ] + _CHIMES + [
        # the twelfth stroke: back to twelve, then slammed down into the floor with both hands
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.25, 0.7, -0.4, 0.85),
                  aim=(0.05, 0.95, 0.25), feet=tiptoe(0.6)), ease="inout"),
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.2, -0.45, -0.85, 0.95),
                 aim=(0.0, -0.75, -0.65), feet=lunge("L", 1.4)),
          ease="in", snap=0.15, hitstop=0.22, hit=True, mark="VFX_Impact",
          fx=[FX("ring", anchor="root", radius=40, dur=1.0, width=4.0, count=3, color="main"),
              FX("pillar", anchor="front", dist=3, radius=6, height=90, dur=0.8, color="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.4, color="second", motif="shard"),
              FX("flash", intensity=0.45, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        # midnight! hands to her cheeks
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(-0.3, 0.6, -0.7, 0.4),
                  aim=(0.1, 0.95, 0.2), one_hand=True, L=(0.3, 0.6, -0.7, 0.4), lw=(0, 0, 0), feet=stand(0.55)),
          ease="inout", hold=0.3, tremble=1.2,
          fx=[FX("burst", anchor="root", size=3.0, count=26, dur=1.6, color="main", motif="star")]),
        # and runs on tiptoe, looking back over her shoulder
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 30, 0), head=(0, 50, 0), R=(0.6, -0.2, 0.3, 0.75),
                  aim=(0.3, 0.9, 0.2), one_hand=True, L=(-0.3, -0.3, -0.7, 0.6), lw=(0, 0, 0),
                  feet={"R": (0.35, 0.4, 0.3, -30), "L": (-0.35, -0.5, 0.0, -20)}), ease="inout"),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.1, 0), ut=(-4, 34, 0), head=(0, 54, 0), R=(0.6, -0.1, 0.35, 0.75),
                  aim=(0.3, 0.9, 0.25), one_hand=True, L=(-0.5, -0.4, 0.3, 0.7), lw=(0, 0, 0),
                  feet={"R": (0.35, -0.5, 0.0, -20), "L": (-0.35, 0.4, 0.3, -30)}), ease="inout", hold=0.25,
          fx=[FX("burst", anchor="feet", size=2.0, count=16, dur=1.2, color="second", motif="shard")]),
    ], notes="The broom as the clock hand, swept round the dial chime by chime (11 hits), the twelfth slammed into the "
             "floor, hands to her cheeks, a tiptoe run looking back."),
    strike=strike("circle", knock="down", power=6, radius=40),
    hold_fx=[FX("ring", anchor="root", radius=20, dur=0.4, width=0.8, loop=True, color="main"),
             FX("charge", anchor="tip", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: If the Slipper Fits
_POINTS = []
for _i, (_yaw, _d) in enumerate(((40, 18), (-30, 28), (20, 36), (-45, 22), (5, 46), (-15, 32))):
    import math as _m
    _s, _c = _m.sin(_m.radians(_yaw)), _m.cos(_m.radians(_yaw))
    _POINTS.append(K(0.2, S(lt=(-10, _yaw * 0.4, 0), lt_p=(0, -0.55, 0), ut=(-4, _yaw * 0.5, 0), head=(6, _yaw * 0.2, 0),
                            R=(0.2 - 0.6 * _s, 0.0, -0.9 * _c, 0.95), aim=(-_s, -0.05, -_c), feet=lunge("L", 1.2)),
                     snap=0.12, hitstop=0.05, hit=True,
                     fx=[FX("burst", anchor="front", dist=_d, size=2.4, count=22, dur=0.6, color="second",
                            motif="shard"),
                         FX("ring", anchor="front", dist=_d, radius=6, dur=0.4, width=1.0, color="accent")]))
F = Move(
    tap=Clip([
        # the broom raised as a herald's trumpet: the fanfare
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(-0.15, 0.45, -0.8, 0.38),
                 aim=(0.05, 0.3, -1), feet=lunge("L", 0.9)), ease="inout", hold=0.5, tremble=1.4,
          fx=[FX("darken", intensity=0.5, dur=7.0),
              FX("flash", intensity=0.3, dur=0.2, color="core"),
              FX("rays", anchor="root", radius=40, count=8, height=160, dur=2.0, color="accent"),
              FX("ring", anchor="tip", radius=8, dur=0.6, width=1.4, count=3, air=True, color="accent"),
              FX("field", anchor="feet", radius=50, dur=6.0, color="main")]),
        K(0.15, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.2, -0.05, -0.85, 0.8),
                  aim=(0.0, 0.0, -1), feet=lunge("L", 1.1)), ease="inout"),
    ] + _POINTS + [
        # she sits down on the floor: a crouch, knees up, then legs out
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -1.3, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.6, -0.2, -0.4, 0.7),
                 aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.45, -0.6, 0.1, 0.8), lw=(0, 0, 0), feet=squat(0.85)),
          ease="inout"),
        K(0.18, S(lt=(-4, 0, 0), lt_p=(0, -1.6, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.6, -0.2, -0.35, 0.7),
                  aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.45, -0.8, 0.3, 0.9), lw=(0, 0, 0), legs=KNEES_UP),
          ease="inout"),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -1.9, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.6, -0.25, -0.3, 0.65),
                  aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.45, -0.8, 0.35, 0.95), lw=(0, 0, 0), legs=FLOOR_SIT),
          ease="inout", hold=0.1),
        # and holds out her foot: it fits
        K(0.3, S(lt=(18, 0, 0), lt_p=(0, -1.9, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.6, -0.25, -0.3, 0.65),
                 aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.45, -0.8, 0.4, 0.95), lw=(0, 0, 0), legs=FOOT_UP),
          ease="inout", hold=0.2,
          fx=[FX("burst", anchor="front", dist=2, size=2.6, count=28, dur=1.0, color="second", motif="star"),
              FX("ring", anchor="feet", radius=10, dur=0.6, width=1.6, color="accent")]),
        # draws the twin slipper from her pocket...
        K(0.25, S(lt=(12, 0, 0), lt_p=(0, -1.9, 0), ut=(4, 10, 0), head=(-4, 20, 0), R=(0.6, -0.25, -0.3, 0.65),
                  aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.5, -0.6, 0.05, 0.6), lw=(0, 0, 0), legs=FLOOR_SIT),
          ease="inout"),
        # ...and holds it high
        K(0.25, S(lt=(14, 0, 0), lt_p=(0, -1.9, 0), ut=(10, -6, 0), head=(-20, -10, 0), R=(0.6, -0.25, -0.3, 0.65),
                  aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.3, 0.85, -0.2, 0.85), lw=(0, 0, 0), legs=FLOOR_SIT),
          ease="inout", hold=0.3,
          fx=[FX("burst", anchor="hand_l", size=3.0, count=30, dur=1.2, color="second", motif="star"),
              FX("pillar", anchor="feet", radius=5, height=60, dur=0.7, color="accent")]),
        # knees drawn up, then up into a crouch...
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -1.9, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.6, -0.2, -0.35, 0.7),
                 aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.4, 0.7, -0.3, 0.8), lw=(0, 0, 0), legs=KNEES_UP),
          ease="inout"),
        K(0.22, S(lt=(-22, 0, 0), lt_p=(0, -1.15, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.6, -0.2, -0.4, 0.7),
                  aim=(0.15, 0.95, -0.1), one_hand=True, L=(-0.45, 0.6, -0.4, 0.8), lw=(0, 0, 0), feet=squat(0.85)),
          ease="inout"),
        # ...and rises in a double spin: a princess with a crown of stars
        K(0.55, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.35, 0.45, -0.4, 0.6),
                  aim=(0.05, 1, 0.05), one_hand=True, L=(-0.35, 0.85, -0.1, 0.85), lw=(0, 0, 0), feet=tiptoe(0.45)),
          spin=720, ease="inout", mark=["ModelSwap", "VFX_Ultimate"],
          fx=[FX("hero", shape="emblem", species="crown", anchor="root", dist=0, size=26, strike=0.5, dur=4.2,
                 color="accent", color2="main"),
              FX("cyclone", anchor="root", radius=12, height=16, dur=1.0, color="main"),
              FX("ring", anchor="feet", radius=50, dur=1.1, width=5.0, count=3, color="main"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="main"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.6, color="accent", motif="star"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # the regal pose: broom held upright like a sceptre, the other hand raised
        K(0.35, S(lt=(8, -10, 0), lt_p=(0, -0.3, 0), ut=(10, -10, 0), head=(-14, 10, 0), R=(0.6, -0.1, -0.5, 0.6),
                  aim=(0.05, 1, -0.1), one_hand=True, L=(-0.75, 0.4, -0.3, 0.9), lw=(0, 0, 0),
                  feet={"R": (0.4, 0.1, 0), "L": (-0.5, -0.55, 0.0, -20)}), snap=0.1, hold=0.75,
          fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
              FX("burst", anchor="root", size=4.0, count=34, dur=2.0, color="accent", motif="star"),
              FX("zone", anchor="feet", radius=20, dur=2.4, color="main")]),
    ], notes="The broom as a herald's trumpet, six quick points as the slipper tries each foe, she sits and holds out "
             "her foot, draws the twin slipper and holds it high, rises in a double spin crowned (swap)."),
    strike=strike("circle", knock="back", power=10, radius=50),
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # kneeling at the hearth, sweeping the ashes
    K(0.5, S(lt=(-16, -14, 0), lt_p=(0, -0.95, 0), ut=(-8, -12, 0), head=(-8, 0, 0), R=(0.45, -0.45, -0.5, 0.7),
             aim=(0.4, -0.85, -0.3), feet=kneel("R")), ease="inout", hold=0.1,
      fx=[FX("darken", intensity=0.35, dur=8.0),
          FX("burst", anchor="front", dist=3, size=1.6, count=14, dur=0.8, color="main", motif="dust")]),
    K(0.4, S(lt=(-16, 12, 0), lt_p=(0, -0.95, 0), ut=(-8, 12, 0), head=(-8, 0, 0), R=(0.0, -0.5, -0.65, 0.75),
             aim=(-0.35, -0.85, -0.4), feet=kneel("R")), ease="inout", hold=0.15,
      fx=[FX("burst", anchor="front", dist=3, size=1.6, count=14, dur=0.8, color="main", motif="dust")]),
    # she rises as the ash around her begins to glitter
    K(0.9, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.25, 0.1, -0.6, 0.55),
             aim=(0.02, 1, -0.05), feet=stand(0.55)), ease="inout", hold=0.3, tremble=0.8,
      fx=[FX("lift", anchor="feet", radius=30, count=34, dur=1.8, color="main"),
          FX("ring", anchor="root", radius=5, dur=2.6, width=0.5, air=True, color="second"),
          FX("aura", anchor="root", size=1.4, dur=1.8, color="main")]),
    K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.3, -0.1, -0.6, 0.6),
             aim=(0.02, 1, -0.05), feet=squat(0.8)), ease="inout", hold=0.15, tremble=1.4, mark="VFX_Windup"),
    # the spinning lift-off: the change, under a rain of stars
    K(0.5, S(lt=(6, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(-16, 0, 0), R=(0.35, 0.5, -0.4, 0.6),
             aim=(0.05, 1, 0.05), one_hand=True, L=(-0.45, 0.8, -0.2, 0.88), lw=(0, 0, 0), feet=air(0.4, 0.3),
             legs=STAR_AIR, air=True), spin=720, ease="inout", mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("hero", shape="rain", species="stars", anchor="root", dist=0, size=40, strike=0.3, dur=4.0,
             color="main", color2="second"),
          FX("cyclone", anchor="root", radius=10, height=16, dur=1.0, color="main"),
          FX("pillar", anchor="feet", radius=8, height=140, dur=1.0, color="main"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
          FX("shake", intensity=0.9, dur=0.5)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-18, 0, 0), R=(0.5, 0.5, -0.3, 0.75),
             aim=(0.2, 0.95, 0.0), one_hand=True, L=(-0.75, 0.45, -0.2, 0.9), lw=(0, 0, 0), feet=air(0.4, 0.2),
             legs=STAR_AIR, air=True), hold=0.35,
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="star")]),
    K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.6, -0.1, -0.35, 0.7),
              aim=(0.1, 1, -0.05), one_hand=True, L=(-0.7, 0.1, -0.35, 0.85), lw=(0, 0, 0), feet=stand(0.6)),
      ease="in", mark="Land", fx=[FX("ring", anchor="feet", radius=14, dur=0.6, width=1.6, color="main")]),
    # a hand offered in kindness
    K(0.4, S(lt=(-6, 10, 0), lt_p=(0, -0.45, 0), ut=(-4, 12, 0), head=(4, -6, 10), R=(0.6, -0.1, -0.35, 0.7),
             aim=(0.1, 1, -0.05), one_hand=True, L=(-0.15, -0.1, -1, 0.92), lw=(0, 0, -90),
             feet=lunge("L", 0.8)), ease="inout", hold=0.5,
      fx=[FX("burst", anchor="hand_l", size=1.8, count=16, dur=1.4, color="second", motif="star")]),
    # a deep curtsy
    K(0.45, S(lt=(-10, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(-18, 0, 0), R=(0.75, -0.5, -0.15, 0.9),
              aim=(0.45, -0.85, 0.15), one_hand=True, L=(-0.75, -0.55, -0.15, 0.95), lw=(0, 0, 0),
              feet=lunge("L", 0.55, w=0.2)), ease="inout", hold=0.6,
      fx=[FX("burst", anchor="feet", size=3.0, count=24, dur=1.8, color="main", motif="dust")]),
    # and back up into her ready stance
    K(0.4, READY, ease="inout", hold=0.5,
      fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=1.0, color="second", motif="star")]),
], notes="Kneeling at the hearth sweeping, rising as the ash glitters, a spinning lift-off under a rain of stars "
         "(swap), a hand offered in kindness, a deep curtsy, ready.")

KIT = Kit("Cinderella", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
