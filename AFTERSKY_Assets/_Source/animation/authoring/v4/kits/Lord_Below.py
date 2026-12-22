"""The Lord Below (God Tier, Element; the bident in the right hand): ruler of the realm under the floor.

He moves like a king who never hurries: tall and cold, the bident usually low with its forks toward the earth, and
everything he does ends with something sinking. v5: staged moves, tails, recasts, contact hitstop and sound cues.
  M1   four bident hits: a level forked thrust off a long step, a rising underhand thrust from a squat, a low shadow
       arc on a full turn to the left, and a leaping two-handed stab down into the ground that sinks the target.
  Z    Six Seeds Eaten Below: he weighs six garnet seeds in his palm, flicks them in a wide backhand fan, points the
       forks and closes his fist on the last | recast on hit: The Kept Seed (flicked off the thumb) | tail: cold stare.
  X    Helm of the Unseen: the helm is lowered over his face, he melts into a pool of shadow, travels Below and
       bursts up through the floor in a vertical upthrust, dropping back on guard | tail: forks raised.
  C    The Narcissus Meadow: he reaches for a narcissus, stabs the forks into the earth (0.4 s crack), closes his fist
       and drags the target down; both sink in a slow turn | tail: he rises Below into a duelling stance.
  V    The Earth Gaped Open: bident raised on tiptoe, plunged in (0.8 s cracks), levered and ripped open | recast:
       The Black Horses (the phantom chariot, two whip-cracks of the bident) | tail: reined in.
  F    Where the Five Rivers Meet: kneeling with the forks in the earth while the realm rises; he names the five rivers
       with five stabs in a slow circle, steps Below (the closing toll), rises above them and the earth closes.
  Awaken  King in the Halls of the Earth: seated on an unseen throne, he offers his queen his hand; he stands, lifts
       the helm of darkness, brings it down (the change), strikes the bident's butt on the floor and winter spreads.
  Extras  ShadowPass (passive: an M1 passes through him as shadow), Garnet (upper body: a garnet grows in his crown),
       ForcedSurface (X outcome: spat out of the floor off balance).
"""
from powers_v4_lib import *  # noqa: F401,F403
import math as _m


def _rx(v, deg):
    a = _m.radians(deg)
    c, s = _m.cos(a), _m.sin(a)
    return (v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c) + tuple(v[3:])


def _wrap(a):
    return (a + 180.0) % 360.0 - 180.0


def somersault(spec, total, dt, steps=4, bump=0.35, **kw):
    """A somersault written as pitch keys (total=+360 a back flip, -360 a forward one), landing in `spec`.
    Written by hand because the library's flip= keeps its pitch offset for the rest of the clip (every later pose
    is then solved tucked and skips the floor check). The pitch climbs monotonically (the previews lerp Euler
    numbers), then a 0.012 s key writes the same rotation back at its natural angle: Roblox slerps CFrames, so
    that key is invisible. `spec` must be airborne; extra K arguments (hold, hitstop, mark, fx...) go on it."""
    lt = spec.get("lt", (0, 0, 0))
    ut = spec.get("ut", (0, 0, 0))
    hd = spec.get("head", (0, 0, 0))
    base = _wrap(lt[0] + ut[0])
    out = []
    for k in range(1, steps + 1):
        ang = total * k / steps
        s = dict(spec)
        s["lt"] = (lt[0] + ang, lt[1], lt[2])
        s["head"] = (hd[0] + 0.41 * (_wrap(lt[0] + ang + ut[0]) - base), hd[1], hd[2])
        for side in ("R", "L", "aim"):
            if s.get(side):
                s[side] = _rx(s[side], ang)
        p = s.get("lt_p", (0, 2, 0))
        s["lt_p"] = (p[0], p[1] + bump * _m.sin(_m.pi * k / steps), p[2])
        if k < steps:
            s["legs"] = TUCK
        s["air"] = True
        out.append(K(dt / steps, s, ease="linear"))
    out.append(K(0.012, spec, ease="linear", **kw))
    return out


# ---- recurring stances --------------------------------------------------------------------------------------------
# the king's guard: upright, bident held low across the body with its forks toward the floor ahead
GUARD = S(lt=(-4, 22, 0), lt_p=(0, -0.4, 0), ut=(2, -10, 0), head=(4, -10, 0),
          R=(0.35, -0.55, -0.35, 0.8), aim=(-0.25, -0.45, -1), feet=lunge("L", 0.9))
# deep in the shadow pool: folded down to the floor, cloak (arms) wrapped round the bident
SUNK = S(lt=(-30, 0, 0), lt_p=(0, -1.6, 0), ut=(-24, 0, 0), head=(-20, 0, 0), R=(0.15, -0.6, -0.45, 0.6),
         aim=(1, -0.1, 0.1), L=(0.35, -0.45, -0.35, 0.55), one_hand=True, feet=squat(0.9))

