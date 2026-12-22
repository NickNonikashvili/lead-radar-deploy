"""Rumpelstiltskin (Fable, bare-handed): the little bargainer of the mill. Hunched, hopping, stamping, gleeful.

v5: The Three Prices - every hit signs a golden contract (Necklace, Ring, Promise) over the target's head, and each
move is cut so the bargain is a choice: sign now, collect later.
  M1   gold-thread lashes: an overhead whip-crack on one leg, a low backhand lash with the left hand, a hopping
       double crack with both hands that lands in a stamp, and the finisher: a two-handed spindle jab that signs.
  Z    Whirr, Whirr, Whirr: he plops down at a phantom spinning wheel and cranks it round, springs up and fires three
       gold threads in a sweep | recast on hit "Wind It In": he snatches the threads and winds them round his fist,
       reeling the target 8 studs | tail: hops on one leg cackling, a hand on his belly.
  X    A Bigger Room Every Night: squats to grab a bale, heaves it up over his head on wobbling legs, throws it like a
       throw-in, spreads his arms 'bigger!' as the straw room bursts up | recast "Turn to Gold!": he snaps his fists
       shut and the straw flashes to gold round everyone still inside | tail: rubs his hands, points at his room.
  C    Give Me What You Promised: pulls the ledger from his coat and flicks it open, runs a finger down it, grabs every
       gold thread in both fists and hauls (the yank) | recast "Ka-Ching!": hand over hand, a second haul and a clap
       that cashes the contracts in | tail: a hat-tip bow.
  V    By Morning, All Was Gold: stamps and points; the wheel rises; he cranks its giant handle round and pirouettes
       with the threads | recast "The Last Turn": a leap into a sideways heel-click as the wheel makes its last turn
       | tail: lands in a gleeful 'ta-da'.
  F    Little Does My Lady Dream: kneels to kindle the gold campfire and blows on it, hops round it on one leg and the
       other, spins, sings with a hand at his mouth as the letters fall (super armour) | recast "Stamp!": leaps high
       and stamps so hard he sinks into the floor, pops out | tail: a low bow.
  Awaken  The Name Nobody Guessed: squatting, finger on chin, guessing; the giggle builds into hops; a 720 leap in a
       whirlwind of gold thread (ModelSwap); he strokes his new golden beard, bows, wags a finger: not that name.
  Extras  Guessed (outcome: his name is guessed; he stamps clean through the floor and pops up stuck to the knees),
       Whirl (passive: an M1 passes through his whirl of straw; upper body), Pocket (overlay: a contract takes its
       price and he pockets it; upper body).
"""
from powers_v4_lib import *  # noqa: F401,F403

SND = "rumpelstiltskin/"


def snd(name, delay=0.0):
    return SFX(SND + name, delay=delay) if delay else SND + name


# his impish crouch: hunched, hands rubbing at his chest
IMP = S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(-0.2, -0.15, -0.65, 0.5),
        rw=(0, 0, 70), L=(0.2, -0.15, -0.65, 0.5), lw=(0, 0, -70), feet=wide(0.8))

# =========================================================================================== M1: gold-thread lashes
M1 = [
    # 1. overhead whip-crack, right hand, tipping forward onto his left foot with the right heel kicked up
    Clip([
        K(0.14, S(lt=(10, 14, 0), lt_p=(0, -0.3, 0), ut=(10, 8, 0), head=(-6, 0, 0), R=(0.6, 0.6, 0.4, 0.85),
                  rw=(0, 0, 0), L=(-0.4, -0.3, -0.7, 0.75), lw=(0, 0, 0), feet=stand(0.6))),
        K(0.09, S(lt=(-26, -6, 0), lt_p=(0, -0.35, 0), ut=(-16, -4, 0), head=(18, 0, 0), R=(0.15, -0.35, -0.95, 1),
                  rw=(-55, 0, 0), L=(-0.7, -0.2, 0.4, 0.8), lw=(0, 0, 0),
                  feet={"L": (-0.45, -0.45, 0), "R": (0.5, 0.85, 0.65, -30)}),
          snap=0.22, hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[snd("thread")],
          fx=[FX("slash", anchor="root", radius=14, arc=60, tilt=88, spin=-1, width=0.6, dur=0.22, color="main",
                 particles=True, fly=4),
              FX("burst", anchor="front", dist=14, size=1.2, count=10, dur=0.4, color="main", motif="spark")]),
        K(0.16, S(lt=(-20, -6, 0), lt_p=(0, -0.35, 0), ut=(-12, -4, 0), head=(14, 0, 0), R=(0.15, -0.5, -0.85, 0.95),
                  rw=(-30, 0, 0), L=(-0.7, -0.3, 0.35, 0.8), lw=(0, 0, 0),
                  feet={"L": (-0.45, -0.45, 0), "R": (0.5, 0.8, 0.5, -25)}), hold=0.08),
    ], notes="Overhead whip-crack of gold thread, tipping forward on one foot."),
    # 2. low backhand lash with the left hand, flat across from his right hip
    Clip([
        K(0.13, S(lt=(-18, -8, 0), lt_p=(0, -0.75, 0), ut=(-8, -30, 0), head=(10, 20, 0), L=(0.6, -0.45, -0.35, 0.8),
                  lw=(0, 0, 0), R=(0.6, -0.4, 0.3, 0.8), rw=(0, 0, 0), feet=wide(0.95))),
        K(0.08, S(lt=(-22, 10, 0), lt_p=(0, -0.85, 0), ut=(-8, 34, 0), head=(10, -20, 0), L=(-0.9, -0.2, -0.45, 1),
                  lw=(0, 0, 50), R=(0.65, -0.3, 0.35, 0.8), rw=(0, 0, 0), feet=wide(0.95)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[snd("thread")],
          fx=[FX("slash", anchor="root", radius=14, arc=120, tilt=-6, spin=1, width=0.6, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=10, size=1.0, count=10, dur=0.4, color="main", motif="leaf")]),
        K(0.16, S(lt=(-18, 8, 0), lt_p=(0, -0.8, 0), ut=(-6, 28, 0), head=(8, -16, 0), L=(-0.85, -0.35, -0.35, 0.95),
                  lw=(0, 0, 30), R=(0.6, -0.35, 0.3, 0.8), rw=(0, 0, 0), feet=wide(0.95)), hold=0.1),
    ], notes="Low backhand lash with the left hand, from his right hip across to the left."),
    # 3. a hop with both hands cocked behind his head, landing in a stamp as both threads crack down at his sides
    Clip([
        K(0.15, S(lt=(12, 0, 0), lt_p=(0, 0.9, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.55, 0.55, 0.45, 0.85),
                  rw=(0, 0, 0), L=(-0.55, 0.55, 0.45, 0.85), lw=(0, 0, 0), feet=air(0.4, 0.8), air=True),
          ease="inout"),
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.6, -0.45, -0.65, 1),
                 rw=(-50, 0, 0), L=(-0.6, -0.45, -0.65, 1), lw=(-50, 0, 0), feet=squat(0.85)),
          ease="in", snap=0.15, hitstop=0.07, hit=True, mark=["Land", "ComboWindow@+0.1"], sfx=[snd("thread")],
          fx=[FX("slash", anchor="root", radius=12, arc=70, tilt=80, spin=-1, width=0.6, dur=0.22, color="main"),
              FX("slash", anchor="root", radius=12, arc=70, tilt=-80, spin=1, width=0.6, dur=0.22, color="main"),
              FX("ring", anchor="feet", radius=6, dur=0.35, width=0.8, color="second")]),
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.6, -0.55, -0.5, 0.95),
                  rw=(-30, 0, 0), L=(-0.6, -0.55, -0.5, 0.95), lw=(-30, 0, 0), feet=squat(0.85)), hold=0.08),
    ], notes="A hop, both hands cocked behind the head, landing in a stamp as two threads crack down."),
    # 4. finisher: the spindle jab, both hands clasped on it, a long low lunge, then a signing flourish
    Clip([
        K(0.14, S(lt=(-6, -24, 0), lt_p=(0, -0.7, 0), ut=(-4, -16, 0), head=(6, 20, 0), R=(0.35, -0.45, 0.35, 0.62),
                  rw=(0, 0, 0), L=(0.45, -0.4, 0.15, 0.62), lw=(0, 0, 0), feet=lunge("R", 0.8)), hold=0.05,
          fx=[FX("charge", anchor="hands", size=1.2, dur=0.3, color="main")]),
        K(0.08, S(lt=(-36, 8, 0), lt_p=(0, -0.85, 0), ut=(-12, 8, 0), head=(26, 0, 0), R=(0.05, -0.25, -1, 1),
                  rw=(-20, 0, 0), L=(0.15, -0.25, -1, 0.95), lw=(-20, 0, 0), feet=lunge("R", 1.6)),
          snap=0.2, hitstop=0.08, hit=True, mark="ComboWindow@+0.1", sfx=[snd("sign")],
          fx=[FX("beam", anchor="hands", length=14, width=1.2, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=10, size=1.8, count=16, dur=0.6, color="main", motif="glyph")]),
        K(0.14, S(lt=(-20, 8, 0), lt_p=(0, -0.7, 0), ut=(-6, 6, 0), head=(10, 0, 0), R=(0.35, 0.35, -0.85, 0.9),
                  rw=(-20, 0, 0), L=(-0.3, -0.5, -0.5, 0.7), lw=(0, 0, 0), feet=lunge("R", 1.4)), snap=0.1,
          fx=[FX("burst", anchor="front", dist=6, size=1.6, count=12, dur=0.8, color="second", motif="card")]),
        K(0.12, S(lt=(-18, 8, 0), lt_p=(0, -0.7, 0), ut=(-4, 6, 0), head=(8, 0, 0), R=(0.3, -0.1, -0.9, 0.9),
                  rw=(-20, 0, 0), L=(-0.3, -0.5, -0.5, 0.7), lw=(0, 0, 0), feet=lunge("R", 1.4)), hold=0.12),
    ], notes="Two-handed spindle jab on a long lunge, then a signing flourish in the air."),
]


