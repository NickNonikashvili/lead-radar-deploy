"""The Broken Moon (God Tier, Element, bare hands): the lantern of the lost road, who took the last blow herself.

She moves as if gravity were hers to set: slow floating drifts, weightless hangs, head-over-heels tumbles that fall
upward, then sudden heavy drops. Her hands trace crescents and circles; her gestures are a guide's (a lantern held
high, a pointing arm, a beckon home) and a shield-bearer's (arms flung wide in front of the people behind her).
v5: the three pieces are always on show (Three Pieces): each time the alignment turns her arms draw the newly lit
piece over her head - a crescent, a half, a full circle (AlignCrescent / AlignHalf / AlignFull); the natural second
phases became recasts.
  M1   moon-palm string: a crescent swipe with the body bent like a crescent, a low crescent with the other palm
       (one arm curved overhead), a rising palm that lifts her weightless off the ground, and a gravity press: she
       floats up curled small and sinks like a stone into a deep horse stance, both palms pressing down.
  Z    Light on the Lost Road: a lantern hand held high, the other shading her eyes, she scans the horizon, finds the
       lost and points, and the column of moonlight falls (stage 1). Recast Beckon Them Home (on hit): she beckons
       and the column walks toward her, carrying everyone in it; then she clasps her hands.
  X    The Pieces Fell Upward: crouched, she falls UP, tumbling backward head over heels to hang upside down at the
       top, arms spread, drifting (stage 1). Recast Crash Down: she rolls on round and crashes down on one knee and
       one palm. Hold: she seizes an enemy and rises with them, then flings them down.
  C    Turn Your Face: she turns her face up and turns the pieces overhead like a great wheel with both hands, stamps
       and throws the gravity pulse out with both palms (stage 1). Recast Turn Again: one more turn of the wheel and a
       second pulse; then she touches the crack on her cheek. Hold: forearms crossed before her face, she takes the
       blow (C_Charge), and the cracked shield bursts outward (C_Release).
  V    Belt of Broken Light: hands joined, she floats up cross-legged and turns one slow orbit in the air, arms out,
       the debris whirling round her (stage 1). Recast Fling Them Out: a second, faster orbit and her arms and legs
       flung wide to throw everyone out; she drifts down onto one knee. Hold: the belt thrown to a far point.
  F    The Night She Broke: she turns to the horizon, flings her arms wide in front of everyone behind her, is struck
       and thrown back arching, curls up in the air as she shatters, throws down the three pieces one arm at a time
       and then with both, lands on one knee with a hand on her heart, and lifts her face.
  Awaken  Whole for One Night: kneeling at the water she touches her reflection, rises tracing the full moon with
       both hands, lifts it over her head, floats up whole as she changes, turns one slow head-over-heels circle in
       the air, and touches down with her light cupped at her chest.
  Extras  AlignCrescent, AlignHalf, AlignFull (overlays: the alignment turns), Hover (passive: her slow fall and
       1.5 s hover).
"""
import math

from powers_v4_lib import *  # noqa: F401,F403
from powers_v4_lib import _auto_release, euler, np


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


def roll(spec, dx):
    """The same pose with the whole body pitched dx more degrees (+ tips backward), arms turning with it: a hand-built
    tumble. Built by hand because K(flip=) leaves its pitch offset on every later beat of the clip, which then solves
    as an airborne tuck with no floor check."""
    lt = spec.get("lt", (0, 0, 0))
    lt2 = (lt[0] + dx, lt[1], lt[2])
    D = euler(lt2) @ euler(lt).T
    out = dict(spec, lt=lt2)
    for k in ("R", "L"):
        a = out.get(k)
        if a is not None:
            v = D @ np.array(a[:3], float)
            out[k] = (float(v[0]), float(v[1]), float(v[2])) + tuple(a[3:])
    return out


# legs straight and together, toes pointed: her floating legs
POINTED = {"RightUpperLeg": (6, 0, 3), "RightLowerLeg": (-8, 0, 0), "RightFoot": (-35, 0, 0),
           "LeftUpperLeg": (2, 0, -3), "LeftLowerLeg": (-14, 0, 0), "LeftFoot": (-35, 0, 0)}
CLASPED = dict(R=(-0.12, 0.2, -0.6, 0.42), L=(0.12, 0.2, -0.6, 0.42))         # hands joined before the chest

