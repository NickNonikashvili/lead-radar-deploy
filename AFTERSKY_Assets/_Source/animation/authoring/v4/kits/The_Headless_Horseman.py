"""The Headless Horseman (Fable, a cavalry saber; always mounted): The Hessian's Black Charger.

Irving's trooper never leaves the saddle (his passive: he always rides the huge black horse), so every clip is played
astride: posting at the trot, standing in the stirrups, leaning out to cut, the charger rearing under him. His left
hand keeps the reins, or holds his own jack-o'-lantern head.
  M1   five cavalry cuts (6 to 14 studs): a forehand leaning far out to the right, a backhand leaning out to the left,
       an overhead chop standing in the stirrups and dropping back into the saddle, a moulinet whirled over his
       collar into a flat cut, and the charger rearing and stamping down.
  Z    Hurled from the Stirrups: stands in the stirrups lifting the head high, winds up left-handed like a pitcher,
       lobs it 80 studs, points the saber at the landing spot, and pats the empty collar.
  X    Gallop for the Church Bridge: points the saber to mark the quarry, posts faster and faster at the gallop
       (50 studs), a passing cut leaning out of the saddle, the charger rears to a stop, a saber salute.
  C    Something Huge in the Gloom: hunched low over the horse's neck, he unfolds tall in the stirrups, arms wide, as
       the shadow-rider rears out of the head's glow; flings his arms wide (the fire ring), a pirouette of the
       charger with the saber out flat, then dead still.
  V    The Shattered Pumpkin: offers the head, raises it overhead white-hot, smashes it down (30-stud blast), an
       upward cut through the shards, then both hands at the collar as a new head grows.
  F    Every Night He Rides: raises the saber to the cannon's boom, the charger leaps and horse and rider fuse into
       the Galloping Hessian, a bounding airborne gallop, two huge saber arcs, rearing at the sky, and the landing.
  Awaken  The Rider Without a Name: kneels on foot at the grave, lifts the head out of the earth, sets it on his
       shoulders (the skull ignites), vaults into the saddle, rears with the saber high, stamps fire hoofprints,
       and settles into his riding guard.
"""
from powers_v4_lib import *  # noqa: F401,F403

# astride: knees out round the barrel, shins hanging (feet level); in the stirrups: hips up, knees straighter;
# GRIP: knees clamped high as the charger rears
SADDLE = {"RightUpperLeg": (60, 0, 22), "RightLowerLeg": (-80, 0, 0), "RightFoot": (20, 0, 0),
          "LeftUpperLeg": (60, 0, -22), "LeftLowerLeg": (-80, 0, 0), "LeftFoot": (20, 0, 0)}
STIRRUPS = {"RightUpperLeg": (32, 0, 22), "RightLowerLeg": (-46, 0, 0), "RightFoot": (14, 0, 0),
            "LeftUpperLeg": (32, 0, -22), "LeftLowerLeg": (-46, 0, 0), "LeftFoot": (14, 0, 0)}
GRIP = {"RightUpperLeg": (72, 0, 18), "RightLowerLeg": (-98, 0, 0), "RightFoot": (26, 0, 0),
        "LeftUpperLeg": (72, 0, -18), "LeftLowerLeg": (-98, 0, 0), "LeftFoot": (26, 0, 0)}
SEAT = (0, 0.0, 0)          # lt_p sitting in the saddle
UP = (0, 0.36, 0)           # lt_p standing in the stirrups
REINS = (0.15, -0.3, -0.6, 0.55)


def ride(**kw):
    """A mounted pose: saddle legs and air unless told otherwise."""
    kw.setdefault("lt_p", SEAT)
    kw.setdefault("legs", SADDLE)
    kw.setdefault("L", REINS)
    kw["air"] = True
    return S(**kw)


