"""Spartacus (Historical, a curved sica in the right hand; the broken manacle chain and a small parmula on the left arm):
Unbroken.

v5: staged moves, Defiance and Unchained made visible (the cracking shackle gauge, glowing links, the Unchained carry,
Oppressor marks on whoever controlled him), contact hitstop and sound cues.
  M1   four blows: a low backhand sica hook at the legs, a hooking cut over the shield, a full-turn lash of the
       manacle chain to his left, a parmula shoulder-check with a stamp (0.4 s stagger).
  Z    Shackles of Capua: wrists bound low and straining -> wrenched apart (ring of links) -> a hop -> both fists
       hammered into the ground (second ring, knockback) | tail: both fists raised, chains hanging broken.
  X    Kitchen Knives and Spits: plucks a spit from behind his hip, a crossover hop, a left-handed javelin wind-up,
       the whip throw, a follow-through, the sica pointed at the skewered target | recast on hit: Drag Them Back,
       the chain through the spit's eye hauled in and a rising sica cut as they arrive | tail: guard |
       hold: Cleaver Rush, two cleavers, a dash and six chops, the last launching.
  C    Vines of Vesuvius: whirls the vine overhead, casts it and crouches on the taut rope, is yanked into a long swing
       (feet first through the arc) to its top | recast: Fall on the Camp, lets go into a front flip and drops behind
       them with a falling sica strike | tail: a low guard in the falling leaves.
  V    The Fasces of Varinius: reaches up and seizes the ghost fasces, hauls it back, smashes its axe down, then leaps
       into a starburst as the binding bursts and twelve rods fly out | tail: the sica raised like a rod |
       hold: Break It Over the Knee, the bundle snapped across his knee and the rods hurled at those who chained him.
  F    The Charge at the Silarus: waves away the horse, kneels and drives a fist into the earth (the chains rise for
       1.2 s), springs up as they erupt, charges carving three cuts, leaps, the two-handed chain-and-sica blow |
       tail: kneels, rises with a fist in the air.
  Awaken  The Army of the Unchained: kneeling in shackles, he strains them apart and stands, they burst into molten
       gauntlets, he hammers the gauntlets together like an anvil twice, a fist raised over his army.
  Extras  BreakFree (bursting out of a stun: Defiance), ChainsTaken (passive: an ally near him is chained, he wrenches
          his own chain toward them), Unchained (upper-body loop at 100 Defiance: the loose chain swinging from his
          fist).
"""
from powers_v4_lib import *  # noqa: F401,F403
from powers_v4_lib import _auto_release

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


def release_planted(tap):
    rl = _auto_release(tap)
    rl.end_rest = False
    return rl

# ---- the one recurring stance: thracian guard, sica low and forward, parmula arm high -------------------------------
GUARD = S(lt=(-8, -14, 0), lt_p=(0, -0.55, 0), ut=(-2, -6, 0),
          R=(0.45, -0.4, -0.75, 0.8), aim=(0.1, 0.1, -1),
          L=(-0.15, 0.15, -0.85, 0.62), feet=lunge("R", 1.05))

# =========================================================================================== M1: Sica-and-shackle
M1 = [
    # 1. a low backhand hook at the legs: blade cocked at the left hip, ripped out to the right, very low
    Clip([
        K(0.13, S(lt=(-4, 32, 0), lt_p=(0, -0.45, 0), ut=(0, 22, 0), R=(-0.75, -0.3, -0.3, 0.8),
                  aim=(-0.8, -0.3, 0.3), L=(0.15, 0.05, -0.85, 0.6), feet=lunge("R", 1.0))),
        K(0.09, S(lt=(-22, -34, 0), lt_p=(0, -0.9, 0), ut=(-10, -26, 0), head=(-6, 0, 0),
                  R=(0.9, -0.5, -0.25, 1.0), aim=(0.6, -0.55, 0.55), L=(-0.35, 0.0, -0.8, 0.65),
                  feet=lunge("R", 1.55)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=-14, spin=-1, width=1.1, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=3, size=0.9, count=8, dur=0.3, color="second", motif="spark")]),
        K(0.16, S(lt=(-16, -28, 0), lt_p=(0, -0.8, 0), ut=(-6, -20, 0), R=(0.75, -0.6, 0.0, 0.95),
                  aim=(0.5, -0.5, 0.7), L=(-0.3, 0.0, -0.8, 0.65), feet=lunge("R", 1.5)), hold=0.08),
    ], notes="A low backhand sica hook at the legs from a deep right lunge."),
    # 2. the hook over the shield: blade high behind the head, parmula pushed out, the curved edge pulled down at him
    Clip([
        K(0.14, S(lt=(8, -10, 0), lt_p=(0, -0.15, 0), ut=(12, -16, 0), head=(6, 0, 0), R=(0.3, 1, 0.15, 0.95),
                  aim=(0.2, 0.3, 1), L=(-0.1, 0.1, -1, 0.72), feet=tiptoe(0.6))),
        K(0.1, S(lt=(-30, 10, 0), lt_p=(0, -0.75, 0), ut=(-14, 8, 0), head=(10, 0, 0), R=(0.05, -0.15, -1, 0.95),
                 aim=(0, -0.9, 0.35), L=(-0.55, -0.35, -0.45, 0.7), feet=lunge("L", 1.45)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=84, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=3.5, size=1.0, count=8, dur=0.32, color="accent", motif="spark")]),
        K(0.16, S(lt=(-14, 16, 0), lt_p=(0, -0.6, 0), ut=(-4, 12, 0), R=(0.35, -0.55, -0.25, 0.7),
                  aim=(0.1, -0.7, 0.7), L=(-0.4, 0.05, -0.75, 0.7), feet=lunge("L", 1.3)), hold=0.08),
    ], notes="The sica hooked over the shield: high behind the head, pulled down and back toward him."),
    # 3. the broken manacle chain: cocked across to the right, then a full turn to his LEFT with the chain arm out
    Clip([
        K(0.12, S(lt=(-6, -42, 0), lt_p=(0, -0.55, 0), ut=(0, -30, 0), L=(0.7, 0.3, 0.1, 0.9),
                  R=(0.4, -0.45, 0.35, 0.7), aim=(0.2, -0.3, 1), feet=wide(0.95)),
          fx=[FX("slash", anchor="root", radius=14, arc=340, tilt=12, spin=1, width=1.4, dur=0.32, color="main",
                 particles=True, delay=0.08)]),
        K(0.26, S(lt=(-8, 32, 0), lt_p=(0, -0.6, 0), ut=(0, 20, 0), L=(-1, 0.15, -0.3, 1), R=(0.6, -0.5, 0.2, 0.8),
                  aim=(0.4, -0.4, 0.8), feet=wide(1.0)), spin=360, hit=(-0.18, 0.04), mark="ComboWindow@+0.1"),
        K(0.1, S(lt=(-12, 44, 0), lt_p=(0, -0.7, 0), ut=(-4, 26, 0), L=(-0.8, -0.25, -0.55, 1),
                 R=(0.6, -0.5, 0.3, 0.8), aim=(0.4, -0.4, 0.8), feet=wide(1.05)), hitstop=0.05,
          fx=[FX("burst", anchor="front", dist=6, size=1.3, count=12, dur=0.4, color="second", motif="spark")]),
        K(0.14, S(lt=(-6, 30, 0), lt_p=(0, -0.55, 0), ut=(0, 16, 0), L=(-0.6, -0.6, -0.3, 0.9),
                  R=(0.5, -0.5, 0.2, 0.8), aim=(0.3, -0.4, 0.8), feet=wide(0.95)), hold=0.06),
    ], notes="A full turn to the left swinging the broken manacle chain out to 14 studs."),
    # 4. the parmula check: coiled behind the shield, then the left shoulder and forearm driven through, a stamp
    Clip([
        K(0.16, S(lt=(-10, -32, 0), lt_p=(0, -0.85, 0), ut=(-6, -20, 0), head=(4, 20, 0), L=(0.35, -0.05, -0.7, 0.55),
                  R=(0.5, -0.3, 0.5, 0.75), aim=(0.3, 0.2, 1), feet=wide(1.0, 0.2)), hold=0.06, tremble=1.5),
        K(0.09, S(lt=(-26, -58, 0), lt_p=(0, -0.7, 0), ut=(-8, -24, 0), head=(6, 30, 0), L=(0.1, 0.0, -1, 0.6),
                  R=(0.7, -0.4, 0.5, 0.8), aim=(0.5, 0.1, 0.8), feet=lunge("L", 1.65)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=3, size=1.8, count=16, dur=0.45, color="second", motif="spark"),
              FX("ring", anchor="front", dist=3, radius=6, width=1.0, dur=0.4, air=True, color="main"),
              FX("ring", anchor="feet", radius=7, width=1.0, dur=0.4, color="dark"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.18, S(lt=(-18, -50, 0), lt_p=(0, -0.6, 0), ut=(-4, -20, 0), L=(0.0, -0.1, -0.9, 0.6),
                  R=(0.6, -0.5, 0.4, 0.85), aim=(0.4, 0.0, 0.9), feet=lunge("L", 1.55)), hold=0.25),
    ], notes="Parmula shoulder-check: coiled behind the little shield, then the shoulder driven through; 0.4 s stagger."),
]

