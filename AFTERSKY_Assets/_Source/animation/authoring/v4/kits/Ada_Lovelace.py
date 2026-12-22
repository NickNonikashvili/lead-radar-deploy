"""Ada Lovelace (Historical, bare hands: a brass loom shuttle on golden thread): The Enchantress of Number.

  M1   four: an overhand whip-crack lash, a backhand sidearm lash with the left, a turning lash that circles her,
       and the reel: both hands haul the thread in hand over hand, leaning back.
  Z    Jacquard Cards. Record (no program): one riffle, the deck cocked at her left shoulder, a backhand fan of
       five cards, a blank card plucked back and held up (Record opens). Run (a variant, program loaded): the deck
       slotted over her shoulder into the ghost Engine, its lever hauled down, the cards fan out past her. Hold:
       Backing the Cards - riffled backward, run, and a finger winds the Engine back for a second run.
  X    Flyology: wings snap on, two flaps up, knee cocked, a straight-legged diving kick, landing low. Recast on
       hit (Take Wing): one great flap over them and a glide away. Hold: whistles up the steam horse and rides it.
  C    No Pretensions to Originate: the finger raised, en garde, a lunge shoots the gold thread, three punches of
       holes write the Order. Recast on hit (Pull Taut): hauled in leaning back; then a wagging finger. Hold: the
       thread whirled round her and snapped into a ring.
  V    Twenty-Four Thousand Cards: palms smooth the grid, she sits at a phantom loom, four passes. Recast (Stitch):
       three more, she rises and stamps the portrait; admires it. Hold: an upright loom and a hanging tapestry.
  F    Note G: sweeps the Engine up behind her, turns its crank twice, six volleys conducted hand by hand and each
       bigger, rises as the three ghost Engines lock in, and drives both palms down into the piston beam.
  Awaken  The Engine That Was Built: kneels writing Note G, scribbles, flings the page up, rises turning with her
       arms crossed in the card-silk, flings them open, the Engine stands behind her, she lands and points.
"""
from powers_v4_lib import *  # noqa: F401,F403

HIP_L = (-0.35, -0.85, 0.2, 0.55)
HIP_R = (0.35, -0.85, 0.2, 0.55)

# =========================================================================================== M1: loom shuttle
M1 = [
    # 1. an underhand rising lash: crouched with the arm trailing low behind, whipped up the line onto her toes
    Clip([
        K(0.14, S(lt=(-22, -14, 0), lt_p=(0, -0.85, 0), ut=(-10, -12, 0), head=(14, 0, 0), R=(0.45, -0.75, 0.5, 0.95),
                  L=(-0.35, -0.2, -0.85, 0.8), feet=lunge("L", 1.1))),
        K(0.08, S(lt=(14, 16, 0), lt_p=(0, 0.05, 0), ut=(10, 12, 0), head=(-10, 0, 0), R=(0.1, 0.65, -0.75, 1),
                  rw=(50, 0, 0), L=(-0.5, -0.6, 0.4, 0.85), feet=tiptoe(0.6)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("tether", anchor="hand_r", dist=12, width=0.5, dur=0.3, color="second"),
              FX("slash", anchor="root", radius=12, arc=140, tilt=80, spin=-1, width=0.7, dur=0.22, color="second"),
              FX("burst", anchor="front", dist=12, size=1.0, count=8, dur=0.35, color="main", motif="card")]),
        K(0.16, S(lt=(8, 12, 0), lt_p=(0, -0.1, 0), ut=(6, 8, 0), head=(-6, 0, 0), R=(0.15, 0.45, -0.85, 0.95),
                  rw=(30, 0, 0), L=(-0.5, -0.6, 0.35, 0.8), feet=stand(0.6)), hold=0.08),
    ], notes="An underhand rising lash from a crouch onto her toes."),
    # 2. the left arm wound across to the right hip, then flung out flat to the left: a backhand sidearm lash
    Clip([
        K(0.12, S(lt=(0, -32, 0), lt_p=(0, -0.55, 0), ut=(0, -20, 0), L=(0.6, -0.35, -0.35, 0.72),
                  R=(0.5, -0.3, 0.4, 0.7), feet=wide(0.9))),
        K(0.08, S(lt=(-10, 30, 0), lt_p=(0, -0.7, 0), ut=(-4, 24, 0), L=(-0.85, -0.05, -0.5, 1), lw=(0, 0, -40),
                  R=(0.6, -0.1, 0.5, 0.8), feet=wide(1.0)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=12, arc=130, tilt=6, spin=1, width=0.7, dur=0.22, color="second"),
              FX("burst", anchor="front", dist=10, size=1.0, count=8, dur=0.35, color="main", motif="card")]),
        K(0.16, S(lt=(-6, 26, 0), lt_p=(0, -0.62, 0), ut=(0, 20, 0), L=(-0.9, -0.3, -0.35, 0.95),
                  R=(0.55, -0.3, 0.4, 0.75), feet=wide(0.95)), hold=0.08),
    ], notes="A backhand sidearm lash with the left hand."),
    # 3. a full turn to her right with the thread out at arm's length: it circles her and cracks in front
    Clip([
        K(0.1, S(lt=(-4, 24, 0), lt_p=(0, -0.45, 0), ut=(0, 10, 0), R=(-0.4, 0.1, -0.6, 0.7),
                 L=(-0.3, -0.5, 0.4, 0.7), feet=tiptoe(0.55))),
        K(0.28, S(lt=(-8, -10, 0), lt_p=(0, -0.3, 0), R=(1, 0.15, -0.2, 1), rw=(0, 0, 30), L=(-0.6, -0.3, -0.2, 0.8),
                  feet=tiptoe(0.6)), spin=-360, hit=(-0.12, 0.06), hitstop=0.06, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=-8, spin=-1, width=0.8, dur=0.32, color="second",
                 particles=True, delay=-0.25),
              FX("burst", anchor="front", dist=11, size=1.1, count=10, dur=0.4, color="main", motif="card")]),
        K(0.16, S(lt=(-10, -16, 0), lt_p=(0, -0.55, 0), ut=(-4, -10, 0), R=(0.7, -0.2, -0.65, 0.95),
                  L=(-0.6, -0.4, 0.1, 0.8), feet=wide(0.9)), ease="out", hold=0.06),
    ], notes="A turning lash: the thread circles her on tiptoe and cracks out front."),
    # 4. the reel: both hands catch the thread out front and haul it in hand over hand, leaning back
    Clip([
        K(0.12, S(lt=(-18, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), R=(0.1, 0.05, -1, 1), L=(-0.1, 0.0, -1, 1),
                  feet=lunge("L", 1.2))),
        K(0.1, S(lt=(12, -12, 0), lt_p=(0, -0.7, 0), ut=(8, -8, 0), R=(0.45, -0.55, 0.35, 0.6),
                 L=(-0.05, 0.05, -1, 1), feet=lunge("L", 1.3)), snap=0.15, hitstop=0.06, hit=True,
          fx=[FX("tether", anchor="hands", dist=12, width=0.7, dur=0.45, hand=True, color="second"),
              FX("burst", anchor="front", dist=5, size=1.0, count=8, dur=0.4, color="main", motif="card")]),
        K(0.12, S(lt=(22, 12, 0), lt_p=(0, -0.85, 0), ut=(12, 8, 0), R=(0.3, -0.2, -0.8, 0.85),
                  L=(-0.45, -0.55, 0.35, 0.6), feet=lunge("L", 1.45)), snap=0.15, hitstop=0.1,
          fx=[FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.5, color="second", motif="spark"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(10, 6, 0), lt_p=(0, -0.65, 0), ut=(6, 4, 0), R=(0.35, -0.55, -0.3, 0.7),
                 L=(-0.35, -0.6, 0.1, 0.7), feet=lunge("L", 1.3)), hold=0.12),
    ], notes="The reel: hand over hand, leaning back, the target tugged 4 studs in."),
]