# =========================================================================================== M1: moon-palm string
M1 = [
    # 1. a crescent swipe: the body bends like a crescent, the right palm arcs from overhead down across to the right
    Clip([
        K(0.13, S(lt=(4, 30, -5), lt_p=(0, -0.3, 0), ut=(6, 15, -20), head=(-6, 0, 10),
                  R=turned(30, (-0.25, 0.9, -0.2, 0.95)), rw=(-30, 0, 0), L=(-0.6, -0.5, 0.2, 0.8), feet=stand(0.7))),
        K(0.09, S(lt=(-10, -22, 8), lt_p=(0, -0.5, 0), ut=(-4, -20, 20), head=(6, 0, -12),
                  R=turned(-30, (0.75, -0.35, -0.5, 0.97)), rw=(-30, 0, 0), L=(-0.5, 0.6, -0.2, 0.85),
                  feet=lunge("R", 1.1)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=-55, spin=1, width=1.0, dur=0.22, color="main",
                 particles=True),
              FX("slash", anchor="root", radius=9, arc=150, tilt=-50, spin=1, width=0.6, dur=0.22, color="second",
                 delay=0.03)]),
        K(0.16, S(lt=(-6, -20, 6), lt_p=(0, -0.45, 0), ut=(-2, -16, 16), head=(4, 0, -10),
                  R=turned(-26, (0.7, -0.45, -0.4, 0.92)), rw=(-20, 0, 0), L=(-0.5, 0.55, -0.2, 0.8),
                  feet=lunge("R", 1.05)), hold=0.1),
    ], notes="A crescent swipe: the body bent like a crescent, the right palm arcs from overhead down to the right."),
    # 2. a low crescent with the left palm, the right arm curved overhead, leaning hard over
    Clip([
        K(0.12, S(lt=(-6, 35, 4), lt_p=(0, -0.6, 0), ut=(-2, 20, 12), L=turned(55, (-0.85, -0.2, 0.35, 0.9)),
                  R=(0.3, 0.85, 0.1, 0.8), feet=wide(1.15))),
        K(0.08, S(lt=(-10, -30, -6), lt_p=(0, -0.75, 0), ut=(-4, -25, -16), head=(4, 0, 12),
                  L=turned(-55, (0.65, -0.2, -0.7, 0.97)), lw=(-30, 0, 0), R=(0.2, 0.9, 0.15, 0.8), feet=wide(1.2)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=-4, spin=-1, width=1.0, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.4, color="second", motif="shard")]),
        K(0.16, S(lt=(-8, -26, -5), lt_p=(0, -0.7, 0), ut=(-2, -20, -13), head=(4, 0, 10),
                  L=turned(-46, (0.6, -0.3, -0.6, 0.92)), R=(0.2, 0.88, 0.15, 0.8), feet=wide(1.2)), hold=0.1),
    ], notes="A low crescent with the left palm, the right arm curved overhead, leaning hard over."),
    # 3. the rising palm: down low, then the heel of the right hand drives up and lifts her weightless off the ground
    Clip([
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.3, -0.75, -0.4, 0.75),
                  rw=(-70, 0, 0), L=(-0.4, -0.5, -0.3, 0.7), feet=wide(1.0))),
        K(0.09, S(lt=(12, 0, 0), lt_p=(0, 0.7, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.1, 1, -0.25, 0.97),
                  rw=(-70, 0, 0), L=(-0.5, -0.6, 0.2, 0.85), feet=air(0.3, 0.1), legs=POINTED, air=True),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("pillar", anchor="front", dist=4, radius=4, height=30, dur=0.6, color="main"),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.5, color="second", motif="shard")]),
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, 0.75, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.12, 0.95, -0.25, 0.92),
                 rw=(-50, 0, 0), L=(-0.55, -0.55, 0.2, 0.85), feet=air(0.3, 0.1), legs=POINTED, air=True),
          ease="inout", hold=0.08),
    ], notes="Down low, then a rising palm that lifts her weightless off the ground for a moment."),
    # 4. the gravity press: she floats up curled small, hands crossed at her chest, then sinks like a stone into a
    #    deep upright horse stance, both palms pressing down at her sides as if pushing the air into the ground
    Clip([
        K(0.15, S(lt=(-6, 0, 0), lt_p=(0, 0.8, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(-0.3, 0.3, -0.5, 0.42),
                  L=(0.3, 0.3, -0.5, 0.42), feet=air(0.4, 0.8), legs=TUCK, air=True), ease="out", hold=0.06,
          tremble=1.0),
        K(0.09, S(lt=(6, 0, 0), lt_p=(0, -0.95, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.65, -0.72, -0.15, 0.9),
                  rw=(-80, 0, 0), L=(-0.65, -0.72, -0.15, 0.9), lw=(-80, 0, 0), feet=wide(1.3)),
          ease="in", snap=0.15, hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, count=2, color="second"),
              FX("cone", anchor="front", dist=1, length=14, angle=50, dur=0.4, color="main"),
              FX("cracks", anchor="feet", radius=9, dur=1.2, color="second"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.9, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.65, -0.7, -0.2, 0.88),
                 rw=(-70, 0, 0), L=(-0.65, -0.7, -0.2, 0.88), lw=(-70, 0, 0), feet=wide(1.3)), hold=0.24),
    ], notes="Floats up curled small, then sinks like a stone into a deep upright horse stance, both palms pressing "
             "down at her sides, shoving 10 studs; 0.35 s stagger."),
]

# =========================================================================================== Z: Light on the Lost Road
# Stage 1 (lock ~1.1 s): the lantern raised, a hand shading her eyes, she scans and finds the lost: the silver circle
# opens on the ground up to 80 studs ahead at ~0.42 s (the warning) and she points: the 12-stud column of moonlight falls
# 0.4 s later (~0.82 s, Medium, tier 3; Crescent sweeps it 25 studs along her aim, Half shields allies inside 10%, Full
# slams enemies down and grounds them 1.5 s). Recast (0.8 s, on hit): Beckon Them Home - she beckons and the column
# walks 25 studs toward her, hitting again (Medium, Payoff on the grounded) and carrying everyone in it.
LANTERN = dict(R=(0.3, 0.95, -0.1, 0.85), L=(-0.05, 0.55, -0.45, 0.35))       # lantern held high, a hand shading the eyes
Z_POINT = S(lt=(-10, 0, 0), lt_p=(0, -0.35, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.1, 0.15, -1, 0.97),
            L=(-0.5, -0.45, 0.2, 0.75), feet=lunge("R", 1.0))
BECKON_OUT = S(lt=(4, 15, 0), lt_p=(0, -0.2, 0), ut=(4, 10, 0), head=(0, 10, 0), R=(0.45, 0.4, 0.05, 0.55),
               rw=(40, 0, 0), L=(-0.5, -0.45, 0.2, 0.75), feet=stand(0.6))
BECKON_IN = S(lt=(2, 15, 0), lt_p=(0, -0.2, 0), ut=(2, 10, 0), head=(0, 10, 0), R=(0.3, 0.3, -0.75, 0.75),
              L=(-0.5, -0.45, 0.2, 0.75), feet=stand(0.6))
CLASP_END = S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(-6, 0, 10), **CLASPED, feet=stand(0.45))


def column_fx(dist, delay):
    return [FX("pillar", anchor="front", dist=dist, radius=12, height=160, dur=1.0, sky=True, color="main",
               delay=delay),
            FX("ring", anchor="front", dist=dist, radius=14, dur=0.8, width=2.0, count=2, color="second",
               delay=delay),
            FX("burst", anchor="front", dist=dist, size=3.0, count=26, dur=1.2, color="main", motif="star",
               delay=delay + 0.05)]


