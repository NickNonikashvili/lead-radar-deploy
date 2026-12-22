"""Joan of Arc (Historical Valor, the white standard on its pole in the right hand): Voices and Faith.

She fights upright and bright: the standard is a flag first and a spear second, always lifted toward the sky.
  M1   standard-spear: a high thrust off the left foot, a pivoting thrust, a wide flag sweep, a scooping rising lift.
  Z    Jhesus Maria: raises the standard to listen, a diagonal unfurl, a backhand drag, an overhead twirl, planted.
  X    All Is Yours, Go In!: points at the wall, couches the pole, three running strides, the lance hit, "Go in!".
  C    The Bolt at Les Tourelles: struck and hunched, wrenches the bolt from her shoulder, hurls it left-handed.
  V    The Bells of Orleans: lifts the standard to the bells, plants it, rings it like a bell rope three more times.
  F    Crowned at Reims: kneels as the rose window draws itself, lifts it to the sky, waves and turns under twelve beams.
  Awaken  The Heart That Would Not Burn: prayer, sinks into the flames, rises with her heart alight, floats, plants.
"""
from powers_v4_lib import *  # noqa: F401,F403

J = "joan_of_arc/"

# ---- her ready stance: upright, standard angled high in front of her so the flag flies over her head -----------------
READY = S(lt=(-2, 15, 0), lt_p=(0, -0.35, 0), ut=(2, 5, 0), R=(0.45, -0.2, -0.4, 0.7), aim=(-0.1, 0.55, -0.85),
          feet=lunge("R", 0.9))

# =========================================================================================== M1: standard-spear string
M1 = [
    # 1. a high, square two-handed thrust at the chest off the left foot
    Clip([
        K(0.13, S(lt=(2, 26, 0), lt_p=(0, -0.4, 0), ut=(2, 8, 0), R=(0.5, 0.05, 0.5, 0.72), aim=(0, 0.06, -1),
                  feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-14, -14, 0), lt_p=(0, -0.62, 0), ut=(-6, -8, 0), R=(0.15, 0.1, -1, 1), aim=(0, 0.04, -1),
                  feet=lunge("L", 1.5)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("cone", anchor="front", length=11, angle=16, dur=0.22, color="main"),
              FX("burst", anchor="front", dist=10, size=1.0, count=10, dur=0.35, color="second", motif="petal")]),
        K(0.16, S(lt=(-8, -8, 0), lt_p=(0, -0.52, 0), ut=(-2, -4, 0), R=(0.3, 0.05, -0.75, 0.88), aim=(0, 0.1, -1),
                  feet=lunge("L", 1.4)), hold=0.08),
    ], notes="A high square thrust at the chest off the left foot."),
    # 2. a full pivot on the right foot, the pole carried round flat, and a second thrust at the end of the turn
    Clip([
        K(0.1, S(lt=(-4, 30, 0), lt_p=(0, -0.5, 0), ut=(0, 10, 0), R=(0.6, -0.1, 0.2, 0.7), aim=(0.6, 0.0, -0.8),
                 feet=wide(0.8))),
        K(0.24, S(lt=(-16, 6, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), R=(0.2, -0.05, -1, 1), aim=(0, 0.12, -1),
                  feet=lunge("R", 1.5)), spin=-360, hit=(-0.04, 0.1), mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=300, tilt=6, spin=-1, width=1.0, dur=0.26, color="main",
                 delay=-0.2),
              FX("burst", anchor="front", dist=10, size=1.0, count=10, dur=0.35, color="accent", motif="star")]),
        K(0.08, S(lt=(-18, 6, 0), lt_p=(0, -0.74, 0), ut=(-8, 0, 0), R=(0.2, 0.0, -1, 1), aim=(0, 0.1, -1),
                  feet=lunge("R", 1.55)), hitstop=0.06),
        K(0.16, S(lt=(-8, 10, 0), lt_p=(0, -0.55, 0), ut=(-2, 4, 0), R=(0.35, -0.05, -0.7, 0.85), aim=(0, 0.25, -1),
                  feet=lunge("R", 1.4)), hold=0.06),
    ], notes="A pivot on the spot with the pole flat, finishing in a thrust off the right foot."),
    # 3. the flag sweep: pole hauled to her right, then the silk swept wide across the front (push 4)
    Clip([
        K(0.14, S(lt=(4, -16, 0), lt_p=(0, -0.5, 0), ut=(4, -32, 0), R=(0.8, 0.2, 0.3, 0.85), aim=(0.75, 0.3, 0.55),
                  feet=wide(1.0))),
        K(0.11, S(lt=(-10, 20, 0), lt_p=(0, -0.64, 0), ut=(-2, 34, 0), R=(-0.6, 0.2, -0.75, 1), aim=(-0.9, 0.15, -0.35),
                  feet=wide(1.05)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=[J + "silk_unfurl"],
          fx=[FX("slash", anchor="root", radius=10, arc=220, tilt=6, spin=1, width=2.2, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=1.6, count=16, dur=0.5, color="second", motif="petal")]),
        K(0.18, S(lt=(-6, 18, 0), lt_p=(0, -0.58, 0), ut=(0, 26, 0), R=(-0.55, 0.3, -0.6, 0.95), aim=(-0.8, 0.4, -0.3),
                  feet=wide(1.05)), hold=0.08),
    ], notes="The pole hauled to the right, then the flag swept wide right-to-left across the front."),
    # 4. the rising pole lift: scoop low under the target, then lift it to the sky on her toes (pop 5)
    Clip([
        K(0.15, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), R=(0.35, -0.6, -0.45, 0.95), aim=(0, -0.35, -1),
                  feet=lunge("L", 1.4)), hold=0.05, tremble=1.2),
        K(0.1, S(lt=(14, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(10, 0, 0), R=(0.2, 0.9, -0.3, 1),
                 aim=(0, 1, -0.15), feet=tiptoe(0.55)),
          snap=0.22, hitstop=0.12, hit=True,
          fx=[FX("slash", anchor="root", radius=11, arc=170, tilt=86, spin=-1, width=2.0, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=2.0, count=22, dur=0.6, color="second", motif="petal"),
              FX("pillar", anchor="front", dist=6, radius=3, height=30, dur=0.5, color="accent"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.25, 0.85, -0.25, 0.95),
                 aim=(0, 1, -0.05), feet=stand(0.6)), hold=0.25),
    ], notes="A low scoop under the target, then the standard lifted to the sky on her toes; banner held high."),
]

