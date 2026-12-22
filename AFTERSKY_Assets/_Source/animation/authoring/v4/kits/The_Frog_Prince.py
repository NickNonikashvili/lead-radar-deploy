"""The Frog Prince (Fable, Form: a slippery little frog who breaks the curse into a dashing prince; bare-handed, the
Prince's rapier is mimed with the right hand).

v5: The Curse Breaks - the Frog's moves are cut so each splash, bounce and slurp is a choice, and the Prince versions
of Z, X and C are variants (selector "form"); his rapier M1s are form extras.
  M1   Frog slaps: a squat-hop right slap, a sideways hop with a left backhand slap, a leaping two-palm slap down
       into a splash, and the finisher: a 10-stud tongue flick from a crouch that tugs the target in. Prince: Rapier1-4
       (form extras): a quick extension, a moulinet cut, a spinning full-circle cut, and a balestra
       hop into a full lunge that pushes 8 studs.
  Z    Plitsch, Platsch Up the Marble Stairs: a bottom-wiggling crouch and the first frog hop into a lily-pad splash
       | recast "Platsch": a star-splayed second hop | recast "Plitsch, Platsch!": the third hop with a forward
       somersault and a great splash | tail: the proud upright frog sit. Variant Prince: three gliding fencing lunges
       | tail: a rapier salute.
  X    Her Favorite Plaything: dribbles the golden ball, a two-handed underhand toss, his head follows every 'tink'
       | recast "Catch!": a leaping overhead catch (the curse breaks, Henry's bands snap) | tail: hugs the ball tight.
       Variant Prince: drops the ball onto his foot and volleys it, catches the rebound | tail: spins it on a finger.
  C    Wait! Take Me With You!: cheeks puff, the tongue zips 25 studs, he is yanked through the air in a dive, plops
       onto the target's head like a soggy crown, two slurping bobs | recast "Last Slurp": two more bobs and a big
       final slurp, then a backflip off their head | tail: licks his lips. Variant Prince: "Henry!", a sweep of the
       hand and Faithful Henry steps in | tail: en garde behind him.
  V    So Deep No One Could See the Bottom: kneeling, his finger draws the stone circle, he drops the ball in and
       peers over the edge as the well opens | recast "Whoosh!": cups an ear for the splash and the fountain blows
       everyone skyward (and him backwards) | tail: catches the ball as it rains down and holds it up.
  F    Henry, the Carriage Is Breaking!: a puffed frog croak, the white-horse carriage sweeps up, he hops onto its
       step and unfurls to full height as the Prince, a rapier salute, then Henry's three bands crack with a fencing
       lunge, a spinning thrust and a leaping plant (super armour throughout) | tail: a courtly bow.
  Awaken  Home in the Carriage of Eight White Horses: seated swaying in the carriage, he stands and waves, leaps
       into a somersault as the white horse charges (the change), a courtly bow, one playful frog hop, en garde.
  Extras  Rapier1-4 (form: the Prince's M1 chain), CurseBreaks (outcome: knocked into a wall or the ball caught, he
       unfurls into the Prince as the bands snap), CurseReturns (outcome: the 14 s run out and he puffs back into a
       frog).
"""
from powers_v4_lib import *  # noqa: F401,F403
from powers_v4_lib import _auto_release

SND = "the_frog_prince/"


def snd(name, delay=0.0):
    return SFX(SND + name, delay=delay) if delay else SND + name


# ---- flip workaround: after a flip=+-360 beat the library keeps the 360 pitch offset, so every later pose (and the
# auto closing REST) is solved as airborne with tucked legs and no floor pass. planted() bakes the grounded leg IK and
# root height into the spec; clips with a flip end on planted(REST) themselves (end_rest=False).
_CTX = Ctx("Fable", "none")
_LEGJ = ("RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot")


def planted(spec):
    P, _ = solve(spec, _CTX)
    out = dict(spec, legs={j: tuple(P[j]["r"]) for j in _LEGJ})
    out["lt_p"] = tuple(P["LowerTorso"].get("p", (0, 0, 0)))
    return out


def _release_planted(tap):
    rl = _auto_release(tap)
    rl.end_rest = False
    return rl


END = planted(REST)

# frog legs for the air: splayed tuck on the way down, kicked out behind on the push-off, squatting on a head
FROG_TUCK = {"RightUpperLeg": (80, 0, 36), "RightLowerLeg": (-115, 0, 0), "RightFoot": (-15, 0, 0),
             "LeftUpperLeg": (80, 0, -36), "LeftLowerLeg": (-115, 0, 0), "LeftFoot": (-15, 0, 0)}
FROG_KICK = {"RightUpperLeg": (-22, 0, 24), "RightLowerLeg": (-12, 0, 0), "RightFoot": (30, 0, 0),
             "LeftUpperLeg": (-22, 0, -24), "LeftLowerLeg": (-12, 0, 0), "LeftFoot": (30, 0, 0)}
FROG_SIT = {"RightUpperLeg": (100, 0, 40), "RightLowerLeg": (-135, 0, 0), "RightFoot": (-10, 0, 0),
            "LeftUpperLeg": (100, 0, -40), "LeftLowerLeg": (-135, 0, 0), "LeftFoot": (-10, 0, 0)}

# the frog crouch: knees wide, chest down, both hands planted on the ground between the feet, chin up
FROG = S(lt=(-28, 0, 0), lt_p=(0, -1.1, 0), ut=(-12, 0, 0), head=(30, 0, 0), R=(0.3, -0.8, -0.5, 0.95),
         rw=(0, 0, 0), L=(-0.3, -0.8, -0.5, 0.95), lw=(0, 0, 0), feet=squat(1.2))
# the Prince's en garde: right foot forward, sword hand out, back hand raised behind the head
GARDE = S(lt=(-4, 30, 0), lt_p=(0, -0.55, 0), ut=(0, 28, 0), head=(0, -50, 0), R=(0.15, 0.1, -0.95, 0.9),
          rw=(0, 0, 0), L=(-0.6, 0.55, 0.35, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.1))


# =========================================================================================== M1: frog slaps
M1 = [
    # 1. squat-hop right slap: cocks the webbed hand high, hops in and slaps it down
    Clip([
        K(0.12, tweak(FROG, R=(0.55, 0.5, 0.2, 0.8), lt=(-20, -10, 0), ut=(-6, -14, 0))),
        K(0.1, S(lt=(-14, -6, 0), lt_p=(0, 0.8, -0.4), ut=(-4, -8, 0), head=(16, 0, 0), R=(0.45, 0.75, -0.25, 0.85),
                 rw=(0, 0, 0), L=(-0.4, -0.4, -0.6, 0.9), lw=(0, 0, 0), feet=air(0.8, 0.7), legs=FROG_TUCK, air=True),
          ease="inout"),
        K(0.08, tweak(FROG, R=(0.15, -0.6, -0.8, 1), rw=(-60, 0, 0), lt=(-34, 8, 0), ut=(-14, 10, 0)),
          ease="in", snap=0.18, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("slap")],
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=-70, spin=1, width=1.2, dur=0.22, color="second"),
              FX("burst", anchor="front", dist=4, size=1.4, count=14, dur=0.45, color="second", motif="leaf"),
              FX("ring", anchor="front", dist=4, radius=6, dur=0.35, width=0.9, color="main")]),
        K(0.16, tweak(FROG, R=(0.15, -0.65, -0.75, 1), rw=(-60, 0, 0), lt=(-30, 6, 0), ut=(-12, 8, 0)), hold=0.08),
    ], notes="Frog squat-hop: the right hand cocked high, hops in and slaps it down into the ground."),
    # 2. sideways hop with a left backhand slap
    Clip([
        K(0.12, tweak(FROG, ut=(-8, -30, 0), L=(0.55, -0.15, -0.55, 0.75), R=(0.4, -0.75, -0.4, 0.95))),
        K(0.1, S(lt=(-14, 10, -14), lt_p=(-0.3, 0.75, 0), ut=(-4, 26, 0), head=(14, -10, 0), R=(0.6, -0.3, -0.4, 0.9),
                 rw=(0, 0, 0), L=(-0.95, 0.1, -0.3, 1), lw=(0, 0, 70), feet=air(0.9, 0.6), legs=FROG_TUCK, air=True),
          ease="inout", snap=0.14, hitstop=0.06, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("slap")],
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=10, spin=1, width=1.2, dur=0.22, color="second"),
              FX("burst", anchor="hand_l", size=1.2, count=12, dur=0.4, color="main", motif="drop")]),
        K(0.14, tweak(FROG, lt=(-24, 14, 0), ut=(-8, 18, 0), L=(-0.85, -0.2, -0.4, 0.95), R=(0.35, -0.8, -0.45, 0.95)),
          ease="in", hold=0.1, fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=0.9, color="second")]),
    ], notes="Sideways frog hop with a left backhand slap, landing back in the crouch."),
    # 3. leaping two-palm slap down into a splash
    Clip([
        K(0.12, tweak(FROG, R=(0.6, -0.7, 0.2, 0.9), L=(-0.6, -0.7, 0.2, 0.9), lt_p=(0, -1.2, 0))),
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, 1.5, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.4, 0.8, -0.2, 0.85),
                  rw=(0, 0, 0), L=(-0.4, 0.8, -0.2, 0.85), lw=(0, 0, 0), feet=air(0.8, 0.7), legs=FROG_TUCK,
                  air=True), ease="inout"),
        K(0.09, tweak(FROG, R=(0.25, -0.8, -0.55, 1), rw=(-60, 0, 0), L=(-0.25, -0.8, -0.55, 1), lw=(-60, 0, 0),
                      lt=(-34, 0, 0), lt_p=(0, -1.2, 0)),
          ease="in", snap=0.2, hitstop=0.08, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("plitsch")],
          fx=[FX("ring", anchor="front", dist=3, radius=8, dur=0.45, width=1.4, color="second"),
              FX("burst", anchor="front", dist=3, size=2.0, count=22, dur=0.6, color="main", motif="drop"),
              FX("shake", intensity=0.3, dur=0.15)]),
        K(0.16, tweak(FROG, R=(0.25, -0.8, -0.55, 1), rw=(-60, 0, 0), L=(-0.25, -0.8, -0.55, 1), lw=(-60, 0, 0),
                      lt=(-30, 0, 0), lt_p=(0, -1.15, 0)), hold=0.1),
    ], notes="Leaps up with both palms overhead and slaps them down into the ground in a splash."),
    # 4. finisher: the tongue flick, 10 studs out and a tug back in
    Clip([
        K(0.13, tweak(FROG, lt=(-16, 0, 0), ut=(-4, 0, 0), head=(4, 0, 0), lt_p=(0, -1.0, 0.25)), hold=0.04,
          tremble=1.0, fx=[FX("charge", anchor="head", size=1.6, dur=0.2, color="second")]),
        K(0.07, tweak(FROG, lt=(-40, 0, 0), ut=(-16, 0, 0), head=(44, 0, 0), lt_p=(0, -1.15, -0.3)),
          snap=0.2, hitstop=0.08, hit=True, mark=["ComboWindow@+0.1"], sfx=[snd("thwip")],
          fx=[FX("tether", anchor="head", dist=10, width=0.8, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=10, size=1.4, count=12, dur=0.45, color="accent", motif="spark")]),
        K(0.12, tweak(FROG, lt=(-12, 0, 0), ut=(-2, 0, 0), head=(10, 0, 0), lt_p=(0, -1.0, 0.35)), ease="inout",
          fx=[FX("ring", anchor="front", dist=4, radius=6, dur=0.35, width=0.9, color="second")]),
        K(0.14, tweak(FROG, lt=(-20, 0, 0), head=(26, 0, 6)), hold=0.1),
    ], notes="Cheeks puffed, the tongue flicks out 10 studs and tugs the target in; a pleased head tilt."),
]


