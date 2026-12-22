"""The One-Eyed Wanderer (God Tier, the spear that never misses, also his walking staff): the grey king who pays for
every power.

An old traveller's economy until the bargain is struck, then the whole sky answers: the spear thrown and caught, the
grey steed ridden, the Tree hung from, the shieldmaidens called by horn, the charms chanted.
v5: every hold is a payment (The Price of Wisdom): his free hand presses over the empty eye and blue rune-light pours
off him while he holds (each move's own Charge loop), and the natural second phases became recasts.
  M1   five-hit spear-and-staff string: a short high staff jab, a low jab at the knee, a spinning low sweep, a long
       one-handed spear thrust, and a reversed rune-lit butt-strike that knocks them 8 studs.
  Z    Thrown Over the Host: the javelin cocked (the shaft's runes whine: the warning), two crossover steps, the throw
       and a one-leg follow-through; he lands square watching it fly (stage 1). Recast Call It Home (on hit): he
       reaches back over his shoulder, the spear tears home through them and slaps into his palm; a twirl, the staff.
  X    Eight Hooves Over the Gate: a two-finger whistle (the mist puff shows the lane), a vault onto the grey steed,
       four galloping strides with the spear couched, a rearing sweep that knocks them up and a spinning dismount
       into a low landing (stage 1). Recast Whistle Him Round (on hit): a whistle over his shoulder and a chop of the
       spear: the riderless steed wheels back and tramples the risen down. Hold: the gate leap (X_Release).
  C    Nine Nights on the Windy Tree: down on one knee he drives the spear into the earth (the rune circle cracks
       open), wrenches it free and flings his fist up as the branch tears out 0.4 s later and hoists them; he holds
       them up (stage 1). Recast The Branch Whips Down (on hit): the fist dragged down to the ground. Hold: he hangs
       on the branch himself, sways three times on the wind, then drops and seizes the runes (C_Release).
  V    Choosers of the Slain: the horn (the gold rings, 0.8 s), the spear wheeled overhead to call the riders, raised
       and driven down twice as they dive (stage 1). Recast Name the Chosen: the spear swung onto the enemy he names
       and one two-handed drive as all nine strike them; the salute to the sky. Hold: the guard ring (V_Release).
  F    Song of the Eighteen Charms: the spear planted, both hands on it, head back through the 1.5 s windup; three
       runes carved in the air, the spear wheeled overhead as the stones rain, back to the planted chant. Game code
       loops F_Chant through the 9 s song, then plays F_Eighteenth: he rises with the spear held up in offering and
       hurls the Eighteenth down from the sky, then kneels in the blast, head bowed.
  Awaken  The Allfather on the High Seat: seated on the high seat, a hand over his missing eye; he lowers it and the
       eye burns like a star, spreads his arms for the ravens, stands and strikes the spear-butt down, and turns a slow
       full circle looking over all nine worlds.
  Extras  RavenSend (passive: Thought flown off his forearm), F_Chant (loop), F_Eighteenth (outcome).
"""
import math

from powers_v4_lib import *  # noqa: F401,F403


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


def stand_l(x=-0.2, z=0.0):
    """On the left foot only; the right leg is posed by `legs`."""
    return {"L": (x, z, 0), "R": (0.45, z + 0.6, 0.8, -25)}


GUARD = S(lt=(-6, 20, 0), lt_p=(0, -0.45, 0), ut=(0, 6, 0), R=(0.3, -0.3, -0.8, 0.72), aim=(0, 0.2, -1),
          feet=lunge("L", 1.0))
STAFF = S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.35, -0.25, -0.35, 0.6),
          aim=(0.05, 1, 0.05), one_hand=True, L=(-0.3, -0.85, 0.05, 0.9), feet=stand(0.6))   # leaning on his staff
# riding the eight-legged steed: thighs forward and splayed round its barrel, shins hanging
RIDE = {"RightUpperLeg": (62, 0, 26), "RightLowerLeg": (-75, 0, 0), "RightFoot": (-10, 0, 0),
        "LeftUpperLeg": (62, 0, -26), "LeftLowerLeg": (-75, 0, 0), "LeftFoot": (-10, 0, 0)}

# =========================================================================================== M1: spear-and-staff string
M1 = [
    # 1. a short, high staff jab off the front foot
    Clip([
        K(0.1, S(lt=(2, 25, 0), lt_p=(0, -0.35, 0), ut=(4, 8, 0), R=(0.35, -0.2, -0.4, 0.62), aim=(0, 0.3, -1),
                 feet=lunge("L", 0.9))),
        K(0.07, S(lt=(-10, 18, 0), lt_p=(0, -0.45, 0), ut=(-4, 4, 0), R=(0.25, 0.15, -0.95, 0.95), aim=(0, 0.25, -1),
                  feet=lunge("L", 1.25)), snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="tip", size=1.0, count=10, dur=0.3, color="main", motif="dust"),
              FX("ring", anchor="tip", radius=4, dur=0.3, width=0.6, air=True, color="second")]),
        K(0.14, S(lt=(-4, 22, 0), lt_p=(0, -0.4, 0), ut=(0, 6, 0), R=(0.3, -0.05, -0.7, 0.75), aim=(0, 0.25, -1),
                  feet=lunge("L", 1.2)), hold=0.1),
    ], notes="A short high staff jab."),
    # 2. down low, a jab at the knee from a crouch
    Clip([
        K(0.1, S(lt=(-10, -20, 0), lt_p=(0, -0.55, 0), ut=(-4, -10, 0), R=(0.4, -0.25, -0.3, 0.6),
                 aim=(0, -0.3, -1), feet=lunge("R", 1.0))),
        K(0.07, S(lt=(-26, -25, 0), lt_p=(0, -0.85, 0), ut=(-10, -10, 0), head=(10, 0, 0), R=(0.2, -0.45, -0.85, 0.95),
                  aim=(0, -0.5, -0.85), feet=lunge("R", 1.45)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="tip", size=1.0, count=10, dur=0.3, color="main", motif="dust"),
              FX("slash", anchor="root", radius=8, arc=60, tilt=-20, spin=1, width=0.8, dur=0.18, color="second")]),
        K(0.15, S(lt=(-20, -22, 0), lt_p=(0, -0.8, 0), ut=(-8, -8, 0), R=(0.25, -0.4, -0.7, 0.85),
                  aim=(0, -0.45, -0.9), feet=lunge("R", 1.4)), hold=0.1),
    ], notes="A low jab at the knee from a crouch."),
    # 3. a full turn to the right, the spear swept round flat at shin height
    Clip([
        K(0.11, S(lt=(-14, 30, 0), lt_p=(0, -0.6, 0), ut=(-4, 20, 0), R=(-0.4, -0.3, -0.7, 0.8), aim=(-0.8, -0.3, -0.5),
                  feet=wide(0.9)),
          fx=[FX("slash", anchor="root", radius=11, arc=350, tilt=-6, spin=-1, width=1.4, dur=0.3, color="main",
                 particles=True, delay=0.05)]),
        K(0.26, S(lt=(-18, -10, 0), lt_p=(0, -0.65, 0), ut=(-6, -10, 0), R=(0.8, -0.35, -0.4, 0.95), aim=(1, -0.35, -0.2),
                  feet=wide(0.95)), spin=-360, hit=(-0.18, 0.04), mark="ComboWindow@+0.1"),
        K(0.1, S(lt=(-16, -26, 0), lt_p=(0, -0.8, 0), ut=(-4, -12, 0), R=(0.7, -0.4, -0.2, 0.9), aim=(0.9, -0.3, 0.3),
                 feet=wide(1.05)), hitstop=0.05,
          fx=[FX("burst", anchor="feet", size=1.4, count=12, dur=0.4, color="second", motif="dust")]),
        K(0.14, S(lt=(-10, -20, 0), lt_p=(0, -0.7, 0), R=(0.6, -0.35, -0.2, 0.85), aim=(0.8, -0.25, 0.4),
                  feet=wide(1.05)), hold=0.06),
    ], notes="A full turn to the right with the spear swept flat at shin height."),
    # 4. the long thrust: one hand, the whole body behind it, the left arm flung back
    Clip([
        K(0.13, S(lt=(4, 30, 0), lt_p=(0, -0.4, 0), ut=(6, 10, 0), R=(0.45, 0.05, 0.3, 0.55), aim=(0, 0.05, -1),
                  one_hand=True, L=(-0.3, 0.1, -0.85, 0.85), feet=lunge("L", 0.8)), hold=0.05, tremble=1.0),
        K(0.08, S(lt=(-30, 10, 0), lt_p=(0, -0.75, 0), ut=(-10, -10, 0), head=(14, 0, 0), R=(0.05, 0.0, -1, 0.97),
                  aim=(0, 0, -1), one_hand=True, L=(-0.6, 0.25, 0.6, 0.9), feet=lunge("L", 1.8)),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("beam", anchor="tip", length=22, width=3.5, dur=0.3, color="second"),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.4, color="main", motif="glyph")]),
        K(0.16, S(lt=(-24, 10, 0), lt_p=(0, -0.7, 0), ut=(-8, -6, 0), R=(0.1, -0.05, -0.95, 0.92), aim=(0, -0.05, -1),
                  one_hand=True, L=(-0.6, 0.1, 0.6, 0.85), feet=lunge("L", 1.75)), hold=0.1),
    ], notes="A long one-handed spear thrust with the body flat behind it."),
    # 5. the spear swung point-up behind him: its rune-lit butt driven up and into them (knocks 8 studs)
    Clip([
        K(0.15, S(lt=(6, 35, 0), lt_p=(0, -0.4, 0), ut=(6, 18, 0), R=(0.5, -0.15, 0.2, 0.62), aim=(0.5, 0.6, 0.6),
                  feet=lunge("L", 1.0)), hold=0.05,
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.25, color="second")]),
        K(0.09, S(lt=(-16, -30, 0), lt_p=(0, -0.7, 0), ut=(-8, -14, 0), head=(8, 0, 0), R=(0.15, 0.05, -0.95, 0.85),
                  aim=(0.2, 0.85, 0.5), feet=lunge("L", 1.55)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=4, size=2.0, count=20, dur=0.5, color="second", motif="glyph"),
              FX("ring", anchor="front", dist=4, radius=8, dur=0.45, width=1.4, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.18, S(lt=(-10, -20, 0), lt_p=(0, -0.6, 0), ut=(-4, -8, 0), R=(0.4, -0.3, -0.6, 0.75),
                  aim=(0.6, 0.2, -0.7), feet=lunge("L", 1.45)), hold=0.12),
    ], notes="The spear reversed: a rune-lit butt-strike stepping through; knocks 8 studs."),
]


