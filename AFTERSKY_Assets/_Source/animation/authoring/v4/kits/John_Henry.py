"""John Henry (Fable, hammer: the steel-driving man; the lore's twin hammers are the right-hand hammer plus his left fist
swung as the second hammer (one_hand=True), and the big drives use both hands on the one handle). v5: staged moves,
race-state variants, recasts, tails, contact hitstop, sound cues.

  M1   Twin hammers: a left overhand fist-hammer with the right hammer cocked, a right overhead slam onto a long step,
       a ducking left uppercut, and the finisher: both arms flung wide and clapped together in front in a 12-stud cone.
  Z    Twenty Pounds in Each Hand: a short discus wind (the hammers clang together), two whirling turns with both arms
       out | variant Ahead: a third overhead blow into the ground | tail: he leans on the handle catching his breath.
  X    Shaker, Hold That Steel: he eyes the steel drill in his left hand, hurls it like a javelin | recast: Drive It
       Home (two rhythmic blows from where he stands drive it, the second bursts it) | tail: an ear cupped to the ring.
  C    The Steam Drill Busted: one tap of the hammer on his palm by the ghostly drill, a huge baseball swing that sends
       it flying 40 studs, the follow-through | variant Behind: the drill won't budge and its steam shoves him 35 studs
       | tail: he shades his eyes to watch it burst.
  V    Through the Big Bend Mountain: the 0.9 s lean-back wind-up on his toes (the whistle), a jumping slam that bores
       a 55-stud tunnel | recast: Drive On (two more driving blows on the far end) | tail: he wipes his brow.
  F    Fifteen Feet to the Drill's Nine: he rubs his hands as the steam drill roars up (1.0 s), six rapid driving
       blows open the 8 s race (super armour) | tail: hammer to the shoulder, eyes on the gauge. The finale is the
       Finale extra, played when the race ends.
  Awaken  The Steel-Driving Legend: kneeling on his hammer, swaying to the work rhythm, rising, a slow windmill wind-up
       and the slam (the change), hammer to the shoulder, two stomps, and his ready stance.
  Extras  Finale (the race ends: leap, both hammers fall in a 60-stud shockwave, the hammer laid down), BareFists (his
       M1 while the hammers rest), PollyAnn (the spectral Polly Ann's steady swing while he's stunned), GoAhead
       (upper-body flourish when he pulls ahead of the drill).
"""
from powers_v4_lib import *  # noqa: F401,F403

# hammer resting on the right shoulder, head behind
ON_SHOULDER = dict(R=(0.45, 0.45, -0.2, 0.5), aim=(0.1, 0.2, 1), one_hand=True)
# both hands raised for a driving blow (short arc, head up in front) and the blow itself
DRIVE_UP = dict(R=(0.25, 0.7, -0.5, 0.8), aim=(0.05, 0.85, -0.45))
DRIVE_DOWN = dict(R=(0.15, -0.45, -0.88, 1), aim=(0.0, -0.8, -0.6))
# the full overhead raise, head laid back behind him
OVERHEAD = dict(R=(0.28, 0.85, 0.15, 0.85), aim=(0.05, 0.3, 0.95))
MID = dict(R=(0.22, 0.5, -0.8, 0.9), aim=(0.0, 0.6, -0.8))
READY = S(lt=(-8, -16, 0), lt_p=(0, -0.6, 0), ut=(-2, -10, 0), R=(0.35, -0.25, -0.6, 0.65), aim=(-0.4, 0.75, -0.45),
          feet=wide(1.05))

# =========================================================================================== M1: twin hammers
M1 = [
    # 1. left overhand fist-hammer, the right hammer cocked at the shoulder
    Clip([
        K(0.12, S(lt=(4, -14, 0), lt_p=(0, -0.5, 0), ut=(6, -16, 0), R=(0.5, 0.45, -0.15, 0.5), aim=(0.15, 0.25, 1),
                  one_hand=True, L=(-0.5, 0.75, 0.3, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-22, 10, 0), lt_p=(0, -0.8, 0), ut=(-10, 12, 0), head=(10, 0, 0), R=(0.5, 0.45, -0.15, 0.5),
                  aim=(0.15, 0.25, 1), one_hand=True, L=(-0.15, -0.4, -0.9, 1), lw=(0, 0, 0), feet=lunge("L", 1.4)),
          snap=0.16, hitstop=0.07, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("ring", anchor="front", dist=4, radius=6, dur=0.35, width=1.0, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.45, color="second", motif="spark"),
              FX("shake", intensity=0.25, dur=0.12)]),
        K(0.16, S(lt=(-18, 8, 0), lt_p=(0, -0.75, 0), ut=(-8, 10, 0), head=(8, 0, 0), R=(0.5, 0.45, -0.15, 0.5),
                  aim=(0.15, 0.25, 1), one_hand=True, L=(-0.15, -0.45, -0.85, 0.98), lw=(0, 0, 0),
                  feet=lunge("L", 1.35)), hold=0.08),
    ], notes="Left overhand fist-hammer down at the target, the right hammer kept cocked at his shoulder."),
    # 2. right overhead slam onto a long right-foot step
    Clip([
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-8, 0, 0), one_hand=True,
                  L=(-0.4, 0.0, -0.8, 0.7), lw=(0, 0, 0), feet=tiptoe(0.6), **OVERHEAD)),
        K(0.04, S(lt=(-4, -4, 0), lt_p=(0, -0.4, 0), ut=(0, -4, 0), one_hand=True, L=(-0.45, -0.1, -0.7, 0.7),
                  lw=(0, 0, 0), feet=lunge("R", 1.0), **MID), ease="linear"),
        K(0.07, S(lt=(-26, -10, 0), lt_p=(0, -0.85, 0), ut=(-10, -8, 0), head=(14, 0, 0), R=(0.2, -0.4, -0.9, 1),
                  aim=(0.0, -0.75, -0.65), one_hand=True, L=(-0.6, -0.3, 0.2, 0.8), lw=(0, 0, 0),
                  feet=lunge("R", 1.5)),
          ease="in", snap=0.15, hitstop=0.08, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=88, spin=-1, width=1.2, dur=0.22, color="main"),
              FX("ring", anchor="front", dist=4, radius=7, dur=0.4, width=1.2, color="main"),
              FX("cracks", anchor="front", dist=4, radius=9, dur=1.2, color="second")]),
        K(0.16, S(lt=(-22, -8, 0), lt_p=(0, -0.8, 0), ut=(-8, -6, 0), head=(12, 0, 0), R=(0.2, -0.45, -0.85, 0.98),
                  aim=(0.0, -0.78, -0.62), one_hand=True, L=(-0.6, -0.35, 0.2, 0.8), lw=(0, 0, 0),
                  feet=lunge("R", 1.45)), hold=0.08),
    ], notes="The right hammer swung up overhead on his toes and slammed down onto a long right-foot step."),
    # 3. ducking under, then a rising left uppercut up onto his toes
    Clip([
        K(0.12, S(lt=(-28, 10, 0), lt_p=(0, -1.0, 0), ut=(-12, 14, 0), head=(16, -10, 0), R=(0.5, 0.45, -0.15, 0.5),
                  aim=(0.15, 0.25, 1), one_hand=True, L=(-0.5, -0.8, 0.3, 0.95), lw=(0, 0, 0), feet=squat(1.1))),
        K(0.08, S(lt=(12, -10, 0), lt_p=(0, 0.2, 0), ut=(10, -14, 0), head=(-12, 8, 0), R=(0.5, 0.45, -0.15, 0.5),
                  aim=(0.15, 0.25, 1), one_hand=True, L=(-0.1, 0.75, -0.6, 0.9), lw=(0, 0, 0), feet=tiptoe(0.6)),
          snap=0.15, hitstop=0.07, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=-80, spin=-1, width=1.2, dur=0.22, color="main"),
              FX("burst", anchor="hand_l", size=1.8, count=16, dur=0.45, color="second", motif="spark"),
              FX("ring", anchor="front", dist=3, radius=6, dur=0.35, width=1.0, air=True, color="main")]),
        K(0.16, S(lt=(8, -8, 0), lt_p=(0, 0.05, 0), ut=(8, -12, 0), head=(-10, 6, 0), R=(0.5, 0.45, -0.15, 0.5),
                  aim=(0.15, 0.25, 1), one_hand=True, L=(-0.12, 0.72, -0.62, 0.88), lw=(0, 0, 0), feet=tiptoe(0.6)),
          hold=0.1),
    ], notes="Ducks low and drives a rising left uppercut up onto his toes, the hammer kept at his shoulder."),
    # 4. finisher: both arms flung wide, then clapped together in front
    Clip([
        K(0.13, S(lt=(10, 0, 0), lt_p=(0, 0.6, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.95, 0.2, 0.1, 1),
                  aim=(0.3, 0.9, 0.1), one_hand=True, L=(-0.95, 0.2, 0.1, 1), lw=(0, 0, 0), feet=air(0.7, 0.4),
                  legs=STAR_AIR, air=True), ease="inout"),
        K(0.08, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, 0.1, -0.95, 0.95),
                  aim=(-0.7, 0.6, -0.3), one_hand=True, L=(-0.15, 0.1, -0.95, 0.95), lw=(0, 0, 0), feet=wide(1.15)),
          ease="in", snap=0.18, hitstop=0.1, hit=True, mark=["ComboWindow@+0.1", "Land"],
          fx=[FX("cone", anchor="front", dist=1, length=12, angle=60, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=3, size=2.6, count=26, dur=0.6, color="second", motif="spark"),
              FX("ring", anchor="front", dist=3, radius=6, dur=0.4, width=1.2, air=True, color="main"),
              FX("flash", intensity=0.25, dur=0.1, color="main"),
              FX("shake", intensity=0.35, dur=0.18)]),
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.15, 0.05, -0.95, 0.95),
                  aim=(-0.7, 0.55, -0.35), one_hand=True, L=(-0.15, 0.05, -0.95, 0.95), lw=(0, 0, 0),
                  feet=wide(1.15)), hold=0.12),
    ], notes="A hop with both arms flung wide, landing as the hammer and fist clap together in a 12-stud cone."),
]


