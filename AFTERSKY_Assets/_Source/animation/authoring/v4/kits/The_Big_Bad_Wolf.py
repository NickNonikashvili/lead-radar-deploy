"""The Big Bad Wolf (Fable, Form kit, bare claws): Huff, Puff, Blow It Down.

Every clip is acted out from the two tales (the three little pigs, Red Riding Hood):
  M1   three raking claw swipes (high diagonal, a shin-level sweep onto three limbs, a two-claw downward rake from a
       hop) and the snapping lunge: both arms open like jaws and close 6 studs ahead.
  Z    I'll Huff: a sniff, the chest swells (arms flung wide, trembling), one roaring blow with the arms thrown back,
       the gust held, then he wipes his muzzle with a hand on his hip.
  X    Down the Chimney: down on all fours, a spring 4 studs up into a back flip, a pencil-straight drop down the
       chimney, a two-handed pin, then he hops out of the boiling pot shaking a scalded paw and blowing on it.
  C    Little Pig, Let Me Come In: knocks twice, cups his hands to call, a tiptoe inhale, then three puffs in a sumo
       crouch, hands on knees, the third a lunging hurricane; he dusts off his hands.
  V    All the Better to Eat You With: a sweet grandmother with hands clasped, the nightcap ripped off, a growl with
       the arm-jaws wide open, a flying dive that snaps them shut, a belly pat, a spit, a wipe of the mouth.
  F    Then I'll Blow Your House In: on all fours, the howl, a leap into the Great Wolf, then three breaths that grow
       (Straw from a crouch, Sticks from a lunge, Bricks blown down from the air), and a prowl.
  Awaken  The Wolf Who Blew Down Brick: curled asleep, a sniff, the brick house rises and he strains both palms against
       it, steps back for the deepest fists-down inhale, the house finally falls, he leaps onto the rubble and howls
       with both claws raised in ember-bright fur, lands prowling.
"""
from powers_v4_lib import *  # noqa: F401,F403


def claws(tilt, spin, r=9.0, color="main", dur=0.2, delay=0.0):
    """Three thin parallel crescents: a raking claw mark."""
    return [FX("slash", anchor="root", radius=r - 1.0 + i, arc=130, tilt=tilt, spin=spin, width=0.45, dur=dur,
               color=color, particles=(i == 1), delay=delay + 0.02 * i) for i in range(3)]


PROWL = S(lt=(-18, 8, 0), lt_p=(0, -0.55, 0), ut=(-12, 4, 0), head=(14, -4, 0),
          R=(0.45, -0.3, -0.75, 0.82), rw=(30, 0, 0), L=(-0.45, -0.4, -0.65, 0.8), lw=(30, 0, 0),
          feet=lunge("L", 1.1))

