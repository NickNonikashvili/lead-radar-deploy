"""Ada Lovelace (Historical, bare hands: a brass loom shuttle on golden thread): The Enchantress of Number.

  M1   four: an overhand whip-crack lash, a backhand sidearm lash with the left, a turning lash that circles her,
       and the reel: both hands haul the thread in hand over hand, leaning back.
  Z    Jacquard Cards: two crisp riffle shuffles between her hands, the deck cocked at her left shoulder, a
       backhand fan of cards flung across, a pirouette as the ghost Engine clacks behind her, a card held up.
  X    Flyology: arms folded back as paper wings, two great flaps up into the air, a knee cocked at the top and
       a straight-legged diving kick into the ground, landing low with the wings folding.
  C    No Pretensions to Originate: one finger raised (the order), a fencer's en garde, a full lunge that shoots the
       gold thread 30 studs, three punches of holes along it, the thread pulled taut, a wagging finger.
  V    Twenty-Four Thousand Cards: palms smooth the gold grid flat, she sits at a phantom loom: shuttle thrown right,
       left, the beater pulled, eight times, then she rises and stamps both palms down to stitch the portrait.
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
Z = Move(
    tap=Clip([
        # two riffle shuffles: hands apart, snapped together, apart, together
        K(0.28, _APART, ease="inout",
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="main", motif="card")]),
        K(0.12, _TOGETHER, snap=0.15,
          fx=[FX("burst", anchor="hands", size=0.9, count=8, dur=0.3, color="second", motif="card")]),
        K(0.14, tweak(_APART, lt_p=(0, -0.3, 0))),
        K(0.12, _TOGETHER, snap=0.15,
          fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.3, color="second", motif="card")]),
        # the deck cocked at her left shoulder, twisted away, low
        K(0.22, S(lt=(-6, 38, 0), lt_p=(0, -0.7, 0), ut=(-2, 22, 0), head=(0, -30, 0), R=(-0.6, 0.35, -0.25, 0.55),
                  L=(-0.4, 0.2, 0.4, 0.6), feet=wide(1.0)), label="gather", hold=0.3, tremble=1.4,
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.5, color="second")]),
        # the backhand fan: five cards flung across the spread
        K(0.08, S(lt=(-14, -34, 0), lt_p=(0, -0.6, 0), ut=(-6, -24, 0), head=(0, 26, 0), R=(0.75, 0.05, -0.65, 1),
                  rw=(0, 0, 40), L=(-0.7, -0.3, 0.3, 0.85), feet=wide(1.05)), snap=0.22, hitstop=0.12, hit=True,
          mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=40, speed=150, trail=True, color="main"),
              FX("projectile", anchor="hand_r", size=2.8, range=40, speed=140, trail=True, color="main", delay=0.04),
              FX("projectile", anchor="hand_r", size=2.8, range=40, speed=130, trail=True, color="main", delay=0.08),
              FX("cone", anchor="front", length=40, angle=30, dur=0.45, color="second"),
              FX("burst", anchor="hand_r", size=1.8, count=20, dur=0.6, color="main", motif="card"),
              FX("shake", intensity=0.25, dur=0.15)]),
        # the follow-through carries her round in a pirouette; the ghost Engine clacks into place behind her
        K(0.32, S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(4, 0, 0), R=(0.35, 0.5, -0.3, 0.6), L=(-0.35, 0.5, -0.3, 0.6),
                  feet=tiptoe(0.4)), spin=-360,
          fx=[FX("hero", shape="emblem", species="gear", anchor="feet", dist=-5, size=12, strike=0.3, dur=2.4,
                 color="second", color2="main"),
              FX("burst", anchor="root", size=2.2, count=18, dur=0.8, color="main", motif="card")]),
        # one card held up between two fingers at her face, the other hand on her hip
        K(0.24, S(lt=(2, -10, 0), lt_p=(0, -0.2, 0), ut=(4, -6, 0), head=(6, 0, 0), R=(0.1, 0.6, -0.5, 0.55),
                  rw=(0, 0, -20), L=HIP_L, feet=stand(0.6)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="hand_r", size=0.8, count=6, dur=0.8, color="second", motif="glyph")]),
    ], notes="Two riffle shuffles, deck cocked at the shoulder, a backhand fan of five cards, a pirouette, a card up."),
    strike=strike("cone", knock="back", power=7, reach=40, angle=30),
    hold_fx=[FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="card"),
             FX("summon", anchor="feet", dist=-4, count=1, size=5, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Flyology
_WING_UP = dict(R=(0.6, 0.85, 0.15, 1), L=(-0.6, 0.85, 0.15, 1))
_WING_DOWN = dict(R=(0.45, -0.88, 0.2, 1), L=(-0.45, -0.88, 0.2, 1))
X = Move(
    tap=Clip([
        # paper wings snap on: arms folded back like wings, chest arched, low
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.9, 0), ut=(16, 0, 0), head=(6, 0, 0), R=(0.55, 0.25, 0.75, 0.95),
                 L=(-0.55, 0.25, 0.75, 0.95), feet=squat(0.85)), ease="inout", label="gather", hold=0.3, tremble=1.5,
          fx=[FX("hero", shape="wings", anchor="root", size=10, strike=0.3, dur=2.8, color="main", color2="second"),
              FX("burst", anchor="root", size=1.8, count=16, dur=0.8, color="main", motif="card")]),
        # first flap: arms beat down, up into the air
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, 2.0, 0), ut=(-4, 0, 0), feet=air(0.4, 0.4), air=True, **_WING_DOWN),
          mark="VFX_Leap", label="release",
          fx=[FX("ring", anchor="feet", radius=9, width=1.2, dur=0.5, color="main"),
              FX("burst", anchor="feet", size=2.0, count=14, dur=0.6, color="second", motif="smoke")]),
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, 3.0, 0), ut=(6, 0, 0), feet=air(0.45, 0.6), air=True, **_WING_UP),
          ease="inout"),
        # second flap, leaning into the glide
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, 3.6, 0), ut=(-6, 0, 0), feet=air(0.4, 0.5), air=True, **_WING_DOWN),
          fx=[FX("ring", anchor="feet", radius=7, width=1.0, dur=0.5, air=True, color="main"),
              FX("burst", anchor="root", size=1.6, count=12, dur=0.8, color="main", motif="card")]),
        # at the top: wings up, the right knee cocked to the chest
        K(0.22, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(8, 0, 0), R=(0.7, 0.6, 0.35, 1), L=(-0.7, 0.6, 0.35, 1),
                  legs=knee_lift("R", 110, -120), air=True), ease="out", hold=0.12, tremble=1.2),
        # the diving kick: straight-legged, leaning back, wings swept up behind
        K(0.16, S(lt=(18, 0, 0), lt_p=(0, 0.0, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.6, 0.7, 0.5, 1),
                  L=(-0.6, 0.7, 0.5, 1),
                  legs={"RightUpperLeg": (48, 0, 4), "RightLowerLeg": (-4, 0, 0), "LeftUpperLeg": (70, 0, -6),
                        "LeftLowerLeg": (-115, 0, 0)}, air=True), ease="in", hitstop=0.16, hit=True,
          mark="Impact",
          fx=[FX("ring", anchor="feet", radius=8, width=2.0, count=2, dur=0.5, color="main"),
              FX("burst", anchor="feet", size=2.6, count=26, dur=0.8, color="main", motif="card"),
              FX("debris", anchor="feet", count=12, size=1.4, dur=1.0),
              FX("cracks", anchor="feet", radius=8, dur=1.2, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # land low, the wings folding down behind
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), R=(0.6, -0.4, 0.6, 0.95), L=(-0.6, -0.4, 0.6, 0.95),
                 feet=wide(1.0, 0.3)), ease="out", mark="Land", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.8, count=22, dur=1.6, color="main", motif="card")]),
    ], notes="Paper wings snap on, two flaps up, knee cocked at the top, a straight-legged diving kick, landing low."),
    strike=strike("circle", knock="down", power=10, radius=8, centre=0),
    motion=leap("VFX_Leap", "Impact", 30, 10),
    hold_fx=[FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="smoke")],
)

# =========================================================================================== C: No Pretensions
_LUNGE = S(lt=(-16, 55, 0), lt_p=(0, -0.8, 0), ut=(-4, 6, 0), head=(4, -56, 0), R=(0.05, 0.05, -1, 1),
           L=(-0.35, -0.55, 0.8, 1), feet=lunge("R", 1.75))
_RECOVER = tweak(_LUNGE, lt=(-10, 55, 0), lt_p=(0, -0.65, 0), R=(0.05, 0.0, -0.85, 0.75), feet=lunge("R", 1.6))
C = Move(
    tap=Clip([
        # the order: one finger raised beside her head, the other hand on her hip, chin up
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.25, 0.9, -0.2, 0.72),
                 L=HIP_L, feet=stand(0.55)), ease="inout", hold=0.2,
          fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.5, color="main"),
              FX("burst", anchor="hand_r", size=0.8, count=8, dur=0.6, color="second", motif="glyph")]),
        # en garde: side on, sword-hand bent forward, the free arm curved up behind her head
        K(0.25, S(lt=(-4, 55, 0), lt_p=(0, -0.6, 0), ut=(0, 6, 0), head=(0, -56, 0), R=(0.1, 0.1, -0.85, 0.62),
                  L=(-0.55, 0.75, 0.45, 0.78), feet=lunge("R", 1.05)), label="gather", hold=0.3, tremble=1.2,
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.5, color="main")]),
        # the full lunge: the gold thread shoots 30 studs
        K(0.08, _LUNGE, snap=0.2, hitstop=0.14, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=1.6, range=30, speed=200, trail=True, color="main"),
              FX("tether", anchor="hand_r", dist=30, width=0.8, dur=0.9, color="main"),
              FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.4, color="second", motif="spark"),
              FX("shake", intensity=0.25, dur=0.15)]),
        # three punches of holes along the line
        K(0.08, _RECOVER),
        K(0.07, _LUNGE, snap=0.12,
          fx=[FX("burst", anchor="front", dist=10, size=1.0, count=8, dur=0.4, color="second", motif="card")]),
        K(0.08, _RECOVER),
        K(0.07, _LUNGE, snap=0.12,
          fx=[FX("burst", anchor="front", dist=18, size=1.0, count=8, dur=0.4, color="second", motif="card")]),
        K(0.08, _RECOVER),
        K(0.07, _LUNGE, snap=0.12,
          fx=[FX("burst", anchor="front", dist=26, size=1.2, count=10, dur=0.4, color="second", motif="card")]),
        # the thread pulled taut between both hands, leaning back: the target is Ordered
        K(0.16, S(lt=(14, 0, 0), lt_p=(0, -0.65, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.45, -0.75, 0.15, 0.85),
                  L=(-0.25, 0.9, -0.35, 0.95), feet=wide(1.0)), snap=0.15, hitstop=0.12, hit=True,
          fx=[FX("tether", anchor="hands", dist=28, width=1.0, dur=0.6, hand=True, color="second"),
              FX("burst", anchor="front", dist=28, size=2.0, count=16, dur=1.0, color="main", motif="card"),
              FX("ring", anchor="front", dist=28, radius=4, width=0.7, dur=0.8, air=True, color="second")]),
        # a wagging finger: that is all it can do
        K(0.2, S(lt=(2, 0, 3), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, -6), R=(0.35, 0.8, -0.3, 0.68),
                 L=HIP_L, feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, -3), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 6), R=(0.1, 0.82, -0.3, 0.68),
                  L=HIP_L, feet=stand(0.6)), ease="inout"),
        K(0.14, S(lt=(2, 0, 3), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, -6), R=(0.35, 0.8, -0.3, 0.68),
                  L=HIP_L, feet=stand(0.6)), ease="inout", hold=0.4),
    ], notes="Finger raised, en garde, a full lunge shoots the thread, three hole-punches, pulled taut, a finger wag."),
    strike=strike("line", knock="none", power=8, reach=30, width=4),
    hold_fx=[FX("ring", anchor="feet", radius=15, width=0.8, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: 24,000 Cards
_SEAT = dict(lt_p=(0, -1.5, 0), legs=SEATED)


def _weave(dt, lt, R, L, dist, fx_color="main", hit=True):
    return K(dt, S(lt=lt, ut=(0, lt[1] * 0.6, 0), R=R, L=L, **_SEAT), snap=0.1, hitstop=0.05, hit=hit,
             fx=[FX("burst", anchor="front", dist=dist, size=2.2, count=18, dur=0.6, color=fx_color, motif="card"),
                 FX("slash", anchor="front", dist=dist, radius=9, arc=170, tilt=0, spin=1 if lt[1] > 0 else -1,
                    width=0.8, dur=0.25, color="second")])


V = Move(
    tap=Clip([
        # palms smooth the gold grid flat across the ground ahead
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.35, 0), ut=(-6, 0, 0), R=(0.75, -0.25, -0.65, 0.95), rw=(0, 0, -60),
                 L=(-0.75, -0.25, -0.65, 0.95), lw=(0, 0, 60), feet=wide(0.9)), ease="inout",
          fx=[FX("zone", anchor="front", dist=25, radius=20, dur=1.2, runes=True, color="second"),
              FX("ring", anchor="front", dist=25, radius=20, width=0.8, dur=0.8, color="main")]),
        # she sits at a phantom loom, hands on the beater
        K(0.4, S(lt=(-6, 0, 0), ut=(-4, 0, 0), R=(0.25, -0.15, -0.8, 0.7), L=(-0.25, -0.15, -0.8, 0.7), **_SEAT),
          ease="inout", label="gather", hold=0.3, tremble=1.0,
          fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=25, size=34, strike=1.9, dur=3.6,
                 color="main", color2="second")]),
        # the weave: shuttle right-to-left, left-to-right, the beater pulled home... eight passes
        _weave(0.12, (-6, 32, 0), (-0.95, 0.1, -0.3, 1), (-0.6, -0.1, 0.25, 0.75), 22),
        _weave(0.12, (-6, -32, 0), (0.6, -0.1, 0.25, 0.75), (0.95, 0.1, -0.3, 1), 28),
        _weave(0.1, (16, 0, 0), (0.2, -0.25, -0.45, 0.45), (-0.2, -0.25, -0.45, 0.45), 25, "second"),
        _weave(0.12, (-8, 34, 0), (-0.95, 0.3, -0.2, 1), (-0.6, -0.05, 0.25, 0.75), 21),
        _weave(0.12, (-8, -34, 0), (0.6, -0.05, 0.25, 0.75), (0.95, 0.3, -0.2, 1), 29),
        _weave(0.1, (18, 0, 0), (0.2, -0.25, -0.45, 0.45), (-0.2, -0.25, -0.45, 0.45), 25, "second"),
        _weave(0.12, (-10, 36, 0), (-0.95, 0.45, -0.1, 1), (-0.6, -0.05, 0.25, 0.75), 24),
        # she rises and stamps both palms down: the portrait is stitched
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.15, -0.45, -0.9, 1),
                  rw=(-50, 0, 0), L=(-0.15, -0.45, -0.9, 1), lw=(-50, 0, 0), feet=lunge("L", 1.3)),
          snap=0.15, hitstop=0.16, hit=True,
          fx=[FX("burst", anchor="front", dist=25, size=6.0, count=44, dur=1.0, color="main", motif="card"),
              FX("ring", anchor="front", dist=25, radius=20, width=2.4, count=2, dur=0.7, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # she straightens and admires it, hands clasped at her chest, cards snowing down
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(-8, 0, 8), R=(-0.12, -0.2, -0.5, 0.45),
                  L=(0.12, -0.2, -0.5, 0.45), feet=stand(0.55)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=25, size=5.0, count=34, dur=1.8, color="main", motif="snow")]),
    ], notes="Smooths the grid, sits at a phantom loom, eight shuttle-and-beater passes, stamps the portrait, admires."),
    strike=strike("circle", knock="none", power=10, radius=20, centre=25),
    hold_fx=[FX("zone", anchor="front", dist=15, radius=12, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="card")],
)

# =========================================================================================== F: Note G


def _crank(dt, d):
    return K(dt, S(lt=(-4, -10, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=d, L=HIP_L, feet=wide(0.9)), ease="linear")


def _volley(i, side):
    k = i / 5.0
    lt = (-6 - 20 * k, 14 * side, 0)
    hand = (0.25 * side, 0.05, -1, 0.85 + 0.15 * k)
    other = (-0.4 * side, -0.4, 0.4, 0.7)
    R, L = (hand, other) if side > 0 else (other, (hand[0], hand[1], hand[2], hand[3]))
    if i >= 4:
        R, L = (0.18, 0.05, -1, 1), (-0.18, 0.05, -1, 1)
    return K(0.12, S(lt=lt, lt_p=(0, -0.35 - 0.1 * i, 0), ut=(-4, 8 * side, 0), R=R, L=L, rw=(-45, 0, 0),
                     lw=(-45, 0, 0), feet=wide(0.9 + 0.04 * i)), snap=0.15, hitstop=0.05 + 0.015 * i, hit=True,
             fx=[FX("cone", anchor="front", length=60, angle=40, dur=0.4, color="main" if i % 2 else "second"),
                 FX("burst", anchor="front", dist=15 + 4 * i, size=1.6 + 0.4 * i, count=12 + 4 * i, dur=0.6,
                    color="second", motif="card")])


F = Move(
    tap=Clip([
        # she steps back and sweeps both arms up over her head: the Engine assembles behind her
        K(0.5, S(lt=(16, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.4, 0.8, 0.5, 1),
                 L=(-0.4, 0.8, 0.5, 1), feet=lunge("R", 1.0)), ease="inout",
          fx=[FX("darken", intensity=0.45, dur=7.0),
              FX("hero", shape="tower", anchor="feet", dist=-10, size=35, strike=1.0, dur=7.4, color="main",
                 color2="accent"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.8, color="second")]),
        K(0.3, S(lt=(20, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.45, 0.85, 0.45, 1),
                 L=(-0.45, 0.85, 0.45, 1), feet=lunge("R", 1.0)), label="gather", hold=0.45, tremble=1.4,
          fx=[FX("rays", anchor="feet", dist=-10, radius=26, count=8, height=160, dur=2.0, color="main")]),
        # she turns the crank at her side: twice round, the number wheels clack
        _crank(0.16, (0.55, -0.5, -0.6, 0.8)),
        _crank(0.12, (0.6, -0.75, 0.05, 0.8)),
        _crank(0.12, (0.6, -0.05, 0.3, 0.8)),
        K(0.12, S(lt=(-4, -10, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=(0.55, 0.15, -0.5, 0.8), L=HIP_L,
                  feet=wide(0.9)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.4, color="second", motif="glyph")]),
        _crank(0.11, (0.55, -0.5, -0.6, 0.8)),
        _crank(0.11, (0.6, -0.75, 0.05, 0.8)),
        _crank(0.11, (0.6, -0.05, 0.3, 0.8)),
        K(0.11, S(lt=(-4, -10, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=(0.55, 0.15, -0.5, 0.8), L=HIP_L,
                  feet=wide(0.9)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.4, color="second", motif="glyph")]),
        # six volleys, conducted hand by hand, each bigger than the last
        _volley(0, 1), _volley(1, -1), _volley(2, 1), _volley(3, -1), _volley(4, 1), _volley(5, -1),
        # she rises; the three ghost Engines lock in round the target
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.35, 1, 0, 1), rw=(0, 0, -30),
                 L=(-0.35, 1, 0, 1), lw=(0, 0, 30), feet=air(0.45, 0.5), air=True), ease="out", hold=0.4,
          tremble=1.6,
          fx=[FX("summon", anchor="front", dist=30, count=3, size=8, dur=2.4, color="main"),
              FX("charge", anchor="hands", size=4.0, dur=0.8, color="second"),
              FX("flash", intensity=0.3, dur=0.15, color="accent")]),
        # the piston: both palms driven down and forward as she lands
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.15, -0.1, -1, 1),
                  rw=(-60, 0, 0), L=(-0.15, -0.1, -1, 1), lw=(-60, 0, 0), feet=lunge("L", 1.6)), ease="in",
          hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("beam", anchor="hands", length=60, width=6.5, dur=0.8, color="main", impact=True),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="front", dist=30, radius=24, width=3.5, count=3, dur=0.9, color="second"),
              FX("burst", anchor="front", dist=30, size=8.0, count=50, dur=1.0, color="main", motif="card"),
              FX("pillar", anchor="front", dist=30, radius=8, height=120, dur=0.9, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.15, -0.1, -1, 1),
                 rw=(-60, 0, 0), L=(-0.15, -0.1, -1, 1), lw=(-60, 0, 0), feet=lunge("L", 1.6)), hold=0.5,
          tremble=1.6),
        # she straightens and reads her notes, a little book open in both hands
        K(0.5, S(lt=(-2, 0, 0), lt_p=(0, -0.15, 0), ut=(-4, 0, 0), head=(-22, 0, 0), R=(-0.05, -0.5, -0.6, 0.55),
                 L=(0.05, -0.5, -0.6, 0.55), rw=(0, 0, -40), lw=(0, 0, 40), feet=stand(0.55)), ease="inout",
          hold=0.6,
          fx=[FX("burst", anchor="front", dist=30, size=5.0, count=30, dur=2.0, color="second", motif="glyph"),
              FX("zone", anchor="front", dist=30, radius=24, dur=2.0, color="main")]),
    ], notes="Sweeps the Engine up behind her, cranks it twice, six growing volleys, rises, drives the piston beam."),
    strike=strike("cone", knock="back", power=6, at="VFX_Ultimate", reach=60, angle=40),
    hold_fx=None,
)

# =========================================================================================== Awakening
_WRITE = dict(lt=(-14, 0, 0), lt_p=(0, -1.35, 0), ut=(-10, 0, 0), head=(-20, 0, 0), L=(0.12, -0.5, -0.6, 0.55),
              lw=(0, 0, 50), feet=kneel("L"))
AWAKEN = Clip([
    # kneeling, writing Note G on her knee
    K(0.6, S(R=(-0.05, -0.45, -0.6, 0.5), **_WRITE), ease="inout", hold=0.9,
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
             L=(-0.4, -0.3, -0.4, 0.7), feet=tiptoe(0.5)), snap=0.15,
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
      mark=["ModelSwap", "VFX_Awaken"],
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

KIT = Kit("Ada Lovelace", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
