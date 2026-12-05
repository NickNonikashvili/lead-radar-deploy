"""Nzinga (Historical, a royal battle-axe, two-handed unless the left hand is busy): Queen of Ndongo and Matamba.

  M1   five blows: a low horizontal sweep pivoting on the left foot, a high backhand return stepping through, a
       skip-hop into a vertical chop, the axe-beard hook reached out and yanked back, a full turn flinging a knife.
  Z    The Seat at Luanda: palm on the earth calling the stone, ripped upward as the throne bursts out 20 studs away,
       the axe whirled overhead, then she sits on the air as if on her attendant's back, chin high, axe across her lap.
  X    Two Axes, One River: arms crossed at the shoulders, both axes flung out in two arcs, she hauls the river cord
       hand over hand leaning back, then catches the axes and rests one on her shoulder.
  C    A Mat for the Governor: the rolled mat held high behind her, cracked forward like a whip, a flat palm pressing
       the target down to sit, then a sideways look, hand on hip, axe on her shoulder.
  V    Kindonga Islands: the axe butt stamps and the river floods, then three leaps from island to island - a
       two-handed chop, a spinning sweep, a kneeling plunge - and she stands on the last island, axe raised.
  F    Queen of Ndongo and Matamba: two drum-beats of the haft, she rises onto the dais, beckons the court in and
       points them down to kneel, raises the axe in both hands and decrees: seven gold axes fall; she stands in state.
  Awaken  Ngola of Two Kingdoms: seated on the kneeling attendant, she rises, lifts the axe level over her head like a
       crown, a spinning cape-swirl as the dais rises (the change), sweeps her hand over both kingdoms, guard.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- recurring stance: the queen's guard, axe head high and forward, left foot leading ----------------------------
GUARD = S(lt=(-6, 20, 0), lt_p=(0, -0.5, 0), ut=(0, 10, 0), R=(0.3, -0.2, -0.8, 0.75), aim=(0.1, 0.6, -0.8),
          feet=lunge("L", 1.0))
SEATED_POSE = S(lt=(4, 0, 0), lt_p=(0, -1.05, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.35, -0.55, -0.6, 0.62),
                aim=(-1, 0.05, -0.1), feet={"R": (0.45, -1.0, 0), "L": (-0.45, -1.0, 0)}, legs=SEATED)

# =========================================================================================== M1: Royal battle-axe
M1 = [
    # 1. the low sweep: axe drawn behind the right hip, swung flat across at knee height as she pivots left
    Clip([
        K(0.14, S(lt=(-10, -30, 0), lt_p=(0, -0.6, 0), ut=(-4, -26, 0), R=(0.7, -0.5, 0.45, 0.85),
                  aim=(0.6, -0.3, 0.75), feet=lunge("L", 1.1))),
        K(0.1, S(lt=(-20, 32, 0), lt_p=(0, -0.95, 0), ut=(-8, 30, 0), head=(-6, 0, 0), R=(-0.6, -0.7, -0.4, 1),
                 aim=(-0.8, -0.35, -0.4), feet=lunge("L", 1.3)),
          snap=0.12, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=180, tilt=-6, spin=1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=10, dur=0.35, color="second", motif="drop")]),
        K(0.16, S(lt=(-14, 46, 0), lt_p=(0, -0.85, 0), ut=(-4, 32, 0), R=(-0.7, -0.55, 0.0, 0.95),
                  aim=(-0.8, -0.2, 0.4), feet=lunge("L", 1.25)), hold=0.08),
    ], notes="A flat axe sweep at knee height, pivoting left on the front foot."),
    # 2. the backhand return, high: elbows up, the axe carried across at head height as the right foot steps through
    Clip([
        K(0.12, S(lt=(-2, 36, 0), lt_p=(0, -0.45, 0), ut=(4, 26, 0), R=(-0.6, 0.55, -0.2, 0.75),
                  aim=(-0.7, 0.5, 0.3), feet=lunge("L", 1.1))),
        K(0.09, S(lt=(-8, -42, 0), lt_p=(0, -0.65, 0), ut=(2, -30, 0), R=(0.85, 0.35, -0.35, 1),
                  aim=(0.9, 0.3, -0.1), feet=lunge("L", 1.4)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=20, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=3.5, size=0.9, count=8, dur=0.3, color="accent", motif="star")]),
        K(0.16, S(lt=(-4, -36, 0), lt_p=(0, -0.5, 0), ut=(2, -26, 0), R=(0.8, 0.1, 0.1, 0.9), aim=(0.7, 0.4, 0.5),
                  feet=lunge("L", 1.35)), hold=0.08),
    ], notes="High backhand return across at head height, stepping through onto the right foot."),
    # 3. a skip-hop, axe straight up behind the head, landing in a vertical chop
    Clip([
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, 0.7, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.15, 1, 0.3, 0.9),
                  aim=(0.05, 0.3, 1), feet=air(0.45, 0.6), air=True)),
        K(0.1, S(lt=(-34, 0, 0), lt_p=(0, -0.9, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.1, -0.5, -0.85, 1),
                 aim=(0, -0.85, -0.5), feet=lunge("R", 1.55)),
          ease="in", hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=90, spin=-1, width=1.4, dur=0.22, color="main",
                 particles=True),
              FX("ring", anchor="front", dist=4, radius=4, width=0.8, dur=0.35, color="second"),
              FX("burst", anchor="front", dist=4, size=1.1, count=10, dur=0.35, color="second", motif="drop")]),
        K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), R=(0.15, -0.6, -0.6, 0.9), aim=(0, -0.7, -0.7),
                  feet=lunge("R", 1.45)), hold=0.08),
    ], notes="A skip-hop with the axe straight up, landing in a vertical chop."),
    # 4. the hook: axe reached far out flat, its beard hooked behind them, then yanked back to her hip as she steps back
    Clip([
        K(0.13, S(lt=(-26, 10, 0), lt_p=(0, -0.65, 0), ut=(-8, 6, 0), R=(0.1, 0.0, -1, 1), aim=(-0.6, 0.05, -0.8),
                  feet=lunge("L", 1.6))),
        K(0.11, S(lt=(18, -24, 0), lt_p=(0, -0.55, 0), ut=(12, -14, 0), head=(-8, 0, 0), R=(0.55, -0.35, 0.3, 0.7),
                  aim=(-0.4, -0.1, -0.9), feet=lunge("L", 0.7)),
          snap=0.15, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("tether", anchor="tip", dist=6, width=0.7, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.35, color="main", motif="drop")]),
        K(0.16, S(lt=(10, -20, 0), lt_p=(0, -0.5, 0), ut=(6, -10, 0), R=(0.5, -0.4, 0.2, 0.72), aim=(-0.2, 0.2, -1),
                  feet=lunge("L", 0.8)), hold=0.08),
    ], notes="The axe-beard hook: reached out flat, hooked, yanked back to the hip; drags 3 studs."),
    # 5. a full turn to her left, axe swung out wide, and a knife flung sidearm from the left hand at the end
    Clip([
        K(0.12, S(lt=(-8, -30, 0), lt_p=(0, -0.6, 0), ut=(0, -22, 0), R=(0.6, -0.3, 0.4, 0.85), aim=(0.6, 0.2, 0.7),
                  L=(0.45, -0.1, -0.5, 0.55), one_hand=True, feet=wide(0.95))),
        K(0.26, S(lt=(-6, 20, 0), lt_p=(0, -0.55, 0), ut=(0, 14, 0), R=(0.9, 0.0, 0.3, 0.95), aim=(1, 0.2, 0.3),
                  L=(-0.1, 0.1, 0.9, 0.85), one_hand=True, feet=wide(1.0)), spin=360),
        K(0.09, S(lt=(-18, -36, 0), lt_p=(0, -0.7, 0), ut=(-6, -26, 0), head=(6, 20, 0), R=(0.7, -0.3, 0.5, 0.9),
                  aim=(0.7, 0.4, 0.5), L=(0.1, 0.0, -1, 1), one_hand=True, feet=lunge("L", 1.5)),
          snap=0.25, hitstop=0.1, hit=(0.12, 0.3), mark="Release",
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=24, speed=160, trail=True, impact=True,
                 color="accent"),
              FX("burst", anchor="hand_l", size=1.2, count=12, dur=0.35, color="second", motif="star"),
              FX("burst", anchor="front", dist=24, size=1.8, count=14, dur=0.5, color="main", motif="drop",
                 delay=0.15),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(-12, -30, 0), lt_p=(0, -0.6, 0), ut=(-2, -20, 0), R=(0.6, -0.5, 0.4, 0.85), aim=(0.6, 0.3, 0.6),
                 L=(0.0, -0.2, -0.9, 0.9), one_hand=True, feet=lunge("L", 1.4)), hold=0.15),
    ], notes="A full turn to the left with the axe out wide, then a throwing knife flung from the left hand (24 studs)."),
]

# =========================================================================================== Z: The Seat at Luanda
Z = Move(
    tap=Clip([
        # she crouches and lays her left palm on the earth, calling the river stone; axe held back
        K(0.3, S(lt=(-26, 12, 0), lt_p=(0, -1.2, 0), ut=(-10, 8, 0), head=(14, 0, 0), L=(-0.25, -0.9, -0.35, 1),
                 R=(0.6, -0.2, 0.55, 0.85), aim=(0.4, 0.5, 0.7), one_hand=True, feet=lunge("L", 1.2)),
          ease="inout", label="gather", hold=0.4, tremble=1.8,
          fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.7, color="main"),
              FX("zone", anchor="front", dist=20, radius=12, dur=1.0, color="dark", runes=True),
              FX("cracks", anchor="front", dist=20, radius=10, dur=1.0, color="second")]),
        # the palm ripped upward, rising onto her toes: the throne BURSTS from the ground 20 studs away
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, -0.05, 0), ut=(14, 0, 0), head=(-6, 0, 0), L=(-0.3, 1, -0.4, 1),
                  lw=(40, 0, 0), R=(0.55, -0.5, 0.3, 0.8), aim=(0.3, 0.2, 0.9), one_hand=True, feet=tiptoe(0.65)),
          snap=0.22, hitstop=0.16, hit=True, label="release",
          fx=[FX("pillar", anchor="front", dist=20, radius=6, height=60, dur=0.8, color="main"),
              FX("debris", anchor="front", dist=20, count=20, size=2.2, dur=1.4),
              FX("burst", anchor="front", dist=20, size=4.0, count=40, dur=1.0, color="main", motif="drop"),
              FX("ring", anchor="front", dist=20, radius=12, width=3.0, count=2, dur=0.7, color="second"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # the axe whirled once over her head as the throne settles
        K(0.34, S(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.2, 1, -0.1, 0.95),
                  aim=(1, 0.15, 0), L=(-0.5, 0.1, -0.5, 0.6), one_hand=True, feet=stand(0.75)), spin=360,
          fx=[FX("slash", anchor="head", radius=8, arc=360, tilt=0, spin=1, width=1.6, dur=0.4, color="second",
                 particles=True, delay=-0.3)]),
        # ...and she sits on the air as if on her attendant's back: eye to eye, axe across her lap
        K(0.35, SEATED_POSE, ease="inout", hold=0.75,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="accent", motif="star"),
              FX("zone", anchor="front", dist=20, radius=12, dur=2.0, color="main")]),
    ], notes="Palm on the earth, ripped upward as the throne erupts at 20 studs, the axe whirled, then seated in state."),
    strike=strike("circle", knock="up", power=10, radius=12, centre=20),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=0, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.2, count=8, dur=0.4, loop=True, color="main", motif="drop")],
)

# =========================================================================================== X: Two Axes, One River
X = Move(
    tap=Clip([
        # both axes crossed at her chest, coiled down
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), R=(0.25, -0.2, -0.8, 0.6), aim=(0.2, 0.5, -0.8),
                  L=(-0.25, -0.2, -0.8, 0.6), one_hand=True, feet=wide(1.0, 0.1))),
        K(0.2, S(lt=(-12, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(-0.4, 0.2, -0.6, 0.55),
                 aim=(-0.4, 0.8, 0.3), L=(0.4, 0.2, -0.6, 0.55), one_hand=True, feet=lunge("L", 1.15)),
          ease="inout", label="gather", hold=0.3, tremble=1.6,
          fx=[FX("charge", anchor="hands", size=2.2, dur=0.6, color="main")]),
        # FLUNG: both arms scissor out forward-wide, the two axes arc away on a cord of river water
        K(0.09, S(lt=(-18, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.75, 0.15, -0.65, 1),
                  aim=(0.6, 0.2, -0.8), L=(-0.75, 0.15, -0.65, 1), one_hand=True, feet=lunge("L", 1.5)),
          snap=0.22, hitstop=0.1, mark="Release", label="release", hit=(0.15, 0.35),
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=30, speed=140, trail=True, impact=True,
                 color="accent"),
              FX("projectile", anchor="hand_l", size=3.0, range=30, speed=140, trail=True, impact=True,
                 color="accent"),
              FX("tether", anchor="hands", dist=30, width=1.0, dur=0.8, color="main", delay=0.1),
              FX("burst", anchor="hands", size=1.4, count=16, dur=0.5, color="main", motif="drop")]),
        # hauling the cord hand over hand, leaning back: the hooked target is yanked 10 studs toward her
        K(0.18, S(lt=(16, 0, 0), lt_p=(0, -0.7, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.2, -0.1, -0.9, 0.85),
                  aim=(0.1, 0.9, -0.3), L=(-0.15, -0.3, -0.5, 0.55), one_hand=True, feet=lunge("L", 1.0)),
          snap=0.1, fx=[FX("tether", anchor="hands", dist=20, width=1.1, dur=0.4, color="main")]),
        K(0.16, S(lt=(26, 0, 0), lt_p=(0, -0.85, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.3, 0.1, -0.5, 0.6),
                  aim=(0.1, 0.9, -0.3), L=(-0.1, -0.05, -0.95, 0.9), one_hand=True, feet=lunge("L", 0.7)),
          snap=0.15, hitstop=0.12, hit=True,
          fx=[FX("tether", anchor="hands", dist=10, width=1.2, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=8, size=2.4, count=24, dur=0.7, color="main", motif="drop"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # the axes snap back into her hands: she catches them high, then rests the axe on her shoulder
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), R=(0.35, 0.75, -0.3, 0.85), aim=(0.2, 0.9, 0.2),
                  L=(-0.35, 0.75, -0.3, 0.85), one_hand=True, feet=stand(0.75)), snap=0.12,
          fx=[FX("burst", anchor="hands", size=1.8, count=20, dur=0.6, color="accent", motif="star")]),
        K(0.3, S(lt=(0, 16, 0), lt_p=(0, -0.3, 0), ut=(2, 10, 0), head=(6, 0, 0), R=(0.35, 0.4, 0.2, 0.42),
                 aim=(0.1, 0.4, 0.9), L=(-0.35, -0.55, -0.25, 0.55), one_hand=True, feet=stand(0.7)), ease="inout",
          hold=0.6, fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="main", motif="drop")]),
    ], notes="Arms crossed, two axes flung in arcs on a river cord, hauled in hand over hand, caught, axe on shoulder."),
    strike=strike("line", knock="pull", power=8, at="Release", reach=30, width=6),
    hold_fx=[FX("charge", anchor="hands", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=6, dur=0.4, loop=True, color="main", motif="drop")],
)

# =========================================================================================== C: A Mat for the Governor
C = Move(
    tap=Clip([
        # she takes the rolled mat from under her arm
        K(0.2, S(lt=(-4, 24, 0), lt_p=(0, -0.4, 0), ut=(0, 18, 0), L=(0.35, -0.3, -0.4, 0.5),
                 R=(0.45, -0.6, 0.1, 0.8), aim=(0.45, -0.6, -0.6), one_hand=True, feet=stand(0.75))),
        # the mat's end held high behind her, back arched, like a whip ready to crack
        K(0.24, S(lt=(16, 30, 0), lt_p=(0, -0.55, 0), ut=(16, 20, 0), head=(-4, -20, 0), L=(-0.3, 0.75, 0.6, 1),
                  R=(0.55, -0.55, 0.2, 0.82), aim=(0.5, -0.6, -0.55), one_hand=True, feet=lunge("R", 1.25)),
          label="gather", hold=0.3, tremble=1.4,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="accent")]),
        # CRACK: the left arm whips over and down, the mat unrolls through the air 35 studs
        K(0.09, S(lt=(-28, -24, 0), lt_p=(0, -0.75, 0), ut=(-12, -16, 0), head=(12, 10, 0), L=(0.1, -0.4, -1, 1),
                  R=(0.6, -0.5, 0.3, 0.82), aim=(0.5, -0.55, -0.6), one_hand=True, feet=lunge("R", 1.6)),
          snap=0.25, hitstop=0.1, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=3.4, range=35, speed=120, trail=True, impact=True,
                 color="accent"),
              FX("tether", anchor="hand_l", dist=12, width=1.6, dur=0.3, color="second"),
              FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.3, color="accent", motif="smoke")]),
        # a flat palm pressed down: "sit". The target drops cross-legged in a puff of gold dust
        K(0.18, S(lt=(-6, 0, 0), lt_p=(0, -0.9, 0), ut=(-2, 0, 0), head=(-6, 0, 0), L=(-0.1, -0.35, -0.95, 0.9),
                  lw=(70, 0, 0), R=(0.55, -0.5, 0.25, 0.8), aim=(0.5, -0.55, -0.6), one_hand=True, feet=wide(1.05)),
          ease="in", hitstop=0.14, hit=True,
          fx=[FX("burst", anchor="front", dist=35, size=3.0, count=30, dur=1.0, color="accent", motif="smoke"),
              FX("ring", anchor="front", dist=35, radius=6, width=1.6, dur=0.6, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -1.05, 0), ut=(-4, 0, 0), head=(-8, 0, 0), L=(-0.1, -0.6, -0.8, 0.9),
                 lw=(80, 0, 0), R=(0.55, -0.5, 0.25, 0.8), aim=(0.5, -0.55, -0.6), one_hand=True, feet=wide(1.05)),
          hold=0.2),
        # she turns half away, chin up, hand on hip, axe on her shoulder: the insult returned
        K(0.35, S(lt=(2, -34, 0), lt_p=(0, -0.2, 0), ut=(6, -14, 0), head=(10, 40, 0), L=(-0.55, -0.35, 0.15, 0.48),
                  R=(0.3, 0.45, 0.25, 0.42), aim=(0.15, 0.3, 0.95), one_hand=True,
                  feet={"R": (0.5, 0.1, 0), "L": (-0.25, -0.5, 0.05, 20)}), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=35, size=2.2, count=16, dur=1.8, color="second", motif="smoke")]),
        K(0.22, S(lt=(0, -10, 0), lt_p=(0, -0.25, 0), ut=(2, -6, 0), R=(0.35, 0.0, -0.6, 0.6), aim=(0.1, 0.8, -0.4),
                  L=(-0.4, -0.5, -0.1, 0.6), one_hand=True, feet=stand(0.7)), ease="inout"),
    ], notes="The rolled mat cracked forward like a whip, a palm pressing the target to sit, a disdainful turn."),
    strike=strike("circle", knock="down", power=7, at="Release", radius=6, centre=35),
    hold_fx=[FX("zone", anchor="feet", radius=6, dur=0.4, loop=True, color="accent"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Kindonga Islands
V = Move(
    tap=Clip([
        # the haft stamped down, left arm sweeping out flat: the river floods the circle and five islands rise
        K(0.22, S(lt=(-6, -20, 0), lt_p=(0, -0.7, 0), ut=(0, -14, 0), R=(0.2, -0.7, -0.4, 0.8), aim=(0.05, 1, 0.1),
                  L=(-0.95, -0.1, -0.3, 1), one_hand=True, feet=wide(1.1)), snap=0.12, hitstop=0.1,
          fx=[FX("ring", anchor="front", dist=20, radius=34, width=3.0, dur=1.0, color="main"),
              FX("zone", anchor="front", dist=20, radius=34, dur=3.0, color="main"),
              FX("spikes", anchor="front", dist=20, pattern="ring", length=17, count=5, height=8, dur=1.2,
                 color="dark"),
              FX("shake", intensity=0.4, dur=0.4)]),
        # crouched to spring, both hands on the axe
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -1.15, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.4, -0.3, 0.5, 0.8),
                 aim=(0.3, 0.5, 0.8), feet=squat(1.0)), ease="inout", label="gather", hold=0.25, tremble=1.6,
          fx=[FX("charge", anchor="feet", size=2.4, dur=0.5, color="main")]),
        # leap 1: up with the axe overhead...
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, 2.8, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.15, 1, 0.3, 0.95),
                 aim=(0, 0.35, 1), feet=air(0.5, 0.9), air=True), mark="VFX_Leap", label="release"),
        # ...down with a two-handed chop: a crown of water
        K(0.15, S(lt=(-30, 0, 0), lt_p=(0, -0.95, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.1, -0.55, -0.85, 1),
                  aim=(0, -0.8, -0.6), feet=lunge("L", 1.4)), ease="in", hitstop=0.12, hit=True, mark="Land",
          fx=[FX("ring", anchor="feet", radius=10, width=2.4, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=3.0, count=30, dur=0.8, color="main", motif="drop"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # leap 2: a full spinning sweep in the air, landing wide
        K(0.36, S(lt=(-6, 0, 0), lt_p=(0, 2.4, 0), R=(1, 0.0, -0.2, 1), aim=(1, 0.1, -0.2), feet=air(0.6, 0.6),
                  air=True), spin=-360,
          fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=6, spin=-1, width=2.0, dur=0.35, color="second",
                 particles=True, delay=-0.3)]),
        K(0.15, S(lt=(-16, -30, 0), lt_p=(0, -1.0, 0), ut=(-6, -20, 0), R=(0.85, -0.4, -0.4, 1),
                  aim=(0.85, -0.2, -0.45), feet=wide(1.15, 0.2)), ease="in", hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="feet", radius=10, width=2.4, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=3.0, count=30, dur=0.8, color="accent", motif="drop")]),
        # leap 3: tucked high, then a kneeling plunge of the axe into the island
        K(0.24, S(lt=(-4, 0, 0), lt_p=(0, 3.4, 0), ut=(-6, 0, 0), R=(0.2, 0.8, -0.4, 0.9), aim=(0.1, 0.9, 0.2),
                  feet=air(0.4, 1.0), legs=TUCK, air=True)),
        K(0.16, S(lt=(-28, 0, 0), lt_p=(0, -1.4, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.15, -0.8, -0.55, 1),
                  aim=(0.05, -0.9, -0.4), feet=kneel("R")), ease="in", hitstop=0.18, hit=True, mark="Impact",
          fx=[FX("ring", anchor="feet", radius=10, width=3.0, count=2, dur=0.7, color="main"),
              FX("pillar", anchor="feet", radius=5, height=40, dur=0.7, color="main"),
              FX("burst", anchor="feet", size=4.0, count=40, dur=1.0, color="main", motif="drop"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # she stands on the last island, axe raised to the sky
        K(0.4, S(lt=(4, 10, 0), lt_p=(0, -0.2, 0), ut=(8, 6, 0), head=(6, 0, 0), R=(0.2, 1, -0.1, 1),
                 aim=(0.1, 1, -0.2), feet=lunge("L", 0.8)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=3.6, count=26, dur=1.8, color="main", motif="drop")]),
    ], notes="Stamp floods the circle, islands rise; three leaps: a chop, a spinning sweep, a kneeling plunge; axe up."),
    strike=strike("circle", knock="pull", power=8, radius=10),
    motion=leap("VFX_Leap", "Land", 14, 8),
    hold_fx=[FX("zone", anchor="feet", radius=17, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="feet", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Queen of Ndongo and Matamba
F = Move(
    tap=Clip([
        # the war-drum: the haft beaten on the ground twice, left hand raised to the herald
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.25, -0.2, -0.6, 0.7), aim=(0, 1, -0.05),
                 L=(-0.3, 1, -0.2, 0.95), one_hand=True, feet=wide(1.0)), ease="inout",
          fx=[FX("darken", intensity=0.45, dur=7.0)]),
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), R=(0.25, -0.7, -0.5, 0.8), aim=(0, 1, -0.05),
                  L=(-0.3, 1, -0.2, 0.95), one_hand=True, feet=wide(1.0)), ease="in", hitstop=0.08,
          fx=[FX("ring", anchor="feet", radius=24, width=2.0, dur=0.6, color="main"),
              FX("shake", intensity=0.3, dur=0.15)]),
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.25, -0.2, -0.6, 0.7), aim=(0, 1, -0.05),
                  L=(-0.3, 1, -0.2, 0.95), one_hand=True, feet=wide(1.0))),
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), R=(0.25, -0.7, -0.5, 0.8), aim=(0, 1, -0.05),
                  L=(-0.3, 1, -0.2, 0.95), one_hand=True, feet=wide(1.0)), ease="in", hitstop=0.08,
          fx=[FX("ring", anchor="feet", radius=48, width=2.4, dur=0.8, color="second"),
              FX("field", anchor="feet", radius=70, dur=5.0, color="main"),
              FX("shake", intensity=0.35, dur=0.15)]),
        # she rises onto the 20-stud dais as the stone terraces ripple out to 70 studs
        K(0.6, S(lt=(6, 0, 0), lt_p=(0, 3.2, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.85, 0.1, -0.35, 0.95),
                 aim=(0.6, 0.8, -0.2), L=(-0.85, 0.1, -0.35, 0.95), one_hand=True, feet=stand(0.6), air=True),
          ease="inout", mark=["VFX_Rise", "SuperArmorStart"], hold=0.3,
          fx=[FX("lift", anchor="feet", radius=70, count=34, dur=1.4, color="main"),
              FX("ring", anchor="feet", radius=70, width=4.0, count=4, dur=1.2, color="main"),
              FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="accent")]),
        # she beckons the court in with a closing fist...
        K(0.2, S(lt=(10, 20, 0), lt_p=(0, 3.3, 0), ut=(10, 14, 0), R=(0.6, -0.1, -0.5, 0.85), aim=(0.4, 0.85, -0.2),
                 L=(-0.3, 0.2, -1, 1), one_hand=True, feet=stand(0.6), air=True)),
        K(0.14, S(lt=(18, 10, 0), lt_p=(0, 3.3, 0), ut=(14, 8, 0), head=(-6, 0, 0), R=(0.6, -0.1, -0.5, 0.85),
                  aim=(0.4, 0.85, -0.2), L=(-0.5, 0.0, -0.55, 0.6), one_hand=True, feet=stand(0.6), air=True),
          snap=0.2, hitstop=0.12,
          fx=[FX("tether", anchor="hand_l", dist=40, width=1.6, hand=True, dur=0.7, color="main"),
              FX("cone", anchor="front", length=70, angle=360, dur=0.6, color="dark")]),
        # ...and points the axe down at them: KNEEL
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, 3.1, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, -0.6, -0.8, 1),
                  aim=(0.05, -0.75, -0.65), L=(-0.4, -0.3, 0.3, 0.6), one_hand=True, feet=stand(0.6), air=True),
          snap=0.2, hitstop=0.18, hit=True,
          fx=[FX("ring", anchor="feet", radius=70, width=6.0, count=2, dur=0.8, color="second"),
              FX("burst", anchor="root", size=5.0, count=40, dur=0.9, color="accent", motif="star"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # the decree: the axe raised in both hands, trembling with the herald's horn
        K(0.35, S(lt=(16, 0, 0), lt_p=(0, 3.4, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.12, 1, 0.3, 1),
                  aim=(0, 0.4, 1), L=(-0.1, 1, 0.3, 0.95), one_hand=True, feet=stand(0.6), air=True), ease="inout",
          hold=0.5, tremble=2.0,
          fx=[FX("hero", shape="blade", species="axe", anchor="front", dist=24, size=80, strike=0.8, dur=3.4,
                 color="second", color2="main"),
              FX("charge", anchor="tip", size=4.0, dur=0.8, color="accent")]),
        # SEVEN GOLD AXES FALL as she brings hers down
        K(0.15, S(lt=(-40, 0, 0), lt_p=(0, 3.0, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.08, -0.6, -0.85, 1),
                  aim=(0, -0.85, -0.5), L=(-0.08, -0.6, -0.85, 0.97), one_hand=True, feet=stand(0.6), air=True),
          ease="in", hitstop=0.3, hit=True, mark=["Impact", "VFX_Decree"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("meteor", anchor="front", dist=30, radius=48, count=7, size=6, dur=1.4, color="second"),
              FX("cracks", anchor="feet", radius=70, dur=2.4, color="second"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.0, color="accent"),
              FX("burst", anchor="front", dist=20, size=8.0, count=55, dur=1.2, color="accent", motif="star"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # held there over the kneeling court while the last axes land
        K(0.2, S(lt=(-30, 0, 0), lt_p=(0, 3.0, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.08, -0.65, -0.8, 1),
                 aim=(0, -0.85, -0.5), L=(-0.08, -0.65, -0.8, 0.97), one_hand=True, feet=stand(0.6), air=True),
          hold=0.5, tremble=0.8,
          fx=[FX("meteor", anchor="front", dist=40, radius=40, count=7, size=5, dur=1.2, color="main")]),
        # she steps down from the dais and stands in state, axe planted, left hand open over the court
        K(0.6, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.3, -0.35, -0.5, 0.65),
                 aim=(0.05, 1, 0.05), L=(-0.7, 0.05, -0.6, 0.9), lw=(60, 0, 0), one_hand=True, feet=stand(0.75)),
          ease="inout", mark=["Land", "SuperArmorEnd"], hold=0.8,
          fx=[FX("zone", anchor="feet", radius=70, dur=2.5, runes=True, color="main"),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="star")]),
    ], notes="Two drum-beats, up onto the dais, beckons and points them to kneel, raises the axe, seven axes fall."),
    strike=strike("circle", knock="pull", power=14, radius=70),
    motion=rise("VFX_Rise", "Land", 6, 3.5),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # seated on her kneeling attendant, axe across her lap, chin high
    K(0.6, SEATED_POSE, ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.4, dur=7.5), FX("aura", anchor="root", size=1.4, dur=1.6, color="dark")]),
    # she rises from the seat
    K(0.6, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.35, -0.4, -0.6, 0.62),
             aim=(-1, 0.1, -0.1), L=(-0.35, -0.4, -0.6, 0.62), one_hand=True, feet=stand(0.65)), ease="inout",
      fx=[FX("lift", anchor="feet", radius=28, count=30, dur=1.6, color="main")]),
    # the axe lifted level over her head in both hands, like a crown offered to the sky
    K(0.6, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.35, 1, -0.1, 0.92),
             aim=(-1, 0.05, 0), L=(-0.35, 1, -0.1, 0.92), one_hand=True, feet=tiptoe(0.6)), ease="inout", hold=0.6,
      tremble=1.6,
      fx=[FX("charge", anchor="hands", size=4.0, dur=1.2, color="accent"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="accent")]),
    # the crown comes down: she spins, cape swirling, and the dais rises under her (THE CHANGE)
    K(0.4, S(lt=(-4, 0, 0), lt_p=(0, 0.9, 0), ut=(-2, 0, 0), R=(0.95, 0.1, -0.2, 0.95), aim=(1, 0.3, 0),
             L=(-0.95, 0.1, -0.2, 0.95), one_hand=True, feet=air(0.5, 0.3), air=True), spin=360,
      fx=[FX("cyclone", anchor="root", radius=10, height=14, dur=0.8, color="main", delay=-0.3)]),
    K(0.14, S(lt=(4, 0, 0), lt_p=(0, 0.6, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.4, -0.2, -0.7, 0.75),
              aim=(0.05, 1, 0.05), L=(-0.5, 0.6, -0.4, 0.9), one_hand=True, feet=stand(0.65), air=True),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=30, strike=0.0, dur=4.5,
             color="second", color2="main"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=6.0, count=54, dur=1.0, color="accent", motif="star"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # a sweep of the open hand over both kingdoms, left to right, standing on the dais
    K(0.4, S(lt=(2, 30, 0), lt_p=(0, 0.6, 0), ut=(4, 20, 0), R=(0.4, -0.3, -0.6, 0.7), aim=(0.05, 1, 0.05),
             L=(-0.95, 0.15, -0.3, 1), lw=(60, 0, 0), one_hand=True, feet=stand(0.65), air=True), ease="inout",
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    K(0.6, S(lt=(2, -30, 0), lt_p=(0, 0.6, 0), ut=(4, -20, 0), R=(0.4, -0.3, -0.6, 0.7), aim=(0.05, 1, 0.05),
             L=(0.6, 0.15, -0.8, 1), lw=(60, 0, 0), one_hand=True, feet=stand(0.65), air=True), ease="inout",
      hold=0.5, fx=[FX("zone", anchor="feet", radius=40, dur=2.4, runes=True, color="second")]),
    # down from the dais into the queen's guard
    K(0.6, GUARD, ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="main")]),
], notes="Seated on the attendant, rises, the axe lifted like a crown, a spinning cape-swirl as the dais rises, a sweep.")

KIT = Kit("Nzinga", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
