"""Galileo (Historical, the astrolabe staff in the right hand): And Yet It Moves.

  M1   four strikes: a pivot jab that slings a pebble into orbit, a spinning low jab, a hopping downward jab, then
       the flat sweep from behind the shoulder that fires every orbiting pebble.
  Z    Starry Messenger: stirs the four moons round over his head one-handed, sights down the staff like a
       telescope, slings the front moon in an overhead whip, shades his eyes to watch it, spins and catches it.
  X    Pendulum of Pisa: two fingers on his pulse, the staff held out as a gallows arm, and his whole body sways
       with the hanging moon: three equal tick-tock swings, the third dropped low; back to the pulse.
  C    Inclined Plane: draws the ramp with the staff tip (ticks at 1, 4, 9, 16), curls into a ball at the top, three
       accelerating forward rolls, unfurls into a ramming thrust and skids to a stop leaning back.
  V    Projecting the Sun: kneels and aims the telescope at the sky, swings the image down onto the ground, five
       sunspots popped by five jerks of the scope, then plants it and shades his eyes from the disc.
  F    Jupiter Descends: kneels at the planted telescope, the planet appears; he lifts the sky on the staff, conducts
       the moons round with a ground spin and an air spin, leaps and drives the staff into the earth as Jupiter lands.
  Awaken  The Sun at the Center: kneels under the verdict, presses the ground twice (and yet it moves), the sun
       ignites between his hands, he rises turning with the planets, flings the robe of stars open, lands ready.
"""
from powers_v4_lib import *  # noqa: F401,F403
import numpy as _np
import powers_v4_lib as _V
from core_lib import euler as _euler


def _pitched(spec, deg):
    """The same pose turned `deg` about the body's X axis. Somersaults are written as 90-degree steps of this
    instead of K(flip=...): a library flip leaves every later pose of the clip solved as airborne, tucked and
    unchecked against the floor (its pitch offset stays at -360*n)."""
    Rm = _euler((deg, 0, 0))
    out = dict(spec)
    lt = spec.get("lt", (0, 0, 0))
    out["lt"] = (lt[0] + deg, lt[1], lt[2])
    for k in ("R", "L", "aim"):
        v = spec.get(k)
        if v:
            w = Rm @ _np.array(v[:3], float)
            out[k] = (float(w[0]), float(w[1]), float(w[2])) + tuple(v[3:])
    return out


# ---- recurring stances ------------------------------------------------------------------------------------------
SCOPE = S(lt=(-16, 0, 0), lt_p=(0, -0.65, 0), ut=(-4, 0, 0), head=(-6, 0, 0),
          R=(-0.15, 0.45, -0.45, 0.42), aim=(0, 0.12, -1),             # right hand at the eye, staff = telescope
          feet=lunge("L", 1.25))
HIP_L = (-0.35, -0.85, 0.2, 0.55)                                     # left hand on the hip
BROW_L = (0.35, 0.6, -0.45, 0.45)                                     # left hand shading the eyes