# =========================================================================================== Z: Jhesus Maria
# The hold, listening (Z_Charge): the standard raised, eyes on the sky, up to 2 s; a saint speaks at once.
LISTEN = S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(18, 0, 0), R=(0.3, 0.75, -0.2, 0.9), aim=(0, 1, 0.05),
           feet=tiptoe(0.5))
PLANTED = S(lt=(2, 10, 0), lt_p=(0, -0.3, 0), ut=(4, 4, 0), head=(6, 0, 0), R=(0.35, -0.35, -0.35, 0.72),
            aim=(0, 1, 0.0), one_hand=True, L=(-0.6, -0.45, 0.15, 0.5), feet=stand(0.75))


def _plant_tail(note):
    return [
        Tail(note),
        # a twirl: the standard spun flat over her head as she turns once
        K(0.34, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), R=(0.3, 0.9, -0.15, 0.92), aim=(1, 0.15, 0.1),
                  feet=stand(0.7)), spin=-360,
          fx=[FX("cyclone", anchor="root", radius=12, height=12, dur=0.7, color="main", delay=-0.3),
              FX("burst", anchor="root", size=3.0, count=26, dur=1.0, color="second", motif="petal", delay=-0.2)]),
        # planted upright beside her, free hand on her hip, while the petals come down
        K(0.22, PLANTED, ease="in", hold=0.35,
          fx=[FX("ring", anchor="feet", radius=10, width=1.2, dur=0.6, color="accent"),
              FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="second", motif="petal")]),
    ]


