"""The Shapeshifting Trickster (God Tier, Form; a knife): the gods' blood-brother who lies, laughs and shifts skins.

He never stands square: the weight is always on one hip, the head always cocked, a grin in every hold, and
every attack ends in a little piece of mockery. He is light, quick and sly until they bind him, and then he
shakes the earth.
  M1   four tricks: a sly crouch that whips the knife up and out, a duck under the counter with a waist-high
       backhand slice, a spin into a roundhouse kick thumbing his nose, and a wildfire palm shoved in their chest.
  Z    Too Young to Swear: he plucks the mistletoe sprig from behind his ear, twirls it before his grinning face,
       glances both ways on tiptoe, flicks it off his fingertips and shushes with a finger to his lips.
  X    Skin After Skin: he curls small, springs into a salmon's leap and flips head over heels through the
       green-orange flash of the shift, and lands on all fours in his new skin with a shake of the head.
  C    Insults at the Sea-Giant's Feast: he raises a cup, laughs, jabs his finger at three guests in turn, cups his
       hands to his mouth and roars the worst secret of all, then sweeps a deep, mocking bow.
  V    The Net He Wove: he whirls the net round over his head, flings it wide with both hands, and hauls the catch
       back hand over hand before planting a foot on it.
  F    Bound Beneath the Serpent: chains strike him to his knees with his arms dragged down behind him; three times
       he writhes and the earth shakes; he curls tight as the chains crack, bursts free in wildfire, and laughs.
  Awaken  Unbound at the World's End: kneeling with his wrists shackled, he chuckles, laughs out loud, strains
       his wrists apart until the chains snap (the change), backflips up out of the wildfire and beckons them on.
"""
from powers_v4_lib import *  # noqa: F401,F403
import math as _m


# ---- a clean somersault -------------------------------------------------------------------------------------------
# The library's flip= keeps its pitch offset for the rest of the clip (later poses stay tucked, airborne and are not
# floor-corrected), so the flip is written out by hand: monotonic pitch keys, then a 0.012 s key writes the same
# rotation back at its natural angle.
def _rx(v, deg):
    a = _m.radians(deg); c, s = _m.cos(a), _m.sin(a)
    return (v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c) + tuple(v[3:])


def _wrap(a):
    return (a + 180.0) % 360.0 - 180.0


def somersault(spec, total, dt, steps=4, bump=0.35, **kw):
    lt = spec.get("lt", (0, 0, 0)); ut = spec.get("ut", (0, 0, 0)); hd = spec.get("head", (0, 0, 0))
    base = _wrap(lt[0] + ut[0]); out = []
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


# ---- recurring poses -----------------------------------------------------------------------------------------------
# the slouch: weight on the back hip, knife held low and loose, left hand idle, head cocked and grinning
SLOUCH = S(lt=(2, 18, -6), lt_p=(0, -0.3, 0), ut=(2, -10, 4), head=(-4, -12, 12), R=(0.55, -0.6, -0.25, 0.85),
           aim=(0.35, -0.35, -0.85), L=(-0.4, -0.55, 0.15, 0.7), lw=(0, 0, -20), feet=stand(0.7))
# down on all fours like an animal, knife hand flat on the ground
ALL_FOURS = S(lt=(-46, 0, 0), lt_p=(0, -1.15, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.4, -0.9, -0.3, 1),
              aim=(0.3, -0.2, -0.9), L=(-0.4, -0.9, -0.3, 1), lw=(50, 0, 0), feet=squat(1.0))
# chained: on his knees, arms dragged down and back behind him
CHAINED = dict(R=(0.4, -0.75, 0.55, 1), aim=(0.45, -0.6, 0.65), L=(-0.4, -0.75, 0.55, 1), lw=(30, 0, 0),
               feet=kneel("R"), legs=SEIZA)

