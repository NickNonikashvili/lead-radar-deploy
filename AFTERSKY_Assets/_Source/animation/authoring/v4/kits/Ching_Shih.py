"""Ching Shih (Historical, a dao in the right hand, the left hand cutting as the second dao): The Red Flag Fleet.

  M1   four: a rising backhand cut, the left dao's cross-cut from high left to low right, a jumping turn that comes
       down in an X-chop with both blades, and the deck-kick: a straight push-kick from a chambered knee.
  Z    Bow Chaser: points the dao at the target side-on, raises it as a signal, chops it down (fire!), ducks as the
       ball whistles over, watches it land with a hand at her brow, twirls and rests the dao on her shoulder.
  X    Grapnels from the Rail: whirls the grapnel overhead in her left hand, slings it 45 studs, hauls twice hand
       over hand sitting back, and points the dao down at the catch dropped at her feet.
  C    Taken for Ransom: whistles the boarders down, lunges and seizes the target, swings them round her in a full
       turn, slams them to the deck, raises a fist under the deck gun and drops it: point-blank.
  V    Battle of the Tiger's Mouth: one foot up on the rail, dao raised; three broadside volleys signalled left,
       right and dead ahead; then she dives off the rail with the ram and lands in a driving thrust.
  F    Six Flags of the Confederation: plants the dao like the red flag, calls the five fleets one by one round the
       compass in five fifth-turns, leaps with the blade overhead and drives it in as all six junks ram the centre.
  Awaken  Retired Undefeated: head bowed, the fist-and-palm salute and a bow, a palm opened (her terms), two turns
       as the mandarin robe wraps her, the change, a leap up onto the phantom prow, landing in guard.
"""
from powers_v4_lib import *  # noqa: F401,F403

HIP_L = (-0.35, -0.85, 0.2, 0.55)
BROW_L = (0.35, 0.6, -0.45, 0.45)
SHOULDER = dict(R=(0.4, 0.15, 0.05, 0.42), aim=(0.15, 0.45, 1))      # the dao laid back over her right shoulder

