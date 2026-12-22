"""Cinderella (Fable, staff = her hearth broom, two-handed; one_hand=True frees the left hand for slippers and wands).

v5: every move is cut into a short stage 1 plus recasts and a Tail. Signature "Until Midnight": C turns Cinder into
the Belle of the Ball for 15 s (a clock face counts down over her head, the last 3 s ring twelve chimes; at midnight
the Midnight extra plays and she is Cinder again), and the glass slipper left where she changed brings the ball back
for 10 s when she steps onto it (SlipperStep extra). At the Ball, X and C play their Ball variants and the M1 chain
becomes Kick1-4 (form extras).

  M1   Hearth-broom sweeps that puff ash: a low floor sweep right to left, a backhand rising sweep, a push-broom
       thrust on a long lunge, and the finisher: a full-turn spinning sweep that flicks a blinding cloud of ash up.
       Ball (form extras Kick1-4): a pirouette into a front snap kick, a crouched spinning leg sweep, a high crescent
       kick, and a leaping double-spin kick.
  Z    Lentils in the Ashes: two short sweeps gather a pile, a big scoop flings it into a 25-stud cone (stage 1).
       Recast "Doves, Come Down!": she points the broom at the sky, the white doves dive, two pecking points. Tail:
       she leans on the broom.
  X    It Would Not Fit the Sisters: hopping on one foot she pulls the glass slipper off, a skater's spin, a side-arm
       fling with her left hand (stage 1). Recast "Squeeze!" (on hit): a mock hobble like the stepsisters as the
       slipper pinches. Tail: a laugh behind her hand. Ball variant: both slippers, forehand then backhand.
  C    You Shall Go to the Ball!: the broom raised like a wand on tiptoe, the sparkling flick down (the change) and a
       double pirouette in a glitter whirl (stage 1). Tail: a ta-da with the broom held high. Ball variant
       "Starburst": the broom swept round overhead in a twirl and its tip brought down in a 22-stud starburst.
  V    Twelve Strokes of the Palace Clock: the broom held up as the clock hand and swept round the dial, chimes one to
       six (stage 1). Recast "Midnight!": chimes seven to eleven and the twelfth stroke slammed into the floor. Tail:
       hands to her cheeks and a tiptoe run looking back over her shoulder.
  F    If the Slipper Fits: the broom raised as a herald's trumpet, six quick points as the slipper tries each foe,
       she sits and holds out her foot, draws the twin slipper from her pocket and holds it high, and rises in a
       double spin as a princess with the crown of stars, all under super armour. Tail: the regal pose.
  Awaken  Kind as She Was Beautiful: kneeling at the hearth sweeping, rising as the ash turns to glitter, a spinning
       lift-off (the change) under a rain of stars, a hand offered in kindness, a deep curtsy, and her ready stance.
"""
from powers_v4_lib import *  # noqa: F401,F403

SND = "cinderella/"


def snd(name, delay=0.0):
    return SFX(SND + name, delay=delay) if delay else SND + name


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
          snap=0.14, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("ash")],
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
          snap=0.13, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("ash")],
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
          ease="in", snap=0.18, hitstop=0.07, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("ash")],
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
          snap=0.18, hitstop=0.08, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("ash_blind")],
          fx=[FX("cone", anchor="front", dist=1, length=12, angle=60, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=6, size=3.2, count=30, dur=0.9, color="main", motif="smoke"),
              FX("burst", anchor="front", dist=8, size=2.0, count=16, dur=0.8, color="second", motif="dust")]),
        K(0.16, S(lt=(4, 8, 0), lt_p=(0, -0.35, 0), ut=(6, 10, 0), head=(-4, 0, 0), R=(0.2, 0.35, -0.85, 0.95),
                  aim=(0.1, 0.75, -0.6), feet=lunge("L", 1.1)), hold=0.1),
    ], notes="A spinning sweep round on her toes that flicks a blinding ash cloud up at the target."),
]


