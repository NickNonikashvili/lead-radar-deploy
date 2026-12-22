"""Icarus (Fable, unarmed; his arms are his wax wings): Wax and Sun.

v5: Heat (0-100) shows on his wings; the moves are re-cut so the launch, the flick, the vent, the sunbeam and the
halo land on the design's own beats, and the airborne half of his kit (the air M1, Z's wing-burst, the Meltdown
crash) gets its own clips.
  M1   four wing cuts: a banking airplane cut with both wings out and one leg trailing, a one-footed pirouette
       that whips the left wing out, a double-wing scissor across the front, and a hard downstroke of both wings that
       lifts him off the ground (the buffet is the hit). Airborne (extras): three spinning feather-blade slashes and
       a downward wing-slap that spikes.
  Z    Leap from the Cretan Cliff: wings spread on his toes, a deep crouch with the wings cocked, springs straight up
       arms first, corkscrews two turns in hot wind and flares his wings open at the top (stage 1) | tail: he hangs
       there gliding. Air (variant): wings swept back, a 35-stud wing-burst toward his aim, flared to brake.
  X    Wax Softened by His Thumb: kneels kneading the wax, presses his thumb in, springs up onto one leg and flicks
       it high, balances like a plane and pumps a fist at the splat (stage 1) | tail: dusts off his hands.
  C    Neither Sea Nor Sun: hugs himself, shaking with heat, bursts open in a star jump that blows a ring of steam
       20 studs out, lands (stage 1) | tail: shakes the loose feathers off and catches his breath.
  V    Drawn to the Open Sky: reaches for the sun, crouches, corkscrews up as the gold marker glows below, a cross in
       the sky with his head back, palms thrust down: the pillar of sunlight (stage 1) | recast: Higher Still, two
       big wingbeats up and a second thrust | tail: drifts down, wings out.
  F    The Wax Gives Way: arms raised in a V as the sun halo flares (1 s), a spinning climb shedding molten drips
       and a fist to the sky: the glory phase begins (stage 1) | recast: Let Go, the wings come apart, a comet dive
       and the superhero crash | tail: kneels looking at his bare arms.
  Awaken  The Boy Who Touched the Sun: kneels as his arms are fitted with wings, seals each one, a single slow
       giant wingbeat lifts him, he reaches up and touches the sun (the change), a backflip to show off, and glides
       down ready.
  Extras  AirSlash1-3 and AirSpike (the airborne M1), Meltdown (the wax melts at 100 Heat: a flailing fall and
       crash).
"""
import numpy as _np
import powers_v4_lib as _V  # noqa: F401
from core_lib import euler as _euler
from powers_v4_lib import *  # noqa: F401,F403


def _pitched(spec, deg):
    """The spec pitched `deg` about the body's x axis by hand (the library's own flip leaves its pitch offset on for
    the rest of the clip, so every later pose is forced airborne and tucked; see the report)."""
    Rm = _euler((deg, 0, 0))
    out = dict(spec)
    lt = spec.get("lt", (0, 0, 0))
    out["lt"] = (lt[0] + deg, lt[1], lt[2])
    for k in ("R", "L", "aim"):
        v = spec.get(k)
        if v:
            w = Rm @ _np.array(v[:3], float)
            out[k] = (float(w[0]), float(w[1]), float(w[2])) + tuple(v[3:])
    return out


WINGS = dict(R=(0.95, 0.25, 0.05, 1), L=(-0.95, 0.25, 0.05, 1))            # wings spread wide
WINGS_UP = dict(R=(0.7, 0.75, 0.1, 1), L=(-0.7, 0.75, 0.1, 1))
WINGS_DOWN = dict(R=(0.75, -0.65, 0.12, 1), L=(-0.75, -0.65, 0.12, 1))
POINTED = {"RightUpperLeg": (4, 0, 3), "RightLowerLeg": (-6, 0, 0), "LeftUpperLeg": (4, 0, -3),
           "LeftLowerLeg": (-6, 0, 0)}                                     # legs straight together, toes pointed
ARABESQUE = {"RightUpperLeg": (-42, 0, 0), "RightLowerLeg": (-15, 0, 0)}   # the right leg trailing behind
HOVER = S(lt=(-4, 0, 0), lt_p=(0, 1.6, 0), ut=(0, 0, 0), head=(4, 0, 0), legs=POINTED, air=True, **WINGS)


def _feathers(anchor="root", size=2.0, count=16, dur=1.2, dist=None, delay=None):
    kw = dict(anchor=anchor, size=size, count=count, dur=dur, color="second", motif="feather")
    if dist is not None:
        kw["dist"] = dist
    if delay is not None:
        kw["delay"] = delay
    return FX("burst", **kw)


