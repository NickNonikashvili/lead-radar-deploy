"""Icarus (Fable, unarmed; his arms are his wax wings): Wax and Sun.

  M1   four wing cuts: a banking airplane cut with both wings out and one leg trailing, a one-footed pirouette
       that whips the left wing out, a double-wing scissor across the front, and a hard downstroke of both wings that lifts him
       off the ground (the buffet is the hit).
  Z    Leap from the Cretan Cliff: wings spread at the cliff edge on his toes, a deep crouch with the wings cocked,
       springs straight up arms first, corkscrews two turns in hot wind, flares his wings open at the top and
       hangs there gliding.
  X    Wax Softened by His Thumb: kneels kneading the wax between his palms, rolls it, presses his thumb in, springs
       up onto one leg and flicks it high (it arcs 65 studs down onto the target), balances like a plane, pumps a
       fist at the splat and dusts off his hands.
  C    Neither Sea Nor Sun: hugs himself, shaking with heat, then bursts open in a star jump that blows a ring of
       steam 20 studs out, lands, shakes the loose feathers off and catches his breath, hands on his knees.
  V    Drawn to the Open Sky: reaches for the sun on his toes, crouches, corkscrews up, two big wingbeats, hangs in a
       cross with his head back as the sun answers, then thrusts both palms down: a pillar of sunlight below.
  F    The Wax Gives Way: arms raised in a V as the sun halo flares behind him, the glory phase (a spinning climb,
       wingbeats, a fist to the sky), then the wings come apart, he tips over into a comet dive and crashes in a
       superhero landing, fist to the ground, and kneels looking at his bare arms.
  Awaken  The Boy Who Touched the Sun: kneels as his arms are fitted with wings, seals each one, a single slow
       giant wingbeat lifts him, he reaches up and touches the sun (the change), a backflip to show off, and glides
       down ready.
"""
import numpy as _np
import powers_v4_lib as _V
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
        K(0.13, S(lt=(-6, -20, 8), lt_p=(0, -0.25, 0), ut=(-4, -20, 6), R=(0.9, 0.1, 0.4, 1), L=(-0.9, 0.1, -0.4, 1),
                  feet=one_leg("L"), legs=ARABESQUE)),
        K(0.08, S(lt=(-20, 20, -10), lt_p=(0, -0.4, 0), ut=(-6, 24, -8), R=(0.3, 0.0, -0.95, 1),
                  L=(-0.85, 0.1, 0.5, 1), feet=one_leg("L"), legs=ARABESQUE), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=190, tilt=-10, spin=1, width=1.2, dur=0.24, color="main",
                 particles=True),
              _feathers("front", 1.2, 10, 0.5, dist=4)]),
        K(0.2, S(lt=(-14, 18, -6), lt_p=(0, -0.35, 0), ut=(-4, 20, -4), R=(0.35, 0.0, -0.9, 0.95),
                 L=(-0.85, 0.05, 0.45, 0.95), feet=one_leg("L"), legs=ARABESQUE), hold=0.08),
        K(0.18, S(lt=(-8, 10, 0), lt_p=(0, -0.45, 0), ut=(-2, 10, 0), R=(0.6, -0.3, -0.4, 0.9), L=(-0.6, -0.3, 0.2, 0.9),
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
                 **WINGS_DOWN), snap=0.15, hitstop=0.08, hit=True,
          fx=[FX("ring", anchor="feet", radius=9, width=1.4, dur=0.45, color="second"),
              FX("cone", anchor="front", length=10, angle=70, dur=0.4, color="main"),
              _feathers("root", 2.2, 22, 0.8),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.22, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), R=(0.8, -0.2, 0.1, 0.95), L=(-0.8, -0.2, 0.1, 0.95),
                  feet=wide(0.95)), ease="in", hold=0.16),
    ], notes="Wings raised in a crouch, then one hard downstroke that lifts him off the ground and buffets."),
]

