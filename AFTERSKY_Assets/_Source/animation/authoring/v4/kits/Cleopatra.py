"""Cleopatra (Historical Form, bare hands: the crook, the flail, the cup and the asp are all in her hands' shapes):
Queen of Kings.

  M1   four blows: a high crook hook round the neck pulled back to the hip, a low crook hook at the ankle swept aside,
       a turning backhand at head height, then the flail snapped up from low behind into an arabesque (12 studs).
  Z    Rolled in the Bedroll: arms crossed tight, a crouch, two tumbling somersaults rolled up in the carpet, then
       she lands and unrolls with arms flung wide, chin high: ta-da (the 10-stud dazzle).
  X    Basket of Figs: the basket on her hip, a fig to her lips, an underhand lob of the basket, then her right arm
       becomes the asp and bites three times, weaving, and rises beside her face.
  C    Pearl in Vinegar: the pearl unhooked from her ear and held to the light, dropped in the cup, swirled, drunk
       with her head thrown back; a twirl for the wager; then the empty cup flicked out (the hold's throw).
  V    Purple Sails at Tarsus: a glance back over her shoulder, both arms wave the barge in from behind, she poses as
       its figurehead, beckons the crowd to the rail, thrusts both palms as the prow rams, sways to the flutes.
  F    Queen of Kings: kneeling with crook and flail crossed, she rises in a column of gold sand, the cobra hood
       opens over her head (the change), she sways, rears and strikes with both hands as fangs, hovers, descends.
  Awaken  Descended of So Many Kings: the sarcophagus pose, arms crossed; the arms open into vulture wings and lift
       (the change); the handmaids rise at her shoulders; a slow pirouette, arms in a crown; her charming guard.
"""
from powers_v4_lib import *  # noqa: F401,F403
from powers_v4_lib import _auto_release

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
            if sp.get("legs") or sp.get("air") or b.spin or b.flip:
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
          snap=0.25, hitstop=0.12, hit=True,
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
Z = Move(
    tap=Clip([
        # wrapped tight: arms crossed on her chest, crouched, about to roll
        K(0.26, S(lt=(-22, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(-14, 0, 0), feet=squat(0.8), **CROSSED),
          ease="inout", label="gather", hold=0.25, tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.4, dur=0.5, color="main")]),
        # into the air, rolled in the carpet
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, 1.7, 0), ut=(-16, 0, 0), head=(-10, 0, 0), legs=TUCK, air=True,
                  **CROSSED), mark=["VFX_Roll", "IFrameStart"], label="release",
          fx=[FX("trail", anchor="root", dur=0.8, width=3.0, afterimages=5, color="main"),
              FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="second", motif="dust")]),
        # two tumbling somersaults along the ground (projectiles glance off the roll)
        K(0.6, S(lt=(-20, 0, 0), lt_p=(0, 1.6, 0), ut=(-14, 0, 0), head=(-10, 0, 0), legs=TUCK, air=True,
                 **CROSSED), flip=-720, ease="linear",
          fx=[FX("cyclone", anchor="root", radius=5, height=6, dur=0.6, color="main")]),
        # legs open out of the tuck just before touching down
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, 0.9, 0), ut=(-4, 0, 0), R=(0.4, 0.0, -0.5, 0.6), L=(-0.4, 0.0, -0.5, 0.6),
                 legs={"RightUpperLeg": (24, 0, 4), "RightLowerLeg": (-34, 0, 0), "LeftUpperLeg": (34, 0, -4),
                       "LeftLowerLeg": (-44, 0, 0)}, air=True), ease="out"),
        # she lands and UNROLLS: arms flung wide, chin up, one knee soft - the dazzle
        K(0.12, planted(S(lt=(8, 0, 0), lt_p=(0, -0.45, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.9, 0.45, -0.2, 1),
                          rw=(0, 0, -30), L=(-0.9, 0.45, -0.2, 1), lw=(0, 0, 30), feet=lunge("L", 0.9))),
          snap=0.2, hitstop=0.14, hit=True, mark=["Land", "IFrameEnd"],
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=1.0, color="second", motif="petal"),
              FX("ring", anchor="feet", radius=10, width=2.4, count=2, dur=0.7, color="main"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="accent", motif="dust", delay=0.05)]),
        # a coy finish: one hand at her chin, the other on her hip, petals coming down
        K(0.32, planted(S(lt=(2, 16, 0), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(6, 0, 6), R=(-0.1, 0.45, -0.6, 0.4),
                          rw=(-20, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.8))), ease="inout",
          hold=0.6, fx=[FX("burst", anchor="root", size=3.6, count=26, dur=1.8, color="second", motif="petal")]),
        K(0.38, planted(REST), ease="inout"),
    ], end_rest=False, notes="Arms crossed, two tumbling somersaults rolled in the carpet, unrolled with arms wide."),
    strike=strike("circle", knock="none", power=6, radius=10),
    motion=dash("VFX_Roll", "Land", 25),
    hold_fx=[FX("charge", anchor="root", size=2.2, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.0, count=6, dur=0.4, loop=True, color="second", motif="petal")],
)
Z.release = _auto_release(Z.tap)        # the hold version, closing on its own planted REST (post-flip)
Z.release.end_rest = False

