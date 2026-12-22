"""The Big Bad Wolf (Fable, Form kit, bare claws): Huff, Puff, Blow It Down. v5.

Every clip is acted out from the two tales (the three little pigs, Red Riding Hood):
  M1   three raking claw swipes (high diagonal, a shin-level sweep onto three limbs, a two-claw downward rake from a
       hop) and the snapping lunge: both arms open like jaws and close 6 studs ahead.
  Z    I'll Huff: a 0.35 s chest swell, one roaring blow at 0.55 s, the gust held (stage 1, 0.75 s); tail: he wipes
       his muzzle. The sniff and the big swell live in the hold (Z_Charge, the inhale that banks Huff).
  X    Down the Chimney: on all fours, the spring out of sight at 0.7 s (the soot ring marks the target), a back flip,
       the pencil drop and the pin at 1.22 s (stage 1, 1.3 s); tail: the pin held, a quick crouch recover. Hit while
       dropping, he lands in his own boiling pot instead (X_ScaldedHop).
  C    Little Pig, Let Me Come In: knock-knock, "little pig, little pig", a tiptoe inhale and puff one, Straw (stage 1,
       1.25 s); recasts: Sticks (deeper) and Bricks (the lunging hurricane); tail: he dusts off his paws.
  V    All the Better to Eat You With: the nightcap ripped off, the 0.6 s growl, the 25-stud dive that snaps the jaws
       shut, landing with full cheeks (stage 1, 1.0 s); recast during the swallow: Spit, aimed; tail: belly pat, wipe.
       The sweet-grandmother crouch is the hold (V_Charge) and the ambush from it (V_Release).
  F    Then I'll Blow Your House In: on all fours, the 1.2 s howl, the leap into the Great Wolf (model swap 2.22 s),
       the Straw breath from a crouch; recasts: Sticks (from a lunge) and Bricks (blown down from the air); tail: the
       chest thump and the prowl.
  Awaken  The Wolf Who Blew Down Brick: curled asleep, a sniff, the brick house rises and he strains both palms against
       it, steps back for the deepest fists-down inhale, the house finally falls, he leaps onto the rubble and howls
       with both claws raised in ember-bright fur, lands prowling.
  Extras  X_ScaldedHop (outcome), the Great Wolf's form clips (F_GreatClaw1-3, F_GreatIdle, F_GreatRun, F_GreatJump),
       the disguise (GrannyIdle, GrannyWalk), the 3-Huff overlay (SwollenChest) and the swallow (V_Swallow).
"""
from powers_v4_lib import *  # noqa: F401,F403

W = "the_big_bad_wolf/"


def claws(tilt, spin, r=9.0, color="main", dur=0.2, delay=0.0):
    """Three thin parallel crescents: a raking claw mark."""
    return [FX("slash", anchor="root", radius=r - 1.0 + i, arc=130, tilt=tilt, spin=spin, width=0.45, dur=dur,
               color=color, particles=(i == 1), delay=delay + 0.02 * i) for i in range(3)]


PROWL = S(lt=(-18, 8, 0), lt_p=(0, -0.55, 0), ut=(-12, 4, 0), head=(14, -4, 0),
          R=(0.45, -0.3, -0.75, 0.82), rw=(30, 0, 0), L=(-0.45, -0.4, -0.65, 0.8), lw=(30, 0, 0),
          feet=lunge("L", 1.1))
# the chest swell: arched back, arms flung wide, breath streaming in (the Z tell)
SWELL = S(lt=(14, 0, 0), lt_p=(0, -0.15, 0), ut=(22, 0, 0), head=(10, 0, 0), R=(0.85, 0.35, 0.35, 0.95),
          L=(-0.85, 0.35, 0.35, 0.95), feet=wide(0.85))
# the sweet grandmother: hunched small, paws clasped at the belly, head tilted
GRANNY = S(lt=(-12, 8, 6), lt_p=(0, -0.35, 0), ut=(-18, 0, 0), head=(-6, 0, 12), R=(-0.35, -0.35, -0.55, 0.45),
           L=(0.35, -0.35, -0.55, 0.45), feet=stand(0.45))
# the nightcap and shawl ripped off overhead
CAP_GRAB = S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.22, 0.7, -0.3, 0.6),
             L=(-0.22, 0.7, -0.3, 0.6), feet=stand(0.6))
CAP_RIP = S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(16, 0, 0), head=(-8, 0, 0), R=(0.6, 0.85, -0.2, 1),
            L=(-0.6, 0.85, -0.2, 1), feet=wide(0.9))
# flat out in the air, the arm-jaws snapped shut
DIVE = S(lt=(-55, 0, 0), lt_p=(0, 0.9, 0), ut=(-10, 0, 0), head=(38, 0, 0), R=(0.06, 0.1, -1, 1),
         L=(-0.06, -0.1, -1, 1), feet=air(0.4, 0.3), legs=DIVE_AIR, air=True)
# landed with his cheeks full, a paw pressed to his mouth
FULL = S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(2, 0, 0), head=(8, 0, 0), R=(0.08, 0.35, -0.5, 0.55), rw=(-30, 0, 0),
         L=(-0.35, -0.35, -0.4, 0.55), feet=wide(0.95))
# leaning back to spit
LEAN_BACK = S(lt=(12, 0, 0), lt_p=(0, -0.35, 0), ut=(18, 0, 0), head=(-12, 0, 0), R=(0.14, -0.4, -0.45, 0.5),
              rw=(-20, 0, 0), L=(-0.14, -0.45, -0.45, 0.5), feet=wide(0.9))
# a wipe of the mouth and a grin, a paw on the hip
WIPE = S(lt=(0, -12, 0), lt_p=(0, -0.3, 0), ut=(4, -8, 0), head=(4, 14, 0), R=(-0.6, 0.5, -0.5, 0.52),
         L=(-0.5, -0.55, 0.1, 0.55), feet=stand(0.75))
# the Great Wolf's stance: huge, hunched, claws hanging open
GW = S(lt=(-24, 0, 0), lt_p=(0, -0.65, 0), ut=(-16, 0, 0), head=(22, 0, 0), R=(0.65, -0.75, -0.3, 0.9), rw=(30, 0, 0),
       L=(-0.65, -0.75, -0.3, 0.9), lw=(30, 0, 0), feet=wide(1.3))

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
          snap=0.25, hitstop=0.12, hit=True, sfx=[W + "jaw_snap"],
          fx=[FX("trail", anchor="root", dur=0.25, width=2.2, afterimages=3, color="second"),
              FX("burst", anchor="front", dist=6, size=2.0, count=18, dur=0.45, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=6, radius=6, dur=0.4, width=1.2, color="main"),
              FX("shake", intensity=0.35, dur=0.22)]),
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(16, 0, 0), R=(0.25, -0.2, -0.85, 0.85),
                 L=(-0.25, -0.3, -0.8, 0.85), feet=lunge("L", 1.6)), hold=0.25),
    ], notes="Arms open like jaws, then a flat 6-stud lunge that snaps them shut; 0.45 s stagger."),
]

# =========================================================================================== Z: I'll Huff
# The hold: the inhale that banks Huff (1 per 0.4 s, up to 1.2 s): a sniff with the nose down, then the chest swells
# huge on tiptoe, arms wide, frosty breath streaming in.
Z_INHALE = Clip([
    K(0, SWELL, mark="VFX_ChargeLoop", sfx=[W + "inhale"]),
    K(0.25, S(lt=(-20, 10, 0), lt_p=(0, -0.5, 0), ut=(-10, 8, 0), head=(16, -15, 0), R=(0.45, -0.5, -0.5, 0.7),
              L=(-0.45, -0.5, -0.5, 0.7), feet=wide(0.9)), ease="inout", hold=0.1,
      fx=[FX("burst", anchor="front", dist=6, size=1.4, count=10, dur=0.4, color="second", motif="feather")]),
    K(0.35, S(lt=(18, 0, 0), lt_p=(0, -0.02, 0), ut=(28, 0, 0), head=(16, 0, 0), R=(0.9, 0.6, 0.3, 1),
              L=(-0.9, 0.6, 0.3, 1), feet=tiptoe(0.8)), ease="inout", hold=0.3, tremble=2.6,
      fx=[FX("charge", anchor="head", size=4.0, dur=0.6, color="main")]),
    K(0.3, SWELL, ease="inout"),
], loop=True, notes="Z hold: the inhale. A sniff, nose down, then the chest swells huge on tiptoe (1 Huff per 0.4 s).")