# =========================================================================================== M1: four tricks
M1 = [
    # 1. a sly crouch, knife tucked by his left hip, then whipped up and out to the right
    Clip([
        K(0.14, S(lt=(-14, 18, 4), lt_p=(0, -0.75, 0), ut=(-8, 30, 2), head=(10, -40, 10), R=(-0.55, -0.45, -0.35, 0.7),
                  aim=(-0.7, -0.3, -0.6), L=(-0.25, -0.35, -0.6, 0.6), feet=lunge("L", 1.15))),
        K(0.07, S(lt=(-6, -16, -10), lt_p=(0, -0.6, 0), ut=(-2, -30, -6), head=(4, 30, 6), R=(0.85, 0.45, -0.45, 1),
                  aim=(0.7, 0.55, -0.45), L=(-0.6, -0.2, 0.3, 0.8), feet=lunge("L", 1.15)),
          ease="linear", snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=-35, spin=1, width=1.0, dur=0.2, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.35, color="accent", motif="spark")]),
        # a quick twirl of the knife into a reverse grip, head cocked
        K(0.16, S(lt=(-2, -14, -8), lt_p=(0, -0.5, 0), ut=(0, -20, -4), head=(-2, 24, 14), R=(0.7, 0.05, -0.45, 0.85),
                  aim=(0.25, -0.9, -0.3), L=(-0.55, -0.35, 0.25, 0.75), feet=lunge("L", 1.15)), hold=0.12),
    ], notes="From a sly crouch with the knife at his left hip, whipped up and out to the right, twirled to reverse grip."),
    # 2. a duck under the counter: low, almost sitting, a waist-high backhand slice right-to-left
    Clip([
        K(0.13, S(lt=(-30, -16, -10), lt_p=(0, -1.1, 0), ut=(-12, -30, -6), head=(18, 26, -10),
                  R=(0.85, 0.0, -0.1, 0.9), aim=(0.75, 0.0, -0.65), L=(-0.3, -0.3, -0.7, 0.7), feet=wide(1.2))),
        K(0.08, S(lt=(-26, 18, 8), lt_p=(0, -1.15, 0), ut=(-10, 34, 6), head=(16, -30, -12), R=(-0.75, -0.15, -0.6, 1),
                  aim=(-0.75, -0.05, -0.6), L=(0.15, -0.2, 0.55, 0.7), feet=wide(1.2)),
          ease="linear", snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=9, arc=180, tilt=6, spin=-1, width=1.1, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.35, color="second", motif="spark")]),
        K(0.18, S(lt=(-18, 14, 6), lt_p=(0, -1.0, 0), ut=(-6, 24, 4), head=(8, -22, -16), R=(-0.6, -0.25, -0.55, 0.9),
                  aim=(-0.55, -0.2, -0.75), L=(0.2, -0.3, 0.5, 0.7), feet=wide(1.2)), hold=0.1),
    ], notes="Ducks almost to sitting under the counter and slices backhand across at waist height, head cocked."),
    # 3. the mocking spin kick: a turn on his left foot into a right roundhouse, thumb on his nose
    Clip([
        K(0.12, S(lt=(0, 20, 0), lt_p=(0, -0.4, 0), ut=(0, 10, 0), head=(-4, -18, 10), R=(0.6, -0.3, 0.3, 0.8),
                  aim=(0.3, -0.6, -0.6), L=(-0.08, 0.5, -0.3, 0.35), lw=(0, 90, 0), feet=one_leg("L", 0.6))),
        K(0.24, S(lt=(0, 20, 0), lt_p=(0, -0.3, 0), ut=(0, 10, 0), head=(-4, -18, 10), R=(0.7, -0.2, 0.3, 0.85),
                  aim=(0.3, -0.6, -0.6), L=(-0.08, 0.5, -0.3, 0.35), lw=(0, 90, 0), feet=one_leg("L", 0.6)),
          spin=-360, ease="inout",
          fx=[FX("trail", anchor="root", dur=0.3, width=2.4, afterimages=3, color="main")]),
        K(0.08, S(lt=(8, 24, -22), lt_p=(0, -0.3, 0), ut=(4, 8, -8), head=(-6, -24, 18), R=(0.75, -0.35, 0.3, 0.9),
                  aim=(0.4, -0.5, -0.6), L=(-0.08, 0.5, -0.3, 0.35), lw=(0, 90, 0),
                  feet={"L": (-0.4, 0.0, 0), "R": (1.2, -0.3, 1.4, -10)},
                  legs={"RightUpperLeg": (30, 0, 82), "RightLowerLeg": (-6, 0, 0), "RightFoot": (-25, 0, 0)}),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=200, tilt=40, spin=-1, width=1.4, dur=0.22, color="accent",
                 particles=True),
              FX("burst", anchor="front", dist=3, size=1.2, count=12, dur=0.45, color="main", motif="spark")]),
        K(0.2, S(lt=(-6, 14, 0), lt_p=(0, -0.55, 0), ut=(-2, 6, 0), head=(-6, -10, 18), R=(0.6, -0.45, -0.1, 0.85),
                 aim=(0.35, -0.4, -0.85), L=(-0.08, 0.5, -0.3, 0.35), lw=(0, 90, 0), feet=wide(1.0)), hold=0.12),
    ], notes="A turn on his left foot into a right roundhouse kick, thumb on his nose all the way round."),
    # 4. the wildfire palm: knife hand drawn back, left palm cocked at the hip, then shoved in their chest (8 studs)
    Clip([
        K(0.16, S(lt=(-10, -30, 0), lt_p=(0, -0.85, 0), ut=(-4, -18, 0), head=(6, 30, 8), R=(0.55, 0.1, 0.6, 0.85),
                  aim=(0.6, 0.3, 0.7), L=(-0.45, -0.25, 0.35, 0.55), lw=(0, 0, 70), feet=lunge("R", 1.1)),
          hold=0.06, tremble=1.2,
          fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.25, color="accent")]),
        K(0.08, S(lt=(-18, 28, 0), lt_p=(0, -0.85, 0), ut=(-8, 18, 0), head=(10, -26, 6), R=(0.6, -0.1, 0.55, 0.9),
                  aim=(0.6, -0.1, 0.75), L=(0.0, 0.1, -1, 1), lw=(-80, 0, 0), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.09, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="hand_l", length=12, angle=50, dur=0.35, color="main"),
              FX("burst", anchor="hand_l", size=2.0, count=18, dur=0.5, color="accent", motif="ember"),
              FX("ring", anchor="hand_l", radius=6, dur=0.35, width=1.0, air=True, color="main")]),
        K(0.22, S(lt=(-12, 22, 0), lt_p=(0, -0.75, 0), ut=(-4, 12, 0), head=(4, -20, 16), R=(0.55, -0.2, 0.5, 0.9),
                  aim=(0.5, -0.3, 0.75), L=(-0.05, 0.05, -0.95, 0.95), lw=(-70, 0, 0), feet=lunge("L", 1.6)),
          hold=0.14),
    ], notes="Knife hand drawn back, left palm cocked low and shoved into the chest in a burst of wildfire (8 studs)."),
]

