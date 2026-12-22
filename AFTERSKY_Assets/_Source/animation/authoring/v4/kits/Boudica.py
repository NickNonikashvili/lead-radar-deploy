"""Boudica (Historical Element, the spear one-handed in the right hand, a burning torch in the left): The Rising.

A war-queen who fights wide and loud: spear and torch both working, the torch usually held high. v5: staged moves,
the Hare of Andraste made visible (Foretold marks, Rebellion in the torch), contact hitstop and sound cues.
  M1   spear-and-torch: an underarm thrust under the raised torch, a downward stab from overhead, a flat torch arc that
       lights the grass, a reversed spear-butt shove (Erupts on Foretold).
  Z    The Hare from Her Cloak: opens her cloak low, flings the hare out to the carnyx, tracks its zig-zag with the
       spear point (three nips) | tail: the war-cry, spear and torch thrust up.
  X    Tribe After Tribe: leaps onto the fire chariot, the trampling charge, the horses rear (launch) | recast on hit:
       Over the Rail, two spear thrusts at the launched target, the second slams them down | tail: the car fades.
  C    Andraste's Grove: torch to the earth (the ring runs out, 0.8 s), arms up as the grove bursts | recast: Bring It
       Down, the rite turn (the trees lean in) and both arms crash down: the collapse now | tail: torch high in the ash.
  V    Londinium Burns: fire down the spear, the javelin run-up, the hurl, the streets race out, torch raised; the block
       collapses 0.8 s after the streets | tail: her fist closes on it, torch high.
  F    Win or Perish: swears on the spear (1.2 s, the long carnyx), pounds out three volleys of hares, ignites into the
       Queen in Flame (super armour throughout) | tail: she rises in the fire.
  Awaken  Andraste Answers: woad on her face, prays with both hands up, the sky answers in fire, the war-horn stance.
  Extras  Finale (the Queen in Flame's ending: leap, spear driven down, every Foretold enemy Erupts); EmberPass (passive:
          an M1 passes through her as embers); RebellionHigh (upper-body loop: torch held aloft at full Rebellion).
"""
from powers_v4_lib import *  # noqa: F401,F403

TORCH_HIGH = (-0.62, 0.7, 0.1, 0.95)          # the torch held high over her head

# =========================================================================================== M1: spear-and-torch string
M1 = [
    # 1. an underarm thrust off the right foot, the torch lifted high behind her
    Clip([
        K(0.15, S(lt=(2, -20, 0), lt_p=(0, -0.45, 0), ut=(2, -8, 0), R=(0.5, -0.3, 0.45, 0.62), aim=(0, 0.06, -1),
                  one_hand=True, L=(-0.5, 0.75, 0.35, 0.92), feet=lunge("R", 0.9)), ease="inout"),
        K(0.08, S(lt=(-22, 32, 0), lt_p=(0, -0.82, 0), ut=(-6, 12, 0), R=(0.15, -0.15, -1, 0.95), aim=(0, 0.02, -1),
                  one_hand=True, L=(-0.55, 0.7, 0.45, 0.95), feet=lunge("R", 1.75)),
          snap=0.16, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("cone", anchor="front", length=10, angle=16, dur=0.22, color="main"),
              FX("burst", anchor="front", dist=9, size=1.1, count=12, dur=0.35, color="second", motif="ember")]),
        K(0.16, S(lt=(-14, 26, 0), lt_p=(0, -0.72, 0), ut=(-4, 8, 0), R=(0.25, -0.1, -0.8, 0.9), aim=(0, 0.05, -1),
                  one_hand=True, L=(-0.5, 0.75, 0.3, 0.92), feet=lunge("R", 1.6)), hold=0.1),
    ], notes="Underarm thrust off the right foot under the raised torch."),
    # 2. the spear raised over her head point-down, then stabbed steeply down into a wide stance
    Clip([
        K(0.14, S(lt=(10, -10, 0), lt_p=(0, -0.2, 0), ut=(10, -6, 0), R=(0.3, 0.95, -0.15, 0.95), aim=(0, -0.55, -0.85),
                  one_hand=True, L=(-0.85, 0.3, -0.25, 0.95), feet=stand(0.75))),
        K(0.09, S(lt=(-32, 4, 0), lt_p=(0, -1.0, 0), ut=(-14, 2, 0), R=(0.15, 0.15, -0.95, 0.95), aim=(0, -0.75, -0.65),
                  one_hand=True, L=(-0.85, 0.2, 0.2, 0.95), feet=wide(1.15)),
          ease="in", snap=0.12, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="front", dist=6, size=1.4, count=14, dur=0.4, color="main", motif="ember"),
              FX("ring", anchor="front", dist=6, radius=5, width=0.8, dur=0.35, color="second")]),
        K(0.16, S(lt=(-22, 4, 0), lt_p=(0, -0.85, 0), ut=(-8, 2, 0), R=(0.2, 0.2, -0.85, 0.95), aim=(0, -0.6, -0.8),
                  one_hand=True, L=(-0.8, 0.35, 0.1, 0.92), feet=wide(1.1)), hold=0.1),
    ], notes="Spear lifted over her head point-down, stabbed steeply down into a wide stance."),
    # 3. the torch arc: swept flat and low from behind her left across to her right, the grass catching
    Clip([
        K(0.13, S(lt=(-6, 30, 0), lt_p=(0, -0.5, 0), ut=(0, 20, 0), R=(0.6, -0.25, 0.35, 0.75), aim=(0.3, 0.4, -0.9),
                  one_hand=True, L=(-0.85, -0.1, 0.5, 0.95), feet=wide(0.95))),
        K(0.11, S(lt=(-18, -32, 0), lt_p=(0, -0.8, 0), ut=(-4, -24, 0), R=(0.65, -0.2, 0.4, 0.75), aim=(0.3, 0.5, -0.8),
                  one_hand=True, L=(0.7, -0.35, -0.6, 0.95), feet=lunge("L", 1.3)),
          snap=0.12, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=210, tilt=-4, spin=-1, width=1.8, dur=0.3, color="second",
                 particles=True),
              FX("burst", anchor="feet", size=2.0, count=20, dur=0.8, color="second", motif="ember")]),
        K(0.18, S(lt=(-12, -28, 0), lt_p=(0, -0.72, 0), ut=(-2, -20, 0), R=(0.6, -0.2, 0.35, 0.75), aim=(0.3, 0.45, -0.85),
                  one_hand=True, L=(0.6, -0.25, -0.65, 0.95), feet=lunge("L", 1.25)), hold=0.1),
    ], notes="The torch swept flat and low across the front, lighting the grass (Red Layer ground)."),
    # 4. the spear reversed: the butt driven forward into them on a lunge (0.4 s stagger, Foretold targets Erupt)
    Clip([
        K(0.08, S(lt=(2, 15, 0), lt_p=(0, -0.35, 0), ut=(2, 6, 0), R=(0.45, -0.3, -0.2, 0.7), aim=(0.1, 1, 0.15),
                  one_hand=True, L=TORCH_HIGH, feet=stand(0.8))),
        K(0.1, S(lt=(4, 30, 0), lt_p=(0, -0.55, 0), ut=(4, 10, 0), R=(0.4, -0.25, -0.35, 0.45), aim=(0.15, 0.35, 0.95),
                 one_hand=True, L=TORCH_HIGH, feet=lunge("L", 1.0)), hold=0.06, tremble=1.0),
        K(0.08, S(lt=(-24, -26, 0), lt_p=(0, -0.85, 0), ut=(-8, -10, 0), R=(0.15, -0.05, -1, 0.95), aim=(0.1, 0.35, 0.95),
                  one_hand=True, L=(-0.65, 0.65, 0.25, 0.95), feet=lunge("L", 1.75)),
          snap=0.22, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=4, size=2.8, count=30, dur=0.6, color="second", motif="ember"),
              FX("ring", anchor="front", dist=4, radius=8, width=1.4, air=True, dur=0.45, color="main"),
              FX("shake", intensity=0.35, dur=0.22)]),
        K(0.2, S(lt=(-14, -20, 0), lt_p=(0, -0.72, 0), ut=(-4, -8, 0), R=(0.25, -0.05, -0.8, 0.88), aim=(0.1, 0.35, 0.95),
                 one_hand=True, L=TORCH_HIGH, feet=lunge("L", 1.6)), hold=0.3),
    ], notes="The spear reversed and its butt driven forward on a lunge; the torch held high."),
]