# =========================================================================================== Z: Jacquard Cards
_APART = S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), R=(0.8, 0.1, -0.55, 0.8), L=(-0.8, 0.1, -0.55, 0.8),
           rw=(0, 0, -30), lw=(0, 0, 30), feet=wide(0.8))
_TOGETHER = S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), R=(-0.15, -0.05, -0.75, 0.55),
              L=(0.15, -0.05, -0.75, 0.55), feet=wide(0.8))
_COCKED = S(lt=(-6, 38, 0), lt_p=(0, -0.7, 0), ut=(-2, 22, 0), head=(0, -30, 0), R=(-0.6, 0.35, -0.25, 0.55),
            L=(-0.4, 0.2, 0.4, 0.6), feet=wide(1.0))
_FAN = S(lt=(-14, -34, 0), lt_p=(0, -0.6, 0), ut=(-6, -24, 0), head=(0, 26, 0), R=(0.75, 0.05, -0.65, 1),
         rw=(0, 0, 40), L=(-0.7, -0.3, 0.3, 0.85), feet=wide(1.05))
_CARD_UP = S(lt=(2, -10, 0), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(6, 0, 0), R=(0.1, 0.6, -0.5, 0.55),
             rw=(0, 0, -20), L=HIP_L, feet=stand(0.6))


def _fan_fx(anchor="hand_r", size=2.8, power=1.0):
    return [FX("projectile", anchor=anchor, size=size, range=40, speed=150, trail=True, color="main"),
            FX("projectile", anchor=anchor, size=size, range=40, speed=140, trail=True, color="main", delay=0.04),
            FX("projectile", anchor=anchor, size=size, range=40, speed=130, trail=True, color="main", delay=0.08),
            FX("cone", anchor="front", length=40, angle=30, dur=0.45, color="second"),
            FX("burst", anchor=anchor, size=1.8 * power, count=int(20 * power), dur=0.6, color="main", motif="card"),
            FX("shake", intensity=0.25 * power, dur=0.15)]


# RUN (a variant: Z tapped with a program loaded). She reaches back over her shoulder without looking and slots the
# deck into the ghost Engine clacking up behind her, hauls its lever down with a stamp, and the cards fan out past her.
Z_RUN = Move(tap=Clip([
    K(0.2, S(lt=(6, -16, 0), lt_p=(0, -0.3, 0), ut=(8, -26, 0), head=(0, 30, 0), R=(0.45, 0.75, 0.35, 0.85),
             L=(-0.5, 0.0, -0.6, 0.75), feet=stand(0.7)), ease="out", sfx=["ada_lovelace/program_run"],
      fx=[FX("hero", shape="emblem", species="gear", anchor="feet", dist=-5, size=12, strike=0.45, dur=2.8,
             color="second", color2="main"),
          FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.5, color="main", motif="card")]),
    # both hands up on the Engine's lever, on her toes
    K(0.14, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.22, 1, 0.12, 1),
              L=(-0.02, 1, 0.12, 1), feet=tiptoe(0.6)), ease="inout", label="gather", hold=0.1, tremble=1.2,
      fx=[FX("charge", anchor="hands", size=1.8, dur=0.4, color="second")]),
    # hauled down to her hip with a stamp: the Engine reads the deck and the cards fan out past her
    K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, -0.55, 0.1, 0.75),
             L=(0.1, -0.5, 0.05, 0.7), feet=wide(1.1)), snap=0.2, hit=True, tier="Light", mark="Release",
      label="release", sfx=["ada_lovelace/card_fan"],
      fx=_fan_fx(anchor="root", size=3.0) + [FX("ring", anchor="feet", radius=6, width=0.8, dur=0.4, color="second")]),
    # she steps aside, an open palm presenting the Engine's work
    K(0.22, S(lt=(-4, -30, 0), lt_p=(0, -0.35, 0), ut=(0, -20, 0), head=(0, 24, 0), R=(0.75, 0.2, -0.45, 0.9),
              rw=(0, 0, -30), L=HIP_L, feet=lunge("R", 1.0)), ease="out", hold=0.12),
    Tail("She dusts her palms together while the Engine clacks through the cards behind her."),
    K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(-0.12, -0.1, -0.45, 0.42),
              L=(0.12, -0.1, -0.45, 0.42), feet=stand(0.6)), ease="inout"),
    K(0.1, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(-0.08, -0.16, -0.45, 0.42),
             L=(0.16, -0.04, -0.45, 0.42), feet=stand(0.6)), ease="inout"),
    K(0.1, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(-0.16, -0.04, -0.45, 0.42),
             L=(0.08, -0.16, -0.45, 0.42), feet=stand(0.6)), ease="inout", hold=0.3),
], notes="Run: deck slotted into the ghost Engine over her shoulder, the lever hauled down, the cards fan out past her "
         "(stage 1, 0.9 s)."), strike=strike("cone", knock="back", power=7, reach=40, angle=30))