# =========================================================================================== Z: Too Young to Swear
Z = Move(
    tap=Clip([
        # plucks the sprig from behind his right ear with his left hand
        K(0.3, S(lt=(2, -12, 6), lt_p=(0, -0.3, 0), ut=(2, -14, 4), head=(-4, 10, -18), R=(0.55, -0.6, -0.1, 0.85),
                 aim=(0.35, -0.4, -0.8), L=(0.12, 0.55, 0.1, 0.42), lw=(0, -60, 0), feet=stand(0.7)), ease="inout",
          hold=0.12,
          fx=[FX("burst", anchor="hand_l", size=0.8, count=8, dur=0.5, color="second", motif="leaf")]),
        # brings it before his grinning face and twirls it
        K(0.3, S(lt=(-2, 8, -4), lt_p=(0, -0.35, 0), ut=(-2, 6, -4), head=(10, -6, 18), R=(0.55, -0.6, -0.1, 0.85),
                 aim=(0.35, -0.4, -0.8), L=(-0.05, 0.4, -0.45, 0.5), lw=(0, 40, 30), feet=stand(0.7)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=0.9, count=10, dur=0.6, color="main", motif="spark")]),
        K(0.18, S(lt=(-2, 8, -4), lt_p=(0, -0.35, 0), ut=(-2, 6, -4), head=(10, -10, 22), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.05, 0.42, -0.45, 0.5), lw=(0, -40, -30), feet=stand(0.7)),
          ease="inout"),
        # hunched up on tiptoe, glancing left... and right
        K(0.24, S(lt=(-12, 0, 0), lt_p=(0, -0.2, 0), ut=(-10, 0, 0), head=(4, 46, 0), R=(0.45, -0.35, -0.3, 0.6),
                  aim=(0.2, -0.5, -0.85), L=(-0.25, 0.05, -0.45, 0.5), feet=tiptoe(0.45)), ease="inout"),
        K(0.24, S(lt=(-12, 0, 0), lt_p=(0, -0.2, 0), ut=(-10, 0, 0), head=(4, -46, 0), R=(0.45, -0.35, -0.3, 0.6),
                  aim=(0.2, -0.5, -0.85), L=(-0.25, 0.05, -0.45, 0.5), feet=tiptoe(0.45)), ease="inout"),
        # the dart cocked back by his left shoulder
        K(0.18, S(lt=(4, 30, 0), lt_p=(0, -0.5, 0), ut=(2, 20, 0), head=(-2, -28, 10), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.55, 0.35, 0.35, 0.75), lw=(0, 0, -40), feet=lunge("R", 1.0)),
          label="gather", hold=0.15, tremble=0.8,
          fx=[FX("charge", anchor="hand_l", size=1.5, dur=0.35, color="main")]),
        # flicked off the fingertips: small, fast and straight
        K(0.07, S(lt=(-10, -22, 0), lt_p=(0, -0.55, 0), ut=(-4, -14, 0), head=(8, 20, 6), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.1, 0.05, -1, 1), lw=(-40, 0, 0), feet=lunge("L", 1.3)),
          snap=0.18, hitstop=0.08, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=100, speed=200, color="main", trail=True,
                 impact=True),
              FX("burst", anchor="hand_l", size=1.0, count=12, dur=0.4, color="second", motif="spark"),
              FX("flash", intensity=0.2, dur=0.1, color="second")]),
        # a finger to his lips: shh
        K(0.28, S(lt=(-2, -8, 6), lt_p=(0, -0.35, 0), ut=(-2, -6, 4), head=(-2, 10, 18), R=(0.55, -0.55, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.02, 0.48, -0.35, 0.34), lw=(0, 90, 0), feet=stand(0.7)),
          ease="inout", hold=0.5,
          fx=[FX("burst", anchor="head", size=1.2, count=10, dur=1.0, color="accent", motif="note")]),
    ], notes="Plucks the sprig from behind his ear, twirls it before his grin, glances both ways on tiptoe, flicks it, "
             "and shushes."),
    strike=strike("line", knock="none", power=0, reach=100, width=8.6),
    hold_fx=[FX("charge", anchor="hand_l", size=1.4, dur=0.4, loop=True, color="main"),
             FX("summon", anchor="root", dist=-1, count=1, size=2.0, dur=1.4, color="main")],
)

