"""The Fire-Thief (God Tier, Valor, bare hands with chains on his forearms and a fennel stalk): steal it, then give it away.

Two halves of one titan: the sly, quick-handed trickster (tiptoe creeping, snatches, an innocent rock on his heels, a
sprinter's burst) and the heavy, chained giant of the mountain (sumo stamps, hauling chains, a body that strains and
breaks free). Whatever he takes, he hands on: his gifts are tossed underhand, offered with both hands, and followed by
a bow. v5: staged moves, tails, recasts, contact hitstop and sound cues (ABILITY_UPGRADE_PLAN.md section 3).
  M1   chain-and-stalk string: a flamboyant backhand chain lash on one leg, a rising underhand chain crack onto the
       toes, a two-handed fennel-stalk swing that wraps round his shoulder trailing embers, and a chain cast and
       haul that drags the target in.
  Z    The Ember in the Fennel: one tiptoe step, the palm cocked and glowing (the warning), a lightning lunge that
       pulls a thread of fire out of the target, the fist yanked home and tucked into the stalk | tail: a look left
       and right, an innocent rock on his heels.
  X    Down from the Hearth of Heaven: a sprinter's start on one knee, a bounding comet-run, a flying front kick, down
       low | recast on hit: Chain-Down (the chain cast up at the launched target, hauled over the shoulder, slammed).
  C    Fire for the Clay-Born: he cups the ember and blows on it, tosses it underhand to a friend far away | tail: a
       deep courtier's bow while it blooms.
  V    Chained on the Caucasus: a sumo stamp cracks the ground (0.8 s), the peak rises as both arms cast the chains
       | recast: Eagle from the Peak (haul taut, point up, follow the eagle's dive down) | tail: dusts off his hands.
  F    Torch Lit at the Sun's Wheel: he climbs the sky hand over hand (1.5 s), thrusts his torch into the wheel,
       three torch swings send three walls of sunfire, then he springs up throwing the Gift open | tail: torch-bearer
       stance.
  Awaken  Unchained by the Hero's Arrow: kneeling, wrists chained above his head, he strains twice and flinches from
       the eagle; the arrow strikes and he wrenches his wrists apart, rises free, pushes the ring made from his
       chain onto his finger, and raises that fist to the sky.
  Extras  Kindle (5+ Fire: the stalk lifted and blown alight, upper body) and KindledIdle (stalk smouldering on his
       shoulder, loop); Regrow (while stunned or rooted: wrists strained apart against gold chains, loop).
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
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=["fire_thief/chain_rattle"],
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
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=["fire_thief/chain_rattle"],
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=86, spin=1, width=1.2, dur=0.22, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.4, count=14, dur=0.4, color="main", motif="ember")]),
        K(0.16, S(lt=(8, -8, 0), lt_p=(0, -0.1, 0), ut=(8, -6, 0), head=(-8, 0, 0), R=(0.25, 0.8, -0.45, 0.92),
                  rw=(-20, 0, 0), L=(-0.5, -0.35, 0.3, 0.8), feet=tiptoe(0.55)), hold=0.1),
    ], notes="Dipped low, then a rising underhand chain crack as he comes up onto his toes."),
    # 3. the fennel stalk in both hands: a big flat swing from right to left that wraps round his shoulder (the chest
    #    leads the turn so the planted feet stay put)
    Clip([
        K(0.13, S(lt=(-6, -28, 0), lt_p=(0, -0.5, 0), ut=(-2, -42, 0), head=(0, 20, 0),
                  R=turned(-70, (0.5, 0.15, 0.4, 0.7)), L=turned(-70, (0.2, 0.1, -0.35, 0.55)), feet=wide(1.05)),
          ease="inout"),
        K(0.09, S(lt=(-10, 18, 0), lt_p=(0, -0.6, 0), ut=(-4, 32, 0), head=(4, -10, 0),
                  R=turned(50, (-0.2, 0.0, -0.95, 0.97)), L=turned(50, (-0.35, 0.0, -0.85, 0.9)), feet=wide(1.1)),
          snap=0.18, hitstop=0.07, hit=True, mark="ComboWindow@+0.12", sfx=["fire_thief/stalk_swing"],
          fx=[FX("slash", anchor="root", radius=12, arc=200, tilt=-4, spin=-1, width=1.6, dur=0.3, color="accent",
                 particles=True),
              FX("trail", anchor="hands", dur=0.4, width=2.0, afterimages=3, color="second"),
              FX("burst", anchor="front", dist=5, size=1.6, count=18, dur=0.9, color="second", motif="ember")]),
        K(0.16, S(lt=(-4, 32, 0), lt_p=(0, -0.52, 0), ut=(0, 48, 0), head=(0, -25, 0),
                  R=turned(80, (-0.55, 0.45, 0.2, 0.7)), L=turned(80, (-0.4, 0.35, 0.05, 0.6)), feet=wide(1.1)),
          hold=0.08),
    ], notes="A two-handed fennel-stalk swing from right to left, wrapping round his shoulder and trailing embers."),
    # 4. the chain cast out with the right arm, then hauled back with both hands as he leans away: dragged 6 studs
    Clip([
        K(0.12, S(lt=(4, -30, 0), lt_p=(0, -0.35, 0), ut=(6, -20, 0), R=turned(-50, (0.5, 0.6, 0.45, 0.9)),
                  L=(-0.3, -0.2, -0.6, 0.6), feet=lunge("L", 0.9))),
        K(0.08, S(lt=(-16, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.12, 0.1, -1, 0.97),
                  L=(-0.35, -0.2, -0.6, 0.6), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.06, hit=True,
          sfx=["fire_thief/chain_rattle"],
          fx=[FX("tether", anchor="hand_r", dist=6, width=1.0, dur=0.6, color="rim"),
              FX("burst", anchor="front", dist=6, size=1.4, count=12, dur=0.4, color="second", motif="ember")]),
        K(0.12, S(lt=(18, 0, 0), lt_p=(0, -0.6, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.25, -0.2, -0.25, 0.5),
                  L=(-0.1, -0.15, -0.4, 0.6), feet=lunge("L", 1.3)), snap=0.15, hitstop=0.1, hit=(0.0, 0.1),
          sfx=["fire_thief/chain_clank"],
          fx=[FX("tether", anchor="hands", dist=6, width=1.2, dur=0.4, color="rim"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.18, S(lt=(14, 0, 0), lt_p=(0, -0.55, 0), ut=(6, 0, 0), head=(-2, 0, 0), R=(0.3, -0.3, -0.15, 0.5),
                  L=(-0.05, -0.25, -0.35, 0.55), feet=lunge("L", 1.3)), hold=0.2),
    ], notes="The chain cast out with the right arm and hauled back with both hands as he leans away, dragging the "
             "target 6 studs; 0.3 s stagger."),
]

# =========================================================================================== Z: The Ember in the Fennel
# Stage 1 (lock 1.15 s): one tiptoe step, the palm cocked back and flaring blue-white (the warning, 0.35 s), the
# 15-stud lunge that closes on the target's chest (the grab), the thread of fire yanked home and tucked into the stalk.
# Tail: he looks left, looks right, and rocks on his heels, all innocence.
SNEAK = S(lt=(-14, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.3, 0.3, -0.5, 0.5), rw=(40, 0, 0),
          L=(-0.3, 0.35, -0.45, 0.5), lw=(40, 0, 0))
Z = Move(
    tap=Clip([
        # one tiptoe sneaking step, hands raised and fingers curled
        K(0.22, tweak(SNEAK, lt=(-14, 10, 0), feet={"L": (-0.45, -0.7, 0.2, -30), "R": (0.5, 0.4, 0.25, -30)}),
          ease="inout"),
        # the palm cocked back at the hip, flaring: the warning
        K(0.2, S(lt=(-22, -12, 0), lt_p=(0, -0.55, 0), ut=(-6, -16, 0), head=(12, 12, 0), R=(0.5, -0.35, 0.3, 0.75),
                 rw=(-50, 0, 0), L=(-0.3, 0.3, -0.5, 0.55), lw=(40, 0, 0), feet=lunge("L", 0.9)), ease="inout",
          label="gather", hold=0.15, tremble=0.8, sfx=["fire_thief/palm_flare"],
          fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.45, color="main")]),
        # the lunge: an open palm flares blue-white on the target's chest...
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.08, 0.15, -1, 0.95),
                 rw=(-60, 0, 0), L=(-0.5, -0.3, 0.4, 0.8), feet=lunge("L", 1.6)),
          snap=0.2, tier="Heavy", hit=True, mark=["VFX_Lunge", "GrabStart"], label="release",
          fx=[FX("burst", anchor="hand_r", size=2.0, count=18, dur=0.5, color="main", motif="spark"),
              FX("trail", anchor="root", dur=0.3, width=2.0, afterimages=3, color="main")]),
        # ...and closes on a thread of orange fire, yanked home
        K(0.12, S(lt=(10, 10, 0), lt_p=(0, -0.45, 0), ut=(8, 6, 0), head=(-4, 0, 0), R=(0.3, 0.1, -0.2, 0.45),
                  L=(-0.5, -0.3, 0.3, 0.8), feet=lunge("L", 1.2)), snap=0.2, mark=["VFX_Snatch", "GrabEnd"],
          sfx=["fire_thief/steal"],
          fx=[FX("tether", anchor="hand_r", dist=15, width=0.9, dur=0.4, color="second"),
              FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.6, color="second", motif="ember")]),
        # he tucks it into the stalk behind his back
        K(0.24, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(0, 0, 0), R=(0.3, -0.5, 0.45, 0.5),
                  L=(-0.5, -0.4, 0.2, 0.8), feet=stand(0.5)), ease="inout", sfx=["fire_thief/stalk_tap"],
          fx=[FX("burst", anchor="root", size=1.2, count=10, dur=0.6, color="second", motif="ember")]),
        Tail("A look left, a look right, and an innocent rock on his heels with the ember hidden behind his back."),
        K(0.3, tweak(INNOCENT, head=(4, 40, 0)), ease="inout", hold=0.1),
        K(0.35, tweak(INNOCENT, head=(4, -40, 0)), ease="inout", hold=0.1),
        K(0.25, tweak(INNOCENT, lt=(10, 0, 0), feet=tiptoe(0.45)), ease="inout"),
        K(0.25, tweak(INNOCENT, lt=(2, 0, 0), head=(10, 0, 8)), ease="inout"),
        K(0.25, tweak(INNOCENT, lt=(10, 0, 0), feet=tiptoe(0.45)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="root", size=1.4, count=10, dur=1.4, color="second", motif="ember")]),
    ], notes="One tiptoe step, the palm cocked and glowing, a lightning lunge that snatches a thread of fire, yanked "
             "home and tucked into the stalk (stage 1, 1.15 s); tail: a look left and right, an innocent rock."),
    strike=strike("point", knock="none", power=0, radius=14, centre=15),
    motion=dash("VFX_Lunge", "VFX_Snatch", 15),
    # hold: the stalk poured out as a 40-stud flame stream where he stands (tier 3)
    release_strike=strike("line", knock="none", power=0, reach=40, width=6),
    release_motion=False,
    hold_fx=[FX("cone", anchor="front", length=40, angle=40, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hand_r", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Down from the Hearth of Heaven
# Stage 1 (lock 1.3 s): the sprinter's start (fists glowing on the ground: the warning, 0.5 s), the 55-stud
# comet-run that steals from everyone it passes, the flying front kick that launches the last one 10 studs, down low.
# Recast, on hit (0.6 s): Chain-Down - the forearm chain cast up at the launched target, hauled over his shoulder and
# slammed at his feet. Without it the target stays up for an ally (or V) and he keeps the 20% refund.
RUN = S(lt=(-48, 0, 0), lt_p=(0, -0.4, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.35, -0.45, 0.75, 0.88),
        L=(-0.35, -0.45, 0.75, 0.88))                                      # leaning comet run, arms swept back
X = Move(
    tap=Clip([
        # a sprinter's start: down on one knee, fingertips on the ground...
        K(0.2, S(lt=(-50, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.3, -0.9, -0.3, 0.95),
                 L=(-0.3, -0.9, -0.3, 0.95), feet=kneel("R")), ease="inout", sfx=["fire_thief/sprint_start"],
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.6, color="second", motif="ember")]),
        # ...set: hips up, quivering
        K(0.18, S(lt=(-62, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(36, 0, 0), R=(0.3, -0.85, -0.4, 0.88),
                  L=(-0.3, -0.85, -0.4, 0.88), feet=lunge("L", 1.2)), ease="inout", label="gather", hold=0.12,
          tremble=1.5,
          fx=[FX("charge", anchor="root", size=2.4, dur=0.4, color="second")]),
        # he explodes into a bounding comet-run (every enemy he passes loses 1 Fire and is knocked aside)
        K(0.1, tweak(RUN, lt_p=(0, 0.35, 0), feet=air(0.5, 0.5), air=True), ease="out", mark="VFX_Dash",
          label="release", hit=(0.0, 0.4), hitstop=0.05, sfx=["fire_thief/comet"],
          fx=[FX("trail", anchor="root", dur=0.7, width=4.0, afterimages=7, color="second"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.6, color="second", motif="ember")]),
        K(0.12, tweak(RUN, feet=lunge("L", 1.4)), ease="in"),
        K(0.12, tweak(RUN, lt_p=(0, 0.35, 0), R=(0.3, -0.3, 0.9, 0.95), L=(-0.4, -0.4, 0.8, 0.95),
                      feet=air(0.5, 0.5), air=True), ease="out"),
        K(0.12, tweak(RUN, feet=lunge("R", 1.4)), ease="in",
          fx=[FX("burst", anchor="feet", size=2.0, count=16, dur=0.5, color="second", motif="ember")]),
        # the flying front kick that knocks the last one 10 studs into the air
        K(0.1, S(lt=(18, 0, 0), lt_p=(0, 0.8, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.6, 0.1, 0.5, 0.9),
                 L=(-0.6, 0.2, 0.4, 0.9), feet=air(0.5, 0.5), legs=FRONT_KICK, air=True),
          snap=0.2, tier="Heavy", hit=True, mark="VFX_Kick",
          fx=[FX("burst", anchor="front", dist=4, size=3.0, count=26, dur=0.7, color="second", motif="ember"),
              FX("pillar", anchor="front", dist=4, radius=4, height=36, dur=0.6, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # down low on the landing, eyes up on the launched target: the chain decision
        K(0.15, S(lt=(-10, 0, 0), lt_p=(0, -0.65, 0), ut=(-2, 0, 0), head=(-14, 0, 0), R=(0.6, -0.45, 0.15, 0.85),
                  L=(-0.55, -0.35, 0.3, 0.85), feet=lunge("R", 1.0)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=8, dur=0.5, width=1.4, color="second")]),
        Cut("Chain-Down", window=0.6, on_hit=True,
            strike=strike("circle", knock="down", power=8, radius=7, centre=5),
            notes="Hit-confirm (0.6 s): the forearm chain is cast up at the launched target, hauled over his shoulder "
                  "and slammed down at his feet (0.5 s knockdown, steals 1 Fire)."),
        # the right forearm's chain whipped up at the target overhead
        K(0.14, S(lt=(10, 20, 0), lt_p=(0, -0.45, 0), ut=(10, 14, 0), head=(-22, -10, 0), R=(0.25, 0.85, -0.45, 0.95),
                  rw=(-20, 0, 0), L=(-0.45, -0.3, 0.2, 0.75), feet=lunge("R", 1.1)), snap=0.15,
          mark=["VFX_Chain", "GrabStart"], tier="Medium", sfx=["fire_thief/chain_rattle"],
          fx=[FX("tether", anchor="hand_r", dist=12, width=1.0, dur=0.5, color="rim")]),
        # hauled over the right shoulder, turning and bending away...
        K(0.18, S(lt=(-30, -60, 0), lt_p=(0, -0.75, 0), ut=(-14, -30, 0), head=(10, 40, 0),
                  R=turned(-90, (0.35, 0.55, 0.35, 0.6)), L=turned(-90, (0.15, 0.45, 0.2, 0.55)),
                  feet=wide(1.15)), ease="in",
          fx=[FX("tether", anchor="hands", dist=10, width=1.4, dur=0.3, color="rim")]),
        # ...and slammed: the target hits the ground at his feet
        K(0.08, S(lt=(-40, -72, 0), lt_p=(0, -0.95, 0), ut=(-18, -34, 0), head=(14, 46, 0),
                  R=turned(-105, (0.3, -0.2, 0.55, 0.6)), L=turned(-105, (0.1, -0.25, 0.4, 0.55)),
                  feet=wide(1.2)), snap=0.12, tier="Heavy", payoff=True, hit=True, mark=["Impact", "GrabEnd"],
          sfx=["fire_thief/chain_clank"],
          fx=[FX("ring", anchor="front", dist=5, radius=9, dur=0.6, width=2.0, color="second"),
              FX("burst", anchor="front", dist=5, size=2.6, count=26, dur=0.8, color="second", motif="ember"),
              FX("debris", anchor="front", dist=5, count=12, size=1.6, dur=1.0),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.14, S(lt=(-32, -64, 0), lt_p=(0, -0.88, 0), ut=(-14, -30, 0), head=(10, 40, 0),
                  R=turned(-95, (0.3, -0.35, 0.5, 0.65)), L=turned(-95, (0.1, -0.4, 0.4, 0.6)), feet=wide(1.2)),
          hold=0.05),
        Tail("He straightens up as the embers settle, the chain coiled back round his forearm."),
        K(0.35, S(lt=(-6, -20, 0), lt_p=(0, -0.4, 0), ut=(2, -10, 0), head=(-2, 10, 0), R=(0.45, -0.6, -0.2, 0.8),
                  L=(-0.4, -0.7, -0.15, 0.8), feet=wide(0.9)), ease="inout"),
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-2, 0, 0), R=(0.4, -0.7, -0.15, 0.8),
                  L=(-0.4, -0.7, -0.15, 0.8), feet=stand(0.6)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="second", motif="ember")]),
    ], notes="A sprinter's start on one knee, a bounding comet-run, a flying front kick, down low (stage 1, 1.3 s); "
             "recast on hit: Chain-Down, the chain cast up, hauled over his shoulder and slammed; tail: he stands."),
    strike=strike("line", knock="up", power=10, reach=60, width=8),
    motion=dash("VFX_Dash", "VFX_Kick", 55),
    # hold: the dash to an ally within 60 studs, landing in a 12-stud flame ring that shoves enemies (tier 2)
    release_strike=strike("circle", knock="back", power=8, radius=12),
    release_motion=dash("VFX_Dash", "VFX_Kick", 60),
    hold_fx=[FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Fire for the Clay-Born
# Stage 1 (lock 1.35 s): he cups the ember and blows on it (it blazes up: the cue allies watch for), the wind-up and
# the underhand toss. The gift lands 0.75 s after Release and blooms 12 studs round the ally (strike at Release).
# Tail: a deep courtier's bow while it blooms.
C = Move(
    tap=Clip([
        # he cups the ember and bends to blow on it...
        K(0.22, S(lt=(-6, 0, 0), lt_p=(0, -0.25, 0), ut=(-8, 0, 0), head=(-20, 0, 0), **CUPPED, feet=stand(0.5)),
          ease="inout",
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.6, color="second")]),
        K(0.2, S(lt=(-12, 0, 0), lt_p=(0, -0.3, 0), ut=(-14, 0, 0), head=(-26, 0, 0), **CUPPED, feet=stand(0.5)),
          ease="inout", sfx=["fire_thief/blow"],
          fx=[FX("burst", anchor="hands", size=1.4, count=12, dur=0.6, color="second", motif="ember")]),
        # ...it blazes up in his hands
        K(0.15, S(lt=(-2, 0, 0), lt_p=(0, -0.22, 0), ut=(-4, 0, 0), head=(-12, 0, 0), **CUPPED, feet=stand(0.5)),
          ease="inout", label="gather", hold=0.12, tremble=0.6,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.4, color="second"),
              FX("burst", anchor="hands", size=2.0, count=18, dur=0.6, color="main", motif="ember")]),
        # the wind-up: hands swung down and back past his hip, a step in
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.15, -0.8, 0.5, 0.9),
                  L=(-0.05, -0.8, 0.5, 0.9), feet=lunge("L", 1.0)), ease="inout"),
        # the underhand toss: a ball of orange fire arcs away to a friend
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.15, 0.55, -0.8, 0.95),
                  rw=(0, 0, 60), L=(-0.15, 0.5, -0.82, 0.95), lw=(0, 0, -60), feet=lunge("L", 1.1)),
          snap=0.15, hitstop=0.1, hit=(0.75, 1.0), mark="Release", label="release", sfx=["fire_thief/toss"],
          fx=[FX("projectile", anchor="hands", size=3.6, range=60, speed=80, lob=True, trail=True, impact=True,
                 color="second"),
              FX("burst", anchor="front", dist=60, size=4.0, count=34, dur=1.2, color="second", motif="ember",
                 delay=0.75),
              FX("ring", anchor="front", dist=60, radius=12, dur=0.9, width=2.4, count=2, color="rim", delay=0.75)]),
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.2, 0.5, -0.75, 0.92),
                 L=(-0.2, 0.45, -0.78, 0.92), feet=lunge("L", 1.1)), hold=0.1),
        Tail("A deep courtier's bow, hand on heart and the other arm swept out, while the gift blooms on his friend."),
        K(0.45, S(lt=(-40, 0, 0), lt_p=(0, -0.3, 0), ut=(-12, 0, 0), head=(-14, 0, 0), R=(-0.15, 0.05, -0.55, 0.38),
                  L=(-0.85, -0.3, 0.3, 0.95), feet=lunge("R", 0.6)), ease="inout", hold=0.45,
          sfx=[SFX("fire_thief/bloom", delay=-0.1)],
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.4, color="rim", motif="ember")]),
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.45, -0.65, -0.2, 0.8),
                 L=(-0.45, -0.65, -0.2, 0.8), feet=stand(0.55)), ease="inout", hold=0.2),
    ], notes="Cups the ember and blows on it, tosses it underhand to a friend far away (stage 1, 1.35 s); tail: a "
             "deep courtier's bow with one arm swept out while it blooms."),
    strike=strike("circle", knock="none", power=6, at="Release", radius=12, centre=60),
    # hold: the first hearth, a 20-stud ring of firelight round him (no damage; enemies inside lose Fire)
    release_strike=strike("circle", knock="none", power=0, radius=20, damage=False),
    hold_fx=[FX("zone", anchor="feet", radius=20, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hands", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Chained on the Caucasus
# Stage 1 (lock 1.45 s): a sumo stamp cracks the ground at the target point (the 0.8 s warning), and as the peak
# rises (0.8 s after the stamp) both arms cast the chains: the three nearest within 20 studs are bound (root 1.5 s).
# Recast (0.7 s): Eagle from the Peak - he hauls the chains taut, points up, and follows the bronze eagle's dive down
# onto everyone bound (0.6 s stun, Payoff). Without it the chains hold the full root and steal 1 Fire from each bound
# enemy every 0.5 s; he keeps the 20% refund.
V = Move(
    tap=Clip([
        # a sumo stamp: the right leg lifted high to the side, the body leaning over the left...
        K(0.3, S(lt=(-10, 0, -18), lt_p=(0, -0.35, 0), ut=(-6, 0, 10), head=(4, 0, 12), R=(0.5, -0.5, -0.3, 0.6),
                 L=(-0.4, -0.6, -0.35, 0.6), feet=one_leg("L", 1.0), legs=SHIKO_R), ease="inout", hold=0.1,
          tremble=1.0),
        # ...stamped down: the ground cracks far ahead (the peak comes 0.8 s later)
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.5, -0.6, -0.4, 0.6),
                 L=(-0.5, -0.6, -0.4, 0.6), feet=wide(1.3)), ease="in", hitstop=0.06, mark="VFX_Erupt",
          sfx=["fire_thief/rock_crack"],
          fx=[FX("cracks", anchor="front", dist=50, radius=20, dur=1.6, color="second"),
              FX("hero", shape="tower", species="peak", anchor="front", dist=50, size=26, strike=0.8, dur=3.6,
                 color="dark", color2="rim"),
              FX("ring", anchor="feet", radius=10, dur=0.6, width=2.0, color="second"),
              FX("shake", intensity=0.6, dur=0.4)]),
        K(0.24, S(lt=(-6, 0, 0), lt_p=(0, -0.8, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.45, -0.55, -0.4, 0.6),
                  L=(-0.45, -0.55, -0.4, 0.6), feet=wide(1.3)), ease="inout", label="gather", hold=0.12,
          tremble=1.0),
        # both arms swung up and back, then cast the chains out like a net as the peak rises
        K(0.22, S(lt=(10, 0, 0), lt_p=(0, -0.5, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.5, 0.75, 0.35, 0.92),
                  L=(-0.5, 0.75, 0.35, 0.92), feet=lunge("L", 1.0)), ease="inout", label="release"),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.35, 0.1, -0.95, 0.95),
                 L=(-0.35, 0.1, -0.95, 0.95), feet=lunge("L", 1.4)), snap=0.2, tier="Heavy", hit=True,
          sfx=["fire_thief/chain_clank"],
          fx=[FX("tether", anchor="hands", dist=40, width=1.4, dur=1.2, color="rim"),
              FX("hero", shape="chains", anchor="front", dist=50, size=20, strike=0.2, dur=2.4, color="rim",
                 color2="second"),
              FX("burst", anchor="front", dist=50, size=3.0, count=24, dur=0.8, color="second", motif="ember")]),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.62, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.3, 0.0, -0.8, 0.85),
                 L=(-0.3, 0.0, -0.8, 0.85), feet=lunge("L", 1.4)), ease="inout"),
        Cut("Eagle from the Peak", window=0.7,
            strike=strike("circle", knock="down", power=11, radius=20, centre=50),
            notes="Haul the chains taut and point up: the bronze eagle dives on everyone bound (0.6 s stun). "
                  "Skip it and the chains hold the full 1.5 s, stealing 1 Fire from each bound enemy every 0.5 s."),
        # ...he hauls them taut
        K(0.18, S(lt=(20, 0, 0), lt_p=(0, -0.7, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.25, -0.1, -0.35, 0.5),
                  L=(-0.25, -0.1, -0.35, 0.5), feet=lunge("L", 1.4)), ease="out", tremble=2.5, hold=0.1,
          sfx=["fire_thief/chain_clank"],
          fx=[FX("tether", anchor="hands", dist=40, width=1.6, dur=0.6, color="rim")]),
        # he points up: the bronze eagle screams down...
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(22, 0, 0), R=(0.2, 1, -0.2, 0.95),
                  L=(-0.3, -0.2, -0.5, 0.6), feet=stand(0.7)), ease="out", hold=0.12, sfx=["fire_thief/eagle_scream"],
          fx=[FX("hero", shape="bird", species="eagle", anchor="front", dist=50, size=30, strike=0.45, dur=2.4,
                 color="second", color2="rim")]),
        # ...and his arm follows its dive down onto the peak
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, -0.3, -0.95, 0.95),
                  L=(-0.4, -0.3, 0.2, 0.7), feet=lunge("L", 1.2)), ease="in", tier="Heavy", payoff=True, hit=True,
          mark="Impact",
          fx=[FX("ring", anchor="front", dist=50, radius=20, dur=1.0, width=3.5, count=3, color="second"),
              FX("burst", anchor="front", dist=50, size=6.0, count=44, dur=1.0, color="second", motif="ember"),
              FX("debris", anchor="front", dist=50, count=20, size=2.4, dur=1.4),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.9, dur=0.5)]),
        K(0.12, S(lt=(-18, 0, 0), lt_p=(0, -0.62, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.15, -0.4, -0.85, 0.9),
                  L=(-0.4, -0.35, 0.2, 0.7), feet=lunge("L", 1.2)), hold=0.1),
        Tail("He straightens and dusts off his hands, rock grit falling."),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.05, 0.0, -0.5, 0.42),
                 L=(-0.1, -0.05, -0.5, 0.45), feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.2, 0.0, -0.45, 0.42),
                  L=(-0.25, -0.05, -0.48, 0.45), feet=stand(0.6)), ease="inout", sfx=["fire_thief/dust_off"],
          fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.6, color="dark", motif="rock")]),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.05, 0.0, -0.5, 0.42),
                  L=(-0.1, -0.05, -0.5, 0.45), feet=stand(0.6)), ease="inout", hold=0.25),
    ], notes="A sumo stamp cracks the ground, the peak rises as both arms cast the chains (stage 1, 1.45 s); recast: "
             "Eagle from the Peak, haul taut, point up, follow the eagle's dive down; tail: dusts off his hands."),
    strike=strike("circle", knock="none", power=6, radius=20, centre=50),
    # hold: chained to his own rock for 3 s, the chains shattering in a 20-stud lash round him (tier 4)
    release_strike=strike("circle", knock="back", power=8, radius=20),
    hold_fx=[FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="rim"),
             FX("cracks", anchor="feet", radius=14, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Torch Lit at the Sun's Wheel
# Committed under super armour: the 1.5 s windup (he climbs the sky as the sun's wheel blazes over 120 studs), the
# torch thrust into the wheel, three torch swings (each wall shows its line 0.8 s before it sweeps; the first lands
# 0.8 s after the thrust), then he springs up throwing the Gift open (40 studs, Ultimate). Tail: torch-bearer stance.
CLIMB_R = S(lt=(6, 10, 0), lt_p=(0, -0.05, 0), ut=(8, 6, 0), head=(18, 0, 0), R=(0.25, 1, -0.15, 0.95),
            L=(-0.3, 0.45, -0.3, 0.55), feet=one_leg("R", 0.7), legs=knee_lift("L", 70, -90))
CLIMB_L = S(lt=(6, -10, 0), lt_p=(0, -0.05, 0), ut=(8, -6, 0), head=(18, 0, 0), L=(-0.25, 1, -0.15, 0.95),
            R=(0.3, 0.45, -0.3, 0.55), feet=one_leg("L", 0.7), legs=knee_lift("R", 70, -90))
F = Move(
    tap=Clip([
        # he climbs the sky, hand over hand, as the wheel kindles overhead
        K(0.4, CLIMB_R, ease="inout", mark="SuperArmorStart", sfx=["fire_thief/wheel_hum"],
          fx=[FX("darken", intensity=0.55, dur=8.0),
              FX("hero", shape="emblem", species="gear", anchor="feet", dist=0, size=120, strike=1.1, dur=5.5,
                 color="second", color2="rim"),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="second")]),
        K(0.4, CLIMB_L, ease="inout"),
        K(0.4, CLIMB_R, ease="inout"),
        # on one tiptoe he thrusts his torch into the sun's wheel (1.5 s): it blazes over the whole field
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, 0.1, 0), ut=(12, 0, 0), head=(22, 0, 0), R=(0.15, 0.95, -0.3, 0.92),
                 L=(-0.6, 0.1, 0.2, 0.85), feet={"L": (-0.3, 0.0, 0.15, -20), "R": (0.5, 0.3, 0.9, -30)},
                 legs=knee_lift("R", 40, -70)), ease="out", label="gather", hold=0.3, tremble=1.5,
          sfx=["fire_thief/firewall"],
          fx=[FX("field", anchor="feet", radius=120, dur=6.0, color="second"),
              FX("pillar", anchor="feet", radius=6, height=160, dur=1.0, color="rim")]),
        # three huge torch swings: three walls of sunfire sweep the ground
        K(0.38, S(lt=(-10, -25, 0), lt_p=(0, -0.55, 0), ut=(-4, -45, 0), head=(0, 30, 0),
                  R=turned(-70, (0.6, 0.3, 0.7, 0.92)), L=turned(-70, (-0.4, -0.3, -0.6, 0.8)), feet=wide(1.2)),
          ease="inout", label="release"),
        K(0.12, S(lt=(-16, 20, 0), lt_p=(0, -0.65, 0), ut=(-6, 40, 0), head=(4, -20, 0),
                  R=turned(60, (0.2, -0.3, -0.95, 0.95)), L=turned(60, (-0.6, -0.3, 0.5, 0.85)), feet=wide(1.25)),
          snap=0.18, hitstop=0.14, hit=True, sfx=["fire_thief/firewall"],
          fx=[FX("slash", anchor="root", radius=40, arc=200, tilt=2, spin=1, width=5.0, dur=0.7, fly=60,
                 color="second", particles=True),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.26, S(lt=(-10, 25, 0), lt_p=(0, -0.55, 0), ut=(-4, 50, 0), head=(0, -30, 0),
                  R=turned(75, (-0.5, 0.6, -0.3, 0.92)), L=turned(75, (-0.5, -0.3, -0.5, 0.8)), feet=wide(1.2)),
          ease="inout"),
        K(0.12, S(lt=(-16, -20, 0), lt_p=(0, -0.65, 0), ut=(-6, -40, 0), head=(4, 20, 0),
                  R=turned(-60, (0.3, -0.3, -0.95, 0.9)), L=turned(-60, (-0.5, -0.3, 0.5, 0.85)), feet=wide(1.25)),
          snap=0.12, hitstop=0.14, hit=True, sfx=["fire_thief/firewall"],
          fx=[FX("slash", anchor="root", radius=40, arc=200, tilt=2, spin=-1, width=5.0, dur=0.7, fly=60,
                 color="second", particles=True),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.26, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.15, 0.95, 0.25, 0.95),
                  L=(-0.5, 0.0, -0.4, 0.75), feet=lunge("L", 1.0)), ease="inout"),
        K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, -0.5, -0.85, 0.95),
                  L=(-0.5, -0.2, 0.3, 0.8), feet=lunge("L", 1.5)), snap=0.18, tier="Heavy", hit=True,
          sfx=["fire_thief/firewall"],
          fx=[FX("slash", anchor="root", radius=40, arc=180, tilt=86, spin=-1, width=5.0, dur=0.7, fly=60,
                 color="second", particles=True),
              FX("cracks", anchor="front", dist=30, radius=30, dur=2.0, color="second"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # then he gives it away: down into a crouch, hands cupped low...
        K(0.35, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(-10, 0, 0), R=(0.1, -0.4, -0.55, 0.5),
                  rw=(0, 0, 60), L=(-0.1, -0.4, -0.55, 0.5), lw=(0, 0, -60), feet=wide(1.1)), ease="inout",
          hold=0.2, tremble=1.5, sfx=["fire_thief/blow"],
          fx=[FX("charge", anchor="hands", size=4.0, dur=0.6, color="second")]),
        # ...and up, the Gift thrown open in both hands
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 0.6, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.6, 0.8, -0.1, 0.95),
                  rw=(-40, 0, 0), L=(-0.6, 0.8, -0.1, 0.95), lw=(-40, 0, 0), feet=air(0.5, 0.4), air=True),
          snap=0.15, hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.3"],
          sfx=["fire_thief/bloom", "fire_thief/give"],
          fx=[FX("ring", anchor="feet", radius=40, dur=1.2, width=5.0, count=4, color="second"),
              FX("burst", anchor="root", size=8.0, count=54, dur=1.4, color="second", motif="ember"),
              FX("pillar", anchor="feet", radius=14, height=160, dur=1.0, color="rim"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.7, 0.5, -0.2, 0.95),
                 L=(-0.7, 0.5, -0.2, 0.95), feet=wide(0.9)), ease="in", mark="Land"),
        Tail("The torch-bearer's stance: arms open, palms up, while his friends glow like torches."),
        K(0.5, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.85, 0.3, -0.2, 0.95),
                 rw=(0, 0, 60), L=(-0.85, 0.3, -0.2, 0.95), lw=(0, 0, -60), feet=stand(0.65)), ease="inout",
          hold=0.8,
          fx=[FX("aura", anchor="root", size=2.4, dur=3.0, color="second"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="rim", motif="ember")]),
    ], notes="Climbs the sky hand over hand (the 1.5 s windup), thrusts his torch into the sun's wheel, three torch "
             "swings sweep three walls of sunfire, then he springs up throwing the Gift open; tail: arms open."),
    strike=strike("circle", knock="back", power=12, at="VFX_Ultimate", radius=40),
    # hold: he keeps the torch and the Gift burst grows to 60 studs
    release_strike=strike("circle", knock="back", power=12, at="VFX_Ultimate", radius=60),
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
                 L=(0.15, 0.92, -0.3, 0.86)), ease="out", tremble=2.5, hold=0.2, sfx=["fire_thief/chain_clank"],
      fx=[FX("burst", anchor="hands", size=1.2, count=12, dur=0.5, color="rim", motif="spark")]),
    K(0.3, CHAINED, ease="inout"),
    K(0.3, tweak(CHAINED, lt=(-18, 8, 0), ut=(-12, 6, 0), head=(-8, 10, 0), R=(-0.15, 0.9, -0.32, 0.86),
                 L=(0.15, 0.9, -0.32, 0.86)), ease="out", tremble=3.0, hold=0.2, sfx=["fire_thief/chain_clank"],
      fx=[FX("burst", anchor="hands", size=1.4, count=14, dur=0.5, color="rim", motif="spark")]),
    # the eagle's shadow: he looks up and flinches away
    K(0.25, tweak(CHAINED, lt=(4, -20, 0), ut=(6, -15, 0), head=(20, 30, 0)), ease="out", hold=0.35,
      mark="VFX_Windup", sfx=["fire_thief/eagle_scream"],
      fx=[FX("hero", shape="bird", species="eagle", anchor="front", dist=10, size=14, strike=0.4, dur=1.6,
             color="second", color2="rim")]),
    # the arrow strikes the chain: he wrenches his wrists apart and is free
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.7, 0), ut=(14, 0, 0), head=(-6, 0, 0), R=(0.85, 0.5, -0.1, 0.95),
              L=(-0.85, 0.5, -0.1, 0.95), feet=kneel("R")), snap=0.15, hitstop=0.22,
      mark=["ModelSwap", "VFX_Awaken"], sfx=["fire_thief/chain_snap"],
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
             L=(0.02, 0.05, -0.55, 0.4), feet=stand(0.6)), ease="inout", hold=0.3, sfx=["fire_thief/chain_clank"],
      fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.8, color="rim", motif="spark")]),
    # ...and that fist raised to the sky
    K(0.35, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.2, 1, 0.0, 0.95),
              L=(-0.45, -0.6, 0.1, 0.6), feet=wide(0.9)), ease="out", hold=1.0, tremble=0.6,
      sfx=["fire_thief/kindle"],
      fx=[FX("pillar", anchor="hand_r", radius=3, height=60, dur=0.8, color="rim"),
          FX("burst", anchor="hand_r", size=2.0, count=18, dur=1.4, color="second", motif="ember")]),
], notes="Kneeling with his wrists chained above his head, he strains twice, flinches from the eagle, wrenches his "
         "wrists apart as the arrow strikes, rises free, pushes the chain-ring onto his finger and raises that fist.")


# =========================================================================================== v5 extras
# Passive, Fire in a Hollow Stalk: at 5+ Fire his M1s ignite. The tell: he draws the fennel stalk from behind his
# back, blows its end alight, and carries it smouldering on his shoulder (upper body, over walking).
STALK_SHOULDER = S(lt=(2, 0, 0), lt_p=(0, -0.12, 0), ut=(4, 8, 0), head=(-4, -8, 0), R=(0.3, 0.35, 0.25, 0.42),
                   rw=(0, 0, 40), L=(-0.3, -0.7, 0.05, 0.85), feet=stand(0.6))
KINDLE = Extra("Kindle", Clip([
    # the stalk drawn from behind his back...
    K(0.18, S(lt=(4, -10, 0), lt_p=(0, -0.15, 0), ut=(6, -12, 0), head=(-4, 10, 0), R=(0.35, -0.4, 0.5, 0.6),
              L=(-0.3, -0.7, 0.05, 0.85), feet=stand(0.6)), ease="inout"),
    # ...its end lifted to his lips and blown alight...
    K(0.2, S(lt=(-4, 6, 0), lt_p=(0, -0.15, 0), ut=(-6, 8, 0), head=(-14, -6, 0), R=(-0.1, 0.3, -0.6, 0.4),
             rw=(-20, 0, 30), L=(-0.3, -0.7, 0.05, 0.85), feet=stand(0.6)), ease="out", hold=0.12,
      sfx=["fire_thief/kindle"],
      fx=[FX("burst", anchor="hand_r", size=1.4, count=14, dur=0.6, color="main", motif="ember"),
          FX("charge", anchor="hand_r", size=1.2, dur=0.3, color="second")]),
    # ...and laid on his shoulder, smouldering
    K(0.22, STALK_SHOULDER, ease="inout", hold=0.1,
      fx=[FX("aura", anchor="hand_r", size=1.0, dur=1.2, color="second")]),
], mask="upper", end_rest=False, notes="Kindle (upper body, at 5+ Fire): the fennel stalk drawn from behind his back, "
                                         "blown alight and laid smouldering on his shoulder."), role="overlay")
KINDLED_IDLE = Extra("KindledIdle", Clip([
    K(0, STALK_SHOULDER),
    K(0.6, tweak(STALK_SHOULDER, ut=(6, 12, 0), head=(-6, -12, 0)), ease="inout"),
    K(0.6, STALK_SHOULDER, ease="inout"),
], loop=True, mask="upper", notes="Kindled (upper body loop): the stalk smouldering on his shoulder, a slow sway."),
    role="overlay")

# Signature, "chained, his wounds regrow": while he is stunned, rooted, grabbed or slowed he regenerates. The tell is
# played over the reaction: fists clenched, wrists strained apart against gold chain-light, chest embers pulsing.
STRAIN = S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.75, -0.35, -0.35, 0.8),
           L=(-0.75, -0.35, -0.35, 0.8), feet=stand(0.7))
REGROW = Extra("Regrow", Clip([
    K(0, STRAIN, sfx=["fire_thief/regrow"],
      fx=[FX("aura", anchor="root", size=1.6, dur=0.9, color="rim"),
          FX("burst", anchor="root", size=1.0, count=8, dur=0.6, color="second", motif="ember")]),
    K(0.45, tweak(STRAIN, ut=(-14, 4, 0), R=(0.85, -0.3, -0.25, 0.86), L=(-0.85, -0.3, -0.25, 0.86)), ease="inout",
      hold=0.15, tremble=2.0),
    K(0.4, STRAIN, ease="inout"),
], loop=True, mask="upper", notes="Regrow (upper body loop, while stunned or rooted): wrists strained apart against "
                                   "gold chain-light, chest embers pulsing: he is healing."), role="overlay")

KIT = Kit("The Fire-Thief", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[KINDLE, KINDLED_IDLE, REGROW],
          notes="v5: Z snatch, X with the Chain-Down recast, C gift, V with the Eagle recast, F walls and Gift.")