# =========================================================================================== The Price of Wisdom
# Holding any move is a payment, not a charge: the free left hand presses over the empty eye, the head bows, and blue
# rune-light pours off him (each move's hold_fx) while the rune-drain hisses. Built from each move's own gather pose so
# the move still reads; the loop ends on its first pose.
EYE = (0.22, 0.85, -0.45, 0.42)        # the free hand pressed over the empty eye


def pay_loop(g, what):
    a = tweak(g, L=EYE, one_hand=True, head_add=(-12, 0, 0))
    b = tweak(a, lt_p_add=(0, -0.08, 0), ut_add=(-6, 0, 0), head_add=(-6, 0, 0))
    return Clip([K(0, a, mark="VFX_ChargeLoop", sfx=["one_eyed_wanderer/rune_drain"]),
                 K(0.45, b, ease="inout", hold=0.2, tremble=2.0),
                 K(0.45, a, ease="inout", hold=0.1)], loop=True,
                notes=f"The price paid ({what}): the free hand pressed over the empty eye, head bowed, rune-light "
                      "pouring off him; a slow breath in and out.")


def rune_light(color):
    """hold_fx: the paid health leaving him as blue rune-light."""
    return [FX("lift", anchor="feet", radius=4, count=14, dur=0.4, loop=True, color=color),
            FX("burst", anchor="head", size=1.0, count=6, dur=0.4, loop=True, color=color, motif="glyph")]


# =========================================================================================== Z: Thrown Over the Host
# Stage 1 (lock ~1.2 s): the javelin cocked (the shaft's runes light with a homing whine: the warning), two crossover
# steps, the throw at ~0.74 s (110 studs, homing) and a one-leg follow-through; he lands square watching it fly.
# Recast (0.8 s, on hit): Call It Home - he reaches back and the spear tears home through the target to his palm
# (Payoff on a Given or hoisted target). Skipped, the spear finishes its flight and comes back on its own.
Z_COCK = S(lt=(6, -35, 0), lt_p=(0, -0.4, 0), ut=(4, -10, 0), head=(0, 6, 0),
           R=turned(-45, (0.5, 0.4, 0.6, 0.85)), aim=(0, 0.3, -1), one_hand=True,
           L=(-0.15, 0.25, -1, 0.95), feet=wide(1.0, 0.45))