# =========================================================================================== Z: The Hare from Her Cloak
# Stage 1 (ends 1.15 s): cloak open low, the hare flung out to a carnyx blare, the spear point tracking its zig-zag as
# it nips (and Foretells) up to three enemies. Tail: the war-cry. The hold steers the hare from the gather.
_CLOAK = S(lt=(-14, -28, 0), lt_p=(0, -0.95, 0), ut=(-4, -10, 0), head=(-6, 0, 0), R=(0.45, -0.4, -0.3, 0.75),
           aim=(0.05, 1, 0.1), one_hand=True, L=(-0.95, 0.0, 0.25, 0.95), feet=wide(1.1))
Z = Move(
    tap=Clip([
        # low on her haunches, her left arm sweeps the cloak wide open
        K(0.22, _CLOAK, ease="inout", label="gather", hold=0.12, tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.4, dur=0.4, color="main")]),
        # the hare is flung out across the ground to the carnyx's blare
        K(0.1, S(lt=(-24, 20, 0), lt_p=(0, -0.9, 0), ut=(-10, 10, 0), R=(0.45, -0.4, -0.2, 0.75), aim=(0.05, 1, 0.1),
                 one_hand=True, L=(-0.15, -0.5, -1, 0.95), feet=wide(1.15)),
          ease="inout", snap=0.12, mark="Release", label="release", sfx=["boudica/carnyx", SFX("boudica/hare_patter", delay=0.05)],
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=60, speed=90, trail=True, color="main"),
              FX("hero", shape="beast", species="fox", anchor="feet", dist=30, size=9, strike=0.6, dur=2.6,
                 color="main", color2="second"),
              FX("burst", anchor="hand_l", size=2.0, count=22, dur=0.6, color="second", motif="ember"),
              FX("shake", intensity=0.25, dur=0.2)]),
        # she follows its zig-zag with the spear point: each enemy it passes is nipped and Foretold
        K(0.22, S(lt=(-20, 24, 0), lt_p=(0, -0.8, 0), ut=(-6, 10, 0), R=(-0.25, -0.15, -1, 0.95), aim=(-0.35, -0.1, -1),
                  one_hand=True, L=(-0.55, -0.45, -0.4, 0.8), feet=wide(1.1)), ease="inout", hitstop=0.05,
          hit=True, sfx=["boudica/foretold"],
          fx=[FX("burst", anchor="front", dist=20, size=1.8, count=16, dur=0.5, color="main", motif="ember")]),
        K(0.17, S(lt=(-20, -16, 0), lt_p=(0, -0.8, 0), ut=(-6, -8, 0), R=(0.45, -0.15, -0.9, 0.95), aim=(0.35, -0.1, -1),
                  one_hand=True, L=(-0.6, -0.4, -0.2, 0.8), feet=wide(1.1)), ease="inout", hitstop=0.05, hit=True,
          sfx=["boudica/foretold"],
          fx=[FX("burst", anchor="front", dist=35, size=1.8, count=16, dur=0.5, color="main", motif="ember")]),
        K(0.17, S(lt=(-22, 10, 0), lt_p=(0, -0.8, 0), ut=(-8, 4, 0), R=(0.05, -0.15, -1, 0.95), aim=(-0.1, -0.1, -1),
                  one_hand=True, L=(-0.6, -0.35, -0.1, 0.8), feet=wide(1.1)), ease="inout", hitstop=0.05, hit=True,
          hold=0.08, sfx=["boudica/foretold"],
          fx=[FX("burst", anchor="front", dist=50, size=1.8, count=16, dur=0.5, color="main", motif="ember"),
              FX("trail", anchor="front", dist=30, dur=1.0, width=2.0, afterimages=0, color="main")]),
        Tail("The carnyx war-cry: she rises with spear and torch thrust up, head back, while the hare runs on."),
        K(0.28, S(lt=(10, 0, 0), lt_p=(0, -0.4, 0), ut=(14, 0, 0), head=(16, 0, 0), R=(0.5, 0.9, 0.0, 0.95),
                  aim=(0.2, 1, 0.1), one_hand=True, L=(-0.5, 0.9, 0.0, 0.95), feet=wide(1.05)),
          ease="inout", hold=0.5, tremble=1.2,
          fx=[FX("ring", anchor="feet", radius=16, width=1.6, count=2, dur=0.7, color="second"),
              FX("burst", anchor="head", size=2.4, count=26, dur=1.4, color="second", motif="ember")]),
    ], notes="Opens her cloak low, flings the hare out to the carnyx, tracks its zig-zag with the spear point (stage 1, "
             "1.1 s); tail: the war-cry."),
    strike=strike("line", knock="none", power=6, reach=60, width=10, at="Release"),
    release_strike=strike("circle", knock="none", power=0, at="Release", times=[0.0], radius=12, at_hare=True,
                          steer=2.5, burst_on_release=True, foretell=8.0),
    hold_fx=[FX("charge", anchor="root", size=2.2, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.3, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Tribe After Tribe
# Stage 1 (ends 1.15 s): the chariot bursts into being under her (hooves: the warning), the 40-stud trampling charge,
# the horses rear at its end and launch everything in front 8 studs. Recast on hit (0.6 s): Over the Rail.
_DRIVE = S(lt=(4, 0, 0), lt_p=(0, -0.65, 0), ut=(2, 0, 0), R=(0.5, 0.75, 0.2, 0.85), aim=(0, -0.15, -1),
           one_hand=True, L=(-0.15, -0.2, -1, 0.75), feet=wide(1.2))
X = Move(
    tap=Clip([
        # a leap up onto the chariot as it bursts into being under her
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, 1.4, 0), ut=(6, 0, 0), R=(0.5, 0.8, 0.1, 0.9), aim=(0, 0.1, -1),
                 one_hand=True, L=(-0.6, 0.5, -0.3, 0.9), feet=air(0.6, 0.9), air=True), ease="inout",
          sfx=["boudica/hooves"],
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=10, size=14, strike=0.3, dur=2.4,
                 color="main", color2="second"),
              FX("burst", anchor="feet", size=2.4, count=24, dur=0.5, color="main", motif="ember")]),
        # braced wide on the platform, reins in her left fist, spear cocked high
        K(0.14, _DRIVE, ease="in", mark="Land", label="gather", hold=0.08, tremble=1.4,
          fx=[FX("ring", anchor="feet", radius=10, width=1.4, dur=0.5, color="second")]),
        # the charge: the wheels jolt over everything in the way (the trample runs the whole 40 studs)
        K(0.1, tweak(_DRIVE, lt=(-6, 0, 0), lt_p=(0, -0.45, 0)), hitstop=0.1, hit=(0.0, 0.42),
          mark="VFX_Dash", label="release", sfx=["boudica/wheels"],
          fx=[FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=6, color="main"),
              FX("cracks", anchor="front", dist=10, radius=20, dur=2.0, color="second"),
              FX("shake", intensity=0.4, dur=0.3)]),
        K(0.26, tweak(_DRIVE, lt=(8, 0, 0), lt_p=(0, -0.75, 0)), ease="inout"),
        # she hauls the reins back and the fire horses rear: everything in front is thrown up 8 studs
        K(0.14, S(lt=(22, 0, 0), lt_p=(0, -0.55, 0), ut=(14, 0, 0), head=(6, 0, 0), R=(0.4, 0.95, 0.1, 0.95),
                  aim=(0.1, 0.8, -0.6), one_hand=True, L=(-0.3, 0.15, -0.2, 0.5), feet=wide(1.15)),
          snap=0.15, tier="Heavy", hit=True, mark="Impact", sfx=["boudica/whinny"],
          fx=[FX("burst", anchor="front", dist=8, size=3.4, count=36, dur=0.8, color="second", motif="ember"),
              FX("ring", anchor="front", dist=6, radius=10, width=2.0, air=True, dur=0.5, color="main"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), head=(-8, 0, 0), R=(0.5, 0.7, 0.15, 0.85),
                  aim=(0.05, 0.3, -0.95), one_hand=True, L=(-0.2, -0.15, -0.8, 0.7), feet=wide(1.2)), ease="inout"),
        Cut("Over the Rail", window=0.6, on_hit=True,
            strike=strike("cone", knock="down", power=7, reach=12, angle=50),
            notes="Hit-confirm (0.6 s): she leans over the rail and spears the launched target twice as it drops, "
                  "the second thrust slamming it down (Erupts if Foretold). Costs the refund and her ground."),
        # over the side: a rising thrust into the launched target...
        K(0.1, S(lt=(-8, -20, 6), lt_p=(0, -0.6, 0), ut=(2, -12, 0), R=(0.55, 0.4, -0.7, 0.95), aim=(0.25, 0.5, -0.85),
                 one_hand=True, L=(-0.15, -0.2, -1, 0.75), feet=wide(1.2)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="tip", size=1.8, count=18, dur=0.45, color="second", motif="ember")]),
        # ...and down over the rail as it falls: slammed into the ground
        K(0.12, S(lt=(-14, -22, 8), lt_p=(0, -0.75, 0), ut=(-6, -10, 0), R=(0.75, -0.3, -0.5, 0.95),
                  aim=(0.5, -0.6, -0.6), one_hand=True, L=(-0.15, -0.2, -1, 0.75), feet=wide(1.2)),
          ease="in", snap=0.12, tier="Heavy", hit=True, payoff=True, mark="VFX_Slam",
          fx=[FX("burst", anchor="front", dist=6, size=2.8, count=30, dur=0.6, color="main", motif="ember"),
              FX("ring", anchor="front", dist=6, radius=8, width=1.6, dur=0.5, color="second")]),
        K(0.16, tweak(_DRIVE, lt=(2, 0, 0), lt_p=(0, -0.7, 0)), ease="inout"),
        Tail("The car fades under her; she stands with the spear high, the reins still in her fist."),
        K(0.3, S(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(6, 6, 0), head=(6, 0, 0), R=(0.45, 0.85, 0.05, 0.95),
                 aim=(0.1, 1, 0.05), one_hand=True, L=(-0.4, -0.2, -0.6, 0.65), feet=wide(1.0)), ease="inout",
          hold=0.45, fx=[FX("burst", anchor="feet", size=3.0, count=24, dur=1.4, color="second", motif="ember")]),
    ], notes="Leaps onto the fire chariot, the trampling charge, the horses rear (stage 1, 1.15 s); recast on hit: "
             "Over the Rail, two thrusts at the launched target; tail: the car fades."),
    strike=strike("line", knock="up", power=9, reach=40, width=10),
    motion=dash("VFX_Dash", "Impact", 40),
    release_strike=strike("circle", knock="back", power=14, at="Impact", times=[0.0], radius=16, centre=40,
                          driverless=True),
    release_motion=dict(leap("VFX_Dash", "Impact", 12, 4), dir="side"),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="main"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Andraste's Grove