# the Prince's rapier lunge (right foot forward, blade arm straight out, back hand flung behind)
def thrust(reach=1.75, dip=-0.85, R=(0.05, 0.05, -1, 1)):
    return S(lt=(-14, 34, 0), lt_p=(0, dip, 0), ut=(-4, 30, 0), head=(6, -56, 0), R=R, rw=(0, 0, 0),
             L=(-0.7, -0.25, 0.65, 1), lw=(0, 0, 0), feet=lunge("R", reach))


# rapier salute: hilt to the chin, then the blade swept down and out
SALUTE_UP = S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 10, 0), head=(-6, -10, 0), R=(-0.1, 0.55, -0.7, 0.45),
              rw=(0, 0, 0), L=(-0.55, -0.45, 0.45, 0.8), lw=(0, 0, 0), feet=stand(0.6))
SALUTE_DOWN = S(lt=(0, 16, 0), lt_p=(0, -0.4, 0), ut=(2, 16, 0), head=(0, -16, 0), R=(0.7, -0.55, -0.4, 1),
                rw=(0, 0, 0), L=(-0.55, -0.45, 0.45, 0.8), lw=(0, 0, 0), feet=stand(0.6))

# =========================================================================================== Z: Plitsch, Platsch Up the Stairs
# Stage 1: the wiggling crouch and the first hop. Recasts: the star-splayed second hop, then the somersault third
# hop and the great splash (the flip lives in the last stage, so no ready pose is held after it). Tail: proud sit.
_HOP_UP = dict(lt=(-34, 0, 0), ut=(-8, 0, 0), head=(26, 0, 0), R=(0.35, -0.55, 0.7, 0.9), rw=(0, 0, 0),
               L=(-0.35, -0.55, 0.7, 0.9), lw=(0, 0, 0), feet=air(0.8, 0.4), legs=FROG_KICK, air=True)
_HOP_DOWN = dict(lt=(-14, 0, 0), ut=(-4, 0, 0), head=(16, 0, 0), R=(0.35, -0.6, -0.65, 0.9), rw=(0, 0, 0),
                 L=(-0.35, -0.6, -0.65, 0.9), lw=(0, 0, 0), feet=air(0.8, 0.7), legs=FROG_TUCK, air=True)
_SPLASH = [FX("ring", anchor="feet", radius=8, dur=0.45, width=1.4, color="second"),
           FX("burst", anchor="feet", size=2.2, count=22, dur=0.7, color="second", motif="leaf"),
           FX("zone", anchor="feet", radius=10, dur=1.6, color="second")]
_STAR_TOP = S(lt=(-14, 0, 0), lt_p=(0, 3.0, 0), ut=(0, 0, 0), head=(10, 0, 0), R=(0.85, 0.3, -0.25, 0.92),
              rw=(0, 0, 0), L=(-0.85, 0.3, -0.25, 0.92), lw=(0, 0, 0), feet=air(0.9, 0.5), legs=STAR_AIR, air=True)
Z_TAP = Clip([
        # a low crouch, bottom wiggling, eyeing the stairs
        K(0.2, tweak(FROG, lt=(-32, 10, 0), lt_p=(0, -1.25, 0)), ease="inout", label="gather", hold=0.06,
          tremble=1.0, fx=[FX("charge", anchor="feet", size=2.4, dur=0.5, color="second")]),
        K(0.1, tweak(FROG, lt=(-32, -10, 0), lt_p=(0, -1.25, 0)), ease="inout"),
        # hop one: PLITSCH
        K(0.16, S(lt_p=(0, 2.2, 0), **_HOP_UP), ease="inout", label="release", mark="VFX_Hop1",
          fx=[FX("trail", anchor="root", dur=0.5, width=2.4, afterimages=3, color="second"),
              FX("burst", anchor="feet", size=1.6, count=14, dur=0.6, color="main", motif="drop")]),
        K(0.14, S(lt_p=(0, 1.3, 0), **_HOP_DOWN), ease="inout"),
        K(0.08, FROG, ease="in", hitstop=0.06, hit=True, mark="VFX_Splash1", sfx=[snd("plitsch")], fx=_SPLASH),
        K(0.1, tweak(FROG, lt=(-24, 0, 0), head=(24, 0, 0)), ease="out", hold=0.04),
        Cut("Platsch", window=1.0, motion=leap("VFX_Hop2", "VFX_Splash2", 18, 10),
            strike=strike("circle", knock="up", power=8, radius=8),
            notes="The second hop, star-splayed, 18 studs: the landing splashes an 8-stud puddle hit (tier 2); "
                  "landing on an enemy bounces off their head (0.4 s stagger) for a free extra hop. The design's "
                  "2 s for all three hops."),
        # hop two: a star-splayed frog leap
        K(0.16, S(lt=(-20, 0, 0), lt_p=(0, 2.4, 0), ut=(-2, 0, 0), head=(12, 0, 0), R=(0.8, 0.45, -0.2, 0.9),
                  rw=(0, 0, 0), L=(-0.8, 0.45, -0.2, 0.9), lw=(0, 0, 0), feet=air(0.9, 0.4), legs=STAR_AIR, air=True),
          ease="inout", mark="VFX_Hop2",
          fx=[FX("trail", anchor="root", dur=0.6, width=3.0, afterimages=4, color="second")]),
        K(0.1, _STAR_TOP, hold=0.04),
        K(0.14, S(lt_p=(0, 1.3, 0), **_HOP_DOWN), ease="in"),
        K(0.08, FROG, ease="in", hitstop=0.06, hit=True, mark="VFX_Splash2", sfx=[snd("plitsch")], fx=_SPLASH),
        K(0.1, tweak(FROG, lt=(-24, 0, 0), head=(24, 0, 0)), ease="out", hold=0.04),
        Cut("Plitsch, Platsch!", window=1.0, motion=leap("VFX_Hop3", "VFX_Impact", 18, 12),
            strike=strike("circle", knock="up", power=10, radius=12),
            notes="The third and biggest hop, 18 studs with a forward somersault, landing in a great 12-stud splash "
                  "(tier 2, knock-up)."),
        # hop three, the biggest: up with a forward somersault at the top
        K(0.14, S(lt_p=(0, 2.0, 0), **_HOP_UP), ease="inout", mark="VFX_Hop3",
          fx=[FX("trail", anchor="root", dur=0.6, width=2.4, afterimages=3, color="second")]),
        K(0.24, S(lt=(-10, 0, 0), lt_p=(0, 2.6, 0), ut=(-4, 0, 0), head=(10, 0, 0), R=(0.4, -0.3, -0.6, 0.6),
                  rw=(0, 0, 0), L=(-0.4, -0.3, -0.6, 0.6), lw=(0, 0, 0), feet=air(0.6, 1.0), legs=TUCK, air=True),
          flip=-360, ease="linear"),
        K(0.14, S(lt_p=(0, 1.2, 0), **_HOP_DOWN), ease="inout"),
        K(0.08, planted(tweak(FROG, lt_p=(0, -1.25, 0))), ease="in", hitstop=0.1, hit=True,
          mark=["VFX_Impact", "Land"], sfx=[snd("splash")],
          fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=2.0, count=2, color="second"),
              FX("burst", anchor="feet", size=3.4, count=34, dur=0.9, color="main", motif="drop"),
              FX("burst", anchor="feet", size=2.6, count=24, dur=1.2, color="second", motif="leaf"),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.1, planted(tweak(FROG, lt=(-24, 0, 0), head=(24, 0, 0), lt_p=(0, -1.2, 0))), ease="out", hold=0.04),
        Tail("The proud sit: upright, hands planted between his feet, chin up."),
        K(0.35, planted(S(lt=(-4, 0, 0), lt_p=(0, -1.15, 0), ut=(6, 0, 0), head=(-10, 0, 0),
                          R=(0.15, -0.95, -0.2, 0.9), rw=(0, 0, 0), L=(-0.15, -0.95, -0.2, 0.9), lw=(0, 0, 0),
                          feet=squat(1.2))), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.2, count=16, dur=1.6, color="second", motif="petal")]),
        K(0.38, END, ease="inout"),
    ], end_rest=False, notes="A wiggling crouch and the first hop (stage 1); recasts: the star-splayed second hop, the "
                             "somersault third hop and the great splash; tail: the proud frog sit.")