Z = Move(
    tap=Clip([
        # the javelin cocked: turned side-on, weight back, the left hand sighting the target; the runes whine awake
        K(0.24, Z_COCK, ease="inout", label="gather", hold=0.12, tremble=1.4,
          sfx=["one_eyed_wanderer/spear_whine"],
          fx=[FX("charge", anchor="tip", size=2.2, dur=0.5, color="second"),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.5, color="main", motif="glyph")]),
        # two crossover steps of the run-up
        K(0.13, S(lt=(4, -45, 0), lt_p=(0, -0.2, 0), ut=(2, -10, 0), head=(0, 10, 0),
                  R=turned(-55, (0.5, 0.42, 0.6, 0.87)), aim=(0, 0.3, -1), one_hand=True,
                  L=(-0.1, 0.2, -1, 0.9), feet=lunge("R", 0.8)), ease="inout", label="release"),
        K(0.12, S(lt=(10, -40, 0), lt_p=(0, -0.45, 0), ut=(8, -12, 0), head=(-4, 12, 0),
                  R=turned(-52, (0.45, 0.5, 0.6, 0.9)), aim=(0, 0.35, -1), one_hand=True,
                  L=(-0.1, 0.3, -1, 0.9), feet=wide(1.1, 0.5)), ease="inout"),
        # the throw: the arm comes over the top and the whole body whips round behind it; it flies 110 studs, homing
        K(0.06, S(lt=(-6, -10, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), R=(0.4, 0.8, 0.25, 0.95), aim=(0, 0.3, -1),
                  one_hand=True, L=(-0.5, -0.1, 0.1, 0.8), feet=lunge("L", 1.3)), ease="in"),
        K(0.07, S(lt=(-26, 30, 0), lt_p=(0, -0.65, 0), ut=(-10, 15, 0), head=(14, 0, 0), R=(0.05, 0.2, -1, 0.97),
                  aim=(0, 0.05, -1), one_hand=True, L=(-0.6, -0.3, 0.45, 0.85), feet=lunge("L", 1.6)),
          tier="Medium", hit=(0.15, 0.4), mark=["Release", "PropDetach"],
          fx=[FX("projectile", anchor="tip", size=3.0, range=110, speed=110, trail=True, impact=True,
                 color="second"),
              FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.5, color="main", motif="glyph"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # follow-through up onto the front foot, the back leg swinging up behind
        K(0.16, S(lt=(-34, 22, 0), lt_p=(0, -0.25, 0), ut=(-10, 10, 0), head=(16, 0, 0), R=(-0.4, -0.5, -0.7, 0.9),
                  one_hand=True, L=(-0.55, 0.0, 0.6, 0.85), feet=stand_l(-0.55, -1.1),
                  legs={"RightUpperLeg": (-45, 0, 6), "RightLowerLeg": (-40, 0, 0)}), hold=0.14),
        # he sets the foot down and stands square, the right palm open at his shoulder, watching it fly
        K(0.16, S(lt=(2, 10, 0), lt_p=(0, -0.25, 0), ut=(6, 6, 0), head=(-4, 0, 0), R=(0.55, 0.1, -0.15, 0.55),
                  one_hand=True, L=(-0.45, -0.75, 0.15, 0.85), feet=stand(0.75)), ease="inout"),
        Cut("Call It Home", window=0.8, on_hit=True,
            strike=strike("line", knock="pull", power=8, reach=110, width=5, origin="spear"),
            notes="He reaches back over his shoulder: the spear turns in the air and tears home through whoever it "
                  "hit (Medium, Payoff on a Given or hoisted target), pulling them toward him, and slaps into his "
                  "palm. Skip it and the spear finishes its homing flight and comes back on its own (a Light return "
                  "hit), leaving his hands free at once."),
        # he reaches back over his shoulder, palm open...
        K(0.14, S(lt=(6, -15, 0), lt_p=(0, -0.2, 0), ut=(8, -10, 0), head=(-4, 0, 0), R=(0.45, 0.55, 0.65, 0.9),
                  aim=(0, 0.3, -1), one_hand=True, L=(-0.4, -0.5, -0.4, 0.7), feet=stand(0.75)), ease="inout",
          fx=[FX("beam", anchor="hand_r", length=40, width=1.6, dur=0.2, color="second")]),
        # ...and the spear slaps into it
        K(0.08, S(lt=(-6, -10, 0), lt_p=(0, -0.4, 0), ut=(-2, -6, 0), R=(0.5, 0.35, 0.55, 0.85), aim=(0.1, 0.2, -1),
                  one_hand=True, L=(-0.4, -0.5, -0.4, 0.7), feet=stand(0.8)),
          snap=0.15, tier="Medium", payoff=True, hit=True, mark="PropAttach", sfx=["one_eyed_wanderer/spear_catch"],
          fx=[FX("burst", anchor="hand_r", size=1.8, count=18, dur=0.5, color="second", motif="glyph"),
              FX("ring", anchor="hand_r", radius=5, dur=0.4, width=0.8, air=True, color="main")]),
        # a twirl over his head
        K(0.18, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.2, 0.95, -0.15, 0.85), aim=(1, 0.05, 0.1),
                  one_hand=True, L=(-0.4, -0.6, -0.1, 0.7), feet=stand(0.7))),
        K(0.16, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.2, 0.95, -0.15, 0.85), aim=(0.1, 0.05, -1),
                  one_hand=True, L=(-0.4, -0.6, -0.1, 0.7), feet=stand(0.7)), ease="linear"),
        # the spear brought down out of the twirl in front of him...
        K(0.12, S(lt=(2, 0, 0), lt_p=(0, -0.18, 0), ut=(4, 0, 0), R=(0.3, 0.2, -0.45, 0.65), aim=(0.05, 0.6, -0.8),
                  one_hand=True, L=(-0.4, -0.6, -0.1, 0.7), feet=stand(0.7)), ease="inout"),
        Tail("He plants the spear beside him and leans on it like a staff."),
        K(0.26, STAFF, ease="in", hold=0.5,
          fx=[FX("ring", anchor="feet", radius=8, dur=0.6, width=1.0, color="second"),
              FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="main", motif="dust")]),
    ], notes="Javelin cocked, two crossover steps, the throw, a one-leg follow-through, standing square; recast: reach "
             "back and catch it as it tears home; a twirl, the staff."),
    strike=strike("line", knock="back", power=10, reach=110, width=5, homing=True, returns=True),
    release_strike=strike("circle", knock="down", power=10, radius=25, origin="target", given=5),
    hold_fx=[FX("zone", anchor="front", dist=40, radius=25, dur=0.4, loop=True, runes=True, color="second"),
             FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main")] + rune_light("second"),
)
Z.charge = pay_loop(Z_COCK, "6%")

# =========================================================================================== X: Eight Hooves Over the Gate
# Stage 1 (lock ~1.28 s): a two-finger whistle (the mist puff down the lane: the warning), a vault onto the grey steed,
# four galloping strides (trampling from ~0.54 s), a rearing sweep at ~1.02 s that knocks the line 6 studs up, and a
# spinning dismount into a low landing. Recast (0.7 s, on hit): Whistle Him Round - the riderless steed wheels back and
# its hooves come down on the risen (Payoff on airborne). Skipped, they stay up for Z and C (the design's combo).
WHISTLE = S(lt=(4, 10, 0), lt_p=(0, -0.1, 0), ut=(6, 6, 0), head=(-4, 0, 0), R=(0.45, -0.3, -0.25, 0.6),
            aim=(0, 1, 0.1), one_hand=True, L=(0.1, 0.75, -0.55, 0.45), feet=stand(0.7))
VAULT = S(lt=(-10, 0, 0), lt_p=(0, 2.0, 0), ut=(-4, 0, 0), R=(0.45, 0.4, -0.3, 0.8), aim=(0, 1, -0.3),
          one_hand=True, L=(-0.3, -0.3, -0.7, 0.7), feet=air(0.6, 1.0), air=True)
STRIDE_LO = S(lt=(-22, 0, 0), lt_p=(0, 1.4, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.35, -0.2, -0.85, 0.8),
              aim=(0, 0.02, -1), one_hand=True, L=(-0.15, -0.25, -0.7, 0.6), legs=RIDE, air=True)
STRIDE_HI = S(lt=(-12, 0, 0), lt_p=(0, 1.9, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.35, -0.15, -0.85, 0.8),
              aim=(0, 0.08, -1), one_hand=True, L=(-0.15, -0.2, -0.7, 0.6), legs=RIDE, air=True)
DISMOUNT = S(lt=(-4, 0, 0), lt_p=(0, 2.4, 0), ut=(0, 0, 0), R=(0.8, 0.3, -0.2, 0.9), aim=(1, 0.3, 0),
             one_hand=True, L=(-0.8, 0.3, -0.2, 0.9), feet=air(0.6, 0.8), air=True)
LOW_LAND = S(lt=(-16, 20, 0), lt_p=(0, -0.85, 0), ut=(-4, 6, 0), R=(0.3, -0.35, -0.8, 0.75), aim=(0, 0.1, -1),
             feet=lunge("L", 1.3))
