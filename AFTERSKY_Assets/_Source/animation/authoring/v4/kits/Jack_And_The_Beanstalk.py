"""Jack and the Beanstalk (Fable, his mother's hatchet in the right hand): steal from the giant, climb out of reach.

v5: every hit is a theft (a coin clink, +Anger toward the Giant's Fum stomp); each move's natural second phase is
its recast.
  M1   four hits: a one-handed forehand chop down his right side, a two-handed low woodcutter's chop, an overhead
       log-splitter from tiptoe, and the finisher: a skipping side-on bean-shooter flick out to 20 studs.
  Z    Right Up to the Sky: he eyes the bean, spikes it into the dirt (green shoots crackle first), rides the erupting
       stalk up, whirls and lands on the leafy crown shading his eyes | recast "Slide Down": he slides down the stalk
       and lands with a hatchet chop at its base | tail: plucks a leaf out of his hair.
  X    Bags of the Giant's Gold: hoists the sack, staggers once, swings it round, heaves it high; it CLONKS down 35
       studs off as he catches his balance | recast (on hit) "That's the Thief!": points the hatchet at the flattened
       foe and whistles up at the clouds | tail: cups an ear to the sky for the giant's 'Fee!'.
  C    Under the Copper Lid: ducks into the pot under the hatchet-lid, peeks out once and ducks back | recast "Pop
       Out": springs out with the frisbee backhand lid swat | tail: watches the lid sail away. Hold: heaves the pot
       over the nearest enemy and bangs it twice.
  V    Master! Master!: kneels to set the harp down, 'shh', tiptoes backward away from it | recast "Master!
       Master!": flicks his fingers at it and the shriek makes him clap his hands over his ears | tail: the storm
       rolls in and he points the hatchet up at it, grinning.
  F    Give Me an Axe!: the last bean held up to the sky (super armour), hurled down, the stalk erupts and blows him
       back, he shouts up for the axe as the Giant climbs down | recast "Chop It Down!": two chops, a leaping
       full-turn third chop, and braces as the cloudbank crashes | tail: victory pose.
  Awaken  Lord of the Castle in the Clouds: hand on heart, he climbs hand over hand into the sky, whirls his new
       cloud-silk cape at the top, floats down beside the castle and twirls the hatchet onto his shoulder.
  Extras  Bong (C outcome: the pot is struck); Earmuffs (V, upper body: the harp cries on its own); Hidden (passive,
       upper body: 20+ studs above a foe he hunches small, finger to his lips); Fum (signature, upper body: the
       shadow swells and he grins up at the sky).
"""
from powers_v4_lib import *  # noqa: F401,F403
from powers_v4_lib import _auto_release

SND = "jack_and_the_beanstalk/"


def snd(name, delay=0.0):
    return SFX(SND + name, delay=delay) if delay else SND + name


def opening(clip):
    """The beats before the first Cut, as a hold release: the hold versions end on stage 1's pose."""
    beats = []
    for b in clip.beats:
        if isinstance(b, (Cut, Tail)):
            break
        beats.append(b)
    beats[-1] = beats[-1].copy(hold=beats[-1].hold + 0.15)
    return _auto_release(Clip(beats, notes=clip.notes))


# Jack's loose ready stance (hatchet held low and forward in both hands)
READY = S(lt=(-6, -14, 0), lt_p=(0, -0.45, 0), ut=(-2, -6, 0), R=(0.3, -0.45, -0.75, 0.8), aim=(0.1, 0.35, -1),
          L=(0.05, -0.5, -0.7, 0.75), feet=lunge("L", 0.9))
# hatchet on his shoulder, fist on his hip
PROUD = S(lt=(6, -14, 0), lt_p=(0, -0.3, 0), ut=(10, -10, 0), head=(-6, 10, 0), R=(0.45, 0.55, 0.45, 0.55),
          aim=(0.1, 0.25, 1), one_hand=True, L=(-0.4, -0.85, 0.1, 0.85), lw=(0, 0, 0), feet=wide(0.85))
# inside the copper pot: tight squat, hatchet held flat over his head as the lid, one hand clamping it
POT = S(lt=(-32, 0, 0), lt_p=(0, -1.4, 0), ut=(-18, 0, 0), head=(-10, 0, 0), R=(-0.2, 0.6, -0.5, 0.5),
        aim=(-1, 0.1, 0), one_hand=True, L=(0.4, 0.55, -0.65, 0.7), lw=(0, 0, 0), feet=squat(0.9))

# =========================================================================================== M1: hatchet and beans
# every hit knocks loose a glint of stolen gold (the coin clink: +5 Anger)
M1 = [
    # 1. one-handed forehand chop down his right side on a skipping right-foot step, left arm flung up behind
    Clip([
        K(0.15, S(lt=(10, 26, 0), lt_p=(0, -0.2, 0), ut=(8, 14, 0), R=(0.6, 0.85, 0.35, 0.9), aim=(0.3, 0.45, 0.85),
                  one_hand=True, L=(-0.3, -0.3, -0.85, 0.8), lw=(0, 0, 0), feet=stand(0.6))),
        K(0.09, S(lt=(-28, -12, 0), lt_p=(0, -0.7, 0), ut=(-12, -10, 0), head=(10, 0, 0), R=(0.35, -0.55, -0.75, 1),
                  aim=(0.25, -0.9, -0.35), one_hand=True, L=(-0.65, 0.65, 0.3, 0.85), lw=(0, 0, 0),
                  feet=lunge("R", 1.35)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[snd("coin")],
          fx=[FX("slash", anchor="root", radius=8, arc=150, tilt=80, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=0.9, count=8, dur=0.4, color="second", motif="coin")]),
        K(0.16, S(lt=(-20, -10, 0), lt_p=(0, -0.6, 0), ut=(-8, -8, 0), head=(6, 0, 0), R=(0.35, -0.65, -0.6, 0.95),
                  aim=(0.2, -0.95, -0.25), one_hand=True, L=(-0.7, 0.0, 0.45, 0.85), lw=(0, 0, 0),
                  feet=lunge("R", 1.3)), hold=0.08),
    ], notes="One-handed forehand chop down his right side on a skipping step, left arm flung up behind."),
    # 2. the woodcutter's chop: two hands, flat and low across the knees, as if felling a tree
    Clip([
        K(0.14, S(lt=(-4, -38, 0), lt_p=(0, -0.55, 0), ut=(0, -30, 0), R=(0.9, -0.05, 0.4, 0.85), aim=(0.7, 0.1, 0.7),
                  L=(0.8, -0.1, 0.3, 0.8), feet=wide(1.05, 0.1))),
        K(0.09, S(lt=(-18, 30, 0), lt_p=(0, -0.85, 0), ut=(-6, 32, 0), R=(-0.75, -0.45, -0.55, 1),
                  aim=(-0.85, -0.3, -0.45), L=(-0.7, -0.5, -0.5, 0.95), feet=wide(1.05, -0.1)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[snd("coin")],
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=6, spin=1, width=1.4, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=10, dur=0.4, color="second", motif="coin")]),
        K(0.16, S(lt=(-12, 30, 0), lt_p=(0, -0.85, 0), ut=(-4, 22, 0), R=(-0.7, -0.55, -0.4, 0.95),
                  aim=(-0.8, -0.4, -0.3), L=(-0.65, -0.6, -0.35, 0.9), feet=wide(1.1)), hold=0.1),
    ], notes="Two-handed felling chop, flat and low from right to left, in a wide stance."),
    # 3. the log-splitter: up onto the toes with the hatchet straight up behind his head, then down into a squat
    Clip([
        K(0.16, S(lt=(16, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.05, 1, 0.25, 0.95),
                  aim=(0, 0.1, 1), L=(-0.05, 1, 0.25, 0.9), feet=tiptoe(0.6))),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -1.0, 0), ut=(-18, 0, 0), head=(16, 0, 0), R=(0.05, -0.55, -0.85, 1),
                 aim=(0, -0.95, -0.3), L=(-0.05, -0.55, -0.85, 1), feet=squat(1.0)),
          ease="in", snap=0.15, hitstop=0.07, hit=True, mark="ComboWindow@+0.1", sfx=[snd("coin")],
          fx=[FX("slash", anchor="root", radius=8, arc=140, tilt=90, spin=-1, width=1.4, dur=0.22, color="main"),
              FX("cracks", anchor="front", dist=3, radius=6, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.45, color="second", motif="coin")]),
        K(0.16, S(lt=(-28, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.05, -0.6, -0.8, 0.95),
                  aim=(0, -0.95, -0.25), L=(-0.05, -0.6, -0.8, 0.95), feet=squat(1.0)), hold=0.08),
    ], notes="Overhead log-splitter: hatchet straight up behind the head from tiptoe, straight down into a squat."),
    # 4. finisher: a skipping, side-on bean-shooter flick with the left hand (20 studs), hatchet flung back
    Clip([
        K(0.15, S(lt=(8, -58, 0), lt_p=(0, -0.35, 0), ut=(6, -12, 0), head=(0, 20, 0), L=(0.35, 0.35, 0.25, 0.42),
                  lw=(45, 0, 0), R=(0.65, -0.45, 0.45, 0.9), aim=(0.4, -0.6, 0.7), one_hand=True,
                  feet=lunge("L", 0.9)), hold=0.05),
        K(0.09, S(lt=(-16, -66, 0), lt_p=(0, 0.7, 0), ut=(-10, -22, 0), head=(4, 30, 0), L=(0.0, 0.1, -1, 1),
                  lw=(-65, 0, 0), R=(0.75, 0.25, 0.6, 1), aim=(0.6, 0.5, 0.6), one_hand=True,
                  feet={"L": (-0.6, -0.9, 0.5, -20), "R": (0.6, 0.9, 1.1, -40)}, air=True),
          snap=0.22, hitstop=0.06, hit=True, mark=["Release", "ComboWindow@+0.1"], sfx=[snd("coin", 0.12)],
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=20, speed=170, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="front", dist=20, size=1.8, count=16, dur=0.6, color="second", motif="coin",
                 delay=0.12),
              FX("ring", anchor="front", dist=20, radius=6, dur=0.45, width=1.0, color="main", delay=0.12)]),
        K(0.16, S(lt=(-20, -60, 0), lt_p=(0, -0.65, 0), ut=(-8, -18, 0), head=(6, 26, 0), L=(0.0, -0.05, -1, 0.95),
                  lw=(-30, 0, 0), R=(0.7, 0.0, 0.55, 0.95), aim=(0.5, 0.2, 0.8), one_hand=True,
                  feet=lunge("L", 1.45)), ease="in", mark="Land", hold=0.22),
    ], notes="Skipping side-on bean-shooter flick from the left hand out to 20 studs; 0.3 s held follow-through."),
]

