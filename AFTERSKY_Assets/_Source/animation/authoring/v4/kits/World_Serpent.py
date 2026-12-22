"""The World Serpent (God Tier, Form, bare hands): the coil that rings the world.

His body never stops moving in an S: hips one way, chest the other, head level like a snake's. His hands are fangs
(arms forward, wrists bent down), his arms a hood beside his head, his right leg the lash of a tail.
v5: the circle is always on show (The Endless Circle): when he crosses his own trail and closes a loop he flares the
hood and snaps his arms into a ring (LoopClosed); when a poisoned enemy takes the ninth step his fist snaps shut on
the pop (NinthStep); the natural second phases became recasts.
  M1   coil string: a tail lash (pitched over, the right leg whipped out high to the side), a hopping shoulder slam
       with the arms coiled in, a low spinning leg-sweep circle, and a cobra strike: reared on the toes with both
       arms straight up as the head, a long flat lunge with both fangs driven in, and a recoil back up, reared.
  Z    The Ninth Step: the cobra's hood sways left and right, the head darts and spits the glob, and he raises one
       finger as the count begins (stage 1). Recast Count Them Out (on hit): the finger wags like a metronome as the
       fang-marks wink out and his fist snaps shut on the pop.
  X    Cast into the Deep: coiled low with his arms swept back like fins, he throws himself into a flat dive, the
       body undulating in the air, and lands on hands and feet (stage 1). Recast Rise Under Them (on hit): he springs
       up into a rising two-fanged bite under the bitten. Hold: he swims under the ground (X_Charge) and bursts up.
  C    The Giant-King's Grey Cat: he sits like a cat on his heels, washes a paw twice, lifts it a little when struck
       (and stuns whoever tried) and settles heavy as a mountain (stage 1). Recast Uncoil: he stretches with his hips
       high, then uncoils in an airborne spinning sweep and lands on one hand, the circle of trail closed.
  V    Hooked on the Ox-Head: the hook catches his jaw and he is yanked forward; he heaves back on the line, snaps it
       with his arms flung apart, rears up tall as the colossal head, leaps and crashes down with both arms, then
       wipes his mouth with the back of his hand. Hold: reared with the broken hook, spewing venom (V_Charge).
  F    Girdle of the World: crouched low he draws a circle round himself with one finger, rises making a great ring
       of his arms overhead, hugs himself tight and bursts into the serpent; a head strike, a tail sweep, two
       squeezes of the coil, a final crush, and the coiled hood held as venom rains. In the form game code plays
       F_Strike (head or tail at a marked spot) and F_Tighten (the ring tightening every 3 s).
  Awaken  Risen at the World's End: curled on the sea floor, he rises with a wave running up his spine, unfolds his
       arms into a hood, flares it wide as he changes, cups his hands at his mouth and blows venom across the whole
       sky from right to left, and holds the coiled hood.
  Extras  LoopClosed (overlay: a loop of trail closes), NinthStep (passive: a poisoned enemy bursts), F_Strike,
       F_Tighten.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


def sway(spec, amt):
    """The serpent's S-curve: hips roll one way, the chest the other, the head levels out."""
    lt = spec.get("lt", (0, 0, 0))
    ut = spec.get("ut", (0, 0, 0))
    hd = spec.get("head", (0, 0, 0))
    return dict(spec, lt=(lt[0], lt[1], lt[2] + amt), ut=(ut[0], ut[1], ut[2] - 1.7 * amt),
                head=(hd[0], hd[1], hd[2] + 0.9 * amt))


# the coiled guard: low, one fang forward with the wrist bent down, the other arm curled round the waist
COIL = S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.2, 0.15, -0.9, 0.75), rw=(60, 0, 0),
         L=(0.25, -0.3, -0.45, 0.45), feet=lunge("L", 0.9))
TAIL_R = {"RightUpperLeg": (-20, 0, 70), "RightLowerLeg": (-8, 0, 0), "RightFoot": (-30, 0, 0)}
SWEEP_R = {"RightUpperLeg": (4, 0, 80), "RightLowerLeg": (-6, 0, 0), "RightFoot": (0, 0, 0)}
HOOD = dict(R=(0.45, 0.75, -0.05, 0.55), rw=(-40, 0, 0), L=(-0.45, 0.75, -0.05, 0.55), lw=(-40, 0, 0))
FANGS_UP = dict(R=(0.12, 1, 0.1, 0.95), rw=(60, 0, 0), L=(-0.12, 1, 0.1, 0.95), lw=(60, 0, 0))
SELF_HUG = dict(R=(-0.3, 0.05, -0.6, 0.42), L=(0.3, 0.0, -0.6, 0.42))

