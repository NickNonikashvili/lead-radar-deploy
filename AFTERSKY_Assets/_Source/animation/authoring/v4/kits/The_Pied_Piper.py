"""The Pied Piper (Fable, a long piper's pipe): The Unpaid Fee.

The stranger in pied clothes who plays Hamelin to ruin: he never stops dancing. Every clip is a step from a jig, a
march or a courtly bow, with the long pipe held steeply down from his lips whenever he plays.
  M1   four dance steps (6 to 14 studs): a conductor's downbeat with a stamp, a jig kick with the pipe raised
       overhead, a skipping spin that sweeps the pipe out flat, and a shrill note blown from tiptoe (a 25-stud dart).
  Z    Three Shrill Notes: pipes two notes swaying left and right, arches back for breath, then blows the shrill
       third note on tiptoe, pipe raised level (70 studs); skips backward beckoning as the rats drag the target in, and bows.
  X    The Children Followed, Skipping: a jig with alternating kicks while he plays, a crouch, a heel-click leap
       (the 25-stud cone of ribbons), a twirl, and a dancer's pose with a pointed toe.
  C    Down into the Weser: marches backward on high knees playing as the rat tide pours in from 50 studs, stops and
       raises the pipe, leaps over the tide, slams the pipe down in the splash, and shakes the water off one leg.
  V    The Door in the Koppen Hill: traces an arch in the air with the pipe, flings the stone doors open (45 studs),
       plays them one beat, claps them shut with a stamp, and tips his hat.
  F    The Day of Saints John and Paul: spins into the huntsman's coat holding his hat, marches in place playing as
       the beat quickens (70-stud beat rings), arches back for the crescendo, leaps and stamps the last note (the
       40-stud shockwave as the debt coins rain), and sweeps a kneeling bow with his hat.
  Awaken  The Piper Who Was Never Paid: holds out his palm for the fee, clenches it, plays slowly, swaying, then
       whirls up in a double turn as the ghost rats rise behind him like a cape, and lands ready.
"""
from powers_v4_lib import *  # noqa: F401,F403

# playing: the mouthpiece end of the long pipe at his lips, both hands down its length, the pipe running steeply
# down in front of him (the right hand low, the left just under his chin)
PIPE_R = (-0.38, -0.31, -0.87, 1.0)
PIPE_AIM = (0.02, -0.7, -0.7)
BLAST_R = (-0.3, -0.05, -0.95, 1.0)       # the pipe raised level for a shrill note
BLAST_AIM = (0.02, -0.45, -0.9)
HAT_L = (0.3, 0.85, -0.3, 0.55)           # left hand at his hat brim


def piping(**kw):
    kw.setdefault("R", PIPE_R)
    kw.setdefault("aim", PIPE_AIM)
    return S(**kw)