# Prince: three gliding fencing lunges, 14 studs each, piercing everyone in the line
Z_PRINCE = Move(tap=Clip([
    K(0.12, GARDE, ease="inout", hold=0.02),
    K(0.1, thrust(), snap=0.15, hitstop=0.06, hit=True, mark="VFX_Lunge1", sfx=[snd("rapier")],
      fx=[FX("beam", anchor="hand_r", length=14, width=1.6, dur=0.3, color="main"),
          FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=3, color="main")]),
    K(0.12, GARDE, ease="inout"),
    K(0.1, thrust(R=(0.05, 0.14, -1, 1)), snap=0.15, hitstop=0.06, hit=True, sfx=[snd("rapier")],
      fx=[FX("beam", anchor="hand_r", length=14, width=1.6, dur=0.3, color="main"),
          FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=3, color="main")]),
    K(0.12, GARDE, ease="inout"),
    K(0.1, thrust(1.85, -0.9, R=(0.05, 0.0, -1, 1)), snap=0.18, hitstop=0.1, hit=True, mark="VFX_Lunge3",
      sfx=[snd("rapier")],
      fx=[FX("beam", anchor="hand_r", length=16, width=2.2, dur=0.4, color="main"),
          FX("trail", anchor="root", dur=0.5, width=2.6, afterimages=4, color="main"),
          FX("burst", anchor="front", dist=10, size=2.0, count=18, dur=0.6, color="accent", motif="spark")]),
    K(0.12, thrust(1.8, -0.85), hold=0.06),
    Tail("He straightens and salutes: hilt to the chin, blade swept down and out, en garde."),
    K(0.26, SALUTE_UP, ease="inout", hold=0.1),
    K(0.14, SALUTE_DOWN, snap=0.12,
      fx=[FX("slash", anchor="root", radius=7, arc=150, tilt=80, spin=-1, width=0.8, dur=0.25, color="main")]),
    K(0.3, GARDE, ease="inout", hold=0.3),
], notes="Prince: three gliding fencing lunges of 14 studs, each piercing the line (gold ribbons trail); tail: a "
         "rapier salute."),
    strike=strike("line", knock="none", power=8, reach=14, width=5), motion=dash("VFX_Lunge1", "VFX_Lunge3", 42))

Z = Move(
    tap=Z_TAP, release=_release_planted(Z_TAP),
    strike=strike("circle", knock="up", power=8, radius=8),
    motion=leap("VFX_Hop1", "VFX_Splash1", 18, 10),
    # hold: he springs 30 studs to a wall and sticks there up to 3 s (no splash damage)
    release_strike=strike("circle", knock="none", power=0, radius=8, damage=False),
    release_motion=leap("VFX_Hop1", "VFX_Impact", 30, 12),
    selector="form", tap_variant="Frog", variants={"Prince": Z_PRINCE},
    hold_fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=0.8, loop=True, color="second"),
             FX("burst", anchor="feet", size=0.8, count=4, dur=0.4, loop=True, color="second", motif="leaf")],
)