# =========================================================================================== Z: Shackles of Capua
# Stage 1 (ends about 1.13 s): bound and straining, wrenched apart (ring one), a hop, both fists hammered down (ring two,
# knockback 10 into the walls). Tail: fists up. Hold: the chain pulled taut (stuns on him halved, Defiance doubled).
Z = Move(
    tap=Clip([
        # wrists bound together low in front, head bowed, straining against the chain
        K(0.15, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(-10, 0, 0), R=(0.3, -0.75, -0.35, 0.75),
                  aim=(0.4, -0.6, -0.7), L=(-0.3, -0.75, -0.35, 0.75), feet=wide(1.0)), ease="inout"),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(-16, 0, 0), R=(0.12, -0.55, -0.6, 0.55),
                  aim=(0.35, -0.5, -0.8), L=(-0.12, -0.55, -0.6, 0.55), feet=wide(1.1)), ease="inout", label="gather",
          hold=0.15, tremble=2.2, sfx=["spartacus/chain_strain"],
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=8, dur=0.5, width=0.9, color="dark")]),
        # the chain creaks taut: arms rising, chest arching
        K(0.15, S(lt=(4, 0, 0), lt_p=(0, -0.7, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.3, -0.15, -0.7, 0.6),
                  aim=(0.2, 0.2, -1), L=(-0.3, -0.15, -0.7, 0.6), feet=wide(1.1)), ease="inout", hold=0.05,
          tremble=2.8, fx=[FX("tether", anchor="hands", dist=2, width=0.6, dur=0.3, color="main")]),
        # WRENCHED APART: a 16-stud ring of iron links
        K(0.08, S(lt=(10, 0, 0), lt_p=(0, -0.5, 0), ut=(16, 0, 0), head=(12, 0, 0), R=(1, 0.35, -0.1, 1),
                  aim=(1, 0.5, 0), L=(-1, 0.35, -0.1, 1), feet=wide(1.15)),
          snap=0.25, hitstop=0.12, hit=True, label="release", sfx=["spartacus/chain_snap"],
          fx=[FX("ring", anchor="feet", radius=16, width=3.0, count=2, dur=0.6, color="main"),
              FX("burst", anchor="root", size=3.0, count=34, dur=0.7, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # a hop, both fists dragged up over the head
        K(0.18, S(lt=(-6, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.45, 0.9, 0.15, 0.95),
                  aim=(0.2, 1, 0.3), L=(-0.45, 0.9, 0.15, 0.95), feet=air(0.6, 0.7), air=True)),
        # both fists hammered into the ground: the second ring throws them back
        K(0.12, S(lt=(-32, 0, 0), lt_p=(0, -1.2, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.35, -0.85, -0.4, 1),
                  aim=(0.1, -1, -0.1), L=(-0.35, -0.85, -0.4, 1), feet=squat(1.1)),
          ease="in", hitstop=0.2, tier="Heavy", hit=True, mark="Impact", sfx=["spartacus/ground_pound"],
          fx=[FX("ring", anchor="feet", radius=16, width=4.0, count=3, dur=0.7, color="second"),
              FX("cracks", anchor="feet", radius=16, dur=1.4, color="main"),
              FX("debris", anchor="feet", count=16, size=1.6, dur=1.2),
              FX("burst", anchor="root", size=3.6, count=40, dur=0.9, color="main", motif="spark"),
              FX("shake", intensity=0.8, dur=0.4)]),
        Tail("Up into defiance: both fists raised, the broken chains hanging, sparks drifting down."),
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.5, 1, -0.1, 1),
                 aim=(0.3, 1, -0.2), L=(-0.5, 1, -0.1, 1), feet=wide(0.9)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=28, dur=1.8, color="second", motif="spark")]),
    ], notes="Wrists bound and straining, wrenched apart (ring), a hop, fists hammered down (ring, knockback) "
             "(stage 1); tail: fists up."),
    strike=strike("circle", knock="back", power=10, radius=16),
    hold_fx=[FX("tether", anchor="hands", dist=2, width=0.6, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="second"),
             FX("ring", anchor="feet", radius=8, dur=0.4, width=0.8, loop=True, color="dark")],
)