# =========================================================================================== X: Skin After Skin
X = Move(
    tap=Clip([
        # curls small, arms wrapped round his knees, the wildfire gathering
        K(0.26, S(lt=(-40, 0, 0), lt_p=(0, -1.45, 0), ut=(-26, 0, 0), head=(16, 0, 0), R=(0.25, -0.6, -0.55, 0.65),
                  aim=(0.3, -0.7, 0.6), L=(-0.25, -0.6, -0.55, 0.65), feet=squat(0.7)), ease="inout",
          label="gather", hold=0.2, tremble=1.4,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.5, color="main")]),
        # springs into a salmon's leap, arms forward together, body stretched head-first
        K(0.22, S(lt=(-50, 0, 0), lt_p=(0, 2.2, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.08, 0.2, -1, 1),
                  aim=(0.0, 0.3, -1), L=(-0.08, 0.2, -1, 1), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="out", mark=["VFX_Leap", "IFrameStart"], label="release",
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
              FX("burst", anchor="feet", size=2.2, count=20, dur=0.6, color="second", motif="drop")]),
        # head over heels through the shift
        *somersault(S(lt=(-20, 0, 0), lt_p=(0, 2.0, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.4, -0.2, -0.7, 0.8),
                      aim=(0.3, -0.5, -0.8), L=(-0.4, -0.2, -0.7, 0.8), feet=air(0.4, 0.5), air=True),
                    -360, 0.36, mark=["ModelSwap", "VFX_Transform"],
                    fx=[FX("flash", intensity=0.35, dur=0.15, color="accent"),
                        FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
                        FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="accent", motif="star")]),
        # lands on all fours in the new skin: a splash that knocks them back 12 studs
        K(0.16, ALL_FOURS, ease="in", hitstop=0.14, hit=True, mark=["Land", "IFrameEnd"],
          fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=2.4, count=2, color="main"),
              FX("burst", anchor="feet", size=3.4, count=36, dur=0.9, color="second", motif="drop"),
              FX("cracks", anchor="feet", radius=12, dur=1.4, color="accent"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # an animal shake of the head
        K(0.14, tweak(ALL_FOURS, head=(26, 28, 18)), ease="inout"),
        K(0.14, tweak(ALL_FOURS, head=(26, -28, -18)), ease="inout"),
        K(0.14, tweak(ALL_FOURS, head=(30, 10, 6)), ease="inout"),
        # sits up on his heels, looking pleased with himself
        K(0.4, S(lt=(-6, 14, 0), lt_p=(0, -0.95, 0), ut=(2, 8, 0), head=(-6, -14, 16), R=(0.6, -0.55, -0.35, 0.8),
                 aim=(0.35, -0.3, -0.85), L=(-0.55, -0.5, -0.4, 0.8), feet=squat(1.0)), ease="inout", hold=0.55,
          fx=[FX("aura", anchor="root", size=1.8, dur=1.6, color="main"),
              FX("burst", anchor="root", size=2.0, count=16, dur=1.2, color="accent", motif="spark")]),
    ], notes="Curls small, springs into a salmon's leap, flips through the green-orange flash of the shift, lands on "
             "all fours, shakes his head."),
    strike=strike("circle", knock="back", power=12, radius=12, at="Land"),
    motion=leap("VFX_Leap", "Land", 45, 8),
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.2, count=8, dur=0.4, loop=True, color="accent", motif="smoke")],
)

