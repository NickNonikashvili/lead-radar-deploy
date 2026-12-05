"""King Arthur (Fable Valor, Excalibur in the right hand, the left hand free): the once and future king.

Noble and ceremonial: upright carriage, chin up, the sword used for salutes, knighting taps and oaths as much as for
cuts, and every blow finished in a held, regal pose. Every clip is its own scene from the legend:
  M1   a forehand flat cut on a step, a backhand diagonal from over the left shoulder, a fencer's lunge-thrust with the
       free arm raised behind, and a two-handed crosscut from overhead on a hop.
  Z    Rightwise King Born: a javelin wind-up, Excalibur hurled into the earth, he flies after it, lands straining at
       the hilt like the barons who failed, rips it free in a rising cut and holds it up to proclaim himself king.
  X    Kneel, Rise a Knight: the blade raised flat overhead (the tell), laid on the left shoulder, swung over and laid on
       the right, then the point planted and both hands on the pommel.
  C    The Grail Comes to Camelot: kneeling in prayer on the planted sword, his head snaps up at the thunderclap, he
       rises reaching into the sunbeam and turns slowly after the Grail round the rim, then raises the sword in both
       hands.
  V    The Table with No Head: a leap and the sword driven point-first into the floor, the hunting horn to his lips,
       the sword up as a signal, swept down at the centre (the knights strike inward), then held crosswise overhead as
       the blades cross.
  F    Thrice Brandished Above the Mere: he hurls Excalibur at the sky, kneels to the lake as the samite arm rises, and
       conducts its three strokes with his whole body - left, right, a leap and the overhead - then draws it under.
  Awaken  Rex Quondam: asleep on the barge to Avalon with his hands on the hilt; he wakes, sits up, rises through a
       kneel, lifts the sword to the sky (the change), sweeps his cloak round in a full turn and levels the blade.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- lying on his back (Avalon) and sitting up from it: the only reused leg sets --------------------------------
LYING = {"RightUpperLeg": (8, 0, 5), "RightLowerLeg": (-4, 0, 0), "RightFoot": (24, 0, 0),
         "LeftUpperLeg": (8, 0, -5), "LeftLowerLeg": (-4, 0, 0), "LeftFoot": (24, 0, 0)}
SIT_UP = {"RightUpperLeg": (80, 0, 6), "RightLowerLeg": (-28, 0, 0), "RightFoot": (14, 0, 0),
          "LeftUpperLeg": (84, 0, -6), "LeftLowerLeg": (-10, 0, 0), "LeftFoot": (14, 0, 0)}

# =========================================================================================== M1: four Excalibur cuts
M1 = [
    # 1. forehand flat cut, right to left at chest height, stepping in on the right foot
    Clip([
        K(0.14, S(lt=(2, -30, 0), lt_p=(0, -0.4, 0), ut=(4, -20, 0), R=(0.8, 0.3, 0.3, 0.8), aim=(0.55, 0.3, 0.8),
                  L=(-0.5, -0.3, -0.6, 0.8), feet=stand(0.7))),
        K(0.09, S(lt=(-12, 34, 0), lt_p=(0, -0.65, 0), ut=(-4, 24, 0), R=(-0.6, 0.0, -0.75, 0.95),
                  aim=(-0.95, 0.05, -0.3), L=(-0.7, -0.4, 0.4, 0.8), feet=lunge("R", 1.3)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=4, spin=1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="accent", motif="smoke")]),
        K(0.16, S(lt=(-8, 30, 0), lt_p=(0, -0.55, 0), ut=(-2, 20, 0), R=(-0.7, -0.15, -0.6, 0.9),
                  aim=(-0.9, -0.1, -0.35), L=(-0.7, -0.4, 0.35, 0.8), feet=lunge("R", 1.25)), hold=0.08),
    ], notes="Forehand flat cut on a step of the right foot."),
    # 2. backhand diagonal: from over the left shoulder down to low right, turning the hips to the right
    Clip([
        K(0.13, S(lt=(6, 30, 0), lt_p=(0, -0.35, 0), ut=(8, 20, 0), R=(-0.55, 0.7, 0.25, 0.75), aim=(-0.3, 0.55, 0.8),
                  L=(-0.6, -0.5, -0.3, 0.8), feet=lunge("L", 0.9))),
        K(0.09, S(lt=(-18, -34, 0), lt_p=(0, -0.75, 0), ut=(-8, -22, 0), R=(0.75, -0.55, -0.35, 0.95),
                  aim=(0.55, -0.35, -0.75), L=(-0.85, 0.1, 0.1, 0.85), feet=lunge("L", 1.4)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=-50, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="accent", motif="smoke")]),
        K(0.16, S(lt=(-12, -28, 0), lt_p=(0, -0.65, 0), ut=(-4, -18, 0), R=(0.7, -0.65, -0.2, 0.9),
                  aim=(0.5, -0.5, -0.65), L=(-0.85, 0.0, 0.1, 0.85), feet=lunge("L", 1.35)), hold=0.08),
    ], notes="Backhand diagonal from over the left shoulder to low right."),
    # 3. the fencer's lunge: free arm raised behind, a long low thrust
    Clip([
        K(0.13, S(lt=(4, -40, 0), lt_p=(0, -0.45, 0), ut=(4, -30, 0), head=(0, 40, 0), R=(0.55, -0.1, -0.5, 0.6),
                  aim=(0.1, 0.1, -1), L=(-0.7, 0.55, 0.35, 0.9), feet=stand(0.8))),
        K(0.09, S(lt=(-30, -20, 0), lt_p=(0, -1.0, 0), ut=(-8, -10, 0), head=(18, 20, 0), R=(0.1, -0.05, -1, 0.95),
                  aim=(-0.05, 0.12, -1), L=(-0.65, 0.6, 0.5, 0.92), feet=lunge("R", 1.85)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("beam", anchor="tip", length=12, width=1.2, dur=0.2, color="main"),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.35, color="accent", motif="spark")]),
        K(0.16, S(lt=(-22, -18, 0), lt_p=(0, -0.9, 0), ut=(-6, -8, 0), head=(12, 18, 0), R=(0.15, -0.1, -0.95, 0.9),
                  aim=(0.0, 0.1, -1), L=(-0.6, 0.55, 0.5, 0.9), feet=lunge("R", 1.8)), hold=0.08),
    ], notes="A fencer's lunge-thrust, free arm raised behind."),
    # 4. the two-handed crosscut: both hands on the hilt overhead on a hop, cut down across onto a long step
    Clip([
        K(0.15, S(lt=(10, -22, 0), lt_p=(0, 0.7, 0), ut=(8, -14, 0), head=(-6, 10, 0), R=(-0.78, 0.55, -0.3, 0.96),
                  aim=(0.55, 0.5, 0.65), L=(0.78, 0.55, -0.3, 0.96), feet=air(0.5, 0.5), air=True),
          hold=0.05, tremble=1.2),
        K(0.1, S(lt=(-26, 30, 0), lt_p=(0, -0.95, 0), ut=(-10, 18, 0), head=(14, -10, 0), R=(-0.75, -0.35, -0.55, 0.96),
                 aim=(-0.8, -0.3, -0.5), L=(0.75, -0.35, -0.55, 0.96), feet=lunge("L", 1.6)), ease="in",
          snap=0.22, hitstop=0.12, hit=True, mark="Land",
          fx=[FX("slash", anchor="root", radius=11, arc=200, tilt=28, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=2.2, count=20, dur=0.6, color="accent", motif="smoke"),
              FX("cone", anchor="front", length=10, angle=60, dur=0.4, color="main"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.18, S(lt=(-16, 24, 0), lt_p=(0, -0.8, 0), ut=(-4, 14, 0), R=(-0.7, -0.5, -0.45, 0.94),
                  aim=(-0.7, -0.45, -0.55), L=(0.7, -0.5, -0.45, 0.94), feet=lunge("L", 1.5)), hold=0.25),
    ], notes="Two-handed crosscut from overhead on a hop onto a long step; knocks back 6 studs. 0.35 s stagger."),
]

# =========================================================================================== Z: Rightwise King Born
Z = Move(
    tap=Clip([
        # the javelin wind-up: blade cocked over his head pointing ahead, free hand sighting the target
        K(0.3, S(lt=(14, -20, 0), lt_p=(0, -0.45, 0), ut=(10, -16, 0), head=(-4, 18, 0), R=(0.35, 0.75, 0.55, 0.85),
                 aim=(0.0, 0.25, -1), L=(0.05, 0.25, -1, 0.92), feet=lunge("L", 1.2)), ease="inout", label="gather",
          hold=0.3, tremble=1.6,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=6, width=0.8, dur=0.5, color="second")]),
        # he hurls Excalibur, whipping his whole body through
        K(0.11, S(lt=(-26, 10, 0), lt_p=(0, -0.75, 0), ut=(-10, 8, 0), head=(18, -6, 0), R=(0.05, 0.1, -1, 0.95),
                  aim=(0.0, -0.4, -0.9), L=(-0.55, -0.6, 0.45, 0.85), feet=lunge("L", 1.7)), snap=0.2,
          hitstop=0.08, mark=["Release", "PropDetach"], label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=35, speed=120, trail=True, impact=True,
                 color="main", motif="smoke"),
              FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.5, color="accent", motif="spark"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # far off the stone and anvil burst up around the blade in a ring of gold letters
        K(0.22, S(lt=(-16, 4, 0), lt_p=(0, -0.6, 0), ut=(-4, 2, 0), head=(10, 0, 0), R=(0.3, -0.5, -0.75, 0.8),
                  aim=(0.0, -0.4, -0.9), L=(-0.5, -0.6, 0.35, 0.8), feet=lunge("L", 1.5)), hold=0.15,
          fx=[FX("debris", anchor="front", dist=35, count=18, size=2.0, dur=1.4),
              FX("burst", anchor="front", dist=35, size=4.0, count=30, dur=0.9, color="second", motif="rock"),
              FX("ring", anchor="front", dist=35, radius=8, width=2.0, dur=1.6, color="main"),
              FX("burst", anchor="front", dist=35, size=3.0, count=20, dur=1.6, color="main", motif="glyph")]),
        # he flies after it, arms reaching
        K(0.3, S(lt=(-34, 0, 0), lt_p=(0, 2.6, 0), ut=(-8, 0, 0), head=(24, 0, 0), R=(0.25, 0.1, -1, 0.9),
                 aim=(0.0, 0.5, -0.85), L=(-0.25, 0.1, -1, 0.9), legs=DIVE_AIR, air=True), mark="VFX_Fly",
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=5, color="accent")]),
        # down at the stone, both hands on the hilt, straining like the barons who failed
        K(0.2, S(lt=(-22, 0, 0), lt_p=(0, -1.25, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(-0.6, -0.65, -0.45, 0.95),
                 aim=(0.0, -1, -0.15), L=(0.6, -0.65, -0.45, 0.95), feet=wide(1.05)), ease="in",
          mark=["Land", "PropAttach"], hold=0.3, tremble=2.4,
          fx=[FX("ring", anchor="feet", radius=10, width=1.6, dur=0.6, color="main"),
              FX("charge", anchor="tip", size=2.6, dur=0.5, color="main"),
              FX("shake", intensity=0.3, dur=0.3)]),
        # it comes free: the rising cut, up onto his toes, the bright ringing note
        K(0.11, S(lt=(16, 0, 0), lt_p=(0, 0.7, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(-0.5, 0.75, -0.4, 0.95),
                  aim=(0.0, 0.95, 0.25), L=(0.5, 0.75, -0.4, 0.95), feet=air(0.4, 0.4), air=True),
          snap=0.2, hitstop=0.16, hit=True,
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=88, spin=-1, width=2.4, dur=0.35, color="main",
                 particles=True),
              FX("flash", intensity=0.5, dur=0.18, color="core"),
              FX("burst", anchor="tip", size=3.0, count=30, dur=0.7, color="core", motif="spark"),
              FX("ring", anchor="feet", radius=35, width=2.0, dur=0.9, color="main"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # rightwise king born: the sword held up to the sky, a fist at his chest
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.3, 0.9, -0.2, 0.95),
                 aim=(-0.1, 1, 0.2), L=(0.8, -0.1, -0.5, 0.8), feet=stand(0.7)), ease="in", hold=0.6, mark="Land",
          fx=[FX("rays", anchor="feet", radius=20, count=7, height=150, dur=1.8, color="main"),
              FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="accent", motif="smoke")]),
    ], notes="Javelin wind-up, Excalibur hurled into the earth, he flies to the stone, strains, rips it free upward."),
    strike=strike("circle", knock="up", power=8, radius=12),
    motion=leap("VFX_Fly", "PropAttach", 35, 8),
    hold_fx=[FX("charge", anchor="tip", size=2.6, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=8, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== X: Kneel, Rise a Knight
X = Move(
    tap=Clip([
        # the tell: the blade raised flat overhead, hand on his belt
        K(0.32, S(lt=(8, 10, 0), lt_p=(0, -0.25, 0), ut=(10, 8, 0), head=(-6, -6, 0), R=(-0.2, 0.9, -0.3, 0.92),
                  aim=(-0.9, 0.3, 0.2), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.55)), ease="inout",
          label="gather", hold=0.25, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.0, dur=0.5, color="main"),
              FX("burst", anchor="tip", size=1.2, count=10, dur=0.5, color="second", motif="star")]),
        # tap: the flat laid on the left shoulder of the one before him
        K(0.12, S(lt=(-16, 22, 0), lt_p=(0, -0.65, 0), ut=(-6, 14, 0), head=(10, -10, 0), R=(-0.5, 0.05, -0.85, 0.95),
                  aim=(-0.7, -0.35, -0.6), L=(0.3, -0.95, 0.1, 0.85), feet=lunge("L", 1.1)), ease="in",
          snap=0.12, hitstop=0.14, hit=True, label="release",
          fx=[FX("ring", anchor="front", dist=6, radius=12, width=1.6, dur=0.6, color="second"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="main", motif="star"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # the blade swung up and over
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), R=(0.15, 0.95, -0.2, 0.92), aim=(0.2, 0.55, 0.8),
                 L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
        # tap: the flat laid on the right shoulder
        K(0.12, S(lt=(-16, -22, 0), lt_p=(0, -0.65, 0), ut=(-6, -14, 0), head=(10, 10, 0), R=(0.55, 0.05, -0.85, 0.95),
                  aim=(0.7, -0.35, -0.6), L=(0.3, -0.95, 0.1, 0.85), feet=lunge("R", 1.1)), ease="in",
          snap=0.12, hitstop=0.14, hit=True,
          fx=[FX("ring", anchor="front", dist=6, radius=12, width=1.6, dur=0.6, color="second"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="main", motif="star"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # arise: the point planted before him, both hands on the pommel, chin up
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(-0.65, -0.55, -0.5, 0.92),
                  aim=(0.0, -1, -0.15), L=(0.65, -0.55, -0.5, 0.92), feet=wide(0.8)), ease="inout", hold=0.6,
          fx=[FX("ring", anchor="feet", radius=12, width=2.4, count=2, dur=0.9, color="second"),
              FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="second", motif="star"),
              FX("aura", anchor="root", size=1.6, dur=1.4, color="second")]),
    ], notes="Blade raised flat overhead, laid on the left shoulder, swung over to the right, point planted."),
    strike=strike("cone", knock="down", power=9, reach=12, angle=90),
    hold_fx=[FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Grail Comes to Camelot
C = Move(
    tap=Clip([
        # kneeling in prayer, both hands on the hilt of the planted sword, head bowed
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -1.4, 0), ut=(-8, 0, 0), head=(-20, 0, 0), R=(-0.7, -0.3, -0.6, 0.9),
                  aim=(0.0, -1, -0.2), L=(0.7, -0.3, -0.6, 0.9), feet=kneel("R")), ease="inout", label="gather",
          hold=0.35, tremble=0.8,
          fx=[FX("darken", intensity=0.4, dur=3.6),
              FX("charge", anchor="hands", size=2.4, dur=0.6, color="main")]),
        # the thunderclap: his head snaps up and the sunbeam falls around him
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, -1.35, 0), ut=(6, 0, 0), head=(-22, 0, 0), R=(-0.7, -0.3, -0.6, 0.9),
                 aim=(0.0, -1, -0.2), L=(0.7, -0.3, -0.6, 0.9), feet=kneel("R")), snap=0.2, hitstop=0.1,
          fx=[FX("flash", intensity=0.6, dur=0.2, color="core"),
              FX("lightning", anchor="feet", dist=10, count=5, dur=0.35, color="second", sky=True),
              FX("pillar", anchor="feet", radius=24, height=160, dur=1.0, color="main"),
              FX("zone", anchor="feet", radius=24, dur=3.0, dome=True, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # he rises into the light, the free hand reaching for the veiled Grail, the sword lifted
        K(0.35, S(lt=(10, 14, 0), lt_p=(0, -0.2, 0), ut=(10, 8, 0), head=(-18, -10, 0), R=(0.35, 0.85, -0.25, 0.92),
                  aim=(-0.1, 1, 0.2), L=(-0.45, 0.65, -0.6, 0.95), feet=stand(0.6)), ease="inout", hit=True,
          label="release",
          fx=[FX("summon", anchor="front", dist=12, count=1, size=3, dur=3.0, color="second"),
              FX("burst", anchor="root", size=4.0, count=30, dur=1.2, color="main", motif="star")]),
        # a slow full turn following the Grail round the rim of the beam
        K(1.0, S(lt=(8, 14, 0), lt_p=(0, -0.3, 0), ut=(8, 8, 0), head=(-14, -10, 0), R=(0.35, 0.85, -0.25, 0.92),
                 aim=(-0.1, 1, 0.2), L=(-0.7, 0.45, -0.4, 0.95), feet=stand(0.6)), ease="inout", spin=360,
          hit=(-0.5, -0.3),
          fx=[FX("ring", anchor="feet", radius=24, width=1.6, dur=1.0, color="accent", delay=-0.6),
              FX("burst", anchor="root", size=5.0, count=30, dur=1.2, color="second", motif="star", delay=-0.4)]),
        # both hands on the hilt, the sword raised straight to the light
        K(0.3, S(lt=(14, 0, 0), lt_p=(0, -0.25, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(-0.78, 0.55, -0.3, 0.96),
                 aim=(0.0, 1, 0.15), L=(0.78, 0.55, -0.3, 0.96), feet=wide(0.8)), snap=0.1, hit=True, hold=0.55,
          tremble=1.0,
          fx=[FX("flash", intensity=0.3, dur=0.15, color="core"),
              FX("rays", anchor="feet", radius=24, count=9, height=160, dur=1.8, color="main"),
              FX("burst", anchor="tip", size=3.0, count=24, dur=1.4, color="core", motif="star")]),
    ], notes="Kneels in prayer on the planted sword, head snaps up at the thunder, rises into the beam, turns after the Grail."),
    strike=strike("circle", knock="none", power=8, radius=24),
    hold_fx=[FX("pillar", anchor="feet", radius=10, height=80, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Table with No Head
V = Move(
    tap=Clip([
        # a leap, the sword reversed point-down above him in both hands
        K(0.24, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(-0.75, 0.5, -0.4, 0.96),
                  aim=(0.0, -1, 0.15), L=(0.75, 0.5, -0.4, 0.96), feet=air(0.5, 0.7), air=True)),
        # driven into the floor from one knee: the round table draws itself on the ground
        K(0.13, S(lt=(-24, 0, 0), lt_p=(0, -1.45, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(-0.65, -0.6, -0.5, 0.96),
                  aim=(0.0, -1, -0.1), L=(0.65, -0.6, -0.5, 0.96), feet=kneel("L")), ease="in", hitstop=0.14,
          mark="Impact",
          fx=[FX("zone", anchor="front", dist=30, radius=40, dur=3.0, runes=True, color="main"),
              FX("ring", anchor="front", dist=30, radius=40, width=2.4, dur=1.0, color="second"),
              FX("cracks", anchor="feet", radius=10, dur=1.4, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the hunting horn at his lips, the knights of light rising at every seat
        K(0.3, S(lt=(8, -10, 0), lt_p=(0, -0.3, 0), ut=(12, -6, 0), head=(-20, 0, 0), R=(0.6, -0.55, -0.35, 0.85),
                 aim=(0.35, -0.15, -0.95), L=(0.85, 0.4, -0.35, 0.88), feet=stand(0.7)), ease="inout", label="gather",
          hold=0.35, tremble=1.2,
          fx=[FX("hero", shape="army", species="army", anchor="feet", dist=30, size=40, strike=0.9, dur=3.0,
                 color="main", color2="second"),
              FX("ring", anchor="head", radius=4, width=0.8, count=3, dur=1.0, air=True, color="main")]),
        # the sword up as the signal
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.45, 0.75, -0.45, 0.95),
                  aim=(0.0, 0.9, 0.4), L=(-0.7, 0.1, -0.6, 0.85), feet=stand(0.7)), snap=0.15, label="release"),
        # swept down to point at the centre: every knight strikes inward at once
        K(0.11, S(lt=(-24, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, -0.3, -0.95, 0.95),
                  aim=(-0.1, 0.2, -1), L=(-0.6, 0.2, -0.6, 0.85), feet=lunge("R", 1.5)), snap=0.2, hitstop=0.18,
          hit=True,
          fx=[FX("spikes", anchor="front", dist=30, pattern="ring", length=40, count=10, height=10, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=30, size=6.0, count=40, dur=0.9, color="core", motif="glyph"),
              FX("ring", anchor="front", dist=30, radius=40, width=3.0, count=2, dur=0.7, color="main"),
              FX("shake", intensity=0.75, dur=0.4)]),
        # held crosswise overhead in both hands as the blades cross with a crash of steel
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.55, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(-0.45, 0.85, -0.25, 0.95),
                  aim=(-1, 0.05, -0.1), L=(0.45, 0.85, -0.25, 0.95), feet=wide(1.05)), snap=0.15, hitstop=0.12,
          hit=True,
          fx=[FX("burst", anchor="front", dist=30, size=5.0, count=36, dur=0.8, color="accent", motif="spark"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he rests the blade on his shoulder and surveys the table
        K(0.35, S(lt=(4, 16, 0), lt_p=(0, -0.35, 0), ut=(6, 10, 0), head=(-6, -16, 0), R=(-0.35, 0.3, -0.2, 0.5),
                  aim=(0.3, 0.45, 0.85), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=30, dur=2.0, color="second", motif="glyph")]),
    ], notes="Leaps and drives the sword into the floor, blows the horn, signals, points the knights inward, the crash."),
    strike=strike("circle", knock="pull", power=11, radius=40, centre=30),
    hold_fx=[FX("zone", anchor="feet", radius=30, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Thrice Brandished
F = Move(
    tap=Clip([
        # a deep crouch, then Excalibur hurled straight up at the sky
        K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -1.15, 0), ut=(-8, 0, 0), head=(-6, 0, 0), R=(0.4, -0.6, -0.5, 0.75),
                 aim=(0.0, 0.6, -0.8), L=(-0.4, -0.6, -0.5, 0.75), feet=squat(1.0)), ease="inout", hold=0.15,
          tremble=1.4,
          fx=[FX("darken", intensity=0.5, dur=8.0),
              FX("charge", anchor="tip", size=3.0, dur=0.5, color="second")]),
        K(0.13, S(lt=(12, 0, 0), lt_p=(0, 0.5, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.25, 0.92, -0.3, 0.95),
                  aim=(0.0, 1, 0.25), L=(-0.6, -0.2, -0.5, 0.85), feet=air(0.4, 0.3), air=True), snap=0.15,
          mark=["Release", "PropDetach"],
          fx=[FX("pillar", anchor="feet", radius=4, height=160, dur=0.6, color="second"),
              FX("field", anchor="feet", radius=70, dur=6.5, color="main"),
              FX("ring", anchor="feet", radius=70, width=2.4, dur=1.2, color="accent")]),
        # sunk low over the mere, palms raised to it: the arm in white samite rises with the blade
        K(0.45, S(lt=(6, 0, 0), lt_p=(0, -1.2, 0), ut=(8, 0, 0), head=(-18, 0, 0), R=(0.6, 0.35, -0.7, 0.9),
                  aim=(0.6, 0.6, -0.5), L=(-0.6, 0.35, -0.7, 0.9), feet=wide(1.1)), ease="inout", label="gather",
          hold=0.45, tremble=1.0,
          fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=20, size=60, strike=0.8, dur=4.4,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=40, width=1.6, count=3, dur=1.2, color="accent")]),
        # the first stroke, LEFT: he sweeps the whole lake with it, low and wide
        K(0.14, S(lt=(-16, 26, 0), lt_p=(0, -0.85, 0), ut=(-6, 30, 0), head=(10, -14, 0), R=(-0.7, -0.35, -0.6, 0.95),
                  aim=(-0.95, -0.15, -0.3), L=(-0.85, 0.2, 0.3, 0.85), feet=wide(1.05)), snap=0.2, hitstop=0.18,
          hit=True, label="release",
          fx=[FX("slash", anchor="root", radius=60, arc=200, tilt=4, spin=1, width=5.0, dur=0.6, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=20, size=5.0, count=34, dur=0.9, color="main", motif="drop"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # the second stroke, RIGHT: high, with a turn of the whole body
        K(0.32, S(lt=(-6, -34, 0), lt_p=(0, -0.5, 0), ut=(2, -24, 0), head=(0, 14, 0), R=(0.85, 0.35, -0.4, 0.95),
                  aim=(0.85, 0.45, -0.25), L=(0.55, -0.4, -0.6, 0.85), feet=wide(1.05)), spin=-360,
          hitstop=0.18, hit=(-0.06, 0.18),
          fx=[FX("slash", anchor="root", radius=60, arc=220, tilt=-18, spin=-1, width=5.0, dur=0.6, color="second",
                 particles=True, delay=-0.1),
              FX("burst", anchor="front", dist=20, size=5.0, count=34, dur=0.9, color="main", motif="drop"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # a leap, both arms high...
        K(0.22, S(lt=(14, 0, 0), lt_p=(0, 3.2, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(-0.6, 0.75, -0.2, 0.96),
                  aim=(0.0, 0.5, 0.9), L=(0.6, 0.75, -0.2, 0.96), feet=air(0.5, 0.9), air=True), hold=0.15,
          tremble=1.6, mark="VFX_Top"),
        # ...the third stroke, OVERHEAD: down onto one knee as the great blade falls
        K(0.16, S(lt=(-36, 0, 0), lt_p=(0, -1.5, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(-0.6, -0.55, -0.6, 0.96),
                  aim=(0.0, -0.8, -0.6), L=(0.6, -0.55, -0.6, 0.96), feet=kneel("L")), ease="in", hitstop=0.32,
          hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("slash", anchor="root", radius=60, arc=180, tilt=88, spin=-1, width=6.0, dur=0.7, color="second",
                 particles=True),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("pillar", anchor="front", dist=20, radius=10, height=160, dur=1.0, color="second"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="accent"),
              FX("burst", anchor="front", dist=20, size=8.0, count=52, dur=1.0, color="main", motif="drop"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # the hand draws the sword under: he hauls both fists in to his chest, everyone dragged inward
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -1.4, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(-0.75, -0.2, -0.5, 0.75),
                 aim=(0.0, -1, -0.1), L=(0.75, -0.2, -0.5, 0.75), feet=kneel("L")), ease="in", hitstop=0.12,
          hit=True,
          fx=[FX("ring", anchor="feet", radius=40, width=3.0, count=3, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=20, size=6.0, count=30, dur=1.6, color="second", motif="star"),
              FX("shake", intensity=0.5, dur=0.6)]),
        # head bowed, still kneeling while the mere settles, the deep bell
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -1.45, 0), ut=(-8, 0, 0), head=(-20, 0, 0), R=(-0.7, -0.35, -0.55, 0.85),
                 aim=(0.0, -1, -0.15), L=(0.7, -0.35, -0.55, 0.85), feet=kneel("L")), ease="inout", hold=0.6,
          fx=[FX("ring", anchor="feet", radius=70, width=2.0, dur=1.4, color="accent")]),
        # and rises, the sword back in his hand
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.35, -0.6, -0.55, 0.8),
                 aim=(0.0, 0.3, -1), L=(-0.4, -0.8, 0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.35,
          mark="PropAttach",
          fx=[FX("burst", anchor="tip", size=2.0, count=16, dur=1.0, color="main", motif="star")]),
    ], notes="Hurls Excalibur at the sky, kneels to the mere, conducts the samite arm's three strokes, draws it under."),
    strike=strike("circle", knock="back", power=14, radius=60, centre=20),
    hold_fx=[FX("field", anchor="feet", radius=50, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Rex Quondam
AWAKEN = Clip([
    # asleep on the barge to Avalon: flat on his back, hands folded on the hilt, blade along his body
    K(0.7, S(lt=(82, 0, 0), lt_p=(0, -2.6, 0), head=(-6, 0, 0), R=(-0.38, 0.14, -0.91, 0.95), aim=(0.0, 0.35, -0.95),
             L=(0.38, 0.14, -0.91, 0.95), legs=LYING), ease="inout", hold=0.7,
      fx=[FX("darken", intensity=0.45, dur=8.5),
          FX("burst", anchor="root", size=5.0, count=30, dur=2.4, color="main", motif="petal"),
          FX("field", anchor="feet", radius=40, dur=3.0, color="main")]),
    # a breath: the chest rises, the apple blossom drifts
    K(0.5, S(lt=(76, 0, 0), lt_p=(0, -2.6, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(-0.38, 0.14, -0.91, 0.95),
             aim=(0.0, 0.35, -0.95), L=(0.38, 0.14, -0.91, 0.95), legs=LYING), ease="inout", hold=0.3,
      fx=[FX("burst", anchor="root", size=5.0, count=30, dur=2.0, color="second", motif="petal")]),
    # he wakes and sits up, the sword across his knees
    K(0.45, S(lt=(10, 0, 0), lt_p=(0, -2.6, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.3, -0.5, -0.75, 0.85),
              aim=(-1, 0.1, -0.1), L=(-0.3, -0.5, -0.75, 0.85), legs=SIT_UP), ease="inout", hold=0.25,
      fx=[FX("ring", anchor="feet", radius=10, width=1.2, dur=0.8, color="main")]),
    # up through a kneel, the sword point planted
    K(0.45, S(lt=(-10, 0, 0), lt_p=(0, -1.35, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.35, -0.55, -0.6, 0.8),
              aim=(0.0, -1, -0.2), L=(-0.4, -0.6, -0.5, 0.8), feet=kneel("R")), ease="inout", hold=0.2),
    # standing, he lifts Excalibur to the sky...
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(0.3, 0.9, -0.25, 0.95),
             aim=(-0.1, 1, 0.2), L=(-0.6, -0.4, -0.4, 0.85), feet=stand(0.7)), ease="inout", hold=0.35, tremble=1.0,
      mark="VFX_Rise",
      fx=[FX("rays", anchor="feet", radius=24, count=8, height=150, dur=2.2, color="accent"),
          FX("charge", anchor="tip", size=4.0, dur=0.8, color="main")]),
    # ...and the once and future king returns: moon-silver, red-dragon cloak
    K(0.16, S(lt=(14, 0, 0), lt_p=(0, 0.3, 0), ut=(14, 0, 0), head=(-18, 0, 0), R=(0.3, 0.92, -0.2, 0.95),
              aim=(-0.1, 1, 0.25), L=(-0.85, 0.3, -0.3, 0.9), feet=tiptoe(0.65)), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=30, strike=0.1, dur=4.5,
             color="accent", color2="main"),
          FX("pillar", anchor="feet", radius=9, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.6, count=54, dur=1.0, color="core", motif="star"),
          FX("burst", anchor="root", size=4.0, count=34, dur=1.8, color="main", motif="petal", delay=0.1),
          FX("ring", anchor="feet", radius=45, width=4.0, count=3, dur=0.9, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.3, 0.92, -0.2, 0.95),
             aim=(-0.1, 1, 0.25), L=(-0.85, 0.3, -0.3, 0.9), feet=stand(0.7)), hold=0.6, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # the cloak swept round in a full turn, the sword out flat at his side
    K(0.55, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.9, -0.2, 0.1, 0.92), aim=(0.7, 0.0, 0.7),
              L=(-0.9, 0.0, -0.3, 0.92), feet=wide(1.0)), spin=360,
      fx=[FX("cyclone", anchor="root", radius=10, height=10, dur=0.7, color="second", delay=-0.4),
          FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="main", motif="petal", delay=-0.3)]),
    # Excalibur levelled at the world, the free hand open at his side
    K(0.35, S(lt=(-12, 24, 0), lt_p=(0, -0.65, 0), ut=(-4, 10, 0), head=(6, -24, 0), R=(0.25, 0.05, -0.95, 0.92),
              aim=(-0.1, 0.25, -1), L=(-0.9, -0.3, 0.2, 0.9), feet=lunge("R", 1.3)), snap=0.12, hold=0.6,
      mark="Land",
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="accent"),
          FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="core", motif="star")]),
], notes="Asleep on the barge to Avalon; wakes, sits up, rises, lifts Excalibur (the change), sweeps the cloak round.")

KIT = Kit("King Arthur", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="King Arthur v4: the once and future king.")