X = Move(
    tap=Clip([
        # a whistle, two fingers at his lips, the spear upright: the grey steed bursts out of the mist
        K(0.18, WHISTLE, ease="inout", label="gather", hold=0.1, tremble=0.8, sfx=["one_eyed_wanderer/whistle"],
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=14, strike=0.36, dur=2.6,
                 color="rim", color2="main"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=1.0, color="rim", motif="smoke"),
              FX("burst", anchor="front", dist=30, size=4.0, count=20, dur=0.6, color="rim", motif="smoke")]),
        # he vaults up onto its back
        K(0.14, VAULT, label="release", mark="IFrameStart"),
        # four galloping strides, the spear couched like a lance, trampling the line
        K(0.12, STRIDE_LO, ease="in", hit=(0.0, 0.42), mark=["VFX_Dash", "IFrameEnd"],
          sfx=["one_eyed_wanderer/hooves"],
          fx=[FX("trail", anchor="root", dur=0.7, width=4.0, afterimages=6, color="rim"),
              FX("burst", anchor="feet", size=1.6, count=12, dur=0.4, color="main", motif="glyph")]),
        K(0.12, STRIDE_HI, ease="out"),
        K(0.12, tweak(STRIDE_LO, lt=(-24, 0, 0), aim=(0, 0.0, -1)), ease="in",
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.4, color="main", motif="glyph")]),
        K(0.12, STRIDE_HI, ease="out"),
        # the last stride rears: the lance swept up, every one in the path knocked into the air
        K(0.12, S(lt=(16, 0, 0), lt_p=(0, 2.4, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.4, 0.75, -0.45, 0.95),
                  aim=(0, 0.8, -0.6), one_hand=True, L=(-0.3, -0.1, -0.7, 0.6), legs=RIDE, air=True),
          ease="in", tier="Medium", hit=True, mark="VFX_Dismount",
          fx=[FX("burst", anchor="front", dist=6, size=2.6, count=26, dur=0.7, color="second", motif="glyph"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="rim"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he leaps off with a spinning dismount...
        K(0.16, DISMOUNT, spin=-360,
          fx=[FX("slash", anchor="root", radius=10, arc=340, tilt=10, spin=-1, width=1.6, dur=0.3, color="rim",
                 delay=-0.14)]),
        # ...and lands low in a spear guard
        K(0.1, LOW_LAND, ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=9, dur=0.5, width=1.4, color="main"),
              FX("burst", anchor="feet", size=2.4, count=18, dur=1.4, color="rim", motif="smoke")]),
        Cut("Whistle Him Round", window=0.7, on_hit=True,
            strike=strike("line", knock="down", power=8, reach=60, width=8, origin="steed"),
            notes="A whistle over his shoulder and a chop of the spear: the riderless steed wheels and gallops back "
                  "through the lane, its hooves bringing down everyone it knocked up (Medium, Payoff on airborne). "
                  "Skip it to leave them 6 studs up for the Z spear and the C hoist (the design's combo)."),
        # he whistles over his shoulder from the guard...
        K(0.14, S(lt=(-10, 25, 0), lt_p=(0, -0.6, 0), ut=(-2, 20, 0), head=(-6, 60, 0), R=(0.3, -0.35, -0.8, 0.75),
                  aim=(0, 0.1, -1), one_hand=True, L=(0.1, 0.75, -0.55, 0.45), feet=lunge("L", 1.2)), ease="inout",
          sfx=["one_eyed_wanderer/whistle"],
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="rim", motif="smoke")]),
        # ...and chops the spear down: the steed thunders back through the lane
        K(0.08, S(lt=(-24, 10, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.3, -0.55, -0.7, 0.85),
                  aim=(0, -1, -0.25), one_hand=True, L=(-0.6, 0.2, 0.5, 0.85), feet=lunge("L", 1.4)),
          snap=0.2, tier="Medium", payoff=True, hit=True, hold=0.12, sfx=["one_eyed_wanderer/hooves"],
          fx=[FX("trail", anchor="root", dur=0.6, width=5.0, afterimages=8, color="rim"),
              FX("burst", anchor="front", dist=20, size=3.0, count=26, dur=0.8, color="rim", motif="smoke"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="second"),
              FX("shake", intensity=0.5, dur=0.3)]),
        Tail("He rises into a low spear guard while the grey steed fades into mist."),
        K(0.3, GUARD, ease="inout", hold=0.4),
    ], notes="A whistle, a vault onto the grey steed, four galloping strides with a couched lance, a rearing sweep, a "
             "spinning dismount; recast: whistle the steed round to ride them down; a low guard."),
    strike=strike("line", knock="up", power=10, reach=60, width=8, launch=6),
    motion=dash("VFX_Dash", "VFX_Dismount", 60),
    release_strike=strike("circle", knock="none", power=10, at="Impact", radius=15, root=1.0),
    release_motion=leap("VFX_Dash", "Impact", 70, 45),
    hold_fx=[FX("burst", anchor="feet", size=1.2, count=6, dur=0.4, loop=True, color="rim", motif="smoke"),
             FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="main")] + rune_light("second"),
)
X.charge = pay_loop(WHISTLE, "6%")
# Hold (rune): the steed clears the gate - mounted, it gathers on its haunches and leaps 45 studs high, coming down up
# to 70 studs away with an eight-hoof stamp (15 studs, root 1 s); he spins off into the guard. The Move's dash motion
# (VFX_Dash -> VFX_Dismount) carries him forward; the arc's height is game code (one motion per Move).
X.release = Clip([
    K(0, WHISTLE),
    K(0.16, VAULT, mark="IFrameStart"),
    # the steed gathers on its haunches, he leans low over its neck with the spear couched
    K(0.2, S(lt=(-28, 0, 0), lt_p=(0, 1.2, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.35, -0.25, -0.85, 0.8),
             aim=(0, -0.05, -1), one_hand=True, L=(-0.15, -0.3, -0.7, 0.6), legs=RIDE, air=True), ease="in",
      label="release", hold=0.12, tremble=1.4,
      fx=[FX("burst", anchor="feet", size=2.4, count=20, dur=0.6, color="second", motif="glyph")]),
    # the gate leap: up and over, the lance raised, a ghostly blue arc behind
    K(0.42, S(lt=(14, 0, 0), lt_p=(0, 3.7, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.4, 0.7, -0.5, 0.95),
              aim=(0, 0.8, -0.6), one_hand=True, L=(-0.5, 0.3, -0.35, 0.75), legs=RIDE, air=True), ease="out",
      mark=["VFX_Dash", "IFrameEnd"], sfx=["one_eyed_wanderer/hooves"],
      fx=[FX("trail", anchor="root", dur=1.2, width=5.0, afterimages=8, color="second"),
          FX("ring", anchor="root", radius=10, dur=0.6, width=1.4, air=True, color="rim")]),
    K(0.3, S(lt=(-18, 0, 0), lt_p=(0, 3.4, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.35, -0.1, -0.85, 0.85),
             aim=(0, -0.4, -0.9), one_hand=True, L=(-0.3, 0.2, -0.6, 0.7), legs=RIDE, air=True), ease="inout",
      fx=[FX("ring", anchor="front", dist=20, radius=15, dur=0.4, width=1.6, color="second")]),
    # the eight-hoof stamp: 15 studs, rooted 1 s
    K(0.14, S(lt=(-30, 0, 0), lt_p=(0, 1.3, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.3, -0.45, -0.8, 0.9),
              aim=(0, -0.7, -0.7), one_hand=True, L=(-0.3, -0.2, -0.7, 0.6), legs=RIDE, air=True),
      ease="in", tier="Heavy", hit=True, mark=["VFX_Dismount", "Impact"], sfx=["one_eyed_wanderer/gate_stamp"],
      fx=[FX("ring", anchor="feet", radius=15, dur=0.6, width=2.4, count=2, color="second"),
          FX("cracks", anchor="feet", radius=15, dur=1.4, color="second"),
          FX("burst", anchor="feet", size=3.0, count=30, dur=0.8, color="rim", motif="glyph"),
          FX("shake", intensity=0.8, dur=0.4)]),
    K(0.2, DISMOUNT, spin=-360),
    K(0.1, LOW_LAND, ease="in", mark="Land"),
    K(0.3, GUARD, ease="inout", hold=0.3),
], notes="Hold (rune): vault on, the steed gathers and clears the gate in a high leap, an eight-hoof stamp, a "
         "spinning dismount into the guard.")

# =========================================================================================== C: Nine Nights on the Windy Tree
# Stage 1 (lock ~1.0 s): down on one knee, the spear driven into the earth (the rune circle cracks open: the warning),
# wrenched free, and his fist flung up as the branch tears out 0.4 s later and hoists everyone within 10 studs 10 studs
# up (1 s); he holds them up there. Recast (0.7 s, on hit): The Branch Whips Down - the fist dragged down to the earth
# and the branch slams them (Payoff on the hoisted). Skipped, they hang the full 1 s, helpless for the spear.
KNEEL_DRIVE = S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.15, -0.3, -0.75, 0.7),
                aim=(0, -1, -0.15), feet=kneel("R"))
FIST_UP = S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.4, -0.35, -0.25, 0.6),
            aim=(0.1, 0.8, -0.5), one_hand=True, L=(-0.15, 0.92, -0.3, 0.9), feet=stand(0.75))
SEIZE = S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(14, 0, 0), L=(-0.2, -1, -0.45, 0.95),
          R=(0.5, -0.4, 0.0, 0.75), aim=(0.1, -1, -0.2), one_hand=True, feet=squat(1.15))
