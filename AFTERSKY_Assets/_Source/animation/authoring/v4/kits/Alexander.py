"""Alexander (Historical, a xiphos in the right hand; the sarissa, the reins and the helm are mimed with both hands):
To the Strongest.

  M1   four blows: a backhand cut from over the left shoulder, a jumping overhead cut, a low cavalry sweep dropping to
       one knee, then the sarissa thrust: both hands drawn back to the hip and driven out 14 studs.
  Z    Gordian Cut: he leans in to study the knot, fingers picking at it, steps back with a shrug, draws the blade
       across to his left hip, and cleaves upward through 120 degrees; the cords hang severed; blade held high.
  X    Ox-Head's Charge: sword up into the sun-flash, a vaulting mount onto Bucephalus, two galloping strides with
       the blade levelled, the horse rears (leaning far back, sword high) and stamps down; he hops off.
  C    Barley-Meal City: the street line drawn with the sword tip on one knee, two sowing flings of barley meal, arms
       raised as the white birds dive, head bowed while the seers' prophecy plays out.
  V    The Gap at Gaugamela: the sword levelled at the King (the gold line, trembling), a wedge charge at the point,
       the left arm flinging riders aside, a flying horizontal thrust, landing over the King, blade point-down.
  F    To the Strongest: he weeps once into his hand, raises the blade to the Vergina sun, sweeps a full circle
       sending gold roads to every enemy, gallops, leaps from Bucephalus in a front flip and lands in a sun-burst
       thrust; kneels, then rises with an open hand: to the strongest.
  Awaken  Lord of Asia: a vigil over the planted sword, a single weep, the lion helm lowered onto his head, a cloak
       swirl as his shadow becomes an army (the change), the blade raised to the brow in salute, guard.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- flip workaround ------------------------------------------------------------------------------------------------
# After a flip=-360 beat the library keeps a -360 pitch offset, so solve() treats every later pose (and the closing
# REST) as airborne: tucked legs, no floor pass. planted() bakes the grounded IK legs and root height into a pose so
# it lands correctly after a flip; clips with a flip end on planted(REST) themselves (end_rest=False).
_CTX = Ctx("Historical", "sword")
_LEGJ = ("RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot")


def planted(spec):
    P, _ = solve(spec, _CTX)
    out = dict(spec, legs={j: tuple(P[j]["r"]) for j in _LEGJ})
    out["lt_p"] = tuple(P["LowerTorso"].get("p", (0, 0, 0)))
    return out


def settle_floor(kit):
    """Library quirk: solve() accepts a pose whose lowest point is up to 0.06 under the floor, but the floor pass
    re-splits any key pair deeper than 0.05 (even two identical keys of a hold) with IK in-betweens solved from a stale
    seed, which can flip an arm 180 degrees. Lift such grounded poses the few hundredths that clear that band."""
    from core_lib import fk, strip, lowest, FLOOR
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
GUARD = S(lt=(-6, -18, 0), lt_p=(0, -0.5, 0), ut=(0, -8, 0), R=(0.35, -0.25, -0.85, 0.78), aim=(0.05, 0.25, -1),
          L=(-0.3, 0.05, -0.75, 0.6), feet=lunge("L", 1.05))
# astride Bucephalus: thighs spread round the barrel of the horse, knees bent, sitting high
RIDE = {"RightUpperLeg": (55, 0, 24), "RightLowerLeg": (-85, 0, 0), "LeftUpperLeg": (55, 0, -24),
        "LeftLowerLeg": (-85, 0, 0)}

# =========================================================================================== M1: Xiphos and sarissa
M1 = [
    # 1. backhand from over the left shoulder, ripped down to the right as the right foot steps in
    Clip([
        K(0.13, S(lt=(4, 34, 0), lt_p=(0, -0.35, 0), ut=(8, 24, 0), head=(0, -10, 0), R=(-0.6, 0.75, 0.1, 0.8),
                  aim=(-0.5, 0.6, 0.6), L=(-0.4, -0.2, -0.6, 0.6), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-20, -30, 0), lt_p=(0, -0.75, 0), ut=(-10, -22, 0), R=(0.75, -0.55, -0.35, 1),
                  aim=(0.6, -0.6, -0.5), L=(-0.75, 0.05, -0.1, 0.75), feet=lunge("L", 1.4)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=-50, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=3.5, size=0.9, count=8, dur=0.3, color="accent", motif="spark")]),
        K(0.16, S(lt=(-14, -24, 0), lt_p=(0, -0.65, 0), ut=(-6, -16, 0), R=(0.6, -0.65, -0.2, 0.95),
                  aim=(0.5, -0.5, -0.7), L=(-0.7, -0.1, -0.1, 0.7), feet=lunge("L", 1.35)), hold=0.08),
    ], notes="Backhand cut from over the left shoulder down to the right."),
    # 2. a jump with the blade straight up, cut vertically on landing
    Clip([
        K(0.15, S(lt=(12, 0, 0), lt_p=(0, 1.1, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(0.2, 1, 0.2, 0.95),
                  aim=(0.1, 0.5, 0.85), L=(-0.6, 0.6, -0.3, 0.85), feet=air(0.5, 0.8), air=True)),
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.85, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.1, -0.45, -0.9, 1),
                 aim=(0.05, -0.75, -0.65), L=(-0.7, -0.2, 0.3, 0.8), feet=lunge("R", 1.45)),
          ease="in", hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=150, tilt=86, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("ring", anchor="front", dist=3.5, radius=4, width=0.8, dur=0.35, color="accent")]),
        K(0.16, S(lt=(-20, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), R=(0.15, -0.55, -0.75, 0.95),
                  aim=(0.05, -0.6, -0.8), L=(-0.65, -0.3, 0.2, 0.8), feet=lunge("R", 1.4)), hold=0.08),
    ], notes="A jump with the xiphos straight up, a vertical cut on landing."),
    # 3. the low cavalry sweep: dropping onto the left knee, blade carried flat across at shin height
    Clip([
        K(0.13, S(lt=(-6, 14, 0), lt_p=(0, -0.6, 0), ut=(0, 34, 0), R=(-0.75, -0.3, -0.35, 0.85),
                  aim=(-0.85, -0.25, 0.2), L=(-0.3, 0.2, -0.7, 0.6), feet=lunge("R", 1.1))),
        K(0.1, S(lt=(-18, -18, 0), lt_p=(0, -1.0, 0), ut=(-6, -40, 0), head=(-8, 0, 0), R=(0.9, -0.45, -0.2, 1),
                 aim=(0.85, -0.4, 0.3), L=(-0.7, 0.3, -0.2, 0.8), feet=lunge("R", 1.6)),
          snap=0.15, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=180, tilt=-4, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.35, color="second", motif="ember")]),
        K(0.16, S(lt=(-10, -16, 0), lt_p=(0, -0.95, 0), ut=(-2, -32, 0), R=(0.8, -0.55, 0.1, 0.95),
                  aim=(0.7, -0.4, 0.55), L=(-0.6, 0.2, -0.3, 0.75), feet=lunge("R", 1.55)), hold=0.08),
    ], notes="A low cavalry sweep at shin height, dropping onto the left knee."),
    # 4. the sarissa: both hands drawn back at the right hip, then driven out together 14 studs (shove 6)
    Clip([
        K(0.16, S(lt=(6, -34, 0), lt_p=(0, -0.7, 0), ut=(4, -20, 0), head=(0, 26, 0), R=(0.45, -0.35, 0.45, 0.6),
                  aim=(0.05, 0.05, -1), L=(0.2, -0.3, 0.1, 0.5), feet=lunge("L", 1.2)), hold=0.06, tremble=1.4),
        K(0.09, S(lt=(-28, 10, 0), lt_p=(0, -0.85, 0), ut=(-10, 6, 0), head=(10, 0, 0), R=(0.05, -0.05, -1, 1),
                  aim=(0, 0, -1), L=(-0.02, -0.1, -1, 0.9), feet=lunge("L", 1.7)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("beam", anchor="tip", length=14, width=3.5, dur=0.35, color="main", impact=True),
              FX("burst", anchor="front", dist=12, size=1.8, count=16, dur=0.45, color="accent", motif="spark"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.18, S(lt=(-22, 8, 0), lt_p=(0, -0.8, 0), ut=(-6, 4, 0), R=(0.1, -0.1, -0.95, 0.95), aim=(0, 0.02, -1),
                  L=(0.0, -0.15, -0.95, 0.85), feet=lunge("L", 1.6)), hold=0.25),
    ], notes="Sarissa thrust: both hands drawn back to the hip and driven out 14 studs; shoves 6."),
]

# =========================================================================================== Z: Gordian Cut
Z = Move(
    tap=Clip([
        # he leans in to study the knot, head cocked, left fingers picking at it
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), head=(-6, 0, 18), L=(-0.1, -0.05, -1, 0.7),
                 lw=(-30, 0, 20), R=(0.35, -0.85, 0.05, 0.9), aim=(0.3, -0.7, -0.6), feet=stand(0.7)), ease="inout",
          fx=[FX("hero", shape="emblem", species="sigil", anchor="front", dist=5, size=8, strike=1.4, dur=2.4,
                 color="second", color2="main")]),
        K(0.2, S(lt=(-18, 6, 0), lt_p=(0, -0.3, 0), ut=(-8, 4, 0), head=(-6, 0, -12), L=(0.05, 0.05, -1, 0.66),
                 lw=(-20, 0, -30), R=(0.35, -0.85, 0.05, 0.9), aim=(0.3, -0.7, -0.6), feet=stand(0.7)),
          ease="inout", hold=0.15),
        # a step back and a shrug
        K(0.22, S(lt=(6, -10, 0), lt_p=(0, -0.25, 0), ut=(8, -6, 0), head=(4, 0, 0), L=(-0.6, -0.2, -0.4, 0.55),
                  lw=(0, 0, 50), R=(0.5, -0.4, -0.3, 0.6), aim=(0.3, 0.1, -0.9), feet=lunge("L", 0.7)),
          ease="inout"),
        # the blade drawn across to the left hip, low and coiled (the windup)
        K(0.2, S(lt=(-14, 38, 0), lt_p=(0, -0.95, 0), ut=(-6, 24, 0), head=(8, -20, 0), R=(-0.6, -0.75, -0.1, 0.8),
                 aim=(-0.45, -0.55, 0.7), L=(-0.4, -0.5, -0.4, 0.6), feet=lunge("L", 1.3)), label="gather",
          hold=0.3, tremble=1.6, fx=[FX("charge", anchor="tip", size=2.2, dur=0.5, color="second")]),
        # THE CUT: a rising bronze cleave through 120 degrees, onto the toes
        K(0.1, S(lt=(10, -36, 0), lt_p=(0, -0.05, 0), ut=(12, -26, 0), head=(-6, 20, 0), R=(0.65, 0.85, -0.3, 1),
                 aim=(0.45, 0.85, -0.2), L=(-0.65, -0.45, -0.25, 0.75), feet=tiptoe(0.65)),
          snap=0.25, hitstop=0.16, hit=True, label="release",
          fx=[FX("slash", anchor="root", radius=22, arc=120, tilt=50, spin=-1, width=3.0, dur=0.4, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=3.4, count=34, dur=1.0, color="second", motif="spark"),
              FX("cone", anchor="front", length=22, angle=120, dur=0.45, color="accent"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # blade held high while the severed gold cords hang and fade
        K(0.3, S(lt=(4, -24, 0), lt_p=(0, -0.3, 0), ut=(6, -16, 0), head=(-2, 10, 0), R=(0.45, 1, -0.05, 1),
                 aim=(0.2, 1, 0.05), L=(-0.6, -0.5, -0.1, 0.7), feet=stand(0.75)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="front", dist=10, size=3.6, count=24, dur=1.8, color="second", motif="rock")]),
    ], notes="Leans in to study the knot, shrugs, coils the blade at his hip, cleaves upward through 120 degrees."),
    strike=strike("cone", knock="none", power=9, reach=22, angle=120),
    hold_fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="tip", dist=4, width=0.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Ox-Head's Charge
X = Move(
    tap=Clip([
        # the sword thrust up into a sun-flash: Bucephalus bursts out of it
        K(0.22, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.1, 1, -0.15, 1),
                  aim=(0.05, 1, -0.1), L=(-0.5, -0.4, -0.3, 0.6), feet=stand(0.7)), ease="inout",
          fx=[FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("hero", shape="beast", species="horse", anchor="root", dist=0, size=16, strike=1.75, dur=3.0,
                 color="dark", color2="main")]),
        # crouch to vault
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.6, -0.3, 0.3, 0.8),
                  aim=(0.4, 0.3, -0.8), L=(-0.5, -0.5, -0.2, 0.7), feet=squat(0.9)), label="gather", hold=0.15,
          tremble=1.4),
        # the vault into the saddle
        K(0.18, S(lt=(-8, 0, 0), lt_p=(0, 2.0, 0), ut=(-4, 0, 0), R=(0.6, 0.2, -0.4, 0.85), aim=(0.3, 0.3, -0.9),
                  L=(-0.3, -0.2, -0.7, 0.75), legs=RIDE, air=True), mark="VFX_Dash", label="release",
          fx=[FX("trail", anchor="root", dur=1.2, width=4.0, afterimages=6, color="dark"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="dark", motif="ink")]),
        # two galloping strides, leaning over the neck, blade levelled: riders in the path are flung aside
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.25, -0.05, -1, 1),
                  aim=(0.05, 0.05, -1), L=(-0.15, -0.3, -0.8, 0.7), legs=RIDE, air=True), ease="inout", hit=True,
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, 2.0, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.25, 0.05, -1, 1),
                  aim=(0.05, 0.1, -1), L=(-0.15, -0.2, -0.8, 0.7), legs=RIDE, air=True), ease="inout"),
        K(0.16, S(lt=(-32, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.25, -0.05, -1, 1),
                  aim=(0.05, 0.05, -1), L=(-0.15, -0.3, -0.8, 0.7), legs=RIDE, air=True), ease="inout", hit=True,
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        # the rear: leaning far back with the horse, sword thrown high
        K(0.24, S(lt=(32, 0, 0), lt_p=(0, 2.8, 0), ut=(14, 0, 0), head=(-18, 0, 0), R=(0.3, 1, 0.2, 1),
                  aim=(0.1, 1, 0.3), L=(-0.2, 0.0, -0.9, 0.8), legs=RIDE, air=True), ease="out", mark="VFX_Rear",
          hold=0.2, tremble=1.4),
        # STAMP: the hooves come down, a 12-stud ring launches them
        K(0.13, S(lt=(-26, 0, 0), lt_p=(0, 1.4, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.3, -0.4, -0.85, 1),
                  aim=(0.1, -0.6, -0.8), L=(-0.2, -0.4, -0.7, 0.8), legs=RIDE, air=True),
          ease="in", hitstop=0.18, hit=True, mark="Impact",
          fx=[FX("ring", anchor="feet", radius=12, width=3.0, count=2, dur=0.6, color="main"),
              FX("cracks", anchor="feet", radius=12, dur=1.4, color="main"),
              FX("burst", anchor="feet", size=3.4, count=34, dur=0.8, color="accent", motif="ember"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # he swings down out of the saddle into a guard
        K(0.14, S(lt=(-10, -10, 0), lt_p=(0, 1.0, 0), ut=(-4, -4, 0), R=(0.35, -0.3, -0.85, 0.85),
                  aim=(0.05, 0.1, -1), L=(-0.3, -0.1, -0.75, 0.65), feet=air(0.6, 0.5), air=True), ease="inout"),
        K(0.2, S(lt=(-8, -18, 0), lt_p=(0, -0.6, 0), ut=(-2, -8, 0), R=(0.35, -0.25, -0.85, 0.78), aim=(0.05, 0.25, -1),
                 L=(-0.3, 0.05, -0.75, 0.6), feet=lunge("L", 1.1)), ease="in", mark="Land", hold=0.45,
          fx=[FX("burst", anchor="feet", size=2.6, count=20, dur=1.6, color="dark", motif="ink")]),
    ], notes="Sword into the sun-flash, a vault onto Bucephalus, two strides, the rear, the stamp, a dismount."),
    strike=strike("line", knock="back", power=9, reach=45, width=10),
    motion=dash("VFX_Dash", "VFX_Rear", 45),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="dark"),
             FX("burst", anchor="feet", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="ember")],
)

# =========================================================================================== C: Barley-Meal City
C = Move(
    tap=Clip([
        # down on one knee, the sword tip drawing the first street line across the ground
        K(0.26, S(lt=(-24, 30, 0), lt_p=(0, -1.3, 0), ut=(-8, 20, 0), head=(-10, 0, 0), R=(-0.4, -0.9, -0.3, 1),
                  aim=(-0.5, -0.8, -0.3), L=(-0.5, -0.4, -0.3, 0.6), feet=kneel("R")), ease="inout",
          fx=[FX("zone", anchor="feet", radius=16, dur=2.4, color="second", runes=True)]),
        K(0.36, S(lt=(-24, -26, 0), lt_p=(0, -1.3, 0), ut=(-8, -18, 0), head=(-10, 0, 0), R=(0.8, -0.6, -0.3, 1),
                  aim=(0.6, -0.8, -0.2), L=(-0.5, -0.4, -0.3, 0.6), feet=kneel("R")), ease="linear",
          fx=[FX("burst", anchor="tip", size=1.0, count=10, dur=0.6, color="accent", motif="spark")]),
        # standing, a pouch at the hip: two wide sowing flings of barley meal with the left hand
        K(0.22, S(lt=(-4, -20, 0), lt_p=(0, -0.5, 0), ut=(-2, -14, 0), L=(0.3, -0.7, 0.15, 0.6),
                  R=(0.5, -0.6, 0.2, 0.8), aim=(0.4, -0.5, -0.7), feet=wide(0.95)), ease="inout", label="gather",
          hold=0.15, tremble=1.0),
        K(0.14, S(lt=(-2, 30, 0), lt_p=(0, -0.45, 0), ut=(0, 22, 0), L=(-0.95, 0.15, -0.3, 1), lw=(-40, 0, 0),
                  R=(0.5, -0.6, 0.2, 0.8), aim=(0.4, -0.5, -0.7), feet=wide(0.95)), snap=0.15, label="release",
          fx=[FX("burst", anchor="hand_l", size=2.4, count=26, dur=0.8, color="second", motif="star"),
              FX("cone", anchor="front", length=16, angle=90, dur=0.5, color="second")]),
        K(0.16, S(lt=(-4, -10, 0), lt_p=(0, -0.5, 0), ut=(-2, -6, 0), L=(0.25, -0.6, -0.2, 0.55),
                  R=(0.5, -0.6, 0.2, 0.8), aim=(0.4, -0.5, -0.7), feet=wide(0.95)), ease="inout"),
        K(0.14, S(lt=(-2, -34, 0), lt_p=(0, -0.45, 0), ut=(0, -24, 0), L=(0.4, 0.3, -0.9, 1), lw=(-40, 0, 0),
                  R=(0.6, -0.5, 0.3, 0.8), aim=(0.5, -0.4, -0.7), feet=wide(0.95)), snap=0.15,
          fx=[FX("burst", anchor="hand_l", size=2.4, count=26, dur=0.8, color="second", motif="star")]),
        # both arms flung up as the white birds pour down: six strikes over two seconds
        K(0.22, S(lt=(12, 0, 0), lt_p=(0, -0.3, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.6, 0.85, -0.1, 1),
                  aim=(0.4, 1, 0), L=(-0.6, 0.85, -0.1, 1), lw=(20, 0, 0), feet=stand(0.75)), ease="out", hold=0.45,
          tremble=1.0, hit=(0.0, 1.0),
          fx=[FX("hero", shape="bird", species="dove", anchor="feet", dist=0, size=24, strike=0.4, dur=2.4,
                 color="core", color2="second"),
              FX("cyclone", anchor="root", radius=16, height=16, dur=1.0, color="core"),
              FX("burst", anchor="root", size=4.0, count=40, dur=2.0, color="core", motif="feather")]),
        # head bowed while the city fills with light: the seers say it will feed the world
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(-22, 0, 0), R=(0.3, -0.6, -0.4, 0.7),
                  aim=(0.05, 1, 0.1), L=(0.05, -0.1, -0.6, 0.45), feet=stand(0.7)), ease="inout", hold=0.5,
          fx=[FX("zone", anchor="feet", radius=16, dur=2.2, dome=True, color="second"),
              FX("burst", anchor="root", size=3.6, count=26, dur=2.0, color="second", motif="feather")]),
    ], notes="Street line drawn on one knee, two sowing flings of barley, arms up as the birds dive, a bowed head."),
    strike=strike("circle", knock="none", power=6, radius=16),
    hold_fx=[FX("zone", anchor="feet", radius=12, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hand_l", size=0.9, count=6, dur=0.4, loop=True, color="second", motif="star")],
)

# =========================================================================================== V: The Gap at Gaugamela
V = Move(
    tap=Clip([
        # the blade levelled at the King: the gold line locks on, arm trembling
        K(0.28, S(lt=(-4, -30, 0), lt_p=(0, -0.55, 0), ut=(0, -18, 0), head=(0, 18, 0), R=(0.15, 0.05, -1, 1),
                  aim=(0.05, 0.02, -1), L=(-0.6, -0.1, 0.1, 0.75), feet=lunge("L", 1.2)), ease="inout",
          label="gather", hold=0.45, tremble=1.4,
          fx=[FX("tether", anchor="tip", dist=70, width=0.8, dur=0.8, color="accent"),
              FX("charge", anchor="tip", size=2.2, dur=0.6, color="accent")]),
        # the wedge: lowered into the charge, Alexander at the point, the Companions thundering behind
        K(0.14, S(lt=(-36, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.2, -0.2, -1, 1),
                  aim=(0.05, 0, -1), L=(-0.75, -0.2, 0.25, 0.85), feet=lunge("L", 1.7)), snap=0.15,
          mark=["VFX_Dash", "SuperArmorStart"], label="release",
          fx=[FX("hero", shape="army", species="army", anchor="root", dist=-6, size=40, strike=0.75, dur=2.6,
                 color="main", color2="second"),
              FX("trail", anchor="root", dur=1.2, width=8.0, afterimages=6, color="main"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.6, color="accent", motif="ember")]),
        # the left arm flings riders aside, the blade stays on the King
        K(0.14, S(lt=(-30, -24, 0), lt_p=(0, -0.8, 0), ut=(-8, -16, 0), head=(18, 10, 0), R=(0.25, -0.15, -1, 1),
                  aim=(0.05, 0, -1), L=(0.45, 0.15, -0.9, 1), lw=(0, 0, -40), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.08, hit=True,
          fx=[FX("cone", anchor="front", length=16, angle=110, dur=0.45, color="second"),
              FX("burst", anchor="front", dist=4, size=1.8, count=16, dur=0.5, color="accent", motif="ember")]),
        K(0.14, S(lt=(-30, 24, 0), lt_p=(0, -0.8, 0), ut=(-8, 16, 0), head=(18, -10, 0), R=(0.25, -0.15, -1, 1),
                  aim=(0.05, 0, -1), L=(-0.9, 0.15, -0.4, 1), lw=(0, 0, 40), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.08, hit=True,
          fx=[FX("cone", anchor="front", length=16, angle=110, dur=0.45, color="second")]),
        # a flying horizontal thrust at the King
        K(0.18, S(lt=(-62, 0, 0), lt_p=(0, 1.8, 0), ut=(-14, 0, 0), head=(36, 0, 0), R=(0.1, -0.05, -1, 1),
                  aim=(0, 0, -1), L=(-0.75, -0.35, -0.2, 0.8), legs=DIVE_AIR, air=True),
          snap=0.15, hitstop=0.2, hit=True, mark=["Impact", "SuperArmorEnd"],
          fx=[FX("beam", anchor="tip", length=24, width=5.0, dur=0.45, color="main", impact=True),
              FX("burst", anchor="front", dist=6, size=4.0, count=40, dur=0.9, color="accent", motif="ember"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        # he lands over the King, blade point-down, the banners snapping past
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, 1.0, 0), ut=(-8, 0, 0), R=(0.15, -0.3, -0.9, 0.95), aim=(0.05, -0.5, -0.85),
                  L=(-0.7, -0.4, -0.1, 0.75), feet=air(0.55, 0.6), air=True), ease="inout"),
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.2, -0.5, -0.7, 0.85),
                 aim=(0.05, -0.85, -0.5), L=(-0.6, -0.4, 0.3, 0.7), feet=lunge("R", 1.3)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=14, width=2.0, dur=0.6, color="main")]),
        K(0.35, S(lt=(-4, -10, 0), lt_p=(0, -0.35, 0), ut=(2, -6, 0), head=(-8, 0, 0), R=(0.25, -0.55, -0.6, 0.75),
                  aim=(0.05, -0.9, -0.4), L=(-0.4, -0.5, 0.0, 0.55), feet=stand(0.75)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=3.6, count=24, dur=1.8, color="main", motif="ember")]),
    ], notes="Blade levelled at the King, a wedge charge flinging riders aside, a flying thrust, standing over him."),
    strike=strike("line", knock="back", power=12, reach=70, width=16),
    motion=dash("VFX_Dash", "Impact", 70),
    hold_fx=[FX("tether", anchor="tip", dist=30, width=0.6, dur=0.4, loop=True, color="accent"),
             FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: To the Strongest
F = Move(
    tap=Clip([
        # no one new is left: he weeps once into his left hand
        K(0.45, S(lt=(-10, 0, 0), lt_p=(0, -0.3, 0), ut=(-12, 0, 0), head=(-24, 0, 0), L=(0.05, 0.6, -0.35, 0.45),
                  R=(0.35, -0.85, 0.05, 0.9), aim=(0.3, -0.7, -0.6), feet=stand(0.65)), ease="inout", hold=0.45,
          fx=[FX("darken", intensity=0.55, dur=8.0),
              FX("burst", anchor="head", size=0.8, count=6, dur=1.0, color="core", motif="drop")]),
        # the blade raised to the Vergina sun, left hand open to the sky (1.2 s windup)
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(16, 0, 0), R=(0.15, 1, -0.1, 1),
                 aim=(0.05, 1, -0.05), L=(-0.6, 0.75, -0.2, 0.95), lw=(30, 0, 0), feet=wide(0.85)), ease="inout",
          hold=0.8, tremble=1.6,
          fx=[FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="second"),
              FX("field", anchor="feet", radius=70, dur=3.0, color="main"),
              FX("charge", anchor="tip", size=5.0, dur=1.0, color="accent")]),
        # a full circle with the blade out: gold roads race to every enemy, the generals ride
        K(0.4, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(1, 0.0, -0.25, 1), aim=(1, 0.05, -0.2),
                 L=(-0.9, -0.2, -0.3, 0.85), feet=wide(1.05)), spin=-360,
          fx=[FX("cracks", anchor="feet", radius=70, dur=2.4, color="second", delay=-0.3),
              FX("slash", anchor="root", radius=14, arc=360, tilt=4, spin=-1, width=2.0, dur=0.45, color="second",
                 particles=True, delay=-0.35),
              FX("summon", anchor="feet", dist=0, count=5, size=8, dur=2.6, color="main")]),
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), R=(0.2, -0.1, -1, 1), aim=(0.05, 0.05, -1),
                  L=(-0.5, -0.3, 0.4, 0.75), feet=wide(1.05)), hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="feet", radius=70, width=4.0, count=2, dur=1.0, color="main"),
              FX("shake", intensity=0.6, dur=0.5)]),
        # astride Bucephalus, two strides toward the strongest
        K(0.22, S(lt=(-28, 0, 0), lt_p=(0, 1.7, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.3, 0.2, -0.9, 1),
                  aim=(0.05, 0.3, -1), L=(-0.15, -0.3, -0.8, 0.7), legs=RIDE, air=True), mark="VFX_Dash",
          fx=[FX("trail", anchor="root", dur=1.2, width=4.0, afterimages=6, color="dark")]),
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, 2.1, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.3, 0.3, -0.9, 1),
                  aim=(0.05, 0.4, -1), L=(-0.15, -0.2, -0.8, 0.7), legs=RIDE, air=True), ease="inout"),
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, 1.7, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.3, 0.2, -0.9, 1),
                  aim=(0.05, 0.3, -1), L=(-0.15, -0.3, -0.8, 0.7), legs=RIDE, air=True), ease="inout"),
        # he springs from the saddle, high, blade back over the shoulder
        K(0.22, S(lt=(14, 0, 0), lt_p=(0, 3.6, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.3, 0.9, 0.35, 1),
                  aim=(0.1, 0.4, 1), L=(-0.7, 0.5, -0.2, 0.85), feet=air(0.5, 0.9), air=True), mark="VFX_Leap",
          fx=[FX("hero", shape="orb", species="sun", anchor="front", dist=8, size=40, strike=0.72, dur=3.2,
                 color="second", color2="main"),
              FX("flash", intensity=0.3, dur=0.15, color="accent")]),
        # a front somersault over the target...
        K(0.34, S(lt=(-10, 0, 0), lt_p=(0, 3.0, 0), ut=(-4, 0, 0), R=(0.2, 0.9, 0.3, 1), aim=(0.05, 0.5, 1),
                  L=(-0.6, 0.4, -0.3, 0.8), feet=air(0.5, 0.9), air=True), flip=-360),
        # ...and THE SUN-BURST: the blade driven down two-handed into the strongest
        K(0.16, planted(S(lt=(-38, 0, 0), lt_p=(0, -1.2, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.08, -0.7, -0.75, 1),
                          aim=(0, -0.9, -0.4), L=(-0.08, -0.7, -0.72, 0.98), feet=wide(1.05, 0.3))),
          ease="in", hitstop=0.32, hit=True, mark=["Impact", "VFX_Final", "Land"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=20, width=5.0, count=4, dur=1.0, color="second"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="accent"),
              FX("burst", anchor="feet", size=8.0, count=55, dur=1.2, color="second", motif="ember"),
              FX("zone", anchor="feet", radius=20, dur=2.4, dome=True, color="main"),
              FX("cracks", anchor="feet", radius=24, dur=2.4, color="main"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.12, planted(S(lt=(-32, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(14, 0, 0),
                          R=(0.08, -0.72, -0.72, 1), aim=(0, -0.9, -0.4), L=(-0.08, -0.72, -0.7, 0.98),
                          feet=wide(1.05, 0.3))), hold=0.6, tremble=0.8),
        # he rises with an open left hand held out: to the strongest
        K(0.5, planted(S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(6, 10, 0), head=(6, -10, 0), L=(-0.55, 0.25, -0.8, 1),
                         lw=(50, 0, 0), R=(0.4, -0.75, -0.2, 0.85), aim=(0.3, -0.6, -0.75), feet=wide(0.9, 0.15))),
          ease="inout", hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="ember")]),
        K(0.38, planted(REST), ease="inout"),
    ], end_rest=False,
        notes="Weeps once, the blade to the sun, gold roads to every enemy, a gallop, a flip from the saddle, a sun-burst."),
    strike=strike("circle", knock="down", power=14, radius=70),
    motion=leap("VFX_Leap", "VFX_Final", 20, 10),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Lord of Asia
AWAKEN = Clip([
    # a vigil: the sword planted point-down before him, both hands on the pommel, head bowed
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 0, 0), head=(-16, 0, 0), R=(0.05, -0.45, -0.6, 0.55),
             aim=(0, -1, -0.15), L=(-0.05, -0.43, -0.6, 0.55), feet=stand(0.7)), ease="inout", hold=0.7,
      fx=[FX("darken", intensity=0.4, dur=7.5), FX("aura", anchor="root", size=1.4, dur=1.6, color="dark")]),
    # the single weep: his left hand to his face
    K(0.45, S(lt=(-10, 0, 0), lt_p=(0, -0.3, 0), ut=(-12, 0, 0), head=(-26, 0, 0), R=(0.05, -0.45, -0.6, 0.55),
              aim=(0, -1, -0.15), L=(0.05, 0.6, -0.35, 0.45), feet=stand(0.7)), ease="inout", hold=0.6,
      fx=[FX("burst", anchor="head", size=0.8, count=6, dur=1.0, color="core", motif="drop")]),
    # he lifts his face; both hands raise the lion helm over his head...
    K(0.5, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.3, 1, -0.2, 0.85),
             aim=(0.6, 0.6, -0.4), L=(-0.3, 1, -0.2, 0.85), feet=stand(0.7)), ease="inout", hold=0.4, tremble=1.2,
      fx=[FX("charge", anchor="head", size=3.0, dur=1.0, color="second"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.4, color="main")]),
    # ...and lower it on: the change, a swirl of Persian purple as his shadow becomes an army
    K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.45, 0.75, -0.1, 0.55),
              aim=(0.6, 0.6, -0.4), L=(-0.45, 0.75, -0.1, 0.55), feet=stand(0.7)), snap=0.15, hitstop=0.15,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("hero", shape="army", species="army", anchor="feet", dist=-14, size=70, strike=0.4, dur=5.0,
             color="dark", color2="main"),
          FX("burst", anchor="root", size=6.0, count=54, dur=1.0, color="core", motif="petal"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="second"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.6, -0.5, 0.3, 0.8), aim=(0.4, 0.3, 0.85),
             L=(-1, 0.1, -0.1, 1), feet=wide(1.0)), spin=360,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("cyclone", anchor="root", radius=10, height=12, dur=0.7, color="dark", delay=-0.3)]),
    # the salute: blade to the brow, then swept out and down to the side as the rose petals fall
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(-0.1, 0.55, -0.6, 0.5),
             aim=(0.0, 1, 0.05), L=(-0.4, -0.6, -0.1, 0.6), feet=stand(0.7)), ease="inout", hold=0.4,
      fx=[FX("burst", anchor="root", size=5.0, count=40, dur=2.4, color="core", motif="petal")]),
    K(0.2, S(lt=(-2, -10, 0), lt_p=(0, -0.35, 0), ut=(2, -6, 0), R=(0.85, -0.45, -0.2, 1), aim=(0.7, -0.6, -0.3),
             L=(-0.4, -0.6, -0.1, 0.6), feet=stand(0.75)), snap=0.15, hold=0.6,
      fx=[FX("slash", anchor="root", radius=10, arc=120, tilt=-40, spin=-1, width=1.6, dur=0.35, color="second")]),
    # into the guard
    K(0.5, GUARD, ease="inout", hold=0.5),
], notes="Vigil over the planted sword, one weep, the lion helm lowered on, a cloak swirl as the army rises, a salute.")

KIT = settle_floor(Kit("Alexander", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN))
