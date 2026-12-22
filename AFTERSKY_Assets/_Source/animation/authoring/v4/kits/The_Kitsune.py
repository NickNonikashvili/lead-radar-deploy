"""The Kitsune (Fable Form, bare hands with paper-fan flicks): Tamamo-no-Mae, court lady and nine-tailed fox.

Graceful, sly and light on her feet: court poise (folded hands, a fan at the lips, a bow) that drops without warning
into fox poses (on all fours, paws at the chin, a howl). v5: staged moves, contact hitstop, sound cues, extras
(plans/The_Kitsune.json). Every clip is its own scene:
  M1   backhand fan flick, a rising left-hand fan cut onto the toes, a fan-dancer's turn with one arm high, and the
       tail-whip: a low cossack sweep round on one leg that pops up into a two-fan thrust of fire.
  Z    The Star Ball: she breathes on the pearl, raises it on one leg, the spinning sidearm throw, shades her eyes |
       recast on hit: Leap for It (a bound to snatch the returning pearl overhead) | tail: the pearl by her cheek.
       Hold: the pearl whirled round her on a foxfire thread.
  X    The Lamps Go Out: a sleeve-gust snuffs the lights (0.3 s), she curls in round the glow, blazes in the air in
       a star shape and floats down | tail: hands folded.
  C    Rain from a Clear Sky: palm up to the sun-shower, kneels to lay the lanterns, sweeps the line, three bridal
       steps as they burst one after another, a twirl as the last pops | tail: hands clasped in the rain.
  V    The Killing Stone: points the stone down from the sky, hauls its shrine rope hand over hand, the last heave
       lands it at 1.0 s | recast: Haul the Rope (the stone grinds 10 studs toward her) | tail: a fan over her smile.
       Hold: a fan snapped open splits the stone into five shards.
  F    Golden Fur, White Face: a hand-mask over her face, the 1 s foxfire spin, the change in the air, down on all
       fours in a sweep of tails, a howl | tail: the nine tails fanned like a halo. Form extras: TailSweep (M1),
       Bound (Flight Across Nasu, the recast) and NinthBound (the 9th bound's eruption).
  Awaken  Tenko: curled like a sleeping fox while three foxfires light, she unfolds into the air, prayer hands high
       (the gold change), a slow aerial turn, lands on one leg like a crane and bows as a court lady.
  Extras  Possess (overlay: the fox-shadow sign, Kitsunetsuki), NineTails (overlay: the 9-tail tell), TailLoss
       (outcome: two tails knocked away), Z PearlPickup (outcome: scooping up the dropped star ball).
"""
from powers_v4_lib import *  # noqa: F401,F403

KID = "the_kitsune/"

# ---- the fox crouch: on all fours, hands planted ahead (used by the transform and its landing only) --------------
FOX = S(lt=(-42, 0, 0), lt_p=(0, -1.25, 0), ut=(-14, 0, 0), head=(26, 0, 0), R=(0.25, -0.85, -0.45, 0.95),
        L=(-0.25, -0.85, -0.45, 0.95), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=squat(0.85))

# =========================================================================================== M1: four fan swipes
M1 = [
    # 1. backhand fan flick: the right hand sweeps from the left shoulder out flat to the right
    Clip([
        K(0.13, S(lt=(-4, 28, 0), lt_p=(0, -0.35, 0), ut=(0, 16, 0), R=(-0.85, 0.3, -0.35, 0.85), rw=(0, 0, 40),
                  L=(-0.35, -0.6, 0.5, 0.8), feet=lunge("R", 0.6))),
        K(0.08, S(lt=(-10, -30, 0), lt_p=(0, -0.5, 0), ut=(-4, -22, 0), R=(0.95, 0.05, -0.3, 0.95), rw=(0, 0, -45),
                  L=(-0.4, -0.55, 0.5, 0.8), feet=lunge("R", 1.1)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=6, spin=-1, width=1.0, dur=0.2, color="second",
                 particles=True),
              FX("burst", anchor="hand_r", size=0.9, count=8, dur=0.35, color="second", motif="spark")]),
        K(0.15, S(lt=(-6, -26, 0), lt_p=(0, -0.45, 0), ut=(-2, -18, 0), R=(0.85, -0.2, -0.4, 0.9), rw=(0, 0, -30),
                  L=(-0.4, -0.55, 0.45, 0.8), feet=lunge("R", 1.0)), hold=0.08),
    ], notes="Backhand fan flick from the left shoulder out to the right."),
    # 2. the left fan rips up from low right to high left as she rises onto her toes
    Clip([
        K(0.12, S(lt=(-14, -24, 0), lt_p=(0, -0.75, 0), ut=(-8, -16, 0), L=(0.75, -0.65, -0.3, 0.9), lw=(20, 0, 0),
                  R=(0.5, -0.3, 0.5, 0.75), feet=wide(0.9))),
        K(0.08, S(lt=(8, 34, 0), lt_p=(0, 0.0, 0), ut=(10, 22, 0), head=(-6, 0, 0), L=(-0.6, 0.8, -0.3, 0.95),
                  lw=(-50, 0, 0), R=(0.6, -0.5, 0.3, 0.8), feet=tiptoe(0.5)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=-62, spin=1, width=1.1, dur=0.22, color="second",
                 particles=True),
              FX("burst", anchor="hand_l", size=0.9, count=8, dur=0.35, color="main", motif="drop")]),
        K(0.15, S(lt=(4, 28, 0), lt_p=(0, -0.2, 0), ut=(6, 18, 0), L=(-0.5, 0.65, -0.4, 0.9), lw=(-30, 0, 0),
                  R=(0.55, -0.55, 0.3, 0.8), feet=stand(0.55)), hold=0.08),
    ], notes="Rising left-hand fan cut, low right to high left, onto the toes."),
    # 3. a fan-dancer's turn on one leg, right arm high and left low, ending in a downward flick
    Clip([
        K(0.12, S(lt=(4, -20, 0), lt_p=(0, -0.2, 0), ut=(6, -10, 0), R=(0.3, 0.9, -0.2, 0.92), rw=(0, 0, 30),
                  L=(-0.6, -0.6, 0.45, 0.9), feet=one_leg("L", 0.8)),
          fx=[FX("slash", anchor="root", radius=9, arc=330, tilt=-30, spin=1, width=1.1, dur=0.3, color="second",
                 particles=True, delay=0.05)]),
        K(0.28, S(lt=(-6, 10, 0), lt_p=(0, -0.3, 0), ut=(-2, 6, 0), R=(0.35, 0.85, -0.3, 0.92), rw=(0, 0, 30),
                  L=(-0.7, -0.55, 0.35, 0.9), feet=tiptoe(0.45)), spin=360, hit=(-0.12, 0.04),
          mark="ComboWindow@+0.1"),
        K(0.09, S(lt=(-22, 6, 0), lt_p=(0, -0.8, 0), ut=(-10, 4, 0), head=(12, 0, 0), R=(0.2, -0.45, -0.85, 0.95),
                  rw=(-50, 0, 0), L=(-0.65, 0.4, 0.5, 0.9), feet=lunge("R", 1.3)), snap=0.15, hitstop=0.05,
          fx=[FX("burst", anchor="front", dist=4, size=1.1, count=10, dur=0.4, color="second", motif="spark")]),
        K(0.13, S(lt=(-16, 6, 0), lt_p=(0, -0.7, 0), ut=(-6, 2, 0), R=(0.25, -0.55, -0.75, 0.92), rw=(-30, 0, 0),
                  L=(-0.6, 0.3, 0.55, 0.9), feet=lunge("R", 1.25)), hold=0.06),
    ], notes="Fan-dancer's turn to the left on one leg, one arm high, one low, ending in a down-flick."),
    # 4. the tail-whip: a low cossack sweep spun round on one leg, then up into a two-fan thrust of fire
    Clip([
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(0.35, -0.9, -0.2, 0.92),
                 L=(-0.3, -0.9, -0.15, 0.92), feet={"R": (1.9, -0.2, 0), "L": (-0.35, 0.2, 0)})),
        K(0.26, S(lt=(-28, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(0.35, -0.9, -0.25, 0.92),
                 L=(-0.3, -0.9, -0.2, 0.92), feet={"R": (1.95, -0.3, 0), "L": (-0.35, 0.2, 0.15)}), spin=-360,
          hit=(-0.2, 0.0),
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=0, spin=-1, width=2.0, dur=0.35, color="accent",
                 particles=True, delay=-0.28)]),
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.2, 0.0, -1, 0.95),
                 rw=(-60, 0, 0), L=(-0.2, 0.0, -1, 0.95), lw=(-60, 0, 0), feet=lunge("L", 1.5)),
          snap=0.25, hitstop=0.12, hit=True, sfx=[KID + "fan_snap"],
          fx=[FX("cone", anchor="front", length=12, angle=50, dur=0.45, color="second"),
              FX("burst", anchor="front", dist=6, size=2.2, count=20, dur=0.6, color="accent", motif="spark"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), R=(0.4, -0.2, -0.85, 0.85), rw=(-30, 0, 0),
                 L=(-0.4, -0.2, -0.85, 0.85), lw=(-30, 0, 0), feet=lunge("L", 1.35)), hold=0.15),
    ], notes="Tail-whip: a cossack sweep spun round on one leg, up into a two-fan thrust of fire; 0.35 s stagger."),
]

