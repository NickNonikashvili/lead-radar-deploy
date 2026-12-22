"""Rip Van Winkle (Fable, a rusted fowling piece in both hands): the idler of the Catskills, where time works for him.

Heavy, lazy, good-natured power: big unhurried wind-ups, a yawn before the blow, the musket used as a club, a cane, a
pointer and a pillow. Every clip is its own scene from the tale. v5: staged moves, contact hitstop, sound cues,
extras (plans/Rip_Van_Winkle.json).
  M1   overhead woodsman's bonk, low golf-swing sweep, a hop and butt-stamp into the ground, the cross-bar stock shove.
  Z    Thunder Down the Hollow: a left-handed ninepin delivery (push-away, backswing, slide, roll) and the one-legged
       finish | recast on hit: Echo Down the Hollow (an ear cupped, the butt stamped, the thunder rolls back up the
       lane) | tail: a skip, the gun on his shoulder. Hold: the hook ball, passing twice.
  X    The Stranger's Keg: deadlifts the keg, totters with it overhead, heaves it | recast on hit: Hic! (the splash
       bubbles up again) | tail: leans on the gun. Hold: the keg on his shoulder, scrambling, slammed down.
  C    Asleep in the Glen: a yawn, he flops onto the knoll and snores exactly 1.2 s, wakes with a start and comes up
       into the stretch that bursts the mist ring | tail: scratches his head. Hold: sleeps on, up to 3 s.
  V    Hudson's Crew at Ninepins: a pull at the flagon over the amber marker, the captain's signal, "Bowl!" at 1.0 s,
       a stamp in time | recast: Crash the Pins (a hop and a two-handed butt-slam) | tail: laughs on his gun.
       Hold: the captain's giant ball down the lane.
  F    The Sign Over the Inn: listens to the 1.2 s thunder roll, lies down with the gun as a pillow, twenty years go
       by in three snores (3 s), sits bolt upright, leaps and lands into the cracking sky | tail: nobody knows him.
  Awaken  Patriarch of the Village: on the inn bench with his pipe, he tells the tale to a ghostly crowd (the
       mountains, the bowling, a slap of the knee), rises on his gun like a staff and strokes a waist-long beard.
  Extras  MistBody (passive: an M1 passes through him as mist), CrewBall (overlay: Hudson's crew bowl at the oldest
       enemy), Yawn (overlay: the Grey-Bearded tell), WokenUp (outcome: his sleep broken by a hard hit).
"""
from powers_v4_lib import *  # noqa: F401,F403

KID = "rip_van_winkle/"

# ---- the only reused leg sets: sitting on the ground with the legs out, and lying flat on his back ----------------
LEGS_OUT = {"RightUpperLeg": (74, 0, 9), "RightLowerLeg": (-6, 0, 0), "RightFoot": (12, 0, 0),
            "LeftUpperLeg": (70, 0, -9), "LeftLowerLeg": (-14, 0, 0), "LeftFoot": (12, 0, 0)}
LYING = {"RightUpperLeg": (10, 0, 7), "RightLowerLeg": (-6, 0, 0), "RightFoot": (20, 0, 0),
         "LeftUpperLeg": (22, 0, -6), "LeftLowerLeg": (-34, 0, 0), "LeftFoot": (20, 0, 0)}

# =========================================================================================== M1: three bonks + a shove
M1 = [
    # 1. the woodsman's bonk: the gun hauled up over his head like an axe, then dropped onto the target
    Clip([
        K(0.2, S(lt=(12, 12, 0), lt_p=(0, -0.2, 0), ut=(12, 8, 0), head=(-6, 0, 0), R=(0.15, 0.95, 0.35, 0.85),
                 aim=(0.05, 0.45, 0.9), feet=stand(0.7)), ease="inout"),
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-16, 0, 0), head=(10, 0, 0), R=(0.08, -0.35, -0.95, 1),
                 aim=(0, -0.8, -0.6), feet=lunge("R", 1.35)), ease="in", snap=0.15, hitstop=0.07, hit=True,
          mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=88, spin=-1, width=1.4, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.1, count=10, dur=0.35, color="second", motif="bolt")]),
        K(0.18, S(lt=(-18, 4, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), R=(0.1, -0.5, -0.8, 0.95),
                  aim=(0, -0.7, -0.7), feet=lunge("R", 1.3)), hold=0.08),
    ], notes="Overhead woodsman's bonk on a long step."),
    # 2. the golf swing: wound low to the right, swept flat across the knees, finished over the left shoulder
    Clip([
        K(0.15, S(lt=(-10, -22, 0), lt_p=(0, -0.6, 0), ut=(-8, -36, 0), head=(-10, 30, 0),
                  R=(0.75, -0.5, 0.35, 0.9), aim=(0.3, -0.2, 0.95), feet=lunge("L", 0.9))),
        K(0.09, S(lt=(-10, 40, 0), lt_p=(0, -0.7, 0), ut=(-2, 30, 0), R=(-0.85, -0.45, -0.35, 0.95),
                  aim=(-0.5, -0.2, -0.85), feet=wide(1.0)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=-8, spin=1, width=1.2, dur=0.2, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=3.5, size=0.9, count=8, dur=0.3, color="accent", motif="spark")]),
        K(0.17, S(lt=(2, 62, 0), lt_p=(0, -0.45, 0), ut=(6, 26, 0), R=(-0.5, 0.7, 0.35, 0.8),
                  aim=(-0.1, 0.5, 0.9), feet=wide(0.95)), hold=0.1),
    ], notes="Low golf-swing sweep from right to left, finished high over the left shoulder."),
    # 3. a hop with the gun upright, then the butt rammed into the ground like a post
    Clip([
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, 1.1, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.15, 0.25, -0.6, 0.6),
                  aim=(0, -1, -0.15), feet=air(0.5, 0.7), air=True)),
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.12, -0.6, -0.75, 0.95),
                 aim=(0, -1, -0.1), feet=squat(1.0)), ease="in", hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          sfx=[KID + "butt_stamp"],
          fx=[FX("ring", anchor="front", dist=3, radius=8, width=1.2, dur=0.35, color="main"),
              FX("lightning", anchor="front", dist=4, count=4, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.35, color="second", motif="bolt")]),
        K(0.18, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), R=(0.15, -0.5, -0.75, 0.9),
                  aim=(0, -1, -0.1), feet=squat(1.0)), hold=0.08),
    ], notes="A hop with the gun upright and the butt rammed down into the ground."),
    # 4. the stock-butt shove: coiled low with the butt at his right hip, a hop, and the stock driven in two-handed
    Clip([
        K(0.16, S(lt=(-8, -48, 0), lt_p=(0, -0.95, 0), ut=(-6, -22, 0), head=(6, 40, 0), R=(0.55, -0.55, 0.2, 0.62),
                  aim=(0.35, 0.3, 0.9), L=(0.75, -0.45, -0.45, 0.9), one_hand=True, feet=wide(1.0, 0.3)),
          hold=0.06, tremble=1.5),
        K(0.11, S(lt=(-22, 24, 0), lt_p=(0, 0.6, 0), ut=(-8, 14, 0), head=(14, -20, 0), R=(0.05, -0.15, -1, 0.95),
                  aim=(0.35, 0.35, 0.85), L=(0.35, -0.15, -0.95, 0.95), one_hand=True, feet=air(0.5, 0.5),
                  air=True), snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=4, size=2.0, count=18, dur=0.55, color="main", motif="bolt"),
              FX("cone", anchor="front", length=12, angle=50, dur=0.4, color="second"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.16, S(lt=(-12, 34, 0), lt_p=(0, -0.85, 0), ut=(-2, 16, 0), head=(6, -24, 0), R=(0.2, -0.35, -0.9, 0.9),
                  aim=(0.3, 0.4, 0.85), L=(0.4, -0.35, -0.85, 0.9), one_hand=True, feet=wide(1.1, -0.2)),
          ease="in", hold=0.25, mark="Land"),
    ], notes="The stock shove: coiled with the butt at his hip, a hop, the stock driven in; 0.35 s stagger."),
]

