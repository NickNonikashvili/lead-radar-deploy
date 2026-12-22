"""The Thunder Sovereign (God Tier, bare hands; storm-palms, the thunderbolt): the king who is the ceiling of the sky.

He never hurries and never stoops for long: upright, chin high, every gesture a royal command, every throw a storm.
v5: everything he throws looks UP first (King of the Sky), and the natural second blows became recasts.
  M1   storm-palm string: a bladed left palm jab, a low right palm to the body from a horse stance, a rising backhand
       that pops him off the ground (the target is Overreaching: the crown-glint chime), and a sideways-leaning
       thunder-chop from overhead that slams them down.
  Z    Bolt for the Sun-Chariot: he catches the bolt out of the sky (a crackle: the warning), lays it back, whirls a
       discus turn and slings it 90 studs, wrapping round in the follow-through (stage 1). Recast Point to the Sky (on
       hit): he points up and sweeps the hand down, and a second fork drops on the target the first one grounded.
  X    Down from the High Summit: a crouch thick with static, he shoots up as a reversed bolt, tucks over the top (the
       gold ring crackles at the landing 0.3 s first), dives and lands in a one-knee fist-strike that launches the ring
       (stage 1). Recast Second Descent (on hit): a spring up after the launched and a double-fisted hammer that smashes
       them back down; then he rises tall.
  C    Three Hundred Stones: palms slammed flat on the earth to wake the Hundred-Handed (the 0.7 s shadow), arms swept
       up to raise them, three royal commands to loose (right arm, left arm, both); then he folds his arms.
  V    Mountain on the Storm-Giant: he takes the mountain from below in a straddle, deadlifts it, presses it
       overhead and hurls it with his whole body (stage 1; it lands 1.2 s later). Recast Bring It Down: both fists
       hauled down and the mountain plunges at once, shattering instead of smouldering; he dusts off his hands.
  F    Thunder That Ended the Titans: hand to the sky, he rises on a thunder throne (1.5 s), hurls three aimed bolts
       from his seat (overhand, sidearm, backhand) and sits back while the 9 s storm walks the ground. Then game code
       plays the Throne loop and, when the storm ends, the LastThunder outcome (he stands on the throne, hurls the
       last bolt down and drops into the burning ground), or Unthroned if he is knocked off it.
  Awaken  Victor of the Titans: head bowed over the lot he drew, he opens his hand on the sky, takes the lightning
       into his raised arm, rises, crowns himself, flings his arms wide, and offers his forearm to the golden eagle.
  Extras  ThunderLanding (passive: a fall ends in a thunder-shock), SkyGlance (overlay: he looks up at an Overreaching
       enemy), F_Throne (loop), F_LastThunder and F_Unthroned (outcomes).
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
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.14", sfx=["thunder_sovereign/crown_glint"],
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
# Stage 1 (lock ~1.25 s): he catches the bolt out of the sky (a crackle: the warning), lays it back, a discus turn, and
# slings it at ~0.95 s: 90 studs, near-instant (or it turns on its own to the highest Overreaching enemy and slams them
# down, grounded 1.5 s). Recast (0.7 s, on hit): Point to the Sky - he points up and sweeps the hand down, and a second
# fork drops straight onto the target the first one hit (Payoff on a grounded target).
Z = Move(
    tap=Clip([
        # he catches the bolt out of the sky in his raised right hand, the left points at the target
        K(0.22, S(lt=(6, 0, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.15, 1, 0.05, 0.92),
                  L=(-0.2, 0.15, -0.95, 0.92), feet=tiptoe(0.6)), ease="inout", label="gather", hold=0.12,
          tremble=1.6, sfx=["thunder_sovereign/bolt_catch"],
          fx=[FX("lightning", anchor="hand_r", dist=0, count=4, dur=0.35, sky=True, color="accent"),
              FX("charge", anchor="hand_r", size=2.6, dur=0.4, color="main"),
              FX("flash", intensity=0.25, dur=0.1, color="core")]),
        # he lays it back like a discus: turned away, the bolt arm stretched far behind, crouched
        K(0.18, S(lt=(-10, -105, 0), lt_p=(0, -0.45, 0), ut=(-4, -10, 0), head=(0, 70, 0),
                  R=turned(-115, (0.55, 0.1, 0.8, 0.92)), L=turned(-115, (-0.25, 0.0, -0.8, 0.65)),
                  feet=wide(1.1, 0.25)), ease="inout", hold=0.04, tremble=1.2, label="release"),
        # a whirl on the balls of the feet, the bolt trailing at arm's length; slung on the way out
        K(0.36, S(lt=(-14, 35, 0), lt_p=(0, 0.55, 0), ut=(-6, 20, 0), R=(-0.05, 0.1, -1, 0.92),
                  L=(-0.6, -0.2, 0.55, 0.85), feet=air(0.7, 0.4), air=True),
          spin=360, snap=0.15, tier="Medium", hit=(0.02, 0.2), mark="Release", sfx=["thunder_sovereign/whip_crack"],
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=90, speed=225, trail=True, impact=True,
                 color="accent"),
              FX("beam", anchor="hand_r", length=90, width=4.0, dur=0.5, impact=True, color="main"),
              FX("lightning", anchor="front", dist=40, count=5, dur=0.35, color="accent"),
              FX("slash", anchor="root", radius=10, arc=300, tilt=6, spin=1, width=1.8, dur=0.35, color="main",
                 delay=-0.25),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the follow-through: wrapped round to the left, the right leg swinging through
        K(0.16, S(lt=(-20, 60, 0), lt_p=(0, -0.2, 0), ut=(-8, 25, 0), R=(-0.45, -0.5, -0.6, 0.9),
                  L=(-0.55, -0.3, 0.6, 0.85), feet=toe_l(0.0, -0.55, -0.9), legs=knee_lift("R", 40, -80)),
          ease="in", mark="Land", hold=0.08),
        Cut("Point to the Sky", window=0.7, on_hit=True,
            strike=strike("circle", knock="down", power=8, radius=6, origin="target"),
            notes="He points up and sweeps his hand down: a second fork drops straight onto whoever the first bolt "
                  "hit (Payoff if they're grounded). Skip it to keep the refund."),
        # he straightens and points to the sky, the other fist on his hip...
        K(0.16, S(lt=(4, 10, 0), lt_p=(0, -0.05, 0), ut=(10, 6, 0), head=(-14, 0, 0), L=(-0.2, 1, -0.2, 0.92),
                  R=(0.45, -0.55, 0.1, 0.55), feet=stand(0.75)), ease="inout",
          fx=[FX("lightning", anchor="hand_l", dist=0, count=3, dur=0.25, sky=True, color="accent")]),
        # ...and sweeps it down: the second fork falls on them
        K(0.08, S(lt=(-6, 10, 0), lt_p=(0, -0.2, 0), ut=(-2, 6, 0), head=(4, 0, 0), L=(-0.1, -0.2, -0.95, 0.92),
                  R=(0.45, -0.55, 0.1, 0.55), feet=stand(0.8)), snap=0.2, tier="Medium", payoff=True, hit=True,
          hold=0.1, sfx=["thunder_sovereign/sky_point"],
          fx=[FX("lightning", anchor="front", dist=40, count=5, dur=0.4, sky=True, color="accent"),
              FX("pillar", anchor="front", dist=40, radius=4, height=140, dur=0.6, sky=True, color="core"),
              FX("ring", anchor="front", dist=40, radius=8, dur=0.6, width=1.8, color="rim"),
              FX("burst", anchor="front", dist=40, size=2.4, count=20, dur=1.2, color="second", motif="drop")]),
        Tail("He draws himself up, fists on his hips, chin high, while the fallen flier hits the ground."),
        K(0.32, REGAL, ease="inout", hold=0.5),
    ], notes="Catch the bolt, lay it back, a discus whirl, sling it 90 studs; recast: point to the sky and a second fork "
             "falls; fists on hips."),
    strike=strike("line", knock="down", power=10, reach=90, width=6, retarget="overreaching"),
    release_strike=strike("circle", knock="down", power=10, radius=12, origin="cursor", delay=0.5, bounce=3),
    hold_fx=[FX("ring", anchor="front", dist=40, radius=12, dur=0.4, width=1.2, loop=True, color="second"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="accent")],
)


# =========================================================================================== X: Down from the High Summit
# Stage 1 (lock ~1.25 s): a static-thick crouch (the hiss: the warning), up as a reversed bolt at 0.5 s, a tuck over
# the top (the gold ring crackles at the landing point at ~0.8 s, 0.3 s first), the dive and a one-knee fist landing
# at ~1.07 s: 12 studs, launched 12 up (Overreaching). Recast (0.7 s, on hit): Second Descent - he springs up after
# them and a double-fisted hammer smashes them back down (Payoff); without it they stay up there for Z and the C hold.
X_TOP = S(lt=(-10, 0, 0), lt_p=(0, 3.8, 0), ut=(-10, 0, 0), R=(0.3, -0.2, -0.8, 0.6), L=(-0.3, -0.2, -0.8, 0.6),
          legs=TUCK, air=True)
X = Move(
    tap=Clip([
        # a crouch thick with static, fists clenched at his sides
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.45, -0.85, -0.25, 0.85),
                 L=(-0.45, -0.85, -0.25, 0.85), feet=squat(1.0)), ease="inout", label="gather", hold=0.1, tremble=2.0,
          sfx=["thunder_sovereign/static"],
          fx=[FX("charge", anchor="root", size=3.0, dur=0.4, color="accent"),
              FX("lightning", anchor="root", dist=0, count=4, dur=0.3, color="main")]),
        # he shoots straight up as a reversed bolt: arms together over his head, body a straight line
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, 4.0, 0), ut=(4, 0, 0), R=(0.08, 1, -0.2, 0.92), L=(-0.08, 1, -0.2, 0.92),
                  legs=DIVE_AIR, air=True), mark=["VFX_Rise", "IFrameStart"], label="release",
          fx=[FX("pillar", anchor="feet", radius=4, height=120, dur=0.6, color="accent"),
              FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=5, color="main"),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=1.6, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # at the top of the sky he tucks tight and pitches over, head-first
        K(0.09, roll(X_TOP, -35), ease="linear",
          fx=[FX("ring", anchor="root", radius=12, dur=0.6, width=1.4, air=True, color="second")]),
        K(0.09, roll(tweak(X_TOP, lt_p=(0, 3.7, 0)), -65), ease="linear"),
        # the gold ring crackles at the landing point, 0.3 s before he arrives
        K(0.09, roll(tweak(X_TOP, lt_p=(0, 3.4, 0)), -85), ease="linear", sfx=["thunder_sovereign/summit_ring"],
          fx=[FX("ring", anchor="front", dist=70, radius=12, dur=0.35, width=1.6, color="accent"),
              FX("lightning", anchor="front", dist=70, count=3, dur=0.3, color="accent")]),
        # he forks down: a diving fist
        K(0.12, S(lt=(-55, 0, 0), lt_p=(0, 2.2, 0), ut=(-10, 0, 0), R=(0.15, -0.5, -0.85, 0.92),
                       L=(-0.6, 0.3, 0.5, 0.9), legs=DIVE_AIR, air=True), ease="in",
          fx=[FX("lightning", anchor="front", dist=12, count=5, dur=0.35, sky=True, color="accent")]),
        # pulling out of the dive just above the ground, knees coming under him
        K(0.08, S(lt=(-14, 0, 0), lt_p=(0, 0.9, 0), ut=(-6, 0, 0), R=(0.2, -0.2, -0.9, 0.9),
                      L=(-0.65, 0.3, 0.45, 0.9), feet=air(0.6, 1.0), air=True), ease="in"),
        # superhero landing: one knee, the right fist driven into the ring, left arm flung back
        K(0.08, S(lt=(-22, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.15, -1, -0.35, 0.92),
                       L=(-0.75, 0.25, 0.45, 0.9), feet=kneel("L")),
          ease="in", tier="Heavy", hit=True, mark=["Impact", "IFrameEnd", "Land"],
          sfx=["thunder_sovereign/thunder_snap"],
          fx=[FX("lightning", anchor="feet", dist=0, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=2.6, count=2, color="main"),
              FX("burst", anchor="root", size=3.4, count=36, dur=0.8, color="second", motif="spark"),
              FX("cracks", anchor="feet", radius=12, dur=1.6, color="main"),
              FX("debris", anchor="feet", count=16, size=1.6, dur=1.2),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.85, dur=0.45)]),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.3, -0.85, -0.4, 0.85),
                      L=(-0.7, 0.1, 0.4, 0.85), feet=kneel("L")), hold=0.08, tremble=1.0),
        Cut("Second Descent", window=0.7, on_hit=True,
            strike=strike("circle", knock="down", power=10, radius=12),
            motion=hop("VFX_Hop", 10, 0.4),
            notes="He springs up after the launched and a double-fisted hammer smashes them back down (Payoff). Skip "
                  "it to leave them up there, Overreaching, for Z and the C hold."),
        # he springs up after them, both fists locked together high over his head
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 2.6, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.12, 0.95, 0.25, 0.85),
                       L=(-0.12, 0.95, 0.25, 0.85), feet=air(0.5, 0.6), legs=TUCK, air=True),
          ease="out", mark="VFX_Hop"),
        # the double-fisted hammer: they are smashed back down into the ring
        K(0.09, S(lt=(-30, 0, 0), lt_p=(0, 2.0, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.1, -0.45, -0.85, 0.85),
                      L=(-0.1, -0.45, -0.85, 0.85), feet=air(0.5, 0.6), air=True),
          snap=0.2, tier="Heavy", payoff=True, hit=True, sfx=["thunder_sovereign/thunder_snap"],
          fx=[FX("lightning", anchor="front", dist=4, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=2.2, color="main", delay=0.12),
              FX("burst", anchor="front", dist=4, size=3.0, count=30, dur=0.8, color="second", motif="spark"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # he lands wide beneath them
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.25, -0.75, -0.5, 0.85),
                      L=(-0.25, -0.75, -0.5, 0.85), feet=wide(1.2)), ease="in", mark="Land", hold=0.08),
        Tail("He rises tall out of the crater, fist still crackling, chin up."),
        K(0.42, S(lt=(4, -10, 0), lt_p=(0, -0.1, 0), ut=(8, -6, 0), head=(-8, 0, 0), R=(0.4, -0.3, -0.4, 0.6),
                       L=(-0.45, -0.55, 0.1, 0.55), feet=stand(0.8)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=1.2, color="accent", motif="spark")]),
    ], notes="Crouch, up as a reversed bolt, a tuck over the top, the dive, a one-knee fist landing; recast: a double-fisted hammer "
             "after the launched; rise tall."),
    strike=strike("circle", knock="up", power=11, radius=12, launch=12),
    motion=leap("VFX_Rise", "Impact", 70, 40),
    hold_fx=[FX("charge", anchor="root", size=2.6, dur=0.4, loop=True, color="accent"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main")],
)


# =========================================================================================== C: Three Hundred Stones
# Stage 1 (lock ~1.45 s): palms slammed flat on the earth (a deep grinding rumble: the warning; the 30-stud shadow
# starts falling), arms swept up as three hundred-armed giants loom, and three royal commands: volleys at ~0.8, 1.0 and
# 1.27 s (the shadow's 0.7 s is up as the first lands). Tail: arms folded, he watches them finish it.
C = Move(
    tap=Clip([
        # palms slammed flat on the earth: wake, Hundred-Handed
        K(0.2, S(lt=(-42, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.25, -1, -0.45, 0.92),
                 L=(-0.25, -1, -0.45, 0.92), feet=squat(1.15)), ease="in", hitstop=0.08, label="gather", hold=0.1,
          tremble=1.8, sfx=["thunder_sovereign/stone_wake"],
          fx=[FX("cracks", anchor="feet", radius=30, dur=1.4, color="main"),
              FX("zone", anchor="front", dist=30, radius=30, dur=0.7, color="dark"),
              FX("summon", anchor="front", dist=30, count=3, size=10, dur=2.2, color="second"),
              FX("shake", intensity=0.4, dur=0.4)]),
        # he rises and sweeps both arms up: the giants loom
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.6, 0.8, -0.1, 0.92),
                  L=(-0.6, 0.8, -0.1, 0.92), feet=tiptoe(0.7)), ease="inout", label="release",
          fx=[FX("hero", shape="giant", species="colossus", anchor="feet", dist=35, size=40, strike=0.12, dur=2.6,
                 color="second", color2="main"),
              FX("darken", intensity=0.35, dur=2.4)]),
        # the first volley: the right arm brought down like a king's order
        K(0.1, S(lt=(-18, 25, 0), lt_p=(0, -0.5, 0), ut=(-6, 15, 0), R=(0.0, -0.15, -1, 0.92),
                 L=(-0.6, 0.6, -0.1, 0.9), feet=lunge("L", 1.2)), snap=0.2, tier="Medium", hit=True,
          sfx=["thunder_sovereign/volley"],
          fx=[FX("meteor", anchor="front", dist=30, radius=30, count=12, size=4, dur=1.0, color="second"),
              FX("shake", intensity=0.4, dur=0.3)]),
        # the second: the left arm, turning the other way
        K(0.2, S(lt=(-18, -25, 0), lt_p=(0, -0.5, 0), ut=(-6, -15, 0), L=(0.0, -0.15, -1, 0.92),
                 R=(0.6, 0.6, -0.1, 0.9), feet=lunge("R", 1.2)), snap=0.2, tier="Medium", hit=True,
          sfx=["thunder_sovereign/volley"],
          fx=[FX("meteor", anchor="front", dist=32, radius=30, count=12, size=4, dur=1.0, color="main"),
              FX("shake", intensity=0.45, dur=0.3)]),
        # the third: both arms thrown down from high, deep in the stance
        K(0.12, S(lt=(16, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), R=(0.35, 0.9, 0.2, 0.92),
                  L=(-0.35, 0.9, 0.2, 0.92), feet=wide(1.1)), ease="inout"),
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.3, -0.35, -0.9, 0.92),
                 L=(-0.3, -0.35, -0.9, 0.92), feet=wide(1.25)), snap=0.22, tier="Heavy", hit=True, hold=0.1,
          sfx=["thunder_sovereign/volley"],
          fx=[FX("meteor", anchor="front", dist=30, radius=34, count=15, size=5, dur=1.1, color="second"),
              FX("ring", anchor="front", dist=30, radius=30, dur=0.8, width=3.0, color="main", delay=0.5),
              FX("debris", anchor="front", dist=30, count=24, size=2.4, dur=1.6, delay=0.5),
              FX("shake", intensity=0.7, dur=0.5)]),
        Tail("Arms folded, chin up, he watches the stones finish it."),
        K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(-0.35, 0.1, -0.6, 0.45),
                 L=(0.35, 0.05, -0.6, 0.45), feet=stand(0.8)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=1.8, color="main", motif="rock")]),
    ], notes="Palms slammed on the earth, arms swept up to raise the giants, three royal commands to loose; arms folded."),
    strike=strike("circle", knock="down", power=12, radius=30, centre=30, knockdown=0.5),
    release_strike=strike("point", knock="down", power=12, radius=70, targets="overreaching", root=1.2),
    hold_fx=[FX("cracks", anchor="front", dist=30, radius=16, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Mountain on the Storm-Giant
# Stage 1 (lock ~1.45 s): the straddle (rock groaning as the roots tear: the warning; a stun during the lift cancels
# it), the deadlift, the press overhead and the hurl at ~1.35 s (loose rubble shaken off on a 10-stud cone). The shadow
# grows 1.2 s and the mountain lands at ~2.55 s (game code times it from Release): 30-stud crater, then 4 s smoulder.
# Recast (0.6 s): Bring It Down - both fists hauled down and the mountain plunges at once (lands 0.3 s later), but it
# shatters instead of smouldering.
V = Move(
    tap=Clip([
        # a straddle, back straight, hands under the roots of the mountain
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.2, -0.85, -0.5, 0.85),
                  L=(-0.2, -0.85, -0.5, 0.85), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.35, 0.1)), ease="inout",
          hold=0.1, tremble=2.0, sfx=["thunder_sovereign/mountain_tear"],
          fx=[FX("cracks", anchor="front", dist=4, radius=16, dur=1.6, color="dark"),
              FX("shake", intensity=0.4, dur=0.7)]),
        # the heave: up to the chest, straining
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.5, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.3, 0.2, -0.6, 0.6),
                 L=(-0.3, 0.2, -0.6, 0.6), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.3, 0.1)), ease="inout",
          tremble=2.5, hold=0.1,
          fx=[FX("debris", anchor="front", dist=4, count=22, size=2.6, dur=1.4, color="dark"),
              FX("lift", anchor="feet", radius=30, count=30, dur=1.4, color="accent")]),
        # pressed overhead, back arched, the mountain's shadow spreading
        K(0.25, S(lt=(12, 0, 0), lt_p=(0, -0.25, 0), ut=(14, 0, 0), head=(-14, 0, 0), R=(0.35, 0.95, 0.12, 0.92),
                  L=(-0.35, 0.95, 0.12, 0.92), feet=lunge("L", 0.8)), snap=0.1, label="gather", hold=0.1, tremble=2.4,
          fx=[FX("hero", shape="meteor", species="mountain", anchor="feet", dist=50, size=60, strike=1.5, dur=4.0,
                 color="dark", color2="accent"),
              FX("zone", anchor="front", dist=50, radius=30, dur=1.6, color="dark")]),
        # the hurl: his whole body behind it
        K(0.13, S(lt=(-40, 0, 0), lt_p=(0, -0.7, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.3, -0.05, -0.95, 0.92),
                  L=(-0.3, -0.05, -0.95, 0.92), feet=lunge("L", 1.7)),
          snap=0.22, tier="Light", hit=(-0.1, 0.0), mark="Release", label="release",
          fx=[FX("cone", anchor="front", length=10, angle=50, dur=0.5, color="dark"),
              FX("debris", anchor="front", dist=4, count=12, size=1.6, dur=0.9, color="dark"),
              FX("shake", intensity=0.5, dur=0.3)]),
        Cut("Bring It Down", window=0.6,
            strike=strike("circle", knock="down", power=16, radius=30, centre=50, smoulder=False),
            notes="Both fists hauled down: the mountain plunges at once (0.3 s later) instead of after its full 1.2 s "
                  "shadow, but it shatters instead of smouldering for 4 s."),
        # both fists hauled down from overhead: the mountain plunges
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.25, 0.9, -0.2, 0.85),
                  L=(-0.25, 0.9, -0.2, 0.85), feet=wide(1.2)), ease="inout"),
        K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.3, -0.75, -0.55, 0.88),
                 L=(-0.3, -0.75, -0.55, 0.88), feet=wide(1.3)), snap=0.2, tier="Heavy", payoff=True,
          hit=(0.3, 0.45), hold=0.5, sfx=["thunder_sovereign/mountain_fall"],
          fx=[FX("ring", anchor="front", dist=50, radius=30, dur=0.9, width=4.0, count=3, color="accent", delay=0.3),
              FX("burst", anchor="front", dist=50, size=8.0, count=50, dur=1.6, color="second", motif="rock",
                 delay=0.3),
              FX("debris", anchor="front", dist=50, count=26, size=2.6, dur=1.8, delay=0.3),
              FX("shake", intensity=1.0, dur=0.7, delay=0.3)]),
        Tail("He straightens and dusts off his palms while the dust settles."),
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.1, -0.2, -0.85, 0.6),
                  L=(0.1, -0.15, -0.85, 0.55), feet=stand(0.8)), ease="inout",
          fx=[FX("burst", anchor="front", dist=50, size=5.0, count=30, dur=2.4, color="dark", motif="dust")]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.2, -0.15, -0.85, 0.6),
                  L=(0.2, -0.2, -0.85, 0.55), feet=stand(0.8)),
          fx=[FX("burst", anchor="hands", size=0.8, count=8, dur=0.5, color="dark", motif="dust")]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.1, -0.2, -0.85, 0.6),
                  L=(0.1, -0.15, -0.85, 0.55), feet=stand(0.8)), hold=0.25),
    ], notes="Straddle the mountain, deadlift it, press it overhead, hurl it; recast: haul it down at once; dust off."),
    strike=strike("circle", knock="down", power=16, radius=30, centre=50, at="Release", delay=1.2, smoulder=4),
    release_strike=strike("circle", knock="back", power=20, radius=50, centre=50, at="Release", ground_fliers=2),
    hold_fx=[FX("zone", anchor="front", dist=50, radius=30, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== F: Thunder That Ended the Titans
# 0-1.5 s the windup: hand to the sky (rolling thunder: the warning), up onto the thunder throne (SuperArmorStart as he
# leaves the ground). Three aimed bolts (at the cursor) at ~1.8, 2.2 and 2.6 s; he sits back (lock ~3.0 s) and game code
# plays F_Throne while the 9 s storm walks the ground, then F_LastThunder (the 60-stud strike), or F_Unthroned if 30%
# of his health is taken in 3 s. Hold: the bolts are skipped and the release is the LastThunder throw, bigger (90 studs).
THRONE = S(lt=(-4, 0, 0), lt_p=(0, 3.4, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.5, -0.55, -0.45, 0.62),
           L=(-0.5, -0.55, -0.45, 0.62), legs=SEATED, air=True)
F = Move(
    tap=Clip([
        # his right hand rises to the sky; the sky goes violet-black
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.25, 0.95, -0.1, 0.92),
                 L=(-0.45, -0.55, 0.1, 0.55), feet=stand(0.8)), ease="inout", hold=0.2, tremble=1.2,
          sfx=["thunder_sovereign/storm_call"],
          fx=[FX("darken", intensity=0.75, dur=11.0),
              FX("field", anchor="feet", radius=120, dur=10.5, color="main"),
              FX("lightning", anchor="hand_r", dist=0, count=5, dur=0.4, sky=True, color="accent"),
              FX("flash", intensity=0.3, dur=0.15, color="core")]),
        # he rises seated on a throne of thunderheads, hands on its arms
        K(0.8, THRONE, ease="inout", mark=["VFX_Rise@-0.8", "VFX_Windup", "SuperArmorStart@-0.8"], label="gather",
          fx=[FX("hero", shape="storm", species="crown", anchor="feet", dist=0, size=120, strike=0.1, dur=10.0,
                 color="accent", color2="main"),
              FX("pillar", anchor="feet", radius=6, height=140, dur=1.0, color="main"),
              FX("lift", anchor="feet", radius=60, count=34, dur=2.0, color="second")]),
        # three aimed bolts hurled from the throne: overhand right...
        K(0.2, tweak(THRONE, ut=(10, -30, 0), R=(0.4, 0.9, 0.3, 0.88), L=(-0.5, -0.4, -0.5, 0.7)), ease="inout",
          label="release"),
        K(0.09, tweak(THRONE, ut=(-14, 25, 0), R=(-0.1, 0.0, -1, 0.92), L=(-0.6, -0.3, 0.2, 0.7)),
          snap=0.2, tier="Heavy", hit=True, sfx=["thunder_sovereign/whip_crack"],
          fx=[FX("lightning", anchor="front", dist=30, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="front", dist=30, radius=14, dur=0.6, width=2.0, color="main"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # ...sidearm left...
        K(0.22, tweak(THRONE, ut=(0, 35, 0), L=(-0.8, 0.3, 0.45, 0.88), R=(0.5, -0.4, -0.5, 0.7)), ease="inout"),
        K(0.09, tweak(THRONE, ut=(-6, -30, 0), L=(0.3, 0.1, -0.95, 0.92), R=(0.6, -0.3, 0.2, 0.7)),
          snap=0.2, tier="Heavy", hit=True, sfx=["thunder_sovereign/whip_crack"],
          fx=[FX("lightning", anchor="front", dist=45, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="front", dist=45, radius=14, dur=0.6, width=2.0, color="main"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # ...and a backhand right, flung across
        K(0.22, tweak(THRONE, ut=(0, 35, 0), R=(-0.7, 0.3, -0.5, 0.75), L=(-0.5, -0.4, -0.3, 0.7)), ease="inout"),
        K(0.09, tweak(THRONE, ut=(4, -35, 0), R=(0.85, 0.2, -0.45, 0.92), L=(-0.5, -0.4, -0.3, 0.7)),
          snap=0.2, tier="Heavy", hit=True, hold=0.1, sfx=["thunder_sovereign/whip_crack"],
          fx=[FX("lightning", anchor="front", dist=60, count=5, dur=0.4, sky=True, color="accent"),
              FX("ring", anchor="front", dist=60, radius=14, dur=0.6, width=2.0, color="main"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # he settles back into the throne while the storm walks the ground
        K(0.3, tweak(THRONE, head=(-14, 0, 0)), ease="inout", hold=0.1),
        Tail("He sits back on the throne, chin high, looking down on the storm he made."),
        K(0.4, tweak(THRONE, ut=(8, -6, 0), head=(-16, -10, 0)), ease="inout", hold=0.3,
          mark="SuperArmorEnd@+0.3",
          fx=[FX("lightning", anchor="front", dist=25, count=4, dur=0.4, sky=True, color="accent", delay=0.2)]),
    ], notes="Hand to the sky, rise on a thunder throne (1.5 s), three aimed bolts from the seat; he sits back on the "
             "throne for the storm.", end_rest=False),
    strike=strike("circle", knock="down", power=10, radius=10, centre=40, aimed=True, storm_s=9, storm_radius=120),
    release_strike=strike("circle", knock="back", power=25, radius=90, at="VFX_Ultimate", aimed=True),
    motion=rise("VFX_Rise", "VFX_Windup", 50, 9.0),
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
      sfx=["thunder_sovereign/crown_glint"],
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=1.0, color="accent", motif="star")]),
    # he raises that arm to the sky and the lightning comes down into it
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.1, 0.95, 0.05, 0.92),
             L=(-0.5, -0.5, 0.05, 0.7), feet=tiptoe(0.6)), ease="inout", sfx=["thunder_sovereign/whip_crack"],
      fx=[FX("pillar", anchor="feet", radius=5, height=150, dur=1.0, sky=True, color="accent"),
          FX("lightning", anchor="hand_r", dist=0, count=5, dur=0.5, sky=True, color="accent"),
          FX("flash", intensity=0.5, dur=0.2, color="core")]),
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(14, 0, 0), head=(-16, 0, 0), R=(0.1, 0.95, 0.05, 0.92),
             L=(-0.6, -0.4, 0.05, 0.75), feet=tiptoe(0.6)), hold=0.8, tremble=2.4,
      fx=[FX("aura", anchor="root", size=2.0, dur=1.2, color="accent")]),
    # he rises into the air and lifts both hands to his brow: he crowns himself
    K(0.7, S(lt=(6, 0, 0), lt_p=(0, 2.6, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.15, 0.85, -0.35, 0.5),
             L=(0.15, 0.85, -0.35, 0.5), feet=air(0.3, 0.3), legs=DIVE_AIR, air=True), ease="inout",
      mark="VFX_Windup", hold=0.35, tremble=1.0, sfx=["thunder_sovereign/storm_call"],
      fx=[FX("rays", anchor="feet", radius=30, count=8, height=160, dur=2.2, color="accent"),
          FX("lift", anchor="feet", radius=36, count=30, dur=1.6, color="main")]),
    # the change: arms flung wide, the crown of standing lightning blazes
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 3.2, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.9, 0.45, 0.1, 0.92),
              L=(-0.9, 0.45, 0.1, 0.92), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.2,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="crown", anchor="head", dist=0, size=14, strike=0.15, dur=5.0,
             color="accent", color2="main"),
          FX("lightning", anchor="root", dist=0, count=5, dur=0.5, sky=True, color="accent"),
          FX("ring", anchor="feet", radius=50, dur=1.0, width=4.0, count=3, color="main"),
          FX("burst", anchor="root", size=6.0, count=54, dur=1.0, color="core", motif="bolt"),
          FX("shake", intensity=1.1, dur=0.7)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.3, 0), ut=(12, 0, 0), head=(-10, 0, 0), R=(0.85, 0.5, 0.15, 0.92),
             L=(-0.85, 0.5, 0.15, 0.92), legs=STAR_AIR, air=True), hold=0.6, tremble=1.4,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="accent"),
          FX("hero", shape="bird", species="eagle", anchor="feet", dist=0, size=16, strike=1.4, dur=3.4,
             color="second", color2="accent")]),
    # he settles to the ground and lifts his left forearm for the golden eagle, the right fist on his hip
    K(0.8, S(lt=(4, -10, 0), lt_p=(0, -0.1, 0), ut=(8, -8, 0), head=(-6, 16, 0), L=(-0.55, 0.35, -0.6, 0.7),
             lw=(0, 0, -20), R=(0.45, -0.55, 0.1, 0.55), feet=stand(0.75)), ease="inout", mark="Land", hold=0.9,
      sfx=[SFX("thunder_sovereign/eagle", delay=0.5)],
      fx=[FX("ring", anchor="feet", radius=20, dur=0.8, width=2.0, color="main"),
          FX("burst", anchor="hand_l", size=2.0, count=16, dur=1.2, color="second", motif="feather", delay=0.5)]),
], notes="Bowed over the lot he drew, opens his hand, takes the lightning, rises, crowns himself, offers the eagle a perch.")


# =========================================================================================== v5 extras
# Passive (The Cyclopes' Gift): landing from a fall onto lower ground. He lands in a wide straddle, arms flung out with
# the palms down, and a 10-stud thunder-shock rolls out from his feet (tier 1; no fall damage).
THUNDER_LANDING = Extra("ThunderLanding", Clip([
    K(0, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.6, 0.6, 0.2, 0.85),
           L=(-0.6, 0.6, 0.2, 0.85), feet=air(0.5, 0.6), air=True)),
    K(0.12, S(lt=(-18, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.88, -0.4, 0.05, 0.88),
              L=(-0.88, -0.4, 0.05, 0.88), feet=wide(1.4, 0.1)), ease="in", tier="Light", hit=True, mark="Land",
      sfx=["thunder_sovereign/landing_shock"],
      fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.8, count=2, color="main"),
          FX("lightning", anchor="feet", dist=0, count=4, dur=0.35, color="accent"),
          FX("cracks", anchor="feet", radius=10, dur=1.0, color="second"),
          FX("shake", intensity=0.35, dur=0.25)]),
    K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.85, -0.45, 0.1, 0.88),
              L=(-0.85, -0.45, 0.1, 0.88), feet=wide(1.4, 0.1)), hold=0.1),
    K(0.32, REGAL, ease="inout", hold=0.1),
], notes="A fall ends in a wide straddle, arms flung out palms-down, and a 10-stud thunder-shock rolls out."),
    role="passive", strike=strike("circle", knock="back", power=4, radius=10))

# Overlay (upper body): an enemy is Overreaching. His chin comes up toward the highest one and his right palm lifts,
# crackling, as if weighing them: enemies above him can see they're marked.
SKY_GLANCE = Extra("SkyGlance", Clip([
    K(0.15, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 8, 0), head=(-26, 14, 0), R=(0.3, 0.75, -0.45, 0.75),
              rw=(0, 0, 50), L=(-0.45, -0.55, 0.1, 0.55), feet=stand(0.75)), ease="inout",
      sfx=["thunder_sovereign/crown_glint"],
      fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.6, color="accent", motif="bolt"),
          FX("lightning", anchor="hand_r", dist=0, count=2, dur=0.25, color="accent")]),
    K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 10, 0), head=(-28, 16, 0), R=(0.32, 0.78, -0.4, 0.75),
             rw=(0, 0, 50), L=(-0.45, -0.55, 0.1, 0.55), feet=stand(0.75)), ease="inout", hold=0.25, tremble=0.8),
    K(0.25, REGAL, ease="inout", hold=0.1),
], mask="upper", notes="Someone is Overreaching (upper body): chin up toward them, the right palm lifting, crackling."),
    role="overlay")

# F: the storm runs 9 s while he sits the thunder throne: he leans on one arm and turns his head over the field, the
# free hand crackling. Looped.
THRONE_IDLE = Extra("Throne", Clip([
    K(0, THRONE),
    K(0.6, tweak(THRONE, ut=(6, -10, 0), head=(-14, -24, 0), R=(0.45, -0.3, -0.6, 0.65)), ease="inout",
      sfx=["thunder_sovereign/throne"],
      fx=[FX("lightning", anchor="hand_r", dist=0, count=2, dur=0.3, color="accent")]),
    K(0.6, tweak(THRONE, ut=(6, 10, 0), head=(-14, 22, 0), L=(-0.45, -0.3, -0.6, 0.65)), ease="inout"),
    K(0.5, THRONE, ease="inout"),
], loop=True, notes="The storm: he sits the thunder throne 50 studs up, looking left and right over the field."),
    role="loop", key="F")

# F, when the storm ends: he stands on the throne with the last bolt behind his head, hurls it down in a jackknife (the
# 60-stud strike at his aim, tier 6) and drops into the burning ground. Also the hold version's throw, bigger.
LAST_BEATS = [
    K(0, THRONE),
    K(0.45, S(lt=(12, 0, 0), lt_p=(0, 3.8, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.2, 0.85, 0.45, 0.88),
              L=(-0.2, 0.85, 0.45, 0.88), feet=air(0.5, 0.2), air=True), ease="inout", label="release", hold=0.4,
      tremble=2.4, mark="SuperArmorStart", sfx=["thunder_sovereign/storm_call"],
      fx=[FX("charge", anchor="hands", size=7.0, dur=1.0, color="accent"),
          FX("ring", anchor="front", dist=40, radius=60, dur=0.9, width=2.0, color="accent"),
          FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.0, color="accent")]),
    K(0.14, S(lt=(-48, 0, 0), lt_p=(0, 3.0, 0), ut=(-16, 0, 0), head=(20, 0, 0), R=(0.2, -0.4, -0.9, 0.92),
              L=(-0.2, -0.4, -0.9, 0.92), legs=DIVE_AIR, air=True),
      snap=0.2, tier="Ultimate", hit=True, mark=["Release", "Impact", "VFX_Ultimate"],
      sfx=["thunder_sovereign/whip_crack"],
      fx=[FX("flash", intensity=0.9, dur=0.3, color="core"),
          FX("pillar", anchor="front", dist=40, radius=14, height=160, dur=1.0, sky=True, color="accent"),
          FX("lightning", anchor="front", dist=40, count=5, dur=0.5, sky=True, color="accent"),
          FX("ring", anchor="front", dist=40, radius=60, dur=1.0, width=5.0, count=4, color="main"),
          FX("cracks", anchor="front", dist=40, radius=60, dur=2.4, color="second"),
          FX("debris", anchor="front", dist=40, count=26, size=2.6, dur=1.8),
          FX("shake", intensity=1.2, dur=0.9)]),
    # he drops into the burning ground, landing wide with his arms spread low
    K(0.32, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.8, -0.5, -0.2, 0.9),
              L=(-0.8, -0.5, -0.2, 0.9), feet=wide(1.3, 0.1)), ease="in", hitstop=0.12, mark=["Land", "SuperArmorEnd"],
      fx=[FX("ring", anchor="feet", radius=20, dur=0.7, width=2.4, color="main"),
          FX("lightning", anchor="feet", dist=0, count=4, dur=0.4, color="accent")]),
    # he rises to his full height, fists on his hips, while the sky still burns
    K(0.5, REGAL, ease="inout", hold=0.4,
      fx=[FX("lightning", anchor="front", dist=25, count=4, dur=0.4, sky=True, color="accent", delay=0.2),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="accent", motif="spark")]),
]
LAST_THUNDER = Extra("LastThunder", Clip(LAST_BEATS, notes="The storm ends: he stands on the throne, hurls the last "
                                                           "bolt down (60 studs, tier 6) and drops into the burning "
                                                           "ground."),
                     role="outcome", key="F",
                     strike=strike("circle", knock="back", power=25, radius=60, centre=40, stun_radius=10, stun=1.5))
F.charge = "auto"
F.release = _auto_release(Clip(LAST_BEATS))

# F, knocked off the throne (30% of his max health taken in 3 s): jolted back, he falls, lands crouched with a hand
# braced behind him (his landing thunder-shock still rolls out) and shakes his fist at the sky.
UNTHRONED = Extra("Unthroned", Clip([
    K(0, THRONE),
    K(0.12, S(lt=(26, 0, 0), lt_p=(0, 3.3, 0), ut=(18, 0, 0), head=(-20, 0, 0), R=(0.8, 0.5, 0.4, 0.85),
              L=(-0.8, 0.5, 0.4, 0.85), legs=STAR_AIR, air=True), snap=0.2, hitstop=0.1,
      sfx=["thunder_sovereign/unthroned"],
      fx=[FX("burst", anchor="root", size=3.0, count=30, dur=0.8, color="accent", motif="bolt"),
          FX("flash", intensity=0.4, dur=0.15, color="core")]),
    K(0.4, S(lt=(16, 0, 0), lt_p=(0, 1.2, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.7, 0.7, -0.2, 0.85),
             L=(-0.7, 0.3, 0.4, 0.85), feet=air(0.6, 0.5), legs=TUCK, air=True), ease="in"),
    K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -1.0, 0), ut=(-2, 0, 0), head=(-10, 0, 0), R=(0.4, -0.3, -0.6, 0.8),
             L=(-0.6, -0.75, 0.45, 0.9), feet=squat(1.2)), ease="in", tier="Light", hit=True, mark="Land",
      sfx=["thunder_sovereign/landing_shock"],
      fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="main"),
          FX("debris", anchor="feet", count=12, size=1.4, dur=1.0)]),
    # and shakes his fist at the sky
    K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.6, 0), ut=(6, 0, 0), head=(-24, 0, 0), R=(0.2, 0.95, -0.15, 0.6),
             L=(-0.6, -0.75, 0.45, 0.9), feet=squat(1.1)), ease="inout"),
    K(0.1, S(lt=(-2, 0, 0), lt_p=(0, -0.6, 0), ut=(6, 0, 0), head=(-24, 0, 0), R=(0.25, 0.9, -0.05, 0.62),
             L=(-0.6, -0.75, 0.45, 0.9), feet=squat(1.1))),
    K(0.1, S(lt=(-2, 0, 0), lt_p=(0, -0.6, 0), ut=(6, 0, 0), head=(-24, 0, 0), R=(0.2, 0.95, -0.15, 0.6),
             L=(-0.6, -0.75, 0.45, 0.9), feet=squat(1.1)), hold=0.2,
      fx=[FX("lightning", anchor="hand_r", dist=0, count=3, dur=0.3, sky=True, color="accent")]),
], notes="Knocked off the throne: jolted back, a fall, a crouched landing braced on one hand, a fist shaken at the sky."),
    role="outcome", key="F", strike=strike("circle", knock="back", power=4, radius=10))

KIT = Kit("The Thunder Sovereign", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[THUNDER_LANDING, SKY_GLANCE, THRONE_IDLE, LAST_THUNDER, UNTHRONED],
          notes="v5: Point to the Sky, Second Descent and Bring It Down recasts; the 9 s storm on the throne with its "
                "LastThunder and Unthroned outcomes; the landing thunder-shock and the look up at the Overreaching.")
