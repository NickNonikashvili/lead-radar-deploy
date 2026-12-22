"""Galileo (Historical, the astrolabe staff in the right hand): And Yet It Moves.

  M1   four strikes: a pivot jab that slings a pebble into orbit, a spinning low jab, a hopping downward jab, then
       the flat sweep from behind the shoulder that fires every orbiting pebble.
  Z    Starry Messenger: stirs the orbit overhead one-handed, sights down the staff like a telescope, slings the
       front moon in an overhead whip and shades his eyes to watch it. Recast on hit (Recall): a spin, the moon
       flies back through the target and is caught on the raised tip. Hold: the orbit turned a moon per 0.3 s.
  X    Pendulum of Pisa: two fingers on his pulse, the staff held out as a gallows arm, and his whole body sways
       with the hanging moon: two equal tick-tock swings. Recast on hit: the third, dropped low (knockdown); back to
       the pulse. Hold: the pendulum hung 30 studs away while he counts.
  C    Inclined Plane: draws the ramp with the staff tip (ticks at 1, 4, 9, 16), curls into a ball at the top, three
       accelerating forward rolls, unfurls into a ramming thrust and skids to a stop leaning back. Hold: Callisto is
       bowled down the ramp instead.
  V    Projecting the Sun: kneels and aims the telescope at the sky, swings the image down onto the ground at 1.0 s.
       Recast: five sunspots popped by five jerks of the scope; then plants it and shades his eyes from the disc.
       Hold: the image focused to a lens point and dragged.
  F    Jupiter Descends: kneels at the planted telescope, the planet appears at 1.2 s; he lifts the sky on the staff,
       conducts the moons round with a ground spin and an air spin, leaps and drives the staff into the earth.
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
_STIR = [S(lt=(6, 0, 0), R=(0.15, 1, 0, 0.95), aim=(1, 0.1, 0), **_ORBIT),
         S(lt=(6, 20, 0), R=(0.1, 1, -0.1, 0.95), aim=(0, 0.1, -1), **_ORBIT),
         S(lt=(6, 40, 0), R=(0, 1, 0, 0.95), aim=(-1, 0.1, 0), **_ORBIT),
         S(lt=(6, 20, 0), R=(0.1, 1, 0.1, 0.95), aim=(0, 0.1, 1), **_ORBIT)]
_COCK = S(lt=(16, -14, 0), lt_p=(0, -0.5, 0), ut=(12, -10, 0), head=(-10, 10, 0), R=(0.3, 0.9, 0.3, 0.85),
          aim=(0.2, 0.35, 1), feet=lunge("L", 1.3))
_WHIP = S(lt=(-32, 6, 0), lt_p=(0, -0.85, 0), ut=(-14, 4, 0), head=(20, 0, 0), R=(0.15, 0.2, -1, 0.95),
          aim=(0, -0.3, -1), feet=lunge("L", 1.65))
_WATCH = S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.2, 0.2, -1, 0.95),
           aim=(0, 0.25, -1), one_hand=True, L=BROW_L, feet=tiptoe(0.6))
_SHOULDER = S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.45, 0.3, -0.25, 0.75),
              aim=(0.05, 1, 0.05), one_hand=True, L=HIP_L, feet=stand(0.7))
Z = Move(
    tap=Clip([
        # a quick stir of the orbit overhead: the front moon comes round (its pip lights)
        K(0.14, _STIR[1], ease="out", sfx=["galileo/orbit_click"],
          fx=[FX("ring", anchor="root", radius=6, width=0.7, dur=1.0, air=True, color="second"),
              FX("burst", anchor="tip", size=1.2, count=10, dur=0.5, color="main", motif="note")]),
        # sighting down the staff like a telescope: the front moon locks on
        K(0.18, SCOPE, ease="inout", label="gather", hold=0.14, tremble=1.2, sfx=["galileo/lens_glint"],
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.4, color="main"),
              FX("ring", anchor="tip", radius=2.5, width=0.4, dur=0.5, air=True, color="accent")]),
        # cocked back over the shoulder...
        K(0.12, _COCK, label="release"),
        # ...and whipped over the top: the moon streaks away, homing up to 55 studs
        K(0.08, _WHIP, snap=0.2, hit=(0.22, 0.32), tier="Light", mark="Release", sfx=["galileo/moon_launch"],
          fx=[FX("projectile", anchor="tip", size=4.2, range=55, speed=120, trail=True, impact=True, color="main"),
              FX("burst", anchor="tip", size=2.2, count=20, dur=0.5, color="accent", motif="note"),
              FX("flash", intensity=0.25, dur=0.1, color="core"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # up on the toes, staff pointing after it, a hand shading his eyes
        K(0.2, _WATCH, ease="out", hold=0.18),
        Cut("Recall", window=1.0, on_hit=True,
            strike=strike("point", knock="none", power=0, radius=5),
            notes="Hit-confirm: he spins and calls the moon home - it flies back through the target (a second, light "
                  "hit with its effect again) and lands on his staff, ready now instead of in 4 s."),
        # a full turn, and the moon is caught on the raised tip (it passed back through the target on the way)
        K(0.32, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(4, 0, 0), R=(0.3, 1, 0.05, 0.95), aim=(0.05, 1, 0.1),
                  one_hand=True, L=(-0.9, 0.15, -0.2, 0.9), feet=wide(0.85)), spin=360,
          hit=(-0.24, -0.14), tier="Light", payoff=True, sfx=["galileo/moon_return"],
          fx=[FX("burst", anchor="tip", size=2.0, count=16, dur=0.6, color="main", motif="shard"),
              FX("ring", anchor="tip", radius=3, width=0.5, dur=0.8, air=True, color="second")]),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), R=(0.35, 0.85, 0.0, 0.9), aim=(0.05, 1, 0.05),
                  one_hand=True, L=(-0.7, 0.0, -0.3, 0.8), feet=wide(0.8)), ease="out", hold=0.06),
        Tail("The staff to his shoulder, a hand on his hip, while the moon settles back into the orbit."),
        K(0.22, _SHOULDER, ease="inout", hold=0.35,
          fx=[FX("ring", anchor="root", radius=6, width=0.6, dur=1.0, air=True, color="second")]),
    ], notes="Stirs the orbit, sights down the staff, whips the front moon out and watches it (stage 1, 1.1 s); "
             "recast on hit: Recall - a spin, the moon flies back through them onto his staff."),
    charge=Clip([
        K(0, _STIR[0], mark="VFX_ChargeLoop"),
        # each 0.3 s held turns the orbit a quarter: the next moon to the front, with a click
        K(0.3, _STIR[1], ease="linear", sfx=["galileo/orbit_click"],
          fx=[FX("burst", anchor="tip", size=1.0, count=6, dur=0.3, color="accent", motif="shard")]),
        K(0.3, _STIR[2], ease="linear", sfx=["galileo/orbit_click"],
          fx=[FX("burst", anchor="tip", size=1.0, count=6, dur=0.3, color="main", motif="shard")]),
        K(0.3, _STIR[3], ease="linear", sfx=["galileo/orbit_click"],
          fx=[FX("burst", anchor="tip", size=1.0, count=6, dur=0.3, color="accent", motif="shard")]),
        K(0.3, _STIR[0], ease="linear", sfx=["galileo/orbit_click"],
          fx=[FX("burst", anchor="tip", size=1.0, count=6, dur=0.3, color="main", motif="shard")]),
    ], loop=True, notes="Hold loop: the orbit stirred overhead, a click and a new moon at the front every 0.3 s."),
    release=Clip([
        K(0, _STIR[0]),
        K(0.14, _COCK, ease="out"),
        # the charged moon: 80 studs, one tier higher
        K(0.08, _WHIP, snap=0.22, hit=(0.3, 0.4), tier="Medium", mark="Release", hold=0.1,
          sfx=["galileo/moon_launch"],
          fx=[FX("projectile", anchor="tip", size=5.4, range=80, speed=150, trail=True, impact=True, color="main"),
              FX("burst", anchor="tip", size=3.0, count=28, dur=0.6, color="accent", motif="note"),
              FX("ring", anchor="tip", radius=4, width=0.8, dur=0.5, air=True, color="second"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.28, _WATCH, ease="out", hold=0.35),
        K(0.3, _SHOULDER, ease="inout", hold=0.2),
    ], notes="Hold release: the moon at the front when he lets go, whipped out charged - 80 studs, one tier higher."),
    strike=strike("point", knock="none", power=0, at="Release", radius=5, centre=55),
    release_strike=strike("point", knock="none", power=0, at="Release", radius=5, centre=80),
    hold_fx=[FX("ring", anchor="root", radius=5, width=0.6, dur=0.4, loop=True, air=True, color="second"),
             FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Pendulum of Pisa
_SWING_R = S(lt=(-6, -24, -14), lt_p=(0.55, -0.6, 0), ut=(-2, -14, -6), R=(0.65, 0.25, -0.7, 0.95),
             aim=(0.75, 0.3, -0.6), feet=wide(1.05))
_SWING_L = S(lt=(-6, 24, 14), lt_p=(-0.55, -0.6, 0), ut=(-2, 14, 6), R=(-0.4, 0.3, -0.85, 0.95),
             aim=(-0.75, 0.3, -0.6), feet=wide(1.05))
_PULSE = S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), head=(-6, 0, 10), R=(0.35, -0.6, -0.2, 0.7), aim=(0, 1, 0.05),
           one_hand=True, L=(0.4, 0.5, -0.35, 0.35), feet=stand(0.65))
_GALLOWS = S(lt=(-4, 0, 0), lt_p=(0, -0.55, 0), ut=(4, 0, 0), R=(0.1, 0.35, -0.9, 0.95), aim=(0, 0.55, -0.85),
             feet=wide(1.0))


def _swing_fx(spin):
    return [FX("slash", anchor="root", radius=11, arc=160, tilt=28, spin=spin, width=2.0, dur=0.4, color="second",
               particles=True, delay=-0.25),
            FX("burst", anchor="tip", size=1.8, count=14, dur=0.5, color="accent", motif="spark"),
            FX("ring", anchor="tip", radius=4, width=0.6, dur=0.5, air=True, color="main")]


X = Move(
    tap=Clip([
        # two fingers on his pulse, the staff upright in the other hand: counting (a heartbeat)
        K(0.14, _PULSE, ease="inout", hold=0.08, sfx=["galileo/pulse_beat"],
          fx=[FX("charge", anchor="hand_l", size=1.4, dur=0.3, color="second")]),
        # the staff held out high as a gallows arm: Ganymede hangs from its tip on a thread
        K(0.14, _GALLOWS, label="gather", hold=0.08, tremble=1.0, sfx=["galileo/pendulum_tick"],
          fx=[FX("tether", anchor="hands", dist=11, width=0.8, dur=2.2, color="main"),
              FX("charge", anchor="tip", size=3.0, dur=0.3, color="second")]),
        # tick: the whole body sways right with the swing...
        K(0.42, _SWING_R, ease="inout", hit=(-0.15, 0.0), tier="Medium", label="release",
          sfx=["galileo/bronze_lamp"], fx=_swing_fx(-1)),
        # ...tock: back to the left, exactly as long
        K(0.42, _SWING_L, ease="inout", hit=(-0.15, 0.0), tier="Medium", sfx=["galileo/bronze_lamp"],
          fx=_swing_fx(1)),
        Cut("Third Swing", window=0.5, on_hit=True,
            strike=strike("cone", knock="down", power=9, reach=22, angle=120),
            notes="Hit-confirm, on the beat: the third swing, exactly as long, dropped low and heavy - knockdown "
                  "0.6 s. Skip it and Ganymede is back in orbit, blocking projectiles, at once."),
        # the third swing, dropped low and heavy: it knocks down
        K(0.42, S(lt=(-18, -30, -16), lt_p=(0.6, -1.0, 0), ut=(-8, -16, -6), R=(0.65, -0.1, -0.75, 0.95),
                  aim=(0.7, -0.15, -0.7), feet=wide(1.15)), ease="inout", hit=(-0.17, 0.0), tier="Heavy",
          sfx=["galileo/bronze_lamp"],
          fx=[FX("slash", anchor="root", radius=12, arc=180, tilt=18, spin=-1, width=2.8, dur=0.45, color="second",
                 particles=True, delay=-0.25),
              FX("burst", anchor="front", dist=9, size=3.0, count=26, dur=0.8, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=9, radius=11, width=1.6, dur=0.6, color="main"),
              FX("cracks", anchor="front", dist=9, radius=9, dur=1.4, color="main"),
              FX("shake", intensity=0.55, dur=0.3)]),
        K(0.14, S(lt=(-12, -20, -8), lt_p=(0.4, -0.85, 0), ut=(-6, -10, -4), R=(0.6, -0.05, -0.75, 0.92),
                  aim=(0.7, -0.05, -0.7), feet=wide(1.1)), ease="out"),
        Tail("The moon swings up into his hand; staff upright again and two fingers back on the pulse."),
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-8, 0, 10), R=(0.35, -0.55, -0.25, 0.72),
                 aim=(0, 1, 0.05), one_hand=True, L=(0.4, 0.5, -0.35, 0.35), feet=stand(0.7)), ease="inout",
          hold=0.45, fx=[FX("ring", anchor="feet", radius=11, width=0.8, dur=1.0, color="second")]),
    ], notes="Pulse, the staff as a gallows arm, two equal body-swaying swings (stage 1, 1.3 s); recast on hit: the "
             "third swing, dropped low - knockdown."),
    release=Clip([
        K(0, _GALLOWS),
        # the staff drawn back...
        K(0.16, S(lt=(10, -10, 0), lt_p=(0, -0.45, 0), ut=(8, -8, 0), head=(4, 6, 0), R=(0.3, 0.7, 0.4, 0.8),
                  aim=(0.1, 0.8, 0.5), feet=lunge("L", 1.2)), ease="out", sfx=["galileo/pendulum_tick"]),
        # ...and cast forward: the thread is hung from a point up to 30 studs away, the moon's first pass
        K(0.08, S(lt=(-20, 6, 0), lt_p=(0, -0.7, 0), ut=(-8, 4, 0), head=(10, 0, 0), R=(0.1, 0.4, -0.95, 0.95),
                  aim=(0, 0.6, -0.8), feet=lunge("L", 1.5)), snap=0.2, hit=(0.3, 0.4), tier="Medium", mark="Release",
          sfx=["galileo/bronze_lamp"],
          fx=[FX("tether", anchor="tip", dist=30, width=0.8, dur=4.0, color="main"),
              FX("slash", anchor="front", dist=30, radius=10, arc=160, tilt=28, spin=1, width=2.0, dur=0.5,
                 color="second", particles=True)]),
        # then he simply counts: two fingers on his pulse, nodding with each pass
        K(0.3, _PULSE, ease="inout", hold=0.1, sfx=["galileo/pulse_beat"]),
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.22, 0), head=(4, 0, 10), R=(0.35, -0.6, -0.2, 0.7), aim=(0, 1, 0.05),
                 one_hand=True, L=(0.4, 0.5, -0.35, 0.35), feet=stand(0.65)), ease="inout"),
        K(0.2, _PULSE, ease="inout", hold=0.1),
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.22, 0), head=(4, 0, 10), R=(0.35, -0.6, -0.2, 0.7), aim=(0, 1, 0.05),
                 one_hand=True, L=(0.4, 0.5, -0.35, 0.35), feet=stand(0.65)), ease="inout", hold=0.2),
    ], notes="Hold: the pendulum hung from a point up to 30 studs away (4 s, 20-stud arc); he counts his pulse."),
    strike=strike("cone", knock="back", power=2, reach=22, angle=120),
    release_strike=strike("circle", knock="back", power=8, at="Release", radius=10, centre=30),
    hold_fx=[FX("tether", anchor="hands", dist=14, width=0.7, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Inclined Plane
_BALL = dict(lt=(-50, 0, 0), ut=(-24, 0, 0), head=(-20, 0, 0), R=(-0.05, -0.3, -0.6, 0.45), aim=(0, 1, 0.1),
             L=(0.15, -0.3, -0.6, 0.45), legs=TUCK, air=True)
_CURL = S(lt=(-40, 0, 0), lt_p=(0, -1.0, 0), ut=(-25, 0, 0), head=(-18, 0, 0), R=(-0.05, -0.3, -0.6, 0.45),
          aim=(0, 1, 0.1), feet=squat(0.8))
TAP_C = Clip([
        # the staff tip set to the ground at his feet...
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), R=(0.2, -0.35, -0.7, 0.8), aim=(0, -0.85, -0.5),
                  feet=lunge("L", 1.1)), ease="inout", sfx=["galileo/ramp_lay"]),
        # ...and drawn out along the ground: the ramp lays itself out, ticks at 1, 4, 9, 16
        K(0.18, S(lt=(-34, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.1, -0.15, -1, 0.95),
                 aim=(0, -0.3, -1), feet=lunge("L", 1.7)), ease="linear",
          fx=[FX("beam", anchor="tip", length=45, width=3.5, dur=1.6, color="main", impact=False),
              FX("burst", anchor="front", dist=1, size=0.8, count=6, dur=0.5, color="second", motif="star"),
              FX("burst", anchor="front", dist=4, size=0.9, count=6, dur=0.5, color="second", motif="star", delay=0.05),
              FX("burst", anchor="front", dist=9, size=1.0, count=6, dur=0.5, color="second", motif="star",
                 delay=0.1),
              FX("burst", anchor="front", dist=16, size=1.2, count=8, dur=0.5, color="second", motif="star",
                 delay=0.15)]),
        # at the top he curls into a ball round the staff
        K(0.14, _CURL, label="gather", hold=0.04, tremble=1.6,
          fx=[FX("shield", anchor="root", radius=3.5, dur=0.4, color="main"),
              FX("charge", anchor="root", size=3.0, dur=0.3, color="second")]),
        # he tips over the edge as a sphere of starlight: slow for 0.3 s, then faster and faster
        K(0.12, S(lt_p=(0, 1.6, 0), **_BALL), mark="VFX_Dash", label="release", sfx=["galileo/roll_hum"],
          fx=[FX("aura", anchor="root", size=2.0, dur=1.0, color="main"),
              FX("trail", anchor="root", dur=1.0, width=3.5, afterimages=6, color="main")]),
        *[K(d / 4, _pitched(S(lt_p=(0, 1.6 + 0.05 * i, 0), **_BALL), -90 * (4 * i + j + 1)), ease="linear",
            hit=(-d * 0.45, 0.0) if j == 3 else None, tier="Light" if j == 3 else None,
            fx=[FX("ring", anchor="feet", radius=5 + i, width=0.8 + 0.2 * i, dur=0.4, color="second",
                   delay=-d * 0.4)] if j == 3 else None)
          for i, d in enumerate((0.3, 0.2, 0.14)) for j in range(4)],
        # unfurls at full speed into a ramming thrust (the -1080 keeps the body's angle continuous after the rolls)
        K(0.06, _pitched(S(lt=(-20, 0, 0), lt_p=(0, 0.9, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.1, -0.05, -1, 0.9),
                           aim=(0, 0.05, -1), feet=air(0.6, 0.2), air=True), -1080)),
        K(0.06, _pitched(S(lt=(-26, 0, 0), lt_p=(0, -0.72, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.1, -0.05, -1, 0.95),
                           aim=(0, 0.05, -1), feet=lunge("L", 1.75)), -1080), ease="in", hit=True, tier="Heavy",
          mark="Impact", hold=0.1,
          fx=[FX("burst", anchor="front", dist=4, size=3.2, count=30, dur=0.8, color="second", motif="star"),
              FX("ring", anchor="front", dist=4, radius=10, width=1.6, dur=0.5, air=True, color="main"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        Tail("He skids to a stop leaning back, the staff across his body, then straightens."),
        K(0.3, _pitched(S(lt=(10, 0, 0), lt_p=(0, -0.75, 0), ut=(6, 0, 0), R=(0.6, -0.1, -0.5, 0.75),
                          aim=(-1, 0.15, -0.1), feet=wide(1.1, 0.4)), -1080), ease="out", hold=0.35,
          fx=[FX("debris", anchor="feet", count=12, size=1.4, dur=1.0),
              FX("burst", anchor="root", size=2.6, count=20, dur=1.6, color="second", motif="spark")]),
        # the settle to rest, written out so the body's angle stays continuous (-1080 = upright)
        K(0.38, _pitched(REST, -1080), ease="inout"),
], end_rest=False, notes="Draws the ramp with the tip, curls up, three accelerating forward rolls and a ramming thrust "
                         "(stage 1, 1.45 s); a skid.")
C = Move(
    tap=TAP_C,
    release=Clip([
        K(0, _CURL),
        # Callisto rolled down the ramp instead: he straightens and bowls it underarm...
        K(0.2, S(lt=(-6, 14, 0), lt_p=(0, -0.55, 0), ut=(-4, 10, 0), head=(6, 0, 0), R=(0.4, -0.5, -0.3, 0.75),
                 aim=(0.1, 1, 0.1), one_hand=True, L=(-0.3, -0.6, 0.6, 0.85), feet=lunge("L", 1.2)), ease="out",
          sfx=["galileo/ramp_lay"]),
        K(0.1, S(lt=(-22, -6, 0), lt_p=(0, -0.8, 0), ut=(-8, -4, 0), head=(10, 0, 0), R=(0.4, -0.5, -0.3, 0.75),
                 aim=(0.1, 1, 0.1), one_hand=True, L=(0.05, -0.45, -0.9, 0.95), feet=lunge("L", 1.5)),
          snap=0.15, hit=(0.5, 0.6), tier="Light", mark="Release", sfx=["galileo/callisto_mark"],
          fx=[FX("projectile", anchor="hand_l", size=2.4, range=60, speed=90, trail=True, impact=False,
                 color="second"),
              FX("beam", anchor="front", length=60, width=3.0, dur=1.2, color="main", impact=False)]),
        # ...and watches it go, a hand shading his eyes: everyone near its path is revealed
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.4, -0.5, -0.3, 0.75),
                 aim=(0.1, 1, 0.1), one_hand=True, L=BROW_L, feet=tiptoe(0.6)), ease="out", hold=0.5),
        K(0.3, _SHOULDER, ease="inout", hold=0.15),
    ], notes="Hold: Callisto bowled down the ramp instead - it scouts 60 studs, reveals everyone near its path and "
             "marks the first enemy, then returns."),
    strike=strike("line", knock="back", power=15, at="Impact", reach=45, width=8),
    motion=dash("VFX_Dash", "Impact", 45),
    release_strike=strike("line", knock="none", power=0, at="Release", reach=60, width=6, damage=False),
    release_motion=False,
    hold_fx=[FX("beam", anchor="tip", length=30, width=2.5, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=3.5, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Projecting the Sun
_PROJ = dict(R=(0.0, 0.3, -0.45, 0.5), feet=lunge("L", 1.3))
_SKY = S(lt=(20, -6, 0), lt_p=(0, -1.25, 0), ut=(14, -4, 0), head=(16, 0, 0), R=(-0.2, 0.5, -0.4, 0.35),
         aim=(0.05, 0.85, -0.5), feet=kneel("R"))


def _spot(lt, lt_p, aim, dist, side, last=False):
    return K(0.1, S(lt=lt, lt_p=lt_p, ut=(-4, lt[1] * 0.5, 0), aim=aim, **_PROJ), snap=0.12, hit=True,
             tier="Medium" if last else "Light", payoff=last, sfx=["galileo/sunspot_pop"],
             fx=[FX("burst", anchor="front", dist=dist, size=2.4, count=16, dur=0.6, color="dark", motif="smoke"),
                 FX("burst", anchor="front", dist=dist, size=1.4, count=10, dur=0.4, color="main", motif="spark"),
                 FX("ring", anchor="front", dist=dist, radius=4 + side, width=0.8, dur=0.4, color="accent")])


V = Move(
    tap=Clip([
        # down on one knee, the telescope at his eye and aimed at the sky: a lens glint
        K(0.3, S(lt=(16, 0, 0), lt_p=(0, -1.2, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(-0.2, 0.5, -0.4, 0.35),
                 aim=(0, 0.8, -0.6), feet=kneel("R")), ease="inout", sfx=["galileo/lens_glint"],
          fx=[FX("burst", anchor="tip", size=1.2, count=8, dur=0.4, color="core", motif="spark"),
              FX("charge", anchor="tip", size=2.4, dur=0.7, color="main")]),
        # holding the sun in the lens: the disc's outline glows on the ground
        K(0.2, _SKY, label="gather", hold=0.33, tremble=1.0,
          fx=[FX("rays", anchor="front", dist=30, radius=22, count=8, height=160, dur=1.2, color="main"),
              FX("ring", anchor="front", dist=30, radius=15, width=0.8, dur=0.8, color="accent")]),
        # at 1.0 s, up into a lunge, the image swung down onto the ground: the disc blooms (3 s)
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(8, 0, 0), aim=(0, -0.45, -0.9), **_PROJ),
          snap=0.15, hit=True, tier="Medium", label="release", sfx=["galileo/sun_bloom"],
          fx=[FX("hero", shape="orb", species="sun", anchor="front", dist=30, size=30, strike=0.15, dur=3.4,
                 color="main", color2="accent"),
              FX("zone", anchor="front", dist=30, radius=15, dur=3.0, color="main"),
              FX("ring", anchor="front", dist=30, radius=16, width=1.6, dur=0.6, color="accent"),
              FX("flash", intensity=0.35, dur=0.15, color="core")]),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.65, 0), ut=(-4, 0, 0), head=(6, 0, 0), aim=(0, -0.4, -0.9), **_PROJ),
          ease="out", hold=0.08),
        Cut("Sunspots", window=1.5,
            strike=strike("circle", knock="none", power=0, radius=6, centre=30),
            notes="While the disc burns: five jerks of the scope burst the five drifting sunspots where they are now "
                  "(6-stud blasts, 0.3 s flinch each); left alone they burst at the end of their drift."),
        # five sunspots popped by five jerks of the scope
        _spot((-20, 14, 0), (0, -0.8, 0), (0.25, -0.45, -0.85), 27, 0),
        _spot((-14, -12, 0), (0, -0.6, 0), (-0.25, -0.5, -0.85), 33, 0.5),
        _spot((-24, 8, 0), (0, -0.9, 0), (0.12, -0.35, -0.9), 30, 0),
        _spot((-16, -16, 0), (0, -0.65, 0), (-0.3, -0.4, -0.85), 26, 0.5),
        _spot((-26, 0, 0), (0, -0.95, 0), (0.02, -0.55, -0.8), 34, 1.0, last=True),
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), aim=(0.02, -0.5, -0.85), **_PROJ), ease="out",
          hold=0.06),
        Tail("He plants the scope and shades his eyes from the blazing disc."),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.4, -0.5, -0.3, 0.75),
                 aim=(0.05, 1, 0.05), one_hand=True, L=BROW_L, feet=stand(0.75)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=26, dur=1.6, color="second", motif="spark")]),
    ], notes="Kneels and aims the telescope at the sky, swings the sun's image down at 1.0 s - the disc blooms "
             "(stage 1, 1.3 s); recast: five jerks of the scope burst the sunspots."),
    release=Clip([
        K(0, _SKY),
        # the image focused to a 10-stud lens point close in front...
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(8, 0, 0), aim=(0, -0.45, -0.9), **_PROJ),
          ease="in"),
        K(0.08, S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(10, 0, 0), aim=(0, -0.6, -0.8), **_PROJ),
          ease="out", hit=True, tier="Light", mark="Release", sfx=["galileo/lens_glint", "galileo/io_burn"],
          fx=[FX("zone", anchor="front", dist=12, radius=5, dur=2.2, color="main"),
              FX("beam", anchor="tip", length=12, width=1.2, dur=2.0, color="core")]),
        # ...and dragged at walking pace for 2 s: right, left, then out ahead
        K(0.55, S(lt=(-14, -16, 0), lt_p=(0, -0.68, 0), ut=(-4, -8, 0), head=(8, -10, 0), aim=(0.3, -0.55, -0.75),
                  **_PROJ), ease="inout", hit=(-0.1, 0.0), tier="Light",
          fx=[FX("burst", anchor="front", dist=12, size=1.6, count=10, dur=0.5, color="main", motif="spark")]),
        K(0.55, S(lt=(-14, 16, 0), lt_p=(0, -0.68, 0), ut=(-4, 8, 0), head=(8, 10, 0), aim=(-0.3, -0.55, -0.75),
                  **_PROJ), ease="inout", hit=(-0.1, 0.0), tier="Light",
          fx=[FX("burst", anchor="front", dist=12, size=1.6, count=10, dur=0.5, color="main", motif="spark")]),
        K(0.55, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(6, 0, 0), aim=(0, -0.4, -0.9), **_PROJ),
          ease="inout", hit=(-0.1, 0.0), tier="Light",
          fx=[FX("burst", anchor="front", dist=16, size=2.0, count=14, dur=0.6, color="main", motif="spark")]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.4, -0.5, -0.3, 0.75),
                 aim=(0.05, 1, 0.05), one_hand=True, L=BROW_L, feet=stand(0.75)), ease="inout", hold=0.3),
    ], notes="Hold: the image focused to a 10-stud lens point and dragged for 2 s at walking pace."),
    strike=strike("circle", knock="none", power=0, radius=15, centre=30),
    release_strike=strike("circle", knock="none", power=0, at="Release", radius=5, centre=30),
    hold_fx=[FX("zone", anchor="front", dist=12, radius=5, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Jupiter Descends
F = Move(
    tap=Clip([
        # he kneels at the planted telescope and puts his eye to it: the sky goes indigo, the shadow spreads
        K(0.4, S(lt=(14, 0, 0), lt_p=(0, -1.3, 0), ut=(10, 0, 0), head=(16, 0, 0), R=(-0.15, 0.4, -0.45, 0.4),
                 aim=(0, 0.92, -0.38), feet=kneel("L")), ease="inout", sfx=["galileo/organ_hum"],
          fx=[FX("darken", intensity=0.6, dur=6.5),
              FX("field", anchor="feet", radius=50, dur=4.4, color="second"),
              FX("charge", anchor="tip", size=3.0, dur=0.8, color="main")]),
        # at 1.2 s Jupiter appears in the lens and starts to sink
        K(0.2, S(lt=(18, 0, 0), lt_p=(0, -1.35, 0), ut=(12, 0, 0), head=(18, 0, 0), R=(-0.15, 0.4, -0.45, 0.4),
                 aim=(0, 0.95, -0.3), feet=kneel("L")), hold=0.6, tremble=0.8,
          fx=[FX("hero", shape="orb", species="moon", anchor="feet", dist=35, size=30, strike=3.0, dur=4.4,
                 color="main", color2="second"),
              FX("lift", anchor="front", dist=35, radius=40, count=34, dur=2.2, color="second"),
              FX("rays", anchor="front", dist=35, radius=30, count=9, height=160, dur=2.2, color="accent")]),
        # he rises and lifts the sky on the staff: the orbit rings light at 20 and 35 studs, the pull begins
        K(0.45, S(lt=(14, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.25, 1, 0, 0.95),
                  aim=(-1, 0.06, 0), feet=tiptoe(0.65)), ease="inout", hold=0.3, tremble=1.2,
          fx=[FX("ring", anchor="front", dist=35, radius=20, width=1.2, dur=3.0, color="accent"),
              FX("ring", anchor="front", dist=35, radius=35, width=1.2, dur=3.0, color="main", delay=0.2),
              FX("tether", anchor="hands", dist=35, width=1.4, dur=2.4, hand=True, color="second")]),
        # he conducts the giant moons round: a wide ground spin with the staff out flat...
        K(0.5, S(lt=(-10, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), R=(1, 0.05, -0.15, 0.95), aim=(1, 0, -0.2),
                 one_hand=True, L=(-0.9, 0.2, 0, 0.9), feet=wide(1.1)), spin=-360, hit=(-0.4, 0.0), tier="Medium",
          sfx=["galileo/moon_launch"],
          fx=[FX("slash", anchor="root", radius=20, arc=360, tilt=4, spin=-1, width=2.4, dur=0.6, color="main",
                 particles=True, delay=-0.4),
              FX("burst", anchor="front", dist=20, size=3.0, count=20, dur=0.8, color="accent", motif="star")]),
        # ...and an air spin the other way, the staff tilted like the planet's axis
        K(0.5, S(lt=(-4, 0, 10), lt_p=(0, 1.8, 0), R=(-1, 0.4, -0.1, 0.95), aim=(-1, 0.45, -0.1), one_hand=True,
                 L=(0.9, -0.3, -0.1, 0.9), feet=air(0.6, 0.8), air=True), spin=360, hit=(-0.4, 0.0), tier="Medium",
          sfx=["galileo/moon_launch"],
          fx=[FX("slash", anchor="root", radius=35, arc=360, tilt=20, spin=1, width=2.4, dur=0.6, color="second",
                 particles=True, delay=-0.4),
              FX("burst", anchor="front", dist=35, size=3.0, count=20, dur=0.8, color="accent", motif="star")]),
        # down into a crouch, staff gripped upright at the chest
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), R=(0.05, 0.25, -0.45, 0.5), aim=(0, 1, 0),
                 feet=squat(0.95)), ease="in", mark="Land", hold=0.2, tremble=1.6,
          fx=[FX("ring", anchor="feet", radius=10, width=1.0, dur=0.5, color="second")]),
        # the leap: high above, the staff upright overhead like a pile
        K(0.35, S(lt=(10, 0, 0), lt_p=(0, 3.6, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.05, 0.9, -0.35, 0.95),
                  aim=(0, -0.75, -0.65), feet=air(0.5, 1.0), air=True), ease="out", hold=0.25, tremble=1.4,
          fx=[FX("flash", intensity=0.3, dur=0.2, color="accent"),
              FX("rays", anchor="feet", radius=24, count=7, height=150, dur=1.4, color="main")]),
        # driven into the earth on one knee: Jupiter lands
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -1.4, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.05, -0.1, -0.7, 0.72),
                  aim=(0, -1, -0.25), feet=kneel("R")), ease="in", hit=True, tier="Ultimate", hold=0.15,
          mark=["Impact", "VFX_Ultimate"], sfx=["galileo/jupiter_land"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="front", dist=35, radius=30, width=4.0, count=4, dur=1.0, color="main"),
              FX("pillar", anchor="front", dist=35, radius=14, height=160, dur=1.0, color="core"),
              FX("cracks", anchor="front", dist=35, radius=30, dur=2.4, color="second"),
              FX("debris", anchor="front", dist=35, count=26, size=2.6, dur=1.8),
              FX("burst", anchor="front", dist=35, size=9.0, count=55, dur=1.2, color="main", motif="star"),
              FX("cracks", anchor="feet", radius=10, dur=1.6, color="second"),
              FX("shake", intensity=1.2, dur=0.9)]),
        Tail("Still on one knee, then he rises leaning on the staff and looks up at the empty sky."),
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -1.35, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.05, -0.1, -0.7, 0.72),
                 aim=(0, -1, -0.25), feet=kneel("R")), hold=0.45, tremble=0.9),
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.4, -0.2, -0.45, 0.7),
                 aim=(0.15, -0.9, -0.35), one_hand=True, L=HIP_L, feet=stand(0.7)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=35, size=5.0, count=34, dur=2.2, color="accent", motif="star"),
              FX("zone", anchor="front", dist=35, radius=30, dur=2.2, color="main")]),
    ], notes="Kneels at the telescope, Jupiter appears at 1.2 s, he lifts the sky, conducts the giant moons with two "
             "spins while it pulls, leaps and pile-drives as it lands."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=30, centre=35),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # on one knee before the verdict, both hands on the upright staff, head bowed
    K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -1.4, 0), ut=(-6, 0, 0), head=(-22, 0, 0), R=(0.1, -0.25, -0.6, 0.55),
             aim=(0, 1, 0.05), feet=kneel("R")), ease="inout", hold=0.8, sfx=["galileo/organ_hum"],
      fx=[FX("darken", intensity=0.5, dur=8.0)]),
    # "and yet it moves": his free palm pressed to the ground, which shivers
    K(0.35, S(lt=(-22, 0, 0), lt_p=(0, -1.45, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(0.3, -0.35, -0.5, 0.6),
              aim=(0, 1, 0.1), one_hand=True, L=(-0.1, -1, -0.35, 1.0), feet=kneel("R")), hold=0.4,
      sfx=["galileo/gravity_eddy"],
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



# =========================================================================================== v5 extras
# A launched moon comes home (4 s after it lands, 2 s Awakened): upper body, the staff tip lifted, the moon caught on
# it with a little dip and a chime; its HUD pip relights. Plays over walking or idling.
MOON_CATCH = Extra("MoonCatch", Clip([
    K(0.16, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(14, -10, 0), R=(0.35, 0.8, -0.2, 0.85),
              aim=(0.1, 1, 0.1), one_hand=True, L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.62)), ease="out",
      hold=0.06),
    K(0.1, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(6, -6, 0), R=(0.35, 0.55, -0.25, 0.8),
             aim=(0.1, 1, 0.1), one_hand=True, L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.62)), ease="out",
      mark="VFX_MoonHome", sfx=["galileo/moon_return"],
      fx=[FX("burst", anchor="tip", size=1.6, count=12, dur=0.5, color="main", motif="shard"),
          FX("ring", anchor="root", radius=5, width=0.6, dur=0.8, air=True, color="second")]),
    K(0.24, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(-2, 0, 0), R=(0.4, -0.2, -0.4, 0.7),
              aim=(0.05, 1, 0.05), one_hand=True, L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.62)), ease="inout",
      hold=0.1),
], mask="upper", end_rest=False, notes="Upper body: the staff tip lifted and a returning moon caught on it with a "
                                       "chime; the pip relights."), role="overlay")

# Passive, They Fall Together: no fall damage. Dropping from a height he slows at the last moment in a gravity eddy and
# touches down on his toes with the staff tip first, a ripple of indigo spreading out.
SOFT_LANDING = Extra("SoftLanding", Clip([
    K(0, S(lt=(6, 0, 0), lt_p=(0, 1.4, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.5, -0.2, -0.45, 0.8),
           aim=(0.1, -1, -0.2), one_hand=True, L=(-0.8, 0.3, -0.1, 0.85), feet=air(0.4, 0.3), air=True)),
    K(0.22, S(lt=(4, 0, 0), lt_p=(0, 0.5, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.45, -0.4, -0.45, 0.8),
              aim=(0.1, -1, -0.3), one_hand=True, L=(-0.85, 0.35, -0.05, 0.9), feet=air(0.35, 0.2), air=True),
      ease="out", sfx=["galileo/gravity_eddy"],
      fx=[FX("ring", anchor="feet", radius=4, width=0.6, dur=0.5, air=True, color="second")]),
    K(0.18, S(lt=(0, 0, 0), lt_p=(0, -0.05, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.4, -0.5, -0.4, 0.75),
              aim=(0.1, -1, -0.3), one_hand=True, L=(-0.8, 0.25, -0.1, 0.85), feet=tiptoe(0.5)), ease="inout",
      mark="Land", sfx=["galileo/soft_land"],
      fx=[FX("ring", anchor="feet", radius=8, width=0.8, dur=0.6, color="second"),
          FX("burst", anchor="feet", size=1.6, count=10, dur=0.6, color="main", motif="star")]),
    # rising, leaning on the planted staff: no twirl, it stays tip-down into his rest
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.45, -0.35, -0.35, 0.75),
             aim=(0.05, -1, -0.2), one_hand=True, L=HIP_L, feet=stand(0.7)), ease="inout", hold=0.2),
], notes="Passive: a fall slowed at the last moment, toes and staff tip touching down in a ring of indigo."),
    role="passive")


KIT = Kit("Galileo", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN, extras=[MOON_CATCH, SOFT_LANDING])