# =========================================================================================== Z: Right Up to the Sky
# Stage 1: the bean to his eye, a crouch as green shoots crackle at his feet (0.3 s warning), the palm SPIKE, the
# stalk erupts and carries him 45 studs up, a whirl, down onto the leafy crown, shading his eyes. Recast (the stalk
# stands 10 s): Slide Down, landing with a chop at its base. Tail: a leaf plucked out of his hair.
Z_TAP = Clip([
    # he holds the magic bean up to his eye
    K(0.16, S(lt=(-6, 12, 0), lt_p=(0, -0.5, 0), ut=(-2, 10, 0), head=(6, 10, 0), L=(-0.1, 0.4, -0.65, 0.55),
              lw=(-20, 0, 0), R=(0.5, -0.6, 0.3, 0.85), aim=(0.4, -0.6, 0.7), one_hand=True, feet=wide(0.85)),
      ease="inout", fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.4, color="main")]),
    # gather: low crouch, bean hand cocked high to spike it (green shoots crackle at his feet)
    K(0.12, S(lt=(-8, -12, 0), lt_p=(0, -0.7, 0), ut=(10, -14, 0), head=(-12, 0, 0), L=(-0.25, 0.95, 0.15, 0.95),
              R=(0.65, -0.35, 0.4, 0.9), aim=(0.4, -0.5, 0.75), one_hand=True, feet=wide(1.05)),
      label="gather", hold=0.12, tremble=1.6, sfx=[snd("shoots")],
      fx=[FX("cracks", anchor="feet", radius=6, dur=0.5, color="main"),
          FX("burst", anchor="feet", size=1.0, count=10, dur=0.4, color="main", motif="leaf")]),
    # the spike: palm slammed to the dirt
    K(0.09, S(lt=(-44, 0, 0), lt_p=(0, -1.3, 0), ut=(-18, 0, 0), head=(22, 0, 0), L=(-0.1, -0.9, -0.45, 1),
              lw=(-40, 0, 0), R=(0.75, 0.2, 0.35, 0.9), aim=(0.5, 0.6, 0.5), one_hand=True, feet=squat(1.05)),
      ease="in", snap=0.15, hitstop=0.14, hit=True, label="release", mark="VFX_Erupt", sfx=[snd("thwump")],
      fx=[FX("ring", anchor="feet", radius=9, dur=0.5, width=2.0, color="main"),
          FX("cracks", anchor="feet", radius=10, dur=1.4, color="main"),
          FX("debris", anchor="feet", count=14, size=1.6, dur=1.0),
          FX("shake", intensity=0.5, dur=0.3)]),
    # THWUMP: the stalk erupts under him and throws him skyward, arms flung wide
    K(0.18, S(lt=(12, 0, 0), lt_p=(0, 3.2, 0), ut=(12, 0, 0), head=(-14, 0, 0), L=(-0.9, 0.55, 0.1, 1),
              R=(0.9, 0.55, 0.1, 1), aim=(0.6, 0.8, 0), one_hand=True, feet=air(0.7, 0.2), legs=STAR_AIR,
              air=True),
      fx=[FX("hero", shape="serpent", species="vine", anchor="feet", dist=0, size=45, strike=0.1, dur=3.2,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=5, height=60, dur=0.8, color="main"),
          FX("burst", anchor="root", size=4.5, count=40, dur=1.4, color="main", motif="leaf"),
          FX("flash", intensity=0.3, dur=0.15, color="core")]),
    # a whirl on the way up, hatchet out
    K(0.22, S(lt=(-4, 0, 0), lt_p=(0, 3.8, 0), ut=(0, 0, 0), R=(1, 0.05, -0.2, 1), aim=(1, 0.1, -0.3),
              L=(-1, 0.1, -0.2, 1), one_hand=True, feet=air(0.6, 0.9), air=True), spin=360,
      fx=[FX("slash", anchor="root", radius=10, arc=340, tilt=6, spin=1, width=1.6, dur=0.26, color="main",
             particles=True, delay=-0.18)]),
    # he drops onto the leafy crown in a crouch
    K(0.14, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(-4, 0, 0), L=(-0.6, -0.6, -0.4, 0.8),
              R=(0.6, -0.6, -0.3, 0.85), aim=(0.3, -0.7, -0.6), one_hand=True, feet=squat(1.0)),
      ease="in", mark=["Land", "VFX_Crown"],
      fx=[FX("burst", anchor="head", size=3.0, count=18, dur=1.6, color="core", motif="smoke"),
          FX("ring", anchor="feet", radius=8, dur=0.5, width=1.2, color="main"),
          FX("burst", anchor="root", size=4.0, count=26, dur=1.8, color="main", motif="leaf")]),
    # lookout: hand shading his eyes, peering down at the foes below
    K(0.12, S(lt=(-14, -18, 0), lt_p=(0, -0.7, 0), ut=(-8, -10, 0), head=(-22, 0, 0),
              L=(0.25, 0.55, -0.55, 0.5), lw=(10, 0, 0), R=(0.65, -0.5, 0.25, 0.9), aim=(0.3, 0.9, 0.2),
              one_hand=True, feet=lunge("R", 0.8)), ease="inout"),
    Cut("Slide Down", window=1.5, reoffer=10.0,
        strike=strike("circle", knock="back", power=5, radius=8),
        notes="Press Z again while he is up on the crown (the recast stays offered for the stalk's 10 s): he slides the 45 studs down in 0.5 s and lands with a hatchet chop at the base (tier 1, "
              "8 studs). Staying up keeps him out of lock-on and gives his moves +25% range."),
    # he hops off the crown and grabs the stalk, hatchet held up out of the way
    K(0.1, S(lt=(4, 0, 0), lt_p=(0, 0.6, 0), ut=(2, 0, 0), head=(14, 0, 0), R=(0.3, 0.9, 0.2, 0.75),
             aim=(0.3, 0.9, 0.3), one_hand=True, L=(-0.1, 0.95, -0.2, 0.75), feet=air(0.3, 0.2), air=True),
      mark="VFX_Slide", sfx=[snd("slide")],
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.8, color="main", motif="leaf")]),
    # sliding: one knee hooked, leaves streaming up past him
    K(0.3, S(lt=(-6, 0, 4), lt_p=(0, 0.5, 0), ut=(-4, 0, 2), head=(18, 0, 0), R=(0.35, 0.8, 0.1, 0.8),
             aim=(0.4, 0.8, 0.2), one_hand=True, L=(-0.05, 1, -0.25, 0.7), feet=air(0.25, 0.5), air=True),
      tremble=0.8,
      fx=[FX("burst", anchor="root", size=2.6, count=22, dur=0.6, color="main", motif="leaf")]),
    # down at the base with a chop
    K(0.08, S(lt=(-30, -8, 0), lt_p=(0, -0.8, 0), ut=(-14, -6, 0), head=(14, 0, 0), R=(0.3, -0.5, -0.85, 1),
              aim=(0.2, -0.9, -0.35), one_hand=True, L=(-0.6, 0.3, 0.4, 0.85), lw=(0, 0, 0), feet=lunge("R", 1.2)),
      ease="in", snap=0.12, hitstop=0.06, hit=True, mark="Land",
      fx=[FX("slash", anchor="root", radius=8, arc=140, tilt=80, spin=-1, width=1.4, dur=0.22, color="main",
             particles=True),
          FX("ring", anchor="feet", radius=8, dur=0.45, width=1.4, color="main"),
          FX("burst", anchor="feet", size=2.0, count=16, dur=0.8, color="main", motif="leaf")]),
    K(0.16, S(lt=(-22, -8, 0), lt_p=(0, -0.7, 0), ut=(-10, -6, 0), head=(10, 0, 0), R=(0.3, -0.6, -0.7, 0.95),
              aim=(0.2, -0.95, -0.25), one_hand=True, L=(-0.65, 0.05, 0.45, 0.85), lw=(0, 0, 0),
              feet=lunge("R", 1.2)), hold=0.08),
    Tail("He plucks a leaf out of his hair and flicks it away, hatchet back on his shoulder."),
    K(0.25, S(lt=(4, -10, 0), lt_p=(0, -0.3, 0), ut=(6, -8, 0), head=(-4, 8, 0), R=(0.45, 0.55, 0.45, 0.55),
              aim=(0.1, 0.25, 1), one_hand=True, L=(-0.2, 0.9, 0.05, 0.42), lw=(0, 0, -20), feet=stand(0.7)),
      ease="inout", hold=0.15),
    K(0.12, S(lt=(4, -12, 0), lt_p=(0, -0.3, 0), ut=(6, -10, 0), head=(0, 14, 0), R=(0.45, 0.55, 0.45, 0.55),
              aim=(0.1, 0.25, 1), one_hand=True, L=(-0.85, 0.2, 0.3, 0.95), lw=(-40, 0, 0), feet=stand(0.7)),
      snap=0.08, hold=0.4,
      fx=[FX("burst", anchor="hand_l", size=0.8, count=3, dur=1.0, color="main", motif="leaf")]),
], notes="Eyes the bean, spikes it, rides the stalk up, whirls, lands on the crown and looks down (stage 1); recast: "
         "slides down and chops at the base; tail: plucks a leaf out of his hair.")