# =========================================================================================== Z: Twenty Pounds in Each Hand
# Stage 1 (ends ~1.0 s): a short discus wind (the two hammers clang together: the warning), two whirling turns with both
# arms out (two 14-stud sweeps that drag 4 studs inward). Variant Ahead (selector "race"): a third overhead blow into the
# ground follows for a 0.4 s stagger (lock ~1.28 s). Tail: he leans on the handle catching his breath.
_ARMS_OUT = dict(R=(0.9, 0.0, -0.35, 1), aim=(0.4, 0.85, -0.2), one_hand=True, L=(-0.9, 0.0, 0.35, 1), lw=(0, 0, 0))
_DISCUS = S(lt=(-14, -22, 0), lt_p=(0, -0.85, 0), ut=(-6, -40, 0), head=(6, 36, 0), R=(0.75, -0.35, 0.45, 0.95),
            aim=(0.55, 0.6, 0.55), one_hand=True, L=(0.2, -0.3, -0.85, 0.85), lw=(0, 0, 0), feet=wide(1.1))


def _z_spins():
    return [
        # the low discus wind, coiled right, hammer trailing; the hammer heads knocked together
        K(0.22, _DISCUS, ease="inout", label="gather", hold=0.08, tremble=1.6, sfx=["john_henry/clang"],
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.4, color="main")]),
        # two whirling turns, both arms out, the hammers ringing
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.65, 0), ut=(-2, 0, 0), head=(0, 0, 0), feet=wide(0.95), **_ARMS_OUT),
          spin=360, ease="inout", hit=(-0.15, 0.04), tier="Medium", label="release",
          fx=[FX("slash", anchor="root", radius=14, arc=360, tilt=2, spin=1, width=2.2, dur=0.35, color="main",
                 particles=True, delay=-0.18),
              FX("ring", anchor="root", radius=14, dur=0.45, width=1.6, color="second")]),
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(0, 0, 0), feet=wide(0.95), **_ARMS_OUT),
          spin=360, ease="inout", hit=(-0.15, 0.04), tier="Medium",
          fx=[FX("slash", anchor="root", radius=14, arc=360, tilt=-2, spin=1, width=2.2, dur=0.35, color="second",
                 particles=True, delay=-0.18),
              FX("ring", anchor="root", radius=14, dur=0.45, width=1.6, color="main")]),
    ]


def _z_breather():
    return [
        Tail("He leans on the handle, catching his breath, steam curling off his shoulders."),
        K(0.35, S(lt=(-22, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.2, -0.3, -0.6, 0.6),
                  aim=(0.0, -0.92, -0.35), feet=stand(0.75)), ease="inout",
          fx=[FX("burst", anchor="head", size=1.2, count=10, dur=0.8, color="accent", motif="smoke")]),
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.2, -0.28, -0.6, 0.58),
                  aim=(0.0, -0.92, -0.35), feet=stand(0.75)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="head", size=1.2, count=10, dur=0.8, color="accent", motif="smoke")]),
    ]


Z_AHEAD = Move(tap=Clip(_z_spins() + [
    # AHEAD: up overhead in both hands, and down into the ground (0.4 s stagger)
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-8, 0, 0), feet=wide(0.9), **OVERHEAD),
      ease="inout", sfx=["john_henry/ahead"]),
    K(0.05, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(0, 0, 0), feet=lunge("L", 1.1), **MID), ease="linear"),
    K(0.07, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(16, 0, 0), feet=lunge("L", 1.45),
              **DRIVE_DOWN), ease="in", snap=0.15, tier="Heavy", hit=True, mark="Impact",
      fx=[FX("ring", anchor="front", dist=4, radius=14, dur=0.6, width=2.4, color="main"),
          FX("cracks", anchor="front", dist=4, radius=12, dur=1.6, color="second"),
          FX("debris", anchor="front", dist=4, count=16, size=1.8, dur=1.0),
          FX("shake", intensity=0.6, dur=0.3)]),
    K(0.06, S(lt=(-28, 0, 0), lt_p=(0, -0.88, 0), ut=(-10, 0, 0), head=(14, 0, 0), feet=lunge("L", 1.45),
              R=(0.15, -0.5, -0.8, 0.9), aim=(0.0, -0.82, -0.57))),
] + _z_breather(), notes="AHEAD: the discus wind, two whirling turns, then a third overhead blow into the ground "
                         "(0.4 s stagger); tail: leaning on the handle."),
    strike=strike("circle", knock="pull", power=4, radius=14))