# =========================================================================================== M1: coil string
M1 = [
    # 1. tail lash: pitched far over on the left leg, the right leg whips out high to the side like a tail
    Clip([
        K(0.13, S(lt=(-10, 45, 0), lt_p=(0, -0.6, 0), ut=(-4, 25, 0), R=(0.5, -0.4, 0.4, 0.8),
                  L=(-0.2, -0.3, -0.8, 0.75), lw=(50, 0, 0), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-40, -35, 0), lt_p=(0, -0.35, 0), ut=(-10, -15, 0), head=(25, 0, 0),
                  R=turned(-50, (0.25, -0.35, -0.85, 0.85)), L=turned(-50, (-0.4, -0.2, -0.85, 0.85)), lw=(50, 0, 0),
                  feet=one_leg("L", 0.6), legs=TAIL_R),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=11, arc=160, tilt=18, spin=-1, width=1.2, dur=0.22, color="accent",
                 particles=True),
              FX("burst", anchor="root", size=1.0, count=10, dur=0.4, color="main", motif="drop")]),
        K(0.16, S(lt=(-34, -30, 0), lt_p=(0, -0.38, 0), ut=(-8, -12, 0), head=(22, 0, 0),
                  R=turned(-42, (0.25, -0.4, -0.8, 0.8)), L=turned(-42, (-0.4, -0.25, -0.8, 0.8)), lw=(40, 0, 0),
                  feet=one_leg("L", 0.6), legs=TAIL_R), hold=0.08),
        K(0.12, S(lt=(-18, -25, 0), lt_p=(0, -0.5, 0), ut=(-6, -10, 0), head=(12, 0, 0),
                  R=turned(-35, (0.3, -0.45, -0.7, 0.8)), L=turned(-35, (-0.4, -0.3, -0.7, 0.8)),
                  feet=lunge("L", 1.0)), ease="inout"),
    ], notes="Pitched over on one leg, the right leg whips out high to the side like a tail."),
    # 2. a little hop, arms coiled in, and a side-on shoulder slam on landing
    Clip([
        K(0.12, S(lt=(6, 30, 6), lt_p=(0, 0.7, 0), ut=(4, 20, 0), **SELF_HUG, feet=air(0.5, 0.6), air=True)),
        K(0.09, S(lt=(-14, -70, 22), lt_p=(0, -0.7, 0), ut=(-6, -20, 10), head=(10, 0, 0),
                  R=turned(-90, (-0.3, 0.05, -0.6, 0.45)), L=turned(-90, (0.35, -0.1, -0.55, 0.5)), feet=wide(1.15)),
          ease="in", snap=0.15, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("ring", anchor="feet", radius=8, dur=0.4, width=1.4, color="accent"),
              FX("burst", anchor="front", dist=3, size=1.6, count=16, dur=0.45, color="main", motif="drop"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.16, S(lt=(-10, -62, 18), lt_p=(0, -0.65, 0), ut=(-4, -16, 8), head=(8, 0, 0),
                  R=turned(-78, (-0.3, 0.0, -0.6, 0.45)), L=turned(-78, (0.35, -0.15, -0.5, 0.5)), feet=wide(1.15)),
          hold=0.1),
    ], notes="A small hop with the arms coiled in, then a side-on shoulder slam."),
    # 3. down on the left leg, the right leg swept out flat: a full low circle that draws an arc of trail
    Clip([
        K(0.12, S(lt=(-20, 30, 0), lt_p=(0, -0.65, 0), ut=(-8, 20, 0), R=(0.5, -0.6, 0.3, 0.8),
                  L=(-0.35, -0.9, -0.3, 0.9), feet=wide(1.15))),
        K(0.3, S(lt=(-25, 0, 0), lt_p=(0, -0.68, 0), ut=(-10, 0, 0), head=(15, 0, 0), R=(0.8, -0.3, 0.3, 0.9),
                 L=(-0.3, -0.9, -0.35, 0.95), feet={"L": (-0.5, -0.1, 0), "R": (1.6, 0, 0)}, legs=SWEEP_R),
          spin=360, hit=(-0.2, 0.05), mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="feet", radius=10, arc=330, tilt=-2, spin=1, width=1.4, dur=0.3, color="accent",
                 particles=True, delay=-0.25),
              FX("ring", anchor="feet", radius=9, dur=0.8, width=0.9, color="main", delay=-0.05)]),
        K(0.15, S(lt=(-20, 10, 0), lt_p=(0, -0.95, 0), ut=(-8, 6, 0), head=(12, 0, 0), R=(0.6, -0.5, 0.2, 0.85),
                  L=(-0.3, -0.85, -0.35, 0.9), feet=squat(1.1)), hold=0.08),
    ], notes="A low spinning leg sweep, the right leg flat out, drawing a short arc of trail."),
    # 4. cobra strike: reared on the toes with both arms straight up as the head, then a long flat two-fanged lunge
    Clip([
        K(0.16, S(lt=(14, 0, 0), lt_p=(0, -0.05, 0), ut=(14, 0, 0), head=(-6, 0, 0), **FANGS_UP, feet=tiptoe(0.5)),
          hold=0.06, tremble=1.2, fx=[FX("charge", anchor="hands", size=1.4, dur=0.3, color="main")]),
        K(0.09, S(lt=(-55, 0, 0), lt_p=(0, -1.05, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.06, -0.15, -1, 0.97),
                  rw=(60, 0, 0), L=(-0.06, -0.15, -1, 0.97), lw=(60, 0, 0), feet=lunge("L", 1.85)),
          snap=0.12, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=6, size=2.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=6, radius=5, dur=0.6, width=1.0, count=3, color="accent"),
              FX("trail", anchor="root", dur=0.25, width=2.2, afterimages=3, color="accent"),
              FX("shake", intensity=0.35, dur=0.22)]),
        # and the snake recoils: snapped back upright into the hood, swaying, as the victim staggers
        K(0.16, sway(S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.15, 0.85, -0.4, 0.92),
                       rw=(60, 0, 0), L=(-0.15, 0.85, -0.4, 0.92), lw=(60, 0, 0), feet=lunge("L", 1.1)), 8),
          ease="out", hold=0.2),
    ], notes="Reared up with both arms as the head, a long flat lunge driving both fangs in (Nine Steps begins), "
             "then recoiled back up, the arms reared as the head; 0.35 s stagger."),
]

# =========================================================================================== Z: The Ninth Step
# Stage 1 (lock ~1.1 s): the hood rears and sways once each way with a rising hiss (the warning), the head darts and
# spits the glob at ~0.68 s (60 studs: Nine Steps starts, or knocks 3 marks off a target already counting) and he
# raises one finger beside his head as the count begins. Recast (0.8 s, on hit): Count Them Out - the finger wags
# like a metronome, each wag ticking a mark off everyone counting within 60 studs, and his fist snaps shut on the pop:
# anyone the wags bring to nine bursts now (Medium, Payoff).
Z_HOOD = S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(0, 0, 0), **HOOD, feet=stand(0.5))
Z_SPIT = S(lt=(-22, 0, 0), lt_p=(0, -0.45, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.2, 0.2, -0.9, 0.85),
           rw=(60, 0, 0), L=(-0.2, 0.2, -0.9, 0.85), lw=(60, 0, 0), feet=lunge("L", 1.1))
FINGER = S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(0, 0, 6), R=(0.35, 0.85, -0.25, 0.6),
           L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.55))


def wag(x, side):
    return S(lt=(2, 0, 4 * side), lt_p=(0, -0.2, 0), ut=(4, 0, -4 * side), head=(0, 0, -8 * side),
             R=(x, 0.88, -0.25, 0.6), L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.55))


def tick_fx():
    return [FX("burst", anchor="front", dist=60, size=0.9, count=6, dur=0.4, color="main", motif="drop")]