# =========================================================================================== Z: Lentils in the Ashes
# Stage 1: two short sweeps gather the pile, the scoop flings ash and lentils into a 25-stud cone. Recast "Doves, Come
# Down!": the broom points at the sky and the white doves dive on everyone the ash hit. Tail: she leans on the broom.
Z = Move(
    tap=Clip([
        # two short sweeps gathering the pile in front of her
        K(0.14, S(lt=(-14, -16, 0), lt_p=(0, -0.55, 0), ut=(-6, -14, 0), head=(10, 0, 0), R=(0.45, -0.4, -0.5, 0.7),
                  aim=(0.45, -0.85, -0.25), feet=wide(0.95)), ease="inout", sfx=[snd("ash")]),
        K(0.12, S(lt=(-16, 12, 0), lt_p=(0, -0.6, 0), ut=(-8, 14, 0), head=(10, 0, 0), R=(-0.05, -0.45, -0.7, 0.75),
                  aim=(-0.35, -0.85, -0.4), feet=wide(0.95)), ease="inout",
          fx=[FX("burst", anchor="front", dist=3, size=1.6, count=14, dur=0.6, color="main", motif="dust")]),
        # gather: down low, the broom slid under the pile
        K(0.18, S(lt=(-28, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.3, -0.55, -0.55, 0.75),
                  aim=(0.0, -0.6, -0.8), feet=squat(1.0)), ease="inout", label="gather", hold=0.1, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.5, color="main")]),
        # the big scoop: ash and lentils flung into a 25-stud cone
        K(0.12, S(lt=(6, 0, 0), lt_p=(0, -0.4, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.2, 0.4, -0.8, 0.92),
                 aim=(0.0, 0.72, -0.69), feet=lunge("L", 1.3)),
          ease="out", hitstop=0.1, hit=True, label="release", sfx=[snd("lentils")],
          fx=[FX("cone", anchor="front", dist=1, length=25, angle=70, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=10, size=4.5, count=40, dur=1.2, color="main", motif="smoke"),
              FX("burst", anchor="front", dist=14, size=2.6, count=24, dur=1.2, color="core", motif="rock",
                 delay=0.05),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.42, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.2, 0.4, -0.8, 0.92),
                  aim=(0.0, 0.75, -0.65), feet=lunge("L", 1.3)), hold=0.06),
        Cut("Doves, Come Down!", window=1.2,
            strike=strike("cone", knock="none", power=4, reach=25, angle=70),
            notes="She points the broom at the sky and the two white doves dive on everyone the ash hit: two pecks "
                  "each (three at the Ball), each picking one buff off. Skip it and the doves stay circling her "
                  "instead: the next debuff on her is picked off at once (the passive's dove)."),
        # the broom points at the sky: she calls the white doves
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-24, 0, 0), R=(0.4, 0.75, -0.25, 0.85),
                 aim=(0.1, 0.95, -0.25), one_hand=True, L=(0.2, 0.5, -0.7, 0.4), lw=(0, 0, 0), feet=tiptoe(0.6)),
          ease="inout", hold=0.08, sfx=[snd("coo")],
          fx=[FX("hero", shape="bird", species="dove", anchor="front", dist=14, size=10, strike=0.4, dur=2.0,
                 color="second", color2="accent"),
              FX("burst", anchor="tip", size=2.0, count=18, dur=1.0, color="second", motif="feather")]),
        # two pecking points: there, and there
        K(0.12, S(lt=(-10, 12, 0), lt_p=(0, -0.5, 0), ut=(-4, 14, 0), head=(6, -10, 0), R=(0.15, 0.05, -0.95, 0.95),
                  aim=(-0.2, -0.1, -1), feet=lunge("L", 1.15)),
          snap=0.12, hitstop=0.05, hit=True, sfx=[snd("peck")],
          fx=[FX("burst", anchor="front", dist=18, size=2.2, count=20, dur=0.6, color="second", motif="feather"),
              FX("ring", anchor="front", dist=18, radius=6, dur=0.4, width=1.0, color="accent")]),
        K(0.14, S(lt=(-10, -14, 0), lt_p=(0, -0.5, 0), ut=(-4, -16, 0), head=(6, 10, 0), R=(0.45, 0.0, -0.85, 0.95),
                  aim=(0.3, -0.1, -0.95), feet=lunge("L", 1.15)),
          snap=0.12, hitstop=0.05, hit=True, hold=0.06, sfx=[snd("peck")],
          fx=[FX("burst", anchor="front", dist=24, size=2.2, count=20, dur=0.6, color="second", motif="feather"),
              FX("ring", anchor="front", dist=24, radius=6, dur=0.4, width=1.0, color="accent")]),
        Tail("She leans on the planted broom, chin on her hands, watching the doves."),
        K(0.35, S(lt=(-6, 10, 8), lt_p=(0, -0.4, 0), ut=(-8, 8, 6), head=(6, -6, 12), R=(0.3, -0.05, -0.55, 0.5),
                  aim=(0.1, -0.95, -0.25), feet={"R": (0.3, 0.1, 0), "L": (-0.65, -0.15, 0)}), ease="inout",
          hold=0.45,
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.8, color="second", motif="feather")]),
    ], notes="Two short sweeps gather a pile, a scoop flings it into a 25-stud cone (stage 1); recast: the broom calls "
             "the doves, two pecking points; tail: she leans on the broom."),
    strike=strike("cone", knock="none", power=6, reach=25, angle=70),
    # hold: the whole flock circles her at 12 studs for up to 2 s, pecking anyone inside 4 times
    release_strike=strike("circle", knock="none", power=3, radius=12),
    hold_fx=[FX("ring", anchor="root", radius=12, dur=0.4, width=0.8, loop=True, color="second"),
             FX("burst", anchor="root", size=1.0, count=4, dur=0.4, loop=True, color="second", motif="feather")],
)