Z = Move(
    tap=Clip([
        # RECORD (no program loaded): one riffle shuffle, apart and snapped together
        K(0.16, _APART, ease="out", sfx=["ada_lovelace/card_riffle"],
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="main", motif="card")]),
        K(0.1, _TOGETHER, snap=0.15,
          fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.3, color="second", motif="card")]),
        # the deck cocked at her left shoulder, twisted away, low
        K(0.14, _COCKED, label="gather", hold=0.12, tremble=1.4,
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, color="second")]),
        # the backhand fan: five cards flung across the spread
        K(0.08, _FAN, snap=0.22, hit=True, tier="Light", mark="Release", label="release",
          sfx=["ada_lovelace/card_fan"], fx=_fan_fx()),
        K(0.16, tweak(_FAN, lt=(-8, -40, 0), lt_p=(0, -0.5, 0), R=(0.85, 0.2, -0.4, 0.95)), ease="out"),
        # she plucks one blank card back out of the air and holds it up between two fingers: Record opens
        K(0.18, _CARD_UP, ease="inout", hold=0.08, sfx=["ada_lovelace/record_open"],
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.8, color="second", motif="glyph"),
              FX("ring", anchor="feet", radius=5, width=0.5, dur=0.6, color="main")]),
        Tail("The blank card held up at her face a moment longer, the other hand on her hip, then tucked away."),
        K(0.3, tweak(_CARD_UP, head=(10, -12, 0), R=(0.15, 0.62, -0.45, 0.55)), ease="inout", hold=0.3),
    ], notes="Record: one riffle, deck cocked at the shoulder, a backhand fan of five cards, a blank card plucked "
             "back and held up (stage 1, 1.2 s)."),
    charge="auto",
    release=Clip([
        K(0, _COCKED),
        # Backing the Cards: the deck riffled backward, the cards running back up into her hands...
        K(0.12, _TOGETHER, ease="out", sfx=["ada_lovelace/engine_rewind"],
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.4, color="second", motif="card")]),
        K(0.12, _APART, snap=0.12),
        K(0.1, _TOGETHER, ease="inout"),
        # ...flung out as the Run
        K(0.08, _FAN, snap=0.2, hit=True, tier="Light", mark="Release", sfx=["ada_lovelace/card_fan"],
          fx=_fan_fx() + [FX("summon", anchor="feet", dist=-5, count=1, size=6, dur=2.6, color="second")]),
        # a winding circle of one finger: the Engine turns the cards back and runs them again in 2 s
        K(0.2, S(lt=(0, -10, 0), lt_p=(0, -0.3, 0), ut=(2, -6, 0), head=(4, 0, 0), R=(0.3, 0.72, -0.4, 0.62),
                 L=HIP_L, feet=stand(0.65)), ease="out",
          fx=[FX("ring", anchor="hand_r", radius=1.5, width=0.3, dur=0.6, color="main")]),
        K(0.12, S(lt=(0, -10, 0), lt_p=(0, -0.3, 0), ut=(2, -6, 0), head=(4, 0, 0), R=(0.48, 0.6, -0.4, 0.62),
                  L=HIP_L, feet=stand(0.65)), ease="linear"),
        K(0.12, S(lt=(0, -10, 0), lt_p=(0, -0.3, 0), ut=(2, -6, 0), head=(4, 0, 0), R=(0.3, 0.46, -0.42, 0.6),
                  L=HIP_L, feet=stand(0.65)), ease="linear"),
        K(0.12, S(lt=(0, -10, 0), lt_p=(0, -0.3, 0), ut=(2, -6, 0), head=(4, 0, 0), R=(0.14, 0.6, -0.4, 0.62),
                  L=HIP_L, feet=stand(0.65)), ease="linear"),
        K(0.14, S(lt=(0, -10, 0), lt_p=(0, -0.3, 0), ut=(2, -6, 0), head=(4, 0, 0), R=(0.3, 0.72, -0.4, 0.62),
                  L=HIP_L, feet=stand(0.65)), ease="out", hold=0.3,
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.6, color="second", motif="glyph")]),
    ], notes="Hold (Backing the Cards): the deck riffled backward and run, then one finger winds a circle - the Engine "
             "runs the program again 2 s later at 60%."),
    strike=strike("cone", knock="back", power=7, reach=40, angle=30),
    hold_fx=[FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="card"),
             FX("summon", anchor="feet", dist=-4, count=1, size=5, dur=0.4, loop=True, color="second")],
    variants={"Run": Z_RUN}, selector="program", tap_variant="Record",
)

# =========================================================================================== X: Flyology
_WING_UP = dict(R=(0.6, 0.85, 0.15, 1), L=(-0.6, 0.85, 0.15, 1))
_WING_DOWN = dict(R=(0.45, -0.88, 0.2, 1), L=(-0.45, -0.88, 0.2, 1))
_WING_FLAT = dict(R=(0.95, 0.12, 0.15, 1), L=(-0.95, 0.12, 0.15, 1))
_FOLD = S(lt=(-10, 0, 0), lt_p=(0, -0.9, 0), ut=(16, 0, 0), head=(6, 0, 0), R=(0.55, 0.25, 0.75, 0.95),
          L=(-0.55, 0.25, 0.75, 0.95), feet=squat(0.85))
_WHISTLE = S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 8, 0), head=(-8, -10, 0), R=(0.08, 0.62, -0.32, 0.45),
             L=(-0.6, 0.85, -0.2, 0.95), feet=wide(0.9))


def _gallop(dt, up, hit=False, mark=None):
    return K(dt, S(lt=(-22 if not up else -14, 0, 0), lt_p=(0, 0.95 if up else 0.55, 0), ut=(-10, 0, 0),
                   head=(14, 0, 0), R=(0.22, -0.25 if up else -0.35, -0.8, 0.85),
                   L=(-0.22, -0.25 if up else -0.35, -0.8, 0.85), legs=SEATED, air=True),
             ease="inout", hit=True if hit else None, tier="Medium" if hit else None, mark=mark,
             fx=[FX("burst", anchor="feet", size=2.2, count=14, dur=0.6, color="second", motif="smoke"),
                 FX("ring", anchor="front", dist=4, radius=5, width=0.8, dur=0.35, color="main")] if hit else None)