# =========================================================================================== C: Insults at the Sea-Giant's Feast
C = Move(
    tap=Clip([
        # a cup raised high in his left hand: a toast to the table
        K(0.3, S(lt=(6, 10, -6), lt_p=(0, -0.3, 0), ut=(6, 6, -4), head=(-10, -6, 12), R=(0.55, -0.6, -0.1, 0.85),
                 aim=(0.35, -0.4, -0.8), L=(-0.4, 0.9, -0.2, 0.95), lw=(0, 0, -20), feet=stand(0.7)), ease="inout",
          hold=0.1),
        # throws his head back and laughs
        K(0.3, S(lt=(16, 6, -4), lt_p=(0, -0.35, 0), ut=(16, 4, 0), head=(-30, 0, 6), R=(0.4, -0.25, -0.45, 0.6),
                 aim=(0.2, -0.3, -0.9), L=(-0.45, 0.85, -0.1, 0.95), lw=(0, 0, -20), feet=stand(0.7)), ease="inout",
          hold=0.2, tremble=1.6,
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=1.0, color="main", motif="glyph")]),
        # jabs his finger at three guests in turn: you, you, and you
        K(0.14, S(lt=(-10, 30, 0), lt_p=(0, -0.5, 0), ut=(-6, 16, 0), head=(6, -10, -10), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.7, 0.1, -0.7, 1), lw=(-10, 0, 0), feet=lunge("L", 1.1)),
          snap=0.15,
          fx=[FX("burst", anchor="front", dist=14, size=1.6, count=10, dur=0.7, color="main", motif="glyph")]),
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(6, 0, 10), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.1, 0.12, -1, 1), lw=(-10, 0, 0), feet=lunge("L", 1.1)),
          snap=0.15,
          fx=[FX("burst", anchor="front", dist=18, size=1.6, count=10, dur=0.7, color="main", motif="glyph")]),
        K(0.14, S(lt=(-10, -26, 0), lt_p=(0, -0.5, 0), ut=(-6, -16, 0), head=(6, 10, -10), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.55, 0.12, -0.8, 1), lw=(-10, 0, 0), feet=lunge("L", 1.1)),
          snap=0.15,
          fx=[FX("burst", anchor="front", dist=14, size=1.6, count=10, dur=0.7, color="main", motif="glyph")]),
        # hands cupped round his mouth, leaning back to fill his lungs
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.15, 0.4, -0.35, 0.38),
                  aim=(0.1, -0.2, -1), L=(-0.15, 0.4, -0.35, 0.38), lw=(0, 70, 0), feet=lunge("L", 1.1)),
          ease="inout", label="gather", hold=0.2, tremble=1.0,
          fx=[FX("charge", anchor="head", size=1.8, dur=0.4, color="main")]),
        # and roars the worst secret of all: a 40-stud cone of sneering rune-words
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, 0.35, -0.5, 0.42),
                 aim=(0.1, -0.2, -1), L=(-0.15, 0.35, -0.5, 0.42), lw=(0, 70, 0), feet=lunge("L", 1.4)),
          snap=0.18, hitstop=0.12, hit=True, mark="Release", label="release",
          fx=[FX("cone", anchor="front", length=40, angle=60, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=14, size=3.0, count=30, dur=1.2, color="main", motif="glyph"),
              FX("burst", anchor="front", dist=28, size=3.0, count=24, dur=1.2, color="accent", motif="spark"),
              FX("ring", anchor="head", radius=8, dur=0.5, width=1.0, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, 0.35, -0.5, 0.42),
                 aim=(0.1, -0.2, -1), L=(-0.15, 0.35, -0.5, 0.42), lw=(0, 70, 0), feet=lunge("L", 1.4)), hold=0.15,
          tremble=0.8),
        # a deep, flourishing, entirely insincere bow
        K(0.36, S(lt=(-40, 0, 0), lt_p=(0, -0.55, 0), ut=(-14, 0, 0), head=(-10, 0, 14), R=(0.85, -0.05, 0.45, 0.95),
                  aim=(0.6, 0.2, 0.75), L=(-0.2, -0.15, -0.55, 0.5), lw=(0, 0, 60), feet=lunge("R", 0.8)),
          ease="inout", hold=0.45),
    ], notes="Raises a cup, laughs, jabs his finger at three guests in turn, cups his hands and roars the worst secret, "
             "then bows deep and insincere."),
    strike=strike("cone", knock="back", power=8, reach=40, angle=60),
    hold_fx=[FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="head", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="glyph")],
)

