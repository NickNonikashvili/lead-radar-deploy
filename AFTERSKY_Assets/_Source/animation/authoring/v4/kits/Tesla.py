"""Tesla (Historical Element, bare-handed: palms, fingertips and current): Plus and Minus.

A precise, upright gentleman-inventor: open palms, pointing fingers, arcs between his hands; tidy even after a blast.
  M1   arc jabs: a right palm, a rising left palm to the chin, a double palm from a horse stance, a forked spark.
  Z    War of the Currents: finger to the sky catches lightning, whips down to fire, recoil, a flick, tugs his lapels.
  X    Earthquake Machine: lifts the oscillator, slams it down, cranks it twice, springs off the third pulse, ears covered.
  C    Rotating Magnetic Field: the Budapest vision - draws a circle in the air, frames it, rolls his arms like a motor.
  V    World Wireless System: palm flat on the earth, lifts the tower out of the ground, conducts four pulses, arms folded.
  F    Teleforce: rises on a column of current, cups the charge to his chest, fires the beam, sweeps it, breaks it.
  Awaken  The White Pigeon's Light: the pigeon in his cupped hand, lifted into the light, arcs crawl over him, he floats.
"""
from powers_v4_lib import *  # noqa: F401,F403

# straight legs for floating (no tuck: he levitates like a man standing on a column of current)
FLOAT_LEGS = {"RightUpperLeg": (-4, 0, 3), "RightLowerLeg": (-10, 0, 0), "RightFoot": (-20, 0, 0),
              "LeftUpperLeg": (-4, 0, -3), "LeftLowerLeg": (-10, 0, 0), "LeftFoot": (-20, 0, 0)}

