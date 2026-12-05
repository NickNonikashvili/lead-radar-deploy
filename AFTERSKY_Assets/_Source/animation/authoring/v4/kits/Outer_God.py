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
"""
from powers_v4_lib import *  # noqa: F401,F403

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
          ease="const", hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("ring", anchor="tip", radius=6, dur=0.6, width=0.8, air=True, color="rim"),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.8, color="accent", motif="star")]),
        K(0.1, emp(lt=(-8, -30, 0), lt_p=(0, -0.25, -0.5), ut=(0, 34, 0), head=(6, 8, 50), R=(0.12, 0.15, -0.95, 0.92),
                   aim=(0.04, 0.3, -0.95), legs=ANKLES_CROSSED), ease="linear", hold=0.36),
    ], notes="Sunk low with the ankles crossed, hips and shoulders turned opposite ways, head tilted far too far; "
             "the empty ring touched to their chest and held there."),
]

# =========================================================================================== Z: Emperor's Night
Z = Move(
    tap=Clip([
        # he rises with both arms spread wide, palms down, the scepter held out and up; every light within 100 studs
        # gutters while he does not move at all
        K(0.6, emp(lt_p=(0, 1.4, 0), head=(-20, 0, 0), R=(0.9, 0.2, -0.25, 1), aim=(0.55, 0.75, -0.35),
                   L=(-0.95, 0.15, -0.2, 1), lw=(0, 0, -10)), ease="inout", label="gather", hold=0.55,
          fx=[FX("darken", intensity=0.5, dur=1.2),
              FX("burst", anchor="root", size=3.0, count=20, dur=1.2, color="dark", motif="smoke"),
              FX("charge", anchor="tip", size=2.0, dur=0.6, color="dark")]),
        # he is simply standing on the ground with the scepter planted: night falls on everything
        K(0.2, emp(lt_p=(0, -0.2, 0), head=(6, 0, 0), R=(0.35, -0.3, -0.6, 0.9), aim=(0.15, -0.9, -0.4),
                   L=(-0.6, -0.5, -0.3, 0.9), lw=(60, 0, 0), ground=True, feet=stand(0.4)),
          ease="const", hitstop=0.1, hit=True, label="release", mark="VFX_Night",
          fx=[FX("zone", anchor="feet", radius=100, dur=3.0, dome=True, color="dark"),
              FX("ring", anchor="feet", radius=100, dur=1.2, width=0.8, color="rim"),
              FX("darken", intensity=0.75, dur=6.0),
              FX("burst", anchor="tip", size=1.4, count=10, dur=0.8, color="rim", motif="spark"),
              FX("shake", intensity=0.25, dur=0.25)]),
        K(0.1, emp(lt_p=(0, -0.2, 0), head=(6, 0, 0), R=(0.35, -0.3, -0.6, 0.9), aim=(0.15, -0.9, -0.4),
                   L=(-0.6, -0.5, -0.3, 0.9), lw=(60, 0, 0), ground=True, feet=stand(0.4)), ease="linear", hold=0.7),
        # and lets himself drift back up
        K(0.9, emp(head=(-2, 0, 0)), ease="inout", hold=0.45),
    ], notes="Rises with both arms spread wide and holds utterly still while the lights gutter; then he is standing "
             "on the ground with the scepter planted as night falls; drifts back up."),
    strike=strike("circle", knock="none", power=0, radius=100),
    hold_fx=[FX("zone", anchor="feet", radius=60, dur=0.4, loop=True, dome=True, color="dark"),
             FX("charge", anchor="tip", size=1.6, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== X: The Door Behind the Stars
FOLD = emp(lt=(-34, 0, 0), ut=(-46, 0, 0), head=(30, 0, 18), R=(0.35, -0.95, -0.3, 1), aim=(0.15, -0.3, -0.95))
X = Move(
    tap=Clip([
        # he creases forward at the waist like folded paper
        K(0.3, FOLD, ease="const", label="gather", hold=0.3,
          fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="dark", motif="card")]),
        # suddenly flat in his own shadow, and gone
        K(0.12, tweak(FOLD, lt_p=(0, -1.35, 0), feet=squat(0.6), ground=True), ease="const", label="release",
          mark=["Teleport", "IFrameStart", "VFX_Fold"],
          fx=[FX("ring", anchor="feet", radius=6, dur=0.5, width=1.0, color="rim"),
              FX("zone", anchor="feet", radius=10, dur=1.6, color="dark")]),
        K(0.2, tweak(FOLD, lt_p=(0, -1.35, 0), feet=squat(0.6), ground=True), ease="linear"),
        # he unfolds slowly behind them, without a sound
        K(0.6, emp(head=(0, 0, 6)), ease="inout", mark=["VFX_Appear", "IFrameEnd"],
          fx=[FX("burst", anchor="root", size=2.4, count=20, dur=1.0, color="accent", motif="star"),
              FX("ring", anchor="root", radius=7, dur=0.8, width=0.8, air=True, color="rim")]),
        # one languid backhand: already done
        K(0.16, emp(lt=(0, 10, 0), ut=(0, 16, 0), head=(0, -10, 0), R=(-0.55, 0.15, -0.6, 0.85),
                    aim=(-0.6, 0.35, -0.7)), ease="inout", hold=0.06),
        K(0.1, emp(lt=(0, -10, 0), ut=(0, -18, 0), head=(0, 10, 0), R=(0.9, 0.0, -0.4, 1), aim=(0.85, 0.0, -0.5)),
          ease="const", hitstop=0.08, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=0, spin=1, width=1.4, dur=0.3, color="dark",
                 particles=True)]),
        K(0.1, emp(lt=(0, -10, 0), ut=(0, -18, 0), head=(0, 10, 0), R=(0.9, 0.0, -0.4, 1), aim=(0.85, 0.0, -0.5)),
          ease="linear", hold=0.6),
    ], notes="Creases forward like folded paper, is suddenly flat in his shadow and gone, unfolds slowly behind them, "
             "one languid backhand in a skipped frame."),
    strike=strike("line", knock="back", power=8, reach=10, width=8),
    motion=teleport("Teleport", 60),
    hold_fx=[FX("zone", anchor="feet", radius=10, dur=0.4, loop=True, color="dark"),
             FX("ring", anchor="feet", radius=3, dur=0.4, width=0.8, loop=True, color="rim")],
)

# =========================================================================================== C: Tithe of Light
LIFT_KNEE = {"LeftUpperLeg": (45, 0, -6), "LeftLowerLeg": (-80, 0, 0)}
C = Move(
    tap=Clip([
        # the left hand comes out from behind his back, palm up, and drifts toward the victim as he leans back
        K(0.5, emp(lt=(10, 8, 0), lt_p=(0, 0.6, 0), ut=(2, 6, 0), head=(4, -6, 0), L=(-0.2, 0.05, -1, 1),
                   lw=(0, 0, 80), legs=LIFT_KNEE), ease="inout", label="gather", hold=0.25,
          fx=[FX("tether", anchor="hand_l", dist=30, width=0.7, dur=0.6, color="dark")]),
        # it closes in a skipped frame: the hand of night has them
        K(0.12, emp(lt=(10, 8, 0), lt_p=(0, 0.6, 0), ut=(2, 6, 0), head=(4, -6, 0), L=(-0.2, 0.05, -1, 1),
                    lw=(-70, 0, 80), legs=LIFT_KNEE),
          ease="const", hitstop=0.12, hit=True, label="release", mark=["GrabStart", "VFX_Grab"],
          fx=[FX("tether", anchor="hand_l", dist=30, width=1.6, dur=0.8, hand=True, color="dark"),
              FX("burst", anchor="front", dist=30, size=2.0, count=16, dur=0.8, color="rim", motif="smoke")]),
        # he floats higher and lifts them without effort while the empty ring drinks their light
        K(0.7, emp(lt=(18, 8, 0), lt_p=(0, 1.2, 0), ut=(6, 6, 0), head=(-10, -6, 0), L=(-0.25, 0.7, -0.75, 0.95),
                   lw=(-70, 0, 80), aim=(0.15, 0.9, -0.35), legs=LIFT_KNEE), ease="inout", hold=0.45,
          fx=[FX("charge", anchor="tip", size=2.6, dur=1.0, color="accent"),
              FX("tether", anchor="hand_l", dist=28, width=1.2, dur=0.8, color="accent"),
              FX("burst", anchor="front", dist=28, size=2.4, count=18, dur=1.2, color="accent", motif="star")]),
        # opens the hand and lets them fall
        K(0.12, emp(lt=(18, 8, 0), lt_p=(0, 1.2, 0), ut=(6, 6, 0), head=(-6, -6, 0), L=(-0.25, 0.7, -0.75, 0.95),
                    lw=(40, 0, 80), aim=(0.15, 0.9, -0.35), legs=LIFT_KNEE), ease="const", mark="GrabEnd",
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=1.0, color="accent", motif="spark")]),
        K(0.1, emp(lt=(18, 8, 0), lt_p=(0, 1.2, 0), ut=(6, 6, 0), head=(-6, -6, 0), L=(-0.25, 0.7, -0.75, 0.95),
                   lw=(40, 0, 80), aim=(0.15, 0.9, -0.35), legs=LIFT_KNEE), ease="linear", hold=0.3),
        # the hand goes back behind his back as he sinks to his usual height
        K(0.6, EMPEROR, ease="inout", hold=0.35,
          fx=[FX("aura", anchor="tip", size=1.4, dur=2.0, color="accent")]),
    ], notes="Leaning back, the left hand drifts out palm up, closes in a skipped frame, lifts the victim as he floats "
             "higher while the ring drinks their light, opens to let them fall, goes back behind his back."),
    strike=strike("point", knock="up", power=6, radius=10, centre=30),
    hold_fx=[FX("cone", anchor="front", length=25, angle=60, dur=0.4, loop=True, color="dark"),
             FX("charge", anchor="tip", size=1.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Every Lamp Goes Out
# seated cross-legged on nothing, as on an unseen throne, the left hand resting on his knee
THRONE = dict(lt_p=(0, 0.9, 0), legs=CROSS_LEGGED, L=(-0.35, -0.45, -0.45, 0.65), lw=(60, 0, 0))
V = Move(
    tap=Clip([
        # he settles cross-legged in the air and the scepter rises to the sky; the stars above gutter one by one
        K(0.7, emp(lt=(-4, 8, 0), ut=(4, 14, 0), head=(-18, -10, 0), R=(-0.1, 1, -0.2, 1), aim=(-0.2, 0.9, -0.35),
                   **THRONE), ease="inout", label="gather", hold=0.45,
          fx=[FX("darken", intensity=0.6, dur=2.4),
              FX("burst", anchor="head", size=3.0, count=20, dur=1.0, color="rim", motif="star", delay=0.2),
              FX("charge", anchor="tip", size=2.2, dur=0.7, color="dark")]),
        # three skipped frames, the shoulders wrung round while the hips stay on the throne: left...
        K(0.1, emp(lt=(-4, -10, 0), ut=(0, 44, 0), head=(0, -30, 0), R=(-0.85, 0.1, -0.55, 1), aim=(-0.85, 0.1, -0.5),
                   **THRONE), ease="const", label="release",
          fx=[FX("slash", anchor="root", radius=14, arc=70, tilt=0, spin=1, width=2.0, dur=0.4, color="dark")]),
        # ...centre (the cone of absolute black)...
        K(0.12, emp(lt=(-10, 0, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.05, 0.05, -1, 1), aim=(0.02, 0.05, -1),
                    **THRONE), ease="const", hitstop=0.12, hit=True,
          fx=[FX("cone", anchor="front", length=50, angle=70, dur=0.7, color="dark"),
              FX("burst", anchor="front", dist=25, size=3.0, count=24, dur=1.2, color="rim", motif="smoke"),
              FX("shake", intensity=0.35, dur=0.25)]),
        # ...right, and he stays exactly where it ends
        K(0.12, emp(lt=(-4, 10, 0), ut=(0, -44, 0), head=(0, 30, 0), R=(0.9, 0.05, -0.45, 1), aim=(0.85, 0.05, -0.5),
                    **THRONE), ease="const",
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=1.4, color="accent", motif="star")]),
        K(0.1, emp(lt=(-4, 10, 0), ut=(0, -44, 0), head=(0, 30, 0), R=(0.9, 0.05, -0.45, 1), aim=(0.85, 0.05, -0.5),
                   **THRONE), ease="linear", hold=0.8),
        K(0.7, EMPEROR, ease="inout", hold=0.3),
    ], notes="Seated cross-legged on nothing with the scepter raised while the stars gutter, then the sweep in three "
             "skipped frames, shoulders wrung round on still hips: left, centre, right; he stays where it ends."),
    strike=strike("cone", knock="back", power=6, reach=50, angle=70),
    hold_fx=[FX("beam", anchor="tip", length=60, width=3.5, dur=0.5, loop=True, color="dark"),
             FX("charge", anchor="tip", size=1.8, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== F: The Eye Behind the Sky
UP = dict(R=(0.3, 0.95, -0.2, 1), aim=(0.12, 0.93, -0.3))


def gaze(side, yaw):
    """The head snaps to a victim and the scepter points down at them: a column of night falls."""
    return K(0.25, emp(lt_p=(0, 2.2, 0), lt=(-8, yaw * 0.4, 0), ut=(-6, yaw * 0.3, 0), head=(26, yaw * 0.6, 22),
                       R=(0.35 * side, -0.25, -0.85, 1), aim=(0.4 * side, -0.45, -0.8), L=(-0.3, 0.9, -0.3, 1),
                       lw=(0, 0, -60), feet=stand(0.2)),
             ease="const", hitstop=0.1, hit=True, hold=0.35,
             fx=[FX("ring", anchor="front", dist=30, radius=7, dur=0.5, width=0.8, color="rim"),
                 FX("pillar", anchor="front", dist=30, radius=8, height=150, sky=True, dur=0.8, color="dark"),
                 FX("shake", intensity=0.45, dur=0.3)])


F = Move(
    tap=Clip([
        # he rises with the scepter upright and waits, perfectly still, while the sky goes starless
        K(1.0, emp(lt_p=(0, 2.2, 0), head=(-20, 0, 0), feet=stand(0.2), **UP), ease="inout", label="gather", hold=0.9,
          fx=[FX("darken", intensity=0.75, dur=8.0),
              FX("field", anchor="feet", radius=150, dur=6.0, color="dark"),
              FX("ring", anchor="feet", radius=150, dur=1.4, width=1.0, color="rim")]),
        # his left hand opens to the sky: the eye opens
        K(0.12, emp(lt_p=(0, 2.2, 0), head=(-26, 0, 0), L=(-0.3, 0.9, -0.3, 1), lw=(0, 0, -60), feet=stand(0.2), **UP),
          ease="const", hold=0.5, label="release",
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
          ease="const", hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=150, dur=1.2, width=4.0, count=4, color="rim"),
              FX("pillar", anchor="feet", radius=14, height=160, sky=True, dur=1.0, color="dark"),
              FX("cracks", anchor="feet", radius=75, dur=2.4, color="rim"),
              FX("burst", anchor="root", size=8.0, count=50, dur=1.6, color="dark", motif="smoke"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, emp(lt_p=(0, -0.25, 0), head=(8, 0, 0), R=(0.35, -0.3, -0.6, 0.9), aim=(0.15, -0.9, -0.4), ground=True,
                   feet=stand(0.4)), ease="linear", hold=0.9),
        # and lets himself rise again
        K(1.0, EMPEROR, ease="inout", hold=0.4,
          fx=[FX("aura", anchor="root", size=2.0, dur=2.0, color="dark")]),
    ], notes="Rises with the scepter upright and waits; his left hand opens and the eye opens; three gazes bring "
             "columns of night; then he is on the ground with the scepter planted as the whole night drops."),
    strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=150),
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
    K(0.6, emp(head=(-4, 0, 0)), ease="inout", hold=0.9,
      fx=[FX("darken", intensity=0.65, dur=8.0)]),
    # he flickers between wrong poses like a broken picture
    K(0.3, WRONG_A, ease="const",
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.5, color="dark", motif="card")]),
    K(0.12, emp(head=(-4, 0, 0)), ease="const"),
    K(0.4, WRONG_B, ease="const",
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.5, color="rim", motif="smoke")]),
    K(0.1, emp(head=(-4, 0, 0)), ease="const"),
    K(0.25, WRONG_C, ease="const",
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.5, color="dark", motif="card"),
          FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=12, strike=0.65, dur=5.0,
             color="dark", color2="rim")]),
    K(0.08, WRONG_A, ease="const"),
    K(0.12, WRONG_B, ease="const"),
    # the crown of seven black stars closes round his head (the change)
    K(0.2, emp(lt_p=(0, 0.3, 0), head=(-10, 0, 0), L=(-0.7, -0.3, -0.3, 0.9), lw=(0, 0, -30)), ease="const",
      hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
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

KIT = Kit("???", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="Outer God: stillness and skipped frames, hovering, the left hand behind his back, never effort.")
