"""The Headless Horseman (Fable, a cavalry saber; always mounted): The Hessian's Black Charger.

Irving's trooper never leaves the saddle (his passive: he always rides the huge black horse), so every clip is played
astride: posting at the trot, standing in the stirrups, leaning out to cut, the charger rearing under him. His left
hand keeps the reins, or holds his own jack-o'-lantern head. v5: staged moves, contact hitstop, sound cues, extras
(plans/The_Headless_Horseman.json).
  M1   five cavalry cuts (6 to 14 studs): a forehand leaning far out to the right, a backhand leaning out to the left,
       an overhead chop standing in the stirrups and dropping back into the saddle, a moulinet whirled over his
       collar into a flat cut, and the charger rearing and stamping down.
  Z    Hurled from the Stirrups: up in the stirrups the head flares, a left-handed pitcher's wind-up, the 80-stud lob,
       the saber points at the landing | recast: Call It Home (the head flies back, scorching the line, caught) |
       tail: pats the collar. Hold: bowled along the ground from the saddle.
  X    Gallop for the Church Bridge: the saber marks the quarry, posting faster and faster, the passing cut, carried
       past looking back | recast on hit: Wheel About (the charger rears over the downed quarry, a backhand chop) |
       tail: a saber salute.
  C    Something Huge in the Gloom (from the head): hunched over the neck, he unfolds tall as the head's eyes flash
       white (0.4 s), arms flung wide: the fire ring and the Terror | tail: a pirouette with the saber flat, stillness.
  V    The Shattered Pumpkin (from the head): the open hand reaches at the head, the fist raised while it swells
       white-hot for 1 s, smashed down: it shatters | tail: a cut up through the falling shards, a new head grows.
  F    Every Night He Rides: saber up, the cannon's boom, 1.2 s later the charger leaps and they fuse into the
       Galloping Hessian, a bounding gallop, two huge arcs, rearing at the sky, the landing | tail: the riding guard.
  Awaken  The Rider Without a Name: kneels on foot at the grave, lifts the head out of the earth, sets it on his
       shoulders (the skull ignites), vaults into the saddle, rears with the saber high, stamps fire hoofprints,
       and settles into his riding guard.
  Extras  HeadAway (overlay loop: the collar burns green while the head is out), Regrow (overlay: hands to the
       collar, a new head kindles), Unhorsed (outcome: thrown from the saddle by a tier 4+ hit), Remount (passive:
       vaulting back into the saddle), F form: HessianCut (the Galloping Hessian's 18-stud saber arc) and Daybreak
       (Back Before Daybreak, the 90-stud gallop through every head).
"""
from powers_v4_lib import *  # noqa: F401,F403

KID = "the_headless_horseman/"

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
          sfx=[KID + "hoof_stamp"],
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
# Stage 1 (lock 1.15 s): up in the stirrups the head's fire flares (the warning), the wind-up, the 80-stud lob at
# 0.74 s, the saber pointing out the landing (its shadow marks it the whole way).
# Recast (0.7 s): Call It Home - the head flies straight back to his hand, scorching everyone on the line. If he
# doesn't recast, the head stays where it landed for 12 s as his eye (and the source of C and V).
Z_RECALL_HAND = dict(lt=(-8, -10, 0), lt_p=UP, ut=(-14, -10, 0), head=(10, 0, 0), R=(0.6, -0.5, 0.1, 0.85),
                     aim=(0.4, -0.8, 0), legs=STIRRUPS)