Z = Move(
    tap=Clip([
        # the chest swells (0.35 s): arched back, arms flung wide, the frosty breath streaming in
        K(0.35, SWELL, ease="inout", label="gather", hold=0.05, tremble=2.0, sfx=[W + "inhale"],
          fx=[FX("charge", anchor="head", size=3.4, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=10, size=1.6, count=14, dur=0.45, color="second", motif="feather")]),
        # the blow at 0.55 s: everything forward, the arms thrown back
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 0, 0), head=(22, 0, 0), R=(0.55, -0.25, 0.8, 0.95),
                 L=(-0.55, -0.25, 0.8, 0.95), feet=lunge("L", 1.6)), snap=0.22, hitstop=0.12, hit=(0.0, 0.1),
          label="release", sfx=[W + "gale_roar"],
          fx=[FX("cone", anchor="head", length=30, angle=58, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=8, size=3.0, count=30, dur=0.9, color="main", motif="feather"),
              FX("burst", anchor="front", dist=16, size=2.6, count=22, dur=0.9, color="second", motif="rock"),
              FX("flash", intensity=0.22, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the gust held, sliding back on the recoil
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0.3), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.6, -0.1, 0.75, 0.95),
                  L=(-0.6, -0.1, 0.75, 0.95), feet=lunge("L", 1.5)), hold=0.06, tremble=2.6,
          fx=[FX("cone", anchor="head", length=32, angle=64, dur=0.5, color="second"),
              FX("ring", anchor="front", dist=16, radius=12, dur=0.6, width=1.4, color="main")]),
        Tail("He wipes his muzzle with the back of a paw, the other on his hip, while the straw comes down."),
        K(0.28, S(lt=(2, -15, 0), lt_p=(0, -0.3, 0), ut=(4, -10, 0), head=(0, 10, 0), R=(-0.6, 0.55, -0.5, 0.55),
                  L=(-0.55, -0.45, 0.05, 0.55), feet=stand(0.8)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=18, dur=1.6, color="second", motif="feather")]),
        K(0.3, S(lt=(0, -8, 0), lt_p=(0, -0.22, 0), ut=(2, -6, 0), head=(-4, 6, 0), R=(0.3, -0.75, -0.2, 0.7),
                 L=(-0.55, -0.45, 0.05, 0.55), feet=stand(0.75)), ease="inout"),
    ], notes="A 0.35 s chest swell, one roaring blow at 0.55 s, the gust held (stage 1, 0.75 s); tail: wipes his "
             "muzzle. Payoff when 3 Huff are spent (game code)."),
    charge=Z_INHALE,
    strike=strike("cone", knock="back", power=12, reach=30, angle=60),
    hold_fx=[FX("charge", anchor="head", size=3.2, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=9, dur=0.4, width=0.8, loop=True, color="second"),
             FX("burst", anchor="front", dist=14, size=1.6, count=8, dur=0.4, loop=True, color="second",
                motif="feather")],
)