# =========================================================================================== M1: dance steps
M1 = [
    # 1. a conductor's downbeat: pipe and hand raised on tiptoe, slashed down together with a stamp
    Clip([
        K(0.14, S(lt=(6, 10, 0), lt_p=(0, -0.05, 0), ut=(8, 10, 0), head=(10, 0, 0), R=(0.3, 1, -0.1, 1),
                  aim=(0.1, 1, 0.2), one_hand=True, L=(-0.5, 0.8, -0.2, 0.9), feet=tiptoe(0.6))),
        K(0.09, S(lt=(-16, -15, 0), lt_p=(0, -0.5, 0), ut=(-8, -12, 0), head=(14, 0, 0), R=(0.6, -0.4, -0.7, 1),
                  aim=(0.5, -0.55, -0.65), one_hand=True, L=(-0.7, -0.4, -0.3, 0.9), feet=wide(0.9)), ease="in",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=150, tilt=-70, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=1.4, count=14, dur=0.5, color="second", motif="note"),
              FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="accent")]),
        K(0.16, S(lt=(-12, -12, 0), lt_p=(0, -0.48, 0), ut=(-6, -10, 0), head=(12, 0, 0), R=(0.6, -0.45, -0.65, 0.98),
                  aim=(0.5, -0.6, -0.6), one_hand=True, L=(-0.7, -0.45, -0.3, 0.9), feet=wide(0.9)), hold=0.08),
    ], notes="A conductor's downbeat: pipe and hand raised on tiptoe, slashed down together with a stamp."),
    # 2. a jig kick: a hop with the knee tucked, then the leg kicked high as the pipe goes up overhead
    Clip([
        K(0.13, S(lt=(-4, 0, 0), lt_p=(0, 0.35, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.4, 0.0, -0.5, 0.6),
                  aim=(-1, 0.1, 0), feet=one_leg("L", 0.8), legs=knee_lift("R", 90, -120), air=True)),
        K(0.09, S(lt=(14, 0, 0), lt_p=(0, 0.0, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.35, 0.9, -0.2, 1),
                  aim=(-1, 0.1, 0), feet=one_leg("L"), legs={"RightUpperLeg": (85, 0, 0),
                                                             "RightLowerLeg": (-5, 0, 0)}),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="front", dist=4, size=1.6, count=16, dur=0.5, color="main", motif="note"),
              FX("ring", anchor="front", dist=4, radius=5, dur=0.4, width=0.9, air=True, color="second")]),
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.02, 0), ut=(4, 0, 0), head=(-2, 0, 0), R=(0.35, 0.85, -0.2, 0.98),
                  aim=(-1, 0.1, 0), feet=one_leg("L"), legs={"RightUpperLeg": (75, 0, 0),
                                                             "RightLowerLeg": (-10, 0, 0)}), hold=0.08),
    ], notes="A hop with the knee tucked, then the leg kicked high as the pipe is pushed up overhead."),
    # 3. a skipping spin: the pipe cocked out to the left, then a full turn sweeping it out flat
    Clip([
        K(0.13, S(lt=(-4, 30, 0), lt_p=(0, -0.3, 0), ut=(-2, 20, 0), head=(4, -10, 0), R=(-0.5, 0.2, -0.5, 0.8),
                  aim=(-0.7, 0.1, -0.6), one_hand=True, L=(0.3, -0.3, -0.4, 0.6), feet=stand(0.55))),
        K(0.26, S(lt=(-6, 0, 0), lt_p=(0, -0.1, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.95, 0.0, -0.2, 1),
                  aim=(1, 0.0, -0.2), one_hand=True, L=(-0.85, 0.3, 0.1, 0.9), feet=tiptoe(0.5)), spin=-360,
          hit=(-0.12, 0.02), hitstop=0.06, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=3, spin=-1, width=1.2, dur=0.3, color="main",
                 particles=True, delay=-0.2),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.5, color="second", motif="note")]),
        K(0.16, S(lt=(-4, 0, 0), lt_p=(0, -0.12, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.9, 0.0, -0.25, 0.98),
                  aim=(0.95, 0.0, -0.3), one_hand=True, L=(-0.8, 0.3, 0.1, 0.9), feet=tiptoe(0.5)), hold=0.08),
    ], notes="The pipe cocked out to the left, then a skipping full turn sweeping it out flat."),
    # 4. the shrill note: pipe to his lips in a crouch, then blown tipped up from tiptoe, arched back
    Clip([
        K(0.15, piping(lt=(-12, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(4, 0, 0), feet=wide(0.85))),
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(14, 0, 0), head=(10, 0, 0), R=BLAST_R, aim=BLAST_AIM,
                 one_hand=True, L=(-0.8, 0.3, 0.2, 0.9), feet=tiptoe(0.6)), snap=0.15, hitstop=0.08, hit=True,
          mark="Release",
          fx=[FX("projectile", anchor="tip", size=2.8, range=25, speed=160, trail=True, impact=True, color="main",
                 motif="note"),
              FX("ring", anchor="tip", radius=5, dur=0.4, width=0.8, air=True, color="second")]),
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.06, 0), ut=(12, 0, 0), head=(8, 0, 0), R=BLAST_R, aim=BLAST_AIM,
                 one_hand=True, L=(-0.8, 0.35, 0.2, 0.9), feet=tiptoe(0.6)), hold=0.3, tremble=1.4,
          fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=0.8, color="second", motif="note")]),
    ], notes="Pipe to his lips in a crouch, then a shrill note blown pipe-up from tiptoe, arched back, trilling."),
]