# =========================================================================================== M1: astrolabe staff
M1 = [
    # 1. a fencer's thrust: staff cocked one-handed at the ear, sighted past the left hand, driven out as the free
    #    arm flings back; the pebble jumps into orbit
    Clip([
        K(0.14, S(lt=(6, -26, 0), lt_p=(0, -0.4, 0), ut=(4, -24, 0), head=(0, 24, 0), R=(0.45, 0.5, 0.35, 0.55),
                  aim=(-0.05, -0.15, -1), one_hand=True, L=(-0.1, 0.15, -1, 0.95), feet=lunge("R", 0.8))),
        K(0.08, S(lt=(-20, 34, 0), lt_p=(0, -0.7, 0), ut=(-6, 30, 0), head=(6, -30, 0), R=(0.1, 0.1, -1, 1),
                  aim=(0, 0.05, -1), one_hand=True, L=(-0.45, -0.25, 0.85, 0.95), feet=lunge("R", 1.5)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="tip", size=1.0, count=8, dur=0.35, color="main", motif="shard"),
              FX("ring", anchor="root", radius=3, width=0.5, dur=0.6, air=True, color="second")]),
        K(0.16, S(lt=(-14, 30, 0), lt_p=(0, -0.6, 0), ut=(-2, 24, 0), head=(4, -24, 0), R=(0.1, 0, -0.95, 0.92),
                  aim=(0, 0.15, -1), one_hand=True, L=(-0.5, -0.35, 0.75, 0.9), feet=lunge("R", 1.4)), hold=0.08),
    ], notes="A one-handed fencer's thrust; a pebble is flung into a tight orbit."),
    # 2. a full turn to the left that ends in a low jab at the shins
    Clip([
        K(0.1, S(lt=(-4, 30, 0), lt_p=(0, -0.5, 0), ut=(0, 12, 0), R=(-0.3, -0.3, -0.6, 0.7), aim=(-0.6, -0.2, -0.6),
                 feet=wide(0.9))),
        K(0.26, S(lt=(-28, -12, 0), lt_p=(0, -0.95, 0), ut=(-10, -8, 0), head=(10, 0, 0), R=(0.1, -0.45, -0.9, 1),
                  aim=(0.05, -0.5, -1), feet=lunge("R", 1.5)), spin=360, hit=(-0.06, 0.08), hitstop=0.06,
          mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=300, tilt=-10, spin=1, width=1.0, dur=0.3, color="second",
                 delay=-0.22),
              FX("burst", anchor="tip", size=0.9, count=8, dur=0.35, color="main", motif="shard"),
              FX("ring", anchor="root", radius=3.5, width=0.5, dur=0.6, air=True, color="second")]),
        K(0.16, S(lt=(-18, -8, 0), lt_p=(0, -0.8, 0), ut=(-6, -4, 0), R=(0.1, -0.35, -0.85, 0.9),
                  aim=(0.05, -0.35, -1), feet=lunge("R", 1.4)), hold=0.06),
    ], notes="Spins a full turn to his left and stabs low at the shins."),
    # 3. a hop: from above, the staff speared down at the target's feet
    Clip([
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), R=(0.25, 0.1, -0.5, 0.6), aim=(0, 1, -0.2),
                  feet=squat(0.9))),
        K(0.14, S(lt=(-8, 0, 0), lt_p=(0, 1.4, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.15, 0.8, -0.45, 0.9),
                  aim=(0, -0.6, -0.8), feet=air(0.5, 0.6), air=True)),
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.75, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.1, -0.3, -0.9, 1),
                 aim=(0, -0.8, -0.6), feet=wide(0.9, 0.2)), ease="in", snap=0.15, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="front", dist=4, size=1.2, count=10, dur=0.4, color="main", motif="shard"),
              FX("ring", anchor="front", dist=4, radius=4, width=0.6, dur=0.4, color="accent"),
              FX("ring", anchor="root", radius=4, width=0.5, dur=0.6, air=True, color="second")]),
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), R=(0.1, -0.2, -0.85, 0.9), aim=(0, -0.6, -0.8),
                  feet=wide(0.85, 0.2)), hold=0.06),
    ], notes="Hops and spears the staff down at the target's feet."),
    # 4. the sweep: wound far back over the right shoulder, ripped flat across; every pebble flies 15 studs
    Clip([
        K(0.18, S(lt=(6, -55, 0), lt_p=(0, -0.55, 0), ut=(4, -30, 0), head=(0, 20, 0), R=(0.7, 0.3, 0.6, 0.85),
                  aim=(0.6, 0.25, 0.8), feet=wide(1.0)), hold=0.06, tremble=1.2,
          fx=[FX("ring", anchor="root", radius=4.5, width=0.6, dur=0.5, air=True, color="second")]),
        K(0.06, S(lt=(0, -10, 0), lt_p=(0, -0.5, 0), ut=(0, -5, 0), R=(0.7, 0.05, -0.6, 0.95), aim=(0.8, 0.05, -0.5),
                  feet=wide(1.0)), ease="linear"),
        K(0.08, S(lt=(-10, 45, 0), lt_p=(0, -0.78, 0), ut=(-6, 30, 0), R=(-0.7, 0, -0.7, 1), aim=(-0.8, 0.05, -0.6),
                  feet=wide(1.1)), snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=15, arc=200, tilt=6, spin=1, width=1.8, dur=0.3, color="main",
                 particles=True),
              FX("cone", anchor="front", length=15, angle=55, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=8, size=1.8, count=18, dur=0.6, color="main", motif="shard"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.22, S(lt=(-8, 38, 0), lt_p=(0, -0.7, 0), ut=(-4, 26, 0), R=(-0.75, -0.2, -0.5, 0.95),
                  aim=(-0.8, -0.15, -0.5), feet=wide(1.05)), hold=0.22),
    ], notes="Wound back over the shoulder, the flat sweep that fires every orbiting pebble 15 studs."),
]

# =========================================================================================== Z: Starry Messenger
_ORBIT = dict(lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(14, 0, 0), one_hand=True, L=(-0.95, 0.1, -0.1, 0.9),
              feet=wide(0.8))
