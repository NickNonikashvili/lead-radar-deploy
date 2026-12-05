"""The Feathered Serpent (God Tier, Form; bare hands): the wind that sweeps the road, the morning star that returns.

He moves like wind and like a snake: the spine undulates, the arms are wings or a serpent's head (hands pressed
together as jaws), he spirals and leaves the ground easily, and every departure is answered by a heavier return.
Every clip is its own scene:
  M1   four lashes: the right arm coiled across his chest and cracked out like a feathered tail, a high crescent kick
       (the tail again), a double pirouette on his toes ending in a two-palm gust, and a corkscrew leap from a coil
       with both hands striking upward as the serpent's head.
  Z    Sweeping the Road for the Rain: crouched low, both arms sweep the ground right, then left (an S), the hands
       press together into a serpent's head and shoot forward, then weave side to side to steer it.
  X    Raft of Serpents: wings spread on his toes, a two-turn spiral up into the wind, riding the woven raft in a low
       surfer's crouch, then the Return: a burst into a star shape in the air, and a landing with folded wings.
  C    Bones from the Dead Land: the jade conch raised to his lips, a long note blown leaning far back, both palms
       slammed on the floor as the bones erupt in a ring, arms swept up and apart as they crack into shards.
  V    The Pyre by the Eastern Sea: arms crossed in the flames, he rises slowly on opened wings as the morning star,
       hangs at the top, corkscrews down head-first and lands on both fists in a 30-stud blast.
  F    The Promised Return: kneeling to the east, he opens his arms to the dawn, spirals up and departs, undulates in
       the sky, and comes back as the colossal serpent (the change): a crash, the jaws opened for the wind-breath,
       a diving bite, and the coiled sway.
  Awaken  Dawn of the Fifth Sun: kneeling, he gathers the broken bones in cupped hands, warms them at his chest,
       lifts them to the dawn, bursts into jade-and-gold flame on spread wings (the change) and floats down.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- recurring poses -----------------------------------------------------------------------------------------------
# the serpent's head: hands pressed together in front as jaws, body low and coiled, weight forward
HEAD = S(lt=(-18, 10, 6), lt_p=(0, -0.8, 0), ut=(-8, -6, -6), head=(14, -4, 0), R=(-0.05, 0.05, -1, 0.85),
         rw=(-30, 0, 0), L=(0.05, -0.05, -1, 0.85), lw=(30, 0, 0), feet=lunge("L", 1.3))
# wings folded: arms down and back along his body, chest lifted
FOLDED = S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.45, -0.75, 0.5, 0.92), rw=(30, 0, 0),
           L=(-0.45, -0.75, 0.5, 0.92), lw=(30, 0, 0), feet=stand(0.6))

# =========================================================================================== M1: wind and feather
M1 = [
    # 1. the tail lash: right arm coiled across his chest to the left shoulder, then cracked out to the right
    Clip([
        K(0.14, S(lt=(-4, 30, -8), lt_p=(0, -0.45, 0), ut=(-2, 26, -6), head=(4, -30, 0), R=(-0.75, 0.25, -0.45, 0.6),
                  rw=(0, 0, 40), L=(-0.4, -0.6, 0.4, 0.8), feet=stand(0.7))),
        K(0.08, S(lt=(-10, -34, 12), lt_p=(0, -0.6, 0), ut=(-4, -26, 10), head=(8, 34, 0), R=(1, 0.15, -0.35, 1),
                  rw=(0, 0, -50), L=(-0.7, 0.1, 0.4, 0.85), feet=wide(1.0)),
          snap=0.25, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=10, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.4, color="second", motif="feather")]),
        K(0.18, S(lt=(-6, -28, 10), lt_p=(0, -0.55, 0), ut=(-2, -22, 8), head=(6, 28, 0), R=(0.9, -0.15, -0.35, 0.95),
                  rw=(0, 0, -30), L=(-0.65, 0.0, 0.35, 0.8), feet=wide(1.0)), hold=0.1),
    ], notes="The right arm coiled across the chest and cracked out to the right like a feathered tail."),
    # 2. the tail again: a high crescent kick with the right leg, arms thrown out for balance
    Clip([
        K(0.14, S(lt=(4, 26, 0), lt_p=(0, -0.35, 0), ut=(2, 14, 0), head=(-4, -24, 0), R=(0.6, 0.2, 0.4, 0.8),
                  L=(-0.8, 0.1, -0.2, 0.85), feet={"L": (-0.45, -0.3, 0), "R": (0.75, 0.6, 0.2, 30)})),
        K(0.1, S(lt=(12, -24, -10), lt_p=(0, -0.2, 0), ut=(6, -16, -6), head=(-6, 26, 0), R=(0.9, 0.35, 0.3, 0.95),
                 L=(-0.9, 0.3, 0.1, 0.95), feet={"L": (-0.45, -0.1, 0), "R": (0.7, -0.6, 1.2, -30)},
                 legs={"RightUpperLeg": (92, 0, 46), "RightLowerLeg": (-10, 0, 0), "RightFoot": (-20, 0, 0)}),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=60, spin=1, width=1.4, dur=0.22, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=3, size=1.1, count=12, dur=0.4, color="main", motif="feather")]),
        K(0.18, S(lt=(-4, -10, -4), lt_p=(0, -0.5, 0), ut=(-2, -6, 0), head=(4, 10, 0), R=(0.8, 0.0, 0.2, 0.9),
                  L=(-0.8, 0.0, 0.1, 0.9), feet=wide(1.0)), hold=0.08),
    ], notes="A high right crescent kick, arms thrown wide for balance: the tail lash."),
    # 3. the spinning gust: two turns on his toes, arms wide, ending in a two-palm push (6 studs)
    Clip([
        K(0.12, S(lt=(2, 0, 0), lt_p=(0, -0.1, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(1, 0.2, 0.1, 1), rw=(0, 0, 20),
                  L=(-1, 0.2, 0.1, 1), lw=(0, 0, -20), feet=tiptoe(0.45))),
        K(0.42, S(lt=(2, 0, 0), lt_p=(0, -0.05, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(1, 0.35, 0.0, 1), rw=(0, 0, 20),
                  L=(-1, 0.35, 0.0, 1), lw=(0, 0, -20), feet=tiptoe(0.45)), spin=-720, ease="inout",
          fx=[FX("cyclone", anchor="root", radius=7, height=10, dur=0.6, color="second", delay=-0.35)]),
        K(0.08, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.15, 0.1, -1, 1),
                  rw=(-70, 0, 0), L=(-0.15, 0.1, -1, 1), lw=(-70, 0, 0), feet=lunge("L", 1.4)),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="front", length=10, angle=60, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=4, size=1.4, count=14, dur=0.5, color="second", motif="feather")]),
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.15, 0.05, -0.95, 0.95),
                  rw=(-60, 0, 0), L=(-0.15, 0.05, -0.95, 0.95), lw=(-60, 0, 0), feet=lunge("L", 1.35)), hold=0.08),
    ], notes="Two turns on his toes with the arms wide, ending in a two-palm gust that pushes 6 studs."),
    # 4. the rising coil: folded down tight, then a corkscrew leap with both hands striking up as one head (lift 5)
    Clip([
        K(0.16, S(lt=(-30, 20, 0), lt_p=(0, -1.4, 0), ut=(-20, 14, 0), head=(18, -14, 0), R=(-0.5, -0.4, -0.45, 0.55),
                  L=(0.5, -0.45, -0.4, 0.55), feet=squat(0.95)), hold=0.06, tremble=1.4),
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, 2.0, 0), ut=(10, 0, 0), head=(-20, 0, 0), R=(0.05, 1, -0.3, 1),
                  rw=(-30, 0, 0), L=(-0.05, 1, -0.3, 1), lw=(-30, 0, 0), feet=air(0.2, 0.3), legs=DIVE_AIR, air=True),
          spin=360, hit=(-0.08, 0.06), mark="ComboWindow@+0.12",
          fx=[FX("cyclone", anchor="root", radius=6, height=12, dur=0.5, color="main", delay=-0.2),
              FX("burst", anchor="hand_r", size=1.8, count=20, dur=0.6, color="accent", motif="feather")]),
        K(0.08, S(lt=(12, 0, 0), lt_p=(0, 2.2, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(0.05, 1, -0.25, 1),
                  rw=(-40, 0, 0), L=(-0.05, 1, -0.25, 1), lw=(-40, 0, 0), feet=air(0.2, 0.3), legs=DIVE_AIR,
                  air=True), hitstop=0.1,
          fx=[FX("ring", anchor="root", radius=6, dur=0.4, width=1.2, air=True, color="second")]),
        K(0.22, S(lt=(-16, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(-6, 0, 0), R=(0.6, -0.3, 0.3, 0.9),
                  L=(-0.6, -0.3, 0.3, 0.9), feet=wide(1.0)), ease="in", mark="Land", hold=0.12),
    ], notes="Folded tight, then a corkscrew leap with both hands striking upward as the serpent's head (lift 5)."),
]

# =========================================================================================== Z: Sweeping the Road for the Rain
Z = Move(
    tap=Clip([
        # crouched low, both arms swept back on his right like a broom of wind
        K(0.28, S(lt=(-26, -34, -8), lt_p=(0, -0.95, 0), ut=(-10, -20, -4), head=(16, 34, 0), R=(0.85, -0.55, 0.45, 1),
                  rw=(0, 0, -30), L=(0.6, -0.6, 0.3, 0.95), lw=(0, 0, -30), feet=wide(1.1)), ease="inout"),
        # one long sweep along the ground to the left...
        K(0.26, S(lt=(-30, 30, 10), lt_p=(0, -1.0, 0), ut=(-12, 20, 8), head=(18, -30, 0), R=(-0.6, -0.65, -0.45, 1),
                  rw=(0, 0, 30), L=(-0.85, -0.6, 0.2, 1), lw=(0, 0, 30), feet=wide(1.1)), ease="inout",
          fx=[FX("cone", anchor="front", length=14, angle=80, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=5, size=2.0, count=20, dur=0.6, color="main", motif="dust")]),
        # ...and back to the right: the S of the road
        K(0.24, S(lt=(-26, -20, -10), lt_p=(0, -0.9, 0), ut=(-10, -16, -8), head=(16, 24, 0), R=(0.8, -0.6, -0.4, 1),
                  rw=(0, 0, -30), L=(0.5, -0.65, -0.5, 0.95), lw=(0, 0, -30), feet=wide(1.1)), ease="inout",
          fx=[FX("burst", anchor="front", dist=6, size=2.0, count=20, dur=0.6, color="main", motif="leaf")]),
        # the hands press together into the serpent's head at his right hip, trembling
        K(0.2, S(lt=(-14, -26, 0), lt_p=(0, -0.8, 0), ut=(-6, -18, 0), head=(10, 26, 0), R=(0.45, -0.45, 0.05, 0.6),
                 rw=(0, 0, 0), L=(0.65, -0.35, 0.0, 0.6), lw=(0, 0, 0), feet=lunge("L", 1.2)),
          label="gather", hold=0.25, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.5, color="main")]),
        # ...and shoot forward: the wind serpent goes slithering down the road
        K(0.08, S(lt=(-26, 10, 0), lt_p=(0, -0.95, 0), ut=(-10, 6, 0), head=(18, -8, 0), R=(-0.05, 0.0, -1, 1),
                  rw=(-30, 0, 0), L=(0.05, -0.05, -1, 1), lw=(30, 0, 0), feet=lunge("L", 1.6)),
          snap=0.22, hitstop=0.12, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hands", size=4.0, range=75, speed=95, color="main", trail=True),
              FX("hero", shape="serpent", species="serpent", anchor="front", dist=6, size=20, strike=0.4, dur=2.0,
                 color="main", color2="second"),
              FX("burst", anchor="hands", size=2.0, count=22, dur=0.5, color="second", motif="feather"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # he steers it: the joined hands weave left, right, the body swaying after them
        K(0.26, tweak(HEAD, lt=(-16, 26, 12), ut=(-6, 10, 10), R=(-0.45, 0.1, -0.9, 0.9), L=(-0.35, 0.0, -0.9, 0.9)),
          ease="inout",
          fx=[FX("burst", anchor="front", dist=25, size=2.6, count=20, dur=1.0, color="main", motif="dust")]),
        K(0.26, tweak(HEAD, lt=(-16, -10, -12), ut=(-6, -14, -10), R=(0.4, 0.1, -0.9, 0.9), L=(0.5, 0.0, -0.9, 0.9)),
          ease="inout",
          fx=[FX("burst", anchor="front", dist=45, size=2.6, count=20, dur=1.0, color="second", motif="leaf")]),
        K(0.3, tweak(HEAD, lt=(-12, 8, 4), lt_p=(0, -0.65, 0)), ease="inout", hold=0.45, tremble=0.4,
          fx=[FX("burst", anchor="front", dist=60, size=3.0, count=24, dur=1.6, color="main", motif="leaf")]),
    ], notes="Sweeps the ground right-left-right in an S, presses his hands into a serpent's head, sends it, steers it."),
    strike=strike("line", knock="back", power=9, reach=75, width=10),
    hold_fx=[FX("cone", anchor="front", length=40, angle=60, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=1.2, count=8, dur=0.4, loop=True, color="main", motif="feather")],
)

# =========================================================================================== X: Raft of Serpents
X = Move(
    tap=Clip([
        # wings spread, up on his toes, head thrown back
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(1, 0.3, 0.3, 1), rw=(0, 0, 30),
                 L=(-1, 0.3, 0.3, 1), lw=(0, 0, -30), feet=tiptoe(0.5)), ease="inout", label="gather", hold=0.2,
          tremble=1.0,
          fx=[FX("burst", anchor="root", size=2.4, count=24, dur=0.8, color="main", motif="feather")]),
        # a two-turn spiral up into the wind: he unravels into feathers
        K(0.42, S(lt=(4, 0, 0), lt_p=(0, 1.6, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.1, 1, 0.1, 1), rw=(0, 0, 0),
                  L=(-0.1, 1, 0.1, 1), lw=(0, 0, 0), feet=air(0.2, 0.3), legs=DIVE_AIR, air=True), spin=720,
          ease="inout", mark=["VFX_Depart", "IFrameStart"], label="release",
          fx=[FX("cyclone", anchor="root", radius=8, height=14, dur=0.8, color="main", delay=-0.35),
              FX("burst", anchor="root", size=3.0, count=36, dur=1.0, color="second", motif="feather")]),
        # riding the woven raft: a low surfer's crouch, side-on, arms out for balance
        K(0.26, S(lt=(-10, 64, 0), lt_p=(0, -0.75, 0), ut=(-4, -20, 0), head=(6, -44, 0), R=(0.6, 0.15, -0.7, 0.9),
                  rw=(0, 0, -20), L=(-0.5, 0.25, 0.75, 0.9), lw=(0, 0, 20),
                  feet={"R": (0.25, -0.95, 0, 0, 60), "L": (-0.25, 0.95, 0, 0, 60)}), ease="in",
          fx=[FX("summon", anchor="feet", dist=0, count=3, size=3, dur=1.4, color="main"),
              FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=4, color="main")]),
        K(0.4, S(lt=(-14, 60, -6), lt_p=(0, -0.85, 0), ut=(-6, -18, 0), head=(8, -40, 0), R=(0.65, 0.05, -0.65, 0.9),
                 rw=(0, 0, -20), L=(-0.55, 0.35, 0.7, 0.9), lw=(0, 0, 20),
                 feet={"R": (0.25, -0.95, 0, 0, 60), "L": (-0.25, 0.95, 0, 0, 60)}), ease="inout", hold=0.15,
          tremble=0.6),
        # the Return: a burst into a star shape in the air, a horn-rush of wind round him
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.95, 0.5, 0, 1), rw=(0, 0, 40),
                  L=(-0.95, 0.5, 0, 1), lw=(0, 0, -40), feet=air(0.6, 0.3), legs=STAR_AIR, air=True),
          snap=0.15, hitstop=0.16, hit=True, mark=["VFX_Return", "IFrameEnd"],
          fx=[FX("ring", anchor="feet", radius=15, dur=0.6, width=2.6, count=2, color="main"),
              FX("burst", anchor="root", size=4.0, count=44, dur=1.0, color="second", motif="feather"),
              FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="accent", motif="spark"),
              FX("flash", intensity=0.3, dur=0.12, color="accent"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # down, wings folding
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -0.95, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.8, -0.3, 0.4, 0.95),
                  rw=(20, 0, 0), L=(-0.8, -0.3, 0.4, 0.95), lw=(20, 0, 0), feet=wide(1.0)), ease="in", mark="Land"),
        K(0.35, FOLDED, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="main", motif="feather")]),
    ], notes="Wings spread, a two-turn spiral up into the wind, riding the raft side-on, the Return as a star burst."),
    strike=strike("circle", knock="up", power=10, radius=15, at="VFX_Return"),
    motion=dash("VFX_Depart", "VFX_Return", 70),
    hold_fx=[FX("cyclone", anchor="root", radius=6, height=10, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.4, count=10, dur=0.4, loop=True, color="second", motif="feather")],
)

# =========================================================================================== C: Bones from the Dead Land
CONCH = dict(R=(-0.25, 0.3, -0.6, 0.48), rw=(0, 0, 40), L=(0.25, 0.3, -0.6, 0.48), lw=(0, 0, -40))

C = Move(
    tap=Clip([
        # the jade conch lifted to his lips in both hands
        K(0.32, S(lt=(0, 0, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), head=(-4, 0, 0), feet=stand(0.6), **CONCH),
          ease="inout", hold=0.1,
          fx=[FX("charge", anchor="hands", size=1.8, dur=0.5, color="main")]),
        # a long, deep note blown leaning far back
        K(0.4, S(lt=(18, 0, 0), lt_p=(0, -0.45, 0), ut=(16, 0, 0), head=(-24, 0, 0), feet=lunge("R", 0.9), **CONCH),
          ease="inout", label="gather", hold=0.6, tremble=1.6,
          fx=[FX("ring", anchor="head", radius=10, dur=1.0, width=1.0, count=3, air=True, color="second"),
              FX("burst", anchor="head", size=2.0, count=16, dur=1.0, color="main", motif="note")]),
        # down on one knee, both palms slammed on the floor: the bones erupt in a ring
        K(0.12, S(lt=(-34, 0, 0), lt_p=(0, -1.6, 0), ut=(-18, 0, 0), head=(14, 0, 0), R=(0.25, -0.85, -0.55, 1),
                  rw=(60, 0, 0), L=(-0.25, -0.85, -0.55, 1), lw=(60, 0, 0), feet=kneel("R")),
          ease="in", hitstop=0.16, hit=True, label="release",
          fx=[FX("spikes", anchor="front", dist=25, pattern="ring", length=25, count=10, height=10, dur=1.2,
                 color="core"),
              FX("ring", anchor="front", dist=25, radius=25, dur=0.8, width=2.4, color="main"),
              FX("debris", anchor="front", dist=25, count=20, size=2.0, dur=1.4),
              FX("cracks", anchor="front", dist=25, radius=25, dur=1.8, color="second"),
              FX("shake", intensity=0.6, dur=0.4)]),
        # he rises sweeping both arms up and apart: the bones crack into glittering shards
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.8, 0.8, -0.1, 1),
                 rw=(0, 0, 30), L=(-0.8, 0.8, -0.1, 1), lw=(0, 0, -30), feet=wide(0.9)), snap=0.15, hitstop=0.08,
          fx=[FX("burst", anchor="front", dist=25, size=5.0, count=44, dur=1.6, color="core", motif="shard"),
              FX("burst", anchor="front", dist=25, size=3.0, count=20, dur=1.4, color="accent", motif="glyph")]),
        # the conch held at his chest, looking over the broken field
        K(0.4, S(lt=(2, 8, 0), lt_p=(0, -0.35, 0), ut=(4, 6, 0), head=(-6, -10, 0), R=(-0.3, -0.05, -0.55, 0.45),
                 rw=(0, 0, 30), L=(0.25, -0.15, -0.5, 0.45), lw=(0, 0, -30), feet=stand(0.7)), ease="inout",
          hold=0.55,
          fx=[FX("zone", anchor="front", dist=25, radius=25, dur=2.0, runes=True, color="main")]),
    ], notes="The conch to his lips, a long note leaning back, palms slammed down as bones erupt, arms swept apart."),
    strike=strike("circle", knock="up", power=10, radius=25, centre=25),
    hold_fx=[FX("ring", anchor="head", radius=8, dur=0.4, width=0.8, loop=True, air=True, color="second"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="note")],
)

# =========================================================================================== V: The Pyre by the Eastern Sea
V = Move(
    tap=Clip([
        # arms crossed over his chest, head bowed, standing in the turquoise-and-gold fire
        K(0.35, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), head=(-26, 0, 0), R=(-0.6, 0.15, -0.4, 0.5),
                  L=(0.6, 0.15, -0.4, 0.5), feet=stand(0.5)), ease="inout", label="gather", hold=0.5, tremble=1.0,
          fx=[FX("pillar", anchor="feet", radius=5, height=40, dur=1.0, color="main"),
              FX("aura", anchor="root", size=2.2, dur=1.4, color="main"),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.4, color="second", motif="feather")]),
        # he rises slowly on opened wings, arched back: the morning star climbing
        K(0.6, S(lt=(16, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-26, 0, 0), R=(1, 0.45, 0.25, 1),
                 rw=(0, 0, 30), L=(-1, 0.45, 0.25, 1), lw=(0, 0, -30), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", mark=["VFX_Rise", "IFrameStart"], label="release",
          fx=[FX("flash", intensity=0.4, dur=0.2, color="core"),
              FX("burst", anchor="root", size=4.0, count=34, dur=1.2, color="accent", motif="star"),
              FX("trail", anchor="root", dur=0.7, width=3.0, afterimages=3, color="second")]),
        K(0.2, S(lt=(20, 0, 0), lt_p=(0, 3.8, 0), ut=(16, 0, 0), head=(-30, 0, 0), R=(1, 0.6, 0.3, 1),
                 rw=(0, 0, 30), L=(-1, 0.6, 0.3, 1), lw=(0, 0, -30), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          hold=0.3, tremble=1.2,
          fx=[FX("burst", anchor="root", size=5.0, count=24, dur=1.2, color="core", motif="star")]),
        # he corkscrews down head-first, a comet
        K(0.42, S(lt=(-55, 0, 0), lt_p=(0, 2.0, 0), ut=(-14, 0, 0), head=(26, 0, 0), R=(0.15, -0.3, -0.95, 1),
                  L=(-0.15, -0.3, -0.95, 1), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True), spin=720, ease="in",
          fx=[FX("trail", anchor="root", dur=0.6, width=4.0, afterimages=5, color="second"),
              FX("burst", anchor="root", size=2.6, count=20, dur=0.6, color="accent", motif="ember", delay=-0.2)]),
        # both fists into the ground: a 30-stud blast
        K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -1.5, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.3, -0.85, -0.45, 1),
                  L=(-0.3, -0.85, -0.45, 1), feet=squat(1.1)),
          ease="in", hitstop=0.2, hit=True, mark=["Impact", "IFrameEnd"],
          fx=[FX("ring", anchor="feet", radius=30, dur=0.9, width=3.6, count=2, color="main"),
              FX("pillar", anchor="feet", radius=10, height=80, dur=0.8, color="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.2, color="second", motif="ember"),
              FX("cracks", anchor="feet", radius=30, dur=2.0, color="main"),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=0.9, dur=0.6)]),
        # still crouched, he opens his arms low like spread wings while the ash-birds settle
        K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -1.2, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.95, -0.35, 0.3, 1),
                 rw=(0, 0, 30), L=(-0.95, -0.35, 0.3, 1), lw=(0, 0, -30), feet=squat(1.1)), ease="inout",
          hold=0.55, tremble=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="main", motif="feather")]),
    ], notes="Arms crossed in the pyre, rises on open wings as the morning star, hangs, corkscrews down, lands on fists."),
    strike=strike("circle", knock="back", power=12, radius=30, at="Impact"),
    motion=leap("VFX_Rise", "Impact", 60, 50),
    hold_fx=[FX("pillar", anchor="feet", radius=4, height=30, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: The Promised Return
F = Move(
    tap=Clip([
        # kneeling toward the east, both hands held out low and open, cupped to catch the first light: dawn floods
        # 120 studs of sky
        K(0.5, S(lt=(-8, 0, 0), lt_p=(0, -1.55, 0), ut=(-6, 0, 0), head=(-22, 0, 0), R=(0.3, -0.35, -0.75, 0.72),
                 rw=(0, 0, 40), L=(-0.3, -0.35, -0.75, 0.72), lw=(0, 0, -40), feet=kneel("L")), ease="inout", label="gather", hold=0.5, tremble=0.8,
          fx=[FX("field", anchor="feet", radius=120, dur=7.0, color="second"),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="accent"),
              FX("ring", anchor="feet", radius=120, dur=1.4, width=3.0, color="accent")]),
        # he opens his arms to the dawn and rises
        K(0.6, S(lt=(14, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(-28, 0, 0), R=(0.8, 0.7, 0.0, 1), rw=(0, 0, 30),
                 L=(-0.8, 0.7, 0.0, 1), lw=(0, 0, -30), feet=tiptoe(0.55)), ease="inout", hold=0.2, label="release",
          fx=[FX("flash", intensity=0.35, dur=0.25, color="accent")]),
        # departs: a spiral up into the wind
        K(0.45, S(lt=(4, 0, 0), lt_p=(0, 3.4, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.1, 1, 0.1, 1), L=(-0.1, 1, 0.1, 1),
                  feet=air(0.2, 0.3), legs=DIVE_AIR, air=True), spin=720, ease="inout",
          mark=["Teleport", "IFrameStart", "VFX_Depart"],
          fx=[FX("cyclone", anchor="root", radius=10, height=16, dur=1.0, color="main", delay=-0.35),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.2, color="main", motif="feather")]),
        # gone into the sky: the body undulates like a serpent swimming the wind
        K(0.35, S(lt=(-10, 0, 22), lt_p=(0, 3.6, 0), ut=(-4, 0, -26), head=(6, 0, 10), R=(0.9, 0.0, 0.3, 1),
                  rw=(0, 0, 30), L=(-0.9, 0.5, 0.3, 1), lw=(0, 0, -30), feet=air(0.3, 0.4), legs=DIVE_AIR, air=True),
          ease="inout"),
        K(0.35, S(lt=(-10, 0, -22), lt_p=(0, 3.5, 0), ut=(-4, 0, 26), head=(6, 0, -10), R=(0.9, 0.5, 0.3, 1),
                  rw=(0, 0, 30), L=(-0.9, 0.0, 0.3, 1), lw=(0, 0, -30), feet=air(0.3, 0.4), legs=DIVE_AIR, air=True),
          ease="inout", hold=0.1),
        # the Return: down as the colossal plumed serpent (the change), crashing in a 40-stud ring
        K(0.3, S(lt=(-44, 0, 0), lt_p=(0, 2.2, 0), ut=(-14, 0, 0), head=(24, 0, 0), R=(0.4, -0.55, 0.7, 1), rw=(30, 0, 0),
                 L=(-0.4, -0.55, 0.7, 1), lw=(30, 0, 0), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True), ease="in",
          fx=[FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=150, strike=0.32, dur=5.5,
                 color="main", color2="accent"),
              FX("trail", anchor="root", dur=0.5, width=5.0, afterimages=5, color="main")]),
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -1.5, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.3, -0.85, -0.45, 1),
                  rw=(60, 0, 0), L=(-0.3, -0.85, -0.45, 1), lw=(60, 0, 0), feet=squat(1.1)),
          ease="in", hitstop=0.32, hit=True, mark=["ModelSwap", "Impact", "IFrameEnd", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=5.0, count=4, color="main"),
              FX("pillar", anchor="feet", radius=12, height=150, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=9.0, count=55, dur=1.4, color="second", motif="feather"),
              FX("cracks", anchor="feet", radius=40, dur=2.2, color="accent"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # the serpent rears: coiled low, the hands as the jaws, then opened wide for the wind-breath
        K(0.35, tweak(HEAD, lt=(-14, 0, 10), lt_p=(0, -0.7, 0)), ease="inout", hold=0.15),
        K(0.12, S(lt=(-8, 0, -6), lt_p=(0, -0.55, 0), ut=(4, 0, 4), head=(-6, 0, 0), R=(0.05, 0.55, -0.85, 1),
                  rw=(-50, 0, 0), L=(-0.05, -0.5, -0.85, 1), lw=(50, 0, 0), feet=lunge("L", 1.4)),
          snap=0.15, hitstop=0.16, hit=True,
          fx=[FX("cone", anchor="front", length=40, angle=55, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=20, size=4.0, count=36, dur=1.0, color="main", motif="feather"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # a diving bite: the jaws snap shut as he lunges
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-12, 0, 0), head=(20, 0, 0), R=(-0.02, -0.15, -1, 1),
                 rw=(-20, 0, 0), L=(0.02, -0.2, -1, 1), lw=(20, 0, 0), feet=lunge("L", 1.8)),
          ease="in", hitstop=0.16, hit=True,
          fx=[FX("pillar", anchor="front", dist=12, radius=8, height=80, sky=True, dur=0.7, color="main"),
              FX("burst", anchor="front", dist=12, size=4.0, count=30, dur=0.9, color="accent", motif="shard")]),
        # the coiled sway of the plumed serpent, held
        K(0.4, tweak(HEAD, lt=(-12, -8, -10), ut=(-6, 8, 10), lt_p=(0, -0.7, 0)), ease="inout", hold=0.3),
        K(0.4, tweak(HEAD, lt=(-12, 8, 10), ut=(-6, -8, -10), lt_p=(0, -0.65, 0)), ease="inout", hold=0.3,
          fx=[FX("aura", anchor="root", size=2.4, dur=2.0, color="main")]),
    ], notes="Kneels to the dawn, opens his arms, spirals up and departs, swims the sky, returns as the colossal "
             "serpent (the change), breathes wind, bites, sways."),
    strike=strike("circle", knock="back", power=6, at="VFX_Ultimate", radius=40),
    motion=teleport("Teleport", 40),
    hold_fx=[FX("rays", anchor="feet", radius=40, count=7, height=160, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: Dawn of the Fifth Sun
AWAKEN = Clip([
    # kneeling, he scoops the broken bones from the floor in cupped hands
    K(0.6, S(lt=(-30, 0, 0), lt_p=(0, -1.6, 0), ut=(-18, 0, 0), head=(-14, 0, 0), R=(-0.1, -0.85, -0.6, 0.95),
             rw=(40, 0, 0), L=(0.1, -0.85, -0.6, 0.95), lw=(40, 0, 0), feet=kneel("R")), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.5, dur=7.0),
          FX("burst", anchor="hands", size=1.6, count=14, dur=1.4, color="core", motif="shard")]),
    # he draws them to his chest and bends over them, warming them with his own light
    K(0.6, S(lt=(-14, 0, 0), lt_p=(0, -1.55, 0), ut=(-16, 0, 0), head=(-28, 0, 0), R=(-0.3, 0.0, -0.5, 0.45),
             rw=(30, 0, 0), L=(0.3, 0.0, -0.5, 0.45), lw=(30, 0, 0), feet=kneel("R")), ease="inout", hold=0.6,
      tremble=1.0,
      fx=[FX("charge", anchor="hands", size=3.0, dur=1.0, color="accent"),
          FX("burst", anchor="hands", size=1.2, count=10, dur=1.2, color="second", motif="glyph")]),
    # he rises lifting them overhead to the dawn
    K(0.8, S(lt=(14, 0, 0), lt_p=(0, 0.0, 0), ut=(14, 0, 0), head=(-30, 0, 0), R=(-0.1, 1, -0.15, 0.95), rw=(20, 0, 0),
             L=(0.1, 1, -0.15, 0.95), lw=(20, 0, 0), feet=tiptoe(0.5)), ease="inout", hold=0.35, tremble=1.4,
      mark="VFX_Windup",
      fx=[FX("hero", shape="orb", species="sun", anchor="feet", dist=0, size=24, strike=0.6, dur=4.5,
             color="accent", color2="main"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="accent"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="accent")]),
    # the change: he bursts into jade-and-gold flame, wings flung open, lifted into the air
    K(0.16, S(lt=(18, 0, 0), lt_p=(0, 1.8, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(1, 0.5, 0.2, 1), rw=(0, 0, 40),
              L=(-1, 0.5, 0.2, 1), lw=(0, 0, -40), feet=air(0.5, 0.3), legs=STAR_AIR, air=True),
      snap=0.15, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="accent"),
          FX("burst", anchor="root", size=5.4, count=54, dur=0.9, color="core", motif="feather"),
          FX("burst", anchor="head", size=2.0, count=20, dur=1.6, color="accent", motif="star", delay=0.1),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="main"),
          FX("shake", intensity=1.1, dur=0.7)]),
    K(0.1, S(lt=(16, 0, 0), lt_p=(0, 1.9, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(1, 0.5, 0.2, 1), rw=(0, 0, 40),
             L=(-1, 0.5, 0.2, 1), lw=(0, 0, -40), feet=air(0.5, 0.3), legs=STAR_AIR, air=True), hold=0.5, tremble=1.2,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
    # two slow wing-beats as he floats down
    K(0.35, S(lt=(6, 0, 0), lt_p=(0, 1.2, 0), ut=(4, 0, 0), head=(-8, 0, 0), R=(0.9, -0.4, 0.3, 1), rw=(0, 0, 20),
              L=(-0.9, -0.4, 0.3, 1), lw=(0, 0, -20), feet=air(0.4, 0.3), air=True), ease="inout",
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="second", motif="feather")]),
    K(0.35, S(lt=(10, 0, 0), lt_p=(0, 1.0, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.9, 0.55, 0.3, 1), rw=(0, 0, 30),
              L=(-0.9, 0.55, 0.3, 1), lw=(0, 0, -30), feet=air(0.4, 0.3), air=True), ease="inout"),
    K(0.35, S(lt=(4, 0, 0), lt_p=(0, 0.5, 0), ut=(2, 0, 0), head=(-6, 0, 0), R=(0.9, -0.4, 0.3, 1), rw=(0, 0, 20),
              L=(-0.9, -0.4, 0.3, 1), lw=(0, 0, -20), feet=air(0.4, 0.3), air=True), ease="inout",
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="accent", motif="feather")]),
    # he touches down with folded wings
    K(0.4, FOLDED, ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=16, dur=0.8, width=2.0, color="main")]),
], notes="Kneeling, gathers the broken bones, warms them at his chest, lifts them to the dawn, bursts into jade-and-gold "
         "flame on spread wings (the change), floats down with two wing-beats.")

KIT = Kit("The Feathered Serpent", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="God Tier, Form: wind and feathers, departure and return.")