# =========================================================================================== M1: twin dao
M1 = [
    # 1. a rising backhand: from low on her left, ripped up to high right
    Clip([
        K(0.13, S(lt=(-14, 30, 0), lt_p=(0, -0.75, 0), ut=(-6, 18, 0), R=(-0.5, -0.6, -0.35, 0.82),
                  aim=(-0.6, -0.5, -0.5), L=(-0.3, -0.2, 0.5, 0.7), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(4, -24, 0), lt_p=(0, -0.45, 0), ut=(6, -20, 0), R=(0.7, 0.6, -0.4, 1), aim=(0.55, 0.75, -0.3),
                  L=(-0.6, -0.4, 0.3, 0.8), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=-60, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="second", motif="drop")]),
        K(0.16, S(lt=(0, -18, 0), lt_p=(0, -0.45, 0), ut=(4, -14, 0), R=(0.6, 0.45, -0.45, 0.95), aim=(0.45, 0.7, -0.4),
                  L=(-0.55, -0.45, 0.25, 0.8), feet=lunge("L", 1.25)), hold=0.08),
    ], notes="A rising backhand cut from low left to high right."),
    # 2. the left blade answers: high left down to low right, the right dao cocked back
    Clip([
        K(0.12, S(lt=(6, -28, 0), lt_p=(0, -0.4, 0), ut=(8, -20, 0), L=(-0.55, 0.8, 0.2, 0.92),
                  R=(0.6, 0.25, 0.15, 0.7), aim=(0.35, 0.75, 0.45), feet=lunge("R", 0.9))),
        K(0.08, S(lt=(-18, 26, 0), lt_p=(0, -0.7, 0), ut=(-10, 22, 0), L=(0.6, -0.6, -0.5, 1), lw=(0, 0, -30),
                  R=(0.6, 0.25, 0.15, 0.7), aim=(0.35, 0.75, 0.45), feet=lunge("R", 1.4)), snap=0.2, hitstop=0.06,
          hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=55, spin=1, width=1.2, dur=0.22, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="main", motif="spark")]),
        K(0.16, S(lt=(-12, 22, 0), lt_p=(0, -0.62, 0), ut=(-6, 18, 0), L=(0.5, -0.7, -0.35, 0.95),
                  R=(0.6, 0.2, 0.15, 0.7), aim=(0.35, 0.75, 0.45), feet=lunge("R", 1.35)), hold=0.08),
    ], notes="The left dao's cross-cut, high left to low right."),
    # 3. a jumping turn to her left, both blades out, and down into an X-chop as she lands
    Clip([
        K(0.1, S(lt=(-10, -20, 0), lt_p=(0, -0.7, 0), R=(0.5, -0.3, -0.5, 0.8), aim=(0.6, -0.2, -0.6),
                 L=(-0.5, -0.3, -0.5, 0.8), feet=squat(0.85))),
        K(0.26, S(lt=(4, 0, 0), lt_p=(0, 1.3, 0), R=(0.9, 0.35, -0.2, 1), aim=(0.9, 0.4, -0.2),
                  L=(-0.9, 0.35, -0.2, 1), feet=air(0.5, 0.6), air=True), spin=360,
          fx=[FX("slash", anchor="root", radius=9, arc=330, tilt=14, spin=1, width=1.2, dur=0.3, color="main",
                 particles=True, delay=-0.22)]),
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), R=(-0.35, -0.6, -0.7, 1), aim=(-0.45, -0.6, -0.6),
                 L=(0.35, -0.6, -0.7, 1), feet=wide(1.0, 0.2)), ease="in", hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=55, spin=-1, width=1.2, dur=0.24, color="main"),
              FX("slash", anchor="root", radius=9, arc=150, tilt=-55, spin=1, width=1.2, dur=0.24, color="second"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.4, color="second", motif="drop")]),
        K(0.15, S(lt=(-16, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), R=(-0.3, -0.7, -0.55, 0.95),
                  aim=(-0.4, -0.6, -0.6), L=(0.3, -0.7, -0.55, 0.95), feet=wide(0.95, 0.2)), hold=0.05),
    ], notes="A jumping turn to her left with both blades out, landing in an X-chop."),
    # 4. the deck-kick: knee chambered, a straight push-kick, both blades thrown back for balance
    Clip([
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), R=(0.4, 0.1, -0.5, 0.6), aim=(0.1, 0.6, -0.8),
                  L=(-0.4, 0.1, -0.5, 0.6), feet=one_leg("L"), legs=knee_lift("R", 105, -115))),
        K(0.08, S(lt=(22, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.6, -0.2, 0.55, 0.9),
                  aim=(0.5, 0.2, 0.8), L=(-0.6, -0.2, 0.55, 0.9), feet=one_leg("L"),
                  legs={"RightUpperLeg": (88, 0, 0), "RightLowerLeg": (-4, 0, 0)}), snap=0.15, hitstop=0.1,
          hit=True,
          fx=[FX("burst", anchor="front", dist=3, size=2.0, count=18, dur=0.5, color="second", motif="drop"),
              FX("ring", anchor="front", dist=3, radius=5, width=1.0, dur=0.4, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), R=(0.35, -0.1, -0.85, 0.85), aim=(0.05, 0.3, -1),
                 L=(-0.35, -0.2, -0.7, 0.75), feet=lunge("R", 1.2)), ease="in", hold=0.22),
    ], notes="Knee chambered, a straight push-kick (knockback 8), planting forward in guard."),
]