# =========================================================================================== Z: Whirr, Whirr, Whirr
# Stage 1: he plops down at the wheel, cranks it round, springs up and fires three threads 0.15 s apart, sweeping
# them. Recast on hit "Wind It In": the threads wound round his fist reel the target 8 studs. Tail: the cackle.
CRANK_LEGS = SEATED
Z = Move(
    tap=Clip([
        # he plops down on a phantom stool; the wheel of straw-yellow light flickers up beside him (the warning)
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -1.6, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.5, -0.2, -0.7, 0.8),
                 rw=(0, 0, 0), L=(-0.2, -0.3, -0.8, 0.7), lw=(0, 0, 0), legs=CRANK_LEGS), ease="in",
          fx=[FX("hero", shape="emblem", species="gear", anchor="front", dist=3, size=9, strike=0.3, dur=2.0,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=6, dur=0.4, width=0.8, color="main")]),
        # whirr: the crank goes round once
        K(0.08, S(lt=(-4, 0, 0), lt_p=(0, -1.6, 0), ut=(-4, -6, 0), head=(6, 0, 0), R=(0.5, 0.5, -0.65, 0.85),
                  rw=(0, 0, 0), L=(-0.2, -0.3, -0.8, 0.7), lw=(0, 0, 0), legs=CRANK_LEGS), ease="linear",
          sfx=[snd("whirr")]),
        K(0.08, S(lt=(-10, 0, 0), lt_p=(0, -1.6, 0), ut=(-10, 0, 0), head=(6, 0, 0), R=(0.45, 0.0, -0.95, 1),
                  rw=(0, 0, 0), L=(-0.2, -0.3, -0.8, 0.7), lw=(0, 0, 0), legs=CRANK_LEGS), ease="linear"),
        K(0.08, S(lt=(-6, 0, 0), lt_p=(0, -1.6, 0), ut=(-6, 6, 0), head=(6, 0, 0), R=(0.45, -0.55, -0.6, 0.9),
                  rw=(0, 0, 0), L=(-0.2, -0.3, -0.8, 0.7), lw=(0, 0, 0), legs=CRANK_LEGS), ease="linear",
          fx=[FX("burst", anchor="front", dist=3, size=1.6, count=12, dur=0.5, color="main", motif="star")]),
        K(0.08, S(lt=(-2, 0, 0), lt_p=(0, -1.6, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.6, -0.2, -0.35, 0.7),
                  rw=(0, 0, 0), L=(-0.2, -0.3, -0.8, 0.7), lw=(0, 0, 0), legs=CRANK_LEGS), ease="linear"),
        # and round again, hunched over it (the hold loop lives here)
        K(0.08, S(lt=(-8, 0, 0), lt_p=(0, -1.6, 0), ut=(-8, -6, 0), head=(10, 0, 0), R=(0.5, 0.5, -0.65, 0.85),
                  rw=(0, 0, 0), L=(-0.2, -0.3, -0.8, 0.7), lw=(0, 0, 0), legs=CRANK_LEGS), ease="linear",
          label="gather", hold=0.04, tremble=1.0, sfx=[snd("whirr")]),
        K(0.07, S(lt=(-12, 0, 0), lt_p=(0, -1.6, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.45, 0.0, -0.95, 1),
                  rw=(0, 0, 0), L=(-0.2, -0.3, -0.8, 0.7), lw=(0, 0, 0), legs=CRANK_LEGS), ease="linear",
          fx=[FX("burst", anchor="front", dist=3, size=2.0, count=16, dur=0.5, color="main", motif="star")]),
        # whirr! he springs up off the stool and fires three threads, 0.15 s apart, sweeping them right to left
        K(0.15, S(lt=(-14, -14, 0), lt_p=(0, -0.45, 0), ut=(-6, -12, 0), head=(6, 10, 0), R=(0.45, 0.05, -0.9, 1),
                  rw=(-40, 0, 0), L=(-0.6, -0.3, 0.3, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.3)),
          ease="inout", snap=0.15, hitstop=0.04, hit=True, label="release", mark="Release",
          sfx=[snd("thread"), snd("thread", 0.15), snd("thread", 0.3)],
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=35, speed=210, trail=True, impact=True,
                 color="main"),
              FX("projectile", anchor="hand_r", size=2.8, range=35, speed=210, trail=True, impact=True,
                 color="main", delay=0.15),
              FX("projectile", anchor="hand_r", size=2.8, range=35, speed=210, trail=True, impact=True,
                 color="main", delay=0.3),
              FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.5, color="core", motif="star")]),
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 2, 0), head=(6, 0, 0), R=(0.05, 0.05, -1, 1),
                 rw=(-40, 0, 0), L=(-0.6, -0.3, 0.3, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.3)), hit=True),
        K(0.1, S(lt=(-14, 14, 0), lt_p=(0, -0.45, 0), ut=(-6, 14, 0), head=(6, -10, 0), R=(-0.4, 0.05, -0.9, 1),
                 rw=(-40, 0, 0), L=(-0.6, -0.3, 0.3, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.3)), hit=(0.0, 0.08),
          hold=0.08,
          fx=[FX("cone", anchor="front", dist=1, length=35, angle=40, dur=0.45, color="main")]),
        Cut("Wind It In", window=0.6, on_hit=True,
            strike=strike("line", knock="pull", power=4, reach=35, width=5),
            notes="Only if a thread connected: he snatches the three threads in both fists and winds them round his "
                  "fist, reeling the target 8 studs toward him (0.4 s stagger, tier 1). Skip it to leave them at "
                  "range with their new contract."),
        # he snatches all three threads out of the air in both fists...
        K(0.08, S(lt=(-16, 0, 0), lt_p=(0, -0.5, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.1, 0.0, -1, 1),
                  rw=(-20, 0, 0), L=(-0.1, 0.0, -1, 1), lw=(-20, 0, 0), feet=lunge("L", 1.3)), snap=0.12,
          fx=[FX("tether", anchor="hands", dist=35, width=1.0, dur=0.3, color="main", hand=True)]),
        # ...and yanks them back to his chest: reeled in
        K(0.1, S(lt=(16, 0, 0), lt_p=(0, -0.55, 0.3), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.2, -0.1, -0.45, 0.45),
                 rw=(0, 0, 0), L=(-0.2, -0.1, -0.45, 0.45), lw=(0, 0, 0), feet=lunge("L", 1.4)),
          snap=0.2, hitstop=0.1, hit=True, mark="Release", sfx=[snd("reel")],
          fx=[FX("tether", anchor="hands", dist=30, width=1.6, dur=0.5, color="main", hand=True),
              FX("burst", anchor="front", dist=8, size=2.0, count=16, dur=0.6, color="main", motif="star"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # winding: the right fist loops round the left, the thread wrapping his knuckles
        K(0.1, S(lt=(12, 0, 0), lt_p=(0, -0.5, 0.25), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.0, 0.1, -0.6, 0.5),
                 rw=(0, 0, 0), L=(-0.2, -0.1, -0.45, 0.45), lw=(0, 0, 0), feet=lunge("L", 1.4)), ease="inout"),
        K(0.1, S(lt=(12, 0, 0), lt_p=(0, -0.5, 0.25), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.2, -0.2, -0.4, 0.45),
                 rw=(0, 0, 0), L=(-0.2, -0.1, -0.45, 0.45), lw=(0, 0, 0), feet=lunge("L", 1.4)), ease="inout",
          hold=0.04),
        Tail("He cackles, hopping on one leg, a hand on his belly, leaning back."),
        K(0.22, S(lt=(16, -10, 0), lt_p=(0, 0.5, 0), ut=(12, -6, 0), head=(-16, 0, 0), R=(0.6, 0.55, -0.4, 0.85),
                  rw=(0, 0, 0), L=(0.3, -0.45, -0.5, 0.5), lw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R"),
                  air=True), ease="inout", hold=0.12, tremble=1.5,
          fx=[FX("burst", anchor="root", size=2.0, count=16, dur=1.4, color="main", motif="star")]),
        K(0.22, S(lt=(18, 10, 0), lt_p=(0, -0.2, 0), ut=(14, 6, 0), head=(-18, 0, 0), R=(0.6, 0.4, -0.4, 0.85),
                  rw=(0, 0, 0), L=(0.3, -0.45, -0.5, 0.5), lw=(0, 0, 0), feet=one_leg("L", 1.0),
                  legs=knee_lift("R", hip=70, knee=-80)), ease="in", hold=0.35, tremble=1.8),
    ], notes="Plops down at the wheel and cranks it round, springs up and fires three threads in a sweep (stage 1); "
             "recast on hit: winds them round his fist and reels the target in; tail: cackles on one leg."),
    strike=strike("line", knock="none", power=8, reach=35, width=5),
    # hold: the three threads wound into one bobbin, lobbed 45 studs: a 10-stud gold tangle that signs and slows 30%
    release_strike=strike("circle", knock="none", power=6, radius=10, centre=45),
    hold_fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="front", dist=3, radius=5, dur=0.4, width=0.6, air=True, loop=True, color="main")],
)