# =========================================================================================== Z: The Star Ball
Z = Move(
    tap=Clip([
        # she cradles the pearl at her chest and breathes on it, knees together: it chimes awake
        K(0.16, S(lt=(-10, 10, 0), lt_p=(0, -0.35, 0), ut=(-8, 6, 0), head=(-18, 0, 0), R=(-0.7, -0.3, -0.65, 0.82),
                  L=(0.7, -0.3, -0.65, 0.82), feet=stand(0.4)), ease="inout", hold=0.04, sfx=[KID + "pearl_chime"],
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, color="main"),
              FX("burst", anchor="hands", size=1.0, count=10, dur=0.5, color="second", motif="star")]),
        # raised high in the right hand, left hand sighting the target, on one leg
        K(0.16, S(lt=(10, -14, 0), lt_p=(0, -0.15, 0), ut=(10, -10, 0), head=(-4, 10, 0), R=(0.4, 0.85, 0.25, 0.9),
                  L=(-0.3, 0.15, -1, 0.9), feet=one_leg("L", 1.0)), label="gather", hold=0.06, tremble=1.5,
          fx=[FX("charge", anchor="hand_r", size=3.0, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=8, width=0.9, dur=0.5, color="second")]),
        # the spinning sidearm throw: a full turn, the pearl let go at the end of it (55 studs out, then home)
        K(0.28, S(lt=(-18, 26, 0), lt_p=(0, -0.65, 0), ut=(-8, 20, 0), head=(10, -10, 0), R=(-0.55, 0.0, -0.85, 0.92),
                  rw=(-40, 0, 0), L=(-0.7, -0.2, 0.55, 0.85), feet=lunge("R", 1.5)), spin=-360,
          mark="Release", hit=(0.0, 0.25), tier="Medium", label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.4, range=55, speed=110, trail=True, impact=True,
                 color="main", motif="star"),
              FX("slash", anchor="root", radius=10, arc=330, tilt=8, spin=-1, width=1.4, dur=0.3, color="second",
                 delay=-0.22),
              FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.5, color="second", motif="star"),
              FX("shake", intensity=0.25, dur=0.2)]),
        # she shades her eyes to watch it go, hip cocked, a hand on the hip: the ready pose
        K(0.2, S(lt=(2, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, -6), head=(2, 0, 8), R=(-0.76, 0.58, -0.3, 0.92),
                 L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.55)), ease="inout", hold=0.1),
        Cut("Leap for It", window=0.7, on_hit=True,
            strike=strike("circle", knock="up", power=5, radius=8, centre=2),
            motion=leap("VFX_Jump", "Land", 12, 5),
            notes="She bounds 12 studs forward to meet the returning pearl and snatches it overhead in a burst of "
                  "starlight (tier 1, pops them up, a tail on the catch). Skip it to stay back and keep the 20% "
                  "refund."),
        # a quick crouch to spring...
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(-0.3, -0.5, -0.6, 0.85),
                 L=(0.3, -0.5, -0.6, 0.85), feet=squat(0.6)), ease="in", mark="VFX_Jump"),
        # ...a leap and a two-handed snatch overhead as the pearl comes home
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(-0.25, 0.75, -0.6, 0.9),
                  L=(0.25, 0.75, -0.6, 0.9), feet=air(0.4, 0.7), air=True), snap=0.15, hit=True, tier="Medium",
          payoff=True, sfx=[KID + "pearl_catch"],
          fx=[FX("burst", anchor="hands", size=2.4, count=24, dur=0.6, color="main", motif="star"),
              FX("ring", anchor="hands", radius=8, width=0.9, dur=0.5, air=True, color="second"),
              FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=3, color="second")]),
        # down on one knee with the pearl at her hip
        K(0.2, S(lt=(-14, 14, 0), lt_p=(0, -1.3, 0), ut=(-4, 10, 0), R=(-0.3, -0.8, -0.4, 0.85),
                 L=(-0.5, -0.6, -0.5, 0.85), feet=kneel("R")), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=7, width=0.9, dur=0.45, color="second")]),
        Tail("Rising, the pearl held up by her cheek, the other hand tucked behind her back."),
        K(0.35, S(lt=(4, -12, 6), lt_p=(0, -0.25, 0), ut=(6, -8, 4), head=(-4, 14, 10), R=(-0.6, 0.55, -0.55, 0.75),
                  rw=(30, 0, 0), L=(0.2, -0.6, 0.75, 0.8), feet=stand(0.5)), ease="inout", hold=0.4,
          fx=[FX("aura", anchor="hand_r", size=1.4, dur=1.2, color="main"),
              FX("burst", anchor="hand_r", size=1.2, count=10, dur=1.0, color="second", motif="star")]),
    ], notes="Breathes on the pearl, raises it on one leg, the spinning throw at 0.70 s, shades her eyes (stage 1, "
             "0.98 s); recast on hit: Leap for It (a bound to snatch the returning pearl overhead); tail: the pearl "
             "by her cheek."),
    # the hold: the pearl whirled on a foxfire thread in a 14-stud orbit around her for 2 s
    release=Clip([
        K(0.14, S(lt=(-6, -20, 0), lt_p=(0, -0.45, 0), ut=(-2, -14, 0), head=(0, 10, 0), R=(0.9, 0.3, 0.2, 0.95),
                  L=(-0.5, -0.5, -0.4, 0.8), feet=wide(0.8)), ease="out", sfx=[KID + "thread"],
          fx=[FX("tether", anchor="hand_r", dist=14, width=0.9, dur=0.6, color="second")]),
        K(0.62, S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-2, -14, 0), head=(0, 10, 0), R=(0.9, 0.35, 0.2, 0.95),
                  L=(-0.5, -0.5, -0.4, 0.8), feet=wide(0.8)), spin=-360, hit=(-0.3, 0.1), tier="Light",
          sfx=[KID + "pearl_chime"],
          fx=[FX("ring", anchor="feet", radius=14, width=1.6, dur=0.6, color="main"),
              FX("trail", anchor="hand_r", dur=0.6, width=2.0, afterimages=0, color="main")]),
        K(0.62, S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-2, -14, 0), head=(0, 10, 0), R=(0.9, 0.4, 0.2, 0.95),
                  L=(-0.5, -0.5, -0.4, 0.8), feet=wide(0.8)), spin=-360, hit=(-0.3, 0.1), tier="Light",
          fx=[FX("ring", anchor="feet", radius=14, width=1.6, dur=0.6, color="main"),
              FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.5, color="second", motif="star")]),
        K(0.62, S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-2, -14, 0), head=(0, 10, 0), R=(0.9, 0.35, 0.2, 0.95),
                  L=(-0.5, -0.5, -0.4, 0.8), feet=wide(0.8)), spin=-360, hit=(-0.3, 0.1), tier="Light",
          fx=[FX("ring", anchor="feet", radius=14, width=1.6, dur=0.6, color="main"),
              FX("trail", anchor="hand_r", dur=0.6, width=2.0, afterimages=0, color="main")]),
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(-0.6, 0.55, -0.55, 0.75),
                  L=(0.6, 0.5, -0.55, 0.75), feet=stand(0.5)), snap=0.15, sfx=[KID + "pearl_catch"],
          fx=[FX("burst", anchor="hands", size=1.8, count=16, dur=0.5, color="main", motif="star")]),
        K(0.35, S(lt=(4, -12, 6), lt_p=(0, -0.25, 0), ut=(6, -8, 4), head=(-4, 14, 10), R=(-0.6, 0.55, -0.55, 0.75),
                  rw=(30, 0, 0), L=(0.2, -0.6, 0.75, 0.8), feet=stand(0.5)), ease="inout", hold=0.35),
    ], notes="Hold: the pearl whirled round her on a foxfire thread, three turns in 2 s (14-stud orbit), caught."),
    strike=strike("line", knock="none", power=6, at="Release", reach=55, width=6),
    release_strike=strike("circle", knock="none", power=4, radius=14),
    hold_fx=[FX("ring", anchor="feet", radius=14, dur=0.4, width=0.9, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="second"),
             FX("trail", anchor="root", dur=0.4, width=1.6, afterimages=0, loop=True, color="main")],
)