Z = Move(
    tap=Clip([
        # the hood rears and sways, the head staying level: the hiss rises
        K(0.22, sway(Z_HOOD, 9), ease="inout", sfx=["world_serpent/hiss"],
          fx=[FX("charge", anchor="head", size=1.6, dur=0.6, color="main")]),
        K(0.2, sway(Z_HOOD, -8), ease="inout", label="gather", hold=0.1, tremble=1.0,
          fx=[FX("charge", anchor="head", size=2.4, dur=0.4, color="main")]),
        # the head darts and spits; both hands snap forward out of the hood
        K(0.08, Z_SPIT, snap=0.22, tier="Medium", hit=(0.18, 0.4), mark="Release", label="release",
          sfx=["world_serpent/spit"],
          fx=[FX("projectile", anchor="head", size=3.4, range=60, speed=140, trail=True, impact=True, color="main"),
              FX("burst", anchor="head", size=1.4, count=14, dur=0.4, color="main", motif="drop"),
              FX("ring", anchor="front", dist=60, radius=4, dur=1.6, width=0.8, count=1, color="main", delay=0.45)]),
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.42, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.2, 0.1, -0.85, 0.8),
                  rw=(50, 0, 0), L=(-0.2, 0.1, -0.85, 0.8), lw=(50, 0, 0), feet=lunge("L", 1.1)), hold=0.08),
        # he raises one finger beside his head: the count begins
        K(0.2, FINGER, ease="inout", hold=0.04),
        Cut("Count Them Out", window=0.8, on_hit=True,
            strike=strike("point", knock="none", power=8, origin="target", ticks=3),
            notes="The finger wags like a metronome, each wag ticking one mark off everyone counting within 60 studs, "
                  "and his fist snaps shut on the pop: anyone brought to nine bursts now (Medium, tier 3, Payoff). "
                  "Skip it and the count goes on with their own steps."),
        K(0.14, wag(-0.05, 1), ease="inout", sfx=["world_serpent/mark_tick"], fx=tick_fx()),
        K(0.14, wag(0.6, -1), ease="inout", sfx=["world_serpent/mark_tick"], fx=tick_fx()),
        K(0.14, wag(-0.05, 1), ease="inout", sfx=["world_serpent/mark_tick"], fx=tick_fx()),
        # the ninth: the fist snaps shut toward the target, a sharp green pop
        K(0.1, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.2, 0.3, -0.9, 0.85),
                 L=(-0.55, -0.45, 0.25, 0.5), feet=lunge("L", 0.7)), snap=0.2, tier="Medium", payoff=True, hit=True,
          sfx=["world_serpent/ninth_pop"],
          fx=[FX("burst", anchor="front", dist=60, size=2.6, count=24, dur=0.5, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=60, radius=6, dur=0.5, width=1.2, color="main")]),
        Tail("Back into the coiled guard, swaying."),
        K(0.4, sway(COIL, 8), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.4, color="main", motif="drop")]),
    ], notes="The hood sways, the head darts and spits, a finger raised as the count begins; recast: the finger wags "
             "the fang-marks out and the fist snaps shut on the ninth."),
    strike=strike("line", knock="back", power=10, reach=60, width=8.6),
    release_strike=strike("cone", knock="none", power=0, reach=30, angle=60, damage=False, linger=3, steps_from=6),
    hold_fx=[FX("cone", anchor="front", length=30, angle=60, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="head", size=2.0, dur=0.4, loop=True, color="main")],
)
# Hold: the hood reared back, the cheeks filling; release sprays a 30-stud cone of venom mist that hangs 3 s
# (enemies who touch it count from 6 steps).
Z.release = Clip([
    K(0, sway(Z_HOOD, -8)),
    K(0.12, S(lt=(14, 0, 0), lt_p=(0, -0.15, 0), ut=(14, 0, 0), head=(-14, 0, 0), **HOOD, feet=stand(0.55)),
      ease="out", label="release", hold=0.08, tremble=1.2),
    K(0.1, tweak(Z_SPIT, head=(10, 0, 0), R=(0.45, 0.15, -0.8, 0.85), L=(-0.45, 0.15, -0.8, 0.85)), snap=0.2,
      tier="Light", hit=(0.0, 0.5), mark="Release", sfx=["world_serpent/venom_mist"],
      fx=[FX("cone", anchor="head", length=30, angle=60, dur=3.0, color="main"),
          FX("burst", anchor="front", dist=15, size=4.0, count=40, dur=3.0, color="accent", motif="drop")]),
    K(0.5, tweak(Z_SPIT, head=(10, 25, 0), lt=(-22, 15, 0)), ease="inout"),
    K(0.4, sway(COIL, -8), ease="inout", hold=0.35),
], notes="Hold: the hood reared back, then a wide spray of venom mist swept across the cone; back into the coil.")

# =========================================================================================== X: Cast into the Deep
# Stage 1 (lock ~1.1 s): coiled low, the arms swept back like fins (a teal ripple marks the line: the warning), he
# throws himself into a flat 50-stud dive (the trail is laid behind him): the first enemy bitten at 0.54-0.94 s takes
# tier 3 (Medium), starts Nine Steps and is knocked 8 studs up; he lands on hands and feet. Recast (0.7 s, on hit):
# Rise Under Them - he springs up into a rising two-fanged bite under the bitten: launched again (Medium, Payoff on the
# airborne and on a target already counting).
X_FINS = S(lt=(-30, 25, 0), lt_p=(0, -0.95, 0), ut=(-10, 10, 0), head=(18, 0, 0), R=(0.35, -0.5, 0.7, 0.9),
           L=(-0.35, -0.5, 0.7, 0.9), feet=lunge("L", 1.2))
X_HANDS = S(lt=(-50, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.35, -0.85, -0.4, 0.95),
            L=(-0.35, -0.85, -0.4, 0.95), feet=squat(1.1))
X_RISE = S(lt=(12, 0, 0), lt_p=(0, 0.1, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.08, 0.8, -0.6, 0.97),
           rw=(60, 0, 0), L=(-0.08, 0.8, -0.6, 0.97), lw=(60, 0, 0), feet=tiptoe(0.55))