# =========================================================================================== X: A Bigger Room Every Night
# Stage 1: the bale heaved overhead and thrown 40 studs; arms flung wide 'bigger!' as the straw room bursts up.
# Recast "Turn to Gold!": he snaps his fists shut and the straw flashes to gold (the stun). Tail: rubs hands, points.
X = Move(
    tap=Clip([
        # he squats to grab the bale
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.3, -0.8, -0.45, 0.95),
                  rw=(0, 0, 0), L=(-0.3, -0.8, -0.45, 0.95), lw=(0, 0, 0), feet=squat(0.95)), ease="inout",
          fx=[FX("burst", anchor="hands", size=1.4, count=12, dur=0.6, color="main", motif="leaf")]),
        # up to his chest, legs wobbling
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.55, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.3, 0.1, -0.75, 0.7),
                  rw=(0, 0, 0), L=(-0.3, 0.1, -0.75, 0.7), lw=(0, 0, 0), feet=wide(0.85)), ease="inout"),
        # and over his head: gather, staggering under it
        K(0.16, S(lt=(10, 0, 6), lt_p=(-0.2, -0.45, 0), ut=(8, 0, 4), head=(-10, 0, 0), R=(0.35, 0.82, -0.2, 0.88),
                  rw=(0, 0, 0), L=(-0.35, 0.82, -0.2, 0.88), lw=(0, 0, 0), feet=wide(0.85)), ease="inout",
          label="gather", hold=0.12, tremble=2.0,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.5, color="main")]),
        # the throw-in: both arms whip it forward 40 studs, he skips onto his front foot
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, -0.55, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.3, 0.2, -0.95, 1),
                 rw=(-40, 0, 0), L=(-0.3, 0.2, -0.95, 1), lw=(-40, 0, 0), feet=lunge("L", 1.5)),
          snap=0.2, label="release", mark="Release",
          fx=[FX("projectile", anchor="hands", size=5.0, range=40, speed=80, lob=True, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hands", size=1.6, count=14, dur=0.6, color="main", motif="leaf")]),
        # 'bigger!': arms flung wide on tiptoe as the straw room bursts up round them (the glowing 0.6 s warning)
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(1, 0.15, -0.15, 1),
                 rw=(0, 0, 80), L=(-1, 0.15, -0.15, 1), lw=(0, 0, -80), feet=tiptoe(0.6)), snap=0.1, hold=0.1,
          hitstop=0.04, hit=(0.0, 0.1), sfx=[snd("straw")],
          fx=[FX("spikes", anchor="front", dist=40, pattern="ring", length=14, count=10, height=8, dur=1.4,
                 color="main"),
              FX("zone", anchor="front", dist=40, radius=14, dur=2.6, color="main"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.0, color="main", motif="leaf")]),
        Cut("Turn to Gold!", window=1.2,
            strike=strike("circle", knock="none", power=8, radius=14, centre=40),
            notes="Accepted from 0.6 s after the room lands (the straw glows first: the counterplay). He snaps his "
                  "fists shut and every strand flashes to gold: everyone still inside is wrapped in a sheaf (0.8 s "
                  "stun, tier 3) and signed. Untouched, the straw turns gold by itself as the window closes."),
        # he snaps both fists shut and hauls them in: every strand flashes to gold and wraps the trapped
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.3, -0.05, -0.55, 0.5),
                 rw=(0, 0, 0), L=(-0.3, -0.05, -0.55, 0.5), lw=(0, 0, 0), feet=wide(0.9)),
          snap=0.2, hitstop=0.16, hit=True, sfx=[snd("gold")],
          fx=[FX("flash", intensity=0.35, dur=0.15, color="main"),
              FX("burst", anchor="front", dist=40, size=5.5, count=46, dur=1.4, color="core", motif="star"),
              FX("ring", anchor="front", dist=40, radius=14, dur=0.6, width=2.4, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.12, tweak(IMP, R=(-0.1, -0.1, -0.65, 0.5), L=(0.3, -0.2, -0.6, 0.5)), ease="inout", hold=0.04),
        Tail("He rubs his hands together greedily, then points a crooked finger at his golden room."),
        K(0.14, tweak(IMP, R=(-0.3, -0.2, -0.6, 0.5), L=(0.1, -0.1, -0.65, 0.5)), ease="inout"),
        K(0.14, tweak(IMP, R=(-0.1, -0.1, -0.65, 0.5), L=(0.3, -0.2, -0.6, 0.5)), ease="inout", hold=0.12),
        K(0.2, S(lt=(-8, -10, 0), lt_p=(0, -0.55, 0), ut=(-6, -8, 0), head=(6, 10, 0), R=(0.3, 0.05, -0.95, 0.95),
                 rw=(-20, 0, 0), L=(-0.35, -0.85, 0.05, 0.85), lw=(0, 0, 0), feet=wide(0.8)), snap=0.1, hold=0.35,
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=1.8, color="main", motif="leaf")]),
    ], notes="Squats for the bale, heaves it overhead, throws it in, arms wide 'bigger!' as the room bursts up "
             "(stage 1); recast: fists shut, the straw turns to gold; tail: rubs his hands and points."),
    # stage 1: the bursting straw walls (tier 1, the 25% slow); the gold turn is the Cut's strike
    strike=strike("circle", knock="none", power=3, radius=14, centre=40),
    # hold: Out the Window on a Cooking Spoon: he flies 40 studs where he aims, dropping a small 10-stud straw room
    # where he took off (no damage)
    release_strike=strike("circle", knock="none", power=0, radius=10, damage=False),
    release_motion=leap("Release", "TailStart", 40, 10),
    hold_fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=4, dur=0.4, loop=True, color="main", motif="leaf")],
)