# =========================================================================================== V: The Net He Wove
V = Move(
    tap=Clip([
        # the net bunched in his left hand, swung round once over his head
        K(0.24, S(lt=(4, -20, 0), lt_p=(0, -0.45, 0), ut=(4, -12, 0), head=(-14, 16, 6), R=(0.6, -0.5, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.3, 0.85, 0.35, 0.95), lw=(0, 0, 30), feet=wide(0.95)), ease="inout"),
        K(0.24, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(4, 0, 0), head=(-16, 0, 6), R=(0.6, -0.5, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.45, 0.85, 0.2, 0.95), lw=(0, 0, -30), feet=wide(0.95)), ease="inout",
          fx=[FX("ring", anchor="head", radius=6, dur=0.8, width=1.0, color="main")]),
        K(0.24, S(lt=(4, 20, 0), lt_p=(0, -0.45, 0), ut=(4, 12, 0), head=(-14, -16, 6), R=(0.6, -0.5, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.3, 0.85, -0.4, 0.95), lw=(0, 0, -30), feet=wide(0.95)), ease="inout"),
        # both hands take it and draw back to the right for the cast
        K(0.22, S(lt=(8, -40, 0), lt_p=(0, -0.6, 0), ut=(6, -24, 0), head=(-6, 40, 4), R=(0.8, 0.3, 0.45, 0.9),
                  aim=(0.6, 0.5, 0.6), L=(0.55, 0.3, 0.25, 0.8), lw=(0, 0, 40), feet=lunge("L", 1.2)),
          label="gather", hold=0.15, tremble=0.9,
          fx=[FX("charge", anchor="hands", size=2.0, dur=0.4, color="main")]),
        # flung wide with both hands: the net of green thread spreads in the air
        K(0.1, S(lt=(-16, 24, 0), lt_p=(0, -0.75, 0), ut=(-8, 16, 0), head=(10, -20, 0), R=(0.6, 0.35, -0.85, 1),
                 aim=(0.6, 0.3, -0.75), L=(-0.7, 0.3, -0.7, 1), lw=(0, 0, -30), feet=lunge("L", 1.6)),
          snap=0.18, hitstop=0.1, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hands", size=6.0, range=45, speed=80, lob=True, color="main", trail=True),
              FX("zone", anchor="front", dist=45, radius=20, dur=1.8, runes=True, color="main"),
              FX("burst", anchor="hands", size=2.0, count=18, dur=0.6, color="second", motif="ember")]),
        # hauls it back hand over hand
        K(0.2, S(lt=(6, 10, 0), lt_p=(0, -0.7, 0), ut=(4, 6, 0), head=(-4, -6, 0), R=(0.3, 0.0, -0.8, 0.95),
                 aim=(0.2, -0.3, -0.9), L=(-0.25, -0.15, 0.3, 0.6), lw=(0, 0, -30), feet=lunge("L", 1.4)),
          ease="out", mark="GrabStart",
          fx=[FX("tether", anchor="hands", dist=40, width=1.4, dur=0.8, hand=False, color="main")]),
        K(0.2, S(lt=(10, -10, 0), lt_p=(0, -0.75, 0), ut=(6, -6, 0), head=(-6, 6, 0), R=(0.3, -0.25, 0.4, 0.65),
                 aim=(0.3, -0.6, 0.4), L=(-0.25, 0.0, -0.85, 0.95), lw=(0, 0, -30), feet=lunge("L", 1.3)),
          ease="out",
          fx=[FX("tether", anchor="hands", dist=28, width=1.4, dur=0.8, hand=False, color="main")]),
        K(0.2, S(lt=(14, 12, 0), lt_p=(0, -0.8, 0), ut=(8, 8, 0), head=(-8, -8, 0), R=(0.3, 0.0, -0.8, 0.95),
                 aim=(0.2, -0.3, -0.9), L=(-0.3, -0.25, 0.4, 0.65), lw=(0, 0, -30), feet=lunge("L", 1.2)),
          ease="out",
          fx=[FX("tether", anchor="hands", dist=16, width=1.4, dur=0.8, hand=False, color="main"),
              FX("burst", anchor="front", dist=16, size=2.2, count=20, dur=0.8, color="second", motif="dust")]),
        # the catch dragged in: he plants his right foot on it, arms folded, grinning down
        K(0.3, S(lt=(4, 10, 0), lt_p=(0, -0.4, 0), ut=(6, 6, 0), head=(16, -8, 16), R=(-0.5, 0.1, -0.35, 0.45),
                 aim=(-0.3, 0.6, -0.6), L=(0.5, 0.05, -0.35, 0.45), feet={"L": (-0.55, 0.3, 0), "R": (0.5, -1.0, 0.45)}),
          ease="inout", mark="GrabEnd", hold=0.6,
          fx=[FX("ring", anchor="front", dist=3, radius=8, dur=0.7, width=1.4, color="main"),
              FX("burst", anchor="front", dist=3, size=2.0, count=16, dur=1.4, color="accent", motif="ember")]),
    ], notes="Whirls the net over his head, flings it wide with both hands, hauls the catch in hand over hand and "
             "plants a foot on it, arms folded."),
    strike=strike("point", knock="pull", power=10, radius=16, centre=45),
    hold_fx=[FX("zone", anchor="front", dist=25, radius=25, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="accent", motif="ember")],
)