Z = Move(
    tap=Clip([
        # she lifts the standard and glances to the sky: the silk rising (the tell)
        K(0.2, LISTEN, ease="inout", label="gather", hold=0.05, tremble=0.8, sfx=[J + "listen"],
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, color="accent"),
              FX("rays", anchor="feet", radius=16, count=7, height=100, dur=0.8, color="second")]),
        # the banner leans back over her right shoulder...
        K(0.14, S(lt=(6, -34, 0), lt_p=(0, -0.35, 0), ut=(6, -10, 0), R=(0.55, 0.7, 0.3, 0.9), aim=(0.45, 0.6, 0.65),
                  feet=lunge("L", 1.1)), label="release", sfx=[J + "silk_unfurl"]),
        # ...and unfurls in a great diagonal sweep down across the front: first hit
        K(0.12, S(lt=(-16, 30, 0), lt_p=(0, -0.72, 0), ut=(-8, 24, 0), R=(-0.4, -0.2, -0.85, 1),
                  aim=(-0.7, -0.4, -0.6), feet=lunge("L", 1.55)),
          snap=0.1, hitstop=0.12, hit=(0.0, 0.08),
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=40, spin=-1, width=4.0, dur=0.4, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=2.6, count=26, dur=0.7, color="second", motif="petal"),
              FX("shake", intensity=0.35, dur=0.25)]),
        # the backhand drag: low across to the right, the flag's tip hauling them 6 studs in
        K(0.13, S(lt=(-14, -24, 0), lt_p=(0, -0.74, 0), ut=(-4, -30, 0), R=(0.75, -0.2, -0.45, 1),
                  aim=(0.85, -0.15, -0.5), feet=lunge("L", 1.55)),
          snap=0.15, hitstop=0.1, hit=(0.0, 0.08),
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=-14, spin=1, width=3.6, dur=0.4, color="main",
                 particles=True),
              FX("tether", anchor="front", dist=18, width=1.4, dur=0.6, color="accent")]),
        K(0.16, S(lt=(8, -14, 0), lt_p=(0, -0.55, 0), ut=(10, -6, 0), R=(0.45, -0.05, 0.2, 0.62),
                  aim=(0.4, 0.3, -0.85), feet=lunge("R", 1.1)), ease="inout", hold=0.06,
          fx=[FX("burst", anchor="front", dist=5, size=2.0, count=18, dur=0.6, color="accent", motif="star")]),
    ] + _plant_tail("The standard twirled flat over her head as she turns once, then planted upright, hand on hip."),
        notes="Glances to the sky, unfurls the standard diagonally, drags back across (stage 1, 1.0 s); tail: the "
              "twirl and the plant."),
    variants={"Heard": Move(tap=Clip([
        # Heard: the standard wound far back to her right, a choir-bright chord...
        K(0.16, S(lt=(4, -40, 0), lt_p=(0, -0.45, 0), ut=(4, -14, 0), head=(10, 0, 0), R=(0.7, 0.35, 0.4, 0.9),
                  aim=(0.8, 0.25, 0.5), feet=lunge("L", 1.2)), ease="inout", hold=0.04, tremble=1.2,
          sfx=[J + "heard"],
          fx=[FX("ring", anchor="head", radius=2.0, width=0.5, dur=0.6, color="accent"),
              FX("charge", anchor="tip", size=2.4, dur=0.3, color="accent")]),
        # ...and a full 360 spin with the silk flat at waist height: everyone around her launched 6 studs
        K(0.3, S(lt=(-14, 30, 0), lt_p=(0, -0.72, 0), ut=(-4, 12, 0), R=(-0.5, 0.05, -0.8, 1),
                 aim=(-0.8, 0.1, -0.55), feet=wide(1.15)), spin=-360,
          tier="Heavy", hitstop=0.16, hit=(-0.2, 0.06), payoff=True, sfx=[J + "silk_unfurl"],
          fx=[FX("slash", anchor="root", radius=18, arc=360, tilt=6, spin=-1, width=4.2, dur=0.45, color="main",
                 particles=True, delay=-0.2),
              FX("cyclone", anchor="root", radius=18, height=10, dur=0.6, color="second", delay=-0.15),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.0, color="second", motif="petal"),
              FX("shake", intensity=0.45, dur=0.3)]),
        # the standard swept up to the sky after them
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.2, 0.9, -0.3, 1),
                  aim=(0, 1, -0.15), feet=stand(0.7)), ease="out", hold=0.1),
        Tail("Planted upright beside her, hand on hip, the petals coming down."),
        K(0.25, PLANTED, ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="second", motif="petal")]),
    ], notes="Heard: the standard wound back, then a full 360 spin that launches everyone around her 6 studs."),
        strike=strike("circle", knock="up", power=8, radius=18, launch=6))},
    selector="heard", tap_variant="Plain",
    strike=strike("cone", knock="pull", power=8, reach=18, angle=120, pull=6),
    hold_fx=[FX("rays", anchor="feet", radius=14, count=7, height=100, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== X: All Is Yours, Go In!
POINT = S(lt=(-10, 10, 0), lt_p=(0, -0.45, 0), ut=(-4, 4, 0), head=(6, 0, 0), R=(0.3, 0.5, -0.8, 1),
          aim=(0, 0.6, -0.8), one_hand=True, L=(-0.5, -0.2, 0.3, 0.7), feet=lunge("L", 1.2))
_COUCH = dict(R=(0.45, -0.25, 0.05, 0.62), aim=(0, -0.04, -1), one_hand=True)
# The hold: a gold scaling ladder leant on the wall or enemy, run up in 0.5 s, then a 20-stud banner-first dive into a
# 14-stud slam that knocks down.
X_LADDER = Clip([
    K(0, POINT),
    # the ladder of glowing gold timber swings up against the target
    K(0.15, S(lt=(-6, 14, 0), lt_p=(0, -0.5, 0), ut=(0, 10, 0), head=(10, 0, 0), R=(0.45, -0.25, 0.05, 0.62),
              aim=(0, 0.2, -1), one_hand=True, L=(-0.15, 0.55, -0.9, 1), feet=lunge("L", 1.3)),
      ease="out", mark="VFX_Ladder", sfx=[J + "ladder"],
      fx=[FX("tether", anchor="hand_l", dist=25, width=1.6, dur=1.0, color="accent"),
          FX("burst", anchor="front", dist=25, size=2.0, count=18, dur=0.6, color="accent", motif="star")]),
    # up the rungs: three climbing strides in 0.5 s
    K(0.17, S(lt=(-20, 0, 0), lt_p=(0, 1.0, 0), ut=(-6, 0, 0), L=(-0.25, 0.7, -0.6, 0.8),
              feet=air(0.45, 0.9), air=True, **_COUCH), ease="inout", mark="VFX_Dash",
      fx=[FX("trail", anchor="root", dur=0.6, width=2.0, afterimages=4, color="main")]),
    K(0.17, S(lt=(-20, 0, 0), lt_p=(0, 2.2, 0), ut=(-6, 0, 0), L=(-0.25, 0.9, -0.5, 0.8),
              feet=air(0.45, -0.9), air=True, **_COUCH), ease="inout"),
    # at the top, crouched on the last rung, the standard lifted for the dive
    K(0.16, S(lt=(-10, 0, 0), lt_p=(0, 3.2, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(0.3, 0.85, 0.3, 0.95),
              aim=(0, 0.6, -0.8), one_hand=True, L=(-0.6, 0.3, -0.4, 0.8), legs=TUCK, feet=air(0.45, 0.5),
              air=True), ease="out", hold=0.06, tremble=1.0),
    # the dive, banner-first, 20 studs further
    K(0.28, S(lt=(-40, 0, 0), lt_p=(0, 1.8, 0), ut=(-12, 0, 0), R=(0.25, 0.1, -1, 1), aim=(0, -0.55, -0.85),
              one_hand=True, L=(-0.6, 0.2, 0.4, 0.8), feet=air(0.45, 0.6), air=True), ease="in",
      fx=[FX("trail", anchor="root", dur=0.4, width=2.8, afterimages=5, color="main")]),
    # THE SLAM: the standard driven down, 14 studs knocked flat
    K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), R=(0.2, -0.3, -0.9, 1), aim=(0, -0.75, -0.65),
             one_hand=True, L=(-0.55, -0.2, 0.3, 0.8), feet=lunge("L", 1.6)),
      ease="in", tier="Heavy", hitstop=0.18, hit=(0.0, 0.08), mark=["Impact", "Land"], sfx=[J + "fringe_flare"],
      fx=[FX("ring", anchor="feet", radius=14, width=2.4, dur=0.6, color="main"),
          FX("burst", anchor="feet", size=3.4, count=36, dur=0.9, color="accent", motif="star"),
          FX("cracks", anchor="feet", radius=10, dur=1.2, color="second"),
          FX("shake", intensity=0.6, dur=0.35)]),
    K(0.3, S(lt=(-6, 8, 0), lt_p=(0, -0.5, 0), ut=(4, 4, 0), head=(6, 0, 0), R=(0.3, 0.6, -0.6, 0.9),
             aim=(0, 1, -0.1), one_hand=True, L=(-0.6, -0.3, 0.2, 0.6), feet=lunge("L", 1.3)), ease="inout",
      hold=0.35),
], notes="X hold: the gold ladder swung up against the target, run up in 0.5 s, a banner-first dive 20 studs on, "
         "the 14-stud slam.")