Z = Move(
    tap=Z_TAP,
    strike=strike("circle", knock="back", power=10, radius=8),
    motion=rise("VFX_Erupt", "Land", 45, hold=1.0),
    release=opening(Z_TAP),
    # hold: the bean thrown 40 studs grows sideways into an arching vine bridge; where it lands enemies take tier 2
    # and are knocked aside 6 studs; he stays put and runs along the bridge himself (40% faster)
    release_strike=strike("circle", knock="back", power=8, radius=8, centre=40),
    release_motion=False,
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="main"),
             FX("cracks", anchor="feet", radius=6, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Bags of the Giant's Gold
# Stage 1: the sack over his shoulder (a rustle and a jangle of coins), one stagger, swung round once, heaved high;
# it CLONKS down 35 studs off (flattened, Weighed Down) as he catches his balance. Recast on hit: "That's the
# Thief!" - the hatchet pointed at them and a whistle up at the clouds (they become the Giant's target). Tail: an
# ear cupped to the sky for 'Fee!'.
X_TAP = Clip([
    # the sack over his right shoulder, bent under the weight
    K(0.14, S(lt=(-14, -10, 8), lt_p=(0, -0.65, 0), ut=(-12, -6, 4), head=(10, 0, 0), R=(0.4, 0.7, 0.15, 0.62),
              aim=(0.3, -0.9, 0.2), one_hand=True, L=(0.6, 0.7, 0.0, 0.68), lw=(0, 0, 0), feet=wide(0.9)),
      ease="inout", sfx=[snd("sack")]),
    # one stagger under it
    K(0.14, S(lt=(-16, -8, 12), lt_p=(0.4, -0.7, 0), ut=(-10, 0, 8), head=(10, 0, 0), R=(0.4, 0.7, 0.15, 0.62),
              aim=(0.3, -0.9, 0.2), one_hand=True, L=(0.6, 0.7, 0.0, 0.68), lw=(0, 0, 0),
              feet={"R": (0.9, -0.3, 0), "L": (-0.5, 0.4, 0.15, 20)}), ease="inout", label="gather", hold=0.06,
      tremble=1.2, fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, color="main")]),
    # swing it round once, low and wide, leaning back against the weight
    K(0.26, S(lt=(10, 0, 0), lt_p=(0, -0.7, 0), ut=(8, 0, 0), R=(-0.3, -0.45, -0.85, 1), aim=(0.2, -0.9, 0.2),
              one_hand=True, L=(-0.45, -0.45, -0.8, 1), feet=wide(1.05)), spin=-360, label="release",
      fx=[FX("slash", anchor="root", radius=8, arc=330, tilt=-10, spin=-1, width=1.8, dur=0.3, color="main",
             delay=-0.2),
          FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="main", motif="coin")]),
    # HEAVE: both arms up and out, onto his toes and off the ground
    K(0.1, S(lt=(14, 0, 0), lt_p=(0, 0.9, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.15, 0.75, -0.65, 1),
             aim=(0.3, 0.6, 0.7), one_hand=True, L=(-0.15, 0.75, -0.65, 1), feet=air(0.5, 0.2), air=True),
      snap=0.2, mark="Release",
      fx=[FX("projectile", anchor="hands", size=5.2, range=35, speed=90, lob=True, trail=True, impact=True,
             color="main"),
          FX("burst", anchor="hands", size=1.6, count=14, dur=0.6, color="main", motif="coin")]),
    # he stumbles after it, arms windmilling, as it CLONKS down 35 studs away
    K(0.18, S(lt=(-26, 10, -10), lt_p=(0, -0.4, 0), ut=(-10, 6, -6), head=(18, 0, 0), R=(0.8, 0.6, -0.1, 1),
              aim=(0.4, 0.8, -0.3), one_hand=True, L=(-0.9, 0.7, -0.2, 1), feet=one_leg("L", 1.0),
              legs=knee_lift("R", hip=40, knee=-70)), ease="in",
      hold=0.1, hit=(0.12, 0.24), hitstop=0.2, sfx=[snd("clonk", 0.12)],
      fx=[FX("burst", anchor="front", dist=35, size=4.5, count=44, dur=1.4, color="main", motif="coin",
             delay=0.12),
          FX("ring", anchor="front", dist=35, radius=10, dur=0.6, width=2.0, color="main", delay=0.12),
          FX("zone", anchor="front", dist=35, radius=10, dur=2.0, color="main", delay=0.12),
          FX("shake", intensity=0.45, dur=0.3, delay=0.12)]),
    # catches his balance, watching it land
    K(0.12, S(lt=(-10, 4, -4), lt_p=(0, -0.5, 0), ut=(-6, 2, -2), head=(6, 0, 0), R=(0.55, -0.3, -0.35, 0.9),
              aim=(0.3, 0.2, -0.9), one_hand=True, L=(-0.6, -0.1, -0.3, 0.85), feet=lunge("R", 1.0)),
      ease="inout", hold=0.06),
    Cut("That's the Thief!", window=0.6, on_hit=True,
        strike=strike("point", knock="none", power=0, radius=4, centre=35, damage=False),
        notes="Only if the bag flattened someone: he points the hatchet at them and whistles up at the clouds. "
              "That enemy is Blamed: the Giant's next Fum stomps them whoever Jack hits after, and +15 Anger. "
              "Costs the 20% refund."),
    # the hatchet pointed straight at the flattened thief, fingers to his lips
    K(0.1, S(lt=(-6, 8, 0), lt_p=(0, -0.4, 0), ut=(-2, 6, 0), head=(-4, -6, 0), R=(0.25, 0.12, -1, 1),
             aim=(0.1, 0.1, -1), one_hand=True, L=(0.55, 0.6, -0.6, 0.4), lw=(0, 0, 0), feet=lunge("R", 1.0)),
      snap=0.15, sfx=[snd("whistle")],
      fx=[FX("ring", anchor="front", dist=35, radius=5, dur=0.6, width=1.0, color="second")]),
    # the whistle up at the clouds: chin up, the hatchet still pinning them
    K(0.14, S(lt=(8, 8, 0), lt_p=(0, -0.3, 0), ut=(10, 6, 0), head=(-26, -6, 0), R=(0.25, 0.18, -1, 1),
              aim=(0.1, 0.15, -1), one_hand=True, L=(0.55, 0.65, -0.55, 0.4), lw=(0, 0, 0), feet=lunge("R", 1.0)),
      ease="inout", hold=0.15, hit=True, tier="Light",
      fx=[FX("burst", anchor="front", dist=35, size=1.6, count=12, dur=1.2, color="second", motif="coin"),
          FX("ring", anchor="front", dist=35, radius=8, dur=0.8, width=1.2, color="accent", air=True)]),
    Tail("He puts the hatchet back on his shoulder and cups an ear to the sky for the giant's 'Fee!'."),
    K(0.3, S(lt=(6, -16, 6), lt_p=(0, -0.35, 0), ut=(8, -10, 0), head=(-14, -20, 10), L=(-0.35, 0.65, 0.1, 0.38),
             lw=(0, 0, -30), R=(0.45, 0.55, 0.45, 0.55), aim=(0.1, 0.25, 1), one_hand=True, feet=stand(0.7)),
      ease="inout", hold=0.6,
      fx=[FX("burst", anchor="front", dist=35, size=2.5, count=20, dur=1.6, color="core", motif="star")]),
], notes="Sack over the shoulder, a stagger, one swing round, a high heave; it clonks down as he catches his balance "
         "(stage 1); recast on hit: points out the thief and whistles to the clouds; tail: an ear to the sky.")