Z = Move(
    tap=Clip(_z_spins() + [
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.7, -0.3, -0.4, 0.9),
                  aim=(0.4, 0.6, -0.5), one_hand=True, L=(-0.7, -0.3, 0.1, 0.9), lw=(0, 0, 0), feet=wide(1.0)),
          hold=0.04),
    ] + _z_breather(), notes="The discus wind, two whirling turns with both arms out (stage 1, 1.0 s); tail: he leans "
                             "on the handle catching his breath."),
    variants={"Ahead": Z_AHEAD}, selector="race", tap_variant="Behind",
    strike=strike("circle", knock="pull", power=4, radius=14),
    release_strike=strike("cone", knock="back", power=4, reach=10, angle=60, rooted=True),
    hold_fx=[FX("ring", anchor="front", dist=4, radius=10, dur=0.4, width=1.0, loop=True, color="main"),
             FX("burst", anchor="front", dist=4, size=1.0, count=6, dur=0.4, loop=True, color="second",
                motif="spark")],
)

# =========================================================================================== X: Shaker, Hold That Steel
# Stage 1 (ends ~0.95 s): he eyes the steel in his left hand (it rings: the warning), hurls it like a javelin (Release
# 0.75 s, slow and straight); it drives into the ground at the first enemy's feet (root 1 s).
# Recast (0.8 s): Drive It Home - from where he stands he hammers the ground twice; each blow drives the steel a notch
# (the 3rd drive bursts it, the 2nd when Ahead). Without the recast he keeps the refund and drives it with his own hits.
X = Move(
    tap=Clip([
        # he eyes the steel drill in his left hand, hammer on his shoulder
        K(0.2, S(lt=(2, 6, 0), lt_p=(0, -0.4, 0), ut=(4, 10, 0), head=(-6, 12, 10), L=(-0.1, 0.4, -0.8, 0.55),
                 lw=(0, 0, 0), feet=stand(0.7), **ON_SHOULDER), ease="inout", hold=0.1, sfx=["john_henry/steel_ring"],
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="second")]),
        # gather: the javelin cocked back high in his left hand
        K(0.2, S(lt=(10, 26, 0), lt_p=(0, -0.55, 0), ut=(8, 30, 0), head=(-4, -30, 0), L=(-0.7, 0.5, 0.6, 0.95),
                 lw=(0, 0, 0), feet=lunge("R", 1.2), **ON_SHOULDER), ease="inout", label="gather", hold=0.1,
          tremble=1.4),
        # the throw
        K(0.08, S(lt=(-16, -12, 0), lt_p=(0, -0.75, 0), ut=(-8, -22, 0), head=(8, 22, 0), L=(-0.1, 0.35, -0.95, 0.95),
                  lw=(0, 0, 0), feet=lunge("R", 1.5), **ON_SHOULDER),
          snap=0.16, tier="Medium", hit=True, label="release", mark="Release",
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=35, speed=70, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="second", motif="spark")]),
        # he squares up, hammer coming off the shoulder: ready to drive it from here
        K(0.2, S(lt=(-4, -4, 0), lt_p=(0, -0.55, 0), ut=(0, -6, 0), head=(4, 6, 0), R=(0.3, 0.15, -0.55, 0.65),
                 aim=(0.0, 0.85, -0.3), feet=wide(1.0)), ease="inout",
          fx=[FX("zone", anchor="front", dist=35, radius=8, dur=2.2, color="second")]),
        Cut("Drive It Home", window=0.8,
            strike=strike("point", knock="up", power=8, radius=12, centre=35, origin="steel", launch=8),
            notes="From where he stands he hammers the ground twice: each blow drives the steel a notch (the 3rd "
                  "drive bursts it: 0.8 s stun, launch 8; the 2nd when Ahead). Otherwise his own hits drive it."),
        # two rhythmic blows from where he stands
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-8, 0, 0), feet=wide(1.0), **OVERHEAD),
          ease="inout"),
        K(0.05, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), feet=wide(1.05), **MID), ease="linear"),
        K(0.07, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(14, 0, 0), feet=wide(1.1), **DRIVE_DOWN),
          ease="in", snap=0.12, hit=True, sfx=["john_henry/ting"],
          fx=[FX("ring", anchor="front", dist=35, radius=8, dur=0.5, width=1.4, color="main"),
              FX("burst", anchor="front", dist=35, size=2.0, count=18, dur=0.5, color="second", motif="spark"),
              FX("ring", anchor="front", dist=3, radius=6, dur=0.35, width=1.0, color="main")]),
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-8, 0, 0), feet=wide(1.0), **OVERHEAD),
          ease="inout"),
        K(0.05, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), feet=wide(1.05), **MID), ease="linear"),
        K(0.07, S(lt=(-28, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(16, 0, 0), feet=wide(1.1), **DRIVE_DOWN),
          ease="in", snap=0.15, tier="Heavy", payoff=True, hit=True, mark="Impact", sfx=["john_henry/ting"],
          fx=[FX("pillar", anchor="front", dist=35, radius=8, height=70, dur=0.9, color="second"),
              FX("burst", anchor="front", dist=35, size=5.0, count=44, dur=1.2, color="second", motif="spark"),
              FX("ring", anchor="front", dist=35, radius=12, dur=0.6, width=2.4, count=2, color="main"),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(12, 0, 0), feet=wide(1.1),
                  R=(0.15, -0.5, -0.8, 0.9), aim=(0.0, -0.82, -0.57)), hold=0.05),
        Tail("He cups an ear toward the steel to hear it ring."),
        K(0.35, S(lt=(-6, -10, 6), lt_p=(0, -0.45, 0), ut=(0, -10, 6), head=(4, -10, 18), R=(0.4, -0.75, -0.25, 0.9),
                  aim=(0.15, -0.9, -0.4), one_hand=True, L=(-0.45, 0.75, 0.1, 0.42), lw=(0, 0, 0), feet=stand(0.7)),
          ease="inout", hold=0.45,
          fx=[FX("ring", anchor="front", dist=35, radius=6, dur=1.2, width=0.8, count=3, air=True, color="second")]),
    ], notes="Eyes the steel drill, hurls it like a javelin (stage 1, 0.95 s); recast: Drive It Home, two rhythmic "
             "blows from afar, the second bursts it; tail: an ear cupped to hear it ring."),
    strike=strike("line", knock="none", power=5, reach=35, width=4),
    release_strike=strike("line", knock="back", power=8, reach=35, width=4, origin="steel"),
    hold_fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Steam Drill Busted
# Stage 1 (ends ~1.25 s): the ghostly drill looms up and he taps the hammer on his palm (the warning), the huge baseball
# swing at 0.98 s sends it 40 studs like an iron cannonball (it whistles), the follow-through. Variant Behind (selector
# "race"): the drill won't budge - the hammer rings off it and its steam shoves him 35 studs forward (new: anyone in
# his path is bowled aside). Tail: he shades his eyes to watch it burst.
_TAP = dict(one_hand=True, lw=(0, 0, 90), feet=stand(0.75))