X = Move(
    tap=Clip([
        # she thrusts the standard up at the wall (the tell, with a trumpet note)
        K(0.18, POINT, label="gather", hold=0.08, tremble=1.2, sfx=[J + "trumpet"],
          fx=[FX("charge", anchor="tip", size=2.2, dur=0.3, color="second")]),
        # couched like a lance under her arm, body tipped forward
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), L=(-0.3, 0.15, -0.9, 0.7),
                  feet={"R": (0.5, -0.8, 0.4, -15), "L": (-0.5, 0.75, 0.2, 15)}, **_COUCH),
          mark="VFX_Dash", label="release",
          fx=[FX("trail", anchor="root", dur=0.7, width=2.6, afterimages=6, color="main")]),
        # running strides
        K(0.13, S(lt=(-30, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), L=(-0.4, -0.3, 0.6, 0.7),
                  feet={"L": (-0.5, -0.85, 0.45, -15), "R": (0.5, 0.8, 0.2, 15)}, **_COUCH), ease="linear"),
        K(0.13, S(lt=(-32, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), L=(-0.3, 0.2, -0.9, 0.7),
                  feet={"R": (0.5, -0.85, 0.45, -15), "L": (-0.5, 0.8, 0.2, 15)}, **_COUCH), ease="linear",
          fx=[FX("burst", anchor="feet", size=1.2, count=12, dur=0.4, color="accent", motif="star")]),
        # the lance hit: driven home on a long lunge...
        K(0.08, S(lt=(-32, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), R=(0.3, -0.1, -0.95, 1), aim=(0, 0.02, -1),
                  one_hand=True, L=(-0.5, -0.2, 0.5, 0.75), feet=lunge("L", 1.8)),
          snap=0.2, hitstop=0.12, hit=(0.0, 0.06), mark="Impact",
          fx=[FX("burst", anchor="front", dist=6, size=3.0, count=30, dur=0.7, color="second", motif="star"),
              FX("flash", intensity=0.25, dur=0.1, color="accent"),
              FX("shake", intensity=0.45, dur=0.25)]),
        # ...then wrenched up: the target launches 7 studs, the fringe flares gold
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), R=(0.25, 0.85, -0.45, 1), aim=(0, 0.9, -0.4),
                 one_hand=True, L=(-0.6, -0.1, 0.3, 0.75), feet=lunge("L", 1.5)),
          snap=0.15, tier="Heavy", hitstop=0.16, hit=(0.0, 0.08), sfx=[J + "fringe_flare"],
          fx=[FX("slash", anchor="root", radius=11, arc=160, tilt=88, spin=-1, width=2.2, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=3.0, count=34, dur=0.9, color="accent", motif="star"),
              FX("ring", anchor="feet", radius=25, width=1.6, dur=0.7, color="second")]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), R=(0.3, 0.75, -0.5, 0.95), aim=(0, 0.85, -0.45),
                  one_hand=True, L=(-0.55, -0.15, 0.25, 0.75), feet=lunge("L", 1.45)), ease="inout", hold=0.04),
        Tail("All is yours, go in!: the standard upright, her free arm flung out toward the wall."),
        K(0.22, S(lt=(-6, -20, 0), lt_p=(0, -0.55, 0), ut=(6, -16, 0), head=(4, 0, 0), R=(0.45, -0.35, -0.3, 0.75),
                  aim=(0, 1, 0.05), one_hand=True, L=(-0.15, 0.4, -1, 1), feet=lunge("L", 1.35)),
          ease="out", hold=0.45, tremble=0.6,
          fx=[FX("burst", anchor="hand_l", size=2.2, count=22, dur=1.2, color="accent", motif="star"),
              FX("aura", anchor="root", size=1.5, dur=2.0, color="second")]),
        K(0.25, READY, ease="inout"),
    ], notes="Points the standard at the wall (trumpet), couches it, two running strides 22 studs, the lance hit and "
             "the launching wrench (stage 1, 1.1 s); tail: 'Go in!'"),
    release=X_LADDER,
    strike=strike("line", knock="up", power=9, reach=22, width=8, launch=7),
    motion=dash("VFX_Dash", "Impact", 22),
    # the hold: up the ladder (up to 25 studs) and a 20-stud dive into a 14-stud slam that knocks down
    release_strike=strike("circle", knock="down", power=12, at="Impact", radius=14, knockdown=0.8),
    release_motion=leap("VFX_Dash", "Impact", 45, 12),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="hands", dist=25, width=0.7, dur=0.4, loop=True, color="accent")],
)


# =========================================================================================== C: The Bolt at Les Tourelles
COCKED = S(lt=(8, 45, 0), lt_p=(0, -0.5, 0), ut=(8, 14, 0), R=(0.2, -0.3, -0.85, 0.78), aim=(0, 1, -0.1),
           one_hand=True, L=(-0.4, 0.55, 0.75, 0.95), feet=lunge("R", 1.3))