# =========================================================================================== M1: four bident hits
M1 = [
    # 1. an overhand forked thrust: bident lifted level above his head, then driven down at the chest on a cross-step
    Clip([
        K(0.15, S(lt=(10, -16, 0), lt_p=(0, -0.15, 0), ut=(10, -10, 0), head=(-6, 14, 0), R=(0.35, 0.95, 0.2, 0.9),
                  aim=(0, 0.15, -1), feet=stand(0.6))),
        K(0.08, S(lt=(-32, 34, 0), lt_p=(0, -0.95, 0), ut=(-12, 16, 0), head=(20, -24, 0), R=(0.0, 0.1, -1, 1),
                  aim=(-0.05, -0.55, -1), feet=lunge("R", 1.55)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="front", length=11, angle=24, dur=0.25, color="main"),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.35, color="main", motif="spark")]),
        K(0.18, S(lt=(-24, 28, 0), lt_p=(0, -0.85, 0), ut=(-8, 12, 0), head=(14, -20, 0), R=(0.05, 0.0, -0.95, 0.95),
                  aim=(-0.05, -0.5, -1), feet=lunge("R", 1.5)), hold=0.1),
    ], notes="An overhand forked thrust driven down at the chest from above the head, on a right cross-step."),
    # 2. the second fork rises from below: squat low, then an underhand thrust up to face height, right foot leading
    Clip([
        K(0.14, S(lt=(-22, 0, 0), lt_p=(0, -1.1, 0), ut=(-10, 14, 0), head=(18, 0, 0), R=(0.5, -0.85, 0.1, 0.85),
                  aim=(0, -0.55, -1), feet=squat(1.0))),
        K(0.09, S(lt=(6, 28, 0), lt_p=(0, -0.35, 0), ut=(8, 20, 0), head=(-6, -20, 0), R=(-0.1, 0.4, -0.95, 1),
                  aim=(0, 0.55, -1), feet=lunge("R", 1.5)),
          snap=0.22, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=120, tilt=80, spin=1, width=1.0, dur=0.22, color="second"),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.35, color="main", motif="spark")]),
        K(0.16, S(lt=(2, 22, 0), lt_p=(0, -0.45, 0), ut=(4, 16, 0), R=(0, 0.25, -0.9, 0.95), aim=(0, 0.45, -1),
                  feet=lunge("R", 1.4)), hold=0.1),
    ], notes="From a squat, an underhand thrust that rises to face height on a right step."),
    # 3. the shadow arc: a full turn to his left with the bident out one-handed at knee height, body tilted into it
    Clip([
        K(0.12, S(lt=(-4, -40, -8), lt_p=(0, -0.6, 0), ut=(0, -24, 0), R=(0.9, -0.3, 0.35, 1), aim=(1, -0.35, 0.4),
                  L=(-0.6, 0.2, -0.6, 0.8), one_hand=True, feet=wide(1.0)),
          fx=[FX("slash", anchor="root", radius=12, arc=340, tilt=-6, spin=1, width=2.0, dur=0.34, color="second",
                 particles=True, delay=0.05)]),
        K(0.28, S(lt=(-14, 20, 14), lt_p=(0, -1.0, 0), ut=(-6, 10, 0), R=(0.9, -0.45, -0.4, 1), aim=(0.8, -0.5, -0.5),
                  L=(-0.9, 0.3, 0.3, 0.9), one_hand=True, feet=wide(1.1, 0.2)), spin=360, hit=(-0.18, 0.04),
          mark="ComboWindow@+0.1"),
        K(0.08, S(lt=(-16, 34, 16), lt_p=(0, -1.05, 0), ut=(-6, 16, 0), R=(0.3, -0.5, -0.9, 1), aim=(-0.2, -0.5, -1),
                  L=(-0.95, 0.35, 0.2, 0.9), one_hand=True, feet=wide(1.1, 0.2)), hitstop=0.05,
          fx=[FX("burst", anchor="front", dist=5, size=1.4, count=12, dur=0.5, color="main", motif="spark"),
              FX("ring", anchor="feet", radius=9, dur=0.45, width=1.0, color="dark")]),
        K(0.14, S(lt=(-10, 28, 10), lt_p=(0, -0.85, 0), ut=(-4, 12, 0), R=(0.35, -0.6, -0.8, 0.95),
                  aim=(-0.1, -0.6, -1), L=(-0.8, 0.1, 0.25, 0.85), one_hand=True, feet=wide(1.05, 0.2)), hold=0.08),
    ], notes="A full turn to the left, the bident out one-handed at knee height: the shadow arc."),
    # 4. the sinking stab: a hop with the bident lifted point-down over his head, plunged into the ground in front
    Clip([
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, 1.4, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.15, 1, -0.2, 0.9),
                  aim=(0, -0.6, -0.8), feet=air(0.5, 0.8), air=True), tremble=1.0, hold=0.06),
        K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -1.5, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.1, -0.5, -0.9, 0.95),
                  aim=(0, -1, -0.35), feet=kneel("R")),
          ease="in", hitstop=0.12, hit=True, mark="Impact", sfx=["lord_below/sink"],
          fx=[FX("cracks", anchor="front", dist=4, radius=10, dur=1.2, color="second"),
              FX("ring", anchor="front", dist=4, radius=10, dur=0.5, width=1.6, color="main"),
              FX("burst", anchor="front", dist=4, size=2.0, count=20, dur=0.6, color="main", motif="spark"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.2, S(lt=(-30, 0, 0), lt_p=(0, -1.45, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.1, -0.55, -0.85, 0.95),
                 aim=(0, -1, -0.3), feet=kneel("R")), hold=0.22, tremble=0.6),
    ], notes="A hop, the bident lifted point-down, plunged into the ground from one knee (target sunk, 0.3 s slow)."),
]

