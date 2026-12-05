"""Sun Tzu (Historical Element, bare-handed: a war fan in the right hand, the left tucked in his sleeve): All Warfare Is Deception.

A composed scholar-general. He barely moves until he moves completely: still poses, one decisive gesture, then
still again. Every big clip has a lie in it (a fake stagger, a frozen stroke, a drumbeat that never falls).
  M1   war fan: an outward flat cut, a falling cut onto one knee, a rising cut onto one leg, a whirl and smoke shove.
  Z    Feign Inability: a fake posture break, a stagger he holds, a puff of smoke, out behind them with a rising cut.
  X    Fall Like a Thunderbolt: dead still in a low coil, then a flat dart, two cuts and a launch, a crane pose.
  C    Half Across the River: one huge brush stroke along the ground, he waits with folded hands, a single fan flick.
  V    Gongs, Drums, Banners and Flags: four banners flung to the corners, a war drum beaten, one beat withheld.
  F    The Thirteen Chapters: unrolls the scroll, flings it to the sky, writes a character stroke by stroke (one stroke
       frozen as a feint), peeks over the fan for The Use of Spies, rolls the scroll up and bows.
  Awaken  The Fall of Ying: hands behind his back, the seal of Wu stamped into his palm, robe of smoke, five battles.
"""
from powers_v4_lib import *  # noqa: F401,F403

# the left hand at rest: tucked into the right sleeve at the belly
SLEEVE = (0.3, -0.35, -0.45, 0.42)
# the closed fan held upright before his face
FAN_FACE = (-0.05, 0.3, -0.5, 0.48)
# both hands clasped behind the back
BACK_R = (-0.45, -0.8, 0.4, 0.82)
BACK_L = (0.45, -0.8, 0.4, 0.82)

# =========================================================================================== M1: war fan
M1 = [
    # 1. the fan starts at the left shoulder and cuts flat outward to the right, the body unwinding behind it
    Clip([
        K(0.15, S(lt=(-4, 22, 0), lt_p=(0, -0.4, 0), ut=(0, 12, 0), head=(0, -8, 0), R=(-0.55, 0.25, -0.45, 0.62),
                  rw=(0, 0, -40), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.0))),
        K(0.08, S(lt=(-8, -24, 0), lt_p=(0, -0.55, 0), ut=(-2, -12, 0), head=(0, 8, 0), R=(0.95, 0.15, -0.35, 1),
                  rw=(0, 0, 45), L=(-0.35, -0.3, 0.15, 0.5), feet=lunge("R", 1.35)),
          snap=0.18, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=0, spin=-1, width=1.3, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="tip", size=1.2, count=12, dur=0.35, color="second", motif="smoke")]),
        K(0.18, S(lt=(-4, -18, 0), lt_p=(0, -0.48, 0), ut=(0, -8, 0), R=(0.85, 0.05, -0.4, 0.9), rw=(0, 0, 30),
                  L=(-0.3, -0.3, 0.1, 0.5), feet=lunge("R", 1.3)), hold=0.1),
    ], notes="War fan from the left shoulder cut flat out to the right."),
    # 2. drawn up tall with the fan high over the right shoulder, then he drops onto his right knee as it falls
    #    diagonally to the left hip
    Clip([
        K(0.15, S(lt=(10, -16, 0), lt_p=(0, 0.05, 0), ut=(10, -8, 0), head=(10, 0, 0), R=(0.45, 0.9, 0.15, 0.9),
                  rw=(30, 0, 0), L=(-0.6, 0.3, -0.3, 0.85), lw=(0, 0, 0), feet=tiptoe(0.55))),
        K(0.08, S(lt=(-14, 16, 0), lt_p=(0, -0.95, 0), ut=(-10, 10, 0), head=(-4, 0, 0), R=(-0.45, -0.6, -0.6, 1),
                  rw=(-40, 0, 0), L=(-0.45, 0.1, 0.35, 0.6), feet=kneel("R")),
          snap=0.2, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=60, spin=1, width=1.4, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.4, color="main", motif="ink"),
              FX("burst", anchor="feet", size=1.6, count=10, dur=0.5, color="second", motif="smoke")]),
        K(0.2, S(lt=(-10, 12, 0), lt_p=(0, -0.9, 0), ut=(-6, 6, 0), head=(4, 0, 0), R=(-0.4, -0.5, -0.6, 0.92),
                 rw=(-30, 0, 0), L=(-0.45, 0.05, 0.3, 0.6), feet=kneel("R")), hold=0.12),
    ], notes="Drawn up tall, fan high, then dropping onto one knee as it falls diagonally to the left hip."),
    # 3. down into a crouch with the fan by the right knee, then a rising vertical cut up onto one leg (the crane)
    Clip([
        K(0.15, S(lt=(-22, -8, 0), lt_p=(0, -0.8, 0), ut=(-10, -4, 0), head=(14, 0, 0), R=(0.3, -0.85, -0.1, 0.85),
                  rw=(-30, 0, 0), L=(-0.1, 0.1, -0.8, 0.7), lw=(-60, 0, 0), feet=lunge("L", 1.15))),
        K(0.08, S(lt=(12, 8, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.15, 1, -0.25, 1),
                  rw=(50, 0, 0), L=(-0.6, -0.2, -0.3, 0.8), lw=(-20, 0, 0), feet=one_leg("L", 1.0)),
          snap=0.18, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=88, spin=-1, width=1.3, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="tip", size=1.3, count=14, dur=0.4, color="second", motif="smoke")]),
        K(0.2, S(lt=(8, 6, 0), lt_p=(0, 0.0, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.2, 0.85, -0.3, 0.95),
                 rw=(40, 0, 0), L=(-0.6, -0.15, -0.3, 0.8), lw=(-20, 0, 0), feet=one_leg("L", 1.0)), hold=0.15),
    ], notes="Crouch with the fan at the knee, a rising vertical cut up onto one leg."),
    # 4. a low whirl: he turns once with the fan out at arm's length, and comes round into a horse stance snapping it
    #    open edge-on at them - the smoke burst shoves them away
    Clip([
        K(0.1, S(lt=(-6, 26, 0), lt_p=(0, -0.5, 0), ut=(-4, 12, 0), head=(0, -10, 0), R=(-0.4, -0.1, -0.4, 0.5),
                  rw=(0, 0, 0), L=(0.2, -0.2, -0.3, 0.4), lw=(0, 0, 0), feet=wide(0.9))),
        K(0.22, S(lt=(-8, 0, 0), lt_p=(0, -0.62, 0), ut=(-4, 0, 0), head=(0, 0, 0), R=(0.95, 0.05, -0.2, 1),
                  rw=(0, 0, 40), L=(-0.9, 0.0, 0.0, 0.9), lw=(0, 0, 0), feet=wide(1.05)), spin=-360,
          fx=[FX("slash", anchor="root", radius=9, arc=360, tilt=0, spin=-1, width=1.4, dur=0.3, color="second",
                 particles=True, delay=-0.18)]),
        K(0.08, S(lt=(-12, 18, 0), lt_p=(0, -0.8, 0), ut=(-6, 8, 0), head=(4, 0, 0), R=(0.1, 0.15, -1, 1),
                  rw=(-80, 0, 0), L=(-0.45, -0.35, 0.25, 0.5), lw=(0, 0, 0), feet=wide(1.15)),
          snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("cone", anchor="front", length=10, angle=50, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=4, size=3.0, count=30, dur=0.6, color="second", motif="smoke"),
              FX("ring", anchor="front", dist=3, radius=7, width=1.2, dur=0.4, color="accent", air=True),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.24, S(lt=(-6, 12, 0), lt_p=(0, -0.7, 0), ut=(-2, 6, 0), R=(0.3, 0.3, -0.85, 0.9), rw=(-40, 0, 30),
                  L=(-0.4, -0.35, 0.2, 0.5), lw=(0, 0, 0), feet=wide(1.1)), hold=0.1,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.0, color="second", motif="smoke")]),
    ], notes="A low whirl with the fan out, round into a horse stance snapping it open: a smoke burst that pushes."),
]

