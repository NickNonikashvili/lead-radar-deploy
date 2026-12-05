"""Hannibal (Historical Form, falcata in the right hand, round shield on the left forearm): Double Envelopment.

A heavy, weathered campaigner who fights like a general and an elephant at once: shield leading, falcata cocked at the
ear, every move either calling a beast in from behind or closing a pocket from two sides.
  M1   falcata string: an overhead chop, a backhand diagonal, a flat waist cut, a rising shield-rim bash.
  Z    Surus: two fingers to his lips, the whistle, the sword points the charge, he stamps in time with the elephant.
  X    Torches on the Horns: twirls the sword overhead like a torch, flings it forward, kneels under the shield as
       the burning herd thunders past him, rises and points after it.
  C    Find a Way or Make One: shoulder behind the shield, sprints, smashes the wall overhead, slides on the ice.
  V    Cannae: arms spread in a crescent, he gives ground, then shield and sword slam shut from both sides and the
       cavalry thrust seals it.
  F    Hannibal at the Gates: rears on one leg trumpeting, crashes down as the war elephant, stomps, sweeps the tusk,
       tosses with the trunk, points at Rome.
  Awaken  The Oath at the Altar: kneels with his hand on the altar, offers the sword, rises with it raised in a
       snowstorm, touches the lost eye, flings his arm wide, a spinning cut, guard.
"""
from powers_v4_lib import *  # noqa: F401,F403

# his guard: shield side forward, the shield up, the falcata low beside it, point raised toward them
GUARD = S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-2, -6, 0), head=(0, 6, 0), R=(0.25, 0.0, -0.95, 0.82),
          aim=(-0.05, 0.3, -1), L=(0.2, 0.1, -0.85, 0.6), feet=lunge("L", 1.15))
# shield held up overhead as a roof
ROOF_L = (0.15, 0.85, -0.3, 0.75)
# running strides behind the shield
STRIDE_A = {"R": (0.55, -0.9, 0.45, -15), "L": (-0.55, 0.85, 0.1, 30)}
STRIDE_B = {"L": (-0.55, -0.95, 0.5, -15), "R": (0.55, 0.85, 0.1, 30)}