# =========================================================================================== Z: Six Seeds Eaten Below
# Stage 1 (lock 1.15 s): the seeds glint in his palm (the warning), the arm cocked across his chest, the six-seed
# backhand fan (50 studs), the forks turned on where they stuck, the last seed kept in his closed fist.
# Recast, on hit (0.6 s): The Kept Seed - the fist opens and flicks that seed at the target carrying the most seeds
# (it can complete six: Bound Below). Skip it and he keeps the seed (and the 20% refund).
Z = Move(
    tap=Clip([
        # he weighs six seeds in his open left palm, the bident upright at his right side
        K(0.25, S(lt=(4, 30, 0), lt_p=(0, -0.35, 0), ut=(4, 10, 0), head=(-18, -20, 0), R=(0.5, -0.45, 0.05, 0.72),
                  aim=(0.2, 0.9, -0.35), L=(0.1, 0.25, -0.75, 0.6), lw=(20, 0, 0), one_hand=True, feet=stand(0.7)),
          ease="inout", label="gather", hold=0.15, tremble=0.8, sfx=["lord_below/seed_glint"],
          fx=[FX("charge", anchor="hand_l", size=1.8, dur=0.4, color="main"),
              FX("burst", anchor="hand_l", size=0.6, count=6, dur=0.5, color="main", motif="star")]),
        # cocked across the chest: the seeds held at his right shoulder, body wound to the right
        K(0.16, S(lt=(-4, -24, 0), lt_p=(0, -0.55, 0), ut=(-2, -40, 0), head=(4, 34, 0), R=(0.5, -0.5, 0.2, 0.72),
                  aim=(0.2, 0.9, -0.35), L=(0.75, 0.25, -0.15, 0.55), one_hand=True, feet=lunge("L", 1.2)),
          ease="inout"),
        # the flick: a wide backhand fan, arm flung out to the left, six seeds leaving one after another
        K(0.08, S(lt=(-10, 20, 0), lt_p=(0, -0.62, 0), ut=(2, 40, 0), head=(4, -36, 0), R=(0.5, -0.45, 0.15, 0.72),
                  aim=(0.2, 0.9, -0.35), L=(-0.85, 0.12, -0.55, 0.95), lw=(-40, 0, 0), one_hand=True, feet=lunge("L", 1.45)),
          snap=0.22, hitstop=0.12, hit=True, mark="Release", label="release", sfx=["lord_below/seed_flick"],
          fx=[FX("cone", anchor="front", length=50, angle=40, dur=0.45, color="main"),
              FX("projectile", anchor="hand_l", size=2.8, range=50, speed=150, color="main", trail=True),
              FX("projectile", anchor="hand_l", size=2.8, range=50, speed=150, color="main", delay=0.04),
              FX("projectile", anchor="hand_l", size=2.8, range=50, speed=150, color="main", delay=0.08),
              FX("projectile", anchor="hand_l", size=2.8, range=50, speed=150, color="core", delay=0.12),
              FX("projectile", anchor="hand_l", size=2.8, range=50, speed=150, color="main", delay=0.16),
              FX("projectile", anchor="hand_l", size=2.8, range=50, speed=150, color="main", delay=0.2),
              FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.4, color="main", motif="spark")]),
        # he turns the forks on where they stuck: a short, cold one-handed point of the bident
        K(0.2, S(lt=(-14, 4, 0), lt_p=(0, -0.6, 0), ut=(-4, -2, 0), head=(6, 0, 0), R=(0.35, -0.1, -0.9, 0.92),
                 aim=(0, -0.05, -1), L=(-0.7, -0.2, -0.3, 0.8), one_hand=True, feet=lunge("L", 1.4)), snap=0.1,
          sfx=["lord_below/seed_stick"],
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=24, dur=1.6, color="main", motif="star"),
              FX("ring", anchor="front", dist=30, radius=8, dur=0.6, width=1.0, color="accent")]),
        # the last seed, kept: the left fist closes and comes to his chest
        K(0.18, S(lt=(-6, 8, 0), lt_p=(0, -0.5, 0), ut=(0, 6, 0), head=(0, -6, 0), R=(0.45, -0.5, -0.4, 0.8),
                  aim=(-0.1, -0.5, -0.9), L=(0.3, -0.05, -0.55, 0.45), lw=(10, 0, 0), one_hand=True,
                  feet=lunge("L", 1.2)), ease="inout"),
        Cut("The Kept Seed", window=0.6, on_hit=True,
            strike=strike("line", knock="none", power=3, reach=50, width=3),
            notes="Hit-confirm (0.6 s): the closed fist opens and flicks the seed he kept at the target carrying the "
                  "most seeds: it can complete six (Bound Below)."),
        # the fist drawn back past his ear...
        K(0.12, S(lt=(4, -16, 0), lt_p=(0, -0.45, 0), ut=(6, -14, 0), head=(-4, 16, 0), R=(0.45, -0.5, -0.35, 0.8),
                  aim=(-0.1, -0.5, -0.9), L=(0.15, 0.55, 0.3, 0.55), lw=(20, 0, 0), one_hand=True,
                  feet=lunge("L", 1.2)), ease="inout"),
        # ...and the seed flicked straight off the thumb, arm stabbed out at the target
        K(0.07, S(lt=(-16, 14, 0), lt_p=(0, -0.62, 0), ut=(-6, 12, 0), head=(6, -12, 0), R=(0.45, -0.55, -0.3, 0.8),
                  aim=(-0.1, -0.5, -0.9), L=(-0.05, 0.12, -1, 0.95), lw=(-50, 0, 0), one_hand=True,
                  feet=lunge("L", 1.5)), snap=0.2, hit=True, mark="Release", hitstop=0.06, payoff=True,
          sfx=["lord_below/seed_flick", SFX("lord_below/bound", delay=0.3)],
          fx=[FX("projectile", anchor="hand_l", size=3.2, range=50, speed=170, color="core", trail=True),
              FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.3, color="core", motif="star")]),
        K(0.16, S(lt=(-12, 12, 0), lt_p=(0, -0.58, 0), ut=(-4, 10, 0), head=(4, -10, 0), R=(0.45, -0.55, -0.3, 0.8),
                  aim=(-0.1, -0.5, -0.9), L=(-0.1, 0.05, -0.95, 0.9), lw=(-30, 0, 0), one_hand=True,
                  feet=lunge("L", 1.45)), hold=0.1),
        Tail("The bident tips down to the earth; he straightens, cold, watching the seeds glint on them."),
        K(0.4, S(lt=(2, 12, 0), lt_p=(0, -0.4, 0), ut=(4, 8, 0), head=(-4, -8, 0), R=(0.45, -0.55, -0.35, 0.8),
                 aim=(-0.2, -0.6, -0.9), L=(-0.25, -0.75, 0.05, 0.8), one_hand=True, feet=stand(0.75)),
          ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=26, size=4.0, count=30, dur=1.8, color="core", motif="spark")]),
    ], notes="Weighs six seeds, cocks his arm, flicks them in a wide backhand fan, points, closes his fist on the last "
             "(stage 1, 1.15 s); recast on hit: The Kept Seed, flicked off the thumb; tail: the bident tipped down."),
    strike=strike("cone", knock="none", power=8, reach=50, angle=40),
    # hold: a whole pomegranate cracked on the ground: a 15-stud burst of juice plants 3 seeds (no damage of its own)
    release_strike=strike("circle", knock="none", power=0, radius=15, damage=False),
    hold_fx=[FX("charge", anchor="hand_l", size=2.2, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=15, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Helm of the Unseen
# One committed stage (lock 1.3 s): the helm lifted and closed over his face (the warning), he melts into the floor
# and travels Below (the ripple), then bursts up in a vertical upthrust that launches everyone within 10 studs and
# drops straight back to the floor on guard. Tail: forks raised at the enemies still in the air.
# (A player-timed surface - sink, then press X again - would need a stage with no hit; see the plan's notes.)
X = Move(
    tap=Clip([
        # the helm is lifted over his head in his left hand
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.45, -0.45, -0.1, 0.72),
                  aim=(0, 1, 0), L=(-0.1, 0.95, 0.1, 0.85), one_hand=True, feet=stand(0.65)), ease="inout",
          fx=[FX("charge", anchor="head", size=2.0, dur=0.4, color="second")]),
        # ...and closed down over his face
        K(0.12, S(lt=(-2, 0, 0), lt_p=(0, -0.35, 0), ut=(-6, 0, 0), head=(-14, 0, 0), R=(0.45, -0.45, -0.1, 0.72),
                  aim=(0, 1, 0), L=(0.2, 0.45, -0.35, 0.42), one_hand=True, feet=stand(0.65)), snap=0.15,
          sfx=["lord_below/helm_close"],
          fx=[FX("burst", anchor="head", size=1.6, count=16, dur=0.5, color="second", motif="drop"),
              FX("flash", intensity=0.2, dur=0.12, color="second")]),
        # he melts down into a pool of violet-black shadow
        K(0.22, SUNK, ease="in", mark=["IFrameStart", "VFX_Sink"], sfx=["lord_below/sink"],
          fx=[FX("zone", anchor="feet", radius=6, dur=1.0, color="dark"),
              FX("ring", anchor="feet", radius=8, dur=0.6, width=1.2, color="accent"),
              FX("burst", anchor="feet", size=2.2, count=20, dur=0.7, color="dark", motif="drop")]),
        # travelling Below under the ripple: coiled, trembling with the rise to come
        K(0.1, tweak(SUNK, lt_p=(0, -1.7, 0.3), ut=(-28, 0, 0)), ease="inout", label="gather", hold=0.25,
          tremble=1.6, sfx=["lord_below/below_hum"],
          fx=[FX("trail", anchor="feet", dur=0.5, width=3.0, afterimages=0, color="dark")]),
        # the upthrust: out of the floor straight up, both hands on the bident, forks at the sky
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.1, 0.95, -0.25, 0.95),
                 aim=(0, 1, -0.15), feet=air(0.3, 0.2), legs=DIVE_AIR, air=True),
          snap=0.15, tier="Heavy", hit=True, mark=["IFrameEnd", "VFX_Surface"], label="release",
          sfx=["lord_below/surface"],
          fx=[FX("pillar", anchor="feet", radius=5, height=40, dur=0.6, color="main"),
              FX("burst", anchor="root", size=3.0, count=34, dur=0.8, color="main", motif="spark"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=2.0, color="accent"),
              FX("debris", anchor="feet", count=14, size=1.6, dur=1.0),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he drops straight back to the floor in a low guard, forks up at the launched enemies
        K(0.17, S(lt=(-12, 18, 0), lt_p=(0, -1.0, 0), ut=(-2, -8, 0), head=(-14, -8, 0), R=(0.25, 0.3, -0.85, 0.9),
                  aim=(0, 0.75, -0.65), feet=lunge("L", 1.3)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.4, width=1.0, color="dark"),
              FX("slash", anchor="root", radius=7, arc=200, tilt=88, spin=1, width=1.2, dur=0.3, color="second")]),
        Tail("On guard, forks raised at the enemies still in the air, the helm's crest smoking."),
        K(0.3, S(lt=(-6, 18, 0), lt_p=(0, -0.65, 0), ut=(0, -8, 0), head=(-16, -8, 0), R=(0.25, 0.4, -0.8, 0.9),
                 aim=(0, 0.85, -0.55), feet=lunge("L", 1.2)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=2.6, count=18, dur=1.4, color="main", motif="star")]),
        K(0.3, S(lt=(2, 10, 0), lt_p=(0, -0.35, 0), ut=(4, -4, 0), head=(-6, -4, 0), R=(0.45, -0.45, -0.1, 0.75),
                 aim=(0, 1, 0), L=(-0.3, -0.8, 0.1, 0.85), one_hand=True, feet=stand(0.7)), ease="inout", hold=0.2),
    ], notes="Helm lowered over his face, he melts into shadow, travels Below, bursts up in a vertical upthrust and "
             "drops back on guard (stage 1, 1.3 s); tail: forks raised, then upright."),
    strike=strike("circle", knock="up", power=10, radius=10),
    motion=dash("VFX_Sink", "VFX_Surface", 45),
    # hold: the helm worn above ground (invisible beyond 15 studs, faster): no sinking travel, no upthrust damage
    release_strike=strike("circle", knock="none", power=0, radius=10, damage=False),
    release_motion=False,
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="dark"),
             FX("zone", anchor="feet", radius=6, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== C: The Narcissus Meadow
# Stage 1 (lock 1.35 s): he reaches for a narcissus 12 studs away (40 if Bound Below), stabs the forks into the earth
# (the crack runs out: 0.4 s warning), closes his fist and drags the target down (0.5 s stun), and both sink.
# Tail: Below, on dark glass, he rises into the duelling stance.
C = Move(
    tap=Clip([
        # he reaches out for a flower 12 studs away, palm down, bident drawn back low
        K(0.25, S(lt=(-16, -14, 0), lt_p=(0, -0.5, 0), ut=(-8, -4, 0), head=(-10, 10, 0), R=(0.55, -0.45, 0.45, 0.8),
                  aim=(0.2, -0.4, 1), L=(-0.1, -0.2, -1, 0.95), lw=(30, 0, 0), one_hand=True, feet=lunge("L", 1.2)),
          ease="inout", hold=0.1, sfx=["lord_below/narcissus"],
          fx=[FX("ring", anchor="front", dist=12, radius=5, dur=1.2, width=0.8, color="main"),
              FX("burst", anchor="front", dist=12, size=1.6, count=14, dur=1.2, color="main", motif="petal")]),
        # the forks stabbed into the earth at his side: the crack runs out to the flower (0.4 s)
        K(0.2, S(lt=(-22, -8, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-6, 8, 0), R=(0.55, -0.85, -0.2, 0.95),
                 aim=(0.1, -1, -0.15), L=(-0.1, -0.15, -1, 0.95), lw=(30, 0, 0), one_hand=True, feet=lunge("L", 1.35)),
          snap=0.12, label="gather", hold=0.23, tremble=1.4, sfx=["lord_below/ground_tear"],
          fx=[FX("cracks", anchor="front", dist=12, radius=8, dur=1.4, color="second"),
              FX("tether", anchor="front", dist=12, width=0.7, dur=0.5, color="second"),
              FX("shake", intensity=0.25, dur=0.3)]),
        # the fist closes and he yanks it to his hip, dropping to a knee: the ground swallows them
        K(0.1, S(lt=(18, -30, 6), lt_p=(0, -1.4, 0), ut=(16, -20, 0), head=(-18, 16, 0), R=(0.55, -0.85, -0.2, 0.95),
                 aim=(0.1, -1, -0.15), L=(-0.5, -0.45, 0.75, 0.9), lw=(-10, 0, 0), one_hand=True, feet=kneel("R")),
          ease="in", tier="Heavy", hit=True, mark=["GrabStart", "IFrameStart@+0.05"], label="release",
          sfx=["lord_below/drag_under"],
          fx=[FX("tether", anchor="front", dist=12, width=1.4, dur=0.6, hand=True, color="second"),
              FX("burst", anchor="front", dist=12, size=2.8, count=30, dur=1.2, color="main", motif="petal"),
              FX("ring", anchor="front", dist=12, radius=7, dur=0.5, width=1.4, color="accent"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # both sink: a slow turn to the left as the meadow closes over them
        K(0.4, S(lt=(-12, 0, 0), lt_p=(0, -1.6, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(0.6, -0.2, -0.2, 0.75),
                 aim=(0.2, 1, 0), L=(-0.7, -0.2, -0.2, 0.75), one_hand=True, feet=squat(0.95)), spin=360,
          ease="inout", mark=["Teleport", "IFrameEnd", "GrabEnd"],
          fx=[FX("darken", intensity=0.45, dur=3.0),
              FX("zone", anchor="feet", radius=14, dur=2.8, runes=True, color="accent"),
              FX("burst", anchor="root", size=2.4, count=20, dur=1.4, color="main", motif="petal", delay=-0.2)]),
        Tail("Below, on dark glass: he rises into the duel, bident levelled at the one he took."),
        K(0.35, S(lt=(-10, -26, 0), lt_p=(0, -0.7, 0), ut=(-6, -18, 0), head=(8, 30, 0), R=(0.45, -0.05, -0.85, 0.85),
                  aim=(0, 0.08, -1), feet=lunge("R", 1.4)), ease="inout", hold=0.55, tremble=0.5,
          sfx=["lord_below/duel_glass"],
          fx=[FX("zone", anchor="feet", radius=12, dur=2.2, dome=True, color="dark"),
              FX("burst", anchor="root", size=3.0, count=24, dur=1.8, color="second", motif="drop")]),
    ], notes="Reaches for a narcissus, stabs the earth (0.4 s crack), closes his fist and drags the target down; both "
             "sink in a slow turn (stage 1, 1.35 s); tail: he rises Below into the duel."),
    strike=strike("point", knock="pull", power=8, centre=12, radius=5),
    # hold: a pale narcissus planted within 40 studs for 8 s (a trap arming: the drag comes when someone touches it)
    release_strike=strike("point", knock="none", power=0, centre=40, radius=3, damage=False),
    hold_fx=[FX("burst", anchor="front", dist=12, size=1.2, count=6, dur=0.4, loop=True, color="main", motif="petal"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Earth Gaped Open
# Stage 1 (lock 1.45 s): bident raised on tiptoe, driven point-first into the earth (the cracks run 60 studs: the
# 0.8 s warning), levered, then ripped up: the earth gapes 0.8 s after the cracks and starts to pull (4 studs/s).
# Recast (0.7 s): The Black Horses - he steps into the phantom chariot and cracks the bident twice; the four horses
# gallop the rim kicking everyone they pass toward the chasm. Skip it and the rift pulls alone while he is free.
V = Move(
    tap=Clip([
        # on his toes, bident raised high in both hands, forks pointed straight down at the earth
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.2, 0.95, -0.3, 0.9),
                  aim=(0, -1, -0.3), feet=tiptoe(0.6)), ease="inout", label="gather", hold=0.12, tremble=1.8,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.4, color="main")]),
        # driven point-first into the floor from a deep crouch: the cracks run out along the line
        K(0.12, S(lt=(-34, 0, 0), lt_p=(0, -1.3, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.1, -0.55, -0.85, 0.95),
                  aim=(0, -1, -0.3), feet=squat(1.05)), ease="in", hitstop=0.06, label="release", mark="VFX_Rift",
          sfx=["lord_below/rift_groan"],
          fx=[FX("ring", anchor="front", dist=3, radius=12, dur=0.5, width=2.0, color="main"),
              FX("cracks", anchor="front", dist=30, radius=30, dur=1.2, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # leaning his weight on the shaft, levering the earth apart
        K(0.2, S(lt=(-24, 10, 0), lt_p=(0, -1.15, 0), ut=(-10, 8, 0), head=(10, -6, 0), R=(0.2, -0.5, -0.8, 0.95),
                 aim=(0.1, -1, -0.2), feet=squat(1.1)), ease="inout", hold=0.45, tremble=1.6),
        # ripped up and out to the right: the rift tears open along the line, petals tumbling in
        K(0.1, S(lt=(6, -40, 0), lt_p=(0, -0.45, 0), ut=(8, -26, 0), head=(-6, 30, 0), R=(0.9, 0.5, 0.15, 0.95),
                 aim=(0.7, 0.7, 0.1), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("cracks", anchor="front", dist=30, radius=32, dur=2.4, color="main"),
              FX("spikes", anchor="front", dist=4, pattern="line", length=60, count=10, height=9, dur=1.2,
                 color="main"),
              FX("debris", anchor="front", dist=20, count=22, size=2.2, dur=1.4),
              FX("burst", anchor="front", dist=26, size=4.0, count=34, dur=1.6, color="second", motif="petal"),
              FX("shake", intensity=0.7, dur=0.4)]),
        K(0.1, S(lt=(4, -32, 0), lt_p=(0, -0.5, 0), ut=(6, -20, 0), head=(-4, 24, 0), R=(0.85, 0.4, 0.15, 0.92),
                 aim=(0.6, 0.75, 0.15), feet=lunge("L", 1.25)), ease="inout"),
        Cut("The Black Horses", window=0.7,
            strike=strike("line", knock="pull", power=6, reach=60, width=24),
            notes="Step into the phantom chariot and crack the bident twice: the four black horses gallop the rim, "
                  "kicking everyone they pass toward the chasm."),
        # into the phantom chariot: reins hauled in the left hand, bident raised behind like a whip
        K(0.26, S(lt=(16, 10, 0), lt_p=(0, -0.55, 0), ut=(10, 6, 0), head=(-6, -6, 0), R=(0.45, 0.9, 0.35, 0.92),
                  aim=(0.2, 0.5, 1), L=(-0.1, -0.3, -1, 0.85), one_hand=True, feet=wide(1.05, 0.3)), ease="inout",
          hold=0.08, sfx=["lord_below/hooves"],
          fx=[FX("hero", shape="beast", species="horse", anchor="front", dist=30, size=22, strike=0.3, dur=3.2,
                 color="dark", color2="accent")]),
        # first crack of the bident: the four horses break into a gallop round the rim
        K(0.1, S(lt=(-10, -6, 0), lt_p=(0, -0.7, 0), ut=(-8, -6, 0), head=(6, 0, 0), R=(0.3, -0.1, -1, 0.95),
                 aim=(0.1, -0.5, -1), L=(-0.1, -0.15, 0.6, 0.85), one_hand=True, feet=wide(1.05, 0.3)),
          snap=0.2, hitstop=0.1, hit=True, sfx=["lord_below/whip"],
          fx=[FX("ring", anchor="front", dist=30, radius=30, dur=0.8, width=2.0, color="accent"),
              FX("burst", anchor="front", dist=14, size=2.6, count=20, dur=0.9, color="dark", motif="drop")]),
        K(0.16, S(lt=(14, 14, 0), lt_p=(0, -0.55, 0), ut=(10, 8, 0), R=(0.5, 0.85, 0.4, 0.92), aim=(0.3, 0.4, 1),
                  L=(-0.1, -0.2, 0.5, 0.85), one_hand=True, feet=wide(1.05, 0.3))),
        # second crack, harder, leaning far over the rim
        K(0.1, S(lt=(-18, -14, 0), lt_p=(0, -0.8, 0), ut=(-10, -10, 0), head=(10, 4, 0), R=(0.4, -0.3, -1, 0.95),
                 aim=(0.2, -0.7, -0.9), L=(-0.15, -0.1, 0.55, 0.85), one_hand=True, feet=wide(1.1, 0.3)),
          snap=0.25, hitstop=0.14, hit=True, sfx=["lord_below/whip"],
          fx=[FX("ring", anchor="front", dist=30, radius=34, dur=0.9, width=2.6, color="main"),
              FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=1.2, color="second", motif="petal"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.12, S(lt=(-12, -10, 0), lt_p=(0, -0.72, 0), ut=(-6, -6, 0), head=(6, 2, 0), R=(0.4, -0.35, -0.9, 0.9),
                  aim=(0.2, -0.7, -0.9), L=(-0.15, -0.1, 0.5, 0.8), one_hand=True, feet=wide(1.1, 0.3)), hold=0.05),
        Tail("He reins in, leaning back, the bident lifted while the horses circle the chasm."),
        K(0.35, S(lt=(20, 6, 0), lt_p=(0, -0.6, 0), ut=(12, 4, 0), head=(-10, 0, 0), R=(0.35, 0.95, -0.2, 0.9),
                  aim=(0.1, 1, -0.3), L=(-0.15, -0.1, 0.4, 0.7), one_hand=True, feet=wide(1.05, 0.35)),
          ease="inout", hold=0.6, tremble=0.6,
          fx=[FX("zone", anchor="front", dist=30, radius=30, dur=2.6, color="main"),
              FX("burst", anchor="front", dist=30, size=5.0, count=34, dur=2.0, color="second", motif="petal")]),
    ], notes="Bident raised on tiptoe, plunged into the earth (0.8 s cracks), levered and ripped open (stage 1, "
             "1.45 s); recast: The Black Horses, the chariot and two whip-cracks; tail: reined in."),
    strike=strike("line", knock="pull", power=10, reach=60, width=10),
    # hold: the chasm slammed shut, catching everyone within 12 studs of the edge in the seam (tier 4, root 1 s)
    release_strike=strike("line", knock="down", power=6, reach=60, width=24),
    hold_fx=[FX("cracks", anchor="front", dist=30, radius=20, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="main")],
)


# =========================================================================================== F: Where the Five Rivers Meet
def _river(stab_r, stab_aim, lt, lt_p, ut, head, feet, fx_color, motif):
    """One river named: a slow fifth of a turn into a one-handed stab at the ground in a new direction. The feet keep
    their layout through the turn (a foot changing places mid-spin drags through the floor)."""
    return [
        K(0.3, S(lt=lt, lt_p=lt_p, ut=ut, head=head, R=stab_r, aim=stab_aim, L=(-0.85, 0.2, 0.25, 0.85),
                 one_hand=True, feet=feet), spin=72, ease="inout"),
        K(0.1, S(lt=(lt[0] - 10, lt[1], lt[2]), lt_p=(lt_p[0], lt_p[1] - 0.25, lt_p[2]), ut=(ut[0] - 8, ut[1], ut[2]),
                 head=head, R=(stab_r[0], stab_r[1] - 0.3, stab_r[2], 0.95), aim=(stab_aim[0], stab_aim[1] - 0.4,
                                                                                  stab_aim[2]),
                 L=(-0.9, 0.35, 0.3, 0.9), one_hand=True, feet=feet), snap=0.18, hitstop=0.1, hit=True, hold=0.04,
          sfx=["lord_below/river_rush"],
          fx=[FX("cracks", anchor="front", dist=36, radius=44, dur=2.4, color=fx_color),
              FX("burst", anchor="front", dist=22, size=3.0, count=22, dur=1.4, color=fx_color, motif=motif),
              FX("shake", intensity=0.3, dur=0.2)]),
    ]


# Committed under super armour (i-frames while he steps Below): the 1.5 s windup (kneeling, violet cracks split 120
# studs, the realm rises as he stands), the five rivers named in a slow circle (each glows 0.8 s before it flows),
# the step Below; the closing marker tolls 1.2 s before the earth closes (Ultimate). Tail: he stands and looks over it.
F = Move(
    tap=Clip([
        # he kneels and drives the forks into the earth with both hands: violet cracks split 120 studs
        K(0.5, S(lt=(-12, 0, 0), lt_p=(0, -1.6, 0), ut=(-10, 0, 0), head=(-16, 0, 0), R=(0.1, -0.2, -0.75, 0.85),
                 aim=(0, -1, -0.1), feet=kneel("R")), ease="inout", hold=0.4, tremble=1.0, label="gather",
          mark="SuperArmorStart", sfx=["lord_below/rift_groan"],
          fx=[FX("darken", intensity=0.65, dur=8.0),
              FX("cracks", anchor="feet", radius=60, dur=2.4, color="accent"),
              FX("field", anchor="feet", radius=120, dur=7.5, color="dark"),
              FX("charge", anchor="tip", size=4.0, dur=1.2, color="accent")]),
        # the realm rises (1.5 s): he stands slowly, arms opening, the black sun hanging above
        K(0.6, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.9, 0.1, -0.1, 0.85),
                 aim=(0.05, 1, 0), L=(-0.9, 0.2, -0.1, 0.9), one_hand=True, feet=wide(0.95)), ease="inout",
          hold=0.1, label="release",
          fx=[FX("lift", anchor="feet", radius=60, count=34, dur=2.0, color="accent"),
              FX("burst", anchor="head", dist=0, size=8.0, count=20, dur=2.0, color="dark", motif="star"),
              FX("ring", anchor="feet", radius=120, dur=1.2, width=3.0, color="accent")]),
        # the five rivers, named one by one as he turns a slow circle: fire, wailing, woe, oaths, forgetting
        *_river((0.5, -0.5, -0.8, 0.95), (0.2, -0.7, -0.7), (-14, 0, 0), (0, -0.55, 0), (-6, 0, 0), (6, 0, 0),
                wide(1.0, 0.25), "main", "ember"),
        *_river((0.6, -0.2, -0.8, 0.95), (0.3, -0.5, -0.8), (-8, 20, 6), (0, -0.4, 0), (-2, 10, 0), (0, -20, 0),
                wide(0.95, -0.2), "second", "smoke"),
        *_river((0.4, -0.6, -0.7, 0.95), (0, -0.85, -0.5), (-26, -10, 0), (0, -1.0, 0), (-10, -6, 0), (14, 0, 0),
                wide(1.15, 0.1), "accent", "drop"),
        *_river((0.7, -0.3, -0.6, 0.95), (0.4, -0.6, -0.7), (-10, -20, -6), (0, -0.6, 0), (-4, -14, 0), (4, 24, 0),
                wide(1.05, -0.25), "dark", "shard"),
        *_river((0.5, -0.4, -0.85, 0.95), (0.1, -0.6, -0.8), (-16, 6, 0), (0, -0.7, 0), (-6, 4, 0), (8, -6, 0),
                wide(1.0, 0.3), "core", "star"),
        # he steps Below, anywhere inside his realm: the closing marker tolls (1.2 s before the earth closes)
        K(0.28, SUNK, ease="in", mark=["Teleport", "IFrameStart"], sfx=["lord_below/sink", "lord_below/closing_toll"],
          fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=0.8, color="dark", motif="drop"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.4, color="accent"),
              FX("zone", anchor="feet", radius=60, dur=1.2, runes=True, color="accent")]),
        K(0.1, tweak(SUNK, lt_p=(0, -1.7, 0)), hold=0.15, tremble=1.2),
        # and rises out of the floor above them all, bident lifted point-down in both hands
        K(0.5, S(lt=(14, 0, 0), lt_p=(0, 3.6, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.15, 0.95, -0.3, 0.9),
                 aim=(0, -0.7, -0.7), feet=air(0.4, 1.0), legs=TUCK, air=True),
          ease="out", mark=["VFX_Rise", "IFrameEnd"], hold=0.3, tremble=1.6,
          fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=12, size=90, strike=0.47, dur=3.0,
                 color="dark", color2="accent"),
              FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="accent"),
              FX("flash", intensity=0.3, dur=0.2, color="accent")]),
        # the earth closes over everyone: the bident buried from the air, down on one knee
        K(0.07, S(lt=(-10, 0, 0), lt_p=(0, 2.2, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.12, 0.35, -0.85, 0.95),
                  aim=(0, -0.9, -0.4), feet=air(0.4, 0.7), air=True), ease="in"),
        K(0.1, S(lt=(-40, 0, 0), lt_p=(0, -1.6, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.1, -0.55, -0.9, 0.95),
                 aim=(0, -1, -0.3), feet=kneel("L")),
          ease="in", hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.3"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=60, dur=1.0, width=6.0, count=4, color="accent"),
              FX("pillar", anchor="front", dist=4, radius=12, height=140, sky=True, dur=0.9, color="dark"),
              FX("cracks", anchor="feet", radius=60, dur=2.4, color="main"),
              FX("debris", anchor="front", dist=6, count=26, size=2.6, dur=1.8),
              FX("burst", anchor="front", dist=4, size=9.0, count=55, dur=1.2, color="accent", motif="shard"),
              FX("zone", anchor="feet", radius=60, dur=2.6, dome=True, color="dark"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -1.55, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.1, -0.55, -0.88, 0.95),
                 aim=(0, -1, -0.3), feet=kneel("L")), hold=0.4, tremble=0.8),
        Tail("He stands, leaves the bident upright beside him and looks over the closed earth."),
        K(0.5, S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 4, 0), head=(-8, -10, 0), R=(0.55, -0.3, -0.1, 0.75),
                 aim=(0, 1, 0), L=(-0.3, -0.85, 0.15, 0.9), one_hand=True, feet=stand(0.7)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="shard")]),
    ], notes="Kneels with the forks in the earth, stands as the realm rises (1.5 s), names five rivers in a slow "
             "circle, steps Below (the closing toll), rises above them and buries the bident; tail: he stands."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=60),
    # hold: the river of forgetting alone; the closing strike drags the lowest-health enemy into a 4 s duel
    release_strike=strike("circle", knock="pull", power=6, at="VFX_Ultimate", radius=60),
    motion=teleport("Teleport", 20),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="dark"),
             FX("cracks", anchor="feet", radius=40, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # seated on an unseen throne, the bident upright at his side, head bowed
    K(0.6, S(lt=(-2, 0, 0), lt_p=(0, -1.15, 0), ut=(2, 0, 0), head=(-20, 0, 0), R=(0.7, -0.35, -0.15, 0.75),
             aim=(0, 1, -0.05), L=(-0.5, -0.6, -0.5, 0.6), one_hand=True, feet=stand(0.7), legs=SEATED),
      ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.5, dur=8.0), FX("aura", anchor="root", size=1.6, dur=2.0, color="second")]),
    # he offers his left hand to the queen beside him, palm up; the meadow above greys
    K(0.6, S(lt=(4, 10, 0), lt_p=(0, -1.15, 0), ut=(4, 16, 0), head=(-2, 34, 0), R=(0.7, -0.35, -0.15, 0.75),
             aim=(0, 1, -0.05), L=(-0.95, 0.05, -0.35, 0.95), lw=(30, 0, 0), one_hand=True, feet=stand(0.7),
             legs=SEATED), ease="inout", hold=0.6, sfx=["lord_below/narcissus"],
      fx=[FX("burst", anchor="hand_l", size=1.6, count=14, dur=1.6, color="main", motif="snow"),
          FX("ring", anchor="feet", radius=14, dur=1.2, width=1.0, color="core")]),
    # he leans forward to rise from the throne, feet drawn under him...
    K(0.4, S(lt=(-26, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.6, -0.35, -0.3, 0.75),
             aim=(0, 1, -0.05), L=(-0.4, 0.3, -0.4, 0.6), one_hand=True, feet=stand(0.7)), ease="inout"),
    # ...and stands, the helm of darkness lifted over his head in his left hand
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.6, -0.4, -0.15, 0.72),
             aim=(0, 1, -0.05), L=(-0.1, 0.95, 0.15, 0.9), one_hand=True, feet=stand(0.65)),
      ease="inout", hold=0.5, tremble=1.0, mark="VFX_Windup", sfx=["lord_below/garnet"],
      fx=[FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=14, strike=0.65, dur=4.5,
             color="accent", color2="main"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="main"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="main")]),
    # the change: the helm is brought down over his face
    K(0.14, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-16, 0, 0), R=(0.6, -0.4, -0.15, 0.72),
              aim=(0, 1, -0.05), L=(0.2, 0.45, -0.35, 0.42), one_hand=True, feet=stand(0.65)), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"], sfx=["lord_below/helm_close"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=0.9, color="main", motif="snow"),
          FX("burst", anchor="head", size=2.6, count=26, dur=1.4, color="accent", motif="star", delay=0.1),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="core"),
          FX("shake", intensity=1.1, dur=0.7)]),
    K(0.1, S(lt=(-2, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), head=(-12, 0, 0), R=(0.6, -0.4, -0.15, 0.72),
             aim=(0, 1, -0.05), L=(0.2, 0.4, -0.35, 0.42), one_hand=True, feet=stand(0.65)), hold=0.45, tremble=1.4),
    # he lifts the bident level over his head in both hands, offering his realm to the sky
    K(0.45, S(lt=(14, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-18, 0, 0), R=(0.45, 0.85, -0.15, 0.95),
              aim=(-1, 0.05, 0), feet=tiptoe(0.6)), ease="inout", hold=0.35, tremble=1.6,
      fx=[FX("lift", anchor="feet", radius=36, count=30, dur=1.2, color="core"),
          FX("charge", anchor="hands", size=3.0, dur=0.8, color="main")]),
    # ...and drives the butt down into the floor from a deep horse stance: winter spreads where it lands
    K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.3, -0.3, -0.6, 0.8),
              aim=(0, 1, -0.05), L=(-0.85, -0.4, -0.2, 0.9), one_hand=True, feet=wide(1.15)),
      ease="in", hitstop=0.22, mark="Impact", sfx=["lord_below/frost"],
      fx=[FX("ring", anchor="feet", radius=40, dur=1.1, width=3.0, count=2, color="core"),
          FX("zone", anchor="feet", radius=36, dur=3.0, runes=True, color="main"),
          FX("burst", anchor="feet", size=4.0, count=40, dur=1.8, color="core", motif="snow"),
          FX("cracks", anchor="feet", radius=24, dur=2.0, color="main"),
          FX("shake", intensity=0.7, dur=0.45)]),
    K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.3, -0.3, -0.6, 0.8),
             aim=(0, 1, -0.05), L=(-0.85, -0.4, -0.2, 0.9), one_hand=True, feet=wide(1.15)), hold=0.3, tremble=0.8),
    # the king of the halls of the earth: frost on his shoulders, bident at his side, left hand out over his realm
    K(0.6, S(lt=(4, 14, 0), lt_p=(0, -0.3, 0), ut=(6, 8, 0), head=(-6, -10, 0), R=(0.5, -0.3, -0.3, 0.75),
             aim=(0, 1, -0.05), L=(-0.9, -0.35, -0.4, 0.95), lw=(20, 0, 0), one_hand=True, feet=stand(0.8)),
      ease="inout", mark="Land", hold=0.9, tremble=0.4,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.4, color="core", motif="snow")]),
], notes="Seated on an unseen throne, offers his queen his hand, rises with the helm lifted, closes it (the change), "
         "strikes the bident's butt on the floor and winter spreads.")


