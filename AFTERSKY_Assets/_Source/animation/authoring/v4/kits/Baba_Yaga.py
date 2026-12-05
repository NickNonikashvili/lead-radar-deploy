"""Baba Yaga (Fable, the pestle; it doubles as her broom): Bony Leg.

The witch of the birch woods: hunched, nimble, and always cackling. She churns, bonks, sweeps and stamps; every move is
a chore or a spell from the tales of Vasilisa, and her finishing poses all end in a cackle with her head thrown back.
  M1   four household chores as blows (5 to 13 studs): a stove-poker jab tipping onto one leg, a knee-up chop
       from over the shoulder, a rising jab from a low lunge onto one leg, and a hunched yard-sweep along the ground.
  Z    Mortar, Pestle and Broom: squats on the planted pestle, hops into the mortar, punts it along (35 studs), bonks
       the first victim from overhead, sweeps her tracks away behind her, hops out and cackles.
  X    Three Pairs of Hands: shakes the sieve, flings the poppy seeds in a fan, calls with both arms up as the pale
       hands rise 30 studs out, presses down with them from a squat, then wags a finger.
  C    The Skull Lantern: lifts the skull high on tiptoe, thrusts it out (twin eye-beams, 50 studs), sweeps the stare
       right and left, plants it upright with a thump and leans on it, cackling.
  V    Little Hut, Turn Around: beckons twice with a crooked finger, twirls ("turn around"), does the chicken on one
       leg with her elbows flapping as the hut leaps in 50 studs out, and stamps with it; points imperiously.
  F    My Bright Day, My Red Sun, My Dark Night: stabs the pestle in (the bone fence rises in a 70-stud ring), flings an
       arm to the sky for the White rider, spins with the pestle overhead and slams it down for the Red rider's fire,
       hides her face in her cloak and spins it open for the Black rider's night, then cackles, arms wide.
  Awaken  The Bone Mother: stirs the mortar in slow circles, sniffs ("fie, fie, I smell a soul"), rises tall and gaunt
       on her toes as her giant shadow stands up behind her, shows her claws, spins her cloak and lands hunched.
"""
from powers_v4_lib import *  # noqa: F401,F403

PLANT_R = (0.35, -0.6, -0.3, 0.8)        # the pestle planted beside her, butt down, in one hand
PLANT_AIM = (0.05, -1, -0.1)

