"""Rasputin (Historical Element, ice; staff in the right hand, the left hand bare for palms, cakes and the letter):
the man they could not kill.

  M1   four blows: a straight icy left palm to the chest, a palm slapped down from overhead onto the crown, a low
       two-handed staff sweep in a full turn that flicks up at the end, then the staff held level in both hands and
       shoved forward like a wall of river water (14-stud push).
  Z    Cakes and Madeira: he looks down at the plate, pops a cake, shrugs (nothing happened), cocks three cakes by his
       ear and flicks them in a fan right, centre, left; pats his belly. Hold: drinks the Madeira, head thrown back,
       then hunches and spits a 20-stud violet cone and wipes his beard.
  X    The Torn Epaulette: slumped dead on one knee (the hold plays dead here), the eyes snap open, he lurches 20
       studs with the claw out, clamps the shoulder, pulls them face to face, rips the epaulette away over his
       shoulder and holds it up to look at it.
  C    Hole in the Ice: kneeling, fist raised, he punches a hole in the ground, dives in head first, glides under the
       ice in two breaststrokes, then bursts out of the geyser spinning with the staff overhead and lands crouched.
  V    Letter to the Tsar: the letter drawn from his robe, unfolded and read (the 0.8 s windup), turned outward and
       raised overhead in a slow spin as the script spirals off, then the staff butt slammed down as the seal; the
       letter folded back to his chest, head bowed.
  F    The Raised Hand: staff lifted high in both hands and stamped (the ice closes over 45 studs), he dives under,
       glides and strikes up from below three times, sinks to one knee, the frozen hand rises, he stands with it
       raised and makes the sign of the cross: down, then right to left, two 70-stud lines of ice.
  Awaken  The Fourth Death: he goes rigid and topples backward like a plank, lies dead, the eyes open, and he rises
       stiff as a board, pivoting on his heels in jerks; shudders off meltwater; raises his hand and the fourth black
       candle lights over his head (the change); a crooked blessing; his guard.
"""
import math

from powers_v4_lib import *  # noqa: F401,F403
from core_lib import fk, strip, lowest, FLOOR, CORNERS

# ---- floor-band settle (library quirk, see the report) ---------------------------------------------------------------
_CTX = Ctx("Historical", "staff")
_LEGJ = ("RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot")


def settle_floor(kit):
    """solve() accepts a pose up to 0.06 under the floor, but the floor pass re-splits key pairs deeper than 0.05 with
    IK in-betweens solved from a stale seed (arm flips). Lift such grounded poses clear of that band."""
    clips = list(kit.M1) + [m.tap for m in kit.moves.values()] + [kit.Awaken]
    clips += [m.release for m in kit.moves.values() if isinstance(m.release, Clip)]
    clips += [e.clip for e in kit.extras]
    for c in clips:
        for b in c.beats:
            if not isinstance(b, K):            # v5 Cut / Tail sentinels carry no pose
                continue
            sp = b.spec
            if sp.get("legs") or sp.get("air") or b.spin or b.flip:
                continue
            P, air = solve(sp, _CTX)
            pen = FLOOR - lowest(fk(strip(P)))[0]
            if not air and 0.03 < pen <= 0.065:
                lp = tuple(P["LowerTorso"].get("p", sp.get("lt_p", (0, 0, 0))))
                b.spec = dict(sp, lt_p=(lp[0], lp[1] + pen - 0.015, lp[2]))
    return kit


def plank(theta, head_yaw=0.0):
    """Stiff as a board, tipped back `theta` degrees about the heels (90 = lying on his back), arms crossed on the
    chest, the staff held along the body. The root is placed so the body just rests on the floor."""
    t = math.radians(theta)
    c, s = math.cos(t), math.sin(t)

    def cr(x, y, z, e):                     # a chest-relative arm direction, tipped back with the body
        return (x, y * c - z * s, y * s + z * c, e)

    sp = S(lt=(theta, 0, 0), lt_p=(0, 0, 0), head=(0.41 * theta, head_yaw, 0), R=cr(-0.35, 0.1, -0.5, 0.45),
           L=cr(0.35, 0.1, -0.5, 0.45), aim=(0, c, s), one_hand=True, legs={j: (0.0, 0.0, 0.0) for j in _LEGJ},
           air=theta > 5)
    P, _ = solve(sp, _CTX)
    W = fk(strip(P))
    lo = lowest(W)[0]
    fz = sum(sum(W[f][0] @ cc + W[f][1] for cc in CORNERS[f])[2] / len(CORNERS[f]) for f in ("RightFoot", "LeftFoot"))
    return dict(sp, lt_p=(0, FLOOR + 0.01 - lo, max(-0.8, min(0.8, -0.15 - fz / 2))))


# ---- recurring stances ----------------------------------------------------------------------------------------------
STAFF = dict(R=(0.42, -0.3, -0.5, 0.62), aim=(0.12, 1, -0.08), one_hand=True)       # staff planted upright, right hand
STAFF_K = dict(R=(0.45, -0.45, -0.4, 0.62), aim=(0.12, 1, -0.05), one_hand=True)    # the same, on one knee
# his guard: leaning a little on the planted staff, left hand raised at the chest in a two-fingered blessing
GUARD = S(lt=(-6, 8, 0), lt_p=(0, -0.35, 0), ut=(-6, 6, 0), head=(-4, 0, -8), L=(-0.1, 0.3, -0.75, 0.55),
          lw=(-20, 0, 0), feet=lunge("L", 0.75), **STAFF)
# slumped dead on one knee in the snow (X's gather and the hold's play-dead loop)
DEAD = S(lt=(-28, 0, 8), lt_p=(0, -1.1, 0), ut=(-22, 0, 10), head=(-34, 0, 24), R=(0.4, -0.75, -0.3, 0.75),
         aim=(0.4, -0.1, -0.9), one_hand=True, L=(-0.15, -0.9, -0.25, 0.9), feet=kneel("L"))