# =========================================================================================== X: It Would Not Fit the Sisters
# Stage 1: hopping she pulls the slipper off, a skater's spin and the side-arm fling. Recast "Squeeze!" (on hit): the
# mock stepsister hobble as the slipper pinches. Tail: a laugh behind her hand. Ball: both slippers.
X_BALL = Move(tap=Clip([
    # both slippers in her left hand, cocked back, up on her toes
    K(0.14, S(lt=(-2, 22, 0), lt_p=(0, -0.35, 0), ut=(2, 28, 0), head=(0, -28, 0), R=(0.6, 0.25, -0.3, 0.7),
              aim=(0.3, 0.9, -0.1), one_hand=True, L=(-0.8, 0.3, 0.5, 0.9), lw=(0, 0, 0), feet=tiptoe(0.6)),
      ease="inout", fx=[FX("charge", anchor="hand_l", size=1.8, dur=0.4, color="main")]),
    # the first: a forehand side-arm fling
    K(0.08, S(lt=(-10, -20, 0), lt_p=(0, -0.5, 0), ut=(-6, -24, 0), head=(4, 20, 0), R=(0.65, 0.1, 0.2, 0.75),
              aim=(0.3, 0.9, 0.2), one_hand=True, L=(0.1, 0.05, -1, 1), lw=(0, 0, -30), feet=lunge("L", 1.2)),
      snap=0.15, hitstop=0.06, hit=True, mark="Release", sfx=[snd("slipper")],
      fx=[FX("projectile", anchor="hand_l", size=3.2, range=40, speed=170, trail=True, impact=True, color="main"),
          FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.5, color="core", motif="star")]),
    # the hand swings on across her body for the second...
    K(0.12, S(lt=(-8, -34, 0), lt_p=(0, -0.5, 0), ut=(-4, -40, 0), head=(4, 36, 0), R=(0.6, 0.15, 0.25, 0.75),
              aim=(0.3, 0.9, 0.2), one_hand=True, L=(0.55, 0.3, -0.2, 0.7), lw=(0, 0, 90), feet=lunge("L", 1.2)),
      ease="inout"),
    # ...and the backhand flick, 0.2 s after the first
    K(0.08, S(lt=(-10, 14, 0), lt_p=(0, -0.5, 0), ut=(-4, 20, 0), head=(4, -16, 0), R=(0.6, 0.2, 0.1, 0.75),
              aim=(0.3, 0.9, 0.1), one_hand=True, L=(-0.35, 0.15, -0.95, 1), lw=(0, 0, 90), feet=lunge("L", 1.25)),
      snap=0.15, hitstop=0.08, hit=True, payoff=True, sfx=[snd("slipper")],
      fx=[FX("projectile", anchor="hand_l", size=3.2, range=40, speed=170, trail=True, impact=True, color="second"),
          FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="core", motif="star")]),
    K(0.14, S(lt=(-8, 12, 0), lt_p=(0, -0.48, 0), ut=(-2, 18, 0), head=(4, -14, 0), R=(0.6, 0.2, 0.1, 0.75),
              aim=(0.3, 0.9, 0.1), one_hand=True, L=(-0.4, 0.1, -0.9, 0.95), lw=(0, 0, 90), feet=lunge("L", 1.2)),
      hold=0.08),
    Tail("She blows a kiss after them and sweeps back into her ready stance."),
    K(0.26, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.6, 0.1, -0.3, 0.7),
              aim=(0.2, 0.95, -0.1), one_hand=True, L=(-0.1, 0.55, -0.6, 0.55), lw=(0, 0, 0), feet=tiptoe(0.6)),
      ease="inout", hold=0.15,
      fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=1.0, color="second", motif="star")]),
    K(0.3, READY, ease="inout", hold=0.2),
], notes="Ball: both glass slippers, a forehand side-arm fling and a backhand flick 0.2 s apart; tail: a blown kiss."),
    strike=strike("point", knock="back", power=6, radius=8, centre=40))

X = Move(
    tap=Clip([
        # hopping on one foot, she tugs the glass slipper off her raised foot
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.3, 0), ut=(-12, 10, 0), head=(16, 0, 0), R=(0.65, 0.3, -0.1, 0.75),
                  aim=(0.3, 0.9, 0.1), one_hand=True, L=(0.2, -0.75, -0.45, 0.85), lw=(0, 0, 0),
                  feet=one_leg("L", 1.0), legs=knee_lift("R", 100, -90)), ease="inout"),
        K(0.12, S(lt=(-12, 0, -6), lt_p=(0, 0.3, 0), ut=(-10, 10, 0), head=(14, 0, 0), R=(0.7, 0.35, -0.1, 0.75),
                  aim=(0.35, 0.9, 0.1), one_hand=True, L=(0.2, -0.7, -0.5, 0.8), lw=(0, 0, 0),
                  feet=one_leg("L", 1.0), legs=knee_lift("R", 100, -90)), ease="inout", tremble=1.0,
          fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.5, color="main", motif="shard")]),
        # gather: the slipper cocked back in her left hand, body coiled
        K(0.16, S(lt=(-4, 20, 0), lt_p=(0, -0.45, 0), ut=(0, 26, 0), head=(0, -26, 0), R=(0.6, 0.2, -0.3, 0.7),
                  aim=(0.3, 0.9, -0.1), one_hand=True, L=(-0.75, 0.2, 0.55, 0.9), lw=(0, 0, 0), feet=wide(0.9)),
          ease="inout", label="gather", hold=0.08, tremble=1.2,
          fx=[FX("charge", anchor="hand_l", size=1.8, dur=0.5, color="main")]),
        # a skater's spin on her toes
        K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.3, 0.35, -0.5, 0.55), aim=(0.1, 1, 0),
                  one_hand=True, L=(-0.3, 0.1, -0.5, 0.5), lw=(0, 0, 0), feet=tiptoe(0.45)), spin=360, ease="inout",
          label="release",
          fx=[FX("cyclone", anchor="root", radius=8, height=10, dur=0.5, color="main")]),
        K(0.1, S(lt=(-4, 26, 0), lt_p=(0, -0.45, 0), ut=(0, 30, 0), head=(0, -30, 0), R=(0.6, 0.2, -0.3, 0.7),
                 aim=(0.3, 0.9, -0.1), one_hand=True, L=(-0.8, 0.1, 0.45, 0.95), lw=(0, 0, 0), feet=wide(0.95)),
          ease="inout"),
        # and the side-arm fling with her left
        K(0.08, S(lt=(-12, -22, 0), lt_p=(0, -0.55, 0), ut=(-6, -26, 0), head=(4, 22, 0), R=(0.65, 0.1, 0.2, 0.75),
                  aim=(0.3, 0.9, 0.2), one_hand=True, L=(0.1, 0.05, -1, 1), lw=(0, 0, -30), feet=lunge("L", 1.3)),
          snap=0.15, hitstop=0.08, hit=True, mark="Release", sfx=[snd("slipper")],
          fx=[FX("projectile", anchor="hand_l", size=3.2, range=40, speed=170, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="core", motif="star")]),
        K(0.12, S(lt=(-10, -20, 0), lt_p=(0, -0.5, 0), ut=(-4, -22, 0), head=(4, 20, 0), R=(0.65, 0.1, 0.2, 0.75),
                  aim=(0.3, 0.9, 0.2), one_hand=True, L=(0.15, -0.05, -0.95, 0.95), lw=(0, 0, -30),
                  feet=lunge("L", 1.25)), hold=0.08),
        Cut("Squeeze!", window=1.2, on_hit=True,
            strike=strike("point", knock="none", power=4, radius=6, centre=40),
            notes="Only if the slipper snapped onto a foot: she mimes the stepsisters' hobble and the slipper "
                  "pinches (tier 1): 0.3 s more stun and 1 s more hobbling. Or skip it and follow up straight away."),
        # the mock hobble: limping like a stepsister with a pinched foot (the slipper squeezes)
        K(0.2, S(lt=(-6, 0, 12), lt_p=(0, -0.45, 0), ut=(-4, 0, -6), head=(0, 0, -10), R=(0.7, 0.1, -0.2, 0.8),
                 aim=(0.35, 0.9, 0.0), one_hand=True, L=(-0.8, 0.1, -0.3, 0.9), lw=(0, 0, 0),
                 feet={"R": (0.6, -0.2, 0.0), "L": (-0.55, 0.15, 0.3, 30)}), ease="inout",
          hitstop=0.06, hit=True, payoff=True, mark="Release", sfx=[snd("squeeze")],
          fx=[FX("burst", anchor="front", dist=40, size=1.8, count=16, dur=0.6, color="core", motif="shard"),
              FX("ring", anchor="front", dist=40, radius=4, dur=0.4, width=0.8, color="main")]),
        K(0.2, S(lt=(-6, 0, -12), lt_p=(0, -0.35, 0), ut=(-4, 0, 6), head=(0, 0, 10), R=(0.8, 0.2, -0.2, 0.85),
                 aim=(0.35, 0.9, 0.0), one_hand=True, L=(-0.7, 0.3, -0.3, 0.85), lw=(0, 0, 0),
                 feet={"R": (0.55, 0.1, 0.0), "L": (-0.55, -0.3, 0.3, 30)}), ease="inout", hold=0.04),
        Tail("A laugh behind her hand."),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-16, 0, 6), R=(0.6, 0.05, -0.35, 0.65),
                  aim=(0.2, 0.95, -0.1), one_hand=True, L=(0.3, 0.55, -0.7, 0.4), lw=(0, 0, 0), feet=stand(0.6)),
          ease="inout", hold=0.4, tremble=1.0,
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=1.0, color="core", motif="star")]),
    ], notes="Hops on one foot tugging the slipper off, a skater's spin, a side-arm fling with her left (stage 1); "
             "recast on hit: the mock stepsister hobble as it pinches; tail: a laugh behind her hand."),
    strike=strike("point", knock="back", power=6, radius=8, centre=40),
    # hold: tossed high to a mark up to 45 studs, it shatters in a 12-stud crystal splash that hobbles everyone 1.5 s
    release_strike=strike("circle", knock="none", power=6, radius=12, centre=45),
    selector="form", tap_variant="Cinder", variants={"Ball": X_BALL},
    hold_fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=0.8, count=4, dur=0.4, loop=True, color="core", motif="star")],
)

