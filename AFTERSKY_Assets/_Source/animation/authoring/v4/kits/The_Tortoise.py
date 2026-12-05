"""The Tortoise (Fable, Form, unarmed): Slow and Steady. Every move is heavy, planted and patient, and lands like a drum.

  M1   four heavy forefoot swipes: an overhead claw brought down like a drumstick, a low flat swipe with the left
       forefoot across the front, a two-handed ground scoop that flings sand up, and a double-arm clap-down onto the
       ground from overhead.
  Z    Plod On: hands on his knees, then three sumo stomps (right leg high, stomp; left leg high, stomp; both arms
       raised with the right leg up, the biggest stomp), each quaking a wedge of sand ahead; he exhales on his knees.
  X    The Fox Drops the Flag: draws the starting line in the sand, sets himself like a sprinter, both hands on the
       line, the fox judge drops its flag and he throws his arms out and hauls the target in twice, then slams both
       fists down on the line and bows politely.
  C    Never Once Stopped: pulls into his shell with his arms crossed over his head, crouches deeper as the jade ring
       grows, jumps with his limbs spread like a starfish and drops his whole weight in a sit-down shell slam.
  V    The Hare Wakes Too Late: palms together at his cheek (a pillow), the giant hare curls up asleep 30 studs away,
       he rocks side to side humming a lullaby, spreads his arms wide, CLAPS, and laughs holding his belly.
  F    The Winning Post: his arms spread at the finish ribbon, three slow plodding steps, his chest to the ribbon,
       then he bursts through it jumping with his arms in a V and grows into the Champion Tortoise, quakes the
       ground, bows like a champion and waves to the cheering animals.
  Awaken  The One Who Won Slowly: sits cross-legged in meditation, rises slowly with his palms lifting, curls into
       his shell, bursts out with the gleaming dome and laurel crown (the change), turns slowly to show it, and
       stomps once.
"""
from powers_v4_lib import *  # noqa: F401,F403

KNEES = dict(R=(0.4, -0.75, -0.35, 0.72), L=(-0.4, -0.75, -0.35, 0.72))      # hands on his knees
SHELL = dict(R=(-0.3, 0.6, -0.3, 0.55), L=(0.3, 0.6, -0.3, 0.55))           # arms crossed over his head
LEGS_OUT = {"RightUpperLeg": (86, 0, 12), "RightLowerLeg": (-8, 0, 0), "LeftUpperLeg": (86, 0, -12),
            "LeftLowerLeg": (-8, 0, 0)}                                     # sat down, legs straight out in front


def _sand(dist, size=1.0):
    """A drumbeat thud with a ripple of sand."""
    return [FX("ring", anchor="front", dist=dist, radius=8 * size, width=1.2, dur=0.5, color="accent"),
            FX("burst", anchor="front", dist=dist, size=1.8 * size, count=int(14 * size), dur=0.6, color="accent",
               motif="dust"),
            FX("shake", intensity=0.3 * size, dur=0.2)]


