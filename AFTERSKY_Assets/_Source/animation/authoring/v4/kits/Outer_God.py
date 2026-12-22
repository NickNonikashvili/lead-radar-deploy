"""??? (Outer God, Element; a one-handed black iron scepter crowned by an empty ring): the Emperor of the Outer Night.

He was there before the first lamp. He never strains, never hurries and never trembles: he hovers a little above the
floor with his toes hanging, his left hand folded behind his back, his head tilted the wrong way, and he moves in two
speeds only: perfectly still, or already there ("const" beats, frames skipped). Slow inevitability, never effort.
  M1   five strokes of the scepter, each one a long stillness and then a skipped frame: a wide sweep to the left, a
       wide sweep back to the right, a thrust with the body leaning forward on nothing, an overhead that leaves its
       black afterimage hanging, and a gentle tap of the empty ring on the chest, held.
  Z    Emperor's Night: he lifts the scepter and every light gutters while he does not move at all; then he is
       simply standing on the ground with the scepter's point tapped down, and night falls for 100 studs; he lets
       himself drift back up.
  X    The Door Behind the Stars: he creases forward at the waist like folded paper, is suddenly flat in his own
       shadow, gone, and unfolds slowly behind them before one languid backhand.
  C    Tithe of Light: the left hand comes out from behind his back palm up and drifts toward the victim; it closes in
       a skipped frame, lifts them without effort while the ring drinks their light, and opens to let them fall.
  V    Every Lamp Goes Out: the scepter rises to the sky and the stars gutter; the sweep happens in three skipped
       frames, left, centre, right, and he stays exactly where it ends.
  F    The Eye Behind the Sky: he rises with the scepter upright and waits; his left hand opens to the sky and the
       eye opens; three times his head snaps to a victim and a column of night falls; then he is on the ground with
       the scepter planted and the whole night drops (150 studs), and he lets himself rise again.
  Awaken  The Night Unmasked: utterly still, then he flickers between wrong poses like a broken picture, a crown of
       seven black stars closes round his head (the change), and he turns one slow full circle while rising.
v5: staged moves, tails, recasts, contact hitstop and sound cues, re-timed to the design's own windups (Z 0.5 s, C
0.35 s, V 0.6 s, F 2 s) with his stillness kept. X recast Back Through the Door, C recast Cast Down (on hit), V
recast The Last Star (on hit). Dominion of the Unlit made visible: DominionGained and DominionBroken (its state
changes, upper body), DominionIdle (the body tell, loop); SeesYou (the passive); Outlined (struck, outcome).
"""
from powers_v4_lib import *  # noqa: F401,F403

_K = "outer_god/"

# ---- recurring poses -----------------------------------------------------------------------------------------------
BEHIND = dict(L=(-0.12, -0.5, 0.42, 0.55), lw=(0, 0, 0))       # the left hand folded behind his back
# the emperor at rest: upright, hovering, scepter held upright at his right side like a rod of office
EMPEROR = S(lt=(0, 0, 0), lt_p=(0, 0.2, 0), ut=(0, 0, 0), head=(0, 0, 0), R=(0.45, -0.45, -0.4, 0.8),
            aim=(0.15, 0.9, -0.35), feet=stand(0.28), **BEHIND)


def emp(**kw):
    """The emperor's pose with changes."""
    return tweak(EMPEROR, **kw)


# =========================================================================================== M1: five strokes
# Every stroke is a long stillness and then a skipped frame, and each one hangs his body in the air differently:
# he hovers, so nothing about his feet ever has to make sense.
BENT_KNEES = {"RightUpperLeg": (50, 0, 4), "RightLowerLeg": (-80, 0, 0), "LeftUpperLeg": (50, 0, -4),
              "LeftLowerLeg": (-80, 0, 0)}
ANKLES_CROSSED = {"RightUpperLeg": (4, 0, -14), "RightLowerLeg": (-4, 0, 0), "LeftUpperLeg": (4, 0, 14),
                  "LeftLowerLeg": (-4, 0, 0)}
CHEST = dict(L=(0.12, 0.2, -0.35, 0.35), lw=(0, 0, 0))          # the left hand laid flat on his chest