# =========================================================================================== M1: household chores
M1 = [
    # 1. a stove-poker jab: the pestle drawn back along her hip like a cue, then rammed straight out as she tips
    #    forward onto one leg, the other kicked up behind
    Clip([
        K(0.14, S(lt=(10, -15, 0), lt_p=(0, -0.35, 0), ut=(8, -10, 0), head=(4, 10, 0), R=(0.45, -0.35, 0.45, 0.75),
                  aim=(0, -0.15, -1), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-34, 0, 0), lt_p=(0, -0.15, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.2, -0.1, -0.95, 1),
                  aim=(0, -0.15, -1), feet=one_leg("L"), legs={"RightUpperLeg": (-45, 0, 0),
                                                             "RightLowerLeg": (-25, 0, 0)}),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="main", motif="dust"),
              FX("ring", anchor="tip", radius=5, dur=0.4, width=1.0, air=True, color="accent"),
              FX("trail", anchor="tip", dur=0.25, width=2.0, afterimages=2, color="second")]),
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, -0.15, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.2, -0.12, -0.9, 0.95),
                  aim=(0, -0.2, -1), feet=one_leg("L"), legs={"RightUpperLeg": (-40, 0, 0),
                                                            "RightLowerLeg": (-30, 0, 0)}), hold=0.08),
    ], notes="The pestle drawn back like a cue, then rammed straight out as she tips onto one leg, a heel kicked up."),
    # 2. a knee-up chop: wound over the left shoulder, chopped down to the front-right on one leg
    Clip([
        K(0.13, S(lt=(-4, 20, 0), lt_p=(0, -0.35, 0), ut=(2, 20, 0), head=(6, -10, 0), R=(-0.5, 0.75, 0.25, 0.85),
                  aim=(-0.3, 0.75, 0.6), feet=wide(0.9))),
        K(0.09, S(lt=(-18, -15, 0), lt_p=(0, 0.05, 0), ut=(-10, -20, 0), head=(12, 10, 0), R=(0.55, -0.15, -0.8, 1),
                  aim=(0.45, -0.45, -0.75), feet=one_leg("L")), snap=0.2, hitstop=0.07, hit=True,
          mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=-60, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=1.2, count=12, dur=0.4, color="accent", motif="rock")]),
        K(0.16, S(lt=(-14, -12, 0), lt_p=(0, 0.0, 0), ut=(-8, -16, 0), head=(10, 8, 0), R=(0.5, -0.25, -0.75, 0.95),
                  aim=(0.4, -0.55, -0.7), feet=one_leg("L")), hold=0.08),
    ], notes="Wound over the left shoulder, chopped down to the front-right with a knee up."),
    # 3. a rising jab: from a low lunge, the pestle jabbed up and out as she springs onto one leg
    Clip([
        K(0.13, S(lt=(-24, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.25, -0.55, -0.5, 0.8),
                  aim=(0, -0.45, -0.9), feet=lunge("R", 1.3))),
        K(0.09, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.15, 0.55, -0.8, 1),
                  aim=(0, 0.8, -0.6), feet=one_leg("R"), legs=knee_lift("L", 90, -95)), snap=0.2, hitstop=0.07,
          hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=88, spin=1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.2, count=12, dur=0.4, color="second", motif="dust")]),
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.15, 0.5, -0.75, 0.95),
                  aim=(0, 0.75, -0.65), feet=one_leg("R"), legs=knee_lift("L", 85, -95)), hold=0.08),
    ], notes="From a low lunge, the pestle jabbed up and out as she springs onto one leg, knee up."),
    # 4. the yard-sweep: bent double, the broom swept along the ground from her right to her left
    Clip([
        K(0.15, S(lt=(-28, -25, 0), lt_p=(0, -0.5, 0), ut=(-10, -30, 0), head=(18, 20, 0), R=(0.7, -0.6, 0.1, 0.95),
                  aim=(0.6, -0.75, 0.2), feet=wide(1.1))),
        K(0.12, S(lt=(-30, 25, 0), lt_p=(0, -0.52, 0), ut=(-10, 30, 0), head=(18, -20, 0),
                  R=(-0.45, -0.65, -0.55, 0.95), aim=(-0.65, -0.7, -0.3), feet=wide(1.1)), snap=0.2, hitstop=0.1,
          hit=True,
          fx=[FX("slash", anchor="root", radius=13, arc=200, tilt=4, spin=1, width=1.6, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=2.6, count=22, dur=0.7, color="second", motif="dust"),
              FX("debris", anchor="front", dist=6, count=12, size=1.6, dur=0.9),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.12, S(lt=(-22, 18, 0), lt_p=(0, -0.45, 0), ut=(-8, 22, 0), head=(16, -14, 0),
                  R=(-0.3, -0.5, -0.7, 0.9), aim=(-0.4, -0.6, -0.7), feet=wide(1.1)), ease="out"),
        K(0.2, S(lt=(-14, 10, 0), lt_p=(0, -0.4, 0), ut=(-2, 12, 0), head=(24, -8, 0), R=(-0.25, -0.5, -0.65, 0.88),
                 aim=(-0.35, -0.6, -0.7), feet=wide(1.05)), hold=0.22, tremble=1.6),
    ], notes="Bent double, the broom swept along the ground from right to left; a cackle as they skid."),
]