# =========================================================================================== M1: falcata string
M1 = [
    # 1. the falcata raised straight up behind the head, chopped down onto the right foot, shield pulled to the chest
    Clip([
        K(0.14, S(lt=(6, -10, 0), lt_p=(0, -0.3, 0), ut=(8, -4, 0), head=(4, 0, 0), R=(0.25, 0.9, 0.3, 0.8),
                  aim=(0.15, 1, 0.1), L=(0.25, 0.05, -0.6, 0.5), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-20, 8, 0), lt_p=(0, -0.62, 0), ut=(-10, 4, 0), head=(-4, 0, 0), R=(0.1, -0.1, -0.95, 1),
                  aim=(0, -0.5, -0.85), L=(0.3, 0.0, -0.45, 0.45), feet=lunge("R", 1.35)),
          snap=0.2, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=85, spin=1, width=1.4, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.4, color="accent", motif="snow")]),
        K(0.18, S(lt=(-14, 6, 0), lt_p=(0, -0.55, 0), ut=(-6, 2, 0), R=(0.15, -0.2, -0.85, 0.9),
                  aim=(0.05, -0.45, -0.9), L=(0.3, 0.0, -0.45, 0.45), feet=lunge("R", 1.3)), hold=0.1),
    ], notes="Falcata raised straight up, chopped down onto the right foot, shield at the chest."),
    # 2. a backhand diagonal: from high over the left shoulder down to the right knee, stepping back onto the left foot
    Clip([
        K(0.14, S(lt=(2, 24, 0), lt_p=(0, -0.35, 0), ut=(4, 12, 0), head=(0, -10, 0), R=(-0.45, 0.6, -0.1, 0.6),
                  aim=(-0.3, 0.9, -0.2), L=(0.2, -0.1, -0.5, 0.45), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-14, -24, 0), lt_p=(0, -0.55, 0), ut=(-6, -12, 0), head=(0, 10, 0), R=(0.7, -0.45, -0.55, 1),
                  aim=(0.6, -0.5, -0.6), L=(-0.35, 0.05, -0.55, 0.55), feet=lunge("L", 1.35)),
          snap=0.2, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=-55, spin=-1, width=1.4, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.4, color="accent", motif="snow")]),
        K(0.18, S(lt=(-10, -20, 0), lt_p=(0, -0.5, 0), ut=(-4, -8, 0), R=(0.65, -0.4, -0.5, 0.92),
                  aim=(0.55, -0.45, -0.65), L=(-0.3, 0.05, -0.55, 0.55), feet=lunge("L", 1.3)), hold=0.1),
    ], notes="Backhand diagonal from over the left shoulder down to the right knee."),
    # 3. a flat cut at the waist: the falcata drawn out to the right, then swept across to the left with the hips
    Clip([
        K(0.14, S(lt=(-4, -26, 0), lt_p=(0, -0.42, 0), ut=(-2, -12, 0), head=(0, 12, 0), R=(0.85, 0.1, 0.15, 0.9),
                  aim=(0.9, 0.1, -0.3), L=(0.15, 0.0, -0.7, 0.55), feet=lunge("R", 1.05))),
        K(0.08, S(lt=(-10, 22, 0), lt_p=(0, -0.48, 0), ut=(-4, 12, 0), head=(0, -8, 0), R=(-0.5, 0.0, -0.85, 1),
                  aim=(-0.6, -0.05, -0.8), L=(-0.4, -0.05, 0.25, 0.55), feet=lunge("R", 1.3)),
          snap=0.2, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=0, spin=1, width=1.5, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.4, color="second", motif="spark")]),
        K(0.18, S(lt=(-6, 18, 0), lt_p=(0, -0.45, 0), ut=(-2, 8, 0), R=(-0.45, -0.05, -0.8, 0.9),
                  aim=(-0.6, -0.1, -0.75), L=(-0.4, -0.05, 0.2, 0.55), feet=lunge("R", 1.25)), hold=0.1),
    ], notes="The falcata drawn out right and swept flat across the waist to the left."),
    # 4. down low behind the shield, then the rim driven up into the chin, the whole body rising behind it
    Clip([
        K(0.15, S(lt=(-22, -20, 0), lt_p=(0, -0.8, 0), ut=(-8, -8, 0), head=(14, 6, 0), R=(0.45, -0.5, 0.3, 0.7),
                  aim=(0.3, -0.9, 0.3), L=(0.0, -0.4, -0.6, 0.6), feet=lunge("L", 1.15)), hold=0.04, tremble=1.0),
        K(0.08, S(lt=(8, -26, 0), lt_p=(0, -0.2, 0), ut=(10, -10, 0), head=(10, 6, 0), R=(0.45, -0.5, 0.3, 0.7),
                  aim=(0.3, -0.9, 0.3), L=(0.15, 0.75, -0.65, 1), feet=lunge("L", 1.45)),
          snap=0.22, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="hand_l", size=2.6, count=26, dur=0.5, color="accent", motif="snow"),
              FX("ring", anchor="front", dist=3, radius=8, width=1.4, dur=0.45, color="main", air=True),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.22, S(lt=(4, -22, 0), lt_p=(0, -0.3, 0), ut=(6, -8, 0), head=(6, 6, 0), R=(0.4, -0.45, 0.25, 0.7),
                  aim=(0.3, -0.85, 0.3), L=(0.15, 0.6, -0.7, 0.95), feet=lunge("L", 1.4)), hold=0.2,
          fx=[FX("burst", anchor="feet", size=2.0, count=12, dur=0.8, color="accent", motif="snow")]),
    ], notes="Low behind the shield, then the rim driven up into the chin, the body rising behind it."),
]