# =========================================================================================== M1: wing cuts
M1 = [
    # 1. a banking airplane cut: both wings out, the right leg trailing, the right wing's edge sweeps forward
    Clip([
        K(0.13, S(lt=(-6, -20, 8), lt_p=(0, -0.15, 0), ut=(-4, -20, 6), R=(0.9, 0.1, 0.4, 1), L=(-0.9, 0.1, -0.4, 1),
                  feet=one_leg("L"), legs=ARABESQUE), ease="inout"),
        K(0.08, S(lt=(-20, 20, -10), lt_p=(0, -0.4, 0), ut=(-6, 24, -8), R=(0.3, 0.0, -0.95, 1),
                  L=(-0.85, 0.1, 0.5, 1), feet=one_leg("L"), legs=ARABESQUE), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=190, tilt=-10, spin=1, width=1.2, dur=0.24, color="main",
                 particles=True),
              _feathers("front", 1.2, 10, 0.5, dist=4)]),
        K(0.2, S(lt=(-14, 18, -6), lt_p=(0, -0.35, 0), ut=(-4, 20, -4), R=(0.35, 0.0, -0.9, 0.95),
                 L=(-0.85, 0.05, 0.45, 0.95), feet=one_leg("L"), legs=ARABESQUE), hold=0.08),
        # the trailing leg is drawn in under him before he settles into the lunge
        K(0.08, S(lt=(-10, 14, -2), lt_p=(0, -0.38, 0), ut=(-3, 15, -2), R=(0.5, -0.15, -0.65, 0.92),
                  L=(-0.75, -0.1, 0.35, 0.92), feet=one_leg("L"),
                  legs={"RightUpperLeg": (-22, 0, 0), "RightLowerLeg": (-80, 0, 0)}), ease="inout"),
        K(0.12, S(lt=(-8, 10, 0), lt_p=(0, -0.45, 0), ut=(-2, 10, 0), R=(0.6, -0.3, -0.4, 0.9), L=(-0.6, -0.3, 0.2, 0.9),
                  feet=lunge("L", 1.2)), ease="inout"),
    ], notes="Both wings out, banking on one leg with the other trailing: the right wing's edge cuts forward."),
    # 2. a pirouette on one foot, the left knee drawn up: the left wing whips out on the turn and cuts
    Clip([
        K(0.12, S(lt=(-10, -20, 0), lt_p=(0, -0.6, 0), ut=(-6, -16, 0), L=(0.45, 0.0, -0.45, 0.55),
                  R=(0.75, 0.2, 0.4, 0.95), feet=wide(0.9))),
        K(0.24, S(lt=(4, 10, 0), lt_p=(0, -0.05, 0), ut=(6, 14, 0), head=(-6, 0, 0), L=(-0.9, 0.45, -0.25, 1),
                  R=(0.45, 0.05, -0.45, 0.55), feet=one_leg("R"), legs=knee_lift("L", 75, -95)), spin=360,
          hitstop=0.07, hit=(-0.08, 0.05), mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=300, tilt=24, spin=1, width=1.2, dur=0.28, color="main",
                 particles=True, delay=-0.2),
              _feathers("root", 1.6, 14, 0.6)]),
        K(0.2, S(lt=(-6, 8, 0), lt_p=(0, -0.45, 0), ut=(-2, 10, 0), L=(-0.85, 0.35, -0.3, 0.95),
                 R=(0.5, -0.1, -0.4, 0.6), feet=wide(0.95)), ease="in", hold=0.1),
    ], notes="A pirouette on one foot with the knee drawn up: the left wing whips out on the turn and cuts."),
    # 3. a double-wing scissor: both wings thrown back, then swept forward crossing in front
    Clip([
        K(0.13, S(lt=(8, 0, 0), lt_p=(0, -0.4, 0), ut=(12, 0, 0), head=(-8, 0, 0), R=(0.85, 0.2, 0.35, 1),
                  L=(-0.85, 0.2, 0.35, 1), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(-0.35, 0.15, -0.95, 1),
                  L=(0.35, -0.05, -0.95, 1), feet=lunge("L", 1.4)), snap=0.2, hitstop=0.07, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=20, spin=1, width=1.2, dur=0.24, color="main"),
              FX("slash", anchor="root", radius=9, arc=160, tilt=-20, spin=-1, width=1.2, dur=0.24, color="second"),
              _feathers("front", 1.6, 14, 0.5, dist=3)]),
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(-0.3, 0.12, -0.9, 0.95),
                 L=(0.3, -0.05, -0.9, 0.95), feet=lunge("L", 1.35)), hold=0.08),
        K(0.14, S(lt=(-8, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), R=(0.3, -0.55, -0.6, 0.9), L=(-0.3, -0.55, -0.6, 0.9),
                  feet=lunge("L", 1.2)), ease="inout"),
    ], notes="Both wings thrown back, then scissored forward across the front."),
    # 4. a hard downstroke of both wings that lifts him off the ground: the buffet is the hit
    Clip([
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(-6, 0, 0), feet=squat(0.85), **WINGS_UP),
          ease="inout", tremble=0.8, hold=0.04),
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, 1.3, 0), ut=(8, 0, 0), head=(-8, 0, 0), feet=air(0.4, 0.6), air=True,
                 **WINGS_DOWN), snap=0.15, hitstop=0.1, hit=True, sfx=["icarus/wingbeat"],
          fx=[FX("ring", anchor="feet", radius=9, width=1.4, dur=0.45, color="second"),
              FX("cone", anchor="front", length=10, angle=70, dur=0.4, color="main"),
              _feathers("root", 2.2, 22, 0.8),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.22, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), R=(0.8, -0.2, 0.1, 0.95), L=(-0.8, -0.2, 0.1, 0.95),
                  feet=wide(0.95)), ease="in", hold=0.16),
    ], notes="Wings raised in a crouch, then one hard downstroke that lifts him off the ground and buffets."),
]

# =========================================================================================== Z: the Cretan cliff
# Stage 1 (lock 1.2 s): wings spread on his toes and a deep crouch with a ring of dust (the warning), the spring
# at 0.47 s carries everyone within 12 studs up with him, a two-turn corkscrew and the wings flared open at the top.
# Tail: he hangs there gliding. Cast in the air, the Air variant: a 35-stud wing-burst toward his aim.
Z_GROUND = Clip([
    # on his toes, wings spread, looking down off the cliff edge
    K(0.12, S(lt=(-10, 0, 0), lt_p=(0, 0.0, 0), ut=(-4, 0, 0), head=(16, 0, 0), feet=tiptoe(0.55), **WINGS),
      ease="inout", sfx=["icarus/takeoff_gust"],
      fx=[_feathers("root", 2.0, 14, 1.4),
          FX("ring", anchor="feet", radius=12, width=1.2, dur=0.6, color="accent")]),
    # a deep crouch, wings cocked up behind him: the dust ring marks the 12 studs
    K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.6, 0.45, 0.65, 1),
              L=(-0.6, 0.45, 0.65, 1), feet=squat(0.85)), ease="inout", label="gather", hold=0.06, tremble=1.4,
      fx=[FX("charge", anchor="feet", size=3.0, dur=0.4, color="main"),
          FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="dust")]),
    # he springs straight up, arms first: the hot wind carries everyone close up with him
    K(0.08, S(lt=(4, 0, 0), lt_p=(0, 2.2, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.15, 1, 0.05, 1),
              L=(-0.15, 1, 0.05, 1), legs=POINTED, air=True), snap=0.15, tier="Heavy", hit=True,
      mark="VFX_Rise", label="release",
      fx=[FX("cyclone", anchor="root", radius=12, height=16, dur=1.0, color="main"),
          FX("ring", anchor="feet", radius=12, width=2.2, dur=0.6, color="main"),
          FX("burst", anchor="feet", size=3.0, count=24, dur=0.8, color="accent", motif="spark"),
          _feathers("feet", 3.0, 24, 1.4),
          FX("shake", intensity=0.5, dur=0.3)]),
    # a corkscrew, two turns up through the hot wind
    K(0.38, S(lt=(4, 0, 0), lt_p=(0, 3.6, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.12, 1, 0.05, 1),
              L=(-0.12, 1, 0.05, 1), legs=POINTED, air=True), ease="out", spin=720,
      fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
          FX("cyclone", anchor="root", radius=8, height=14, dur=0.8, color="second")]),
    # the wax wings flare open with a gull's cry
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, 3.9, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.9, 0.45, 0.1, 1),
              L=(-0.9, 0.45, 0.1, 1), legs=STAR_AIR, air=True), snap=0.15, hold=0.14, tremble=0.8,
      mark="VFX_Flare", sfx=["icarus/gull_cry"],
      fx=[FX("hero", shape="wings", anchor="root", size=16, strike=0.2, dur=2.6, color="main", color2="second"),
          FX("flash", intensity=0.3, dur=0.15, color="core"),
          _feathers("root", 4.0, 34, 1.8)]),
    Tail("He hangs at the top of the climb, gliding with his wings tilting."),
    # gliding, the wings tilting
    K(0.45, S(lt=(-6, 0, -10), lt_p=(0, 2.4, 0), ut=(-2, 0, -6), head=(6, 0, 0), R=(0.95, 0.05, 0.1, 1),
              L=(-0.95, 0.4, 0.1, 1), legs=POINTED, air=True), ease="inout",
      fx=[_feathers("root", 3.0, 18, 2.0)]),
    K(0.4, S(lt=(-6, 0, 10), lt_p=(0, 1.8, 0), ut=(-2, 0, 6), head=(6, 0, 0), R=(0.95, 0.4, 0.1, 1),
             L=(-0.95, 0.05, 0.1, 1), legs=POINTED, air=True), ease="inout", hold=0.3),
], notes="Ground: wings spread, a crouch, springs up arms first carrying them up, corkscrews, flares open (stage 1, "
         "1.2 s); tail: glides.")