# =========================================================================================== X: Kitchen Knives and Spits
# Stage 1 (ends about 1.2 s): the spit plucked, a crossover hop, the 0.3 s javelin wind-up, the whip throw, the
# follow-through, the sica pointed at the skewered target. Recast on hit (0.6 s): Drag Them Back - the chain he looped
# through the spit's eye hauled in, a rising sica cut as they arrive. Hold: Cleaver Rush.
X = Move(
    tap=Clip([
        # he plucks an iron spit from behind his left hip
        K(0.16, S(lt=(-10, 22, 0), lt_p=(0, -0.55, 0), ut=(-6, 12, 0), head=(-8, -10, 0), L=(-0.4, -0.85, 0.35, 0.72),
                  R=(0.4, -0.2, -0.8, 0.7), aim=(0, 0.2, -1), feet=stand(0.8)), ease="inout"),
        # a crossover hop, the spit already drawn back
        K(0.16, S(lt=(-4, 34, 0), lt_p=(0, 0.8, 0), ut=(0, 20, 0), L=(-0.2, 0.25, 1, 0.95),
                  R=(0.25, 0.25, -1, 0.8), aim=(0, 0.2, -1), feet=air(0.5, 0.5), air=True)),
        # plant: the javelin wind-up, right shoulder at the target, sica pointing the way, back arched
        K(0.14, S(lt=(10, 46, -6), lt_p=(0, -0.6, 0), ut=(14, 28, 0), head=(0, -10, 0), L=(0.05, 0.35, 1, 1),
                  R=(0.2, 0.1, -1, 0.9), aim=(0, 0.1, -1), feet=lunge("R", 1.5)), ease="out", label="gather",
          hold=0.22, tremble=1.6, sfx=["spartacus/spit_whistle"],
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, color="main"),
              FX("burst", anchor="hand_l", size=0.8, count=6, dur=0.4, color="second", motif="ember")]),
        # THE THROW: the left arm whips over the top, the body pitches through
        K(0.09, S(lt=(-32, -40, 0), lt_p=(0, -0.8, 0), ut=(-12, -24, 0), head=(12, 20, 0), L=(0.25, -0.05, -1, 1),
                  R=(0.6, -0.6, 0.4, 0.85), aim=(0.4, -0.6, 0.6), feet=lunge("R", 1.75)),
          snap=0.15, ease="inout", hitstop=0.12, mark="Release", label="release", hit=(0.2, 0.34),
          sfx=[SFX("spartacus/spit_clang", delay=0.27)],
          fx=[FX("projectile", anchor="hand_l", size=3.2, range=40, speed=150, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.4, color="second", motif="spark"),
              FX("flash", intensity=0.2, dur=0.08, color="core"),
              FX("burst", anchor="front", dist=40, size=3.0, count=26, dur=0.8, color="second", motif="spark",
                 delay=0.27),
              FX("ring", anchor="front", dist=40, radius=8, width=1.4, dur=0.5, air=True, color="accent",
                 delay=0.27)]),
        # the follow-through: up onto the front leg, the back leg kicking up behind
        K(0.16, S(lt=(-40, -30, 0), lt_p=(0, -0.35, 0), ut=(-10, -10, 0), head=(18, 10, 0), L=(0.2, -0.7, -0.5, 0.9),
                  R=(0.65, -0.3, 0.5, 0.85), aim=(0.4, 0, 0.9), feet={"R": (0.5, -0.4, 0), "L": (-0.55, 1.3, 1.0, 30)})),
        # set down and point the sica at the skewered target
        K(0.2, S(lt=(-6, -12, 0), lt_p=(0, -0.45, 0), ut=(4, -10, 0), head=(4, 0, 0), R=(0.1, 0.15, -1, 1),
                 aim=(0, 0.12, -1), L=(-0.45, -0.35, 0.45, 0.6), feet=lunge("R", 1.2)), ease="inout",
          fx=[FX("burst", anchor="front", dist=40, size=2.0, count=16, dur=1.4, color="main", motif="ember")]),
        Cut("Drag Them Back", window=0.6, on_hit=True,
            strike=strike("point", knock="pull", power=12, at="VFX_Yank"),
            notes="Only if the spit struck (0.6 s): the broken chain he looped through the spit's eye is hauled in and "
                  "the skewered enemy is dragged 12 studs back to him, into a rising sica cut (no pin, no "
                  "knockdown). Skip it to leave them pinned on the wall or knocked down far away."),
        # the haul: the left fist ripped back past his hip, leaning away from the line
        K(0.12, S(lt=(14, 30, 0), lt_p=(0, -0.6, 0), ut=(10, 20, 0), head=(4, -10, 0), L=(-0.5, -0.4, 0.5, 0.8),
                  R=(0.45, -0.4, -0.6, 0.8), aim=(0.2, 0.0, -1), feet=lunge("R", 1.3)),
          snap=0.15, mark="VFX_Yank", sfx=["spartacus/chain_yank"],
          fx=[FX("tether", anchor="hand_l", dist=12, width=0.9, dur=0.45, color="main"),
              FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.4, color="second", motif="spark")]),
        # hand over hand: once more, the blade cocked low across his body
        K(0.14, S(lt=(18, 36, 0), lt_p=(0, -0.65, 0), ut=(12, 24, 0), head=(2, -14, 0), L=(-0.45, -0.55, 0.6, 0.9),
                  R=(-0.4, -0.5, -0.4, 0.9), aim=(-0.6, -0.5, -0.5), feet=lunge("R", 1.35)), hold=0.06,
          tremble=1.4),
        # they arrive on the end of it: a rising sica cut
        K(0.08, S(lt=(-18, -30, 0), lt_p=(0, -0.7, 0), ut=(-8, -20, 0), head=(6, 10, 0), R=(0.8, 0.4, -0.5, 1),
                  aim=(0.6, 0.6, -0.5), L=(-0.3, 0.0, -0.6, 0.7), feet=lunge("R", 1.5)),
          snap=0.2, hitstop=0.16, tier="Heavy", hit=True, payoff=True, sfx=["spartacus/spit_clang"],
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=-60, spin=-1, width=1.6, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=2.2, count=22, dur=0.5, color="second", motif="spark"),
              FX("shake", intensity=0.4, dur=0.2)]),
        K(0.2, S(lt=(-12, -22, 0), lt_p=(0, -0.6, 0), ut=(-4, -14, 0), R=(0.7, 0.2, -0.5, 0.95), aim=(0.5, 0.5, -0.6),
                 L=(-0.25, 0.05, -0.65, 0.7), feet=lunge("R", 1.4)), ease="out", hold=0.08),
        Tail("He flicks the sica clean and settles into the thracian guard."),
        K(0.3, GUARD, ease="inout", hold=0.45),
    ], notes="Plucks a spit, crossover hop, left-handed javelin wind-up, whip throw, points (stage 1); recast on hit: "
             "Drag Them Back, the chain hauled in and a rising cut; tail: guard."),
    release=Clip([
        # Cleaver Rush: two kitchen cleavers snatched from his belt, crouched to go
        K(0.12, S(lt=(-20, 6, 0), lt_p=(0, -0.75, 0), ut=(-8, 4, 0), head=(12, 0, 0), R=(0.55, -0.6, 0.2, 0.75),
                  aim=(0.3, -0.2, -0.9), L=(-0.55, -0.6, 0.2, 0.75), feet=lunge("R", 1.4)), ease="out", hold=0.06,
          sfx=["spartacus/cleaver"],
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.4, color="second", motif="ember")]),
        # the 20-stud dash, both cleavers raised
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.5, 0.6, 0.1, 0.85),
                  aim=(0.2, 0.9, 0.3), L=(-0.5, 0.6, 0.1, 0.85), feet=lunge("R", 1.6)), mark="VFX_Dash",
          fx=[FX("trail", dur=0.5, width=4, afterimages=5, color="second")]),
        # six chops, right and left by turns
        K(0.1, S(lt=(-22, -10, 0), lt_p=(0, -0.65, 0), ut=(-10, -6, 0), R=(0.25, -0.3, -0.9, 1), aim=(0, -0.8, -0.6),
                 L=(-0.5, 0.6, 0.1, 0.85), feet=lunge("R", 1.5)), snap=0.08, hitstop=0.05, hit=(0, 0.08),
          mark="Impact", sfx=["spartacus/cleaver"],
          fx=[FX("slash", anchor="root", radius=6, arc=120, tilt=80, spin=1, width=1.0, dur=0.15, color="second")]),
        K(0.1, S(lt=(-22, 10, 0), lt_p=(0, -0.65, 0), ut=(-10, 6, 0), L=(-0.25, -0.3, -0.9, 1),
                 R=(0.5, 0.6, 0.1, 0.85), aim=(0.2, 0.9, 0.3), feet=lunge("R", 1.5)), snap=0.08, hitstop=0.05,
          hit=(0, 0.08),
          fx=[FX("slash", anchor="root", radius=6, arc=120, tilt=100, spin=-1, width=1.0, dur=0.15, color="second")]),
        K(0.1, S(lt=(-24, -12, 0), lt_p=(0, -0.68, 0), ut=(-10, -6, 0), R=(0.25, -0.3, -0.9, 1), aim=(0, -0.8, -0.6),
                 L=(-0.5, 0.6, 0.1, 0.85), feet=lunge("R", 1.5)), snap=0.08, hitstop=0.05, hit=(0, 0.08),
          sfx=["spartacus/cleaver"],
          fx=[FX("slash", anchor="root", radius=6, arc=120, tilt=80, spin=1, width=1.0, dur=0.15, color="second")]),
        K(0.1, S(lt=(-24, 12, 0), lt_p=(0, -0.68, 0), ut=(-10, 6, 0), L=(-0.25, -0.3, -0.9, 1),
                 R=(0.5, 0.6, 0.1, 0.85), aim=(0.2, 0.9, 0.3), feet=lunge("R", 1.5)), snap=0.08, hitstop=0.05,
          hit=(0, 0.08),
          fx=[FX("slash", anchor="root", radius=6, arc=120, tilt=100, spin=-1, width=1.0, dur=0.15, color="second")]),
        K(0.1, S(lt=(-26, -12, 0), lt_p=(0, -0.7, 0), ut=(-12, -6, 0), R=(0.25, -0.3, -0.9, 1), aim=(0, -0.8, -0.6),
                 L=(-0.45, -0.5, 0.2, 0.85), feet=lunge("R", 1.55)), snap=0.08, hitstop=0.06, hit=(0, 0.08),
          sfx=["spartacus/cleaver"],
          fx=[FX("slash", anchor="root", radius=6, arc=120, tilt=80, spin=1, width=1.0, dur=0.15, color="second")]),
        # the sixth chop: both cleavers ripped up together - launch 8
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(0.3, 1, -0.3, 1),
                 aim=(0.1, 1, -0.3), L=(-0.3, 1, -0.3, 1), feet=lunge("R", 1.3)),
          snap=0.2, hitstop=0.2, tier="Heavy", hit=True, sfx=["spartacus/cleaver"],
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=-85, spin=1, width=1.6, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=2.6, count=26, dur=0.6, color="second", motif="ember"),
              FX("shake", intensity=0.5, dur=0.25)]),
        K(0.3, S(lt=(2, -8, 0), lt_p=(0, -0.45, 0), ut=(4, -4, 0), head=(6, 0, 0), R=(0.5, 0.3, -0.5, 0.9),
                 aim=(0.3, 0.6, -0.7), L=(-0.45, -0.2, -0.5, 0.75), feet=lunge("R", 1.2)), ease="inout", hold=0.35),
    ], notes="Hold version, Cleaver Rush: two cleavers snatched from his belt, a 20-stud dash, six chops right and left "
             "by turns, the sixth ripped up with both blades (launch 8, his combo starter)."),
    strike=strike("line", knock="back", power=9, at="Release", reach=40, width=4),
    release_strike=strike("cone", knock="none", power=3, at="Impact", reach=6, angle=70, last_knock="up",
                          last_launch=8),
    release_motion=dash("VFX_Dash", "Impact", 20),
    hold_fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.3, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Vines of Vesuvius