# =========================================================================================== v5 extras
# Passive, Wealth Under the Earth (Element): an M1 from a player without Iron Will passes through him as shadow. He
# gives a shoulder to it and his body smokes apart for an instant, then settles back into the king's guard.
SHADOW_PASS = Extra("ShadowPass", Clip([
    K(0.06, S(lt=(-6, -34, -10), lt_p=(0, -0.55, 0), ut=(-4, -20, 0), head=(-6, 30, 0), R=(0.6, -0.6, 0.1, 0.75),
              aim=(0.2, -0.5, -0.8), L=(-0.4, -0.7, 0.3, 0.7), one_hand=True, feet=lunge("L", 1.0)),
      sfx=["lord_below/shadow_pass"],
      fx=[FX("burst", anchor="root", size=2.0, count=18, dur=0.5, color="dark", motif="smoke"),
          FX("trail", anchor="root", dur=0.3, width=2.0, afterimages=2, color="dark")]),
    K(0.16, S(lt=(-2, -40, -12), lt_p=(0, -0.6, 0), ut=(-2, -24, 0), head=(-4, 34, 0), R=(0.6, -0.6, 0.15, 0.75),
              aim=(0.2, -0.5, -0.8), L=(-0.4, -0.75, 0.35, 0.7), one_hand=True, feet=lunge("L", 1.0)), ease="out",
      hold=0.06),
    K(0.22, GUARD, ease="inout", hold=0.1),
], notes="Passive: an M1 passes through him as shadow; he gives it a shoulder, smokes apart and settles to guard."),
    role="passive")