# =========================================================================================== Z: Feign Inability
Z = Move(
    tap=Clip([
        # the fake: he jolts as if his posture just broke - head snapped back, arms flung, the usual red flash
        K(0.1, S(lt=(16, 10, 0), lt_p=(0, -0.3, 0), ut=(14, 6, 0), head=(18, 8, 0), R=(0.8, 0.2, 0.3, 0.9),
                 rw=(0, 0, 0), L=(-0.8, 0.35, 0.3, 0.9), feet=stand(0.7)),
          snap=0.15, hitstop=0.08,
          fx=[FX("flash", intensity=0.35, dur=0.12, color="main"),
              FX("burst", anchor="root", size=2.6, count=26, dur=0.5, color="main", motif="shard")]),
        # and he sells it: knees buckled, one hand at his chest, the fan hand dangling, swaying - the bait
        K(0.3, S(lt=(-12, -14, 6), lt_p=(0, -0.85, 0), ut=(-12, -6, 8), head=(-18, 10, 10), R=(0.45, -0.85, -0.15, 0.8),
                 rw=(-30, 0, 0), L=(0.3, 0.05, -0.4, 0.42), lw=(0, 0, 0), feet=lunge("L", 0.95)),
          ease="out", label="gather", hold=0.55, tremble=2.2,
          fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.8, color="second", motif="smoke"),
              FX("charge", anchor="root", size=2.4, dur=0.8, color="second")]),
        # struck: he folds into a puff of jade smoke and ink - the husk - and is gone
        K(0.07, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.3, -0.2, -0.4, 0.4),
                  rw=(0, 0, 0), L=(0.3, -0.2, -0.4, 0.4), feet=squat(0.9)),
          hitstop=0.1, mark=["Teleport", "IFrameStart", "VFX_Smoke"],
          fx=[FX("burst", anchor="root", size=5.0, count=44, dur=0.9, color="second", motif="smoke"),
              FX("burst", anchor="root", size=3.0, count=20, dur=0.7, color="dark", motif="ink"),
              FX("flash", intensity=0.2, dur=0.1, color="second")]),
        # out of the smoke behind them, low and wound, the fan cocked at his left hip
        K(0.14, S(lt=(-12, 24, 0), lt_p=(0, -0.75, 0), ut=(-6, 10, 0), head=(4, -6, 0), R=(-0.5, -0.55, -0.2, 0.75),
                  rw=(0, 0, -30), L=(-0.4, 0.1, -0.5, 0.7), lw=(-40, 0, 0), feet=lunge("L", 1.2)),
          mark="IFrameEnd",
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=0.6, color="second", motif="smoke")]),
        # the rising cut, the fan snapping open on the way up: they are thrown into the air
        K(0.08, S(lt=(10, -22, 0), lt_p=(0, -0.2, 0), ut=(10, -10, 0), head=(8, 0, 0), R=(0.65, 0.75, -0.35, 1),
                  rw=(40, 0, 30), L=(-0.6, -0.25, 0.1, 0.7), lw=(0, 0, 0), feet=lunge("L", 1.3)),
          snap=0.2, hitstop=0.12, hit=True, label="release",
          fx=[FX("cone", anchor="front", length=14, angle=70, dur=0.45, color="second"),
              FX("slash", anchor="root", radius=12, arc=200, tilt=-55, spin=1, width=2.0, dur=0.3, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=3.4, count=34, dur=0.7, color="second", motif="smoke"),
              FX("burst", anchor="front", dist=6, size=2.0, count=16, dur=0.6, color="dark", motif="ink"),
              FX("flash", intensity=0.25, dur=0.1, color="accent"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # the follow-through carries him round once, fan held out, smoke spiralling off it
        K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(0, 0, 0), R=(0.9, 0.3, -0.3, 1), rw=(0, 0, 20),
                 L=(-0.85, 0.1, 0.1, 0.9), feet=stand(0.7)), spin=-360,
          fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=8, spin=-1, width=1.2, dur=0.35, color="second",
                 particles=True, delay=-0.22)]),
        # the act is dropped: the fan snaps shut upright before his face, the left hand back in its sleeve
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(4, 0, 0), R=FAN_FACE, rw=(0, 0, 0),
                 L=SLEEVE, lw=(-10, 0, 0), feet=stand(0.6)), snap=0.12),
        K(0.35, S(lt=(3, 0, 0), lt_p=(0, -0.12, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(-0.02, 0.32, -0.52, 0.5),
                  rw=(0, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=stand(0.6)), ease="inout", hold=0.65,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.4, color="second", motif="smoke"),
              FX("burst", anchor="feet", size=2.0, count=12, dur=1.2, color="dark", motif="ink")]),
    ], notes="Fake posture break and a held stagger; struck, he puffs into smoke and steps out behind with a rising cut."),
    strike=strike("cone", knock="up", power=8, reach=14, angle=70),
    motion=teleport("Teleport", 6),
    hold_fx=[FX("burst", anchor="root", size=2.0, count=10, dur=0.4, loop=True, color="second", motif="smoke"),
             FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Fall Like a Thunderbolt
X = Move(
    tap=Clip([
        # dark and impenetrable as night: utterly still in a deep coil, fingertips low and forward, eyes up
        K(0.25, S(lt=(-28, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.35, -0.45, 0.35, 0.7),
                  rw=(0, 0, 0), L=(-0.05, -0.35, -0.85, 0.85), lw=(-60, 0, 0), feet=lunge("L", 1.4)),
          ease="inout", label="gather", hold=0.45, tremble=0.8,
          fx=[FX("darken", intensity=0.5, dur=2.6),
              FX("charge", anchor="root", size=2.6, dur=0.7, color="main"),
              FX("lightning", anchor="root", dist=0, count=3, dur=0.35, color="main")]),
        # and he falls like a thunderbolt: flat out, fan leading, a jade bolt painted in ink behind him
        K(0.07, S(lt=(-50, 0, 0), lt_p=(0, 0.45, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.15, -0.3, -1, 1),
                  rw=(-70, 0, 0), L=(-0.35, -0.55, 0.5, 0.85), lw=(0, 0, 0), legs=DIVE_AIR, air=True),
          snap=0.1, hit=True, mark="VFX_Dash", label="release",
          fx=[FX("trail", dur=0.5, width=4, afterimages=6, color="main"),
              FX("lightning", anchor="front", dist=11, count=4, dur=0.35, color="main"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # cut one, landing: across to the left
        K(0.08, S(lt=(-12, 26, 0), lt_p=(0, -0.55, 0), ut=(-6, 10, 0), head=(4, 0, 0), R=(-0.6, 0.1, -0.75, 1),
                  rw=(0, 0, -50), L=(-0.4, -0.2, 0.3, 0.6), feet=lunge("L", 1.45)),
          hitstop=0.07, hit=True, mark="Impact",
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=10, spin=1, width=1.6, dur=0.25, color="main",
                 particles=True),
              FX("lightning", anchor="front", dist=8, count=3, dur=0.3, color="second")]),
        # cut two: backhand to the right
        K(0.08, S(lt=(-8, -22, 0), lt_p=(0, -0.48, 0), ut=(-4, -10, 0), head=(4, 0, 0), R=(0.85, 0.0, -0.45, 1),
                  rw=(0, 0, 50), L=(-0.35, -0.2, 0.2, 0.6), feet=lunge("L", 1.4)),
          hitstop=0.07, hit=True,
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=-10, spin=-1, width=1.6, dur=0.25, color="main",
                 particles=True)]),
        # cut three: the fan flung straight up, he rises on his toes - thunderclap, the target launched
        K(0.09, S(lt=(10, -6, 0), lt_p=(0, 0.0, 0), ut=(8, 0, 0), head=(15, 0, 0), R=(0.25, 1, -0.2, 1),
                  rw=(60, 0, 0), L=(-0.6, -0.4, 0.1, 0.7), feet=tiptoe(0.6)),
          snap=0.18, hitstop=0.14, hit=True,
          fx=[FX("lightning", anchor="front", dist=6, count=5, dur=0.45, sky=True, color="main"),
              FX("burst", anchor="front", dist=5, size=3.4, count=30, dur=0.6, color="second", motif="bolt"),
              FX("burst", anchor="front", dist=5, size=2.0, count=16, dur=0.6, color="dark", motif="ink"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # and he is still again, on one leg: fan high behind, the left palm out
        K(0.3, S(lt=(4, -10, 0), lt_p=(0, 0.0, 0), ut=(4, -4, 0), head=(4, 0, 0), R=(0.6, 0.7, 0.3, 1),
                 rw=(30, 0, 0), L=(-0.1, 0.1, -0.9, 0.9), lw=(-80, 0, 0), feet=one_leg("L", 1.0)),
          ease="inout", hold=0.75,
          fx=[FX("burst", anchor="root", size=2.2, count=16, dur=1.2, color="main", motif="bolt"),
              FX("burst", anchor="feet", size=2.0, count=12, dur=1.4, color="dark", motif="ink")]),
    ], notes="Dead still in a low coil, then a flat dart, two cuts and a thunderclap launch, still again on one leg."),
    strike=strike("line", knock="up", power=8, reach=22, width=8),
    motion=dash("VFX_Dash", "Impact", 22),
    hold_fx=[FX("lightning", anchor="root", dist=0, count=3, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Half Across the River
C = Move(
    tap=Clip([
        # the fan opens and dips to the ground outside his right foot, loaded like a brush
        K(0.3, S(lt=(-20, -18, 0), lt_p=(0, -0.8, 0), ut=(-10, -10, 0), head=(12, 0, 0), R=(0.75, -0.62, -0.1, 1),
                 rw=(-10, 0, 60), L=(-0.7, 0.35, 0.2, 0.9), lw=(0, 0, 0), feet=wide(1.25)), ease="inout", hold=0.15,
          fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, color="main")]),
        # one huge brush stroke along the ground ahead, right to left: the river of jade ink is laid
        K(0.25, S(lt=(-26, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.05, -0.72, -0.72, 1),
                  rw=(-10, 0, 30), L=(-0.85, 0.3, 0.1, 0.9), lw=(0, 0, 0), feet=wide(1.25)), ease="linear",
          fx=[FX("zone", anchor="front", dist=22, radius=24, dur=3.0, color="main"),
              FX("slash", anchor="root", radius=18, arc=170, tilt=0, spin=1, width=3.0, dur=0.5, color="main",
                 particles=True)]),
        K(0.25, S(lt=(-20, 18, 0), lt_p=(0, -0.8, 0), ut=(-10, 10, 0), head=(12, 0, 0), R=(-0.75, -0.62, -0.35, 1),
                  rw=(-10, 0, 0), L=(-0.8, 0.4, 0.3, 0.9), lw=(0, 0, 0), feet=wide(1.25)), ease="out",
          fx=[FX("burst", anchor="front", dist=14, size=3.4, count=30, dur=1.2, color="main", motif="ink"),
              FX("burst", anchor="front", dist=26, size=3.0, count=20, dur=1.6, color="dark", motif="leaf")]),
        # and he waits - upright, fan shut before his face, head cocked, watching half of them wade in
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(-4, 0, 8), R=FAN_FACE, rw=(0, 0, 0),
                  L=SLEEVE, lw=(-10, 0, 0), feet=stand(0.6)),
          ease="inout", label="gather", hold=0.7, tremble=0.6,
          fx=[FX("burst", anchor="front", dist=22, size=3.0, count=18, dur=1.4, color="second", motif="ink"),
              FX("charge", anchor="hand_r", size=1.6, dur=0.8, color="main")]),
        # one flick: the arm whips out at mid-stream, the fan snaps open - the black wave crests
        K(0.07, S(lt=(-14, 16, 0), lt_p=(0, -0.55, 0), ut=(-6, 8, 0), head=(4, 0, 0), R=(0.25, 0.05, -1, 1),
                  rw=(-20, 0, 70), L=(-0.6, -0.1, 0.4, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.45)),
          snap=0.2, hitstop=0.1, hit=True, mark="VFX_Impact", label="release",
          fx=[FX("hero", shape="wave", anchor="front", dist=22, size=30, strike=0.15, dur=2.6, color="dark",
                 color2="main"),
              FX("burst", anchor="front", dist=22, size=4.0, count=36, dur=0.9, color="main", motif="ink"),
              FX("flash", intensity=0.2, dur=0.1, color="second"),
              FX("shake", intensity=0.4, dur=0.3)]),
        # two smaller wrist flicks: the wave breaks again and again across the middle
        K(0.15, S(lt=(-12, 14, 0), lt_p=(0, -0.52, 0), ut=(-6, 8, 0), R=(0.3, 0.12, -0.95, 1), rw=(-20, 0, 15),
                  L=(-0.6, -0.1, 0.4, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.42)),
          hitstop=0.05, hit=True,
          fx=[FX("ring", anchor="front", dist=22, radius=16, width=2.0, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=22, size=3.0, count=22, dur=0.7, color="dark", motif="ink")]),
        K(0.15, S(lt=(-14, 16, 0), lt_p=(0, -0.55, 0), ut=(-6, 8, 0), R=(0.25, 0.05, -1, 1), rw=(-20, 0, 75),
                  L=(-0.6, -0.1, 0.4, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.45)),
          hitstop=0.06, hit=True,
          fx=[FX("ring", anchor="front", dist=22, radius=20, width=2.4, dur=0.7, color="second"),
              FX("burst", anchor="front", dist=22, size=3.4, count=26, dur=0.8, color="main", motif="ink")]),
        # the fan shut and tapped into his left palm; reeds drift on the ink
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.05, -0.05, -0.55, 0.5),
                  rw=(0, 0, 0), L=(0.15, -0.05, -0.5, 0.45), lw=(-20, 0, 0), feet=stand(0.6)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=20, size=3.0, count=20, dur=1.6, color="second", motif="leaf")]),
    ], notes="One huge brush stroke lays the river; he waits, fan at his face; a single flick crests the ink wave."),
    strike=strike("circle", knock="back", power=10, at="VFX_Impact", radius=23, centre=22),
    hold_fx=[FX("burst", anchor="front", dist=22, size=2.4, count=10, dur=0.4, loop=True, color="main", motif="ink"),
             FX("charge", anchor="hand_r", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Gongs, Drums, Banners and Flags
def _banner(dist):
    return [FX("pillar", anchor="front", dist=dist, radius=3, height=46, dur=0.6, sky=True, color="main"),
            FX("burst", anchor="front", dist=dist, size=2.0, count=14, dur=0.6, color="dark", motif="glyph")]


def _volley():
    return [FX("projectile", anchor="hands", size=3.0, range=36, speed=150, trail=True, impact=True, color="main"),
            FX("ring", anchor="front", dist=20, radius=14, width=1.8, dur=0.6, color="second"),
            FX("shake", intensity=0.35, dur=0.2)]


V = Move(
    tap=Clip([
        # banner one: right hand, wound back high, flung out to the front-right corner
        K(0.12, S(lt=(4, -20, 0), lt_p=(0, -0.3, 0), ut=(4, -10, 0), R=(0.5, 0.6, 0.5, 0.9), rw=(20, 0, 0),
                  L=SLEEVE, lw=(-10, 0, 0), feet=lunge("L", 1.1))),
        K(0.07, S(lt=(-8, 6, 0), lt_p=(0, -0.45, 0), ut=(-4, 4, 0), R=(0.5, 0.3, -0.85, 1), rw=(-30, 0, 0),
                  L=SLEEVE, lw=(-10, 0, 0), feet=lunge("L", 1.3)), snap=0.15, hitstop=0.04, fx=_banner(26)),
        # banner two: the left hand, to the front-left
        K(0.12, S(lt=(4, 20, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), R=(0.4, 0.0, -0.5, 0.6), rw=(0, 0, 0),
                  L=(-0.5, 0.6, 0.5, 0.9), lw=(20, 0, 0), feet=lunge("R", 1.1))),
        K(0.07, S(lt=(-8, -6, 0), lt_p=(0, -0.45, 0), ut=(-4, -4, 0), R=(0.35, -0.2, -0.3, 0.5), rw=(0, 0, 0),
                  L=(-0.5, 0.3, -0.85, 1), lw=(-30, 0, 0), feet=lunge("R", 1.3)), snap=0.15, hitstop=0.04,
          fx=_banner(26)),
        # banners three and four: higher and farther, right then left
        K(0.12, S(lt=(6, -24, 0), lt_p=(0, -0.3, 0), ut=(6, -12, 0), R=(0.6, 0.5, 0.45, 0.9), rw=(20, 0, 0),
                  L=(-0.4, -0.2, -0.3, 0.5), lw=(0, 0, 0), feet=lunge("L", 1.1))),
        K(0.07, S(lt=(-4, 4, 0), lt_p=(0, -0.4, 0), ut=(0, 2, 0), R=(0.75, 0.45, -0.5, 1), rw=(-30, 0, 0),
                  L=(-0.4, -0.2, -0.2, 0.5), feet=lunge("L", 1.3)), snap=0.15, hitstop=0.04, fx=_banner(44)),
        K(0.12, S(lt=(6, 24, 0), lt_p=(0, -0.3, 0), ut=(6, 12, 0), R=(0.4, -0.2, -0.3, 0.5), rw=(0, 0, 0),
                  L=(-0.6, 0.5, 0.45, 0.9), lw=(20, 0, 0), feet=lunge("R", 1.1))),
        K(0.07, S(lt=(-4, -4, 0), lt_p=(0, -0.4, 0), ut=(0, -2, 0), R=(0.4, -0.2, -0.2, 0.5), rw=(0, 0, 0),
                  L=(-0.75, 0.45, -0.5, 1), lw=(-30, 0, 0), feet=lunge("R", 1.3)), snap=0.15, hitstop=0.04,
          fx=_banner(44)),
        # the drum: a wide horse stance, both fists raised like drumsticks, trembling for the first beat
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, -0.65, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.35, 0.85, -0.2, 0.9),
                  rw=(30, 0, 0), L=(-0.35, 0.85, -0.2, 0.9), lw=(30, 0, 0), feet=wide(1.15)),
          ease="inout", label="gather", hold=0.3, tremble=1.4,
          fx=[FX("zone", anchor="front", dist=20, radius=22, dur=3.0, color="main"),
              FX("charge", anchor="hands", size=2.2, dur=0.5, color="second")]),
        # BOOM: the right fist falls - the first two banners snap and a volley streaks across the square
        K(0.08, S(lt=(-12, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.25, -0.15, -0.75, 0.9),
                  rw=(-20, 0, 0), L=(-0.35, 0.85, -0.2, 0.9), lw=(30, 0, 0), feet=wide(1.15)),
          snap=0.2, hitstop=0.08, hit=True, mark="Release", label="release", fx=_volley()),
        # BOOM: the left
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.35, 0.85, -0.2, 0.9),
                 rw=(30, 0, 0), L=(-0.25, -0.15, -0.75, 0.9), lw=(-20, 0, 0), feet=wide(1.15)),
          snap=0.2, hitstop=0.08, hit=True, fx=_volley()),
        # the right rises... and stops. He holds it there, head turned, watching who flinches. The flags snap; nothing.
        K(0.12, S(lt=(2, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), head=(0, -22, 6), R=(0.4, 0.95, -0.1, 0.95),
                  rw=(30, 0, 0), L=(-0.3, 0.3, -0.6, 0.7), lw=(0, 0, 0), feet=wide(1.15)), hold=0.4, tremble=0.6,
          fx=[FX("burst", anchor="front", dist=20, size=2.4, count=16, dur=0.4, color="second", motif="glyph")]),
        # and then it does fall - both fists together: the heaviest beat, the last volley
        K(0.08, S(lt=(-18, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(-6, 0, 0), R=(0.2, -0.25, -0.75, 0.9),
                  rw=(-20, 0, 0), L=(-0.2, -0.25, -0.75, 0.9), lw=(-20, 0, 0), feet=wide(1.2)),
          snap=0.22, hitstop=0.12, hit=True,
          fx=_volley() + [FX("ring", anchor="front", dist=20, radius=22, width=3.0, count=2, dur=0.8, color="main"),
                          FX("flash", intensity=0.25, dur=0.1, color="accent")]),
        # commanding: the fan points at the square, the left hand back in its sleeve
        K(0.26, S(lt=(-2, 10, 0), lt_p=(0, -0.3, 0), ut=(0, 6, 0), head=(4, 0, 0), R=(0.2, 0.15, -1, 1),
                  rw=(-20, 0, 60), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.1)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=20, size=3.4, count=24, dur=1.4, color="second", motif="smoke")]),
    ], notes="Four banners flung to the corners; he beats a war drum with his fists, holds one beat back, then the last."),
    strike=strike("point", knock="down", power=6, at="Release", radius=14, centre=20),
    hold_fx=[FX("ring", anchor="front", dist=20, radius=14, width=0.9, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=2.0, count=10, dur=0.4, loop=True, color="second", motif="smoke")],
)