# Stage 1 (ends about 1.18 s): the vine whirled and cast, a crouch on the taut rope, the swing (feet first through
# anyone in the arc) to its top. Recast (0.6 s, someone within 12 studs below): Fall on the Camp - let go into a front
# flip and drop behind them with the falling sica strike. Without it he rides the swing on to the ledge.
C = Move(
    tap=Clip([
        # the vine whirled overhead in the left hand, twice round
        K(0.16, S(lt=(4, 12, 0), lt_p=(0, -0.4, 0), ut=(6, 10, 0), head=(8, 0, 0), L=(-0.35, 1, 0.15, 0.95),
                  R=(0.5, -0.5, 0.2, 0.8), aim=(0.4, -0.6, 0.6), feet=wide(0.85)), sfx=["spartacus/vine_whirl"],
          fx=[FX("slash", anchor="head", radius=7, arc=360, tilt=0, spin=1, width=0.8, dur=0.35, color="main",
                 particles=True)]),
        K(0.14, S(lt=(4, -6, 0), lt_p=(0, -0.4, 0), ut=(6, -8, 0), head=(8, 0, 0), L=(0.35, 1, -0.2, 0.95),
                  R=(0.5, -0.5, 0.2, 0.8), aim=(0.4, -0.6, 0.6), feet=wide(0.85)), ease="linear"),
        # cast: the vine lashes 40 studs out and snaps taut; he crouches on it, ready to be pulled
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(16, 0, 0), L=(-0.2, 0.6, -0.8, 1),
                 R=(0.55, -0.4, 0.3, 0.8), aim=(0.3, -0.3, 0.9), feet=lunge("L", 1.2)), snap=0.2, label="gather",
          hold=0.22, tremble=1.8, sfx=["spartacus/vine_snap"],
          fx=[FX("tether", anchor="hand_l", dist=40, width=1.2, dur=0.6, color="main"),
              FX("burst", anchor="hand_l", size=1.2, count=12, dur=0.5, color="main", motif="leaf")]),
        # yanked off his feet into the swing, legs driving forward - feet first through anyone in the arc
        K(0.2, S(lt=(22, 0, 0), lt_p=(0, 2.4, 0), ut=(10, 0, 0), head=(-10, 0, 0), L=(-0.1, 1, -0.4, 1),
                 R=(0.8, 0.1, 0.5, 0.9), aim=(0.6, 0.2, 0.8),
                 legs={"RightUpperLeg": (60, 0, 8), "RightLowerLeg": (-30, 0, 0), "LeftUpperLeg": (45, 0, -8),
                       "LeftLowerLeg": (-55, 0, 0)}, air=True),
          mark="VFX_Swing", label="release", hitstop=0.06, hit=True,
          fx=[FX("trail", anchor="root", dur=1.0, width=2.4, afterimages=4, color="main"),
              FX("burst", anchor="root", size=2.0, count=18, dur=0.9, color="main", motif="leaf")]),
        # the top of the swing: hanging there on the vine, looking down for them
        K(0.26, S(lt=(-10, 0, 0), lt_p=(0, 3.4, 0), ut=(-4, 0, 0), head=(-14, 0, 0), L=(0.0, 1, 0.2, 1),
                  R=(0.8, 0.2, 0.3, 0.9), aim=(0.6, 0.4, 0.6), feet=air(0.5, 0.8), air=True), ease="inout",
          mark="VFX_Top"),
        Cut("Fall on the Camp", window=0.6, strike=strike("circle", knock="none", power=10, radius=12),
            motion=leap("VFX_Drop", "Land", 12, 4),
            notes="0.6 s at the top of the swing, with an enemy within 12 studs below: he lets go into a front flip "
                  "and drops behind them with the falling sica strike (tier 3, 0.5 s stagger). Skip it and the "
                  "swing carries him on to the ledge, out of the fight."),
        # lets go: a front flip over the target, the sica coming up for the drop
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, 2.4, 0), R=(0.3, 1, 0.2, 0.95), aim=(0.1, 0.5, 1),
                 L=(-0.5, 0.5, -0.3, 0.8), feet=air(0.5, 0.8), air=True), flip=-360, mark="VFX_Drop",
          sfx=["spartacus/leaves"],
          fx=[FX("burst", anchor="root", size=2.2, count=16, dur=1.0, color="accent", motif="dust")]),
        # the falling sica strike behind them, to one knee
        K(0.13, planted(S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(14, 0, 0),
                          R=(0.1, -0.6, -0.8, 1), aim=(0, -0.9, -0.4), L=(-0.6, -0.4, 0.2, 0.8),
                          feet=wide(1.05, 0.25))),
          ease="in", hitstop=0.18, tier="Heavy", hit=True, payoff=True, mark=["Land", "Impact"],
          fx=[FX("ring", anchor="feet", radius=12, width=2.2, dur=0.6, color="main"),
              FX("cracks", anchor="front", dist=3, radius=12, dur=1.2, color="second"),
              FX("burst", anchor="front", dist=3, size=2.6, count=26, dur=0.8, color="main", motif="leaf"),
              FX("shake", intensity=0.6, dur=0.3)]),
        Tail("He rises to a low guard while leaves and ash come down."),
        K(0.3, planted(S(lt=(-10, -10, 0), lt_p=(0, -0.65, 0), ut=(-2, -6, 0), R=(0.45, -0.4, -0.75, 0.8),
                         aim=(0.1, 0.1, -1), L=(-0.15, 0.15, -0.85, 0.62), feet=wide(0.9, 0.1))), ease="inout",
          hold=0.5,
          fx=[FX("burst", anchor="root", size=3.6, count=26, dur=1.8, color="main", motif="leaf")]),
        K(0.38, planted(REST), ease="inout"),
    ], end_rest=False,
        notes="Vine whirled overhead and cast, a crouch on the taut rope, the swing to its top (stage 1); recast: Fall "
              "on the Camp, a front flip and the falling strike behind them; tail: a low guard in the leaves."),
    strike=strike("circle", knock="none", power=0, radius=6, at="VFX_Swing", damage=False),
    motion=leap("VFX_Swing", "VFX_Top", 40, 12),
    release_strike=strike("circle", knock="none", power=10, at="Impact", radius=12, stagger=0.5,
                          curtain=dict(duration=5.0, root=1.0)),
    release_motion=leap("VFX_Swing", "Land", 40, 2),
    release=None,  # set below (post-flip landing)
    hold_fx=[FX("tether", anchor="hand_l", dist=12, width=0.8, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="root", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="leaf")],
)

