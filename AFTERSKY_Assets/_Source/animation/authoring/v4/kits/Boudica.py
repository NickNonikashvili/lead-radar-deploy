"""Boudica (Historical Element, the spear one-handed in the right hand, a burning torch in the left): The Rising.

A war-queen who fights wide and loud: spear and torch both working, the torch usually held high.
  M1   spear-and-torch: an underarm thrust under the raised torch, a downward stab from overhead, a flat torch arc that
       lights the grass, a reversed spear-butt shove.
  Z    The Hare from Her Cloak: opens her cloak low, flings the hare out, follows its zig-zag with the spear, war-cry.
  X    Tribe After Tribe: leaps onto the fire chariot, rides braced on the reins, stabs down from it, rears the horses.
  C    Andraste's Grove: presses the torch to the earth, raises both arms to Andraste, turns in the rite, brings it down.
  V    Londinium Burns: fire run down the spear, a javelin run-up, the hurl onto one leg, the city collapses at a fist.
  F    Win or Perish: swears on the spear held overhead, pounds out three volleys of hares, ignites, leaps and erupts.
  Awaken  Andraste Answers: kneels painting woad on her face, prays with both hands up, the sky answers in fire, she screams.
"""
from powers_v4_lib import *  # noqa: F401,F403

TORCH_HIGH = (-0.62, 0.7, 0.1, 0.95)          # the torch held high over her head

