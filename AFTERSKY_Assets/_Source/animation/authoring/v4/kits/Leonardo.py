"""Leonardo (Historical Form, ink; bare hands - the quill in the right, the notebook or the inkpot in the left):
the man who drew the future.

  M1   ink quill: a great diagonal stroke from high left to low right onto one knee, a pirouette that draws a full
       ink circle round him, a stroke rising from the floor to the sky (pops them up), then the inkpot flicked from
       his shoulder in a sepia splash (6-stud knockback).
  Z    Thirty-Three Barrels: three strokes in the air draw the triangle frame and the barrels ink themselves; he
       raises the quill like a conductor's baton, brings it down - FIRE (a 40-stud fan) - leans back from the smoke,
       then a hand on his chin, admiring. Hold: all 33 at once.
  X    Carro Armato: crouched, he spins tracing a blueprint ring on the floor with the quill, rises with his hands
       meeting over his head as the cone shell folds up, then punches both arms out twice, turning, as the cannons
       puff in a ring; the shell opens like petals and he ticks it off in the air.
  C    Ornithopter: he draws wings along his arms, they snap open, one beat down into a crouch, LEAP; he glides and
       banks both ways, folds his hands over his head into the pyramid parachute, drifts down and lands in a
       blueprint crater, then brushes the ink off his sleeve.
  V    Balestra Gigante: one great arc over his head draws the bow, two hands thrust out the stock, three turns of
       the windlass crank at his hip, then he yanks the trigger lever - TWANG (80-stud bolt) - rocks back and shades
       his eyes to watch it fly.
  F    Lion of Lilies: the notebook presented, a page flung up, the lion sketched in strokes (a pirouette for the
       mane), arms raised as the plates assemble (the change); he roars, swipes twice with the paws, crosses his
       arms on his chest and flings them open like cathedral doors: lilies pour out in a 45-stud cone.
  Awaken  The Vitruvian Man: he draws a circle round himself, stands in the square (arms level, feet together), then
       steps into the circle (arms raised, legs apart) - the change; the two poses strobe as four arms sketch at
       once; a slow turn in the circle; the notebook closed, head bowed.
"""
from powers_v4_lib import *  # noqa: F401,F403
from core_lib import fk, strip, lowest, FLOOR

# ---- floor-band settle (library quirk, see the report) ---------------------------------------------------------------
_CTX = Ctx("Historical", "none")


def settle_floor(kit):
    """solve() accepts a pose up to 0.06 under the floor, but the floor pass re-splits key pairs deeper than 0.05 with
    IK in-betweens solved from a stale seed (arm flips). Lift such grounded poses clear of that band."""
    clips = list(kit.M1) + [m.tap for m in kit.moves.values()] + [kit.Awaken]
    clips += [m.release for m in kit.moves.values() if isinstance(m.release, Clip)]
    for c in clips:
        for b in c.beats:
            sp = b.spec
            if sp.get("legs") or sp.get("air") or b.spin or b.flip:
                continue
            P, air = solve(sp, _CTX)
            pen = FLOOR - lowest(fk(strip(P)))[0]
            if not air and 0.03 < pen <= 0.065:
                lp = tuple(P["LowerTorso"].get("p", sp.get("lt_p", (0, 0, 0))))
                b.spec = dict(sp, lt_p=(lp[0], lp[1] + pen - 0.015, lp[2]))
    return kit


# ---- recurring stances ----------------------------------------------------------------------------------------------
NB = dict(L=(-0.1, 0.0, -0.55, 0.5), lw=(0, 0, -70))                 # the notebook held open in the left hand
# his guard: the quill poised over the page, about to write
GUARD = S(lt=(-4, -8, 0), lt_p=(0, -0.3, 0), ut=(-6, -4, 0), head=(-10, 0, 0), R=(0.25, 0.3, -0.65, 0.6),
          rw=(-40, 0, 0), feet=lunge("L", 0.7), **NB)
STRAIGHT_LEGS = {"RightUpperLeg": (2, 0, 3), "RightLowerLeg": (-4, 0, 0), "LeftUpperLeg": (2, 0, -3),
                 "LeftLowerLeg": (-4, 0, 0)}

