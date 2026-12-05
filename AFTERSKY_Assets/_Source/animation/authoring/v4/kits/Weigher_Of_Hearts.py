"""The Weigher of Hearts (God Tier, bare hands): the judge at the plumb line.

He moves in two registers: the stiff, frieze-flat poses of a temple wall (profile strides, crossed arms, the balance
beam of his own arms) and, when a verdict falls, the low, sudden spring of the jackal.
  M1   the judge's string: the scale tips (arms out as the beam, the body rolls hard to one side and the low arm
       chops), a one-legged crook hook with the knee high, an upright statue-stiff spinning backhand, and the gavel:
       a fist raised over an open palm, hammered shut as he drops to one knee.
  Z    Feather of Truth: he draws the feather from behind his ear, sights down his left arm side-on like a wall
       carving, flicks it like a dart, then turns and holds his arms out as the scale and lets it tip each way.
  X    Between the Gates of the Dead: arms flung wide to raise the two pylons, palms pressed together, a rigid
       processional glide down the corridor of gold with a guiding hand, a palm thrown to the sky to fling the path,
       and a profile stride held at the far gate.
  C    The Forty-Two Judges: arms crossed like a king on his coffin, he opens them to raise the hall and turns a slow
       circle round the seated judges, brings his fist down on his palm like a gavel, pushes the Spared out with
       both palms, and crosses his arms again.
  V    Jaws of the Devourer: down on all fours like the beast, he rears with his arms opened top and bottom like
       jaws, snaps them shut, worries the catch side to side, and flings it open.
  F    Hall of Two Truths: kneeling with bowed head under a dusk-gold sky, he rises into the balance beam of his own
       arms, tips it twice, springs up into the giant judge, makes one huge two-armed claw sweep and a two-fisted
       verdict slam, and stands as the level scale.
  Awaken  Guardian of the Scales: kneeling with a heart cupped in his hands, he sets heart and feather on the pans of
       his arms, waits for the plumb line, raises his arms in the ka, writes the verdict on his palm like the ibis
       scribe, and steps into a temple-wall stride.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


CROSSED = dict(R=(-0.35, 0.3, -0.55, 0.42), L=(0.35, 0.25, -0.55, 0.42))      # crook-and-flail arms over the chest
BALANCE = S(lt=(2, 0, 0), lt_p=(0, -0.05, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(1, 0.05, -0.05, 0.92), rw=(0, 0, 60),
            L=(-1, 0.05, -0.05, 0.92), lw=(0, 0, -60), feet=stand(0.55))   # his arms are the beam of the scale
# a temple-wall stride: hips in profile, shoulders square, the left foot forward
FRIEZE = S(lt=(0, -60, 0), lt_p=(0, -0.2, 0), ut=(4, 55, 0), head=(-4, -20, 0), R=(0.3, -0.95, 0.1, 0.9),
           L=(-0.1, 0.1, -0.85, 0.7), lw=(0, 0, -70), feet=lunge("L", 0.9, w=0.25))

# =========================================================================================== M1: the judge's string
M1 = [
    # 1. the scale tips: arms held out as the beam, the whole body rolls hard to its right and the right arm chops down
    Clip([
        K(0.13, S(lt=(4, 10, -16), lt_p=(0, -0.3, 0), ut=(6, 0, -10), head=(-4, 0, 14), R=(0.8, 0.55, -0.1, 0.95),
                  rw=(0, 0, 70), L=(-0.8, -0.55, -0.1, 0.95), lw=(0, 0, -50), feet=stand(0.8))),
        K(0.08, S(lt=(-6, -10, 30), lt_p=(0, -0.6, 0), ut=(-2, 0, 16), head=(4, 0, -24), R=(0.6, -0.75, -0.25, 0.97),
                  rw=(0, 0, 70), L=(-0.6, 0.78, -0.05, 0.95), lw=(0, 0, -50), feet=wide(1.2)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=11, arc=130, tilt=78, spin=-1, width=1.0, dur=0.2, color="accent",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.4, color="second", motif="feather")]),
        K(0.16, S(lt=(-4, -10, 24), lt_p=(0, -0.55, 0), ut=(-2, 0, 12), head=(4, 0, -18), R=(0.55, -0.8, -0.2, 0.92),
                  rw=(0, 0, 60), L=(-0.6, 0.7, -0.05, 0.92), lw=(0, 0, -40), feet=wide(1.2)), hold=0.1),
    ], notes="The scale tips: arms out as the beam, the body rolls hard to its right and the right arm chops down."),
    # 2. the crook: weight sinks back, then up onto the right leg with the left knee high, the left forearm hooks up
    Clip([
        K(0.12, S(lt=(-14, -30, 0), lt_p=(0, -0.6, 0), ut=(-6, -20, 0), L=(0.35, -0.65, -0.45, 0.75), lw=(40, 0, 0),
                  R=(0.55, -0.45, 0.35, 0.8), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(10, 35, -6), lt_p=(0, -0.05, 0), ut=(8, 20, -4), head=(-8, -20, 0), L=(-0.2, 0.85, -0.5, 0.62),
                  lw=(40, 0, 0), R=(0.5, -0.65, 0.35, 0.85), feet=one_leg("R", 1.0), legs=knee_lift("L", 90, -95)),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=120, tilt=-70, spin=1, width=1.0, dur=0.2, color="accent",
                 particles=True),
              FX("slash", anchor="root", radius=9, arc=120, tilt=-64, spin=1, width=0.6, dur=0.2, color="main",
                 delay=0.03)]),
        K(0.16, S(lt=(8, 30, -4), lt_p=(0, -0.08, 0), ut=(6, 16, -3), head=(-6, -16, 0), L=(-0.2, 0.8, -0.45, 0.6),
                  lw=(30, 0, 0), R=(0.5, -0.65, 0.3, 0.85), feet=one_leg("R", 1.0), legs=knee_lift("L", 85, -95)),
          hold=0.1),
    ], notes="Weight sinks back, then up onto one leg with the knee high as the left forearm hooks up like a crook."),
    # 3. upright and stiff as a statue, a full turn to the left with the right arm out in a backhand
    Clip([
        K(0.11, S(lt=(2, -35, 0), lt_p=(0, -0.3, 0), ut=(4, -20, 0), R=(-0.4, 0.1, -0.6, 0.6),
                  L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.7))),
        K(0.28, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), R=(1, 0.2, 0.1, 0.95), rw=(0, 0, 40),
                  L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.7)), spin=360, hit=(-0.15, 0.04),
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=11, arc=330, tilt=10, spin=1, width=1.2, dur=0.3, color="accent",
                 particles=True, delay=-0.25)]),
        K(0.1, S(lt=(0, 25, 0), lt_p=(0, -0.35, 0), ut=(4, 10, 0), R=(0.7, 0.25, 0.55, 0.95),
                 L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.75)), hitstop=0.05,
          fx=[FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.4, color="second", motif="feather")]),
        K(0.15, S(lt=(0, 20, 0), lt_p=(0, -0.3, 0), ut=(4, 8, 0), R=(0.6, 0.0, 0.5, 0.9),
                  L=(-0.3, -0.85, 0.1, 0.9), feet=stand(0.75)), hold=0.06),
    ], notes="An upright, statue-stiff spinning backhand."),
    # 4. the gavel: up on the toes with a fist raised over an open palm, then down onto one knee hammering it shut
    Clip([
        K(0.15, S(lt=(10, 15, 0), lt_p=(0, 0.0, 0), ut=(12, 8, 0), head=(-10, 0, 0), R=(0.25, 1, 0.15, 0.95),
                  L=(-0.05, -0.1, -0.8, 0.6), lw=(0, 0, -80), feet=tiptoe(0.6)), hold=0.05, tremble=1.2),
        K(0.09, S(lt=(-20, 5, 0), lt_p=(0, -0.95, 0), ut=(-10, 4, 0), head=(14, 0, 0), R=(0.0, -0.3, -0.75, 0.6),
                  L=(-0.05, -0.35, -0.75, 0.6), lw=(0, 0, -80), feet=kneel("R")),
          ease="in", snap=0.15, hitstop=0.14, hit=True,
          fx=[FX("pillar", anchor="front", dist=6, radius=4, height=40, dur=0.6, sky=True, color="second"),
              FX("ring", anchor="front", dist=6, radius=6, dur=0.5, width=1.4, count=2, color="main"),
              FX("burst", anchor="front", dist=6, size=1.8, count=18, dur=0.6, color="second", motif="glyph"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.2, S(lt=(-14, 5, 0), lt_p=(0, -0.92, 0), ut=(-6, 4, 0), head=(10, 0, 0), R=(0.0, -0.25, -0.72, 0.58),
                 L=(-0.05, -0.3, -0.72, 0.58), lw=(0, 0, -80), feet=kneel("R")), hold=0.24),
    ], notes="Up on the toes, fist raised over an open palm, dropped onto one knee hammering it like a gavel; a "
             "pillar of gold falls ahead; 0.35 s stagger."),
]

# =========================================================================================== Z: Feather of Truth
Z = Move(
    tap=Clip([
        # he draws the gold feather from behind his ear, the other palm open like a scale pan
        K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 10, 0), head=(-4, 0, 0), R=(0.25, 0.75, 0.35, 0.5),
                  L=(-0.35, -0.1, -0.7, 0.6), lw=(0, 0, -70), feet=stand(0.65)), ease="inout", hold=0.15,
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.5, color="second", motif="feather")]),
        # side-on like a figure on a temple wall: the left arm sights the target, the feather cocked by his ear
        K(0.25, S(lt=(0, -75, 0), lt_p=(0, -0.35, 0), ut=(2, -10, 0), head=(0, 25, 0),
                  R=turned(-85, (0.3, 0.45, 0.3, 0.55)), L=(-0.05, 0.12, -1, 0.97), feet=wide(1.0, 0.5)),
          ease="inout", label="gather", hold=0.3, tremble=1.0,
          fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.5, color="second")]),
        # the flick: the hand snaps forward past the sighting arm and the feather spins away like a dart
        K(0.08, S(lt=(-14, -30, 0), lt_p=(0, -0.5, 0), ut=(-6, 10, 0), head=(8, 0, 0), R=(0.05, 0.12, -1, 0.97),
                  L=(-0.6, -0.3, 0.2, 0.8), feet=wide(1.1, 0.5)),
          snap=0.22, hitstop=0.12, hit=(0.25, 0.5), mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=80, speed=160, trail=True, impact=True,
                 color="second"),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.4, color="accent", motif="feather"),
              FX("ring", anchor="front", dist=40, radius=6, dur=0.6, width=1.0, color="main", delay=0.3)]),
        K(0.16, S(lt=(-10, -26, 0), lt_p=(0, -0.45, 0), ut=(-4, 8, 0), R=(0.1, 0.0, -0.95, 0.9),
                  L=(-0.6, -0.3, 0.2, 0.8), feet=wide(1.1, 0.5)), hold=0.15),
        # he turns square and holds out his arms as the scale; it tips one way, the other, and settles
        K(0.35, BALANCE, ease="inout",
          fx=[FX("zone", anchor="front", dist=40, radius=15, dur=2.0, runes=True, color="main"),
              FX("hero", shape="emblem", species="scale", anchor="front", dist=40, size=10, strike=0.5, dur=2.0,
                 color="second", color2="main")]),
        K(0.3, tweak(BALANCE, lt=(2, 0, 10), ut=(6, 0, 6), R=(1, -0.3, -0.05, 0.92), L=(-1, 0.35, -0.05, 0.92)),
          ease="inout"),
        K(0.35, tweak(BALANCE, lt=(2, 0, -8), ut=(6, 0, -5), R=(1, 0.3, -0.05, 0.92), L=(-1, -0.25, -0.05, 0.92)),
          ease="inout"),
        K(0.3, BALANCE, ease="inout", hold=0.4, tremble=0.4,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="second", motif="feather")]),
    ], notes="Feather drawn from behind the ear, a side-on sighting, a dart flick, arms held out as a tipping scale."),
    strike=strike("line", knock="none", power=9, reach=80, width=5),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=15, dur=0.4, loop=True, runes=True, color="main"),
             FX("charge", anchor="hand_r", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Between the Gates of the Dead
X = Move(
    tap=Clip([
        # arms flung wide, palms out: the two pylons rise out of gold sand
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.9, 0.4, -0.15, 0.95),
                 rw=(-50, 0, 0), L=(-0.9, 0.4, -0.15, 0.95), lw=(-50, 0, 0), feet=wide(0.9)), ease="inout",
          hold=0.25, tremble=1.2,
          fx=[FX("hero", shape="tower", species="pylon", anchor="feet", dist=60, size=24, strike=0.4, dur=3.2,
                 color="dark", color2="second"),
              FX("pillar", anchor="feet", radius=4, height=40, dur=0.8, color="second"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=1.2, color="second", motif="dust")]),
        # palms pressed together before his chest: the way is open
        K(0.22, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(-0.12, 0.2, -0.75, 0.5),
                  L=(0.12, 0.2, -0.75, 0.5), feet=stand(0.6)), ease="inout", label="gather", hold=0.25, tremble=1.0,
          fx=[FX("charge", anchor="hands", size=2.2, dur=0.5, color="second")]),
        # the processional glide down the corridor of gold: rigid, the right hand guiding, palm down
        K(0.14, S(lt=(0, -10, 0), lt_p=(0, -0.25, 0), ut=(2, 0, 0), R=(0.15, 0.0, -1, 0.95), rw=(0, 0, 0),
                  L=(-0.25, -0.95, 0.2, 0.9), feet=lunge("L", 1.2, w=0.3)), label="release",
          mark=["VFX_Dash", "IFrameStart"], hit=(0.0, 0.5),
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=6, color="second"),
              FX("beam", anchor="front", length=60, width=4.0, dur=0.6, color="second")]),
        K(0.4, S(lt=(-2, -10, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), R=(0.15, -0.05, -1, 0.95),
                 L=(-0.25, -0.95, 0.2, 0.9), feet=lunge("L", 1.3, w=0.3)), ease="linear", mark="IFrameEnd"),
        # at the far gate he throws his palm to the sky: everyone on the path is flung up
        K(0.12, S(lt=(10, 20, 0), lt_p=(0, 0.05, 0), ut=(12, 10, 0), head=(-14, 0, 0), R=(0.15, 1, -0.2, 0.97),
                  rw=(-30, 0, 0), L=(-0.5, -0.6, 0.3, 0.8), feet=tiptoe(0.6)),
          snap=0.2, hitstop=0.16, hit=True,
          fx=[FX("pillar", anchor="front", dist=-20, radius=6, height=60, dur=0.8, color="second"),
              FX("burst", anchor="front", dist=-20, size=3.4, count=30, dur=0.9, color="second", motif="dust"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # a temple-wall stride, held while the gold dust settles
        K(0.35, FRIEZE, ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=2.6, count=20, dur=1.8, color="second", motif="dust")]),
    ], notes="Arms flung wide to raise the pylons, palms pressed, a rigid processional glide, a palm to the sky, a "
             "temple-wall stride."),
    strike=strike("line", knock="up", power=10, reach=60, width=8),
    motion=dash("VFX_Dash", "IFrameEnd", 60),
    hold_fx=[FX("charge", anchor="hands", size=2.0, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="front", dist=20, width=0.8, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== C: The Forty-Two Judges
C = Move(
    tap=Clip([
        # arms crossed over the chest like a king on his coffin lid
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-6, 0, 0), **CROSSED, feet=stand(0.45)),
          ease="inout", hold=0.3,
          fx=[FX("ring", anchor="feet", radius=30, dur=1.0, width=1.6, color="second")]),
        # he opens them, palms up, and the hall rises: a slow full circle among the judges
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.75, -0.25, -0.5, 0.85),
                  rw=(0, 0, 60), L=(-0.75, -0.25, -0.5, 0.85), lw=(0, 0, -60), feet=stand(0.6)), ease="inout",
          label="gather", hold=0.15, tremble=1.0,
          fx=[FX("summon", anchor="feet", dist=0, count=5, size=6, dur=3.0, color="dark"),
              FX("hero", shape="army", species="judges", anchor="feet", dist=0, size=30, strike=0.6, dur=3.6,
                 color="dark", color2="second")]),
        K(0.9, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.85, -0.2, -0.3, 0.9),
                 rw=(0, 0, 60), L=(-0.85, -0.2, -0.3, 0.9), lw=(0, 0, -60), feet=stand(0.6)), spin=360, ease="inout",
          label="release",
          fx=[FX("zone", anchor="feet", radius=30, dur=3.0, runes=True, color="main", delay=-0.6)]),
        # the verdict: fist raised like a gavel over his open palm...
        K(0.2, S(lt=(8, 15, 0), lt_p=(0, -0.15, 0), ut=(10, 8, 0), head=(-6, 0, 0), R=(0.35, 0.95, 0.1, 0.92),
                 L=(-0.05, -0.2, -0.75, 0.55), lw=(0, 0, -80), feet=wide(0.85)), ease="inout", hold=0.12,
          tremble=1.5),
        # ...brought down on it: the gavel-drum, and bars of gold light fall
        K(0.08, S(lt=(-16, 5, 0), lt_p=(0, -0.55, 0), ut=(-8, 4, 0), head=(10, 0, 0), R=(0.0, -0.15, -0.75, 0.55),
                  L=(-0.05, -0.3, -0.75, 0.55), lw=(0, 0, -80), feet=wide(1.0)),
          ease="in", hitstop=0.2, hit=True,
          fx=[FX("pillar", anchor="feet", dist=0, radius=30, height=120, dur=0.8, sky=True, color="second"),
              FX("ring", anchor="feet", radius=30, dur=0.7, width=3.0, count=2, color="main"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # the Spared are pushed gently out with both palms
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), R=(0.45, 0.1, -0.85, 0.95), rw=(-70, 0, 0),
                 L=(-0.45, 0.1, -0.85, 0.95), lw=(-70, 0, 0), feet=lunge("L", 1.0)), ease="inout", hit=(0.0, 0.2),
          fx=[FX("ring", anchor="feet", radius=30, dur=0.9, width=1.6, color="second")]),
        K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.35, -0.75, -0.3, 0.8),
                  L=(-0.35, -0.75, -0.3, 0.8), feet=stand(0.5)), ease="inout"),
        # and the arms cross again
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-6, 0, 0), **CROSSED, feet=stand(0.45)),
          ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="dark", motif="shard")]),
    ], notes="Arms crossed, opened to raise the hall, a slow circle among the judges, a gavel fist on the palm, the "
             "Spared pushed out, arms crossed again."),
    strike=strike("circle", knock="down", power=12, radius=30),
    hold_fx=[FX("zone", anchor="feet", radius=14, dur=0.4, loop=True, runes=True, color="main"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== V: Jaws of the Devourer
V = Move(
    tap=Clip([
        # down on all fours like the beast in the pit, gold cracks spreading
        K(0.3, S(lt=(-50, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.3, -0.85, -0.45, 0.95),
                 L=(-0.3, -0.85, -0.45, 0.95), feet=squat(1.15)), ease="in", label="gather", hold=0.5, tremble=1.6,
          fx=[FX("cracks", anchor="front", dist=40, radius=25, dur=1.4, color="second"),
              FX("zone", anchor="front", dist=40, radius=25, dur=1.6, color="dark")]),
        # he rears up with his arms opened top and bottom like jaws
        K(0.3, S(lt=(14, 0, 0), lt_p=(0, -0.1, 0), ut=(16, 0, 0), head=(-14, 0, 0), R=(0.1, 1, -0.3, 0.97),
                 rw=(50, 0, 0), L=(-0.1, -0.75, -0.6, 0.95), lw=(-50, 0, 0), feet=lunge("L", 0.9)), ease="out",
          label="release", hold=0.15, tremble=1.8,
          fx=[FX("hero", shape="beast", species="lion", anchor="feet", dist=40, size=36, strike=0.35, dur=2.8,
                 color="main", color2="second"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=0.8, color="main", motif="ember")]),
        # SNAP: the jaws close, his whole body thrown into it
        K(0.08, S(lt=(-30, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.08, 0.1, -1, 0.97),
                  rw=(50, 0, 0), L=(-0.08, -0.05, -1, 0.97), lw=(-50, 0, 0), feet=lunge("L", 1.6)),
          ease="in", hitstop=0.22, hit=True,
          fx=[FX("burst", anchor="front", dist=40, size=6.0, count=44, dur=1.0, color="second", motif="ember"),
              FX("ring", anchor="front", dist=40, radius=25, dur=0.8, width=3.0, count=2, color="main"),
              FX("debris", anchor="front", dist=40, count=20, size=2.2, dur=1.4),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.8, dur=0.45)]),
        # it holds on and worries the catch, side to side
        K(0.16, S(lt=(-26, 18, 0), lt_p=(0, -0.7, 0), ut=(-10, 12, 0), head=(12, 0, 0), R=(-0.15, 0.1, -1, 0.97),
                  rw=(50, 0, 0), L=(-0.3, -0.05, -0.95, 0.97), lw=(-50, 0, 0), feet=lunge("L", 1.6)),
          hit=(0.0, 0.1), tremble=1.5, hold=0.1),
        K(0.16, S(lt=(-26, -18, 0), lt_p=(0, -0.7, 0), ut=(-10, -12, 0), head=(12, 0, 0), R=(0.3, 0.1, -0.95, 0.97),
                  rw=(50, 0, 0), L=(0.15, -0.05, -1, 0.97), lw=(-50, 0, 0), feet=lunge("L", 1.6)),
          hit=(0.0, 0.1), tremble=1.5, hold=0.1),
        K(0.16, S(lt=(-28, 10, 0), lt_p=(0, -0.72, 0), ut=(-10, 8, 0), head=(12, 0, 0), R=(0.0, 0.1, -1, 0.97),
                  rw=(50, 0, 0), L=(-0.15, -0.05, -1, 0.97), lw=(-50, 0, 0), feet=lunge("L", 1.6)),
          tremble=2.0, hold=0.2),
        # and flings it open: arms thrown apart, a step back
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.85, 0.45, -0.1, 0.95),
                  L=(-0.85, -0.3, -0.1, 0.95), feet=lunge("L", 1.0)), snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.0, color="second", motif="spark"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.55, -0.6, -0.1, 0.85),
                  L=(-0.55, -0.6, -0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=1.6, color="main", motif="ember")]),
    ], notes="On all fours like the beast, rearing with arms opened as jaws, the snap, worrying the catch, flung open."),
    strike=strike("circle", knock="down", power=14, radius=25, centre=40),
    hold_fx=[FX("cracks", anchor="front", dist=30, radius=14, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Hall of Two Truths
F = Move(
    tap=Clip([
        # kneeling on his heels, head bowed, hands on his thighs: the sky turns dusk-gold
        K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.95, 0), head=(-22, 0, 0), R=(0.3, -0.6, -0.55, 0.6),
                 L=(-0.3, -0.6, -0.55, 0.6), feet=kneel("R"), legs=SEIZA), ease="inout", hold=0.5,
          mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.5, dur=9.0),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="second"),
              FX("field", anchor="feet", radius=120, dur=6.0, color="second")]),
        # he rises into the balance: his arms are the beam
        K(0.8, BALANCE, ease="inout", hold=0.2,
          fx=[FX("zone", anchor="feet", radius=40, dur=4.0, runes=True, color="main")]),
        # it tips: once...
        K(0.4, tweak(BALANCE, lt=(2, 0, 12), ut=(6, 0, 8), R=(1, -0.4, -0.05, 0.92), L=(-1, 0.45, -0.05, 0.92)),
          ease="inout", hit=(0.2, 0.4),
          fx=[FX("pillar", anchor="front", dist=30, radius=6, height=120, dur=0.8, sky=True, color="second",
                 delay=0.2)]),
        # ...twice
        K(0.45, tweak(BALANCE, lt=(2, 0, -12), ut=(6, 0, -8), R=(1, 0.45, -0.05, 0.92), L=(-1, -0.4, -0.05, 0.92)),
          ease="inout", hit=(0.2, 0.4),
          fx=[FX("pillar", anchor="front", dist=50, radius=6, height=120, dur=0.8, sky=True, color="second",
                 delay=0.2)]),
        # down into a crouch and up: he springs into the giant judge, arms thrust overhead
        K(0.3, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.35, -0.7, -0.5, 0.8),
                 L=(-0.35, -0.7, -0.5, 0.8), feet=squat(1.0)), ease="inout", label="gather", hold=0.2, tremble=2.0),
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, 1.2, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.1, 1, -0.05, 0.97),
                  L=(-0.1, 1, -0.05, 0.97), feet=air(0.3, 0.3), legs=DIVE_AIR, air=True), snap=0.15, hitstop=0.18,
          mark=["ModelSwap", "VFX_Form"], label="release",
          fx=[FX("hero", shape="giant", species="avatar", anchor="feet", dist=0, size=40, strike=0.2, dur=5.0,
                 color="dark", color2="second"),
              FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="second"),
              FX("shake", intensity=0.9, dur=0.6)]),
        # the giant's claw sweep: both arms swung round from his right to his left
        K(0.3, S(lt=(-10, -40, 0), lt_p=(0, -0.45, 0), ut=(-4, -25, 0), R=(0.85, 0.25, 0.4, 0.95), rw=(40, 0, 0),
                 L=(0.3, 0.2, -0.85, 0.9), lw=(40, 0, 0), feet=wide(1.2)), ease="in", mark="Land"),
        K(0.14, S(lt=(-18, 45, 0), lt_p=(0, -0.65, 0), ut=(-8, 25, 0), R=(-0.75, 0.0, -0.6, 0.97), rw=(40, 0, 0),
                  L=(-0.9, 0.05, 0.35, 0.95), lw=(40, 0, 0), feet=wide(1.25)), snap=0.15, hitstop=0.2, hit=True,
          fx=[FX("slash", anchor="root", radius=25, arc=220, tilt=6, spin=1, width=4.0, dur=0.5, color="second",
                 particles=True),
              FX("slash", anchor="root", radius=23, arc=220, tilt=10, spin=1, width=2.0, dur=0.5, color="main",
                 delay=0.05),
              FX("shake", intensity=0.8, dur=0.4)]),
        # and the two-fisted verdict from overhead
        K(0.25, S(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.2, 0.95, 0.2, 0.9),
                  L=(-0.2, 0.95, 0.2, 0.9), feet=wide(1.1)), ease="inout", hold=0.1, tremble=1.5),
        K(0.1, S(lt=(-40, 0, 0), lt_p=(0, -0.85, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.15, -0.6, -0.75, 0.97),
                 L=(-0.15, -0.6, -0.75, 0.97), feet=wide(1.3)), ease="in", hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd"],
          fx=[FX("pillar", anchor="front", dist=25, radius=14, height=160, dur=1.0, sky=True, color="second"),
              FX("ring", anchor="front", dist=25, radius=40, dur=1.0, width=5.0, count=4, color="main"),
              FX("cracks", anchor="front", dist=25, radius=40, dur=2.4, color="second"),
              FX("burst", anchor="front", dist=25, size=8.0, count=50, dur=1.2, color="second", motif="spark"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # he straightens into the level scale and holds
        K(0.6, BALANCE, ease="inout", hold=0.9, tremble=0.4,
          fx=[FX("aura", anchor="root", size=2.4, dur=3.0, color="dark"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="feather")]),
    ], notes="Kneel under a dusk-gold sky, rise into the balance of his arms, tip it twice, spring into the giant "
             "judge, a huge claw sweep, a two-fisted verdict, the level scale."),
    strike=strike("circle", knock="down", power=16, at="VFX_Ultimate", radius=40, centre=25),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== Awakening: Guardian of the Scales
AWAKEN = Clip([
    # on one knee, a heart cupped in both hands before his chest, head bowed
    K(0.6, S(lt=(-8, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(-24, 0, 0), R=(-0.1, -0.1, -0.7, 0.48),
             rw=(0, 0, 60), L=(0.1, -0.1, -0.7, 0.48), lw=(0, 0, -60), feet=kneel("R")), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.45, dur=8.0),
          FX("charge", anchor="hands", size=1.8, dur=1.2, color="main")]),
    # he rises and sets the heart on one pan and the feather on the other: the arms become the beam
    K(0.8, BALANCE, ease="inout", hold=0.3,
      fx=[FX("burst", anchor="hand_r", size=1.4, count=10, dur=1.4, color="main", motif="spark"),
          FX("burst", anchor="hand_l", size=1.4, count=10, dur=1.4, color="second", motif="feather")]),
    # the plumb line wavers, and settles
    K(0.5, tweak(BALANCE, lt=(2, 0, 14), ut=(6, 0, 8), head=(6, -35, 0), R=(1, -0.42, -0.05, 0.92),
                 L=(-1, 0.45, -0.05, 0.92), feet=tiptoe(0.55)), ease="inout", hold=0.15,
      fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.8, color="main", motif="spark")]),
    K(0.5, tweak(BALANCE, lt=(2, 0, -12), ut=(6, 0, -7), head=(6, 35, 0), R=(1, 0.4, -0.05, 0.92),
                 L=(-1, -0.38, -0.05, 0.92), feet=tiptoe(0.55)), ease="inout", hold=0.15,
      fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.8, color="second", motif="feather")]),
    K(0.4, BALANCE, ease="inout", hold=0.5, tremble=0.5, mark="VFX_Windup"),
    # the change: his arms swing up into the ka, the jackal head of lapis and gold
    K(0.16, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.7, 0.72, -0.05, 0.72),
              rw=(-40, 0, 0), L=(-0.7, 0.72, -0.05, 0.72), lw=(-40, 0, 0), feet=tiptoe(0.55)),
      snap=0.15, hitstop=0.22, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="scale", anchor="feet", dist=0, size=24, strike=0.15, dur=4.5,
             color="second", color2="main"),
          FX("pillar", anchor="feet", radius=7, height=150, dur=1.0, color="second"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="second", motif="feather"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.2, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.7, 0.72, -0.05, 0.72),
             rw=(-40, 0, 0), L=(-0.7, 0.72, -0.05, 0.72), lw=(-40, 0, 0), feet=stand(0.6)), hold=0.7, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="dark")]),
    # the scribe's reed: he writes the verdict on his open left palm
    K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(0.05, 0.0, -0.7, 0.55), rw=(30, 0, 0), feet=stand(0.6)), ease="inout"),
    K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(-0.12, -0.05, -0.72, 0.52), rw=(30, 0, 0), feet=stand(0.6)),
      fx=[FX("burst", anchor="hand_l", size=0.8, count=6, dur=0.5, color="second", motif="glyph")]),
    K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(0.02, -0.1, -0.72, 0.52), rw=(30, 0, 0), feet=stand(0.6))),
    K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, -0.1, -0.75, 0.55),
              lw=(0, 0, -80), R=(-0.1, -0.1, -0.72, 0.52), rw=(30, 0, 0), feet=stand(0.6)),
      fx=[FX("burst", anchor="hand_l", size=0.8, count=6, dur=0.5, color="second", motif="glyph")]),
    # into the temple-wall stride, the verdict kept
    K(0.5, FRIEZE, ease="inout", hold=0.9,
      fx=[FX("ring", anchor="feet", radius=16, dur=0.8, width=1.6, color="second")]),
], notes="Kneel with a heart cupped, set heart and feather on the beam of his arms, wait for the plumb line, the ka, "
         "write the verdict on his palm, a temple-wall stride.")

KIT = Kit("The Weigher of Hearts", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
