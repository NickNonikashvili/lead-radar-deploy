"""The Tortoise (Fable, Form, unarmed): Slow and Steady. Every move is heavy, planted and patient, and lands like a drum.

v5: every 1 s he keeps moving or attacking adds a Steady stack (max 10, Unhurried at 10); his moves are re-cut so
the stomps, the flag, the slam and the wake land on the design's own beats.
  M1   four heavy forefoot swipes: an overhead claw brought down like a drumstick, a low flat swipe with the left
       forefoot across the front, a two-handed ground scoop that flings sand up, and a double-arm clap-down onto the
       ground from overhead.
  Z    Plod On: three sumo stomps in 1 s (right leg high, stomp; left leg high, stomp; both arms raised with the
       right leg up, the biggest stomp), each quaking a wedge of sand ahead (stage 1) | tail: he exhales on his knees.
  X    The Fox Drops the Flag: draws the starting line as he sets like a sprinter, the fox's flag drops at 0.4 s, he
       throws his arms out and hauls the target in twice to the line (stage 1) | recast on hit: False Start, both
       fists slammed on the line pop the stunned target up | tail: a polite bow.
  C    Never Once Stopped: into his shell with his arms crossed over his head, deeper as the jade ring grows, a
       starfish jump at 0.6 s and the sit-down shell slam, then up into a squat (stage 1) | tail: up with his arms
       folded, unbothered.
  V    The Hare Wakes Too Late: palms together at his cheek (a pillow), the giant hare curls up asleep, he rocks to
       one side and back (stage 1) | recast: Lullaby, two more rocking sways that deepen the snore | recast: Wake
       Up!, arms spread wide and a CLAP that wakes the hare early | tail: he laughs holding his belly.
  F    The Winning Post: his arms spread at the finish ribbon, a crouch, and at 1.2 s he rises into the Champion
       Tortoise and stomps the first milestone up (stage 1) | recast: Break the Ribbon, three slow plodding steps,
       his chest to the ribbon, bursting through it jumping with his arms in a V, the quake | tail: a champion's
       bow and waves to the cheering animals.
  Awaken  The One Who Won Slowly: sits cross-legged in meditation, rises slowly with his palms lifting, curls into
       his shell, bursts out with the gleaming dome and laurel crown (the change), turns slowly to show it, and
       stomps once.
  Extras  Hush (passive: tiptoeing past the napping hare), Unhurried (the 10 Steady stroll, upper body),
       ChampionStomp (the Champion Tortoise's M1).
"""
from powers_v4_lib import *  # noqa: F401,F403

KNEES = dict(R=(0.4, -0.75, -0.35, 0.72), L=(-0.4, -0.75, -0.35, 0.72))      # hands on his knees
SHELL = dict(R=(-0.3, 0.6, -0.3, 0.55), L=(0.3, 0.6, -0.3, 0.55))           # arms crossed over his head
LEGS_OUT = {"RightUpperLeg": (86, 0, 12), "RightLowerLeg": (-8, 0, 0), "LeftUpperLeg": (86, 0, -12),
            "LeftLowerLeg": (-8, 0, 0)}                                     # sat down, legs straight out in front


def _sand(dist, size=1.0):
    """A drumbeat thud with a ripple of sand."""
    return [FX("ring", anchor="front", dist=dist, radius=8 * size, width=1.2, dur=0.5, color="accent"),
            FX("burst", anchor="front", dist=dist, size=1.8 * size, count=int(14 * size), dur=0.6, color="accent",
               motif="dust"),
            FX("shake", intensity=0.3 * size, dur=0.2)]


# =========================================================================================== M1: forefoot swipes
M1 = [
    # 1. up on his toes with the right claw raised high, then a step in and the claw chopped down like a drumstick
    Clip([
        K(0.2, S(lt=(8, -10, 0), lt_p=(0, -0.05, 0), ut=(10, -8, 0), head=(-8, 0, 0), R=(0.35, 0.95, 0.15, 0.95),
                 rw=(30, 0, 0), L=(-0.45, 0.2, -0.6, 0.75), feet=tiptoe(0.65)), ease="inout"),
        K(0.1, S(lt=(-22, 6, 0), lt_p=(0, -0.8, 0), ut=(-12, 6, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.9, 1),
                 rw=(-50, 0, 0), L=(-0.5, -0.3, 0.3, 0.75), feet=lunge("R", 1.35)), ease="in", hitstop=0.08,
          hit=True, mark="ComboWindow@+0.1", sfx=["the_tortoise/drumbeat"], fx=_sand(4)),
        K(0.24, S(lt=(-18, 6, 0), lt_p=(0, -0.75, 0), ut=(-10, 4, 0), head=(8, 0, 0), R=(0.15, -0.5, -0.85, 0.95),
                  rw=(-40, 0, 0), L=(-0.5, -0.35, 0.3, 0.75), feet=lunge("R", 1.3)), hold=0.12),
    ], notes="Up on his toes with the claw raised, then a step in and an overhead claw chopped down."),
    # 2. a low flat swipe with the left forefoot across the front
    Clip([
        K(0.22, S(lt=(-2, 22, 0), lt_p=(0, -0.3, 0), ut=(-2, 16, 0), L=(-0.95, -0.15, 0.15, 1), lw=(0, 0, -30),
                  R=(0.4, -0.5, -0.45, 0.7), feet=one_leg("R"), legs=knee_lift("L", 85, -80)), ease="inout"),
        K(0.1, S(lt=(-14, -18, 0), lt_p=(0, -0.95, 0), ut=(-8, -14, 0), L=(0.4, -0.4, -0.85, 1), lw=(0, 0, 30),
                 R=(0.55, -0.4, 0.0, 0.7), feet=wide(1.15, 0.2)), hitstop=0.08, hit=True, mark="ComboWindow@+0.1",
          sfx=["the_tortoise/drumbeat"],
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=-4, spin=-1, width=1.6, dur=0.3, color="main")]
          + _sand(5)),
        K(0.24, S(lt=(-10, -16, 0), lt_p=(0, -0.9, 0), ut=(-6, -12, 0), L=(0.35, -0.45, -0.8, 0.95),
                  R=(0.55, -0.4, 0.0, 0.7), feet=wide(1.12, 0.2)), hold=0.12),
    ], notes="The left knee raised with the forefoot cocked wide, then stamped down into a low flat swipe across the front."),
    # 3. a two-handed ground scoop that flings sand up into the target
    Clip([
        K(0.22, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.2, -0.85, -0.5, 1),
                  L=(-0.2, -0.85, -0.5, 1), rw=(40, 0, 0), lw=(40, 0, 0), feet=squat(0.95)), ease="inout"),
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.2, 0.55, -0.8, 1),
                 L=(-0.2, 0.55, -0.8, 1), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=tiptoe(0.7)), snap=0.15,
          hitstop=0.08, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="front", dist=4, size=2.6, count=26, dur=0.8, color="accent", motif="dust"),
              FX("cone", anchor="front", length=10, angle=50, dur=0.4, color="accent"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.24, S(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.25, 0.45, -0.8, 0.95),
                  L=(-0.25, 0.45, -0.8, 0.95), feet=stand(0.7)), hold=0.12),
    ], notes="Both hands scoop the ground and fling a spray of sand up into the target."),
    # 4. both hands clasped into one great hammer over his right shoulder and swung down across to low left
    Clip([
        K(0.24, S(lt=(4, -24, 0), lt_p=(0, -0.35, 0), ut=(8, -18, 0), head=(-6, 0, 0), R=(0.35, 0.6, 0.2, 0.55),
                  L=(0.55, 0.5, 0.15, 0.8), feet=wide(1.0)), ease="inout", hold=0.06, tremble=1.0),
        K(0.12, S(lt=(-14, 14, 0), lt_p=(0, -0.8, 0), ut=(-20, 18, 0), head=(12, 0, 0), R=(-0.35, -0.55, -0.75, 0.95),
                  L=(-0.2, -0.55, -0.8, 0.85), feet=wide(1.12, 0.2)), ease="in", hitstop=0.12, hit=True,
          sfx=["the_tortoise/drumbeat"],
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=-50, spin=1, width=2.0, dur=0.3, color="main")]
          + _sand(4, 1.4) + [FX("cracks", anchor="front", dist=4, radius=9, dur=1.2, color="main")]),
        K(0.26, S(lt=(-12, 12, 0), lt_p=(0, -0.78, 0), ut=(-16, 14, 0), head=(10, 0, 0), R=(-0.3, -0.6, -0.7, 0.92),
                  L=(-0.18, -0.6, -0.75, 0.82), feet=wide(1.1, 0.2)), hold=0.12),
    ], notes="Both hands clasped into one hammer over his right shoulder, swung down across to low left."),
]