# =========================================================================================== Z: Mortar, Pestle and Broom
Z = Move(
    tap=Clip([
        # squatting on the planted pestle, gathering herself
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, -0.6, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.15, -0.3, -0.55, 0.7),
                 aim=(0, -1, -0.1), one_hand=True, L=(0.25, -0.2, -0.55, 0.6), feet=squat(1.0)), ease="inout",
          label="gather", hold=0.35, tremble=1.6,
          fx=[FX("charge", anchor="feet", size=2.4, dur=0.5, color="main"),
              FX("burst", anchor="feet", size=1.4, count=10, dur=0.5, color="accent", motif="dust")]),
        # a hop up into the mortar, feet together
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, 1.4, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.4, -0.2, -0.2, 0.7),
                  aim=(0.1, -0.8, 0.4), feet=air(0.15, 0.75), air=True), snap=0.1, label="release",
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="rock")]),
        # riding the mortar: the pestle punted down behind her
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, 0.75, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.5, -0.5, 0.4, 0.85),
                  aim=(0.2, -0.8, 0.55), feet=air(0.15, 0.45), air=True), mark="VFX_Lurch",
          fx=[FX("trail", anchor="root", dur=0.9, width=4.0, afterimages=4, color="main"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="main", motif="dust")]),
        K(0.2, S(lt=(-24, 0, 0), lt_p=(0, 0.95, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.5, -0.6, 0.55, 1),
                 aim=(0.15, -0.75, 0.65), feet=air(0.15, 0.45), air=True), ease="inout",
          fx=[FX("burst", anchor="feet", size=2.2, count=16, dur=0.6, color="accent", motif="dust")]),
        # up comes the pestle... and down on the first head she passes
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, 1.05, 0), ut=(10, 0, 0), head=(0, 0, 0), R=(0.1, 1, 0.3, 0.95),
                  aim=(0, 0.6, 0.8), feet=air(0.15, 0.45), air=True)),
        K(0.1, S(lt=(-28, 0, 0), lt_p=(0, 0.8, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.1, -0.15, -0.95, 1),
                 aim=(0, -0.55, -0.8), feet=air(0.15, 0.45), air=True), ease="in", snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=5, size=2.4, count=20, dur=0.6, color="main", motif="star"),
              FX("ring", anchor="front", dist=5, radius=8, dur=0.5, width=1.2, color="second"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # the broom sweeps her tracks away behind her, glancing back
        K(0.25, S(lt=(-10, -30, 0), lt_p=(0, 0.7, 0), ut=(-6, -25, 0), head=(6, -35, 0), R=(0.75, -0.55, 0.35, 1),
                  aim=(0.5, -0.7, 0.5), feet=air(0.15, 0.45), air=True), ease="inout", hold=0.1,
          fx=[FX("trail", anchor="tip", dur=0.8, width=3.0, afterimages=2, color="second"),
              FX("burst", anchor="root", size=2.6, count=22, dur=1.0, color="second", motif="dust")]),
        # she hops out and lands
        K(0.15, S(lt=(-16, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(-0.55, -0.2, 0.1, 0.7), feet=wide(1.0)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.4, color="accent")]),
        # and cackles, head thrown back, a clawed hand up
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), head=(26, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(-0.5, 0.35, -0.3, 0.7), feet=wide(0.95)), ease="inout", hold=0.6, tremble=2.8,
          fx=[FX("burst", anchor="head", size=1.6, count=12, dur=1.0, color="main", motif="dust")]),
    ], notes="Squats on the pestle, hops into the mortar, punts 35 studs, bonks, sweeps her tracks, hops out, cackles."),
    strike=strike("line", knock="back", power=10, reach=35, width=8),
    motion=dash("VFX_Lurch", "HitStart", 35),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=8, dur=0.4, loop=True, color="second", motif="dust")],
)

# =========================================================================================== X: Three Pairs of Hands
X = Move(
    tap=Clip([
        # she shakes the sieve, the pestle tucked under her arm
        K(0.22, S(lt=(-14, 10, 0), lt_p=(0, -0.35, 0), ut=(-10, 10, 0), head=(12, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(0.25, -0.45, -0.7, 0.72), lw=(0, 0, 20), feet=wide(0.9)),
          ease="inout"),
        K(0.16, S(lt=(-14, -5, 0), lt_p=(0, -0.38, 0), ut=(-10, -5, 0), head=(12, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(0.45, -0.45, -0.65, 0.7), lw=(0, 0, -20),
                  feet=wide(0.9)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=0.9, count=8, dur=0.4, color="main", motif="drop")]),
        K(0.16, S(lt=(-14, 10, 0), lt_p=(0, -0.38, 0), ut=(-10, 10, 0), head=(12, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(0.3, -0.4, -0.7, 0.72), lw=(0, 0, 20), feet=wide(0.9)),
          ease="inout", label="gather", hold=0.25, tremble=1.5,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="main")]),
        # the fling: a fan of poppy seeds and dirt
        K(0.1, S(lt=(-14, 28, 0), lt_p=(0, -0.45, 0), ut=(-6, 25, 0), head=(8, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                 aim=(0.15, -0.5, 0.85), one_hand=True, L=(-0.9, 0.15, -0.45, 1), feet=wide(0.9)),
          snap=0.2, hitstop=0.08, hit=True, label="release",
          fx=[FX("cone", anchor="hand_l", length=30, angle=60, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=12, size=3.0, count=30, dur=0.8, color="main", motif="drop"),
              FX("burst", anchor="front", dist=20, size=2.4, count=20, dur=1.0, color="accent", motif="leaf",
                 delay=0.1)]),
        # both arms up, fingers spread: the pale hands rise from the ground out ahead
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.4, 0.9, -0.2, 0.95),
                 aim=(0.1, 1, 0.1), one_hand=True, L=(-0.4, 0.9, -0.2, 0.95), feet=tiptoe(0.7)), ease="out",
          hold=0.2, tremble=1.2,
          fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=30, size=16, strike=0.45, dur=2.2,
                 color="second", color2="accent"),
              FX("summon", anchor="front", dist=30, count=3, size=5, dur=1.8, color="second"),
              FX("cracks", anchor="front", dist=30, radius=16, dur=1.6, color="accent")]),
        # and presses down with them from a squat, palms flat
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.3, -0.35, -0.9, 1),
                 aim=(0, -1, -0.2), one_hand=True, L=(-0.3, -0.35, -0.9, 1), lw=(50, 0, 0), feet=squat(1.1)),
          ease="in", snap=0.15, hitstop=0.16, hit=True,
          fx=[FX("ring", anchor="front", dist=30, radius=16, dur=0.6, width=2.5, color="second"),
              FX("burst", anchor="front", dist=30, size=4.0, count=34, dur=0.9, color="accent", motif="leaf"),
              FX("debris", anchor="front", dist=30, count=16, size=1.8, dur=1.2),
              FX("shake", intensity=0.5, dur=0.3)]),
        # she straightens and wags a finger: tsk, tsk
        K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, 4), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, 25), feet=stand(0.65)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, -4), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, -25), feet=stand(0.65)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, 4), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, 25), feet=stand(0.65)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=16, dur=1.4, color="main", motif="leaf")]),
    ], notes="Shakes the sieve, flings the seeds in a fan, calls up the pale hands, presses down with them, tsk-tsk."),
    strike=strike("cone", knock="back", power=8, reach=30, angle=70),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=16, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hand_l", size=1.2, count=8, dur=0.4, loop=True, color="main", motif="drop")],
)

