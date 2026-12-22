"""Alexander (Historical, a xiphos in the right hand; the sarissa, the reins and the helm are mimed with both hands):
No More Worlds to Conquer.

v5: staged moves, the Conquest / Weep / World-Sized rule made visible (the Weep clip, the World-Sized carry,
Conquered marks), contact hitstop and sound cues.
  M1   four blows: a backhand cut from over the left shoulder, a jumping overhead cut, a low cavalry sweep dropping to
       one knee, then the sarissa thrust: both hands drawn back to the hip and driven out 14 studs.
  Z    Gordian Cut: he leans in to study the knot, fingers picking at it, a shrug, the blade drawn across to his left
       hip, and a rising cleave through 120 degrees | tail: blade held high while the cut cords hang | hold: the
       blade raised two-handed and chopped straight down, splitting a 50-stud seam.
  X    Ox-Head's Charge: sword up into the sun-flash, a vault onto Bucephalus, three galloping strides with the blade
       levelled (45 studs) | recast: Rear and Stomp, the horse rears and stamps down | tail: he swings down into a
       guard | hold: the vault and a free ride (the Ride loop, the MountedThrust M1).
  C    Barley-Meal City: the street line drawn with the sword tip on one knee, two sowing flings of barley meal, arms
       raised as the white birds dive | tail: head bowed while the seers' prophecy plays out.
  V    The Gap at Gaugamela: the sword levelled at the King (the 0.6 s gold line), a wedge charge at the point, the
       left arm flinging riders aside, a flying thrust at the King, landing past him | recast (on hit): Over the
       King, the blade driven point-down | tail: he straightens over him | hold: Open the Ranks (the Caught extra).
  F    To the Strongest: one tear brushed away, the blade raised to the Vergina sun (1.2 s), a full circle sending
       gold roads to every enemy, a gallop while the generals ride them down, a front flip from the saddle into the
       sun-burst thrust | tail: he rises with an open hand: to the strongest.
  Awaken  Lord of Asia: a vigil over the planted sword, a single weep, the lion helm lowered onto his head, a cloak
       swirl as his shadow becomes an army (the change), the blade raised to the brow in salute, guard.
  Extras  Weep (the signature's 0.8 s weep), WorldSized (upper-body carry while his next move is World-Sized),
          MallianWall (passive: the braced landing and shield), X_Ride (the free ride loop), X_MountedThrust (the
          mounted M1), V_Caught (Open the Ranks: the attacker caught on the sarissas).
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
            if sp is None or sp.get("legs") or sp.get("air") or b.spin or b.flip:      # v5: Cut / Tail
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
          ease="inout", hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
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
# Stage 1 (ends about 0.97 s): the study of the knot, the shrug, the coil, the rising cleave. Tail: blade held high.
# Hold: the two-handed vertical chop down a 50-stud line.
Z = Move(
    tap=Clip([
        # he leans in to study the knot, head cocked, left fingers picking at it
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), head=(-6, 0, 18), L=(-0.1, -0.05, -1, 0.7),
                 lw=(-30, 0, 20), R=(0.35, -0.85, 0.05, 0.9), aim=(0.3, -0.7, -0.6), feet=stand(0.7)), ease="inout",
          fx=[FX("hero", shape="emblem", species="sigil", anchor="front", dist=5, size=8, strike=0.75, dur=1.8,
                 color="second", color2="main")]),
        K(0.12, S(lt=(-18, 6, 0), lt_p=(0, -0.3, 0), ut=(-8, 4, 0), head=(-6, 0, -12), L=(0.05, 0.05, -1, 0.66),
                  lw=(-20, 0, -30), R=(0.35, -0.85, 0.05, 0.9), aim=(0.3, -0.7, -0.6), feet=stand(0.7)),
          ease="inout", hold=0.06),
        # a step back and a shrug
        K(0.16, S(lt=(6, -10, 0), lt_p=(0, -0.25, 0), ut=(8, -6, 0), head=(4, 0, 0), L=(-0.6, -0.2, -0.4, 0.55),
                  lw=(0, 0, 50), R=(0.5, -0.4, -0.3, 0.6), aim=(0.3, 0.1, -0.9), feet=lunge("L", 0.7)),
          ease="inout"),
        # the blade drawn across to the left hip, low and coiled (the warning: the 22-stud arc shows)
        K(0.14, S(lt=(-14, 38, 0), lt_p=(0, -0.95, 0), ut=(-6, 24, 0), head=(8, -20, 0), R=(-0.6, -0.75, -0.1, 0.8),
                  aim=(-0.45, -0.55, 0.7), L=(-0.4, -0.5, -0.4, 0.6), feet=lunge("L", 1.3)), label="gather",
          hold=0.2, tremble=1.6, sfx=["alexander/blade_coil"],
          fx=[FX("charge", anchor="tip", size=2.2, dur=0.3, color="second"),
              FX("cone", anchor="front", length=22, angle=120, dur=0.38, color="dark")]),
        # THE CUT: a rising bronze cleave through 120 degrees, onto the toes
        K(0.1, S(lt=(10, -36, 0), lt_p=(0, -0.05, 0), ut=(12, -26, 0), head=(-6, 20, 0), R=(0.65, 0.85, -0.3, 1),
                 aim=(0.45, 0.85, -0.2), L=(-0.65, -0.45, -0.25, 0.75), feet=tiptoe(0.65)),
          snap=0.25, hitstop=0.15, hit=True, label="release", sfx=["alexander/knot_cut"],
          fx=[FX("slash", anchor="root", radius=22, arc=120, tilt=50, spin=-1, width=3.0, dur=0.4, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=3.4, count=34, dur=1.0, color="second", motif="spark"),
              FX("cone", anchor="front", length=22, angle=120, dur=0.45, color="accent"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        Tail("Blade held high while the severed gold cords hang in the air and fade."),
        K(0.3, S(lt=(4, -24, 0), lt_p=(0, -0.3, 0), ut=(6, -16, 0), head=(-2, 10, 0), R=(0.45, 1, -0.05, 1),
                 aim=(0.2, 1, 0.05), L=(-0.6, -0.5, -0.1, 0.7), feet=stand(0.75)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="front", dist=10, size=3.6, count=24, dur=1.8, color="second", motif="rock")]),
    ], notes="Leans in to study the knot, shrugs, coils the blade at his hip, cleaves upward through 120 degrees "
             "(stage 1); tail: blade held high."),
    release=Clip([
        # the blade swung up and raised high in both hands, the gold cord wound round it
        K(0.16, S(lt=(6, 10, 0), lt_p=(0, -0.45, 0), ut=(8, 6, 0), head=(-4, 0, 0), R=(0.2, 0.9, 0.3, 0.95),
                  aim=(0.05, 0.45, 0.9), L=(-0.05, 0.9, 0.25, 0.9), feet=lunge("L", 1.15)), ease="out",
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.3, color="second")]),
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.4, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.15, 1, 0.25, 0.95),
                 aim=(0.05, 0.4, 0.9), L=(-0.1, 1, 0.2, 0.9), feet=lunge("L", 1.15)), hold=0.08, tremble=1.2),
        # CHOP: straight down, the ground splitting in a crimson seam 50 studs long
        K(0.1, S(lt=(-34, 0, 0), lt_p=(0, -0.9, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.08, -0.6, -0.8, 1),
                 aim=(0, -0.85, -0.5), L=(-0.08, -0.6, -0.78, 0.97), feet=lunge("L", 1.5)), ease="in",
          hitstop=0.2, tier="Heavy", hit=True, mark=["Impact", "VFX_Seam"], sfx=["alexander/knot_cut"],
          fx=[FX("beam", anchor="front", length=50, width=4.0, dur=0.6, color="main", impact=True),
              FX("cracks", anchor="front", dist=25, radius=25, dur=1.6, color="main"),
              FX("burst", anchor="front", dist=4, size=3.0, count=30, dur=0.8, color="second", motif="spark"),
              FX("shake", intensity=0.7, dur=0.35)]),
        K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.08, -0.62, -0.78, 1),
                  aim=(0, -0.85, -0.5), L=(-0.08, -0.62, -0.76, 0.97), feet=lunge("L", 1.5)), hold=0.35),
        # he straightens, flicking the last gold cord off the blade
        K(0.3, S(lt=(-2, -14, 0), lt_p=(0, -0.35, 0), ut=(2, -8, 0), head=(4, 10, 0), R=(0.8, -0.45, -0.25, 0.95),
                 aim=(0.7, -0.55, -0.3), L=(-0.45, -0.5, -0.1, 0.6), feet=stand(0.75)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=0.8, color="second", motif="spark")]),
    ], notes="Hold version (after the 0.8 s coil): the blade raised two-handed and chopped straight down, splitting a "
             "50-stud crimson seam through walls and up to 2 constructs; enemies either side are thrown 10 studs "
             "apart (tier 3)."),
    strike=strike("cone", knock="none", power=9, reach=22, angle=120, stagger=0.4),
    release_strike=strike("line", knock="back", power=10, at="VFX_Seam", reach=50, width=6, sideways=True,
                          constructs=2, through_walls=True),
    hold_fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="tip", dist=4, width=0.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Ox-Head's Charge
# Stage 1 (ends about 1.0 s): sun-flash, the vault, three strides down the 45-stud lane (flung 10 aside). Recast
# (0.8 s): Rear and Stomp, the 12-stud ring that launches 10. Hold: the vault into a free ride.
X = Move(
    tap=Clip([
        # the sword thrust up into a sun-flash: Bucephalus bursts out of it
        K(0.18, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.1, 1, -0.15, 1),
                  aim=(0.05, 1, -0.1), L=(-0.5, -0.4, -0.3, 0.6), feet=stand(0.7)), ease="inout",
          sfx=["alexander/sun_flash"],
          fx=[FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("hero", shape="beast", species="horse", anchor="root", dist=0, size=16, strike=0.3, dur=2.6,
                 color="dark", color2="main"),
              FX("cone", anchor="front", length=45, angle=14, dur=0.3, color="dark")]),
        # crouch to vault
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.6, -0.3, 0.3, 0.8),
                  aim=(0.4, 0.3, -0.8), L=(-0.5, -0.5, -0.2, 0.7), feet=squat(0.9)), label="gather", hold=0.1,
          tremble=1.4),
        # the vault into the saddle
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, 2.0, 0), ut=(-4, 0, 0), R=(0.6, 0.2, -0.4, 0.85), aim=(0.3, 0.3, -0.9),
                  L=(-0.3, -0.2, -0.7, 0.75), legs=RIDE, air=True), mark="VFX_Dash", label="release",
          sfx=["alexander/hoofbeats"],
          fx=[FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=6, color="dark"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="dark", motif="ink")]),
        # three galloping strides, leaning over the neck, blade levelled: enemies in the lane are flung 10 aside
        K(0.15, S(lt=(-30, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.25, -0.05, -1, 1),
                  aim=(0.05, 0.05, -1), L=(-0.15, -0.3, -0.8, 0.7), legs=RIDE, air=True), ease="inout",
          hitstop=0.06, hit=True,
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        K(0.15, S(lt=(-18, 0, 0), lt_p=(0, 2.0, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.25, 0.05, -1, 1),
                  aim=(0.05, 0.1, -1), L=(-0.15, -0.2, -0.8, 0.7), legs=RIDE, air=True), ease="inout"),
        K(0.15, S(lt=(-26, 0, 0), lt_p=(0, 1.7, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(0.25, 0.0, -1, 1),
                  aim=(0.05, 0.08, -1), L=(-0.15, -0.25, -0.8, 0.7), legs=RIDE, air=True), ease="inout",
          mark="VFX_ChargeEnd",
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        Cut("Rear and Stomp", window=0.8, strike=strike("circle", knock="up", power=10, radius=12),
            notes="0.8 s: Bucephalus rears and stamps, a 12-stud ring that launches 10 studs (his combo starter), "
                  "but he stops dead and is easy to hit as he rears; skip it to ride on out and get 20% of the "
                  "cooldown back."),
        # the rear: leaning far back with the horse, sword thrown high
        K(0.22, S(lt=(32, 0, 0), lt_p=(0, 2.8, 0), ut=(14, 0, 0), head=(-18, 0, 0), R=(0.3, 1, 0.2, 1),
                  aim=(0.1, 1, 0.3), L=(-0.2, 0.0, -0.9, 0.8), legs=RIDE, air=True), ease="out", mark="VFX_Rear",
          hold=0.12, tremble=1.4),
        # STAMP: the hooves come down, a 12-stud ring launches them
        K(0.13, S(lt=(-26, 0, 0), lt_p=(0, 1.4, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.3, -0.4, -0.85, 1),
                  aim=(0.1, -0.6, -0.8), L=(-0.2, -0.4, -0.7, 0.8), legs=RIDE, air=True),
          ease="in", hitstop=0.2, tier="Heavy", hit=True, mark="Impact", sfx=["alexander/rear_stomp"],
          fx=[FX("ring", anchor="feet", radius=12, width=3.0, count=2, dur=0.6, color="main"),
              FX("cracks", anchor="feet", radius=12, dur=1.4, color="main"),
              FX("burst", anchor="feet", size=3.4, count=34, dur=0.8, color="accent", motif="ember"),
              FX("shake", intensity=0.7, dur=0.35)]),
        Tail("He swings down out of the saddle into his guard; amber hoofprints fade behind him."),
        K(0.14, S(lt=(-10, -10, 0), lt_p=(0, 1.0, 0), ut=(-4, -4, 0), R=(0.35, -0.3, -0.85, 0.85),
                  aim=(0.05, 0.1, -1), L=(-0.3, -0.1, -0.75, 0.65), feet=air(0.6, 0.5), air=True), ease="inout"),
        K(0.2, S(lt=(-8, -18, 0), lt_p=(0, -0.6, 0), ut=(-2, -8, 0), R=(0.35, -0.25, -0.85, 0.78), aim=(0.05, 0.25, -1),
                 L=(-0.3, 0.05, -0.75, 0.6), feet=lunge("L", 1.1)), ease="in", mark="Land", hold=0.45,
          fx=[FX("burst", anchor="feet", size=2.6, count=20, dur=1.6, color="dark", motif="ink")]),
    ], notes="Sword into the sun-flash, a vault onto Bucephalus, three strides (stage 1); recast: Rear and Stomp; "
             "tail: a dismount into the guard."),
    release=Clip([
        # the vault into the saddle from the crouch
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, 2.0, 0), ut=(-4, 0, 0), R=(0.6, 0.2, -0.4, 0.85), aim=(0.3, 0.3, -0.9),
                  L=(-0.3, -0.2, -0.7, 0.75), legs=RIDE, air=True), mark="VFX_Dash", sfx=["alexander/hoofbeats"],
          fx=[FX("trail", anchor="root", dur=1.4, width=4.0, afterimages=6, color="dark"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="dark", motif="ink")]),
        # the first stride tramples anyone in front of the horse
        K(0.16, S(lt=(-26, 0, 0), lt_p=(0, 1.6, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(0.3, 0.2, -0.9, 1),
                  aim=(0.05, 0.3, -1), L=(-0.1, -0.35, -0.6, 0.6), legs=RIDE, air=True), ease="inout",
          hitstop=0.06, hit=True,
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.5, color="main", motif="ember")]),
        # he gathers the reins in his left fist and sits up, the sarissa couched: free to ride (the Ride loop)
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, 1.9, 0), ut=(-4, 0, 0), head=(10, 0, 0), R=(0.35, 0.05, -0.9, 0.9),
                 aim=(0.05, 0.15, -1), L=(-0.05, -0.25, -0.55, 0.55), legs=RIDE, air=True), ease="inout",
          hold=0.3),
        K(0.18, S(lt=(-24, 0, 0), lt_p=(0, 1.65, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(0.35, 0.0, -0.9, 0.9),
                  aim=(0.05, 0.1, -1), L=(-0.05, -0.3, -0.55, 0.55), legs=RIDE, air=True), ease="inout"),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, 1.9, 0), ut=(-4, 0, 0), head=(10, 0, 0), R=(0.35, 0.05, -0.9, 0.9),
                  aim=(0.05, 0.15, -1), L=(-0.05, -0.25, -0.55, 0.55), legs=RIDE, air=True), ease="inout",
          hold=0.25),
    ], end_rest=False,
        notes="Hold version: the vault onto Bucephalus and the first trampling stride, then he sits up with the reins "
              "in his fist: up to 4 s of free riding (the X_Ride loop; M1 becomes X_MountedThrust)."),
    strike=strike("line", knock="back", power=10, reach=45, width=10),
    motion=dash("VFX_Dash", "VFX_ChargeEnd", 45),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="dark"),
             FX("burst", anchor="feet", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="ember")],
)

# =========================================================================================== C: Barley-Meal City
# Stage 1 (ends about 1.25 s): the grid appears as the sword tip touches the ground, the street line drawn, two
# sowing flings, and 0.8 s after the grid the white birds dive (6 strikes over 2 s, timed by game code from the
# HitStart). Tail: the bowed head.
C = Move(
    tap=Clip([
        # down on one knee, the sword tip on the ground: the barley grid appears (the warning, 0.8 s)
        K(0.14, S(lt=(-24, 30, 0), lt_p=(0, -1.3, 0), ut=(-8, 20, 0), head=(-10, 0, 0), R=(-0.4, -0.9, -0.3, 1),
                  aim=(-0.5, -0.8, -0.3), L=(-0.5, -0.4, -0.3, 0.6), feet=kneel("R")), ease="inout",
          mark="VFX_Grid", sfx=["alexander/barley_sow"],
          fx=[FX("zone", anchor="feet", radius=16, dur=3.0, color="second", runes=True)]),
        # the street line drawn across
        K(0.24, S(lt=(-24, -26, 0), lt_p=(0, -1.3, 0), ut=(-8, -18, 0), head=(-10, 0, 0), R=(0.8, -0.6, -0.3, 1),
                  aim=(0.6, -0.8, -0.2), L=(-0.5, -0.4, -0.3, 0.6), feet=kneel("R")), ease="linear",
          fx=[FX("burst", anchor="tip", size=1.0, count=10, dur=0.6, color="accent", motif="spark")]),
        # standing, a pouch at the hip...
        K(0.12, S(lt=(-4, -20, 0), lt_p=(0, -0.5, 0), ut=(-2, -14, 0), L=(0.3, -0.7, 0.15, 0.6),
                  R=(0.5, -0.6, 0.2, 0.8), aim=(0.4, -0.5, -0.7), feet=wide(0.95)), ease="inout", label="gather"),
        # ...two wide sowing flings of barley meal with the left hand
        K(0.1, S(lt=(-2, 30, 0), lt_p=(0, -0.45, 0), ut=(0, 22, 0), L=(-0.95, 0.15, -0.3, 1), lw=(-40, 0, 0),
                 R=(0.5, -0.6, 0.2, 0.8), aim=(0.4, -0.5, -0.7), feet=wide(0.95)), snap=0.15, label="release",
          fx=[FX("burst", anchor="hand_l", size=2.4, count=26, dur=0.8, color="second", motif="star"),
              FX("cone", anchor="front", length=16, angle=90, dur=0.5, color="second")]),
        K(0.1, S(lt=(-2, -34, 0), lt_p=(0, -0.45, 0), ut=(0, -24, 0), L=(0.4, 0.3, -0.9, 1), lw=(-40, 0, 0),
                 R=(0.6, -0.5, 0.3, 0.8), aim=(0.5, -0.4, -0.7), feet=wide(0.95)), snap=0.15,
          fx=[FX("burst", anchor="hand_l", size=2.4, count=26, dur=0.8, color="second", motif="star")]),
        # both arms flung up as the white birds pour down (0.8 s after the grid)
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, -0.3, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.6, 0.85, -0.1, 1),
                  aim=(0.4, 1, 0), L=(-0.6, 0.85, -0.1, 1), lw=(20, 0, 0), feet=stand(0.75)), ease="out", hold=0.3,
          tremble=1.0, hit=(0.0, 0.3), mark="VFX_Birds", sfx=["alexander/bird_wings"],
          fx=[FX("hero", shape="bird", species="dove", anchor="feet", dist=0, size=24, strike=0.2, dur=2.4,
                 color="core", color2="second"),
              FX("cyclone", anchor="root", radius=16, height=16, dur=2.0, color="core"),
              FX("burst", anchor="root", size=4.0, count=40, dur=2.0, color="core", motif="feather")]),
        Tail("Head bowed while the birds devour the streets and the city fills with light: it will feed the world."),
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), head=(-22, 0, 0), R=(0.3, -0.6, -0.4, 0.7),
                  aim=(0.05, 1, 0.1), L=(0.05, -0.1, -0.6, 0.45), feet=stand(0.7)), ease="inout", hold=0.5,
          fx=[FX("zone", anchor="feet", radius=16, dur=2.2, dome=True, color="second"),
              FX("burst", anchor="root", size=3.6, count=26, dur=2.0, color="second", motif="feather")]),
    ], notes="Street line drawn on one knee, two sowing flings of barley, arms up as the birds dive (stage 1); tail: "
             "a bowed head."),
    strike=strike("circle", knock="none", power=6, radius=16, at="VFX_Birds", ticks=6, over=2.0, slow=0.3),
    release_strike=strike("circle", knock="none", power=6, radius=16, centre=40, at="VFX_Birds", ticks=6, over=2.0,
                          slow=0.3, waves_per_conquest=1, tier4_at=5),
    hold_fx=[FX("zone", anchor="feet", radius=12, dur=0.4, loop=True, color="second"),
             FX("burst", anchor="hand_l", size=0.9, count=6, dur=0.4, loop=True, color="second", motif="star")],
)

# =========================================================================================== V: The Gap at Gaugamela
# Stage 1 (ends about 1.42 s): the 0.6 s gold line on the King, the wedge, riders flung aside, the flying thrust
# (knockdown), landing past him. Recast (on hit, 0.6 s): Over the King. Hold: Open the Ranks.
V = Move(
    tap=Clip([
        # the blade levelled at the King: the gold line locks on for 0.6 s, arm trembling
        K(0.2, S(lt=(-4, -30, 0), lt_p=(0, -0.55, 0), ut=(0, -18, 0), head=(0, 18, 0), R=(0.15, 0.05, -1, 1),
                 aim=(0.05, 0.02, -1), L=(-0.6, -0.1, 0.1, 0.75), feet=lunge("L", 1.2)), ease="inout",
          label="gather", hold=0.4, tremble=1.4, sfx=["alexander/gold_line"],
          fx=[FX("tether", anchor="tip", dist=70, width=0.8, dur=0.6, color="accent"),
              FX("charge", anchor="tip", size=2.2, dur=0.5, color="accent")]),
        # the wedge: lowered into the charge, Alexander at the point, the Companions thundering behind
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.2, -0.2, -1, 1),
                 aim=(0.05, 0, -1), L=(-0.75, -0.2, 0.25, 0.85), feet=lunge("L", 1.7)), snap=0.15,
          mark=["VFX_Dash", "SuperArmorStart"], label="release", sfx=["alexander/wedge_charge"],
          fx=[FX("hero", shape="army", species="army", anchor="root", dist=-6, size=40, strike=0.5, dur=2.4,
                 color="main", color2="second"),
              FX("trail", anchor="root", dur=1.0, width=8.0, afterimages=6, color="main"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.6, color="accent", motif="ember")]),
        # the left arm flings riders aside, the blade stays on the King
        K(0.1, S(lt=(-30, -24, 0), lt_p=(0, -0.8, 0), ut=(-8, -16, 0), head=(18, 10, 0), R=(0.25, -0.15, -1, 1),
                 aim=(0.05, 0, -1), L=(0.45, 0.15, -0.9, 1), lw=(0, 0, -40), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.07, hit=True,
          fx=[FX("cone", anchor="front", length=16, angle=110, dur=0.45, color="second"),
              FX("burst", anchor="front", dist=4, size=1.8, count=16, dur=0.5, color="accent", motif="ember")]),
        K(0.1, S(lt=(-30, 24, 0), lt_p=(0, -0.8, 0), ut=(-8, 16, 0), head=(18, -10, 0), R=(0.25, -0.15, -1, 1),
                 aim=(0.05, 0, -1), L=(-0.9, 0.15, -0.4, 1), lw=(0, 0, 40), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.07, hit=True,
          fx=[FX("cone", anchor="front", length=16, angle=110, dur=0.45, color="second")]),
        # a flying horizontal thrust at the King: the full hit and a knockdown
        K(0.14, S(lt=(-62, 0, 0), lt_p=(0, 1.8, 0), ut=(-14, 0, 0), head=(36, 0, 0), R=(0.1, -0.05, -1, 1),
                  aim=(0, 0, -1), L=(-0.75, -0.35, -0.2, 0.8), legs=DIVE_AIR, air=True),
          snap=0.15, hitstop=0.2, tier="Heavy", hit=(0.0, 0.1), mark=["Impact", "SuperArmorEnd"],
          fx=[FX("beam", anchor="tip", length=24, width=5.0, dur=0.45, color="main", impact=True),
              FX("burst", anchor="front", dist=6, size=4.0, count=40, dur=0.9, color="accent", motif="ember"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.8, dur=0.4)]),
        # he lands past the King, blade still levelled
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.2, -0.2, -0.95, 0.95),
                 aim=(0.05, -0.1, -1), L=(-0.65, -0.3, 0.25, 0.75), feet=lunge("L", 1.35)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=14, width=2.0, dur=0.6, color="main")]),
        Cut("Over the King", window=0.6, on_hit=True, strike=strike("point", knock="down", power=2),
            notes="Only if the thrust struck the King, 0.6 s: he springs back onto the knocked-down King and drives "
                  "the blade point-down (Heavy, Payoff; +20% if Conquered). Skip it to carry on out of the gap, "
                  "clear of the crowd he just split."),
        # a short spring back over the King...
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, 1.2, 0), ut=(-4, 0, 0), R=(0.15, 0.6, -0.4, 0.95), aim=(0.05, 0.6, -0.8),
                  L=(-0.7, -0.4, -0.1, 0.75), feet=air(0.55, 0.6), air=True), ease="out", mark="VFX_Spring"),
        # ...and the blade driven point-down into him
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.2, -0.65, -0.7, 0.95),
                  aim=(0.05, -0.9, -0.45), L=(-0.6, -0.4, 0.3, 0.7), feet=lunge("R", 1.3)), ease="in",
          hitstop=0.2, tier="Heavy", hit=True, hold=0.1, payoff=True, mark="VFX_OverKing",
          sfx=["alexander/sun_burst"],
          fx=[FX("ring", anchor="feet", radius=8, width=2.4, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=2, size=3.0, count=30, dur=0.8, color="accent", motif="ember"),
              FX("shake", intensity=0.6, dur=0.3)]),
        Tail("He straightens over the King, blade lowered, the ghost banners snapping past."),
        K(0.35, S(lt=(-4, -10, 0), lt_p=(0, -0.35, 0), ut=(2, -6, 0), head=(-8, 0, 0), R=(0.25, -0.55, -0.6, 0.75),
                  aim=(0.05, -0.9, -0.4), L=(-0.4, -0.5, 0.0, 0.55), feet=stand(0.75)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=3.6, count=24, dur=1.8, color="main", motif="ember")]),
    ], notes="Blade levelled at the King, a wedge charge flinging riders aside, a flying thrust, landing past him "
             "(stage 1); recast: Over the King; tail: standing over him."),
    release=Clip([
        # Open the Ranks: he steps aside and sweeps his left arm open like a gate, the pike wall parts
        K(0.16, S(lt=(-4, 40, 0), lt_p=(0, -0.6, 0), ut=(0, 24, 0), head=(0, -30, 0), R=(0.3, -0.1, -0.95, 0.9),
                  aim=(0.05, 0.05, -1), L=(-1, 0.1, 0.2, 1), feet=wide(1.1)), ease="out", mark="ParryStart",
          sfx=["alexander/ranks_open"],
          fx=[FX("shield", anchor="root", radius=6, dur=1.5, color="second"),
              FX("spikes", anchor="front", dist=3, pattern="line", length=14, count=6, height=6, dur=1.5,
                 color="main")]),
        K(0.3, S(lt=(-6, 42, 0), lt_p=(0, -0.65, 0), ut=(-2, 26, 0), head=(0, -32, 0), R=(0.3, -0.12, -0.95, 0.9),
                 aim=(0.05, 0.05, -1), L=(-1, 0.05, 0.25, 1), feet=wide(1.1)), ease="inout", hold=0.9,
          tremble=0.6),
        # nothing came: the ranks swing shut across the gap, the pikes jabbing anyone standing in it
        K(0.12, S(lt=(-18, -10, 0), lt_p=(0, -0.7, 0), ut=(-6, -6, 0), head=(6, 0, 0), R=(0.2, -0.1, -1, 1),
                  aim=(0.05, 0, -1), L=(0.2, 0.0, -0.9, 0.9), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.08,
          hit=True, mark="ParryEnd",
          fx=[FX("spikes", anchor="front", dist=3, pattern="line", length=10, count=5, height=5, dur=0.5,
                 color="second")]),
        K(0.3, GUARD, ease="inout", hold=0.3),
    ], notes="Hold version, Open the Ranks (up to 1.5 s): he stands aside with the gate of pikes open; the first "
             "charge, dash or projectile at him passes through and the attacker is caught (the V_Caught extra, "
             "0.8 s stun). If nothing comes, the ranks close with a light jab."),
    strike=strike("line", knock="back", power=15, reach=70, width=16),
    motion=dash("VFX_Dash", "Impact", 70),
    release_strike=strike("point", knock="none", power=0, damage=False, stun=0.8, catch="first charge, dash or "
                                                                                       "projectile"),
    release_motion=False,
    hold_fx=[FX("tether", anchor="tip", dist=30, width=0.6, dur=0.4, loop=True, color="accent"),
             FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: To the Strongest
# Stage 1 (ends as he lands the sun-burst): a tear brushed away and the blade raised (1.2 s windup), the circle that
# sends the gold roads, the gallop while the generals ride them down 1 s later (knockdown), the leap and flip from
# the saddle, the sun-burst. Tail: rising with the open hand. Super armour from the circle to the landing.
F = Move(
    tap=Clip([
        # no one new is left: he brushes a single tear away with his left hand
        K(0.25, S(lt=(-10, 0, 0), lt_p=(0, -0.3, 0), ut=(-12, 0, 0), head=(-24, 0, 0), L=(0.05, 0.6, -0.35, 0.45),
                  R=(0.35, -0.85, 0.05, 0.9), aim=(0.3, -0.7, -0.6), feet=stand(0.65)), ease="inout", hold=0.15,
          sfx=["alexander/weep"],
          fx=[FX("darken", intensity=0.55, dur=8.0),
              FX("burst", anchor="head", size=0.8, count=6, dur=1.0, color="second", motif="drop")]),
        # the blade raised to the Vergina sun, left hand open to the sky
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(16, 0, 0), R=(0.15, 1, -0.1, 1),
                 aim=(0.05, 1, -0.05), L=(-0.6, 0.75, -0.2, 0.95), lw=(30, 0, 0), feet=wide(0.85)), ease="inout",
          hold=0.5, tremble=1.6, sfx=["alexander/sun_blaze"],
          fx=[FX("rays", anchor="feet", radius=60, count=16, height=160, dur=2.2, color="second"),
              FX("field", anchor="feet", radius=70, dur=3.0, color="main"),
              FX("charge", anchor="tip", size=5.0, dur=0.8, color="accent")]),
        # a full circle with the blade out: gold roads race to every enemy
        K(0.4, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(1, 0.0, -0.25, 1), aim=(1, 0.05, -0.2),
                 L=(-0.9, -0.2, -0.3, 0.85), feet=wide(1.05)), spin=-360, mark=["SuperArmorStart", "VFX_Roads"],
          fx=[FX("cracks", anchor="feet", radius=70, dur=2.4, color="second", delay=-0.3),
              FX("slash", anchor="root", radius=14, arc=360, tilt=4, spin=-1, width=2.0, dur=0.45, color="second",
                 particles=True, delay=-0.35),
              FX("summon", anchor="feet", dist=0, count=5, size=8, dur=2.6, color="main")]),
        # astride Bucephalus, galloping toward the strongest while the generals ride down the roads...
        K(0.25, S(lt=(-28, 0, 0), lt_p=(0, 1.7, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.3, 0.2, -0.9, 1),
                  aim=(0.05, 0.3, -1), L=(-0.15, -0.3, -0.8, 0.7), legs=RIDE, air=True), mark="VFX_Dash",
          sfx=["alexander/hoofbeats"],
          fx=[FX("trail", anchor="root", dur=1.4, width=4.0, afterimages=6, color="dark")]),
        K(0.25, S(lt=(-16, 0, 0), lt_p=(0, 2.1, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.3, 0.3, -0.9, 1),
                  aim=(0.05, 0.4, -1), L=(-0.15, -0.2, -0.8, 0.7), legs=RIDE, air=True), ease="inout"),
        K(0.25, S(lt=(-30, 0, 0), lt_p=(0, 1.7, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.3, 0.2, -0.9, 1),
                  aim=(0.05, 0.3, -1), L=(-0.15, -0.3, -0.8, 0.7), legs=RIDE, air=True), ease="inout"),
        # ...1 s after the roads, each general strikes: knockdown
        K(0.25, S(lt=(-18, 0, 0), lt_p=(0, 2.1, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.3, 0.35, -0.9, 1),
                  aim=(0.05, 0.45, -1), L=(-0.15, -0.2, -0.8, 0.7), legs=RIDE, air=True), ease="inout",
          hitstop=0.18, tier="Heavy", hit=True, mark="VFX_Riders",
          fx=[FX("ring", anchor="feet", radius=70, width=4.0, count=2, dur=1.0, color="main"),
              FX("shake", intensity=0.6, dur=0.5)]),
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
          ease="in", hitstop=0.32, hit=True, payoff=True, mark=["Impact", "VFX_Final", "Land", "SuperArmorEnd"],
          sfx=["alexander/sun_burst"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=20, width=5.0, count=4, dur=1.0, color="second"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="accent"),
              FX("burst", anchor="feet", size=8.0, count=55, dur=1.2, color="second", motif="ember"),
              FX("zone", anchor="feet", radius=20, dur=2.4, dome=True, color="main"),
              FX("cracks", anchor="feet", radius=24, dur=2.4, color="main"),
              FX("shake", intensity=1.2, dur=0.9)]),
        Tail("Down in the thrust a moment, then he rises with an open left hand held out: to the strongest."),
        K(0.12, planted(S(lt=(-32, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(14, 0, 0),
                          R=(0.08, -0.72, -0.72, 1), aim=(0, -0.9, -0.4), L=(-0.08, -0.72, -0.7, 0.98),
                          feet=wide(1.05, 0.3))), hold=0.5, tremble=0.8),
        K(0.5, planted(S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(6, 10, 0), head=(6, -10, 0), L=(-0.55, 0.25, -0.8, 1),
                         lw=(50, 0, 0), R=(0.4, -0.75, -0.2, 0.85), aim=(0.3, -0.6, -0.75), feet=wide(0.9, 0.15))),
          ease="inout", hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="ember")]),
        K(0.38, planted(REST), ease="inout"),
    ], end_rest=False,
        notes="A tear brushed away, the blade to the sun, gold roads to every enemy, a gallop as the generals strike, "
              "a flip from the saddle into the sun-burst (stage 1); tail: he rises, open hand: to the strongest."),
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
      sfx=["alexander/weep"], fx=[FX("burst", anchor="head", size=0.8, count=6, dur=1.0, color="core", motif="drop")]),
    # he lifts his face; both hands raise the lion helm over his head...
    K(0.5, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.3, 1, -0.2, 0.85),
             aim=(0.6, 0.6, -0.4), L=(-0.3, 1, -0.2, 0.85), feet=stand(0.7)), ease="inout", hold=0.4, tremble=1.2,
      sfx=["alexander/helm"], fx=[FX("charge", anchor="head", size=3.0, dur=1.0, color="second"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.4, color="main")]),
    # ...and lower it on: the change, a swirl of Persian purple as his shadow becomes an army
    K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.45, 0.75, -0.1, 0.55),
              aim=(0.6, 0.6, -0.4), L=(-0.45, 0.75, -0.1, 0.55), feet=stand(0.7)), snap=0.15, hitstop=0.15,
      mark=["ModelSwap", "VFX_Awaken"], sfx=["alexander/world_sized"],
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
             L=(-0.4, -0.6, -0.1, 0.6), feet=stand(0.75)), snap=0.15, hold=0.6, sfx=["alexander/conquest"],
      fx=[FX("slash", anchor="root", radius=10, arc=120, tilt=-40, spin=-1, width=1.6, dur=0.35, color="second")]),
    # into the guard
    K(0.5, GUARD, ease="inout", hold=0.5),
], notes="Vigil over the planted sword, one weep, the lion helm lowered on, a cloak swirl as the army rises, a salute.")

# =========================================================================================== extras
# The weep (signature): 3+ Conquest and no un-Conquered enemy within 60 studs - 0.8 s down on one knee, a gold tear,
# then up with his chin raised (VFX_WeepEnd at 0.8 s: he can act; the next move within 6 s is World-Sized)
WEEP = Extra("Weep", Clip([
    K(0.14, S(lt=(-12, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(-20, 0, 0), R=(0.55, -0.55, -0.2, 0.75),
              aim=(-0.2, -0.3, -0.95), L=(0.05, 0.55, -0.35, 0.45), feet=kneel("R")), ease="out",
      sfx=["alexander/weep"], fx=[FX("aura", anchor="root", size=1.2, dur=0.8, color="dark")]),
    K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(-28, 0, 0), R=(0.55, -0.6, -0.2, 0.75),
             aim=(-0.2, -0.35, -0.95), L=(0.08, 0.6, -0.3, 0.42), feet=kneel("R")), ease="inout", hold=0.3,
      mark="VFX_Tear", fx=[FX("burst", anchor="head", size=0.8, count=4, dur=1.0, color="second", motif="drop")]),
    # he rises, chin up, the blade lifted: the world is new again
    K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.45, 0.3, -0.6, 0.8),
              aim=(0.1, 0.9, -0.4), L=(-0.55, -0.4, -0.2, 0.6), feet=stand(0.75)), ease="inout",
      mark="VFX_WeepEnd", sfx=["alexander/world_sized"],
      fx=[FX("rays", anchor="feet", radius=14, count=16, height=40, dur=1.0, color="second"),
          FX("flash", intensity=0.3, dur=0.12, color="accent")]),
], notes="The weep (No More Worlds to Conquer): 0.8 s down on one knee, a hand to his eyes, a gold tear falls; he "
         "rises chin up and his next move within 6 s is World-Sized (he takes 25% less damage while weeping)."),
    role="outcome")

# World-Sized ready (6 s after the weep): upper-body carry over his locomotion - the blade held point-up beside his
# head, the left hand open and slowly tracing the horizon, a bronze sun glint at the tip
_WS = S(lt=(0, 6, 0), lt_p=(0, -0.3, 0), ut=(4, 4, 0), head=(-6, 0, 0), R=(0.4, 0.7, -0.25, 0.7),
        aim=(0.05, 1, 0.1), L=(-0.9, 0.15, -0.35, 0.95), lw=(40, 0, 0), feet=stand(0.7))
WORLD_SIZED = Extra("WorldSized", Clip([
    K(0, _WS, fx=[FX("burst", anchor="tip", size=1.2, count=10, dur=0.8, color="second", motif="spark"),
                  FX("aura", anchor="root", size=1.6, dur=1.0, color="second")]),
    K(0.5, tweak(_WS, L=(-0.6, 0.2, -0.8, 0.95), head=(-6, 12, 0)), ease="inout"),
    K(0.5, tweak(_WS, L=(-0.95, 0.1, 0.0, 0.95), head=(-6, -8, 0)), ease="inout"),
], loop=True, mask="upper", notes="World-Sized (upper body loop): the blade point-up beside his head, the open left "
                                    "hand tracing the horizon; his next move is double size."), role="overlay")

# Passive, The Mallian Wall: landing from a dash or charge with 3+ enemies within 15 studs - he lands, plants his
# feet wide, back straight as if to a tree, blade up and left forearm braced across: a 12% shield for 4 s
MALLIAN_WALL = Extra("MallianWall", Clip([
    K(0.08, S(lt=(-10, 0, 0), lt_p=(0, 0.6, 0), ut=(-4, 0, 0), R=(0.35, -0.2, -0.8, 0.8), aim=(0.05, 0.3, -1),
              L=(-0.4, -0.2, -0.5, 0.6), feet=air(0.55, 0.5), air=True), ease="out"),
    K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.4, -0.3, -0.7, 0.8),
             aim=(0.05, 0.4, -1), L=(-0.45, -0.3, -0.4, 0.6), feet=wide(1.15)), ease="in", mark="Land"),
    K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.55, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.35, 0.45, -0.55, 0.75),
              aim=(0.05, 1, -0.15), L=(0.15, 0.1, -0.55, 0.5), lw=(0, 0, 60), feet=wide(1.15)), snap=0.15,
      hitstop=0.06, mark="VFX_Wall", sfx=["alexander/mallian_wall"],
      fx=[FX("shield", anchor="root", radius=5, dur=1.2, color="second"),
          FX("ring", anchor="feet", radius=15, width=1.6, dur=0.6, color="main")]),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(-2, 0, 0), R=(0.35, 0.4, -0.6, 0.75),
             aim=(0.05, 1, -0.2), L=(0.12, 0.1, -0.55, 0.5), lw=(0, 0, 60), feet=wide(1.15)), ease="inout",
      hold=0.3),
], notes="Passive, The Mallian Wall: landing among 3+ enemies he plants his feet wide, back straight, blade up and "
         "forearm braced: a 12% max-health shield for 4 s."), role="passive")

# X hold: the free ride (up to 4 s at 40 studs/s), rocking with the gallop, reins in the left fist, sarissa couched
_RIDE_A = S(lt=(-24, 0, 0), lt_p=(0, 1.65, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(0.35, 0.0, -0.9, 0.9),
            aim=(0.05, 0.1, -1), L=(-0.05, -0.3, -0.55, 0.55), legs=RIDE, air=True)
RIDE_LOOP = Extra("Ride", Clip([
    K(0, _RIDE_A, fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=3, color="dark"),
                      FX("burst", anchor="feet", size=1.2, count=8, dur=0.5, color="main", motif="ember")]),
    K(0.22, tweak(_RIDE_A, lt=(-14, 0, 0), lt_p=(0, 1.9, 0), head=(10, 0, 0)), ease="inout"),
    K(0.22, _RIDE_A, ease="inout"),
], loop=True, end_rest=False, notes="X hold (up to 4 s): riding Bucephalus freely, rocking with the gallop, reins in "
                                    "the left fist, the sarissa couched."), role="loop", key="X")

# X hold's M1: a 16-stud mounted sarissa thrust from the saddle
MOUNTED_THRUST = Extra("MountedThrust", Clip([
    K(0, _RIDE_A),
    K(0.12, S(lt=(-10, -26, 0), lt_p=(0, 1.85, 0), ut=(-2, -18, 0), head=(6, 22, 0), R=(0.45, -0.25, 0.45, 0.6),
              aim=(0.05, 0.05, -1), L=(0.2, -0.3, 0.1, 0.5), legs=RIDE, air=True), ease="out"),
    K(0.08, S(lt=(-32, 8, 0), lt_p=(0, 1.6, 0), ut=(-10, 6, 0), head=(12, 0, 0), R=(0.05, -0.05, -1, 1),
             aim=(0, 0, -1), L=(-0.02, -0.1, -1, 0.9), legs=RIDE, air=True), snap=0.22, hitstop=0.08, hit=True,
      fx=[FX("beam", anchor="tip", length=16, width=3.0, dur=0.3, color="main", impact=True),
          FX("burst", anchor="front", dist=14, size=1.6, count=14, dur=0.4, color="accent", motif="spark")]),
    K(0.18, _RIDE_A, ease="inout", hold=0.08),
], end_rest=False, notes="Mounted M1 during the free ride: the sarissa drawn back at the hip and driven out 16 studs "
                         "from the saddle."), role="form", key="X",
    strike=strike("line", knock="back", power=4, reach=16, width=4))

# V hold's outcome: a charge, dash or projectile passed through the open gap - the ranks close and the attacker is
# caught on the sarissas (0.8 s stun)
CAUGHT = Extra("Caught", Clip([
    K(0.08, S(lt=(-4, 40, 0), lt_p=(0, -0.6, 0), ut=(0, 24, 0), head=(0, -40, 0), R=(0.3, -0.1, -0.95, 0.9),
              aim=(0.05, 0.05, -1), L=(-1, 0.1, 0.2, 1), feet=wide(1.1))),
    # he pivots into the gap and drives the blade in two-handed, the pike wall slamming shut around it
    K(0.1, S(lt=(-22, -8, 0), lt_p=(0, -0.75, 0), ut=(-8, -6, 0), head=(10, 4, 0), R=(0.2, -0.1, -1, 1),
             aim=(0.05, 0.0, -1), L=(0.05, -0.12, -0.95, 0.95), feet=lunge("L", 1.45)), snap=0.15, hitstop=0.2,
      tier="Heavy", hit=True, payoff=True, mark="VFX_Caught", sfx=["alexander/ranks_open"],
      fx=[FX("spikes", anchor="front", dist=4, pattern="ring", length=6, count=8, height=6, dur=1.0, color="main"),
          FX("burst", anchor="front", dist=4, size=2.6, count=26, dur=0.7, color="accent", motif="ember"),
          FX("shake", intensity=0.5, dur=0.25)]),
    # and holds them there on the points
    K(0.2, S(lt=(-12, -6, 0), lt_p=(0, -0.7, 0), ut=(-2, -4, 0), head=(4, 4, 0), R=(0.2, 0.15, -0.95, 0.95),
             aim=(0.05, 0.4, -0.9), L=(0.05, 0.12, -0.9, 0.9), feet=lunge("L", 1.4)), ease="inout", hold=0.35,
      tremble=1.2),
    K(0.3, GUARD, ease="inout", hold=0.1),
], notes="Open the Ranks caught something: he pivots into the gap and drives the blade in as the pike wall slams "
         "shut, holding the attacker on the points (0.8 s stun)."), role="outcome", key="V",
    strike=strike("point", knock="none", power=0, stun=0.8))

KIT = settle_floor(Kit("Alexander", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
                       extras=[WEEP, WORLD_SIZED, MALLIAN_WALL, RIDE_LOOP, MOUNTED_THRUST, CAUGHT]))