# =========================================================================================== Z: Bow Chaser
Z = Move(
    tap=Clip([
        # side-on, the dao pointed at the target: the ghost junk looms behind her
        K(0.3, S(lt=(2, 40, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(4, -46, 0), R=(0.15, 0.35, -0.95, 1),
                 aim=(0.05, 0.35, -1), L=HIP_L, feet=lunge("R", 0.9)), ease="inout", hold=0.15,
          fx=[FX("summon", anchor="feet", dist=-10, count=1, size=10, dur=2.6, color="second"),
              FX("charge", anchor="tip", size=1.6, dur=0.5, color="main")]),
        # the signal: the dao raised straight up
        K(0.2, S(lt=(8, 30, 0), lt_p=(0, -0.55, 0), ut=(8, 8, 0), head=(6, -36, 0), R=(0.25, 1, 0, 0.95),
                 aim=(0.05, 1, 0.05), L=HIP_L, feet=lunge("R", 1.1)), label="gather", hold=0.3, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.5, color="main")]),
        # chopped down: fire! the bow gun booms over her head
        K(0.1, S(lt=(-14, 20, 0), lt_p=(0, -0.7, 0), ut=(-6, 8, 0), head=(10, -26, 0), R=(0.1, 0.0, -1, 1),
                 aim=(0, -0.15, -1), L=(-0.55, -0.15, 0.05, 0.75), feet=lunge("R", 1.4)), snap=0.2, mark="Release",
          label="release",
          fx=[FX("projectile", anchor="head", size=4.0, range=45, speed=75, lob=True, trail=True, color="dark"),
              FX("burst", anchor="feet", dist=-8, size=3.0, count=20, dur=0.8, color="main", motif="spark"),
              FX("burst", anchor="feet", dist=-8, size=3.0, count=16, dur=1.4, color="accent", motif="smoke",
                 delay=0.05),
              FX("flash", intensity=0.25, dur=0.1, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # she ducks as the ball whistles over
        K(0.14, S(lt=(-26, 10, 0), lt_p=(0, -1.1, 0), ut=(-12, 4, 0), head=(-14, 0, 0), R=(0.5, -0.3, -0.4, 0.8),
                  aim=(0.3, -0.2, -0.9), L=(-0.2, 0.75, -0.25, 0.6), feet=lunge("R", 1.4)), hold=0.3),
        # up on her toes, a hand at her brow: it lands
        K(0.22, S(lt=(6, 10, 0), lt_p=(0, 0.0, 0), ut=(8, 6, 0), head=(4, -10, 0), R=(0.4, -0.6, -0.3, 0.8),
                  aim=(0.2, -0.6, -0.8), L=BROW_L, feet=tiptoe(0.55)), hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=45, size=4.0, count=30, dur=1.2, color="accent", motif="smoke"),
              FX("ring", anchor="front", dist=45, radius=10, width=1.8, dur=0.6, color="main"),
              FX("debris", anchor="front", dist=45, count=14, size=1.6, dur=1.2),
              FX("shake", intensity=0.4, dur=0.3)]),
        # a twirl, and the dao laid on her shoulder
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), R=(0.95, 0.1, -0.3, 1), aim=(0.9, 0.3, -0.3), L=HIP_L,
                 feet=stand(0.6)), spin=360),
        K(0.24, S(lt=(2, -10, 6), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(4, 8, 0), L=HIP_L, feet=stand(0.7),
                  **SHOULDER), ease="inout", hold=0.5),
    ], notes="Points, raises the signal, chops it down (fire!), ducks the shot, watches it land, twirls, shoulders."),
    strike=strike("circle", knock="back", power=8, radius=10, centre=45),
    hold_fx=[FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="main"),
             FX("summon", anchor="feet", dist=-10, count=1, size=8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Grapnels
_WHIRL = dict(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.4, -0.7, -0.2, 0.8),
              aim=(0.3, -0.5, -0.8), feet=wide(0.85))