# =========================================================================================== X: Down the Chimney
X = Move(
    tap=Clip([
        # down on all fours, coiled
        K(0.25, S(lt=(-50, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(35, 0, 0), R=(0.25, -0.85, -0.45, 1),
                  L=(-0.25, -0.85, -0.45, 1), feet=squat(0.9)), ease="inout", label="gather", hold=0.15,
          tremble=1.8, fx=[FX("charge", anchor="feet", size=3.0, dur=0.45, color="main")]),
        # sinking deeper onto the haunches
        K(0.2, S(lt=(-56, 0, 0), lt_p=(0, -0.92, 0), ut=(-12, 0, 0), head=(38, 0, 0), R=(0.28, -0.9, -0.35, 1),
                 L=(-0.28, -0.9, -0.35, 1), feet=squat(0.95)), ease="in", tremble=2.2),
        # the spring at 0.7 s: straight up out of sight in a puff of soot; the soot ring marks the target for 0.6 s
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.15, 1, 0.05, 1),
                 L=(-0.15, 1, 0.05, 1), feet=air(0.3, 0.2), air=True), label="release",
          mark=["VFX_Jump", "IFrameStart"], sfx=[W + "soot_puff"],
          fx=[FX("burst", anchor="feet", size=3.2, count=26, dur=0.8, color="main", motif="smoke"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.4, color="second"),
              FX("ring", anchor="front", dist=40, radius=6, dur=0.6, width=1.2, color="dark"),
              FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=3, color="main")]),
        # a back flip at the top of the bound, over the chimney pot
        K(0.25, S(lt=(-8, 0, 0), lt_p=(0, 4.0, 0), R=(0.3, 0.2, -0.6, 0.6), L=(-0.3, 0.2, -0.6, 0.6),
                  feet=air(0.4, 0.9), air=True), flip=360),
        # pencil-straight over the chimney, arms up, legs together: visible again, so a hit now sends him into the pot
        K(0.1, S(lt=(0, 0, 0), lt_p=(0, 3.9, 0), R=(0.08, 1, 0, 1), L=(-0.08, 1, 0, 1), feet=air(0.12, 0.0),
                 air=True), mark="IFrameEnd"),
        # the plunge in a thin column of sparks
        K(0.17, S(lt=(-6, 0, 0), lt_p=(0, 1.2, 0), R=(0.1, 1, 0.1, 1), L=(-0.1, 1, 0.1, 1), feet=air(0.15, 0.05),
                  air=True), ease="in",
          fx=[FX("pillar", anchor="feet", radius=3, height=70, dur=0.6, color="accent", sky=True, delay=-0.15),
              FX("burst", anchor="root", size=1.6, count=16, dur=0.5, color="accent", motif="spark")]),
        # the pin at 1.22 s: both paws slammed down onto the target (0.8 s pin)
        K(0.08, S(lt=(-34, 0, 0), lt_p=(0, -0.8, 0), ut=(-14, 0, 0), head=(20, 0, 0), R=(0.2, -0.75, -0.65, 1),
                  L=(-0.2, -0.75, -0.65, 1), feet=squat(1.1)), ease="in", tier="Heavy", hitstop=0.2, hit=True,
          mark=["Impact", "Land"],
          fx=[FX("ring", anchor="feet", radius=14, dur=0.6, width=3.0, count=2, color="main"),
              FX("cracks", anchor="front", dist=3, radius=12, dur=1.4, color="second"),
              FX("debris", anchor="front", dist=3, count=14, size=1.6, dur=1.2),
              FX("burst", anchor="front", dist=2, size=3.0, count=28, dur=0.7, color="accent", motif="spark"),
              FX("burst", anchor="root", size=3.4, count=20, dur=1.2, color="main", motif="smoke"),
              FX("shake", intensity=0.8, dur=0.4)]),
        Tail("He keeps the pin a moment, then springs back off the target into a ready crouch."),
        K(0.1, S(lt=(-38, 0, 0), lt_p=(0, -0.82, 0), ut=(-16, 0, 0), head=(22, 0, 0), R=(0.22, -0.8, -0.6, 1),
                 L=(-0.22, -0.8, -0.6, 1), feet=squat(1.1)), hold=0.25, tremble=1.4),
        K(0.22, S(lt=(-14, 12, 0), lt_p=(0, -0.6, 0.35), ut=(-8, 8, 0), head=(10, -8, 0), R=(0.5, -0.45, -0.45, 0.8),
                  rw=(30, 0, 0), L=(-0.45, -0.5, -0.5, 0.8), lw=(30, 0, 0), feet=wide(1.0)), ease="out", hold=0.2,
          fx=[FX("burst", anchor="feet", size=2.4, count=16, dur=1.0, color="main", motif="smoke")]),
        K(0.3, tweak(PROWL, lt_p=(0, -0.45, 0)), ease="inout"),
    ], notes="On all fours, the spring out of sight at 0.7 s with the soot ring, a back flip, the pencil drop and the pin "
             "at 1.22 s (stage 1, 1.3 s); tail: the pin held, a quick crouch recover."),
    strike=strike("circle", knock="down", power=8, radius=10, pin=0.8),
    # the hold: the boiling pot kicked over at their feet, a 10-stud scald for 3 s (25% slow)
    release_strike=strike("circle", knock="down", power=10, radius=10, pin=0.8, scald=3.0, slow=0.25),
    motion=leap("VFX_Jump", "Impact", 40, 16),
    hold_fx=[FX("ring", anchor="front", dist=40, radius=6, dur=0.4, width=1.0, loop=True, color="dark"),
             FX("charge", anchor="feet", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Let Me Come In
C = Move(
    tap=Clip([
        # knock, knock on the door
        K(0.12, S(lt=(-4, -10, 0), lt_p=(0, -0.2, 0), ut=(-4, -12, 0), R=(0.15, 0.25, -0.95, 0.85), rw=(20, 0, 0),
                  L=(-0.4, -0.5, -0.3, 0.55), feet=stand(0.7)), snap=0.1, sfx=[W + "door_knock"],
          fx=[FX("burst", anchor="front", dist=3, size=0.8, count=6, dur=0.3, color="second", motif="dust")]),
        K(0.07, S(lt=(-2, -8, 0), lt_p=(0, -0.2, 0), ut=(-2, -10, 0), R=(0.3, 0.35, -0.6, 0.55), rw=(20, 0, 0),
                  L=(-0.4, -0.5, -0.3, 0.55), feet=stand(0.7))),
        K(0.07, S(lt=(-4, -10, 0), lt_p=(0, -0.2, 0), ut=(-4, -12, 0), R=(0.15, 0.25, -0.95, 0.85), rw=(20, 0, 0),
                  L=(-0.4, -0.5, -0.3, 0.55), feet=stand(0.7)), snap=0.1,
          fx=[FX("burst", anchor="front", dist=3, size=0.8, count=6, dur=0.3, color="second", motif="dust")]),
        # "little pig, little pig!": paws cupped round the muzzle (the warning)
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(-0.6, 0.6, -0.5, 0.55),
                  L=(0.6, 0.6, -0.5, 0.55), feet=stand(0.75)), hold=0.1, sfx=[W + "little_pig"],
          fx=[FX("ring", anchor="head", radius=6, dur=0.5, width=0.6, air=True, color="main")]),
        # refused: the inhale on tiptoe, arms up in a V
        K(0.2, S(lt=(16, 0, 0), lt_p=(0, 0.05, 0), ut=(20, 0, 0), head=(8, 0, 0), R=(0.55, 0.85, 0.1, 1),
                 L=(-0.55, 0.85, 0.1, 1), feet=tiptoe(0.7)), ease="inout", label="gather", hold=0.06, tremble=2.4,
          fx=[FX("charge", anchor="head", size=4.0, dur=0.35, color="main"),
              FX("ring", anchor="feet", radius=14, dur=0.4, width=1.2, color="second")]),
        # puff one, Straw: a sumo crouch, hands on knees, head thrust out (1.03 s)
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, -0.75, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.3, -0.8, -0.5, 0.72),
                 L=(-0.3, -0.8, -0.5, 0.72), feet=wide(1.2)), snap=0.2, hitstop=0.05, hit=(0.0, 0.08),
          label="release", sfx=[W + "gale_roar", W + "straw_rustle"],
          fx=[FX("cone", anchor="head", length=50, angle=24, dur=0.5, color="main"),
              FX("hero", shape="tornado", anchor="feet", dist=25, size=22, strike=0.3, dur=1.4, color="main",
                 color2="second"),
              FX("burst", anchor="front", dist=12, size=2.4, count=20, dur=0.8, color="accent", motif="feather"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.35, -0.75, -0.4, 0.7),
                  L=(-0.35, -0.75, -0.4, 0.7), feet=wide(1.2)), ease="inout", hold=0.06),
        Cut("Sticks", window=0.5,
            strike=strike("line", knock="back", power=25, reach=50, width=18, house="Sticks: guard break"),
            notes="Spend the 2nd Huff (0.5 s): a deeper puff with twigs in it, 25-stud knockback and a guard break."),
        # puff two, Sticks: a quick breath, then deeper
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.5, 0), ut=(12, 0, 0), head=(2, 0, 0), R=(0.38, -0.7, -0.35, 0.7),
                  L=(-0.38, -0.7, -0.35, 0.7), feet=wide(1.22)), ease="inout", hold=0.04),
        K(0.08, S(lt=(-32, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(28, 0, 0), R=(0.3, -0.85, -0.5, 0.72),
                  L=(-0.3, -0.85, -0.5, 0.72), feet=wide(1.25)), snap=0.2, hitstop=0.07, hit=(0.0, 0.08),
          sfx=[W + "stick_crack"],
          fx=[FX("cone", anchor="head", length=50, angle=26, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=25, size=3.0, count=24, dur=0.8, color="second", motif="rock"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.62, 0), ut=(0, 0, 0), head=(14, 0, 0), R=(0.34, -0.78, -0.42, 0.7),
                  L=(-0.34, -0.78, -0.42, 0.7), feet=wide(1.22)), ease="inout", hold=0.06),
        Cut("Bricks", window=0.5,
            strike=strike("line", knock="back", power=40, reach=50, width=18, knockdown=1.0,
                          house="Bricks: flattens cover, constructs and summons on the lane"),
            notes="Spend the 3rd Huff (0.5 s): the lunging hurricane, 40-stud knockback, a 1 s knockdown, and every "
                  "wall and summon on the lane flattened."),
        # puff three, Bricks: the big wind-up, arched back, arms cocked up and behind...
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(14, 0, 0), head=(6, 0, 0), R=(0.5, 0.6, 0.5, 0.9),
                  L=(-0.5, 0.6, 0.5, 0.9), feet=wide(1.1)), ease="inout", hold=0.06, tremble=2.0),
        # ...and the hurricane, lunging, arms flung back
        K(0.1, S(lt=(-40, 0, 0), lt_p=(0, -0.65, 0), ut=(-16, 0, 0), head=(30, 0, 0), R=(0.5, 0.1, 0.85, 1),
                 L=(-0.5, 0.1, 0.85, 1), feet=lunge("R", 1.7)), snap=0.25, hitstop=0.1, hit=True, payoff=True,
          sfx=[W + "brick_crumble"],
          fx=[FX("cone", anchor="head", length=55, angle=30, dur=0.7, color="main"),
              FX("debris", anchor="front", dist=20, count=20, size=2.0, dur=1.4),
              FX("burst", anchor="front", dist=30, size=5.0, count=40, dur=1.2, color="accent", motif="rock"),
              FX("ring", anchor="front", dist=25, radius=14, dur=0.7, width=2.0, color="main"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.62, 0.3), ut=(-14, 0, 0), head=(28, 0, 0), R=(0.55, 0.15, 0.8, 1),
                 L=(-0.55, 0.15, 0.8, 1), feet=lunge("R", 1.65)), hold=0.22, tremble=2.5),
        Tail("He dusts off his paws: done."),
        K(0.25, S(lt=(0, 10, 0), lt_p=(0, -0.3, 0), ut=(2, 6, 0), head=(-6, 0, 0), R=(-0.25, -0.25, -0.6, 0.5),
                  L=(0.25, -0.2, -0.6, 0.5), feet=stand(0.8)), ease="inout", hold=0.1),
        K(0.1, S(lt=(0, 8, 0), lt_p=(0, -0.3, 0), ut=(2, 4, 0), head=(-6, 0, 0), R=(-0.1, -0.3, -0.6, 0.5),
                 L=(0.35, -0.15, -0.55, 0.52), feet=stand(0.8)), hold=0.25,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="second", motif="dust")]),
    ], notes="Knock-knock, 'little pig, little pig', a tiptoe inhale and puff one, Straw (stage 1, 1.25 s); recasts "
             "spend Huff: Sticks (deeper), Bricks (the lunging hurricane); tail: dusts off."),
    strike=strike("line", knock="back", power=15, reach=50, width=18, house="Straw: strips shields"),
    # the hold: a steady puff in a 40-stud cone, 10 studs of push per second, shields in it can't regenerate
    release_strike=strike("cone", knock="back", power=10, reach=40, angle=50, push_per_s=10, no_shield_regen=True),
    hold_fx=[FX("cone", anchor="head", length=40, angle=40, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="front", dist=20, size=2.0, count=10, dur=0.4, loop=True, color="second",
                motif="dust")],
)