Z = Move(
    tap=Clip([
        # the lantern raised, a hand shading her eyes, looking far off...
        K(0.22, S(lt=(4, -10, 0), lt_p=(0, -0.1, 0), ut=(6, -10, 0), head=(4, -25, 0), **LANTERN, feet=stand(0.55)),
          ease="inout",
          fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.8, color="main"),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.8, color="second", motif="star")]),
        # ...there: she leans toward them, and a silver circle opens on the ground far ahead
        K(0.2, S(lt=(-4, 5, 0), lt_p=(0, -0.2, 0), ut=(-2, 5, 0), head=(6, 10, 0), **LANTERN, feet=lunge("R", 0.6)),
          ease="inout", label="gather", hold=0.08, tremble=0.6, sfx=["broken_moon/glass_chime"],
          fx=[FX("zone", anchor="front", dist=50, radius=12, dur=0.6, runes=True, color="main"),
              FX("ring", anchor="front", dist=50, radius=12, dur=0.5, width=1.0, color="accent")]),
        # the lantern arm swings down to point the way, and the column of moonlight falls
        K(0.1, Z_POINT, snap=0.2, tier="Medium", hit=(0.15, 0.4), label="release", fx=column_fx(50, 0.15)),
        K(0.2, tweak(Z_POINT, lt=(-8, 0, 0), lt_p=(0, -0.32, 0), R=(0.1, 0.12, -0.97, 0.95)), hold=0.25),
        Cut("Beckon Them Home", window=0.8, on_hit=True,
            strike=strike("circle", knock="pull", power=8, radius=12, centre=25),
            notes="She beckons and the column walks 25 studs toward her, hitting again (Medium; Payoff on anyone "
                  "grounded by Full) and carrying everyone in it: enemies dragged into her reach, allies carried home "
                  "with their Half shield. Skip it and the column stays where it fell."),
        # she beckons the lost home
        K(0.18, BECKON_OUT, ease="inout", sfx=["broken_moon/beckon"]),
        K(0.12, BECKON_IN, snap=0.15, tier="Medium", payoff=True, hit=True, fx=column_fx(25, 0.0)),
        K(0.16, BECKON_OUT, ease="inout", hold=0.06,
          fx=[FX("burst", anchor="front", dist=12, size=2.0, count=16, dur=1.2, color="second", motif="star")]),
        Tail("She clasps her hands, head tilted."),
        K(0.4, CLASP_END, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.6, color="main", motif="star")]),
    ], notes="Lantern held high, a hand shading her eyes, she finds the lost and points: the column falls; recast: she "
             "beckons and the column walks toward her; she clasps her hands."),
    strike=strike("circle", knock="down", power=8, radius=12, centre=50, reach=80),
    release_strike=strike("line", knock="none", power=0, reach=70, width=8, damage=False, road_s=5, pin=0.6,
                          ally_speed=0.25),
    hold_fx=[FX("beam", anchor="front", length=70, width=4.0, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=1.8, dur=0.4, loop=True, color="second")],
)
# Hold: the road. The lantern arm sweeps down from high overhead along her aim and a 70-stud ribbon of moonlight
# lies on the ground for 5 s (allies on it +25% speed; enemies crossing it pinned 0.6 s, once each).
Z.release = Clip([
    K(0, S(lt=(-4, 5, 0), lt_p=(0, -0.2, 0), ut=(-2, 5, 0), head=(6, 10, 0), **LANTERN, feet=lunge("R", 0.6))),
    K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.15, 0.9, -0.4, 0.95),
              L=(-0.5, -0.45, 0.2, 0.75), feet=lunge("R", 0.7)), ease="out", label="release", hold=0.06),
    K(0.3, S(lt=(-12, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.1, -0.3, -0.95, 0.97),
             L=(-0.5, -0.45, 0.2, 0.75), feet=lunge("R", 1.1)), ease="inout", tier="Light", hit=(0.0, 0.3),
      sfx=["broken_moon/road"],
      fx=[FX("beam", anchor="front", length=70, width=5.0, dur=5.0, color="main"),
          FX("burst", anchor="front", dist=35, size=3.0, count=30, dur=5.0, color="accent", motif="star")]),
    K(0.25, tweak(Z_POINT, lt=(-8, 0, 0)), ease="inout", hold=0.2),
    K(0.4, CLASP_END, ease="inout", hold=0.3),
], notes="Hold: the lantern arm swept down along her aim, laying a road of moonlight; she clasps her hands.")

# =========================================================================================== X: The Pieces Fell Upward
# Stage 1 (lock ~0.9 s): crouched, palms on the air below her, she flips her own gravity and falls UP (55 studs in any
# direction, straight up included): a backward tumble through a ring of violet light (the take-off ring nudges anyone
# at her feet: Light) to hang upside down at the top, arms spread, drifting. Recast (0.8 s): Crash Down - she rolls on
# round and crashes down on one knee and one palm: the shockwave glows 0.3 s, then 20 studs launch 10 studs up
# (Medium, tier 3; Payoff on the weightless and the grounded). Skip it and she drifts down slowly (60% fall, hover).
X_HANG = S(lt=(0, 0, 0), lt_p=(0, 3.3, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.9, -0.35, 0.1, 0.95),
           L=(-0.9, -0.35, 0.1, 0.95), feet=air(0.3, 0.1), legs=POINTED, air=True)    # arms spread, legs together
X_CROUCH = S(lt=(-20, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.45, -0.6, -0.3, 0.8),
             rw=(-60, 0, 0), L=(-0.45, -0.6, -0.3, 0.8), lw=(-60, 0, 0), feet=wide(1.0))
X_KNEEL = S(lt=(-22, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.3, -0.92, -0.2, 0.95),
            rw=(-60, 0, 0), L=(-0.55, 0.2, 0.4, 0.85), feet=kneel("L"))