# =========================================================================================== Z: Three Shrill Notes
Z = Move(
    tap=Clip([
        # note one: swaying to his left
        K(0.25, piping(lt=(0, 15, 10), lt_p=(0, -0.2, 0), ut=(0, 10, 6), head=(4, 0, -10),
                       feet={"L": (-0.45, 0.0, 0), "R": (0.5, -0.3, 0, -20)}), ease="inout",
          fx=[FX("burst", anchor="tip", size=1.4, count=10, dur=0.6, color="main", motif="glyph"),
              FX("ring", anchor="head", radius=4, dur=0.4, width=0.6, air=True, color="main")]),
        # note two: swaying to his right
        K(0.25, piping(lt=(0, -15, -10), lt_p=(0, -0.2, 0), ut=(0, -10, -6), head=(4, 0, 10),
                       feet={"R": (0.45, 0.0, 0), "L": (-0.5, -0.3, 0, -20)}), ease="inout",
          fx=[FX("burst", anchor="tip", size=1.4, count=10, dur=0.6, color="main", motif="glyph"),
              FX("ring", anchor="head", radius=4, dur=0.4, width=0.6, air=True, color="main")]),
        # arched back for breath
        K(0.25, piping(lt=(12, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(14, 0, 0), feet=tiptoe(0.55)),
          ease="inout", label="gather", hold=0.3, tremble=1.6,
          fx=[FX("charge", anchor="head", size=2.4, dur=0.6, color="main")]),
        # the shrill third note, pipe up, on tiptoe: 70 studs
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.05, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=BLAST_R, aim=BLAST_AIM,
                 one_hand=True, L=(-0.85, 0.35, 0.2, 0.95), feet=tiptoe(0.6)), snap=0.2, hitstop=0.1, hit=True,
          mark="Release", label="release",
          fx=[FX("projectile", anchor="tip", size=3.4, range=70, speed=200, trail=True, impact=True, color="main",
                 motif="glyph"),
              FX("ring", anchor="tip", radius=7, dur=0.5, width=1.0, air=True, color="second"),
              FX("burst", anchor="tip", size=1.8, count=16, dur=0.6, color="second", motif="note")]),
        # he skips backward, beckoning, as the rats drag the target in
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, 0.45, 0.3), ut=(6, 0, 0), head=(6, 0, 0), R=(0.25, 0.5, -0.65, 0.75),
                 aim=(0.1, 0.7, -0.7), one_hand=True, L=(-0.05, 0.25, -1, 0.95), feet=air(0.4, 0.6), air=True),
          ease="out",
          fx=[FX("summon", anchor="front", dist=70, count=5, size=3, dur=1.8, color="accent"),
              FX("tether", anchor="hand_l", dist=30, width=1.0, dur=0.8, color="main")]),
        K(0.18, S(lt=(-2, 0, 0), lt_p=(0, -0.25, 0.3), ut=(0, 0, 0), head=(6, 0, 0), R=(0.3, 0.45, -0.6, 0.72),
                  aim=(0.15, 0.7, -0.7), one_hand=True, L=(0.2, 0.4, -0.6, 0.55), lw=(-60, 0, 0), feet=stand(0.6)),
          ease="in", hold=0.15,
          fx=[FX("burst", anchor="front", dist=40, size=2.4, count=16, dur=0.8, color="accent", motif="rock")]),
        # and a bow: right foot back, the pipe across his belly, his left arm swept out behind
        K(0.35, S(lt=(-32, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.4, -0.3, -0.5, 0.55),
                  aim=(-1, 0.1, 0.1), one_hand=True, L=(-0.6, 0.2, 0.7, 0.95),
                  feet={"L": (-0.35, -0.2, 0), "R": (0.4, 0.55, 0.05, 25)}), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="main", motif="glyph")]),
    ], notes="Two notes swaying left and right, an arched breath, the shrill third note on tiptoe, skips back, bows."),
    strike=strike("line", knock="pull", power=10, reach=70, width=4),
    hold_fx=[FX("ring", anchor="head", radius=5, dur=0.4, width=0.6, air=True, loop=True, color="main"),
             FX("burst", anchor="tip", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="note")],
)

