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
v5: staged moves, tails, recasts, contact hitstop and sound cues. Z recast The Sprig Comes Home (on hit); X is the
Salmon's entry with its trick as the recast (Up the Waterfall) and the Seal entry as a variant; C recast You, You and
You (on hit); V recast Foot On It (on hit); F under super armour. Extras: X_FlyEntry, X_MareEntry (the other shapes'
entries), X_TurnBack (hold X back to himself), X_ShapeBroken (knocked out of a shape), NotMyNeck (the passive),
C_Giantess (the C hold disguise loop).
"""
from powers_v4_lib import *  # noqa: F401,F403
import math as _m

_K = "shapeshifting_trickster/"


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
        K(0.16, S(lt=(-10, -12, 0), lt_p=(0, -0.75, 0), ut=(-4, -32, 0), head=(6, 30, 8), R=(0.55, 0.1, 0.6, 0.85),
                  aim=(0.6, 0.3, 0.7), L=(-0.45, -0.25, 0.35, 0.55), lw=(0, 0, 70), feet=lunge("L", 1.3)),
          hold=0.06, tremble=1.2,
          fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.25, color="accent")]),
        K(0.08, S(lt=(-18, 14, 0), lt_p=(0, -0.8, 0), ut=(-8, 30, 0), head=(10, -26, 6), R=(0.6, -0.1, 0.55, 0.9),
                  aim=(0.6, -0.1, 0.75), L=(0.0, 0.1, -1, 1), lw=(-80, 0, 0), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.09, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="hand_l", length=12, angle=50, dur=0.35, color="main"),
              FX("burst", anchor="hand_l", size=2.0, count=18, dur=0.5, color="accent", motif="ember"),
              FX("ring", anchor="hand_l", radius=6, dur=0.35, width=1.0, air=True, color="main")]),
        K(0.22, S(lt=(-12, 12, 0), lt_p=(0, -0.72, 0), ut=(-4, 22, 0), head=(4, -20, 16), R=(0.55, -0.2, 0.5, 0.9),
                  aim=(0.5, -0.3, 0.75), L=(-0.05, 0.05, -0.95, 0.95), lw=(-70, 0, 0), feet=lunge("L", 1.6)),
          hold=0.14),
    ], notes="Knife hand drawn back, left palm cocked low and shoved into the chest in a burst of wildfire (8 studs)."),
]

# =========================================================================================== Z: Too Young to Swear
# Stage 1 (lock ~1.1 s): he plucks the sprig from behind his ear (a leaf rustle and a giggle: the warning), twirls it
# before his grin, throws one sly glance on tiptoe, cocks it by his shoulder and flicks it: a mistletoe dart 100 studs
# (tier 2) that hits through every "can't be hurt" effect and pops one shield layer (two from an animal shape).
# Recast (on hit, 0.8 s): The Sprig Comes Home - he crooks a finger and snaps his hand shut: the sprig springs back out
# of the target to his hand, tugging them 8 studs his way (Payoff on a target whose shield it popped). Skip it and the
# sprig stays lodged (Sprigged, 4 s): the next hit anyone lands on them pops another shield layer.
Z = Move(
    tap=Clip([
        # plucks the sprig from behind his right ear with his left hand
        K(0.18, S(lt=(2, -12, 6), lt_p=(0, -0.3, 0), ut=(2, -14, 4), head=(-4, 10, -18), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.12, 0.55, 0.1, 0.42), lw=(0, -60, 0), feet=stand(0.7)), ease="inout",
          hold=0.06, sfx=[_K + "sprig_pluck"],
          fx=[FX("burst", anchor="hand_l", size=0.8, count=8, dur=0.5, color="second", motif="leaf")]),
        # brings it before his grinning face and twirls it
        K(0.2, S(lt=(-2, 8, -4), lt_p=(0, -0.35, 0), ut=(-2, 6, -4), head=(10, -6, 18), R=(0.55, -0.6, -0.1, 0.85),
                 aim=(0.35, -0.4, -0.8), L=(-0.05, 0.4, -0.45, 0.5), lw=(0, 40, 30), feet=stand(0.7)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=0.9, count=10, dur=0.6, color="main", motif="spark")]),
        # one sly glance over his shoulder, up on tiptoe
        K(0.14, S(lt=(-12, 0, 0), lt_p=(0, -0.2, 0), ut=(-10, 0, 0), head=(4, 46, 0), R=(0.45, -0.35, -0.3, 0.6),
                  aim=(0.2, -0.5, -0.85), L=(-0.25, 0.05, -0.45, 0.5), feet=tiptoe(0.45)), ease="inout"),
        # the dart cocked back by his left shoulder
        K(0.14, S(lt=(4, 30, 0), lt_p=(0, -0.5, 0), ut=(2, 20, 0), head=(-2, -28, 10), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.55, 0.35, 0.35, 0.75), lw=(0, 0, -40), feet=lunge("R", 1.0)),
          label="gather", hold=0.1, tremble=0.8,
          fx=[FX("charge", anchor="hand_l", size=1.5, dur=0.3, color="main")]),
        # flicked off the fingertips: small, fast and straight
        K(0.07, S(lt=(-10, -22, 0), lt_p=(0, -0.55, 0), ut=(-4, -14, 0), head=(8, 20, 6), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.1, 0.05, -1, 1), lw=(-40, 0, 0), feet=lunge("L", 1.3)),
          snap=0.18, hitstop=0.08, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=100, speed=200, color="main", trail=True,
                 impact=True),
              FX("burst", anchor="hand_l", size=1.0, count=12, dur=0.4, color="second", motif="spark"),
              FX("flash", intensity=0.2, dur=0.1, color="second")]),
        K(0.12, S(lt=(-8, -20, 0), lt_p=(0, -0.52, 0), ut=(-3, -12, 0), head=(6, 18, 10), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.08, 0.06, -0.97, 0.97), lw=(-30, 0, 0), feet=lunge("L", 1.3)),
          hold=0.04),
        Cut("The Sprig Comes Home", window=0.8, on_hit=True,
            strike=strike("line", knock="pull", power=8, reach=100, width=6),
            notes="He crooks a finger and snaps his hand shut: the sprig springs back out of the target to his hand, "
                  "tugging them 8 studs his way. Skip it and the sprig stays lodged (Sprigged 4 s): the next hit on "
                  "them pops another shield layer."),
        # he crooks a finger at them: come here...
        K(0.16, S(lt=(-4, -14, 0), lt_p=(0, -0.48, 0), ut=(0, -10, 0), head=(4, 14, 18), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.02, 0.2, -0.85, 0.8), lw=(70, 0, 0), feet=lunge("L", 1.3)),
          ease="inout", tremble=0.6),
        # ...and snaps the hand shut at his chest as the sprig flies home, leaning back on his heel
        K(0.08, S(lt=(10, 12, 0), lt_p=(0, -0.45, 0), ut=(8, 8, 0), head=(-8, -12, 16), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.12, 0.3, -0.3, 0.38), lw=(0, 0, 40), feet=lunge("L", 1.3)),
          snap=0.15, hitstop=0.08, hit=True, payoff=True, sfx=[_K + "sprig_return"],
          fx=[FX("tether", anchor="hand_l", dist=30, width=0.8, dur=0.4, color="main"),
              FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.5, color="second", motif="leaf")]),
        K(0.14, S(lt=(8, 10, 0), lt_p=(0, -0.45, 0), ut=(6, 6, 0), head=(-6, -10, 18), R=(0.6, -0.5, -0.2, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(0.12, 0.32, -0.3, 0.38), lw=(0, 0, 50), feet=lunge("L", 1.3)), hold=0.08),
        Tail("A glance the other way on tiptoe, then a finger to his lips: shh."),
        K(0.2, S(lt=(-12, 0, 0), lt_p=(0, -0.2, 0), ut=(-10, 0, 0), head=(4, -46, 0), R=(0.45, -0.35, -0.3, 0.6),
                 aim=(0.2, -0.5, -0.85), L=(-0.25, 0.05, -0.45, 0.5), feet=tiptoe(0.45)), ease="inout"),
        K(0.26, S(lt=(-2, -8, 6), lt_p=(0, -0.35, 0), ut=(-2, -6, 4), head=(-2, 10, 18), R=(0.55, -0.55, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.02, 0.48, -0.35, 0.34), lw=(0, 90, 0), feet=stand(0.7)),
          ease="inout", hold=0.45,
          fx=[FX("burst", anchor="head", size=1.2, count=10, dur=1.0, color="accent", motif="note")]),
    ], notes="Plucks the sprig from behind his ear, twirls it before his grin, one sly glance, flicks it (stage 1); "
             "recast: The Sprig Comes Home, a crooked finger and the sprig yanked back; tail: a glance and shh."),
    strike=strike("line", knock="none", power=0, reach=100, width=8.6),
    hold_fx=[FX("charge", anchor="hand_l", size=1.4, dur=0.4, loop=True, color="main"),
             FX("summon", anchor="root", dist=-1, count=1, size=2.0, dur=1.4, color="main")],
)

# =========================================================================================== X: Skin After Skin
# Many Shapes: each tap of X bursts into the next animal with its entry move. The plain tap is the Salmon (a 45-stud
# leap landing in a splash that knocks enemies 12 studs, the combo starter); X_Seal is the Seal's dive-and-burst
# (launch 6); the Fly's blink and the Mare's gallop are the form extras X_FlyEntry and X_MareEntry.
# Stage 1 (lock ~1.1 s): curls small (the wildfire gathering: the warning), springs into a salmon's leap, flips head
# over heels through the green-orange flash of the shift, lands on all fours in a splash.
# Recast (1.5 s): the shape's trick, once per shape. As the Salmon: Up the Waterfall - a 50-stud arcing leap that
# doubles through water and windows, landing in a small splash that only pushes (no damage). Saving it keeps the
# trick for a getaway; spending it now chases or escapes.
X = Move(
    tap=Clip([
        # curls small, arms wrapped round his knees, the wildfire gathering
        K(0.2, S(lt=(-40, 0, 0), lt_p=(0, -1.45, 0), ut=(-26, 0, 0), head=(16, 0, 0), R=(0.25, -0.6, -0.55, 0.65),
                 aim=(0.3, -0.7, 0.6), L=(-0.25, -0.6, -0.55, 0.65), feet=squat(0.7)), ease="inout",
          label="gather", hold=0.1, tremble=1.4,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.3, color="main")]),
        # springs into a salmon's leap, arms forward together, body stretched head-first
        K(0.2, S(lt=(-50, 0, 0), lt_p=(0, 2.2, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.08, 0.2, -1, 1),
                 aim=(0.0, 0.3, -1), L=(-0.08, 0.2, -1, 1), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="out", mark=["VFX_Leap", "IFrameStart"], label="release",
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="main"),
              FX("burst", anchor="feet", size=2.2, count=20, dur=0.6, color="second", motif="drop")]),
        # head over heels through the shift
        *somersault(S(lt=(-20, 0, 0), lt_p=(0, 2.0, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.4, -0.2, -0.7, 0.8),
                      aim=(0.3, -0.5, -0.8), L=(-0.4, -0.2, -0.7, 0.8), feet=air(0.4, 0.5), air=True),
                    -360, 0.32, mark=["ModelSwap", "VFX_Transform"], sfx=[_K + "shift"],
                    fx=[FX("flash", intensity=0.35, dur=0.15, color="accent"),
                        FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
                        FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="accent", motif="star")]),
        # lands on all fours in the new skin: a splash that knocks them back 12 studs
        K(0.14, ALL_FOURS, ease="in", hitstop=0.14, hit=True, mark=["Land", "IFrameEnd"], sfx=[_K + "splash"],
          fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=2.4, count=2, color="main"),
              FX("burst", anchor="feet", size=3.4, count=36, dur=0.9, color="second", motif="drop"),
              FX("cracks", anchor="feet", radius=12, dur=1.4, color="accent"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # an animal shake of the head
        K(0.12, tweak(ALL_FOURS, head=(26, 28, 18)), ease="inout"),
        Cut("Up the Waterfall", window=1.5, reoffer=30.0,
            strike=strike("circle", knock="back", power=4, radius=8, at="VFX_TrickLand", damage=False),
            motion=leap("VFX_TrickLeap", "VFX_TrickLand", 50, 14),
            notes="The shape's trick (once per shape). As the Salmon: a 50-stud arcing leap that doubles through "
                  "water and windows, landing in a small splash that pushes 4 studs (no damage)."),
        # coils lower on all fours, tail end up...
        K(0.12, tweak(ALL_FOURS, lt=(-52, 0, 0), lt_p=(0, -1.3, 0), head=(34, 0, 0)), ease="inout", tremble=1.2,
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.4, color="second", motif="drop")]),
        # ...and arcs up the waterfall like a salmon, back bowed, arms swept back along his sides
        K(0.22, S(lt=(-20, 0, 0), lt_p=(0, 2.6, 0), ut=(16, 0, 0), head=(-14, 0, 0), R=(0.3, -0.3, 0.9, 1),
                  aim=(0.2, -0.3, 0.9), L=(-0.3, -0.3, 0.9, 1), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="out", mark="VFX_TrickLeap", sfx=[_K + "trick"],
          fx=[FX("trail", anchor="root", dur=0.8, width=3.0, afterimages=5, color="second"),
              FX("burst", anchor="root", size=2.6, count=24, dur=0.8, color="second", motif="drop")]),
        K(0.2, S(lt=(-60, 0, 0), lt_p=(0, 2.2, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.1, 0.1, -1, 1),
                 aim=(0.0, 0.2, -1), L=(-0.1, 0.1, -1, 1), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True), ease="inout"),
        # down on all fours in a small splash (it only pushes)
        K(0.14, ALL_FOURS, ease="in", hitstop=0.06, hit=True, mark=["VFX_TrickLand", "Land"], sfx=[_K + "splash"],
          fx=[FX("ring", anchor="feet", radius=8, dur=0.5, width=1.6, color="second"),
              FX("burst", anchor="feet", size=2.4, count=24, dur=0.7, color="second", motif="drop")]),
        K(0.1, tweak(ALL_FOURS, head=(28, -20, -12)), ease="inout", hold=0.04),
        Tail("A shake of the head the other way, then he sits up on his heels, pleased with himself."),
        K(0.14, tweak(ALL_FOURS, head=(26, -28, -18)), ease="inout"),
        K(0.36, S(lt=(-6, 14, 0), lt_p=(0, -0.95, 0), ut=(2, 8, 0), head=(-6, -14, 16), R=(0.6, -0.55, -0.35, 0.8),
                  aim=(0.35, -0.3, -0.85), L=(-0.55, -0.5, -0.4, 0.8), feet=squat(1.0)), ease="inout", hold=0.45,
          fx=[FX("aura", anchor="root", size=1.8, dur=1.4, color="main"),
              FX("burst", anchor="root", size=2.0, count=16, dur=1.2, color="accent", motif="spark")]),
    ], notes="Curls small, a salmon's leap, flips through the green-orange flash of the shift, lands on all fours in a "
             "splash (stage 1); recast: the shape's trick, Up the Waterfall, a 50-stud salmon arc; tail: sits up "
             "pleased."),
    strike=strike("circle", knock="back", power=12, radius=12, at="Land"),
    motion=leap("VFX_Leap", "Land", 45, 8),
    variants={"Seal": Move(tap=Clip([
        # belly-low, arms pressed to his sides like flippers, nose up: the wildfire gathering
        K(0.16, S(lt=(-34, 0, 0), lt_p=(0, -1.2, 0), ut=(-14, 0, 0), head=(28, 0, 0), R=(0.3, -0.85, 0.35, 1),
                  aim=(0.2, -0.6, 0.8), L=(-0.3, -0.85, 0.35, 1), lw=(30, 0, 0), feet=squat(0.8)), ease="inout",
          hold=0.08, tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.2, dur=0.24, color="main")]),
        # dives belly-first into the ground (the shift) and swims under it
        K(0.18, S(lt=(-72, 0, 0), lt_p=(0, 0.6, 0), ut=(-10, 0, 0), head=(36, 0, 0), R=(0.25, -0.35, 0.9, 1),
                  aim=(0.2, -0.3, 0.9), L=(-0.25, -0.35, 0.9, 1), feet=air(0.2, 0.3), legs=DIVE_AIR, air=True),
          ease="in", mark=["ModelSwap", "VFX_Transform", "VFX_Dive", "IFrameStart"], sfx=[_K + "shift"],
          fx=[FX("flash", intensity=0.3, dur=0.15, color="accent"),
              FX("burst", anchor="root", size=3.4, count=30, dur=0.7, color="main", motif="smoke"),
              FX("cracks", anchor="feet", radius=6, dur=1.0, color="second")]),
        # bursts straight up under the nearest enemy, arms overhead: launched 6 studs
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(10, 0, 0), head=(-24, 0, 0), R=(0.15, 1, -0.1, 1),
                  aim=(0.1, 1, 0), L=(-0.15, 1, -0.1, 1), feet=air(0.3, 0.3), legs=DIVE_AIR, air=True),
          snap=0.15, hitstop=0.12, hit=True, mark=["VFX_Surface", "IFrameEnd"], sfx=[_K + "splash"],
          fx=[FX("pillar", anchor="feet", radius=5, height=14, dur=0.5, color="second"),
              FX("burst", anchor="root", size=3.0, count=30, dur=0.8, color="second", motif="drop"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # down on all fours, sleek as a seal
        K(0.22, tweak(ALL_FOURS, lt=(-40, 0, 0), head=(36, 0, 0)), ease="in", mark="Land"),
        Tail("He sits back on his heels and claps his stiff, straight arms together twice like flippers."),
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.95, 0), ut=(4, 0, 0), head=(-16, 0, 10), R=(0.45, 0.2, -0.85, 1),
                 aim=(0.3, 0.3, -0.9), L=(-0.45, 0.2, -0.85, 1), feet=squat(1.0)), ease="inout"),
        K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.95, 0), ut=(4, 0, 0), head=(-16, 0, 10), R=(0.06, 0.2, -1, 1),
                 aim=(0.0, 0.3, -1), L=(-0.06, 0.2, -1, 1), feet=squat(1.0)), snap=0.1, sfx=["shared/impact_light"]),
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.95, 0), ut=(4, 0, 0), head=(-16, 0, 10), R=(0.45, 0.25, -0.85, 1),
                  aim=(0.3, 0.3, -0.9), L=(-0.45, 0.25, -0.85, 1), feet=squat(1.0)), ease="out"),
        K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.95, 0), ut=(4, 0, 0), head=(-18, 0, 14), R=(0.06, 0.2, -1, 1),
                 aim=(0.0, 0.3, -1), L=(-0.06, 0.2, -1, 1), feet=squat(1.0)), snap=0.1, hold=0.3),
    ], notes="Seal entry: belly-low, dives into the ground through the shift and bursts up under the nearest enemy "
             "(launch 6); tail: two flipper claps."),
        strike=strike("circle", knock="up", power=6, radius=8, at="VFX_Surface"),
        motion=dash("VFX_Dive", "VFX_Surface", 20))},
    selector="shape", tap_variant="Salmon",
    hold_fx=[FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.2, count=8, dur=0.4, loop=True, color="accent", motif="smoke")],
)

# =========================================================================================== C: Insults at the Sea-Giant's Feast
# Stage 1 (lock ~1.35 s): a cup raised to the table (a clink: the warning), head thrown back laughing, hands cupped to
# his mouth (0.3 s: leave the cone), and he roars the worst secret: a 40-stud cone (tier 3) that Mocks everyone hit
# for 4 s (20% less damage to anyone but him), drops their invisibility and disguises and halves their strongest buff.
# Recast (on hit, 0.8 s): You, You and You - he jabs his finger at three guests in turn and the last, long point
# singles out the Mocked enemy nearest it: their buff is stripped outright and they are Exposed (seen through walls,
# 4 s, Payoff on them) - but every other Mock ends. Spread the shame, or pin it on one.
C = Move(
    tap=Clip([
        # a cup raised high in his left hand: a toast to the table
        K(0.22, S(lt=(6, 10, -6), lt_p=(0, -0.3, 0), ut=(6, 6, -4), head=(-10, -6, 12), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.4, 0.9, -0.2, 0.95), lw=(0, 0, -20), feet=stand(0.7)), ease="inout",
          hold=0.06, sfx=[_K + "toast"]),
        # throws his head back and laughs
        K(0.22, S(lt=(16, 6, -4), lt_p=(0, -0.35, 0), ut=(16, 4, 0), head=(-30, 0, 6), R=(0.4, -0.25, -0.45, 0.6),
                  aim=(0.2, -0.3, -0.9), L=(-0.45, 0.85, -0.1, 0.95), lw=(0, 0, -20), feet=stand(0.7)), ease="inout",
          hold=0.12, tremble=1.6,
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=0.8, color="main", motif="glyph")]),
        # hands cupped round his mouth, leaning back to fill his lungs
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.15, 0.4, -0.35, 0.38),
                  aim=(0.1, -0.2, -1), L=(-0.15, 0.4, -0.35, 0.38), lw=(0, 70, 0), feet=lunge("L", 1.1)),
          ease="inout", label="gather", hold=0.12, tremble=1.0,
          fx=[FX("charge", anchor="head", size=1.8, dur=0.3, color="main")]),
        # and roars the worst secret of all: a 40-stud cone of sneering rune-words
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, 0.35, -0.5, 0.42),
                 aim=(0.1, -0.2, -1), L=(-0.15, 0.35, -0.5, 0.42), lw=(0, 70, 0), feet=lunge("L", 1.4)),
          snap=0.18, hitstop=0.12, hit=True, mark="Release", label="release", sfx=[_K + "roar_insult"],
          fx=[FX("cone", anchor="front", length=40, angle=60, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=14, size=3.0, count=30, dur=1.2, color="main", motif="glyph"),
              FX("burst", anchor="front", dist=28, size=3.0, count=24, dur=1.2, color="accent", motif="spark"),
              FX("ring", anchor="head", radius=8, dur=0.5, width=1.0, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, 0.35, -0.5, 0.42),
                  aim=(0.1, -0.2, -1), L=(-0.15, 0.35, -0.5, 0.42), lw=(0, 70, 0), feet=lunge("L", 1.4)), hold=0.08,
          tremble=0.8),
        Cut("You, You and You", window=0.8, on_hit=True,
            strike=strike("cone", knock="none", power=3, reach=40, angle=20, damage=False),
            notes="He jabs his finger at three guests in turn; the last, long point singles out the Mocked enemy "
                  "nearest it: their strongest buff is stripped outright and they are Exposed for 4 s, but every "
                  "other Mock ends."),
        # you...
        K(0.12, S(lt=(-10, 30, 0), lt_p=(0, -0.5, 0), ut=(-6, 16, 0), head=(6, -10, -10), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.7, 0.1, -0.7, 1), lw=(-10, 0, 0), feet=lunge("L", 1.1)),
          snap=0.12,
          fx=[FX("burst", anchor="front", dist=14, size=1.6, count=10, dur=0.7, color="main", motif="glyph")]),
        # ...you...
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(6, 0, 10), R=(0.55, -0.6, -0.1, 0.85),
                  aim=(0.35, -0.4, -0.8), L=(-0.1, 0.12, -1, 1), lw=(-10, 0, 0), feet=lunge("L", 1.1)),
          snap=0.12,
          fx=[FX("burst", anchor="front", dist=18, size=1.6, count=10, dur=0.7, color="main", motif="glyph")]),
        # ...and YOU: a long, leaning point, up on the front foot
        K(0.1, S(lt=(-16, -26, 0), lt_p=(0, -0.6, 0), ut=(-8, -18, 0), head=(10, 12, -12), R=(0.6, -0.5, 0.2, 0.85),
                 aim=(0.4, -0.4, 0.6), L=(0.55, 0.15, -0.85, 1), lw=(-10, 0, 0), feet=lunge("L", 1.4)),
          snap=0.15, hitstop=0.1, hit=True, payoff=True, sfx=[_K + "you_jab"],
          fx=[FX("beam", anchor="hand_l", length=40, width=0.8, dur=0.3, color="accent"),
              FX("burst", anchor="front", dist=24, size=2.4, count=20, dur=0.9, color="accent", motif="glyph")]),
        K(0.16, S(lt=(-14, -24, 0), lt_p=(0, -0.58, 0), ut=(-6, -16, 0), head=(8, 10, -16), R=(0.6, -0.5, 0.2, 0.85),
                  aim=(0.4, -0.4, 0.6), L=(0.53, 0.17, -0.83, 1), lw=(-10, 0, 0), feet=lunge("L", 1.4)), hold=0.12),
        Tail("A deep, flourishing, entirely insincere bow."),
        K(0.36, S(lt=(-40, 0, 0), lt_p=(0, -0.55, 0), ut=(-14, 0, 0), head=(-10, 0, 14), R=(0.85, -0.05, 0.45, 0.95),
                  aim=(0.6, 0.2, 0.75), L=(-0.2, -0.15, -0.55, 0.5), lw=(0, 0, 60), feet=lunge("R", 0.8)),
          ease="inout", hold=0.45),
    ], notes="Raises a cup, laughs, cups his hands and roars the worst secret (stage 1); recast: You, You and You, "
             "three jabs and a long point that singles one out; tail: a deep insincere bow."),
    strike=strike("cone", knock="back", power=8, reach=40, angle=60),
    # hold: the giantess's lie: 3 s disguised, enemies within 25 studs can't be healed or revived (no damage)
    release_strike=strike("circle", knock="none", power=0, radius=25, damage=False),
    hold_fx=[FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="head", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="glyph")],
)

# =========================================================================================== V: The Net He Wove
# Stage 1 (lock ~1.35 s): the net whirled over his head (its hum: the warning), flung wide with both hands: a net of
# green fire 45 studs out catches everyone in a 20-stud spread (tier 4), and he hauls it in hand over hand, dragging
# them 15 studs toward him (root 1 s).
# Recast (on hit, 0.8 s): Foot On It - he steps up and plants his foot on the catch, arms folded: the root becomes 2 s
# and the caught can't use movement moves (Payoff on them). Skip it and the net lets go after 1 s, 20% refunded, and
# he is free to act at once.
V = Move(
    tap=Clip([
        # the net bunched in his left hand, swung round over his head
        K(0.2, S(lt=(4, -20, 0), lt_p=(0, -0.45, 0), ut=(4, -12, 0), head=(-14, 16, 6), R=(0.6, -0.5, -0.1, 0.85),
                 aim=(0.35, -0.4, -0.8), L=(0.3, 0.85, 0.35, 0.95), lw=(0, 0, 30), feet=wide(0.95)), ease="inout",
          sfx=[_K + "net_whirl"]),
        K(0.2, S(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(4, 8, 0), head=(-16, -8, 6), R=(0.6, -0.5, -0.1, 0.85),
                 aim=(0.35, -0.4, -0.8), L=(-0.4, 0.85, -0.2, 0.95), lw=(0, 0, -30), feet=wide(0.95)), ease="inout",
          fx=[FX("ring", anchor="head", radius=6, dur=0.6, width=1.0, color="main")]),
        # both hands take it and draw back to the right for the cast
        K(0.18, S(lt=(8, -36, 0), lt_p=(0, -0.6, 0), ut=(6, -22, 0), head=(-6, 36, 4), R=(0.8, 0.3, 0.45, 0.9),
                  aim=(0.6, 0.5, 0.6), L=(0.4, 0.35, 0.3, 0.8), lw=(0, 0, 40), feet=lunge("L", 1.2)),
          label="gather", hold=0.1, tremble=0.9,
          fx=[FX("charge", anchor="hands", size=2.0, dur=0.3, color="main")]),
        # flung wide with both hands: the net of green thread spreads in the air
        K(0.1, S(lt=(-16, 20, 0), lt_p=(0, -0.75, 0), ut=(-8, 14, 0), head=(10, -18, 0), R=(0.6, 0.35, -0.85, 1),
                 aim=(0.6, 0.3, -0.75), L=(-0.55, 0.3, -0.8, 1), lw=(0, 0, -30), feet=lunge("L", 1.6)),
          snap=0.18, hitstop=0.1, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hands", size=6.0, range=45, speed=80, lob=True, color="main", trail=True),
              FX("zone", anchor="front", dist=45, radius=20, dur=1.8, runes=True, color="main"),
              FX("burst", anchor="hands", size=2.0, count=18, dur=0.6, color="second", motif="ember")]),
        # hauls it back hand over hand: 15 studs
        K(0.16, S(lt=(6, 10, 0), lt_p=(0, -0.7, 0), ut=(4, 6, 0), head=(-4, -6, 0), R=(0.3, 0.0, -0.8, 0.95),
                  aim=(0.2, -0.3, -0.9), L=(-0.25, -0.15, 0.3, 0.6), lw=(0, 0, -30), feet=lunge("L", 1.4)),
          ease="out", mark="GrabStart", sfx=[_K + "net_haul"],
          fx=[FX("tether", anchor="hands", dist=40, width=1.4, dur=0.6, hand=False, color="main")]),
        K(0.16, S(lt=(10, -10, 0), lt_p=(0, -0.75, 0), ut=(6, -6, 0), head=(-6, 6, 0), R=(0.3, -0.25, 0.4, 0.65),
                  aim=(0.3, -0.6, 0.4), L=(-0.25, 0.0, -0.85, 0.95), lw=(0, 0, -30), feet=lunge("L", 1.3)),
          ease="out",
          fx=[FX("tether", anchor="hands", dist=26, width=1.4, dur=0.6, hand=False, color="main")]),
        K(0.16, S(lt=(14, 12, 0), lt_p=(0, -0.8, 0), ut=(8, 8, 0), head=(-8, -8, 0), R=(0.3, 0.0, -0.8, 0.95),
                  aim=(0.2, -0.3, -0.9), L=(-0.3, -0.25, 0.4, 0.65), lw=(0, 0, -30), feet=lunge("L", 1.2)),
          ease="out", mark="GrabEnd",
          fx=[FX("tether", anchor="hands", dist=14, width=1.4, dur=0.6, hand=False, color="main"),
              FX("burst", anchor="front", dist=14, size=2.2, count=20, dur=0.8, color="second", motif="dust")]),
        Cut("Foot On It", window=0.8, on_hit=True,
            strike=strike("circle", knock="none", power=4, radius=16, centre=4, damage=False),
            notes="He steps up and plants his foot on the catch, arms folded: the root becomes 2 s and the caught "
                  "can't use movement moves. Skip it and the net lets go after 1 s."),
        # he plants his front foot up on the catch, arms folded, grinning down
        K(0.14, S(lt=(4, 10, 0), lt_p=(0, -0.4, 0), ut=(6, 6, 0), head=(16, -8, 16), R=(-0.5, 0.1, -0.35, 0.45),
                  aim=(-0.3, 0.6, -0.6), L=(0.5, 0.05, -0.35, 0.45), feet={"R": (0.6, 0.3, 0), "L": (-0.5, -1.2, 0.5)}),
          snap=0.12, hitstop=0.1, hit=True, payoff=True, sfx=[_K + "foot_stamp"],
          fx=[FX("ring", anchor="front", dist=3, radius=8, dur=0.7, width=1.4, color="main"),
              FX("burst", anchor="front", dist=3, size=2.0, count=16, dur=1.0, color="accent", motif="ember")]),
        K(0.2, S(lt=(4, 12, 0), lt_p=(0, -0.42, 0), ut=(6, 8, 0), head=(20, -12, 20), R=(-0.5, 0.1, -0.35, 0.45),
                 aim=(-0.3, 0.6, -0.6), L=(0.5, 0.05, -0.35, 0.45), feet={"R": (0.6, 0.3, 0), "L": (-0.5, -1.2, 0.5)}),
          hold=0.2),
        Tail("He hops off the catch and dusts his palms together, smirking."),
        K(0.26, S(lt=(2, 14, -4), lt_p=(0, -0.35, 0), ut=(2, 8, 0), head=(-4, -14, 14), R=(0.15, 0.1, -0.5, 0.5),
                  aim=(0.2, 0.6, -0.6), L=(-0.1, 0.12, -0.5, 0.5), lw=(0, 0, 0), feet=stand(0.7)), ease="inout"),
        K(0.14, S(lt=(2, 14, -4), lt_p=(0, -0.35, 0), ut=(2, 8, 0), head=(-4, -14, 14), R=(0.3, 0.05, -0.45, 0.55),
                  aim=(0.3, 0.5, -0.6), L=(-0.25, 0.15, -0.45, 0.55), lw=(0, 0, 0), feet=stand(0.7)), ease="inout"),
        K(0.14, S(lt=(2, 14, -4), lt_p=(0, -0.35, 0), ut=(2, 8, 0), head=(-6, -16, 16), R=(0.12, 0.12, -0.5, 0.5),
                  aim=(0.2, 0.6, -0.6), L=(-0.08, 0.14, -0.5, 0.5), lw=(0, 0, 0), feet=stand(0.7)), ease="inout",
          hold=0.35),
    ], notes="Whirls the net over his head, flings it wide, hauls the catch in hand over hand (stage 1); recast: Foot "
             "On It, a foot planted on the catch, arms folded; tail: dusts his palms."),
    strike=strike("point", knock="pull", power=10, radius=16, centre=45),
    # hold: the net burned to a 25-stud ash outline (arming); the gods' net snaps shut 2 s later (tier 5)
    release_strike=strike("circle", knock="none", power=0, radius=25, centre=45, damage=False),
    hold_fx=[FX("zone", anchor="front", dist=25, radius=25, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="accent", motif="ember")],
)

# =========================================================================================== F: Bound Beneath the Serpent
# Committed under super armour (bound: rooted, CC-immune, 50% less damage): chains strike him to his knees with his arms
# dragged down behind him under the huge serpent (the 1.5 s windup). Each fall of the venom he writhes and an
# earthquake crosses 120 studs (tremor lines 0.6 s ahead: jump them), three times; the chains crack (1.2 s warning)
# and he bursts free in a 50-stud wildfire blast (Ultimate, Payoff on everyone the quakes knocked down or the chains
# rooted). Tail: he lands and laughs, hands on his hips.
F = Move(
    tap=Clip([
        # struck by the chains: arms flung out, knees buckling
        K(0.22, S(lt=(14, 0, 0), lt_p=(0, -0.6, 0), ut=(12, 0, 0), head=(-26, 0, 0), R=(0.95, 0.25, 0.25, 1),
                  aim=(0.6, 0.6, 0.4), L=(-0.95, 0.25, 0.25, 1), lw=(0, 0, -30), feet=wide(0.9)), snap=0.2,
          hitstop=0.12, mark="SuperArmorStart", sfx=[_K + "chains"],
          fx=[FX("flash", intensity=0.4, dur=0.15, color="main"),
              FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=70, strike=4.9, dur=5.5,
                 color="main", color2="accent"),
              FX("darken", intensity=0.6, dur=7.0)]),
        # dragged to his knees, arms hauled down and back behind him by the chains
        K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -1.85, 0), ut=(6, 0, 0), head=(-20, 0, 0), **CHAINED), ease="in",
          label="gather", hold=0.5, tremble=1.0,
          fx=[FX("tether", anchor="hands", dist=9, width=1.2, dur=0.8, color="main"),
              FX("field", anchor="feet", radius=120, dur=6.0, color="main"),
              FX("shake", intensity=0.4, dur=0.3)]),
        # the venom falls: he writhes left, head thrown back, and the earth shakes
        K(0.16, S(lt=(12, 30, 16), lt_p=(0, -1.65, 0), ut=(16, 22, 14), head=(-36, 26, 14), **CHAINED),
          snap=0.15, hitstop=0.12, hit=True, label="release", tremble=2.0, hold=0.18,
          sfx=[SFX(_K + "quake", delay=-0.3)],
          fx=[FX("ring", anchor="feet", radius=120, dur=1.0, width=3.0, color="accent"),
              FX("cracks", anchor="feet", radius=60, dur=1.6, color="main"),
              FX("burst", anchor="head", size=1.6, count=14, dur=0.8, color="main", motif="drop"),
              FX("shake", intensity=0.8, dur=0.5)]),
        K(0.34, S(lt=(-4, 0, 0), lt_p=(0, -1.85, 0), ut=(4, 0, 0), head=(-18, 0, 0), **CHAINED), ease="inout",
          hold=0.22, tremble=0.6),
        # ...writhes right
        K(0.16, S(lt=(12, -30, -16), lt_p=(0, -1.65, 0), ut=(16, -22, -14), head=(-36, -26, -14), **CHAINED),
          snap=0.15, hitstop=0.12, hit=True, tremble=2.0, hold=0.18, sfx=[SFX(_K + "quake", delay=-0.3)],
          fx=[FX("ring", anchor="feet", radius=120, dur=1.0, width=3.0, color="accent"),
              FX("cracks", anchor="feet", radius=90, dur=1.6, color="main"),
              FX("burst", anchor="head", size=1.6, count=14, dur=0.8, color="main", motif="drop"),
              FX("shake", intensity=0.9, dur=0.5)]),
        K(0.34, S(lt=(-4, 0, 0), lt_p=(0, -1.85, 0), ut=(4, 0, 0), head=(-18, 0, 0), **CHAINED), ease="inout",
          hold=0.22, tremble=0.6),
        # ...and once more, straight up, roaring at the serpent: the biggest quake
        K(0.16, S(lt=(20, 0, 0), lt_p=(0, -1.55, 0), ut=(22, 0, 0), head=(-44, 0, 0), **CHAINED),
          snap=0.15, hitstop=0.18, hit=True, tremble=2.2, hold=0.2, sfx=[SFX(_K + "quake", delay=-0.3)],
          fx=[FX("ring", anchor="feet", radius=120, dur=1.0, width=3.4, count=2, color="accent"),
              FX("cracks", anchor="feet", radius=120, dur=1.8, color="main"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # he curls down tight over his knees as the chains begin to crack: 1.2 s warning
        K(0.4, S(lt=(-34, 0, 0), lt_p=(0, -1.85, 0), ut=(-22, 0, 0), head=(16, 0, 0), **CHAINED), ease="inout",
          hold=0.8, tremble=1.8, sfx=[_K + "chains_crack"],
          fx=[FX("charge", anchor="root", size=4.0, dur=1.2, color="accent"),
              FX("zone", anchor="feet", radius=50, dur=1.4, runes=True, color="accent"),
              FX("aura", anchor="root", size=2.2, dur=1.4, color="main")]),
        # free: he bursts up into the air, arms flung wide, in a 50-stud blast of wildfire
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 1.8, 0), ut=(12, 0, 0), head=(-24, 0, 0), R=(0.95, 0.5, 0.1, 1),
                  aim=(0.9, 0.1, 0.4), L=(-0.95, 0.5, 0.1, 1), lw=(0, 0, -40), feet=air(0.6, 0.3), legs=STAR_AIR,
                  air=True),
          snap=0.15, hitstop=0.3, hit=True, payoff=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.3"],
          sfx=[_K + "wildfire_blast"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="accent"),
              FX("ring", anchor="feet", radius=50, dur=1.0, width=5.0, count=3, color="main"),
              FX("pillar", anchor="feet", radius=12, height=140, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.4, color="accent", motif="ember"),
              FX("burst", anchor="root", size=5.0, count=30, dur=1.2, color="main", motif="spark"),
              FX("shake", intensity=1.2, dur=0.8)]),
        # lands
        K(0.26, S(lt=(-14, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.8, -0.35, 0.3, 0.95),
                  aim=(0.5, -0.5, -0.6), L=(-0.8, -0.35, 0.3, 0.95), lw=(0, 0, -30), feet=wide(1.0)), ease="in",
          mark="Land"),
        Tail("He straightens, hands on his hips, and laughs at the sky."),
        K(0.4, S(lt=(12, 10, -6), lt_p=(0, -0.35, 0), ut=(12, 6, 0), head=(-32, -6, 10), R=(0.45, -0.25, 0.1, 0.5),
                 aim=(0.3, -0.6, -0.7), L=(-0.45, -0.25, 0.1, 0.5), lw=(0, 0, 60), feet=stand(0.75)), ease="inout",
          hold=0.7, tremble=1.4, sfx=[_K + "laugh"],
          fx=[FX("aura", anchor="root", size=2.2, dur=2.0, color="accent")]),
    ], notes="Chains strike him to his knees with his arms dragged behind; three writhes shake the earth; he curls as "
             "the chains crack, bursts free in a 50-stud wildfire blast and lands; tail: hands on hips, laughing."),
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
      sfx=[_K + "chains"],
      fx=[FX("darken", intensity=0.55, dur=7.5),
          FX("tether", anchor="hands", dist=9, width=1.0, dur=0.8, color="main")]),
    # his shoulders start to shake: a chuckle
    K(0.4, S(lt=(-4, 0, 0), lt_p=(0, -1.88, 0), ut=(-6, 0, 0), head=(-16, 0, 12), **SHACKLED), ease="inout",
      hold=0.5, tremble=1.0,
      fx=[FX("burst", anchor="head", size=1.0, count=8, dur=1.0, color="accent", motif="spark")]),
    # then he throws his head back and laughs out loud
    K(0.4, S(lt=(12, 0, 0), lt_p=(0, -1.85, 0), ut=(14, 0, 0), head=(-34, 0, 8), **SHACKLED), ease="inout",
      hold=0.5, tremble=1.8, sfx=[_K + "laugh"],
      fx=[FX("aura", anchor="root", size=1.8, dur=1.6, color="main"),
          FX("burst", anchor="head", size=1.6, count=14, dur=1.2, color="main", motif="glyph")]),
    # straining his wrists apart, shaking with effort
    K(0.5, S(lt=(-10, 0, 0), lt_p=(0, -1.85, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.42, -0.25, -0.55, 0.62),
             aim=(0.4, -0.3, -0.85), L=(-0.42, -0.25, -0.55, 0.62), lw=(0, 0, 0), feet=kneel("R"), legs=SEIZA),
      ease="inout", hold=0.5, tremble=2.2, mark="VFX_Windup", sfx=[_K + "chains_crack"],
      fx=[FX("charge", anchor="hands", size=3.2, dur=1.0, color="accent"),
          FX("hero", shape="chains", anchor="feet", dist=0, size=26, strike=0.9, dur=4.0, color="main",
             color2="accent")]),
    # the chains snap (the change): arms flung wide, wildfire in his hair
    K(0.12, S(lt=(10, 0, 0), lt_p=(0, -1.7, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.95, 0.3, 0.1, 1),
              aim=(0.7, 0.5, -0.3), L=(-0.95, 0.3, 0.1, 1), lw=(0, 0, -30), feet=kneel("R"), legs=SEIZA),
      snap=0.15, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=[_K + "wildfire_blast"],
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


# =========================================================================================== v5 extras
# Many Shapes, the Fly's entry: he snaps small in the green-orange flash and blinks 15 studs, elbows buzzing like
# wings (no damage).
X_FLY = Extra("FlyEntry", Clip([
    K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.3, 0), ut=(-20, 0, 0), head=(14, 0, 0), R=(0.3, -0.25, -0.6, 0.45),
              aim=(0.2, -0.5, -0.8), L=(-0.3, -0.25, -0.6, 0.45), feet=squat(0.6)), hold=0.05, tremble=1.2,
      mark="VFX_Shift", sfx=[_K + "shift"],
      fx=[FX("flash", intensity=0.3, dur=0.12, color="accent"),
          FX("burst", anchor="root", size=2.4, count=24, dur=0.6, color="main", motif="smoke")]),
    # pops up and away: on his toes, elbows up and buzzing
    K(0.08, S(lt=(6, 0, 0), lt_p=(0, 0.6, 0), ut=(8, 0, 0), head=(-12, 0, 6), R=(0.7, 0.35, 0.35, 0.5),
              aim=(0.4, -0.3, -0.8), L=(-0.7, 0.35, 0.35, 0.5), feet=air(0.3, 0.4), air=True), snap=0.1,
      mark="VFX_Blink",
      fx=[FX("trail", anchor="root", dur=0.3, width=1.4, afterimages=4, color="main"),
          FX("burst", anchor="root", size=1.2, count=14, dur=0.5, color="accent", motif="spark")]),
    K(0.08, S(lt=(6, 0, 0), lt_p=(0, 0.65, 0), ut=(8, 0, 0), head=(-12, 0, 6), R=(0.7, 0.55, 0.4, 0.5),
              aim=(0.4, -0.1, -0.8), L=(-0.7, 0.55, 0.4, 0.5), feet=air(0.3, 0.4), air=True), ease="linear"),
    K(0.08, S(lt=(6, 0, 0), lt_p=(0, 0.6, 0), ut=(8, 0, 0), head=(-12, 0, 6), R=(0.7, 0.2, 0.35, 0.5),
              aim=(0.4, -0.4, -0.8), L=(-0.7, 0.2, 0.35, 0.5), feet=air(0.3, 0.4), air=True), ease="linear"),
    K(0.08, S(lt=(6, 0, 0), lt_p=(0, 0.65, 0), ut=(8, 0, 0), head=(-12, 0, 6), R=(0.7, 0.55, 0.4, 0.5),
              aim=(0.4, -0.1, -0.8), L=(-0.7, 0.55, 0.4, 0.5), feet=air(0.3, 0.4), air=True), ease="linear"),
    # settles, a cocky little hover, then down
    K(0.24, S(lt=(-4, 10, 0), lt_p=(0, -0.5, 0), ut=(0, 6, 0), head=(-4, -12, 16), R=(0.6, 0.2, 0.3, 0.55),
              aim=(0.4, -0.4, -0.8), L=(-0.6, 0.2, 0.3, 0.55), feet=stand(0.6)), ease="in", mark="Land", hold=0.2),
], notes="Fly entry: he snaps small in the green-orange flash and blinks 15 studs, elbows buzzing like wings."),
    role="form", key="X", motion=teleport("VFX_Blink", 15))

# Many Shapes, the Mare's entry: he rears with both fists up like forehooves, comes down and gallops 50 studs.
X_MARE = Extra("MareEntry", Clip([
    K(0.2, S(lt=(26, 0, 0), lt_p=(0, -0.2, 0), ut=(18, 0, 0), head=(-32, 0, 8), R=(0.3, 0.85, -0.4, 0.85),
             rw=(70, 0, 0), aim=(0.2, 0.6, -0.8), L=(-0.3, 0.8, -0.4, 0.85), lw=(70, 0, 0),
             feet=one_leg("R", 0.9)),
      ease="out", hold=0.08, tremble=1.0, mark="VFX_Shift", sfx=[_K + "shift"],
      fx=[FX("flash", intensity=0.3, dur=0.12, color="accent"),
          FX("burst", anchor="root", size=3.0, count=30, dur=0.7, color="accent", motif="ember")]),
    # the hooves come down and he gallops: a long, low forward lean, arms pumping
    K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.3, -0.5, -0.6, 0.9),
              aim=(0.2, -0.6, -0.8), L=(-0.3, -0.45, 0.5, 0.9), feet=lunge("L", 1.4)), snap=0.12, mark="VFX_Gallop",
      fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="accent"),
          FX("burst", anchor="feet", size=2.2, count=20, dur=0.6, color="second", motif="dust")]),
    K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.3, -0.45, 0.5, 0.9),
              aim=(0.2, -0.6, 0.6), L=(-0.3, -0.5, -0.6, 0.9), feet=lunge("L", 1.2)), ease="inout"),
    K(0.16, S(lt=(-26, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.3, -0.5, -0.6, 0.9),
              aim=(0.2, -0.6, -0.8), L=(-0.3, -0.45, 0.5, 0.9), feet=lunge("L", 1.4)), ease="inout",
      mark="VFX_GallopEnd"),
    # pulls up with a toss of the head, like a mane flicked back
    K(0.26, S(lt=(8, 12, 0), lt_p=(0, -0.4, 0), ut=(8, 6, 0), head=(-26, -20, 14), R=(0.55, -0.55, -0.1, 0.85),
              aim=(0.35, -0.4, -0.8), L=(-0.45, -0.55, 0.1, 0.8), feet=stand(0.7)), ease="out", hold=0.3),
], notes="Mare entry: rears with both fists up like forehooves, comes down into a 50-stud gallop, tosses his head."),
    role="form", key="X", motion=dash("VFX_Gallop", "VFX_GallopEnd", 50))

# Hold X from a shape: turning back into himself bursts 12 studs of green wildfire (tier 2).
X_TURN_BACK = Extra("TurnBack", Clip([
    K(0.16, tweak(ALL_FOURS, lt=(-50, 0, 0), lt_p=(0, -1.25, 0), head=(30, 0, 0)), ease="inout", hold=0.14,
      tremble=1.6,
      fx=[FX("charge", anchor="root", size=2.4, dur=0.2, color="accent")]),
    # springs upright, flinging his arms wide in a ring of wildfire: himself again
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.95, 0.35, 0.1, 1),
             aim=(0.8, 0.4, -0.3), L=(-0.95, 0.35, 0.1, 1), lw=(0, 0, -30), feet=wide(1.0)),
      snap=0.15, hitstop=0.08, hit=True, mark="VFX_Unshift", sfx=[_K + "turn_back"],
      fx=[FX("flash", intensity=0.35, dur=0.15, color="accent"),
          FX("ring", anchor="feet", radius=12, dur=0.6, width=2.0, color="accent"),
          FX("burst", anchor="root", size=3.6, count=36, dur=0.8, color="main", motif="ember")]),
    K(0.3, S(lt=(4, 14, -4), lt_p=(0, -0.35, 0), ut=(4, 6, 0), head=(-6, -14, 16), R=(0.55, -0.6, -0.1, 0.85),
             aim=(0.35, -0.4, -0.8), L=(-0.45, -0.25, 0.1, 0.5), lw=(0, 0, 60), feet=stand(0.7)), ease="inout",
      hold=0.3),
], notes="Turning back from a shape (hold X): from all fours he springs upright flinging his arms wide in a 12-stud ring "
         "of green wildfire, then a hand on his hip."),
    role="outcome", key="X", strike=strike("circle", knock="back", power=6, radius=12))

# Many Shapes' state change: one hit of 15% of his max health knocks him out of a shape. He tumbles out of the flash,
# stumbles back holding his head, then shrugs it off with a grin (the moment to punish him).
X_BROKEN = Extra("ShapeBroken", Clip([
    K(0.08, S(lt=(18, -10, 8), lt_p=(0, -0.45, 0), ut=(16, -6, 6), head=(-24, 10, 10), R=(0.7, 0.6, 0.4, 0.9),
              aim=(0.5, 0.6, 0.4), L=(-0.7, 0.65, 0.35, 0.9), feet=wide(0.9)), snap=0.12,
      mark="VFX_Unshift", sfx=[_K + "shape_broken"],
      fx=[FX("flash", intensity=0.25, dur=0.1, color="second"),
          FX("burst", anchor="root", size=3.0, count=30, dur=0.7, color="second", motif="shard")]),
    # stumbles back a step, one hand on his head
    K(0.26, S(lt=(10, -16, 6), lt_p=(0, -0.65, 0), ut=(8, -10, 4), head=(-10, 18, 14), R=(0.6, -0.55, 0.1, 0.85),
              aim=(0.35, -0.4, -0.8), L=(-0.12, 0.6, 0.0, 0.42), lw=(0, 60, 0), feet=lunge("R", 1.0)),
      ease="out", tremble=1.0,
      fx=[FX("burst", anchor="head", size=1.0, count=8, dur=0.8, color="accent", motif="star")]),
    K(0.22, S(lt=(6, -10, 4), lt_p=(0, -0.6, 0), ut=(6, -6, 2), head=(-6, 12, 18), R=(0.6, -0.55, 0.1, 0.85),
              aim=(0.35, -0.4, -0.8), L=(-0.14, 0.58, 0.05, 0.4), lw=(0, -40, 0), feet=lunge("R", 1.0)),
      ease="inout"),
    # a shrug: both palms up, a lopsided grin
    K(0.24, S(lt=(2, 12, -4), lt_p=(0, -0.35, 0), ut=(4, 4, 0), head=(-4, -10, 18), R=(0.6, -0.3, -0.5, 0.7),
              aim=(0.3, -0.1, -0.95), L=(-0.6, -0.3, -0.5, 0.7), lw=(0, 0, -60), feet=stand(0.7)), ease="inout",
      hold=0.3),
], notes="Knocked out of a shape (one hit of 15% of his max health): he tumbles out of the flash, stumbles back holding "
         "his head, then shrugs it off with a lopsided grin."), role="outcome", key="X")

# Passive, My Head, Not My Neck: a hit over 25% of his max health deals only 25% (every 45 s). The big hit snaps his
# head back; he clutches his throat, then taps his neck with two fingers and wags one at them, laughing.
NOT_MY_NECK = Extra("NotMyNeck", Clip([
    K(0.08, S(lt=(16, 0, 0), lt_p=(0, -0.45, 0), ut=(16, 0, 0), head=(-30, 0, 0), R=(0.6, -0.55, 0.1, 0.85),
              aim=(0.35, -0.4, -0.8), L=(-0.12, 0.25, -0.4, 0.3), lw=(0, 90, 0), feet=wide(0.9)), snap=0.12,
      mark="VFX_Saved", sfx=[_K + "not_my_neck"],
      fx=[FX("flash", intensity=0.3, dur=0.12, color="main"),
          FX("ring", anchor="head", radius=4, dur=0.5, width=0.8, air=True, color="main")]),
    K(0.24, S(lt=(-8, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.6, -0.55, 0.1, 0.85),
              aim=(0.35, -0.4, -0.8), L=(-0.1, 0.25, -0.38, 0.3), lw=(0, 90, 0), feet=wide(0.9)), ease="out",
      tremble=1.0),
    # taps his neck with two fingers...
    K(0.2, S(lt=(2, 10, -4), lt_p=(0, -0.4, 0), ut=(2, 6, 0), head=(-6, -14, 18), R=(0.6, -0.55, 0.1, 0.85),
             aim=(0.35, -0.4, -0.8), L=(-0.14, 0.3, -0.3, 0.3), lw=(0, 60, 0), feet=stand(0.7)), ease="inout"),
    # ...and wags a finger at them, laughing
    K(0.16, S(lt=(4, 10, -4), lt_p=(0, -0.4, 0), ut=(6, 6, 0), head=(-14, -10, 14), R=(0.6, -0.55, 0.1, 0.85),
              aim=(0.35, -0.4, -0.8), L=(-0.25, 0.45, -0.6, 0.6), lw=(0, 0, 30), feet=stand(0.7)), ease="inout",
      sfx=[_K + "laugh"]),
    K(0.14, S(lt=(4, 10, -4), lt_p=(0, -0.4, 0), ut=(6, 6, 0), head=(-14, -10, 14), R=(0.6, -0.55, 0.1, 0.85),
              aim=(0.35, -0.4, -0.8), L=(-0.25, 0.45, -0.6, 0.6), lw=(0, 0, -30), feet=stand(0.7)), ease="inout",
      hold=0.3, tremble=0.8),
], notes="Passive: a huge hit snaps his head back; he clutches his throat, taps his neck with two fingers and wags one "
         "at them, laughing (the hit capped at 25%)."), role="passive")

# C hold: he lies in a giantess's voice - for 3 s he is a hunched old giantess in a grey shawl (enemies within 25
# studs can't be healed or revived). The loop: a slow, hunched shuffle, one hand clutching the shawl at her chin.
GIANTESS = Extra("Giantess", Clip([
    K(0, S(lt=(-26, 8, 6), lt_p=(0, -0.6, 0), ut=(-18, 4, 4), head=(20, -6, -8), R=(0.45, -0.55, -0.35, 0.7),
           aim=(0.2, -0.8, -0.5), L=(0.0, 0.3, -0.35, 0.32), lw=(0, 0, 60), feet=stand(0.5))),
    K(0.6, S(lt=(-26, -8, -6), lt_p=(0, -0.65, 0), ut=(-18, -4, -2), head=(22, 6, 8), R=(0.45, -0.5, -0.4, 0.7),
             aim=(0.2, -0.8, -0.5), L=(0.0, 0.3, -0.35, 0.32), lw=(0, 0, 60), feet=stand(0.5)), ease="inout",
      sfx=[_K + "giantess"]),
    K(0.6, S(lt=(-26, 8, 6), lt_p=(0, -0.6, 0), ut=(-18, 4, 4), head=(20, -6, -8), R=(0.45, -0.55, -0.35, 0.7),
             aim=(0.2, -0.8, -0.5), L=(0.0, 0.3, -0.35, 0.32), lw=(0, 0, 60), feet=stand(0.5)), ease="inout"),
], loop=True, notes="C hold (loop): the harmless old giantess, hunched and swaying, one hand clutching the shawl at her "
                    "chin."), role="loop", key="C")

KIT = Kit("The Shapeshifting Trickster", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[X_FLY, X_MARE, X_TURN_BACK, X_BROKEN, NOT_MY_NECK, GIANTESS],
          notes="God Tier, Form: the liar's slouch, mockery in every hold, the earth shaking when he is bound. v5: Z "
                "with The Sprig Comes Home, X Salmon with its trick and the Seal variant, C with You, You and You, V "
                "with Foot On It.")