# =========================================================================================== M1: arc jabs
M1 = [
    # 1. right palm strike, straight, wrist flicked so the palm hits flat
    Clip([
        K(0.12, S(lt=(0, -26, 0), lt_p=(0, -0.45, 0), ut=(0, -10, 0), R=(0.35, -0.15, 0.45, 0.5), rw=(-20, 0, 0),
                  L=(-0.2, -0.1, -0.8, 0.6), lw=(-40, 0, 0), feet=lunge("L", 1.0))),
        K(0.07, S(lt=(-12, 22, 0), lt_p=(0, -0.62, 0), ut=(-4, 10, 0), R=(0.05, 0.1, -1, 1), rw=(-75, 0, 0),
                  L=(-0.4, -0.2, 0.2, 0.5), lw=(-20, 0, 0), feet=lunge("L", 1.45)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.3, color="main", motif="bolt"),
              FX("lightning", anchor="front", dist=10, count=4, dur=0.3, color="main")]),
        K(0.16, S(lt=(-6, 16, 0), lt_p=(0, -0.52, 0), ut=(0, 6, 0), R=(0.15, 0.05, -0.85, 0.85), rw=(-60, 0, 0),
                  L=(-0.35, -0.2, -0.2, 0.5), feet=lunge("L", 1.35)), hold=0.08),
    ], notes="A straight right palm strike, wrist flicked palm-forward."),
    # 2. the left palm rises from the hip to the chin, the body turning the other way
    Clip([
        K(0.13, S(lt=(-6, 16, 0), lt_p=(0, -0.5, 0), ut=(-4, 12, 0), R=(0.3, 0.1, -0.6, 0.55), rw=(-30, 0, 0),
                  L=(-0.3, -0.75, -0.3, 0.8), lw=(-10, 0, 0), feet=lunge("R", 1.0))),
        K(0.08, S(lt=(6, -26, 0), lt_p=(0, -0.3, 0), ut=(8, -12, 0), head=(6, 0, 0), L=(-0.05, 0.6, -0.85, 1),
                  lw=(-85, 0, 0), R=(0.4, -0.3, 0.2, 0.5), rw=(-20, 0, 0), feet=lunge("R", 1.3)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="hand_l", size=1.2, count=12, dur=0.3, color="second", motif="bolt"),
              FX("lightning", anchor="front", dist=10, count=4, dur=0.3, color="second")]),
        K(0.16, S(lt=(2, -20, 0), lt_p=(0, -0.4, 0), ut=(4, -8, 0), L=(-0.1, 0.45, -0.8, 0.85), lw=(-70, 0, 0),
                  R=(0.35, -0.3, -0.2, 0.5), feet=lunge("R", 1.2)), hold=0.08),
    ], notes="A rising left palm to the chin, from the hip, the body turning against it."),
    # 3. both palms together from a horse stance, low into the belly
    Clip([
        K(0.13, S(lt=(4, 0, 0), lt_p=(0, -0.7, 0), ut=(6, 0, 0), R=(0.35, -0.4, 0.3, 0.5), rw=(-20, 0, 0),
                  L=(-0.35, -0.4, 0.3, 0.5), lw=(-20, 0, 0), feet=wide(1.1)), hold=0.04, tremble=1.0),
        K(0.08, S(lt=(-18, 0, 0), lt_p=(0, -0.92, 0), ut=(-8, 0, 0), R=(0.12, -0.35, -1, 1), rw=(-80, 0, 0),
                  L=(-0.12, -0.35, -1, 1), lw=(-80, 0, 0), feet=wide(1.2)),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="hands", size=1.6, count=16, dur=0.35, color="main", motif="spark"),
              FX("cone", anchor="front", length=10, angle=30, dur=0.25, color="second")]),
        K(0.16, S(lt=(-10, 0, 0), lt_p=(0, -0.82, 0), ut=(-4, 0, 0), R=(0.15, -0.35, -0.85, 0.85), rw=(-60, 0, 0),
                  L=(-0.15, -0.35, -0.85, 0.85), lw=(-60, 0, 0), feet=wide(1.15)), hold=0.08),
    ], notes="Both palms driven low together from a wide horse stance."),
    # 4. the forked spark: arms crossed at the chest, then flung apart at two targets, fingers spread
    Clip([
        K(0.15, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), head=(-6, 0, 0), R=(-0.6, 0.2, -0.55, 0.55),
                  rw=(0, 0, 0), L=(0.6, 0.2, -0.55, 0.55), lw=(0, 0, 0), feet=stand(0.7)), hold=0.06, tremble=1.6,
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.25, color="main")]),
        K(0.08, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.65, 0.15, -0.75, 1),
                  rw=(-50, 0, 20), L=(-0.65, 0.15, -0.75, 1), lw=(-50, 0, -20), feet=wide(0.9)),
          snap=0.22, hitstop=0.12, hit=True,
          fx=[FX("lightning", anchor="front", dist=14, count=5, dur=0.4, color="main"),
              FX("lightning", anchor="front", dist=10, count=4, dur=0.4, color="second", delay=0.06),
              FX("burst", anchor="hands", size=2.0, count=22, dur=0.45, color="accent", motif="bolt"),
              FX("flash", intensity=0.2, dur=0.1, color="core"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), R=(0.7, 0.05, -0.65, 0.92), rw=(-40, 0, 20),
                 L=(-0.7, 0.05, -0.65, 0.92), lw=(-40, 0, -20), feet=wide(0.9)), hold=0.25, tremble=0.8),
    ], notes="Arms crossed at the chest, then flung apart at two targets: the forked spark."),
]