# =========================================================================================== X: The Children Followed, Skipping
JIG_R = {"RightUpperLeg": (50, 0, 0), "RightLowerLeg": (-15, 0, 0), "LeftUpperLeg": (8, 0, 0),
         "LeftLowerLeg": (-35, 0, 0)}
JIG_L = {"LeftUpperLeg": (50, 0, 0), "LeftLowerLeg": (-15, 0, 0), "RightUpperLeg": (8, 0, 0),
         "RightLowerLeg": (-35, 0, 0)}
HEEL_CLICK = {"RightUpperLeg": (15, 0, -18), "RightLowerLeg": (-55, 0, 0), "LeftUpperLeg": (15, 0, -38),
              "LeftLowerLeg": (-55, 0, 0)}
X = Move(
    tap=Clip([
        # a jig while he plays: hop, kick, land; hop, kick, land
        K(0.16, piping(lt=(4, 10, 0), lt_p=(0, 0.4, 0), ut=(4, 8, 0), head=(4, 0, -6), legs=JIG_R, air=True),
          ease="out",
          fx=[FX("burst", anchor="feet", size=1.4, count=10, dur=0.5, color="main", motif="star")]),
        K(0.12, piping(lt=(-2, 5, 0), lt_p=(0, -0.25, 0), ut=(0, 4, 0), head=(4, 0, 0), feet=stand(0.55)),
          ease="in",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=0.9, color="second")]),
        K(0.16, piping(lt=(4, -10, 0), lt_p=(0, 0.4, 0), ut=(4, -8, 0), head=(4, 0, 6), legs=JIG_L, air=True),
          ease="out",
          fx=[FX("burst", anchor="feet", size=1.4, count=10, dur=0.5, color="main", motif="star")]),
        K(0.12, piping(lt=(-2, -5, 0), lt_p=(0, -0.25, 0), ut=(0, -4, 0), head=(4, 0, 0), feet=stand(0.55)),
          ease="in",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=0.9, color="second")]),
        # a crouch, still playing
        K(0.18, piping(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(8, 0, 0), feet=squat(0.95)),
          ease="inout", label="gather", hold=0.2, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.0, dur=0.5, color="main")]),
        # the heel-click leap: a fan of red and yellow ribbons, 25 studs
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, 1.4, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.4, 1, -0.1, 1),
                  aim=(0.15, 1, 0.1), one_hand=True, L=(-0.9, 0.4, -0.1, 0.95), legs=HEEL_CLICK, air=True),
          snap=0.15, hitstop=0.12, hit=True, label="release",
          fx=[FX("cone", anchor="root", length=25, angle=70, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=12, size=3.0, count=34, dur=0.9, color="main", motif="star"),
              FX("burst", anchor="front", dist=18, size=2.4, count=24, dur=1.0, color="second", motif="spark",
                 delay=0.1),
              FX("shake", intensity=0.3, dur=0.2)]),
        # a twirl as he comes down
        K(0.3, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.9, 0.2, -0.2, 1),
                 aim=(0.8, 0.5, -0.2), one_hand=True, L=(-0.9, 0.2, -0.2, 0.95), feet=tiptoe(0.5)), ease="in",
          spin=360, mark="Land",
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.2, color="second")]),
        # a dancer's pose: toe pointed forward, pipe held high, a hand on his hip
        K(0.3, S(lt=(4, -15, 0), lt_p=(0, -0.2, 0), ut=(6, -10, 0), head=(6, 12, 0), R=(0.45, 0.8, -0.3, 0.95),
                 aim=(0.4, 0.85, -0.2), one_hand=True, L=(-0.45, -0.4, 0.2, 0.5),
                 feet={"L": (-0.35, 0.1, 0), "R": (0.35, -0.6, 0.08, 30)}), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.4, color="second", motif="star")]),
    ], notes="A jig with alternating kicks while playing, a crouch, a heel-click leap (ribbons), a twirl, a pose."),
    strike=strike("cone", knock="back", power=4, reach=25, angle=70),
    hold_fx=[FX("ring", anchor="feet", radius=25, dur=0.4, width=0.8, loop=True, color="main"),
             FX("burst", anchor="tip", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="note")],
)