# Passive, the garnet crown: every 4 s Below or out of combat a garnet grows (max 3; each absorbs one hit). He
# touches two fingers to the crown as it grows (upper body, over walking).
GARNET = Extra("Garnet", Clip([
    K(0.2, S(lt=(2, 6, 0), lt_p=(0, -0.15, 0), ut=(4, 8, 0), head=(-6, -10, 0), R=(0.5, -0.45, -0.1, 0.72),
             aim=(0, 1, 0), L=(0.35, 0.7, -0.45, 0.75), lw=(-20, 0, 0), one_hand=True, feet=stand(0.65)),
      ease="inout", sfx=["lord_below/garnet"],
      fx=[FX("burst", anchor="head", size=0.8, count=8, dur=0.6, color="main", motif="star")]),
    K(0.25, S(lt=(4, 6, 0), lt_p=(0, -0.15, 0), ut=(6, 8, 0), head=(4, -10, 0), R=(0.5, -0.45, -0.1, 0.72),
              aim=(0, 1, 0), L=(0.3, 0.75, -0.4, 0.72), lw=(-20, 0, 0), one_hand=True, feet=stand(0.65)),
      ease="inout", hold=0.15),
    K(0.3, S(lt=(2, 6, 0), lt_p=(0, -0.15, 0), ut=(4, 8, 0), head=(-2, -8, 0), R=(0.5, -0.45, -0.1, 0.72),
             aim=(0, 1, 0), L=(-0.3, -0.8, 0.1, 0.85), one_hand=True, feet=stand(0.65)), ease="inout"),
], mask="upper", end_rest=False, notes="Garnet (upper body): two fingers to the crown as a garnet grows in it, then "
                                         "the hand lowers; the bident stays upright."), role="overlay")