# =========================================================================================== Z: the Cretan cliff
Z = Move(
    tap=Clip([
        # at the cliff edge on his toes, wings spread, looking down
        K(0.35, S(lt=(-10, 0, 0), lt_p=(0, 0.0, 0), ut=(-4, 0, 0), head=(16, 0, 0), feet=tiptoe(0.55), **WINGS),
          ease="inout", hold=0.15,
          fx=[_feathers("root", 2.0, 14, 1.4)]),
        # a deep crouch, wings cocked up behind him
        K(0.25, S(lt=(-26, 0, 0), lt_p=(0, -1.1, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.6, 0.45, 0.65, 1),
                  L=(-0.6, 0.45, 0.65, 1), feet=squat(0.85)), ease="inout", label="gather", hold=0.35, tremble=1.4,
          fx=[FX("charge", anchor="feet", size=3.0, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=12, width=1.2, dur=0.8, color="main")]),
        # he springs straight up, arms first
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, 2.2, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.15, 1, 0.05, 1),
                  L=(-0.15, 1, 0.05, 1), legs=POINTED, air=True), snap=0.15, hitstop=0.08, hit=True,
          mark="VFX_Rise", label="release",
          fx=[FX("cyclone", anchor="root", radius=12, height=16, dur=1.0, color="main"),
              FX("ring", anchor="feet", radius=12, width=2.2, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=0.8, color="accent", motif="spark"),
              _feathers("feet", 3.0, 24, 1.4),
              FX("shake", intensity=0.5, dur=0.3)]),
        # a corkscrew, two turns up through the hot wind
        K(0.42, S(lt=(4, 0, 0), lt_p=(0, 3.6, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.12, 1, 0.05, 1),
                  L=(-0.12, 1, 0.05, 1), legs=POINTED, air=True), ease="out", spin=720,
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
              FX("cyclone", anchor="root", radius=8, height=14, dur=0.8, color="second")]),
        # the wax wings flare open
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.9, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.9, 0.45, 0.1, 1),
                 L=(-0.9, 0.45, 0.1, 1), legs=STAR_AIR, air=True), snap=0.15, hold=0.4, tremble=0.8,
          mark="VFX_Flare",
          fx=[FX("hero", shape="wings", anchor="root", size=16, strike=0.2, dur=2.6, color="main", color2="second"),
              FX("flash", intensity=0.3, dur=0.15, color="core"),
              _feathers("root", 4.0, 34, 1.8)]),
        # gliding, the wings tilting
        K(0.5, S(lt=(-6, 0, -10), lt_p=(0, 2.4, 0), ut=(-2, 0, -6), head=(6, 0, 0), R=(0.95, 0.05, 0.1, 1),
                 L=(-0.95, 0.4, 0.1, 1), legs=POINTED, air=True), ease="inout",
          fx=[_feathers("root", 3.0, 18, 2.0)]),
        K(0.45, S(lt=(-6, 0, 10), lt_p=(0, 1.8, 0), ut=(-2, 0, 6), head=(6, 0, 0), R=(0.95, 0.4, 0.1, 1),
                  L=(-0.95, 0.05, 0.1, 1), legs=POINTED, air=True), ease="inout", hold=0.3),
    ], notes="Wings spread at the cliff edge, a crouch, springs up arms first, corkscrews, flares open, glides."),
    strike=strike("circle", knock="up", power=15, radius=12, centre=0),
    motion=rise("VFX_Rise", "VFX_Flare", 45, hold=1.0),
    hold_fx=[FX("ring", anchor="feet", radius=12, width=1.0, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="feet", size=2.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: the wax
X = Move(
    tap=Clip([
        # kneeling, kneading the wax between his palms
        K(0.35, S(lt=(-14, 0, 0), lt_p=(0, -1.2, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(-0.1, -0.5, -0.5, 0.48),
                  L=(0.1, -0.45, -0.5, 0.48), rw=(0, 0, -40), lw=(0, 0, 40), feet=kneel("L")), ease="inout",
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.8, color="main")]),
        K(0.25, S(lt=(-12, 0, 0), lt_p=(0, -1.2, 0), ut=(-6, 0, 0), head=(18, 0, 0), R=(-0.05, -0.4, -0.55, 0.5),
                  L=(0.05, -0.55, -0.45, 0.46), rw=(0, 0, -60), lw=(0, 0, 60), feet=kneel("L")), ease="inout"),
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -1.2, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(-0.1, -0.55, -0.45, 0.46),
                  L=(0.1, -0.4, -0.55, 0.5), rw=(0, 0, -30), lw=(0, 0, 30), feet=kneel("L")), ease="inout",
          fx=[FX("burst", anchor="hands", size=1.2, count=8, dur=0.6, color="main", motif="drop")]),
        # the thumb pressed in: the wax glows
        K(0.22, S(lt=(-20, 0, 0), lt_p=(0, -1.25, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.0, -0.45, -0.5, 0.45),
                  rw=(-50, 0, 0), L=(0.05, -0.6, -0.45, 0.48), lw=(40, 0, 0), feet=kneel("L")), label="gather",
          hold=0.35, tremble=1.2,
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.6, color="main")]),
        # up onto one leg, the arm cocked back
        K(0.22, S(lt=(10, -24, 0), lt_p=(0, -0.1, 0), ut=(8, -18, 0), head=(-6, 10, 0), R=(0.55, 0.3, 0.6, 0.9),
                  rw=(30, 0, 0), L=(-0.6, 0.35, -0.6, 0.9), feet=one_leg("L"), legs=knee_lift("R", 70, -80)),
          ease="out"),
        # the flick: it arcs high and away
        K(0.08, S(lt=(-10, 18, 0), lt_p=(0, -0.15, 0), ut=(-6, 18, 0), head=(-10, 0, 0), R=(0.2, 0.5, -0.85, 1),
                  rw=(-60, 0, 0), L=(-0.7, 0.0, 0.5, 0.9), feet=one_leg("L"), legs=knee_lift("R", 50, -60)),
          snap=0.2, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=65, speed=90, lob=True, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.5, color="main", motif="drop")]),
        # balanced like a plane on one leg, watching it fall
        K(0.3, S(lt=(-16, 10, 0), lt_p=(0, -0.2, 0), ut=(-6, 8, 0), head=(14, 0, 0), feet=one_leg("L"),
                 legs=knee_lift("R", 55, -70), **WINGS), ease="out", hold=0.35),
        # SPLAT: a fist pumped down
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.35, -0.3, -0.35, 0.5),
                  L=(-0.5, -0.6, 0.1, 0.8), feet=wide(0.9)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="front", dist=65, size=4.0, count=30, dur=1.0, color="main", motif="drop"),
              FX("ring", anchor="front", dist=65, radius=12, width=1.8, dur=0.6, color="main"),
              FX("cracks", anchor="front", dist=65, radius=12, dur=2.0, color="main")]),
        # dusting off his hands
        K(0.16, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(-0.05, -0.3, -0.5, 0.5),
                  L=(0.1, -0.4, -0.45, 0.5), rw=(0, 0, -30), lw=(0, 0, 30), feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(-0.1, -0.45, -0.45, 0.5),
                  L=(0.05, -0.25, -0.55, 0.5), rw=(0, 0, -30), lw=(0, 0, 30), feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(-0.05, -0.3, -0.5, 0.5),
                  L=(0.1, -0.4, -0.45, 0.5), rw=(0, 0, -30), lw=(0, 0, 30), feet=stand(0.6)), ease="inout",
          hold=0.3, fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.8, color="main", motif="drop")]),
    ], notes="Kneads the wax, presses his thumb in, springs onto one leg and flicks it 65 studs, a fist pump, dusts off."),
    strike=strike("circle", knock="none", power=4, radius=12, centre=65),
    hold_fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="drop")],
)