# =========================================================================================== M1: forefoot swipes
M1 = [
    # 1. up on his toes with the right claw raised high, then a step in and the claw chopped down like a drumstick
    Clip([
        K(0.2, S(lt=(8, -10, 0), lt_p=(0, -0.05, 0), ut=(10, -8, 0), head=(-8, 0, 0), R=(0.35, 0.95, 0.15, 0.95),
                 rw=(30, 0, 0), L=(-0.45, 0.2, -0.6, 0.75), feet=tiptoe(0.65)), ease="inout"),
        K(0.1, S(lt=(-22, 6, 0), lt_p=(0, -0.8, 0), ut=(-12, 6, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.9, 1),
                 rw=(-50, 0, 0), L=(-0.5, -0.3, 0.3, 0.75), feet=lunge("R", 1.35)), ease="in", hitstop=0.1,
          hit=True, mark="ComboWindow@+0.1", fx=_sand(4)),
        K(0.24, S(lt=(-18, 6, 0), lt_p=(0, -0.75, 0), ut=(-10, 4, 0), head=(8, 0, 0), R=(0.15, -0.5, -0.85, 0.95),
                  rw=(-40, 0, 0), L=(-0.5, -0.35, 0.3, 0.75), feet=lunge("R", 1.3)), hold=0.12),
    ], notes="Up on his toes with the claw raised, then a step in and an overhead claw chopped down."),
    # 2. a low flat swipe with the left forefoot across the front
    Clip([
        K(0.22, S(lt=(-2, 22, 0), lt_p=(0, -0.3, 0), ut=(-2, 16, 0), L=(-0.95, -0.15, 0.15, 1), lw=(0, 0, -30),
                  R=(0.4, -0.5, -0.45, 0.7), feet=one_leg("R"), legs=knee_lift("L", 85, -80)), ease="inout"),
        K(0.1, S(lt=(-14, -18, 0), lt_p=(0, -0.95, 0), ut=(-8, -14, 0), L=(0.4, -0.4, -0.85, 1), lw=(0, 0, 30),
                 R=(0.55, -0.4, 0.0, 0.7), feet=wide(1.15, 0.2)), hitstop=0.1, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=-4, spin=-1, width=1.6, dur=0.3, color="main")]
          + _sand(5)),
        K(0.24, S(lt=(-10, -16, 0), lt_p=(0, -0.9, 0), ut=(-6, -12, 0), L=(0.35, -0.45, -0.8, 0.95),
                  R=(0.55, -0.4, 0.0, 0.7), feet=wide(1.12, 0.2)), hold=0.12),
    ], notes="The left knee raised with the forefoot cocked wide, then stamped down into a low flat swipe across the front."),
    # 3. a two-handed ground scoop that flings sand up into the target
    Clip([
        K(0.22, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.2, -0.85, -0.5, 1),
                  L=(-0.2, -0.85, -0.5, 1), rw=(40, 0, 0), lw=(40, 0, 0), feet=squat(0.95)), ease="inout"),
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.2, 0.55, -0.8, 1),
                 L=(-0.2, 0.55, -0.8, 1), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=tiptoe(0.7)), snap=0.15,
          hitstop=0.1, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="front", dist=4, size=2.6, count=26, dur=0.8, color="accent", motif="dust"),
              FX("cone", anchor="front", length=10, angle=50, dur=0.4, color="accent"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.24, S(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.25, 0.45, -0.8, 0.95),
                  L=(-0.25, 0.45, -0.8, 0.95), feet=stand(0.7)), hold=0.12),
    ], notes="Both hands scoop the ground and fling a spray of sand up into the target."),
    # 4. both hands clasped into one great hammer over his right shoulder and swung down across to low left
    Clip([
        K(0.24, S(lt=(4, -24, 0), lt_p=(0, -0.35, 0), ut=(8, -18, 0), head=(-6, 0, 0), R=(0.35, 0.6, 0.2, 0.55),
                  L=(0.55, 0.5, 0.15, 0.8), feet=wide(1.0)), ease="inout", hold=0.06, tremble=1.0),
        K(0.12, S(lt=(-26, 22, 0), lt_p=(0, -1.0, 0), ut=(-12, 18, 0), head=(12, 0, 0), R=(-0.35, -0.55, -0.75, 0.95),
                  L=(-0.2, -0.55, -0.8, 0.85), feet=wide(1.15, 0.2)), ease="in", hitstop=0.16, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=-50, spin=1, width=2.0, dur=0.3, color="main")]
          + _sand(4, 1.4) + [FX("cracks", anchor="front", dist=4, radius=9, dur=1.2, color="main")]),
        K(0.26, S(lt=(-22, 20, 0), lt_p=(0, -0.95, 0), ut=(-10, 16, 0), head=(10, 0, 0), R=(-0.3, -0.6, -0.7, 0.92),
                  L=(-0.18, -0.6, -0.75, 0.82), feet=wide(1.12, 0.2)), hold=0.12),
    ], notes="Both hands clasped into one hammer over his right shoulder, swung down across to low left."),
]