# =========================================================================================== M1: cavalry cuts
M1 = [
    # 1. a forehand: wound over the right shoulder, cut down at the ground leaning far out to the right
    Clip([
        K(0.13, ride(lt=(0, 15, 8), ut=(4, 15, 6), head=(0, -10, 0), R=(0.5, 0.8, 0.3, 0.85), aim=(0.3, 0.7, 0.6))),
        K(0.09, ride(lt=(-6, -20, -16), ut=(-14, -15, -10), head=(14, 0, 0), R=(0.9, -0.5, -0.35, 1),
                     aim=(0.6, -0.7, -0.4)), snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=-55, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.2, count=12, dur=0.4, color="second", motif="ember")]),
        K(0.16, ride(lt=(-4, -18, -12), ut=(-10, -12, -8), head=(12, 0, 0), R=(0.85, -0.55, -0.3, 0.98),
                     aim=(0.55, -0.75, -0.35)), hold=0.08),
    ], notes="Wound over the right shoulder, cut down at the ground leaning far out of the saddle to the right."),
    # 2. a backhand: from over the left shoulder, cut low leaning out to the left
    Clip([
        K(0.13, ride(lt=(0, -15, -6), ut=(4, -10, -4), head=(0, 10, 0), R=(-0.6, 0.7, 0.1, 0.8),
                     aim=(-0.5, 0.6, 0.6))),
        K(0.09, ride(lt=(-6, 20, 16), ut=(-14, 15, 10), head=(14, 0, 0), R=(-0.8, -0.4, -0.45, 1),
                     aim=(-0.6, -0.6, -0.5)), snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=55, spin=1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.2, count=12, dur=0.4, color="second", motif="ember")]),
        K(0.16, ride(lt=(-4, 18, 12), ut=(-10, 12, 8), head=(12, 0, 0), R=(-0.75, -0.45, -0.45, 0.98),
                     aim=(-0.55, -0.65, -0.5)), hold=0.08),
    ], notes="From over the left shoulder, cut low leaning out of the saddle to the left."),
    # 3. up in the stirrups with the saber high, then a chop as he drops back into the saddle
    Clip([
        K(0.14, ride(lt=(4, 0, 0), lt_p=UP, ut=(10, 0, 0), head=(-4, 0, 0), R=(0.2, 1, 0.3, 1), aim=(0, 0.6, 0.8),
                     legs=STIRRUPS)),
        K(0.09, ride(lt=(-6, 0, 0), ut=(-20, 0, 0), head=(18, 0, 0), R=(0.15, -0.2, -0.95, 1),
                     aim=(0, -0.6, -0.8)), ease="in", snap=0.15, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=88, spin=-1, width=1.4, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.4, count=14, dur=0.5, color="accent", motif="ember")]),
        K(0.16, ride(lt=(-4, 0, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.15, -0.25, -0.9, 0.98),
                     aim=(0, -0.65, -0.75)), hold=0.08),
    ], notes="Up in the stirrups with the saber high, then a chop as he drops back into the saddle."),
    # 4. a moulinet whirled over his empty collar, then a flat cut across the front
    Clip([
        K(0.11, ride(lt=(0, -10, 0), ut=(6, -10, 0), R=(0.35, 0.9, 0.1, 0.85), aim=(0.7, 0.3, 0.6))),
        K(0.11, ride(lt=(0, 5, 0), ut=(8, 5, 0), R=(-0.1, 0.95, 0.2, 0.85), aim=(-0.6, 0.3, 0.7)), ease="linear",
          fx=[FX("slash", anchor="head", radius=6, arc=300, tilt=4, spin=1, width=1.0, dur=0.25, color="second")]),
        K(0.09, ride(lt=(-4, 30, 0), ut=(-8, 25, 0), head=(6, 0, 0), R=(-0.6, 0.1, -0.8, 1), aim=(-0.8, 0.05, -0.6)),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=11, arc=180, tilt=4, spin=1, width=1.4, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.4, count=14, dur=0.5, color="second", motif="ember")]),
        K(0.16, ride(lt=(-2, 26, 0), ut=(-6, 22, 0), head=(4, 0, 0), R=(-0.55, 0.05, -0.8, 0.98),
                     aim=(-0.8, 0.0, -0.6)), hold=0.08),
    ], notes="A moulinet whirled over his empty collar, then a flat cut across the front."),
    # 5. the charger rears (he leans back, reins hauled, saber high), then stamps down
    Clip([
        K(0.2, ride(lt=(18, 0, 0), lt_p=(0, 0.7, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.4, 1, 0, 1),
                    aim=(0.2, 1, 0.1), L=(0.15, 0.4, -0.5, 0.6), legs=GRIP), ease="out", hold=0.1),
        K(0.1, ride(lt=(-10, 0, 0), lt_p=(0, -0.05, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.3, -0.1, -0.95, 1),
                    aim=(0.1, -0.5, -0.85)), ease="in", snap=0.15, hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="front", dist=6, radius=10, dur=0.5, width=1.8, color="main"),
              FX("burst", anchor="front", dist=6, size=2.6, count=24, dur=0.7, color="second", motif="ember"),
              FX("debris", anchor="front", dist=6, count=12, size=1.6, dur=0.9),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.2, ride(lt=(-6, 0, 0), lt_p=(0, 0.0, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, -0.15, -0.9, 0.98),
                    aim=(0.1, -0.55, -0.8)), hold=0.16,
          fx=[FX("burst", anchor="front", dist=6, size=2.0, count=12, dur=1.0, color="main", motif="smoke")]),
    ], notes="The charger rears (leaning back, reins hauled, saber high), then stamps down; held."),
]

