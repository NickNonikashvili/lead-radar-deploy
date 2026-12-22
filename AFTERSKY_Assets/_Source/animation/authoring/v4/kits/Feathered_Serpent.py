"""The Feathered Serpent (God Tier, Form; bare hands): the wind that sweeps the road, the morning star that returns.

He moves like wind and like a snake: the spine undulates, the arms are wings or a serpent's head (hands pressed
together as jaws), he spirals and leaves the ground easily, and every departure is answered by a heavier return.
v5: staged moves, tails, recasts, contact hitstop and sound cues.
  M1   four lashes: the right arm coiled across his chest and cracked out like a feathered tail, a high crescent kick
       (the tail again), a double pirouette on his toes ending in a two-palm gust, and a corkscrew leap from a coil
       with both hands striking upward as the serpent's head.
  Z    Sweeping the Road for the Rain: crouched low, both arms sweep the ground left, then right (an S), the hands
       press together into a serpent's head and shoot forward | recast: The Road Turns Back (steered and yanked
       home) | tail: the coiled head.
  X    Raft of Serpents: wings spread on his toes, a two-turn spiral up into the wind (Depart), onto the woven raft |
       recast: Return (a burst into a star shape in the air) | tail: wings folding.
  C    Bones from the Dead Land: the jade conch raised to his lips, a long note blown leaning far back, both palms
       slammed on the floor as the bones erupt in a ring | recast: Shatter (arms swept up and apart) | tail: conch.
  V    The Pyre by the Eastern Sea: arms crossed in the flames, he rises on opened wings as the morning star |
       recast: The Morning Star Falls (corkscrew down head-first onto both fists) | tail: wings opened low.
  F    The Promised Return: kneeling to the east, he opens his arms to the dawn, spirals up and departs, undulates in
       the sky, and comes back as the colossal serpent (the change): a crash, the jaws opened for the wind-breath,
       a diving bite | tail: the coiled sway.
  Awaken  Dawn of the Fifth Sun: kneeling, he gathers the broken bones in cupped hands, warms them at his chest,
       lifts them to the dawn, bursts into jade-and-gold flame on spread wings (the change) and floats down.
  Extras  X_Departed (the raft loop), FullReturn (plumes flare: unstoppable), Glide (the passive's wings),
       C_RaiseAlly (the held conch raises a fallen ally).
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
    # 2. the tail again: the right knee drawn up, then a high crescent kick, arms thrown out for balance
    Clip([
        K(0.14, S(lt=(4, 26, 0), lt_p=(0, -0.35, 0), ut=(2, 14, 0), head=(-4, -24, 0), R=(0.6, 0.2, 0.4, 0.8),
                  L=(-0.8, 0.1, -0.2, 0.85), feet={"L": (-0.45, -0.3, 0), "R": (0.7, 0.2, 0.8, 10)})),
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
_K = "feathered_serpent/"

# Stage 1 (lock ~1.2 s): crouched low, both arms sweep the ground left then right (the S of the road: the warning),
# the hands press together into a serpent's head at his hip and shoot it forward: a wind serpent slithers 75 studs in
# an S (tier 3), carrying enemies 12 studs along and sweeping away ground zones, traps and clouds.
# Recast (0.7 s): The Road Turns Back - his joined hands weave left, right and yank back to his chest: the serpent
# coils round at the end of its road and sweeps back toward him, pulling whoever it carries 12 studs his way. Skip it
# and they stay carried off (space), with the 20% refund.
Z = Move(
    tap=Clip([
        # crouched low, both arms swept back on his right like a broom of wind
        K(0.2, S(lt=(-26, -34, -8), lt_p=(0, -0.95, 0), ut=(-10, -20, -4), head=(16, 34, 0), R=(0.85, -0.55, 0.45, 1),
                 rw=(0, 0, -30), L=(0.6, -0.6, 0.3, 0.95), lw=(0, 0, -30), feet=wide(1.1)), ease="inout",
          sfx=[_K + "sweep"]),
        # one long sweep along the ground to the left...
        K(0.22, S(lt=(-30, 30, 10), lt_p=(0, -1.0, 0), ut=(-12, 20, 8), head=(18, -30, 0), R=(-0.6, -0.65, -0.45, 1),
                  rw=(0, 0, 30), L=(-0.85, -0.6, 0.2, 1), lw=(0, 0, 30), feet=wide(1.1)), ease="inout",
          fx=[FX("cone", anchor="front", length=14, angle=80, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=5, size=2.0, count=20, dur=0.6, color="main", motif="dust")]),
        # ...and back to the right: the S of the road
        K(0.2, S(lt=(-26, -20, -10), lt_p=(0, -0.9, 0), ut=(-10, -16, -8), head=(16, 24, 0), R=(0.8, -0.6, -0.4, 1),
                 rw=(0, 0, -30), L=(0.5, -0.65, -0.5, 0.95), lw=(0, 0, -30), feet=wide(1.1)), ease="inout",
          fx=[FX("burst", anchor="front", dist=6, size=2.0, count=20, dur=0.6, color="main", motif="leaf")]),
        # the hands press together into the serpent's head at his right hip, trembling
        K(0.14, S(lt=(-14, -26, 0), lt_p=(0, -0.72, 0), ut=(-6, -18, 0), head=(10, 26, 0), R=(0.45, -0.45, 0.05, 0.6),
                  rw=(0, 0, 0), L=(0.65, -0.35, 0.0, 0.6), lw=(0, 0, 0), feet=lunge("L", 1.2)),
          label="gather", hold=0.12, tremble=1.0,
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.3, color="main")]),
        # ...and shoot forward: the wind serpent goes slithering down the road
        K(0.08, S(lt=(-26, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 16, 0), head=(18, -8, 0), R=(-0.05, 0.0, -1, 1),
                  rw=(-30, 0, 0), L=(0.05, -0.05, -1, 1), lw=(30, 0, 0), feet=lunge("L", 1.6)),
          snap=0.22, hitstop=0.12, hit=True, mark="Release", label="release", sfx=[_K + "serpent_hiss"],
          fx=[FX("projectile", anchor="hands", size=4.0, range=75, speed=95, color="main", trail=True),
              FX("hero", shape="serpent", species="serpent", anchor="front", dist=6, size=20, strike=0.4, dur=2.0,
                 color="main", color2="second"),
              FX("burst", anchor="hands", size=2.0, count=22, dur=0.5, color="second", motif="feather"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.14, S(lt=(-22, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 12, 0), head=(14, -6, 0), R=(-0.05, 0.02, -0.95, 0.95),
                  rw=(-30, 0, 0), L=(0.05, -0.03, -0.95, 0.95), lw=(30, 0, 0), feet=lunge("L", 1.55)), ease="out"),
        Cut("The Road Turns Back", window=0.7,
            strike=strike("line", knock="pull", power=8, reach=75, width=10),
            notes="His joined hands weave left, right and yank back to his chest: the serpent coils round at the end "
                  "of its road and sweeps back toward him, pulling whoever it carries 12 studs his way."),
        # he steers it: the joined hands weave left, right, the body swaying after them
        K(0.2, tweak(HEAD, lt=(-16, 26, 12), ut=(-6, 10, 10), R=(-0.45, 0.1, -0.9, 0.9), L=(-0.35, 0.0, -0.9, 0.9)),
          ease="inout",
          fx=[FX("burst", anchor="front", dist=25, size=2.6, count=20, dur=1.0, color="main", motif="dust")]),
        K(0.2, tweak(HEAD, lt=(-16, -10, -12), ut=(-6, -14, -10), R=(0.4, 0.1, -0.9, 0.9), L=(0.5, 0.0, -0.9, 0.9)),
          ease="inout",
          fx=[FX("burst", anchor="front", dist=45, size=2.6, count=20, dur=1.0, color="second", motif="leaf")]),
        # ...and yanks the joined hands back to his chest: the serpent turns and comes home along the road
        K(0.1, S(lt=(6, 0, 0), lt_p=(0, -0.6, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(-0.15, 0.05, -0.45, 0.45),
                 rw=(-20, 0, 0), L=(0.15, 0.0, -0.45, 0.45), lw=(20, 0, 0), feet=lunge("L", 1.0)),
          snap=0.15, hitstop=0.1, hit=True, sfx=[_K + "road_turns"],
          fx=[FX("tether", anchor="hands", dist=40, width=1.2, dur=0.6, color="main"),
              FX("cone", anchor="front", length=40, angle=20, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=20, size=3.0, count=26, dur=1.0, color="main", motif="feather")]),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.6, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(-0.15, 0.05, -0.5, 0.5),
                  rw=(-20, 0, 0), L=(0.15, 0.0, -0.5, 0.5), lw=(20, 0, 0), feet=lunge("L", 1.0)), hold=0.08),
        Tail("The serpent's head held low and coiled, swaying as the road settles."),
        K(0.3, tweak(HEAD, lt=(-12, 8, 4), lt_p=(0, -0.65, 0)), ease="inout", hold=0.45, tremble=0.4,
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=24, dur=1.6, color="main", motif="leaf")]),
    ], notes="Sweeps the ground left-right in an S, presses his hands into a serpent's head and sends it (stage 1); "
             "recast: The Road Turns Back, steered and yanked home; tail: the coiled head."),
    strike=strike("line", knock="back", power=9, reach=75, width=10),
    # hold: a sustained 40-stud gale cone that pushes 4 studs every 0.5 s (no damage)
    release_strike=strike("cone", knock="back", power=4, reach=40, angle=40, damage=False),
    hold_fx=[FX("cone", anchor="front", length=40, angle=60, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=1.2, count=8, dur=0.4, loop=True, color="main", motif="feather")],
)

# =========================================================================================== X: Raft of Serpents
# Stage 1 (lock ~1.05 s): wings spread on his toes (the feathers gather: the warning), a two-turn spiral up into the
# wind - he Departs (i-frames from here; the departing whirl only pushes enemies within 8 studs, no damage) - and
# drops onto the woven raft of serpents. He stays Departed up to 6 s (X_Departed loop, 1.8x sprint, steered).
# Recast: Return - a burst into a star shape in the air: a 15-stud gust (tier 3) launching 8 studs, the combo starter,
# powering his next move with Return power (+10% per second gone).
X = Move(
    tap=Clip([
        # wings spread, up on his toes, head thrown back
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(1, 0.3, 0.3, 1), rw=(0, 0, 30),
                  L=(-1, 0.3, 0.3, 1), lw=(0, 0, -30), feet=tiptoe(0.5)), ease="inout", label="gather", hold=0.1,
          tremble=1.0,
          fx=[FX("burst", anchor="root", size=2.4, count=24, dur=0.8, color="main", motif="feather")]),
        # a two-turn spiral up into the wind: he unravels into feathers
        K(0.36, S(lt=(4, 0, 0), lt_p=(0, 1.6, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.1, 1, 0.1, 1), rw=(0, 0, 0),
                  L=(-0.1, 1, 0.1, 1), lw=(0, 0, 0), feet=air(0.2, 0.3), legs=DIVE_AIR, air=True), spin=720,
          ease="inout", mark=["VFX_Depart", "IFrameStart"], label="release", hit=(-0.1, 0.02), tier="Light",
          sfx=[_K + "depart"],
          fx=[FX("cyclone", anchor="root", radius=8, height=14, dur=0.8, color="main", delay=-0.3),
              FX("burst", anchor="root", size=3.0, count=36, dur=1.0, color="second", motif="feather")]),
        # riding the woven raft: a low surfer's crouch, side-on, arms out for balance
        K(0.22, S(lt=(-10, 42, 0), lt_p=(0, -0.7, 0), ut=(-4, -12, 0), head=(6, -30, 0), R=(0.8, 0.4, -0.45, 1),
                  rw=(0, 0, -20), L=(-0.75, 0.45, 0.45, 1), lw=(0, 0, 20),
                  feet={"R": (0.4, -0.85, 0, 0, 42), "L": (-0.4, 0.85, 0, 0, 42)}), ease="in", hold=0.1,
          sfx=[_K + "wind_loop"],
          fx=[FX("summon", anchor="feet", dist=0, count=3, size=3, dur=1.4, color="main"),
              FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=4, color="main")]),
        Cut("Return", window=1.5, reoffer=6.0,
            strike=strike("circle", knock="up", power=10, radius=15, at="VFX_Return"),
            notes="Return wherever he is: a burst into a star shape in the air, a 15-stud gust (tier 3) launching "
                  "8 studs, and his next move gains Return power (+10% damage and +5% area per second gone)."),
        # the raft rears up under him...
        K(0.14, S(lt=(-14, 38, -6), lt_p=(0, -0.8, 0), ut=(-6, -10, 0), head=(8, -28, 0), R=(0.85, 0.3, -0.4, 1),
                  rw=(0, 0, -20), L=(-0.7, 0.55, 0.4, 1), lw=(0, 0, 20),
                  feet={"R": (0.4, -0.85, 0, 0, 42), "L": (-0.4, 0.85, 0, 0, 42)}), ease="inout", tremble=0.6,
          hold=0.04),
        # ...the Return: a burst into a star shape in the air, a horn-rush of wind round him
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.95, 0.5, 0, 1), rw=(0, 0, 40),
                  L=(-0.95, 0.5, 0, 1), lw=(0, 0, -40), feet=air(0.6, 0.3), legs=STAR_AIR, air=True),
          snap=0.15, hitstop=0.16, hit=True, payoff=True, mark=["VFX_Return", "IFrameEnd"], sfx=[_K + "return_gust"],
          fx=[FX("ring", anchor="feet", radius=15, dur=0.6, width=2.6, count=2, color="main"),
              FX("burst", anchor="root", size=4.0, count=44, dur=1.0, color="second", motif="feather"),
              FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="accent", motif="spark"),
              FX("flash", intensity=0.3, dur=0.12, color="accent"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # down, wings folding
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -0.95, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.8, -0.3, 0.4, 0.95),
                  rw=(20, 0, 0), L=(-0.8, -0.3, 0.4, 0.95), lw=(20, 0, 0), feet=wide(1.0)), ease="in", mark="Land"),
        Tail("He straightens with his wings folding back along his body."),
        K(0.35, FOLDED, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="main", motif="feather")]),
    ], notes="Wings spread, a two-turn spiral up into the wind (Depart), onto the raft (stage 1); recast: Return, the "
             "star burst (launch, Return power); tail: wings folding."),
    # the departing whirl only pushes (no damage); the Return gust is the hit
    strike=strike("circle", knock="back", power=3, radius=8, damage=False),
    hold_fx=[FX("cyclone", anchor="root", radius=6, height=10, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.4, count=10, dur=0.4, loop=True, color="second", motif="feather")],
)

# =========================================================================================== C: Bones from the Dead Land
CONCH = dict(R=(-0.25, 0.3, -0.6, 0.48), rw=(0, 0, 40), L=(0.25, 0.3, -0.6, 0.48), lw=(0, 0, -40))

# Stage 1 (lock ~1.2 s): the jade conch lifted to his lips and a long note blown leaning far back (0.5 s before the
# ring: the warning), then both palms slammed on the floor: a ring of ancient bones erupts in a 25-stud circle within
# 50 studs (tier 4, launch 8). The bones stand as a ring.
# Recast (0.8 s): Shatter - he rises sweeping both arms up and apart: the whole ring cracks into shards at once (tier
# 2 inside), carpeting the circle with shards that trip for 4 s. Skip it and the ring stands as bone walls.
C = Move(
    tap=Clip([
        # the jade conch lifted to his lips in both hands
        K(0.22, S(lt=(0, 0, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), head=(-4, 0, 0), feet=stand(0.6), **CONCH),
          ease="inout", sfx=[SFX(_K + "conch", delay=0.1)],
          fx=[FX("charge", anchor="hands", size=1.8, dur=0.3, color="main")]),
        # a long, deep note blown leaning far back
        K(0.3, S(lt=(18, 0, 0), lt_p=(0, -0.45, 0), ut=(16, 0, 0), head=(-24, 0, 0), feet=lunge("R", 0.9), **CONCH),
          ease="inout", label="gather", hold=0.2, tremble=1.6,
          fx=[FX("ring", anchor="head", radius=10, dur=0.6, width=1.0, count=3, air=True, color="second"),
              FX("burst", anchor="head", size=2.0, count=16, dur=0.6, color="main", motif="note")]),
        # down on one knee, both palms slammed on the floor: the bones erupt in a ring
        K(0.12, S(lt=(-32, 0, 0), lt_p=(0, -1.45, 0), ut=(-18, 0, 0), head=(14, 0, 0), R=(0.25, -0.85, -0.55, 1),
                  rw=(60, 0, 0), L=(-0.25, -0.85, -0.55, 1), lw=(60, 0, 0), feet=kneel("R")),
          ease="in", hitstop=0.16, hit=True, label="release", sfx=[_K + "bones_erupt"],
          fx=[FX("spikes", anchor="front", dist=25, pattern="ring", length=25, count=10, height=10, dur=1.6,
                 color="core"),
              FX("ring", anchor="front", dist=25, radius=25, dur=0.8, width=2.4, color="main"),
              FX("debris", anchor="front", dist=25, count=20, size=2.0, dur=1.4),
              FX("cracks", anchor="front", dist=25, radius=25, dur=1.8, color="second"),
              FX("shake", intensity=0.6, dur=0.4)]),
        K(0.2, S(lt=(-28, 0, 0), lt_p=(0, -1.4, 0), ut=(-14, 0, 0), head=(4, 0, 0), R=(0.25, -0.82, -0.5, 1),
                 rw=(60, 0, 0), L=(-0.25, -0.82, -0.5, 1), lw=(60, 0, 0), feet=kneel("R")), hold=0.12, tremble=0.6),
        Cut("Shatter", window=0.8,
            strike=strike("circle", knock="none", power=4, radius=25, centre=25),
            notes="He rises sweeping both arms up and apart: the whole ring cracks into shards at once (tier 2 inside "
                  "the circle) and the shards trip anyone who steps on them for 4 s. Skip it and the bones stand as a "
                  "ring of walls."),
        # he rises sweeping both arms up and apart: the bones crack into glittering shards
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.8, 0.8, -0.1, 1),
                  rw=(0, 0, 30), L=(-0.8, 0.8, -0.1, 1), lw=(0, 0, -30), feet=wide(0.9)), snap=0.15, hitstop=0.08,
          hit=True, sfx=[_K + "shatter"],
          fx=[FX("burst", anchor="front", dist=25, size=5.0, count=44, dur=1.6, color="core", motif="shard"),
              FX("burst", anchor="front", dist=25, size=3.0, count=20, dur=1.4, color="accent", motif="glyph"),
              FX("zone", anchor="front", dist=25, radius=25, dur=4.0, color="core")]),
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.32, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.78, 0.7, -0.1, 1),
                  rw=(0, 0, 30), L=(-0.78, 0.7, -0.1, 1), lw=(0, 0, -30), feet=wide(0.9)), hold=0.1),
        Tail("The conch held at his chest, looking over the broken field."),
        K(0.4, S(lt=(2, 8, 0), lt_p=(0, -0.35, 0), ut=(4, 6, 0), head=(-6, -10, 0), R=(-0.3, -0.05, -0.55, 0.45),
                 rw=(0, 0, 30), L=(0.25, -0.15, -0.5, 0.45), lw=(0, 0, -30), feet=stand(0.7)), ease="inout",
          hold=0.5,
          fx=[FX("zone", anchor="front", dist=25, radius=25, dur=2.0, runes=True, color="main")]),
    ], notes="The conch to his lips, a long note leaning back, palms slammed down as the bones erupt (stage 1); "
             "recast: Shatter, arms swept up and apart, the ring cracks into shards; tail: the conch at his chest."),
    strike=strike("circle", knock="up", power=10, radius=25, centre=25),
    # hold: the bones gathered: a fallen ally rises, or a 20-stud wall of bones stands 5 s (no damage)
    release_strike=strike("circle", knock="none", power=0, radius=20, centre=25, damage=False),
    hold_fx=[FX("ring", anchor="head", radius=8, dur=0.4, width=0.8, loop=True, air=True, color="second"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="note")],
)

# =========================================================================================== V: The Pyre by the Eastern Sea
# Stage 1 (lock ~1.35 s): arms crossed, head bowed, the pyre flares under him (the bright-feathered ash-birds peck
# everyone within 15 studs, tier 2), and he rises 50 studs on opened wings as the morning star, hanging at the top.
# Recast (1.5 s): The Morning Star Falls - he picks his point within 90 studs (the 1 s gold marker), corkscrews down
# head-first and lands on both fists: a 30-stud blast (tier 5) with his Return power. Left alone, he falls when the
# window closes, straight down onto the pyre.
V = Move(
    tap=Clip([
        # arms crossed over his chest, head bowed, standing in the turquoise-and-gold fire; the ash-birds peck
        K(0.28, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), head=(-26, 0, 0), R=(-0.6, 0.15, -0.4, 0.5),
                  L=(0.6, 0.15, -0.4, 0.5), feet=stand(0.5)), ease="inout", label="gather", hold=0.4, tremble=1.0,
          hit=(0.1, 0.4), tier="Light", sfx=[_K + "pyre", SFX(_K + "ash_birds", delay=0.1)],
          fx=[FX("pillar", anchor="feet", radius=5, height=40, dur=1.0, color="main"),
              FX("aura", anchor="root", size=2.2, dur=1.4, color="main"),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.4, color="second", motif="feather")]),
        # he rises slowly on opened wings, arched back: the morning star climbing
        K(0.5, S(lt=(16, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-26, 0, 0), R=(1, 0.45, 0.25, 1),
                 rw=(0, 0, 30), L=(-1, 0.45, 0.25, 1), lw=(0, 0, -30), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", mark=["VFX_Rise@-0.5", "IFrameStart@-0.5"], label="release",
          fx=[FX("flash", intensity=0.4, dur=0.2, color="core", delay=-0.5),
              FX("burst", anchor="root", size=4.0, count=34, dur=1.2, color="accent", motif="star"),
              FX("trail", anchor="root", dur=0.7, width=3.0, afterimages=3, color="second", delay=-0.4)]),
        K(0.14, S(lt=(20, 0, 0), lt_p=(0, 3.8, 0), ut=(16, 0, 0), head=(-30, 0, 0), R=(1, 0.6, 0.3, 1),
                  rw=(0, 0, 30), L=(-1, 0.6, 0.3, 1), lw=(0, 0, -30), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="out", mark="VFX_Top",
          fx=[FX("burst", anchor="root", size=5.0, count=24, dur=1.2, color="core", motif="star")]),
        Cut("The Morning Star Falls", window=1.5, reoffer=4.0,
            strike=strike("circle", knock="back", power=12, radius=30, at="Impact"),
            motion=dash("VFX_Dive", "Impact", 60),
            notes="He picks a point within 90 studs (the 1 s gold marker), corkscrews down head-first and lands on "
                  "both fists: a 30-stud blast (tier 5, knockback 20) with his Return power."),
        # at the top he tucks his wings back and points his head at the mark: the gold marker lights below
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, 3.6, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.6, 0.5, 0.6, 1),
                 rw=(0, 0, 30), L=(-0.6, 0.5, 0.6, 1), lw=(0, 0, -30), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", hold=0.2, tremble=1.2, mark=["VFX_Marker@-0.25", "VFX_Dive"],
          sfx=[SFX(_K + "star_call", delay=-0.25)],
          fx=[FX("ring", anchor="front", dist=30, radius=30, dur=1.0, width=1.6, color="accent", delay=-0.25)]),
        # he corkscrews down head-first, a comet
        K(0.42, S(lt=(-55, 0, 0), lt_p=(0, 2.0, 0), ut=(-14, 0, 0), head=(26, 0, 0), R=(0.15, -0.3, -0.95, 1),
                  L=(-0.15, -0.3, -0.95, 1), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True), spin=720, ease="in",
          fx=[FX("trail", anchor="root", dur=0.6, width=4.0, afterimages=5, color="second"),
              FX("burst", anchor="root", size=2.6, count=20, dur=0.6, color="accent", motif="ember", delay=-0.2)]),
        # both fists into the ground: a 30-stud blast
        K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -1.45, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.3, -0.85, -0.45, 1),
                  L=(-0.3, -0.85, -0.45, 1), feet=squat(1.1)),
          ease="in", hitstop=0.22, hit=True, payoff=True, mark=["Impact", "IFrameEnd"], sfx=[_K + "comet"],
          fx=[FX("ring", anchor="feet", radius=30, dur=0.9, width=3.6, count=2, color="main"),
              FX("pillar", anchor="feet", radius=10, height=80, dur=0.8, color="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.2, color="second", motif="ember"),
              FX("cracks", anchor="feet", radius=30, dur=2.0, color="main"),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=0.9, dur=0.6)]),
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.4, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.3, -0.82, -0.42, 1),
                  L=(-0.3, -0.82, -0.42, 1), feet=squat(1.1)), hold=0.12),
        Tail("Still crouched, he opens his arms low like spread wings while the ash-birds settle."),
        K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -1.2, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.95, -0.35, 0.3, 1),
                 rw=(0, 0, 30), L=(-0.95, -0.35, 0.3, 1), lw=(0, 0, -30), feet=squat(1.1)), ease="inout",
          hold=0.55, tremble=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="main", motif="feather")]),
    ], notes="Arms crossed in the pyre (the ash-birds peck), rises on open wings as the morning star (stage 1); recast: "
             "The Morning Star Falls, the corkscrew comet onto his mark; tail: wings opened low."),
    strike=strike("circle", knock="none", power=2, radius=15),
    motion=rise("VFX_Rise", "VFX_Top", 50, hold=1.5),
    hold_fx=[FX("pillar", anchor="feet", radius=4, height=30, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: The Promised Return
# Committed under super armour: kneeling to the east as dawn floods 120 studs (the 1.5 s windup), he opens his arms,
# spirals up and Departs (i-frames), swims the sky, and comes back as the colossal plumed serpent (the change): the
# arrival marker tolls 1.2 s before the 40-stud crash (Ultimate, Payoff: his Return power). Then the wind-breath and a
# diving bite. Tail: the coiled sway of the serpent.
F = Move(
    tap=Clip([
        # kneeling toward the east, both hands held out low and open, cupped to catch the first light: dawn floods
        # 120 studs of sky
        K(0.5, S(lt=(-8, 0, 0), lt_p=(0, -1.55, 0), ut=(-6, 0, 0), head=(-22, 0, 0), R=(0.3, -0.35, -0.75, 0.72),
                 rw=(0, 0, 40), L=(-0.3, -0.35, -0.75, 0.72), lw=(0, 0, -40), feet=kneel("L")), ease="inout",
          label="gather", hold=0.45, tremble=0.8, mark="SuperArmorStart@-0.5", sfx=[SFX(_K + "dawn", delay=-0.5)],
          fx=[FX("field", anchor="feet", radius=120, dur=7.0, color="second", delay=-0.5),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="accent"),
              FX("ring", anchor="feet", radius=120, dur=1.4, width=3.0, color="accent")]),
        # he opens his arms to the dawn and rises
        K(0.5, S(lt=(14, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(-28, 0, 0), R=(0.8, 0.7, 0.0, 1), rw=(0, 0, 30),
                 L=(-0.8, 0.7, 0.0, 1), lw=(0, 0, -30), feet=tiptoe(0.55)), ease="inout", hold=0.05, label="release",
          fx=[FX("flash", intensity=0.35, dur=0.25, color="accent")]),
        # departs: a spiral up into the wind
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, 3.4, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.1, 1, 0.1, 1), L=(-0.1, 1, 0.1, 1),
                 feet=air(0.2, 0.3), legs=DIVE_AIR, air=True), spin=720, ease="inout",
          mark=["Teleport", "IFrameStart", "VFX_Depart"], sfx=[_K + "depart"],
          fx=[FX("cyclone", anchor="root", radius=10, height=16, dur=1.0, color="main", delay=-0.35),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.2, color="main", motif="feather")]),
        # gone into the sky: the body undulates like a serpent swimming the wind; the arrival marker tolls
        K(0.35, S(lt=(-10, 0, 22), lt_p=(0, 3.6, 0), ut=(-4, 0, -26), head=(6, 0, 10), R=(0.9, 0.0, 0.3, 1),
                  rw=(0, 0, 30), L=(-0.9, 0.5, 0.3, 1), lw=(0, 0, -30), feet=air(0.3, 0.4), legs=DIVE_AIR, air=True),
          ease="inout", sfx=[SFX(_K + "arrival_toll", delay=0.05)],
          fx=[FX("ring", anchor="feet", radius=40, dur=1.2, width=2.0, color="accent", delay=0.05)]),
        K(0.35, S(lt=(-10, 0, -22), lt_p=(0, 3.5, 0), ut=(-4, 0, 26), head=(6, 0, -10), R=(0.9, 0.5, 0.3, 1),
                  rw=(0, 0, 30), L=(-0.9, 0.0, 0.3, 1), lw=(0, 0, -30), feet=air(0.3, 0.4), legs=DIVE_AIR, air=True),
          ease="inout", hold=0.1),
        # the Return: down as the colossal plumed serpent (the change), crashing in a 40-stud ring
        K(0.3, S(lt=(-44, 0, 0), lt_p=(0, 2.2, 0), ut=(-14, 0, 0), head=(24, 0, 0), R=(0.4, -0.55, 0.7, 1), rw=(30, 0, 0),
                 L=(-0.4, -0.55, 0.7, 1), lw=(30, 0, 0), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True), ease="in",
          fx=[FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=150, strike=0.32, dur=5.5,
                 color="main", color2="accent"),
              FX("trail", anchor="root", dur=0.5, width=5.0, afterimages=5, color="main")]),
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -1.45, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.3, -0.85, -0.45, 1),
                  rw=(60, 0, 0), L=(-0.3, -0.85, -0.45, 1), lw=(60, 0, 0), feet=squat(1.1)),
          ease="in", hitstop=0.32, hit=True, payoff=True,
          mark=["ModelSwap", "Impact", "IFrameEnd", "VFX_Ultimate"], sfx=[_K + "serpent_roar"],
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
          snap=0.15, hitstop=0.16, hit=True, sfx=[_K + "wind_breath"],
          fx=[FX("cone", anchor="front", length=40, angle=55, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=20, size=4.0, count=36, dur=1.0, color="main", motif="feather"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # a diving bite: the jaws snap shut as he lunges
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-12, 0, 0), head=(20, 0, 0), R=(-0.02, -0.15, -1, 1),
                 rw=(-20, 0, 0), L=(0.02, -0.2, -1, 1), lw=(20, 0, 0), feet=lunge("L", 1.8)),
          ease="in", hitstop=0.2, hit=True, mark="SuperArmorEnd@+0.3",
          fx=[FX("pillar", anchor="front", dist=12, radius=8, height=80, sky=True, dur=0.7, color="main"),
              FX("burst", anchor="front", dist=12, size=4.0, count=30, dur=0.9, color="accent", motif="shard")]),
        K(0.14, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(-0.02, -0.12, -0.95, 0.95),
                  rw=(-20, 0, 0), L=(0.02, -0.17, -0.95, 0.95), lw=(20, 0, 0), feet=lunge("L", 1.75)), hold=0.2),
        Tail("The coiled sway of the plumed serpent, held."),
        K(0.4, tweak(HEAD, lt=(-12, -8, -10), ut=(-6, 8, 10), lt_p=(0, -0.7, 0)), ease="inout", hold=0.3),
        K(0.4, tweak(HEAD, lt=(-12, 8, 10), ut=(-6, -8, -10), lt_p=(0, -0.65, 0)), ease="inout", hold=0.3,
          fx=[FX("aura", anchor="root", size=2.4, dur=2.0, color="main")]),
    ], notes="Kneels to the dawn, opens his arms, spirals up and departs, swims the sky, returns as the colossal "
             "serpent (the change, the toll 1.2 s ahead), breathes wind, bites; tail: the coiled sway."),
    strike=strike("circle", knock="back", power=6, at="VFX_Ultimate", radius=40),
    motion=teleport("Teleport", 40),
    # hold: Return at once without departing (the form lasts 15 s)
    release_motion=False,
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
      tremble=1.0, sfx=[_K + "raise_ally"],
      fx=[FX("charge", anchor="hands", size=3.0, dur=1.0, color="accent"),
          FX("burst", anchor="hands", size=1.2, count=10, dur=1.2, color="second", motif="glyph")]),
    # he rises lifting them overhead to the dawn
    K(0.8, S(lt=(14, 0, 0), lt_p=(0, 0.0, 0), ut=(14, 0, 0), head=(-30, 0, 0), R=(-0.1, 1, -0.15, 0.95), rw=(20, 0, 0),
             L=(0.1, 1, -0.15, 0.95), lw=(20, 0, 0), feet=tiptoe(0.5)), ease="inout", hold=0.35, tremble=1.4,
      mark="VFX_Windup", sfx=[_K + "dawn"],
      fx=[FX("hero", shape="orb", species="sun", anchor="feet", dist=0, size=24, strike=0.6, dur=4.5,
             color="accent", color2="main"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="accent"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="accent")]),
    # the change: he bursts into jade-and-gold flame, wings flung open, lifted into the air
    K(0.16, S(lt=(18, 0, 0), lt_p=(0, 1.8, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(1, 0.5, 0.2, 1), rw=(0, 0, 40),
              L=(-1, 0.5, 0.2, 1), lw=(0, 0, -40), feet=air(0.5, 0.3), legs=STAR_AIR, air=True),
      snap=0.15, mark=["ModelSwap", "VFX_Awaken"], sfx=[_K + "full_return"],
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


# =========================================================================================== v5 extras
# Signature, The Return: Departed as jade wind (X, up to 6 s): riding the woven raft of serpents side-on, swaying with
# the gusts (loop). The feathers streaming off him are the tell of where he is.
RAFT = S(lt=(-10, 42, 0), lt_p=(0, -0.7, 0), ut=(-4, -12, 0), head=(6, -30, 0), R=(0.8, 0.4, -0.45, 1),
         rw=(0, 0, -20), L=(-0.75, 0.45, 0.45, 1), lw=(0, 0, 20),
         feet={"R": (0.4, -0.85, 0, 0, 42), "L": (-0.4, 0.85, 0, 0, 42)})
X_DEPARTED = Extra("Departed", Clip([
    K(0, RAFT),
    K(0.45, tweak(RAFT, lt=(-14, 38, -8), lt_p=(0, -0.8, 0), ut=(-6, -10, 4), R=(0.85, 0.3, -0.4, 1),
                  L=(-0.7, 0.55, 0.4, 1)), ease="inout", sfx=[_K + "wind_loop"]),
    K(0.45, RAFT, ease="inout"),
], loop=True, notes="X Departed (loop): riding the woven raft of serpents side-on, swaying with the gusts; feathers "
                    "stream off him (where he is)."), role="loop", key="X")

# Signature: a full 6 s Return (3 s at dawn and dusk) makes his next move unstoppable - the plumes flare out from his
# shoulders and fold back (upper body, over walking), with a bright horn of wind.
FULL_RETURN = Extra("FullReturn", Clip([
    K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.95, 0.4, 0.3, 1), rw=(0, 0, 30),
              L=(-0.95, 0.4, 0.3, 1), lw=(0, 0, -30), feet=stand(0.6)), snap=0.12, sfx=[_K + "full_return"],
      fx=[FX("burst", anchor="root", size=3.0, count=30, dur=0.8, color="accent", motif="feather"),
          FX("ring", anchor="root", radius=6, dur=0.5, width=1.0, air=True, color="accent")]),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.9, 0.45, 0.3, 1), rw=(0, 0, 30),
             L=(-0.9, 0.45, 0.3, 1), lw=(0, 0, -30), feet=stand(0.6)), ease="inout", hold=0.15),
    K(0.3, FOLDED, ease="inout"),
], mask="upper", end_rest=False, notes="FullReturn (upper body): the plumes flare out from his shoulders and fold back: "
                                       "his next move is unstoppable."), role="overlay")

# Passive, The Morning Star: he glides on feathered wings by holding jump in the air (loop).
GLIDE = Extra("Glide", Clip([
    K(0, S(lt=(-24, 0, 0), lt_p=(0, 1.2, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(1, 0.2, 0.2, 1), rw=(0, 0, 30),
           L=(-1, 0.2, 0.2, 1), lw=(0, 0, -30), feet=air(0.3, 0.2), legs=DIVE_AIR, air=True)),
    K(0.5, S(lt=(-22, 0, 4), lt_p=(0, 1.15, 0), ut=(-6, 0, 4), head=(12, 0, 0), R=(1, 0.3, 0.25, 1), rw=(0, 0, 34),
             L=(-1, 0.1, 0.2, 1), lw=(0, 0, -26), feet=air(0.3, 0.2), legs=DIVE_AIR, air=True), ease="inout",
      sfx=[_K + "glide"],
      fx=[FX("trail", anchor="root", dur=0.5, width=2.0, afterimages=0, color="main")]),
    K(0.5, S(lt=(-24, 0, 0), lt_p=(0, 1.2, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(1, 0.2, 0.2, 1), rw=(0, 0, 30),
             L=(-1, 0.2, 0.2, 1), lw=(0, 0, -30), feet=air(0.3, 0.2), legs=DIVE_AIR, air=True), ease="inout"),
], loop=True, notes="Glide (passive, loop): holding jump in the air he glides on wide feathered wings, tilting."),
    role="passive")

# C outcome, held: Bones from the Dead Land raises a fallen ally. Kneeling, he lifts the gathered bones in cupped hands
# toward where they fell, and they rise at 30% health.
C_RAISE = Extra("RaiseAlly", Clip([
    K(0.3, S(lt=(-26, 0, 0), lt_p=(0, -1.5, 0), ut=(-16, 0, 0), head=(-10, 0, 0), R=(-0.1, -0.7, -0.65, 0.9),
             rw=(40, 0, 0), L=(0.1, -0.7, -0.65, 0.9), lw=(40, 0, 0), feet=kneel("R")), ease="inout", hold=0.2,
      sfx=[_K + "raise_ally"],
      fx=[FX("burst", anchor="hands", size=1.4, count=14, dur=1.0, color="core", motif="shard")]),
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -1.35, 0), ut=(6, 0, 0), head=(-20, 0, 0), R=(-0.12, 0.25, -0.9, 0.95),
             rw=(20, 0, 0), L=(0.12, 0.25, -0.9, 0.95), lw=(20, 0, 0), feet=kneel("R")), ease="inout", hold=0.3,
      tremble=1.0,
      fx=[FX("pillar", anchor="front", dist=10, radius=4, height=40, dur=1.4, color="accent"),
          FX("lift", anchor="front", dist=10, radius=6, count=20, dur=1.4, color="core")]),
    K(0.35, FOLDED, ease="inout", hold=0.2),
], notes="C outcome (held): kneeling, he lifts the gathered bones in cupped hands toward where an ally fell; they rise "
         "in a column of jade light at 30% health."), role="outcome", key="C")

KIT = Kit("The Feathered Serpent", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[X_DEPARTED, FULL_RETURN, GLIDE, C_RAISE],
          notes="God Tier, Form: wind and feathers, departure and return. v5: Z with The Road Turns Back, X with the "
                "Return recast, C with Shatter, V with The Morning Star Falls.")