# =========================================================================================== C: Down into the Weser
C = Move(
    tap=Clip([
        # marching backward on high knees, playing, as the rat tide boils up 50 studs out
        K(0.22, piping(lt=(4, 0, 0), lt_p=(0, -0.1, 0.2), ut=(4, 0, 0), head=(4, 0, 0), feet=one_leg("L", 0.9),
                       legs=knee_lift("R", 95, -100)), ease="inout",
          fx=[FX("summon", anchor="front", dist=50, count=5, size=3, dur=1.8, color="main"),
              FX("hero", shape="wave", species="wave", anchor="feet", dist=45, size=16, strike=1.25, dur=2.2,
                 color="main", color2="accent")]),
        K(0.2, piping(lt=(4, 0, 0), lt_p=(0, -0.1, 0.35), ut=(4, 0, 0), head=(4, 0, 0), feet=one_leg("R", 0.9),
                      legs=knee_lift("L", 95, -100)), ease="inout",
          fx=[FX("burst", anchor="front", dist=35, size=2.4, count=16, dur=0.6, color="accent", motif="drop")]),
        K(0.2, piping(lt=(4, 0, 0), lt_p=(0, -0.1, 0.5), ut=(4, 0, 0), head=(4, 0, 0), feet=one_leg("L", 0.9),
                      legs=knee_lift("R", 95, -100)), ease="inout",
          fx=[FX("burst", anchor="front", dist=22, size=2.4, count=16, dur=0.6, color="accent", motif="drop")]),
        # he stops and raises the pipe like a baton
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0.5), ut=(10, 0, 0), head=(12, 0, 0), R=(0.3, 1, -0.1, 1),
                  aim=(0.1, 1, 0.1), one_hand=True, L=(-0.6, 0.5, -0.2, 0.8), feet=wide(0.8)), ease="out",
          label="gather", hold=0.15, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.5, color="main")]),
        # leaps over the tide as it reaches him
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0.3), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.25, 0.9, -0.2, 1),
                 aim=(0.05, 0.6, 0.8), one_hand=True, L=(-0.6, 0.6, -0.2, 0.85), feet=air(0.5, 0.9), air=True),
          ease="out", label="release",
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=3, color="accent")]),
        # and slams the pipe down in the splash of the Weser
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.15, -0.3, -0.55, 0.72),
                  aim=(0, -1, -0.1), feet=squat(1.0)), ease="in", snap=0.15, hitstop=0.16, hit=True, mark="Impact",
          fx=[FX("burst", anchor="feet", size=5.0, count=44, dur=1.0, color="second", motif="drop"),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=2.5, count=2, color="accent"),
              FX("pillar", anchor="feet", radius=6, height=40, dur=0.7, color="second"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # up on one foot, shaking the water off the other, the pipe on his shoulder
        K(0.22, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                  aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                  legs=knee_lift("L", 60, -60)), ease="inout"),
        K(0.1, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                 aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                 legs=knee_lift("L", 50, -20)),
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.6, color="second", motif="drop")]),
        K(0.1, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                 aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                 legs=knee_lift("L", 60, -70))),
        K(0.1, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                 aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                 legs=knee_lift("L", 50, -20)), hold=0.35,
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.8, color="second", motif="drop")]),
    ], notes="Marches backward on high knees playing as the tide pours in, leaps it, slams the splash, shakes a leg."),
    strike=strike("circle", knock="back", power=15, radius=12),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=8, dur=0.4, loop=True, color="accent", motif="drop")],
)