# =========================================================================================== Z: Hurled from the Stirrups
Z = Move(
    tap=Clip([
        # up in the stirrups, the jack-o'-lantern lifted high in his left hand
        K(0.3, ride(lt=(2, 0, 0), lt_p=UP, ut=(8, 0, 0), head=(6, 0, 0), R=(0.6, -0.6, 0.0, 0.85),
                    aim=(0.4, -0.8, -0.2), L=(-0.2, 0.9, -0.3, 0.95), legs=STIRRUPS), ease="inout", hold=0.15,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.6, color="main"),
              FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.6, color="second", motif="ember")]),
        # the pitcher's wind-up, left arm cocked far back
        K(0.3, ride(lt=(6, 35, 0), lt_p=UP, ut=(10, 20, 0), head=(4, -25, 0), R=(0.7, -0.3, -0.5, 0.85),
                    aim=(0.5, -0.4, -0.75), L=(-0.7, 0.4, 0.6, 0.95), legs=STIRRUPS), ease="inout", label="gather",
          hold=0.3, tremble=1.6,
          fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.6, color="second")]),
        # the hurl: a long lob, 80 studs
        K(0.12, ride(lt=(-8, -30, 0), lt_p=UP, ut=(-18, -20, 0), head=(12, 10, 0), R=(0.7, -0.4, 0.3, 0.85),
                     aim=(0.4, -0.6, 0.6), L=(0.0, 0.3, -1, 1), legs=STIRRUPS), snap=0.2, hitstop=0.1, hit=True,
          mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=4.0, range=80, speed=90, lob=True, trail=True, impact=True,
                 color="second", motif="ember"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="smoke")]),
        # sitting back down, the saber points out the landing spot
        K(0.25, ride(lt=(-2, 0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.15, 0.25, -1, 1), aim=(0.05, 0.12, -1)),
          ease="inout", hold=0.4,
          fx=[FX("burst", anchor="front", dist=80, size=4.0, count=34, dur=1.0, color="second", motif="ember",
                 delay=0.35),
              FX("ring", anchor="front", dist=80, radius=12, dur=0.7, width=2.0, color="main", delay=0.35)]),
        # and pats the empty collar where his head should be
        K(0.25, ride(lt=(0, 0, 0), ut=(2, 0, 4), head=(0, 0, 10), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3),
                     L=(0.05, 0.75, -0.35, 0.42)), ease="inout", hold=0.15),
        K(0.15, ride(lt=(0, 0, 0), ut=(2, 0, -4), head=(0, 0, -10), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3),
                     L=(0.05, 0.7, -0.4, 0.45)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=1.0, color="main", motif="smoke")]),
    ], notes="Lifts the head standing in the stirrups, winds up left-handed, lobs it 80 studs, points, pats his collar."),
    strike=strike("circle", knock="back", power=8, radius=12, centre=80),
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hand_l", size=1.2, count=6, dur=0.4, loop=True, color="main", motif="ember")],
)

# =========================================================================================== X: Gallop for the Church Bridge
POST_UP = dict(lt=(-6, 0, 0), lt_p=(0, 0.45, 0), ut=(-22, 0, 0), head=(18, 0, 0), R=(0.55, -0.4, 0.4, 0.85),
               aim=(0.3, -0.3, 0.9), legs=STIRRUPS)