# =========================================================================================== X: The Lamps Go Out
X = Move(
    tap=Clip([
        # both sleeves drawn back to the right...
        K(0.1, S(lt=(-8, -30, 0), lt_p=(0, -0.45, 0), ut=(-4, -20, 0), R=(0.9, -0.35, 0.2, 0.92),
                 L=(0.6, -0.5, -0.5, 0.9), feet=lunge("R", 0.9))),
        # ...and swept low to the left: the gust (the 0.3 s tell) gutters every light out
        K(0.12, S(lt=(-12, 34, 0), lt_p=(0, -0.55, 0), ut=(-6, 22, 0), R=(-0.6, -0.4, -0.65, 0.9),
                  L=(-0.9, -0.3, 0.25, 0.92), feet=lunge("R", 0.9)), ease="inout",
          sfx=[SFX(KID + "gust", delay=-0.05)],
          fx=[FX("darken", intensity=0.7, dur=2.0, delay=-0.05),
              FX("cyclone", anchor="root", radius=16, height=10, dur=0.5, color="dark", delay=-0.05),
              FX("ring", anchor="feet", radius=20, width=1.6, dur=0.5, color="dark", delay=-0.05)]),
        # she curls in on herself, hugging the light
        K(0.08, S(lt=(-30, 0, 0), lt_p=(0, -1.15, 0), ut=(-16, 0, 0), head=(-12, 0, 0), R=(-0.86, -0.3, -0.4, 0.92),
                  L=(0.86, -0.3, -0.4, 0.92), feet=squat(0.55)), ease="inout", label="gather", tremble=2.0,
          fx=[FX("charge", anchor="root", size=5.0, dur=0.3, color="second")]),
        # BLAZE: flung open in a star shape in the air, a 20-stud radiant nova (0.8 s dazzle)
        K(0.1, S(lt=(14, 0, 0), lt_p=(0, 1.5, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.75, 0.6, -0.1, 0.95),
                 rw=(-40, 0, 0), L=(-0.75, 0.6, -0.1, 0.95), lw=(-40, 0, 0), feet=air(0.6, 0.2), legs=STAR_AIR,
                 air=True), snap=0.15, hit=True, tier="Medium", label="release", sfx=[KID + "blaze"],
          fx=[FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("ring", anchor="feet", radius=20, width=3.5, count=2, dur=0.7, color="main"),
              FX("burst", anchor="root", size=6.0, count=46, dur=0.9, color="main", motif="star"),
              FX("pillar", anchor="feet", radius=6, height=60, dur=0.7, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # she hangs there shining, arms opening level
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, 1.9, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.95, 0.1, -0.2, 0.95),
                  L=(-0.95, 0.1, -0.2, 0.95), feet=air(0.2, 0.2), air=True), ease="inout", hold=0.1, tremble=1.0,
          fx=[FX("aura", anchor="root", size=2.2, dur=1.4, color="second"),
              FX("rays", anchor="feet", radius=22, count=8, height=140, dur=1.6, color="second")]),
        # and floats down onto her toes
        K(0.28, S(lt=(-4, -6, 2), lt_p=(0, -0.3, 0), ut=(-2, -4, 0), head=(-6, 8, 6), R=(0.6, -0.4, -0.3, 0.9),
                  L=(-0.6, -0.4, -0.3, 0.9), feet=tiptoe(0.45)), ease="inout", mark="Land"),
        Tail("Hands folded demurely at her waist, head tipped, while starlight settles round her."),
        K(0.3, S(lt=(-6, -8, 4), lt_p=(0, -0.3, 0), ut=(-2, -6, 0), head=(-8, 10, 10), R=(-0.66, -0.69, -0.33, 0.93),
                 L=(0.66, -0.69, -0.33, 0.93), feet=tiptoe(0.4)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=4.0, count=26, dur=1.4, color="main", motif="star"),
              FX("zone", anchor="feet", radius=20, dur=1.6, color="second")]),
    ], notes="A sleeve-gust snuffs the lights (0.3 s tell), she curls in round the glow and blazes in a star shape at "
             "0.47 s, hangs shining and floats down (1.07 s); tail: hands folded."),
    strike=strike("circle", knock="none", power=9, radius=20),
    hold_fx=[FX("darken", intensity=0.5, dur=0.4, loop=True),
             FX("charge", anchor="root", size=4.0, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Rain from a Clear Sky
C = Move(
    tap=Clip([
        # a palm turned up to the sun-shower, face lifted
        K(0.18, S(lt=(8, 10, 0), lt_p=(0, -0.2, 0), ut=(8, 6, 0), head=(-20, 0, 0), L=(-0.3, 0.8, -0.5, 0.85),
                  lw=(40, 0, 0), R=(-0.7, -0.4, -0.55, 0.85), feet=stand(0.5)), ease="inout", hold=0.06,
          sfx=[KID + "sun_shower"],
          fx=[FX("rays", anchor="feet", radius=30, count=8, height=150, dur=2.0, color="accent"),
              FX("burst", anchor="head", size=6.0, count=40, dur=1.6, color="second", motif="drop")]),
        # she kneels and lays both palms on the ground: the wisps line up as lanterns along the 60-stud path
        K(0.2, S(lt=(-34, 0, 0), lt_p=(0, -1.4, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, -0.85, -0.5, 0.95),
                 L=(-0.15, -0.85, -0.5, 0.95), feet=kneel("L")), ease="inout", label="gather", hold=0.08,
          tremble=1.2,
          fx=[FX("spikes", anchor="front", dist=4, pattern="line", length=60, count=8, height=8, dur=1.2,
                 color="main"),
              FX("charge", anchor="hands", size=2.2, dur=0.4, color="second")]),
        # rising, she sweeps the right arm along the path, up on one foot
        K(0.16, S(lt=(-10, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), R=(0.1, 0.2, -1, 0.95), rw=(-40, 0, 0),
                  L=(-0.8, -0.3, 0.45, 0.9), feet=one_leg("L", 0.7)), snap=0.12, label="release",
          fx=[FX("tether", anchor="front", dist=30, width=1.0, dur=0.5, color="second"),
              FX("trail", anchor="front", dist=6, dur=0.6, width=2.5, afterimages=0, color="main")]),
        # the procession: three bridal steps, a lantern flicked off at each one, bursting one after another
        K(0.17, S(lt=(-4, 12, 0), lt_p=(0, -0.4, 0), ut=(0, 8, 0), head=(-4, -10, 0), R=(0.95, 0.15, -0.1, 0.92),
                  rw=(0, 0, -40), L=(0.7, -0.7, -0.3, 0.92), feet=lunge("L", 0.6)), ease="inout", hit=(0.0, 0.1),
          tier="Light", sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=15, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=15, radius=10, width=1.2, dur=0.5, color="second")]),
        K(0.17, S(lt=(-4, -12, 0), lt_p=(0, -0.4, 0), ut=(0, -8, 0), head=(-4, 10, 0), L=(-0.95, 0.15, -0.1, 0.92),
                  lw=(0, 0, 40), R=(-0.7, -0.7, -0.3, 0.92), feet=stand(0.55)), ease="inout", hit=(0.0, 0.1),
          tier="Light", sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=30, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=30, radius=10, width=1.2, dur=0.5, color="second")]),
        K(0.17, S(lt=(-2, 0, 0), lt_p=(0, -0.4, 0), ut=(2, 0, 0), head=(-6, 0, 0), R=(0.8, 0.4, -0.3, 0.92),
                  L=(-0.8, 0.4, -0.3, 0.92), feet=lunge("R", 0.6)), ease="inout", hit=(0.0, 0.1), tier="Light",
          sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=45, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=45, radius=10, width=1.2, dur=0.5, color="second")]),
        # a twirl with both arms raised as the last lantern pops like a firecracker at 60 studs
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(0.4, 0.85, -0.2, 0.92),
                 L=(-0.4, 0.85, -0.2, 0.92), feet=tiptoe(0.45)), spin=360, hit=(0.0, 0.1), tier="Medium",
          sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=60, size=4.0, count=30, dur=0.8, color="accent", motif="star"),
              FX("ring", anchor="front", dist=60, radius=10, width=1.6, dur=0.6, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.3, dur=0.2)]),
        Tail("Hands clasped at her chest, face tipped up into the sunlit rain."),
        K(0.3, S(lt=(4, 0, 6), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-16, 0, 12), R=(-0.86, -0.2, -0.45, 0.9),
                 L=(0.86, -0.2, -0.45, 0.9), feet=stand(0.45)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=5.0, count=30, dur=1.6, color="second", motif="drop")]),
    ], notes="Palm up to the sun-shower, kneels to lay the lantern line, sweeps it; three bridal steps as the "
             "lanterns burst one after another, a twirl as the last pops at 60 studs (1.46 s); tail: hands clasped."),
    release=Clip([
        # she rises drawing the sun-shower over her head like a bride's hood, and the procession sets off
        K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=stand(0.45)), ease="out", mark="VFX_Walk",
          sfx=[KID + "sun_shower"],
          fx=[FX("burst", anchor="head", size=5.0, count=40, dur=2.4, color="second", motif="drop"),
              FX("aura", anchor="root", size=1.6, dur=2.4, color="second"),
              FX("trail", anchor="root", dur=2.2, width=2.5, afterimages=3, color="main")]),
        # quick bridal steps along the lantern line, veiled in the rain
        K(0.25, S(lt=(0, 8, -4), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(8, -4, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=lunge("L", 0.45)), ease="inout"),
        # the first lantern bursts behind her as she passes: a glance back over the shoulder
        K(0.25, S(lt=(0, -8, 4), lt_p=(0, -0.2, 0), ut=(2, -4, 0), head=(4, 30, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=lunge("R", 0.45)), ease="inout", hit=(0.0, 0.1), tier="Light",
          sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=-3, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=-3, radius=5, width=1.2, dur=0.5, color="second")]),
        K(0.25, S(lt=(0, 8, -4), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(8, -4, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=lunge("L", 0.45)), ease="inout"),
        K(0.25, S(lt=(0, -8, 4), lt_p=(0, -0.2, 0), ut=(2, -4, 0), head=(4, -30, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=lunge("R", 0.45)), ease="inout", hit=(0.0, 0.1), tier="Light",
          sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=-3, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=-3, radius=5, width=1.2, dur=0.5, color="second")]),
        K(0.25, S(lt=(0, 8, -4), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(8, -4, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=lunge("L", 0.45)), ease="inout"),
        K(0.25, S(lt=(0, -8, 4), lt_p=(0, -0.2, 0), ut=(2, -4, 0), head=(4, 30, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=lunge("R", 0.45)), ease="inout", hit=(0.0, 0.1), tier="Light",
          sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=-3, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=-3, radius=5, width=1.2, dur=0.5, color="second")]),
        K(0.25, S(lt=(0, 8, -4), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(8, -4, 0), R=(0.3, 0.85, -0.4, 0.55),
                  L=(-0.3, 0.85, -0.4, 0.55), feet=lunge("L", 0.45)), ease="inout"),
        # at the end of the line she twirls, the veil flung open, as the last lantern pops like a firecracker
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.65, 0.55, -0.3, 0.92),
                  L=(-0.65, 0.55, -0.3, 0.92), feet=tiptoe(0.45)), spin=360, hit=(0.0, 0.1), tier="Medium",
          mark="VFX_Twirl", sfx=[KID + "lantern_pop"],
          fx=[FX("burst", anchor="front", dist=-3, size=4.0, count=30, dur=0.8, color="accent", motif="star"),
              FX("ring", anchor="front", dist=-3, radius=5, width=1.6, dur=0.6, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # a court lady's bow, hands folded at her waist
        K(0.3, S(lt=(18, 0, 0), lt_p=(0, -0.3, 0), ut=(14, 0, 0), head=(12, 0, 0), R=(-0.15, -0.6, -0.6, 0.6),
                 L=(0.15, -0.6, -0.6, 0.6), feet=stand(0.4)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=4.0, count=24, dur=1.2, color="second", motif="drop")]),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(0, 0, 0), R=(0.3, -0.85, 0.1, 0.85),
                 L=(-0.3, -0.85, 0.1, 0.85), feet=stand(0.5)), ease="inout"),
    ], notes="Hold: the procession walk. She rises drawing the sun-shower over her head like a bride's hood and walks "
             "the 60-stud lantern line in quick bridal steps for 2 s, glancing back as each lantern bursts behind her "
             "(every 15 studs), twirls as the last one pops and bows."),
    strike=strike("line", knock="none", power=8, reach=60, width=10),
    release_strike=strike("circle", knock="none", power=8, radius=5, centre=-3),
    release_motion=dash("VFX_Walk", "VFX_Twirl", 60),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, loop=True, color="main"),
             FX("burst", anchor="head", size=3.0, count=10, dur=0.4, loop=True, color="second", motif="drop")],
)