# =========================================================================================== Z: Plod On
# Stage 1 (lock 1.1 s): the design's three steps in 1 s, stomps at 0.33, 0.66 and 1.0 s, 5 studs each, under super
# armour (light hits can't stop them); the third and biggest pops enemies up. Tail: he exhales on his knees.


def _stomp(dist, dt=0.12, big=False, label=None, mark=None):
    s = 1.35 if big else 1.0
    return K(dt, S(lt=(-14 if big else -8, 0, 0), lt_p=(0, -1.0 if big else -0.95, 0), ut=(-10 if big else -4, 0, 0),
                   head=(10, 0, 0), feet=wide(1.15, 0.2),
                   **(dict(R=(0.4, -0.8, -0.3, 0.75), L=(-0.4, -0.8, -0.3, 0.75)) if big else KNEES)),
             ease="in", hitstop=0.16 if big else 0.1, tier="Heavy" if big else None, hit=True, label=label, mark=mark,
             sfx=["the_tortoise/drumbeat"],
             fx=[FX("cone", anchor="front", length=14 * s, angle=60, dur=0.5, color="accent"),
                 FX("burst", anchor="front", dist=dist, size=3.0 * s, count=int(24 * s), dur=0.8, color="accent",
                    motif="dust"),
                 FX("ring", anchor="feet", radius=4, width=1.0, dur=0.6, color="main"),
                 FX("shake", intensity=0.45 * s, dur=0.3)]
             + ([FX("burst", anchor="front", dist=10, size=3.0, count=20, dur=1.0, color="main", motif="leaf")]
                if big else []))


_EXHALE = S(lt=(-10, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(6, 0, 0), feet=wide(1.1, 0.2), **KNEES)
Z = Move(
    tap=Clip([
        # the right leg lifted high, leaning on the left: a low war drum rolls (the warning)
        K(0.2, S(lt=(4, 0, -14), lt_p=(0, -0.1, 0), ut=(4, 0, -6), R=(0.85, 0.1, -0.2, 0.95),
                 L=(-0.4, -0.75, -0.35, 0.7), feet=one_leg("L"), legs=knee_lift("R", 100, -80)), ease="inout",
          label="gather", mark=["SuperArmorStart", "VFX_Plod"], sfx=["the_tortoise/drum_roll"],
          fx=[FX("charge", anchor="feet", size=2.4, dur=0.4, color="main"),
              FX("ring", anchor="feet", radius=6, width=1.0, dur=0.6, color="main")]),
        _stomp(7, dt=0.13, label="release", mark="VFX_Step1"),
        # the left leg lifted high
        K(0.2, S(lt=(4, 0, 14), lt_p=(0, -0.1, 0), ut=(4, 0, 6), L=(-0.85, 0.1, -0.2, 0.95),
                 R=(0.4, -0.75, -0.35, 0.7), feet=one_leg("R"), legs=knee_lift("L", 100, -80)), ease="inout"),
        _stomp(7, dt=0.13),
        # both arms raised, the right leg up again, higher
        K(0.21, S(lt=(8, 0, -12), lt_p=(0, -0.05, 0), ut=(8, 0, -4), head=(-6, 0, 0), R=(0.5, 0.9, -0.1, 1),
                  L=(-0.5, 0.9, -0.1, 1), feet=one_leg("L"), legs=knee_lift("R", 110, -75)), ease="inout",
          tremble=0.8),
        _stomp(7, dt=0.13, big=True, mark="VFX_Step3"),
        K(0.1, tweak(_EXHALE, lt_p=(0, -0.95, 0)), mark="SuperArmorEnd"),
        Tail("He exhales on his knees while the sand settles in three wedges ahead."),
        K(0.3, _EXHALE, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=12, size=4.0, count=24, dur=1.6, color="accent", motif="dust")]),
    ], notes="Three sumo stomps in 1 s, right, left and a big one with both arms raised, each quaking a 14-stud wedge "
             "(stage 1, 1.1 s); tail: he exhales on his knees."),
    strike=strike("cone", knock="up", power=5, reach=14, angle=60),
    motion=dash("VFX_Plod", "VFX_Step3", 15),
    # the hold keeps plodding (up to 6 steps): each step widens the wedge 2 studs; at 10 Steady the last step cracks a
    # 24-stud fissure that knocks down. The release clip starts on the first stomp, so it travels the last two steps.
    release_strike=strike("cone", knock="up", power=5, reach=14, angle=60, widen_per_step=2, max_steps=6,
                          fissure_radius=24, fissure_steady=10),
    release_motion=dash("VFX_Step1", "VFX_Step3", 10),
    hold_fx=[FX("ring", anchor="feet", radius=5, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=6, dur=0.4, loop=True, color="accent", motif="dust")],
)