POST_DOWN = dict(lt=(-4, 0, 0), lt_p=(0, 0.02, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.55, -0.45, 0.35, 0.85),
                 aim=(0.3, -0.35, 0.9))
X = Move(
    tap=Clip([
        # the saber points out the quarry: a green lantern-glow hangs over them
        K(0.3, ride(lt=(-2, 0, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.15, 0.2, -1, 1), aim=(0, 0.1, -1)),
          ease="inout", label="gather", hold=0.3, tremble=1.0,
          fx=[FX("zone", anchor="front", dist=40, radius=6, dur=2.0, color="main"),
              FX("pillar", anchor="front", dist=40, radius=3, height=40, dur=0.9, color="main"),
              FX("charge", anchor="tip", size=1.6, dur=0.5, color="main")]),
        # posting at the gallop, faster and faster
        K(0.22, ride(**POST_UP), ease="out", label="release", mark="VFX_Gallop",
          fx=[FX("trail", anchor="root", dur=1.6, width=5.0, afterimages=5, color="dark"),
              FX("ring", anchor="feet", radius=5, dur=0.35, width=1.0, color="accent")]),
        K(0.17, ride(**POST_DOWN), ease="in",
          fx=[FX("ring", anchor="feet", radius=5, dur=0.35, width=1.0, color="accent")]),
        K(0.14, ride(**POST_UP), ease="out",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=1.1, color="accent")]),
        K(0.12, ride(**POST_DOWN), ease="in",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=1.1, color="accent")]),
        K(0.1, ride(**POST_UP), ease="out",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.35, width=1.2, color="main"),
              FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        # the passing cut, leaning out to the right
        K(0.1, ride(lt=(-6, -20, -14), ut=(-16, -15, -8), head=(12, 0, 0), R=(0.85, -0.35, -0.4, 1),
                    aim=(0.7, -0.5, -0.5)), snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("slash", anchor="root", radius=12, arc=180, tilt=-10, spin=-1, width=1.8, dur=0.3,
                 color="second", particles=True),
              FX("burst", anchor="front", dist=6, size=2.6, count=24, dur=0.7, color="second", motif="spark"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # the charger rears to a stop
        K(0.22, ride(lt=(18, 0, 0), lt_p=(0, 0.65, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.5, 0.9, 0.1, 1),
                     aim=(0.3, 1, 0.2), L=(0.15, 0.35, -0.45, 0.6), legs=GRIP), ease="out", hold=0.25,
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=0.8, color="dark", motif="smoke")]),
        K(0.15, ride(lt=(-4, 0, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.5, 0.6, -0.3, 0.8), aim=(0.2, 1, 0.1)),
          ease="in",
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="main")]),
        # a saber salute: hilt to the empty collar
        K(0.25, ride(lt=(0, 0, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(-0.15, 0.55, -0.4, 0.45), aim=(0.05, 1, 0.1)),
          ease="inout", hold=0.5,
          fx=[FX("burst", anchor="tip", size=1.6, count=12, dur=1.0, color="main", motif="spark")]),
    ], notes="Marks the quarry with the saber, posts faster and faster at the gallop, a passing cut, rears, salutes."),
    strike=strike("line", knock="down", power=6, reach=50, width=10),
    motion=dash("VFX_Gallop", "HitStart", 50),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="dark"),
             FX("zone", anchor="front", dist=40, radius=6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Something Huge in the Gloom
C = Move(
    tap=Clip([
        # hunched low over the horse's neck, arms in, in the gloom
        K(0.3, ride(lt=(-6, 0, 0), ut=(-30, 0, 0), head=(20, 0, 0), R=(0.3, -0.55, -0.45, 0.6), aim=(0.1, -0.6, -0.8),
                    L=(0.0, -0.45, -0.55, 0.55), legs=GRIP), ease="inout", hold=0.3,
          fx=[FX("darken", intensity=0.45, dur=3.0),
              FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="dark", motif="smoke")]),
        # and slowly unfolds, tall in the stirrups, arms spreading
        K(0.6, ride(lt=(6, 0, 0), lt_p=UP, ut=(10, 0, 0), head=(10, 0, 0), R=(0.75, 0.55, -0.1, 0.95),
                    aim=(0.6, 0.75, -0.1), L=(-0.75, 0.55, -0.1, 0.95), legs=STIRRUPS), ease="inout",
          label="gather", hold=0.2, tremble=1.4,
          fx=[FX("hero", shape="giant", species="avatar", anchor="feet", dist=30, size=30, strike=0.45, dur=2.2,
                 color="dark", color2="main"),
              FX("charge", anchor="front", dist=30, size=4.0, dur=0.6, color="main")]),
        # arms flung wide: the ring of green fire and the terror
        K(0.1, ride(lt=(10, 0, 0), lt_p=UP, ut=(14, 0, 0), head=(14, 0, 0), R=(0.95, 0.3, 0.1, 1),
                    aim=(0.8, 0.55, 0.2), L=(-0.95, 0.3, 0.1, 1), legs=STIRRUPS), snap=0.2, hitstop=0.14, hit=True,
          label="release",
          fx=[FX("ring", anchor="front", dist=30, radius=20, dur=0.8, width=3.0, count=2, color="main"),
              FX("burst", anchor="front", dist=30, size=4.5, count=40, dur=1.0, color="main", motif="ember"),
              FX("flash", intensity=0.3, dur=0.15, color="dark"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # the charger pirouettes, the saber out flat
        K(0.4, ride(lt=(-2, 0, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.95, 0.0, -0.15, 1), aim=(1, 0.0, -0.15),
                    L=REINS), spin=360, hit=(-0.25, 0.02),
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=3, spin=1, width=2.0, dur=0.4, color="second",
                 particles=True, delay=-0.3),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=1.6, color="main")]),
        # then dead still: saber point down at his side
        K(0.3, ride(lt=(0, 0, 0), ut=(2, 0, 0), head=(0, 0, 0), R=(0.45, -0.75, -0.1, 0.9), aim=(0.2, -1, -0.15)),
          ease="inout", hold=0.7,
          fx=[FX("zone", anchor="front", dist=30, radius=20, dur=2.0, color="main"),
              FX("burst", anchor="root", size=2.4, count=16, dur=1.6, color="dark", motif="smoke")]),
    ], notes="Hunched in the gloom, unfolds tall as the shadow-rider rears, flings his arms (fire ring), pirouettes."),
    strike=strike("circle", knock="back", power=8, radius=20, centre=30),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="dark"),
             FX("zone", anchor="front", dist=30, radius=20, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: The Shattered Pumpkin
V = Move(
    tap=Clip([
        # he offers the head out in his left hand
        K(0.3, ride(lt=(0, -10, 0), ut=(-4, -8, 0), head=(4, 0, 0), R=(0.6, -0.6, 0.1, 0.85), aim=(0.4, -0.85, 0),
                    L=(0.0, 0.3, -1, 1)), ease="inout", hold=0.2,
          fx=[FX("burst", anchor="hand_l", size=1.4, count=10, dur=0.6, color="main", motif="ember")]),
        # raises it overhead: it swells and glows white-hot
        K(0.35, ride(lt=(10, 0, 0), lt_p=UP, ut=(12, 0, 0), head=(14, 0, 0), R=(0.6, -0.5, 0.2, 0.85),
                     aim=(0.4, -0.8, 0.2), L=(-0.1, 1, 0, 1), legs=STIRRUPS), ease="inout", label="gather", hold=0.4,
          tremble=1.8,
          fx=[FX("charge", anchor="hand_l", size=3.0, dur=1.0, color="core"),
              FX("cracks", anchor="feet", radius=14, dur=1.2, color="main")]),
        # smashed down: a 30-stud blast of burning rind and seeds
        K(0.1, ride(lt=(-8, 0, 0), ut=(-26, 0, 0), head=(18, 0, 0), R=(0.6, -0.5, 0.2, 0.85), aim=(0.4, -0.8, 0.2),
                    L=(0.0, -0.5, -0.9, 1)), ease="in", snap=0.15, hitstop=0.16, hit=True, label="release",
          fx=[FX("burst", anchor="front", dist=6, size=6.0, count=50, dur=1.0, color="main", motif="ember"),
              FX("ring", anchor="front", dist=6, radius=30, dur=0.8, width=3.0, count=2, color="accent"),
              FX("debris", anchor="front", dist=6, count=20, size=2.2, dur=1.4),
              FX("flash", intensity=0.45, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        # an upward cut through the flying shards
        K(0.12, ride(lt=(-4, 25, 0), ut=(-10, 20, 0), head=(8, 0, 0), R=(-0.4, -0.6, -0.5, 0.9),
                     aim=(-0.4, -0.7, -0.55)), ease="out"),
        K(0.1, ride(lt=(4, -20, 0), lt_p=UP, ut=(10, -15, 0), head=(-6, 0, 0), R=(0.6, 0.8, -0.4, 1),
                    aim=(0.45, 0.8, -0.4), legs=STIRRUPS), snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=70, spin=1, width=1.8, dur=0.3, color="second",
                 particles=True)]),
        # both hands at the empty collar as a new head grows
        K(0.3, ride(lt=(0, 0, 0), ut=(4, 0, 0), head=(0, 0, 0), R=(-0.25, 0.6, -0.35, 0.45), aim=(0.2, 1, 0.2),
                    L=(0.3, 0.6, -0.35, 0.45)), ease="inout", hold=0.45, tremble=1.0,
          fx=[FX("burst", anchor="head", size=2.4, count=20, dur=1.0, color="main", motif="ember"),
              FX("aura", anchor="root", size=1.6, dur=1.4, color="main")]),
        K(0.25, ride(lt=(0, 0, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
          ease="inout", hold=0.3),
    ], notes="Offers the head, raises it white-hot, smashes it down (30 studs), cuts up through the shards, regrows it."),
    strike=strike("circle", knock="back", power=20, radius=30, centre=6),
    hold_fx=[FX("charge", anchor="hand_l", size=2.4, dur=0.4, loop=True, color="core"),
             FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="dark")],
)

# =========================================================================================== F: Every Night He Rides
F = Move(
    tap=Clip([
        # the saber raised to the sky: the cannon booms
        K(0.3, ride(lt=(4, 0, 0), lt_p=UP, ut=(10, 0, 0), head=(14, 0, 0), R=(0.3, 1, 0, 1), aim=(0.1, 1, 0.1),
                    legs=STIRRUPS), ease="inout", hold=0.2,
          fx=[FX("darken", intensity=0.6, dur=9.0),
              FX("charge", anchor="tip", size=3.0, dur=0.6, color="main")]),
        K(0.1, ride(lt=(12, 0, 0), lt_p=UP, ut=(16, 0, 0), head=(18, 0, 0), R=(0.35, 1, 0.1, 1), aim=(0.15, 1, 0.2),
                    legs=STIRRUPS), snap=0.1, hold=0.5, tremble=1.6,
          fx=[FX("flash", intensity=0.6, dur=0.25, color="accent"),
              FX("ring", anchor="feet", radius=60, dur=1.0, width=3.0, color="accent"),
              FX("field", anchor="feet", radius=90, dur=6.0, color="main"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # the charger leaps: horse and rider fuse into the Galloping Hessian
        K(0.25, ride(lt=(16, 0, 0), lt_p=(0, 2.2, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.5, 0.9, 0.1, 1),
                     aim=(0.3, 1, 0.2), L=(0.15, 0.35, -0.45, 0.6), legs=GRIP), snap=0.15,
          mark=["ModelSwap", "SuperArmorStart", "VFX_Transform"],
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=48, strike=0.1, dur=5.0,
                 color="main", color2="dark"),
              FX("pillar", anchor="feet", radius=12, height=160, dur=1.0, color="main"),
              FX("burst", anchor="root", size=7.0, count=55, dur=1.2, color="main", motif="ember"),
              FX("aura", anchor="root", size=2.6, dur=5.0, persist=True, color="main")]),
        # a bounding gallop through the air
        K(0.22, ride(lt=(-6, 0, 0), lt_p=(0, 1.4, 0), ut=(-20, 0, 0), head=(16, 0, 0), R=(0.55, -0.4, 0.4, 0.85),
                     aim=(0.3, -0.3, 0.9), legs=STIRRUPS), ease="in",
          fx=[FX("ring", anchor="feet", radius=14, dur=0.5, width=2.0, color="main"),
              FX("trail", anchor="root", dur=1.4, width=6.0, afterimages=6, color="dark")]),
        K(0.22, ride(lt=(-4, 0, 0), lt_p=(0, 2.0, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.55, -0.35, 0.35, 0.85),
                     aim=(0.3, -0.35, 0.9)), ease="out"),
        K(0.2, ride(lt=(-6, 0, 0), lt_p=(0, 1.4, 0), ut=(-20, 0, 0), head=(16, 0, 0), R=(0.55, -0.4, 0.4, 0.85),
                    aim=(0.3, -0.3, 0.9), legs=STIRRUPS), ease="in",
          fx=[FX("ring", anchor="feet", radius=16, dur=0.5, width=2.2, color="main"),
              FX("burst", anchor="feet", size=3.0, count=20, dur=0.7, color="main", motif="ember")]),
        # two huge saber arcs, 18 studs
        K(0.1, ride(lt=(-6, -25, -14), lt_p=(0, 1.6, 0), ut=(-16, -20, -8), head=(12, 0, 0), R=(0.9, -0.3, -0.4, 1),
                    aim=(0.7, -0.4, -0.6)), snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=-20, spin=-1, width=3.0, dur=0.35,
                 color="second", particles=True),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.12, ride(lt=(-6, 25, 14), lt_p=(0, 1.6, 0), ut=(-16, 20, 8), head=(12, 0, 0), R=(-0.75, -0.35, -0.6, 1),
                     aim=(-0.65, -0.4, -0.6)), snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=20, spin=1, width=3.0, dur=0.35, color="main",
                 particles=True),
              FX("shake", intensity=0.6, dur=0.3)]),
        # rearing at the sky, saber thrust high
        K(0.3, ride(lt=(20, 0, 0), lt_p=(0, 2.4, 0), ut=(10, 0, 0), head=(-2, 0, 0), R=(0.3, 1, 0.1, 1),
                    aim=(0.1, 1, 0.25), L=(0.15, 0.4, -0.45, 0.6), legs=GRIP), ease="out", hold=0.4, tremble=1.2,
          fx=[FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.0, color="main"),
              FX("burst", anchor="tip", size=3.0, count=24, dur=1.0, color="second", motif="ember")]),
        # down: the landing tramples everything round him
        K(0.12, ride(lt=(-8, 0, 0), lt_p=(0, 0.0, 0), ut=(-18, 0, 0), head=(16, 0, 0), R=(0.4, -0.2, -0.85, 1),
                     aim=(0.15, -0.55, -0.8)), ease="in", snap=0.15, hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate", "Land"],
          fx=[FX("flash", intensity=0.7, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=5.0, count=3, color="main"),
              FX("burst", anchor="root", size=7.0, count=50, dur=1.2, color="second", motif="ember"),
              FX("cracks", anchor="feet", radius=30, dur=2.0, color="main"),
              FX("debris", anchor="feet", count=24, size=2.4, dur=1.6),
              FX("shake", intensity=1.2, dur=0.8)]),
        K(0.4, ride(lt=(-2, 0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.4, 0.1, -0.7, 0.8), aim=(-0.3, 0.3, -0.9)),
          ease="inout", hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.2, color="main", motif="ember"),
              FX("zone", anchor="feet", radius=40, dur=2.4, color="main")]),
    ], notes="Saber up to the cannon's boom, the charger leaps (fusion), a bounding gallop, two arcs, rears, lands."),
    strike=strike("circle", knock="back", power=12, at="VFX_Ultimate", radius=40),
)