# =========================================================================================== C: The Skull Lantern
C = Move(
    tap=Clip([
        # the skull lifted high on its staff, on tiptoe, a hand cupped under its jaw
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(0.25, 0.75, -0.45, 0.9),
                 aim=(0, 1, 0), one_hand=True, L=(-0.15, 0.45, -0.7, 0.62), feet=tiptoe(0.6)), ease="inout",
          label="gather", hold=0.35, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.6, color="main"),
              FX("burst", anchor="tip", size=1.4, count=12, dur=0.6, color="second", motif="star")]),
        # thrust out: the twin eye-beams
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.2, 0.45, -0.85, 1),
                  aim=(0, 0.3, -1), one_hand=True, L=(-0.4, -0.2, 0.35, 0.7), feet=lunge("L", 1.3)),
          snap=0.2, hitstop=0.12, hit=True, mark="Release", label="release",
          fx=[FX("beam", anchor="tip", length=50, width=4.0, dur=0.8, impact=True, color="main"),
              FX("beam", anchor="tip", length=50, width=3.5, dur=0.8, color="second", delay=0.05),
              FX("flash", intensity=0.25, dur=0.15, color="main"),
              FX("burst", anchor="front", dist=50, size=3.0, count=24, dur=0.8, color="second", motif="dust")]),
        # the stare swept to her right...
        K(0.3, S(lt=(-14, -25, 0), lt_p=(0, -0.42, 0), ut=(-6, -20, 0), head=(6, 0, 0), R=(0.2, 0.45, -0.85, 1),
                 aim=(0.45, 0.3, -0.85), one_hand=True, L=(-0.4, -0.2, 0.35, 0.7), feet=lunge("L", 1.3)),
          ease="inout", hitstop=0.06, hit=True,
          fx=[FX("beam", anchor="tip", length=50, width=4.0, dur=0.6, impact=True, color="main"),
              FX("burst", anchor="front", dist=40, size=2.4, count=18, dur=0.8, color="second", motif="star")]),
        # ...and to her left
        K(0.36, S(lt=(-14, 25, 0), lt_p=(0, -0.42, 0), ut=(-6, 20, 0), head=(6, 0, 0), R=(0.2, 0.45, -0.85, 1),
                  aim=(-0.45, 0.3, -0.85), one_hand=True, L=(-0.4, -0.2, 0.35, 0.7), feet=lunge("L", 1.3)),
          ease="inout", hitstop=0.06, hit=True,
          fx=[FX("beam", anchor="tip", length=50, width=4.0, dur=0.6, impact=True, color="main"),
              FX("burst", anchor="front", dist=40, size=2.4, count=18, dur=0.8, color="second", motif="star")]),
        # planted upright with a thump
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.3, -0.2, -0.5, 0.7),
                  aim=(0, 1, 0.05), one_hand=True, L=(-0.6, 0.3, 0.2, 0.75), feet=wide(0.95)), snap=0.15,
          hitstop=0.1,
          fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=1.6, color="main"),
              FX("burst", anchor="feet", size=2.0, count=14, dur=0.6, color="second", motif="dust")]),
        # and she leans on it, both hands on the staff, and cackles
        K(0.25, S(lt=(-16, 0, 0), lt_p=(0, -0.4, 0), ut=(-8, 0, 0), head=(24, 0, 0), R=(0.25, 0.0, -0.55, 0.62),
                  aim=(0, 1, 0.05), one_hand=True, L=(0.45, 0.05, -0.6, 0.62), feet=wide(0.9)), ease="inout",
          hold=0.6, tremble=2.6,
          fx=[FX("zone", anchor="feet", radius=30, dur=2.0, color="main"),
              FX("burst", anchor="tip", size=2.0, count=16, dur=1.4, color="main", motif="star")]),
    ], notes="Lifts the skull high, thrusts it out (twin beams), sweeps the stare right and left, plants it, cackles."),
    strike=strike("circle", knock="none", power=2, radius=50),
    hold_fx=[FX("charge", anchor="tip", size=1.8, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=30, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Little Hut, Turn Around
V = Move(
    tap=Clip([
        # a crooked finger beckons: "little hut, little hut..."
        K(0.22, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.05, 0.25, -1, 0.95), feet=stand(0.65)), ease="inout"),
        K(0.18, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.2, 0.4, -0.6, 0.55), lw=(-60, 0, 0), feet=stand(0.65)), ease="inout",
          fx=[FX("burst", anchor="front", dist=50, size=2.0, count=12, dur=0.6, color="main", motif="spark")]),
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.05, 0.25, -1, 0.95), feet=stand(0.65)), ease="inout"),
        K(0.18, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.2, 0.4, -0.6, 0.55), lw=(-60, 0, 0), feet=stand(0.65)), ease="inout", hold=0.15,
          fx=[FX("burst", anchor="front", dist=50, size=2.4, count=14, dur=0.6, color="main", motif="spark")]),
        # "...turn around!": she twirls on her toes, arms out
        K(0.4, S(lt=(0, 0, 0), lt_p=(0, -0.1, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.1, -0.1, 0.95),
                 aim=(0.6, -0.6, -0.3), one_hand=True, L=(-0.9, 0.1, -0.1, 0.95), feet=tiptoe(0.6)), spin=360,
          fx=[FX("cyclone", anchor="feet", radius=8, height=12, dur=0.8, color="main")]),
        # the chicken: up on one leg, elbows flapping, as the hut leaps in on its chicken legs
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, 0.0, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.75, 0.15, 0.15, 0.45),
                  aim=(0.2, -0.5, 0.85), one_hand=True, L=(-0.75, 0.15, 0.15, 0.45), feet=one_leg("L"),
                  legs=knee_lift("R", 85, -95))),
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, 0.05, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.6, -0.25, 0.15, 0.42),
                  aim=(0.2, -0.5, 0.85), one_hand=True, L=(-0.6, -0.25, 0.15, 0.42), feet=one_leg("L"),
                  legs=knee_lift("R", 95, -100))),
        K(0.12, S(lt=(-12, 0, 0), lt_p=(0, 0.05, 0), ut=(-6, 0, 0), head=(16, 0, 0), R=(0.75, 0.15, 0.15, 0.45),
                  aim=(0.2, -0.5, 0.85), one_hand=True, L=(-0.75, 0.15, 0.15, 0.45), feet=one_leg("L"),
                  legs=knee_lift("R", 100, -100)), label="gather", hold=0.25, tremble=1.6,
          fx=[FX("hero", shape="tower", species="hut", anchor="feet", dist=50, size=22, strike=0.45, dur=5.0,
                 color="main", color2="accent"),
              FX("cracks", anchor="front", dist=50, radius=14, dur=1.2, color="main")]),
        # she stamps, and the hut stamps with her
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.3, -0.4, -0.5, 0.75),
                 aim=(0, -1, -0.1), one_hand=True, L=(-0.6, -0.4, -0.3, 0.8), feet=wide(1.0)), ease="in",
          snap=0.15, hitstop=0.18, hit=True, label="release", mark="Impact",
          fx=[FX("ring", anchor="front", dist=50, radius=22, dur=0.7, width=3.0, count=2, color="second"),
              FX("burst", anchor="front", dist=50, size=5.0, count=40, dur=1.0, color="main", motif="star"),
              FX("debris", anchor="front", dist=50, count=20, size=2.2, dur=1.4),
              FX("ring", anchor="feet", radius=8, dur=0.5, width=1.4, color="second"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # and points at them, chin up
        K(0.22, S(lt=(6, -10, 0), lt_p=(0, -0.1, 0), ut=(10, -8, 0), head=(6, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.15, -1, 1), feet=stand(0.7)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=50, size=3.0, count=18, dur=1.6, color="accent", motif="spark")]),
    ], notes="Beckons twice, twirls, does the chicken as the hut leaps in, stamps with it, points imperiously."),
    strike=strike("circle", knock="back", power=20, radius=22, centre=50),
    hold_fx=[FX("ring", anchor="front", dist=50, radius=25, dur=0.4, width=1.0, loop=True, color="main"),
             FX("burst", anchor="front", dist=50, size=2.0, count=8, dur=0.4, loop=True, color="second",
                motif="spark")],
)