M1 = [
    # 1. a wide sweep to the left: his whole floating body turned away like a turntable while the head stays on
    #    the target, then already turned the other way
    Clip([
        K(0.16, emp(lt=(0, -50, 0), ut=(0, -10, 0), head=(0, 15, 0), R=(0.95, -0.1, -0.2, 1), aim=(0.9, 0.15, -0.4)),
          ease="inout", hold=0.08),
        K(0.1, emp(lt=(0, 50, 0), ut=(0, 12, 0), head=(0, -15, 0), R=(-0.6, -0.05, -0.8, 1), aim=(-0.8, 0.05, -0.6)),
          ease="const", hitstop=0.05, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=180, tilt=4, spin=-1, width=1.4, dur=0.3, color="dark",
                 particles=True),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.5, color="rim", motif="card")]),
        K(0.1, emp(lt=(0, 50, 0), ut=(0, 12, 0), head=(0, -15, 0), R=(-0.6, -0.05, -0.8, 1), aim=(-0.8, 0.05, -0.6)),
          ease="linear", hold=0.32),
    ], notes="His floating body turned away like a turntable, head left on the target; then already turned back "
             "across in a skipped frame, the scepter swept left."),
    # 2. a wide sweep back to the right: tipped over sideways in the air, one knee drawn up, left hand on his chest
    Clip([
        K(0.2, emp(lt=(0, 14, 28), lt_p=(0, 0.5, 0), ut=(0, 16, 0), head=(0, -14, 10), R=(-0.6, 0.35, -0.6, 0.9),
                   aim=(-0.55, 0.55, -0.6), legs={"RightUpperLeg": (45, 0, 6), "RightLowerLeg": (-75, 0, 0)},
                   **CHEST), ease="inout", hold=0.06),
        K(0.1, emp(lt=(0, -14, -28), lt_p=(0, 0.5, 0), ut=(0, -20, 0), head=(0, 12, -6), R=(0.9, 0.05, -0.45, 1),
                   aim=(0.85, 0.05, -0.5), legs={"LeftUpperLeg": (45, 0, -6), "LeftLowerLeg": (-75, 0, 0)},
                   **CHEST),
          ease="const", hitstop=0.05, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=180, tilt=-14, spin=1, width=1.4, dur=0.3, color="dark",
                 particles=True),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.5, color="rim", motif="smoke")]),
        K(0.1, emp(lt=(0, -14, -28), lt_p=(0, 0.5, 0), ut=(0, -20, 0), head=(0, 12, -6), R=(0.9, 0.05, -0.45, 1),
                   aim=(0.85, 0.05, -0.5), legs={"LeftUpperLeg": (45, 0, -6), "LeftLowerLeg": (-75, 0, 0)},
                   **CHEST), ease="linear", hold=0.32),
    ], notes="Tipped sideways in the air with a knee drawn up and the left hand on his chest, wound high; then "
             "already tipped the other way with the scepter out to the right."),
    # 3. the thrust: knees drawn up, scepter drawn back; then his body lies flat out along the thrust like a lance,
    #    legs trailing, gliding on nothing
    Clip([
        K(0.24, emp(lt=(10, 0, 0), lt_p=(0, 0.6, 0), ut=(4, 0, 0), R=(0.45, -0.2, 0.05, 0.55), aim=(0.1, 0.05, -1),
                    legs=BENT_KNEES), ease="inout", hold=0.08),
        K(0.1, emp(lt=(-58, 0, 0), lt_p=(0, 0.75, -0.6), ut=(-4, 0, 0), head=(44, 0, 0), R=(0.1, 0.05, -1, 1),
                   aim=(0.05, 0.02, -1), L=(-0.3, -0.45, 0.7, 1), legs=DIVE_AIR),
          ease="const", hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("beam", anchor="tip", length=22, width=3.5, dur=0.45, color="dark"),
              FX("burst", anchor="tip", size=1.2, count=12, dur=0.5, color="rim", motif="spark")]),
        K(0.1, emp(lt=(-58, 0, 0), lt_p=(0, 0.75, -0.6), ut=(-4, 0, 0), head=(44, 0, 0), R=(0.1, 0.05, -1, 1),
                   aim=(0.05, 0.02, -1), L=(-0.3, -0.45, 0.7, 1), legs=DIVE_AIR), ease="linear", hold=0.35),
    ], notes="Knees drawn up and the scepter drawn back; then already lying flat out along the thrust like a lance, "
             "legs trailing, gliding on nothing."),
    # 4. the overhead: he rises arched back, knees tucked, left arm out wide, scepter behind his head; then already
    #    pitched forward and down with the legs swung back, the black afterimage hanging for 1 s
    Clip([
        K(0.3, emp(lt=(24, 0, 0), lt_p=(0, 0.95, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(0.25, 1, 0.1, 0.95),
                   aim=(0.1, 0.55, 0.8), L=(-1, 0.2, 0.0, 1), lw=(0, 0, -20), legs=BENT_KNEES), ease="inout",
          hold=0.1),
        K(0.1, emp(lt=(-36, 0, 0), lt_p=(0, 0.6, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.15, 0.0, -1, 1),
                   aim=(0.05, -0.5, -0.85), L=(-0.95, -0.1, 0.25, 1), lw=(0, 0, -20), legs=DIVE_AIR),
          ease="const", hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("trail", anchor="tip", dur=1.0, width=3.0, afterimages=7, color="dark"),
              FX("slash", anchor="root", radius=9, arc=150, tilt=88, spin=1, width=1.6, dur=1.0, color="dark"),
              FX("burst", anchor="tip", size=1.2, count=12, dur=0.6, color="rim", motif="star")]),
        K(0.1, emp(lt=(-36, 0, 0), lt_p=(0, 0.6, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.15, 0.0, -1, 1),
                   aim=(0.05, -0.5, -0.85), L=(-0.95, -0.1, 0.25, 1), lw=(0, 0, -20), legs=DIVE_AIR),
          ease="linear", hold=0.3),
    ], notes="Rises arched back with the knees tucked and the scepter behind his head; then already pitched forward "
             "and down, legs swung back; a black afterimage of the swing hangs for 1 s."),
    # 5. the tap: sunk low, ankles crossed, hips turned one way and shoulders the other, head tilted far too far;
    #    the empty ring touched to their chest, gently, and held there
    Clip([
        K(0.28, emp(lt=(-6, -30, 0), lt_p=(0, -0.25, -0.4), ut=(0, 34, 0), head=(4, 8, 40), R=(0.2, 0.1, -0.6, 0.6),
                    aim=(0.08, 0.35, -0.95), legs=ANKLES_CROSSED), ease="inout", hold=0.06),
        K(0.1, emp(lt=(-8, -30, 0), lt_p=(0, -0.25, -0.5), ut=(0, 34, 0), head=(6, 8, 50), R=(0.12, 0.15, -0.95, 0.92),
                   aim=(0.04, 0.3, -0.95), legs=ANKLES_CROSSED),
          ease="const", hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[_K + "scepter_tap"],
          fx=[FX("ring", anchor="tip", radius=6, dur=0.6, width=0.8, air=True, color="rim"),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.8, color="accent", motif="star")]),
        K(0.1, emp(lt=(-8, -30, 0), lt_p=(0, -0.25, -0.5), ut=(0, 34, 0), head=(6, 8, 50), R=(0.12, 0.15, -0.95, 0.92),
                   aim=(0.04, 0.3, -0.95), legs=ANKLES_CROSSED), ease="linear", hold=0.36),
    ], notes="Sunk low with the ankles crossed, hips and shoulders turned opposite ways, head tilted far too far; "
             "the empty ring touched to their chest and held there."),
]