# =========================================================================================== C: neither sea nor sun
_HUG = dict(R=(-0.45, 0.0, -0.35, 0.45), L=(0.45, 0.05, -0.35, 0.45))
C = Move(
    tap=Clip([
        # hugging himself, hot
        K(0.3, S(lt=(-12, 0, 0), lt_p=(0, -0.55, 0), ut=(-14, 0, 0), head=(-10, 0, 0), feet=stand(0.6), **_HUG),
          ease="inout",
          fx=[FX("aura", anchor="root", size=1.6, dur=1.2, color="main"),
              FX("burst", anchor="root", size=1.6, count=10, dur=0.8, color="second", motif="smoke")]),
        # squeezing tighter, shaking
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -0.9, 0), ut=(-20, 0, 0), head=(-14, 0, 0), feet=squat(0.75), **_HUG),
          label="gather", hold=0.4, tremble=2.2,
          fx=[FX("charge", anchor="root", size=3.0, dur=0.6, color="main"),
              FX("burst", anchor="root", size=2.0, count=14, dur=0.8, color="second", motif="smoke")]),
        # bursting open in a star jump: a ring of steam blows out
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, 1.4, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.8, 0.6, 0.0, 1),
                 L=(-0.8, 0.6, 0.0, 1), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.14, hit=True, mark="VFX_Vent",
          label="release",
          fx=[FX("ring", anchor="root", radius=20, width=3.0, count=2, dur=0.7, color="second"),
              FX("burst", anchor="root", size=6.0, count=44, dur=1.4, color="second", motif="smoke"),
              _feathers("root", 3.0, 24, 1.4),
              FX("flash", intensity=0.3, dur=0.12, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.85, 0.55, 0.0, 1),
                  L=(-0.85, 0.55, 0.0, 1), legs=STAR_AIR, air=True), ease="out", hold=0.2,
          fx=[FX("burst", anchor="root", size=5.0, count=30, dur=1.6, color="second", motif="smoke")]),
        # lands
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), R=(0.8, -0.3, 0.0, 0.95), L=(-0.8, -0.3, 0.0, 0.95),
                 feet=wide(0.95)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=6, width=1.0, dur=0.5, color="second")]),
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
                  L=(-0.35, -0.7, -0.4, 0.75), feet=wide(0.85)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=3.0, count=16, dur=1.8, color="second", motif="smoke")]),
    ], notes="Hugs himself shaking with heat, bursts open in a star jump (a ring of steam), shakes off feathers, pants."),
    strike=strike("circle", knock="back", power=15, radius=20, centre=0),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.6, count=6, dur=0.4, loop=True, color="second", motif="smoke")],
)