# =========================================================================================== X: the fox drops the flag
# Stage 1 (lock 1.1 s): the fox judge appears by the target with its flag up (the warning), he draws the line as he
# sets, the flag drops at 0.4 s: arms out, two hauls, the target lands stunned on the line. Recast on hit: False
# Start, both fists slammed on the line pop the stunned target up. Tail: he straightens and bows politely.
_HAUL = S(lt=(18, 0, 0), lt_p=(0, -0.98, 0), ut=(9, 0, 0), head=(-4, 0, 0), R=(0.35, -0.05, -0.15, 0.45),
          L=(-0.35, -0.05, -0.15, 0.45), feet=lunge("L", 1.35))
# the hold, the racetrack: from the starter's set the fox raises its flag and paints a 60-stud track ahead (harmless:
# enemies on it are slowed 20%), the flag drops and he sets off down it marching, knees up and arms swinging, proud and
# in no hurry at all.
_MARCH_A = S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(0.25, -0.5, 0.7, 0.8),
             L=(-0.25, 0.35, -0.85, 0.8), feet=one_leg("L"), legs=knee_lift("R", 80, -85))
_MARCH_B = S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(0.25, 0.35, -0.85, 0.8),
             L=(-0.25, -0.5, 0.7, 0.8), feet=one_leg("R"), legs=knee_lift("L", 80, -85))
X_TRACK = Clip([
    # "set": hips up off the knee, eyes down the track as the fox raises its flag and the track is painted
    K(0.18, S(lt=(-38, 0, 0), lt_p=(0, -0.65, 0), ut=(-12, 0, 0), head=(22, 0, 0), R=(0.2, -0.85, -0.4, 1),
              L=(-0.2, -0.85, -0.4, 1), feet=lunge("L", 1.15)), ease="inout", hold=0.12, hit=True,
      mark="VFX_Track", sfx=["the_tortoise/fox_flag"],
      fx=[FX("summon", anchor="front", dist=8, count=1, size=5, dur=1.6, color="second"),
          FX("cone", anchor="front", length=60, angle=8, dur=2.0, color="accent"),
          FX("burst", anchor="front", dist=20, size=2.4, count=16, dur=1.0, color="accent", motif="dust"),
          FX("burst", anchor="front", dist=45, size=2.4, count=16, dur=1.0, color="accent", motif="dust",
             delay=0.1)]),
    # the flag drops: GO, up off the line with an arm swung high
    K(0.1, S(lt=(-16, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(10, 0, 0), R=(0.25, 0.35, -0.85, 0.8),
             L=(-0.25, -0.5, 0.7, 0.8), feet=lunge("L", 1.2)), ease="inout", mark="VFX_Go",
      sfx=["the_tortoise/drumbeat"],
      fx=[FX("burst", anchor="feet", size=2.0, count=14, dur=0.7, color="accent", motif="dust")]),
    # marching: the right foot tucked up as it passes under him...
    K(0.08, S(lt=(-10, 0, 0), lt_p=(0, -0.2, 0), ut=(0, 0, 0), head=(8, 0, 0), R=(0.25, -0.1, 0.2, 0.8),
              L=(-0.25, 0.0, -0.4, 0.8), feet=one_leg("L", 0.6),
              legs={"RightUpperLeg": (25, 0, 0), "RightLowerLeg": (-100, 0, 0)}), ease="linear"),
    # ...the right knee up, arms swinging...
    K(0.14, _MARCH_A, ease="out"),
    K(0.14, S(lt=(-12, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.25, -0.2, 0.35, 0.75),
              L=(-0.25, 0.1, -0.6, 0.75), feet=lunge("R", 1.25)), ease="in", sfx=["the_tortoise/drumbeat"],
      fx=_sand(2, 0.7)),
    # ...then the left
    K(0.2, _MARCH_B, ease="out"),
    K(0.14, S(lt=(-12, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.25, 0.1, -0.6, 0.75),
              L=(-0.25, -0.2, 0.35, 0.75), feet=lunge("L", 1.25)), ease="in", mark="VFX_Stride",
      sfx=["the_tortoise/drumbeat"], fx=_sand(2, 0.7)),
    Tail("Chin up, arms swinging, he plods on down his racetrack: slow and steady."),
    K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.25, -0.75, 0.35, 0.85),
             L=(-0.25, -0.75, -0.3, 0.85), feet=stand(0.6)), ease="inout", hold=0.45,
      fx=[FX("burst", anchor="root", size=2.0, count=12, dur=1.4, color="main", motif="leaf")]),
], notes="Hold, the racetrack: a starter's set as the fox paints the track, GO, two proud marching steps down it; "
         "tail: chin up, plodding on.")

