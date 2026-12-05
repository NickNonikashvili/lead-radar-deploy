"""The Fire-Thief (God Tier, Valor, bare hands with chains on his forearms and a fennel stalk): steal it, then give it away.

Two halves of one titan: the sly, quick-handed trickster (tiptoe creeping, snatches, an innocent whistle, a sprinter's
burst) and the heavy, chained giant of the mountain (sumo stamps, hauling chains, a body that strains and breaks
free). Whatever he takes, he hands on: his gifts are tossed underhand, offered with both hands, and followed by a bow.
  M1   chain-and-stalk string: a flamboyant backhand chain lash on one leg, a rising underhand chain crack onto the
       toes, a two-handed fennel-stalk swing that wraps round his shoulder trailing embers, and a chain cast and
       haul that drags the target in.
  Z    The Ember in the Fennel: two tiptoe sneaking steps, hands raised, a lightning lunge with an open palm that
       pulls a thread of fire out of the target, the fist yanked home, the ember tucked into the stalk behind his
       back, a look left and right, and an innocent rock on his heels.
  X    Down from the Hearth of Heaven: a sprinter's start on one knee, hips up, then he explodes into a bounding,
       leaning comet-run with his arms swept back, and finishes with a flying front kick.
  C    Fire for the Clay-Born: he cups the ember and blows on it twice, tosses it underhand to a friend far away,
       and makes a deep courtier's bow with one arm swept out.
  V    Chained on the Caucasus: a sumo stamp raises the peak, both arms cast the chains out like a net, he hauls
       them taut twice, points up, follows the bronze eagle's dive down with his arm, and dusts off his hands.
  F    Torch Lit at the Sun's Wheel: he climbs the sky hand over hand, thrusts his torch into the sun's wheel on one
       tiptoe, sweeps three walls of sunfire with three huge torch swings, then crouches and springs up throwing
       the Gift open in both hands.
  Awaken  Unchained by the Hero's Arrow: kneeling, wrists chained above his head, he strains twice and flinches from
       the eagle; the arrow strikes and he wrenches his wrists apart, rises free, pushes the ring made from his
       chain onto his finger, and raises that fist to the sky.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


SHIKO_R = {"RightUpperLeg": (30, 0, 62), "RightLowerLeg": (-55, 0, 0), "RightFoot": (-10, 0, 0)}   # sumo leg raise
FRONT_KICK = {"RightUpperLeg": (88, 0, 4), "RightLowerLeg": (-8, 0, 0), "RightFoot": (-30, 0, 0),
              "LeftUpperLeg": (55, 0, -6), "LeftLowerLeg": (-105, 0, 0), "LeftFoot": (-20, 0, 0)}
CUPPED = dict(R=(-0.08, 0.15, -0.55, 0.4), rw=(0, 0, 60), L=(0.08, 0.15, -0.55, 0.4), lw=(0, 0, -60))
INNOCENT = S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.3, -0.5, 0.45, 0.5),
             L=(-0.3, -0.5, 0.45, 0.5), feet=stand(0.45))                  # hands clasped behind his back

# =========================================================================================== M1: chain-and-stalk string
M1 = [
    # 1. up on the right leg, left knee high, the left forearm's chain lashes backhand across at head height
    Clip([
        K(0.12, S(lt=(-6, -40, 0), lt_p=(0, -0.45, 0), ut=(-2, -25, 0), L=turned(-65, (0.6, 0.35, -0.6, 0.6)),
                  R=(0.5, -0.4, 0.2, 0.7), feet=wide(1.0))),
        K(0.08, S(lt=(4, 35, 0), lt_p=(0, -0.05, 0), ut=(6, 20, 0), head=(-4, 0, 0),
                  L=turned(55, (-0.95, 0.25, -0.2, 0.97)), lw=(-30, 0, 0), R=(0.55, -0.35, 0.25, 0.75),
                  feet=one_leg("R", 1.0), legs=knee_lift("L", 85, -95)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=11, arc=150, tilt=10, spin=-1, width=1.2, dur=0.22, color="second",
                 particles=True),
              FX("burst", anchor="hand_l", size=1.0, count=12, dur=0.35, color="main", motif="ember")]),
        K(0.16, S(lt=(2, 30, 0), lt_p=(0, -0.08, 0), ut=(4, 16, 0), head=(-2, 0, 0),
                  L=turned(46, (-0.9, 0.15, -0.2, 0.92)), R=(0.55, -0.4, 0.25, 0.75), feet=one_leg("R", 1.0),
                  legs=knee_lift("L", 80, -95)), hold=0.08),
        K(0.1, S(lt=(-2, 20, 0), lt_p=(0, -0.3, 0), ut=(2, 10, 0), L=turned(30, (-0.7, -0.2, -0.3, 0.85)),
                 R=(0.5, -0.4, 0.2, 0.75), feet=lunge("L", 0.8)), ease="inout"),
    ], notes="Up on one leg with the knee high, a flamboyant backhand chain lash at head height."),
    # 2. dipped low and back, the right forearm's chain cracks upward as he rises onto his toes
    Clip([
        K(0.12, S(lt=(-24, 20, 0), lt_p=(0, -0.7, 0), ut=(-8, 10, 0), R=(0.45, -0.7, 0.5, 0.95), rw=(30, 0, 0),
                  L=(-0.4, 0.0, -0.6, 0.7), feet=lunge("L", 1.1))),
        K(0.08, S(lt=(12, -10, 0), lt_p=(0, -0.05, 0), ut=(12, -8, 0), head=(-10, 0, 0), R=(0.2, 0.85, -0.5, 0.97),
                  rw=(-30, 0, 0), L=(-0.5, -0.3, 0.3, 0.8), feet=tiptoe(0.55)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=86, spin=1, width=1.2, dur=0.22, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.4, count=14, dur=0.4, color="main", motif="ember")]),
        K(0.16, S(lt=(8, -8, 0), lt_p=(0, -0.1, 0), ut=(8, -6, 0), head=(-8, 0, 0), R=(0.25, 0.8, -0.45, 0.92),
                  rw=(-20, 0, 0), L=(-0.5, -0.35, 0.3, 0.8), feet=tiptoe(0.55)), hold=0.1),
    ], notes="Dipped low, then a rising underhand chain crack as he comes up onto his toes."),
    # 3. the fennel stalk in both hands: a big flat swing from right to left that wraps round his shoulder
    Clip([
        K(0.13, S(lt=(-6, -45, 0), lt_p=(0, -0.55, 0), ut=(-2, -30, 0), head=(0, 20, 0),
                  R=turned(-75, (0.5, 0.15, 0.4, 0.7)), L=turned(-75, (0.2, 0.1, -0.35, 0.55)), feet=wide(1.15))),
        K(0.09, S(lt=(-10, 30, 0), lt_p=(0, -0.65, 0), ut=(-4, 20, 0), head=(4, -10, 0),
                  R=turned(50, (-0.2, 0.0, -0.95, 0.97)), L=turned(50, (-0.35, 0.0, -0.85, 0.9)), feet=wide(1.2)),
          snap=0.18, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=12, arc=200, tilt=-4, spin=-1, width=1.6, dur=0.3, color="accent",
                 particles=True),
              FX("trail", anchor="hands", dur=0.4, width=2.0, afterimages=3, color="second"),
              FX("burst", anchor="front", dist=5, size=1.6, count=18, dur=0.9, color="second", motif="ember")]),
        K(0.16, S(lt=(-4, 50, 0), lt_p=(0, -0.55, 0), ut=(0, 30, 0), head=(0, -25, 0),
                  R=turned(80, (-0.55, 0.45, 0.2, 0.7)), L=turned(80, (-0.4, 0.35, 0.05, 0.6)), feet=wide(1.15)),
          hold=0.08),
    ], notes="A two-handed fennel-stalk swing from right to left, wrapping round his shoulder and trailing embers."),
    # 4. the chain cast out with the right arm, then hauled back with both hands as he leans away: dragged 6 studs
    Clip([
        K(0.12, S(lt=(4, -30, 0), lt_p=(0, -0.35, 0), ut=(6, -20, 0), R=turned(-50, (0.5, 0.6, 0.45, 0.9)),
                  L=(-0.3, -0.2, -0.6, 0.6), feet=lunge("L", 0.9))),
        K(0.08, S(lt=(-16, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.12, 0.1, -1, 0.97),
                  L=(-0.35, -0.2, -0.6, 0.6), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.06, hit=True,
          fx=[FX("tether", anchor="hand_r", dist=6, width=1.0, dur=0.6, color="rim"),
              FX("burst", anchor="front", dist=6, size=1.4, count=12, dur=0.4, color="second", motif="ember")]),
        K(0.12, S(lt=(18, 0, 0), lt_p=(0, -0.6, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.25, -0.2, -0.25, 0.5),
                  L=(-0.1, -0.15, -0.4, 0.6), feet=lunge("L", 1.3)), snap=0.15, hitstop=0.1, hit=(0.0, 0.1),
          fx=[FX("tether", anchor="hands", dist=6, width=1.2, dur=0.4, color="rim"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.18, S(lt=(14, 0, 0), lt_p=(0, -0.55, 0), ut=(6, 0, 0), head=(-2, 0, 0), R=(0.3, -0.3, -0.15, 0.5),
                  L=(-0.05, -0.25, -0.35, 0.55), feet=lunge("L", 1.3)), hold=0.2),
    ], notes="The chain cast out with the right arm and hauled back with both hands as he leans away, dragging the "
             "target 6 studs; 0.3 s stagger."),
]

# =========================================================================================== Z: The Ember in the Fennel
SNEAK = S(lt=(-14, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.3, 0.3, -0.5, 0.5), rw=(40, 0, 0),
          L=(-0.3, 0.35, -0.45, 0.5), lw=(40, 0, 0))
Z = Move(
    tap=Clip([
        # two tiptoe sneaking steps, hands raised and fingers curled
        K(0.3, tweak(SNEAK, lt=(-14, 10, 0), feet={"L": (-0.45, -0.7, 0.2, -30), "R": (0.5, 0.4, 0.25, -30)}),
          ease="inout"),
        K(0.3, tweak(SNEAK, lt=(-14, -10, 0), feet={"R": (0.45, -0.7, 0.2, -30), "L": (-0.5, 0.4, 0.25, -30)}),
          ease="inout"),
        K(0.25, tweak(SNEAK, lt=(-22, 0, 0), lt_p=(0, -0.6, 0), feet=lunge("L", 0.8)), ease="inout",
          label="gather", hold=0.2, tremble=0.8,
          fx=[FX("charge", anchor="hand_r", size=1.4, dur=0.5, color="main")]),
        # the lunge: an open palm flares blue-white on the target's chest...
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.08, 0.15, -1, 0.97),
                 rw=(-60, 0, 0), L=(-0.5, -0.3, 0.4, 0.8), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.14, hit=True, mark=["VFX_Lunge", "GrabStart"], label="release",
          fx=[FX("burst", anchor="hand_r", size=2.0, count=18, dur=0.5, color="main", motif="spark"),
              FX("trail", anchor="root", dur=0.3, width=2.0, afterimages=3, color="main")]),
        # ...and closes on a thread of orange fire, yanked home
        K(0.12, S(lt=(10, 10, 0), lt_p=(0, -0.45, 0), ut=(8, 6, 0), head=(-4, 0, 0), R=(0.3, 0.1, -0.2, 0.45),
                  L=(-0.5, -0.3, 0.3, 0.8), feet=lunge("L", 1.2)), snap=0.2, hitstop=0.08, hit=(0.0, 0.1),
          mark=["VFX_Snatch", "GrabEnd"],
          fx=[FX("tether", anchor="hand_r", dist=15, width=0.9, dur=0.4, color="second"),
              FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.6, color="second", motif="ember")]),
        # he tucks it into the stalk behind his back...
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(0, 0, 0), R=(0.3, -0.5, 0.45, 0.5),
                 L=(-0.5, -0.4, 0.2, 0.8), feet=stand(0.5)), ease="inout",
          fx=[FX("burst", anchor="root", size=1.2, count=10, dur=0.6, color="second", motif="ember")]),
        # ...looks left, looks right...
        K(0.3, tweak(INNOCENT, head=(4, 40, 0)), ease="inout", hold=0.1),
        K(0.35, tweak(INNOCENT, head=(4, -40, 0)), ease="inout", hold=0.1),
        # ...and rocks on his heels, all innocence
        K(0.25, tweak(INNOCENT, lt=(10, 0, 0), feet=tiptoe(0.45)), ease="inout"),
        K(0.25, tweak(INNOCENT, lt=(2, 0, 0), head=(10, 0, 8)), ease="inout"),
        K(0.25, tweak(INNOCENT, lt=(10, 0, 0), feet=tiptoe(0.45)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="root", size=1.4, count=10, dur=1.4, color="second", motif="ember")]),
    ], notes="Two tiptoe sneaking steps, a lightning lunge with an open palm, the thread of fire yanked home, tucked "
             "into the stalk behind his back, a look left and right, an innocent rock on his heels."),
    strike=strike("point", knock="none", power=0, radius=14, centre=15),
    motion=dash("VFX_Lunge", "VFX_Snatch", 15),
    hold_fx=[FX("cone", anchor="front", length=40, angle=40, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hand_r", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Down from the Hearth of Heaven
RUN = S(lt=(-48, 0, 0), lt_p=(0, -0.4, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.35, -0.35, 0.85, 0.95),
        L=(-0.35, -0.35, 0.85, 0.95))                                      # leaning comet run, arms swept back
X = Move(
    tap=Clip([
        # a sprinter's start: down on one knee, fingertips on the ground...
        K(0.3, S(lt=(-50, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.3, -0.9, -0.3, 0.95),
                 L=(-0.3, -0.9, -0.3, 0.95), feet=kneel("R")), ease="inout",
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.6, color="second", motif="ember")]),
        # ...set: hips up, quivering
        K(0.25, S(lt=(-62, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(36, 0, 0), R=(0.3, -0.85, -0.45, 0.95),
                  L=(-0.3, -0.85, -0.45, 0.95), feet=lunge("L", 1.2)), ease="inout", label="gather", hold=0.25,
          tremble=1.5,
          fx=[FX("charge", anchor="root", size=2.4, dur=0.5, color="second")]),
        # he explodes into a bounding comet-run
        K(0.1, tweak(RUN, lt_p=(0, 0.35, 0), feet=air(0.5, 0.5), air=True), ease="out", mark="VFX_Dash",
          label="release", hit=(0.0, 0.7),
          fx=[FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=7, color="second"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.6, color="second", motif="ember")]),
        K(0.14, tweak(RUN, feet=lunge("L", 1.4)), ease="in"),
        K(0.14, tweak(RUN, lt_p=(0, 0.35, 0), R=(0.3, -0.3, 0.9, 0.95), L=(-0.4, -0.4, 0.8, 0.95),
                      feet=air(0.5, 0.5), air=True), ease="out"),
        K(0.14, tweak(RUN, feet=lunge("R", 1.4)), ease="in",
          fx=[FX("burst", anchor="feet", size=2.0, count=16, dur=0.5, color="second", motif="ember")]),
        # the flying front kick that knocks the last one into the air
        K(0.1, S(lt=(18, 0, 0), lt_p=(0, 0.8, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.6, 0.1, 0.5, 0.9),
                 L=(-0.6, 0.2, 0.4, 0.9), feet=air(0.5, 0.5), legs=FRONT_KICK, air=True),
          snap=0.2, hitstop=0.16, hit=True, mark="VFX_Kick",
          fx=[FX("burst", anchor="front", dist=4, size=3.0, count=26, dur=0.7, color="second", motif="ember"),
              FX("pillar", anchor="front", dist=4, radius=4, height=36, dur=0.6, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.22, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.5, -0.3, -0.4, 0.85),
                  L=(-0.5, -0.3, 0.3, 0.85), feet=lunge("R", 1.0)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=8, dur=0.5, width=1.4, color="second")]),
        K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-2, 0, 0), R=(0.4, -0.7, -0.15, 0.8),
                 L=(-0.4, -0.7, -0.15, 0.8), feet=stand(0.6)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="second", motif="ember")]),
    ], notes="A sprinter's start on one knee, hips up, then a bounding leaning comet-run with arms swept back and a "
             "flying front kick."),
    strike=strike("line", knock="up", power=10, reach=60, width=8),
    motion=dash("VFX_Dash", "VFX_Kick", 55),
    hold_fx=[FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Fire for the Clay-Born
C = Move(
    tap=Clip([
        # he cups the ember and bends to blow on it...
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.25, 0), ut=(-8, 0, 0), head=(-20, 0, 0), **CUPPED, feet=stand(0.5)),
          ease="inout",
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.8, color="second")]),
        K(0.25, S(lt=(-12, 0, 0), lt_p=(0, -0.3, 0), ut=(-14, 0, 0), head=(-26, 0, 0), **CUPPED, feet=stand(0.5)),
          ease="inout",
          fx=[FX("burst", anchor="hands", size=1.4, count=12, dur=0.6, color="second", motif="ember")]),
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.25, 0), ut=(-6, 0, 0), head=(-16, 0, 0), **CUPPED, feet=stand(0.5)),
          ease="inout"),
        # ...twice: it blazes up in his hands
        K(0.25, S(lt=(-12, 0, 0), lt_p=(0, -0.3, 0), ut=(-14, 0, 0), head=(-26, 0, 0), **CUPPED, feet=stand(0.5)),
          ease="inout", label="gather", hold=0.2, tremble=0.6,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.6, color="second"),
              FX("burst", anchor="hands", size=2.0, count=18, dur=0.6, color="main", motif="ember")]),
        # the wind-up: hands swung down and back past his hip, a step in
        K(0.25, S(lt=(-16, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.15, -0.8, 0.5, 0.9),
                  L=(-0.05, -0.8, 0.5, 0.9), feet=lunge("L", 1.0)), ease="inout"),
        # the underhand toss: a ball of orange fire arcs away to a friend
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.15, 0.55, -0.8, 0.97),
                  rw=(0, 0, 60), L=(-0.15, 0.5, -0.82, 0.97), lw=(0, 0, -60), feet=lunge("L", 1.1)),
          snap=0.15, hitstop=0.08, hit=(0.7, 1.0), mark="Release", label="release",
          fx=[FX("projectile", anchor="hands", size=3.6, range=60, speed=80, lob=True, trail=True, impact=True,
                 color="second"),
              FX("burst", anchor="front", dist=60, size=4.0, count=34, dur=1.2, color="second", motif="ember",
                 delay=0.75),
              FX("ring", anchor="front", dist=60, radius=12, dur=0.9, width=2.4, count=2, color="rim", delay=0.75)]),
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.2, 0.5, -0.75, 0.92),
                 L=(-0.2, 0.45, -0.78, 0.92), feet=lunge("L", 1.1)), hold=0.25),
        # and a deep courtier's bow: hand on heart, the other arm swept out to the side
        K(0.45, S(lt=(-40, 0, 0), lt_p=(0, -0.3, 0), ut=(-12, 0, 0), head=(-14, 0, 0), R=(-0.15, 0.05, -0.55, 0.38),
                  L=(-0.85, -0.3, 0.3, 0.95), feet=lunge("R", 0.6)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="rim", motif="ember")]),
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.45, -0.65, -0.2, 0.8),
                 L=(-0.45, -0.65, -0.2, 0.8), feet=stand(0.55)), ease="inout", hold=0.2),
    ], notes="Cups the ember and blows on it twice, tosses it underhand to a friend far away, and makes a deep "
             "courtier's bow with one arm swept out."),
    strike=strike("circle", knock="none", power=6, radius=12, centre=60),
    hold_fx=[FX("zone", anchor="feet", radius=20, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hands", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Chained on the Caucasus
V = Move(
    tap=Clip([
        # a sumo stamp: the right leg lifted high to the side, the body leaning over the left...
        K(0.35, S(lt=(-10, 0, -18), lt_p=(0, -0.35, 0), ut=(-6, 0, 10), head=(4, 0, 12), R=(0.5, -0.5, -0.3, 0.6),
                  L=(-0.4, -0.6, -0.35, 0.6), feet=one_leg("L", 1.0), legs=SHIKO_R), ease="inout", hold=0.15,
          tremble=1.0),
        # ...stamped down: the peak bursts up far ahead
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.5, -0.6, -0.4, 0.6),
                 L=(-0.5, -0.6, -0.4, 0.6), feet=wide(1.3)), ease="in", hitstop=0.14, mark="VFX_Erupt",
          fx=[FX("cracks", anchor="front", dist=50, radius=20, dur=1.6, color="second"),
              FX("hero", shape="tower", species="peak", anchor="front", dist=50, size=26, strike=0.8, dur=3.6,
                 color="dark", color2="rim"),
              FX("ring", anchor="feet", radius=10, dur=0.6, width=2.0, color="second"),
              FX("shake", intensity=0.6, dur=0.4)]),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.8, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.45, -0.55, -0.4, 0.6),
                 L=(-0.45, -0.55, -0.4, 0.6), feet=wide(1.3)), ease="inout", label="gather", hold=0.15,
          tremble=1.0),
        # both arms cast the chains out like a net...
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.5, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.5, 0.75, 0.35, 0.92),
                 L=(-0.5, 0.75, 0.35, 0.92), feet=lunge("L", 1.0)), ease="inout", label="release"),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.35, 0.1, -0.95, 0.97),
                 L=(-0.35, 0.1, -0.95, 0.97), feet=lunge("L", 1.4)), snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("tether", anchor="hands", dist=40, width=1.4, dur=1.2, color="rim"),
              FX("hero", shape="chains", anchor="front", dist=50, size=20, strike=0.2, dur=2.4, color="rim",
                 color2="second"),
              FX("burst", anchor="front", dist=50, size=3.0, count=24, dur=0.8, color="second", motif="ember")]),
        # ...and hauls them taut, twice
        K(0.2, S(lt=(20, 0, 0), lt_p=(0, -0.7, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.25, -0.1, -0.35, 0.5),
                 L=(-0.25, -0.1, -0.35, 0.5), feet=lunge("L", 1.4)), ease="out", tremble=2.0, hold=0.1,
          fx=[FX("tether", anchor="hands", dist=40, width=1.6, dur=0.6, color="rim")]),
        K(0.14, S(lt=(-2, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.3, 0.0, -0.7, 0.75), L=(-0.3, 0.0, -0.7, 0.75),
                  feet=lunge("L", 1.3)), ease="out"),
        K(0.2, S(lt=(22, 0, 0), lt_p=(0, -0.72, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.25, -0.12, -0.32, 0.5),
                 L=(-0.25, -0.12, -0.32, 0.5), feet=lunge("L", 1.4)), ease="out", tremble=2.5, hold=0.12),
        # he points up: the bronze eagle screams down...
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(22, 0, 0), R=(0.2, 1, -0.2, 0.97),
                  L=(-0.3, -0.2, -0.5, 0.6), feet=stand(0.7)), ease="out", hold=0.15,
          fx=[FX("hero", shape="bird", species="eagle", anchor="front", dist=50, size=30, strike=0.5, dur=2.4,
                 color="second", color2="rim")]),
        # ...and his arm follows its dive down onto the peak
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, -0.3, -0.95, 0.97),
                  L=(-0.4, -0.3, 0.2, 0.7), feet=lunge("L", 1.2)), ease="in", hitstop=0.25, hit=True,
          mark="Impact",
          fx=[FX("ring", anchor="front", dist=50, radius=20, dur=1.0, width=3.5, count=3, color="second"),
              FX("burst", anchor="front", dist=50, size=6.0, count=44, dur=1.0, color="second", motif="ember"),
              FX("debris", anchor="front", dist=50, count=20, size=2.4, dur=1.4),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.9, dur=0.5)]),
        # dusting off his hands
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.05, 0.0, -0.5, 0.42),
                 L=(-0.1, -0.05, -0.5, 0.45), feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.2, 0.0, -0.45, 0.42),
                  L=(-0.25, -0.05, -0.48, 0.45), feet=stand(0.6)), ease="inout",
          fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.6, color="dark", motif="rock")]),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.05, 0.0, -0.5, 0.42),
                  L=(-0.1, -0.05, -0.5, 0.45), feet=stand(0.6)), ease="inout", hold=0.25),
    ], notes="A sumo stamp raises the peak, both arms cast the chains out, he hauls them taut twice, points up and "
             "follows the bronze eagle's dive down with his arm, and dusts off his hands."),
    strike=strike("circle", knock="up", power=9, radius=20, centre=50),
    hold_fx=[FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="rim"),
             FX("cracks", anchor="feet", radius=14, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Torch Lit at the Sun's Wheel
CLIMB_R = S(lt=(6, 10, 0), lt_p=(0, -0.05, 0), ut=(8, 6, 0), head=(18, 0, 0), R=(0.25, 1, -0.15, 0.97),
            L=(-0.3, 0.45, -0.3, 0.55), feet=one_leg("R", 0.7), legs=knee_lift("L", 70, -90))
CLIMB_L = S(lt=(6, -10, 0), lt_p=(0, -0.05, 0), ut=(8, -6, 0), head=(18, 0, 0), L=(-0.25, 1, -0.15, 0.97),
            R=(0.3, 0.45, -0.3, 0.55), feet=one_leg("L", 0.7), legs=knee_lift("R", 70, -90))
F = Move(
    tap=Clip([
        # he climbs the sky, hand over hand
        K(0.4, CLIMB_R, ease="inout", mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.55, dur=9.0),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="second")]),
        K(0.4, CLIMB_L, ease="inout"),
        K(0.4, CLIMB_R, ease="inout"),
        # on one tiptoe he thrusts his torch into the sun's wheel: it blazes over the whole field
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, 0.1, 0), ut=(12, 0, 0), head=(22, 0, 0), R=(0.08, 1, -0.05, 0.97),
                 L=(-0.6, 0.1, 0.2, 0.85), feet={"L": (-0.3, 0.0, 0.3, -35), "R": (0.5, 0.3, 0.9, -30)},
                 legs=knee_lift("R", 40, -70)), ease="out", label="gather", hold=0.35, tremble=1.5,
          fx=[FX("hero", shape="emblem", species="gear", anchor="feet", dist=0, size=120, strike=1.0, dur=5.5,
                 color="second", color2="rim"),
              FX("field", anchor="feet", radius=120, dur=6.0, color="second"),
              FX("pillar", anchor="feet", radius=6, height=160, dur=1.0, color="rim")]),
        # three huge torch swings: three walls of sunfire sweep the ground
        K(0.25, S(lt=(-10, -50, 0), lt_p=(0, -0.6, 0), ut=(-4, -25, 0), head=(0, 30, 0),
                  R=turned(-75, (0.6, 0.3, 0.7, 0.92)), L=turned(-75, (-0.4, -0.3, -0.6, 0.8)), feet=wide(1.25)),
          ease="inout", label="release"),
        K(0.12, S(lt=(-16, 40, 0), lt_p=(0, -0.7, 0), ut=(-6, 20, 0), head=(4, -20, 0),
                  R=turned(60, (0.2, -0.3, -0.95, 0.97)), L=turned(60, (-0.6, -0.3, 0.5, 0.85)), feet=wide(1.3)),
          snap=0.18, hitstop=0.16, hit=True,
          fx=[FX("slash", anchor="root", radius=40, arc=200, tilt=2, spin=1, width=5.0, dur=0.7, fly=60,
                 color="second", particles=True),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.25, S(lt=(-10, 50, 0), lt_p=(0, -0.6, 0), ut=(-4, 25, 0), head=(0, -30, 0),
                  R=turned(75, (-0.5, 0.6, -0.3, 0.92)), L=turned(75, (-0.5, -0.3, -0.5, 0.8)), feet=wide(1.25)),
          ease="inout"),
        K(0.12, S(lt=(-16, -40, 0), lt_p=(0, -0.7, 0), ut=(-6, -20, 0), head=(4, 20, 0),
                  R=turned(-60, (0.3, -0.3, -0.95, 0.97)), L=turned(-60, (-0.5, -0.3, 0.5, 0.85)), feet=wide(1.3)),
          snap=0.18, hitstop=0.16, hit=True,
          fx=[FX("slash", anchor="root", radius=40, arc=200, tilt=2, spin=-1, width=5.0, dur=0.7, fly=60,
                 color="second", particles=True),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.15, 0.95, 0.25, 0.95),
                  L=(-0.5, 0.0, -0.4, 0.75), feet=lunge("L", 1.0)), ease="inout"),
        K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, -0.5, -0.85, 0.97),
                  L=(-0.5, -0.2, 0.3, 0.8), feet=lunge("L", 1.5)), snap=0.18, hitstop=0.18, hit=True,
          fx=[FX("slash", anchor="root", radius=40, arc=180, tilt=86, spin=-1, width=5.0, dur=0.7, fly=60,
                 color="second", particles=True),
              FX("cracks", anchor="front", dist=30, radius=30, dur=2.0, color="second"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # then he gives it away: down into a crouch, hands cupped low...
        K(0.35, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(-10, 0, 0), R=(0.1, -0.4, -0.55, 0.5),
                  rw=(0, 0, 60), L=(-0.1, -0.4, -0.55, 0.5), lw=(0, 0, -60), feet=wide(1.1)), ease="inout",
          hold=0.2, tremble=1.5,
          fx=[FX("charge", anchor="hands", size=4.0, dur=0.6, color="second")]),
        # ...and up, the Gift thrown open in both hands
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 0.6, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.6, 0.8, -0.1, 0.97),
                  rw=(-40, 0, 0), L=(-0.6, 0.8, -0.1, 0.97), lw=(-40, 0, 0), feet=air(0.5, 0.4), air=True),
          snap=0.15, hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd"],
          fx=[FX("ring", anchor="feet", radius=40, dur=1.2, width=5.0, count=4, color="second"),
              FX("burst", anchor="root", size=8.0, count=54, dur=1.4, color="second", motif="ember"),
              FX("pillar", anchor="feet", radius=14, height=160, dur=1.0, color="rim"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.7, 0.5, -0.2, 0.95),
                 L=(-0.7, 0.5, -0.2, 0.95), feet=wide(0.9)), ease="in", mark="Land"),
        K(0.5, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.85, 0.3, -0.2, 0.95),
                 rw=(0, 0, 60), L=(-0.85, 0.3, -0.2, 0.95), lw=(0, 0, -60), feet=stand(0.65)), ease="inout",
          hold=0.8,
          fx=[FX("aura", anchor="root", size=2.4, dur=3.0, color="second"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="rim", motif="ember")]),
    ], notes="Climbs the sky hand over hand, thrusts his torch into the sun's wheel on one tiptoe, three huge torch "
             "swings sweep three walls of sunfire, then crouches and springs up throwing the Gift open."),
    strike=strike("circle", knock="back", power=12, at="VFX_Ultimate", radius=40),
    hold_fx=[FX("field", anchor="feet", radius=80, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Unchained by the Hero's Arrow
CHAINED = S(lt=(-6, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), head=(-26, 0, 0), R=(-0.12, 0.98, -0.1, 0.92),
            L=(0.12, 0.98, -0.1, 0.92), feet=kneel("R"))                   # kneeling, wrists chained above his head
AWAKEN = Clip([
    K(0.6, CHAINED, ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("hero", shape="chains", anchor="root", dist=0, size=12, strike=0.2, dur=3.4, color="dark",
             color2="rim")]),
    # he strains against the chains, twice
    K(0.3, tweak(CHAINED, lt=(-16, 0, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.15, 0.92, -0.3, 0.86),
                 L=(0.15, 0.92, -0.3, 0.86)), ease="out", tremble=2.5, hold=0.2,
      fx=[FX("burst", anchor="hands", size=1.2, count=12, dur=0.5, color="rim", motif="spark")]),
    K(0.3, CHAINED, ease="inout"),
    K(0.3, tweak(CHAINED, lt=(-18, 8, 0), ut=(-12, 6, 0), head=(-8, 10, 0), R=(-0.15, 0.9, -0.32, 0.86),
                 L=(0.15, 0.9, -0.32, 0.86)), ease="out", tremble=3.0, hold=0.2,
      fx=[FX("burst", anchor="hands", size=1.4, count=14, dur=0.5, color="rim", motif="spark")]),
    # the eagle's shadow: he looks up and flinches away
    K(0.25, tweak(CHAINED, lt=(4, -20, 0), ut=(6, -15, 0), head=(20, 30, 0)), ease="out", hold=0.35,
      mark="VFX_Windup",
      fx=[FX("hero", shape="bird", species="eagle", anchor="front", dist=10, size=14, strike=0.4, dur=1.6,
             color="second", color2="rim")]),
    # the arrow strikes the chain: he wrenches his wrists apart and is free
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.7, 0), ut=(14, 0, 0), head=(-6, 0, 0), R=(0.85, 0.5, -0.1, 0.97),
              L=(-0.85, 0.5, -0.1, 0.97), feet=kneel("R")), snap=0.15, hitstop=0.22,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("burst", anchor="hands", size=3.0, count=30, dur=0.8, color="rim", motif="spark"),
          FX("pillar", anchor="feet", radius=7, height=150, dur=1.0, color="rim"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="second", motif="ember"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # he rises, free
    K(0.6, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.75, 0.3, -0.2, 0.95),
             L=(-0.75, 0.3, -0.2, 0.95), feet=stand(0.65)), ease="inout", hold=0.5,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="rim")]),
    # a link of his chain pushed onto his finger as a ring...
    K(0.4, S(lt=(-4, 0, 0), lt_p=(0, -0.15, 0), ut=(-4, 0, 0), head=(-22, 0, 0), R=(-0.05, 0.05, -0.6, 0.45),
             L=(0.12, 0.0, -0.6, 0.45), feet=stand(0.6)), ease="inout"),
    K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.15, 0), ut=(-4, 0, 0), head=(-22, 0, 0), R=(-0.05, 0.05, -0.6, 0.45),
             L=(0.02, 0.05, -0.55, 0.4), feet=stand(0.6)), ease="inout", hold=0.3,
      fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.8, color="rim", motif="spark")]),
    # ...and that fist raised to the sky
    K(0.35, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.2, 1, 0.0, 0.97),
              L=(-0.45, -0.6, 0.1, 0.6), feet=wide(0.9)), ease="out", hold=1.0, tremble=0.6,
      fx=[FX("pillar", anchor="hand_r", radius=3, height=60, dur=0.8, color="rim"),
          FX("burst", anchor="hand_r", size=2.0, count=18, dur=1.4, color="second", motif="ember")]),
], notes="Kneeling with his wrists chained above his head, he strains twice, flinches from the eagle, wrenches his "
         "wrists apart as the arrow strikes, rises free, pushes the chain-ring onto his finger and raises that fist.")

KIT = Kit("The Fire-Thief", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
