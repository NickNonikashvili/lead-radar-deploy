"""Musashi (Historical, katana in the right hand, the wakizashi in the left): Two Heavens as One.

The reference kit for v4. Every clip below is its own choreography, written from the ability's text:
  M1   five different cuts: kesa diagonal, wakizashi backhand, rising cut, spinning double cut, the crossing X-cut.
  Z    Red Leaves Cut: iai crouch -> both swords drawn upward -> crossed downward cut -> outward rip -> leaves fall.
  X    Spark from the Flint: a 0.25 s crouch, an 18-stud flat lunge with both blades, a rising launch, a chasing spin.
  C    Mountain-Sea Change: the dial turns - a brush-circle with the katana, a whirl, an airborne whirl, a crater cut.
  V    The Hanging Pine of Ichijoji: blades into the earth, the pine bursts up, four cuts down the line, a launch.
  F    The Oar at Ganryujima: kneel into the phantom boat, row twice, carve the oar, rise, one overhead blow.
  Awaken  Reigando: seiza, three brush strokes, five rings light one by one, he floats up in ink and draws both blades.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- recurring stances (only the guard is shared; every strike pose is written where it is used) -------------------
GUARD = S(lt=(-6, 18, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0),
          R=(0.35, -0.15, -0.9, 0.75), aim=(-0.15, 0.4, -1),          # katana forward, point at the throat
          L=(-0.25, -0.2, -0.9, 0.7), feet=lunge("L", 1.0))            # wakizashi low in front
IAI = S(lt=(-14, 35, 0), lt_p=(0, -0.95, 0), ut=(-6, 10, 0), head=(-12, -30, 0),
        R=(-0.5, -0.8, -0.2, 0.62), aim=(0.3, -0.25, 1),             # hand on the hilt at the left hip, blade back
        L=(-0.25, -0.9, -0.1, 0.6), feet=lunge("R", 1.1))            # the iai crouch: both swords "sheathed"

# =========================================================================================== M1: Two Heavens string
M1 = [
    # 1. kesa-giri: the katana falls from high right to low left as he steps in
    Clip([
        K(0.14, S(lt=(2, -28, 0), lt_p=(0, -0.5, 0), ut=(8, -22, 0), R=(0.7, 0.8, 0.25, 0.85), aim=(0.3, 0.5, 0.8),
                  L=(-0.4, -0.6, -0.5, 0.7), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-16, 30, 0), lt_p=(0, -0.75, 0), ut=(-10, 24, 0), R=(-0.6, -0.6, -0.6, 1.0),
                  aim=(-0.5, -0.7, -0.6), L=(-0.6, -0.4, 0.3, 0.7), feet=lunge("L", 1.45)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=55, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="second", motif="leaf")]),
        K(0.16, S(lt=(-10, 24, 0), lt_p=(0, -0.65, 0), ut=(-4, 18, 0), R=(-0.4, -0.75, -0.4, 0.95),
                  aim=(-0.3, -0.6, -0.7), L=(-0.5, -0.5, 0.1, 0.7), feet=lunge("L", 1.4)), hold=0.08),
    ], notes="Kesa-giri: high-right to low-left diagonal with the katana on a long step."),
    # 2. the wakizashi answers backhand, flat across, as the katana pulls back over the shoulder
    Clip([
        K(0.12, S(lt=(0, -35, 0), lt_p=(0, -0.55, 0), ut=(0, -22, 0), L=(0.65, 0.1, -0.45, 0.75),
                  R=(0.5, 0.45, 0.35, 0.6), aim=(0, 1, 0.2), feet=lunge("L", 1.2))),
        K(0.08, S(lt=(-8, 38, 0), lt_p=(0, -0.7, 0), ut=(2, 32, 0), L=(-1.0, 0.05, -0.35, 1.0),
                  R=(0.6, 0.5, 0.3, 0.6), aim=(0.1, 1, 0.4), feet=lunge("R", 1.3)),
          snap=0.18, hitstop=0.05, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=8, spin=1, width=1.0, dur=0.2, color="accent",
                 particles=True),
              FX("burst", anchor="front", dist=3.5, size=0.8, count=6, dur=0.3, color="second", motif="leaf")]),
        K(0.15, S(lt=(-4, 30, 0), lt_p=(0, -0.6, 0), ut=(0, 26, 0), L=(-0.85, -0.3, -0.2, 0.9),
                  R=(0.55, 0.35, 0.2, 0.62), aim=(0.1, 1, 0.3), feet=lunge("R", 1.25)), hold=0.1),
    ], notes="The wakizashi's backhand flat cut, katana cocked high behind."),
    # 3. gyaku-kesa: from a deep crouch the katana rips up from low left to high right, onto the toes
    Clip([
        K(0.13, S(lt=(-14, 40, 0), lt_p=(0, -1.0, 0), ut=(-8, 18, 0), R=(-0.5, -0.8, -0.3, 0.9),
                  aim=(-0.3, -0.8, -0.5), L=(-0.2, -0.4, -0.8, 0.75), feet=wide(0.95, 0.2))),
        K(0.09, S(lt=(10, -30, 0), lt_p=(0, 0.1, 0), ut=(8, -20, 0), head=(8, 0, 0), R=(0.6, 0.9, -0.3, 1.0),
                  aim=(0.4, 0.9, -0.2), L=(-0.7, -0.5, 0.2, 0.8), feet=tiptoe()),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=70, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=0.9, count=6, dur=0.3, color="accent", motif="spark")]),
        K(0.16, S(lt=(4, -22, 0), lt_p=(0, -0.3, 0), ut=(4, -14, 0), R=(0.55, 0.7, -0.4, 0.95),
                  aim=(0.3, 0.8, -0.3), L=(-0.6, -0.6, 0.1, 0.8), feet=stand(0.7)), hold=0.08),
    ], notes="Gyaku-kesa: a rising cut from a crouch, finishing on the toes."),
    # 4. a full turn to the right with both blades out flat: two cuts in one spin
    Clip([
        K(0.1, S(lt=(-6, 34, 0), lt_p=(0, -0.7, 0), ut=(0, 20, 0), R=(-0.5, -0.1, -0.7, 0.8),
                 aim=(-0.8, 0, -0.5), L=(-0.85, -0.1, 0.2, 0.8), feet=wide(0.9)),
          fx=[FX("slash", anchor="root", radius=10, arc=340, tilt=4, spin=-1, width=1.4, dur=0.3, color="main",
                 particles=True, delay=0.06)]),
        K(0.24, S(lt=(-10, 0, 0), lt_p=(0, -0.75, 0), R=(1, 0, -0.25, 1), aim=(1, 0, -0.4),
                  L=(-1, 0, -0.25, 1), feet=wide(1.0)), spin=-360, hit=(-0.16, 0.04), mark="ComboWindow@+0.1"),
        K(0.1, S(lt=(-12, -12, 0), lt_p=(0, -0.8, 0), R=(0.8, -0.25, -0.5, 1), aim=(0.7, -0.3, -0.6),
                 L=(-0.8, -0.25, -0.5, 1), feet=wide(1.05)), hitstop=0.05,
          fx=[FX("burst", anchor="root", size=1.2, count=10, dur=0.4, color="second", motif="leaf")]),
        K(0.14, S(lt=(-6, -8, 0), lt_p=(0, -0.6, 0), R=(0.6, -0.5, -0.4, 0.9), aim=(0.5, -0.5, -0.7),
                  L=(-0.6, -0.5, -0.4, 0.9), feet=wide(0.95)), hold=0.06),
    ], notes="A spin to the right with both blades held out flat."),
    # 5. the crossing X-cut: blades crossed high before the face, then ripped down and apart (0.35 s stagger)
    Clip([
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(-0.3, 0.85, -0.45, 0.8),
                  aim=(-0.55, 0.75, 0.25), L=(0.3, 0.85, -0.45, 0.8), feet=tiptoe(0.6)), hold=0.06, tremble=1.5),
        K(0.09, S(lt=(-22, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), R=(0.8, -0.5, -0.55, 1),
                  aim=(0.6, -0.6, -0.6), L=(-0.8, -0.5, -0.55, 1), feet=lunge("L", 1.45)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=52, spin=-1, width=1.6, dur=0.28, color="main",
                 particles=True),
              FX("slash", anchor="root", radius=10, arc=150, tilt=-52, spin=1, width=1.6, dur=0.28, color="main"),
              FX("burst", anchor="front", dist=4, size=1.6, count=16, dur=0.6, color="second", motif="leaf"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), R=(0.75, -0.65, -0.3, 0.95),
                  aim=(0.5, -0.7, -0.4), L=(-0.75, -0.65, -0.3, 0.95), feet=lunge("L", 1.4)), hold=0.25),
    ], notes="Juji-giri: both blades crossed high, ripped down and outward; 0.35 s stagger."),
]

# =========================================================================================== Z: Red Leaves Cut
Z = Move(
    tap=Clip([
        K(0.3, IAI, ease="inout", label="gather", hold=0.25, tremble=1.2,
          fx=[FX("charge", anchor="hand_r", size=2.2, dur=0.55, color="main"),
              FX("ring", anchor="feet", radius=6, dur=0.5, width=0.8, color="dark")]),
        # both swords leave the "sheath" upward, crossing in front of him
        K(0.09, S(lt=(6, -15, 0), lt_p=(0, -0.2, 0), ut=(10, -22, 0), head=(8, 0, 0), R=(0.5, 0.85, -0.2, 1),
                  aim=(0.3, 0.9, 0.2), L=(-0.5, 0.85, -0.2, 1), feet=lunge("R", 1.3)), snap=0.2, label="release",
          fx=[FX("slash", anchor="root", radius=11, arc=200, tilt=62, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True),
              FX("shake", intensity=0.25, dur=0.2)]),
        # the two crescents cross DOWNWARD: the disarming blow on the weapons
        K(0.1, S(lt=(-28, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(10, 0, 0), R=(-0.55, -0.55, -0.65, 1),
                 aim=(-0.45, -0.7, -0.55), L=(0.55, -0.55, -0.65, 1), feet=lunge("R", 1.6)),
          ease="in", hitstop=0.14, hit=True,
          fx=[FX("slash", anchor="root", radius=14, arc=210, tilt=55, spin=-1, width=2.8, dur=0.35, color="main",
                 particles=True),
              FX("slash", anchor="root", radius=14, arc=210, tilt=-55, spin=1, width=2.8, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=6, size=2.6, count=24, dur=0.7, color="second", motif="leaf"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # the second blow: both blades ripped outward, flinging the weapons away as leaves
        K(0.16, S(lt=(-12, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), R=(1, -0.1, -0.45, 1), aim=(0.9, 0.1, -0.4),
                  L=(-1, -0.1, -0.45, 1), feet=lunge("R", 1.7)), snap=0.12, hitstop=0.08, hit=True,
          fx=[FX("cone", anchor="front", length=14, angle=70, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=9, size=3.2, count=36, dur=1.2, color="accent", motif="leaf"),
              FX("ring", anchor="front", dist=7, radius=10, dur=0.6, width=1.6, color="main")]),
        # zanshin: blades low at his sides while the red and gold leaves come down around him
        K(0.3, S(lt=(-4, 10, 0), lt_p=(0, -0.55, 0), ut=(0, 6, 0), head=(-6, 0, 0), R=(0.6, -0.75, -0.2, 0.95),
                 aim=(0.4, -0.5, -0.8), L=(-0.6, -0.75, -0.2, 0.95), feet=lunge("R", 1.4)), ease="inout",
          hold=0.6, fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.8, color="second", motif="leaf")]),
    ], notes="Iai crouch, both swords drawn upward, crossed downward onto the weapons, ripped outward; leaves fall."),
    strike=strike("cone", knock="down", power=10, reach=14, angle=70),
    hold_fx=[FX("zone", anchor="feet", radius=10, dur=0.4, loop=True, color="dark"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.2, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== X: Spark from the Flint
X = Move(
    tap=Clip([
        # the telegraph: a 0.25 s crouch, both blades held together at the right hip, points forward
        K(0.25, S(lt=(-22, -20, 0), lt_p=(0, -1.25, 0), ut=(-6, -10, 0), head=(14, 18, 0),
                  R=(0.25, -0.55, -0.45, 0.75), aim=(-0.1, 0.05, -1), L=(0.35, -0.5, -0.5, 0.75),
                  feet=lunge("L", 1.2)), label="gather", hold=0.15, tremble=1.8,
          fx=[FX("charge", anchor="tip", size=1.8, dur=0.4, color="second")]),
        # the spark: body flat out, both blades driven forward together
        K(0.08, S(lt=(-38, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.1, -0.1, -1, 1),
                  aim=(0, 0, -1), L=(0.2, -0.1, -1, 1), feet=lunge("L", 1.8)),
          snap=0.2, hitstop=0.16, hit=True, mark=["VFX_Dash", "IFrameStart"], label="release",
          fx=[FX("trail", anchor="root", dur=0.35, width=2.2, afterimages=5, color="main"),
              FX("burst", anchor="front", dist=3, size=2.2, count=22, dur=0.5, color="second", motif="spark"),
              FX("flash", intensity=0.25, dur=0.1, color="core"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # the launch: both blades rip upward, he follows on a hop
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 1.2, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.2, 1, -0.3, 1),
                  aim=(0.1, 1, -0.2), L=(-0.2, 1, -0.3, 1), feet=air(0.5, 0.4), air=True),
          snap=0.1, hitstop=0.06, hit=True, mark="IFrameEnd",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=88, spin=-1, width=1.6, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="accent", motif="spark")]),
        # chasing the launched target: a full airborne turn, both blades out
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, 2.2, 0), R=(0.95, 0.1, -0.3, 1), aim=(1, 0.1, -0.3),
                 L=(-0.95, 0.1, -0.3, 1), feet=air(0.6, 0.8), air=True), spin=-360,
          fx=[FX("slash", anchor="root", radius=8, arc=330, tilt=10, spin=-1, width=1.2, dur=0.3, color="second",
                 delay=-0.25)]),
        # land low with the blades crossed behind
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -1.2, 0), ut=(-6, 0, 0), R=(0.6, -0.4, 0.6, 0.9), aim=(0.5, -0.2, 0.8),
                 L=(-0.6, -0.4, 0.6, 0.9), feet=wide(1.05, 0.3)), ease="in", hitstop=0.08, mark="Land",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.4, width=1.0, color="second")]),
        K(0.25, S(lt=(-8, 10, 0), lt_p=(0, -0.7, 0), R=(0.55, -0.6, 0.4, 0.9), aim=(0.4, -0.4, 0.8),
                  L=(-0.55, -0.6, 0.4, 0.9), feet=wide(0.95, 0.2)), ease="inout", hold=0.35),
    ], notes="Crouch, flat 18-stud lunge with both blades, rising launch, chasing spin in the air, landing low."),
    strike=strike("line", knock="up", power=9, reach=18, width=8),
    motion=dash("VFX_Dash", "HitEnd", 18),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="hands", dist=4, width=0.3, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== C: Mountain-Sea Change
C = Move(
    tap=Clip([
        # he draws a circle in the air with the katana tip: the dial turns
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), R=(0.8, 0.5, -0.4, 1), aim=(0.6, 0.7, -0.3),
                 L=(-0.15, 0.1, -0.6, 0.55), feet=stand(0.7)),
          fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=-4, size=26, strike=0.8, dur=2.4,
                 color="main", color2="second")]),
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), R=(-0.1, 1, -0.4, 1), aim=(-0.3, 0.9, -0.2),
                  L=(-0.15, 0.1, -0.6, 0.55), feet=stand(0.7)), ease="linear"),
        K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), R=(-0.85, 0.3, -0.4, 1), aim=(-0.7, 0.2, -0.5),
                  L=(-0.15, 0.1, -0.6, 0.55), feet=stand(0.7)), ease="linear"),
        K(0.22, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), R=(0.1, -0.2, -1, 1), aim=(0, 0.1, -1),
                  L=(-0.2, -0.3, -0.9, 0.7), feet=lunge("L", 1.0)), ease="linear", label="gather", hold=0.25,
          tremble=1.4, fx=[FX("ring", anchor="feet", radius=8, dur=0.5, width=1.0, count=5, color="second")]),
        # the whirl: five burning cuts round him
        K(0.32, S(lt=(-8, 0, 0), lt_p=(0, -0.7, 0), R=(1, 0.05, -0.2, 1), aim=(1, 0.1, -0.3),
                  L=(-1, 0.05, -0.2, 1), feet=wide(1.0)), spin=-360, hit=(-0.25, 0.0), label="release",
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=4, spin=-1, width=2.2, dur=0.4, color="accent",
                 particles=True, delay=-0.3),
              FX("cyclone", anchor="root", radius=7, height=10, dur=0.7, color="second", delay=-0.3)]),
        # up into the air for a second, tilted whirl
        K(0.34, S(lt=(-4, 0, 6), lt_p=(0, 2.4, 0), R=(1, 0.35, -0.2, 1), aim=(1, 0.3, -0.2),
                  L=(-1, -0.25, -0.2, 1), feet=air(0.6, 0.9), air=True), spin=-360, hit=(-0.25, 0.0),
          fx=[FX("slash", anchor="root", radius=14, arc=360, tilt=22, spin=-1, width=2.6, dur=0.4, color="main",
                 particles=True, delay=-0.3)]),
        # hang at the top, katana raised two-handed
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(8, 0, 0), R=(0.1, 1, 0.25, 0.95), aim=(0, 0.4, 1),
                  L=(-0.1, 1, 0.25, 0.9), feet=air(0.5, 1.0), air=True), ease="out", hold=0.12, tremble=1.0),
        # the crater cut: dropped from the top straight into the ground
        K(0.18, S(lt=(-34, 0, 0), lt_p=(0, -1.6, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.05, -0.75, -0.65, 1),
                  aim=(0, -0.85, -0.5), L=(-0.1, -0.7, -0.6, 0.95), feet=squat(1.05)),
          ease="in", hitstop=0.22, hit=True, mark="Impact",
          fx=[FX("ring", anchor="feet", radius=16, dur=0.6, width=3.0, count=2, color="main"),
              FX("cracks", anchor="front", dist=3, radius=12, dur=1.4, color="second"),
              FX("debris", anchor="front", dist=3, count=14, size=1.4, dur=1.2),
              FX("burst", anchor="front", dist=3, size=3.0, count=26, dur=0.8, color="accent", motif="ember"),
              FX("shake", intensity=0.8, dur=0.45)]),
        # rise into a wide cross-guard and hold while the dial settles
        K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.55, 0), R=(-0.4, 0.3, -0.85, 0.85), aim=(-0.4, 0.85, -0.2),
                 L=(0.4, 0.3, -0.85, 0.85), feet=wide(0.95)), ease="inout", hold=0.45, tremble=0.6),
    ], notes="A brush-circle with the katana tip, a ground whirl, an airborne whirl, a dropped crater cut, a cross-guard."),
    strike=strike("circle", knock="back", power=14, radius=16),
    hold_fx=[FX("ring", anchor="feet", radius=8, dur=0.4, width=0.9, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: The Hanging Pine
V = Move(
    tap=Clip([
        # both blades driven into the earth from one knee: the roots spread (0.6 s telegraph)
        K(0.3, S(lt=(-26, 0, 0), lt_p=(0, -1.55, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.25, -0.85, -0.5, 0.95),
                 aim=(0, -1, -0.1), L=(-0.25, -0.85, -0.5, 0.95), feet=kneel("R")), ease="in", label="gather",
          hold=0.6, tremble=1.6,
          fx=[FX("cracks", anchor="front", dist=6, radius=26, dur=1.0, color="dark"),
              FX("hero", shape="tree", species="pine", anchor="feet", dist=20, size=34, strike=0.6, dur=3.4,
                 color="dark", color2="main"),
              FX("shake", intensity=0.3, dur=0.6)]),
        # he rips the blades out and up: the branches lash and sweep everyone into a line
        K(0.14, S(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.85, 0.75, -0.2, 1),
                  aim=(0.6, 0.8, 0), L=(-0.85, 0.75, -0.2, 1), feet=stand(0.75)), snap=0.2, label="release",
          fx=[FX("tether", anchor="front", dist=26, width=1.2, dur=0.6, color="dark"),
              FX("cone", anchor="front", length=26, angle=60, dur=0.6, color="dark")]),
        # a white stroke down the line: four cuts, alternating blades, low and fast
        K(0.1, S(lt=(-30, 20, 0), lt_p=(0, -0.95, 0), ut=(-6, 14, 0), R=(-0.6, -0.3, -0.75, 1),
                 aim=(-0.6, -0.3, -0.7), L=(-0.6, -0.4, 0.4, 0.8), feet=lunge("L", 1.6)),
          hitstop=0.05, hit=True, mark=["VFX_Dash", "IFrameStart"],
          fx=[FX("trail", anchor="root", dur=0.8, width=1.8, afterimages=7, color="main"),
              FX("slash", anchor="root", radius=9, arc=150, tilt=30, spin=-1, width=1.2, dur=0.18, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        K(0.1, S(lt=(-30, -22, 0), lt_p=(0, -0.95, 0), ut=(-6, -16, 0), L=(0.7, -0.3, -0.7, 1),
                 R=(0.5, 0.3, 0.5, 0.7), aim=(0.3, 0.6, 0.6), feet=lunge("R", 1.6)), hitstop=0.05, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=-30, spin=1, width=1.2, dur=0.18, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        K(0.1, S(lt=(-32, 26, 0), lt_p=(0, -1.05, 0), ut=(-8, 16, 0), R=(-0.7, -0.5, -0.5, 1),
                 aim=(-0.7, -0.5, -0.5), L=(-0.5, -0.5, 0.5, 0.8), feet=lunge("L", 1.7)), hitstop=0.05, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=50, spin=-1, width=1.2, dur=0.18, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        K(0.1, S(lt=(-26, -24, 0), lt_p=(0, -0.95, 0), ut=(-6, -16, 0), L=(0.8, -0.5, -0.4, 1),
                 R=(0.6, -0.5, -0.5, 1), aim=(0.6, -0.5, -0.6), feet=lunge("R", 1.6)), hitstop=0.05, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=-45, spin=1, width=1.4, dur=0.2, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        # the last cut launches them: both blades swept up, he leaves the ground with it
        K(0.13, S(lt=(16, 0, 0), lt_p=(0, 1.4, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.3, 1, -0.3, 1),
                  aim=(0.2, 1, -0.2), L=(-0.3, 1, -0.3, 1), feet=air(0.5, 0.5), air=True),
          snap=0.15, hitstop=0.14, hit=True, mark="IFrameEnd",
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=88, spin=-1, width=2.4, dur=0.35, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=3.2, count=34, dur=1.4, color="dark", motif="ink"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # land with his back to them; chiburi (flick the ink off both blades), and hold
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -1.1, 0), R=(0.7, -0.55, -0.2, 0.95), aim=(0.5, -0.6, -0.5),
                  L=(-0.7, -0.55, -0.2, 0.95), feet=wide(1.0, 0.2)), ease="in", mark="Land"),
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, -0.6, 0), R=(0.95, -0.25, 0.1, 1), aim=(0.8, -0.5, 0.2),
                  L=(-0.95, -0.25, 0.1, 1), feet=wide(0.95, 0.1)), snap=0.1,
          fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.5, color="dark", motif="ink")]),
        K(0.3, S(lt=(0, 0, 0), lt_p=(0, -0.4, 0), R=(0.4, -0.85, -0.1, 0.9), aim=(0.2, -0.6, -0.8),
                 L=(-0.4, -0.85, -0.1, 0.9), feet=stand(0.75)), ease="inout", hold=0.4),
    ], notes="Blades into the ground, the pine bursts up, branches sweep a line, four cuts down it, a launch, chiburi."),
    strike=strike("line", knock="up", power=10, reach=26, width=8),
    motion=dash("VFX_Dash", "IFrameEnd", 26),
    hold_fx=[FX("cracks", anchor="front", dist=10, radius=14, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.1, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== F: The Oar at Ganryujima
F = Move(
    tap=Clip([
        # he sheathes both blades and bows his head: the ground turns to an ink sea
        K(0.4, S(lt=(-8, 0, 0), lt_p=(0, -0.25, 0), head=(-18, 0, 0), R=(-0.45, -0.8, -0.15, 0.62),
                 aim=(0.3, -0.3, 1), L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.6)), ease="inout", hold=0.3,
          fx=[FX("darken", intensity=0.5, dur=6.0),
              FX("field", anchor="feet", radius=60, dur=6.0, color="dark"),
              FX("ring", anchor="feet", radius=58, dur=1.2, width=2.0, color="second")]),
        # down into the phantom rowboat, kneeling
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -1.6, 0), head=(-6, 0, 0), R=(0.3, -0.7, -0.6, 0.8), aim=(0, 0.5, -1),
                  L=(-0.3, -0.7, -0.6, 0.8), feet=kneel("L")), ease="inout", mark=["Teleport", "IFrameStart"],
          fx=[FX("summon", anchor="feet", dist=0, count=1, size=10, dur=3.0, color="dark"),
              FX("trail", anchor="root", dur=2.0, width=3.0, afterimages=4, color="dark")]),
        # two long rowing strokes: reach forward, haul back
        K(0.3, S(lt=(-26, 0, 0), lt_p=(0, -1.5, 0), ut=(-10, 0, 0), R=(0.3, -0.35, -1, 1), aim=(0.1, -0.8, -0.4),
                 L=(-0.3, -0.35, -1, 1), feet=kneel("L")), ease="inout"),
        K(0.38, S(lt=(14, 0, 0), lt_p=(0, -1.6, 0), ut=(10, 0, 0), R=(0.45, -0.4, 0.1, 0.55), aim=(0.1, -0.8, 0.5),
                  L=(-0.45, -0.4, 0.1, 0.55), feet=kneel("L")), ease="inout",
          fx=[FX("ring", anchor="feet", radius=12, dur=0.8, width=1.4, color="dark")]),
        K(0.3, S(lt=(-26, 0, 0), lt_p=(0, -1.5, 0), ut=(-10, 0, 0), R=(0.3, -0.35, -1, 1), aim=(0.1, -0.8, -0.4),
                 L=(-0.3, -0.35, -1, 1), feet=kneel("L")), ease="inout"),
        K(0.38, S(lt=(14, 0, 0), lt_p=(0, -1.6, 0), ut=(10, 0, 0), R=(0.45, -0.4, 0.1, 0.55), aim=(0.1, -0.8, 0.5),
                  L=(-0.45, -0.4, 0.1, 0.55), feet=kneel("L")), ease="inout",
          fx=[FX("ring", anchor="feet", radius=12, dur=0.8, width=1.4, color="dark")]),
        # carving the oar across his knee: three quick strokes of the wakizashi
        K(0.2, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(0.1, -0.3, -0.6, 0.6), feet=kneel("L")), label="gather", hold=0.1),
        K(0.1, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(-0.35, -0.5, -0.5, 0.75), feet=kneel("L")), snap=0.15,
          fx=[FX("burst", anchor="hands", size=0.8, count=8, dur=0.4, color="accent", motif="spark")]),
        K(0.1, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(0.1, -0.3, -0.6, 0.6), feet=kneel("L"))),
        K(0.1, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(-0.4, -0.55, -0.45, 0.78), feet=kneel("L")), snap=0.15,
          fx=[FX("burst", anchor="hands", size=0.8, count=8, dur=0.4, color="accent", motif="spark")]),
        # he rises at the target out of the ink, oar-sword lifted high in both hands
        K(0.45, S(lt=(16, 0, 0), lt_p=(0, 3.6, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.12, 1, 0.3, 0.95),
                  aim=(0, 0.45, 1), L=(-0.12, 1, 0.3, 0.92), feet=air(0.5, 1.0), air=True),
          ease="out", mark=["VFX_Rise", "IFrameEnd"], hold=0.55, tremble=1.6,
          fx=[FX("hero", shape="blade", species="oar", anchor="feet", dist=10, size=48, strike=0.75, dur=2.6,
                 color="main", color2="second"),
              FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.0, color="accent"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.2, color="dark"),
              FX("flash", intensity=0.35, dur=0.2, color="accent")]),
        # ONE overhead blow: all five rings at once
        K(0.16, S(lt=(-40, 0, 0), lt_p=(0, -1.7, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.06, -0.7, -0.75, 1),
                  aim=(0, -0.9, -0.45), L=(-0.06, -0.68, -0.72, 0.98), feet=squat(1.1)),
          ease="in", hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=26, dur=0.9, width=4.0, count=5, color="main"),
              FX("pillar", anchor="front", dist=6, radius=8, height=140, dur=0.9, color="accent"),
              FX("cracks", anchor="front", dist=6, radius=26, dur=2.4, color="second"),
              FX("debris", anchor="front", dist=6, count=26, size=2.2, dur=1.8),
              FX("burst", anchor="front", dist=6, size=8.0, count=50, dur=1.0, color="core"),
              FX("zone", anchor="front", dist=6, radius=26, dur=2.2, dome=True, color="second"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # stay down in the blow while the crater settles, then rise and sheathe
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -1.65, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.06, -0.72, -0.72, 1),
                 aim=(0, -0.9, -0.45), L=(-0.06, -0.7, -0.7, 0.98), feet=squat(1.1)), hold=0.7, tremble=0.8),
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), head=(-10, 0, 0), R=(-0.45, -0.8, -0.15, 0.62), aim=(0.3, -0.3, 1),
                 L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.65)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="second", motif="ink")]),
    ], notes="Bow, kneel into the phantom boat, row twice, carve the oar, rise out of the ink, one overhead blow."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=26, centre=6),
    motion=leap("VFX_Rise", "VFX_Ultimate", 30, 18),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== Awakening: Reigando
AWAKEN = Clip([
    # seiza: he kneels, hands on his knees, head bowed (the cave)
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.95, 0), head=(-16, 0, 0), R=(0.3, -0.6, -0.55, 0.62), aim=(0.3, -0.3, 1),
             L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout", hold=0.7,
      fx=[FX("darken", intensity=0.4, dur=7.5), FX("aura", anchor="root", size=1.6, dur=1.6, color="dark")]),
    # three brush strokes in the air with two fingers: the Void Scroll
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(0.35, 0.3, -0.85, 0.85), rw=(-30, 0, 0),
             aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout"),
    K(0.24, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(-0.25, -0.15, -0.9, 0.85), rw=(-30, 0, 0),
              aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA),
      fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=4, size=14, strike=0.4, dur=5.0,
             color="dark", color2="main")]),
    K(0.24, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(0.35, 0.05, -0.85, 0.85), rw=(-30, 0, 0),
              aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA)),
    K(0.24, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(0.0, -0.45, -0.9, 0.85), rw=(-30, 0, 0),
              aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), hold=0.3),
    # the five rings light behind him one by one: Earth, Water, Fire, Wind, Void (a breath per ring)
    K(0.3, S(lt=(6, 0, 0), lt_p=(0, -1.85, 0), head=(-2, 0, 0), R=(0.3, -0.6, -0.55, 0.62), aim=(0.3, -0.3, 1),
             L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout",
      fx=[FX("ring", anchor="head", radius=3, dur=5.5, width=0.4, air=True, color="second"),
          FX("ring", anchor="head", radius=4, dur=5.2, width=0.4, air=True, color="main", delay=0.3),
          FX("ring", anchor="head", radius=5, dur=4.9, width=0.4, air=True, color="accent", delay=0.6),
          FX("ring", anchor="head", radius=6, dur=4.6, width=0.4, air=True, color="core", delay=0.9),
          FX("ring", anchor="head", radius=7, dur=4.3, width=0.4, air=True, color="dark", delay=1.2)]),
    K(0.3, S(lt=(10, 0, 0), lt_p=(0, -1.8, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.3, -0.6, -0.55, 0.62),
             aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout",
      hold=0.9, tremble=0.5),
    # he floats up out of seiza, robes turning to ink, arms opening
    K(0.9, S(lt=(4, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.8, -0.3, -0.3, 0.9),
             aim=(0.6, -0.6, -0.4), L=(-0.8, -0.3, -0.3, 0.9), feet=air(0.45, 0.3), legs=CROSS_LEGGED, air=True),
      ease="inout", mark="VFX_Windup",
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="dark"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="accent")]),
    # the change: both blades drawn and crossed before his face
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(8, 0, 0), R=(-0.3, 0.8, -0.5, 0.82), aim=(-0.55, 0.8, 0.2),
             L=(0.3, 0.8, -0.5, 0.82), feet=air(0.5, 0.6), air=True), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=0.9, color="core"),
          FX("burst", anchor="root", size=3.2, count=27, dur=1.4, color="dark", motif="ink", delay=0.1),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="second"),
          FX("shake", intensity=1.1, dur=0.7)]),
    # ...ripped apart to his sides: the aura of the Void, held in the air
    K(0.16, S(lt=(6, 0, 0), lt_p=(0, 3.1, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(1, 0.15, -0.2, 1),
              aim=(1, 0.3, -0.1), L=(-1, 0.15, -0.2, 1), feet=air(0.6, 0.5), legs=STAR_AIR, air=True),
      snap=0.12, hold=1.0, tremble=1.2,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="dark"),
          FX("field", anchor="feet", radius=44, dur=2.6, color="main")]),
    # he settles to the ground in the two-sword guard
    K(0.7, S(lt=(-8, 18, 0), lt_p=(0, -0.6, 0), ut=(0, -8, 0), R=(0.35, -0.15, -0.9, 0.75), aim=(-0.15, 0.4, -1),
             L=(-0.25, -0.2, -0.9, 0.7), feet=lunge("L", 1.1)), ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="dark")]),
], notes="Seiza; three brush strokes; five rings light one by one; he floats up in ink, draws both blades; lands.")

KIT = Kit("Musashi", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="Reference kit for the v4 choreography format.")