X = Move(
    tap=Clip([
        # bent over, one finger to the sand at his right: the fox judge appears by the target, flag raised
        K(0.14, S(lt=(-24, -12, 0), lt_p=(0, -0.7, 0), ut=(-10, -8, 0), head=(14, 0, 0), R=(0.6, -0.75, -0.3, 1),
                  L=(-0.4, -0.45, -0.2, 0.62), feet=lunge("L", 1.05)), ease="inout", sfx=["the_tortoise/fox_flag"],
          fx=[FX("summon", anchor="front", dist=30, count=1, size=5, dur=1.6, color="second"),
              FX("burst", anchor="front", dist=30, size=2.0, count=14, dur=0.8, color="second", motif="star")]),
        # set like a sprinter on one knee, the finger drawing the starting line as both hands come to it
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, -1.02, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.2, -0.85, -0.45, 1),
                  L=(-0.2, -0.85, -0.45, 1), feet=kneel("R")), ease="inout", label="gather",
          sfx=["the_tortoise/line_draw"],
          fx=[FX("cracks", anchor="front", dist=3, radius=9, dur=2.0, color="accent"),
              FX("burst", anchor="front", dist=3, size=1.6, count=12, dur=0.8, color="accent", motif="dust")]),
        # the flag drops (0.4 s): both arms thrown out at the target
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.1, 0.1, -1, 1),
                 L=(-0.1, 0.1, -1, 1), feet=lunge("L", 1.35)), ease="in", hitstop=0.1, hit=True, mark="GrabStart",
          label="release",
          fx=[FX("tether", anchor="hands", dist=30, width=1.6, dur=0.6, hand=True, color="main"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # hauled in, sitting back, twice
        K(0.18, tweak(_HAUL, lt=(14, 0, 0), lt_p=(0, -0.92, 0)), ease="out", sfx=["the_tortoise/haul"],
          fx=[FX("tether", anchor="hands", dist=22, width=1.6, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=20, size=2.6, count=18, dur=0.7, color="accent", motif="dust")]),
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), R=(0.1, 0.1, -0.95, 0.95),
                  L=(-0.1, 0.1, -0.95, 0.95), feet=lunge("L", 1.35))),
        # the second haul lands them on the starting line at his feet, stunned
        K(0.18, _HAUL, ease="out", tier="Heavy", hit=True, mark="GrabEnd", sfx=["the_tortoise/haul"],
          fx=[FX("tether", anchor="hands", dist=6, width=1.6, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=4, size=3.0, count=22, dur=0.7, color="accent", motif="dust"),
              FX("ring", anchor="front", dist=4, radius=5, width=1.0, dur=0.5, color="second")]),
        K(0.14, tweak(_HAUL, lt=(14, 0, 0), lt_p=(0, -0.92, 0)), hold=0.08),
        Cut("False Start", window=0.6, on_hit=True,
            strike=strike("circle", knock="up", power=5, radius=6, centre=3),
            notes="On hit (0.6 s): both fists slammed on the line, the fox calls a false start and the stunned "
                  "target pops 5 studs up. Skip it to keep the full 0.8 s stun for Plod On's pop-up."),
        # both fists raised...
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.72, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.25, 0.55, -0.35, 0.85),
                  L=(-0.25, 0.55, -0.35, 0.85), feet=lunge("L", 1.35)), ease="out",
          fx=[FX("charge", anchor="hands", size=2.0, dur=0.3, color="main")]),
        # ...and slammed down on the line at his feet: the line bursts up under the stunned target
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.05, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.15, -0.8, -0.55, 1),
                 L=(-0.15, -0.8, -0.55, 1), feet=lunge("L", 1.35)), ease="in", tier="Heavy", payoff=True, hit=True,
          sfx=["the_tortoise/false_start"],
          fx=_sand(3, 1.4) + [FX("spikes", anchor="front", dist=3, pattern="line", length=20, count=8, height=8,
                                 dur=1.0, color="accent"),
                              FX("burst", anchor="front", dist=3, size=2.4, count=16, dur=0.8, color="second",
                                 motif="star")]),
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.15, -0.8, -0.5, 0.95),
                  L=(-0.15, -0.8, -0.5, 0.95), feet=lunge("L", 1.3)), hold=0.15),
        Tail("He straightens and bows politely to the fox."),
        K(0.4, S(lt=(-30, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(-12, 0, 0), R=(0.25, -0.85, -0.2, 0.9),
                 L=(-0.25, -0.85, -0.2, 0.9), feet=stand(0.55)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.0, count=12, dur=1.4, color="main", motif="leaf")]),
    ], notes="The fox's flag drops at 0.4 s: arms out, two hauls to the starting line (stage 1, 1.1 s); recast on "
             "hit: False Start, fists on the line pop them up; tail: a polite bow."),
    strike=strike("line", knock="pull", power=12, reach=40, width=8),
    # the hold (X_TRACK): the fox paints a 60-stud racetrack for 6 s (enemies on it slowed 20%, harmless); he walks
    # it 40% faster, two marching steps in the clip
    release=X_TRACK,
    release_strike=strike("line", knock="none", power=0, reach=60, width=10, slow=0.2, duration=6, damage=False),
    release_motion=dash("VFX_Go", "VFX_Stride", 8),
    hold_fx=[FX("burst", anchor="front", dist=6, size=1.6, count=6, dur=0.4, loop=True, color="accent", motif="dust"),
             FX("charge", anchor="hands", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: never once stopped
# Stage 1 (lock 1.35 s): into the shell as the jade ring grows with his Steady (the warning), the starfish jump ends
# the 0.6 s windup, the sit-down slam at 0.7 s, then up into a squat. Tail: up, arms folded, unbothered.
# the hold, Keep the pace: he rises unhurried out of the shell and drums his chest, right then left; on the second beat
# the jade settles round him (harmless: for 5 s his Steady can't be reset and he takes 20% less damage), a firm nod,
# and he clasps his hands on his belly and rocks on his heels like a contented old gentleman.
_FISTS = dict(R=(-0.15, 0.05, -0.5, 0.45), L=(0.15, 0.05, -0.5, 0.45))
C_PACE = Clip([
    # up out of the shell, slowly, fists coming to his chest
    K(0.24, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), head=(4, 0, 0), feet=wide(0.95), **_FISTS),
      ease="inout"),
    # the right fist raised...
    K(0.12, S(lt=(-2, 8, 0), lt_p=(0, -0.5, 0), ut=(4, 10, 0), head=(2, 0, 0), R=(0.4, 0.4, -0.3, 0.55),
              L=_FISTS["L"], feet=wide(0.95)), ease="out"),
    # ...and drummed on his chest
    K(0.08, S(lt=(-4, -4, 0), lt_p=(0, -0.55, 0), ut=(-2, -6, 0), head=(4, 0, 0), feet=wide(0.95), **_FISTS),
      ease="in", sfx=["the_tortoise/drumbeat"],
      fx=[FX("ring", anchor="root", radius=3, width=0.8, dur=0.3, color="main")]),
    # the left fist raised...
    K(0.12, S(lt=(-2, -8, 0), lt_p=(0, -0.5, 0), ut=(4, -10, 0), head=(2, 0, 0), L=(-0.4, 0.4, -0.3, 0.55),
              R=_FISTS["R"], feet=wide(0.95)), ease="out"),
    # ...drummed: the jade settles round him and the pace is kept
    K(0.08, S(lt=(-4, 4, 0), lt_p=(0, -0.58, 0), ut=(-2, 6, 0), head=(4, 0, 0), feet=wide(0.95), **_FISTS),
      ease="in", hitstop=0.06, tier="Light", hit=True, mark="VFX_Pace",
      sfx=["the_tortoise/drumbeat", "the_tortoise/steady_tick"],
      fx=[FX("shield", anchor="root", radius=6, dur=1.2, color="main"),
          FX("ring", anchor="feet", radius=10, width=1.4, dur=0.8, color="main"),
          FX("burst", anchor="root", size=2.6, count=20, dur=1.4, color="main", motif="leaf")]),
    # fists on his hips and a firm nod
    K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.45, 0), ut=(4, 0, 0), head=(-16, 0, 0), R=(0.6, -0.6, 0.1, 0.55),
             L=(-0.6, -0.6, 0.1, 0.55), feet=wide(0.9)), ease="inout", hold=0.12),
    K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.4, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.6, -0.6, 0.1, 0.55),
              L=(-0.6, -0.6, 0.1, 0.55), feet=wide(0.9)), ease="out"),
    Tail("Hands clasped on his belly, he rocks back on his heels, content to go at his own unhurried pace."),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(-0.1, -0.45, -0.55, 0.5),
             L=(0.1, -0.45, -0.55, 0.5), feet=stand(0.65)), ease="inout", hold=0.15),
    K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(-0.1, -0.45, -0.55, 0.5),
             L=(0.1, -0.45, -0.55, 0.5), feet=tiptoe(0.65)), ease="inout"),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(-0.1, -0.45, -0.55, 0.5),
             L=(0.1, -0.45, -0.55, 0.5), feet=stand(0.65)), ease="inout", hold=0.3),
], notes="Hold, Keep the pace: up out of the shell, his chest drummed right and left (the jade settles), fists on "
         "hips and a nod; tail: hands clasped on his belly, rocking on his heels.")