# =========================================================================================== X: Basket of Figs
X = Move(
    tap=Clip([
        # the basket on her left hip; a fig plucked and lifted to her lips
        K(0.24, S(lt=(2, 20, 0), lt_p=(0, -0.25, 0), ut=(4, 12, 0), L=(-0.45, -0.45, -0.35, 0.5),
                  R=(0.05, -0.3, -0.6, 0.55), rw=(-30, 0, 0), feet=lunge("L", 0.7)), ease="inout"),
        K(0.24, S(lt=(4, 18, 0), lt_p=(0, -0.2, 0), ut=(8, 10, 0), head=(8, 0, 6), L=(-0.45, -0.45, -0.35, 0.5),
                  R=(-0.05, 0.6, -0.5, 0.38), rw=(-40, 0, 0), feet=lunge("L", 0.7)), ease="inout", hold=0.2,
          fx=[FX("burst", anchor="hand_r", size=0.7, count=6, dur=0.5, color="main", motif="star")]),
        # both hands under the basket, low and back: the underhand lob wound up
        K(0.2, S(lt=(-18, -10, 0), lt_p=(0, -0.8, 0), ut=(-10, -6, 0), head=(10, 0, 0), R=(0.2, -0.85, 0.1, 0.8),
                 rw=(40, 0, 0), L=(-0.05, -0.85, 0.1, 0.8), lw=(40, 0, 0), feet=lunge("L", 1.2)), label="gather",
          hold=0.2, tremble=1.0),
        # LOB: both arms sweep up and forward, onto her toes, the basket arcs 35 studs
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.2, 0.7, -0.7, 1),
                  rw=(-30, 0, 0), L=(-0.2, 0.7, -0.7, 1), lw=(-30, 0, 0), feet=tiptoe(0.55)),
          snap=0.18, mark="Release", label="release",
          fx=[FX("projectile", anchor="hands", size=3.0, range=35, speed=70, lob=True, trail=True, impact=True,
                 color="second"),
              FX("burst", anchor="front", dist=35, size=3.0, count=24, dur=0.8, color="second", motif="shard",
                 delay=0.5)]),
        # her right arm becomes the asp: hand cocked as the head, coiled back by her shoulder
        K(0.2, S(lt=(-6, -10, 0), lt_p=(0, -0.5, 0), ut=(-2, -6, 0), R=(0.3, 0.15, -0.45, 0.5), rw=(50, 0, 0),
                 L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.1))),
        # three bites, weaving between each
        K(0.08, S(lt=(-20, -14, 0), lt_p=(0, -0.65, 0), ut=(-8, -10, 0), R=(0.1, 0.0, -1, 1), rw=(30, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.35)), snap=0.2, hitstop=0.08, hit=True,
          fx=[FX("ring", anchor="front", dist=35, radius=5, width=1.0, dur=0.4, air=True, color="main"),
              FX("burst", anchor="front", dist=35, size=1.6, count=12, dur=0.4, color="main", motif="shard")]),
        K(0.14, S(lt=(-4, 10, 4), lt_p=(0, -0.5, 0), ut=(-2, 8, 6), R=(-0.1, 0.2, -0.45, 0.5), rw=(50, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.1))),
        K(0.08, S(lt=(-20, 6, 0), lt_p=(0, -0.65, 0), ut=(-8, 4, 0), R=(-0.1, -0.15, -1, 1), rw=(30, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.35)), snap=0.2, hitstop=0.08, hit=True,
          fx=[FX("ring", anchor="front", dist=35, radius=5, width=1.0, dur=0.4, air=True, color="main"),
              FX("burst", anchor="front", dist=35, size=1.6, count=12, dur=0.4, color="main", motif="shard")]),
        K(0.14, S(lt=(-4, -16, -4), lt_p=(0, -0.5, 0), ut=(-2, -10, -6), R=(0.35, 0.1, -0.45, 0.5), rw=(50, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.1))),
        K(0.08, S(lt=(-22, -18, 0), lt_p=(0, -0.7, 0), ut=(-8, -12, 0), R=(0.15, 0.1, -1, 1), rw=(30, 0, 0),
                  L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 1.4)), snap=0.22, hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="front", dist=35, radius=8, width=1.6, dur=0.5, air=True, color="main"),
              FX("burst", anchor="front", dist=35, size=2.4, count=20, dur=0.6, color="accent", motif="star")]),
        # the asp rises beside her face, swaying, as the venom works
        K(0.3, S(lt=(2, 14, 0), lt_p=(0, -0.25, 0), ut=(6, 8, 0), head=(4, -14, 0), R=(0.2, 0.7, -0.35, 0.55),
                 rw=(60, 0, 0), L=(-0.45, -0.5, 0.1, 0.5), feet=lunge("L", 0.75)), ease="inout", hold=0.5,
          tremble=0.6, fx=[FX("burst", anchor="front", dist=35, size=2.0, count=14, dur=1.6, color="main",
                              motif="shard")]),
    ], notes="Basket on the hip, a fig to her lips, an underhand lob, then her arm is the asp: three bites."),
    strike=strike("circle", knock="none", power=7, radius=10, centre=35),
    hold_fx=[FX("zone", anchor="feet", radius=6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=5, dur=0.4, loop=True, color="main", motif="shard")],
)