X = Move(
    tap=Clip([
        # coiled low, arms swept back along the body like fins, swaying
        K(0.2, sway(X_FINS, 8), ease="inout",
          fx=[FX("zone", anchor="feet", radius=10, dur=1.0, color="accent"),
              FX("beam", anchor="front", length=50, width=3.0, dur=0.5, color="accent")]),
        K(0.14, sway(tweak(X_FINS, lt=(-26, -15, 0), ut=(-10, -8, 0), lt_p=(0, -1.0, 0)), -8), ease="inout",
          label="gather", hold=0.1, tremble=1.5,
          fx=[FX("charge", anchor="hands", size=2.0, dur=0.4, color="accent")]),
        # he pushes off the back foot...
        K(0.06, S(lt=(-55, 0, 0), lt_p=(0, 0.3, 0), ut=(-8, 0, 0), head=(36, 0, 0), R=(0.15, -0.1, -0.95, 0.9),
                  rw=(60, 0, 0), L=(-0.15, -0.1, -0.95, 0.9), lw=(60, 0, 0), feet=air(0.35, 0.3), air=True),
          ease="out"),
        # ...and throws himself into a flat dive, both fangs forward
        K(0.08, S(lt=(-80, 0, 0), lt_p=(0, 1.0, 0), ut=(-5, 0, 0), head=(50, 0, 0), R=(0.08, 0.05, -1, 0.97),
                 rw=(60, 0, 0), L=(-0.08, 0.05, -1, 0.97), lw=(60, 0, 0), feet=air(0.3, 0.2), legs=DIVE_AIR,
                 air=True),
          ease="out", mark="VFX_Dash", label="release", tier="Medium", hit=(0.0, 0.4),
          sfx=["world_serpent/lunge"],
          fx=[FX("trail", anchor="root", dur=0.7, width=4.0, afterimages=6, color="accent"),
              FX("hero", shape="serpent", species="serpent", anchor="front", dist=30, size=40, strike=0.3, dur=1.6,
                 color="accent", color2="rim"),
              FX("burst", anchor="feet", size=2.0, count=18, dur=0.6, color="second", motif="dust")]),
        # the body undulates through the air
        K(0.16, S(lt=(-78, 0, 14), lt_p=(0, 1.05, 0), ut=(-5, 0, -20), head=(50, 0, 10), R=(0.12, 0.05, -1, 0.97),
                  rw=(60, 0, 0), L=(-0.04, 0.05, -1, 0.97), lw=(60, 0, 0), feet=air(0.3, 0.2), legs=DIVE_AIR,
                  air=True), ease="inout"),
        K(0.16, S(lt=(-78, 0, -14), lt_p=(0, 1.0, 0), ut=(-5, 0, 20), head=(50, 0, -10), R=(0.04, 0.05, -1, 0.97),
                  rw=(60, 0, 0), L=(-0.12, 0.05, -1, 0.97), lw=(60, 0, 0), feet=air(0.3, 0.2), legs=DIVE_AIR,
                  air=True), ease="inout"),
        # down on hands and feet
        K(0.12, X_HANDS, ease="in", mark="Land", hold=0.08,
          fx=[FX("ring", anchor="feet", radius=10, dur=0.6, width=1.6, color="accent"),
              FX("burst", anchor="feet", size=2.4, count=22, dur=0.6, color="second", motif="drop")]),
        Cut("Rise Under Them", window=0.7, on_hit=True,
            strike=strike("circle", knock="up", power=8, radius=8, launch=8),
            notes="He springs up off his hands into a rising two-fanged bite under whoever the dive bit: launched "
                  "again (Medium; Payoff on the airborne and on a target already counting Nine Steps). Skip it and "
                  "they fall from the first knock-up, open for Z and the C cat's sweep."),
        # up into the rising bite: both fangs snap upward
        K(0.1, X_RISE, snap=0.2, tier="Medium", payoff=True, hit=True, sfx=["world_serpent/surface"],
          fx=[FX("pillar", anchor="front", dist=4, radius=5, height=40, dur=0.7, color="accent"),
              FX("burst", anchor="front", dist=4, size=2.8, count=26, dur=0.7, color="main", motif="drop"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.14, tweak(X_RISE, lt=(8, 0, 0), lt_p=(0, 0.0, 0)), hold=0.06),
        Tail("Back into the coiled guard, swaying."),
        K(0.4, sway(COIL, -8), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="second", motif="drop")]),
    ], notes="Coiled low with the arms swept back, a flat dive that undulates through the air, down on hands and feet; "
             "recast: up into a rising two-fanged bite."),
    strike=strike("line", knock="up", power=10, reach=50, width=8, launch=8),
    motion=dash("VFX_Dash", "Land", 50),
    release_strike=strike("circle", knock="up", power=10, radius=10, origin="cursor", launch=8),
    hold_fx=[FX("zone", anchor="feet", radius=10, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)
# Hold: he sinks into the ground or the water and swims (up to 70 studs, 2 s) as a teal ripple: low, the arms swept
# back like fins, the body rolling side to side (the buried path still counts as trail; the travel is game-side).
X.charge = Clip([
    K(0, sway(X_FINS, 10), mark="VFX_ChargeLoop", sfx=["world_serpent/ripple"],
      fx=[FX("zone", anchor="feet", radius=6, dur=1.0, color="accent"),
          FX("burst", anchor="feet", size=1.6, count=12, dur=0.8, color="second", motif="dust")]),
    K(0.4, sway(tweak(X_FINS, lt=(-30, -20, 0), ut=(-10, -10, 0)), -10), ease="inout"),
    K(0.4, sway(X_FINS, 10), ease="inout"),
], loop=True, notes="Swimming under the ground: low, arms swept back like fins, rolling side to side.")
# Release: he bursts up under the cursor, launching everyone within 10 studs (tier 3).
X.release = Clip([
    K(0, sway(X_FINS, 10)),
    K(0.1, X_HANDS, ease="in", label="release", hold=0.06, tremble=1.5,
      fx=[FX("cracks", anchor="feet", radius=10, dur=0.6, color="accent")]),
    K(0.1, X_RISE, snap=0.2, tier="Medium", hit=True, sfx=["world_serpent/surface"],
      fx=[FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=30, strike=0.1, dur=1.4,
             color="accent", color2="rim"),
          FX("pillar", anchor="feet", radius=10, height=40, dur=0.8, color="accent"),
          FX("burst", anchor="feet", size=3.4, count=30, dur=0.8, color="second", motif="drop"),
          FX("shake", intensity=0.6, dur=0.3)]),
    K(0.16, tweak(X_RISE, lt=(8, 0, 0), lt_p=(0, 0.0, 0)), hold=0.1),
    K(0.4, sway(COIL, -8), ease="inout", hold=0.35),
], notes="Hold release: up out of the ground under the cursor in a rising two-fanged bite.")

# =========================================================================================== C: The Giant-King's Grey Cat
# Stage 1 (lock ~1.47 s): he sits like a cat on his heels, front paws together, heavy as a mountain (ParryStart at
# ~0.22 s: can't be knocked back, launched, pulled or grabbed). He washes a paw twice; struck, one paw lifts just a
# little (the counter window's hit at ~1.0 s: whoever tried is stunned 0.8 s and counts Nine Steps from 6); he
# settles (ParryEnd ~1.47 s). Recast (0.8 s): Uncoil - the stretch with his hips high, then an airborne spinning 15-stud
# tail sweep that draws a full circle of trail (Medium; Payoff on the stunned) and closes a loop at once: everyone
# inside is Encircled. Skip it and he stands up out of the cat, free.
CAT = S(lt=(-20, 0, 0), lt_p=(0, -1.05, 0), ut=(-4, 0, 0), head=(18, 0, 0), R=(0.15, -0.9, -0.35, 0.95),
        L=(-0.15, -0.9, -0.35, 0.95), feet=squat(0.8))
STRETCH = S(lt=(-75, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(40, 0, 0), R=(0.3, -0.55, -0.8, 0.97),
            L=(-0.3, -0.55, -0.8, 0.97), feet=stand(0.6))
CAT_SPRING = S(lt=(-20, 0, 0), lt_p=(0, 0.7, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.7, 0.3, -0.4, 0.9),
               L=(-0.7, 0.3, -0.4, 0.9), feet=air(0.5, 0.5), air=True)
CAT_SPIN = S(lt=(-8, 0, 12), lt_p=(0, 0.9, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.95, 0.0, 0.1, 0.95),
             L=(-0.95, 0.0, 0.1, 0.95), feet=air(0.7, 0.4), legs=STAR_AIR, air=True)
CAT_LAND = S(lt=(-35, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(20, 0, 0), R=(0.35, -0.9, -0.2, 0.95),
             L=(-0.6, 0.2, 0.35, 0.85), feet=squat(1.1))


def circle_fx(radius):
    return [FX("zone", anchor="feet", radius=radius, dur=2.4, runes=True, color="second"),
            FX("ring", anchor="feet", radius=radius, dur=0.8, width=2.4, count=2, color="accent"),
            FX("shake", intensity=0.5, dur=0.3)]


C = Move(
    tap=Clip([
        # he sits like a cat on his heels, front paws together: heavy as a mountain
        K(0.22, CAT, ease="in", mark="ParryStart", label="gather", hold=0.2, sfx=["world_serpent/purr"],
          fx=[FX("hero", shape="beast", species="cat", anchor="feet", dist=0, size=18, strike=0.2, dur=1.6,
                 color="main", color2="second"),
              FX("burst", anchor="root", size=3.0, count=26, dur=1.2, color="main", motif="smoke"),
              FX("shield", anchor="root", radius=7, dur=1.3, color="main")]),
        # washes a paw, twice
        K(0.18, tweak(CAT, R=(0.05, 0.5, -0.45, 0.4), head=(10, 0, -12)), ease="inout"),
        K(0.12, tweak(CAT, R=(0.08, 0.2, -0.5, 0.45), head=(14, 0, -6)), ease="inout"),
        K(0.12, tweak(CAT, R=(0.05, 0.5, -0.45, 0.4), head=(10, 0, -12)), ease="inout"),
        # struck: one paw lifts, just a little, and whoever tried is stunned
        K(0.1, tweak(CAT, R=(0.2, -0.45, -0.7, 0.9), head=(18, -30, 0)), snap=0.2, tier="Medium", tremble=2.0,
          hit=(0.0, 0.12), sfx=["world_serpent/paw"],
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="second", motif="star"),
              FX("ring", anchor="feet", radius=10, dur=0.6, width=1.4, color="second")]),
        K(0.14, CAT, hold=0.18),
        K(0.14, tweak(CAT, head=(10, 0, 0), lt_p=(0, -1.0, 0)), ease="inout", mark="ParryEnd"),
        Cut("Uncoil", window=0.8,
            strike=strike("circle", knock="back", power=10, radius=15, loop=True),
            notes="The stretch with his hips high, then an airborne spinning 15-stud tail sweep that draws a full "
                  "circle of trail and closes a loop at once (Medium; Payoff on anyone the paw stunned): everyone "
                  "inside is Encircled. Skip it and he simply stands up out of the cat, free to chase."),
        # the stretch: hips high, chest low, paws forward
        K(0.2, STRETCH, ease="inout", hold=0.05),
        # he uncoils: springs up off the stretch, then an airborne spinning sweep, arms and legs flung out
        K(0.1, CAT_SPRING, ease="out"),
        K(0.24, CAT_SPIN, spin=360, tier="Medium", payoff=True, hit=(-0.18, 0.05), sfx=["world_serpent/uncoil"],
          fx=[FX("slash", anchor="root", radius=15, arc=360, tilt=6, spin=1, width=3.0, dur=0.4, color="second",
                 particles=True, delay=-0.22),
              FX("ring", anchor="feet", radius=15, dur=1.2, width=1.6, color="second", delay=-0.1)]),
        # and lands on one hand like a cat: the circle of trail closes
        K(0.1, CAT_LAND, ease="in", mark="Land", sfx=["world_serpent/loop_close"], fx=circle_fx(15)),
        Tail("Back into the coiled guard, swaying."),
        K(0.4, sway(COIL, 8), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="main", motif="smoke")]),
    ], notes="Sits like a cat, washes a paw twice, lifts it a little when struck, settles; recast: the hips-high "
             "stretch and an airborne spinning sweep that closes the circle, landing on one hand."),
    strike=strike("circle", knock="none", power=0, radius=7, stun=0.8, counter=True, damage=False),
    release_strike=strike("circle", knock="back", power=10, radius=25, loop=True, encircle=True),
    hold_fx=[FX("shield", anchor="root", radius=7, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=25, dur=0.4, loop=True, color="second")],
)
# Hold (up to 3 s): he stays the cat, the tail trailing teal light round a 25-stud circle; he washes a paw and turns
# his head slowly round the ring. Release: the uncoil, and the 25-stud circle closes: everyone inside is Encircled.
C.charge = Clip([
    K(0, CAT, mark="VFX_ChargeLoop", sfx=["world_serpent/purr"]),
    K(0.4, tweak(CAT, R=(0.05, 0.5, -0.45, 0.4), head=(10, 25, -12)), ease="inout"),
    K(0.3, tweak(CAT, head=(14, -25, 0)), ease="inout", hold=0.15),
    K(0.4, CAT, ease="inout"),
], loop=True, notes="The grey cat held: a paw washed, the head turning slowly round the ring.")
C.release = Clip([
    K(0, CAT),
    K(0.22, STRETCH, ease="inout", label="release", hold=0.05),
    K(0.1, CAT_SPRING, ease="out"),
    K(0.24, CAT_SPIN, spin=360, tier="Medium", hit=(-0.18, 0.05), sfx=["world_serpent/uncoil"],
      fx=[FX("slash", anchor="root", radius=15, arc=360, tilt=6, spin=1, width=3.0, dur=0.4, color="second",
             particles=True, delay=-0.22)]),
    K(0.1, CAT_LAND, ease="in", mark="Land", sfx=["world_serpent/loop_close"], fx=circle_fx(25)),
    K(0.4, sway(COIL, 8), ease="inout", hold=0.4),
], notes="Hold release: the stretch and the spinning uncoil; the 25-stud circle of trail closes.")