# =========================================================================================== F: The Thirteen Chapters
def _slip(dist):
    """One bamboo slip slamming down from the sky as a wall of jade light."""
    return [FX("pillar", anchor="front", dist=dist, radius=7, height=120, dur=0.7, sky=True, color="main"),
            FX("burst", anchor="front", dist=dist, size=3.4, count=22, dur=0.8, color="dark", motif="glyph"),
            FX("shake", intensity=0.3, dur=0.2)]


F = Move(
    tap=Clip([
        # he draws the bound scroll out of his sleeve, both hands together at the chest, head bowed
        K(0.4, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 0, 0), head=(-14, 0, 0), R=(-0.15, 0.0, -0.55, 0.45),
                 rw=(0, 0, 0), L=(0.15, 0.0, -0.55, 0.45), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.25,
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("field", anchor="feet", radius=70, dur=6.0, color="main"),
              FX("charge", anchor="hands", size=2.4, dur=0.6, color="second")]),
        # and unrolls it: the arms open wide in front of him, slip after slip of bamboo
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(0.85, 0.05, -0.5, 1),
                 rw=(0, 0, 0), L=(-0.85, 0.05, -0.5, 1), lw=(0, 0, 0), feet=wide(0.95)), ease="out", hold=0.4,
          tremble=0.6,
          fx=[FX("burst", anchor="front", dist=3, size=3.4, count=30, dur=1.0, color="main", motif="glyph")]),
        # he flings it into the sky: it unrolls across the clouds
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(18, 0, 0), R=(0.3, 1, -0.1, 1),
                  rw=(0, 0, 0), L=(-0.3, 1, -0.1, 1), lw=(0, 0, 0), feet=tiptoe(0.6)),
          snap=0.15, hitstop=0.08, mark="VFX_Scroll",
          fx=[FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="main"),
              FX("burst", anchor="head", size=4.0, count=40, dur=1.4, color="main", motif="glyph"),
              FX("flash", intensity=0.3, dur=0.12, color="second")]),
        # he writes, the closed fan as his brush. Stroke one, the horizontal: left to right
        K(0.16, S(lt=(-4, 14, 0), lt_p=(0, -0.35, 0), ut=(-2, 8, 0), head=(6, 0, 0), R=(-0.4, 0.45, -0.8, 0.95),
                  rw=(-20, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.1))),
        K(0.1, S(lt=(-6, -14, 0), lt_p=(0, -0.42, 0), ut=(-2, -8, 0), head=(6, 0, 0), R=(0.7, 0.4, -0.6, 1),
                 rw=(-20, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.2)),
          snap=0.12, hitstop=0.06, hit=True, fx=_slip(20)),
        # stroke two, the vertical: from high straight down, bending deep into the right leg
        K(0.15, S(lt=(4, -6, 0), lt_p=(0, -0.3, 0), ut=(6, -4, 0), head=(10, 0, 0), R=(0.25, 0.95, -0.3, 1),
                  rw=(20, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.2))),
        K(0.1, S(lt=(-20, -6, 0), lt_p=(0, -0.65, 0), ut=(-8, -4, 0), head=(0, 0, 0), R=(0.2, -0.5, -0.85, 1),
                 rw=(-40, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.35)),
          snap=0.15, hitstop=0.06, hit=True, fx=_slip(32)),
        # stroke three, the left-falling sweep: high right down to low left, stepping through
        K(0.15, S(lt=(4, -18, 0), lt_p=(0, -0.35, 0), ut=(6, -10, 0), head=(8, 0, 0), R=(0.6, 0.8, -0.3, 1),
                  rw=(20, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.15))),
        K(0.1, S(lt=(-14, 22, 0), lt_p=(0, -0.55, 0), ut=(-6, 10, 0), head=(0, 0, 0), R=(-0.6, -0.4, -0.65, 1),
                 rw=(-30, 0, 0), L=(-0.45, -0.1, 0.3, 0.5), lw=(0, 0, 0), feet=lunge("R", 1.3)),
          snap=0.15, hitstop=0.06, hit=True, fx=_slip(44)),
        # the brush rises for stroke four... and freezes. The feint: nothing falls; he waits, head tilted
        K(0.2, S(lt=(6, -4, 0), lt_p=(0, -0.3, 0), ut=(8, -2, 0), head=(6, -14, 8), R=(0.15, 0.9, -0.4, 1),
                 rw=(20, 0, 0), L=(-0.2, 0.1, -0.7, 0.6), lw=(-80, 0, 0), feet=lunge("R", 1.15)),
          ease="out", hold=0.45, tremble=0.5,
          fx=[FX("burst", anchor="front", dist=50, size=2.6, count=14, dur=0.5, color="second", motif="glyph")]),
        # stroke four, the right-falling sweep: down to the right, deep
        K(0.1, S(lt=(-16, -24, 0), lt_p=(0, -0.6, 0), ut=(-8, -12, 0), head=(0, 0, 0), R=(0.75, -0.45, -0.5, 1),
                 rw=(-30, 0, 0), L=(-0.3, -0.2, 0.2, 0.5), lw=(0, 0, 0), feet=lunge("R", 1.4)),
          snap=0.18, hitstop=0.06, hit=True, fx=_slip(56)),
        # stroke five, the dot: a short sharp stab down with the wrist
        K(0.12, S(lt=(-10, -6, 0), lt_p=(0, -0.5, 0), ut=(-6, -4, 0), head=(-4, 0, 0), R=(0.1, -0.35, -0.9, 1),
                  rw=(-60, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.25)),
          snap=0.2, hitstop=0.06, hit=True, fx=_slip(64)),
        # stroke six, the hook: flicked up and out
        K(0.1, S(lt=(4, -12, 0), lt_p=(0, -0.3, 0), ut=(6, -8, 0), head=(8, 0, 0), R=(0.45, 0.55, -0.7, 1),
                 rw=(40, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.15)),
          snap=0.18, hitstop=0.06, hit=True, fx=_slip(70)),
        # The Use of Spies: he opens the fan across his lower face and looks over it - a long, knowing look
        K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.25, 0), ut=(0, 0, 0), head=(-4, 0, 0), R=(-0.05, 0.35, -0.45, 0.4),
                 rw=(-80, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=stand(0.65)), ease="inout", hold=0.45,
          fx=[FX("hero", shape="eye", anchor="front", dist=35, size=40, strike=0.65, dur=3.6, color="main",
                 color2="accent"),
              FX("charge", anchor="hand_r", size=2.6, dur=0.6, color="accent")]),
        # the fan snaps shut and points: the last slip writes itself over every one he deceived
        K(0.1, S(lt=(-6, 12, 0), lt_p=(0, -0.4, 0), ut=(-4, 6, 0), head=(4, 0, 0), R=(0.2, 0.1, -1, 1),
                 rw=(-10, 0, 0), L=SLEEVE, lw=(-10, 0, 0), feet=lunge("R", 1.25)),
          snap=0.2, hitstop=0.2, hit=True, mark=["VFX_Ultimate", "Impact"],
          fx=[FX("pillar", anchor="front", dist=35, radius=12, height=160, dur=1.0, sky=True, color="core"),
              FX("ring", anchor="feet", radius=70, width=4.0, count=3, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=35, size=6.0, count=50, dur=1.2, color="main", motif="glyph"),
              FX("flash", intensity=0.6, dur=0.2, color="core"),
              FX("shake", intensity=0.85, dur=0.5)]),
        # he rolls the scroll up, hands circling each other at his chest
        K(0.2, S(lt=(0, 0, 0), lt_p=(0, -0.25, 0), ut=(0, 0, 0), head=(-6, 0, 0), R=(-0.1, 0.1, -0.5, 0.45),
                 rw=(0, 0, 0), L=(0.2, -0.1, -0.55, 0.45), lw=(0, 0, 0), feet=stand(0.6)), ease="inout"),
        K(0.2, S(lt=(0, 0, 0), lt_p=(0, -0.25, 0), ut=(0, 0, 0), head=(-6, 0, 0), R=(-0.1, -0.1, -0.55, 0.45),
                 rw=(0, 0, 0), L=(0.2, 0.1, -0.5, 0.45), lw=(0, 0, 0), feet=stand(0.6)), ease="inout"),
        # and bows from the waist, hands joined inside his sleeves
        K(0.4, S(lt=(-30, 0, 0), lt_p=(0, -0.35, 0), ut=(-8, 0, 0), head=(-12, 0, 0), R=(-0.1, -0.1, -0.55, 0.4),
                 rw=(0, 0, 0), L=(0.1, -0.1, -0.55, 0.4), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.8, color="main", motif="glyph")]),
        K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(-0.1, -0.1, -0.55, 0.4),
                 rw=(0, 0, 0), L=(0.1, -0.1, -0.55, 0.4), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.5),
    ], notes="Unrolls the scroll, flings it skyward, writes six strokes (one frozen as a feint), Use of Spies, bows."),
    strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=70),
)