# =========================================================================================== Z: Emperor's Night
# Stage 1 (lock ~1.1 s): he rises with his arms spread wide and holds utterly still for the design's 0.5 s while every
# light within 100 studs gutters and a cold wind blows (the warning); then, with no frame between, he is standing on
# the ground with the scepter's point tapped down, and night falls for 100 studs (the first breath chills, tier 2).
# Tail: he lets himself drift back up.
Z = Move(
    tap=Clip([
        # he rises with both arms spread wide, palms down, the scepter held out and up; every light gutters while he
        # does not move at all
        K(0.3, emp(lt_p=(0, 1.4, 0), head=(-20, 0, 0), R=(0.9, 0.2, -0.25, 1), aim=(0.55, 0.75, -0.35),
                   L=(-0.95, 0.15, -0.2, 1), lw=(0, 0, -10)), ease="inout", label="gather", hold=0.22,
          sfx=[SFX(_K + "gutter", delay=-0.3)],
          fx=[FX("darken", intensity=0.5, dur=0.8),
              FX("burst", anchor="root", size=3.0, count=20, dur=0.8, color="dark", motif="smoke"),
              FX("charge", anchor="tip", size=2.0, dur=0.5, color="dark")]),
        # he is simply standing on the ground with the scepter planted: night falls on everything
        K(0.12, emp(lt_p=(0, -0.2, 0), head=(6, 0, 0), R=(0.35, -0.3, -0.6, 0.9), aim=(0.15, -0.9, -0.4),
                    L=(-0.6, -0.5, -0.3, 0.9), lw=(60, 0, 0), ground=True, feet=stand(0.4)),
          ease="const", hitstop=0.1, hit=True, label="release", mark="VFX_Night",
          sfx=[_K + "night_falls", SFX(_K + "scepter_tap", delay=0.15)],
          fx=[FX("zone", anchor="feet", radius=100, dur=3.0, dome=True, color="dark"),
              FX("ring", anchor="feet", radius=100, dur=1.2, width=0.8, color="rim"),
              FX("darken", intensity=0.75, dur=6.0),
              FX("burst", anchor="tip", size=1.4, count=10, dur=0.8, color="rim", motif="spark"),
              FX("shake", intensity=0.25, dur=0.25)]),
        K(0.1, emp(lt_p=(0, -0.2, 0), head=(6, 0, 0), R=(0.35, -0.3, -0.6, 0.9), aim=(0.15, -0.9, -0.4),
                   L=(-0.6, -0.5, -0.3, 0.9), lw=(60, 0, 0), ground=True, feet=stand(0.4)), ease="linear", hold=0.4),
        Tail("He lets himself drift back up into his hover, the hand folded behind his back again."),
        K(0.8, emp(head=(-2, 0, 0)), ease="inout", hold=0.45),
    ], notes="Rises with both arms spread wide and holds utterly still while the lights gutter (0.5 s); then he is "
             "standing on the ground with the scepter planted as night falls; tail: drifts back up."),
    strike=strike("circle", knock="none", power=0, radius=100),
    # hold: the night follows its emperor: a 60-stud dome round him for 8 s
    release_strike=strike("circle", knock="none", power=0, radius=60),
    hold_fx=[FX("zone", anchor="feet", radius=60, dur=0.4, loop=True, dome=True, color="dark"),
             FX("charge", anchor="tip", size=1.6, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== X: The Door Behind the Stars
# Stage 1 (lock ~1.0 s): he creases forward like folded paper, is flat in his own shadow and gone (a black pinhole opens
# at the exit 0.3 s before he arrives: the warning), unfolds behind them without a sound and one languid backhand
# lands in a skipped frame (tier 3, stagger 0.4 s).
# Recast (1.5 s; the design's open door lasts 8 s): Back Through the Door - he folds again and unfolds from the door he
# left, shaking off slows and roots; the door claps shut behind him and pushes away anyone standing on it (no
# damage). Stay behind their back for the stagger follow-up, or step home.
FOLD = emp(lt=(-34, 0, 0), ut=(-46, 0, 0), head=(30, 0, 18), R=(0.35, -0.95, -0.3, 1), aim=(0.15, -0.3, -0.95))
FLAT = tweak(FOLD, lt_p=(0, -1.35, 0), feet=squat(0.6), ground=True)
X = Move(
    tap=Clip([
        # he creases forward at the waist like folded paper
        K(0.14, FOLD, ease="const", label="gather", hold=0.1, sfx=[_K + "fold"],
          fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="dark", motif="card")]),
        # suddenly flat in his own shadow, and gone: the pinhole opens behind them
        K(0.08, FLAT, ease="const", label="release", mark=["Teleport", "IFrameStart", "VFX_Fold"],
          sfx=[_K + "pinhole"],
          fx=[FX("ring", anchor="feet", radius=6, dur=0.5, width=1.0, color="rim"),
              FX("zone", anchor="feet", radius=10, dur=1.6, color="dark")]),
        K(0.14, FLAT, ease="linear"),
        # he unfolds behind them, without a sound
        K(0.26, emp(head=(0, 0, 6)), ease="inout", mark=["VFX_Appear", "IFrameEnd"],
          fx=[FX("burst", anchor="root", size=2.4, count=20, dur=1.0, color="accent", motif="star"),
              FX("ring", anchor="root", radius=7, dur=0.8, width=0.8, air=True, color="rim")]),
        # one languid backhand: already done
        K(0.1, emp(lt=(0, 10, 0), ut=(0, 16, 0), head=(0, -10, 0), R=(-0.55, 0.15, -0.6, 0.85),
                   aim=(-0.6, 0.35, -0.7)), ease="inout", hold=0.04),
        K(0.08, emp(lt=(0, -10, 0), ut=(0, -18, 0), head=(0, 10, 0), R=(0.9, 0.0, -0.4, 1), aim=(0.85, 0.0, -0.5)),
          ease="const", hitstop=0.12, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=0, spin=1, width=1.4, dur=0.3, color="dark",
                 particles=True)]),
        K(0.1, emp(lt=(0, -10, 0), ut=(0, -18, 0), head=(0, 10, 0), R=(0.9, 0.0, -0.4, 1), aim=(0.85, 0.0, -0.5)),
          ease="linear", hold=0.12),
        Cut("Back Through the Door", window=1.5, reoffer=8.0,
            strike=strike("circle", knock="back", power=0, radius=8, damage=False),
            motion=teleport("VFX_DoorBack", 60),
            notes="He folds again and unfolds from the door he left, shaking off slows and roots; the door claps shut "
                  "behind him and pushes away anyone standing on it (no damage)."),
        # folded again, the head tilted the other way...
        K(0.12, tweak(FOLD, head=(30, 0, -18)), ease="const", hold=0.08, sfx=[_K + "fold"],
          fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="dark", motif="card")]),
        # ...flat, gone...
        K(0.08, FLAT, ease="const", mark=["VFX_DoorBack", "IFrameStart"],
          fx=[FX("ring", anchor="feet", radius=3, dur=0.5, width=1.0, color="rim")]),
        K(0.12, FLAT, ease="linear"),
        # ...and already standing at the door as it claps shut behind him
        K(0.1, emp(head=(0, 0, -8)), ease="const", hitstop=0.06, hit=True, mark="IFrameEnd", sfx=[_K + "door_back"],
          fx=[FX("ring", anchor="feet", radius=8, dur=0.6, width=1.2, color="rim"),
              FX("burst", anchor="root", size=2.0, count=18, dur=0.8, color="accent", motif="star")]),
        K(0.1, emp(head=(0, 0, -8)), ease="linear", hold=0.2),
        Tail("Perfectly still, the head tilting slowly the wrong way."),
        K(0.6, emp(head=(-4, 0, 14)), ease="inout", hold=0.4),
    ], notes="Creases forward like folded paper, is suddenly flat in his shadow and gone, unfolds behind them, one "
             "languid backhand in a skipped frame (stage 1); recast: Back Through the Door, folded again and already "
             "standing at the door he left; tail: the head tilting the wrong way."),
    strike=strike("line", knock="back", power=8, reach=10, width=8),
    motion=teleport("Teleport", 60),
    hold_fx=[FX("zone", anchor="feet", radius=10, dur=0.4, loop=True, color="dark"),
             FX("ring", anchor="feet", radius=3, dur=0.4, width=0.8, loop=True, color="rim")],
)