# =========================================================================================== F: My Bright Day, My Red Sun, My Dark Night
F = Move(
    tap=Clip([
        # the pestle hoisted...
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.15, 0.8, -0.4, 0.95),
                  aim=(0, -1, -0.1), feet=tiptoe(0.7)), ease="out",
          fx=[FX("darken", intensity=0.45, dur=8.0)]),
        # ...and stabbed into the earth: the bone fence rises, skull lanterns all round
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.62, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.15, -0.35, -0.55, 0.72),
                 aim=(0, -1, -0.1), feet=squat(1.1)), ease="in", snap=0.15, hitstop=0.15, hold=0.6, tremble=1.2,
          fx=[FX("field", anchor="feet", radius=70, dur=7.0, color="accent"),
              FX("spikes", anchor="feet", pattern="ring", length=63, count=10, height=12, dur=1.2, color="main"),
              FX("zone", anchor="feet", radius=70, dur=3.0, runes=True, color="accent"),
              FX("ring", anchor="feet", radius=70, dur=1.2, width=3.0, color="main"),
              FX("shake", intensity=0.5, dur=0.4)]),
        # "My Bright Day!": an arm flung to the sky, and the White rider gallops through in dawn light
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.35, -0.5, -0.4, 0.75),
                  aim=(0, -1, -0.1), one_hand=True, L=(-0.3, 1, -0.1, 1), feet=tiptoe(0.7)), snap=0.15,
          hitstop=0.1, hit=True, hold=0.5,
          fx=[FX("flash", intensity=0.4, dur=0.25, color="main"),
              FX("rays", anchor="feet", radius=40, count=8, height=160, dur=1.8, color="main"),
              FX("summon", anchor="front", dist=30, count=1, size=9, dur=2.0, color="main"),
              FX("trail", anchor="front", dist=30, dur=1.0, width=6.0, afterimages=5, color="main"),
              FX("ring", anchor="feet", radius=40, dur=0.9, width=2.0, color="main")]),
        # the pestle across her chest in both hands...
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), head=(8, 0, 0), R=(0.4, -0.1, -0.6, 0.7),
                  aim=(-1, 0, 0), feet=wide(1.0)), ease="inout",
          fx=[FX("charge", anchor="hands", size=4.0, dur=1.0, color="second")]),
        # ...swung up overhead as she spins: the sun gathers - "My Red Sun!"
        K(0.5, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.3, 1, -0.1, 1),
                 aim=(-1, 0.05, 0), feet=tiptoe(0.7)), spin=360, hold=0.3, tremble=2.0,
          fx=[FX("cyclone", anchor="feet", radius=12, height=16, dur=1.0, color="second"),
              FX("hero", shape="beast", species="horse", anchor="feet", dist=30, size=40, strike=0.45, dur=3.0,
                 color="second", color2="core"),
              FX("charge", anchor="hands", size=6.0, dur=0.8, color="second")]),
        # slammed down level: every cursed soul in the ring goes up in sunfire
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.62, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.35, -0.35, -0.8, 1),
                  aim=(-1, 0, -0.1), feet=squat(1.1)), ease="in", snap=0.15, hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.75, dur=0.3, color="second"),
              FX("ring", anchor="feet", radius=70, dur=1.0, width=5.0, count=3, color="second"),
              FX("burst", anchor="front", dist=20, size=6.0, count=40, dur=1.2, color="second", motif="ember"),
              FX("burst", anchor="front", dist=40, size=6.0, count=40, dur=1.2, color="second", motif="ember",
                 delay=0.12),
              FX("burst", anchor="front", dist=60, size=6.0, count=40, dur=1.2, color="second", motif="ember",
                 delay=0.24),
              FX("pillar", anchor="feet", radius=12, height=160, dur=1.0, color="second"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.3, S(lt=(-22, 0, 0), lt_p=(0, -0.58, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.35, -0.35, -0.75, 0.95),
                 aim=(-1, 0, -0.1), feet=squat(1.1)), hold=0.3),
        # she hides her face behind her cloak...
        K(0.35, S(lt=(-14, 20, 0), lt_p=(0, -0.5, 0), ut=(-8, 15, 0), head=(6, 0, 0), R=(0.4, -0.55, -0.35, 0.75),
                  aim=PLANT_AIM, one_hand=True, L=(0.75, 0.45, -0.35, 0.75), feet=wide(1.0)), ease="inout",
          hold=0.4, tremble=1.0,
          fx=[FX("charge", anchor="root", size=5.0, dur=0.8, color="dark")]),
        # ...and spins it open: "My Dark Night!" - the Black rider drags the night in behind him
        K(0.4, S(lt=(-6, -10, 0), lt_p=(0, -0.3, 0), ut=(0, -10, 0), head=(10, 0, 0), R=(0.4, -0.55, -0.35, 0.75),
                 aim=PLANT_AIM, one_hand=True, L=(-0.9, 0.3, 0, 0.95), feet=wide(1.0)), spin=360, hit=(-0.2, 0.02),
          fx=[FX("darken", intensity=0.75, dur=4.5),
              FX("slash", anchor="root", radius=30, arc=360, tilt=4, spin=1, width=4.0, dur=0.5, color="dark",
                 particles=True, delay=-0.2),
              FX("ring", anchor="feet", radius=70, dur=1.0, width=4.0, color="dark"),
              FX("burst", anchor="root", size=6.0, count=44, dur=1.4, color="dark", motif="star")]),
        # and cackles, arms wide, head back, the pestle held high
        K(0.3, S(lt=(-12, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(28, 0, 0), R=(0.8, 0.25, -0.2, 0.9),
                 aim=(0.5, 0.85, 0), one_hand=True, L=(-0.8, 0.3, -0.2, 0.9), feet=wide(0.9)), ease="inout",
          hold=1.0, tremble=2.8,
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=2.2, color="accent", motif="star"),
              FX("zone", anchor="feet", radius=70, dur=2.4, color="dark")]),
    ], notes="Stabs in the pestle (bone fence); arm to the sky (White); spin and slam (Red); cloak spun (Black); cackle."),
    strike=strike("circle", knock="down", power=10, at="VFX_Ultimate", radius=70),
)

