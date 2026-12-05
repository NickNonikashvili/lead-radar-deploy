"""Archimedes (Historical Element, the bronze rod/compass in the right hand): The Geometer of Syracuse.

An old scholar who fights like a fencing master and thinks out loud: the free hand is usually tucked behind his back,
the rod is a pointer, a compass, a lever and a crane.
  M1   compass-and-rod: a fencer's lunge-jab, an overhead rap, a two-handed sweep at the knees, a leaping chalk spin.
  Z    Dos Moi Pou Sto: sights the target down the rod, plants the fulcrum, hops and presses the lever, watches it fly.
  X    The Iron Hand: the rod becomes a crane jib, his left hand the claw - drop, grip, haul it up twice, let it fall.
  C    Noli Turbare Circulos Meos: draws the circle round himself on one knee, rises palm-out, stabs the line, wags a finger.
  V    Mirrors of Syracuse: shades his eyes at the sun, raises three mirrors with three stamps, angles the light, burns.
  F    Move the Earth: scribbles the diagram, "give me a place to stand", leaps to the lever, hauls it down, the quake.
  Awaken  The Sphere and the Cylinder: cross-legged drawing circles in the sand - EUREKA - leaps up, draws a rainbow circle.
"""
from powers_v4_lib import *  # noqa: F401,F403

BEHIND = (-0.1, -0.45, 0.85, 0.5)        # the free hand tucked behind his back

# =========================================================================================== M1: compass-and-rod string
M1 = [
    # 1. a fencer's lunge: rod tip jabbed straight out, free hand behind his back
    Clip([
        K(0.13, S(lt=(2, -30, 0), lt_p=(0, -0.45, 0), ut=(2, -10, 0), R=(0.45, -0.1, 0.35, 0.6), aim=(0, 0.02, -1),
                  one_hand=True, L=BEHIND, feet=lunge("R", 0.9))),
        K(0.08, S(lt=(-12, 32, 0), lt_p=(0, -0.7, 0), ut=(-4, 12, 0), R=(0.1, 0.05, -1, 1), aim=(0, -0.04, -1),
                  one_hand=True, L=BEHIND, feet=lunge("R", 1.6)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("cone", anchor="front", length=8, angle=14, dur=0.2, color="main"),
              FX("burst", anchor="tip", size=0.9, count=8, dur=0.3, color="second", motif="drop")]),
        K(0.16, S(lt=(-6, 26, 0), lt_p=(0, -0.6, 0), ut=(0, 8, 0), R=(0.25, 0.0, -0.8, 0.85), aim=(0, -0.1, -1),
                  one_hand=True, L=BEHIND, feet=lunge("R", 1.45)), hold=0.08),
    ], notes="A fencer's lunge-jab with the rod tip, free hand tucked behind his back."),
    # 2. the rap: rod lifted over his head, then brought down on the target's head like a schoolmaster's cane
    Clip([
        K(0.13, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.3, 0.9, 0.15, 0.85),
                  aim=(0.1, 0.8, 0.6), one_hand=True, L=BEHIND, feet=tiptoe(0.55))),
        K(0.08, S(lt=(-18, 6, 0), lt_p=(0, -0.62, 0), ut=(-8, 4, 0), R=(0.15, 0.05, -1, 0.95), aim=(0, -0.7, -0.7),
                  one_hand=True, L=(-0.5, -0.4, 0.4, 0.6), feet=lunge("L", 1.3)),
          ease="in", snap=0.12, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=140, tilt=86, spin=-1, width=1.0, dur=0.2, color="main"),
              FX("burst", anchor="front", dist=7, size=1.0, count=10, dur=0.35, color="accent", motif="spark")]),
        K(0.16, S(lt=(-10, 4, 0), lt_p=(0, -0.5, 0), ut=(-4, 2, 0), R=(0.2, -0.1, -0.9, 0.9), aim=(0, -0.55, -0.8),
                  one_hand=True, L=BEHIND, feet=lunge("L", 1.2)), hold=0.08),
    ], notes="An overhead rap with the rod, on his toes and down."),
    # 3. both hands on the rod: a low sweep across the knees from his left to his right
    Clip([
        K(0.13, S(lt=(-6, 40, 0), lt_p=(0, -0.6, 0), ut=(0, 14, 0), R=(-0.45, -0.35, -0.5, 0.75), aim=(-0.8, -0.45, -0.4),
                  feet=wide(0.95))),
        K(0.1, S(lt=(-20, -40, 0), lt_p=(0, -0.9, 0), ut=(-6, -14, 0), R=(0.6, -0.45, -0.55, 0.95),
                 aim=(0.85, -0.45, -0.3), feet=wide(1.1)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=200, tilt=-8, spin=-1, width=1.4, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.2, count=12, dur=0.4, color="second", motif="dust")]),
        K(0.16, S(lt=(-12, -32, 0), lt_p=(0, -0.78, 0), ut=(-2, -10, 0), R=(0.55, -0.4, -0.45, 0.9),
                  aim=(0.8, -0.35, -0.3), feet=wide(1.05)), hold=0.08),
    ], notes="A two-handed low sweep across the knees, his left to his right."),
    # 4. the chalk spin: a crouch, a jump with the rod held out flat - one turn scribes the arc - landing tip-down
    Clip([
        K(0.13, S(lt=(-16, 20, 0), lt_p=(0, -0.85, 0), ut=(-6, 10, 0), R=(0.6, -0.4, 0.2, 0.8), aim=(0.6, -0.4, 0.6),
                  one_hand=True, L=(-0.5, -0.2, -0.6, 0.7), feet=squat(0.9)), hold=0.04),
        K(0.26, S(lt=(-4, 0, 0), lt_p=(0, 1.4, 0), ut=(0, 0, 0), R=(1, 0.0, -0.2, 1), aim=(1, -0.25, -0.2),
                  one_hand=True, L=(-0.9, 0.2, -0.2, 0.9), feet=air(0.5, 0.8), air=True), spin=-360,
          hit=(-0.2, 0.02),
          fx=[FX("slash", anchor="root", radius=12, arc=340, tilt=4, spin=-1, width=1.6, dur=0.32, color="accent",
                 particles=True, delay=-0.22)]),
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), R=(0.25, -0.3, -0.85, 0.95), aim=(0, -0.9, -0.4),
                  one_hand=True, L=(-0.6, 0.1, -0.2, 0.75), feet=lunge("L", 1.3)),
          ease="in", hitstop=0.08, mark="Land",
          fx=[FX("burst", anchor="tip", size=1.8, count=18, dur=0.6, color="accent", motif="glyph"),
              FX("ring", anchor="front", dist=4, radius=12, width=1.2, dur=0.5, color="second"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), R=(0.25, -0.35, -0.8, 0.9), aim=(0, -0.85, -0.45),
                  one_hand=True, L=BEHIND, feet=lunge("L", 1.25)), hold=0.12),
    ], notes="A crouch, a jump and one turn with the rod held flat to scribe the chalk arc, landing tip-down on the point."),
]

