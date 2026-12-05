"""The World Serpent (God Tier, Form, bare hands): the coil that rings the world.

His body never stops moving in an S: hips one way, chest the other, head level like a snake's. His hands are fangs
(arms forward, wrists bent down), his arms a hood beside his head, his right leg the lash of a tail.
  M1   coil string: a tail lash (pitched over, the right leg whipped out high to the side), a hopping shoulder slam
       with the arms coiled in, a low spinning leg-sweep circle, and a cobra strike: reared on the toes with both
       arms straight up as the head, a long flat lunge with both fangs driven in, and a recoil back up, reared.
  Z    The Ninth Step: the cobra's hood sways left, right, left; the head darts and spits the glob; then he raises one
       finger and wags it like a metronome as the fang-marks wink out, and snaps his fist shut for the last pop.
  X    Cast into the Deep: coiled low with his arms swept back like fins, he throws himself into a flat dive, the
       body undulating in the air, lands on hands and feet and springs up into a rising two-fanged bite.
  C    The Giant-King's Grey Cat: he sits like a cat on his heels, washes a paw twice, lifts it a little when struck
       (and stuns whoever tried), stretches with his hips high, then uncoils in an airborne spinning sweep and lands
       on one hand.
  V    Hooked on the Ox-Head: the hook catches his jaw and he is yanked forward; he heaves back on the line twice,
       snaps it with his arms flung apart, rears up tall as the colossal head, leaps and crashes down with both
       arms, then wipes his mouth with the back of his hand.
  F    Girdle of the World: crouched low he draws a circle round himself with one finger, rises making a great ring
       of his arms overhead, hugs himself tight and bursts into the serpent; a head strike, a tail sweep, two
       squeezes of the coil, a final crush, and the coiled hood held as venom rains.
  Awaken  Risen at the World's End: curled on the sea floor, he rises with a wave running up his spine, unfolds his
       arms into a hood, flares it wide as he changes, cups his hands at his mouth and blows venom across the whole
       sky from right to left, and holds the coiled hood.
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
                  rw=(60, 0, 0), L=(-0.06, -0.15, -1, 0.97), lw=(60, 0, 0), feet=lunge("L", 2.0)),
          snap=0.2, hitstop=0.12, hit=True,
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
Z_HOOD = S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(0, 0, 0), **HOOD, feet=stand(0.5))
Z = Move(
    tap=Clip([
        # the hood sways: left, right, left, the head staying level
        K(0.3, sway(Z_HOOD, 9), ease="inout",
          fx=[FX("charge", anchor="head", size=1.6, dur=1.0, color="main")]),
        K(0.3, sway(Z_HOOD, -9), ease="inout"),
        K(0.28, sway(Z_HOOD, 7), ease="inout", label="gather", hold=0.2, tremble=1.0,
          fx=[FX("charge", anchor="head", size=2.4, dur=0.5, color="main")]),
        # the head darts and spits; both hands snap forward out of the hood
        K(0.08, S(lt=(-22, 0, 0), lt_p=(0, -0.45, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.2, 0.2, -0.9, 0.85),
                  rw=(60, 0, 0), L=(-0.2, 0.2, -0.9, 0.85), lw=(60, 0, 0), feet=lunge("L", 1.1)),
          snap=0.22, hitstop=0.12, hit=(0.2, 0.45), mark="Release", label="release",
          fx=[FX("projectile", anchor="head", size=3.4, range=60, speed=140, trail=True, impact=True, color="main"),
              FX("burst", anchor="head", size=1.4, count=14, dur=0.4, color="main", motif="drop"),
              FX("ring", anchor="front", dist=60, radius=4, dur=1.6, width=0.8, count=1, color="main", delay=0.45)]),
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.42, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.2, 0.1, -0.85, 0.8),
                  rw=(50, 0, 0), L=(-0.2, 0.1, -0.85, 0.8), lw=(50, 0, 0), feet=lunge("L", 1.1)), hold=0.12),
        # he raises one finger beside his head and wags it like a metronome: the fang-marks wink out
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(0, 0, 6), R=(0.35, 0.85, -0.25, 0.6),
                 L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.55)), ease="inout",
          fx=[FX("burst", anchor="front", dist=60, size=0.9, count=6, dur=0.4, color="main", motif="drop")]),
        K(0.22, S(lt=(2, 0, 4), lt_p=(0, -0.2, 0), ut=(4, 0, -4), head=(0, 0, -8), R=(0.1, 0.9, -0.25, 0.6),
                  L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.55)), ease="inout",
          fx=[FX("burst", anchor="front", dist=60, size=0.9, count=6, dur=0.4, color="main", motif="drop")]),
        K(0.22, S(lt=(2, 0, -4), lt_p=(0, -0.2, 0), ut=(4, 0, 4), head=(0, 0, 8), R=(0.5, 0.78, -0.25, 0.6),
                  L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.55)), ease="inout",
          fx=[FX("burst", anchor="front", dist=60, size=0.9, count=6, dur=0.4, color="main", motif="drop")]),
        K(0.22, S(lt=(2, 0, 4), lt_p=(0, -0.2, 0), ut=(4, 0, -4), head=(0, 0, -8), R=(0.1, 0.9, -0.25, 0.6),
                  L=(-0.55, -0.45, 0.25, 0.5), feet=stand(0.55)), ease="inout",
          fx=[FX("burst", anchor="front", dist=60, size=0.9, count=6, dur=0.4, color="main", motif="drop")]),
        # the ninth: the fist snaps shut toward the target, a sharp green pop
        K(0.1, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.2, 0.3, -0.9, 0.85),
                 L=(-0.55, -0.45, 0.25, 0.5), feet=lunge("L", 0.7)), snap=0.2, hitstop=0.08,
          fx=[FX("burst", anchor="front", dist=60, size=2.6, count=24, dur=0.5, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=60, radius=6, dur=0.5, width=1.2, color="main")]),
        K(0.4, sway(COIL, 8), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.4, color="main", motif="drop")]),
    ], notes="The hood sways three times, the head darts and spits, a wagging finger counts the fang-marks out, the "
             "fist snaps shut on the ninth."),
    strike=strike("line", knock="back", power=10, reach=60, width=8.6),
    hold_fx=[FX("cone", anchor="front", length=30, angle=60, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="head", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Cast into the Deep
X = Move(
    tap=Clip([
        # coiled low, arms swept back along the body like fins, swaying
        K(0.3, sway(S(lt=(-30, 25, 0), lt_p=(0, -0.95, 0), ut=(-10, 10, 0), head=(18, 0, 0),
                      R=(0.35, -0.5, 0.7, 0.9), L=(-0.35, -0.5, 0.7, 0.9), feet=lunge("L", 1.2)), 8), ease="inout",
          fx=[FX("zone", anchor="feet", radius=10, dur=1.6, color="accent"),
              FX("ring", anchor="feet", radius=10, dur=0.8, width=1.2, color="second")]),
        K(0.25, sway(S(lt=(-26, -15, 0), lt_p=(0, -1.0, 0), ut=(-10, -8, 0), head=(18, 0, 0),
                       R=(0.35, -0.45, 0.75, 0.9), L=(-0.35, -0.45, 0.75, 0.9), feet=lunge("L", 1.2)), -8),
          ease="inout", label="gather", hold=0.2, tremble=1.5,
          fx=[FX("charge", anchor="hands", size=2.0, dur=0.5, color="accent")]),
        # he throws himself into a flat dive, both fangs forward
        K(0.12, S(lt=(-80, 0, 0), lt_p=(0, 1.0, 0), ut=(-5, 0, 0), head=(50, 0, 0), R=(0.08, 0.05, -1, 0.97),
                  rw=(60, 0, 0), L=(-0.08, 0.05, -1, 0.97), lw=(60, 0, 0), feet=air(0.3, 0.2), legs=DIVE_AIR,
                  air=True),
          ease="out", mark="VFX_Dash", label="release", hit=(0.0, 0.5),
          fx=[FX("trail", anchor="root", dur=0.7, width=4.0, afterimages=6, color="accent"),
              FX("hero", shape="serpent", species="serpent", anchor="front", dist=35, size=40, strike=0.3, dur=2.0,
                 color="accent", color2="rim"),
              FX("burst", anchor="feet", size=2.0, count=18, dur=0.6, color="second", motif="dust")]),
        # the body undulates through the air
        K(0.2, S(lt=(-78, 0, 14), lt_p=(0, 1.05, 0), ut=(-5, 0, -20), head=(50, 0, 10), R=(0.12, 0.05, -1, 0.97),
                 rw=(60, 0, 0), L=(-0.04, 0.05, -1, 0.97), lw=(60, 0, 0), feet=air(0.3, 0.2), legs=DIVE_AIR,
                 air=True), ease="inout"),
        K(0.2, S(lt=(-78, 0, -14), lt_p=(0, 1.0, 0), ut=(-5, 0, 20), head=(50, 0, -10), R=(0.04, 0.05, -1, 0.97),
                 rw=(60, 0, 0), L=(-0.12, 0.05, -1, 0.97), lw=(60, 0, 0), feet=air(0.3, 0.2), legs=DIVE_AIR,
                 air=True), ease="inout"),
        # down on hands and feet...
        K(0.14, S(lt=(-50, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.35, -0.85, -0.4, 0.95),
                  L=(-0.35, -0.85, -0.4, 0.95), feet=squat(1.1)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=10, dur=0.6, width=1.6, color="accent"),
              FX("burst", anchor="feet", size=2.4, count=22, dur=0.6, color="second", motif="drop")]),
        # ...and up into the rising bite: both fangs snap upward, knocking the bitten into the air
        K(0.1, S(lt=(12, 0, 0), lt_p=(0, 0.1, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.08, 0.8, -0.6, 0.97),
                 rw=(60, 0, 0), L=(-0.08, 0.8, -0.6, 0.97), lw=(60, 0, 0), feet=tiptoe(0.55)),
          snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("pillar", anchor="front", dist=4, radius=5, height=40, dur=0.7, color="accent"),
              FX("burst", anchor="front", dist=4, size=2.8, count=26, dur=0.7, color="main", motif="drop"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.4, sway(COIL, -8), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="second", motif="drop")]),
    ], notes="Coiled low with the arms swept back, a flat dive that undulates through the air, down on hands and feet, "
             "up into a rising two-fanged bite."),
    strike=strike("line", knock="up", power=10, reach=70, width=8),
    motion=dash("VFX_Dash", "Land", 70),
    hold_fx=[FX("zone", anchor="feet", radius=10, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: The Giant-King's Grey Cat
CAT = S(lt=(-20, 0, 0), lt_p=(0, -1.05, 0), ut=(-4, 0, 0), head=(18, 0, 0), R=(0.15, -0.9, -0.35, 0.95),
        L=(-0.15, -0.9, -0.35, 0.95), feet=squat(0.8))
C = Move(
    tap=Clip([
        # he sits like a cat on his heels, front paws together: heavy as a mountain
        K(0.3, CAT, ease="in", mark="ParryStart", label="gather", hold=0.3,
          fx=[FX("hero", shape="beast", species="fox", anchor="feet", dist=0, size=18, strike=0.3, dur=3.0,
                 color="main", color2="second"),
              FX("burst", anchor="root", size=3.0, count=26, dur=1.2, color="main", motif="smoke"),
              FX("shield", anchor="root", radius=7, dur=1.6, color="main")]),
        # washes a paw, twice
        K(0.22, tweak(CAT, R=(0.05, 0.5, -0.45, 0.4), head=(10, 0, -12)), ease="inout"),
        K(0.14, tweak(CAT, R=(0.08, 0.2, -0.5, 0.45), head=(14, 0, -6)), ease="inout"),
        K(0.14, tweak(CAT, R=(0.05, 0.5, -0.45, 0.4), head=(10, 0, -12)), ease="inout"),
        # struck: one paw lifts, just a little, and whoever tried is stunned
        K(0.12, tweak(CAT, R=(0.2, -0.45, -0.7, 0.9), head=(18, -30, 0)), snap=0.2, hitstop=0.1, tremble=2.0,
          hit=(0.0, 0.12),
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="second", motif="star"),
              FX("ring", anchor="feet", radius=10, dur=0.6, width=1.4, color="second")]),
        K(0.14, CAT, hold=0.15, mark="ParryEnd"),
        # the stretch: hips high, chest low, paws forward
        K(0.35, S(lt=(-75, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(40, 0, 0), R=(0.3, -0.55, -0.8, 0.97),
                  L=(-0.3, -0.55, -0.8, 0.97), feet=stand(0.6)), ease="inout", label="release", hold=0.15),
        # he uncoils: springs up off the stretch, then an airborne spinning sweep, arms and legs flung out
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, 0.7, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.7, 0.3, -0.4, 0.9),
                  L=(-0.7, 0.3, -0.4, 0.9), feet=air(0.5, 0.5), air=True), ease="out"),
        K(0.3, S(lt=(-8, 0, 12), lt_p=(0, 0.9, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.95, 0.0, 0.1, 0.95),
                  L=(-0.95, 0.0, 0.1, 0.95), feet=air(0.7, 0.4), legs=STAR_AIR, air=True), spin=360,
          hit=(-0.22, 0.05),
          fx=[FX("slash", anchor="root", radius=15, arc=360, tilt=6, spin=1, width=3.0, dur=0.4, color="second",
                 particles=True, delay=-0.28),
              FX("ring", anchor="feet", radius=15, dur=1.2, width=1.6, color="second", delay=-0.1)]),
        # and lands on one hand like a cat: the circle of trail closes
        K(0.12, S(lt=(-35, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(20, 0, 0), R=(0.35, -0.9, -0.2, 0.95),
                  L=(-0.6, 0.2, 0.35, 0.85), feet=squat(1.1)), ease="in", mark="Land", hitstop=0.1,
          fx=[FX("zone", anchor="feet", radius=25, dur=2.4, runes=True, color="second"),
              FX("ring", anchor="feet", radius=25, dur=0.8, width=2.4, count=2, color="accent"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.4, sway(COIL, 8), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="main", motif="smoke")]),
    ], notes="Sits like a cat, washes a paw twice, lifts it a little when struck, stretches hips-high, uncoils in an "
             "airborne spinning sweep, lands on one hand."),
    strike=strike("circle", knock="back", power=10, radius=15),
    hold_fx=[FX("shield", anchor="root", radius=7, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=25, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Hooked on the Ox-Head
V = Move(
    tap=Clip([
        # the hook catches: he is yanked forward by the jaw, hands flying to the line at his mouth
        K(0.2, S(lt=(-25, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.12, 0.35, -0.55, 0.42),
                  L=(-0.12, 0.3, -0.6, 0.48), feet=lunge("L", 1.0)), ease="out", snap=0.2,
          fx=[FX("tether", anchor="head", dist=40, width=0.8, dur=1.6, color="second"),
              FX("burst", anchor="head", size=1.2, count=10, dur=0.5, color="accent", motif="spark")]),
        # he heaves back on the line, heels dug in
        K(0.25, S(lt=(22, 0, 0), lt_p=(0, -0.6, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.15, 0.1, -0.45, 0.35),
                  L=(-0.1, 0.05, -0.5, 0.4), feet=lunge("L", 1.4)), ease="inout", hold=0.1, tremble=2.0),
        K(0.12, S(lt=(-12, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.12, 0.3, -0.6, 0.45),
                  L=(-0.12, 0.25, -0.65, 0.5), feet=lunge("L", 1.2)), ease="out"),
        K(0.18, S(lt=(26, 0, 0), lt_p=(0, -0.65, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.15, 0.05, -0.4, 0.32),
                  L=(-0.1, 0.0, -0.45, 0.36), feet=lunge("L", 1.45)), ease="inout", hold=0.08, tremble=2.5),
        # the line snaps: arms flung apart
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.9, 0.35, -0.2, 0.95),
                 L=(-0.9, 0.35, -0.2, 0.95), feet=lunge("L", 1.2)), snap=0.2, hitstop=0.08,
          fx=[FX("burst", anchor="front", dist=10, size=1.8, count=16, dur=0.5, color="accent", motif="spark"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # he rears up tall: the colossal head rises over the field, the ground bulging where it will land
        K(0.26, S(lt=(14, 0, 0), lt_p=(0, 0.05, 0), ut=(16, 0, 0), head=(-4, 0, 0), **FANGS_UP, feet=tiptoe(0.5)),
          ease="out", label="gather", hold=0.3, tremble=1.5,
          fx=[FX("hero", shape="serpent", species="serpent", anchor="front", dist=60, size=40, strike=1.2, dur=3.2,
                 color="main", color2="second"),
              FX("cracks", anchor="front", dist=60, radius=30, dur=1.6, color="main"),
              FX("zone", anchor="front", dist=60, radius=30, dur=1.6, color="dark")]),
        # crouch, leap, arch...
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.2, 0.7, -0.5, 0.95),
                 L=(-0.2, 0.7, -0.5, 0.95), feet=squat(1.0)), ease="in", mark="SFX_Jump", label="release"),
        K(0.32, S(lt=(20, 0, 0), lt_p=(0, 1.6, 0), ut=(14, 0, 0), head=(-6, 0, 0), R=(0.15, 0.95, 0.3, 0.95),
                  L=(-0.15, 0.95, 0.3, 0.95), feet=air(0.4, 0.8), air=True), ease="out"),
        K(0.22, S(lt=(-20, 0, 0), lt_p=(0, 1.0, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.15, 0.6, -0.8, 0.95),
                  L=(-0.15, 0.6, -0.8, 0.95), feet=air(0.5, 0.5), air=True), ease="in"),
        # ...and the crash: both arms slammed down, sea spray and gold light, a ring of trail round the crater
        K(0.1, S(lt=(-50, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.2, -0.75, -0.65, 0.97),
                 L=(-0.2, -0.75, -0.65, 0.97), feet=squat(1.15)), ease="in", hitstop=0.3, hit=True,
          mark=["VFX_Impact", "Impact", "Land"],
          fx=[FX("ring", anchor="feet", radius=30, dur=1.0, width=4.0, count=3, color="main"),
              FX("ring", anchor="feet", radius=50, dur=1.2, width=3.0, color="second", delay=0.1),
              FX("burst", anchor="feet", size=8.0, count=50, dur=1.2, color="main", motif="drop"),
              FX("debris", anchor="feet", count=22, size=2.4, dur=1.4),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=1.0, dur=0.6)]),
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.4, -0.6, -0.3, 0.85),
                 L=(-0.4, -0.6, -0.3, 0.85), feet=wide(1.1)), ease="inout", hold=0.1,
          fx=[FX("zone", anchor="feet", radius=30, dur=2.6, runes=True, color="main")]),
        # he wipes his mouth with the back of his hand
        K(0.25, S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 6, 0), head=(-4, -6, 0), R=(0.35, 0.42, -0.42, 0.42),
                  L=(-0.5, -0.6, 0.0, 0.8), feet=stand(0.65)), ease="inout"),
        K(0.25, S(lt=(4, -6, 0), lt_p=(0, -0.3, 0), ut=(6, -4, 0), head=(-4, 6, 0), R=(-0.15, 0.45, -0.45, 0.42),
                  L=(-0.5, -0.6, 0.0, 0.8), feet=stand(0.65)), ease="inout", hold=0.2,
          fx=[FX("burst", anchor="head", size=1.0, count=8, dur=0.8, color="main", motif="drop")]),
    ], notes="Yanked forward by the hook, heaves back on the line twice, snaps it, rears up as the colossal head, "
             "leaps and crashes down with both arms, wipes his mouth."),
    strike=strike("circle", knock="back", power=18, radius=30, centre=30),
    motion=leap("SFX_Jump", "VFX_Impact", 30, 21),
    hold_fx=[FX("cone", anchor="front", length=45, angle=60, dur=0.4, loop=True, color="main"),
             FX("cracks", anchor="front", dist=60, radius=20, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Girdle of the World
F = Move(
    tap=Clip([
        # crouched low, one finger on the ground
        K(0.5, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, -0.85, -0.45, 0.95),
                 L=(-0.4, -0.5, -0.5, 0.6), feet=stand(0.4)), ease="inout", hold=0.2, mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.55, dur=9.0),
              FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.6, color="main", motif="drop")]),
        # he draws a circle all the way round himself with that finger
        K(1.0, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, -0.85, -0.45, 0.95),
                 L=(-0.4, -0.5, -0.5, 0.6), feet=stand(0.4)), spin=360, ease="inout",
          fx=[FX("ring", anchor="feet", radius=12, dur=1.2, width=1.4, color="main", delay=-0.8),
              FX("field", anchor="feet", radius=120, dur=6.0, color="main", delay=-0.4)]),
        # he rises making a great ring of his arms overhead: a 120-stud ring of teal rises with him
        K(0.6, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.3, 0.9, 0.1, 0.72),
                 L=(-0.3, 0.9, 0.1, 0.72), feet=tiptoe(0.55)), ease="inout", hold=0.3, tremble=0.8,
          fx=[FX("ring", anchor="feet", radius=120, dur=1.2, width=6.0, count=2, air=True, color="main"),
              FX("rays", anchor="feet", radius=60, count=8, height=160, dur=2.0, color="second")]),
        # he hugs himself tight, coiled...
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-10, 0, 0), **SELF_HUG,
                 feet=squat(0.9)), ease="in", label="gather", hold=0.25, tremble=2.0,
          fx=[FX("charge", anchor="root", size=5.0, dur=0.6, color="main")]),
        # ...and bursts into the serpent that girdles the world
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.9, 0), ut=(16, 0, 0), head=(-10, 0, 0), R=(0.8, 0.6, -0.1, 0.95),
                  L=(-0.8, 0.6, -0.1, 0.95), feet=air(0.5, 0.4), air=True), snap=0.15, hitstop=0.2, hit=True,
          mark=["ModelSwap", "VFX_Transform", "VFX_Form"], label="release",
          fx=[FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=120, strike=0.3, dur=5.5,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=120, dur=1.2, width=6.0, count=3, color="second"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("shake", intensity=1.0, dur=0.7)]),
        K(0.22, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.6, 0.0, -0.6, 0.9), rw=(60, 0, 0),
                  L=(-0.6, -0.2, -0.3, 0.8), feet=wide(1.15)), ease="in", mark="Land"),
        # the head strikes...
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.08, -0.2, -1, 0.97),
                 rw=(60, 0, 0), L=(-0.5, -0.3, 0.3, 0.8), feet=lunge("L", 1.6)), snap=0.2, hitstop=0.18, hit=True,
          fx=[FX("pillar", anchor="front", dist=40, radius=12, height=140, dur=0.9, sky=True, color="main"),
              FX("burst", anchor="front", dist=40, size=5.0, count=34, dur=0.9, color="main", motif="drop"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # ...the tail sweeps: wound to the right, swung round to the left
        K(0.25, S(lt=(-10, -55, 0), lt_p=(0, -0.6, 0), ut=(-4, -25, 0), R=turned(-80, (0.85, -0.15, 0.3, 0.9)),
                  L=turned(-80, (-0.2, -0.2, -0.85, 0.85)), feet=wide(1.2)), ease="inout"),
        K(0.12, S(lt=(-14, 55, 0), lt_p=(0, -0.7, 0), ut=(-6, 25, 0), R=turned(80, (0.3, -0.1, -0.9, 0.95)),
                  L=turned(80, (-0.85, -0.1, -0.2, 0.95)), feet=wide(1.25)), snap=0.18, hitstop=0.16, hit=True,
          fx=[FX("slash", anchor="root", radius=40, arc=260, tilt=4, spin=1, width=5.0, dur=0.55, color="second",
                 particles=True),
              FX("burst", anchor="root", size=4.0, count=30, dur=0.9, color="main", motif="drop"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # the ring tightens: two squeezes of a huge barrel held in his arms...
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.65, 0.05, -0.65, 0.92),
                  L=(-0.65, 0.05, -0.65, 0.92), feet=wide(1.1)), ease="inout",
          fx=[FX("ring", anchor="feet", radius=105, dur=0.9, width=4.0, color="main")]),
        K(0.22, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.42, 0.05, -0.75, 0.75),
                  L=(-0.42, 0.05, -0.75, 0.75), feet=wide(1.1)), ease="in", tremble=1.6, hold=0.1,
          fx=[FX("ring", anchor="feet", radius=90, dur=0.9, width=4.0, color="main")]),
        K(0.25, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.6, 0.05, -0.65, 0.9),
                  L=(-0.6, 0.05, -0.65, 0.9), feet=wide(1.1)), ease="inout"),
        # ...and the crush: arms clamped tight, venom raining from the sky
        K(0.12, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-10, 0, 0), head=(-6, 0, 0), **SELF_HUG,
                  feet=wide(1.15)), ease="in", hitstop=0.3, hit=True, tremble=2.0,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd"],
          fx=[FX("ring", anchor="feet", radius=75, dur=1.0, width=5.0, count=3, color="main"),
              FX("meteor", anchor="front", dist=30, radius=48, count=15, size=3.0, dur=1.2, color="accent"),
              FX("burst", anchor="root", size=7.0, count=50, dur=1.2, color="main", motif="drop"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # the coiled hood, held
        K(0.6, sway(S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-2, 0, 0), R=(0.2, 0.6, -0.65, 0.8),
                      rw=(60, 0, 0), L=(0.3, -0.25, -0.5, 0.45), feet=stand(0.6)), 9), ease="inout", hold=0.9,
          fx=[FX("aura", anchor="root", size=2.4, dur=3.0, color="main"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="drop")]),
    ], notes="Crouched, he draws a circle round himself, rises making a ring of his arms, hugs himself and bursts "
             "into the serpent: head strike, tail sweep, two squeezes, the crush, the coiled hood held."),
    strike=strike("circle", knock="back", power=15, at="VFX_Transform", radius=120),
    hold_fx=[FX("field", anchor="feet", radius=80, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Risen at the World's End
AWAKEN = Clip([
    # curled on the sea floor, arms round the knees
    K(0.6, S(lt=(-45, 0, 0), lt_p=(0, -1.15, 0), ut=(-10, 0, 0), head=(-30, 0, 0), R=(-0.1, -0.6, -0.6, 0.5),
             L=(0.1, -0.6, -0.6, 0.5), feet=squat(0.6)), ease="inout", hold=0.6,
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
      fx=[FX("charge", anchor="root", size=4.0, dur=0.9, color="main")]),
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
      ease="inout", hold=0.3, fx=[FX("charge", anchor="head", size=2.4, dur=0.7, color="main")]),
    # ...and he blows venom across the whole sky, turning right to left
    K(1.2, S(lt=(-4, 40, 0), lt_p=(0, -0.35, 0), ut=(-6, 20, 0), head=(4, 45, 0),
             R=turned(60, (-0.05, 0.45, -0.55, 0.36)), L=turned(60, (0.05, 0.45, -0.55, 0.36)), feet=wide(0.9)),
      ease="linear",
      fx=[FX("cone", anchor="head", length=60, angle=60, dur=1.4, color="main", delay=-1.1),
          FX("meteor", anchor="front", dist=30, radius=48, count=15, size=3.0, dur=1.6, color="main", delay=-0.6),
          FX("burst", anchor="head", size=3.0, count=30, dur=1.4, color="accent", motif="drop", delay=-1.0)]),
    # the coiled hood, held: one arm round his waist, the other raised as the striking head
    K(0.5, sway(S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-2, 0, 0), R=(0.2, 0.6, -0.65, 0.8),
                  rw=(60, 0, 0), L=(0.3, -0.25, -0.5, 0.45), feet=stand(0.6)), 9), ease="inout", hold=0.9,
      fx=[FX("ring", anchor="feet", radius=16, dur=0.8, width=1.6, color="accent")]),
], notes="Curled on the sea floor, a wave up the spine, arms unfold into a hood, the hood flares as he changes, he "
         "blows venom across the whole sky, and holds the coiled hood.")

KIT = Kit("The World Serpent", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