X = Move(
    tap=Clip([
        # paper wings snap on: arms folded back like wings, chest arched, low
        K(0.14, _FOLD, ease="out", label="gather", hold=0.08, tremble=1.5, sfx=["ada_lovelace/wing_snap"],
          fx=[FX("hero", shape="wings", anchor="root", size=10, strike=0.2, dur=2.4, color="main", color2="second"),
              FX("burst", anchor="root", size=1.8, count=16, dur=0.8, color="main", motif="card")]),
        # first flap: arms beat down, up into the air
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, 2.0, 0), ut=(-4, 0, 0), feet=air(0.4, 0.4), air=True, **_WING_DOWN),
          mark="VFX_Leap", label="release", sfx=["ada_lovelace/wing_flap"],
          fx=[FX("ring", anchor="feet", radius=9, width=1.2, dur=0.5, color="main"),
              FX("burst", anchor="feet", size=2.0, count=14, dur=0.6, color="second", motif="smoke")]),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, 3.0, 0), ut=(6, 0, 0), feet=air(0.45, 0.6), air=True, **_WING_UP),
          ease="inout"),
        # second flap, leaning into the glide
        K(0.1, S(lt=(-16, 0, 0), lt_p=(0, 3.6, 0), ut=(-6, 0, 0), feet=air(0.4, 0.5), air=True, **_WING_DOWN),
          sfx=["ada_lovelace/wing_flap"],
          fx=[FX("ring", anchor="feet", radius=7, width=1.0, dur=0.5, air=True, color="main"),
              FX("burst", anchor="root", size=1.6, count=12, dur=0.8, color="main", motif="card")]),
        # at the top: wings up, the right knee cocked to the chest
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(8, 0, 0), R=(0.7, 0.6, 0.35, 1), L=(-0.7, 0.6, 0.35, 1),
                  legs=knee_lift("R", 110, -120), air=True), ease="out", hold=0.06, tremble=1.2),
        # the diving kick: straight-legged, leaning back, wings swept up behind
        K(0.14, S(lt=(18, 0, 0), lt_p=(0, 0.18, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.6, 0.7, 0.5, 1),
                  L=(-0.6, 0.7, 0.5, 1),
                  legs={"RightUpperLeg": (48, 0, 4), "RightLowerLeg": (-4, 0, 0), "LeftUpperLeg": (70, 0, -6),
                        "LeftLowerLeg": (-115, 0, 0)}, air=True), ease="in", hit=True, tier="Heavy",
          mark="Impact", sfx=["ada_lovelace/dive_kick"],
          fx=[FX("ring", anchor="feet", radius=8, width=2.0, count=2, dur=0.5, color="main"),
              FX("burst", anchor="feet", size=2.6, count=26, dur=0.8, color="main", motif="card"),
              FX("debris", anchor="feet", count=12, size=1.4, dur=1.0),
              FX("cracks", anchor="feet", radius=8, dur=1.2, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # land low, the wings folding down behind
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), R=(0.6, -0.4, 0.6, 0.95),
                  L=(-0.6, -0.4, 0.6, 0.95), feet=wide(1.0, 0.3)), ease="out", mark="Land", hold=0.12),
        Cut("Take Wing", window=1.0, on_hit=True,
            strike=strike("circle", knock="none", power=0, radius=8, centre=0, damage=False),
            motion=leap("VFX_TakeWing", "Land", 15, 8),
            notes="Hit-confirm: one great flap off the ground over the fallen and away, gliding 15 studs on to land "
                  "on her toes (the downdraft buffets them: harmless). Take wing to get clear (and past 25 studs for "
                  "Poetical Science), or stay down in the fight for the knockdown follow-up."),
        # one great downbeat off the ground: up and over them...
        K(0.1, S(lt=(-8, 0, 0), lt_p=(0, 1.8, 0), ut=(-4, 0, 0), feet=air(0.4, 0.4), air=True, **_WING_DOWN),
          mark="VFX_TakeWing", hit=True, tier="Light", sfx=["ada_lovelace/wing_flap"],
          fx=[FX("ring", anchor="feet", radius=8, width=1.2, dur=0.5, color="main"),
              FX("burst", anchor="feet", size=2.2, count=16, dur=0.6, color="second", motif="smoke")]),
        # ...wings spread flat, leaning into a long glide...
        K(0.22, S(lt=(-18, 0, 0), lt_p=(0, 3.2, 0), ut=(-6, 0, 0), head=(10, 0, 0), feet=air(0.35, 0.3), air=True,
                  **_WING_FLAT), ease="out",
          fx=[FX("trail", anchor="root", dur=0.6, width=2.5, afterimages=4, color="main"),
              FX("burst", anchor="root", size=1.6, count=12, dur=0.8, color="main", motif="card")]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, 1.4, 0), ut=(-4, 0, 0), head=(6, 0, 0), feet=air(0.4, 0.2), air=True,
                 **_WING_FLAT), ease="inout"),
        # ...and down on her toes, the wings lifting to brake
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-4, 0, 0), feet=tiptoe(0.55), **_WING_UP),
          ease="out", mark="Land", hold=0.1,
          fx=[FX("ring", anchor="feet", radius=5, width=0.8, dur=0.4, color="second")]),
        Tail("She folds the paper wings away behind her and brushes the loose diagrams off her sleeves."),
        K(0.24, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), head=(14, 0, 0), R=(-0.25, -0.2, -0.45, 0.6),
                  L=(-0.45, 0.25, -0.2, 0.45), feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), head=(14, 0, 0), R=(-0.4, 0.05, -0.35, 0.6),
                  L=(-0.45, 0.25, -0.2, 0.45), feet=stand(0.6)), ease="inout", hold=0.25,
          fx=[FX("burst", anchor="hand_l", size=0.9, count=8, dur=0.6, color="main", motif="card")]),
    ], notes="Wings snap on, two flaps up, knee cocked, a straight-legged diving kick, landing low (stage 1, 1.2 s); "
             "recast on hit: Take Wing - a great flap over them and a glide away."),
    charge=Clip([
        K(0, _WHISTLE, mark="VFX_ChargeLoop"),
        # two fingers to her lips, the other arm waving the steam horse in
        K(0.4, tweak(_WHISTLE, L=(-0.8, 0.7, -0.05, 0.95), head=(-10, -14, 0)), ease="inout",
          sfx=["ada_lovelace/steam_whistle"],
          fx=[FX("burst", anchor="hand_l", size=1.4, count=10, dur=0.5, color="second", motif="smoke")]),
        K(0.4, _WHISTLE, ease="inout"),
    ], loop=True, notes="Hold loop: two fingers to her lips whistling, the other arm waving the steam horse in."),
    release=Clip([
        K(0, _WHISTLE),
        # the winged brass horse thunders up: she crouches and vaults on...
        K(0.14, S(lt=(-12, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.3, -0.5, -0.3, 0.7),
                  L=(-0.3, -0.5, -0.3, 0.7), feet=squat(0.9)), ease="out",
          fx=[FX("summon", anchor="root", dist=0, count=1, size=9, dur=1.8, color="main"),
              FX("burst", anchor="feet", size=2.6, count=20, dur=0.8, color="second", motif="smoke")]),
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, 1.0, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.22, -0.2, -0.85, 0.85),
                  L=(-0.22, -0.2, -0.85, 0.85), legs=SEATED, air=True), ease="out", mark="VFX_Leap",
          sfx=["ada_lovelace/steam_whistle"]),
        # ...and charges 40 studs leaning over the reins, trampling and launching everyone in the path
        _gallop(0.14, False, hit=True),
        _gallop(0.14, True),
        _gallop(0.14, False, hit=True),
        _gallop(0.14, True),
        _gallop(0.14, False, hit=True, mark="Impact"),
        # she hops off as the horse puffs away into steam
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.6, 0.4, 0.2, 0.9),
                 L=(-0.6, 0.4, 0.2, 0.9), feet=tiptoe(0.6)), ease="out", mark="Land",
          fx=[FX("burst", anchor="root", size=3.4, count=26, dur=1.2, color="second", motif="smoke")]),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.1, 0.6, -0.5, 0.55),
                 L=HIP_L, feet=stand(0.6)), ease="inout", hold=0.3),
    ], notes="Hold release: she vaults onto a winged brass steam horse and charges 40 studs in a straight line, "
             "trampling and launching everyone in its path 8 studs up; hops off as it puffs into steam."),
    strike=strike("circle", knock="down", power=10, radius=8, centre=0),
    motion=leap("VFX_Leap", "Impact", 30, 10),
    release_strike=strike("circle", knock="up", power=8, radius=8, centre=4),
    release_motion=dash("VFX_Leap", "Land", 40),
    hold_fx=[FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="smoke")],
)

# =========================================================================================== C: No Pretensions
_ORDER = S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.25, 0.9, -0.2, 0.72), L=HIP_L,
           feet=stand(0.55))