# =========================================================================================== Z: Dos Moi Pou Sto
Z = Move(
    tap=Clip([
        # he sights the target down the upright rod at arm's length, head cocked, one eye closed
        K(0.3, S(lt=(2, 6, 0), lt_p=(0, -0.2, 0), ut=(2, 4, 0), head=(0, 0, 14), R=(0.12, 0.2, -1, 0.95),
                 aim=(0, 1, 0.02), one_hand=True, L=BEHIND, feet=stand(0.6)), ease="inout", hold=0.3,
          fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=20, size=12, strike=0.5, dur=3.0,
                 color="accent", color2="main")]),
        # "give me a place to stand": both hands on the rod, its tip planted far out as the fulcrum
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.65, 0), ut=(-8, 0, 0), R=(0.2, -0.1, -0.6, 0.6), aim=(0, -0.6, -0.8),
                 feet=lunge("L", 1.5)), label="gather", hold=0.25, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.2, dur=0.45, color="main"),
              FX("cracks", anchor="front", dist=20, radius=8, dur=1.2, color="accent")]),
        # he hops up onto the near end...
        K(0.16, S(lt=(-6, 0, 0), lt_p=(0, 1.2, 0), ut=(-4, 0, 0), R=(0.2, 0.15, -0.6, 0.6), aim=(0, -0.45, -0.9),
                  feet=air(0.55, 0.7), air=True), label="release"),
        # ...and drives it down with all his weight: the far end flips up, the slab with it
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.2, -0.75, -0.45, 0.85),
                  aim=(0, 0.45, -0.9), feet=squat(1.0)),
          ease="in", hitstop=0.16, hit=True, mark="Impact",
          fx=[FX("debris", anchor="front", dist=20, count=18, size=2.0, dur=1.4),
              FX("burst", anchor="front", dist=20, size=3.4, count=36, dur=1.0, color="second", motif="dust"),
              FX("pillar", anchor="front", dist=20, radius=6, height=40, dur=0.6, color="main"),
              FX("ring", anchor="front", dist=20, radius=12, width=2.0, dur=0.6, color="accent"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # he leans on the rod, shading his eyes to watch it go up
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(22, 0, 0), R=(0.3, -0.45, -0.4, 0.7),
                 aim=(0.05, 1, -0.1), one_hand=True, L=(0.05, 0.6, -0.75, 0.55), feet=stand(0.7)),
          ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=20, size=3.0, count=24, dur=1.6, color="second", motif="drop")]),
    ], notes="Sights the target down the rod, plants the fulcrum, hops and presses the lever down, watches it fly."),
    strike=strike("circle", knock="up", power=10, radius=12, centre=20),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=8, width=0.8, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== X: The Iron Hand