# =========================================================================================== V: All the Better to Eat You With
# The hold: lying in wait in grandmother's clothes, kneeling small with the paws clasped, humming sweetly.
GRANNY_BED = S(lt=(-14, 8, 6), lt_p=(0, -0.8, 0), ut=(-20, 0, 0), head=(-4, 0, 14), R=(-0.3, -0.45, -0.5, 0.45),
               L=(0.3, -0.45, -0.5, 0.45), feet=kneel("R", 0.5))
V_WAIT = Clip([
    K(0, GRANNY_BED, mark="VFX_ChargeLoop", sfx=[W + "granny_hum"]),
    K(0.6, tweak(GRANNY_BED, lt=(-14, -6, -4), head=(-4, 0, -12)), ease="inout", hold=0.25),
    K(0.6, GRANNY_BED, ease="inout", hold=0.25),
], loop=True, notes="V hold: kneeling small in grandmother's nightcap and shawl, paws clasped, the head tilting sweetly.")
# The ambush from the bed: the reveal sting, the bite, a gulp, and the victim spat out at his feet.
V_AMBUSH = Clip([
    K(0, GRANNY_BED),
    K(0.12, CAP_RIP, snap=0.2, mark="VFX_Lunge", sfx=[W + "reveal"],
      fx=[FX("burst", anchor="head", size=2.0, count=14, dur=0.8, color="second", motif="dust"),
          FX("flash", intensity=0.15, dur=0.1, color="main")]),
    K(0.12, DIVE, snap=0.15, tier="Heavy", hitstop=0.16, hit=True, mark="GrabStart", sfx=[W + "jaw_snap"],
      fx=[FX("hero", shape="beast", species="wolf", anchor="feet", dist=8, size=18, strike=0.1, dur=1.6,
             color="dark", color2="main"),
          FX("trail", anchor="root", dur=0.3, width=2.4, afterimages=4, color="second"),
          FX("shake", intensity=0.6, dur=0.3)]),
    K(0.16, FULL, ease="in", mark="Land", sfx=[W + "gulp"]),
    K(0.3, LEAN_BACK, ease="inout", hold=0.35, tremble=1.0, sfx=[W + "belly_rumble"]),
    K(0.1, S(lt=(-40, 0, 0), lt_p=(0, -0.55, 0), ut=(-16, 0, 0), head=(36, 0, 0), R=(0.45, -0.4, 0.5, 0.85),
             L=(-0.45, -0.4, 0.5, 0.85), feet=wide(1.0)), snap=0.2, hitstop=0.12, hit=True, mark=["Throw", "GrabEnd"],
      sfx=[W + "ptoo"],
      fx=[FX("burst", anchor="front", dist=3, size=3.0, count=26, dur=0.8, color="second", motif="spark"),
          FX("ring", anchor="front", dist=3, radius=6, dur=0.5, width=1.2, color="main")]),
    K(0.3, WIPE, ease="inout", hold=0.4),
], notes="V hold release: the nightcap flies off (the reveal sting), the bite, a gulp, and the victim spat at his feet.")

V = Move(
    tap=Clip([
        # "what big teeth!": the nightcap and shawl ripped off overhead
        K(0.05, CAP_GRAB, sfx=[SFX(W + "growl", delay=-0.05)]),
        K(0.08, CAP_RIP, label="release",
          fx=[FX("burst", anchor="head", size=2.0, count=14, dur=0.8, color="second", motif="dust"),
              FX("flash", intensity=0.15, dur=0.1, color="main")]),
        # the growl (0.6 s from the press): arms open like enormous jaws, trembling
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.2, 0.75, -0.65, 1),
                 rw=(-30, 0, 0), L=(-0.2, -0.6, -0.75, 1), lw=(30, 0, 0), feet=lunge("L", 1.2)),
          hold=0.37, tremble=2.6, mark="VFX_Lunge@+0.37",
          fx=[FX("charge", anchor="front", dist=3, size=4.0, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=8, dur=0.5, width=1.0, color="dark"),
              FX("shake", intensity=0.3, dur=0.45)]),
        # the push-off, the jaws starting to close...
        K(0.05, S(lt=(-40, 0, 0), lt_p=(0, -0.35, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.15, 0.45, -0.85, 1),
                  rw=(-30, 0, 0), L=(-0.15, -0.35, -0.9, 1), lw=(30, 0, 0), feet=lunge("L", 1.5)), ease="in"),
        # ...the dive: flat out in the air, the jaws snap shut 25 studs on (0.72 s)
        K(0.07, DIVE, snap=0.15, tier="Heavy", hitstop=0.16, hit=(0.0, 0.06), mark="GrabStart",
          sfx=[W + "jaw_snap"],
          fx=[FX("hero", shape="beast", species="wolf", anchor="feet", dist=12, size=18, strike=0.1, dur=1.8,
                 color="dark", color2="main"),
              FX("trail", anchor="root", dur=0.3, width=2.4, afterimages=4, color="second"),
              FX("burst", anchor="front", dist=4, size=2.5, count=22, dur=0.5, color="main", motif="spark"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # down with his cheeks full, a paw over his mouth: swallowed whole (1.2 s)
        K(0.16, FULL, ease="in", mark="Land", hold=0.05, sfx=[W + "gulp"],
          fx=[FX("burst", anchor="root", size=2.0, count=10, dur=0.8, color="second", motif="dust")]),
        Cut("Spit", window=1.2,
            strike=strike("line", knock="back", power=30, reach=30, width=6, at="Throw", aimed=True,
                          wall_splat=True),
            notes="During the 1.2 s swallow, aim and recast: he spits them 30 studs where you aim, into a wall for a "
                  "wall-splat or into C's lane. Not recast: he spits straight ahead when the swallow ends."),
        # he leans back to gather the spit...
        K(0.14, LEAN_BACK, ease="inout", hold=0.04, sfx=[W + "belly_rumble"]),
        # ...and spits them out, aimed
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 0, 0), head=(30, 0, 0), R=(0.5, -0.3, 0.7, 0.9),
                 L=(-0.5, -0.3, 0.7, 0.9), feet=lunge("R", 1.5)), snap=0.2, hitstop=0.12, hit=(0.0, 0.06),
          mark=["Throw", "GrabEnd"], sfx=[W + "ptoo"],
          fx=[FX("cone", anchor="head", length=14, angle=40, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=6, size=3.0, count=30, dur=0.8, color="second", motif="spark"),
              FX("ring", anchor="front", dist=8, radius=8, dur=0.5, width=1.2, color="main")]),
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -0.58, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.45, -0.4, 0.6, 0.85),
                  L=(-0.45, -0.4, 0.6, 0.85), feet=lunge("R", 1.45)), hold=0.06),
        Tail("He pats his belly, quite satisfied, and wipes his mouth with a grin."),
        K(0.25, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-4, 0, 0), R=(0.45, -0.55, 0.0, 0.6),
                  L=(0.1, -0.45, -0.45, 0.5), feet=wide(0.9)), ease="inout", hold=0.35, tremble=0.8),
        K(0.25, WIPE, ease="inout", hold=0.35),
    ], notes="The nightcap ripped off, the 0.6 s growl, the 25-stud dive and the grab at 0.84 s, cheeks full (stage 1, "
             "1.0 s); recast: Spit, aimed; tail: belly pat, wipe."),
    charge=V_WAIT,
    release=V_AMBUSH,
    strike=strike("line", knock="none", power=6, reach=25, width=8),
    motion=dash("VFX_Lunge", "GrabStart", 25),
    # the hold, grandmother's bed: the first enemy within 15 studs is bitten (+30%) and spat at his feet
    release_strike=strike("point", knock="down", power=8, grab=True, bonus=0.3, knockdown=1.0),
    release_motion=dash("VFX_Lunge", "GrabStart", 15),
    hold_fx=[FX("aura", anchor="root", size=1.3, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=15, dur=0.4, width=0.6, loop=True, color="dark")],
)