# =========================================================================================== V: The Killing Stone
V_HAUL = S(lt=(16, 0, 0), lt_p=(0, -0.7, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.6, -0.1, -0.75, 0.75),
           L=(0.6, -0.1, -0.75, 0.75), feet=wide(1.05))
V_REACH = S(lt=(10, 10, 0), lt_p=(0, -0.55, 0), ut=(6, 8, 0), head=(-12, 0, 0), R=(-0.1, 0.95, -0.25, 0.92),
            L=(0.6, -0.15, -0.7, 0.8), feet=wide(1.0))
V_KNEEL = S(lt=(20, -6, 0), lt_p=(0, -1.4, 0), ut=(10, -4, 0), head=(-6, 0, 0), R=(0.3, -0.8, 0.45, 0.92),
            L=(-0.3, -0.8, 0.45, 0.92), feet=kneel("R"))
V = Move(
    tap=Clip([
        # she points the stone down out of the sky: its 1 s shadow spreads 30 studs ahead
        K(0.2, S(lt=(10, -10, 0), lt_p=(0, -0.2, 0), ut=(10, -6, 0), head=(-22, 6, 0), R=(0.3, 0.9, -0.3, 0.95),
                 rw=(-20, 0, 0), L=(0.75, -0.2, -0.5, 0.85), feet=stand(0.55)), ease="inout", hold=0.06,
          sfx=[SFX(KID + "stone_fall", delay=-0.2)],
          fx=[FX("darken", intensity=0.45, dur=3.0, delay=-0.2),
              FX("zone", anchor="front", dist=30, radius=20, dur=1.6, color="second", delay=-0.2),
              FX("hero", shape="meteor", species="mountain", anchor="feet", dist=30, size=22, strike=0.8, dur=3.0,
                 color="dark", color2="main")]),
        # both hands seize the shrine rope high overhead
        K(0.16, S(lt=(12, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(-0.15, 0.95, -0.25, 0.92),
                  L=(0.15, 0.95, -0.25, 0.92), feet=tiptoe(0.5)), sfx=[KID + "rope_creak"]),
        # first haul: down to the chest, leaning back in a wide stance
        K(0.18, V_HAUL, ease="in", label="gather", hold=0.08, tremble=2.2,
          fx=[FX("tether", anchor="hands", dist=30, width=1.2, dur=0.5, color="main"),
              FX("shake", intensity=0.25, dur=0.3)]),
        # hand over hand: the right hand reaches high again
        K(0.12, V_REACH, ease="inout"),
        # the last heave drops her to one knee: the stone crashes down at 1.0 s (20 studs, knockdown)
        K(0.13, V_KNEEL, ease="in", snap=0.15, hit=True, tier="Heavy", mark="Impact", label="release",
          fx=[FX("ring", anchor="front", dist=30, radius=20, width=3.0, count=2, dur=0.7, color="main"),
              FX("debris", anchor="front", dist=30, count=22, size=2.2, dur=1.4),
              FX("cracks", anchor="front", dist=30, radius=20, dur=2.0, color="second"),
              FX("burst", anchor="front", dist=30, size=5.0, count=34, dur=1.0, color="dark", motif="rock"),
              FX("zone", anchor="front", dist=30, radius=18, dur=2.4, dome=True, color="second"),
              FX("shake", intensity=0.85, dur=0.45)]),
        # still kneeling, the rope wrapped round her fists: the ready pose
        K(0.2, tweak(V_KNEEL, lt=(14, -6, 0), lt_p=(0, -1.3, 0)), ease="inout", hold=0.1, sfx=[KID + "poison_hiss"]),
        Cut("Haul the Rope", window=0.7,
            strike=strike("circle", knock="back", power=12, radius=10, centre=24),
            notes="She hauls the shrine rope once more: the stone grinds 10 studs toward her, its poison circle "
                  "with it, throwing back everyone it scrapes (tier 2, 12 studs). Leave it to keep the 20% refund "
                  "and the stone where it fell."),
        # up off the knee with the rope over her shoulder...
        K(0.14, V_HAUL, ease="out", sfx=[KID + "rope_creak"],
          fx=[FX("tether", anchor="hands", dist=26, width=1.4, dur=0.5, color="main")]),
        # ...and a great backward step: the stone grinds toward her through them
        K(0.14, S(lt=(24, 14, 0), lt_p=(0, -0.85, 0), ut=(12, 10, 0), head=(-12, -8, 0), R=(-0.7, -0.3, -0.5, 0.8),
                  L=(0.3, -0.2, -0.75, 0.75), feet=lunge("L", 1.2)), ease="in", snap=0.15, hit=True,
          tier="Medium", payoff=True,
          fx=[FX("debris", anchor="front", dist=22, count=18, size=2.0, dur=1.2),
              FX("cracks", anchor="front", dist=20, radius=12, dur=1.6, color="second"),
              FX("burst", anchor="front", dist=22, size=4.0, count=26, dur=1.0, color="main", motif="smoke"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.2, S(lt=(10, 6, 0), lt_p=(0, -0.6, 0), ut=(6, 4, 0), head=(-6, -4, 0), R=(-0.6, -0.4, -0.5, 0.8),
                 L=(0.3, -0.4, -0.6, 0.75), feet=wide(0.95)), ease="inout", hold=0.1),
        Tail("She lets the rope fall, rises and opens a fan over her smile, hip out, the poison haze curling behind."),
        K(0.35, S(lt=(-4, -16, -6), lt_p=(0, -0.3, 0), ut=(2, -10, -4), head=(-4, 14, -10),
                  R=(-0.85, 0.4, -0.35, 0.88), rw=(0, 0, 30), L=(0.25, -0.6, 0.75, 0.8), feet=stand(0.5)),
          ease="inout", hold=0.5, sfx=[KID + "fan_snap"],
          fx=[FX("burst", anchor="front", dist=26, size=5.0, count=26, dur=2.0, color="main", motif="smoke")]),
    ], notes="Points the stone out of the sky (1 s shadow), hauls its shrine rope hand over hand, the last heave "
             "lands it at 1.0 s and drops her to one knee (stage 1, 1.30 s); recast: Haul the Rope (the stone "
             "grinds 10 studs toward her); tail: a fan over her smile."),
    # the hold: the stone split as it lands, five shards flying out across 40 studs as poison vents
    release=Clip([
        K(0.12, V_REACH, ease="inout", sfx=[KID + "rope_creak"]),
        K(0.14, S(lt=(16, -4, 0), lt_p=(0, -1.0, 0), ut=(8, -4, 0), head=(-6, 0, 0), R=(0.3, -0.8, 0.45, 0.92),
                  L=(-0.3, -0.8, 0.45, 0.92), feet=squat(1.0)), ease="in", snap=0.15, hit=True, tier="Heavy",
          mark="Impact",
          fx=[FX("ring", anchor="front", dist=30, radius=20, width=3.0, count=2, dur=0.7, color="main"),
              FX("burst", anchor="front", dist=30, size=5.0, count=34, dur=1.0, color="dark", motif="rock"),
              FX("shake", intensity=0.85, dur=0.45)]),
        # a fan snapped open sideways: the stone splits and five shards fly out
        K(0.12, S(lt=(-4, -24, 0), lt_p=(0, -0.45, 0), ut=(2, -16, 0), head=(-4, 16, 0), R=(-0.9, 0.3, -0.3, 0.95),
                  rw=(0, 0, 40), L=(0.6, -0.4, 0.4, 0.8), feet=wide(0.9)), snap=0.2, hit=(0.0, 0.2), tier="Medium",
          sfx=[KID + "fan_snap"],
          fx=[FX("spikes", anchor="front", dist=30, pattern="ring", length=40, count=8, height=10, dur=1.2,
                 color="second"),
              FX("debris", anchor="front", dist=30, count=26, size=2.4, dur=1.6),
              FX("burst", anchor="front", dist=30, size=6.0, count=40, dur=1.6, color="main", motif="smoke")]),
        K(0.35, S(lt=(-4, -16, -6), lt_p=(0, -0.3, 0), ut=(2, -10, -4), head=(-4, 14, -10),
                  R=(-0.85, 0.4, -0.35, 0.88), rw=(0, 0, 30), L=(0.25, -0.6, 0.75, 0.8), feet=stand(0.5)),
          ease="inout", hold=0.6, sfx=[KID + "poison_hiss"]),
    ], notes="Hold: the last heave lands the stone and a fan snapped open sideways splits it: five shards fly out "
             "across 40 studs as poison vents."),
    strike=strike("circle", knock="down", power=12, radius=20, centre=30),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=20, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="hands", dist=20, width=0.8, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Golden Fur, White Face
F = Move(
    tap=Clip([
        # a hand drawn over her face like a white mask, the other arm stretched behind
        K(0.15, S(lt=(-10, 14, 0), lt_p=(0, -0.55, 0), ut=(-6, 10, 0), head=(-14, 0, 0), R=(-0.8, 0.45, -0.4, 0.85),
                  rw=(-20, 0, 0), L=(-0.6, -0.2, 0.75, 0.92), feet=lunge("L", 0.9)), ease="inout", hold=0.05,
          tremble=1.2, mark="SuperArmorStart@-0.15", sfx=[SFX(KID + "foxfire_spin", delay=-0.15)],
          fx=[FX("darken", intensity=0.5, dur=6.0),
              FX("charge", anchor="head", size=3.0, dur=0.5, color="second")]),
        # the foxfire spin: two turns on the toes, arms flung out low
        K(0.55, S(lt=(-6, 0, 0), lt_p=(0, -0.1, 0), ut=(-2, 0, 0), R=(0.85, -0.45, -0.2, 0.92),
                  L=(-0.85, -0.45, -0.2, 0.92), feet=tiptoe(0.45)), spin=720,
          fx=[FX("cyclone", anchor="root", radius=12, height=14, dur=0.9, color="accent", delay=-0.5),
              FX("ring", anchor="feet", radius=30, width=2.0, dur=0.8, color="accent")]),
        # up into the air at 1.0 s, arms swept back and high like fanned tails: the change
        K(0.18, S(lt=(22, 0, 0), lt_p=(0, 2.6, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.6, 0.5, 0.7, 0.92),
                  L=(-0.6, 0.5, 0.7, 0.92), feet=air(0.4, 0.6), air=True), snap=0.12, hold=0.12, tremble=1.5,
          mark=["ModelSwap", "IFrameStart"],
          fx=[FX("flash", intensity=0.75, dur=0.3, color="core"),
              FX("hero", shape="beast", species="fox", anchor="feet", dist=0, size=30, strike=0.32, dur=5.0,
                 color="main", color2="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="main", motif="ember"),
              FX("pillar", anchor="feet", radius=8, height=120, dur=0.9, color="accent")]),
        # down on all fours, nine tails sweeping a 16-stud ring of foxfire round her
        K(0.2, FOX, ease="in", hit=True, tier="Medium", mark=["Land", "IFrameEnd", "SuperArmorEnd@+0.3"],
          fx=[FX("ring", anchor="feet", radius=16, width=2.4, dur=0.6, color="accent"),
              FX("slash", anchor="root", radius=16, arc=360, tilt=0, spin=1, width=2.6, dur=0.4, color="main",
                 particles=True),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the howl: head and chest thrown back, the nine tails fanned behind like a halo
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(18, 0, 0), head=(-30, 0, 0), R=(0.3, -0.85, -0.4, 0.95),
                 L=(-0.3, -0.85, -0.4, 0.95), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=squat(0.85)), ease="inout",
          hold=0.5, tremble=1.8, sfx=[KID + "fox_howl"],
          fx=[FX("ring", anchor="head", radius=6, width=0.8, count=3, dur=1.4, air=True, color="accent"),
              FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
              FX("shake", intensity=0.35, dur=0.4)]),
        Tail("She rises tall with both arms fanned up behind her like nine tails of blue fire, then drops back to "
             "all fours, ready to bound."),
        K(0.45, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.55, 0.55, 0.6, 0.95),
                  L=(-0.55, 0.55, 0.6, 0.95), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.5)), ease="inout",
          hold=0.55, tremble=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="ember"),
              FX("ring", anchor="feet", radius=12, width=1.2, dur=1.0, color="main")]),
        K(0.35, FOX, ease="inout", hold=0.4),
    ], notes="Hand-mask, the 1 s foxfire spin, the change in the air at 1.0 s, down on all fours in a sweep of "
             "tails, a howl (2.24 s); tail: rising with the nine tails fanned like a halo, back on all fours."),
    strike=strike("circle", knock="back", power=10, radius=16),
    hold_fx=[FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: Tenko
AWAKEN = Clip([
    # curled up like a sleeping fox: low, arms round her knees, head tucked
    K(0.6, S(lt=(-34, 0, 0), lt_p=(0, -1.6, 0), ut=(-16, 0, 0), head=(-20, 0, 0), R=(-0.55, -0.6, -0.55, 0.92),
             L=(0.55, -0.6, -0.55, 0.92), feet=squat(0.6)), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.45, dur=8.0), FX("aura", anchor="root", size=1.4, dur=2.0, color="second")]),
    # three foxfires light behind her, one with each breath
    K(0.4, S(lt=(-28, 0, 0), lt_p=(0, -1.55, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.55, -0.6, -0.55, 0.92),
             L=(0.55, -0.6, -0.55, 0.92), feet=squat(0.6)), ease="inout", sfx=[KID + "tail_grow"],
      fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.0, color="second", motif="ember"),
          FX("ring", anchor="head", radius=3, width=0.5, dur=5.0, air=True, color="second")]),
    K(0.4, S(lt=(-36, 0, 0), lt_p=(0, -1.6, 0), ut=(-16, 0, 0), head=(-18, 0, 0), R=(-0.55, -0.6, -0.55, 0.92),
             L=(0.55, -0.6, -0.55, 0.92), feet=squat(0.6)), ease="inout", sfx=[KID + "tail_grow"],
      fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="second", motif="ember"),
          FX("ring", anchor="head", radius=4.5, width=0.5, dur=4.6, air=True, color="accent")]),
    K(0.4, S(lt=(-22, 0, 0), lt_p=(0, -1.5, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(-0.55, -0.6, -0.55, 0.92),
             L=(0.55, -0.6, -0.55, 0.92), feet=squat(0.6)), ease="inout", hold=0.3, tremble=0.6, sfx=[KID + "tail_grow"],
      fx=[FX("burst", anchor="root", size=2.8, count=18, dur=1.0, color="second", motif="ember"),
          FX("ring", anchor="head", radius=6, width=0.5, dur=4.2, air=True, color="main")]),
    # she unfolds upward into the air, palms opening
    K(0.9, S(lt=(6, 0, 0), lt_p=(0, 2.6, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.8, -0.2, -0.45, 0.9),
             rw=(40, 0, 0), L=(-0.8, -0.2, -0.45, 0.9), lw=(40, 0, 0), feet=air(0.2, 0.3), air=True),
      ease="inout", mark="VFX_Rise",
      fx=[FX("lift", anchor="feet", radius=28, count=30, dur=1.6, color="main"),
          FX("rays", anchor="feet", radius=24, count=8, height=150, dur=2.2, color="main")]),
    # prayer hands high above her head: the fur turns gold
    K(0.2, S(lt=(12, 0, 0), lt_p=(0, 3.0, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(-0.55, 0.82, -0.15, 0.95),
             L=(0.55, 0.82, -0.15, 0.95), feet=air(0.15, 0.4), air=True), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"], sfx=[KID + "nine_tails"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="beast", species="fox", anchor="feet", dist=-6, size=40, strike=0.1, dur=4.5,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=9, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.6, count=54, dur=1.0, color="core", motif="star"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.1, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(-0.55, 0.82, -0.15, 0.95),
             L=(0.55, 0.82, -0.15, 0.95), feet=air(0.15, 0.4), air=True), hold=0.6, tremble=1.2,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # a slow turn in the air, one arm high and one low, shedding starlight
    K(0.5, S(lt=(4, 0, 6), lt_p=(0, 2.4, 0), ut=(4, 0, 0), R=(0.35, 0.85, -0.2, 0.92), L=(-0.7, -0.55, 0.3, 0.9),
             feet=air(0.3, 0.6), air=True), spin=360,
      fx=[FX("burst", anchor="root", size=4.0, count=34, dur=1.4, color="main", motif="star", delay=-0.3)]),
    # she lands on one leg like a crane, arms spread
    K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), R=(0.9, 0.3, 0.15, 0.95), L=(-0.9, 0.3, 0.15, 0.95),
              feet=one_leg("L", 1.0)), ease="in", mark="Land", hold=0.45,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="main")]),
    # a court lady's bow, one hand across her heart
    K(0.4, S(lt=(-30, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.2, -0.45, 0.9),
             L=(-0.6, -0.6, 0.4, 0.9), feet=lunge("R", 0.6)), ease="inout", hold=0.4, sfx=[KID + "fan_snap"]),
    # and up into a fox's ready stance, paws at the chin
    K(0.35, S(lt=(-14, 18, 0), lt_p=(0, -0.65, 0), ut=(-6, 6, 0), head=(10, -10, 0), R=(-0.85, 0.18, -0.5, 0.73),
              rw=(50, 0, 0), L=(0.85, 0.18, -0.5, 0.73), lw=(50, 0, 0), feet=lunge("L", 1.0)), ease="inout",
      hold=0.4),
], notes="Curled like a sleeping fox while three foxfires light; unfolds into the air; prayer hands; the gold change.")