# =========================================================================================== M1: claws and jaws
M1 = [
    # 1. the right claw rakes from high right down to low left on a long step
    Clip([
        K(0.14, S(lt=(4, -22, 0), lt_p=(0, -0.45, 0), ut=(10, -28, 0), R=(0.6, 0.9, 0.3, 0.95), rw=(30, 0, 0),
                  L=(-0.5, -0.3, -0.6, 0.6), feet=lunge("L", 1.3))),
        K(0.08, S(lt=(-24, 22, 0), lt_p=(0, -0.65, 0), ut=(-14, 26, 0), head=(12, 0, 0), R=(-0.55, -0.7, -0.5, 1.0),
                  rw=(40, 0, 0), L=(-0.6, -0.3, 0.4, 0.7), feet=lunge("L", 1.45)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=claws(58, -1) + [FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="second",
                                  motif="rock")]),
        K(0.16, S(lt=(-16, 22, 0), lt_p=(0, -0.6, 0), ut=(-8, 16, 0), R=(-0.4, -0.8, -0.4, 0.92), rw=(30, 0, 0),
                  L=(-0.55, -0.35, 0.3, 0.7), feet=lunge("L", 1.4)), hold=0.08),
    ], notes="High right-to-low left claw rake on a long step."),
    # 2. dropping onto three limbs, the left claw sweeps the shins flat across
    Clip([
        K(0.12, S(lt=(-10, 24, 0), lt_p=(0, -0.6, 0), ut=(-6, 30, 0), L=(0.45, -0.1, -0.6, 0.7), lw=(30, 0, 0),
                  R=(0.5, -0.5, -0.4, 0.7), feet=lunge("R", 1.0))),
        K(0.08, S(lt=(-34, -20, 0), lt_p=(0, -0.8, 0), ut=(-12, -28, 0), head=(25, 0, 0), L=(-0.9, -0.7, -0.3, 1.0),
                  lw=(40, 0, 0), R=(0.3, -0.9, -0.4, 0.95), feet=lunge("R", 1.3)),
          snap=0.12, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=claws(6, 1, r=8) + [FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.4, color="second",
                                     motif="dust")]),
        K(0.16, S(lt=(-28, -18, 0), lt_p=(0, -0.72, 0), ut=(-8, -22, 0), head=(20, 0, 0), L=(-0.85, -0.6, 0.1, 0.95),
                  R=(0.3, -0.85, -0.45, 0.9), feet=lunge("R", 1.25)), hold=0.08),
    ], notes="Onto three limbs: a shin-level sweep with the left claw."),
    # 3. a hop with both claws high behind the ears, both raked straight down on landing
    Clip([
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.9, 0), ut=(12, 0, 0), head=(-4, 0, 0), R=(0.4, 1, 0.3, 1),
                  L=(-0.4, 1, 0.3, 1), rw=(30, 0, 0), lw=(30, 0, 0), feet=air(0.5, 0.6), air=True)),
        K(0.09, S(lt=(-30, 0, 0), lt_p=(0, -0.75, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.3, -0.6, -0.75, 1),
                  L=(-0.3, -0.6, -0.75, 1), rw=(40, 0, 0), lw=(40, 0, 0), feet=squat(0.95)),
          ease="in", snap=0.15, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=claws(84, -1, r=8) + claws(-84, 1, r=8) +
          [FX("burst", anchor="front", dist=3, size=1.2, count=12, dur=0.4, color="second", motif="rock")]),
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.35, -0.75, -0.55, 0.95),
                  L=(-0.35, -0.75, -0.55, 0.95), feet=squat(0.95)), hold=0.1),
    ], notes="Hop, both claws high, raked straight down together on landing."),
    # 4. the snapping lunge: arms open like jaws (upper and lower), then snapped shut 6 studs ahead
    Clip([
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.6, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.2, 0.8, -0.5, 0.9),
                  rw=(-30, 0, 0), L=(-0.2, -0.75, -0.5, 0.9), lw=(30, 0, 0), feet=lunge("L", 0.9)),
          hold=0.06, tremble=1.5),
        K(0.09, S(lt=(-42, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.08, 0.05, -1, 1),
                  L=(-0.08, -0.1, -1, 1), feet=lunge("L", 1.8)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("trail", anchor="root", dur=0.25, width=2.2, afterimages=3, color="second"),
              FX("burst", anchor="front", dist=6, size=2.0, count=18, dur=0.45, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=6, radius=6, dur=0.4, width=1.2, color="main"),
              FX("shake", intensity=0.35, dur=0.22)]),
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(16, 0, 0), R=(0.25, -0.2, -0.85, 0.85),
                 L=(-0.25, -0.3, -0.8, 0.85), feet=lunge("L", 1.6)), hold=0.25),
    ], notes="Arms open like jaws, then a flat 6-stud lunge that snaps them shut; 0.45 s stagger."),
]

# =========================================================================================== Z: I'll Huff
Z = Move(
    tap=Clip([
        # the sniff: low and wide, nose down
        K(0.3, S(lt=(-20, 10, 0), lt_p=(0, -0.5, 0), ut=(-10, 8, 0), head=(16, -15, 0), R=(0.45, -0.5, -0.5, 0.7),
                 L=(-0.45, -0.5, -0.5, 0.7), feet=wide(0.9)), ease="inout", hold=0.15),
        # the chest swells: arched back, arms flung wide, breath streaming in
        K(0.45, S(lt=(14, 0, 0), lt_p=(0, -0.15, 0), ut=(22, 0, 0), head=(10, 0, 0), R=(0.85, 0.35, 0.35, 0.95),
                  L=(-0.85, 0.35, 0.35, 0.95), feet=wide(0.85)), ease="inout", label="gather", hold=0.5, tremble=2.2,
          fx=[FX("charge", anchor="head", size=4.0, dur=0.95, color="main"),
              FX("ring", anchor="feet", radius=10, dur=0.8, width=1.0, color="second"),
              FX("burst", anchor="front", dist=14, size=2.0, count=20, dur=0.9, color="second", motif="feather")]),
        # the blow: everything forward, the arms thrown back
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 0, 0), head=(22, 0, 0), R=(0.55, -0.25, 0.8, 0.95),
                 L=(-0.55, -0.25, 0.8, 0.95), feet=lunge("L", 1.6)), snap=0.22, hitstop=0.16, hit=True,
          label="release",
          fx=[FX("cone", anchor="head", length=30, angle=58, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=8, size=3.0, count=30, dur=0.9, color="main", motif="feather"),
              FX("burst", anchor="front", dist=16, size=2.6, count=22, dur=0.9, color="second", motif="rock"),
              FX("flash", intensity=0.22, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the gust held, sliding back on the recoil
        K(0.15, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0.35), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.6, -0.1, 0.75, 0.95),
                  L=(-0.6, -0.1, 0.75, 0.95), feet=lunge("L", 1.5)), hold=0.35, tremble=2.6,
          fx=[FX("cone", anchor="head", length=32, angle=64, dur=0.5, color="second"),
              FX("ring", anchor="front", dist=16, radius=12, dur=0.6, width=1.4, color="main")]),
        # he wipes his muzzle with the back of a paw, the other on his hip, while the straw comes down
        K(0.28, S(lt=(2, -15, 0), lt_p=(0, -0.3, 0), ut=(4, -10, 0), head=(0, 10, 0), R=(-0.6, 0.55, -0.5, 0.55),
                  L=(-0.55, -0.45, 0.05, 0.55), feet=stand(0.8)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="root", size=3.0, count=18, dur=1.6, color="second", motif="feather")]),
    ], notes="Sniff, chest swells with arms wide, one roaring blow with the arms thrown back, held; wipes his muzzle."),
    strike=strike("cone", knock="back", power=12, reach=30, angle=60),
    hold_fx=[FX("charge", anchor="head", size=3.2, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=9, dur=0.4, width=0.8, loop=True, color="second"),
             FX("burst", anchor="front", dist=14, size=1.6, count=8, dur=0.4, loop=True, color="second",
                motif="feather")],
)