# =========================================================================================== C: Tithe of Light
# Stage 1 (lock ~1.45 s): leaning back, the left hand comes out from behind his back palm up and drifts toward the
# victim (a black thread draws toward them first: the design's 0.35 s warning); it closes in a skipped frame (tier 3),
# lifts them without effort while the empty ring drinks their light (15% of each stat for 12 s), and opens.
# Recast (on hit, 0.8 s): Cast Down - the hand of night turns palm down and presses them into the ground as they fall
# (tier 2, knockdown 0.6 s at his feet; Payoff on a silenced target). Skip it and they drop free, but the hand is back
# behind his back 0.5 s sooner.
LIFT_KNEE = {"LeftUpperLeg": (45, 0, -6), "LeftLowerLeg": (-80, 0, 0)}
C = Move(
    tap=Clip([
        # the left hand comes out from behind his back, palm up, and drifts toward the victim as he leans back
        K(0.25, emp(lt=(10, 8, 0), lt_p=(0, 0.6, 0), ut=(2, 6, 0), head=(4, -6, 0), L=(-0.2, 0.05, -1, 1),
                    lw=(0, 0, 80), legs=LIFT_KNEE), ease="inout", label="gather", hold=0.1,
          sfx=[SFX(_K + "thread", delay=-0.25)],
          fx=[FX("tether", anchor="hand_l", dist=30, width=0.7, dur=0.5, color="dark")]),
        # it closes in a skipped frame: the hand of night has them
        K(0.1, emp(lt=(10, 8, 0), lt_p=(0, 0.6, 0), ut=(2, 6, 0), head=(4, -6, 0), L=(-0.2, 0.05, -1, 1),
                   lw=(-70, 0, 80), legs=LIFT_KNEE),
          ease="const", hitstop=0.12, hit=True, label="release", mark=["GrabStart", "VFX_Grab"], sfx=[_K + "tithe"],
          fx=[FX("tether", anchor="hand_l", dist=30, width=1.6, dur=0.8, hand=True, color="dark"),
              FX("burst", anchor="front", dist=30, size=2.0, count=16, dur=0.8, color="rim", motif="smoke")]),
        # he floats higher and lifts them without effort while the empty ring drinks their light
        K(0.45, emp(lt=(18, 8, 0), lt_p=(0, 1.2, 0), ut=(6, 6, 0), head=(-10, -6, 0), L=(-0.25, 0.7, -0.75, 0.95),
                    lw=(-70, 0, 80), aim=(0.15, 0.9, -0.35), legs=LIFT_KNEE), ease="inout", hold=0.3,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.8, color="accent"),
              FX("tether", anchor="hand_l", dist=28, width=1.2, dur=0.8, color="accent"),
              FX("burst", anchor="front", dist=28, size=2.4, count=18, dur=1.0, color="accent", motif="star")]),
        # opens the hand and lets them fall
        K(0.1, emp(lt=(18, 8, 0), lt_p=(0, 1.2, 0), ut=(6, 6, 0), head=(-6, -6, 0), L=(-0.25, 0.7, -0.75, 0.95),
                   lw=(40, 0, 80), aim=(0.15, 0.9, -0.35), legs=LIFT_KNEE), ease="const", mark="GrabEnd",
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=1.0, color="accent", motif="spark")]),
        K(0.1, emp(lt=(18, 8, 0), lt_p=(0, 1.2, 0), ut=(6, 6, 0), head=(-6, -6, 0), L=(-0.25, 0.7, -0.75, 0.95),
                   lw=(40, 0, 80), aim=(0.15, 0.9, -0.35), legs=LIFT_KNEE), ease="linear", hold=0.04),
        Cut("Cast Down", window=0.8, on_hit=True,
            strike=strike("point", knock="down", power=4, radius=8, centre=30),
            notes="The hand of night turns palm down and presses the falling victim into the ground (tier 2, "
                  "knockdown 0.6 s; Payoff on a silenced target). Skip it and they drop free."),
        # the hand turns palm down over them...
        K(0.16, emp(lt=(14, 8, 0), lt_p=(0, 1.0, 0), ut=(4, 6, 0), head=(-2, -6, 0), L=(-0.25, 0.55, -0.8, 0.95),
                    lw=(150, 0, 80), legs=LIFT_KNEE), ease="inout", hold=0.06),
        # ...and is already pressed down: they are in the ground
        K(0.1, emp(lt=(-6, 8, 0), lt_p=(0, 0.7, 0), ut=(-8, 6, 0), head=(14, -6, 0), L=(-0.25, -0.25, -0.9, 1),
                   lw=(150, 0, 80), legs=LIFT_KNEE),
          ease="const", hitstop=0.14, hit=True, payoff=True, sfx=[_K + "cast_down"],
          fx=[FX("pillar", anchor="front", dist=30, radius=5, height=30, dur=0.5, color="dark"),
              FX("ring", anchor="front", dist=30, radius=8, dur=0.6, width=1.0, color="rim"),
              FX("cracks", anchor="front", dist=30, radius=8, dur=1.6, color="rim"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.1, emp(lt=(-6, 8, 0), lt_p=(0, 0.7, 0), ut=(-8, 6, 0), head=(14, -6, 0), L=(-0.25, -0.25, -0.9, 1),
                   lw=(150, 0, 80), legs=LIFT_KNEE), ease="linear", hold=0.3),
        Tail("The hand goes back behind his back as he sinks to his usual height."),
        K(0.6, EMPEROR, ease="inout", hold=0.35,
          fx=[FX("aura", anchor="tip", size=1.4, dur=2.0, color="accent")]),
    ], notes="Leaning back, the left hand drifts out palm up, closes in a skipped frame, lifts the victim while the ring "
             "drinks their light, opens (stage 1); recast: Cast Down, the hand turned palm down and already pressed "
             "to the ground; tail: the hand behind his back."),
    strike=strike("point", knock="up", power=6, radius=10, centre=30),
    # hold: tribute from the whole court: every enemy in a 25-stud cone pays (tier 3, no lift)
    release_strike=strike("cone", knock="none", power=0, reach=25, angle=60),
    hold_fx=[FX("cone", anchor="front", length=25, angle=60, dur=0.4, loop=True, color="dark"),
             FX("charge", anchor="tip", size=1.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Every Lamp Goes Out
# Stage 1 (lock ~1.3 s): seated cross-legged on nothing, the scepter rises to the sky for the design's 0.6 s while the
# stars above the cone gutter (the warning); the sweep happens in three skipped frames, left, centre (the 50-stud cone
# of absolute black, tier 5: silence 2.5 s and their last move back on cooldown), right, and he stays where it ends.
# Recast (on hit, 0.8 s): The Last Star - the empty ring turns on one of them and his left hand pinches shut: that one
# star goes out for 4 s (tier 2; Payoff on a tithed target) and every other silence ends at once. Many stars for a
# moment, or one for long.
THRONE = dict(lt_p=(0, 0.9, 0), legs=CROSS_LEGGED, L=(-0.35, -0.45, -0.45, 0.65), lw=(60, 0, 0))
V = Move(
    tap=Clip([
        # he settles cross-legged in the air and the scepter rises to the sky; the stars above gutter one by one
        K(0.4, emp(lt=(-4, 8, 0), ut=(4, 14, 0), head=(-18, -10, 0), R=(-0.1, 1, -0.2, 1), aim=(-0.2, 0.9, -0.35),
                   **THRONE), ease="inout", label="gather", hold=0.2, sfx=[SFX(_K + "stars_gutter", delay=-0.4)],
          fx=[FX("darken", intensity=0.6, dur=2.0),
              FX("burst", anchor="head", size=3.0, count=20, dur=0.8, color="rim", motif="star", delay=0.1),
              FX("charge", anchor="tip", size=2.2, dur=0.6, color="dark")]),
        # three skipped frames, the shoulders wrung round while the hips stay on the throne: left...
        K(0.1, emp(lt=(-4, -10, 0), ut=(0, 44, 0), head=(0, -30, 0), R=(-0.85, 0.1, -0.55, 1), aim=(-0.85, 0.1, -0.5),
                   **THRONE), ease="const", label="release",
          fx=[FX("slash", anchor="root", radius=14, arc=70, tilt=0, spin=1, width=2.0, dur=0.4, color="dark")]),
        # ...centre (the cone of absolute black)...
        K(0.12, emp(lt=(-10, 0, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.05, 0.05, -1, 1), aim=(0.02, 0.05, -1),
                    **THRONE), ease="const", hitstop=0.2, hit=True, sfx=[_K + "snuff"],
          fx=[FX("cone", anchor="front", length=50, angle=70, dur=0.7, color="dark"),
              FX("burst", anchor="front", dist=25, size=3.0, count=24, dur=1.2, color="rim", motif="smoke"),
              FX("shake", intensity=0.35, dur=0.25)]),
        # ...right, and he stays exactly where it ends
        K(0.12, emp(lt=(-4, 10, 0), ut=(0, -44, 0), head=(0, 30, 0), R=(0.9, 0.05, -0.45, 1), aim=(0.85, 0.05, -0.5),
                    **THRONE), ease="const",
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=1.4, color="accent", motif="star")]),
        K(0.1, emp(lt=(-4, 10, 0), ut=(0, -44, 0), head=(0, 30, 0), R=(0.9, 0.05, -0.45, 1), aim=(0.85, 0.05, -0.5),
                   **THRONE), ease="linear", hold=0.24),
        Cut("The Last Star", window=0.8, on_hit=True,
            strike=strike("point", knock="none", power=0, radius=6, centre=30),
            notes="The empty ring turns on one of them and his left hand pinches shut: that star goes out for 4 s "
                  "(tier 2; Payoff on a tithed target) and every other silence ends at once."),
        # the ring turns slowly on one of them; the left hand lifts from his knee, fingers open
        K(0.3, emp(lt=(-6, 0, 0), ut=(-2, -6, 0), head=(8, 6, 24), R=(0.3, 0.2, -0.95, 1), aim=(0.1, 0.1, -1),
                   lt_p=(0, 0.9, 0), legs=CROSS_LEGGED, L=(-0.3, 0.35, -0.75, 0.85), lw=(0, 0, -40)),
          ease="inout", hold=0.12,
          fx=[FX("ring", anchor="front", dist=30, radius=4, dur=0.5, width=0.6, color="rim")]),
        # ...and it has already pinched shut: their star goes out
        K(0.1, emp(lt=(-6, 0, 0), ut=(-2, -6, 0), head=(8, 6, 30), R=(0.3, 0.2, -0.95, 1), aim=(0.1, 0.1, -1),
                   lt_p=(0, 0.9, 0), legs=CROSS_LEGGED, L=(-0.3, 0.3, -0.6, 0.72), lw=(-60, 0, -40)),
          ease="const", hitstop=0.1, hit=True, payoff=True, sfx=[_K + "last_star"],
          fx=[FX("burst", anchor="front", dist=30, size=1.6, count=14, dur=1.2, color="rim", motif="smoke"),
              FX("pillar", anchor="front", dist=30, radius=3, height=60, sky=True, dur=0.6, color="dark")]),
        K(0.1, emp(lt=(-6, 0, 0), ut=(-2, -6, 0), head=(8, 6, 30), R=(0.3, 0.2, -0.95, 1), aim=(0.1, 0.1, -1),
                   lt_p=(0, 0.9, 0), legs=CROSS_LEGGED, L=(-0.3, 0.3, -0.6, 0.72), lw=(-60, 0, -40)),
          ease="linear", hold=0.3),
        Tail("He unfolds from the unseen throne and sinks to his usual height, the hand behind his back."),
        K(0.6, EMPEROR, ease="inout", hold=0.3),
    ], notes="Seated cross-legged on nothing with the scepter raised while the stars gutter, then the sweep in three "
             "skipped frames, left, centre, right (stage 1); recast: The Last Star, the ring turned on one of them "
             "and the left hand already pinched shut; tail: down from the unseen throne."),
    strike=strike("cone", knock="back", power=6, reach=50, angle=70),
    # hold: narrowed to a single 100-stud line of black that puts out one star for 4 s (tier 5)
    release_strike=strike("line", knock="back", power=6, reach=100, width=6),
    hold_fx=[FX("beam", anchor="tip", length=60, width=3.5, dur=0.5, loop=True, color="dark"),
             FX("charge", anchor="tip", size=1.8, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== F: The Eye Behind the Sky
# Committed under super armour (timings kept from v4): he rises with the scepter upright and waits through the 2 s
# windup while the sky goes starless; his left hand opens and the eye opens; three times his head snaps to a victim
# and a column of night falls (tier 4); then he is on the ground with the scepter planted and the whole night drops
# (150 studs, tier 6, Ultimate, Payoff). Tail: he lets himself rise again.
UP = dict(R=(0.3, 0.95, -0.2, 1), aim=(0.12, 0.93, -0.3))


def gaze(side, yaw):
    """The head snaps to a victim and the scepter points down at them: a column of night falls."""
    return K(0.25, emp(lt_p=(0, 2.2, 0), lt=(-8, yaw * 0.4, 0), ut=(-6, yaw * 0.3, 0), head=(26, yaw * 0.6, 22),
                       R=(0.35 * side, -0.25, -0.85, 1), aim=(0.4 * side, -0.45, -0.8), L=(-0.3, 0.9, -0.3, 1),
                       lw=(0, 0, -60), feet=stand(0.2)),
             ease="const", hitstop=0.16, hit=True, hold=0.35, sfx=[_K + "gaze"],
             fx=[FX("ring", anchor="front", dist=30, radius=7, dur=0.5, width=0.8, color="rim"),
                 FX("pillar", anchor="front", dist=30, radius=8, height=150, sky=True, dur=0.8, color="dark"),
                 FX("shake", intensity=0.45, dur=0.3)])


F = Move(
    tap=Clip([
        # he rises with the scepter upright and waits, perfectly still, while the sky goes starless
        K(1.0, emp(lt_p=(0, 2.2, 0), head=(-20, 0, 0), feet=stand(0.2), **UP), ease="inout", label="gather", hold=0.9,
          mark="SuperArmorStart@-1.0", sfx=[SFX(_K + "stars_gutter", delay=-1.0)],
          fx=[FX("darken", intensity=0.75, dur=8.0),
              FX("field", anchor="feet", radius=150, dur=6.0, color="dark"),
              FX("ring", anchor="feet", radius=150, dur=1.4, width=1.0, color="rim")]),
        # his left hand opens to the sky: the eye opens
        K(0.12, emp(lt_p=(0, 2.2, 0), head=(-26, 0, 0), L=(-0.3, 0.9, -0.3, 1), lw=(0, 0, -60), feet=stand(0.2), **UP),
          ease="const", hold=0.5, label="release", sfx=[_K + "eye_open"],
          fx=[FX("hero", shape="eye", anchor="feet", dist=0, size=240, strike=3.4, dur=5.5, color="dark",
                 color2="rim"),
              FX("flash", intensity=0.4, dur=0.2, color="dark")]),
        # three gazes
        gaze(1, -40),
        gaze(-1, 40),
        gaze(1, 0),
        # the scepter lifted once more, slowly
        K(0.5, emp(lt_p=(0, 2.4, 0), head=(-16, 0, 0), L=(-0.3, 0.9, -0.3, 1), lw=(0, 0, -60), feet=stand(0.2), **UP),
          ease="inout", hold=0.45,
          fx=[FX("charge", anchor="tip", size=5.0, dur=0.9, color="dark")]),
        # then he is on the ground with the scepter planted, and the whole night drops (150 studs)
        K(0.12, emp(lt_p=(0, -0.25, 0), head=(8, 0, 0), R=(0.35, -0.3, -0.6, 0.9), aim=(0.15, -0.9, -0.4), ground=True,
                    feet=stand(0.4)),
          ease="const", hitstop=0.3, hit=True, payoff=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.4"],
          sfx=[_K + "night_weight"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=150, dur=1.2, width=4.0, count=4, color="rim"),
              FX("pillar", anchor="feet", radius=14, height=160, sky=True, dur=1.0, color="dark"),
              FX("cracks", anchor="feet", radius=75, dur=2.4, color="rim"),
              FX("burst", anchor="root", size=8.0, count=50, dur=1.6, color="dark", motif="smoke"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, emp(lt_p=(0, -0.25, 0), head=(8, 0, 0), R=(0.35, -0.3, -0.6, 0.9), aim=(0.15, -0.9, -0.4), ground=True,
                   feet=stand(0.4)), ease="linear", hold=0.9),
        Tail("In the silence after the weight, he lets himself rise again."),
        K(1.0, EMPEROR, ease="inout", hold=0.4,
          fx=[FX("aura", anchor="root", size=2.0, dur=2.0, color="dark")]),
    ], notes="Rises with the scepter upright and waits; his left hand opens and the eye opens; three gazes bring "
             "columns of night; then he is on the ground with the scepter planted as the whole night drops; tail: "
             "he rises again."),
    strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=150),
    # hold: an 80-stud eye that follows him for 6 s
    release_strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=80),
    hold_fx=[FX("field", anchor="feet", radius=80, dur=0.4, loop=True, color="dark"),
             FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== Awakening: The Night Unmasked
WRONG_A = emp(lt=(0, 22, 10), ut=(0, -30, 0), head=(10, 60, 30), R=(0.6, 0.2, -0.5, 0.9), aim=(0.4, 0.8, -0.4))
WRONG_B = emp(lt=(6, -18, -8), ut=(-8, 26, 6), head=(-20, -50, 36), L=(-0.9, 0.0, -0.2, 1), lw=(0, 0, -80),
              R=(0.4, -0.7, -0.2, 0.9), aim=(0.2, 0.9, -0.3))
WRONG_C = emp(lt=(-10, 0, 14), ut=(10, 0, -16), head=(30, 0, 40), R=(0.5, 0.5, -0.4, 0.85), aim=(0.3, 0.85, -0.4))
AWAKEN = Clip([
    # utterly still
    K(0.6, emp(head=(-4, 0, 0)), ease="inout", hold=0.9, sfx=[SFX(_K + "dominion_in", delay=-0.6)],
      fx=[FX("darken", intensity=0.65, dur=8.0)]),
    # he flickers between wrong poses like a broken picture
    K(0.3, WRONG_A, ease="const", sfx=[_K + "flicker"],
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.5, color="dark", motif="card")]),
    K(0.12, emp(head=(-4, 0, 0)), ease="const"),
    K(0.4, WRONG_B, ease="const", sfx=[_K + "flicker"],
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.5, color="rim", motif="smoke")]),
    K(0.1, emp(head=(-4, 0, 0)), ease="const"),
    K(0.25, WRONG_C, ease="const", sfx=[_K + "flicker"],
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.5, color="dark", motif="card"),
          FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=12, strike=0.65, dur=5.0,
             color="dark", color2="rim")]),
    K(0.08, WRONG_A, ease="const"),
    K(0.12, WRONG_B, ease="const"),
    # the crown of seven black stars closes round his head (the change)
    K(0.2, emp(lt_p=(0, 0.3, 0), head=(-10, 0, 0), L=(-0.7, -0.3, -0.3, 0.9), lw=(0, 0, -30)), ease="const",
      hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=[_K + "crown"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="dark"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="dark"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=1.0, count=3, color="rim"),
          FX("burst", anchor="head", size=2.4, count=24, dur=1.6, color="rim", motif="star"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.1, emp(lt_p=(0, 0.3, 0), head=(-10, 0, 0), L=(-0.7, -0.3, -0.3, 0.9), lw=(0, 0, -30)), ease="linear",
      hold=0.6),
    # one slow full turn while he rises, the scepter lifting, impossibly smooth
    K(2.2, emp(lt_p=(0, 1.3, 0), head=(-14, 0, 0), L=(-0.7, -0.3, -0.3, 0.9), lw=(0, 0, -30), feet=stand(0.2), **UP),
      ease="inout", spin=360,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="dark"),
          FX("ring", anchor="root", radius=12, dur=2.0, width=0.8, air=True, color="rim")]),
    # and settles, the hand folded behind his back again
    K(0.8, emp(lt_p=(0, 0.6, 0), feet=stand(0.2)), ease="inout", hold=0.9),
], notes="Utterly still, then flickers between wrong poses like a broken picture, the crown of seven black stars "
         "closes (the change), and he turns one slow full circle while rising.")