# =========================================================================================== Z: War of the Currents
Z = Move(
    tap=Clip([
        # a step back, right finger raised to the sky like a coil tip, the left palm out as a sight: lightning finds him
        K(0.3, S(lt=(6, 18, 0), lt_p=(0, -0.35, 0), ut=(6, 6, 0), head=(4, 0, 0), R=(0.1, 1, 0.05, 1), rw=(0, 0, 0),
                 L=(-0.1, 0.2, -1, 0.92), lw=(-70, 0, 0), feet=lunge("L", 1.0)),
          ease="inout", label="gather", hold=0.35, tremble=1.6,
          fx=[FX("lightning", anchor="root", dist=0, count=4, dur=0.4, sky=True, color="main"),
              FX("charge", anchor="hand_r", size=2.4, dur=0.6, color="main")]),
        # the arm whips down to point: the bolt cracks out 45 studs
        K(0.08, S(lt=(-14, 22, 0), lt_p=(0, -0.62, 0), ut=(-6, 10, 0), R=(0.05, 0.05, -1, 1), rw=(-10, 0, 0),
                  L=(-0.3, 0.0, -0.4, 0.45), feet=lunge("L", 1.5)),
          snap=0.2, hitstop=0.12, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.4, range=45, speed=220, trail=True, impact=True, color="main"),
              FX("lightning", anchor="front", dist=22, count=5, dur=0.4, color="main"),
              FX("flash", intensity=0.25, dur=0.1, color="core"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # the recoil throws him back a step, arm kicked up
        K(0.14, S(lt=(12, 14, 0), lt_p=(0, -0.35, 0), ut=(10, 6, 0), head=(2, 0, 0), R=(0.2, 0.6, -0.75, 0.9),
                  rw=(20, 0, 0), L=(-0.4, -0.3, 0.1, 0.5), feet=stand(0.75)), hitstop=0.05,
          fx=[FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.4, color="main", motif="spark")]),
        # a flick of the left fingers: a second, violet bolt of the other polarity
        K(0.09, S(lt=(-8, -24, 0), lt_p=(0, -0.5, 0), ut=(-2, -12, 0), R=(0.4, -0.2, 0.1, 0.5), rw=(-20, 0, 0),
                  L=(-0.05, 0.05, -1, 1), lw=(-65, 0, 0), feet=lunge("R", 1.2)),
          snap=0.15, hitstop=0.08, hit=True,
          fx=[FX("projectile", anchor="hand_l", size=2.6, range=40, speed=200, trail=True, color="second"),
              FX("lightning", anchor="front", dist=16, count=4, dur=0.35, color="second")]),
        # he tugs his lapels straight, chin up, as the sparks die
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(-0.25, 0.15, -0.55, 0.45),
                 rw=(10, 0, 0), L=(0.25, 0.15, -0.55, 0.45), lw=(10, 0, 0), feet=stand(0.6)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="root", size=2.0, count=16, dur=1.2, color="accent", motif="spark")]),
    ], notes="Finger to the sky catches lightning, whips down to fire 45 studs, recoil, a violet flick, tugs his lapels."),
    strike=strike("line", knock="back", power=9, reach=45, width=4, at="Release"),
    hold_fx=[FX("charge", anchor="hand_r", size=2.2, dur=0.4, loop=True, color="main"),
             FX("lightning", anchor="root", dist=0, count=3, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Earthquake Machine
X = Move(
    tap=Clip([
        # the brass oscillator hoisted overhead on his toes
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.25, 0.9, -0.25, 0.85),
                 rw=(30, 0, 0), L=(-0.25, 0.9, -0.25, 0.85), lw=(30, 0, 0), feet=tiptoe(0.6)),
          ease="inout", label="gather", hold=0.25, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.5, color="main")]),
        # SLAM: down into a squat, both hands driving it into the floor - pulse one
        K(0.12, S(lt=(-40, 0, 0), lt_p=(0, -1.05, 0), ut=(-14, 0, 0), head=(12, 0, 0), R=(0.2, -0.85, -0.5, 1),
                  rw=(-30, 0, 0), L=(-0.2, -0.85, -0.5, 1), lw=(-30, 0, 0), feet=squat(1.05)),
          ease="in", hitstop=0.14, hit=True, label="release",
          fx=[FX("ring", anchor="feet", radius=22, width=2.4, dur=0.7, color="second"),
              FX("cracks", anchor="feet", radius=14, dur=1.6, color="main"),
              FX("burst", anchor="front", dist=2, size=2.4, count=24, dur=0.5, color="main", motif="spark"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he cranks it: the right hand turns the handle, the left steadies the drum - pulse two
        K(0.16, S(lt=(-30, 10, 0), lt_p=(0, -1.0, 0), ut=(-10, 6, 0), head=(10, 0, 0), R=(0.45, -0.4, -0.45, 0.85),
                  rw=(-20, 0, 0), L=(-0.15, -0.8, -0.55, 0.95), lw=(-30, 0, 0), feet=squat(1.05)), ease="inout"),
        K(0.16, S(lt=(-32, 4, 0), lt_p=(0, -1.02, 0), ut=(-12, 2, 0), head=(10, 0, 0), R=(0.3, -0.75, -0.3, 0.85),
                  rw=(-20, 0, 0), L=(-0.15, -0.8, -0.55, 0.95), lw=(-30, 0, 0), feet=squat(1.05)), ease="inout",
          hitstop=0.1, hit=True,
          fx=[FX("ring", anchor="feet", radius=22, width=2.4, dur=0.7, color="accent"),
              FX("shake", intensity=0.45, dur=0.3)]),
        K(0.16, S(lt=(-30, 10, 0), lt_p=(0, -1.0, 0), ut=(-10, 6, 0), head=(10, 0, 0), R=(0.45, -0.4, -0.45, 0.85),
                  rw=(-20, 0, 0), L=(-0.15, -0.8, -0.55, 0.95), lw=(-30, 0, 0), feet=squat(1.05)), ease="inout"),
        # the third pulse: he springs up and back off it as the whole circle launches
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 1.6, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.7, 0.7, 0.0, 1),
                  rw=(0, 0, 0), L=(-0.7, 0.7, 0.0, 1), lw=(0, 0, 0), feet=air(0.6, 0.9), air=True),
          snap=0.1, hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="feet", radius=22, width=3.2, count=3, dur=0.9, color="second"),
              FX("spikes", anchor="feet", pattern="ring", length=22, count=10, height=8, dur=1.0, color="main"),
              FX("debris", anchor="feet", dist=0, count=20, size=1.8, dur=1.4),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.75, dur=0.5)]),
        # down again in a crouch, hands clapped over his ears while the floor hums
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-12, 0, 0), R=(-0.1, 1, 0.05, 0.45),
                  rw=(0, 0, 0), L=(0.1, 1, 0.05, 0.45), lw=(0, 0, 0), feet=wide(0.95, 0.2)),
          ease="in", mark="Land", hold=0.5, tremble=1.2,
          fx=[FX("burst", anchor="feet", size=3.0, count=24, dur=1.4, color="accent", motif="dust")]),
    ], notes="Lifts the oscillator, slams it down, cranks it twice, springs off the third pulse, covers his ears."),
    strike=strike("circle", knock="up", power=10, radius=22),
    hold_fx=[FX("ring", anchor="feet", radius=12, width=0.9, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Rotating Magnetic Field
_ROLL_A = S(lt=(-6, 18, 0), lt_p=(0, -0.65, 0), ut=(-4, 10, 0), R=(-0.1, 0.25, -0.85, 0.7), rw=(-30, 0, 0),
            L=(0.1, -0.25, -0.85, 0.7), lw=(-30, 0, 0), feet=wide(1.0))
_ROLL_B = S(lt=(-6, -18, 0), lt_p=(0, -0.65, 0), ut=(-4, -10, 0), R=(-0.1, -0.25, -0.85, 0.7), rw=(-30, 0, 0),
            L=(0.1, 0.25, -0.85, 0.7), lw=(-30, 0, 0), feet=wide(1.0))
C = Move(
    tap=Clip([
        # the vision in the park: forefinger raised, left hand behind his back, reciting
        K(0.35, S(lt=(2, 8, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.2, 0.6, -0.75, 0.8),
                  rw=(0, 0, 0), L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="inout", hold=0.2,
          fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.5, color="main")]),
        # he draws the circle in the air with the fingertip
        K(0.15, S(lt=(2, 14, 0), lt_p=(0, -0.22, 0), ut=(6, 4, 0), R=(-0.5, 0.3, -0.85, 0.9), rw=(0, 0, 0),
                  L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="linear",
          fx=[FX("hero", shape="emblem", species="gear", anchor="feet", dist=18, size=24, strike=0.5, dur=3.4,
                 color="main", color2="second")]),
        K(0.15, S(lt=(0, 8, 0), lt_p=(0, -0.26, 0), ut=(4, 0, 0), R=(-0.05, -0.3, -0.95, 0.95), rw=(0, 0, 0),
                  L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="linear"),
        K(0.15, S(lt=(2, 0, 0), lt_p=(0, -0.22, 0), ut=(6, -4, 0), R=(0.5, 0.2, -0.85, 0.95), rw=(0, 0, 0),
                  L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="linear"),
        # both palms frame the turning field, trembling as it spins up
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), R=(0.35, 0.05, -0.9, 0.85), rw=(-10, 0, 40),
                 L=(-0.35, 0.05, -0.9, 0.85), lw=(-10, 0, -40), feet=wide(1.0)),
          label="gather", hold=0.3, tremble=1.6,
          fx=[FX("zone", anchor="front", dist=18, radius=24, dur=3.0, color="second"),
              FX("ring", anchor="front", dist=18, radius=24, width=1.6, dur=0.6, color="main")]),
        # the motor: his forearms roll round each other, the body rocking with it - the field turns
        K(0.14, _ROLL_A, ease="inout", hit=True, label="release",
          fx=[FX("cyclone", anchor="front", dist=18, radius=20, height=10, dur=1.0, color="main")]),
        K(0.14, _ROLL_B, ease="inout"),
        K(0.14, _ROLL_A, ease="inout", hit=True),
        K(0.14, _ROLL_B, ease="inout"),
        # a full dynamo turn, arms out, sparks lashing
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), R=(1, 0.1, -0.15, 1), rw=(0, 0, 0), L=(-1, 0.1, -0.15, 1),
                 lw=(0, 0, 0), feet=wide(1.0)), spin=-360, hit=(-0.22, 0.0),
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=4, spin=-1, width=1.4, dur=0.35, color="second",
                 particles=True, delay=-0.25)]),
        # he clenches both fists and yanks them to his chest: every charge inside is struck at once
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(-0.15, 0.05, -0.55, 0.42),
                 rw=(20, 0, 0), L=(0.15, 0.05, -0.55, 0.42), lw=(20, 0, 0), feet=lunge("R", 1.1)),
          snap=0.2, hitstop=0.16, hit=True,
          fx=[FX("lightning", anchor="front", dist=18, count=5, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=18, size=4.0, count=34, dur=0.8, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=18, radius=24, width=2.4, dur=0.7, color="second"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(-0.15, 0.1, -0.6, 0.45),
                  rw=(20, 0, 0), L=(0.15, 0.1, -0.6, 0.45), lw=(20, 0, 0), feet=lunge("R", 1.0)),
          ease="inout", hold=0.45, tremble=0.7,
          fx=[FX("burst", anchor="hands", size=1.6, count=16, dur=1.2, color="main", motif="bolt")]),
    ], notes="Draws a circle in the air with a fingertip, frames the field, rolls his arms like a motor, turns, yanks."),
    strike=strike("circle", knock="pull", power=8, radius=24, centre=18),
    hold_fx=[FX("cyclone", anchor="root", radius=8, height=8, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=12, width=0.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: World Wireless System
def _pulse(c):
    return [FX("ring", anchor="front", dist=25, radius=35, width=2.0, dur=0.5, color=c),
            FX("lightning", anchor="front", dist=25, count=4, dur=0.3, color=c)]


V = Move(
    tap=Clip([
        # down on one knee, palm flat on the ground: power goes into the earth
        K(0.35, S(lt=(-30, 0, 0), lt_p=(0, -1.25, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(0.15, -0.9, -0.4, 1),
                  rw=(-60, 0, 0), L=(-0.2, -0.6, -0.5, 0.6), feet=kneel("L")),
          ease="inout", label="gather", hold=0.4, tremble=1.2,
          fx=[FX("zone", anchor="front", dist=25, radius=35, dur=3.6, runes=True, color="accent"),
              FX("cracks", anchor="front", dist=6, radius=14, dur=1.4, color="accent"),
              FX("charge", anchor="hand_r", size=2.4, dur=0.6, color="main")]),
        # he lifts the tower out of the ground with both hands, palms up, as if raising a great weight
        K(0.35, S(lt=(-4, 0, 0), lt_p=(0, -0.55, 0), ut=(2, 0, 0), R=(0.3, -0.05, -0.9, 0.8), rw=(60, 0, 0),
                  L=(-0.3, -0.05, -0.9, 0.8), lw=(60, 0, 0), feet=wide(0.95)), ease="inout", label="release",
          fx=[FX("hero", shape="tower", species="lattice", anchor="feet", dist=25, size=40, strike=0.5, dur=3.6,
                 color="main", color2="accent")]),
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(0.5, 0.85, -0.2, 1),
                 rw=(0, 0, 20), L=(-0.5, 0.85, -0.2, 1), lw=(0, 0, -20), feet=tiptoe(0.65)),
          ease="out", hold=0.15, tremble=1.0,
          fx=[FX("lightning", anchor="front", dist=25, count=5, dur=0.4, sky=True, color="accent")]),
        # he conducts: four beats, the plate thrumming and flipping colour each time
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), R=(0.35, -0.2, -0.9, 0.9), rw=(-40, 0, 0),
                 L=(-0.35, -0.2, -0.9, 0.9), lw=(-40, 0, 0), feet=wide(0.95)), snap=0.15, hitstop=0.08, hit=True,
          fx=_pulse("main")),
        K(0.1, S(lt=(-4, -18, 0), lt_p=(0, -0.5, 0), ut=(0, -8, 0), R=(0.4, 0.7, -0.5, 0.9), rw=(0, 0, 0),
                 L=(-0.3, -0.35, -0.9, 0.9), lw=(-40, 0, 0), feet=wide(0.95)), snap=0.15, hitstop=0.08, hold=0.12,
          hit=True, fx=_pulse("second")),
        K(0.1, S(lt=(-4, 18, 0), lt_p=(0, -0.5, 0), ut=(0, 8, 0), R=(0.3, -0.35, -0.9, 0.9), rw=(-40, 0, 0),
                 L=(-0.4, 0.7, -0.5, 0.9), lw=(0, 0, 0), feet=wide(0.95)), snap=0.15, hitstop=0.08, hold=0.12,
          hit=True, fx=_pulse("main")),
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), R=(0.35, 0.9, -0.2, 0.95), rw=(0, 0, 0),
                 L=(-0.35, 0.9, -0.2, 0.95), lw=(0, 0, 0), feet=wide(0.95))),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), R=(0.3, -0.45, -0.85, 1), rw=(-50, 0, 0),
                 L=(-0.3, -0.45, -0.85, 1), lw=(-50, 0, 0), feet=wide(1.05)), snap=0.2, hitstop=0.14, hit=True,
          fx=_pulse("second") + [FX("shake", intensity=0.5, dur=0.3), FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # arms folded, quite satisfied
        K(0.35, S(lt=(4, 10, 0), lt_p=(0, -0.2, 0), ut=(6, 4, 0), head=(8, -6, 0), R=(-0.55, 0.0, -0.55, 0.5),
                  rw=(0, 0, 0), L=(0.55, 0.05, -0.55, 0.5), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=25, size=3.0, count=24, dur=1.4, color="accent", motif="spark")]),
    ], notes="Palm flat on the earth, lifts the tower out of the ground, conducts four pulses, folds his arms."),
    strike=strike("circle", knock="none", power=6, radius=35, centre=25),
    hold_fx=[FX("zone", anchor="feet", radius=18, dur=0.4, loop=True, color="accent"),
             FX("lightning", anchor="root", dist=0, count=3, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Teleforce
F = Move(
    tap=Clip([
        # palms turned out at his sides: a column of current gathers under his feet
        K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.5, -0.8, -0.2, 0.95),
                 rw=(0, 0, 40), L=(-0.5, -0.8, -0.2, 0.95), lw=(0, 0, -40), feet=stand(0.5)), ease="inout",
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("pillar", anchor="feet", radius=4, height=60, dur=1.0, color="main")]),
        # he rises 10 studs on it, legs straight, perfectly still
        K(0.7, S(lt=(2, 0, 0), lt_p=(0, 3.2, 0), ut=(4, 0, 0), R=(0.55, -0.75, -0.2, 0.95), rw=(0, 0, 40),
                 L=(-0.55, -0.75, -0.2, 0.95), lw=(0, 0, -40), legs=FLOAT_LEGS, air=True),
          ease="inout", mark=["VFX_Rise", "SuperArmorStart"],
          fx=[FX("pillar", anchor="feet", radius=5, height=120, dur=1.0, color="second"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.6, color="main"),
              FX("field", anchor="feet", radius=45, dur=6.0, color="second")]),
        # the charge: hands cupped before his chest, the vacuum-tube glow inside him; a cyan dot paints the target
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, 3.3, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(-0.3, -0.1, -0.8, 0.5),
                 rw=(-20, 0, 0), L=(0.3, -0.1, -0.8, 0.5), lw=(-20, 0, 0), air=True,
                 legs={"RightUpperLeg": (40, 0, 6), "RightLowerLeg": (-70, 0, 0), "LeftUpperLeg": (30, 0, -6),
                       "LeftLowerLeg": (-60, 0, 0)}),
          ease="inout", label="gather", hold=1.2, tremble=1.6,
          fx=[FX("charge", anchor="root", size=4.0, dur=1.5, color="main"),
              FX("tether", anchor="hands", dist=40, width=0.7, dur=1.5, color="main"),
              FX("hero", shape="eye", species="", anchor="feet", dist=50, size=16, strike=1.4, dur=3.6,
                 color="main", color2="second")]),
        # TELEFORCE: both palms thrust out, he leans into the recoil
        K(0.1, S(lt=(14, 0, 0), lt_p=(0, 3.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.12, 0.05, -1, 1),
                 rw=(-80, 0, 0), L=(-0.12, 0.05, -1, 1), lw=(-80, 0, 0), air=True,
                 legs={"RightUpperLeg": (-20, 0, 6), "RightLowerLeg": (-15, 0, 0), "LeftUpperLeg": (10, 0, -6),
                       "LeftLowerLeg": (-25, 0, 0)}),
          snap=0.2, hitstop=0.25, hit=True, label="release", mark="VFX_Ultimate",
          fx=[FX("beam", anchor="hands", length=90, width=7.0, dur=0.8, impact=True, color="main"),
              FX("beam", anchor="hands", length=90, width=4.5, dur=0.8, color="second", delay=0.05),
              FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("shake", intensity=0.9, dur=0.6)]),
        # the sweep: the beam dragged left, then right across the field, glass melting under it
        K(0.6, S(lt=(6, 20, 0), lt_p=(0, 3.1, 0), ut=(8, 10, 0), R=(-0.35, 0.05, -0.95, 1), rw=(-80, 0, 0),
                 L=(-0.55, 0.05, -0.85, 1), lw=(-80, 0, 0), legs=FLOAT_LEGS, air=True),
          ease="inout", hit=True, hold=0.1, tremble=1.4,
          fx=[FX("beam", anchor="hands", length=90, width=6.0, dur=0.8, color="main"),
              FX("cracks", anchor="front", dist=45, radius=45, dur=2.4, color="main")]),
        K(0.6, S(lt=(6, -20, 0), lt_p=(0, 3.1, 0), ut=(8, -10, 0), R=(0.55, 0.05, -0.85, 1), rw=(-80, 0, 0),
                 L=(0.35, 0.05, -0.95, 1), lw=(-80, 0, 0), legs=FLOAT_LEGS, air=True),
          ease="inout", hit=True, hold=0.1, tremble=1.4,
          fx=[FX("beam", anchor="hands", length=90, width=6.0, dur=0.8, color="second"),
              FX("lightning", anchor="front", dist=40, count=5, dur=0.4, color="second")]),
        # the last flip: he rips his hands apart and the beam bursts
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 3.3, 0), ut=(12, 0, 0), head=(6, 0, 0), R=(0.95, 0.25, -0.3, 1),
                  rw=(-20, 0, 0), L=(-0.95, 0.25, -0.3, 1), lw=(-20, 0, 0), legs=FLOAT_LEGS, air=True),
          snap=0.2, hitstop=0.3, hit=True, mark="Impact",
          fx=[FX("burst", anchor="front", dist=45, size=8.0, count=50, dur=1.2, color="core", motif="shard"),
              FX("ring", anchor="front", dist=45, radius=24, width=4.0, count=2, dur=1.0, color="main"),
              FX("lightning", anchor="front", dist=30, count=5, dur=0.45, color="main"),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("shake", intensity=1.1, dur=0.8)]),
        # he sinks back down the column and lands lightly
        K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.45, -0.75, -0.2, 0.9), rw=(0, 0, 30),
                 L=(-0.45, -0.75, -0.2, 0.9), lw=(0, 0, -30), feet=stand(0.6)), ease="inout",
          mark=["Land", "SuperArmorEnd"],
          fx=[FX("ring", anchor="feet", radius=16, width=1.6, dur=0.7, color="second")]),
        # and dusts off his hands
        K(0.15, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(-0.2, -0.3, -0.75, 0.6),
                  rw=(-10, 0, 0), L=(0.2, -0.2, -0.75, 0.6), lw=(10, 0, 0), feet=stand(0.6))),
        K(0.15, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.05, -0.2, -0.75, 0.65),
                  rw=(-10, 0, 0), L=(-0.1, -0.3, -0.75, 0.55), lw=(10, 0, 0), feet=stand(0.6)),
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="main", motif="spark")]),
        K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(-0.25, 0.15, -0.55, 0.45),
                  rw=(10, 0, 0), L=(0.25, 0.15, -0.55, 0.45), lw=(10, 0, 0), feet=stand(0.6)), ease="inout",
          hold=0.4),
    ], notes="Rises on a column of current, cups the charge, fires the 90-stud beam, sweeps it, rips it apart, dusts off."),
    strike=strike("line", knock="back", power=15, at="VFX_Ultimate", reach=90, width=7),
    motion=rise("VFX_Rise", "VFX_Ultimate", 10, 3.0),
    hold_fx=[FX("charge", anchor="root", size=3.0, dur=0.4, loop=True, color="main"),
             FX("tether", anchor="hands", dist=40, width=0.5, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: The White Pigeon's Light
AWAKEN = Clip([
    # his left hand cupped and open before him; the white pigeon settles into it; he looks down at her fondly
    K(0.6, S(lt=(0, -8, 0), lt_p=(0, -0.2, 0), ut=(-4, -4, 0), head=(-16, 0, 6), R=(0.25, -1, 0.05, 0.95),
             L=(-0.05, -0.05, -0.8, 0.6), lw=(40, 0, 0), feet=stand(0.55)), ease="inout", hold=0.9,
      fx=[FX("darken", intensity=0.45, dur=8.0),
          FX("charge", anchor="hand_l", size=1.6, dur=1.4, color="core")]),
    # he lifts her slowly up into the air: the light from her eyes pours out
    K(0.8, S(lt=(6, -6, 0), lt_p=(0, -0.1, 0), ut=(10, -4, 0), head=(18, 0, 0), R=(0.3, -0.9, 0.1, 0.9),
             L=(-0.1, 1, -0.2, 1), lw=(40, 0, 0), feet=tiptoe(0.55)), ease="inout", hold=0.3,
      fx=[FX("hero", shape="bird", species="dove", anchor="feet", dist=0, size=14, strike=0.6, dur=4.0,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=4, height=120, dur=1.0, color="core"),
          FX("rays", anchor="feet", radius=20, count=8, height=140, dur=2.0, color="main")]),
    # arcs crawl over him: he arches back, arms out and down, fingers splayed, his coat becoming filaments
    K(0.25, S(lt=(14, 0, 0), lt_p=(0, -0.4, 0), ut=(14, 0, 0), head=(16, 0, 0), R=(0.8, -0.5, 0.15, 1),
              rw=(0, 0, 40), L=(-0.8, -0.5, 0.15, 1), lw=(0, 0, -40), feet=wide(0.85)),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("lightning", anchor="root", dist=0, count=5, dur=0.5, color="second"),
          FX("lightning", anchor="root", dist=0, count=5, dur=0.5, color="accent", delay=0.15),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="bolt"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="second"),
          FX("shake", intensity=1.0, dur=0.7)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.85, -0.4, 0.1, 1),
             rw=(0, 0, 40), L=(-0.85, -0.4, 0.1, 1), lw=(0, 0, -40), feet=wide(0.85)), hold=0.7, tremble=2.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="second")]),
    # he lifts off, arms spread level, arcs strung between his fingertips, and turns once in the air
    K(0.6, S(lt=(6, 0, 0), lt_p=(0, 2.3, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(1, 0.4, -0.1, 1), rw=(0, 0, 0),
             L=(-1, 0.4, -0.1, 1), lw=(0, 0, 0), legs=FLOAT_LEGS, air=True), ease="inout",
      fx=[FX("lightning", anchor="root", dist=0, count=4, dur=0.4, color="main")]),
    K(0.8, S(lt=(4, 0, 0), lt_p=(0, 2.7, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.55, -0.1, 1), rw=(0, 0, 0),
             L=(-0.9, 0.55, -0.1, 1), lw=(0, 0, 0), legs=FLOAT_LEGS, air=True), spin=-360, ease="inout",
      fx=[FX("cyclone", anchor="root", radius=9, height=12, dur=0.9, color="main", delay=-0.6)]),
    # he settles back to the ground; the pigeon lands on his shoulder and he touches her
    K(0.6, S(lt=(-2, 6, 0), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(4, -18, 0), R=(0.3, -0.9, 0.05, 0.92),
             L=(1, 0.3, -0.3, 0.85), lw=(-20, 0, 0), feet=stand(0.6)), ease="inout", mark="Land", hold=0.8,
      fx=[FX("ring", anchor="feet", radius=18, width=1.8, dur=0.8, color="main"),
          FX("burst", anchor="head", size=2.0, count=20, dur=1.4, color="core", motif="star")]),
], notes="The pigeon in his cupped hand, lifted into the light; arcs crawl over him; he floats, turns, lands, touches her.")

KIT = Kit("Tesla", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="Bare-handed inventor: palms, fingertips, tidy even after a blast.")