# =========================================================================================== M1: Ink quill
M1 = [
    # 1. a great diagonal stroke from high on his left down to low on his right, dropping onto one knee
    Clip([
        K(0.13, S(lt=(6, 30, 0), lt_p=(0, -0.3, 0), ut=(6, 18, 0), head=(-4, 0, 0), R=(-0.55, 0.7, -0.5, 1),
                  rw=(0, 0, 40), feet=stand(0.7), **NB)),
        K(0.1, S(lt=(-20, -30, -10), lt_p=(0, -0.95, 0), ut=(-8, -18, 0), head=(6, 0, 0), R=(0.85, -0.45, -0.4, 1),
                 rw=(0, 0, -40), feet=kneel("R"), **NB),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=-40, spin=-1, width=1.0, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=1.2, count=10, dur=0.4, color="main", motif="ink")]),
        K(0.16, S(lt=(-16, -26, -8), lt_p=(0, -0.92, 0), ut=(-6, -16, 0), R=(0.8, -0.5, -0.4, 0.95), rw=(0, 0, -30),
                  feet=kneel("R"), **NB), hold=0.08),
    ], notes="A great diagonal quill stroke from high left to low right, dropping onto one knee."),
    # 2. a pirouette with the quill held out: a full circle of ink round him
    Clip([
        K(0.12, S(lt=(-6, 30, 0), lt_p=(0, -0.5, 0), ut=(-2, 16, 0), R=(0.9, 0.2, -0.3, 1), rw=(0, 0, -30),
                  L=(-0.55, 0.25, -0.45, 0.75), feet=stand(0.7))),
        K(0.26, S(lt=(-8, -10, 0), lt_p=(0, -0.55, 0), ut=(-4, -6, 0), R=(0.95, 0.25, -0.2, 1), rw=(0, 0, -30),
                  L=(-0.6, 0.3, -0.4, 0.8), feet=stand(0.75)), spin=-360, ease="linear", hit=(-0.14, 0.04),
          fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=10, spin=-1, width=1.1, dur=0.3, color="main",
                 particles=True, delay=-0.2),
              FX("burst", anchor="root", size=1.6, count=14, dur=0.4, color="main", motif="ink")]),
        K(0.08, S(lt=(-16, 6, 0), lt_p=(0, -0.6, 0), ut=(-6, 4, 0), R=(0.2, 0.15, -1, 1), rw=(-30, 0, 0),
                  L=(-0.6, 0.2, -0.3, 0.8), feet=lunge("L", 1.2)), snap=0.15, hitstop=0.06,
          mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="front", dist=7, size=1.4, count=10, dur=0.4, color="accent", motif="spark")]),
        K(0.14, S(lt=(-12, 6, 0), lt_p=(0, -0.55, 0), ut=(-4, 4, 0), R=(0.2, 0.1, -0.95, 0.95), rw=(-20, 0, 0),
                  L=(-0.6, 0.2, -0.3, 0.75), feet=lunge("L", 1.15)), hold=0.08),
    ], notes="A pirouette with the quill held out, drawing a full circle of ink round him."),
    # 3. a stroke rising from the floor to the sky (pops them up)
    Clip([
        K(0.13, S(lt=(-26, 10, 0), lt_p=(0, -0.8, 0), ut=(-10, 6, 0), head=(6, 0, 0), R=(0.1, -0.75, -0.65, 1),
                  rw=(40, 0, 0), feet=lunge("R", 1.2), **NB), tremble=1.0),
        K(0.09, S(lt=(12, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.1, 1, -0.3, 1),
                  rw=(-40, 0, 0), L=(-0.5, -0.3, -0.5, 0.7), feet=stand(0.6)),
          snap=0.22, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=88, spin=1, width=1.0, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.6, count=14, dur=0.45, color="main", motif="ink")]),
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), R=(0.1, 0.95, -0.35, 0.95), rw=(-30, 0, 0),
                  L=(-0.5, -0.3, -0.5, 0.7), feet=stand(0.6)), hold=0.08),
    ], notes="A quill stroke rising from the floor to the sky that pops them up."),
    # 4. the inkpot cocked at his right shoulder and flicked out: a sepia splash (6 studs)
    Clip([
        K(0.15, S(lt=(4, -26, 0), lt_p=(0, -0.5, 0), ut=(4, -18, 0), head=(-4, 10, 0), L=(0.5, 0.35, -0.35, 0.55),
                  lw=(60, 0, 0), R=(0.5, 0.1, -0.5, 0.6), feet=lunge("L", 1.0)), hold=0.06, tremble=1.0),
        K(0.09, S(lt=(-20, 24, 0), lt_p=(0, -0.7, 0), ut=(-8, 16, 0), head=(6, 0, 0), L=(-0.45, 0.05, -0.9, 1),
                  lw=(-80, 0, 0), R=(0.6, 0.2, -0.3, 0.7), feet=lunge("L", 1.45)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("cone", anchor="front", length=14, angle=60, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=6, size=3.0, count=30, dur=0.7, color="main", motif="ink"),
              FX("ring", anchor="front", dist=5, radius=7, width=1.4, dur=0.5, air=True, color="second"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(-14, 22, 0), lt_p=(0, -0.65, 0), ut=(-6, 14, 0), L=(-0.45, 0.05, -0.85, 0.95), lw=(-60, 0, 0),
                 R=(0.55, 0.15, -0.3, 0.7), feet=lunge("L", 1.4)), hold=0.22),
    ], notes="The inkpot cocked at his right shoulder and flicked out in a sepia splash; 6 studs."),
]

