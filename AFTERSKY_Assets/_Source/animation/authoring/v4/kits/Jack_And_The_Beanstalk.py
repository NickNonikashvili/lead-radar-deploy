"""Jack and the Beanstalk (Fable, his mother's hatchet in the right hand): steal from the giant, climb out of reach.

  M1   four hits: a one-handed forehand chop down his right side, a two-handed low woodcutter's chop, an overhead log-splitter
       from tiptoe, and the finisher: a skipping side-on bean-shooter flick out to 20 studs.
  Z    Right Up to the Sky: he eyes the bean, spikes it into the dirt with his palm, rides the erupting stalk up,
       whirls on the top and lands crouched on the leafy crown, shading his eyes.
  X    Bags of the Giant's Gold: hoists the sack over his shoulder, staggers under it, swings it round once and
       heaves it in a high arc; stumbles after it; the bag clonks down; he cups an ear for the giant's 'Fee!'.
  C    Under the Copper Lid: ducks into the pot, hatchet over his head as the lid; two BONGs jolt him; he springs out
       with a frisbee backhand swat of the lid and lands in the follow-through.
  V    Master! Master!: kneels to set the harp down, 'shh', tiptoes backward away from it; the shriek makes him clap
       his hands over his ears; storm clouds roll in and he points the hatchet up at them, grinning.
  F    Give Me an Axe!: the last bean held up to the sky, hurled down, the stalk erupts and blows him back; he shouts
       up for the axe, winds up, chops twice, a leaping full-turn third chop, and braces as the cloudbank crashes.
  Awaken  Lord of the Castle in the Clouds: hand on heart, he climbs hand over hand into the sky, whirls his new
       cloud-silk cape at the top, floats down beside the castle and twirls the hatchet onto his shoulder.
"""
from powers_v4_lib import *  # noqa: F401,F403

# Jack's loose ready stance (hatchet held low and forward in both hands)
READY = S(lt=(-6, -14, 0), lt_p=(0, -0.45, 0), ut=(-2, -6, 0), R=(0.3, -0.45, -0.75, 0.8), aim=(0.1, 0.35, -1),
          L=(0.05, -0.5, -0.7, 0.75), feet=lunge("L", 0.9))

# =========================================================================================== M1: hatchet and beans
M1 = [
    # 1. one-handed forehand chop down his right side on a skipping right-foot step, left arm flung up behind
    Clip([
        K(0.15, S(lt=(10, 26, 0), lt_p=(0, -0.2, 0), ut=(8, 14, 0), R=(0.6, 0.85, 0.35, 0.9), aim=(0.3, 0.45, 0.85),
                  one_hand=True, L=(-0.3, -0.3, -0.85, 0.8), lw=(0, 0, 0), feet=stand(0.6))),
        K(0.09, S(lt=(-28, -12, 0), lt_p=(0, -0.7, 0), ut=(-12, -10, 0), head=(10, 0, 0), R=(0.35, -0.55, -0.75, 1),
                  aim=(0.25, -0.9, -0.35), one_hand=True, L=(-0.65, 0.65, 0.3, 0.85), lw=(0, 0, 0),
                  feet=lunge("R", 1.35)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=150, tilt=80, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=0.9, count=8, dur=0.4, color="second", motif="coin")]),
        K(0.16, S(lt=(-20, -10, 0), lt_p=(0, -0.6, 0), ut=(-8, -8, 0), head=(6, 0, 0), R=(0.35, -0.65, -0.6, 0.95),
                  aim=(0.2, -0.95, -0.25), one_hand=True, L=(-0.7, 0.0, 0.45, 0.85), lw=(0, 0, 0),
                  feet=lunge("R", 1.3)), hold=0.08),
    ], notes="One-handed forehand chop down his right side on a skipping step, left arm flung up behind."),
    # 2. the woodcutter's chop: two hands, flat and low across the knees, as if felling a tree
    Clip([
        K(0.14, S(lt=(-4, -38, 0), lt_p=(0, -0.55, 0), ut=(0, -30, 0), R=(0.9, -0.05, 0.4, 0.85), aim=(0.7, 0.1, 0.7),
                  L=(0.8, -0.1, 0.3, 0.8), feet=wide(1.05, 0.1))),
        K(0.09, S(lt=(-18, 30, 0), lt_p=(0, -0.85, 0), ut=(-6, 32, 0), R=(-0.75, -0.45, -0.55, 1),
                  aim=(-0.85, -0.3, -0.45), L=(-0.7, -0.5, -0.5, 0.95), feet=wide(1.05, -0.1)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=6, spin=1, width=1.4, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=10, dur=0.4, color="second", motif="coin")]),
        K(0.16, S(lt=(-12, 30, 0), lt_p=(0, -0.85, 0), ut=(-4, 22, 0), R=(-0.7, -0.55, -0.4, 0.95),
                  aim=(-0.8, -0.4, -0.3), L=(-0.65, -0.6, -0.35, 0.9), feet=wide(1.1)), hold=0.1),
    ], notes="Two-handed felling chop, flat and low from right to left, in a wide stance."),
    # 3. the log-splitter: up onto the toes with the hatchet straight up behind his head, then down into a squat
    Clip([
        K(0.16, S(lt=(16, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.05, 1, 0.25, 0.95),
                  aim=(0, 0.1, 1), L=(-0.05, 1, 0.25, 0.9), feet=tiptoe(0.6))),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -1.0, 0), ut=(-18, 0, 0), head=(16, 0, 0), R=(0.05, -0.55, -0.85, 1),
                 aim=(0, -0.95, -0.3), L=(-0.05, -0.55, -0.85, 1), feet=squat(1.0)),
          ease="in", snap=0.15, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=140, tilt=90, spin=-1, width=1.4, dur=0.22, color="main"),
              FX("cracks", anchor="front", dist=3, radius=6, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.45, color="second", motif="coin")]),
        K(0.16, S(lt=(-28, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.05, -0.6, -0.8, 0.95),
                  aim=(0, -0.95, -0.25), L=(-0.05, -0.6, -0.8, 0.95), feet=squat(1.0)), hold=0.08),
    ], notes="Overhead log-splitter: hatchet straight up behind the head from tiptoe, straight down into a squat."),
    # 4. finisher: a skipping, side-on bean-shooter flick with the left hand (20 studs), hatchet flung back
    Clip([
        K(0.15, S(lt=(8, -58, 0), lt_p=(0, -0.35, 0), ut=(6, -12, 0), head=(0, 20, 0), L=(0.35, 0.35, 0.25, 0.42),
                  lw=(45, 0, 0), R=(0.65, -0.45, 0.45, 0.9), aim=(0.4, -0.6, 0.7), one_hand=True,
                  feet=lunge("L", 0.9)), hold=0.05),
        K(0.09, S(lt=(-16, -66, 0), lt_p=(0, 0.7, 0), ut=(-10, -22, 0), head=(4, 30, 0), L=(0.0, 0.1, -1, 1),
                  lw=(-65, 0, 0), R=(0.75, 0.25, 0.6, 1), aim=(0.6, 0.5, 0.6), one_hand=True,
                  feet={"L": (-0.6, -0.9, 0.5, -20), "R": (0.6, 0.9, 1.1, -40)}, air=True),
          snap=0.22, hitstop=0.06, hit=True, mark=["Release", "ComboWindow@+0.1"],
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=20, speed=170, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="front", dist=20, size=1.8, count=16, dur=0.6, color="second", motif="coin",
                 delay=0.12),
              FX("ring", anchor="front", dist=20, radius=6, dur=0.45, width=1.0, color="main", delay=0.12)]),
        K(0.16, S(lt=(-20, -60, 0), lt_p=(0, -0.65, 0), ut=(-8, -18, 0), head=(6, 26, 0), L=(0.0, -0.05, -1, 0.95),
                  lw=(-30, 0, 0), R=(0.7, 0.0, 0.55, 0.95), aim=(0.5, 0.2, 0.8), one_hand=True,
                  feet=lunge("L", 1.45)), ease="in", mark="Land", hold=0.22),
    ], notes="Skipping side-on bean-shooter flick from the left hand out to 20 studs; 0.3 s held follow-through."),
]