# =========================================================================================== Z: Surus
Z = Move(
    tap=Clip([
        # two fingers of the shield hand to his lips, the falcata raised as a signal: the long whistle
        K(0.3, S(lt=(6, 10, 0), lt_p=(0, -0.3, 0), ut=(8, 4, 0), head=(14, 0, 0), R=(0.5, 0.75, 0.1, 0.95),
                 aim=(0.3, 0.9, 0.0), L=(0.35, 0.55, -0.4, 0.35), feet=lunge("L", 0.9)),
          ease="inout", label="gather", hold=0.45, tremble=1.4,
          fx=[FX("ring", anchor="head", radius=10, width=1.0, count=2, dur=0.7, color="accent", air=True),
              FX("burst", anchor="root", size=2.4, count=18, dur=1.0, color="accent", motif="snow")]),
        # the sword comes down to point the charge: Surus thunders past him from behind, one golden tusk
        K(0.1, S(lt=(-10, 10, 0), lt_p=(0, -0.55, 0), ut=(-6, 6, 0), head=(0, -4, 0), R=(0.2, 0.2, -1, 1),
                 aim=(0.05, 0.05, -1), L=(-0.4, -0.2, 0.15, 0.6), feet=lunge("L", 1.35)),
          snap=0.18, hitstop=0.1, hit=True, label="release", mark="VFX_Summon",
          fx=[FX("hero", shape="beast", species="elephant", anchor="root", dist=0, size=26, strike=0.4, dur=4.0,
                 color="main", color2="second"),
              FX("burst", anchor="root", size=3.0, count=30, dur=0.8, color="accent", motif="snow"),
              FX("shake", intensity=0.5, dur=0.6)]),
        # it trumpets ahead: he plants himself behind the shield as the ground shakes
        K(0.3, S(lt=(-14, -20, 0), lt_p=(0, -0.7, 0), ut=(-6, -8, 0), head=(6, 6, 0), R=(0.35, 0.0, -0.8, 0.8),
                 aim=(0.05, 0.35, -0.95), L=(0.2, 0.15, -0.85, 0.6), feet=lunge("L", 1.3)), ease="out", hold=0.2,
          tremble=1.4,
          fx=[FX("debris", anchor="front", dist=14, count=16, size=1.8, dur=1.2),
              FX("burst", anchor="front", dist=20, size=3.4, count=26, dur=1.0, color="accent", motif="dust")]),
        # and stamps in time with its stomps: right knee up... STAMP
        K(0.2, S(lt=(4, -16, 0), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(4, 6, 0), R=(0.35, 0.1, -0.8, 0.8),
                 aim=(0.05, 0.45, -0.9), L=(0.2, 0.2, -0.85, 0.6), feet=one_leg("L", 1.1), legs=knee_lift("R", 100, -95)),
          ease="out"),
        K(0.08, S(lt=(-12, -16, 0), lt_p=(0, -0.7, 0), ut=(-6, -6, 0), head=(-4, 6, 0), R=(0.35, -0.05, -0.8, 0.8),
                  aim=(0.05, 0.25, -0.95), L=(0.2, 0.1, -0.85, 0.6), feet=wide(1.15)),
          ease="in", hitstop=0.12, hit=True, mark="Impact",
          fx=[FX("ring", anchor="front", dist=6, radius=12, width=2.6, dur=0.7, color="main"),
              FX("cracks", anchor="front", dist=6, radius=12, dur=1.6, color="accent"),
              FX("burst", anchor="feet", size=2.6, count=24, dur=0.8, color="accent", motif="snow"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # left knee up... STAMP
        K(0.2, S(lt=(4, -16, 0), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(4, 6, 0), R=(0.35, 0.1, -0.8, 0.8),
                 aim=(0.05, 0.45, -0.9), L=(0.2, 0.2, -0.85, 0.6), feet=one_leg("R", 1.1), legs=knee_lift("L", 100, -95)),
          ease="out"),
        K(0.08, S(lt=(-12, -16, 0), lt_p=(0, -0.72, 0), ut=(-6, -6, 0), head=(-4, 6, 0), R=(0.35, -0.05, -0.8, 0.8),
                  aim=(0.05, 0.25, -0.95), L=(0.2, 0.1, -0.85, 0.6), feet=wide(1.15)),
          ease="in", hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="front", dist=6, radius=12, width=2.6, dur=0.7, color="second"),
              FX("burst", anchor="feet", size=2.6, count=24, dur=0.8, color="accent", motif="dust"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # guard: shield up, falcata cocked - he and Surus have them from both sides
        K(0.3, GUARD, ease="inout", hold=0.55,
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.4, color="main", motif="snow")]),
    ], notes="Fingers to his lips, the whistle; the sword points Surus's charge; he stamps twice in time with her; guard."),
    strike=strike("line", knock="up", power=6, at="VFX_Summon", reach=40, width=10),
    hold_fx=[FX("ring", anchor="feet", radius=12, width=0.9, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=2.0, count=10, dur=0.4, loop=True, color="accent", motif="snow")],
)

# =========================================================================================== X: Torches on the Horns
X = Move(
    tap=Clip([
        # the falcata raised and twirled overhead like a burning brand: round once
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.2, 1, 0.1, 0.95),
                  aim=(1, 0.3, 0), L=(-0.35, -0.1, -0.55, 0.55), feet=stand(0.75)), ease="linear",
          fx=[FX("charge", anchor="tip", size=2.0, dur=0.6, color="second")]),
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.2, 1, 0.1, 0.95),
                  aim=(0, 0.3, -1), L=(-0.35, -0.1, -0.55, 0.55), feet=stand(0.75)), ease="linear",
          fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="second", motif="ember")]),
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.2, 1, 0.1, 0.95),
                  aim=(-1, 0.3, 0), L=(-0.35, -0.1, -0.55, 0.55), feet=stand(0.75)), ease="linear"),
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.2, 1, 0.1, 0.95),
                  aim=(0, 0.3, 1), L=(-0.35, -0.1, -0.55, 0.55), feet=stand(0.75)), ease="linear",
          fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="second", motif="ember")]),
        # held up high, point to the sky, burning, trembling - the herd behind him stamps
        K(0.16, S(lt=(8, 6, 0), lt_p=(0, -0.25, 0), ut=(10, 4, 0), head=(14, 0, 0), R=(0.3, 1, 0.05, 1),
                  aim=(0.2, 1, 0.1), L=(-0.4, -0.2, -0.4, 0.6), feet=lunge("L", 1.0)),
          ease="out", label="gather", hold=0.4, tremble=1.6,
          fx=[FX("charge", anchor="tip", size=3.0, dur=0.8, color="second"),
              FX("burst", anchor="feet", size=3.0, count=20, dur=0.8, color="main", motif="dust")]),
        # flung forward: the oxen stampede out from behind him with fire on their horns
        K(0.09, S(lt=(-16, 14, 0), lt_p=(0, -0.6, 0), ut=(-8, 8, 0), head=(0, -4, 0), R=(0.1, 0.25, -1, 1),
                  aim=(0, 0.15, -1), L=(-0.45, -0.1, 0.3, 0.6), feet=lunge("L", 1.45)),
          snap=0.2, hitstop=0.1, hit=True, label="release", mark="VFX_Summon",
          fx=[FX("hero", shape="beast", species="ox", anchor="root", dist=0, size=18, strike=0.4, dur=3.6,
                 color="main", color2="second"),
              FX("burst", anchor="tip", size=3.0, count=30, dur=0.7, color="second", motif="ember"),
              FX("flash", intensity=0.2, dur=0.1, color="second")]),
        # down on one knee under the shield as the burning herd thunders round and over him
        K(0.22, S(lt=(-16, -10, 0), lt_p=(0, -0.95, 0), ut=(-10, -4, 0), head=(-6, 0, 0), R=(0.45, -0.3, -0.35, 0.7),
                  aim=(0.2, -0.2, -1), L=ROOF_L, feet=kneel("R")), ease="out", hold=0.2, tremble=2.0,
          fx=[FX("cracks", anchor="front", dist=10, radius=22, dur=2.0, color="second"),
              FX("debris", anchor="front", dist=12, count=20, size=2.0, dur=1.4),
              FX("shake", intensity=0.7, dur=0.8)]),
        K(0.3, S(lt=(-18, -6, 0), lt_p=(0, -0.95, 0), ut=(-10, -2, 0), head=(-4, 0, 0), R=(0.45, -0.3, -0.35, 0.7),
                 aim=(0.2, -0.2, -1), L=ROOF_L, feet=kneel("R")), hit=True, hold=0.15, tremble=2.0,
          fx=[FX("burst", anchor="front", dist=18, size=4.0, count=36, dur=1.0, color="second", motif="ember"),
              FX("ring", anchor="front", dist=12, radius=17, width=2.4, dur=0.7, color="main")]),
        # he rises and points the sword after them
        K(0.3, S(lt=(-6, 10, 0), lt_p=(0, -0.4, 0), ut=(-2, 6, 0), head=(4, 0, 0), R=(0.2, 0.25, -1, 1),
                 aim=(0.05, 0.2, -1), L=(0.25, 0.15, -0.6, 0.5), feet=lunge("R", 1.2)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="feet", size=2.6, count=18, dur=1.6, color="second", motif="ember")]),
    ], notes="Twirls the falcata overhead like a torch, flings it forward, kneels under the shield as the herd passes."),
    strike=strike("point", knock="up", power=7, at="VFX_Summon", radius=17.5, centre=20),
    hold_fx=[FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="feet", size=2.2, count=10, dur=0.4, loop=True, color="main", motif="ember")],
)