RUNE_FIST = S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), L=(-0.1, 0.6, -0.65, 0.55),
              R=(0.35, -0.25, -0.35, 0.6), aim=(0.05, 1, 0.05), one_hand=True, feet=stand(0.7))
HANG = S(lt=(0, 0, 0), lt_p=(0, 1.8, 0), ut=(2, 0, 0), head=(-30, 0, 0), R=(1, 0.25, -0.05, 0.92),
         aim=(0.1, -1, 0), one_hand=True, L=(-1, 0.25, -0.05, 0.92), legs=DIVE_AIR, air=True)
C = Move(
    tap=Clip([
        # he lifts the spear two-handed, point down...
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.2, 0.05, -0.55, 0.6),
                 aim=(0, -0.7, -0.6), feet=lunge("L", 0.8)), ease="out"),
        # ...and down on one knee drives it point-first into the earth: the rune circle cracks open
        K(0.14, KNEEL_DRIVE, ease="in", label="gather", hold=0.06, tremble=1.4,
          sfx=["one_eyed_wanderer/circle_crack"],
          fx=[FX("zone", anchor="front", dist=20, radius=10, dur=1.4, runes=True, color="main"),
              FX("cracks", anchor="front", dist=20, radius=10, dur=1.2, color="dark"),
              FX("hero", shape="tree", species="ash", anchor="feet", dist=20, size=40, strike=0.4, dur=2.6,
                 color="main", color2="second")]),
        # he wrenches the spear free, the left hand coming up off the ground palm-up...
        K(0.18, S(lt=(-8, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(-4, 0, 0), R=(0.35, -0.45, -0.45, 0.75),
                  aim=(0.1, -0.5, -0.85), one_hand=True, L=(-0.25, -0.35, -0.8, 0.7), feet=lunge("L", 0.9)),
          ease="inout",
          label="release"),
        # ...flung up to the sky: the branch tears up out of the circle and hoists them
        K(0.16, FIST_UP, ease="out", tier="Medium", hit=True, mark="VFX_Branch",
          fx=[FX("pillar", anchor="front", dist=20, radius=10, height=60, dur=0.7, color="main"),
              FX("burst", anchor="front", dist=20, size=3.0, count=24, dur=0.8, color="second", motif="glyph"),
              FX("shake", intensity=0.5, dur=0.35)]),
        # he holds the fist up, trembling, keeping them hung on the branch
        K(0.14, tweak(FIST_UP, head=(-18, 0, 0), L=(-0.2, 0.9, -0.35, 0.88)), hold=0.24, tremble=1.2,
          fx=[FX("cyclone", anchor="front", dist=20, radius=8, height=14, dur=1.0, color="second")]),
        Cut("The Branch Whips Down", window=0.7, on_hit=True,
            strike=strike("circle", knock="down", power=10, radius=10, centre=20),
            notes="He snatches the fist shut and drags it down to the earth: the branch whips the hoisted into the "
                  "ground (Heavy, Payoff on the hoisted). Skip it and they hang the full 1 s, helpless for the "
                  "spear (the design's combo: hold Z for Given)."),
        # the fist cocked back over his head...
        K(0.1, tweak(FIST_UP, lt=(12, 0, 0), ut=(16, 0, 0), L=(-0.3, 0.75, 0.45, 0.85)), ease="out"),
        # ...and slammed down to the earth beside the spear
        K(0.1, SEIZE, ease="in", tier="Heavy", payoff=True, hit=True, mark="Impact", hold=0.1,
          sfx=["one_eyed_wanderer/branch_whip"],
          fx=[FX("ring", anchor="front", dist=20, radius=10, dur=0.6, width=2.4, count=2, color="main"),
              FX("burst", anchor="hand_l", size=2.4, count=24, dur=0.7, color="second", motif="glyph"),
              FX("shake", intensity=0.6, dur=0.35)]),
        Tail("He rises with the fist held up before his face: the runes are his."),
        K(0.45, RUNE_FIST, ease="inout", hold=0.45,
          fx=[FX("aura", anchor="hand_l", size=1.4, dur=1.2, color="second"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=1.2, color="main", motif="glyph")]),
    ], notes="Kneel and drive the spear in, wrench it free, fling a fist up as the branch hoists them; recast: drag the "
             "fist down and the branch whips them into the ground; the fist before his face."),
    strike=strike("circle", knock="up", power=10, radius=10, centre=20, launch=10, stun=1.0),
    release_strike=strike("circle", knock="down", power=14, at="Impact", radius=20),
    hold_fx=[FX("zone", anchor="feet", radius=12, dur=0.4, loop=True, runes=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")] + rune_light("main"),
)
C.charge = pay_loop(KNEEL_DRIVE, "12%, the full price")
# Hold (rune, the full price): the branch tears up under him and he hangs on it 2 s, arms spread, swaying in a wind of
# his own (rooted, 50% less damage, stun-immune), then drops and seizes the runes: the branch whips down in a 20-stud
# ring and his next 3 holds cost nothing.
C.release = Clip([
    K(0, KNEEL_DRIVE),
    # the branch tears up under him and he rises with it, hanging, arms spread on the wind
    K(0.55, HANG, ease="inout", label="release", mark="SuperArmorStart", sfx=["one_eyed_wanderer/tree_wind"],
      fx=[FX("hero", shape="tree", species="ash", anchor="feet", dist=0, size=40, strike=0.1, dur=3.0,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=10, height=60, dur=0.8, color="main"),
          FX("burst", anchor="feet", size=3.0, count=24, dur=0.8, color="second", motif="glyph"),
          FX("shake", intensity=0.5, dur=0.4)]),
    # he sways in a wind that blows only round him, three times
    K(0.5, tweak(HANG, lt=(0, 8, 10), lt_p=(0.3, 1.9, 0), head=(-30, 0, 6)), ease="inout",
      fx=[FX("cyclone", anchor="root", radius=8, height=14, dur=1.8, color="second")]),
    K(0.5, tweak(HANG, lt=(0, -8, -10), lt_p=(-0.3, 2.0, 0), head=(-30, 0, -6)), ease="inout",
      fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.2, color="main", motif="drop")]),
    K(0.5, tweak(HANG, lt=(0, 4, 6), lt_p=(0.15, 2.1, 0), head=(-34, 0, 4)), ease="inout", hold=0.3,
      tremble=0.8, fx=[FX("ring", anchor="feet", radius=20, dur=0.5, width=1.4, color="accent")]),
    # he drops and seizes the runes: one fist slammed to the ground, and the branch whips down in a 20-stud ring
    K(0.16, SEIZE, ease="in", tier="Heavy", hit=True, mark=["Land", "Impact", "SuperArmorEnd"],
      sfx=["one_eyed_wanderer/branch_whip", "one_eyed_wanderer/rune_carve"],
      fx=[FX("ring", anchor="feet", radius=20, dur=0.7, width=3.0, count=2, color="main"),
          FX("burst", anchor="hand_l", size=3.0, count=30, dur=0.8, color="second", motif="glyph"),
          FX("flash", intensity=0.3, dur=0.12, color="core"),
          FX("shake", intensity=0.7, dur=0.4)]),
    K(0.45, RUNE_FIST, ease="inout", hold=0.55,
      fx=[FX("aura", anchor="hand_l", size=1.4, dur=1.4, color="second"),
          FX("burst", anchor="hand_l", size=1.6, count=14, dur=1.4, color="main", motif="glyph")]),
], notes="Hold (rune): rise hanging from the branch, sway three times on the wind, drop and seize the runes; the "
         "branch whips down in a 20-stud ring.")

# =========================================================================================== V: Choosers of the Slain
# Stage 1 (lock ~1.42 s): the horn (the gold rings over the 40-stud area: the warning, 0.8 s), the spear wheeled
# overhead as the nine spiral down, then raised and driven down twice as they dive at ~1.04 s (tier 2 to all below);
# the lowest-health enemy inside is lit by a shaft of light. Recast (0.7 s): Name the Chosen - he swings the spear onto
# the enemy he names instead and drives it down: all nine strike them (Heavy, Payoff on a Given target). Skipped, the
# nine strike the lowest-health one when the window closes.
HORN = S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.45, -0.2, -0.25, 0.6),
         aim=(0, 1, 0.1), one_hand=True, L=(0.05, 0.72, -0.6, 0.45), feet=lunge("L", 0.7))