# =========================================================================================== Awakening: The Bone Mother
AWAKEN = Clip([
    # bent over the mortar, stirring in slow circles
    K(0.5, S(lt=(-24, 0, 0), lt_p=(0, -0.4, 0), ut=(-14, 0, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.6, 0.72),
             aim=(0, -1, -0.15), feet=wide(0.9)), ease="inout",
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("charge", anchor="feet", size=3.0, dur=1.6, color="main"),
          FX("zone", anchor="feet", radius=20, dur=2.4, color="main")]),
    K(0.35, S(lt=(-24, -10, 0), lt_p=(0, -0.4, 0), ut=(-14, -5, 0), head=(10, 0, 0), R=(0.35, -0.45, -0.5, 0.72),
              aim=(0, -1, -0.15), feet=wide(0.9)), ease="inout",
      fx=[FX("burst", anchor="feet", size=1.6, count=10, dur=0.6, color="main", motif="dust")]),
    K(0.35, S(lt=(-26, 0, 0), lt_p=(0, -0.42, 0), ut=(-15, 0, 0), head=(10, 0, 0), R=(0.15, -0.4, -0.75, 0.8),
              aim=(0, -1, -0.15), feet=wide(0.9)), ease="inout"),
    K(0.35, S(lt=(-24, 10, 0), lt_p=(0, -0.4, 0), ut=(-14, 5, 0), head=(10, 0, 0), R=(-0.05, -0.45, -0.55, 0.72),
              aim=(0, -1, -0.15), feet=wide(0.9)), ease="inout",
      fx=[FX("burst", anchor="feet", size=1.6, count=10, dur=0.6, color="main", motif="dust")]),
    K(0.35, S(lt=(-24, 0, 0), lt_p=(0, -0.4, 0), ut=(-14, 0, 0), head=(10, 0, 0), R=(0.15, -0.5, -0.45, 0.66),
              aim=(0, -1, -0.15), feet=wide(0.9)), ease="inout"),
    # "fie, fie, I smell a soul": nose up, sniffing, the pestle pointed out like a dowsing rod
    K(0.3, S(lt=(-18, 15, 0), lt_p=(0, -0.35, 0), ut=(-10, 10, 0), head=(16, 25, 0), R=(0.3, -0.35, -0.75, 0.85),
             aim=(0.1, -0.5, -0.85), one_hand=True, L=(-0.5, -0.2, 0.2, 0.6), feet=wide(0.9)), ease="inout",
      hold=0.4, tremble=0.8,
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="main")]),
    # she rises, tall and gaunt, onto her toes, pestle and claw raised...
    K(0.5, S(lt=(4, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.35, 0.65, -0.6, 1),
             aim=(0.1, 0.5, -0.85), one_hand=True, L=(-0.35, 0.8, -0.3, 0.95), feet=tiptoe(0.7)), ease="inout",
      mark="VFX_Windup",
      fx=[FX("rays", anchor="feet", radius=28, count=8, height=160, dur=2.0, color="main")]),
    # ...and the Bone Mother stands up behind her - the change
    K(0.12, S(lt=(10, 0, 0), lt_p=(0, 0.1, 0), ut=(16, 0, 0), head=(18, 0, 0), R=(0.35, 0.9, -0.3, 1),
              aim=(0.1, 0.75, -0.6), one_hand=True, L=(-0.4, 1, -0.1, 1), lw=(-40, 0, 0), feet=tiptoe(0.75)),
      snap=0.15, hitstop=0.25, hold=0.6, tremble=1.6, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.8, dur=0.35, color="main"),
          FX("hero", shape="giant", species="avatar", anchor="feet", dist=-12, size=40, strike=0.1, dur=5.0,
             color="main", color2="accent"),
          FX("pillar", anchor="feet", radius=10, height=160, dur=1.0, color="main"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
          FX("burst", anchor="root", size=6.0, count=50, dur=1.2, color="main", motif="dust"),
          FX("shake", intensity=0.9, dur=0.6)]),
    # iron teeth and claws shown, leaning in
    K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.6, 0.4, -0.3, 0.9),
              aim=(0.2, 0.6, -0.75), one_hand=True, L=(0.1, 0.3, -1, 1), lw=(-40, 0, 0), feet=lunge("L", 1.2)),
      snap=0.1, hold=0.5, tremble=1.5,
      fx=[FX("burst", anchor="hand_l", size=2.4, count=18, dur=0.8, color="second", motif="spark"),
          FX("ring", anchor="head", radius=6, dur=0.5, width=0.8, air=True, color="main")]),
    # a hop and a spin, the birch-bark cloak flaring
    K(0.45, S(lt=(0, 0, 0), lt_p=(0, 0.8, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.1, -0.15, 0.95),
              aim=(0.6, -0.6, -0.3), one_hand=True, L=(-0.9, 0.1, -0.15, 0.95), feet=air(0.4, 0.5), air=True),
      spin=360,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("cyclone", anchor="feet", radius=10, height=16, dur=1.0, color="main")]),
    # lands hunched on the planted pestle, a claw up
    K(0.2, S(lt=(-22, 0, 0), lt_p=(0, -0.55, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.3, -0.4, -0.5, 0.75),
             aim=PLANT_AIM, one_hand=True, L=(-0.55, 0.2, -0.4, 0.7), feet=wide(1.0)), ease="in", hitstop=0.12,
      mark="Land",
      fx=[FX("ring", anchor="feet", radius=25, dur=0.8, width=2.5, color="second"),
          FX("cracks", anchor="feet", radius=20, dur=1.8, color="main"),
          FX("debris", anchor="feet", count=16, size=2.0, dur=1.2),
          FX("shake", intensity=0.6, dur=0.4)]),
    # and cackles
    K(0.3, S(lt=(-12, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), head=(28, 0, 0), R=(0.3, -0.4, -0.5, 0.75),
             aim=PLANT_AIM, one_hand=True, L=(-0.5, 0.5, -0.3, 0.75), feet=wide(0.95)), ease="inout", hold=0.9,
      tremble=2.5,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="main", motif="star")]),
], notes="Stirs the mortar, sniffs, rises tall as her giant shadow stands up behind her, claws, spins, lands, cackles.")

KIT = Kit("Baba Yaga", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="v4 choreography: the witch of the birch woods, hunched, nimble and always cackling.")
