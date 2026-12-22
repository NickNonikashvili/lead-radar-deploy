"""Leonidas (Historical Form, the dory in the right hand held overhand, the aspis on the left forearm): The Three Hundred. v5.

Every clip is its own scene from Thermopylae. He fights hoplite-style: shield shoulder forward, spear overhand at the ear.
  M1   dory-and-aspis: overhand thrust over the rim, low two-handed gut thrust, a hopping downward stab, the aspis bash.
       Hold M1 (M1Hold): the shield wall, advancing step by step behind the raised aspis.
  Z    Othismos: braced as the ghost ranks form up, two shoving drive-steps 16 studs (stage 1, 1.05 s); recast on hit:
       Heave, the full-body heave that throws the carried line into the wall; tail: he straightens behind the shield.
  X    Molon Labe: the 0.3 s drawback, a lane of thirty spears and the launching rip (stage 1, 0.82 s); tail: the shout.
       The point-first offer is now the hold: the dare (X_Charge).
  C    Fight in the Shade: looks up at the arrows, kneels with the aspis punched up overhead as the bronze dome locks
       (stage 1, 1.0 s); recast: Return Volley, rising to hurl every caught arrow back now; tail: back behind the shield.
  V    Spear, Sword, Bare Hands: the 0.5 s windup and the spear sweep that shatters (stage 1, 0.88 s); recasts on hit:
       Sword (four cuts in the air) and Bare Hands (the seize, the haul and the spinning hurl); tail: chest heaving.
  F    Go Tell the Spartans: kneels at the planted dory as the epitaph circles, cracks with light, rises a colossus, stamps,
       sweeps; tail: the roar. The colossus's M1 is F_ColossusSweep.
  Awaken  The Stone Lion: at attention, sinks into a lion's crouch, prowls, rises roaring with a mane of light, pounces.
  Extras  M1Hold (the shield wall), LastStand (the upper-body tell below 100 Spartans), CoverTwo (the passive: covering
       the man behind), F_ColossusSweep (the colossus's 26-stud M1).
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- the hoplite guard: shield shoulder leading (turned to his right), dory overhand by the ear, point at the throat ----
GUARD = S(lt=(-8, -28, 0), lt_p=(0, -0.6, 0), ut=(-4, 12, 0), R=(0.4, 0.7, 0.15, 0.78), aim=(-0.05, -0.18, -1),
          one_hand=True, L=(0.15, 0.05, -1, 0.55), feet=lunge("L", 1.15))

# =========================================================================================== M1: dory-and-aspis string
M1 = [
    # 1. the overhand thrust: the spear is cocked back by the ear, then driven forward-down over the shield rim
    Clip([
        K(0.13, S(lt=(2, -40, 0), lt_p=(0, -0.55, 0), ut=(4, 10, 0), R=(0.45, 0.6, 0.5, 0.82), aim=(0, -0.05, -1),
                  one_hand=True, L=(0.2, 0.05, -1, 0.55), feet=lunge("L", 1.1))),
        K(0.08, S(lt=(-20, -4, 0), lt_p=(0, -0.78, 0), ut=(-8, 6, 0), R=(0.12, 0.25, -1, 1), aim=(0, -0.18, -1),
                  one_hand=True, L=(0.3, -0.15, -0.85, 0.5), feet=lunge("L", 1.55)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("cone", anchor="front", length=11, angle=16, dur=0.22, color="main"),
              FX("burst", anchor="front", dist=10, size=1.1, count=10, dur=0.35, color="accent", motif="spark")]),
        K(0.16, S(lt=(-12, -14, 0), lt_p=(0, -0.68, 0), ut=(-4, 8, 0), R=(0.25, 0.4, -0.7, 0.9), aim=(0, -0.15, -1),
                  one_hand=True, L=(0.2, 0.0, -0.95, 0.55), feet=lunge("L", 1.45)), hold=0.08),
    ], notes="Overhand dory thrust over the aspis rim, driven forward-down on a long step."),
    # 2. the shield hand joins the shaft: a low two-handed thrust up into the belly from a deep crouch
    Clip([
        K(0.12, S(lt=(-4, -22, 0), lt_p=(0, -0.72, 0), ut=(0, -16, 0), R=(0.5, -0.4, 0.4, 0.75), aim=(0, 0.12, -1),
                  feet=lunge("R", 1.1))),
        K(0.08, S(lt=(-26, -2, 0), lt_p=(0, -1.05, 0), ut=(-10, 2, 0), R=(0.2, -0.45, -0.85, 1), aim=(0, 0.18, -1),
                  feet=lunge("R", 1.65)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("cone", anchor="front", length=11, angle=18, dur=0.22, color="second"),
              FX("burst", anchor="front", dist=9, size=1.0, count=10, dur=0.35, color="main", motif="rock")]),
        K(0.16, S(lt=(-18, -8, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), R=(0.3, -0.4, -0.6, 0.9), aim=(0, 0.12, -1),
                  feet=lunge("R", 1.5)), hold=0.08),
    ], notes="Low two-handed thrust upward from a crouch, right foot forward."),
    # 3. a hop: in the air the dory is raised high, then stabbed steeply down as he lands
    Clip([
        K(0.14, S(lt=(8, -18, 0), lt_p=(0, 1.0, 0), ut=(6, 6, 0), R=(0.3, 0.9, 0.2, 0.9), aim=(0, 0.1, -1),
                  one_hand=True, L=(0.1, 0.2, -0.95, 0.6), feet=air(0.55, 0.6), air=True)),
        K(0.1, S(lt=(-30, -6, 0), lt_p=(0, -0.95, 0), ut=(-12, 4, 0), R=(0.1, 0.0, -1, 1), aim=(0, -0.6, -0.8),
                 one_hand=True, L=(-0.3, 0.05, -0.6, 0.6), feet=lunge("L", 1.5)),
          ease="in", hitstop=0.07, hit=True, mark=["ComboWindow@+0.12", "Land"],
          fx=[FX("burst", anchor="front", dist=7, size=1.4, count=14, dur=0.4, color="accent", motif="rock"),
              FX("ring", anchor="front", dist=7, radius=5, width=0.8, dur=0.35, color="main")]),
        K(0.16, S(lt=(-20, -12, 0), lt_p=(0, -0.8, 0), ut=(-6, 4, 0), R=(0.2, 0.15, -0.9, 0.95), aim=(0, -0.45, -0.85),
                  one_hand=True, L=(0.0, 0.05, -0.9, 0.6), feet=lunge("L", 1.4)), hold=0.08),
    ], notes="A hop with the dory raised high, a steep downward stab on landing."),
    # 4. the aspis bash: shield cocked back, then the whole left shoulder slams the bronze face forward; 0.4 s stagger
    Clip([
        K(0.15, S(lt=(-2, 28, 0), lt_p=(0, -0.6, 0), ut=(0, 14, 0), R=(0.55, 0.65, 0.35, 0.8), aim=(0, 0.1, -1),
                  one_hand=True, L=(-0.75, 0.0, 0.35, 0.65), feet=wide(0.95, 0.2)), hold=0.05, tremble=1.2),
        K(0.09, S(lt=(-18, -58, 0), lt_p=(0, -0.85, 0), ut=(-6, -10, 0), R=(0.6, 0.55, 0.45, 0.8), aim=(0, 0.2, -1),
                  one_hand=True, L=(-0.05, 0.12, -1, 0.92), feet=lunge("L", 1.7)),
          snap=0.25, hitstop=0.12, hit=True, sfx=["leonidas/bronze_clang"],
          fx=[FX("burst", anchor="hand_l", size=2.2, count=22, dur=0.5, color="accent", motif="rock"),
              FX("ring", anchor="front", dist=4, radius=7, width=1.4, air=True, dur=0.4, color="main"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.2, S(lt=(-10, -45, 0), lt_p=(0, -0.72, 0), ut=(-2, -4, 0), R=(0.5, 0.65, 0.3, 0.8), aim=(0, 0.0, -1),
                 one_hand=True, L=(-0.1, 0.1, -0.95, 0.75), feet=lunge("L", 1.6)), hold=0.25),
    ], notes="Aspis bash: shield cocked back, the left shoulder drives the bronze face forward; 0.4 s stagger."),
]

# =========================================================================================== Z: Othismos
L_ = "leonidas/"
Z = Move(
    tap=Clip([
        # braced: deep behind the aspis, shoulder in, dory couched over the rim; the ghost ranks form up behind him
        K(0.2, S(lt=(-22, -40, 0), lt_p=(0, -1.0, 0), ut=(-6, 16, 0), R=(0.5, 0.55, 0.3, 0.75), aim=(0, -0.12, -1),
                 one_hand=True, L=(0.05, 0.0, -1, 0.55), feet=lunge("L", 1.3)),
          ease="inout", label="gather", hold=0.1, tremble=1.6, sfx=[L_ + "phalanx_form"],
          fx=[FX("charge", anchor="hand_l", size=3.0, dur=0.4, color="accent"),
              FX("ring", anchor="feet", radius=8, width=1.0, dur=0.4, color="second"),
              FX("hero", shape="army", species="army", anchor="feet", dist=-3, size=16, strike=0.4, dur=2.0,
                 color="second", color2="main")]),
        # the first shove (0.3 s): off the back foot, body almost flat, shield driven ahead
        K(0.09, S(lt=(-38, -30, 0), lt_p=(0, -0.92, 0), ut=(-10, 12, 0), R=(0.45, 0.5, 0.05, 0.8), aim=(0, -0.2, -1),
                  one_hand=True, L=(0.05, 0.05, -1, 0.72), feet=lunge("L", 1.8)),
          snap=0.15, hitstop=0.12, hit=(0.0, 0.08), mark="VFX_Dash", label="release",
          fx=[FX("trail", anchor="root", dur=0.7, width=3.0, afterimages=6, color="main"),
              FX("burst", anchor="hand_l", size=2.4, count=24, dur=0.5, color="accent", motif="ember"),
              FX("shake", intensity=0.45, dur=0.25)]),
        # the second step: the back foot drives up behind him, the shield foot keeps the lead
        K(0.18, S(lt=(-32, -26, 0), lt_p=(0, -0.82, 0), ut=(-10, 10, 0), R=(0.45, 0.55, 0.1, 0.8), aim=(0, -0.2, -1),
                  one_hand=True, L=(0.0, 0.05, -1, 0.68), feet=lunge("L", 1.25)), ease="inout",
          fx=[FX("burst", anchor="feet", size=1.4, count=14, dur=0.5, color="second", motif="dust")]),
        # the third step: shield punched again, the line buckles; 16 studs carried
        K(0.16, S(lt=(-36, -34, 0), lt_p=(0, -0.95, 0), ut=(-10, 14, 0), R=(0.45, 0.5, 0.05, 0.8), aim=(0, -0.2, -1),
                  one_hand=True, L=(0.05, 0.08, -1, 0.78), feet=lunge("L", 1.85)),
          snap=0.12, hitstop=0.1, hit=(0.0, 0.08), mark="VFX_Drive",
          fx=[FX("ring", anchor="front", dist=5, radius=10, width=1.6, air=True, dur=0.45, color="main"),
              FX("burst", anchor="hand_l", size=2.0, count=18, dur=0.45, color="accent", motif="spark")]),
        # set behind the shield with the carried line pinned on the rim
        K(0.12, S(lt=(-30, -30, 0), lt_p=(0, -0.9, 0), ut=(-8, 12, 0), R=(0.45, 0.52, 0.1, 0.8), aim=(0, -0.2, -1),
                  one_hand=True, L=(0.05, 0.05, -1, 0.7), feet=lunge("L", 1.8)), ease="inout", hold=0.06),
        Cut("Heave", window=0.6, on_hit=True,
            strike=strike("line", knock="back", power=14, reach=10, width=10, at="Impact", wall_splat=True),
            notes="On hit (0.6 s): the full-body heave throws the carried line 14 studs on, into the wall for a "
                  "wall-splat (10 Spartans back each)."),
        # the heave: a sink, then shield and spear thrown out together
        K(0.08, S(lt=(-36, -36, 0), lt_p=(0, -1.0, 0), ut=(-10, 16, 0), R=(0.48, 0.48, 0.12, 0.78), aim=(0, -0.22, -1),
                  one_hand=True, L=(0.08, 0.0, -0.9, 0.6), feet=lunge("L", 1.8)), ease="in", tremble=1.6),
        K(0.1, S(lt=(-26, -8, 0), lt_p=(0, -0.72, 0), ut=(-8, -4, 0), R=(0.15, 0.25, -1, 1), aim=(0, -0.12, -1),
                 one_hand=True, L=(-0.1, 0.18, -1, 0.98), feet=lunge("L", 1.95)),
          snap=0.2, hitstop=0.18, tier="Heavy", hit=True, mark="Impact", sfx=[L_ + "bronze_clang"],
          fx=[FX("burst", anchor="front", dist=8, size=4.0, count=36, dur=0.8, color="accent", motif="rock"),
              FX("ring", anchor="front", dist=10, radius=12, width=2.2, dur=0.6, color="main"),
              FX("debris", anchor="front", dist=12, count=16, size=1.8, dur=1.2),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.75, dur=0.4)]),
        K(0.14, S(lt=(-22, -6, 0), lt_p=(0, -0.7, 0), ut=(-6, -2, 0), R=(0.18, 0.3, -0.95, 0.95), aim=(0, -0.1, -1),
                  one_hand=True, L=(-0.1, 0.15, -0.95, 0.9), feet=lunge("L", 1.9)), hold=0.08),
        Tail("He straightens behind the raised shield, spear high, the cloak still snapping."),
        K(0.3, S(lt=(-4, -24, 0), lt_p=(0, -0.5, 0), ut=(2, 10, 0), R=(0.35, 0.8, 0.2, 0.82), aim=(0, -0.1, -1),
                 one_hand=True, L=(0.15, 0.35, -0.9, 0.6), feet=lunge("L", 1.3)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.6, count=22, dur=1.4, color="main", motif="ember")]),
    ], notes="Braced as the ghost ranks form up, two shoving drive-steps carrying the front 16 studs (stage 1, 1.05 s); "
             "recast on hit: Heave, into the wall; tail: straightens behind the shield."),
    strike=strike("line", knock="back", power=6, reach=16, width=10, carry=16),
    motion=dash("VFX_Dash", "VFX_Drive", 16),
    # the hold: the ghost phalanx bursts ahead as a 20-stud-wide wall of shields shoving everything 30 studs
    release_strike=strike("line", knock="back", power=14, reach=30, width=20, shove=30),
    hold_fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=9, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== X: Molon Labe
# The hold, the dare: standing tall, chin up, the dory held out point-first (come and take it), a crimson half-circle
# on the ground before him for up to 1.5 s.
OFFER = S(lt=(4, 8, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.2, -0.05, -1, 0.85), aim=(0, 0.0, -1),
          one_hand=True, L=(-0.3, -0.9, 0.1, 0.95), feet=stand(0.7))
X_DARE = Clip([
    K(0, OFFER, mark="VFX_ChargeLoop", sfx=[L_ + "dare"],
      fx=[FX("zone", anchor="front", dist=5, radius=10, dur=0.9, color="second")]),
    K(0.5, tweak(OFFER, lt=(2, 6, 0), lt_p=(0, -0.2, 0), head=(12, 0, 0), R=(0.22, 0.0, -1, 0.88)), ease="inout",
      hold=0.25, tremble=0.8),
    K(0.5, OFFER, ease="inout"),
], loop=True, notes="X hold, the dare: the dory held out point-first, chin up, the crimson half-circle before him.")

X = Move(
    tap=Clip([
        # the 0.3 s drawback: spear hauled back past the hip, body coiled; thirty ghost spears level behind his
        K(0.18, S(lt=(-4, -48, 0), lt_p=(0, -0.78, 0), ut=(4, -12, 0), R=(0.5, 0.15, 0.75, 0.88), aim=(0, 0.05, -1),
                  one_hand=True, L=(0.15, 0.0, -1, 0.62), feet=lunge("L", 1.4)),
          ease="inout", label="gather", hold=0.12, tremble=1.8, sfx=[L_ + "thirty_spears"],
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.3, color="main")]),
        # the first stab: thirty ghost spears thrust with his, straight down the lane
        K(0.08, S(lt=(-26, 16, 0), lt_p=(0, -0.88, 0), ut=(-8, 10, 0), R=(0.05, 0.05, -1, 1), aim=(0, -0.04, -1),
                  one_hand=True, L=(-0.55, -0.15, 0.5, 0.75), feet=lunge("L", 1.8)),
          snap=0.2, hitstop=0.12, hit=(0.0, 0.08), label="release",
          fx=[FX("spikes", anchor="front", pattern="line", length=22, count=10, height=8, dur=1.0, color="main"),
              FX("cone", anchor="front", length=22, angle=24, dur=0.45, color="accent"),
              FX("burst", anchor="front", dist=6, size=2.2, count=22, dur=0.5, color="core", motif="star"),
              FX("flash", intensity=0.2, dur=0.1, color="core"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # the second: wrenched upward, he rises onto his toes and the lane launches 8 studs
        K(0.1, S(lt=(10, 6, 0), lt_p=(0, 0.15, 0), ut=(10, 4, 0), R=(0.15, 0.85, -0.45, 1), aim=(0, 0.85, -0.5),
                 one_hand=True, L=(-0.6, -0.3, 0.3, 0.8), feet=tiptoe(0.6)),
          snap=0.15, hitstop=0.16, tier="Heavy", hit=(0.0, 0.08),
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=88, spin=-1, width=2.2, dur=0.32, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=12, size=3.0, count=30, dur=0.8, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=14, radius=8, width=1.4, air=True, dur=0.5, color="second")]),
        # down off the toes, the spear still high: ready
        K(0.14, S(lt=(4, 6, 0), lt_p=(0, -0.25, 0), ut=(6, 4, 0), R=(0.2, 0.75, -0.5, 0.95), aim=(0, 0.8, -0.55),
                  one_hand=True, L=(-0.55, -0.35, 0.2, 0.8), feet=stand(0.65)), ease="inout", hold=0.06),
        Tail("MOLON LABE: the dory slammed upright at his side, the shield flung wide, head back."),
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, -0.62, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.45, -0.45, -0.35, 0.8),
                  aim=(0, 1, 0.05), one_hand=True, L=(-0.92, 0.35, -0.2, 0.95), feet=wide(1.05)),
          ease="out", hold=0.6, tremble=0.9, sfx=[L_ + "molon_labe"],
          fx=[FX("ring", anchor="feet", radius=22, width=1.8, count=3, dur=0.9, color="second"),
              FX("burst", anchor="head", size=2.0, count=26, dur=1.2, color="accent", motif="star"),
              FX("shake", intensity=0.3, dur=0.4)]),
        K(0.3, GUARD, ease="inout"),
    ], notes="The 0.3 s drawback, a lane of thirty spears, the launching rip (stage 1, 0.82 s); tail: the shout. The "
             "point-first offer is the hold (the dare)."),
    charge=X_DARE,
    strike=strike("line", knock="up", power=10, reach=22, width=8, launch=8),
    # the hold, the dare: thirty spears at once on the first enemy within 10 studs of his front
    release_strike=strike("cone", knock="back", power=16, reach=10, angle=120, stun=0.8),
    hold_fx=[FX("zone", anchor="front", dist=5, radius=10, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Fight in the Shade
C = Move(
    tap=Clip([
        # he looks up: the sky darkens with arrows
        K(0.2, S(lt=(6, -12, 0), lt_p=(0, -0.3, 0), ut=(8, 4, 0), head=(24, 0, 0), R=(0.4, 0.65, 0.15, 0.78),
                 aim=(0, 0.1, -1), one_hand=True, L=(-0.45, 0.45, -0.6, 0.7), feet=stand(0.75)),
          ease="inout", hold=0.06, sfx=[L_ + "arrow_hail"],
          fx=[FX("darken", intensity=0.35, dur=4.0),
              FX("hero", shape="rain", species="arrows", anchor="feet", dist=0, size=26, strike=0.6, dur=2.0,
                 color="main", color2="accent")]),
        # down on one knee, the aspis punched up overhead (the rim pops anyone in his face), the Three Hundred lock
        # their shields into a bronze roof
        K(0.24, S(lt=(-6, -12, 0), lt_p=(0, -1.05, 0), ut=(-4, 10, 0), head=(8, 0, 0), R=(0.55, -0.3, -0.35, 0.8),
                  aim=(0, 0.05, -1), one_hand=True, L=(0.0, 1, -0.18, 0.75), feet=kneel("R")),
          ease="inout", label="gather", hit=(0.0, 0.05), tier="Light", sfx=[L_ + "shield_lock"],
          fx=[FX("zone", anchor="feet", radius=22, dome=True, dur=3.0, color="main"),
              FX("shield", anchor="root", radius=22, dur=2.4, color="accent"),
              FX("ring", anchor="feet", radius=22, width=1.4, dur=0.6, color="second"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.4, color="accent", motif="spark")]),
        # the hail lands on the roof: he shudders under it
        K(0.12, S(lt=(-10, -12, 0), lt_p=(0, -1.12, 0), ut=(-8, 10, 0), head=(2, 0, 0), R=(0.55, -0.35, -0.35, 0.8),
                  aim=(0, 0.0, -1), one_hand=True, L=(0.0, 0.95, -0.22, 0.7), feet=kneel("R")),
          hitstop=0.08, sfx=[L_ + "arrow_patter"],
          fx=[FX("burst", anchor="head", size=2.4, count=24, dur=0.4, color="accent", motif="spark")]),
        K(0.14, S(lt=(-6, -12, 0), lt_p=(0, -1.05, 0), ut=(-4, 10, 0), head=(8, 0, 0), R=(0.55, -0.3, -0.35, 0.8),
                  aim=(0, 0.05, -1), one_hand=True, L=(0.0, 1, -0.18, 0.75), feet=kneel("R")), hold=0.22,
          tremble=1.0),
        Cut("Return Volley", window=1.5, reoffer=4.0,
            strike=strike("circle", knock="back", power=8, radius=40, at="Release", stagger=0.3),
            notes="Any time under the dome (1.5 s in the ready pose, then offered while the dome stands, 4 s in all): "
                  "rise and hurl every caught projectile back now as ghost spears at enemies within 40 studs. Not "
                  "recast: the dome throws them back by itself when it ends."),
        # up, the dory cocked back like a javelin, shield arm pointing the way
        K(0.22, S(lt=(8, -52, 0), lt_p=(0, -0.45, 0), ut=(6, -14, 0), R=(0.55, 0.45, 0.75, 0.95), aim=(0, 0.3, -1),
                  one_hand=True, L=(-0.2, 0.3, -1, 0.85), feet=lunge("L", 1.4)),
          ease="inout", label="release", hold=0.08, tremble=1.5,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.3, color="core")]),
        # the return volley: every caught arrow flies back as a glowing spear
        K(0.1, S(lt=(-24, 26, 0), lt_p=(0, -0.72, 0), ut=(-10, 14, 0), R=(0.1, 0.1, -1, 1), aim=(0, -0.1, -1),
                 one_hand=True, L=(-0.6, -0.4, 0.5, 0.8), feet=lunge("L", 1.85)),
          snap=0.2, hitstop=0.12, hit=True, payoff=True, mark="Release", sfx=[L_ + "volley"],
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=40, speed=150, trail=True, impact=True, color="accent"),
              FX("projectile", anchor="hand_r", size=2.6, range=36, speed=140, trail=True, color="main", delay=0.08),
              FX("projectile", anchor="hand_r", size=2.6, range=40, speed=130, trail=True, color="main", delay=0.16),
              FX("hero", shape="blade", species="spear", anchor="feet", dist=26, size=30, strike=0.35, dur=1.8,
                 color="accent", color2="second"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.14, S(lt=(-20, 20, 0), lt_p=(0, -0.7, 0), ut=(-8, 10, 0), R=(0.15, 0.05, -0.95, 0.95), aim=(0, -0.15, -1),
                  one_hand=True, L=(-0.55, -0.4, 0.45, 0.8), feet=lunge("L", 1.8)), hold=0.06),
        Tail("He comes back up behind the shield while the spears land."),
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 6, 0), R=(0.3, 0.6, -0.4, 0.8), aim=(0, -0.1, -1),
                 one_hand=True, L=(0.1, 0.25, -0.95, 0.6), feet=lunge("L", 1.4)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="feet", size=3.0, count=22, dur=1.4, color="second", motif="star")]),
    ], notes="Looks up at the arrows, kneels with the aspis punched up as the bronze dome locks (stage 1, 1.0 s); "
             "recast: Return Volley, the caught arrows hurled back now; tail: back behind the shield."),
    # stage 1: the aspis rim lift only nudges anyone in his face - a harmless window
    strike=strike("circle", knock="up", power=0, radius=6, centre=3, damage=False, note="the aspis rim lift"),
    # the hold's release rises straight into the volley
    release_strike=strike("circle", knock="back", power=8, radius=40, at="Release", stagger=0.3),
    hold_fx=[FX("zone", anchor="feet", radius=22, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=8, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Spear, Sword, Bare Hands
# The hold, skip straight to the hands: from the windup he lunges 24 studs, seizes the first enemy (a grab: beats
# block), pounds them three times, hauls them overhead and hurls them.
_HOLDING = dict(one_hand=True, L=(-0.1, 0.12, -1, 0.82))
V_HANDS = Clip([
    K(0, S(lt=(-10, -55, 0), lt_p=(0, -0.88, 0), ut=(0, -18, 0), R=(0.7, -0.1, 0.7, 0.95), aim=(0.55, 0.05, 0.8),
           one_hand=True, L=(-0.2, 0.0, -1, 0.62), feet=wide(1.1))),
    # the 24-stud lunge, both hands thrown open
    K(0.14, S(lt=(-30, -10, 0), lt_p=(0, -0.72, 0), ut=(-10, -4, 0), R=(0.3, 0.15, -0.9, 0.95), aim=(0.3, 0.6, 0.4),
              one_hand=True, L=(-0.2, 0.15, -1, 0.95), feet=lunge("L", 1.6)), ease="out", mark="VFX_Lunge",
      fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=3, color="accent")]),
    # SEIZED: the two ghost hands of amber light close
    K(0.1, S(lt=(-28, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), R=(0.2, 0.1, -1, 0.98), aim=(0.3, 0.6, 0.4),
             one_hand=True, L=(-0.2, 0.1, -1, 0.98), feet=lunge("L", 1.65)),
      snap=0.1, tier="Heavy", hitstop=0.16, hit=(0.0, 0.05), mark="GrabStart",
      fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=9, size=18, strike=0.2, dur=2.4,
             color="accent", color2="main"),
          FX("burst", anchor="hands", size=2.0, count=18, dur=0.5, color="accent", motif="star")]),
    # three pounds with the right fist, the left hand holding them on
    K(0.1, S(lt=(-18, -24, 0), lt_p=(0, -0.68, 0), ut=(-6, -14, 0), R=(0.55, 0.35, 0.3, 0.7), aim=(0, 0.3, -1),
             feet=lunge("L", 1.55), **_HOLDING), ease="inout"),
    K(0.07, S(lt=(-24, 10, 0), lt_p=(0, -0.74, 0), ut=(-8, 8, 0), R=(0.1, 0.15, -1, 1), aim=(0, 0.1, -1),
              feet=lunge("L", 1.6), **_HOLDING), snap=0.12, hitstop=0.06, hit=(0.0, 0.04),
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.35, color="accent", motif="spark")]),
    K(0.1, S(lt=(-18, -24, 0), lt_p=(0, -0.68, 0), ut=(-6, -14, 0), R=(0.55, 0.35, 0.3, 0.7), aim=(0, 0.3, -1),
             feet=lunge("L", 1.55), **_HOLDING), ease="inout"),
    K(0.07, S(lt=(-24, 10, 0), lt_p=(0, -0.74, 0), ut=(-8, 8, 0), R=(0.1, 0.15, -1, 1), aim=(0, 0.1, -1),
              feet=lunge("L", 1.6), **_HOLDING), snap=0.12, hitstop=0.06, hit=(0.0, 0.04),
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.35, color="accent", motif="spark")]),
    K(0.12, S(lt=(-16, -30, 0), lt_p=(0, -0.66, 0), ut=(-4, -18, 0), R=(0.6, 0.45, 0.35, 0.7), aim=(0, 0.35, -1),
              feet=lunge("L", 1.55), **_HOLDING), ease="inout", tremble=1.4),
    K(0.08, S(lt=(-26, 14, 0), lt_p=(0, -0.76, 0), ut=(-10, 10, 0), R=(0.05, 0.2, -1, 1), aim=(0, 0.1, -1),
              feet=lunge("L", 1.65), **_HOLDING), snap=0.15, hitstop=0.1, hit=(0.0, 0.05), sfx=[L_ + "bronze_clang"],
      fx=[FX("burst", anchor="hand_r", size=2.2, count=20, dur=0.45, color="core", motif="star"),
          FX("shake", intensity=0.35, dur=0.2)]),
    # hauled up overhead...
    K(0.26, S(lt=(16, 0, 0), lt_p=(0, -0.45, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.25, 1, 0.15, 0.95),
              aim=(0.2, 0.8, 0.5), one_hand=True, L=(-0.25, 1, 0.15, 0.95), feet=wide(1.0)), ease="inout", hold=0.1,
      tremble=1.5),
    # ...and hurled 45 studs on a spin
    K(0.32, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), R=(0.25, 0.0, -1, 1), aim=(0.2, 0.3, -1),
              one_hand=True, L=(-0.25, 0.0, -1, 1), feet=lunge("L", 1.7)), spin=-360,
      hitstop=0.2, tier="Heavy", hit=(-0.02, 0.12), payoff=True, mark=["GrabEnd", "Throw"],
      fx=[FX("cone", anchor="front", length=36, angle=40, dur=0.5, color="accent"),
          FX("burst", anchor="front", dist=10, size=4.0, count=40, dur=0.9, color="core", motif="star"),
          FX("shake", intensity=0.85, dur=0.45)]),
    K(0.3, S(lt=(2, -8, 0), lt_p=(0, -0.6, 0), ut=(8, 6, 0), head=(6, 0, 0), R=(0.85, -0.25, -0.35, 0.92),
             aim=(0.4, 0.7, -0.3), one_hand=True, L=(-0.85, -0.25, -0.35, 0.9), feet=lunge("L", 1.3)), ease="inout",
      hold=0.4, tremble=0.8),
], notes="V hold: from the windup, the 24-stud lunge, the seize, three pounds with the right fist, the haul overhead "
         "and the spinning hurl.")

V = Move(
    tap=Clip([
        # the 0.5 s windup: spear drawn far back at his right, body wound up low
        K(0.25, S(lt=(-10, -55, 0), lt_p=(0, -0.88, 0), ut=(0, -18, 0), R=(0.7, -0.1, 0.7, 0.95), aim=(0.55, 0.05, 0.8),
                  one_hand=True, L=(-0.2, 0.0, -1, 0.62), feet=wide(1.1)),
          ease="inout", label="gather", hold=0.25, tremble=2.0, sfx=[L_ + "spear_draw"],
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.5, color="accent"),
              FX("ring", anchor="feet", radius=18, width=1.2, dur=0.5, color="second")]),
        # SPEAR: one sweeping thrust round the front - the dory shatters into bronze splinters (launch 8)
        K(0.12, S(lt=(-20, 32, 0), lt_p=(0, -0.8, 0), ut=(-6, 16, 0), R=(-0.45, 0.0, -0.9, 1), aim=(-0.55, 0.0, -0.85),
                  one_hand=True, L=(-0.7, -0.25, 0.4, 0.7), feet=lunge("R", 1.5)),
          snap=0.2, hitstop=0.16, tier="Heavy", hit=(0.0, 0.08), sfx=[L_ + "dory_shatter"],
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=8, spin=1, width=2.6, dur=0.35, color="main",
                 particles=True),
              FX("cone", anchor="front", length=36, angle=60, dur=0.45, color="second"),
              FX("burst", anchor="front", dist=8, size=3.0, count=40, dur=0.8, color="accent", motif="rock"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.14, S(lt=(-14, 22, 0), lt_p=(0, -0.72, 0), ut=(-2, 10, 0), R=(-0.35, -0.2, -0.75, 0.95),
                  aim=(-0.5, -0.2, -0.8), one_hand=True, L=(-0.6, -0.3, 0.3, 0.7), feet=lunge("R", 1.45)), hold=0.05),
        Cut("Sword", window=0.6, on_hit=True,
            strike=strike("cone", knock="up", power=4, reach=18, angle=90),
            notes="On hit (0.6 s): up after them with the xiphos, four cuts in the air (the ghosts echo each across a "
                  "36-stud cone), landing ready."),
        # SWORD: up off the ground, blade cocked high
        K(0.18, S(lt=(4, -28, 0), lt_p=(0, 2.0, 0), ut=(4, -8, 0), R=(0.7, 0.7, 0.2, 0.9), aim=(0.4, 0.8, 0.2),
                  one_hand=True, L=(-0.6, 0.2, -0.5, 0.7), feet=air(0.6, 0.7), air=True), sfx=[L_ + "xiphos_draw"]),
        K(0.08, S(lt=(-10, 24, 0), lt_p=(0, 2.4, 0), ut=(-6, 14, 0), R=(-0.5, -0.4, -0.7, 1), aim=(-0.6, -0.5, -0.6),
                  one_hand=True, L=(-0.5, 0.3, 0.4, 0.7), feet=air(0.6, 0.8), air=True),
          hitstop=0.05, hit=True,
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=50, spin=-1, width=1.4, dur=0.2, color="second")]),
        K(0.09, S(lt=(-6, -26, 0), lt_p=(0, 2.5, 0), ut=(-2, -12, 0), R=(0.7, 0.5, -0.5, 1), aim=(0.7, 0.5, -0.5),
                  one_hand=True, L=(-0.4, -0.3, -0.6, 0.7), feet=air(0.6, 0.8), air=True),
          hitstop=0.05, hit=True,
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=-40, spin=1, width=1.4, dur=0.2, color="second")]),
        K(0.24, S(lt=(-8, 0, 0), lt_p=(0, 2.4, 0), R=(0.95, 0.05, -0.3, 1), aim=(1, 0.0, -0.3),
                  one_hand=True, L=(-0.95, 0.05, -0.2, 0.9), feet=air(0.6, 0.9), air=True), spin=-360,
          hit=(-0.18, 0.02),
          fx=[FX("slash", anchor="root", radius=12, arc=340, tilt=6, spin=-1, width=1.8, dur=0.3, color="second",
                 particles=True, delay=-0.2)]),
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, 0.6, 0), ut=(-10, 0, 0), R=(0.1, -0.6, -0.8, 1), aim=(0, -0.8, -0.6),
                  one_hand=True, L=(-0.5, 0.3, 0.3, 0.7), feet=air(0.5, 0.5), air=True),
          ease="in", hitstop=0.07, hit=(0.0, 0.06),
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=85, spin=-1, width=1.8, dur=0.25, color="main"),
              FX("burst", anchor="front", dist=6, size=2.0, count=20, dur=0.5, color="second", motif="spark")]),
        # down into a crouch, the sword dropped, both hands open: ready
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), R=(0.4, -0.3, -0.6, 0.85), aim=(0.3, -0.6, -0.5),
                  one_hand=True, L=(-0.4, -0.3, -0.6, 0.85), feet=lunge("L", 1.4)), ease="in", mark="Land", hold=0.06),
        Cut("Bare Hands", window=0.6, on_hit=True,
            strike=strike("point", knock="back", power=45, at="Throw", throw=45, wall_splat=True),
            notes="On hit (0.6 s): he lunges, seizes the target bare-handed, hauls them overhead and hurls them 45 "
                  "studs on a spin (60 in the Last Stand): wall-splat."),
        # BARE HANDS: lunging, both hands thrown open to seize - two ghost hands of amber light close
        K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), R=(0.2, 0.1, -1, 0.98), aim=(0.3, 0.6, 0.4),
                  one_hand=True, L=(-0.2, 0.1, -1, 0.98), feet=lunge("L", 1.65)),
          snap=0.1, tier="Heavy", hitstop=0.16, hit=(0.0, 0.05), mark="GrabStart", label="release",
          fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=9, size=18, strike=0.2, dur=1.6,
                 color="accent", color2="main"),
              FX("burst", anchor="hands", size=2.0, count=18, dur=0.5, color="accent", motif="star")]),
        # hauled up overhead...
        K(0.24, S(lt=(16, 0, 0), lt_p=(0, -0.45, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.25, 1, 0.15, 0.95),
                  aim=(0.2, 0.8, 0.5), one_hand=True, L=(-0.25, 1, 0.15, 0.95), feet=wide(1.0)), hold=0.1,
          tremble=1.5),
        # ...and hurled 45 studs on a spin
        K(0.32, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), R=(0.25, 0.0, -1, 1), aim=(0.2, 0.3, -1),
                  one_hand=True, L=(-0.25, 0.0, -1, 1), feet=lunge("L", 1.7)), spin=-360,
          hitstop=0.2, tier="Heavy", hit=(-0.02, 0.12), payoff=True, mark=["GrabEnd", "Throw"],
          fx=[FX("cone", anchor="front", length=36, angle=40, dur=0.5, color="accent"),
              FX("burst", anchor="front", dist=10, size=4.0, count=40, dur=0.9, color="core", motif="star"),
              FX("ring", anchor="front", dist=12, radius=14, width=2.4, dur=0.6, color="second"),
              FX("shake", intensity=0.85, dur=0.45)]),
        Tail("Chest heaving, arms wide: still standing."),
        K(0.3, S(lt=(4, -10, 0), lt_p=(0, -0.62, 0), ut=(8, 6, 0), head=(6, 0, 0), R=(0.85, -0.25, -0.35, 0.92),
                 aim=(0.4, 0.7, -0.3), one_hand=True, L=(-0.85, -0.25, -0.35, 0.9), feet=wide(1.05)), ease="inout",
          hold=0.4, tremble=0.8),
    ], notes="The 0.5 s windup and the spear sweep that shatters (stage 1, 0.88 s); recasts on hit: Sword, four cuts in "
             "the air; Bare Hands, the seize and the spinning hurl; tail: chest heaving."),
    release=V_HANDS,
    strike=strike("cone", knock="up", power=12, reach=18, angle=70, launch=8),
    # the hold: straight to the hands - lunge 24 studs, seize, three pounds, the 45-stud hurl
    release_strike=strike("point", knock="back", power=45, at="Throw", grab=True, pounds=3, throw=45,
                          wall_splat=True),
    release_motion=dash("VFX_Lunge", "GrabStart", 24),
    hold_fx=[FX("charge", anchor="hands", size=2.6, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.5, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Go Tell the Spartans
F = Move(
    tap=Clip([
        # he plants the dory and kneels before it, both hands on the shaft, head bowed; the epitaph begins to circle
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -1.3, 0), ut=(-4, 0, 0), head=(-20, 0, 0), R=(0.25, -0.1, -0.6, 0.62),
                 aim=(0.0, 1, 0.08), feet=kneel("R")), ease="inout", sfx=["leonidas/epitaph"],
          fx=[FX("darken", intensity=0.5, dur=7.0),
              FX("field", anchor="feet", radius=50, dur=6.5, color="second"),
              FX("ring", anchor="root", radius=7, width=0.6, count=3, air=True, dur=1.6, color="accent"),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.6, color="accent", motif="glyph")]),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -1.35, 0), ut=(-6, 0, 0), head=(-24, 0, 0), R=(0.25, -0.1, -0.6, 0.62),
                 aim=(0.0, 1, 0.08), feet=kneel("R")), ease="inout", label="gather", hold=0.8, tremble=0.6,
          fx=[FX("cyclone", anchor="root", radius=9, height=12, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=3.4, count=34, dur=1.4, color="accent", motif="glyph", delay=0.4)]),
        # bronze cracks run across him in amber light - two shudders
        K(0.12, S(lt=(6, 0, 0), lt_p=(0, -1.25, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.3, -0.05, -0.55, 0.65),
                  aim=(0.0, 1, 0.08), feet=kneel("R")), snap=0.15, hitstop=0.15, sfx=["leonidas/bronze_crack"],
          fx=[FX("burst", anchor="root", size=3.0, count=30, dur=0.5, color="accent", motif="rock"),
              FX("flash", intensity=0.3, dur=0.12, color="accent"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.14, S(lt=(-2, 0, 0), lt_p=(0, -1.3, 0), ut=(2, 0, 0), head=(-6, 0, 0), R=(0.3, -0.05, -0.55, 0.65),
                  aim=(0.0, 1, 0.08), feet=kneel("R")), hitstop=0.15,
          fx=[FX("cracks", anchor="feet", radius=14, dur=2.0, color="accent"),
              FX("burst", anchor="root", size=3.4, count=30, dur=0.5, color="accent", motif="rock")]),
        # every Spartan fuses into him: he rises as the bronze colossus, spear raised, shield flung wide
        K(0.6, S(lt=(8, 0, 0), lt_p=(0, 1.4, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.35, 0.92, 0.0, 1),
                 aim=(0.0, 1, -0.2), one_hand=True, L=(-0.85, 0.45, -0.2, 0.95), feet=air(0.45, 0.3), air=True),
          ease="inout", mark=["ModelSwap", "SuperArmorStart"], label="release", hold=0.3, tremble=1.2,
          fx=[FX("hero", shape="giant", species="colossus", anchor="feet", dist=0, size=44, strike=0.7, dur=4.0,
                 color="main", color2="second"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="accent"),
              FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.0, color="accent"),
              FX("lift", anchor="feet", radius=36, count=34, dur=1.6, color="second"),
              FX("flash", intensity=0.7, dur=0.3, color="core")]),
        # down onto one leg, the other knee hauled high, the spear held out to his right...
        K(0.3, S(lt=(4, -10, 0), lt_p=(0, -0.1, 0), ut=(6, 6, 0), R=(0.6, 0.55, -0.4, 0.88), aim=(0.3, -0.1, -1),
                 one_hand=True, L=(-0.3, 0.3, -0.9, 0.7), feet=one_leg("L"), legs=knee_lift("R")),
          ease="inout", hold=0.15, tremble=1.0),
        # ...and THE STAMP: a 50-stud shockwave of frost and ash
        K(0.14, S(lt=(-16, -12, 0), lt_p=(0, -0.78, 0), ut=(-8, -8, 0), R=(0.8, 0.2, -0.3, 0.92), aim=(0.75, -0.2, -0.6),
                  one_hand=True, L=(0.1, 0.1, -1, 0.7), feet=wide(1.15)),
          ease="in", hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"], sfx=["leonidas/colossus_stamp"],
          fx=[FX("ring", anchor="feet", radius=50, width=6.0, count=3, dur=1.1, color="main"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="accent"),
              FX("debris", anchor="feet", dist=0, count=26, size=2.4, dur=1.8),
              FX("burst", anchor="feet", size=6.0, count=50, dur=1.2, color="core", motif="snow"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # the colossus sweeps his spear across the whole front, right to left
        K(0.16, S(lt=(-18, 36, 0), lt_p=(0, -0.85, 0), ut=(-6, 14, 0), R=(-0.75, 0.0, -0.6, 1), aim=(-0.85, 0.0, -0.5),
                  one_hand=True, L=(-0.6, -0.2, 0.5, 0.7), feet=wide(1.2)),
          snap=0.15, hitstop=0.14, hit=True, mark="SuperArmorEnd@+0.2", hold=0.14,
          fx=[FX("slash", anchor="root", radius=26, arc=220, tilt=4, spin=1, width=3.6, dur=0.45, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=14, size=4.0, count=34, dur=1.0, color="second", motif="dust"),
              FX("shake", intensity=0.6, dur=0.35)]),
        Tail("The spear comes up through the front and the bronze king roars, spear high, crest streaming."),
        # the spear comes up through the front...
        K(0.2, S(lt=(-6, 10, 0), lt_p=(0, -0.65, 0), ut=(2, 6, 0), R=(-0.1, 0.65, -0.75, 0.9), aim=(-0.1, 0.7, -0.7),
                 one_hand=True, L=(-0.1, 0.2, -0.9, 0.65), feet=wide(1.1)), ease="inout"),
        # the bronze king roars, spear high, shield forward, crest streaming
        K(0.35, S(lt=(6, -20, 0), lt_p=(0, -0.45, 0), ut=(14, 8, 0), head=(16, 0, 0), R=(0.3, 0.95, 0.1, 1),
                  aim=(0, 0.6, -0.8), one_hand=True, L=(0.1, 0.3, -0.95, 0.7), feet=lunge("L", 1.3)),
          ease="inout", hold=0.8, tremble=1.3,
          fx=[FX("ring", anchor="feet", radius=30, width=3.0, count=2, dur=0.9, color="second"),
              FX("burst", anchor="head", size=3.0, count=30, dur=1.6, color="main", motif="ember"),
              FX("aura", anchor="root", size=2.4, dur=4.0, persist=True, color="accent")]),
        K(0.45, GUARD, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=1.8, color="second", motif="snow")]),
    ], notes="Kneels at the planted dory as the epitaph circles, cracks with amber light, rises a colossus, stamps, sweeps, roars."),
    strike=strike("circle", knock="back", power=20, at="VFX_Ultimate", radius=50),
    # the hold, the Last Hill: the hillock heaves up under him - no damage; enemies climbing it are slowed 30%
    release_strike=strike("circle", knock="up", power=0, at="VFX_Ultimate", radius=30, damage=False, slow=0.3),
    hold_fx=[FX("field", anchor="feet", radius=30, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== Awakening: The Stone Lion
AWAKEN = Clip([
    # at attention on the hill: dory upright at his side, shield at his chest, head bowed to the fallen
    K(0.6, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), head=(-16, 0, 0), R=(0.35, -0.6, -0.1, 0.85), aim=(0, 1, 0.02),
             one_hand=True, L=(0.25, 0.05, -0.65, 0.5), feet=stand(0.55)), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.4, dur=8.0), FX("aura", anchor="root", size=1.4, dur=1.6, color="second")]),
    # he sinks into the stone lion's crouch, both hands down like great paws, eyes up
    K(0.8, S(lt=(-32, 0, 0), lt_p=(0, -1.3, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.25, -0.75, -0.6, 0.92),
             aim=(-0.2, -0.1, -1), one_hand=True, L=(-0.25, -0.75, -0.6, 0.92), feet=squat(1.05)),
      ease="inout", hold=0.5, tremble=1.0, sfx=[SFX("leonidas/lion_roar", delay=0.6)],
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.8, color="second"),
          FX("charge", anchor="root", size=4.0, dur=1.6, color="main")]),
    # the prowl: weight rolls left, then right, a growl under the ground
    K(0.4, S(lt=(-30, 10, 8), lt_p=(-0.35, -1.25, 0), ut=(-8, 6, 0), head=(24, -8, 0), R=(0.3, -0.7, -0.6, 0.9),
             aim=(-0.2, -0.1, -1), one_hand=True, L=(-0.15, -0.8, -0.55, 0.9), feet=squat(1.05)), ease="inout",
      fx=[FX("ring", anchor="feet", radius=14, width=1.0, dur=0.6, color="second")]),
    K(0.4, S(lt=(-30, -10, -8), lt_p=(0.35, -1.25, 0), ut=(-8, -6, 0), head=(24, 8, 0), R=(0.15, -0.8, -0.55, 0.9),
             aim=(-0.2, -0.1, -1), one_hand=True, L=(-0.3, -0.7, -0.6, 0.9), feet=squat(1.05)), ease="inout",
      hold=0.2, fx=[FX("ring", anchor="feet", radius=18, width=1.2, dur=0.6, color="second")]),
    # THE ROAR: he rears up with arms flung wide and head thrown back - the mane of crimson light bursts out
    K(0.18, S(lt=(16, 0, 0), lt_p=(0, 0.1, 0), ut=(14, 0, 0), head=(22, 0, 0), R=(0.8, 0.6, -0.2, 1),
              aim=(0.5, 0.8, 0.0), one_hand=True, L=(-0.8, 0.6, -0.2, 1), feet=tiptoe(0.65)),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=["leonidas/lion_roar", "leonidas/payoff"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="beast", species="lion", anchor="feet", dist=0, size=28, strike=0.25, dur=3.6,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=9, height=140, dur=1.0, color="main"),
          FX("burst", anchor="head", size=5.0, count=54, dur=1.2, color="main", motif="ember"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="second"),
          FX("shake", intensity=1.1, dur=0.8)]),
    K(0.2, S(lt=(12, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(18, 0, 0), R=(0.85, 0.5, -0.15, 1),
             aim=(0.5, 0.8, 0.0), one_hand=True, L=(-0.85, 0.5, -0.15, 1), feet=wide(0.9)),
      hold=0.9, tremble=1.6, fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
    # the pounce: forward and up, both arms reaching out like claws
    K(0.36, S(lt=(-22, 0, 0), lt_p=(0, 2.6, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.3, 0.35, -1, 1), aim=(0, -0.2, -1),
              one_hand=True, L=(-0.3, 0.35, -1, 1), feet=air(0.6, 0.9), air=True), ease="out",
      fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main")]),
    # lands in the hoplite guard, the lion's roar rolling under his feet
    K(0.24, S(lt=(-26, -16, 0), lt_p=(0, -0.95, 0), ut=(-8, 8, 0), R=(0.3, 0.2, -0.95, 0.95), aim=(0, -0.35, -1),
              one_hand=True, L=(-0.15, 0.2, -1, 0.8), feet=lunge("L", 1.4)), ease="in", mark="Land", hitstop=0.1,
      fx=[FX("ring", anchor="feet", radius=24, width=2.4, dur=0.8, color="main"),
          FX("debris", anchor="feet", dist=0, count=14, size=1.6, dur=1.2)]),
    K(0.25, S(lt=(-14, -24, 0), lt_p=(0, -0.75, 0), ut=(-4, 10, 0), R=(0.35, 0.75, -0.35, 0.85), aim=(0, -0.15, -1),
              one_hand=True, L=(0.1, 0.1, -1, 0.6), feet=lunge("L", 1.3)), ease="inout"),
    K(0.3, GUARD, ease="inout", hold=0.7,
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="second", motif="rock")]),
], notes="At attention, sinks into a lion's crouch, prowls, rears roaring with a mane of light, pounces, lands in guard.")

# =========================================================================================== v5 extras
# Hold M1, the shield wall: he advances step-and-drag behind the raised aspis at 70% speed, the dory cocked over the rim.
_WALL = dict(lt=(-8, -24, 0), ut=(-6, 10, 0), head=(-6, -6, 0), R=(0.4, 0.78, 0.2, 0.8), aim=(-0.05, -0.22, -1),
             one_hand=True, L=(0.1, 0.32, -1, 0.62))
SHIELD_WALL = Extra("ShieldWall", Clip([
    K(0, S(lt_p=(0, -0.66, 0), feet={"L": (-0.3, 0.35, 0), "R": (0.3, -0.45, 0)}, **_WALL), mark="Footstep"),
    # the shield foot slides forward, low...
    K(0.24, S(lt_p=(0, -0.6, 0), feet={"L": (-0.3, 0.52, 0.2), "R": (0.3, -0.6, 0)}, **_WALL), ease="inout"),
    # ...and plants under the aspis
    K(0.2, S(lt_p=(0, -0.7, 0), feet={"L": (-0.3, 0.6, 0), "R": (0.3, -0.7, 0)}, **_WALL), ease="in",
      mark="Footstep", fx=[FX("ring", anchor="feet", radius=4, width=0.6, dur=0.35, color="second")]),
    # the back foot drags up behind him
    K(0.24, S(lt_p=(0, -0.62, 0), feet={"L": (-0.3, 0.45, 0), "R": (0.3, -0.52, 0.14)}, **_WALL), ease="inout"),
    K(0.2, S(lt_p=(0, -0.66, 0), feet={"L": (-0.3, 0.35, 0), "R": (0.3, -0.45, 0)}, **_WALL), ease="in"),
], loop=True, notes="Hold M1: the shield wall, step-and-drag behind the raised aspis, the dory cocked over the rim; "
                    "frontal hits feed the Three Hundred."), "m1_hold")

# Signature body tell below 100 Spartans, the Last Stand (upper body, over walking): shield clamped to the chest, the dory
# cocked high, the chest heaving.
_STAND = dict(lt=(-6, -22, 0), R=(0.45, 0.95, 0.25, 0.85), aim=(0.0, -0.28, -1), one_hand=True, feet=lunge("L", 1.1))
LAST_STAND = Extra("LastStand", Clip([
    K(0, S(ut=(8, 8, 0), head=(-6, 0, 0), L=(0.05, 0.0, -0.55, 0.38), **_STAND)),
    K(0.55, S(ut=(16, 6, 0), head=(-12, 0, 0), L=(0.05, 0.06, -0.55, 0.36), **_STAND), ease="inout", hold=0.1,
      tremble=1.0),
    K(0.55, S(ut=(8, 8, 0), head=(-6, 0, 0), L=(0.05, 0.0, -0.55, 0.38), **_STAND), ease="inout"),
], loop=True, mask="upper", notes="Below 100 Spartans (upper body loop): the shield clamped tight to his chest, the "
                                  "dory cocked high by the ear, the chest heaving."), "overlay")

# Passive, Each Shield Covers Two: an ally behind him is hit from his front; he punches the aspis out to cover them,
# braces, and glances back over his shoulder.
COVER_TWO = Extra("CoverTwo", Clip([
    K(0.12, S(lt=(-18, -40, 0), lt_p=(0, -0.72, 0), ut=(-6, -6, 0), head=(-2, 0, 0), R=(0.45, 0.6, 0.3, 0.8),
              aim=(-0.05, -0.1, -1), one_hand=True, L=(0.15, 0.15, -1, 0.95), feet=lunge("L", 1.4)),
      snap=0.12, sfx=["leonidas/bronze_clang"],
      fx=[FX("shield", anchor="front", dist=3, radius=6, dur=0.6, color="accent"),
          FX("burst", anchor="hand_l", size=1.8, count=16, dur=0.5, color="accent", motif="spark")]),
    # braced, he looks back at the man he is covering
    K(0.2, S(lt=(-14, -36, 0), lt_p=(0, -0.74, 0), ut=(-4, -2, 0), head=(4, -48, 0), R=(0.45, 0.62, 0.3, 0.8),
             aim=(-0.05, -0.1, -1), one_hand=True, L=(0.15, 0.15, -1, 0.92), feet=lunge("L", 1.4)),
      ease="inout", hold=0.15, tremble=1.2),
    K(0.3, GUARD, ease="inout"),
], notes="Passive: the aspis punched out and braced to cover the ally behind him, a glance back over his shoulder."),
    "passive")

# F form: the colossus's M1, a 26-stud spear sweep right to left across the whole front; 0.4 s stagger.
COLOSSUS_SWEEP = Extra("ColossusSweep", Clip([
    K(0.22, S(lt=(-6, -34, 0), lt_p=(0, -0.62, 0), ut=(2, -30, 0), head=(6, 20, 0), R=(0.85, 0.45, 0.1, 0.95),
              aim=(0.8, 0.2, 0.2), one_hand=True, L=(-0.35, 0.3, -0.85, 0.75), feet=wide(1.3)),
      ease="inout", hold=0.08, tremble=1.4, sfx=["leonidas/spear_draw"]),
    K(0.15, S(lt=(-20, 14, 0), lt_p=(0, -0.88, 0), ut=(-8, 40, 0), head=(10, -16, 0), R=(-0.75, 0.0, -0.55, 1),
              aim=(-0.9, -0.1, -0.4), one_hand=True, L=(0.3, -0.45, -0.35, 0.72), feet=wide(1.3)),
      snap=0.15, hitstop=0.14, hit=True, mark="ComboWindow@+0.16", sfx=["leonidas/colossus_stamp"],
      fx=[FX("slash", anchor="root", radius=26, arc=160, tilt=4, spin=1, width=3.4, dur=0.4, color="main",
             particles=True),
          FX("ring", anchor="feet", radius=10, width=1.6, dur=0.5, color="second"),
          FX("burst", anchor="front", dist=14, size=3.0, count=24, dur=0.8, color="second", motif="snow"),
          FX("shake", intensity=0.45, dur=0.3)]),
    K(0.28, S(lt=(-14, 12, 0), lt_p=(0, -0.78, 0), ut=(-4, 24, 0), head=(6, -8, 0), R=(-0.5, 0.15, -0.7, 0.95),
              aim=(-0.65, -0.05, -0.75), one_hand=True, L=(0.2, -0.2, -0.6, 0.7), feet=wide(1.3)),
      ease="inout", hold=0.12),
], notes="Colossus M1: the spear drawn far back to his right, then swept right to left across the whole front, "
         "26 studs, the turn in the chest."), "form", key="F",
    strike=strike("cone", knock="back", power=8, reach=26, angle=160, stagger=0.4))

KIT = Kit("Leonidas", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SHIELD_WALL, LAST_STAND, COVER_TWO, COLOSSUS_SWEEP],
          notes="v5: Z with the Heave recast; X re-cut to the drawback and launching rip with the dare as the hold; "
                "C with the Return Volley recast; V with the Sword and Bare Hands recasts; F with a tail; "
                "the shield wall, the Last Stand tell, the cover-two passive and the colossus sweep.")