X = Move(
    tap=Clip([
        # crouched, palms on the air below her, gathering the pull of the sky
        K(0.2, X_CROUCH, ease="in", label="gather", hold=0.1, tremble=1.2, sfx=["broken_moon/gravity_flip"],
          fx=[FX("ring", anchor="feet", radius=10, dur=0.6, width=1.4, color="second"),
              FX("charge", anchor="root", size=2.4, dur=0.4, color="second")]),
        # she falls UP: a backward tumble through a ring of violet light
        K(0.12, roll(tweak(X_HANG, lt_p=(0, 1.2, 0), R=(0.4, 0.8, 0.2, 0.95), L=(-0.4, 0.8, 0.2, 0.95)), 60),
          ease="out", mark="SFX_Jump", label="release", tier="Light", hit=(0.0, 0.1),
          fx=[FX("ring", anchor="root", radius=8, dur=0.7, width=1.6, air=True, color="second"),
              FX("trail", anchor="root", dur=0.8, width=3.0, afterimages=5, color="main"),
              FX("burst", anchor="feet", size=2.0, count=18, dur=0.7, color="main", motif="dust")]),
        K(0.16, roll(tweak(X_HANG, lt_p=(0, 2.6, 0)), 120), ease="linear"),
        # hanging upside down at the top, arms spread, drifting
        K(0.2, roll(X_HANG, 200), ease="out", hold=0.12, mark="VFX_Hang",
          fx=[FX("burst", anchor="root", size=2.2, count=20, dur=1.2, color="main", motif="dust")]),
        Cut("Crash Down", window=0.8, reoffer=3.0,
            strike=strike("circle", knock="up", power=10, radius=20, launch=10),
            notes="She rolls on round and crashes down on one knee and one palm: the 20-stud shockwave glows round "
                  "her 0.3 s, then launches everyone in it 10 studs (Medium, tier 3; Payoff on the weightless and "
                  "the grounded; Full doubles the radius). Skip it and she drifts down at 60% fall speed and can "
                  "hover 1.5 s."),
        K(0.14, roll(tweak(X_HANG, lt_p=(0, 3.0, 0), R=(0.6, 0.2, -0.6, 0.95), L=(-0.6, 0.2, -0.6, 0.95)), 260),
          ease="in", fx=[FX("ring", anchor="feet", radius=20, dur=0.4, width=1.4, color="second", delay=-0.1)]),
        # rolling on round and diving down...
        K(0.12, roll(S(lt=(-40, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.25, -0.4, -0.85, 0.95),
                       L=(-0.4, 0.4, 0.5, 0.9), feet=air(0.4, 0.6), legs=TUCK, air=True), 320), ease="in"),
        # ...to crash on one knee and one palm: a crescent of cracks
        K(0.08, roll(S(lt=(-28, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.3, -0.95, -0.2, 0.97),
                       rw=(-80, 0, 0), L=(-0.6, 0.3, 0.45, 0.85), feet=kneel("L")), 360),
          ease="in", tier="Medium", payoff=True, hit=True, mark=["VFX_Impact", "Impact", "Land"],
          sfx=["broken_moon/crash"],
          fx=[FX("ring", anchor="feet", radius=20, dur=0.8, width=3.0, count=2, color="second"),
              FX("cracks", anchor="feet", radius=20, dur=2.0, color="second"),
              FX("burst", anchor="feet", size=4.0, count=34, dur=0.9, color="main", motif="dust"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.7, dur=0.4)]),
        K(0.2, roll(X_KNEEL, 360), hold=0.1),
        Tail("She rises from the crater."),
        K(0.45, roll(S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.45, -0.7, -0.2, 0.8),
                       L=(-0.45, -0.7, -0.2, 0.8), feet=stand(0.55)), 360), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="main", motif="dust")]),
        K(0.38, roll(REST, 360), ease="inout"),
    ], notes="Crouched, she falls up in a backward tumble and hangs upside down at the top with her arms spread; "
             "recast: she rolls on round and crashes down on one knee and one palm.", end_rest=False),
    strike=strike("circle", knock="none", power=0, radius=6, damage=False),
    motion=rise("SFX_Jump", "VFX_Hang", 30, hold=0.8),
    release_strike=strike("point", knock="down", power=10, at="GrabEnd", radius=8, grab=True, knockdown=0.8),
    release_motion=rise("GrabStart", "GrabEnd", 30, hold=0.2),
    hold_fx=[FX("ring", anchor="feet", radius=8, dur=0.4, loop=True, width=1.0, color="second"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)
# Hold: she seizes one enemy within 8 studs and they fall 30 studs upward together; at the top she lets go and flings
# them down to a knockdown landing (tier 3); she drifts down after them.
X.release = Clip([
    K(0, X_CROUCH),
    K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.1, 0.0, -1, 0.97),
              L=(-0.5, -0.5, 0.2, 0.8), feet=lunge("R", 1.1)), ease="out", label="release", tier="Light", hit=True,
      mark="GrabStart", sfx=["broken_moon/seize"],
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.5, color="second", motif="dust")]),
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(0.2, 0.9, -0.3, 0.95),
             L=(-0.8, -0.3, 0.1, 0.9), feet=air(0.3, 0.1), legs=POINTED, air=True), ease="out", hold=0.2,
      sfx=["broken_moon/gravity_flip"],
      fx=[FX("ring", anchor="root", radius=8, dur=0.7, width=1.6, air=True, color="second"),
          FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=5, color="main")]),
    K(0.1, S(lt=(-16, 0, 0), lt_p=(0, 2.4, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, -0.8, -0.5, 0.97),
             L=(-0.8, -0.2, 0.1, 0.9), feet=air(0.3, 0.3), legs=POINTED, air=True), snap=0.2, tier="Medium",
      hit=True, mark="GrabEnd",
      fx=[FX("trail", anchor="front", dist=4, dur=0.5, width=2.0, afterimages=4, color="second")]),
    K(0.6, S(lt=(2, 0, 0), lt_p=(0, 0.8, 0), ut=(4, 0, 0), head=(-2, 0, 0), R=(0.7, -0.5, -0.1, 0.9),
             L=(-0.7, -0.5, -0.1, 0.9), feet=air(0.3, 0.1), legs=POINTED, air=True), ease="inout"),
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.05, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.45, -0.7, -0.2, 0.8),
             L=(-0.45, -0.7, -0.2, 0.8), feet=tiptoe(0.5)), ease="inout", mark="Land", hold=0.2),
], notes="Hold release: a hand shot out to seize them, up together with the fist raised, then flung down; she drifts "
         "down after them.")

# =========================================================================================== C: Turn Your Face
# Stage 1 (lock ~1.2 s): she turns her face up and lifts her hands to the rim of the great wheel overhead (the bell
# tone: which piece lights next is the warning), turns the pieces one step with her whole body and stamps, throwing the
# 30-stud gravity pulse out with both palms at ~0.97 s (Medium, tier 3), shaped by the new alignment: Crescent throws
# 20 studs, Half lifts them weightless 1 s, Full pulls 15 studs in and slams them down. Recast (0.8 s): Turn Again -
# one more step of the wheel and a second pulse shaped by the next piece (Medium, Payoff on the weightless).
WHEEL_0 = S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(22, 0, 0), R=(0.45, 0.85, 0.0, 0.9),
            L=(-0.45, 0.85, 0.0, 0.9), feet=stand(0.6))
WHEEL_1 = S(lt=(6, 20, 0), lt_p=(0, -0.2, 0), ut=(10, 12, 0), head=(22, -10, 0),
            R=turned(32, (0.45, 0.85, 0.0, 0.9)), L=turned(32, (-0.45, 0.85, 0.0, 0.9)), feet=stand(0.6))
WHEEL_2 = S(lt=(6, 40, 0), lt_p=(0, -0.25, 0), ut=(10, 22, 0), head=(20, -25, 0),
            R=turned(62, (0.45, 0.85, 0.0, 0.9)), L=turned(62, (-0.45, 0.85, 0.0, 0.9)), feet=stand(0.6))
STAMP = S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.95, -0.15, -0.1, 0.97),
          rw=(0, 0, -70), L=(-0.95, -0.15, -0.1, 0.97), lw=(0, 0, 70), feet=wide(1.2))
