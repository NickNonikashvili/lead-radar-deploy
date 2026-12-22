"""The Firebird (Fable, bare hands; her arms are wings of living flame): a dancer of the enchanted garden.

Her whole kit is ballet and wing-beats: arabesques, pirouettes, fouettes, a grand jete, a reverence.
v5: every move sheds or spends Feathers of Flame, and the second phases became recasts.
  M1   four flame-wing slashes: a backhand wing sweep, a rising arabesque cut, a pirouette, a hop and a wing-clap down
       that sheds a feather at the target's feet (the shed chime).
  Z    Ivan Caught Only a Feather: back turned in her wings (a bright chime), the tail-flick back-kick fans three
       feathers 35 studs, up and round in the air, she lands facing them (stage 1). Recast Light the Candles: a curtsy
       and the three planted feathers flare as candle pillars and are spent.
  X    Take the Bird, Not the Cage: the golden cage raised overhead on one leg (its bells jingle), a two-handed heave,
       a clap as it snaps shut 40 studs away (stage 1). Recast Burst the Cage (on hit): the bells jingled by her ear,
       the cage bursts in feathers and she flings wide.
  C    Every Feather Flies Home: she beckons every feather (a rising chime), hauls them in hand over hand through her
       foes and arches back as they strike her wings (stage 1). Recast Fan Them Out: she spins and opens a fan of
       flame that throws the caught feathers back out around her.
  V    Dance of the Enchanted Court: arms rise in fifth position for 0.8 s while the ring of firelight flares (a
       crashing chord), three whipping fouette turns (stage 1). Recast Grand Jete: a split-leap that ends the dance at
       once and flings the court inward to her feet; then a deep reverence.
  F    Lullaby for the Deathless Court: she bows in her wings, floats up singing (1.2 s), rocks the lullaby while the
       court grows drowsy and falls asleep, cradles the glowing egg, tears it open at 4.7 s and dives to one knee as
       every feather erupts in a pillar of dawn; tail: her wings raised to the sunrise.
  Awaken  Dawn over the Thrice-Tenth Kingdom: curled in her wings like an egg, two heartbeats, she unfurls, rises with
       palms joined, bursts into the bird-woman, turns in the air beating her wings and lands in an arabesque.
  Extras  Flight (passive loop: hold jump to fly), Flicker (passive: an M1 passes through her flame), WingShake
       (overlay: the field holds every feather it can), C_Answer (outcome: an ally waves the feathers and she comes).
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
          ease="in", hitstop=0.12, hit=True, sfx=["the_firebird/shed"],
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
# Stage 1 (lock ~1.25 s): back turned in her wings, a bright chime (the warning); the tail-flick at ~0.55 s fans three
# feathers 35 studs (0.3 s flinch each; they plant where they stop); up and round in the air; she lands facing them.
# Recast (0.8 s): Light the Candles - she curtsies and the three planted feathers flare as candle pillars (6 studs) and
# are spent. Without it they stay planted as feathers (glow, C, the V hold, the F pillars) and she keeps the refund.
Z = Move(
    tap=Clip([
        # she folds her wings across her chest and starts to turn away
        K(0.1, S(lt=(-6, 45, 0), lt_p=(0, -0.35, 0), ut=(-4, 12, 0), head=(0, 30, 0),
                 R=turned(57, (-0.25, 0.1, -0.8, 0.55)), L=turned(57, (0.25, 0.1, -0.8, 0.55)), feet=wide(0.75, 0.1)),
          ease="inout"),
        # she turns her back, folded in her wings, crouched like a bird on a branch, peeking over her shoulder
        K(0.14, S(lt=(-10, 105, 0), lt_p=(0, -0.6, 0), ut=(-8, 25, 0), head=(0, 60, 0),
                  R=turned(130, (-0.1, 0.05, -0.85, 0.6)), L=turned(130, (0.1, 0.05, -0.85, 0.6)),
                  feet=wide(0.75, 0.2)),
          ease="inout", label="gather", hold=0.12, tremble=1.3, sfx=["the_firebird/flick_chime"],
          fx=[FX("charge", anchor="root", size=2.6, dur=0.4, color="second"),
              FX("aura", anchor="root", size=1.5, dur=0.6, color="main")]),
        # she straightens on the left foot, back fully turned, the right knee cocked and the wings opening
        K(0.1, S(lt=(-6, 160, 0), lt_p=(0, 0.05, 0), ut=(4, 10, 0), head=(0, 110, 0),
                 R=turned(170, (0.8, 0.3, -0.3, 0.9)), L=turned(170, (-0.8, 0.3, -0.3, 0.9)),
                 feet=toe_l(0.0), legs=knee_lift("R", 80, -110)), ease="inout"),
        # the tail-flick: she pitches forward with her back to them, the right leg kicked high back at the target,
        # wings flung out behind her toward them; three feathers fan out
        K(0.1, S(lt=(-52, 178, 0), lt_p=(0, -0.15, 0), ut=(-8, 0, 0), head=(0, 120, 0),
                 R=turned(178, (0.75, 0.15, 0.65, 0.9)), L=turned(178, (-0.75, 0.15, 0.65, 0.9)),
                 feet=toe_l(0.0), legs=ARABESQUE_R),
          snap=0.22, tier="Medium", hold=0.12, hit=(0.04, 0.3), mark=["Release", "VFX_Dash"], label="release",
          sfx=["the_firebird/feather_fan"],
          fx=[FX("projectile", anchor="root", size=3.0, range=35, speed=150, trail=True, impact=True, color="main"),
              FX("projectile", anchor="root", size=3.0, range=35, speed=150, trail=True, impact=True,
                 color="second", delay=0.05),
              FX("projectile", anchor="root", size=3.0, range=35, speed=150, trail=True, impact=True,
                 color="accent", delay=0.1),
              FX("cone", anchor="front", length=35, angle=40, dur=0.5, color="second"),
              FX("burst", anchor="root", size=2.2, count=22, dur=0.6, color="main", motif="feather"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # up and round in the air to face them again, wings wide
        K(0.28, S(lt=(8, 0, 0), lt_p=(0, 2.0, 0), ut=(8, 0, 0), R=(0.9, 0.3, 0.1, 0.9), L=(-0.9, 0.3, 0.1, 0.9),
                  feet=air(0.4, 0.8), air=True), spin=360,
          fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=4, color="main", delay=-0.25)]),
        # she lands lightly facing them, wings half open: the three feathers stand planted like candles
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.4, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.8, 0.05, 0.35, 0.85),
                  L=(-0.8, 0.05, 0.35, 0.85), feet=toe_l(0.1), legs=knee_lift("R", 30, -60)),
          ease="in", mark="Land", hold=0.04, sfx=[SFX("the_firebird/shed", delay=0.02)],
          fx=[FX("burst", anchor="front", dist=35, size=2.0, count=16, dur=0.9, color="second", motif="feather"),
              FX("pillar", anchor="front", dist=35, radius=1.5, height=14, dur=1.2, color="accent")]),
        Cut("Light the Candles", window=0.8,
            strike=strike("circle", knock="up", power=6, radius=6, centre=35),
            notes="She curtsies and the three planted feathers flare as candle pillars (6 studs each) and are spent; "
                  "an Aglow target takes the Payoff. Skip it to keep the feathers on the field and the refund."),
        # the curtsy: one knee down, wings spread low; all three feathers flare as candle pillars
        K(0.22, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.85, -0.35, 0.25, 0.88),
                  L=(-0.85, -0.35, 0.25, 0.88), feet=kneel("L")),
          ease="in", tier="Medium", payoff=True, hit=True, hold=0.1, sfx=["the_firebird/candles"],
          fx=[FX("pillar", anchor="front", dist=35, radius=6, height=40, dur=1.0, color="accent"),
              FX("pillar", anchor="front", dist=30, radius=4, height=30, dur=0.9, color="main", delay=0.06),
              FX("burst", anchor="front", dist=35, size=3.0, count=26, dur=1.2, color="second", motif="feather"),
              FX("ring", anchor="front", dist=35, radius=8, dur=0.7, width=1.2, count=2, color="main"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        Tail("She stays low in the curtsy, wings spread, while embers drift up from the candles."),
        K(0.32, S(lt=(-6, 0, 0), lt_p=(0, -0.7, 0), head=(-4, 0, 0), R=(0.7, -0.35, 0.35, 0.9),
                  L=(-0.7, -0.35, 0.35, 0.9), feet=kneel("L")), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.6, count=18, dur=1.6, color="second", motif="ember")]),
    ], notes="Back turned in her wings, a tail-flick fans three feathers, round in the air to land facing them; "
             "recast: a curtsy lights them as candles."),
    strike=strike("cone", knock="none", power=6, reach=35, angle=40, flinch=0.3),
    release_strike=strike("line", knock="none", power=0, reach=45, width=6, damage=False, shed_every=10),
    release_motion=dash("VFX_Dash", "Land", 45),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.4, dur=0.4, loop=True, color="second"),
             FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, loop=True, color="main")],
)

# =========================================================================================== X: Take the Bird, Not the Cage
# Stage 1 (lock ~1.2 s): the cage raised on one leg, its bells jingling (the warning); the heave at ~0.65 s; the cage
# arcs 40 studs (0.5 s, sidestep it) and she claps as it snaps shut on the first enemy (root 1.2 s, bells reveal 4 s).
# Recast (0.8 s, on hit): Burst the Cage - she jingles the bells by her ear and it bursts at once: launch 8 studs and
# 3 feathers shed around them (Payoff). Without it the cage bursts by itself when the 1.2 s root ends, after the M1s.
X = Move(
    tap=Clip([
        # the cage held high in both hands, standing on one leg like a heron, its bells trembling
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, 0.0, 0), ut=(8, 0, 0), R=(0.2, 1, -0.15, 0.85), L=(-0.2, 1, -0.15, 0.85),
                  rw=(0, 0, -20), lw=(0, 0, 20), feet=toe_l(0.0), legs=knee_lift("R", 95, -110)),
          ease="inout", label="gather", hold=0.1, tremble=1.6, sfx=["the_firebird/cage_bells"],
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.5, color="second"),
              FX("burst", anchor="hands", size=1.0, count=8, dur=0.5, color="accent", motif="spark")]),
        # wind back: arched, the cage swung behind her head, a step back
        K(0.16, S(lt=(20, 0, 0), lt_p=(0, -0.3, 0), ut=(16, 0, 0), head=(-6, 0, 0), R=(0.25, 0.7, 0.7, 0.95),
                  L=(-0.25, 0.7, 0.7, 0.95), feet=lunge("L", 1.0)), ease="inout", hold=0.04, tremble=1.0),
        # the throw-in: a two-handed heave, deep lunge, the cage arcs 40 studs
        K(0.1, S(lt=(-34, 0, 0), lt_p=(0, -0.75, 0), ut=(-14, 0, 0), R=(0.15, -0.1, -1, 0.95),
                 L=(-0.15, -0.1, -1, 0.95), feet=lunge("L", 1.6)), snap=0.2, hitstop=0.06, mark="Release",
          label="release",
          fx=[FX("projectile", anchor="hands", size=4.5, range=40, speed=80, lob=True, trail=True, impact=False,
                 color="second"),
              FX("hero", shape="cage", species="birdcage", anchor="feet", dist=40, size=12, strike=0.45, dur=3.0,
                 color="second", color2="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # she rises out of the lunge following its arc, hands still reaching after it
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(-8, 0, 0), R=(0.25, 0.2, -0.9, 0.9),
                  L=(-0.25, 0.2, -0.9, 0.9), feet=lunge("L", 1.3)), ease="inout"),
        # it snaps shut: she claps her hands together
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), R=(-0.05, 0.25, -0.9, 0.7),
                  L=(0.05, 0.25, -0.9, 0.7), feet=stand(0.6)), snap=0.15, tier="Heavy", hit=True, hold=0.12,
          sfx=["the_firebird/cage_shut"],
          fx=[FX("ring", anchor="front", dist=40, radius=9, dur=0.6, width=1.6, color="main"),
              FX("burst", anchor="front", dist=40, size=2.0, count=16, dur=0.6, color="accent", motif="spark")]),
        Cut("Burst the Cage", window=0.8, on_hit=True,
            strike=strike("circle", knock="up", power=9, radius=8, centre=40, launch=8),
            notes="She jingles the bells and the cage bursts now: launch 8 studs and 3 feathers shed around them. "
                  "Skip it to keep them rooted the full 1.2 s for the M1s; it bursts by itself when the root ends."),
        # the bells ring: she shakes her hands by her ear, bouncing on her toes
        K(0.1, S(lt=(4, 22, 6), lt_p=(0, 0.05, 0), ut=(4, 12, 8), R=(-0.1, 0.8, -0.3, 0.6),
                 L=(0.15, 0.75, -0.3, 0.55), rw=(0, 0, -25), lw=(0, 0, 25), feet=tiptoe(0.5)),
          sfx=["the_firebird/cage_bells"],
          fx=[FX("burst", anchor="front", dist=40, size=1.4, count=10, dur=0.5, color="second", motif="spark")]),
        K(0.1, S(lt=(4, -22, -6), lt_p=(0, 0.05, 0), ut=(4, -12, -8), R=(-0.15, 0.75, -0.3, 0.55),
                 L=(0.1, 0.8, -0.3, 0.6), rw=(0, 0, 25), lw=(0, 0, -25), feet=tiptoe(0.5))),
        # the cage bursts: arms flung up and apart, on one toe, the other leg back
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.8, 0.6, 0.1, 0.95),
                  L=(-0.8, 0.6, 0.1, 0.95), feet=toe_r(0.2), legs=ARABESQUE_L),
          snap=0.2, tier="Heavy", payoff=True, hit=True, sfx=["the_firebird/cage_burst"],
          fx=[FX("burst", anchor="front", dist=40, size=4.0, count=40, dur=1.4, color="second", motif="feather"),
              FX("pillar", anchor="front", dist=40, radius=4, height=40, dur=0.7, color="main"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.4, dur=0.25)]),
        Tail("Arms flung wide on one toe, the other leg back, while the feathers drift down around them."),
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), R=(0.85, 0.45, 0.25, 0.95),
                 L=(-0.85, 0.45, 0.25, 0.95), feet=toe_r(0.2), legs=ARABESQUE_L), ease="inout", hold=0.4),
    ], notes="Cage held high on one leg, a throw-in heave, a clap as it shuts; recast: the bells jingled and it bursts "
             "into feathers."),
    strike=strike("circle", knock="none", power=6, radius=5, centre=40, root=1.2),
    release_strike=strike("circle", knock="none", power=0, radius=5, centre=20, damage=False, trap_s=12, root=1.5),
    hold_fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=0.8, count=6, dur=0.4, loop=True, color="accent", motif="spark")],
)

# =========================================================================================== C: Every Feather Flies Home
# Stage 1 (lock ~1.2 s): she beckons every feather on the field (a rising chime: the warning), hauls them in hand over
# hand through her foes (a sixth of the damage per feather; 4+ through one enemy: 0.8 s stun) and arches back as they
# strike her wings; she heals 2% per feather caught. Recast (0.7 s): Fan Them Out - she whirls and throws the caught
# feathers straight back out as a fan of flame (14 studs) that re-plants up to 6 of them in a ring round her, instead of
# healing from them.
C = Move(
    tap=Clip([
        # she beckons every feather home: reaching far forward, palms up, wide and low
        K(0.25, S(lt=(-24, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.45, 0.05, -0.9, 0.95),
                  L=(-0.45, 0.05, -0.9, 0.95), rw=(0, 0, 60), lw=(0, 0, -60), feet=wide(1.1)),
          ease="inout", label="gather", hold=0.15, tremble=1.4, sfx=["the_firebird/recall"],
          fx=[FX("ring", anchor="feet", radius=60, dur=0.8, width=1.4, color="second"),
              FX("charge", anchor="hands", size=3.0, dur=0.5, color="main")]),
        # hand over hand she hauls them in: the right arm, turning
        K(0.12, S(lt=(4, -30, 0), lt_p=(0, -0.5, 0), ut=(6, -20, 0), R=(0.6, -0.2, 0.5, 0.75),
                  L=(-0.3, 0.1, -0.95, 0.95), feet=wide(1.05)), snap=0.15, tier="Light", hit=True, label="release",
          fx=[FX("tether", anchor="hand_r", dist=36, width=1.4, dur=0.5, color="main"),
              FX("beam", anchor="front", length=60, width=3.5, dur=0.45, color="second")]),
        # the left arm
        K(0.12, S(lt=(4, 30, 0), lt_p=(0, -0.5, 0), ut=(6, 20, 0), L=(-0.6, -0.2, 0.5, 0.75),
                  R=(0.3, 0.1, -0.95, 0.95), feet=wide(1.05)), snap=0.15, tier="Light", hit=True,
          fx=[FX("tether", anchor="hand_l", dist=36, width=1.4, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=20, size=2.0, count=16, dur=0.5, color="second", motif="feather")]),
        # both at once: she is jerked back by their arrival and arches back as they strike her wings
        K(0.1, S(lt=(26, 0, 0), lt_p=(0, -0.25, 0), ut=(18, 0, 0), head=(-12, 0, 0), R=(0.7, 0.2, 0.55, 0.9),
                 L=(-0.7, 0.2, 0.55, 0.9), feet=lunge("R", 0.9)), snap=0.2, tier="Heavy", hit=True,
          sfx=["the_firebird/catch"],
          fx=[FX("burst", anchor="root", size=3.4, count=36, dur=0.8, color="main", motif="feather"),
              FX("ring", anchor="root", radius=10, dur=0.5, width=1.6, air=True, color="second"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.45, dur=0.3)]),
        # she folds the caught feathers to her chest in both wings, poised on her toes
        K(0.24, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(-0.25, 0.25, -0.6, 0.55),
                  L=(0.25, 0.25, -0.6, 0.55), feet=tiptoe(0.5)), ease="inout", hold=0.08,
          fx=[FX("aura", anchor="root", size=1.8, dur=1.0, color="second")]),
        Cut("Fan Them Out", window=0.7,
            strike=strike("circle", knock="back", power=8, radius=14),
            notes="She whirls and throws the caught feathers back out as a 14-stud fan of flame that re-plants up "
                  "to 6 of them round her, instead of healing 2% from each."),
        # she whirls once with them
        K(0.3, S(lt=(-4, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), R=(0.65, 0.7, 0.4, 0.95),
                 L=(-0.65, 0.7, 0.4, 0.95), feet=tiptoe(0.45)), spin=-360,
          fx=[FX("slash", anchor="root", radius=9, arc=360, tilt=12, spin=-1, width=2.0, dur=0.4, color="second",
                 particles=True, delay=-0.25)]),
        # and opens the fan of flame behind her: the feathers scatter and plant in a ring
        K(0.12, S(lt=(-2, 0, 0), lt_p=(0, 0.1, 0), ut=(16, 0, 0), head=(-6, 0, 0), R=(0.75, 0.6, 0.55, 0.95),
                  L=(-0.75, 0.6, 0.55, 0.95), feet=tiptoe(0.45)), snap=0.12, tier="Medium", hit=True, hold=0.12,
          sfx=["the_firebird/fan_flame"],
          fx=[FX("cone", anchor="root", length=14, angle=160, dur=0.9, color="main"),
              FX("ring", anchor="feet", radius=14, dur=0.6, width=2.0, color="second"),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.2, color="second", motif="feather")]),
        Tail("The fan of flame held open behind her, up on her toes, as the embers settle."),
        K(0.3, S(lt=(-2, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-4, 0, 0), R=(0.7, 0.45, 0.5, 0.95),
                 L=(-0.7, 0.45, 0.5, 0.95), feet=tiptoe(0.4)), ease="inout", hold=0.4, tremble=0.6,
          fx=[FX("aura", anchor="root", size=2.0, dur=1.2, color="second"),
              FX("burst", anchor="root", size=2.4, count=20, dur=1.5, color="second", motif="ember")]),
    ], notes="Beckon the feathers, haul them in hand over hand, arch back as they arrive, fold them in; recast: spin and "
             "open a fan of flame that throws them back out."),
    strike=strike("line", knock="pull", power=9, reach=60, width=10, stun_at=4),
    release_strike=strike("point", knock="none", power=0, centre=40, damage=False, ally=True, feathers=3, buff_s=10),
    hold_fx=[FX("ring", anchor="feet", radius=14, dur=0.4, width=0.9, loop=True, color="second"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: Dance of the Enchanted Court
# Stage 1 (lock ~1.45 s): arms rise into fifth position on one toe while the 30-stud ring of firelight flares for 0.8 s
# (a crashing chord: the warning); the court is swept into the dance and she whips three fouette turns (a flame hit
# each, a feather shed on every dancer). The whirl runs 1.2 s (0.8-2.0 s) and then flings them 12 studs outward, dizzy.
# Recast (0.6 s): Grand Jete - a split-leap that ends the dance at once and flings the court INWARD to her feet
# (0.6 s knockdown, Payoff) instead of outward; then the reverence.
FIFTH = S(lt=(4, 0, 0), lt_p=(0, 0.08, 0), ut=(10, 0, 0), R=(0.15, 1, -0.2, 0.9), L=(-0.15, 1, -0.2, 0.9),
          feet=toe_l(0.25), legs=knee_lift("R", 55, -110))
V = Move(
    tap=Clip([
        # she blazes up: arms rise into fifth position, on one toe; the ring of firelight flares
        K(0.36, FIFTH, ease="inout", label="gather", hold=0.44, tremble=1.5, sfx=["the_firebird/court_chord"],
          fx=[FX("ring", anchor="feet", radius=30, dur=0.8, width=2.4, count=2, color="main"),
              FX("zone", anchor="feet", radius=30, dur=2.0, runes=True, color="second"),
              FX("aura", anchor="root", size=1.8, dur=2.0, color="main")]),
        # three fouette turns: the leg whips out to the side, the arms open, and round she goes
        K(0.22, S(lt=(0, 0, -6), lt_p=(0, 0.05, 0), ut=(4, 0, 0), R=(0.95, 0.15, -0.1, 0.95),
                  L=(-0.4, 0.6, -0.5, 0.8), feet=toe_l(0.25), legs=FOUETTE_R), spin=360, hit=(-0.15, 0.02),
          tier="Light", label="release", sfx=[SFX("the_firebird/shed", delay=0.1)],
          fx=[FX("slash", anchor="root", radius=30, arc=360, tilt=4, spin=1, width=3.0, dur=0.4, color="main",
                 particles=True, delay=-0.18),
              FX("cyclone", anchor="root", radius=12, height=14, dur=1.2, color="second", delay=-0.18)]),
        K(0.22, S(lt=(0, 0, 6), lt_p=(0, 0.05, 0), ut=(4, 0, 0), R=(0.4, 0.6, -0.5, 0.8), L=(-0.95, 0.15, -0.1, 0.95),
                  feet=toe_l(0.25), legs=FOUETTE_R), spin=360, hit=(-0.15, 0.02), tier="Light",
          fx=[FX("slash", anchor="root", radius=28, arc=360, tilt=10, spin=1, width=2.6, dur=0.38, color="second",
                 particles=True, delay=-0.18)]),
        # the third turn closes into a passe, arms rounded high: poised for the leap
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, 0.08, 0), ut=(8, 0, 0), R=(0.35, 0.85, -0.3, 0.8), L=(-0.35, 0.85, -0.3, 0.8),
                 feet=toe_l(0.25), legs=knee_lift("R", 60, -115)), spin=360, hit=(-0.15, 0.0), tier="Light",
          fx=[FX("slash", anchor="root", radius=26, arc=360, tilt=14, spin=1, width=2.6, dur=0.34, color="main",
                 particles=True, delay=-0.16),
              FX("burst", anchor="root", size=2.4, count=24, dur=0.7, color="main", motif="feather")]),
        Cut("Grand Jete", window=0.6,
            strike=strike("circle", knock="pull", power=10, radius=30, knockdown=0.6),
            notes="A split-leap ends the dance at once and flings the whole court inward to her feet (0.6 s "
                  "knockdown) instead of 12 studs outward and dizzy."),
        # a quick plie, arms dropping
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), R=(0.5, -0.3, -0.4, 0.85),
                  L=(-0.5, -0.3, -0.4, 0.85), feet=lunge("L", 1.0)), ease="inout"),
        # the grand jete: a split-leap over the centre; the court is flung in beneath her
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, 2.4, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.7, 0.55, -0.4, 0.95),
                  L=(-0.7, 0.55, 0.4, 0.95), legs=SPLIT_AIR, air=True), snap=0.15, tier="Heavy", payoff=True,
          hit=True, sfx=["the_firebird/jete"],
          fx=[FX("ring", anchor="feet", radius=30, dur=0.7, width=3.4, count=3, color="main"),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.0, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.14, color="core"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # land
        K(0.24, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), R=(0.6, -0.2, 0.6, 0.95), L=(-0.6, -0.2, 0.6, 0.95),
                  feet=lunge("L", 0.9)), ease="in", mark="Land"),
        Tail("She sinks into a deep reverence, wings swept low behind her."),
        K(0.4, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(-14, 0, 0), R=(0.7, -0.35, 0.55, 0.95),
                 L=(-0.6, -0.5, -0.4, 0.9), feet=kneel("R")), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.8, color="second", motif="feather")]),
    ], notes="Fifth position on one toe for 0.8 s, three whipping fouette turns; recast: a grand jete that flings the "
             "court in; a reverence."),
    strike=strike("circle", knock="back", power=12, radius=30, whirl=1.2),
    release_strike=strike("circle", knock="none", power=6, radius=8, origin="feathers", whirl=0.8),
    hold_fx=[FX("ring", anchor="feet", radius=10, dur=0.4, width=1.0, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Lullaby for the Deathless Court
# 0-1.2 s she bows and rises singing (SuperArmorStart at once; the lullaby is the warning); 1.2-3.2 s the court grows
# drowsy while she rocks the song; 3.2-4.7 s they sleep while she cradles the egg; at 4.7 s she tears it open and every
# feather erupts in a pillar of dawn (Impact, Ultimate); tail: her wings raised to the sunrise.
SING_L = S(lt=(4, 0, 10), lt_p=(0, 3.0, 0), ut=(6, 10, 8), head=(6, 0, 8), R=(-0.3, 0.1, -0.6, 0.45),
           L=(-0.85, 0.45, -0.35, 0.95), lw=(0, 0, -40), feet=air(0.3, 0.9), legs=TUCK, air=True)
SING_R = S(lt=(4, 0, -10), lt_p=(0, 3.1, 0), ut=(6, -10, -8), head=(6, 0, -8), L=(0.3, 0.1, -0.6, 0.45),
           R=(0.85, 0.45, -0.35, 0.95), rw=(0, 0, 40), feet=air(0.3, 0.9), legs=TUCK, air=True)
F = Move(
    tap=Clip([
        # she bows, folded in her wings; the court falls quiet
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(-18, 0, 0), **WRAPPED, feet=stand(0.5)),
          ease="inout", hold=0.1, mark="SuperArmorStart", sfx=["the_firebird/lullaby"],
          fx=[FX("darken", intensity=0.45, dur=6.0),
              FX("field", anchor="feet", radius=60, dur=5.0, color="second"),
              FX("charge", anchor="root", size=4.0, dur=0.8, color="main")]),
        # she floats up, singing: one hand at her heart, the other sweeping out; 12 feathers shower down
        K(0.8, S(lt=(8, 0, 0), lt_p=(0, 2.6, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(-0.3, 0.1, -0.6, 0.45),
                 L=(-0.8, 0.5, -0.5, 0.95), lw=(0, 0, -40), feet=air(0.3, 0.6), air=True),
          ease="inout", mark="VFX_Windup",
          fx=[FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.2, color="second"),
              FX("meteor", anchor="feet", dist=20, radius=48, count=12, size=3, dur=1.4, color="main"),
              FX("burst", anchor="root", size=3.0, count=20, dur=2.0, color="second", motif="note")]),
        # the lullaby rocks side to side, embers falling like snow: the court grows drowsy
        K(0.5, SING_R, ease="inout",
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.4, color="second", motif="ember")]),
        K(0.5, SING_L, ease="inout", hit=(0.0, 0.3),
          fx=[FX("ring", anchor="feet", radius=60, dur=1.0, width=1.0, color="accent")]),
        K(0.5, SING_R, ease="inout",
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="accent", motif="note")]),
        # they fall asleep: the last soft rock
        K(0.5, SING_L, ease="inout", label="gather",
          fx=[FX("burst", anchor="root", size=3.0, count=16, dur=1.6, color="second", motif="note")]),
        # she cradles the glowing egg high over her head while they sleep
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.15, 0.95, 0.0, 0.8),
                 L=(-0.15, 0.95, 0.0, 0.8), feet=air(0.35, 0.8), legs=TUCK, air=True), ease="inout", hold=0.6,
          tremble=1.8, label="release",
          fx=[FX("hero", shape="orb", species="egg", anchor="head", dist=0, size=10, strike=0.8, dur=2.4,
                 color="core", color2="second"),
              FX("charge", anchor="hands", size=5.0, dur=0.8, color="core")]),
        # she tears it open: arms flung apart, a star in the air
        K(0.1, S(lt=(14, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.9, 0.45, 0.1, 0.95),
                 L=(-0.9, 0.45, 0.1, 0.95), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.12,
          sfx=["the_firebird/egg_crack"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("burst", anchor="head", size=7.0, count=50, dur=1.0, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # she dives to one knee and every feather erupts in a pillar of dawn
        K(0.24, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.6, -0.6, 0.45, 0.95),
                  L=(-0.6, -0.6, 0.45, 0.95), feet=kneel("L")), ease="in", hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.2"],
          fx=[FX("pillar", anchor="front", dist=0, radius=10, height=160, dur=1.0, color="core"),
              FX("pillar", anchor="front", dist=22, radius=6, height=120, dur=1.0, color="main", delay=0.1),
              FX("pillar", anchor="front", dist=40, radius=6, height=120, dur=1.0, color="second", delay=0.2),
              FX("spikes", anchor="feet", pattern="ring", length=60, count=12, height=12, dur=1.4, color="second"),
              FX("ring", anchor="feet", radius=60, dur=1.0, width=5.0, count=3, color="main"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.2, color="second", motif="feather"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.6, -0.55, 0.5, 0.95),
                 L=(-0.6, -0.55, 0.5, 0.95), feet=kneel("L")), hold=0.35, hit=(0.0, 0.3),
          fx=[FX("pillar", anchor="front", dist=12, radius=6, height=120, dur=0.9, color="core"),
              FX("pillar", anchor="front", dist=32, radius=6, height=120, dur=0.9, color="main", delay=0.15)]),
        Tail("Still on one knee, she raises both wings to the sunrise."),
        K(0.6, S(lt=(4, 0, 0), lt_p=(0, -0.75, 0), ut=(16, 0, 0), head=(-14, 0, 0), R=(0.55, 0.8, 0.1, 0.95),
                 L=(-0.55, 0.8, 0.1, 0.95), feet=kneel("L")), ease="inout", hold=0.8,
          fx=[FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.0, color="core"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="ember")]),
    ], notes="Bow, float up singing for 1.2 s, rock the lullaby while they grow drowsy and fall asleep, cradle the egg, "
             "tear it open at 4.7 s, dive to one knee as pillars rise; wings raised to the sunrise."),
    strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=60, pillar_radius=6),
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
      snap=0.2, hold=0.3, sfx=["the_firebird/heartbeat"],
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=1.2, color="main")]),
    K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(-14, 0, 0), **WRAPPED, feet=squat(0.6)),
      snap=0.25, hold=0.35, sfx=["the_firebird/heartbeat"],
      fx=[FX("ring", anchor="feet", radius=20, dur=0.7, width=1.6, color="second")]),
    # she unfurls, rising to stand, wings opening slowly
    K(0.7, S(lt=(4, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.8, 0.2, -0.3, 0.95),
             L=(-0.8, 0.2, -0.3, 0.95), feet=tiptoe(0.4)), ease="inout",
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="second")]),
    # palms joined overhead in a point of flame, she rises off the ground
    K(0.7, S(lt=(6, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.1, 1, 0.0, 0.95),
             L=(0.1, 1, 0.0, 0.95), feet=air(0.2, 0.3), legs=DIVE_AIR, air=True), ease="inout", hold=0.5, tremble=1.4,
      mark="VFX_Windup", sfx=["the_firebird/lullaby"],
      fx=[FX("pillar", anchor="feet", radius=4, height=120, dur=1.0, color="second"),
          FX("rays", anchor="feet", radius=26, count=8, height=150, dur=2.2, color="core")]),
    # the change: wings flung wide, back arched, a burst of sunrise
    K(0.14, S(lt=(16, 0, 0), lt_p=(0, 3.2, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.95, 0.35, 0.3, 0.95),
              L=(-0.95, 0.35, 0.3, 0.95), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.2,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="bird", species="phoenix", anchor="feet", dist=0, size=44, strike=0.2, dur=3.6,
             color="main", color2="second"),
          FX("burst", anchor="root", size=6.0, count=55, dur=1.2, color="second", motif="feather"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # she turns slowly in the air, beating her new wings: down, up, down
    K(0.5, S(lt=(6, 0, 0), lt_p=(0, 3.0, 0), ut=(6, 0, 0), R=(0.8, -0.45, 0.25, 0.95), L=(-0.8, -0.45, 0.25, 0.95),
             feet=air(0.4, 0.4), legs=DIVE_AIR, air=True), spin=360, ease="inout", sfx=["the_firebird/wingbeat"],
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=5, color="second", delay=-0.4)]),
    K(0.3, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(12, 0, 0), R=(0.7, 0.7, 0.3, 0.95), L=(-0.7, 0.7, 0.3, 0.95),
             feet=air(0.4, 0.4), legs=DIVE_AIR, air=True), ease="inout",
      fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.2, color="accent", motif="star")]),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, 3.0, 0), ut=(4, 0, 0), R=(0.85, -0.4, 0.2, 0.95), L=(-0.85, -0.4, 0.2, 0.95),
             feet=air(0.4, 0.4), legs=DIVE_AIR, air=True), ease="inout", sfx=["the_firebird/wingbeat"],
      fx=[FX("ring", anchor="root", radius=16, dur=0.7, width=1.6, air=True, color="second")]),
    # she glides down into an arabesque on the left toe and holds it
    K(0.6, S(lt=(-18, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.85, 0.4, 0.2, 0.95),
             L=(-0.3, 0.75, -0.5, 0.95), feet=toe_l(0.2), legs=ARABESQUE_R), ease="inout",
      mark="Land", hold=0.7, sfx=["the_firebird/shed"],
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="second"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="second", motif="feather")]),
], notes="Curled in her wings like an egg, two heartbeats, unfurls, rises, bursts into the bird-woman, lands in "
         "arabesque.")


# =========================================================================================== v5 extras
# Passive: hold jump in the air to fly at sprint speed (up to 4 s), body stretched out, wings beating every 0.5 s and
# shedding a feather every 15 studs. Looped.
_FLY_UP = S(lt=(-58, 0, 0), lt_p=(0, 0.2, 0), ut=(-6, 0, 0), head=(42, 0, 0), R=(0.55, 0.8, 0.25, 0.9),
            L=(-0.55, 0.8, 0.25, 0.9), feet=air(0.3, 0.3), legs=DIVE_AIR, air=True)
FLIGHT = Extra("Flight", Clip([
    K(0, _FLY_UP),
    # the downstroke: both wings driven down and back, the body lifting
    K(0.2, S(lt=(-52, 0, 0), lt_p=(0, 0.45, 0), ut=(-2, 0, 0), head=(38, 0, 0), R=(0.65, -0.7, 0.3, 0.9),
             L=(-0.65, -0.7, 0.3, 0.9), feet=air(0.3, 0.3), legs=DIVE_AIR, air=True), ease="in",
      sfx=["the_firebird/wingbeat"],
      fx=[FX("trail", anchor="hands", dur=0.3, width=1.6, afterimages=2, color="main"),
          FX("burst", anchor="root", size=1.2, count=8, dur=0.6, color="second", motif="ember")]),
    # the wings fold slightly and sweep up again
    K(0.3, _FLY_UP, ease="inout"),
], loop=True, notes="Passive flight: stretched out like a diving bird, the wings driven down every 0.5 s, embers "
                    "streaming."), role="passive")

# Passive (Element): an M1 from a player without Iron Will passes through her flame. She sways aside like a candle flame
# in a draught, her body smearing to fire, and re-forms.
FLICKER = Extra("Flicker", Clip([
    K(0.08, S(lt=(6, 0, 26), lt_p=(0, -0.25, 0), ut=(8, -18, 28), head=(-8, 14, 16), R=(0.85, 0.3, 0.5, 0.85),
              L=(-0.2, 0.6, 0.6, 0.7), feet=tiptoe(0.5)), ease="out", mark="VFX_Phase",
      sfx=["the_firebird/flicker"],
      fx=[FX("trail", anchor="root", dur=0.35, width=2.4, afterimages=4, color="main"),
          FX("burst", anchor="root", size=2.0, count=16, dur=0.5, color="second", motif="ember")]),
    K(0.12, S(lt=(2, 0, -14), lt_p=(0, -0.1, 0), ut=(2, 10, -18), head=(-2, -10, -10), R=(0.3, 0.55, 0.6, 0.7),
              L=(-0.85, 0.25, 0.45, 0.85), feet=tiptoe(0.5)), ease="inout"),
    K(0.12, S(lt=(-4, 0, 6), lt_p=(0, -0.25, 0), ut=(0, -4, 6), head=(4, 4, 0), R=(0.55, -0.45, 0.15, 0.85),
              L=(-0.55, -0.45, 0.15, 0.85), feet=stand(0.55)), ease="inout", hold=0.08,
      fx=[FX("aura", anchor="root", size=1.4, dur=0.5, color="main")]),
], notes="An M1 passes through her: she sways aside like a candle flame and re-forms."), role="passive")

# Overlay (upper body): the field holds every feather it can (12, or 18 awakened). She shakes out both wings and the bare
# quills flare: enemies can read that the next Every Feather Flies Home is the biggest it can be.
WING_SHAKE = Extra("WingShake", Clip([
    K(0.12, S(lt=(-2, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(6, 0, 0), **WRAPPED, feet=stand(0.6)),
      ease="inout"),
    K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.8, 0.55, 0.35, 0.9),
             L=(-0.8, 0.55, 0.35, 0.9), feet=stand(0.6)), snap=0.2, sfx=["the_firebird/full_plumage"],
      fx=[FX("burst", anchor="root", size=2.6, count=26, dur=0.9, color="second", motif="feather"),
          FX("ring", anchor="root", radius=6, dur=0.5, width=1.0, air=True, color="main")]),
    K(0.07, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.85, 0.45, 0.3, 0.9),
              L=(-0.75, 0.62, 0.38, 0.9), feet=stand(0.6))),
    K(0.07, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.75, 0.62, 0.38, 0.9),
              L=(-0.85, 0.45, 0.3, 0.9), feet=stand(0.6))),
    K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.6, 0.1, 0.45, 0.85),
              L=(-0.6, 0.1, 0.45, 0.85), feet=stand(0.6)), ease="inout", hold=0.15),
], mask="upper", notes="The field is full of feathers (upper body): she shakes out both wings and the quills flare."),
    role="overlay")

# C hold, Wave It and I Will Come: an ally she gave feathers to waves them, and she streaks to their side as a comet from
# up to 60 studs; the feathers burst in a 12-stud flare where she lands.
ANSWER = Extra("Answer", Clip([
    # she hears it: a spring down, head snapping round, wings flung back
    K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(-10, 0, 0), R=(0.6, -0.2, 0.75, 0.9),
              L=(-0.6, -0.2, 0.75, 0.9), feet=squat(0.9)), ease="inout", hold=0.04, sfx=["the_firebird/answer"],
      fx=[FX("charge", anchor="root", size=2.4, dur=0.3, color="main")]),
    # the comet: stretched out flat, wings swept back
    K(0.1, S(lt=(-70, 0, 0), lt_p=(0, 1.6, 0), ut=(-6, 0, 0), head=(48, 0, 0), R=(0.35, -0.2, 0.9, 0.9),
             L=(-0.35, -0.2, 0.9, 0.9), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True), mark="VFX_Dash",
      fx=[FX("trail", anchor="root", dur=0.6, width=3.4, afterimages=6, color="main"),
          FX("burst", anchor="root", size=2.0, count=18, dur=0.8, color="second", motif="feather")]),
    K(0.26, S(lt=(-66, 0, 0), lt_p=(0, 1.4, 0), ut=(-4, 0, 0), head=(44, 0, 0), R=(0.3, -0.25, 0.92, 0.9),
              L=(-0.3, -0.25, 0.92, 0.9), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True), ease="linear"),
    # she lands beside them in a low crouch, wings flung wide: the feathers burst in a flare
    K(0.12, S(lt=(-18, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.95, 0.1, 0.2, 0.9),
              L=(-0.95, 0.1, 0.2, 0.9), feet=kneel("R")), ease="in", tier="Medium", hit=True, hold=0.12,
      mark="Land",
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=2.4, count=2, color="main"),
          FX("burst", anchor="root", size=4.0, count=36, dur=1.2, color="second", motif="feather"),
          FX("flash", intensity=0.2, dur=0.1, color="core")]),
    # she rises with one wing held out over her ally's side
    K(0.3, S(lt=(0, 0, 0), lt_p=(0, -0.3, 0), ut=(6, -10, 0), head=(-4, 20, 0), R=(0.45, -0.3, 0.3, 0.85),
             L=(-0.85, 0.35, -0.2, 0.9), feet=stand(0.7)), ease="inout", hold=0.3,
      fx=[FX("aura", anchor="root", size=1.8, dur=1.0, color="main")]),
], notes="An ally waves the feathers: she streaks to their side as a comet and lands in a 12-stud flare."),
    role="outcome", key="C", strike=strike("circle", knock="back", power=6, radius=12),
    motion=dash("VFX_Dash", "Land", 60))

KIT = Kit("The Firebird", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[FLIGHT, FLICKER, WING_SHAKE, ANSWER],
          notes="v5: Light the Candles, Burst the Cage, Fan Them Out and Grand Jete recasts; flight, the flicker, the "
                "wing-shake at a full field and the answer to a waved feather.")