X = Move(
    tap=X_TAP,
    strike=strike("circle", knock="down", power=10, radius=10, centre=35),
    release=opening(X_TAP),
    # hold: dropped from above (15+ studs higher): a 16-stud crash at tier 4 that flattens everyone inside
    release_strike=strike("circle", knock="down", power=14, radius=16, centre=15),
    hold_fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=4, dur=0.4, loop=True, color="main", motif="coin")],
)

# =========================================================================================== C: Under the Copper Lid
# Stage 1: he ducks into the pot and the lid clangs shut (no damage for up to 1.5 s; each hit on it BONGs - the Bong
# outcome); he peeks out once and ducks back. Recast "Pop Out" (the design's own): springs out with the frisbee
# backhand lid swat. Tail: watches the lid sail away. Hold: heaves the pot over the nearest enemy and bangs it twice.
C_POP_GATHER = S(lt=(-30, 40, 0), lt_p=(0, -1.25, 0), ut=(-12, 30, 0), head=(6, -30, 0), R=(-0.75, 0.35, 0.05, 0.6),
                 aim=(-0.6, 0.2, 0.8), one_hand=True, L=(-0.8, 0.0, 0.2, 0.75), lw=(0, 0, 0), feet=squat(0.95))
C = Move(
    tap=Clip([
        # he ducks into the pot: CLANG, the lid shuts over him
        K(0.12, POT, ease="in", mark="ParryStart", hit=(0.0, 0.1), tier="Light", sfx=[snd("lid")],
          fx=[FX("shield", anchor="root", radius=6, dur=1.6, color="main"),
              FX("ring", anchor="feet", radius=7, dur=0.4, width=1.2, color="second")]),
        # he lifts the lid a crack and peeks out, eyes darting
        K(0.25, S(lt=(-24, -8, -4), lt_p=(0, -1.3, 0), ut=(-12, -6, -4), head=(10, -14, 0),
                  R=(-0.3, 0.8, -0.3, 0.62), aim=(-1, 0.15, 0.1), one_hand=True, L=(0.35, 0.8, -0.4, 0.62),
                  lw=(0, 0, 0), feet=squat(0.9)), ease="inout", hold=0.12, tremble=0.5),
        # ...and ducks back down under it
        K(0.18, S(lt=(-30, 6, 2), lt_p=(0, -1.4, 0), ut=(-16, 4, 2), head=(-8, 10, 0), R=(-0.2, 0.6, -0.5, 0.5),
                  aim=(-1, 0.1, 0), one_hand=True, L=(0.4, 0.55, -0.65, 0.7), lw=(0, 0, 0), feet=squat(0.9)),
          ease="inout", hold=0.12, mark="ParryEnd@+0.08",
          fx=[FX("ring", anchor="root", radius=7, dur=0.5, width=0.8, color="second", air=True)]),
        Cut("Pop Out", window=0.7, refund=0.4,
            strike=strike("cone", knock="back", power=10, reach=14, angle=100),
            notes="Press C again while he is in the pot (it holds the full 1.5 s through this window): he springs "
                  "out with the 14-stud lid swat (tier 3, knockback 10). Left alone he climbs out, and 40% of the "
                  "cooldown returns if nobody struck the pot."),
        # gather: coiled to spring, hatchet drawn across to the left shoulder for the backhand
        K(0.12, C_POP_GATHER, label="gather", hold=0.08, tremble=1.8),
        # POP: springs up out of the pot and swats the lid away backhand, flat, like a frisbee
        K(0.1, S(lt=(4, -45, 0), lt_p=(0, 1.6, 0), ut=(2, -35, 0), head=(0, 40, 0), R=(1, 0.15, -0.35, 1),
                 aim=(0.9, 0.05, -0.5), one_hand=True, L=(-0.9, -0.1, 0.3, 0.9), feet=air(0.6, 0.6), air=True),
          snap=0.22, hitstop=0.15, hit=True, label="release", payoff=True, sfx=[snd("swat")],
          fx=[FX("slash", anchor="root", radius=14, arc=200, tilt=4, spin=-1, width=2.2, dur=0.35, color="main",
                 particles=True, fly=14),
              FX("ring", anchor="root", radius=14, dur=0.5, width=2.2, color="second"),
              FX("burst", anchor="front", dist=6, size=2.4, count=24, dur=0.7, color="second", motif="spark"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # land in the follow-through, arm still out at the flying lid
        K(0.2, S(lt=(-10, -40, 0), lt_p=(0, -0.75, 0), ut=(-4, -30, 0), head=(0, 34, 0), R=(1, 0.05, -0.25, 1),
                 aim=(0.9, 0.0, -0.4), one_hand=True, L=(-0.85, -0.3, 0.25, 0.85), feet=wide(1.05)),
          ease="in", mark="Land", fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="main")]),
        Tail("He straightens up and watches the lid sail away, hatchet resting by his leg."),
        K(0.3, S(lt=(-2, -20, 0), lt_p=(0, -0.45, 0), ut=(4, -14, 0), head=(0, 20, 0), R=(0.7, -0.3, -0.35, 0.9),
                 aim=(0.4, 0.8, -0.2), one_hand=True, L=(-0.4, -0.4, -0.6, 0.6), lw=(0, 0, 40), feet=stand(0.75)),
          ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=14, size=2.0, count=16, dur=1.2, color="second", motif="star")]),
    ], notes="Ducks into the pot under the hatchet-lid, peeks out and ducks back (stage 1); recast: springs out "
             "with a frisbee backhand swat; tail: watches the lid fly."),
    # the pot itself: each bong dazes the attacker 0.4 s (game code; the S1 window marks the lid shutting, no damage)
    strike=strike("circle", knock="none", power=0, radius=7, damage=False),
    # hold: the copper flipped over an enemy within 10 studs and banged twice: trapped 1.0 s at tier 3
    release_strike=strike("circle", knock="none", power=10, radius=5, centre=8),
    # hold (enemy within 10 studs): he heaves the copper up over his head, flips it down over them and bangs it twice
    release=Clip([
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.3, 0.95, 0.1, 0.9),
                 aim=(-1, 0.2, 0), one_hand=True, L=(-0.3, 0.95, 0.1, 0.9), lw=(0, 0, 0), feet=wide(0.95)),
          ease="out", sfx=[snd("lid")],
          fx=[FX("shield", anchor="root", radius=5, dur=0.4, color="main")]),
        # flipped down over them 6 studs ahead
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.6, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.25, -0.3, -0.95, 1),
                 aim=(0, -0.6, -0.8), one_hand=True, L=(-0.25, -0.3, -0.95, 1), lw=(0, 0, 0),
                 feet=lunge("L", 1.1)), snap=0.2, hitstop=0.12, hit=True, mark="VFX_Pot", sfx=[snd("bong")],
          fx=[FX("shield", anchor="front", dist=6, radius=5, dur=1.2, color="main"),
              FX("ring", anchor="front", dist=6, radius=8, dur=0.5, width=1.6, color="second"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # hatchet up, left hand on the pot
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.5, 0.9, 0.2, 0.9),
                  aim=(0.2, 0.9, 0.4), one_hand=True, L=(-0.15, -0.35, -0.95, 0.9), lw=(0, 0, 0),
                  feet=lunge("L", 1.1)), ease="out"),
        # BONG
        K(0.07, S(lt=(-24, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 0, 0), head=(12, 0, 0), R=(0.15, -0.3, -0.95, 1),
                  aim=(0, -0.7, -0.7), one_hand=True, L=(-0.15, -0.35, -0.95, 0.9), lw=(0, 0, 0),
                  feet=lunge("L", 1.1)), ease="in", snap=0.15, hitstop=0.1, hit=True, sfx=[snd("bong")],
          fx=[FX("ring", anchor="front", dist=6, radius=10, dur=0.6, width=1.4, count=2, color="second", air=True),
              FX("burst", anchor="front", dist=6, size=1.4, count=12, dur=0.5, color="second", motif="star")]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.5, 0.9, 0.2, 0.9),
                  aim=(0.2, 0.9, 0.4), one_hand=True, L=(-0.15, -0.35, -0.95, 0.9), lw=(0, 0, 0),
                  feet=lunge("L", 1.1)), ease="out"),
        # BONG again, harder
        K(0.07, S(lt=(-28, 0, 0), lt_p=(0, -0.65, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.15, -0.35, -0.95, 1),
                  aim=(0, -0.75, -0.65), one_hand=True, L=(-0.15, -0.35, -0.95, 0.9), lw=(0, 0, 0),
                  feet=lunge("L", 1.1)), ease="in", snap=0.15, hitstop=0.14, hit=True, payoff=True,
          sfx=[snd("bong")],
          fx=[FX("ring", anchor="front", dist=6, radius=12, dur=0.6, width=1.6, count=2, color="second", air=True),
              FX("burst", anchor="front", dist=6, size=1.8, count=16, dur=0.6, color="second", motif="star"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # steps back, grinning, hatchet resting by his leg
        K(0.3, S(lt=(-2, -16, 0), lt_p=(0, -0.45, 0), ut=(4, -10, 0), head=(-4, 14, 0), R=(0.6, -0.4, -0.4, 0.9),
                 aim=(0.4, 0.6, -0.6), one_hand=True, L=(-0.4, -0.4, -0.6, 0.6), lw=(0, 0, 40), feet=stand(0.75)),
          ease="inout", hold=0.35),
    ], notes="C hold: heaves the copper overhead, flips it down over the nearest enemy and bangs it twice."),
    hold_fx=[FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="root", radius=8, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== V: Master! Master!
# Stage 1: down on one knee to set the harp (it appears 35 studs off and rings for 2 s: the warning), 'shh', and two
# tiptoes backward. Recast "Master! Master!": a flick of his fingers at it and the shriek - hands clapped over his
# ears. If he never presses it, the harp cries on its own at 2 s (the Earmuffs overlay). Tail: points at the storm.
V = Move(
    tap=Clip([
        # down on one knee, setting the little harp gently on the ground in front of him
        K(0.28, S(lt=(-20, 0, 0), lt_p=(0, -1.5, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.15, -0.55, -0.8, 0.8),
                  aim=(0, -0.2, -1), one_hand=True, L=(-0.1, -0.55, -0.8, 0.8), feet=kneel("L")), ease="inout",
          hold=0.08, hit=True, tier="Light", sfx=[snd("harp")],
          fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=35, size=10, strike=0.6, dur=3.0,
                 color="main", color2="second"),
              FX("ring", anchor="front", dist=35, radius=26, dur=1.2, width=1.0, count=3, color="main")]),
        # 'shh': finger to his lips while the harp plays its gold staves
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -1.4, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.45, -0.6, -0.3, 0.85),
                 aim=(0.3, -0.5, -0.8), one_hand=True, L=(0.5, 0.6, -0.6, 0.45), lw=(0, 0, 20), feet=kneel("L")),
          ease="inout", hold=0.12,
          fx=[FX("burst", anchor="front", dist=35, size=3.0, count=20, dur=1.6, color="main", motif="note")]),
        # tiptoe backward, knee high, arms crooked in a sneak
        K(0.22, S(lt=(10, 14, 0), lt_p=(0, 0.0, 0.3), ut=(6, 8, 0), head=(-6, -10, 0), R=(0.55, 0.15, -0.4, 0.55),
                  aim=(0.3, 0.5, -0.8), one_hand=True, L=(-0.5, 0.2, -0.45, 0.55), lw=(30, 0, 0),
                  feet=one_leg("L", 1.0), legs=knee_lift("R", hip=80, knee=-95)), ease="inout"),
        K(0.22, S(lt=(10, -14, 0), lt_p=(0, 0.0, 0.5), ut=(6, -8, 0), head=(-6, 10, 0), R=(0.55, 0.2, -0.45, 0.55),
                  aim=(0.3, 0.5, -0.8), one_hand=True, L=(-0.5, 0.15, -0.4, 0.55), lw=(30, 0, 0),
                  feet=one_leg("R", 1.0), legs=knee_lift("L", hip=80, knee=-95)), ease="inout", label="gather",
          hold=0.1, tremble=0.8,
          fx=[FX("ring", anchor="front", dist=35, radius=26, dur=0.8, width=1.4, count=2, color="second")]),
        Cut("Master! Master!", window=1.0,
            strike=strike("circle", knock="up", power=12, radius=26, centre=35),
            notes="Press V again to make the harp cry now; left alone it cries when its 2 s ring ends (about 1 s "
                  "into this window) and he plays the Earmuffs overlay. The golden shriek (tier 4, knock-up 6) "
                  "wakes the Giant: Anger jumps to Fum and the boot falls on the ring 1.2 s later. Crying early gives "
                  "less time to walk out, but cuts the Heard time short."),
        # a flick of the fingers at the harp, as if plucking its strings from afar
        K(0.1, S(lt=(-4, 10, 0), lt_p=(0, -0.35, 0), ut=(-2, 8, 0), head=(-2, -8, 0), R=(0.5, -0.5, -0.1, 0.85),
                 aim=(0.3, -0.6, -0.7), one_hand=True, L=(-0.1, 0.25, -1, 1), lw=(-50, 0, 0), feet=lunge("L", 0.9)),
          snap=0.15),
        # MASTER! MASTER!: the shriek. He claps both hands over his ears, knees knocking
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-16, 0, 0), head=(-16, 0, 0), R=(0.1, 0.95, -0.15, 0.48),
                 aim=(0.2, 0.9, -0.3), one_hand=True, L=(-0.1, 0.95, -0.15, 0.48), lw=(0, 0, 0), feet=stand(0.32)),
          snap=0.2, hitstop=0.18, hit=True, label="release", payoff=True, sfx=[snd("shriek")],
          fx=[FX("burst", anchor="front", dist=35, size=6.0, count=48, dur=1.2, color="main", motif="note"),
              FX("ring", anchor="front", dist=35, radius=26, dur=0.8, width=3.0, count=3, color="main"),
              FX("pillar", anchor="front", dist=35, radius=6, height=80, dur=0.8, color="main"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.22, S(lt=(-22, 6, 6), lt_p=(0, -0.85, 0), ut=(-18, 4, 4), head=(-20, 0, 0), R=(0.1, 0.95, -0.15, 0.48),
                  aim=(0.2, 0.9, -0.3), one_hand=True, L=(-0.1, 0.95, -0.15, 0.48), lw=(0, 0, 0), feet=stand(0.3)),
          hold=0.15, tremble=2.0),
        Tail("The storm rolls in: he grins up at it and points the hatchet at the sky."),
        K(0.25, S(lt=(14, -20, 0), lt_p=(0, -0.3, 0), ut=(12, -14, 0), head=(-26, 10, 0), R=(0.4, 0.9, -0.35, 0.92),
                  aim=(0.25, 0.9, -0.35), one_hand=True, L=(-0.4, -0.4, -0.5, 0.6), lw=(0, 0, 40),
                  feet=lunge("R", 0.9)),
          snap=0.12, hold=0.6, sfx=[snd("storm")],
          fx=[FX("darken", intensity=0.45, dur=2.5),
              FX("hero", shape="storm", anchor="front", dist=35, size=40, strike=0.9, dur=2.6, color="accent",
                 color2="main"),
              FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="accent", motif="smoke")]),
    ], notes="Kneels to set the harp, 'shh', tiptoes away (stage 1); recast: the shriek, hands over his ears; tail: "
             "points the hatchet at the storm."),
    # the harp's ring: everyone inside is Heard (revealed, their hits on Jack add Anger)
    strike=strike("circle", knock="none", power=0, radius=26, centre=35, damage=False),
    # hold: the harp carried on his back plays for 5 s, then cries 'Master!' around him (20 studs, tier 4)
    release_strike=strike("circle", knock="up", power=12, radius=20),
    hold_fx=[FX("ring", anchor="root", radius=10, dur=0.4, width=0.8, loop=True, color="main"),
             FX("burst", anchor="root", size=1.0, count=4, dur=0.4, loop=True, color="main", motif="note")],
)

