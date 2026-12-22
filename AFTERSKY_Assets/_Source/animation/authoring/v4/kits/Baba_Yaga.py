"""Baba Yaga (Fable, the pestle; it doubles as her broom): Do My Chores.

The witch of the birch woods: hunched, nimble, and always cackling. She churns, bonks, sweeps and stamps; every move is
a chore or a spell from the tales of Vasilisa, and her finishing poses all end in a cackle with her head thrown back.
v5: every chore she hangs is mimed in the move's wind-up (the matching charm on her belt glows), shown over the target
with a countdown, and broken with a green skull; Z, V and F are re-cut into recasts from v4's own second beats, and X
and C get their design holds as their own release clips.
  M1   four household chores as blows (5 to 13 studs): a stove-poker jab tipping onto one leg, a knee-up chop
       from over the shoulder, a rising jab from a low lunge onto one leg, and a hunched yard-sweep along the ground.
  Z    Mortar, Pestle and Broom: squats on the planted pestle, hops into the mortar, punts it along (35 studs), bonks
       the first victim from overhead (Sweep the Yard), hops out (stage 1) | recast: Sweep My Tracks, she turns her
       back and sweeps her trail with two brisk strokes | tail: cackles. Hold: MortarRide.
  X    Three Pairs of Hands: shakes the sieve, flings the poppy seeds in a fan (Sort the Poppy Seeds, stage 1) | tail:
       tsk, tsk. Hold: both arms up as the pale hands rise 40 studs out, pressed down with them from a squat.
  C    The Skull Lantern: lifts the skull high on tiptoe, thrusts it out (twin eye-beams on every Cursed enemy,
       50 studs), sweeps the stare right and left (stage 1) | tail: cradles it and cackles. Hold: plants it on a bone
       stake with a thump and leans on it.
  V    Little Hut, Turn Around: beckons with a crooked finger, twirls ("turn around"), does the chicken on one leg as
       the hut leaps in 50 studs out, and stamps with it (stage 1) | recast: Kick Them Out!, she points and kicks and
       the hut kicks with her (Mind the Stove) | tail: points imperiously.
  F    My Bright Day, My Red Sun, My Dark Night: stabs the pestle in (the bone fence rises in a 70-stud ring), flings an
       arm to the sky for the White rider, spins with the pestle overhead and slams it down for the Red rider's fire
       (stage 1) | recast: My Dark Night, she hides her face in her cloak and spins it open for the Black rider |
       tail: cackles, arms wide.
  Awaken  The Bone Mother: stirs the mortar in slow circles, sniffs ("fie, fie, I smell a soul"), rises tall and gaunt
       on her toes as her giant shadow stands up behind her, shows her claws, spins her cloak and lands hunched.
  Extras  MortarRide (Z hold loop), SniffOut (the Bony Leg scent, upper body).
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
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12", sfx=["baba_yaga/pestle_bonk"],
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
          mark="ComboWindow@+0.12", sfx=["baba_yaga/pestle_bonk"],
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=-60, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=1.2, count=12, dur=0.4, color="accent", motif="rock")]),
        K(0.16, S(lt=(-14, -12, 0), lt_p=(0, 0.0, 0), ut=(-8, -16, 0), head=(10, 8, 0), R=(0.5, -0.25, -0.75, 0.95),
                  aim=(0.4, -0.55, -0.7), feet=one_leg("L")), hold=0.08),
    ], notes="Wound over the left shoulder, chopped down to the front-right with a knee up."),
    # 3. a rising jab: from a low lunge, the pestle jabbed up and out as she springs onto one leg
    Clip([
        K(0.13, S(lt=(-24, 0, 0), lt_p=(0, -0.48, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.25, -0.55, -0.5, 0.8),
                  aim=(0, -0.45, -0.9), feet=lunge("R", 1.2)), ease="inout"),
        K(0.09, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.15, 0.55, -0.8, 1),
                  aim=(0, 0.8, -0.6), feet=one_leg("R"), legs=knee_lift("L", 90, -95)), snap=0.2, hitstop=0.07,
          hit=True, mark="ComboWindow@+0.12", sfx=["baba_yaga/pestle_bonk"],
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
          hit=True, sfx=["baba_yaga/broom_swish"],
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
# The cackle every finish ends on: head thrown back, a clawed hand up, leaning on the planted pestle
CACKLE = S(lt=(-14, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), head=(26, 0, 0), R=PLANT_R, aim=PLANT_AIM,
           one_hand=True, L=(-0.5, 0.35, -0.3, 0.7), feet=wide(0.95))

Z = Move(
    tap=Clip([
        # squatting on the planted pestle, gathering herself: the broom charm on her belt glows
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.6, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.15, -0.3, -0.55, 0.7),
                 aim=(0, -1, -0.1), one_hand=True, L=(0.25, -0.2, -0.55, 0.6), feet=squat(1.0)), ease="inout",
          label="gather", hold=0.1, tremble=1.6, sfx=["baba_yaga/chore_set"],
          fx=[FX("charge", anchor="feet", size=2.4, dur=0.4, color="main"),
              FX("burst", anchor="feet", size=1.4, count=10, dur=0.5, color="accent", motif="dust")]),
        # a hop up into the mortar, feet together
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, 1.4, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.4, -0.2, -0.2, 0.7),
                  aim=(0.1, -0.8, 0.4), feet=air(0.15, 0.75), air=True), snap=0.1, label="release",
          sfx=["baba_yaga/mortar_lurch"],
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="rock")]),
        # riding the mortar: the pestle punted down behind her
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, 0.75, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.5, -0.5, 0.4, 0.85),
                  aim=(0.2, -0.8, 0.55), feet=air(0.15, 0.45), air=True), mark="VFX_Lurch",
          fx=[FX("trail", anchor="root", dur=0.7, width=4.0, afterimages=4, color="main"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="main", motif="dust")]),
        K(0.14, S(lt=(-24, 0, 0), lt_p=(0, 0.95, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.5, -0.6, 0.55, 1),
                  aim=(0.15, -0.75, 0.65), feet=air(0.15, 0.45), air=True), ease="inout",
          fx=[FX("burst", anchor="feet", size=2.2, count=16, dur=0.6, color="accent", motif="dust")]),
        # up comes the pestle... and down on the first head she passes: Sweep the Yard hangs over them
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, 1.05, 0), ut=(10, 0, 0), head=(0, 0, 0), R=(0.1, 1, 0.3, 0.95),
                 aim=(0, 0.6, 0.8), feet=air(0.15, 0.45), air=True)),
        K(0.08, S(lt=(-28, 0, 0), lt_p=(0, 0.8, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.1, -0.15, -0.95, 1),
                  aim=(0, -0.55, -0.8), feet=air(0.15, 0.45), air=True), ease="in", snap=0.2, hitstop=0.12,
          hit=(0.0, 0.1), sfx=["baba_yaga/pestle_bonk"],
          fx=[FX("burst", anchor="front", dist=5, size=2.4, count=20, dur=0.6, color="main", motif="star"),
              FX("ring", anchor="front", dist=5, radius=8, dur=0.5, width=1.2, color="second"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # she hops out and lands, the pestle planted
        K(0.15, S(lt=(-16, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(-0.55, -0.2, 0.1, 0.7), feet=wide(1.0)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.4, color="accent")]),
        Cut("Sweep My Tracks", window=0.6,
            strike=strike("circle", knock="none", power=0, radius=18, centre=-18, damage=False),
            notes="She turns her back and sweeps her tracks away: a pale dust trail along the 35 studs she lurched "
                  "hangs Sweep the Yard on every enemy in it (no damage)."),
        # she turns her back and glances over her shoulder, the broom down behind her
        K(0.14, S(lt=(-16, -35, 0), lt_p=(0, -0.5, 0), ut=(-10, -30, 0), head=(8, -40, 0),
                  R=(0.75, -0.55, 0.35, 1), aim=(0.5, -0.7, 0.5), feet=wide(1.05)), ease="inout"),
        # two brisk strokes back along the ground
        K(0.09, S(lt=(-22, -45, 0), lt_p=(0, -0.55, 0), ut=(-12, -35, 0), head=(10, -45, 0),
                  R=(0.45, -0.6, 0.65, 1), aim=(0.2, -0.75, 0.65), feet=wide(1.05)), snap=0.15, hitstop=0.06,
          hit=(-0.05, 0.05), sfx=["baba_yaga/broom_swish"],
          fx=[FX("trail", anchor="tip", dur=0.6, width=3.0, afterimages=2, color="second"),
              FX("burst", anchor="feet", size=2.6, count=22, dur=1.0, color="second", motif="dust")]),
        K(0.1, S(lt=(-16, -35, 0), lt_p=(0, -0.5, 0), ut=(-10, -30, 0), head=(8, -40, 0),
                 R=(0.75, -0.55, 0.35, 1), aim=(0.5, -0.7, 0.5), feet=wide(1.05)), ease="inout"),
        K(0.09, S(lt=(-22, -45, 0), lt_p=(0, -0.55, 0), ut=(-12, -35, 0), head=(10, -45, 0),
                  R=(0.45, -0.6, 0.65, 1), aim=(0.2, -0.75, 0.65), feet=wide(1.05)), snap=0.15,
          sfx=["baba_yaga/broom_swish"],
          fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=1.4, color="second", motif="dust")]),
        K(0.12, S(lt=(-14, -10, 0), lt_p=(0, -0.42, 0), ut=(-6, -8, 0), head=(12, -20, 0), R=PLANT_R,
                  aim=PLANT_AIM, one_hand=True, L=(-0.55, -0.2, 0.1, 0.7), feet=wide(1.0)), ease="inout",
          hold=0.05),
        Tail("She cackles, head thrown back, a clawed hand up."),
        K(0.25, CACKLE, ease="inout", hold=0.6, tremble=2.8,
          fx=[FX("burst", anchor="head", size=1.6, count=12, dur=1.0, color="main", motif="dust")]),
    ], notes="Squats on the pestle, hops into the mortar, punts 35 studs, bonks, hops out | Sweep My Tracks | cackle."),
    strike=strike("line", knock="back", power=10, reach=35, width=8),
    motion=dash("VFX_Lurch", "HitStart", 35),
    # the hold flies the mortar (MortarRide, up to 4 s): no bonk, only the broom's dust trail hanging Sweep the Yard
    release_strike=strike("line", knock="none", power=0, reach=35, width=8, trail=True, damage=False),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=8, dur=0.4, loop=True, color="second", motif="dust")],
)

# =========================================================================================== X: Three Pairs of Hands
# The hold: the sieve tossed aside, both arms up as the pale hands rise 40 studs out, and she presses down with them
X_HANDS = Clip([
    K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.4, 0.9, -0.2, 0.95),
             aim=(0.1, 1, 0.1), one_hand=True, L=(-0.4, 0.9, -0.2, 0.95), feet=tiptoe(0.7)), ease="out",
      hold=0.35, tremble=1.4, mark="VFX_Hands",
      fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=40, size=18, strike=0.45, dur=2.4,
             color="second", color2="accent"),
          FX("summon", anchor="front", dist=40, count=3, size=6, dur=2.0, color="second"),
          FX("cracks", anchor="front", dist=40, radius=16, dur=1.8, color="accent")]),
    # and presses down with them from a squat, palms flat
    K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.3, -0.35, -0.9, 1),
             aim=(0, -1, -0.2), one_hand=True, L=(-0.3, -0.35, -0.9, 1), lw=(50, 0, 0), feet=squat(1.1)),
      ease="in", snap=0.15, hitstop=0.2, hit=True, payoff=True, sfx=["baba_yaga/hands_press"],
      fx=[FX("ring", anchor="front", dist=40, radius=16, dur=0.7, width=3.0, color="second"),
          FX("burst", anchor="front", dist=40, size=5.0, count=40, dur=1.0, color="accent", motif="leaf"),
          FX("debris", anchor="front", dist=40, count=18, size=2.0, dur=1.3),
          FX("shake", intensity=0.6, dur=0.35)]),
    K(0.2, S(lt=(-24, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.3, -0.35, -0.85, 1),
             aim=(0, -1, -0.2), one_hand=True, L=(-0.3, -0.35, -0.85, 1), lw=(50, 0, 0), feet=squat(1.1)),
      hold=0.25, tremble=1.2),
    Tail("She straightens and wags a finger: tsk, tsk."),
    K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, 4), R=PLANT_R, aim=PLANT_AIM,
              one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, 25), feet=stand(0.65)), ease="inout"),
    K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, -4), R=PLANT_R, aim=PLANT_AIM,
              one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, -25), feet=stand(0.65)), ease="inout", hold=0.4),
], notes="Hold: arms up as three pairs of pale hands rise 40 studs out, then pressed down with them from a squat.")

X = Move(
    tap=Clip([
        # she shakes the sieve, the pestle tucked under her arm: the sieve charm on her belt glows
        K(0.16, S(lt=(-14, 10, 0), lt_p=(0, -0.35, 0), ut=(-10, 10, 0), head=(12, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(0.25, -0.45, -0.7, 0.72), lw=(0, 0, 20), feet=wide(0.9)),
          ease="inout", sfx=["baba_yaga/chore_set"]),
        K(0.12, S(lt=(-14, -5, 0), lt_p=(0, -0.38, 0), ut=(-10, -5, 0), head=(12, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(0.45, -0.45, -0.65, 0.7), lw=(0, 0, -20),
                  feet=wide(0.9)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=0.9, count=8, dur=0.4, color="main", motif="drop")]),
        K(0.12, S(lt=(-14, 10, 0), lt_p=(0, -0.38, 0), ut=(-10, 10, 0), head=(12, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(0.3, -0.4, -0.7, 0.72), lw=(0, 0, 20), feet=wide(0.9)),
          ease="inout", label="gather", hold=0.15, tremble=1.5,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.3, color="main")]),
        # the fling: a fan of poppy seeds and dirt (Sort the Poppy Seeds: stand still)
        K(0.08, S(lt=(-14, 28, 0), lt_p=(0, -0.45, 0), ut=(-6, 25, 0), head=(8, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(-0.9, 0.15, -0.45, 1), feet=wide(0.9)),
          snap=0.2, hitstop=0.08, hit=(0.0, 0.1), label="release", sfx=["baba_yaga/seeds_fling"],
          fx=[FX("cone", anchor="hand_l", length=30, angle=60, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=12, size=3.0, count=30, dur=0.8, color="main", motif="drop"),
              FX("burst", anchor="front", dist=20, size=2.4, count=20, dur=1.0, color="accent", motif="leaf",
                 delay=0.1)]),
        K(0.14, S(lt=(-10, 22, 0), lt_p=(0, -0.4, 0), ut=(-4, 20, 0), head=(8, 0, 0), R=(0.5, -0.3, 0.3, 0.6),
                  aim=(0.15, -0.5, 0.85), one_hand=True, L=(-0.85, 0.05, -0.4, 0.95), feet=wide(0.9)), ease="out",
          hold=0.05),
        Tail("The empty sieve dangling, she wags a finger at them: tsk, tsk."),
        K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, 4), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, 25), feet=stand(0.65)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, -4), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, -25), feet=stand(0.65)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(6, -8, 4), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.6, -0.6, 0.62), lw=(0, 0, 25), feet=stand(0.65)), ease="inout", hold=0.35),
    ], notes="Shakes the sieve, flings the poppy seeds in a fan (Sort the Poppy Seeds) | tail: tsk, tsk."),
    release=X_HANDS,
    strike=strike("cone", knock="none", power=2, reach=30, angle=70),
    # the hold: three pairs of hands press down in a 16-stud circle 40 studs out, 0.8 s stun
    release_strike=strike("circle", knock="none", power=2, radius=16, centre=40, stun=0.8),
    hold_fx=[FX("zone", anchor="front", dist=40, radius=16, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hand_l", size=1.2, count=8, dur=0.4, loop=True, color="main", motif="drop")],
)

# =========================================================================================== C: The Skull Lantern
# The hold: the skull planted on a bone stake with a thump; it watches a 30-stud circle for 6 s
C_STAKE = Clip([
    K(0.14, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.25, 0.85, -0.35, 0.95),
              aim=(0, 1, 0), one_hand=True, L=(-0.2, 0.75, -0.4, 0.8), feet=tiptoe(0.6)), ease="out"),
    # planted upright with a thump: the bone stake bursts up under it
    K(0.12, S(lt=(-12, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.3, -0.2, -0.5, 0.7),
              aim=(0, 1, 0.05), one_hand=True, L=(-0.6, 0.3, 0.2, 0.75), feet=wide(0.95)), ease="in", snap=0.15,
      hitstop=0.1, hit=(0.0, 0.05), mark="VFX_Stake", sfx=["baba_yaga/skull_stare"],
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=1.6, color="main"),
          FX("spikes", anchor="front", dist=3, pattern="ring", length=2, count=5, height=8, dur=1.2, color="accent"),
          FX("zone", anchor="front", dist=3, radius=30, dur=6.0, runes=True, color="main"),
          FX("burst", anchor="feet", size=2.0, count=14, dur=0.6, color="second", motif="dust")]),
    Tail("She leans on the staff with both hands and cackles while the skull's eyes sweep the ring."),
    K(0.25, S(lt=(-16, 0, 0), lt_p=(0, -0.4, 0), ut=(-8, 0, 0), head=(24, 0, 0), R=(0.25, 0.0, -0.55, 0.62),
              aim=(0, 1, 0.05), one_hand=True, L=(0.45, 0.05, -0.6, 0.62), feet=wide(0.9)), ease="inout",
      hold=0.7, tremble=2.6,
      fx=[FX("burst", anchor="tip", size=2.0, count=16, dur=1.4, color="main", motif="star")]),
], notes="Hold: the skull planted on a bone stake with a thump; she leans on it and cackles.")

C = Move(
    tap=Clip([
        # the skull lifted high on its staff, on tiptoe, a hand cupped under its jaw: its eyes kindle
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(0.25, 0.75, -0.45, 0.9),
                 aim=(0, 1, 0), one_hand=True, L=(-0.15, 0.45, -0.7, 0.62), feet=tiptoe(0.6)), ease="inout",
          label="gather", hold=0.15, tremble=1.4, sfx=["baba_yaga/skull_hum"],
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.35, color="main"),
              FX("burst", anchor="tip", size=1.4, count=12, dur=0.6, color="second", motif="star")]),
        # thrust out: the twin eye-beams stare down every Cursed enemy
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.2, 0.45, -0.85, 1),
                 aim=(0, 0.3, -1), one_hand=True, L=(-0.4, -0.2, 0.35, 0.7), feet=lunge("L", 1.3)),
          snap=0.2, hitstop=0.12, hit=True, payoff=True, mark="Release", label="release",
          sfx=["baba_yaga/skull_stare"],
          fx=[FX("beam", anchor="tip", length=50, width=4.0, dur=0.8, impact=True, color="main"),
              FX("beam", anchor="tip", length=50, width=3.5, dur=0.8, color="second", delay=0.05),
              FX("flash", intensity=0.25, dur=0.15, color="main"),
              FX("burst", anchor="front", dist=50, size=3.0, count=24, dur=0.8, color="second", motif="dust")]),
        # the stare swept to her right...
        K(0.22, S(lt=(-14, -25, 0), lt_p=(0, -0.42, 0), ut=(-6, -20, 0), head=(6, 0, 0), R=(0.2, 0.45, -0.85, 1),
                  aim=(0.45, 0.3, -0.85), one_hand=True, L=(-0.4, -0.2, 0.35, 0.7), feet=lunge("L", 1.3)),
          ease="inout", hitstop=0.06, hit=True,
          fx=[FX("beam", anchor="tip", length=50, width=4.0, dur=0.5, impact=True, color="main"),
              FX("burst", anchor="front", dist=40, size=2.4, count=18, dur=0.8, color="second", motif="star")]),
        # ...and to her left
        K(0.28, S(lt=(-14, 25, 0), lt_p=(0, -0.42, 0), ut=(-6, 20, 0), head=(6, 0, 0), R=(0.2, 0.45, -0.85, 1),
                  aim=(-0.45, 0.3, -0.85), one_hand=True, L=(-0.4, -0.2, 0.35, 0.7), feet=lunge("L", 1.3)),
          ease="inout", hitstop=0.06, hit=True,
          fx=[FX("beam", anchor="tip", length=50, width=4.0, dur=0.5, impact=True, color="main"),
              FX("burst", anchor="front", dist=40, size=2.4, count=18, dur=0.8, color="second", motif="star")]),
        # the skull drawn back in to her chest
        K(0.16, S(lt=(-6, 10, 0), lt_p=(0, -0.35, 0), ut=(-2, 8, 0), head=(10, 0, 0), R=(0.2, 0.2, -0.5, 0.7),
                  aim=(0, 1, 0.1), one_hand=True, L=(0.1, 0.15, -0.55, 0.6), feet=wide(0.9)), ease="out"),
        Tail("Cradling the skull lantern under her chin, she cackles into its glow."),
        K(0.25, S(lt=(-12, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), head=(24, 0, 0), R=(0.2, 0.2, -0.45, 0.68),
                  aim=(0, 1, 0.1), one_hand=True, L=(0.1, 0.05, -0.5, 0.55), feet=wide(0.9)), ease="inout",
          hold=0.6, tremble=2.6,
          fx=[FX("burst", anchor="tip", size=1.6, count=12, dur=1.2, color="main", motif="star")]),
    ], notes="Lifts the skull high, thrusts it out (twin beams), sweeps the stare right and left | tail: cackles."),
    release=C_STAKE,
    strike=strike("circle", knock="none", power=2, radius=50),
    # the hold plants the skull on its stake: the thump arms a 30-stud watch for 6 s and hurts no one
    release_strike=strike("circle", knock="none", power=0, radius=30, centre=0, duration=6, damage=False),
    hold_fx=[FX("charge", anchor="tip", size=1.8, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=30, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Little Hut, Turn Around
V = Move(
    tap=Clip([
        # a crooked finger beckons: "little hut, little hut..." (the three-toed shadow falls at the spot)
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.05, 0.25, -1, 0.95), feet=stand(0.65)), ease="inout",
          sfx=["baba_yaga/hut_cluck"],
          fx=[FX("zone", anchor="front", dist=50, radius=22, dur=1.0, color="main"),
              FX("cracks", anchor="front", dist=50, radius=10, dur=1.2, color="main")]),
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.2, 0.4, -0.6, 0.55), lw=(-60, 0, 0), feet=stand(0.65)), ease="inout",
          fx=[FX("burst", anchor="front", dist=50, size=2.0, count=12, dur=0.6, color="main", motif="spark")]),
        # "...turn around!": she twirls on her toes, arms out, and the hut leaps
        K(0.36, S(lt=(0, 0, 0), lt_p=(0, -0.1, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.1, -0.1, 0.95),
                 aim=(0.6, -0.6, -0.3), one_hand=True, L=(-0.9, 0.1, -0.1, 0.95), feet=tiptoe(0.6)), spin=360,
          fx=[FX("cyclone", anchor="feet", radius=8, height=12, dur=0.6, color="main"),
              FX("hero", shape="tower", species="hut", anchor="feet", dist=50, size=22, strike=0.59, dur=5.0,
                 color="main", color2="accent")]),
        # the chicken: up on one leg, elbows flapping
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, 0.0, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.8, 0.1, 0.0, 0.5),
                  aim=(0.2, -0.5, 0.85), one_hand=True, L=(-0.8, 0.1, 0.0, 0.5), feet=one_leg("L"),
                  legs=knee_lift("R", 85, -95))),
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, 0.05, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.65, -0.2, 0.05, 0.45),
                 aim=(0.2, -0.5, 0.85), one_hand=True, L=(-0.65, -0.2, 0.05, 0.45), feet=one_leg("L"),
                 legs=knee_lift("R", 95, -100))),
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, 0.05, 0), ut=(-6, 0, 0), head=(16, 0, 0), R=(0.8, 0.1, 0.0, 0.5),
                 aim=(0.2, -0.5, 0.85), one_hand=True, L=(-0.8, 0.1, 0.0, 0.5), feet=one_leg("L"),
                 legs=knee_lift("R", 100, -100)), label="gather", hold=0.1, tremble=1.6),
        # she stamps, and the hut stamps with her
        K(0.08, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.3, -0.4, -0.5, 0.75),
                  aim=(0, -1, -0.1), one_hand=True, L=(-0.6, -0.4, -0.3, 0.8), feet=wide(1.0)), ease="in",
          snap=0.15, hitstop=0.18, hit=(0.0, 0.1), label="release", mark="Impact", sfx=["baba_yaga/hut_stomp"],
          fx=[FX("ring", anchor="front", dist=50, radius=22, dur=0.7, width=3.0, count=2, color="second"),
              FX("burst", anchor="front", dist=50, size=5.0, count=40, dur=1.0, color="main", motif="star"),
              FX("debris", anchor="front", dist=50, count=20, size=2.2, dur=1.4),
              FX("ring", anchor="feet", radius=8, dur=0.5, width=1.4, color="second"),
              FX("shake", intensity=0.7, dur=0.4)]),
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.3, -0.4, -0.5, 0.75),
                  aim=(0, -1, -0.1), one_hand=True, L=(-0.55, -0.3, -0.2, 0.75), feet=wide(1.0)), ease="out",
          hold=0.05),
        Cut("Kick Them Out!", window=0.7,
            strike=strike("circle", knock="back", power=15, radius=12, centre=50),
            notes="She points and mimes a kick: the hut turns and kicks out every enemy within 12 studs of it at "
                  "once, hanging Mind the Stove on them (a Payoff on a Cursed target)."),
        # a crooked finger stabbed at them...
        K(0.12, S(lt=(4, -10, 0), lt_p=(0, -0.15, 0), ut=(8, -8, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.15, -1, 1), lw=(-30, 0, 0), feet=one_leg("L"),
                  legs=knee_lift("R", 80, -100)), ease="out"),
        # ...and a kick, and the hut kicks with her
        K(0.08, S(lt=(10, -10, 0), lt_p=(0, -0.1, 0), ut=(10, -8, 0), head=(4, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(-0.3, 0.1, 0.3, 0.8), feet=one_leg("L"), legs=knee_lift("R", 75, -15)),
          snap=0.2, hitstop=0.1, hit=(0.0, 0.08), payoff=True, sfx=["baba_yaga/hut_kick"],
          fx=[FX("burst", anchor="front", dist=50, size=3.0, count=24, dur=0.8, color="accent", motif="star"),
              FX("ring", anchor="front", dist=50, radius=12, dur=0.5, width=2.0, color="main"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.14, S(lt=(-6, -6, 0), lt_p=(0, -0.3, 0), ut=(0, -6, 0), head=(8, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(-0.3, -0.3, 0.1, 0.7), feet=stand(0.75)), ease="inout", hold=0.05),
        Tail("She points imperiously, chin up, while the hut settles behind her like a hen."),
        K(0.22, S(lt=(6, -10, 0), lt_p=(0, -0.1, 0), ut=(10, -8, 0), head=(6, 0, 0), R=PLANT_R, aim=PLANT_AIM,
                  one_hand=True, L=(0.1, 0.15, -1, 1), feet=stand(0.7)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=50, size=3.0, count=18, dur=1.6, color="accent", motif="spark")]),
    ], notes="Beckons, twirls, does the chicken as the hut leaps in, stamps with it | Kick Them Out! | points."),
    strike=strike("circle", knock="back", power=20, radius=22, centre=50),
    # the hold: the hut squats on the point and turns for 4 s, a 25-stud ring of stamping legs (no knockback)
    release_strike=strike("circle", knock="none", power=2, radius=25, centre=50, duration=4),
    hold_fx=[FX("ring", anchor="front", dist=50, radius=25, dur=0.4, width=1.0, loop=True, color="main"),
             FX("burst", anchor="front", dist=50, size=2.0, count=8, dur=0.4, loop=True, color="second",
                motif="spark")],
)

# =========================================================================================== F: My Bright Day, My Red Sun, My Dark Night
F = Move(
    tap=Clip([
        # the pestle hoisted...
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.15, 0.8, -0.4, 0.95),
                  aim=(0, -1, -0.1), feet=tiptoe(0.7)), ease="out", mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.45, dur=8.0)]),
        # ...and stabbed into the earth: the bone fence rises, skull lanterns all round
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.62, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.15, -0.35, -0.55, 0.72),
                 aim=(0, -1, -0.1), feet=squat(1.1)), ease="in", snap=0.15, hitstop=0.15, hold=0.4, tremble=1.2,
          sfx=["baba_yaga/fence_rise"],
          fx=[FX("field", anchor="feet", radius=70, dur=7.0, color="accent"),
              FX("spikes", anchor="feet", pattern="ring", length=63, count=10, height=12, dur=1.2, color="main"),
              FX("zone", anchor="feet", radius=70, dur=3.0, runes=True, color="accent"),
              FX("ring", anchor="feet", radius=70, dur=1.2, width=3.0, color="main"),
              FX("shake", intensity=0.5, dur=0.4)]),
        # "My Bright Day!": an arm flung to the sky, and the White rider gallops through in dawn light
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.35, -0.5, -0.4, 0.75),
                  aim=(0, -1, -0.1), one_hand=True, L=(-0.3, 1, -0.1, 1), feet=tiptoe(0.7)), snap=0.15,
          hitstop=0.1, hit=(0.0, 0.1), hold=0.35, sfx=["baba_yaga/rider_white"],
          fx=[FX("flash", intensity=0.4, dur=0.25, color="main"),
              FX("rays", anchor="feet", radius=40, count=8, height=160, dur=1.8, color="main"),
              FX("summon", anchor="front", dist=30, count=1, size=9, dur=2.0, color="main"),
              FX("trail", anchor="front", dist=30, dur=1.0, width=6.0, afterimages=5, color="main"),
              FX("ring", anchor="feet", radius=40, dur=0.9, width=2.0, color="main")]),
        # the pestle across her chest in both hands...
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), head=(8, 0, 0), R=(0.4, -0.1, -0.6, 0.7),
                 aim=(-1, 0, 0), feet=wide(1.0)), ease="inout",
          fx=[FX("charge", anchor="hands", size=4.0, dur=0.9, color="second")]),
        # ...swung up overhead as she spins: the sun gathers - "My Red Sun!"
        K(0.45, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.3, 1, -0.1, 1),
                  aim=(-1, 0.05, 0), feet=tiptoe(0.7)), spin=360, hold=0.25, tremble=2.0,
          fx=[FX("cyclone", anchor="feet", radius=12, height=16, dur=0.9, color="second"),
              FX("hero", shape="beast", species="horse", anchor="feet", dist=30, size=40, strike=0.44, dur=3.0,
                 color="second", color2="core"),
              FX("charge", anchor="hands", size=6.0, dur=0.7, color="second")]),
        # slammed down level: every Cursed soul in the ring goes up in sunfire
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.62, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.35, -0.35, -0.8, 1),
                  aim=(-1, 0, -0.1), feet=squat(1.1)), ease="in", snap=0.15, hitstop=0.3, hit=(0.0, 0.1),
          payoff=True, mark=["Impact", "VFX_Ultimate"], sfx=["baba_yaga/rider_red"],
          fx=[FX("flash", intensity=0.75, dur=0.3, color="second"),
              FX("ring", anchor="feet", radius=70, dur=1.0, width=5.0, count=3, color="second"),
              FX("burst", anchor="front", dist=20, size=6.0, count=40, dur=1.2, color="second", motif="ember"),
              FX("burst", anchor="front", dist=40, size=6.0, count=40, dur=1.2, color="second", motif="ember",
                 delay=0.12),
              FX("burst", anchor="front", dist=60, size=6.0, count=40, dur=1.2, color="second", motif="ember",
                 delay=0.24),
              FX("pillar", anchor="feet", radius=12, height=160, dur=1.0, color="second"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.25, S(lt=(-22, 0, 0), lt_p=(0, -0.58, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.35, -0.35, -0.75, 0.95),
                  aim=(-1, 0, -0.1), feet=squat(1.1)), hold=0.2),
        Cut("My Dark Night", window=1.5, reoffer=2.0,
            strike=strike("circle", knock="none", power=2, at="VFX_Night", radius=70),
            notes="Any time in the 2 s after the Red rider (it falls by itself then): she hides in her cloak and "
                  "spins it open, and the Black rider drags 4 s of night over the fence ring (sight 15 studs; "
                  "every broken chore curses twice)."),
        # she hides her face behind her cloak...
        K(0.3, S(lt=(-14, 20, 0), lt_p=(0, -0.5, 0), ut=(-8, 15, 0), head=(6, 0, 0), R=(0.4, -0.55, -0.35, 0.75),
                 aim=PLANT_AIM, one_hand=True, L=(0.75, 0.45, -0.35, 0.75), feet=wide(1.0)), ease="inout",
          hold=0.3, tremble=1.0,
          fx=[FX("charge", anchor="root", size=5.0, dur=0.6, color="dark")]),
        # ...and spins it open: "My Dark Night!" - the Black rider drags the night in behind him
        K(0.4, S(lt=(-6, -10, 0), lt_p=(0, -0.3, 0), ut=(0, -10, 0), head=(10, 0, 0), R=(0.4, -0.55, -0.35, 0.75),
                 aim=PLANT_AIM, one_hand=True, L=(-0.9, 0.3, 0, 0.95), feet=wide(1.0)), spin=360,
          hit=(-0.2, 0.02), hitstop=0.08, mark=["VFX_Night", "SuperArmorEnd@+0.2"], sfx=["baba_yaga/rider_black"],
          fx=[FX("darken", intensity=0.75, dur=4.5),
              FX("slash", anchor="root", radius=30, arc=360, tilt=4, spin=1, width=4.0, dur=0.5, color="dark",
                 particles=True, delay=-0.2),
              FX("ring", anchor="feet", radius=70, dur=1.0, width=4.0, color="dark"),
              FX("burst", anchor="root", size=6.0, count=44, dur=1.4, color="dark", motif="star")]),
        Tail("She cackles, arms wide, head back, the pestle held high, under the dark."),
        K(0.3, S(lt=(-12, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(28, 0, 0), R=(0.8, 0.25, -0.2, 0.9),
                 aim=(0.5, 0.85, 0), one_hand=True, L=(-0.8, 0.3, -0.2, 0.9), feet=wide(0.9)), ease="inout",
          hold=1.0, tremble=2.8,
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=2.2, color="accent", motif="star"),
              FX("zone", anchor="feet", radius=70, dur=2.4, color="dark")]),
    ], notes="Stabs in the pestle (bone fence); arm to the sky (White); spin and slam (Red) | My Dark Night | cackle."),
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
      hold=0.4, tremble=0.8, sfx=["baba_yaga/sniff"],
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


# =========================================================================================== Extras
# Z hold: flying the mortar (up to 4 s, 25 studs high): punting with the pestle, then glancing back as the broom
# whisks a dust trail behind her (Sweep the Yard on everyone who walks through it)
MORTAR_RIDE = Extra("MortarRide", Clip([
    K(0, S(lt=(-14, 0, 0), lt_p=(0, 0.8, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.5, -0.5, 0.4, 0.85),
           aim=(0.2, -0.8, 0.55), feet=air(0.15, 0.45), air=True), sfx=["baba_yaga/mortar_creak"],
      fx=[FX("trail", anchor="root", dur=1.2, width=4.0, afterimages=3, color="main"),
          FX("burst", anchor="feet", size=1.8, count=12, dur=0.6, color="main", motif="dust")]),
    # a long punt down and back
    K(0.3, S(lt=(-24, 0, 0), lt_p=(0, 0.95, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.5, -0.6, 0.55, 1),
             aim=(0.15, -0.75, 0.65), feet=air(0.15, 0.45), air=True), ease="inout"),
    # a glance back over her shoulder as the broom whisks the trail
    K(0.3, S(lt=(-10, -30, 0), lt_p=(0, 0.85, 0), ut=(-6, -25, 0), head=(6, -35, 0), R=(0.75, -0.55, 0.35, 1),
             aim=(0.5, -0.7, 0.5), feet=air(0.15, 0.45), air=True), ease="inout",
      fx=[FX("trail", anchor="tip", dur=0.6, width=3.0, afterimages=2, color="second"),
          FX("burst", anchor="tip", size=2.0, count=14, dur=1.0, color="second", motif="dust")]),
    K(0.3, S(lt=(-14, 0, 0), lt_p=(0, 0.8, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.5, -0.5, 0.4, 0.85),
             aim=(0.2, -0.8, 0.55), feet=air(0.15, 0.45), air=True), ease="inout"),
], loop=True, notes="Z hold (up to 4 s, 1.6x sprint): riding the mortar, punting with the pestle, glancing back as the "
                    "broom whisks a dust trail that hangs Sweep the Yard on whoever walks through it."),
    role="loop", key="Z")

# Passive, Bony Leg: "Fie, fie, I smell a soul". Nose up, she sniffs left and right, then a crooked finger points the
# way the scent goes (she sees every Cursed enemy within 80 studs through walls). Upper body, over walking.
SNIFF_OUT = Extra("SniffOut", Clip([
    K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.2, 0), ut=(-10, 12, 0), head=(-14, 28, 0), R=PLANT_R, aim=PLANT_AIM,
              one_hand=True, L=(-0.3, -0.7, 0.1, 0.75), feet=stand(0.65)), ease="inout",
      sfx=["baba_yaga/sniff"],
      fx=[FX("lift", anchor="head", radius=6, count=10, dur=0.8, color="main")]),
    K(0.1, S(lt=(-8, 0, 0), lt_p=(0, -0.2, 0), ut=(-8, 10, 0), head=(-8, 22, 0), R=PLANT_R, aim=PLANT_AIM,
             one_hand=True, L=(-0.3, -0.7, 0.1, 0.75), feet=stand(0.65)), ease="inout"),
    K(0.2, S(lt=(-8, 0, 0), lt_p=(0, -0.2, 0), ut=(-10, -12, 0), head=(-14, -28, 0), R=PLANT_R, aim=PLANT_AIM,
             one_hand=True, L=(-0.3, -0.7, 0.1, 0.75), feet=stand(0.65)), ease="inout"),
    # there: a crooked finger pointing the way the green scent trail runs
    K(0.1, S(lt=(-8, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, -16, 0), head=(6, -20, 0), R=PLANT_R, aim=PLANT_AIM,
             one_hand=True, L=(-0.35, 0.2, -0.95, 0.98), lw=(-35, 0, 0), feet=stand(0.65)), snap=0.15, hold=0.35,
      mark="VFX_Scent",
      fx=[FX("trail", anchor="hand_l", dur=0.8, width=1.2, afterimages=2, color="main"),
          FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.8, color="main", motif="smoke")]),
    K(0.18, S(lt=(-8, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, -4, 0), head=(10, -6, 0), R=PLANT_R, aim=PLANT_AIM,
              one_hand=True, L=(-0.35, -0.75, 0.1, 0.8), feet=stand(0.65)), ease="inout"),
], mask="upper", notes="Passive, Bony Leg: nose up, sniffing left and right, then a crooked finger points along the "
                       "green scent trail to a Cursed enemy (upper body over walking)."),
    role="overlay")

KIT = Kit("Baba Yaga", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[MORTAR_RIDE, SNIFF_OUT],
          notes="v5: chores hung and broken made visible; Z, V and F re-cut into recasts; X and C get their design "
                "holds (the hands, the bone stake).")