C = Move(
    tap=Clip([
        # struck: she reels back hunched, the standard sagging, her free hand clutching her right shoulder
        K(0.15, S(lt=(-14, -20, 6), lt_p=(0, -0.7, 0), ut=(-16, -10, 8), head=(-6, 10, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.3, -0.5, -0.8), one_hand=True, L=(1, 0.2, -0.35, 0.95), feet=wide(0.95, 0.2)), ease="out",
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=0.4, color="second", motif="drop")]),
        # she grips the bolt and strains, trembling (the tell)
        K(0.2, S(lt=(-8, -28, 4), lt_p=(0, -0.8, 0), ut=(-10, -16, 6), head=(-10, 16, 0), R=(0.45, -0.55, -0.2, 0.85),
                 aim=(0.3, -0.5, -0.8), one_hand=True, L=(0.95, 0.35, -0.3, 0.92), feet=wide(0.95, 0.2)),
          ease="inout", label="gather", hold=0.15, tremble=1.8, sfx=[J + "bolt_wrench"],
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.4, color="main")]),
        # the wrench: torn out and flung high, she arches - light and lily petals pour out, cleansing and healing her,
        # and the burst shoves anyone at arm's length off her
        K(0.1, S(lt=(10, 20, 0), lt_p=(0, -0.35, 0), ut=(14, 14, 0), head=(14, 0, 0), R=(0.5, -0.4, -0.3, 0.8),
                 aim=(0, 1, -0.1), one_hand=True, L=(-0.55, 0.85, -0.1, 1), feet=stand(0.75)),
          snap=0.2, hitstop=0.06, hit=(0.0, 0.05), label="release",
          fx=[FX("burst", anchor="hand_l", size=3.0, count=36, dur=1.0, color="core", motif="petal"),
              FX("pillar", anchor="feet", radius=4, height=40, dur=0.7, color="main"),
              FX("flash", intensity=0.3, dur=0.15, color="core"),
              FX("ring", anchor="feet", radius=6, width=1.2, dur=0.5, color="second")]),
        # the throw cocked behind her head, standard braced forward: ready
        K(0.2, COCKED, ease="inout", hold=0.1, tremble=1.2),
        Cut("Hurl", window=0.8,
            strike=strike("line", knock="none", power=8, reach=50, width=5, at="Release", stagger=0.4),
            notes="Recast within 0.8 s: aim and hurl the bolt 50 studs, piercing one enemy per Faith. Not recast: "
                  "she lets it fall as a lily and 20% of the cooldown comes back."),
        # hurled 50 studs: a sky-blue streak that rings as it pierces
        K(0.09, S(lt=(-24, -30, 0), lt_p=(0, -0.8, 0), ut=(-10, -16, 0), R=(0.6, -0.4, 0.1, 0.8), aim=(0, 1, 0.1),
                  one_hand=True, L=(0.0, 0.05, -1, 1), feet=lunge("R", 1.8)),
          snap=0.22, hitstop=0.12, hit=True, mark="Release", sfx=[J + "bolt_ring"],
          fx=[FX("projectile", anchor="hand_l", size=3.4, range=50, speed=210, trail=True, impact=True, color="main"),
              FX("beam", anchor="hand_l", length=50, width=3.5, dur=0.45, color="second"),
              FX("burst", anchor="hand_l", size=2.0, count=20, dur=0.6, color="second", motif="petal"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.12, S(lt=(-28, -34, 0), lt_p=(0, -0.85, 0), ut=(-12, -18, 0), R=(0.6, -0.4, 0.1, 0.8), aim=(0, 1, 0.1),
                  one_hand=True, L=(0.05, -0.1, -1, 1), feet=lunge("R", 1.85)), hold=0.12),
        Tail("Upright again, her free hand pressed to the dressed wound, petals drifting."),
        K(0.35, S(lt=(2, -6, 0), lt_p=(0, -0.3, 0), ut=(4, -4, 0), head=(6, 0, 0), R=(0.35, -0.35, -0.35, 0.72),
                  aim=(0, 1, 0.0), one_hand=True, L=(0.95, 0.3, -0.35, 0.9), feet=stand(0.7)),
          ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="second", motif="petal")]),
    ], notes="Struck and hunched, she wrenches the bolt from her shoulder in petals and light, cleansed and healed, "
             "and cocks it (stage 1, 0.95 s); recast: Hurl, 50 studs; tail: hand on the wound."),
    # stage 1: the petal burst only shoves her free - a harmless window (the heal and cleanse are its effect)
    strike=strike("circle", knock="back", power=0, radius=6, damage=False, note="the petal burst"),
    # the hold's release wrenches and throws at once (+1 tier if she was hit during the hold): only the hurl, at its
    # Release marker, deals damage - the petal burst's window before it is left out of the times
    release_strike=strike("line", knock="none", power=10, at="Release", times=[0.0], reach=50, width=5, stagger=0.4,
                          plus_tier_if_hit=True),
    hold_fx=[FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Bells of Orleans
_PULL_UP = S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.2, 0.55, -0.7, 0.88),
             aim=(0, 1, -0.05), feet=wide(0.85))
_PULL_DOWN = S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(-4, 0, 0), R=(0.2, -0.5, -0.65, 0.88),
               aim=(0, 1, -0.05), feet=wide(1.0))
_BELLS_UP = S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(18, 0, 0), R=(0.2, 0.9, -0.25, 0.95),
              aim=(0, 1, -0.1), feet=tiptoe(0.55))


def _toll(n):
    return [FX("ring", anchor="feet", radius=35, width=2.6, count=2, dur=0.9, color="second"),
            FX("burst", anchor="tip", size=2.4, count=20, dur=0.7, color="main", motif="leaf"),
            FX("shake", intensity=0.25 + 0.05 * n, dur=0.25)]


V = Move(
    tap=Clip([
        # the standard lifted high overhead on her toes: a ring of gold bells appears (the 0.8 s warning)
        K(0.35, _BELLS_UP, ease="inout", label="gather", hold=0.33, tremble=1.0, sfx=[J + "bells_appear"],
          fx=[FX("hero", shape="emblem", species="halo", anchor="feet", dist=0, size=30, strike=0.45, dur=4.0,
                 color="main", color2="second"),
              FX("charge", anchor="tip", size=3.0, dur=0.6, color="main")]),
        # planted at 0.8 s: driven down into the earth from a crouch - the first toll and the dome
        K(0.12, _PULL_DOWN, ease="in", hitstop=0.12, hit=(0.0, 0.08), label="release", sfx=[J + "toll"],
          fx=[FX("zone", anchor="feet", radius=35, dome=True, dur=3.2, color="second"),
              FX("cracks", anchor="feet", radius=10, dur=1.4, color="main")] + _toll(0)),
        K(0.14, tweak(_PULL_DOWN, lt_p=(0, -0.9, 0), ut=(-8, 0, 0)), ease="inout", hold=0.06),
        Cut("Ring On", window=0.5, reoffer=3.0,
            notes="Recast within 0.5 s to stay and ring the standard like a bell rope, or come back to it while the "
                  "dome stands (3 s in all): three more tolls, 0.75 s apart (six in all when Heard). Not recast: "
                  "one toll, the standard fades and 20% of the cooldown comes back."),
        # rung like a bell rope: up the pole, haul down - three more tolls, 0.75 s apart
        K(0.43, _PULL_UP, ease="inout"),
        K(0.12, _PULL_DOWN, ease="in", hitstop=0.1, hold=0.23, hit=(0.0, 0.08), sfx=[J + "toll"], fx=_toll(1)),
        K(0.4, _PULL_UP, ease="inout"),
        K(0.12, _PULL_DOWN, ease="in", hitstop=0.1, hold=0.23, hit=(0.0, 0.08), sfx=[J + "toll"], fx=_toll(2)),
        K(0.4, tweak(_PULL_UP, lt_p=(0, 0.15, 0), feet=tiptoe(0.6)), ease="inout"),
        K(0.12, tweak(_PULL_DOWN, lt=(-24, 0, 0)), ease="in", hitstop=0.14, hit=(0.0, 0.08), hold=0.1,
          sfx=[J + "toll"], fx=_toll(3) + [FX("flash", intensity=0.25, dur=0.12, color="core")]),
        Tail("She rises beside the standard while lilies bloom round her allies."),
        K(0.35, S(lt=(4, 12, 0), lt_p=(0, -0.3, 0), ut=(6, 6, 0), head=(8, 0, 0), R=(0.3, -0.2, -0.55, 0.72),
                  aim=(0, 1, -0.02), one_hand=True, L=(-0.85, 0.25, -0.3, 0.9), feet=stand(0.75)),
          ease="inout", hold=0.4,
          fx=[FX("burst", anchor="feet", size=4.0, count=30, dur=1.8, color="accent", motif="petal")]),
    ], notes="Lifts the standard to the bells and plants it at 0.8 s, the first toll (stage 1, 1.0 s); recast: Ring "
             "On, rung like a bell rope three more times; tail: lilies bloom."),
    strike=strike("circle", knock="back", power=8, radius=35),
    # the hold, the Siege Lifts: one great toll that throws every enemy inside 30 studs out of the dome
    release_strike=strike("circle", knock="back", power=30, at="Impact", radius=30, eject=True),
    hold_fx=[FX("zone", anchor="feet", radius=20, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.6, dur=0.4, loop=True, color="main")],
)