_GUARD = S(lt=(-4, 55, 0), lt_p=(0, -0.6, 0), ut=(0, 6, 0), head=(0, -56, 0), R=(0.1, 0.1, -0.85, 0.62),
           L=(-0.55, 0.75, 0.45, 0.78), feet=lunge("R", 1.05))
_LUNGE = S(lt=(-16, 55, 0), lt_p=(0, -0.8, 0), ut=(-4, 6, 0), head=(4, -56, 0), R=(0.05, 0.05, -1, 1),
           L=(-0.35, -0.55, 0.8, 1), feet=lunge("R", 1.75))
_RECOVER = tweak(_LUNGE, lt=(-10, 55, 0), lt_p=(0, -0.65, 0), R=(0.05, 0.0, -0.85, 0.75), feet=lunge("R", 1.6))
_TAUT = S(lt=(14, 0, 0), lt_p=(0, -0.65, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.45, -0.75, 0.15, 0.85),
          L=(-0.25, 0.9, -0.35, 0.95), feet=wide(1.0))


def _punch(dist, last=False):
    return K(0.06, _LUNGE, snap=0.12, sfx=["ada_lovelace/hole_punch"] + (["ada_lovelace/ordered"] if last else []),
             hold=0.08 if last else 0.0,
             fx=[FX("burst", anchor="front", dist=dist, size=1.0 + 0.1 * last, count=8, dur=0.4, color="second",
                    motif="card")] + ([FX("ring", anchor="front", dist=28, radius=3, width=0.6, dur=2.5, air=True,
                                          color="main")] if last else []))