CROSSED_FACE = S(lt=(-8, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(-14, 0, 0), R=(-0.15, 0.55, -0.5, 0.45),
                 L=(0.15, 0.55, -0.5, 0.45), feet=lunge("L", 0.8))


def pulse_fx():
    return [FX("ring", anchor="feet", radius=30, dur=1.0, width=3.0, count=3, color="main"),
            FX("burst", anchor="root", size=5.0, count=40, dur=1.0, color="accent", motif="shard"),
            FX("cracks", anchor="feet", radius=20, dur=1.8, color="second"),
            FX("flash", intensity=0.3, dur=0.12, color="core"),
            FX("shake", intensity=0.7, dur=0.4)]


C = Move(
    tap=Clip([
        # she turns her face up and lifts her hands to the rim of the great wheel overhead
        K(0.22, WHEEL_0, ease="inout", label="gather", sfx=["broken_moon/wheel"],
          fx=[FX("ring", anchor="feet", radius=30, dur=0.9, width=1.6, color="second")]),
        # and turns the pieces one step, with her whole body
        K(0.3, WHEEL_1, ease="inout"),
        K(0.24, WHEEL_2, ease="inout", hold=0.1, tremble=1.2, label="release"),
        # she stamps and throws the gravity pulse out with both palms
        K(0.1, STAMP, snap=0.2, tier="Medium", hit=True, mark="VFX_Aura", sfx=["broken_moon/pulse"], fx=pulse_fx()),
        K(0.18, tweak(STAMP, lt=(-2, 0, 0), lt_p=(0, -0.5, 0)), hold=0.06),
        Cut("Turn Again", window=0.8,
            strike=strike("circle", knock="back", power=12, radius=30),
            notes="One more step of the wheel and a second 30-stud pulse shaped by the next piece (Medium; Payoff on "
                  "anyone left weightless by Half). The choice: chain the pieces (Half's lift into Full's slam, or "
                  "Full's pull into Crescent's throw), or keep the alignment she has and move."),
        K(0.2, WHEEL_1, ease="inout", sfx=["broken_moon/wheel"]),
        K(0.22, WHEEL_2, ease="inout", hold=0.06, tremble=1.2),
        K(0.1, STAMP, snap=0.2, tier="Medium", payoff=True, hit=True, sfx=["broken_moon/pulse"], fx=pulse_fx()),
        K(0.16, tweak(STAMP, lt=(-2, 0, 0), lt_p=(0, -0.5, 0)), hold=0.04),
        Tail("She straightens and touches the crack on her cheek."),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), R=(0.6, -0.6, -0.1, 0.85), L=(-0.6, -0.6, -0.1, 0.85),
                 feet=stand(0.6)), ease="inout"),
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(6, 0, -10), R=(0.05, 0.55, -0.4, 0.35),
                  L=(-0.5, -0.6, 0.0, 0.8), feet=stand(0.5)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="accent", motif="shard")]),
    ], notes="She turns her face up, turns the pieces overhead like a wheel, stamps and throws the pulse out with both "
             "palms; recast: the wheel turned again and a second pulse; she touches her cheek."),
    strike=strike("circle", knock="back", power=12, at="VFX_Aura", radius=30),
    release_strike=strike("circle", knock="back", power=12, radius=20, scales_with_absorbed=True),
    hold_fx=[FX("shield", anchor="root", radius=7, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="accent")],
)
# Hold (up to 2 s): she takes the blow for someone - forearms crossed before her face, braced, a cracked silver disc
# over her or an ally within 40 studs absorbing up to 30% of max health.
C.charge = Clip([
    K(0, CROSSED_FACE, mark="VFX_ChargeLoop", sfx=["broken_moon/shield_crack"],
      fx=[FX("shield", anchor="root", radius=7, dur=1.0, color="main")]),
    K(0.35, tweak(CROSSED_FACE, lt=(-4, 0, 0), lt_p=(0, -0.45, 0), head=(-10, 0, 0)), ease="inout", tremble=1.5),
    K(0.35, CROSSED_FACE, ease="inout", hold=0.1),
], loop=True, notes="Forearms crossed before her face, braced, trembling under the blows the shield takes.")
# Release: whatever the shield absorbed cracks and bursts outward (up to tier 4, 20 studs).
C.release = Clip([
    K(0, CROSSED_FACE),
    K(0.1, tweak(CROSSED_FACE, lt_p=(0, -0.5, 0), head=(-6, 0, 0), R=(-0.1, 0.45, -0.6, 0.4),
                 L=(0.1, 0.45, -0.6, 0.4)), ease="in", label="release", tremble=2.0),
    K(0.1, tweak(STAMP, R=(0.9, 0.3, -0.3, 0.97), L=(-0.9, 0.3, -0.3, 0.97), lt=(8, 0, 0), ut=(10, 0, 0)), snap=0.2,
      tier="Heavy", hit=True, sfx=["broken_moon/shield_crack"],
      fx=[FX("ring", anchor="root", radius=20, dur=0.8, width=3.0, count=2, color="accent"),
          FX("burst", anchor="root", size=5.0, count=44, dur=1.0, color="accent", motif="shard"),
          FX("flash", intensity=0.35, dur=0.12, color="core"),
          FX("shake", intensity=0.7, dur=0.4)]),
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), R=(0.6, -0.6, -0.1, 0.85), L=(-0.6, -0.6, -0.1, 0.85),
             feet=stand(0.6)), ease="inout"),
    K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(6, 0, -10), R=(0.05, 0.55, -0.4, 0.35),
              L=(-0.5, -0.6, 0.0, 0.8), feet=stand(0.5)), ease="inout", hold=0.35),
], notes="Hold release: the crossed forearms thrown apart as the cracked shield bursts outward; a hand to her cheek.")

# =========================================================================================== V: Belt of Broken Light
# Stage 1 (lock ~1.4 s): hands joined, up onto her toes: the debris gathers round the 40-stud ring for 0.6 s (the
# warning), she floats up cross-legged and turns one slow orbit with her arms out: everyone inside is caught in orbit
# from ~0.8 s (Medium, 1.2 s stun) and swung round her once. Recast (0.7 s): Fling Them Out - a second, faster orbit
# and her arms and legs flung wide: everyone in orbit is thrown 30 studs outward (Heavy, tier 4; Crescent 45 studs,
# Full slammed into the ground tier 5; Payoff on the weightless). Skip it and the belt swings them round once more and
# throws them when it ends (3 s) while she drifts down free.
V_FLOAT = S(lt=(0, 0, 0), lt_p=(0, 1.3, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.95, 0.1, -0.1, 0.9), rw=(0, 0, 60),
            L=(-0.95, 0.1, -0.1, 0.9), lw=(0, 0, -60), feet=air(0.5, 0.5), legs=CROSS_LEGGED, air=True)
V_TOES = S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(6, 0, 0), head=(-8, 0, 0), **CLASPED, feet=tiptoe(0.45))
V_FLING = S(lt=(8, 0, 0), lt_p=(0, 1.2, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.9, 0.4, -0.2, 0.97),
            rw=(-50, 0, 0), L=(-0.9, 0.4, -0.2, 0.97), lw=(-50, 0, 0), feet=air(0.7, 0.4), legs=STAR_AIR, air=True)


def fling_fx(dist=0):
    return [FX("ring", anchor="front" if dist else "feet", dist=dist, radius=40, dur=1.0, width=4.0, count=3,
               color="main"),
            FX("burst", anchor="root", size=6.0, count=46, dur=1.0, color="main", motif="star"),
            FX("flash", intensity=0.35, dur=0.15, color="core"),
            FX("shake", intensity=0.8, dur=0.45)]