# =========================================================================================== C: You Shall Go to the Ball!
# Stage 1: the wand raised, the flick (the change: Belle of the Ball) and the double pirouette. Tail: ta-da. At the
# Ball, tapping C spends 3 s of her clock on the "Starburst" variant instead.
C_BALL = Move(tap=Clip([
    # crouched low, the broom swept down behind her
    K(0.14, S(lt=(-20, 10, 0), lt_p=(0, -0.75, 0), ut=(-8, 14, 0), head=(10, -6, 0), R=(0.55, -0.5, 0.3, 0.85),
              aim=(0.4, -0.6, 0.6), one_hand=True, L=(-0.6, -0.3, -0.4, 0.8), lw=(0, 0, 0), feet=squat(0.95)),
      ease="inout", fx=[FX("charge", anchor="tip", size=2.2, dur=0.4, color="main")]),
    # up onto her toes in a twirl, the broom swept round over her head
    K(0.26, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.2, 0.85, -0.1, 0.9),
              aim=(0.0, 0.4, -0.9), one_hand=True, L=(-0.8, 0.3, -0.1, 0.9), lw=(0, 0, 0), feet=tiptoe(0.5)),
      spin=360, ease="inout",
      fx=[FX("slash", anchor="root", radius=8, arc=360, tilt=10, spin=1, width=1.0, dur=0.3, air=True,
             color="main")]),
    # the tip brought down to the floor: a starburst 22 studs wide
    K(0.08, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.3, -0.3, -0.75, 0.95),
              aim=(0.0, -0.8, -0.6), one_hand=True, L=(-0.85, 0.45, 0.2, 0.95), lw=(0, 0, 0), feet=lunge("L", 1.2)),
      snap=0.18, hitstop=0.12, hit=True, sfx=[snd("starburst")],
      fx=[FX("ring", anchor="feet", radius=22, dur=0.7, width=2.6, count=2, color="main"),
          FX("burst", anchor="root", size=5.0, count=44, dur=1.2, color="second", motif="star"),
          FX("flash", intensity=0.35, dur=0.2, color="core"),
          FX("shake", intensity=0.45, dur=0.25)]),
    K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.66, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.3, -0.3, -0.75, 0.95),
              aim=(0.0, -0.8, -0.6), one_hand=True, L=(-0.85, 0.45, 0.2, 0.95), lw=(0, 0, 0), feet=lunge("L", 1.2)),
      hold=0.08),
    Tail("She straightens and fans herself with her free hand."),
    K(0.3, S(lt=(6, -8, 0), lt_p=(0, -0.3, 0), ut=(8, -10, 0), head=(-6, 12, 0), R=(0.55, -0.05, -0.4, 0.65),
             aim=(0.1, 1, -0.1), one_hand=True, L=(-0.15, 0.55, -0.45, 0.4), lw=(0, 0, 60), feet=stand(0.55)),
      ease="inout", hold=0.15, tremble=0.8),
    K(0.3, READY, ease="inout", hold=0.15),
], notes="Ball: a twirl with the broom swept round overhead, its tip brought down in a 22-stud starburst; tail: she "
         "fans herself."),
    strike=strike("circle", knock="back", power=14, radius=22))