# =========================================================================================== Z: Right Up to the Sky
Z = Move(
    tap=Clip([
        # he holds the magic bean up to his eye
        K(0.25, S(lt=(-6, 12, 0), lt_p=(0, -0.5, 0), ut=(-2, 10, 0), head=(6, 10, 0), L=(-0.1, 0.4, -0.65, 0.55),
                  lw=(-20, 0, 0), R=(0.5, -0.6, 0.3, 0.85), aim=(0.4, -0.6, 0.7), one_hand=True, feet=wide(0.85)),
          ease="inout", hold=0.15, fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.5, color="main")]),
        # gather: low crouch, bean hand cocked high to spike it (green shoots flicker at his feet)
        K(0.2, S(lt=(-8, -12, 0), lt_p=(0, -0.7, 0), ut=(10, -14, 0), head=(-12, 0, 0), L=(-0.25, 0.95, 0.15, 0.95),
                 R=(0.65, -0.35, 0.4, 0.9), aim=(0.4, -0.5, 0.75), one_hand=True, feet=wide(1.05)),
          label="gather", hold=0.22, tremble=1.6,
          fx=[FX("cracks", anchor="feet", radius=6, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=1.0, count=10, dur=0.5, color="main", motif="leaf")]),
        # the spike: palm slammed to the dirt
        K(0.1, S(lt=(-44, 0, 0), lt_p=(0, -1.3, 0), ut=(-18, 0, 0), head=(22, 0, 0), L=(-0.1, -0.9, -0.45, 1),
                 lw=(-40, 0, 0), R=(0.75, 0.2, 0.35, 0.9), aim=(0.5, 0.6, 0.5), one_hand=True, feet=squat(1.05)),
          ease="in", snap=0.15, hitstop=0.14, hit=True, label="release", mark="VFX_Erupt",
          fx=[FX("ring", anchor="feet", radius=9, dur=0.5, width=2.0, color="main"),
              FX("cracks", anchor="feet", radius=10, dur=1.4, color="main"),
              FX("debris", anchor="feet", count=14, size=1.6, dur=1.0),
              FX("shake", intensity=0.5, dur=0.3)]),
        # THWUMP: the stalk erupts under him and throws him skyward, arms flung wide
        K(0.22, S(lt=(12, 0, 0), lt_p=(0, 3.2, 0), ut=(12, 0, 0), head=(-14, 0, 0), L=(-0.9, 0.55, 0.1, 1),
                  R=(0.9, 0.55, 0.1, 1), aim=(0.6, 0.8, 0), one_hand=True, feet=air(0.7, 0.2), legs=STAR_AIR,
                  air=True), snap=0.1,
          fx=[FX("hero", shape="serpent", species="vine", anchor="feet", dist=0, size=45, strike=0.1, dur=3.2,
                 color="main", color2="second"),
              FX("pillar", anchor="feet", radius=5, height=60, dur=0.8, color="main"),
              FX("burst", anchor="root", size=4.5, count=40, dur=1.4, color="main", motif="leaf"),
              FX("flash", intensity=0.3, dur=0.15, color="core")]),
        # a whirl on the way up, hatchet out
        K(0.32, S(lt=(-4, 0, 0), lt_p=(0, 3.8, 0), ut=(0, 0, 0), R=(1, 0.05, -0.2, 1), aim=(1, 0.1, -0.3),
                  L=(-1, 0.1, -0.2, 1), one_hand=True, feet=air(0.6, 0.9), air=True), spin=360,
          fx=[FX("slash", anchor="root", radius=10, arc=340, tilt=6, spin=1, width=1.6, dur=0.32, color="main",
                 particles=True, delay=-0.25)]),
        # he drops onto the leafy crown in a crouch
        K(0.24, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(-4, 0, 0), L=(-0.6, -0.6, -0.4, 0.8),
                  R=(0.6, -0.6, -0.3, 0.85), aim=(0.3, -0.7, -0.6), one_hand=True, feet=squat(1.0)),
          ease="in", mark=["Land", "VFX_Crown"],
          fx=[FX("burst", anchor="head", size=3.0, count=18, dur=1.6, color="core", motif="smoke"),
              FX("ring", anchor="feet", radius=8, dur=0.5, width=1.2, color="main")]),
        # lookout: hand shading his eyes, peering down at the foes below
        K(0.25, S(lt=(-14, -18, 0), lt_p=(0, -0.75, 0), ut=(-8, -10, 0), head=(-22, 0, 0),
                  L=(0.25, 0.55, -0.55, 0.5), lw=(10, 0, 0), R=(0.65, -0.5, 0.25, 0.9), aim=(0.3, 0.9, 0.2),
                  one_hand=True, feet=lunge("R", 0.8)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=26, dur=1.8, color="main", motif="leaf")]),
    ], notes="Eyes the bean, spikes it with his palm, rides the stalk up, whirls, lands on the crown and looks down."),
    strike=strike("circle", knock="back", power=10, radius=8),
    motion=rise("VFX_Erupt", "Land", 45, hold=1.0),
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="main"),
             FX("cracks", anchor="feet", radius=6, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Bags of the Giant's Gold
X = Move(
    tap=Clip([
        # the sack over his right shoulder, bent under the weight
        K(0.25, S(lt=(-14, -10, 8), lt_p=(0, -0.65, 0), ut=(-12, -6, 4), head=(10, 0, 0), R=(0.4, 0.7, 0.15, 0.62),
                  aim=(0.3, -0.9, 0.2), one_hand=True, L=(0.6, 0.7, 0.0, 0.68), lw=(0, 0, 0), feet=wide(0.9)), ease="inout"),
        # stagger, stagger
        K(0.22, S(lt=(-16, 4, -10), lt_p=(-0.4, -0.7, 0), ut=(-10, 0, -6), head=(10, 0, 0), R=(0.4, 0.7, 0.15, 0.62),
                  aim=(0.3, -0.9, 0.2), one_hand=True, L=(0.6, 0.7, 0.0, 0.68), lw=(0, 0, 0),
                  feet={"L": (-0.9, -0.3, 0), "R": (0.5, 0.4, 0.15, 20)}), ease="inout"),
        K(0.22, S(lt=(-16, -8, 12), lt_p=(0.4, -0.7, 0), ut=(-10, 0, 8), head=(10, 0, 0), R=(0.4, 0.7, 0.15, 0.62),
                  aim=(0.3, -0.9, 0.2), one_hand=True, L=(0.6, 0.7, 0.0, 0.68), lw=(0, 0, 0),
                  feet={"R": (0.9, -0.3, 0), "L": (-0.5, 0.4, 0.15, 20)}), ease="inout", label="gather", hold=0.15,
          tremble=1.2, fx=[FX("charge", anchor="hands", size=2.2, dur=0.5, color="main")]),
        # swing it round once, low and wide, leaning back against the weight
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, -0.7, 0), ut=(8, 0, 0), R=(-0.3, -0.45, -0.85, 1), aim=(0.2, -0.9, 0.2),
                 one_hand=True, L=(-0.45, -0.45, -0.8, 1), feet=wide(1.05)), spin=-360, label="release",
          fx=[FX("slash", anchor="root", radius=8, arc=330, tilt=-10, spin=-1, width=1.8, dur=0.4, color="main",
                 delay=-0.3),
              FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="main", motif="coin")]),
        # HEAVE: both arms up and out, onto his toes and off the ground
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 0.9, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.15, 0.75, -0.65, 1),
                  aim=(0.3, 0.6, 0.7), one_hand=True, L=(-0.15, 0.75, -0.65, 1), feet=air(0.5, 0.2), air=True),
          snap=0.2, mark="Release",
          fx=[FX("projectile", anchor="hands", size=5.2, range=35, speed=70, lob=True, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hands", size=1.6, count=14, dur=0.6, color="main", motif="coin")]),
        # he stumbles after it on one foot, arms windmilling, as it CLONKS down 35 studs away
        K(0.22, S(lt=(-26, 10, -10), lt_p=(0, -0.4, 0), ut=(-10, 6, -6), head=(18, 0, 0), R=(0.8, 0.6, -0.1, 1),
                  aim=(0.4, 0.8, -0.3), one_hand=True, L=(-0.9, 0.7, -0.2, 1), feet=one_leg("L", 1.0),
                  legs=knee_lift("R", hip=40, knee=-70)), ease="in", hold=0.2, hit=(0.25, 0.45),
          fx=[FX("burst", anchor="front", dist=35, size=4.5, count=44, dur=1.4, color="main", motif="coin",
                 delay=0.25),
              FX("ring", anchor="front", dist=35, radius=10, dur=0.6, width=2.0, color="main", delay=0.25),
              FX("zone", anchor="front", dist=35, radius=10, dur=2.0, color="main", delay=0.25),
              FX("shake", intensity=0.45, dur=0.3, delay=0.25)]),
        # catches his balance, hatchet back on his shoulder, cups an ear to the sky: 'Fee!'
        K(0.3, S(lt=(6, -16, 6), lt_p=(0, -0.35, 0), ut=(8, -10, 0), head=(-14, -20, 10), L=(-0.35, 0.65, 0.1, 0.38),
                 lw=(0, 0, -30), R=(0.45, 0.55, 0.45, 0.55), aim=(0.1, 0.25, 1), one_hand=True, feet=stand(0.7)),
          ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=35, size=2.5, count=20, dur=1.6, color="core", motif="star")]),
    ], notes="Sack over the shoulder, two staggering steps, one swing round, a high heave, a stumble, an ear to the sky."),
    strike=strike("circle", knock="down", power=10, radius=10, centre=35),
    hold_fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=4, dur=0.4, loop=True, color="main", motif="coin")],
)

