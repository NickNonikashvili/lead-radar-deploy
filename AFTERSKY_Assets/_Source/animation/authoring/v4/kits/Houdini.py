"""Houdini (Historical Element, mist; bare hands - a handcuff chain on each wrist, a padlock, chalk): the Handcuff King.

  M1   chain patter: a flat right-to-left lash of the right cuff chain, a springing rising lash of the left chain
       across to the left, a rising padlock jab from the hip (pops them up), then a magician's smoke palm (6-stud shove).
  Z    Bess on the Trunk: the padlock whirled on its chain and thrown 40 studs (stage 1); recast Swap: a snap overhead,
       the curtain flash, and he arrives arms flung wide, then a hand on his heart. Hold: three claps, the third above
       his head, and his two Trunks trade places.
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
    clips += [m.charge for m in kit.moves.values() if isinstance(m.charge, Clip)]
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
        K(0.13, S(lt=(2, -20, 0), lt_p=(0, -0.45, 0), ut=(0, -32, 0), R=(0.9, 0.1, -0.3, 0.95), rw=(0, 0, -30),
                  L=(0.1, 0.0, -0.55, 0.5), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-10, 22, 0), lt_p=(0, -0.6, 0), ut=(-4, 32, 0), head=(4, 0, 0), R=(-0.6, 0.1, -0.75, 0.95),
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
        K(0.13, S(lt=(-14, -18, 0), lt_p=(0, -0.75, 0), ut=(-8, -30, 0), head=(6, 10, 0), L=(0.55, -0.45, -0.55, 0.9),
                  lw=(0, 0, 30), R=(0.35, -0.3, -0.4, 0.5), feet=squat(0.9)), ease="inout", tremble=1.0),
        K(0.1, S(lt=(6, 20, 0), lt_p=(0, 0.9, 0), ut=(8, 30, 0), head=(-6, 0, 0), L=(-0.75, 0.65, -0.4, 0.95),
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
# Stage 1 (lock about 0.75 s, mobility and combo starter): the padlock whirled once overhead (the chain's whirr is the
# warning) and thrown 40 studs on its gold chain; it clicks shut on whatever it hits (a Trunk). Recast (the design's):
# Swap - one overhead snap, the 0.1 s curtain flash, and he stands where the Trunk stood (ta-da); a swapped enemy is
# cuffed 0.5 s (a harmless hit window: damage=False). The design keeps the swap open for 12 s: reoffer=12.
# Tail: a hand on his heart, a nod. Hold: the three claps (Bess on the trunk) swap his two Trunks with each other.
ARMS_OPEN = S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.75, 0.35, -0.5, 0.9),
              L=(-0.75, 0.35, -0.5, 0.9), feet=stand(0.7))
Z = Move(
    tap=Clip([
        # the padlock whirled overhead on its chain
        K(0.16, S(lt=(4, -10, 0), lt_p=(0, -0.4, 0), ut=(6, -6, 0), head=(6, 0, 0), R=(0.4, 0.9, -0.2, 0.95),
                  rw=(0, 0, -20), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.9)), ease="out", label="gather",
          sfx=["houdini/chain_whirl"],
          fx=[FX("cyclone", anchor="root", radius=8, height=10, dur=0.5, color="main")]),
        K(0.1, S(lt=(4, 4, 0), lt_p=(0, -0.4, 0), ut=(6, 4, 0), head=(6, 0, 0), R=(-0.3, 0.9, -0.4, 0.95),
                 rw=(0, 0, 20), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.9)), ease="linear"),
        K(0.1, S(lt=(6, -16, 0), lt_p=(0, -0.45, 0), ut=(8, -10, 0), head=(6, 0, 0), R=(0.55, 0.8, -0.1, 0.95),
                 rw=(0, 0, -20), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 1.0)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.4, color="accent", motif="spark")]),
        # thrown: the padlock on its gold chain, 40 studs - it clicks shut on whatever it hits
        K(0.09, S(lt=(-20, 8, 0), lt_p=(0, -0.65, 0), ut=(-8, 6, 0), head=(6, 0, 0), R=(0.1, 0.15, -1, 0.95),
                  rw=(-50, 0, 0), L=(-0.5, -0.3, -0.2, 0.6), feet=lunge("L", 1.45)), snap=0.2, mark="Release",
          hit=(0.35, 0.5), label="release", sfx=["houdini/chain_rattle", SFX("houdini/padlock_click", delay=0.36)],
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=40, speed=110, trail=True, impact=True,
                 color="accent"),
              FX("tether", anchor="hand_r", dist=40, width=0.8, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=40, size=2.4, count=18, dur=0.7, color="accent", motif="spark",
                 delay=0.36)]),
        K(0.16, S(lt=(-10, 6, 0), lt_p=(0, -0.55, 0), ut=(-4, 4, 0), head=(4, 0, 0), R=(0.15, 0.05, -0.9, 0.9),
                  rw=(-30, 0, 0), L=(-0.5, -0.35, -0.25, 0.6), feet=lunge("L", 1.3)), ease="inout", hold=0.36),
        Cut("Swap", window=1.0, reoffer=12,
            strike=strike("point", knock="none", power=0, radius=5, damage=False),
            motion=teleport("Teleport", 40),
            notes="Snap overhead: a 0.1 s curtain flash and he stands where his newest Trunk stood; it takes his "
                  "place (and anything aimed at him). A swapped enemy is cuffed 0.5 s (no damage). Offered 12 s (reoffer)."),
        # one snap above his head: the curtain flickers and he is gone
        K(0.08, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.1, 0.95, -0.3, 0.9),
                  rw=(-20, 0, 0), L=(-0.4, -0.4, -0.35, 0.55), feet=tiptoe(0.5)), snap=0.2,
          mark=["Teleport", "VFX_Swap"], sfx=["houdini/snap", "houdini/curtain_swap"],
          fx=[FX("pillar", anchor="feet", radius=5, height=30, dur=0.4, color="second"),
              FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
              FX("flash", intensity=0.3, dur=0.1, color="second")]),
        # ...and here he is: arms flung wide - ta-da!
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.85, 0.55, -0.25, 0.95),
                 rw=(0, 0, -40), L=(-0.85, 0.55, -0.25, 0.95), lw=(0, 0, 40), feet=lunge("L", 0.8)),
          snap=0.2, tier="Medium", payoff=True, hit=True, mark="VFX_Appear",
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=0.9, color="main", motif="smoke"),
              FX("ring", anchor="feet", radius=10, width=2.0, dur=0.6, color="second"),
              FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="accent", motif="star", delay=0.05)]),
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.8, 0.45, -0.3, 0.92),
                  rw=(0, 0, -30), L=(-0.8, 0.45, -0.3, 0.92), lw=(0, 0, 30), feet=lunge("L", 0.8)), hold=0.1),
        Tail("A hand on his heart and a little nod to the crowd."),
        K(0.3, S(lt=(-14, 6, 0), lt_p=(0, -0.35, 0), ut=(-8, 4, 0), head=(-10, 0, 0), R=(-0.3, 0.15, -0.45, 0.42),
                 rw=(-20, 0, 0), L=(-0.8, 0.2, -0.3, 0.92), lw=(0, 0, 40), feet=lunge("L", 0.8)), ease="inout",
          hold=0.4, fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="main", motif="smoke")]),
    ], notes="The padlock whirled and thrown 40 studs (stage 1, 0.75 s); recast: Swap, one snap and the curtain "
             "flash, ta-da; tail: a hand on his heart."),
    # the hold: arms open, waiting for the drumroll; then three claps (0.3, 0.6, 0.9 s) and his two Trunks trade places
    charge=Clip([
        K(0, ARMS_OPEN, mark="VFX_ChargeLoop", sfx=["houdini/drumroll"]),
        K(0.45, tweak(ARMS_OPEN, lt_p=(0, -0.36, 0), ut=(8, 4, 0)), ease="inout", hold=0.1, tremble=0.8),
        K(0.45, ARMS_OPEN, ease="inout", hold=0.1),
    ], loop=True, notes="Hold loop: arms open, palms facing, waiting for the drumroll."),
    release=Clip([
        K(0, ARMS_OPEN),
        # CLAP...
        K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), R=(-0.08, 0.25, -0.75, 0.7),
                 L=(0.08, 0.25, -0.75, 0.7), feet=stand(0.7)), snap=0.1, sfx=["houdini/clap"],
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.35, color="accent", motif="spark"),
              FX("ring", anchor="hands", radius=6, width=0.8, dur=0.35, air=True, color="main")]),
        K(0.13, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), R=(0.6, 0.45, -0.5, 0.85),
                  L=(-0.6, 0.45, -0.5, 0.85), feet=stand(0.7)), ease="out"),
        # ...CLAP...
        K(0.1, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(-2, 0, 0), R=(-0.08, 0.5, -0.65, 0.75),
                 L=(0.08, 0.5, -0.65, 0.75), feet=stand(0.7)), snap=0.1, sfx=["houdini/clap"],
          fx=[FX("burst", anchor="hands", size=1.4, count=12, dur=0.35, color="accent", motif="spark"),
              FX("ring", anchor="hands", radius=8, width=0.9, dur=0.35, air=True, color="main")]),
        K(0.13, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), R=(0.6, 0.75, -0.35, 0.9),
                  L=(-0.6, 0.75, -0.35, 0.9), feet=tiptoe(0.55)), ease="out"),
        # ...CLAP above his head (0.9 s): his two Trunks trade places in two curtain flashes
        K(0.1, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(-0.05, 0.95, -0.3, 0.92),
                 L=(0.05, 0.95, -0.3, 0.92), feet=tiptoe(0.5)), snap=0.2, hit=True, tier="Medium", payoff=True,
          mark="VFX_TrunkSwap", sfx=["houdini/clap", "houdini/curtain_swap"],
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
              FX("pillar", anchor="front", dist=20, radius=5, height=30, dur=0.5, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="second")]),
        # presents the result with both hands, palms up
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), head=(-4, 0, 0), R=(0.55, 0.0, -0.7, 0.9),
                 rw=(70, 0, 0), L=(-0.55, 0.0, -0.7, 0.9), lw=(70, 0, 0), feet=lunge("L", 0.8)), ease="inout",
          hold=0.4),
    ], notes="Hold: three claps, the last overhead at 0.9 s, and his two Trunks trade places; he presents the result."),
    strike=strike("point", knock="none", power=6, at="Release", radius=5, centre=40),
    motion=teleport("Teleport", 40),
    release_strike=strike("point", knock="none", power=0, at="VFX_TrunkSwap", radius=5, damage=False),
    release_motion=False,
    hold_fx=[FX("burst", anchor="hands", size=1.0, count=6, dur=0.4, loop=True, color="accent", motif="spark"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: The Mirror Cuffs
# Stage 1 (lock about 1.05 s, combo starter): the cuffs twirled on one finger (the jingle is the warning), coiled low
# and wide, a full-turn discus throw: they arc 40 studs, slow and visible, and snap shut (cuffed 1.5 s, a Trunk).
# Recast, on hit only (the design's): Yank - two hand-over-hand hauls drag them 10 studs toward him. Skipping it
# leaves them cuffed out there as a Trunk to swap with. Tail: he tips an imaginary hat.
X = Move(
    tap=Clip([
        # the cuffs twirled on one finger beside his face, other hand on the hip
        K(0.16, S(lt=(2, -10, 0), lt_p=(0, -0.3, 0), ut=(4, -6, 0), head=(4, 0, -8), R=(0.35, 0.55, -0.4, 0.6),
                 L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.8)), ease="inout", hold=0.06,
          sfx=["houdini/chain_rattle"],
          fx=[FX("ring", anchor="hand_r", radius=6, width=0.8, dur=0.4, air=True, color="accent")]),
        # coiled for a discus throw, the cuffs low and wide
        K(0.15, S(lt=(-6, -50, 0), lt_p=(0, -0.65, 0), ut=(-4, -26, 0), head=(0, 20, 0), R=(0.9, -0.15, -0.1, 0.95),
                  L=(-0.3, 0.1, -0.5, 0.5), feet=lunge("L", 1.2)), ease="out", label="gather", hold=0.08,
          tremble=1.2, fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.35, color="accent")]),
        # a full turn and LET FLY: the cuffs arc 40 studs and snap shut with a click
        K(0.3, S(lt=(-14, 30, 0), lt_p=(0, -0.65, 0), ut=(-6, 20, 0), head=(6, 0, 0), R=(-0.5, 0.05, -0.85, 0.95),
                 rw=(-40, 0, 0), L=(-0.6, -0.2, -0.3, 0.7), feet=lunge("L", 1.45)),
          spin=360, ease="in", label="release", mark="Release", hit=(0.38, 0.46), tier="Medium",
          sfx=[SFX("houdini/cuffs_snap", delay=0.38)],
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=40, speed=80, lob=True, trail=True, impact=True,
                 color="accent"),
              FX("slash", anchor="root", radius=8, arc=300, tilt=4, spin=1, width=1.0, dur=0.3, color="main",
                 delay=-0.2),
              FX("burst", anchor="front", dist=40, size=2.6, count=22, dur=0.7, color="accent", motif="spark",
                 delay=0.38)]),
        K(0.16, S(lt=(-10, 20, 0), lt_p=(0, -0.6, 0), ut=(-4, 14, 0), head=(4, 0, 0), R=(-0.3, 0.0, -0.85, 0.9),
                  rw=(-30, 0, 0), L=(-0.55, -0.2, -0.35, 0.7), feet=lunge("L", 1.35)), ease="inout", hold=0.35),
        Cut("Yank", window=0.7, on_hit=True,
            strike=strike("point", knock="pull", power=6, radius=6, centre=40),
            notes="Hit-confirm (0.7 s): two hand-over-hand hauls on the chain drag the cuffed target 10 studs toward "
                  "him."),
        # the yank: reach for the chain...
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), R=(0.05, 0.2, -0.95, 0.95),
                  L=(-0.05, 0.25, -0.9, 0.95), feet=lunge("L", 1.3)), ease="out", sfx=["houdini/chain_rattle"]),
        # ...hand over hand, hauling them 10 studs
        K(0.1, S(lt=(14, -10, 0), lt_p=(0, -0.6, 0), ut=(10, -6, 0), R=(0.3, -0.1, -0.35, 0.45),
                 L=(-0.05, 0.25, -0.9, 0.95), feet=lunge("L", 1.2)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("tether", anchor="hand_r", dist=20, width=1.2, hand=True, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=10, size=1.6, count=12, dur=0.5, color="main", motif="smoke")]),
        K(0.12, S(lt=(18, 10, 0), lt_p=(0, -0.6, 0), ut=(12, 6, 0), R=(0.05, 0.25, -0.9, 0.95),
                  L=(-0.3, -0.1, -0.35, 0.45), feet=lunge("L", 1.1)), snap=0.15, tier="Heavy", payoff=True, hit=True,
          fx=[FX("tether", anchor="hand_l", dist=12, width=1.2, dur=0.4, color="main"),
              FX("burst", anchor="front", dist=4, size=2.0, count=16, dur=0.5, color="accent", motif="spark")]),
        K(0.12, S(lt=(10, 6, 0), lt_p=(0, -0.5, 0), ut=(8, 4, 0), R=(0.1, 0.1, -0.7, 0.75),
                  L=(-0.25, -0.15, -0.45, 0.55), feet=lunge("L", 1.0)), ease="inout"),
        Tail("He tips an imaginary hat."),
        K(0.3, S(lt=(2, 10, 0), lt_p=(0, -0.25, 0), ut=(4, 6, 0), head=(-6, 0, 8), R=(0.15, 0.75, -0.3, 0.55),
                 rw=(-30, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.75)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="front", dist=12, size=2.0, count=14, dur=1.4, color="main", motif="smoke")]),
    ], notes="Twirls the cuffs, a full-turn discus throw in a slow arc (stage 1, 1.05 s); recast on hit: Yank, two "
             "hand-over-hand hauls; tail: tips his hat."),
    strike=strike("point", knock="none", power=10, at="Release", radius=6, centre=40),
    release_strike=strike("circle", knock="none", power=10, at="Release", radius=10, centre=40),
    hold_fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.4, loop=True, color="accent"),
             FX("burst", anchor="hand_r", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="spark")],
)

# =========================================================================================== C: Walking Through a Brick Wall
# Stage 1 (lock about 0.95 s): he scoops the bricks up out of the ground (the trowel's clink is the warning) and the
# wall stacks itself in front of him (14 x 10 studs, 6 s, a Trunk; anyone standing where it rises is shoved aside),
# then the mime: palms flat on it. Recast (the design's): Topple - a finger snap over his shoulder; the wall creaks for
# 0.4 s, then falls forward over 14 x 10 studs (knockdown 0.6 s). Toppling gives up the cover and the Trunk. The design
# keeps it open while the wall stands (6 s): reoffer=6. Tail: he dusts off his hands. The wall rising only shoves
# people aside (damage=False).
# Hold (hand-authored release): he slips sideways through up to 30 studs of walls and enemies, untargetable 0.5 s.
MIME = S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(0, 0, -10), R=(0.3, 0.0, -0.75, 0.8),
         rw=(-80, 0, 0), L=(-0.2, 0.4, -0.75, 0.8), lw=(-80, 0, 0), feet=stand(0.7))
C = Move(
    tap=Clip([
        # he scoops the bricks up out of the ground...
        K(0.2, S(lt=(-24, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-6, 0, 0), R=(0.45, -0.75, -0.5, 0.95),
                 rw=(60, 0, 0), L=(-0.45, -0.75, -0.5, 0.95), lw=(60, 0, 0), feet=wide(1.0)), ease="out",
          sfx=["houdini/trowel"]),
        # ...and lifts them: the wall stacks itself in front of him
        K(0.28, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.45, 0.8, -0.4, 0.95),
                  rw=(60, 0, 0), L=(-0.45, 0.8, -0.4, 0.95), lw=(60, 0, 0), feet=wide(0.9)), ease="inout", hold=0.1,
          mark="VFX_Wall", hit=True, tier="Light",
          fx=[FX("hero", shape="wall", anchor="front", dist=6, size=14, strike=0.3, dur=6.0, color="main",
                 color2="second"),
              FX("debris", anchor="front", dist=6, count=16, size=1.8, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=0.8, color="second", motif="rock")]),
        # the mime: palms flat on the wall, head cocked one way, then the other
        K(0.18, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(0, 0, 10), R=(0.25, 0.3, -0.75, 0.8),
                  rw=(-80, 0, 0), L=(-0.25, 0.15, -0.75, 0.8), lw=(-80, 0, 0), feet=stand(0.7)), ease="out",
          hold=0.08),
        K(0.14, MIME, ease="out", label="gather", hold=0.05, tremble=0.8,
          fx=[FX("burst", anchor="hands", size=1.2, count=8, dur=0.5, color="main", motif="smoke")]),
        Cut("Topple", window=1.5, reoffer=6,
            strike=strike("line", knock="down", power=6, reach=14, width=14, centre=6),
            notes="A finger snap over his shoulder: the wall creaks 0.4 s and falls forward over 14 x 10 studs "
                  "(knockdown 0.6 s). He loses the cover and the Trunk. Offered while the wall stands, 6 s (reoffer)."),
        # he turns away, unbothered, and snaps his fingers over his shoulder: the creak...
        K(0.14, S(lt=(2, 24, 0), lt_p=(0, -0.35, 0), ut=(4, 16, 0), head=(0, -30, 0), R=(-0.1, 0.6, -0.5, 0.6),
                  rw=(-30, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.7)), snap=0.2, hit=(0.4, 0.5),
          tier="Heavy", mark="VFX_Topple", sfx=["houdini/snap", "houdini/wall_creak"],
          fx=[FX("cracks", anchor="front", dist=6, radius=8, dur=0.5, color="second"),
              FX("debris", anchor="front", dist=8, count=24, size=2.4, dur=1.4, color="main", delay=0.4),
              FX("burst", anchor="front", dist=8, size=4.0, count=34, dur=1.0, color="second", motif="rock",
                 delay=0.4),
              FX("ring", anchor="front", dist=8, radius=14, width=2.4, dur=0.7, color="main", delay=0.4),
              FX("shake", intensity=0.7, dur=0.4, delay=0.4)]),
        # ...he doesn't look while it falls (0.4 s later, the crash)
        K(0.28, S(lt=(0, 20, 0), lt_p=(0, -0.3, 0), ut=(2, 14, 0), head=(-4, -20, 0), R=(-0.15, 0.35, -0.5, 0.5),
                  rw=(-20, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.7)), ease="inout", hold=0.25,
          sfx=[SFX("houdini/brick_crash", delay=-0.12)]),
        Tail("He dusts off his hands."),
        K(0.16, S(lt=(-6, 6, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-10, 0, 0), R=(-0.1, -0.1, -0.55, 0.5),
                  rw=(-60, 0, 0), L=(0.15, -0.05, -0.55, 0.5), lw=(60, 0, 0), feet=stand(0.7)), ease="inout"),
        K(0.14, S(lt=(-6, 6, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-10, 0, 0), R=(0.05, 0.0, -0.55, 0.5),
                  rw=(60, 0, 0), L=(0.0, -0.1, -0.55, 0.5), lw=(-60, 0, 0), feet=stand(0.7)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="hands", size=1.6, count=14, dur=1.2, color="second", motif="dust")]),
    ], notes="Scoops the wall up out of the ground, mimes pressing on it (stage 1, 0.95 s); recast: Topple, a finger "
             "snap, the creak, the crash 0.4 s later; tail: dusts off his hands."),
    # the hold: he walks straight through up to 30 studs of walls, terrain and enemies (untargetable for 0.5 s)
    release=Clip([
        K(0, MIME),
        # sideways, arms tucked, he slips into the bricks
        K(0.16, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), head=(0, 60, 0), R=(-0.3, 0.1, -0.45, 0.42),
                  L=(0.3, -0.1, -0.4, 0.42), feet=stand(0.5)), spin=-90, ease="out",
          mark=["VFX_Through", "IFrameStart"], sfx=["houdini/curtain_swap"],
          fx=[FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="main", motif="smoke"),
              FX("trail", anchor="root", dur=0.8, width=3.0, afterimages=6, color="main")]),
        K(0.34, S(lt=(-2, 0, 8), lt_p=(0, -0.35, 0), ut=(2, 0, -10), head=(0, 64, 0), R=(-0.3, 0.1, -0.45, 0.42),
                  L=(0.3, -0.1, -0.4, 0.42), feet=stand(0.5)), ease="linear", mark="IFrameEnd", hit=True,
          tier="Light",
          fx=[FX("burst", anchor="root", size=2.6, count=20, dur=0.7, color="second", motif="rock")]),
        K(0.3, S(lt=(2, 0, -6), lt_p=(0, -0.3, 0), ut=(0, 0, 8), head=(0, 60, 0), R=(-0.3, 0.1, -0.45, 0.42),
                 L=(0.3, -0.1, -0.4, 0.42), feet=stand(0.5)), ease="linear",
          fx=[FX("burst", anchor="root", size=2.6, count=20, dur=0.7, color="main", motif="smoke")]),
        # out the far side, turning back to face front with a flourish
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.8, 0.3, -0.4, 0.92),
                  rw=(0, 0, -30), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.7)), spin=90, ease="out",
          mark="VFX_Out",
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="main", motif="smoke")]),
        K(0.16, S(lt=(-6, 6, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-10, 0, 0), R=(-0.1, -0.1, -0.55, 0.5),
                  rw=(-60, 0, 0), L=(0.15, -0.05, -0.55, 0.5), lw=(60, 0, 0), feet=stand(0.7)), ease="inout"),
        K(0.14, S(lt=(-6, 6, 0), lt_p=(0, -0.3, 0), ut=(-4, 4, 0), head=(-10, 0, 0), R=(0.05, 0.0, -0.55, 0.5),
                  rw=(60, 0, 0), L=(0.0, -0.1, -0.55, 0.5), lw=(-60, 0, 0), feet=stand(0.7)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="hands", size=1.6, count=14, dur=1.2, color="second", motif="dust")]),
    ], notes="Hold: he turns sideways and slips straight through up to 30 studs of walls and enemies (untargetable "
             "0.5 s; everyone he passes through becomes a Trunk), turns back out and dusts off his hands."),
    strike=strike("line", knock="none", power=0, reach=14, width=4, centre=6, damage=False),
    release_strike=strike("line", knock="none", power=0, reach=30, width=4, damage=False),
    release_motion=dash("VFX_Through", "VFX_Out", 30),
    hold_fx=[FX("burst", anchor="root", size=1.2, count=6, dur=0.4, loop=True, color="main", motif="smoke"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: Overboard Box
# Stage 1 (lock about 1.1 s): on one knee he chalks the square (it glows under a sweeping spotlight: the 0.7 s
# warning), stands pointing up into the light, and hammers his fist down as the crate slams exactly 0.7 s after the
# mark (nailed in, 1.2 s stun). Recast, on hit only (the design's, 1.0 s window while it holds them): Swap In - a snap,
# he is inside the crate, crammed and straining, and bursts it in a star jump (15-stud chain blast, full tier 5); they
# stand where he stood, in whatever was coming at him. Tail: hands spread, a finger to his lips.
POINT_UP = S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(16, 0, 0), R=(0.15, 1, -0.2, 0.95),
             L=(-0.45, -0.45, -0.3, 0.55), feet=tiptoe(0.5))
V = Move(
    tap=Clip([
        # on one knee, the chalk square drawn on the boards: one side...
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(-16, 0, 0), R=(0.3, -0.75, -0.6, 0.95),
                 rw=(-30, 0, 0), L=(-0.3, -0.5, -0.4, 0.5), feet=kneel("R")), ease="out", mark="VFX_Chalk",
          sfx=["houdini/chalk", "houdini/spotlight"],
          fx=[FX("zone", anchor="front", dist=40, radius=10, dur=2.0, color="core"),
              FX("pillar", anchor="front", dist=40, radius=10, height=100, dur=0.8, color="core", sky=True)]),
        # ...then the other
        K(0.14, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(-16, 0, 0), R=(0.1, -0.7, -0.8, 0.95),
                  rw=(-30, 0, 0), L=(-0.3, -0.5, -0.4, 0.5), feet=kneel("R")), ease="inout",
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.5, color="core", motif="dust")]),
        # up, pointing into the sweeping spotlight
        K(0.26, POINT_UP, ease="inout", label="gather", hold=0.13, tremble=0.8),
        # 0.7 s after the mark: the fist hammers down, the crate SLAMS onto the square
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.3, -0.6, -0.6, 0.9),
                 L=(-0.6, 0.0, -0.4, 0.8), feet=wide(1.1)), snap=0.2, tier="Heavy", hit=True, label="release",
          mark="Impact", sfx=["houdini/crate_slam"],
          fx=[FX("meteor", dist=40, radius=12, count=11, size=5, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=40, size=5.0, count=40, dur=0.9, color="accent", motif="drop"),
              FX("ring", anchor="front", dist=40, radius=15, width=2.4, dur=0.7, color="main"),
              FX("shake", intensity=0.8, dur=0.4)]),
        K(0.14, S(lt=(-22, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.3, -0.55, -0.55, 0.85),
                  L=(-0.55, 0.0, -0.4, 0.75), feet=wide(1.05)), hold=0.05),
        Cut("Swap In", window=1.0, on_hit=True,
            strike=strike("circle", knock="back", power=14, radius=15, centre=40),
            motion=teleport("Teleport", 40),
            notes="Hit-confirm (1.0 s, while the crate holds them): snap and swap - he is inside the crate and bursts "
                  "it in a 15-stud chain blast (full tier 5); they appear where he stood."),
        # a snap of the fingers: he swaps into the crate
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.3, 0.45, -0.5, 0.6),
                  L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.7)), snap=0.15, mark=["Teleport", "VFX_Swap"],
          sfx=["houdini/snap", "houdini/curtain_swap"],
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
              FX("flash", intensity=0.25, dur=0.1, color="core")]),
        # crammed inside, knees up, arms round them, straining
        K(0.14, S(lt=(-34, 0, 0), lt_p=(0, -1.0, 0), ut=(-16, 0, 0), head=(-10, 0, 0), feet=squat(0.7), **STRAIT),
          ease="out", hold=0.2, tremble=2.4),
        # BURST: a star jump out of the splitting crate - nails popping, the 15-stud chain blast
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.9, 0.5, -0.05, 0.95),
                  rw=(0, 0, -30), L=(-0.9, 0.5, -0.05, 0.95), lw=(0, 0, 30), legs=STAR_AIR, air=True),
          snap=0.2, tier="Heavy", payoff=True, hit=True, mark="VFX_Burst", sfx=["houdini/nails_pop"],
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
        Tail("A finger to his lips: a magician never tells."),
        K(0.3, S(lt=(-4, 12, 0), lt_p=(0, -0.3, 0), ut=(-2, 8, 0), head=(-4, 0, 10), R=(-0.1, 0.55, -0.45, 0.36),
                 rw=(-20, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.75)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="main", motif="smoke")]),
    ], notes="Chalks the square, points into the spotlight, the crate slams 0.7 s after the mark (stage 1, 1.1 s); "
             "recast on hit: Swap In, crammed in the crate, bursts out in a star; tail: a finger to his lips."),
    # the hold: a crane hook drops on the mark; hand over hand he hoists the straitjacketed target 20 studs, lets go
    release=Clip([
        K(0, POINT_UP),
        # both hands grab the crane chain overhead: the hook drops and buckles them in
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(12, 0, 0), R=(0.12, 0.95, -0.2, 0.9),
                  L=(-0.12, 0.9, -0.2, 0.88), feet=wide(0.9)), snap=0.15, tier="Heavy", hit=True, mark="Impact",
          sfx=["houdini/crane"],
          fx=[FX("tether", anchor="front", dist=40, width=1.0, hand=True, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=40, size=3.0, count=24, dur=0.7, color="accent", motif="spark")]),
        # hauled hand over hand: up they go, upside down
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.15, -0.2, -0.5, 0.55),
                  L=(-0.12, 0.9, -0.2, 0.88), feet=wide(1.0)), ease="in"),
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.12, 0.9, -0.2, 0.88),
                  L=(-0.15, -0.2, -0.5, 0.55), feet=wide(1.0)), ease="in",
          fx=[FX("burst", anchor="front", dist=40, size=2.0, count=14, dur=0.6, color="main", motif="spark")]),
        K(0.16, S(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.15, -0.25, -0.5, 0.55),
                  L=(-0.15, -0.25, -0.5, 0.55), feet=wide(1.0)), ease="in", hold=0.35, tremble=1.2),
        # ...and he lets go with a flourish: they fall
        K(0.1, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.85, 0.35, -0.3, 0.95),
                 rw=(0, 0, -40), L=(-0.85, 0.35, -0.3, 0.95), lw=(0, 0, 40), feet=stand(0.7)), snap=0.2,
          mark="VFX_Drop",
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=26, dur=0.8, color="main", motif="smoke")]),
        K(0.3, S(lt=(-4, 12, 0), lt_p=(0, -0.3, 0), ut=(-2, 8, 0), head=(-4, 0, 10), R=(-0.1, 0.55, -0.45, 0.36),
                 rw=(-20, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=lunge("L", 0.75)), ease="inout", hold=0.4),
    ], notes="Hold: hands up on the crane chain, the hook buckles the first enemy into a straitjacket, three hauls "
             "hoist them 20 studs upside down, and he lets go with a flourish."),
    strike=strike("circle", knock="down", power=8, at="Impact", radius=10, centre=40),
    release_strike=strike("point", knock="up", power=20, at="Impact", radius=6, centre=40),
    hold_fx=[FX("zone", anchor="front", dist=40, radius=10, dur=0.4, loop=True, color="core"),
             FX("burst", anchor="hand_r", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="spark")],
)

# =========================================================================================== F: Rosabelle, Believe
# Committed under super armour: arms up to the crowd, swept down as the red curtain falls round 50 studs at 1.2 s
# (every enemy inside padlocked). Bound, he half-flips into the water torture cell and hangs upside down,
# invulnerable for 1.5 s. The arms burst free, he flips down and swaps through each Trunk (0.3 s apart; each
# spotlight lands 0.3 s before he arrives) striking from behind, then he is back in the cell and it bursts in a
# 20-stud wave. Tail: he presents himself to the applause.
def _swap_strike(i, appear, strike_pose, fx_hit):
    """One swap: the spotlight drops on the next Trunk 0.3 s ahead of him, he appears behind them and strikes."""
    return [
        K(0.12, appear, ease="out", mark="VFX_Swap%d" % (i + 1), sfx=["houdini/curtain_swap"],
          fx=[FX("pillar", anchor="feet", radius=4, height=60, dur=0.5, color="accent", sky=True, delay=-0.3),
              FX("burst", anchor="root", size=3.4, count=30, dur=0.6, color="main", motif="smoke")]),
        K(0.08, strike_pose, snap=0.2, hitstop=0.1, hit=True, fx=fx_hit),
        K(0.03, strike_pose),
    ]


F = Move(
    tap=Clip([
        # ladies and gentlemen: arms raised to the crowd
        K(0.5, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.6, 0.8, -0.2, 0.95),
                 L=(-0.6, 0.8, -0.2, 0.95), feet=tiptoe(0.5)), ease="inout", hold=0.5, tremble=1.0,
          mark="SuperArmorStart", sfx=["houdini/drumroll"],
          fx=[FX("darken", intensity=0.6, dur=8.5),
              FX("rays", anchor="feet", radius=50, count=8, height=160, dur=2.0, color="accent"),
              FX("ring", anchor="feet", radius=50, width=1.2, dur=1.2, color="second"),
              FX("charge", anchor="root", size=3.6, dur=1.0, color="second")]),
        # 1.2 s: swept down and crossed - the red curtain falls round 50 studs
        K(0.13, S(lt=(-16, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(-0.5, -0.6, -0.5, 0.95),
                  L=(0.5, -0.6, -0.5, 0.95), feet=wide(1.0)), ease="in", snap=0.15, hold=0.2,
          mark="VFX_Curtain", sfx=["houdini/curtain_fall", SFX("houdini/padlock_click", delay=0.15)],
          fx=[FX("field", anchor="feet", radius=50, dur=5.0, color="second"),
              FX("ring", anchor="feet", radius=50, width=6.0, count=3, dur=1.0, color="second"),
              FX("burst", anchor="root", size=4.0, count=34, dur=1.0, color="main", motif="smoke"),
              FX("flash", intensity=0.4, dur=0.15, color="second"),
              FX("shake", intensity=0.6, dur=0.4)]),
        # bound: arms hugged round him, he crouches...
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), feet=squat(0.8), **STRAIT), ease="out"),
        # ...leaps...
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, 1.6, 0), ut=(-4, 0, 0), feet=air(0.3, 0.3), air=True, **STRAIT),
          ease="out"),
        # ...and half-flips into the water torture cell: hanging upside down by the ankles (invulnerable 1.5 s)
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, 1.8, 0), head=(upside(4), 0, 0), legs=STRAIGHT_LEGS, air=True, **STRAIT),
          flip=-180, ease="out", mark=["VFX_Cell", "IFrameStart"], sfx=["houdini/cell_water"],
          fx=[FX("hero", shape="cage", anchor="feet", dist=0, size=16, strike=3.0, dur=4.6, color="accent",
                 color2="second"),
              FX("pillar", anchor="feet", radius=7, height=40, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="accent", motif="drop")]),
        # he wriggles in the water
        K(0.28, S(lt=(6, 0, 12), lt_p=(0, 1.8, 0), ut=(4, 0, -14), head=(upside(6, 4), 0, 0),
                  legs={"RightUpperLeg": (8, 0, 2), "RightLowerLeg": (-12, 0, 0), "LeftUpperLeg": (-4, 0, -2),
                        "LeftLowerLeg": (0, 0, 0)}, air=True, **STRAIT), ease="inout", hold=0.15, tremble=2.4,
          fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.6, color="accent", motif="bubble")]),
        K(0.28, S(lt=(6, 0, -12), lt_p=(0, 1.8, 0), ut=(4, 0, 14), head=(upside(6, 4), 0, 0),
                  legs={"RightUpperLeg": (-4, 0, 2), "RightLowerLeg": (0, 0, 0), "LeftUpperLeg": (8, 0, -2),
                        "LeftLowerLeg": (-12, 0, 0)}, air=True, **STRAIT), ease="inout", hold=0.15, tremble=2.4,
          fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.6, color="accent", motif="bubble")]),
        K(0.24, S(lt=(16, 0, 0), lt_p=(0, 1.7, 0), ut=(10, 0, 0), head=(upside(16, 10), 0, 0), legs=STRAIGHT_LEGS,
                  air=True, **STRAIT), ease="inout", hold=0.23, tremble=3.0),
        # the arms burst free
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, 1.8, 0), ut=(-4, 0, 0), head=(upside(4, -4), 0, 0), R=(0.9, 0.25, -0.2, 0.95),
                 rw=(0, 0, -30), L=(-0.9, 0.25, -0.2, 0.95), lw=(0, 0, 30), legs=STRAIGHT_LEGS, air=True),
          snap=0.2, hitstop=0.1, mark=["IFrameEnd", "VFX_Escape"], sfx=["houdini/padlock_open"],
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="accent", motif="drop"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.25)]),
        # flips down out of the cell
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, 1.4, 0), ut=(-4, 0, 0), R=(0.8, 0.3, -0.3, 0.95), L=(-0.8, 0.3, -0.3, 0.95),
                 feet=air(0.5, 0.5), air=True), flip=180, ease="inout",
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=0.7, color="main", motif="smoke")]),
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), R=(0.7, 0.0, -0.5, 0.9), L=(-0.7, 0.0, -0.5, 0.9),
                  feet=squat(0.95)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=12, width=1.8, dur=0.5, color="main")]),
    ]
    # the swaps: one per Trunk, 0.3 s apart, each from behind (chop, palm, rising double palm)
    + _swap_strike(0, S(lt=(6, -24, 0), lt_p=(0, -0.45, 0), ut=(6, -14, 0), R=(0.35, 0.8, 0.0, 0.9), rw=(0, 0, -60),
                        L=(-0.2, 0.0, -0.5, 0.5), feet=lunge("L", 1.1)),
                   S(lt=(-26, 10, 0), lt_p=(0, -0.75, 0), ut=(-10, 6, 0), head=(10, 0, 0), R=(0.1, -0.25, -1, 0.95),
                     rw=(0, 0, -60), L=(-0.2, 0.0, -0.5, 0.5), feet=lunge("L", 1.45)),
                   [FX("slash", anchor="root", radius=9, arc=150, tilt=80, spin=-1, width=1.0, dur=0.2,
                       color="main", particles=True)])
    + _swap_strike(1, S(lt=(4, 30, 0), lt_p=(0, -0.45, 0), ut=(4, 18, 0), L=(-0.35, 0.35, -0.1, 0.45),
                        lw=(-60, 0, 0), R=(0.2, 0.0, -0.5, 0.5), feet=lunge("L", 1.0)),
                   S(lt=(-22, -14, 0), lt_p=(0, -0.7, 0), ut=(-8, -10, 0), head=(10, 0, 0), L=(0.05, 0.1, -1, 0.95),
                     lw=(-80, 0, 0), R=(0.3, -0.1, -0.4, 0.5), feet=lunge("L", 1.4)),
                   [FX("burst", anchor="front", dist=5, size=2.4, count=20, dur=0.5, color="main", motif="smoke")])
    + _swap_strike(2, S(lt=(-24, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), R=(0.2, -0.6, -0.5, 0.75),
                        rw=(60, 0, 0), L=(-0.2, -0.6, -0.5, 0.75), lw=(60, 0, 0), feet=squat(1.0)),
                   S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.2, 0.8, -0.6, 0.95),
                     rw=(-40, 0, 0), L=(-0.2, 0.8, -0.6, 0.95), lw=(-40, 0, 0), feet=tiptoe(0.55)),
                   [FX("burst", anchor="front", dist=5, size=2.6, count=22, dur=0.5, color="accent", motif="spark")])
    + [
        # back in the cell: bound again for a breath, crouched...
        K(0.24, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-10, 0, 0), feet=squat(0.8), **STRAIT),
          ease="inout", hold=0.2, tremble=2.4, sfx=["houdini/cell_water"],
          fx=[FX("burst", anchor="root", size=3.0, count=26, dur=0.6, color="main", motif="smoke"),
              FX("charge", anchor="root", size=3.4, dur=0.5, color="accent")]),
        # ...and the cell BURSTS: a 20-stud wave
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.8, 0.6, -0.1, 0.95),
                  rw=(0, 0, -40), L=(-0.8, 0.6, -0.1, 0.95), lw=(0, 0, 40), feet=tiptoe(0.6)),
          snap=0.2, tier="Ultimate", hit=True, mark=["Impact", "VFX_Wave", "SuperArmorEnd@+0.2"],
          fx=[FX("ring", anchor="feet", radius=20, width=5.0, count=3, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=7.0, count=55, dur=1.2, color="accent", motif="drop"),
              FX("cone", anchor="front", length=20, angle=70, dur=0.6, color="accent"),
              FX("flash", intensity=0.7, dur=0.25, color="core"),
              FX("shake", intensity=1.1, dur=0.7)]),
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.8, 0.55, -0.15, 0.92),
                  rw=(0, 0, -40), L=(-0.8, 0.55, -0.15, 0.92), lw=(0, 0, 40), feet=tiptoe(0.6)), hold=0.1),
        Tail("He presents himself to the applause: arms wide, palms up, chin high."),
        K(0.4, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.85, 0.15, -0.45, 0.95),
                 rw=(70, 0, 0), L=(-0.85, 0.15, -0.45, 0.95), lw=(70, 0, 0), feet=lunge("L", 0.75)), ease="inout",
          hold=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=34, dur=2.0, color="second", motif="petal"),
              FX("zone", anchor="feet", radius=20, dur=2.4, color="accent")]),
        K(0.45, GUARD, ease="inout", hold=0.2),
    ], notes="Arms to the crowd, the curtain falls at 1.2 s, bound he half-flips into the cell and hangs upside down "
             "(invulnerable 1.5 s), bursts free, flips down, three swaps 0.3 s apart striking from behind, the cell "
             "bursts in a wave; tail: arms wide to the applause."),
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
      ease="inout", hold=0.15, tremble=2.5, sfx=["houdini/chain_rattle"]),
    K(0.3, S(lt=(-8, -24, -20), lt_p=(0, -0.4, 0), ut=(-10, -16, 26), head=(-14, 0, -20), feet=stand(0.4), **STRAIT),
      ease="inout", hold=0.15, tremble=2.5),
    # ...hunches double, straining
    K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -0.6, 0), ut=(-18, 0, 0), head=(-10, 0, 0), feet=wide(0.8), **STRAIT),
      ease="inout", hold=0.3, tremble=3.0, sfx=["houdini/drumroll"],
      fx=[FX("charge", anchor="root", size=4.0, dur=0.8, color="accent"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.2, color="accent")]),
    # FREE: arms flung up, the chains burst into a golden halo (the change)
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.1, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.6, 0.85, -0.1, 1),
              rw=(0, 0, -30), L=(-0.6, 0.85, -0.1, 1), lw=(0, 0, 30), feet=tiptoe(0.55), air=True),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=["houdini/padlock_open"],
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


# =========================================================================================== v5 extras
# Passive, Medium Exposed (upper body, over walking): two fingers to his eyes, then pointed straight at the illusion,
# clone or hidden enemy he has spotted within 40 studs; a little chime, and the fake is outlined in lilac.
EXPOSE = Extra("Expose", Clip([
    K(0.16, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(2, 0, 0), R=(-0.35, 0.8, -0.45, 0.62),
              rw=(-20, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.62)), ease="inout", hold=0.18,
      sfx=["houdini/expose_chime"],
      fx=[FX("burst", anchor="head", size=1.0, count=8, dur=0.4, color="main", motif="glyph")]),
    K(0.1, S(lt=(-4, -10, 0), lt_p=(0, -0.25, 0), ut=(-2, -8, 0), head=(0, -6, 0), R=(0.15, 0.3, -1, 0.95),
             rw=(-20, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.62)), snap=0.15, mark="VFX_Expose",
      fx=[FX("tether", anchor="hand_r", dist=30, width=0.6, dur=0.6, color="main"),
          FX("burst", anchor="front", dist=30, size=2.4, count=20, dur=0.6, color="main", motif="smoke")]),
    K(0.24, S(lt=(-2, -8, 0), lt_p=(0, -0.22, 0), ut=(0, -6, 0), head=(0, -6, 0), R=(0.2, 0.1, -0.95, 0.9),
              rw=(-20, 0, 0), L=(-0.45, -0.45, -0.3, 0.55), feet=stand(0.62)), ease="inout", hold=0.15),
], mask="upper", notes="Passive (upper body): two fingers to his eyes, then pointed at the illusion he has spotted: "
                       "it is outlined in lilac; hitting it pops it and tags its caster as a Trunk."), role="passive")

# Body tell while he holds a Trunk (upper body loop, over walking): he twirls the padlock key round one finger at
# shoulder height, chain glinting; enemies read "he can swap any moment" from any angle.
KEY_TWIRL = Extra("KeyTwirl", Clip([
    K(0, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, -4, 0), head=(-2, 0, 0), R=(0.45, 0.45, -0.35, 0.6),
           rw=(0, 0, -20), L=(-0.3, -0.5, -0.4, 0.5), feet=stand(0.62))),
    K(0.2, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, -6, 0), head=(-2, 0, 0), R=(0.6, 0.55, -0.15, 0.62),
             rw=(0, 0, 20), L=(-0.3, -0.5, -0.4, 0.5), feet=stand(0.62)), ease="linear"),
    K(0.2, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, -4, 0), head=(-2, 0, 0), R=(0.5, 0.7, -0.35, 0.6),
             rw=(0, 0, -20), L=(-0.3, -0.5, -0.4, 0.5), feet=stand(0.62)), ease="linear",
      fx=[FX("burst", anchor="hand_r", size=0.6, count=4, dur=0.3, color="accent", motif="spark")]),
    K(0.2, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, -2, 0), head=(-2, 0, 0), R=(0.35, 0.55, -0.5, 0.6),
             rw=(0, 0, -40), L=(-0.3, -0.5, -0.4, 0.5), feet=stand(0.62)), ease="linear"),
], loop=True, mask="upper", notes="Body tell (upper body loop): the padlock key twirled on one finger while he holds "
                                  "a Trunk."), role="overlay")

KIT = settle_floor(Kit("Houdini", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
                      extras=[EXPOSE, KEY_TWIRL]))