# =========================================================================================== C: Pearl in Vinegar
C = Move(
    tap=Clip([
        # the pearl unhooked from her right ear...
        K(0.26, S(lt=(2, 10, 6), lt_p=(0, -0.2, 0), ut=(4, 8, 8), head=(0, -14, 10), R=(0.05, 0.75, -0.15, 0.4),
                  rw=(0, 0, -30), L=(-0.3, -0.2, -0.6, 0.5), lw=(60, 0, 0), feet=stand(0.6)), ease="inout"),
        # ...held up to the light between two fingers
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.2, 0.9, -0.4, 0.95),
                 rw=(-20, 0, 0), L=(-0.3, -0.15, -0.6, 0.5), lw=(60, 0, 0), feet=tiptoe(0.5)), ease="inout",
          hold=0.25, fx=[FX("burst", anchor="hand_r", size=1.0, count=8, dur=0.6, color="core", motif="star")]),
        # dropped into the cup in her left hand: a fizz and a hiss
        K(0.18, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-12, 0, 0), R=(0.0, 0.0, -0.6, 0.5),
                  rw=(-30, 0, 0), L=(-0.1, -0.2, -0.65, 0.5), lw=(60, 0, 0), feet=stand(0.6)), ease="in",
          fx=[FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.5, color="core", motif="star"),
              FX("ring", anchor="hand_l", radius=4, width=0.6, dur=0.4, air=True, color="accent")]),
        # the cup swirled, twice round
        K(0.16, S(lt=(-4, 8, 0), lt_p=(0, -0.3, 0), ut=(-2, 6, 0), R=(0.45, -0.4, -0.3, 0.6), rw=(0, 0, -20),
                  L=(-0.25, -0.1, -0.7, 0.55), lw=(60, 0, 20), feet=stand(0.6)), ease="inout"),
        K(0.16, S(lt=(-4, -8, 0), lt_p=(0, -0.3, 0), ut=(-2, -6, 0), R=(0.45, -0.4, -0.3, 0.6), rw=(0, 0, -20),
                  L=(-0.05, -0.2, -0.65, 0.55), lw=(60, 0, -20), feet=stand(0.6)), ease="inout", label="gather",
          hold=0.1, tremble=0.8),
        # she drinks: head thrown back, cup at her lips, the right hand floating out to the side
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(16, 0, 0), head=(26, 0, 0), L=(0.05, 0.45, -0.4, 0.38),
                  lw=(70, 0, 0), R=(0.95, 0.2, -0.15, 1), rw=(0, 0, -40), feet=lunge("R", 0.6)), ease="inout",
          hold=0.4, fx=[FX("aura", anchor="root", size=1.8, dur=2.4, color="core"),
                        FX("charge", anchor="head", size=2.0, dur=0.5, color="accent")]),
        # the wager is on: a twirl with both arms rising, pearl light showering
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.45, 0.85, -0.2, 1),
                 rw=(0, 0, -20), L=(-0.45, 0.85, -0.2, 1), lw=(0, 0, 20), feet=tiptoe(0.45)), spin=360,
          fx=[FX("burst", anchor="root", size=4.0, count=40, dur=1.6, color="core", motif="note", delay=-0.2),
              FX("ring", anchor="feet", radius=12, width=1.6, dur=0.8, color="accent", delay=-0.2)]),
        # the empty cup flicked out at an Enthralled enemy (the hold's throw): a splash of iridescent vinegar
        K(0.09, S(lt=(-16, -24, 0), lt_p=(0, -0.55, 0), ut=(-8, -16, 0), L=(0.15, 0.1, -1, 1), lw=(-50, 0, 0),
                  R=(0.6, -0.3, 0.3, 0.75), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.1, mark="Release",
          label="release", hit=(0.25, 0.45),
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=30, speed=110, trail=True, impact=True,
                 color="accent"),
              FX("burst", anchor="front", dist=30, size=3.4, count=30, dur=1.0, color="core", motif="star",
                 delay=0.28)]),
        K(0.32, S(lt=(2, 14, 0), lt_p=(0, -0.25, 0), ut=(6, 8, 0), head=(6, 0, 0), R=(0.3, -0.05, -0.85, 0.75),
                  rw=(30, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.75)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.8, color="core", motif="star")]),
    ], notes="Pearl from her ear held to the light, dropped in the cup, swirled, drunk; a twirl; the cup flicked out."),
    strike=strike("point", knock="none", power=8, at="Release", radius=6, centre=30),
    hold_fx=[FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="core"),
             FX("charge", anchor="hand_l", size=1.6, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Purple Sails at Tarsus
V = Move(
    tap=Clip([
        # a glance back over her shoulder at the river behind her
        K(0.26, S(lt=(4, 40, 0), lt_p=(0, -0.25, 0), ut=(6, 30, 0), head=(0, 40, 0), R=(0.4, -0.5, -0.2, 0.6),
                  L=(-0.65, -0.2, 0.0, 0.7), feet=stand(0.65)), ease="inout", hold=0.15,
          fx=[FX("hero", shape="wave", anchor="feet", dist=-20, size=40, strike=1.0, dur=3.0, color="main",
                 color2="second")]),
        # both arms wave the barge in from behind, over her head and forward
        K(0.24, S(lt=(14, 0, 0), lt_p=(0, -0.45, 0), ut=(16, 0, 0), head=(10, 0, 0), R=(0.35, 0.95, 0.15, 1),
                  L=(-0.35, 0.95, 0.15, 1), feet=wide(0.9)), ease="inout", label="gather", hold=0.2, tremble=1.0),
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), R=(0.35, 0.3, -0.9, 1), rw=(-40, 0, 0),
                  L=(-0.35, 0.3, -0.9, 1), lw=(-40, 0, 0), feet=wide(0.9)), snap=0.15, label="release",
          fx=[FX("summon", anchor="root", dist=-6, count=1, size=10, dur=3.0, color="second"),
              FX("trail", anchor="root", dur=1.4, width=12.0, afterimages=0, color="second"),
              FX("burst", anchor="root", size=3.0, count=24, dur=1.4, color="accent", motif="smoke")]),
        # the figurehead: up on the left leg, right arm pointing the way, left arm trailing back like a sail
        K(0.24, S(lt=(-12, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(-4, 0, 0), R=(0.1, 0.45, -1, 1),
                  rw=(-20, 0, 0), L=(-0.8, 0.2, 0.25, 1), feet={"L": (-0.3, -0.1, 0), "R": (0.4, 1.1, 0.9, 35)}),
          ease="inout", hold=0.3),
        # she beckons the crowd to the rail: two curls of the fingers (pull 8 studs)
        K(0.14, S(lt=(4, 20, 0), lt_p=(0, -0.3, 0), ut=(6, 12, 0), head=(6, 0, 6), R=(0.15, 0.1, -0.9, 0.85),
                  rw=(-30, 0, 0), L=(-0.4, -0.5, 0.1, 0.5), feet=lunge("L", 0.8))),
        K(0.12, S(lt=(8, 20, 0), lt_p=(0, -0.3, 0), ut=(10, 12, 0), head=(6, 0, 6), R=(0.1, 0.2, -0.6, 0.55),
                  rw=(60, 0, 0), L=(-0.4, -0.5, 0.1, 0.5), feet=lunge("L", 0.8)), snap=0.15, hitstop=0.08, hit=True,
          fx=[FX("tether", anchor="hand_r", dist=20, width=1.4, hand=True, dur=0.6, color="second"),
              FX("burst", anchor="front", dist=14, size=2.2, count=16, dur=0.8, color="accent", motif="smoke")]),
        # THE PROW RAMS: both palms thrust forward from her chest
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), R=(0.15, 0.0, -0.5, 0.42), rw=(-70, 0, 0),
                  L=(-0.15, 0.0, -0.5, 0.42), lw=(-70, 0, 0), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-24, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, 0.05, -1, 1),
                  rw=(-75, 0, 0), L=(-0.15, 0.05, -1, 1), lw=(-75, 0, 0), feet=lunge("L", 1.55)),
          snap=0.25, hitstop=0.18, hit=True, mark="Impact",
          fx=[FX("cone", anchor="front", length=60, angle=22, dur=0.6, color="second"),
              FX("ring", anchor="front", dist=10, radius=12, width=2.4, dur=0.6, air=True, color="main"),
              FX("burst", anchor="front", dist=12, size=4.0, count=40, dur=0.9, color="accent", motif="dust"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # she sways to the flutes as the barge glides past
        K(0.3, S(lt=(2, 0, -8), lt_p=(0, -0.3, 0), ut=(4, 0, 10), head=(0, 0, 8), R=(0.6, 0.45, -0.4, 0.8),
                 rw=(0, 0, -30), L=(-0.6, -0.1, -0.4, 0.7), lw=(0, 0, 30), feet=stand(0.7)), ease="inout",
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.8, color="accent", motif="smoke")]),
        K(0.3, S(lt=(2, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, -10), head=(0, 0, -8), R=(0.6, -0.1, -0.4, 0.7),
                 rw=(0, 0, -30), L=(-0.6, 0.45, -0.4, 0.8), lw=(0, 0, 30), feet=stand(0.7)), ease="inout",
          hold=0.25),
    ], notes="A glance back, both arms wave the barge in, the figurehead pose, a beckon, the prow's double palm-thrust."),
    strike=strike("line", knock="back", power=11, reach=60, width=12),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=6.0, afterimages=0, loop=True, color="second"),
             FX("burst", anchor="root", size=1.2, count=6, dur=0.4, loop=True, color="accent", motif="smoke")],
)