# =========================================================================================== v5 extras
POISE = dict(lt=(-4, 0, 4), ut=(-2, 0, 0), head=(-6, 6, 8), R=(-0.66, -0.69, -0.33, 0.93), L=(0.66, -0.69, -0.33, 0.93))

# The passive, Kitsunetsuki: her 3rd hit on one enemy in 4 s possesses them. She makes the fox-shadow sign at them
# and blows a wisp of foxfire into them off her fingertips (upper body, over anything).
POSSESS = Extra("Possess", Clip([
    K(0.14, S(lt=(-4, 16, 0), ut=(-2, 10, 0), head=(4, -10, 0), R=(-0.2, 0.25, -0.95, 0.9), rw=(-30, 0, 0),
              L=(0.25, 0.3, -0.45, 0.45), feet=stand(0.5)), ease="inout", hold=0.08, sfx=[KID + "possess"],
      fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.3, color="second")]),
    K(0.1, S(lt=(-8, 12, 0), ut=(-6, 8, 0), head=(8, -8, 0), R=(-0.1, 0.2, -1, 0.95), rw=(-50, 0, 0),
             L=(0.25, 0.3, -0.55, 0.5), feet=stand(0.5)), snap=0.15,
      fx=[FX("burst", anchor="hand_r", size=1.4, count=14, dur=0.6, color="second", motif="ember"),
          FX("trail", anchor="hand_r", dur=0.4, width=1.4, afterimages=0, color="second")]),
    K(0.12, S(lt=(-8, 12, 0), ut=(-6, 8, 0), head=(8, -8, 0), R=(-0.1, 0.2, -1, 0.95), rw=(-50, 0, 0),
              L=(0.25, 0.3, -0.55, 0.5), feet=stand(0.5)), hold=0.15),
    K(0.28, S(feet=stand(0.5), **POISE), ease="inout"),
], mask="upper", notes="Kitsunetsuki (upper body): the fox-shadow sign held out at the target, a wisp of foxfire "
                       "blown into them off her fingertips."), role="overlay")