C = Move(
    tap=Clip([
        # into his shell: crouched, arms crossed over his head; the jade ring starts to grow
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-20, 0, 0), head=(-20, 0, 0), feet=squat(0.9), **SHELL),
          ease="inout", sfx=["the_tortoise/shell_ring"],
          fx=[FX("ring", anchor="feet", radius=12, width=1.4, dur=0.6, color="main"),
              FX("charge", anchor="root", size=3.0, dur=0.5, color="main")]),
        # deeper, the ring grown to its full size (one ring of laurel per stack)
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -1.2, 0), ut=(-22, 0, 0), head=(-22, 0, 0), feet=squat(0.95), **SHELL),
          label="gather", hold=0.08, tremble=1.6,
          fx=[FX("ring", anchor="feet", radius=22, width=1.8, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=2.4, count=18, dur=0.8, color="main", motif="leaf")]),
        # up like a starfish
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, 1.9, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.9, 0.45, -0.1, 1),
                  L=(-0.9, 0.45, -0.1, 1), legs=STAR_AIR, air=True), ease="out", hold=0.04, label="release",
          fx=[FX("burst", anchor="feet", size=3.0, count=22, dur=0.8, color="accent", motif="dust")]),
        # the whole weight dropped in a sit-down shell slam
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -1.9, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.45, -0.7, 0.35, 0.9),
                 L=(-0.45, -0.7, 0.35, 0.9), legs=LEGS_OUT), ease="in", tier="Heavy", hit=True, mark="Impact",
          sfx=["the_tortoise/shell_slam"],
          fx=[FX("ring", anchor="feet", radius=32, width=3.0, count=3, dur=1.0, color="accent"),
              FX("ring", anchor="feet", radius=20, width=2.0, dur=0.9, color="main", delay=0.1),
              FX("burst", anchor="feet", size=6.0, count=44, dur=1.2, color="main", motif="leaf"),
              FX("burst", anchor="feet", size=5.0, count=30, dur=1.2, color="accent", motif="dust", delay=0.05),
              FX("cracks", anchor="feet", radius=24, dur=2.0, color="accent"),
              FX("shield", anchor="root", radius=6, dur=0.5, color="main"),
              FX("shake", intensity=0.9, dur=0.5)]),
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -1.85, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.45, -0.7, 0.35, 0.9),
                 L=(-0.45, -0.7, 0.35, 0.9), legs=LEGS_OUT), hold=0.14, tremble=1.0),
        # knees drawn in, then up into a squat
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -1.75, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.45, -0.7, 0.3, 0.88),
                  L=(-0.45, -0.7, 0.3, 0.88), legs={"RightUpperLeg": (80, 0, 14), "RightLowerLeg": (-110, 0, 0),
                                                    "LeftUpperLeg": (80, 0, -14), "LeftLowerLeg": (-110, 0, 0)}),
          ease="inout"),
        K(0.24, S(lt=(-14, 0, 0), lt_p=(0, -1.1, 0), ut=(-8, 0, 0), head=(8, 0, 0), feet=squat(0.9), **KNEES),
          ease="inout"),
        Tail("Up again, his arms folded across his chest, unbothered, inside the jade shield."),
        K(0.55, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(-0.4, -0.05, -0.45, 0.42),
                  L=(0.4, -0.15, -0.45, 0.42), feet=stand(0.75)), ease="inout", hold=0.6,
          fx=[FX("shield", anchor="root", radius=6, dur=0.5, color="main"),
              FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="main", motif="leaf")]),
    ], notes="Into his shell as the ring grows (0.6 s), a starfish jump and a sit-down shell slam, up into a squat "
             "(stage 1, 1.35 s); tail: up with his arms folded."),
    strike=strike("circle", knock="down", power=10, radius=12, centre=0, per_steady=2, max_radius=32),
    # the hold (C_PACE) keeps the pace instead (5 s: Steady can't be reset, 20% less damage taken): no slam damage
    release=C_PACE,
    release_strike=strike("circle", knock="none", power=0, radius=12, centre=0, duration=5, damage=False),
    hold_fx=[FX("ring", anchor="feet", radius=14, width=1.2, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: the hare wakes too late
# Stage 1 (lock 1.15 s): the pillow at his cheek as the giant hare curls up asleep (its first snore is the warning
# and the first slow), one rock to each side. Recast: Lullaby, two more sways that deepen the snore. Recast: Wake
# Up!, arms spread wide and the CLAP: the hare jolts awake early and bowls over the drowsy. Left alone it wakes by
# itself at 4 s (game code). Tail: he laughs holding his belly.
_PILLOW = dict(R=(-0.1, 0.35, -0.4, 0.42), L=(-0.05, 0.4, -0.4, 0.4))     # palms together at his left cheek


def _sway(z, dt=0.35, label=None, hold=0.0, sfx=None):
    return K(dt, S(lt=(0, 0, z), lt_p=(0, -0.35, 0), ut=(2, 0, z * 0.6), head=(0, 0, 18), feet=wide(0.9),
                   **_PILLOW), ease="inout", label=label, hold=hold, hit=(-0.1, 0.0), hitstop=0.04, sfx=sfx,
             fx=[FX("burst", anchor="front", dist=30, size=2.4, count=10, dur=1.2, color="second", motif="note"),
                 FX("ring", anchor="front", dist=30, radius=25, width=1.0, dur=0.8, color="main")])


V = Move(
    tap=Clip([
        # palms together at his cheek, head tilted: the giant hare curls up asleep under its shade tree
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), head=(0, 0, 20), feet=wide(0.9), **_PILLOW),
          ease="inout", sfx=["the_tortoise/snore"],
          fx=[FX("hero", shape="beast", species="fox", anchor="front", dist=30, size=18, strike=0.8, dur=4.2,
                 color="second", color2="main"),
              FX("zone", anchor="front", dist=30, radius=25, dur=4.0, color="main"),
              FX("burst", anchor="front", dist=30, size=5.0, count=30, dur=1.8, color="main", motif="leaf")]),
        # a lullaby: he rocks side to side, each sway a snore wave over the zone
        _sway(-12, label="gather", hold=0.1),
        _sway(12),
        Cut("Lullaby", window=0.8,
            strike=strike("circle", knock="none", power=0, radius=25, centre=30, slow=0.45, damage=False),
            notes="Keep rocking (0.8 s): two more snore waves deepen the zone's slow to 45%. Skip it to walk into the "
                  "zone yourself and bank +2 Steady a second."),
        _sway(-12, dt=0.3, hold=0.05, sfx=["the_tortoise/lullaby"]),
        _sway(12, dt=0.3, hold=0.05),
        Cut("Wake Up!", window=0.7, reoffer=2.0,
            strike=strike("circle", knock="down", power=10, radius=25, centre=30),
            notes="Arms wide and a CLAP: the hare jolts awake now, not at 4 s, and bowls over everyone with 2+ "
                  "Drowsy (knockdown 1 s). Skip it and it naps on to 4 s."),
        # arms spread wide, up on his toes
        K(0.24, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.95, 0.3, -0.1, 1),
                  L=(-0.95, 0.3, -0.1, 1), feet=tiptoe(0.7)), ease="out", hold=0.12, tremble=1.0),
        # CLAP: the hare jolts awake in a panic and bowls over the drowsy
        K(0.08, S(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(-0.38, 0.2, -0.9, 0.95),
                  L=(0.38, 0.2, -0.9, 0.95), feet=wide(0.95)), snap=0.15, tier="Heavy", payoff=True, hit=True,
          mark="VFX_Wake", sfx=["the_tortoise/clap", SFX("the_tortoise/hare_wake", delay=0.05)],
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=44, dur=1.0, color="accent", motif="dust"),
              FX("ring", anchor="front", dist=30, radius=25, width=3.0, count=2, dur=0.7, color="main"),
              FX("burst", anchor="hands", size=2.0, count=16, dur=0.5, color="core", motif="star"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.12, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), R=(-0.36, 0.2, -0.9, 0.93),
                  L=(0.36, 0.2, -0.9, 0.93), feet=wide(0.95)), hold=0.15),
        Tail("He laughs, holding his belly, while the hare scrambles off too late."),
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(-0.15, -0.6, -0.35, 0.45),
                  L=(0.15, -0.6, -0.35, 0.45), feet=wide(0.9)), ease="inout"),
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(24, 0, 0), R=(-0.15, -0.6, -0.35, 0.45),
                 L=(0.15, -0.6, -0.35, 0.45), feet=wide(0.9)), ease="inout"),
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.5, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(-0.15, -0.6, -0.35, 0.45),
                 L=(0.15, -0.6, -0.35, 0.45), feet=wide(0.9)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=24, dur=1.6, color="accent", motif="dust")]),
    ], notes="A pillow at his cheek (the hare sleeps), one rock each way (stage 1, 1.15 s); recast: Lullaby, two more "
             "sways; recast: Wake Up!, arms wide and CLAP; tail: a belly laugh."),
    strike=strike("circle", knock="none", power=0, radius=25, centre=30, slow=0.3, damage=False),
    # the hold (6+ Steady): the zone centres on him and follows him; the wake-up hits tier 5 on 3 Drowsy
    release_strike=strike("circle", knock="down", power=10, at="VFX_Wake", radius=25, centre=0, follow=True),
    hold_fx=[FX("ring", anchor="front", dist=30, radius=25, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="front", dist=30, size=1.6, count=6, dur=0.4, loop=True, color="second",
                motif="note")],
)