Z = Move(
    tap=Clip([
        # up in the stirrups, the jack-o'-lantern lifted high in his left hand: its fire roars up
        K(0.2, ride(lt=(2, 0, 0), lt_p=UP, ut=(8, 0, 0), head=(6, 0, 0), R=(0.6, -0.6, 0.0, 0.85),
                    aim=(0.4, -0.8, -0.2), L=(-0.2, 0.9, -0.3, 0.95), legs=STIRRUPS), ease="inout", hold=0.06,
          sfx=[KID + "head_flare"],
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="main"),
              FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.5, color="second", motif="ember")]),
        # the pitcher's wind-up, left arm cocked far back
        K(0.22, ride(lt=(6, 35, 0), lt_p=UP, ut=(10, 20, 0), head=(4, -25, 0), R=(0.7, -0.3, -0.5, 0.85),
                     aim=(0.5, -0.4, -0.75), L=(-0.7, 0.4, 0.6, 0.95), legs=STIRRUPS), ease="inout",
          label="gather", hold=0.14, tremble=1.6,
          fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.4, color="second")]),
        # the hurl: a long lob, 80 studs; a 12-stud burst of pumpkin fire where it lands
        K(0.12, ride(lt=(-8, -30, 0), lt_p=UP, ut=(-18, -20, 0), head=(12, 10, 0), R=(0.7, -0.4, 0.3, 0.85),
                     aim=(0.4, -0.6, 0.6), L=(0.0, 0.3, -1, 0.95), legs=STIRRUPS), snap=0.2, hit=True,
          tier="Medium", mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=4.0, range=80, speed=95, lob=True, trail=True, impact=True,
                 color="second", motif="ember"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="smoke")]),
        # sitting back down, the saber points out the landing spot: the ready pose
        K(0.22, ride(lt=(-2, 0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.15, 0.25, -1, 0.95), aim=(0.05, 0.12, -1)),
          ease="inout", hold=0.12),
        Cut("Call It Home", window=0.7, reoffer=12.0,
            strike=strike("line", knock="pull", power=3, reach=80, width=8),
            notes="Call the head home at once: it flies straight back to his hand, scorching everyone on the line "
                  "(tier 1, Payoff on anyone still burning). Without it the head stays 12 s as his eye."),
        # the left hand thrown open at the head: it comes flying home along the line
        K(0.14, ride(L=(-0.05, 0.25, -1, 0.95), **Z_RECALL_HAND), snap=0.1, hit=(0.0, 0.42), tier="Light",
          payoff=True, sfx=[KID + "recall"],
          fx=[FX("tether", anchor="hand_l", dist=40, width=1.4, dur=0.5, hand=True, color="main"),
              FX("burst", anchor="front", dist=20, size=2.0, count=16, dur=0.5, color="main", motif="ember")]),
        K(0.2, ride(L=(-0.1, 0.3, -0.95, 0.95), **dict(Z_RECALL_HAND, lt=(-10, -12, 0), ut=(-16, -12, 0))),
          ease="inout", hold=0.1, tremble=1.2),
        # the catch: the head slaps into his palm, the arm jolting back to the shoulder
        K(0.1, ride(lt=(8, 10, 0), lt_p=UP, ut=(10, 8, 0), head=(-4, 0, 0), R=(0.6, -0.5, 0.1, 0.85),
                    aim=(0.4, -0.8, 0), L=(-0.25, 0.35, -0.4, 0.6), legs=STIRRUPS), ease="out",
          sfx=[KID + "head_catch"],
          fx=[FX("burst", anchor="hand_l", size=2.0, count=18, dur=0.5, color="second", motif="ember"),
              FX("shake", intensity=0.25, dur=0.15)]),
        # set back on the collar
        K(0.22, ride(lt=(0, 0, 0), ut=(2, 0, 0), head=(0, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3),
                     L=(0.05, 0.75, -0.35, 0.42)), ease="inout", hold=0.08,
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=0.7, color="main", motif="ember")]),
        Tail("He pats the collar where the head sits again, tilts it straight, and takes up the reins."),
        K(0.18, ride(lt=(0, 0, 0), ut=(2, 0, -4), head=(0, 0, -10), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3),
                     L=(0.05, 0.7, -0.4, 0.45)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=1.0, color="main", motif="smoke")]),
        K(0.3, ride(lt=(0, 0, 0), ut=(-2, 0, 0), head=(2, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
          ease="inout", hold=0.15),
    ], notes="Lifts the flaring head in the stirrups, winds up, lobs it 80 studs, points at the landing (stage 1, "
             "1.15 s); recast: Call It Home, the head flies back scorching the line; tail: pats the collar."),
    # the hold: bowled underhand along the ground from the saddle (rolls up to 60 studs, through 3 enemies)
    release=Clip([
        K(0.2, ride(lt=(-12, 20, 18), ut=(-22, 12, 14), head=(14, 0, 0), R=(0.65, -0.3, -0.2, 0.85),
                    aim=(0.4, -0.5, -0.7), L=(-0.45, -0.7, 0.55, 0.95)), ease="inout", hold=0.1),
        K(0.12, ride(lt=(-14, -8, 20), ut=(-24, -6, 14), head=(16, 0, 0), R=(0.65, -0.3, -0.2, 0.85),
                     aim=(0.4, -0.5, -0.7), L=(-0.1, -0.7, -0.7, 0.95)), snap=0.15, hit=True, tier="Light",
          mark="Release", sfx=[KID + "head_flare"],
          fx=[FX("projectile", anchor="hand_l", size=4.0, range=60, speed=60, trail=True, impact=True,
                 color="second", motif="ember"),
              FX("burst", anchor="front", dist=3, size=1.8, count=16, dur=0.5, color="main", motif="ember")]),
        K(0.3, ride(lt=(-4, -6, 6), ut=(-10, -4, 4), head=(8, 0, 0), R=(0.5, -0.4, -0.3, 0.85),
                    aim=(0.3, -0.6, -0.7), L=(-0.05, -0.4, -0.8, 0.85)), ease="inout", hold=0.6,
          fx=[FX("trail", anchor="front", dist=10, dur=1.0, width=2.0, afterimages=0, color="main")]),
        K(0.3, ride(lt=(0, 0, 0), ut=(-2, 0, 0), head=(2, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
          ease="inout", hold=0.2),
    ], notes="Hold: leaning low out of the saddle, he bowls the head underhand along the ground (up to 60 studs)."),
    strike=strike("circle", knock="back", power=8, radius=12, centre=80),
    release_strike=strike("line", knock="back", power=4, reach=60, width=8),
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hand_l", size=1.2, count=6, dur=0.4, loop=True, color="main", motif="ember")],
)

# =========================================================================================== X: Gallop for the Church Bridge
# Stage 1 (lock 1.2 s): the saber marks the quarry (the green lantern over them and a hollow toll: the warning),
# posting faster and faster, the passing cut (the catch), carried past looking back. If the quarry flees, game code
# loops the posting strides (up to 4 s) until the catch; any other input breaks off the chase.
# Recast on hit (0.6 s): Wheel About - the charger rears over the downed quarry and he chops down backhand.
POST_UP = dict(lt=(-6, 0, 0), lt_p=(0, 0.45, 0), ut=(-22, 0, 0), head=(18, 0, 0), R=(0.55, -0.4, 0.4, 0.85),
               aim=(0.3, -0.3, 0.9), legs=STIRRUPS)
POST_DOWN = dict(lt=(-4, 0, 0), lt_p=(0, 0.02, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.55, -0.45, 0.35, 0.85),
                 aim=(0.3, -0.35, 0.9))
X = Move(
    tap=Clip([
        # the saber points out the quarry: a green lantern-glow hangs over them
        K(0.22, ride(lt=(-2, 0, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.15, 0.2, -1, 0.95), aim=(0, 0.1, -1)),
          ease="inout", label="gather", hold=0.1, tremble=1.0, sfx=[KID + "hunt_toll"],
          fx=[FX("zone", anchor="front", dist=40, radius=6, dur=2.0, color="main"),
              FX("pillar", anchor="front", dist=40, radius=3, height=40, dur=0.9, color="main"),
              FX("charge", anchor="tip", size=1.6, dur=0.4, color="main")]),
        # posting at the gallop, faster and faster
        K(0.16, ride(**POST_UP), ease="out", label="release", mark="VFX_Gallop", sfx=[KID + "hoofbeats"],
          fx=[FX("trail", anchor="root", dur=1.2, width=5.0, afterimages=5, color="dark"),
              FX("ring", anchor="feet", radius=5, dur=0.35, width=1.0, color="accent")]),
        K(0.13, ride(**POST_DOWN), ease="in",
          fx=[FX("ring", anchor="feet", radius=5, dur=0.35, width=1.0, color="accent")]),
        K(0.11, ride(**POST_UP), ease="out",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=1.1, color="accent")]),
        K(0.1, ride(**POST_DOWN), ease="in",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.35, width=1.2, color="main"),
              FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        # the catch: a passing cut, leaning out to the right
        K(0.1, ride(lt=(-6, -20, -14), ut=(-16, -15, -8), head=(12, 0, 0), R=(0.85, -0.35, -0.4, 1),
                    aim=(0.7, -0.5, -0.5)), snap=0.2, hit=True, tier="Heavy", sfx=[KID + "saber_ring"],
          fx=[FX("slash", anchor="root", radius=12, arc=180, tilt=-10, spin=-1, width=1.8, dur=0.3,
                 color="second", particles=True),
              FX("burst", anchor="front", dist=6, size=2.6, count=24, dur=0.7, color="second", motif="spark"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # carried past, the empty collar turned back at the downed quarry: the wheel-about decision
        K(0.16, ride(lt=(-2, -28, -4), ut=(-6, -22, -2), head=(4, 18, 0), R=(0.75, -0.45, 0.2, 0.9),
                     aim=(0.5, -0.6, 0.35)), ease="inout", hold=0.06),
        Cut("Wheel About", window=0.6, on_hit=True,
            strike=strike("circle", knock="down", power=4, radius=8, centre=3),
            notes="Hit-confirm: the charger rears round over the downed quarry and he chops down backhand: a "
                  "second hit that keeps them down 0.5 s more. Otherwise he rides on clear (20% refund)."),
        # the charger rears round, saber cocked over the left shoulder
        K(0.2, ride(lt=(18, 10, 0), lt_p=(0, 0.65, 0), ut=(8, 10, 0), head=(-6, 0, 0), R=(-0.35, 0.85, 0.25, 0.95),
                    aim=(-0.3, 0.9, 0.4), L=(0.15, 0.35, -0.45, 0.6), legs=GRIP), ease="out", hold=0.1,
          sfx=[KID + "neigh"],
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=0.8, color="dark", motif="smoke")]),
        K(0.08, ride(lt=(4, 20, 6), lt_p=(0, 0.3, 0), ut=(-4, 15, 4), head=(4, 0, 0), R=(-0.6, 0.4, -0.5, 0.95),
                     aim=(-0.5, 0.3, -0.8), legs=GRIP), ease="in"),
        # down with a backhand chop at the ground on the left
        K(0.08, ride(lt=(-8, 20, 16), ut=(-16, 15, 10), head=(14, 0, 0), R=(-0.8, -0.5, -0.4, 1),
                     aim=(-0.6, -0.7, -0.4)), ease="in", snap=0.15, hit=True, tier="Heavy", payoff=True,
          sfx=[KID + "saber_ring"],
          fx=[FX("slash", anchor="root", radius=11, arc=170, tilt=60, spin=1, width=2.0, dur=0.3, color="second",
                 particles=True),
              FX("ring", anchor="front", dist=3, radius=8, dur=0.5, width=1.6, color="main"),
              FX("burst", anchor="front", dist=3, size=2.4, count=22, dur=0.7, color="main", motif="ember"),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.14, ride(lt=(-4, 18, 12), ut=(-10, 12, 8), head=(12, 0, 0), R=(-0.75, -0.45, -0.45, 0.98),
                     aim=(-0.55, -0.65, -0.5)), hold=0.1),
        Tail("A saber salute: the hilt raised to the empty collar, then the blade lowered."),
        K(0.25, ride(lt=(0, 0, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(-0.15, 0.55, -0.4, 0.45), aim=(0.05, 1, 0.1)),
          ease="inout", hold=0.4,
          fx=[FX("burst", anchor="tip", size=1.6, count=12, dur=1.0, color="main", motif="spark")]),
        K(0.25, ride(lt=(0, 0, 0), ut=(-2, 0, 0), head=(2, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
          ease="inout", hold=0.1),
    ], notes="Marks the quarry, posts faster and faster, the passing cut (stage 1, 1.2 s); recast on hit: Wheel "
             "About, rearing over the downed quarry into a backhand chop; tail: a saber salute."),
    # the hold: the vault. Folded low over the neck in the saddle, the charger springs, clears the wall or the gap in
    # the air (30 studs, knees clamped, saber swept back high), lands light and rides on.
    release=Clip([
        K(0.18, ride(lt=(-10, 0, 0), lt_p=(0, -0.1, 0), ut=(-28, 0, 0), head=(22, 0, 0), R=(0.6, -0.3, 0.4, 0.85),
                     aim=(0.3, -0.4, 0.9), L=(0.05, -0.35, -0.5, 0.5), legs=GRIP), ease="inout", hold=0.08,
          tremble=1.4, sfx=[KID + "hoofbeats"],
          fx=[FX("burst", anchor="feet", size=2.0, count=14, dur=0.5, color="dark", motif="smoke"),
              FX("trail", anchor="root", dur=0.4, width=4.0, afterimages=3, color="dark")]),
        # the spring: up out of the saddle as the charger launches, reins and saber thrown forward
        K(0.12, ride(lt=(-14, 0, 0), lt_p=(0, 0.9, 0), ut=(-20, 0, 0), head=(16, 0, 0), R=(0.5, 0.3, -0.6, 0.9),
                     aim=(0.3, 0.5, -0.8), L=(0.1, -0.1, -0.7, 0.7), legs=STIRRUPS), snap=0.2, mark="VFX_Vault",
          sfx=[KID + "neigh"],
          fx=[FX("ring", anchor="feet", radius=6, width=1.2, dur=0.4, color="accent"),
              FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="dark", motif="smoke")]),
        # clearing it: high in the air, folded in a jumping seat, knees clamped, the saber swept back high
        K(0.26, ride(lt=(-18, 0, 0), lt_p=(0, 2.4, 0), ut=(-26, 0, 0), head=(24, 0, 0), R=(0.45, 0.85, 0.35, 0.92),
                     aim=(0.2, 0.9, 0.4), L=(0.1, -0.2, -0.7, 0.7), legs=GRIP), ease="out", hold=0.06,
          fx=[FX("trail", anchor="root", dur=0.5, width=5.0, afterimages=5, color="dark"),
              FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="main", motif="ember")]),
        # coming down, sitting back to take the landing
        K(0.2, ride(lt=(6, 0, 0), lt_p=(0, 1.0, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.65, 0.1, 0.25, 0.85),
                    aim=(0.4, -0.1, 0.9), L=(0.1, -0.25, -0.6, 0.6), legs=STIRRUPS), ease="in"),
        # down light, no impact: if his head lies within 30 studs it flies back to him here
        K(0.12, ride(lt=(-6, 0, 0), lt_p=(0, 0.02, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.55, -0.45, 0.35, 0.85),
                     aim=(0.3, -0.35, 0.9)), ease="in", mark="Land", hit=(0.0, 0.08), tier="Light",
          sfx=[KID + "hoof_stamp"],
          fx=[FX("ring", anchor="feet", radius=8, width=1.0, dur=0.4, color="accent"),
              FX("ring", anchor="feet", radius=30, width=0.8, dur=0.6, color="main")]),
        # riding on: one posting stride, then the saber laid back on his shoulder
        K(0.16, ride(lt=(-4, 0, 0), lt_p=(0, 0.4, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.5, -0.35, 0.3, 0.85),
                     aim=(0.25, -0.2, 0.95), legs=STIRRUPS), ease="out",
          fx=[FX("ring", anchor="feet", radius=5, dur=0.35, width=1.0, color="accent")]),
        K(0.3, ride(lt=(0, 0, 0), ut=(2, 0, 0), head=(2, 0, 0), R=(0.35, 0.3, 0.15, 0.55), aim=(0.1, 0.5, 0.85)),
          ease="inout", hold=0.35),
    ], notes="Hold: the vault. Folded low over the neck, the charger springs and clears walls, gaps and enemies "
             "(30 studs) with him clamped in a jumping seat, lands light with no impact (a head within 30 studs "
             "flies back to him) and rides on, saber on his shoulder."),
    strike=strike("line", knock="down", power=6, reach=50, width=10),
    release_strike=strike("circle", knock="none", power=0, radius=30, damage=False),
    release_motion=leap("VFX_Vault", "Land", 30, 8),
    motion=dash("VFX_Gallop", "HitStart", 50),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="dark"),
             FX("zone", anchor="front", dist=40, radius=6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Something Huge in the Gloom
# From the Head. Stage 1 (lock 1.27 s): hunched over the neck; he unfolds tall while the head's eyes flash white
# (exactly 0.4 s before the eruption, the design's warning); arms flung wide: the 20-stud ring of green fire around
# the head and the Terror. Tail: the charger pirouettes with the saber out flat, then dead still.
C = Move(
    tap=Clip([
        # hunched low over the horse's neck, arms in, in the gloom
        K(0.2, ride(lt=(-6, 0, 0), ut=(-30, 0, 0), head=(20, 0, 0), R=(0.3, -0.55, -0.45, 0.6), aim=(0.1, -0.6, -0.8),
                    L=(0.0, -0.45, -0.55, 0.55), legs=GRIP), ease="inout", hold=0.1,
          fx=[FX("darken", intensity=0.45, dur=2.4),
              FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="dark", motif="smoke")]),
        # he unfolds tall in the stirrups as the shadow-rider rears out of the head; its eyes flash white
        K(0.4, ride(lt=(6, 0, 0), lt_p=UP, ut=(10, 0, 0), head=(10, 0, 0), R=(0.75, 0.55, -0.1, 0.95),
                    aim=(0.6, 0.75, -0.1), L=(-0.75, 0.55, -0.1, 0.95), legs=STIRRUPS), ease="inout",
          label="gather", hold=0.21, tremble=1.4, sfx=[KID + "eyes_flash"],
          fx=[FX("hero", shape="giant", species="avatar", anchor="front", dist=30, size=30, strike=0.4, dur=2.0,
                 color="dark", color2="main"),
              FX("burst", anchor="front", dist=30, size=1.2, count=8, dur=0.4, color="core", motif="spark"),
              FX("charge", anchor="front", dist=30, size=4.0, dur=0.4, color="main")]),
        # arms flung wide: the ring of green fire and the terror
        K(0.12, ride(lt=(10, 0, 0), lt_p=UP, ut=(14, 0, 0), head=(14, 0, 0), R=(0.95, 0.3, 0.1, 0.95),
                     aim=(0.8, 0.55, 0.2), L=(-0.95, 0.3, 0.1, 0.95), legs=STIRRUPS), snap=0.2, hit=True,
          tier="Medium", label="release", sfx=[KID + "shadow_neigh"],
          fx=[FX("ring", anchor="front", dist=30, radius=20, dur=0.8, width=3.0, count=2, color="main"),
              FX("burst", anchor="front", dist=30, size=4.5, count=40, dur=1.0, color="main", motif="ember"),
              FX("flash", intensity=0.3, dur=0.15, color="dark"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.12, ride(lt=(8, 0, 0), lt_p=UP, ut=(12, 0, 0), head=(12, 0, 0), R=(0.9, 0.25, 0.0, 0.95),
                     aim=(0.75, 0.5, 0.15), L=(-0.9, 0.25, 0.0, 0.95), legs=STIRRUPS), hold=0.05),
        Tail("The charger pirouettes with the saber out flat, then he sits dead still while green fire spills."),
        K(0.4, ride(lt=(-2, 0, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.95, 0.0, -0.15, 0.95), aim=(1, 0.0, -0.15),
                    L=REINS), spin=360,
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=3, spin=1, width=1.4, dur=0.4, color="second",
                 delay=-0.3),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=1.6, color="main")]),
        K(0.3, ride(lt=(0, 0, 0), ut=(2, 0, 0), head=(0, 0, 0), R=(0.45, -0.75, -0.1, 0.9), aim=(0.2, -1, -0.15)),
          ease="inout", hold=0.5,
          fx=[FX("zone", anchor="front", dist=30, radius=20, dur=1.8, color="main"),
              FX("burst", anchor="root", size=2.4, count=16, dur=1.6, color="dark", motif="smoke")]),
    ], notes="Hunched in the gloom, unfolds tall as the head's eyes flash, flings his arms: the fire ring and the "
             "Terror around the head (stage 1, 1.27 s); tail: a pirouette, then stillness."),
    strike=strike("circle", knock="back", power=8, radius=20, centre=30),
    release_strike=strike("line", knock="down", power=6, reach=40, width=10),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="dark"),
             FX("zone", anchor="front", dist=30, radius=20, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: The Shattered Pumpkin
# From the Head. Stage 1 (lock 1.37 s): the open left hand reaches at the head and it starts to swell; the fist is
# raised and trembles while the head glows white-hot for exactly 1 s; smashed down: it shatters (30 studs).
# Tail: a cut up through the falling shards, both hands at the collar as a new head grows, the reins.
V = Move(
    tap=Clip([
        # the open hand reaches toward the head out on the field: it begins to swell
        K(0.2, ride(lt=(-4, -10, 0), ut=(-8, -8, 0), head=(6, 0, 0), R=(0.6, -0.6, 0.1, 0.85), aim=(0.4, -0.85, 0),
                    L=(0.0, 0.3, -1, 0.95)), ease="inout", hold=0.1, sfx=[KID + "swell"],
          fx=[FX("charge", anchor="front", dist=30, size=3.0, dur=1.0, color="core"),
              FX("burst", anchor="hand_l", size=1.4, count=10, dur=0.6, color="main", motif="ember")]),
        # the fist raised overhead, trembling, as the head glows white-hot
        K(0.32, ride(lt=(10, 0, 0), lt_p=UP, ut=(12, 0, 0), head=(14, 0, 0), R=(0.6, -0.5, 0.2, 0.85),
                     aim=(0.4, -0.8, 0.2), L=(-0.1, 1, 0, 0.95), legs=STIRRUPS), ease="inout", label="gather",
          hold=0.41, tremble=1.8,
          fx=[FX("cracks", anchor="front", dist=30, radius=14, dur=1.0, color="main"),
              FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="core")]),
        # smashed down: out there the head bursts in a 30-stud blast of burning rind and seeds
        K(0.1, ride(lt=(-8, 0, 0), ut=(-26, 0, 0), head=(18, 0, 0), R=(0.6, -0.5, 0.2, 0.85), aim=(0.4, -0.8, 0.2),
                    L=(0.0, -0.5, -0.9, 0.95)), ease="in", snap=0.15, hit=True, tier="Heavy", label="release",
          sfx=[KID + "shatter"],
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=50, dur=1.0, color="main", motif="ember"),
              FX("ring", anchor="front", dist=30, radius=30, dur=0.8, width=3.0, count=2, color="accent"),
              FX("debris", anchor="front", dist=30, count=20, size=2.2, dur=1.4),
              FX("flash", intensity=0.45, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.12, ride(lt=(-6, 0, 0), ut=(-20, 0, 0), head=(14, 0, 0), R=(0.6, -0.5, 0.2, 0.85), aim=(0.4, -0.8, 0.2),
                     L=(0.0, -0.45, -0.85, 0.92)), hold=0.05),
        Tail("A cut up through the falling shards, then both hands at the empty collar as a new head grows."),
        K(0.14, ride(lt=(-4, 25, 0), ut=(-10, 20, 0), head=(8, 0, 0), R=(-0.4, -0.6, -0.5, 0.9),
                     aim=(-0.4, -0.7, -0.55)), ease="inout"),
        K(0.1, ride(lt=(4, -20, 0), lt_p=UP, ut=(10, -15, 0), head=(-6, 0, 0), R=(0.6, 0.8, -0.4, 0.95),
                    aim=(0.45, 0.8, -0.4), legs=STIRRUPS), snap=0.2,
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=70, spin=1, width=1.8, dur=0.3, color="second",
                 particles=True)]),
        K(0.3, ride(lt=(0, 0, 0), ut=(4, 0, 0), head=(0, 0, 0), R=(-0.25, 0.6, -0.35, 0.45), aim=(0.2, 1, 0.2),
                    L=(0.3, 0.6, -0.35, 0.45)), ease="inout", hold=0.4, tremble=1.0, sfx=[KID + "regrow"],
          fx=[FX("burst", anchor="head", size=2.4, count=20, dur=1.0, color="main", motif="ember"),
              FX("aura", anchor="root", size=1.6, dur=1.2, color="main")]),
        K(0.25, ride(lt=(0, 0, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
          ease="inout", hold=0.2),
    ], notes="Reaches at the head, raises the fist while it swells white-hot for 1 s, smashes it down: it shatters "
             "(stage 1, 1.37 s); tail: a cut through the shards, a new head grows."),
    release=Clip([
        # the white-hot head flies back into his left glove; he drops into the saddle and spurs
        K(0.16, ride(lt=(-4, 0, 0), lt_p=(0, 0.1, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.55, -0.55, 0.4, 0.85),
                     aim=(0.3, -0.55, 0.8), L=(-0.4, 0.55, 0.1, 0.85), legs=GRIP), ease="in", snap=0.15, hold=0.06,
          sfx=[KID + "head_catch"],
          fx=[FX("burst", anchor="hand_l", size=2.0, count=18, dur=0.6, color="main", motif="ember"),
              FX("charge", anchor="hand_l", size=2.2, dur=1.0, color="core")]),
        # the 40-stud charge: posting hard, the blazing head held out ahead like a lantern
        K(0.14, ride(lt=(-8, 0, 0), lt_p=(0, 0.45, 0), ut=(-24, 0, 0), head=(20, 0, 0), R=(0.55, -0.6, 0.45, 0.85),
                     aim=(0.3, -0.5, 0.8), L=(-0.3, 0.6, -0.7, 0.9), legs=STIRRUPS), ease="out", mark="VFX_Gallop",
          sfx=[KID + "hoofbeats"],
          fx=[FX("trail", anchor="root", dur=1.0, width=5.0, afterimages=5, color="dark"),
              FX("trail", anchor="hand_l", dur=0.9, width=1.6, afterimages=0, color="core"),
              FX("ring", anchor="feet", radius=5, dur=0.35, width=1.0, color="accent")]),
        K(0.12, ride(lt=(-6, 0, 0), lt_p=(0, 0.02, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.55, -0.6, 0.45, 0.85),
                     aim=(0.3, -0.5, 0.8), L=(-0.3, 0.5, -0.75, 0.9)), ease="in",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=1.1, color="accent")]),
        K(0.12, ride(lt=(-8, 0, 0), lt_p=(0, 0.45, 0), ut=(-24, 0, 0), head=(20, 0, 0), R=(0.55, -0.6, 0.45, 0.85),
                     aim=(0.3, -0.5, 0.8), L=(-0.3, 0.6, -0.7, 0.9), legs=STIRRUPS), ease="out",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=1.1, color="accent")]),
        K(0.11, ride(lt=(-6, 0, 0), lt_p=(0, 0.02, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.55, -0.6, 0.45, 0.85),
                     aim=(0.3, -0.5, 0.8), L=(-0.3, 0.5, -0.75, 0.9)), ease="in",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=1.1, color="accent")]),
        K(0.11, ride(lt=(-9, 0, 0), lt_p=(0, 0.45, 0), ut=(-26, 0, 0), head=(22, 0, 0), R=(0.55, -0.6, 0.45, 0.85),
                     aim=(0.3, -0.5, 0.8), L=(-0.3, 0.65, -0.68, 0.9), legs=STIRRUPS), ease="out",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.35, width=1.1, color="accent")]),
        K(0.1, ride(lt=(-6, 0, 0), lt_p=(0, 0.02, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.55, -0.6, 0.45, 0.85),
                     aim=(0.3, -0.5, 0.8), L=(-0.3, 0.5, -0.75, 0.9)), ease="in",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.35, width=1.2, color="main"),
              FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        # up in the stirrups at full tilt, the head cocked back over his shoulder
        K(0.12, ride(lt=(6, 0, 0), lt_p=UP, ut=(8, 0, 0), head=(10, 0, 0), R=(0.55, -0.55, 0.4, 0.85),
                     aim=(0.3, -0.55, 0.8), L=(-0.25, 0.9, 0.2, 0.92), legs=STIRRUPS), ease="out", hold=0.05,
          tremble=1.6, fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.3, color="core")]),
        # hurled point-blank at the end of the charge: it shatters in a 25-stud blast
        K(0.09, ride(lt=(-12, -14, 0), ut=(-30, -18, 0), head=(20, 0, 0), R=(0.55, -0.5, 0.4, 0.85),
                     aim=(0.3, -0.55, 0.8), L=(0.1, -0.45, -0.9, 0.95)), ease="in", snap=0.15, hit=True,
          tier="Heavy", mark="VFX_Hurl", sfx=[KID + "shatter"],
          fx=[FX("burst", anchor="front", dist=4, size=6.0, count=50, dur=1.0, color="main", motif="ember"),
              FX("ring", anchor="front", dist=4, radius=25, dur=0.8, width=3.0, count=2, color="accent"),
              FX("debris", anchor="front", dist=4, count=20, size=2.2, dur=1.4),
              FX("flash", intensity=0.45, dur=0.2, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.12, ride(lt=(-10, -10, 0), ut=(-24, -14, 0), head=(16, 0, 0), R=(0.55, -0.5, 0.4, 0.85),
                     aim=(0.3, -0.55, 0.8), L=(0.05, -0.45, -0.85, 0.92)), hold=0.05),
        # the charger rears up out of the blast, the saber raised high
        K(0.22, ride(lt=(16, 0, 0), lt_p=(0, 0.6, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.3, 0.9, 0.1, 0.95),
                     aim=(0.2, 1, 0.2), L=(0.15, 0.35, -0.45, 0.6), legs=GRIP), ease="out", hold=0.1,
          sfx=[KID + "neigh"],
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=0.8, color="dark", motif="smoke")]),
        # back in the saddle, the left hand at the empty collar as a new head kindles
        K(0.3, ride(lt=(0, 0, 0), ut=(4, 0, 0), head=(0, 0, 0), R=(0.35, 0.75, -0.1, 0.8), aim=(0.15, 1, 0.1),
                    L=(-0.2, 0.6, -0.3, 0.45)), ease="inout", hold=0.35, tremble=1.0, sfx=[KID + "regrow"],
          fx=[FX("burst", anchor="head", size=2.4, count=20, dur=1.0, color="main", motif="ember"),
              FX("aura", anchor="root", size=1.6, dur=1.2, color="main")]),
        K(0.25, ride(lt=(0, 0, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
          ease="inout", hold=0.2),
    ], notes="Hold: the charge. The head flies back into his glove, he gallops 40 studs posting hard with it held out "
             "like a lantern, rises in the stirrups and hurls it point-blank: it shatters in a 25-stud blast; the "
             "charger rears out of it and a new head kindles."),
    strike=strike("circle", knock="back", power=20, radius=30, centre=30),
    release_strike=strike("circle", knock="back", power=12, radius=25, centre=4),
    release_motion=dash("VFX_Gallop", "VFX_Hurl", 40),
    hold_fx=[FX("charge", anchor="hand_l", size=2.4, dur=0.4, loop=True, color="core"),
             FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="dark")],
)