# The signature's body tell at 9 tails (F is open): both arms swept up behind her like a fanned halo of tails, then a
# fan raised over her smile (upper body, over walking).
NINE_TAILS = Extra("NineTails", Clip([
    K(0.25, S(lt=(8, 0, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.55, 0.55, 0.6, 0.95), L=(-0.55, 0.55, 0.6, 0.95),
              rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.5)), ease="inout", hold=0.35, tremble=0.8,
      sfx=[KID + "nine_tails"],
      fx=[FX("aura", anchor="root", size=2.0, dur=1.2, color="accent"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="accent", motif="ember")]),
    K(0.25, S(lt=(-4, -16, -6), ut=(2, -10, -4), head=(-4, 14, -10), R=(-0.85, 0.4, -0.35, 0.88), rw=(0, 0, 30),
              L=(0.25, -0.6, 0.75, 0.8), feet=stand(0.5)), ease="inout", hold=0.4, sfx=[KID + "fan_snap"]),
    K(0.3, S(feet=stand(0.5), **POISE), ease="inout"),
], mask="upper", notes="Nine tails (upper body): both arms swept up behind her like a fanned halo of tails, then a "
                       "fan over her smile: the golden fox is ready."), role="overlay")

# A tier 4+ hit or any stun costs her 2 tails: thrown back a step, a sleeve over her face as two tails puff away.
TAIL_LOSS = Extra("TailLoss", Clip([
    K(0.08, S(lt=(16, -10, 8), lt_p=(0, -0.3, 0), ut=(12, -6, 6), head=(-14, 10, 0), R=(0.7, 0.3, 0.4, 0.85),
              L=(-0.7, 0.2, 0.5, 0.85), feet=lunge("L", 0.9)), ease="out", sfx=[KID + "tail_loss"],
      fx=[FX("burst", anchor="root", size=3.0, count=22, dur=0.9, color="second", motif="smoke"),
          FX("burst", anchor="root", size=2.0, count=12, dur=0.6, color="accent", motif="ember")]),
    K(0.22, S(lt=(-10, 14, 0), lt_p=(0, -0.55, 0), ut=(-8, 10, 0), head=(-8, -8, 6), R=(-0.75, 0.55, -0.45, 0.6),
              L=(0.4, -0.6, 0.5, 0.8), feet=wide(0.85)), ease="inout", hold=0.25, tremble=0.8),
    K(0.3, S(lt_p=(0, -0.3, 0), feet=stand(0.5), **POISE), ease="inout", hold=0.15),
], notes="Tails lost (outcome): knocked back a step, a sleeve over her face while two tails puff into smoke, then "
         "court poise again."), role="outcome")