# =========================================================================================== X: Down the Chimney
X = Move(
    tap=Clip([
        # down on all fours, coiled; a soot ring marks the victim
        K(0.25, S(lt=(-50, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(35, 0, 0), R=(0.25, -0.85, -0.45, 1),
                  L=(-0.25, -0.85, -0.45, 1), feet=squat(0.9)), ease="inout", label="gather", hold=0.25,
          tremble=1.8,
          fx=[FX("charge", anchor="feet", size=3.0, dur=0.5, color="main"),
              FX("ring", anchor="front", dist=40, radius=6, dur=0.6, width=1.0, color="dark")]),
        # the spring: straight up out of sight in a puff of soot
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.15, 1, 0.05, 1),
                  L=(-0.15, 1, 0.05, 1), feet=air(0.3, 0.2), air=True), snap=0.1, label="release",
          mark=["VFX_Jump", "IFrameStart"],
          fx=[FX("burst", anchor="feet", size=3.2, count=26, dur=0.8, color="main", motif="smoke"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.4, color="second"),
              FX("trail", anchor="root", dur=0.5, width=2.0, afterimages=3, color="main")]),
        # a back flip at the top of the bound, then a forward tumble over the chimney pot
        K(0.38, S(lt=(-10, 0, 0), lt_p=(0, 4.0, 0), R=(0.3, 0.2, -0.6, 0.6), L=(-0.3, 0.2, -0.6, 0.6),
                  feet=air(0.4, 0.9), air=True), flip=360),
        K(0.34, S(lt=(-4, 0, 0), lt_p=(0, 3.8, 0), R=(0.35, 0.1, -0.5, 0.6), L=(-0.35, 0.1, -0.5, 0.6),
                  feet=air(0.4, 0.9), air=True), flip=-360),
        # pencil-straight over the chimney: arms up, legs together
        K(0.12, S(lt=(0, 0, 0), lt_p=(0, 3.9, 0), R=(0.08, 1, 0, 1), L=(-0.08, 1, 0, 1), feet=air(0.12, 0.0),
                  air=True), hold=0.1),
        # the plunge in a thin column of sparks
        K(0.22, S(lt=(-6, 0, 0), lt_p=(0, 1.2, 0), R=(0.1, 1, 0.1, 1), L=(-0.1, 1, 0.1, 1), feet=air(0.15, 0.05),
                  air=True), ease="in",
          fx=[FX("pillar", anchor="feet", radius=3, height=70, dur=0.6, color="accent", sky=True, delay=-0.18),
              FX("burst", anchor="root", size=1.6, count=16, dur=0.5, color="accent", motif="spark")]),
        # the pin: both paws slammed down onto the target
        K(0.07, S(lt=(-34, 0, 0), lt_p=(0, -0.8, 0), ut=(-14, 0, 0), head=(20, 0, 0), R=(0.2, -0.75, -0.65, 1),
                  L=(-0.2, -0.75, -0.65, 1), feet=squat(1.1)), ease="in", hitstop=0.2, hit=True,
          mark=["Impact", "IFrameEnd", "Land"],
          fx=[FX("ring", anchor="feet", radius=14, dur=0.6, width=3.0, count=2, color="main"),
              FX("cracks", anchor="front", dist=3, radius=12, dur=1.4, color="second"),
              FX("debris", anchor="front", dist=3, count=14, size=1.6, dur=1.2),
              FX("burst", anchor="front", dist=2, size=3.0, count=28, dur=0.7, color="accent", motif="spark"),
              FX("burst", anchor="root", size=3.4, count=20, dur=1.2, color="main", motif="smoke"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.1, S(lt=(-38, 0, 0), lt_p=(0, -0.8, 0), ut=(-16, 0, 0), head=(22, 0, 0), R=(0.22, -0.8, -0.6, 1),
                 L=(-0.22, -0.8, -0.6, 1), feet=squat(1.1)), hold=0.3, tremble=1.2),
        # hot! he hops out of the pot shaking a scalded paw in the steam
        K(0.18, S(lt=(6, -20, 0), lt_p=(0, 0.6, 0), ut=(10, -10, 0), head=(-4, 12, 0), R=(0.6, 0.45, -0.35, 0.75),
                  rw=(-35, 0, 0), L=(-0.5, -0.2, -0.4, 0.6), feet=air(0.5, 0.7), air=True), snap=0.1,
          fx=[FX("burst", anchor="front", dist=2, size=4.0, count=30, dur=1.6, color="second", motif="smoke")]),
        K(0.1, S(lt=(4, -24, 0), lt_p=(0, 0.3, 0), ut=(8, -12, 0), head=(-4, 12, 0), R=(0.75, 0.3, -0.25, 0.75),
                 rw=(35, 0, 0), L=(-0.5, -0.2, -0.4, 0.6), feet=air(0.5, 0.4), air=True)),
        K(0.2, S(lt=(-6, -12, 0), lt_p=(0, -0.35, 0), ut=(-4, -8, 0), head=(-6, 10, 0), R=(-0.55, 0.55, -0.55, 0.5),
                 rw=(10, 0, 0), L=(-0.55, -0.45, 0.05, 0.55), feet=stand(0.8)), ease="in", mark="Land", hold=0.4),
    ], notes="All fours, a spring up into a back flip, a pencil drop down the chimney, the pin, a scalded hop."),
    strike=strike("circle", knock="down", power=8, radius=10),
    motion=leap("VFX_Jump", "Impact", 40, 16),
    hold_fx=[FX("ring", anchor="front", dist=40, radius=6, dur=0.4, width=1.0, loop=True, color="dark"),
             FX("charge", anchor="feet", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Let Me Come In
C = Move(
    tap=Clip([
        # knock, knock on the door
        K(0.18, S(lt=(-4, -10, 0), lt_p=(0, -0.2, 0), ut=(-4, -12, 0), R=(0.15, 0.25, -0.95, 0.85), rw=(20, 0, 0),
                  L=(-0.4, -0.5, -0.3, 0.55), feet=stand(0.7)), snap=0.1,
          fx=[FX("burst", anchor="front", dist=3, size=0.8, count=6, dur=0.3, color="second", motif="dust")]),
        K(0.09, S(lt=(-2, -8, 0), lt_p=(0, -0.2, 0), ut=(-2, -10, 0), R=(0.3, 0.35, -0.6, 0.55), rw=(20, 0, 0),
                  L=(-0.4, -0.5, -0.3, 0.55), feet=stand(0.7))),
        K(0.08, S(lt=(-4, -10, 0), lt_p=(0, -0.2, 0), ut=(-4, -12, 0), R=(0.15, 0.25, -0.95, 0.85), rw=(20, 0, 0),
                  L=(-0.4, -0.5, -0.3, 0.55), feet=stand(0.7)), snap=0.1,
          fx=[FX("burst", anchor="front", dist=3, size=0.8, count=6, dur=0.3, color="second", motif="dust")]),
        # "little pig, little pig!": hands cupped round the muzzle
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(-0.6, 0.6, -0.5, 0.55),
                 L=(0.6, 0.6, -0.5, 0.55), feet=stand(0.75)), hold=0.2,
          fx=[FX("ring", anchor="head", radius=6, dur=0.5, width=0.6, air=True, color="main")]),
        # refused: the inhale on tiptoe, arms up in a V
        K(0.38, S(lt=(16, 0, 0), lt_p=(0, 0.05, 0), ut=(20, 0, 0), head=(8, 0, 0), R=(0.55, 0.85, 0.1, 1),
                  L=(-0.55, 0.85, 0.1, 1), feet=tiptoe(0.7)), ease="inout", label="gather", hold=0.35, tremble=2.4,
          fx=[FX("charge", anchor="head", size=5.0, dur=0.75, color="main"),
              FX("ring", anchor="feet", radius=14, dur=0.7, width=1.2, color="second"),
              FX("burst", anchor="front", dist=20, size=3.0, count=20, dur=0.9, color="second", motif="dust")]),
        # puff one: a sumo crouch, hands on knees, head thrust out
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, -0.75, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.3, -0.8, -0.5, 0.72),
                 L=(-0.3, -0.8, -0.5, 0.72), feet=wide(1.2)), snap=0.2, hitstop=0.12, hit=True, label="release",
          fx=[FX("cone", anchor="head", length=50, angle=24, dur=0.5, color="main"),
              FX("hero", shape="tornado", anchor="feet", dist=25, size=26, strike=0.5, dur=2.4, color="main",
                 color2="second"),
              FX("burst", anchor="front", dist=10, size=2.4, count=18, dur=0.7, color="main", motif="dust"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.35, -0.75, -0.4, 0.7),
                  L=(-0.35, -0.75, -0.4, 0.7), feet=wide(1.2)), ease="inout"),
        # puff two: deeper
        K(0.09, S(lt=(-32, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(28, 0, 0), R=(0.3, -0.85, -0.5, 0.72),
                  L=(-0.3, -0.85, -0.5, 0.72), feet=wide(1.25)), snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("cone", anchor="head", length=50, angle=26, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=25, size=3.0, count=24, dur=0.8, color="second", motif="rock")]),
        # the big wind-up for the third: arched back, arms cocked up and behind
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(14, 0, 0), head=(6, 0, 0), R=(0.5, 0.6, 0.5, 0.9),
                  L=(-0.5, 0.6, 0.5, 0.9), feet=wide(1.1)), ease="inout"),
        # puff three: the hurricane, lunging, arms flung back
        K(0.1, S(lt=(-40, 0, 0), lt_p=(0, -0.65, 0), ut=(-16, 0, 0), head=(30, 0, 0), R=(0.5, 0.1, 0.85, 1),
                 L=(-0.5, 0.1, 0.85, 1), feet=lunge("R", 1.7)), snap=0.25, hitstop=0.2, hit=True,
          fx=[FX("cone", anchor="head", length=55, angle=30, dur=0.7, color="main"),
              FX("debris", anchor="front", dist=20, count=20, size=2.0, dur=1.4),
              FX("burst", anchor="front", dist=30, size=5.0, count=40, dur=1.2, color="accent", motif="rock"),
              FX("ring", anchor="front", dist=25, radius=14, dur=0.7, width=2.0, color="main"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.62, 0.3), ut=(-14, 0, 0), head=(28, 0, 0), R=(0.55, 0.15, 0.8, 1),
                 L=(-0.55, 0.15, 0.8, 1), feet=lunge("R", 1.65)), hold=0.22, tremble=2.5),
        # he dusts off his paws: done
        K(0.25, S(lt=(0, 10, 0), lt_p=(0, -0.3, 0), ut=(2, 6, 0), head=(-6, 0, 0), R=(-0.25, -0.25, -0.6, 0.5),
                  L=(0.25, -0.2, -0.6, 0.5), feet=stand(0.8)), ease="inout", hold=0.1),
        K(0.1, S(lt=(0, 8, 0), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(-6, 0, 0), R=(-0.1, -0.3, -0.6, 0.5),
                 L=(0.35, -0.15, -0.55, 0.52), feet=stand(0.8)), hold=0.25,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="second", motif="dust")]),
    ], notes="Knock twice, cup and call, tiptoe inhale, three puffs (sumo, deeper, lunging hurricane), dusts off."),
    strike=strike("line", knock="back", power=15, reach=50, width=18),
    hold_fx=[FX("cone", anchor="head", length=40, angle=40, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="front", dist=20, size=2.0, count=10, dur=0.4, loop=True, color="second",
                motif="dust")],
)