# The hold, The Siege Lifts: every bell at once after a 1.4 s windup, one great toll that throws everyone 30 studs.
V.release = Clip([
    K(0, _BELLS_UP),
    K(0.45, tweak(_BELLS_UP, lt=(12, 0, 0), ut=(14, 0, 0), head=(22, 0, 0), R=(0.15, 0.95, -0.15, 0.98),
                  feet=tiptoe(0.65)), ease="inout", hold=0.15, tremble=2.2, sfx=[J + "great_toll"],
      fx=[FX("charge", anchor="tip", size=4.0, dur=0.6, color="core")]),
    K(0.14, tweak(_PULL_DOWN, lt=(-26, 0, 0), lt_p=(0, -1.05, 0), ut=(-14, 0, 0)), ease="in",
      tier="Heavy", hitstop=0.22, hit=(0.0, 0.1), mark="Impact",
      fx=[FX("ring", anchor="feet", radius=35, width=4.0, count=4, dur=1.1, color="second"),
          FX("zone", anchor="feet", radius=35, dome=True, dur=1.2, color="main"),
          FX("burst", anchor="tip", size=5.0, count=50, dur=1.0, color="main", motif="leaf"),
          FX("flash", intensity=0.5, dur=0.2, color="core"),
          FX("shake", intensity=0.8, dur=0.5)]),
    K(0.2, tweak(_PULL_DOWN, lt_p=(0, -0.9, 0)), ease="inout", hold=0.15, tremble=1.0),
    K(0.35, S(lt=(4, 12, 0), lt_p=(0, -0.3, 0), ut=(6, 6, 0), head=(8, 0, 0), R=(0.3, -0.2, -0.55, 0.72),
              aim=(0, 1, -0.02), one_hand=True, L=(-0.85, 0.25, -0.3, 0.9), feet=stand(0.75)), ease="inout",
      hold=0.35),
], notes="V hold, The Siege Lifts: the standard strained higher, then one great haul: every bell at once, 30 studs.")

# =========================================================================================== F: Crowned at Reims
_HIGH = S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(16, 0, 0), R=(0.15, 0.95, -0.2, 0.95), aim=(0, 1, 0.0),
          feet=stand(0.75))


def _beams(n0, dists):
    return [FX("pillar", anchor="front", dist=d, radius=6, height=150, dur=0.8, sky=True,
               color=("main", "second", "accent")[(n0 + i) % 3], delay=0.25 * i) for i, d in enumerate(dists)]


F = Move(
    tap=Clip([
        # she kneels beside the standard, both hands on the pole, head bowed: the rose window draws itself (1.2 s)
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -1.3, 0), ut=(-4, 0, 0), head=(-18, 0, 0), R=(0.3, -0.2, -0.55, 0.65),
                 aim=(0, 1, 0.04), feet=kneel("R")), ease="inout", label="gather", hold=0.7, tremble=0.5,
          sfx=[J + "rose_window"],
          fx=[FX("darken", intensity=0.45, dur=7.0),
              FX("field", anchor="feet", radius=55, dur=6.0, color="main"),
              FX("hero", shape="emblem", species="sigil", anchor="feet", dist=0, size=55, strike=1.2, dur=5.0,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=55, width=2.0, dur=1.2, color="accent")]),
        # she rises and lifts the standard straight up: the window lifts into the sky
        K(0.5, _HIGH, ease="inout", label="release", mark="SuperArmorStart", sfx=[J + "organ"],
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.2, color="accent"),
              FX("lift", anchor="feet", radius=40, count=34, dur=1.6, color="second"),
              FX("flash", intensity=0.3, dur=0.2, color="core")]),
        # eleven beams spiral down while she waves the banner in great arcs and turns beneath them
        K(0.4, S(lt=(6, 26, 0), lt_p=(0, -0.3, 0), ut=(8, 10, 0), head=(12, 0, 0), R=(-0.4, 0.85, -0.2, 0.95),
                 aim=(-0.7, 0.7, 0.0), feet=stand(0.8)), ease="inout", hit=(0.0, 0.6), hitstop=0.05,
          sfx=[J + "beam_fall"], fx=_beams(0, (10, 22, 34, 18))),
        K(0.4, S(lt=(6, -26, 0), lt_p=(0, -0.3, 0), ut=(8, -10, 0), head=(12, 0, 0), R=(0.6, 0.75, -0.2, 0.95),
                 aim=(0.7, 0.7, 0.0), feet=stand(0.8)), ease="inout", hit=(0.0, 0.6), hitstop=0.05,
          sfx=[J + "beam_fall"], fx=_beams(1, (28, 8, 40, 14))),
        K(0.7, tweak(_HIGH, aim=(0.2, 1, 0.1)), spin=-360, hit=(-0.45, 0.1), hitstop=0.05,
          sfx=[SFX(J + "beam_fall", delay=-0.5)],
          fx=[FX("cyclone", anchor="root", radius=16, height=14, dur=1.0, color="second", delay=-0.6),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.4, color="accent", motif="shard", delay=-0.4)]
          + _beams(2, (30, 12, 46))),
        # the banner comes down to point: the twelfth beam waits on her
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), R=(0.25, 0.9, 0.2, 0.92), aim=(0, 0.6, 0.8),
                 feet=lunge("L", 1.1)), ease="inout", hold=0.05, tremble=1.4, mark="SuperArmorEnd@+0.04"),
        Cut("The Last Beam", window=1.0,
            strike=strike("circle", knock="up", power=12, at="Impact", radius=14, launch=8),
            notes="Recast within 1.0 s: point the banner and the twelfth beam falls where you aim, launching 8 "
                  "studs and setting her banner alight. Not recast: it falls on the centre when the window ends."),
        # the last beam: the banner thrust at them, and it catches fire
        K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), R=(0.2, 0.05, -1, 1), aim=(0, 0.05, -1),
                  feet=lunge("L", 1.8)),
          ease="in", hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"],
          sfx=[J + "crowning_bell", J + "banner_ignite"],
          fx=[FX("pillar", anchor="front", dist=20, radius=14, height=160, dur=1.0, sky=True, color="core"),
              FX("burst", anchor="front", dist=20, size=8.0, count=50, dur=1.2, color="accent", motif="star"),
              FX("ring", anchor="front", dist=20, radius=30, width=4.0, count=2, dur=1.0, color="main"),
              FX("aura", anchor="tip", size=2.4, dur=3.0, color="accent"),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -0.78, 0), ut=(-8, 0, 0), R=(0.22, 0.12, -0.98, 1), aim=(0, 0.1, -1),
                  feet=lunge("L", 1.75)), hold=0.08),
        Tail("Crowned: the burning standard upright, her hand on her heart, chin high."),
        K(0.45, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(6, 4, 0), head=(10, 0, 0), R=(0.35, -0.2, -0.5, 0.72),
                  aim=(0, 1, -0.02), one_hand=True, L=(0.95, 0.2, -0.45, 0.85), feet=stand(0.7)),
          ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="shard"),
              FX("zone", anchor="feet", radius=20, dur=2.0, color="accent")]),
    ], notes="Kneels 1.2 s as the rose window draws itself, lifts it to the sky, waves and turns under eleven beams "
             "(stage 1); recast: The Last Beam, aimed, which sets the banner alight; tail: crowned."),
    strike=strike("circle", knock="none", power=4, radius=55, stagger=0.3),
    # the hold: the rose window aimed anywhere within 60 studs instead of centred on her
    release_strike=strike("circle", knock="none", power=4, radius=55, stagger=0.3, aimed=True, range=60),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.6, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== Awakening: The Heart That Would Not Burn