def _c_windup(first=0.22, taps=True):
    return [
        # the ghostly steam drill looms up beside him; he taps the hammer head on his palm
        K(first, S(lt=(-4, 10, 0), lt_p=(0, -0.4, 0), ut=(-2, 12, 0), head=(4, -16, 0), R=(0.35, -0.1, -0.6, 0.55),
                   aim=(-0.8, 0.15, -0.3), L=(-0.2, -0.15, -0.65, 0.6), **_TAP), ease="inout",
          sfx=["john_henry/palm_tap"],
          fx=[FX("summon", anchor="front", dist=6, count=1, size=9, dur=2.0, color="main"),
              FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=1.4, color="accent", motif="smoke")]),
    ] + ([
        K(0.12, S(lt=(-4, 10, 0), lt_p=(0, -0.4, 0), ut=(-2, 12, 0), head=(4, -16, 0), R=(0.35, 0.05, -0.6, 0.55),
                  aim=(-0.8, 0.3, -0.3), L=(-0.2, -0.15, -0.65, 0.6), **_TAP), ease="inout"),
        K(0.1, S(lt=(-4, 10, 0), lt_p=(0, -0.4, 0), ut=(-2, 12, 0), head=(4, -16, 0), R=(0.35, -0.1, -0.6, 0.55),
                 aim=(-0.8, 0.15, -0.3), L=(-0.2, -0.15, -0.65, 0.6), **_TAP), ease="in",
          fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.35, color="second", motif="spark")]),
    ] if taps else []) + [
        # gather: the huge wind-up, hammer cocked high behind his right shoulder
        K(0.22, S(lt=(4, -24, 0), lt_p=(0, -0.65, 0), ut=(4, -46, 0), head=(0, 44, 0), R=(0.65, 0.65, 0.3, 0.75),
                  aim=(0.3, 0.6, 0.75), feet=wide(1.15)), ease="inout", label="gather", hold=0.12, tremble=1.6,
          fx=[FX("charge", anchor="tip", size=3.0, dur=0.4, color="main")]),
        K(0.05, S(lt=(-2, -8, 0), lt_p=(0, -0.7, 0), ut=(0, -14, 0), head=(4, 14, 0), R=(0.55, 0.1, -0.6, 0.85),
                  aim=(0.6, 0.35, -0.7), feet=wide(1.15)), ease="linear"),
    ]


C_BEHIND = Move(tap=Clip(_c_windup(0.24, taps=False) + [
    # BEHIND: the hammer rings off the drill, which doesn't budge...
    K(0.08, S(lt=(-6, 6, 0), lt_p=(0, -0.75, 0), ut=(-2, 12, 0), head=(6, -12, 0), R=(0.05, 0.05, -0.95, 0.9),
              aim=(-0.45, 0.2, -0.85), feet=wide(1.15)), snap=0.1, sfx=["john_henry/bust", "john_henry/behind"],
      fx=[FX("burst", anchor="front", dist=4, size=2.4, count=22, dur=0.6, color="second", motif="spark"),
          FX("flash", intensity=0.2, dur=0.1, color="core")]),
    # ...the jolt runs back up his arms...
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.6, 0), ut=(10, 4, 0), head=(-10, 0, 0), R=(0.45, 0.35, -0.3, 0.7),
             aim=(0.1, 0.9, 0.3), feet=wide(1.1)), ease="out"),
    # ...and its steam blasts him 35 studs forward, crouched low like he's riding a rail cart
    K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(0.55, -0.45, 0.4, 0.85),
              aim=(0.2, 0.3, 0.9), one_hand=True, L=(-0.55, -0.4, 0.45, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.3)),
      ease="out", hit=True, mark="VFX_Dash", sfx=["john_henry/steam_shove"],
      fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=4, color="accent"),
          FX("cone", anchor="root", dist=-2, length=14, angle=40, dur=0.5, color="accent"),
          FX("burst", anchor="root", size=3.0, count=30, dur=1.0, color="accent", motif="smoke")]),
    K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.55, -0.4, 0.45, 0.85),
             aim=(0.2, 0.35, 0.9), one_hand=True, L=(-0.55, -0.35, 0.5, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.35)),
      ease="linear", tremble=1.2),
    # skidding to a stop
    K(0.14, S(lt=(-4, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), head=(0, 0, 0), R=(0.4, -0.3, -0.4, 0.8),
              aim=(0.2, 0.8, -0.5), one_hand=True, L=(-0.6, -0.2, -0.3, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.1)),
      ease="out", mark="VFX_Stop", fx=[FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="accent",
                                         motif="dust")]),
    Tail("He shakes the hammer back at the drill, which puffs steam at him."),
    K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 10, 0), head=(-6, 20, 0), R=(0.6, 0.6, -0.1, 0.8),
              aim=(0.3, 0.9, 0.2), one_hand=True, L=(-0.3, -0.6, -0.2, 0.7), lw=(0, 0, 0), feet=stand(0.75)),
      ease="inout"),
    K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 10, 0), head=(-6, 20, 0), R=(0.6, 0.75, -0.2, 0.8),
              aim=(0.3, 0.9, -0.1), one_hand=True, L=(-0.3, -0.6, -0.2, 0.7), lw=(0, 0, 0), feet=stand(0.75)),
      ease="inout"),
    K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 10, 0), head=(-6, 20, 0), R=(0.6, 0.6, -0.1, 0.8),
              aim=(0.3, 0.9, 0.2), one_hand=True, L=(-0.3, -0.6, -0.2, 0.7), lw=(0, 0, 0), feet=stand(0.75)),
      ease="inout", hold=0.25),
], notes="BEHIND: the hammer rings off the drill, which won't budge; its steam shoves him 35 studs forward, crouched "
         "low (new: bowling aside anyone in his path); tail: he shakes the hammer at it."),
    strike=strike("line", knock="back", power=2, reach=35, width=6, damage=False),
    motion=dash("VFX_Dash", "VFX_Stop", 35))