# =========================================================================================== C: Give Me What You Promised
# Stage 1: the ledger flicked open, a finger down the names, every signed foe yanked 10 studs in by their thread.
# Recast "Ka-Ching!": hand over hand and a clap that cashes the contracts in. Tail: the hat-tip bow.
C = Move(
    tap=Clip([
        # a hand into his coat for the ledger
        K(0.16, S(lt=(-6, 10, 0), lt_p=(0, -0.45, 0), ut=(-4, 10, 0), head=(-10, -10, 0), R=(-0.55, 0.05, -0.5, 0.5),
                  rw=(0, 0, 0), L=(-0.4, -0.5, -0.5, 0.6), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.04),
        # flick: the parchment unrolls, top held high in the left hand, the bottom flung down by the right
        K(0.1, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.3, -0.75, -0.55, 0.95),
                 rw=(-30, 0, 0), L=(-0.3, 0.72, -0.6, 0.85), lw=(0, 0, 0), feet=stand(0.6)), snap=0.18,
          sfx=[snd("ledger")],
          fx=[FX("burst", anchor="front", dist=3, size=2.4, count=20, dur=1.2, color="main", motif="card"),
              FX("zone", anchor="feet", radius=40, dur=2.2, runes=True, color="second")]),
        # he runs his finger down the signatures
        K(0.15, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), head=(-14, 0, 0), R=(0.1, 0.35, -0.85, 0.75),
                  rw=(-20, 0, 0), L=(-0.3, 0.72, -0.6, 0.85), lw=(0, 0, 0), feet=stand(0.6)), ease="inout"),
        K(0.15, S(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(-18, 0, 0), R=(0.1, -0.25, -0.9, 0.75),
                  rw=(-20, 0, 0), L=(-0.3, 0.72, -0.6, 0.85), lw=(0, 0, 0), feet=stand(0.6)), ease="linear",
          fx=[FX("burst", anchor="front", dist=3, size=1.6, count=12, dur=0.8, color="second", motif="glyph")]),
        # gather: both fists clutch the gold threads out in front
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, -0.05, -1, 0.95),
                  rw=(0, 0, 0), L=(-0.15, -0.05, -1, 0.95), lw=(0, 0, 0), feet=lunge("L", 1.2)),
          label="gather", hold=0.1, tremble=1.4,
          fx=[FX("tether", anchor="hands", dist=40, width=1.0, dur=0.5, color="main", hand=True)]),
        # HAUL: he throws himself back, fists to his chest; every signed foe is yanked 10 studs in
        K(0.1, S(lt=(22, 0, 0), lt_p=(0, -0.75, 0.4), ut=(14, 0, 0), head=(-6, 0, 0), R=(0.25, -0.25, -0.45, 0.45),
                 rw=(0, 0, 0), L=(-0.25, -0.25, -0.45, 0.45), lw=(0, 0, 0), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.12, hit=True, label="release", sfx=[snd("reel")],
          fx=[FX("tether", anchor="hands", dist=40, width=1.6, dur=0.6, color="main", hand=True),
              FX("burst", anchor="front", dist=20, size=3.0, count=24, dur=0.8, color="main", motif="coin"),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.12, S(lt=(18, 0, 0), lt_p=(0, -0.72, 0.35), ut=(12, 0, 0), head=(-4, 0, 0), R=(0.25, -0.3, -0.42, 0.45),
                  rw=(0, 0, 0), L=(-0.25, -0.3, -0.42, 0.45), lw=(0, 0, 0), feet=lunge("L", 1.6)), hold=0.06),
        Cut("Ka-Ching!", window=1.0,
            strike=strike("circle", knock="none", power=10, radius=40),
            notes="Hand over hand, a second haul and a clap above his head: every contract on the yanked foes is "
                  "cashed in (tier 3 at one contract, tier 4 at three); each heals him 3% and takes 1 s off his "
                  "cooldowns, then is gone. Skip it to keep the contracts and their prices running, at the risk "
                  "of a full set guessing his name."),
        # hand over hand: the right reaches forward again while the left holds
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.7, 0.2), ut=(0, 10, 0), head=(4, 0, 0), R=(0.15, 0.0, -1, 0.95),
                  rw=(0, 0, 0), L=(-0.25, -0.3, -0.4, 0.45), lw=(0, 0, 0), feet=lunge("L", 1.5)), ease="inout"),
        K(0.1, S(lt=(24, 0, 0), lt_p=(0, -0.8, 0.5), ut=(14, -12, 0), head=(-6, 0, 0), R=(0.3, -0.3, -0.35, 0.45),
                 rw=(0, 0, 0), L=(-0.3, -0.35, -0.35, 0.45), lw=(0, 0, 0), feet=lunge("L", 1.7)), snap=0.2,
          fx=[FX("tether", anchor="hands", dist=30, width=1.6, dur=0.6, color="main", hand=True),
              FX("burst", anchor="front", dist=10, size=2.0, count=16, dur=1.0, color="main", motif="leaf")]),
        # ka-ching: a clap above his head, and the contracts cash in
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(-0.12, 0.82, -0.45, 0.78),
                  rw=(0, 0, 80), L=(0.12, 0.82, -0.45, 0.78), lw=(0, 0, -80), feet=tiptoe(0.55)),
          snap=0.15, hitstop=0.2, hit=True, payoff=True, sfx=[snd("kaching")],
          fx=[FX("burst", anchor="head", size=2.8, count=26, dur=1.0, color="main", motif="coin"),
              FX("burst", anchor="front", dist=10, size=3.4, count=30, dur=1.0, color="core", motif="coin"),
              FX("ring", anchor="root", radius=10, dur=0.5, width=1.0, air=True, color="main")]),
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -0.32, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.12, 0.8, -0.5, 0.75),
                 rw=(0, 0, 80), L=(0.12, 0.8, -0.5, 0.75), lw=(0, 0, -80), feet=tiptoe(0.55)), hold=0.06),
        Tail("He tips his hat and bows low, the hand sweeping down across his belly."),
        K(0.16, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), head=(-4, 0, 0), R=(0.15, 0.65, -0.6, 0.5),
                  rw=(0, 0, 0), L=(-0.5, -0.5, 0.1, 0.8), lw=(0, 0, 0), feet=stand(0.6))),
        K(0.25, S(lt=(-32, 0, 0), lt_p=(0, -0.45, 0), ut=(-12, 0, 0), head=(-8, 0, 0), R=(-0.35, -0.35, -0.6, 0.6),
                  rw=(0, 0, 0), L=(-0.7, -0.2, 0.5, 0.9), lw=(0, 0, 0), feet=lunge("L", 0.8)), ease="inout",
          hold=0.4),
    ], notes="Ledger from his coat, flicked open, a finger down the names; grabs the threads and hauls (stage 1); "
             "recast: hand over hand and a ka-ching clap that cashes in; tail: hat-tip bow."),
    # stage 1: the yank (every contract holder within 40 studs pulled 10 studs in, tier 1); the cash-in is the Cut's
    strike=strike("circle", knock="pull", power=3, radius=40),
    # hold: The Third Night: one aimed enemy within 40 studs is raised to all three contracts and pays every price
    release_strike=strike("point", knock="pull", power=8, radius=4, centre=40),
    hold_fx=[FX("tether", anchor="hands", dist=30, width=0.8, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=20, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: By Morning, All Was Gold
# Stage 1: stamp and point, the wheel rises; he cranks its giant handle round and pirouettes with its threads.
# Recast "The Last Turn": the leap into a heel-click, the gold-straw stun. Tail: the gleeful 'ta-da'.
V = Move(
    tap=Clip([
        # knee up, then a stamp, pointing at the spot: the wheel rises there (0.8 s)
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.5, 0.2, -0.6, 0.7),
                  rw=(0, 0, 0), L=(-0.5, -0.4, -0.3, 0.7), lw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R")),
          ease="inout"),
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.5, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.15, 0.0, -1, 1),
                 rw=(-10, 0, 0), L=(-0.6, -0.4, 0.2, 0.8), lw=(0, 0, 0), feet=lunge("L", 1.0)),
          ease="in", snap=0.08,
          fx=[FX("hero", shape="emblem", species="gear", anchor="front", dist=30, size=20, strike=0.8, dur=4.0,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=5, dur=0.4, width=1.0, color="main"),
              FX("ring", anchor="front", dist=30, radius=30, dur=1.0, width=1.4, color="second")]),
        # he cranks its giant handle round with both hands, the whole body heaving with it
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.4, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.15, 0.6, -0.7, 0.85),
                  rw=(0, 0, 0), L=(-0.05, 0.6, -0.7, 0.85), lw=(0, 0, 0), feet=lunge("L", 1.1)), ease="inout",
          label="gather", hold=0.04, tremble=1.2, sfx=[snd("whirr")]),
        K(0.13, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.15, 0.05, -1, 1),
                  rw=(0, 0, 0), L=(-0.05, 0.05, -1, 1), lw=(0, 0, 0), feet=lunge("L", 1.2)), ease="linear",
          hit=True, label="release", sfx=[snd("thread")],
          fx=[FX("slash", anchor="front", dist=30, radius=16, arc=200, tilt=88, spin=-1, width=1.4, dur=0.4,
                 color="main", particles=True)]),
        K(0.13, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, -0.55, -0.75, 0.95),
                  rw=(0, 0, 0), L=(-0.05, -0.55, -0.75, 0.95), lw=(0, 0, 0), feet=lunge("L", 1.2)), ease="linear",
          hit=True),
        K(0.13, S(lt=(4, 0, 0), lt_p=(0, -0.6, 0.3), ut=(4, 0, 0), head=(0, 0, 0), R=(0.25, -0.4, -0.35, 0.55),
                  rw=(0, 0, 0), L=(0.0, -0.4, -0.35, 0.55), lw=(0, 0, 0), feet=lunge("L", 1.2)), ease="linear",
          fx=[FX("tether", anchor="front", dist=30, width=1.2, dur=0.5, color="main")]),
        # a pirouette on his toes, threads lashing out from the spokes
        K(0.32, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.3, 0.8, -0.35, 0.85),
                  rw=(0, 0, 0), L=(-0.95, 0.1, -0.2, 0.95), lw=(0, 0, 0), feet=tiptoe(0.35)), spin=360,
          hit=(-0.26, -0.05), sfx=[snd("thread", -0.2)],
          fx=[FX("slash", anchor="front", dist=30, radius=18, arc=360, tilt=10, spin=1, width=1.6, dur=0.45,
                 color="main", particles=True, delay=-0.3),
              FX("cyclone", anchor="root", radius=5, height=8, dur=0.6, color="main", delay=-0.3)]),
        # he sinks into a crouch, coiled for the last turn
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.66, 0), ut=(-8, 0, 0), R=(0.6, -0.4, -0.4, 0.8), rw=(0, 0, 0),
                  L=(-0.6, -0.4, -0.4, 0.8), lw=(0, 0, 0), feet=squat(0.8)), ease="inout", hold=0.04, tremble=0.8),
        Cut("The Last Turn", window=1.5, reoffer=2.4,
            strike=strike("circle", knock="none", power=10, radius=30, centre=30),
            notes="He leaps into the heel-click and the wheel makes its last turn now: everyone still within 30 "
                  "studs is spun into gold straw (1.0 s stun, tier 4) and signed. Untouched, the last turn comes by "
                  "itself when the wheel's 3 s run out (the recast stays offered until then)."),
        # the last turn: a leap into a sideways heel-click
        K(0.18, S(lt=(0, 0, 18), lt_p=(-0.3, 1.8, 0), ut=(6, 0, -6), head=(-10, 0, -10), R=(0.9, 0.35, -0.2, 0.95),
                  rw=(0, 0, 0), L=(-0.85, 0.5, -0.2, 0.95), lw=(0, 0, 0),
                  feet={"R": (0.35, 0.0, 1.0, -20), "L": (0.05, 0.0, 1.0, -20)}, air=True),
          ease="inout", hitstop=0.18, hit=True, payoff=True, mark="VFX_LastTurn", sfx=[snd("bells")],
          fx=[FX("flash", intensity=0.45, dur=0.2, color="main"),
              FX("ring", anchor="front", dist=30, radius=30, dur=0.8, width=3.0, count=3, color="main"),
              FX("burst", anchor="front", dist=30, size=7.0, count=50, dur=1.6, color="core", motif="leaf"),
              FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=1.2, color="main", motif="spark"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.16, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.7, -0.2, -0.4, 0.85),
                  rw=(0, 0, 0), L=(-0.7, -0.2, -0.4, 0.85), lw=(0, 0, 0), feet=wide(0.85)), ease="in", mark="Land",
          hold=0.04),
        Tail("Ta-da: arms wide, palms up, leaning back in glee as the gold straw settles."),
        K(0.2, S(lt=(14, 0, 0), lt_p=(0, -0.45, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.85, -0.1, -0.4, 0.9),
                 rw=(0, 0, 80), L=(-0.85, -0.1, -0.4, 0.9), lw=(0, 0, -80), feet=wide(0.85)), ease="inout",
          hold=0.5, tremble=0.8,
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=24, dur=2.0, color="main", motif="star")]),
    ], notes="Stamps and points, the wheel rises; cranks its handle round and pirouettes (stage 1); recast: the "
             "heel-click leap, the last turn; tail: 'ta-da'."),
    # stage 1: the wheel's lashes and its gentle pull (3 studs per second); the stun is the Cut's strike
    strike=strike("circle", knock="pull", power=6, radius=30, centre=30),
    # hold: Spin It Overnight: the wheel rises at full size with a 36-stud pull and two contracts on everyone caught
    release_strike=strike("circle", knock="pull", power=6, radius=36, centre=30),
    hold_fx=[FX("ring", anchor="front", dist=30, radius=10, dur=0.4, width=0.8, loop=True, color="main"),
             FX("charge", anchor="hands", size=1.8, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Little Does My Lady Dream
# Stage 1 (super armour: his name can't be guessed mid-song): kindles and blows the gold campfire, hops round it and
# sings as the fifteen letters fall. Recast "Stamp!": the high leap and the stamp that cashes every contract in.
# Tail: pops out of the floor and bows.
F = Move(
    tap=Clip([
        # on one knee, rubbing his hands over the kindling
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -1.5, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(-0.15, -0.55, -0.75, 0.75),
                 rw=(0, 0, 70), L=(0.15, -0.55, -0.75, 0.75), lw=(0, 0, -70), feet=kneel("L")), ease="inout",
          mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.55, dur=7.0),
              FX("field", anchor="feet", radius=60, dur=6.5, color="main"),
              FX("charge", anchor="front", dist=3, size=3.0, dur=1.0, color="main")]),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -1.5, 0), ut=(-10, 4, 0), head=(14, 0, 0), R=(0.1, -0.6, -0.75, 0.75),
                  rw=(0, 0, 70), L=(0.35, -0.5, -0.75, 0.75), lw=(0, 0, -70), feet=kneel("L")), ease="inout"),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -1.5, 0), ut=(-10, -4, 0), head=(14, 0, 0), R=(-0.3, -0.5, -0.75, 0.75),
                  rw=(0, 0, 70), L=(-0.05, -0.6, -0.75, 0.75), lw=(0, 0, -70), feet=kneel("L")), ease="inout"),
        # he leans in and blows: the gold campfire roars up
        K(0.22, S(lt=(-34, 0, 0), lt_p=(0, -1.5, 0), ut=(-14, 0, 0), head=(20, 0, 0), R=(0.4, -0.6, -0.4, 0.6),
                  rw=(0, 0, 0), L=(-0.4, -0.6, -0.4, 0.6), lw=(0, 0, 0), feet=kneel("L")), ease="inout", hold=0.14,
          sfx=[snd("fire")],
          fx=[FX("pillar", anchor="front", dist=3, radius=4, height=40, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=3, size=3.0, count=30, dur=1.4, color="main", motif="ember")]),
        # the dance round the fire: a hop on the left foot, arms flung up; his name spells itself in the sky
        K(0.2, S(lt=(8, 20, 0), lt_p=(0, 0.6, 0), ut=(8, 14, 0), head=(-10, -10, 0), R=(0.6, 0.65, -0.3, 0.85),
                 rw=(0, 0, 0), L=(-0.8, 0.3, 0.1, 0.85), lw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R"),
                 air=True), ease="inout", hit=True, mark="VFX_Letters", sfx=[snd("jig")],
          fx=[FX("hero", shape="rain", species="letters", anchor="feet", dist=0, size=60, strike=0.45, dur=3.0,
                 color="main", color2="second"),
              FX("meteor", anchor="front", dist=26, radius=48, count=15, size=5, dur=3.0, color="main"),
              FX("burst", anchor="feet", size=1.4, count=10, dur=0.6, color="main", motif="ember")]),
        # ...and on the right, arms swapped
        K(0.2, S(lt=(8, -20, 0), lt_p=(0, 0.6, 0), ut=(8, -14, 0), head=(-10, 10, 0), R=(0.8, 0.3, 0.1, 0.85),
                 rw=(0, 0, 0), L=(-0.6, 0.65, -0.3, 0.85), lw=(0, 0, 0), feet=one_leg("R", 1.0), legs=knee_lift("L"),
                 air=True), ease="inout", hit=True,
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=20, dur=0.8, color="main", motif="glyph")]),
        # a spinning hop
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, 1.0, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.85, 0.4, -0.2, 0.9),
                 rw=(0, 0, 0), L=(-0.85, 0.4, -0.2, 0.9), lw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R"),
                 air=True), spin=-360, hit=(-0.2, 0.0),
          fx=[FX("burst", anchor="front", dist=24, size=3.0, count=20, dur=0.8, color="main", motif="glyph")]),
        # singing: a hand cupped at his mouth, leaning back, hopping
        K(0.22, S(lt=(14, 10, 0), lt_p=(0, 0.5, 0), ut=(12, 6, 0), head=(-20, 0, 0), L=(0.45, 0.6, -0.6, 0.42),
                  lw=(0, 0, 20), R=(0.8, 0.45, -0.2, 0.85), rw=(0, 0, 0), feet=one_leg("R", 1.0), legs=knee_lift("L"),
                  air=True), ease="inout", hit=True,
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=0.8, color="main", motif="note"),
              FX("burst", anchor="front", dist=36, size=3.0, count=20, dur=0.8, color="main", motif="glyph")]),
        K(0.2, S(lt=(14, -10, 0), lt_p=(0, 0.0, 0), ut=(12, -6, 0), head=(-20, 0, 0), L=(0.45, 0.6, -0.6, 0.42),
                 lw=(0, 0, 20), R=(0.85, 0.2, 0.0, 0.85), rw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R"),
                 air=True), ease="inout", hit=True,
          fx=[FX("burst", anchor="front", dist=20, size=3.0, count=20, dur=0.8, color="main", motif="glyph")]),
        # down on both feet, rubbing his hands and giggling while the last letters fall
        K(0.16, tweak(IMP, lt_p=(0, -0.6, 0)), ease="in", hold=0.06, tremble=1.6, mark="SuperArmorEnd"),
        Cut("Stamp!", window=1.5, reoffer=3.0,
            strike=strike("circle", knock="down", power=12, at="VFX_Ultimate", radius=60),
            notes="He picks the moment (the recast stays offered through the 3 s of letters; he stamps by itself "
                  "when the last one lands): a high leap and a stamp so hard he sinks into the floor; every "
                  "contract in the 60-stud circle cashes in as a gold-straw blast (tier 5, 1.2 s stun on "
                  "three-contract holders). Super armour from the crouch to the pop."),
        # crouch for the big leap
        K(0.16, S(lt=(-26, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.5, -0.6, 0.2, 0.9),
                  rw=(0, 0, 0), L=(-0.5, -0.6, 0.2, 0.9), lw=(0, 0, 0), feet=squat(0.85)), ease="inout", hold=0.06,
          mark="SuperArmorStart"),
        # up high, knees tucked, both fists raised
        K(0.28, S(lt=(10, 0, 0), lt_p=(0, 3.2, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.4, 0.72, -0.3, 0.85),
                  rw=(0, 0, 0), L=(-0.4, 0.72, -0.3, 0.85), lw=(0, 0, 0), legs=TUCK, air=True), ease="inout",
          hold=0.18, tremble=1.4,
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="main")]),
        # THE STAMP: down so hard he sinks into the floor
        K(0.15, S(lt=(-30, 0, 0), lt_p=(0, -1.8, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.55, -0.55, -0.55, 1),
                  rw=(0, 0, 0), L=(-0.55, -0.55, -0.55, 1), lw=(0, 0, 0), feet=squat(1.0)),
          ease="in", hitstop=0.32, hit=True, payoff=True, mark=["Impact", "VFX_Ultimate"], sfx=[snd("stamp")],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=60, dur=1.1, width=6.0, count=3, color="main"),
              FX("cracks", anchor="feet", radius=40, dur=2.4, color="main"),
              FX("burst", anchor="feet", size=9.0, count=55, dur=1.6, color="main", motif="leaf"),
              FX("debris", anchor="feet", count=24, size=2.2, dur=1.6),
              FX("pillar", anchor="feet", radius=10, height=120, dur=0.9, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # stuck in the floor: arms flailing above his head
        K(0.16, S(lt=(10, 0, 8), lt_p=(0, -1.8, 0), ut=(8, 0, 6), head=(-14, 0, 0), R=(0.5, 0.7, -0.3, 0.85),
                  rw=(0, 0, 0), L=(-0.6, 0.55, -0.2, 0.85), lw=(0, 0, 0), feet=squat(1.0)), hold=0.16, tremble=2.0),
        K(0.16, S(lt=(10, 0, -8), lt_p=(0, -1.8, 0), ut=(8, 0, -6), head=(-14, 0, 0), R=(0.6, 0.55, -0.2, 0.85),
                  rw=(0, 0, 0), L=(-0.5, 0.7, -0.3, 0.85), lw=(0, 0, 0), feet=squat(1.0)), hold=0.16, tremble=2.0),
        # pop! out with a hop
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, 0.8, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.5, 0.2, -0.5, 0.7), rw=(0, 0, 0),
                 L=(-0.5, -0.2, -0.3, 0.7), lw=(0, 0, 0), feet=air(0.5, 0.6), air=True), ease="inout",
          mark="SuperArmorEnd", sfx=[snd("pop")],
          fx=[FX("burst", anchor="feet", size=2.4, count=20, dur=0.8, color="main", motif="leaf")]),
        Tail("He lands and sweeps off his hat in a low bow."),
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -0.45, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(-0.35, -0.35, -0.6, 0.6),
                 rw=(0, 0, 0), L=(-0.7, -0.2, 0.5, 0.9), lw=(0, 0, 0), feet=lunge("L", 0.8)), ease="in", mark="Land",
          hold=0.6, fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="main", motif="leaf")]),
    ], notes="Kindles and blows the gold campfire, hops round it on each leg, spins, sings as the letters fall "
             "(stage 1, super armour); recast: a high leap and a stamp that sinks him into the floor, he pops out; "
             "tail: bows."),
    # stage 1: the fifteen falling letters (6-stud bursts on the most-contracted enemy, 0.2 s flinch each)
    strike=strike("circle", knock="none", power=6, at="VFX_Letters", radius=60),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # squatting, finger on his chin: Caspar? Melchior? Balthazar?
    K(0.5, S(lt=(-12, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(0, 0, 14), R=(-0.45, 0.45, -0.6, 0.42),
             rw=(-30, 0, 0), L=(-0.2, -0.6, -0.6, 0.65), lw=(0, 0, 0), feet=squat(0.85)), ease="inout", hold=0.4,
      fx=[FX("darken", intensity=0.4, dur=8.0), FX("aura", anchor="root", size=1.2, dur=1.6, color="second")]),
    K(0.4, S(lt=(-12, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(0, 0, -14), R=(-0.45, 0.45, -0.6, 0.42),
             rw=(-30, 0, 0), L=(-0.2, -0.6, -0.6, 0.65), lw=(0, 0, 0), feet=squat(0.85)), ease="inout", hold=0.3,
      fx=[FX("burst", anchor="head", size=1.4, count=10, dur=0.8, color="second", motif="glyph")]),
    # the giggle builds: shoulders shaking, rubbing his hands, rising
    K(0.5, tweak(IMP, lt_p=(0, -0.5, 0)), ease="inout", hold=0.4, tremble=2.4,
      fx=[FX("charge", anchor="hands", size=2.2, dur=1.0, color="main")]),
    # hop, hop
    K(0.2, S(lt=(8, 14, 0), lt_p=(0, 0.6, 0), ut=(8, 10, 0), head=(-10, 0, 0), R=(0.6, 0.5, -0.3, 0.85), rw=(0, 0, 0),
             L=(-0.6, -0.2, -0.3, 0.8), lw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R"), air=True),
      ease="inout"),
    K(0.2, S(lt=(8, -14, 0), lt_p=(0, 0.6, 0), ut=(8, -10, 0), head=(-10, 0, 0), R=(0.6, -0.2, -0.3, 0.8),
             rw=(0, 0, 0), L=(-0.6, 0.5, -0.3, 0.85), lw=(0, 0, 0), feet=one_leg("R", 1.0), legs=knee_lift("L"),
             air=True), ease="inout",
      fx=[FX("lift", anchor="feet", radius=26, count=30, dur=1.6, color="main")]),
    K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.5, -0.6, 0.2, 0.9), rw=(0, 0, 0),
              L=(-0.5, -0.6, 0.2, 0.9), lw=(0, 0, 0), feet=squat(0.85)), ease="inout", hold=0.1),
    # the leap: two full turns inside a whirlwind of spun gold
    K(0.3, S(lt=(6, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.3, 0.6, -0.6, 0.8), rw=(0, 0, 0),
             L=(-0.3, 0.6, -0.6, 0.8), lw=(0, 0, 0), feet=air(0.3, 0.5), air=True), ease="inout",
      fx=[FX("cyclone", anchor="root", radius=8, height=14, dur=1.0, color="main")]),
    K(0.5, S(lt=(4, 0, 0), lt_p=(0, 3.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.25, 0.75, -0.5, 0.82), rw=(0, 0, 0),
             L=(-0.25, 0.75, -0.5, 0.82), lw=(0, 0, 0), feet=air(0.2, 0.4), air=True), spin=-720, sfx=[snd("whirl")],
      fx=[FX("slash", anchor="root", radius=6, arc=360, tilt=20, spin=-1, width=1.0, dur=0.5, color="main",
             delay=-0.45)]),
    # the change: arms flung out, the beard of spun gold
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 3.3, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.85, 0.3, -0.2, 0.95),
              rw=(0, 0, 80), L=(-0.85, 0.3, -0.2, 0.95), lw=(0, 0, -80), feet=air(0.6, 0.3), legs=STAR_AIR,
              air=True), snap=0.15, hold=0.45, tremble=1.2, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("hero", shape="tornado", anchor="feet", dist=0, size=40, strike=0.1, dur=3.5, color="main",
             color2="second"),
          FX("pillar", anchor="feet", radius=8, height=140, dur=1.0, color="main"),
          FX("burst", anchor="root", size=6.0, count=55, dur=1.4, color="main", motif="leaf"),
          FX("ring", anchor="feet", radius=36, dur=1.0, width=4.0, count=3, color="second"),
          FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # down, and he strokes his long golden beard from chin to belly
    K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), head=(-4, 0, 0), R=(-0.4, 0.35, -0.65, 0.42),
             rw=(0, 0, 0), L=(-0.5, -0.5, 0.1, 0.75), lw=(0, 0, 0), feet=wide(0.8)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=16, dur=0.7, width=1.8, color="main")]),
    K(0.4, S(lt=(-2, 0, 0), lt_p=(0, -0.5, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(-0.35, -0.3, -0.7, 0.5),
             rw=(0, 0, 0), L=(-0.5, -0.5, 0.1, 0.75), lw=(0, 0, 0), feet=wide(0.8)), ease="inout",
      fx=[FX("burst", anchor="head", size=1.6, count=14, dur=1.0, color="main", motif="star")]),
    # a sweeping bow
    K(0.35, S(lt=(-34, 0, 0), lt_p=(0, -0.5, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(0.85, -0.3, -0.3, 0.95),
              rw=(0, 0, 0), L=(-0.7, -0.2, 0.5, 0.9), lw=(0, 0, 0), feet=lunge("L", 0.85)), ease="inout", hold=0.3),
    # a finger wagged: no, not THAT name
    K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.5, 0.35, -0.65, 0.6),
              rw=(0, 0, -20), L=(-0.5, -0.5, 0.1, 0.75), lw=(0, 0, 0), feet=wide(0.8)), ease="inout"),
    K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.5, 0.35, -0.65, 0.6),
              rw=(0, 0, 25), L=(-0.5, -0.5, 0.1, 0.75), lw=(0, 0, 0), feet=wide(0.8))),
    K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.5, 0.35, -0.65, 0.6),
              rw=(0, 0, -25), L=(-0.5, -0.5, 0.1, 0.75), lw=(0, 0, 0), feet=wide(0.8))),
    # the impish crouch, ready
    K(0.3, IMP, ease="inout", hold=0.5),
], notes="Squats guessing names; the giggle builds into hops; a 720 leap in a gold whirlwind (ModelSwap); strokes his "
         "golden beard, bows, wags a finger; the impish crouch.")