AWAKEN = Clip([
    # prayer: the standard leaned on her shoulder, her free hand over her heart, eyes on the sky
    K(0.6, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(16, 0, 0), R=(0.25, -0.15, -0.55, 0.55),
             aim=(0.2, 1, 0.35), one_hand=True, L=(0.95, 0.15, -0.45, 0.85), feet=stand(0.55)), ease="inout", hold=0.8,
      sfx=[J + "saint_call"],
      fx=[FX("darken", intensity=0.45, dur=8.5), FX("aura", anchor="root", size=1.4, dur=1.8, color="second")]),
    # the flames rise round her: she sinks to one knee, curled over her heart, trembling
    K(0.7, S(lt=(-18, 0, 0), lt_p=(0, -1.3, 0), ut=(-16, 0, 0), head=(-14, 0, 0), R=(0.35, -0.3, -0.5, 0.7),
             aim=(0.15, 1, 0.2), one_hand=True, L=(0.9, 0.05, -0.5, 0.75), feet=kneel("L")),
      ease="inout", hold=0.9, tremble=1.4, sfx=[J + "banner_ignite"],
      fx=[FX("pillar", anchor="feet", radius=7, height=60, dur=1.6, color="second"),
          FX("aura", anchor="root", size=2.0, dur=1.6, color="second"),
          FX("charge", anchor="root", size=3.6, dur=1.6, color="accent")]),
    # the heart will not burn: she rises arching back, arms flung wide, the ember blazing through her breastplate
    K(0.22, S(lt=(14, 0, 0), lt_p=(0, 0.2, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.85, 0.45, -0.15, 1),
              aim=(0.5, 0.85, 0.0), one_hand=True, L=(-0.85, 0.45, -0.15, 1), feet=tiptoe(0.6)),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"], sfx=[J + "heart_ember", J + "payoff"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="wings", species="angel", anchor="feet", dist=0, size=30, strike=0.3, dur=4.0,
             color="main", color2="second"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="second", motif="ember"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=1.0, color="accent"),
          FX("shake", intensity=1.0, dur=0.7)]),
    # she floats up out of the fire with the standard raised, the banner alight
    K(0.8, S(lt=(6, 0, 0), lt_p=(0, 2.8, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.25, 0.95, -0.15, 0.95),
             aim=(0, 1, -0.05), one_hand=True, L=(-0.8, 0.2, -0.4, 0.9), feet=air(0.35, 0.2), legs=STAR_AIR,
             air=True), ease="inout", hold=0.8, tremble=0.8,
      fx=[FX("rays", anchor="feet", radius=26, count=8, height=150, dur=2.2, color="accent"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="second"),
          FX("burst", anchor="tip", size=3.0, count=30, dur=1.6, color="second", motif="ember")]),
    # she turns once in the air, the burning banner streaming
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, 3.0, 0), ut=(6, 0, 0), R=(0.6, 0.75, -0.2, 0.95), aim=(0.6, 0.75, 0.0),
             one_hand=True, L=(-0.85, 0.1, -0.3, 0.9), feet=air(0.4, 0.4), air=True), spin=360,
      fx=[FX("cyclone", anchor="root", radius=10, height=12, dur=0.7, color="second", delay=-0.3)]),
    # down: the standard planted with a ring of fire, hand on her heart
    K(0.45, S(lt=(-12, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), R=(0.3, -0.4, -0.55, 0.78), aim=(0.05, 1, -0.1),
              one_hand=True, L=(0.9, 0.1, -0.5, 0.8), feet=lunge("L", 1.2)), ease="in", mark="Land", hitstop=0.12,
      fx=[FX("ring", anchor="feet", radius=22, width=2.4, dur=0.8, color="second"),
          FX("burst", anchor="feet", size=3.0, count=26, dur=1.0, color="accent", motif="ember")]),
    K(0.4, S(lt=(-2, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(10, 0, 0), R=(0.3, -0.4, -0.55, 0.78),
             aim=(0.05, 1, -0.1), one_hand=True, L=(0.95, 0.2, -0.45, 0.85), feet=lunge("L", 1.0)), ease="inout",
      hold=0.8),
], notes="Prayer, sinks into the flames, rises with her heart alight under angel wings, floats, turns, lands planting.")