C = Move(
    tap=Clip(_c_windup() + [
        # CRACK: the swing sends the drill flying like an iron cannonball
        K(0.08, S(lt=(-8, 18, 0), lt_p=(0, -0.75, 0), ut=(-4, 34, 0), head=(6, -30, 0), R=(-0.35, 0.0, -0.9, 0.95),
                  aim=(-0.75, 0.15, -0.6), feet=wide(1.15)),
          snap=0.14, tier="Heavy", hit=True, label="release", mark="Release",
          sfx=["john_henry/bust", SFX("john_henry/whistle", delay=0.05)],
          fx=[FX("projectile", anchor="front", dist=3, size=6.0, range=40, speed=80, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="front", dist=3, size=3.4, count=32, dur=0.9, color="accent", motif="smoke"),
              FX("burst", anchor="front", dist=3, size=2.4, count=22, dur=0.7, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # the follow-through wraps the hammer over his left shoulder
        K(0.2, S(lt=(-2, 30, 0), lt_p=(0, -0.6, 0), ut=(2, 44, 0), head=(-2, -40, 0), R=(-0.6, 0.45, -0.3, 0.6),
                 aim=(-0.4, 0.5, 0.75), feet=wide(1.1)), ease="out", hold=0.08),
        Tail("He shades his eyes to watch the drill fly, up on his toes as it bursts into gears."),
        K(0.3, S(lt=(4, 4, 0), lt_p=(0, -0.4, 0), ut=(6, 4, 0), head=(-8, 0, 0), L=(0.05, 0.55, -0.7, 0.42),
                 lw=(0, 0, 0), feet=stand(0.7), **ON_SHOULDER), ease="inout", hold=0.1),
        K(0.2, S(lt=(4, 4, 0), lt_p=(0, -0.35, 0), ut=(8, 4, 0), head=(-10, 0, 0), L=(0.05, 0.55, -0.7, 0.42),
                 lw=(0, 0, 0), feet=tiptoe(0.65), **ON_SHOULDER), ease="inout", hold=0.35, sfx=["john_henry/gears"],
          fx=[FX("ring", anchor="front", dist=40, radius=16, dur=0.7, width=2.6, count=2, color="main"),
              FX("burst", anchor="front", dist=40, size=6.0, count=50, dur=1.4, color="accent", motif="smoke"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.4, color="second", motif="spark",
                 delay=0.05)]),
    ], notes="Taps the hammer on his palm by the ghostly drill, a huge baseball swing sends it flying 40 studs, the "
             "follow-through (stage 1, 1.25 s); tail: he shades his eyes and watches it burst."),
    variants={"Behind": C_BEHIND}, selector="race", tap_variant="Ahead",
    strike=strike("point", knock="back", power=15, radius=16, centre=40),
    release_strike=strike("circle", knock="up", power=10, at="Impact", radius=8, launch=8),
    release_motion=dash("VFX_Dash", "Land", 40),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.0, count=5, dur=0.4, loop=True, color="accent", motif="smoke")],
)

# Hold: he braces his back against the drill and lets its piston fire him 40 studs in any direction, even up a wall
# (release_motion: a dash from VFX_Dash to Land), and comes out of it with a hammer uppercut that launches 8 studs
# (release_strike at Impact).
C.release = Clip([
    K(0, S(lt=(4, -24, 0), lt_p=(0, -0.65, 0), ut=(4, -46, 0), head=(0, 44, 0), R=(0.65, 0.65, 0.3, 0.75),
           aim=(0.3, 0.6, 0.75), feet=wide(1.15))),
    # back to the drill, crouched low, the hammer held low across his body: the piston hisses and cocks
    K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.25, -0.5, -0.5, 0.8),
              aim=(-0.6, -0.2, -0.75), feet=wide(1.1)), ease="inout", label="release", tremble=1.6,
      sfx=["john_henry/drill_chug"],
      fx=[FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="accent", motif="smoke"),
          FX("charge", anchor="root", size=2.0, dur=0.3, color="accent")]),
    # the piston fires: he shoots off like a rail cart, crouched, the hammer trailing low behind
    K(0.08, S(lt=(-30, 0, 0), lt_p=(0, 0.7, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.55, -0.45, 0.4, 0.85),
              aim=(0.2, 0.3, 0.9), one_hand=True, L=(-0.55, -0.4, 0.45, 0.85), lw=(0, 0, 0), feet=air(0.5, 0.8),
              legs=TUCK, air=True), ease="out", mark="VFX_Dash", sfx=["john_henry/steam_shove"],
      fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=5, color="accent"),
          FX("cone", anchor="root", dist=-2, length=16, angle=40, dur=0.5, color="accent"),
          FX("burst", anchor="root", size=3.4, count=34, dur=1.0, color="accent", motif="smoke"),
          FX("shake", intensity=0.4, dur=0.25)]),
    K(0.3, S(lt=(-34, 0, 0), lt_p=(0, 0.8, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.55, -0.45, 0.45, 0.85),
             aim=(0.2, 0.35, 0.9), one_hand=True, L=(-0.55, -0.35, 0.5, 0.85), lw=(0, 0, 0), feet=air(0.5, 0.8),
             legs=TUCK, air=True), ease="linear", tremble=1.0),
    # touching down low, the hammer swung down and back, ready to come up
    K(0.1, S(lt=(-22, -10, 0), lt_p=(0, -0.8, 0), ut=(-8, -24, 0), head=(14, 24, 0), R=(0.55, -0.75, 0.35, 0.95),
             aim=(0.1, -0.6, 0.8), feet=wide(1.15, 0.3)), ease="in", mark="Land",
      fx=[FX("burst", anchor="feet", size=2.6, count=22, dur=0.7, color="accent", motif="dust")]),
    # UPPERCUT: the hammer swung up from the ground under them, up onto his toes
    K(0.08, S(lt=(10, 6, 0), lt_p=(0, -0.2, 0), ut=(12, 14, 0), head=(-14, -6, 0), R=(0.2, 0.9, -0.35, 0.95),
              aim=(0.0, 0.95, -0.25), feet=tiptoe(0.6)), snap=0.12, tier="Heavy", hit=True, mark="Impact",
      sfx=["john_henry/bust"],
      fx=[FX("pillar", anchor="front", dist=3, radius=4, height=30, dur=0.6, color="main"),
          FX("burst", anchor="front", dist=3, size=3.4, count=30, dur=0.9, color="second", motif="spark"),
          FX("ring", anchor="front", dist=3, radius=8, dur=0.5, width=2.0, color="main"),
          FX("flash", intensity=0.3, dur=0.12, color="core"),
          FX("shake", intensity=0.6, dur=0.3)]),
    K(0.25, S(lt=(8, 6, 0), lt_p=(0, -0.25, 0), ut=(10, 14, 0), head=(-12, -6, 0), R=(0.2, 0.92, -0.3, 0.95),
              aim=(0.0, 0.95, -0.2), feet=tiptoe(0.6)), hold=0.12),
    K(0.45, S(lt=(4, 4, 0), lt_p=(0, -0.4, 0), ut=(6, 4, 0), head=(-6, 0, 0), L=(-0.4, -0.6, -0.1, 0.7), lw=(0, 0, 0),
              feet=stand(0.7), **ON_SHOULDER), ease="inout", hold=0.3),
], notes="Hold: back braced against the drill, the piston fires him 40 studs crouched like a rail cart; he lands low "
         "and comes up with a hammer uppercut, then shoulders the hammer.")