# =========================================================================================== V: The Door in the Koppen Hill
V = Move(
    tap=Clip([
        # the pipe tip traces an arch in the air: up the left side, over the top, down the right
        K(0.22, S(lt=(-4, 15, 0), lt_p=(0, -0.3, 0), ut=(-2, 10, 0), head=(6, 0, 0), R=(-0.3, 0.25, -0.9, 1),
                  aim=(-0.5, 0.2, -0.85), one_hand=True, L=(-0.45, -0.4, 0.2, 0.5), feet=stand(0.6)), ease="inout"),
        K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(14, 0, 0), R=(0.15, 0.6, -0.8, 1),
                  aim=(0, 0.6, -0.8), one_hand=True, L=(-0.45, -0.4, 0.2, 0.5), feet=tiptoe(0.6)), ease="inout",
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=0.8, color="main", motif="rock")]),
        K(0.22, S(lt=(-4, -15, 0), lt_p=(0, -0.3, 0), ut=(-2, -10, 0), head=(6, 0, 0), R=(0.6, 0.2, -0.75, 1),
                  aim=(0.5, 0.2, -0.85), one_hand=True, L=(-0.45, -0.4, 0.2, 0.5), feet=stand(0.6)), ease="inout"),
        # the doors flung open with both arms: a stone arch splits glowing gold, 45 studs off
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.95, 0.25, -0.15, 1),
                  aim=(0.8, 0.5, -0.2), one_hand=True, L=(-0.95, 0.25, -0.15, 1), feet=tiptoe(0.6)), snap=0.15,
          fx=[FX("hero", shape="wall", species="stone", anchor="feet", dist=45, size=18, strike=1.3, dur=3.0,
                 color="main", color2="second"),
              FX("rays", anchor="front", dist=45, radius=20, count=7, height=120, dur=1.8, color="main"),
              FX("flash", intensity=0.25, dur=0.15, color="main")]),
        # he plays them one beat: the pull
        K(0.3, piping(lt=(-4, 0, 6), lt_p=(0, -0.25, 0), ut=(-2, 0, 4), head=(4, 0, -8), feet=stand(0.6)),
          ease="inout", label="gather", hold=0.3, tremble=1.0,
          fx=[FX("zone", anchor="front", dist=45, radius=20, dur=1.0, color="main"),
              FX("ring", anchor="front", dist=45, radius=20, dur=0.8, width=1.4, color="second"),
              FX("burst", anchor="tip", size=1.6, count=12, dur=0.8, color="main", motif="note")]),
        # and claps them shut with a stamp
        K(0.1, S(lt=(-16, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(-0.1, 0.2, -0.9, 0.95),
                 aim=(0, 0.6, -0.8), one_hand=True, L=(0.1, 0.2, -0.9, 0.95), feet=wide(0.9)), snap=0.2, hitstop=0.18,
          hit=True, label="release", mark="Impact",
          fx=[FX("burst", anchor="front", dist=45, size=5.0, count=40, dur=1.0, color="main", motif="rock"),
              FX("ring", anchor="front", dist=45, radius=8, dur=0.6, width=3.0, color="main"),
              FX("ring", anchor="front", dist=45, radius=20, dur=0.8, width=2.0, color="second", delay=0.08),
              FX("debris", anchor="front", dist=45, count=20, size=2.2, dur=1.4),
              FX("shake", intensity=0.7, dur=0.4)]),
        # and tips his hat
        K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.2, -1, -0.1), one_hand=True, L=HAT_L, feet=stand(0.6)), ease="inout", hold=0.2),
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.25, 0), ut=(-8, 0, 0), head=(-10, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.2, -1, -0.1), one_hand=True, L=(-0.6, 0.3, -0.5, 0.85), feet=stand(0.6)), ease="inout",
          hold=0.45,
          fx=[FX("burst", anchor="front", dist=45, size=3.0, count=18, dur=1.6, color="main", motif="note")]),
    ], notes="Traces an arch with the pipe, flings the stone doors open, plays one beat, claps them shut, tips his hat."),
    strike=strike("circle", knock="back", power=15, radius=8, centre=45),
    hold_fx=[FX("zone", anchor="front", dist=45, radius=20, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="tip", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="note")],
)