# =========================================================================================== C: Under the Copper Lid
C = Move(
    tap=Clip([
        # he ducks into the pot: tight squat, hatchet held flat over his head as the lid, one hand clamping it
        K(0.12, S(lt=(-32, 0, 0), lt_p=(0, -1.4, 0), ut=(-18, 0, 0), head=(-10, 0, 0), R=(-0.3, 0.75, -0.35, 0.55),
                  aim=(-1, 0.05, 0.1), one_hand=True, L=(0.4, 0.55, -0.65, 0.7), lw=(0, 0, 0), feet=squat(0.9)),
          ease="in", mark="ParryStart",
          fx=[FX("shield", anchor="root", radius=6, dur=1.6, color="main"),
              FX("ring", anchor="feet", radius=7, dur=0.4, width=1.2, color="second")]),
        # BONG: the pot jolts him, rings of gold sound
        K(0.2, S(lt=(-26, 8, 6), lt_p=(0, -1.35, 0), ut=(-14, 6, 4), head=(-4, 8, 0), R=(-0.3, 0.75, -0.35, 0.55),
                 aim=(-1, 0.05, 0.1), one_hand=True, L=(0.35, 0.8, -0.4, 0.62), lw=(0, 0, 0), feet=squat(0.9)), ease="elastic",
          hitstop=0.12,
          fx=[FX("ring", anchor="root", radius=12, dur=0.6, width=1.4, count=2, color="second", air=True),
              FX("burst", anchor="head", size=1.2, count=10, dur=0.5, color="second", motif="star"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # BONG again from the other side; he peeks out
        K(0.22, S(lt=(-24, -8, -6), lt_p=(0, -1.3, 0), ut=(-12, -6, -4), head=(10, -6, 0), R=(-0.3, 0.75, -0.35, 0.55),
                  aim=(-1, 0.05, 0.1), one_hand=True, L=(0.35, 0.8, -0.4, 0.62), lw=(0, 0, 0), feet=squat(0.9)), ease="elastic",
          hitstop=0.12,
          fx=[FX("ring", anchor="root", radius=14, dur=0.6, width=1.4, count=2, color="second", air=True),
              FX("burst", anchor="head", size=1.2, count=10, dur=0.5, color="second", motif="star")]),
        # gather: coiled to spring, hatchet drawn across to the left shoulder for the backhand
        K(0.18, S(lt=(-30, 40, 0), lt_p=(0, -1.25, 0), ut=(-12, 30, 0), head=(6, -30, 0), R=(-0.75, 0.35, 0.05, 0.6),
                  aim=(-0.6, 0.2, 0.8), one_hand=True, L=(-0.8, 0.0, 0.2, 0.75), lw=(0, 0, 0), feet=squat(0.95)),
          label="gather", hold=0.15, tremble=1.8),
        # POP: springs up out of the pot and swats the lid away backhand, flat, like a frisbee
        K(0.1, S(lt=(4, -45, 0), lt_p=(0, 1.6, 0), ut=(2, -35, 0), head=(0, 40, 0), R=(1, 0.15, -0.35, 1),
                 aim=(0.9, 0.05, -0.5), one_hand=True, L=(-0.9, -0.1, 0.3, 0.9), feet=air(0.6, 0.6), air=True),
          snap=0.22, hitstop=0.15, hit=True, label="release", mark="ParryEnd",
          fx=[FX("slash", anchor="root", radius=14, arc=200, tilt=4, spin=-1, width=2.2, dur=0.35, color="main",
                 particles=True, fly=14),
              FX("ring", anchor="root", radius=14, dur=0.5, width=2.2, color="second"),
              FX("burst", anchor="front", dist=6, size=2.4, count=24, dur=0.7, color="second", motif="spark"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # land in the follow-through, arm still out at the flying lid
        K(0.2, S(lt=(-10, -40, 0), lt_p=(0, -0.75, 0), ut=(-4, -30, 0), head=(0, 34, 0), R=(1, 0.05, -0.25, 1),
                 aim=(0.9, 0.0, -0.4), one_hand=True, L=(-0.85, -0.3, 0.25, 0.85), feet=wide(1.05)),
          ease="in", mark="Land", fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="main")]),
        K(0.3, S(lt=(-2, -20, 0), lt_p=(0, -0.45, 0), ut=(4, -14, 0), head=(0, 20, 0), R=(0.7, -0.3, -0.35, 0.9),
                 aim=(0.4, 0.8, -0.2), one_hand=True, L=(-0.4, -0.4, -0.6, 0.6), lw=(0, 0, 40), feet=stand(0.75)),
          ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=14, size=2.0, count=16, dur=1.2, color="second", motif="star")]),
    ], notes="Ducks into the pot under the hatchet-lid, two BONGs jolt him, springs out with a frisbee backhand swat."),
    strike=strike("cone", knock="back", power=10, reach=14, angle=100),
    hold_fx=[FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="root", radius=8, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== V: Master! Master!
V = Move(
    tap=Clip([
        # down on one knee, setting the little harp gently on the ground in front of him
        K(0.35, S(lt=(-20, 0, 0), lt_p=(0, -1.5, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.15, -0.55, -0.8, 0.8),
                  aim=(0, -0.2, -1), one_hand=True, L=(-0.1, -0.55, -0.8, 0.8), feet=kneel("L")), ease="inout",
          hold=0.15,
          fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=35, size=10, strike=0.6, dur=3.0,
                 color="main", color2="second"),
              FX("ring", anchor="front", dist=35, radius=26, dur=1.2, width=1.0, count=3, color="main")]),
        # 'shh': finger to his lips while the harp plays its gold staves
        K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -1.4, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.45, -0.6, -0.3, 0.85),
                  aim=(0.3, -0.5, -0.8), one_hand=True, L=(0.5, 0.6, -0.6, 0.45), lw=(0, 0, 20), feet=kneel("L")),
          ease="inout", hold=0.2,
          fx=[FX("burst", anchor="front", dist=35, size=3.0, count=20, dur=1.6, color="main", motif="note")]),
        # tiptoe backward, knee high, arms crooked in a sneak
        K(0.3, S(lt=(10, 14, 0), lt_p=(0, 0.0, 0.3), ut=(6, 8, 0), head=(-6, -10, 0), R=(0.55, 0.15, -0.4, 0.55),
                 aim=(0.3, 0.5, -0.8), one_hand=True, L=(-0.5, 0.2, -0.45, 0.55), lw=(30, 0, 0),
                 feet=one_leg("L", 1.0), legs=knee_lift("R", hip=80, knee=-95)), ease="inout"),
        K(0.3, S(lt=(10, -14, 0), lt_p=(0, 0.0, 0.5), ut=(6, -8, 0), head=(-6, 10, 0), R=(0.55, 0.2, -0.45, 0.55),
                 aim=(0.3, 0.5, -0.8), one_hand=True, L=(-0.5, 0.15, -0.4, 0.55), lw=(30, 0, 0),
                 feet=one_leg("R", 1.0), legs=knee_lift("L", hip=80, knee=-95)), ease="inout", label="gather",
          hold=0.15, tremble=0.8,
          fx=[FX("ring", anchor="front", dist=35, radius=26, dur=0.8, width=1.4, count=2, color="second")]),
        # MASTER! MASTER!: the shriek. He claps both hands over his ears, knees knocking
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-16, 0, 0), head=(-16, 0, 0), R=(0.1, 0.95, -0.15, 0.48),
                 aim=(0.2, 0.9, -0.3), one_hand=True, L=(-0.1, 0.95, -0.15, 0.48), lw=(0, 0, 0), feet=stand(0.32)),
          snap=0.2, hitstop=0.18, hit=True, label="release",
          fx=[FX("burst", anchor="front", dist=35, size=6.0, count=48, dur=1.2, color="main", motif="note"),
              FX("ring", anchor="front", dist=35, radius=26, dur=0.8, width=3.0, count=3, color="main"),
              FX("pillar", anchor="front", dist=35, radius=6, height=80, dur=0.8, color="main"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.22, S(lt=(-22, 6, 6), lt_p=(0, -0.85, 0), ut=(-18, 4, 4), head=(-20, 0, 0), R=(0.1, 0.95, -0.15, 0.48),
                  aim=(0.2, 0.9, -0.3), one_hand=True, L=(-0.1, 0.95, -0.15, 0.48), lw=(0, 0, 0), feet=stand(0.3)), hold=0.2,
          tremble=2.0),
        # the storm rolls in: he grins up at it and points the hatchet at the sky
        K(0.25, S(lt=(14, -20, 0), lt_p=(0, -0.3, 0), ut=(12, -14, 0), head=(-26, 10, 0), R=(0.4, 0.9, -0.35, 0.92),
                  aim=(0.25, 0.9, -0.35), one_hand=True, L=(-0.4, -0.4, -0.5, 0.6), lw=(0, 0, 40), feet=lunge("R", 0.9)),
          snap=0.12, hold=0.6,
          fx=[FX("darken", intensity=0.45, dur=2.5),
              FX("hero", shape="storm", anchor="front", dist=35, size=40, strike=0.9, dur=2.6, color="accent",
                 color2="main"),
              FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="accent", motif="smoke")]),
    ], notes="Kneels to set the harp, 'shh', tiptoes away; the shriek: hands over his ears; points the hatchet at the storm."),
    strike=strike("circle", knock="up", power=6, radius=26, centre=35),
    hold_fx=[FX("ring", anchor="root", radius=10, dur=0.4, width=0.8, loop=True, color="main"),
             FX("burst", anchor="root", size=1.0, count=4, dur=0.4, loop=True, color="main", motif="note")],
)