# =========================================================================================== F: Blow Your House In
F = Move(
    tap=Clip([
        # down on all fours under a darkening sky
        K(0.35, S(lt=(-48, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(36, 0, 0), R=(0.3, -0.85, -0.4, 1),
                  L=(-0.3, -0.85, -0.4, 1), feet=wide(1.0)), ease="inout", hold=0.15, mark="SuperArmorStart@-0.35",
          fx=[FX("darken", intensity=0.55, dur=6.5),
              FX("field", anchor="feet", radius=70, dur=6.5, color="dark"),
              FX("lift", anchor="feet", radius=40, count=30, dur=1.6, color="second")]),
        # the howl (0.5-1.7 s): rising onto the toes, chest out, head thrown back; everyone near flinches
        K(0.4, S(lt=(18, 0, 0), lt_p=(0, 0.0, 0), ut=(24, 0, 0), head=(30, 0, 0), R=(0.6, -0.4, 0.55, 0.9),
                 L=(-0.6, -0.4, 0.55, 0.9), feet=tiptoe(0.8)), ease="inout", label="gather", hold=0.8, tremble=2.4,
          sfx=[SFX(W + "howl", delay=-0.3)],
          fx=[FX("ring", anchor="feet", radius=20, dur=1.2, width=1.6, count=3, color="second"),
              FX("ring", anchor="head", radius=8, dur=0.9, width=0.8, air=True, color="main"),
              FX("charge", anchor="head", size=4.0, dur=1.1, color="main"),
              FX("shake", intensity=0.5, dur=1.2)]),
        # crouched to leap, arms swept back
        K(0.2, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.5, -0.6, 0.6, 0.95),
                 L=(-0.5, -0.6, 0.6, 0.95), feet=squat(1.05)), ease="in", hold=0.1, tremble=1.6),
        # he leaps and grows into the Great Wolf (2.22 s)
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, 3.2, 0), ut=(8, 0, 0), R=(0.95, 0.35, -0.1, 1), L=(-0.95, 0.35, -0.1, 1),
                  legs=STAR_AIR, feet=air(0.7, 0.3), air=True), hold=0.15, tremble=1.5,
          label="release", mark="ModelSwap",
          fx=[FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("hero", shape="beast", species="wolf", anchor="feet", dist=8, size=60, strike=0.6, dur=4.0,
                 color="main", color2="accent"),
              FX("pillar", anchor="feet", radius=10, height=120, dur=0.9, color="main"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="second", motif="feather"),
              FX("shake", intensity=1.0, dur=0.6)]),
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.6, -0.5, -0.4, 0.85),
                 L=(-0.6, -0.5, -0.4, 0.85), feet=wide(1.15)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=20, dur=0.6, width=3.0, color="second"),
              FX("debris", anchor="feet", count=16, size=1.8, dur=1.2)]),
        # Straw: a quick breath, then a crouched huff with the paws pulled back to the hips (2.85 s)
        K(0.15, S(lt=(4, 0, 0), lt_p=(0, -0.55, 0), ut=(14, 0, 0), head=(4, 0, 0), R=(0.7, 0.1, 0.2, 0.8),
                  L=(-0.7, 0.1, 0.2, 0.8), feet=wide(1.15)), ease="inout", hold=0.05),
        K(0.08, S(lt=(-22, 14, 0), lt_p=(0, -0.75, 0), ut=(-10, 8, 0), head=(22, -10, 0), R=(0.45, -0.6, 0.35, 0.7),
                  rw=(20, 0, 0), L=(-0.45, -0.6, 0.35, 0.7), lw=(20, 0, 0), feet=wide(1.2)), snap=0.2, hitstop=0.08,
          hit=(0.0, 0.06), sfx=[W + "gale_roar", W + "straw_rustle"],
          fx=[FX("cone", anchor="head", length=35, angle=50, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=15, size=3.0, count=30, dur=0.9, color="accent", motif="feather")]),
        K(0.12, S(lt=(-14, 8, 0), lt_p=(0, -0.68, 0), ut=(-4, 4, 0), head=(14, -6, 0), R=(0.5, -0.55, 0.2, 0.72),
                  rw=(20, 0, 0), L=(-0.5, -0.55, 0.2, 0.72), lw=(20, 0, 0), feet=wide(1.18)), ease="inout",
          hold=0.05),
        Cut("Sticks", window=1.5,
            strike=strike("cone", knock="back", power=30, reach=50, angle=55, house="Sticks: guard break"),
            notes="Aim and recast (1.5 s): the Sticks breath from a lunge, a 50-stud cone that breaks guard. Not "
                  "recast: it blows straight ahead."),
        # Sticks: arms swept up for a breath, then a lunge with them thrown back
        K(0.18, S(lt=(12, -10, 0), lt_p=(0, -0.4, 0), ut=(16, -6, 0), head=(8, 0, 0), R=(0.6, 0.75, 0.2, 0.95),
                  rw=(20, 0, 0), L=(-0.6, 0.75, 0.2, 0.95), lw=(20, 0, 0), feet=wide(1.0)), ease="inout", hold=0.05),
        K(0.09, S(lt=(-34, -14, 0), lt_p=(0, -0.65, 0), ut=(-14, -6, 0), head=(26, 10, 0), R=(0.55, -0.2, 0.8, 0.95),
                  L=(-0.55, -0.2, 0.8, 0.95), feet=lunge("L", 1.6)), snap=0.22, hitstop=0.1, hit=(0.0, 0.06),
          sfx=[W + "gale_roar", W + "stick_crack"],
          fx=[FX("cone", anchor="head", length=50, angle=55, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=25, size=4.0, count=36, dur=1.0, color="second", motif="rock"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.12, S(lt=(-26, -10, 0), lt_p=(0, -0.62, 0), ut=(-10, -4, 0), head=(20, 8, 0), R=(0.55, -0.3, 0.6, 0.9),
                  L=(-0.55, -0.3, 0.6, 0.9), feet=lunge("L", 1.55)), ease="inout", hold=0.08),
        Cut("Bricks", window=1.5,
            strike=strike("cone", knock="down", power=40, reach=70, angle=60, knockdown=1.4,
                          house="Bricks: flattens all cover, constructs and summons"),
            motion=hop("VFX_Bound", 4, 0.28),
            notes="Aim and recast (1.5 s): the biggest breath, blown down from the air, a 70-stud cone that flattens "
                  "all cover and knocks down 1.4 s. Not recast: it blows straight ahead."),
        # Bricks: the biggest breath of all, arms high in a V on the toes...
        K(0.25, S(lt=(20, 0, 0), lt_p=(0, 0.05, 0), ut=(22, 0, 0), head=(12, 0, 0), R=(0.5, 0.95, 0.25, 1),
                  L=(-0.5, 0.95, 0.25, 1), feet=tiptoe(0.75)), ease="inout", hold=0.2, tremble=2.8,
          fx=[FX("charge", anchor="head", size=6.0, dur=0.45, color="main"),
              FX("lift", anchor="feet", radius=50, count=34, dur=0.8, color="second")]),
        # ...a bound into the air, blowing down from above...
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, 2.0, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.55, 0.0, 0.8, 1),
                  L=(-0.55, 0.0, 0.8, 1), feet=air(0.6, 0.6), air=True), mark="VFX_Bound"),
        # ...and the gale that flattens everything, landing in a lunge
        K(0.12, S(lt=(-42, 0, 0), lt_p=(0, -0.65, 0), ut=(-16, 0, 0), head=(32, 0, 0), R=(0.5, 0.1, 0.85, 1),
                  rw=(20, 0, 0), L=(-0.5, 0.1, 0.85, 1), lw=(20, 0, 0), feet=lunge("L", 1.8)), ease="in",
          hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate"], sfx=[W + "gale_roar", W + "brick_crumble"],
          fx=[FX("cone", anchor="head", length=70, angle=60, dur=0.9, color="main"),
              FX("burst", anchor="front", dist=30, size=8.0, count=50, dur=1.2, color="accent", motif="rock"),
              FX("debris", anchor="front", dist=30, count=26, size=2.6, dur=1.8),
              FX("ring", anchor="front", dist=35, radius=30, dur=0.9, width=4.0, count=2, color="second"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-38, 0, 0), lt_p=(0, -0.62, 0.35), ut=(-14, 0, 0), head=(30, 0, 0), R=(0.55, 0.15, 0.8, 1),
                 rw=(20, 0, 0), L=(-0.55, 0.15, 0.8, 1), lw=(20, 0, 0), feet=lunge("L", 1.75)), hold=0.4,
          tremble=2.6, mark="SuperArmorEnd@+0.4",
          fx=[FX("cone", anchor="head", length=70, angle=64, dur=0.6, color="second")]),
        Tail("He rises tall and thumps his chest, then drops into the Great Wolf's prowl."),
        K(0.15, S(lt=(-10, 0, 0), lt_p=(0, -0.4, 0), ut=(2, 0, 0), head=(8, 0, 0), R=(0.5, -0.7, 0.15, 0.85),
                  L=(-0.5, -0.7, 0.15, 0.85), feet=lunge("L", 1.3)), ease="inout"),
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-2, 0, 0), R=(-0.35, -0.05, -0.6, 0.42),
                  rw=(20, 0, 0), L=(0.35, -0.05, -0.6, 0.42), lw=(20, 0, 0), feet=wide(0.9)), ease="inout",
          hold=0.3, fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="rock")]),
        K(0.4, PROWL, ease="inout", hold=0.35,
          fx=[FX("zone", anchor="front", dist=30, radius=34, dur=2.0, color="second")]),
        K(0.3, GW, ease="inout"),
    ], notes="On all fours, the 1.2 s howl, the leap into the Great Wolf (2.22 s) and the Straw breath (stage 1, "
             "3.05 s, super armour); recasts, aimed: Sticks from a lunge, Bricks from the air; tail: chest thump, "
             "prowl."),
    strike=strike("cone", knock="back", power=20, reach=35, angle=50, house="Straw: strips every shield"),
    motion=None,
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
      sfx=[W + "sniff"], fx=[FX("charge", anchor="head", size=1.6, dur=0.6, color="accent")]),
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
      tremble=2.2, sfx=[W + "inhale"],
      fx=[FX("charge", anchor="head", size=6.0, dur=1.2, color="main"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.3, color="accent")]),
    # the brick house finally falls: the change. One blow, fists driven down and back
    K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -0.7, 0), ut=(-18, 0, 0), head=(30, 0, 0), R=(0.3, -0.85, 0.4, 0.95),
              rw=(20, 0, 0), L=(-0.3, -0.85, 0.4, 0.95), lw=(20, 0, 0), feet=squat(1.15)), snap=0.2, hitstop=0.25,
      mark=["ModelSwap", "VFX_Awaken"], sfx=[W + "gale_roar", W + "brick_crumble", W + "payoff"],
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
      hold=0.9, tremble=1.6, sfx=[W + "howl"],
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="accent"),
          FX("ring", anchor="head", radius=6, dur=0.9, width=0.8, air=True, color="main"),
          FX("rays", anchor="feet", radius=26, count=7, height=150, dur=2.0, color="accent"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.4, color="accent", motif="star")]),
    # lands in the prowl, ready
    K(0.45, tweak(PROWL, lt_p=(0, -0.7, 0)), ease="in", mark="Land", hold=0.7,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="second"),
          FX("burst", anchor="root", size=2.4, count=18, dur=1.2, color="accent", motif="star")]),
], notes="Curled asleep; a sniff; palms on the brick wall; fists-down inhale; it falls; a V-armed howl; prowl.")