# =========================================================================================== V: Hooked on the Ox-Head
# Stage 1 (lock ~1.4 s): the hook catches his jaw and he is yanked forward: the ground bulges over the 30-stud landing
# area up to 60 studs ahead at ~0.23 s (the warning, ~1.05 s). He heaves back on the line, snaps it with his arms flung
# apart, rears up tall as the colossal head, leaps and crashes down with both arms at ~1.28 s (Heavy, tier 5; 1 s stun
# at the centre): a ring of trail round the crater Encircles everyone inside and a 50-stud surge outside knocks
# enemies 18 studs away. Tail: he wipes his mouth with the back of his hand.
V_REAR = S(lt=(14, 0, 0), lt_p=(0, 0.05, 0), ut=(16, 0, 0), head=(-4, 0, 0), **FANGS_UP, feet=tiptoe(0.5))
V_CROUCH = S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.2, 0.7, -0.5, 0.95),
             L=(-0.2, 0.7, -0.5, 0.95), feet=squat(1.0))
V_CRASH = S(lt=(-50, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.2, -0.75, -0.65, 0.97),
            L=(-0.2, -0.75, -0.65, 0.97), feet=squat(1.15))


def crash_fx():
    return [FX("ring", anchor="feet", radius=30, dur=1.0, width=4.0, count=3, color="main"),
            FX("ring", anchor="feet", radius=50, dur=1.2, width=3.0, color="second", delay=0.1),
            FX("zone", anchor="feet", radius=30, dur=4.0, runes=True, color="main"),
            FX("burst", anchor="feet", size=8.0, count=50, dur=1.2, color="main", motif="drop"),
            FX("debris", anchor="feet", count=22, size=2.4, dur=1.4),
            FX("flash", intensity=0.5, dur=0.2, color="core"),
            FX("shake", intensity=1.0, dur=0.6)]