# =========================================================================================== F: Queen of Kings
F = Move(
    tap=Clip([
        # kneeling, crook and flail crossed on her chest, head bowed: a hooded shadow unfurls on the ground
        K(0.5, S(lt=(-6, 0, 0), lt_p=(0, -1.2, 0), ut=(-4, 0, 0), head=(-18, 0, 0), feet=kneel("R"), **CROSSED),
          ease="inout", hold=0.4,
          fx=[FX("darken", intensity=0.55, dur=7.5),
              FX("field", anchor="feet", radius=40, dur=3.0, color="dark")]),
        # she rises in a column of gold sand, arms still crossed
        K(0.8, S(lt=(4, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(4, 0, 0), feet=air(0.25, 0.2),
                 legs={"RightUpperLeg": (6, 0, 2), "RightLowerLeg": (-6, 0, 0), "LeftUpperLeg": (6, 0, -2),
                       "LeftLowerLeg": (-6, 0, 0)}, air=True, **CROSSED),
          ease="inout", mark=["VFX_Rise", "SuperArmorStart"], hold=0.2, tremble=1.0,
          fx=[FX("cyclone", anchor="root", radius=12, height=16, dur=1.0, color="second"),
              FX("pillar", anchor="feet", radius=6, height=80, dur=1.0, color="second"),
              FX("lift", anchor="feet", radius=40, count=34, dur=1.4, color="second"),
              FX("ring", anchor="feet", radius=40, width=3.0, dur=1.0, color="main")]),
        # THE HOOD OPENS: arms sweep up and out over her head, wrists curled in - the cobra-queen (the change)
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, 3.2, 0), ut=(14, 0, 0), head=(8, 0, 0), R=(0.75, 0.7, 0.05, 0.95),
                  rw=(0, 0, 50), L=(-0.75, 0.7, 0.05, 0.95), lw=(0, 0, -50), feet=air(0.25, 0.2),
                  legs={"RightUpperLeg": (4, 0, 2), "RightLowerLeg": (-4, 0, 0), "LeftUpperLeg": (4, 0, -2),
                        "LeftLowerLeg": (-4, 0, 0)}, air=True),
          snap=0.2, hitstop=0.2, mark="ModelSwap",
          fx=[FX("flash", intensity=0.7, dur=0.3, color="core"),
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
        # rears back...
        K(0.24, S(lt=(22, 0, 0), lt_p=(0, 3.6, 0), ut=(16, 0, 0), head=(-10, 0, 0), R=(0.2, 0.9, 0.2, 0.9),
                  rw=(50, 0, 0), L=(-0.2, 0.9, 0.2, 0.9), lw=(50, 0, 0), feet=air(0.3, 0.4), air=True),
          ease="out", hold=0.25, tremble=1.6,
          fx=[FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=30, strike=0.4, dur=3.2,
                 color="main", color2="second")]),
        # ...and STRIKES: both hands together as fangs, the whole body lunging down at them
        K(0.13, S(lt=(-46, 0, 0), lt_p=(0, 2.4, 0), ut=(-16, 0, 0), head=(24, 0, 0), R=(0.08, -0.35, -1, 1),
                  rw=(40, 0, 0), L=(-0.08, -0.35, -1, 1), lw=(40, 0, 0), legs=DIVE_AIR, air=True),
          ease="in", hitstop=0.3, hit=True, mark=["Impact", "VFX_Strike"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("cone", anchor="front", length=45, angle=40, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=40, width=5.0, count=3, dur=1.0, color="second"),
              FX("burst", anchor="front", dist=10, size=7.0, count=50, dur=1.2, color="second", motif="petal"),
              FX("shake", intensity=1.1, dur=0.8)]),
        # she coils back up into the hood and hovers
        K(0.35, S(lt=(6, 0, 0), lt_p=(0, 3.0, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.7, 0.7, 0.05, 0.95),
                  rw=(0, 0, 50), L=(-0.7, 0.7, 0.05, 0.95), lw=(0, 0, -50), feet=air(0.25, 0.2), air=True),
          ease="inout", hold=0.5, tremble=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="petal")]),
        # descending, queenly, into her guard as the cobra-queen
        K(0.6, S(lt=(0, 18, 0), lt_p=(0, -0.3, 0), ut=(4, 8, 0), head=(4, 0, 0), R=(0.3, -0.05, -0.85, 0.75),
                 rw=(30, 0, 0), L=(-0.5, -0.55, 0.1, 0.5), feet=lunge("L", 0.7)), ease="inout",
          mark=["Land", "SuperArmorEnd"], hold=0.5,
          fx=[FX("ring", anchor="feet", radius=20, width=2.0, dur=0.8, color="main")]),
    ], notes="Kneels with crook and flail crossed, rises in gold sand, the hood opens, sways, rears and strikes."),
    strike=strike("circle", knock="none", power=12, radius=40),
    motion=rise("VFX_Rise", "Land", 4, 2.5),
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
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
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

KIT = settle_floor(Kit("Cleopatra", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN))