_HAUL_HI = S(lt=(10, 0, 0), lt_p=(0, -0.55, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(0.35, -0.3, -0.4, 0.65),
             aim=(0, 0.9, -0.4), one_hand=True, L=(-0.15, 0.9, -0.4, 1), lw=(0, 0, 0), feet=wide(1.0))
_HAUL_LO = S(lt=(20, 0, 0), lt_p=(0, -0.75, 0), ut=(14, 0, 0), head=(12, 0, 0), R=(0.35, -0.3, -0.35, 0.65),
             aim=(0, 0.9, -0.4), one_hand=True, L=(-0.25, -0.05, -0.6, 0.62), lw=(0, 0, 0), feet=wide(1.05))
X = Move(
    tap=Clip([
        # the rod becomes a crane jib, raised out over them; his left hand is the claw, fingers spread
        K(0.3, S(lt=(-6, 10, 0), lt_p=(0, -0.45, 0), ut=(-2, 6, 0), R=(0.3, 0.7, -0.65, 1), aim=(0, 0.75, -0.65),
                 one_hand=True, L=(-0.2, 0.35, -1, 0.92), lw=(-20, 0, 0), feet=wide(0.95)),
          ease="inout", label="gather", hold=0.3, tremble=1.0,
          fx=[FX("hero", shape="hand", species="claw", anchor="feet", dist=30, size=16, strike=0.6, dur=3.2,
                 color="main", color2="second"),
              FX("tether", anchor="tip", dist=30, width=1.0, dur=0.8, color="second")]),
        # the claw drops: the hand falls and snaps shut
        K(0.1, S(lt=(-16, 10, 0), lt_p=(0, -0.7, 0), ut=(-8, 6, 0), R=(0.3, 0.65, -0.7, 1), aim=(0, 0.7, -0.7),
                 one_hand=True, L=(-0.15, -0.35, -1, 0.9), lw=(30, 0, 0), feet=wide(1.0)),
          ease="in", hitstop=0.12, hit=True, mark="GrabStart", label="release",
          fx=[FX("burst", anchor="front", dist=30, size=2.6, count=26, dur=0.6, color="dark", motif="smoke"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # hauled up the chain, hand over fist, leaning back
        K(0.2, _HAUL_HI, ease="inout"),
        K(0.18, _HAUL_LO, ease="in", fx=[FX("tether", anchor="hand_l", dist=26, width=1.0, dur=0.4, color="second")]),
        K(0.2, _HAUL_HI, ease="inout"),
        K(0.18, _HAUL_LO, ease="in", hold=0.2, tremble=1.6,
          fx=[FX("tether", anchor="hand_l", dist=26, width=1.0, dur=0.6, color="second")]),
        # and lets go: arms flung open, the target drops 25 studs
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.4, -0.25, -0.4, 0.68),
                 aim=(0.05, 0.9, -0.45), one_hand=True, L=(-0.9, 0.25, -0.3, 1), lw=(0, 0, 0), feet=wide(1.0)),
          snap=0.15, mark="GrabEnd"),
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), head=(-8, 0, 0), R=(0.4, -0.2, -0.45, 0.7),
                 aim=(0.05, 0.85, -0.5), one_hand=True, L=(-0.85, 0.05, -0.35, 1), lw=(0, 0, 0), feet=wide(1.0)),
          ease="in", hitstop=0.14, hit=True, mark="Impact",
          fx=[FX("ring", anchor="front", dist=30, radius=12, width=2.4, dur=0.6, color="main"),
              FX("debris", anchor="front", dist=30, count=16, size=1.8, dur=1.2),
              FX("burst", anchor="front", dist=30, size=3.0, count=30, dur=0.8, color="second", motif="spark"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # the rod over his shoulder, free hand behind his back
        K(0.35, S(lt=(4, -6, 0), lt_p=(0, -0.25, 0), ut=(6, -4, 0), head=(6, 0, 0), R=(0.4, 0.35, 0.1, 0.5),
                  aim=(0.25, 0.55, 0.8), one_hand=True, L=BEHIND, feet=stand(0.65)), ease="inout", hold=0.5),
    ], notes="Rod raised as a crane jib, his left hand the claw: drop, grip, haul the chain twice, let it fall."),
    strike=strike("circle", knock="down", power=10, radius=8, centre=30),
    hold_fx=[FX("tether", anchor="tip", dist=30, width=0.8, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: Noli Turbare Circulos Meos
C = Move(
    tap=Clip([
        # down on one knee, the rod's tip set on the sand out to his right
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -1.2, 0), ut=(-8, 0, 0), head=(-8, 0, 0), R=(0.85, -0.45, -0.25, 0.95),
                  aim=(0.9, -0.42, -0.1), one_hand=True, L=(-0.25, -0.6, -0.5, 0.6), feet=kneel("L")), ease="inout"),
        # one slow turn on the knee: the circle is scored round him
        K(0.6, S(lt=(-16, 0, 0), lt_p=(0, -1.2, 0), ut=(-8, 0, 0), head=(-8, 0, 0), R=(0.85, -0.45, -0.25, 0.95),
                 aim=(0.9, -0.42, -0.1), one_hand=True, L=(-0.25, -0.6, -0.5, 0.6), feet=kneel("L")),
          spin=-360, ease="linear", label="gather", hold=0.15, tremble=0.8,
          fx=[FX("zone", anchor="feet", radius=20, runes=True, dur=3.0, color="main", delay=-0.5),
              FX("ring", anchor="feet", radius=20, width=1.2, dur=0.8, color="second", delay=-0.3),
              FX("burst", anchor="tip", size=1.6, count=18, dur=0.8, color="second", motif="glyph", delay=-0.4)]),
        # up, palm thrust out: DO NOT DISTURB MY CIRCLES
        K(0.18, S(lt=(-6, -20, 0), lt_p=(0, -0.45, 0), ut=(-2, -14, 0), head=(6, 0, 0), R=(0.45, -0.4, -0.3, 0.8),
                  aim=(0, 1, 0.05), one_hand=True, L=(-0.05, 0.3, -1, 1), lw=(-75, 0, 0), feet=lunge("L", 1.3)),
          snap=0.15, hold=0.35, tremble=1.0, label="release",
          fx=[FX("burst", anchor="hand_l", size=2.0, count=20, dur=0.6, color="main", motif="glyph"),
              FX("ring", anchor="feet", radius=20, width=1.6, dur=0.5, color="accent")]),
        # the compass needles: the rod stabbed down into the line, twice
        K(0.12, S(lt=(-22, 20, 0), lt_p=(0, -0.8, 0), ut=(-8, 10, 0), R=(0.2, -0.2, -0.95, 1), aim=(0, -0.85, -0.5),
                  one_hand=True, L=BEHIND, feet=lunge("R", 1.5)),
          ease="in", hitstop=0.1, hit=True,
          fx=[FX("spikes", anchor="feet", pattern="ring", length=20, count=10, height=9, dur=1.0, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.14, S(lt=(-6, 10, 0), lt_p=(0, -0.55, 0), ut=(-2, 6, 0), R=(0.3, 0.3, -0.75, 0.85), aim=(0, -0.2, -1),
                  one_hand=True, L=BEHIND, feet=lunge("R", 1.3))),
        K(0.1, S(lt=(-24, -16, 0), lt_p=(0, -0.85, 0), ut=(-8, -8, 0), R=(0.35, -0.25, -0.9, 1), aim=(0.2, -0.85, -0.45),
                 one_hand=True, L=BEHIND, feet=lunge("R", 1.55)),
          ease="in", hitstop=0.12, hit=True,
          fx=[FX("spikes", anchor="feet", pattern="ring", length=20, count=10, height=11, dur=1.0, color="second"),
              FX("burst", anchor="tip", size=2.0, count=20, dur=0.6, color="accent", motif="spark")]),
        # a wagging finger, rod tucked under his arm
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(4, 0, 6), R=(0.4, -0.45, -0.45, 0.8),
                 aim=(0.15, -0.8, -0.55), one_hand=True, L=(-0.15, 0.45, -0.85, 0.75), lw=(0, 0, 25), feet=stand(0.65))),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(4, 0, -6), R=(0.4, -0.45, -0.45, 0.8),
                  aim=(0.15, -0.8, -0.55), one_hand=True, L=(-0.05, 0.45, -0.85, 0.75), lw=(0, 0, -25), feet=stand(0.65))),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(4, 0, 6), R=(0.4, -0.45, -0.45, 0.8),
                  aim=(0.15, -0.8, -0.55), one_hand=True, L=(-0.15, 0.45, -0.85, 0.75), lw=(0, 0, 25), feet=stand(0.65)),
          hold=0.4, fx=[FX("burst", anchor="feet", size=3.0, count=20, dur=1.4, color="main", motif="glyph")]),
    ], notes="Draws the circle round himself on one knee, rises palm-out, stabs the line twice, wags a finger."),
    strike=strike("circle", knock="back", power=8, radius=20),
    hold_fx=[FX("zone", anchor="feet", radius=20, runes=True, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Mirrors of Syracuse
def _mirror(d):
    return [FX("summon", anchor="front", dist=d, count=1, size=6, dur=3.4, color="main"),
            FX("pillar", anchor="front", dist=d, radius=3, height=30, dur=0.6, color="accent"),
            FX("shake", intensity=0.25, dur=0.15)]


V = Move(
    tap=Clip([
        # he squints up at the sun, hand shading his eyes, rod leaning on him
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(24, 0, 0), R=(0.3, -0.45, -0.4, 0.7),
                 aim=(0.05, 1, -0.1), one_hand=True, L=(0.05, 0.6, -0.75, 0.55), feet=stand(0.65)),
          ease="inout", hold=0.25,
          fx=[FX("rays", anchor="feet", radius=24, count=8, height=150, dur=2.0, color="accent")]),
        # three stamps of the rod - right, left, centre - and a bronze mirror rises at each
        K(0.12, S(lt=(-12, -38, 0), lt_p=(0, -0.7, 0), ut=(-4, -12, 0), R=(0.4, -0.1, -0.6, 0.7), aim=(0.1, 1, 0.05),
                  feet=lunge("R", 1.2)), ease="in", hitstop=0.08, fx=_mirror(14)),
        K(0.2, S(lt=(-12, 38, 0), lt_p=(0, -0.7, 0), ut=(-4, 12, 0), R=(-0.1, -0.1, -0.7, 0.7), aim=(-0.1, 1, 0.05),
                 feet=lunge("L", 1.2)), ease="in", hitstop=0.08, fx=_mirror(18)),
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), R=(0.15, -0.15, -0.7, 0.72), aim=(0, 1, 0.05),
                 feet=wide(1.0)), ease="in", hitstop=0.1, fx=_mirror(10)),
        # the rod raised overhead like a mirror's frame, angled down at the focus
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.55, 0.85, -0.25, 0.92),
                  aim=(-1, 0.05, -0.15), feet=wide(0.95)), ease="inout", label="gather", hold=0.25, tremble=1.2,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.5, color="core")]),
        # the beams meet: he leans in, steering the hot spot
        K(0.14, S(lt=(-10, 12, 0), lt_p=(0, -0.55, 0), ut=(-4, 6, 0), R=(0.5, 0.55, -0.7, 1), aim=(-0.9, -0.3, -0.3),
                  feet=lunge("L", 1.3)), snap=0.12, hitstop=0.1, hit=True, label="release",
          fx=[FX("beam", anchor="hands", length=30, width=4.0, dur=0.8, color="core"),
              FX("zone", anchor="front", dist=30, radius=10, dur=3.0, color="accent"),
              FX("flash", intensity=0.25, dur=0.12, color="core")]),
        K(0.35, S(lt=(-12, -10, 0), lt_p=(0, -0.6, 0), ut=(-6, -6, 0), R=(0.55, 0.5, -0.7, 1), aim=(-0.85, -0.35, -0.4),
                  feet=lunge("L", 1.35)), ease="inout", hit=True, hold=0.15, tremble=1.6,
          fx=[FX("beam", anchor="hands", length=32, width=4.5, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=30, size=2.6, count=24, dur=1.0, color="accent", motif="ember")]),
        # the sails catch: a column of white-gold fire at the focus
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), R=(0.5, 0.45, -0.75, 1), aim=(-0.8, -0.45, -0.4),
                  feet=lunge("L", 1.45)), snap=0.15, hitstop=0.16, hit=True,
          fx=[FX("pillar", anchor="front", dist=30, radius=8, height=80, dur=0.9, color="core"),
              FX("burst", anchor="front", dist=30, size=4.0, count=40, dur=1.2, color="accent", motif="ember"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he leans on the rod and watches the smoke rise
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(0.3, -0.45, -0.4, 0.7),
                  aim=(0.05, 1, -0.1), one_hand=True, L=BEHIND, feet=stand(0.65)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=20, dur=1.6, color="dark", motif="smoke")]),
    ], notes="Shades his eyes at the sun, raises three mirrors with three stamps, angles the light, steers it, the sails catch."),
    strike=strike("circle", knock="none", power=6, radius=10, centre=30),
    hold_fx=[FX("beam", anchor="hands", length=30, width=3.5, dur=0.4, loop=True, color="core"),
             FX("zone", anchor="front", dist=30, radius=8, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== F: Move the Earth
F = Move(
    tap=Clip([
        # on one knee, scribbling the diagram in the sand: three quick strokes of the rod
        K(0.3, S(lt=(-26, 0, 0), lt_p=(0, -1.2, 0), ut=(-12, 0, 0), head=(-10, 0, 0), R=(0.3, -0.6, -0.6, 0.9),
                 aim=(-0.3, -0.42, -0.86), one_hand=True, L=(-0.2, -0.55, -0.5, 0.6), feet=kneel("R")), ease="inout",
          fx=[FX("darken", intensity=0.5, dur=7.0),
              FX("field", anchor="front", dist=20, radius=60, dur=6.0, color="second")]),
        K(0.14, S(lt=(-26, 10, 0), lt_p=(0, -1.2, 0), ut=(-12, 6, 0), head=(-10, 0, 0), R=(-0.1, -0.6, -0.75, 0.95),
                  aim=(0.4, -0.42, -0.8), one_hand=True, L=(-0.2, -0.55, -0.5, 0.6), feet=kneel("R")),
          fx=[FX("burst", anchor="tip", size=1.4, count=14, dur=0.6, color="second", motif="glyph")]),
        K(0.14, S(lt=(-26, -6, 0), lt_p=(0, -1.2, 0), ut=(-12, -4, 0), head=(-10, 0, 0), R=(0.5, -0.55, -0.6, 0.95),
                  aim=(-0.1, -0.43, -0.9), one_hand=True, L=(-0.2, -0.55, -0.5, 0.6), feet=kneel("R")),
          fx=[FX("burst", anchor="tip", size=1.4, count=14, dur=0.6, color="second", motif="glyph")]),
        K(0.14, S(lt=(-26, 4, 0), lt_p=(0, -1.2, 0), ut=(-12, 2, 0), head=(-10, 0, 0), R=(0.15, -0.65, -0.7, 0.95),
                  aim=(0.0, -0.43, -0.9), one_hand=True, L=(-0.2, -0.55, -0.5, 0.6), feet=kneel("R")),
          fx=[FX("cracks", anchor="front", dist=20, radius=40, dur=2.0, color="main")]),
        # "give me a place to stand": up, feet set wide, rod planted, a finger raised to heaven
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.55, 0), ut=(8, 0, 0), head=(12, 0, 0), R=(0.4, -0.3, -0.45, 0.75),
                  aim=(0.05, 1, -0.05), one_hand=True, L=(-0.25, 1, -0.15, 1), feet=wide(1.1)),
          ease="inout", label="gather", hold=0.5, tremble=1.0,
          fx=[FX("hero", shape="blade", species="lever", anchor="feet", dist=20, size=60, strike=1.6, dur=4.2,
                 color="main", color2="accent"),
              FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.0, color="accent")]),
        # up to the end of the great lever, rod raised in both hands
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 3.4, 0), ut=(10, 0, 0), head=(8, 0, 0), R=(0.2, 1, -0.1, 0.95),
                 aim=(0, 0.6, -0.8), feet=air(0.5, 0.6), air=True), ease="out", label="release",
          mark=["VFX_Rise", "SuperArmorStart"], hold=0.2, tremble=1.2,
          fx=[FX("lift", anchor="front", dist=20, radius=30, count=34, dur=1.4, color="second")]),
        # he hauls it down with all his weight: the far half of the field heaves up
        K(0.18, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.2, -0.6, -0.5, 0.85),
                  aim=(0, -0.3, -1), feet=squat(1.05)),
          ease="in", hitstop=0.25, hit=True, mark="Land",
          fx=[FX("debris", anchor="front", dist=30, count=26, size=2.4, dur=1.8),
              FX("burst", anchor="front", dist=30, size=6.0, count=46, dur=1.4, color="second", motif="dust"),
              FX("spikes", anchor="front", pattern="line", length=60, count=10, height=12, dur=1.2, color="main"),
              FX("shake", intensity=0.9, dur=0.6)]),
        # straining on it while the high side tilts further
        K(0.2, S(lt=(-34, 0, 0), lt_p=(0, -1.05, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.2, -0.7, -0.4, 0.8),
                 aim=(0, -0.4, -1), feet=squat(1.05)), hold=0.5, tremble=2.2,
          fx=[FX("burst", anchor="front", dist=36, size=4.0, count=30, dur=1.2, color="accent", motif="rock")]),
        # he lets go and stamps: both halves slam down in the quake
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, 0.8, 0), ut=(6, 0, 0), R=(0.6, 0.5, -0.3, 0.9), aim=(0.3, 1, 0.0),
                  one_hand=True, L=(-0.6, 0.5, -0.3, 0.9), feet=air(0.6, 0.6), air=True), ease="out"),
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), R=(0.6, -0.2, -0.5, 0.9), aim=(0.1, 1, 0.0),
                  one_hand=True, L=(-0.6, -0.2, -0.5, 0.9), feet=wide(1.2)),
          ease="in", hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("ring", anchor="front", dist=20, radius=60, width=6.0, count=3, dur=1.1, color="main"),
              FX("cracks", anchor="front", dist=20, radius=60, dur=2.4, color="accent"),
              FX("burst", anchor="front", dist=20, size=8.0, count=50, dur=1.2, color="core", motif="dust"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # he brushes the sand off his hands and leans on the rod
        K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.3, -0.45, -0.45, 0.72),
                 aim=(0.05, 1, -0.1), one_hand=True, L=(0.3, -0.25, -0.7, 0.6), feet=stand(0.7)), ease="inout",
          mark="SuperArmorEnd"),
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.3, -0.45, -0.45, 0.72),
                  aim=(0.05, 1, -0.1), one_hand=True, L=(-0.2, -0.35, -0.7, 0.6), feet=stand(0.7))),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.3, -0.45, -0.4, 0.7),
                 aim=(0.05, 1, -0.1), one_hand=True, L=BEHIND, feet=stand(0.65)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=30, dur=2.0, color="second", motif="dust")]),
    ], notes="Scribbles the diagram, 'give me a place to stand', leaps to the lever, hauls it down, holds it, the quake."),
    strike=strike("circle", knock="up", power=20, at="VFX_Ultimate", radius=60, centre=20),
    motion=hop("VFX_Rise", 4, 0.6),
    hold_fx=[FX("field", anchor="front", dist=20, radius=40, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hand_l", size=2.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== Awakening: The Sphere and the Cylinder
_SEAT = dict(lt_p=(0, -2.0, 0), legs=CROSS_LEGGED, feet=stand(0.5))
AWAKEN = Clip([
    # cross-legged in the sand, drawing circles with the rod's tip, absorbed
    K(0.6, S(lt=(-14, 0, 0), ut=(-12, 0, 0), head=(-18, 0, 0), R=(0.3, -0.6, -0.65, 0.9), aim=(0.3, -0.32, -0.9),
             one_hand=True, L=(-0.35, -0.6, -0.4, 0.55), **_SEAT), ease="inout", hold=0.5,
      fx=[FX("darken", intensity=0.4, dur=8.0),
          FX("ring", anchor="front", dist=3, radius=4, width=0.5, dur=2.4, color="second")]),
    K(0.4, S(lt=(-14, 6, 0), ut=(-12, 4, 0), head=(-18, 0, 0), R=(-0.05, -0.6, -0.75, 0.92), aim=(-0.1, -0.33, -0.94),
             one_hand=True, L=(-0.35, -0.6, -0.4, 0.55), **_SEAT), ease="inout"),
    K(0.4, S(lt=(-14, -4, 0), ut=(-12, -2, 0), head=(-18, 0, 0), R=(0.45, -0.55, -0.6, 0.9), aim=(0.55, -0.32, -0.77),
             one_hand=True, L=(-0.35, -0.6, -0.4, 0.55), **_SEAT), ease="inout",
      fx=[FX("ring", anchor="front", dist=3, radius=6, width=0.5, dur=2.0, color="second")]),
    K(0.4, S(lt=(-14, 0, 0), ut=(-12, 0, 0), head=(-18, 0, 0), R=(0.3, -0.6, -0.65, 0.9), aim=(0.3, -0.32, -0.9),
             one_hand=True, L=(-0.35, -0.6, -0.4, 0.55), **_SEAT), ease="inout", hold=0.4, tremble=0.5,
      fx=[FX("charge", anchor="root", size=3.0, dur=1.0, color="main")]),
    # EUREKA: he leaps straight up out of the sand, both arms flung to the sky
    K(0.3, S(lt=(10, 0, 0), lt_p=(0, 2.6, 0), ut=(12, 0, 0), head=(18, 0, 0), R=(0.35, 1, -0.05, 1), aim=(0.2, 1, 0.0),
             one_hand=True, L=(-0.35, 1, -0.05, 1), feet=air(0.5, 0.3), legs=STAR_AIR, air=True),
      ease="out", mark=["ModelSwap", "VFX_Awaken"], hold=0.5, tremble=1.2,
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="orb", species="sun", anchor="feet", dist=0, size=18, strike=0.3, dur=5.0,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=9, height=140, dur=1.2, color="second"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="star"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="accent"),
          FX("shake", intensity=1.0, dur=0.7)]),
    # lands, and turns the rod round in the air: one great rainbow circle
    K(0.35, S(lt=(-10, 0, 0), lt_p=(0, -0.7, 0), ut=(-4, 0, 0), R=(0.6, 0.6, -0.5, 1), aim=(0.6, 0.6, -0.5),
              one_hand=True, L=BEHIND, feet=lunge("L", 1.2)), ease="in", mark="Land", hitstop=0.1,
      fx=[FX("ring", anchor="feet", radius=20, width=2.0, dur=0.8, color="main"),
          FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="main")]),
    K(0.22, S(lt=(-4, 10, 0), lt_p=(0, -0.55, 0), ut=(0, 6, 0), R=(-0.3, 0.9, -0.4, 1), aim=(-0.3, 0.9, -0.4),
              one_hand=True, L=BEHIND, feet=lunge("L", 1.15)), ease="linear",
      fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=80, spin=1, width=1.8, dur=0.9, color="second",
             particles=True)]),
    K(0.22, S(lt=(-4, 16, 0), lt_p=(0, -0.6, 0), ut=(0, 10, 0), R=(-0.8, 0.1, -0.6, 1), aim=(-0.8, 0.1, -0.6),
              one_hand=True, L=BEHIND, feet=lunge("L", 1.15)), ease="linear"),
    K(0.22, S(lt=(-8, 4, 0), lt_p=(0, -0.65, 0), ut=(-2, 2, 0), R=(-0.1, -0.55, -0.85, 1), aim=(-0.1, -0.55, -0.85),
              one_hand=True, L=BEHIND, feet=lunge("L", 1.15)), ease="linear"),
    K(0.22, S(lt=(-6, -10, 0), lt_p=(0, -0.6, 0), ut=(0, -6, 0), R=(0.8, 0.0, -0.6, 1), aim=(0.8, 0.0, -0.6),
              one_hand=True, L=BEHIND, feet=lunge("L", 1.15)), ease="linear"),
    # the rod planted, chin up, hand behind his back: solved
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.3, -0.45, -0.4, 0.7),
             aim=(0.05, 1, -0.1), one_hand=True, L=BEHIND, feet=stand(0.65)), ease="inout", hold=1.0,
      fx=[FX("burst", anchor="root", size=3.0, count=26, dur=1.8, color="second", motif="drop")]),
], notes="Cross-legged drawing circles in the sand - EUREKA - leaps up with arms flung high, draws a rainbow circle.")

KIT = Kit("Archimedes", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="A scholar who fences: free hand behind his back, the rod a pointer, compass, lever and crane.")