Z_AIR = Clip([
    # in the air: wings swept up and back, coiled for the burst
    K(0.12, S(lt=(10, 0, 0), lt_p=(0, 1.8, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.55, 0.55, 0.6, 1),
              L=(-0.55, 0.55, 0.6, 1), legs=TUCK, air=True), ease="out", hold=0.04, label="gather",
      sfx=["icarus/wingbeat"],
      fx=[FX("charge", anchor="root", size=2.4, dur=0.3, color="main"),
          _feathers("root", 1.8, 12, 0.8)]),
    # the burst: flat out along his aim, wings swept back, buffeting everyone he passes
    K(0.08, S(lt=(-60, 0, 0), lt_p=(0, 1.6, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.45, -0.25, 0.85, 1),
              L=(-0.45, -0.25, 0.85, 1), legs=DIVE_AIR, air=True), snap=0.15, hitstop=0.1, hit=(0.0, 0.32),
      mark="VFX_Burst", label="release",
      fx=[FX("trail", anchor="root", dur=0.6, width=4.0, afterimages=5, color="main"),
          FX("cone", anchor="front", length=35, angle=30, dur=0.5, color="main"),
          _feathers("root", 3.0, 26, 1.2),
          FX("shake", intensity=0.4, dur=0.25)]),
    K(0.22, S(lt=(-66, 0, 0), lt_p=(0, 1.5, 0), ut=(-8, 0, 0), head=(32, 0, 0), R=(0.4, -0.3, 0.85, 1),
              L=(-0.4, -0.3, 0.85, 1), legs=DIVE_AIR, air=True), ease="linear",
      fx=[FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="main", motif="ember")]),
    # wings flared forward to brake
    K(0.16, S(lt=(14, 0, 0), lt_p=(0, 1.9, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.9, 0.35, -0.3, 1),
              L=(-0.9, 0.35, -0.3, 1), legs=STAR_AIR, air=True), ease="out", hold=0.1, mark="VFX_Brake",
      fx=[FX("ring", anchor="root", radius=8, width=1.4, dur=0.5, air=True, color="second"),
          _feathers("root", 2.6, 20, 1.4)]),
    Tail("He hovers, wings beating slowly, feathers drifting off the burst."),
    K(0.3, HOVER, ease="inout",
      fx=[_feathers("root", 2.4, 14, 1.6)]),
    K(0.3, tweak(HOVER, lt_p=(0, 1.8, 0), **WINGS_UP), ease="inout"),
    K(0.3, HOVER, ease="inout", hold=0.2),
], notes="Air: wings swept back, a 35-stud wing-burst toward his aim that buffets everyone it passes, flared to "
         "brake (lock 0.8 s); tail: hovering.")

Z = Move(
    tap=Z_GROUND,
    variants={"Air": Move(tap=Z_AIR, strike=strike("line", knock="back", power=10, reach=35, width=10),
                          motion=dash("VFX_Burst", "VFX_Brake", 35))},
    selector="airborne", tap_variant="Ground",
    strike=strike("circle", knock="up", power=15, radius=12, centre=0),
    motion=rise("VFX_Rise", "VFX_Flare", 45, hold=1.0),
    # the hold: a 0.8 s crouch, then he rockets 90 studs up and the takeoff gust hits an 18-stud ring (+25 Heat)
    release_strike=strike("circle", knock="up", power=15, radius=18, centre=0),
    release_motion=rise("VFX_Rise", "VFX_Flare", 90, hold=1.0),
    hold_fx=[FX("ring", anchor="feet", radius=12, width=1.0, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="feet", size=2.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: the wax
# Stage 1 (lock 1.3 s): kneading on one knee, the thumb pressed in (the wax glows), up onto one leg, the flick at
# 0.75 s (the lobbed drop whistles: the warning), balanced like a plane, and the fist pump on the splat at 1.28 s.
# Tail: he dusts off his hands.
X = Move(
    tap=Clip([
        # kneeling, kneading the wax between his palms
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -1.1, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(-0.1, -0.5, -0.5, 0.48),
                  L=(0.1, -0.45, -0.5, 0.48), rw=(0, 0, -40), lw=(0, 0, 40), feet=kneel("L")), ease="inout",
          sfx=["icarus/wax_knead"],
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.5, color="main"),
              FX("burst", anchor="hands", size=1.2, count=8, dur=0.6, color="main", motif="drop")]),
        # the thumb pressed in: the wax glows
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -1.15, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.0, -0.45, -0.5, 0.45),
                  rw=(-50, 0, 0), L=(0.05, -0.6, -0.45, 0.48), lw=(40, 0, 0), feet=kneel("L")), label="gather",
          hold=0.1, tremble=1.2,
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, color="main")]),
        # up onto one leg, the arm cocked back
        K(0.16, S(lt=(10, -24, 0), lt_p=(0, -0.1, 0), ut=(8, -18, 0), head=(-6, 10, 0), R=(0.55, 0.3, 0.6, 0.9),
                  rw=(30, 0, 0), L=(-0.6, 0.35, -0.6, 0.9), feet=one_leg("L"), legs=knee_lift("R", 70, -80)),
          ease="out"),
        # the flick: it arcs high and away, whistling
        K(0.06, S(lt=(-10, 18, 0), lt_p=(0, -0.15, 0), ut=(-6, 18, 0), head=(-10, 0, 0), R=(0.2, 0.5, -0.85, 1),
                  rw=(-60, 0, 0), L=(-0.7, 0.0, 0.5, 0.9), feet=one_leg("L"), legs=knee_lift("R", 50, -60)),
          snap=0.2, mark="Release", label="release", sfx=["icarus/wax_flick"],
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=65, speed=120, lob=True, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.5, color="main", motif="drop")]),
        # balanced like a plane on one leg, watching it fall
        K(0.24, S(lt=(-16, 10, 0), lt_p=(0, -0.2, 0), ut=(-6, 8, 0), head=(14, 0, 0), feet=one_leg("L"),
                  legs=knee_lift("R", 55, -70), **WINGS), ease="out", hold=0.12),
        # SPLAT: a fist pumped down as it seals round their feet
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.35, -0.3, -0.35, 0.5),
                 L=(-0.5, -0.6, 0.1, 0.8), feet=wide(0.9)), snap=0.15, tier="Heavy", hit=True,
          sfx=["icarus/wax_splat"],
          fx=[FX("burst", anchor="front", dist=65, size=4.0, count=30, dur=1.0, color="main", motif="drop"),
              FX("ring", anchor="front", dist=65, radius=12, width=1.8, dur=0.6, color="main"),
              FX("cracks", anchor="front", dist=65, radius=12, dur=2.0, color="main")]),
        Tail("He dusts off his hands while the golden crust cracks as it sets."),
        K(0.16, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(-0.05, -0.3, -0.5, 0.5),
                  L=(0.1, -0.4, -0.45, 0.5), rw=(0, 0, -30), lw=(0, 0, 30), feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(-0.1, -0.45, -0.45, 0.5),
                  L=(0.05, -0.25, -0.55, 0.5), rw=(0, 0, -30), lw=(0, 0, 30), feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(-0.05, -0.3, -0.5, 0.5),
                  L=(0.1, -0.4, -0.45, 0.5), rw=(0, 0, -30), lw=(0, 0, 30), feet=stand(0.6)), ease="inout",
          hold=0.3, fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.8, color="main", motif="drop")]),
    ], notes="Kneads the wax, presses his thumb in, flicks it 65 studs at 0.75 s, balances, a fist pump on the splat "
             "(stage 1, 1.3 s); tail: dusts off his hands."),
    strike=strike("circle", knock="none", power=4, radius=4, centre=65, hot_radius=12, root=1.0, hot_root=1.5),
    # the hold: a big glob dropped straight below him, a 16-stud splash, root 1.2 s, Sealed dashes 50% shorter
    release_strike=strike("circle", knock="none", power=4, radius=16, centre=0, below=True, root=1.2, dash_cut=0.5),
    hold_fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="drop")],
)