# =========================================================================================== Z: Thirty-Three Barrels
Z = Move(
    tap=Clip([
        # three strokes in the air: the triangle frame...
        K(0.2, S(lt=(-6, 20, 0), lt_p=(0, -0.5, 0), ut=(-4, 12, 0), head=(-4, 0, 0), R=(-0.5, -0.3, -0.6, 0.9),
                 feet=wide(0.9), **NB), ease="out"),
        K(0.14, S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-4, -12, 0), head=(-4, 0, 0), R=(0.7, -0.3, -0.6, 0.95),
                  rw=(0, 0, -30), feet=wide(0.9), **NB), ease="inout",
          fx=[FX("burst", anchor="front", dist=6, size=1.4, count=10, dur=0.6, color="main", motif="ink")]),
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.0, 0.6, -0.8, 1),
                  feet=wide(0.9), **NB), ease="inout"),
        K(0.14, S(lt=(-6, 20, 0), lt_p=(0, -0.5, 0), ut=(-4, 12, 0), R=(-0.5, -0.3, -0.6, 0.9), rw=(0, 0, 30),
                  feet=wide(0.9), **NB), ease="inout",
          fx=[FX("summon", anchor="front", dist=6, count=3, size=4, dur=2.2, color="second"),
              FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=0.8, color="main", motif="ink")]),
        # ...then the quill raised like a conductor's baton, the left hand up too
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.3, 0.95, -0.2, 0.95),
                  rw=(30, 0, 0), L=(-0.6, 0.5, -0.4, 0.8), lw=(0, 0, 30), feet=tiptoe(0.55)), ease="out",
          label="gather", hold=0.3, tremble=1.0,
          fx=[FX("charge", anchor="front", dist=6, size=3.0, dur=0.6, color="main")]),
        # FIRE: the downbeat - a rank of eleven barrels in a 40-stud fan
        K(0.08, S(lt=(-24, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.2, -0.3, -0.9, 1),
                  rw=(-40, 0, 0), L=(-0.5, -0.2, -0.7, 0.9), feet=lunge("L", 1.3)),
          snap=0.2, hitstop=0.1, hit=True, mark="Release", label="release",
          fx=[FX("cone", anchor="front", length=40, angle=60, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=10, size=4.0, count=40, dur=1.0, color="second", motif="smoke"),
              FX("ring", anchor="front", dist=6, radius=12, width=2.0, dur=0.6, air=True, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he leans back from the smoke, an arm up across his face
        K(0.2, S(lt=(14, 10, 0), lt_p=(0, -0.45, 0), ut=(10, 6, 0), head=(-6, 20, 0), L=(0.35, 0.45, -0.45, 0.42),
                 lw=(0, 0, -40), R=(0.7, -0.2, -0.3, 0.8), feet=lunge("L", 1.1)), ease="out", hold=0.2,
          fx=[FX("burst", anchor="front", dist=14, size=4.0, count=30, dur=1.4, color="second", motif="smoke")]),
        # a hand on his chin, admiring the machine
        K(0.34, S(lt=(-2, 6, 0), lt_p=(0, -0.25, 0), ut=(-2, 4, 0), head=(4, 0, -10), R=(-0.05, 0.45, -0.45, 0.36),
                  rw=(-40, 0, 0), L=(0.25, -0.2, -0.45, 0.42), feet=stand(0.65)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=10, size=3.0, count=20, dur=1.6, color="main", motif="ink")]),
    ], notes="Three strokes draw the frame, the barrels ink themselves, the quill raised like a baton: FIRE."),
    strike=strike("cone", knock="none", power=4, reach=40, angle=60),
    hold_fx=[FX("charge", anchor="front", dist=6, size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_r", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="ink")],
)

# =========================================================================================== X: Carro Armato
X = Move(
    tap=Clip([
        # crouched, the quill to the floor...
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(0.6, -0.8, -0.25, 1),
                 rw=(30, 0, 0), L=(-0.6, -0.3, -0.4, 0.7), feet=stand(0.7)), ease="out"),
        # ...he spins, tracing the blueprint ring round himself
        K(0.5, S(lt=(-16, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(0.65, -0.8, -0.2, 1),
                 rw=(30, 0, 0), L=(-0.6, -0.3, -0.4, 0.7), feet=stand(0.7)), spin=360, ease="inout",
          fx=[FX("zone", anchor="feet", radius=14, dur=2.4, color="main"),
              FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="main", motif="ink", delay=-0.3)]),
        # rising, the hands meet over his head: the cone shell folds up around him
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(-0.25, 0.9, -0.3, 0.85),
                 L=(0.25, 0.9, -0.3, 0.85), feet=stand(0.6)), ease="out", label="gather", hold=0.25, tremble=1.2,
          fx=[FX("summon", anchor="root", dist=0, count=1, size=7, dur=2.4, color="second"),
              FX("shield", anchor="root", radius=7, dur=0.5, color="second")]),
        # FIRE: both arms punched out sideways, the cannons puff in a ring
        K(0.08, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(1, 0.0, -0.1, 1),
                  rw=(0, 0, -80), L=(-1, 0.0, -0.1, 1), lw=(0, 0, 80), feet=wide(1.05)),
          snap=0.2, hitstop=0.1, hit=True, label="release",
          fx=[FX("ring", anchor="feet", radius=14, width=2.4, dur=0.6, color="main"),
              FX("burst", anchor="root", size=3.6, count=34, dur=0.8, color="second", motif="smoke"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # turned an eighth, arms in...
        K(0.12, S(lt=(-4, 45, 0), lt_p=(0, -0.45, 0), ut=(0, 0, 0), R=(-0.2, 0.3, -0.5, 0.45),
                  L=(0.2, 0.3, -0.5, 0.45), feet=wide(1.0)), ease="out"),
        # ...and out again: the second volley
        K(0.08, S(lt=(-6, 45, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(1, 0.0, -0.1, 1),
                  rw=(0, 0, -80), L=(-1, 0.0, -0.1, 1), lw=(0, 0, 80), feet=wide(1.05)),
          snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="feet", radius=14, width=2.4, dur=0.6, color="main"),
              FX("burst", anchor="root", size=3.6, count=34, dur=0.8, color="second", motif="smoke"),
              FX("debris", anchor="feet", count=14, size=1.8, dur=1.0, color="main"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # the shell opens like petals
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.7, 0.7, -0.1, 1),
                 rw=(0, 0, -30), L=(-0.7, 0.7, -0.1, 1), lw=(0, 0, 30), feet=stand(0.7)), ease="inout", hold=0.2,
          fx=[FX("burst", anchor="root", size=3.0, count=22, dur=1.2, color="main", motif="ink")]),
        # and he ticks it off in the air: done
        K(0.16, S(lt=(-4, -6, 0), lt_p=(0, -0.3, 0), ut=(-4, -4, 0), R=(0.25, -0.05, -0.8, 0.9), rw=(-30, 0, 0),
                  feet=lunge("L", 0.7), **NB), ease="out"),
        K(0.12, S(lt=(-2, -10, 0), lt_p=(0, -0.3, 0), ut=(-2, -6, 0), R=(0.5, 0.45, -0.75, 0.95), rw=(-30, 0, 0),
                  feet=lunge("L", 0.7), **NB), ease="out", hold=0.45,
          fx=[FX("burst", anchor="hand_r", size=1.4, count=10, dur=1.0, color="accent", motif="spark")]),
    ], notes="Spins tracing a blueprint ring, the cone shell folds up over his joined hands, two volleys punched out."),
    strike=strike("circle", knock="up", power=6, radius=14),
    hold_fx=[FX("zone", anchor="feet", radius=14, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=7, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Ornithopter
C = Move(
    tap=Clip([
        # a wing drawn along his left arm...
        K(0.2, S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(0, 30, 0), L=(-0.95, 0.1, -0.2, 1),
                 R=(-0.4, 0.3, -0.4, 0.45), rw=(0, 0, 30), feet=stand(0.7)), ease="out"),
        K(0.2, S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(0, 30, 0), L=(-0.95, 0.1, -0.2, 1),
                 R=(-0.75, 0.1, -0.5, 0.92), rw=(0, 0, 30), feet=stand(0.7)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=1.6, count=12, dur=0.6, color="main", motif="feather")]),
        # ...both wings SNAP open
        K(0.12, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.95, 0.15, -0.15, 1),
                  L=(-0.95, 0.15, -0.15, 1), feet=stand(0.7)), snap=0.15,
          fx=[FX("burst", anchor="root", size=3.4, count=30, dur=0.8, color="main", motif="feather"),
              FX("ring", anchor="root", radius=8, width=1.4, dur=0.5, air=True, color="second")]),
        # one beat down into a crouch
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.9, -0.4, -0.1, 1),
                  L=(-0.9, -0.4, -0.1, 1), feet=squat(0.9)), ease="in", label="gather", hold=0.2, tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.5, color="main")]),
        # LEAP: the wings beat up and he is off the ground
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, 2.2, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.8, 0.6, 0.0, 1),
                  L=(-0.8, 0.6, 0.0, 1), legs=STRAIGHT_LEGS, air=True), ease="out", mark="VFX_Jump", label="release",
          fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=0.7, color="main", motif="dust"),
              FX("ring", anchor="feet", radius=10, width=2.0, dur=0.6, color="main"),
              FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=0, color="main")]),
        # gliding, banking one way...
        K(0.3, S(lt=(-60, 0, 16), lt_p=(0, 3.0, 0), ut=(-4, 0, 0), head=(30, 0, 0), R=(0.95, 0.1, 0.05, 1),
                 L=(-0.95, 0.1, 0.05, 1), legs=DIVE_AIR, air=True), ease="inout",
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="main", motif="feather")]),
        # ...and the other
        K(0.4, S(lt=(-60, 0, -16), lt_p=(0, 3.2, 0), ut=(-4, 0, 0), head=(30, 0, 0), R=(0.95, 0.15, 0.05, 1),
                 L=(-0.95, 0.15, 0.05, 1), legs=DIVE_AIR, air=True), ease="inout",
          fx=[FX("trail", anchor="root", dur=0.8, width=3.0, afterimages=3, color="main")]),
        # the wings fold into the pyramid parachute over his head
        K(0.24, S(lt=(0, 0, 0), lt_p=(0, 3.0, 0), ut=(2, 0, 0), head=(8, 0, 0), R=(-0.12, 1, 0.05, 0.95),
                  L=(0.12, 1, 0.05, 0.95), legs=STRAIGHT_LEGS, air=True), ease="inout",
          fx=[FX("burst", anchor="head", size=3.0, count=20, dur=0.8, color="core", motif="card")]),
        # drifting straight down, swaying
        K(0.5, S(lt=(0, 0, 6), lt_p=(0, 1.2, 0), ut=(2, 0, -6), head=(4, 0, 0), R=(-0.12, 1, 0.05, 0.95),
                 L=(0.12, 1, 0.05, 0.95), legs={"RightUpperLeg": (10, 0, 3), "RightLowerLeg": (-16, 0, 0),
                                                "LeftUpperLeg": (14, 0, -3), "LeftLowerLeg": (-22, 0, 0)},
                 air=True), ease="inout"),
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, 0.5, 0), ut=(0, 0, 0), R=(-0.12, 1, 0.05, 0.95), L=(0.12, 1, 0.05, 0.95),
                  feet=air(0.5, 0.4), air=True), ease="in"),
        # LANDS in a blueprint crater (knockdown 10)
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.8, -0.2, -0.4, 0.9),
                 L=(-0.8, -0.2, -0.4, 0.9), feet=squat(1.0)), ease="in", snap=0.15, hitstop=0.16, hit=True,
          mark=["VFX_Impact", "Land"],
          fx=[FX("ring", anchor="feet", radius=10, width=2.4, count=2, dur=0.6, color="main"),
              FX("zone", anchor="feet", radius=10, dur=2.0, color="main"),
              FX("burst", anchor="feet", size=3.0, count=26, dur=0.8, color="core", motif="dust"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # brushing the ink off his sleeve
        K(0.34, S(lt=(-4, 10, 0), lt_p=(0, -0.3, 0), ut=(-4, 6, 0), head=(-10, 16, 0), L=(-0.6, 0.0, -0.5, 0.8),
                  R=(-0.55, 0.15, -0.45, 0.7), rw=(-40, 0, 0), feet=stand(0.7)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="hand_l", size=1.6, count=12, dur=1.2, color="main", motif="feather")]),
    ], notes="Draws wings along his arms, they snap open, a beat down, LEAP, glides banking both ways, folds into the "
             "pyramid parachute, drifts down into a blueprint crater."),
    strike=strike("circle", knock="down", power=6, at="VFX_Impact", radius=10),
    motion=leap("VFX_Jump", "VFX_Impact", 30, 25),
    hold_fx=[FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="feather")],
)