V = Move(
    tap=Clip([
        # the hook catches: he is yanked forward by the jaw, hands flying to the line at his mouth
        K(0.16, S(lt=(-25, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.12, 0.35, -0.55, 0.42),
                  L=(-0.12, 0.3, -0.6, 0.48), feet=lunge("L", 1.0)), ease="out", snap=0.2,
          sfx=["world_serpent/hook", "world_serpent/bulge"],
          fx=[FX("tether", anchor="head", dist=40, width=0.8, dur=0.9, color="second"),
              FX("burst", anchor="head", size=1.2, count=10, dur=0.5, color="accent", motif="spark"),
              FX("cracks", anchor="front", dist=60, radius=30, dur=1.3, color="main"),
              FX("zone", anchor="front", dist=60, radius=30, dur=1.3, color="dark")]),
        # he heaves back on the line, heels dug in
        K(0.2, S(lt=(26, 0, 0), lt_p=(0, -0.65, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.15, 0.05, -0.4, 0.32),
                 L=(-0.1, 0.0, -0.45, 0.36), feet=lunge("L", 1.45)), ease="inout", hold=0.06, tremble=2.5),
        # the line snaps: arms flung apart
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.9, 0.35, -0.2, 0.95),
                 L=(-0.9, 0.35, -0.2, 0.95), feet=lunge("L", 1.2)), snap=0.2, sfx=["world_serpent/line_snap"],
          fx=[FX("burst", anchor="front", dist=10, size=1.8, count=16, dur=0.5, color="accent", motif="spark"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # he rears up tall: the colossal head rises over the field
        K(0.18, V_REAR, ease="out", label="gather", hold=0.08, tremble=1.5,
          fx=[FX("hero", shape="serpent", species="serpent", anchor="front", dist=60, size=40, strike=0.4, dur=2.2,
                 color="main", color2="second")]),
        # crouch, leap...
        K(0.08, V_CROUCH, ease="in", mark="SFX_Jump", label="release"),
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, 1.4, 0), ut=(8, 0, 0), head=(-2, 0, 0), R=(0.15, 0.85, -0.3, 0.95),
                  L=(-0.15, 0.85, -0.3, 0.95), feet=air(0.45, 0.6), air=True), ease="out"),
        # ...and the crash: both arms slammed down, sea spray and gold light, a ring of trail round the crater
        K(0.1, V_CRASH, ease="in", tier="Heavy", hit=True, mark=["VFX_Impact", "Impact", "Land"],
          sfx=["world_serpent/crash"], fx=crash_fx()),
        K(0.12, tweak(V_CRASH, lt=(-44, 0, 0), lt_p=(0, -0.95, 0)), hold=0.04),
        Tail("He straightens and wipes his mouth with the back of his hand."),
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.4, -0.6, -0.3, 0.85),
                 L=(-0.4, -0.6, -0.3, 0.85), feet=wide(1.1)), ease="inout", hold=0.1),
        K(0.25, S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 6, 0), head=(-4, -6, 0), R=(0.35, 0.42, -0.42, 0.42),
                  L=(-0.5, -0.6, 0.0, 0.8), feet=stand(0.65)), ease="inout"),
        K(0.25, S(lt=(4, -6, 0), lt_p=(0, -0.3, 0), ut=(6, -4, 0), head=(-4, 6, 0), R=(-0.15, 0.45, -0.45, 0.42),
                  L=(-0.5, -0.6, 0.0, 0.8), feet=stand(0.65)), ease="inout", hold=0.2,
          fx=[FX("burst", anchor="head", size=1.0, count=8, dur=0.8, color="main", motif="drop")]),
    ], notes="Yanked forward by the hook, heaves back on the line, snaps it, rears up as the colossal head, leaps and "
             "crashes down with both arms, wipes his mouth."),
    strike=strike("circle", knock="back", power=18, radius=30, centre=60, stun=1.0, surge=50, surge_knock=18),
    motion=leap("SFX_Jump", "VFX_Impact", 30, 18),
    hold_fx=[FX("cone", anchor="front", length=45, angle=60, dur=0.4, loop=True, color="main"),
             FX("cracks", anchor="front", dist=60, radius=20, dur=0.4, loop=True, color="main")],
)
# Hold (up to 2 s): reared up tall with the broken hook in his jaw, the head swinging side to side as he spews venom
# over a 45-stud cone (Nine Steps from 5 on everyone hit; game-side ticks); the release is the leap and crash.
V.charge = Clip([
    K(0, V_REAR, mark="VFX_ChargeLoop", sfx=["world_serpent/venom_mist"],
      fx=[FX("cone", anchor="head", length=45, angle=60, dur=0.9, color="main"),
          FX("burst", anchor="head", size=2.0, count=16, dur=0.8, color="accent", motif="drop")]),
    K(0.4, tweak(V_REAR, lt=(12, 20, 0), ut=(16, 15, 0), head=(6, 25, 0)), ease="inout"),
    K(0.4, tweak(V_REAR, lt=(12, -20, 0), ut=(16, -15, 0), head=(6, -25, 0)), ease="inout"),
], loop=True, notes="Reared up with the broken hook, the head swinging side to side, spewing venom.")

# =========================================================================================== F: Girdle of the World
# 0-1.5 s windup: crouched low he touches one finger to the ground (super armor) and the 120-stud teal ring rises; he
# draws a circle all the way round himself, rises making a great ring of his arms overhead, hugs himself tight and
# bursts into the World Serpent at ~1.65 s (ModelSwap, 12 s: the body rings the area and Encircles everyone inside,
# a gap left open 1.5 s). The head strikes, the tail sweeps, two squeezes of the coil and the crush (Ultimate); the
# coiled hood held as venom rains. For the rest of the form game code plays F_Strike (head or tail at a 0.8 s marker,
# tier 5) and F_Tighten (every 3 s, the ring 15 studs tighter).
SQUEEZE = S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.65, 0.05, -0.65, 0.92),
            L=(-0.65, 0.05, -0.65, 0.92), feet=wide(1.1))
SQUEEZE_IN = S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.42, 0.05, -0.75, 0.75),
               L=(-0.42, 0.05, -0.75, 0.75), feet=wide(1.1))
HEAD_STRIKE = S(lt=(-36, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.08, -0.2, -1, 0.97),
                rw=(60, 0, 0), L=(-0.5, -0.3, 0.3, 0.8), feet=lunge("L", 1.6))
HOOD_HELD = sway(S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-2, 0, 0), R=(0.2, 0.6, -0.65, 0.8),
                   rw=(60, 0, 0), L=(0.3, -0.25, -0.5, 0.45), feet=stand(0.6)), 9)


def head_fx(dist):
    return [FX("pillar", anchor="front", dist=dist, radius=12, height=140, dur=0.9, sky=True, color="main"),
            FX("burst", anchor="front", dist=dist, size=5.0, count=34, dur=0.9, color="main", motif="drop"),
            FX("shake", intensity=0.7, dur=0.4)]


