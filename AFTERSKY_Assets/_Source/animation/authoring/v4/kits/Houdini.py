"""Houdini (Historical Element, mist; bare hands - a handcuff chain on each wrist, a padlock, chalk): the Handcuff King.

  M1   chain patter: a flat right-to-left lash of the right cuff chain, a springing rising lash of the left chain
       across to the left, a rising padlock jab from the hip (pops them up), then a magician's smoke palm (6-stud shove).
  Z    Bess on the Trunk: the padlock whirled overhead on its chain and thrown 40 studs, then three claps - the third
       above his head - and he swaps away in a curtain of smoke, arriving arms flung wide, then a hand on his heart.
       Hold: just the three claps and the swap.
  X    The Mirror Cuffs: wrists raised to show the cuffs, snapped apart (escaped), the cuffs twirled on a finger, then
       a full-turn discus throw in a slow arc; two hand-over-hand yanks on the chain; he tips an imaginary hat.
  C    Walking Through a Brick Wall: he scoops the bricks up out of the ground, mimes pressing his palms on the wall,
       turns sideways and slips through it (untargetable), turns back out, and snaps his fingers over his shoulder
       to topple it, then dusts off his hands.
  V    Overboard Box: kneels and chalks a square, stands and points up into the spotlight, hammers his fist down as the
       crate slams, snaps his fingers to swap inside, crouches crammed in the box, bursts out in a star jump (the
       15-stud chain blast), lands and puts a finger to his lips.
  F    Rosabelle, Believe: arms raised to the crowd, swept down as the red curtain falls (50 studs); arms bound, he
       leaps and half-flips into the water torture cell and hangs upside down, wriggling; the arms burst free, he
       flips down, swaps three times striking from behind (chop, palm, rising double palm), then the cell bursts
       around him in a 20-stud wave and he presents himself to the applause.
  Awaken  The Handcuff King: bound and head bowed, he contorts side to side and hunches, then bursts free with arms
       flung up (the change, the chain halo), snatches the falling cuffs and pirouettes twirling them overhead, then a
       rolling-hand flourish into a deep showman's bow.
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


def upside(ltx=0.0, utx=0.0):
    """Head pitch that keeps the head in line with the body while a -180 flip holds him upside down (the auto head
    stabiliser would otherwise crank it 70 degrees)."""
    a = ltx + utx - 180.0
    a = (a + 180.0) % 360.0 - 180.0
    return 0.4125 * a


# ---- recurring stances ----------------------------------------------------------------------------------------------
# his guard: wrists together at the chest as if still cuffed, a boxer's crouch, ready to slip anything
GUARD = S(lt=(-6, 10, 0), lt_p=(0, -0.35, 0), ut=(-4, 6, 0), head=(-4, 0, 0), R=(-0.12, 0.0, -0.6, 0.5),
          L=(0.12, 0.0, -0.6, 0.5), rw=(0, 0, 20), lw=(0, 0, -20), feet=lunge("L", 0.8))
STRAIT = dict(R=(-0.5, -0.1, -0.4, 0.42), L=(0.5, 0.0, -0.4, 0.42))        # arms hugged round him: the straitjacket
STRAIGHT_LEGS = {"RightUpperLeg": (0, 0, 2), "RightLowerLeg": (0, 0, 0), "RightFoot": (0, 0, 0),
                 "LeftUpperLeg": (0, 0, -2), "LeftLowerLeg": (0, 0, 0), "LeftFoot": (0, 0, 0)}

# =========================================================================================== M1: Chain patter
M1 = [
    # 1. the right cuff chain lashed flat from right to left (10 studs)
    Clip([
        K(0.13, S(lt=(2, -34, 0), lt_p=(0, -0.45, 0), ut=(0, -20, 0), R=(0.9, 0.1, -0.3, 1), rw=(0, 0, -30),
                  L=(0.1, 0.0, -0.55, 0.5), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-10, 34, 0), lt_p=(0, -0.6, 0), ut=(-4, 22, 0), head=(4, 0, 0), R=(-0.6, 0.1, -0.75, 1),
                  rw=(0, 0, 30), L=(0.15, -0.1, -0.5, 0.5), feet=lunge("L", 1.3)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=6, spin=1, width=0.9, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=1.2, count=10, dur=0.35, color="accent", motif="spark")]),
        K(0.16, S(lt=(-6, 30, 0), lt_p=(0, -0.55, 0), ut=(-2, 18, 0), R=(-0.55, 0.0, -0.7, 0.95), rw=(0, 0, 20),
                  L=(0.15, -0.1, -0.5, 0.5), feet=lunge("L", 1.25)), hold=0.08),
    ], notes="The right cuff chain lashed flat from right to left; 10 studs."),
    # 2. crouched low with the left chain at his right hip, he springs up and lashes it rising across to the left
    Clip([
        K(0.13, S(lt=(-14, -30, 0), lt_p=(0, -0.75, 0), ut=(-8, -20, 0), head=(6, 10, 0), L=(0.55, -0.45, -0.55, 0.9),
                  lw=(0, 0, 30), R=(0.35, -0.3, -0.4, 0.5), feet=squat(0.9)), tremble=1.0),
        K(0.1, S(lt=(6, 30, 0), lt_p=(0, 0.9, 0), ut=(8, 20, 0), head=(-6, 0, 0), L=(-0.75, 0.65, -0.4, 1),
                 lw=(0, 0, -30), R=(0.5, -0.2, -0.4, 0.6), feet=air(0.5, 0.6), air=True),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=-50, spin=1, width=0.9, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=1.4, count=12, dur=0.4, color="accent", motif="spark")]),
        K(0.16, S(lt=(-6, 24, 0), lt_p=(0, -0.55, 0), ut=(-2, 16, 0), L=(-0.7, 0.5, -0.4, 0.95), lw=(0, 0, -20),
                  R=(0.45, -0.25, -0.4, 0.55), feet=lunge("L", 1.1)), ease="in", hold=0.08),
    ], notes="Crouched with the left chain at his right hip, he springs up and lashes it rising across to the left."),
    # 3. the padlock in his fist, drawn to the hip low, then a rising jab (pops them up)
    Clip([
        K(0.13, S(lt=(-18, -16, 0), lt_p=(0, -0.8, 0), ut=(-8, -12, 0), head=(6, 0, 0), R=(0.3, -0.55, -0.2, 0.5),
                  L=(-0.1, 0.1, -0.55, 0.5), feet=lunge("R", 1.2)), tremble=1.2),
        K(0.08, S(lt=(10, 16, 0), lt_p=(0, -0.3, 0), ut=(10, 12, 0), head=(-8, 0, 0), R=(0.05, 0.6, -0.8, 1),
                  rw=(-20, 0, 0), L=(-0.3, -0.2, -0.5, 0.55), feet=lunge("R", 1.05)),
          snap=0.22, hitstop=0.08, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.4, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=5, radius=6, width=1.0, dur=0.35, air=True, color="main")]),
        K(0.16, S(lt=(6, 14, 0), lt_p=(0, -0.35, 0), ut=(8, 10, 0), R=(0.05, 0.55, -0.75, 0.95), rw=(-10, 0, 0),
                  L=(-0.3, -0.2, -0.5, 0.55), feet=lunge("R", 1.05)), hold=0.08),
    ], notes="A rising padlock jab from the hip that pops them up."),
    # 4. hands together like a magician, then the left palm shoved out in a puff of lilac smoke (6 studs)
    Clip([
        K(0.16, S(lt=(6, -10, 0), lt_p=(0, -0.5, 0), ut=(6, -8, 0), head=(-4, 0, 0), R=(-0.1, 0.25, -0.5, 0.45),
                  L=(0.1, 0.25, -0.5, 0.45), rw=(-20, 0, 0), lw=(-20, 0, 0), feet=lunge("L", 1.0)),
          hold=0.06, tremble=1.0, fx=[FX("charge", anchor="hands", size=1.6, dur=0.3, color="main")]),
        K(0.09, S(lt=(-24, 14, 0), lt_p=(0, -0.75, 0), ut=(-10, 10, 0), head=(8, 0, 0), L=(0.05, 0.05, -1, 1),
                  lw=(-80, 0, 0), R=(0.75, 0.6, -0.2, 0.9), rw=(0, 0, -40), feet=lunge("L", 1.5)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=5, size=3.0, count=30, dur=0.7, color="main", motif="smoke"),
              FX("cone", anchor="front", length=14, angle=50, dur=0.45, color="main"),
              FX("ring", anchor="front", dist=4, radius=7, width=1.4, dur=0.5, air=True, color="second"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(-18, 14, 0), lt_p=(0, -0.7, 0), ut=(-8, 10, 0), L=(0.05, 0.05, -0.95, 0.95), lw=(-70, 0, 0),
                 R=(0.7, 0.55, -0.2, 0.85), rw=(0, 0, -30), feet=lunge("L", 1.45)), hold=0.22),
    ], notes="Hands together like a magician, then the left palm shoved out in a puff of lilac smoke; 6 studs."),
]

# =========================================================================================== Z: Bess on the Trunk
Z = Move(
    tap=Clip([
        # the padlock whirled overhead on its chain
        K(0.2, S(lt=(4, -10, 0), lt_p=(0, -0.4, 0), ut=(6, -6, 0), head=(6, 0, 0), R=(0.4, 0.9, -0.2, 0.95),
                 rw=(0, 0, -20), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.9)), ease="out",
          fx=[FX("cyclone", anchor="root", radius=8, height=10, dur=0.7, color="main")]),
        K(0.12, S(lt=(4, 4, 0), lt_p=(0, -0.4, 0), ut=(6, 4, 0), head=(6, 0, 0), R=(-0.3, 0.9, -0.4, 0.95),
                  rw=(0, 0, 20), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.9)), ease="linear"),
        K(0.12, S(lt=(6, -16, 0), lt_p=(0, -0.45, 0), ut=(8, -10, 0), head=(6, 0, 0), R=(0.55, 0.8, -0.1, 0.95),
                  rw=(0, 0, -20), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 1.0)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.4, color="accent", motif="spark")]),
        # thrown: the padlock on its gold chain, 40 studs - it clicks shut on whatever it hits
        K(0.09, S(lt=(-20, 8, 0), lt_p=(0, -0.65, 0), ut=(-8, 6, 0), head=(6, 0, 0), R=(0.1, 0.15, -1, 1),
                  rw=(-50, 0, 0), L=(-0.5, -0.3, -0.2, 0.6), feet=lunge("L", 1.45)), snap=0.2, mark="Release",
          hit=(0.35, 0.5),
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=40, speed=110, trail=True, impact=True,
                 color="accent"),
              FX("tether", anchor="hand_r", dist=40, width=0.8, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=40, size=2.4, count=18, dur=0.7, color="accent", motif="spark",
                 delay=0.36)]),
        # arms open wide, palms facing, waiting for the drumroll
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.75, 0.35, -0.5, 0.9),
                  L=(-0.75, 0.35, -0.5, 0.9), feet=stand(0.7)), ease="inout", label="gather", hold=0.25, tremble=1.0,
          fx=[FX("charge", anchor="hands", size=1.8, dur=0.5, color="main")]),
        # CLAP...
        K(0.08, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), R=(-0.08, 0.25, -0.75, 0.7),
                  L=(0.08, 0.25, -0.75, 0.7), feet=stand(0.7)), snap=0.1, label="release",
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.35, color="accent", motif="spark"),
              FX("ring", anchor="hands", radius=6, width=0.8, dur=0.35, air=True, color="main")]),
        K(0.1, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), R=(0.6, 0.45, -0.5, 0.85),
                 L=(-0.6, 0.45, -0.5, 0.85), feet=stand(0.7)), ease="out"),
        # ...CLAP...
        K(0.07, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), R=(-0.08, 0.5, -0.65, 0.75),
                  L=(0.08, 0.5, -0.65, 0.75), feet=stand(0.7)), snap=0.1,
          fx=[FX("burst", anchor="hands", size=1.4, count=12, dur=0.35, color="accent", motif="spark"),
              FX("ring", anchor="hands", radius=8, width=0.9, dur=0.35, air=True, color="main")]),
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), R=(0.6, 0.75, -0.35, 0.9),
                 L=(-0.6, 0.75, -0.35, 0.9), feet=tiptoe(0.55)), ease="out"),
        # ...CLAP above his head: the curtain flickers and he is gone
        K(0.08, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(-0.05, 0.95, -0.3, 0.95),
                  L=(0.05, 0.95, -0.3, 0.95), feet=tiptoe(0.5)), snap=0.2, mark=["Teleport", "VFX_Swap"],
          fx=[FX("pillar", anchor="feet", radius=5, height=30, dur=0.5, color="second"),
              FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
              FX("flash", intensity=0.3, dur=0.12, color="second")]),
        # ...and here he is: arms flung wide - ta-da!
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.85, 0.55, -0.25, 1),
                  rw=(0, 0, -40), L=(-0.85, 0.55, -0.25, 1), lw=(0, 0, 40), feet=lunge("L", 0.8)),
          snap=0.2, hitstop=0.12, hit=True, mark="VFX_Appear",
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=0.9, color="main", motif="smoke"),
              FX("ring", anchor="feet", radius=10, width=2.0, dur=0.6, color="second"),
              FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="accent", motif="star", delay=0.05)]),
        # a hand on his heart, a little nod to the crowd
        K(0.3, S(lt=(-14, 6, 0), lt_p=(0, -0.35, 0), ut=(-8, 4, 0), head=(-10, 0, 0), R=(-0.3, 0.15, -0.45, 0.42),
                 rw=(-20, 0, 0), L=(-0.8, 0.2, -0.3, 0.95), lw=(0, 0, 40), feet=lunge("L", 0.8)), ease="inout",
          hold=0.5, fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="main", motif="smoke")]),
    ], notes="The padlock whirled overhead and thrown 40 studs, three claps (the last overhead), swap: ta-da, a nod."),
    strike=strike("point", knock="none", power=6, at="Release", radius=5, centre=40),
    motion=teleport("Teleport", 40),
    hold_fx=[FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="accent", motif="spark"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: The Mirror Cuffs
X = Move(
    tap=Clip([
        # wrists raised high to show the crowd the famous cuffs
        K(0.24, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(-0.1, 0.9, -0.3, 0.85),
                  L=(0.1, 0.9, -0.3, 0.85), feet=tiptoe(0.5)), ease="inout", hold=0.15,
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="accent", motif="spark")]),
        # snapped apart: escaped
        K(0.1, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(8, 0, 0), R=(0.9, 0.45, -0.2, 1),
                 rw=(0, 0, -30), L=(-0.9, 0.45, -0.2, 1), lw=(0, 0, 30), feet=stand(0.7)), snap=0.2, hitstop=0.06,
          fx=[FX("burst", anchor="hands", size=1.8, count=18, dur=0.5, color="accent", motif="spark"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # the cuffs twirled on one finger beside his face, other hand on the hip
        K(0.24, S(lt=(2, -10, 0), lt_p=(0, -0.3, 0), ut=(4, -6, 0), head=(4, 0, -8), R=(0.35, 0.55, -0.4, 0.6),
                  L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.8)), ease="inout", hold=0.3,
          fx=[FX("ring", anchor="hand_r", radius=6, width=0.8, dur=0.5, air=True, color="accent")]),
        # coiled for a discus throw, the cuffs low and wide
        K(0.2, S(lt=(-6, -50, 0), lt_p=(0, -0.65, 0), ut=(-4, -26, 0), head=(0, 20, 0), R=(0.9, -0.15, -0.1, 0.95),
                 L=(-0.3, 0.1, -0.5, 0.5), feet=lunge("L", 1.2)), ease="out", label="gather", hold=0.25,
          tremble=1.2, fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.5, color="accent")]),
        # a full turn and LET FLY: the cuffs arc 40 studs and snap shut with a click
        K(0.3, S(lt=(-14, 30, 0), lt_p=(0, -0.65, 0), ut=(-6, 20, 0), head=(6, 0, 0), R=(-0.5, 0.05, -0.85, 1),
                 rw=(-40, 0, 0), L=(-0.6, -0.2, -0.3, 0.7), feet=lunge("L", 1.45)),
          spin=360, ease="in", label="release", mark="Release", hit=(0.45, 0.6),
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=40, speed=80, lob=True, trail=True, impact=True,
                 color="accent"),
              FX("slash", anchor="root", radius=8, arc=300, tilt=4, spin=1, width=1.0, dur=0.3, color="main",
                 delay=-0.2),
              FX("burst", anchor="front", dist=40, size=2.6, count=22, dur=0.7, color="accent", motif="spark",
                 delay=0.45)]),
        # the yank: reach for the chain...
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), R=(0.05, 0.2, -0.95, 1),
                  L=(-0.05, 0.25, -0.9, 1), feet=lunge("L", 1.3)), ease="out"),
        # ...hand over hand, hauling them 10 studs
        K(0.1, S(lt=(14, -10, 0), lt_p=(0, -0.6, 0), ut=(10, -6, 0), R=(0.3, -0.1, -0.35, 0.45),
                 L=(-0.05, 0.25, -0.9, 1), feet=lunge("L", 1.2)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("tether", anchor="hand_r", dist=20, width=1.2, hand=True, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=10, size=1.6, count=12, dur=0.5, color="main", motif="smoke")]),
        K(0.12, S(lt=(18, 10, 0), lt_p=(0, -0.6, 0), ut=(12, 6, 0), R=(0.05, 0.25, -0.9, 1),
                  L=(-0.3, -0.1, -0.35, 0.45), feet=lunge("L", 1.1)), snap=0.15,
          fx=[FX("tether", anchor="hand_l", dist=12, width=1.2, dur=0.4, color="main")]),
        # he tips an imaginary hat
        K(0.3, S(lt=(2, 10, 0), lt_p=(0, -0.25, 0), ut=(4, 6, 0), head=(-6, 0, 8), R=(0.15, 0.75, -0.3, 0.55),
                 rw=(-30, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.75)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="front", dist=12, size=2.0, count=14, dur=1.4, color="main", motif="smoke")]),
    ], notes="Shows the cuffs, snaps them apart, twirls them, a full-turn discus throw; two yanks; tips his hat."),
    strike=strike("point", knock="pull", power=10, at="Release", radius=6, centre=40),
    hold_fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.4, loop=True, color="accent"),
             FX("burst", anchor="hand_r", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="spark")],
)

# =========================================================================================== C: Walking Through a Brick Wall
C = Move(
    tap=Clip([
        # he scoops the bricks up out of the ground...
        K(0.22, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-6, 0, 0), R=(0.45, -0.75, -0.5, 0.95),
                  rw=(60, 0, 0), L=(-0.45, -0.75, -0.5, 0.95), lw=(60, 0, 0), feet=wide(1.0)), ease="out"),
        # ...and lifts them: the wall stacks itself in front of him
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.45, 0.8, -0.4, 1),
                 rw=(60, 0, 0), L=(-0.45, 0.8, -0.4, 1), lw=(60, 0, 0), feet=wide(0.9)), ease="inout", hold=0.15,
          mark="VFX_Wall",
          fx=[FX("hero", shape="wall", anchor="front", dist=6, size=14, strike=0.3, dur=5.0, color="main",
                 color2="second"),
              FX("debris", anchor="front", dist=6, count=16, size=1.8, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=0.8, color="second", motif="rock")]),
        # the mime: palms flat on the wall, head cocked
        K(0.2, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(0, 0, 10), R=(0.25, 0.3, -0.75, 0.8),
                 rw=(-80, 0, 0), L=(-0.25, 0.15, -0.75, 0.8), lw=(-80, 0, 0), feet=stand(0.7)), ease="out",
          hold=0.2),
        K(0.2, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(0, 0, -10), R=(0.3, 0.0, -0.75, 0.8),
                 rw=(-80, 0, 0), L=(-0.2, 0.4, -0.75, 0.8), lw=(-80, 0, 0), feet=stand(0.7)), ease="out",
          label="gather", hold=0.2, tremble=0.8,
          fx=[FX("burst", anchor="hands", size=1.2, count=8, dur=0.5, color="main", motif="smoke")]),
        # sideways, arms tucked, he slips into the bricks
        K(0.18, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), head=(0, 60, 0), R=(-0.3, 0.1, -0.45, 0.42),
                  L=(0.3, -0.1, -0.4, 0.42), feet=stand(0.5)), spin=-90, ease="out", label="release",
          mark=["VFX_Through", "IFrameStart"],
          fx=[FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="main", motif="smoke"),
              FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=5, color="main")]),
        K(0.3, S(lt=(-2, 0, 8), lt_p=(0, -0.35, 0), ut=(2, 0, -10), head=(0, 64, 0), R=(-0.3, 0.1, -0.45, 0.42),
                 L=(0.3, -0.1, -0.4, 0.42), feet=stand(0.5)), ease="linear",
          fx=[FX("burst", anchor="root", size=2.6, count=20, dur=0.7, color="second", motif="rock")]),
        # out the far side, turning back to face front with a flourish
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.8, 0.3, -0.4, 0.95),
                  rw=(0, 0, -30), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.7)), spin=90, ease="out",
          mark=["VFX_Out", "IFrameEnd"],
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="main", motif="smoke")]),
        # a snap of the fingers over his shoulder: the wall topples (knockdown)
        K(0.1, S(lt=(2, 24, 0), lt_p=(0, -0.35, 0), ut=(4, 16, 0), head=(0, -30, 0), R=(-0.1, 0.6, -0.5, 0.6),
                 rw=(-30, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.7)), snap=0.2, hitstop=0.16, hit=True,
          fx=[FX("debris", anchor="front", dist=8, count=24, size=2.4, dur=1.4, color="main"),
              FX("burst", anchor="front", dist=8, size=4.0, count=34, dur=1.0, color="second", motif="rock"),
              FX("ring", anchor="front", dist=8, radius=14, width=2.4, dur=0.7, color="main"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # dusts off his hands
        K(0.16, S(lt=(-6, 6, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-10, 0, 0), R=(-0.1, -0.1, -0.55, 0.5),
                  rw=(-60, 0, 0), L=(0.15, -0.05, -0.55, 0.5), lw=(60, 0, 0), feet=stand(0.7)), ease="inout"),
        K(0.14, S(lt=(-6, 6, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-10, 0, 0), R=(0.05, 0.0, -0.55, 0.5),
                  rw=(60, 0, 0), L=(0.0, -0.1, -0.55, 0.5), lw=(-60, 0, 0), feet=stand(0.7)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="hands", size=1.6, count=14, dur=1.2, color="second", motif="dust")]),
    ], notes="Scoops the wall up out of the ground, mimes pressing on it, slips through sideways, snaps it over."),
    strike=strike("line", knock="down", power=6, reach=14, width=14),
    motion=dash("VFX_Through", "VFX_Out", 10),
    hold_fx=[FX("burst", anchor="root", size=1.2, count=6, dur=0.4, loop=True, color="main", motif="smoke"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: Overboard Box
V = Move(
    tap=Clip([
        # on one knee, the chalk square drawn on the boards: one side...
        K(0.24, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(-16, 0, 0), R=(0.3, -0.75, -0.6, 0.95),
                  rw=(-30, 0, 0), L=(-0.3, -0.5, -0.4, 0.5), feet=kneel("R")), ease="out",
          fx=[FX("zone", anchor="front", dist=40, radius=10, dur=2.4, color="core")]),
        K(0.16, S(lt=(-22, 10, 0), lt_p=(0, -0.9, 0), ut=(-10, 8, 0), head=(-16, 0, 0), R=(-0.35, -0.75, -0.6, 0.95),
                  rw=(-30, 0, 0), L=(-0.3, -0.5, -0.4, 0.5), feet=kneel("R")), ease="inout"),
        # ...then the other
        K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(-16, 0, 0), R=(0.1, -0.7, -0.8, 0.98),
                  rw=(-30, 0, 0), L=(-0.3, -0.5, -0.4, 0.5), feet=kneel("R")), ease="inout",
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.5, color="core", motif="dust")]),
        # up, pointing into the sweeping spotlight
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(16, 0, 0), R=(0.15, 1, -0.2, 1),
                 L=(-0.45, -0.45, -0.3, 0.55), feet=tiptoe(0.5)), ease="inout", label="gather", hold=0.3,
          tremble=0.8,
          fx=[FX("pillar", anchor="front", dist=40, radius=10, height=100, dur=0.8, color="core", sky=True)]),
        # the fist hammers down: the crate SLAMS onto the mark
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.3, -0.6, -0.6, 0.9),
                 L=(-0.6, 0.0, -0.4, 0.8), feet=wide(1.1)), snap=0.2, hitstop=0.2, hit=True, label="release",
          mark=["Release", "Impact"],
          fx=[FX("meteor", dist=40, radius=12, count=11, size=5, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=40, size=5.0, count=40, dur=0.9, color="accent", motif="drop"),
              FX("ring", anchor="front", dist=40, radius=15, width=2.4, dur=0.7, color="main"),
              FX("shake", intensity=0.8, dur=0.4)]),
        # a snap of the fingers: he swaps into the crate
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.3, 0.45, -0.5, 0.6),
                  L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.7)), snap=0.15, mark=["Teleport", "VFX_Swap"],
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
              FX("flash", intensity=0.25, dur=0.1, color="core")]),
        # crammed inside, knees up, arms round them, straining
        K(0.14, S(lt=(-34, 0, 0), lt_p=(0, -1.0, 0), ut=(-16, 0, 0), head=(-10, 0, 0), feet=squat(0.7), **STRAIT),
          ease="out", hold=0.25, tremble=2.4),
        # BURST: a star jump out of the splitting crate - nails popping, the 15-stud chain blast
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.9, 0.5, -0.05, 1),
                  rw=(0, 0, -30), L=(-0.9, 0.5, -0.05, 1), lw=(0, 0, 30), legs=STAR_AIR, air=True),
          snap=0.2, hitstop=0.18, hit=True, mark="VFX_Burst",
          fx=[FX("ring", anchor="feet", radius=15, width=3.0, count=2, dur=0.7, color="main"),
              FX("burst", anchor="root", size=5.0, count=46, dur=0.9, color="accent", motif="spark"),
              FX("debris", anchor="feet", count=22, size=2.2, dur=1.4, color="main"),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, 0.8, 0), ut=(4, 0, 0), R=(0.8, 0.2, -0.3, 0.95), L=(-0.8, 0.2, -0.3, 0.95),
                 feet=air(0.5, 0.4), air=True), ease="in"),
        # lands and spreads his hands: nothing up my sleeves
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), R=(0.7, -0.1, -0.5, 0.9), rw=(60, 0, 0),
                 L=(-0.7, -0.1, -0.5, 0.9), lw=(60, 0, 0), feet=wide(1.0)), ease="in", snap=0.12, mark="Land",
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=0.6, color="accent", motif="drop")]),
        # a finger to his lips: a magician never tells
        K(0.3, S(lt=(-4, 12, 0), lt_p=(0, -0.3, 0), ut=(-2, 8, 0), head=(-4, 0, 10), R=(-0.1, 0.55, -0.45, 0.36),
                 rw=(-20, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.75)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="main", motif="smoke")]),
    ], notes="Chalks the square, points into the spotlight, hammers down the crate, swaps in, bursts out in a star."),
    strike=strike("circle", knock="down", power=8, at="Impact", radius=15, centre=40),
    motion=teleport("Teleport", 40),
    hold_fx=[FX("zone", anchor="front", dist=40, radius=10, dur=0.4, loop=True, color="core"),
             FX("burst", anchor="hand_r", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="spark")],
)

# =========================================================================================== F: Rosabelle, Believe
F = Move(
    tap=Clip([
        # ladies and gentlemen: arms raised to the crowd
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.6, 0.8, -0.2, 1),
                 L=(-0.6, 0.8, -0.2, 1), feet=tiptoe(0.5)), ease="inout", hold=0.25, tremble=1.0,
          fx=[FX("darken", intensity=0.6, dur=8.5),
              FX("rays", anchor="feet", radius=50, count=8, height=160, dur=2.0, color="accent"),
              FX("charge", anchor="root", size=3.6, dur=0.7, color="second")]),
        # swept down and crossed: the red curtain falls round 50 studs
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(-0.5, -0.6, -0.5, 0.95),
                  L=(0.5, -0.6, -0.5, 0.95), feet=wide(1.0)), ease="in", snap=0.15, hitstop=0.15, hold=0.35,
          mark="VFX_Curtain",
          fx=[FX("field", anchor="feet", radius=50, dur=5.0, color="second"),
              FX("ring", anchor="feet", radius=50, width=6.0, count=3, dur=1.0, color="second"),
              FX("burst", anchor="root", size=4.0, count=34, dur=1.0, color="main", motif="smoke"),
              FX("flash", intensity=0.4, dur=0.15, color="second"),
              FX("shake", intensity=0.6, dur=0.4)]),
        # bound: arms hugged round him, he crouches...
        K(0.16, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), feet=squat(0.8), **STRAIT), ease="out"),
        # ...leaps...
        K(0.16, S(lt=(-6, 0, 0), lt_p=(0, 1.6, 0), ut=(-4, 0, 0), feet=air(0.3, 0.3), air=True, **STRAIT),
          ease="out"),
        # ...and half-flips into the water torture cell: hanging upside down by the ankles
        K(0.36, S(lt=(4, 0, 0), lt_p=(0, 1.8, 0), head=(upside(4), 0, 0), legs=STRAIGHT_LEGS, air=True, **STRAIT),
          flip=-180, ease="out", mark=["VFX_Cell", "IFrameStart"],
          fx=[FX("hero", shape="cage", anchor="feet", dist=0, size=16, strike=3.6, dur=5.0, color="accent",
                 color2="second"),
              FX("pillar", anchor="feet", radius=7, height=40, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="accent", motif="drop")]),
        # he wriggles in the water
        K(0.3, S(lt=(6, 0, 12), lt_p=(0, 1.8, 0), ut=(4, 0, -14), head=(upside(6, 4), 0, 0),
                 legs={"RightUpperLeg": (8, 0, 2), "RightLowerLeg": (-12, 0, 0), "LeftUpperLeg": (-4, 0, -2),
                       "LeftLowerLeg": (0, 0, 0)}, air=True, **STRAIT), ease="inout", hold=0.12, tremble=2.4,
          fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.6, color="accent", motif="bubble")]),
        K(0.3, S(lt=(6, 0, -12), lt_p=(0, 1.8, 0), ut=(4, 0, 14), head=(upside(6, 4), 0, 0),
                 legs={"RightUpperLeg": (-4, 0, 2), "RightLowerLeg": (0, 0, 0), "LeftUpperLeg": (8, 0, -2),
                       "LeftLowerLeg": (-12, 0, 0)}, air=True, **STRAIT), ease="inout", hold=0.12, tremble=2.4,
          fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.6, color="accent", motif="bubble")]),
        K(0.24, S(lt=(16, 0, 0), lt_p=(0, 1.7, 0), ut=(10, 0, 0), head=(upside(16, 10), 0, 0), legs=STRAIGHT_LEGS,
                  air=True, **STRAIT), ease="inout", hold=0.15, tremble=3.0),
        # the arms burst free
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, 1.8, 0), ut=(-4, 0, 0), head=(upside(4, -4), 0, 0), R=(0.9, 0.25, -0.2, 1),
                 rw=(0, 0, -30), L=(-0.9, 0.25, -0.2, 1), lw=(0, 0, 30), legs=STRAIGHT_LEGS, air=True),
          snap=0.2, hitstop=0.15, mark=["IFrameEnd", "VFX_Escape"],
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="accent", motif="drop"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # flips down out of the cell
        K(0.32, S(lt=(-6, 0, 0), lt_p=(0, 1.4, 0), ut=(-4, 0, 0), R=(0.8, 0.3, -0.3, 0.95), L=(-0.8, 0.3, -0.3, 0.95),
                  feet=air(0.5, 0.5), air=True), flip=180, ease="inout",
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=0.7, color="main", motif="smoke")]),
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), R=(0.7, 0.0, -0.5, 0.9), L=(-0.7, 0.0, -0.5, 0.9),
                  feet=squat(0.95)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=12, width=1.8, dur=0.5, color="main")]),
        # swap one: out of the smoke behind them - a knife-hand chop
        K(0.1, S(lt=(6, -24, 0), lt_p=(0, -0.45, 0), ut=(6, -14, 0), R=(0.35, 0.8, 0.0, 0.9), rw=(0, 0, -60),
                 L=(-0.2, 0.0, -0.5, 0.5), feet=lunge("L", 1.1)), ease="out", mark="VFX_Swap1",
          fx=[FX("burst", anchor="root", size=3.4, count=30, dur=0.6, color="main", motif="smoke"),
              FX("pillar", anchor="feet", radius=4, height=40, dur=0.5, color="accent")]),
        K(0.08, S(lt=(-26, 10, 0), lt_p=(0, -0.75, 0), ut=(-10, 6, 0), head=(10, 0, 0), R=(0.1, -0.25, -1, 1),
                  rw=(0, 0, -60), L=(-0.2, 0.0, -0.5, 0.5), feet=lunge("L", 1.45)), snap=0.2, hitstop=0.08, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=80, spin=-1, width=1.0, dur=0.2, color="main",
                 particles=True)]),
        # swap two: a palm strike
        K(0.1, S(lt=(4, 30, 0), lt_p=(0, -0.45, 0), ut=(4, 18, 0), L=(-0.35, 0.35, -0.1, 0.45), lw=(-60, 0, 0),
                 R=(0.2, 0.0, -0.5, 0.5), feet=lunge("L", 1.0)), ease="out", mark="VFX_Swap2",
          fx=[FX("burst", anchor="root", size=3.4, count=30, dur=0.6, color="main", motif="smoke"),
              FX("pillar", anchor="feet", radius=4, height=40, dur=0.5, color="accent")]),
        K(0.08, S(lt=(-22, -14, 0), lt_p=(0, -0.7, 0), ut=(-8, -10, 0), head=(10, 0, 0), L=(0.05, 0.1, -1, 1),
                  lw=(-80, 0, 0), R=(0.3, -0.1, -0.4, 0.5), feet=lunge("L", 1.4)), snap=0.2, hitstop=0.08, hit=True,
          fx=[FX("burst", anchor="front", dist=5, size=2.4, count=20, dur=0.5, color="main", motif="smoke")]),
        # swap three: a rising double palm
        K(0.1, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), R=(0.2, -0.6, -0.5, 0.75), rw=(60, 0, 0),
                 L=(-0.2, -0.6, -0.5, 0.75), lw=(60, 0, 0), feet=squat(1.0)), ease="out", mark="VFX_Swap3",
          fx=[FX("burst", anchor="root", size=3.4, count=30, dur=0.6, color="main", motif="smoke"),
              FX("pillar", anchor="feet", radius=4, height=40, dur=0.5, color="accent")]),
        K(0.08, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.2, 0.8, -0.6, 1),
                  rw=(-40, 0, 0), L=(-0.2, 0.8, -0.6, 1), lw=(-40, 0, 0), feet=tiptoe(0.55)),
          snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="front", dist=5, size=2.6, count=22, dur=0.5, color="accent", motif="spark")]),
        # back in the cell: bound again for a breath, crouched...
        K(0.24, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-10, 0, 0), feet=squat(0.8), **STRAIT),
          ease="inout", hold=0.2, tremble=2.4,
          fx=[FX("burst", anchor="root", size=3.0, count=26, dur=0.6, color="main", motif="smoke"),
              FX("charge", anchor="root", size=3.4, dur=0.5, color="accent")]),
        # ...and the cell BURSTS: a 20-stud wave
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.8, 0.6, -0.1, 1),
                  rw=(0, 0, -40), L=(-0.8, 0.6, -0.1, 1), lw=(0, 0, 40), feet=tiptoe(0.6)),
          snap=0.2, hitstop=0.25, hit=True, mark=["Impact", "VFX_Wave"],
          fx=[FX("ring", anchor="feet", radius=20, width=5.0, count=3, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=7.0, count=55, dur=1.2, color="accent", motif="drop"),
              FX("cone", anchor="front", length=20, angle=70, dur=0.6, color="accent"),
              FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("shake", intensity=1.1, dur=0.7)]),
        # he presents himself to the applause: arms wide, palms up, chin high
        K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.85, 0.15, -0.45, 1),
                 rw=(70, 0, 0), L=(-0.85, 0.15, -0.45, 1), lw=(70, 0, 0), feet=lunge("L", 0.75)), ease="inout",
          hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=34, dur=2.0, color="second", motif="petal"),
              FX("zone", anchor="feet", radius=20, dur=2.4, color="accent")]),
        K(0.5, GUARD, ease="inout", hold=0.3),
    ], notes="Arms to the crowd, the curtain falls, bound he half-flips into the cell and hangs upside down, bursts "
             "free, flips down, three swaps from behind, the cell bursts in a wave; arms wide to the applause."),
    strike=strike("circle", knock="back", power=15, radius=50),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # bound in chains, feet together, head bowed
    K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(-18, 0, 0), feet=stand(0.3), **STRAIT),
      ease="inout", hold=0.4, tremble=1.0,
      fx=[FX("darken", intensity=0.45, dur=8.0), FX("aura", anchor="root", size=1.6, dur=1.6, color="dark")]),
    # he contorts: one shoulder up, then the other...
    K(0.3, S(lt=(-8, 24, 20), lt_p=(0, -0.4, 0), ut=(-10, 16, -26), head=(-14, 0, 20), feet=stand(0.4), **STRAIT),
      ease="inout", hold=0.15, tremble=2.5),
    K(0.3, S(lt=(-8, -24, -20), lt_p=(0, -0.4, 0), ut=(-10, -16, 26), head=(-14, 0, -20), feet=stand(0.4), **STRAIT),
      ease="inout", hold=0.15, tremble=2.5),
    # ...hunches double, straining
    K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -0.6, 0), ut=(-18, 0, 0), head=(-10, 0, 0), feet=wide(0.8), **STRAIT),
      ease="inout", hold=0.3, tremble=3.0,
      fx=[FX("charge", anchor="root", size=4.0, dur=0.8, color="accent"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.2, color="accent")]),
    # FREE: arms flung up, the chains burst into a golden halo (the change)
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.1, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.6, 0.85, -0.1, 1),
              rw=(0, 0, -30), L=(-0.6, 0.85, -0.1, 1), lw=(0, 0, 30), feet=tiptoe(0.55), air=True),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
          FX("hero", shape="emblem", species="halo", anchor="root", dist=0, size=12, strike=0.0, dur=5.0,
             color="accent", color2="main"),
          FX("burst", anchor="root", size=6.0, count=54, dur=1.0, color="accent", motif="spark"),
          FX("pillar", anchor="feet", radius=8, height=140, dur=1.0, color="accent"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=0.9, dur=0.6)]),
    # snatches the falling cuffs out of the air...
    K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(0.1, 0.0, -0.6, 0.6),
             L=(-0.5, -0.45, -0.3, 0.6), feet=lunge("L", 0.8)), ease="out",
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="accent")]),
    # ...and pirouettes, twirling them high on one finger
    K(0.7, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.15, 1, -0.1, 1),
             L=(-0.45, -0.45, -0.3, 0.55), feet=tiptoe(0.45)), spin=360, ease="inout",
      fx=[FX("ring", anchor="hand_r", radius=6, width=0.9, dur=0.7, air=True, color="accent"),
          FX("burst", anchor="root", size=4.0, count=34, dur=1.6, color="accent", motif="star", delay=-0.4)]),
    # a rolling-hand flourish out to the side...
    K(0.3, S(lt=(4, -16, 0), lt_p=(0, -0.3, 0), ut=(6, -10, 0), head=(4, 0, 0), R=(0.9, 0.4, -0.3, 1),
             rw=(0, 0, -50), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.6)), ease="inout"),
    # ...into a deep showman's bow
    K(0.4, S(lt=(-46, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(-0.3, -0.25, -0.4, 0.5),
             rw=(-20, 0, 0), L=(-0.85, 0.0, -0.3, 1), lw=(0, 0, 40), feet=lunge("L", 0.6)), ease="inout", hold=0.8,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="main", motif="petal")]),
    K(0.5, GUARD, ease="inout", hold=0.5),
], notes="Bound and bowed, he contorts and strains, bursts free with arms flung up (the change, the chain halo), "
         "snatches the cuffs, pirouettes twirling them, a rolling flourish into a deep bow.")

KIT = settle_floor(Kit("Houdini", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN))
