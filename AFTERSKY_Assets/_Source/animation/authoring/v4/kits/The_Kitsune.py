"""The Kitsune (Fable Form, bare hands with paper-fan flicks): Tamamo-no-Mae, court lady and nine-tailed fox.

Graceful, sly and light on her feet: court poise (folded hands, a fan at the lips, a bow) that drops without warning
into fox poses (on all fours, paws at the chin, a howl). Every clip is its own scene:
  M1   backhand fan flick, a rising left-hand fan cut onto the toes, a fan-dancer's turn with one arm high, and the
       tail-whip: a low cossack sweep round on one leg that pops up into a two-fan thrust of fire.
  Z    The Star Ball: she breathes on the pearl, raises it high on one leg, a spinning sidearm throw, shades her eyes
       to watch it, leaps to snatch it back overhead, and holds it by her cheek.
  X    The Lamps Go Out: a sleeve-gust turn snuffs the lights, she curls inward hugging the glow, then blazes in the
       air in a star shape, hangs there shining and floats down with her hands folded.
  C    Rain from a Clear Sky: palm up to the sun-shower, kneels to lay the lanterns, sweeps the line, walks the
       wedding procession in three stately steps flicking a lantern each, twirls as the last pops.
  V    The Killing Stone: points the stone down from the sky, grabs its shrine rope and hauls hand over hand, the last
       heave drops her to one knee as it lands, then a fan over her smile.
  F    Golden Fur, White Face: a hand-mask over her face, a 720 foxfire spin, the change in the air, down on all fours,
       a howl, a crouch and one great bound into the blast, rising with her arms fanned behind like nine tails.
  Awaken  Tenko: curled like a sleeping fox while three foxfires light, she unfolds into the air, prayer hands high
       (the gold change), a slow aerial turn, lands on one leg like a crane and bows as a court lady.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- the fox crouch: on all fours, hands planted ahead (used by the transform and its landing only) --------------
FOX = S(lt=(-42, 0, 0), lt_p=(0, -1.25, 0), ut=(-14, 0, 0), head=(26, 0, 0), R=(0.25, -0.85, -0.45, 0.95),
        L=(-0.25, -0.85, -0.45, 0.95), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=squat(0.85))

# =========================================================================================== M1: four fan swipes
M1 = [
    # 1. backhand fan flick: the right hand sweeps from the left shoulder out flat to the right
    Clip([
        K(0.13, S(lt=(-4, 28, 0), lt_p=(0, -0.35, 0), ut=(0, 16, 0), R=(-0.85, 0.3, -0.35, 0.85), rw=(0, 0, 40),
                  L=(-0.35, -0.6, 0.5, 0.8), feet=lunge("L", 0.8))),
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
                 L=(-0.3, -0.9, -0.2, 0.92), feet={"R": (1.95, -0.3, 0), "L": (-0.35, 0.2, 0)}), spin=-360,
          hit=(-0.2, 0.0),
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=0, spin=-1, width=2.0, dur=0.35, color="accent",
                 particles=True, delay=-0.28)]),
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.2, 0.0, -1, 0.95),
                 rw=(-60, 0, 0), L=(-0.2, 0.0, -1, 0.95), lw=(-60, 0, 0), feet=lunge("L", 1.5)),
          snap=0.25, hitstop=0.12, hit=True,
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
        # she cradles the pearl at her chest and breathes on it, knees together
        K(0.35, S(lt=(-10, 10, 0), lt_p=(0, -0.35, 0), ut=(-8, 6, 0), head=(-18, 0, 0), R=(-0.7, -0.3, -0.65, 0.82),
                  L=(0.7, -0.3, -0.65, 0.82), feet=stand(0.4)), ease="inout", hold=0.25,
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.6, color="main"),
              FX("burst", anchor="hands", size=1.0, count=10, dur=0.6, color="second", motif="star")]),
        # raised high in the right hand, left hand sighting the target, on one leg
        K(0.3, S(lt=(10, -14, 0), lt_p=(0, -0.15, 0), ut=(10, -10, 0), head=(-4, 10, 0), R=(0.4, 0.85, 0.25, 0.9),
                 L=(-0.3, 0.15, -1, 0.9), feet=one_leg("L", 1.0)), label="gather", hold=0.3, tremble=1.5,
          fx=[FX("charge", anchor="hand_r", size=3.0, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=8, width=0.9, dur=0.6, color="second")]),
        # the spinning sidearm throw: a full turn, the pearl let go at the end of it
        K(0.32, S(lt=(-18, 26, 0), lt_p=(0, -0.65, 0), ut=(-8, 20, 0), head=(10, -10, 0), R=(-0.55, 0.0, -0.85, 0.92),
                  rw=(-40, 0, 0), L=(-0.7, -0.2, 0.55, 0.85), feet=lunge("R", 1.5)), spin=-360,
          mark="Release", hit=(0.0, 0.25), label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.4, range=55, speed=110, trail=True, impact=True,
                 color="main", motif="star"),
              FX("slash", anchor="root", radius=10, arc=330, tilt=8, spin=-1, width=1.4, dur=0.3, color="second",
                 delay=-0.25),
              FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.5, color="second", motif="star"),
              FX("shake", intensity=0.25, dur=0.2)]),
        # she shades her eyes to watch it go, hip cocked, a hand on the hip
        K(0.25, S(lt=(2, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, -6), head=(2, 0, 8), R=(-0.76, 0.58, -0.3, 0.92),
                  L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.55)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="front", dist=55, size=3.0, count=20, dur=0.6, color="main", motif="star")]),
        # it comes back: a leap and a two-handed snatch overhead (the second hit, on the way home)
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(-0.25, 0.75, -0.6, 0.9),
                  L=(0.25, 0.75, -0.6, 0.9), feet=air(0.4, 0.7), air=True), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="hands", size=2.2, count=22, dur=0.6, color="main", motif="star"),
              FX("ring", anchor="hands", radius=6, width=0.8, dur=0.5, air=True, color="second"),
              FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=3, color="second")]),
        # down on one knee with the pearl at her hip
        K(0.2, S(lt=(-14, 14, 0), lt_p=(0, -1.3, 0), ut=(-4, 10, 0), R=(-0.3, -0.8, -0.4, 0.85),
                 L=(-0.5, -0.6, -0.5, 0.85), feet=kneel("R")), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=7, width=0.9, dur=0.45, color="second")]),
        # rising, the pearl held up by her cheek, the other hand behind her back
        K(0.35, S(lt=(4, -12, 6), lt_p=(0, -0.25, 0), ut=(6, -8, 4), head=(-4, 14, 10), R=(-0.6, 0.55, -0.55, 0.75),
                  rw=(30, 0, 0), L=(0.2, -0.6, 0.75, 0.8), feet=stand(0.5)), ease="inout", hold=0.5,
          fx=[FX("aura", anchor="hand_r", size=1.4, dur=1.4, color="main"),
              FX("burst", anchor="hand_r", size=1.2, count=10, dur=1.0, color="second", motif="star")]),
    ], notes="Breathes on the pearl, raises it on one leg, spinning throw, shades her eyes, snatches it back mid-air."),
    strike=strike("line", knock="none", power=6, at="Release", reach=55, width=6),
    hold_fx=[FX("ring", anchor="feet", radius=14, dur=0.4, width=0.9, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="second"),
             FX("trail", anchor="root", dur=0.4, width=1.6, afterimages=0, loop=True, color="main")],
)

# =========================================================================================== X: The Lamps Go Out
X = Move(
    tap=Clip([
        # the gust: a full turn with both sleeves trailing low, every light gutters out
        K(0.12, S(lt=(-8, -30, 0), lt_p=(0, -0.45, 0), ut=(-4, -20, 0), R=(0.9, -0.35, 0.2, 0.92),
                  L=(0.6, -0.5, -0.5, 0.9), feet=lunge("R", 0.9))),
        K(0.36, S(lt=(-12, 34, 0), lt_p=(0, -0.55, 0), ut=(-6, 22, 0), R=(-0.6, -0.4, -0.65, 0.9),
                  L=(-0.9, -0.3, 0.25, 0.92), feet=lunge("L", 1.0)), spin=360,
          fx=[FX("darken", intensity=0.7, dur=2.4),
              FX("cyclone", anchor="root", radius=16, height=10, dur=0.7, color="dark", delay=-0.3),
              FX("ring", anchor="feet", radius=20, width=1.6, dur=0.6, color="dark")]),
        # she curls in on herself, hugging the light, knees together, trembling
        K(0.28, S(lt=(-30, 0, 0), lt_p=(0, -1.15, 0), ut=(-16, 0, 0), head=(-12, 0, 0), R=(-0.86, -0.3, -0.4, 0.92),
                  L=(0.86, -0.3, -0.4, 0.92), feet=squat(0.55)), ease="inout", label="gather", hold=0.35,
          tremble=2.0,
          fx=[FX("charge", anchor="root", size=5.0, dur=0.8, color="second"),
              FX("aura", anchor="root", size=1.6, dur=0.8, color="second")]),
        # BLAZE: flung open in a star shape in the air
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 1.5, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.75, 0.6, -0.1, 0.95),
                  rw=(-40, 0, 0), L=(-0.75, 0.6, -0.1, 0.95), lw=(-40, 0, 0), feet=air(0.6, 0.2), legs=STAR_AIR,
                  air=True), snap=0.15, hitstop=0.16, hit=True, label="release",
          fx=[FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("ring", anchor="feet", radius=20, width=3.5, count=2, dur=0.7, color="main"),
              FX("burst", anchor="root", size=6.0, count=46, dur=0.9, color="main", motif="star"),
              FX("pillar", anchor="feet", radius=6, height=60, dur=0.7, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # she hangs there shining, arms opening level
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, 1.9, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.95, 0.1, -0.2, 0.95),
                 L=(-0.95, 0.1, -0.2, 0.95), feet=air(0.2, 0.2), air=True), ease="inout", hold=0.35, tremble=1.0,
          fx=[FX("aura", anchor="root", size=2.2, dur=1.6, color="second"),
              FX("rays", anchor="feet", radius=22, count=8, height=140, dur=1.6, color="second")]),
        # and floats down onto her toes, hands folded demurely at her waist
        K(0.4, S(lt=(-6, -8, 4), lt_p=(0, -0.3, 0), ut=(-2, -6, 0), head=(-8, 10, 10), R=(-0.66, -0.69, -0.33, 0.93),
                 L=(0.66, -0.69, -0.33, 0.93), feet=tiptoe(0.4)), ease="inout", hold=0.5, mark="Land",
          fx=[FX("burst", anchor="root", size=4.0, count=26, dur=1.6, color="main", motif="star"),
              FX("zone", anchor="feet", radius=20, dur=1.6, color="second")]),
    ], notes="A sleeve-gust turn snuffs the lights, she curls in around the glow, blazes in a star shape, floats down."),
    strike=strike("circle", knock="none", power=9, radius=20),
    hold_fx=[FX("darken", intensity=0.5, dur=0.4, loop=True),
             FX("charge", anchor="root", size=4.0, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Rain from a Clear Sky
C = Move(
    tap=Clip([
        # a palm turned up to the sun-shower, face lifted
        K(0.3, S(lt=(8, 10, 0), lt_p=(0, -0.2, 0), ut=(8, 6, 0), head=(-20, 0, 0), L=(-0.3, 0.8, -0.5, 0.85),
                 lw=(40, 0, 0), R=(-0.7, -0.4, -0.55, 0.85), feet=stand(0.5)), ease="inout", hold=0.3,
          fx=[FX("rays", anchor="feet", radius=30, count=8, height=150, dur=2.0, color="accent"),
              FX("burst", anchor="head", size=6.0, count=40, dur=1.6, color="second", motif="drop")]),
        # she kneels and lays both palms on the ground: the lantern line appears
        K(0.3, S(lt=(-34, 0, 0), lt_p=(0, -1.4, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, -0.85, -0.5, 0.95),
                 L=(-0.15, -0.85, -0.5, 0.95), feet=kneel("L")), ease="inout", label="gather", hold=0.3, tremble=1.2,
          fx=[FX("spikes", anchor="front", dist=4, pattern="line", length=60, count=8, height=8, dur=1.2,
                 color="main"),
              FX("charge", anchor="hands", size=2.2, dur=0.5, color="second")]),
        # rising, she sweeps the right arm along the path, up on one foot
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), R=(0.1, 0.2, -1, 0.95), rw=(-40, 0, 0),
                 L=(-0.8, -0.3, 0.45, 0.9), feet=one_leg("L", 0.7)), snap=0.12, label="release",
          fx=[FX("tether", anchor="front", dist=30, width=1.0, dur=0.6, color="second"),
              FX("trail", anchor="front", dist=6, dur=0.8, width=2.5, afterimages=0, color="main")]),
        # the procession: three slow bridal steps, a lantern flicked off at each one
        K(0.24, S(lt=(-4, 12, 0), lt_p=(0, -0.45, 0), ut=(0, 8, 0), head=(-4, -10, 0), R=(0.95, 0.15, -0.1, 0.92),
                  rw=(0, 0, -40), L=(0.7, -0.7, -0.3, 0.92), feet=lunge("L", 0.9)), ease="inout", hit=True,
          fx=[FX("burst", anchor="front", dist=15, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=15, radius=10, width=1.2, dur=0.5, color="second")]),
        K(0.24, S(lt=(-4, -12, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), head=(-4, 10, 0), L=(-0.95, 0.15, -0.1, 0.92),
                  lw=(0, 0, 40), R=(-0.7, -0.7, -0.3, 0.92), feet=lunge("R", 0.9)), ease="inout", hit=True,
          fx=[FX("burst", anchor="front", dist=30, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=30, radius=10, width=1.2, dur=0.5, color="second")]),
        K(0.24, S(lt=(-2, 0, 0), lt_p=(0, -0.4, 0), ut=(2, 0, 0), head=(-6, 0, 0), R=(0.8, 0.4, -0.3, 0.92),
                  L=(-0.8, 0.4, -0.3, 0.92), feet=lunge("L", 1.0)), ease="inout", hit=True,
          fx=[FX("burst", anchor="front", dist=45, size=3.2, count=22, dur=0.6, color="main", motif="drop"),
              FX("ring", anchor="front", dist=45, radius=10, width=1.2, dur=0.5, color="second")]),
        # a twirl with both arms raised as the last lanterns pop like firecrackers
        K(0.34, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(0.4, 0.85, -0.2, 0.92),
                  L=(-0.4, 0.85, -0.2, 0.92), feet=tiptoe(0.45)), spin=360, hit=(0.0, 0.15),
          fx=[FX("burst", anchor="front", dist=60, size=4.0, count=30, dur=0.8, color="accent", motif="star"),
              FX("burst", anchor="front", dist=52, size=3.0, count=20, dur=0.6, color="main", motif="drop",
                 delay=0.1),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # hands clasped at her chest, face tipped up into the rain
        K(0.3, S(lt=(4, 0, 6), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-16, 0, 12), R=(-0.86, -0.2, -0.45, 0.9),
                 L=(0.86, -0.2, -0.45, 0.9), feet=stand(0.45)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=5.0, count=30, dur=1.8, color="second", motif="drop")]),
    ], notes="Palm up to the sun-shower, kneels to lay the lanterns, walks the fox's wedding popping them, twirls."),
    strike=strike("line", knock="none", power=8, reach=60, width=10),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, loop=True, color="main"),
             FX("burst", anchor="head", size=3.0, count=10, dur=0.4, loop=True, color="second", motif="drop")],
)

# =========================================================================================== V: The Killing Stone
V = Move(
    tap=Clip([
        # she points the stone down out of the sky: its shadow spreads
        K(0.3, S(lt=(10, -10, 0), lt_p=(0, -0.2, 0), ut=(10, -6, 0), head=(-22, 6, 0), R=(0.3, 0.9, -0.3, 0.95),
                 rw=(-20, 0, 0), L=(0.75, -0.2, -0.5, 0.85), feet=stand(0.55)), ease="inout", hold=0.2,
          fx=[FX("darken", intensity=0.45, dur=3.4),
              FX("zone", anchor="front", dist=30, radius=20, dur=1.6, color="second"),
              FX("hero", shape="meteor", species="mountain", anchor="feet", dist=30, size=22, strike=1.25, dur=3.0,
                 color="dark", color2="main")]),
        # both hands seize the shrine rope high overhead
        K(0.22, S(lt=(12, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(-0.15, 0.95, -0.25, 0.92),
                  L=(0.15, 0.95, -0.25, 0.92), feet=tiptoe(0.5))),
        # first haul: down to the chest, leaning back in a wide stance
        K(0.25, S(lt=(16, 0, 0), lt_p=(0, -0.7, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.6, -0.1, -0.75, 0.75),
                  L=(0.6, -0.1, -0.75, 0.75), feet=wide(1.05)), ease="in", label="gather", hold=0.2, tremble=2.2,
          fx=[FX("tether", anchor="hands", dist=30, width=1.2, dur=0.6, color="main"),
              FX("shake", intensity=0.25, dur=0.3)]),
        # hand over hand: the right hand reaches high again
        K(0.18, S(lt=(10, 10, 0), lt_p=(0, -0.55, 0), ut=(6, 8, 0), head=(-12, 0, 0), R=(-0.1, 0.95, -0.25, 0.92),
                  L=(0.6, -0.15, -0.7, 0.8), feet=wide(1.0)), ease="inout"),
        # the last heave drops her to one knee: the stone crashes down
        K(0.13, S(lt=(20, -6, 0), lt_p=(0, -1.4, 0), ut=(10, -4, 0), head=(-6, 0, 0), R=(0.3, -0.8, 0.45, 0.92),
                  L=(-0.3, -0.8, 0.45, 0.92), feet=kneel("R")), ease="in", snap=0.15, hitstop=0.2, hit=True,
          mark="Impact", label="release",
          fx=[FX("ring", anchor="front", dist=30, radius=20, width=3.0, count=2, dur=0.7, color="main"),
              FX("debris", anchor="front", dist=30, count=22, size=2.2, dur=1.4),
              FX("cracks", anchor="front", dist=30, radius=20, dur=2.0, color="second"),
              FX("burst", anchor="front", dist=30, size=5.0, count=34, dur=1.0, color="dark", motif="rock"),
              FX("shake", intensity=0.85, dur=0.45)]),
        # she rises and opens a fan over her smile, hip out, the poison haze curling behind
        K(0.35, S(lt=(-4, -16, -6), lt_p=(0, -0.3, 0), ut=(2, -10, -4), head=(-4, 14, -10),
                  R=(-0.85, 0.4, -0.35, 0.88), rw=(0, 0, 30), L=(0.25, -0.6, 0.75, 0.8), feet=stand(0.5)),
          ease="inout", hold=0.6,
          fx=[FX("zone", anchor="front", dist=30, radius=18, dur=2.4, dome=True, color="second"),
              FX("burst", anchor="front", dist=30, size=5.0, count=26, dur=2.0, color="main", motif="smoke")]),
    ], notes="Points the stone out of the sky, hauls its shrine rope hand over hand, the last heave lands it."),
    strike=strike("circle", knock="down", power=12, radius=20, centre=30),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=20, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="hands", dist=20, width=0.8, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Golden Fur, White Face
F = Move(
    tap=Clip([
        # a hand drawn over her face like a white mask, the other arm stretched behind
        K(0.4, S(lt=(-10, 14, 0), lt_p=(0, -0.55, 0), ut=(-6, 10, 0), head=(-14, 0, 0), R=(-0.8, 0.45, -0.4, 0.85),
                 rw=(-20, 0, 0), L=(-0.6, -0.2, 0.75, 0.92), feet=lunge("L", 0.9)), ease="inout", hold=0.35,
          tremble=1.2,
          fx=[FX("darken", intensity=0.5, dur=6.5),
              FX("charge", anchor="head", size=3.0, dur=0.7, color="second")]),
        # the foxfire spin: two turns on the toes, arms flung out low
        K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -0.1, 0), ut=(-2, 0, 0), R=(0.85, -0.45, -0.2, 0.92),
                 L=(-0.85, -0.45, -0.2, 0.92), feet=tiptoe(0.45)), spin=720,
          fx=[FX("cyclone", anchor="root", radius=12, height=14, dur=1.0, color="accent"),
              FX("ring", anchor="feet", radius=30, width=2.0, dur=0.8, color="accent", delay=0.3)]),
        # up into the air, arms swept back and high like fanned tails: the change
        K(0.3, S(lt=(22, 0, 0), lt_p=(0, 2.6, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.6, 0.5, 0.7, 0.92),
                 L=(-0.6, 0.5, 0.7, 0.92), feet=air(0.4, 0.6), air=True), snap=0.12, hold=0.2, tremble=1.5,
          mark=["ModelSwap", "IFrameStart"],
          fx=[FX("flash", intensity=0.75, dur=0.3, color="core"),
              FX("hero", shape="beast", species="fox", anchor="feet", dist=0, size=30, strike=1.9, dur=5.0,
                 color="main", color2="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="main", motif="ember"),
              FX("pillar", anchor="feet", radius=8, height=120, dur=0.9, color="accent")]),
        # down on all fours
        K(0.22, FOX, ease="in", mark=["Land", "IFrameEnd"],
          fx=[FX("ring", anchor="feet", radius=16, width=2.4, dur=0.6, color="accent"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the howl: head and chest thrown back, the nine tails fanned behind like a halo
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(18, 0, 0), head=(-30, 0, 0), R=(0.3, -0.85, -0.4, 0.95),
                 L=(-0.3, -0.85, -0.4, 0.95), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=squat(0.85)), ease="inout",
          hold=0.45, tremble=1.8,
          fx=[FX("ring", anchor="head", radius=6, width=0.8, count=3, dur=1.4, air=True, color="accent"),
              FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
              FX("shake", intensity=0.35, dur=0.4)]),
        # she coils for the bound
        K(0.2, tweak(FOX, lt=(-50, 0, 0), lt_p=(0, -1.4, 0)), ease="inout", hold=0.15, tremble=2.0,
          mark="VFX_Bound"),
        # Flight Across Nasu: one great bound, stretched out flat in the air
        K(0.3, S(lt=(-38, 0, 0), lt_p=(0, 3.4, 0), ut=(-6, 0, 0), head=(26, 0, 0), R=(0.25, 0.1, -1, 0.92),
                 L=(-0.25, 0.1, -1, 0.92), legs=DIVE_AIR, air=True), ease="out",
          fx=[FX("trail", anchor="root", dur=0.5, width=4.0, afterimages=6, color="main")]),
        # landing on all fours into the blast
        K(0.16, tweak(FOX, lt=(-48, 0, 0), lt_p=(0, -1.4, 0)), ease="in", hitstop=0.32, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=24, width=4.0, count=3, dur=0.9, color="accent"),
              FX("burst", anchor="root", size=8.0, count=52, dur=1.0, color="main", motif="ember"),
              FX("burst", anchor="root", size=6.0, count=34, dur=1.2, color="accent", motif="star", delay=0.1),
              FX("cracks", anchor="feet", radius=20, dur=2.0, color="accent"),
              FX("shake", intensity=1.1, dur=0.8)]),
        # rising tall with both arms fanned up behind her: nine tails of blue fire
        K(0.45, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.55, 0.55, 0.6, 0.95),
                  L=(-0.55, 0.55, 0.6, 0.95), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.5)), ease="inout",
          hold=0.7, tremble=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="ember"),
              FX("ring", anchor="feet", radius=12, width=1.2, dur=1.0, color="main")]),
    ], notes="Hand-mask, a 720 foxfire spin, the change in the air, on all fours, a howl, one bound into the blast."),
    strike=strike("circle", knock="down", power=12, at="VFX_Ultimate", radius=24),
    motion=leap("VFX_Bound", "VFX_Ultimate", 25, 10),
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
             L=(0.55, -0.6, -0.55, 0.92), feet=squat(0.6)), ease="inout",
      fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.0, color="second", motif="ember"),
          FX("ring", anchor="head", radius=3, width=0.5, dur=5.0, air=True, color="second")]),
    K(0.4, S(lt=(-36, 0, 0), lt_p=(0, -1.6, 0), ut=(-16, 0, 0), head=(-18, 0, 0), R=(-0.55, -0.6, -0.55, 0.92),
             L=(0.55, -0.6, -0.55, 0.92), feet=squat(0.6)), ease="inout",
      fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="second", motif="ember"),
          FX("ring", anchor="head", radius=4.5, width=0.5, dur=4.6, air=True, color="accent")]),
    K(0.4, S(lt=(-22, 0, 0), lt_p=(0, -1.5, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(-0.55, -0.6, -0.55, 0.92),
             L=(0.55, -0.6, -0.55, 0.92), feet=squat(0.6)), ease="inout", hold=0.3, tremble=0.6,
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
      mark=["ModelSwap", "VFX_Awaken"],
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
             L=(-0.6, -0.6, 0.4, 0.9), feet=lunge("R", 0.6)), ease="inout", hold=0.4),
    # and up into a fox's ready stance, paws at the chin
    K(0.35, S(lt=(-14, 18, 0), lt_p=(0, -0.65, 0), ut=(-6, 6, 0), head=(10, -10, 0), R=(-0.85, 0.18, -0.5, 0.73),
              rw=(50, 0, 0), L=(0.85, 0.18, -0.5, 0.73), lw=(50, 0, 0), feet=lunge("L", 1.0)), ease="inout",
      hold=0.4),
], notes="Curled like a sleeping fox while three foxfires light; unfolds into the air; prayer hands; the gold change.")

KIT = Kit("The Kitsune", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="The Kitsune v4: court lady and nine-tailed fox.")