# Stage 1 (ends 1.3 s): torch to the earth, the fire ring runs out (0.8 s: the warning), arms up as the grove bursts
# (everyone inside is Foretold). Recast (1.0 s): Bring It Down - the rite turn, the trees lean in, the collapse now.
# Without the recast the grove burns its full 5 s and collapses by itself.
_ARMS_UP = S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(14, 0, 0), head=(20, 0, 0), R=(0.55, 0.85, 0.05, 0.95),
             aim=(0.25, 1, 0.1), one_hand=True, L=(-0.55, 0.85, 0.05, 0.95), feet=wide(0.95))
C = Move(
    tap=Clip([
        # down on one knee, she presses the torch to the earth: blue fire runs out to the grove's ring
        K(0.28, S(lt=(-30, 10, 0), lt_p=(0, -1.25, 0), ut=(-12, 6, 0), head=(-8, 0, 0), R=(0.45, -0.3, -0.3, 0.75),
                  aim=(0.05, 1, 0.1), one_hand=True, L=(-0.1, -0.9, -0.55, 0.95), feet=kneel("R")),
          ease="inout", label="gather", hold=0.5, tremble=1.2, sfx=["boudica/grove_rise"],
          fx=[FX("zone", anchor="front", dist=20, radius=26, dur=5.8, color="main"),
              FX("cracks", anchor="front", dist=10, radius=20, dur=1.6, color="second")]),
        # she rises with both arms flung up to Andraste: the trees of blue fire burst up (0.8 s after the ring)
        K(0.22, _ARMS_UP, snap=0.15, hitstop=0.12, hit=True, label="release", sfx=["boudica/foretold"],
          fx=[FX("hero", shape="tree", species="oak", anchor="feet", dist=20, size=26, strike=0.0, dur=5.0,
                 color="main", color2="second"),
              FX("pillar", anchor="front", dist=20, radius=10, height=60, dur=0.8, color="main"),
              FX("shake", intensity=0.4, dur=0.3)]),
        K(0.14, tweak(_ARMS_UP, lt=(6, 0, 0), ut=(10, 0, 0), lt_p=(0, -0.38, 0)), ease="inout", hold=0.1),
        Cut("Bring It Down", window=1.0,
            strike=strike("circle", knock="back", power=9, radius=26, centre=20),
            notes="1.0 s: the rite turn - the trees lean inward - and both arms crash down: the grove collapses now on "
                  "everyone inside (Foretold: Erupt). Without it the grove burns 5 s and collapses by itself."),
        # the rite: a turn with the torch and spear held wide; the burning trees lean inward
        K(0.42, S(lt=(4, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.95, 0.3, -0.1, 0.95),
                  aim=(1, 0.3, 0.0), one_hand=True, L=(-0.95, 0.3, -0.1, 0.95), feet=wide(1.0)), spin=360,
          ease="inout", sfx=["boudica/grove_lean"],
          fx=[FX("cyclone", anchor="root", radius=12, height=12, dur=0.7, color="second", delay=-0.35)]),
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.4, 0.95, 0.2, 0.95),
                  aim=(0.1, 0.9, 0.4), one_hand=True, L=(-0.4, 0.95, 0.2, 0.95), feet=wide(0.9)),
          ease="inout", hold=0.08, tremble=1.6),
        # both arms crash down: the grove collapses in a blaze
        K(0.12, S(lt=(-34, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(12, 0, 0), R=(0.4, -0.6, -0.6, 0.95),
                  aim=(0.1, -0.5, -0.85), one_hand=True, L=(-0.4, -0.75, -0.5, 0.95), feet=wide(1.15)),
          ease="in", tier="Heavy", hit=True, payoff=True, mark="Impact",
          fx=[FX("ring", anchor="front", dist=20, radius=26, width=3.6, count=2, dur=0.9, color="second"),
              FX("debris", anchor="front", dist=20, count=20, size=2.0, dur=1.4),
              FX("burst", anchor="front", dist=20, size=5.0, count=44, dur=1.2, color="second", motif="ember"),
              FX("shake", intensity=0.75, dur=0.45)]),
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.4, -0.55, -0.6, 0.95),
                  aim=(0.1, -0.5, -0.85), one_hand=True, L=(-0.4, -0.7, -0.5, 0.95), feet=wide(1.15)), hold=0.08),
        Tail("She rises with the torch high while the ash of the grove drifts down."),
        K(0.4, S(lt=(-6, 10, 0), lt_p=(0, -0.55, 0), ut=(0, 6, 0), R=(0.45, -0.35, -0.35, 0.8), aim=(0.05, 1, 0.1),
                 one_hand=True, L=TORCH_HIGH, feet=wide(1.0)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=26, dur=1.8, color="accent", motif="dust")]),
    ], notes="Torch to the earth, arms up as the grove bursts (stage 1, 1.3 s); recast: Bring It Down, the rite turn "
             "and the collapse now; tail: torch high in the ash."),
    strike=strike("circle", knock="none", power=0, radius=26, centre=20, damage=False, foretell=5.0),
    release_strike=strike("circle", knock="back", power=10, at="Impact", radius=26, centre=20, spend_rebellion=True),
    hold_fx=[FX("zone", anchor="front", dist=20, radius=18, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_l", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Londinium Burns
# Stage 1 (ends 1.4 s): fire runs down the spear (the warning), the run-up, the hurl, the spear lands 50 studs out and
# the four streets race out, her torch raised. The block collapses 0.8 s after the streets (game code times it from
# VFX_Streets); in the tail her fist closes on it.
_RAISED = S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.45, -0.4, -0.3, 0.8),
            aim=(0.05, 1, 0.1), one_hand=True, L=(-0.3, 0.9, -0.35, 0.95), feet=wide(1.0))