# =========================================================================================== M1: Frost palm and staff
M1 = [
    # 1. a straight icy left palm to the chest, stepping in on the staff: a violet handprint
    Clip([
        K(0.13, S(lt=(4, 26, 0), lt_p=(0, -0.45, 0), ut=(2, 16, 0), head=(-4, 0, 0), L=(-0.35, 0.35, -0.05, 0.45),
                  lw=(-60, 0, 0), feet=lunge("L", 0.9), **STAFF)),
        K(0.09, S(lt=(-22, -14, 0), lt_p=(0, -0.65, 0), ut=(-8, -10, 0), head=(10, 0, 0), L=(0.05, 0.1, -1, 1),
                  lw=(-80, 0, 0), feet=lunge("L", 1.35), **STAFF),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="front", dist=6, size=1.6, count=12, dur=0.45, color="second", motif="drop"),
              FX("ring", anchor="front", dist=7, radius=6, width=1.0, dur=0.4, air=True, color="second")]),
        K(0.16, S(lt=(-16, -10, 0), lt_p=(0, -0.6, 0), ut=(-6, -8, 0), L=(0.05, 0.05, -0.95, 0.95), lw=(-60, 0, 0),
                  feet=lunge("L", 1.3), **STAFF), hold=0.08),
    ], notes="A straight icy left palm to the chest, stepping in on the planted staff; a violet handprint."),
    # 2. the palm lifted high overhead and slapped down onto the crown, sinking deep
    Clip([
        K(0.14, S(lt=(12, -10, 0), lt_p=(0, -0.25, 0), ut=(10, -6, 0), head=(-8, 0, 0), L=(-0.15, 0.95, -0.1, 0.95),
                  lw=(-30, 0, 0), feet=lunge("L", 1.0), **STAFF), tremble=1.0),
        K(0.09, S(lt=(-34, 6, 0), lt_p=(0, -0.85, 0), ut=(-14, 4, 0), head=(14, 0, 0), L=(-0.05, -0.3, -0.95, 1),
                  lw=(-90, 0, 0), feet=lunge("L", 1.4), **STAFF),
          snap=0.22, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="front", dist=6, size=2.0, count=14, dur=0.5, color="second", motif="snow"),
              FX("ring", anchor="front", dist=7, radius=7, width=1.2, dur=0.45, color="second"),
              FX("slash", anchor="root", radius=8, arc=150, tilt=86, spin=-1, width=0.9, dur=0.2, color="main")]),
        K(0.16, S(lt=(-28, 6, 0), lt_p=(0, -0.8, 0), ut=(-12, 4, 0), head=(10, 0, 0), L=(-0.05, -0.4, -0.85, 0.95),
                  lw=(-70, 0, 0), feet=lunge("L", 1.35), **STAFF), hold=0.08),
    ], notes="The palm lifted high overhead and slapped down onto the crown, sinking deep."),
    # 3. the staff swung low in both hands through a full turn at the ankles, then flicked up (pops them up)
    Clip([
        K(0.13, S(lt=(-10, 46, 0), lt_p=(0, -0.6, 0), ut=(-6, 28, 0), R=(-0.45, -0.3, -0.65, 0.8),
                  aim=(-0.7, -0.35, -0.55), feet=wide(1.0))),
        K(0.24, S(lt=(-14, -36, 0), lt_p=(0, -0.95, 0), ut=(-8, -24, 0), head=(6, 0, 0), R=(0.6, -0.4, -0.6, 0.9),
                  aim=(0.8, -0.45, -0.4), feet=wide(1.1)), spin=-360, ease="linear", hit=(-0.12, 0.05),
          fx=[FX("slash", anchor="root", radius=11, arc=360, tilt=-6, spin=-1, width=1.2, dur=0.3, color="accent",
                 particles=True, delay=-0.2),
              FX("burst", anchor="feet", size=1.4, count=12, dur=0.4, color="accent", motif="drop")]),
        K(0.08, S(lt=(4, -30, 0), lt_p=(0, -0.45, 0), ut=(8, -20, 0), head=(-6, 0, 0), R=(0.45, 0.4, -0.75, 1),
                  aim=(0.35, 0.75, -0.55), feet=wide(1.0)), snap=0.2, hitstop=0.07, mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="front", dist=6, size=1.8, count=12, dur=0.4, color="main", motif="snow")]),
        K(0.14, S(lt=(2, -26, 0), lt_p=(0, -0.45, 0), ut=(6, -16, 0), R=(0.4, 0.3, -0.75, 0.95),
                  aim=(0.3, 0.7, -0.6), feet=wide(1.0)), hold=0.08),
    ], notes="The staff swung low in both hands through a full turn at the ankles, then flicked up."),
    # 4. the staff held level across both hands and shoved forward: a wall of river water (14 studs)
    Clip([
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.6, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.15, -0.1, -0.4, 0.42),
                  aim=(-1, 0.02, -0.05), feet=lunge("L", 1.0)), hold=0.06, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.3, color="accent")]),
        K(0.09, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.15, 0.0, -1, 0.95),
                  aim=(-1, 0.02, -0.05), feet=lunge("L", 1.55)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("cone", anchor="front", length=16, angle=60, dur=0.45, color="accent"),
              FX("burst", anchor="front", dist=8, size=2.6, count=24, dur=0.6, color="accent", motif="drop"),
              FX("ring", anchor="front", dist=5, radius=8, width=1.6, dur=0.5, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), R=(0.15, 0.0, -0.95, 0.92),
                 aim=(-1, 0.02, -0.05), feet=lunge("L", 1.5)), hold=0.22),
    ], notes="The staff held level across both hands and shoved forward like a wall of river water; 14 studs."),
]