# =========================================================================================== X: Her Favorite Plaything
# Stage 1: dribble, the underhand toss, his head following the bounces. Recast "Catch!": the leaping overhead
# catch; catching it after it bonked an enemy breaks the curse and Henry's bands snap. Tail: hugs the ball.
X = Move(
    tap=Clip([
        # dribbling the golden ball, bent over it
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.35, -0.55, -0.55, 0.8),
                  rw=(-50, 0, 0), L=(-0.4, -0.5, -0.4, 0.75), lw=(0, 0, 0), feet=wide(0.95)), ease="inout",
          fx=[FX("burst", anchor="front", dist=2, size=1.2, count=10, dur=0.4, color="main", motif="star")]),
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(16, 0, 0), R=(0.35, -0.2, -0.6, 0.7),
                 rw=(-50, 0, 0), L=(-0.4, -0.5, -0.4, 0.75), lw=(0, 0, 0), feet=wide(0.95)), ease="inout"),
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.65, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.35, -0.6, -0.55, 0.85),
                 rw=(-50, 0, 0), L=(-0.4, -0.5, -0.4, 0.75), lw=(0, 0, 0), feet=wide(0.95)), ease="inout",
          fx=[FX("burst", anchor="front", dist=2, size=1.2, count=10, dur=0.4, color="main", motif="star")]),
        # gather: cradles the ball low between his knees in both hands
        K(0.18, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(0.12, -0.9, -0.3, 0.9),
                  rw=(0, 0, 90), L=(-0.12, -0.9, -0.3, 0.9), lw=(0, 0, -90), feet=squat(1.0)),
          ease="inout", label="gather", hold=0.08, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.2, dur=0.5, color="main")]),
        # the two-handed underhand toss, up onto his toes
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.15, 0.45, -0.85, 1),
                 rw=(0, 0, 90), L=(-0.15, 0.45, -0.85, 1), lw=(0, 0, -90), feet=tiptoe(0.6)),
          snap=0.18, hitstop=0.08, hit=True, label="release", mark="Release",
          fx=[FX("projectile", anchor="hands", size=4.0, range=50, speed=110, lob=True, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hands", size=1.8, count=18, dur=0.6, color="main", motif="star")]),
        # his head follows every bounce: tink... tink...
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 10, 0), head=(-8, 16, 0), R=(0.3, 0.1, -0.8, 0.75),
                 rw=(0, 0, 0), L=(-0.4, -0.3, -0.6, 0.7), lw=(0, 0, 0), feet=stand(0.65)), ease="inout", hit=True,
          sfx=[snd("tink")],
          fx=[FX("ring", anchor="front", dist=22, radius=6, dur=0.4, width=1.0, color="main"),
              FX("burst", anchor="front", dist=22, size=1.6, count=14, dur=0.5, color="core", motif="spark")]),
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), ut=(6, -12, 0), head=(-14, -20, 0), R=(0.4, -0.3, -0.6, 0.7),
                 rw=(0, 0, 0), L=(-0.3, 0.1, -0.8, 0.75), lw=(0, 0, 0), feet=stand(0.65)), ease="inout", hit=True,
          hold=0.1, sfx=[snd("tink")],
          fx=[FX("ring", anchor="front", dist=36, radius=6, dur=0.4, width=1.0, color="main"),
              FX("burst", anchor="front", dist=36, size=1.6, count=14, dur=0.5, color="core", motif="spark")]),
        Cut("Catch!", window=1.5, reoffer=4.0,
            strike=strike("circle", knock="back", power=8, radius=10),
            notes="As the ball rolls back (the catch stays offered for its 4 s): a crouch and a leaping overhead "
                  "catch. If it bonked an enemy first, the curse breaks and every band Henry still wears snaps for "
                  "joy at once in a 10-stud shockwave (knockback 8)."),
        # a last tink far off, and it comes sailing back: a crouch, and a leaping catch high over his head
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.5, -0.5, -0.4, 0.85),
                  rw=(0, 0, 0), L=(-0.5, -0.5, -0.4, 0.85), lw=(0, 0, 0), feet=squat(0.9)), ease="inout",
          sfx=[snd("tink")],
          fx=[FX("ring", anchor="front", dist=50, radius=8, dur=0.45, width=1.2, color="main")]),
        K(0.18, S(lt=(8, 0, 0), lt_p=(0, 2.2, 0), ut=(8, 0, 0), head=(-20, 0, 0), R=(0.25, 0.85, -0.15, 0.85),
                  rw=(0, 0, 90), L=(-0.25, 0.85, -0.15, 0.85), lw=(0, 0, -90), feet=air(0.5, 0.6), legs=STAR_AIR,
                  air=True), ease="inout", sfx=[snd("catch")],
          fx=[FX("burst", anchor="hands", size=3.2, count=34, dur=1.0, color="main", motif="star"),
              FX("burst", anchor="hands", size=2.4, count=24, dur=1.0, color="second", motif="spark", delay=0.05),
              FX("ring", anchor="root", radius=8, dur=0.5, width=1.2, air=True, color="main")]),
        # down, the ball clutched to his chest: the bands snap for joy
        K(0.16, S(lt=(-12, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.35, 0.1, -0.6, 0.45),
                  rw=(0, 0, 0), L=(0.35, 0.1, -0.6, 0.45), lw=(0, 0, 0), feet=stand(0.75)), ease="in", mark="Land",
          hitstop=0.12, hit=True, payoff=True, sfx=[snd("band_snap")],
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, count=3, color="accent"),
              FX("burst", anchor="root", size=2.4, count=22, dur=0.8, color="accent", motif="spark")]),
        K(0.12, S(lt=(-8, 0, 0), lt_p=(0, -0.6, 0), ut=(0, 0, 0), head=(2, 0, 0), R=(-0.35, 0.1, -0.6, 0.45),
                  rw=(0, 0, 0), L=(0.35, 0.1, -0.6, 0.45), lw=(0, 0, 0), feet=stand(0.72)), hold=0.04),
        Tail("He hugs the golden ball tight, swaying side to side."),
        K(0.25, S(lt=(2, 0, 8), lt_p=(0, -0.4, 0), ut=(6, 0, 8), head=(4, 0, 14), R=(-0.35, 0.1, -0.6, 0.45),
                  rw=(0, 0, 0), L=(0.35, 0.1, -0.6, 0.45), lw=(0, 0, 0), feet=stand(0.65)), ease="inout",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.4, width=1.0, color="second")]),
        K(0.25, S(lt=(2, 0, -8), lt_p=(0, -0.4, 0), ut=(6, 0, -8), head=(4, 0, -14), R=(-0.35, 0.1, -0.6, 0.45),
                  rw=(0, 0, 0), L=(0.35, 0.1, -0.6, 0.45), lw=(0, 0, 0), feet=stand(0.65)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="hands", size=2.0, count=16, dur=1.4, color="main", motif="star")]),
    ], notes="Dribbles the golden ball, an underhand two-handed toss, head follows each bounce (stage 1); recast: a "
             "leaping overhead catch, the bands snap; tail: hugs it."),
    strike=strike("line", knock="back", power=12, reach=50, width=8),
    # hold: lobbed high to a mark up to 45 studs, it bounces three times in a 10-stud circle (0.3 s stagger each)
    release_strike=strike("circle", knock="none", power=4, radius=10, centre=45),
    selector="form", tap_variant="Frog",
    variants={"Prince": Move(tap=Clip([
        # the ball held out in his left hand at waist height, rapier hand on his hip
        K(0.14, S(lt=(4, -10, 0), lt_p=(0, -0.3, 0), ut=(4, -10, 0), head=(14, 10, 0), R=(0.55, -0.45, 0.1, 0.6),
                  rw=(0, 0, 0), L=(-0.15, -0.1, -0.7, 0.65), lw=(0, 0, -90), feet=stand(0.6)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.4, color="main", motif="star")]),
        # he drops it and cocks the right knee, arms out for balance
        K(0.12, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(18, 0, 0), R=(0.8, 0.1, -0.1, 0.9),
                  rw=(0, 0, 0), L=(-0.8, 0.1, -0.1, 0.9), lw=(0, 0, 0), feet=one_leg("L", 1.0),
                  legs=knee_lift("R", hip=70, knee=-90)), ease="inout"),
        # VOLLEY: the leg snaps out straight, 70 studs, knocking the first enemy 18 studs back
        K(0.08, S(lt=(14, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.8, 0.2, 0.2, 0.9),
                  rw=(0, 0, 0), L=(-0.85, 0.2, -0.3, 0.9), lw=(0, 0, 0), feet=one_leg("L", 1.0),
                  legs=knee_lift("R", hip=85, knee=-10)), snap=0.2, hitstop=0.12, hit=True, mark="Release",
          sfx=[snd("kick")],
          fx=[FX("projectile", anchor="feet", size=4.0, range=70, speed=200, trail=True, impact=True, color="main"),
              FX("ring", anchor="front", dist=3, radius=5, dur=0.35, width=1.2, color="core"),
              FX("burst", anchor="front", dist=3, size=2.0, count=18, dur=0.5, color="main", motif="star")]),
        K(0.14, S(lt=(-6, 10, 0), lt_p=(0, -0.5, 0), ut=(-2, 12, 0), head=(4, -12, 0), R=(0.6, -0.3, 0.2, 0.8),
                  rw=(0, 0, 0), L=(-0.6, -0.2, -0.3, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.1)), ease="out"),
        # it rebounds straight back to his hand: a one-handed catch high
        K(0.2, S(lt=(4, 10, 0), lt_p=(0, -0.4, 0), ut=(6, 12, 0), head=(-14, -10, 0), R=(0.3, 0.75, -0.45, 0.85),
                 rw=(0, 0, 90), L=(-0.6, -0.4, 0.2, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.0)), ease="inout",
          hold=0.06, sfx=[snd("catch")],
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="main", motif="star")]),
        Tail("He spins the ball on one fingertip, then tucks it under his arm and settles into en garde."),
        K(0.3, S(lt=(2, 6, 0), lt_p=(0, -0.35, 0), ut=(6, 8, 0), head=(-18, -6, 0), R=(0.25, 0.6, -0.4, 0.62),
                 rw=(0, 0, 0), L=(-0.55, -0.45, 0.4, 0.8), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.3,
          tremble=0.6, fx=[FX("ring", anchor="hand_r", radius=2, dur=0.6, width=0.6, air=True, color="main")]),
        K(0.3, GARDE, ease="inout", hold=0.3),
    ], notes="Prince: drops the golden ball onto his foot and volleys it 70 studs, catches the rebound one-handed; "
             "tail: spins it on a fingertip."),
        strike=strike("line", knock="back", power=18, reach=70, width=6))},
    hold_fx=[FX("charge", anchor="hands", size=1.8, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hands", size=0.8, count=4, dur=0.4, loop=True, color="main", motif="star")],
)

# =========================================================================================== C: Wait! Take Me With You!
# Stage 1: puff, THWIP, the dive, PLOP onto their head and two slurps (he rides on through the window). Recast
# "Last Slurp": two more bobs, the big final slurp and a backflip off their head. Tail: licks his lips.
_SITTING = dict(ut=(-6, 0, 0), rw=(0, 0, 0), lw=(0, 0, 0), legs=FROG_SIT, air=True)
_BOB_DOWN = S(lt=(-26, 0, 0), lt_p=(0, 2.75, 0), head=(30, 0, 0), R=(0.3, -0.8, -0.35, 0.85),
              L=(-0.3, -0.8, -0.35, 0.85), **_SITTING)
_SLURP = [FX("burst", anchor="head", size=1.2, count=10, dur=0.4, color="main", motif="spark")]
C_TAP = Clip([
        # cheeks puff, head drawn back
        K(0.16, tweak(FROG, lt=(-18, 0, 0), ut=(-4, 0, 0), head=(6, 0, 0), lt_p=(0, -1.05, 0.25)), ease="inout",
          label="gather", hold=0.1, tremble=1.2, fx=[FX("charge", anchor="head", size=2.0, dur=0.4, color="main")]),
        # THWIP: the tongue zips 25 studs and sticks
        K(0.07, tweak(FROG, lt=(-42, 0, 0), ut=(-16, 0, 0), head=(46, 0, 0), lt_p=(0, -1.15, -0.3)),
          snap=0.2, hitstop=0.1, hit=True, label="release", mark=["GrabStart", "VFX_Grab"], sfx=[snd("thwip")],
          fx=[FX("tether", anchor="head", dist=25, width=1.0, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=25, size=1.8, count=16, dur=0.5, color="second", motif="star")]),
        # yanked off his feet: a flat dive along the tongue
        K(0.14, S(lt=(-55, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(40, 0, 0), R=(0.2, 0.45, -0.85, 0.95),
                  rw=(0, 0, 0), L=(-0.2, 0.45, -0.85, 0.95), lw=(0, 0, 0), feet=air(0.6, 0.2), legs=DIVE_AIR,
                  air=True), ease="inout",
          fx=[FX("trail", anchor="root", dur=0.5, width=2.6, afterimages=4, color="main")]),
        # PLOP: squatting on the target's head like a soggy crown
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, 3.0, 0), head=(10, 0, 0), R=(0.3, -0.75, -0.45, 0.8),
                  L=(-0.3, -0.75, -0.45, 0.8), **_SITTING), ease="in", hitstop=0.08, hit=True, mark="VFX_Plop",
          fx=[FX("hero", shape="emblem", species="crown", anchor="head", dist=0, size=7, strike=0.2, dur=2.6,
                 color="second", color2="main"),
              FX("burst", anchor="feet", size=2.2, count=20, dur=0.7, color="main", motif="drop"),
              FX("shake", intensity=0.3, dur=0.15)]),
        # slurping bobs
        K(0.14, _BOB_DOWN, ease="inout", hit=True, sfx=[snd("slurp")], fx=_SLURP),
        K(0.12, S(lt=(-4, 0, 6), lt_p=(0, 3.1, 0), head=(6, 0, 8), R=(0.3, -0.7, -0.5, 0.8),
                  L=(-0.3, -0.7, -0.5, 0.8), **_SITTING), ease="inout"),
        K(0.14, _BOB_DOWN, ease="inout", hit=True, sfx=[snd("slurp")], fx=_SLURP),
        K(0.12, S(lt=(-4, 0, -6), lt_p=(0, 3.1, 0), head=(6, 0, -8), R=(0.3, -0.7, -0.5, 0.8),
                  L=(-0.3, -0.7, -0.5, 0.8), **_SITTING), ease="inout", hold=0.04),
        Cut("Last Slurp", window=1.5, reoffer=2.2,
            strike=strike("point", knock="down", power=8, radius=8),
            notes="He clutches on for two more bobs and one big final slurp (tier 2, knocked down) and backflips "
                  "off their head. Skip it and he rides on for the rest of the 3 s (the recast stays offered), "
                  "20% slower and no sprint for them, until a dash shakes him off 15 studs (into a wall: the curse breaks)."),
        K(0.14, _BOB_DOWN, ease="inout", hit=True, sfx=[snd("slurp")], fx=_SLURP),
        K(0.12, S(lt=(-4, 0, 6), lt_p=(0, 3.1, 0), head=(6, 0, 8), R=(0.3, -0.7, -0.5, 0.8),
                  L=(-0.3, -0.7, -0.5, 0.8), **_SITTING), ease="inout"),
        K(0.14, _BOB_DOWN, ease="inout", hit=True, sfx=[snd("slurp")], fx=_SLURP),
        # the big final slurp, both hands clutching on
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, 3.2, 0), head=(-4, 0, 0), R=(0.35, -0.6, -0.55, 0.75),
                  L=(-0.35, -0.6, -0.55, 0.75), **_SITTING), ease="inout"),
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, 2.7, 0), head=(36, 0, 0), R=(0.3, -0.85, -0.3, 0.85),
                 L=(-0.3, -0.85, -0.3, 0.85), **_SITTING), snap=0.15, hitstop=0.12, hit=True, sfx=[snd("slurp")],
          fx=[FX("burst", anchor="head", size=2.2, count=20, dur=0.6, color="second", motif="star"),
              FX("ring", anchor="feet", radius=8, dur=0.45, width=1.2, color="main")]),
        # off he goes: a backflip off their head
        K(0.24, S(lt=(10, 0, 0), lt_p=(0, 3.6, 0.6), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.6, 0.2, -0.5, 0.6),
                  rw=(0, 0, 0), L=(-0.6, 0.2, -0.5, 0.6), lw=(0, 0, 0), feet=air(0.6, 1.0), legs=TUCK, air=True),
          flip=360, ease="linear", mark="GrabEnd",
          fx=[FX("trail", anchor="root", dur=0.5, width=2.4, afterimages=3, color="main")]),
        K(0.16, S(lt_p=(0, 1.2, 0.3), **_HOP_DOWN), ease="inout"),
        K(0.08, planted(FROG), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.4, width=1.0, color="main"),
              FX("burst", anchor="feet", size=1.6, count=14, dur=0.6, color="main", motif="drop")]),
        K(0.1, planted(tweak(FROG, lt=(-20, 0, 0))), ease="out", hold=0.04),
        Tail("He licks his lips, pleased with himself."),
        K(0.3, planted(tweak(FROG, lt=(-12, 0, 0), ut=(2, 0, 0), head=(6, 0, 12), lt_p=(0, -1.15, 0))),
          ease="inout", hold=0.4,
          fx=[FX("burst", anchor="head", size=1.4, count=10, dur=1.0, color="second", motif="star")]),
        K(0.38, END, ease="inout"),
    ], end_rest=False, notes="Cheeks puff, the tongue zips 25 studs, a dive along it, plops onto the target's head, "
                             "two slurps (stage 1); recast: the last slurps and a backflip off; tail: licks his lips.")