# =========================================================================================== v5 extras
# Signature outcome: a target holding all three contracts lands a move on him and his name is guessed. He freezes,
# goes up on one leg in a fury and stamps clean through the floor in a puff of gold straw, stuck to the knees
# (1.0 s stun), tugs at his leg and pops free.
GUESSED = Extra("Guessed", Clip([
    K(0.08, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.7, -0.2, -0.2, 0.9),
              rw=(0, 0, 0), L=(-0.7, -0.2, -0.2, 0.9), lw=(0, 0, 0), feet=stand(0.6)), snap=0.2, sfx=[snd("guessed")],
      fx=[FX("flash", intensity=0.3, dur=0.12, color="main"),
          FX("burst", anchor="head", size=1.6, count=12, dur=0.8, color="second", motif="glyph")]),
    # a furious knee up, both fists clenched at his shoulders
    K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.35, 0.35, -0.3, 0.45),
              rw=(0, 0, 0), L=(-0.35, 0.35, -0.3, 0.45), lw=(0, 0, 0), feet=one_leg("L", 1.0), legs=knee_lift("R")),
      ease="inout", hold=0.08, tremble=2.2),
    # STAMP: straight through the floor to the knees, in a puff of gold straw
    K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -1.8, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.5, -0.55, -0.5, 1),
              rw=(0, 0, 0), L=(-0.5, -0.55, -0.5, 1), lw=(0, 0, 0), feet=squat(1.0)), ease="in", mark="VFX_Sink",
      fx=[FX("burst", anchor="feet", size=5.0, count=40, dur=1.4, color="main", motif="leaf"),
          FX("burst", anchor="feet", size=3.0, count=20, dur=1.2, color="second", motif="smoke"),
          FX("cracks", anchor="feet", radius=10, dur=2.0, color="main"),
          FX("shake", intensity=0.5, dur=0.3)]),
    # stuck: arms flailing over his head
    K(0.16, S(lt=(10, 0, 8), lt_p=(0, -1.8, 0), ut=(8, 0, 6), head=(-14, 0, 0), R=(0.5, 0.7, -0.3, 0.85),
              rw=(0, 0, 0), L=(-0.6, 0.55, -0.2, 0.85), lw=(0, 0, 0), feet=squat(1.0)), hold=0.18, tremble=2.0),
    K(0.16, S(lt=(10, 0, -8), lt_p=(0, -1.8, 0), ut=(8, 0, -6), head=(-14, 0, 0), R=(0.6, 0.55, -0.2, 0.85),
              rw=(0, 0, 0), L=(-0.5, 0.7, -0.3, 0.85), lw=(0, 0, 0), feet=squat(1.0)), hold=0.18, tremble=2.0),
    # tugging at his own knee with both hands
    K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -1.75, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.3, -0.75, -0.45, 0.75),
              rw=(0, 0, 0), L=(0.1, -0.75, -0.45, 0.75), lw=(0, 0, 0), feet=squat(1.0)), ease="inout", hold=0.12,
      tremble=1.8),
    # pop! free with a hop
    K(0.2, S(lt=(4, 0, 0), lt_p=(0, 0.8, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.5, 0.2, -0.5, 0.7), rw=(0, 0, 0),
             L=(-0.5, -0.2, -0.3, 0.7), lw=(0, 0, 0), feet=air(0.5, 0.6), air=True), ease="inout", sfx=[snd("pop")],
      fx=[FX("burst", anchor="feet", size=2.4, count=20, dur=0.8, color="main", motif="leaf")]),
    K(0.22, IMP, ease="in", mark="Land", hold=0.15),
], notes="Signature: his name is guessed; he freezes, stamps clean through the floor to the knees in a puff of gold "
         "straw (1.0 s stun), tugs at his leg and pops free into the impish crouch."), role="outcome")