V = Move(
    tap=Clip([
        # spear and torch crossed over her head: the fire runs down to the spearhead
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.1, 0.9, -0.3, 0.9),
                  aim=(-0.6, 0.75, -0.2), one_hand=True, L=(0.1, 0.9, -0.3, 0.9), feet=stand(0.75)),
          ease="inout", hold=0.1, tremble=1.0, sfx=["boudica/spear_hiss"],
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.5, color="main")]),
        # the run-up: two crossover strides, spear drawn back, torch pointing the way
        K(0.15, S(lt=(6, -40, 0), lt_p=(0, -0.4, 0), ut=(4, -14, 0), R=(0.55, 0.45, 0.75, 0.95), aim=(0, 0.35, -0.95),
                  one_hand=True, L=(-0.3, 0.35, -1, 0.95), feet={"L": (-0.55, -1.0, 0.4, -15), "R": (0.55, 0.8, 0.1, 30)}),
          ease="linear"),
        K(0.15, S(lt=(10, -48, 0), lt_p=(0, -0.5, 0), ut=(6, -16, 0), R=(0.55, 0.4, 0.8, 0.95), aim=(0, 0.4, -0.92),
                  one_hand=True, L=(-0.3, 0.4, -1, 0.95), feet=lunge("L", 1.5)),
          label="gather", hold=0.08, tremble=1.6),
        # the hurl: onto her front leg, the whole body thrown after the spear
        K(0.1, S(lt=(-32, 24, 0), lt_p=(0, -0.7, 0), ut=(-12, 12, 0), R=(0.15, 0.0, -1, 0.95), aim=(0, 0.05, -1),
                 one_hand=True, L=(-0.6, -0.3, 0.55, 0.85), feet=one_leg("L", 0.7)),
          snap=0.22, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=4.0, range=50, speed=110, lob=True, trail=True, impact=True,
                 color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # the spear lands 0.25 s later: the city flashes up and four streets race out; 0.8 s later the block falls
        K(0.2, S(lt=(-26, 20, 0), lt_p=(0, -0.6, 0), ut=(-8, 10, 0), R=(0.2, -0.1, -0.95, 0.95), aim=(0, -0.1, -1),
                 one_hand=True, L=(-0.6, -0.3, 0.5, 0.85), feet=lunge("L", 1.4)), ease="inout",
          hit=(1.05, 1.2), tier="Heavy",
          sfx=[SFX("boudica/streets", delay=0.25), SFX("boudica/collapse", delay=1.05)],
          fx=[FX("hero", shape="tower", species="colonnade", anchor="feet", dist=50, size=30, strike=0.8, dur=3.2,
                 color="main", color2="second", delay=0.25, at="VFX_Streets"),
              FX("cracks", anchor="front", dist=50, radius=30, dur=2.6, color="main", delay=0.25, at="VFX_Streets"),
              FX("spikes", anchor="front", dist=50, pattern="ring", length=30, count=4, height=10, dur=1.0,
                 color="second", delay=0.25, at="VFX_Streets"),
              FX("meteor", anchor="front", dist=50, radius=30, count=12, size=4, dur=1.0, color="second",
                 delay=1.05, at="VFX_Collapse"),
              FX("ring", anchor="front", dist=50, radius=30, width=4.0, count=2, dur=1.0, color="main", delay=1.05,
                 at="VFX_Collapse"),
              FX("burst", anchor="front", dist=50, size=6.0, count=46, dur=1.2, color="main", motif="ember",
                 delay=1.05, at="VFX_Collapse"),
              FX("zone", anchor="front", dist=50, radius=30, dur=3.0, color="dark", delay=1.05, at="VFX_Collapse"),
              FX("shake", intensity=0.7, dur=0.45, delay=1.05, at="VFX_Collapse")]),
        # she raises the torch, fist open above the burning block
        K(0.2, _RAISED, ease="inout", hold=0.15, tremble=1.4),
        Tail("Her raised fist closes as the block folds in on itself (the collapse lands by itself), then torch high."),
        K(0.5, tweak(_RAISED, ut=(10, 0, 0), head=(10, 0, 0)), ease="linear", tremble=1.4),
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(6, 0, 0), R=(0.45, -0.4, -0.3, 0.8),
                 aim=(0.05, 1, 0.1), one_hand=True, L=(-0.2, 0.0, -0.6, 0.55), feet=wide(1.1)), ease="in", hold=0.15),
        K(0.35, S(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(6, 6, 0), head=(4, 0, 0), R=(0.45, -0.35, -0.35, 0.8),
                  aim=(0.05, 1, 0.1), one_hand=True, L=TORCH_HIGH, feet=wide(1.0)), ease="inout", hold=0.4),
    ], notes="Fire run down the spear, a javelin run-up, the hurl, the streets race out under her raised torch (stage "
             "1, 1.4 s); the block collapses 0.8 s after the streets; tail: her fist closes, torch high."),
    strike=strike("circle", knock="up", power=10, radius=30, centre=50, at="VFX_Collapse"),
    release_strike=strike("line", knock="up", power=10, reach=60, width=10, along="hare_trail"),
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
_FLAME = S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.9, 0.3, -0.15, 0.95),
           aim=(0.6, 0.8, 0.0), one_hand=True, L=(-0.9, 0.3, -0.15, 0.95), feet=wide(0.9))