# =========================================================================================== V: All the Better to Eat You With
V = Move(
    tap=Clip([
        # "grandmother": hunched small, paws clasped at the belly, head tilted sweetly
        K(0.3, S(lt=(-12, 8, 6), lt_p=(0, -0.35, 0), ut=(-18, 0, 0), head=(-6, 0, 12), R=(-0.35, -0.35, -0.55, 0.45),
                 L=(0.35, -0.35, -0.55, 0.45), feet=stand(0.45)), ease="inout", label="gather", hold=0.35,
          tremble=0.6, fx=[FX("aura", anchor="root", size=1.4, dur=0.8, color="main")]),
        # "what big teeth!": the nightcap and shawl ripped off overhead
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(16, 0, 0), head=(-8, 0, 0), R=(0.6, 0.9, 0.1, 1),
                  L=(-0.6, 0.9, 0.1, 1), feet=wide(0.9)), snap=0.2, label="release",
          fx=[FX("burst", anchor="head", size=2.0, count=14, dur=0.8, color="second", motif="dust"),
              FX("flash", intensity=0.15, dur=0.1, color="main")]),
        # the growl: arms open like enormous jaws, trembling (0.6 s telegraph)
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.2, 0.75, -0.65, 1),
                 rw=(-30, 0, 0), L=(-0.2, -0.6, -0.75, 1), lw=(30, 0, 0), feet=lunge("L", 1.2)),
          hold=0.45, tremble=2.6, mark="VFX_Lunge@+0.45",
          fx=[FX("charge", anchor="front", dist=3, size=4.0, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=8, dur=0.5, width=1.0, color="dark"),
              FX("shake", intensity=0.3, dur=0.45)]),
        # the dive: flat out in the air, the jaws snap shut 25 studs on
        K(0.1, S(lt=(-55, 0, 0), lt_p=(0, 0.9, 0), ut=(-10, 0, 0), head=(38, 0, 0), R=(0.06, 0.1, -1, 1),
                 L=(-0.06, -0.1, -1, 1), feet=air(0.4, 0.3), legs=DIVE_AIR, air=True),
          snap=0.15, hitstop=0.16, hit=True, mark="GrabStart",
          fx=[FX("hero", shape="beast", species="wolf", anchor="feet", dist=12, size=18, strike=0.1, dur=1.8,
                 color="dark", color2="main"),
              FX("trail", anchor="root", dur=0.3, width=2.4, afterimages=4, color="second"),
              FX("burst", anchor="front", dist=4, size=2.5, count=22, dur=0.5, color="main", motif="spark"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), head=(6, 0, 0), R=(0.3, -0.3, -0.4, 0.55),
                 L=(-0.3, -0.3, -0.4, 0.55), feet=wide(0.95)), ease="in", mark="Land"),
        # swallowed whole: he leans back and pats his belly
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-4, 0, 0), R=(-0.25, -0.45, -0.45, 0.5),
                  L=(0.25, -0.5, -0.45, 0.5), feet=wide(0.9)), ease="inout", hold=0.55, tremble=0.8, hit=True,
          fx=[FX("burst", anchor="root", size=2.0, count=10, dur=0.8, color="second", motif="dust")]),
        # ...and spits them out 30 studs
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 0, 0), head=(30, 0, 0), R=(0.5, -0.3, 0.7, 0.9),
                 L=(-0.5, -0.3, 0.7, 0.9), feet=lunge("R", 1.5)), snap=0.2, hitstop=0.12, mark=["Throw", "GrabEnd"],
          fx=[FX("cone", anchor="head", length=14, angle=40, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=6, size=3.0, count=30, dur=0.8, color="second", motif="spark"),
              FX("ring", anchor="front", dist=8, radius=8, dur=0.5, width=1.2, color="main")]),
        # a wipe of the mouth and a grin
        K(0.25, S(lt=(0, -12, 0), lt_p=(0, -0.3, 0), ut=(4, -8, 0), head=(4, 14, 0), R=(-0.6, 0.5, -0.5, 0.52),
                  L=(-0.5, -0.55, 0.1, 0.55), feet=stand(0.75)), ease="inout", hold=0.4),
    ], notes="Sweet grandmother, nightcap ripped off, arm-jaws growl, a flying snap, belly pat, spit, wipe."),
    strike=strike("line", knock="none", power=6, reach=25, width=8),
    motion=dash("VFX_Lunge", "GrabStart", 25),
    hold_fx=[FX("aura", anchor="root", size=1.3, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=15, dur=0.4, width=0.6, loop=True, color="dark")],
)

