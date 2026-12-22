"""Ching Shih (Historical, a dao in the right hand, the left hand cutting as the second dao): The Red Flag Fleet.

  M1   four: a rising backhand cut, the left dao's cross-cut from high left to low right, a jumping turn that comes
       down in an X-chop with both blades, and the deck-kick: a straight push-kick from a chambered knee.
  Z    Bow Chaser: points the dao at the spot side-on, raises it as a signal, chops it down (fire!), ducks as the
       ball whistles over, watches it land with a hand at her brow; a twirl, the dao on her shoulder. Hold: chain
       shot - a spin with the blade out flat and a flat cut.
  X    Grapnels from the Rail: whirls the grapnel overhead, slings it 45 studs, hauls twice hand over hand sitting
       back, and points the dao down at the catch dropped at her feet. Hold: slung into the rigging, a swing along
       the hull and a deck-stomp.
  C    Taken for Ransom: whistles the boarders down, lunges and seizes the target, swings them round her, slams them
       to the deck and raises a fist under the deck gun. Recast (Deck Gun): the fist drops - point-blank. Hold:
       "Board!" - six boarding-axe blows conducted with the point.
  V    Battle of the Tiger's Mouth: one foot up on the rail, dao raised; three broadside volleys signalled left,
       right and dead ahead. Recast (Ram): she dives off the rail with the ram and lands in a driving thrust. Hold:
       concentrate fire - sighting one spot, then the chop.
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
_POINT = S(lt=(2, 40, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(4, -46, 0), R=(0.15, 0.35, -0.95, 1),
           aim=(0.05, 0.35, -1), L=HIP_L, feet=lunge("R", 0.9))
_SIGNAL = S(lt=(8, 30, 0), lt_p=(0, -0.55, 0), ut=(8, 8, 0), head=(6, -36, 0), R=(0.25, 1, 0, 0.95),
            aim=(0.05, 1, 0.05), L=HIP_L, feet=lunge("R", 1.1))
_CHOP = S(lt=(-14, 20, 0), lt_p=(0, -0.7, 0), ut=(-6, 8, 0), head=(10, -26, 0), R=(0.1, 0.0, -1, 1),
          aim=(0, -0.15, -1), L=(-0.55, -0.15, 0.05, 0.75), feet=lunge("R", 1.4))
_SHOULDERED = S(lt=(2, -10, 6), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(4, 8, 0), L=HIP_L, feet=stand(0.7),
                **SHOULDER)
Z = Move(
    tap=Clip([
        # side-on, the dao pointed at the spot: the ghost junk looms behind her, a red marker on the ground
        K(0.16, _POINT, ease="inout", hold=0.06, sfx=["ching_shih/ship_bell"],
          fx=[FX("summon", anchor="feet", dist=-10, count=1, size=10, dur=2.0, color="second"),
              FX("ring", anchor="front", dist=45, radius=10, width=1.0, dur=0.7, color="main"),
              FX("charge", anchor="tip", size=1.6, dur=0.3, color="main")]),
        # the signal: the dao raised straight up (the bow gun's port glows)
        K(0.14, _SIGNAL, label="gather", hold=0.1, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.3, color="main")]),
        # chopped down: fire! the bow gun booms over her head
        K(0.1, _CHOP, snap=0.2, mark="Release", label="release", sfx=["ching_shih/dao_signal"],
          fx=[FX("projectile", anchor="head", size=4.0, range=45, speed=110, lob=True, trail=True, color="dark"),
              FX("burst", anchor="feet", dist=-8, size=3.0, count=20, dur=0.8, color="main", motif="spark"),
              FX("burst", anchor="feet", dist=-8, size=3.0, count=16, dur=1.4, color="accent", motif="smoke",
                 delay=0.05),
              FX("flash", intensity=0.25, dur=0.1, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # she ducks as the ball whistles over
        K(0.12, S(lt=(-26, 10, 0), lt_p=(0, -1.1, 0), ut=(-12, 4, 0), head=(-14, 0, 0), R=(0.5, -0.3, -0.4, 0.8),
                  aim=(0.3, -0.2, -0.9), L=(-0.2, 0.75, -0.25, 0.6), feet=lunge("R", 1.4)), hold=0.08),
        # up on her toes, a hand at her brow: it lands and bursts
        K(0.16, S(lt=(6, 10, 0), lt_p=(0, 0.0, 0), ut=(8, 6, 0), head=(4, -10, 0), R=(0.4, -0.6, -0.3, 0.8),
                  aim=(0.2, -0.6, -0.8), L=BROW_L, feet=tiptoe(0.55)), hit=True, tier="Medium", hold=0.1,
          sfx=["ching_shih/cannon_boom"],
          fx=[FX("burst", anchor="front", dist=45, size=4.0, count=30, dur=1.2, color="accent", motif="smoke"),
              FX("ring", anchor="front", dist=45, radius=10, width=1.8, dur=0.6, color="main"),
              FX("debris", anchor="front", dist=45, count=14, size=1.6, dur=1.2),
              FX("shake", intensity=0.4, dur=0.3)]),
        Tail("A twirl, and the dao laid on her shoulder."),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), R=(0.95, 0.1, -0.3, 1), aim=(0.9, 0.3, -0.3), L=HIP_L,
                 feet=stand(0.6)), spin=360),
        K(0.24, _SHOULDERED, ease="inout", hold=0.45),
    ], notes="Points, raises the signal, chops it down (fire!), ducks the shot, watches it land (stage 1, 1.1 s); a "
             "twirl and the dao shouldered."),
    release=Clip([
        K(0, _SIGNAL),
        # chain shot: she spins with the dao out flat like the whirling chain...
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), R=(0.95, 0.25, -0.3, 1), aim=(0.9, 0.3, -0.3), L=HIP_L,
                 feet=stand(0.6)), ease="inout", spin=360, sfx=["ching_shih/chain_shot"],
          fx=[FX("slash", anchor="root", radius=6, arc=360, tilt=0, spin=-1, width=1.0, dur=0.3, color="second",
                 delay=-0.25)]),
        # ...and cuts flat across: the two balls on their chain fly 50 studs from the ship, spinning
        K(0.1, S(lt=(-12, -24, 0), lt_p=(0, -0.65, 0), ut=(-6, -18, 0), head=(8, 20, 0), R=(-0.5, 0.15, -0.8, 1),
                 aim=(-0.6, 0.1, -0.8), L=(-0.6, -0.2, 0.3, 0.8), feet=lunge("R", 1.4)), snap=0.2,
          hit=(0.25, 0.35), tier="Medium", mark="Release",
          fx=[FX("projectile", anchor="feet", dist=-10, size=3.0, range=50, speed=120, trail=True, color="dark"),
              FX("slash", anchor="root", radius=8, arc=160, tilt=4, spin=-1, width=1.4, dur=0.25, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.24, S(lt=(-8, -20, 0), lt_p=(0, -0.6, 0), ut=(-4, -14, 0), head=(6, 16, 0), R=(-0.55, 0.05, -0.75, 0.95),
                  aim=(-0.6, 0.0, -0.8), L=(-0.6, -0.25, 0.3, 0.8), feet=lunge("R", 1.35)), ease="out", hold=0.25),
        K(0.3, _SHOULDERED, ease="inout", hold=0.3),
    ], notes="Hold: chain shot - she spins with the blade out flat and cuts across; two balls on a chain fly flat "
             "50 studs from the ship and wrap the first enemy (root 1 s, buffs lost)."),
    strike=strike("circle", knock="back", power=10, radius=10, centre=45),
    release_strike=strike("line", knock="none", power=6, at="Release", reach=50, width=4),
    hold_fx=[FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="main"),
             FX("summon", anchor="feet", dist=-10, count=1, size=8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Grapnels
_WHIRL = dict(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.4, -0.7, -0.2, 0.8),
              aim=(0.3, -0.5, -0.8), feet=wide(0.85))
_COCK_X = S(lt=(14, -20, 0), lt_p=(0, -0.5, 0), ut=(10, -16, 0), head=(-4, 20, 0), L=(-0.6, 0.5, 0.55, 0.95),
            R=(0.4, -0.5, -0.5, 0.8), aim=(0.3, -0.3, -0.9), feet=lunge("R", 1.0))
_GUARD = S(lt=(-8, 20, 0), lt_p=(0, -0.55, 0), ut=(-2, 8, 0), R=(0.3, 0.0, -0.9, 0.85), aim=(0.0, 0.3, -1),
           L=(-0.25, -0.1, -0.85, 0.7), feet=lunge("L", 1.1))
X = Move(
    tap=Clip([
        # the grapnel whirled overhead in her left hand: one quick loop
        *[K(0.12 if n == 0 else 0.08, S(L=pt + (0.92,), **_WHIRL), ease="inout" if n == 0 else "linear",
            sfx=["ching_shih/grapnel_whirl"] if n == 0 else None,
            fx=[FX("slash", anchor="head", radius=4, arc=360, tilt=0, spin=1, width=0.5, dur=0.3, color="main")]
            if n == 2 else None)
          for n, pt in enumerate([(-0.35, 1, 0.25), (0.25, 1, -0.1), (-0.25, 1, -0.4), (-0.6, 0.85, 0.1)])],
        # cocked back behind her: the crew lines the flagship's rail (0.5 s tell)
        K(0.12, _COCK_X, label="gather", hold=0.08, tremble=1.4, sfx=["ching_shih/ship_bell"],
          fx=[FX("summon", anchor="feet", dist=-10, count=4, size=3, dur=0.6, color="second")]),
        # slung: the line flies 45 studs from the rail and bites
        K(0.08, S(lt=(-18, 22, 0), lt_p=(0, -0.7, 0), ut=(-8, 16, 0), head=(10, -20, 0), L=(-0.05, 0.15, -1, 1),
                  R=(0.45, -0.5, -0.3, 0.78), aim=(0.3, -0.35, -0.9), feet=lunge("R", 1.5)), snap=0.2, hit=True,
          tier="Light", mark=["Release", "GrabStart"], label="release",
          sfx=["ching_shih/rope_sling", "ching_shih/grapnel_bite"],
          fx=[FX("tether", anchor="hand_l", dist=45, width=0.9, dur=0.6, hand=True, color="main"),
              FX("burst", anchor="front", dist=45, size=2.0, count=16, dur=0.6, color="second", motif="drop")]),
        # hauled in: two hard pulls to the chest, sitting back into the lunge
        K(0.12, S(lt=(18, 14, 0), lt_p=(0, -0.95, 0), ut=(10, 10, 0), L=(-0.4, -0.05, -0.1, 0.45),
                  R=(0.5, -0.5, -0.2, 0.75), aim=(0.3, -0.4, -0.9), feet=lunge("R", 1.4)),
          fx=[FX("tether", anchor="hand_l", dist=30, width=0.9, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=28, size=2.6, count=22, dur=0.7, color="second", motif="drop")]),
        K(0.1, S(lt=(-6, 18, 0), lt_p=(0, -0.75, 0), ut=(-2, 12, 0), L=(-0.1, 0.15, -0.85, 0.95),
                 R=(0.5, -0.5, -0.2, 0.75), aim=(0.3, -0.4, -0.9), feet=lunge("R", 1.4))),
        K(0.12, S(lt=(22, 12, 0), lt_p=(0, -1.0, 0), ut=(12, 8, 0), L=(-0.4, -0.05, -0.1, 0.45),
                  R=(0.5, -0.5, -0.2, 0.75), aim=(0.3, -0.4, -0.9), feet=lunge("R", 1.4)),
          fx=[FX("tether", anchor="hand_l", dist=12, width=0.9, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=10, size=3.0, count=26, dur=0.8, color="second", motif="drop"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # dropped staggered at her feet: the dao pointed down at them
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.65, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.1, -0.55, -0.85, 1),
                  aim=(0, -0.8, -0.6), L=(-0.55, -0.4, -0.1, 0.8), feet=lunge("R", 1.2)), hit=True, tier="Medium",
          mark="GrabEnd", hold=0.1, sfx=["ching_shih/deck_slam"],
          fx=[FX("ring", anchor="front", dist=3, radius=5, width=1.0, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=3, size=2.0, count=16, dur=0.8, color="second", motif="drop")]),
        Tail("The dao kept pointed down at the catch, then lifted to guard."),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.1, -0.5, -0.85, 0.95),
                 aim=(0, -0.75, -0.65), L=(-0.55, -0.45, -0.1, 0.78), feet=lunge("R", 1.15)), hold=0.3),
        K(0.3, _GUARD, ease="inout", hold=0.2),
    ], notes="Whirls the grapnel overhead, slings it 45 studs from the rail, hauls twice sitting back, the catch "
             "dropped at her feet (stage 1, 1.3 s)."),
    release=Clip([
        K(0, _COCK_X),
        # the line slung up and back into the flagship's rigging...
        K(0.1, S(lt=(10, -10, 0), lt_p=(0, -0.35, 0), ut=(10, -6, 0), head=(-20, 0, 0), L=(-0.2, 1, 0.3, 1),
                 R=(0.45, -0.5, -0.3, 0.78), aim=(0.3, -0.35, -0.9), feet=lunge("L", 1.0)), snap=0.15,
          mark="VFX_Swing", sfx=["ching_shih/rope_sling"],
          fx=[FX("tether", anchor="hand_l", dist=20, width=0.9, dur=0.9, hand=True, color="main")]),
        # ...she swings 40 studs along the hull hanging from one hand...
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, 2.4, 0), ut=(-4, 0, 0), head=(6, 0, 0), L=(-0.1, 1, 0.1, 1),
                 R=(0.5, -0.2, -0.6, 0.85), aim=(0.4, -0.3, -0.85), feet=air(0.5, 0.6), air=True), ease="inout",
          fx=[FX("trail", anchor="root", dur=0.7, width=3.0, afterimages=5, color="main")]),
        K(0.3, S(lt=(-24, 0, 0), lt_p=(0, 3.0, 0), ut=(-8, 0, 0), head=(10, 0, 0), L=(-0.1, 1, 0.25, 1),
                 R=(0.5, -0.1, -0.7, 0.9), aim=(0.4, -0.2, -0.9), feet=air(0.3, 0.2), air=True), ease="inout"),
        # ...lets go over the target, knee up...
        K(0.14, S(lt=(-8, 0, 0), lt_p=(0, 1.2, 0), ut=(-2, 0, 0), head=(14, 0, 0), L=(-0.5, 0.4, -0.2, 0.8),
                  R=(0.55, 0.2, -0.4, 0.85), aim=(0.4, 0.4, -0.8), legs=knee_lift("R", 100, -110), air=True),
          ease="out"),
        # ...and stomps down onto the deck: everyone within 8 studs knocked down
        K(0.1, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(12, 0, 0), L=(-0.6, -0.1, -0.3, 0.8),
                 R=(0.6, -0.2, -0.4, 0.85), aim=(0.6, -0.3, -0.7), feet=wide(1.0, 0.2)), ease="in", hit=True,
          tier="Heavy", mark="Land", hold=0.12, sfx=["ching_shih/deck_slam"],
          fx=[FX("ring", anchor="feet", radius=8, width=2.0, count=2, dur=0.5, color="main"),
              FX("cracks", anchor="feet", radius=8, dur=1.2, color="second"),
              FX("burst", anchor="feet", size=2.6, count=24, dur=0.8, color="second", motif="drop"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.3, _GUARD, ease="inout", hold=0.3),
    ], notes="Hold: the line slung up into the flagship's rigging, a 40-stud swing along the hull, and a deck-stomp "
             "that knocks down everyone within 8 studs."),
    strike=strike("line", knock="pull", power=9, reach=45, width=6),
    release_strike=strike("circle", knock="down", power=6, at="Land", radius=8),
    release_motion=leap("VFX_Swing", "Land", 40, 10),
    hold_fx=[FX("slash", anchor="head", radius=4, arc=360, tilt=0, spin=1, width=0.5, dur=0.4, loop=True,
                color="main"),
             FX("burst", anchor="feet", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="drop")],
)

# =========================================================================================== C: Taken for Ransom
_WHISTLE = S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(6, 0, 0), L=(0.25, 0.55, -0.4, 0.32),
             R=(0.45, -0.5, -0.2, 0.75), aim=(0.3, -0.4, -0.85), feet=stand(0.65))
_REACH = S(lt=(-20, 10, 0), lt_p=(0, -0.95, 0), ut=(-8, 6, 0), head=(12, 0, 0), L=(-0.1, -0.1, -0.9, 0.8),
           R=(0.5, -0.4, 0.3, 0.8), aim=(0.4, 0.2, 0.9), feet=lunge("L", 1.2))
_FIST_UP = S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.9, 1),
             aim=(0, -0.7, -0.7), L=(-0.25, 1, 0.1, 0.92), feet=lunge("L", 1.0))


def _jab(side, dist, low):
    # the point thrust at each boarder's target in turn: out to her right or left, high or low, the body turning with it
    return K(0.12, S(lt=(-10 - 8 * low, -18 * side, 0), lt_p=(0, -0.5 - 0.2 * low, 0), ut=(-4 - 6 * low, -12 * side, 0),
                     head=(8 + 8 * low, -14 * side, 0), R=(0.55 * side, 0.2 - 0.45 * low, -0.8, 1),
                     aim=(0.6 * side, 0.05 - 0.45 * low, -0.8), L=(-0.45, 0.1 - 0.4 * low, 0.1, 0.75),
                     feet=lunge("L", 1.2 + 0.2 * low)), snap=0.12, hit=True, tier="Light",
             fx=[FX("burst", anchor="front", dist=dist, size=1.6, count=12, dur=0.5, color="main", motif="ember"),
                 FX("slash", anchor="front", dist=dist, radius=3, arc=120, tilt=60 * side, spin=side, width=0.8,
                    dur=0.2, color="second")])


C = Move(
    tap=Clip([
        # two fingers to her lips: the boarders swing down from the flagship on their ropes (0.5 s)
        K(0.14, _WHISTLE, ease="inout", hold=0.06, sfx=["ching_shih/whistle"],
          fx=[FX("summon", anchor="front", dist=22, count=4, size=5, dur=1.4, color="main"),
              FX("burst", anchor="front", dist=22, size=2.0, count=16, dur=0.8, color="accent", motif="ember")]),
        # low, the free hand open and reaching
        K(0.12, _REACH, label="gather", hold=0.1, tremble=1.6),
        # she lunges and seizes them by the collar as the boarders land on them
        K(0.1, S(lt=(-26, 14, 0), lt_p=(0, -0.95, 0), ut=(-8, 10, 0), head=(14, 0, 0), L=(0.0, 0.05, -1, 1),
                 R=(0.55, -0.3, 0.4, 0.85), aim=(0.4, 0.3, 0.9), feet=lunge("L", 1.7)), snap=0.2, hit=True,
          tier="Medium", mark="GrabStart", label="release", sfx=["ching_shih/boarders_swing"],
          fx=[FX("tether", anchor="hand_l", dist=25, width=1.0, dur=0.4, hand=True, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="ember")]),
        # hauled 20 studs back onto the deck: swung round her in a full turn...
        K(0.26, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), L=(-1, 0.05, -0.1, 1), R=(0.6, 0.1, -0.2, 0.8),
                  aim=(0.6, 0.6, 0.2), feet=wide(1.0)), spin=360,
          fx=[FX("slash", anchor="root", radius=7, arc=330, tilt=10, spin=1, width=1.4, dur=0.3, color="second",
                 delay=-0.22)]),
        # ...and slammed to the deck at her feet (stunned 1.0 s)
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.25, 0), ut=(-12, 0, 0), head=(14, 0, 0), L=(-0.1, -0.8, -0.6, 1),
                 R=(0.5, -0.1, 0.4, 0.8), aim=(0.4, 0.5, 0.8), feet=kneel("R")), ease="in", hit=True, tier="Heavy",
          hold=0.08, sfx=["ching_shih/deck_slam"],
          fx=[FX("ring", anchor="front", dist=3, radius=7, width=1.4, dur=0.5, color="main"),
              FX("debris", anchor="front", dist=3, count=12, size=1.2, dur=1.0),
              FX("shake", intensity=0.5, dur=0.25)]),
        # under the deck gun: dao pointed down at them, her fist raised
        K(0.16, _FIST_UP, hold=0.12, tremble=1.4,
          fx=[FX("charge", anchor="front", dist=3, size=3.0, dur=0.4, color="main")]),
        Cut("Deck Gun", window=1.0, on_hit=True, refund=0.29,
            notes="Within 1 s of the grab: her fist drops and the deck gun fires point-blank (full tier 4, Payoff). "
                  "Or let them drop and keep 4 s of the cooldown (the refund)."),
        # the fist drops: point-blank
        K(0.08, S(lt=(-14, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.15, -0.45, -0.9, 1),
                  aim=(0, -0.7, -0.7), L=(-0.35, -0.6, -0.3, 0.8), feet=lunge("L", 1.1)), snap=0.2, hit=True,
          tier="Heavy", payoff=True, mark="GrabEnd", hold=0.12, sfx=["ching_shih/deck_gun"],
          fx=[FX("burst", anchor="front", dist=3, size=4.0, count=34, dur=0.9, color="main", motif="ember"),
              FX("burst", anchor="front", dist=3, size=3.0, count=20, dur=1.6, color="accent", motif="smoke",
                 delay=0.05),
              FX("ring", anchor="front", dist=3, radius=8, width=2.0, dur=0.5, color="main"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        Tail("She straightens over her captive, a hand on her hip, the dao point resting on them."),
        K(0.26, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(12, 0, 0), R=(0.15, -0.5, -0.85, 1),
                  aim=(0, -0.75, -0.65), L=HIP_L, feet=stand(0.7)), ease="inout", hold=0.5),
    ], notes="Whistles the boarders down, seizes the target, swings them round, slams them on the deck, fist raised "
             "under the deck gun (stage 1, 1.3 s); recast: the fist drops - point-blank."),
    release=Clip([
        K(0, _REACH),
        # "Board!": the dao swept up and forward over her head...
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.2, 1, -0.2, 1),
                  aim=(0.1, 0.8, -0.6), L=(-0.5, 0.2, -0.3, 0.75), feet=lunge("L", 1.1)), ease="out", hold=0.08,
          sfx=["ching_shih/boarders_swing"],
          fx=[FX("summon", anchor="front", dist=12, count=6, size=4, dur=3.0, color="main")]),
        # ...chopped down at the 12-stud area, then five quick jabs conducting the boarding axes
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.65, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.1, 0.1, -1, 1),
                 aim=(0, -0.3, -0.95), L=(-0.4, -0.2, -0.5, 0.7), feet=lunge("L", 1.4)), snap=0.15, hit=True,
          tier="Light",
          fx=[FX("ring", anchor="front", dist=12, radius=12, width=1.2, dur=0.6, color="main")]),
        _jab(1, 10, 0), _jab(-1, 14, 1), _jab(1, 12, 1), _jab(-1, 9, 0), _jab(1, 13, 0.5),
        K(0.3, _SHOULDERED, ease="inout", hold=0.3),
    ], notes="Hold: \"Board!\" - the dao chopped at a 12-stud area and five jabs conduct six boarding-axe hits; the "
             "boarders cling on for 3 s (8% slow each)."),
    strike=strike("circle", knock="down", power=11, radius=6, centre=3),
    release_strike=strike("circle", knock="none", power=2, radius=12, centre=12),
    hold_fx=[FX("summon", anchor="front", dist=12, count=3, size=4, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Tiger's Mouth
_RAIL = dict(feet=one_leg("L"), legs=knee_lift("R", 80, -80))
_RAISED = S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.3, 0.9, 0.4, 0.95), aim=(0.2, 0.6, 0.8),
            L=(-0.3, 0.2, -0.8, 0.8), **_RAIL)


def _volley(lt, R, aim, label=None):
    return K(0.12, S(lt=lt, lt_p=(0, -0.25, 0), ut=(-4, lt[1] * 0.5, 0), R=R, aim=aim, L=(-0.4, -0.3, -0.5, 0.75),
                     **_RAIL), snap=0.2, hit=True, tier="Medium", label=label, sfx=["ching_shih/broadside"],
             fx=[FX("cone", anchor="front", length=70, angle=20, dur=0.45, color="main"),
                 FX("burst", anchor="front", dist=20, size=3.0, count=18, dur=1.0, color="accent", motif="smoke"),
                 FX("burst", anchor="front", dist=40, size=3.0, count=18, dur=1.0, color="accent", motif="smoke",
                    delay=0.06),
                 FX("burst", anchor="front", dist=60, size=3.0, count=18, dur=1.0, color="main", motif="ember",
                    delay=0.12),
                 FX("shake", intensity=0.4, dur=0.25)])


V = Move(
    tap=Clip([
        # one foot up on the rail, the dao out at the enemy: the flagship swings broadside, war drums
        K(0.24, S(lt=(-12, 0, 0), lt_p=(0, -0.25, 0), ut=(-4, 0, 0), R=(0.2, 0.2, -1, 1), aim=(0.05, 0.2, -1),
                  L=(-0.1, -0.5, -0.5, 0.6), **_RAIL), ease="inout", sfx=["ching_shih/war_drum"],
          fx=[FX("hero", shape="wave", anchor="feet", dist=8, size=40, strike=0.75, dur=3.6, color="second",
                 color2="main"),
              FX("darken", intensity=0.3, dur=3.0)]),
        # the dao raised behind her head: the gun ports glow red (0.8 s from the start)
        K(0.16, _RAISED, label="gather", hold=0.22, tremble=1.4, sfx=["ching_shih/ship_bell"],
          fx=[FX("burst", anchor="front", dist=12, size=2.4, count=16, dur=0.6, color="main", motif="ember"),
              FX("charge", anchor="tip", size=2.0, dur=0.3, color="main")]),
        # three volleys across the 70-stud lane: signalled down-left, across to the right, then dead ahead
        _volley((-10, 20, 0), (-0.45, -0.3, -0.8, 1), (-0.5, -0.35, -0.8), label="release"),
        _volley((-8, -20, 0), (0.7, 0.1, -0.7, 1), (0.7, 0.15, -0.7)),
        _volley((-18, 0, 0), (0.1, 0.1, -1, 1), (0, 0.05, -1)),
        K(0.12, S(lt=(-12, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), R=(0.15, 0.15, -0.95, 1), aim=(0, 0.1, -1),
                  L=(-0.4, -0.3, -0.5, 0.75), **_RAIL), ease="out", hold=0.08),
        Cut("Ram", window=1.0,
            strike=strike("line", knock="down", power=12, reach=40, width=20),
            motion=dash("VFX_Ram", "Impact", 40),
            notes="Within 1 s of the third volley: she dives off the rail and the hull rams 40 studs forward through "
                  "the lane (knockdown 0.6 s, Payoff), carrying her into the fight. Ram to finish the lane, or stay "
                  "on the rail out of reach."),
        # off the rail with the ram: a diving lunge
        K(0.26, S(lt=(-40, 0, 0), lt_p=(0, 1.7, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.15, 0.1, -1, 1),
                  aim=(0, 0.05, -1), L=(-0.15, 0.0, -1, 0.95), legs=DIVE_AIR, air=True), ease="out", hold=0.06,
          mark=["VFX_Ram", "SuperArmorStart"], sfx=["ching_shih/ram_surge"],
          fx=[FX("trail", anchor="root", dur=0.5, width=4.0, afterimages=5, color="main"),
              FX("burst", anchor="root", size=2.4, count=20, dur=0.6, color="second", motif="drop")]),
        # landing in a driving thrust: the hull rams through
        K(0.14, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(0.1, 0.0, -1, 1),
                  aim=(0, 0.0, -1), L=(-0.4, -0.4, 0.5, 0.8), feet=lunge("L", 1.45)), ease="in", hit=True,
          tier="Heavy", payoff=True, hold=0.12, mark=["Impact", "SuperArmorEnd"], sfx=["ching_shih/ship_ram"],
          fx=[FX("ring", anchor="front", dist=4, radius=12, width=2.4, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=4, size=4.0, count=34, dur=1.0, color="main", motif="ember"),
              FX("debris", anchor="front", dist=4, count=16, size=1.6, dur=1.2),
              FX("shake", intensity=0.7, dur=0.35)]),
        Tail("She rises from the thrust and lays the dao on her shoulder as the smoke drifts."),
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(0.15, -0.1, -0.95, 0.95),
                  aim=(0, -0.1, -1), L=(-0.4, -0.45, 0.3, 0.75), feet=lunge("L", 1.3)), hold=0.15),
        K(0.35, _SHOULDERED, ease="inout", hold=0.4,
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=26, dur=1.8, color="accent", motif="smoke")]),
    ], notes="A foot up on the rail, dao raised, three signalled broadsides (stage 1, 1.33 s); recast: Ram - she "
             "dives off the rail with the hull and lands in a driving thrust."),
    release=Clip([
        K(0, _RAISED),
        # concentrate fire: she sights along the dao at one spot, the free hand along the blade, for a full second...
        K(0.2, S(lt=(-6, 24, 0), lt_p=(0, -0.3, 0), ut=(-2, 12, 0), head=(4, -20, 0), R=(0.1, 0.25, -1, 1),
                 aim=(0.05, 0.1, -1), L=(-0.25, 0.3, -0.9, 0.85), **_RAIL), ease="out", hold=0.65, tremble=1.2,
          sfx=["ching_shih/ship_bell"],
          fx=[FX("ring", anchor="front", dist=40, radius=15, width=1.4, dur=1.0, color="main"),
              FX("charge", anchor="front", dist=40, size=4.0, dur=0.9, color="main")]),
        # ...and chops: every gun fires one massive volley on it
        K(0.1, S(lt=(-18, 10, 0), lt_p=(0, -0.4, 0), ut=(-6, 6, 0), head=(10, -10, 0), R=(0.1, -0.2, -0.95, 1),
                 aim=(0.0, -0.4, -0.9), L=(-0.5, -0.2, 0.2, 0.75), **_RAIL), snap=0.2, hit=True, tier="Heavy",
          mark="Release", sfx=["ching_shih/broadside", "ching_shih/cannon_boom"],
          fx=[FX("burst", anchor="front", dist=40, size=7.0, count=50, dur=1.2, color="accent", motif="smoke"),
              FX("ring", anchor="front", dist=40, radius=15, width=3.0, count=2, dur=0.7, color="main"),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.24, S(lt=(-12, 10, 0), lt_p=(0, -0.35, 0), ut=(-4, 6, 0), head=(8, -10, 0), R=(0.1, -0.2, -0.9, 0.95),
                  aim=(0.0, -0.4, -0.9), L=(-0.5, -0.25, 0.2, 0.75), **_RAIL), ease="out", hold=0.2),
        K(0.35, _SHOULDERED, ease="inout", hold=0.3),
    ], notes="Hold: concentrate fire - she sights along the dao at one 15-stud spot for a full second, then chops; "
             "every gun fires a single massive volley on it."),
    strike=strike("line", knock="back", power=8, reach=70, width=20),
    release_strike=strike("circle", knock="back", power=8, at="Release", radius=15, centre=40),
    hold_fx=[FX("charge", anchor="front", dist=15, size=3.0, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="front", dist=15, radius=7, width=0.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Six Flags
_FLEETS = (("dark", 0.35), ("core", 0.0), ("second", 0.5), ("accent", -0.15), ("main", 0.2))


def _fleet(i, color, lift):
    return K(0.32, S(lt=(-6, 0, 0), lt_p=(0, -0.45 - 0.08 * (i % 2), 0), ut=(-2, 0, 0), head=(4, 0, 0),
                     R=(0.15, lift, -0.95, 1), aim=(0.05, lift, -1), L=(-0.3, 0.1, -0.85, 0.8),
                     feet=wide(0.95)), ease="inout", spin=-72, hit=True, tier="Medium",
             sfx=["ching_shih/conch", "ching_shih/broadside"] if i == 0 else ["ching_shih/broadside"],
             fx=[FX("ring", anchor="front", dist=40, radius=8, width=1.2, dur=0.6, color="main"),
                 FX("burst", anchor="front", dist=40, size=4.0, count=26, dur=1.2, color=color, motif="smoke",
                    delay=0.6),
                 FX("cone", anchor="front", length=40, angle=24, dur=0.4, color=color, delay=0.5)])


F = Move(
    tap=Clip([
        # she drives the dao point-down into the ground like the red flag: the banner unfurls, thunder (1.2 s)
        K(0.4, S(lt=(-10, 0, 0), lt_p=(0, -1.2, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.05, -0.1, -0.55, 0.55),
                 aim=(0, -1, -0.1), L=(-0.05, -0.05, -0.55, 0.55), feet=kneel("L")), ease="in",
          sfx=["ching_shih/war_drum"],
          fx=[FX("darken", intensity=0.5, dur=7.0),
              FX("pillar", anchor="feet", radius=4, height=120, dur=1.0, color="main"),
              FX("flash", intensity=0.4, dur=0.15, color="main"),
              FX("field", anchor="feet", radius=80, dur=6.5, color="second"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -1.15, 0), ut=(-2, 0, 0), head=(10, 0, 0), R=(0.05, -0.1, -0.55, 0.55),
                 aim=(0, -1, -0.1), L=(-0.05, -0.05, -0.55, 0.55), feet=kneel("L")), hold=0.6, tremble=1.2,
          label="gather",
          fx=[FX("ring", anchor="feet", radius=80, width=2.0, dur=1.2, color="main"),
              FX("hero", shape="wave", anchor="feet", dist=0, size=80, strike=3.2, dur=5.2, color="second",
                 color2="main")]),
        # she rises and calls the five fleets one by one round the compass: each broadside on its red markers
        *[_fleet(i, c, lift) for i, (c, lift) in enumerate(_FLEETS)],
        # a leap, the blade raised overhead in both hands, as the six ships turn inward
        K(0.32, S(lt=(10, 0, 0), lt_p=(0, 3.6, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.1, 1, 0.1, 0.95),
                  aim=(0, 0.6, 0.8), L=(-0.1, 1, 0.1, 0.9), feet=air(0.5, 1.0), air=True), ease="out", hold=0.4,
          tremble=1.6, sfx=["ching_shih/ram_surge"],
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=1.8, color="main"),
              FX("flash", intensity=0.3, dur=0.2, color="accent")]),
        # driven in at the centre as all six junks ram through
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -1.3, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.05, -0.2, -0.6, 0.6),
                  aim=(0, -1, -0.2), L=(-0.05, -0.15, -0.6, 0.6), feet=kneel("R")), ease="in", hit=True,
          tier="Ultimate", payoff=True, mark=["Impact", "VFX_Ultimate"], sfx=["ching_shih/fleet_ram"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=40, width=5.0, count=4, dur=1.1, color="main"),
              FX("pillar", anchor="feet", radius=12, height=150, dur=1.0, color="main"),
              FX("burst", anchor="feet", size=9.0, count=55, dur=1.4, color="accent", motif="smoke"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="second"),
              FX("debris", anchor="feet", count=26, size=2.4, dur=1.8),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -1.25, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.05, -0.2, -0.6, 0.6),
                 aim=(0, -1, -0.2), L=(-0.05, -0.15, -0.6, 0.6), feet=kneel("R")), hold=0.4, tremble=1.0),
        Tail("She rises, the dao on her shoulder, defiant, as the six fleets fade."),
        K(0.5, _SHOULDERED, ease="inout", hold=0.7,
          fx=[FX("burst", anchor="feet", size=6.0, count=40, dur=2.2, color="accent", motif="smoke"),
              FX("zone", anchor="feet", radius=40, dur=2.4, color="second")]),
    ], notes="Plants the dao as the red flag (1.2 s), calls the five fleets round the compass, leaps, drives it in "
             "as all six ram the centre."),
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
      hold=0.7, sfx=["ching_shih/ship_bell"]),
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
      mark=["ModelSwap", "VFX_Awaken"], sfx=["ching_shih/conch"],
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



# =========================================================================================== v5 extras
# Passive, Plunder Registered: an enemy below 30% who moves away from her is Marked. She snaps the dao point after
# the deserter, head turned to follow them, and a red flag pops over their head. Upper body, over anything.
FLAG_MARK = Extra("FlagMark", Clip([
    K(0.1, S(lt=(0, -16, 0), lt_p=(0, -0.2, 0), ut=(2, -20, 0), head=(4, 30, 0), R=(0.8, 0.4, -0.45, 1),
             aim=(0.85, 0.35, -0.4), L=HIP_L, feet=stand(0.65)), ease="out", sfx=["ching_shih/flag_mark"],
      fx=[FX("burst", anchor="tip", size=1.2, count=10, dur=0.5, color="main", motif="ember")]),
    K(0.26, S(lt=(0, -16, 0), lt_p=(0, -0.2, 0), ut=(2, -20, 0), head=(6, 32, 0), R=(0.82, 0.38, -0.45, 1),
              aim=(0.87, 0.33, -0.4), L=HIP_L, feet=stand(0.65)), ease="inout"),
    K(0.2, S(lt=(2, -10, 6), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(4, 8, 0), L=HIP_L, feet=stand(0.7),
             **SHOULDER), ease="inout"),
], mask="upper", end_rest=False, notes="Passive: the dao point snapped after a fleeing enemy - Marked with a red "
                                       "flag."), role="overlay")

# The ship's fire was blocked by cover: she slaps the flat of the dao against her thigh and waves the flagship round
# with her free hand - a tell that the target is safe behind that wall, for now.
BLOCKED = Extra("Blocked", Clip([
    K(0.1, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(4, 8, 0), head=(-6, -10, 0), R=(0.45, -0.55, 0.05, 0.75),
             aim=(0.4, -0.6, -0.2), L=(-0.55, 0.35, -0.3, 0.75), feet=stand(0.65)), ease="out",
      sfx=["ching_shih/blocked_thud"]),
    K(0.16, S(lt=(4, 14, 0), lt_p=(0, -0.25, 0), ut=(4, 12, 0), head=(0, -30, 0), R=(0.45, -0.6, 0.05, 0.75),
              aim=(0.4, -0.6, -0.2), L=(-0.75, 0.75, 0.4, 0.95), feet=stand(0.65)), ease="out",
      fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.5, color="accent", motif="smoke")]),
    K(0.16, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(4, 8, 0), head=(0, -24, 0), R=(0.45, -0.6, 0.05, 0.75),
              aim=(0.4, -0.6, -0.2), L=(-0.6, 0.75, -0.2, 0.95), feet=stand(0.65)), ease="inout"),
    K(0.2, S(lt=(2, -10, 6), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(4, 8, 0), L=HIP_L, feet=stand(0.7),
             **SHOULDER), ease="inout"),
], mask="upper", end_rest=False, notes="Outcome: the ship's fire blocked by cover - the dao slapped on her thigh, the "
                                       "ship waved round."), role="outcome")


KIT = Kit("Ching Shih", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN, extras=[FLAG_MARK, BLOCKED])