# =========================================================================================== Z: Plod On


def _stomp(side, dist, big=False, label=None, mark=None):
    s = 1.35 if big else 1.0
    return K(0.12, S(lt=(-14 if big else -8, 0, 0), lt_p=(0, -1.05 if big else -0.95, 0), ut=(-10 if big else -4, 0, 0),
                     head=(10, 0, 0), feet=wide(1.15, 0.2),
                     **(dict(R=(0.4, -0.8, -0.3, 0.75), L=(-0.4, -0.8, -0.3, 0.75)) if big else KNEES)),
             ease="in", hitstop=0.16 if big else 0.1, hit=True, label=label, mark=mark,
             fx=[FX("cone", anchor="front", length=14 * s, angle=60, dur=0.5, color="accent"),
                 FX("burst", anchor="front", dist=7, size=3.0 * s, count=int(24 * s), dur=0.8, color="accent",
                    motif="dust"),
                 FX("ring", anchor="feet", radius=4, width=1.0, dur=0.6, color="main"),
                 FX("shake", intensity=0.45 * s, dur=0.3)]
             + ([FX("burst", anchor="front", dist=10, size=3.0, count=20, dur=1.0, color="main", motif="leaf")]
                if big else []))


Z = Move(
    tap=Clip([
        # a sumo crouch, hands on his knees
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(8, 0, 0), feet=wide(1.1), **KNEES),
          ease="inout", mark="SuperArmorStart",
          fx=[FX("ring", anchor="feet", radius=6, width=1.0, dur=0.6, color="main")]),
        # the right leg lifted high, leaning on the left
        K(0.3, S(lt=(4, 0, -14), lt_p=(0, -0.1, 0), ut=(4, 0, -6), R=(0.85, 0.1, -0.2, 0.95), L=(-0.4, -0.75, -0.35, 0.7),
                 feet=one_leg("L"), legs=knee_lift("R", 100, -80)), ease="out", label="gather", hold=0.3,
          tremble=1.4, fx=[FX("charge", anchor="feet", size=2.4, dur=0.6, color="main")]),
        _stomp("R", 7, label="release", mark="VFX_Step1"),
        # the left leg lifted high
        K(0.28, S(lt=(4, 0, 14), lt_p=(0, -0.1, 0), ut=(4, 0, 6), L=(-0.85, 0.1, -0.2, 0.95), R=(0.4, -0.75, -0.35, 0.7),
                  feet=one_leg("R"), legs=knee_lift("L", 100, -80)), ease="out", hold=0.12),
        _stomp("L", 7),
        # both arms raised, the right leg up again, higher
        K(0.3, S(lt=(8, 0, -12), lt_p=(0, -0.05, 0), ut=(8, 0, -4), head=(-6, 0, 0), R=(0.5, 0.9, -0.1, 1),
                 L=(-0.5, 0.9, -0.1, 1), feet=one_leg("L"), legs=knee_lift("R", 110, -75)), ease="out", hold=0.2,
          tremble=1.2),
        _stomp("R", 7, big=True, mark="VFX_Step3"),
        # he exhales, hands back on his knees
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(6, 0, 0), feet=wide(1.1, 0.2), **KNEES),
          ease="inout", hold=0.45, mark="SuperArmorEnd",
          fx=[FX("burst", anchor="front", dist=12, size=4.0, count=24, dur=1.6, color="accent", motif="dust")]),
    ], notes="Three sumo stomps, right, left and a big one with both arms raised, each quaking a 14-stud wedge."),
    strike=strike("cone", knock="up", power=5, reach=14, angle=60),
    motion=dash("VFX_Step1", "VFX_Step3", 15),
    hold_fx=[FX("ring", anchor="feet", radius=5, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=6, dur=0.4, loop=True, color="accent", motif="dust")],
)