# =========================================================================================== v5 extras
# X outcome: hit while dropping, he plunges into his own boiling pot, yelps out of it in a cloud of steam, hopping and
# shaking a scalded paw, then blows on it (stunned 0.6 s from the splash).
SCALDED_HOP = Extra("ScaldedHop", Clip([
    K(0, S(lt=(10, 0, 8), lt_p=(0, 1.4, 0), ut=(8, 0, 6), head=(-10, 0, 0), R=(0.5, 0.9, 0.2, 0.95),
           L=(-0.55, 0.7, 0.3, 0.9), feet=air(0.5, 0.6), air=True)),
    K(0.14, S(lt=(-10, 0, 0), lt_p=(0, -0.9, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.7, 0.75, -0.1, 0.9),
              L=(-0.7, 0.75, -0.1, 0.9), feet=squat(0.7)), ease="in", mark="Land", hold=0.18, tremble=2.4,
      sfx=[W + "pot_hiss"],
      fx=[FX("burst", anchor="feet", size=4.0, count=30, dur=1.6, color="second", motif="smoke"),
          FX("ring", anchor="feet", radius=6, dur=0.5, width=1.2, color="accent"),
          FX("burst", anchor="root", size=1.8, count=16, dur=0.5, color="accent", motif="spark")]),
    K(0.16, S(lt=(6, -20, 0), lt_p=(0, 0.6, 0), ut=(10, -10, 0), head=(-4, 12, 0), R=(0.6, 0.45, -0.35, 0.75),
              rw=(-35, 0, 0), L=(-0.5, -0.2, -0.4, 0.6), feet=air(0.5, 0.7), air=True), snap=0.1,
      fx=[FX("burst", anchor="front", dist=2, size=3.0, count=20, dur=1.2, color="second", motif="smoke")]),
    K(0.1, S(lt=(4, -24, 0), lt_p=(0, 0.3, 0), ut=(8, -12, 0), head=(-4, 12, 0), R=(0.75, 0.3, -0.25, 0.75),
             rw=(35, 0, 0), L=(-0.5, -0.2, -0.4, 0.6), feet=air(0.5, 0.4), air=True)),
    K(0.14, S(lt=(-4, -18, 0), lt_p=(0, -0.35, 0), ut=(0, -10, 0), head=(-6, 12, 0), R=(0.7, 0.4, -0.3, 0.75),
              rw=(-35, 0, 0), L=(-0.5, -0.25, -0.35, 0.6), feet=stand(0.6)), ease="in", mark="Land"),
    # blowing on the scalded paw, eyes squeezed
    K(0.2, S(lt=(-6, -12, 0), lt_p=(0, -0.35, 0), ut=(-4, -8, 0), head=(-6, 10, 0), R=(-0.55, 0.55, -0.55, 0.5),
             rw=(10, 0, 0), L=(-0.55, -0.45, 0.05, 0.55), feet=stand(0.8)), ease="inout", hold=0.35, tremble=1.2),
    K(0.25, S(lt=(-2, -6, 0), lt_p=(0, -0.28, 0), ut=(0, -4, 0), head=(-4, 6, 0), R=(0.35, -0.7, -0.25, 0.7),
              L=(-0.45, -0.6, -0.05, 0.6), feet=stand(0.7)), ease="inout"),
], notes="X outcome (hit while dropping): into his own boiling pot with a splash and a hiss, hopping out shaking a "
         "scalded paw, then blowing on it: stunned 0.6 s."), "outcome", key="X")