# =========================================================================================== F: Give Me an Axe!
# Stage 1 (super armour): the last bean held up to the darkening sky (green shoots: 1 s warning), hurled down, the
# 100-stud stalk erupts and blows him back (launch at its base), he shouts up for the axe as the Giant climbs down.
# For 6 s the boot stomps the enemy he hit last. Recast "Chop It Down!" (the design's own; fires itself at 6 s):
# two chops (the 0.6 s swing a stagger can stop), a leaping full-turn chop and the cloudbank crash (super armour).
F = Move(
    tap=Clip([
        # the last bean held out...
        K(0.22, S(lt=(0, 10, 0), lt_p=(0, -0.35, 0), ut=(0, 8, 0), head=(-6, 0, 0), L=(-0.15, 0.45, -0.85, 0.85),
                  lw=(-10, 0, 0), R=(0.5, -0.6, -0.1, 0.9), aim=(0.3, -0.5, -0.8), one_hand=True, feet=stand(0.6)),
          ease="inout", hold=0.05, mark="SuperArmorStart"),
        # ...raised up to the darkening sky; green shoots crackle on the ground 20 studs ahead
        K(0.3, S(lt=(10, 10, 0), lt_p=(0, -0.2, 0), ut=(10, 8, 0), head=(-22, 0, 0), L=(-0.2, 0.92, -0.3, 0.92),
                 lw=(-10, 0, 0), R=(0.5, -0.6, -0.1, 0.9), aim=(0.3, -0.5, -0.8), one_hand=True, feet=tiptoe(0.6)),
          ease="inout", hold=0.3, tremble=1.0, sfx=[snd("shoots")],
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("field", anchor="feet", radius=60, dur=6.5, color="main"),
              FX("charge", anchor="hand_l", size=2.5, dur=0.8, color="main"),
              FX("cracks", anchor="front", dist=20, radius=10, dur=1.0, color="main")]),
        # hurled down into the ground 20 studs ahead
        K(0.12, S(lt=(-22, -20, 0), lt_p=(0, -0.65, 0), ut=(-12, -18, 0), head=(16, 0, 0), L=(0.0, -0.45, -0.9, 1),
                  lw=(-50, 0, 0), R=(0.9, 0.0, -0.2, 0.9), aim=(0.6, 0.5, -0.6), one_hand=True,
                  feet=lunge("L", 1.4)),
          snap=0.2, mark="Release",
          fx=[FX("cracks", anchor="front", dist=20, radius=16, dur=1.4, color="main"),
              FX("burst", anchor="front", dist=20, size=2.0, count=16, dur=0.8, color="main", motif="leaf")]),
        # the stalk erupts and the blast throws him back, arm over his face
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), L=(0.2, 0.3, -0.7, 0.7), lw=(0, 0, 0),
                 R=(0.85, 0.0, -0.2, 0.9), aim=(0.5, 0.65, -0.55), one_hand=True, feet=stand(0.7))),
        K(0.22, S(lt=(18, 0, 0), lt_p=(0, 1.3, 0), ut=(16, 0, 0), head=(-6, 0, 0), L=(0.4, 0.5, -0.55, 0.6),
                  lw=(0, 0, 0), R=(0.85, 0.15, -0.1, 0.85), aim=(0.5, 0.8, -0.3), one_hand=True, feet=air(0.6, 0.5),
                  air=True),
          hit=True, hitstop=0.2, mark="VFX_Stalk", sfx=[snd("thwump")],
          fx=[FX("pillar", anchor="front", dist=20, radius=12, height=160, dur=1.0, color="main"),
              FX("spikes", anchor="front", dist=20, pattern="ring", length=20, count=10, height=12, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=20, size=8.0, count=50, dur=1.8, color="main", motif="leaf"),
              FX("debris", anchor="front", dist=20, count=24, size=2.4, dur=1.6),
              FX("shake", intensity=0.8, dur=0.5)]),
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), L=(-0.7, -0.4, -0.4, 0.8),
                 R=(0.75, -0.4, -0.2, 0.9), aim=(0.5, 0.4, -0.75), one_hand=True, feet=wide(1.05, 0.3)),
          ease="in", mark="Land"),
        # 'MOTHER, GIVE ME AN AXE!': leaning back, hand cupped at his mouth, hatchet thrust up; the Giant climbs down
        K(0.3, S(lt=(18, 14, 0), lt_p=(0, -0.45, 0), ut=(16, 10, 0), head=(-20, -10, 0), L=(0.5, 0.55, -0.6, 0.42),
                 lw=(0, 0, 30), R=(0.6, 0.7, -0.2, 0.75), aim=(0.3, 0.95, 0.0), one_hand=True, feet=lunge("R", 1.0)),
          snap=0.1, hold=0.45, tremble=1.6, mark="SuperArmorEnd@+0.4",
          fx=[FX("hero", shape="giant", species="colossus", anchor="front", dist=26, size=90, strike=3.05, dur=7.0,
                 color="accent", color2="second"),
              FX("ring", anchor="front", dist=26, radius=18, dur=1.0, width=1.4, color="dark", delay=0.3),
              FX("shake", intensity=0.4, dur=0.3, delay=0.4)]),
        Cut("Chop It Down!", window=1.5, reoffer=6.0,
            strike=strike("circle", knock="back", power=15, at="VFX_Ultimate", radius=60),
            notes="Press F again any time in the Giant's 6 s (it fires by itself at 6 s): two chops and a leaping full-turn chop through the stalk; the Giant topples back and the "
                  "cloudbank crashes over 60 studs (tier 5, knockback 20). Staggering him in the 0.6 s chop swing "
                  "stops the crash; super armour from the leap."),
        # wind-up: two hands, hatchet far back over the right shoulder, body coiled
        K(0.25, S(lt=(-4, -58, 0), lt_p=(0, -0.7, 0), ut=(4, -30, 0), head=(0, 36, 0), R=(0.8, 0.45, 0.45, 0.85),
                  aim=(0.5, 0.4, 0.8), L=(0.7, 0.4, 0.4, 0.8), feet=wide(1.1)), ease="inout", hold=0.12, tremble=1.8,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.4, color="accent")]),
        # CHOP one: flat into the stalk
        K(0.03, S(lt=(-6, -34, 0), lt_p=(0, -0.75, 0), ut=(2, -16, 0), head=(0, 20, 0), R=(0.95, 0.3, 0.05, 0.95),
                  aim=(0.8, 0.4, 0.4), L=(0.8, 0.2, -0.1, 0.9), feet=wide(1.1)), ease="in"),
        K(0.04, S(lt=(-8, -10, 0), lt_p=(0, -0.8, 0), ut=(0, -4, 0), R=(0.75, 0.05, -0.55, 1), aim=(0.95, 0.1, -0.2),
                  L=(0.6, 0.0, -0.6, 0.95), feet=wide(1.12)), ease="in"),
        K(0.06, S(lt=(-14, 36, 0), lt_p=(0, -0.85, 0), ut=(-4, 26, 0), head=(0, -20, 0), R=(-0.6, -0.1, -0.8, 1),
                  aim=(-0.8, 0.0, -0.6), L=(-0.55, -0.15, -0.8, 1), feet=wide(1.15)),
          snap=0.2, hitstop=0.12, hit=True, sfx=[snd("axe_ring")],
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=4, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True),
              FX("ring", anchor="front", dist=5, radius=9, dur=0.5, width=1.4, air=True, color="accent"),
              FX("burst", anchor="front", dist=5, size=2.2, count=20, dur=0.8, color="main", motif="leaf")]),
        K(0.08, S(lt=(-10, 10, 0), lt_p=(0, -0.8, 0), ut=(0, 4, 0), head=(0, 0, 0), R=(0.3, 0.5, -0.6, 0.9),
                  aim=(0.4, 0.8, -0.3), L=(0.2, 0.4, -0.6, 0.85), feet=wide(1.12)), ease="out"),
        K(0.14, S(lt=(-4, -54, 0), lt_p=(0, -0.75, 0), ut=(4, -28, 0), head=(0, 34, 0), R=(0.8, 0.4, 0.45, 0.85),
                  aim=(0.5, 0.35, 0.8), L=(0.7, 0.35, 0.4, 0.8), feet=wide(1.1)), ease="inout"),
        # CHOP two: lower and harder
        K(0.05, S(lt=(-12, -10, 0), lt_p=(0, -0.9, 0), ut=(-2, -4, 0), R=(0.75, -0.1, -0.55, 1),
                  aim=(0.95, -0.05, -0.25), L=(0.6, -0.15, -0.6, 0.95), feet=wide(1.15)), ease="in"),
        K(0.06, S(lt=(-22, 38, 0), lt_p=(0, -0.95, 0), ut=(-8, 28, 0), head=(6, -22, 0), R=(-0.6, -0.35, -0.75, 1),
                  aim=(-0.8, -0.25, -0.55), L=(-0.55, -0.4, -0.75, 1), feet=wide(1.2)),
          snap=0.22, hitstop=0.14, hit=True, sfx=[snd("axe_ring")],
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=-8, spin=1, width=2.2, dur=0.3, color="main",
                 particles=True),
              FX("ring", anchor="front", dist=5, radius=11, dur=0.5, width=1.6, air=True, color="accent"),
              FX("burst", anchor="front", dist=5, size=2.6, count=24, dur=0.8, color="main", motif="leaf")]),
        # CHOP three: a leaping full-turn chop that rings like a bell (super armour from here)
        K(0.14, S(lt=(4, -30, 0), lt_p=(0, 1.6, 0), ut=(6, -20, 0), R=(0.85, 0.35, 0.35, 0.9), aim=(0.6, 0.4, 0.7),
                  L=(0.75, 0.3, 0.3, 0.85), feet=air(0.6, 0.6), air=True), mark="SuperArmorStart"),
        K(0.3, S(lt=(-18, 34, 0), lt_p=(0, 1.2, 0), ut=(-6, 26, 0), R=(-0.65, -0.2, -0.75, 1),
                 aim=(-0.85, -0.1, -0.5), L=(-0.6, -0.25, -0.75, 1), feet=air(0.7, 0.4), air=True), spin=-360,
          hitstop=0.2, hit=(-0.08, 0.2), mark="VFX_Chop", sfx=[snd("axe_ring")],
          fx=[FX("slash", anchor="root", radius=14, arc=360, tilt=6, spin=-1, width=2.6, dur=0.34, color="main",
                 particles=True, delay=-0.28),
              FX("ring", anchor="front", dist=5, radius=20, dur=0.8, width=2.4, count=3, air=True, color="accent"),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # he scrambles back as the stalk topples, arms up over his head
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.6, 0.6), ut=(8, 0, 0), head=(-24, 0, 0), R=(0.3, 0.75, -0.55, 0.75),
                  aim=(-1, 0.2, -0.2), one_hand=True, L=(-0.3, 0.75, -0.55, 0.75), lw=(0, 0, 0), feet=lunge("R", 1.1)),
          ease="in", mark="Land", sfx=[snd("cloudfall", 0.1)]),
        # THE CLOUDBANK CRASHES: braced low under it
        K(0.18, S(lt=(-26, 0, 0), lt_p=(0, -1.3, 0), ut=(-16, 0, 0), head=(-10, 0, 0), R=(0.3, 0.72, -0.6, 0.72),
                  aim=(-1, 0.2, -0.2), one_hand=True, L=(-0.3, 0.72, -0.6, 0.72), lw=(0, 0, 0), feet=squat(1.1)),
          ease="in", hitstop=0.32, hit=True, payoff=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.5"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="second"),
              FX("ring", anchor="feet", radius=60, dur=1.1, width=6.0, count=3, color="second"),
              FX("burst", anchor="front", dist=20, size=10.0, count=55, dur=1.8, color="second", motif="smoke"),
              FX("debris", anchor="front", dist=20, count=26, size=2.6, dur=1.8),
              FX("cracks", anchor="front", dist=20, radius=40, dur=2.4, color="main"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -1.25, 0), ut=(-14, 0, 0), head=(-8, 0, 0), R=(0.3, 0.72, -0.6, 0.72),
                 aim=(-1, 0.2, -0.2), one_hand=True, L=(-0.3, 0.72, -0.6, 0.72), lw=(0, 0, 0), feet=squat(1.1)),
          hold=0.4, tremble=1.2),
        Tail("He straightens out of the crouch: hatchet on his shoulder, fist on his hip, leaves drifting down."),
        K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(-10, 0, 0), R=(0.6, -0.2, -0.5, 0.8),
                  aim=(0.3, 0.3, -0.9), one_hand=True, L=(-0.65, -0.3, -0.45, 0.8), lw=(0, 0, 0), feet=wide(1.0)),
          ease="inout"),
        K(0.35, PROUD, ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=5.0, count=36, dur=2.2, color="main", motif="leaf"),
              FX("zone", anchor="feet", radius=24, dur=2.4, color="second")]),
    ], notes="Bean to the sky, hurled down; the stalk blows him back; 'Give me an axe!' as the Giant climbs down "
             "(stage 1); recast: two chops, a leaping full-turn chop, the cloudbank crashes; tail: victory."),
    strike=strike("circle", knock="up", power=10, at="VFX_Stalk", radius=12, centre=20),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # stillness: hand on his heart, looking up at the clouds
    K(0.6, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-24, 0, 0), L=(0.45, 0.1, -0.5, 0.45),
             R=(0.3, -0.85, 0.1, 0.92), aim=(0.1, -1, 0.1), one_hand=True, feet=stand(0.55)), ease="inout", hold=0.6,
      sfx=[snd("grumble")],
      fx=[FX("darken", intensity=0.35, dur=8.0), FX("aura", anchor="root", size=1.4, dur=1.4, color="second")]),
    # he climbs, hand over hand, knee over knee, rising into the sky
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 0.4, 0), ut=(4, 10, 0), head=(-26, 0, 0), L=(-0.1, 1, -0.2, 1),
              R=(0.35, -0.1, -0.5, 0.6), aim=(0.2, 0.9, 0.3), one_hand=True, feet=one_leg("L", 1.0),
              legs=knee_lift("R"), air=True), ease="inout", sfx=[snd("thwump")],
      fx=[FX("lift", anchor="feet", radius=26, count=30, dur=2.2, color="main"),
          FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="main", motif="leaf")]),
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 1.2, 0), ut=(4, -10, 0), head=(-26, 0, 0), L=(-0.35, -0.1, -0.5, 0.6),
              R=(0.1, 1, -0.2, 1), aim=(0, 0.6, 0.8), one_hand=True, feet=one_leg("R", 1.0), legs=knee_lift("L"),
              air=True), ease="inout"),
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 2.0, 0), ut=(4, 10, 0), head=(-26, 0, 0), L=(-0.1, 1, -0.2, 1),
              R=(0.35, -0.1, -0.5, 0.6), aim=(0.2, 0.9, 0.3), one_hand=True, feet=one_leg("L", 1.0),
              legs=knee_lift("R"), air=True), ease="inout",
      fx=[FX("rays", anchor="feet", radius=26, count=8, height=160, dur=2.2, color="second")]),
    K(0.32, S(lt=(4, 0, 0), lt_p=(0, 2.8, 0), ut=(4, -10, 0), head=(-26, 0, 0), L=(-0.35, -0.1, -0.5, 0.6),
              R=(0.1, 1, -0.2, 1), aim=(0, 0.6, 0.8), one_hand=True, feet=one_leg("R", 1.0), legs=knee_lift("L"),
              air=True), ease="inout", hold=0.15, tremble=1.0),
    # at the top he flings the new cloud-silk cape round him: the change
    K(0.36, S(lt=(10, 0, 0), lt_p=(0, 3.5, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.95, 0.35, -0.1, 1),
              aim=(0.7, 0.7, 0), one_hand=True, L=(-0.95, 0.35, -0.1, 1), feet=air(0.6, 0.3), legs=STAR_AIR,
              air=True), spin=360, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("hero", shape="tower", anchor="feet", dist=-24, size=80, strike=0.2, dur=5.0, color="second",
             color2="main"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=6.0, count=50, dur=1.2, color="main", motif="star"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="core"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.14, S(lt=(16, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.8, 0.6, -0.1, 1),
              aim=(0.4, 0.9, 0), one_hand=True, L=(-0.8, 0.6, -0.1, 1), feet=air(0.5, 0.2), legs=STAR_AIR, air=True),
      snap=0.12, hold=0.6, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="core", motif="smoke")]),
    # floats down beside the castle and lands proud: the golden harp on his back strikes up
    K(0.7, S(lt=(6, -16, 0), lt_p=(0, -0.35, 0), ut=(10, -10, 0), head=(-4, 12, 0), R=(0.45, 0.55, 0.45, 0.55),
             aim=(0.1, 0.25, 1), one_hand=True, L=(-0.6, -0.45, 0.05, 0.55), lw=(0, 0, 30), feet=wide(0.9)),
      ease="inout", mark="Land", hold=0.5, sfx=[snd("harp", 0.1)],
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="main"),
          FX("burst", anchor="root", size=2.2, count=14, dur=1.4, color="main", motif="star")]),
    # a twirl of the hatchet: round in front of him and up
    K(0.18, S(lt=(-6, 10, 0), lt_p=(0, -0.45, 0), ut=(-2, 8, 0), R=(0.6, -0.3, -0.75, 1), aim=(0.3, -0.9, -0.3),
              one_hand=True, L=(-0.6, -0.45, 0.05, 0.55), feet=wide(0.9))),
    K(0.18, S(lt=(4, -10, 0), lt_p=(0, -0.35, 0), ut=(6, -8, 0), R=(0.7, 0.75, -0.3, 1), aim=(0.2, 1, 0.2),
              one_hand=True, L=(-0.6, -0.45, 0.05, 0.55), feet=wide(0.9)), snap=0.1, sfx=[snd("coin")],
      fx=[FX("slash", anchor="root", radius=6, arc=300, tilt=85, spin=-1, width=1.0, dur=0.35, color="main")]),
    # ready: low, hatchet in both hands
    K(0.35, READY, ease="inout", hold=0.5),
], notes="Hand on heart; climbs hand over hand into the sky; whirls the cloud-silk cape (ModelSwap); lands proud.")