# the Prince's C: "Henry!" - a sweep of the hand and Faithful Henry steps in front of him (no damage of its own)
C_PRINCE = Move(tap=Clip([
    K(0.14, S(lt=(6, 10, 0), lt_p=(0, -0.4, 0), ut=(8, 12, 0), head=(-6, -10, 0), R=(0.55, 0.65, -0.25, 0.85),
              rw=(0, 0, 0), L=(-0.5, -0.45, 0.3, 0.75), lw=(0, 0, 0), feet=lunge("L", 0.8)), ease="inout"),
    K(0.12, S(lt=(-8, -6, 0), lt_p=(0, -0.5, 0), ut=(-4, -4, 0), head=(6, 6, 0), R=(0.35, 0.1, -0.95, 1),
              rw=(0, 0, -60), L=(-0.5, -0.45, 0.3, 0.75), lw=(0, 0, 0), feet=lunge("L", 1.0)),
      snap=0.12, hit=(0.0, 0.1), mark="VFX_Henry", sfx=[snd("henry")],
      fx=[FX("pillar", anchor="front", dist=5, radius=3, height=12, dur=0.8, color="accent"),
          FX("shield", anchor="front", dist=5, radius=5, dur=5.0, color="accent"),
          FX("ring", anchor="front", dist=5, radius=6, dur=0.5, width=1.4, count=2, color="accent")]),
    K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(-0.25, 0.1, -0.55, 0.4),
             rw=(0, 0, 0), L=(-0.5, -0.5, 0.2, 0.75), lw=(0, 0, 0), feet=stand(0.65)), ease="inout", hold=0.12),
    Tail("He steps in behind Henry's broad back and settles into en garde."),
    K(0.3, GARDE, ease="inout", hold=0.3),
], notes="Prince: 'Henry!': a sweep of the hand and Faithful Henry steps in front of him (takes the next 2 hits, "
         "each snapping a 12-stud shockwave); hand on heart; tail: en garde behind him."),
    strike=strike("point", knock="none", power=0, radius=0, damage=False))