# =========================================================================================== Z: Cakes and Madeira
# Stage 1 (lock about 0.95 s, it is a combo starter): three cakes fanned and cocked by his ear (the plate's clink is
# the warning), flicked in a fan right, centre, left. Tail: he pops the last cake himself, chews, shrugs (nothing
# happened, as in the cellar) and pats his belly.
Z = Move(
    tap=Clip([
        # three cakes fanned in his fingers, cocked back by his ear
        K(0.2, S(lt=(10, 30, 0), lt_p=(0, -0.5, 0), ut=(8, 20, 0), head=(-4, -10, 0), L=(-0.45, 0.5, 0.1, 0.5),
                 lw=(40, 0, 0), feet=lunge("R", 0.95), **STAFF), ease="out", label="gather", hold=0.14, tremble=1.0,
          sfx=["rasputin/plate_clink"],
          fx=[FX("charge", anchor="hand_l", size=1.8, dur=0.4, color="main"),
              FX("burst", anchor="hand_l", size=0.8, count=8, dur=0.4, color="second", motif="star")]),
        # flicked in a fan: right...
        K(0.08, S(lt=(-12, -10, 0), lt_p=(0, -0.6, 0), ut=(-6, -8, 0), head=(4, 0, 0), L=(0.45, 0.15, -0.85, 1),
                  lw=(-60, 0, 0), feet=lunge("R", 1.2), **STAFF), snap=0.18, mark="Release", label="release",
          hit=(0.3, 0.45), sfx=["rasputin/cake_flick"],
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=35, speed=70, trail=True, impact=True, color="main"),
              FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.4, color="second", motif="star")]),
        # ...centre...
        K(0.1, S(lt=(-16, 4, 0), lt_p=(0, -0.62, 0), ut=(-8, 2, 0), head=(4, 0, 0), L=(0.05, 0.15, -1, 1),
                 lw=(-60, 0, 0), feet=lunge("R", 1.25), **STAFF), snap=0.18, mark="Release", hit=(0.3, 0.45),
          sfx=["rasputin/cake_flick"],
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=35, speed=70, trail=True, impact=True, color="main"),
              FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.4, color="second", motif="star")]),
        # ...left
        K(0.1, S(lt=(-18, 22, 0), lt_p=(0, -0.65, 0), ut=(-8, 14, 0), head=(4, 0, 0), L=(-0.45, 0.15, -0.85, 1),
                 lw=(-60, 0, 0), feet=lunge("R", 1.3), **STAFF), snap=0.2, mark="Release",
          hit=(0.3, 0.45), sfx=["rasputin/cake_flick"],
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=35, speed=70, trail=True, impact=True, color="main"),
              FX("burst", anchor="front", dist=35, size=3.0, count=26, dur=0.9, color="second", motif="star",
                 delay=0.5)]),
        K(0.12, S(lt=(-12, 18, 0), lt_p=(0, -0.55, 0), ut=(-4, 12, 0), head=(2, 0, 0), L=(-0.35, 0.05, -0.8, 0.85),
                  lw=(-40, 0, 0), feet=lunge("R", 1.2), **STAFF), ease="inout", hold=0.05),
        Tail("He pops the last cake himself, chews, shrugs (nothing happened) and pats his belly."),
        # pops a cake into his mouth
        K(0.24, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(6, 0, 4), L=(0.1, 0.45, -0.45, 0.38),
                  lw=(-40, 0, 0), feet=stand(0.62), **STAFF), ease="inout", hold=0.15,
          fx=[FX("burst", anchor="hand_l", size=0.8, count=8, dur=0.5, color="main", motif="star")]),
        # chews, and shrugs with the palm up: nothing happened
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(4, 0, 12), L=(-0.7, 0.05, -0.5, 0.6),
                 lw=(0, 0, -50), feet=stand(0.6), **STAFF), ease="inout", hold=0.25),
        # he pats his belly, head cocked, violet sugar drifting down
        K(0.26, S(lt=(4, 6, 0), lt_p=(0, -0.3, 0), ut=(8, 4, 0), head=(8, 0, -8), L=(-0.05, -0.15, -0.6, 0.42),
                  feet=stand(0.65), **STAFF), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="root", size=3.0, count=22, dur=1.6, color="second", motif="star")]),
    ], notes="Three cakes cocked by his ear and flicked in a fan (stage 1, 0.95 s); tail: pops one himself, shrugs, "
             "pats his belly."),
    # the hold: he drinks the poisoned Madeira and spits a 20-stud violet cone
    release=Clip([
        K(0.22, S(lt=(6, 10, 0), lt_p=(0, -0.35, 0), ut=(12, 6, 0), head=(22, 0, 0), L=(0.1, 0.5, -0.35, 0.38),
                  lw=(-60, 0, 0), feet=stand(0.65), **STAFF), ease="inout", hold=0.3, tremble=0.6,
          sfx=["rasputin/gulp"],
          fx=[FX("aura", anchor="root", size=1.8, dur=1.4, color="core"),
              FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.6, color="second", motif="bubble")]),
        K(0.18, S(lt=(8, 10, 0), lt_p=(0, -0.35, 0), ut=(16, 6, 0), head=(28, 0, 0), L=(0.1, 0.55, -0.3, 0.36),
                  lw=(-70, 0, 0), feet=stand(0.65), **STAFF), ease="inout", hold=0.2,
          fx=[FX("burst", anchor="head", size=1.4, count=10, dur=0.6, color="second", motif="bubble")]),
        # cheeks full, he hunches back and draws up
        K(0.18, S(lt=(12, 0, 0), lt_p=(0, -0.45, 0), ut=(12, 0, 0), head=(14, 0, 0), L=(-0.6, 0.1, -0.4, 0.6),
                  lw=(0, 0, -40), feet=lunge("L", 1.0), **STAFF), ease="out", hold=0.15, tremble=1.4),
        # SPIT: chin thrust forward, the whole body behind it: a glittering violet cone
        K(0.08, S(lt=(-30, 0, 0), lt_p=(0, -0.7, 0), ut=(-14, 0, 0), head=(18, 0, 0), L=(-0.7, -0.2, -0.3, 0.8),
                  lw=(0, 0, -40), feet=lunge("L", 1.35), **STAFF), snap=0.25, hitstop=0.14, mark="Release", hit=True,
          sfx=["rasputin/spit"],
          fx=[FX("cone", anchor="front", length=20, angle=55, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=10, size=3.2, count=30, dur=0.8, color="second", motif="bubble"),
              FX("burst", anchor="front", dist=14, size=2.4, count=20, dur=1.0, color="main", motif="star",
                 delay=0.1),
              FX("shake", intensity=0.4, dur=0.25)]),
        # wipes his beard with the back of his hand
        K(0.24, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(0, 0, 0), head=(0, -10, 0), L=(-0.2, 0.55, -0.45, 0.36),
                  lw=(0, 0, 60), feet=lunge("L", 1.0), **STAFF), ease="inout", hold=0.35),
        K(0.3, GUARD, ease="inout", hold=0.3,
          fx=[FX("burst", anchor="front", dist=12, size=2.4, count=18, dur=1.6, color="second", motif="bubble")]),
    ], notes="Hold: drinks the Madeira with his head thrown back, hunches, spits a 20-stud violet cone, wipes his beard."),
    strike=strike("line", knock="none", power=0, at="Release", reach=35, width=7.2),
    release_strike=strike("cone", knock="none", power=0, at="Release", reach=20, angle=40),
    hold_fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=0.8, count=5, dur=0.4, loop=True, color="second", motif="star")],
)