# =========================================================================================== F: Bound Beneath the Serpent
F = Move(
    tap=Clip([
        # struck by the chains: arms flung out, knees buckling
        K(0.22, S(lt=(14, 0, 0), lt_p=(0, -0.6, 0), ut=(12, 0, 0), head=(-26, 0, 0), R=(0.95, 0.25, 0.25, 1),
                  aim=(0.6, 0.6, 0.4), L=(-0.95, 0.25, 0.25, 1), lw=(0, 0, -30), feet=wide(0.9)), snap=0.2,
          hitstop=0.12,
          fx=[FX("flash", intensity=0.4, dur=0.15, color="main"),
              FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=70, strike=6.2, dur=5.5,
                 color="main", color2="accent"),
              FX("darken", intensity=0.6, dur=8.0)]),
        # dragged to his knees, arms hauled down and back behind him by the chains
        K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -1.85, 0), ut=(6, 0, 0), head=(-20, 0, 0), **CHAINED), ease="in",
          label="gather", hold=0.4, tremble=1.0,
          fx=[FX("tether", anchor="hands", dist=9, width=1.2, dur=0.8, color="main"),
              FX("field", anchor="feet", radius=120, dur=6.5, color="main"),
              FX("shake", intensity=0.4, dur=0.3)]),
        # the venom falls: he writhes left, head thrown back, and the earth shakes
        K(0.16, S(lt=(12, 30, 16), lt_p=(0, -1.65, 0), ut=(16, 22, 14), head=(-36, 26, 14), **CHAINED),
          snap=0.15, hitstop=0.12, hit=True, label="release", tremble=2.0, hold=0.18,
          fx=[FX("ring", anchor="feet", radius=120, dur=1.0, width=3.0, color="accent"),
              FX("cracks", anchor="feet", radius=60, dur=1.6, color="main"),
              FX("burst", anchor="head", size=1.6, count=14, dur=0.8, color="main", motif="drop"),
              FX("shake", intensity=0.8, dur=0.5)]),
        K(0.36, S(lt=(-4, 0, 0), lt_p=(0, -1.85, 0), ut=(4, 0, 0), head=(-18, 0, 0), **CHAINED), ease="inout",
          hold=0.25, tremble=0.6),
        # ...writhes right
        K(0.16, S(lt=(12, -30, -16), lt_p=(0, -1.65, 0), ut=(16, -22, -14), head=(-36, -26, -14), **CHAINED),
          snap=0.15, hitstop=0.12, hit=True, tremble=2.0, hold=0.18,
          fx=[FX("ring", anchor="feet", radius=120, dur=1.0, width=3.0, color="accent"),
              FX("cracks", anchor="feet", radius=90, dur=1.6, color="main"),
              FX("burst", anchor="head", size=1.6, count=14, dur=0.8, color="main", motif="drop"),
              FX("shake", intensity=0.9, dur=0.5)]),
        K(0.36, S(lt=(-4, 0, 0), lt_p=(0, -1.85, 0), ut=(4, 0, 0), head=(-18, 0, 0), **CHAINED), ease="inout",
          hold=0.25, tremble=0.6),
        # ...and once more, straight up, roaring at the serpent
        K(0.16, S(lt=(20, 0, 0), lt_p=(0, -1.55, 0), ut=(22, 0, 0), head=(-44, 0, 0), **CHAINED),
          snap=0.15, hitstop=0.14, hit=True, tremble=2.2, hold=0.2,
          fx=[FX("ring", anchor="feet", radius=120, dur=1.0, width=3.4, count=2, color="accent"),
              FX("cracks", anchor="feet", radius=120, dur=1.8, color="main"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # he curls down tight over his knees as the chains begin to crack: 1.2 s warning
        K(0.4, S(lt=(-34, 0, 0), lt_p=(0, -1.85, 0), ut=(-22, 0, 0), head=(16, 0, 0), **CHAINED), ease="inout",
          hold=0.8, tremble=1.8,
          fx=[FX("charge", anchor="root", size=4.0, dur=1.2, color="accent"),
              FX("zone", anchor="feet", radius=50, dur=1.4, runes=True, color="accent"),
              FX("aura", anchor="root", size=2.2, dur=1.4, color="main")]),
        # free: he bursts up into the air, arms flung wide, in a 50-stud blast of wildfire
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 1.8, 0), ut=(12, 0, 0), head=(-24, 0, 0), R=(0.95, 0.5, 0.1, 1),
                  aim=(0.9, 0.1, 0.4), L=(-0.95, 0.5, 0.1, 1), lw=(0, 0, -40), feet=air(0.6, 0.3), legs=STAR_AIR,
                  air=True),
          snap=0.15, hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="accent"),
              FX("ring", anchor="feet", radius=50, dur=1.0, width=5.0, count=3, color="main"),
              FX("pillar", anchor="feet", radius=12, height=140, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.4, color="accent", motif="ember"),
              FX("burst", anchor="root", size=5.0, count=30, dur=1.2, color="main", motif="spark"),
              FX("shake", intensity=1.2, dur=0.8)]),
        # lands and laughs, hands on his hips
        K(0.26, S(lt=(-14, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.8, -0.35, 0.3, 0.95),
                  aim=(0.5, -0.5, -0.6), L=(-0.8, -0.35, 0.3, 0.95), lw=(0, 0, -30), feet=wide(1.0)), ease="in",
          mark="Land"),
        K(0.4, S(lt=(12, 10, -6), lt_p=(0, -0.35, 0), ut=(12, 6, 0), head=(-32, -6, 10), R=(0.45, -0.25, 0.1, 0.5),
                 aim=(0.3, -0.6, -0.7), L=(-0.45, -0.25, 0.1, 0.5), lw=(0, 0, 60), feet=stand(0.75)), ease="inout",
          hold=0.7, tremble=1.4,
          fx=[FX("aura", anchor="root", size=2.2, dur=2.0, color="accent")]),
    ], notes="Chains strike him to his knees with his arms dragged behind; three writhes shake the earth; he curls as "
             "the chains crack, bursts free in a 50-stud wildfire blast, lands and laughs."),
    strike=strike("circle", knock="back", power=14, at="VFX_Ultimate", radius=50),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: Unbound at the World's End
SHACKLED = dict(R=(0.06, -0.45, -0.6, 0.62), aim=(0.0, -0.4, -0.9), L=(-0.06, -0.45, -0.6, 0.62), lw=(0, 0, 0),
                feet=kneel("R"), legs=SEIZA)