# =========================================================================================== v5 extras
# Dominion of the Unlit, gained (stepping into night, a cave, his own Emperor's Night): upper body over anything - the
# head tilts the wrong way in one skipped frame and the left hand, behind his back, opens once. The hairline rim
# lights round him and the world's sound drops (dominion_in).
DOMINION_IN = Extra("DominionGained", Clip([
    K(0.4, emp(head=(-4, 0, 0)), ease="inout"),
    K(0.06, emp(head=(-6, -14, 34), L=(-0.15, -0.5, 0.45, 0.55), lw=(0, 0, 40)), ease="const", mark="VFX_Dominion",
      sfx=[_K + "dominion_in"],
      fx=[FX("ring", anchor="root", radius=5, dur=0.6, width=0.6, air=True, color="rim"),
          FX("burst", anchor="head", size=1.4, count=12, dur=0.8, color="rim", motif="star")]),
    K(0.1, emp(head=(-6, -14, 34), L=(-0.15, -0.5, 0.45, 0.55), lw=(0, 0, 40)), ease="linear", hold=0.6),
    K(0.06, emp(head=(-6, -14, 34)), ease="const"),
    K(0.5, emp(head=(-4, 0, 8)), ease="inout"),
], mask="upper", end_rest=False, notes="Dominion gained (upper body): utterly still, then the head tilted the wrong way "
                                       "in a skipped frame, the hidden hand opening once behind his back."),
    role="overlay")