# =========================================================================================== C: neither sea nor sun
# Stage 1 (lock 1.1 s): hugging himself, glowing and shaking (the kettle shriek is the warning), the star jump at
# 0.65 s blows the steam ring 20 studs out, he lands. Tail: shakes off the loose feathers and catches his breath.
_HUG = dict(R=(-0.45, 0.0, -0.35, 0.45), L=(0.45, 0.05, -0.35, 0.45))

# the hold, Skim the sea: out of the hug he dives flat over the ground and races 50 studs low, wingtips dipping to
# cut a wake of spray on either side (everyone he passes is hit and slowed), then pulls up and touches down running
# while the steam rolls off him (cooled 80 Heat).
_SKIM = dict(lt=(-82, 0, 0), lt_p=(0, 0.95, 0), ut=(-4, 0, 0), head=(32, 0, 0), legs=POINTED, air=True)
C_SKIM = Clip([
    # out of the hug: a dive forward, wings swept back
    K(0.1, S(lt=(-45, 0, 0), lt_p=(0, 0.6, 0), ut=(-8, 0, 0), head=(24, 0, 0), R=(0.5, -0.1, 0.85, 1),
             L=(-0.5, -0.1, 0.85, 1), legs=DIVE_AIR, air=True), ease="out", mark="VFX_Skim",
      sfx=["icarus/wingbeat"],
      fx=[FX("burst", anchor="feet", size=3.0, count=20, dur=0.8, color="second", motif="smoke"),
          FX("ring", anchor="feet", radius=6, width=1.0, dur=0.4, color="second"),
          _feathers("root", 2.0, 12, 1.0)]),
    # flat over the water, wings straight out, the right wingtip dipped into the spray
    K(0.1, S(R=(0.92, -0.35, 0.15, 1), L=(-0.92, 0.05, 0.15, 1), **_SKIM), ease="out", hitstop=0.06, tier="Medium",
      hit=(0.0, 0.5), sfx=["icarus/sea_splash"],
      fx=[FX("trail", anchor="root", dur=0.8, width=4.0, afterimages=4, color="second"),
          FX("burst", anchor="hand_r", size=2.4, count=22, dur=0.7, color="second", motif="drop"),
          FX("cone", anchor="front", length=50, angle=12, dur=0.6, color="second")]),
    # banked the other way: the left wingtip cuts the water
    K(0.2, S(R=(0.92, 0.05, 0.15, 1), L=(-0.92, -0.35, 0.15, 1), **dict(_SKIM, lt_p=(0, 0.9, 0))), ease="linear",
      sfx=[SFX("icarus/sea_splash", delay=0.05)],
      fx=[FX("burst", anchor="hand_l", size=2.4, count=22, dur=0.7, color="second", motif="drop"),
          FX("burst", anchor="root", size=2.0, count=12, dur=0.8, color="second", motif="smoke")]),
    # level again, the wings easing back: the end of the run
    K(0.2, S(R=(0.85, -0.15, 0.45, 1), L=(-0.85, -0.15, 0.45, 1), **dict(_SKIM, lt=(-78, 0, 0))), ease="linear",
      mark="VFX_SkimEnd",
      fx=[FX("burst", anchor="root", size=3.4, count=26, dur=1.2, color="second", motif="smoke")]),
    # pulled up, the wings swept high behind him
    K(0.16, S(lt=(-10, 0, 0), lt_p=(0, 1.3, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.6, 0.7, 0.4, 1),
              L=(-0.6, 0.7, 0.4, 1), legs=POINTED, air=True), ease="out", sfx=["icarus/wingbeat"],
      fx=[_feathers("root", 2.0, 14, 1.2)]),
    # touching down at a run, wings low behind
    K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.7, -0.5, 0.45, 1),
              L=(-0.7, -0.5, 0.45, 1), feet=lunge("R", 1.3)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=6, width=1.0, dur=0.5, color="second"),
          FX("burst", anchor="feet", size=2.4, count=18, dur=0.8, color="second", motif="drop")]),
    Tail("Steam rolls off him as he straightens, cooled, and shakes the sea water from his wings."),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(12, 0, 0), R=(0.8, -0.5, 0.2, 0.95),
             L=(-0.8, -0.5, 0.2, 0.95), feet=stand(0.65)), ease="inout",
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="smoke")]),
    K(0.14, S(lt=(2, 0, 6), lt_p=(0, -0.2, 0), ut=(4, 0, 6), head=(6, 0, -8), R=(0.85, -0.15, 0.2, 1),
              L=(-0.8, -0.55, 0.2, 0.95), rw=(0, 0, 30), feet=stand(0.65)), ease="inout",
      fx=[FX("burst", anchor="hand_r", size=1.6, count=12, dur=0.6, color="second", motif="drop")]),
    K(0.14, S(lt=(2, 0, -6), lt_p=(0, -0.2, 0), ut=(4, 0, -6), head=(6, 0, 8), R=(0.8, -0.55, 0.2, 0.95),
              L=(-0.85, -0.15, 0.2, 1), lw=(0, 0, -30), feet=stand(0.65)), ease="inout",
      fx=[FX("burst", anchor="hand_l", size=1.6, count=12, dur=0.6, color="second", motif="drop")]),
    K(0.3, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(2, 0, 0), R=(0.4, -0.9, 0.1, 0.95),
             L=(-0.4, -0.9, 0.1, 0.95), feet=stand(0.6)), ease="inout", hold=0.35),
], notes="Hold, Skim the sea: a dive out of the hug, flat over the water for 50 studs with the wingtips cutting "
         "spray left and right, pulled up to touch down running; tail: steam rolls off him, he shakes his wings.")