# =========================================================================================== Z: Thunder Down the Hollow
# the bowler's finish on one leg, ball arm reaching after it: the ready pose held through the recast window
Z_FINISH = S(lt=(-18, -4, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(10, 0, 0), L=(0.15, 0.55, -0.8, 0.85),
             R=(0.95, 0.0, 0.2, 0.95), aim=(0.4, -0.3, 0.85), one_hand=True,
             feet={"R": (0.4, -0.7, 0), "L": (0.9, 1.15, 0.9, 20)})
Z = Move(
    tap=Clip([
        # he eyes the lane, the ball cradled in his left hand, the gun trailing in his right: thunder mutters
        K(0.16, S(lt=(-8, -12, 0), lt_p=(0, -0.35, 0), ut=(-4, -6, 0), head=(4, 12, 0), L=(0.05, -0.15, -0.6, 0.5),
                  R=(0.35, -0.9, 0.15, 0.95), aim=(0.2, -0.45, 0.85), one_hand=True, feet=stand(0.6)),
          ease="inout", hold=0.04, sfx=[KID + "thunder_roll"],
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="main"),
              FX("lightning", anchor="hand_l", dist=0, count=4, dur=0.3, color="main")]),
        # the push-away on the first step
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), L=(-0.05, -0.2, -1, 0.85),
                  R=(0.8, -0.5, 0.1, 0.95), aim=(0.4, -0.2, 0.9), one_hand=True, feet=lunge("L", 0.8)),
          ease="inout"),
        # the backswing: ball arm high behind, sliding foot forward, trembling
        K(0.2, S(lt=(-30, 14, 0), lt_p=(0, -0.85, 0), ut=(-10, 10, 0), head=(18, -6, 0), L=(-0.25, 0.45, 1, 0.95),
                 R=(0.95, -0.05, -0.15, 0.95), aim=(0.55, 0.35, 0.75), one_hand=True, feet=lunge("R", 1.4)),
          label="gather", hold=0.1, tremble=1.6,
          fx=[FX("charge", anchor="hand_l", size=2.8, dur=0.4, color="main")]),
        # the roll: deep slide, the ball released at the floor with a thunderclap (70 studs along the ground)
        K(0.1, S(lt=(-36, -6, 0), lt_p=(0, -1.15, 0), ut=(-12, -4, 0), head=(24, 4, 0), L=(0.1, -0.8, -0.6, 0.86),
                 R=(0.95, 0.1, 0.2, 0.95), aim=(0.4, -0.3, 0.85), one_hand=True,
                 feet={"R": (0.5, -1.7, 0), "L": (0.85, 1.35, 0.05, 30)}),
          snap=0.15, hit=(0.0, 0.3), tier="Medium", mark="Release", label="release", sfx=[KID + "ball_roll"],
          fx=[FX("projectile", anchor="hand_l", size=4.6, range=70, speed=95, trail=True, impact=True,
                 color="dark", motif="bolt"),
              FX("lightning", anchor="front", dist=12, count=5, dur=0.35, color="main"),
              FX("burst", anchor="hand_l", size=2.4, count=22, dur=0.6, color="main", motif="bolt"),
              FX("ring", anchor="front", dist=4, radius=10, width=1.4, dur=0.5, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the bowler's finish, on one leg, ball arm reaching after it while it thunders away
        K(0.2, Z_FINISH, hold=0.1,
          fx=[FX("trail", anchor="front", dist=10, dur=0.6, width=3.0, afterimages=0, color="main")]),
        Cut("Echo Down the Hollow", window=0.7, on_hit=True,
            strike=strike("line", knock="down", power=5, reach=70, width=10),
            notes="He cups an ear and stamps: the thunder echoes back up the lane, striking everyone the ball "
                  "toppled again (tier 1, +4 Years, topple refreshed 0.5 s). Skip it to keep the 20% refund."),
        # he cups his ear to the echo far down the hollow, grinning
        K(0.16, S(lt=(4, 0, -6), lt_p=(0, -0.25, 0), ut=(2, -8, -6), head=(4, 18, -12), L=(0.7, 0.7, 0.05, 0.65),
                  R=(0.4, -0.85, 0.15, 0.95), aim=(0.2, -0.4, 0.9), one_hand=True, feet=stand(0.65)),
          ease="inout", hold=0.1, sfx=[KID + "echo"],
          fx=[FX("ring", anchor="front", dist=55, radius=10, width=1.6, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=55, size=3.0, count=20, dur=0.6, color="second", motif="spark")]),
        # ...and stamps the gun butt down: the echo comes thundering back up the lane
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, -4, 0), head=(8, 6, 0), L=(0.65, 0.55, -0.2, 0.7),
                 R=(0.3, -0.75, -0.35, 0.92), aim=(0.05, -1, -0.15), one_hand=True, feet=wide(0.95)),
          ease="in", snap=0.15, hit=(0.0, 0.25), tier="Light", payoff=True, sfx=[KID + "butt_stamp"],
          fx=[FX("lightning", anchor="front", dist=30, count=5, dur=0.4, color="main"),
              FX("burst", anchor="front", dist=18, size=3.0, count=22, dur=0.6, color="main", motif="bolt"),
              FX("burst", anchor="front", dist=40, size=3.4, count=24, dur=0.7, color="second", motif="spark"),
              FX("shake", intensity=0.4, dur=0.3)]),
        K(0.18, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, -4, 0), head=(4, 8, 0), L=(0.55, 0.35, -0.3, 0.65),
                  R=(0.35, -0.8, -0.25, 0.92), aim=(0.05, -1, -0.1), one_hand=True, feet=wide(0.9)),
          ease="inout", hold=0.08),
        Tail("A pleased little skip, and the gun goes up on his shoulder."),
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, 0.7, 0), ut=(4, 0, 0), R=(0.35, 0.35, 0.05, 0.5), aim=(0.05, 0.4, 0.9),
                  L=(-0.6, -0.4, -0.3, 0.7), one_hand=True, feet=air(0.45, 0.5), air=True)),
        K(0.2, S(lt=(-2, 6, 0), lt_p=(0, -0.3, 0), ut=(2, 4, 0), R=(0.35, 0.4, 0.05, 0.48), aim=(0.05, 0.45, 0.9),
                 L=(-0.35, -0.6, -0.35, 0.6), one_hand=True, feet=stand(0.7)), ease="in", hold=0.3, mark="Land"),
    ], notes="Left-handed ninepin delivery: push-away, backswing, slide and roll at 0.83 s, the one-legged finish "
             "(stage 1, 1.13 s); recast on hit: Echo Down the Hollow (an ear cupped, the butt stamped, the thunder "
             "rolls back up the lane); tail: a skip, the gun on his shoulder."),
    # the hold: the ball spun off the fingers; it hooks back toward him after 50 studs and passes twice
    release=Clip([
        K(0.1, S(lt=(-36, -16, 0), lt_p=(0, -1.15, 0), ut=(-12, -10, 0), head=(24, 8, 0), L=(0.3, -0.8, -0.5, 0.86),
                 R=(0.95, 0.1, 0.2, 0.95), aim=(0.4, -0.3, 0.85), one_hand=True,
                 feet={"R": (0.5, -1.7, 0), "L": (0.85, 1.35, 0.05, 30)}),
          snap=0.15, hit=(0.0, 0.3), tier="Medium", mark="Release", sfx=[KID + "ball_roll"],
          fx=[FX("projectile", anchor="hand_l", size=5.4, range=50, speed=80, trail=True, impact=True,
                 color="dark", motif="bolt"),
              FX("lightning", anchor="front", dist=12, count=5, dur=0.35, color="main"),
              FX("burst", anchor="hand_l", size=2.6, count=24, dur=0.6, color="main", motif="bolt"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he leans after it, coaxing the hook round with his whole body
        K(0.3, S(lt=(-14, 18, -10), lt_p=(0, -0.55, 0), ut=(-4, 14, -8), head=(8, 10, 0), L=(-0.7, 0.2, -0.6, 0.85),
                 R=(0.9, -0.2, 0.2, 0.95), aim=(0.4, -0.3, 0.85), one_hand=True, feet=wide(1.0)),
          ease="inout", hold=0.35, tremble=0.8,
          fx=[FX("trail", anchor="front", dist=20, dur=0.8, width=3.4, afterimages=0, color="main")]),
        # it comes thundering back past him: he wheels to watch it go by, gun pointing after it
        K(0.22, S(lt=(-6, -40, 0), lt_p=(0, -0.45, 0), ut=(0, -20, 0), head=(4, -20, 0), L=(0.6, 0.1, 0.3, 0.75),
                  R=(0.8, 0.1, 0.55, 0.95), aim=(0.6, 0.05, 0.8), one_hand=True, feet=wide(1.0)),
          ease="inout", hit=(0.0, 0.4), tier="Medium", mark="VFX_Hook",
          fx=[FX("lightning", anchor="front", dist=15, count=5, dur=0.4, color="main"),
              FX("burst", anchor="front", dist=10, size=3.4, count=26, dur=0.7, color="main", motif="bolt"),
              FX("shake", intensity=0.45, dur=0.3)]),
        K(0.3, S(lt=(-2, 6, 0), lt_p=(0, -0.3, 0), ut=(2, 4, 0), R=(0.35, 0.4, 0.05, 0.48), aim=(0.05, 0.45, 0.9),
                 L=(-0.35, -0.6, -0.35, 0.6), one_hand=True, feet=stand(0.7)), ease="inout", hold=0.35),
    ], notes="Hold: the ball spun off his fingers; he leans to coax the hook, and wheels to watch it thunder back "
             "past him (two passes)."),
    strike=strike("line", knock="down", power=7, at="Release", reach=70, width=8),
    release_strike=strike("line", knock="none", power=6, reach=50, width=8),
    hold_fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.4, loop=True, color="main"),
             FX("lightning", anchor="hand_l", dist=0, count=4, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=6, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== X: The Stranger's Keg
KEG_HIGH = S(lt=(16, -10, 10), lt_p=(0, -0.35, 0), ut=(12, 0, 8), head=(-10, 0, -8), R=(0.25, 1, 0.25, 0.85),
             aim=(0.6, 0.6, 0.5), L=(-0.15, 1, 0.25, 0.85), one_hand=True, feet=lunge("R", 0.6))
# the scramble: the keg on his right shoulder, both hands up to it, bent forward, one knee up then the other
SCRAMBLE_A = S(lt=(-16, -6, 0), lt_p=(0, -0.3, 0), ut=(-6, -4, -6), head=(10, 4, 0), R=(0.3, 0.8, 0.1, 0.5),
               aim=(0.3, 0.9, 0.2), L=(0.25, 0.75, -0.1, 0.58), one_hand=True, feet=one_leg("L", 0.6))
SCRAMBLE_B = S(lt=(-18, 6, 0), lt_p=(0, -0.36, 0), ut=(-6, 4, -6), head=(10, -4, 0), R=(0.3, 0.8, 0.1, 0.5),
               aim=(0.3, 0.9, 0.2), L=(0.25, 0.75, -0.1, 0.58), one_hand=True, feet=one_leg("R", 0.6))
X = Move(
    tap=Clip([
        # the deadlift: squat, hug the keg at the floor, strain
        K(0.2, S(lt=(-28, 0, 0), lt_p=(0, -1.2, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.3, -0.8, -0.5, 0.78),
                 aim=(0.6, 0.2, -0.75), L=(-0.3, -0.8, -0.5, 0.78), one_hand=True, feet=squat(1.05)),
          ease="inout", hold=0.08, tremble=1.8, sfx=[KID + "keg_creak"],
          fx=[FX("charge", anchor="hands", size=2.2, dur=0.5, color="main")]),
        # clean it up to his chest
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(8, 0, 0), R=(0.35, -0.2, -0.6, 0.45), aim=(0.5, 0.6, -0.6),
                  L=(-0.35, -0.2, -0.6, 0.45), one_hand=True, feet=wide(0.85))),
        # overhead, wobbling: he totters left with the weight of it...
        K(0.16, S(lt=(14, 8, -10), lt_p=(0, -0.3, 0), ut=(12, 0, -6), head=(-10, 0, 8), R=(0.2, 1, 0.15, 0.88),
                  aim=(0.6, 0.6, 0.5), L=(-0.2, 1, 0.15, 0.88), one_hand=True, feet=wide(0.9)), tremble=2.4,
          fx=[FX("burst", anchor="hands", size=1.4, count=10, dur=0.5, color="main", motif="bubble")]),
        # ...and right
        K(0.14, KEG_HIGH, ease="inout", label="gather", hold=0.04, tremble=2.0),
        # the heave: both arms whip forward, a long step, the keg tumbles away end over end (50 studs)
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.75, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.25, 0.35, -0.9, 0.95),
                 aim=(0.3, 0.9, 0.3), L=(-0.25, 0.35, -0.9, 0.95), one_hand=True, feet=lunge("L", 1.6)),
          snap=0.2, hit=True, tier="Medium", mark="Release", label="release",
          fx=[FX("projectile", anchor="hands", size=5.2, range=50, speed=70, lob=True, trail=True, impact=True,
                 color="main", motif="drop"),
              FX("burst", anchor="hands", size=1.8, count=14, dur=0.5, color="core", motif="bubble"),
              FX("shake", intensity=0.35, dur=0.25)]),
        # bent over in the follow-through, watching it fly: the ready pose
        K(0.18, S(lt=(-30, 0, 0), lt_p=(0, -0.8, 0), ut=(-14, 0, 0), head=(22, 0, 0), R=(0.25, -0.3, -0.9, 0.95),
                  aim=(0.2, 0.4, -0.95), L=(-0.25, -0.3, -0.9, 0.95), one_hand=True, feet=lunge("L", 1.5)),
          hold=0.06),
        Cut("Hic!", window=0.7, on_hit=True,
            strike=strike("circle", knock="none", power=4, radius=14, centre=50),
            notes="A hiccup: the spilled Hollands bubbles up again under everyone it drenched (tier 1, +4 Years, the "
                  "doze stretched 0.4 s). Skip it to keep the 20% refund."),
        # the hiccup: a jolt up onto his toes, hand over his mouth; bubbles pop in the splash far off
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(-6, 0, 0), L=(0.85, 0.4, -0.35, 0.88),
                 R=(0.4, -0.7, -0.2, 0.9), aim=(0.1, -1, 0.05), one_hand=True, feet=tiptoe(0.55)), snap=0.3,
          hit=(0.0, 0.2), tier="Light", payoff=True, sfx=[KID + "hiccup"],
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=0.6, color="core", motif="bubble"),
              FX("burst", anchor="front", dist=50, size=5.0, count=36, dur=1.0, color="core", motif="bubble"),
              FX("ring", anchor="front", dist=50, radius=14, width=1.6, dur=0.6, color="main"),
              FX("lightning", anchor="head", dist=0, count=4, dur=0.2, color="main")]),
        K(0.2, S(lt=(-2, -6, 4), lt_p=(0, -0.3, 0), ut=(2, -2, 4), head=(-8, 0, 6), L=(0.5, 0.1, -0.4, 0.7),
                 R=(0.45, -0.5, -0.3, 0.75), aim=(0.15, -1, -0.1), one_hand=True, feet=stand(0.75)), ease="inout",
          hold=0.06),
        Tail("He sways and leans on the gun like a walking stick, bubbles drifting off him."),
        K(0.35, S(lt=(-4, -8, 8), lt_p=(0, -0.4, 0), ut=(0, -4, 6), head=(-12, 0, 8), R=(0.5, -0.3, -0.35, 0.6),
                  aim=(0.15, -1, -0.1), L=(-0.3, -0.75, -0.2, 0.7), one_hand=True, feet=stand(0.75)), ease="inout",
          hold=0.4, tremble=0.5,
          fx=[FX("burst", anchor="root", size=2.0, count=12, dur=1.4, color="main", motif="bubble")]),
    ], notes="Deadlift, the keg tottering overhead, the heave at 0.95 s and the follow-through (stage 1, 1.19 s); "
             "recast on hit: Hic! (the splash bubbles up again); tail: a lean on the gun."),
    # the hold: the keg on his shoulder, scrambling up or along any slope or wall (game code moves him 40 studs)
    charge=Clip([
        K(0, SCRAMBLE_A, mark="VFX_ChargeLoop", sfx=[KID + "keg_creak"],
          fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=2, color="main")]),
        K(0.2, SCRAMBLE_B, ease="inout",
          fx=[FX("burst", anchor="feet", size=1.4, count=8, dur=0.4, color="second", motif="dust")]),
        K(0.2, SCRAMBLE_A, ease="inout",
          fx=[FX("burst", anchor="feet", size=1.4, count=8, dur=0.4, color="second", motif="dust")]),
        K(0.2, SCRAMBLE_B, ease="inout"),
        K(0.2, SCRAMBLE_A, ease="inout",
          fx=[FX("burst", anchor="feet", size=1.4, count=8, dur=0.4, color="second", motif="dust")]),
    ], loop=True, notes="Hold loop: the keg on his shoulder, bent double, scrambling knees-up along a slope or wall."),
    # ...and slammed down where he stops: a 16-stud splash
    release=Clip([
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.1, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.2, 1, 0.1, 0.9),
                  aim=(0.6, 0.6, 0.5), L=(-0.2, 1, 0.1, 0.9), one_hand=True, feet=tiptoe(0.7)), ease="out",
          hold=0.06, tremble=1.6),
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.25, -0.6, -0.75, 0.9),
                 aim=(0.3, 0.6, -0.8), L=(-0.25, -0.6, -0.75, 0.9), one_hand=True, feet=squat(1.05)), ease="in",
          snap=0.2, hit=True, tier="Medium", mark="Impact", sfx=[KID + "keg_burst"],
          fx=[FX("ring", anchor="front", dist=3, radius=16, width=2.4, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=3, size=6.0, count=44, dur=1.2, color="main", motif="drop"),
              FX("burst", anchor="front", dist=3, size=4.0, count=26, dur=1.6, color="core", motif="bubble"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.22, S(lt=(-22, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.25, -0.6, -0.75, 0.9),
                  aim=(0.3, 0.6, -0.8), L=(-0.25, -0.6, -0.75, 0.9), one_hand=True, feet=squat(1.05)), hold=0.2),
        K(0.35, S(lt=(-4, -8, 8), lt_p=(0, -0.4, 0), ut=(0, -4, 6), head=(-12, 0, 8), R=(0.5, -0.3, -0.35, 0.6),
                  aim=(0.15, -1, -0.1), L=(-0.3, -0.75, -0.2, 0.7), one_hand=True, feet=stand(0.75)), ease="inout",
          hold=0.35, tremble=0.5),
    ], notes="Hold release: the keg hoisted from his shoulder and slammed down where he stopped (16-stud splash)."),
    strike=strike("circle", knock="none", power=9, radius=14, centre=50),
    release_strike=strike("circle", knock="none", power=9, radius=16, centre=3),
    release_motion=False,
    hold_fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=1.2, count=6, dur=0.4, loop=True, color="core", motif="bubble")],
)