C = Move(
    tap=C_TAP, release=_release_planted(C_TAP),
    strike=strike("point", knock="none", power=4, radius=8, centre=25),
    motion=dash("VFX_Grab", "VFX_Plop", 25),
    # hold: he hops onto an ally's shoulder instead and rides up to 6 s (no damage)
    release_strike=strike("point", knock="none", power=0, radius=8, centre=25, damage=False),
    selector="form", tap_variant="Frog", variants={"Prince": C_PRINCE},
    hold_fx=[FX("charge", anchor="head", size=1.6, dur=0.4, loop=True, color="main"),
             FX("tether", anchor="head", dist=12, width=0.7, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: So Deep No One Could See the Bottom
# Stage 1: kneeling he draws the stone circle, drops the ball in and peers over as the well opens. Recast
# "Whoosh!": the fountain blows everyone skyward. Tail: catches the ball as it rains down.
V = Move(
    tap=Clip([
        # down on one knee, his finger draws the ring of mossy stones out on the ground
        K(0.22, S(lt=(-14, -24, 0), lt_p=(0, -0.95, 0), ut=(-6, -16, 0), head=(6, -10, 0), R=(0.7, -0.3, -0.65, 1),
                  rw=(0, 0, 0), L=(-0.45, -0.6, -0.3, 0.75), lw=(0, 0, 0), feet=kneel("R")), ease="inout",
          sfx=[snd("stones")],
          fx=[FX("ring", anchor="front", dist=30, radius=18, dur=1.2, width=1.0, color="second"),
              FX("spikes", anchor="front", dist=30, pattern="ring", length=45, count=10, height=4, dur=1.2,
                 color="second")]),
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.15, -0.3, -0.95, 1),
                  rw=(0, 0, 0), L=(-0.45, -0.6, -0.3, 0.75), lw=(0, 0, 0), feet=kneel("R")), ease="linear"),
        K(0.16, S(lt=(-14, 22, 0), lt_p=(0, -0.95, 0), ut=(-6, 16, 0), head=(6, 10, 0), R=(-0.45, -0.3, -0.85, 1),
                  rw=(0, 0, 0), L=(-0.45, -0.6, -0.3, 0.75), lw=(0, 0, 0), feet=kneel("R")), ease="linear",
          fx=[FX("cracks", anchor="front", dist=30, radius=18, dur=1.6, color="main")]),
        # stands and holds the golden ball out over the well
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), head=(10, 0, 0), R=(0.2, 0.15, -0.95, 0.95),
                 rw=(0, 0, 90), L=(-0.35, -0.6, -0.4, 0.7), lw=(0, 0, 0), feet=stand(0.7)), ease="inout",
          label="gather", hold=0.1, tremble=1.2,
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.5, color="second"),
              FX("zone", anchor="front", dist=30, radius=18, dur=2.0, runes=True, color="main")]),
        # plop: drops it in
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.2, -0.3, -0.9, 1),
                 rw=(0, 0, 90), L=(-0.35, -0.6, -0.4, 0.7), lw=(0, 0, 0), feet=stand(0.7)),
          snap=0.15, label="release", mark="Release",
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=30, speed=80, lob=True, trail=True, impact=True,
                 color="second")]),
        # leans right over to peer down into it, a hand shading his eyes, as the well opens under them
        K(0.22, S(lt=(-36, 0, 0), lt_p=(0, -0.55, 0), ut=(-12, 0, 0), head=(26, 0, 0), R=(-0.3, 0.45, -0.75, 0.42),
                  rw=(0, 0, 0), L=(-0.3, -0.8, -0.4, 0.7), lw=(0, 0, 0), feet=stand(0.75)), ease="inout",
          hitstop=0.06, hit=(0.0, 0.1), hold=0.1, sfx=[snd("plink", 0.1)],
          fx=[FX("burst", anchor="front", dist=30, size=1.6, count=10, dur=0.6, color="core", motif="drop")]),
        Cut("Whoosh!", window=1.5,
            strike=strike("circle", knock="up", power=18, radius=18, centre=30),
            notes="Everyone who dropped in is stunned 1.0 s (can't act or be targeted). He cups an ear and the "
                  "fountain shoots them 18 studs up now (tier 4); untouched, it blows by itself when the stun "
                  "ends, so the recast picks the moment to launch them."),
        # cups an ear: ...plink
        K(0.16, S(lt=(-16, 0, 10), lt_p=(0, -0.5, 0), ut=(-4, 0, 6), head=(10, 0, 22), R=(0.3, -0.75, -0.4, 0.7),
                  rw=(0, 0, 0), L=(-0.5, 0.75, 0.1, 0.42), lw=(0, 0, 0), feet=stand(0.75)), ease="inout", hold=0.08),
        # WHOOSH: the fountain shoots everyone skyward and blows him off his feet
        K(0.12, S(lt=(26, 0, 0), lt_p=(0, 1.4, 0.8), ut=(10, 0, 0), head=(-18, 0, 0), R=(0.6, 0.55, -0.35, 0.85),
                  rw=(0, 0, 0), L=(-0.6, 0.55, -0.35, 0.85), lw=(0, 0, 0), feet=air(0.7, 0.8), legs=STAR_AIR,
                  air=True), ease="inout", snap=0.15, hitstop=0.16, hit=True, payoff=True, mark="VFX_Impact",
          sfx=[snd("fountain")],
          fx=[FX("pillar", anchor="front", dist=30, radius=14, height=110, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=30, size=7.0, count=50, dur=1.6, color="main", motif="drop"),
              FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=1.6, color="second", motif="star",
                 delay=0.1),
              FX("ring", anchor="front", dist=30, radius=18, dur=0.7, width=3.0, count=2, color="core"),
              FX("flash", intensity=0.3, dur=0.15, color="core"),
              FX("shake", intensity=0.7, dur=0.4)]),
        K(0.18, tweak(FROG, lt=(-10, 0, 0), ut=(0, 0, 0), head=(4, 0, 0), lt_p=(0, -1.1, 0.4)), ease="in",
          mark="Land", fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="main")]),
        Tail("The golden ball rains down out of the fountain: he catches it overhead and holds it up proudly."),
        K(0.24, S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(8, 0, 0), head=(-26, 0, 0), R=(0.35, 0.8, -0.25, 0.85),
                  rw=(0, 0, 90), L=(-0.35, 0.8, -0.25, 0.85), lw=(0, 0, -90), feet=stand(0.7)), ease="inout"),
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), head=(-20, 0, 0), R=(0.25, 0.75, -0.3, 0.8),
                 rw=(0, 0, 90), L=(-0.25, 0.75, -0.3, 0.8), lw=(0, 0, -90), feet=stand(0.75)), snap=0.12,
          sfx=[snd("catch")],
          fx=[FX("burst", anchor="hands", size=2.6, count=26, dur=1.0, color="second", motif="star"),
              FX("burst", anchor="root", size=2.2, count=20, dur=1.6, color="main", motif="drop")]),
        K(0.28, S(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.3, 0.8, -0.3, 0.82),
                  rw=(0, 0, 90), L=(-0.45, -0.6, -0.3, 0.75), lw=(0, 0, 0), feet=stand(0.65)), ease="inout",
          hold=0.3, fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=1.2, color="second", motif="star")]),
    ], notes="Kneeling, his finger draws the stone circle; drops the ball in and peers over as the well opens "
             "(stage 1); recast: cups an ear, the fountain blows everyone skyward and him backwards; tail: catches "
             "the ball."),
    # stage 1: the drop into the well (1.0 s stun); the launch is the Cut's strike
    strike=strike("circle", knock="none", power=6, radius=18, centre=30),
    # hold: the well overflows around him: a 35-stud ring wave pushing every enemy 20 studs
    release_strike=strike("circle", knock="back", power=8, radius=35),
    hold_fx=[FX("ring", anchor="front", dist=30, radius=18, dur=0.4, width=0.8, loop=True, color="second"),
             FX("charge", anchor="hand_r", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Henry, the Carriage Is Breaking!
F = Move(
    tap=Clip([
        # the frog's great croak, throat puffed, chin up
        K(0.3, tweak(FROG, lt=(-16, 0, 0), ut=(-2, 0, 0), head=(16, 0, 0), lt_p=(0, -1.15, 0)), ease="inout",
          hold=0.12, tremble=1.4, mark="SuperArmorStart", sfx=[snd("croak")],
          fx=[FX("darken", intensity=0.45, dur=7.5),
              FX("ring", anchor="head", radius=6, dur=0.5, width=1.0, air=True, color="main"),
              FX("field", anchor="feet", radius=55, dur=6.0, color="second")]),
        K(0.18, tweak(FROG, lt=(-8, 0, 0), ut=(4, 0, 0), head=(-6, 0, 0), lt_p=(0, -1.05, 0)), ease="inout",
          hold=0.15, tremble=2.0, sfx=[snd("carriage")],
          fx=[FX("ring", anchor="head", radius=10, dur=0.6, width=1.4, air=True, color="main"),
              FX("summon", anchor="front", dist=10, count=4, size=7, dur=2.6, color="main"),
              FX("rays", anchor="front", dist=10, radius=30, count=8, height=160, dur=2.0, color="second")]),
        # a frog hop up onto the carriage step
        K(0.18, S(lt_p=(0, 2.0, 0), **_HOP_UP), ease="inout",
          fx=[FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, color="main")]),
        K(0.16, S(lt_p=(0, 1.2, 0), **_HOP_DOWN), ease="inout"),
        K(0.1, FROG, ease="in", fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.6, color="main",
                                       motif="drop")]),
        # the curse breaks: he unfurls to his full height as the Prince
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 0.1, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.65, 0.6, -0.2, 0.9),
                  rw=(0, 0, 0), L=(-0.65, 0.6, -0.2, 0.9), lw=(0, 0, 0), feet=tiptoe(0.6)), ease="inout",
          snap=0.1, mark=["ModelSwap", "VFX_Transform"], hold=0.2, tremble=0.8, sfx=[snd("curse_break")],
          fx=[FX("flash", intensity=0.6, dur=0.3, color="core"),
              FX("pillar", anchor="feet", radius=8, height=130, dur=0.9, color="second"),
              FX("burst", anchor="root", size=5.0, count=45, dur=1.4, color="second", motif="star"),
              FX("aura", anchor="root", size=1.8, dur=5.0, persist=True, color="second")]),
        # rapier salute: hilt to the chin, then the blade swept down and out
        K(0.3, S(lt=(4, 10, 0), lt_p=(0, -0.3, 0), ut=(6, 10, 0), head=(-6, -10, 0), R=(-0.1, 0.55, -0.7, 0.45),
                 rw=(0, 0, 0), L=(-0.55, -0.45, 0.45, 0.8), lw=(0, 0, 0), feet=stand(0.6)), ease="inout", hold=0.1),
        K(0.16, S(lt=(0, 16, 0), lt_p=(0, -0.4, 0), ut=(2, 16, 0), head=(0, -16, 0), R=(0.7, -0.55, -0.4, 1),
                  rw=(0, 0, 0), L=(-0.55, -0.45, 0.45, 0.8), lw=(0, 0, 0), feet=stand(0.6)), snap=0.12,
          fx=[FX("slash", anchor="root", radius=7, arc=150, tilt=80, spin=-1, width=0.8, dur=0.25, color="main")]),
        # en garde
        K(0.2, GARDE, ease="inout", hold=0.06),
        # CRACK one: a full fencing lunge
        K(0.1, S(lt=(-14, 34, 0), lt_p=(0, -0.85, 0), ut=(-4, 30, 0), head=(6, -56, 0), R=(0.05, 0.05, -1, 1),
                 rw=(0, 0, 0), L=(-0.7, -0.25, 0.65, 1), lw=(0, 0, 0), feet=lunge("R", 1.75)),
          snap=0.15, hitstop=0.12, hit=True, sfx=[snd("band_snap")],
          fx=[FX("ring", anchor="feet", radius=25, dur=0.8, width=3.0, color="second"),
              FX("beam", anchor="hand_r", length=25, width=3.5, dur=0.45, color="main"),
              FX("burst", anchor="root", size=3.6, count=34, dur=1.0, color="accent", motif="spark"),
              FX("flash", intensity=0.35, dur=0.12, color="core"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.24, GARDE, ease="inout"),
        # CRACK two: a spinning thrust
        K(0.18, S(lt=(-6, 10, 0), lt_p=(0, -0.5, 0), ut=(0, 6, 0), head=(0, -10, 0), R=(0.7, 0.05, -0.5, 0.9),
                  rw=(0, 0, 0), L=(-0.7, 0.05, -0.5, 0.9), lw=(0, 0, 0), feet=tiptoe(0.6)), spin=360, ease="inout",
          fx=[FX("cyclone", anchor="root", radius=8, height=10, dur=0.7, color="second")]),
        K(0.1, S(lt=(-14, 34, 0), lt_p=(0, -0.8, 0), ut=(-4, 30, 0), head=(6, -56, 0), R=(0.05, 0.1, -1, 1),
                 rw=(0, 0, 0), L=(-0.7, -0.2, 0.65, 1), lw=(0, 0, 0), feet=lunge("R", 1.6)),
          snap=0.15, hitstop=0.14, hit=True, sfx=[snd("band_snap")],
          fx=[FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=2, color="second"),
              FX("slash", anchor="root", radius=14, arc=360, tilt=0, spin=1, width=2.0, dur=0.4, color="main"),
              FX("burst", anchor="root", size=4.4, count=40, dur=1.1, color="accent", motif="spark"),
              FX("flash", intensity=0.4, dur=0.14, color="core"),
              FX("shake", intensity=0.8, dur=0.35)]),
        # CRACK three: a crouch, a leap, and the blade planted in the ground on one knee
        K(0.2, S(lt=(-18, 10, 0), lt_p=(0, -1.0, 0), ut=(-6, 8, 0), head=(14, -8, 0), R=(0.55, -0.45, -0.5, 0.9),
                 rw=(0, 0, 0), L=(-0.55, -0.45, 0.3, 0.9), lw=(0, 0, 0), feet=squat(1.0)), ease="inout",
          fx=[FX("charge", anchor="hand_r", size=3.0, dur=0.4, color="second")]),
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.35, 0.75, -0.3, 0.88),
                 rw=(0, 0, 0), L=(-0.7, 0.4, 0.2, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.8), legs=TUCK, air=True),
          ease="inout"),
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(0.15, -0.85, -0.45, 0.92),
                  rw=(0, 0, 0), L=(-0.75, 0.1, 0.4, 0.95), lw=(0, 0, 0), feet=kneel("L")),
          ease="in", snap=0.15, hitstop=0.3, hit=True, payoff=True, mark=["Impact", "VFX_Ultimate"],
          sfx=[snd("band_snap")],
          fx=[FX("hero", shape="chains", anchor="feet", dist=0, size=40, strike=0.1, dur=3.2, color="accent",
                 color2="second"),
              FX("ring", anchor="feet", radius=55, dur=1.1, width=5.0, count=3, color="second"),
              FX("ring", anchor="feet", radius=40, dur=1.0, width=3.0, color="accent", delay=0.1),
              FX("cracks", anchor="feet", radius=40, dur=2.2, color="second"),
              FX("burst", anchor="root", size=8.0, count=55, dur=1.6, color="second", motif="star"),
              FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("shake", intensity=1.2, dur=0.8)]),
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.15, -0.85, -0.45, 0.92),
                  rw=(0, 0, 0), L=(-0.75, 0.05, 0.4, 0.95), lw=(0, 0, 0), feet=kneel("L")), hold=0.3, tremble=1.2,
          mark="SuperArmorEnd"),
        Tail("He rises for a courtly bow, the hat swept out."),
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(-0.3, 0.05, -0.6, 0.45),
                  rw=(0, 0, 0), L=(-0.5, -0.6, 0.2, 0.8), lw=(0, 0, 0), feet=stand(0.6)), ease="inout"),
        K(0.4, S(lt=(-34, 0, 0), lt_p=(0, -0.45, 0), ut=(-12, 0, 0), head=(-4, 0, 0), R=(0.8, -0.35, -0.3, 0.95),
                 rw=(0, 0, 0), L=(-0.45, -0.5, 0.5, 0.85), lw=(0, 0, 0), feet=lunge("L", 0.9)), ease="inout",
          hold=0.6,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="star"),
              FX("burst", anchor="feet", size=3.0, count=20, dur=1.8, color="accent", motif="spark", delay=0.3)]),
    ], notes="A frog croak summons the white-horse carriage, a hop onto its step, he unfurls as the Prince (swap), a "
             "rapier salute; three cracks: lunge, spinning thrust, leaping plant (chains snap), all under super "
             "armour; tail: a bow."),
    strike=strike("circle", knock="back", power=12, radius=55),
)