C = Move(
    tap=Clip([
        # hugging himself, hot
        K(0.22, S(lt=(-12, 0, 0), lt_p=(0, -0.55, 0), ut=(-14, 0, 0), head=(-10, 0, 0), feet=stand(0.6), **_HUG),
          ease="inout", sfx=["icarus/kettle"],
          fx=[FX("aura", anchor="root", size=1.6, dur=0.8, color="main"),
              FX("burst", anchor="root", size=1.6, count=10, dur=0.8, color="second", motif="smoke")]),
        # squeezing tighter, shaking
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, -0.9, 0), ut=(-20, 0, 0), head=(-14, 0, 0), feet=squat(0.75), **_HUG),
          label="gather", hold=0.14, tremble=2.2,
          fx=[FX("charge", anchor="root", size=3.0, dur=0.4, color="main"),
              FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="second", motif="smoke")]),
        # bursting open in a star jump: a ring of steam blows out
        K(0.08, S(lt=(8, 0, 0), lt_p=(0, 1.4, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.8, 0.6, 0.0, 1),
                  L=(-0.8, 0.6, 0.0, 1), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.12, hit=True, mark="VFX_Vent",
          label="release", sfx=["icarus/steam_vent"],
          fx=[FX("ring", anchor="root", radius=20, width=3.0, count=2, dur=0.7, color="second"),
              FX("burst", anchor="root", size=6.0, count=44, dur=1.4, color="second", motif="smoke"),
              _feathers("root", 3.0, 24, 1.4),
              FX("flash", intensity=0.3, dur=0.12, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.85, 0.55, 0.0, 1),
                 L=(-0.85, 0.55, 0.0, 1), legs=STAR_AIR, air=True), ease="out", hold=0.08,
          fx=[FX("burst", anchor="root", size=5.0, count=30, dur=1.6, color="second", motif="smoke")]),
        # lands
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), R=(0.8, -0.3, 0.0, 0.95), L=(-0.8, -0.3, 0.0, 0.95),
                  feet=wide(0.95)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=6, width=1.0, dur=0.5, color="second")]),
        Tail("He shakes off the loose feathers and catches his breath, hands on his knees, steam curling off him."),
        # shakes off loose feathers
        K(0.12, S(lt=(-4, 0, 10), lt_p=(0, -0.4, 0), ut=(-2, 0, 8), head=(0, 0, -14), R=(0.85, -0.2, 0.1, 0.95),
                  L=(-0.85, -0.45, 0.1, 0.95), rw=(0, 0, 30), lw=(0, 0, 30), feet=stand(0.7)), ease="inout",
          fx=[_feathers("root", 2.0, 14, 1.4)]),
        K(0.12, S(lt=(-4, 0, -10), lt_p=(0, -0.4, 0), ut=(-2, 0, -8), head=(0, 0, 14), R=(0.85, -0.45, 0.1, 0.95),
                  L=(-0.85, -0.2, 0.1, 0.95), rw=(0, 0, -30), lw=(0, 0, -30), feet=stand(0.7)), ease="inout"),
        K(0.12, S(lt=(-4, 0, 10), lt_p=(0, -0.4, 0), ut=(-2, 0, 8), head=(0, 0, -14), R=(0.85, -0.2, 0.1, 0.95),
                  L=(-0.85, -0.45, 0.1, 0.95), rw=(0, 0, 30), lw=(0, 0, 30), feet=stand(0.7)), ease="inout"),
        # hands on his knees, catching his breath
        K(0.35, S(lt=(-26, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.35, -0.7, -0.4, 0.75),
                  L=(-0.35, -0.7, -0.4, 0.75), feet=wide(0.85)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=16, dur=1.8, color="second", motif="smoke")]),
    ], notes="Hugs himself shaking with heat, bursts open in a star jump (a ring of steam at 0.65 s), lands (stage 1, "
             "1.1 s); tail: shakes off feathers, pants."),
    strike=strike("circle", knock="back", power=15, radius=20, centre=0),
    # the hold (C_SKIM): he skims the sea, racing 50 studs low; everyone he passes is hit and slowed 30% for 2 s
    release=C_SKIM,
    release_strike=strike("line", knock="none", power=4, reach=50, width=10, slow=0.3, douse=True),
    release_motion=dash("VFX_Skim", "VFX_SkimEnd", 50),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.6, count=6, dur=0.4, loop=True, color="second", motif="smoke")],
)