AWAKEN = Clip([
    # kneeling, wrists shackled together in front, head bowed
    K(0.6, S(lt=(-8, 0, 0), lt_p=(0, -1.9, 0), ut=(-10, 0, 0), head=(-26, 0, 0), **SHACKLED), ease="inout", hold=0.5,
      fx=[FX("darken", intensity=0.55, dur=7.5),
          FX("tether", anchor="hands", dist=9, width=1.0, dur=0.8, color="main")]),
    # his shoulders start to shake: a chuckle
    K(0.4, S(lt=(-4, 0, 0), lt_p=(0, -1.88, 0), ut=(-6, 0, 0), head=(-16, 0, 12), **SHACKLED), ease="inout",
      hold=0.5, tremble=1.0,
      fx=[FX("burst", anchor="head", size=1.0, count=8, dur=1.0, color="accent", motif="spark")]),
    # then he throws his head back and laughs out loud
    K(0.4, S(lt=(12, 0, 0), lt_p=(0, -1.85, 0), ut=(14, 0, 0), head=(-34, 0, 8), **SHACKLED), ease="inout",
      hold=0.5, tremble=1.8,
      fx=[FX("aura", anchor="root", size=1.8, dur=1.6, color="main"),
          FX("burst", anchor="head", size=1.6, count=14, dur=1.2, color="main", motif="glyph")]),
    # straining his wrists apart, shaking with effort
    K(0.5, S(lt=(-10, 0, 0), lt_p=(0, -1.85, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.42, -0.25, -0.55, 0.62),
             aim=(0.4, -0.3, -0.85), L=(-0.42, -0.25, -0.55, 0.62), lw=(0, 0, 0), feet=kneel("R"), legs=SEIZA),
      ease="inout", hold=0.5, tremble=2.2, mark="VFX_Windup",
      fx=[FX("charge", anchor="hands", size=3.2, dur=1.0, color="accent"),
          FX("hero", shape="chains", anchor="feet", dist=0, size=26, strike=0.9, dur=4.0, color="main",
             color2="accent")]),
    # the chains snap (the change): arms flung wide, wildfire in his hair
    K(0.12, S(lt=(10, 0, 0), lt_p=(0, -1.7, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.95, 0.3, 0.1, 1),
              aim=(0.7, 0.5, -0.3), L=(-0.95, 0.3, 0.1, 1), lw=(0, 0, -30), feet=kneel("R"), legs=SEIZA),
      snap=0.15, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="accent"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=0.9, color="accent", motif="ember"),
          FX("burst", anchor="hands", size=1.8, count=20, dur=1.0, color="second", motif="shard"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="main"),
          FX("shake", intensity=1.1, dur=0.7)]),
    # springs up out of the fire into a backflip
    K(0.22, S(lt=(4, 0, 0), lt_p=(0, 1.4, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.7, 0.6, 0.2, 0.95),
              aim=(0.5, 0.6, -0.5), L=(-0.7, 0.6, 0.2, 0.95), feet=air(0.4, 0.5), air=True), ease="out",
      fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="accent")]),
    *somersault(S(lt=(4, 0, 0), lt_p=(0, 1.6, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.6, 0.2, -0.3, 0.8),
                  aim=(0.4, -0.3, -0.85), L=(-0.6, 0.2, -0.3, 0.8), feet=air(0.4, 0.5), air=True), 360, 0.4,
                fx=[FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="main", motif="spark")]),
    K(0.22, S(lt=(-16, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.7, -0.3, 0.2, 0.9),
              aim=(0.4, -0.5, -0.75), L=(-0.7, -0.3, 0.2, 0.9), feet=wide(1.0)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=16, dur=0.8, width=2.0, color="accent")]),
    # the knife twirled up, the left hand beckoning: come on, then
    K(0.4, S(lt=(4, 22, -6), lt_p=(0, -0.4, 0), ut=(4, -6, 4), head=(-6, -22, 16), R=(0.7, 0.3, -0.4, 0.9),
             aim=(0.4, 0.8, -0.3), L=(-0.3, 0.05, -0.75, 0.8), lw=(-60, 0, 0), feet=stand(0.75)), ease="inout"),
    K(0.22, S(lt=(4, 22, -6), lt_p=(0, -0.4, 0), ut=(4, -6, 4), head=(-6, -22, 16), R=(0.7, 0.3, -0.4, 0.9),
              aim=(0.4, 0.8, -0.3), L=(-0.3, 0.2, -0.5, 0.55), lw=(60, 0, 0), feet=stand(0.75)), ease="inout"),
    K(0.22, S(lt=(4, 22, -6), lt_p=(0, -0.4, 0), ut=(4, -6, 4), head=(-6, -22, 16), R=(0.7, 0.3, -0.4, 0.9),
              aim=(0.4, 0.8, -0.3), L=(-0.3, 0.05, -0.75, 0.8), lw=(-60, 0, 0), feet=stand(0.75)), ease="inout",
      hold=0.7,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
], notes="Kneeling with wrists shackled he chuckles, laughs aloud, strains the chains until they snap (the change), "
         "backflips out of the wildfire and beckons them on.")

KIT = Kit("The Shapeshifting Trickster", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="God Tier, Form: the liar's slouch, mockery in every hold, the earth shaking when he is bound.")
