"""The Thunder Sovereign (God Tier, bare hands; storm-palms, the thunderbolt): the king who is the ceiling of the sky.

He never hurries and never stoops for long: upright, chin high, every gesture a royal command, every throw a storm.
  M1   storm-palm string: a bladed left palm jab, a low right palm to the body from a horse stance, a rising backhand
       that pops him off the ground, and a sideways-leaning thunder-chop from overhead that slams them down.
  Z    Bolt for the Sun-Chariot: he catches the bolt out of the sky in his raised hand, lays it back, whirls a turn
       and a half like a discus thrower and slings it 90 studs, then points to the sky as the fliers fall.
  X    Down from the High Summit: a crouch thick with static, he shoots straight up as a reversed bolt, somersaults
       at the top, dives, and lands in a one-knee fist-strike that launches everything round the ring.
  C    Three Hundred Stones: palms slammed flat on the earth to wake the Hundred-Handed, arms swept up to raise them,
       three royal "loose!" commands (right arm, left arm, both), then he folds his arms and watches it rain.
  V    Mountain on the Storm-Giant: he takes the mountain from below in a straddle, deadlifts it, presses it
       overhead trembling, hurls it 50 studs with his whole body, waits out the crash and dusts off his hands.
  F    Thunder That Ended the Titans: hand to the sky, he rises on a thunder throne, hurls three bolts from his seat
       (overhand, sidearm, backhand), stands on the throne with the last bolt in both hands, hurls it down, and lands
       in the burning ground.
  Awaken  Victor of the Titans: head bowed over the lot he drew, he opens his hand on the sky, takes the lightning
       into his raised arm, rises, crowns himself, flings his arms wide, and offers his forearm to the golden eagle.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403
from powers_v4_lib import _auto_release, euler, np


def turned(yaw, d):
    """An arm direction written relative to a chest turned `yaw` degrees (lt y + ut y), in character space."""
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    x, y, z = d[:3]
    return (x * c + z * s, y, -x * s + z * c) + tuple(d[3:])


def roll(spec, dx):
    """The same pose with the whole body pitched dx more degrees, arms and aim turning with it: a hand-built
    somersault (-360 is one forward turn). Built by hand because K(flip=) leaves its pitch offset on every later beat
    of the clip, which then solves as an airborne tuck with no floor check (see the report)."""
    lt = spec.get("lt", (0, 0, 0))
    lt2 = (lt[0] + dx, lt[1], lt[2])
    D = euler(lt2) @ euler(lt).T
    out = dict(spec, lt=lt2)
    for k in ("R", "L"):
        a = out.get(k)
        if a is not None:
            v = D @ np.array(a[:3], float)
            out[k] = (float(v[0]), float(v[1]), float(v[2])) + tuple(a[3:])
    if out.get("aim") is not None:
        out["aim"] = tuple(float(x) for x in D @ np.array(out["aim"], float))
    return out


def toe_l(lift=0.0, x=-0.18, z=0.0):
    """Standing on the left foot at (x, z); the right leg is posed by `legs`."""
    return {"L": (x, z, lift, -30 if lift > 0 else 0), "R": (0.4, z - 0.3, 0.8, -25)}


REGAL = S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.45, -0.55, 0.1, 0.55),
          L=(-0.45, -0.55, 0.1, 0.55), feet=stand(0.75))                       # fists on hips, chest out

# =========================================================================================== M1: storm-palm string
M1 = [
    # 1. a bladed stance, the left palm jabs out crackling
    Clip([
        K(0.1, S(lt=(-2, -40, 0), lt_p=(0, -0.4, 0), ut=(0, -10, 0), L=(-0.25, 0.05, -0.7, 0.5),
                 R=(0.45, -0.35, 0.3, 0.6), feet=wide(1.0, 0.35))),
        K(0.07, S(lt=(-10, -55, 0), lt_p=(0, -0.55, 0), ut=(-4, -15, 0), L=(0.05, 0.1, -1, 0.97), lw=(-60, 0, 0),
                  R=(0.5, -0.4, 0.35, 0.6), feet=lunge("L", 1.2)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="hand_l", size=1.2, count=12, dur=0.35, color="accent", motif="spark"),
              FX("lightning", anchor="front", dist=11, count=4, dur=0.3, color="main")]),
        K(0.14, S(lt=(-6, -48, 0), lt_p=(0, -0.5, 0), ut=(-2, -12, 0), L=(-0.05, 0.1, -0.9, 0.85),
                  R=(0.5, -0.4, 0.35, 0.6), feet=lunge("L", 1.15)), hold=0.08),
    ], notes="A bladed stance and a crackling left palm jab."),
    # 2. down into a horse stance, the right palm drives low into the body
    Clip([
        K(0.1, S(lt=(0, 35, 0), lt_p=(0, -0.6, 0), ut=(2, 10, 0), R=(0.3, -0.2, 0.3, 0.5), L=(-0.3, 0.2, -0.6, 0.6),
                 feet=wide(1.1))),
        K(0.07, S(lt=(-14, 50, 0), lt_p=(0, -0.85, 0), ut=(-6, 15, 0), R=(-0.1, -0.35, -0.95, 0.97),
                  rw=(-50, 0, 0), L=(-0.6, 0.1, 0.3, 0.6), feet=wide(1.2, -0.2)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="hand_r", size=1.3, count=14, dur=0.35, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=4, radius=6, dur=0.35, width=0.8, air=True, color="main")]),
        K(0.15, S(lt=(-10, 44, 0), lt_p=(0, -0.8, 0), ut=(-4, 12, 0), R=(-0.05, -0.35, -0.85, 0.85),
                  L=(-0.6, 0.1, 0.3, 0.6), feet=wide(1.2, -0.2)), hold=0.08),
    ], notes="A low right palm into the body from a horse stance."),
    # 3. from a coiled crouch the right backhand rips upward and lifts him off the floor (pops them 5 studs)
    Clip([
        K(0.12, S(lt=(-18, 40, 0), lt_p=(0, -0.75, 0), ut=(-8, 20, 0), R=(-0.6, -0.6, -0.4, 0.9),
                  L=(-0.4, -0.3, 0.4, 0.7), feet=lunge("R", 1.0))),
        K(0.09, S(lt=(8, -35, 0), lt_p=(0, 0.9, 0), ut=(10, -20, 0), head=(-8, 0, 0), R=(0.55, 0.8, -0.2, 0.97),
                  L=(-0.6, -0.4, 0.2, 0.8), feet=air(0.5, 0.5), air=True),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.14",
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=70, spin=-1, width=1.4, dur=0.24, color="main",
                 particles=True),
              FX("lightning", anchor="front", dist=5, count=4, dur=0.3, color="accent")]),
        K(0.18, S(lt=(0, -25, 0), lt_p=(0, -0.4, 0), ut=(4, -12, 0), R=(0.5, 0.6, -0.3, 0.9),
                  L=(-0.5, -0.4, 0.1, 0.8), feet=stand(0.8)), ease="in", mark="Land", hold=0.06),
    ], notes="A rising backhand that hops him off the floor and pops the target up."),
    # 4. a sideways-leaning thunder-chop from overhead, the left arm flung up behind for balance
    Clip([
        K(0.15, S(lt=(10, -20, -12), lt_p=(0, -0.1, 0), ut=(10, -10, -8), R=(0.3, 1, 0.3, 0.95),
                  L=(-0.7, -0.3, -0.4, 0.8), feet=tiptoe(0.6)), hold=0.06, tremble=1.5,
          fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.25, color="accent")]),
        K(0.09, S(lt=(-36, 10, 14), lt_p=(0, -0.8, 0), ut=(-14, 0, 10), R=(0.15, -0.7, -0.7, 0.97),
                  L=(-0.7, 0.6, 0.4, 0.95), feet=wide(1.2, -0.3)),
          ease="in", hitstop=0.12, hit=True,
          fx=[FX("lightning", anchor="front", dist=6, count=5, dur=0.35, sky=True, color="accent"),
              FX("ring", anchor="front", dist=5, radius=8, dur=0.45, width=1.4, color="main"),
              FX("cracks", anchor="front", dist=5, radius=9, dur=1.2, color="second"),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.2, S(lt=(-28, 8, 10), lt_p=(0, -0.75, 0), ut=(-10, 0, 8), R=(0.2, -0.75, -0.6, 0.9),
                 L=(-0.7, 0.45, 0.45, 0.9), feet=wide(1.2, -0.3)), hold=0.22),
    ], notes="Overhead thunder-chop leaning sideways into it; slams the target down; 0.35 s stagger."),
]

# =========================================================================================== Z: Bolt for the Sun-Chariot
Z = Move(
    tap=Clip([
        # he catches the bolt out of the sky in his raised right hand, the left points at the target
        K(0.35, S(lt=(6, 0, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.15, 1, 0.05, 0.97),
                  L=(-0.2, 0.15, -0.95, 0.95), feet=tiptoe(0.6)), ease="inout", label="gather", hold=0.35,
          tremble=1.6,
          fx=[FX("lightning", anchor="hand_r", dist=0, count=4, dur=0.35, sky=True, color="accent"),
              FX("charge", anchor="hand_r", size=2.6, dur=0.6, color="main"),
              FX("flash", intensity=0.25, dur=0.1, color="core")]),
        # he lays it back like a discus: turned away, the bolt arm stretched far behind, crouched
        K(0.25, S(lt=(-10, -105, 0), lt_p=(0, -0.45, 0), ut=(-4, -10, 0), head=(0, 70, 0),
                  R=turned(-115, (0.55, 0.1, 0.8, 0.95)), L=turned(-115, (-0.25, 0.0, -0.8, 0.65)),
                  feet=wide(1.1, 0.25)), ease="inout", hold=0.1, tremble=1.2, label="release"),
        # a turn and a half on the balls of the feet, the bolt trailing at arm's length; slung on the way out
        K(0.46, S(lt=(-14, 35, 0), lt_p=(0, 0.55, 0), ut=(-6, 20, 0), R=(-0.05, 0.1, -1, 0.97),
                  L=(-0.6, -0.2, 0.55, 0.85), feet=air(0.7, 0.4), air=True),
          spin=360, snap=0.15, hitstop=0.15, hit=(0.05, 0.35), mark="Release",
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=90, speed=225, trail=True, impact=True,
                 color="accent"),
              FX("beam", anchor="hand_r", length=90, width=4.0, dur=0.5, impact=True, color="main"),
              FX("lightning", anchor="front", dist=40, count=5, dur=0.35, color="accent"),
              FX("slash", anchor="root", radius=10, arc=300, tilt=6, spin=1, width=1.8, dur=0.35, color="main",
                 delay=-0.3),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the follow-through: wrapped round to the left, the right leg swinging through
        K(0.2, S(lt=(-20, 60, 0), lt_p=(0, -0.2, 0), ut=(-8, 25, 0), R=(-0.45, -0.5, -0.6, 0.9),
                 L=(-0.55, -0.3, 0.6, 0.85), feet=toe_l(0.0, -0.55, -0.9), legs=knee_lift("R", 40, -80)),
          ease="in", mark="Land", hold=0.15),
        # he straightens and points to the sky as the fliers fall, the other fist on his hip
        K(0.3, S(lt=(4, 10, 0), lt_p=(0, -0.05, 0), ut=(10, 6, 0), head=(-10, 0, 0), L=(-0.2, 1, -0.2, 0.97),
                 R=(0.45, -0.55, 0.1, 0.55), feet=stand(0.75)), ease="inout", hold=0.6,
          fx=[FX("lightning", anchor="front", dist=30, count=4, dur=0.35, sky=True, color="accent"),
              FX("ring", anchor="front", dist=40, radius=10, dur=0.8, width=1.6, color="rim"),
              FX("burst", anchor="front", dist=40, size=2.4, count=20, dur=1.2, color="second", motif="drop")]),
    ], notes="Catch the bolt from the sky, lay it back, a discus turn-and-a-half, sling it 90 studs, point at the sky."),
    strike=strike("line", knock="down", power=10, reach=90, width=6),
    hold_fx=[FX("ring", anchor="front", dist=40, radius=12, dur=0.4, width=1.2, loop=True, color="second"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="accent")],
)


# =========================================================================================== X: Down from the High Summit
X_TOP = S(lt=(-10, 0, 0), lt_p=(0, 3.8, 0), ut=(-10, 0, 0), R=(0.3, -0.2, -0.8, 0.6), L=(-0.3, -0.2, -0.8, 0.6),
          legs=TUCK, air=True)
X = Move(
    tap=Clip([
        # a crouch thick with static, fists clenched at his sides
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.45, -0.85, -0.25, 0.85),
                 L=(-0.45, -0.85, -0.25, 0.85), feet=squat(1.0)), ease="inout", label="gather", hold=0.3, tremble=2.0,
          fx=[FX("charge", anchor="root", size=3.0, dur=0.6, color="accent"),
              FX("lightning", anchor="root", dist=0, count=4, dur=0.35, color="main")]),
        # he shoots straight up as a reversed bolt: arms together over his head, body a straight line
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, 4.0, 0), ut=(4, 0, 0), R=(0.08, 1, -0.2, 0.97), L=(-0.08, 1, -0.2, 0.97),
                  legs=DIVE_AIR, air=True), mark=["VFX_Rise", "IFrameStart"], label="release",
          fx=[FX("pillar", anchor="feet", radius=4, height=120, dur=0.6, color="accent"),
              FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=5, color="main"),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=1.6, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # a forward somersault at the top of the sky, tucked tight
        K(0.11, roll(X_TOP, -100), ease="linear",
          fx=[FX("ring", anchor="root", radius=12, dur=0.6, width=1.4, air=True, color="second")]),
        K(0.11, roll(tweak(X_TOP, lt_p=(0, 3.7, 0)), -200), ease="linear"),
        K(0.11, roll(tweak(X_TOP, lt_p=(0, 3.4, 0)), -300), ease="linear"),
        # he forks down: a diving fist
        K(0.13, roll(S(lt=(-55, 0, 0), lt_p=(0, 2.2, 0), ut=(-10, 0, 0), R=(0.15, -0.5, -0.85, 0.97),
                       L=(-0.6, 0.3, 0.5, 0.9), legs=DIVE_AIR, air=True), -360), ease="in",
          fx=[FX("lightning", anchor="front", dist=12, count=5, dur=0.35, sky=True, color="accent")]),
        # pulling out of the dive just above the ground, knees coming under him
        K(0.1, roll(S(lt=(-14, 0, 0), lt_p=(0, 0.9, 0), ut=(-6, 0, 0), R=(0.2, -0.2, -0.9, 0.9),
                      L=(-0.65, 0.3, 0.45, 0.9), feet=air(0.6, 1.0), air=True), -360), ease="in"),
        # superhero landing: one knee, the right fist driven into the ring, left arm flung back
        K(0.08, roll(S(lt=(-22, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.15, -1, -0.35, 0.97),
                       L=(-0.75, 0.25, 0.45, 0.92), feet=kneel("L")), -360),
          ease="in", hitstop=0.2, hit=True, mark=["Impact", "IFrameEnd", "Land"],
          fx=[FX("lightning", anchor="feet", dist=0, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=2.6, count=2, color="main"),
              FX("burst", anchor="root", size=3.4, count=36, dur=0.8, color="second", motif="spark"),
              FX("cracks", anchor="feet", radius=12, dur=1.6, color="main"),
              FX("debris", anchor="feet", count=16, size=1.6, dur=1.2),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.85, dur=0.45)]),
        K(0.1, roll(S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.15, -1, -0.3, 0.95),
                      L=(-0.75, 0.2, 0.45, 0.9), feet=kneel("L")), -360), hold=0.3, tremble=1.0),
        # he rises tall out of the crater, fist still crackling, chin up
        K(0.45, roll(S(lt=(4, -10, 0), lt_p=(0, -0.1, 0), ut=(8, -6, 0), head=(-8, 0, 0), R=(0.4, -0.3, -0.4, 0.6),
                       L=(-0.45, -0.55, 0.1, 0.55), feet=stand(0.8)), -360), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=1.2, color="accent", motif="spark")]),
        K(0.38, roll(REST, -360), ease="inout"),
    ], notes="Crouch, shoot up as a reversed bolt, somersault at the top, dive, a one-knee fist landing; rise tall.",
       end_rest=False),
    strike=strike("circle", knock="up", power=11, radius=12),
    motion=leap("VFX_Rise", "Impact", 70, 40),
    release=None,
    hold_fx=[FX("charge", anchor="root", size=2.6, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main")],
)

X.release = _auto_release(X.tap)      # the auto release, ending on the clip's own (rolled) rest pose
X.release.end_rest = False

# =========================================================================================== C: Three Hundred Stones
C = Move(
    tap=Clip([
        # palms slammed flat on the earth: wake, Hundred-Handed
        K(0.3, S(lt=(-42, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.25, -1, -0.45, 0.95),
                 L=(-0.25, -1, -0.45, 0.95), feet=squat(1.15)), ease="in", hitstop=0.12, label="gather", hold=0.35,
          tremble=1.8,
          fx=[FX("cracks", anchor="feet", radius=30, dur=1.4, color="main"),
              FX("summon", anchor="front", dist=30, count=3, size=10, dur=2.6, color="second"),
              FX("shake", intensity=0.4, dur=0.4)]),
        # he rises and sweeps both arms up: the giants loom
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.6, 0.8, -0.1, 0.97),
                  L=(-0.6, 0.8, -0.1, 0.97), feet=tiptoe(0.7)), ease="inout", label="release",
          fx=[FX("hero", shape="giant", species="colossus", anchor="feet", dist=35, size=40, strike=0.7, dur=3.2,
                 color="second", color2="main"),
              FX("darken", intensity=0.35, dur=3.0)]),
        # the first volley: the right arm brought down like a king's order
        K(0.1, S(lt=(-18, 25, 0), lt_p=(0, -0.5, 0), ut=(-6, 15, 0), R=(0.0, -0.15, -1, 0.97),
                 L=(-0.6, 0.6, -0.1, 0.9), feet=lunge("L", 1.2)), snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("meteor", anchor="front", dist=30, radius=30, count=12, size=4, dur=1.0, color="second"),
              FX("shake", intensity=0.4, dur=0.3)]),
        # the second: the left arm, turning the other way
        K(0.24, S(lt=(-18, -25, 0), lt_p=(0, -0.5, 0), ut=(-6, -15, 0), L=(0.0, -0.15, -1, 0.97),
                  R=(0.6, 0.6, -0.1, 0.9), feet=lunge("R", 1.2)), snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("meteor", anchor="front", dist=32, radius=30, count=12, size=4, dur=1.0, color="main"),
              FX("shake", intensity=0.45, dur=0.3)]),
        # the third: both arms thrown down from high, deep in the stance
        K(0.18, S(lt=(16, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), R=(0.35, 0.9, 0.2, 0.95),
                  L=(-0.35, 0.9, 0.2, 0.95), feet=wide(1.1)), ease="inout"),
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.3, -0.35, -0.9, 0.97),
                 L=(-0.3, -0.35, -0.9, 0.97), feet=wide(1.25)), snap=0.22, hitstop=0.2, hit=True,
          fx=[FX("meteor", anchor="front", dist=30, radius=34, count=15, size=5, dur=1.1, color="second"),
              FX("ring", anchor="front", dist=30, radius=30, dur=0.8, width=3.0, color="main", delay=0.6),
              FX("debris", anchor="front", dist=30, count=24, size=2.4, dur=1.6, delay=0.6),
              FX("shake", intensity=0.7, dur=0.5)]),
        # arms folded, he watches the stones finish it
        K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(-0.35, 0.1, -0.6, 0.45),
                 L=(0.35, 0.05, -0.6, 0.45), feet=stand(0.8)), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=1.8, color="main", motif="rock")]),
    ], notes="Palms slammed on the earth, arms swept up to raise the giants, three royal commands to loose; arms folded."),
    strike=strike("circle", knock="down", power=12, radius=30, centre=30),
    hold_fx=[FX("cracks", anchor="front", dist=30, radius=16, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Mountain on the Storm-Giant
V = Move(
    tap=Clip([
        # a straddle, back straight, hands under the roots of the mountain
        K(0.4, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.2, -0.85, -0.5, 0.85),
                 L=(-0.2, -0.85, -0.5, 0.85), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.35, 0.1)), ease="inout",
          hold=0.2, tremble=2.0,
          fx=[FX("cracks", anchor="front", dist=4, radius=16, dur=2.0, color="dark"),
              FX("shake", intensity=0.4, dur=0.9)]),
        # the heave: up to the chest, straining
        K(0.6, S(lt=(4, 0, 0), lt_p=(0, -0.5, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.3, 0.2, -0.6, 0.6),
                 L=(-0.3, 0.2, -0.6, 0.6), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.3, 0.1)), ease="inout",
          tremble=2.5, hold=0.15,
          fx=[FX("debris", anchor="front", dist=4, count=22, size=2.6, dur=1.6, color="dark"),
              FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="accent")]),
        # pressed overhead, back arched, the mountain's shadow spreading
        K(0.3, S(lt=(12, 0, 0), lt_p=(0, -0.25, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.35, 1, 0.12, 0.97),
                 L=(-0.35, 1, 0.12, 0.97), feet=lunge("L", 0.8)), snap=0.1, label="gather", hold=0.5, tremble=2.4,
          fx=[FX("hero", shape="meteor", species="mountain", anchor="feet", dist=50, size=60, strike=1.75, dur=4.4,
                 color="dark", color2="accent"),
              FX("zone", anchor="front", dist=50, radius=30, dur=2.0, color="dark")]),
        # the hurl: his whole body behind it
        K(0.13, S(lt=(-40, 0, 0), lt_p=(0, -0.7, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.3, -0.05, -0.95, 0.97),
                  L=(-0.3, -0.05, -0.95, 0.97), feet=lunge("L", 1.7)),
          snap=0.22, hitstop=0.15, mark="Release", label="release",
          fx=[FX("cone", anchor="front", length=30, angle=50, dur=0.5, color="dark"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he stays in the throw while it falls; the crash
        K(0.1, S(lt=(-34, 0, 0), lt_p=(0, -0.65, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.3, -0.2, -0.9, 0.95),
                 L=(-0.3, -0.2, -0.9, 0.95), feet=lunge("L", 1.7)), hold=0.6, tremble=0.8, hit=(0.55, 0.9),
          fx=[FX("ring", anchor="front", dist=50, radius=30, dur=0.9, width=4.0, count=3, color="accent", delay=0.55),
              FX("burst", anchor="front", dist=50, size=8.0, count=50, dur=1.6, color="second", motif="ember",
                 delay=0.55),
              FX("debris", anchor="front", dist=50, count=26, size=2.6, dur=1.8, delay=0.55),
              FX("shake", intensity=1.0, dur=0.7, delay=0.55)]),
        # he straightens and dusts off his palms
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.1, -0.2, -0.85, 0.6),
                  L=(0.1, -0.15, -0.85, 0.55), feet=stand(0.8)), ease="inout",
          fx=[FX("burst", anchor="front", dist=50, size=5.0, count=30, dur=2.4, color="dark", motif="dust")]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.2, -0.15, -0.85, 0.6),
                  L=(0.2, -0.2, -0.85, 0.55), feet=stand(0.8)),
          fx=[FX("burst", anchor="hands", size=0.8, count=8, dur=0.5, color="dark", motif="dust")]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.1, -0.2, -0.85, 0.6),
                  L=(0.1, -0.15, -0.85, 0.55), feet=stand(0.8)), hold=0.25),
    ], notes="Straddle the mountain, deadlift it, press it overhead, hurl it 50 studs, wait out the crash, dust off."),
    strike=strike("circle", knock="down", power=16, radius=30, centre=50),
    hold_fx=[FX("zone", anchor="front", dist=50, radius=30, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== F: Thunder That Ended the Titans
THRONE = S(lt=(-4, 0, 0), lt_p=(0, 3.4, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.5, -0.55, -0.45, 0.62),
           L=(-0.5, -0.55, -0.45, 0.62), legs=SEATED, air=True)
F = Move(
    tap=Clip([
        # his right hand rises to the sky; the sky goes violet-black
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.25, 1, -0.1, 0.97),
                 L=(-0.45, -0.55, 0.1, 0.55), feet=stand(0.8)), ease="inout", hold=0.3, tremble=1.2,
          fx=[FX("darken", intensity=0.75, dur=8.5),
              FX("field", anchor="feet", radius=120, dur=6.5, color="main"),
              FX("lightning", anchor="hand_r", dist=0, count=5, dur=0.4, sky=True, color="accent"),
              FX("flash", intensity=0.3, dur=0.15, color="core")]),
        # he rises seated on a throne of thunderheads, hands on its arms
        K(0.8, THRONE, ease="inout", mark=["VFX_Windup", "SuperArmorStart"], hold=0.25,
          fx=[FX("hero", shape="storm", species="crown", anchor="feet", dist=0, size=120, strike=4.0, dur=5.5,
                 color="accent", color2="main"),
              FX("pillar", anchor="feet", radius=6, height=140, dur=1.0, color="main"),
              FX("lift", anchor="feet", radius=60, count=34, dur=2.0, color="second")]),
        # three bolts hurled from the throne: overhand right...
        K(0.18, tweak(THRONE, ut=(10, -30, 0), R=(0.4, 0.9, 0.3, 0.9), L=(-0.5, -0.4, -0.5, 0.7)), ease="inout"),
        K(0.09, tweak(THRONE, ut=(-14, 25, 0), R=(-0.1, 0.0, -1, 0.97), L=(-0.6, -0.3, 0.2, 0.7)),
          snap=0.2, hitstop=0.2, hit=True,
          fx=[FX("lightning", anchor="front", dist=30, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="front", dist=30, radius=14, dur=0.6, width=2.0, color="main"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # ...sidearm left...
        K(0.18, tweak(THRONE, ut=(0, 35, 0), L=(-0.8, 0.3, 0.45, 0.9), R=(0.5, -0.4, -0.5, 0.7)), ease="inout"),
        K(0.09, tweak(THRONE, ut=(-6, -30, 0), L=(0.3, 0.1, -0.95, 0.97), R=(0.6, -0.3, 0.2, 0.7)),
          snap=0.2, hitstop=0.2, hit=True,
          fx=[FX("lightning", anchor="front", dist=45, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="front", dist=45, radius=14, dur=0.6, width=2.0, color="main"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # ...and a backhand right, flung across
        K(0.18, tweak(THRONE, ut=(0, 35, 0), R=(-0.7, 0.3, -0.5, 0.75), L=(-0.5, -0.4, -0.3, 0.7)), ease="inout"),
        K(0.09, tweak(THRONE, ut=(4, -35, 0), R=(0.85, 0.2, -0.45, 0.97), L=(-0.5, -0.4, -0.3, 0.7)),
          snap=0.2, hitstop=0.2, hit=True,
          fx=[FX("lightning", anchor="front", dist=60, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="front", dist=60, radius=14, dur=0.6, width=2.0, color="main"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # he stands up on the throne with the last bolt in both hands behind his head
        K(0.45, S(lt=(12, 0, 0), lt_p=(0, 3.8, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.2, 0.85, 0.45, 0.9),
                  L=(-0.2, 0.85, 0.45, 0.9), feet=air(0.5, 0.2), air=True), ease="inout", label="gather", hold=0.5,
          tremble=2.4,
          fx=[FX("charge", anchor="hands", size=7.0, dur=1.0, color="accent"),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.0, color="accent")]),
        # hurled down: a jackknife throw from the sky; the strike that ends the war
        K(0.14, S(lt=(-48, 0, 0), lt_p=(0, 3.0, 0), ut=(-16, 0, 0), head=(20, 0, 0), R=(0.2, -0.4, -0.9, 0.97),
                  L=(-0.2, -0.4, -0.9, 0.97), legs=DIVE_AIR, air=True),
          snap=0.2, hitstop=0.32, hit=True, mark=["Release", "Impact", "VFX_Ultimate", "SuperArmorEnd"],
          label="release",
          fx=[FX("flash", intensity=0.9, dur=0.3, color="core"),
              FX("pillar", anchor="front", dist=40, radius=14, height=160, dur=1.0, sky=True, color="accent"),
              FX("lightning", anchor="front", dist=40, count=5, dur=0.5, sky=True, color="accent"),
              FX("ring", anchor="front", dist=40, radius=60, dur=1.0, width=5.0, count=4, color="main"),
              FX("cracks", anchor="front", dist=40, radius=60, dur=2.4, color="second"),
              FX("debris", anchor="front", dist=40, count=26, size=2.6, dur=1.8),
              FX("shake", intensity=1.2, dur=0.9)]),
        # he drops into the burning ground, landing wide with his arms spread low
        K(0.32, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.8, -0.5, -0.2, 0.95),
                  L=(-0.8, -0.5, -0.2, 0.95), feet=wide(1.3, 0.1)), ease="in", hitstop=0.12, mark="Land",
          fx=[FX("ring", anchor="feet", radius=20, dur=0.7, width=2.4, color="main"),
              FX("lightning", anchor="feet", dist=0, count=4, dur=0.4, color="accent")]),
        # he rises to his full height, fists on his hips, while the sky still burns
        K(0.5, REGAL, ease="inout", hold=0.8,
          fx=[FX("lightning", anchor="front", dist=25, count=4, dur=0.4, sky=True, color="accent", delay=0.2),
              FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="spark")]),
    ], notes="Hand to the sky, rise on a thunder throne, three bolts from the seat, stand on it, hurl the last bolt down."),
    strike=strike("circle", knock="down", power=16, at="VFX_Ultimate", radius=60, centre=40),
    motion=rise("VFX_Windup", "VFX_Ultimate", 30, 1.0),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="main"),
             FX("lightning", anchor="root", dist=0, count=3, dur=0.4, loop=True, color="accent"),
             FX("charge", anchor="hands", size=4.0, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== Awakening: Victor of the Titans
AWAKEN = Clip([
    # head bowed over the lot he drew, fist at his chest, the other hand over it
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-22, 0, 0), R=(-0.2, -0.05, -0.6, 0.45),
             L=(0.1, -0.1, -0.65, 0.48), feet=stand(0.65)), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.55, dur=8.0)]),
    # he opens his hand: the lot is the sky
    K(0.4, S(lt=(-2, 0, 0), lt_p=(0, -0.15, 0), ut=(-2, 0, 0), head=(-18, 0, 0), R=(0.0, 0.0, -0.8, 0.55),
             rw=(0, 0, 60), L=(-0.45, -0.6, 0.1, 0.6), feet=stand(0.65)), ease="inout", hold=0.5,
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=1.0, color="accent", motif="star")]),
    # he raises that arm to the sky and the lightning comes down into it
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.1, 1, 0.05, 0.97),
             L=(-0.5, -0.5, 0.05, 0.7), feet=tiptoe(0.6)), ease="inout",
      fx=[FX("pillar", anchor="feet", radius=5, height=150, dur=1.0, sky=True, color="accent"),
          FX("lightning", anchor="hand_r", dist=0, count=5, dur=0.5, sky=True, color="accent"),
          FX("flash", intensity=0.5, dur=0.2, color="core")]),
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-16, 0, 0), R=(0.1, 1, 0.05, 0.97),
             L=(-0.6, -0.4, 0.05, 0.75), feet=tiptoe(0.6)), hold=0.8, tremble=2.4,
      fx=[FX("aura", anchor="root", size=2.0, dur=1.2, color="accent")]),
    # he rises into the air and lifts both hands to his brow: he crowns himself
    K(0.7, S(lt=(6, 0, 0), lt_p=(0, 2.6, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.15, 0.85, -0.35, 0.5),
             L=(0.15, 0.85, -0.35, 0.5), feet=air(0.3, 0.3), legs=DIVE_AIR, air=True), ease="inout",
      mark="VFX_Windup", hold=0.35, tremble=1.0,
      fx=[FX("rays", anchor="feet", radius=30, count=8, height=160, dur=2.2, color="accent"),
          FX("lift", anchor="feet", radius=36, count=30, dur=1.6, color="main")]),
    # the change: arms flung wide, the crown of standing lightning blazes
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 3.2, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.9, 0.45, 0.1, 0.97),
              L=(-0.9, 0.45, 0.1, 0.97), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.2,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="crown", anchor="head", dist=0, size=14, strike=0.15, dur=5.0,
             color="accent", color2="main"),
          FX("lightning", anchor="root", dist=0, count=5, dur=0.5, sky=True, color="accent"),
          FX("ring", anchor="feet", radius=50, dur=1.0, width=4.0, count=3, color="main"),
          FX("burst", anchor="root", size=6.0, count=54, dur=1.0, color="core", motif="bolt"),
          FX("shake", intensity=1.1, dur=0.7)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.3, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.85, 0.5, 0.15, 0.97),
             L=(-0.85, 0.5, 0.15, 0.97), legs=STAR_AIR, air=True), hold=0.6, tremble=1.4,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="accent"),
          FX("hero", shape="bird", species="eagle", anchor="feet", dist=0, size=16, strike=1.4, dur=3.4,
             color="second", color2="accent")]),
    # he settles to the ground and lifts his left forearm for the golden eagle, the right fist on his hip
    K(0.8, S(lt=(4, -10, 0), lt_p=(0, -0.1, 0), ut=(8, -8, 0), head=(-6, 16, 0), L=(-0.55, 0.35, -0.6, 0.7),
             lw=(0, 0, -20), R=(0.45, -0.55, 0.1, 0.55), feet=stand(0.75)), ease="inout", mark="Land", hold=0.9,
      fx=[FX("ring", anchor="feet", radius=20, dur=0.8, width=2.0, color="main"),
          FX("burst", anchor="hand_l", size=2.0, count=16, dur=1.2, color="second", motif="feather", delay=0.5)]),
], notes="Bowed over the lot he drew, opens his hand, takes the lightning, rises, crowns himself, offers the eagle a perch.")

KIT = Kit("The Thunder Sovereign", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