# Dominion broken (a lamp, a Signal Flare, fire or a sun move carves its 12 studs out of his dark): upper body - he
# turns his face slowly away from the light, the scepter's empty ring lowered, the head held level and still
# (dominion_out).
DOMINION_OUT = Extra("DominionBroken", Clip([
    K(0.08, emp(head=(6, 40, -6), ut=(0, 10, 0), R=(0.4, -0.5, -0.3, 0.8), aim=(0.1, -0.6, -0.8)), ease="const",
      mark="VFX_LightCut", sfx=[_K + "dominion_out"],
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=0.8, color="rim")]),
    K(0.9, emp(head=(4, 48, -8), ut=(0, 14, 0), R=(0.4, -0.5, -0.3, 0.8), aim=(0.1, -0.6, -0.8)), ease="inout",
      hold=0.3),
    K(0.6, EMPEROR, ease="inout"),
], mask="upper", end_rest=False, notes="Dominion broken (upper body): his face turned away from the light in one "
                                       "skipped frame, the empty ring lowered, then slowly back."), role="overlay")

# Dominion, held (the body tell while it lasts): he hovers higher than anyone should, utterly still, the head tilted
# far over and the scepter's empty ring held up beside his face like a monocle of night (loop).
DOMINION_IDLE = Extra("DominionIdle", Clip([
    K(0, emp(lt_p=(0, 0.55, 0), head=(-8, -10, 34), R=(0.45, 0.2, -0.45, 0.6), aim=(0.1, 0.95, -0.2),
             feet=stand(0.2))),
    K(1.2, emp(lt_p=(0, 0.6, 0), head=(-8, -10, 36), R=(0.45, 0.2, -0.45, 0.6), aim=(0.1, 0.95, -0.2),
               feet=stand(0.2)), ease="const"),
    K(0.06, emp(lt_p=(0, 0.6, 0), head=(-6, 12, -30), R=(0.45, 0.2, -0.45, 0.6), aim=(0.1, 0.95, -0.2),
                feet=stand(0.2)), ease="const"),
    K(1.2, emp(lt_p=(0, 0.55, 0), head=(-6, 12, -32), R=(0.45, 0.2, -0.45, 0.6), aim=(0.1, 0.95, -0.2),
               feet=stand(0.2)), ease="const"),
    K(0.06, emp(lt_p=(0, 0.55, 0), head=(-8, -10, 34), R=(0.45, 0.2, -0.45, 0.6), aim=(0.1, 0.95, -0.2),
                feet=stand(0.2)), ease="const"),
], loop=True, notes="In Dominion (loop): hovering higher, utterly still, the scepter's empty ring held up by his face; "
                    "the head tilt flips sides in a skipped frame now and then."), role="loop")