# =========================================================================================== V: Through the Big Bend Mountain
# Stage 1 (ends ~1.2 s): the lean-back wind-up on his toes with the drill's whistle (the design's 0.9 s: the slam lands
# at 0.96 s), a jumping slam that bores the 55-stud tunnel (70 Ahead): everyone in it is dragged to the end.
# Recast (0.8 s): Drive On - two more driving blows slam the far end where they were dumped (knocked down 0.8 s), and
# each counts 2 for the race. Without it he keeps the refund and is free while they lie at the far end.
V = Move(
    tap=Clip([
        # the long lean-back wind-up on his toes, both hammers high; the drill whistles
        K(0.45, S(lt=(16, 0, 0), lt_p=(0, -0.15, 0.2), ut=(12, 0, 0), head=(-14, 0, 0), feet=tiptoe(0.65),
                  **OVERHEAD), ease="inout", label="gather", hold=0.2, tremble=1.8, sfx=["john_henry/whistle"],
          fx=[FX("darken", intensity=0.45, dur=3.0),
              FX("charge", anchor="tip", size=4.0, dur=0.7, color="main"),
              FX("ring", anchor="head", radius=6, dur=0.6, width=0.8, count=3, air=True, color="second")]),
        # a jump...
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(10, 0, 0), head=(-10, 0, 0), feet=air(0.6, 0.8), legs=TUCK,
                  air=True, **OVERHEAD), ease="inout"),
        K(0.04, S(lt=(-6, 0, 0), lt_p=(0, 1.1, 0), ut=(-2, 0, 0), feet=air(0.6, 0.6), legs=TUCK, air=True, **MID),
          ease="linear"),
        # ...and the slam that bores the tunnel straight through the mountain
        K(0.06, S(lt=(-34, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.15, -0.55, -0.82, 1),
                  aim=(0.0, -0.85, -0.5), feet=squat(1.15)),
          ease="in", snap=0.15, tier="Heavy", hit=True, label="release", mark="VFX_Impact", sfx=["john_henry/tunnel"],
          fx=[FX("spikes", anchor="front", dist=2, pattern="line", length=55, count=10, height=10, dur=1.2,
                 color="main"),
              FX("ring", anchor="front", dist=8, radius=10, dur=0.6, width=3.0, color="main"),
              FX("cracks", anchor="front", dist=10, radius=14, dur=2.0, color="second"),
              FX("debris", anchor="front", dist=6, count=22, size=2.4, dur=1.4),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.9, dur=0.45)]),
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.15, -0.57, -0.8, 1),
                  aim=(0.0, -0.86, -0.48), feet=squat(1.15)), hold=0.1),
        Cut("Drive On", window=0.8,
            strike=strike("circle", knock="down", power=6, radius=12, centre=55),
            notes="Two more driving blows slam the tunnel's far end, where everyone was dumped (still knocked "
                  "down); each counts 2 for the race."),
        # two more driving blows march it forward
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, -0.6, 0), ut=(6, 0, 0), head=(-6, 0, 0), feet=wide(1.1), **DRIVE_UP),
          ease="inout"),
        K(0.07, S(lt=(-30, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(16, 0, 0), feet=wide(1.15), **DRIVE_DOWN),
          ease="in", snap=0.12, tier="Medium", hit=True, sfx=["john_henry/tunnel"],
          fx=[FX("ring", anchor="front", dist=50, radius=10, dur=0.6, width=2.6, color="main"),
              FX("cracks", anchor="front", dist=50, radius=12, dur=1.8, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, -0.6, 0), ut=(6, 0, 0), head=(-6, 0, 0), feet=wide(1.1), **DRIVE_UP),
          ease="inout"),
        K(0.07, S(lt=(-32, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(18, 0, 0), feet=wide(1.15), **DRIVE_DOWN),
          ease="in", snap=0.15, tier="Heavy", payoff=True, hit=True,
          fx=[FX("ring", anchor="front", dist=55, radius=12, dur=0.6, width=3.0, count=2, color="main"),
              FX("pillar", anchor="front", dist=55, radius=8, height=80, dur=0.9, color="second"),
              FX("burst", anchor="front", dist=55, size=6.0, count=46, dur=1.4, color="accent", motif="rock"),
              FX("shake", intensity=0.75, dur=0.35)]),
        K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(14, 0, 0), feet=wide(1.15),
                  R=(0.15, -0.5, -0.8, 0.9), aim=(0.0, -0.82, -0.57)), hold=0.05),
        Tail("He straightens and wipes his brow with his forearm."),
        K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-10, 0, 6), R=(0.4, -0.7, -0.2, 0.85),
                 aim=(0.1, -0.9, -0.4), one_hand=True, L=(0.3, 0.75, -0.4, 0.45), lw=(0, 0, 0), feet=stand(0.7)),
          ease="inout", hold=0.45,
          fx=[FX("burst", anchor="head", size=1.2, count=10, dur=0.8, color="accent", motif="drop")]),
    ], notes="A lean-back wind-up on his toes, a jumping slam bores a 55-stud tunnel (stage 1, 1.2 s); recast: Drive "
             "On, two more driving blows on the far end; tail: he wipes his brow."),
    strike=strike("line", knock="pull", power=6, reach=55, width=10),
    release_strike=strike("circle", knock="down", power=6, radius=24, knockdown=0.6, ahead_s=4),
    hold_fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=8, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== F: Fifteen Feet to the Drill's Nine