# =========================================================================================== X: the fox drops the flag
X = Move(
    tap=Clip([
        # bent over, drawing the starting line in the sand with one finger
        K(0.3, S(lt=(-28, -14, 0), lt_p=(0, -0.8, 0), ut=(-12, -8, 0), head=(14, 0, 0), R=(0.65, -0.75, -0.25, 1),
                 L=(-0.35, -0.4, -0.35, 0.6), feet=wide(1.0)), ease="inout"),
        K(0.4, S(lt=(-28, 14, 0), lt_p=(0, -0.8, 0), ut=(-12, 8, 0), head=(14, 0, 0), R=(-0.2, -0.85, -0.45, 1),
                 L=(-0.4, -0.4, -0.3, 0.6), feet=wide(1.0)), ease="inout",
          fx=[FX("cracks", anchor="front", dist=3, radius=9, dur=2.0, color="accent"),
              FX("burst", anchor="front", dist=3, size=1.6, count=12, dur=0.8, color="accent", motif="dust")]),
        # set like a sprinter on one knee, both hands on the line: the fox judge appears out by the target
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -1.15, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.2, -0.85, -0.45, 1),
                 L=(-0.2, -0.85, -0.45, 1), feet=kneel("R")), ease="inout", label="gather", hold=0.35, tremble=1.2,
          fx=[FX("summon", anchor="front", dist=30, count=1, size=5, dur=2.4, color="second"),
              FX("burst", anchor="front", dist=30, size=2.0, count=14, dur=0.8, color="second", motif="star")]),
        # the flag drops: both arms thrown out at the target
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.1, 0.1, -1, 1),
                 L=(-0.1, 0.1, -1, 1), feet=lunge("L", 1.35)), snap=0.2, hitstop=0.1, hit=True, mark="GrabStart",
          label="release",
          fx=[FX("tether", anchor="hands", dist=30, width=1.6, dur=0.6, hand=True, color="main"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # hauled in, sitting back, twice
        K(0.2, S(lt=(16, 0, 0), lt_p=(0, -0.95, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.35, -0.05, -0.15, 0.45),
                 L=(-0.35, -0.05, -0.15, 0.45), feet=lunge("L", 1.35)), ease="out",
          fx=[FX("tether", anchor="hands", dist=22, width=1.6, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=20, size=2.6, count=18, dur=0.7, color="accent", motif="dust")]),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), R=(0.1, 0.1, -0.95, 0.95), L=(-0.1, 0.1, -0.95, 0.95),
                  feet=lunge("L", 1.35))),
        K(0.2, S(lt=(20, 0, 0), lt_p=(0, -1.0, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.35, -0.05, -0.15, 0.45),
                 L=(-0.35, -0.05, -0.15, 0.45), feet=lunge("L", 1.35)), ease="out",
          fx=[FX("tether", anchor="hands", dist=12, width=1.6, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=10, size=3.0, count=22, dur=0.7, color="accent", motif="dust")]),
        # both fists slammed down on the line at his feet
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.15, -0.8, -0.55, 1),
                  L=(-0.15, -0.8, -0.55, 1), feet=lunge("L", 1.35)), ease="in", hitstop=0.16, hit=True,
          mark="GrabEnd", fx=_sand(3, 1.4)),
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.15, -0.8, -0.5, 0.95),
                  L=(-0.15, -0.8, -0.5, 0.95), feet=lunge("L", 1.3)), hold=0.2),
        # he straightens and bows politely
        K(0.4, S(lt=(-30, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(-12, 0, 0), R=(0.25, -0.85, -0.2, 0.9),
                 L=(-0.25, -0.85, -0.2, 0.9), feet=stand(0.55)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.0, count=12, dur=1.4, color="main", motif="leaf")]),
    ], notes="Draws the line, sets like a sprinter, the fox drops the flag: arms out, two hauls, fists on the line, a bow."),
    strike=strike("line", knock="pull", power=12, reach=30, width=8),
    hold_fx=[FX("burst", anchor="front", dist=6, size=1.6, count=6, dur=0.4, loop=True, color="accent", motif="dust"),
             FX("charge", anchor="hands", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: never once stopped
C = Move(
    tap=Clip([
        # into his shell: crouched, arms crossed over his head
        K(0.35, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-20, 0, 0), head=(-20, 0, 0), feet=squat(0.9), **SHELL),
          ease="inout",
          fx=[FX("ring", anchor="feet", radius=12, width=1.4, dur=0.8, color="main"),
              FX("charge", anchor="root", size=3.0, dur=0.6, color="main")]),
        # deeper, the jade ring growing with every stack
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -1.2, 0), ut=(-22, 0, 0), head=(-22, 0, 0), feet=squat(0.95), **SHELL),
          label="gather", hold=0.35, tremble=1.6,
          fx=[FX("ring", anchor="feet", radius=22, width=1.8, dur=0.8, color="main"),
              FX("burst", anchor="feet", size=2.4, count=18, dur=0.8, color="main", motif="leaf")]),
        # up like a starfish
        K(0.32, S(lt=(6, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.9, 0.45, -0.1, 1),
                  L=(-0.9, 0.45, -0.1, 1), legs=STAR_AIR, air=True), ease="out", hold=0.15, label="release",
          fx=[FX("burst", anchor="feet", size=3.0, count=22, dur=0.8, color="accent", motif="dust")]),
        # the whole weight dropped in a sit-down shell slam
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -1.9, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.45, -0.7, 0.35, 0.9),
                  L=(-0.45, -0.7, 0.35, 0.9), legs=LEGS_OUT), ease="in", hitstop=0.26, hit=True, mark="Impact",
          fx=[FX("ring", anchor="feet", radius=32, width=3.0, count=3, dur=1.0, color="accent"),
              FX("ring", anchor="feet", radius=20, width=2.0, dur=0.9, color="main", delay=0.1),
              FX("burst", anchor="feet", size=6.0, count=44, dur=1.2, color="main", motif="leaf"),
              FX("burst", anchor="feet", size=5.0, count=30, dur=1.2, color="accent", motif="dust", delay=0.05),
              FX("cracks", anchor="feet", radius=24, dur=2.0, color="accent"),
              FX("shield", anchor="root", radius=6, dur=0.5, color="main"),
              FX("shake", intensity=0.9, dur=0.5)]),
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -1.85, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.45, -0.7, 0.35, 0.9),
                 L=(-0.45, -0.7, 0.35, 0.9), legs=LEGS_OUT), hold=0.5, tremble=1.0),
        # knees drawn in, then up onto his feet
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -1.75, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.45, -0.7, 0.3, 0.88),
                  L=(-0.45, -0.7, 0.3, 0.88), legs={"RightUpperLeg": (80, 0, 14), "RightLowerLeg": (-110, 0, 0),
                                                    "LeftUpperLeg": (80, 0, -14), "LeftLowerLeg": (-110, 0, 0)}),
          ease="inout"),
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -1.1, 0), ut=(-8, 0, 0), head=(8, 0, 0), feet=squat(0.9), **KNEES),
          ease="inout"),
        # up again, arms folded across his chest, unbothered
        K(0.55, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(-0.4, -0.05, -0.45, 0.42),
                  L=(0.4, -0.15, -0.45, 0.42), feet=stand(0.75)), ease="inout", hold=0.6,
          fx=[FX("shield", anchor="root", radius=6, dur=0.5, color="main"),
              FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="main", motif="leaf")]),
    ], notes="Pulls into his shell, the ring grows, a starfish jump, and a sit-down shell slam; up with arms folded."),
    strike=strike("circle", knock="down", power=10, radius=22, centre=0),
    hold_fx=[FX("ring", anchor="feet", radius=14, width=1.2, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: the hare wakes too late
_PILLOW = dict(R=(-0.1, 0.35, -0.4, 0.42), L=(-0.05, 0.4, -0.4, 0.4))     # palms together at his left cheek


def _sway(z, label=None):
    return K(0.4, S(lt=(0, 0, z), lt_p=(0, -0.35, 0), ut=(2, 0, z * 0.6), head=(0, 0, 18), feet=wide(0.9),
                    **_PILLOW), ease="inout", label=label, hold=0.15 if label else 0.0,
             tremble=0.4 if label else 0.0,
             fx=[FX("burst", anchor="front", dist=30, size=2.4, count=10, dur=1.2, color="second", motif="note"),
                 FX("ring", anchor="front", dist=30, radius=25, width=1.0, dur=0.8, color="main")])


V = Move(
    tap=Clip([
        # palms together at his cheek, head tilted: the giant hare curls up asleep under its shade tree
        K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), head=(0, 0, 20), feet=wide(0.9), **_PILLOW),
          ease="inout",
          fx=[FX("hero", shape="beast", species="fox", anchor="front", dist=30, size=18, strike=0.8, dur=4.2,
                 color="second", color2="main"),
              FX("zone", anchor="front", dist=30, radius=25, dur=3.0, color="main"),
              FX("burst", anchor="front", dist=30, size=5.0, count=30, dur=1.8, color="main", motif="leaf")]),
        # a lullaby: he rocks side to side
        _sway(-12, label="gather"),
        _sway(12),
        _sway(-12),
        # arms spread wide, up on his toes
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.95, 0.3, -0.1, 1),
                 L=(-0.95, 0.3, -0.1, 1), feet=tiptoe(0.7)), ease="out", hold=0.25, tremble=1.0, label="release"),
        # CLAP: the hare jolts awake in a panic and bowls over the drowsy
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(-0.38, 0.2, -0.9, 0.95),
                 L=(0.38, 0.2, -0.9, 0.95), feet=wide(0.95)), snap=0.2, hitstop=0.18, hit=True, mark="VFX_Wake",
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=44, dur=1.0, color="accent", motif="dust"),
              FX("ring", anchor="front", dist=30, radius=25, width=3.0, count=2, dur=0.7, color="main"),
              FX("burst", anchor="hands", size=2.0, count=16, dur=0.5, color="core", motif="star"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.12, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), R=(-0.36, 0.2, -0.9, 0.93),
                  L=(0.36, 0.2, -0.9, 0.93), feet=wide(0.95)), hold=0.15),
        # he laughs, holding his belly
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(-0.15, -0.6, -0.35, 0.45),
                  L=(0.15, -0.6, -0.35, 0.45), feet=wide(0.9)), ease="inout"),
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(24, 0, 0), R=(-0.15, -0.6, -0.35, 0.45),
                 L=(0.15, -0.6, -0.35, 0.45), feet=wide(0.9)), ease="inout"),
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.5, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(-0.15, -0.6, -0.35, 0.45),
                 L=(0.15, -0.6, -0.35, 0.45), feet=wide(0.9)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=24, dur=1.6, color="accent", motif="dust")]),
    ], notes="A pillow at his cheek (the hare sleeps), a rocking lullaby, arms wide, CLAP (it wakes), a belly laugh."),
    strike=strike("circle", knock="down", power=10, radius=25, centre=30),
    hold_fx=[FX("ring", anchor="front", dist=30, radius=25, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="front", dist=30, size=1.6, count=6, dur=0.4, loop=True, color="second",
                motif="note")],
)