# =========================================================================================== M1: spear-and-torch string
M1 = [
    # 1. an underarm thrust off the right foot, the torch lifted high behind her
    Clip([
        K(0.13, S(lt=(2, -20, 0), lt_p=(0, -0.55, 0), ut=(2, -8, 0), R=(0.5, -0.3, 0.45, 0.62), aim=(0, 0.06, -1),
                  one_hand=True, L=(-0.5, 0.75, 0.35, 0.92), feet=lunge("R", 1.0))),
        K(0.08, S(lt=(-22, 32, 0), lt_p=(0, -0.82, 0), ut=(-6, 12, 0), R=(0.15, -0.15, -1, 1), aim=(0, 0.02, -1),
                  one_hand=True, L=(-0.55, 0.7, 0.45, 0.95), feet=lunge("R", 1.75)),
          snap=0.16, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("cone", anchor="front", length=10, angle=16, dur=0.22, color="main"),
              FX("burst", anchor="front", dist=9, size=1.1, count=12, dur=0.35, color="second", motif="ember")]),
        K(0.16, S(lt=(-14, 26, 0), lt_p=(0, -0.72, 0), ut=(-4, 8, 0), R=(0.25, -0.1, -0.8, 0.9), aim=(0, 0.05, -1),
                  one_hand=True, L=(-0.5, 0.75, 0.3, 0.92), feet=lunge("R", 1.6)), hold=0.08),
    ], notes="Underarm thrust off the right foot under the raised torch."),
    # 2. the spear raised over her head point-down, then stabbed steeply down into a wide stance
    Clip([
        K(0.14, S(lt=(10, -10, 0), lt_p=(0, -0.2, 0), ut=(10, -6, 0), R=(0.3, 0.95, -0.15, 0.95), aim=(0, -0.55, -0.85),
                  one_hand=True, L=(-0.85, 0.3, -0.25, 0.95), feet=stand(0.75))),
        K(0.09, S(lt=(-32, 4, 0), lt_p=(0, -1.0, 0), ut=(-14, 2, 0), R=(0.15, 0.15, -0.95, 1), aim=(0, -0.75, -0.65),
                  one_hand=True, L=(-0.85, 0.2, 0.2, 0.95), feet=wide(1.15)),
          ease="in", snap=0.12, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="front", dist=6, size=1.4, count=14, dur=0.4, color="main", motif="ember"),
              FX("ring", anchor="front", dist=6, radius=5, width=0.8, dur=0.35, color="second")]),
        K(0.16, S(lt=(-22, 4, 0), lt_p=(0, -0.85, 0), ut=(-8, 2, 0), R=(0.2, 0.2, -0.85, 0.95), aim=(0, -0.6, -0.8),
                  one_hand=True, L=(-0.8, 0.35, 0.1, 0.92), feet=wide(1.1)), hold=0.08),
    ], notes="Spear lifted over her head point-down, stabbed steeply down into a wide stance."),
    # 3. the torch arc: swept flat and low from behind her left across to her right, the grass catching
    Clip([
        K(0.13, S(lt=(-6, 30, 0), lt_p=(0, -0.5, 0), ut=(0, 20, 0), R=(0.6, -0.25, 0.35, 0.75), aim=(0.3, 0.4, -0.9),
                  one_hand=True, L=(-0.85, -0.1, 0.5, 0.95), feet=wide(0.95))),
        K(0.11, S(lt=(-18, -32, 0), lt_p=(0, -0.8, 0), ut=(-4, -24, 0), R=(0.65, -0.2, 0.4, 0.75), aim=(0.3, 0.5, -0.8),
                  one_hand=True, L=(0.7, -0.35, -0.6, 1), feet=lunge("L", 1.3)),
          snap=0.12, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=210, tilt=-4, spin=-1, width=1.8, dur=0.3, color="second",
                 particles=True),
              FX("burst", anchor="feet", size=2.0, count=20, dur=0.8, color="second", motif="ember")]),
        K(0.18, S(lt=(-12, -28, 0), lt_p=(0, -0.72, 0), ut=(-2, -20, 0), R=(0.6, -0.2, 0.35, 0.75), aim=(0.3, 0.45, -0.85),
                  one_hand=True, L=(0.6, -0.25, -0.65, 0.95), feet=lunge("L", 1.25)), hold=0.08),
    ], notes="The torch swept flat and low across the front, lighting the grass."),
    # 4. the spear reversed: the butt driven forward into them on a lunge (0.4 s stagger, Foretold targets Erupt)
    Clip([
        K(0.08, S(lt=(2, 15, 0), lt_p=(0, -0.35, 0), ut=(2, 6, 0), R=(0.45, -0.3, -0.2, 0.7), aim=(0.1, 1, 0.15),
                  one_hand=True, L=TORCH_HIGH, feet=stand(0.8))),
        K(0.1, S(lt=(4, 30, 0), lt_p=(0, -0.55, 0), ut=(4, 10, 0), R=(0.4, -0.25, -0.35, 0.45), aim=(0.15, 0.35, 0.95),
                 one_hand=True, L=TORCH_HIGH, feet=lunge("L", 1.0)), hold=0.04, tremble=1.0),
        K(0.08, S(lt=(-24, -26, 0), lt_p=(0, -0.85, 0), ut=(-8, -10, 0), R=(0.15, -0.05, -1, 0.95), aim=(0.1, 0.35, 0.95),
                  one_hand=True, L=(-0.65, 0.65, 0.25, 0.95), feet=lunge("L", 1.75)),
          snap=0.22, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=4, size=2.8, count=30, dur=0.6, color="second", motif="ember"),
              FX("ring", anchor="front", dist=4, radius=8, width=1.4, air=True, dur=0.45, color="main"),
              FX("shake", intensity=0.35, dur=0.22)]),
        K(0.2, S(lt=(-14, -20, 0), lt_p=(0, -0.72, 0), ut=(-4, -8, 0), R=(0.25, -0.05, -0.8, 0.88), aim=(0.1, 0.35, 0.95),
                 one_hand=True, L=TORCH_HIGH, feet=lunge("L", 1.6)), hold=0.25),
    ], notes="The spear reversed and its butt driven forward on a lunge; the torch held high."),
]