C = Move(
    tap=Clip([
        # the broom raised like a wand, up on her toes: the 0.5 s wand-flick tell
        K(0.22, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-18, 0, 0), R=(0.35, 0.82, -0.25, 0.85),
                  aim=(0.1, 0.6, -0.8), one_hand=True, L=(-0.75, 0.2, -0.3, 0.9), lw=(0, 0, 0), feet=tiptoe(0.55)),
          ease="inout", label="gather", hold=0.12, tremble=1.0, sfx=[snd("wand")],
          fx=[FX("charge", anchor="tip", size=3.0, dur=0.5, color="main"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.8, color="second", motif="star")]),
        # the sparkling flick down: the change
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.25, -0.1, -0.95, 1),
                 aim=(0.1, -0.5, -0.85), one_hand=True, L=(-0.85, 0.35, 0.1, 0.95), lw=(0, 0, 0),
                 feet=lunge("L", 1.2)),
          snap=0.2, hitstop=0.12, hit=True, label="release", mark=["ModelSwap", "VFX_Transform"],
          sfx=[snd("ball_begin")],
          fx=[FX("flash", intensity=0.5, dur=0.25, color="core"),
              FX("ring", anchor="feet", radius=16, dur=0.7, width=2.6, count=2, color="main"),
              FX("burst", anchor="root", size=5.0, count=45, dur=1.2, color="main", motif="star"),
              FX("burst", anchor="feet", size=3.0, count=30, dur=1.4, color="second", motif="dust"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # a double pirouette inside a whirl of glitter
        K(0.45, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.3, 0.4, -0.45, 0.6),
                  aim=(0.05, 1, 0.0), one_hand=True, L=(-0.3, 0.85, -0.1, 0.85), lw=(0, 0, 0), feet=tiptoe(0.45)),
          spin=720, ease="inout",
          fx=[FX("cyclone", anchor="root", radius=9, height=14, dur=0.8, color="main"),
              FX("burst", anchor="root", size=3.4, count=36, dur=1.4, color="second", motif="star", delay=0.2)]),
        Tail("Ta-da: the broom held high, a toe pointed."),
        K(0.25, S(lt=(10, -10, 0), lt_p=(0, -0.3, 0), ut=(12, -12, 0), head=(-16, 10, 0), R=(0.5, 0.8, -0.1, 0.9),
                  aim=(0.25, 0.9, -0.3), one_hand=True, L=(-0.85, 0.25, -0.2, 0.95), lw=(0, 0, 0),
                  feet={"R": (0.4, 0.1, 0), "L": (-0.55, -0.6, 0.0, -20)}), snap=0.12, hold=0.45,
          fx=[FX("burst", anchor="tip", size=2.6, count=26, dur=1.4, color="main", motif="star"),
              FX("zone", anchor="feet", radius=16, dur=2.0, color="main")]),
    ], notes="The broom raised like a wand, the sparkling flick down (swap) and a double pirouette in glitter "
             "(stage 1); tail: ta-da."),
    strike=strike("circle", knock="back", power=10, radius=16),
    # hold: Bring Me a Pumpkin: the golden coach carries her 45 studs (60 at the Ball), then pops back into a pumpkin
    # that bursts in 8 studs
    release_strike=strike("circle", knock="back", power=6, radius=8),
    release_motion=dash("VFX_Transform", "TailStart", 45),
    selector="form", tap_variant="Cinder", variants={"Ball": C_BALL},
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.0, count=5, dur=0.4, loop=True, color="second", motif="star")],
)

# =========================================================================================== V: Twelve Strokes of the Palace Clock
# Stage 1: the broom held up as the clock hand at twelve, swept round chime by chime to six. Recast "Midnight!":
# seven to eleven and the twelfth stroke slammed into the floor. Tail: hands to her cheeks, a tiptoe run.
def _chime(i, dt, **kw):
    return K(dt, _clock(30 * i), ease="inout", hit=True, label=("release" if i == 1 else None), sfx=[snd("chime")],
             fx=[FX("ring", anchor="feet", radius=10 + 2.5 * i, dur=0.45, width=1.0, color="main"),
                 FX("burst", anchor="tip", size=1.2, count=10, dur=0.4, color="second", motif="shard")], **kw)