# =========================================================================================== F: the winning post
# Stage 1 (under super armour): arms spread as the finish ribbon stretches across the field (the warning), a crouch,
# and at 1.2 s he rises into the 30-stud Champion Tortoise; his landing stomp erupts the first jade milestone.
# Recast: Break the Ribbon, three slow plodding steps to it, chest to the ribbon, bursting through with his arms in a
# V, the 60-stud quake. Tail: a champion's bow and waves to the cheering animals.


def _plod(side, n):
    return K(0.36, S(lt=(-6, 0, 10 if side == "R" else -10), lt_p=(0, -0.3, 0), ut=(-4, 0, 0),
                    R=(0.95, 0.3, -0.15, 1), L=(-0.95, 0.3, -0.15, 1),
                    feet=one_leg("L" if side == "R" else "R"), legs=knee_lift(side, 70, -70)), ease="inout",
             sfx=[SFX("the_tortoise/drumbeat", delay=0.27)],
             fx=[FX("ring", anchor="feet", radius=8, width=1.4, dur=0.6, color="main", delay=0.27),
                 FX("burst", anchor="feet", size=2.4, count=14, dur=0.6, color="accent", motif="dust", delay=0.27),
                 FX("shake", intensity=0.3 + 0.15 * n, dur=0.25, delay=0.27)])


_CHAMP = S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.4, -0.8, 0.2, 0.55),
           L=(-0.4, -0.8, 0.2, 0.55), feet=wide(0.95))                   # standing tall, fists on his hips