# =========================================================================================== X: The Torn Epaulette
# Stage 1 (lock about 1.25 s): he drops limp as if dead, the eyes snap open (the hiss of frost is the warning), the
# 0.3 s lurch the counter text names, the seize (0.8 s stun) and the epaulette torn away (one buff ripped off).
# Recast, on hit only (0.6 s, new): Into the Snow - he hauls them by the collar round his hip and slings them 12 studs
# behind him into the snow (knockdown). The choice: M1s on the stunned target where they stand, or put them where
# he wants them (into a hole from C, against a wall).
X = Move(
    tap=Clip([
        # he drops limp on one knee, head lolling: dead
        K(0.16, DEAD, ease="in", label="gather", hold=0.06,
          fx=[FX("aura", anchor="root", size=1.6, dur=0.5, color="dark"),
              FX("burst", anchor="feet", size=1.6, count=12, dur=0.6, color="main", motif="snow")]),
        # THE EYES SNAP OPEN: the head jerks up, nothing else moves
        K(0.05, dict(DEAD, head=(14, 0, 4)), ease="const", hold=0.08, label="release", mark="VFX_Eyes",
          sfx=["rasputin/eyes_hiss"],
          fx=[FX("burst", anchor="head", size=1.2, count=10, dur=0.4, color="accent", motif="spark"),
              FX("flash", intensity=0.25, dur=0.12, color="accent")]),
        # he lurches up off the knee and at them, claw first (20 studs, 0.3 s: the window to hit him)
        K(0.15, S(lt=(-22, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(-0.1, 0.1, -1, 0.9),
                  lw=(-40, 0, 0), R=(0.6, -0.7, -0.2, 0.85), aim=(0.6, -0.5, 0.6), one_hand=True,
                  feet=lunge("R", 1.2)), ease="inout", mark="VFX_Lurch",
          fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=4, color="second"),
              FX("burst", anchor="feet", size=1.6, count=14, dur=0.5, color="main", motif="snow")]),
        K(0.15, S(lt=(-34, 0, 0), lt_p=(0, -0.35, 0), ut=(-10, 0, 0), head=(16, 0, 0), L=(-0.1, 0.25, -1, 0.95),
                  lw=(-40, 0, 0), R=(0.7, -0.6, -0.1, 0.9), aim=(0.6, -0.5, 0.6), one_hand=True,
                  feet=lunge("R", 1.6)), ease="in"),
        # SEIZED by the shoulder: an ice hand clamps
        K(0.08, S(lt=(-20, -8, 0), lt_p=(0, -0.55, 0), ut=(-6, -6, 0), head=(10, 0, 0), L=(0.0, 0.35, -0.9, 0.85),
                  lw=(-30, 0, 0), feet=lunge("R", 1.45), **STAFF),
          snap=0.2, tier="Heavy", hit=True, mark=["GrabStart", "VFX_Grab"],
          fx=[FX("tether", anchor="hand_l", dist=9, width=1.4, hand=True, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=4, size=2.0, count=16, dur=0.5, color="main", motif="snow"),
              FX("flash", intensity=0.3, dur=0.12, color="second")]),
        # pulled in face to face: the stare
        K(0.14, S(lt=(-8, -14, 0), lt_p=(0, -0.5, 0), ut=(-4, -8, 0), head=(4, 0, -12), L=(-0.1, 0.3, -0.55, 0.55),
                  lw=(-20, 0, 0), feet=lunge("R", 1.2), **STAFF), ease="inout", hold=0.08, tremble=1.5,
          fx=[FX("aura", anchor="root", size=1.6, dur=0.6, color="second")]),
        # TORN AWAY: the epaulette ripped back and up over his left shoulder in gold sparks
        K(0.08, S(lt=(6, 36, 0), lt_p=(0, -0.6, 0), ut=(10, 24, 0), head=(-6, 0, 0), L=(-0.75, 0.6, -0.1, 0.95),
                  lw=(0, 0, -40), feet=lunge("R", 1.25), **STAFF),
          snap=0.25, hitstop=0.12, hit=True, mark=["GrabEnd", "VFX_Tear"], sfx=["rasputin/cloth_rip"],
          fx=[FX("burst", anchor="hand_l", size=2.4, count=26, dur=0.7, color="main", motif="spark"),
              FX("ring", anchor="front", dist=4, radius=8, width=1.4, dur=0.5, air=True, color="second"),
              FX("burst", anchor="front", dist=4, size=2.0, count=14, dur=0.6, color="accent", motif="shard"),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.12, S(lt=(2, 28, 0), lt_p=(0, -0.55, 0), ut=(6, 18, 0), head=(-4, 0, 0), L=(-0.7, 0.45, -0.2, 0.9),
                  lw=(0, 0, -30), feet=lunge("R", 1.2), **STAFF), ease="inout"),
        Cut("Into the Snow", window=0.6, on_hit=True,
            strike=strike("point", knock="back", power=6, radius=6, centre=3),
            notes="Hit-confirm (0.6 s): haul the stunned target round his hip by the collar and sling them 12 studs "
                  "behind him into the snow (knockdown)."),
        # the left hand shoots back out and grabs the collar again
        K(0.12, S(lt=(-14, -24, 0), lt_p=(0, -0.6, 0), ut=(-6, -16, 0), head=(6, 6, 0), L=(0.2, 0.15, -0.95, 0.9),
                  lw=(-30, 0, 0), feet=lunge("R", 1.3), **STAFF), snap=0.15, mark="GrabStart"),
        # hauled round his hip, his whole body turning left...
        K(0.18, S(lt=(-6, 30, 0), lt_p=(0, -0.7, 0), ut=(-2, 22, 0), head=(0, 14, 0), L=(-0.75, -0.05, -0.55, 0.9),
                  lw=(-20, 0, 0), feet=wide(1.05), **STAFF), ease="in"),
        # ...and SLUNG behind him into the snow
        K(0.08, S(lt=(-4, 62, 0), lt_p=(0, -0.65, 0), ut=(0, 34, 0), head=(-4, 24, 0), L=(-0.95, 0.1, 0.25, 0.92),
                  lw=(0, 0, -40), feet=wide(1.1), **STAFF), snap=0.2, hitstop=0.12, hit=True,
          mark=["GrabEnd", "Throw"], sfx=["rasputin/splash"],
          fx=[FX("burst", anchor="hand_l", size=2.6, count=26, dur=0.8, color="main", motif="snow"),
              FX("ring", anchor="feet", radius=9, width=1.4, dur=0.5, color="second"),
              FX("shake", intensity=0.4, dur=0.2)]),
        K(0.16, S(lt=(-2, 50, 0), lt_p=(0, -0.55, 0), ut=(2, 28, 0), head=(-2, 20, 0), L=(-0.8, -0.1, 0.2, 0.85),
                  feet=wide(1.05), **STAFF), ease="inout", hold=0.1),
        Tail("He staggers round to face them again and holds the torn epaulette up to the light: a trophy."),
        K(0.34, S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(6, 10, 0), head=(8, 14, 8), L=(-0.25, 0.75, -0.4, 0.75),
                  lw=(-20, 0, 0), feet=stand(0.65), **STAFF), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="hand_l", size=1.6, count=14, dur=1.2, color="main", motif="spark")]),
        K(0.28, GUARD, ease="inout", hold=0.1),
    ], notes="Drops limp, the eyes snap open, a 0.3 s lurch, seize, stare, rip the epaulette (stage 1, 1.25 s); recast "
             "on hit: Into the Snow, slung 12 studs behind him; tail: the epaulette held up as a trophy."),
    # the hold: play dead in the snow, breathing shallow, name tag dimmed
    charge=Clip([
        K(0, DEAD, mark="VFX_ChargeLoop"),
        K(0.7, dict(DEAD, ut=(-25, 0, 12), head=(-38, 0, 27)), ease="inout", hold=0.3),
        K(0.7, DEAD, ease="inout", hold=0.3),
    ], loop=True, notes="Hold loop: slumped dead in the snow, barely breathing."),
    strike=strike("point", knock="pull", power=10, at="VFX_Grab", radius=7, centre=12),
    motion=dash("VFX_Lurch", "VFX_Grab", 20),
    release_strike=strike("point", knock="pull", power=10, at="VFX_Grab", radius=7, centre=6),
    release_motion=dash("VFX_Lurch", "VFX_Grab", 10),
    hold_fx=[FX("zone", anchor="feet", radius=10, dur=0.4, loop=True, color="dark"),
             FX("burst", anchor="root", size=1.0, count=5, dur=0.4, loop=True, color="main", motif="snow")],
)