X = Move(
    tap=Clip([
        # the grapnel whirled overhead in her left hand: two full loops
        *[K(0.2 if n == 0 else 0.1, S(L=pt + (0.92,), **_WHIRL), ease="inout" if n == 0 else "linear",
            fx=[FX("slash", anchor="head", radius=4, arc=360, tilt=0, spin=1, width=0.5, dur=0.3, color="main")]
            if n in (2, 6) else None)
          for n, pt in enumerate([(-0.35, 1, 0.25), (0.25, 1, -0.1), (-0.25, 1, -0.4), (-0.6, 0.85, 0.1)] * 2)],
        # cocked back behind her
        K(0.16, S(lt=(14, -20, 0), lt_p=(0, -0.5, 0), ut=(10, -16, 0), head=(-4, 20, 0), L=(-0.6, 0.5, 0.55, 0.95),
                  R=(0.4, -0.5, -0.5, 0.8), aim=(0.3, -0.3, -0.9), feet=lunge("R", 1.0)), label="gather",
          hold=0.25, tremble=1.4),
        # slung: the grapnel flies 45 studs on its red rope and bites
        K(0.08, S(lt=(-18, 22, 0), lt_p=(0, -0.7, 0), ut=(-8, 16, 0), head=(10, -20, 0), L=(-0.05, 0.15, -1, 1),
                  R=(0.45, -0.5, -0.3, 0.78), aim=(0.3, -0.35, -0.9), feet=lunge("R", 1.5)), snap=0.2, hitstop=0.12,
          hit=True, mark=["Release", "GrabStart"], label="release",
          fx=[FX("tether", anchor="hand_l", dist=45, width=0.9, dur=0.6, hand=True, color="main"),
              FX("burst", anchor="front", dist=45, size=2.0, count=16, dur=0.6, color="second", motif="drop")]),
        # hauled in: two hard pulls to the chest, sitting back into the lunge
        K(0.14, S(lt=(18, 14, 0), lt_p=(0, -0.95, 0), ut=(10, 10, 0), L=(-0.4, -0.05, -0.1, 0.45),
                  R=(0.5, -0.5, -0.2, 0.75), aim=(0.3, -0.4, -0.9), feet=lunge("R", 1.4)),
          fx=[FX("tether", anchor="hand_l", dist=30, width=0.9, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=28, size=2.6, count=22, dur=0.7, color="second", motif="drop")]),
        K(0.12, S(lt=(-6, 18, 0), lt_p=(0, -0.75, 0), ut=(-2, 12, 0), L=(-0.1, 0.15, -0.85, 0.95),
                  R=(0.5, -0.5, -0.2, 0.75), aim=(0.3, -0.4, -0.9), feet=lunge("R", 1.4))),
        K(0.14, S(lt=(22, 12, 0), lt_p=(0, -1.0, 0), ut=(12, 8, 0), L=(-0.4, -0.05, -0.1, 0.45),
                  R=(0.5, -0.5, -0.2, 0.75), aim=(0.3, -0.4, -0.9), feet=lunge("R", 1.4)), hitstop=0.1, hit=True,
          fx=[FX("tether", anchor="hand_l", dist=12, width=0.9, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=10, size=3.0, count=26, dur=0.8, color="second", motif="drop"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # dropped at her feet: the dao pointed down at them
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.65, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.1, -0.55, -0.85, 1),
                  aim=(0, -0.8, -0.6), L=(-0.55, -0.4, -0.1, 0.8), feet=lunge("R", 1.2)), hitstop=0.1, hit=True,
          mark="GrabEnd",
          fx=[FX("ring", anchor="front", dist=3, radius=5, width=1.0, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=3, size=2.0, count=16, dur=0.8, color="second", motif="drop")]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.1, -0.5, -0.85, 0.95),
                 aim=(0, -0.75, -0.65), L=(-0.55, -0.45, -0.1, 0.78), feet=lunge("R", 1.15)), hold=0.4),
    ], notes="Whirls the grapnel overhead, slings it 45 studs, hauls twice sitting back, points down at the catch."),
    strike=strike("line", knock="pull", power=9, reach=45, width=6),
    hold_fx=[FX("slash", anchor="head", radius=4, arc=360, tilt=0, spin=1, width=0.5, dur=0.4, loop=True,
                color="main"),
             FX("burst", anchor="feet", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="drop")],
)