# F form: the Great Wolf's M1, three 15-stud claw sweeps, each bigger and slower than his own rakes.
GREAT_CLAW_1 = Extra("GreatClaw1", Clip([
    K(0.16, S(lt=(-30, -12, 0), lt_p=(0, -0.85, 0), ut=(-12, -34, 0), head=(22, 24, 0), R=(1.0, 0.1, 0.45, 1.0),
              rw=(0, 0, -40), L=(-0.45, -0.85, -0.7, 1.0), lw=(40, 0, 0), feet=wide(1.4)), ease="inout",
      tremble=1.2),
    K(0.1, S(lt=(-36, 12, 0), lt_p=(0, -0.92, 0), ut=(-14, 36, 0), head=(26, -20, 0), R=(-0.95, -0.15, -0.45, 1.0),
             rw=(0, 0, 40), L=(-0.4, -0.9, -0.55, 1.0), lw=(40, 0, 0), feet=wide(1.4)),
      snap=0.2, hitstop=0.1, hit=True, mark="ComboWindow@+0.14",
      fx=claws(0, -1, r=15, dur=0.25) + [FX("burst", anchor="front", dist=10, size=2.0, count=16, dur=0.5,
                                             color="second", motif="dust"),
                                          FX("shake", intensity=0.3, dur=0.2)]),
    K(0.2, S(lt=(-32, 8, 0), lt_p=(0, -0.88, 0), ut=(-12, 24, 0), head=(24, -12, 0), R=(-0.75, -0.4, -0.35, 0.95),
             rw=(0, 0, 20), L=(-0.42, -0.88, -0.6, 1.0), lw=(40, 0, 0), feet=wide(1.4)), ease="inout", hold=0.1),
], notes="Great Wolf M1 1: the right claw sweeps flat across at chest height, 15 studs."), "form", key="F",
    strike=strike("cone", knock="back", power=6, reach=15, angle=150))
GREAT_CLAW_2 = Extra("GreatClaw2", Clip([
    K(0.14, S(lt=(-30, 14, 0), lt_p=(0, -0.85, 0), ut=(-14, 30, 0), head=(24, -14, 0), L=(0.55, -0.8, -0.4, 0.95),
              lw=(40, 0, 0), R=(0.6, -0.4, 0.3, 0.8), rw=(30, 0, 0), feet=wide(1.35)), ease="inout"),
    K(0.1, S(lt=(-8, -14, 0), lt_p=(0, -0.45, 0), ut=(4, -34, 0), head=(6, 20, 0), L=(-0.9, 0.75, -0.35, 1.0),
             lw=(-30, 0, 0), R=(0.55, -0.5, 0.2, 0.8), rw=(30, 0, 0), feet=wide(1.3)),
      snap=0.2, hitstop=0.1, hit=True, mark="ComboWindow@+0.14",
      fx=claws(-50, 1, r=15, dur=0.25) + [FX("burst", anchor="front", dist=8, size=2.0, count=16, dur=0.5,
                                              color="second", motif="rock"),
                                           FX("shake", intensity=0.3, dur=0.2)]),
    K(0.22, S(lt=(-14, -10, 0), lt_p=(0, -0.55, 0), ut=(-2, -26, 0), head=(12, 14, 0), L=(-0.8, 0.45, -0.25, 0.95),
              lw=(-20, 0, 0), R=(0.55, -0.55, 0.1, 0.8), rw=(30, 0, 0), feet=wide(1.3)), ease="inout", hold=0.1),
], notes="Great Wolf M1 2: the left claw rips up and across, low right to high left, 15 studs."), "form", key="F",
    strike=strike("cone", knock="up", power=6, reach=15, angle=150))
GREAT_CLAW_3 = Extra("GreatClaw3", Clip([
    K(0.16, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, -22, 0), head=(20, 10, 0), R=(-0.2, -0.45, -0.65, 0.9),
              L=(-0.75, -0.35, -0.3, 0.95), feet=wide(1.35)), ease="inout", hold=0.06, tremble=1.5),
    K(0.26, S(lt=(-14, 0, 0), lt_p=(0, 0.45, 0), ut=(-6, 8, 0), head=(12, 0, 0), R=(0.95, -0.05, 0.05, 1),
              rw=(0, 0, -30), L=(-0.95, -0.05, 0.05, 1), lw=(0, 0, 30), feet=air(0.7, 0.4), air=True), spin=360,
      ease="inout", hitstop=0.14, hit=True,
      fx=claws(0, 1, r=15, dur=0.3) + claws(4, 1, r=13, dur=0.3, color="second", delay=0.08) +
      [FX("ring", anchor="feet", radius=15, dur=0.5, width=2.0, color="main"),
       FX("burst", anchor="root", size=3.0, count=24, dur=0.7, color="second", motif="dust"),
       FX("shake", intensity=0.5, dur=0.3)]),
    K(0.14, S(lt=(-34, 0, 0), lt_p=(0, -0.9, 0), ut=(-14, 0, 0), head=(26, 0, 0), R=(0.8, -0.6, -0.2, 1),
              L=(-0.8, -0.6, -0.2, 1), feet=wide(1.4)), ease="in", mark="Land", hold=0.2),
], notes="Great Wolf M1 3: both claws flung wide in a full spin, a 15-stud ring, ending low."), "form", key="F",
    strike=strike("circle", knock="back", power=12, radius=15))
# F form: the Great Wolf at rest, his run and his jump, at the big scale.
GREAT_IDLE = Extra("GreatIdle", Clip([
    K(0, GW),
    K(0.6, tweak(GW, ut=(-8, 14, 0), head=(12, -20, 0), lt_p=(0, -0.58, 0), R=(0.6, -0.7, -0.4, 0.9)),
      ease="inout", hold=0.15),
    K(0.6, tweak(GW, ut=(-12, -14, 0), head=(16, 20, 0), lt_p=(0, -0.6, 0), L=(-0.6, -0.7, -0.4, 0.9)),
      ease="inout", hold=0.15),
    K(0.5, GW, ease="inout"),
], loop=True, notes="Great Wolf idle: huge and hunched, claws hanging open, shoulders heaving, the head swinging."),
    "form", key="F")
GREAT_RUN = Extra("GreatRun", Clip([
    K(0, S(lt=(-28, 0, 0), lt_p=(0, 0.25, 0), ut=(-12, 4, 0), head=(22, 0, 0), R=(0.55, -0.6, -0.3, 0.85),
           L=(-0.55, -0.5, 0.05, 0.85), feet=air(0.5, 0.8), air=True)),
    K(0.17, S(lt=(-34, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, 10, 0), head=(26, -8, 0), R=(0.55, -0.35, 0.55, 0.9),
              L=(-0.5, -0.8, -0.6, 0.95), lw=(40, 0, 0), feet=lunge("R", 1.4, w=0.6)), ease="in", hold=0.06,
      mark="Footstep", sfx=[W + "footfall"]),
    K(0.17, S(lt=(-28, 0, 0), lt_p=(0, 0.25, 0), ut=(-12, -4, 0), head=(22, 0, 0), R=(0.55, -0.5, 0.05, 0.85),
              L=(-0.55, -0.6, -0.3, 0.85), feet=air(0.5, 0.8), air=True), ease="out"),
    K(0.17, S(lt=(-34, 0, 0), lt_p=(0, -0.6, 0), ut=(-14, -10, 0), head=(26, 8, 0), L=(-0.55, -0.35, 0.55, 0.9),
              R=(0.5, -0.8, -0.6, 0.95), rw=(40, 0, 0), feet=lunge("L", 1.4, w=0.6)), ease="in", hold=0.06,
      mark="Footstep", sfx=[W + "footfall"]),
    K(0.17, S(lt=(-28, 0, 0), lt_p=(0, 0.25, 0), ut=(-12, 4, 0), head=(22, 0, 0), R=(0.55, -0.6, -0.3, 0.85),
              L=(-0.55, -0.5, 0.05, 0.85), feet=air(0.5, 0.8), air=True), ease="out"),
], loop=True, notes="Great Wolf run: a bounding lope, low and long, the arms reaching like forelegs, heavy footfalls."),
    "form", key="F")