# =========================================================================================== Awakening
AWAKEN = Clip([
    # seated in the swaying carriage, hands on his knees
    K(0.6, S(lt=(-4, 0, 8), lt_p=(0, -0.9, 0), ut=(4, 0, 6), head=(-4, 16, 4), R=(0.25, -0.7, -0.6, 0.6),
             rw=(0, 0, 0), L=(-0.25, -0.7, -0.6, 0.6), lw=(0, 0, 0), legs=SEATED, air=True), ease="inout", hold=0.2,
      sfx=[snd("carriage")],
      fx=[FX("darken", intensity=0.35, dur=8.0),
          FX("summon", anchor="front", dist=10, count=4, size=6, dur=2.6, color="main"),
          FX("aura", anchor="root", size=1.4, dur=1.6, color="second")]),
    K(0.5, S(lt=(-4, 0, -8), lt_p=(0, -0.9, 0), ut=(4, 0, -6), head=(-4, -16, -4), R=(0.25, -0.7, -0.6, 0.6),
             rw=(0, 0, 0), L=(-0.25, -0.7, -0.6, 0.6), lw=(0, 0, 0), legs=SEATED, air=True), ease="inout", hold=0.2,
      fx=[FX("trail", anchor="root", dur=1.0, width=3.0, afterimages=2, color="main")]),
    # he stands up in the carriage and waves to everyone
    K(0.45, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 16, 0), head=(-6, 26, 0), R=(0.6, 0.7, -0.15, 0.9),
              rw=(0, 0, 20), L=(-0.35, -0.7, -0.3, 0.7), lw=(0, 0, 0), feet=stand(0.65)), ease="inout"),
    K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 20, 0), head=(-6, 30, 0), R=(0.35, 0.82, -0.2, 0.9),
              rw=(0, 0, -20), L=(-0.35, -0.7, -0.3, 0.7), lw=(0, 0, 0), feet=stand(0.65)), ease="inout"),
    K(0.22, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 16, 0), head=(-6, 26, 0), R=(0.6, 0.7, -0.15, 0.9),
              rw=(0, 0, 20), L=(-0.35, -0.7, -0.3, 0.7), lw=(0, 0, 0), feet=stand(0.65)), ease="inout", hold=0.15,
      fx=[FX("burst", anchor="hand_r", size=1.6, count=12, dur=0.8, color="second", motif="petal")]),
    # a frog's crouch, then the leap
    K(0.3, tweak(FROG, lt_p=(0, -1.2, 0)), ease="inout", hold=0.2, tremble=1.6,
      fx=[FX("charge", anchor="root", size=3.0, dur=0.6, color="second"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.4, color="main")]),
    K(0.2, S(lt=(-10, 0, 0), lt_p=(0, 2.4, 0), ut=(0, 0, 0), head=(4, 0, 0), R=(0.6, 0.55, -0.3, 0.88), rw=(0, 0, 0),
             L=(-0.6, 0.55, -0.3, 0.88), lw=(0, 0, 0), feet=air(0.6, 0.5), legs=STAR_AIR, air=True), ease="inout",
      mark="VFX_Windup"),
    # the somersault at the top: the change, as the white horse charges past
    K(0.32, S(lt=(-6, 0, 0), lt_p=(0, 3.2, 0), ut=(0, 0, 0), head=(6, 0, 0), R=(0.45, -0.3, -0.55, 0.6),
              rw=(0, 0, 0), L=(-0.45, -0.3, -0.55, 0.6), lw=(0, 0, 0), feet=air(0.6, 1.0), legs=TUCK, air=True),
      flip=-360, ease="linear", mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("hero", shape="beast", species="horse", anchor="front", dist=6, size=26, strike=0.2, dur=4.0,
             color="main", color2="accent"),
          FX("pillar", anchor="feet", radius=8, height=140, dur=1.0, color="second"),
          FX("burst", anchor="root", size=6.0, count=55, dur=1.4, color="second", motif="petal"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=4.0, count=3, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.18, S(lt=(4, 0, 0), lt_p=(0, 2.0, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.8, 0.4, -0.2, 0.9), rw=(0, 0, 0),
              L=(-0.8, 0.4, -0.2, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.4), legs=STAR_AIR, air=True), ease="out",
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="second")]),
    K(0.2, planted(S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.8, 0.0, -0.3, 0.92),
                     rw=(0, 0, 0), L=(-0.8, 0.0, -0.3, 0.92), lw=(0, 0, 0), feet=wide(1.0))), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=16, dur=0.6, width=1.8, color="second")]),
    # a courtly bow: the right hand sweeps from his heart out wide
    K(0.35, planted(S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(-0.3, 0.05, -0.6, 0.45),
                      rw=(0, 0, 0), L=(-0.5, -0.6, 0.2, 0.8), lw=(0, 0, 0), feet=stand(0.6))), ease="inout"),
    K(0.45, planted(S(lt=(-36, 0, 0), lt_p=(0, -0.45, 0), ut=(-12, 0, 0), head=(-4, 0, 0), R=(0.8, -0.35, -0.3, 0.95),
                      rw=(0, 0, 0), L=(-0.45, -0.5, 0.5, 0.85), lw=(0, 0, 0), feet=lunge("L", 0.9))), ease="inout",
      hold=0.55,
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.8, color="second", motif="petal")]),
    # one playful frog hop, just for old times' sake
    K(0.3, planted(FROG), ease="inout", hold=0.1),
    K(0.16, S(lt_p=(0, 1.4, 0), **_HOP_UP), ease="inout"),
    K(0.14, S(lt_p=(0, 0.9, 0), **_HOP_DOWN), ease="inout"),
    K(0.08, planted(FROG), ease="in", fx=[FX("ring", anchor="feet", radius=8, dur=0.45, width=1.2, color="second"),
                                 FX("burst", anchor="feet", size=1.8, count=16, dur=0.7, color="second",
                                    motif="leaf")]),
    # and up into en garde
    K(0.4, planted(GARDE), ease="inout", hold=0.55,
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=1.0, color="accent", motif="star")]),
    K(0.38, END, ease="inout"),
], end_rest=False, notes="Seated swaying in the carriage, stands and waves, a somersault leap as the white horse charges (swap), a "
         "courtly bow, one frog hop, en garde.")



# =========================================================================================== v5 extras
# The Prince's M1 chain (form: played while the curse is broken): four gold-hilted rapier thrusts at 11 studs, the
# last pushing 8 studs (into a wall: wall-splat). The rapier is mimed in the right hand.
RAPIER1 = Extra("Rapier1", Clip([
    K(0.1, S(lt=(-2, 30, 0), lt_p=(0, -0.55, 0), ut=(2, 26, 0), head=(0, -48, 0), R=(0.25, 0.12, -0.6, 0.7),
             rw=(0, 0, 0), L=(-0.6, 0.55, 0.35, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.1))),
    K(0.08, S(lt=(-10, 32, 0), lt_p=(0, -0.7, 0), ut=(-2, 30, 0), head=(4, -52, 0), R=(0.05, 0.08, -1, 1),
              rw=(0, 0, 0), L=(-0.65, 0.5, 0.4, 0.85), lw=(0, 0, 0), feet=lunge("R", 1.5)),
      snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[snd("rapier")],
      fx=[FX("beam", anchor="hand_r", length=11, width=1.0, dur=0.22, color="main"),
          FX("burst", anchor="front", dist=10, size=1.0, count=8, dur=0.35, color="accent", motif="spark")]),
    K(0.16, S(lt=(-6, 30, 0), lt_p=(0, -0.62, 0), ut=(0, 28, 0), head=(2, -50, 0), R=(0.12, 0.1, -0.9, 0.9),
              rw=(0, 0, 0), L=(-0.62, 0.52, 0.38, 0.82), lw=(0, 0, 0), feet=lunge("R", 1.35)), hold=0.08),
], notes="Prince M1 1: a quick straight extension of the rapier from en garde."),
    role="form", strike=strike("line", knock="back", power=2, reach=11, width=4))