# =========================================================================================== Z: The Hare from Her Cloak
Z = Move(
    tap=Clip([
        # low on her haunches, her left arm sweeps the cloak wide open
        K(0.28, S(lt=(-14, -28, 0), lt_p=(0, -0.95, 0), ut=(-4, -10, 0), head=(-6, 0, 0), R=(0.45, -0.4, -0.3, 0.75),
                  aim=(0.05, 1, 0.1), one_hand=True, L=(-0.95, 0.0, 0.25, 1), feet=wide(1.1)),
          ease="inout", label="gather", hold=0.3, tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.4, dur=0.5, color="main")]),
        # the hare is flung out across the ground
        K(0.1, S(lt=(-26, 20, 0), lt_p=(0, -1.05, 0), ut=(-10, 10, 0), R=(0.45, -0.4, -0.2, 0.75), aim=(0.05, 1, 0.1),
                 one_hand=True, L=(-0.15, -0.5, -1, 1), feet=wide(1.15)),
          snap=0.2, hitstop=0.1, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=60, speed=90, trail=True, color="main"),
              FX("hero", shape="beast", species="fox", anchor="feet", dist=30, size=9, strike=0.6, dur=2.6,
                 color="main", color2="second"),
              FX("burst", anchor="hand_l", size=2.0, count=22, dur=0.6, color="second", motif="ember"),
              FX("shake", intensity=0.25, dur=0.2)]),
        # she follows its zig-zag with the spear point, nipping one target after another
        K(0.18, S(lt=(-20, 24, 0), lt_p=(0, -0.75, 0), ut=(-6, 10, 0), R=(-0.25, -0.15, -1, 1), aim=(-0.35, -0.1, -1),
                  one_hand=True, L=(-0.55, -0.45, -0.4, 0.8), feet=lunge("L", 1.35)), hitstop=0.06, hit=True,
          fx=[FX("burst", anchor="front", dist=20, size=1.8, count=16, dur=0.5, color="main", motif="ember")]),
        K(0.18, S(lt=(-20, -16, 0), lt_p=(0, -0.75, 0), ut=(-6, -8, 0), R=(0.45, -0.15, -0.9, 1), aim=(0.35, -0.1, -1),
                  one_hand=True, L=(-0.6, -0.4, -0.2, 0.8), feet=lunge("L", 1.35)), hitstop=0.06, hit=True,
          fx=[FX("burst", anchor="front", dist=35, size=1.8, count=16, dur=0.5, color="main", motif="ember")]),
        K(0.18, S(lt=(-22, 10, 0), lt_p=(0, -0.75, 0), ut=(-8, 4, 0), R=(0.05, -0.15, -1, 1), aim=(-0.1, -0.1, -1),
                  one_hand=True, L=(-0.6, -0.35, -0.1, 0.8), feet=lunge("L", 1.35)), hitstop=0.06, hit=True,
          fx=[FX("burst", anchor="front", dist=50, size=1.8, count=16, dur=0.5, color="main", motif="ember")]),
        # the carnyx blares: she rises with spear and torch thrust up, head back
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.4, 0), ut=(14, 0, 0), head=(16, 0, 0), R=(0.5, 0.9, 0.0, 1),
                  aim=(0.2, 1, 0.1), one_hand=True, L=(-0.5, 0.9, 0.0, 1), feet=wide(1.05)),
          ease="out", hold=0.6, tremble=1.2,
          fx=[FX("ring", anchor="feet", radius=16, width=1.6, count=2, dur=0.7, color="second"),
              FX("burst", anchor="head", size=2.4, count=26, dur=1.4, color="second", motif="ember")]),
    ], notes="Opens her cloak low, flings the hare out, follows its zig-zag with the spear point, then the war-cry."),
    strike=strike("line", knock="none", power=6, reach=60, width=10, at="Release"),
    hold_fx=[FX("charge", anchor="root", size=2.2, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.3, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Tribe After Tribe
_DRIVE = S(lt=(4, 0, 0), lt_p=(0, -0.65, 0), ut=(2, 0, 0), R=(0.5, 0.75, 0.2, 0.85), aim=(0, -0.15, -1),
           one_hand=True, L=(-0.15, -0.2, -1, 0.75), feet=wide(1.2))
X = Move(
    tap=Clip([
        # a leap up onto the chariot as it bursts into being under her
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, 1.4, 0), ut=(6, 0, 0), R=(0.5, 0.8, 0.1, 0.9), aim=(0, 0.1, -1),
                  one_hand=True, L=(-0.6, 0.5, -0.3, 0.9), feet=air(0.6, 0.9), air=True),
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=10, size=14, strike=0.4, dur=2.8,
                 color="main", color2="second"),
              FX("burst", anchor="feet", size=2.4, count=24, dur=0.5, color="main", motif="ember")]),
        # braced wide on the platform, reins in her left fist, spear cocked high
        K(0.16, _DRIVE, ease="in", mark="Land", label="gather", hold=0.2, tremble=1.4,
          fx=[FX("ring", anchor="feet", radius=10, width=1.4, dur=0.5, color="second")]),
        # the charge: the wheels jolt over everything in the way
        K(0.12, tweak(_DRIVE, lt=(-6, 0, 0), lt_p=(0, -0.45, 0)), hitstop=0.08, hit=True,
          mark="VFX_Dash", label="release",
          fx=[FX("trail", anchor="root", dur=1.2, width=4.0, afterimages=6, color="main"),
              FX("cracks", anchor="front", dist=10, radius=20, dur=2.0, color="second"),
              FX("shake", intensity=0.4, dur=0.3)]),
        K(0.14, tweak(_DRIVE, lt=(8, 0, 0), lt_p=(0, -0.75, 0)), ease="inout"),
        # a downward stab over the side of the car
        K(0.1, S(lt=(-14, -22, 8), lt_p=(0, -0.7, 0), ut=(-6, -10, 0), R=(0.75, -0.3, -0.5, 1), aim=(0.5, -0.6, -0.6),
                 one_hand=True, L=(-0.15, -0.2, -1, 0.75), feet=wide(1.2)), snap=0.15, hitstop=0.08, hit=True,
          fx=[FX("burst", anchor="tip", size=2.0, count=20, dur=0.5, color="second", motif="ember")]),
        K(0.14, tweak(_DRIVE, lt=(-4, 0, 0), lt_p=(0, -0.5, 0)), ease="inout", hitstop=0.06, hit=True,
          fx=[FX("burst", anchor="front", dist=8, size=2.0, count=20, dur=0.5, color="main", motif="spark")]),
        # she hauls the reins back and the fire horses rear: everything in front is thrown up
        K(0.14, S(lt=(22, 0, 0), lt_p=(0, -0.55, 0), ut=(14, 0, 0), head=(6, 0, 0), R=(0.4, 0.95, 0.1, 1),
                  aim=(0.1, 0.8, -0.6), one_hand=True, L=(-0.3, 0.15, -0.2, 0.5), feet=wide(1.15)),
          snap=0.15, hitstop=0.14, hit=True, mark="Impact",
          fx=[FX("burst", anchor="front", dist=8, size=3.4, count=36, dur=0.8, color="second", motif="ember"),
              FX("ring", anchor="front", dist=6, radius=10, width=2.0, air=True, dur=0.5, color="main"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # the car fades under her; she stands spear high, the reins still in her fist
        K(0.3, S(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(6, 6, 0), head=(6, 0, 0), R=(0.45, 0.85, 0.05, 0.95),
                 aim=(0.1, 1, 0.05), one_hand=True, L=(-0.4, -0.2, -0.6, 0.65), feet=wide(1.0)), ease="inout",
          hold=0.55, fx=[FX("burst", anchor="feet", size=3.0, count=24, dur=1.4, color="second", motif="ember")]),
    ], notes="Leaps onto the fire chariot, rides braced on the reins, stabs down over the side, rears the horses."),
    strike=strike("line", knock="up", power=9, reach=40, width=10),
    motion=dash("VFX_Dash", "Impact", 40),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="main"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Andraste's Grove
C = Move(
    tap=Clip([
        # down on one knee, she presses the torch to the earth: blue fire runs out to the grove's ring
        K(0.3, S(lt=(-30, 10, 0), lt_p=(0, -1.25, 0), ut=(-12, 6, 0), head=(-8, 0, 0), R=(0.45, -0.3, -0.3, 0.75),
                 aim=(0.05, 1, 0.1), one_hand=True, L=(-0.1, -0.9, -0.55, 1), feet=kneel("R")),
          ease="inout", label="gather", hold=0.4, tremble=1.2,
          fx=[FX("zone", anchor="front", dist=20, radius=26, dur=3.6, color="main"),
              FX("cracks", anchor="front", dist=10, radius=20, dur=1.6, color="second")]),
        # she rises with both arms flung up to Andraste: the trees of blue fire burst up
        K(0.22, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(14, 0, 0), head=(20, 0, 0), R=(0.55, 0.85, 0.05, 1),
                  aim=(0.25, 1, 0.1), one_hand=True, L=(-0.55, 0.85, 0.05, 1), feet=wide(0.95)),
          snap=0.15, hitstop=0.12, hit=True, label="release",
          fx=[FX("hero", shape="tree", species="oak", anchor="feet", dist=20, size=26, strike=0.2, dur=3.4,
                 color="main", color2="second"),
              FX("pillar", anchor="front", dist=20, radius=10, height=60, dur=0.8, color="main"),
              FX("shake", intensity=0.4, dur=0.3)]),
        # the rite: a slow turn with the torch and spear held wide
        K(0.6, S(lt=(4, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.95, 0.3, -0.1, 1),
                 aim=(1, 0.3, 0.0), one_hand=True, L=(-0.95, 0.3, -0.1, 1), feet=wide(1.0)), spin=360,
          ease="inout", hit=(-0.3, 0.0),
          fx=[FX("cyclone", anchor="root", radius=12, height=12, dur=0.8, color="second", delay=-0.5),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.2, color="second", motif="ember", delay=-0.3)]),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.4, 0.95, 0.2, 1),
                  aim=(0.1, 0.9, 0.4), one_hand=True, L=(-0.4, 0.95, 0.2, 1), feet=tiptoe(0.65)),
          ease="inout", hold=0.2, tremble=1.6),
        # both arms crash down: the grove collapses in a blaze
        K(0.12, S(lt=(-34, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(12, 0, 0), R=(0.4, -0.6, -0.6, 1),
                  aim=(0.1, -0.5, -0.85), one_hand=True, L=(-0.4, -0.75, -0.5, 1), feet=wide(1.15)),
          ease="in", hitstop=0.2, hit=True, mark="Impact",
          fx=[FX("ring", anchor="front", dist=20, radius=26, width=3.6, count=2, dur=0.9, color="second"),
              FX("debris", anchor="front", dist=20, count=20, size=2.0, dur=1.4),
              FX("burst", anchor="front", dist=20, size=5.0, count=44, dur=1.2, color="second", motif="ember"),
              FX("shake", intensity=0.75, dur=0.45)]),
        K(0.4, S(lt=(-6, 10, 0), lt_p=(0, -0.55, 0), ut=(0, 6, 0), R=(0.45, -0.35, -0.35, 0.8), aim=(0.05, 1, 0.1),
                 one_hand=True, L=TORCH_HIGH, feet=wide(1.0)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=26, dur=1.8, color="accent", motif="dust")]),
    ], notes="Presses the torch to the earth, raises both arms to Andraste as the grove bursts up, turns, brings it down."),
    strike=strike("circle", knock="back", power=9, radius=26, centre=20),
    hold_fx=[FX("zone", anchor="front", dist=20, radius=18, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_l", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Londinium Burns
V = Move(
    tap=Clip([
        # spear and torch crossed over her head: the fire runs down to the spearhead
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.1, 0.9, -0.3, 0.9),
                 aim=(-0.6, 0.75, -0.2), one_hand=True, L=(0.1, 0.9, -0.3, 0.9), feet=stand(0.75)),
          ease="inout", hold=0.25, tremble=1.0,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.6, color="main")]),
        # the run-up: two crossover strides, spear drawn back, torch pointing the way
        K(0.18, S(lt=(6, -40, 0), lt_p=(0, -0.4, 0), ut=(4, -14, 0), R=(0.55, 0.45, 0.75, 0.95), aim=(0, 0.35, -0.95),
                  one_hand=True, L=(-0.3, 0.35, -1, 0.95), feet={"L": (-0.55, -1.0, 0.4, -15), "R": (0.55, 0.8, 0.1, 30)}),
          ease="linear"),
        K(0.18, S(lt=(10, -48, 0), lt_p=(0, -0.5, 0), ut=(6, -16, 0), R=(0.55, 0.4, 0.8, 0.98), aim=(0, 0.4, -0.92),
                  one_hand=True, L=(-0.3, 0.4, -1, 0.95), feet=lunge("L", 1.5)),
          label="gather", hold=0.15, tremble=1.6),
        # the hurl: onto her front leg, the whole body thrown after the spear
        K(0.1, S(lt=(-32, 24, 0), lt_p=(0, -0.7, 0), ut=(-12, 12, 0), R=(0.15, 0.0, -1, 1), aim=(0, 0.05, -1),
                 one_hand=True, L=(-0.6, -0.3, 0.55, 0.85), feet=one_leg("L", 0.7)),
          snap=0.22, hitstop=0.12, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=4.0, range=50, speed=110, lob=True, trail=True, impact=True,
                 color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.2, S(lt=(-26, 20, 0), lt_p=(0, -0.6, 0), ut=(-8, 10, 0), R=(0.2, -0.1, -0.95, 1), aim=(0, -0.1, -1),
                 one_hand=True, L=(-0.6, -0.3, 0.5, 0.85), feet=lunge("L", 1.4)), ease="inout",
          fx=[FX("hero", shape="tower", species="colonnade", anchor="feet", dist=50, size=30, strike=0.4, dur=3.2,
                 color="main", color2="second"),
              FX("cracks", anchor="front", dist=50, radius=30, dur=2.6, color="main"),
              FX("pillar", anchor="front", dist=50, radius=8, height=60, dur=0.8, color="second")]),
        # she raises the torch and closes her fist: the whole block folds in on itself
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.45, -0.4, -0.3, 0.8),
                  aim=(0.05, 1, 0.1), one_hand=True, L=(-0.3, 0.9, -0.35, 1), feet=wide(1.0)),
          ease="inout", hold=0.25, tremble=1.4),
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(6, 0, 0), R=(0.45, -0.4, -0.3, 0.8),
                 aim=(0.05, 1, 0.1), one_hand=True, L=(-0.2, 0.0, -0.6, 0.55), feet=wide(1.1)),
          ease="in", hitstop=0.2, hit=True, mark="Impact",
          fx=[FX("meteor", anchor="front", dist=50, radius=30, count=12, size=4, dur=1.0, color="second"),
              FX("ring", anchor="front", dist=50, radius=30, width=4.0, count=2, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=50, size=6.0, count=46, dur=1.2, color="main", motif="ember"),
              FX("shake", intensity=0.7, dur=0.45)]),
        K(0.35, S(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(6, 6, 0), head=(4, 0, 0), R=(0.45, -0.35, -0.35, 0.8),
                  aim=(0.05, 1, 0.1), one_hand=True, L=TORCH_HIGH, feet=wide(1.0)), ease="inout", hold=0.5,
          fx=[FX("zone", anchor="front", dist=50, radius=30, dur=3.0, color="dark")]),
    ], notes="Fire run down the spear, a javelin run-up, the hurl onto one leg, the city rises and collapses at her fist."),
    strike=strike("circle", knock="up", power=10, radius=30, centre=50, at="Impact"),
    hold_fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="main"),
             FX("tether", anchor="hand_r", dist=50, width=0.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Win or Perish
def _hares(n):
    return [FX("projectile", anchor="feet", size=2.6, range=70, speed=80, trail=True, color="second",
               delay=0.07 * i) for i in range(n)] + [FX("ring", anchor="feet", radius=12, width=1.4, dur=0.5,
                                                         color="main"),
                                                      FX("shake", intensity=0.3, dur=0.2)]


_POUND_UP = S(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(6, 0, 0), R=(0.3, 0.2, -0.55, 0.65), aim=(0.05, 1, 0.1),
              one_hand=True, L=TORCH_HIGH, feet=wide(1.05))
_POUND_DN = S(lt=(-12, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), R=(0.3, -0.45, -0.55, 0.8), aim=(0.05, 1, 0.1),
              one_hand=True, L=TORCH_HIGH, feet=wide(1.15))
F = Move(
    tap=Clip([
        # the oath: the spear held up level over her head in both fists, the carnyx sounding long
        K(0.45, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.55, 0.85, -0.15, 0.95),
                  aim=(-1, 0.06, -0.05), one_hand=True, L=(-0.45, 0.9, -0.15, 0.92), feet=wide(1.0)),
          ease="inout", hold=1.1, tremble=1.0,
          fx=[FX("darken", intensity=0.5, dur=7.5),
              FX("ring", anchor="feet", radius=70, width=3.0, dur=1.2, color="main"),
              FX("field", anchor="feet", radius=70, dur=6.5, color="dark"),
              FX("charge", anchor="root", size=4.0, dur=1.2, color="second")]),
        # three poundings of the spear butt: three volleys of hares race out
        K(0.25, _POUND_UP, ease="inout"),
        K(0.1, _POUND_DN, ease="in", hitstop=0.08, hit=True, mark="Release", fx=_hares(3)),
        K(0.22, _POUND_UP, ease="inout"),
        K(0.1, _POUND_DN, ease="in", hitstop=0.08, hit=True, fx=_hares(3)),
        K(0.22, _POUND_UP, ease="inout"),
        K(0.1, _POUND_DN, ease="in", hitstop=0.1, hit=True,
          fx=_hares(3) + [FX("hero", shape="beast", species="fox", anchor="feet", dist=35, size=12, strike=0.5,
                             dur=2.6, color="second", color2="main")]),
        # she catches fire: head back, arms flung wide - the Queen in Flame
        K(0.2, S(lt=(14, 0, 0), lt_p=(0, -0.2, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.85, 0.4, -0.15, 1),
                 aim=(0.6, 0.8, 0.0), one_hand=True, L=(-0.85, 0.4, -0.15, 1), feet=tiptoe(0.65)),
          snap=0.2, hitstop=0.2, mark=["ModelSwap", "SuperArmorStart"],
          fx=[FX("hero", shape="giant", species="avatar", anchor="feet", dist=0, size=20, strike=0.3, dur=4.5,
                 color="main", color2="second"),
              FX("aura", anchor="root", size=2.6, dur=5.0, persist=True, color="main"),
              FX("pillar", anchor="feet", radius=10, height=140, dur=1.0, color="main"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("shake", intensity=0.9, dur=0.6)]),
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.9, 0.3, -0.15, 1),
                 aim=(0.6, 0.8, 0.0), one_hand=True, L=(-0.9, 0.3, -0.15, 1), feet=wide(0.9)), hold=0.5, tremble=1.8),
        # the leap: spear raised overhead...
        K(0.35, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.3, 1, 0.15, 0.95),
                  aim=(0, 0.3, -0.95), one_hand=True, L=(-0.7, 0.6, -0.2, 0.95), feet=air(0.6, 0.8), air=True),
          ease="out", mark="VFX_Leap", hold=0.12, tremble=1.0),
        # ...and driven into the ground: every Foretold enemy erupts at once
        K(0.16, S(lt=(-36, 0, 0), lt_p=(0, -1.05, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.15, -0.3, -0.95, 1),
                  aim=(0, -0.7, -0.7), one_hand=True, L=(-0.85, 0.5, 0.2, 0.95), feet=wide(1.2)),
          ease="in", hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("ring", anchor="feet", radius=70, width=6.0, count=3, dur=1.1, color="second"),
              FX("cracks", anchor="feet", radius=60, dur=2.6, color="main"),
              FX("burst", anchor="front", dist=6, size=8.0, count=54, dur=1.4, color="main", motif="ember"),
              FX("debris", anchor="front", dist=6, count=26, size=2.4, dur=1.8),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.15, -0.3, -0.95, 1),
                 aim=(0, -0.7, -0.7), one_hand=True, L=(-0.8, 0.55, 0.2, 0.95), feet=wide(1.2)), hold=0.6,
          tremble=1.2),
        # up, spear high, torch high, in the ash
        K(0.45, S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.45, 0.85, 0.0, 0.95),
                  aim=(0.1, 1, 0.05), one_hand=True, L=TORCH_HIGH, feet=wide(1.05)), ease="inout", hold=0.6,
          mark="SuperArmorEnd",
          fx=[FX("burst", anchor="root", size=4.0, count=32, dur=2.0, color="accent", motif="dust")]),
    ], notes="Swears on the spear held overhead, pounds out three volleys of hares, ignites, leaps and drives it down."),
    strike=strike("circle", knock="up", power=10, radius=70, at="VFX_Ultimate"),
    motion=leap("VFX_Leap", "VFX_Ultimate", 10, 6),
)