# =========================================================================================== C: Taken for Ransom
C = Move(
    tap=Clip([
        # two fingers to her lips: the boarders swing down from the flagship
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(6, 0, 0), L=(0.25, 0.55, -0.4, 0.32),
                 R=(0.3, 1, 0, 0.95), aim=(0.1, 1, 0.1), feet=stand(0.65)), ease="inout", hold=0.3,
          fx=[FX("summon", anchor="front", dist=22, count=4, size=5, dur=2.0, color="main"),
              FX("burst", anchor="front", dist=22, size=2.0, count=16, dur=0.8, color="accent", motif="ember")]),
        # low, the free hand open and reaching
        K(0.2, S(lt=(-20, 10, 0), lt_p=(0, -0.95, 0), ut=(-8, 6, 0), head=(12, 0, 0), L=(-0.1, -0.1, -0.9, 0.8),
                 R=(0.5, -0.4, 0.3, 0.8), aim=(0.4, 0.2, 0.9), feet=lunge("L", 1.2)), label="gather", hold=0.25,
          tremble=1.6),
        # she lunges and seizes them by the collar
        K(0.1, S(lt=(-26, 14, 0), lt_p=(0, -0.95, 0), ut=(-8, 10, 0), head=(14, 0, 0), L=(0.0, 0.05, -1, 1),
                 R=(0.55, -0.3, 0.4, 0.85), aim=(0.4, 0.3, 0.9), feet=lunge("L", 1.7)), snap=0.2, hitstop=0.1,
          hit=True, mark="GrabStart", label="release",
          fx=[FX("tether", anchor="hand_l", dist=25, width=1.0, dur=0.4, hand=True, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="ember")]),
        # swung round her in a full turn...
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), L=(-1, 0.05, -0.1, 1), R=(0.6, 0.1, -0.2, 0.8), aim=(0.6, 0.6, 0.2),
                 feet=wide(1.0)), spin=360, hit=(-0.12, 0.04),
          fx=[FX("slash", anchor="root", radius=7, arc=330, tilt=10, spin=1, width=1.4, dur=0.3, color="second",
                 delay=-0.25)]),
        # ...and slammed to the deck at her feet
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.25, 0), ut=(-12, 0, 0), head=(14, 0, 0), L=(-0.1, -0.8, -0.6, 1),
                  R=(0.5, -0.1, 0.4, 0.8), aim=(0.4, 0.5, 0.8), feet=kneel("R")), ease="in", hitstop=0.14, hit=True,
          fx=[FX("ring", anchor="front", dist=3, radius=7, width=1.4, dur=0.5, color="main"),
              FX("debris", anchor="front", dist=3, count=12, size=1.2, dur=1.0),
              FX("shake", intensity=0.5, dur=0.25)]),
        # under the deck gun: dao pointed down at them, her fist raised
        K(0.22, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.9, 1),
                  aim=(0, -0.7, -0.7), L=(-0.25, 1, 0.1, 0.92), feet=lunge("L", 1.0)), hold=0.3, tremble=1.4,
          fx=[FX("charge", anchor="front", dist=3, size=3.0, dur=0.5, color="main")]),
        # the fist drops: point-blank
        K(0.08, S(lt=(-14, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.15, -0.45, -0.9, 1),
                  aim=(0, -0.7, -0.7), L=(-0.35, -0.6, -0.3, 0.8), feet=lunge("L", 1.1)), snap=0.2, hitstop=0.18,
          hit=True, mark="GrabEnd",
          fx=[FX("burst", anchor="front", dist=3, size=4.0, count=34, dur=0.9, color="main", motif="ember"),
              FX("burst", anchor="front", dist=3, size=3.0, count=20, dur=1.6, color="accent", motif="smoke",
                 delay=0.05),
              FX("ring", anchor="front", dist=3, radius=8, width=2.0, dur=0.5, color="main"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.3, S(lt=(2, -10, 6), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(4, 8, 0), L=HIP_L, feet=stand(0.7),
                 **SHOULDER), ease="inout", hold=0.5),
    ], notes="Whistles the boarders down, seizes the target, swings them round, slams them, fist drops: deck gun."),
    strike=strike("circle", knock="down", power=11, radius=6, centre=3),
    hold_fx=[FX("summon", anchor="front", dist=12, count=3, size=4, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Tiger's Mouth
_RAIL = dict(feet=one_leg("L"), legs=knee_lift("R", 80, -80))


def _volley(lt, R, aim, label=None):
    return K(0.12, S(lt=lt, lt_p=(0, -0.25, 0), ut=(-4, lt[1] * 0.5, 0), R=R, aim=aim, L=(-0.4, -0.3, -0.5, 0.75),
                     **_RAIL), snap=0.2, hitstop=0.1, hit=True, label=label,
             fx=[FX("cone", anchor="front", length=70, angle=20, dur=0.45, color="main"),
                 FX("burst", anchor="front", dist=20, size=3.0, count=18, dur=1.0, color="accent", motif="smoke"),
                 FX("burst", anchor="front", dist=40, size=3.0, count=18, dur=1.0, color="accent", motif="smoke",
                    delay=0.06),
                 FX("burst", anchor="front", dist=60, size=3.0, count=18, dur=1.0, color="main", motif="ember",
                    delay=0.12),
                 FX("shake", intensity=0.4, dur=0.25)])


V = Move(
    tap=Clip([
        # one foot up on the rail, the dao out at the enemy: the flagship swings broadside
        K(0.35, S(lt=(-12, 0, 0), lt_p=(0, -0.25, 0), ut=(-4, 0, 0), R=(0.2, 0.2, -1, 1), aim=(0.05, 0.2, -1),
                  L=(-0.1, -0.5, -0.5, 0.6), **_RAIL), ease="inout",
          fx=[FX("hero", shape="wave", anchor="feet", dist=8, size=40, strike=0.7, dur=3.6, color="second",
                 color2="main"),
              FX("darken", intensity=0.3, dur=3.5)]),
        # the dao raised behind her head: the gun ports glow
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.3, 0.9, 0.4, 0.95),
                  aim=(0.2, 0.6, 0.8), L=(-0.3, 0.2, -0.8, 0.8), **_RAIL), label="gather", hold=0.35, tremble=1.4,
          fx=[FX("burst", anchor="front", dist=12, size=2.4, count=16, dur=0.8, color="main", motif="ember"),
              FX("charge", anchor="tip", size=2.0, dur=0.5, color="main")]),
        # three volleys: signalled down-left, across to the right, then dead ahead
        _volley((-10, 20, 0), (-0.45, -0.3, -0.8, 1), (-0.5, -0.35, -0.8), label="release"),
        _volley((-8, -20, 0), (0.7, 0.1, -0.7, 1), (0.7, 0.15, -0.7)),
        _volley((-18, 0, 0), (0.1, 0.1, -1, 1), (0, 0.05, -1)),
        # off the rail with the ram: a diving lunge
        K(0.3, S(lt=(-40, 0, 0), lt_p=(0, 1.7, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.15, 0.1, -1, 1),
                 aim=(0, 0.05, -1), L=(-0.15, 0.0, -1, 0.95), legs=DIVE_AIR, air=True), ease="out", hold=0.1,
          mark=["VFX_Ram", "SuperArmorStart"], hit=(0.0, 0.25),
          fx=[FX("trail", anchor="root", dur=0.5, width=4.0, afterimages=5, color="main"),
              FX("burst", anchor="root", size=2.4, count=20, dur=0.6, color="second", motif="drop")]),
        # landing in a driving thrust: the hull rams through
        K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(0.1, 0.0, -1, 1),
                  aim=(0, 0.0, -1), L=(-0.4, -0.4, 0.5, 0.8), feet=lunge("L", 1.45)), ease="in", hitstop=0.2,
          hit=True, mark=["Impact", "SuperArmorEnd"],
          fx=[FX("ring", anchor="front", dist=4, radius=12, width=2.4, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=4, size=4.0, count=34, dur=1.0, color="main", motif="ember"),
              FX("debris", anchor="front", dist=4, count=16, size=1.6, dur=1.2),
              FX("shake", intensity=0.7, dur=0.35)]),
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(0.15, -0.1, -0.95, 0.95),
                  aim=(0, -0.1, -1), L=(-0.4, -0.45, 0.3, 0.75), feet=lunge("L", 1.3)), hold=0.25),
        K(0.35, S(lt=(2, -10, 6), lt_p=(0, -0.25, 0), ut=(4, -6, 0), head=(4, 8, 0), L=HIP_L, feet=stand(0.7),
                  **SHOULDER), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=26, dur=1.8, color="accent", motif="smoke")]),
    ], notes="A foot up on the rail, dao raised, three signalled broadsides, a diving ram, a driving thrust."),
    strike=strike("line", knock="back", power=12, reach=70, width=20),
    motion=dash("VFX_Ram", "Impact", 40),
    hold_fx=[FX("charge", anchor="front", dist=15, size=3.0, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="front", dist=15, radius=7, width=0.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Six Flags
_FLEETS = (("dark", 0.35), ("core", 0.0), ("second", 0.5), ("accent", -0.15), ("main", 0.2))


def _fleet(i, color, lift):
    return K(0.32, S(lt=(-6, 0, 0), lt_p=(0, -0.45 - 0.08 * (i % 2), 0), ut=(-2, 0, 0), head=(4, 0, 0),
                     R=(0.15, lift, -0.95, 1), aim=(0.05, lift, -1), L=(-0.3, 0.1, -0.85, 0.8),
                     feet=wide(0.95)), ease="inout", spin=-72, hitstop=0.06, hit=True,
             fx=[FX("ring", anchor="front", dist=40, radius=8, width=1.2, dur=0.6, color="main"),
                 FX("burst", anchor="front", dist=40, size=4.0, count=26, dur=1.2, color=color, motif="smoke",
                    delay=0.6),
                 FX("cone", anchor="front", length=40, angle=24, dur=0.4, color=color, delay=0.5)])


F = Move(
    tap=Clip([
        # she drives the dao point-down into the ground like the red flag: the banner unfurls, thunder
        K(0.5, S(lt=(-10, 0, 0), lt_p=(0, -1.2, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.05, -0.1, -0.55, 0.55),
                 aim=(0, -1, -0.1), L=(-0.05, -0.05, -0.55, 0.55), feet=kneel("L")), ease="in",
          fx=[FX("darken", intensity=0.5, dur=7.5),
              FX("pillar", anchor="feet", radius=4, height=120, dur=1.0, color="main"),
              FX("flash", intensity=0.4, dur=0.15, color="main"),
              FX("field", anchor="feet", radius=80, dur=7.0, color="second"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -1.15, 0), ut=(-2, 0, 0), head=(10, 0, 0), R=(0.05, -0.1, -0.55, 0.55),
                 aim=(0, -1, -0.1), L=(-0.05, -0.05, -0.55, 0.55), feet=kneel("L")), hold=0.6, tremble=1.2,
          fx=[FX("ring", anchor="feet", radius=80, width=2.0, dur=1.2, color="main"),
              FX("hero", shape="wave", anchor="feet", dist=0, size=80, strike=3.4, dur=5.4, color="second",
                 color2="main")]),
        # she rises and calls the five fleets one by one round the compass
        *[_fleet(i, c, lift) for i, (c, lift) in enumerate(_FLEETS)],
        # a leap, the blade raised overhead in both hands
        K(0.32, S(lt=(10, 0, 0), lt_p=(0, 3.6, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.1, 1, 0.1, 0.95),
                  aim=(0, 0.6, 0.8), L=(-0.1, 1, 0.1, 0.9), feet=air(0.5, 1.0), air=True), ease="out", hold=0.4,
          tremble=1.6,
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=1.8, color="main"),
              FX("flash", intensity=0.3, dur=0.2, color="accent")]),
        # driven in at the centre as all six junks ram through
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -1.3, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.05, -0.2, -0.6, 0.6),
                  aim=(0, -1, -0.2), L=(-0.05, -0.15, -0.6, 0.6), feet=kneel("R")), ease="in", hitstop=0.32,
          hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=40, width=5.0, count=4, dur=1.1, color="main"),
              FX("pillar", anchor="feet", radius=12, height=150, dur=1.0, color="main"),
              FX("burst", anchor="feet", size=9.0, count=55, dur=1.4, color="accent", motif="smoke"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="second"),
              FX("debris", anchor="feet", count=26, size=2.4, dur=1.8),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -1.25, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.05, -0.2, -0.6, 0.6),
                 aim=(0, -1, -0.2), L=(-0.05, -0.15, -0.6, 0.6), feet=kneel("R")), hold=0.6, tremble=1.0),
        # she rises, the dao on her shoulder, defiant
        K(0.5, S(lt=(2, -10, 6), lt_p=(0, -0.2, 0), ut=(6, -6, 0), head=(8, 8, 0), L=HIP_L, feet=stand(0.7),
                 **SHOULDER), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="feet", size=6.0, count=40, dur=2.2, color="accent", motif="smoke"),
              FX("zone", anchor="feet", radius=40, dur=2.4, color="second")]),
    ], notes="Plants the dao as the red flag, calls the five fleets round the compass, leaps, drives it in: the ram."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=40, centre=0),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # head bowed, the dao lowered
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), head=(-20, 0, 0), R=(0.3, -0.85, -0.1, 0.92), aim=(0.2, -0.6, -0.8),
             L=(-0.25, -0.9, 0.05, 0.92), feet=stand(0.55)), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.4, dur=8.0)]),
    # the salute: her sword fist into her left palm, and a bow
    K(0.5, S(lt=(-24, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(-0.1, -0.15, -0.6, 0.45),
             aim=(0, -0.7, 0.7), L=(0.12, -0.1, -0.6, 0.45), lw=(0, 0, 60), feet=stand(0.55)), ease="inout",
      hold=0.7),
    # she straightens; her open palm offered: her terms
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.3, -0.8, -0.2, 0.9),
             aim=(0.2, -0.6, -0.8), L=(-0.45, 0.05, -0.85, 0.88), lw=(0, 0, 70), feet=stand(0.6)), ease="inout",
      hold=0.4,
      fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=1.0, color="main", motif="star")]),
    # two turns as the gold-embroidered robe wraps her
    K(0.75, S(lt=(4, 0, 0), lt_p=(0, 0.6, 0), ut=(4, 0, 0), R=(0.9, -0.3, -0.2, 0.95), aim=(0.8, -0.3, -0.4),
              L=(-0.9, -0.3, -0.2, 0.95), feet=air(0.3, 0.2), air=True), ease="inout", spin=720,
      fx=[FX("cyclone", anchor="root", radius=6, height=12, dur=1.0, color="second"),
          FX("aura", anchor="root", size=1.6, dur=1.2, color="main")]),
    # the change: arms flung up and wide, the sails burn red-gold
    K(0.16, S(lt=(12, 0, 0), lt_p=(0, 1.2, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.45, 1, 0, 1), aim=(0.3, 1, 0.1),
              L=(-0.9, 0.4, -0.1, 1), feet=air(0.5, 0.4), legs=STAR_AIR, air=True), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="star"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="second"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # up onto the phantom prow: one foot forward, the dao pointing the way, a hand on her hip
    K(0.5, S(lt=(-6, 0, 0), lt_p=(0, 2.6, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.15, 0.25, -1, 1),
             aim=(0.05, 0.25, -1), L=HIP_L, feet=one_leg("L"), legs=knee_lift("R", 70, -70), air=True),
      ease="out", hold=1.0, tremble=0.8,
      fx=[FX("hero", shape="wave", anchor="feet", dist=0, size=30, strike=0.4, dur=3.0, color="second",
             color2="main"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("field", anchor="feet", radius=40, dur=2.6, color="second")]),
    # she lands in guard
    K(0.6, S(lt=(-8, 20, 0), lt_p=(0, -0.55, 0), ut=(-2, 8, 0), R=(0.3, 0.0, -0.9, 0.85), aim=(0.0, 0.3, -1),
             L=(-0.25, -0.1, -0.85, 0.7), feet=lunge("L", 1.1)), ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="second")]),
], notes="Head bowed, the fist-and-palm salute, her terms offered, two turns in the robe, onto the prow, guard.")

KIT = Kit("Ching Shih", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
