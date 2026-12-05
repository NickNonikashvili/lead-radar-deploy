"""The Firebird (Fable, bare hands; her arms are wings of living flame): a dancer of the enchanted garden.

Her whole kit is ballet and wing-beats: arabesques, pirouettes, fouettes, a grand jete, a reverence.
  M1   four flame-wing slashes: a backhand wing sweep, a rising arabesque cut, a pirouette, a hop and a wing-clap down
       that sheds a feather at the target's feet.
  Z    Ivan Caught Only a Feather: she turns her back, folded in her wings, and flicks her tail (a high back-kick) at the
       target: three feathers fan out; she pirouettes round in the air and curtsies while they plant like candles.
  X    Take the Bird, Not the Cage: the golden cage raised overhead on one leg, a two-handed throw-in heave, a clap
       as it snaps shut 40 studs away, a jingle of the bells by her ear, then the cage bursts and she flings wide.
  C    Every Feather Flies Home: she beckons every feather, hauls them in hand over hand through her foes, arches back
       as they strike her wings, spins and opens a fan of flame behind her.
  V    Dance of the Enchanted Court: arms rise in fifth position, the ring of firelight flares, four whipping fouette
       turns (a hit each), a grand jete split-leap that flings the court outward, a deep reverence.
  F    Lullaby for the Deathless Court: she bows in her wings, floats up singing, rocks the lullaby side to side
       while feathers and embers snow down, cradles the glowing egg overhead, tears it open, dives to one knee as
       every feather erupts in a pillar of dawn, and holds her wings up to the sunrise.
  Awaken  Dawn over the Thrice-Tenth Kingdom: curled on the ground in her wings like an egg, a heartbeat, she unfurls,
       rises with palms joined in a flame point, bursts into the bird-woman, turns in the air beating her wings and
       lands in an arabesque.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


def toe_l(lift=0.2):
    """Standing on the left foot (on the toes when lift > 0); the right leg is posed by `legs`."""
    return {"L": (-0.18, 0.0, lift, -30 if lift > 0 else 0), "R": (0.35, 0.9, 0.9, -30)}


def toe_r(lift=0.2):
    return {"R": (0.18, 0.0, lift, -30 if lift > 0 else 0), "L": (-0.35, 0.9, 0.9, -30)}


# right leg swung straight back (the arabesque / tail); left leg likewise
ARABESQUE_R = {"RightUpperLeg": (-60, 0, 8), "RightLowerLeg": (-22, 0, 0), "RightFoot": (-30, 0, 0)}
ARABESQUE_L = {"LeftUpperLeg": (-60, 0, -8), "LeftLowerLeg": (-22, 0, 0), "LeftFoot": (-30, 0, 0)}
# a leg thrown out to the side at hip height (the fouette's whipping leg)
FOUETTE_R = {"RightUpperLeg": (30, 0, 62), "RightLowerLeg": (-10, 0, 0), "RightFoot": (-30, 0, 0)}
# wrapped in her wings: both forearms crossed over the chest
WRAPPED = dict(R=(-0.3, 0.1, -0.75, 0.5), L=(0.3, 0.1, -0.75, 0.5))

# =========================================================================================== M1: four flame-wing slashes
M1 = [
    # 1. the right wing sweeps flat from behind her to across the front-left, on a long step
    Clip([
        K(0.13, S(lt=(0, -42, 0), lt_p=(0, -0.35, 0), ut=(4, -22, 0), R=(0.8, 0.25, 0.6, 1),
                  L=(-0.7, 0.2, -0.4, 0.8), feet=lunge("L", 0.9))),
        K(0.08, S(lt=(-14, 42, 0), lt_p=(0, -0.6, 0), ut=(-4, 30, 0), R=(-0.75, 0.1, -0.65, 1),
                  L=(-0.85, 0.35, 0.45, 0.95), feet=lunge("L", 1.35)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=8, spin=1, width=1.6, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.2, count=12, dur=0.4, color="second", motif="spark")]),
        K(0.16, S(lt=(-10, 34, 0), lt_p=(0, -0.5, 0), ut=(-2, 24, 0), R=(-0.6, -0.1, -0.6, 0.95),
                  L=(-0.8, 0.2, 0.5, 0.95), feet=lunge("L", 1.3)), hold=0.1),
    ], notes="A flat backhand sweep of the right wing on a long step."),
    # 2. the left wing rips upward across her as she rises into an arabesque (right leg back)
    Clip([
        K(0.12, S(lt=(-22, 28, 0), lt_p=(0, -0.65, 0), ut=(-6, 10, 0), L=(-0.45, -0.8, 0.3, 0.95),
                  R=(0.6, 0.35, 0.45, 0.85), feet=lunge("R", 1.0))),
        K(0.09, S(lt=(-14, -34, 0), lt_p=(0, 0.0, 0), ut=(12, -18, 0), L=(0.35, 0.95, -0.3, 1),
                  R=(0.95, -0.05, 0.35, 1), feet=toe_l(0.15),
                  legs=ARABESQUE_R),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=72, spin=-1, width=1.6, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.4, color="second", motif="spark")]),
        K(0.17, S(lt=(-18, -28, 0), lt_p=(0, -0.05, 0), ut=(8, -14, 0), L=(0.25, 0.9, -0.2, 1),
                  R=(0.95, 0.1, 0.4, 1), feet=toe_l(0.15),
                  legs=ARABESQUE_R), hold=0.12),
    ], notes="A rising left-wing cut that lifts her into an arabesque."),
    # 3. a pirouette on the toes, both wings out flat: a ring of flame round her
    Clip([
        K(0.11, S(lt=(-12, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), **WRAPPED, feet=wide(0.8)),
          fx=[FX("slash", anchor="root", radius=12, arc=350, tilt=6, spin=1, width=1.5, dur=0.32, color="second",
                 particles=True, delay=0.06)]),
        K(0.27, S(lt=(4, 0, 0), lt_p=(0, 0.1, 0), ut=(6, 0, 0), R=(1, 0.15, -0.05, 1), L=(-1, 0.15, -0.05, 1),
                  feet=toe_l(0.25), legs=knee_lift("R", 70, -95)),
          spin=360, hit=(-0.18, 0.04), mark="ComboWindow@+0.1"),
        K(0.1, S(lt=(-14, -24, 0), lt_p=(0, -0.6, 0), ut=(-4, -10, 0), R=(0.85, -0.25, -0.45, 1),
                 L=(-0.8, 0.35, 0.35, 1), feet=wide(0.95)), hitstop=0.05,
          fx=[FX("burst", anchor="root", size=1.4, count=14, dur=0.45, color="main", motif="feather")]),
        K(0.15, S(lt=(-10, -18, 0), lt_p=(0, -0.5, 0), R=(0.7, -0.4, -0.4, 0.95), L=(-0.7, 0.2, 0.4, 0.95),
                  feet=wide(0.9)), hold=0.08),
    ], notes="A pirouette on the toes with both wings out flat."),
    # 4. a hop, wings high, and both wings clapped down before her; a feather sheds at the target's feet
    Clip([
        K(0.15, S(lt=(16, 0, 0), lt_p=(0, 1.5, 0), ut=(10, 0, 0), R=(0.5, 0.85, 0.15, 1), L=(-0.5, 0.85, 0.15, 1),
                  feet=air(0.4, 0.7), air=True), hold=0.05, tremble=1.2),
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.85, 0), ut=(-14, 0, 0), head=(12, 0, 0), R=(0.25, -0.55, -0.8, 1),
                 L=(-0.25, -0.55, -0.8, 1), feet=kneel("R")),
          ease="in", hitstop=0.12, hit=True,
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=88, spin=-1, width=2.2, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=2.2, count=20, dur=0.8, color="second", motif="feather"),
              FX("pillar", anchor="front", dist=8, radius=2.5, height=28, dur=0.6, color="accent"),
              FX("ring", anchor="front", dist=8, radius=6, dur=0.5, width=1.0, color="main"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.2, S(lt=(-22, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), R=(0.8, -0.35, -0.3, 1), L=(-0.8, -0.35, -0.3, 1),
                 feet=kneel("R")), hold=0.22),
    ], notes="A hop with the wings high, both wings clapped down; a feather sheds at the target's feet."),
]

# =========================================================================================== Z: Ivan Caught Only a Feather
Z = Move(
    tap=Clip([
        # she turns her back, folded in her wings, crouched like a bird on a branch, peeking over her shoulder
        K(0.3, S(lt=(-10, 105, 0), lt_p=(0, -0.6, 0), ut=(-8, 25, 0), head=(0, 60, 0),
                 R=turned(130, (-0.1, 0.05, -0.85, 0.6)), L=turned(130, (0.1, 0.05, -0.85, 0.6)),
                 feet=wide(0.75, 0.2)),
          ease="inout", label="gather", hold=0.35, tremble=1.3,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.6, color="second"),
              FX("aura", anchor="root", size=1.5, dur=0.9, color="main")]),
        # she straightens on the left foot, back fully turned, the right knee cocked and the wings opening
        K(0.12, S(lt=(-6, 160, 0), lt_p=(0, 0.05, 0), ut=(4, 10, 0), head=(0, 110, 0),
                  R=turned(170, (0.8, 0.3, -0.3, 0.9)), L=turned(170, (-0.8, 0.3, -0.3, 0.9)),
                  feet=toe_l(0.0), legs=knee_lift("R", 80, -110)), ease="inout"),
        # the tail-flick: she pitches forward with her back to them, the right leg kicked high back at the target,
        # wings flung out behind her toward them; three feathers fan out
        K(0.1, S(lt=(-52, 178, 0), lt_p=(0, -0.15, 0), ut=(-8, 0, 0), head=(0, 120, 0),
                 R=turned(178, (0.75, 0.15, 0.65, 1)), L=turned(178, (-0.75, 0.15, 0.65, 1)),
                 feet=toe_l(0.0), legs=ARABESQUE_R),
          snap=0.22, hitstop=0.14, hold=0.2, hit=(0.12, 0.5), mark=["Release", "VFX_Dash"], label="release",
          fx=[FX("projectile", anchor="root", size=3.0, range=45, speed=150, trail=True,
                 impact=True, color="main"),
              FX("projectile", anchor="root", size=3.0, range=45, speed=150, trail=True, impact=True,
                 color="second", delay=0.05),
              FX("projectile", anchor="root", size=3.0, range=45, speed=150, trail=True, impact=True,
                 color="accent", delay=0.1),
              FX("cone", anchor="front", length=45, angle=40, dur=0.5, color="second"),
              FX("burst", anchor="root", size=2.2, count=22, dur=0.6, color="main", motif="feather"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # up and round in the air to face them again, wings wide
        K(0.36, S(lt=(8, 0, 0), lt_p=(0, 2.0, 0), ut=(8, 0, 0), R=(1, 0.3, 0.1, 0.92), L=(-1, 0.3, 0.1, 0.92),
                  feet=air(0.4, 0.8), air=True), spin=360,
          fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=4, color="main", delay=-0.3)]),
        # a curtsy to the planted feathers: one knee down, wings spread low
        K(0.22, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.85, -0.4, 0.15, 1),
                  L=(-0.85, -0.4, 0.15, 1), feet=kneel("L")), ease="in", hitstop=0.06, mark="Land",
          fx=[FX("burst", anchor="front", dist=36, size=3.0, count=26, dur=1.2, color="second", motif="feather"),
              FX("ring", anchor="front", dist=36, radius=8, dur=0.7, width=1.2, color="main"),
              FX("pillar", anchor="front", dist=36, radius=2.5, height=30, dur=1.0, color="accent")]),
        K(0.32, S(lt=(-6, 0, 0), lt_p=(0, -0.7, 0), head=(-4, 0, 0), R=(0.7, -0.35, 0.35, 0.9),
                  L=(-0.7, -0.35, 0.35, 0.9),
                  feet=kneel("L")), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="root", size=2.6, count=18, dur=1.6, color="second", motif="ember")]),
    ], notes="Back turned in her wings, a tail-flick back-kick fans three feathers, an airborne half-turn, a curtsy."),
    strike=strike("cone", knock="none", power=8, reach=45, angle=40),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.4, dur=0.4, loop=True, color="second"),
             FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, loop=True, color="main")],
)

# =========================================================================================== X: Take the Bird, Not the Cage
X = Move(
    tap=Clip([
        # the cage held high in both hands, standing on one leg like a heron, its bells trembling
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, 0.0, 0), ut=(8, 0, 0), R=(0.2, 1, -0.15, 0.85), L=(-0.2, 1, -0.15, 0.85),
                 rw=(0, 0, -20), lw=(0, 0, 20), feet=toe_l(0.0), legs=knee_lift("R", 95, -110)),
          ease="inout", label="gather", hold=0.4, tremble=1.6,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.7, color="second"),
              FX("burst", anchor="hands", size=1.0, count=8, dur=0.6, color="accent", motif="spark")]),
        # wind back: arched, the cage swung behind her head, a step back
        K(0.2, S(lt=(20, 0, 0), lt_p=(0, -0.3, 0), ut=(16, 0, 0), head=(-6, 0, 0), R=(0.25, 0.7, 0.7, 1),
                 L=(-0.25, 0.7, 0.7, 1), feet=lunge("L", 1.0)), ease="inout", hold=0.08, tremble=1.0),
        # the throw-in: a two-handed heave, deep lunge, the cage arcs 40 studs
        K(0.1, S(lt=(-34, 0, 0), lt_p=(0, -0.75, 0), ut=(-14, 0, 0), R=(0.15, -0.1, -1, 1), L=(-0.15, -0.1, -1, 1),
                 feet=lunge("L", 1.6)), snap=0.2, hitstop=0.08, mark="Release", label="release",
          fx=[FX("projectile", anchor="hands", size=4.5, range=40, speed=80, lob=True, trail=True, impact=False,
                 color="second"),
              FX("hero", shape="cage", species="birdcage", anchor="feet", dist=40, size=12, strike=0.45, dur=3.0,
                 color="second", color2="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # it snaps shut: she claps her hands together
        K(0.22, S(lt=(-8, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), R=(-0.05, 0.25, -0.9, 0.7),
                  L=(0.05, 0.25, -0.9, 0.7), feet=stand(0.6)), snap=0.15, hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="front", dist=40, radius=9, dur=0.6, width=1.6, color="main"),
              FX("burst", anchor="front", dist=40, size=2.0, count=16, dur=0.6, color="accent", motif="spark")]),
        # the bells ring: she shakes her hands by her ear, bouncing on her toes
        K(0.12, S(lt=(4, 22, 6), lt_p=(0, 0.05, 0), ut=(4, 12, 8), R=(-0.1, 0.8, -0.3, 0.6), L=(0.15, 0.75, -0.3, 0.55),
                  rw=(0, 0, -25), lw=(0, 0, 25), feet=tiptoe(0.5)),
          fx=[FX("burst", anchor="front", dist=40, size=1.4, count=10, dur=0.5, color="second", motif="spark")]),
        K(0.12, S(lt=(4, -22, -6), lt_p=(0, 0.05, 0), ut=(4, -12, -8), R=(-0.15, 0.75, -0.3, 0.55),
                  L=(0.1, 0.8, -0.3, 0.6), rw=(0, 0, 25), lw=(0, 0, -25), feet=tiptoe(0.5))),
        K(0.12, S(lt=(4, 22, 6), lt_p=(0, 0.05, 0), ut=(4, 12, 8), R=(-0.1, 0.8, -0.3, 0.6), L=(0.15, 0.75, -0.3, 0.55),
                  rw=(0, 0, -25), lw=(0, 0, 25), feet=tiptoe(0.5)), hold=0.1),
        # the cage bursts: arms flung up and apart, on one toe, the other leg back
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.8, 0.6, 0.1, 1),
                  L=(-0.8, 0.6, 0.1, 1), feet=toe_r(0.2), legs=ARABESQUE_L),
          snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("burst", anchor="front", dist=40, size=4.0, count=40, dur=1.4, color="second", motif="feather"),
              FX("pillar", anchor="front", dist=40, radius=4, height=40, dur=0.7, color="main"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), R=(0.85, 0.45, 0.25, 1), L=(-0.85, 0.45, 0.25, 1),
                 feet=toe_r(0.2), legs=ARABESQUE_L), ease="inout", hold=0.4),
    ], notes="Cage held high on one leg, a throw-in heave, a clap as it shuts, the bells jingled, a burst into feathers."),
    strike=strike("circle", knock="up", power=9, radius=8, centre=40),
    hold_fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=0.8, count=6, dur=0.4, loop=True, color="accent", motif="spark")],
)

# =========================================================================================== C: Every Feather Flies Home
C = Move(
    tap=Clip([
        # she beckons every feather home: reaching far forward, palms up, wide and low
        K(0.32, S(lt=(-24, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.45, 0.05, -0.9, 1),
                  L=(-0.45, 0.05, -0.9, 1), rw=(0, 0, 60), lw=(0, 0, -60), feet=wide(1.1)),
          ease="inout", label="gather", hold=0.35, tremble=1.4,
          fx=[FX("ring", anchor="feet", radius=60, dur=1.0, width=1.4, color="second"),
              FX("charge", anchor="hands", size=3.0, dur=0.7, color="main")]),
        # hand over hand she hauls them in: the right arm, turning
        K(0.12, S(lt=(4, -30, 0), lt_p=(0, -0.5, 0), ut=(6, -20, 0), R=(0.6, -0.2, 0.5, 0.75),
                  L=(-0.3, 0.1, -0.95, 1), feet=wide(1.05)), snap=0.15, hitstop=0.08, hit=True, label="release",
          fx=[FX("tether", anchor="hand_r", dist=36, width=1.4, dur=0.5, color="main"),
              FX("beam", anchor="front", length=60, width=3.5, dur=0.45, color="second")]),
        # the left arm
        K(0.12, S(lt=(4, 30, 0), lt_p=(0, -0.5, 0), ut=(6, 20, 0), L=(-0.6, -0.2, 0.5, 0.75),
                  R=(0.3, 0.1, -0.95, 1), feet=wide(1.05)), snap=0.15, hitstop=0.08, hit=True,
          fx=[FX("tether", anchor="hand_l", dist=36, width=1.4, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=20, size=2.0, count=16, dur=0.5, color="second", motif="feather")]),
        # both at once: she is jerked back by their arrival and arches back as they strike her wings
        K(0.1, S(lt=(26, 0, 0), lt_p=(0, -0.25, 0), ut=(18, 0, 0), head=(-12, 0, 0), R=(0.7, 0.2, 0.55, 0.9),
                 L=(-0.7, 0.2, 0.55, 0.9), feet=lunge("R", 0.9)), snap=0.2, hitstop=0.16, hit=True,
          fx=[FX("burst", anchor="root", size=3.4, count=36, dur=0.8, color="main", motif="feather"),
              FX("ring", anchor="root", radius=10, dur=0.5, width=1.6, air=True, color="second"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.45, dur=0.3)]),
        # she whirls once with them and opens the fan of flame behind her
        K(0.34, S(lt=(-4, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), R=(0.65, 0.7, 0.4, 1), L=(-0.65, 0.7, 0.4, 1),
                  feet=tiptoe(0.45)), spin=-360,
          fx=[FX("slash", anchor="root", radius=9, arc=360, tilt=12, spin=-1, width=2.0, dur=0.4, color="second",
                 particles=True, delay=-0.3)]),
        K(0.14, S(lt=(-2, 0, 0), lt_p=(0, 0.1, 0), ut=(16, 0, 0), head=(-6, 0, 0), R=(0.75, 0.6, 0.55, 1),
                  L=(-0.75, 0.6, 0.55, 1), feet=tiptoe(0.45)), snap=0.12, hold=0.55, tremble=0.6,
          fx=[FX("cone", anchor="root", length=14, angle=160, dur=0.9, color="main"),
              FX("aura", anchor="root", size=2.0, dur=1.6, color="second"),
              FX("burst", anchor="root", size=2.4, count=20, dur=1.5, color="second", motif="ember")]),
    ], notes="Beckon the feathers, haul them in hand over hand, arch back as they arrive, spin, open a fan of flame."),
    strike=strike("line", knock="pull", power=9, reach=60, width=10),
    hold_fx=[FX("ring", anchor="feet", radius=14, dur=0.4, width=0.9, loop=True, color="second"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: Dance of the Enchanted Court
FIFTH = S(lt=(4, 0, 0), lt_p=(0, 0.08, 0), ut=(10, 0, 0), R=(0.15, 1, -0.2, 0.9), L=(-0.15, 1, -0.2, 0.9),
          feet=toe_l(0.25), legs=knee_lift("R", 55, -110))
V = Move(
    tap=Clip([
        # she blazes up: arms rise into fifth position, on one toe; the ring of firelight flares
        K(0.4, FIFTH, ease="inout", label="gather", hold=0.4, tremble=1.5,
          fx=[FX("ring", anchor="feet", radius=30, dur=0.8, width=2.4, count=2, color="main"),
              FX("zone", anchor="feet", radius=30, dur=3.0, runes=True, color="second"),
              FX("aura", anchor="root", size=1.8, dur=2.6, color="main")]),
        # four fouette turns: the leg whips out to the side, the arms open, and round she goes
        K(0.3, S(lt=(0, 0, -6), lt_p=(0, 0.05, 0), ut=(4, 0, 0), R=(1, 0.15, -0.1, 1), L=(-0.4, 0.6, -0.5, 0.8),
                 feet=toe_l(0.25), legs=FOUETTE_R), spin=360, hit=(-0.2, 0.02), label="release",
          fx=[FX("slash", anchor="root", radius=30, arc=360, tilt=4, spin=1, width=3.0, dur=0.4, color="main",
                 particles=True, delay=-0.25),
              FX("cyclone", anchor="root", radius=12, height=14, dur=1.4, color="second", delay=-0.25)]),
        K(0.28, S(lt=(0, 0, 6), lt_p=(0, 0.05, 0), ut=(4, 0, 0), R=(0.4, 0.6, -0.5, 0.8), L=(-1, 0.15, -0.1, 1),
                  feet=toe_l(0.25), legs=FOUETTE_R), spin=360, hit=(-0.2, 0.02),
          fx=[FX("slash", anchor="root", radius=28, arc=360, tilt=10, spin=1, width=2.6, dur=0.38, color="second",
                 particles=True, delay=-0.25)]),
        K(0.26, S(lt=(0, 0, -6), lt_p=(0, 0.05, 0), ut=(4, 0, 0), R=(1, 0.15, -0.1, 1), L=(-0.4, 0.6, -0.5, 0.8),
                  feet=toe_l(0.25), legs=FOUETTE_R), spin=360, hit=(-0.2, 0.02),
          fx=[FX("slash", anchor="root", radius=30, arc=360, tilt=4, spin=1, width=2.6, dur=0.36, color="main",
                 particles=True, delay=-0.22)]),
        K(0.24, S(lt=(0, 0, 6), lt_p=(0, 0.05, 0), ut=(4, 0, 0), R=(1, 0.3, 0.1, 1), L=(-1, 0.3, 0.1, 1),
                  feet=toe_l(0.25), legs=FOUETTE_R), spin=360, hit=(-0.2, 0.02),
          fx=[FX("slash", anchor="root", radius=26, arc=360, tilt=14, spin=1, width=2.6, dur=0.34, color="second",
                 particles=True, delay=-0.2),
              FX("burst", anchor="root", size=2.4, count=24, dur=0.7, color="main", motif="feather")]),
        # the grand jete: a split-leap that flings the whole court outward
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, 2.4, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.7, 0.55, -0.4, 1),
                  L=(-0.7, 0.55, 0.4, 1), legs=SPLIT_AIR, air=True), snap=0.15, hitstop=0.16, hit=True,
          fx=[FX("ring", anchor="feet", radius=30, dur=0.7, width=3.4, count=3, color="main"),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.0, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.14, color="core"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # land and sink into a deep reverence, wings swept low behind
        K(0.24, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), R=(0.6, -0.2, 0.6, 1), L=(-0.6, -0.2, 0.6, 1),
                  feet=lunge("L", 0.9)), ease="in", mark="Land"),
        K(0.4, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(-14, 0, 0), R=(0.7, -0.35, 0.55, 1),
                 L=(-0.6, -0.5, -0.4, 0.9), feet=kneel("R")), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.8, color="second", motif="feather")]),
    ], notes="Fifth position on one toe, four whipping fouette turns, a grand jete that flings them out, a reverence."),
    strike=strike("circle", knock="back", power=12, radius=30),
    hold_fx=[FX("ring", anchor="feet", radius=10, dur=0.4, width=1.0, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Lullaby for the Deathless Court
SING_L = S(lt=(4, 0, 10), lt_p=(0, 3.0, 0), ut=(6, 10, 8), head=(6, 0, 8), R=(-0.3, 0.1, -0.6, 0.45),
           L=(-0.85, 0.45, -0.35, 1), lw=(0, 0, -40), feet=air(0.3, 0.9), legs=TUCK, air=True)
SING_R = S(lt=(4, 0, -10), lt_p=(0, 3.1, 0), ut=(6, -10, -8), head=(6, 0, -8), L=(0.3, 0.1, -0.6, 0.45),
           R=(0.85, 0.45, -0.35, 1), rw=(0, 0, 40), feet=air(0.3, 0.9), legs=TUCK, air=True)
F = Move(
    tap=Clip([
        # she bows, folded in her wings; the court falls quiet
        K(0.45, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(-18, 0, 0), **WRAPPED, feet=stand(0.5)),
          ease="inout", hold=0.35,
          fx=[FX("darken", intensity=0.45, dur=7.0),
              FX("field", anchor="feet", radius=60, dur=6.0, color="second"),
              FX("charge", anchor="root", size=4.0, dur=1.0, color="main")]),
        # she floats up, singing: one hand at her heart, the other sweeping out
        K(0.8, S(lt=(8, 0, 0), lt_p=(0, 2.6, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(-0.3, 0.1, -0.6, 0.45),
                 L=(-0.8, 0.5, -0.5, 1), lw=(0, 0, -40), feet=air(0.3, 0.6), air=True),
          ease="inout", mark=["VFX_Windup", "SuperArmorStart"],
          fx=[FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.2, color="second"),
              FX("meteor", anchor="feet", dist=20, radius=48, count=12, size=3, dur=1.4, color="main"),
              FX("burst", anchor="root", size=3.0, count=20, dur=2.0, color="second", motif="note")]),
        # the lullaby rocks side to side, embers falling like snow
        K(0.5, SING_R, ease="inout",
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.4, color="second", motif="ember")]),
        K(0.5, SING_L, ease="inout", hit=(0.0, 0.3),
          fx=[FX("ring", anchor="feet", radius=60, dur=1.0, width=1.0, color="accent")]),
        K(0.5, SING_R, ease="inout", label="gather",
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="accent", motif="note")]),
        # she cradles the glowing egg high over her head
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.15, 1, 0.0, 0.8),
                 L=(-0.15, 1, 0.0, 0.8), feet=air(0.35, 0.8), legs=TUCK, air=True), ease="inout", hold=0.5,
          tremble=1.8, label="release",
          fx=[FX("hero", shape="orb", species="egg", anchor="head", dist=0, size=10, strike=0.7, dur=2.4,
                 color="core", color2="second"),
              FX("charge", anchor="hands", size=5.0, dur=0.7, color="core")]),
        # she tears it open: arms flung apart, a star in the air
        K(0.1, S(lt=(14, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.9, 0.45, 0.1, 1),
                 L=(-0.9, 0.45, 0.1, 1), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.12,
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("burst", anchor="head", size=7.0, count=50, dur=1.0, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # she dives to one knee and every feather erupts in a pillar of dawn
        K(0.24, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.6, -0.6, 0.45, 1),
                  L=(-0.6, -0.6, 0.45, 1), feet=kneel("L")), ease="in", hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd"],
          fx=[FX("pillar", anchor="front", dist=0, radius=10, height=160, dur=1.0, color="core"),
              FX("pillar", anchor="front", dist=22, radius=6, height=120, dur=1.0, color="main", delay=0.1),
              FX("pillar", anchor="front", dist=40, radius=6, height=120, dur=1.0, color="second", delay=0.2),
              FX("spikes", anchor="feet", pattern="ring", length=60, count=12, height=12, dur=1.4, color="second"),
              FX("ring", anchor="feet", radius=60, dur=1.0, width=5.0, count=3, color="main"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.2, color="second", motif="feather"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.6, -0.55, 0.5, 1),
                 L=(-0.6, -0.55, 0.5, 1), feet=kneel("L")), hold=0.4, hit=(0.0, 0.3),
          fx=[FX("pillar", anchor="front", dist=12, radius=6, height=120, dur=0.9, color="core"),
              FX("pillar", anchor="front", dist=32, radius=6, height=120, dur=0.9, color="main", delay=0.15)]),
        # still on one knee, she raises both wings to the sunrise
        K(0.6, S(lt=(4, 0, 0), lt_p=(0, -0.75, 0), ut=(16, 0, 0), head=(-14, 0, 0), R=(0.55, 0.8, 0.1, 1),
                 L=(-0.55, 0.8, 0.1, 1), feet=kneel("L")), ease="inout", hold=0.9,
          fx=[FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.0, color="core"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="ember")]),
    ], notes="Bow, float up singing, rock the lullaby, cradle the egg, tear it open, dive to one knee as pillars rise."),
    strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=60),
    motion=rise("VFX_Windup", "VFX_Ultimate", 14, 1.0),
)

# =========================================================================================== Awakening: Dawn over the Kingdom
AWAKEN = Clip([
    # curled on the ground inside her wings, like an egg
    K(0.6, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-20, 0, 0), head=(-20, 0, 0), **WRAPPED, feet=squat(0.6)),
      ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.4, dur=7.0), FX("charge", anchor="root", size=3.0, dur=1.2, color="main")]),
    # a heartbeat, twice
    K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.75, 0), ut=(-14, 0, 0), head=(-16, 0, 0), **WRAPPED, feet=squat(0.6)),
      snap=0.2, hold=0.3,
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=1.2, color="main")]),
    K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(-14, 0, 0), **WRAPPED, feet=squat(0.6)),
      snap=0.25, hold=0.35,
      fx=[FX("ring", anchor="feet", radius=20, dur=0.7, width=1.6, color="second")]),
    # she unfurls, rising to stand, wings opening slowly
    K(0.7, S(lt=(4, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.8, 0.2, -0.3, 1),
             L=(-0.8, 0.2, -0.3, 1), feet=tiptoe(0.4)), ease="inout",
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="second")]),
    # palms joined overhead in a point of flame, she rises off the ground
    K(0.7, S(lt=(6, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.1, 1, 0.0, 1),
             L=(0.1, 1, 0.0, 1), feet=air(0.2, 0.3), legs=DIVE_AIR, air=True), ease="inout", hold=0.5, tremble=1.4,
      mark="VFX_Windup",
      fx=[FX("pillar", anchor="feet", radius=4, height=120, dur=1.0, color="second"),
          FX("rays", anchor="feet", radius=26, count=8, height=150, dur=2.2, color="core")]),
    # the change: wings flung wide, back arched, a burst of sunrise
    K(0.14, S(lt=(16, 0, 0), lt_p=(0, 3.2, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.95, 0.35, 0.3, 1),
              L=(-0.95, 0.35, 0.3, 1), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.2,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="bird", species="phoenix", anchor="feet", dist=0, size=44, strike=0.2, dur=3.6,
             color="main", color2="second"),
          FX("burst", anchor="root", size=6.0, count=55, dur=1.2, color="second", motif="feather"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # she turns slowly in the air, beating her new wings: down, up, down
    K(0.5, S(lt=(6, 0, 0), lt_p=(0, 3.0, 0), ut=(6, 0, 0), R=(0.8, -0.45, 0.25, 1), L=(-0.8, -0.45, 0.25, 1),
             feet=air(0.4, 0.4), legs=DIVE_AIR, air=True), spin=360, ease="inout",
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=5, color="second", delay=-0.4)]),
    K(0.3, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(12, 0, 0), R=(0.7, 0.7, 0.3, 1), L=(-0.7, 0.7, 0.3, 1),
             feet=air(0.4, 0.4), legs=DIVE_AIR, air=True), ease="inout",
      fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.2, color="accent", motif="star")]),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, 3.0, 0), ut=(4, 0, 0), R=(0.85, -0.4, 0.2, 1), L=(-0.85, -0.4, 0.2, 1),
             feet=air(0.4, 0.4), legs=DIVE_AIR, air=True), ease="inout",
      fx=[FX("ring", anchor="root", radius=16, dur=0.7, width=1.6, air=True, color="second")]),
    # she glides down into an arabesque on the left toe and holds it
    K(0.6, S(lt=(-18, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.85, 0.4, 0.2, 1),
             L=(-0.3, 0.75, -0.5, 1), feet=toe_l(0.2), legs=ARABESQUE_R), ease="inout",
      mark="Land", hold=0.7,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="second"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="second", motif="feather")]),
], notes="Curled in her wings like an egg, a heartbeat, unfurls, rises, bursts into the bird-woman, lands in arabesque.")

KIT = Kit("The Firebird", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