# =========================================================================================== F: the winning post


def _plod(side, n):
    return K(0.42, S(lt=(-6, 0, 10 if side == "R" else -10), lt_p=(0, -0.3, 0), ut=(-4, 0, 0),
                     R=(0.95, 0.3, -0.15, 1), L=(-0.95, 0.3, -0.15, 1),
                     feet=one_leg("L" if side == "R" else "R"), legs=knee_lift(side, 70, -70)), ease="inout",
             fx=[FX("ring", anchor="feet", radius=5, width=1.0, dur=0.6, color="main", delay=0.3),
                 FX("burst", anchor="feet", size=1.8, count=10, dur=0.6, color="accent", motif="dust", delay=0.3),
                 FX("shake", intensity=0.2 + 0.1 * n, dur=0.2, delay=0.3)])


F = Move(
    tap=Clip([
        # arms spread wide: the giant finish ribbon stretches across the field ahead
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.95, 0.3, -0.15, 1),
                 L=(-0.95, 0.3, -0.15, 1), feet=wide(0.85)), ease="inout",
          fx=[FX("darken", intensity=0.4, dur=6.5),
              FX("slash", anchor="front", dist=10, radius=30, arc=160, tilt=0, spin=1, width=1.0, dur=0.8,
                 color="accent"),
              FX("field", anchor="feet", radius=60, dur=5.0, color="main")]),
        # three slow plodding steps toward it
        _plod("R", 0), _plod("L", 1), _plod("R", 2),
        # chest to the ribbon, arms swept back like a finisher
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.45, 0), ut=(14, 0, 0), head=(-6, 0, 0), R=(0.5, -0.35, 0.65, 0.95),
                 L=(-0.5, -0.35, 0.65, 0.95), feet=lunge("L", 1.1)), ease="inout", label="gather", hold=0.35,
          tremble=1.3,
          fx=[FX("slash", anchor="front", dist=2, radius=30, arc=160, tilt=0, spin=1, width=1.2, dur=0.6,
                 color="accent"),
              FX("charge", anchor="root", size=4.0, dur=0.6, color="main")]),
        # through it! a jump with the arms in a V: he grows into the Champion Tortoise
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, 1.8, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.55, 0.9, -0.05, 1),
                  L=(-0.55, 0.9, -0.05, 1), legs=STAR_AIR, air=True), ease="out", hold=0.25,
          mark=["ModelSwap", "VFX_Transform"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="accent"),
              FX("hero", shape="giant", species="colossus", anchor="feet", dist=0, size=30, strike=0.6, dur=4.5,
                 color="main", color2="accent"),
              FX("burst", anchor="root", size=6.0, count=55, dur=1.4, color="accent", motif="leaf"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="main")]),
        # lands in a quake squat: milestones erupt
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.3, -0.8, -0.45, 1),
                  L=(-0.3, -0.8, -0.45, 1), feet=wide(1.2, 0.2)), ease="in", hitstop=0.32, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("ring", anchor="feet", radius=60, width=6.0, count=4, dur=1.2, color="main"),
              FX("cracks", anchor="feet", radius=60, dur=2.4, color="accent"),
              FX("spikes", anchor="feet", pattern="ring", length=30, count=10, height=12, dur=1.2, color="main"),
              FX("debris", anchor="feet", count=26, size=2.6, dur=1.8),
              FX("burst", anchor="feet", size=9.0, count=50, dur=1.4, color="accent", motif="dust"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, -0.8, -0.42, 0.95),
                 L=(-0.3, -0.8, -0.42, 0.95), feet=wide(1.18, 0.2)), hold=0.5, tremble=1.0),
        # a champion's bow, right hand on his heart
        K(0.5, S(lt=(-32, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.25, -0.1, -0.5, 0.4),
                 L=(-0.6, -0.6, 0.2, 0.85), feet=stand(0.6)), ease="inout", hold=0.45,
          fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
        # waves to the cheering animals: one arm, the other, then both up
        K(0.35, S(lt=(4, -14, 0), lt_p=(0, -0.2, 0), ut=(6, -10, 0), R=(0.55, 0.95, -0.1, 1), rw=(0, 0, 30),
                  L=(-0.4, -0.7, -0.2, 0.7), feet=stand(0.6)), ease="inout",
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="accent", motif="leaf")]),
        K(0.3, S(lt=(4, 14, 0), lt_p=(0, -0.2, 0), ut=(6, 10, 0), L=(-0.55, 0.95, -0.1, 1), lw=(0, 0, -30),
                 R=(0.4, -0.7, -0.2, 0.7), feet=stand(0.6)), ease="inout"),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.55, 0.9, -0.05, 1),
                 L=(-0.55, 0.9, -0.05, 1), feet=stand(0.65)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=5.0, count=36, dur=1.8, color="accent", motif="star")]),
    ], notes="Arms spread at the ribbon, three plodding steps, chest to it, bursts through and grows, quake, bow, waves."),
    strike=strike("circle", knock="up", power=8, at="VFX_Ultimate", radius=60, centre=0),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # cross-legged in meditation, hands on his knees
    K(0.7, S(lt=(-4, 0, 0), lt_p=(0, -2.3, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.45, -0.7, -0.4, 0.7),
             L=(-0.45, -0.7, -0.4, 0.7), legs=CROSS_LEGGED), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.4, dur=7.5),
          FX("zone", anchor="feet", radius=20, dur=3.0, color="main"),
          FX("burst", anchor="root", size=3.0, count=20, dur=1.8, color="main", motif="leaf")]),
    # he rises very slowly, palms lifting
    K(0.9, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.75, 0.25, -0.35, 0.92),
             L=(-0.75, 0.25, -0.35, 0.92), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.7)), ease="inout", hold=0.3,
      fx=[FX("lift", anchor="feet", radius=24, count=30, dur=1.6, color="accent")]),
    # into his shell
    K(0.35, S(lt=(-16, 0, 0), lt_p=(0, -1.05, 0), ut=(-20, 0, 0), head=(-20, 0, 0), feet=squat(0.9), **SHELL),
      ease="inout", hold=0.5, tremble=1.5,
      fx=[FX("zone", anchor="feet", radius=20, dur=2.0, dome=True, color="main"),
          FX("charge", anchor="root", size=4.0, dur=0.8, color="main")]),
    # bursting out: the gleaming dome and the laurel crown
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 0.3, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.7, 0.75, -0.1, 1),
             L=(-0.7, 0.75, -0.1, 1), feet=tiptoe(0.7)), snap=0.15, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="crown", anchor="head", dist=0, size=20, strike=0.3, dur=4.0,
             color="accent", color2="main"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.2, color="main", motif="leaf"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # a slow turn all the way round to show it off
    K(1.2, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), R=(0.9, 0.3, -0.2, 1), L=(-0.9, 0.3, -0.2, 1),
             feet=wide(0.85)), ease="inout", spin=-360,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="leaf")]),
    # one leg up, and a single stomp
    K(0.35, S(lt=(4, 0, -12), lt_p=(0, -0.1, 0), ut=(4, 0, -6), R=(0.85, 0.2, -0.2, 0.95), L=(-0.4, -0.75, -0.35, 0.7),
              feet=one_leg("L"), legs=knee_lift("R", 100, -80)), ease="out", hold=0.3, tremble=1.0),
    K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(10, 0, 0), feet=wide(1.15, 0.2), **KNEES),
      ease="in", hitstop=0.2, mark="Land",
      fx=[FX("ring", anchor="feet", radius=30, width=3.0, dur=0.8, color="main"),
          FX("cracks", anchor="feet", radius=24, dur=2.0, color="accent"),
          FX("burst", anchor="feet", size=5.0, count=36, dur=1.2, color="accent", motif="dust"),
          FX("shake", intensity=0.8, dur=0.4)]),
    # stands tall, fists on his hips
    K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.4, -0.8, 0.2, 0.55),
             L=(-0.4, -0.8, 0.2, 0.55), feet=wide(0.85)), ease="inout", hold=0.6),
], notes="Cross-legged meditation, a slow rise, into the shell, bursts out with the dome and crown, a slow turn, a stomp.")

KIT = Kit("The Tortoise", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