# =========================================================================================== F: The Day of Saints John and Paul
F = Move(
    tap=Clip([
        # a spin into the huntsman's green coat, holding the strange red hat on
        K(0.6, S(lt=(2, 0, 0), lt_p=(0, -0.1, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.1, -0.2, 0.95),
                 aim=(0.7, -0.6, -0.2), one_hand=True, L=HAT_L, feet=tiptoe(0.5)), ease="inout", spin=360,
          hold=0.6,
          fx=[FX("darken", intensity=0.45, dur=8.0),
              FX("cyclone", anchor="feet", radius=8, height=14, dur=1.0, color="second"),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.2, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.2, color="second")]),
        # he marches in place playing, the beat quickening: every beat ring floods the field
        K(0.35, piping(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(4, 0, 0), head=(6, 0, 0), feet=one_leg("L", 0.9),
                       legs=knee_lift("R", 95, -100)), ease="inout",
          fx=[FX("field", anchor="feet", radius=70, dur=6.0, color="main"),
              FX("ring", anchor="feet", radius=70, dur=0.6, width=1.6, color="second")]),
        K(0.3, piping(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(4, 0, 0), head=(6, 0, 0), feet=one_leg("R", 0.9),
                      legs=knee_lift("L", 95, -100)), ease="inout",
          fx=[FX("ring", anchor="feet", radius=70, dur=0.6, width=1.6, color="accent")]),
        K(0.26, piping(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(4, 0, 0), head=(6, 0, 0), feet=one_leg("L", 0.9),
                       legs=knee_lift("R", 95, -100)), ease="inout",
          fx=[FX("ring", anchor="feet", radius=70, dur=0.5, width=1.8, color="second"),
              FX("summon", anchor="front", dist=40, count=5, size=3, dur=2.4, color="dark")]),
        K(0.23, piping(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(4, 0, 0), head=(6, 0, 0), feet=one_leg("R", 0.9),
                       legs=knee_lift("L", 95, -100)), ease="inout",
          fx=[FX("ring", anchor="feet", radius=70, dur=0.5, width=1.8, color="accent")]),
        K(0.2, piping(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(4, 0, 0), head=(6, 0, 0), feet=one_leg("L", 0.9),
                      legs=knee_lift("R", 95, -100)), ease="inout",
          fx=[FX("ring", anchor="feet", radius=70, dur=0.45, width=2.0, color="second")]),
        K(0.18, piping(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(4, 0, 0), head=(6, 0, 0), feet=one_leg("R", 0.9),
                       legs=knee_lift("L", 95, -100)), ease="inout",
          fx=[FX("ring", anchor="feet", radius=70, dur=0.45, width=2.0, color="accent")]),
        # the crescendo: arched back on tiptoe, the pipe tipped to the sky
        K(0.3, S(lt=(14, 0, 0), lt_p=(0, -0.05, 0), ut=(18, 0, 0), head=(22, 0, 0), R=(-0.25, 0.2, -0.95, 1.0), aim=(0.02, -0.2, -0.98),
                 one_hand=True, L=(-0.85, 0.4, 0.2, 0.95), feet=tiptoe(0.55)), ease="inout", hold=0.5, tremble=2.4,
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="main"),
              FX("lift", anchor="feet", radius=50, count=34, dur=1.4, color="second"),
              FX("hero", shape="rain", species="coins", anchor="feet", dist=10, size=40, strike=1.0, dur=2.6,
                 color="main", color2="second")]),
        # a leap...
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.3, 1, -0.1, 1),
                  aim=(0.1, 1, 0.1), one_hand=True, L=(-0.7, 0.6, -0.2, 0.9), feet=air(0.5, 0.7), air=True),
          ease="out", mark="VFX_Jump"),
        # ...and the last note stamped down: the 40-stud shockwave collects every debt
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.15, -0.3, -0.55, 0.72),
                  aim=(0, -1, -0.1), feet=squat(1.05)), ease="in", snap=0.15, hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.7, dur=0.3, color="second"),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=5.0, count=3, color="main"),
              FX("burst", anchor="root", size=7.0, count=55, dur=1.2, color="main", motif="spark"),
              FX("cracks", anchor="feet", radius=30, dur=2.0, color="main"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.15, -0.3, -0.5, 0.7),
                 aim=(0, -1, -0.1), feet=squat(1.05)), hold=0.2),
        # and a kneeling bow, the hat swept out wide
        K(0.45, S(lt=(-24, 0, 0), lt_p=(0, -0.82, 0), ut=(-12, 0, 0), head=(-12, 0, 0), R=(0.3, -0.45, -0.5, 0.75),
                  aim=(0.05, -1, -0.15), one_hand=True, L=(-0.85, 0.1, -0.3, 0.95), feet=kneel("R")), ease="inout",
          hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.2, color="second", motif="spark"),
              FX("zone", anchor="feet", radius=40, dur=2.4, color="main")]),
    ], notes="Spins into the huntsman's coat, marches playing as the beat quickens, crescendo, leaps, stamps, bows."),
    strike=strike("circle", knock="back", power=10, at="VFX_Ultimate", radius=40),
)