# The Star Ball was struck out of the air and dropped: she darts to it and scoops it up before the 3 s run out.
PEARL_PICKUP = Extra("PearlPickup", Clip([
    K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.2, -0.7, -0.7, 0.95),
              L=(-0.6, -0.4, 0.4, 0.85), feet=lunge("R", 1.4)), ease="out", sfx=[KID + "pearl_catch"],
      fx=[FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=3, color="main"),
          FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.5, color="main", motif="star")]),
    K(0.2, S(lt=(4, -12, 6), lt_p=(0, -0.25, 0), ut=(6, -8, 4), head=(-4, 14, 10), R=(-0.6, 0.55, -0.55, 0.75),
             rw=(30, 0, 0), L=(0.2, -0.6, 0.75, 0.8), feet=stand(0.5)), ease="inout", hold=0.3,
      fx=[FX("aura", anchor="hand_r", size=1.2, dur=0.8, color="main")]),
], notes="Pearl pickup (outcome): a low darting scoop of the dropped star ball, then it held by her cheek."),
    role="outcome", key="Z")

# F form: the golden fox's own attack, a low spin on all fours sweeping 16 studs with nine burning tails.
TAIL_SWEEP = Extra("TailSweep", Clip([
    K(0, FOX),
    K(0.16, tweak(FOX, lt=(-42, -22, 0), ut=(-14, -24, 0), lt_p=(0, -1.2, 0)), ease="inout", hold=0.06),
    K(0.12, tweak(FOX, lt=(-42, 24, 0), ut=(-14, 26, 0), lt_p=(0, -1.2, 0)), snap=0.2, hit=True, tier="Medium",
      fx=[FX("slash", anchor="root", radius=16, arc=360, tilt=0, spin=1, width=3.0, dur=0.35, color="main",
             particles=True),
          FX("burst", anchor="root", size=3.0, count=24, dur=0.6, color="accent", motif="ember")]),
    K(0.22, FOX, ease="inout", hold=0.12),
], end_rest=False, notes="Golden fox M1: crouched on all fours she whips her hips round, nine tails of blue fire sweeping a full "
         "16-stud circle."),
    role="form", key="F", strike=strike("circle", knock="back", power=8, radius=16))