# =========================================================================================== V: the open sky
# Stage 1 (lock 1.4 s): reaching for the sun, a crouch as the 22-stud gold marker glows below (the choir swell is
# the warning), a corkscrew climb, a cross in the sky, and the palms thrust down 0.8 s after the marker: the pillar
# of sunlight. Recast: Higher Still, two big wingbeats up and a second thrust. Tail: drifts down, wings out.
_CROSS = S(lt=(8, 0, 0), lt_p=(0, 4.1, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(1, 0.1, 0.0, 1), L=(-1, 0.1, 0.0, 1),
           legs=POINTED, air=True)
_THRUST = S(lt=(-24, 0, 0), lt_p=(0, 3.8, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.25, -0.85, -0.45, 1),
            L=(-0.25, -0.85, -0.45, 1), rw=(-60, 0, 0), lw=(-60, 0, 0), legs=knee_lift("R", 60, -90), air=True)
V = Move(
    tap=Clip([
        # on his toes, reaching for the sun
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.2, 1, -0.1, 1),
                 L=(-0.5, -0.6, 0.3, 0.9), feet=tiptoe(0.5)), ease="inout",
          fx=[FX("rays", anchor="feet", radius=30, count=7, height=160, dur=1.8, color="main")]),
        # crouched, wings swept down and back: the gold marker glows on the ground
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(-6, 0, 0), R=(0.5, -0.6, 0.6, 1),
                  L=(-0.5, -0.6, 0.6, 1), feet=squat(0.85)), ease="inout", label="gather", hold=0.06, tremble=1.0,
          mark="VFX_Marker", sfx=["icarus/choir"],
          fx=[FX("charge", anchor="feet", size=3.0, dur=0.4, color="main"),
              FX("zone", anchor="feet", radius=11, dur=2.4, color="main")]),
        # a corkscrew climb
        K(0.34, S(lt=(4, 0, 0), lt_p=(0, 3.0, 0), ut=(4, 0, 0), head=(-12, 0, 0), R=(0.12, 1, 0.05, 1),
                  L=(-0.12, 1, 0.05, 1), legs=POINTED, air=True), ease="out", spin=-720, mark="VFX_Climb",
          label="release",
          fx=[FX("cyclone", anchor="root", radius=10, height=16, dur=1.0, color="main"),
              FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
              _feathers("feet", 3.0, 24, 1.4)]),
        # a cross in the sky, head back: the sun answers through him
        K(0.16, _CROSS, ease="out", hold=0.2, tremble=1.4,
          fx=[FX("aura", anchor="root", size=2.0, dur=1.4, color="main"),
              FX("burst", anchor="root", size=2.0, count=12, dur=1.2, color="main", motif="drop")]),
        # palms thrust down: the pillar of sunlight crashes onto the ground below
        K(0.06, _THRUST, snap=0.2, tier="Heavy", hold=0.12, tremble=1.2, hit=True, mark="VFX_Sunbeam",
          sfx=["icarus/sunbeam"],
          fx=[FX("pillar", anchor="feet", radius=11, height=160, dur=1.5, sky=True, color="main"),
              FX("ring", anchor="feet", radius=11, width=2.4, count=2, dur=0.7, color="core"),
              FX("burst", anchor="feet", size=5.0, count=40, dur=1.2, color="main", motif="star"),
              FX("flash", intensity=0.6, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.45)]),
        Cut("Higher Still", window=0.7,
            strike=strike("circle", knock="down", power=10, radius=16, centre=0),
            notes="Two more wingbeats up and the palms thrust down again: a second strike of the pillar, widened "
                  "to 32 studs, but +25 Heat (a Meltdown gets close). Skip it to keep the 20% refund and your Heat."),
        # two big wingbeats, higher
        K(0.14, tweak(_CROSS, lt_p=(0, 3.9, 0), **WINGS_UP), ease="inout"),
        K(0.12, tweak(_CROSS, lt=(-4, 0, 0), lt_p=(0, 4.3, 0), head=(-6, 0, 0), **WINGS_DOWN), ease="out",
          sfx=["icarus/wingbeat"], fx=[_feathers("root", 2.4, 16, 1.0)]),
        K(0.14, tweak(_CROSS, lt_p=(0, 4.4, 0), ut=(12, 0, 0), head=(-26, 0, 0)), ease="out", hold=0.1, tremble=1.4,
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="main", motif="drop")]),
        # and down again: the pillar flares wider
        K(0.06, tweak(_THRUST, lt_p=(0, 4.1, 0)), snap=0.2, tier="Heavy", payoff=True, hold=0.12, tremble=1.2,
          hit=True, mark="VFX_Sunbeam2", sfx=["icarus/sunbeam"],
          fx=[FX("pillar", anchor="feet", radius=16, height=160, dur=1.0, sky=True, color="core"),
              FX("ring", anchor="feet", radius=16, width=3.0, count=2, dur=0.7, color="main"),
              FX("burst", anchor="feet", size=6.0, count=44, dur=1.2, color="main", motif="star"),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.45)]),
        Tail("He drifts down with his wings out, glowing wax dripping off them."),
        # drifting down, wings out
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, 1.6, 0), ut=(-2, 0, 0), head=(6, 0, 0), legs=POINTED, air=True, **WINGS),
          ease="inout",
          fx=[_feathers("root", 3.0, 18, 2.0),
              FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="main", motif="drop")]),
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), R=(0.85, -0.1, 0.1, 0.95), L=(-0.85, -0.1, 0.1, 0.95),
                 feet=wide(0.9)), ease="in", mark="Land", hold=0.2),
    ], notes="Reaches for the sun, the gold marker, a corkscrew climb, a cross in the sky, palms thrust down: the "
             "sunbeam (stage 1, 1.4 s); recast: Higher Still, two wingbeats and a second thrust; tail: drifts down."),
    strike=strike("circle", knock="down", power=12, radius=11, centre=0),
    motion=rise("VFX_Climb", "VFX_Sunbeam", 70, hold=0.8),
    # the hold climbs on to 110 studs for the second thrust: the pillar widens to 32 studs and strikes twice
    release_strike=strike("circle", knock="down", power=12, radius=16, centre=0),
    release_motion=rise("VFX_Climb", "VFX_Sunbeam2", 110, hold=0.8),
    hold_fx=[FX("rays", anchor="feet", radius=20, count=7, height=120, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: the wax gives way
# Stage 1 (under super armour): arms in a V as the sun halo flares behind him (1 s, the warning), then the glory
# phase begins: a spinning climb shedding molten drips and a fist to the sky. For the next 8 s every move is Hot.
# Recast (or when the 8 s run out): Let Go, the wings come apart, a comet dive toward his aim and the superhero
# crash. Tail: he kneels, looking at his bare arms.
F = Move(
    tap=Clip([
        # arms raised in a V: the sun halo flares behind him
        K(0.4, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.55, 0.9, 0.1, 1),
                 L=(-0.55, 0.9, 0.1, 1), feet=tiptoe(0.6)), ease="inout", mark="SuperArmorStart",
          sfx=["icarus/sun_halo"],
          fx=[FX("darken", intensity=0.45, dur=7.0),
              FX("ring", anchor="head", radius=8, width=1.6, dur=1.2, air=True, color="main"),
              FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="main"),
              FX("aura", anchor="root", size=2.2, dur=4.0, color="main")]),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.6, 0.85, 0.15, 1),
                  L=(-0.6, 0.85, 0.15, 1), feet=tiptoe(0.65)), label="gather", hold=0.35, tremble=1.2,
          fx=[FX("charge", anchor="head", size=4.0, dur=0.6, color="main"),
              FX("flash", intensity=0.25, dur=0.15, color="second")]),
        # the glory phase: a spinning climb, molten wax dripping on everyone below
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(6, 0, 0), head=(-10, 0, 0), legs=POINTED, air=True, **WINGS),
          ease="out", spin=360, hit=(-0.3, 0.0), hitstop=0.04, mark="VFX_Glory", label="release",
          sfx=["icarus/wax_drip"],
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
              FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="main", motif="ember"),
              FX("burst", anchor="feet", size=4.0, count=20, dur=1.2, color="main", motif="drop")]),
        # a fist to the sky
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.25, 1, 0.0, 1),
                  L=(-0.8, 0.2, 0.2, 1), legs=STAR_AIR, air=True), ease="out", hold=0.3, tremble=0.8,
          fx=[FX("burst", anchor="hand_r", size=2.0, count=16, dur=0.8, color="core", motif="star"),
              FX("aura", anchor="root", size=2.4, dur=8.0, color="main")]),
        Cut("Let Go", window=1.5, reoffer=7.5,
            strike=strike("circle", knock="back", power=25, at="VFX_Ultimate", radius=45, centre=0, stun_centre=1.3),
            motion=leap("VFX_Fall", "Impact", 60, 6),
            notes="Let the wings go now instead of after the 8 s glory phase: the feathers peel away and he falls "
                  "toward your aim, crashing in a 45-stud meteor impact. Wait to keep every move Hot until then."),
        # the wings come apart: arched back, the feathers peel away in a spiral
        K(0.3, S(lt=(18, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.7, 0.4, 0.6, 1),
                 L=(-0.7, 0.4, 0.6, 1), legs=STAR_AIR, air=True), ease="out", hold=0.25, tremble=1.6,
          mark="VFX_Fall", sfx=["icarus/wings_tear"],
          fx=[FX("hero", shape="meteor", species="meteor", anchor="front", dist=12, size=45, strike=1.2, dur=2.6,
                 color="main", color2="accent"),
              _feathers("root", 5.0, 55, 2.4),
              FX("cyclone", anchor="root", radius=8, height=14, dur=1.0, color="second"),
              FX("flash", intensity=0.5, dur=0.2, color="second")]),
        # tipping over into the dive (the red ring marks the crash)
        K(0.35, S(lt=(-55, 0, 0), lt_p=(0, 3.2, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.2, 0.3, -0.95, 1),
                  L=(-0.2, 0.3, -0.95, 1), legs=DIVE_AIR, air=True), ease="inout", sfx=["icarus/comet"],
          fx=[FX("trail", anchor="root", dur=0.8, width=5.0, afterimages=6, color="main"),
              FX("zone", anchor="front", dist=12, radius=45, dur=1.0, color="accent")]),
        # the comet falls
        K(0.4, S(lt=(-75, 0, 0), lt_p=(0, 1.0, 0), ut=(-10, 0, 0), head=(36, 0, 0), R=(0.15, 0.2, -1, 1),
                 L=(-0.15, 0.2, -1, 1), legs=DIVE_AIR, air=True), ease="in",
          fx=[FX("trail", anchor="root", dur=0.6, width=6.0, afterimages=6, color="main"),
              FX("burst", anchor="root", size=3.0, count=26, dur=0.6, color="main", motif="ember")]),
        # the crash: a superhero landing, fist to the ground
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -1.3, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.15, -0.9, -0.4, 1),
                  L=(-0.85, 0.1, 0.3, 1), feet=kneel("R")), ease="linear", hitstop=0.34, payoff=True, hit=True,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.4"],
          fx=[FX("flash", intensity=0.9, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=45, width=5.0, count=4, dur=1.1, color="main"),
              FX("ring", anchor="feet", radius=30, width=3.0, dur=1.0, color="accent", delay=0.1),
              FX("pillar", anchor="feet", radius=12, height=150, dur=1.0, color="main"),
              FX("burst", anchor="feet", size=9.0, count=55, dur=1.4, color="accent", motif="drop"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="main"),
              FX("debris", anchor="feet", count=24, size=2.4, dur=1.6),
              FX("shake", intensity=1.3, dur=0.9)]),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -1.25, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.15, -0.9, -0.38, 0.98),
                 L=(-0.85, 0.1, 0.3, 0.98), feet=kneel("R")), hold=0.5, tremble=1.0),
        Tail("He kneels, looking at his bare arms, as the last feathers drift down."),
        K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -1.15, 0), ut=(-6, 0, 0), head=(24, 0, 0), R=(0.3, -0.2, -0.7, 0.72),
                 L=(-0.3, -0.2, -0.7, 0.72), rw=(0, 0, -60), lw=(0, 0, 60), feet=kneel("R")), ease="inout",
          hold=0.8,
          fx=[_feathers("root", 6.0, 40, 2.4),
              FX("zone", anchor="feet", radius=45, dur=2.4, color="accent")]),
    ], notes="The sun halo (1 s), a spinning climb shedding drips and a fist to the sky: the glory phase (stage 1, "
             "under super armour); recast Let Go (or after 8 s): the wings come apart, a comet dive, the crash; "
             "tail: bare arms."),
    strike=strike("circle", knock="none", power=2, radius=12, centre=0),
    # the hold lets go at once, skipping the glory phase: the comet dive and a bigger, 55-stud crash
    release_strike=strike("circle", knock="back", power=25, at="VFX_Ultimate", radius=55, centre=0, stun_centre=1.3),
    release_motion=leap("VFX_Fall", "Impact", 60, 6),
    hold_fx=[FX("charge", anchor="head", size=3.0, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="head", radius=6, width=1.0, dur=0.4, air=True, loop=True, color="main")],
)