# =========================================================================================== v5 extras
# C outcome: a hit on the pot. BONG: he jolts inside it, rings of gold sound (the attacker is dazed 0.4 s, +15 Anger).
BONG = Extra("Bong", Clip([
    K(0, POT),
    K(0.12, S(lt=(-26, 8, 6), lt_p=(0, -1.35, 0), ut=(-14, 6, 4), head=(-4, 8, 0), R=(-0.3, 0.75, -0.35, 0.55),
              aim=(-1, 0.05, 0.1), one_hand=True, L=(0.35, 0.8, -0.4, 0.62), lw=(0, 0, 0), feet=squat(0.9)),
      ease="elastic", sfx=[snd("bong")],
      fx=[FX("ring", anchor="root", radius=12, dur=0.6, width=1.4, count=2, color="second", air=True),
          FX("burst", anchor="head", size=1.2, count=10, dur=0.5, color="second", motif="star"),
          FX("shake", intensity=0.3, dur=0.2)]),
    K(0.14, S(lt=(-28, -6, -4), lt_p=(0, -1.35, 0), ut=(-16, -4, -2), head=(-6, -6, 0), R=(-0.3, 0.75, -0.35, 0.55),
              aim=(-1, 0.05, 0.1), one_hand=True, L=(0.38, 0.7, -0.5, 0.66), lw=(0, 0, 0), feet=squat(0.9)),
      ease="inout", tremble=1.4),
    K(0.2, POT, ease="inout", hold=0.1),
], end_rest=False, notes="C outcome: a hit on the pot rings it like a bell; he jolts inside, eyes squeezed shut "
                         "(the attacker is dazed 0.4 s, +15 Anger)."), role="outcome", key="C")