# =========================================================================================== C: Asleep in the Glen
SITTING = S(lt=(16, 0, 0), lt_p=(0, -2.6, 0), ut=(-6, 0, 0), head=(-20, 0, 10), R=(0.55, -0.3, -0.45, 0.62),
            aim=(0.1, 1, 0.15), L=(-0.25, -0.75, -0.55, 0.65), one_hand=True, legs=LEGS_OUT)
SNORE_IN = S(lt=(22, 0, 0), lt_p=(0, -2.6, 0), ut=(4, 0, 0), head=(-6, 0, 16), R=(0.55, -0.3, -0.45, 0.62),
             aim=(0.1, 1, 0.2), L=(-0.25, -0.75, -0.5, 0.65), one_hand=True, legs=LEGS_OUT)
SNORE_OUT = S(lt=(12, 0, 0), lt_p=(0, -2.6, 0), ut=(-12, 0, 0), head=(-28, 0, -10), R=(0.55, -0.35, -0.45, 0.62),
              aim=(0.15, 1, 0.1), L=(-0.25, -0.8, -0.5, 0.65), one_hand=True, legs=LEGS_OUT)
C = Move(
    tap=Clip([
        # a jaw-cracking yawn up on his toes: the doze starts at the press, the seasons flood the 35-stud glen
        K(0.2, S(lt=(16, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.3, 1, 0.1, 0.95),
                 aim=(-0.9, 0.3, 0.1), L=(-0.35, 1, 0.1, 0.95), one_hand=True, feet=tiptoe(0.6)), ease="inout",
          hold=0.05, sfx=[KID + "yawn"],
          fx=[FX("zone", anchor="feet", radius=35, dur=1.6, runes=True, color="main"),
              FX("burst", anchor="head", size=1.4, count=10, dur=0.8, color="second", motif="leaf")]),
        # he flops down on the knoll, legs out, the gun propped at his shoulder
        K(0.25, SITTING, ease="in", label="gather",
          fx=[FX("aura", anchor="root", size=1.6, dur=1.4, color="second")]),
        # snore: the chest rises (spring leaves whirl past)...
        K(0.3, SNORE_IN, ease="inout", sfx=[KID + "snore"],
          fx=[FX("burst", anchor="head", size=1.2, count=8, dur=0.9, color="core", motif="bubble"),
              FX("burst", anchor="feet", size=5.0, count=30, dur=1.0, color="main", motif="leaf")]),
        # ...and falls, head lolling onto his chest; winter flickers past
        K(0.3, SNORE_OUT, ease="inout",
          fx=[FX("burst", anchor="feet", size=5.0, count=30, dur=1.0, color="second", motif="snow"),
              FX("ring", anchor="feet", radius=30, width=1.2, dur=0.8, color="second")]),
        # he wakes with a start at 1.2 s, arms flung wide
        K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -2.6, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(1, 0.35, -0.2, 0.95),
                 aim=(0.3, 0.9, 0.3), L=(-1, 0.35, -0.2, 0.95), one_hand=True, legs=LEGS_OUT), ease="out",
          label="release", mark="VFX_Wake"),
        # up through a kneel...
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -1.1, 0), ut=(-4, 0, 0), R=(0.4, -0.3, -0.6, 0.7), aim=(0.1, -1, -0.1),
                  L=(-0.4, -0.5, -0.6, 0.7), one_hand=True, feet=squat(1.0))),
        # ...into the great stretch: the 15-stud mist ring bursts off him
        K(0.1, S(lt=(18, 0, 0), lt_p=(0, 0.0, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.55, 0.85, 0.1, 0.95),
                 aim=(-0.5, 0.8, 0.3), L=(-0.55, 0.85, 0.1, 0.95), one_hand=True, feet=tiptoe(0.65)),
          snap=0.15, hit=True, tier="Medium", sfx=[KID + "mist_ring"],
          fx=[FX("ring", anchor="feet", radius=15, width=3.0, count=2, dur=0.7, color="second"),
              FX("burst", anchor="root", size=4.0, count=34, dur=1.2, color="second", motif="leaf"),
              FX("cyclone", anchor="root", radius=12, height=10, dur=0.8, color="main"),
              FX("shake", intensity=0.45, dur=0.3)]),
        Tail("He scratches his head with the gun on his shoulder, leaves still drifting down."),
        K(0.3, S(lt=(-4, 10, 6), lt_p=(0, -0.35, 0), ut=(0, 6, 4), head=(-6, -6, 10), R=(0.35, 0.35, 0.05, 0.5),
                 aim=(0.05, 0.4, 0.9), L=(-0.25, 0.95, 0.1, 0.55), one_hand=True, feet=stand(0.7)), ease="inout",
          hold=0.45, tremble=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=24, dur=1.8, color="main", motif="leaf")]),
    ], notes="A yawn and he flops onto the knoll; he snores the seasons by for exactly 1.2 s, wakes with a start and "
             "comes up into the stretch that bursts the mist ring (1.49 s); tail: scratches his head."),
    # the hold: sleeping on, up to 3 s, the glen growing to 50 studs
    charge=Clip([
        K(0, SITTING, mark="VFX_ChargeLoop"),
        K(0.5, SNORE_IN, ease="inout", hold=0.1, sfx=[KID + "snore"],
          fx=[FX("burst", anchor="head", size=1.2, count=8, dur=0.9, color="core", motif="bubble"),
              FX("burst", anchor="feet", size=6.0, count=30, dur=1.0, color="main", motif="leaf")]),
        K(0.5, SNORE_OUT, ease="inout", hold=0.1,
          fx=[FX("burst", anchor="feet", size=6.0, count=30, dur=1.0, color="second", motif="snow")]),
    ], loop=True, notes="Hold loop: asleep on the knoll, a snore every 1.2 s while the seasons whirl past."),
    strike=strike("circle", knock="back", power=8, radius=15),
    hold_fx=[FX("zone", anchor="feet", radius=50, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="head", size=1.0, count=4, dur=0.4, loop=True, color="core", motif="bubble"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Hudson's Crew at Ninepins
V_STAMP = S(lt=(-16, -26, 0), lt_p=(0, -0.95, 0), ut=(-6, -16, 0), R=(0.65, -0.3, -0.7, 0.95),
            aim=(0.5, 0.25, -0.85), L=(-0.7, -0.5, -0.1, 0.8), one_hand=True, feet=wide(1.1))
V = Move(
    tap=Clip([
        # a long pull at the flagon, head back; the 1 s amber marker spreads where the hollow will open
        K(0.2, S(lt=(10, 6, 0), lt_p=(0, -0.3, 0), ut=(14, 4, 0), head=(-24, 0, 0), L=(0.85, 0.45, -0.3, 0.85),
                 R=(0.35, -0.9, 0.05, 0.95), aim=(0.2, -0.5, 0.85), one_hand=True, feet=stand(0.6)), ease="inout",
          hold=0.1, sfx=[KID + "flagon", KID + "hollow_open"],
          fx=[FX("darken", intensity=0.35, dur=3.4),
              FX("zone", anchor="front", dist=30, radius=40, dur=1.6, runes=True, color="main"),
              FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.5, color="main", motif="bubble")]),
        # the captain's signal: the gun hoisted high on one leg, the ghostly crew rise on the rim
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.3, 0.9, -0.2, 0.95),
                 aim=(-0.3, 0.85, 0.4), L=(-0.7, 0.1, -0.4, 0.8), one_hand=True, feet=one_leg("L", 1.0)),
          label="gather", hold=0.31, tremble=1.4,
          fx=[FX("hero", shape="army", species="ghosts", anchor="feet", dist=30, size=40, strike=0.5, dur=3.2,
                 color="second", color2="main")]),
        # "Bowl!" at 1.0 s: the gun swept down to point into the hollow; the nine balls start to roll
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.25, -0.45, -0.85, 0.95),
                  aim=(-0.05, 0.1, -1), L=(-0.8, -0.2, 0.4, 0.8), one_hand=True, feet=lunge("L", 1.5)),
          snap=0.2, hit=(0.0, 0.2), tier="Light", label="release", mark="VFX_Bowl",
          fx=[FX("ring", anchor="front", dist=30, radius=40, width=2.2, dur=0.7, color="main"),
              FX("lightning", anchor="front", dist=30, count=5, dur=0.35, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # he stamps the time as the balls thunder through: right knee up...
        K(0.14, S(lt=(4, -16, 8), lt_p=(0, -0.2, 0), ut=(6, -10, 0), R=(0.65, 0.3, -0.6, 0.9),
                  aim=(0.3, 0.75, -0.55), L=(-0.85, 0.1, 0.1, 0.85), one_hand=True, feet=one_leg("L", 1.1))),
        # ...and stamp, the gun pointing right-front: the ready pose
        K(0.12, V_STAMP, ease="in", hit=(0.0, 0.1), tier="Light", hold=0.12, sfx=[KID + "butt_stamp"],
          fx=[FX("lightning", anchor="front", dist=26, count=5, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=26, size=3.0, count=20, dur=0.6, color="main", motif="bolt"),
              FX("shake", intensity=0.35, dur=0.2)]),
        Cut("Crash the Pins", window=0.8,
            strike=strike("circle", knock="down", power=10, radius=40, centre=30),
            notes="Call the strike: nine giant pins crash down across the hollow, toppling everyone in it at once "
                  "(tier 1, 0.6 s knockdown; Grey-Bearded +1 tier) and ending the barrage early. Or let the balls "
                  "keep rolling for up to 4 hits each."),
        # a cheering hop, the gun up in both hands
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, 1.4, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.3, 0.95, -0.15, 0.95),
                 aim=(0.95, 0.25, 0.0), L=(-0.3, 0.95, -0.15, 0.95), one_hand=True, feet=air(0.6, 0.8), air=True),
          fx=[FX("lightning", anchor="front", dist=30, count=5, dur=0.35, color="main", sky=True)]),
        # the nine pins crash: he lands and rams the gun butt-down two-handed
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -1.2, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.1, -0.55, -0.8, 0.95),
                  aim=(0, -1, -0.1), feet=squat(1.1)), ease="in", hit=True, tier="Heavy", payoff=True,
          mark="Impact", sfx=[KID + "pins_crash"],
          fx=[FX("spikes", anchor="front", dist=30, pattern="ring", length=40, count=9, height=12, dur=1.2,
                 color="second"),
              FX("lightning", anchor="front", dist=30, count=5, dur=0.4, color="main", sky=True),
              FX("ring", anchor="front", dist=30, radius=40, width=3.0, count=2, dur=0.8, color="main"),
              FX("debris", anchor="front", dist=30, count=20, size=2.0, dur=1.4),
              FX("shake", intensity=0.8, dur=0.45)]),
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.12, -0.5, -0.8, 0.92),
                 aim=(0, -1, -0.1), feet=squat(1.05)), hold=0.1),
        Tail("He leans on the gun and laughs, a hand on his belly, while the ghostly crew fade from the rim."),
        K(0.35, S(lt=(8, 0, 4), lt_p=(0, -0.4, 0), ut=(12, 0, 0), head=(-14, 0, 6), R=(0.45, -0.35, -0.4, 0.62),
                  aim=(0.1, -1, -0.1), L=(0.6, -0.6, -0.5, 0.92), one_hand=True, feet=stand(0.75)), ease="inout",
          hold=0.5, tremble=1.2,
          fx=[FX("burst", anchor="front", dist=30, size=5.0, count=30, dur=1.6, color="second", motif="spark")]),
    ], notes="A pull at the flagon over the 1 s amber marker, the captain's signal, 'Bowl!' at 1.0 s and a stamp "
             "in time with the thunder (stage 1, 1.26 s); recast: Crash the Pins (a hop and a two-handed butt-slam, "
             "nine giant pins fall); tail: he leans on the gun and laughs."),
    # the hold: the captain's one giant ball down a 70-stud lane, 16 studs wide
    release=Clip([
        # the gun swung down and back like a bowler's arm...
        K(0.2, S(lt=(-18, 22, 0), lt_p=(0, -0.7, 0), ut=(-8, 16, 0), head=(12, -14, 0), R=(0.8, -0.2, 0.6, 0.95),
                 aim=(0.4, -0.2, 0.9), L=(-0.7, 0.3, -0.5, 0.85), one_hand=True, feet=lunge("L", 1.3)),
          ease="inout", hold=0.12, tremble=1.4, sfx=[KID + "thunder_roll"],
          fx=[FX("charge", anchor="tip", size=3.2, dur=0.4, color="main")]),
        # ...and swept through low along the lane: the captain's giant ball thunders out past him
        K(0.12, S(lt=(-30, -10, 0), lt_p=(0, -1.0, 0), ut=(-12, -6, 0), head=(20, 4, 0), R=(0.15, -0.55, -0.85, 0.95),
                  aim=(0, -0.3, -1), L=(-0.85, 0.2, 0.3, 0.8), one_hand=True, feet=lunge("L", 1.6)),
          snap=0.2, hit=(0.0, 0.6), tier="Heavy", mark="Release", sfx=[KID + "ball_roll"],
          fx=[FX("projectile", anchor="feet", size=6.8, range=70, speed=70, trail=True, impact=True, color="dark",
                 motif="bolt"),
              FX("lightning", anchor="front", dist=20, count=5, dur=0.4, color="main", sky=True),
              FX("ring", anchor="front", dist=6, radius=16, width=2.4, dur=0.6, color="main"),
              FX("shake", intensity=0.7, dur=0.4)]),
        K(0.3, S(lt=(-16, -6, 0), lt_p=(0, -0.7, 0), ut=(-4, -4, 0), head=(10, 0, 0), R=(0.2, -0.3, -0.9, 0.95),
                 aim=(0, 0.1, -1), L=(-0.7, -0.4, 0.2, 0.8), one_hand=True, feet=lunge("L", 1.4)), ease="inout",
          hold=0.4,
          fx=[FX("trail", anchor="front", dist=20, dur=1.0, width=6.0, afterimages=0, color="main"),
              FX("spikes", anchor="front", dist=60, pattern="ring", length=30, count=9, height=12, dur=1.2,
                 color="second", delay=0.5)]),
        K(0.35, S(lt=(8, 0, 4), lt_p=(0, -0.4, 0), ut=(12, 0, 0), head=(-14, 0, 6), R=(0.45, -0.35, -0.4, 0.62),
                  aim=(0.1, -1, -0.1), L=(0.6, -0.6, -0.5, 0.92), one_hand=True, feet=stand(0.75)), ease="inout",
          hold=0.4, tremble=1.2),
    ], notes="Hold: the captain's giant ball: the gun swung back like a bowler's arm and swept low down the 70-stud "
             "lane; the pins fall at the far end; he laughs on his gun."),
    strike=strike("circle", knock="down", power=8, radius=40, centre=30),
    release_strike=strike("line", knock="down", power=10, reach=70, width=16),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=30, dur=0.4, loop=True, color="main"),
             FX("lightning", anchor="front", dist=30, count=4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: The Sign Over the Inn
LIE = dict(lt_p=(0, -2.6, 0), R=(-0.38, 0.14, -0.91, 0.95), aim=(0.35, 0.5, -0.8), L=(0.38, 0.14, -0.91, 0.95),
           one_hand=True, legs=LYING)
F = Move(
    tap=Clip([
        # the roll of thunder (1.2 s): he looks up at the sky, a hand cupped to his ear
        K(0.3, S(lt=(10, -10, 0), lt_p=(0, -0.3, 0), ut=(8, -6, 0), head=(-26, 10, 0), L=(0.7, 0.7, 0.05, 0.65),
                 R=(0.4, -0.85, 0.1, 0.95), aim=(0.2, -0.5, 0.85), one_hand=True, feet=stand(0.65)), ease="inout",
          hold=0.3, tremble=0.8, mark="SuperArmorStart@-0.3", sfx=[KID + "thunder_roll"],
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("lightning", anchor="feet", dist=30, count=5, dur=0.4, color="main", sky=True),
              FX("ring", anchor="feet", radius=70, width=2.0, dur=1.2, color="second"),
              FX("shake", intensity=0.3, dur=1.0)]),
        # he lowers himself, a hand reaching back for the ground...
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -1.2, 0), ut=(-4, 0, 0), R=(0.4, -0.5, -0.6, 0.7), aim=(-1, 0.1, -0.1),
                 L=(-0.5, -0.8, 0.3, 0.9), one_hand=True, feet=squat(1.0)), ease="inout"),
        # ...and sits, gun across his lap, as the thunder dies away (1.2 s)
        K(0.3, S(lt=(14, 0, 0), lt_p=(0, -2.6, 0), ut=(-4, 0, 0), head=(-8, 0, 0), R=(0.4, -0.55, -0.6, 0.7),
                 aim=(-1, 0, -0.1), L=(-0.4, -0.55, -0.6, 0.7), one_hand=True, legs=LEGS_OUT), ease="inout",
          fx=[FX("field", anchor="feet", radius=70, dur=3.4, color="main")]),
        # and lies flat, the gun for a pillow under his folded arms: twenty years begin
        K(0.25, S(lt=(80, 0, 0), head=(-8, 0, 0), **LIE), ease="inout", sfx=[KID + "seasons"],
          fx=[FX("hero", shape="emblem", species="clock", anchor="feet", dist=0, size=60, strike=3.38, dur=4.2,
                 color="main", color2="second"),
              FX("aura", anchor="root", size=1.8, dur=2.8, color="second")]),
        # twenty years in three snores: spring leaves, summer brambles, winter snow
        K(0.55, S(lt=(84, 0, 0), ut=(6, 0, 0), head=(-14, 0, 0), **LIE), ease="inout", hold=0.3,
          sfx=[KID + "snore"],
          fx=[FX("burst", anchor="feet", size=8.0, count=40, dur=1.2, color="main", motif="leaf"),
              FX("burst", anchor="head", size=1.2, count=8, dur=0.8, color="core", motif="bubble")]),
        K(0.55, S(lt=(78, 0, 0), ut=(-4, 0, 0), head=(-4, 0, 10), **LIE), ease="inout", hold=0.3,
          sfx=[KID + "snore"],
          fx=[FX("spikes", anchor="feet", pattern="ring", length=50, count=10, height=8, dur=1.2, color="accent"),
              FX("burst", anchor="head", size=1.6, count=10, dur=1.0, color="core", motif="smoke")]),
        K(0.55, S(lt=(84, 0, 0), ut=(6, 0, 0), head=(-14, 0, -6), **LIE), ease="inout", hold=0.3,
          sfx=[KID + "snore"],
          fx=[FX("burst", anchor="feet", size=8.0, count=40, dur=1.2, color="second", motif="snow"),
              FX("rays", anchor="feet", radius=40, count=8, height=160, dur=1.8, color="second")]),
        # bolt upright at 4.2 s as the sky splits
        K(0.13, S(lt=(-6, 0, 0), lt_p=(0, -2.6, 0), ut=(4, 0, 0), head=(10, 0, 0), R=(0.6, -0.1, -0.6, 0.8),
                  aim=(-0.5, 0.8, 0.1), L=(-0.9, 0.3, -0.2, 0.9), one_hand=True, legs=LEGS_OUT), snap=0.2,
          mark="VFX_Wake",
          fx=[FX("flash", intensity=0.5, dur=0.15, color="core"),
              FX("lightning", anchor="feet", dist=20, count=5, dur=0.35, color="second", sky=True)]),
        # he springs up through a crouch...
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -1.1, 0), ut=(-8, 0, 0), R=(0.3, -0.5, -0.6, 0.75), aim=(0.1, 0.8, -0.3),
                  L=(-0.3, -0.5, -0.6, 0.75), feet=squat(1.0))),
        # ...and leaps, the gun thrust two-handed at the sky
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.2, 0.9, -0.35, 0.9),
                  aim=(-0.1, 0.98, 0.15), feet=air(0.5, 0.7), air=True), mark="VFX_Jump", hold=0.1, tremble=1.5,
          fx=[FX("charge", anchor="tip", size=6.0, dur=0.3, color="second")]),
        # the sky cracks with gold thunder as he lands wide, the gun held up crosswise to catch it
        K(0.12, S(lt=(-8, 0, 0), lt_p=(0, -1.0, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.38, 0.9, -0.15, 0.95),
                  aim=(-1, 0.05, 0.0), feet=wide(1.15)), ease="in", snap=0.2, hit=True, tier="Ultimate", payoff=True,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.3"], sfx=[KID + "sky_crack"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("pillar", anchor="feet", radius=12, height=160, dur=1.0, sky=True, color="second"),
              FX("lightning", anchor="feet", dist=30, count=5, dur=0.5, color="second", sky=True),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="second"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="second"),
              FX("burst", anchor="root", size=8.0, count=50, dur=1.0, color="core", motif="spark"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.25, S(lt=(-4, 0, 0), lt_p=(0, -0.8, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(-0.35, 0.85, -0.2, 0.95),
                  aim=(-1, 0.1, 0.0), feet=wide(1.1)), ease="inout", hold=0.15),
        Tail("Nobody knows him: he looks left, then right stroking his chin, then puffs out his chest with the gun "
             "on his shoulder (the +25% for 8 s)."),
        K(0.35, S(lt=(-2, 32, 0), lt_p=(0, -0.5, 0), ut=(2, 16, 0), head=(-4, 20, 0), R=(0.6, -0.4, -0.5, 0.8),
                  aim=(-0.9, 0.2, -0.2), L=(0.9, 0.2, -0.38, 0.85), one_hand=True, feet=wide(0.95)), ease="inout",
          hold=0.25,
          fx=[FX("aura", anchor="root", size=2.0, dur=5.0, color="second")]),
        K(0.35, S(lt=(-2, -32, 0), lt_p=(0, -0.5, 0), ut=(2, -16, 0), head=(-4, -20, 6), R=(0.6, -0.4, -0.5, 0.8),
                  aim=(-0.9, 0.2, -0.2), L=(0.8, 0.0, -0.5, 0.82), one_hand=True, feet=wide(0.95)), ease="inout",
          hold=0.25),
        K(0.35, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.35, 0.4, 0.05, 0.48),
                  aim=(0.05, 0.45, 0.9), L=(-0.45, -0.4, -0.3, 0.55), one_hand=True, feet=stand(0.75)),
          ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=4.0, count=24, dur=1.8, color="main", motif="leaf")]),
    ], notes="A 1.2 s roll of thunder (he listens, sits); he lies down on his gun and twenty years pass in three "
             "snores (1.2-4.2 s); bolt upright, a leap, and the gold thunderclap as he lands (4.83 s); tail: nobody "
             "knows him."),
    strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=70),
    hold_fx=[FX("field", anchor="feet", radius=50, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: Patriarch
AWAKEN = Clip([
    # on the bench at the inn door: seated, the gun leaning on his shoulder
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -2.0, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.45, -0.25, -0.4, 0.62),
             aim=(0.05, 1, 0.15), L=(-0.25, -0.7, -0.6, 0.6), one_hand=True, feet=stand(0.7), legs=SEATED),
      ease="inout", hold=0.5,
      fx=[FX("darken", intensity=0.4, dur=7.5),
          FX("aura", anchor="root", size=1.6, dur=2.0, color="main")]),
    # the pipe to his lips: a smoke ring drifts up
    K(0.35, S(lt=(4, 0, 0), lt_p=(0, -2.0, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.45, -0.25, -0.4, 0.62),
              aim=(0.05, 1, 0.15), L=(0.85, 0.4, -0.35, 0.88), one_hand=True, feet=stand(0.7), legs=SEATED),
      ease="inout", hold=0.35, sfx=[KID + "pipe_puff"],
      fx=[FX("ring", anchor="head", radius=3, width=0.6, dur=1.6, air=True, color="main"),
          FX("burst", anchor="head", size=1.4, count=12, dur=1.4, color="second", motif="smoke")]),
    # he leans to his listeners and sweeps an arm: the ghostly crowd gathers
    K(0.35, S(lt=(-16, 18, 0), lt_p=(0, -2.0, 0), ut=(-6, 10, 0), head=(6, 0, 0), R=(0.45, -0.25, -0.4, 0.62),
              aim=(0.05, 1, 0.15), L=(-1, 0.1, -0.35, 1), one_hand=True, feet=stand(0.7), legs=SEATED),
      ease="inout", hold=0.2,
      fx=[FX("hero", shape="army", species="ghosts", anchor="feet", dist=12, size=24, strike=1.6, dur=5.0,
             color="main", color2="second")]),
    # "up in the mountains...": pointing high
    K(0.3, S(lt=(6, -6, 0), lt_p=(0, -2.0, 0), ut=(8, -4, 0), head=(-14, 0, 0), R=(0.45, -0.25, -0.4, 0.62),
             aim=(0.05, 1, 0.15), L=(-0.3, 0.85, -0.45, 1), one_hand=True, feet=stand(0.7), legs=SEATED),
      hold=0.25, sfx=[KID + "thunder_roll"],
      fx=[FX("lightning", anchor="feet", dist=40, count=4, dur=0.35, color="second", sky=True)]),
    # "...they bowled like thunder": an underhand roll from the bench
    K(0.25, S(lt=(-22, 6, 0), lt_p=(0, -2.0, 0), ut=(-10, 4, 0), head=(12, 0, 0), R=(0.45, -0.25, -0.4, 0.62),
              aim=(0.05, 1, 0.15), L=(-0.1, -0.7, -0.7, 1), one_hand=True, feet=stand(0.7), legs=SEATED),
      snap=0.15, sfx=[KID + "ball_roll"],
      fx=[FX("burst", anchor="front", dist=8, size=2.0, count=14, dur=0.6, color="second", motif="star")]),
    # he slaps his knee and laughs
    K(0.25, S(lt=(10, 0, 0), lt_p=(0, -2.0, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.45, -0.25, -0.4, 0.62),
              aim=(0.05, 1, 0.15), L=(-0.2, -0.6, -0.75, 0.62), one_hand=True, feet=stand(0.7), legs=SEATED),
      hold=0.35, tremble=1.4, sfx=[KID + "knee_slap"]),
    # he rises on the gun like a staff, slow and grand
    K(0.55, S(lt=(-6, 0, 0), lt_p=(0, -0.35, 0), ut=(2, 0, 0), head=(-8, 0, 0), R=(0.3, -0.25, -0.65, 0.7),
              aim=(0, -1, -0.05), L=(-0.45, -0.6, -0.35, 0.65), one_hand=True, feet=stand(0.7)), ease="inout",
      hold=0.25, tremble=0.8, mark="VFX_Rise",
      fx=[FX("rays", anchor="feet", radius=26, count=8, height=150, dur=2.2, color="main")]),
    # the change: the gun raised high in one fist, the beard grown silver to his waist
    K(0.18, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.3, 0.9, -0.3, 0.95),
              aim=(-0.15, 0.95, 0.25), L=(0.9, 0.2, -0.38, 0.85), one_hand=True, feet=tiptoe(0.6)), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"], sfx=[KID + "sky_crack"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=9, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=50, dur=1.0, color="core", motif="star"),
          FX("burst", anchor="root", size=3.6, count=30, dur=1.6, color="second", motif="smoke", delay=0.1),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("lightning", anchor="feet", dist=16, count=5, dur=0.4, color="second", sky=True),
          FX("shake", intensity=1.0, dur=0.6)]),
    # he strokes the long beard down to his belt, the gun still held up
    K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.3, 0.9, -0.3, 0.95),
             aim=(-0.15, 0.95, 0.25), L=(0.75, -0.3, -0.55, 0.9), one_hand=True, feet=stand(0.7)), ease="inout",
      hold=0.7, tremble=0.6, sfx=[KID + "grey_beard"],
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="head", size=2.0, count=14, dur=1.6, color="second", motif="smoke")]),
    # and settles, ready: the gun brought down to port arms, feet wide
    K(0.5, S(lt=(-8, 14, 0), lt_p=(0, -0.6, 0), ut=(-2, -6, 0), R=(0.35, -0.1, -0.6, 0.7), aim=(-0.8, 0.5, -0.2),
             feet=wide(1.0)), ease="inout", mark="Land", hold=0.5,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="main")]),
], notes="The inn bench and the pipe, the tale told to a ghostly crowd; he rises on his gun and strokes a silver beard.")