# =========================================================================================== C: Hole in the Ice
# Stage 1 (lock about 1.25 s): fist raised on one knee, the hole punched (the crunch and glug are the warning), the
# dive, two breaststrokes under the ice (untargetable; the crack line shows the path), the geyser launch. He ends
# riding the top of the spout, on purpose. Recast, on hit only (0.6 s): Back Under - he drops onto the launched
# target and drives them down into the exit hole (Dunked, root 1 s). The cost: that hole is spent, so it no longer
# waits 5 s as a trap.
C = Move(
    tap=Clip([
        # down on one knee, the left fist raised high over the ice
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 10, 0), head=(-14, 0, 0), L=(-0.4, 0.75, 0.05, 0.85),
                 feet=kneel("R"), **STAFF_K), ease="out", label="gather", hold=0.12, tremble=1.5,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, color="main"),
              FX("cracks", anchor="feet", radius=10, dur=1.2, color="second")]),
        # PUNCH: a hole in the ground, black water welling up
        K(0.08, S(lt=(-40, 0, 0), lt_p=(0, -1.1, 0), ut=(-16, 0, 0), head=(10, 0, 0), L=(-0.1, -0.75, -0.65, 1),
                  feet=kneel("R"), **STAFF_K), snap=0.2, hitstop=0.08, label="release", mark="VFX_Hole",
          sfx=["rasputin/ice_punch"],
          fx=[FX("burst", anchor="front", dist=3, size=2.6, count=24, dur=0.6, color="dark", motif="drop"),
              FX("ring", anchor="front", dist=3, radius=6, width=1.4, dur=0.5, color="main"),
              FX("cracks", anchor="front", dist=3, radius=14, dur=1.6, color="main"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # he dives in head first
        K(0.16, S(lt=(-70, 0, 0), lt_p=(0, 0.8, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.15, 0.1, -1, 1),
                  aim=(0.05, -0.2, -1), one_hand=True, L=(-0.15, 0.1, -1, 1), legs=DIVE_AIR, air=True),
          ease="out", mark=["VFX_Dive", "IFrameStart"], sfx=["rasputin/under_ice"],
          fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=0.7, color="dark", motif="drop"),
              FX("trail", anchor="root", dur=0.9, width=3.0, afterimages=0, color="main"),
              FX("cracks", anchor="front", dist=24, radius=24, dur=2.0, color="main")]),
        # under the ice: two breaststrokes
        K(0.18, S(lt=(-84, 0, 0), lt_p=(0, 0.6, 0), ut=(-4, 0, 0), head=(26, 0, 0), R=(0.95, -0.1, -0.2, 1),
                  aim=(0.9, -0.2, 0.3), one_hand=True, L=(-0.95, -0.1, -0.2, 1), legs=DIVE_AIR, air=True),
          ease="inout",
          fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.5, color="second", motif="bubble")]),
        K(0.18, S(lt=(-84, 0, 0), lt_p=(0, 0.6, 0), ut=(-4, 0, 0), head=(26, 0, 0), R=(0.15, 0.1, -1, 1),
                  aim=(0.05, -0.2, -1), one_hand=True, L=(-0.15, 0.1, -1, 1), legs=DIVE_AIR, air=True),
          ease="inout",
          fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.5, color="second", motif="bubble")]),
        # THE GEYSER: he bursts out spinning, staff thrust overhead (launches everyone within 8 studs 10 up)
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, 3.0, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.2, 1, -0.05, 1),
                 aim=(0.05, 1, 0), one_hand=True, L=(-0.5, 0.85, -0.1, 1), lw=(0, 0, 30),
                 legs={"RightUpperLeg": (4, 0, 4), "RightLowerLeg": (-6, 0, 0), "LeftUpperLeg": (8, 0, -4),
                       "LeftLowerLeg": (-12, 0, 0)}, air=True),
          spin=360, ease="out", hit=(-0.04, 0.2), tier="Heavy", mark=["VFX_Appear", "IFrameEnd"],
          sfx=["rasputin/geyser"],
          fx=[FX("pillar", anchor="feet", radius=8, height=70, dur=1.0, color="dark"),
              FX("burst", anchor="root", size=4.0, count=40, dur=0.9, color="main", motif="shard"),
              FX("ring", anchor="feet", radius=8, width=2.4, count=2, dur=0.6, color="main"),
              FX("debris", anchor="feet", count=18, size=2.0, dur=1.2, color="main"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # riding the top of the spout, looking up at what he threw
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, 3.1, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.7, 0.6, -0.1, 1),
                 aim=(0.6, 0.75, -0.1), one_hand=True, L=(-0.7, 0.6, -0.1, 1), lw=(0, 0, 40),
                 legs={"RightUpperLeg": (14, 0, 6), "RightLowerLeg": (-20, 0, 0), "LeftUpperLeg": (20, 0, -6),
                       "LeftLowerLeg": (-30, 0, 0)}, air=True), ease="out",
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="second", motif="drop")]),
        Cut("Back Under", window=0.6, on_hit=True,
            strike=strike("point", knock="down", power=8, radius=8),
            notes="Hit-confirm (0.6 s): drop onto the launched target and drive them down into the exit hole: Dunked "
                  "(root 1 s). That hole is spent."),
        # he comes down on them, staff raised high in both hands
        K(0.16, S(lt=(-10, 0, 0), lt_p=(0, 2.0, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.55, 0.75, 0.1, 0.92),
                  aim=(0.3, 0.9, 0.3), one_hand=True, L=(-0.6, 0.5, -0.3, 0.9), feet=air(0.5, 0.8), air=True),
          ease="inout", mark="VFX_Drop"),
        # ...and the staff driven down through them into the hole: Dunked
        K(0.14, S(lt=(-36, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.08, -0.6, -0.75, 0.95),
                  aim=(0.05, -0.85, -0.5), feet=squat(1.0)), ease="in", tier="Heavy", payoff=True, hit=True,
          mark="Impact", sfx=["rasputin/geyser"],
          fx=[FX("ring", anchor="front", dist=3, radius=8, width=2.2, count=2, dur=0.6, color="dark"),
              FX("burst", anchor="front", dist=3, size=3.0, count=30, dur=0.8, color="dark", motif="drop"),
              FX("cracks", anchor="front", dist=3, radius=12, dur=1.6, color="main"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # he leans on the staff, holding them under
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.08, -0.62, -0.72, 0.92),
                  aim=(0.05, -0.85, -0.5), feet=squat(1.0)), hold=0.2, tremble=1.4,
          fx=[FX("burst", anchor="front", dist=3, size=1.6, count=14, dur=0.8, color="second", motif="bubble")]),
        Tail("He pulls the staff out of the hole and rises dripping into his guard."),
        K(0.36, GUARD, ease="inout", hold=0.35,
          fx=[FX("burst", anchor="root", size=2.6, count=20, dur=1.6, color="dark", motif="drop")]),
    ], notes="Punches a hole, dives, two breaststrokes under the ice, bursts out of a geyser (stage 1, 1.25 s); recast "
             "on hit: Back Under, the launched target driven down into the hole; tail: rises dripping."),
    strike=strike("circle", knock="up", power=10, at="VFX_Appear", radius=8),
    motion=dash("VFX_Dive", "VFX_Appear", 40),
    release_strike=strike("point", knock="down", power=4, at="VFX_Appear", radius=8),
    release_motion=dash("VFX_Dive", "VFX_Appear", 60),
    hold_fx=[FX("cracks", anchor="feet", radius=12, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Letter to the Tsar
# Stage 1 (lock about 1.3 s): the letter drawn and read (the 0.8 s windup; the scratch of the script is the warning),
# then turned outward: the handwriting coils round everyone within 30 studs and every Grudge target within 90
# (Prophesied 5 s) while he turns slowly with it raised. Recast (0.8 s, new): Sealed in Ice - the staff butt slammed
# down as the seal: the prophecy is cashed in NOW as a ring of ice spikes (tier 3) on every Prophesied target within
# 30 studs, and ends. Waiting gambles on the bigger 5 s payback instead.
V = Move(
    tap=Clip([
        # the letter drawn from inside his robe
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-14, 0, 0), L=(0.2, 0.1, -0.45, 0.4),
                 feet=stand(0.6), **STAFF), ease="inout", hold=0.05),
        # unfolded with a flick and read, close to his eyes (the windup)
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(4, 0, -6), L=(-0.1, 0.45, -0.75, 0.7),
                  lw=(-80, 0, 0), feet=stand(0.6), **STAFF), ease="out", label="gather", hold=0.1, tremble=0.8,
          sfx=["rasputin/quill"],
          fx=[FX("charge", anchor="hand_l", size=2.2, dur=0.5, color="main"),
              FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.5, color="main", motif="glyph"),
              FX("zone", anchor="feet", radius=30, dur=1.2, color="second")]),
        # 0.8 s: the letter turned outward and lifted: the handwriting flies off and coils round them
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(8, 0, 0), L=(-0.1, 0.8, -0.55, 0.9),
                 lw=(0, 0, 0), feet=stand(0.55), **STAFF), snap=0.12, mark="VFX_Prophecy", hit=True, tier="Light",
          sfx=["rasputin/prophecy_tick"],
          fx=[FX("burst", anchor="hand_l", size=3.0, count=30, dur=0.9, color="main", motif="glyph"),
              FX("ring", anchor="feet", radius=30, width=1.6, dur=0.8, color="main"),
              FX("flash", intensity=0.25, dur=0.12, color="main")]),
        # raised overhead in a slow half turn: the script spirals off to every Grudge target
        K(0.36, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(10, 0, 0), L=(-0.1, 1, -0.1, 0.95),
                  R=(0.5, -0.3, -0.35, 0.7), aim=(0.15, 1, -0.05), one_hand=True, feet=tiptoe(0.5)),
          spin=360, ease="inout",
          fx=[FX("cyclone", anchor="root", radius=14, height=16, dur=0.8, color="main"),
              FX("burst", anchor="root", size=3.6, count=34, dur=1.0, color="main", motif="glyph")]),
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(4, 0, 0), L=(-0.15, 0.85, -0.3, 0.9),
                  R=(0.45, -0.35, -0.4, 0.65), aim=(0.12, 1, -0.06), one_hand=True, feet=stand(0.62)),
          ease="inout"),
        Cut("Sealed in Ice", window=0.8,
            strike=strike("circle", knock="back", power=8, radius=30),
            notes="Slam the staff down as the seal: every Prophesied target within 30 studs takes a ring of ice "
                  "spikes now (tier 3) and the prophecy ends."),
        # THE SEAL: the staff butt slammed into the ground, the letter flung high
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.3, -0.5, -0.45, 0.62),
                 aim=(0.1, 1, -0.15), one_hand=True, L=(-0.5, 0.85, 0.0, 0.95), feet=wide(1.1)),
          snap=0.2, tier="Heavy", payoff=True, hit=True, mark=["VFX_Seal"], label="release",
          sfx=["rasputin/seal_stamp", "rasputin/prophecy_shatter"],
          fx=[FX("ring", anchor="feet", radius=30, width=3.0, count=2, dur=0.9, color="main"),
              FX("burst", anchor="root", size=5.0, count=44, dur=1.0, color="main", motif="glyph"),
              FX("spikes", pattern="ring", length=30, count=10, height=10, dur=1.2, color="second"),
              FX("flash", intensity=0.45, dur=0.15, color="core"),
              FX("shake", intensity=0.7, dur=0.35)]),
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.3, -0.5, -0.45, 0.62),
                  aim=(0.1, 1, -0.15), one_hand=True, L=(-0.45, 0.75, 0.0, 0.9), feet=wide(1.1)), hold=0.12),
        Tail("The letter folded back to his chest, head bowed, while the writing ticks down."),
        # the letter folded back to his chest, head bowed; the writing ticks down on them
        K(0.34, S(lt=(-6, 0, 0), lt_p=(0, -0.35, 0), ut=(-6, 0, 0), head=(-18, 0, 0), L=(0.15, 0.15, -0.45, 0.4),
                  feet=stand(0.6), **STAFF), ease="inout", hold=0.5,
          fx=[FX("zone", anchor="feet", radius=30, dur=2.4, color="main"),
              FX("burst", anchor="root", size=3.0, count=22, dur=1.8, color="main", motif="glyph")]),
    ], notes="Draws and reads the letter, turns it outward (the prophecy coils at 0.8 s), raises it in a slow turn "
             "(stage 1, 1.3 s); recast: Sealed in Ice, the staff slammed down as the seal; tail: the letter folded."),
    strike=strike("circle", knock="none", power=0, at="VFX_Prophecy", radius=30, damage=False),
    release_strike=strike("circle", knock="back", power=15, radius=20),
    hold_fx=[FX("zone", anchor="feet", radius=20, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="glyph")],
)