def wheel(aim):
    return S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), R=(0.15, 1, -0.1, 0.92), aim=aim, one_hand=True,
             L=(-0.5, 0.3, -0.5, 0.7), feet=wide(0.9))


PUMP_UP = S(lt=(-6, 0, 0), lt_p=(0, -0.35, 0), ut=(2, 0, 0), R=(0.3, 0.45, -0.45, 0.75), aim=(0, -0.2, -1),
            feet=lunge("L", 1.3))
V = Move(
    tap=Clip([
        # the horn at his lips, head back, the spear upright in his fist: gold rings open over the area
        K(0.24, HORN, ease="inout", label="gather", hold=0.12, tremble=1.2, sfx=["one_eyed_wanderer/horn"],
          fx=[FX("ring", anchor="front", dist=40, radius=40, dur=0.8, width=1.4, count=2, color="main"),
              FX("rays", anchor="front", dist=40, radius=30, count=9, height=150, dur=1.2, color="main")]),
        # the spear wheeled round over his head: the riders spiral down out of the clouds
        K(0.11, wheel((1, 0.15, 0)), label="release",
          fx=[FX("hero", shape="army", species="riders", anchor="front", dist=40, size=40, strike=0.57, dur=2.6,
                 color="main", color2="second")]),
        K(0.11, wheel((0, 0.15, -1)), ease="linear"),
        K(0.11, wheel((-1, 0.15, 0)), ease="linear"),
        K(0.11, wheel((0, 0.15, 1)), ease="linear"),
        # raised high, then driven down as they dive: twice
        K(0.12, PUMP_UP, ease="inout"),
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), R=(0.15, -0.35, -0.95, 0.97),
                  aim=(0, -0.6, -0.8), feet=lunge("L", 1.6)), ease="in", tier="Light", hit=True,
          fx=[FX("meteor", anchor="front", dist=40, radius=20, count=9, size=3, dur=0.9, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.08, PUMP_UP),
        K(0.08, S(lt=(-32, 0, 0), lt_p=(0, -0.75, 0), ut=(-12, 0, 0), R=(0.15, -0.35, -0.95, 0.97),
                  aim=(0, -0.6, -0.8), feet=lunge("L", 1.65)), ease="in", tier="Light", hit=True,
          fx=[FX("meteor", anchor="front", dist=40, radius=20, count=9, size=3, dur=0.9, color="second"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # he straightens with the point held on the area: a single shaft of light picks out the Chosen
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.2, -0.25, -0.9, 0.92),
                  aim=(0, -0.45, -0.9), one_hand=True, L=(-0.55, 0.1, 0.45, 0.8), feet=lunge("L", 1.4)),
          ease="inout", hold=0.1, sfx=["one_eyed_wanderer/chosen"],
          fx=[FX("pillar", anchor="front", dist=40, radius=3, height=140, dur=0.8, sky=True, color="core")]),
        Cut("Name the Chosen", window=0.7,
            strike=strike("point", knock="down", power=14, origin="cursor", stun=0.8),
            notes="He swings the spear point onto the enemy he names (inside the rings): the shaft of light jumps "
                  "to them and all nine strike them together (Heavy, tier 5, 0.8 s stun; Payoff on a Given "
                  "target). Skip it and the nine strike the lowest-health enemy inside when the window closes, "
                  "while he is already free."),
        # he swings the point onto the one he names: the light jumps to them
        K(0.12, S(lt=(-26, 15, 0), lt_p=(0, -0.55, 0), ut=(-10, 10, 0), head=(12, 0, 0),
                  R=(0.15, -0.3, -0.95, 0.97), aim=(0.3, -0.55, -0.8), one_hand=True, L=(-0.55, 0.2, 0.55, 0.85),
                  feet=lunge("L", 1.5)), snap=0.15, hold=0.1, sfx=["one_eyed_wanderer/chosen"],
          fx=[FX("pillar", anchor="front", dist=40, radius=4, height=140, dur=1.0, sky=True, color="main")]),
        # one two-handed drive: all nine strike the Chosen
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.4, 0), ut=(0, 0, 0), R=(0.3, 0.3, -0.4, 0.75), aim=(0, -0.2, -1),
                 feet=lunge("L", 1.4))),
        K(0.09, S(lt=(-36, 0, 0), lt_p=(0, -0.85, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.15, -0.4, -0.95, 0.97),
                  aim=(0, -0.65, -0.75), feet=lunge("L", 1.75)), snap=0.2, tier="Heavy", payoff=True, hit=True,
          hold=0.1,
          fx=[FX("pillar", anchor="front", dist=40, radius=10, height=140, dur=0.9, sky=True, color="main"),
              FX("ring", anchor="front", dist=40, radius=12, dur=0.8, width=3.0, count=2, color="second"),
              FX("burst", anchor="front", dist=40, size=5.0, count=40, dur=1.2, color="main", motif="star"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.7, dur=0.4)]),
        Tail("He stands and lifts the spear to the sky: a salute for the Chosen."),
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), R=(0.3, -0.2, -0.6, 0.75), aim=(0, 0.1, -1),
                 one_hand=True, L=(-0.45, -0.6, 0.0, 0.7), feet=stand(0.75)), ease="inout"),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.2, 0.95, -0.15, 0.92),
                 aim=(0, 0.9, -0.4), one_hand=True, L=(-0.45, -0.6, 0.0, 0.7), feet=stand(0.75)), ease="inout",
          hold=0.5,
          fx=[FX("rays", anchor="front", dist=40, radius=20, count=7, height=150, dur=1.6, color="main")]),
    ], notes="Horn call, the spear wheeled overhead, driven down twice as the nine dive; recast: the spear swung onto "
             "the one he names and one two-handed drive; a salute to the sky."),
    strike=strike("circle", knock="down", power=6, radius=40, centre=40),
    release_strike=strike("circle", knock="none", power=0, radius=20, damage=False, ward_s=3, allies=True),
    hold_fx=[FX("ring", anchor="feet", radius=20, dur=0.4, width=1.2, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")] + rune_light("second"),
)
V.charge = pay_loop(HORN, "6%")
# Hold (rune): the shieldmaidens choose his side - the horn blown to the sky, the spear wheeled once round him and
# planted point-down, the left arm swept wide over his allies: the nine ring everyone within 20 studs for 3 s (each
# blocks one hit and strikes the attacker back, tier 2; their first spear-flash catches anyone already at the ring).
V.release = Clip([
    K(0, HORN),
    K(0.3, tweak(HORN, head=(26, 0, 0), ut=(14, 0, 0), lt_p=(0, -0.05, 0)), ease="inout", label="release",
      hold=0.2, tremble=1.0, sfx=["one_eyed_wanderer/horn"],
      fx=[FX("rays", anchor="feet", radius=20, count=9, height=150, dur=1.4, color="main")]),
    K(0.14, wheel((1, 0.15, 0))),
    K(0.14, wheel((0, 0.15, -1)), ease="linear"),
    K(0.14, wheel((-1, 0.15, 0)), ease="linear"),
    K(0.14, wheel((0, 0.15, 1)), ease="linear"),
    # planted point-down beside him, the left arm swept wide over his allies
    K(0.12, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.35, -0.5, -0.3, 0.7),
              aim=(0, -1, 0), one_hand=True, L=(-0.9, 0.1, -0.3, 0.92), feet=wide(1.0)),
      snap=0.15, tier="Light", hit=True,
      fx=[FX("hero", shape="army", species="riders", anchor="feet", dist=0, size=24, strike=0.0, dur=3.0,
             color="main", color2="second"),
          FX("ring", anchor="feet", radius=20, dur=0.8, width=2.0, count=2, color="main"),
          FX("burst", anchor="root", size=3.0, count=30, dur=1.0, color="main", motif="star")]),
    K(0.3, S(lt=(-2, -10, 0), lt_p=(0, -0.4, 0), ut=(6, -10, 0), head=(-6, -20, 0), R=(0.35, -0.5, -0.3, 0.7),
             aim=(0, -1, 0), one_hand=True, L=(-0.85, 0.15, 0.2, 0.92), feet=wide(1.0)), ease="inout", hold=0.5,
      fx=[FX("aura", anchor="root", size=2.0, dur=2.6, color="main")]),
    K(0.4, STAFF, ease="inout", hold=0.3),
], notes="Hold (rune): the horn to the sky, the spear wheeled round him and planted, the arm swept over his allies: "
         "the nine ring them.")