# =========================================================================================== C: Find a Way or Make One
C = Move(
    tap=Clip([
        # the head goes down behind the shield, shoulder set, sword low and back - steam hisses off the road ahead
        K(0.25, S(lt=(-26, -18, 0), lt_p=(0, -0.75, 0), ut=(-8, -8, 0), head=(16, 6, 0), R=(0.45, -0.45, 0.35, 0.7),
                  aim=(0.3, -0.5, 0.8), L=(0.2, 0.15, -0.8, 0.55), feet=lunge("L", 1.35)),
          ease="inout", label="gather", hold=0.4, tremble=1.6,
          fx=[FX("burst", anchor="front", dist=10, size=3.4, count=30, dur=1.0, color="main", motif="smoke"),
              FX("charge", anchor="root", size=2.6, dur=0.6, color="second")]),
        # the charge: upright behind the shield, pounding strides
        K(0.12, S(lt=(-16, -10, 0), lt_p=(0, -0.3, 0), ut=(-4, -4, 0), head=(10, 4, 0), R=(0.45, -0.35, 0.35, 0.7),
                  aim=(0.3, -0.4, 0.85), L=(0.2, 0.2, -0.85, 0.6), feet=STRIDE_A),
          hit=True, mark="VFX_Dash", label="release",
          fx=[FX("trail", dur=0.6, width=5, afterimages=4, color="second"),
              FX("spikes", anchor="feet", pattern="line", length=35, count=10, height=6, dur=1.2, color="main")]),
        K(0.12, S(lt=(-16, -10, 0), lt_p=(0, -0.25, 0), ut=(-4, -4, 0), head=(10, 4, 0), R=(0.45, -0.3, 0.3, 0.7),
                  aim=(0.3, -0.35, 0.85), L=(0.2, 0.2, -0.85, 0.6), feet=STRIDE_B), ease="linear"),
        K(0.12, S(lt=(-12, -8, 0), lt_p=(0, -0.25, 0), ut=(-2, -4, 0), head=(10, 4, 0), R=(0.35, 0.6, 0.3, 0.8),
                  aim=(0.1, 1, 0.15), L=(0.2, 0.25, -0.85, 0.6), feet=STRIDE_A), ease="linear"),
        # the wall: the falcata comes over from high and smashes through it
        K(0.08, S(lt=(-24, 4, 0), lt_p=(0, -0.65, 0), ut=(-10, 2, 0), head=(-4, 0, 0), R=(0.1, -0.15, -0.95, 1),
                  aim=(0, -0.55, -0.85), L=(-0.3, 0.05, -0.4, 0.55), feet=lunge("R", 1.45)),
          snap=0.22, hitstop=0.14, hit=True, mark="Impact",
          fx=[FX("burst", anchor="front", dist=4, size=4.4, count=44, dur=0.8, color="accent", motif="shard"),
              FX("debris", anchor="front", dist=5, count=24, size=2.4, dur=1.4),
              FX("flash", intensity=0.3, dur=0.1, color="core"),
              FX("shake", intensity=0.75, dur=0.4)]),
        # through, and sliding on the ice he leaves: leaning back, front foot far out, shield arm out for balance
        K(0.2, S(lt=(10, 8, 0), lt_p=(0, -0.6, 0), ut=(6, 4, 0), head=(-4, 0, 0), R=(0.7, 0.1, 0.5, 0.95),
                 aim=(0.6, 0.1, 0.8), L=(-0.85, 0.3, -0.2, 0.95), feet=lunge("R", 1.6)), ease="out", hold=0.3,
          mark="VFX_Slide",
          fx=[FX("burst", anchor="feet", size=3.0, count=30, dur=1.0, color="main", motif="snow"),
              FX("zone", anchor="feet", radius=12, dur=2.4, color="second")]),
        # he straightens and rests the falcata on his shoulder, looking back down the road he made
        K(0.35, S(lt=(2, 24, 0), lt_p=(0, -0.2, 0), ut=(4, 12, 0), head=(4, 24, 0), R=(0.35, -0.85, 0.1, 0.92),
                  aim=(0.5, -0.7, 0.3), L=(-0.25, -0.9, 0.0, 0.9), feet=stand(0.7)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="feet", size=2.6, count=18, dur=1.6, color="accent", motif="snow")]),
    ], notes="Shoulder set behind the shield, a sprint, an overhead smash through the wall, a slide on the ice he leaves."),
    strike=strike("line", knock="up", power=6, reach=35, width=8),
    motion=dash("VFX_Dash", "Impact", 35),
    hold_fx=[FX("burst", anchor="front", dist=10, size=2.4, count=10, dur=0.4, loop=True, color="main", motif="smoke"),
             FX("charge", anchor="root", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Cannae
V = Move(
    tap=Clip([
        # arms flung wide and forward in a crescent, falcata and shield the two horns: the shields rise on the ground
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.55, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.9, 0.2, -0.35, 1),
                 aim=(0.6, 0.15, -0.8), L=(-0.9, 0.2, -0.35, 1), feet=wide(1.15)), ease="out", hold=0.3,
          fx=[FX("hero", shape="wall", anchor="front", dist=30, size=40, strike=1.6, dur=4.0, color="main",
                 color2="second"),
              FX("zone", anchor="front", dist=30, radius=20, dur=3.0, color="main")]),
        # the centre gives way: he steps back, drawing the horns in, leaning back - inviting them in
        K(0.35, S(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(8, 0, 0), head=(-2, 0, 0), R=(0.75, 0.15, 0.1, 0.8),
                  aim=(0.5, 0.2, -0.85), L=(-0.75, 0.15, 0.1, 0.8), feet=lunge("L", 1.0)),
          ease="inout", label="gather", hold=0.45, tremble=1.2,
          fx=[FX("tether", anchor="hands", dist=30, width=1.0, dur=0.8, color="second"),
              FX("burst", anchor="front", dist=30, size=3.0, count=20, dur=0.8, color="second", motif="feather")]),
        # the left wing slams shut: the shield swung across from the left
        K(0.08, S(lt=(-8, 18, 0), lt_p=(0, -0.6, 0), ut=(-4, 10, 0), head=(0, -6, 0), R=(0.8, 0.15, -0.1, 0.85),
                  aim=(0.5, 0.15, -0.85), L=(0.25, 0.1, -0.9, 0.8), feet=lunge("L", 1.3)),
          snap=0.2, hitstop=0.1, hit=True, mark="VFX_Impact", label="release",
          fx=[FX("slash", anchor="root", radius=20, arc=160, tilt=0, spin=-1, width=3.0, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=30, size=3.4, count=26, dur=0.6, color="second", motif="spark"),
              FX("shake", intensity=0.45, dur=0.25)]),
        # the right wing: the falcata swung across from the right
        K(0.12, S(lt=(-8, -18, 0), lt_p=(0, -0.6, 0), ut=(-4, -10, 0), head=(0, 6, 0), R=(-0.2, 0.1, -0.95, 1),
                  aim=(-0.35, 0.0, -0.94), L=(0.2, 0.05, -0.8, 0.6), feet=lunge("L", 1.3)),
          snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=20, arc=160, tilt=0, spin=1, width=3.0, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=30, size=3.4, count=26, dur=0.6, color="second", motif="spark"),
              FX("shake", intensity=0.45, dur=0.25)]),
        # and the cavalry seals the open side: a full lunging thrust straight down the middle
        K(0.12, S(lt=(-16, 12, 0), lt_p=(0, -0.7, 0), ut=(-8, 8, 0), head=(4, 0, 0), R=(0.1, 0.05, -1, 1),
                  aim=(0.0, -0.05, -1), L=(-0.45, -0.1, 0.3, 0.6), feet=lunge("R", 1.55)),
          snap=0.22, hitstop=0.16, hit=True,
          fx=[FX("hero", shape="beast", species="horse", anchor="root", dist=0, size=16, strike=0.3, dur=2.4,
                 color="second", color2="main"),
              FX("cone", anchor="front", length=36, angle=40, dur=0.45, color="second"),
              FX("ring", anchor="front", dist=30, radius=20, width=3.0, count=2, dur=0.8, color="main"),
              FX("flash", intensity=0.25, dur=0.1, color="core"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # sword and shield crossed before his chest: the pocket is shut
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.45, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(-0.25, 0.25, -0.6, 0.6),
                 aim=(-0.6, 0.6, -0.4), L=(0.25, 0.2, -0.65, 0.6), feet=wide(1.0)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=30, size=3.4, count=22, dur=1.6, color="main", motif="feather")]),
    ], notes="Arms spread in a crescent, he gives ground, shield then sword slam shut from both sides, a cavalry thrust."),
    strike=strike("circle", knock="pull", power=10, at="VFX_Impact", radius=20, centre=30),
    hold_fx=[FX("tether", anchor="hands", dist=30, width=0.8, dur=0.4, loop=True, color="second"),
             FX("ring", anchor="front", dist=30, radius=20, width=0.9, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Hannibal at the Gates
F = Move(
    tap=Clip([
        # he rears like an elephant: up on one leg, sword and shield raised as forelegs, head back, trumpeting
        K(0.35, S(lt=(14, 0, 0), lt_p=(0, 0.0, 0), ut=(12, 0, 0), head=(20, 0, 0), R=(0.4, 0.9, -0.3, 0.95),
                  aim=(0.2, 0.8, -0.55), L=(-0.4, 0.9, -0.3, 0.95), feet=one_leg("L", 1.2),
                  legs=knee_lift("R", 105, -100)),
          ease="out", hold=1.15, tremble=1.8,
          fx=[FX("darken", intensity=0.5, dur=6.0),
              FX("field", anchor="feet", radius=60, dur=2.0, color="main"),
              FX("ring", anchor="head", radius=16, width=1.4, count=3, dur=1.2, color="accent", air=True),
              FX("shake", intensity=0.5, dur=1.2)]),
        # CRASH: both forelegs come down - he is the war elephant, tower and torches and all
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-6, 0, 0), R=(0.4, -0.3, -0.8, 1),
                  aim=(0.1, -0.6, -0.8), L=(-0.4, -0.3, -0.8, 1), feet=wide(1.2)),
          ease="in", snap=0.15, hitstop=0.2, hit=True, mark=["ModelSwap", "VFX_Transform", "SuperArmorStart"],
          fx=[FX("hero", shape="beast", species="elephant", anchor="root", dist=0, size=30, strike=0.05, dur=5.0,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=60, width=4.0, count=3, dur=1.0, color="main"),
              FX("cracks", anchor="feet", radius=30, dur=2.4, color="accent"),
              FX("flash", intensity=0.6, dur=0.2, color="core"),
              FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="second"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # heavy stomps: right knee high... down
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.45, -0.2, -0.6, 0.85),
                 aim=(0.2, -0.4, -0.9), L=(-0.4, -0.1, -0.7, 0.8), feet=one_leg("L", 1.2),
                 legs=knee_lift("R", 110, -100)), ease="out"),
        K(0.08, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.45, -0.3, -0.6, 0.85),
                  aim=(0.2, -0.5, -0.85), L=(-0.4, -0.2, -0.7, 0.8), feet=wide(1.2)),
          ease="in", hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="feet", radius=30, width=3.0, dur=0.8, color="main"),
              FX("burst", anchor="feet", size=3.0, count=26, dur=0.8, color="accent", motif="snow"),
              FX("shake", intensity=0.7, dur=0.3)]),
        # left knee high... down
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.45, -0.2, -0.6, 0.85),
                 aim=(0.2, -0.4, -0.9), L=(-0.4, -0.1, -0.7, 0.8), feet=one_leg("R", 1.2),
                 legs=knee_lift("L", 110, -100)), ease="out"),
        K(0.08, S(lt=(-14, 0, 0), lt_p=(0, -0.78, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.45, -0.3, -0.6, 0.85),
                  aim=(0.2, -0.5, -0.85), L=(-0.4, -0.2, -0.7, 0.8), feet=wide(1.2)),
          ease="in", hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="feet", radius=30, width=3.0, dur=0.8, color="second"),
              FX("cracks", anchor="feet", radius=24, dur=2.0, color="accent"),
              FX("shake", intensity=0.7, dur=0.3)]),
        # the tusk sweep: falcata drawn far out right, then dragged across low and wide to the left
        K(0.2, S(lt=(-8, -28, 0), lt_p=(0, -0.55, 0), ut=(-4, -12, 0), head=(0, 12, 0), R=(0.85, -0.2, 0.2, 1),
                 aim=(0.9, -0.1, -0.35), L=(0.1, 0.0, -0.7, 0.55), feet=wide(1.1)), ease="out", hold=0.08),
        K(0.1, S(lt=(-12, 26, 0), lt_p=(0, -0.62, 0), ut=(-6, 12, 0), head=(0, -10, 0), R=(-0.55, -0.2, -0.8, 1),
                 aim=(-0.65, -0.15, -0.75), L=(-0.5, 0.0, 0.25, 0.6), feet=wide(1.1)),
          snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=4, spin=1, width=4.0, dur=0.4, color="main",
                 particles=True),
              FX("shake", intensity=0.6, dur=0.3)]),
        # the trunk toss: the shield arm scoops low and flings up, the body arching after it
        K(0.18, S(lt=(-20, 6, 0), lt_p=(0, -0.8, 0), ut=(-8, 4, 0), head=(6, 0, 0), R=(-0.4, -0.3, -0.7, 0.9),
                  aim=(-0.55, -0.3, -0.8), L=(0.1, -0.75, -0.6, 0.95), feet=wide(1.1)), ease="out"),
        K(0.1, S(lt=(12, -6, 0), lt_p=(0, -0.3, 0), ut=(10, -4, 0), head=(14, 0, 0), R=(0.3, -0.35, -0.5, 0.8),
                 aim=(0.2, -0.4, -0.9), L=(0.05, 0.95, -0.3, 1), feet=wide(1.0)),
          snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("burst", anchor="hand_l", size=3.4, count=30, dur=0.8, color="accent", motif="snow"),
              FX("ring", anchor="front", dist=8, radius=10, width=2.0, dur=0.6, color="second", air=True),
              FX("shake", intensity=0.5, dur=0.3)]),
        # Hannibal ad portas: the falcata levelled at Rome, the shield at his chest
        K(0.35, S(lt=(-6, 12, 0), lt_p=(0, -0.45, 0), ut=(-2, 8, 0), head=(6, 0, 0), R=(0.2, 0.3, -1, 1),
                  aim=(0.05, 0.25, -1), L=(0.2, 0.1, -0.85, 0.6), feet=lunge("R", 1.3)),
          ease="inout", hold=0.9, mark="SuperArmorEnd",
          fx=[FX("burst", anchor="root", size=3.4, count=26, dur=2.0, color="second", motif="ember"),
              FX("burst", anchor="feet", size=3.0, count=20, dur=2.0, color="accent", motif="snow")]),
    ], notes="Rears on one leg trumpeting; crashes down as the war elephant; two stomps, a tusk sweep, a trunk toss; points."),
    strike=strike("circle", knock="up", power=10, at="VFX_Transform", radius=60),
)