F = Move(
    tap=Clip([
        # arms spread wide: the giant finish ribbon stretches across the field ahead
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.95, 0.3, -0.15, 1),
                 L=(-0.95, 0.3, -0.15, 1), feet=wide(0.85)), ease="inout", hold=0.15, mark="SuperArmorStart",
          sfx=["the_tortoise/ribbon"],
          fx=[FX("darken", intensity=0.4, dur=6.5),
              FX("slash", anchor="front", dist=10, radius=30, arc=160, tilt=0, spin=1, width=1.0, dur=1.2,
                 color="accent"),
              FX("field", anchor="feet", radius=60, dur=5.0, color="main")]),
        # he pulls in, crouched, fists clenched: the jade glow climbs his shell
        K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(10, 0, 0), R=(0.45, -0.35, -0.35, 0.6),
                 L=(-0.45, -0.35, -0.35, 0.6), feet=squat(0.9)), ease="inout", label="gather", hold=0.15,
          tremble=1.4,
          fx=[FX("charge", anchor="root", size=4.0, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=10, width=1.4, dur=0.6, color="main")]),
        # at 1.2 s he rises up tall, arms flung wide: the Champion Tortoise
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, 0.1, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.75, 0.75, -0.1, 1),
                 L=(-0.75, 0.75, -0.1, 1), feet=tiptoe(0.75)), ease="out", hold=0.1, label="release",
          mark=["ModelSwap", "VFX_Transform"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="accent"),
              FX("hero", shape="giant", species="colossus", anchor="feet", dist=0, size=30, strike=0.3, dur=4.5,
                 color="main", color2="accent"),
              FX("burst", anchor="root", size=6.0, count=55, dur=1.4, color="accent", motif="leaf"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="main")]),
        # down onto both feet: the first jade milestone erupts under the nearest enemy
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(10, 0, 0), feet=wide(1.15, 0.2),
                  **KNEES), ease="in", tier="Heavy", hit=True, mark="VFX_Milestone",
          sfx=["the_tortoise/milestone"],
          fx=[FX("ring", anchor="feet", radius=20, width=3.0, dur=0.8, color="main"),
              FX("spikes", anchor="front", dist=20, pattern="ring", length=20, count=8, height=10, dur=1.0,
                 color="main"),
              FX("burst", anchor="feet", size=5.0, count=36, dur=1.2, color="accent", motif="dust"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.3, _CHAMP, ease="inout", hold=0.15),
        Cut("Break the Ribbon", window=1.5, reoffer=17.0,
            strike=strike("circle", knock="none", power=8, at="VFX_Ultimate", radius=60, centre=0, stun_centre=1.4),
            notes="Plod to the ribbon and burst through it: a 60-stud quake (tier 5 total, 1.4 s stun at its centre). "
                  "Skip it to keep walking as the Champion and raise milestones."),
        # three slow plodding steps toward the ribbon, each shaking the ground harder
        _plod("R", 0), _plod("L", 1), _plod("R", 2),
        # chest to the ribbon, arms swept back like a finisher
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.45, 0), ut=(14, 0, 0), head=(-6, 0, 0), R=(0.5, -0.35, 0.65, 0.95),
                 L=(-0.5, -0.35, 0.65, 0.95), feet=lunge("L", 1.1)), ease="inout", hold=0.22, tremble=1.3,
          sfx=["the_tortoise/ribbon"],
          fx=[FX("slash", anchor="front", dist=2, radius=30, arc=160, tilt=0, spin=1, width=1.2, dur=0.6,
                 color="accent"),
              FX("charge", anchor="root", size=4.0, dur=0.6, color="main")]),
        # through it! a jump with the arms in a V: the ribbon snaps in a gold flash
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, 1.8, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.55, 0.9, -0.05, 1),
                  L=(-0.55, 0.9, -0.05, 1), legs=STAR_AIR, air=True), ease="out", hold=0.15, mark="VFX_Ribbon",
          sfx=["the_tortoise/ribbon_snap"],
          fx=[FX("flash", intensity=0.6, dur=0.25, color="accent"),
              FX("burst", anchor="root", size=6.0, count=55, dur=1.4, color="accent", motif="leaf"),
              FX("burst", anchor="front", dist=2, size=4.0, count=30, dur=1.2, color="accent", motif="star")]),
        # lands in a quake squat: the whole field shakes
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.3, -0.8, -0.45, 1),
                  L=(-0.3, -0.8, -0.45, 1), feet=wide(1.2, 0.2)), ease="in", hitstop=0.32, payoff=True, hit=True,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.4"],
          fx=[FX("ring", anchor="feet", radius=60, width=6.0, count=4, dur=1.2, color="main"),
              FX("cracks", anchor="feet", radius=60, dur=2.4, color="accent"),
              FX("spikes", anchor="feet", pattern="ring", length=30, count=10, height=12, dur=1.2, color="main"),
              FX("debris", anchor="feet", count=26, size=2.6, dur=1.8),
              FX("burst", anchor="feet", size=9.0, count=50, dur=1.4, color="accent", motif="dust"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, -0.8, -0.42, 0.95),
                 L=(-0.3, -0.8, -0.42, 0.95), feet=wide(1.18, 0.2)), hold=0.35, tremble=1.0),
        Tail("A champion's bow, then he waves to the cheering animals."),
        # a champion's bow, right hand on his heart
        K(0.42, S(lt=(-32, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.25, -0.1, -0.5, 0.4),
                 L=(-0.6, -0.6, 0.2, 0.85), feet=stand(0.6)), ease="inout", hold=0.35, sfx=["the_tortoise/cheer"],
          fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
        # waves to the cheering animals: one arm, the other, then both up
        K(0.28, S(lt=(4, -14, 0), lt_p=(0, -0.2, 0), ut=(6, -10, 0), R=(0.55, 0.95, -0.1, 1), rw=(0, 0, 30),
                  L=(-0.4, -0.7, -0.2, 0.7), feet=stand(0.6)), ease="inout",
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="accent", motif="leaf")]),
        K(0.26, S(lt=(4, 14, 0), lt_p=(0, -0.2, 0), ut=(6, 10, 0), L=(-0.55, 0.95, -0.1, 1), lw=(0, 0, -30),
                 R=(0.4, -0.7, -0.2, 0.7), feet=stand(0.6)), ease="inout"),
        K(0.26, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.55, 0.9, -0.05, 1),
                 L=(-0.55, 0.9, -0.05, 1), feet=stand(0.65)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="root", size=5.0, count=36, dur=1.8, color="accent", motif="star")]),
    ], notes="Arms spread at the ribbon, a crouch, he rises into the Champion at 1.2 s and stomps the first milestone "
             "(stage 1, under super armour); recast: Break the Ribbon, three plods, chest to it, bursts through, "
             "the quake; tail: bow and waves."),
    strike=strike("point", knock="up", power=6, reach=60, target="nearest"),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # cross-legged in meditation, hands on his knees
    K(0.7, S(lt=(-4, 0, 0), lt_p=(0, -2.3, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.45, -0.7, -0.4, 0.7),
             L=(-0.45, -0.7, -0.4, 0.7), legs=CROSS_LEGGED), ease="inout", hold=0.8, sfx=["the_tortoise/meditation"],
      fx=[FX("darken", intensity=0.4, dur=7.5),
          FX("zone", anchor="feet", radius=20, dur=3.0, color="main"),
          FX("burst", anchor="root", size=3.0, count=20, dur=1.8, color="main", motif="leaf")]),
    # he rises very slowly, palms lifting
    K(0.9, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.75, 0.25, -0.35, 0.92),
             L=(-0.75, 0.25, -0.35, 0.92), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.7)), ease="inout", hold=0.3,
      fx=[FX("lift", anchor="feet", radius=24, count=30, dur=1.6, color="accent")]),
    # into his shell
    K(0.35, S(lt=(-16, 0, 0), lt_p=(0, -1.05, 0), ut=(-20, 0, 0), head=(-20, 0, 0), feet=squat(0.9), **SHELL),
      ease="inout", hold=0.5, tremble=1.5, sfx=["the_tortoise/shell_ring"],
      fx=[FX("zone", anchor="feet", radius=20, dur=2.0, dome=True, color="main"),
          FX("charge", anchor="root", size=4.0, dur=0.8, color="main")]),
    # bursting out: the gleaming dome and the laurel crown
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 0.3, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.7, 0.75, -0.1, 1),
             L=(-0.7, 0.75, -0.1, 1), feet=tiptoe(0.7)), snap=0.15, mark=["ModelSwap", "VFX_Awaken"],
      sfx=["the_tortoise/unhurried"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="crown", anchor="head", dist=0, size=20, strike=0.3, dur=4.0,
             color="accent", color2="main"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.2, color="main", motif="leaf"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # a slow turn all the way round to show it off
    K(1.2, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), R=(0.9, 0.3, -0.2, 1), L=(-0.9, 0.3, -0.2, 1),
             feet=wide(0.85)), ease="inout", spin=-360, sfx=["the_tortoise/cheer"],
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="leaf")]),
    # one leg up, and a single stomp
    K(0.35, S(lt=(4, 0, -12), lt_p=(0, -0.1, 0), ut=(4, 0, -6), R=(0.85, 0.2, -0.2, 0.95), L=(-0.4, -0.75, -0.35, 0.7),
              feet=one_leg("L"), legs=knee_lift("R", 100, -80)), ease="out", hold=0.3, tremble=1.0),
    K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(10, 0, 0), feet=wide(1.15, 0.2), **KNEES),
      ease="in", hitstop=0.2, mark="Land", sfx=["the_tortoise/drumbeat"],
      fx=[FX("ring", anchor="feet", radius=30, width=3.0, dur=0.8, color="main"),
          FX("cracks", anchor="feet", radius=24, dur=2.0, color="accent"),
          FX("burst", anchor="feet", size=5.0, count=36, dur=1.2, color="accent", motif="dust"),
          FX("shake", intensity=0.8, dur=0.4)]),
    # stands tall, fists on his hips
    K(0.5, _CHAMP, ease="inout", hold=0.6),
], notes="Cross-legged meditation, a slow rise, into the shell, bursts out with the dome and crown, a slow turn, a stomp.")