# =========================================================================================== F: Every Night He Rides
# Committed under super armour from the raised saber to the landing. The cannon booms at 0.57 s; 1.2 s later (the
# design's warning) the charger leaps and horse and rider fuse (ModelSwap 1.77 s). Back Before Daybreak, the recast
# during the 16 s form, is the Daybreak extra; the Galloping Hessian's own saber arc is HessianCut.
F = Move(
    tap=Clip([
        # the saber raised to the sky
        K(0.3, ride(lt=(4, 0, 0), lt_p=UP, ut=(10, 0, 0), head=(14, 0, 0), R=(0.3, 1, 0, 0.95), aim=(0.1, 1, 0.1),
                    legs=STIRRUPS), ease="inout", hold=0.1, mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.6, dur=9.0),
              FX("charge", anchor="tip", size=3.0, dur=0.6, color="main")]),
        # the cannon booms: 1.2 s of warning across the whole field
        K(0.1, ride(lt=(12, 0, 0), lt_p=UP, ut=(16, 0, 0), head=(18, 0, 0), R=(0.35, 1, 0.1, 0.95),
                    aim=(0.15, 1, 0.2), legs=STIRRUPS), snap=0.1, hold=0.85, tremble=1.6, sfx=[KID + "cannon"],
          fx=[FX("flash", intensity=0.6, dur=0.25, color="accent"),
              FX("ring", anchor="feet", radius=60, dur=1.0, width=3.0, color="accent"),
              FX("field", anchor="feet", radius=90, dur=6.0, color="main"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # the charger leaps: horse and rider fuse into the Galloping Hessian
        K(0.28, ride(lt=(16, 0, 0), lt_p=(0, 2.2, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.5, 0.9, 0.1, 0.95),
                     aim=(0.3, 1, 0.2), L=(0.15, 0.35, -0.45, 0.6), legs=GRIP), snap=0.15,
          mark=["ModelSwap", "VFX_Transform"],
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=48, strike=0.1, dur=5.0,
                 color="main", color2="dark"),
              FX("pillar", anchor="feet", radius=12, height=160, dur=1.0, color="main"),
              FX("burst", anchor="root", size=7.0, count=55, dur=1.2, color="main", motif="ember"),
              FX("aura", anchor="root", size=2.6, dur=5.0, persist=True, color="main")]),
        # a bounding gallop through the air
        K(0.22, ride(lt=(-6, 0, 0), lt_p=(0, 1.4, 0), ut=(-20, 0, 0), head=(16, 0, 0), R=(0.55, -0.4, 0.4, 0.85),
                     aim=(0.3, -0.3, 0.9), legs=STIRRUPS), ease="in", sfx=[KID + "hoofbeats"],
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
                    aim=(0.7, -0.4, -0.6)), snap=0.2, hit=True, tier="Medium", sfx=[KID + "saber_ring"],
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=-20, spin=-1, width=3.0, dur=0.35,
                 color="second", particles=True),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.12, ride(lt=(-6, 25, 14), lt_p=(0, 1.6, 0), ut=(-16, 20, 8), head=(12, 0, 0), R=(-0.75, -0.35, -0.6, 1),
                     aim=(-0.65, -0.4, -0.6)), snap=0.2, hit=True, tier="Medium",
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=20, spin=1, width=3.0, dur=0.35, color="main",
                 particles=True),
              FX("shake", intensity=0.6, dur=0.3)]),
        # rearing at the sky, saber thrust high
        K(0.3, ride(lt=(20, 0, 0), lt_p=(0, 2.4, 0), ut=(10, 0, 0), head=(-2, 0, 0), R=(0.3, 1, 0.1, 0.95),
                    aim=(0.1, 1, 0.25), L=(0.15, 0.4, -0.45, 0.6), legs=GRIP), ease="out", hold=0.4, tremble=1.2,
          sfx=[KID + "neigh"],
          fx=[FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.0, color="main"),
              FX("burst", anchor="tip", size=3.0, count=24, dur=1.0, color="second", motif="ember")]),
        # down: the landing tramples everything round him
        K(0.12, ride(lt=(-8, 0, 0), lt_p=(0, 0.0, 0), ut=(-18, 0, 0), head=(16, 0, 0), R=(0.4, -0.2, -0.85, 1),
                     aim=(0.15, -0.55, -0.8)), ease="in", snap=0.15, hit=True, tier="Ultimate",
          mark=["Impact", "VFX_Ultimate", "Land", "SuperArmorEnd@+0.3"], sfx=[KID + "hoof_stamp"],
          fx=[FX("flash", intensity=0.7, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=5.0, count=3, color="main"),
              FX("burst", anchor="root", size=7.0, count=50, dur=1.2, color="second", motif="ember"),
              FX("cracks", anchor="feet", radius=30, dur=2.0, color="main"),
              FX("debris", anchor="feet", count=24, size=2.4, dur=1.6),
              FX("shake", intensity=1.2, dur=0.8)]),
        K(0.12, ride(lt=(-6, 0, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.4, -0.25, -0.8, 0.98),
                     aim=(0.15, -0.6, -0.75)), hold=0.3),
        Tail("The Galloping Hessian settles into its riding guard, saber across the neck, embers falling."),
        K(0.4, ride(lt=(-2, 0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.4, 0.1, -0.7, 0.8), aim=(-0.3, 0.3, -0.9)),
          ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.2, color="main", motif="ember"),
              FX("zone", anchor="feet", radius=40, dur=2.4, color="main")]),
    ], notes="Saber up to the cannon's boom, 1.2 s later the charger leaps (fusion), a bounding gallop, two arcs, "
             "rears, lands (Ultimate); tail: the riding guard."),
    strike=strike("circle", knock="back", power=12, at="VFX_Ultimate", radius=40),
)