# Passive, Eyes Older Than Light: a hidden or invisible enemy within 40 studs shows to him as a white outline - his head
# turns to them in one skipped frame, then his floating body tips toward them and the empty ring is held out at them
# like a lens (sees_you).
SEE = dict(lt=(-26, -34, -8), lt_p=(0, 0.35, -0.3), ut=(-8, -22, 0), head=(14, -30, 16), R=(0.1, 0.3, -1, 1),
           aim=(-0.25, 0.2, -0.95))
SEES = Extra("SeesYou", Clip([
    K(0.3, emp(head=(-2, 0, 0)), ease="inout"),
    K(0.06, emp(head=(4, -46, 14)), ease="const", mark="VFX_Outline", sfx=[_K + "sees_you"],
      fx=[FX("burst", anchor="head", size=1.0, count=8, dur=0.6, color="rim", motif="star")]),
    K(0.8, emp(**SEE), ease="inout", hold=0.5,
      fx=[FX("ring", anchor="tip", radius=2, dur=1.0, width=0.5, air=True, color="rim")]),
    K(0.7, EMPEROR, ease="inout"),
], notes="Passive: his head turns to a hidden enemy in a skipped frame, then his floating body tips toward them and "
         "the empty ring is held out at them like a lens."), role="passive")

# Outcome: landing any hit on him outlines him in white for 1 s - he does not flinch: in one skipped frame his whole
# floating body has turned side-on to whoever hit him, ankles crossed, the scepter lowered, the head tilted at them.
OUTLINED = Extra("Outlined", Clip([
    K(0.06, emp(lt=(0, 80, 0), ut=(0, 16, 0), head=(-4, 34, -26), R=(0.5, -0.7, 0.1, 1), aim=(0.3, -0.9, 0.2),
                legs=ANKLES_CROSSED), ease="const", sfx=[_K + "outlined"], mark="VFX_Outlined",
      fx=[FX("aura", anchor="root", size=1.8, dur=1.0, color="rim")]),
    K(0.1, emp(lt=(0, 80, 0), ut=(0, 16, 0), head=(-4, 34, -26), R=(0.5, -0.7, 0.1, 1), aim=(0.3, -0.9, 0.2),
               legs=ANKLES_CROSSED), ease="linear", hold=0.8),
    K(0.06, EMPEROR, ease="const"),
    K(0.3, EMPEROR, ease="linear"),
], notes="Hit: outlined in white for 1 s; he does not flinch, his whole floating body is simply already side-on to "
         "whoever hit him, the scepter lowered, the head tilted at them; then already back."), role="outcome")

KIT = Kit("???", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[DOMINION_IN, DOMINION_OUT, DOMINION_IDLE, SEES, OUTLINED],
          notes="Outer God: stillness and skipped frames, hovering, the left hand behind his back, never effort. v5: "
                "X with Back Through the Door, C with Cast Down, V with The Last Star; Dominion's state changes and "
                "body tell as extras.")