# =========================================================================================== v5 extras
# Passive The Hare Who Napped: walking past the sleeping hare within 6 studs. Upper body over his walk: hunched,
# a finger to his lips, the other arm out for balance, his head turned to the hare; then Passed.
HUSH = Extra("Hush", Clip([
    K(0.18, S(lt=(-6, 0, 0), ut=(-12, -10, 0), head=(4, 34, 0), R=(0.05, 0.5, -0.42, 0.4), rw=(-20, 0, 0),
              L=(-0.75, -0.35, -0.1, 0.85), lw=(0, 0, -20), feet=stand(0.6)), ease="inout"),
    K(0.4, S(lt=(-8, 0, 0), ut=(-14, -14, 0), head=(6, 44, 0), R=(0.05, 0.5, -0.42, 0.4), rw=(-20, 0, 0),
             L=(-0.8, -0.3, -0.05, 0.88), lw=(0, 0, -24), feet=stand(0.6)), ease="inout", hold=0.4, tremble=0.3),
    # past it: a little fist pump at his chest
    K(0.16, S(lt=(2, 0, 0), ut=(6, 6, 0), head=(-4, -10, 0), R=(0.3, 0.15, -0.35, 0.45),
              L=(-0.4, -0.75, -0.1, 0.7), feet=stand(0.6)), ease="out", hold=0.2, sfx=["the_tortoise/passed"],
      fx=[FX("burst", anchor="root", size=1.8, count=12, dur=1.0, color="accent", motif="leaf")]),
], mask="upper", notes="Passive (upper body over walking): tiptoes past the napping hare, a finger to his lips and his "
                       "head turned to it, then a small fist pump: Passed."), role="passive")

# Signature at 10 Steady: Unhurried. Upper body: he clasps his hands behind his back, chest out, chin up, and keeps
# strolling (held while the state lasts).
UNHURRIED = Extra("Unhurried", Clip([
    K(0.2, S(lt=(2, 0, 0), ut=(4, 0, 0), head=(-2, 0, 0), R=(0.25, -0.9, 0.3, 0.92), L=(-0.25, -0.9, 0.3, 0.92),
             feet=stand(0.62)), ease="inout", sfx=["the_tortoise/unhurried"],
      fx=[FX("ring", anchor="feet", radius=6, width=1.0, dur=0.6, color="accent"),
          FX("burst", anchor="root", size=2.0, count=14, dur=1.0, color="accent", motif="leaf")]),
    K(0.3, S(lt=(4, 0, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(-0.45, -0.75, 0.5, 0.72), L=(0.45, -0.75, 0.5, 0.72),
             feet=stand(0.62)), ease="inout", hold=0.3),
], mask="upper", end_rest=False, notes="Unhurried at 10 Steady (upper body, held): hands clasped behind his back, chest "
                                       "out and chin up, strolling on, immune to knockback and slows."),
    role="overlay")

# F form: the Champion Tortoise's M1, an 18-stud two-footed stomp.
CHAMPION_STOMP = Extra("ChampionStomp", Clip([
    K(0.16, S(lt=(-12, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.5, 0.3, -0.35, 0.7),
              L=(-0.5, 0.3, -0.35, 0.7), feet=squat(0.9)), ease="inout"),
    # a hop with both fists high
    K(0.14, S(lt=(6, 0, 0), lt_p=(0, 1.2, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.3, 0.95, -0.15, 1),
              L=(-0.3, 0.95, -0.15, 1), feet=air(0.5, 0.5), air=True), ease="out"),
    # down on both feet, fists driven to his knees: an 18-stud quake ring
    K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.3, -0.85, -0.4, 1),
             L=(-0.3, -0.85, -0.4, 1), feet=wide(1.15, 0.2)), ease="in", hitstop=0.12, hit=True, mark="Land",
      sfx=["the_tortoise/drumbeat"],
      fx=[FX("ring", anchor="feet", radius=18, width=2.4, dur=0.7, color="main"),
          FX("burst", anchor="feet", size=4.0, count=30, dur=1.0, color="accent", motif="dust"),
          FX("cracks", anchor="feet", radius=14, dur=1.4, color="accent"),
          FX("shake", intensity=0.6, dur=0.3)]),
    K(0.24, S(lt=(-12, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.3, -0.8, -0.4, 0.95),
              L=(-0.3, -0.8, -0.4, 0.95), feet=wide(1.12, 0.2)), hold=0.1),
], notes="F form M1: the Champion Tortoise hops with both fists high and lands on both feet, an 18-stud stomp."),
    role="form", key="F", strike=strike("circle", knock="up", power=4, radius=18))

KIT = Kit("The Tortoise", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[HUSH, UNHURRIED, CHAMPION_STOMP],
          notes="v5: Plod On's three stomps in 1 s, the fox's flag at 0.4 s, the slam after a 0.6 s windup; recasts "
                "False Start (X), Lullaby and Wake Up! (V), Break the Ribbon (F); extras for the passive hare, the "
                "Unhurried stroll and the Champion's stomp.")