# Outcome (X): an area move lands on his ripple and he is spat out of the floor somewhere else, off balance.
FORCED_SURFACE = Extra("ForcedSurface", Clip([
    K(0.08, tweak(SUNK, lt_p=(0, -1.5, 0)), mark="VFX_Spat"),
    K(0.14, S(lt=(20, 0, 18), lt_p=(0, 1.2, 0), ut=(10, 0, 10), head=(-12, 0, 0), R=(0.85, 0.3, 0.3, 0.85),
              aim=(0.6, 0.6, 0.5), L=(-0.8, 0.5, 0.1, 0.85), one_hand=True, feet=air(0.7, 0.4), air=True),
      ease="out", sfx=["lord_below/surface"],
      fx=[FX("burst", anchor="feet", size=2.6, count=24, dur=0.7, color="dark", motif="drop"),
          FX("debris", anchor="feet", count=10, size=1.4, dur=0.9)]),
    K(0.2, S(lt=(-24, 10, 0), lt_p=(0, -1.2, 0), ut=(-10, 6, 0), head=(14, -8, 0), R=(0.7, -0.5, 0.2, 0.85),
             aim=(0.6, -0.3, 0.7), L=(-0.3, -0.95, -0.3, 0.92), one_hand=True, feet=kneel("R")), ease="in",
      mark="Land", hold=0.2, tremble=1.0,
      fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="dark")]),
    K(0.35, GUARD, ease="inout", hold=0.1),
], notes="Outcome (X): an area move on his ripple spits him out of the floor off balance, onto one knee and a hand."),
    role="outcome", key="X")

KIT = Kit("The Lord Below", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SHADOW_PASS, GARNET, FORCED_SURFACE],
          notes="God Tier, Element: the bident, the helm of darkness, the realm under the floor. v5: Z with the "
                "Kept Seed recast, V with the Black Horses recast.")
