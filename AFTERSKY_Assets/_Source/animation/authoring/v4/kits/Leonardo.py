"""Leonardo (Historical Form, ink; bare hands - the quill in the right, the notebook or the inkpot in the left):
the man who drew the future.

  M1   ink quill: a great diagonal stroke from high left to low right onto one knee, a pirouette that draws a full
       ink circle round him, a stroke rising from the floor to the sky (pops them up), then the inkpot flicked from
       his shoulder in a sepia splash (6-stud knockback).
  Z    Thirty-Three Barrels: Sketch - one stroke lays a rank of barrels, the quill cocked by his ear and flicked
       out: one rank fires (40-stud fan). Recast Build: three strokes draw the triangle frame, the quill raised like a
       conductor's baton and brought down - the organ gun fires - he steps aside presenting it, then a hand on his chin.
       Hold (Mirror Writing): the downbeat with all 33 barrels at once.
  X    Carro Armato: Sketch - crouched, he spins tracing the blueprint ring, arms crossed, punched out: a ring of
       cannon puffs pops them up. Recast Build: hands meet over his head as the cone shell folds up, he drops into the
       driver's crouch and shoves the cranks - the first volley - then ticks it off. Hold: reversed gears, he spins
       like a top firing, then wobbles dizzy.
  C    Ornithopter: Sketch - wings drawn along his arms, they snap open, a beat down, LEAP and glide. Recast: Pyramid
       Drop - the wings fold over his head and he drifts down into a blueprint crater, then brushes off his sleeve.
       Build (a variant, on the ground by the blueprint): the brass ribs rise along his arms, two wing beats, lift-off.
  V    Balestra Gigante: Sketch - one great arc over his head draws the bow, the stock thrust out, the string drawn to
       his chest - TWANG (an 80-stud ink bolt). Recast Build: hands slam on the stock as it hardens, three turns of the
       windlass crank, the trigger lever yanked - TWANG (120 studs) - and he shades his eyes. Hold: the bolt trails a
       rope and three reverse cranks winch the target in.
  F    Lion of Lilies: the notebook presented, a page flung up, the lion sketched in strokes (a pirouette for the
       mane), arms raised as the plates assemble at 1.2 s (the change); he roars (every blueprint Builds). In the form:
       LionSwipe, LionPounce and LionRoar. Recast: arms crossed on his chest, flung open like cathedral doors - lilies
       pour out in a 45-stud cone and the form ends.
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
    clips += [m.charge for m in kit.moves.values() if isinstance(m.charge, Clip)]
    for m in kit.moves.values():
        clips += [v.tap if isinstance(v, Move) else v for v in m.variants.values()]
    clips += [e.clip for e in kit.extras]
    for c in clips:
        for b in c.beats:
            if not isinstance(b, K):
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
# Sketch: one rank of eleven fires once and leaves the blueprint. Recast Build: the full organ gun, conducted.
Z = Move(
    tap=Clip([
        # SKETCH: one quill stroke from left to right lays a rank of eleven ink barrels...
        K(0.16, S(lt=(-6, 24, 0), lt_p=(0, -0.5, 0), ut=(-4, 14, 0), head=(-4, 0, 0), R=(-0.6, 0.0, -0.6, 0.9),
                  rw=(0, 0, 30), feet=wide(0.9), **NB), ease="out", sfx=["leonardo/quill_scratch"]),
        K(0.16, S(lt=(-6, -24, 0), lt_p=(0, -0.5, 0), ut=(-4, -14, 0), head=(-4, 0, 0), R=(0.85, 0.0, -0.5, 0.95),
                  rw=(0, 0, -30), feet=wide(0.9), **NB), ease="inout",
          fx=[FX("slash", anchor="root", radius=6, arc=120, tilt=0, spin=-1, width=1.0, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=2.0, count=16, dur=0.6, color="main", motif="ink")]),
        # ...the quill cocked back by his ear (the barrels tilt up)
        K(0.14, S(lt=(4, -10, 0), lt_p=(0, -0.4, 0), ut=(6, -8, 0), head=(4, 6, 0), R=(0.5, 0.6, 0.25, 0.7),
                  rw=(40, 0, 0), feet=lunge("L", 1.0), **NB), ease="out", label="gather", hold=0.1, tremble=0.8,
          sfx=["leonardo/baton_tap"],
          fx=[FX("charge", anchor="front", dist=6, size=2.0, dur=0.3, color="main")]),
        # FIRE: the quill flicked out like a dart - one rank, eleven pellets in a 40-stud fan
        K(0.08, S(lt=(-18, 8, 0), lt_p=(0, -0.65, 0), ut=(-8, 6, 0), head=(6, 0, 0), R=(0.1, 0.05, -1, 0.95),
                  rw=(-50, 0, 0), feet=lunge("L", 1.3), **NB), snap=0.18, hit=True, tier="Light", mark="Release",
          sfx=["leonardo/organ_fire"],
          fx=[FX("cone", anchor="front", length=40, angle=60, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=8, size=3.0, count=30, dur=0.8, color="second", motif="smoke"),
              FX("zone", anchor="front", dist=3, radius=5, dur=20.0, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # rocked back by the puff of smoke, the notebook up
        K(0.16, S(lt=(8, 8, 0), lt_p=(0, -0.45, 0), ut=(8, 6, 0), head=(-6, 14, 0), R=(0.45, 0.0, -0.6, 0.7),
                  rw=(-30, 0, 0), L=(-0.05, 0.35, -0.55, 0.55), lw=(0, 0, -70), feet=lunge("L", 1.1)), ease="out",
          hold=0.08),
        Cut("Build", window=1.5, reoffer=20,
            strike=strike("cone", knock="none", power=2, reach=45, angle=50),
            notes="Within 12 studs of the blueprint: three strokes draw the frame and he conducts the real 33-barrel "
                  "organ gun into its first rank; it stays 8 s, firing a rank of 11 at the nearest enemy every 1.2 s."),
        # BUILD: three strokes in the air draw the triangle frame...
        K(0.16, S(lt=(-6, 20, 0), lt_p=(0, -0.5, 0), ut=(-4, 12, 0), head=(-4, 0, 0), R=(-0.5, -0.3, -0.6, 0.9),
                  feet=wide(0.9), **NB), ease="out", sfx=["leonardo/build_clockwork"]),
        K(0.12, S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-4, -12, 0), head=(-4, 0, 0), R=(0.7, -0.3, -0.6, 0.95),
                  rw=(0, 0, -30), feet=wide(0.9), **NB), ease="inout",
          fx=[FX("burst", anchor="front", dist=6, size=1.4, count=10, dur=0.6, color="main", motif="ink")]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.0, 0.6, -0.8, 0.95),
                  feet=wide(0.9), **NB), ease="inout"),
        K(0.12, S(lt=(-6, 20, 0), lt_p=(0, -0.5, 0), ut=(-4, 12, 0), R=(-0.5, -0.3, -0.6, 0.9), rw=(0, 0, 30),
                  feet=wide(0.9), **NB), ease="inout",
          fx=[FX("summon", anchor="front", dist=6, count=3, size=4, dur=8.0, color="second"),
              FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=0.8, color="main", motif="ink")]),
        # ...the quill raised like a conductor's baton, the left hand up too
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.3, 0.95, -0.2, 0.95),
                  rw=(30, 0, 0), L=(-0.6, 0.5, -0.4, 0.8), lw=(0, 0, 30), feet=tiptoe(0.55)), ease="out",
          hold=0.12, tremble=1.0, sfx=["leonardo/baton_tap"],
          fx=[FX("charge", anchor="front", dist=6, size=3.0, dur=0.4, color="main")]),
        # the downbeat: the organ fires its first rank
        K(0.08, S(lt=(-24, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.2, -0.3, -0.9, 0.95),
                  rw=(-40, 0, 0), L=(-0.5, -0.2, -0.7, 0.9), feet=lunge("L", 1.3)),
          snap=0.2, hit=True, tier="Medium", payoff=True, label="release", sfx=["leonardo/organ_fire"],
          fx=[FX("cone", anchor="front", length=45, angle=50, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=10, size=4.0, count=40, dur=1.0, color="second", motif="smoke"),
              FX("ring", anchor="front", dist=6, radius=12, width=2.0, dur=0.6, air=True, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # he steps aside and presents it with an open palm: it keeps firing by itself
        K(0.2, S(lt=(-4, 30, 0), lt_p=(0, -0.35, 0), ut=(-2, 16, 0), head=(0, -20, 0), R=(0.75, 0.2, -0.45, 0.85),
                 rw=(0, 0, -60), feet=lunge("L", 1.0), **NB), ease="out", hold=0.1),
        Tail("He leans back from the smoke with an arm up across his face, then a hand on his chin, admiring."),
        K(0.2, S(lt=(14, 10, 0), lt_p=(0, -0.45, 0), ut=(10, 6, 0), head=(-6, 20, 0), L=(0.35, 0.45, -0.45, 0.42),
                 lw=(0, 0, -40), R=(0.7, -0.2, -0.3, 0.8), feet=lunge("L", 1.1)), ease="out", hold=0.15,
          fx=[FX("burst", anchor="front", dist=14, size=4.0, count=30, dur=1.4, color="second", motif="smoke")]),
        K(0.3, S(lt=(-2, 6, 0), lt_p=(0, -0.25, 0), ut=(-2, 4, 0), head=(4, 0, -10), R=(-0.05, 0.45, -0.45, 0.36),
                 rw=(-40, 0, 0), L=(0.25, -0.2, -0.45, 0.42), feet=stand(0.65)), ease="inout", hold=0.45),
    ], notes="Sketch: one stroke lays a rank of barrels, the quill flicked out - one rank fires (stage 1, 0.95 s); "
             "recast Build: three strokes draw the frame, the conductor's downbeat - the organ gun's first rank."),
    strike=strike("cone", knock="none", power=2, reach=40, angle=60),
    release_strike=strike("cone", knock="back", power=8, reach=50, angle=60),
    hold_fx=[FX("charge", anchor="front", dist=6, size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_r", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="ink")],
)

# =========================================================================================== X: Carro Armato
X_CROSSED = S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(0, 0, 0), R=(-0.4, 0.1, -0.5, 0.45),
              L=(0.4, 0.1, -0.5, 0.45), feet=wide(0.9))
X_OUT = S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.95, 0.0, -0.1, 0.95),
          rw=(0, 0, -80), L=(-0.95, 0.0, -0.1, 0.95), lw=(0, 0, 80), feet=wide(1.05))
X_OVERHEAD = S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(-0.25, 0.9, -0.3, 0.85),
               L=(0.25, 0.9, -0.3, 0.85), feet=stand(0.6))
X = Move(
    tap=Clip([
        # SKETCH: crouched, the quill to the floor...
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(0.6, -0.8, -0.25, 0.95),
                  rw=(30, 0, 0), L=(-0.6, -0.3, -0.4, 0.7), feet=stand(0.7)), ease="out",
          sfx=["leonardo/quill_scratch"]),
        # ...he spins, tracing the blueprint ring round himself
        K(0.36, S(lt=(-16, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(0.65, -0.8, -0.2, 0.95),
                  rw=(30, 0, 0), L=(-0.6, -0.3, -0.4, 0.7), feet=stand(0.7)), spin=360, ease="inout",
          fx=[FX("zone", anchor="feet", radius=14, dur=20.0, color="main"),
              FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="main", motif="ink", delay=-0.2)]),
        # arms crossed tight on his chest...
        K(0.12, X_CROSSED, ease="out", label="gather", hold=0.08, tremble=1.2),
        # ...punched out sideways: eight ink cannon puffs in a ring pop them up
        K(0.08, X_OUT, snap=0.2, hit=True, tier="Medium", sfx=["leonardo/cannon_ring"],
          fx=[FX("ring", anchor="feet", radius=14, width=2.4, dur=0.6, color="main"),
              FX("burst", anchor="root", size=3.6, count=34, dur=0.8, color="second", motif="smoke"),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.16, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), head=(2, 0, 0), R=(0.8, -0.2, -0.3, 0.85),
                  rw=(0, 0, -40), L=(-0.8, -0.2, -0.3, 0.85), lw=(0, 0, 40), feet=wide(1.0)), ease="out", hold=0.1),
        Cut("Build", window=1.5, reoffer=20,
            strike=strike("circle", knock="back", power=10, radius=20),
            notes="Within 12 studs of the blueprint: the turtle shell folds up over him and he drops into the "
                  "driver's seat - 6 s of 40% damage reduction, rams, and a cannon ring every 1 s (20 studs)."),
        # BUILD: rising, the hands meet over his head as the cone shell folds up round him
        K(0.2, X_OVERHEAD, ease="out", hold=0.1, tremble=1.2,
          sfx=["leonardo/build_clockwork", "leonardo/shell_fold"],
          fx=[FX("summon", anchor="root", dist=0, count=1, size=7, dur=6.0, color="second"),
              FX("shield", anchor="root", radius=7, dur=0.5, color="second")]),
        # down into the driver's crouch, a hand on each crank...
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.3, -0.2, -0.85, 0.7),
                  rw=(0, 0, -90), L=(-0.3, -0.2, -0.85, 0.7), lw=(0, 0, 90), feet=squat(0.9)), ease="in"),
        # ...shoved: the first volley rings out (20 studs)
        K(0.08, S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, 0.1, -0.9, 0.85),
                  rw=(0, 0, -90), L=(-0.3, -0.35, -0.8, 0.65), lw=(0, 0, 90), feet=squat(0.95)),
          snap=0.15, hit=True, tier="Medium", payoff=True, sfx=["leonardo/cannon_ring"],
          fx=[FX("ring", anchor="feet", radius=20, width=2.6, dur=0.6, color="main"),
              FX("burst", anchor="root", size=3.6, count=34, dur=0.8, color="second", motif="smoke"),
              FX("debris", anchor="feet", count=14, size=1.8, dur=1.0, color="main"),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.82, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.3, -0.35, -0.8, 0.65),
                  rw=(0, 0, -90), L=(-0.3, 0.1, -0.9, 0.85), lw=(0, 0, 90), feet=squat(0.92)), ease="inout",
          hold=0.08),
        Tail("He leans up out of the hatch and ticks it off in the air (then the Pilot loop while he drives)."),
        K(0.2, S(lt=(-4, -6, 0), lt_p=(0, -0.3, 0), ut=(-4, -4, 0), R=(0.25, -0.05, -0.8, 0.9), rw=(-30, 0, 0),
                 feet=lunge("L", 0.7), **NB), ease="out"),
        K(0.12, S(lt=(-2, -10, 0), lt_p=(0, -0.3, 0), ut=(-2, -6, 0), R=(0.5, 0.45, -0.75, 0.95), rw=(-30, 0, 0),
                  feet=lunge("L", 0.7), **NB), ease="out", hold=0.35,
          fx=[FX("burst", anchor="hand_r", size=1.4, count=10, dur=1.0, color="accent", motif="spark")]),
    ], notes="Sketch: spins tracing the ring, arms crossed and punched out - the cannon ring pops them up (stage 1, "
             "1.1 s); recast Build: the shell folds up, the driver's crouch, the first volley."),
    release=Clip([
        K(0, X_CROSSED),
        # Mirror Writing: the shell folds up backward over his joined hands...
        K(0.2, X_OVERHEAD, ease="out", hold=0.1, tremble=1.4, sfx=["leonardo/mirror_page", "leonardo/shell_fold"],
          fx=[FX("summon", anchor="root", dist=0, count=1, size=7, dur=3.0, color="second")]),
        K(0.1, X_OUT, ease="out", mark="Release"),
        # ...and the gears run the wrong way: he whirls like a top, firing every half turn
        K(0.45, X_OUT, spin=360, ease="linear", hit=(-0.2, -0.1), tier="Medium", sfx=["leonardo/cannon_ring"],
          fx=[FX("ring", anchor="feet", radius=8, width=2.0, dur=0.4, color="main", delay=-0.2)]),
        K(0.45, X_OUT, spin=360, ease="linear", hit=(-0.2, -0.1), tier="Medium",
          fx=[FX("ring", anchor="feet", radius=8, width=2.0, dur=0.4, color="main", delay=-0.2),
              FX("burst", anchor="root", size=3.0, count=24, dur=0.6, color="second", motif="smoke")]),
        K(0.45, X_OUT, spin=360, ease="linear", hit=(-0.2, -0.1), tier="Medium", sfx=["leonardo/cannon_ring"],
          fx=[FX("ring", anchor="feet", radius=8, width=2.0, dur=0.4, color="main", delay=-0.2)]),
        K(0.45, X_OUT, spin=360, ease="out", hit=(-0.2, -0.1), tier="Heavy",
          fx=[FX("ring", anchor="feet", radius=10, width=2.6, dur=0.5, color="main", delay=-0.2),
              FX("burst", anchor="root", size=4.0, count=30, dur=0.8, color="second", motif="smoke"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # dizzy: a wobble with a hand to his head
        K(0.3, S(lt=(-4, 10, 8), lt_p=(0, -0.4, 0), ut=(-2, 6, 6), head=(-6, 10, 12), R=(-0.1, 0.75, -0.4, 0.5),
                 rw=(-30, 0, 0), L=(-0.7, -0.3, -0.3, 0.7), feet=wide(1.0)), ease="out", tremble=1.2),
        K(0.3, S(lt=(-4, -8, -8), lt_p=(0, -0.4, 0), ut=(-2, -6, -6), head=(-6, -10, -12), R=(-0.1, 0.75, -0.4, 0.5),
                 rw=(-30, 0, 0), L=(-0.7, -0.3, -0.3, 0.7), feet=wide(1.0)), ease="inout", hold=0.15),
        K(0.4, GUARD, ease="inout", hold=0.2),
    ], notes="Hold (Mirror Writing): the shell built backward - he whirls like a top, four volleys flinging everyone "
             "within 8 studs outward, then wobbles dizzy."),
    strike=strike("circle", knock="up", power=6, radius=14),
    release_strike=strike("circle", knock="back", power=10, radius=8),
    hold_fx=[FX("zone", anchor="feet", radius=14, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=7, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Ornithopter
C_BUILD = Move(tap=Clip([
    # BUILD (a variant: cast on the ground within 12 studs of a C blueprint): the brass ribs rise along his arms...
    K(0.18, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), head=(-12, 0, 0), R=(0.8, -0.5, -0.2, 0.9),
              L=(-0.8, -0.5, -0.2, 0.9), feet=wide(1.0)), ease="out", sfx=["leonardo/build_clockwork"],
      fx=[FX("summon", anchor="root", dist=0, count=1, size=10, dur=6.0, color="second"),
          FX("burst", anchor="root", size=4.0, count=30, dur=0.8, color="main", motif="glyph")]),
    # ...up over his head, gripping the levers
    K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.45, 0.85, -0.2, 0.9),
             L=(-0.45, 0.85, -0.2, 0.9), feet=stand(0.7)), ease="inout", hold=0.1, tremble=1.0),
    # first wing beat: arms pumped down, a crouch
    K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.85, -0.3, -0.2, 0.95),
              L=(-0.85, -0.3, -0.2, 0.95), feet=squat(0.85)), ease="in", sfx=["leonardo/wing_beat"],
      fx=[FX("burst", anchor="feet", size=3.0, count=20, dur=0.6, color="main", motif="feather")]),
    K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.6, 0.75, 0.0, 0.95),
              L=(-0.6, 0.75, 0.0, 0.95), feet=stand(0.7)), ease="out"),
    # second beat: LIFT-OFF (the downdraft shoves anyone underneath)
    K(0.12, S(lt=(-10, 0, 0), lt_p=(0, 1.6, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.85, -0.3, -0.1, 0.95),
              L=(-0.85, -0.3, -0.1, 0.95), legs=STRAIGHT_LEGS, air=True), ease="out", mark="VFX_Jump",
      hit=(-0.1, 0.02), tier="Light", sfx=["leonardo/wing_beat"],
      fx=[FX("ring", anchor="feet", radius=10, width=2.0, dur=0.6, color="main"),
          FX("burst", anchor="feet", size=3.0, count=26, dur=0.7, color="main", motif="dust")]),
    # flying: prone under the wings, working the levers
    K(0.3, S(lt=(-50, 0, 0), lt_p=(0, 2.4, 0), ut=(-4, 0, 0), head=(26, 0, 0), R=(0.7, 0.3, -0.3, 0.9),
             L=(-0.7, 0.3, -0.3, 0.9), legs=DIVE_AIR, air=True), ease="inout", mark="VFX_Fly",
      fx=[FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=0, color="main")]),
    Tail("He settles prone under the brass wings; the Pilot loop plays while he flies (6 s, 3 climbs)."),
    K(0.3, S(lt=(-50, 0, 6), lt_p=(0, 2.6, 0), ut=(-4, 0, 0), head=(26, 0, 0), R=(0.75, 0.1, -0.3, 0.9),
             L=(-0.75, 0.1, -0.3, 0.9), legs=DIVE_AIR, air=True), ease="inout", hold=0.2),
], notes="Build (on the ground beside a C blueprint): brass ribs rise along his arms, two wing beats, lift-off into "
         "the full ornithopter."), motion=rise("VFX_Jump", "VFX_Fly", 8, hold=0.2))

C = Move(
    tap=Clip([
        # SKETCH: a wing drawn along his left arm...
        K(0.16, S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(0, 30, 0), L=(-0.95, 0.1, -0.2, 0.95),
                  R=(-0.4, 0.3, -0.4, 0.45), rw=(0, 0, 30), feet=stand(0.7)), ease="out",
          sfx=["leonardo/quill_scratch"]),
        K(0.14, S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(0, 30, 0), L=(-0.95, 0.1, -0.2, 0.95),
                  R=(-0.75, 0.1, -0.5, 0.92), rw=(0, 0, 30), feet=stand(0.7)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=1.6, count=12, dur=0.6, color="main", motif="feather")]),
        # ...both wings SNAP open
        K(0.12, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.95, 0.15, -0.15, 0.95),
                  L=(-0.95, 0.15, -0.15, 0.95), feet=stand(0.7)), snap=0.15, sfx=["leonardo/wing_snap"],
          fx=[FX("burst", anchor="root", size=3.4, count=30, dur=0.8, color="main", motif="feather"),
              FX("ring", anchor="root", radius=8, width=1.4, dur=0.5, air=True, color="second"),
              FX("zone", anchor="feet", radius=6, dur=20.0, color="main")]),
        # one beat down into a crouch
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.9, -0.4, -0.1, 0.95),
                  L=(-0.9, -0.4, -0.1, 0.95), feet=squat(0.9)), ease="in", label="gather", hold=0.12, tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.4, color="main")]),
        # LEAP: the wings beat up and he is off the ground (the downdraft shoves anyone at his feet)
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, 2.2, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.8, 0.6, 0.0, 0.95),
                  L=(-0.8, 0.6, 0.0, 0.95), legs=STRAIGHT_LEGS, air=True), ease="out", mark="VFX_Jump",
          label="release", hit=(-0.12, 0.0), tier="Light", sfx=["leonardo/wing_beat"],
          fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=0.7, color="main", motif="dust"),
              FX("ring", anchor="feet", radius=10, width=2.0, dur=0.6, color="main"),
              FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=0, color="main")]),
        # gliding, banked
        K(0.3, S(lt=(-60, 0, 16), lt_p=(0, 3.0, 0), ut=(-4, 0, 0), head=(30, 0, 0), R=(0.95, 0.1, 0.05, 0.95),
                 L=(-0.95, 0.1, 0.05, 0.95), legs=DIVE_AIR, air=True), ease="inout", mark="VFX_Glide",
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.0, color="main", motif="feather"),
              FX("trail", anchor="root", dur=3.0, width=3.0, afterimages=3, color="main")]),
        Cut("Pyramid Drop", window=1.5,
            strike=strike("circle", knock="down", power=6, radius=10),
            notes="While gliding: the wings fold over his head into the linen pyramid and he drops straight down "
                  "into a blueprint crater, knocking down everyone within 10 studs (0.6 s); no fall damage."),
        # the wings fold into the pyramid parachute over his head
        K(0.22, S(lt=(0, 0, 0), lt_p=(0, 3.0, 0), ut=(2, 0, 0), head=(8, 0, 0), R=(-0.12, 1, 0.05, 0.95),
                  L=(0.12, 1, 0.05, 0.95), legs=STRAIGHT_LEGS, air=True), ease="inout",
          sfx=["leonardo/parachute"],
          fx=[FX("burst", anchor="head", size=3.0, count=20, dur=0.8, color="core", motif="card"),
              FX("zone", anchor="feet", radius=10, dur=0.6, color="main")]),
        # drifting straight down, swaying
        K(0.36, S(lt=(0, 0, 6), lt_p=(0, 1.2, 0), ut=(2, 0, -6), head=(4, 0, 0), R=(-0.12, 1, 0.05, 0.95),
                  L=(0.12, 1, 0.05, 0.95), legs={"RightUpperLeg": (10, 0, 3), "RightLowerLeg": (-16, 0, 0),
                                                 "LeftUpperLeg": (14, 0, -3), "LeftLowerLeg": (-22, 0, 0)},
                  air=True), ease="inout"),
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, 0.5, 0), ut=(0, 0, 0), R=(-0.12, 1, 0.05, 0.95), L=(0.12, 1, 0.05, 0.95),
                  feet=air(0.5, 0.4), air=True), ease="in"),
        # LANDS in a blueprint crater (knockdown 10)
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(8, 0, 0), R=(0.8, -0.2, -0.4, 0.9),
                 L=(-0.8, -0.2, -0.4, 0.9), feet=squat(1.0)), ease="in", snap=0.15, hit=True, tier="Heavy",
          mark=["VFX_Impact", "Land"],
          fx=[FX("ring", anchor="feet", radius=10, width=2.4, count=2, dur=0.6, color="main"),
              FX("zone", anchor="feet", radius=10, dur=2.0, color="main"),
              FX("burst", anchor="feet", size=3.0, count=26, dur=0.8, color="core", motif="dust"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.16, S(lt=(-12, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.6, -0.4, -0.4, 0.85),
                  L=(-0.6, -0.4, -0.4, 0.85), feet=squat(0.95)), ease="out", hold=0.08),
        Tail("He stands and brushes the ink feathers off his sleeve."),
        K(0.32, S(lt=(-4, 10, 0), lt_p=(0, -0.3, 0), ut=(-4, 6, 0), head=(-10, 16, 0), L=(-0.6, 0.0, -0.5, 0.8),
                  R=(-0.55, 0.15, -0.45, 0.7), rw=(-40, 0, 0), feet=stand(0.7)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="hand_l", size=1.6, count=12, dur=1.2, color="main", motif="feather")]),
    ], notes="Sketch: wings drawn along his arms, snapped open, a beat down, LEAP and glide 3 s (stage 1, 1.3 s); "
             "recast Pyramid Drop: folds into the parachute and drops into a blueprint crater."),
    strike=strike("circle", knock="none", power=0, radius=8, damage=False),
    motion=leap("VFX_Jump", "VFX_Glide", 12, 25),
    release_strike=strike("circle", knock="down", power=6, at="Land", radius=10),
    release_motion=leap("VFX_Jump", "VFX_Impact", 0, 25),
    hold_fx=[FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="feather")],
    variants={"Build": C_BUILD}, selector="blueprint", tap_variant="Sketch",
)

# =========================================================================================== V: Balestra Gigante
V_DRAWN = S(lt=(-8, -10, 0), lt_p=(0, -0.6, 0), ut=(-2, -8, 0), head=(4, 6, 0), R=(0.3, 0.05, -0.2, 0.35),
            rw=(0, 0, -60), L=(-0.1, 0.0, -0.95, 0.95), feet=lunge("L", 1.2))
V_TWANG = S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.6, 0.2, 0.1, 0.6),
            rw=(0, 0, -60), L=(-0.1, 0.0, -0.95, 0.95), feet=lunge("L", 1.3))
CRANK_A = S(lt=(-10, -24, 0), lt_p=(0, -0.6, 0), ut=(-6, -14, 0), R=(0.5, -0.4, -0.5, 0.7),
            L=(0.3, -0.3, -0.5, 0.65), feet=lunge("L", 1.1))
CRANK_B = S(lt=(-6, -24, 0), lt_p=(0, -0.55, 0), ut=(-4, -14, 0), R=(0.55, -0.1, -0.6, 0.75),
            L=(0.35, 0.0, -0.6, 0.7), feet=lunge("L", 1.1))
V = Move(
    tap=Clip([
        # SKETCH: one great arc over his head draws the bow outline: from low left...
        K(0.2, S(lt=(-8, 30, 0), lt_p=(0, -0.55, 0), ut=(-4, 18, 0), head=(-4, 0, 0), R=(-0.7, -0.2, -0.6, 0.95),
                 rw=(0, 0, 40), feet=wide(1.0), **NB), ease="out", sfx=["leonardo/quill_scratch"]),
        # ...over the top...
        K(0.24, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.0, 1, -0.3, 0.95),
                  feet=wide(0.9), **NB), ease="inout",
          fx=[FX("slash", anchor="root", radius=20, arc=180, tilt=86, spin=-1, width=2.0, dur=0.5, color="main",
                 particles=True)]),
        # ...down to the right
        K(0.18, S(lt=(-8, -30, 0), lt_p=(0, -0.55, 0), ut=(-4, -18, 0), head=(-4, 0, 0), R=(0.75, -0.2, -0.6, 0.95),
                  rw=(0, 0, -40), feet=wide(1.0), **NB), ease="inout",
          fx=[FX("burst", anchor="front", dist=10, size=2.4, count=18, dur=0.8, color="main", motif="ink")]),
        # both hands thrust out the stock: the sepia aim line shows
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), R=(0.1, 0.0, -1, 0.95), L=(-0.1, 0.0, -1, 0.95),
                  feet=lunge("L", 1.2)), snap=0.12,
          fx=[FX("beam", anchor="hands", length=80, width=1.0, dur=0.8, color="main"),
              FX("summon", anchor="front", dist=10, count=1, size=8, dur=20.0, color="main")]),
        # the string drawn back to his chest
        K(0.16, V_DRAWN, ease="out", label="gather", hold=0.1, tremble=1.4, sfx=["leonardo/bow_draw"],
          fx=[FX("charge", anchor="front", dist=6, size=2.4, dur=0.3, color="main")]),
        # TWANG: one ink bolt, 80 studs, piercing
        K(0.08, V_TWANG, snap=0.2, hit=True, tier="Medium", mark="Release", sfx=["leonardo/twang"],
          fx=[FX("projectile", anchor="front", dist=4, size=2.6, range=80, speed=225, trail=True, impact=True,
                 color="main"),
              FX("beam", anchor="hands", length=80, width=2.6, dur=0.4, color="main", impact=True),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.5, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.5, 0.2, -0.3, 0.6),
                  L=(-0.4, 0.2, -0.6, 0.8), feet=lunge("L", 1.2)), ease="out"),
        Cut("Build", window=1.5, reoffer=20,
            strike=strike("line", knock="back", power=10, reach=120, width=8),
            notes="Within 12 studs of the outline: it hardens into the real giant crossbow (10 s); three cranks and "
                  "the lever: a massive bolt 120 studs, piercing, pinning anyone within 10 studs of a wall."),
        # BUILD: both hands slam down on the stock as the outline hardens into oak and brass
        K(0.16, S(lt=(-20, 0, 0), lt_p=(0, -0.75, 0), ut=(-10, 0, 0), head=(4, 0, 0), R=(0.2, -0.45, -0.8, 0.9),
                  L=(-0.2, -0.45, -0.8, 0.9), feet=lunge("L", 1.2)), snap=0.12, sfx=["leonardo/build_clockwork"],
          fx=[FX("summon", anchor="front", dist=10, count=1, size=12, dur=10.0, color="second"),
              FX("beam", anchor="hands", length=120, width=1.2, dur=1.0, color="second"),
              FX("debris", anchor="front", dist=8, count=12, size=1.6, dur=0.8, color="second")]),
        # three turns of the windlass crank at his hip
        K(0.16, CRANK_A, ease="inout", sfx=["leonardo/windlass"]),
        K(0.16, CRANK_B, ease="inout",
          fx=[FX("burst", anchor="hands", size=1.2, count=8, dur=0.4, color="accent", motif="spark")]),
        K(0.16, S(lt=(-12, -26, 0), lt_p=(0, -0.65, 0), ut=(-6, -16, 0), R=(0.5, -0.45, -0.4, 0.65),
                  L=(0.3, -0.35, -0.45, 0.6), feet=lunge("L", 1.15)), ease="inout", hold=0.12, tremble=1.6,
          fx=[FX("charge", anchor="front", dist=10, size=3.0, dur=0.4, color="main")]),
        # TWANG: the trigger lever yanked - the massive bolt, 120 studs
        K(0.08, S(lt=(-20, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.4, -0.3, -0.2, 0.5),
                  L=(-0.3, 0.1, -0.8, 0.9), feet=lunge("L", 1.4)),
          snap=0.25, hit=True, tier="Heavy", payoff=True, mark="Release", sfx=["leonardo/twang"],
          fx=[FX("projectile", anchor="front", dist=4, size=4.0, range=120, speed=260, trail=True, impact=True,
                 color="main"),
              FX("beam", anchor="hands", length=120, width=4.5, dur=0.6, color="main", impact=True),
              FX("ring", anchor="front", dist=6, radius=14, width=2.4, dur=0.6, air=True, color="second"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=1.0, dur=0.45)]),
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, -0.5, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.5, 0.3, -0.4, 0.7),
                  L=(-0.5, 0.3, -0.4, 0.7), feet=lunge("L", 1.2)), ease="out"),
        Tail("He shades his eyes to watch the bolt fly."),
        K(0.32, S(lt=(-6, -6, 0), lt_p=(0, -0.2, 0), ut=(-4, -4, 0), head=(4, 0, 0), R=(-0.1, 0.6, -0.5, 0.4),
                  rw=(-60, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=tiptoe(0.55)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=80, size=4.0, count=30, dur=1.4, color="main", motif="ink")]),
    ], notes="Sketch: one arc draws the bow, the stock thrust out, the string drawn - TWANG, an 80-stud ink bolt "
             "(stage 1, 1.4 s); recast Build: the bow hardens, three cranks, the lever - the 120-stud bolt."),
    release=Clip([
        K(0, V_DRAWN),
        # Mirror Writing: strung backward - the bolt flies out trailing a rope...
        K(0.08, V_TWANG, snap=0.2, hit=True, tier="Medium", mark="Release",
          sfx=["leonardo/twang", "leonardo/mirror_page"],
          fx=[FX("projectile", anchor="front", dist=4, size=2.6, range=80, speed=225, trail=True, impact=True,
                 color="main"),
              FX("tether", anchor="hand_l", dist=40, width=0.6, dur=1.2, color="main")]),
        # ...and three reverse turns of the windlass winch the hooked enemy 40 studs back to the bow
        K(0.14, CRANK_B, ease="out", sfx=["leonardo/windlass"]),
        K(0.18, CRANK_A, ease="inout", tremble=1.0),
        K(0.18, CRANK_B, ease="inout", tremble=1.0),
        K(0.18, CRANK_A, ease="inout", tremble=1.4),
        # the catch: a last heave as they slam into the bow
        K(0.1, S(lt=(12, -10, 0), lt_p=(0, -0.55, 0), ut=(10, -8, 0), head=(-4, 0, 0), R=(0.45, -0.2, -0.2, 0.5),
                 L=(0.25, -0.1, -0.3, 0.45), feet=lunge("L", 1.2)), snap=0.15, hit=True, tier="Medium",
          mark="Impact", fx=[FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=0.6, color="main",
                                motif="ink")]),
        K(0.4, GUARD, ease="inout", hold=0.3),
    ], notes="Hold (Mirror Writing): strung backward - the bolt trails a rope, hooks the first enemy and three reverse "
             "cranks winch them 40 studs back to the bow."),
    strike=strike("line", knock="none", power=0, at="Release", reach=80, width=6),
    release_strike=strike("line", knock="pull", power=40, at="Release", reach=80, width=6),
    hold_fx=[FX("charge", anchor="front", dist=10, size=2.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=5, dur=0.4, loop=True, color="accent", motif="spark")],
)

# =========================================================================================== F: Lion of Lilies
F = Move(
    tap=Clip([
        # the notebook presented open in both hands; a blueprint circle spins out over 45 studs (the 1.2 s windup)
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.15, 0.05, -0.6, 0.55),
                 rw=(0, 0, 70), L=(-0.15, 0.05, -0.6, 0.55), lw=(0, 0, -70), feet=stand(0.7)), ease="inout",
          hold=0.06, sfx=["leonardo/page_flip"],
          fx=[FX("darken", intensity=0.55, dur=4.0),
              FX("field", anchor="feet", radius=45, dur=1.4, color="main")]),
        # a page torn out and flung up
        K(0.1, S(lt=(8, -10, 0), lt_p=(0, -0.2, 0), ut=(10, -6, 0), head=(14, 0, 0), R=(0.4, 0.9, -0.2, 0.95),
                 rw=(-30, 0, 0), L=(-0.2, 0.0, -0.55, 0.5), lw=(0, 0, -70), feet=stand(0.7)), snap=0.1,
          fx=[FX("burst", anchor="hand_r", size=2.4, count=20, dur=0.8, color="core", motif="card")]),
        # the lion sketched in great strokes: a pirouette for the mane...
        K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), R=(0.9, 0.45, -0.2, 0.95), rw=(0, 0, -30),
                 L=(-0.5, -0.2, -0.4, 0.6), feet=stand(0.75)), spin=-360, ease="inout",
          sfx=["leonardo/quill_scratch"],
          fx=[FX("slash", anchor="root", radius=20, arc=360, tilt=20, spin=-1, width=2.0, dur=0.5, color="main",
                 particles=True, delay=-0.25),
              FX("lift", anchor="feet", radius=45, count=34, dur=1.2, color="main")]),
        # ...the legs, stabbed in
        K(0.08, S(lt=(-28, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(6, 0, 0), R=(0.2, -0.6, -0.8, 0.95),
                  rw=(40, 0, 0), L=(-0.5, -0.2, -0.4, 0.6), feet=wide(1.1)), snap=0.1, hold=0.04,
          fx=[FX("burst", anchor="front", dist=6, size=2.4, count=18, dur=0.6, color="main", motif="ink")]),
        # THE BUILD at 1.2 s: arms raised as brass plates, gears and a copper mane assemble round him (the change)
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.6, 0.8, -0.1, 0.95),
                  rw=(0, 0, -30), L=(-0.6, 0.8, -0.1, 0.95), lw=(0, 0, 30), feet=tiptoe(0.55)), ease="inout",
          hold=0.12, tremble=1.4, mark=["ModelSwap", "VFX_Transform", "SuperArmorStart"],
          sfx=["leonardo/build_clockwork"],
          fx=[FX("hero", shape="beast", species="lion", anchor="feet", dist=0, size=28, strike=3.0, dur=20.0,
                 color="second", color2="main"),
              FX("pillar", anchor="feet", radius=10, height=100, dur=1.0, color="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.0, color="second", motif="glyph"),
              FX("ring", anchor="feet", radius=28, width=4.0, count=2, dur=0.9, color="main"),
              FX("flash", intensity=0.6, dur=0.25, color="core"),
              FX("shake", intensity=0.8, dur=0.5)]),
        # the first ROAR: coiled back, claws up...
        K(0.2, S(lt=(16, 0, 0), lt_p=(0, -0.55, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.55, 0.6, -0.3, 0.8),
                 rw=(60, 0, 0), L=(-0.55, 0.6, -0.3, 0.8), lw=(60, 0, 0), feet=wide(1.0)), ease="out", hold=0.1,
          tremble=2.0),
        # ...roared forward: every blueprint on the field Builds at once
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.65, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.5, 0.2, -0.8, 0.95),
                 rw=(60, 0, 0), L=(-0.5, 0.2, -0.8, 0.95), lw=(60, 0, 0), feet=wide(1.0)),
          snap=0.15, hit=True, tier="Heavy", hold=0.2, mark=["VFX_Roar", "SuperArmorEnd@+0.3"],
          sfx=["leonardo/lion_roar"],
          fx=[FX("cone", anchor="front", length=20, angle=70, dur=0.6, color="second"),
              FX("ring", anchor="feet", radius=45, width=4.0, count=2, dur=1.0, color="main"),
              FX("shake", intensity=0.9, dur=0.5)]),
        # into the lion's stance: low and wide, claws ready
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.5, 0.0, -0.7, 0.85),
                 rw=(60, 0, 0), L=(-0.5, 0.0, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.1)), ease="inout", hold=0.1),
        Cut("Lilies", window=1.5, reoffer=20,
            strike=strike("cone", knock="none", power=0, reach=45, angle=60),
            notes="Any time in the 20 s form: the chest swings open like cathedral doors - lilies pour out in a "
                  "45-stud cone (allies heal 15%, enemies are struck and stunned 1.0 s) and the form ends."),
        # arms crossed on the chest, gathering - the lion's chest glows...
        K(0.26, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.35, 0.15, -0.5, 0.45),
                  L=(0.35, 0.15, -0.5, 0.45), feet=lunge("L", 0.9)), ease="inout", hold=0.24, tremble=2.0,
          sfx=["leonardo/chest_creak"],
          fx=[FX("charge", anchor="root", size=4.0, dur=0.5, color="core")]),
        # ...and flung open like cathedral doors: a storm of lilies in a 45-stud cone
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(16, 0, 0), head=(10, 0, 0), R=(0.95, 0.25, -0.3, 0.95),
                  rw=(0, 0, -40), L=(-0.95, 0.25, -0.3, 0.95), lw=(0, 0, 40), feet=lunge("L", 1.1)),
          snap=0.2, hit=True, tier="Ultimate", payoff=True, mark="Impact", hold=0.15, sfx=["leonardo/lilies"],
          fx=[FX("cone", anchor="front", length=45, angle=60, dur=0.8, color="core"),
              FX("burst", anchor="front", dist=12, size=7.0, count=55, dur=1.4, color="core", motif="petal"),
              FX("ring", anchor="front", dist=6, radius=20, width=4.0, dur=0.8, air=True, color="second"),
              FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("shake", intensity=1.0, dur=0.6)]),
        Tail("Proud, a hand on his chest while the lilies drift down, then the notebook back up."),
        K(0.4, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(8, 6, 0), head=(10, 0, 0), R=(-0.3, 0.15, -0.45, 0.42),
                 rw=(-20, 0, 0), L=(-0.7, 0.1, -0.5, 0.9), lw=(0, 0, 50), feet=lunge("L", 0.8)), ease="inout",
          hold=0.7,
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=2.0, color="core", motif="petal"),
              FX("zone", anchor="feet", radius=45, dur=2.4, color="main")]),
        K(0.5, GUARD, ease="inout", hold=0.3),
    ], notes="Presents the notebook, flings a page, sketches the lion (a pirouette for the mane), the plates assemble "
             "at 1.2 s (the change), the first roar Builds every blueprint (stage 1); recast Lilies: the chest flung "
             "open, a 45-stud cone of lilies, the form ends."),
    strike=strike("cone", knock="back", power=20, reach=20, angle=70),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # he draws a circle round himself with the quill pointing to the floor
    K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.7, -0.6, -0.3, 1),
             rw=(30, 0, 0), feet=stand(0.6), **NB), ease="out", sfx=["leonardo/quill_scratch"],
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
      sfx=["leonardo/mirror_page"],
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



# =========================================================================================== v5 extras
# Body tell (upper body loop, over walking): whenever he stands within 12 studs of one of his blueprints - so his next
# cast of that move Builds - the notebook is open at his chest and the quill scribbles fast on a glowing page.
SCRIBBLE = Extra("Scribble", Clip([
    K(0, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, 0.05, -0.55, 0.5),
           lw=(0, 0, -70), R=(0.05, 0.08, -0.6, 0.5), rw=(-40, 0, 0), feet=stand(0.62)),
      sfx=["leonardo/scribble"]),
    K(0.12, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, 2, 0), head=(-20, 2, 0), L=(-0.1, 0.05, -0.55, 0.5),
              lw=(0, 0, -70), R=(0.18, 0.12, -0.55, 0.5), rw=(-40, 0, 0), feet=stand(0.62)), ease="linear"),
    K(0.12, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, 0, 0), head=(-20, 0, 0), L=(-0.1, 0.05, -0.55, 0.5),
              lw=(0, 0, -70), R=(0.05, 0.0, -0.6, 0.52), rw=(-40, 0, 0), feet=stand(0.62)), ease="linear",
      fx=[FX("burst", anchor="hand_r", size=0.6, count=4, dur=0.3, color="main", motif="ink")]),
    K(0.12, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, -2, 0), head=(-20, -2, 0), L=(-0.1, 0.05, -0.55, 0.5),
              lw=(0, 0, -70), R=(0.2, -0.02, -0.55, 0.48), rw=(-40, 0, 0), feet=stand(0.62)), ease="linear"),
], loop=True, mask="upper", notes="Body tell (upper body loop): the notebook open at his chest, the quill scribbling "
                                  "fast - his next cast here Builds."), role="overlay")

# The lion form (F, 20 s): his body works the clockwork lion built round him.
LION_SWIPE = Extra("LionSwipe", Clip([
    K(0.14, S(lt=(-8, 16, 0), lt_p=(0, -0.5, 0), ut=(-4, 24, 0), head=(6, 0, 0), R=(0.6, 0.6, -0.55, 0.95),
              rw=(60, 0, 0), L=(-0.5, 0.15, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.0)), ease="out"),
    K(0.09, S(lt=(-16, -16, 0), lt_p=(0, -0.6, 0), ut=(-10, -26, 0), head=(8, 0, 0), R=(0.1, -0.3, -0.95, 0.95),
              rw=(60, 0, 0), L=(-0.5, 0.15, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.0)),
      snap=0.2, hit=True, tier="Light",
      fx=[FX("slash", anchor="root", radius=15, arc=160, tilt=-40, spin=1, width=2.4, dur=0.3, color="second",
             particles=True)]),
    K(0.14, S(lt=(-8, -16, 0), lt_p=(0, -0.5, 0), ut=(-4, -24, 0), L=(-0.6, 0.6, -0.55, 0.95), lw=(60, 0, 0),
              R=(0.3, -0.1, -0.85, 0.85), rw=(60, 0, 0), feet=wide(1.0)), ease="out"),
    K(0.09, S(lt=(-16, 16, 0), lt_p=(0, -0.6, 0), ut=(-10, 26, 0), head=(8, 0, 0), L=(-0.1, -0.3, -0.95, 0.95),
              lw=(60, 0, 0), R=(0.3, -0.1, -0.85, 0.85), rw=(60, 0, 0), feet=wide(1.0)),
      snap=0.2, hit=True, tier="Medium",
      fx=[FX("slash", anchor="root", radius=15, arc=160, tilt=40, spin=-1, width=2.4, dur=0.3, color="second",
             particles=True)]),
    K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.5, 0.0, -0.7, 0.85),
             rw=(60, 0, 0), L=(-0.5, 0.0, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.0)), ease="inout", hold=0.08),
    K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.3, -0.6, -0.4, 0.8),
             L=(-0.3, -0.6, -0.4, 0.8), feet=wide(1.0)), ease="inout"),
], notes="Lion form M1: the right paw swipes down across, then the left (15 studs)."), role="form", key="F",
    strike=strike("cone", knock="back", power=4, reach=15, angle=120))

LION_POUNCE = Extra("LionPounce", Clip([
    # coiled low, both paws raised, the tail of copper springs lashing
    K(0.18, S(lt=(-30, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.45, 0.5, -0.55, 0.8),
              rw=(60, 0, 0), L=(-0.45, 0.5, -0.55, 0.8), lw=(60, 0, 0), feet=squat(1.0)), ease="out", hold=0.12,
      tremble=1.6, sfx=["leonardo/lion_roar"]),
    # launched: stretched out flat, paws reaching
    K(0.14, S(lt=(-55, 0, 0), lt_p=(0, 1.6, 0), ut=(-6, 0, 0), head=(30, 0, 0), R=(0.3, 0.3, -0.95, 0.95),
              rw=(60, 0, 0), L=(-0.3, 0.3, -0.95, 0.95), lw=(60, 0, 0), legs=DIVE_AIR, air=True), ease="out",
      mark="VFX_Jump",
      fx=[FX("trail", anchor="root", dur=0.6, width=5.0, afterimages=3, color="second")]),
    K(0.24, S(lt=(-40, 0, 0), lt_p=(0, 1.9, 0), ut=(-6, 0, 0), head=(26, 0, 0), R=(0.35, 0.45, -0.85, 0.95),
              rw=(60, 0, 0), L=(-0.35, 0.45, -0.85, 0.95), lw=(60, 0, 0), legs=DIVE_AIR, air=True), ease="inout"),
    # both paws slam down on them (knockdown)
    K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.3, -0.55, -0.8, 0.95),
             rw=(60, 0, 0), L=(-0.3, -0.55, -0.8, 0.95), lw=(60, 0, 0), feet=squat(1.0)),
      snap=0.15, hit=True, tier="Heavy", mark=["VFX_Impact", "Land"],
      fx=[FX("ring", anchor="feet", radius=8, width=2.4, count=2, dur=0.6, color="second"),
          FX("debris", anchor="feet", count=16, size=2.0, dur=1.0, color="second"),
          FX("shake", intensity=0.7, dur=0.3)]),
    K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.5, 0.0, -0.7, 0.85),
             rw=(60, 0, 0), L=(-0.5, 0.0, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.1)), ease="inout", hold=0.15),
], notes="Lion form Z: coiled low, a 40-stud pounce, both paws slam down (knockdown 0.6 s)."), role="form", key="F",
    strike=strike("circle", knock="down", power=6, radius=8), motion=leap("VFX_Jump", "VFX_Impact", 40, 6))

LION_ROAR = Extra("LionRoar", Clip([
    # rears up on its hind legs, claws high, head thrown back
    K(0.24, S(lt=(18, 0, 0), lt_p=(0, 0.0, 0), ut=(18, 0, 0), head=(24, 0, 0), R=(0.85, 0.75, -0.1, 0.95),
              rw=(60, 0, 0), L=(-0.85, 0.75, -0.1, 0.95), lw=(60, 0, 0), feet=tiptoe(0.6)), ease="out", hold=0.3,
      tremble=2.0),
    # crashes down roaring: a 20-stud cone of sound
    K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.75, 0), ut=(-12, 0, 0), head=(26, 0, 0), R=(0.55, -0.3, -0.8, 0.95),
             rw=(60, 0, 0), L=(-0.55, -0.3, -0.8, 0.95), lw=(60, 0, 0), feet=wide(1.15)),
      snap=0.2, hit=True, tier="Heavy", mark="VFX_Roar", hold=0.2, tremble=1.5, sfx=["leonardo/lion_roar"],
      fx=[FX("cone", anchor="front", length=20, angle=70, dur=0.6, color="second"),
          FX("ring", anchor="front", dist=6, radius=12, width=3.0, dur=0.6, air=True, color="second"),
          FX("shake", intensity=0.8, dur=0.4)]),
    # the mane shaken side to side as the roar rolls on
    K(0.14, S(lt=(-24, 14, 0), lt_p=(0, -0.75, 0), ut=(-10, 10, 0), head=(24, 16, 0), R=(0.55, -0.3, -0.8, 0.95),
              rw=(60, 0, 0), L=(-0.55, -0.3, -0.8, 0.95), lw=(60, 0, 0), feet=wide(1.15)), ease="inout"),
    K(0.14, S(lt=(-24, -14, 0), lt_p=(0, -0.75, 0), ut=(-10, -10, 0), head=(24, -16, 0), R=(0.55, -0.3, -0.8, 0.95),
              rw=(60, 0, 0), L=(-0.55, -0.3, -0.8, 0.95), lw=(60, 0, 0), feet=wide(1.15)), ease="inout"),
    K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.5, 0.0, -0.7, 0.85),
             rw=(60, 0, 0), L=(-0.5, 0.0, -0.7, 0.85), lw=(60, 0, 0), feet=wide(1.1)), ease="inout"),
], notes="Lion form X: it rears up on its hind legs and crashes down roaring (20 studs, knockback 20)."),
    role="form", key="F", strike=strike("cone", knock="back", power=20, reach=20, angle=70))

# The driver's seat (X Build's car and C Build's ornithopter): low, a hand on each crank, pumping them in turn.
PILOT = Extra("Pilot", Clip([
    K(0, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-14, 0, 0), head=(22, 0, 0), R=(0.3, -0.1, -0.85, 0.7),
           rw=(0, 0, -90), L=(-0.3, -0.4, -0.75, 0.6), lw=(0, 0, 90), feet=squat(0.9))),
    K(0.22, S(lt=(-26, 8, 0), lt_p=(0, -0.82, 0), ut=(-14, 6, 0), head=(22, -6, 0), R=(0.3, -0.4, -0.75, 0.6),
              rw=(0, 0, -90), L=(-0.3, -0.1, -0.85, 0.7), lw=(0, 0, 90), feet=squat(0.9)), ease="inout",
      fx=[FX("burst", anchor="hands", size=0.8, count=4, dur=0.3, color="accent", motif="spark")]),
    K(0.22, S(lt=(-26, -8, 0), lt_p=(0, -0.8, 0), ut=(-14, -6, 0), head=(22, 6, 0), R=(0.3, -0.1, -0.85, 0.7),
              rw=(0, 0, -90), L=(-0.3, -0.4, -0.75, 0.6), lw=(0, 0, 90), feet=squat(0.9)), ease="inout"),
], loop=True, notes="Loop while he drives the Carro Armato or flies the ornithopter: low in the seat, pumping the two "
                    "cranks in turn."), role="loop")


KIT = settle_floor(Kit("Leonardo", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
                       extras=[SCRIBBLE, LION_SWIPE, LION_POUNCE, LION_ROAR, PILOT]))