# =========================================================================================== Awakening: The Piper Who Was Never Paid
AWAKEN = Clip([
    # he holds out his palm for the fee, waiting
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), head=(0, -8, 0), R=(0.45, -0.6, -0.2, 0.85),
             aim=(0.2, -1, -0.1), one_hand=True, L=(-0.05, 0.0, -0.95, 0.85), feet=stand(0.6)), ease="inout",
      hold=0.9,
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("burst", anchor="hand_l", size=1.4, count=10, dur=1.2, color="main", motif="glyph")]),
    # nothing: the hand clenches and draws in
    K(0.25, S(lt=(-10, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
              aim=(0.2, -1, -0.1), one_hand=True, L=(0.1, 0.1, -0.5, 0.45), feet=stand(0.6)), snap=0.1, hold=0.5,
      tremble=1.4,
      fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.8, color="main")]),
    # he plays, slowly, swaying
    K(0.4, piping(lt=(0, 12, 8), lt_p=(0, -0.25, 0), ut=(0, 8, 6), head=(4, 0, -10),
                  feet={"L": (-0.45, 0.0, 0), "R": (0.5, -0.3, 0, -20)}), ease="inout",
      fx=[FX("ring", anchor="head", radius=5, dur=0.8, width=0.6, count=2, air=True, color="main"),
          FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="second", motif="note")]),
    K(0.45, piping(lt=(0, -12, -8), lt_p=(0, -0.25, 0), ut=(0, -8, -6), head=(4, 0, 10),
                   feet={"R": (0.45, 0.0, 0), "L": (-0.5, -0.3, 0, -20)}), ease="inout",
      fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="second", motif="note"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="main")]),
    K(0.4, piping(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(10, 0, 0), feet=squat(0.9)),
      ease="inout", hold=0.2, tremble=1.0, mark="VFX_Windup",
      fx=[FX("charge", anchor="root", size=4.0, dur=0.8, color="main")]),
    # he whirls up in a double turn: the ghost rats rise behind him like a cape - the change
    K(0.7, S(lt=(4, 0, 0), lt_p=(0, 2.2, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.3, 1, -0.1, 1), aim=(0.1, 1, 0.1),
             one_hand=True, L=(-0.9, 0.3, -0.1, 0.95), feet=air(0.3, 0.4), legs=STAR_AIR, air=True), ease="out",
      spin=720, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.7, dur=0.3, color="main"),
          FX("hero", shape="army", species="ghosts", anchor="feet", dist=-8, size=30, strike=0.4, dur=5.0,
             color="dark", color2="main"),
          FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("cyclone", anchor="feet", radius=10, height=16, dur=1.0, color="second"),
          FX("pillar", anchor="feet", radius=9, height=160, dur=1.0, color="main")]),
    # hanging in the air, pipe at his lips
    K(0.3, piping(lt=(6, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(8, 0, 0), feet=air(0.3, 0.5), air=True),
      ease="inout", hold=0.4, tremble=0.8,
      fx=[FX("ring", anchor="head", radius=8, dur=1.0, width=0.8, count=3, air=True, color="main"),
          FX("burst", anchor="root", size=4.0, count=34, dur=1.4, color="second", motif="star")]),
    # lands ready, the pipe levelled in both hands
    K(0.3, S(lt=(-12, 15, 0), lt_p=(0, -0.6, 0), ut=(-4, 8, 0), head=(8, 0, 0), R=(0.3, -0.1, -0.85, 0.8),
             aim=(0, 0.3, -1), feet=lunge("L", 1.2)), ease="in", mark="Land", hold=0.8,
      fx=[FX("ring", anchor="feet", radius=25, dur=0.8, width=2.5, color="main"),
          FX("burst", anchor="feet", size=3.0, count=24, dur=1.6, color="second", motif="glyph")]),
], notes="Holds out his palm for the fee, clenches it, plays slowly swaying, whirls up as the ghost rats rise, lands.")

KIT = Kit("The Pied Piper", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="v4 choreography: the stranger in pied clothes, who never stops dancing.")
