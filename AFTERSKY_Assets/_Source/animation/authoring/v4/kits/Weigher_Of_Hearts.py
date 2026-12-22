"""The Weigher of Hearts (God Tier, bare hands): the judge at the plumb line.

He moves in two registers: the stiff, frieze-flat poses of a temple wall (profile strides, crossed arms, the balance
beam of his own arms) and, when a verdict falls, the low, sudden spring of the jackal.
v5: the scale is always on show (Heavy Hearts): when an enemy turns Judged his head snaps to them and the beam of his
arms tips their way (the Judgement overlay); the natural second phases became recasts.
  M1   the judge's string: the scale tips (arms out as the beam, the body rolls hard to one side and the low arm
       chops), a one-legged crook hook with the knee high, an upright statue-stiff spinning backhand, and the gavel:
       a fist raised over an open palm, hammered shut as he drops to one knee.
  Z    Feather of Truth: he draws the feather from behind his ear, sights down his left arm side-on like a wall
       carving and flicks it like a dart, squaring up with the palm open as a pan (stage 1). Recast Tip the Scale (on
       hit): his arms become the beam and he tips it hard toward the struck; then it rocks level.
  X    Between the Gates of the Dead: arms flung wide to raise the two pylons, palms pressed together, a rigid
       processional glide through the corridor of gold and a palm thrown to the sky to fling the path (stage 1).
       Recast Walk Back Through: the glide back through the gates the way he came, never turning his back, and the
       palm flung up again; a profile stride held. Each later pass through the standing gates plays X_GateStep.
  C    The Forty-Two Judges: arms crossed like a king on his coffin, he opens them to raise the hall, turns a circle
       among the seated judges and brings his fist down on his palm like a gavel; then he pushes the Spared out with
       both palms and crosses his arms again. Hold: the Negative Confession (an oath, palm raised, hand on heart) and
       the verdict on everyone who struck him (C_Release).
  V    Jaws of the Devourer: down on all fours like the beast while the gold cracks spread (1 s), he rears with his
       arms opened top and bottom like jaws and snaps them shut (stage 1). Recast Shake and Fling (on hit): he worries
       the catch side to side and flings the jaws open. Hold: the Devourer sent prowling (V_Release).
  F    Hall of Two Truths: kneeling with bowed head under a dusk-gold sky, he rises into the balance beam of his own
       arms and springs up into the giant judge at 1.5 s, makes one huge two-armed claw sweep, tips the beam once each
       way as the first verdict ring shows, brings down a two-fisted verdict and stands as the level scale. In the
       form game code plays F_ClawSweep (his 25-stud claw M1) and F_Weigh every 3 s.
  Awaken  Guardian of the Scales: kneeling with a heart cupped in his hands, he sets heart and feather on the pans of
       his arms, waits for the plumb line, raises his arms in the ka, writes the verdict on his palm like the ibis
       scribe, and steps into a temple-wall stride.
  Extras  Judgement (overlay: an enemy turns Judged), BindLinen (passive: the fifth strip of linen pulled tight),
       X_GateStep, F_ClawSweep, F_Weigh.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


CROSSED = dict(R=(-0.35, 0.3, -0.55, 0.42), L=(0.35, 0.25, -0.55, 0.42))      # crook-and-flail arms over the chest
BALANCE = S(lt=(2, 0, 0), lt_p=(0, -0.05, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(1, 0.05, -0.05, 0.92), rw=(0, 0, 60),
            L=(-1, 0.05, -0.05, 0.92), lw=(0, 0, -60), feet=stand(0.55))   # his arms are the beam of the scale
# a temple-wall stride: hips in profile, shoulders square, the left foot forward
FRIEZE = S(lt=(0, -60, 0), lt_p=(0, -0.2, 0), ut=(4, 55, 0), head=(-4, -20, 0), R=(0.3, -0.95, 0.1, 0.9),
           L=(-0.1, 0.1, -0.85, 0.7), lw=(0, 0, -70), feet=lunge("L", 0.9, w=0.25))

# =========================================================================================== M1: the judge's string
M1 = [
    # 1. the scale tips: arms held out as the beam, the whole body rolls hard to its right and the right arm chops down
    Clip([
        K(0.13, S(lt=(4, 10, -16), lt_p=(0, -0.3, 0), ut=(6, 0, -10), head=(-4, 0, 14), R=(0.8, 0.55, -0.1, 0.95),
                  rw=(0, 0, 70), L=(-0.8, -0.55, -0.1, 0.95), lw=(0, 0, -50), feet=stand(0.8))),
        K(0.08, S(lt=(-6, -10, 30), lt_p=(0, -0.6, 0), ut=(-2, 0, 16), head=(4, 0, -24), R=(0.6, -0.75, -0.25, 0.97),
                  rw=(0, 0, 70), L=(-0.6, 0.78, -0.05, 0.95), lw=(0, 0, -50), feet=wide(1.2)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=11, arc=130, tilt=78, spin=-1, width=1.0, dur=0.2, color="accent",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.4, color="second", motif="feather")]),
        K(0.16, S(lt=(-4, -10, 24), lt_p=(0, -0.55, 0), ut=(-2, 0, 12), head=(4, 0, -18), R=(0.55, -0.8, -0.2, 0.92),
                  rw=(0, 0, 60), L=(-0.6, 0.7, -0.05, 0.92), lw=(0, 0, -40), feet=wide(1.2)), hold=0.1),
    ], notes="The scale tips: arms out as the beam, the body rolls hard to its right and the right arm chops down."),
    # 2. the crook: weight sinks back, then up onto the right leg with the left knee high, the left forearm hooks up
    Clip([
        K(0.12, S(lt=(-14, -30, 0), lt_p=(0, -0.6, 0), ut=(-6, -20, 0), L=(0.35, -0.65, -0.45, 0.75), lw=(40, 0, 0),
                  R=(0.55, -0.45, 0.35, 0.8), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(10, 35, -6), lt_p=(0, -0.05, 0), ut=(8, 20, -4), head=(-8, -20, 0), L=(-0.2, 0.85, -0.5, 0.62),
                  lw=(40, 0, 0), R=(0.5, -0.65, 0.35, 0.85), feet=one_leg("R", 1.0), legs=knee_lift("L", 90, -95)),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=120, tilt=-70, spin=1, width=1.0, dur=0.2, color="accent",
                 particles=True),
              FX("slash", anchor="root", radius=9, arc=120, tilt=-64, spin=1, width=0.6, dur=0.2, color="main",
                 delay=0.03)]),
        K(0.16, S(lt=(8, 30, -4), lt_p=(0, -0.08, 0), ut=(6, 16, -3), head=(-6, -16, 0), L=(-0.2, 0.8, -0.45, 0.6),
                  lw=(30, 0, 0), R=(0.5, -0.65, 0.3, 0.85), feet=one_leg("R", 1.0), legs=knee_lift("L", 85, -95)),
          hold=0.1),
    ], notes="Weight sinks back, then up onto one leg with the knee high as the left forearm hooks up like a crook."),
    # 3. upright and stiff as a statue, a full turn to the left with the right arm out in a backhand
    Clip([
        K(0.11, S(lt=(2, -35, 0), lt_p=(0, -0.3, 0), ut=(4, -20, 0), R=(-0.4, 0.1, -0.6, 0.6),
                  L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.7))),
        K(0.28, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), R=(1, 0.2, 0.1, 0.95), rw=(0, 0, 40),
                  L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.7)), spin=360, hit=(-0.15, 0.04),
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=11, arc=330, tilt=10, spin=1, width=1.2, dur=0.3, color="accent",
                 particles=True, delay=-0.25)]),
        K(0.1, S(lt=(0, 25, 0), lt_p=(0, -0.35, 0), ut=(4, 10, 0), R=(0.7, 0.25, 0.55, 0.95),
                 L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.75)), hitstop=0.05,
          fx=[FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.4, color="second", motif="feather")]),
        K(0.15, S(lt=(0, 20, 0), lt_p=(0, -0.3, 0), ut=(4, 8, 0), R=(0.6, 0.0, 0.5, 0.9),
                  L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.75)), hold=0.06),
    ], notes="An upright, statue-stiff spinning backhand."),
    # 4. the gavel: up on the toes with a fist raised over an open palm, then down onto one knee hammering it shut
    Clip([
        K(0.15, S(lt=(10, 15, 0), lt_p=(0, 0.0, 0), ut=(12, 8, 0), head=(-10, 0, 0), R=(0.25, 1, 0.15, 0.95),
                  L=(-0.05, -0.1, -0.8, 0.6), lw=(0, 0, -80), feet=tiptoe(0.6)), hold=0.05, tremble=1.2),
        K(0.09, S(lt=(-20, 5, 0), lt_p=(0, -0.95, 0), ut=(-10, 4, 0), head=(14, 0, 0), R=(0.0, -0.3, -0.75, 0.6),
                  L=(-0.05, -0.35, -0.75, 0.6), lw=(0, 0, -80), feet=kneel("R")),
          ease="in", snap=0.15, hitstop=0.14, hit=True,
          fx=[FX("pillar", anchor="front", dist=6, radius=4, height=40, dur=0.6, sky=True, color="second"),
              FX("ring", anchor="front", dist=6, radius=6, dur=0.5, width=1.4, count=2, color="main"),
              FX("burst", anchor="front", dist=6, size=1.8, count=18, dur=0.6, color="second", motif="glyph"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.2, S(lt=(-14, 5, 0), lt_p=(0, -0.92, 0), ut=(-6, 4, 0), head=(10, 0, 0), R=(0.0, -0.25, -0.72, 0.58),
                 L=(-0.05, -0.3, -0.72, 0.58), lw=(0, 0, -80), feet=kneel("R")), hold=0.24),
    ], notes="Up on the toes, fist raised over an open palm, dropped onto one knee hammering it like a gavel; a "
             "pillar of gold falls ahead; 0.35 s stagger."),
]


def tipped(side, amt=1.0):
    """The beam of his arms tipped toward his right (side=1) or left (side=-1)."""
    return tweak(BALANCE, lt=(2, 0, 12 * side * amt), ut=(6, 0, 8 * side * amt),
                 R=(1, -0.42 * side * amt, -0.05, 0.92), L=(-1, 0.45 * side * amt, -0.05, 0.92))


# =========================================================================================== Z: Feather of Truth
# Stage 1 (lock ~1.2 s): the feather drawn from behind his ear (a faint chime: the warning), a side-on sighting, the
# dart flick at ~0.8 s (80 studs; a blade on the Judged, a soft touch that heals him on the Spared) and he squares up
# with the left palm open toward the target like a pan. Recast (0.8 s, on hit): Tip the Scale - his arms become the
# beam and he tips it hard toward the struck: on a Judged target the feather drives down again like a blade (Payoff),
# on a Spared one it lifts back to him and heals him another 4%.
Z_SIGHT = S(lt=(0, -75, 0), lt_p=(0, -0.35, 0), ut=(2, -10, 0), head=(0, 25, 0), R=turned(-85, (0.3, 0.45, 0.3, 0.55)),
            L=(-0.05, 0.12, -1, 0.97), feet=wide(1.0, 0.5))
Z = Move(
    tap=Clip([
        # he draws the gold feather from behind his ear, the other palm open like a scale pan
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 10, 0), head=(-4, 0, 0), R=(0.25, 0.75, 0.35, 0.5),
                 L=(-0.35, -0.1, -0.7, 0.6), lw=(0, 0, -70), feet=stand(0.65)), ease="inout", hold=0.08,
          sfx=["weigher_of_hearts/feather_draw"],
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.5, color="main", motif="feather")]),
        # side-on like a figure on a temple wall: the left arm sights the target, the feather cocked by his ear
        K(0.2, Z_SIGHT, ease="inout", label="gather", hold=0.14, tremble=1.0,
          fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.4, color="main")]),
        # the flick: the hand snaps forward past the sighting arm and the feather spins away like a dart
        K(0.08, S(lt=(-14, -30, 0), lt_p=(0, -0.5, 0), ut=(-6, 10, 0), head=(8, 0, 0), R=(0.05, 0.12, -1, 0.97),
                  L=(-0.6, -0.3, 0.2, 0.8), feet=wide(1.1, 0.5)),
          snap=0.22, tier="Medium", hit=(0.2, 0.4), mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=80, speed=160, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.4, color="accent", motif="feather"),
              FX("ring", anchor="front", dist=40, radius=6, dur=0.6, width=1.0, color="second", delay=0.3)]),
        K(0.16, S(lt=(-10, -26, 0), lt_p=(0, -0.45, 0), ut=(-4, 8, 0), R=(0.1, 0.0, -0.95, 0.9),
                  L=(-0.6, -0.3, 0.2, 0.8), feet=wide(1.1, 0.5)), hold=0.16),
        # he squares up, the left palm open toward the target like a pan, waiting on the weighing
        K(0.1, S(lt=(-4, -20, 0), lt_p=(0, -0.35, 0), ut=(0, 0, 0), R=(0.35, -0.5, -0.5, 0.75),
                 L=(-0.25, 0.1, -0.85, 0.85), lw=(0, 0, -70), feet=wide(1.0, 0.3)), ease="inout"),
        Cut("Tip the Scale", window=0.8, on_hit=True,
            strike=strike("point", knock="down", power=8, origin="target"),
            notes="His arms become the beam and he tips it hard toward whoever the feather struck: on a Judged target "
                  "it drives down again like a blade (Medium, Payoff, a linen strip); on a Spared one it lifts back "
                  "to him and heals him another 4%. Skip it to keep moving: the feather's scale stays shown 5 s."),
        # he turns square and spreads his arms as the beam...
        K(0.16, BALANCE, ease="inout",
          fx=[FX("hero", shape="emblem", species="scale", anchor="front", dist=40, size=10, strike=0.26, dur=1.4,
                 color="main", color2="second")]),
        # ...and tips it hard toward the struck
        K(0.1, tipped(1, 1.1), snap=0.15, tier="Medium", payoff=True, hit=True, hold=0.12,
          sfx=["weigher_of_hearts/scale_tip"],
          fx=[FX("pillar", anchor="front", dist=40, radius=3, height=60, dur=0.6, sky=True, color="main"),
              FX("burst", anchor="front", dist=40, size=2.0, count=18, dur=0.8, color="accent", motif="feather")]),
        Tail("The beam rocks back the other way and settles level; he holds it a moment."),
        K(0.3, tipped(-1, 0.5), ease="inout"),
        K(0.3, BALANCE, ease="inout", hold=0.3, tremble=0.4,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="main", motif="feather")]),
    ], notes="Feather drawn from behind the ear, a side-on sighting, a dart flick, squaring up palm-open; recast: the "
             "arms as the beam, tipped hard toward the struck; it settles level."),
    strike=strike("line", knock="none", power=9, reach=80, width=5),
    release_strike=strike("circle", knock="none", power=2, radius=15, centre=8, linger=5, tick=1.0, slow=0.25),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=15, dur=0.4, loop=True, runes=True, color="second"),
             FX("charge", anchor="hand_r", size=1.8, dur=0.4, loop=True, color="main")],
)
# Hold: the feather lobbed high and stood point-down 30 studs off as a 15-stud weighing circle (5 s); he spreads his
# arms as the beam over it and tips it each way as it re-weighs everyone inside (tier 1 a second to the Judged).
Z.release = Clip([
    K(0, Z_SIGHT),
    K(0.1, S(lt=(-6, -30, 0), lt_p=(0, -0.4, 0), ut=(2, 10, 0), head=(-8, 0, 0), R=(0.1, 0.75, -0.65, 0.95),
             L=(-0.55, -0.3, 0.2, 0.8), feet=wide(1.1, 0.5)), snap=0.15, mark="Release", label="release",
      fx=[FX("projectile", anchor="hand_r", size=2.8, range=30, speed=40, trail=True, impact=True, color="main"),
          FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.4, color="accent", motif="feather")]),
    K(0.4, BALANCE, ease="inout", hit=(0.3, 0.4), sfx=["weigher_of_hearts/feather_draw"],
      fx=[FX("zone", anchor="front", dist=30, radius=15, dur=5.0, runes=True, color="second", delay=0.3),
          FX("ring", anchor="front", dist=30, radius=15, dur=0.6, width=1.4, color="main", delay=0.3),
          FX("hero", shape="emblem", species="scale", anchor="front", dist=30, size=10, strike=0.3, dur=4.0,
             color="main", color2="second")]),
    K(0.35, tipped(1, 0.8), ease="inout", tier="Light", hit=(0.2, 0.3), sfx=["weigher_of_hearts/scale_tip"]),
    K(0.35, tipped(-1, 0.8), ease="inout", tier="Light", hit=(0.2, 0.3)),
    K(0.3, BALANCE, ease="inout", hold=0.3, tremble=0.4),
], notes="Hold: the feather lobbed and stood in the ground as a weighing circle; the beam of his arms tipping each way "
         "over it.")

# =========================================================================================== X: Between the Gates of the Dead
# Stage 1 (lock ~1.27 s): arms flung wide (the pylons grind up out of gold sand: the warning), palms pressed, the
# glide through the near gate and down the corridor of gold (the path flashes, 60 studs) and a palm thrown to the sky:
# everyone on the path is weighed and flung 8 studs up. Recast (0.8 s): Walk Back Through - the glide back through the
# gates the way he came, never turning his back, and the palm flung up again (a second launch; Payoff on airborne).
# The gates stand 6 s: each later pass through them plays X_GateStep.
X_WIDE = S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.9, 0.4, -0.15, 0.95),
           rw=(-50, 0, 0), L=(-0.9, 0.4, -0.15, 0.95), lw=(-50, 0, 0), feet=wide(0.9))
PALMS = S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(-0.12, 0.2, -0.75, 0.5),
          L=(0.12, 0.2, -0.75, 0.5), feet=stand(0.6))
GLIDE = S(lt=(-2, -10, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), R=(0.15, -0.05, -1, 0.95), L=(-0.25, -0.95, 0.2, 0.9),
          feet=lunge("L", 1.3, w=0.3))
PALM_SKY = S(lt=(10, 20, 0), lt_p=(0, 0.05, 0), ut=(12, 10, 0), head=(-14, 0, 0), R=(0.15, 1, -0.2, 0.97),
             rw=(-30, 0, 0), L=(-0.5, -0.6, 0.3, 0.8), feet=tiptoe(0.6))
PALM_DOWN = S(lt=(4, 15, 0), lt_p=(0, -0.15, 0), ut=(6, 8, 0), head=(-6, 0, 0), R=(0.4, 0.35, -0.55, 0.8),
              rw=(-30, 0, 0), L=(-0.45, -0.7, 0.25, 0.8), feet=stand(0.7))
X = Move(
    tap=Clip([
        # arms flung wide, palms out: the two pylons rise out of gold sand
        K(0.22, X_WIDE, ease="inout", hold=0.1, tremble=1.2, sfx=["weigher_of_hearts/gate_rise"],
          fx=[FX("hero", shape="tower", species="pylon", anchor="feet", dist=60, size=24, strike=0.3, dur=6.0,
                 color="dark", color2="main"),
              FX("pillar", anchor="feet", radius=4, height=40, dur=0.8, color="second"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=1.2, color="second", motif="dust")]),
        # palms pressed together before his chest: the way is open
        K(0.16, PALMS, ease="inout", label="gather", hold=0.1, tremble=1.0,
          fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, color="second")]),
        # the processional glide through the near gate and down the corridor of gold: rigid, the right hand guiding
        K(0.12, S(lt=(0, -10, 0), lt_p=(0, -0.25, 0), ut=(2, 0, 0), R=(0.15, 0.0, -1, 0.95),
                  L=(-0.25, -0.95, 0.2, 0.9), feet=lunge("L", 1.2, w=0.3)), label="release",
          mark=["VFX_Dash", "IFrameStart"], hit=(0.0, 0.4), sfx=["weigher_of_hearts/gate_pass"],
          fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=6, color="second"),
              FX("beam", anchor="front", length=60, width=4.0, dur=0.5, color="second")]),
        K(0.24, GLIDE, ease="linear", mark="IFrameEnd"),
        # out of the far gate he throws his palm to the sky: everyone on the path is flung 8 studs up
        K(0.12, PALM_SKY, snap=0.2, tier="Medium", hit=(0.0, 0.1),
          fx=[FX("pillar", anchor="front", dist=-20, radius=6, height=60, dur=0.8, color="second"),
              FX("burst", anchor="front", dist=-20, size=3.4, count=30, dur=0.9, color="second", motif="dust"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.12, PALM_DOWN, ease="inout"),
        Cut("Walk Back Through", window=0.8,
            strike=strike("line", knock="up", power=8, reach=60, width=8),
            motion=dash("VFX_Back", "IFrameEnd", -60),
            notes="He glides back through the gates the way he came, never turning his back on them: the gold path "
                  "flashes again and flings everyone on it up (Medium; Payoff on anyone still airborne from the "
                  "first pass). The choice: end back where he started with a second launch, or stay at the far gate."),
        # he sets his shoulder and glides back through the gates, still facing the Judged
        K(0.12, S(lt=(4, -40, 0), lt_p=(0, -0.3, 0), ut=(4, 30, 0), head=(-4, -10, 0), R=(0.3, -0.95, 0.1, 0.9),
                  L=(-0.1, 0.1, -0.85, 0.7), lw=(0, 0, -70), feet=lunge("L", 0.9, w=0.25)), ease="inout",
          mark=["VFX_Back", "IFrameStart"], hit=(0.0, 0.3), sfx=["weigher_of_hearts/gate_pass"],
          fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=6, color="second")]),
        K(0.2, S(lt=(2, -40, 0), lt_p=(0, -0.3, 0), ut=(4, 30, 0), head=(-4, -10, 0), R=(0.3, -0.95, 0.1, 0.9),
                 L=(-0.1, 0.1, -0.85, 0.7), lw=(0, 0, -70), feet=lunge("R", 0.9, w=0.25)), ease="linear",
          mark="IFrameEnd"),
        # the palm flung up again
        K(0.1, tweak(PALM_SKY, lt=(10, -10, 0), ut=(12, 10, 0)), snap=0.2, tier="Medium", payoff=True, hit=True,
          fx=[FX("pillar", anchor="front", dist=20, radius=6, height=60, dur=0.8, color="second"),
              FX("burst", anchor="front", dist=20, size=3.0, count=26, dur=0.9, color="second", motif="dust")]),
        K(0.12, PALM_DOWN, ease="inout"),
        Tail("A temple-wall stride, held while the gold dust settles."),
        K(0.35, FRIEZE, ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.6, count=20, dur=1.8, color="second", motif="dust")]),
    ], notes="Arms flung wide to raise the pylons, palms pressed, a rigid processional glide, a palm to the sky; recast: "
             "the glide back through and the palm again; a temple-wall stride."),
    strike=strike("line", knock="up", power=10, reach=60, width=8, launch=8, gates_s=6),
    motion=dash("VFX_Dash", "IFrameEnd", 60),
    release_strike=strike("point", knock="pull", power=8, radius=6, centre=40, spared_push=15),
    release_motion=False,
    hold_fx=[FX("charge", anchor="hands", size=2.0, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="front", dist=20, width=0.8, dur=0.4, loop=True, color="dark")],
)
# Hold: a single gate opened on an enemy within 40 studs - the arm thrown out at them, the fist closed and hauled
# back: a Judged target is dragged through and slammed down at his feet (0.6 s stun); a Spared one is pushed 15 studs
# away and he heals 4% (game code picks which).
X.release = Clip([
    K(0, PALMS),
    K(0.16, S(lt=(-6, 10, 0), lt_p=(0, -0.4, 0), ut=(-2, 6, 0), head=(4, 0, 0), R=(0.1, 0.2, -1, 0.97),
              rw=(-50, 0, 0), L=(-0.45, -0.6, 0.2, 0.8), feet=lunge("L", 1.1)), ease="out", label="release",
      hold=0.12, sfx=["weigher_of_hearts/gate_rise"],
      fx=[FX("hero", shape="tower", species="pylon", anchor="front", dist=40, size=20, strike=0.1, dur=1.6,
             color="dark", color2="main"),
          FX("pillar", anchor="front", dist=40, radius=5, height=40, dur=0.6, color="second")]),
    K(0.12, S(lt=(10, -20, 0), lt_p=(0, -0.45, 0), ut=(8, -14, 0), head=(-6, 0, 0), R=(0.45, -0.25, 0.25, 0.6),
              L=(-0.45, -0.5, -0.4, 0.8), feet=wide(1.1, 0.3)), snap=0.15, tier="Light", hit=True,
      sfx=["weigher_of_hearts/gate_pass"],
      fx=[FX("tether", anchor="front", dist=20, width=1.2, dur=0.4, color="main"),
          FX("trail", anchor="front", dist=20, dur=0.4, width=2.0, afterimages=4, color="second")]),
    K(0.1, S(lt=(-24, 10, 0), lt_p=(0, -0.7, 0), ut=(-8, 4, 0), head=(12, 0, 0), R=(0.2, -0.8, -0.45, 0.9),
             L=(-0.5, -0.3, 0.25, 0.8), feet=wide(1.2)), ease="in", tier="Medium", hit=True,
      fx=[FX("ring", anchor="front", dist=4, radius=8, dur=0.5, width=1.6, color="main"),
          FX("burst", anchor="front", dist=4, size=2.4, count=20, dur=0.8, color="second", motif="dust"),
          FX("shake", intensity=0.5, dur=0.3)]),
    K(0.35, FRIEZE, ease="inout", hold=0.4),
], notes="Hold: an arm thrown out to open a single gate on them, the fist hauled back to drag them through, slammed "
         "down at his feet; a temple-wall stride.")

# =========================================================================================== C: The Forty-Two Judges
# Stage 1 (lock ~1.4 s): arms crossed like a king on his coffin (the ring of the hall marks 30 studs: the warning), he
# opens them and the forty-two rise, turns one brisk circle among them and brings his fist down on his palm: the
# verdict falls on every Judged enemy inside at ~1.36 s (Heavy, 0.8 s stun; Payoff on the Wrapped) and the Spared are
# pushed gently out (he heals 4% each). Tail: the push with both palms and the arms crossed again.
CROSS_POSE = S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-6, 0, 0), **CROSSED, feet=stand(0.45))
C_OPEN = S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.75, -0.25, -0.5, 0.85),
           rw=(0, 0, 60), L=(-0.75, -0.25, -0.5, 0.85), lw=(0, 0, -60), feet=stand(0.6))
GAVEL_UP = S(lt=(8, 15, 0), lt_p=(0, -0.15, 0), ut=(10, 8, 0), head=(-6, 0, 0), R=(0.35, 0.95, 0.1, 0.92),
             L=(-0.05, -0.2, -0.75, 0.55), lw=(0, 0, -80), feet=wide(0.85))
GAVEL_DOWN = S(lt=(-16, 5, 0), lt_p=(0, -0.55, 0), ut=(-8, 4, 0), head=(10, 0, 0), R=(0.0, -0.15, -0.75, 0.55),
               L=(-0.05, -0.3, -0.75, 0.55), lw=(0, 0, -80), feet=wide(1.0))
OATH = S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.45, 0.85, -0.2, 0.62),
         rw=(-70, 0, 0), L=(0.15, 0.0, -0.6, 0.32), lw=(0, 0, -60), feet=stand(0.55))


def verdict_fx(scale=1.0):
    return [FX("pillar", anchor="feet", dist=0, radius=30 * scale, height=120, dur=0.8, sky=True, color="main"),
            FX("ring", anchor="feet", radius=30 * scale, dur=0.7, width=3.0, count=2, color="second"),
            FX("flash", intensity=0.3, dur=0.12, color="core"),
            FX("shake", intensity=0.7, dur=0.4)]


C = Move(
    tap=Clip([
        # arms crossed over the chest like a king on his coffin lid
        K(0.2, CROSS_POSE, ease="inout", hold=0.1, sfx=["weigher_of_hearts/judges_rise"],
          fx=[FX("ring", anchor="feet", radius=30, dur=1.0, width=1.6, color="second")]),
        # he opens them, palms up, and the hall rises
        K(0.2, C_OPEN, ease="inout", label="gather", hold=0.08, tremble=1.0,
          fx=[FX("summon", anchor="feet", dist=0, count=5, size=6, dur=3.0, color="dark"),
              FX("hero", shape="army", species="judges", anchor="feet", dist=0, size=30, strike=0.4, dur=5.0,
                 color="dark", color2="main")]),
        # one brisk circle among the seated judges
        K(0.5, tweak(C_OPEN, R=(0.85, -0.2, -0.3, 0.9), L=(-0.85, -0.2, -0.3, 0.9), ut=(8, 0, 0)), spin=360,
          ease="inout", label="release",
          fx=[FX("zone", anchor="feet", radius=30, dur=5.0, runes=True, color="main", delay=-0.3)]),
        # the verdict: fist raised like a gavel over his open palm...
        K(0.14, GAVEL_UP, ease="inout", hold=0.06, tremble=1.5),
        # ...brought down on it: the gavel-drum, and bars of gold light fall
        K(0.08, GAVEL_DOWN, ease="in", tier="Heavy", payoff=True, hit=True, sfx=["weigher_of_hearts/gavel"],
          fx=verdict_fx()),
        Tail("He pushes the Spared out of the ring with both palms and crosses his arms again."),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), R=(0.45, 0.1, -0.85, 0.95), rw=(-70, 0, 0),
                 L=(-0.45, 0.1, -0.85, 0.95), lw=(-70, 0, 0), feet=lunge("L", 1.0)), ease="inout",
          sfx=["weigher_of_hearts/spared"],
          fx=[FX("ring", anchor="feet", radius=30, dur=0.9, width=1.6, color="main")]),
        K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.35, -0.75, -0.3, 0.8),
                  L=(-0.35, -0.75, -0.3, 0.8), feet=stand(0.5)), ease="inout"),
        K(0.35, CROSS_POSE, ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="dark", motif="shard")]),
    ], notes="Arms crossed, opened to raise the hall, a brisk circle among the judges, a gavel fist on the palm; the "
             "Spared pushed out, arms crossed again."),
    strike=strike("circle", knock="down", power=12, radius=30, stun=0.8, judged_only=True),
    release_strike=strike("point", knock="down", power=12, origin="attackers", stun=0.8),
    hold_fx=[FX("zone", anchor="feet", radius=14, dur=0.4, loop=True, runes=True, color="main"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="dark")],
)
# Hold (up to 2 s): the Negative Confession - right palm raised to swear, left hand on his heart, chin up: every hit he
# takes adds double its damage to the attacker's heart. Release: the gavel on his palm and a verdict on everyone who
# struck him (tier 4).
C.charge = Clip([
    K(0, OATH, mark="VFX_ChargeLoop", sfx=["weigher_of_hearts/confession"]),
    K(0.5, tweak(OATH, head=(-14, 0, 0), ut=(10, 0, 0), lt_p=(0, -0.12, 0)), ease="inout", hold=0.15, tremble=1.6),
    K(0.5, OATH, ease="inout", hold=0.1),
], loop=True, notes="The Negative Confession: palm raised to swear, hand on his heart, chin up, trembling with the "
                    "oath.")
C.release = Clip([
    K(0, OATH),
    K(0.16, GAVEL_UP, ease="inout", hold=0.08, tremble=1.5, label="release"),
    K(0.08, GAVEL_DOWN, ease="in", tier="Heavy", hit=True, sfx=["weigher_of_hearts/gavel"],
      fx=[FX("pillar", anchor="feet", dist=0, radius=8, height=120, dur=0.8, sky=True, color="main"),
          FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="main", motif="shard"),
          FX("flash", intensity=0.3, dur=0.12, color="core"),
          FX("shake", intensity=0.7, dur=0.4)]),
    K(0.2, tweak(GAVEL_DOWN, lt=(-12, 5, 0)), hold=0.2),
    K(0.4, CROSS_POSE, ease="inout", hold=0.4),
], notes="Hold release: from the oath, the gavel fist brought down on his palm: a verdict on everyone who struck him.")

# =========================================================================================== V: Jaws of the Devourer
# Stage 1 (lock ~1.42 s): down on all fours like the beast in the pit while gold cracks spread over the 25-stud circle
# (1 s: the warning), he rears with his arms opened top and bottom like jaws and snaps them shut at ~1.22 s: the
# heaviest Judged enemy inside is caught (1.2 s, Heavy), everyone else inside knocked down; it holds on. Recast (0.7 s,
# on hit): Shake and Fling - he worries the catch side to side and flings the jaws open: the Devourer tosses them 20
# studs (Heavy, Payoff on the Wrapped) and lets go early. Skipped, the jaws hold them the full 1.2 s.
V_FOURS = S(lt=(-50, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.3, -0.85, -0.45, 0.95),
            L=(-0.3, -0.85, -0.45, 0.95), feet=squat(1.15))
V_REAR = S(lt=(14, 0, 0), lt_p=(0, -0.1, 0), ut=(16, 0, 0), head=(-14, 0, 0), R=(0.1, 1, -0.3, 0.97), rw=(50, 0, 0),
           L=(-0.1, -0.75, -0.6, 0.95), lw=(-50, 0, 0), feet=lunge("L", 0.9))
V_SNAP = S(lt=(-30, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.08, 0.1, -1, 0.97),
           rw=(50, 0, 0), L=(-0.08, -0.05, -1, 0.97), lw=(-50, 0, 0), feet=lunge("L", 1.6))


def jaws_fx(dist):
    return [FX("burst", anchor="front", dist=dist, size=6.0, count=44, dur=1.0, color="main", motif="ember"),
            FX("ring", anchor="front", dist=dist, radius=25, dur=0.8, width=3.0, count=2, color="second"),
            FX("debris", anchor="front", dist=dist, count=20, size=2.2, dur=1.4),
            FX("flash", intensity=0.35, dur=0.12, color="core"),
            FX("shake", intensity=0.8, dur=0.45)]


V = Move(
    tap=Clip([
        # down on all fours like the beast in the pit, gold cracks spreading
        K(0.22, V_FOURS, ease="in", label="gather", hold=0.36, tremble=1.6, sfx=["weigher_of_hearts/pit_crack"],
          fx=[FX("cracks", anchor="front", dist=40, radius=25, dur=1.2, color="main"),
              FX("zone", anchor="front", dist=40, radius=25, dur=1.2, color="dark")]),
        # he rears up with his arms opened top and bottom like jaws: the Devourer bursts out of the pit
        K(0.3, V_REAR, ease="out", label="release", hold=0.24, tremble=1.8,
          fx=[FX("hero", shape="beast", species="lion", anchor="feet", dist=40, size=36, strike=0.34, dur=2.6,
                 color="main", color2="second"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=0.8, color="main", motif="ember")]),
        # SNAP: the jaws close, his whole body thrown into it
        K(0.1, V_SNAP, ease="in", tier="Heavy", hit=True, mark="Impact", sfx=["weigher_of_hearts/jaws"],
          fx=jaws_fx(40)),
        # it holds on, trembling
        K(0.14, tweak(V_SNAP, lt=(-28, 6, 0), ut=(-10, 4, 0)), tremble=1.8, hold=0.06),
        Cut("Shake and Fling", window=0.7, on_hit=True,
            strike=strike("point", knock="back", power=12, origin="caught", fling=20),
            notes="He worries the catch side to side and flings the jaws open: the Devourer tosses whoever it caught "
                  "20 studs (Heavy, Payoff on a Wrapped target) and lets go early. Skip it and the jaws hold them "
                  "the full 1.2 s for his allies and his M1s."),
        # it worries the catch, side to side
        K(0.14, S(lt=(-26, 18, 0), lt_p=(0, -0.7, 0), ut=(-10, 12, 0), head=(12, 0, 0), R=(-0.15, 0.1, -1, 0.97),
                  rw=(50, 0, 0), L=(-0.3, -0.05, -0.95, 0.97), lw=(-50, 0, 0), feet=lunge("L", 1.6)), tremble=1.5),
        K(0.14, S(lt=(-26, -18, 0), lt_p=(0, -0.7, 0), ut=(-10, -12, 0), head=(12, 0, 0), R=(0.3, 0.1, -0.95, 0.97),
                  rw=(50, 0, 0), L=(0.15, -0.05, -1, 0.97), lw=(-50, 0, 0), feet=lunge("L", 1.6)), tremble=1.5),
        # and flings it open: arms thrown apart, a step back
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.85, 0.45, -0.1, 0.95),
                  L=(-0.85, -0.3, -0.1, 0.95), feet=lunge("L", 1.0)), snap=0.2, tier="Heavy", payoff=True, hit=True,
          sfx=["weigher_of_hearts/jaws"],
          fx=[FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.0, color="second", motif="spark"),
              FX("shake", intensity=0.5, dur=0.3)]),
        Tail("He straightens, arms lowered, as the beast sinks back into the pit."),
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.55, -0.6, -0.1, 0.85),
                  L=(-0.55, -0.6, -0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=1.6, color="main", motif="ember")]),
    ], notes="On all fours like the beast while the cracks spread, rearing with arms opened as jaws, the snap; recast: "
             "worrying the catch and flinging it open; he straightens."),
    strike=strike("circle", knock="down", power=14, radius=25, centre=40, catch=1.2, judged_first=True),
    release_strike=strike("line", knock="down", power=14, reach=70, width=12, catch=1.2),
    hold_fx=[FX("cracks", anchor="front", dist=30, radius=14, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main")],
)
# Hold: the Devourer sent prowling - he rears and throws one arm forward like slipping a leash: it charges 70 studs at
# the heaviest heart in range, smashing through anyone in the way (knockdown), and its jaws snap shut on the target
# if it reaches them (1.2 s).
V.release = Clip([
    K(0, V_FOURS),
    K(0.25, V_REAR, ease="out", label="release", hold=0.1, tremble=1.6,
      fx=[FX("hero", shape="beast", species="lion", anchor="front", dist=10, size=30, strike=0.6, dur=2.2,
             color="main", color2="second")]),
    K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.5, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.1, 0.1, -1, 0.97),
              rw=(50, 0, 0), L=(-0.6, -0.3, 0.3, 0.8), feet=lunge("L", 1.5)), snap=0.15, tier="Medium",
      hit=(0.0, 0.5),
      fx=[FX("trail", anchor="front", dist=10, dur=0.7, width=6.0, afterimages=6, color="main"),
          FX("burst", anchor="front", dist=35, size=4.0, count=30, dur=0.8, color="main", motif="ember"),
          FX("debris", anchor="front", dist=35, count=16, size=1.8, dur=1.0)]),
    K(0.4, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.15, 0.15, -1, 0.95),
             rw=(50, 0, 0), L=(-0.55, -0.35, 0.3, 0.8), feet=lunge("L", 1.4)), ease="inout", tremble=1.0),
    # far off the jaws snap shut: his arms clap together
    K(0.1, V_SNAP, ease="in", tier="Heavy", hit=True, mark="Impact", sfx=["weigher_of_hearts/jaws"],
      fx=jaws_fx(70)),
    K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.55, -0.6, -0.1, 0.85),
              L=(-0.55, -0.6, -0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.4),
], notes="Hold: rearing, an arm thrown forward to send the Devourer prowling 70 studs; far off its jaws snap shut.")

# =========================================================================================== F: Hall of Two Truths
# 0-1.5 s windup: kneeling on his heels, head bowed, the sky over 120 studs turning dusk-gold (super armor), he rises
# into the balance of his own arms and springs into the 40-stud jackal-headed judge (ModelSwap ~1.5 s). The giant
# lands with one huge claw sweep, tips the beam of his arms once each way as the first verdict ring shows (0.7 s) and
# brings down a two-fisted verdict (Ultimate); he stands as the level scale. For the rest of the 14 s form game code
# plays F_ClawSweep (his claw M1) and F_Weigh every 3 s.
SEIZA_POSE = S(lt=(-4, 0, 0), lt_p=(0, -1.95, 0), head=(-22, 0, 0), R=(0.3, -0.6, -0.55, 0.6),
               L=(-0.3, -0.6, -0.55, 0.6), feet=kneel("R"), legs=SEIZA)
CLAW_BACK = S(lt=(-10, -25, 0), lt_p=(0, -0.5, 0), ut=(-4, -40, 0), R=(0.85, 0.25, 0.4, 0.95), rw=(40, 0, 0),
              L=(0.3, 0.2, -0.85, 0.9), lw=(40, 0, 0), feet=wide(1.2))
CLAW_SWEEP = S(lt=(-18, 24, 0), lt_p=(0, -0.6, 0), ut=(-8, 42, 0), R=(-0.75, 0.0, -0.6, 0.97), rw=(40, 0, 0),
               L=(-0.9, 0.05, 0.35, 0.95), lw=(40, 0, 0), feet=wide(1.25))
FISTS_UP = S(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.2, 0.95, 0.2, 0.9),
             L=(-0.2, 0.95, 0.2, 0.9), feet=wide(1.1))
FISTS_DOWN = S(lt=(-40, 0, 0), lt_p=(0, -0.85, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.15, -0.6, -0.75, 0.97),
               L=(-0.15, -0.6, -0.75, 0.97), feet=wide(1.3))


def claw_fx():
    return [FX("slash", anchor="root", radius=25, arc=220, tilt=6, spin=1, width=4.0, dur=0.5, color="second",
               particles=True),
            FX("slash", anchor="root", radius=23, arc=220, tilt=10, spin=1, width=2.0, dur=0.5, color="main",
               delay=0.05),
            FX("shake", intensity=0.8, dur=0.4)]


F = Move(
    tap=Clip([
        # kneeling on his heels, head bowed, hands on his thighs: the sky turns dusk-gold
        K(0.4, SEIZA_POSE, ease="inout", hold=0.3, mark="SuperArmorStart", sfx=["weigher_of_hearts/dusk"],
          fx=[FX("darken", intensity=0.5, dur=16.0),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="second"),
              FX("field", anchor="feet", radius=120, dur=15.5, color="second")]),
        # up off his heels through a crouch...
        K(0.3, S(lt=(-24, 0, 0), lt_p=(0, -1.5, 0), ut=(-6, 0, 0), head=(-12, 0, 0), R=(0.45, -0.5, -0.5, 0.75),
                 L=(-0.45, -0.5, -0.5, 0.75), feet=squat(1.0)), ease="inout"),
        # ...and up into the balance: his arms are the beam
        K(0.3, BALANCE, ease="inout",
          fx=[FX("zone", anchor="feet", radius=40, dur=14.0, runes=True, color="main")]),
        # down into a crouch and up: he springs into the giant judge, arms thrust overhead
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.35, -0.7, -0.5, 0.8),
                  L=(-0.35, -0.7, -0.5, 0.8), feet=squat(1.0)), ease="inout", label="gather", tremble=2.0),
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, 1.2, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.1, 1, -0.05, 0.97),
                 L=(-0.1, 1, -0.05, 0.97), feet=air(0.3, 0.3), legs=DIVE_AIR, air=True), snap=0.15, hitstop=0.18,
          mark=["ModelSwap", "VFX_Form"], label="release",
          fx=[FX("hero", shape="giant", species="avatar", anchor="feet", dist=0, size=40, strike=0.2, dur=14.0,
                 color="dark", color2="main"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
              FX("shake", intensity=0.9, dur=0.6)]),
        # the giant lands and swings one huge claw sweep, from his right round to his left
        K(0.25, CLAW_BACK, ease="in", mark="Land"),
        K(0.14, CLAW_SWEEP, ease="in", tier="Heavy", hit=True, sfx=["weigher_of_hearts/claw"], fx=claw_fx()),
        # the first weighing: the beam of his arms tips one way as the verdict ring shows (0.7 s)...
        K(0.3, tweak(tipped(1), feet=wide(0.9), lt_p=(0, -0.2, 0)), ease="inout", sfx=["weigher_of_hearts/scale_tip"],
          fx=[FX("ring", anchor="front", dist=25, radius=40, dur=0.7, width=1.6, color="main"),
              FX("hero", shape="emblem", species="scale", anchor="feet", dist=0, size=60, strike=0.6, dur=2.0,
                 color="main", color2="second")]),
        # ...and the other
        K(0.3, tweak(tipped(-1), feet=wide(0.9), lt_p=(0, -0.2, 0)), ease="inout"),
        # and the two-fisted verdict from overhead
        K(0.14, FISTS_UP, ease="inout", hold=0.04, tremble=1.5),
        K(0.1, FISTS_DOWN, ease="in", tier="Ultimate", hit=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd"],
          sfx=["weigher_of_hearts/verdict_fall"],
          fx=[FX("pillar", anchor="front", dist=25, radius=14, height=160, dur=1.0, sky=True, color="main"),
              FX("ring", anchor="front", dist=25, radius=40, dur=1.0, width=5.0, count=4, color="second"),
              FX("cracks", anchor="front", dist=25, radius=40, dur=2.4, color="main"),
              FX("burst", anchor="front", dist=25, size=8.0, count=50, dur=1.2, color="main", motif="spark"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        Tail("He straightens into the level scale, the giant judge looking down on the hall."),
        K(0.5, BALANCE, ease="inout", hold=0.6, tremble=0.4,
          fx=[FX("aura", anchor="root", size=2.4, dur=3.0, color="dark"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="feather")]),
    ], notes="Kneel under a dusk-gold sky, rise into the balance of his arms, spring into the giant judge at 1.5 s, a "
             "huge claw sweep, the first weighing, a two-fisted verdict, the level scale."),
    strike=strike("circle", knock="down", power=16, at="VFX_Ultimate", radius=40, centre=25, form_s=14,
                  weigh_every=3),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="front", dist=30, width=1.0, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== Awakening: Guardian of the Scales
AWAKEN = Clip([
    # on one knee, a heart cupped in both hands before his chest, head bowed
    K(0.6, S(lt=(-8, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(-24, 0, 0), R=(-0.1, -0.1, -0.7, 0.48),
             rw=(0, 0, 60), L=(0.1, -0.1, -0.7, 0.48), lw=(0, 0, -60), feet=kneel("R")), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.45, dur=8.0),
          FX("charge", anchor="hands", size=1.8, dur=1.2, color="main")]),
    # he rises and sets the heart on one pan and the feather on the other: the arms become the beam
    K(0.8, BALANCE, ease="inout", hold=0.3, sfx=["weigher_of_hearts/feather_draw"],
      fx=[FX("burst", anchor="hand_r", size=1.4, count=10, dur=1.4, color="main", motif="spark"),
          FX("burst", anchor="hand_l", size=1.4, count=10, dur=1.4, color="second", motif="feather")]),
    # the plumb line wavers, and settles
    K(0.5, tweak(BALANCE, lt=(2, 0, 14), ut=(6, 0, 8), head=(6, -35, 0), R=(1, -0.42, -0.05, 0.92),
                 L=(-1, 0.45, -0.05, 0.92), feet=tiptoe(0.55)), ease="inout", hold=0.15,
      sfx=["weigher_of_hearts/scale_tip"],
      fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.8, color="main", motif="spark")]),
    K(0.5, tweak(BALANCE, lt=(2, 0, -12), ut=(6, 0, -7), head=(6, 35, 0), R=(1, 0.4, -0.05, 0.92),
                 L=(-1, -0.38, -0.05, 0.92), feet=tiptoe(0.55)), ease="inout", hold=0.15,
      fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.8, color="second", motif="feather")]),
    K(0.4, BALANCE, ease="inout", hold=0.5, tremble=0.5, mark="VFX_Windup"),
    # the change: his arms swing up into the ka, the jackal head of lapis and gold
    K(0.16, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.7, 0.72, -0.05, 0.72),
              rw=(-40, 0, 0), L=(-0.7, 0.72, -0.05, 0.72), lw=(-40, 0, 0), feet=tiptoe(0.55)),
      snap=0.15, hitstop=0.22, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="scale", anchor="feet", dist=0, size=24, strike=0.15, dur=4.5,
             color="second", color2="main"),
          FX("pillar", anchor="feet", radius=7, height=150, dur=1.0, color="second"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="second", motif="feather"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.2, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.7, 0.72, -0.05, 0.72),
             rw=(-40, 0, 0), L=(-0.7, 0.72, -0.05, 0.72), lw=(-40, 0, 0), feet=stand(0.6)), hold=0.7, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="dark")]),
    # the scribe's reed: he writes the verdict on his open left palm
    K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(0.05, 0.0, -0.7, 0.55), rw=(30, 0, 0), feet=stand(0.6)), ease="inout"),
    K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(-0.12, -0.05, -0.72, 0.52), rw=(30, 0, 0), feet=stand(0.6)),
      sfx=["weigher_of_hearts/judged"],
      fx=[FX("burst", anchor="hand_l", size=0.8, count=6, dur=0.5, color="second", motif="glyph")]),
    K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(0.02, -0.1, -0.72, 0.52), rw=(30, 0, 0), feet=stand(0.6))),
    K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(-0.1, -0.1, -0.72, 0.52), rw=(30, 0, 0), feet=stand(0.6)),
      fx=[FX("burst", anchor="hand_l", size=0.8, count=6, dur=0.5, color="second", motif="glyph")]),
    # into the temple-wall stride, the verdict kept
    K(0.5, FRIEZE, ease="inout", hold=0.9,
      fx=[FX("ring", anchor="feet", radius=16, dur=0.8, width=1.6, color="second")]),
], notes="Kneel with a heart cupped, set heart and feather on the beam of his arms, wait for the plumb line, the ka, "
         "write the verdict on his palm, a temple-wall stride.")


# =========================================================================================== v5 extras
# Heavy Hearts, the body tell (upper body, over anything): an enemy's heart outweighs the feather and they turn
# Judged. His head snaps to them and the beam of his arms tips their way, the low palm turned down like a sinking pan.
JUDGEMENT = Extra("Judgement", Clip([
    K(0.12, S(lt=(2, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 20, 0), head=(-2, 30, 0), R=(0.9, -0.3, -0.25, 0.9),
              rw=(0, 0, 70), L=(-0.85, 0.35, -0.25, 0.9), lw=(0, 0, -60), feet=stand(0.6)), snap=0.12,
      sfx=["weigher_of_hearts/judged"],
      fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.5, color="main", motif="feather")]),
    K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 22, 0), head=(-2, 32, 0), R=(0.88, -0.38, -0.25, 0.9),
              rw=(0, 0, 70), L=(-0.85, 0.42, -0.25, 0.9), lw=(0, 0, -60), feet=stand(0.6)), ease="inout",
      hold=0.25, tremble=0.6),
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.12, 0), ut=(4, 8, 0), head=(-2, 12, 0), R=(0.3, -0.9, 0.0, 0.9),
             L=(-0.3, -0.9, 0.0, 0.9), feet=stand(0.6)), ease="inout", hold=0.1),
], mask="upper", notes="An enemy turns Judged (upper body): his head snaps to them and the beam of his arms tips "
                       "their way."), role="overlay")

# Linen of the First Mummy (passive, upper body): the fifth strip winds round a Judged enemy and they are Wrapped -
# he pulls the linen taut between his fists across his chest, a hard tug.
BIND_LINEN = Extra("BindLinen", Clip([
    K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.1, 0.1, -0.6, 0.45),
              L=(-0.1, 0.1, -0.6, 0.45), feet=stand(0.6)), ease="inout"),
    K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.25, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.7, 0.05, -0.45, 0.8),
             L=(-0.7, 0.05, -0.45, 0.8), feet=stand(0.65)), snap=0.15, sfx=["weigher_of_hearts/wrapped"],
      fx=[FX("tether", anchor="hands", width=0.6, dur=0.6, color="core"),
          FX("burst", anchor="hands", size=1.2, count=10, dur=0.6, color="accent", motif="leaf")]),
    K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.25, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.72, 0.05, -0.45, 0.82),
             L=(-0.72, 0.05, -0.45, 0.82), feet=stand(0.65)), hold=0.15, tremble=1.2),
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.12, 0), ut=(4, 0, 0), R=(0.3, -0.9, 0.0, 0.9), L=(-0.3, -0.9, 0.0, 0.9),
             feet=stand(0.6)), ease="inout"),
], mask="upper", notes="A Judged enemy is Wrapped (upper body): the linen pulled taut between his fists, a hard tug."),
    role="passive")

# X, each later pass through the standing gates (6 s): he steps out of the far gate in profile and flings his palm up,
# and the gold path flashes behind him (8 studs up, tier 3).
GATE_STEP = Extra("GateStep", Clip([
    K(0.12, S(lt=(0, -10, 0), lt_p=(0, -0.25, 0), ut=(2, 0, 0), R=(0.15, 0.0, -1, 0.95),
              L=(-0.25, -0.95, 0.2, 0.9), feet=lunge("L", 1.2, w=0.3)), mark="VFX_Gate",
      sfx=["weigher_of_hearts/gate_pass"],
      fx=[FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="second", motif="dust"),
          FX("beam", anchor="front", length=60, width=3.0, dur=0.4, color="second", delay=-0.1)]),
    K(0.12, tweak(PALM_SKY, lt=(10, 10, 0)), snap=0.2, tier="Medium", hit=True,
      fx=[FX("pillar", anchor="front", dist=-20, radius=6, height=60, dur=0.7, color="second"),
          FX("shake", intensity=0.35, dur=0.2)]),
    K(0.14, PALM_DOWN, ease="inout", hold=0.1),
    K(0.3, FRIEZE, ease="inout", hold=0.1),
], notes="X, a later pass through the gates: out of the far gate in profile, the palm flung up as the path flashes."),
    role="outcome", key="X", strike=strike("line", knock="up", power=8, reach=60, width=8),
    motion=teleport("VFX_Gate", 60))

# F, in the form: the giant judge's claw M1 - one huge two-armed sweep from his right round to his left (25 studs,
# tier 4).
CLAW = Extra("ClawSweep", Clip([
    K(0.2, CLAW_BACK, ease="inout", hold=0.06),
    K(0.12, CLAW_SWEEP, ease="in", tier="Heavy", hit=True, sfx=["weigher_of_hearts/claw"], fx=claw_fx()),
    K(0.3, tweak(CLAW_SWEEP, lt=(-10, 20, 0), lt_p=(0, -0.55, 0)), ease="out", hold=0.12),
], notes="The giant's claw: one huge two-armed sweep right to left."),
    role="form", key="F", strike=strike("cone", knock="back", power=10, reach=25, angle=220))

# F, every 3 s in the form (upper body): the temple-sized scale weighs everyone - the beam of his arms tips toward the
# heaviest, the verdict ring shows 0.7 s and falls on the Judged; the Devourer bites the heaviest.
WEIGH = Extra("Weigh", Clip([
    K(0.25, BALANCE, ease="inout", sfx=["weigher_of_hearts/scale_tip"],
      fx=[FX("ring", anchor="front", dist=25, radius=12, dur=0.7, width=1.4, color="main")]),
    K(0.3, tipped(1, 0.9), ease="inout", hold=0.15),
    K(0.12, tipped(-1, 0.4), snap=0.15, sfx=["weigher_of_hearts/verdict_fall"],
      fx=[FX("pillar", anchor="front", dist=25, radius=8, height=160, dur=0.7, sky=True, color="main"),
          FX("burst", anchor="front", dist=25, size=3.0, count=24, dur=0.8, color="second", motif="feather")]),
    K(0.3, BALANCE, ease="inout", hold=0.1),
], mask="upper", notes="Every 3 s in the form (upper body): the beam of his arms tips toward the heaviest heart and "
                       "the verdict falls."), role="overlay", key="F")

KIT = Kit("The Weigher of Hearts", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[JUDGEMENT, BIND_LINEN, GATE_STEP, CLAW, WEIGH],
          notes="v5: Tip the Scale, Walk Back Through and Shake and Fling recasts; the Negative Confession as C's "
                "own hold loop and release; the weighing circle, the single gate and the prowling Devourer as hold "
                "releases; the Judgement and BindLinen tells; X_GateStep, F_ClawSweep and F_Weigh.")
