"""Tesla (Historical Element, bare-handed: palms, fingertips and current): Alternating Current.

A precise, upright gentleman-inventor: open palms, pointing fingers, arcs between his hands; tidy even after a blast.
v5 (ABILITY_UPGRADE_PLAN.md section 4.2): short committed stages, a recast on every move, the flourish as a tail.
  M1   arc jabs: a right palm, a rising left palm to the chin, a double palm from a horse stance, a forked spark.
  Z    War of the Currents: finger to the sky, whip down, bolt at 0.8 s | recast on hit: Alternate (the violet flick
       throws a flipped-polarity bolt) | tail: tugs his lapels.
  X    Earthquake Machine: hoists and slams the oscillator, first pulse at 0.67 s, he's free at 0.85 s while it pulses
       on | recast before the 3rd pulse: Ride the Pulse (hops onto the drum and rides the launch) | tail: ears covered.
  C    Rotating Magnetic Field: draws the circle with a fingertip, the field appears at 0.7 s, he's free while it spins
       | recast while it spins: Yank (rolls his arms like a motor and yanks: the final strike now) | tail: fists lowered.
  V    World Wireless System: palm on the earth, lifts the tower (up at 1.4 s) | recast: Conduct (1.5 s, a pulse every
       0.25 s) | tail: folds his arms.
  F    Teleforce: rises on a column of current under super armour, cups the charge, fires the aimed beam | recast
       during the beam: Rip it apart (the final flip's knockback) | tail: dusts off his hands.
  Awaken  The White Pigeon's Light: the pigeon in his cupped hand, lifted into the light, arcs crawl over him, he floats.
  Extras  M1 hold polarity snap; the flip tell (upper body, after every move); the beam-aim loop for F.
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
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=["tesla/arc"],
          fx=[FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.3, color="main", motif="bolt"),
              FX("lightning", anchor="front", dist=10, count=4, dur=0.3, color="main")]),
        K(0.16, S(lt=(-6, 16, 0), lt_p=(0, -0.52, 0), ut=(0, 6, 0), R=(0.15, 0.05, -0.85, 0.85), rw=(-60, 0, 0),
                  L=(-0.35, -0.2, -0.2, 0.5), feet=lunge("L", 1.35)), hold=0.08),
    ], notes="A straight right palm strike, wrist flicked palm-forward."),
    # 2. the left palm rises from the hip to the chin, the body turning the other way
    Clip([
        K(0.15, S(lt=(-6, 6, 0), lt_p=(0, -0.36, 0), ut=(-4, 20, 0), R=(0.3, 0.1, -0.6, 0.55), rw=(-30, 0, 0),
                  L=(-0.3, -0.75, -0.3, 0.8), lw=(-10, 0, 0), feet=lunge("R", 1.2)), ease="inout"),
        K(0.08, S(lt=(6, -26, 0), lt_p=(0, -0.3, 0), ut=(8, -12, 0), head=(6, 0, 0), L=(-0.05, 0.6, -0.85, 1),
                  lw=(-85, 0, 0), R=(0.4, -0.3, 0.2, 0.5), rw=(-20, 0, 0), feet=lunge("R", 1.3)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=["tesla/arc"],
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
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12", sfx=["tesla/arc"],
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
          snap=0.22, hitstop=0.12, hit=True, sfx=["tesla/arc"],
          fx=[FX("lightning", anchor="front", dist=14, count=5, dur=0.4, color="main"),
              FX("lightning", anchor="front", dist=10, count=4, dur=0.4, color="second", delay=0.06),
              FX("burst", anchor="hands", size=2.0, count=22, dur=0.45, color="accent", motif="bolt"),
              FX("flash", intensity=0.2, dur=0.1, color="core"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), R=(0.7, 0.05, -0.65, 0.92), rw=(-40, 0, 20),
                 L=(-0.7, 0.05, -0.65, 0.92), lw=(-40, 0, -20), feet=wide(0.9)), hold=0.25, tremble=0.8),
    ], notes="Arms crossed at the chest, then flung apart at two targets: the forked spark."),
]

# the lapel tug: his tidy finish (Z's tail); the hands come down after it so the wrists don't flip on the way to rest
LAPELS = S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(-0.25, 0.15, -0.55, 0.45),
           rw=(10, 0, 0), L=(0.25, 0.15, -0.55, 0.45), lw=(10, 0, 0), feet=stand(0.6))
HANDS_DOWN = S(lt=(0, 0, 0), lt_p=(0, -0.18, 0), ut=(2, 0, 0), head=(2, 0, 0), R=(0.3, -0.95, 0.0, 0.9),
               rw=(0, 0, 10), L=(-0.3, -0.95, 0.0, 0.9), lw=(0, 0, -10), feet=stand(0.6))

# =========================================================================================== Z: War of the Currents
# Stage 1 (ends 1.0 s): finger to the sky (the lightning finding it is the warning), whip down, the bolt at 0.8 s,
# the recoil; his polarity flips (relay click). Recast, on hit only (0.6 s): Alternate - the violet flick throws a
# small bolt of the new polarity, completing a circuit on the target stage 1 just charged. Tail: tugs his lapels.
Z = Move(
    tap=Clip([
        # a step back, right finger raised to the sky like a coil tip, the left palm out as a sight: lightning finds him
        K(0.3, S(lt=(6, 18, 0), lt_p=(0, -0.35, 0), ut=(6, 6, 0), head=(4, 0, 0), R=(0.1, 1, 0.05, 0.95),
                 rw=(0, 0, 0), L=(-0.1, 0.2, -1, 0.92), lw=(-70, 0, 0), feet=lunge("L", 1.0)),
          ease="inout", label="gather", hold=0.35, tremble=1.6, sfx=["tesla/sky_crackle"],
          fx=[FX("lightning", anchor="root", dist=0, count=4, dur=0.4, sky=True, color="main"),
              FX("charge", anchor="hand_r", size=2.4, dur=0.6, color="main")]),
        # the arm whips down to point: the bolt cracks out 45 studs (0.8 s)
        K(0.08, S(lt=(-14, 22, 0), lt_p=(0, -0.62, 0), ut=(-6, 10, 0), R=(0.05, 0.05, -1, 0.95), rw=(-10, 0, 0),
                  L=(-0.3, 0.0, -0.4, 0.45), feet=lunge("L", 1.5)),
          snap=0.2, hitstop=0.12, hit=True, mark="Release", label="release", sfx=["tesla/bolt_crack"],
          fx=[FX("projectile", anchor="hand_r", size=3.4, range=45, speed=220, trail=True, impact=True, color="main"),
              FX("lightning", anchor="front", dist=22, count=5, dur=0.4, color="main"),
              FX("flash", intensity=0.25, dur=0.1, color="core"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # the recoil throws his weight back, arm kicked up (a pose accent, no contact)
        K(0.09, S(lt=(10, 14, 0), lt_p=(0, -0.4, 0), ut=(10, 6, 0), head=(2, 0, 0), R=(0.2, 0.6, -0.75, 0.9),
                  rw=(20, 0, 0), L=(-0.4, -0.3, 0.1, 0.5), feet=lunge("L", 1.2)), hitstop=0.03,
          fx=[FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.4, color="main", motif="spark")]),
        # ready: the right arm drawn back, the left hand cocked at the right shoulder; the polarity flips
        K(0.08, S(lt=(-2, 16, 0), lt_p=(0, -0.5, 0), ut=(-2, 8, 0), head=(0, 0, 0), R=(0.45, -0.3, 0.15, 0.55),
                  rw=(-10, 0, 0), L=(0.35, 0.25, -0.5, 0.55), lw=(20, 0, 0), feet=lunge("L", 1.15)), ease="inout",
          sfx=["tesla/relay_click"]),
        Cut("Alternate", window=0.6, on_hit=True,
            strike=strike("line", knock="back", power=4, reach=40, width=3, at="Release"),
            notes="Hit-confirm (0.6 s): the violet flick of the left fingers throws a small bolt of his new, flipped "
                  "polarity, completing a circuit on the target stage 1 just charged."),
        # a flick of the left fingers: a second, violet bolt of the other polarity
        K(0.09, S(lt=(-8, -20, 0), lt_p=(0, -0.55, 0), ut=(-2, -12, 0), R=(0.4, -0.25, 0.15, 0.5), rw=(-20, 0, 0),
                  L=(-0.05, 0.05, -1, 0.95), lw=(-65, 0, 0), feet=lunge("L", 1.35)),
          snap=0.15, hitstop=0.1, hit=True, payoff=True, mark="Release", sfx=["tesla/bolt_crack"],
          fx=[FX("projectile", anchor="hand_l", size=2.6, range=40, speed=200, trail=True, color="second"),
              FX("lightning", anchor="front", dist=16, count=4, dur=0.35, color="second"),
              FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.35, color="second", motif="bolt")]),
        K(0.12, S(lt=(-4, -14, 0), lt_p=(0, -0.48, 0), ut=(0, -8, 0), R=(0.4, -0.3, 0.1, 0.5), rw=(-20, 0, 0),
                  L=(-0.1, 0.1, -0.9, 0.85), lw=(-55, 0, 0), feet=lunge("L", 1.3)), hold=0.06),
        Tail("He tugs his lapels straight, chin up, as the sparks die; then the hands come down."),
        K(0.3, LAPELS, ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.0, count=16, dur=1.2, color="accent", motif="spark")]),
        K(0.25, HANDS_DOWN, ease="inout"),
    ], notes="Finger to the sky catches lightning, whips down, the bolt at 0.8 s (stage 1, 1.0 s); recast on hit: "
             "Alternate, the violet flick; tail: tugs his lapels."),
    strike=strike("line", knock="back", power=9, reach=45, width=4, at="Release"),
    # the hold: the slower twin-helix bolt, 30 studs, + then -, chaining to every charged enemy within 20 studs
    release_strike=strike("line", knock="back", power=12, reach=30, width=4, at="Release", helix=True, chain=20),
    hold_fx=[FX("charge", anchor="hand_r", size=2.2, dur=0.4, loop=True, color="main"),
             FX("lightning", anchor="root", dist=0, count=3, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Earthquake Machine
# Stage 1 (ends 0.85 s): hoists the brass oscillator, slams it down: pulse one at 0.67 s. He's free after: the machine
# fires pulses 2 and 3 by itself, 0.4 s apart (the strike times), its thrum rising to the third. Recast before the 3rd
# pulse (0.6 s): Ride the Pulse - he hops onto the drum and the 3rd pulse launches him with everyone it throws, for air
# M1s. Tail: drops down and claps his hands over his ears.
# The hold, Tune it: from the hoist he heaves the oscillator up to 30 studs away; it whines for 1.5 s while he listens
# and turns an imaginary dial, finds the resonance and quakes a 28-stud circle round it, knocking every enemy down.
_X_GATHER = S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.25, 0.9, -0.25, 0.85),
              rw=(30, 0, 0), L=(-0.25, 0.9, -0.25, 0.85), lw=(30, 0, 0), feet=tiptoe(0.6))
_LISTEN = S(lt=(-4, 10, 0), lt_p=(0, -0.45, 0), ut=(0, 8, 0), head=(4, -12, 14), R=(-0.05, 1, 0.1, 0.42),
            rw=(0, 0, 20), L=(-0.2, 0.3, -1, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.2))
X_TUNE = Clip([
    K(0, _X_GATHER),
    # arched back on his toes, the drum held behind his head
    K(0.16, S(lt=(16, 0, 0), lt_p=(0, -0.1, 0), ut=(18, 0, 0), head=(14, 0, 0), R=(0.25, 0.95, 0.3, 0.9),
              rw=(40, 0, 0), L=(-0.25, 0.95, 0.3, 0.9), lw=(40, 0, 0), feet=tiptoe(0.6)),
      ease="inout", hold=0.05, tremble=1.2, sfx=["tesla/clank"]),
    # the heave: both arms whip over and the oscillator sails off in a high arc (up to 30 studs)
    K(0.12, S(lt=(-14, -6, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.25, 0.75, -0.7, 1),
              rw=(-10, 0, 0), L=(-0.25, 0.75, -0.7, 1), lw=(-10, 0, 0), feet=lunge("L", 1.2)),
      snap=0.12, mark="Release", sfx=["tesla/resonance"],
      fx=[FX("projectile", anchor="hands", size=2.6, range=30, speed=40, trail=True, color="main"),
          FX("burst", anchor="hands", size=1.6, count=16, dur=0.5, color="second", motif="spark")]),
    K(0.16, S(lt=(-10, -4, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(18, 0, 0), R=(0.3, 0.6, -0.75, 0.95),
              rw=(-10, 0, 0), L=(-0.3, 0.6, -0.75, 0.95), lw=(-10, 0, 0), feet=lunge("L", 1.2)),
      ease="out", hold=0.1),
    # it whines on the ground for 1.5 s: a hand cupped to his ear, the other turning an unseen dial, searching
    K(0.3, _LISTEN, ease="inout", hold=0.15,
      fx=[FX("ring", anchor="front", dist=30, radius=10, width=0.8, count=3, dur=1.4, color="second"),
          FX("charge", anchor="front", dist=30, size=2.4, dur=1.4, color="main")]),
    K(0.22, tweak(_LISTEN, head=(6, -16, 18), lw=(0, -45, 0)), ease="inout", tremble=0.8),
    K(0.22, tweak(_LISTEN, head=(2, -8, 10), lw=(0, 35, 0)), ease="inout", tremble=1.4),
    # found it: one finger up
    K(0.12, tweak(_LISTEN, head=(8, 0, 0), L=(-0.3, 0.85, -0.45, 0.9), lw=(0, 0, 0)), snap=0.08, hold=0.06,
      sfx=["tesla/relay_click"]),
    # the resonance: the ground bucks round the drum and knocks everyone down; he braces against it
    K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.6, -0.3, -0.5, 0.95),
             rw=(-20, 0, 0), L=(-0.6, -0.3, -0.5, 0.95), lw=(-20, 0, 0), feet=lunge("L", 1.4)),
      ease="in", tier="Heavy", hitstop=0.18, hit=(0.0, 0.1), mark="Impact", sfx=["tesla/clank", "tesla/thrum"],
      fx=[FX("ring", anchor="front", dist=30, radius=28, width=3.0, count=3, dur=0.9, color="second"),
          FX("cracks", anchor="front", dist=30, radius=28, dur=2.0, color="main"),
          FX("debris", anchor="front", dist=30, count=24, size=2.0, dur=1.4),
          FX("lightning", anchor="front", dist=30, count=5, dur=0.4, color="main"),
          FX("shake", intensity=0.8, dur=0.5)]),
    K(0.22, S(lt=(-12, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.55, -0.35, -0.45, 0.9),
              rw=(-20, 0, 0), L=(-0.55, -0.35, -0.45, 0.9), lw=(-20, 0, 0), feet=lunge("L", 1.35)),
      ease="out", hold=0.15, tremble=1.0),
    # quite satisfied: a tug of the lapels
    K(0.3, LAPELS, ease="inout", hold=0.25),
], notes="X hold, Tune it: from the hoist he heaves the oscillator up to 30 studs away, listens to its 1.5 s whine "
         "turning an unseen dial, raises a finger as it finds the resonance and the 28-stud quake knocks everyone "
         "down; a tug of the lapels.")

X = Move(
    tap=Clip([
        # the brass oscillator hoisted overhead on his toes
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.25, 0.9, -0.25, 0.85),
                 rw=(30, 0, 0), L=(-0.25, 0.9, -0.25, 0.85), lw=(30, 0, 0), feet=tiptoe(0.6)),
          ease="inout", label="gather", hold=0.25, tremble=1.4, sfx=["tesla/clank"],
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.5, color="main")]),
        # SLAM: down into a squat, both hands driving it into the floor - pulse one (0.67 s)
        K(0.12, S(lt=(-40, 0, 0), lt_p=(0, -1.05, 0), ut=(-14, 0, 0), head=(12, 0, 0), R=(0.2, -0.85, -0.5, 0.95),
                  rw=(-30, 0, 0), L=(-0.2, -0.85, -0.5, 0.95), lw=(-30, 0, 0), feet=squat(1.05)),
          ease="in", hitstop=0.14, hit=True, mark="Impact", label="release",
          sfx=["tesla/clank", "tesla/thrum"],
          fx=[FX("ring", anchor="feet", radius=22, width=2.4, dur=0.7, color="second"),
              FX("cracks", anchor="feet", radius=14, dur=1.6, color="main"),
              FX("burst", anchor="front", dist=2, size=2.4, count=24, dur=0.5, color="main", motif="spark"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # up into a crouch, right hand on the crank, the left steadying the drum: he's free; the machine pulses on
        K(0.18, S(lt=(-24, 10, 0), lt_p=(0, -0.85, 0), ut=(-8, 6, 0), head=(8, 0, 0), R=(0.45, -0.45, -0.45, 0.85),
                  rw=(-20, 0, 0), L=(-0.15, -0.8, -0.55, 0.9), lw=(-30, 0, 0), feet=squat(1.0)), ease="inout",
          sfx=["tesla/relay_click"]),
        Cut("Ride the Pulse", window=0.6,
            strike=strike("circle", knock="up", power=10, radius=22),
            motion=leap("VFX_Bound", "Land", 3, 10),
            notes="Before the 3rd pulse (0.6 s): hop onto the drum; the 3rd pulse fires under him and launches him "
                  "10 studs with everyone it throws, for air M1s."),
        # a quick bound up onto the drum
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, 1.3, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.6, 0.3, -0.3, 0.8),
                  rw=(0, 0, 0), L=(-0.6, 0.3, -0.3, 0.8), lw=(0, 0, 0), feet=air(0.5, 0.9), air=True),
          ease="inout", mark="VFX_Bound"),
        # crouched on top of the thrumming drum, hands down on its rim, trembling with it
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, 0.55, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.35, -0.8, -0.4, 0.85),
                  rw=(-40, 0, 0), L=(-0.35, -0.8, -0.4, 0.85), lw=(-40, 0, 0),
                  feet={"R": (0.6, 0.1, 0.25, 0), "L": (-0.6, -0.1, 0.25, 0)}, air=True),
          ease="in", hold=0.17, tremble=1.8),
        # the third pulse: he rides it straight up as the whole circle launches (1.47 s)
        K(0.1, S(lt=(12, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.7, 0.7, 0.0, 0.95),
                 rw=(0, 0, 0), L=(-0.7, 0.7, 0.0, 0.95), lw=(0, 0, 0), feet=air(0.6, 0.9), air=True),
          snap=0.1, tier="Heavy", hit=True, mark="VFX_Jump",
          fx=[FX("ring", anchor="feet", radius=22, width=3.2, count=3, dur=0.9, color="second"),
              FX("spikes", anchor="feet", pattern="ring", length=22, count=10, height=8, dur=1.0, color="main"),
              FX("debris", anchor="feet", dist=0, count=20, size=1.8, dur=1.4),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.75, dur=0.5)]),
        # the apex, fists up and ready: air M1s from here
        K(0.22, S(lt=(-6, 10, 0), lt_p=(0, 3.0, 0), ut=(-4, 6, 0), head=(-6, 0, 0), R=(0.35, 0.2, -0.75, 0.6),
                  rw=(-30, 0, 0), L=(-0.35, 0.1, -0.7, 0.55), lw=(-30, 0, 0), feet=air(0.55, 0.8), air=True),
          ease="out"),
        Tail("He drops out of the air into a crouch and claps both hands over his ears while the floor hums."),
        K(0.28, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-12, 0, 0), R=(0.3, -0.2, -0.5, 0.6),
                  rw=(0, 0, 0), L=(-0.3, -0.2, -0.5, 0.6), lw=(0, 0, 0), feet=wide(0.95, 0.2)),
          ease="in", mark="Land"),
        K(0.15, S(lt=(-12, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(-12, 0, 0), R=(-0.1, 1, 0.05, 0.45),
                  rw=(0, 0, 0), L=(0.1, 1, 0.05, 0.45), lw=(0, 0, 0), feet=wide(0.95, 0.2)),
          ease="out", hold=0.45, tremble=1.2,
          fx=[FX("burst", anchor="feet", size=3.0, count=24, dur=1.4, color="accent", motif="dust")]),
        K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), head=(-4, 0, 0), R=(0.3, -0.5, -0.3, 0.6),
                 rw=(0, 0, 0), L=(-0.3, -0.5, -0.3, 0.6), lw=(0, 0, 0), feet=stand(0.65)), ease="inout"),
    ], notes="Hoists and slams the oscillator, pulse one at 0.67 s (stage 1, 0.85 s; pulses 2 and 3 fire by themselves "
             "0.4 s apart); recast: Ride the Pulse, onto the drum and launched by the 3rd pulse; tail: ears covered."),
    strike=strike("circle", knock="up", power=10, radius=22, at="Impact", times=[0.0, 0.4, 0.8],
                  launch="3rd pulse only (10 studs)"),
    # the hold, Tune it: its own clip (the toss, the 1.5 s whine, the quake); the 28-stud quake knocks everyone down
    release=X_TUNE,
    release_strike=strike("circle", knock="down", power=12, at="Impact", times=[0.0], radius=28, centre=30,
                          knockdown=True, charged_double=True),
    hold_fx=[FX("ring", anchor="feet", radius=12, width=0.9, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Rotating Magnetic Field
# Stage 1 (ends 0.75 s): the raised forefinger draws the circle; the field appears at 0.7 s (it charges the uncharged:
# a harmless window, damage=False). He's free while it spins its 3 s (reoffer keeps the recast open). Recast: Yank - he
# rolls his arms like a motor and yanks both fists to his chest: the final strike fires now, while + and
# - are paired. Without the recast the field fires it by itself at 3 s. Tail: a short hold, fists lowering.
_ROLL_A = S(lt=(-6, 18, 0), lt_p=(0, -0.65, 0), ut=(-4, 10, 0), R=(-0.1, 0.25, -0.85, 0.7), rw=(-30, 0, 0),
            L=(0.1, -0.25, -0.85, 0.7), lw=(-30, 0, 0), feet=wide(1.0))
_ROLL_B = S(lt=(-6, -18, 0), lt_p=(0, -0.65, 0), ut=(-4, -10, 0), R=(-0.1, -0.25, -0.85, 0.7), rw=(-30, 0, 0),
            L=(0.1, 0.25, -0.85, 0.7), lw=(-30, 0, 0), feet=wide(1.0))
C = Move(
    tap=Clip([
        # the vision in the park: forefinger raised, left hand behind his back
        K(0.15, S(lt=(2, 8, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.2, 0.6, -0.75, 0.8),
                  rw=(0, 0, 0), L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="inout", sfx=["tesla/draw"],
          fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.4, color="main")]),
        # he draws the circle in the air with the fingertip
        K(0.12, S(lt=(2, 14, 0), lt_p=(0, -0.22, 0), ut=(6, 4, 0), R=(-0.5, 0.3, -0.85, 0.9), rw=(0, 0, 0),
                  L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="linear",
          fx=[FX("hero", shape="emblem", species="gear", anchor="feet", dist=18, size=24, strike=0.43, dur=3.4,
                 color="main", color2="second")]),
        K(0.12, S(lt=(0, 8, 0), lt_p=(0, -0.26, 0), ut=(4, 0, 0), R=(-0.05, -0.3, -0.95, 0.92), rw=(0, 0, 0),
                  L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="linear"),
        K(0.12, S(lt=(2, 0, 0), lt_p=(0, -0.22, 0), ut=(6, -4, 0), R=(0.5, 0.2, -0.85, 0.92), rw=(0, 0, 0),
                  L=(-0.15, -0.45, 0.85, 0.5), feet=stand(0.6)), ease="linear"),
        # both palms frame the field as it snaps on at 0.7 s; the polarity flips
        K(0.19, S(lt=(-10, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), R=(0.35, 0.05, -0.9, 0.85), rw=(-10, 0, 40),
                  L=(-0.35, 0.05, -0.9, 0.85), lw=(-10, 0, -40), feet=wide(1.0)),
          label="gather", hold=0.05, tremble=1.2, hit=(0.0, 0.05), tier="Light",
          sfx=["tesla/field_whum", "tesla/relay_click"],
          fx=[FX("zone", anchor="front", dist=18, radius=24, dur=3.0, color="second"),
              FX("ring", anchor="front", dist=18, radius=24, width=1.6, dur=0.6, color="main"),
              FX("cyclone", anchor="front", dist=18, radius=20, height=10, dur=1.0, color="main")]),
        Cut("Yank", window=1.5, reoffer=3.0,
            strike=strike("circle", knock="pull", power=8, radius=24, centre=18),
            notes="Any time while the field spins (open 3 s in all; he may walk and use other moves meanwhile): roll the arms like a motor "
                  "and yank both fists in - the final strike fires now, while + and - are paired, and arcs jump "
                  "between opposite charges."),
        # the motor: his forearms roll round each other, the body rocking with it - the field turns
        K(0.12, _ROLL_A, ease="inout", label="release",
          fx=[FX("cyclone", anchor="front", dist=18, radius=20, height=10, dur=0.8, color="second")]),
        K(0.12, _ROLL_B, ease="inout"),
        # he clenches both fists and yanks them to his chest: every charge inside is struck at once
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(-0.15, 0.05, -0.55, 0.42),
                 rw=(20, 0, 0), L=(0.15, 0.05, -0.55, 0.42), lw=(20, 0, 0), feet=lunge("R", 1.1)),
          snap=0.2, hitstop=0.12, hit=True, payoff=True, sfx=["tesla/arc"],
          fx=[FX("lightning", anchor="front", dist=18, count=5, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=18, size=4.0, count=34, dur=0.8, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=18, radius=24, width=2.4, dur=0.7, color="second"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.4, 0), ut=(8, 0, 0), head=(5, 0, 0), R=(-0.15, 0.08, -0.58, 0.44),
                  rw=(20, 0, 0), L=(0.15, 0.08, -0.58, 0.44), lw=(20, 0, 0), feet=lunge("R", 1.05)), hold=0.05),
        Tail("Fists still at his chest while the arcs fade, then lowered."),
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(-0.15, 0.1, -0.6, 0.45),
                  rw=(20, 0, 0), L=(0.15, 0.1, -0.6, 0.45), lw=(20, 0, 0), feet=lunge("R", 1.0)),
          ease="inout", hold=0.25, tremble=0.7,
          fx=[FX("burst", anchor="hands", size=1.6, count=16, dur=1.2, color="main", motif="bolt")]),
        K(0.25, S(lt=(0, 0, 0), lt_p=(0, -0.25, 0), ut=(2, 0, 0), R=(0.25, -0.8, -0.3, 0.75), rw=(0, 0, 0),
                  L=(-0.25, -0.8, -0.3, 0.75), lw=(0, 0, 0), feet=stand(0.65)), ease="inout"),
    ], notes="Draws a circle in the air, the field appears at 0.7 s (stage 1, 0.75 s; he's free while it spins 3 s); "
             "recast: Yank, the motor roll and the yank that fires the final strike now; tail: fists lowered."),
    # stage 1: the field snapping on only charges the uncharged - a harmless window
    strike=strike("circle", knock="none", power=0, radius=24, centre=18, damage=False, charges=True),
    # the hold, Induction Motor: he is the dynamo, sparks lashing everything within 12 studs
    release_strike=strike("circle", knock="none", power=3, radius=12, interval=0.5, alternating=True),
    hold_fx=[FX("cyclone", anchor="root", radius=8, height=8, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=12, width=0.8, dur=0.4, loop=True, color="second")],
)


# =========================================================================================== V: World Wireless System
def _pulse(c):
    return [FX("ring", anchor="front", dist=25, radius=35, width=2.0, dur=0.5, color=c),
            FX("lightning", anchor="front", dist=25, count=4, dur=0.3, color=c)]


def _beat(R, L, lt_y, c, accent=False):
    """One conducted downbeat: a tower pulse every 0.25 s, its tick 0.1 s ahead (the cue to jump)."""
    return K(0.18, S(lt=(-10 if accent else -6, lt_y, 0), lt_p=(0, -0.7 if accent else -0.55, 0),
                     ut=(-8 if accent else -2, lt_y * 0.5, 0), head=(4, 0, 0), R=R, rw=(-40, 0, 0), L=L,
                     lw=(-40, 0, 0), feet=wide(0.95)),
             snap=0.15, hitstop=0.06, hit=True, sfx=[SFX("tesla/tower_tick", delay=-0.1)],
             fx=_pulse(c) + ([FX("shake", intensity=0.4, dur=0.3), FX("flash", intensity=0.2, dur=0.1, color="core")]
                             if accent else []))


# Stage 1 (ends 1.45 s): down on one knee, palm on the earth (the ground glows: the warning), he lifts the tower out
# of the ground and sets it: up at 1.4 s, first pulse (harmless, damage=False: it only flips polarity). He's free
# while it stands 3 s, pulsing every 0.5 s. Recast (offered while the tower stands, reoffer 3 s):
# Conduct - he conducts it for 1.5 s, standing still, and the pulses come every 0.25 s. Tail: folds his arms.
V = Move(
    tap=Clip([
        # down on one knee, palm flat on the ground: power goes into the earth
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -1.25, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(0.15, -0.9, -0.4, 0.95),
                 rw=(-60, 0, 0), L=(-0.2, -0.6, -0.5, 0.6), feet=kneel("L")),
          ease="inout", label="gather", hold=0.15, tremble=1.2, sfx=["tesla/plate_hum"],
          fx=[FX("zone", anchor="front", dist=25, radius=35, dur=4.4, runes=True, color="accent"),
              FX("cracks", anchor="front", dist=6, radius=14, dur=1.4, color="accent"),
              FX("charge", anchor="hand_r", size=2.4, dur=0.6, color="main")]),
        # he lifts the tower out of the ground with both hands, palms up, as if raising a great weight
        K(0.4, S(lt=(-4, 0, 0), lt_p=(0, -0.55, 0), ut=(2, 0, 0), R=(0.3, -0.05, -0.9, 0.8), rw=(60, 0, 0),
                 L=(-0.3, -0.05, -0.9, 0.8), lw=(60, 0, 0), feet=wide(0.95)), ease="inout", label="release",
          fx=[FX("hero", shape="tower", species="lattice", anchor="feet", dist=25, size=40, strike=0.55, dur=4.2,
                 color="main", color2="accent")]),
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(0.5, 0.85, -0.2, 0.95),
                 rw=(0, 0, 20), L=(-0.5, 0.85, -0.2, 0.95), lw=(0, 0, -20), feet=wide(0.9)),
          ease="out", hold=0.15, tremble=1.0,
          fx=[FX("lightning", anchor="front", dist=25, count=5, dur=0.4, sky=True, color="accent")]),
        # both palms pressed down: the tower is set (1.4 s) and the plate gives its first pulse; the polarity flips
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.35, -0.3, -0.85, 0.85),
                 rw=(-50, 0, 0), L=(-0.35, -0.3, -0.85, 0.85), lw=(-50, 0, 0), feet=wide(0.95)),
          hit=(0.0, 0.05), tier="Light", hold=0.05,
          sfx=[SFX("tesla/tower_tick", delay=-0.1), "tesla/relay_click", "tesla/tower_buzz"],
          fx=_pulse("main")),
        Cut("Conduct", window=0.8, reoffer=3.0,
            strike=strike("circle", knock="none", power=3, radius=35, centre=25),
            notes="Conduct the tower for 1.5 s, standing still: the pulses come every 0.25 s instead of 0.5 s, each "
                  "flipping polarity on everyone on the plate."),
        # the baton hands come up
        K(0.15, S(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.4, 0.55, -0.6, 0.85),
                  rw=(0, 0, 0), L=(-0.4, 0.55, -0.6, 0.85), lw=(0, 0, 0), feet=wide(0.95)), ease="inout"),
        # six beats, 0.25 s apart: the plate thrums and flips colour each time
        _beat(R=(0.35, -0.2, -0.9, 0.9), L=(-0.35, -0.2, -0.9, 0.9), lt_y=0, c="main"),
        _beat(R=(0.4, 0.7, -0.5, 0.9), L=(-0.3, -0.35, -0.9, 0.9), lt_y=-16, c="second"),
        _beat(R=(0.3, -0.35, -0.9, 0.9), L=(-0.4, 0.7, -0.5, 0.9), lt_y=16, c="main"),
        _beat(R=(0.45, 0.6, -0.55, 0.9), L=(-0.3, -0.3, -0.9, 0.9), lt_y=-12, c="second"),
        _beat(R=(0.3, -0.3, -0.9, 0.9), L=(-0.45, 0.6, -0.55, 0.9), lt_y=12, c="main"),
        _beat(R=(0.3, -0.45, -0.85, 0.95), L=(-0.3, -0.45, -0.85, 0.95), lt_y=0, c="second", accent=True),
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.3, -0.4, -0.8, 0.85),
                 rw=(-40, 0, 0), L=(-0.3, -0.4, -0.8, 0.85), lw=(-40, 0, 0), feet=wide(0.95))),
        Tail("He folds his arms, quite satisfied, while the tower buzzes on."),
        K(0.32, S(lt=(4, 10, 0), lt_p=(0, -0.2, 0), ut=(6, 4, 0), head=(8, -6, 0), R=(-0.55, 0.0, -0.55, 0.5),
                  rw=(0, 0, 0), L=(0.55, 0.05, -0.55, 0.5), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="front", dist=25, size=3.0, count=24, dur=1.4, color="accent", motif="spark")]),
        K(0.25, HANDS_DOWN, ease="inout"),
    ], notes="Palm on the earth, lifts the tower out of the ground, sets it at 1.4 s (stage 1, 1.45 s; it pulses every "
             "0.5 s for 3 s by itself); recast: Conduct, six beats 0.25 s apart; tail: folds his arms."),
    # stage 1: the tower's first pulse only flips polarity - a harmless window (the hold, Free Power for All, only
    # powers allies, so its release stays harmless too)
    strike=strike("circle", knock="none", power=0, radius=35, centre=25, damage=False, flips=True),
    hold_fx=[FX("zone", anchor="feet", radius=18, dur=0.4, loop=True, color="accent"),
             FX("lightning", anchor="root", dist=0, count=3, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Teleforce
# Stage 1 (super armour 0-2.9 s): palms out, he rises 10 studs on a column of current, cups the charge for 1.5 s (the
# transformer whine and the painted dot are the warning), fires at 2.77 s. The beam pours for 2 s, aimed by the player
# (the F_BeamAim loop); its ticks (every 0.25 s, a polarity flip each) carry no hitstop, so they are written as a plain
# damage window. Recast during the beam: Rip it apart - the final flip ends it early (Ultimate). Without the recast the
# rip comes by itself when the 2 s run out. Tail: he sinks down the column and dusts off his hands.
BEAM = S(lt=(10, 0, 0), lt_p=(0, 3.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.12, 0.05, -1, 0.95),
         rw=(-80, 0, 0), L=(-0.12, 0.05, -1, 0.95), lw=(-80, 0, 0), air=True,
         legs={"RightUpperLeg": (-16, 0, 6), "RightLowerLeg": (-15, 0, 0), "LeftUpperLeg": (10, 0, -6),
               "LeftLowerLeg": (-25, 0, 0)})
F = Move(
    tap=Clip([
        # palms turned out at his sides: a column of current gathers under his feet
        K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.5, -0.8, -0.2, 0.95),
                 rw=(0, 0, 40), L=(-0.5, -0.8, -0.2, 0.95), lw=(0, 0, -40), feet=stand(0.5)), ease="inout",
          mark="SuperArmorStart@-0.4",
          fx=[FX("darken", intensity=0.55, dur=6.0),
              FX("pillar", anchor="feet", radius=4, height=60, dur=1.0, color="main")]),
        # he rises 10 studs on it, legs straight, perfectly still
        K(0.7, S(lt=(2, 0, 0), lt_p=(0, 3.2, 0), ut=(4, 0, 0), R=(0.55, -0.75, -0.2, 0.95), rw=(0, 0, 40),
                 L=(-0.55, -0.75, -0.2, 0.95), lw=(0, 0, -40), legs=FLOAT_LEGS, air=True),
          ease="inout", mark="VFX_Rise",
          fx=[FX("pillar", anchor="feet", radius=5, height=120, dur=1.0, color="second"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.6, color="main"),
              FX("field", anchor="feet", radius=45, dur=5.0, color="second")]),
        # the charge: hands cupped before his chest, the vacuum-tube glow inside him; a cyan dot paints the target
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, 3.3, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(-0.3, -0.1, -0.8, 0.5),
                 rw=(-20, 0, 0), L=(0.3, -0.1, -0.8, 0.5), lw=(-20, 0, 0), air=True,
                 legs={"RightUpperLeg": (40, 0, 6), "RightLowerLeg": (-70, 0, 0), "LeftUpperLeg": (30, 0, -6),
                       "LeftLowerLeg": (-60, 0, 0)}),
          ease="inout", label="gather", hold=1.2, tremble=1.6, sfx=["tesla/whine"],
          fx=[FX("charge", anchor="root", size=4.0, dur=1.5, color="main"),
              FX("tether", anchor="hands", dist=40, width=0.7, dur=1.5, color="main"),
              FX("hero", shape="eye", species="", anchor="feet", dist=50, size=16, strike=1.37, dur=3.6,
                 color="main", color2="second")]),
        # TELEFORCE (2.77 s): both palms thrust out; the beam pours, its ticks are a plain damage window (no hitstop)
        K(0.1, tweak(BEAM, lt=(14, 0, 0), ut=(10, 0, 0), head=(-8, 0, 0)), snap=0.2, label="release",
          mark=["VFX_Ultimate", "HitStart"], sfx=["tesla/beam"],
          fx=[FX("beam", anchor="hands", length=90, width=7.0, dur=2.0, impact=True, color="main"),
              FX("beam", anchor="hands", length=90, width=4.5, dur=2.0, color="second", delay=0.05),
              FX("cracks", anchor="front", dist=45, radius=45, dur=2.4, color="main"),
              FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("shake", intensity=0.9, dur=0.6)]),
        # he leans into the recoil and holds it: the beam is his to aim now (super armour ends)
        K(0.12, BEAM, ease="inout", mark=["SuperArmorEnd", "HitEnd"]),
        Cut("Rip it apart", window=1.5,
            strike=strike("line", knock="back", power=15, reach=90, width=7),
            notes="During the beam (it pours 2 s, aimed with the F_BeamAim loop): rip the hands apart to end it now "
                  "with the final flip's 15-stud knockback. Without the recast the rip comes when the beam runs out."),
        # the last flip: he rips his hands apart and the beam bursts
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 3.3, 0), ut=(12, 0, 0), head=(6, 0, 0), R=(0.95, 0.25, -0.3, 0.95),
                  rw=(-20, 0, 0), L=(-0.95, 0.25, -0.3, 0.95), lw=(-20, 0, 0), legs=FLOAT_LEGS, air=True),
          snap=0.2, hitstop=0.3, hit=True, mark="Impact", sfx=["tesla/rip"],
          fx=[FX("burst", anchor="front", dist=45, size=8.0, count=50, dur=1.2, color="core", motif="shard"),
              FX("ring", anchor="front", dist=45, radius=24, width=4.0, count=2, dur=1.0, color="main"),
              FX("lightning", anchor="front", dist=30, count=5, dur=0.45, color="main"),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.15, S(lt=(10, 0, 0), lt_p=(0, 3.25, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.9, 0.15, -0.3, 0.92),
                  rw=(-10, 0, 0), L=(-0.9, 0.15, -0.3, 0.92), lw=(-10, 0, 0), legs=FLOAT_LEGS, air=True), hold=0.2,
          tremble=1.0),
        # he sinks back down the column and lands lightly
        K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.45, -0.75, -0.2, 0.9), rw=(0, 0, 30),
                 L=(-0.45, -0.75, -0.2, 0.9), lw=(0, 0, -30), feet=stand(0.6)), ease="inout", mark="Land",
          fx=[FX("ring", anchor="feet", radius=16, width=1.6, dur=0.7, color="second")]),
        Tail("He dusts off his hands and straightens his lapels."),
        K(0.15, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(-0.2, -0.3, -0.75, 0.6),
                  rw=(-10, 0, 0), L=(0.2, -0.2, -0.75, 0.6), lw=(10, 0, 0), feet=stand(0.6))),
        K(0.15, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.05, -0.2, -0.75, 0.65),
                  rw=(-10, 0, 0), L=(-0.1, -0.3, -0.75, 0.55), lw=(10, 0, 0), feet=stand(0.6)),
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="main", motif="spark")]),
        K(0.25, LAPELS, ease="inout", hold=0.4),
        K(0.25, HANDS_DOWN, ease="inout"),
    ], notes="Rises on a column of current under super armour, cups the charge, fires the aimed 90-stud beam at 2.77 s "
             "(stage 1); recast during the beam: Rip it apart; tail: sinks down and dusts off."),
    strike=strike("line", knock="none", power=3, at="VFX_Ultimate", reach=90, width=7,
                  times=[0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75], tick="polarity flip, no hitstop"),
    motion=rise("VFX_Rise", "VFX_Ultimate", 10, 3.0),
    # the hold: the beam locked on the painted target for 1.2 s at half width
    release_strike=strike("line", knock="none", power=3, at="VFX_Ultimate", reach=90, width=3.5, track=1.2,
                          tick="polarity flip, no hitstop"),
    hold_fx=[FX("charge", anchor="root", size=3.0, dur=0.4, loop=True, color="main"),
             FX("tether", anchor="hands", dist=40, width=0.5, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: The White Pigeon's Light
AWAKEN = Clip([
    # his left hand cupped and open before him; the white pigeon settles into it; he looks down at her fondly
    K(0.6, S(lt=(0, -8, 0), lt_p=(0, -0.2, 0), ut=(-4, -4, 0), head=(-16, 0, 6), R=(0.25, -1, 0.05, 0.95),
             L=(-0.05, -0.05, -0.8, 0.6), lw=(40, 0, 0), feet=stand(0.55)), ease="inout", hold=0.9,
      sfx=[SFX("tesla/coo", delay=0.4)],
      fx=[FX("darken", intensity=0.45, dur=8.0),
          FX("charge", anchor="hand_l", size=1.6, dur=1.4, color="core")]),
    # he lifts her slowly up into the air: the light from her eyes pours out
    K(0.8, S(lt=(6, -6, 0), lt_p=(0, -0.1, 0), ut=(10, -4, 0), head=(18, 0, 0), R=(0.3, -0.9, 0.1, 0.9),
             L=(-0.1, 1, -0.2, 0.95), lw=(40, 0, 0), feet=tiptoe(0.55)), ease="inout", hold=0.3,
      fx=[FX("hero", shape="bird", species="dove", anchor="feet", dist=0, size=14, strike=0.6, dur=4.0,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=4, height=120, dur=1.0, color="core"),
          FX("rays", anchor="feet", radius=20, count=8, height=140, dur=2.0, color="main")]),
    # arcs crawl over him: he arches back, arms out and down, fingers splayed, his coat becoming filaments
    K(0.25, S(lt=(14, 0, 0), lt_p=(0, -0.4, 0), ut=(14, 0, 0), head=(16, 0, 0), R=(0.8, -0.5, 0.15, 0.95),
              rw=(0, 0, 40), L=(-0.8, -0.5, 0.15, 0.95), lw=(0, 0, -40), feet=wide(0.85)),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=["tesla/relay_click", "tesla/payoff"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("lightning", anchor="root", dist=0, count=5, dur=0.5, color="second"),
          FX("lightning", anchor="root", dist=0, count=5, dur=0.5, color="accent", delay=0.15),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="bolt"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="second"),
          FX("shake", intensity=1.0, dur=0.7)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.85, -0.4, 0.1, 0.95),
             rw=(0, 0, 40), L=(-0.85, -0.4, 0.1, 0.95), lw=(0, 0, -40), feet=wide(0.85)), hold=0.7, tremble=2.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="second")]),
    # he lifts off, arms spread level, arcs strung between his fingertips, and turns once in the air
    K(0.6, S(lt=(6, 0, 0), lt_p=(0, 2.3, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.95, 0.4, -0.1, 0.95), rw=(0, 0, 0),
             L=(-0.95, 0.4, -0.1, 0.95), lw=(0, 0, 0), legs=FLOAT_LEGS, air=True), ease="inout",
      fx=[FX("lightning", anchor="root", dist=0, count=4, dur=0.4, color="main")]),
    K(0.8, S(lt=(4, 0, 0), lt_p=(0, 2.7, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.55, -0.1, 0.95), rw=(0, 0, 0),
             L=(-0.9, 0.55, -0.1, 0.95), lw=(0, 0, 0), legs=FLOAT_LEGS, air=True), spin=-360, ease="inout",
      fx=[FX("cyclone", anchor="root", radius=9, height=12, dur=0.9, color="main", delay=-0.6)]),
    # he settles back to the ground; the pigeon lands on his shoulder and he touches her
    K(0.6, S(lt=(-2, 6, 0), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(4, -18, 0), R=(0.3, -0.9, 0.05, 0.92),
             L=(0.95, 0.3, -0.3, 0.85), lw=(-20, 0, 0), feet=stand(0.6)), ease="inout", mark="Land", hold=0.8,
      sfx=[SFX("tesla/coo", delay=0.3)],
      fx=[FX("ring", anchor="feet", radius=18, width=1.8, dur=0.8, color="main"),
          FX("burst", anchor="head", size=2.0, count=20, dur=1.4, color="core", motif="star")]),
], notes="The pigeon in his cupped hand, lifted into the light; arcs crawl over him; he floats, turns, lands, touches her.")


# =========================================================================================== v5 extras
# M1 hold (0.3 s): the polarity snap - right hand up by the ear, a bright finger snap down, both palms turn over and
# the gloves swap colour.
M1_HOLD = Extra("M1Hold", Clip([
    K(0.16, S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 6, 0), head=(6, -6, 0), R=(0.55, 0.75, -0.05, 0.6),
              rw=(10, 0, 0), L=(-0.4, -0.6, -0.4, 0.7), lw=(-30, 0, 0), feet=stand(0.7)), ease="inout", hold=0.08,
      tremble=0.8, fx=[FX("charge", anchor="hand_r", size=1.2, dur=0.25, color="main")]),
    K(0.06, S(lt=(-6, -6, 0), lt_p=(0, -0.42, 0), ut=(-4, -6, 0), head=(-2, 4, 0), R=(0.3, 0.05, -0.85, 0.8),
              rw=(-70, 0, 0), L=(-0.45, -0.45, -0.55, 0.75), lw=(60, 0, 0), feet=stand(0.7)),
      snap=0.25, sfx=["tesla/snap", "tesla/relay_click"],
      fx=[FX("flash", intensity=0.2, dur=0.08, color="core"),
          FX("burst", anchor="hands", size=1.4, count=18, dur=0.35, color="second", motif="bolt"),
          FX("ring", anchor="feet", radius=6, width=0.8, dur=0.4, color="second")]),
    K(0.22, S(lt=(-2, -4, 0), lt_p=(0, -0.35, 0), ut=(0, -4, 0), R=(0.3, -0.25, -0.75, 0.7), rw=(-40, 0, 0),
              L=(-0.4, -0.55, -0.45, 0.7), lw=(40, 0, 0), feet=stand(0.7)), ease="inout", hold=0.12),
], notes="Hold M1 for 0.3 s: a bright finger snap flips his polarity; both gloves swap colour."), role="m1_hold")

# The flip tell (upper body, over walking): after every move his polarity flips - he shakes both hands out once,
# palms turning over, with a relay click; the gloves swap cyan / violet.
FLIP_TELL = Extra("FlipTell", Clip([
    K(0.08, S(lt=(0, 0, 0), ut=(-4, 0, 0), R=(0.4, -0.45, -0.6, 0.7), rw=(40, 0, 0), L=(-0.4, -0.45, -0.6, 0.7),
              lw=(40, 0, 0), feet=stand()), ease="inout"),
    K(0.07, S(lt=(0, 0, 0), ut=(4, 0, 0), R=(0.55, -0.2, -0.6, 0.72), rw=(-70, 0, 25), L=(-0.55, -0.2, -0.6, 0.72),
              lw=(-70, 0, -25), feet=stand()), snap=0.2, sfx=["tesla/relay_click"],
      fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.3, color="second", motif="spark")]),
    K(0.18, S(lt=(0, 0, 0), ut=(0, 0, 0), R=(0.35, -0.85, -0.2, 0.85), rw=(-20, 0, 10), L=(-0.35, -0.85, -0.2, 0.85),
              lw=(-20, 0, -10), feet=stand()), ease="inout"),
], mask="upper", notes="After every move (upper body): both hands shaken out once, palms turning over: the gloves "
                       "swap colour with a relay click."), role="overlay")

# The aim loop for F: the beam held in both palms, leaning into its push, while the player steers it.
BEAM_AIM = Extra("BeamAim", Clip([
    K(0, BEAM),
    K(0.3, tweak(BEAM, lt=(12, 4, 0), ut=(10, 3, 0), lt_p=(0, 3.05, 0)), ease="inout", hold=0.1, tremble=1.4),
    K(0.3, tweak(BEAM, lt=(9, -3, 0), ut=(7, -3, 0), lt_p=(0, 3.15, 0)), ease="inout", hold=0.1, tremble=1.4),
], loop=True, notes="F: the beam held in both palms, leaning into it, while the player aims it (up to 2 s)."),
    role="loop", key="F")

KIT = Kit("Tesla", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN, extras=[M1_HOLD, FLIP_TELL, BEAM_AIM],
          notes="Bare-handed inventor: palms, fingertips, tidy even after a blast. v5: every move staged with a recast.")