C = Move(
    tap=Clip([
        # the order: one finger raised beside her head, the other hand on her hip, chin up
        K(0.16, _ORDER, ease="inout", hold=0.06,
          fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.4, color="main"),
              FX("burst", anchor="hand_r", size=0.8, count=8, dur=0.6, color="second", motif="glyph")]),
        # en garde: side on, sword-hand bent forward, the free arm curved up behind her head
        K(0.08, S(lt=(0, 30, 0), lt_p=(0, -0.35, 0), ut=(2, 6, 0), head=(4, -30, 0), R=(0.2, 0.45, -0.6, 0.7),
                  L=(-0.5, 0.2, 0.2, 0.6), feet=lunge("R", 0.9)), ease="inout"),
        K(0.1, _GUARD, label="gather", hold=0.08, tremble=1.2,
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, color="main")]),
        # the full lunge: the gold thread shoots 30 studs
        K(0.08, _LUNGE, snap=0.2, hit=True, tier="Medium", mark="Release", label="release",
          sfx=["ada_lovelace/thread_lash"],
          fx=[FX("projectile", anchor="hand_r", size=1.6, range=30, speed=200, trail=True, color="main"),
              FX("tether", anchor="hand_r", dist=30, width=0.8, dur=1.4, color="main"),
              FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.4, color="second", motif="spark"),
              FX("shake", intensity=0.25, dur=0.15)]),
        # three punches of holes along the line: the order is written; the card spins up over the target
        K(0.06, _RECOVER), _punch(10),
        K(0.06, _RECOVER), _punch(18),
        K(0.06, _RECOVER), _punch(26, last=True),
        Cut("Pull Taut", window=1.0, on_hit=True,
            strike=strike("line", knock="pull", power=8, reach=30, width=4),
            notes="Hit-confirm: the thread pulled taut between both hands, leaning back - the Ordered target is "
                  "yanked 8 studs to her and staggered 0.6 s, but the Order is spent. Pull now for an M1 combo, or "
                  "leave them Ordered for 2.5 s at range."),
        K(0.14, _TAUT, snap=0.15, hit=True, tier="Medium", payoff=True, sfx=["ada_lovelace/thread_yank"],
          fx=[FX("tether", anchor="hands", dist=28, width=1.0, dur=0.6, hand=True, color="second"),
              FX("burst", anchor="front", dist=28, size=2.0, count=16, dur=1.0, color="main", motif="card"),
              FX("ring", anchor="front", dist=28, radius=4, width=0.7, dur=0.8, air=True, color="second")]),
        K(0.2, tweak(_TAUT, lt=(20, -8, 0), lt_p=(0, -0.75, 0), R=(0.5, -0.8, 0.3, 0.8), L=(-0.3, 0.5, -0.1, 0.7)),
          ease="out", hold=0.1,
          fx=[FX("tether", anchor="hands", dist=10, width=0.8, dur=0.4, hand=True, color="second")]),
        Tail("A wagging finger: that is all it can do."),
        K(0.2, S(lt=(2, 0, 3), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, -6), R=(0.35, 0.8, -0.3, 0.68),
                 L=HIP_L, feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, -3), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 6), R=(0.1, 0.82, -0.3, 0.68),
                  L=HIP_L, feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 3), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, -6), R=(0.35, 0.8, -0.3, 0.68),
                  L=HIP_L, feet=stand(0.6)), ease="inout", hold=0.3),
    ], notes="Finger raised, en garde, a full lunge shoots the thread, three hole-punches write the Order (stage 1, "
             "1.3 s); recast on hit: Pull Taut."),
    release=Clip([
        K(0, _GUARD),
        # the thread whirled once round her at arm's length...
        K(0.3, S(lt=(-6, -10, 0), lt_p=(0, -0.3, 0), ut=(0, -6, 0), R=(1, 0.3, -0.2, 1), rw=(0, 0, 30),
                 L=(-0.6, -0.3, -0.2, 0.8), feet=tiptoe(0.6)), spin=-360, ease="inout",
          sfx=["ada_lovelace/thread_lash"],
          fx=[FX("slash", anchor="root", radius=15, arc=360, tilt=-4, spin=-1, width=0.8, dur=0.35, color="main",
                 particles=True, delay=-0.25)]),
        # ...and snapped down into a 15-stud ring: every enemy inside is Ordered
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.5, -0.55, -0.35, 0.9),
                 L=(-0.5, -0.55, -0.35, 0.9), feet=wide(1.1)), snap=0.15, hit=True, tier="Medium", mark="Release",
          sfx=["ada_lovelace/ordered"],
          fx=[FX("ring", anchor="feet", radius=15, width=1.2, count=2, dur=0.7, color="main"),
              FX("burst", anchor="feet", size=3.0, count=26, dur=0.8, color="second", motif="card"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.5, -0.55, -0.35, 0.9),
                  L=(-0.5, -0.55, -0.35, 0.9), feet=wide(1.1)), hold=0.15),
        K(0.3, _ORDER, ease="inout", hold=0.3),
    ], notes="Hold: the thread whirled once round her and snapped down into a 15-stud ring - everyone inside is "
             "Ordered for 1.5 s."),
    strike=strike("line", knock="none", power=8, reach=30, width=4),
    release_strike=strike("circle", knock="none", power=8, radius=15, centre=0),
    hold_fx=[FX("ring", anchor="feet", radius=15, width=0.8, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: 24,000 Cards
_SEAT = dict(lt_p=(0, -1.5, 0), legs=SEATED)


def _weave(dt, lt, R, L, dist, fx_color="main"):
    return K(dt, S(lt=lt, ut=(0, lt[1] * 0.6, 0), R=R, L=L, **_SEAT), snap=0.1, hit=True, tier="Light",
             sfx=["ada_lovelace/loom_clack"],
             fx=[FX("burst", anchor="front", dist=dist, size=2.2, count=18, dur=0.6, color=fx_color, motif="card"),
                 FX("slash", anchor="front", dist=dist, radius=9, arc=170, tilt=0, spin=1 if lt[1] > 0 else -1,
                    width=0.8, dur=0.25, color="second")])


V = Move(
    tap=Clip([
        # palms smooth the gold grid flat across the ground ahead (it glows 0.8 s)
        K(0.24, S(lt=(-16, 0, 0), lt_p=(0, -0.35, 0), ut=(-6, 0, 0), R=(0.75, -0.25, -0.65, 0.95), rw=(0, 0, -60),
                  L=(-0.75, -0.25, -0.65, 0.95), lw=(0, 0, 60), feet=wide(0.9)), ease="inout",
          sfx=["ada_lovelace/grid_glow"],
          fx=[FX("zone", anchor="front", dist=25, radius=20, dur=1.2, runes=True, color="second"),
              FX("ring", anchor="front", dist=25, radius=20, width=0.8, dur=0.8, color="main")]),
        # she sits at a phantom loom, hands on the beater
        K(0.26, S(lt=(-6, 0, 0), ut=(-4, 0, 0), R=(0.25, -0.15, -0.8, 0.7), L=(-0.25, -0.15, -0.8, 0.7), **_SEAT),
          ease="inout", label="gather", hold=0.14, tremble=1.0,
          fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=25, size=34, strike=0.8, dur=3.6,
                 color="main", color2="second")]),
        # the weave: shuttle right-to-left, left-to-right, the beater pulled home...
        _weave(0.1, (-6, 32, 0), (-0.95, 0.1, -0.3, 1), (-0.6, -0.1, 0.25, 0.75), 22),
        _weave(0.1, (-6, -32, 0), (0.6, -0.1, 0.25, 0.75), (0.95, 0.1, -0.3, 1), 28),
        _weave(0.1, (16, 0, 0), (0.2, -0.25, -0.45, 0.45), (-0.2, -0.25, -0.45, 0.45), 25, "second"),
        _weave(0.1, (-8, 34, 0), (-0.95, 0.3, -0.2, 1), (-0.6, -0.05, 0.25, 0.75), 21),
        K(0.1, S(lt=(-4, 10, 0), ut=(0, 6, 0), R=(-0.4, 0.1, -0.5, 0.75), L=(-0.4, -0.1, -0.3, 0.6), **_SEAT),
          ease="out"),
        Cut("Stitch", window=1.5,
            strike=strike("circle", knock="none", power=10, radius=20, centre=25),
            notes="Any time in the next 1.5 s: three fast passes and she rises and stamps both palms down - the "
                  "portrait is stitched now, rooting everyone inside 1.2 s. Left alone, the blizzard finishes its 8 "
                  "passes by itself and stitches at its end (when they may have walked out), but she is free."),
        _weave(0.08, (-8, -34, 0), (0.6, -0.05, 0.25, 0.75), (0.95, 0.3, -0.2, 1), 29),
        _weave(0.08, (18, 0, 0), (0.2, -0.25, -0.45, 0.45), (-0.2, -0.25, -0.45, 0.45), 25, "second"),
        _weave(0.08, (-10, 36, 0), (-0.95, 0.45, -0.1, 1), (-0.6, -0.05, 0.25, 0.75), 24),
        # she rises, palms lifted high off the loom...
        K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.3, 0.6, -0.5, 0.85),
                 L=(-0.3, 0.6, -0.5, 0.85), feet=squat(0.9)), ease="out"),
        # ...and stamps both palms down: the portrait is stitched
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.9, 1),
                  rw=(-50, 0, 0), L=(-0.15, -0.45, -0.9, 1), lw=(-50, 0, 0), feet=lunge("L", 1.3)),
          ease="in", hit=True, tier="Heavy", payoff=True, sfx=["ada_lovelace/silk_stitch"],
          fx=[FX("burst", anchor="front", dist=25, size=6.0, count=44, dur=1.0, color="main", motif="card"),
              FX("ring", anchor="front", dist=25, radius=20, width=2.4, count=2, dur=0.7, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.5, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.9, 1),
                 rw=(-50, 0, 0), L=(-0.15, -0.45, -0.9, 1), lw=(-50, 0, 0), feet=lunge("L", 1.3)), hold=0.12),
        Tail("She straightens and admires it, hands clasped at her chest, cards snowing down."),
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-8, 0, 8), R=(-0.12, -0.2, -0.5, 0.45),
                  L=(0.12, -0.2, -0.5, 0.45), feet=stand(0.55)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=25, size=5.0, count=34, dur=1.8, color="main", motif="snow")]),
    ], notes="Smooths the grid, sits at a phantom loom, four shuttle-and-beater passes (stage 1, 1.4 s); recast: "
             "Stitch - three more passes, she rises and stamps the portrait (root)."),
    release=Clip([
        K(0, S(lt=(-6, 0, 0), ut=(-4, 0, 0), R=(0.25, -0.15, -0.8, 0.7), L=(-0.25, -0.15, -0.8, 0.7), **_SEAT)),
        # she rises at an upright loom: the shuttle thrown across at chest height, right, then left...
        K(0.22, S(lt=(-4, 24, 0), lt_p=(0, -0.3, 0), ut=(0, 14, 0), head=(0, -10, 0), R=(-0.6, 0.15, -0.55, 0.85),
                  L=(-0.5, 0.05, -0.3, 0.6), feet=wide(0.9)), ease="out", sfx=["ada_lovelace/loom_clack"]),
        K(0.1, S(lt=(-4, -24, 0), lt_p=(0, -0.3, 0), ut=(0, -14, 0), head=(0, 10, 0), R=(0.5, 0.05, -0.3, 0.6),
                 L=(0.6, 0.15, -0.55, 0.85), feet=wide(0.9)), snap=0.12, hit=True, tier="Light",
          sfx=["ada_lovelace/loom_clack"],
          fx=[FX("slash", anchor="front", dist=10, radius=15, arc=170, tilt=80, spin=1, width=0.8, dur=0.25,
                 color="second")]),
        # ...then both hands sweep up overhead: the silk tapestry rises 30 studs wide
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.35, 1, -0.25, 1),
                  L=(-0.35, 1, -0.25, 1), feet=tiptoe(0.6)), ease="out", hit=True, tier="Medium",
          sfx=["ada_lovelace/silk_stitch"],
          fx=[FX("rays", anchor="front", dist=12, radius=15, count=10, height=40, dur=5.0, color="main"),
              FX("burst", anchor="front", dist=12, size=5.0, count=40, dur=1.4, color="second", motif="card"),
              FX("ring", anchor="front", dist=12, radius=15, width=1.2, dur=0.6, color="main")]),
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-8, 0, 8), R=(-0.12, -0.2, -0.5, 0.45),
                 L=(0.12, -0.2, -0.5, 0.45), feet=stand(0.55)), ease="inout", hold=0.4),
    ], notes="Hold: she rises at an upright loom, throws the shuttle right and left and sweeps both hands up - a "
             "30-stud silk tapestry hangs for 5 s (blocks projectiles, stitches whoever walks through)."),
    strike=strike("circle", knock="none", power=10, radius=20, centre=25),
    release_strike=strike("line", knock="none", power=10, reach=2, width=30, centre=25),
    hold_fx=[FX("zone", anchor="front", dist=15, radius=12, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="card")],
)