# =========================================================================================== Awakening
_BACK = [  # the backflip, pitched by hand in four quarter-turns
    K(0.1, _pitched(S(lt=(0, 0, 0), lt_p=(0, 3.3, 0), ut=(-10, 0, 0), R=(0.35, 0.2, -0.45, 0.55),
                      L=(-0.35, 0.2, -0.45, 0.55), legs=TUCK, air=True), 90 * (j + 1)), ease="linear",
      fx=[_feathers("root", 2.4, 14, 1.0)] if j == 1 else None)
    for j in range(4)
]
AWAKEN = Clip([
    # kneeling, arms held out as the wings are fitted, looking along his right arm
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.2, 0), ut=(0, -10, 0), head=(6, -40, 0), R=(0.95, 0.15, -0.1, 1),
             L=(-0.95, 0.15, -0.1, 1), feet=kneel("L")), ease="inout", hold=0.4, sfx=["icarus/regrow"],
      fx=[FX("darken", intensity=0.4, dur=8.0),
          _feathers("root", 4.0, 26, 1.8)]),
    # sealing each wing: the left hand runs along the right arm, then the right hand along the left
    K(0.45, S(lt=(-4, -14, 0), lt_p=(0, -1.2, 0), ut=(0, -16, 0), head=(6, -30, 0), R=(0.95, 0.15, -0.15, 1),
              L=(0.85, 0.2, -0.45, 0.95), feet=kneel("L")), ease="inout", hold=0.25, sfx=["icarus/wax_knead"],
      fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.8, color="main", motif="drop")]),
    K(0.45, S(lt=(-4, 14, 0), lt_p=(0, -1.2, 0), ut=(0, 16, 0), head=(6, 30, 0), L=(-0.95, 0.15, -0.15, 1),
              R=(-0.85, 0.2, -0.45, 0.95), feet=kneel("L")), ease="inout", hold=0.25,
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.8, color="main", motif="drop")]),
    # one slow giant wingbeat lifts him off the ground
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-8, 0, 0), feet=tiptoe(0.55), **WINGS_UP),
      ease="inout", hold=0.15),
    K(0.5, S(lt=(-4, 0, 0), lt_p=(0, 2.0, 0), ut=(-2, 0, 0), head=(-4, 0, 0), legs=POINTED, air=True, **WINGS_DOWN),
      ease="out", mark="VFX_Windup", sfx=["icarus/wingbeat"],
      fx=[FX("ring", anchor="feet", radius=16, width=2.0, dur=0.7, color="second"),
          _feathers("feet", 4.0, 30, 1.6)]),
    # he reaches up and touches the sun: the change
    K(0.4, S(lt=(10, 0, 0), lt_p=(0, 3.3, 0), ut=(12, 0, 0), head=(-22, 0, 0), R=(0.15, 1, 0.0, 1),
             L=(-0.85, 0.25, 0.1, 1), legs=POINTED, air=True), ease="out", hold=0.3, tremble=1.0,
      mark=["ModelSwap", "VFX_Awaken"], sfx=["icarus/hot"],
      fx=[FX("hero", shape="orb", species="sun", anchor="head", dist=0, size=20, strike=0.4, dur=3.0, color="main",
             color2="core"),
          FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.2, color="main", motif="star"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # a backflip to show off
    K(0.16, S(lt=(0, 0, 0), lt_p=(0, 3.3, 0), ut=(-10, 0, 0), R=(0.35, 0.2, -0.45, 0.55), L=(-0.35, 0.2, -0.45, 0.55),
              legs=TUCK, air=True), ease="inout"),
    *_BACK,
    # opens out, molten gold wings spread, gliding down
    K(0.45, _pitched(S(lt=(-4, 0, 0), lt_p=(0, 1.8, 0), ut=(4, 0, 0), head=(-6, 0, 0), legs=STAR_AIR, air=True,
                       **WINGS), 360), ease="out", sfx=["icarus/gull_cry"],
      fx=[FX("trail", anchor="root", dur=0.8, width=4.0, afterimages=4, color="main"),
          _feathers("root", 3.0, 20, 2.0)]),
    # lands ready, wings half open
    K(0.4, _pitched(S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.85, 0.1, 0.25, 1),
                      L=(-0.85, 0.1, 0.25, 1), feet=lunge("L", 1.1)), 360), ease="in", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="main")]),
    K(0.4, _pitched(REST, 360), ease="inout"),
], end_rest=False, notes="Fitted with wings and sealing them, one giant wingbeat, touches the sun (the change), a backflip.")


# =========================================================================================== v5 extras
# The airborne M1 (m1 text): three spinning feather-blade slashes, each on its own axis, and a downward wing-slap
# that spikes the target 10 studs. Each ends hovering, wings spread.
AIR_SLASH_1 = Extra("AirSlash1", Clip([
    # wound to his left, the right wing drawn back
    K(0.1, S(lt=(-6, 34, 0), lt_p=(0, 1.6, 0), ut=(-2, 20, 0), head=(4, -16, 0), R=(0.85, 0.2, 0.5, 1),
             L=(-0.9, 0.15, -0.4, 1), legs=POINTED, air=True), ease="out"),
    # a full flat turn, both wing edges level: the feather blades cut a full circle
    K(0.22, S(lt=(-10, -16, 0), lt_p=(0, 1.7, 0), ut=(-4, -12, 0), head=(6, 0, 0), R=(0.95, 0.05, -0.25, 1),
              L=(-0.95, 0.05, 0.2, 1), legs=POINTED, air=True), spin=-360, hit=(-0.14, 0.02), hitstop=0.05,
      sfx=[SFX("icarus/feather_blade", delay=-0.16)],
      fx=[FX("slash", anchor="root", radius=9, arc=360, tilt=0, spin=-1, width=1.4, dur=0.26, color="main",
             particles=True, delay=-0.18),
          _feathers("root", 1.8, 14, 0.6)]),
    K(0.18, HOVER, ease="inout", hold=0.06),
], end_rest=False, notes="Air M1 1: a full flat turn, both wing edges level, cutting a 9-stud circle."),
    role="form", key="M1", strike=strike("circle", knock="none", power=2, radius=9))