F = Move(
    tap=Clip([
        # crouched low, one finger on the ground: the great ring of teal rises at the edge of the field
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, -0.85, -0.45, 0.95),
                 L=(-0.4, -0.5, -0.5, 0.6), feet=stand(0.4)), ease="inout", hold=0.1, mark="SuperArmorStart",
          sfx=["world_serpent/ring_rise"],
          fx=[FX("darken", intensity=0.55, dur=13.5),
              FX("ring", anchor="feet", radius=120, dur=1.6, width=6.0, count=2, air=True, color="main"),
              FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.6, color="main", motif="drop")]),
        # he draws a circle all the way round himself with that finger
        K(0.6, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, -0.85, -0.45, 0.95),
                 L=(-0.4, -0.5, -0.5, 0.6), feet=stand(0.4)), spin=360, ease="inout",
          fx=[FX("ring", anchor="feet", radius=12, dur=1.0, width=1.4, color="main", delay=-0.5),
              FX("field", anchor="feet", radius=120, dur=12.5, color="main", delay=-0.3)]),
        # he rises making a great ring of his arms overhead
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.3, 0.9, 0.1, 0.72),
                  L=(-0.3, 0.9, 0.1, 0.72), feet=tiptoe(0.55)), ease="inout", hold=0.05, tremble=0.8,
          fx=[FX("rays", anchor="feet", radius=60, count=8, height=160, dur=2.0, color="second")]),
        # he hugs himself tight, coiled...
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-10, 0, 0), **SELF_HUG,
                  feet=squat(0.9)), ease="in", label="gather", hold=0.06, tremble=2.0,
          fx=[FX("charge", anchor="root", size=5.0, dur=0.4, color="main")]),
        # ...and bursts into the serpent that girdles the world
        K(0.1, S(lt=(14, 0, 0), lt_p=(0, 0.9, 0), ut=(16, 0, 0), head=(-10, 0, 0), R=(0.8, 0.6, -0.1, 0.95),
                 L=(-0.8, 0.6, -0.1, 0.95), feet=air(0.5, 0.4), air=True), snap=0.15, hitstop=0.2, hit=True,
          mark=["ModelSwap", "VFX_Transform", "VFX_Form"], label="release", sfx=["world_serpent/flood"],
          fx=[FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=120, strike=0.3, dur=12.0,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=120, dur=1.2, width=6.0, count=3, color="second"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("shake", intensity=1.0, dur=0.7)]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.6, 0.0, -0.6, 0.9), rw=(60, 0, 0),
                 L=(-0.6, -0.2, -0.3, 0.8), feet=wide(1.15)), ease="in", mark="Land"),
        # the head strikes...
        K(0.1, HEAD_STRIKE, snap=0.2, tier="Heavy", hit=True, sfx=["world_serpent/head_strike"], fx=head_fx(40)),
        # ...the tail sweeps: wound to the right, swung round to the left
        K(0.22, S(lt=(-10, -55, 0), lt_p=(0, -0.6, 0), ut=(-4, -25, 0), R=turned(-80, (0.85, -0.15, 0.3, 0.9)),
                  L=turned(-80, (-0.2, -0.2, -0.85, 0.85)), feet=wide(1.2)), ease="inout"),
        K(0.12, S(lt=(-14, 55, 0), lt_p=(0, -0.7, 0), ut=(-6, 25, 0), R=turned(80, (0.3, -0.1, -0.9, 0.95)),
                  L=turned(80, (-0.85, -0.1, -0.2, 0.95)), feet=wide(1.25)), snap=0.18, tier="Heavy", hit=True,
          fx=[FX("slash", anchor="root", radius=40, arc=260, tilt=4, spin=1, width=5.0, dur=0.55, color="second",
                 particles=True),
              FX("burst", anchor="root", size=4.0, count=30, dur=0.9, color="main", motif="drop"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # the ring tightens: two squeezes of a huge barrel held in his arms...
        K(0.3, SQUEEZE, ease="inout", fx=[FX("ring", anchor="feet", radius=105, dur=0.9, width=4.0, color="main")]),
        K(0.2, SQUEEZE_IN, ease="in", tremble=1.6, hold=0.08,
          fx=[FX("ring", anchor="feet", radius=90, dur=0.9, width=4.0, color="main")]),
        K(0.22, tweak(SQUEEZE, lt=(-4, 0, 0), ut=(-2, 0, 0)), ease="inout"),
        # ...and the crush: arms clamped tight, venom raining from the sky
        K(0.12, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-10, 0, 0), head=(-6, 0, 0), **SELF_HUG,
                  feet=wide(1.15)), ease="in", tier="Ultimate", hit=True, tremble=2.0,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd"], sfx=["world_serpent/crash"],
          fx=[FX("ring", anchor="feet", radius=75, dur=1.0, width=5.0, count=3, color="main"),
              FX("meteor", anchor="front", dist=30, radius=48, count=15, size=3.0, dur=1.2, color="accent"),
              FX("burst", anchor="root", size=7.0, count=50, dur=1.2, color="main", motif="drop"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        Tail("The coiled hood, held, as the venom rains."),
        K(0.5, HOOD_HELD, ease="inout", hold=0.8,
          fx=[FX("aura", anchor="root", size=2.4, dur=3.0, color="main"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="drop")]),
    ], notes="Crouched, he draws a circle round himself, rises making a ring of his arms, hugs himself and bursts "
             "into the serpent: head strike, tail sweep, two squeezes, the crush, the coiled hood held."),
    strike=strike("circle", knock="back", power=15, at="VFX_Ultimate", radius=120, form_s=12, tighten=15,
                  tighten_every=3, gap_s=1.5),
    release_strike=strike("circle", knock="back", power=15, at="VFX_Ultimate", radius=80, form_s=9, tighten=15,
                          tighten_every=3, gap_s=0),
    hold_fx=[FX("field", anchor="feet", radius=80, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Risen at the World's End
AWAKEN = Clip([
    # curled on the sea floor, arms round the knees
    K(0.6, S(lt=(-45, 0, 0), lt_p=(0, -1.15, 0), ut=(-10, 0, 0), head=(-30, 0, 0), R=(-0.1, -0.6, -0.6, 0.5),
             L=(0.1, -0.6, -0.6, 0.5), feet=squat(0.6)), ease="inout", hold=0.6, sfx=["world_serpent/ripple"],
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("zone", anchor="feet", radius=20, dur=2.6, color="second"),
          FX("burst", anchor="root", size=2.0, count=16, dur=1.6, color="second", motif="bubble")]),
    # a wave runs up the spine: hips, then chest, then head
    K(0.6, S(lt=(-25, 0, 0), lt_p=(0, -0.7, 0), ut=(-25, 0, 0), head=(-20, 0, 0), R=(0.1, -0.7, -0.5, 0.7),
             L=(-0.1, -0.7, -0.5, 0.7), feet=squat(0.7)), ease="inout"),
    K(0.5, S(lt=(-5, 0, 0), lt_p=(0, -0.4, 0), ut=(-5, 0, 0), head=(-25, 0, 0), R=(0.3, -0.6, -0.3, 0.8),
             L=(-0.3, -0.6, -0.3, 0.8), feet=stand(0.6)), ease="inout"),
    # the arms unfold upward into a hood behind his head
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.55, 0.7, 0.25, 0.75),
             L=(-0.55, 0.7, 0.25, 0.75), feet=stand(0.6)), ease="inout", hold=0.4, tremble=0.8, mark="VFX_Windup",
      sfx=["world_serpent/hiss"], fx=[FX("charge", anchor="root", size=4.0, dur=0.9, color="main")]),
    # the change: the hood flares wide
    K(0.16, S(lt=(12, 0, 0), lt_p=(0, 0.05, 0), ut=(16, 0, 0), head=(-6, 0, 0), R=(0.9, 0.4, -0.25, 0.95),
              rw=(-30, 0, 0), L=(-0.9, 0.4, -0.25, 0.95), lw=(-30, 0, 0), feet=tiptoe(0.6)),
      snap=0.15, hitstop=0.22, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=90, strike=0.2, dur=5.0,
             color="accent", color2="rim"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="accent"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="main", motif="drop"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.3, S(lt=(10, 0, 0), lt_p=(0, 0.0, 0), ut=(14, 0, 0), head=(-4, 0, 0), R=(0.88, 0.42, -0.25, 0.95),
             rw=(-30, 0, 0), L=(-0.88, 0.42, -0.25, 0.95), lw=(-30, 0, 0), feet=stand(0.6)), hold=0.6, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # hands cupped at his mouth, turned to his right, a breath in...
    K(0.4, S(lt=(10, -40, 0), lt_p=(0, -0.2, 0), ut=(8, -20, 0), head=(-6, -45, 0),
             R=turned(-60, (-0.05, 0.45, -0.55, 0.36)), L=turned(-60, (0.05, 0.45, -0.55, 0.36)), feet=wide(0.9)),
      ease="inout", hold=0.3, sfx=[SFX("world_serpent/venom_mist", delay=0.3)],
      fx=[FX("charge", anchor="head", size=2.4, dur=0.7, color="main")]),
    # ...and he blows venom across the whole sky, turning right to left
    K(1.2, S(lt=(-4, 40, 0), lt_p=(0, -0.35, 0), ut=(-6, 20, 0), head=(4, 45, 0),
             R=turned(60, (-0.05, 0.45, -0.55, 0.36)), L=turned(60, (0.05, 0.45, -0.55, 0.36)), feet=wide(0.9)),
      ease="linear",
      fx=[FX("cone", anchor="head", length=60, angle=60, dur=1.4, color="main", delay=-1.1),
          FX("meteor", anchor="front", dist=30, radius=48, count=15, size=3.0, dur=1.6, color="main", delay=-0.6),
          FX("burst", anchor="head", size=3.0, count=30, dur=1.4, color="accent", motif="drop", delay=-1.0)]),
    # the coiled hood, held: one arm round his waist, the other raised as the striking head
    K(0.5, HOOD_HELD, ease="inout", hold=0.9,
      fx=[FX("ring", anchor="feet", radius=16, dur=0.8, width=1.6, color="accent")]),
], notes="Curled on the sea floor, a wave up the spine, arms unfold into a hood, the hood flares as he changes, he "
         "blows venom across the whole sky, and holds the coiled hood.")


# =========================================================================================== v5 extras
# The Endless Circle, the body tell (upper body, over anything): he crosses his own trail and the loop closes - he
# flares the hood and snaps both arms round in front of him into a ring, hands meeting like jaws on a tail.
LOOP_CLOSED = Extra("LoopClosed", Clip([
    K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.9, 0.4, -0.25, 0.95),
              rw=(-30, 0, 0), L=(-0.9, 0.4, -0.25, 0.95), lw=(-30, 0, 0), feet=stand(0.6)), ease="out"),
    K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(-0.1, 0.0, -0.7, 0.62),
              rw=(60, 0, 0), L=(0.1, 0.0, -0.7, 0.62), lw=(60, 0, 0), feet=stand(0.6)), snap=0.2,
      sfx=["world_serpent/loop_close"],
      fx=[FX("ring", anchor="feet", radius=6, dur=0.6, width=1.2, color="accent"),
          FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="main", motif="drop")]),
    K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(-0.08, 0.02, -0.72, 0.6),
             rw=(60, 0, 0), L=(0.08, 0.02, -0.72, 0.6), lw=(60, 0, 0), feet=stand(0.6)), hold=0.2, tremble=1.0),
    K(0.3, HOOD_HELD, ease="inout"),
], mask="upper", notes="A loop of trail closes (upper body): the hood flares, then both arms snap round into a ring."),
    role="overlay")