# V overlay: the harp cries on its own (no recast) while he is on the move: hands clapped over his ears, wincing.
EARMUFFS = Extra("Earmuffs", Clip([
    K(0.08, S(ut=(-16, 0, 0), head=(-14, 0, 0), R=(0.1, 0.95, -0.15, 0.48), aim=(0.2, 0.9, -0.3), one_hand=True,
              L=(-0.1, 0.95, -0.15, 0.48), lw=(0, 0, 0), feet=stand(0.5)), snap=0.2, sfx=[snd("shriek")]),
    K(0.3, S(ut=(-20, 6, 6), head=(-18, 8, 0), R=(0.1, 0.95, -0.12, 0.47), aim=(0.2, 0.9, -0.3), one_hand=True,
             L=(-0.1, 0.95, -0.12, 0.47), lw=(0, 0, 0), feet=stand(0.5)), hold=0.2, tremble=2.0),
    K(0.25, S(ut=(0, 0, 0), head=(0, 0, 0), R=(0.3, -0.85, 0.1, 0.92), aim=(0.1, -1, 0.1), one_hand=True,
              L=(-0.3, -0.85, 0.1, 0.85), lw=(0, 0, 0), feet=stand(0.5)), ease="inout"),
], mask="upper", notes="V: the harp cries on its own while he runs; he claps his hands over his ears and winces "
                       "(upper body)."), role="overlay", key="V")