# =========================================================================================== F: Give Me an Axe!
F = Move(
    tap=Clip([
        # the last bean held out, then raised up to the darkening sky
        K(0.3, S(lt=(0, 10, 0), lt_p=(0, -0.35, 0), ut=(0, 8, 0), head=(-6, 0, 0), L=(-0.15, 0.45, -0.85, 0.85),
                 lw=(-10, 0, 0), R=(0.4, -0.6, 0.2, 0.9), aim=(0.2, -0.7, 0.6), one_hand=True, feet=stand(0.6)),
          ease="inout", hold=0.1),
        K(0.35, S(lt=(10, 10, 0), lt_p=(0, -0.2, 0), ut=(10, 8, 0), head=(-22, 0, 0), L=(-0.2, 0.92, -0.3, 0.92),
                  lw=(-10, 0, 0), R=(0.4, -0.6, 0.2, 0.9), aim=(0.2, -0.7, 0.6), one_hand=True, feet=tiptoe(0.6)),
          ease="inout", hold=0.35, tremble=1.0,
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("field", anchor="feet", radius=60, dur=6.5, color="main"),
              FX("charge", anchor="hand_l", size=2.5, dur=0.8, color="main")]),
        # hurled down into the ground 20 studs ahead
        K(0.12, S(lt=(-22, -20, 0), lt_p=(0, -0.65, 0), ut=(-12, -18, 0), head=(16, 0, 0), L=(0.0, -0.45, -0.9, 1),
                  lw=(-50, 0, 0), R=(0.7, 0.3, 0.5, 0.9), aim=(0.2, 0.9, 0.3), one_hand=True, feet=lunge("L", 1.4)),
          snap=0.2, mark="Release",
          fx=[FX("cracks", anchor="front", dist=20, radius=16, dur=1.4, color="main"),
              FX("burst", anchor="front", dist=20, size=2.0, count=16, dur=0.8, color="main", motif="leaf")]),
        # the stalk erupts and the blast throws him back, arm over his face
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), L=(0.2, 0.3, -0.7, 0.7), lw=(0, 0, 0),
                 R=(0.75, -0.2, 0.3, 0.9), aim=(0.3, 0.9, 0.1), one_hand=True, feet=stand(0.7))),
        K(0.22, S(lt=(18, 0, 0), lt_p=(0, 1.3, 0), ut=(16, 0, 0), head=(-6, 0, 0), L=(0.4, 0.5, -0.55, 0.6),
                  lw=(0, 0, 0), R=(0.85, -0.3, 0.3, 0.8), aim=(0.4, 0.85, -0.2), one_hand=True, feet=air(0.6, 0.5),
                  air=True),
          hit=True, mark="VFX_Stalk",
          fx=[FX("pillar", anchor="front", dist=20, radius=12, height=160, dur=1.0, color="main"),
              FX("spikes", anchor="front", dist=20, pattern="ring", length=20, count=10, height=12, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=20, size=8.0, count=50, dur=1.8, color="main", motif="leaf"),
              FX("debris", anchor="front", dist=20, count=24, size=2.4, dur=1.6),
              FX("shake", intensity=0.8, dur=0.5)]),
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), L=(-0.7, -0.4, -0.4, 0.8),
                 R=(0.75, -0.4, -0.2, 0.9), aim=(0.5, 0.4, -0.75), one_hand=True, feet=wide(1.05, 0.3)),
          ease="in", mark="Land"),
        # 'MOTHER, GIVE ME AN AXE!': leaning back, hand cupped at his mouth, hatchet thrust up
        K(0.3, S(lt=(18, 14, 0), lt_p=(0, -0.45, 0), ut=(16, 10, 0), head=(-20, -10, 0), L=(0.5, 0.55, -0.6, 0.42),
                 lw=(0, 0, 30), R=(0.6, 0.7, -0.2, 0.75), aim=(0.3, 0.95, 0.0), one_hand=True, feet=lunge("R", 1.0)),
          snap=0.1, hold=0.5, tremble=1.6,
          fx=[FX("hero", shape="giant", species="colossus", anchor="front", dist=26, size=90, strike=3.05, dur=4.2,
                 color="accent", color2="second"),
              FX("ring", anchor="front", dist=26, radius=18, dur=1.0, width=1.4, color="dark", delay=0.3),
              FX("shake", intensity=0.4, dur=0.3, delay=0.4)]),
        # wind-up: two hands, hatchet far back over the right shoulder, body coiled
        K(0.3, S(lt=(-4, -58, 0), lt_p=(0, -0.7, 0), ut=(4, -30, 0), head=(0, 36, 0), R=(0.8, 0.45, 0.45, 0.85),
                 aim=(0.5, 0.4, 0.8), L=(0.7, 0.4, 0.4, 0.8), feet=wide(1.1)), ease="inout", hold=0.2, tremble=1.8,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.5, color="accent")]),
        # CHOP one: flat into the stalk
        K(0.05, S(lt=(-8, -10, 0), lt_p=(0, -0.8, 0), ut=(0, -4, 0), R=(0.75, 0.05, -0.55, 1), aim=(0.95, 0.1, -0.2),
                  L=(0.6, 0.0, -0.6, 0.95), feet=wide(1.12)), ease="in"),
        K(0.06, S(lt=(-14, 36, 0), lt_p=(0, -0.85, 0), ut=(-4, 26, 0), head=(0, -20, 0), R=(-0.6, -0.1, -0.8, 1),
                 aim=(-0.8, 0.0, -0.6), L=(-0.55, -0.15, -0.8, 1), feet=wide(1.15)),
          snap=0.2, hitstop=0.16, hit=True,
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=4, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True),
              FX("ring", anchor="front", dist=5, radius=9, dur=0.5, width=1.4, air=True, color="accent"),
              FX("burst", anchor="front", dist=5, size=2.2, count=20, dur=0.8, color="main", motif="leaf")]),
        K(0.2, S(lt=(-4, -54, 0), lt_p=(0, -0.75, 0), ut=(4, -28, 0), head=(0, 34, 0), R=(0.8, 0.4, 0.45, 0.85),
                 aim=(0.5, 0.35, 0.8), L=(0.7, 0.35, 0.4, 0.8), feet=wide(1.1)), ease="inout"),
        # CHOP two: lower and harder
        K(0.05, S(lt=(-12, -10, 0), lt_p=(0, -0.95, 0), ut=(-2, -4, 0), R=(0.75, -0.1, -0.55, 1),
                  aim=(0.95, -0.05, -0.25), L=(0.6, -0.15, -0.6, 0.95), feet=wide(1.15)), ease="in"),
        K(0.06, S(lt=(-22, 38, 0), lt_p=(0, -1.05, 0), ut=(-8, 28, 0), head=(6, -22, 0), R=(-0.6, -0.35, -0.75, 1),
                 aim=(-0.8, -0.25, -0.55), L=(-0.55, -0.4, -0.75, 1), feet=wide(1.2)),
          snap=0.22, hitstop=0.16, hit=True,
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=-8, spin=1, width=2.2, dur=0.3, color="main",
                 particles=True),
              FX("ring", anchor="front", dist=5, radius=11, dur=0.5, width=1.6, air=True, color="accent"),
              FX("burst", anchor="front", dist=5, size=2.6, count=24, dur=0.8, color="main", motif="leaf")]),
        # CHOP three: a leaping full-turn chop that rings like a bell
        K(0.14, S(lt=(4, -30, 0), lt_p=(0, 1.6, 0), ut=(6, -20, 0), R=(0.85, 0.35, 0.35, 0.9), aim=(0.6, 0.4, 0.7),
                  L=(0.75, 0.3, 0.3, 0.85), feet=air(0.6, 0.6), air=True)),
        K(0.32, S(lt=(-18, 34, 0), lt_p=(0, 1.2, 0), ut=(-6, 26, 0), R=(-0.65, -0.2, -0.75, 1),
                  aim=(-0.85, -0.1, -0.5), L=(-0.6, -0.25, -0.75, 1), feet=air(0.7, 0.4), air=True), spin=-360,
          hitstop=0.2, hit=(-0.08, 0.2), mark="VFX_Chop",
          fx=[FX("slash", anchor="root", radius=14, arc=360, tilt=6, spin=-1, width=2.6, dur=0.36, color="main",
                 particles=True, delay=-0.3),
              FX("ring", anchor="front", dist=5, radius=20, dur=0.8, width=2.4, count=3, air=True, color="accent"),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # he scrambles back as the stalk topples, arms up over his head
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.6, 0.6), ut=(8, 0, 0), head=(-24, 0, 0), R=(0.3, 0.75, -0.55, 0.75),
                  aim=(-1, 0.2, -0.2), one_hand=True, L=(-0.3, 0.75, -0.55, 0.75), lw=(0, 0, 0), feet=lunge("R", 1.1)),
          ease="in", mark="Land"),
        # THE CLOUDBANK CRASHES: braced low under it
        K(0.18, S(lt=(-26, 0, 0), lt_p=(0, -1.3, 0), ut=(-16, 0, 0), head=(-10, 0, 0), R=(0.3, 0.72, -0.6, 0.72),
                  aim=(-1, 0.2, -0.2), one_hand=True, L=(-0.3, 0.72, -0.6, 0.72), lw=(0, 0, 0), feet=squat(1.1)),
          ease="in", hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="second"),
              FX("ring", anchor="feet", radius=60, dur=1.1, width=6.0, count=3, color="second"),
              FX("burst", anchor="front", dist=20, size=10.0, count=55, dur=1.8, color="second", motif="smoke"),
              FX("debris", anchor="front", dist=20, count=26, size=2.6, dur=1.8),
              FX("cracks", anchor="front", dist=20, radius=40, dur=2.4, color="main"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -1.25, 0), ut=(-14, 0, 0), head=(-8, 0, 0), R=(0.3, 0.72, -0.6, 0.72),
                 aim=(-1, 0.2, -0.2), one_hand=True, L=(-0.3, 0.72, -0.6, 0.72), lw=(0, 0, 0), feet=squat(1.1)), hold=0.45,
          tremble=1.2),
        # he straightens up out of the crouch, arms coming down
        K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(-10, 0, 0), R=(0.6, -0.2, -0.5, 0.8),
                  aim=(0.3, 0.3, -0.9), one_hand=True, L=(-0.65, -0.3, -0.45, 0.8), lw=(0, 0, 0), feet=wide(1.0)),
          ease="inout"),
        # victory: hatchet on his shoulder, fist on his hip, leaves drifting down
        K(0.35, S(lt=(6, -14, 0), lt_p=(0, -0.3, 0), ut=(10, -10, 0), head=(-6, 10, 0), R=(0.45, 0.55, 0.45, 0.55),
                 aim=(0.1, 0.25, 1), one_hand=True, L=(-0.4, -0.85, 0.1, 0.85), lw=(0, 0, 0), feet=wide(0.85)),
          ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=5.0, count=36, dur=2.2, color="main", motif="leaf"),
              FX("zone", anchor="feet", radius=24, dur=2.4, color="second")]),
    ], notes="Bean to the sky, hurled down; the stalk blows him back; 'Give me an axe!'; two chops and a leaping "
             "full-turn chop; the cloudbank crashes; triumph."),
    strike=strike("circle", knock="back", power=15, at="VFX_Ultimate", radius=60),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # stillness: hand on his heart, looking up at the clouds
    K(0.6, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-24, 0, 0), L=(0.45, 0.1, -0.5, 0.45),
             R=(0.3, -0.85, 0.1, 0.92), aim=(0.1, -1, 0.1), one_hand=True, feet=stand(0.55)), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.35, dur=8.0), FX("aura", anchor="root", size=1.4, dur=1.4, color="second")]),
    # he climbs, hand over hand, knee over knee, rising into the sky
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 0.4, 0), ut=(4, 10, 0), head=(-26, 0, 0), L=(-0.1, 1, -0.2, 1),
              R=(0.35, -0.1, -0.5, 0.6), aim=(0.2, 0.9, 0.3), one_hand=True, feet=one_leg("L", 1.0),
              legs=knee_lift("R"), air=True), ease="inout",
      fx=[FX("lift", anchor="feet", radius=26, count=30, dur=2.2, color="main"),
          FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="main", motif="leaf")]),
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 1.2, 0), ut=(4, -10, 0), head=(-26, 0, 0), L=(-0.35, -0.1, -0.5, 0.6),
              R=(0.1, 1, -0.2, 1), aim=(0, 0.6, 0.8), one_hand=True, feet=one_leg("R", 1.0), legs=knee_lift("L"),
              air=True), ease="inout"),
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 2.0, 0), ut=(4, 10, 0), head=(-26, 0, 0), L=(-0.1, 1, -0.2, 1),
              R=(0.35, -0.1, -0.5, 0.6), aim=(0.2, 0.9, 0.3), one_hand=True, feet=one_leg("L", 1.0),
              legs=knee_lift("R"), air=True), ease="inout",
      fx=[FX("rays", anchor="feet", radius=26, count=8, height=160, dur=2.2, color="second")]),
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 2.8, 0), ut=(4, -10, 0), head=(-26, 0, 0), L=(-0.35, -0.1, -0.5, 0.6),
              R=(0.1, 1, -0.2, 1), aim=(0, 0.6, 0.8), one_hand=True, feet=one_leg("R", 1.0), legs=knee_lift("L"),
              air=True), ease="inout", hold=0.15, tremble=1.0),
    # at the top he flings the new cloud-silk cape round him: the change
    K(0.36, S(lt=(10, 0, 0), lt_p=(0, 3.5, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.95, 0.35, -0.1, 1),
              aim=(0.7, 0.7, 0), one_hand=True, L=(-0.95, 0.35, -0.1, 1), feet=air(0.6, 0.3), legs=STAR_AIR,
              air=True), spin=360, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("hero", shape="tower", anchor="feet", dist=-24, size=80, strike=0.2, dur=5.0, color="second",
             color2="main"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=6.0, count=50, dur=1.2, color="main", motif="star"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="core"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.14, S(lt=(16, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.8, 0.6, -0.1, 1),
              aim=(0.4, 0.9, 0), one_hand=True, L=(-0.8, 0.6, -0.1, 1), feet=air(0.5, 0.2), legs=STAR_AIR, air=True),
      snap=0.12, hold=0.6, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="core", motif="smoke")]),
    # floats down beside the castle and lands proud: hatchet on his shoulder, fist on his hip
    K(0.7, S(lt=(6, -16, 0), lt_p=(0, -0.35, 0), ut=(10, -10, 0), head=(-4, 12, 0), R=(0.45, 0.55, 0.45, 0.55),
             aim=(0.1, 0.25, 1), one_hand=True, L=(-0.6, -0.45, 0.05, 0.55), lw=(0, 0, 30), feet=wide(0.9)),
      ease="inout", mark="Land", hold=0.5,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="main"),
          FX("burst", anchor="root", size=2.2, count=14, dur=1.4, color="main", motif="star")]),
    # a twirl of the hatchet: round in front of him and up
    K(0.18, S(lt=(-6, 10, 0), lt_p=(0, -0.45, 0), ut=(-2, 8, 0), R=(0.6, -0.3, -0.75, 1), aim=(0.3, -0.9, -0.3),
              one_hand=True, L=(-0.6, -0.45, 0.05, 0.55), feet=wide(0.9))),
    K(0.18, S(lt=(4, -10, 0), lt_p=(0, -0.35, 0), ut=(6, -8, 0), R=(0.7, 0.75, -0.3, 1), aim=(0.2, 1, 0.2),
              one_hand=True, L=(-0.6, -0.45, 0.05, 0.55), feet=wide(0.9)), snap=0.1,
      fx=[FX("slash", anchor="root", radius=6, arc=300, tilt=85, spin=-1, width=1.0, dur=0.35, color="main")]),
    # ready: low, hatchet in both hands
    K(0.35, READY, ease="inout", hold=0.5),
], notes="Hand on heart; climbs hand over hand into the sky; whirls the cloud-silk cape (ModelSwap); lands proud.")

KIT = Kit("Jack and the Beanstalk", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