# Passive "Nobody Knows My Name": an M1 passes through his whirl of straw and gold thread; his torso twists aside
# as the straw spins round him, then he wags a finger.
WHIRL = Extra("Whirl", Clip([
    K(0.08, S(lt=(-6, 20, 0), lt_p=(0, -0.55, 0), ut=(-2, 30, -10), head=(4, -20, 0), R=(0.65, 0.2, 0.25, 0.8),
              rw=(0, 0, 0), L=(-0.3, -0.4, -0.5, 0.6), lw=(0, 0, 0), feet=wide(0.8)), snap=0.15, sfx=[snd("whirl")],
      fx=[FX("cyclone", anchor="root", radius=4, height=7, dur=0.5, color="main"),
          FX("burst", anchor="root", size=1.8, count=16, dur=0.6, color="main", motif="leaf")]),
    K(0.2, S(lt=(-10, -6, 0), lt_p=(0, -0.6, 0), ut=(-8, -14, 6), head=(10, 10, 0), R=(0.35, 0.35, -0.6, 0.55),
             rw=(0, 0, -20), L=(0.2, -0.2, -0.6, 0.5), lw=(0, 0, -70), feet=wide(0.8)), ease="inout", hold=0.04),
    K(0.1, S(lt=(-10, -6, 0), lt_p=(0, -0.6, 0), ut=(-8, -14, 6), head=(10, 10, 0), R=(0.35, 0.35, -0.6, 0.55),
             rw=(0, 0, 25), L=(0.2, -0.2, -0.6, 0.5), lw=(0, 0, -70), feet=wide(0.8))),
    K(0.1, S(lt=(-10, -6, 0), lt_p=(0, -0.6, 0), ut=(-8, -14, 6), head=(10, 10, 0), R=(0.35, 0.35, -0.6, 0.55),
             rw=(0, 0, -25), L=(0.2, -0.2, -0.6, 0.5), lw=(0, 0, -70), feet=wide(0.8))),
    K(0.22, IMP, ease="inout", hold=0.05),
], mask="upper", notes="Passive: an M1 passes through his whirl of straw; his torso twists aside and he wags a finger "
                       "(upper body)."), role="passive")