# Committed under super armour: the oath (1.2 s, the 70-stud ring and the long carnyx), three volleys of hares (nine),
# the ignition into the Queen in Flame. Her 10 s ending is the Finale extra (or recast F to call it early).
F = Move(
    tap=Clip([
        # the oath: the spear held up level over her head, the carnyx sounding long while the ring draws itself
        K(0.4, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.55, 0.85, -0.15, 0.95),
                 aim=(-1, 0.06, -0.05), one_hand=True, L=(-0.45, 0.9, -0.15, 0.92), feet=wide(1.0)),
          ease="inout", hold=0.8, tremble=1.0, mark=["SuperArmorStart@-0.4"], sfx=[SFX("boudica/carnyx", delay=-0.4)],
          fx=[FX("darken", intensity=0.5, dur=6.0, delay=-0.4),
              FX("ring", anchor="feet", radius=70, width=3.0, dur=1.2, color="main", delay=-0.4),
              FX("field", anchor="feet", radius=70, dur=5.0, color="dark", delay=-0.4),
              FX("charge", anchor="root", size=4.0, dur=1.2, color="second", delay=-0.4)]),
        # three poundings of the spear butt: three volleys of hares race out (everyone inside is Foretold)
        K(0.22, _POUND_UP, ease="inout"),
        K(0.1, _POUND_DN, ease="in", hitstop=0.05, hit=True, mark="Release", sfx=["boudica/hare_patter"],
          fx=_hares(3)),
        K(0.2, _POUND_UP, ease="inout"),
        K(0.1, _POUND_DN, ease="in", hitstop=0.05, hit=True, fx=_hares(3)),
        K(0.2, _POUND_UP, ease="inout"),
        K(0.1, _POUND_DN, ease="in", hitstop=0.06, hit=True, sfx=["boudica/foretold"],
          fx=_hares(3) + [FX("hero", shape="beast", species="fox", anchor="feet", dist=35, size=12, strike=0.5,
                             dur=2.6, color="second", color2="main")]),
        # she catches fire: head back, arms flung wide - the Queen in Flame
        K(0.2, S(lt=(14, 0, 0), lt_p=(0, -0.2, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.85, 0.4, -0.15, 0.95),
                 aim=(0.6, 0.8, 0.0), one_hand=True, L=(-0.85, 0.4, -0.15, 0.95), feet=tiptoe(0.65)),
          snap=0.2, hitstop=0.2, mark=["ModelSwap"], sfx=["boudica/ignite"],
          fx=[FX("hero", shape="giant", species="avatar", anchor="feet", dist=0, size=20, strike=0.3, dur=4.5,
                 color="main", color2="second"),
              FX("aura", anchor="root", size=2.6, dur=10.0, persist=True, color="main"),
              FX("pillar", anchor="feet", radius=10, height=140, dur=1.0, color="main"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("shake", intensity=0.9, dur=0.6)]),
        K(0.2, _FLAME, hold=0.4, tremble=1.8, mark=["SuperArmorEnd@+0.4"]),
        Tail("The Queen in Flame: she rises out of the fire, spear and torch high, the field of hares running."),
        K(0.45, S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.45, 0.85, 0.0, 0.95),
                  aim=(0.1, 1, 0.05), one_hand=True, L=TORCH_HIGH, feet=wide(1.05)), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=4.0, count=32, dur=2.0, color="accent", motif="ember")]),
    ], notes="Swears on the spear held overhead (1.2 s), pounds out three volleys of hares, ignites into the Queen in "
             "Flame (all under super armour); tail: she rises in the fire. The ending is the Finale extra."),
    strike=strike("circle", knock="none", power=4, radius=70, at="Release"),
)