# =========================================================================================== V: Balestra Gigante
V = Move(
    tap=Clip([
        # one great arc over his head draws the bow: from low left...
        K(0.24, S(lt=(-8, 30, 0), lt_p=(0, -0.55, 0), ut=(-4, 18, 0), head=(-4, 0, 0), R=(-0.7, -0.2, -0.6, 1),
                  rw=(0, 0, 40), feet=wide(1.0), **NB), ease="out"),
        # ...over the top...
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.0, 1, -0.3, 1),
                 feet=wide(0.9), **NB), ease="inout",
          fx=[FX("slash", anchor="root", radius=20, arc=180, tilt=86, spin=-1, width=2.0, dur=0.6, color="main",
                 particles=True)]),
        # ...down to the right
        K(0.24, S(lt=(-8, -30, 0), lt_p=(0, -0.55, 0), ut=(-4, -18, 0), head=(-4, 0, 0), R=(0.75, -0.2, -0.6, 1),
                  rw=(0, 0, -40), feet=wide(1.0), **NB), ease="inout",
          fx=[FX("burst", anchor="front", dist=10, size=2.4, count=18, dur=0.8, color="main", motif="ink")]),
        # both hands thrust out the stock
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), R=(0.1, 0.0, -1, 1), L=(-0.1, 0.0, -1, 1),
                  feet=lunge("L", 1.2)), snap=0.15,
          fx=[FX("beam", anchor="hands", length=40, width=3.5, dur=0.6, color="main"),
              FX("summon", anchor="front", dist=10, count=1, size=8, dur=2.4, color="second")]),
        # three turns of the windlass crank at his hip
        K(0.2, S(lt=(-10, -24, 0), lt_p=(0, -0.6, 0), ut=(-6, -14, 0), R=(0.5, -0.4, -0.5, 0.7),
                 L=(0.3, -0.3, -0.5, 0.65), feet=lunge("L", 1.1)), ease="inout"),
        K(0.2, S(lt=(-6, -24, 0), lt_p=(0, -0.55, 0), ut=(-4, -14, 0), R=(0.55, -0.1, -0.6, 0.75),
                 L=(0.35, 0.0, -0.6, 0.7), feet=lunge("L", 1.1)), ease="inout",
          fx=[FX("burst", anchor="hands", size=1.2, count=8, dur=0.4, color="accent", motif="spark")]),
        K(0.2, S(lt=(-12, -26, 0), lt_p=(0, -0.65, 0), ut=(-6, -16, 0), R=(0.5, -0.45, -0.4, 0.65),
                 L=(0.3, -0.35, -0.45, 0.6), feet=lunge("L", 1.15)), ease="inout", label="gather", hold=0.25,
          tremble=1.6, fx=[FX("charge", anchor="front", dist=10, size=3.0, dur=0.6, color="main")]),
        # TWANG: the trigger lever yanked - an ink bolt 80 studs, piercing
        K(0.08, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.4, -0.3, -0.2, 0.5),
                  L=(-0.3, 0.1, -0.8, 0.9), feet=lunge("L", 1.4)),
          snap=0.25, hitstop=0.2, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="front", dist=4, size=4.0, range=80, speed=225, trail=True, impact=True,
                 color="main"),
              FX("beam", anchor="hands", length=80, width=4.5, dur=0.6, color="main", impact=True),
              FX("ring", anchor="front", dist=6, radius=14, width=2.4, dur=0.6, air=True, color="second"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=1.0, dur=0.45)]),
        # rocked back by the kick
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, -0.5, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.5, 0.3, -0.4, 0.7),
                  L=(-0.5, 0.3, -0.4, 0.7), feet=lunge("L", 1.2)), ease="out"),
        # shading his eyes to watch it fly
        K(0.34, S(lt=(-6, -6, 0), lt_p=(0, -0.2, 0), ut=(-4, -4, 0), head=(4, 0, 0), R=(-0.1, 0.6, -0.5, 0.4),
                  rw=(-60, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=tiptoe(0.55)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="front", dist=80, size=4.0, count=30, dur=1.4, color="main", motif="ink")]),
    ], notes="One great arc draws the bow, the stock thrust out, three cranks of the windlass, TWANG; shades his eyes."),
    strike=strike("line", knock="back", power=10, at="Release", reach=80, width=6),
    hold_fx=[FX("charge", anchor="front", dist=10, size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=5, dur=0.4, loop=True, color="accent", motif="spark")],
)