GREAT_JUMP = Extra("GreatJump", Clip([
    K(0.18, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(26, 0, 0), R=(0.55, -0.7, 0.45, 0.95),
              L=(-0.55, -0.7, 0.45, 0.95), feet=squat(1.15)), ease="inout", hold=0.05),
    K(0.12, S(lt=(10, 0, 0), lt_p=(0, 2.2, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.7, 0.85, -0.3, 1),
              L=(-0.7, 0.85, -0.3, 1), feet=air(0.5, 0.3), air=True), snap=0.1, mark="VFX_Jump",
      fx=[FX("burst", anchor="feet", size=3.0, count=20, dur=0.7, color="second", motif="dust")]),
    K(0.3, S(lt=(-14, 0, 0), lt_p=(0, 3.2, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.6, -0.1, -0.6, 0.85),
             L=(-0.6, -0.1, -0.6, 0.85), legs=TUCK, feet=air(0.5, 1.0), air=True), ease="out"),
    K(0.25, S(lt=(-20, 0, 0), lt_p=(0, 1.2, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(0.75, -0.4, -0.5, 0.95),
              L=(-0.75, -0.4, -0.5, 0.95), feet=air(0.6, 0.2), air=True), ease="in"),
    K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.95, 0), ut=(-16, 0, 0), head=(28, 0, 0), R=(0.6, -0.85, -0.45, 1),
             L=(-0.6, -0.85, -0.45, 1), feet=squat(1.25)), ease="in", mark="Land", sfx=[W + "footfall"],
      fx=[FX("ring", anchor="feet", radius=14, dur=0.6, width=2.4, color="second"),
          FX("debris", anchor="feet", count=12, size=1.6, dur=1.0),
          FX("shake", intensity=0.6, dur=0.35)]),
    K(0.3, GW, ease="inout", hold=0.1),
], notes="Great Wolf jump and land: a deep crouch, a huge leap with the legs tucked, a ground-shaking landing."),
    "form", key="F")

# Passive, Grandmother's Nightcap: after 6 s calm he wears her nightcap and shawl, a hunched idle and a shuffling walk.
GRANNY_IDLE = Extra("GrannyIdle", Clip([
    K(0, GRANNY, sfx=[W + "granny_hum"]),
    K(0.7, tweak(GRANNY, lt=(-12, -4, -6), head=(-4, 6, -12), R=(-0.3, -0.3, -0.58, 0.45),
                 L=(0.3, -0.32, -0.58, 0.45)), ease="inout", hold=0.3),
    K(0.7, GRANNY, ease="inout", hold=0.3),
], loop=True, notes="Disguise idle: a frail old woman, hunched, paws clasped at the belly, head tilting side to side."),
    "passive")
_SHUFFLE = dict(ut=(-26, 0, 0), R=(0.32, -0.1, 0.5, 0.5), rw=(0, 0, 0), L=(0.02, 0.28, -0.3, 0.38), lw=(-30, 0, 0))
GRANNY_WALK = Extra("GrannyWalk", Clip([
    K(0, S(lt=(-26, 6, -7), head=(-8, -6, 12), lt_p=(0, -0.42, 0),
           feet={"R": (0.35, -0.25, 0), "L": (-0.35, 0.2, 0)}, **_SHUFFLE)),
    K(0.25, S(lt=(-24, 0, 0), head=(-4, 0, 4), lt_p=(0, -0.36, 0),
              feet={"R": (0.35, 0.0, 0), "L": (-0.35, -0.05, 0.18, -10)}, **_SHUFFLE), ease="inout"),
    K(0.25, S(lt=(-26, -6, 7), head=(-8, 6, -12), lt_p=(0, -0.42, 0),
              feet={"R": (0.35, 0.2, 0), "L": (-0.35, -0.25, 0)}, **_SHUFFLE), ease="inout", mark="Footstep"),
    K(0.25, S(lt=(-24, 0, 0), head=(-4, 0, -4), lt_p=(0, -0.36, 0),
              feet={"R": (0.35, -0.05, 0.18, -10), "L": (-0.35, 0.0, 0)}, **_SHUFFLE), ease="inout"),
    K(0.25, S(lt=(-26, 6, -7), head=(-8, -6, 12), lt_p=(0, -0.42, 0),
              feet={"R": (0.35, -0.25, 0), "L": (-0.35, 0.2, 0)}, **_SHUFFLE), ease="inout", mark="Footstep"),
], loop=True, notes="Disguise walk: bent double and waddling hip to hip, a paw pressed to the small of the back, the "
                    "other clutching the shawl closed at the throat, short shuffling steps."), "passive")

# Signature body tell at 3 Huff (upper body, over walking): the chest stays swollen, shoulders up, the breath held.
SWOLLEN_CHEST = Extra("SwollenChest", Clip([
    K(0, S(lt=(6, 0, 0), ut=(24, 0, 0), head=(14, 0, 0), R=(0.72, -0.3, 0.05, 0.75), rw=(0, 0, -20),
           L=(-0.72, -0.3, 0.05, 0.75), lw=(0, 0, 20), feet=stand(0.7))),
    K(0.6, S(lt=(8, 0, 0), ut=(30, 0, 0), head=(18, 0, 0), R=(0.8, -0.22, 0.1, 0.78), rw=(0, 0, -25),
             L=(-0.8, -0.22, 0.1, 0.78), lw=(0, 0, 25), feet=stand(0.7)), ease="inout", hold=0.1, tremble=1.0),
    K(0.6, S(lt=(6, 0, 0), ut=(24, 0, 0), head=(14, 0, 0), R=(0.72, -0.3, 0.05, 0.75), rw=(0, 0, -20),
             L=(-0.72, -0.3, 0.05, 0.75), lw=(0, 0, 20), feet=stand(0.7)), ease="inout"),
], loop=True, mask="upper", notes="At 3 Huff (upper body loop): the chest stays swollen with the held breath, shoulders "
                                  "up, arms pushed out from the sides."), "overlay")

# V: the swallow (1.2 s, the Spit recast's window): cheeks full, leaning back, rubbing his bulging belly as it rumbles.
SWALLOW = Extra("Swallow", Clip([
    K(0, S(lt=(14, 0, 0), lt_p=(0, -0.45, 0), ut=(16, 0, 0), head=(-14, 0, 0), R=(0.2, -0.2, -0.55, 0.5),
           L=(-0.25, -0.5, -0.5, 0.5), feet=wide(1.0)), sfx=[W + "belly_rumble"]),
    K(0.3, S(lt=(16, 0, 8), lt_p=(0, -0.48, 0), ut=(18, 0, 6), head=(-16, 0, -8), R=(0.3, -0.45, -0.5, 0.5),
             L=(-0.1, -0.25, -0.6, 0.5), feet=wide(1.0)), ease="inout", tremble=1.2),
    K(0.3, S(lt=(16, 0, -8), lt_p=(0, -0.48, 0), ut=(18, 0, -6), head=(-16, 0, 8), R=(0.1, -0.25, -0.6, 0.5),
             L=(-0.3, -0.45, -0.5, 0.5), feet=wide(1.0)), ease="inout", tremble=1.2),
    K(0.3, S(lt=(14, 0, 0), lt_p=(0, -0.45, 0), ut=(16, 0, 0), head=(-14, 0, 0), R=(0.2, -0.2, -0.55, 0.5),
             L=(-0.25, -0.5, -0.5, 0.5), feet=wide(1.0)), ease="inout"),
], loop=True, notes="V swallow (up to 1.2 s, aim the Spit): leaning back with full cheeks, rubbing the rumbling belly "
                    "in circles, rocking."), "loop", key="V")

KIT = Kit("The Big Bad Wolf", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SCALDED_HOP, GREAT_CLAW_1, GREAT_CLAW_2, GREAT_CLAW_3, GREAT_IDLE, GREAT_RUN, GREAT_JUMP,
                  GRANNY_IDLE, GRANNY_WALK, SWOLLEN_CHEST, SWALLOW],
          notes="v5: Z re-timed with the inhale as the hold; X drop at 1.3 s with the pot outcome; C with the Sticks and "
                "Bricks recasts; V with the aimed Spit; F with the Sticks and Bricks breaths as aimed recasts; the "
                "Great Wolf form clips, the grandmother disguise and the 3-Huff swollen chest.")