# =========================================================================================== V: The Fasces of Varinius
# Stage 1 (ends about 1.31 s): the ghost fasces seized and hauled back (0.6 s: the footprint shows), its axe smashed
# down on the 22-stud area, the starburst of twelve rods. Tail: the sica raised like a lictor's rod. Hold: Break It
# Over the Knee - the bundle snapped and the rods hurled at those who chained him.
V = Move(
    tap=Clip([
        # both hands reach up for the giant ghost fasces
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(14, 0, 0), R=(0.1, 1, 0.15, 1),
                  aim=(0, 1, 0.2), L=(-0.1, 1, 0.15, 1), feet=tiptoe(0.6)), ease="inout",
          sfx=["spartacus/fasces_rise"],
          fx=[FX("charge", anchor="hands", size=3.0, dur=0.7, color="main"),
              FX("hero", shape="blade", species="axe", anchor="front", dist=11, size=36, strike=0.64, dur=3.0,
                 color="main", color2="second")]),
        # seized and hauled back over the head (the 0.6 s windup shows the footprint)
        K(0.2, S(lt=(18, 0, 0), lt_p=(0, -0.5, 0), ut=(18, 0, 0), head=(6, 0, 0), R=(0.15, 0.85, 0.55, 0.95),
                 aim=(0, 0.3, 1), L=(-0.15, 0.85, 0.55, 0.95), feet=lunge("L", 1.3)), label="gather", hold=0.3,
          tremble=2.4,
          fx=[FX("zone", anchor="front", dist=11, radius=22, dur=0.8, color="dark", runes=True)]),
        # THE AXE COMES DOWN on the 22-stud area
        K(0.14, S(lt=(-38, 0, 0), lt_p=(0, -1.2, 0), ut=(-18, 0, 0), head=(16, 0, 0), R=(0.1, -0.6, -0.8, 1),
                  aim=(0, -0.8, -0.6), L=(-0.1, -0.6, -0.8, 1), feet=lunge("L", 1.8)),
          ease="in", hitstop=0.22, tier="Heavy", hit=True, mark="Impact", label="release",
          sfx=["spartacus/axe_fall"],
          fx=[FX("ring", anchor="front", dist=11, radius=22, width=4.0, count=2, dur=0.7, color="main"),
              FX("cracks", anchor="front", dist=11, radius=22, dur=1.6, color="second"),
              FX("debris", anchor="front", dist=11, count=20, size=2.0, dur=1.4),
              FX("flash", intensity=0.4, dur=0.15, color="core"),
              FX("shake", intensity=0.9, dur=0.4)]),
        # the binding bursts: he leaps into a star as twelve rods fly out to 45 studs
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, 2.0, 0), ut=(12, 0, 0), head=(-8, 0, 0), R=(0.85, 0.6, -0.1, 1),
                  aim=(0.8, 0.6, 0), L=(-0.85, 0.6, -0.1, 1), feet=air(0.7, 0.2), legs=STAR_AIR, air=True),
          snap=0.15, hitstop=0.12, hit=True, sfx=["spartacus/rods_burst"],
          fx=[FX("spikes", anchor="root", pattern="ring", length=45, count=12, height=8, dur=1.2, color="main"),
              FX("burst", anchor="root", size=6.0, count=48, dur=0.9, color="accent", motif="spark"),
              FX("ring", anchor="feet", radius=45, width=3.0, dur=0.9, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.9, 0), ut=(-4, 0, 0), R=(0.8, -0.3, -0.3, 0.9), aim=(0.7, -0.4, -0.5),
                 L=(-0.8, -0.3, -0.3, 0.9), feet=wide(1.1, 0.2)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=10, width=1.6, dur=0.5, color="dark")]),
        Tail("The sica held upright before his face like a lictor's rod, left fist on his chest."),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(0.15, 0.1, -0.6, 0.55),
                 aim=(0, 1, -0.1), L=(0.25, -0.05, -0.45, 0.42), feet=stand(0.75)), ease="inout", hold=0.65,
          fx=[FX("burst", anchor="root", size=4.0, count=24, dur=1.8, color="second", motif="spark")]),
    ], notes="Seizes the ghost fasces overhead, smashes its axe down, leaps into a starburst as the rods fly (stage 1); "
             "tail: the sica raised like a lictor's rod."),
    release=Clip([
        # Break It Over the Knee: the bundle brought down across his raised right knee - SNAP
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.35, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.35, -0.2, -0.5, 0.9),
                  aim=(-0.2, 0.1, -1), L=(-0.35, -0.2, -0.5, 0.9), feet=one_leg("L", 1.0),
                  legs=knee_lift("R", 95, -90)),
          snap=0.2, hitstop=0.12, mark="VFX_Snap", sfx=["spartacus/rods_burst"],
          fx=[FX("burst", anchor="hands", size=3.4, count=36, dur=0.7, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # both arms flung out wide: the rods hunt the ones who chained him
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, -0.45, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(1, 0.3, -0.3, 1),
                  aim=(1, 0.2, -0.2), L=(-1, 0.3, -0.3, 1), feet=wide(1.1)),
          snap=0.2, hitstop=0.22, tier="Heavy", hit=True, payoff=True, mark="Release",
          fx=[FX("projectile", anchor="hand_r", size=2.4, range=45, speed=120, trail=True, impact=True,
                 color="main"),
              FX("projectile", anchor="hand_l", size=2.4, range=45, speed=120, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="root", size=5.0, count=44, dur=0.9, color="accent", motif="spark"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.7, -0.2, -0.4, 0.9),
                 aim=(0.6, 0.3, -0.7), L=(-0.7, -0.2, -0.4, 0.9), feet=wide(1.05)), ease="inout", hold=0.6),
    ], notes="Hold version, Break It Over the Knee: the fasces brought down across his raised knee and snapped, both arms "
             "flung wide as the twelve rods hunt up to 4 enemies who stunned, rooted or grabbed him."),
    strike=strike("circle", knock="up", power=12, radius=22, centre=11),
    release_strike=strike("point", knock="none", power=15, at="Release", radius=45, targets=4, rods_each=3,
                          stagger=0.2, only="who stunned, rooted or grabbed him in the last 8 s"),
    hold_fx=[FX("zone", anchor="front", dist=11, radius=22, dur=0.4, loop=True, color="dark"),
             FX("charge", anchor="hands", size=2.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: The Charge at the Silarus
# Stage 1 (ends at the final blow): waves away the horse, the fist into the earth (the chains rise for 1.2 s), the
# eruption, the charge carving three cuts, the leap, the two-handed blow. Tail: kneel, rise with a fist up.
F = Move(
    tap=Clip([
        # he waves the horse away with a flat left hand, sica low
        K(0.35, S(lt=(-2, -25, 0), lt_p=(0, -0.2, 0), ut=(0, -20, 0), head=(0, -30, 0), L=(0.95, 0.3, -0.2, 0.95),
                  R=(0.35, -0.85, 0.1, 0.85), aim=(0.3, -0.9, 0.2), feet=stand(0.7)), ease="inout", hold=0.25,
          fx=[FX("darken", intensity=0.5, dur=7.0),
              FX("burst", anchor="hand_l", size=1.4, count=10, dur=0.6, color="second", motif="spark")]),
        # down to one knee, the left fist driven into the earth: every shackle on the field begins to rise (1.2 s)
        K(0.28, S(lt=(-24, 0, 0), lt_p=(0, -1.3, 0), ut=(-12, 0, 0), head=(12, 0, 0), L=(-0.2, -0.9, -0.4, 1),
                  R=(0.7, -0.3, 0.4, 0.85), aim=(0.6, 0.3, 0.7), feet=kneel("R")),
          ease="in", hitstop=0.12, hold=0.9, tremble=2.0, mark="SuperArmorStart", sfx=["spartacus/chains_rise"],
          fx=[FX("field", anchor="feet", radius=60, dur=3.0, color="dark"),
              FX("cracks", anchor="feet", radius=60, dur=2.4, color="main"),
              FX("lift", anchor="feet", radius=60, count=34, dur=1.2, color="second"),
              FX("ring", anchor="feet", radius=60, width=2.0, dur=1.2, color="main"),
              FX("shake", intensity=0.4, dur=0.8)]),
        # he springs up and the chains ERUPT in the 60-stud circle
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, 0.6, 0), ut=(16, 0, 0), head=(-12, 0, 0), R=(0.6, 1, -0.1, 1),
                  aim=(0.4, 1, 0), L=(-0.6, 1, -0.1, 1), feet=tiptoe(0.7), air=True),
          snap=0.2, hitstop=0.2, tier="Heavy", hit=True, sfx=["spartacus/chain_snap"],
          fx=[FX("spikes", anchor="root", pattern="ring", length=60, count=10, height=12, dur=1.2, color="main"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.0, color="second", motif="spark"),
              FX("ring", anchor="feet", radius=60, width=6.0, count=3, dur=1.0, color="main"),
              FX("flash", intensity=0.5, dur=0.2, color="core"),
              FX("shake", intensity=0.9, dur=0.5)]),
        # the charge: flat-out lean, a streak of iron and sunrise light
        K(0.18, S(lt=(-34, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.5, -0.3, 0.6, 0.9),
                  aim=(0.3, 0, 1), L=(-0.4, -0.2, -0.7, 0.8), feet=lunge("L", 1.6)), mark="VFX_Dash",
          fx=[FX("trail", anchor="root", dur=2.0, width=5.0, afterimages=7, color="main")]),
        # three carving cuts down the path: sica forehand, chain backhand, a spinning cut
        K(0.14, S(lt=(-30, 30, 0), lt_p=(0, -0.6, 0), ut=(-8, 25, 0), R=(-0.8, -0.1, -0.5, 1), aim=(-0.8, 0, -0.4),
                  L=(-0.5, -0.5, 0.5, 0.8), feet=lunge("R", 1.5)), snap=0.15, hitstop=0.07, hit=True,
          fx=[FX("slash", anchor="root", radius=10, arc=200, tilt=10, spin=1, width=2.0, dur=0.25, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.6, count=14, dur=0.5, color="second", motif="spark")]),
        K(0.14, S(lt=(-30, -30, 0), lt_p=(0, -0.6, 0), ut=(-8, -25, 0), L=(0.8, 0.0, -0.5, 1),
                  R=(0.3, -0.6, -0.4, 0.8), aim=(0.2, -0.2, -1), feet=lunge("R", 1.5)), snap=0.15, hitstop=0.07,
          hit=True, sfx=["spartacus/chain_yank"],
          fx=[FX("slash", anchor="root", radius=10, arc=200, tilt=-10, spin=-1, width=2.0, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.6, count=14, dur=0.5, color="second", motif="spark")]),
        K(0.26, S(lt=(-26, 0, 0), lt_p=(0, -0.7, 0), R=(1, 0, -0.2, 1), aim=(1, 0, -0.3), L=(-1, 0, -0.2, 1),
                  feet=wide(1.0)), spin=-360, hit=(-0.2, 0.02),
          fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=4, spin=-1, width=2.4, dur=0.35, color="main",
                 particles=True, delay=-0.2),
              FX("cyclone", anchor="root", radius=8, height=10, dur=0.7, color="second", delay=-0.2)]),
        # the leap at the marked enemy, chain and sica together overhead
        K(0.3, S(lt=(16, 0, 0), lt_p=(0, 3.6, 0), ut=(14, 0, 0), head=(-12, 0, 0), R=(0.15, 1, 0.35, 1),
                 aim=(0, 0.5, 1), L=(-0.15, 1, 0.35, 1), feet=air(0.5, 1.0), air=True),
          mark="VFX_Leap", hold=0.4, tremble=1.6,
          fx=[FX("hero", shape="chains", anchor="front", dist=6, size=44, strike=0.55, dur=3.0, color="main",
                 color2="second"),
              FX("rays", anchor="feet", radius=30, count=8, height=160, dur=2.0, color="accent"),
              FX("flash", intensity=0.35, dur=0.2, color="accent")]),
        # THE TWO-HANDED CHAIN-AND-SICA BLOW
        K(0.15, S(lt=(-42, 0, 0), lt_p=(0, -1.4, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.08, -0.7, -0.75, 1),
                  aim=(0, -0.9, -0.4), L=(-0.08, -0.7, -0.75, 1), feet=lunge("L", 1.7)),
          ease="in", hitstop=0.32, tier="Ultimate", hit=True, payoff=True,
          mark=["Impact", "VFX_Final", "SuperArmorEnd@+0.3"], sfx=["spartacus/unchained"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="front", dist=4, radius=20, width=4.0, count=4, dur=0.9, color="main"),
              FX("pillar", anchor="front", dist=4, radius=8, height=140, dur=0.9, color="second"),
              FX("cracks", anchor="front", dist=4, radius=20, dur=2.4, color="main"),
              FX("debris", anchor="front", dist=4, count=24, size=2.2, dur=1.6),
              FX("burst", anchor="front", dist=4, size=8.0, count=50, dur=1.0, color="core", motif="spark"),
              FX("zone", anchor="front", dist=4, radius=20, dur=2.2, dome=True, color="second"),
              FX("shake", intensity=1.2, dur=0.9)]),
        Tail("Down on one knee in the blow, breathing; then he rises, left fist in the air, broken chains falling."),
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -1.3, 0), ut=(-8, 0, 0), head=(-6, 0, 0), R=(0.3, -0.7, -0.6, 0.9),
                 aim=(0.1, -0.7, -0.7), L=(-0.3, -0.4, -0.5, 0.6), feet=kneel("R")), ease="inout", hold=0.6,
          tremble=0.8),
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(8, 0, 0), L=(-0.25, 1, -0.1, 1),
                 R=(0.45, -0.75, -0.25, 0.9), aim=(0.4, -0.5, -0.75), feet=stand(0.7)), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="spark")]),
    ], notes="Waves off the horse, fist into the earth, chains erupt, a charge with three cuts, a leaping blow (stage "
             "1); tail: kneels, rises with a fist up."),
    strike=strike("line", knock="down", power=14, reach=70, width=10),
    motion=dash("VFX_Dash", "VFX_Final", 70),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # kneeling, wrists shackled together before him, head bowed
    K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -1.3, 0), ut=(-8, 0, 0), head=(-20, 0, 0), R=(0.1, -0.6, -0.55, 0.55),
             aim=(0.35, -0.5, -0.8), L=(-0.1, -0.6, -0.55, 0.55), feet=kneel("L")), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.45, dur=7.5), FX("aura", anchor="root", size=1.4, dur=1.6, color="dark")]),
    # he strains: the chain creaks, sparks gather at the cuffs
    K(0.6, S(lt=(4, 0, 0), lt_p=(0, -1.1, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.28, -0.25, -0.6, 0.6),
             aim=(0.2, 0.2, -1), L=(-0.28, -0.25, -0.6, 0.6), feet=kneel("L")), ease="inout", hold=0.6, tremble=2.6,
      sfx=["spartacus/chain_strain"],
      fx=[FX("charge", anchor="hands", size=4.0, dur=1.2, color="main"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="second")]),
    # up to his feet, still straining, the chain bowing outward
    K(0.5, S(lt=(6, 0, 0), lt_p=(0, -0.5, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.55, -0.05, -0.55, 0.7),
             aim=(0.3, 0.4, -0.9), L=(-0.55, -0.05, -0.55, 0.7), feet=wide(1.05)), ease="inout", hold=0.4,
      tremble=3.0,
      fx=[FX("tether", anchor="hands", dist=3, width=0.8, dur=0.9, color="main"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.0, color="accent")]),
    # THE CHAINS BURST: arms flung up and apart, the manacles fuse into molten gauntlets
    K(0.1, S(lt=(12, 0, 0), lt_p=(0, -0.35, 0), ut=(18, 0, 0), head=(16, 0, 0), R=(0.7, 0.75, -0.1, 1),
             aim=(0.5, 1, 0), L=(-0.7, 0.75, -0.1, 1), feet=wide(1.15)),
      snap=0.25, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=["spartacus/break_free", "spartacus/unchained"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=6.0, count=55, dur=1.0, color="second", motif="spark"),
          FX("hero", shape="army", species="army", anchor="feet", dist=-12, size=60, strike=0.1, dur=4.5,
             color="main", color2="second"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=1.1, dur=0.7)]),
    # the anvil: gauntlets wide, then hammered together before his chest, twice
    K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.95, 0.1, -0.3, 0.95), aim=(1, 0.2, 0),
              L=(-0.95, 0.1, -0.3, 0.95), feet=wide(1.05)),
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    K(0.08, S(lt=(-12, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), R=(-0.05, 0.0, -1, 0.62), aim=(0, 1, -0.2),
              L=(0.05, 0.0, -1, 0.62), feet=wide(1.1)), snap=0.2, hitstop=0.1, sfx=["spartacus/anvil"],
      fx=[FX("burst", anchor="hands", size=2.6, count=30, dur=0.7, color="second", motif="spark"),
          FX("ring", anchor="hands", radius=10, width=1.0, dur=0.5, air=True, color="main"),
          FX("shake", intensity=0.4, dur=0.2)]),
    K(0.15, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.95, 0.25, -0.2, 0.95), aim=(1, 0.3, 0),
              L=(-0.95, 0.25, -0.2, 0.95), feet=wide(1.05))),
    K(0.08, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), R=(-0.05, 0.1, -1, 0.62), aim=(0, 1, -0.2),
              L=(0.05, 0.1, -1, 0.62), feet=wide(1.1)), snap=0.25, hitstop=0.12, sfx=["spartacus/anvil"],
      fx=[FX("burst", anchor="hands", size=3.4, count=40, dur=0.9, color="core", motif="spark"),
          FX("ring", anchor="feet", radius=18, width=1.8, dur=0.6, color="second"),
          FX("shake", intensity=0.5, dur=0.25)]),
    # a gauntlet raised over his army, the other fist low and clenched
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(10, 0, 0), L=(-0.2, 1, -0.15, 1),
             R=(0.45, -0.7, -0.1, 0.8), aim=(0.3, -0.9, -0.2), feet=wide(0.9)), ease="inout", hold=0.8, tremble=0.8,
      fx=[FX("burst", anchor="hand_l", size=2.0, count=20, dur=1.6, color="second", motif="spark")]),
    # landing ready in the thracian guard
    K(0.6, GUARD, ease="inout", hold=0.5),
], notes="Kneeling in shackles, strains them apart, stands, they burst into molten gauntlets, the anvil, a raised fist.")