# =========================================================================================== F: Note G


def _crank(dt, d, sfx=None):
    return K(dt, S(lt=(-4, -10, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=d, L=HIP_L, feet=wide(0.9)), ease="linear",
             sfx=sfx)


def _volley(i, side):
    k = i / 5.0
    lt = (-6 - 20 * k, 14 * side, 0)
    hand = (0.25 * side, 0.05, -1, 0.85 + 0.15 * k)
    other = (-0.4 * side, -0.4, 0.4, 0.7)
    R, L = (hand, other) if side > 0 else (other, (hand[0], hand[1], hand[2], hand[3]))
    if i >= 4:
        R, L = (0.18, 0.05, -1, 1), (-0.18, 0.05, -1, 1)
    return K(0.12, S(lt=lt, lt_p=(0, -0.35 - 0.1 * i, 0), ut=(-4, 8 * side, 0), R=R, L=L, rw=(-45, 0, 0),
                     lw=(-45, 0, 0), feet=wide(0.9 + 0.04 * i)), snap=0.15, hit=True,
             tier="Medium" if i >= 3 else "Light", sfx=["ada_lovelace/card_fan"],
             fx=[FX("cone", anchor="front", length=60, angle=40, dur=0.4, color="main" if i % 2 else "second"),
                 FX("burst", anchor="front", dist=15 + 4 * i, size=1.6 + 0.4 * i, count=12 + 4 * i, dur=0.6,
                    color="second", motif="card")])


F = Move(
    tap=Clip([
        # she steps back and sweeps both arms up over her head: the Engine assembles behind her (1.2 s)
        K(0.5, S(lt=(16, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.4, 0.8, 0.5, 1),
                 L=(-0.4, 0.8, 0.5, 1), feet=lunge("R", 1.0)), ease="inout", sfx=["ada_lovelace/engine_assemble"],
          fx=[FX("darken", intensity=0.45, dur=7.0),
              FX("hero", shape="tower", anchor="feet", dist=-10, size=35, strike=1.2, dur=7.4, color="main",
                 color2="accent"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.8, color="second")]),
        K(0.3, S(lt=(20, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.45, 0.85, 0.45, 1),
                 L=(-0.45, 0.85, 0.45, 1), feet=lunge("R", 1.0)), label="gather", hold=0.4, tremble=1.4,
          fx=[FX("rays", anchor="feet", dist=-10, radius=26, count=8, height=160, dur=2.0, color="main")]),
        # she turns the crank at her side: twice round, the number wheels clack
        _crank(0.16, (0.55, -0.5, -0.6, 0.8), sfx=["ada_lovelace/program_run"]),
        _crank(0.12, (0.6, -0.75, 0.05, 0.8)),
        _crank(0.12, (0.6, -0.05, 0.3, 0.8)),
        K(0.12, S(lt=(-4, -10, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=(0.55, 0.15, -0.5, 0.8), L=HIP_L,
                  feet=wide(0.9)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.4, color="second", motif="glyph")]),
        _crank(0.11, (0.55, -0.5, -0.6, 0.8), sfx=["ada_lovelace/program_run"]),
        _crank(0.11, (0.6, -0.75, 0.05, 0.8)),
        _crank(0.11, (0.6, -0.05, 0.3, 0.8)),
        K(0.11, S(lt=(-4, -10, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=(0.55, 0.15, -0.5, 0.8), L=HIP_L,
                  feet=wide(0.9)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.4, color="second", motif="glyph")]),
        # six volleys, conducted hand by hand, each bigger than the last (the Bernoulli numbers grow)
        _volley(0, 1), _volley(1, -1), _volley(2, 1), _volley(3, -1), _volley(4, 1), _volley(5, -1),
        # she rises; the three ghost Engines lock in round the target
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.35, 1, 0, 1), rw=(0, 0, -30),
                 L=(-0.35, 1, 0, 1), lw=(0, 0, 30), feet=air(0.45, 0.5), air=True), ease="out", hold=0.4,
          tremble=1.6, sfx=["ada_lovelace/engine_assemble"],
          fx=[FX("summon", anchor="front", dist=30, count=3, size=8, dur=2.4, color="main"),
              FX("charge", anchor="hands", size=4.0, dur=0.8, color="second"),
              FX("flash", intensity=0.3, dur=0.15, color="accent")]),
        # the piston: both palms driven down and forward as she lands - the program runs from three points at once
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.15, -0.1, -1, 1),
                  rw=(-60, 0, 0), L=(-0.15, -0.1, -1, 1), lw=(-60, 0, 0), feet=lunge("L", 1.6)), ease="in",
          hit=True, tier="Ultimate", payoff=True, mark=["Impact", "VFX_Ultimate"],
          sfx=["ada_lovelace/piston_beam"],
          fx=[FX("beam", anchor="hands", length=60, width=6.5, dur=0.8, color="main", impact=True),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="front", dist=30, radius=24, width=3.5, count=3, dur=0.9, color="second"),
              FX("burst", anchor="front", dist=30, size=8.0, count=50, dur=1.0, color="main", motif="card"),
              FX("pillar", anchor="front", dist=30, radius=8, height=120, dur=0.9, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.15, -0.1, -1, 1),
                 rw=(-60, 0, 0), L=(-0.15, -0.1, -1, 1), lw=(-60, 0, 0), feet=lunge("L", 1.6)), hold=0.35,
          tremble=1.6),
        Tail("She straightens and reads her notes, a little book open in both hands, while the Engine winds down."),
        K(0.5, S(lt=(-2, 0, 0), lt_p=(0, -0.15, 0), ut=(-4, 0, 0), head=(-22, 0, 0), R=(-0.05, -0.5, -0.6, 0.55),
                 L=(0.05, -0.5, -0.6, 0.55), rw=(0, 0, -40), lw=(0, 0, 40), feet=stand(0.55)), ease="inout",
          hold=0.6,
          fx=[FX("burst", anchor="front", dist=30, size=5.0, count=30, dur=2.0, color="second", motif="glyph"),
              FX("zone", anchor="front", dist=30, radius=24, dur=2.0, color="main")]),
    ], notes="Sweeps the Engine up behind her (1.2 s), cranks it twice, six growing volleys, rises, drives the piston "
             "beam as the three ghost Engines run the program."),
    strike=strike("cone", knock="back", power=6, at="VFX_Ultimate", reach=60, angle=40),
    hold_fx=None,
)

