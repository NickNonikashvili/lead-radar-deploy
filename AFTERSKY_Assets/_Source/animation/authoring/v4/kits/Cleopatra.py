"""Cleopatra (Historical Form, bare hands: the crook, the flail, the cup and the asp are all in her hands' shapes):
Queen of Kings.

v5: staged moves, the Devotion / Enthralled rule made visible (the Charming carry, the Redirect sweep, gold lotus
marks), contact hitstop and sound cues.
  M1   four blows: a high crook hook round the neck pulled back to the hip, a low crook hook at the ankle swept aside,
       a turning backhand at head height, then the flail snapped up from low behind into an arabesque (12 studs,
       +1 Devotion).
  Z    Rolled in the Bedroll: arms crossed tight, a crouch, two tumbling somersaults rolled up in the carpet, then
       she lands and unrolls with arms flung wide, chin high: ta-da (the 10-stud dazzle) | recast: Roll Back, rolled
       up again and tumbling 15 studs back the way she came | tail: a coy finish | hold: the carpet heaved off her
       shoulder and bowled 30 studs, hauled home and unrolled at her feet with the guest inside.
  X    Basket of Figs: the basket on her hip, a fig to her lips, an underhand lob of the basket (the asp bites on its
       own) | recast: Three Quick Bites, her right arm becomes the asp and bites three times, weaving | tail: the asp
       rises beside her face | hold: the basket set down as a hidden trap, a finger to her lips.
  C    Pearl in Vinegar: the pearl unhooked from her ear, dropped in the cup, drunk with her head thrown back (0.5 s)
       | tail: a twirl for the wager | hold: Make Them Drink, the cup flicked at an Enthralled enemy, a beckon as
       they walk to her, a finger-snap and the pearl bursts.
  V    Purple Sails at Tarsus: a glance back over her shoulder (the lane glows), both arms wave the barge in from
       behind, she beckons the crowd to the rail, thrusts both palms as the prow rams | recast: Sway to the Flutes |
       tail: a farewell wave | hold: she springs onto the prow and rides as its figurehead (the Sail loop).
  F    Queen of Kings: kneeling with crook and flail crossed, she rises in a column of gold sand (1.0 s), the cobra
       hood opens over her head (the change, 2 Devotion to all within 40), she sways and settles as the cobra-queen
       | recast (offered the whole 18 s form): The Asp's Kiss, the hood flares and she lunges down a 45-stud line,
       then steps out of the cobra | form: FangStrike (the 25-stud M1).
  Awaken  Descended of So Many Kings: the sarcophagus pose, arms crossed; the arms open into vulture wings and lift
       (the change); the handmaids rise at her shoulders; a slow pirouette, arms in a crown; her charming guard.
  Extras  Redirect (an Enthralled enemy's attack swept aside into another), Charming (upper-body carry while anyone
          near her is Enthralled), NineTongues (passive: fingers to her lips, then the open hand), V_Sail (the barge
          ride loop), F_FangStrike (the cobra-queen's M1).
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- flip workaround and floor-band settle (library quirks, see the report) ------------------------------------------
# After a flip the library keeps a -360 pitch offset, so solve() treats every later pose (and the closing REST) as
# airborne: tucked legs, no floor pass. planted() bakes the grounded IK legs and root height into a pose.
_CTX = Ctx("Historical", "none")
_LEGJ = ("RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot")


def planted(spec):
    P, _ = solve(spec, _CTX)
    out = dict(spec, legs={j: tuple(P[j]["r"]) for j in _LEGJ})
    out["lt_p"] = tuple(P["LowerTorso"].get("p", (0, 0, 0)))
    return out


def settle_floor(kit):
    """solve() accepts a pose up to 0.06 under the floor, but the floor pass re-splits key pairs deeper than 0.05 with
    IK in-betweens solved from a stale seed (arm flips). Lift such grounded poses clear of that band."""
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
# her guard: left hand on the hip, right hand out palm-down as if offering it to be kissed
GUARD = S(lt=(0, 18, 0), lt_p=(0, -0.3, 0), ut=(4, 8, 0), head=(4, 0, 0), R=(0.3, -0.05, -0.85, 0.75),
          rw=(30, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.7))
CROSSED = dict(R=(-0.35, 0.1, -0.5, 0.45), L=(0.35, 0.1, -0.5, 0.45))   # crook and flail crossed on her chest

# =========================================================================================== M1: Crook and flail
M1 = [
    # 1. the crook hooked high round the neck, then pulled back to her hip as she steps back (tug 2 studs)
    Clip([
        K(0.13, S(lt=(-16, 10, 0), lt_p=(0, -0.45, 0), ut=(-6, 6, 0), R=(0.15, 0.35, -1, 1), rw=(-50, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.3))),
        K(0.1, S(lt=(12, -16, 0), lt_p=(0, -0.5, 0), ut=(10, -10, 0), head=(-4, 0, 0), R=(0.45, -0.45, -0.2, 0.55),
                 rw=(-80, 0, 0), L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 0.8)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("tether", anchor="hand_r", dist=6, width=0.6, dur=0.25, color="second"),
              FX("burst", anchor="front", dist=3, size=0.9, count=8, dur=0.3, color="second", motif="dust")]),
        K(0.16, S(lt=(8, -12, 0), lt_p=(0, -0.45, 0), ut=(6, -8, 0), R=(0.4, -0.5, -0.1, 0.55), rw=(-60, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 0.85)), hold=0.08),
    ], notes="The crook hooked round the neck and pulled back to her hip; tugs 2 studs."),
    # 2. the crook dipped low at the ankle and swept out to her right
    Clip([
        K(0.12, S(lt=(-26, 24, 0), lt_p=(0, -0.85, 0), ut=(-10, 16, 0), R=(-0.3, -0.75, -0.6, 1), rw=(-40, 0, 0),
                  L=(-0.5, 0.2, -0.3, 0.6), feet=lunge("R", 1.2))),
        K(0.1, S(lt=(-14, -34, 0), lt_p=(0, -0.8, 0), ut=(-4, -24, 0), R=(0.9, -0.55, 0.05, 1), rw=(-70, 0, 0),
                 L=(-0.6, 0.35, -0.3, 0.7), lw=(0, 0, 30), feet=lunge("R", 1.25)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=7, arc=150, tilt=-10, spin=-1, width=0.9, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=3, size=0.9, count=8, dur=0.3, color="second", motif="petal")]),
        K(0.16, S(lt=(-8, -30, 0), lt_p=(0, -0.7, 0), ut=(-2, -20, 0), R=(0.8, -0.6, 0.2, 0.95), rw=(-50, 0, 0),
                  L=(-0.55, 0.3, -0.3, 0.65), feet=lunge("R", 1.2)), hold=0.08),
    ], notes="A low crook hook at the ankle swept out to her right."),
    # 3. a turning backhand at head height
    Clip([
        K(0.13, S(lt=(-4, 40, 0), lt_p=(0, -0.4, 0), ut=(0, 26, 0), R=(-0.75, 0.35, -0.4, 0.75), rw=(0, 0, 40),
                  L=(-0.4, -0.6, 0.2, 0.55), feet=stand(0.75))),
        K(0.09, S(lt=(-2, -44, 0), lt_p=(0, -0.5, 0), ut=(4, -30, 0), head=(0, 20, 0), R=(0.95, 0.3, -0.25, 1),
                  rw=(0, 0, -50), L=(-0.4, -0.6, 0.2, 0.55), feet=lunge("L", 1.1)),
          snap=0.22, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=7, arc=160, tilt=22, spin=-1, width=1.0, dur=0.2, color="accent",
                 particles=True),
              FX("burst", anchor="front", dist=3, size=0.8, count=8, dur=0.3, color="accent", motif="star")]),
        K(0.16, S(lt=(0, -36, 0), lt_p=(0, -0.45, 0), ut=(2, -24, 0), R=(0.85, 0.05, 0.1, 0.9), rw=(0, 0, -40),
                  L=(-0.4, -0.6, 0.2, 0.55), feet=lunge("L", 1.05)), hold=0.08),
    ], notes="A turning backhand at head height, palm out."),
    # 4. the flail: drawn down and back, then snapped up and out in an arabesque on one leg (12 studs)
    Clip([
        K(0.16, S(lt=(-20, -20, 0), lt_p=(0, -0.75, 0), ut=(-10, -10, 0), head=(4, 10, 0), L=(0.1, -0.9, 0.3, 0.8),
                  R=(0.5, -0.2, -0.6, 0.6), feet=lunge("L", 1.1)), hold=0.06, tremble=1.2),
        K(0.1, S(lt=(-18, 10, 0), lt_p=(0, -0.25, 0), ut=(14, 6, 0), head=(-6, 0, 0), L=(-0.1, 0.55, -0.85, 1),
                 lw=(-60, 0, 0), R=(0.8, 0.1, 0.4, 0.85), feet={"L": (-0.35, -0.2, 0), "R": (0.45, 1.25, 1.0, 40)}),
          snap=0.25, hitstop=0.12, hit=True, sfx=["cleopatra/devotion"],
          fx=[FX("beam", anchor="hand_l", length=12, width=3.5, dur=0.3, color="main", impact=True),
              FX("slash", anchor="root", radius=12, arc=120, tilt=80, spin=-1, width=1.4, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=10, size=1.8, count=16, dur=0.5, color="accent", motif="petal"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.18, S(lt=(-14, 10, 0), lt_p=(0, -0.3, 0), ut=(10, 6, 0), L=(-0.15, 0.45, -0.85, 1), lw=(-40, 0, 0),
                  R=(0.75, 0.0, 0.4, 0.85), feet={"L": (-0.35, -0.2, 0), "R": (0.45, 1.1, 0.8, 35)}), hold=0.25),
    ], notes="The flail snapped up from low behind into an arabesque on the left leg; 12 studs."),
]

# =========================================================================================== Z: Rolled in the Bedroll
# Stage 1 (1.25 s): wrapped, two somersaults down 25 studs (projectiles glance off), the unroll dazzle (10 studs,
# 2 Devotion, 0.3 s stagger). Recast (0.6 s): Roll Back, 15 studs back the way she came, no second dazzle.
# Hold: the carpet bowled 30 studs, the first enemy rolled up (root 1 s), hauled 20 studs home and unrolled.
_SQUAT_X = S(lt=(-22, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(-14, 0, 0), feet=squat(0.8), **CROSSED)
_TUCK_X = S(lt=(-30, 0, 0), lt_p=(0, 1.7, 0), ut=(-16, 0, 0), head=(-10, 0, 0), legs=TUCK, air=True, **CROSSED)
_OPEN_LEGS = {"RightUpperLeg": (24, 0, 4), "RightLowerLeg": (-34, 0, 0), "LeftUpperLeg": (34, 0, -4),
              "LeftLowerLeg": (-44, 0, 0)}
_COY = S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(6, 0, 6), R=(-0.1, 0.45, -0.6, 0.4), rw=(-20, 0, 0),
         L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.8))
_TADA = S(lt=(8, 0, 0), lt_p=(0, -0.45, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.9, 0.45, -0.2, 1), rw=(0, 0, -30),
          L=(-0.9, 0.45, -0.2, 1), lw=(0, 0, 30), feet=lunge("L", 0.9))
Z = Move(
    tap=Clip([
        # wrapped tight: arms crossed on her chest, crouched, about to roll
        K(0.18, _SQUAT_X, ease="inout", label="gather", hold=0.1, tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.4, dur=0.4, color="main")]),
        # into the air, rolled in the carpet (the soft thump-roll is the warning)
        K(0.12, _TUCK_X, mark=["VFX_Roll", "IFrameStart"], label="release", sfx=["cleopatra/carpet_roll"],
          fx=[FX("trail", anchor="root", dur=0.7, width=3.0, afterimages=5, color="main"),
              FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="second", motif="dust")]),
        # two tumbling somersaults along the ground (projectiles glance off the roll)
        K(0.5, S(lt=(-20, 0, 0), lt_p=(0, 1.6, 0), ut=(-14, 0, 0), head=(-10, 0, 0), legs=TUCK, air=True,
                 **CROSSED), flip=-720, ease="linear",
          fx=[FX("cyclone", anchor="root", radius=5, height=6, dur=0.5, color="main")]),
        # legs open out of the tuck just before touching down
        K(0.08, S(lt=(-6, 0, 0), lt_p=(0, 0.9, 0), ut=(-4, 0, 0), R=(0.4, 0.0, -0.5, 0.6), L=(-0.4, 0.0, -0.5, 0.6),
                  legs=_OPEN_LEGS, air=True), ease="out"),
        # she lands and UNROLLS: arms flung wide, chin up, one knee soft - the dazzle (2 Devotion, 0.3 s stagger)
        K(0.1, planted(_TADA), snap=0.2, hitstop=0.12, hit=True, hold=0.1, mark=["Land", "IFrameEnd"],
          sfx=["cleopatra/unroll"],
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=1.0, color="second", motif="petal"),
              FX("ring", anchor="feet", radius=10, width=2.4, count=2, dur=0.7, color="main"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="accent", motif="dust", delay=0.05)]),
        Cut("Roll Back", window=0.6, motion=dash("VFX_RollBack", "VFX_RollBackEnd", -15),
            strike=strike("line", knock="back", power=0, reach=15, width=4, nudge=4, damage=False),
            notes="Roll up again and tumble 15 studs back the way she came, projectiles glancing off: out of the crowd "
                  "she just dazzled, but no second dazzle and no cooldown refund."),
        # down into the crouch, arms crossed, and a back somersault rolled in the carpet
        K(0.12, planted(_SQUAT_X), ease="inout", sfx=["cleopatra/carpet_roll"]),
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, 1.7, 0), ut=(-12, 0, 0), head=(-6, 0, 0), legs=TUCK, air=True,
                 **CROSSED), mark=["VFX_RollBack", "IFrameStart"], hit=(0.1, 0.4), hitstop=0.04, tier="Light",
          fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=4, color="main")]),
        K(0.4, S(lt=(-14, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(-6, 0, 0), legs=TUCK, air=True,
                 **CROSSED), flip=360, ease="linear",
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=0.5, color="second", motif="petal")]),
        K(0.08, S(lt=(-6, 0, 0), lt_p=(0, 0.9, 0), ut=(-4, 0, 0), R=(0.4, 0.0, -0.5, 0.6), L=(-0.4, 0.0, -0.5, 0.6),
                  legs=_OPEN_LEGS, air=True), ease="out"),
        # down on her feet, a little crouched, hands still up
        K(0.12, planted(S(lt=(-8, 10, 0), lt_p=(0, -0.7, 0), ut=(-2, 6, 0), head=(6, 0, 0), R=(0.5, 0.1, -0.5, 0.6),
                          L=(-0.5, 0.1, -0.5, 0.6), feet=lunge("L", 1.0))), ease="out",
          mark=["VFX_RollBackEnd", "IFrameEnd"], hold=0.12,
          fx=[FX("burst", anchor="feet", size=2.0, count=14, dur=0.6, color="accent", motif="dust")]),
        Tail("A coy finish: one hand at her chin, the other on her hip, petals drifting down."),
        K(0.3, planted(_COY), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.6, count=26, dur=1.8, color="second", motif="petal")]),
        K(0.35, planted(REST), ease="inout"),
    ], end_rest=False, notes="Arms crossed, two somersaults rolled in the carpet, unrolled with arms wide (stage 1); "
                             "recast: rolled up again, a back somersault 15 studs out; tail: a coy finish."),
    release=Clip([
        # the rolled carpet heaved up onto her right shoulder
        K(0.16, S(lt=(4, -24, 0), lt_p=(0, -0.5, 0), ut=(6, -16, 0), head=(4, 10, 0), R=(0.3, 0.75, 0.25, 0.6),
                  rw=(0, 0, -30), L=(-0.05, 0.7, 0.1, 0.55), feet=lunge("L", 1.1)), ease="out",
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.3, color="main")]),
        # FLUNG: bowled low and flat along the ground, slow, 30 studs; the first enemy is rolled up inside it
        K(0.1, S(lt=(-26, 12, 0), lt_p=(0, -0.85, 0), ut=(-10, 8, 0), head=(10, 0, 0), R=(0.25, -0.55, -0.85, 0.95),
                 rw=(-40, 0, 0), L=(-0.1, -0.55, -0.85, 0.95), lw=(-40, 0, 0), feet=lunge("L", 1.45)),
          snap=0.2, hitstop=0.2, tier="Heavy", hit=(0.55, 0.7), mark="Release", label="release",
          sfx=["cleopatra/carpet_roll"],
          fx=[FX("projectile", anchor="hands", size=3.2, range=30, speed=50, trail=True, impact=True, color="main"),
              FX("burst", anchor="front", dist=3, size=2.0, count=14, dur=0.6, color="accent", motif="dust")]),
        # weight back, one hand raised as it bowls away
        K(0.25, S(lt=(-6, 10, 0), lt_p=(0, -0.5, 0), ut=(-2, 6, 0), head=(6, 0, 0), R=(0.3, 0.25, -0.7, 0.7),
                  rw=(-30, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 1.0)), ease="inout", hold=0.25),
        # THE HAUL: both hands seize the carpet's edge and pull it home, 20 studs
        K(0.12, S(lt=(16, 0, 0), lt_p=(0, -0.6, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.25, -0.1, -0.45, 0.5),
                  L=(-0.25, -0.1, -0.45, 0.5), feet=lunge("L", 1.15)), snap=0.15, mark="VFX_Pull", hold=0.3,
          tremble=1.0, fx=[FX("tether", anchor="hands", dist=20, width=1.6, dur=0.5, color="main")]),
        # it unrolls at her feet: arms flung wide, ta-da, the guest delivered with 1 Devotion
        K(0.12, _TADA, snap=0.2, hitstop=0.1, hit=True, mark="VFX_Deliver", sfx=["cleopatra/unroll"],
          fx=[FX("burst", anchor="front", dist=3, size=3.6, count=34, dur=1.0, color="second", motif="petal"),
              FX("ring", anchor="front", dist=3, radius=4, width=1.4, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=3, size=2.4, count=20, dur=0.8, color="accent", motif="dust")]),
        K(0.3, _COY, ease="inout", hold=0.45),
    ], notes="Hold version: the rolled carpet heaved onto her shoulder and bowled 30 studs, slow and flat; the first "
             "enemy is rolled up inside (root 1 s), hauled 20 studs home and unrolled at her feet with 1 Devotion."),
    strike=strike("circle", knock="none", power=6, radius=10, stagger=0.3, devotion=2),
    motion=dash("VFX_Roll", "Land", 25),
    release_strike=strike("line", knock="pull", power=20, reach=30, width=6, root=1.0, devotion=1),
    release_motion=False,
    hold_fx=[FX("charge", anchor="root", size=2.2, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.0, count=6, dur=0.4, loop=True, color="second", motif="petal")],
)

# =========================================================================================== X: Basket of Figs
# Stage 1 (1.21 s): a fig to her lips, the underhand lob (35 studs); the asp springs at the nearest enemy within 10
# studs of the landing and bites 3 times over 1.5 s by itself. Recast (0.8 s): Three Quick Bites, her arm conducts
# the asp so its bites land at once. Hold: the basket set down as a hidden trap.
_ASP_COIL = S(lt=(-6, -10, 0), lt_p=(0, -0.5, 0), ut=(-2, -6, 0), R=(0.3, 0.15, -0.45, 0.5), rw=(50, 0, 0),
              L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.1))
X = Move(
    tap=Clip([
        # the basket on her left hip; a fig plucked and lifted to her lips
        K(0.2, S(lt=(4, 18, 0), lt_p=(0, -0.2, 0), ut=(8, 10, 0), head=(8, 0, 6), L=(-0.45, -0.45, -0.35, 0.5),
                 R=(-0.05, 0.6, -0.5, 0.38), rw=(-40, 0, 0), feet=lunge("L", 0.7)), ease="inout", hold=0.08,
          fx=[FX("burst", anchor="hand_r", size=0.7, count=6, dur=0.5, color="main", motif="star")]),
        # both hands under the basket, low and back: the underhand lob wound up
        K(0.16, S(lt=(-18, -10, 0), lt_p=(0, -0.8, 0), ut=(-10, -6, 0), head=(10, 0, 0), R=(0.2, -0.85, 0.1, 0.8),
                  rw=(40, 0, 0), L=(-0.05, -0.85, 0.1, 0.8), lw=(40, 0, 0), feet=lunge("L", 1.2)), label="gather",
          hold=0.1, tremble=1.0),
        # LOB: both arms sweep up and forward, onto her toes; the basket arcs slowly 35 studs (its landing spot
        # shows), bursts 0.5 s later and the asp bites three times over the next 1.5 s
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.2, 0.7, -0.7, 1),
                  rw=(-30, 0, 0), L=(-0.2, 0.7, -0.7, 1), lw=(-30, 0, 0), feet=tiptoe(0.55)),
          snap=0.18, hitstop=0.06, hit=(0.47, 0.55), mark="Release", label="release", sfx=["cleopatra/basket_toss"],
          fx=[FX("projectile", anchor="hands", size=3.0, range=35, speed=75, lob=True, trail=True, impact=True,
                 color="second"),
              FX("zone", anchor="front", dist=35, radius=10, dur=0.47, color="dark"),
              FX("burst", anchor="front", dist=35, size=3.0, count=24, dur=0.8, color="second", motif="shard",
                 delay=0.47),
              FX("ring", anchor="front", dist=35, radius=5, width=1.0, dur=0.4, air=True, color="main", delay=0.97),
              FX("ring", anchor="front", dist=35, radius=5, width=1.0, dur=0.4, air=True, color="main", delay=1.47),
              FX("ring", anchor="front", dist=35, radius=7, width=1.4, dur=0.5, air=True, color="main", delay=1.97)]),
        # her right arm becomes the asp: hand cocked as the head, coiled back by her shoulder, watching the basket
        K(0.16, _ASP_COIL, ease="inout", hold=0.39),
        Cut("Three Quick Bites", window=0.8, strike=strike("point", knock="none", power=3, chase=10, devotion=1),
            notes="Her arm conducts the asp: its remaining bites land at once (each +1 Devotion, Enthralled at 3) "
                  "so the target can't walk out of them, but the bites carry no venom and she stands still."),
        # three bites, weaving between each
        K(0.08, S(lt=(-20, -14, 0), lt_p=(0, -0.65, 0), ut=(-8, -10, 0), R=(0.1, 0.0, -1, 1), rw=(30, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.35)), snap=0.2, hitstop=0.06, hit=True,
          sfx=["cleopatra/asp_bite"],
          fx=[FX("ring", anchor="front", dist=35, radius=5, width=1.0, dur=0.4, air=True, color="main"),
              FX("burst", anchor="front", dist=35, size=1.6, count=12, dur=0.4, color="main", motif="shard")]),
        K(0.1, S(lt=(-4, 10, 4), lt_p=(0, -0.5, 0), ut=(-2, 8, 6), R=(-0.1, 0.2, -0.45, 0.5), rw=(50, 0, 0),
                 L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.1))),
        K(0.08, S(lt=(-20, 6, 0), lt_p=(0, -0.65, 0), ut=(-8, 4, 0), R=(-0.1, -0.15, -1, 1), rw=(30, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.35)), snap=0.2, hitstop=0.06, hit=True,
          sfx=["cleopatra/asp_bite"],
          fx=[FX("ring", anchor="front", dist=35, radius=5, width=1.0, dur=0.4, air=True, color="main"),
              FX("burst", anchor="front", dist=35, size=1.6, count=12, dur=0.4, color="main", motif="shard")]),
        K(0.1, S(lt=(-4, -16, -4), lt_p=(0, -0.5, 0), ut=(-2, -10, -6), R=(0.35, 0.1, -0.45, 0.5), rw=(50, 0, 0),
                 L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.1))),
        K(0.08, S(lt=(-22, -18, 0), lt_p=(0, -0.7, 0), ut=(-8, -12, 0), R=(0.15, 0.1, -1, 1), rw=(30, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.4)), snap=0.22, hitstop=0.12, hit=True, hold=0.1,
          payoff=True, mark="VFX_Bitten", sfx=["cleopatra/asp_bite", "cleopatra/enthrall"],
          fx=[FX("ring", anchor="front", dist=35, radius=8, width=1.6, dur=0.5, air=True, color="main"),
              FX("burst", anchor="front", dist=35, size=2.4, count=20, dur=0.6, color="accent", motif="star")]),
        Tail("The asp rises beside her face, swaying, as the gold lotus blooms over the bitten."),
        K(0.3, S(lt=(2, 14, 0), lt_p=(0, -0.25, 0), ut=(6, 8, 0), head=(4, -14, 0), R=(0.2, 0.7, -0.35, 0.55),
                 rw=(60, 0, 0), L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 0.75)), ease="inout", hold=0.45,
          tremble=0.6, fx=[FX("burst", anchor="front", dist=35, size=2.0, count=14, dur=1.6, color="main",
                              motif="shard")]),
    ], notes="Basket on the hip, a fig to her lips, an underhand lob (stage 1); recast: her arm is the asp, three "
             "quick bites; tail: the asp rises beside her face."),
    release=Clip([
        # she kneels and sets the basket down in front of her
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -1.1, 0), ut=(-10, 0, 0), head=(-12, 0, 0), R=(0.25, -0.75, -0.5, 0.75),
                  rw=(30, 0, 0), L=(-0.15, -0.75, -0.5, 0.75), lw=(30, 0, 0), feet=kneel("L")), ease="inout",
          mark="Release", label="release", hold=0.15,
          fx=[FX("zone", anchor="front", dist=3, radius=6, dur=1.2, color="main"),
              FX("burst", anchor="front", dist=3, size=1.2, count=10, dur=0.6, color="second", motif="shard")]),
        # lifts the lid a crack and peeks in
        K(0.18, S(lt=(-10, 0, 0), lt_p=(0, -1.05, 0), ut=(-6, 0, 0), head=(-16, 0, 0), R=(0.2, -0.45, -0.6, 0.65),
                  rw=(-40, 0, 0), L=(-0.15, -0.75, -0.5, 0.75), lw=(30, 0, 0), feet=kneel("L")), ease="inout",
          hold=0.2),
        # a finger to her lips: hush
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -1.05, 0), ut=(0, 0, 0), head=(4, 0, 6), R=(-0.05, 0.55, -0.45, 0.32),
                 rw=(-60, 0, 0), L=(-0.2, -0.5, -0.3, 0.6), feet=kneel("L")), ease="inout", hold=0.35,
          mark="VFX_Trap", hit=(0.0, 0.1), hitstop=0.04, tier="Light", fx=[FX("burst", anchor="front", dist=3, size=1.6, count=8, dur=1.2, color="main",
                                 motif="smoke")]),
        # she rises and steps back from it, hand on her hip
        K(0.35, GUARD, ease="inout", hold=0.2),
    ], notes="Hold version: the basket set down as a hidden trap for 12 s, a peek under the lid and a finger to her "
             "lips; the first enemy within 6 studs is struck by 3 asps at once (3 Devotion, Enthralled)."),
    strike=strike("circle", knock="none", power=7, radius=10, centre=35, ticks=3, every=0.5, devotion=1, venom=3.0),
    release_strike=strike("circle", knock="none", power=0, radius=6, centre=3, damage=False,
                          trap=dict(duration=12.0, radius=6, asps=3, devotion=3, power=7)),
    hold_fx=[FX("zone", anchor="feet", radius=6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="shard")],
)

# =========================================================================================== C: Pearl in Vinegar
# Stage 1 (0.7 s): the pearl dropped in the cup and drunk by 0.5 s; the wager runs 6 s. No recast: the choice is
# the hold, Make Them Drink, which spends an Enthrall.
C = Move(
    tap=Clip([
        # the pearl unhooked from her right ear
        K(0.14, S(lt=(2, 10, 6), lt_p=(0, -0.2, 0), ut=(4, 8, 8), head=(0, -14, 10), R=(0.05, 0.75, -0.15, 0.4),
                  rw=(0, 0, -30), L=(-0.3, -0.2, -0.6, 0.5), lw=(60, 0, 0), feet=stand(0.6)), ease="inout",
          fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.5, color="core", motif="star")]),
        # dropped into the cup in her left hand: a bright fizz and a hiss (the warning)
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-12, 0, 0), R=(0.0, 0.0, -0.6, 0.5),
                  rw=(-30, 0, 0), L=(-0.1, -0.2, -0.65, 0.5), lw=(60, 0, 0), feet=stand(0.6)), ease="in",
          label="gather", sfx=["cleopatra/pearl_fizz"],
          fx=[FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.5, color="core", motif="star"),
              FX("ring", anchor="hand_l", radius=4, width=0.6, dur=0.4, air=True, color="accent")]),
        # she drinks: head thrown back, cup at her lips, the right hand floating out to the side - the wager is on
        K(0.22, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(16, 0, 0), head=(26, 0, 0), L=(0.05, 0.45, -0.4, 0.38),
                  lw=(70, 0, 0), R=(0.95, 0.2, -0.15, 0.95), rw=(0, 0, -40), feet=lunge("R", 0.6)), ease="inout",
          hold=0.2, mark="VFX_Wager", hit=(0.0, 0.1), hitstop=0.04, tier="Light",
          fx=[FX("aura", anchor="root", size=1.8, dur=6.0, color="core"),
              FX("charge", anchor="head", size=2.0, dur=0.5, color="accent"),
              FX("ring", anchor="feet", radius=6, width=1.0, dur=0.6, color="core")]),
        Tail("A twirl on her toes, both arms rising as pearl light showers down: the wager is on."),
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.45, 0.85, -0.2, 0.95),
                 rw=(0, 0, -20), L=(-0.45, 0.85, -0.2, 0.95), lw=(0, 0, 20), feet=tiptoe(0.45)), spin=360,
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=1.6, color="core", motif="note", delay=-0.2),
              FX("ring", anchor="feet", radius=12, width=1.6, dur=0.8, color="accent", delay=-0.2)]),
        K(0.32, S(lt=(2, 14, 0), lt_p=(0, -0.25, 0), ut=(6, 8, 0), head=(6, 0, 0), R=(0.3, -0.05, -0.85, 0.75),
                  rw=(30, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.75)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.8, color="core", motif="star")]),
    ], notes="Pearl from her ear dropped in the cup and drunk by 0.5 s (stage 1); tail: a twirl for the wager."),
    release=Clip([
        # the cup raised in a toast toward the Enthralled one
        K(0.16, S(lt=(4, -10, 0), lt_p=(0, -0.3, 0), ut=(6, -6, 0), head=(4, 0, 0), L=(0.05, 0.55, -0.6, 0.7),
                  lw=(40, 0, 0), R=(0.5, -0.4, -0.2, 0.6), feet=lunge("L", 0.9)), ease="out",
          fx=[FX("charge", anchor="hand_l", size=1.6, dur=0.3, color="accent")]),
        # FLICKED: the cup thrown 30 studs, a splash of iridescent vinegar
        K(0.09, S(lt=(-16, -24, 0), lt_p=(0, -0.55, 0), ut=(-8, -16, 0), L=(0.15, 0.1, -1, 0.95), lw=(-50, 0, 0),
                  R=(0.6, -0.3, 0.3, 0.75), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.08, mark="Release",
          label="release", hit=(0.25, 0.4), sfx=["cleopatra/cup_splash"],
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=30, speed=110, trail=True, impact=True,
                 color="accent"),
              FX("burst", anchor="front", dist=30, size=3.4, count=30, dur=1.0, color="core", motif="star",
                 delay=0.28)]),
        # she beckons, and they walk to her (the 1.0 s stun)
        K(0.2, S(lt=(4, 16, 0), lt_p=(0, -0.3, 0), ut=(6, 10, 0), head=(6, 0, 8), R=(0.15, 0.15, -0.75, 0.7),
                 rw=(-40, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.8)), ease="inout", mark="VFX_Walk",
          fx=[FX("tether", anchor="hand_r", dist=20, width=0.8, hand=True, dur=1.0, color="second")]),
        K(0.2, S(lt=(6, 18, 0), lt_p=(0, -0.3, 0), ut=(8, 12, 0), head=(6, 0, 10), R=(0.1, 0.25, -0.5, 0.5),
                 rw=(60, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.8)), ease="inout", hold=0.65,
          tremble=0.4),
        # a snap of the fingers: the pearl dissolves in a burst of light (tier 4); they drop back to 1 Devotion
        K(0.1, S(lt=(-8, -12, 0), lt_p=(0, -0.45, 0), ut=(-4, -8, 0), head=(4, 0, 0), R=(0.3, 0.3, -0.85, 0.85),
                 rw=(-20, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 1.1)), snap=0.2, hitstop=0.2,
          tier="Heavy", hit=True, payoff=True, mark="VFX_PearlBurst", sfx=["cleopatra/pearl_fizz"],
          fx=[FX("burst", anchor="front", dist=4, size=4.4, count=46, dur=1.2, color="core", motif="star"),
              FX("ring", anchor="front", dist=4, radius=6, width=2.0, dur=0.6, air=True, color="accent"),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.3, GUARD, ease="inout", hold=0.35),
    ], notes="Hold version, Make Them Drink: the cup flicked at an Enthralled enemy within 30 studs; she beckons as "
             "they walk to her (1.0 s stun), then a finger-snap bursts the dissolving pearl (tier 4)."),
    strike=strike("circle", knock="none", power=0, radius=1, damage=False, wager=6.0),
    release_strike=strike("point", knock="none", power=8, radius=6, centre=30, stun=1.0, needs="Enthralled"),
    hold_fx=[FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="core"),
             FX("charge", anchor="hand_l", size=1.6, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Purple Sails at Tarsus
# Stage 1 (1.46 s): the lane glows lapis 0.6 s before the barge arrives (0.18 -> 0.78), the beckon pulls the crowd
# 8 studs to the rail (2 Devotion), the prow rams the lane (12 studs). Recast (0.8 s): Sway to the Flutes.
# Hold: she springs onto the prow and rides it (the Sail loop).
_DECK = {"RightUpperLeg": (-30, 0, 4), "RightLowerLeg": (-25, 0, 0), "LeftUpperLeg": (4, 0, -2),
         "LeftLowerLeg": (-4, 0, 0)}
_SAIL = S(lt=(-10, 0, 0), lt_p=(0, 1.2, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.1, 0.45, -0.95, 0.95),
          rw=(-20, 0, 0), L=(-0.8, 0.2, 0.25, 0.95), legs=_DECK, air=True)
V = Move(
    tap=Clip([
        # a glance back over her shoulder at the river behind her: the lane glows lapis
        K(0.18, S(lt=(4, 40, 0), lt_p=(0, -0.25, 0), ut=(6, 30, 0), head=(0, 40, 0), R=(0.4, -0.5, -0.2, 0.6),
                  L=(-0.65, -0.2, 0.0, 0.7), feet=stand(0.65)), ease="inout", mark="VFX_Lane",
          sfx=["cleopatra/lane_glow"],
          fx=[FX("hero", shape="wave", anchor="feet", dist=-20, size=40, strike=1.0, dur=3.0, color="main",
                 color2="second"),
              FX("cone", anchor="root", dist=-6, length=66, angle=11, dur=0.6, color="main")]),
        # both arms wave the barge in from behind, over her head and forward
        K(0.22, S(lt=(14, 0, 0), lt_p=(0, -0.45, 0), ut=(16, 0, 0), head=(10, 0, 0), R=(0.35, 0.95, 0.15, 0.95),
                  L=(-0.35, 0.95, 0.15, 0.95), feet=wide(0.9)), ease="inout", label="gather", hold=0.15,
          tremble=1.0),
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), R=(0.35, 0.3, -0.9, 0.95), rw=(-40, 0, 0),
                  L=(-0.35, 0.3, -0.9, 0.95), lw=(-40, 0, 0), feet=wide(0.9)), snap=0.15, label="release",
          mark="VFX_Barge", sfx=["cleopatra/flutes"],
          fx=[FX("summon", anchor="root", dist=-6, count=1, size=10, dur=3.0, color="second"),
              FX("trail", anchor="root", dur=1.4, width=12.0, afterimages=0, color="second"),
              FX("burst", anchor="root", size=3.0, count=24, dur=1.4, color="accent", motif="smoke")]),
        # she beckons the crowd to the rail: two curls of the fingers (pull 8 studs, 2 Devotion)
        K(0.12, S(lt=(4, 20, 0), lt_p=(0, -0.3, 0), ut=(6, 12, 0), head=(6, 0, 6), R=(0.15, 0.1, -0.9, 0.85),
                  rw=(-30, 0, 0), L=(-0.4, -0.5, 0.1, 0.5), feet=lunge("L", 0.8))),
        K(0.12, S(lt=(8, 20, 0), lt_p=(0, -0.3, 0), ut=(10, 12, 0), head=(6, 0, 6), R=(0.1, 0.2, -0.6, 0.55),
                  rw=(60, 0, 0), L=(-0.4, -0.5, 0.1, 0.5), feet=lunge("L", 0.8)), snap=0.15, hitstop=0.08, hit=True,
          mark="VFX_Rail",
          fx=[FX("tether", anchor="hand_r", dist=20, width=1.4, hand=True, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=14, size=2.2, count=16, dur=0.8, color="accent", motif="smoke")]),
        # THE PROW RAMS: both palms thrust forward from her chest
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), R=(0.15, 0.0, -0.5, 0.42), rw=(-70, 0, 0),
                  L=(-0.2, 0.0, -0.55, 0.5), lw=(-60, 0, 0), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-24, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, 0.05, -1, 1),
                  rw=(-75, 0, 0), L=(-0.15, 0.05, -1, 1), lw=(-75, 0, 0), feet=lunge("L", 1.55)),
          snap=0.25, hitstop=0.18, tier="Heavy", hit=True, hold=0.1, mark="Impact", sfx=["cleopatra/barge_ram"],
          fx=[FX("cone", anchor="front", length=60, angle=22, dur=0.6, color="second"),
              FX("ring", anchor="front", dist=10, radius=12, width=2.4, dur=0.6, air=True, color="main"),
              FX("burst", anchor="front", dist=12, size=4.0, count=40, dur=0.9, color="accent", motif="dust"),
              FX("shake", intensity=0.7, dur=0.35)]),
        Cut("Sway to the Flutes", window=0.8,
            strike=strike("circle", knock="none", power=0, radius=20, devotion=1, damage=False),
            notes="Stay and sway to the flutes as the barge glides on: everyone still within 20 studs gains 1 more "
                  "Devotion (Enthralled at 3), but she is rooted beside the crowd she just rammed."),
        # she sways to the flutes as the barge glides past
        K(0.25, S(lt=(2, 0, -8), lt_p=(0, -0.3, 0), ut=(4, 0, 10), head=(0, 0, 8), R=(0.6, 0.45, -0.4, 0.8),
                  rw=(0, 0, -30), L=(-0.6, -0.1, -0.4, 0.7), lw=(0, 0, 30), feet=stand(0.7)), ease="inout",
          sfx=["cleopatra/flutes"],
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="accent", motif="smoke")]),
        K(0.25, S(lt=(2, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, -10), head=(0, 0, -8), R=(0.6, -0.1, -0.4, 0.7),
                  rw=(0, 0, -30), L=(-0.6, 0.45, -0.4, 0.8), lw=(0, 0, 30), feet=stand(0.7)), ease="inout",
          hitstop=0.08, hit=True, hold=0.12, payoff=True, mark="VFX_Perfume",
          fx=[FX("ring", anchor="feet", radius=20, width=1.6, dur=0.7, color="second"),
              FX("burst", anchor="root", size=4.0, count=30, dur=1.4, color="second", motif="petal")]),
        Tail("Her arms float down and one hand lifts in farewell as the barge glides off on a ripple of light."),
        K(0.35, S(lt=(2, 10, 0), lt_p=(0, -0.25, 0), ut=(4, 6, 0), head=(6, -10, 0), R=(0.45, 0.75, -0.3, 0.75),
                  rw=(0, 0, -20), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.7)), ease="inout", hold=0.4),
    ], notes="A glance back as the lane glows, both arms wave the barge in, a beckon to the rail, the prow's double "
             "palm-thrust (stage 1); recast: she sways to the flutes; tail: a farewell wave."),
    release=Clip([
        # a crouch as the barge comes alongside...
        K(0.14, S(lt=(-10, 20, 0), lt_p=(0, -0.8, 0), ut=(-4, 12, 0), head=(6, -20, 0), R=(0.5, -0.3, -0.3, 0.6),
                  L=(-0.6, -0.3, 0.1, 0.65), feet=squat(0.85)), ease="out",
          fx=[FX("summon", anchor="root", dist=-6, count=1, size=10, dur=4.5, color="second")]),
        # ...and up onto the prow
        K(0.16, S(lt=(-6, 0, 0), lt_p=(0, 1.6, 0), ut=(-2, 0, 0), R=(0.5, 0.3, -0.3, 0.7), L=(-0.5, 0.3, -0.3, 0.7),
                  legs=TUCK, air=True), ease="out", mark=["Release", "VFX_Board"], label="release",
          sfx=["cleopatra/flutes"],
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=3, color="second"),
              FX("burst", anchor="root", size=2.4, count=18, dur=1.0, color="accent", motif="smoke")]),
        # she lands on the deck as the figurehead: up on the left leg, right arm pointing the way, left arm a sail
        K(0.14, tweak(_SAIL, lt=(-16, 0, 0), lt_p=(0, 1.1, 0)), ease="in", hold=0.1, hit=True, hitstop=0.04,
          tier="Light", mark="VFX_Perfume"),
        K(0.3, _SAIL, ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="accent", motif="smoke")]),
    ], end_rest=False, notes="Hold version: she springs onto the prow and stands as its figurehead, then rides it "
                             "(the Sail loop: 4 s at 35 studs/s, up to 2 allies aboard, perfume clouds off the "
                             "stern give 1 Devotion per second)."),
    strike=strike("line", knock="back", power=11, reach=60, width=12, pull=8, devotion=2),
    release_strike=strike("circle", knock="none", power=0, radius=8, damage=False, devotion_per_s=1, ride_s=4.0,
                          speed=35),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=6.0, afterimages=0, loop=True, color="second"),
             FX("burst", anchor="root", size=1.2, count=6, dur=0.4, loop=True, color="accent", motif="smoke")],
)

# =========================================================================================== F: Queen of Kings
# The column of gold sand rises at 0.3 s; the hood opens (the change, 2 Devotion to all within 40 studs) at 1.31 s:
# the design's 1.0 s windup. Recast (Cut, 1.5 s window, reoffered for the 18 s form): the Asp's Kiss ends the form.
# The form's M1 is the FangStrike extra.
_HOOD = S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.7, 0.7, 0.05, 0.9), rw=(0, 0, 50),
          L=(-0.7, 0.7, 0.05, 0.9), lw=(0, 0, -50), feet=stand(0.6))
F = Move(
    tap=Clip([
        # kneeling, crook and flail crossed on her chest, head bowed: a hooded shadow unfurls and gold sand rises
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -1.2, 0), ut=(-4, 0, 0), head=(-18, 0, 0), feet=kneel("R"), **CROSSED),
          ease="inout", hold=0.1, mark=["VFX_Column", "SuperArmorStart"], sfx=["cleopatra/gold_sand"],
          fx=[FX("darken", intensity=0.55, dur=6.0),
              FX("field", anchor="feet", radius=40, dur=1.2, color="dark"),
              FX("cyclone", anchor="root", radius=12, height=16, dur=1.0, color="second"),
              FX("pillar", anchor="feet", radius=6, height=80, dur=1.1, color="second"),
              FX("lift", anchor="feet", radius=40, count=34, dur=1.2, color="second"),
              FX("ring", anchor="feet", radius=40, width=3.0, dur=1.0, color="main")]),
        # she rises in the column, arms still crossed
        K(0.62, S(lt=(4, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(4, 0, 0), feet=air(0.25, 0.2),
                  legs={"RightUpperLeg": (6, 0, 2), "RightLowerLeg": (-6, 0, 0), "LeftUpperLeg": (6, 0, -2),
                        "LeftLowerLeg": (-6, 0, 0)}, air=True, **CROSSED),
          ease="inout", mark="VFX_Rise", hold=0.1, tremble=1.0),
        # THE HOOD OPENS: arms sweep up and out over her head, wrists curled in - the cobra-queen (the change);
        # every enemy within 40 studs gains 2 Devotion
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, 3.2, 0), ut=(14, 0, 0), head=(8, 0, 0), R=(0.75, 0.7, 0.05, 0.95),
                  rw=(0, 0, 50), L=(-0.75, 0.7, 0.05, 0.95), lw=(0, 0, -50), feet=air(0.25, 0.2),
                  legs={"RightUpperLeg": (4, 0, 2), "RightLowerLeg": (-4, 0, 0), "LeftUpperLeg": (4, 0, -2),
                        "LeftLowerLeg": (-4, 0, 0)}, air=True),
          snap=0.2, hitstop=0.2, tier="Heavy", hit=True, mark="ModelSwap", sfx=["cleopatra/hood_flare"],
          fx=[FX("flash", intensity=0.7, dur=0.3, color="core"),
              FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=30, strike=0.4, dur=3.2,
                 color="main", color2="second"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.2, color="second", motif="petal"),
              FX("ring", anchor="feet", radius=40, width=4.0, count=2, dur=1.0, color="second"),
              FX("aura", anchor="root", size=2.4, dur=4.0, color="main"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # the cobra sways, side to side
        K(0.3, S(lt=(6, 0, 12), lt_p=(0, 3.2, 0), ut=(8, 0, -16), head=(0, 0, 12), R=(0.75, 0.7, 0.05, 0.95),
                 rw=(0, 0, 50), L=(-0.75, 0.7, 0.05, 0.95), lw=(0, 0, -50), feet=air(0.25, 0.2), air=True),
          ease="inout"),
        K(0.3, S(lt=(6, 0, -12), lt_p=(0, 3.2, 0), ut=(8, 0, 16), head=(0, 0, -12), R=(0.75, 0.7, 0.05, 0.95),
                 rw=(0, 0, 50), L=(-0.75, 0.7, 0.05, 0.95), lw=(0, 0, -50), feet=air(0.25, 0.2), air=True),
          ease="inout"),
        # she settles to the ground as the cobra-queen, hood still spread
        K(0.5, _HOOD, ease="inout", mark=["Land", "SuperArmorEnd"], hold=0.1,
          fx=[FX("ring", anchor="feet", radius=20, width=2.0, dur=0.8, color="main")]),
        Cut("The Asp's Kiss", window=1.5, reoffer=16.8,
            strike=strike("line", knock="none", power=14, reach=45, width=8, stun=1.2, enthrall=True),
            notes="Any time in the 18 s form: the hood flares, then she strikes down a 45-stud line that Enthralls "
                  "everyone it hits (1.2 s stun) and ends the form."),
        # the hood flares: arms spread wide and high, she rears back
        K(0.24, S(lt=(26, 0, 0), lt_p=(0, 0.05, 0), ut=(20, 0, 0), head=(-16, 0, 0), R=(0.95, 0.45, 0.3, 1),
                  rw=(0, 0, 70), L=(-0.95, 0.45, 0.3, 1), lw=(0, 0, -70), feet=tiptoe(0.55)), ease="out",
          hold=0.35, tremble=1.6, mark="VFX_HoodFlare", sfx=["cleopatra/hood_flare"],
          fx=[FX("cone", anchor="front", length=45, angle=10, dur=0.6, color="dark"),
              FX("charge", anchor="head", size=2.6, dur=0.6, color="second"),
              FX("aura", anchor="root", size=2.4, dur=0.6, color="main")]),
        # THE ASP'S KISS: both hands together as fangs, the whole body lunging down the 45-stud line
        K(0.13, S(lt=(-36, 0, 0), lt_p=(0, -0.75, 0), ut=(-14, 0, 0), head=(22, 0, 0), R=(0.08, -0.3, -1, 0.97),
                  rw=(40, 0, 0), L=(-0.08, -0.3, -1, 0.97), lw=(40, 0, 0), feet=lunge("L", 1.55)), ease="in",
          hitstop=0.3, tier="Ultimate", hit=True, payoff=True, mark=["Impact", "VFX_Kiss"],
          sfx=["cleopatra/asps_kiss", "cleopatra/enthrall"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("beam", anchor="front", length=45, width=8.0, dur=0.6, color="main", impact=True),
              FX("ring", anchor="feet", radius=20, width=4.0, count=2, dur=0.8, color="second"),
              FX("burst", anchor="front", dist=20, size=7.0, count=50, dur=1.2, color="second", motif="petal"),
              FX("shake", intensity=1.0, dur=0.6)]),
        K(0.2, S(lt=(-30, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.08, -0.25, -0.95, 0.95),
                 rw=(40, 0, 0), L=(-0.08, -0.25, -0.95, 0.95), lw=(40, 0, 0), feet=lunge("L", 1.5)), hold=0.3),
        Tail("She steps out of the cobra: the hood folds into a crown of arms and lowers into her charming guard."),
        # she coils back up, the hood folds into a crown of arms, and the queen steps out of the cobra
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.25, 0.9, -0.2, 0.75),
                 rw=(0, 0, 40), L=(-0.25, 0.9, -0.2, 0.75), lw=(0, 0, -40), feet=tiptoe(0.45)), ease="inout", hold=0.2,
          mark="VFX_FormEnd",
          fx=[FX("burst", anchor="root", size=4.0, count=34, dur=1.6, color="second", motif="petal"),
              FX("pillar", anchor="feet", radius=4, height=30, dur=0.6, color="second")]),
        K(0.4, GUARD, ease="inout", hold=0.2),
    ], notes="Kneels with crook and flail crossed, rises in gold sand (1.0 s), the hood opens (the change), sways and "
             "settles as the cobra-queen (stage 1); recast any time in the form: the hood flares and the Asp's Kiss "
             "strikes down a 45-stud line; tail: she steps out of the cobra."),
    strike=strike("circle", knock="none", power=0, radius=40, devotion=2, damage=False),
    motion=rise("VFX_Rise", "Land", 4, 0.8),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # the sarcophagus: feet together, arms crossed on her chest, eyes closed
    K(0.6, S(lt=(0, 0, 0), lt_p=(0, -0.1, 0), head=(-6, 0, 0), feet=stand(0.32), **CROSSED), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.4, dur=7.5), FX("aura", anchor="root", size=1.4, dur=1.6, color="dark")]),
    # the arms unfold and open downward, wrists trailing, like great wings
    K(0.8, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.9, -0.3, -0.15, 1), rw=(0, 0, 30),
             L=(-0.9, -0.3, -0.15, 1), lw=(0, 0, -30), feet=stand(0.5)), ease="inout", hold=0.4, tremble=0.8,
      fx=[FX("lift", anchor="feet", radius=28, count=30, dur=1.6, color="second"),
          FX("charge", anchor="root", size=3.0, dur=1.2, color="second")]),
    # the vulture wings lift: arms rising out to the sides and up, onto her toes
    K(0.7, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(12, 0, 0), head=(12, 0, 0), R=(0.8, 0.55, 0.05, 1),
             rw=(0, 0, -20), L=(-0.8, 0.55, 0.05, 1), lw=(0, 0, 20), feet=tiptoe(0.45)), ease="inout", hold=0.3,
      tremble=1.4, fx=[FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="accent")]),
    # THE CHANGE: the vulture crown of the Two Lands
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.25, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.6, 0.8, 0.1, 1),
              rw=(0, 0, -30), L=(-0.6, 0.8, 0.1, 1), lw=(0, 0, 30), feet=tiptoe(0.45), air=True),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=["cleopatra/vulture_crown"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="wings", anchor="root", dist=0, size=30, strike=0.0, dur=4.5, color="second",
             color2="main"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=6.0, count=54, dur=1.0, color="second", motif="dust"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=0.9, dur=0.6)]),
    # the handmaids rise of gold light at her shoulders; she settles, arms lowering into a crown over her head
    K(0.45, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.25, 0.9, -0.2, 0.75),
              rw=(0, 0, 40), L=(-0.25, 0.9, -0.2, 0.75), lw=(0, 0, -40), feet=tiptoe(0.4)), ease="inout",
      fx=[FX("summon", anchor="root", dist=0, count=2, size=4, dur=3.0, color="second"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="second")]),
    # a slow pirouette on her toes, arms held in that crown
    K(0.7, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.25, 0.9, -0.2, 0.75),
             rw=(0, 0, 40), L=(-0.25, 0.9, -0.2, 0.75), lw=(0, 0, -40), feet=tiptoe(0.4)), spin=360, ease="inout",
      fx=[FX("burst", anchor="root", size=4.0, count=34, dur=2.0, color="second", motif="petal", delay=-0.5)]),
    # her charming guard, held
    K(0.6, GUARD, ease="inout", hold=0.7),
], notes="Sarcophagus pose, arms open into vulture wings and lift (the change), handmaids rise, a slow pirouette.")

# =========================================================================================== extras
# Signature outcome: an Enthralled enemy attacks her - she sweeps the blow aside like guiding a dance partner and it
# lands on the nearest other enemy within 25 studs (in a duel it misses and leaves them open 0.4 s)
REDIRECT = Extra("Redirect", Clip([
    # the blow comes: she leans back a touch, chin up, the right palm rising to meet it
    K(0.08, S(lt=(8, 10, 0), lt_p=(0, -0.3, 0), ut=(8, 6, 0), head=(8, 0, 0), R=(0.25, 0.3, -0.6, 0.6),
              rw=(-60, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("R", 0.8)), ease="out"),
    # and sweeps it aside, palm across to her left, her body turning with it
    K(0.12, S(lt=(-6, 36, 0), lt_p=(0, -0.4, 0), ut=(-2, 24, 0), head=(0, -20, 0), R=(-0.5, 0.2, -0.5, 0.7),
              rw=(0, 0, 40), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 1.0)), snap=0.15, mark="VFX_Redirect",
      sfx=["cleopatra/redirect"],
      fx=[FX("slash", anchor="root", radius=6, arc=120, tilt=10, spin=1, width=1.2, dur=0.3, color="second",
             particles=True),
          FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="second", motif="petal")]),
    # a finger pointing the way it went: not me - them
    K(0.18, S(lt=(0, 40, 0), lt_p=(0, -0.35, 0), ut=(2, 28, 0), head=(4, -30, 0), R=(-0.8, 0.15, -0.35, 0.85),
              rw=(0, 0, 20), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.9)), ease="inout", hold=0.25),
    K(0.3, GUARD, ease="inout", hold=0.1),
], notes="Redirect (signature): an Enthralled enemy's attack swept aside with an open palm and pointed into the "
         "nearest other enemy within 25 studs."), role="outcome")

# Body tell: while any enemy within 25 studs is Enthralled she carries this over her walk - the right hand held out
# palm up, fingers slowly curling a come-hither, the left hand on her hip, head tilted
_CH = S(lt=(0, 14, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(8, 0, 12), R=(0.45, 0.15, -0.75, 0.8), rw=(-60, 0, 0),
        L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.7))
CHARMING = Extra("Charming", Clip([
    K(0, _CH, fx=[FX("aura", anchor="root", size=1.4, dur=1.2, color="second"),
                  FX("burst", anchor="hand_r", size=0.8, count=6, dur=0.8, color="second", motif="petal")]),
    K(0.45, tweak(_CH, R=(0.35, 0.35, -0.45, 0.5), rw=(70, 0, 0), head=(8, -10, 16)), ease="inout"),
    K(0.45, _CH, ease="inout", hold=0.2),
], loop=True, mask="upper", notes="Charming (upper body loop): the right hand held out palm up, fingers curling a "
                                   "slow come-hither, the left hand on her hip."), role="overlay")

# Passive, Nine Tongues: the first time an enemy is Enthralled she has learned their language - two fingers to her
# lips, then the hand opened toward them; nine small gold glyph sparks ring her head
NINE_TONGUES = Extra("NineTongues", Clip([
    K(0.14, S(lt=(4, 16, 0), lt_p=(0, -0.25, 0), ut=(8, 10, 0), head=(8, 0, 6), R=(-0.1, 0.8, -0.45, 0.45),
              rw=(-50, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.7)), ease="inout", hold=0.22,
      sfx=["cleopatra/nine_tongues"],
      fx=[FX("ring", anchor="head", radius=2.0, width=0.4, count=1, dur=1.0, air=True, color="second")]),
    K(0.16, S(lt=(-4, -6, 0), lt_p=(0, -0.3, 0), ut=(-2, -4, 0), head=(-2, 0, 0), R=(0.35, 0.25, -0.85, 0.88),
              rw=(-80, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.9)), ease="out", hold=0.3,
      mark="VFX_Learned",
      fx=[FX("burst", anchor="head", size=1.6, count=9, dur=1.2, color="second", motif="star"),
          FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.6, color="main", motif="note")]),
    K(0.3, GUARD, ease="inout", hold=0.1),
], mask="upper", notes="Passive, Nine Tongues: two fingers to her lips, then the open hand toward the newly "
                       "Enthralled enemy; their Devotion never drops below 1 again this fight."), role="passive")

# V hold: riding the barge as its figurehead (4 s, steering at 35 studs/s), swaying, perfume clouds off the stern
SAIL = Extra("Sail", Clip([
    K(0, _SAIL, fx=[FX("burst", anchor="root", size=2.4, count=12, dur=1.0, color="accent", motif="smoke"),
                    FX("trail", anchor="root", dur=0.8, width=8.0, afterimages=0, color="second")]),
    K(0.5, tweak(_SAIL, lt=(-8, 0, -6), ut=(10, 0, 8), head=(-4, 0, -6), R=(0.15, 0.5, -0.9, 0.95)), ease="inout"),
    K(0.5, _SAIL, ease="inout"),
], loop=True, end_rest=False, notes="V hold (up to 4 s): standing on the prow as its figurehead, right arm pointing "
                                    "the way, left arm trailing like a sail, swaying to the flutes."),
    role="loop", key="V")

# The cobra-queen's M1: a 25-stud fang strike, both hands together as fangs (+1 Devotion)
FANG_STRIKE = Extra("FangStrike", Clip([
    K(0, _HOOD),
    K(0.12, S(lt=(18, 0, 0), lt_p=(0, 0.0, 0), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.2, 0.85, 0.2, 0.85),
              rw=(50, 0, 0), L=(-0.2, 0.85, 0.2, 0.85), lw=(50, 0, 0), feet=tiptoe(0.55)), ease="out", hold=0.04),
    K(0.09, S(lt=(-30, 0, 0), lt_p=(0, -0.65, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.08, -0.2, -1, 0.95),
              rw=(40, 0, 0), L=(-0.08, -0.2, -1, 0.95), lw=(40, 0, 0), feet=lunge("L", 1.4)), snap=0.2,
      hitstop=0.1, hit=True,
      fx=[FX("beam", anchor="front", length=25, width=3.0, dur=0.3, color="main", impact=True),
          FX("burst", anchor="front", dist=22, size=1.8, count=16, dur=0.5, color="second", motif="petal")]),
    K(0.22, _HOOD, ease="inout", hold=0.06),
], end_rest=False, notes="Queen of Kings M1: rearing up on her toes, then both hands darting out together as fangs, "
                         "25 studs (+1 Devotion)."), role="form", key="F",
    strike=strike("line", knock="back", power=5, reach=25, width=4, devotion=1))

KIT = settle_floor(Kit("Cleopatra", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
                       extras=[REDIRECT, CHARMING, NINE_TONGUES, SAIL, FANG_STRIKE]))