V = Move(
    tap=Clip([
        # the broom held straight up: the clock hand at twelve, as the clock face towers over the field
        K(0.3, _clock(0, lt_p=(0, -0.3, 0), head=(-10, 0, 0)), ease="inout", label="gather", hold=0.1, tremble=1.0,
          fx=[FX("hero", shape="emblem", species="clock", anchor="front", dist=20, size=48, strike=2.2, dur=4.0,
                 color="main", color2="second"),
              FX("zone", anchor="root", radius=40, dur=3.0, runes=True, color="second"),
              FX("darken", intensity=0.4, dur=4.0)]),
    ] + [_chime(i, 0.14) for i in range(1, 6)] + [_chime(6, 0.14, hold=0.1)] + [
        Cut("Midnight!", window=1.5, reoffer=2.0,
            strike=strike("circle", knock="down", power=12, radius=40),
            notes="She sweeps the hand on through seven to eleven and slams the twelfth stroke into the floor now: "
                  "everyone still inside 40 studs is knocked down 0.8 s (tier 4) and enemy summons turn into "
                  "pumpkins, mice or lizards for 4 s. Untouched, the clock strikes on by itself over the 2.4 s (the "
                  "recast stays offered until the twelfth), so the recast trades chime hits for catching them before they leave the circle."),
    ] + [_chime(i, 0.12) for i in range(7, 12)] + [
        # the twelfth stroke: back to twelve, then slammed down into the floor with both hands
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.25, 0.7, -0.4, 0.85),
                  aim=(0.05, 0.95, 0.25), feet=tiptoe(0.6)), ease="inout"),
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.2, -0.45, -0.85, 0.95),
                 aim=(0.0, -0.75, -0.65), feet=lunge("L", 1.4)),
          ease="in", snap=0.15, hitstop=0.22, hit=True, payoff=True, mark="VFX_Impact", sfx=[snd("twelve")],
          fx=[FX("ring", anchor="root", radius=40, dur=1.0, width=4.0, count=3, color="main"),
              FX("pillar", anchor="front", dist=3, radius=6, height=90, dur=0.8, color="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.4, color="second", motif="shard"),
              FX("flash", intensity=0.45, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.2, -0.45, -0.8, 0.95),
                  aim=(0.0, -0.75, -0.65), feet=lunge("L", 1.35)), hold=0.04),
        Tail("Midnight! Hands to her cheeks, then a tiptoe run looking back over her shoulder."),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(-0.3, 0.6, -0.7, 0.4),
                  aim=(0.1, 0.95, 0.2), one_hand=True, L=(0.3, 0.6, -0.7, 0.4), lw=(0, 0, 0), feet=stand(0.55)),
          ease="inout", hold=0.25, tremble=1.2,
          fx=[FX("burst", anchor="root", size=3.0, count=26, dur=1.6, color="main", motif="star")]),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 30, 0), head=(0, 50, 0), R=(0.6, -0.2, 0.3, 0.75),
                  aim=(0.3, 0.9, 0.2), one_hand=True, L=(-0.3, -0.3, -0.7, 0.6), lw=(0, 0, 0),
                  feet={"R": (0.35, 0.4, 0.3, -30), "L": (-0.35, -0.5, 0.0, -20)}), ease="inout"),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.1, 0), ut=(-4, 34, 0), head=(0, 54, 0), R=(0.6, -0.1, 0.35, 0.75),
                  aim=(0.3, 0.9, 0.25), one_hand=True, L=(-0.5, -0.4, 0.3, 0.7), lw=(0, 0, 0),
                  feet={"R": (0.35, -0.5, 0.0, -20), "L": (-0.35, 0.4, 0.3, -30)}), ease="inout", hold=0.25,
          fx=[FX("burst", anchor="feet", size=2.0, count=16, dur=1.2, color="second", motif="shard")]),
    ], notes="The broom as the clock hand, swept round the dial chime by chime to six (stage 1); recast: seven to "
             "eleven and the twelfth slammed into the floor; tail: hands to her cheeks, a tiptoe run looking back."),
    # stage 1: the chimes, light crystal ripples
    strike=strike("circle", knock="none", power=2, radius=40),
    # hold: Stop the Clock at 11:59: the clock over her, its hands sweeping a 20-stud circle round her twice
    release_strike=strike("circle", knock="back", power=6, radius=20),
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
                     snap=0.12, hitstop=0.05, hit=True, sfx=[snd("nope")],
                     fx=[FX("burst", anchor="front", dist=_d, size=2.4, count=22, dur=0.6, color="second",
                            motif="shard"),
                         FX("ring", anchor="front", dist=_d, radius=6, dur=0.4, width=1.0, color="accent")]))
F = Move(
    tap=Clip([
        # the broom raised as a herald's trumpet: the fanfare
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(-0.15, 0.45, -0.8, 0.38),
                 aim=(0.05, 0.3, -1), feet=lunge("L", 0.9)), ease="inout", hold=0.4, tremble=1.4,
          mark="SuperArmorStart", sfx=[snd("trumpet")],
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
          spin=720, ease="inout", hitstop=0.28, hit=True, payoff=True,
          mark=["ModelSwap", "VFX_Ultimate", "SuperArmorEnd@+0.28"], sfx=[snd("fits")],
          fx=[FX("hero", shape="emblem", species="crown", anchor="root", dist=0, size=26, strike=0.5, dur=4.2,
                 color="accent", color2="main"),
              FX("cyclone", anchor="root", radius=12, height=16, dur=1.0, color="main"),
              FX("ring", anchor="feet", radius=50, dur=1.1, width=5.0, count=3, color="main"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="main"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.6, color="accent", motif="star"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.0, dur=0.6)]),
        Tail("The regal pose: the broom held upright like a sceptre, the other hand raised."),
        K(0.35, S(lt=(8, -10, 0), lt_p=(0, -0.3, 0), ut=(10, -10, 0), head=(-14, 10, 0), R=(0.6, -0.1, -0.5, 0.6),
                  aim=(0.05, 1, -0.1), one_hand=True, L=(-0.75, 0.4, -0.3, 0.9), lw=(0, 0, 0),
                  feet={"R": (0.4, 0.1, 0), "L": (-0.5, -0.55, 0.0, -20)}), snap=0.1, hold=0.6,
          fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
              FX("burst", anchor="root", size=4.0, count=34, dur=2.0, color="accent", motif="star"),
              FX("zone", anchor="feet", radius=20, dur=2.4, color="main")]),
    ], notes="The broom as a herald's trumpet, six quick points as the slipper tries each foe, she sits and holds out "
             "her foot, draws the twin slipper and holds it high, rises in a double spin crowned (swap), all under "
             "super armour; tail: the regal pose."),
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
      sfx=[snd("ball_begin")],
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



# =========================================================================================== v5 extras
# The Ball M1 chain (form: played while she is the Belle of the Ball or the Princess): four crystal-heeled spin kicks
# at 12 studs, each a burst of silver sparkle. The broom is held up and back out of the way in her right hand.
_SPARKLE = [FX("burst", anchor="feet", size=1.6, count=16, dur=0.5, color="second", motif="star")]