# =========================================================================================== Awakening: The Rider Without a Name
AWAKEN = Clip([
    # on foot, kneeling at the grave, the saber planted; the midnight bell
    K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -0.82, 0), ut=(-10, 0, 0), head=(-14, 0, 0), R=(0.25, -0.5, -0.5, 0.7),
             aim=(0, -1, -0.1), L=(-0.3, -0.5, -0.4, 0.6), feet=kneel("R")), ease="inout", hold=0.6,
      sfx=[KID + "midnight_bell"],
      fx=[FX("darken", intensity=0.55, dur=8.0),
          FX("burst", anchor="feet", size=3.0, count=20, dur=1.6, color="dark", motif="smoke")]),
    # he lifts the head out of the earth
    K(0.4, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(0.25, -0.5, -0.5, 0.7),
             aim=(0, -1, -0.1), L=(-0.1, -0.85, -0.5, 0.95), feet=kneel("R")), ease="inout", hold=0.2),
    K(0.5, S(lt=(-2, 0, 0), lt_p=(0, -0.8, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.25, -0.5, -0.5, 0.7),
             aim=(0, -1, -0.1), L=(0.1, 0.4, -0.7, 0.8), feet=kneel("R")), ease="inout", hold=0.3, tremble=1.0,
      fx=[FX("charge", anchor="hand_l", size=3.0, dur=1.0, color="main"),
          FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.8, color="second", motif="ember")]),
    # stands and sets it on his shoulders: the skull ignites - the change
    K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.4, -0.6, -0.2, 0.8),
             aim=(0.2, -1, -0.1), L=(0.15, 0.95, -0.15, 0.62), feet=stand(0.65)), ease="inout", mark="VFX_Windup"),
    K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.4, -0.6, -0.2, 0.8),
              aim=(0.2, -1, -0.1), L=(0.1, 0.8, -0.2, 0.45), feet=stand(0.65)), snap=0.15, hitstop=0.25, hold=0.4,
      tremble=1.4, mark=["ModelSwap", "VFX_Awaken"], sfx=[KID + "skull_ignite"],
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
    K(0.3, ride(lt=(20, 0, 0), lt_p=(0, 0.7, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.3, 1, 0, 0.95),
                aim=(0.1, 1, 0.2), L=(0.15, 0.4, -0.45, 0.6), legs=GRIP), ease="inout", hold=0.6, tremble=1.0,
      sfx=[KID + "neigh"],
      fx=[FX("rays", anchor="feet", radius=30, count=8, height=160, dur=2.0, color="main")]),
    # fire hoofprints: stamp, stamp
    K(0.12, ride(lt=(-8, 0, 0), lt_p=(0, 0.0, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.5, 0.3, -0.5, 0.85),
                 aim=(0.3, 0.6, -0.7)), ease="in", snap=0.1, sfx=[KID + "hoof_stamp"],
      fx=[FX("ring", anchor="feet", radius=10, dur=0.6, width=2.0, color="main"),
          FX("burst", anchor="feet", size=3.0, count=24, dur=1.6, color="main", motif="ember")]),
    K(0.2, ride(lt=(6, 0, 0), lt_p=(0, 0.35, 0), ut=(0, 0, 0), head=(4, 0, 0), R=(0.5, 0.4, -0.45, 0.85),
                aim=(0.3, 0.7, -0.6), legs=STIRRUPS), ease="out"),
    K(0.12, ride(lt=(-8, 0, 0), lt_p=(0, 0.0, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.5, 0.3, -0.5, 0.85),
                 aim=(0.3, 0.6, -0.7)), ease="in", snap=0.1, mark="Land", sfx=[KID + "hoof_stamp"],
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=2.2, color="main"),
          FX("burst", anchor="feet", size=3.4, count=28, dur=1.8, color="main", motif="ember"),
          FX("shake", intensity=0.5, dur=0.3)]),
    # the riding guard: saber held forward across the horse's neck
    K(0.4, ride(lt=(-2, 0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.4, 0.1, -0.7, 0.8), aim=(-0.3, 0.3, -0.9)),
      ease="inout", hold=0.8,
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=2.0, color="second", motif="leaf")]),
], notes="Kneels at the grave, lifts out the head, sets it on (the skull ignites), vaults up, rears, stamps fire, guard.")