RAPIER2 = Extra("Rapier2", Clip([
    # a moulinet: the blade circles up over his head...
    K(0.11, S(lt=(2, 18, 0), lt_p=(0, -0.5, 0), ut=(6, 14, 0), head=(-10, -30, 0), R=(0.35, 0.9, -0.1, 0.9),
              rw=(0, 0, 0), L=(-0.6, -0.2, 0.4, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.1))),
    # ...and cuts down diagonally across them
    K(0.08, S(lt=(-16, 38, 0), lt_p=(0, -0.68, 0), ut=(-6, 36, 0), head=(6, -40, 0), R=(-0.3, -0.35, -0.85, 1),
              rw=(0, 0, 0), L=(-0.7, 0.3, 0.5, 0.9), lw=(0, 0, 0), feet=lunge("R", 1.4)),
      snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.1", sfx=[snd("rapier")],
      fx=[FX("slash", anchor="root", radius=11, arc=120, tilt=60, spin=-1, width=0.8, dur=0.22, color="main",
             particles=True)]),
    K(0.16, S(lt=(-12, 34, 0), lt_p=(0, -0.62, 0), ut=(-4, 32, 0), head=(4, -38, 0), R=(-0.25, -0.4, -0.75, 0.95),
              rw=(0, 0, 0), L=(-0.68, 0.32, 0.48, 0.88), lw=(0, 0, 0), feet=lunge("R", 1.35)), hold=0.08),
], notes="Prince M1 2: a moulinet, the blade circling up over his head and cutting down diagonally across."),
    role="form", strike=strike("cone", knock="back", power=2, reach=11, angle=70))

RAPIER3 = Extra("Rapier3", Clip([
    # coiled, the blade tucked across his chest...
    K(0.1, S(lt=(-4, -14, 0), lt_p=(0, -0.5, 0), ut=(0, -22, 0), head=(4, 20, 0), R=(-0.4, 0.1, -0.5, 0.6),
             rw=(0, 0, 0), L=(-0.5, -0.4, 0.2, 0.7), lw=(0, 0, 0), feet=stand(0.7))),
    # ...he spins on his toes with the blade held out flat, a full-circle cut
    K(0.24, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(0, 0, 0), R=(0.95, 0.15, -0.2, 1),
              rw=(0, 0, 0), L=(-0.6, -0.3, 0.2, 0.75), lw=(0, 0, 0), feet=tiptoe(0.5)), spin=360,
      hitstop=0.07, hit=(-0.1, 0.04), mark="ComboWindow@+0.1", sfx=[snd("rapier", -0.12)],
      fx=[FX("slash", anchor="root", radius=11, arc=360, tilt=2, spin=1, width=1.0, dur=0.3, color="main",
             particles=True, delay=-0.18)]),
    # and settles back into en garde, point forward
    K(0.16, S(lt=(-6, 28, 0), lt_p=(0, -0.6, 0), ut=(0, 26, 0), head=(2, -48, 0), R=(0.12, 0.1, -0.9, 0.9),
              rw=(0, 0, 0), L=(-0.6, 0.55, 0.35, 0.8), lw=(0, 0, 0), feet=lunge("R", 1.2)), ease="out", hold=0.1),
], notes="Prince M1 3: coiled, he spins on his toes with the blade held out flat for a full-circle cut."),
    role="form", strike=strike("circle", knock="back", power=2, radius=11))

RAPIER4 = Extra("Rapier4", Clip([
    # a balestra: a little hop forward with the blade drawn back to his chest...
    K(0.12, S(lt=(-4, 26, 0), lt_p=(0, 0.45, 0), ut=(2, 24, 0), head=(-2, -44, 0), R=(0.2, 0.15, -0.45, 0.6),
              rw=(0, 0, 0), L=(-0.6, 0.55, 0.35, 0.8), lw=(0, 0, 0), feet=air(0.5, 0.4), air=True), ease="inout",
      mark="VFX_Hop"),
    # ...landing into the fullest lunge: the blade drives through and pushes them 8 studs
    K(0.08, S(lt=(-16, 34, 0), lt_p=(0, -0.9, 0), ut=(-6, 30, 0), head=(8, -56, 0), R=(0.05, 0.05, -1, 1),
              rw=(0, 0, 0), L=(-0.75, -0.2, 0.65, 1), lw=(0, 0, 0), feet=lunge("R", 1.9)),
      ease="in", snap=0.2, hitstop=0.1, hit=True, mark=["Land", "ComboWindow@+0.1"], sfx=[snd("rapier")],
      fx=[FX("beam", anchor="hand_r", length=14, width=2.0, dur=0.3, color="main"),
          FX("cone", anchor="front", dist=1, length=12, angle=30, dur=0.4, color="main"),
          FX("ring", anchor="front", dist=10, radius=5, dur=0.4, width=1.2, color="accent"),
          FX("shake", intensity=0.3, dur=0.2)]),
    K(0.2, S(lt=(-12, 32, 0), lt_p=(0, -0.85, 0), ut=(-4, 28, 0), head=(6, -52, 0), R=(0.08, 0.05, -0.95, 0.95),
             rw=(0, 0, 0), L=(-0.72, -0.15, 0.6, 0.95), lw=(0, 0, 0), feet=lunge("R", 1.85)), hold=0.12),
], notes="Prince M1 4: a balestra hop forward into the fullest lunge, pushing 8 studs (into a wall: wall-splat)."),
    role="form", strike=strike("line", knock="back", power=8, reach=11, width=5), motion=dash("VFX_Hop", "Land", 3))

# Signature outcome: knocked into a wall, or the golden ball caught after it bonked an enemy: the curse breaks. Squashed
# flat, he unfurls to his full height as the Prince while every band Henry still wears snaps for joy.
CURSE_BREAKS = Extra("CurseBreaks", Clip([
    K(0.1, tweak(FROG, lt=(-34, 0, 0), lt_p=(0, -1.25, 0), head=(36, 0, 0)), snap=0.15, sfx=[snd("curse_break")],
      fx=[FX("flash", intensity=0.4, dur=0.2, color="core"),
          FX("burst", anchor="root", size=2.4, count=20, dur=0.8, color="second", motif="star")]),
    K(0.36, S(lt=(10, 0, 0), lt_p=(0, 0.1, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.65, 0.6, -0.2, 0.9),
              rw=(0, 0, 0), L=(-0.65, 0.6, -0.2, 0.9), lw=(0, 0, 0), feet=tiptoe(0.6)), ease="inout",
      snap=0.1, mark=["ModelSwap", "VFX_Transform"], hold=0.15, tremble=0.8,
      sfx=[snd("band_snap"), snd("band_snap", 0.15), snd("band_snap", 0.3)],
      fx=[FX("pillar", anchor="feet", radius=6, height=90, dur=0.8, color="second"),
          FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="accent"),
          FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="accent", delay=0.15),
          FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="accent", delay=0.3),
          FX("burst", anchor="root", size=4.0, count=36, dur=1.2, color="second", motif="star")]),
    K(0.24, SALUTE_UP, ease="inout", hold=0.1),
    K(0.14, SALUTE_DOWN, snap=0.12,
      fx=[FX("slash", anchor="root", radius=7, arc=150, tilt=80, spin=-1, width=0.8, dur=0.25, color="main")]),
    K(0.3, GARDE, ease="inout", hold=0.25),
], notes="Signature: the curse breaks; squashed flat, he unfurls to full height as the Prince (ModelSwap) while "
         "Henry's bands snap one after another, a rapier salute, en garde."), role="outcome")

# Signature outcome: the Prince's 14 s run out and the curse returns: he looks at his hands in dismay and puffs back
# into a frog with a sheepish croak.
CURSE_RETURNS = Extra("CurseReturns", Clip([
    K(0.22, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), head=(26, 0, 0), R=(0.3, -0.05, -0.6, 0.45),
              rw=(0, 0, 60), L=(-0.3, -0.05, -0.6, 0.45), lw=(0, 0, -60), feet=stand(0.65)), ease="inout",
      hold=0.2, tremble=0.6),
    K(0.14, tweak(FROG, lt=(-20, 0, 0), head=(16, 0, 0)), ease="in", mark="ModelSwap", sfx=[snd("curse_return")],
      fx=[FX("burst", anchor="root", size=3.0, count=30, dur=1.0, color="second", motif="smoke"),
          FX("burst", anchor="root", size=2.0, count=16, dur=0.8, color="main", motif="leaf")]),
    K(0.24, tweak(FROG, lt=(-18, 0, -8), head=(20, 0, -16)), ease="inout", hold=0.25),
    K(0.2, FROG, ease="inout", hold=0.15),
], notes="Signature: the curse returns; he looks at his hands in dismay and puffs back into a frog with a sheepish "
         "head tilt."), role="outcome")

KIT = Kit("The Frog Prince", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[RAPIER1, RAPIER2, RAPIER3, RAPIER4, CURSE_BREAKS, CURSE_RETURNS])