# F recast in the form (one tail a charge): Flight Across Nasu, a 25-stud bound into a 12-stud blast.
BOUND = Extra("Bound", Clip([
    K(0, FOX),
    K(0.12, tweak(FOX, lt=(-50, 0, 0), lt_p=(0, -1.4, 0)), ease="inout", hold=0.1, tremble=2.0, mark="VFX_Bound"),
    K(0.24, S(lt=(-38, 0, 0), lt_p=(0, 3.0, 0), ut=(-6, 0, 0), head=(26, 0, 0), R=(0.25, 0.1, -1, 0.92),
              L=(-0.25, 0.1, -1, 0.92), legs=DIVE_AIR, air=True), ease="out", sfx=[KID + "bound"],
      fx=[FX("trail", anchor="root", dur=0.4, width=4.0, afterimages=5, color="main")]),
    K(0.12, tweak(FOX, lt=(-48, 0, 0), lt_p=(0, -1.4, 0)), ease="in", hit=True, tier="Medium",
      mark=["Impact", "VFX_Blast"],
      fx=[FX("ring", anchor="feet", radius=12, width=2.6, count=2, dur=0.6, color="accent"),
          FX("burst", anchor="root", size=5.0, count=36, dur=0.8, color="main", motif="ember"),
          FX("burst", anchor="root", size=3.0, count=20, dur=0.8, color="accent", motif="star"),
          FX("shake", intensity=0.6, dur=0.35)]),
    K(0.25, FOX, ease="inout", hold=0.15),
], end_rest=False, notes="Flight Across Nasu (F recast, one tail per bound): coiled low, a 25-stud bound stretched flat in the air, "
         "landing on all fours into a 12-stud blast."),
    role="form", key="F", strike=strike("circle", knock="back", power=10, radius=12),
    motion=leap("VFX_Bound", "VFX_Blast", 25, 9))

# The 9th bound: a longer crouch (dodge it), a higher arc, and an eruption 45 studs wide (1.4 s stun).
NINTH_BOUND = Extra("NinthBound", Clip([
    K(0, FOX),
    K(0.2, tweak(FOX, lt=(-50, 0, 0), lt_p=(0, -1.4, 0), head=(34, 0, 0)), ease="inout", hold=0.3, tremble=2.6,
      mark="VFX_Bound", sfx=[KID + "foxfire_spin"],
      fx=[FX("charge", anchor="root", size=6.0, dur=0.5, color="accent"),
          FX("ring", anchor="feet", radius=45, width=1.6, dur=0.6, color="accent")]),
    K(0.3, S(lt=(-20, 0, 0), lt_p=(0, 3.8, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.55, 0.55, 0.6, 0.95),
             L=(-0.55, 0.55, 0.6, 0.95), legs=STAR_AIR, air=True), ease="out", hold=0.1, sfx=[KID + "bound"],
      fx=[FX("trail", anchor="root", dur=0.5, width=5.0, afterimages=7, color="main")]),
    K(0.14, tweak(FOX, lt=(-48, 0, 0), lt_p=(0, -1.4, 0)), ease="in", hit=True, tier="Ultimate", payoff=True,
      mark=["Impact", "VFX_Erupt"], sfx=[KID + "eruption"],
      fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
          FX("ring", anchor="feet", radius=45, width=4.0, count=3, dur=0.9, color="accent"),
          FX("pillar", anchor="feet", radius=12, height=140, dur=0.9, color="main"),
          FX("burst", anchor="root", size=8.0, count=52, dur=1.0, color="main", motif="ember"),
          FX("cracks", anchor="feet", radius=30, dur=2.0, color="accent"),
          FX("shake", intensity=1.1, dur=0.8)]),
    K(0.45, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.55, 0.55, 0.6, 0.95),
              L=(-0.55, 0.55, 0.6, 0.95), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.5)), ease="inout", hold=0.5),
], notes="The 9th bound (F recast, last tail): a long trembling crouch, a high bound with the tails flung wide, and "
         "an eruption 45 studs wide; she rises tall with the tails fanned."),
    role="form", key="F", strike=strike("circle", knock="up", power=16, radius=45),
    motion=leap("VFX_Bound", "VFX_Erupt", 25, 14))

KIT = Kit("The Kitsune", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[POSSESS, NINE_TAILS, TAIL_LOSS, PEARL_PICKUP, TAIL_SWEEP, BOUND, NINTH_BOUND],
          notes="v5: court lady and nine-tailed fox; every two hits grow a tail.")