# =========================================================================================== v5 extras
SHOULDERED = dict(lt=(-2, 6, 0), ut=(2, 4, 0), head=(0, 0, 0), R=(0.35, 0.4, 0.05, 0.48), aim=(0.05, 0.45, 0.9),
                  L=(-0.35, -0.6, -0.35, 0.6), one_hand=True)

# The passive's element body: an M1 from a player without Iron Will passes through him as drifting mountain mist.
MIST_BODY = Extra("MistBody", Clip([
    K(0.08, S(lt=(4, 22, 12), lt_p=(-0.4, -0.25, 0), ut=(6, 16, 10), head=(-6, -10, 8), R=(0.5, -0.3, 0.3, 0.7),
              aim=(0.2, 0.3, 0.9), L=(-0.7, -0.4, 0.3, 0.75), one_hand=True, feet=stand(0.7)), ease="out",
      sfx=[KID + "mist_pass"],
      fx=[FX("burst", anchor="root", size=2.6, count=22, dur=0.8, color="second", motif="smoke"),
          FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=3, color="second")]),
    K(0.22, S(lt=(2, 10, 6), lt_p=(-0.2, -0.3, 0), ut=(4, 8, 6), head=(-4, -6, 4), R=(0.45, -0.1, 0.2, 0.6),
              aim=(0.1, 0.4, 0.9), L=(-0.5, -0.5, -0.1, 0.7), one_hand=True, feet=stand(0.7)), ease="inout",
      hold=0.12, fx=[FX("burst", anchor="root", size=2.0, count=14, dur=0.9, color="main", motif="smoke")]),
    K(0.26, S(lt_p=(0, -0.3, 0), feet=stand(0.7), **SHOULDERED), ease="inout", hold=0.1),
], notes="Mist body (passive): an M1 passes through him; he billows aside like mountain mist, trailing wisps, and "
         "drifts back together with the gun on his shoulder."), role="passive")