# =========================================================================================== Awakening: The Rider Without a Name
AWAKEN = Clip([
    # on foot, kneeling at the grave, the saber planted
    K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -0.82, 0), ut=(-10, 0, 0), head=(-14, 0, 0), R=(0.25, -0.5, -0.5, 0.7),
             aim=(0, -1, -0.1), L=(-0.3, -0.5, -0.4, 0.6), feet=kneel("R")), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.55, dur=8.0),
          FX("burst", anchor="feet", size=3.0, count=20, dur=1.6, color="dark", motif="smoke")]),
    # he lifts the head out of the earth
    K(0.4, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(0.25, -0.5, -0.5, 0.7),
             aim=(0, -1, -0.1), L=(-0.1, -0.85, -0.5, 1), feet=kneel("R")), ease="inout", hold=0.2),
    K(0.5, S(lt=(-2, 0, 0), lt_p=(0, -0.8, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.25, -0.5, -0.5, 0.7),
             aim=(0, -1, -0.1), L=(0.1, 0.4, -0.7, 0.8), feet=kneel("R")), ease="inout", hold=0.3, tremble=1.0,
      fx=[FX("charge", anchor="hand_l", size=3.0, dur=1.0, color="main"),
          FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.8, color="second", motif="ember")]),
    # stands and sets it on his shoulders: the skull ignites - the change
    K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.4, -0.6, -0.2, 0.8),
             aim=(0.2, -1, -0.1), L=(0.15, 0.95, -0.15, 0.62), feet=stand(0.65)), ease="inout", mark="VFX_Windup"),
    K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.4, -0.6, -0.2, 0.8),
              aim=(0.2, -1, -0.1), L=(0.1, 0.8, -0.2, 0.45), feet=stand(0.65)), snap=0.15, hitstop=0.25, hold=0.4,
      tremble=1.4, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.8, dur=0.35, color="main"),
          FX("hero", shape="orb", species="moon", anchor="feet", dist=-10, size=34, strike=0.1, dur=5.0,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=9, height=160, dur=1.0, color="main"),
          FX("burst", anchor="head", size=4.0, count=40, dur=1.0, color="main", motif="ember"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
          FX("shake", intensity=0.9, dur=0.5)]),
    # vaults into the saddle...
    K(0.3, ride(lt=(-6, 0, 0), lt_p=(0, 1.6, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.6, 0.2, -0.3, 0.85),
                aim=(0.4, 0.4, -0.8), legs=GRIP), ease="out", mark="VFX_Jump",
      fx=[FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=4, color="dark"),
          FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
    # ...and the charger rears, saber high
    K(0.3, ride(lt=(20, 0, 0), lt_p=(0, 0.7, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.3, 1, 0, 1),
                aim=(0.1, 1, 0.2), L=(0.15, 0.4, -0.45, 0.6), legs=GRIP), ease="inout", hold=0.6, tremble=1.0,
      fx=[FX("rays", anchor="feet", radius=30, count=8, height=160, dur=2.0, color="main")]),
    # fire hoofprints: stamp, stamp
    K(0.12, ride(lt=(-8, 0, 0), lt_p=(0, 0.0, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.5, 0.3, -0.5, 0.85),
                 aim=(0.3, 0.6, -0.7)), ease="in", snap=0.1,
      fx=[FX("ring", anchor="feet", radius=10, dur=0.6, width=2.0, color="main"),
          FX("burst", anchor="feet", size=3.0, count=24, dur=1.6, color="main", motif="ember")]),
    K(0.2, ride(lt=(6, 0, 0), lt_p=(0, 0.35, 0), ut=(0, 0, 0), head=(4, 0, 0), R=(0.5, 0.4, -0.45, 0.85),
                aim=(0.3, 0.7, -0.6), legs=STIRRUPS), ease="out"),
    K(0.12, ride(lt=(-8, 0, 0), lt_p=(0, 0.0, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.5, 0.3, -0.5, 0.85),
                 aim=(0.3, 0.6, -0.7)), ease="in", snap=0.1, mark="Land",
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=2.2, color="main"),
          FX("burst", anchor="feet", size=3.4, count=28, dur=1.8, color="main", motif="ember"),
          FX("shake", intensity=0.5, dur=0.3)]),
    # the riding guard: saber held forward across the horse's neck
    K(0.4, ride(lt=(-2, 0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.4, 0.1, -0.7, 0.8), aim=(-0.3, 0.3, -0.9)),
      ease="inout", hold=0.8,
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=2.0, color="second", motif="leaf")]),
], notes="Kneels at the grave, lifts out the head, sets it on (the skull ignites), vaults up, rears, stamps fire, guard.")

KIT = Kit("The Headless Horseman", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="v4 choreography: Irving's trooper, every clip played astride the black charger.")