# =========================================================================================== v5 extras
# The signature's body tell: while the head is out on the field, green fire pours from the empty collar and he rides
# with the collar cocked toward it, saber resting across the pommel (upper body loop, over riding).
HEADLESS = dict(lt=(0, 0, 0), ut=(-4, 14, 8), head=(0, 0, 0), R=(-0.05, -0.35, -0.75, 0.62), aim=(-0.9, 0.15, -0.35),
                L=REINS)
HEAD_AWAY = Extra("HeadAway", Clip([
    K(0, ride(**HEADLESS), sfx=[KID + "collar_flame"],
      fx=[FX("aura", anchor="head", size=1.0, dur=1.6, color="main"),
          FX("burst", anchor="head", size=0.9, count=6, dur=0.8, color="main", motif="ember")]),
    K(0.8, ride(**dict(HEADLESS, ut=(-2, 18, 12), head=(-4, 0, 6))), ease="inout"),
    K(0.8, ride(**HEADLESS), ease="inout"),
], loop=True, mask="upper", notes="Head away (upper body loop): green fire pours from the empty collar, which stays "
                                   "cocked toward where the head lies; saber resting across the pommel."),
    role="overlay")

# A new head kindles on his shoulders (after V, after the head is broken and its 8 s are up, after a recall).
REGROW = Extra("Regrow", Clip([
    K(0.2, ride(lt=(0, 0, 0), ut=(4, 0, 0), head=(0, 0, 0), R=(-0.25, 0.6, -0.35, 0.45), aim=(0.2, 1, 0.2),
                L=(0.3, 0.6, -0.35, 0.45)), ease="inout", hold=0.3, tremble=1.0, sfx=[KID + "regrow"],
      fx=[FX("burst", anchor="head", size=2.0, count=18, dur=0.9, color="main", motif="ember"),
          FX("charge", anchor="head", size=1.6, dur=0.4, color="second")]),
    K(0.12, ride(lt=(2, 0, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.3, 0.7, -0.3, 0.5), aim=(0.2, 1, 0.2),
                 L=(0.35, 0.7, -0.3, 0.5)), snap=0.1,
      fx=[FX("flash", intensity=0.15, dur=0.1, color="main")]),
    K(0.25, ride(lt=(0, 0, 0), ut=(0, 0, 0), head=(0, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
      ease="inout"),
], mask="upper", notes="Regrow (upper body): both hands at the collar, the new head kindles, a little toss of it, "
                       "back to the reins."), role="overlay")

# The passive's outcome: a hit of tier 4+ throws him from the saddle for 3 s.
UNHORSED = Extra("Unhorsed", Clip([
    K(0.08, ride(lt=(24, 20, 10), lt_p=(0, 0.3, 0), ut=(16, 14, 6), head=(-10, 0, 0), R=(0.8, 0.4, 0.3, 0.9),
                 aim=(0.6, 0.6, 0.4), L=(-0.7, 0.5, 0.2, 0.9), legs=GRIP), ease="out", sfx=[KID + "unhorsed"]),
    K(0.26, S(lt=(36, 30, 14), lt_p=(0, 1.6, 0), ut=(14, 10, 0), head=(-12, 0, 0), R=(0.9, 0.3, 0.4, 0.95),
              aim=(0.8, 0.5, 0.4), L=(-0.9, 0.4, 0.3, 0.95), feet=air(0.7, 0.5), legs=STAR_AIR, air=True),
      ease="out"),
    K(0.24, S(lt=(-18, 10, 0), lt_p=(0, -0.95, 0), ut=(-10, 6, 0), head=(14, 0, 0), R=(0.8, -0.3, 0.1, 0.9),
              aim=(0.8, -0.2, 0.4), L=(-0.3, -0.95, -0.25, 0.92), feet=squat(1.05)), ease="in", mark="Land",
      fx=[FX("burst", anchor="feet", size=2.6, count=20, dur=0.9, color="dark", motif="smoke"),
          FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="second")]),
    K(0.3, S(lt=(-10, 10, 0), lt_p=(0, -0.75, 0), ut=(-4, 4, 0), head=(8, 0, 0), R=(0.5, -0.35, 0.3, 0.9),
             aim=(0.5, -0.2, 0.7), L=(-0.3, -0.85, -0.2, 0.9), feet=squat(1.0)), ease="inout", hold=0.1),
    K(0.3, S(lt=(-8, 18, 0), lt_p=(0, -0.45, 0), ut=(0, -6, 0), head=(6, 0, 0), R=(0.35, -0.15, -0.85, 0.8),
             aim=(-0.1, 0.45, -1), L=(-0.3, -0.4, -0.6, 0.7), feet=lunge("L", 1.1)), ease="inout", hold=0.25),
], end_rest=False, notes="Unhorsed (passive outcome): a tier 4+ hit throws him up and off the saddle; he lands crouched "
                         "on foot and comes up in a saber guard (3 s on foot)."), role="outcome")

# The return to the saddle after the 3 s: the charger wheels back and he vaults up.
REMOUNT = Extra("Remount", Clip([
    K(0.2, S(lt=(-6, -20, 0), lt_p=(0, -0.55, 0), ut=(-4, -14, 0), head=(4, -10, 0), R=(0.4, -0.6, -0.3, 0.85),
             aim=(0.3, -0.8, -0.3), L=(-0.6, 0.2, 0.1, 0.8), feet=lunge("R", 1.1)), ease="inout", hold=0.15,
      sfx=[KID + "hoofbeats"],
      fx=[FX("burst", anchor="front", dist=6, size=2.0, count=14, dur=0.7, color="dark", motif="smoke")]),
    K(0.12, S(lt=(-14, -10, 0), lt_p=(0, -0.9, 0), ut=(-8, -6, 0), head=(8, 0, 0), R=(0.4, -0.7, -0.2, 0.85),
              aim=(0.3, -0.8, -0.3), L=(-0.4, 0.4, -0.3, 0.85), feet=squat(1.0)), ease="in"),
    K(0.22, ride(lt=(-8, 0, 0), lt_p=(0, 1.7, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.6, 0.3, -0.3, 0.85),
                 aim=(0.4, 0.5, -0.7), legs=GRIP), ease="out", mark="VFX_Jump",
      fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=3, color="dark")]),
    K(0.2, ride(lt=(-4, 0, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.5, -0.3, -0.4, 0.85), aim=(0.3, -0.6, -0.6)),
      ease="in", sfx=[KID + "hoof_stamp"],
      fx=[FX("ring", anchor="feet", radius=8, dur=0.5, width=1.4, color="main")]),
    K(0.3, ride(lt=(0, 0, 0), ut=(-2, 0, 0), head=(2, 0, 0), R=(0.5, -0.5, -0.2, 0.8), aim=(0.3, -0.8, -0.3)),
      ease="inout", hold=0.2),
], notes="Remount (passive): the charger thunders back, he crouches and vaults into the saddle."), role="passive")