# Passive "Small Enough to Hide": 20+ studs above an enemy he drops out of their lock-on and his name tag hides;
# he hunches small, a finger to his lips, peering down over the edge.
HIDDEN = Extra("Hidden", Clip([
    K(0.15, S(ut=(-18, 0, 0), head=(20, 0, 0), R=(0.35, -0.6, -0.45, 0.7), aim=(0.2, -0.8, -0.5), one_hand=True,
              L=(0.5, 0.6, -0.6, 0.42), lw=(0, 0, 20), feet=stand(0.5)), ease="out", sfx=[snd("hide")],
      fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.8, color="main", motif="leaf")]),
    K(0.4, S(ut=(-20, 6, 0), head=(22, 10, 0), R=(0.35, -0.62, -0.43, 0.7), aim=(0.2, -0.8, -0.5), one_hand=True,
             L=(0.5, 0.6, -0.6, 0.42), lw=(0, 0, 20), feet=stand(0.5)), ease="inout", hold=0.2, tremble=0.3),
    K(0.25, S(ut=(0, 0, 0), head=(0, 0, 0), R=(0.3, -0.85, 0.1, 0.92), aim=(0.1, -1, 0.1), one_hand=True,
              L=(-0.3, -0.85, 0.1, 0.85), lw=(0, 0, 0), feet=stand(0.5)), ease="inout"),
], mask="upper", notes="Passive: 20+ studs above an enemy he drops out of their lock-on; he hunches small with a "
                       "finger to his lips, peering down (upper body)."), role="passive")

# Signature "Fee-Fi-Fo-Fum": Anger reaches 100 and the cloud shadow swells over his last target: he glances up at the
# sky, hunches his shoulders with a cheeky grin and jerks a thumb at them.
FUM = Extra("Fum", Clip([
    K(0.12, S(ut=(12, 0, 0), head=(-26, 0, 0), R=(0.4, 0.5, 0.45, 0.55), aim=(0.1, 0.25, 1), one_hand=True,
              L=(-0.35, -0.6, 0.0, 0.7), lw=(0, 0, 0), feet=stand(0.5)), ease="out", sfx=[snd("sniff")]),
    K(0.2, S(ut=(-10, 10, 0), head=(-6, -14, 0), R=(0.4, 0.5, 0.45, 0.55), aim=(0.1, 0.25, 1), one_hand=True,
             L=(0.15, 0.25, -0.95, 0.85), lw=(0, 0, 0), feet=stand(0.5)), snap=0.1, hold=0.35, tremble=0.4,
      fx=[FX("burst", anchor="hand_l", size=1.0, count=6, dur=0.6, color="second", motif="coin")]),
    K(0.25, S(ut=(0, 0, 0), head=(0, 0, 0), R=(0.3, -0.85, 0.1, 0.92), aim=(0.1, -1, 0.1), one_hand=True,
              L=(-0.3, -0.85, 0.1, 0.85), lw=(0, 0, 0), feet=stand(0.5)), ease="inout"),
], mask="upper", notes="Signature: Anger hits 100 and the shadow swells over his last target; he glances up, hunches "
                       "with a cheeky grin and jerks a thumb at them (upper body)."), role="overlay")

KIT = Kit("Jack and the Beanstalk", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[BONG, EARMUFFS, HIDDEN, FUM])