# =========================================================================================== F: The Raised Hand
# Committed under super armour (area attacks on the ice still hit him: the design's counter). The stamp lands at
# 1.2 s (the design's windup); 4 s under the ice (1.2-5.2 s) with three strikes from below; then the frozen hand
# rises and he makes the sign of the cross: each 70-stud line glows as he draws it and bursts 0.6 s later.
# Tail: the hand held raised while the frost falls, then his guard.
F = Move(
    tap=Clip([
        # the staff lifted high in both hands
        K(0.5, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.15, 0.95, -0.25, 0.92),
                 aim=(0.05, 1, 0.1), feet=stand(0.7)), ease="inout", hold=0.5, tremble=1.6,
          mark="SuperArmorStart", sfx=["rasputin/staff_stamp"],
          fx=[FX("darken", intensity=0.6, dur=8.5),
              FX("charge", anchor="root", size=4.0, dur=1.0, color="main"),
              FX("cracks", anchor="feet", radius=45, dur=1.4, color="second"),
              FX("lift", anchor="feet", radius=45, count=34, dur=1.2, color="main")]),
        # STAMPED at 1.2 s: the ground within 45 studs turns to black river ice
        K(0.13, S(lt=(-20, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.15, -0.4, -0.6, 0.6),
                  aim=(0.05, 1, -0.12), feet=wide(1.1)), ease="in", snap=0.15, hitstop=0.12, hold=0.1, tremble=1.2,
          mark="VFX_Stamp",
          fx=[FX("cracks", anchor="feet", radius=45, dur=2.4, color="main"),
              FX("ring", anchor="feet", radius=45, width=4.0, count=2, dur=1.0, color="main"),
              FX("field", anchor="feet", radius=45, dur=5.5, color="dark"),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=0.9, dur=0.5)]),
        # he dives under the ice
        K(0.2, S(lt=(-65, 0, 0), lt_p=(0, 0.9, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(0.15, 0.0, -1, 1),
                 aim=(0.05, -0.2, -1), one_hand=True, L=(-0.15, 0.0, -1, 1), legs=DIVE_AIR, air=True),
          ease="out", mark="VFX_Under", sfx=["rasputin/under_ice"],
          fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=0.7, color="dark", motif="drop"),
              FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=0, color="second")]),
        K(0.16, S(lt=(-40, 0, 0), lt_p=(0, 0.5, 0), ut=(-10, 0, 0), R=(0.6, -0.2, -0.7, 0.95), aim=(0.6, -0.3, -0.7),
                  one_hand=True, L=(-0.6, -0.2, -0.7, 0.95), feet=air(0.6, 0.5), air=True), ease="in"),
        # gliding beneath, low, arms sweeping the water
        K(0.2, S(lt=(-36, 20, 0), lt_p=(0, -0.85, 0), ut=(-12, 12, 0), head=(16, 0, 0), R=(0.8, -0.35, -0.4, 0.95),
                 aim=(0.7, -0.4, -0.5), one_hand=True, L=(-0.8, -0.35, -0.4, 0.95), lw=(0, 0, 40),
                 feet=wide(1.05)), ease="inout", hold=0.2, tremble=0.6,
          fx=[FX("burst", anchor="feet", size=2.0, count=14, dur=0.6, color="dark", motif="drop")]),
        # strike one: the staff driven up through the ice, to the right
        K(0.1, S(lt=(-4, -30, 0), lt_p=(0, -0.45, 0), ut=(4, -20, 0), head=(-6, 0, 0), R=(0.3, 0.75, -0.6, 0.95),
                 aim=(0.25, 0.85, -0.45), feet=wide(1.05)), snap=0.2, hitstop=0.1, hit=True, hold=0.12,
          fx=[FX("spikes", pattern="ring", length=20, count=8, height=10, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=12, size=2.6, count=20, dur=0.6, color="second", motif="shard"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # glides on under the ice, turning
        K(0.4, S(lt=(-36, -20, 0), lt_p=(0, -0.85, 0), ut=(-12, -12, 0), head=(16, 0, 0), R=(0.8, -0.35, -0.4, 0.95),
                 aim=(0.7, -0.4, -0.5), one_hand=True, L=(-0.8, -0.35, -0.4, 0.95), lw=(0, 0, 40),
                 feet=wide(1.05)), spin=360, ease="inout",
          fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=3, color="second")]),
        K(0.3, S(lt=(-40, -10, 0), lt_p=(0, -0.9, 0), ut=(-12, -6, 0), head=(16, 0, 0), R=(0.7, -0.4, -0.5, 0.95),
                 aim=(0.6, -0.4, -0.6), one_hand=True, L=(-0.8, -0.3, -0.4, 0.95), lw=(0, 0, 40),
                 feet=wide(1.05)), ease="inout", hold=0.2, tremble=0.6),
        # strike two: up through the ice to the left
        K(0.1, S(lt=(-4, 30, 0), lt_p=(0, -0.45, 0), ut=(4, 20, 0), head=(-6, 0, 0), R=(-0.1, 0.8, -0.6, 0.95),
                 aim=(-0.25, 0.85, -0.45), feet=wide(1.05)), snap=0.2, hitstop=0.1, hit=True, hold=0.12,
          fx=[FX("spikes", pattern="ring", length=20, count=8, height=10, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=12, size=2.6, count=20, dur=0.6, color="second", motif="shard"),
              FX("shake", intensity=0.4, dur=0.2)]),
        K(0.34, S(lt=(-46, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.25, -0.35, -0.7, 0.8),
                  aim=(-0.7, -0.25, -0.65), feet=squat(1.0)), ease="inout", hold=0.3, tremble=0.6,
          fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=3, color="second")]),
        # strike three: straight up, the whole body behind it
        K(0.12, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.1, 1, -0.15, 0.95),
                  aim=(0, 1, -0.1), feet=stand(0.8)), snap=0.12, hitstop=0.14, hit=True, hold=0.1,
          fx=[FX("pillar", anchor="feet", radius=8, height=70, dur=1.0, color="main"),
              FX("burst", anchor="root", size=4.0, count=34, dur=0.8, color="second", motif="shard"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # he sinks to one knee, head bowed, hand at his chest (the ice is about to give him back)
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(-20, 0, 0), L=(0.1, 0.0, -0.4, 0.42),
                 feet=kneel("R"), **STAFF_K), ease="inout", hold=0.1,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.0, color="main", motif="snow")]),
        # 5.2 s: THE FROZEN HAND RISES
        K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -0.95, 0), ut=(0, 0, 0), head=(10, 0, 0), L=(-0.05, 1, 0.02, 0.95),
                 lw=(0, 0, 0), feet=kneel("R"), **STAFF_K), ease="inout", hold=0.15, tremble=1.2,
          fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=0, size=70, strike=1.4, dur=4.2,
                 color="main", color2="second"),
              FX("rays", anchor="feet", radius=45, count=8, height=160, dur=2.0, color="main"),
              FX("burst", anchor="hand_l", size=2.0, count=16, dur=1.0, color="main", motif="snow")]),
        # he stands with it raised
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(10, 0, 0), L=(-0.05, 1, 0.02, 0.95),
                 feet=stand(0.7), **STAFF), ease="inout"),
        # the sign of the cross: DOWN - the first 70-stud line glows, and bursts 0.6 s later
        K(0.14, S(lt=(-24, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 0, 0), head=(8, 0, 0), L=(-0.05, -0.45, -0.9, 0.95),
                  lw=(-60, 0, 0), feet=lunge("L", 1.2), **STAFF), snap=0.2, hit=(0.6, 0.75), tier="Heavy",
          mark="VFX_Cross1", sfx=["rasputin/cross_glow"],
          fx=[FX("slash", anchor="root", radius=35, arc=180, tilt=88, spin=-1, width=3.0, dur=0.6, color="second",
                 particles=True),
              FX("spikes", pattern="line", length=63, count=10, height=12, dur=1.2, color="second", delay=0.6),
              FX("flash", intensity=0.4, dur=0.15, color="second", delay=0.6),
              FX("shake", intensity=0.8, dur=0.35, delay=0.6)]),
        # to the right shoulder...
        K(0.16, S(lt=(-6, -24, 0), lt_p=(0, -0.45, 0), ut=(-2, -16, 0), head=(4, 0, 0), L=(0.7, 0.35, -0.6, 0.95),
                  feet=lunge("L", 1.0), **STAFF), ease="inout"),
        # ...and ACROSS to the left: the second line, the cross complete; it bursts 0.6 s later
        K(0.12, S(lt=(-10, 30, 0), lt_p=(0, -0.6, 0), ut=(-4, 20, 0), head=(6, 0, 0), L=(-0.95, 0.3, -0.25, 0.95),
                  lw=(0, 0, -40), feet=lunge("L", 1.2), **STAFF), snap=0.2, hit=(0.6, 0.8), tier="Ultimate",
          mark=["VFX_Cross2", "SuperArmorEnd@+0.8"], sfx=["rasputin/cross_glow"],
          fx=[FX("slash", anchor="root", radius=35, arc=200, tilt=0, spin=1, width=3.0, dur=0.6, color="second",
                 particles=True),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="second", delay=0.6),
              FX("burst", anchor="root", size=7.0, count=50, dur=1.2, color="main", motif="shard", delay=0.6),
              FX("flash", intensity=0.7, dur=0.25, color="core", delay=0.6),
              FX("shake", intensity=1.1, dur=0.6, delay=0.6)]),
        # holding the stroke while both arms of the cross glow, then burst
        K(0.3, S(lt=(-6, 26, 0), lt_p=(0, -0.5, 0), ut=(-2, 16, 0), head=(6, 0, 0), L=(-0.9, 0.35, -0.3, 0.92),
                 lw=(0, 0, -40), feet=lunge("L", 1.15), **STAFF), ease="inout", hold=0.5, tremble=1.0),
        Tail("The frozen hand raised again and held while the frost falls, then his guard."),
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(12, 0, 0), L=(-0.05, 1, 0.02, 0.95),
                  feet=stand(0.7), **STAFF), ease="inout", hold=0.4, tremble=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.8, color="main", motif="snow"),
              FX("zone", anchor="feet", radius=45, dur=2.4, color="main")]),
        K(0.4, GUARD, ease="inout", hold=0.2),
    ], notes="Staff raised and stamped (1.2 s), 4 s under the ice with three strikes from below, the frozen hand rises, "
             "the sign of the cross (down, then right to left; each line bursts 0.6 s after it glows); tail: the hand "
             "held up."),
    strike=strike("circle", knock="up", power=12, radius=70),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # he goes rigid...
    K(0.3, plank(0), ease="inout", hold=0.2,
      fx=[FX("darken", intensity=0.5, dur=9.0), FX("aura", anchor="root", size=1.4, dur=1.0, color="dark")]),
    # ...and topples backward like a plank into the snow
    K(0.26, plank(45), ease="in"),
    K(0.16, plank(90, 30), ease="in", hitstop=0.1, hold=0.8, sfx=["rasputin/candle_snuff"],
      fx=[FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="main", motif="snow"),
          FX("shake", intensity=0.4, dur=0.25)]),
    # the eyes open
    K(0.05, plank(90), ease="const", hold=0.45, sfx=["rasputin/eyes_hiss"],
      fx=[FX("burst", anchor="head", size=1.4, count=12, dur=0.5, color="accent", motif="spark")]),
    # he rises stiff as a board, pivoting on his heels, in jerks
    K(0.3, plank(68), ease="const", hold=0.25,
      fx=[FX("burst", anchor="root", size=2.0, count=12, dur=0.6, color="dark", motif="drop")]),
    K(0.3, plank(44), ease="const", hold=0.25,
      fx=[FX("burst", anchor="root", size=2.0, count=12, dur=0.6, color="dark", motif="drop")]),
    K(0.3, plank(20), ease="const", hold=0.2,
      fx=[FX("burst", anchor="root", size=2.0, count=12, dur=0.6, color="dark", motif="drop")]),
    K(0.3, plank(0), ease="const", hold=0.3,
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.4, color="main")]),
    # a full-body shudder throws off the meltwater
    K(0.16, dict(plank(0), lt=(0, 0, 6), ut=(0, 0, -10), head=(0, 0, 14), R=(0.6, -0.6, -0.3, 0.9),
                 L=(-0.6, -0.6, -0.3, 0.9), aim=(0.4, -0.2, -0.9)), ease="out",
      fx=[FX("burst", anchor="root", size=3.6, count=30, dur=0.8, color="dark", motif="drop")]),
    K(0.16, dict(plank(0), lt=(0, 0, -6), ut=(0, 0, 10), head=(0, 0, -14), R=(0.6, -0.6, -0.3, 0.9),
                 L=(-0.6, -0.6, -0.3, 0.9), aim=(0.4, -0.2, -0.9)), ease="out",
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.2, color="main", motif="snow")]),
    # the left hand rises over his head, palm up
    K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(8, 0, 0), head=(12, 0, 0), L=(-0.15, 1, -0.05, 1),
             feet=stand(0.6), **STAFF), ease="inout", hold=0.2, tremble=1.2,
      fx=[FX("charge", anchor="hand_l", size=3.0, dur=0.7, color="accent"),
          FX("rays", anchor="feet", radius=30, count=7, height=160, dur=2.0, color="second")]),
    # THE FOURTH CANDLE LIGHTS over his head (the change)
    K(0.14, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(16, 0, 0), L=(-0.1, 1, 0.0, 1),
              feet=tiptoe(0.55), **STAFF), snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
      sfx=["rasputin/candle_flare"],
      fx=[FX("flash", intensity=0.85, dur=0.3, color="accent"),
          FX("hero", shape="emblem", species="halo", anchor="head", dist=0, size=14, strike=0.0, dur=4.5,
             color="dark", color2="accent"),
          FX("pillar", anchor="feet", radius=7, height=140, dur=1.0, color="second"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="main", motif="snow"),
          FX("shake", intensity=0.9, dur=0.6)]),
    # meltwater that never stops; a crooked blessing, head tilted
    K(0.5, S(lt=(-4, 6, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-6, 0, -16), L=(-0.1, 0.35, -0.7, 0.55),
             lw=(-20, 0, 0), feet=stand(0.65), **STAFF), ease="inout", hold=0.5,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="second"),
          FX("burst", anchor="root", size=3.0, count=22, dur=1.8, color="dark", motif="drop")]),
    K(0.5, GUARD, ease="inout", hold=0.5),
], notes="Goes rigid, topples back like a plank, lies dead, eyes open, rises stiff on his heels in jerks, shudders off "
         "meltwater; the fourth candle lights over his raised hand (the change).")