V = Move(
    tap=Clip([
        # hands joined, up onto her toes: the debris gathers
        K(0.2, V_TOES, ease="inout", sfx=["broken_moon/debris"],
          fx=[FX("lift", anchor="feet", radius=40, count=34, dur=1.2, color="main"),
              FX("ring", anchor="feet", radius=40, dur=0.6, width=1.2, color="accent")]),
        # ...and up into the air, sitting cross-legged on nothing
        K(0.3, tweak(V_FLOAT, **CLASPED, rw=(0, 0, 0), lw=(0, 0, 0)), ease="inout", label="gather", hold=0.08,
          tremble=0.6, fx=[FX("zone", anchor="feet", radius=40, dur=3.0, color="second")]),
        # one slow orbit, arms out, the belt of debris whirling round her and catching everyone inside
        K(0.7, V_FLOAT, spin=360, ease="inout", tier="Medium", hit=(-0.45, 0.05), label="release",
          sfx=["broken_moon/orbit"],
          fx=[FX("hero", shape="emblem", species="halo", anchor="feet", dist=0, size=40, strike=0.3, dur=3.0,
                 color="main", color2="accent", delay=-0.6),
              FX("debris", anchor="feet", count=24, size=2.2, dur=1.8, delay=-0.5),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=2.0, color="main", delay=-0.3)]),
        K(0.12, tweak(V_FLOAT, lt_p=(0, 1.35, 0)), hold=0.02),
        Cut("Fling Them Out", window=0.7, reoffer=2.4,
            strike=strike("circle", knock="back", power=30, radius=40),
            notes="A second, faster orbit and her arms and legs flung wide: everyone in orbit is thrown 30 studs "
                  "outward (Heavy, tier 4; Crescent 45 studs; Full slams them into the ground, tier 5; Payoff on the "
                  "weightless). Skip it and the belt swings them round once more and throws them when it ends (3 s) "
                  "while she drifts down free."),
        K(0.4, tweak(V_FLOAT, lt_p=(0, 1.4, 0)), spin=360, ease="inout",
          fx=[FX("burst", anchor="root", size=4.0, count=34, dur=0.8, color="accent", motif="star", delay=-0.3)]),
        # and flings everything out: arms and legs thrown wide
        K(0.12, V_FLING, snap=0.2, tier="Heavy", payoff=True, hit=True, sfx=["broken_moon/fling"], fx=fling_fx()),
        Tail("She drifts down onto one knee and rises."),
        K(0.35, S(lt=(-10, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(-8, 0, 0), R=(0.5, -0.5, -0.3, 0.85),
                  L=(-0.5, -0.5, -0.3, 0.85), feet=kneel("R")), ease="inout", mark="Land", hold=0.1,
          fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=1.2, color="second")]),
        K(0.45, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.45, -0.7, -0.2, 0.8),
                  L=(-0.45, -0.7, -0.2, 0.8), feet=stand(0.5)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="root", size=3.0, count=22, dur=1.8, color="accent", motif="star")]),
    ], notes="Hands joined, she floats up cross-legged and turns one orbit with her arms out; recast: a second orbit "
             "and the fling with arms and legs thrown wide; she drifts down onto one knee."),
    strike=strike("circle", knock="none", power=12, radius=40, stun=1.2),
    release_strike=strike("circle", knock="none", power=12, radius=40, centre=70, stun=1.2, belt_s=3),
    hold_fx=[FX("lift", anchor="feet", radius=30, count=20, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="accent")],
)
# Hold: the belt gathered between her joined hands, turning; release throws it to a point within 70 studs, where it
# orbits 3 s and catches enemies the same way.
V.charge = Clip([
    K(0, V_TOES, mark="VFX_ChargeLoop", sfx=["broken_moon/orbit"],
      fx=[FX("lift", anchor="hands", radius=4, count=12, dur=0.9, color="main")]),
    K(0.4, tweak(V_TOES, lt=(4, 25, 0), ut=(6, 15, 0), head=(-8, 10, 0)), ease="inout"),
    K(0.4, tweak(V_TOES, lt=(4, -25, 0), ut=(6, -15, 0), head=(-8, -10, 0)), ease="inout"),
], loop=True, notes="The belt held between her joined hands, turning round her as she sways on her toes.")
V.release = Clip([
    K(0, V_TOES),
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(-0.1, 0.6, 0.4, 0.7),
              L=(0.1, 0.6, 0.4, 0.7), feet=tiptoe(0.5)), ease="inout", label="release", hold=0.06),
    K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.35, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.15, 0.25, -0.97, 0.97),
             L=(-0.15, 0.25, -0.97, 0.97), feet=lunge("R", 1.2)), snap=0.2, tier="Medium", hit=(0.3, 0.5),
      sfx=["broken_moon/fling"],
      fx=[FX("hero", shape="emblem", species="halo", anchor="front", dist=70, size=40, strike=0.4, dur=3.0,
             color="main", color2="accent"),
          FX("trail", anchor="front", dist=10, dur=0.5, width=3.0, afterimages=5, color="accent"),
          FX("debris", anchor="front", dist=70, count=24, size=2.2, dur=1.8, delay=0.3)]),
    K(0.3, tweak(V_TOES, feet=stand(0.5), lt_p=(0, -0.15, 0)), ease="inout", hold=0.4),
], notes="Hold release: the belt flung forward from her joined hands to orbit a far point.")

# =========================================================================================== F: The Night She Broke
# 0-2 s windup: she turns to the black horizon where the Myth Engine charges (super armor) and flings her arms wide in
# front of everyone behind her: every ally within 120 studs gets a 40% shield for 6 s. The beam strikes her at ~2.0 s:
# thrown back arching, she shatters (curled up in the air) and throws down the three pieces: the Crescent with one
# arm at ~3.2 s (30 studs, Heavy), the Half with the other at ~3.6 s (40 studs, Heavy) and the Full with both at
# ~4.1 s (50 studs, Ultimate), each shadow showing ~1.2 s before it lands. Tail: one knee, a hand on her heart, her
# face lifted.
F_CURL = S(lt=(-30, 0, 0), lt_p=(0, 1.4, 0), ut=(-10, 0, 0), head=(-16, 0, 0), R=(-0.2, -0.3, -0.7, 0.5),
           L=(0.2, -0.3, -0.7, 0.5), feet=air(0.4, 0.8), legs=TUCK, air=True)


def shadow_fx(dist, radius, delay=0.0):
    return [FX("zone", anchor="front", dist=dist, radius=radius, dur=1.2, color="dark", delay=delay),
            FX("ring", anchor="front", dist=dist, radius=radius, dur=1.2, width=1.4, color="second", delay=delay)]