Z = Move(
    tap=Clip([
        # the staff raised one-handed overhead: the four moons appear on their tilted orbit
        K(0.3, S(lt=(6, 0, 0), R=(0.15, 1, 0, 1), aim=(1, 0.1, 0), **_ORBIT), ease="inout",
          fx=[FX("ring", anchor="root", radius=6, width=0.7, dur=1.6, air=True, color="second"),
              FX("burst", anchor="tip", size=1.4, count=12, dur=0.8, color="main", motif="note")]),
        # stirring the orbit: the tip goes round over his head, the body turning under it
        K(0.13, S(lt=(6, 20, 0), R=(0.1, 1, -0.1, 1), aim=(0, 0.1, -1), **_ORBIT), ease="linear"),
        K(0.13, S(lt=(6, 40, 0), R=(0, 1, 0, 1), aim=(-1, 0.1, 0), **_ORBIT), ease="linear",
          fx=[FX("burst", anchor="tip", size=1.0, count=6, dur=0.4, color="accent", motif="shard")]),
        K(0.13, S(lt=(6, 20, 0), R=(0.1, 1, 0.1, 1), aim=(0, 0.1, 1), **_ORBIT), ease="linear"),
        K(0.13, S(lt=(6, 0, 0), R=(0.15, 1, 0, 1), aim=(1, 0.1, 0), **_ORBIT), ease="linear",
          fx=[FX("burst", anchor="tip", size=1.0, count=6, dur=0.4, color="main", motif="shard")]),
        # sighting down the staff like a telescope: the front moon locks on
        K(0.24, SCOPE, ease="inout", label="gather", hold=0.35, tremble=1.2,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.6, color="main"),
              FX("ring", anchor="tip", radius=2.5, width=0.4, dur=0.6, air=True, color="accent")]),
        # cocked back over the shoulder...
        K(0.14, S(lt=(16, -14, 0), lt_p=(0, -0.5, 0), ut=(12, -10, 0), head=(-10, 10, 0), R=(0.3, 0.9, 0.3, 0.85),
                  aim=(0.2, 0.35, 1), feet=lunge("L", 1.3)), label="release"),
        # ...and whipped over the top: the moon streaks away
        K(0.08, S(lt=(-32, 6, 0), lt_p=(0, -0.85, 0), ut=(-14, 4, 0), head=(20, 0, 0), R=(0.15, 0.2, -1, 1),
                  aim=(0, -0.3, -1), feet=lunge("L", 1.65)), snap=0.22, hitstop=0.14, hit=True, mark="Release",
          fx=[FX("projectile", anchor="tip", size=4.2, range=80, speed=120, trail=True, impact=True, color="main"),
              FX("burst", anchor="tip", size=2.2, count=20, dur=0.5, color="accent", motif="note"),
              FX("flash", intensity=0.25, dur=0.1, color="core"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # up on the toes, staff pointing after it, a hand shading his eyes
        K(0.28, S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.2, 0.2, -1, 0.95),
                  aim=(0, 0.25, -1), one_hand=True, L=BROW_L, feet=tiptoe(0.6)), hold=0.35),
        # it comes back: a full turn and the moon is caught on the raised tip
        K(0.32, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(4, 0, 0), R=(0.3, 1, 0.05, 0.95), aim=(0.05, 1, 0.1),
                  one_hand=True, L=(-0.9, 0.15, -0.2, 0.9), feet=wide(0.85)), spin=360,
          fx=[FX("burst", anchor="tip", size=2.0, count=16, dur=0.6, color="main", motif="shard"),
              FX("ring", anchor="tip", radius=3, width=0.5, dur=0.8, air=True, color="second")]),
        K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.45, 0.3, -0.25, 0.75),
                  aim=(0.05, 1, 0.05), one_hand=True, L=HIP_L, feet=stand(0.7)), ease="inout", hold=0.4,
          fx=[FX("ring", anchor="root", radius=6, width=0.6, dur=1.0, air=True, color="second")]),
    ], notes="Stirs the four moons overhead, sights down the staff, whips the moon out, watches, spins and catches it."),
    strike=strike("line", knock="back", power=8, reach=55, width=6),
    hold_fx=[FX("ring", anchor="root", radius=5, width=0.6, dur=0.4, loop=True, air=True, color="second"),
             FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Pendulum of Pisa
_SWING_R = S(lt=(-6, -24, -14), lt_p=(0.55, -0.6, 0), ut=(-2, -14, -6), R=(0.65, 0.25, -0.7, 0.95),
             aim=(0.75, 0.3, -0.6), feet=wide(1.05))
_SWING_L = S(lt=(-6, 24, 14), lt_p=(-0.55, -0.6, 0), ut=(-2, 14, 6), R=(-0.4, 0.3, -0.85, 0.95),
             aim=(-0.75, 0.3, -0.6), feet=wide(1.05))
X = Move(
    tap=Clip([
        # two fingers on his pulse, the staff upright in the other hand: counting
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), head=(-6, 0, 10), R=(0.35, -0.6, -0.2, 0.7), aim=(0, 1, 0.05),
                  one_hand=True, L=(0.4, 0.5, -0.35, 0.35), feet=stand(0.65)), ease="inout", hold=0.35,
          fx=[FX("charge", anchor="hand_l", size=1.4, dur=0.6, color="second")]),
        # the staff held out high as a gallows arm: Ganymede hangs from its tip on a thread
        K(0.25, S(lt=(-4, 0, 0), lt_p=(0, -0.55, 0), ut=(4, 0, 0), R=(0.1, 0.35, -0.9, 0.95), aim=(0, 0.55, -0.85),
                  feet=wide(1.0)), label="gather", hold=0.3, tremble=1.0,
          fx=[FX("tether", anchor="hands", dist=11, width=0.8, dur=0.8, color="main"),
              FX("charge", anchor="tip", size=3.0, dur=0.6, color="second")]),
        # tick: the whole body sways right with the swing
        K(0.34, _SWING_R, ease="inout", hit=(-0.17, 0.05), hitstop=0.12, label="release",
          fx=[FX("slash", anchor="root", radius=11, arc=160, tilt=28, spin=-1, width=2.0, dur=0.4, color="second",
                 particles=True, delay=-0.25),
              FX("burst", anchor="tip", size=1.8, count=14, dur=0.5, color="accent", motif="spark"),
              FX("ring", anchor="tip", radius=4, width=0.6, dur=0.5, air=True, color="main")]),
        # tock: back to the left, exactly as long
        K(0.34, _SWING_L, ease="inout", hit=(-0.17, 0.05), hitstop=0.12,
          fx=[FX("slash", anchor="root", radius=11, arc=160, tilt=28, spin=1, width=2.0, dur=0.4, color="second",
                 particles=True, delay=-0.25),
              FX("burst", anchor="tip", size=1.8, count=14, dur=0.5, color="accent", motif="spark"),
              FX("ring", anchor="tip", radius=4, width=0.6, dur=0.5, air=True, color="main")]),
        # the third swing, dropped low and heavy: it knocks down
        K(0.34, S(lt=(-18, -30, -16), lt_p=(0.6, -1.0, 0), ut=(-8, -16, -6), R=(0.65, -0.1, -0.75, 1),
                  aim=(0.7, -0.15, -0.7), feet=wide(1.15)), ease="inout", hit=(-0.17, 0.08), hitstop=0.18,
          fx=[FX("slash", anchor="root", radius=12, arc=180, tilt=18, spin=-1, width=2.8, dur=0.45, color="second",
                 particles=True, delay=-0.25),
              FX("burst", anchor="front", dist=9, size=3.0, count=26, dur=0.8, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=9, radius=11, width=1.6, dur=0.6, color="main"),
              FX("cracks", anchor="front", dist=9, radius=9, dur=1.4, color="main"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # the moon swings up into his hand; staff upright again and two fingers back on the pulse
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-8, 0, 10), R=(0.35, -0.55, -0.25, 0.72),
                 aim=(0, 1, 0.05), one_hand=True, L=(0.4, 0.5, -0.35, 0.35), feet=stand(0.7)), ease="inout",
          hold=0.5, fx=[FX("ring", anchor="feet", radius=11, width=0.8, dur=1.0, color="second")]),
    ], notes="Pulse, the staff as a gallows arm, three equal body-swaying pendulum swings, back to the pulse."),
    strike=strike("cone", knock="down", power=9, reach=22, angle=120),
    hold_fx=[FX("tether", anchor="hands", dist=14, width=0.7, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Inclined Plane
_BALL = dict(lt=(-50, 0, 0), ut=(-24, 0, 0), head=(-20, 0, 0), R=(-0.05, -0.3, -0.6, 0.45), aim=(0, 1, 0.1),
             L=(0.15, -0.3, -0.6, 0.45), legs=TUCK, air=True)
TAP_C = Clip([
        # the staff tip set to the ground at his feet...
        K(0.28, S(lt=(-20, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), R=(0.2, -0.35, -0.7, 0.8), aim=(0, -0.85, -0.5),
                  feet=lunge("L", 1.1)), ease="inout"),
        # ...and drawn out along the ground as far as it reaches: the ramp lays itself out, ticks at 1, 4, 9, 16
        K(0.4, S(lt=(-34, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.1, -0.15, -1, 1),
                 aim=(0, -0.3, -1), feet=lunge("L", 1.7)), ease="linear",
          fx=[FX("beam", anchor="tip", length=45, width=3.5, dur=1.4, color="main", impact=False),
              FX("burst", anchor="front", dist=1, size=0.8, count=6, dur=0.5, color="second", motif="star"),
              FX("burst", anchor="front", dist=4, size=0.9, count=6, dur=0.5, color="second", motif="star", delay=0.1),
              FX("burst", anchor="front", dist=9, size=1.0, count=6, dur=0.5, color="second", motif="star",
                 delay=0.2),
              FX("burst", anchor="front", dist=16, size=1.2, count=8, dur=0.5, color="second", motif="star",
                 delay=0.3)]),
        # at the top he curls into a ball round the staff: slow for a moment
        K(0.25, S(lt=(-40, 0, 0), lt_p=(0, -1.0, 0), ut=(-25, 0, 0), head=(-18, 0, 0), R=(-0.05, -0.3, -0.6, 0.45),
                  aim=(0, 1, 0.1), feet=squat(0.8)), label="gather", hold=0.3, tremble=1.6,
          fx=[FX("shield", anchor="root", radius=3.5, dur=0.6, color="main"),
              FX("charge", anchor="root", size=3.0, dur=0.5, color="second")]),
        # he tips over the edge as a sphere of starlight
        K(0.2, S(lt_p=(0, 1.6, 0), **_BALL), mark="VFX_Dash", label="release",
          fx=[FX("aura", anchor="root", size=2.0, dur=1.4, color="main"),
              FX("trail", anchor="root", dur=1.2, width=3.5, afterimages=6, color="main")]),
        # three forward rolls, each faster than the last
        *[K(d / 4, _pitched(S(lt_p=(0, 1.6 + 0.05 * i, 0), **_BALL), -90 * (4 * i + j + 1)), ease="linear",
            hit=(-d * 0.45, 0.0) if j == 3 else None,
            fx=[FX("ring", anchor="feet", radius=5 + i, width=0.8 + 0.2 * i, dur=0.4, color="second",
                   delay=-d * 0.4)] if j == 3 else None)
          for i, d in enumerate((0.42, 0.3, 0.22)) for j in range(4)],
        # unfurls at full speed into a ramming thrust (the -1080 keeps the body's angle continuous after the rolls)
        K(0.08, _pitched(S(lt=(-20, 0, 0), lt_p=(0, 0.9, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.1, -0.05, -1, 0.9),
                           aim=(0, 0.05, -1), feet=air(0.6, 0.2), air=True), -1080)),
        K(0.08, _pitched(S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.1, -0.05, -1, 1),
                           aim=(0, 0.05, -1), feet=lunge("L", 1.75)), -1080), ease="in", hitstop=0.18, hit=True,
          mark="Impact",
          fx=[FX("burst", anchor="front", dist=4, size=3.2, count=30, dur=0.8, color="second", motif="star"),
              FX("ring", anchor="front", dist=4, radius=10, width=1.6, dur=0.5, air=True, color="main"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # skids to a stop leaning back, staff across the body
        K(0.3, _pitched(S(lt=(10, 0, 0), lt_p=(0, -0.75, 0), ut=(6, 0, 0), R=(0.6, -0.1, -0.5, 0.75),
                          aim=(-1, 0.15, -0.1), feet=wide(1.1, 0.4)), -1080), ease="out", hold=0.45,
          fx=[FX("debris", anchor="feet", count=12, size=1.4, dur=1.0),
              FX("burst", anchor="root", size=2.6, count=20, dur=1.6, color="second", motif="spark")]),
        # the settle to rest, written out so the body's angle stays continuous (-1080 = upright)
        K(0.38, _pitched(REST, -1080), ease="inout"),
], end_rest=False, notes="Draws the ramp with the tip, curls up, three accelerating forward rolls, a ramming thrust, a skid.")
_REL_C = _V._auto_release(TAP_C)
_REL_C.end_rest = False
C = Move(
    tap=TAP_C, release=_REL_C,
    strike=strike("line", knock="back", power=12, reach=45, width=8),
    motion=dash("VFX_Dash", "Impact", 45),
    hold_fx=[FX("beam", anchor="tip", length=30, width=2.5, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=3.5, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Projecting the Sun
_PROJ = dict(R=(0.0, 0.3, -0.45, 0.5), feet=lunge("L", 1.3))


def _spot(lt, lt_p, aim, dist, side):
    return K(0.12, S(lt=lt, lt_p=lt_p, ut=(-4, lt[1] * 0.5, 0), aim=aim, **_PROJ), snap=0.12, hitstop=0.06, hit=True,
             fx=[FX("burst", anchor="front", dist=dist, size=2.4, count=16, dur=0.6, color="dark", motif="smoke"),
                 FX("burst", anchor="front", dist=dist, size=1.4, count=10, dur=0.4, color="main", motif="spark"),
                 FX("ring", anchor="front", dist=dist, radius=4 + side, width=0.8, dur=0.4, color="accent")])


V = Move(
    tap=Clip([
        # down on one knee, the telescope at his eye and aimed at the sky: a lens glint
        K(0.4, S(lt=(16, 0, 0), lt_p=(0, -1.2, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(-0.2, 0.5, -0.4, 0.35),
                 aim=(0, 0.8, -0.6), feet=kneel("R")), ease="inout",
          fx=[FX("burst", anchor="tip", size=1.2, count=8, dur=0.4, color="core", motif="spark"),
              FX("charge", anchor="tip", size=2.4, dur=1.0, color="main")]),
        # holding the sun in the lens: the disc's outline glows on the ground
        K(0.2, S(lt=(20, -6, 0), lt_p=(0, -1.25, 0), ut=(14, -4, 0), head=(16, 0, 0), R=(-0.2, 0.5, -0.4, 0.35),
                 aim=(0.05, 0.85, -0.5), feet=kneel("R")), label="gather", hold=0.6, tremble=1.0,
          fx=[FX("rays", anchor="front", dist=30, radius=22, count=8, height=160, dur=1.8, color="main"),
              FX("ring", anchor="front", dist=30, radius=15, width=0.8, dur=1.0, color="accent")]),
        # up into a lunge, the image swung down onto the ground: the disc blooms
        K(0.18, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(8, 0, 0), aim=(0, -0.45, -0.9), **_PROJ),
          snap=0.15, hitstop=0.14, hit=True, label="release",
          fx=[FX("hero", shape="orb", species="sun", anchor="front", dist=30, size=30, strike=0.15, dur=3.4,
                 color="main", color2="accent"),
              FX("zone", anchor="front", dist=30, radius=15, dur=3.0, color="main"),
              FX("ring", anchor="front", dist=30, radius=16, width=1.6, dur=0.6, color="accent"),
              FX("flash", intensity=0.35, dur=0.15, color="core")]),
        # five sunspots popped by five jerks of the scope
        _spot((-20, 14, 0), (0, -0.8, 0), (0.25, -0.45, -0.85), 27, 0),
        _spot((-14, -12, 0), (0, -0.6, 0), (-0.25, -0.5, -0.85), 33, 0.5),
        _spot((-24, 8, 0), (0, -0.9, 0), (0.12, -0.35, -0.9), 30, 0),
        _spot((-16, -16, 0), (0, -0.65, 0), (-0.3, -0.4, -0.85), 26, 0.5),
        _spot((-26, 0, 0), (0, -0.95, 0), (0.02, -0.55, -0.8), 34, 1.0),
        # he plants the scope and shades his eyes from the blazing disc
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.4, -0.5, -0.3, 0.75),
                 aim=(0.05, 1, 0.05), one_hand=True, L=BROW_L, feet=stand(0.75)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=26, dur=1.6, color="second", motif="spark")]),
    ], notes="Kneels and aims the telescope at the sky, swings the sun's image down, five sunspot jerks, shades eyes."),
    strike=strike("circle", knock="none", power=10, radius=15, centre=30),
    hold_fx=[FX("zone", anchor="front", dist=12, radius=5, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Jupiter Descends
F = Move(
    tap=Clip([
        # he kneels at the planted telescope and puts his eye to it: the sky goes indigo
        K(0.5, S(lt=(14, 0, 0), lt_p=(0, -1.3, 0), ut=(10, 0, 0), head=(16, 0, 0), R=(-0.15, 0.4, -0.45, 0.4),
                 aim=(0, 0.92, -0.38), feet=kneel("L")), ease="inout",
          fx=[FX("darken", intensity=0.6, dur=7.5),
              FX("field", anchor="feet", radius=50, dur=7.0, color="second"),
              FX("charge", anchor="tip", size=3.0, dur=1.0, color="main")]),
        # Jupiter appears in the lens and starts to sink
        K(0.3, S(lt=(18, 0, 0), lt_p=(0, -1.35, 0), ut=(12, 0, 0), head=(18, 0, 0), R=(-0.15, 0.4, -0.45, 0.4),
                 aim=(0, 0.95, -0.3), feet=kneel("L")), hold=0.7, tremble=0.8,
          fx=[FX("hero", shape="orb", species="moon", anchor="feet", dist=35, size=30, strike=4.2, dur=5.6,
                 color="main", color2="second"),
              FX("lift", anchor="front", dist=35, radius=40, count=34, dur=2.2, color="second"),
              FX("rays", anchor="front", dist=35, radius=30, count=9, height=160, dur=2.2, color="accent")]),
        # he rises and lifts the sky on the staff: the orbit rings light at 20 and 35 studs
        K(0.45, S(lt=(14, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.25, 1, 0, 0.95),
                  aim=(-1, 0.06, 0), feet=tiptoe(0.65)), ease="inout", hold=0.3, tremble=1.2,
          fx=[FX("ring", anchor="front", dist=35, radius=20, width=1.2, dur=3.0, color="accent"),
              FX("ring", anchor="front", dist=35, radius=35, width=1.2, dur=3.0, color="main", delay=0.2),
              FX("tether", anchor="hands", dist=35, width=1.4, dur=2.4, hand=True, color="second")]),
        # he conducts the moons round: a wide ground spin with the staff out flat...
        K(0.5, S(lt=(-10, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), R=(1, 0.05, -0.15, 1), aim=(1, 0, -0.2),
                 one_hand=True, L=(-0.9, 0.2, 0, 0.9), feet=wide(1.1)), spin=-360, hit=(-0.4, 0.0),
          fx=[FX("slash", anchor="root", radius=20, arc=360, tilt=4, spin=-1, width=2.4, dur=0.6, color="main",
                 particles=True, delay=-0.4),
              FX("burst", anchor="front", dist=20, size=3.0, count=20, dur=0.8, color="accent", motif="star")]),
        # ...and an air spin the other way, the staff tilted like the planet's axis
        K(0.5, S(lt=(-4, 0, 10), lt_p=(0, 1.8, 0), R=(-1, 0.4, -0.1, 1), aim=(-1, 0.45, -0.1), one_hand=True,
                 L=(0.9, -0.3, -0.1, 0.9), feet=air(0.6, 0.8), air=True), spin=360, hit=(-0.4, 0.0),
          fx=[FX("slash", anchor="root", radius=35, arc=360, tilt=20, spin=1, width=2.4, dur=0.6, color="second",
                 particles=True, delay=-0.4),
              FX("burst", anchor="front", dist=35, size=3.0, count=20, dur=0.8, color="accent", motif="star")]),
        # down into a crouch, staff gripped upright at the chest
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), R=(0.05, 0.25, -0.45, 0.5), aim=(0, 1, 0),
                 feet=squat(0.95)), ease="in", mark="Land", hold=0.2, tremble=1.6,
          fx=[FX("ring", anchor="feet", radius=10, width=1.0, dur=0.5, color="second")]),
        # the leap: high above, the staff upright overhead like a pile
        K(0.35, S(lt=(10, 0, 0), lt_p=(0, 3.6, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.05, 0.9, -0.35, 0.95),
                  aim=(0, -0.75, -0.65), feet=air(0.5, 1.0), air=True), ease="out", hold=0.5, tremble=1.4,
          fx=[FX("flash", intensity=0.3, dur=0.2, color="accent"),
              FX("rays", anchor="feet", radius=24, count=7, height=150, dur=1.6, color="main")]),
        # driven into the earth on one knee: Jupiter lands
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -1.4, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.05, -0.1, -0.7, 0.72),
                  aim=(0, -1, -0.25), feet=kneel("R")), ease="in", hitstop=0.32, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="front", dist=35, radius=30, width=4.0, count=4, dur=1.0, color="main"),
              FX("pillar", anchor="front", dist=35, radius=14, height=160, dur=1.0, color="core"),
              FX("cracks", anchor="front", dist=35, radius=30, dur=2.4, color="second"),
              FX("debris", anchor="front", dist=35, count=26, size=2.6, dur=1.8),
              FX("burst", anchor="front", dist=35, size=9.0, count=55, dur=1.2, color="main", motif="star"),
              FX("cracks", anchor="feet", radius=10, dur=1.6, color="second"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -1.35, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.05, -0.1, -0.7, 0.72),
                 aim=(0, -1, -0.25), feet=kneel("R")), hold=0.6, tremble=0.9),
        # he rises leaning on the staff and looks up at the empty sky
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.4, -0.2, -0.45, 0.7),
                 aim=(0.15, -0.9, -0.35), one_hand=True, L=HIP_L, feet=stand(0.7)), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="front", dist=35, size=5.0, count=34, dur=2.2, color="accent", motif="star"),
              FX("zone", anchor="front", dist=35, radius=30, dur=2.2, color="main")]),
    ], notes="Kneels at the telescope, Jupiter appears, lifts the sky, conducts the moons with two spins, pile-drives."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=30, centre=35),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # on one knee before the verdict, both hands on the upright staff, head bowed
    K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -1.4, 0), ut=(-6, 0, 0), head=(-22, 0, 0), R=(0.1, -0.25, -0.6, 0.55),
             aim=(0, 1, 0.05), feet=kneel("R")), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.5, dur=8.0)]),
    # "and yet it moves": his free palm pressed to the ground, which shivers
    K(0.35, S(lt=(-22, 0, 0), lt_p=(0, -1.45, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(0.3, -0.35, -0.5, 0.6),
              aim=(0, 1, 0.1), one_hand=True, L=(-0.1, -1, -0.35, 1.0), feet=kneel("R")), hold=0.4,
      fx=[FX("ring", anchor="feet", radius=16, width=1.2, dur=0.8, color="second"),
          FX("shake", intensity=0.3, dur=0.3)]),
    K(0.25, S(lt=(-26, 0, 0), lt_p=(0, -1.45, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(0.3, -0.35, -0.5, 0.6),
              aim=(0, 1, 0.1), one_hand=True, L=(-0.15, -1, -0.45, 1.0), feet=kneel("R")), hold=0.35,
      fx=[FX("ring", anchor="feet", radius=28, width=1.6, dur=1.0, color="accent"),
          FX("shake", intensity=0.45, dur=0.35)]),
    # he rises; the small sun ignites between his cupped hands
    K(0.6, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.05, -0.05, -0.6, 0.5),
             aim=(0.3, 1, 0.1), one_hand=True, L=(0.05, -0.05, -0.6, 0.5), feet=stand(0.65)), ease="inout",
      hold=0.3, tremble=0.8,
      fx=[FX("hero", shape="orb", species="sun", anchor="root", dist=0, size=5, strike=0.4, dur=6.0,
             color="second", color2="accent"),
          FX("charge", anchor="hands", size=3.0, dur=0.9, color="second")]),
    # floating up, arms opening, turning once with the planets around him
    K(0.95, S(lt=(6, 0, 0), lt_p=(0, 2.6, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.85, -0.1, -0.35, 0.9),
              aim=(0.5, 0.8, 0), one_hand=True, L=(-0.85, -0.1, -0.35, 0.9), feet=air(0.5, 0.4), legs=STAR_AIR,
              air=True), spin=360, mark="VFX_Windup",
      fx=[FX("ring", anchor="root", radius=4, width=0.5, dur=4.5, air=True, color="second"),
          FX("ring", anchor="root", radius=6, width=0.5, dur=4.3, air=True, color="main", delay=0.3),
          FX("ring", anchor="root", radius=8, width=0.6, dur=4.1, air=True, color="accent", delay=0.6),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="main")]),
    # the change: the robe of stars flung open, staff raised to the sky
    K(0.2, S(lt=(14, 0, 0), lt_p=(0, 3.1, 0), ut=(12, 0, 0), head=(-12, 0, 0), R=(0.35, 1, 0.1, 1),
             aim=(0.1, 1, 0.1), one_hand=True, L=(-1, 0.35, 0.1, 1), feet=air(0.6, 0.5), legs=STAR_AIR, air=True),
      snap=0.15, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="second"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="star"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.2, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.6, 0.8, 0.1, 1), aim=(0.3, 1, 0),
             one_hand=True, L=(-0.95, 0.25, 0.1, 1), feet=air(0.6, 0.5), legs=STAR_AIR, air=True), hold=1.0,
      tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("field", anchor="feet", radius=44, dur=2.6, color="second")]),
    # lands ready, staff angled at the sky across the body
    K(0.7, S(lt=(-6, 20, 0), lt_p=(0, -0.6, 0), ut=(-2, -6, 0), R=(0.3, -0.1, -0.6, 0.75), aim=(-0.35, 0.85, -0.3),
             feet=lunge("L", 1.1)), ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="second")]),
], notes="Kneels under the verdict, presses the ground twice, the sun ignites, rises turning, robe of stars opens.")

KIT = Kit("Galileo", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