# =========================================================================================== v5 extras
# The signature save (outcome): struck down, sealed in black river ice for 0.6 s (invulnerable), the ice bursts and
# he rises pointing two fingers at the one who "killed" him: that enemy now carries a Grudge.
DEATH_SAVE = Extra("DeathSave", Clip([
    # the fatal blow: jerked back, arms flung
    K(0.08, S(lt=(18, -14, 0), lt_p=(0, -0.3, 0), ut=(14, -10, 0), head=(16, 0, 0), L=(-0.6, 0.35, 0.3, 0.8),
              feet=lunge("R", 1.0), **STAFF), snap=0.15),
    # he crumples to one knee, the staff holding him up
    K(0.16, S(lt=(-24, 0, 6), lt_p=(0, -1.0, 0), ut=(-18, 0, 8), head=(-26, 0, 14), L=(-0.2, -0.85, -0.3, 0.9),
              feet=kneel("L"), **STAFF_K), ease="in"),
    # SEALED: black river ice closes over him (0.6 s, invulnerable), rigid
    K(0.06, S(lt=(-22, 0, 6), lt_p=(0, -1.0, 0), ut=(-16, 0, 8), head=(-24, 0, 14), L=(-0.2, -0.85, -0.3, 0.9),
              feet=kneel("L"), **STAFF_K), ease="const", hold=0.6, tremble=0.5, mark="IFrameStart",
      sfx=["rasputin/death_save", "rasputin/candle_snuff"],
      fx=[FX("shield", anchor="root", radius=5, dur=0.6, color="dark"),
          FX("burst", anchor="root", size=2.4, count=20, dur=0.6, color="dark", motif="shard"),
          FX("ring", anchor="feet", radius=7, width=1.2, dur=0.6, color="second")]),
    # THE ICE BURSTS: he throws his head back, eyes open
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.7, 0), ut=(14, 0, 0), head=(18, 0, 0), L=(-0.75, 0.35, 0.05, 0.9),
             lw=(0, 0, -30), feet=kneel("L"), **STAFF_K), snap=0.2, mark="IFrameEnd", sfx=["rasputin/ice_break"],
      fx=[FX("burst", anchor="root", size=4.0, count=36, dur=0.8, color="second", motif="shard"),
          FX("ring", anchor="feet", radius=12, width=2.0, dur=0.6, color="main"),
          FX("flash", intensity=0.3, dur=0.12, color="accent"),
          FX("shake", intensity=0.5, dur=0.25)]),
    # up, two fingers pointed at the killer: the Grudge is laid
    K(0.24, S(lt=(-8, -10, 0), lt_p=(0, -0.45, 0), ut=(-4, -8, 0), head=(6, -6, 0), L=(0.15, 0.25, -1, 0.95),
              lw=(-30, 0, 0), feet=lunge("R", 1.1), **STAFF), ease="inout", hold=0.3, tremble=1.0,
      sfx=["rasputin/grudge"],
      fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.6, color="accent", motif="spark"),
          FX("tether", anchor="hand_l", dist=18, width=0.7, dur=0.6, color="dark")]),
    K(0.3, GUARD, ease="inout", hold=0.1),
], notes="The save: struck down to one knee, sealed in black river ice for 0.6 s (invulnerable), the ice bursts and "
         "he rises pointing two fingers at his killer (a Grudge)."), role="outcome")