C.release = release_planted(C.tap)       # the auto hold version would close on a tucked REST after the flip

# =========================================================================================== extras
# Unbroken: bursting out of a stun, root or grab (Break Free; +20 Defiance) - down on a knee with his wrists pinned,
# then up through it, arms flung apart, the links bursting
BREAK_FREE = Extra("BreakFree", Clip([
    K(0.06, S(lt=(-16, 0, 0), lt_p=(0, -1.15, 0), ut=(-10, 0, 0), head=(-18, 0, 0), R=(0.1, -0.5, -0.5, 0.55),
              aim=(0.3, -0.4, -0.85), L=(-0.1, -0.5, -0.5, 0.55), feet=kneel("L")), hold=0.14, tremble=2.8,
      sfx=["spartacus/chain_strain"],
      fx=[FX("charge", anchor="hands", size=2.0, dur=0.25, color="main")]),
    K(0.1, S(lt=(14, 0, 0), lt_p=(0, -0.4, 0), ut=(18, 0, 0), head=(18, 0, 0), R=(0.85, 0.7, 0.1, 1),
             aim=(0.6, 0.8, 0.1), L=(-0.85, 0.7, 0.1, 1), feet=wide(1.1)),
      snap=0.22, hitstop=0.1, mark="VFX_BreakFree", sfx=["spartacus/break_free"],
      fx=[FX("burst", anchor="root", size=3.4, count=36, dur=0.7, color="second", motif="spark"),
          FX("ring", anchor="feet", radius=6, width=1.6, dur=0.5, color="main"),
          FX("flash", intensity=0.25, dur=0.1, color="core"),
          FX("shake", intensity=0.35, dur=0.2)]),
    K(0.28, GUARD, ease="inout", hold=0.12),
], notes="Break Free (Unbroken): down on a knee, wrists pinned, straining - then up through it, arms flung apart, the "
         "links bursting in orange sparks, into his guard."), role="outcome")