# =========================================================================================== F: Song of the Eighteen Charms
# 0-1.5 s the windup: the spear planted, both hands on it, head back while the World Tree fills the sky (SuperArmor;
# rooted). The song begins at 1.5 s: three runes carved in the air (each stone's ring shows 0.6 s before it lands), the
# spear wheeled overhead as stones rain, back to the planted chant (lock ~3.3 s). Game code loops F_Chant (rooted the
# first 4 s; the loop is upper-body so he can walk after) through the 9 s song, then plays F_Eighteenth.
CHANT = S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(14, 0, 0), R=(0.15, -0.05, -0.6, 0.55),
          aim=(0, 1, -0.08), feet=wide(0.95))
CHANT_UP = tweak(CHANT, head=(24, 0, 0), ut=(12, 0, 0), lt_p=(0, -0.25, 0))


def stone(dist, col):
    """A rune-stone: its ring shows where it will land, and it falls 0.6 s later."""
    return [FX("ring", anchor="front", dist=dist, radius=6, dur=0.6, width=1.2, color="accent"),
            FX("meteor", anchor="front", dist=dist, radius=6, count=3, size=3, dur=0.8, color=col, delay=0.6)]


F = Move(
    tap=Clip([
        # the spear planted upright before him, both hands on it, head back: the World Tree rises over the sky
        K(0.5, CHANT, ease="inout", hold=0.5, tremble=1.0, mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.6, dur=12.0),
              FX("hero", shape="tree", species="world", anchor="feet", dist=0, size=160, strike=1.0, dur=11.0,
                 color="main", color2="second"),
              FX("field", anchor="feet", radius=120, dur=10.5, color="main"),
              FX("ring", anchor="feet", radius=120, dur=1.2, width=2.0, color="second")]),
        # 1.5 s: head thrown back, the song begins
        K(0.5, CHANT_UP, ease="inout", label="gather", tremble=1.6, sfx=["one_eyed_wanderer/chant"],
          fx=[FX("rays", anchor="feet", radius=50, count=9, height=160, dur=1.6, color="accent")]),
        # three runes carved in the air with the spear-point: three stones called down
        K(0.22, S(lt=(2, 25, 0), lt_p=(0, -0.35, 0), ut=(6, 15, 0), R=(0.6, 0.6, -0.5, 0.95), aim=(0.6, 0.6, -0.6),
                  feet=wide(1.0)), ease="inout", label="release"),
        K(0.16, S(lt=(-12, -20, 0), lt_p=(0, -0.55, 0), ut=(-6, -10, 0), R=(-0.3, -0.4, -0.85, 0.95),
                  aim=(-0.6, -0.4, -0.7), feet=wide(1.05)), snap=0.12, hit=(0.6, 0.7),
          sfx=["one_eyed_wanderer/rune_carve"],
          fx=stone(30, "second") + [FX("slash", anchor="root", radius=12, arc=120, tilt=50, spin=-1, width=1.4,
                                       dur=0.3, color="main")]),
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), R=(0.2, 0.95, -0.3, 0.95), aim=(0, 1, -0.3),
                  feet=wide(1.0)), snap=0.12, hit=(0.6, 0.7), sfx=["one_eyed_wanderer/rune_carve"],
          fx=stone(50, "main") + [FX("slash", anchor="root", radius=12, arc=120, tilt=88, spin=-1, width=1.4,
                                     dur=0.3, color="second")]),
        K(0.16, S(lt=(-10, 25, 0), lt_p=(0, -0.55, 0), ut=(-6, 10, 0), R=(-0.4, -0.35, -0.8, 0.95),
                  aim=(-0.5, -0.5, -0.7), feet=wide(1.05)), snap=0.12, hit=(0.6, 0.7),
          sfx=["one_eyed_wanderer/rune_carve"],
          fx=stone(40, "second") + [FX("slash", anchor="root", radius=12, arc=120, tilt=-50, spin=1, width=1.4,
                                       dur=0.3, color="main")]),
        # the spear wheeled flat over his head as he turns: the stones rain all round
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.1, 1, -0.1, 0.92),
                 aim=(1, 0.05, 0), one_hand=True, L=(-0.5, 0.4, -0.4, 0.7), feet=wide(0.95)), spin=360,
          fx=[FX("ring", anchor="feet", radius=48, dur=0.6, width=1.2, color="accent", delay=-0.4),
              FX("meteor", anchor="feet", dist=0, radius=48, count=12, size=3, dur=1.2, color="main", delay=0.2),
              FX("slash", anchor="head", radius=10, arc=360, tilt=0, spin=1, width=1.4, dur=0.45, color="second",
                 delay=-0.4)]),
        # back to the planted spear, both hands on it
        K(0.4, CHANT, ease="inout", hold=0.2),
        Tail("The chant goes on: he stands over the planted spear, both hands on it, head back (F_Chant follows)."),
        K(0.4, CHANT_UP, ease="inout", hold=0.4),
    ], notes="Spear planted and chanting through the 1.5 s windup, three runes carved, the spear wheeled overhead as "
             "the stones rain, back to the planted chant.", end_rest=False),
    strike=strike("circle", knock="none", power=6, radius=6, aimed=True, stones=18, flinch=0.3, song_s=9,
                  song_radius=120),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=4.0, dur=0.4, loop=True, color="accent")] + rune_light("main"),
)
F.charge = pay_loop(CHANT, "12%, the full price")

# =========================================================================================== Awakening: the High Seat
SEAT = S(lt=(-2, 0, 0), lt_p=(0, -1.05, 0), ut=(2, 0, 0), head=(-14, 0, 0), R=(0.5, -0.25, -0.35, 0.62),
         aim=(0, 1, 0.05), one_hand=True, L=(0.05, 0.65, -0.6, 0.42), legs=SEATED)
AWAKEN = Clip([
    # seated on the high seat, the spear upright in his fist, a hand over his missing eye
    K(0.6, SEAT, ease="inout", hold=0.9,
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("zone", anchor="feet", radius=14, dur=3.0, runes=True, color="main")]),
    # he lowers the hand: the empty socket burns like a blue star
    K(0.6, tweak(SEAT, head=(-2, 0, 0), L=(-0.35, -0.3, -0.6, 0.6)), ease="inout", hold=0.4,
      sfx=["one_eyed_wanderer/rune_carve"],
      fx=[FX("burst", anchor="head", size=2.2, count=20, dur=1.0, color="accent", motif="star"),
          FX("flash", intensity=0.3, dur=0.15, color="accent")]),
    # he spreads his arms: Thought and Memory come down to his shoulders
    K(0.5, tweak(SEAT, head=(-4, 0, 0), ut=(6, 0, 0), R=(0.85, 0.15, -0.2, 0.9), aim=(0, 1, 0.1),
                 L=(-0.9, 0.2, -0.2, 0.9)), ease="inout", hold=0.6, tremble=0.6,
      sfx=["one_eyed_wanderer/thought_out"],
      fx=[FX("hero", shape="bird", species="raven", anchor="feet", dist=0, size=18, strike=0.7, dur=3.6,
             color="dark", color2="main"),
          FX("burst", anchor="root", size=3.0, count=20, dur=1.4, color="dark", motif="dust")]),
    # the change: he stands from the seat and strikes the spear-butt down
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, 0.3, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.3, 0.2, -0.45, 0.6), aim=(0, 1, 0),
             feet=tiptoe(0.6)), ease="inout", mark="VFX_Windup"),
    K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(2, 0, 0), head=(-4, 0, 0), R=(0.3, -0.35, -0.45, 0.6),
             aim=(0, 1, 0), feet=wide(0.9)), ease="in", hitstop=0.25, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("ring", anchor="feet", radius=90, dur=1.2, width=4.0, count=5, color="main"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="accent"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="accent", motif="star"),
          FX("shake", intensity=1.0, dur=0.7)]),
    # he turns a slow full circle, looking out over all nine worlds
    K(1.4, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.3, -0.3, -0.45, 0.6),
             aim=(0, 1, 0), one_hand=True, L=(-0.5, 0.1, -0.6, 0.7), feet=stand(0.7)), spin=360, ease="inout",
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.2, color="accent")]),
    # the wanderer's stance, leaning on the spear, the star-eye burning
    K(0.5, STAFF, ease="inout", hold=0.8,
      fx=[FX("burst", anchor="head", size=1.4, count=12, dur=1.6, color="accent", motif="star")]),
], notes="Seated on the high seat, hand over the eye; the eye burns, ravens land, he stands, strikes the spear down, "
         "turns a slow circle over the nine worlds.")