# =========================================================================================== v5 extras
# Hold M1, the flag guard: the butt planted, the standard spun round her so the silk sweeps a 10-stud circle.
_GUARD = dict(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(2, 0, 0), head=(4, 0, 0), feet=wide(1.0))
FLAG_GUARD = Extra("FlagGuard", Clip([
    K(0, S(R=(0.45, 0.65, -0.3, 0.88), aim=(0.75, 0.6, -0.1), **_GUARD), sfx=[J + "flag_spin"]),
    K(0.24, S(R=(0.05, 0.65, -0.6, 0.9), aim=(0.0, 0.6, -0.8), **_GUARD), ease="linear", hit=(0.0, 0.05),
      hitstop=0.04,
      fx=[FX("cyclone", anchor="root", radius=10, height=8, dur=0.5, color="main"),
          FX("burst", anchor="root", size=2.0, count=14, dur=0.5, color="second", motif="petal")]),
    K(0.24, S(R=(-0.4, 0.65, -0.3, 0.88), aim=(-0.75, 0.6, -0.1), **_GUARD), ease="linear"),
    K(0.24, S(R=(0.0, 0.75, 0.0, 0.8), aim=(0.0, 0.6, 0.75), **_GUARD), ease="linear"),
    K(0.24, S(R=(0.45, 0.65, -0.3, 0.88), aim=(0.75, 0.6, -0.1), **_GUARD), ease="linear"),
], loop=True, notes="Hold M1: the standard's butt planted, the silk spun round her in a 10-stud guard."), "m1_hold",
    strike=strike("circle", knock="back", power=3, radius=10))

# Signature tell, a saint speaks (upper body, over walking): her head lifts and turns as if to a voice at her
# shoulder, her free hand going to her heart; the halo above her takes the saint's colour.
SAINT_SPEAKS = Extra("SaintSpeaks", Clip([
    K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(10, -12, 0), head=(26, -36, 0), R=(0.45, -0.2, -0.4, 0.7),
             aim=(-0.1, 0.55, -0.85), one_hand=True, L=(0.8, 0.1, -0.5, 0.75), feet=stand(0.6)), ease="out",
      sfx=[J + "saint_call"],
      fx=[FX("ring", anchor="head", radius=1.6, width=0.4, dur=1.0, color="accent"),
          FX("burst", anchor="head", size=1.2, count=10, dur=0.8, color="second", motif="star")]),
    K(0.45, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(12, -14, 0), head=(30, -40, 0), R=(0.45, -0.2, -0.4, 0.7),
              aim=(-0.1, 0.55, -0.85), one_hand=True, L=(0.85, 0.12, -0.5, 0.72), feet=stand(0.6)), ease="inout",
      tremble=0.6),
    K(0.25, READY, ease="inout"),
], mask="upper", notes="When a saint names a move (upper body): she lifts her head to the voice at her shoulder, hand "
                       "to her heart, while the halo flares in the saint's colour."), "overlay")

# Signature tell, the banner ablaze at 5 Faith (upper body loop, over walking): the standard held high, the burning
# silk streaming, chin up.
_ABLAZE = dict(lt=(4, 0, 0), lt_p=(0, -0.2, 0), feet=stand(0.6), one_hand=True)
BANNER_ABLAZE = Extra("BannerAblaze", Clip([
    K(0, S(ut=(8, 0, 0), head=(10, 0, 0), R=(0.3, 0.95, -0.1, 0.95), aim=(0.15, 1, 0.2), L=(-0.6, -0.2, -0.45, 0.6),
           **_ABLAZE), fx=[FX("burst", anchor="tip", size=2.4, count=16, dur=1.2, color="accent", motif="ember")]),
    K(0.6, S(ut=(10, 6, 0), head=(12, -4, 0), R=(0.25, 0.95, -0.2, 0.95), aim=(0.05, 1, 0.3),
             L=(-0.62, -0.15, -0.5, 0.62), **_ABLAZE), ease="inout"),
    K(0.6, S(ut=(8, 0, 0), head=(10, 0, 0), R=(0.3, 0.95, -0.1, 0.95), aim=(0.15, 1, 0.2), L=(-0.6, -0.2, -0.45, 0.6),
             **_ABLAZE), ease="inout"),
], loop=True, mask="upper", notes="Banner ablaze (upper body loop): the standard held high with the silk burning, "
                                  "chin up."), "overlay")

# V: one pull of the bell rope (0.75 s), for the extra tolls when Heard (six) and Awakened (eight).
V_TOLL = Extra("Toll", Clip([
    K(0, _PULL_DOWN),
    K(0.4, _PULL_UP, ease="inout"),
    K(0.12, _PULL_DOWN, ease="in", hitstop=0.1, hit=(0.0, 0.08), hold=0.23, sfx=[J + "toll"], fx=_toll(1)),
], loop=True, notes="V: one more pull of the bell rope, a toll every 0.75 s (the Heard and Awakened extra tolls)."),
    "loop", key="V", strike=strike("circle", knock="back", power=8, radius=35))

KIT = Kit("Joan of Arc", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[FLAG_GUARD, SAINT_SPEAKS, BANNER_ABLAZE, V_TOLL],
          notes="v5: Z re-cut to the unfurl and the drag with a Heard variant (the 360 launch); X to the lance and the "
                "launch with the ladder as the hold; C with the Hurl recast; V with the Ring On recast and the great "
                "toll as the hold; F with The Last Beam recast; the flag guard, the saint's call, the burning banner "
                "and the toll loop.")