# The passive's other half: every 10 s thunder rolls and Hudson's crew bowl a ninepin ball from 60 studs at the
# enemy with the most Years. He cocks an ear to the sky and points the gun at the target (upper body, over walking).
CREW_BALL = Extra("CrewBall", Clip([
    K(0.2, S(lt=(4, -8, 0), ut=(6, -8, -6), head=(-20, 14, -10), R=(0.35, 0.4, 0.05, 0.48), aim=(0.05, 0.45, 0.9),
             L=(0.7, 0.7, 0.05, 0.65), one_hand=True), ease="inout", hold=0.2, sfx=[KID + "thunder_roll"],
      fx=[FX("lightning", anchor="front", dist=40, count=4, dur=0.35, color="main", sky=True)]),
    K(0.14, S(lt=(-6, 0, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.25, 0.15, -0.95, 0.95), aim=(0.05, 0.05, -1),
              L=(-0.4, -0.6, -0.3, 0.65), one_hand=True), snap=0.15,
      fx=[FX("burst", anchor="tip", size=1.6, count=12, dur=0.5, color="second", motif="spark")]),
    K(0.1, S(lt=(-6, 0, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.25, 0.15, -0.95, 0.95), aim=(0.05, 0.05, -1),
             L=(-0.4, -0.6, -0.3, 0.65), one_hand=True), hold=0.35),
    K(0.3, S(**SHOULDERED), ease="inout"),
], mask="upper", notes="Hudson's ball (upper body): thunder rolls, he cocks an ear to the sky, then points the gun "
                       "at the oldest enemy as the crew's ninepin ball rolls in from 60 studs."), role="overlay")