KICK1 = Extra("Kick1", Clip([
    # a quick pirouette on her toes...
    K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.45, 0.45, 0.2, 0.7),
              aim=(0.2, 0.95, 0.2), one_hand=True, L=(-0.3, 0.1, -0.45, 0.5), lw=(0, 0, 0), feet=tiptoe(0.45)),
      spin=360, ease="inout"),
    # ...into a front snap kick with the right heel
    K(0.08, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.55, 0.4, 0.25, 0.75),
              aim=(0.2, 0.95, 0.2), one_hand=True, L=(-0.75, 0.15, -0.1, 0.9), lw=(0, 0, 0), feet=one_leg("L", 1.0),
              legs=knee_lift("R", hip=85, knee=-8)),
      snap=0.16, hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[snd("kick")], fx=_SPARKLE),
    K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(4, 0, 0), head=(2, 0, 0), R=(0.55, 0.35, 0.2, 0.75),
              aim=(0.2, 0.95, 0.2), one_hand=True, L=(-0.7, 0.05, -0.2, 0.85), lw=(0, 0, 0), feet=lunge("R", 1.0)),
      ease="inout", hold=0.08),
], notes="Ball M1 1: a quick pirouette into a front snap kick."),
    role="form", strike=strike("line", knock="back", power=2, reach=12, width=5))

KICK2 = Extra("Kick2", Clip([
    # down low on her right leg...
    K(0.1, S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.6, 0.3, 0.3, 0.75),
             aim=(0.25, 0.9, 0.3), one_hand=True, L=(-0.55, -0.4, -0.3, 0.8), lw=(0, 0, 0), feet=squat(0.9))),
    # ...and a spinning sweep with the left leg straight out low along the floor
    K(0.24, S(lt=(-12, 0, 10), lt_p=(0, -0.3, 0), ut=(-8, 0, 6), head=(10, 0, -6), R=(0.65, 0.3, 0.3, 0.75),
              aim=(0.25, 0.9, 0.3), one_hand=True, L=(-0.5, -0.55, -0.1, 0.8), lw=(0, 0, 0), feet=one_leg("R", 1.0),
              legs=knee_lift("L", hip=68, knee=-5)), spin=-360, ease="inout",
      hitstop=0.06, hit=(-0.08, 0.04), mark="ComboWindow@+0.1", sfx=[snd("kick", -0.08)],
      fx=[FX("slash", anchor="feet", radius=10, arc=360, tilt=0, spin=-1, width=1.0, dur=0.28, color="second",
             delay=-0.16)] + _SPARKLE),
    K(0.18, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.6, 0.3, 0.3, 0.75),
              aim=(0.25, 0.9, 0.3), one_hand=True, L=(-0.6, -0.35, -0.3, 0.8), lw=(0, 0, 0), feet=wide(1.0)),
      ease="inout", hold=0.08),
], notes="Ball M1 2: down low, a spinning sweep with the left leg straight out along the floor."),
    role="form", strike=strike("circle", knock="back", power=2, radius=12))

KICK3 = Extra("Kick3", Clip([
    # leaning back, the right leg swung up in a high crescent...
    K(0.14, S(lt=(-4, -12, 0), lt_p=(0, -0.2, 0), ut=(2, -16, 0), head=(0, 16, 0), R=(0.55, 0.35, 0.3, 0.75),
              aim=(0.25, 0.9, 0.3), one_hand=True, L=(-0.8, 0.2, 0.0, 0.9), lw=(0, 0, 0), feet=wide(0.8)),
      ease="inout"),
    K(0.1, S(lt=(16, 24, 0), lt_p=(0, -0.15, 0), ut=(8, 18, 0), head=(4, -20, 0), R=(0.6, 0.4, 0.3, 0.8),
             aim=(0.25, 0.9, 0.3), one_hand=True, L=(-0.85, 0.35, 0.1, 0.95), lw=(0, 0, 0), feet=one_leg("L", 1.0),
             legs=knee_lift("R", hip=115, knee=-6)),
      snap=0.16, hitstop=0.07, hit=True, mark="ComboWindow@+0.1", sfx=[snd("kick")],
      fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=80, spin=1, width=0.9, dur=0.22, color="second")]
         + _SPARKLE),
    # ...and the heel brought down beside her
    K(0.18, S(lt=(-8, 10, 0), lt_p=(0, -0.45, 0), ut=(-2, 8, 0), head=(6, -8, 0), R=(0.55, 0.35, 0.25, 0.75),
              aim=(0.25, 0.9, 0.3), one_hand=True, L=(-0.7, 0.1, -0.2, 0.85), lw=(0, 0, 0), feet=wide(0.9)),
      ease="inout", hold=0.08),
], notes="Ball M1 3: leaning back, a high crescent kick with the right leg."),
    role="form", strike=strike("cone", knock="back", power=2, reach=12, angle=70))

KICK4 = Extra("Kick4", Clip([
    # a little crouch...
    K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.72, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.5, 0.35, 0.2, 0.75),
              aim=(0.2, 0.95, 0.2), one_hand=True, L=(-0.6, -0.3, -0.2, 0.8), lw=(0, 0, 0), feet=squat(0.85)),
      ease="inout", mark="VFX_Hop"),
    # ...up into a leaping double spin, legs scissored
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, 2.0, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.4, 0.5, 0.2, 0.7),
             aim=(0.15, 0.95, 0.2), one_hand=True, L=(-0.45, 0.4, -0.2, 0.7), lw=(0, 0, 0), feet=air(0.6, 0.4),
             legs=STAR_AIR, air=True), spin=720, ease="inout",
      fx=[FX("cyclone", anchor="root", radius=7, height=10, dur=0.5, air=True, color="second")]),
    # ...the right heel lashing out as she comes down
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, 0.6, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.55, 0.4, 0.25, 0.75),
             aim=(0.2, 0.95, 0.2), one_hand=True, L=(-0.8, 0.2, -0.1, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.6),
             legs=knee_lift("R", hip=90, knee=-6), air=True), snap=0.16, hitstop=0.1, hit=True,
      mark="ComboWindow@+0.1", sfx=[snd("kick")],
      fx=[FX("burst", anchor="front", dist=6, size=3.0, count=30, dur=0.8, color="second", motif="star"),
          FX("ring", anchor="front", dist=6, radius=6, dur=0.4, width=1.2, color="core"),
          FX("shake", intensity=0.3, dur=0.2)]),
    K(0.14, S(lt=(-12, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.55, 0.35, 0.2, 0.75),
              aim=(0.2, 0.95, 0.2), one_hand=True, L=(-0.75, 0.2, -0.2, 0.85), lw=(0, 0, 0), feet=lunge("R", 1.1)),
      ease="in", mark="Land", fx=[FX("ring", anchor="feet", radius=8, dur=0.4, width=1.0, color="second")]),
    K(0.16, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.55, 0.35, 0.2, 0.75),
              aim=(0.2, 0.95, 0.2), one_hand=True, L=(-0.7, 0.15, -0.25, 0.85), lw=(0, 0, 0), feet=lunge("R", 1.05)),
      hold=0.1),
], notes="Ball M1 4: a crouch and a leaping double spin, the right heel lashing out as she comes down (pushes 8)."),
    role="form", strike=strike("line", knock="back", power=8, reach=12, width=6), motion=leap("VFX_Hop", "Land", 4, 3))