# =========================================================================================== Awakening: The Fall of Ying
AWAKEN = Clip([
    # hands clasped behind his back, he surveys the field, first one way
    K(0.6, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(4, -25, 0), R=BACK_R, rw=(0, 0, 0), L=BACK_L,
             lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.6, dur=9.0),
          FX("burst", anchor="feet", size=3.0, count=20, dur=1.6, color="second", motif="smoke")]),
    # ...then the other
    K(0.5, S(lt=(2, 0, 0), lt_p=(0, -0.12, 0), ut=(4, 0, 0), head=(4, 25, 0), R=BACK_R, rw=(0, 0, 0), L=BACK_L,
             lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.4),
    # the seal of Wu: the right fist raised, the left palm open flat at his chest to receive it
    K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(-0.05, 0.35, -0.5, 0.55),
              rw=(20, 0, 0), L=(0.2, -0.05, -0.5, 0.5), lw=(-90, 0, 0), feet=stand(0.65)),
      ease="inout", hold=0.3, tremble=1.2, mark="VFX_Windup",
      fx=[FX("charge", anchor="hand_r", size=3.0, dur=0.7, color="accent")]),
    # STAMP - fist into palm: the seal glows, and the ghost army of Wu rises behind him
    K(0.1, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(0.1, -0.05, -0.5, 0.5),
             rw=(-10, 0, 0), L=(0.2, -0.12, -0.5, 0.5), lw=(-90, 0, 0), feet=stand(0.7)),
      snap=0.2, hitstop=0.25, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("hero", shape="army", species="ghosts", anchor="feet", dist=0, size=40, strike=0.3, dur=5.0,
             color="second", color2="accent"),
          FX("flash", intensity=0.8, dur=0.3, color="second"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="second"),
          FX("burst", anchor="hands", size=4.0, count=40, dur=1.0, color="accent", motif="glyph"),
          FX("shake", intensity=0.9, dur=0.6)]),
    # his robe becomes living smoke: arms open and down, sleeves billowing, chest lifted
    K(0.4, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.85, -0.35, -0.1, 1), rw=(0, 0, 0),
             L=(-0.85, -0.35, -0.1, 1), lw=(0, 0, 0), feet=wide(0.8)), ease="out", hold=0.5, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.4, dur=6.0, persist=True, color="second"),
          FX("burst", anchor="root", size=5.0, count=50, dur=1.6, color="second", motif="smoke"),
          FX("burst", anchor="root", size=3.0, count=26, dur=1.6, color="dark", motif="glyph")]),
    # one slow turn, the smoke wheeling off him
    K(0.8, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.9, -0.2, -0.1, 1), rw=(0, 0, 0),
             L=(-0.9, -0.2, -0.1, 1), lw=(0, 0, 0), feet=wide(0.8)), ease="inout", spin=-360,
      fx=[FX("cyclone", anchor="root", radius=12, height=14, dur=1.0, color="second", delay=-0.6)]),
    # five battles, five commands. One: the fan points out to the front-right
    K(0.18, S(lt=(-4, -14, 0), lt_p=(0, -0.4, 0), ut=(-2, -8, 0), head=(0, 8, 0), R=(0.6, 0.25, -0.8, 1),
              rw=(-20, 0, 40), L=(-0.4, -0.25, 0.1, 0.6), lw=(0, 0, 0), feet=lunge("R", 1.2)),
      snap=0.15, hitstop=0.06, hold=0.15,
      fx=[FX("pillar", anchor="front", dist=15, radius=5, height=80, dur=0.7, sky=True, color="main"),
          FX("ring", anchor="front", dist=15, radius=10, width=1.6, dur=0.6, color="second")]),
    # two: a low sweep across to the left
    K(0.18, S(lt=(-12, 14, 0), lt_p=(0, -0.55, 0), ut=(-6, 8, 0), head=(-4, 0, 0), R=(-0.45, -0.35, -0.8, 1),
              rw=(-20, 0, 0), L=(-0.4, -0.15, 0.3, 0.6), lw=(0, 0, 0), feet=lunge("R", 1.25)),
      snap=0.15, hitstop=0.06, hold=0.15,
      fx=[FX("pillar", anchor="front", dist=25, radius=5, height=90, dur=0.7, sky=True, color="main"),
          FX("slash", anchor="root", radius=14, arc=170, tilt=0, spin=1, width=2.0, dur=0.35, color="second",
             particles=True)]),
    # three: the fan raised straight up
    K(0.18, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(14, 0, 0), R=(0.2, 1, -0.15, 1), rw=(30, 0, 0),
              L=(-0.4, -0.3, 0.1, 0.6), lw=(0, 0, 0), feet=stand(0.7)),
      snap=0.15, hitstop=0.06, hold=0.15,
      fx=[FX("pillar", anchor="front", dist=35, radius=6, height=100, dur=0.7, sky=True, color="main"),
          FX("burst", anchor="tip", size=2.4, count=20, dur=0.6, color="accent", motif="star")]),
    # four: a low cut down to the right in a wide stance
    K(0.18, S(lt=(-14, -16, 0), lt_p=(0, -0.62, 0), ut=(-6, -8, 0), head=(0, 0, 0), R=(0.7, -0.55, -0.4, 1),
              rw=(-30, 0, 0), L=(-0.4, -0.2, 0.2, 0.6), lw=(0, 0, 0), feet=wide(1.05)),
      snap=0.15, hitstop=0.06, hold=0.15,
      fx=[FX("pillar", anchor="front", dist=45, radius=6, height=110, dur=0.7, sky=True, color="main"),
          FX("cracks", anchor="front", dist=12, radius=14, dur=1.6, color="second")]),
    # five, Ying: both hands drive forward together, the fan at the head of them
    K(0.18, S(lt=(-10, 10, 0), lt_p=(0, -0.5, 0), ut=(-6, 4, 0), head=(4, 0, 0), R=(0.1, 0.1, -1, 1), rw=(-60, 0, 0),
              L=(0.2, 0.08, -0.9, 0.9), lw=(-60, 0, 0), feet=lunge("R", 1.35)),
      snap=0.2, hitstop=0.12, hold=0.25,
      fx=[FX("pillar", anchor="front", dist=55, radius=9, height=140, dur=0.9, sky=True, color="core"),
          FX("ring", anchor="feet", radius=40, width=3.0, count=2, dur=0.9, color="second"),
          FX("flash", intensity=0.35, dur=0.12, color="accent"),
          FX("shake", intensity=0.6, dur=0.35)]),
    # the arms come down...
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.25, -1, 0.0, 0.9), rw=(0, 0, 0),
             L=(-0.25, -1, 0.0, 0.9), lw=(0, 0, 0), feet=stand(0.6)), ease="inout"),
    # ...and behind his back again. Still. The city has fallen.
    K(0.45, S(lt=(2, 0, 0), lt_p=(0, -0.12, 0), ut=(4, 0, 0), head=(8, 0, 0), R=BACK_R, rw=(0, 0, 0), L=BACK_L,
              lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=1.0,
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=2.0, color="second", motif="smoke"),
          FX("burst", anchor="feet", size=2.4, count=16, dur=2.0, color="dark", motif="glyph")]),
], notes="Hands behind his back surveying; the seal of Wu stamped into his palm; a robe of smoke; five commands; still.")

KIT = Kit("Sun Tzu", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="Scholar-general: still, then one decisive gesture, then still. Fan in the right hand, left hand in sleeve.")
