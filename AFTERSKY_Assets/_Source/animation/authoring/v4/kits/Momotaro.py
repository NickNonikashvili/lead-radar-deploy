"""Momotaro (Fable, katana: the Peach Boy, a cheerful leader of a dog, a monkey and a pheasant; the left hand joins the
hilt for two-handed cuts or signals to his companions). v5: staged moves, recasts, tails, contact hitstop, sound cues.

  M1   Peach-steel cuts: a two-handed hopping thrust, a jumping flat cut, a jump-down cut onto one knee, and the
       finisher: a forward somersault that lands in a falling cut.
  Z    Donburako, Donburako: one sway with an ear to the river, a low skimming slash that sends the giant peach
       bobbing away, two bobs to the drum as it bumps along | recast: Blossom Burst (the chiburi bursts the peach
       wherever it is) | tail: the sword back on his shoulder, bobbing to the drum.
  X    The Iron Gate of Onigashima: the 0.35 s jodan raise with the knee up, a stomping overhead cut that splits a
       32-stud line | recast on hit: Throw Open the Gate (both doors flung wide down the line) | tail: arms wide, hasso.
  C    Strength of a Hundred: a dumpling from the pouch (eaten at 0.4 s), the blossom aura flares, one sumo shiko
       stomp | recast: Blossom Smash (spring out of the squat into the leaping two-handed smash) | tail: the second
       shiko stomp as the aura settles.
  V    The Ogre Chief Bows: the sword levelled at the target (0.6 s), three signals (dog, pheasant, monkey), 'kneel!'
       | tail: a courteous bow in return and the treasure bursting out.
  F    Storming Onigashima: the 'Best in Japan' banner raised and planted (1.0 s tell, super armour), the war drum,
       three companions sent in, sheathe and crouch, a leaping spinning draw-cut across the circle at 4 s | tail:
       chiburi, resheathe.
  Awaken  Home with the Ogres' Treasure: curled up inside the peach, it trembles, he bursts out in a star jump (the
       change), hauls the treasure cart's rope, raises the katana to the dawn, and settles into hasso.
  Extras  StrongSmash (the stored Peach-Strong smash on his next M1), DumplingToss (a hold aimed at an ally),
       PouchPat (upper-body tell: a dumpling grows back), PeachBrace (passive: half knockback from bigger foes).
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- flip workaround (see The_Frog_Prince.py): after a flip=+-360 beat the library keeps the 360 pitch offset, so later
# poses and the auto closing REST are solved airborne with tucked legs; planted() bakes grounded legs into the spec.
_CTX = Ctx("Fable", "katana")
_LEGJ = ("RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot")


def planted(spec):
    P, _ = solve(spec, _CTX)
    out = dict(spec, legs={j: tuple(P[j]["r"]) for j in _LEGJ})
    out["lt_p"] = tuple(P["LowerTorso"].get("p", (0, 0, 0)))
    return out


END = planted(REST)

# the sword resting on his right shoulder, blade back
SHOULDER = dict(R=(0.45, 0.45, -0.2, 0.5), aim=(0.1, 0.2, 1), rw=(0, 0, 0))
# two-handed jodan: both hands overhead, the blade laid back
JODAN = dict(R=(0.25, 0.85, -0.1, 0.85), aim=(0.0, 0.4, 0.9), L=(0.1, 0.85, -0.12, 0.8), lw=(0, 0, 0))
# iai: right hand on the hilt at the left hip, blade sheathed back
IAI = dict(R=(-0.5, -0.8, -0.2, 0.62), aim=(0.3, -0.25, 1), L=(-0.35, -0.75, 0.05, 0.55), lw=(0, 0, 0))
# hasso: the sword held upright by the right shoulder in both hands
HASSO = S(lt=(-4, -16, 0), lt_p=(0, -0.5, 0), ut=(0, -10, 0), R=(0.4, 0.35, -0.5, 0.5), aim=(0.05, 1, 0.12),
          L=(0.65, 0.25, -0.6, 0.6), lw=(0, 0, 0), feet=lunge("L", 1.0))

_FLIP_LAND = planted(S(lt=(-26, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.15, -0.35, -0.9, 1),
                       aim=(0.0, -0.55, -0.85), L=(-0.7, -0.1, 0.4, 0.95), lw=(0, 0, 0), feet=lunge("L", 1.45)))

# =========================================================================================== M1: peach-steel cuts
M1 = [
    # 1. two-handed hopping thrust
    Clip([
        K(0.12, S(lt=(4, -16, 0), lt_p=(0, -0.55, 0.1), ut=(2, -14, 0), R=(0.5, -0.4, 0.25, 0.6), aim=(-0.05, 0.1, -1),
                  L=(0.45, -0.55, -0.1, 0.6), lw=(0, 0, 0), feet=stand(0.7))),
        K(0.09, S(lt=(-6, -12, 0), lt_p=(0, 0.75, 0), ut=(-2, -12, 0), R=(0.45, -0.35, 0.15, 0.62),
                  aim=(-0.05, 0.12, -1), L=(0.45, -0.5, -0.15, 0.62), lw=(0, 0, 0), feet=air(0.6, 0.6), legs=TUCK,
                  air=True), ease="inout"),
        K(0.07, S(lt=(-22, -8, 0), lt_p=(0, -0.8, 0), ut=(-8, -6, 0), head=(10, 0, 0), R=(0.2, -0.05, -0.95, 0.95),
                  aim=(-0.12, 0.28, -1), L=(0.15, -0.1, -0.95, 0.88), lw=(0, 0, 0), feet=lunge("L", 1.6)),
          ease="in", snap=0.2, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("cone", anchor="front", dist=1, length=11, angle=20, dur=0.35, color="main"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.45, color="accent", motif="petal")]),
        K(0.16, S(lt=(-18, -8, 0), lt_p=(0, -0.75, 0), ut=(-6, -6, 0), head=(8, 0, 0), R=(0.2, -0.08, -0.9, 0.92),
                  aim=(-0.12, 0.3, -1), L=(0.15, -0.12, -0.9, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.55)), hold=0.08),
    ], notes="Two-handed hopping thrust: a skip forward and the point driven in on landing."),
    # 2. jumping flat cut, left to right
    Clip([
        K(0.1, S(lt=(-14, 26, 0), lt_p=(0, -0.8, 0), ut=(-6, 26, 0), R=(-0.45, 0.0, -0.5, 0.6), aim=(-0.85, 0.05, 0.4),
                 L=(-0.3, -0.1, -0.5, 0.55), lw=(0, 0, 0), feet=squat(0.9))),
        K(0.08, S(lt=(-6, 22, 0), lt_p=(0, 0.9, 0), ut=(-2, 22, 0), R=(-0.45, 0.05, -0.5, 0.6), aim=(-0.85, 0.05, 0.35),
                  L=(-0.3, -0.05, -0.5, 0.55), lw=(0, 0, 0), feet=air(0.6, 0.8), legs=TUCK, air=True), ease="inout"),
        K(0.04, S(lt=(-4, 4, 0), lt_p=(0, 1.3, 0), ut=(0, 2, 0), R=(0.15, 0.05, -0.9, 0.9), aim=(0.0, 0.05, -1),
                  L=(-0.6, 0.1, -0.4, 0.8), lw=(0, 0, 0), feet=air(0.6, 0.8), legs=TUCK, air=True), ease="linear"),
        K(0.05, S(lt=(-4, -20, 0), lt_p=(0, 1.3, 0), ut=(0, -26, 0), R=(0.8, 0.1, -0.45, 0.95), aim=(0.85, 0.0, -0.5),
                  L=(-0.85, 0.15, 0.2, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.8), legs=TUCK, air=True),
          snap=0.14, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("slash", anchor="root", radius=10, arc=200, tilt=0, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=1.4, count=12, dur=0.45, color="accent", motif="petal")]),
        K(0.14, S(lt=(-16, -18, 0), lt_p=(0, -0.8, 0), ut=(-6, -22, 0), R=(0.75, -0.05, -0.45, 0.95),
                  aim=(0.8, -0.1, -0.5), L=(-0.8, 0.0, 0.2, 0.9), lw=(0, 0, 0), feet=squat(0.95)),
          ease="in", mark="Land", hold=0.08),
    ], notes="Springs up from a crouch and cuts flat left to right in the air, landing low."),
    # 3. jump-down cut onto one knee
    Clip([
        K(0.07, S(lt=(-12, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), R=(0.3, 0.1, -0.85, 0.8), aim=(0.0, 0.7, -0.6),
                  L=(0.1, 0.1, -0.9, 0.75), lw=(0, 0, 0), feet=squat(0.85))),
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, 1.3, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.3, 0.85, 0.1, 0.85),
                  aim=(0.05, 0.5, 0.85), L=(0.15, 0.85, 0.05, 0.8), lw=(0, 0, 0), feet=air(0.5, 0.6), legs=TUCK,
                  air=True), ease="inout"),
        K(0.04, S(lt=(-4, 0, 0), lt_p=(0, 0.9, 0), ut=(0, 0, 0), R=(0.2, 0.5, -0.8, 0.9), aim=(0.0, 0.6, -0.8),
                  L=(0.05, 0.5, -0.8, 0.85), lw=(0, 0, 0), feet=air(0.5, 0.6), legs=TUCK, air=True), ease="linear"),
        K(0.08, S(lt=(-24, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.15, -0.4, -0.9, 1),
                  aim=(0.0, -0.6, -0.8), L=(0.0, -0.42, -0.9, 0.92), lw=(0, 0, 0), feet=kneel("R")),
          ease="in", snap=0.15, hitstop=0.08, hit=True, mark=["ComboWindow@+0.1"],
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=88, spin=-1, width=1.2, dur=0.22, color="main"),
              FX("ring", anchor="front", dist=4, radius=6, dur=0.35, width=1.0, color="accent"),
              FX("cracks", anchor="front", dist=4, radius=9, dur=1.2, color="main")]),
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.15, -0.45, -0.85, 0.98),
                  aim=(0.0, -0.62, -0.78), L=(0.0, -0.47, -0.85, 0.9), lw=(0, 0, 0), feet=kneel("R")), hold=0.1),
    ], notes="Leaps with the blade raised in both hands and cuts straight down onto one knee."),
    # 4. finisher: a forward somersault that lands in a falling cut
    Clip([
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), R=(0.5, -0.5, 0.25, 0.8), aim=(0.25, -0.3, 0.9),
                 L=(-0.5, -0.5, 0.25, 0.8), lw=(0, 0, 0), feet=squat(0.9))),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, 1.7, 0), ut=(-6, 0, 0), R=(0.4, -0.2, -0.5, 0.6), aim=(0.1, 0.6, 0.8),
                 L=(-0.4, -0.2, -0.5, 0.6), lw=(0, 0, 0), feet=air(0.5, 1.0), legs=TUCK, air=True), ease="inout"),
        K(0.24, S(lt=(-4, 0, 0), lt_p=(0, 2.3, 0), ut=(0, 0, 0), R=(0.3, 0.8, 0.0, 0.85), aim=(0.05, 0.4, 0.9),
                  L=(-0.6, 0.3, -0.2, 0.8), lw=(0, 0, 0), feet=air(0.5, 1.0), legs=TUCK, air=True),
          flip=-360, ease="linear",
          fx=[FX("trail", anchor="tip", dur=0.4, width=2.0, afterimages=3, color="main")]),
        K(0.05, dict(_FLIP_LAND, lt=(-8, 0, 0), lt_p=(0, 1.0, 0), ut=(-2, 0, 0), head=(4, 0, 0),
                     R=(0.2, 0.5, -0.8, 0.9), aim=(0.0, 0.6, -0.8), L=(-0.6, 0.2, -0.3, 0.8), air=True),
          ease="linear"),
        K(0.08, _FLIP_LAND,
          ease="in", snap=0.18, hitstop=0.09, hit=True, mark=["ComboWindow@+0.1", "Land"],
          fx=[FX("slash", anchor="root", radius=10, arc=180, tilt=85, spin=-1, width=1.6, dur=0.25, color="main",
                 particles=True),
              FX("ring", anchor="front", dist=4, radius=8, dur=0.4, width=1.2, color="accent"),
              FX("burst", anchor="front", dist=4, size=2.2, count=22, dur=0.6, color="accent", motif="petal"),
              FX("shake", intensity=0.3, dur=0.15)]),
        K(0.14, planted(S(lt=(-22, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(12, 0, 0),
                          R=(0.15, -0.4, -0.85, 0.98), aim=(0.0, -0.6, -0.8), L=(-0.7, -0.15, 0.4, 0.95),
                          lw=(0, 0, 0), feet=lunge("L", 1.4))), hold=0.06),
        K(0.16, planted(S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), R=(0.3, -0.6, -0.45, 0.9),
                          aim=(0.2, -0.4, -0.9), L=(-0.4, -0.7, 0.2, 0.9), lw=(0, 0, 0), feet=lunge("L", 0.8))),
          ease="inout"),
        K(0.26, END, ease="inout"),
    ], end_rest=False, notes="A forward somersault from a crouch, landing in a falling vertical cut."),
]


# =========================================================================================== Z: Donburako, Donburako
# Stage 1 (ends ~1.2 s): one sway with an ear to the river (river + drum: the warning), the low skimming slash sends the
# peach bobbing off (Release 0.7 s), two bobs to the drum as it bumps the first enemies (light, 0.2 s flinch).
# Recast (0.8 s): Blossom Burst - the chiburi bursts the peach wherever it is (12 studs, pops up 6). Without the recast
# the peach rolls the full 40 studs and bursts there by itself (game code), and the 20% refund is kept.
_BOB_UP = S(lt=(0, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, 6), head=(-4, 0, 10), L=(-0.6, -0.3, -0.4, 0.8), lw=(0, 0, 0),
            feet=stand(0.7), **SHOULDER)
_BOB_DOWN = S(lt=(-6, 0, -8), lt_p=(0, -0.6, 0), ut=(-2, 0, -6), head=(6, 0, -10), L=(-0.6, -0.3, -0.4, 0.8),
              lw=(0, 0, 0), feet=stand(0.7), **SHOULDER)
Z = Move(
    tap=Clip([
        # an ear cupped to the river, sword on his shoulder, swaying with the current
        K(0.22, S(lt=(-4, 10, 8), lt_p=(0, -0.45, 0), ut=(-2, 10, 6), head=(6, 20, 18), L=(-0.45, 0.75, 0.1, 0.42),
                  lw=(0, 0, 0), feet=stand(0.7), **SHOULDER), ease="inout", hold=0.06,
          sfx=["momotaro/river", SFX("momotaro/drum", delay=0.12)],
          fx=[FX("ring", anchor="front", dist=8, radius=6, dur=0.8, width=0.8, color="second"),
              FX("burst", anchor="front", dist=10, size=1.6, count=12, dur=0.8, color="main", motif="drop")]),
        # gather: low, the blade trailing back by his right foot
        K(0.22, S(lt=(-20, -24, 0), lt_p=(0, -0.85, 0), ut=(-8, -20, 0), head=(12, 20, 0), R=(0.55, -0.55, 0.4, 0.85),
                  aim=(0.4, -0.5, 0.75), L=(-0.6, -0.2, -0.5, 0.85), lw=(0, 0, 0), feet=wide(1.05)),
          ease="inout", label="gather", hold=0.1, tremble=1.2,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, color="main")]),
        K(0.04, S(lt=(-22, -6, 0), lt_p=(0, -0.88, 0), ut=(-8, -4, 0), head=(12, 6, 0), R=(0.45, -0.55, -0.45, 0.9),
                  aim=(0.35, -0.55, -0.75), L=(-0.65, -0.15, -0.3, 0.85), lw=(0, 0, 0), feet=wide(1.05)),
          ease="linear"),
        # the low skimming slash: the giant peach goes bobbing off along the ground
        K(0.08, S(lt=(-24, 16, 0), lt_p=(0, -0.9, 0), ut=(-10, 18, 0), head=(14, -16, 0), R=(-0.3, -0.5, -0.8, 1),
                  aim=(-0.5, -0.45, -0.75), L=(-0.85, 0.1, 0.2, 0.9), lw=(0, 0, 0), feet=wide(1.1)),
          snap=0.16, hitstop=0.06, hit=True, label="release", mark="Release",
          fx=[FX("projectile", anchor="front", dist=2, size=6.8, range=40, speed=36, trail=True, impact=True,
                 color="main"),
              FX("slash", anchor="root", radius=9, arc=170, tilt=4, spin=1, width=1.6, dur=0.25, color="second"),
              FX("burst", anchor="front", dist=3, size=2.4, count=20, dur=0.7, color="accent", motif="petal")]),
        # up onto his feet with the sword back on his shoulder, bobbing to the drum as the peach bumps along
        K(0.2, _BOB_UP, ease="inout", hit=True, sfx=["momotaro/peach_bump"],
          fx=[FX("ring", anchor="front", dist=10, radius=7, dur=0.4, width=1.0, color="main")]),
        K(0.2, _BOB_DOWN, ease="inout", hit=(-0.1, 0.0), sfx=["momotaro/peach_bump"],
          fx=[FX("ring", anchor="front", dist=18, radius=7, dur=0.4, width=1.0, color="main")]),
        Cut("Blossom Burst", window=0.8,
            strike=strike("circle", knock="up", power=8, radius=12, origin="peach", launch=6),
            notes="Burst the peach now, wherever it is: a 12-stud blossom shower that pops everyone up 6 studs. "
                  "Otherwise it rolls the full 40 studs and bursts there."),
        # chiburi: the blade flicked down and out - the peach splits open
        K(0.1, S(lt=(-10, -14, 0), lt_p=(0, -0.6, 0), ut=(-4, -16, 0), head=(6, 14, 0), R=(0.75, -0.45, -0.35, 1),
                 aim=(0.65, -0.6, -0.45), L=(-0.5, -0.6, -0.2, 0.75), lw=(0, 0, 0), feet=stand(0.75)),
          snap=0.2, tier="Heavy", payoff=True, hit=True, sfx=["momotaro/peach_burst"],
          fx=[FX("burst", anchor="front", dist=24, size=6.0, count=50, dur=1.4, color="accent", motif="petal"),
              FX("ring", anchor="front", dist=24, radius=12, dur=0.7, width=2.4, count=2, color="main"),
              FX("pillar", anchor="front", dist=24, radius=6, height=50, dur=0.7, color="second"),
              FX("burst", anchor="tip", size=1.2, count=10, dur=0.4, color="second", motif="drop")]),
        K(0.2, S(lt=(-8, -12, 0), lt_p=(0, -0.55, 0), ut=(-2, -14, 0), head=(4, 12, 0), R=(0.75, -0.5, -0.3, 1),
                 aim=(0.65, -0.62, -0.42), L=(-0.5, -0.6, -0.2, 0.75), lw=(0, 0, 0), feet=stand(0.75)), hold=0.12),
        Tail("Petals come down while he puts the sword back on his shoulder and bobs once more to the drum."),
        K(0.3, _BOB_UP, ease="inout", hold=0.1, sfx=["momotaro/drum"],
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="accent", motif="petal")]),
        K(0.3, tweak(_BOB_DOWN, lt_p=(0, -0.45, 0)), ease="inout", hold=0.15),
    ], notes="Ear to the river, a low skimming slash sends the peach bobbing off, two bobs to the drum as it bumps "
             "along (stage 1, 1.2 s); recast: Blossom Burst, the chiburi bursts it; tail: bobbing to the drum."),
    strike=strike("line", knock="none", power=3, reach=40, width=8),
    release_strike=strike("point", knock="none", power=4, radius=4, centre=40, root=0.8, reveal=5),
    hold_fx=[FX("charge", anchor="tip", size=1.8, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=0.8, count=4, dur=0.4, loop=True, color="accent", motif="petal")],
)

# =========================================================================================== X: The Iron Gate of Onigashima
# Stage 1 (ends ~0.75 s): the jodan raise with the right knee up (the design's 0.35 s raise: the cut lands at 0.37 s),
# the stomping overhead cut splits a 32-stud line (guard break, 0.7 s stun), held low.
# Recast, on hit only (0.7 s): Throw Open the Gate - he grips the two doors and flings them wide: a blast down the same
# line that knocks the stunned targets back (and into walls). It trades the stun for damage and distance.
X = Move(
    tap=Clip([
        # the two-handed jodan raise: iron chains rattle (the warning)
        K(0.15, S(lt=(6, -8, 0), lt_p=(0, -0.4, 0), ut=(8, -6, 0), head=(-6, 0, 0), feet=lunge("L", 1.0), **JODAN),
          ease="inout", label="gather", sfx=["momotaro/gate_raise"],
          fx=[FX("charge", anchor="tip", size=3.0, dur=0.4, color="main"),
              FX("aura", anchor="root", size=1.6, dur=0.8, color="second")]),
        # the right knee comes up for the stomp
        K(0.11, S(lt=(10, -4, 0), lt_p=(0, -0.2, 0), ut=(10, -4, 0), head=(-8, 0, 0), feet=one_leg("L", 1.0),
                  legs=knee_lift("R", 95, -95), **JODAN), ease="inout", label="release"),
        K(0.05, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(0, 0, 0), R=(0.15, 0.45, -0.85, 0.9), aim=(0.0, 0.5, -0.85),
                  L=(0.0, 0.42, -0.85, 0.85), lw=(0, 0, 0), feet=one_leg("L", 0.7), legs=knee_lift("R", 80, -70)),
          ease="linear"),
        # STOMP: the overhead cut into the ground splits a line of force
        K(0.06, S(lt=(-28, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.1, -0.5, -0.85, 1),
                  aim=(0.0, -0.8, -0.6), L=(-0.05, -0.52, -0.85, 0.94), lw=(0, 0, 0), feet=lunge("R", 1.45)),
          ease="in", snap=0.15, tier="Heavy", hit=True,
          fx=[FX("hero", shape="wall", anchor="front", dist=18, size=30, strike=0.1, dur=3.0, color="main",
                 color2="second"),
              FX("spikes", anchor="front", dist=2, pattern="line", length=32, count=10, height=8, dur=1.2,
                 color="second"),
              FX("cracks", anchor="front", dist=16, radius=16, dur=2.0, color="main"),
              FX("burst", anchor="front", dist=4, size=3.0, count=30, dur=0.8, color="main", motif="spark"),
              FX("shake", intensity=0.7, dur=0.35)]),
        K(0.2, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.1, -0.52, -0.83, 1),
                 aim=(0.0, -0.82, -0.58), L=(-0.05, -0.54, -0.83, 0.94), lw=(0, 0, 0), feet=lunge("R", 1.45)),
          hold=0.12, tremble=1.4),
        Cut("Throw Open the Gate", window=0.7, on_hit=True,
            strike=strike("cone", knock="back", power=8, reach=32, angle=30),
            notes="On hit: grip the gate's two doors and fling them wide - a blast down the same line knocks the "
                  "stunned targets 14 studs back (a wall-splat into walls), ending their stun early."),
        # he takes hold of the gate's two doors...
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.2, 0.1, -0.9, 0.8),
                 aim=(0.1, 0.9, -0.3), L=(-0.2, 0.1, -0.9, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.2)), ease="inout",
          tremble=1.0),
        # ...and throws them wide open
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.55, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.95, 0.2, -0.2, 0.95),
                  aim=(0.5, 0.8, -0.3), L=(-0.95, 0.2, -0.2, 0.95), lw=(0, 0, 0), feet=lunge("R", 1.2)),
          snap=0.15, hitstop=0.12, payoff=True, hit=True, sfx=["momotaro/gate_swing"],
          fx=[FX("cone", anchor="front", dist=1, length=32, angle=30, dur=0.6, color="second"),
              FX("ring", anchor="front", dist=16, radius=10, dur=0.6, width=2.0, color="main"),
              FX("burst", anchor="front", dist=16, size=4.0, count=34, dur=1.0, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.15, color="core")]),
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.5, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.95, 0.15, -0.25, 0.95),
                 aim=(0.5, 0.78, -0.35), L=(-0.95, 0.15, -0.25, 0.95), lw=(0, 0, 0), feet=lunge("R", 1.2)),
          hold=0.1),
        Tail("Arms still flung wide while the gate's light fades, then the sword back up into hasso."),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.5, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.9, 0.1, -0.3, 0.95),
                 aim=(0.5, 0.75, -0.4), L=(-0.9, 0.1, -0.3, 0.95), lw=(0, 0, 0), feet=lunge("R", 1.1)),
          ease="inout", hold=0.3,
          fx=[FX("burst", anchor="front", dist=18, size=3.0, count=22, dur=1.6, color="main", motif="spark")]),
        K(0.35, tweak(HASSO, feet=lunge("R", 1.0)), ease="inout", hold=0.2),
    ], notes="The jodan raise with the knee up, a stomping overhead cut splits a 32-stud line (stage 1, 0.75 s); "
             "recast on hit: Throw Open the Gate; tail: arms wide, then hasso."),
    strike=strike("line", knock="none", power=9, reach=32, width=6),
    release_strike=strike("point", knock="none", power=0, at="Land", radius=6, damage=False, steal_buff=1,
                          monkey_s=12),
    release_motion=leap("VFX_Swing", "Land", 40, 12),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="second")],
)

# Hold (feed the Monkey): the Monkey drops onto his raised left arm, grabs the sleeve and swings him 40 studs to a wall
# top or an enemy (release_motion: a leap from VFX_Swing to Land); as he lands it scratches whoever is there (one buff
# stolen, no damage) and stays 12 s.
_SWING_LEGS = {"RightUpperLeg": (60, 0, 6), "RightLowerLeg": (-30, 0, 0), "LeftUpperLeg": (45, 0, -6),
               "LeftLowerLeg": (-45, 0, 0)}
X.release = Clip([
    K(0, S(lt=(6, -8, 0), lt_p=(0, -0.4, 0), ut=(8, -6, 0), head=(-6, 0, 0), feet=lunge("L", 1.0), **JODAN)),
    # the Monkey drops onto his raised left arm and grabs the sleeve; the sword comes down onto his shoulder
    K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 10, 0), head=(-18, -10, 0), L=(-0.2, 1, -0.2, 0.95),
              lw=(0, 0, 0), feet=tiptoe(0.6), **SHOULDER), ease="inout", label="release", tremble=0.8,
      sfx=["momotaro/chatter"],
      fx=[FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.6, color="second", motif="spark"),
          FX("ring", anchor="hand_l", radius=2, dur=0.4, width=0.6, air=True, color="second")]),
    # yanked off his feet
    K(0.1, S(lt=(-18, 0, 0), lt_p=(0, 1.1, 0), ut=(-6, 0, 0), head=(-12, 0, 0), L=(-0.1, 1, -0.4, 1), lw=(0, 0, 0),
             feet=air(0.4, 0.6), legs=TUCK, air=True, **SHOULDER), ease="out", mark="VFX_Swing",
      sfx=["shared/launch"],
      fx=[FX("trail", anchor="root", dur=0.9, width=2.6, afterimages=5, color="second"),
          FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="second", motif="leaf")]),
    # the swing: hanging from the Monkey's grip, legs swung through under him
    K(0.3, S(lt=(14, 0, 0), lt_p=(0, 2.2, 0), ut=(6, 0, 0), head=(-16, 0, 0), L=(0.0, 1, -0.15, 1), lw=(0, 0, 0),
             feet=air(0.4, 0.3), legs=_SWING_LEGS, air=True, **SHOULDER), ease="inout",
      fx=[FX("trail", anchor="hand_l", dur=0.5, width=1.6, afterimages=4, color="second")]),
    # let go at the top: knees tucked, the free hand out for balance
    K(0.18, S(lt=(-8, 0, 0), lt_p=(0, 1.7, 0), ut=(-4, 0, 0), head=(4, 0, 0), L=(-0.85, 0.3, 0.1, 0.9), lw=(0, 0, 0),
              feet=air(0.4, 0.6), legs=TUCK, air=True, **SHOULDER), ease="inout"),
    # down in a crouch on the wall top or beside the enemy: the Monkey leaps off and scratches
    K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.55, -0.6, -0.25, 0.85),
              aim=(0.4, -0.3, -0.85), rw=(0, 0, 0), L=(-0.6, -0.7, 0.1, 0.8), lw=(0, 0, 0), feet=squat(1.1)),
      ease="in", hit=True, mark="Land", sfx=["momotaro/chatter"],
      fx=[FX("burst", anchor="feet", size=2.4, count=20, dur=0.7, color="main", motif="leaf"),
          FX("ring", anchor="feet", radius=6, dur=0.5, width=1.2, color="second"),
          FX("burst", anchor="front", dist=4, size=1.8, count=14, dur=0.5, color="second", motif="spark")]),
    K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.55, -0.6, -0.25, 0.85),
              aim=(0.4, -0.3, -0.85), rw=(0, 0, 0), L=(-0.6, -0.6, 0.1, 0.8), lw=(0, 0, 0), feet=squat(1.1)),
      hold=0.1),
    K(0.4, tweak(HASSO, feet=lunge("L", 1.0)), ease="inout", hold=0.2),
], notes="Hold (feed the Monkey): the Monkey grabs his raised left sleeve and swings him 40 studs; he lets go at the "
         "top, lands in a crouch as it scratches, and rises into hasso.")


# =========================================================================================== C: Strength of a Hundred
# Stage 1 (ends ~1.07 s): a dumpling from the pouch, eaten at 0.4 s (Peach-Strong starts: the blossom aura flares),
# one sumo shiko stomp into a deep squat that shoves off anyone within 6 studs (new). Recast (0.7 s): Blossom Smash -
# spring out of the squat into the leaping two-handed smash (12 studs, 0.8 s knockdown). Without the recast the smash waits on his next hit for 6 s
# (StrongSmash) and the 20% refund is kept.
_LOW_SWORD = dict(R=(0.55, -0.6, -0.25, 0.85), aim=(0.4, -0.3, -0.85), rw=(0, 0, 0))
_SHIKO_SQUAT = S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(10, 0, 0), L=(-0.35, -0.85, -0.3, 0.9),
                 lw=(0, 0, 0), feet=squat(1.2), **_LOW_SWORD)
C = Move(
    tap=Clip([
        # a dumpling from the pouch at his hip...
        K(0.2, S(lt=(-10, 14, 0), lt_p=(0, -0.45, 0), ut=(-8, 14, 0), head=(-18, 10, 0), L=(-0.4, -0.75, 0.1, 0.6),
                 lw=(0, 0, 0), feet=stand(0.7), **_LOW_SWORD), ease="inout"),
        # ...popped into his mouth (0.4 s: the design's eat)
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-12, 0, 0), L=(0.3, 0.6, -0.7, 0.4),
                 lw=(0, 0, 0), feet=stand(0.7), **_LOW_SWORD), ease="inout", sfx=["momotaro/chomp"],
          fx=[FX("burst", anchor="head", size=1.2, count=10, dur=0.5, color="accent", motif="petal")]),
        # chewing happily as the blossom aura opens around him: Peach-Strong
        K(0.15, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-8, 0, -8), L=(-0.4, -0.5, -0.4, 0.7),
                  lw=(0, 0, 0), feet=stand(0.7), **_LOW_SWORD), ease="inout", sfx=["momotaro/blossom_flare"],
          fx=[FX("aura", anchor="root", size=2.0, dur=6.0, persist=True, color="main"),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.2, color="main", motif="petal"),
              FX("flash", intensity=0.25, dur=0.12, color="main")]),
        # shiko: the right leg swung high out to the side...
        K(0.22, S(lt=(-6, 0, 18), lt_p=(0, -0.45, 0), ut=(-4, 0, -10), head=(0, 0, -10), L=(-0.4, -0.85, -0.25, 0.9),
                  lw=(0, 0, 0), feet=one_leg("L", 1.0),
                  legs={"RightUpperLeg": (40, 0, 52), "RightLowerLeg": (-45, 0, 0)}, **_LOW_SWORD), ease="inout",
          hold=0.1),
        # ...and stamped down into a deep squat (new: the stomp shoves off anyone within 6 studs): ready to smash
        K(0.1, _SHIKO_SQUAT, ease="in", hitstop=0.06, hit=True, label="gather", sfx=["momotaro/shiko"],
          fx=[FX("ring", anchor="feet", radius=12, dur=0.5, width=1.6, color="main"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.8, color="second", motif="leaf"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.1, tweak(_SHIKO_SQUAT, ut=(-2, 0, 0), head=(4, 0, 0))),
        Cut("Blossom Smash", window=0.7,
            strike=strike("circle", knock="down", power=10, radius=12, centre=3),
            motion=leap("VFX_Jump", "Impact", 10, 5),
            notes="Spend the smash now: spring out of the squat 10 studs and bring the blade down two-handed - a "
                  "12-stud blossom smash, 0.8 s knockdown. Otherwise it waits on his next hit."),
        # the leap, the blade raised in both hands
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, 2.2, 0), ut=(8, 0, 0), head=(-10, 0, 0), feet=air(0.5, 0.8), legs=TUCK,
                 air=True, **JODAN), ease="inout", label="release", mark="VFX_Jump",
          fx=[FX("trail", anchor="root", dur=0.5, width=2.6, afterimages=3, color="main")]),
        K(0.06, S(lt=(-4, 0, 0), lt_p=(0, 1.4, 0), ut=(0, 0, 0), R=(0.15, 0.45, -0.85, 0.9), aim=(0.0, 0.5, -0.85),
                  L=(0.0, 0.42, -0.85, 0.85), lw=(0, 0, 0), feet=air(0.5, 0.6), legs=TUCK, air=True), ease="linear"),
        # the blossom smash
        K(0.08, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.1, -0.55, -0.82, 1),
                  aim=(0.0, -0.85, -0.5), L=(-0.05, -0.57, -0.82, 0.94), lw=(0, 0, 0), feet=squat(1.2)),
          ease="in", snap=0.15, tier="Heavy", hit=True, mark="Impact",
          fx=[FX("ring", anchor="front", dist=3, radius=12, dur=0.7, width=3.0, count=2, color="main"),
              FX("burst", anchor="front", dist=3, size=6.0, count=50, dur=1.4, color="main", motif="petal"),
              FX("pillar", anchor="front", dist=3, radius=7, height=70, dur=0.8, color="accent"),
              FX("cracks", anchor="front", dist=3, radius=12, dur=1.8, color="main"),
              FX("shake", intensity=0.75, dur=0.4)]),
        K(0.25, S(lt=(-24, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.1, -0.57, -0.8, 1),
                  aim=(0.0, -0.86, -0.48), L=(-0.05, -0.6, -0.8, 0.94), lw=(0, 0, 0), feet=squat(1.2)), hold=0.15,
          tremble=1.0),
        Tail("He rises out of the smash and stamps the second shiko as the petals settle."),
        # the left leg swung high...
        K(0.3, S(lt=(-6, 0, -18), lt_p=(0, -0.45, 0), ut=(-4, 0, 10), head=(0, 0, 10), L=(-0.4, -0.7, -0.4, 0.85),
                 lw=(0, 0, 0), feet=one_leg("R", 1.0),
                 legs={"LeftUpperLeg": (40, 0, -52), "LeftLowerLeg": (-45, 0, 0)}, **_LOW_SWORD), ease="inout",
          hold=0.1),
        # ...stamped down
        K(0.1, _SHIKO_SQUAT, ease="in", sfx=["momotaro/shiko"],
          fx=[FX("ring", anchor="feet", radius=14, dur=0.5, width=1.8, color="main"),
              FX("burst", anchor="root", size=3.0, count=24, dur=1.8, color="main", motif="petal")]),
        K(0.3, tweak(_SHIKO_SQUAT, lt=(-8, 0, 0), lt_p=(0, -0.7, 0), head=(2, 0, 0)), ease="inout", hold=0.2),
    ], notes="A dumpling eaten at 0.4 s, the blossom aura flares, one shiko stomp (stage 1, 1.0 s); recast: Blossom "
             "Smash, a leaping two-handed smash; tail: the second shiko."),
    strike=strike("circle", knock="back", power=2, radius=6, damage=False),
    release_strike=strike("circle", knock="up", power=6, radius=12, centre=50, pecks=3, launch=5, reveal=4),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=0.8, count=4, dur=0.4, loop=True, color="main", motif="petal")],
)

# =========================================================================================== V: The Ogre Chief Bows
# Stage 1 (ends ~1.45 s): the sword levelled at the target for the design's 0.6 s (three companion icons circle them),
# three signals send in the dog (pull), the pheasant (no casting) and the monkey (root), and 'kneel!' (1.0 s stun).
# Tail: a courteous bow in return while the target kneels, and the treasure bursts out of its little chest.
_POINT = dict(R=(0.3, -0.1, -0.95, 0.9), aim=(-0.1, 0.3, -0.95), rw=(0, 0, 0))
V = Move(
    tap=Clip([
        # the sword levelled at the target
        K(0.25, S(lt=(-6, -24, 0), lt_p=(0, -0.5, 0), ut=(-2, -16, 0), head=(4, 30, 0), L=(-0.7, -0.3, 0.3, 0.85),
                  lw=(0, 0, 0), feet=lunge("L", 1.2), **_POINT), ease="inout", label="gather", hold=0.35,
          tremble=1.0, sfx=["momotaro/point"],
          fx=[FX("zone", anchor="front", dist=30, radius=10, dur=2.4, runes=True, color="main"),
              FX("ring", anchor="front", dist=30, radius=8, dur=1.0, width=1.0, count=3, air=True, color="second")]),
        # signal one: the dog, sent in from the left
        K(0.15, S(lt=(-6, -18, 6), lt_p=(0, -0.5, 0), ut=(-2, -6, 6), head=(4, 24, 0), L=(-0.95, 0.25, -0.15, 0.95),
                  lw=(0, 0, 0), feet=lunge("L", 1.2), **_POINT), snap=0.15, hit=True, label="release",
          sfx=["momotaro/bark"],
          fx=[FX("tether", anchor="hand_l", dist=30, width=1.2, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=30, size=2.4, count=20, dur=0.6, color="main", motif="star")]),
        # signal two: the pheasant, called down from the sky
        K(0.15, S(lt=(-2, -18, 0), lt_p=(0, -0.45, 0), ut=(4, -12, 0), head=(-10, 24, 0), L=(-0.3, 0.9, -0.2, 0.85),
                  lw=(0, 0, 0), feet=lunge("L", 1.2), **_POINT), snap=0.15, hit=True, sfx=["momotaro/cry"],
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=20, dur=0.6, color="accent", motif="feather"),
              FX("pillar", anchor="front", dist=30, radius=3, height=40, sky=True, dur=0.6, color="accent")]),
        # signal three: the monkey, swung in from the right
        K(0.15, S(lt=(-8, -26, 0), lt_p=(0, -0.5, 0), ut=(-4, -26, 0), head=(4, 30, 0), L=(0.55, 0.15, -0.8, 0.9),
                  lw=(0, 0, 0), feet=lunge("L", 1.2), **_POINT), snap=0.15, hit=True, sfx=["momotaro/chatter"],
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=20, dur=0.6, color="second", motif="spark"),
              FX("ring", anchor="front", dist=30, radius=8, dur=0.5, width=1.2, color="second")]),
        # 'kneel!': the sword snapped down to point at the ground before them
        K(0.1, S(lt=(-14, -16, 0), lt_p=(0, -0.7, 0), ut=(-6, -14, 0), head=(10, 16, 0), R=(0.3, -0.5, -0.8, 0.95),
                 aim=(0.0, -0.8, -0.6), L=(-0.6, -0.5, 0.3, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.4)),
          snap=0.15, tier="Heavy", hit=True, mark="VFX_Kneel", sfx=["momotaro/bow"],
          fx=[FX("ring", anchor="front", dist=30, radius=10, dur=0.7, width=2.2, count=2, color="main"),
              FX("burst", anchor="front", dist=30, size=4.0, count=36, dur=1.2, color="main", motif="petal"),
              FX("shake", intensity=0.45, dur=0.25)]),
        Tail("While they kneel he bows in return, the blade lowered at his side; up again as the treasure bursts out."),
        K(0.2, S(lt=(-12, -14, 0), lt_p=(0, -0.65, 0), ut=(-4, -12, 0), head=(8, 14, 0), R=(0.3, -0.52, -0.78, 0.95),
                 aim=(0.0, -0.82, -0.57), L=(-0.6, -0.55, 0.3, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.4)), hold=0.1),
        # a courteous bow in return, the blade lowered at his side
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.5, -0.7, 0.1, 0.9),
                 aim=(0.25, -0.45, -0.85), L=(-0.3, -0.85, 0.1, 0.8), lw=(0, 0, 0), feet=stand(0.55)), ease="inout"),
        K(0.3, S(lt=(-36, 0, 0), lt_p=(0, -0.35, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(0.5, -0.75, 0.1, 0.9),
                 aim=(0.25, -0.45, -0.85), L=(-0.25, -0.85, 0.15, 0.8), lw=(0, 0, 0), feet=stand(0.55)),
          ease="inout", hold=0.35),
        # up again as the treasure bursts out of its little chest
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-8, 0, 0), L=(-0.4, -0.5, -0.4, 0.75),
                 lw=(0, 0, 0), feet=stand(0.65), **SHOULDER), ease="inout", hold=0.3, sfx=["momotaro/treasure"],
          fx=[FX("burst", anchor="front", dist=30, size=3.6, count=40, dur=1.6, color="second", motif="coin"),
              FX("pillar", anchor="front", dist=30, radius=4, height=40, dur=0.8, color="second")]),
    ], notes="The sword levelled at the target (0.6 s), three signals send in the dog, the pheasant and the monkey, "
             "'kneel!' (stage 1, 1.45 s); tail: a courteous bow and the treasure bursting out."),
    strike=strike("point", knock="pull", power=4, radius=8, centre=30),
    release_strike=strike("circle", knock="pull", power=4, radius=16, centre=40, herd=6, stun=0.6),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=16, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Storming Onigashima
# Committed under super armour from the planted banner (the design's 1.0 s tell) through the draw-cut at 4.0 s: the war
# drum, three companions sent in over the 3 s raid, sheathe and crouch, the leaping spinning draw-cut across the circle.
# Tail: chiburi and the blade slid home.
_DRUM_A = S(lt=(-8, 0, 0), lt_p=(0, -0.65, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.4, 0.75, -0.25, 0.8),
            aim=(0.1, 0.5, 0.85), L=(-0.2, -0.2, -0.95, 0.75), lw=(0, 0, 0), feet=wide(1.1))
_DRUM_B = S(lt=(-10, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.25, -0.15, -0.95, 0.8),
            aim=(0.0, -0.3, -0.95), L=(-0.4, 0.75, -0.25, 0.8), lw=(0, 0, 0), feet=wide(1.1))


def _drum(spec, r, shake=0.25):
    return K(0.12, spec, ease="in", sfx=["momotaro/drum"],
             fx=[FX("ring", anchor="front", dist=2, radius=r, dur=0.4, width=1.4, color="second"),
                 FX("shake", intensity=shake, dur=0.12)])


F = Move(
    tap=Clip([
        # the banner raised high in his left hand...
        K(0.45, S(lt=(6, 10, 0), lt_p=(0, -0.35, 0), ut=(8, 12, 0), head=(-12, 0, 0), L=(-0.35, 0.85, -0.2, 0.85),
                  lw=(0, 0, 0), feet=stand(0.7), **SHOULDER), ease="inout", hold=0.3, sfx=["momotaro/banner"],
          fx=[FX("darken", intensity=0.5, dur=7.0), FX("field", anchor="feet", radius=50, dur=6.0, color="main")]),
        # ...and planted: 'Best in Japan' (1.0 s)
        K(0.15, S(lt=(-18, 10, 0), lt_p=(0, -0.75, 0), ut=(-8, 10, 0), head=(10, 0, 0), L=(-0.4, -0.35, -0.6, 0.9),
                  lw=(0, 0, 0), feet=lunge("L", 1.2), **SHOULDER), ease="in", hitstop=0.1,
          mark="SuperArmorStart",
          fx=[FX("pillar", anchor="front", dist=3, radius=2.5, height=45, dur=1.0, color="main"),
              FX("ring", anchor="feet", radius=20, dur=0.7, width=2.0, color="second"),
              FX("rays", anchor="front", dist=3, radius=30, count=8, height=160, dur=2.0, color="second"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # the war drum: sword and fist beating in turn
        K(0.2, _DRUM_A, ease="inout"),
        _drum(_DRUM_B, 10), _drum(_DRUM_A, 12), _drum(_DRUM_B, 14, 0.3), _drum(_DRUM_A, 16, 0.3),
        _drum(_DRUM_B, 20, 0.4),
        # three ways the sword points: the pheasant, the monkey, the dog
        K(0.22, S(lt=(-6, 30, 0), lt_p=(0, -0.55, 0), ut=(-2, 26, 0), head=(-10, -10, 0), R=(-0.45, 0.45, -0.75, 0.9),
                  aim=(-0.55, 0.55, -0.6), L=(-0.6, -0.4, 0.3, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.2)),
          snap=0.12, hit=True, sfx=["momotaro/cry"],
          fx=[FX("summon", anchor="front", dist=25, count=1, size=5, dur=1.8, color="accent"),
              FX("burst", anchor="front", dist=25, size=3.0, count=26, dur=0.8, color="accent", motif="feather")]),
        K(0.22, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(-14, 0, 0), R=(0.25, 0.7, -0.55, 0.9),
                  aim=(0.1, 0.8, -0.55), L=(-0.6, -0.4, 0.3, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.2)),
          snap=0.12, hit=True, sfx=["momotaro/chatter"],
          fx=[FX("summon", anchor="front", dist=35, count=1, size=5, dur=1.8, color="second"),
              FX("tether", anchor="front", dist=35, width=1.6, dur=0.7, color="second", hand=True)]),
        K(0.22, S(lt=(-6, -30, 0), lt_p=(0, -0.55, 0), ut=(-2, -28, 0), head=(-4, 10, 0), R=(0.85, 0.1, -0.5, 0.95),
                  aim=(0.75, 0.15, -0.6), L=(-0.6, -0.4, 0.3, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.2)),
          snap=0.12, hit=True, sfx=["momotaro/bark"],
          fx=[FX("summon", anchor="front", dist=20, count=1, size=5, dur=1.8, color="main"),
              FX("burst", anchor="front", dist=20, size=3.0, count=26, dur=0.8, color="main", motif="star")]),
        # sheathe and crouch: the iai, gathering everything
        K(0.3, S(lt=(-6, -16, 0), lt_p=(0, -0.6, 0), ut=(-2, -10, 0), head=(4, 16, 0), feet=lunge("L", 1.1), **IAI),
          ease="inout"),
        K(0.25, S(lt=(-24, -20, 0), lt_p=(0, -1.0, 0), ut=(-8, -12, 0), head=(14, 20, 0), feet=lunge("L", 1.3),
                  **IAI), ease="inout", hold=0.42, tremble=1.8,
          fx=[FX("charge", anchor="root", size=5.0, dur=0.8, color="main"),
              FX("lift", anchor="feet", radius=40, count=34, dur=1.2, color="accent")]),
        # the leaping spinning draw-cut across the whole circle (4.0 s)
        K(0.24, S(lt=(-4, -20, 0), lt_p=(0, 2.4, 0), ut=(0, -20, 0), head=(0, 20, 0), R=(0.9, 0.1, -0.3, 0.95),
                  aim=(0.9, 0.05, -0.4), L=(-0.9, 0.1, 0.2, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.6), legs=TUCK,
                  air=True), spin=360, ease="inout", hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate"], sfx=["momotaro/draw"],
          fx=[FX("hero", shape="blade", species="sword", anchor="root", dist=0, size=60, strike=0.1, dur=3.0,
                 color="second", color2="main"),
              FX("slash", anchor="root", radius=40, arc=360, tilt=0, spin=1, width=5.0, dur=0.6, color="second",
                 particles=True),
              FX("ring", anchor="feet", radius=50, dur=1.1, width=5.0, count=3, color="main"),
              FX("flash", intensity=0.9, dur=0.3, color="core"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.6, color="accent", motif="petal"),
              FX("shake", intensity=1.2, dur=0.8)]),
        K(0.18, S(lt=(-20, -24, 0), lt_p=(0, -0.95, 0), ut=(-8, -24, 0), head=(12, 24, 0), R=(0.9, -0.05, -0.3, 0.95),
                  aim=(0.9, -0.1, -0.4), L=(-0.85, 0.0, 0.3, 0.9), lw=(0, 0, 0), feet=lunge("L", 1.5)),
          ease="in", mark=["Land", "SuperArmorEnd@+0.2"], hold=0.3,
          fx=[FX("cracks", anchor="feet", radius=40, dur=2.2, color="main")]),
        Tail("Chiburi, then the blade slid home as the petals fall over the circle."),
        # chiburi, then the blade slid home
        K(0.14, S(lt=(-10, -14, 0), lt_p=(0, -0.65, 0), ut=(-4, -16, 0), head=(6, 14, 0), R=(0.75, -0.45, -0.35, 1),
                  aim=(0.65, -0.6, -0.45), L=(-0.5, -0.6, -0.2, 0.75), lw=(0, 0, 0), feet=lunge("L", 1.2)),
          snap=0.2, hold=0.2),
        K(0.45, S(lt=(-2, -10, 0), lt_p=(0, -0.4, 0), ut=(2, -6, 0), head=(-2, 10, 0), feet=stand(0.65), **IAI),
          ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=2.2, color="accent", motif="petal"),
              FX("zone", anchor="feet", radius=24, dur=2.4, color="second")]),
        K(0.3, S(lt=(-2, -4, 0), lt_p=(0, -0.3, 0), head=(-2, 4, 0), R=(0.3, -0.8, -0.1, 0.85),
                 aim=(0.25, -0.5, -0.85), L=(-0.35, -0.8, 0.05, 0.8), lw=(0, 0, 0), feet=stand(0.65)),
          ease="inout"),
    ], notes="Plants the banner (1.0 s), beats the war drum, points the sword three ways for his companions, sheathes "
             "and crouches, a leaping spinning draw-cut across the circle at 4 s; tail: chiburi, resheathe."),
    strike=strike("circle", knock="up", power=14, radius=50, at="VFX_Ultimate"),
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # curled up inside the peach, hugging his knees
    K(0.6, S(lt=(-44, 0, 0), lt_p=(0, -1.25, 0), ut=(-16, 0, 0), head=(-14, 0, 0), R=(-0.2, -0.6, -0.75, 0.6),
             aim=(-0.6, 0.0, -0.8), L=(0.2, -0.6, -0.75, 0.6), lw=(0, 0, 0), feet=squat(0.6)), ease="inout", hold=0.6,
      sfx=["momotaro/river"],
      fx=[FX("darken", intensity=0.35, dur=8.0),
          FX("hero", shape="orb", species="egg", anchor="root", dist=0, size=14, strike=2.0, dur=4.6,
             color="main", color2="second"),
          FX("aura", anchor="root", size=1.4, dur=2.0, color="main")]),
    # the peach rocks and trembles
    K(0.3, S(lt=(-40, 0, 10), lt_p=(0, -1.2, 0), ut=(-14, 0, 6), head=(-12, 0, 0), R=(-0.2, -0.6, -0.75, 0.6),
             aim=(-0.6, 0.0, -0.8), L=(0.2, -0.6, -0.75, 0.6), lw=(0, 0, 0), feet=squat(0.6)), ease="inout",
      tremble=1.2, sfx=["momotaro/drum"]),
    K(0.3, S(lt=(-40, 0, -10), lt_p=(0, -1.2, 0), ut=(-14, 0, -6), head=(-12, 0, 0), R=(-0.2, -0.6, -0.75, 0.6),
             aim=(-0.6, 0.0, -0.8), L=(0.2, -0.6, -0.75, 0.6), lw=(0, 0, 0), feet=squat(0.6)), ease="inout",
      hold=0.2, tremble=2.2, mark="VFX_Windup", sfx=["momotaro/drum"],
      fx=[FX("charge", anchor="root", size=4.0, dur=0.6, color="main")]),
    # he bursts out in a star jump: the change
    K(0.18, S(lt=(10, 0, 0), lt_p=(0, 2.5, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.75, 0.6, -0.15, 0.9),
              aim=(0.45, 0.85, -0.2), L=(-0.75, 0.6, -0.15, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.3), legs=STAR_AIR,
              air=True), snap=0.15, mark=["ModelSwap", "VFX_Awaken"], sfx=["momotaro/peach_burst"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("burst", anchor="root", size=7.0, count=55, dur=1.6, color="main", motif="petal"),
          FX("pillar", anchor="feet", radius=8, height=140, dur=1.0, color="second"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 2.7, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.8, 0.55, -0.15, 0.9),
              aim=(0.5, 0.8, -0.2), L=(-0.8, 0.55, -0.15, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.2), legs=STAR_AIR,
              air=True), hold=0.35,
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="main")]),
    K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.7, -0.2, -0.35, 0.9),
             aim=(0.6, 0.2, -0.75), L=(-0.7, -0.2, -0.35, 0.9), lw=(0, 0, 0), feet=wide(1.0)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=16, dur=0.6, width=1.8, color="main")]),
    # hauling the treasure cart's rope over his shoulder, leaning into it step by step
    K(0.35, S(lt=(-26, 0, 6), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.5, -0.65, -0.2, 0.85),
              aim=(0.3, -0.3, -0.9), L=(0.15, 0.7, 0.2, 0.42), lw=(0, 0, 0), feet=lunge("L", 1.3)), ease="inout",
      hold=0.15, tremble=1.4, sfx=["momotaro/treasure"],
      fx=[FX("tether", anchor="hand_l", dist=12, width=1.0, dur=0.8, color="second"),
          FX("burst", anchor="feet", size=1.8, count=14, dur=1.0, color="second", motif="coin")]),
    K(0.35, S(lt=(-26, 0, -6), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.5, -0.65, -0.2, 0.85),
              aim=(0.3, -0.3, -0.9), L=(0.15, 0.7, 0.2, 0.42), lw=(0, 0, 0), feet=lunge("R", 1.3)), ease="inout",
      hold=0.15, tremble=1.4,
      fx=[FX("burst", anchor="feet", size=1.8, count=14, dur=1.0, color="second", motif="coin")]),
    # the katana raised to the dawn
    K(0.4, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-20, 0, 0), R=(0.3, 0.85, -0.25, 0.88),
             aim=(0.05, 0.6, -0.8), L=(-0.6, -0.4, -0.2, 0.8), lw=(0, 0, 0), feet=stand(0.65)), ease="inout",
      hold=0.6, sfx=["momotaro/draw"],
      fx=[FX("rays", anchor="root", radius=40, count=8, height=160, dur=2.0, color="second"),
          FX("burst", anchor="tip", size=3.0, count=30, dur=1.4, color="second", motif="coin")]),
    # and settles into hasso
    K(0.4, HASSO, ease="inout", hold=0.6,
      fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="main", motif="petal")]),
], notes="Curled up inside the peach, it trembles, he bursts out in a star jump (swap), hauls the treasure cart's "
         "rope, raises the katana to the dawn, settles into hasso.")


# =========================================================================================== v5 extras
# Peach-Strong, no recast: his next hit is the stored blossom smash. A grounded windmill: the blade swung low behind,
# up over his head in both hands and down into the ground in front (12 studs, 0.8 s knockdown).
STRONG_SMASH = Extra("StrongSmash", Clip([
    K(0.14, S(lt=(-12, -40, 0), lt_p=(0, -0.7, 0), ut=(-6, -30, 0), head=(8, 34, 0), R=(0.55, -0.6, 0.55, 0.9),
              aim=(0.4, -0.4, 0.85), L=(0.3, -0.55, 0.4, 0.75), lw=(0, 0, 0), feet=lunge("L", 1.3)), ease="inout",
      sfx=["momotaro/blossom_flare"],
      fx=[FX("charge", anchor="tip", size=2.2, dur=0.3, color="main")]),
    K(0.12, S(lt=(6, -14, 0), lt_p=(0, -0.3, 0), ut=(8, -10, 0), head=(-6, 12, 0), R=(0.55, 0.55, 0.45, 0.85),
              aim=(0.3, 0.9, 0.2), L=(0.3, 0.5, 0.35, 0.75), lw=(0, 0, 0), feet=lunge("L", 1.3)), ease="in"),
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.2, 0.9, -0.2, 0.9),
             aim=(0.0, 0.6, -0.8), L=(0.05, 0.88, -0.2, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.35)), ease="linear"),
    K(0.08, S(lt=(-32, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.1, -0.55, -0.82, 1),
              aim=(0.0, -0.85, -0.5), L=(-0.05, -0.57, -0.82, 0.94), lw=(0, 0, 0), feet=lunge("L", 1.6)),
      ease="in", snap=0.15, tier="Heavy", hit=True, mark="Impact",
      fx=[FX("ring", anchor="front", dist=4, radius=12, dur=0.7, width=3.0, count=2, color="main"),
          FX("burst", anchor="front", dist=4, size=5.0, count=44, dur=1.2, color="main", motif="petal"),
          FX("cracks", anchor="front", dist=4, radius=12, dur=1.6, color="main"),
          FX("shake", intensity=0.6, dur=0.35)]),
    K(0.22, S(lt=(-26, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.1, -0.57, -0.8, 1),
              aim=(0.0, -0.86, -0.48), L=(-0.05, -0.6, -0.8, 0.94), lw=(0, 0, 0), feet=lunge("L", 1.55)), hold=0.15),
    K(0.25, S(lt=(-8, -10, 0), lt_p=(0, -0.5, 0), ut=(-2, -8, 0), head=(4, 8, 0), R=(0.5, -0.6, -0.3, 0.9),
              aim=(0.35, -0.4, -0.85), L=(-0.4, -0.7, 0.1, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.1)), ease="inout"),
], notes="Peach-Strong's stored smash on his next hit: the blade swung low behind, up over his head and down into the "
         "ground, a 12-stud blossom smash (0.8 s knockdown)."),
    role="form", key="C", strike=strike("circle", knock="down", power=10, radius=12, centre=4))

# Kibi Dango: any Z / X / C hold aimed at an ally within 30 studs tosses them the dumpling instead (Companion, 12 s).
DUMPLING_TOSS = Extra("DumplingToss", Clip([
    # a dumpling plucked from the pouch at his left hip
    K(0.16, S(lt=(-6, 16, 0), lt_p=(0, -0.35, 0), ut=(-6, 16, 0), head=(-16, 12, 0), L=(-0.35, -0.8, 0.15, 0.6),
              lw=(0, 0, 0), feet=stand(0.7), **_LOW_SWORD), ease="inout"),
    # swung back low behind him...
    K(0.14, S(lt=(-10, 22, 0), lt_p=(0, -0.5, 0), ut=(-6, 18, 0), head=(4, -14, 0), L=(-0.4, -0.75, 0.6, 0.9),
              lw=(0, 0, 0), feet=lunge("L", 1.2), **_LOW_SWORD), ease="inout"),
    # ...and lobbed underhand in a high arc to the ally
    K(0.1, S(lt=(4, -6, 0), lt_p=(0, -0.3, 0), ut=(6, -8, 0), head=(-10, 0, 0), L=(-0.2, 0.55, -0.8, 0.95),
             lw=(-30, 0, 0), feet=lunge("L", 1.2), **_LOW_SWORD), snap=0.12, mark="Release",
      sfx=["momotaro/dumpling_pop"],
      fx=[FX("projectile", anchor="hand_l", size=2.8, range=30, speed=40, lob=True, trail=True, color="accent"),
          FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.5, color="accent", motif="petal")]),
    # a cheerful wave after it
    K(0.25, S(lt=(4, -6, 0), lt_p=(0, -0.3, 0), ut=(6, -8, 0), head=(-12, 0, 6), L=(-0.45, 0.85, -0.3, 0.9),
              lw=(0, 0, 0), feet=lunge("L", 1.0), **_LOW_SWORD), ease="inout", hold=0.1),
    K(0.18, S(lt=(4, -6, 0), lt_p=(0, -0.3, 0), ut=(6, -8, 0), head=(-12, 0, -6), L=(-0.1, 0.9, -0.3, 0.9),
              lw=(0, 0, 0), feet=lunge("L", 1.0), **_LOW_SWORD), ease="inout", hold=0.1),
], notes="A Z / X / C hold aimed at an ally: a dumpling plucked from the pouch, lobbed underhand in a high arc "
         "(30 studs), a cheerful wave: the ally becomes a Companion for 12 s."), role="outcome")

# The pouch's body tell: whenever a dumpling grows back (every 10 s), he pats the pouch (upper body, over walking).
POUCH_PAT = Extra("PouchPat", Clip([
    K(0.14, S(lt=(-4, 12, 0), lt_p=(0, -0.2, 0), ut=(-6, 14, 0), head=(-18, 14, 0), L=(-0.3, -0.8, 0.05, 0.55),
              lw=(0, 0, 0), feet=stand(0.6), **_LOW_SWORD), ease="inout", sfx=["momotaro/dumpling_pop"],
      fx=[FX("burst", anchor="hand_l", size=0.8, count=8, dur=0.5, color="accent", motif="petal")]),
    K(0.1, S(lt=(-4, 12, 0), lt_p=(0, -0.2, 0), ut=(-4, 14, 0), head=(-16, 14, 0), L=(-0.3, -0.7, 0.05, 0.5),
             lw=(0, 0, 0), feet=stand(0.6), **_LOW_SWORD), ease="out"),
    K(0.1, S(lt=(-4, 12, 0), lt_p=(0, -0.2, 0), ut=(-6, 14, 0), head=(-18, 14, 0), L=(-0.3, -0.8, 0.05, 0.55),
             lw=(0, 0, 0), feet=stand(0.6), **_LOW_SWORD), ease="in"),
    K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(-6, 0, 0), L=(-0.3, -0.85, 0.05, 0.6),
              lw=(0, 0, 0), feet=stand(0.6), **_LOW_SWORD), ease="inout", hold=0.1),
], mask="upper", notes="Kibi Dango tell (upper body): a dumpling grows back, he pats the pouch twice and looks up."),
    role="overlay")

# Born from the Peach: hit by something bigger, he takes half the knockback - heels dug in, he skids and holds.
PEACH_BRACE = Extra("PeachBrace", Clip([
    K(0.06, S(lt=(-20, 0, 0), lt_p=(0, -0.75, 0.25), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, 0.25, -0.85, 0.75),
              aim=(-0.95, 0.15, -0.15), L=(-0.25, 0.3, -0.85, 0.7), lw=(-40, 0, 0), feet=lunge("L", 1.4)),
      ease="out", sfx=["momotaro/brace"],
      fx=[FX("burst", anchor="feet", size=1.6, count=14, dur=0.6, color="second", motif="dust"),
          FX("shield", anchor="root", radius=5, dur=0.35, color="main")]),
    K(0.28, S(lt=(-28, 0, 0), lt_p=(0, -0.85, 0.5), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.3, 0.2, -0.85, 0.75),
              aim=(-0.95, 0.12, -0.15), L=(-0.25, 0.25, -0.85, 0.7), lw=(-40, 0, 0), feet=lunge("L", 1.6)),
      ease="out",
      fx=[FX("trail", anchor="feet", dur=0.3, width=2.0, afterimages=0, color="second"),
          FX("burst", anchor="feet", size=2.0, count=18, dur=0.8, color="second", motif="dust")]),
    K(0.22, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0.1), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.35, 0.1, -0.8, 0.7),
              aim=(-0.6, 0.6, -0.4), L=(-0.25, 0.15, -0.8, 0.65), lw=(-40, 0, 0), feet=lunge("L", 1.4)),
      ease="inout", hold=0.15),
], notes="Born from the Peach: braced against a bigger foe's blow, the blade flat across, heels skidding back half "
         "as far, then he holds his ground."), role="passive")

KIT = Kit("Momotaro", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[STRONG_SMASH, DUMPLING_TOSS, POUCH_PAT, PEACH_BRACE],
          notes="v5: Blossom Burst, Throw Open the Gate and Blossom Smash recasts; the pouch tell, the dumpling toss, "
                "the stored smash and the passive brace.")