# F form: the Galloping Hessian's own attack, an 18-stud saber arc from high in the stirrups.
HESSIAN_CUT = Extra("HessianCut", Clip([
    K(0.16, ride(lt=(10, -30, 6), lt_p=(0, 0.5, 0), ut=(12, -28, 6), head=(-6, 10, 0), R=(0.6, 0.75, 0.5, 0.9),
                 aim=(0.5, 0.6, 0.7), L=(0.1, 0.3, -0.5, 0.6), legs=STIRRUPS), ease="inout", hold=0.05),
    K(0.1, ride(lt=(-12, 34, 10), lt_p=(0, 0.3, 0), ut=(-18, 30, 8), head=(12, -10, 0), R=(-0.85, 0.05, -0.5, 0.95),
                aim=(-0.85, 0.0, -0.45), legs=STIRRUPS), snap=0.25, hit=True, tier="Medium", sfx=[KID + "saber_ring"],
      fx=[FX("slash", anchor="root", radius=18, arc=220, tilt=8, spin=1, width=3.2, dur=0.35, color="main",
             particles=True),
          FX("burst", anchor="front", dist=10, size=3.0, count=24, dur=0.7, color="second", motif="ember"),
          FX("shake", intensity=0.4, dur=0.2)]),
    K(0.22, ride(lt=(-8, 28, 8), lt_p=(0, 0.15, 0), ut=(-12, 24, 6), head=(8, -8, 0), R=(-0.75, -0.2, -0.45, 0.92),
                 aim=(-0.75, -0.25, -0.5), legs=STIRRUPS), hold=0.12),
    K(0.25, ride(lt=(-2, 0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.4, 0.1, -0.7, 0.8), aim=(-0.3, 0.3, -0.9)),
      ease="inout"),
], notes="Galloping Hessian M1: a huge flat saber arc from high over the right shoulder, 18 studs."),
    role="form", key="F", strike=strike("cone", knock="back", power=8, reach=18, angle=140))