# =========================================================================================== Awakening: Andraste Answers
AWAKEN = Clip([
    # on one knee, spear upright beside her: two fingers draw the woad spiral on one cheek...
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.25, 0), ut=(-2, 0, 0), head=(-6, 10, 0), R=(0.35, -0.15, -0.5, 0.62),
             aim=(0.05, 1, 0.05), one_hand=True, L=(0.15, 0.9, -0.45, 0.48), feet=kneel("L")), ease="inout",
      hold=0.5, sfx=[SFX("boudica/woad", delay=0.2)],
      fx=[FX("darken", intensity=0.45, dur=8.5), FX("burst", anchor="head", size=1.4, count=12, dur=1.0,
                                                     color="second", motif="ember")]),
    # ...and across to the other
    K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -1.25, 0), ut=(-2, 0, 0), head=(-6, -10, 0), R=(0.35, -0.15, -0.5, 0.62),
             aim=(0.05, 1, 0.05), one_hand=True, L=(0.55, 0.85, -0.5, 0.55), feet=kneel("L")), ease="inout",
      hold=0.3, sfx=[SFX("boudica/woad", delay=0.1)]),
    # she prays, both hands raised open to the sky: woman to woman
    K(0.6, S(lt=(8, 0, 0), lt_p=(0, -1.2, 0), ut=(14, 0, 0), head=(22, 0, 0), R=(0.45, 0.8, -0.3, 0.9),
             aim=(0.2, 1, 0.1), one_hand=True, L=(-0.45, 0.8, -0.3, 0.9), lw=(30, 0, 0), feet=kneel("L")),
      ease="inout", hold=0.9, tremble=1.0,
      fx=[FX("rays", anchor="feet", radius=24, count=8, height=150, dur=2.2, color="second"),
          FX("charge", anchor="root", size=4.0, dur=1.4, color="main")]),
    # the answer: fire crashes down out of the sky onto her and she surges up into it
    K(0.22, S(lt=(16, 0, 0), lt_p=(0, 0.4, 0), ut=(16, 0, 0), head=(18, 0, 0), R=(0.8, 0.6, -0.1, 0.95),
              aim=(0.5, 0.85, 0.0), one_hand=True, L=(-0.8, 0.6, -0.1, 0.95), feet=tiptoe(0.65)),
      snap=0.2, hitstop=0.22, mark=["ModelSwap", "VFX_Awaken"], sfx=["boudica/ignite"],
      fx=[FX("pillar", anchor="feet", radius=10, height=160, dur=1.0, sky=True, color="main"),
          FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="beast", species="fox", anchor="feet", dist=0, size=22, strike=0.3, dur=3.8,
             color="main", color2="accent"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="main", motif="ember"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="second"),
          FX("shake", intensity=1.1, dur=0.8)]),
    K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.85, 0.55, -0.1, 0.95),
              aim=(0.5, 0.85, 0.0), one_hand=True, L=(-0.85, 0.55, -0.1, 0.95), feet=wide(0.9)),
      hold=0.7, tremble=1.6, fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
    # the war-horn stance: dropped low, spear and torch thrust out to either side, the carnyx answering
    K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.95, -0.1, -0.3, 0.95),
             aim=(0.8, 0.3, -0.5), one_hand=True, L=(-0.95, -0.1, -0.3, 0.95), feet=wide(1.2)),
      snap=0.15, hold=0.6, tremble=2.0, sfx=["boudica/carnyx"],
      fx=[FX("ring", anchor="feet", radius=24, width=2.4, dur=0.8, color="second"),
          FX("burst", anchor="head", size=2.6, count=28, dur=1.2, color="accent", motif="ember"),
          FX("shake", intensity=0.5, dur=0.5)]),
    # risen: spear high, torch high
    K(0.45, S(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(8, 6, 0), head=(8, 0, 0), R=(0.45, 0.85, 0.0, 0.95),
              aim=(0.1, 1, 0.05), one_hand=True, L=TORCH_HIGH, feet=wide(1.0)), ease="inout", hold=0.7,
      fx=[FX("burst", anchor="root", size=3.0, count=26, dur=1.8, color="second", motif="ember")]),
], notes="Kneels painting woad on her face, prays with both hands up, the sky answers in fire, the war-horn stance, "
         "risen.")