# The signature's body tell: an enemy near him has just turned Grey-Bearded (20 Years). He gives a huge yawn and pats
# his mouth: the cue everyone can read that V now hits them a tier harder.
YAWN = Extra("Yawn", Clip([
    K(0.3, S(lt=(10, 0, 0), ut=(14, 0, 0), head=(-22, 0, 0), R=(0.35, 0.95, 0.1, 0.9), aim=(-0.9, 0.3, 0.1),
             L=(-0.4, 0.95, 0.1, 0.9), one_hand=True), ease="inout", hold=0.3, tremble=0.8, sfx=[KID + "yawn"],
      fx=[FX("burst", anchor="head", size=1.4, count=10, dur=1.0, color="second", motif="leaf")]),
    K(0.25, S(lt=(2, 0, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.35, 0.4, 0.05, 0.48), aim=(0.05, 0.45, 0.9),
              L=(0.85, 0.45, -0.35, 0.86), one_hand=True), ease="inout", hold=0.15),
    K(0.12, S(lt=(2, 0, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.35, 0.4, 0.05, 0.48), aim=(0.05, 0.45, 0.9),
              L=(0.85, 0.5, -0.45, 0.8), one_hand=True), ease="inout", hold=0.1),
    K(0.3, S(**SHOULDERED), ease="inout"),
], mask="upper", notes="Grey-Bearded tell (upper body): a huge yawn, the gun held high, a pat on the mouth; plays "
                       "when an enemy near him reaches 20 Years."), role="overlay")