# Signature overlay: a contract takes its price; he plucks the glittering price out of the air, admires it and
# tucks it into his coat.
POCKET = Extra("Pocket", Clip([
    K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(2, -8, 0), head=(-10, 8, 0), R=(0.3, 0.75, -0.6, 0.9),
              rw=(0, 0, 0), L=(0.2, -0.15, -0.65, 0.5), lw=(0, 0, -70), feet=wide(0.8)), snap=0.12,
      sfx=[snd("sign")],
      fx=[FX("burst", anchor="hand_r", size=1.4, count=14, dur=0.6, color="core", motif="star")]),
    # held up to his eye, admired
    K(0.18, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, -6, 0), head=(-4, -10, 8), R=(0.15, 0.45, -0.4, 0.4),
              rw=(0, 0, 30), L=(0.2, -0.15, -0.65, 0.5), lw=(0, 0, -70), feet=wide(0.8)), ease="inout", hold=0.15),
    # tucked into his coat and patted
    K(0.16, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 6, 0), head=(10, 6, 0), R=(-0.12, 0.05, -0.4, 0.38),
              rw=(0, 0, 0), L=(0.25, -0.2, -0.6, 0.5), lw=(0, 0, -70), feet=wide(0.8)), ease="inout", hold=0.04),
    K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 6, 0), head=(10, 6, 0), R=(-0.05, 0.08, -0.45, 0.42),
             rw=(0, 0, 0), L=(0.25, -0.2, -0.6, 0.5), lw=(0, 0, -70), feet=wide(0.8))),
    K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 6, 0), head=(10, 6, 0), R=(-0.12, 0.05, -0.4, 0.38),
             rw=(0, 0, 0), L=(0.25, -0.2, -0.6, 0.5), lw=(0, 0, -70), feet=wide(0.8)), hold=0.04),
    K(0.22, IMP, ease="inout", hold=0.05),
], mask="upper", notes="A contract takes its price: he plucks it out of the air, admires it and tucks it into his "
                       "coat (upper body)."), role="overlay")

KIT = Kit("Rumpelstiltskin", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN, extras=[GUESSED, WHIRL, POCKET])