# F recast during the form: Back Before Daybreak, the 90-stud gallop through every head in turn.
DAYBREAK = Extra("Daybreak", Clip([
    # couched low over the burning mane, saber thrust ahead like a lance
    K(0.22, ride(lt=(-14, 0, 0), lt_p=(0, 0.2, 0), ut=(-24, 0, 0), head=(20, 0, 0), R=(0.2, 0.05, -1, 0.95),
                 aim=(0.05, 0.05, -1), L=(0.05, -0.35, -0.7, 0.6), legs=GRIP), ease="inout", mark="VFX_Charge",
      sfx=[KID + "rooster", KID + "hoofbeats"],
      fx=[FX("trail", anchor="root", dur=2.0, width=7.0, afterimages=7, color="main"),
          FX("rays", anchor="feet", radius=40, count=7, height=150, dur=2.2, color="accent")]),
    # head one: the saber sweeps right as it bursts
    K(0.32, ride(lt=(-10, -24, -10), lt_p=(0, 0.35, 0), ut=(-18, -20, -6), head=(16, 0, 0), R=(0.95, -0.2, -0.25, 0.95),
                 aim=(0.9, -0.3, -0.3), L=(0.05, -0.35, -0.7, 0.6), legs=GRIP), snap=0.15, hit=True,
      tier="Heavy", payoff=True, sfx=[KID + "shatter"],
      fx=[FX("burst", anchor="front", dist=6, size=5.0, count=40, dur=0.9, color="main", motif="ember"),
          FX("ring", anchor="front", dist=6, radius=25, dur=0.7, width=2.6, color="accent"),
          FX("shake", intensity=0.6, dur=0.3)]),
    # head two: sweeps left
    K(0.3, ride(lt=(-10, 24, 10), lt_p=(0, 0.35, 0), ut=(-18, 20, 6), head=(16, 0, 0), R=(-0.85, -0.2, -0.45, 0.95),
                aim=(-0.85, -0.3, -0.4), L=(0.05, -0.35, -0.7, 0.6), legs=GRIP), snap=0.15, hit=True,
      tier="Heavy", payoff=True, sfx=[KID + "shatter"],
      fx=[FX("burst", anchor="front", dist=6, size=5.0, count=40, dur=0.9, color="main", motif="ember"),
          FX("ring", anchor="front", dist=6, radius=25, dur=0.7, width=2.6, color="accent"),
          FX("shake", intensity=0.6, dur=0.3)]),
    # head three: rising in the stirrups, an overhead blow as the last one bursts at dawn
    K(0.26, ride(lt=(10, 0, 0), lt_p=(0, 0.9, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.25, 0.95, 0.3, 0.95),
                 aim=(0.1, 0.6, 0.8), L=(0.05, -0.35, -0.7, 0.6), legs=STIRRUPS), ease="inout", hold=0.1),
    K(0.12, ride(lt=(-14, 0, 0), lt_p=(0, 0.1, 0), ut=(-26, 0, 0), head=(20, 0, 0), R=(0.15, -0.3, -0.9, 1),
                 aim=(0, -0.65, -0.75), L=(0.05, -0.35, -0.7, 0.6), legs=GRIP), ease="in", snap=0.15, hit=True,
      tier="Ultimate", payoff=True, mark=["Impact", "VFX_Dawn"], sfx=[KID + "shatter"],
      fx=[FX("flash", intensity=0.7, dur=0.3, color="core"),
          FX("burst", anchor="front", dist=6, size=7.0, count=50, dur=1.2, color="main", motif="ember"),
          FX("ring", anchor="front", dist=6, radius=25, dur=0.9, width=4.0, count=2, color="accent"),
          FX("pillar", anchor="front", dist=6, radius=8, height=120, dur=0.8, color="core"),
          FX("shake", intensity=1.1, dur=0.6)]),
    K(0.4, ride(lt=(-4, 0, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.4, -0.3, -0.8, 0.95), aim=(0.15, -0.6, -0.75)),
      ease="inout", hold=0.45,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="smoke")]),
], notes="Back Before Daybreak (F recast in the form): couched like a lance, a 90-stud gallop through every head in "
         "turn, each bursting 25 studs wide; the last at dawn."),
    role="form", key="F", strike=strike("circle", knock="back", power=20, radius=25, centre=6),
    motion=dash("VFX_Charge", "VFX_Dawn", 90))

KIT = Kit("The Headless Horseman", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[HEAD_AWAY, REGROW, UNHORSED, REMOUNT, HESSIAN_CUT, DAYBREAK],
          notes="v5: Irving's trooper played astride the black charger; the detached head is his eye and his bomb.")