# =========================================================================================== Awakening
_WRITE = dict(lt=(-14, 0, 0), lt_p=(0, -1.35, 0), ut=(-10, 0, 0), head=(-20, 0, 0), L=(0.12, -0.5, -0.6, 0.55),
              lw=(0, 0, 50), feet=kneel("L"))
AWAKEN = Clip([
    # kneeling, writing Note G on her knee
    K(0.6, S(R=(-0.05, -0.45, -0.6, 0.5), **_WRITE), ease="inout", hold=0.9, sfx=["ada_lovelace/record_open"],
      fx=[FX("darken", intensity=0.45, dur=8.0),
          FX("burst", anchor="hands", size=0.8, count=6, dur=1.2, color="second", motif="glyph")]),
    K(0.1, S(R=(0.08, -0.42, -0.62, 0.52), **_WRITE), ease="linear"),
    K(0.1, S(R=(-0.15, -0.48, -0.58, 0.5), **_WRITE), ease="linear"),
    K(0.1, S(R=(0.1, -0.4, -0.62, 0.53), **_WRITE), ease="linear"),
    K(0.1, S(R=(-0.12, -0.5, -0.6, 0.5), **_WRITE), ease="linear"),
    K(0.1, S(R=(0.12, -0.44, -0.6, 0.52), **_WRITE), ease="linear"),
    K(0.12, S(R=(0.0, -0.5, -0.6, 0.5), **_WRITE), ease="out", hold=0.3,
      fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.6, color="main", motif="glyph")]),
    # the page torn off and flung up: cards whirl round her
    K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(0.3, 1, -0.2, 1),
             L=(-0.4, -0.3, -0.4, 0.7), feet=tiptoe(0.5)), snap=0.15, sfx=["ada_lovelace/card_fan"],
      fx=[FX("burst", anchor="hand_r", size=2.4, count=24, dur=1.2, color="main", motif="card"),
          FX("cyclone", anchor="root", radius=8, height=14, dur=2.2, color="second")]),
    # she rises turning, arms crossed over her chest, woven in card-silk
    K(0.85, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(4, 0, 0), head=(-12, 0, 0), R=(-0.55, -0.05, -0.5, 0.5),
              L=(0.55, -0.05, -0.5, 0.5), feet=air(0.3, 0.3), air=True), ease="inout", spin=360,
      fx=[FX("aura", anchor="root", size=2.0, dur=1.2, color="main"),
          FX("lift", anchor="feet", radius=24, count=30, dur=1.4, color="second")]),
    # the change: arms flung open, the brass Engine stands behind her on its gear legs
    K(0.18, S(lt=(14, 0, 0), lt_p=(0, 2.9, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.9, -0.15, -0.3, 1),
              L=(-0.9, -0.15, -0.3, 1), legs=STAR_AIR, feet=air(0.6, 0.4), air=True), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"], sfx=["ada_lovelace/engine_assemble"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="card"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="second"),
          FX("hero", shape="emblem", species="gear", anchor="feet", dist=-8, size=24, strike=0.3, dur=4.6,
             color="main", color2="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.95, 0.2, -0.2, 1),
              L=(-0.95, 0.2, -0.2, 1), legs=STAR_AIR, feet=air(0.6, 0.4), air=True), hold=0.9, tremble=1.1,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("field", anchor="feet", radius=40, dur=2.6, color="second")]),
    # a slow turn in the air to show the gown
    K(0.6, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(4, 0, 0), R=(0.8, -0.4, -0.2, 0.95), L=(-0.8, -0.4, -0.2, 0.95),
             feet=air(0.35, 0.3), air=True), ease="inout", spin=-360,
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.2, color="second", motif="star")]),
    # she lands and points the Engine at the world, the other hand behind her back
    K(0.6, S(lt=(-8, 20, 0), lt_p=(0, -0.45, 0), ut=(-2, 10, 0), head=(4, -20, 0), R=(0.05, 0.15, -1, 1),
             L=(0.25, -0.6, 0.6, 0.55), feet=lunge("R", 1.05)), ease="inout", mark="Land", hold=0.7,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="second")]),
], notes="Writes Note G on her knee, flings the page, rises in card-silk, flings her arms open, the Engine stands.")



# =========================================================================================== v5 extras
# Record open (5 s): a blank card held at her chest in the left hand, the right forefinger ticking holes in it as she
# moves: the body tell that her next moves are being written down. Upper body over walking or idling.
_REC = S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(16, -8, 0), L=(0.12, -0.15, -0.55, 0.5),
         lw=(0, 0, 40), R=(0.02, -0.05, -0.5, 0.5), feet=stand(0.6))
RECORDING = Extra("Recording", Clip([
    K(0, _REC),
    K(0.15, tweak(_REC, R=(0.06, -0.12, -0.44, 0.46), head=(18, -6, 0)), ease="out",
      fx=[FX("burst", anchor="hand_l", size=0.6, count=4, dur=0.3, color="main", motif="spark")]),
    K(0.15, _REC, ease="inout"),
    K(0.15, tweak(_REC, R=(-0.02, -0.1, -0.45, 0.46), head=(18, -10, 0)), ease="out",
      fx=[FX("burst", anchor="hand_l", size=0.6, count=4, dur=0.3, color="main", motif="spark")]),
    K(0.15, _REC, ease="inout"),
], loop=True, mask="upper", notes="Record open (5 s): a blank card held at her chest, a forefinger ticking holes in "
                                  "it."), role="overlay")

# Each move recorded: the freshly punched card flicked back over her shoulder into the program (a clack, a slot of
# the HUD fills). Upper body, 0.45 s.
CARD_PUNCHED = Extra("CardPunched", Clip([
    K(0.1, tweak(_REC, R=(0.0, -0.08, -0.42, 0.44), head=(18, -6, 0)), ease="out",
      sfx=["ada_lovelace/card_punched"],
      fx=[FX("burst", anchor="hand_l", size=0.9, count=8, dur=0.3, color="second", motif="card")]),
    K(0.14, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 14, 0), head=(4, 18, 0), L=(-0.4, 0.7, 0.3, 0.75),
              lw=(0, 0, -20), R=(0.3, -0.5, 0.1, 0.6), feet=stand(0.6)), ease="out",
      fx=[FX("trail", anchor="hand_l", dur=0.3, width=0.8, color="main"),
          FX("burst", anchor="hand_l", size=0.8, count=6, dur=0.4, color="second", motif="card")]),
    K(0.2, _REC, ease="inout"),
], mask="upper", end_rest=False, notes="A move recorded: the punched card flicked back over her shoulder into the "
                                       "program."), role="overlay")


KIT = Kit("Ada Lovelace", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN, extras=[RECORDING, CARD_PUNCHED])
