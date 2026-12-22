"""The Smith of the Burning Mountain (God Tier, Valor; the forge hammer in the right hand, the tongs in the left).

Broad, low and heavy, lame in one leg: he never dances, he works. Every blow lands like it is meant for an anvil, and
between blows he limps, admires his work and laughs. v5: staged moves, tails, recasts, contact hitstop, sounds.
  M1   four forge hits: a momentum swing that drags him through a full turn, a backhand chop from over the left
       shoulder, the tongs shot out to hook and haul the target 5 studs, and a hopping overhead that rings the anvil with sparks.
  Z    Struck on the Anvil: a palm slapped down conjures the anvil, a tap (tink), then he rises and swings the hammer
       up from behind his heels into the anvil's horn: a 30-stud arc of sparks | recast: The Mountain Smokes (straight
       down on the anvil, a 12-stud ring) | tail: hammer on the shoulder.
  X    A Whole Day Falling: a deep crouch, hurled straight up in a flash, a tumble at the top, the hammer pointed at his
       mark, the dive down hammer-first as a falling star (2.5 s), a three-point crater landing | tail: lamed.
  C    The Shield with the World on It: the plate held on his forearm, four quick hammer blows as he turns it, the
       finished shield raised overhead | recast: To Its Bearer (sent spinning to an ally) | tail: shouldered.
  V    A Throne for the Queen of Heaven: a limping step with the hammer behind his back, a showman's sweeping bow as
       the golden throne rises, a snap of the fingers for the invisible bonds | tail: a big laugh.
  F    The Bronze Giant of Crete: kneeling, he hammers the nail home at the giant's ankle; rises as it stands; turns
       a circle pointing its laps, hurls a boulder, then the red-hot embrace, arms wrapped and crushing | tail: brow wiped.
  Awaken  Brought Back to Heaven: kneeling lame, he looks up and reaches; gold braces climb his legs and he stands
       straight for the first time; one overhead blow into the floor lights the forge in his chest (the change).
  Extras  Masterwork (10 Heat: the white-hot hammer held up), ToolPass (a handmaiden passes the tongs),
       X_CaughtByNymphs (the held X landing), X_LamedWalk (the limp after the crater).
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
# the hammer rested on his right shoulder, head behind, left fist on his hip: the smith admiring his work
SHOULDERED = S(lt=(4, 6, 0), lt_p=(0, -0.35, 0), ut=(6, 4, 0), head=(-6, -6, 0), R=(0.35, 0.55, -0.35, 0.42),
               aim=(0.25, 0.35, 1), L=(-0.6, -0.5, 0.05, 0.55), one_hand=True, feet=wide(0.85))
# lamed: weight on the left leg, the right foot dragged behind on its toes, leaning on the hammer like a cane
LAMED = S(lt=(-10, -8, -8), lt_p=(0, -0.45, 0.1), ut=(-6, -6, -4), head=(4, 8, 0), R=(0.35, -0.75, -0.35, 0.8),
          aim=(0.1, -1, -0.15), L=(-0.4, -0.6, -0.2, 0.7), one_hand=True,
          feet={"L": (-0.55, -0.3, 0), "R": (0.75, 0.9, 0.12, 35)})

# =========================================================================================== M1: hammer and tongs
M1 = [
    # 1. the momentum swing: the hammer's weight drags him through a full turn to his right, leaning back against it,
    #    and the head comes round at hip height
    Clip([
        K(0.14, S(lt=(-10, 30, 0), lt_p=(0, -0.6, 0), ut=(-4, 24, 0), head=(6, -30, 0), R=(-0.6, -0.55, -0.4, 0.95),
                  aim=(-0.6, -0.6, -0.5), feet=wide(0.9))),
        K(0.3, S(lt=(14, 0, -10), lt_p=(0, -0.45, 0), ut=(8, 0, -6), head=(-10, 0, 0), R=(1, -0.2, -0.1, 1),
                 aim=(1, -0.1, -0.1), feet=wide(0.9)), spin=-360, ease="inout", hit=(-0.12, 0.05),
          mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=360, tilt=-8, spin=-1, width=2.2, dur=0.34, color="second",
                 particles=True, delay=-0.26)]),
        K(0.1, S(lt=(-12, -30, 0), lt_p=(0, -0.75, 0), ut=(-6, -26, 0), head=(10, 34, 0), R=(0.7, -0.35, -0.6, 1),
                 aim=(0.6, -0.4, -0.7), feet=wide(0.95)), hitstop=0.07,
          fx=[FX("burst", anchor="front", dist=4, size=1.4, count=14, dur=0.45, color="main", motif="spark")]),
        K(0.14, S(lt=(-8, -26, 0), lt_p=(0, -0.7, 0), ut=(-4, -22, 0), head=(6, 30, 0), R=(0.6, -0.55, -0.5, 0.95),
                  aim=(0.5, -0.6, -0.6), feet=wide(0.95)), hold=0.08),
    ], notes="The momentum swing: the hammer drags him through a full turn to the right at hip height."),
    # 2. the backhand chop: hammer swung up over his left shoulder, then down hard to the right, onto one knee
    Clip([
        K(0.15, S(lt=(6, 30, 0), lt_p=(0, -0.4, 0), ut=(8, 24, 0), head=(-6, -30, 0), R=(-0.55, 0.85, 0.2, 0.9),
                  aim=(-0.4, 0.5, 0.8), feet=lunge("R", 1.0))),
        K(0.1, S(lt=(-30, -16, 0), lt_p=(0, -1.2, 0), ut=(-12, -20, 0), head=(16, 20, 0), R=(0.55, -0.6, -0.65, 1),
                 aim=(0.5, -0.75, -0.4), feet=lunge("R", 1.3)),
          ease="in", snap=0.15, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=-60, spin=-1, width=1.8, dur=0.24, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.3, count=14, dur=0.4, color="main", motif="ember")]),
        K(0.18, S(lt=(-24, -12, 0), lt_p=(0, -1.1, 0), ut=(-8, -16, 0), head=(12, 16, 0), R=(0.5, -0.7, -0.55, 0.95),
                  aim=(0.4, -0.85, -0.3), feet=lunge("R", 1.3)), hold=0.1),
    ], notes="A backhand chop from over the left shoulder down to the right, low."),
    # 3. the tongs: hammer held back one-handed, the left hand shoots out, clamps, and hauls the target 5 studs in
    Clip([
        K(0.12, S(lt=(-8, -20, 0), lt_p=(0, -0.55, 0), ut=(-4, -10, 0), head=(4, 18, 0), R=(0.6, -0.5, 0.4, 0.8),
                  aim=(0.4, 0.3, 0.9), L=(0.1, -0.1, -0.5, 0.55), one_hand=True, feet=lunge("L", 1.2))),
        K(0.08, S(lt=(-22, -36, 0), lt_p=(0, -0.75, 0), ut=(-8, -20, 0), head=(14, 34, 0), R=(0.65, -0.45, 0.45, 0.8),
                  aim=(0.4, 0.3, 0.9), L=(0.05, 0.0, -1, 1), lw=(-20, 0, 0), one_hand=True, feet=lunge("L", 1.5)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.14",
          fx=[FX("tether", anchor="hand_l", dist=6, width=0.7, dur=0.35, hand=True, color="second"),
              FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.3, color="main", motif="spark")]),
        K(0.16, S(lt=(14, -10, 0), lt_p=(0, -0.65, 0), ut=(10, -6, 0), head=(-8, 10, 0), R=(0.6, -0.45, 0.4, 0.8),
                  aim=(0.4, 0.3, 0.9), L=(-0.3, -0.35, 0.6, 0.75), lw=(10, 0, 0), one_hand=True,
                  feet=lunge("L", 1.3)), hold=0.1,
          fx=[FX("burst", anchor="front", dist=3, size=1.2, count=10, dur=0.4, color="second", motif="spark")]),
    ], notes="The tongs shot out to hook the target, then hauled back 5 studs, hammer held back."),
    # 4. the anvil-ringer: a hop with the hammer raised behind his head, then the overhead straight down (sparks)
    Clip([
        K(0.16, S(lt=(14, 0, 0), lt_p=(0, 1.2, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.1, 1, 0.3, 0.92),
                  aim=(0.05, 0.25, 1), feet=air(0.6, 0.7), air=True), hold=0.06, tremble=1.2),
        K(0.12, S(lt=(-38, 0, 0), lt_p=(0, -1.3, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.08, -0.6, -0.8, 1),
                  aim=(0, -0.85, -0.5), feet=squat(1.1)),
          ease="in", hitstop=0.13, hit=True, mark="Impact", sfx=["smith_of_the_burning_mountain/anvil_clang"],
          fx=[FX("burst", anchor="front", dist=4, size=2.4, count=34, dur=0.7, color="core", motif="spark"),
              FX("ring", anchor="front", dist=4, radius=9, dur=0.45, width=1.6, color="second"),
              FX("cone", anchor="front", dist=3, length=9, angle=80, dur=0.35, color="accent"),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.2, S(lt=(-32, 0, 0), lt_p=(0, -1.25, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.08, -0.65, -0.75, 1),
                 aim=(0, -0.88, -0.45), feet=squat(1.1)), hold=0.2, tremble=0.6),
    ], notes="A hop, the hammer behind his head, then the anvil-ringing overhead straight down (forge sparks)."),
]

# =========================================================================================== Z: Struck on the Anvil
_K = "smith_of_the_burning_mountain/"

# Stage 1 (lock ~1.2 s): down on one knee he slaps the anvil into being (the clang: the warning), one tap (tink), then
# rises and swings the hammer up from behind his heels into the anvil's horn: a 30-stud arc of molten sparks (tier 3,
# burns 2 s, +2 Heat per enemy hit).
# Recast (0.6 s): The Mountain Smokes - the hammer comes straight down on the anvil from overhead: a 12-stud ring of
# sparks around it (the flanks the arc missed), and burning targets inside it are quenched for +1 Heat each (Payoff).
# Skip it for the 20% refund.
Z = Move(
    tap=Clip([
        # down on one knee, he slaps his left palm down: the white-hot anvil appears with a clang
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -1.5, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(0.55, -0.3, 0.1, 0.7),
                 aim=(0.3, 0.6, 0.6), L=(-0.1, -0.7, -0.75, 0.95), lw=(40, 0, 0), one_hand=True, feet=kneel("R")),
          snap=0.15, hitstop=0.05, sfx=[_K + "anvil_clang"],
          fx=[FX("burst", anchor="front", dist=3, size=2.0, count=18, dur=0.5, color="core", motif="spark"),
              FX("ring", anchor="front", dist=3, radius=6, dur=0.4, width=1.2, color="second")]),
        # one one-handed tap on the anvil: tink
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -1.5, 0), ut=(-8, 0, 0), head=(-10, 0, 0), R=(0.3, 0.6, -0.25, 0.75),
                 aim=(0.1, 0.4, 0.9), L=(-0.2, -0.55, -0.7, 0.8), one_hand=True, feet=kneel("R"))),
        K(0.06, S(lt=(-22, 0, 0), lt_p=(0, -1.5, 0), ut=(-14, 0, 0), head=(-14, 0, 0), R=(0.15, -0.3, -0.9, 0.85),
                  aim=(0, -0.75, -0.65), L=(-0.2, -0.55, -0.7, 0.8), one_hand=True, feet=kneel("R")), ease="in",
          hitstop=0.04, sfx=[_K + "tink"],
          fx=[FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.35, color="core", motif="spark")]),
        # he rises and swings the hammer back down behind his heels, both hands, trembling
        K(0.24, S(lt=(-24, -18, 0), lt_p=(0, -0.95, 0), ut=(-10, -24, 0), head=(14, 30, 0), R=(0.6, -0.8, 0.45, 1),
                  aim=(0.3, -0.6, 0.75), feet=wide(1.1, 0.1)), ease="inout", label="gather", hold=0.08, tremble=1.8,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, color="second")]),
        # the blow: up from his heels into the anvil's horn, flinging a fan of molten sparks 30 studs forward
        K(0.1, S(lt=(6, 14, 0), lt_p=(0, -0.45, 0), ut=(10, 18, 0), head=(-8, -10, 0), R=(-0.05, 0.6, -0.8, 1),
                 aim=(-0.1, 0.75, -0.65), feet=wide(1.1, 0.1)),
          snap=0.22, hitstop=0.14, hit=True, label="release", sfx=[_K + "forge_blow"],
          fx=[FX("cone", anchor="front", length=30, angle=70, dur=0.6, color="second"),
              FX("slash", anchor="root", radius=11, arc=160, tilt=75, spin=-1, width=2.4, dur=0.3, color="core",
                 particles=True),
              FX("burst", anchor="front", dist=12, size=4.0, count=44, dur=1.2, color="accent", motif="spark"),
              FX("burst", anchor="front", dist=22, size=3.0, count=30, dur=1.4, color="second", motif="ember",
                 delay=0.1),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # follow-through high: the hammer up over his right shoulder
        K(0.14, S(lt=(10, 18, 0), lt_p=(0, -0.35, 0), ut=(12, 20, 0), head=(-12, -12, 0), R=(-0.1, 0.95, -0.3, 1),
                  aim=(-0.1, 0.85, 0.3), feet=wide(1.1, 0.1)), ease="out"),
        Cut("The Mountain Smokes", window=0.6,
            strike=strike("circle", knock="back", power=4, radius=12),
            notes="The hammer comes straight down on the anvil from overhead: a 12-stud ring of sparks round it "
                  "catches the flanks the arc missed; burning targets inside are quenched for +1 Heat each."),
        # both hands on the haft, raised straight over his head...
        K(0.16, S(lt=(14, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.1, 1, 0.3, 0.92),
                  aim=(0.05, 0.25, 1), feet=wide(1.05)), ease="inout", tremble=1.0, hold=0.04),
        # ...and straight down on the anvil: the mountain rumbles, sparks ring out all round
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -1.25, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.08, -0.6, -0.8, 1),
                 aim=(0, -0.85, -0.5), feet=squat(1.1)),
          ease="in", hitstop=0.12, hit=True, mark="Impact", payoff=True, sfx=[_K + "anvil_clang"],
          fx=[FX("ring", anchor="front", dist=3, radius=12, dur=0.6, width=2.0, color="second"),
              FX("burst", anchor="front", dist=3, size=3.4, count=40, dur=0.9, color="core", motif="spark"),
              FX("burst", anchor="root", size=3.0, count=20, dur=1.4, color="accent", motif="smoke", delay=0.1),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, -1.2, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.08, -0.65, -0.75, 1),
                  aim=(0, -0.88, -0.45), feet=squat(1.1)), hold=0.12, tremble=0.6),
        Tail("The hammer comes up onto his shoulder as the sparks rain down; fist on the hip, admiring the work."),
        K(0.35, SHOULDERED, ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=18, size=4.0, count=30, dur=1.8, color="second", motif="ember")]),
    ], notes="Palm slapped down for the anvil, a tap, a swing up from his heels into the horn: a 30-stud spark fan "
             "(stage 1); recast: The Mountain Smokes, straight down on the anvil, a 12-stud ring; tail: shouldered."),
    strike=strike("cone", knock="back", power=10, reach=30, angle=70),
    # hold: FORGE the greaves onto himself or an ally (no sparks thrown, no damage)
    release_strike=strike("circle", knock="none", power=0, radius=8, damage=False),
    hold_fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="front", dist=3, size=0.8, count=6, dur=0.4, loop=True, color="core", motif="spark")],
)

# =========================================================================================== X: A Whole Day Falling
# One committed stage, long by design (long_lock): the crouch (warning), hurled 100 studs into the sky in a flash
# (i-frames), a tumble at the top, the hammer pointed down at his landing point, then the falling star for the rest of
# the 2.5 s fall while its 25-stud marker glows for everyone; the crater knocks down within 25 studs (Payoff on netted
# targets). Tail: he rises lamed (20% slower for 3 s), leaning on the hammer.
X = Move(
    tap=Clip([
        # a deep crouch, hammer low behind, looking straight up
        K(0.24, S(lt=(-22, 0, 0), lt_p=(0, -1.35, 0), ut=(-8, 0, 0), head=(-30, 0, 0), R=(0.5, -0.75, 0.5, 0.95),
                  aim=(0.2, -0.5, 0.85), feet=squat(1.05)), ease="inout", label="gather", hold=0.2, tremble=1.8,
          fx=[FX("charge", anchor="root", size=3.0, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=8, dur=0.5, width=1.0, color="second")]),
        # hurled into the sky in a flash, hammer thrown up overhead
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, 3.6, 0), ut=(8, 0, 0), head=(-20, 0, 0), R=(0.12, 1, -0.1, 1),
                  aim=(0.15, 1, -0.25), feet=air(0.3, 0.2), legs=DIVE_AIR, air=True),
          mark=["VFX_Launch", "IFrameStart"], label="release", sfx=[_K + "launch"],
          fx=[FX("flash", intensity=0.45, dur=0.15, color="core"),
              FX("pillar", anchor="feet", radius=4, height=100, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=12, dur=0.5, width=1.6, color="second"),
              FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=3, color="main")]),
        # tumbling over at the top of the sky
        *somersault(S(lt=(-20, 0, 0), lt_p=(0, 3.4, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.1, 0.6, -0.8, 1),
                      aim=(0.1, -0.4, -0.9), feet=air(0.5, 0.9), legs=TUCK, air=True), -360, 0.44,
                    fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="main", motif="ember")]),
        # at the top he picks his spot: the hammer pointed straight down at it, the marker lighting below
        K(0.3, S(lt=(-36, 0, 0), lt_p=(0, 3.2, 0), ut=(-12, 0, 0), head=(20, 0, 0), R=(0.1, -0.3, -0.85, 1),
                 aim=(0.05, -0.95, -0.3), L=(-0.7, 0.3, 0.2, 0.9), one_hand=True, feet=air(0.5, 0.6), legs=STAR_AIR,
                 air=True), ease="inout", hold=0.3, tremble=0.8, sfx=[_K + "falling_star"],
          fx=[FX("zone", anchor="front", dist=20, radius=25, dur=2.0, runes=True, color="main")]),
        # the falling star: hammer-first, body stretched behind it, ember tail streaming
        K(0.3, S(lt=(-50, 0, 0), lt_p=(0, 2.4, 0), ut=(-16, 0, 0), head=(26, 0, 0), R=(0.08, -0.4, -0.9, 1),
                 aim=(0.05, -0.85, -0.55), feet=air(0.3, 0.2), legs=DIVE_AIR, air=True), ease="in", hold=0.95,
          tremble=1.4,
          fx=[FX("trail", anchor="root", dur=1.2, width=4.0, afterimages=5, color="main"),
              FX("burst", anchor="root", size=2.6, count=24, dur=1.2, color="second", motif="ember")]),
        # the crater: a three-point landing, hammer driven into the ground, left palm flat
        K(0.12, S(lt=(-34, 0, 0), lt_p=(0, -1.5, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.2, -0.65, -0.7, 1),
                  aim=(0.05, -0.9, -0.4), L=(-0.25, -0.85, -0.45, 1), one_hand=True, feet=kneel("R")),
          ease="in", hitstop=0.22, hit=True, payoff=True, mark=["Impact", "IFrameEnd"], sfx=[_K + "crater"],
          fx=[FX("ring", anchor="feet", radius=25, dur=0.8, width=3.4, count=2, color="main"),
              FX("cracks", anchor="feet", radius=25, dur=2.2, color="second"),
              FX("debris", anchor="feet", count=22, size=2.2, dur=1.4),
              FX("zone", anchor="feet", radius=25, dur=5.0, color="main"),
              FX("burst", anchor="root", size=5.0, count=44, dur=1.0, color="accent", motif="ember"),
              FX("flash", intensity=0.45, dur=0.2, color="second"),
              FX("shake", intensity=0.9, dur=0.6)]),
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.45, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.2, -0.65, -0.7, 1),
                  aim=(0.05, -0.9, -0.4), L=(-0.25, -0.85, -0.45, 1), one_hand=True, feet=kneel("R")),
          hold=0.2, tremble=0.8),
        Tail("He rises lamed: weight on the left leg, the right foot dragging, leaning on the hammer."),
        K(0.4, tweak(LAMED, lt=(-14, -4, -12), lt_p=(0, -0.55, 0.1)), ease="inout", hold=0.32, tremble=0.6,
          sfx=[_K + "limp"],
          fx=[FX("burst", anchor="feet", size=3.0, count=24, dur=1.6, color="second", motif="ember")]),
    ], notes="Crouch, hurled skyward in a flash, a tumble at the top, the hammer pointed at the mark, the falling-star "
             "dive (2.5 s in the air), a crater landing; tail: lamed."),
    strike=strike("circle", knock="down", power=10, radius=25),
    motion=leap("VFX_Launch", "Impact", 100, 100),
    # hold: caught by the sea-nymphs: he falls only 60 studs away into a 15-stud sea-green splash (tier 3, knock 12)
    release_strike=strike("circle", knock="back", power=12, radius=15),
    release_motion=leap("VFX_Launch", "Impact", 60, 100),
    long_lock="The design's fall is 2.5 s from launch to crater, untargetable, under a 25-stud marker everyone sees "
              "the whole time (the counterplay). A Cut cannot split it: every stage of a damaging move needs a hit.",
    hold_fx=[FX("charge", anchor="root", size=2.6, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=8, dur=0.4, loop=True, width=1.0, color="second")],
)


# =========================================================================================== C: The Shield with the World on It
def _hammer_blow(up, lw, lean):
    """One blow on the plate held on his left forearm: hammer raised (up) or struck."""
    if up:
        return S(lt=(-14 + lean, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 6, 0), head=(-16, 0, 0), R=(0.45, 0.85, 0.05, 0.8),
                 aim=(0.2, 0.6, 0.75), L=(-0.05, -0.05, -0.85, 0.6), lw=lw, one_hand=True, feet=wide(1.0))
    return S(lt=(-20 + lean, 0, 0), lt_p=(0, -0.8, 0), ut=(-14, 6, 0), head=(-20, 0, 0), R=(0.05, -0.05, -0.85, 0.75),
             aim=(-0.3, -0.75, -0.6), L=(-0.05, -0.05, -0.85, 0.6), lw=lw, one_hand=True, feet=wide(1.0))


_PLATE = [FX("burst", anchor="hand_l", size=1.2, count=14, dur=0.4, color="main", motif="spark")]

# Stage 1 (lock ~1.3 s): the plate on his forearm, four quick blows as he turns it (the last one throws a short spray
# of sparks, 8 studs: every stage of a damaging move must hit), and the finished world-shield raised high: it is on
# HIM (absorbs 20% of max health, blocks projectiles from the front; half strength under 5 Heat).
# Recast (0.8 s): To Its Bearer - he sends it spinning like a discus to the ally he aims at within 50 studs, knocking
# aside enemies in its path; skip it and he keeps it.
C = Move(
    tap=Clip([
        # the plate on his forearm, hammer lifted: he bends over the work
        K(0.2, _hammer_blow(True, (0, 70, 0), 0), ease="inout", sfx=[_K + "tink"],
          fx=[FX("charge", anchor="hand_l", size=2.2, dur=0.4, color="second")]),
        # four quick blows, turning the plate between them: the world taking shape on its face
        K(0.06, _hammer_blow(False, (0, 70, 0), 0), ease="in", hitstop=0.03, sfx=[_K + "tink"], fx=_PLATE),
        K(0.07, _hammer_blow(True, (0, 40, 25), 2)),
        K(0.06, _hammer_blow(False, (0, 40, 25), 2), ease="in", hitstop=0.03, sfx=[_K + "tink"], fx=_PLATE),
        K(0.07, _hammer_blow(True, (0, 90, -20), -2)),
        K(0.06, _hammer_blow(False, (0, 90, -20), -2), ease="in", hitstop=0.03, sfx=[_K + "tink"], fx=_PLATE),
        K(0.07, _hammer_blow(True, (0, 60, 10), 0)),
        # the last blow rings out: a short spray of sparks off the plate
        K(0.06, _hammer_blow(False, (0, 60, 10), 0), ease="in", hitstop=0.06, hit=True, label="gather", hold=0.06,
          tremble=1.2, sfx=[_K + "tink"],
          fx=[FX("burst", anchor="hand_l", size=1.8, count=20, dur=0.5, color="accent", motif="drop"),
              FX("ring", anchor="hand_l", radius=8, dur=0.5, width=0.8, air=True, color="accent")]),
        # the finished shield raised high on his left arm: five layers, the ocean round its rim
        K(0.22, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-24, 0, 0), R=(0.5, -0.3, 0.1, 0.7),
                  aim=(0.3, 0.5, 0.8), L=(-0.15, 1, -0.2, 0.95), lw=(0, 0, 0), one_hand=True, feet=wide(0.95)),
          snap=0.12, hold=0.14, tremble=0.8, label="release", sfx=[_K + "shield_done"],
          fx=[FX("hero", shape="emblem", species="sigil", anchor="hand_l", size=8, strike=0.2, dur=1.6,
                 color="main", color2="accent"),
              FX("ring", anchor="head", radius=6, dur=1.0, width=1.0, air=True, color="accent"),
              FX("flash", intensity=0.25, dur=0.12, color="core")]),
        Cut("To Its Bearer", window=0.8,
            strike=strike("line", knock="back", power=5, reach=50, width=6, damage=False),
            notes="He sends the shield spinning like a discus to the ally he aims at within 50 studs, knocking aside "
                  "enemies in its path. Skip it and he keeps the shield."),
        # wound up: the shield drawn back across his chest
        K(0.14, S(lt=(6, -30, 0), lt_p=(0, -0.45, 0), ut=(6, -24, 0), head=(-4, 26, 0), R=(0.5, -0.3, 0.1, 0.7),
                  aim=(0.3, 0.5, 0.8), L=(0.55, 0.15, -0.2, 0.6), lw=(0, 0, 30), one_hand=True, feet=lunge("L", 1.1)),
          ease="inout"),
        # sent spinning out to its bearer like a discus
        K(0.1, S(lt=(-14, 30, 0), lt_p=(0, -0.6, 0), ut=(-4, 22, 0), head=(6, -26, 0), R=(0.6, -0.4, 0.2, 0.75),
                 aim=(0.3, 0.5, 0.8), L=(-0.95, 0.15, -0.5, 1), lw=(0, 0, 30), one_hand=True, feet=lunge("L", 1.3)),
          snap=0.2, mark="Release", hit=True, hitstop=0.08, sfx=[_K + "discus"],
          fx=[FX("projectile", anchor="hand_l", size=4.0, range=50, speed=90, color="main", trail=True),
              FX("burst", anchor="hand_l", size=1.6, count=16, dur=0.5, color="second", motif="spark")]),
        K(0.16, S(lt=(-10, 26, 0), lt_p=(0, -0.55, 0), ut=(-2, 18, 0), head=(4, -22, 0), R=(0.6, -0.4, 0.2, 0.75),
                  aim=(0.3, 0.5, 0.8), L=(-0.9, 0.05, -0.45, 0.95), lw=(0, 0, 30), one_hand=True,
                  feet=lunge("L", 1.25)), ease="out", hold=0.06),
        Tail("Hammer on the shoulder, fist on the hip: good work."),
        K(0.4, SHOULDERED, ease="inout", hold=0.6,
          fx=[FX("shield", anchor="front", dist=50, radius=6, dur=1.2, color="accent"),
              FX("burst", anchor="front", dist=50, size=3.0, count=24, dur=1.4, color="main", motif="spark")]),
    ], notes="The plate on his forearm, four quick blows as it turns (sparks off the last), the shield raised high "
             "(stage 1); recast: To Its Bearer, sent spinning like a discus to an ally; tail: shouldered."),
    # the finishing spray of sparks only flashes: the design's shield-forging deals no damage
    strike=strike("circle", knock="none", power=2, radius=8, damage=False),
    hold_fx=[FX("charge", anchor="hand_l", size=2.4, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hand_l", size=0.8, count=8, dur=0.4, loop=True, color="main", motif="spark")],
)

# =========================================================================================== V: A Throne for the Queen of Heaven
# One stage (lock ~1.3 s): a limping step with the hammer behind his back, a showman's sweeping bow as the golden
# throne rises 20 studs ahead (the chimes: the warning), and a snap of the fingers that shows the bonds (the first enemy
# within 10 studs is seized: root 1.5 s, tier 5). Tail: the big laugh.
V = Move(
    tap=Clip([
        # a limping step forward, hammer held behind his back: the good leg reaches, the lame one drags
        K(0.26, S(lt=(-6, 4, -6), lt_p=(0, -0.35, 0), ut=(-2, 0, -4), head=(4, 0, 0), R=(0.3, -0.5, 0.65, 0.6),
                  aim=(-0.9, 0.1, 0.2), L=(-0.5, -0.6, 0.0, 0.7), one_hand=True,
                  feet={"L": (-0.55, -0.7, 0), "R": (0.65, 0.6, 0.12, 35)}), ease="inout", sfx=[_K + "limp"]),
        # a showman's sweeping bow: left arm swept out wide, the throne rising for its guest
        K(0.32, S(lt=(-44, 0, 0), lt_p=(0, -0.65, 0), ut=(-14, 10, 0), head=(18, -10, 0), R=(0.3, -0.45, 0.7, 0.62),
                  aim=(-0.9, 0.2, 0.2), L=(-1, -0.25, -0.35, 1), lw=(20, 0, 0), one_hand=True,
                  feet={"L": (-0.6, -0.7, 0), "R": (0.65, 0.5, 0.12, 35)}),
          ease="inout", label="gather", hold=0.2, tremble=0.6, mark="VFX_Throne", sfx=[_K + "throne_rise"],
          fx=[FX("summon", anchor="front", dist=20, count=1, size=6, dur=2.0, color="main"),
              FX("hero", shape="emblem", species="crown", anchor="front", dist=20, size=10, strike=0.5, dur=3.0,
                 color="main", color2="second"),
              FX("burst", anchor="front", dist=20, size=3.0, count=24, dur=1.2, color="main", motif="ember")]),
        # up again, left hand raised by his ear...
        K(0.2, S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 8, 0), head=(-4, -8, 0), R=(0.3, -0.5, 0.65, 0.6),
                 aim=(-0.9, 0.1, 0.2), L=(-0.45, 0.55, -0.4, 0.62), lw=(0, 0, 0), one_hand=True, feet=wide(0.85)),
          ease="inout", hold=0.06),
        # ...a snap of the fingers: the invisible bonds flash shut on whoever came near
        K(0.07, S(lt=(-4, 18, 0), lt_p=(0, -0.45, 0), ut=(0, 14, 0), head=(4, -14, 0), R=(0.3, -0.5, 0.65, 0.6),
                  aim=(-0.9, 0.1, 0.2), L=(-0.35, 0.35, -0.85, 0.9), lw=(-40, 0, 0), one_hand=True, feet=wide(0.85)),
          snap=0.2, hitstop=0.2, hit=True, label="release", sfx=[_K + "bonds"],
          fx=[FX("hero", shape="chains", species="chains", anchor="front", dist=20, size=10, strike=0.1, dur=2.0,
                 color="accent", color2="main"),
              FX("tether", anchor="front", dist=20, width=0.7, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=20, size=3.4, count=30, dur=1.0, color="second", motif="spark"),
              FX("ring", anchor="front", dist=20, radius=10, dur=0.6, width=1.4, color="main"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.14, S(lt=(-2, 16, 0), lt_p=(0, -0.42, 0), ut=(2, 12, 0), head=(2, -12, 0), R=(0.3, -0.5, 0.65, 0.6),
                  aim=(-0.9, 0.1, 0.2), L=(-0.4, 0.3, -0.8, 0.85), lw=(-30, 0, 0), one_hand=True, feet=wide(0.85)),
          ease="out", hold=0.06),
        Tail("The laugh: hammer swung onto his shoulder, leaning back, his belly shaking."),
        K(0.3, S(lt=(18, 6, 0), lt_p=(0, -0.45, 0), ut=(14, 4, 0), head=(-22, -6, 0), R=(0.35, 0.55, -0.35, 0.42),
                 aim=(0.25, 0.35, 1), L=(-0.15, -0.35, -0.55, 0.5), one_hand=True, feet=wide(0.9)),
          ease="inout", hold=0.8, tremble=2.2, sfx=[_K + "laugh"],
          fx=[FX("burst", anchor="front", dist=20, size=3.6, count=24, dur=2.0, color="main", motif="ember")]),
    ], notes="A limping step, a sweeping bow as the golden throne rises, a finger-snap for the bonds (stage 1); "
             "tail: a big laugh."),
    # the snap arms the throne (the seizing, tier 5, comes when the first enemy steps within 10 studs)
    strike=strike("circle", knock="none", power=10, radius=10, centre=20, damage=False),
    # hold: the bronze net drops over 25 studs after its 0.8 s shimmer and hoists everyone inside (tier 4)
    release_strike=strike("circle", knock="up", power=4, radius=25, centre=40),
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="accent"),
             FX("zone", anchor="front", dist=20, radius=12, dur=0.4, loop=True, color="main")],
)


# =========================================================================================== F: The Bronze Giant of Crete
def _nail(up):
    return S(lt=(-26, 0, 0), lt_p=(0, -1.55, 0), ut=(-14, 0, 0), head=(-16, 0, 0),
             R=(0.3, 0.55, -0.2, 0.75) if up else (0.15, -0.5, -0.75, 0.85),
             aim=(0.1, 0.4, 0.9) if up else (0, -0.8, -0.6), L=(-0.1, -0.75, -0.7, 0.92), lw=(30, 0, 0),
             one_hand=True, feet=kneel("R"))


# Committed under super armour: kneeling at the giant's heel he hammers the nail home (forge cracks ring his aim; the
# 1.5 s windup), rises as the giant stands, turns a circle for its laps, hurls a boulder at his mark, then the red-hot
# embrace (its glow 1.2 s before it closes; Ultimate). Tail: he lets go and wipes his brow.
F = Move(
    tap=Clip([
        # kneeling at the giant's heel he hammers the nail home: tap, tap, TAP (forge cracks ring his aim)
        K(0.4, _nail(True), ease="inout", hold=0.15, tremble=0.8, mark="SuperArmorStart", sfx=[_K + "nail"],
          fx=[FX("darken", intensity=0.4, dur=7.5),
              FX("cracks", anchor="front", dist=30, radius=60, dur=2.2, color="second"),
              FX("ring", anchor="front", dist=30, radius=60, dur=1.4, width=2.0, color="main")]),
        K(0.08, _nail(False), ease="in", hitstop=0.05, sfx=[_K + "tink"],
          fx=[FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.3, color="accent", motif="spark")]),
        K(0.14, _nail(True)),
        K(0.08, _nail(False), ease="in", hitstop=0.05, sfx=[_K + "tink"],
          fx=[FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.3, color="accent", motif="spark")]),
        K(0.2, tweak(_nail(True), R=(0.25, 0.9, 0.1, 0.85))),
        K(0.08, _nail(False), ease="in", hitstop=0.12, label="gather", hold=0.15, tremble=1.0, mark="VFX_Giant",
          sfx=[_K + "nail"],
          fx=[FX("hero", shape="giant", species="colossus", anchor="front", dist=30, size=60, strike=2.9, dur=5.0,
                 color="main", color2="second"),
              FX("burst", anchor="hand_l", size=2.0, count=24, dur=0.6, color="second", motif="ember"),
              FX("flash", intensity=0.25, dur=0.12, color="second"),
              FX("shake", intensity=0.4, dur=0.3)]),
        # he rises as the giant rises behind him, hammer lifted high in both hands
        K(0.6, S(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-26, 0, 0), R=(0.1, 1, 0.2, 0.95),
                 aim=(0.1, 0.5, 0.9), feet=wide(1.0)), ease="inout", hold=0.2, tremble=1.6, label="release",
          sfx=[_K + "giant_step"],
          fx=[FX("lift", anchor="feet", radius=40, count=34, dur=1.6, color="second"),
              FX("rays", anchor="front", dist=30, radius=30, count=8, height=160, dur=2.0, color="accent")]),
        # he turns a slow circle pointing out its laps, the hammer held out one-handed
        K(0.75, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(0, -10, 0), R=(0.95, 0.15, -0.3, 1),
                  aim=(0.95, 0.2, -0.3), L=(-0.6, -0.5, 0.1, 0.7), one_hand=True, feet=wide(0.8)), spin=360,
          ease="inout", hit=(-0.5, -0.1), sfx=[SFX(_K + "red_glow", delay=-0.07)],
          fx=[FX("ring", anchor="feet", radius=60, dur=1.4, width=4.0, count=3, color="main", delay=-0.6),
              FX("debris", anchor="feet", count=20, size=2.2, dur=1.6, delay=-0.4)]),
        # a boulder hurled at his mark: hammer cocked back over the shoulder, whipped forward
        K(0.22, S(lt=(10, -30, 0), lt_p=(0, -0.45, 0), ut=(10, -24, 0), head=(-6, 30, 0), R=(0.6, 0.75, 0.55, 0.8),
                  aim=(0.3, 0.2, 1), L=(-0.3, 0.3, -0.9, 0.85), one_hand=True, feet=lunge("L", 1.2))),
        K(0.1, S(lt=(-26, 20, 0), lt_p=(0, -0.8, 0), ut=(-10, 18, 0), head=(16, -20, 0), R=(0.15, 0.1, -1, 1),
                 aim=(0, -0.4, -1), L=(-0.6, -0.4, 0.4, 0.8), one_hand=True, feet=lunge("L", 1.5)),
          snap=0.2, hitstop=0.2, hit=True, mark="Release",
          fx=[FX("projectile", anchor="hand_r", size=6.0, range=60, speed=80, lob=True, color="second",
                 trail=True),
              FX("burst", anchor="hand_r", size=2.0, count=18, dur=0.5, color="second", motif="rock")]),
        # the red-hot embrace: arms flung wide, then wrapped and crushing, every seam glowing
        K(0.35, S(lt=(14, 0, 0), lt_p=(0, -0.45, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(1, 0.3, 0.1, 1),
                  aim=(0.6, 0.6, 0.4), L=(-1, 0.3, 0.1, 1), one_hand=True, feet=wide(1.1)), ease="inout", hold=0.25,
          tremble=2.0,
          fx=[FX("charge", anchor="root", size=6.0, dur=0.6, color="accent"),
              FX("aura", anchor="root", size=2.2, dur=1.6, color="second")]),
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -1.0, 0), ut=(-16, 0, 0), head=(10, 0, 0), R=(-0.6, 0.0, -0.55, 0.6),
                  aim=(-0.6, 0.6, 0.3), L=(0.6, -0.05, -0.55, 0.6), one_hand=True, feet=wide(1.15)),
          ease="in", hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.3"],
          sfx=[_K + "embrace"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="second"),
              FX("ring", anchor="front", dist=30, radius=30, dur=1.0, width=5.0, count=4, color="second"),
              FX("pillar", anchor="front", dist=30, radius=12, height=140, dur=1.0, color="accent"),
              FX("burst", anchor="front", dist=30, size=9.0, count=55, dur=1.4, color="accent", motif="ember"),
              FX("zone", anchor="front", dist=30, radius=30, dur=2.6, dome=True, color="second"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.95, 0), ut=(-14, 0, 0), head=(8, 0, 0), R=(-0.6, 0.0, -0.5, 0.6),
                 aim=(-0.6, 0.6, 0.3), L=(0.6, -0.05, -0.5, 0.6), one_hand=True, feet=wide(1.15)), hold=0.5,
          tremble=2.6),
        Tail("He lets go, swings the hammer onto his shoulder and wipes his brow with his forearm."),
        K(0.5, tweak(SHOULDERED, L=(0.25, 0.6, -0.4, 0.4), head=(-12, -6, 0)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=30, size=5.0, count=34, dur=2.0, color="second", motif="ember")]),
    ], notes="Hammers the nail home at the giant's heel (1.5 s), rises as it stands, turns a circle for its laps, "
             "hurls a boulder, the red-hot embrace (glow 1.2 s ahead); tail: wipes his brow."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=30, centre=30),
    # hold: the giant guards him, laps at 40 studs, and its embrace closes round him instead of the mark
    release_strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=30),
    hold_fx=[FX("cracks", anchor="feet", radius=40, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: Brought Back to Heaven
AWAKEN = Clip([
    # kneeling on his lame leg, the hammer's head resting on the floor, head bowed
    K(0.6, S(lt=(-14, 0, 0), lt_p=(0, -1.55, 0), ut=(-10, 0, 0), head=(-22, 0, 0), R=(0.4, -0.7, -0.45, 0.9),
             aim=(0.15, -0.9, -0.3), L=(-0.35, -0.55, -0.55, 0.6), one_hand=True, feet=kneel("R")), ease="inout",
      hold=0.7,
      fx=[FX("darken", intensity=0.45, dur=7.5), FX("aura", anchor="root", size=1.6, dur=2.0, color="second")]),
    # he looks up and reaches for the mountain-top with his left hand
    K(0.6, S(lt=(6, 0, 0), lt_p=(0, -1.5, 0), ut=(10, 0, 0), head=(-34, 0, 0), R=(0.4, -0.7, -0.45, 0.9),
             aim=(0.15, -0.9, -0.3), L=(-0.2, 0.95, -0.35, 1), lw=(0, 0, 0), one_hand=True, feet=kneel("R")),
      ease="inout", hold=0.5, tremble=0.6,
      fx=[FX("rays", anchor="feet", radius=20, count=7, height=150, dur=2.2, color="main")]),
    # gold braces climb his legs and he stands, straight for the first time, rising onto his toes
    K(0.9, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.6, -0.4, -0.2, 0.8),
             aim=(0.4, -0.7, -0.3), L=(-0.6, 0.6, -0.3, 0.95), one_hand=True, feet=tiptoe(0.6)),
      ease="inout", hold=0.3, tremble=1.4, mark="VFX_Windup",
      fx=[FX("burst", anchor="feet", size=3.0, count=30, dur=1.4, color="main", motif="spark"),
          FX("ring", anchor="feet", radius=6, dur=0.9, width=1.2, count=3, color="main"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="second"),
          FX("charge", anchor="root", size=4.0, dur=1.0, color="accent")]),
    # the hammer goes up over his head in both hands...
    K(0.4, S(lt=(16, 0, 0), lt_p=(0, 0.0, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.1, 1, 0.3, 0.95),
             aim=(0.05, 0.3, 1), feet=wide(1.0)), ease="inout", hold=0.25, tremble=1.8,
      fx=[FX("hero", shape="emblem", species="gear", anchor="feet", dist=0, size=20, strike=0.6, dur=4.0,
             color="main", color2="second")]),
    # ...the change: one blow into the floor, and the forge lights in his chest
    K(0.14, S(lt=(-38, 0, 0), lt_p=(0, -1.25, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.08, -0.6, -0.8, 1),
              aim=(0, -0.85, -0.5), feet=squat(1.1)), ease="in", hitstop=0.25, mark=["ModelSwap", "VFX_Awaken"],
      sfx=[_K + "anvil_clang", _K + "masterwork"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=0.9, color="core", motif="spark"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="second"),
          FX("cracks", anchor="feet", radius=30, dur=2.2, color="second"),
          FX("shake", intensity=1.1, dur=0.7)]),
    K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -1.2, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.08, -0.65, -0.75, 1),
             aim=(0, -0.88, -0.45), feet=squat(1.1)), hold=0.35, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="second")]),
    # his golden handmaidens rise beside him; hammer on the shoulder, chest out, fist on the hip
    K(0.6, tweak(SHOULDERED, lt=(8, 0, 0), ut=(10, 0, 0), head=(-10, 0, 0), feet=wide(0.95)), ease="inout",
      mark="Land", hold=0.9, sfx=[_K + "handmaiden_bell"],
      fx=[FX("summon", anchor="feet", dist=0, count=2, size=5, dur=2.6, color="main"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.2, color="main", motif="star")]),
], notes="Kneeling lame, he looks up and reaches; gold braces climb his legs and he stands straight; one overhead blow "
         "into the floor lights the forge in his chest (the change); the handmaidens rise beside him.")


# =========================================================================================== v5 extras
# Signature, Masterwork: at 10 Heat the anvil on his back goes white-hot. He lifts the glowing hammer upright before his
# face and gives it a shake, sparks showering off its head (upper body, over walking): everyone can read that his next
# piece is a Masterwork.
MASTERWORK = Extra("Masterwork", Clip([
    K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 10, 0), head=(-4, -14, 0), R=(-0.15, 0.4, -0.55, 0.62),
              aim=(-0.2, 0.95, -0.2), L=(-0.5, -0.6, 0.05, 0.6), one_hand=True, feet=stand(0.7)), ease="inout",
      sfx=[_K + "masterwork"],
      fx=[FX("charge", anchor="tip", size=2.0, dur=0.6, color="core")]),
    K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 12, 0), head=(4, -16, 0), R=(-0.15, 0.42, -0.5, 0.6),
              aim=(-0.2, 0.95, -0.2), L=(-0.5, -0.6, 0.05, 0.6), one_hand=True, feet=stand(0.7)), snap=0.1,
      fx=[FX("burst", anchor="tip", size=1.8, count=22, dur=0.7, color="core", motif="spark"),
          FX("ring", anchor="tip", radius=3, dur=0.4, width=0.6, air=True, color="second")]),
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 8, 0), head=(-6, -10, 0), R=(-0.12, 0.38, -0.55, 0.62),
             aim=(-0.2, 0.95, -0.2), L=(-0.5, -0.6, 0.05, 0.6), one_hand=True, feet=stand(0.7)), ease="inout",
      hold=0.2),
    K(0.3, tweak(SHOULDERED, feet=stand(0.7)), ease="inout"),
], mask="upper", end_rest=False, notes="Masterwork (upper body): at 10 Heat he lifts the white-hot hammer upright "
                                       "before his face and shakes the sparks off it, then shoulders it."),
    role="overlay")

# Passive, Handmaidens of Gold: a golden handmaiden passes him his tongs. He reaches back without looking, takes them,
# and gives them a click before turning back to the fight (upper body, over walking).
TOOL_PASS = Extra("ToolPass", Clip([
    K(0.2, S(lt=(0, 10, 0), lt_p=(0, -0.2, 0), ut=(2, 14, 0), head=(-2, -10, 0), R=(0.35, 0.55, -0.35, 0.42),
             aim=(0.25, 0.35, 1), L=(-0.45, -0.25, 0.55, 0.8), lw=(0, 0, 0), one_hand=True, feet=stand(0.7)),
      ease="inout", sfx=[_K + "handmaiden_bell"],
      fx=[FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.5, color="main", motif="star")]),
    K(0.22, S(lt=(0, 4, 0), lt_p=(0, -0.2, 0), ut=(2, 6, 0), head=(6, 6, 0), R=(0.35, 0.55, -0.35, 0.42),
              aim=(0.25, 0.35, 1), L=(-0.1, 0.0, -0.6, 0.55), lw=(-30, 0, 0), one_hand=True, feet=stand(0.7)),
      ease="inout"),
    K(0.06, S(lt=(0, 4, 0), lt_p=(0, -0.2, 0), ut=(2, 6, 0), head=(8, 6, 0), R=(0.35, 0.55, -0.35, 0.42),
              aim=(0.25, 0.35, 1), L=(-0.1, 0.05, -0.62, 0.5), lw=(-40, 0, 0), one_hand=True, feet=stand(0.7)),
      snap=0.1, sfx=[_K + "tink"],
      fx=[FX("burst", anchor="hand_l", size=0.8, count=8, dur=0.3, color="core", motif="spark")]),
    K(0.28, tweak(SHOULDERED, feet=stand(0.7)), ease="inout", hold=0.1),
], mask="upper", end_rest=False, notes="ToolPass (upper body): a golden handmaiden passes him his tongs; he reaches "
                                       "back without looking, takes them and clicks them once."), role="overlay")

# X outcome, held: caught by the sea-nymphs. He falls only 60 studs and lands on his feet in a sea-green splash, no
# crater and not lamed: a knockback within 15 studs and an 8% heal, then a pleased shake of the hammer.
X_NYMPHS = Extra("CaughtByNymphs", Clip([
    K(0.1, S(lt=(-10, 0, 0), lt_p=(0, 1.2, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.8, 0.3, 0.1, 0.9),
             aim=(0.5, 0.3, 0.8), L=(-0.8, 0.3, 0.1, 0.9), one_hand=True, feet=air(0.5, 0.5), air=True),
      ease="in"),
    K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.85, -0.1, -0.1, 0.9),
              aim=(0.6, -0.3, 0.7), L=(-0.85, -0.1, -0.1, 0.9), one_hand=True, feet=wide(1.1)),
      ease="in", hitstop=0.14, hit=True, mark="Land", sfx=[_K + "nymph_splash"],
      fx=[FX("ring", anchor="feet", radius=15, dur=0.7, width=2.6, color="second"),
          FX("burst", anchor="root", size=3.6, count=36, dur=1.0, color="second", motif="drop"),
          FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="core", motif="star", delay=0.1)]),
    K(0.22, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), head=(-4, 0, 0), R=(0.75, -0.2, -0.15, 0.85),
              aim=(0.5, -0.4, 0.7), L=(-0.75, -0.2, -0.15, 0.85), one_hand=True, feet=wide(1.0)), ease="out",
      hold=0.1),
    K(0.3, tweak(SHOULDERED, head=(-14, -8, 0)), ease="inout", hold=0.3, tremble=1.2),
], notes="X outcome (held): caught by the sea-nymphs, he lands on his feet in a sea-green splash (knockback 15 studs, "
         "heal 8%), not lamed, then shoulders the hammer, pleased."),
    role="outcome", key="X", strike=strike("circle", knock="back", power=12, radius=15))

# Lamed (X tail state, 3 s at 80% speed): the limp cycle, the right foot dragging on its toes, the hammer used as a cane.
LAMED_WALK = Extra("LamedWalk", Clip([
    K(0, LAMED),
    K(0.32, S(lt=(-6, 4, 6), lt_p=(0, -0.55, 0), ut=(-2, 2, 4), head=(2, -4, 0), R=(0.4, -0.7, -0.5, 0.85),
              aim=(0.1, -1, -0.3), L=(-0.45, -0.55, 0.1, 0.7), one_hand=True,
              feet={"L": (-0.55, 0.3, 0), "R": (0.7, -0.2, 0.08, 25)}), ease="inout", sfx=[_K + "limp"]),
    K(0.32, LAMED, ease="inout"),
], loop=True, notes="Lamed (form, loop): the limp after the crater, right foot dragging, leaning on the hammer."),
    role="form", key="X")

KIT = Kit("The Smith of the Burning Mountain", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[MASTERWORK, TOOL_PASS, X_NYMPHS, LAMED_WALK],
          notes="God Tier, Valor: hammer and tongs, the anvil, the lame smith who forged for the gods. v5: Z with The "
                "Mountain Smokes recast, C with To Its Bearer; X a long committed fall by design.")