# =========================================================================================== F: Blow Your House In
F = Move(
    tap=Clip([
        # down on all fours under a darkening sky
        K(0.4, S(lt=(-48, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(36, 0, 0), R=(0.3, -0.85, -0.4, 1),
                 L=(-0.3, -0.85, -0.4, 1), feet=wide(1.0)), ease="inout", hold=0.3,
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("field", anchor="feet", radius=70, dur=7.0, color="dark"),
              FX("lift", anchor="feet", radius=40, count=30, dur=1.6, color="second")]),
        # the howl: rising onto the toes, chest out, head thrown back (1.2 s, everyone near flinches)
        K(0.45, S(lt=(18, 0, 0), lt_p=(0, 0.0, 0), ut=(24, 0, 0), head=(30, 0, 0), R=(0.6, -0.4, 0.55, 0.9),
                  L=(-0.6, -0.4, 0.55, 0.9), feet=tiptoe(0.8)), ease="inout", label="gather", hold=0.75,
          tremble=2.4,
          fx=[FX("ring", anchor="feet", radius=20, dur=1.2, width=1.6, count=3, color="second"),
              FX("ring", anchor="head", radius=8, dur=0.9, width=0.8, air=True, color="main"),
              FX("charge", anchor="head", size=4.0, dur=1.1, color="main"),
              FX("shake", intensity=0.5, dur=1.2)]),
        # he leaps and grows into the Great Wolf
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, 3.2, 0), ut=(8, 0, 0), R=(0.95, 0.35, -0.1, 1), L=(-0.95, 0.35, -0.1, 1),
                  legs=STAR_AIR, feet=air(0.7, 0.3), air=True), snap=0.12, hold=0.25, tremble=1.5,
          label="release", mark=["ModelSwap", "SuperArmorStart"],
          fx=[FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("hero", shape="beast", species="wolf", anchor="feet", dist=8, size=60, strike=2.6, dur=5.2,
                 color="main", color2="accent"),
              FX("pillar", anchor="feet", radius=10, height=120, dur=0.9, color="main"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="second", motif="feather"),
              FX("shake", intensity=1.0, dur=0.6)]),
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.6, -0.5, -0.4, 0.85),
                 L=(-0.6, -0.5, -0.4, 0.85), feet=wide(1.15)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=20, dur=0.6, width=3.0, color="second"),
              FX("debris", anchor="feet", count=16, size=1.8, dur=1.2)]),
        # Straw: a quick breath, then a crouched huff with the paws pulled back to the hips
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.55, 0), ut=(14, 0, 0), head=(4, 0, 0), R=(0.7, 0.1, 0.2, 0.8),
                  L=(-0.7, 0.1, 0.2, 0.8), feet=wide(1.15)), ease="inout", hold=0.08),
        K(0.08, S(lt=(-22, 14, 0), lt_p=(0, -0.75, 0), ut=(-10, 8, 0), head=(22, -10, 0), R=(0.45, -0.6, 0.35, 0.7),
                  rw=(20, 0, 0), L=(-0.45, -0.6, 0.35, 0.7), lw=(20, 0, 0), feet=wide(1.2)), snap=0.2, hitstop=0.12,
          hit=True,
          fx=[FX("cone", anchor="head", length=35, angle=50, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=15, size=3.0, count=30, dur=0.9, color="accent", motif="feather")]),
        # Sticks: arms swept up for a breath, then a lunge with them thrown back
        K(0.2, S(lt=(12, -10, 0), lt_p=(0, -0.4, 0), ut=(16, -6, 0), head=(8, 0, 0), R=(0.6, 0.75, 0.2, 0.95),
                 rw=(20, 0, 0), L=(-0.6, 0.75, 0.2, 0.95), lw=(20, 0, 0), feet=wide(1.0)), ease="inout", hold=0.08),
        K(0.09, S(lt=(-34, -14, 0), lt_p=(0, -0.65, 0), ut=(-14, -6, 0), head=(26, 10, 0), R=(0.55, -0.2, 0.8, 0.95),
                  L=(-0.55, -0.2, 0.8, 0.95), feet=lunge("L", 1.6)), snap=0.22, hitstop=0.16, hit=True,
          fx=[FX("cone", anchor="head", length=50, angle=55, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=25, size=4.0, count=36, dur=1.0, color="second", motif="rock"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # Bricks: the biggest breath of all, arms high in a V on the toes...
        K(0.3, S(lt=(20, 0, 0), lt_p=(0, 0.05, 0), ut=(22, 0, 0), head=(12, 0, 0), R=(0.5, 0.95, 0.25, 1),
                 L=(-0.5, 0.95, 0.25, 1), feet=tiptoe(0.75)), ease="inout", hold=0.35, tremble=2.8,
          fx=[FX("charge", anchor="head", size=6.0, dur=0.6, color="main"),
              FX("lift", anchor="feet", radius=50, count=34, dur=1.0, color="second")]),
        # ...a bound into the air, blowing down from above...
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, 2.0, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.55, 0.0, 0.8, 1),
                  L=(-0.55, 0.0, 0.8, 1), feet=air(0.6, 0.6), air=True), mark="VFX_Bound"),
        # ...and the gale that flattens everything, landing in a lunge
        K(0.12, S(lt=(-42, 0, 0), lt_p=(0, -0.65, 0), ut=(-16, 0, 0), head=(32, 0, 0), R=(0.5, 0.1, 0.85, 1),
                  rw=(20, 0, 0), L=(-0.5, 0.1, 0.85, 1), lw=(20, 0, 0), feet=lunge("L", 1.8)), ease="in",
          hitstop=0.32, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("cone", anchor="head", length=70, angle=60, dur=0.9, color="main"),
              FX("burst", anchor="front", dist=30, size=8.0, count=50, dur=1.2, color="accent", motif="rock"),
              FX("debris", anchor="front", dist=30, count=26, size=2.6, dur=1.8),
              FX("ring", anchor="front", dist=35, radius=30, dur=0.9, width=4.0, count=2, color="second"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-38, 0, 0), lt_p=(0, -0.62, 0.35), ut=(-14, 0, 0), head=(30, 0, 0), R=(0.55, 0.15, 0.8, 1),
                 rw=(20, 0, 0), L=(-0.55, 0.15, 0.8, 1), lw=(20, 0, 0), feet=lunge("L", 1.75)), hold=0.5,
          tremble=2.6,
          fx=[FX("cone", anchor="head", length=70, angle=64, dur=0.6, color="second")]),
        # he rises tall and thumps his chest...
        K(0.35, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-2, 0, 0), R=(-0.35, -0.05, -0.6, 0.42),
                  rw=(20, 0, 0), L=(0.35, -0.05, -0.6, 0.42), lw=(20, 0, 0), feet=wide(0.9)), ease="inout",
          hold=0.35, mark="SuperArmorEnd",
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="rock")]),
        # ...and drops back into the prowl
        K(0.4, PROWL, ease="inout", hold=0.5,
          fx=[FX("zone", anchor="front", dist=30, radius=34, dur=2.4, color="second")]),
    ], notes="All fours, the howl, a leap into the Great Wolf, Straw, Sticks, Bricks blown from the air, a prowl."),
    strike=strike("cone", knock="back", power=20, reach=70, angle=60),
    motion=hop("VFX_Bound", 4, 0.28),
    hold_fx=[FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="head", size=3.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # curled asleep on one knee, arms wrapped round
    K(0.6, S(lt=(-30, 0, 0), lt_p=(0, -0.8, 0), ut=(-20, 0, 0), head=(-20, 0, 0), R=(-0.5, -0.5, -0.55, 0.5),
             rw=(0, 0, 0), L=(0.5, -0.5, -0.55, 0.5), lw=(0, 0, 0), feet=kneel("R")), ease="inout", hold=0.7,
      fx=[FX("darken", intensity=0.45, dur=8.0), FX("aura", anchor="root", size=1.6, dur=1.6, color="dark")]),
    # a sniff: the nose comes up
    K(0.35, S(lt=(-20, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(14, 10, 0), R=(-0.4, -0.55, -0.5, 0.55),
              rw=(0, 0, 0), L=(0.4, -0.55, -0.5, 0.55), lw=(0, 0, 0), feet=kneel("R")), ease="inout", hold=0.35,
      fx=[FX("charge", anchor="head", size=1.6, dur=0.6, color="accent")]),
    # he rises as the brick house rises in front of him, and leans both palms on it: it will not move
    K(0.6, S(lt=(-12, 0, 0), lt_p=(0, -0.4, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.6, -0.45, -0.45, 0.8),
             rw=(-20, 0, 0), L=(-0.6, -0.45, -0.45, 0.8), lw=(-20, 0, 0), feet=wide(1.0)), ease="inout",
      fx=[FX("hero", shape="wall", species="wall", anchor="feet", dist=14, size=34, strike=2.75, dur=3.6,
             color="accent", color2="main"),
          FX("ring", anchor="feet", radius=16, dur=0.8, width=1.4, color="second")]),
    K(0.35, S(lt=(-26, 0, 0), lt_p=(0, -0.5, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.25, 0.15, -1, 0.95),
              rw=(-60, 0, 0), L=(-0.25, 0.15, -1, 0.95), lw=(-60, 0, 0), feet=lunge("R", 1.6)), ease="inout",
      hold=0.45, tremble=2.4, fx=[FX("shake", intensity=0.25, dur=0.45)]),
    # he steps back: the deepest inhale of his life, fists clenched at his sides, chest to the sky
    K(0.4, S(lt=(16, 0, 0), lt_p=(0, -0.15, 0), ut=(26, 0, 0), head=(18, 0, 0), R=(0.4, -0.85, 0.25, 0.9),
             rw=(20, 0, 0), L=(-0.4, -0.85, 0.25, 0.9), lw=(20, 0, 0), feet=wide(0.8)), ease="inout", hold=0.8,
      tremble=2.2,
      fx=[FX("charge", anchor="head", size=6.0, dur=1.2, color="main"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.3, color="accent")]),
    # the brick house finally falls: the change. One blow, fists driven down and back
    K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -0.7, 0), ut=(-18, 0, 0), head=(30, 0, 0), R=(0.3, -0.85, 0.4, 0.95),
              rw=(20, 0, 0), L=(-0.3, -0.85, 0.4, 0.95), lw=(20, 0, 0), feet=squat(1.15)), snap=0.2, hitstop=0.25,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("cone", anchor="head", length=40, angle=50, dur=0.8, color="main"),
          FX("burst", anchor="front", dist=12, size=6.0, count=50, dur=1.2, color="accent", motif="rock"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="second"),
          FX("shake", intensity=1.1, dur=0.7)]),
    K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.68, 0), ut=(-16, 0, 0), head=(28, 0, 0), R=(0.32, -0.85, 0.45, 0.95),
             rw=(20, 0, 0), L=(-0.32, -0.85, 0.45, 0.95), lw=(20, 0, 0), feet=squat(1.15)), hold=0.35, tremble=2.0),
    # up onto the rubble: a howl with both claws raised, fur bristling with brick dust and embers
    K(0.35, S(lt=(14, 0, 0), lt_p=(0, 2.6, 0), ut=(18, 0, 0), head=(26, 0, 0), R=(0.6, 0.85, -0.1, 1),
              rw=(30, 0, 0), L=(-0.6, 0.85, -0.1, 1), lw=(30, 0, 0), legs=STAR_AIR, feet=air(0.7, 0.4), air=True),
      hold=0.9, tremble=1.6,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="accent"),
          FX("ring", anchor="head", radius=6, dur=0.9, width=0.8, air=True, color="main"),
          FX("rays", anchor="feet", radius=26, count=7, height=150, dur=2.0, color="accent"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.4, color="accent", motif="star")]),
    # lands in the prowl, ready
    K(0.45, tweak(PROWL, lt_p=(0, -0.7, 0)), ease="in", mark="Land", hold=0.7,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="second"),
          FX("burst", anchor="root", size=2.4, count=18, dur=1.2, color="accent", motif="star")]),
], notes="Curled asleep; a sniff; palms on the brick wall; fists-down inhale; it falls; a V-armed howl; prowl.")

KIT = Kit("The Big Bad Wolf", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="v4 choreography: the wolf of the three little pigs and Red Riding Hood.")