# =========================================================================================== Awakening: Andraste Answers
AWAKEN = Clip([
    # on one knee, spear upright beside her: two fingers draw the woad spiral on one cheek...
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.25, 0), ut=(-2, 0, 0), head=(-6, 10, 0), R=(0.35, -0.15, -0.5, 0.62),
             aim=(0.05, 1, 0.05), one_hand=True, L=(0.15, 0.9, -0.45, 0.48), feet=kneel("L")), ease="inout",
      hold=0.5,
      fx=[FX("darken", intensity=0.45, dur=8.5), FX("burst", anchor="head", size=1.4, count=12, dur=1.0,
                                                     color="second", motif="ember")]),
    # ...and across to the other
    K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -1.25, 0), ut=(-2, 0, 0), head=(-6, -10, 0), R=(0.35, -0.15, -0.5, 0.62),
             aim=(0.05, 1, 0.05), one_hand=True, L=(0.55, 0.85, -0.5, 0.55), feet=kneel("L")), ease="inout",
      hold=0.3),
    # she prays, both hands raised open to the sky: woman to woman
    K(0.6, S(lt=(8, 0, 0), lt_p=(0, -1.2, 0), ut=(14, 0, 0), head=(22, 0, 0), R=(0.45, 0.8, -0.3, 0.9),
             aim=(0.2, 1, 0.1), one_hand=True, L=(-0.45, 0.8, -0.3, 0.9), lw=(30, 0, 0), feet=kneel("L")),
      ease="inout", hold=0.9, tremble=1.0,
      fx=[FX("rays", anchor="feet", radius=24, count=8, height=150, dur=2.2, color="second"),
          FX("charge", anchor="root", size=4.0, dur=1.4, color="main")]),
    # the answer: fire crashes down out of the sky onto her and she surges up into it
    K(0.22, S(lt=(16, 0, 0), lt_p=(0, 0.4, 0), ut=(16, 0, 0), head=(18, 0, 0), R=(0.8, 0.6, -0.1, 1),
              aim=(0.5, 0.85, 0.0), one_hand=True, L=(-0.8, 0.6, -0.1, 1), feet=tiptoe(0.65)),
      snap=0.2, hitstop=0.22, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("pillar", anchor="feet", radius=10, height=160, dur=1.0, sky=True, color="main"),
          FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="beast", species="fox", anchor="feet", dist=0, size=22, strike=0.3, dur=3.8,
             color="main", color2="accent"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="main", motif="ember"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="second"),
          FX("shake", intensity=1.1, dur=0.8)]),
    K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.85, 0.55, -0.1, 1),
              aim=(0.5, 0.85, 0.0), one_hand=True, L=(-0.85, 0.55, -0.1, 1), feet=wide(0.9)),
      hold=0.7, tremble=1.6, fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
    # the war-scream: dropped low, spear and torch thrust out to either side
    K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.95, -0.1, -0.3, 1),
             aim=(0.8, 0.3, -0.5), one_hand=True, L=(-0.95, -0.1, -0.3, 1), feet=wide(1.2)),
      snap=0.15, hold=0.6, tremble=2.0,
      fx=[FX("ring", anchor="feet", radius=24, width=2.4, dur=0.8, color="second"),
          FX("burst", anchor="head", size=2.6, count=28, dur=1.2, color="accent", motif="ember"),
          FX("shake", intensity=0.5, dur=0.5)]),
    # risen: spear high, torch high
    K(0.45, S(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(8, 6, 0), head=(8, 0, 0), R=(0.45, 0.85, 0.0, 0.95),
              aim=(0.1, 1, 0.05), one_hand=True, L=TORCH_HIGH, feet=wide(1.0)), ease="inout", hold=0.7,
      fx=[FX("burst", anchor="root", size=3.0, count=26, dur=1.8, color="second", motif="ember")]),
], notes="Kneels painting woad on her face, prays with both hands up, the sky answers in fire, the war-scream, risen.")

KIT = Kit("Boudica", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="Spear in the right hand, torch in the left, both always working; the torch usually held high.")