# =========================================================================================== v5 extras
# The Queen in Flame's ending (10 s, or recast F to call it early): the leap, the spear driven down, every enemy still
# Foretold Erupts at once (+5% per Rebellion spent).
FINALE = Extra("Finale", Clip([
    K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.5, 0.6, 0.3, 0.85),
             aim=(0.1, 0.9, 0.3), one_hand=True, L=(-0.8, 0.4, 0.1, 0.9), feet=wide(1.1)), ease="inout", hold=0.1,
      tremble=1.4, sfx=["boudica/rebellion"]),
    # the leap: spear raised overhead...
    K(0.32, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.3, 0.95, 0.15, 0.95),
              aim=(0, 0.3, -0.95), one_hand=True, L=(-0.7, 0.6, -0.2, 0.95), feet=air(0.6, 0.8), air=True),
      ease="out", mark="VFX_Leap", hold=0.12, tremble=1.0),
    # ...and driven into the ground: every Foretold enemy erupts at once
    K(0.16, S(lt=(-36, 0, 0), lt_p=(0, -1.05, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.15, -0.3, -0.95, 0.95),
              aim=(0, -0.7, -0.7), one_hand=True, L=(-0.85, 0.5, 0.2, 0.95), feet=wide(1.2)),
      ease="in", tier="Ultimate", hit=True, payoff=True, mark=["Impact", "VFX_Ultimate"], sfx=["boudica/erupt"],
      fx=[FX("ring", anchor="feet", radius=70, width=6.0, count=3, dur=1.1, color="second"),
          FX("cracks", anchor="feet", radius=60, dur=2.6, color="main"),
          FX("burst", anchor="front", dist=6, size=8.0, count=54, dur=1.4, color="main", motif="ember"),
          FX("debris", anchor="front", dist=6, count=26, size=2.4, dur=1.8),
          FX("flash", intensity=0.85, dur=0.3, color="core"),
          FX("shake", intensity=1.2, dur=0.9)]),
    K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.15, -0.3, -0.95, 0.95),
             aim=(0, -0.7, -0.7), one_hand=True, L=(-0.8, 0.55, 0.2, 0.95), feet=wide(1.2)), hold=0.5, tremble=1.2),
    # up, spear high, torch high, in the ash
    K(0.45, S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.45, 0.85, 0.0, 0.95),
              aim=(0.1, 1, 0.05), one_hand=True, L=TORCH_HIGH, feet=wide(1.05)), ease="inout", hold=0.4,
      fx=[FX("burst", anchor="root", size=4.0, count=32, dur=2.0, color="accent", motif="dust")]),
], notes="Win or Perish, the ending: she leaps and drives the spear into the ground; every enemy still Foretold Erupts "
         "at once."), role="form", key="F",
    strike=strike("circle", knock="up", power=10, radius=70, at="VFX_Ultimate"),
    motion=leap("VFX_Leap", "VFX_Ultimate", 10, 6))