# =========================================================================================== v5 extras
# Passive (Thought and Memory): every 8 s (5 s while he carries Debt) Thought flies off his forearm to reveal hidden
# enemies within 60 studs. Upper body, over whatever he is doing: the left forearm lifted, flung out, his head turning
# after the bird.
RAVEN_SEND = Extra("RavenSend", Clip([
    K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 10, 0), head=(4, 24, 0), R=(0.35, -0.25, -0.35, 0.6),
             aim=(0.05, 1, 0.05), one_hand=True, L=(-0.55, 0.25, -0.45, 0.55), lw=(0, 0, -20), feet=stand(0.7)),
      ease="inout", sfx=["one_eyed_wanderer/thought_out"],
      fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.4, color="dark", motif="dust")]),
    K(0.12, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 16, 0), head=(8, 30, 0), R=(0.35, -0.25, -0.35, 0.6),
              aim=(0.05, 1, 0.05), one_hand=True, L=(-0.7, 0.6, -0.4, 0.92), lw=(0, 0, -30), feet=stand(0.7)),
      snap=0.12,
      fx=[FX("burst", anchor="hand_l", size=1.8, count=16, dur=0.8, color="dark", motif="dust"),
          FX("ring", anchor="root", radius=60, dur=0.8, width=1.0, color="second")]),
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 18, 0), head=(12, 40, 0), R=(0.35, -0.25, -0.35, 0.6),
             aim=(0.05, 1, 0.05), one_hand=True, L=(-0.55, 0.2, -0.3, 0.7), feet=stand(0.7)), ease="inout",
      hold=0.25),
    K(0.3, STAFF, ease="inout", hold=0.1),
], mask="upper", notes="Thought sent off his forearm (upper body): the arm lifted and flung out, his head turning "
                       "after the bird."), role="passive")

# F, the 9 s song: over the planted spear (rooted the first 4 s, then he may walk: upper body), head rolling back,
# the free hand lifting off the shaft to sign each stone down. Looped.
CHANT_IDLE = Extra("Chant", Clip([
    K(0, CHANT_UP),
    K(0.6, tweak(CHANT, head=(18, 0, 0), ut=(10, 8, 0)), ease="inout", sfx=["one_eyed_wanderer/chant"]),
    K(0.4, tweak(CHANT, one_hand=True, L=(-0.5, 0.6, -0.6, 0.85), head=(10, 14, 0), ut=(8, 14, 0)), ease="inout",
      fx=stone(30, "main")),
    K(0.2, tweak(CHANT, one_hand=True, L=(-0.4, -0.1, -0.85, 0.8), head=(4, 10, 0), ut=(4, 10, 0)), snap=0.1),
    K(0.5, tweak(CHANT, head=(18, 0, 0), ut=(10, -8, 0)), ease="inout"),
    K(0.5, CHANT_UP, ease="inout"),
], loop=True, mask="upper", notes="The song (upper body): head back over the planted spear, the free hand signing a "
                                  "rune-stone down."), role="loop", key="F")

# F, when the song ends: the Eighteenth. Its 40-stud circle glows at his aim for 1 s while he rises with the spear held
# up flat in both hands; he swings the point round and hurls it down out of the sky (tier 6, 1.5 s stun, 20 studs
# back), then kneels in the blast, head bowed. (60 studs after the rune hold.)
EIGHTEENTH = Extra("Eighteenth", Clip([
    K(0, CHANT_UP, fx=[FX("zone", anchor="front", dist=30, radius=40, dur=1.0, runes=True, color="accent",
                          delay=0.2)]),
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.35, 0.95, -0.1, 0.9),
             aim=(-1, 0.05, 0), feet=air(0.3, 0.4), legs=DIVE_AIR, air=True), ease="inout",
      mark=["VFX_Windup", "SuperArmorStart"], hold=0.2, tremble=2.0, sfx=["one_eyed_wanderer/chant"],
      fx=[FX("rays", anchor="feet", radius=50, count=9, height=160, dur=1.4, color="second"),
          FX("charge", anchor="hands", size=6.0, dur=0.8, color="accent")]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.2, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.2, 0.95, 0.15, 0.9),
             aim=(0, 0.25, -1), feet=air(0.5, 0.6), air=True), ease="inout", hold=0.1, tremble=1.5),
    K(0.1, S(lt=(-40, 0, 0), lt_p=(0, 2.8, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(0.1, -0.3, -0.95, 0.97),
             aim=(0, -0.45, -0.9), feet=air(0.5, 0.8), air=True),
      snap=0.2, tier="Ultimate", hit=True, mark=["Release", "Impact", "VFX_Ultimate"],
      sfx=["one_eyed_wanderer/eighteenth"],
      fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
          FX("pillar", anchor="front", dist=30, radius=12, height=160, dur=1.0, color="accent"),
          FX("ring", anchor="front", dist=30, radius=40, dur=1.0, width=5.0, count=4, color="main"),
          FX("zone", anchor="front", dist=30, radius=40, dur=2.4, runes=True, color="second"),
          FX("burst", anchor="front", dist=30, size=8.0, count=55, dur=1.2, color="second", motif="glyph"),
          FX("cracks", anchor="front", dist=30, radius=40, dur=2.4, color="main"),
          FX("shake", intensity=1.2, dur=0.9)]),
    # one knee in the blast, head bowed: the charm told to no one
    K(0.35, S(lt=(-12, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(-24, 0, 0), R=(0.25, -0.45, -0.75, 0.8),
              aim=(0, -0.35, -1), feet=kneel("R")), ease="in", mark=["Land", "SuperArmorEnd"], hold=0.4,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="main", motif="glyph")]),
    K(0.35, STAFF, ease="inout", hold=0.1),
], notes="The song ends: he rises with the spear held up in offering, hurls the Eighteenth down out of the sky "
         "(40 studs, tier 6) and kneels in the blast, head bowed."),
    role="outcome", key="F", motion=rise("VFX_Windup", "VFX_Ultimate", 14, 0.4),
    strike=strike("circle", knock="back", power=20, radius=40, centre=30, stun=1.5, rune_radius=60))

KIT = Kit("The One-Eyed Wanderer", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[RAVEN_SEND, CHANT_IDLE, EIGHTEENTH],
          notes="v5: every hold is a payment (each move's Charge loop: the hand over the empty eye, rune-light "
                "pouring off him); Call It Home, Whistle Him Round, The Branch Whips Down and Name the Chosen "
                "recasts; the gate leap, the hang on the Tree and the guard ring as hold releases; the 9 s song as "
                "F_Chant with its F_Eighteenth; Thought sent off his forearm.")