# Passive, Every Chain Is Mine: an ally within 25 studs is stunned, rooted or grabbed - he turns his head to them and
# wrenches the chain on his own wrist toward them; a link snaps
CHAINS_TAKEN = Extra("ChainsTaken", Clip([
    K(0.1, S(lt=(-6, 28, 0), lt_p=(0, -0.45, 0), ut=(0, 18, 0), head=(0, -24, 0), L=(0.3, -0.3, -0.6, 0.6),
             R=(0.45, -0.4, -0.6, 0.8), aim=(0.1, 0.1, -1), feet=stand(0.8)), ease="out"),
    K(0.08, S(lt=(-4, -18, 0), lt_p=(0, -0.5, 0), ut=(2, -16, 0), head=(0, 30, 0), L=(-1, 0.15, -0.15, 1),
              R=(0.45, -0.45, -0.5, 0.8), aim=(0.1, 0.0, -1), feet=stand(0.85)),
      snap=0.15, hitstop=0.06, mark="VFX_Link", sfx=["spartacus/chain_snap"],
      fx=[FX("tether", anchor="hand_l", dist=10, width=0.6, dur=0.35, color="main"),
          FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.5, color="second", motif="spark")]),
    K(0.26, S(lt=(-6, -8, 0), lt_p=(0, -0.45, 0), ut=(0, -6, 0), head=(0, 10, 0), L=(-0.35, -0.3, -0.5, 0.7),
              R=(0.45, -0.4, -0.6, 0.8), aim=(0.1, 0.1, -1), feet=stand(0.8)), ease="inout", hold=0.1),
], notes="Passive, Every Chain Is Mine: an ally near him is chained; he wrenches the chain on his own wrist toward "
         "them and a link snaps (their control is shortened, his Defiance rises)."), role="passive")

# Unchained ready (100 Defiance): upper-body carry over his locomotion - the loose end of the broken chain swinging
# from his left fist, the sica cocked, sparks dripping from the links
_UNCH = S(lt=(-4, -10, 0), lt_p=(0, -0.35, 0), ut=(2, -6, 0), head=(4, 4, 0), R=(0.5, -0.35, -0.5, 0.8),
          aim=(0.2, 0.35, -0.9), L=(-0.45, -0.1, -0.4, 0.7), feet=stand(0.75))
UNCHAINED = Extra("Unchained", Clip([
    K(0, _UNCH, fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.7, color="second", motif="spark")]),
    K(0.35, tweak(_UNCH, L=(-0.65, -0.3, -0.05, 0.85), ut=(2, -2, 0)), ease="inout"),
    K(0.35, tweak(_UNCH, L=(-0.3, 0.05, -0.65, 0.75), ut=(2, -10, 0)), ease="inout"),
], loop=True, mask="upper", notes="Unchained ready (upper body loop): the broken chain's loose end swinging from his "
                                    "left fist, the sica cocked, sparks dripping off the links."), role="overlay")

KIT = Kit("Spartacus", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[BREAK_FREE, CHAINS_TAKEN, UNCHAINED])