F = Move(
    tap=Clip([
        # she turns to the black horizon, where the Myth Engine is charging
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(16, 0, 0), R=(0.4, -0.7, -0.1, 0.8),
                 L=(-0.4, -0.7, -0.1, 0.8), feet=lunge("L", 0.7)), ease="inout", hold=0.2, mark="SuperArmorStart",
          sfx=["broken_moon/engine_charge"],
          fx=[FX("darken", intensity=0.75, dur=9.0),
              FX("charge", anchor="front", dist=90, size=10, dur=1.6, color="core")]),
        # she flings her arms wide in front of everyone behind her: every ally is shielded
        K(0.5, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.95, 0.25, 0.1, 0.95),
                 rw=(-40, 0, 0), L=(-0.95, 0.25, 0.1, 0.95), lw=(-40, 0, 0), feet=wide(1.0)), ease="inout",
          label="gather", hold=0.75, tremble=0.8,
          fx=[FX("field", anchor="feet", radius=120, dur=6.0, color="main"),
              FX("shield", anchor="root", radius=9, dur=1.4, color="main"),
              FX("rays", anchor="feet", radius=60, count=8, height=160, dur=2.0, color="second")]),
        # the beam strikes her: thrown back arching off her feet (the Crescent's shadow appears)
        K(0.1, S(lt=(28, 0, 0), lt_p=(0, 0.5, 0), ut=(16, 0, 0), head=(18, 0, 0), R=(0.8, 0.5, 0.35, 0.97),
                 L=(-0.8, 0.5, 0.35, 0.97), feet=air(0.4, 0.3), legs=POINTED, air=True),
          snap=0.15, hitstop=0.3, label="release", sfx=["broken_moon/beam"],
          fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
              FX("beam", anchor="front", length=90, width=7.0, dur=0.6, color="core"),
              FX("ring", anchor="root", radius=12, dur=0.8, width=3.0, air=True, color="main"),
              FX("shake", intensity=1.0, dur=0.6)] + shadow_fx(30, 30, 0.32)),
        # she shatters: curled up in the air as the moon breaks into three (the Half's shadow)
        K(0.3, F_CURL, ease="out", hold=0.1, sfx=["broken_moon/shatter"],
          fx=[FX("hero", shape="orb", species="moon", anchor="feet", dist=0, size=30, strike=0.1, dur=3.0,
                 color="main", color2="second"),
              FX("burst", anchor="root", size=6.0, count=46, dur=1.2, color="second", motif="ember")]
          + shadow_fx(40, 40, 0.08)),
        K(0.45, tweak(F_CURL, lt_p=(0, 1.5, 0), head=(-10, 0, 0)), ease="inout", tremble=1.2,
          fx=shadow_fx(40, 50)),
        K(0.2, tweak(F_CURL, lt=(-26, -12, 0), R=(0.5, 0.1, -0.5, 0.8)), ease="inout"),
        # the Crescent: one arm flung down to her right
        K(0.1, S(lt=(-20, -20, 0), lt_p=(0, 1.45, 0), ut=(-6, -10, 0), head=(4, 0, 0), R=(0.7, -0.6, -0.3, 0.97),
                 rw=(-50, 0, 0), L=(0.2, -0.3, -0.7, 0.5), feet=air(0.4, 0.8), legs=TUCK, air=True),
          snap=0.2, tier="Heavy", hit=True, sfx=["broken_moon/piece_fall"],
          fx=[FX("meteor", anchor="front", dist=30, radius=30, count=11, size=4.0, dur=1.0, color="main"),
              FX("ring", anchor="front", dist=30, radius=30, dur=0.9, width=3.0, color="second", delay=0.3)]),
        K(0.2, F_CURL, ease="inout"),
        # the Half: the other arm flung down to her left
        K(0.1, S(lt=(-20, 20, 0), lt_p=(0, 1.5, 0), ut=(-6, 10, 0), head=(4, 0, 0), L=(-0.7, -0.6, -0.3, 0.97),
                 lw=(-50, 0, 0), R=(-0.2, -0.3, -0.7, 0.5), feet=air(0.4, 0.8), legs=TUCK, air=True),
          snap=0.2, tier="Heavy", hit=True, sfx=["broken_moon/piece_fall"],
          fx=[FX("meteor", anchor="front", dist=40, radius=40, count=13, size=5.0, dur=1.0, color="second"),
              FX("ring", anchor="front", dist=40, radius=40, dur=0.9, width=3.0, color="main", delay=0.3)]),
        # the Full: both arms raised high...
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, 1.7, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.2, 1, 0.15, 0.95),
                  L=(-0.2, 1, 0.15, 0.95), feet=air(0.4, 0.4), legs=POINTED, air=True), ease="inout", hold=0.12,
          tremble=1.5),
        # ...thrown down as she lands on one knee: the great crater
        K(0.12, S(lt=(-34, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.2, -0.75, -0.6, 0.97),
                  L=(-0.2, -0.75, -0.6, 0.97), feet=kneel("R")), ease="in", tier="Ultimate", hit=True,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd", "Land"], sfx=["broken_moon/piece_fall"],
          fx=[FX("meteor", anchor="front", dist=40, radius=48, count=15, size=6.0, dur=1.0, color="main"),
              FX("ring", anchor="front", dist=40, radius=50, dur=1.2, width=5.0, count=4, color="second"),
              FX("cracks", anchor="front", dist=40, radius=50, dur=2.4, color="second"),
              FX("debris", anchor="front", dist=40, count=26, size=2.6, dur=1.6),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        Tail("A hand on her heart, head bowed; then she rises and lifts her face, palms open, as rose dust falls."),
        K(0.5, S(lt=(-14, 0, 0), lt_p=(0, -0.88, 0), ut=(-6, 0, 0), head=(-20, 0, 0), R=(-0.15, 0.1, -0.55, 0.38),
                 L=(-0.45, -0.5, -0.3, 0.6), feet=kneel("R")), ease="inout", hold=0.4),
        K(0.7, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(18, 0, 0), R=(0.6, -0.4, -0.35, 0.85),
                 rw=(0, 0, 60), L=(-0.6, -0.4, -0.35, 0.85), lw=(0, 0, -60), feet=stand(0.55)), ease="inout",
          hold=0.6,
          fx=[FX("aura", anchor="root", size=2.4, dur=3.0, color="second"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.2, color="accent", motif="ember")]),
    ], notes="She turns to the horizon, flings her arms wide before everyone behind her, is struck and thrown back, "
             "curls up as she shatters, throws down three pieces (one arm, the other, both), lands on one knee with "
             "a hand on her heart, lifts her face."),
    strike=strike("circle", knock="back", power=25, radius=50, centre=40, shield_allies=0.4),
    hold_fx=[FX("field", anchor="feet", radius=80, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Whole for One Night
A_FLOAT = S(lt=(4, 0, 0), lt_p=(0, 2.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.8, -0.45, -0.3, 0.95), rw=(0, 0, 50),
            L=(-0.8, -0.45, -0.3, 0.95), lw=(0, 0, -50), feet=air(0.3, 0.1), legs=POINTED, air=True)
AWAKEN = Clip([
    # kneeling at the floodwater, she leans over her reflection and reaches down to touch it
    K(0.6, S(lt=(-35, 0, 0), lt_p=(0, -0.88, 0), ut=(-10, 0, 0), head=(-18, 0, 0), R=(0.25, -0.85, -0.45, 0.95),
             L=(-0.45, -0.5, -0.4, 0.6), feet=kneel("R")), ease="inout", hold=0.3,
      fx=[FX("darken", intensity=0.55, dur=8.5),
          FX("zone", anchor="front", dist=4, radius=10, dur=2.4, color="second")]),
    K(0.3, S(lt=(-38, 0, 0), lt_p=(0, -0.92, 0), ut=(-12, 0, 0), head=(-20, 0, 0), R=(0.25, -0.9, -0.4, 0.97),
             L=(-0.45, -0.5, -0.4, 0.6), feet=kneel("R")), ease="inout", hold=0.4, sfx=["broken_moon/glass_chime"],
      fx=[FX("ring", anchor="front", dist=3, radius=6, dur=1.2, width=0.8, count=3, color="main")]),
    # she rises, hands meeting high over her head...
    K(0.7, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.08, 1, 0.0, 0.95),
             L=(-0.08, 1, 0.0, 0.95), feet=stand(0.5)), ease="inout"),
    # ...and traces the full moon: down round the sides...
    K(0.8, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.95, 0.1, -0.2, 0.95),
             L=(-0.95, 0.1, -0.2, 0.95), feet=stand(0.5)), ease="inout",
      fx=[FX("ring", anchor="front", dist=3, radius=4, dur=1.6, width=0.8, air=True, color="main")]),
    # ...to meet at the bottom
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.25, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(0.1, -0.8, -0.5, 0.95),
             L=(-0.1, -0.8, -0.5, 0.95), feet=stand(0.5)), ease="inout", mark="VFX_Windup",
      fx=[FX("charge", anchor="hands", size=2.4, dur=0.9, color="main")]),
    # she lifts the whole moon over her head like a crown
    K(0.6, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(12, 0, 0), head=(-8, 0, 0), R=(0.25, 0.95, 0.1, 0.75),
             L=(-0.25, 0.95, 0.1, 0.75), feet=tiptoe(0.5)), ease="inout", hold=0.3, tremble=0.8,
      sfx=["broken_moon/align_full"]),
    # the change: she floats up, whole, arms opening low
    K(0.16, tweak(A_FLOAT, lt_p=(0, 1.0, 0)), snap=0.15, hitstop=0.22, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="orb", species="moon", anchor="feet", dist=0, size=40, strike=0.15, dur=5.0,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=7, height=150, dur=1.0, color="main"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="main", motif="shard"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.4, A_FLOAT, ease="inout", hold=0.3,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # one slow head-over-heels circle in the air: gravity is hers
    K(0.55, roll(A_FLOAT, 120), ease="in"),
    K(0.55, roll(tweak(A_FLOAT, lt_p=(0, 2.4, 0)), 240), ease="linear",
      fx=[FX("burst", anchor="root", size=2.4, count=20, dur=1.2, color="second", motif="star")]),
    K(0.55, roll(A_FLOAT, 360), ease="out"),
    # she touches down on her toes, her light cupped at her chest
    K(0.6, roll(S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(-0.1, 0.1, -0.55, 0.42),
                  rw=(0, 0, 60), L=(0.1, 0.1, -0.55, 0.42), lw=(0, 0, -60), feet=tiptoe(0.45)), 360), ease="inout",
      mark="Land", hold=0.8,
      fx=[FX("ring", anchor="feet", radius=16, dur=0.8, width=1.6, color="main"),
          FX("burst", anchor="hands", size=1.6, count=14, dur=1.6, color="main", motif="star")]),
    K(0.4, roll(REST, 360), ease="inout"),
], notes="Kneeling at the water she touches her reflection, rises tracing the full moon with both hands, lifts it "
         "over her head, floats up whole as she changes, turns one slow head-over-heels circle in the air, and "
         "touches down with her light cupped at her chest.", end_rest=False)