# =========================================================================================== F: Lion of Lilies
F = Move(
    tap=Clip([
        # the notebook presented open in both hands; a blueprint circle spins out over 45 studs
        K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.15, 0.05, -0.6, 0.55),
                 rw=(0, 0, 70), L=(-0.15, 0.05, -0.6, 0.55), lw=(0, 0, -70), feet=stand(0.7)), ease="inout",
          hold=0.3,
          fx=[FX("darken", intensity=0.55, dur=8.5),
              FX("field", anchor="feet", radius=45, dur=5.0, color="main")]),
        # a page torn out and flung up
        K(0.14, S(lt=(8, -10, 0), lt_p=(0, -0.2, 0), ut=(10, -6, 0), head=(14, 0, 0), R=(0.4, 0.9, -0.2, 1),
                  rw=(-30, 0, 0), L=(-0.2, 0.0, -0.55, 0.5), lw=(0, 0, -70), feet=stand(0.7)), snap=0.15,
          fx=[FX("burst", anchor="hand_r", size=2.4, count=20, dur=0.8, color="core", motif="card")]),
        # the lion sketched in great strokes: a pirouette for the mane...
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), R=(0.9, 0.45, -0.2, 1), rw=(0, 0, -30),
                 L=(-0.5, -0.2, -0.4, 0.6), feet=stand(0.75)), spin=-360, ease="inout",
          fx=[FX("slash", anchor="root", radius=20, arc=360, tilt=20, spin=-1, width=2.0, dur=0.6, color="main",
                 particles=True, delay=-0.4),
              FX("lift", anchor="feet", radius=45, count=34, dur=1.6, color="main")]),
        # ...the back...
        K(0.16, S(lt=(-14, 20, 0), lt_p=(0, -0.55, 0), ut=(-6, 14, 0), R=(-0.6, 0.1, -0.75, 1), rw=(0, 0, 40),
                  L=(-0.5, -0.2, -0.4, 0.6), feet=wide(1.0)), ease="inout"),
        K(0.16, S(lt=(-14, -20, 0), lt_p=(0, -0.55, 0), ut=(-6, -14, 0), R=(0.9, 0.1, -0.4, 1), rw=(0, 0, -40),
                  L=(-0.5, -0.2, -0.4, 0.6), feet=wide(1.0)), ease="inout"),
        # ...the legs, stabbed in
        K(0.1, S(lt=(-28, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(6, 0, 0), R=(0.2, -0.6, -0.8, 1),
                 rw=(40, 0, 0), L=(-0.5, -0.2, -0.4, 0.6), feet=wide(1.1)), snap=0.15, hitstop=0.1, hold=0.15,
          fx=[FX("burst", anchor="front", dist=6, size=2.4, count=18, dur=0.6, color="main", motif="ink")]),
        # THE BUILD: arms raised as brass plates, gears and a copper mane assemble round him (the change)
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.6, 0.8, -0.1, 1),
                 rw=(0, 0, -30), L=(-0.6, 0.8, -0.1, 1), lw=(0, 0, 30), feet=tiptoe(0.55)), ease="inout", hold=0.2,
          tremble=1.4, mark=["ModelSwap", "VFX_Transform", "SuperArmorStart"],
          fx=[FX("hero", shape="beast", species="lion", anchor="feet", dist=0, size=28, strike=3.0, dur=5.5,
                 color="second", color2="main"),
              FX("pillar", anchor="feet", radius=10, height=100, dur=1.0, color="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="second", motif="glyph"),
              FX("ring", anchor="feet", radius=28, width=4.0, count=2, dur=0.9, color="main"),
              FX("flash", intensity=0.6, dur=0.25, color="core"),
              FX("shake", intensity=0.8, dur=0.5)]),
        # the ROAR: coiled back, claws up...
        K(0.24, S(lt=(16, 0, 0), lt_p=(0, -0.55, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.55, 0.6, -0.3, 0.8),
                  rw=(60, 0, 0), L=(-0.55, 0.6, -0.3, 0.8), lw=(60, 0, 0), feet=wide(1.0)), ease="out", hold=0.15,
          tremble=2.0),
        # ...and roared forward
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -0.65, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.5, 0.2, -0.8, 1),
                  rw=(60, 0, 0), L=(-0.5, 0.2, -0.8, 1), lw=(60, 0, 0), feet=wide(1.0)),
          snap=0.2, hitstop=0.2, hold=0.2, mark="VFX_Roar",
          fx=[FX("cone", anchor="front", length=20, angle=70, dur=0.6, color="second"),
              FX("ring", anchor="feet", radius=45, width=4.0, count=2, dur=1.0, color="main"),
              FX("shake", intensity=0.9, dur=0.5)]),
        # two paw swipes
        K(0.14, S(lt=(-10, 30, 0), lt_p=(0, -0.5, 0), ut=(-4, 18, 0), R=(0.7, 0.55, -0.45, 1), rw=(60, 0, 0),
                  L=(-0.5, 0.15, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.0)), ease="out"),
        K(0.09, S(lt=(-24, -30, 0), lt_p=(0, -0.65, 0), ut=(-10, -18, 0), head=(8, 0, 0), R=(-0.2, -0.25, -0.95, 1),
                  rw=(60, 0, 0), L=(-0.5, 0.15, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.0)),
          snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=15, arc=160, tilt=-40, spin=1, width=2.4, dur=0.3, color="second",
                 particles=True)]),
        K(0.14, S(lt=(-10, -30, 0), lt_p=(0, -0.5, 0), ut=(-4, -18, 0), L=(-0.7, 0.55, -0.45, 1), lw=(60, 0, 0),
                  R=(0.5, 0.15, -0.7, 0.85), rw=(60, 0, 0), feet=wide(1.0)), ease="out"),
        K(0.09, S(lt=(-24, 30, 0), lt_p=(0, -0.65, 0), ut=(-10, 18, 0), head=(8, 0, 0), L=(0.2, -0.25, -0.95, 1),
                  lw=(60, 0, 0), R=(0.5, 0.15, -0.7, 0.85), rw=(60, 0, 0), feet=wide(1.0)),
          snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=15, arc=160, tilt=40, spin=-1, width=2.4, dur=0.3, color="second",
                 particles=True)]),
        # arms crossed on the chest, gathering...
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.35, 0.15, -0.5, 0.45),
                 L=(0.35, 0.15, -0.5, 0.45), feet=lunge("L", 0.9)), ease="inout", hold=0.3, tremble=2.0,
          fx=[FX("charge", anchor="root", size=4.0, dur=0.6, color="core")]),
        # ...and flung open like cathedral doors: a storm of lilies in a 45-stud cone
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(16, 0, 0), head=(10, 0, 0), R=(0.95, 0.25, -0.3, 1),
                  rw=(0, 0, -40), L=(-0.95, 0.25, -0.3, 1), lw=(0, 0, 40), feet=lunge("L", 1.1)),
          snap=0.2, hitstop=0.25, hit=True, mark=["Impact", "SuperArmorEnd"],
          fx=[FX("cone", anchor="front", length=45, angle=60, dur=0.8, color="core"),
              FX("burst", anchor="front", dist=12, size=7.0, count=55, dur=1.4, color="core", motif="petal"),
              FX("ring", anchor="front", dist=6, radius=20, width=4.0, dur=0.8, air=True, color="second"),
              FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # proud, a hand on his chest, lilies drifting down
        K(0.4, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(8, 6, 0), head=(10, 0, 0), R=(-0.3, 0.15, -0.45, 0.42),
                 rw=(-20, 0, 0), L=(-0.7, 0.1, -0.5, 0.9), lw=(0, 0, 50), feet=lunge("L", 0.8)), ease="inout",
          hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=2.0, color="core", motif="petal"),
              FX("zone", anchor="feet", radius=45, dur=2.4, color="main")]),
        K(0.5, GUARD, ease="inout", hold=0.3),
    ], notes="Presents the notebook, flings a page, sketches the lion (a pirouette for the mane), the plates assemble "
             "(the change), a roar, two paw swipes, the chest flung open: a 45-stud cone of lilies."),
    strike=strike("cone", knock="back", power=20, reach=45, angle=60),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # he draws a circle round himself with the quill pointing to the floor
    K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.7, -0.6, -0.3, 1),
             rw=(30, 0, 0), feet=stand(0.6), **NB), ease="out",
      fx=[FX("darken", intensity=0.45, dur=8.0)]),
    K(0.7, S(lt=(-10, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.75, -0.6, -0.25, 1),
             rw=(30, 0, 0), feet=stand(0.6), **NB), spin=360, ease="inout",
      fx=[FX("zone", anchor="feet", radius=14, dur=3.0, color="accent"),
          FX("burst", anchor="root", size=2.4, count=20, dur=1.0, color="accent", motif="ink", delay=-0.4)]),
    # he stands in the square: feet together, arms level
    K(0.5, S(lt=(0, 0, 0), lt_p=(0, -0.05, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(1, 0.0, -0.05, 1), rw=(0, 0, 90),
             L=(-1, 0.0, -0.05, 1), lw=(0, 0, -90), feet=stand(0.3)), ease="inout", hold=0.5, tremble=0.8,
      fx=[FX("charge", anchor="root", size=4.0, dur=0.8, color="accent"),
          FX("rays", anchor="feet", radius=30, count=8, height=160, dur=2.0, color="accent")]),
    # THE CIRCLE: legs apart, arms raised - the Vitruvian Man (the change)
    K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.85, 0.5, -0.05, 1),
              rw=(0, 0, 90), L=(-0.85, 0.5, -0.05, 1), lw=(0, 0, -90), feet=wide(1.15)),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.8, dur=0.3, color="accent"),
          FX("hero", shape="emblem", species="sigil", anchor="root", dist=0, size=22, strike=0.0, dur=5.0,
             color="accent", color2="main"),
          FX("pillar", anchor="feet", radius=8, height=140, dur=1.0, color="accent"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="accent"),
          FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="accent", motif="glyph"),
          FX("shake", intensity=0.8, dur=0.5)]),
    # four arms sketching at once: the two poses strobe
    K(0.1, S(lt=(0, 0, 0), lt_p=(0, -0.1, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(1, 0.0, -0.05, 1), rw=(0, 0, 90),
             L=(-1, 0.0, -0.05, 1), lw=(0, 0, -90), feet=wide(1.0)), ease="const", hold=0.12,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="accent")]),
    K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.85, 0.5, -0.05, 1),
             rw=(0, 0, 90), L=(-0.85, 0.5, -0.05, 1), lw=(0, 0, -90), feet=wide(1.15)), ease="const", hold=0.12),
    K(0.1, S(lt=(0, 0, 0), lt_p=(0, -0.1, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(1, 0.0, -0.05, 1), rw=(0, 0, 90),
             L=(-1, 0.0, -0.05, 1), lw=(0, 0, -90), feet=wide(1.0)), ease="const", hold=0.12),
    K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.85, 0.5, -0.05, 1),
             rw=(0, 0, 90), L=(-0.85, 0.5, -0.05, 1), lw=(0, 0, -90), feet=wide(1.15)), ease="const", hold=0.12,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.2, color="accent", motif="glyph")]),
    # a slow turn inside the circle
    K(0.9, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.85, 0.5, -0.05, 1),
             rw=(0, 0, 90), L=(-0.85, 0.5, -0.05, 1), lw=(0, 0, -90), feet=wide(1.15)), spin=360, ease="inout",
      fx=[FX("slash", anchor="root", radius=14, arc=360, tilt=0, spin=1, width=1.6, dur=0.9, color="accent")]),
    # the notebook closed against his chest, head bowed
    K(0.5, S(lt=(-8, 0, 0), lt_p=(0, -0.25, 0), ut=(-6, 0, 0), head=(-18, 0, 0), R=(-0.2, 0.1, -0.5, 0.45),
             rw=(0, 0, 60), L=(0.1, 0.1, -0.5, 0.45), lw=(0, 0, -60), feet=stand(0.6)), ease="inout", hold=0.6,
      fx=[FX("burst", anchor="root", size=3.0, count=22, dur=1.8, color="accent", motif="star")]),
    K(0.5, GUARD, ease="inout", hold=0.5),
], notes="Draws a circle round himself, stands in the square, steps into the circle (the change), the two poses strobe "
         "like four arms, a slow turn in the circle, the notebook closed.")

KIT = settle_floor(Kit("Leonardo", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN))