# Signature outcome: midnight. The twelfth chime of her own clock bursts in a 20-stud crystal ring (knockback 12) and
# the gown falls back to rags.
MIDNIGHT = Extra("Midnight", Clip([
    # the twelfth chime: she freezes, hands to her cheeks
    K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(-0.3, 0.6, -0.7, 0.4),
              aim=(0.1, 0.95, 0.2), one_hand=True, L=(0.3, 0.6, -0.7, 0.4), lw=(0, 0, 0), feet=tiptoe(0.55)),
      snap=0.12, hold=0.2, tremble=1.2, sfx=[snd("midnight")]),
    # the crystal ring bursts and she sinks back down into her rags
    K(0.2, S(lt=(-22, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.35, -0.4, -0.4, 0.6),
             aim=(0.15, -0.9, -0.3), one_hand=True, L=(-0.3, -0.6, -0.3, 0.6), lw=(0, 0, 0), feet=squat(0.8)),
      ease="in", hitstop=0.1, hit=True, mark=["ModelSwap", "VFX_Midnight"],
      fx=[FX("ring", anchor="feet", radius=20, dur=0.7, width=2.4, count=2, color="core"),
          FX("burst", anchor="root", size=4.0, count=36, dur=1.0, color="core", motif="shard"),
          FX("burst", anchor="feet", size=2.6, count=24, dur=1.4, color="main", motif="smoke")]),
    # she looks down at her rags and brushes the ash off her skirt
    K(0.26, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.6, -0.1, -0.35, 0.7),
              aim=(0.1, 1, -0.05), one_hand=True, L=(-0.25, -0.75, -0.3, 0.75), lw=(0, 0, 0), feet=stand(0.65)),
      ease="inout"),
    K(0.18, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(28, 0, 0), R=(0.6, -0.1, -0.35, 0.7),
              aim=(0.1, 1, -0.05), one_hand=True, L=(0.1, -0.7, -0.35, 0.75), lw=(0, 0, 0), feet=stand(0.65)),
      ease="inout", hold=0.15,
      fx=[FX("burst", anchor="root", size=1.4, count=12, dur=0.8, color="main", motif="dust")]),
    K(0.3, READY, ease="inout", hold=0.2),
], notes="Signature: midnight; hands to her cheeks, a 20-stud crystal ring bursts and she sinks back into her rags "
         "(ModelSwap), brushes the ash off her skirt, ready."),
    role="outcome", strike=strike("circle", knock="back", power=12, radius=20))

# Signature outcome: she steps onto the glass slipper she left behind and the ball starts again for 10 s.
SLIPPER_STEP = Extra("SlipperStep", Clip([
    # she spots her slipper and points her toe at it
    K(0.2, S(lt=(-12, 0, 0), lt_p=(0, -0.35, 0), ut=(-8, 0, 0), head=(24, 0, 0), R=(0.6, -0.1, -0.35, 0.7),
             aim=(0.1, 1, -0.05), one_hand=True, L=(-0.55, -0.35, -0.2, 0.6), lw=(0, 0, 0), feet=one_leg("L", 1.0),
             legs=knee_lift("R", hip=35, knee=-20)), ease="inout", hold=0.1),
    # steps in, and twirls as the gown sweeps back over her
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.3, 0.4, -0.45, 0.6),
             aim=(0.05, 1, 0.0), one_hand=True, L=(-0.85, 0.35, -0.1, 0.9), lw=(0, 0, 0), feet=tiptoe(0.45)),
      spin=360, ease="inout", mark=["ModelSwap", "VFX_Transform"], sfx=[snd("ball_begin")],
      fx=[FX("cyclone", anchor="root", radius=7, height=12, dur=0.7, color="main"),
          FX("burst", anchor="feet", size=3.0, count=30, dur=1.2, color="second", motif="star"),
          FX("ring", anchor="feet", radius=8, dur=0.5, width=1.2, color="core")]),
    # a little curtsy
    K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.65, 0), ut=(-6, 0, 0), head=(-14, 0, 0), R=(0.75, -0.45, -0.15, 0.9),
             aim=(0.45, -0.85, 0.15), one_hand=True, L=(-0.7, -0.5, -0.15, 0.9), lw=(0, 0, 0),
             feet=lunge("L", 0.55, w=0.2)), ease="inout", hold=0.25),
    K(0.3, READY, ease="inout", hold=0.15),
], notes="Signature: she points her toe at the glass slipper she left, steps in with a twirl as the gown sweeps back "
         "(ModelSwap) and curtsies."), role="outcome")

KIT = Kit("Cinderella", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[KICK1, KICK2, KICK3, KICK4, MIDNIGHT, SLIPPER_STEP])