# What happens when the sleep is broken (a tier 3+ hit during the C hold, or 20% of his max HP during F): jolted awake,
# arms flailing, he scrambles up and looks around, confused.
WOKEN_UP = Extra("WokenUp", Clip([
    K(0, SNORE_OUT),
    K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -2.6, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.9, 0.6, 0.0, 0.95),
             aim=(0.6, 0.8, 0.0), L=(-0.9, 0.6, 0.0, 0.95), one_hand=True, legs=LEGS_OUT), snap=0.25,
      sfx=[KID + "snort"],
      fx=[FX("burst", anchor="head", size=1.6, count=12, dur=0.6, color="core", motif="bubble"),
          FX("burst", anchor="root", size=3.0, count=20, dur=0.9, color="main", motif="leaf")]),
    K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -1.1, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.4, -0.3, -0.6, 0.7),
             aim=(0.1, -1, -0.1), L=(-0.4, -0.5, -0.6, 0.7), one_hand=True, feet=squat(1.0)), ease="inout"),
    K(0.25, S(lt=(-4, 24, 0), lt_p=(0, -0.45, 0), ut=(0, 14, 0), head=(-4, 24, 0), R=(0.45, -0.4, -0.3, 0.7),
              aim=(0.15, -1, -0.1), L=(-0.45, 0.35, -0.3, 0.6), one_hand=True, feet=wide(0.9)), ease="inout",
      hold=0.15),
    K(0.3, S(lt=(-4, -20, 6), lt_p=(0, -0.4, 0), ut=(0, -10, 4), head=(-6, -16, 10), R=(0.35, 0.35, 0.05, 0.5),
             aim=(0.05, 0.4, 0.9), L=(-0.25, 0.95, 0.1, 0.55), one_hand=True, feet=stand(0.7)), ease="inout",
      hold=0.35, tremble=0.6),
], notes="Woken early (outcome): a hard hit breaks his sleep; he jolts awake flailing, scrambles up through a kneel "
         "and looks about, scratching his head."), role="outcome")

KIT = Kit("Rip Van Winkle", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[MIST_BODY, CREW_BALL, YAWN, WOKEN_UP],
          notes="v5: the idler of the Catskills; time works for him. Every hit puts Years on what it touches.")