AIR_SLASH_2 = Extra("AirSlash2", Clip([
    # rolled onto his side, the left wing high, the right low
    K(0.1, S(lt=(0, -26, -28), lt_p=(0, 1.7, 0), ut=(0, -14, -10), head=(0, 0, 10), R=(0.7, -0.6, 0.25, 1),
             L=(-0.6, 0.75, -0.2, 1), legs=STAR_AIR, air=True), ease="out"),
    # a barrel-rolling turn the other way: the wings scythe through at a steep tilt
    K(0.22, S(lt=(-8, 22, 30), lt_p=(0, 1.9, 0), ut=(-4, 12, 14), head=(0, 0, -10), R=(0.6, 0.75, -0.3, 1),
              L=(-0.7, -0.6, 0.3, 1), legs=STAR_AIR, air=True), spin=360, hit=(-0.14, 0.02), hitstop=0.05,
      sfx=[SFX("icarus/feather_blade", delay=-0.16)],
      fx=[FX("slash", anchor="root", radius=9, arc=360, tilt=50, spin=1, width=1.4, dur=0.26, color="main",
             particles=True, delay=-0.18),
          _feathers("root", 1.8, 14, 0.6)]),
    K(0.18, HOVER, ease="inout", hold=0.06),
], end_rest=False, notes="Air M1 2: rolled on his side, a barrel-rolling turn the other way, the wings scything at a "
                         "steep tilt."), role="form", key="M1", strike=strike("circle", knock="none", power=2, radius=9))

AIR_SLASH_3 = Extra("AirSlash3", Clip([
    # wings up, knees drawn in
    K(0.1, S(lt=(16, 0, 0), lt_p=(0, 1.8, 0), ut=(10, 0, 0), head=(-10, 0, 0), legs=TUCK, air=True, **WINGS_UP),
      ease="out"),
    # a forward somersault, wings spread: a vertical wheel of feather blades
    *[K(0.06, _pitched(S(lt=(0, 0, 0), lt_p=(0, 1.9, 0), ut=(-6, 0, 0), R=(0.95, 0.0, 0.1, 1),
                         L=(-0.95, 0.0, 0.1, 1), legs=TUCK, air=True), -90 * (j + 1)), ease="linear",
        hit=(-0.06, 0.04) if j == 1 else None, hitstop=0.05 if j == 1 else 0.0,
        sfx=[SFX("icarus/feather_blade", delay=-0.06)] if j == 0 else None,
        fx=[FX("slash", anchor="root", radius=9, arc=300, tilt=90, spin=1, width=1.4, dur=0.26, color="main",
               particles=True, delay=-0.06)] if j == 0 else None)
      for j in range(4)],
    K(0.2, _pitched(HOVER, -360), ease="inout", hold=0.06,
      fx=[_feathers("root", 2.0, 16, 0.8)]),
], end_rest=False, notes="Air M1 3: a forward somersault with the wings spread, a vertical wheel of feather blades."),
    role="form", key="M1", strike=strike("circle", knock="up", power=3, radius=9))

AIR_SPIKE = Extra("AirSpike", Clip([
    # wings raised high behind him, arched back
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 2.0, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.6, 0.8, 0.25, 1),
              L=(-0.6, 0.8, 0.25, 1), legs=TUCK, air=True), ease="out", hold=0.04, tremble=0.6),
    # both wings slapped down hard in front: the target is spiked 10 studs into the ground
    K(0.08, S(lt=(-30, 0, 0), lt_p=(0, 1.6, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.45, -0.6, -0.6, 1),
              L=(-0.45, -0.6, -0.6, 1), legs=POINTED, air=True), snap=0.15, tier="Heavy", payoff=True, hit=True,
      sfx=["icarus/spike"],
      fx=[FX("cone", anchor="front", length=10, angle=60, dur=0.4, color="main"),
          FX("ring", anchor="front", dist=4, radius=6, width=1.4, dur=0.5, color="second"),
          _feathers("front", 2.4, 22, 0.8, dist=3),
          FX("shake", intensity=0.5, dur=0.25)]),
    K(0.22, HOVER, ease="inout", hold=0.08),
], end_rest=False, notes="Air M1 4: wings raised high, then slapped down together: the target is spiked 10 studs."),
    role="form", key="M1", strike=strike("cone", knock="down", power=10, reach=9, angle=90))

# Signature: at 100 Heat the wax melts. He flails as the feathers burst off, falls and crashes (25-stud ring,
# knockdown), then looks at his bare arms: wingless for 5 s.
MELTDOWN = Extra("Meltdown", Clip([
    # the wax pops: arms flung up, feathers bursting off
    K(0.12, S(lt=(16, 0, 0), lt_p=(0, 2.2, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.6, 0.8, 0.2, 1),
              L=(-0.6, 0.8, 0.2, 1), legs=STAR_AIR, air=True), snap=0.12, mark="VFX_Melt",
      sfx=["icarus/meltdown"],
      fx=[_feathers("root", 5.0, 50, 2.0),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="main", motif="drop"),
          FX("flash", intensity=0.3, dur=0.12, color="main")]),
    # flailing, arms windmilling, legs kicking
    K(0.2, S(lt=(10, 0, 16), lt_p=(0, 1.8, 0), ut=(6, 0, 10), head=(-10, 0, 0), R=(0.7, 0.7, -0.2, 1),
             L=(-0.7, -0.5, 0.3, 1), legs={"RightUpperLeg": (60, 0, 10), "RightLowerLeg": (-90, 0, 0),
                                           "LeftUpperLeg": (-10, 0, -10), "LeftLowerLeg": (-30, 0, 0)}, air=True),
      ease="inout",
      fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=3, color="main")]),
    K(0.2, S(lt=(4, 0, -16), lt_p=(0, 1.0, 0), ut=(4, 0, -10), head=(-6, 0, 0), R=(0.7, -0.5, 0.3, 1),
             L=(-0.7, 0.7, -0.2, 1), legs={"RightUpperLeg": (-10, 0, 10), "RightLowerLeg": (-30, 0, 0),
                                           "LeftUpperLeg": (60, 0, -10), "LeftLowerLeg": (-90, 0, 0)}, air=True),
      ease="in"),
    # the crash: down on his hands and feet in a ring of melted wax
    K(0.1, S(lt=(-40, 0, 0), lt_p=(0, -1.25, 0), ut=(-14, 0, 0), head=(20, 0, 0), R=(0.35, -0.9, -0.45, 1),
             L=(-0.35, -0.9, -0.45, 1), feet=squat(0.95)), ease="in", tier="Heavy", hit=True, mark=["Impact", "Land"],
      fx=[FX("ring", anchor="feet", radius=25, width=3.0, count=2, dur=0.8, color="main"),
          FX("burst", anchor="feet", size=5.0, count=36, dur=1.2, color="main", motif="drop"),
          FX("cracks", anchor="feet", radius=20, dur=1.6, color="accent"),
          FX("shake", intensity=0.8, dur=0.4)]),
    K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -1.2, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.35, -0.9, -0.42, 0.98),
              L=(-0.35, -0.9, -0.42, 0.98), feet=squat(0.95)), hold=0.2, tremble=1.0),
    # up on his knees, staring at his bare arms
    K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -1.0, 0), ut=(-4, 0, 0), head=(22, 0, 0), R=(0.3, -0.15, -0.7, 0.72),
             L=(-0.3, -0.15, -0.7, 0.72), rw=(0, 0, -60), lw=(0, 0, 60), feet=kneel("L")), ease="inout", hold=0.4,
      fx=[_feathers("root", 4.0, 30, 2.0)]),
], notes="Meltdown at 100 Heat: the wax pops, he flails and falls, crashes on his hands and feet (25 studs, "
         "knockdown), and kneels looking at his bare arms."),
    role="outcome", strike=strike("circle", knock="down", power=8, radius=25, centre=0))

KIT = Kit("Icarus", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[AIR_SLASH_1, AIR_SLASH_2, AIR_SLASH_3, AIR_SPIKE, MELTDOWN],
          notes="v5: Z's Ground and Air techniques (selector airborne); recasts Higher Still (V) and Let Go (F); "
                "extras for the airborne M1 and the Meltdown crash.")