# Nine Steps (passive, upper body): a poisoned enemy takes the ninth step and bursts - his raised finger, then the fist
# snapped shut toward them.
NINTH = Extra("NinthStep", Clip([
    K(0.14, FINGER, ease="inout"),
    K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.25, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.25, 0.25, -0.9, 0.8),
             L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.6)), snap=0.2, sfx=["world_serpent/ninth_pop"],
      fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.4, color="accent", motif="spark")]),
    K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.25, 0), ut=(-2, 0, 0), head=(2, 0, 0), R=(0.3, 0.1, -0.85, 0.75),
             L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.6)), hold=0.15),
], mask="upper", notes="A poisoned enemy bursts (upper body): the finger raised, then the fist snapped shut on the "
                       "pop."), role="passive")

# F, in the form: the head (or the tail) strikes at a marked spot anywhere inside the ring - the 0.8 s marker shows
# while he rears, then the head comes down (tier 5, 1.2 s stun).
F_STRIKE = Extra("Strike", Clip([
    K(0.24, sway(tweak(Z_HOOD, lt=(14, 0, 0), ut=(16, 0, 0), head=(-10, 0, 0)), 6), ease="out", hold=0.62,
      tremble=1.2, sfx=["world_serpent/hiss"],
      fx=[FX("ring", anchor="front", dist=40, radius=12, dur=0.8, width=1.6, color="accent"),
          FX("zone", anchor="front", dist=40, radius=12, dur=0.8, color="dark")]),
    K(0.1, HEAD_STRIKE, snap=0.2, tier="Heavy", hit=True, sfx=["world_serpent/head_strike"], fx=head_fx(40)),
    K(0.4, HOOD_HELD, ease="inout", hold=0.2),
], notes="In the form: reared while the 0.8 s marker shows, then the head strikes there."),
    role="outcome", key="F", strike=strike("circle", knock="down", power=14, radius=12, centre=40, stun=1.2))

# F, every 3 s in the form (upper body): the ring tightens 15 studs - a squeeze of the huge barrel in his arms.
F_TIGHTEN = Extra("Tighten", Clip([
    K(0.25, SQUEEZE, ease="inout", sfx=["world_serpent/flood"],
      fx=[FX("ring", anchor="feet", radius=60, dur=0.9, width=4.0, color="main")]),
    K(0.18, SQUEEZE_IN, ease="in", tremble=1.6, hold=0.12),
    K(0.3, HOOD_HELD, ease="inout"),
], mask="upper", notes="Every 3 s in the form (upper body): one squeeze, the ring tightening."), role="overlay",
    key="F")

KIT = Kit("The World Serpent", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[LOOP_CLOSED, NINTH, F_STRIKE, F_TIGHTEN],
          notes="v5: Count Them Out, Rise Under Them and Uncoil recasts; the venom-mist, swim/burst, 25-stud cat circle "
                "and reared venom-spew holds; the LoopClosed and NinthStep tells; F_Strike and F_Tighten.")