# =========================================================================================== V: the open sky
V = Move(
    tap=Clip([
        # on his toes, reaching for the sun
        K(0.35, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.2, 1, -0.1, 1),
                  L=(-0.5, -0.6, 0.3, 0.9), feet=tiptoe(0.5)), ease="inout", hold=0.1,
          fx=[FX("rays", anchor="feet", radius=30, count=7, height=160, dur=1.8, color="main")]),
        # crouched, wings swept down and back
        K(0.25, S(lt=(-22, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(-6, 0, 0), R=(0.5, -0.6, 0.6, 1),
                  L=(-0.5, -0.6, 0.6, 1), feet=squat(0.85)), ease="inout", label="gather", hold=0.25, tremble=1.3,
          fx=[FX("charge", anchor="feet", size=3.0, dur=0.6, color="main")]),
        # a corkscrew climb
        K(0.42, S(lt=(4, 0, 0), lt_p=(0, 3.0, 0), ut=(4, 0, 0), head=(-12, 0, 0), R=(0.12, 1, 0.05, 1),
                  L=(-0.12, 1, 0.05, 1), legs=POINTED, air=True), ease="out", spin=-720, mark="VFX_Climb",
          label="release",
          fx=[FX("cyclone", anchor="root", radius=10, height=16, dur=1.0, color="main"),
              FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
              _feathers("feet", 3.0, 24, 1.4)]),
        # a big wingbeat
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, 3.3, 0), ut=(6, 0, 0), head=(-8, 0, 0), legs=POINTED, air=True, **WINGS_UP),
          ease="inout"),
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, 4.0, 0), ut=(-2, 0, 0), head=(-4, 0, 0), legs=POINTED, air=True,
                  **WINGS_DOWN), ease="out", fx=[_feathers("root", 2.4, 16, 1.0)]),
        # a cross in the sky, head back: the sun answers through him, the gold marker glows below
        K(0.22, S(lt=(8, 0, 0), lt_p=(0, 4.1, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(1, 0.1, 0.0, 1),
                  L=(-1, 0.1, 0.0, 1), legs=POINTED, air=True), ease="out", hold=0.45, tremble=1.4,
          fx=[FX("zone", anchor="feet", radius=11, dur=1.4, color="main"),
              FX("aura", anchor="root", size=2.0, dur=1.4, color="main"),
              FX("burst", anchor="root", size=2.0, count=12, dur=1.2, color="main", motif="drop")]),
        # palms thrust down: the pillar of sunlight crashes onto the ground below
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, 3.8, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.25, -0.85, -0.45, 1),
                 L=(-0.25, -0.85, -0.45, 1), rw=(-60, 0, 0), lw=(-60, 0, 0), legs=knee_lift("R", 60, -90), air=True),
          snap=0.2, hitstop=0.2, hold=0.3,
          tremble=1.2, hit=True,
          mark="VFX_Sunbeam",
          fx=[FX("pillar", anchor="feet", radius=11, height=160, dur=1.0, sky=True, color="main"),
              FX("ring", anchor="feet", radius=11, width=2.4, count=2, dur=0.7, color="core"),
              FX("burst", anchor="feet", size=5.0, count=40, dur=1.2, color="main", motif="star"),
              FX("flash", intensity=0.6, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.45)]),
        # drifting down, wings out
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, 1.6, 0), ut=(-2, 0, 0), head=(6, 0, 0), legs=POINTED, air=True, **WINGS),
          ease="inout",
          fx=[_feathers("root", 3.0, 18, 2.0)]),
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), R=(0.85, -0.1, 0.1, 0.95), L=(-0.85, -0.1, 0.1, 0.95),
                 feet=wide(0.9)), ease="in", mark="Land", hold=0.2,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="main", motif="drop")]),
    ], notes="Reaches for the sun, corkscrews up, two wingbeats, a cross in the sky, palms thrust down: sunlight."),
    strike=strike("circle", knock="down", power=12, radius=11, centre=0),
    motion=rise("VFX_Climb", "VFX_Sunbeam", 35, hold=0.8),
    hold_fx=[FX("rays", anchor="feet", radius=20, count=7, height=120, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: the wax gives way
F = Move(
    tap=Clip([
        # arms raised in a V: the sun halo flares behind him
        K(0.4, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.55, 0.9, 0.1, 1),
                 L=(-0.55, 0.9, 0.1, 1), feet=tiptoe(0.6)), ease="inout",
          fx=[FX("darken", intensity=0.45, dur=7.0),
              FX("ring", anchor="head", radius=8, width=1.6, dur=1.2, air=True, color="main"),
              FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="main"),
              FX("aura", anchor="root", size=2.2, dur=4.0, color="main")]),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.6, 0.85, 0.15, 1),
                  L=(-0.6, 0.85, 0.15, 1), feet=tiptoe(0.65)), label="gather", hold=0.4, tremble=1.2,
          fx=[FX("charge", anchor="head", size=4.0, dur=0.8, color="main"),
              FX("flash", intensity=0.25, dur=0.15, color="second")]),
        # the glory phase: a spinning climb, two wingbeats, a fist to the sky
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(6, 0, 0), head=(-10, 0, 0), legs=POINTED, air=True, **WINGS),
          ease="out", spin=360,
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
              FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="main", motif="ember")]),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, 2.7, 0), ut=(6, 0, 0), head=(-8, 0, 0), legs=POINTED, air=True, **WINGS_UP),
          ease="inout"),
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, 3.1, 0), ut=(-2, 0, 0), legs=POINTED, air=True, **WINGS_DOWN), ease="out",
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="main", motif="drop")]),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.25, 1, 0.0, 1),
                  L=(-0.8, 0.2, 0.2, 1), legs=STAR_AIR, air=True), ease="out", hold=0.3, tremble=0.8,
          fx=[FX("burst", anchor="hand_r", size=2.0, count=16, dur=0.8, color="core", motif="star")]),
        # the wings come apart: arched back, the feathers peel away in a spiral
        K(0.3, S(lt=(18, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.7, 0.4, 0.6, 1),
                 L=(-0.7, 0.4, 0.6, 1), legs=STAR_AIR, air=True), ease="out", hold=0.25, tremble=1.6,
          mark="VFX_Fall", label="release",
          fx=[FX("hero", shape="meteor", species="meteor", anchor="front", dist=12, size=45, strike=1.2, dur=2.6,
                 color="main", color2="accent"),
              _feathers("root", 5.0, 55, 2.4),
              FX("cyclone", anchor="root", radius=8, height=14, dur=1.0, color="second"),
              FX("flash", intensity=0.5, dur=0.2, color="second")]),
        # tipping over into the dive
        K(0.35, S(lt=(-55, 0, 0), lt_p=(0, 3.2, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.2, 0.3, -0.95, 1),
                  L=(-0.2, 0.3, -0.95, 1), legs=DIVE_AIR, air=True), ease="inout",
          fx=[FX("trail", anchor="root", dur=0.8, width=5.0, afterimages=6, color="main")]),
        # the comet falls
        K(0.4, S(lt=(-75, 0, 0), lt_p=(0, 1.0, 0), ut=(-10, 0, 0), head=(36, 0, 0), R=(0.15, 0.2, -1, 1),
                 L=(-0.15, 0.2, -1, 1), legs=DIVE_AIR, air=True), ease="in",
          fx=[FX("trail", anchor="root", dur=0.6, width=6.0, afterimages=6, color="main"),
              FX("burst", anchor="root", size=3.0, count=26, dur=0.6, color="main", motif="ember")]),
        # the crash: a superhero landing, fist to the ground
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -1.3, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.15, -0.9, -0.4, 1),
                  L=(-0.85, 0.1, 0.3, 1), feet=kneel("R")), ease="linear", hitstop=0.34, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.9, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=45, width=5.0, count=4, dur=1.1, color="main"),
              FX("ring", anchor="feet", radius=30, width=3.0, dur=1.0, color="accent", delay=0.1),
              FX("pillar", anchor="feet", radius=12, height=150, dur=1.0, color="main"),
              FX("burst", anchor="feet", size=9.0, count=55, dur=1.4, color="accent", motif="drop"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="main"),
              FX("debris", anchor="feet", count=24, size=2.4, dur=1.6),
              FX("shake", intensity=1.3, dur=0.9)]),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -1.25, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.15, -0.9, -0.38, 0.98),
                 L=(-0.85, 0.1, 0.3, 0.98), feet=kneel("R")), hold=0.7, tremble=1.0),
        # kneeling, looking at his bare arms as the last feathers drift down
        K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -1.15, 0), ut=(-6, 0, 0), head=(24, 0, 0), R=(0.3, -0.2, -0.7, 0.72),
                 L=(-0.3, -0.2, -0.7, 0.72), rw=(0, 0, -60), lw=(0, 0, 60), feet=kneel("R")), ease="inout",
          hold=0.8,
          fx=[_feathers("root", 6.0, 40, 2.4),
              FX("zone", anchor="feet", radius=45, dur=2.4, color="accent")]),
    ], notes="The sun halo, a glory climb, the wings come apart, a comet dive, a superhero crash, bare arms."),
    strike=strike("circle", knock="back", power=25, at="VFX_Ultimate", radius=45, centre=0),
    motion=leap("VFX_Fall", "Impact", 60, 6),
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
             L=(-0.95, 0.15, -0.1, 1), feet=kneel("L")), ease="inout", hold=0.4,
      fx=[FX("darken", intensity=0.4, dur=8.0),
          _feathers("root", 4.0, 26, 1.8)]),
    # sealing each wing: the left hand runs along the right arm, then the right hand along the left
    K(0.45, S(lt=(-4, -14, 0), lt_p=(0, -1.2, 0), ut=(0, -16, 0), head=(6, -30, 0), R=(0.95, 0.15, -0.15, 1),
              L=(0.85, 0.2, -0.45, 0.95), feet=kneel("L")), ease="inout", hold=0.25,
      fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.8, color="main", motif="drop")]),
    K(0.45, S(lt=(-4, 14, 0), lt_p=(0, -1.2, 0), ut=(0, 16, 0), head=(6, 30, 0), L=(-0.95, 0.15, -0.15, 1),
              R=(-0.85, 0.2, -0.45, 0.95), feet=kneel("L")), ease="inout", hold=0.25,
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.8, color="main", motif="drop")]),
    # one slow giant wingbeat lifts him off the ground
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-8, 0, 0), feet=tiptoe(0.55), **WINGS_UP),
      ease="inout", hold=0.15),
    K(0.5, S(lt=(-4, 0, 0), lt_p=(0, 2.0, 0), ut=(-2, 0, 0), head=(-4, 0, 0), legs=POINTED, air=True, **WINGS_DOWN),
      ease="out", mark="VFX_Windup",
      fx=[FX("ring", anchor="feet", radius=16, width=2.0, dur=0.7, color="second"),
          _feathers("feet", 4.0, 30, 1.6)]),
    # he reaches up and touches the sun: the change
    K(0.4, S(lt=(10, 0, 0), lt_p=(0, 3.3, 0), ut=(12, 0, 0), head=(-22, 0, 0), R=(0.15, 1, 0.0, 1),
             L=(-0.85, 0.25, 0.1, 1), legs=POINTED, air=True), ease="out", hold=0.3, tremble=1.0,
      mark=["ModelSwap", "VFX_Awaken"],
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
                       **WINGS), 360), ease="out",
      fx=[FX("trail", anchor="root", dur=0.8, width=4.0, afterimages=4, color="main"),
          _feathers("root", 3.0, 20, 2.0)]),
    # lands ready, wings half open
    K(0.4, _pitched(S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.85, 0.1, 0.25, 1),
                      L=(-0.85, 0.1, 0.25, 1), feet=lunge("L", 1.1)), 360), ease="in", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="main")]),
    K(0.4, _pitched(REST, 360), ease="inout"),
], end_rest=False, notes="Fitted with wings and sealing them, one giant wingbeat, touches the sun (the change), a backflip.")

KIT = Kit("Icarus", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