# Passive, the telegram (upper body, over walking): two fingers to his temple, then the hand flung out toward the
# fallen ally; a paper telegram flutters off in gold.
TELEGRAM = Extra("Telegram", Clip([
    K(0.18, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 10, 0), head=(-12, 10, 0), L=(0.25, 0.55, -0.35, 0.4),
              lw=(-20, 0, 0), feet=stand(0.62), **STAFF), ease="inout", hold=0.25, tremble=0.8,
      sfx=["rasputin/telegraph_key"],
      fx=[FX("charge", anchor="hand_l", size=1.2, dur=0.4, color="accent")]),
    K(0.1, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 24, 0), head=(0, 14, 0), L=(-0.85, 0.35, -0.35, 0.95),
             lw=(-40, 0, 0), feet=stand(0.62), **STAFF), snap=0.15, mark="VFX_Telegram",
      fx=[FX("burst", anchor="hand_l", size=1.4, count=10, dur=0.9, color="accent", motif="card"),
          FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.6, color="main", motif="spark")]),
    K(0.22, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(0, 16, 0), head=(0, 10, 0), L=(-0.7, 0.2, -0.45, 0.9),
              lw=(-20, 0, 0), feet=stand(0.62), **STAFF), ease="inout", hold=0.15),
], mask="upper", notes="Passive (upper body): two fingers to his temple, then the hand flung out toward the ally: the "
                       "telegram flies (heal 15% over 3 s, damage-over-time ended)."), role="passive")

KIT = settle_floor(Kit("Rasputin", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
                       extras=[DEATH_SAVE, TELEGRAM]))