# Passive, The Red Layer: an M1 from a player without Iron Will passes through her as embers.
EMBER_PASS = Extra("EmberPass", Clip([
    K(0.07, S(lt=(10, -32, 10), lt_p=(0, -0.4, 0), ut=(12, -20, 8), head=(-6, 10, 0), R=(0.8, -0.2, 0.3, 0.8),
              aim=(0.3, 0.9, 0.2), one_hand=True, L=(-0.7, 0.55, 0.4, 0.9), feet=stand(0.75)),
      sfx=["boudica/ember_pass"],
      fx=[FX("burst", anchor="root", size=2.6, count=30, dur=0.6, color="second", motif="ember"),
          FX("burst", anchor="head", size=1.2, count=10, dur=0.4, color="main", motif="ember")]),
    K(0.14, S(lt=(2, -12, 4), lt_p=(0, -0.4, 0), ut=(4, -8, 2), R=(0.6, -0.3, 0.1, 0.75), aim=(0.1, 1, 0.1),
              one_hand=True, L=(-0.65, 0.6, 0.3, 0.92), feet=stand(0.75)), ease="inout", hold=0.06),
    K(0.2, S(lt=(-4, 10, 0), lt_p=(0, -0.45, 0), ut=(0, 4, 0), R=(0.45, -0.35, -0.3, 0.78), aim=(0.05, 1, 0.1),
             one_hand=True, L=TORCH_HIGH, feet=wide(0.95)), ease="inout", hold=0.1),
], notes="Passive, The Red Layer: the blow passes through her as a burst of embers; she sways and reforms, torch high."),
    role="passive")

# Body tell for Rebellion: at full Rebellion she carries the torch thrust up over her head (upper body, over walking).
_ALOFT = S(lt=(0, 4, 0), lt_p=(0, -0.1, 0), ut=(6, 4, 0), head=(6, 0, 0), R=(0.45, -0.55, -0.4, 0.8),
           aim=(0.1, 0.4, -0.9), one_hand=True, L=(-0.2, 1, -0.05, 0.95), feet=stand(0.65))
REBELLION_HIGH = Extra("RebellionHigh", Clip([
    K(0, _ALOFT, sfx=["boudica/rebellion"],
      fx=[FX("burst", anchor="hand_l", size=1.8, count=18, dur=0.8, color="second", motif="ember")]),
    K(0.6, tweak(_ALOFT, ut=(8, -6, 0), L=(-0.5, 0.85, 0.15, 0.95)), ease="inout"),
    K(0.6, tweak(_ALOFT, ut=(6, 12, 0), L=(0.1, 1, -0.25, 0.95)), ease="inout"),
], loop=True, mask="upper", notes="Full Rebellion (upper body loop): the torch thrust high over her head and waved, the "
                                    "spear low and ready."), role="overlay")

KIT = Kit("Boudica", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[FINALE, EMBER_PASS, REBELLION_HIGH],
          notes="Spear in the right hand, torch in the left, both always working; the torch usually held high. v5: "
                "staged moves, Foretold marks and Rebellion in the torch, contact hitstop and sound cues.")