# =========================================================================================== v5 extras
# Three Pieces, the body tell (upper body, over anything): the alignment turns (every 12 s and on C) and her arms
# draw the newly lit piece over her head, so enemies can read what her moves will do.
def align(name, pose, sound, note):
    return Extra(name, Clip([
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(14, 0, 0), R=(0.3, 0.5, -0.4, 0.6),
                  L=(-0.3, 0.5, -0.4, 0.6), feet=stand(0.55)), ease="inout"),
        K(0.16, pose, snap=0.12, sfx=[sound],
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=0.8, color="main", motif="star")]),
        K(0.25, pose, hold=0.25, tremble=0.5),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.12, 0), ut=(4, 0, 0), R=(0.3, -0.9, 0.0, 0.9), L=(-0.3, -0.9, 0.0, 0.9),
                 feet=stand(0.55)), ease="inout"),
    ], mask="upper", notes=note), role="overlay")


ALIGN_CRESCENT = align("AlignCrescent", S(lt=(4, 0, -6), lt_p=(0, -0.15, 0), ut=(6, 0, -20), head=(12, 0, 10),
                                          R=(-0.1, 1, 0.1, 0.93), rw=(-30, 0, 0), L=(0.15, -0.5, -0.5, 0.7),
                                          feet=stand(0.55)),
                       "broken_moon/align_crescent",
                       "The Crescent lights (upper body): her right arm raised high and the body bent away under it like a "
                       "crescent, the left hand curved in front of her waist.")
ALIGN_HALF = align("AlignHalf", S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(10, -20, 0),
                                  R=(1, 0.15, -0.1, 0.95), rw=(0, 0, 60), L=(-0.25, -0.9, 0.1, 0.9), feet=stand(0.55)),
                   "broken_moon/align_half",
                   "The Half lights (upper body): her right arm held out level like the flat edge of a half moon, the "
                   "left straight down.")
ALIGN_FULL = align("AlignFull", S(lt=(6, 0, 0), lt_p=(0, -0.12, 0), ut=(10, 0, 0), head=(16, 0, 0),
                                  R=(-0.15, 1, 0.1, 0.95), L=(0.15, 1, 0.1, 0.95), feet=stand(0.55)),
                   "broken_moon/align_full",
                   "The Full lights (upper body): both arms raised straight overhead, hands close together.")

# Lantern for Night Travelers (passive): she falls at 60% speed and can hover 1.5 s - legs together, toes pointed,
# arms low and open, a slow bob.
HOVER = Extra("Hover", Clip([
    K(0, S(lt=(2, 0, 0), lt_p=(0, 1.0, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.7, -0.6, -0.1, 0.9), rw=(0, 0, 50),
           L=(-0.7, -0.6, -0.1, 0.9), lw=(0, 0, -50), feet=air(0.3, 0.1), legs=POINTED, air=True),
      sfx=["broken_moon/mist"],
      fx=[FX("burst", anchor="feet", size=1.4, count=10, dur=1.0, color="second", motif="dust")]),
    K(0.5, S(lt=(4, 0, 0), lt_p=(0, 1.15, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.75, -0.5, -0.1, 0.9), rw=(0, 0, 50),
             L=(-0.75, -0.5, -0.1, 0.9), lw=(0, 0, -50), feet=air(0.3, 0.1), legs=POINTED, air=True), ease="inout"),
    K(0.5, S(lt=(2, 0, 0), lt_p=(0, 1.0, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.7, -0.6, -0.1, 0.9), rw=(0, 0, 50),
             L=(-0.7, -0.6, -0.1, 0.9), lw=(0, 0, -50), feet=air(0.3, 0.1), legs=POINTED, air=True), ease="inout"),
], loop=True, notes="Her slow fall and hover: legs together, toes pointed, arms low and open, a slow bob."),
    role="passive")

KIT = Kit("The Broken Moon", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[ALIGN_CRESCENT, ALIGN_HALF, ALIGN_FULL, HOVER],
          notes="v5: Beckon Them Home, Crash Down (the design's own recast), Turn Again and Fling Them Out recasts; "
                "the road, seize-and-rise, cracked-shield and thrown-belt holds; the three alignment tells and Hover.")