# Committed under super armour (1.0 s summon + six blows, lock ~2.2 s): he rubs his hands as the 30-stud steam drill
# roars up, then six rapid driving blows open the race (each digs a foot on the giant gauge). He is then free for the
# rest of the 8 s race (game code keeps him immune to knockback); when it ends, game code plays the Finale extra.
_BLOWS = []
for _i in range(6):
    _BLOWS.append(K(0.12, S(lt=(2, 0, 0), lt_p=(0, -0.6, 0), ut=(4, 0, 0), head=(-4, 0, 0), feet=wide(1.1),
                            **DRIVE_UP), ease="inout"))
    _BLOWS.append(K(0.07, S(lt=(-26, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(14, 0, 0), feet=wide(1.12),
                            **DRIVE_DOWN), ease="in", hitstop=0.05, hit=True, sfx=["john_henry/gauge"],
                    fx=[FX("ring", anchor="front", dist=3, radius=8 + 2 * _i, dur=0.4, width=1.4, color="main"),
                        FX("burst", anchor="front", dist=3, size=1.8, count=16, dur=0.5, color="second",
                           motif="spark")]))
F = Move(
    tap=Clip([
        # he rubs his hands as the steam drill roars up beside him
        K(0.35, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(2, 20, 0), R=(0.2, -0.1, -0.6, 0.5),
                  aim=(0.05, 0.95, 0.2), one_hand=True, L=(0.15, -0.1, -0.6, 0.5), lw=(0, 0, 0), feet=wide(0.95)),
          ease="inout", mark="SuperArmorStart", sfx=["john_henry/whistle"],
          fx=[FX("darken", intensity=0.5, dur=8.0),
              FX("summon", anchor="front", dist=14, count=1, size=10, dur=3.0, color="main"),
              FX("pillar", anchor="front", dist=14, radius=6, height=90, dur=1.0, color="second"),
              FX("field", anchor="feet", radius=60, dur=8.0, color="main")]),
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(2, 20, 0), R=(0.25, -0.05, -0.6, 0.5),
                 aim=(0.05, 0.95, 0.2), one_hand=True, L=(0.1, -0.15, -0.6, 0.5), lw=(0, 0, 0), feet=wide(0.95)),
          ease="inout"),
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(0, 10, 0), R=(0.15, -0.15, -0.6, 0.5),
                 aim=(0.05, 0.95, 0.2), one_hand=True, L=(0.2, -0.05, -0.6, 0.5), lw=(0, 0, 0), feet=wide(0.95)),
          ease="inout", hold=0.25, sfx=["john_henry/drill_chug"],
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="second", motif="spark")]),
    ] + _BLOWS + [
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(12, 0, 0), feet=wide(1.12),
                  R=(0.15, -0.5, -0.8, 0.9), aim=(0.0, -0.82, -0.57)), hold=0.05, mark="SuperArmorEnd@+0.05"),
        Tail("Hammer up to his shoulder, he eyes the giant gauge, rolls his shoulders and squares up for the race."),
        K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.4, 0), ut=(10, 6, 0), head=(-18, 16, 0), L=(-0.5, -0.6, -0.2, 0.8),
                 lw=(0, 0, 0), feet=stand(0.75), **ON_SHOULDER), ease="inout", hold=0.35),
        K(0.3, S(lt=(4, 0, 6), lt_p=(0, -0.4, 0), ut=(8, 0, 8), head=(-10, 0, 10), L=(-0.55, -0.5, -0.2, 0.8),
                 lw=(0, 0, 0), feet=stand(0.75), **ON_SHOULDER), ease="inout"),
        K(0.3, S(lt=(4, 0, -6), lt_p=(0, -0.4, 0), ut=(8, 0, -8), head=(-10, 0, -10), L=(-0.55, -0.5, -0.2, 0.8),
                 lw=(0, 0, 0), feet=stand(0.75), **ON_SHOULDER), ease="inout"),
        K(0.45, READY, ease="inout", hold=0.3),
    ], notes="He rubs his hands as the steam drill roars up (1.0 s), six rapid driving blows open the 8 s race (super "
             "armour, lock 2.2 s); tail: hammer to the shoulder, eyes on the gauge. The Finale extra plays at 8 s."),
    strike=strike("cone", knock="none", power=3, reach=10, angle=70),
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # kneeling, resting on the hammer, head bowed
    K(0.6, S(lt=(-8, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(-18, 0, 0), R=(0.2, -0.2, -0.6, 0.55),
             aim=(0.0, -0.95, -0.25), feet=kneel("R")), ease="inout", hold=0.5,
      fx=[FX("darken", intensity=0.35, dur=8.0), FX("aura", anchor="root", size=1.4, dur=2.0, color="main")]),
    # swaying to the work rhythm, a ring of steel on each sway
    K(0.45, S(lt=(-6, 0, 8), lt_p=(0, -0.95, 0), ut=(-4, 0, 6), head=(-6, 0, 14), R=(0.2, -0.2, -0.6, 0.55),
              aim=(0.0, -0.95, -0.25), feet=kneel("R")), ease="inout", sfx=["john_henry/ting"],
      fx=[FX("burst", anchor="head", size=1.4, count=10, dur=1.2, color="second", motif="note")]),
    K(0.45, S(lt=(-6, 0, -8), lt_p=(0, -0.95, 0), ut=(-4, 0, -6), head=(-6, 0, -14), R=(0.2, -0.2, -0.6, 0.55),
              aim=(0.0, -0.95, -0.25), feet=kneel("R")), ease="inout", sfx=["john_henry/ting"],
      fx=[FX("burst", anchor="head", size=1.4, count=10, dur=1.2, color="second", motif="note")]),
    # he rises, the hammer swung slowly back and round like a windmill
    K(0.5, S(lt=(-6, -10, 0), lt_p=(0, -0.5, 0), ut=(-2, -16, 0), head=(4, 10, 0), R=(0.55, -0.55, 0.55, 0.95),
             aim=(0.3, 0.55, 0.75), feet=wide(1.05)), ease="inout", hold=0.15, sfx=["john_henry/drill_chug"],
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="main")]),
    K(0.35, S(lt=(14, 0, 0), lt_p=(0, -0.2, 0.1), ut=(12, 0, 0), head=(-14, 0, 0), feet=tiptoe(0.65), **OVERHEAD),
      ease="inout", hold=0.2, tremble=1.6, mark="VFX_Windup", sfx=["john_henry/whistle"],
      fx=[FX("charge", anchor="tip", size=4.0, dur=0.6, color="second")]),
    K(0.05, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(0, 0, 0), feet=wide(1.05), **MID), ease="linear"),
    # the slam: the change
    K(0.09, S(lt=(-32, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.15, -0.55, -0.82, 1),
              aim=(0.0, -0.85, -0.5), feet=squat(1.15)), ease="in", snap=0.15, hitstop=0.25,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("hero", shape="giant", species="avatar", anchor="root", dist=0, size=40, strike=0.1, dur=4.5,
             color="main", color2="second"),
          FX("pillar", anchor="front", dist=3, radius=8, height=140, dur=1.0, color="second"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="accent"),
          FX("burst", anchor="root", size=6.0, count=55, dur=1.4, color="second", motif="spark"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.15, -0.57, -0.8, 1),
              aim=(0.0, -0.86, -0.48), feet=squat(1.15)), hold=0.3,
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="second")]),
    # hammer up to his shoulder
    K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.4, 0), ut=(10, 0, 0), head=(-8, 0, 0), L=(-0.5, -0.6, -0.2, 0.8),
             lw=(0, 0, 0), feet=stand(0.75), **ON_SHOULDER), ease="inout", hold=0.15),
    # two stomps, blue steel sparks from each footstep
    K(0.2, S(lt=(4, 0, -6), lt_p=(0, -0.3, 0), ut=(8, 0, 4), head=(-6, 0, 0), L=(-0.6, -0.4, -0.3, 0.8),
             lw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R", 95, -95), **ON_SHOULDER), ease="inout"),
    K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(0, 0, 0), head=(4, 0, 0), L=(-0.6, -0.4, -0.3, 0.8), lw=(0, 0, 0),
             feet=wide(1.0), **ON_SHOULDER), ease="in", sfx=["john_henry/clang"],
      fx=[FX("ring", anchor="feet", radius=10, dur=0.45, width=1.4, color="main"),
          FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="accent", motif="spark"),
          FX("shake", intensity=0.3, dur=0.15)]),
    K(0.2, S(lt=(4, 0, 6), lt_p=(0, -0.3, 0), ut=(8, 0, -4), head=(-6, 0, 0), L=(-0.6, -0.4, -0.3, 0.8),
             lw=(0, 0, 0), feet=one_leg("R", 1.0), legs=knee_lift("L", 95, -95), **ON_SHOULDER), ease="inout"),
    K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(0, 0, 0), head=(4, 0, 0), L=(-0.6, -0.4, -0.3, 0.8), lw=(0, 0, 0),
             feet=wide(1.0), **ON_SHOULDER), ease="in",
      fx=[FX("ring", anchor="feet", radius=12, dur=0.45, width=1.6, color="main"),
          FX("burst", anchor="feet", size=2.2, count=18, dur=0.6, color="accent", motif="spark"),
          FX("shake", intensity=0.35, dur=0.15)]),
    # ready
    K(0.4, READY, ease="inout", hold=0.6,
      fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="second", motif="spark")]),
], notes="Kneeling on his hammer, swaying to the work rhythm, rising into a slow windmill wind-up and the slam (swap), "
         "hammer to the shoulder, two stomps, ready.")


# =========================================================================================== v5 extras
# F, when the 8 s race ends (game code): the whistle shrieks, a crouch, the high leap and both hammers fall in a 60-stud
# shockwave (full power at 15 feet; 1.5 s stun within 15 studs), then he lays the hammer down (PropDetach) and raises a
# fist beside the monument. Committed under super armour.
FINALE = Extra("Finale", Clip([
    K(0.22, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.6, -0.5, 0.35, 0.9),
              aim=(0.4, 0.5, 0.75), feet=squat(1.05)), ease="inout", hold=0.1, tremble=1.6,
      mark="SuperArmorStart", sfx=["john_henry/whistle"],
      fx=[FX("charge", anchor="root", size=5.0, dur=0.5, color="main"),
          FX("lift", anchor="feet", radius=50, count=34, dur=0.9, color="second")]),
    K(0.26, S(lt=(12, 0, 0), lt_p=(0, 3.2, 0), ut=(12, 0, 0), head=(-12, 0, 0), feet=air(0.6, 0.8), legs=TUCK,
              air=True, **OVERHEAD), ease="inout", hold=0.08, mark="VFX_Jump",
      fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main")]),
    K(0.06, S(lt=(-6, 0, 0), lt_p=(0, 2.0, 0), ut=(-2, 0, 0), feet=air(0.6, 0.6), legs=TUCK, air=True, **MID),
      ease="linear"),
    # the crash: a 60-stud shockwave, full power at fifteen feet
    K(0.09, S(lt=(-36, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.15, -0.55, -0.82, 1),
              aim=(0.0, -0.85, -0.5), feet=squat(1.2)),
      ease="in", snap=0.15, tier="Ultimate", hit=True, mark=["Impact", "VFX_Ultimate", "Land"],
      fx=[FX("hero", shape="blade", species="hammer", anchor="front", dist=4, size=50, strike=0.1, dur=3.2,
             color="main", color2="second"),
          FX("ring", anchor="feet", radius=60, dur=1.2, width=6.0, count=3, color="main"),
          FX("cracks", anchor="feet", radius=50, dur=2.4, color="second"),
          FX("pillar", anchor="front", dist=4, radius=12, height=150, dur=1.0, color="main"),
          FX("debris", anchor="feet", count=26, size=2.7, dur=1.8),
          FX("flash", intensity=0.85, dur=0.3, color="core"),
          FX("shake", intensity=1.2, dur=0.9)]),
    K(0.12, S(lt=(-32, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.15, -0.57, -0.8, 1),
              aim=(0.0, -0.86, -0.48), feet=squat(1.2)), hold=0.2, tremble=1.4),
    # he kneels and lays the hammer down: it stays crossed in the earth as the monument
    K(0.38, S(lt=(-16, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(-6, 0, 0), R=(0.3, -0.75, -0.5, 0.95),
              aim=(-0.85, -0.3, -0.4), one_hand=True, L=(-0.3, -0.6, -0.4, 0.75), lw=(0, 0, 0), feet=kneel("R")),
      ease="inout", hold=0.2, mark=["PropDetach", "SuperArmorEnd"], sfx=["john_henry/lay_down"],
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="spark")]),
    # and raises a fist, a winner
    K(0.36, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.4, -0.75, -0.2, 0.9),
              aim=(0.1, -0.9, -0.4), one_hand=True, L=(-0.25, 0.88, -0.1, 0.85), lw=(0, 0, 0), feet=stand(0.7)),
      ease="inout", hold=0.22,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("rays", anchor="root", radius=30, count=8, height=160, dur=2.0, color="second"),
          FX("burst", anchor="hand_l", size=2.4, count=20, dur=1.4, color="second", motif="star")]),
], notes="The race ends: the whistle, a crouch, the high leap, both hammers crash down in a 60-stud shockwave, he lays "
         "the hammer down crossed in the earth and raises a fist."),
    role="outcome", key="F", strike=strike("circle", knock="back", power=20, radius=60, stun_radius=15),
    motion=leap("VFX_Jump", "Land", 6, 6))