# =========================================================================================== Awakening: The Oath at the Altar
AWAKEN = Clip([
    # a boy again at his father's altar: on one knee, the shield hand flat on the stone, the falcata point-down, head bowed
    K(0.6, S(lt=(-10, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(-18, 0, 0), R=(0.4, -0.7, -0.3, 0.8),
             aim=(0.05, -1, -0.1), L=(0.15, -0.35, -0.85, 0.85), feet=kneel("R")), ease="inout", hold=1.0,
      fx=[FX("darken", intensity=0.55, dur=8.0),
          FX("burst", anchor="front", dist=2, size=2.0, count=16, dur=1.4, color="second", motif="ember"),
          FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="accent", motif="snow")]),
    # he lifts the sword and lays it flat across both hands: the offering
    K(0.45, S(lt=(-6, 0, 0), lt_p=(0, -0.95, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(-0.05, -0.1, -0.6, 0.55),
              aim=(-1, 0.05, -0.1), L=(0.15, -0.1, -0.6, 0.55), feet=kneel("R")), ease="inout", hold=0.5,
      fx=[FX("charge", anchor="hands", size=2.4, dur=0.8, color="second")]),
    # the oath: the blade raised upright before his face
    K(0.4, S(lt=(-2, 0, 0), lt_p=(0, -0.9, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.15, 0.35, -0.5, 0.55),
             aim=(0.0, 1, 0.1), L=(0.2, -0.1, -0.6, 0.5), feet=kneel("R")), ease="inout", hold=0.5, tremble=1.2,
      fx=[FX("pillar", anchor="feet", radius=4, height=80, dur=1.0, color="accent")]),
    # he rises with it held high overhead: the snow begins to wheel round him
    K(0.5, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(14, 0, 0), R=(0.2, 1, -0.1, 1),
             aim=(0.05, 1, 0.05), L=(-0.4, -0.3, -0.3, 0.6), feet=stand(0.75)), ease="inout", hold=0.35,
      fx=[FX("cyclone", anchor="root", radius=14, height=16, dur=1.0, color="accent"),
          FX("burst", anchor="root", size=4.0, count=40, dur=1.4, color="accent", motif="snow")]),
    # the shield hand rises to the eye he will lose in the marshes
    K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), head=(-8, 0, 0), R=(0.3, 0.85, -0.1, 0.95),
              aim=(0.1, 1, 0.0), L=(0.3, 0.6, -0.3, 0.32), feet=stand(0.75)), ease="inout", hold=0.4, tremble=1.0,
      mark="VFX_Windup", fx=[FX("charge", anchor="head", size=2.2, dur=0.6, color="core")]),
    # and flings the arm wide, chest up: the cloak becomes a storm of snow and torch sparks
    K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.6, 0.75, 0.1, 1),
              aim=(0.3, 1, 0.0), L=(-0.9, 0.3, 0.1, 1), feet=wide(0.95)),
      snap=0.2, hitstop=0.25, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("hero", shape="storm", anchor="root", dist=0, size=50, strike=0.2, dur=5.0, color="accent",
             color2="second"),
          FX("flash", intensity=0.8, dur=0.3, color="core"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.0, count=50, dur=1.4, color="accent", motif="snow"),
          FX("burst", anchor="root", size=3.4, count=30, dur=1.2, color="second", motif="ember"),
          FX("aura", anchor="root", size=2.4, dur=6.0, persist=True, color="main"),
          FX("shake", intensity=1.0, dur=0.7)]),
    K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.4, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.65, 0.7, 0.05, 1),
             aim=(0.35, 0.95, 0.0), L=(-0.9, 0.25, 0.05, 1), feet=wide(0.95)), hold=0.45, tremble=1.6),
    # the falcata comes down out wide and he turns a full spinning cut through the snow
    K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.95, 0.1, -0.2, 1),
              aim=(0.9, 0.0, -0.4), L=(-0.4, 0.0, -0.6, 0.6), feet=wide(1.05)), ease="out"),
    K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.95, 0.1, -0.25, 1),
             aim=(0.9, 0.0, -0.45), L=(-0.4, 0.0, -0.6, 0.6), feet=wide(1.05)), spin=-360,
      fx=[FX("slash", anchor="root", radius=16, arc=360, tilt=4, spin=-1, width=3.0, dur=0.45, color="accent",
             particles=True, delay=-0.3),
          FX("ring", anchor="feet", radius=30, width=2.4, dur=0.8, color="main")]),
    # guard: shield up, falcata cocked, the storm settling on his shoulders
    K(0.4, GUARD, ease="inout", hold=1.0,
      fx=[FX("burst", anchor="root", size=3.4, count=26, dur=2.0, color="accent", motif="snow"),
          FX("burst", anchor="feet", size=2.6, count=16, dur=2.0, color="second", motif="ember")]),
], notes="Kneels at the altar, offers the sword, swears on it, rises in a snowstorm, touches the eye, flings wide, spins.")

KIT = Kit("Hannibal", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="Heavy campaigner: shield forward, falcata cocked, beasts from behind, pockets snapping shut.")