# After the Finale: 8 s of bare-fisted M1s beside the monument (the hammer is in the ground). A boxer's one-two.
_GUARD_UP = dict(one_hand=True, lw=(0, 0, 0))
BARE_FISTS = Extra("BareFists", Clip([
    K(0.1, S(lt=(-6, 20, 0), lt_p=(0, -0.55, 0), ut=(-4, 14, 0), head=(4, -16, 0), R=(0.15, 0.35, -0.6, 0.5),
             L=(-0.1, 0.4, -0.65, 0.55), feet=lunge("L", 1.1), **_GUARD_UP), ease="inout"),
    # the left jab
    K(0.07, S(lt=(-12, 26, 0), lt_p=(0, -0.6, 0), ut=(-6, 22, 0), head=(6, -20, 0), R=(0.2, 0.3, -0.55, 0.5),
              L=(-0.05, 0.3, -1, 0.95), feet=lunge("L", 1.3), **_GUARD_UP), snap=0.18, hit=True,
      mark="ComboWindow@+0.25",
      fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.3, color="second", motif="spark")]),
    K(0.08, S(lt=(-6, 14, 0), lt_p=(0, -0.55, 0), ut=(-4, 8, 0), head=(4, -10, 0), R=(0.15, 0.35, -0.6, 0.5),
              L=(-0.1, 0.4, -0.65, 0.55), feet=lunge("L", 1.2), **_GUARD_UP), ease="inout"),
    # the right cross, the hips turning through
    K(0.08, S(lt=(-16, -22, 0), lt_p=(0, -0.65, 0), ut=(-8, -26, 0), head=(8, 24, 0), R=(-0.05, 0.25, -1, 0.88),
              L=(-0.2, 0.4, -0.5, 0.5), feet=lunge("L", 1.45), **_GUARD_UP), snap=0.15, hit=True, tier="Medium",
      sfx=["john_henry/clang"],
      fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.45, color="second", motif="spark"),
          FX("cone", anchor="front", dist=1, length=8, angle=30, dur=0.3, color="main")]),
    K(0.12, S(lt=(-12, -16, 0), lt_p=(0, -0.6, 0), ut=(-6, -18, 0), head=(6, 16, 0), R=(0.05, 0.3, -0.85, 0.75),
              L=(-0.15, 0.4, -0.6, 0.55), feet=lunge("L", 1.3), **_GUARD_UP), ease="inout"),
    K(0.16, S(lt=(-8, -10, 0), lt_p=(0, -0.55, 0), ut=(-4, -12, 0), head=(4, 10, 0), R=(0.15, 0.35, -0.65, 0.6),
              L=(-0.1, 0.4, -0.65, 0.55), feet=lunge("L", 1.2), **_GUARD_UP), ease="inout", hold=0.1),
], notes="Bare-fisted M1 while the hammers rest in the monument: a left jab and a right cross."),
    role="form", key="F", strike=strike("cone", knock="back", power=3, reach=8, angle=40))

# Polly Ann Drove Steel: while he's stunned, rooted or knocked down, a spectral Polly Ann beside him keeps swinging -
# a steady drive every 0.5 s (each one +1 to his race count). Played on the spectral figure, looped.
_POLLY_UP = S(lt=(8, -20, 0), lt_p=(0, -0.35, 0), ut=(8, -24, 0), head=(-8, 18, 0), R=(0.6, 0.75, 0.2, 0.85),
              aim=(0.35, 0.5, 0.8), feet=wide(0.95))
POLLY_ANN = Extra("PollyAnn", Clip([
    K(0, _POLLY_UP),
    K(0.26, S(lt=(-24, 4, 0), lt_p=(0, -0.7, 0), ut=(-10, 6, 0), head=(12, -6, 0), R=(-0.05, -0.5, -0.85, 0.95),
              aim=(-0.2, -0.85, -0.45), feet=wide(1.0)), ease="in", sfx=["john_henry/polly_ann"],
      fx=[FX("ring", anchor="front", dist=3, radius=5, dur=0.35, width=0.8, color="rim"),
          FX("burst", anchor="front", dist=3, size=1.0, count=8, dur=0.4, color="rim", motif="spark")]),
    K(0.24, _POLLY_UP, ease="inout"),
], loop=True, notes="Passive: the spectral Polly Ann beside him, swinging from the right shoulder down onto the steel "
                    "every 0.5 s (looped while he's stunned)."), role="passive")

# Pulling AHEAD of the drill (upper body, over running): he flips the hammer up, catches it and sets it on his shoulder.
GO_AHEAD = Extra("GoAhead", Clip([
    K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(2, 0, 0), R=(0.3, -0.5, -0.6, 0.8),
              aim=(0.2, 0.1, -0.95), one_hand=True, L=(-0.4, -0.7, -0.1, 0.75), lw=(0, 0, 0), feet=stand(0.7)),
      ease="inout"),
    K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.35, 0.6, -0.55, 0.8),
             aim=(0.1, 0.95, 0.2), one_hand=True, L=(-0.4, -0.7, -0.1, 0.75), lw=(0, 0, 0), feet=stand(0.7)),
      ease="out", sfx=["john_henry/ahead"],
      fx=[FX("burst", anchor="tip", size=1.6, count=16, dur=0.6, color="second", motif="spark"),
          FX("ring", anchor="feet", radius=6, dur=0.5, width=0.8, color="main")]),
    K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(-4, 0, 0), L=(-0.3, 0.1, -0.7, 0.55),
              lw=(0, 0, 0), feet=stand(0.7), **ON_SHOULDER), ease="in"),
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-10, 0, 0), L=(-0.45, -0.7, -0.1, 0.75),
             lw=(0, 0, 0), feet=stand(0.7), **ON_SHOULDER), ease="inout", hold=0.2),
], mask="upper", notes="AHEAD of the drill (upper body): the hammer flipped up, caught and set on his shoulder."),
    role="overlay")

KIT = Kit("John Henry", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[FINALE, BARE_FISTS, POLLY_ANN, GO_AHEAD],
          notes="v5: race-state variants (Z Ahead, C Behind), Drive It Home and Drive On recasts, the F race with its "
                "Finale, bare fists, Polly Ann and the AHEAD flourish.")
