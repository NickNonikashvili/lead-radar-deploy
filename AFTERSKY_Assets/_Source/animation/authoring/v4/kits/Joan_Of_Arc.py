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
        K(0.14, S(lt=(4, -32, 0), lt_p=(0, -0.45, 0), ut=(4, -18, 0), R=(0.8, 0.2, 0.3, 0.85), aim=(0.75, 0.3, 0.55),
                  feet=wide(0.9))),
        K(0.11, S(lt=(-10, 44, 0), lt_p=(0, -0.72, 0), ut=(-2, 14, 0), R=(-0.6, 0.2, -0.75, 1), aim=(-0.9, 0.15, -0.35),
                  feet=wide(1.1)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=220, tilt=6, spin=1, width=2.2, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=1.6, count=16, dur=0.5, color="second", motif="petal")]),
        K(0.18, S(lt=(-6, 36, 0), lt_p=(0, -0.6, 0), ut=(0, 10, 0), R=(-0.55, 0.3, -0.6, 0.95), aim=(-0.8, 0.4, -0.3),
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
Z = Move(
    tap=Clip([
        # she raises the standard and listens, eyes up, the silk lifting
        K(0.35, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(18, 0, 0), R=(0.3, 0.75, -0.2, 0.9),
                  aim=(0, 1, 0.05), feet=tiptoe(0.5)), ease="inout", label="gather", hold=0.35, tremble=0.8,
          fx=[FX("charge", anchor="tip", size=2.6, dur=0.6, color="accent"),
              FX("rays", anchor="feet", radius=20, count=7, height=120, dur=1.6, color="second")]),
        # the banner leans back over her right shoulder...
        K(0.16, S(lt=(6, -34, 0), lt_p=(0, -0.35, 0), ut=(6, -10, 0), R=(0.55, 0.7, 0.3, 0.9), aim=(0.45, 0.6, 0.65),
                  feet=lunge("L", 1.1)), label="release"),
        # ...and unfurls in a great diagonal sweep down across the front: first hit
        K(0.12, S(lt=(-20, 40, 0), lt_p=(0, -0.85, 0), ut=(-8, 14, 0), R=(-0.4, -0.2, -0.85, 1), aim=(-0.7, -0.4, -0.6),
                  feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.13, hit=True,
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=40, spin=-1, width=4.0, dur=0.4, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=8, size=2.6, count=26, dur=0.7, color="second", motif="petal"),
              FX("shake", intensity=0.35, dur=0.25)]),
        # the backhand drag: low across to the right, then hauled in toward her - the flag's tip pulls them in
        K(0.13, S(lt=(-14, -40, 0), lt_p=(0, -0.8, 0), ut=(-4, -16, 0), R=(0.75, -0.2, -0.45, 1), aim=(0.85, -0.15, -0.5),
                  feet=wide(1.1)),
          snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=18, arc=200, tilt=-14, spin=1, width=3.6, dur=0.4, color="main",
                 particles=True),
              FX("tether", anchor="front", dist=18, width=1.4, dur=0.6, color="accent")]),
        K(0.2, S(lt=(8, -14, 0), lt_p=(0, -0.55, 0), ut=(10, -6, 0), R=(0.45, -0.05, 0.2, 0.62), aim=(0.4, 0.3, -0.85),
                 feet=lunge("R", 1.1)), ease="inout",
          fx=[FX("burst", anchor="front", dist=5, size=2.0, count=18, dur=0.6, color="accent", motif="star")]),
        # a twirl: the standard spun flat over her head as she turns once
        K(0.36, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), R=(0.3, 0.9, -0.15, 0.92), aim=(1, 0.15, 0.1),
                  feet=stand(0.7)), spin=-360,
          fx=[FX("cyclone", anchor="root", radius=12, height=12, dur=0.8, color="main", delay=-0.3),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.0, color="second", motif="petal", delay=-0.2)]),
        # planted upright beside her, free hand on her hip, while the petals come down
        K(0.25, S(lt=(2, 10, 0), lt_p=(0, -0.3, 0), ut=(4, 4, 0), head=(6, 0, 0), R=(0.35, -0.35, -0.35, 0.72),
                  aim=(0, 1, 0.0), one_hand=True, L=(-0.6, -0.45, 0.15, 0.5), feet=stand(0.75)),
          ease="in", hold=0.55,
          fx=[FX("ring", anchor="feet", radius=10, width=1.2, dur=0.6, color="accent"),
              FX("burst", anchor="root", size=4.0, count=32, dur=1.8, color="second", motif="petal")]),
    ], notes="Raises the standard to listen, unfurls it diagonally, drags back across, twirls it overhead, plants it."),
    strike=strike("cone", knock="pull", power=8, reach=18, angle=120),
    hold_fx=[FX("rays", anchor="feet", radius=14, count=7, height=100, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== X: All Is Yours, Go In!
X = Move(
    tap=Clip([
        # she thrusts the standard up at the wall: "watch the fringe"
        K(0.28, S(lt=(-10, 10, 0), lt_p=(0, -0.45, 0), ut=(-4, 4, 0), head=(6, 0, 0), R=(0.3, 0.5, -0.8, 1),
                  aim=(0, 0.6, -0.8), one_hand=True, L=(-0.5, -0.2, 0.3, 0.7), feet=lunge("L", 1.2)),
          label="gather", hold=0.25, tremble=1.2,
          fx=[FX("charge", anchor="tip", size=2.2, dur=0.45, color="second")]),
        # couched like a lance under her arm, body tipped forward
        K(0.14, S(lt=(-28, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), R=(0.45, -0.25, 0.05, 0.62), aim=(0, -0.04, -1),
                  one_hand=True, L=(-0.3, 0.15, -0.9, 0.7),
                  feet={"R": (0.55, -0.9, 0.45, -15), "L": (-0.55, 0.85, 0.1, 30)}),
          mark="VFX_Dash", label="release",
          fx=[FX("trail", anchor="root", dur=0.9, width=2.6, afterimages=6, color="main")]),
        # running strides
        K(0.15, S(lt=(-30, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), R=(0.45, -0.25, 0.05, 0.62), aim=(0, -0.04, -1),
                  one_hand=True, L=(-0.4, -0.3, 0.6, 0.7),
                  feet={"L": (-0.55, -0.95, 0.5, -15), "R": (0.55, 0.85, 0.1, 30)}), ease="linear"),
        K(0.15, S(lt=(-32, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), R=(0.45, -0.25, 0.05, 0.62), aim=(0, -0.04, -1),
                  one_hand=True, L=(-0.3, 0.2, -0.9, 0.7),
                  feet={"R": (0.55, -0.95, 0.5, -15), "L": (-0.55, 0.85, 0.1, 30)}), ease="linear",
          fx=[FX("burst", anchor="feet", size=1.2, count=12, dur=0.4, color="accent", motif="star")]),
        # the lance hit: driven home on a long lunge...
        K(0.08, S(lt=(-34, 0, 0), lt_p=(0, -0.85, 0), ut=(-8, 0, 0), R=(0.3, -0.1, -0.95, 1), aim=(0, 0.02, -1),
                  one_hand=True, L=(-0.5, -0.2, 0.5, 0.75), feet=lunge("L", 1.9)),
          snap=0.2, hitstop=0.14, hit=True, mark="Impact",
          fx=[FX("burst", anchor="front", dist=6, size=3.0, count=30, dur=0.7, color="second", motif="star"),
              FX("flash", intensity=0.25, dur=0.1, color="accent"),
              FX("shake", intensity=0.45, dur=0.25)]),
        # ...then wrenched up: the target launches, the fringe flares gold
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), R=(0.25, 0.85, -0.45, 1), aim=(0, 0.9, -0.4),
                 one_hand=True, L=(-0.6, -0.1, 0.3, 0.75), feet=lunge("L", 1.5)),
          snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=11, arc=160, tilt=88, spin=-1, width=2.2, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=3.0, count=34, dur=0.9, color="accent", motif="star"),
              FX("ring", anchor="feet", radius=25, width=1.6, dur=0.7, color="second")]),
        # "All is yours - go in!": standard planted, free arm flung out toward the wall
        K(0.22, S(lt=(-6, -20, 0), lt_p=(0, -0.55, 0), ut=(6, -16, 0), head=(4, 0, 0), R=(0.45, -0.35, -0.3, 0.75),
                  aim=(0, 1, 0.05), one_hand=True, L=(-0.15, 0.4, -1, 1), feet=lunge("L", 1.35)),
          ease="out", hold=0.6, tremble=0.6,
          fx=[FX("burst", anchor="hand_l", size=2.2, count=22, dur=1.2, color="accent", motif="star"),
              FX("aura", anchor="root", size=1.5, dur=2.0, color="second")]),
    ], notes="Points the standard at the wall, couches it, three running strides, the lance hit, a launch, 'Go in!'"),
    strike=strike("line", knock="up", power=9, reach=22, width=8),
    motion=dash("VFX_Dash", "Impact", 22),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="hands", dist=25, width=0.7, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== C: The Bolt at Les Tourelles
C = Move(
    tap=Clip([
        # struck: she reels back hunched, the standard sagging, her free hand clutching her right shoulder
        K(0.18, S(lt=(-14, -20, 6), lt_p=(0, -0.7, 0), ut=(-16, -10, 8), head=(-6, 10, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.3, -0.5, -0.8), one_hand=True, L=(1, 0.2, -0.35, 0.95), feet=wide(0.95, 0.2)),
          ease="out", hitstop=0.1,
          fx=[FX("burst", anchor="head", size=1.4, count=12, dur=0.4, color="second", motif="drop")]),
        # she grips the bolt and strains, trembling
        K(0.25, S(lt=(-8, -28, 4), lt_p=(0, -0.8, 0), ut=(-10, -16, 6), head=(-10, 16, 0), R=(0.45, -0.55, -0.2, 0.85),
                  aim=(0.3, -0.5, -0.8), one_hand=True, L=(0.95, 0.35, -0.3, 0.92), feet=wide(0.95, 0.2)),
          ease="inout", label="gather", hold=0.4, tremble=1.8,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.6, color="main")]),
        # the wrench: torn out and flung high, she arches - light and lily petals pour from the wound, healing her
        K(0.1, S(lt=(10, 20, 0), lt_p=(0, -0.35, 0), ut=(14, 14, 0), head=(14, 0, 0), R=(0.5, -0.4, -0.3, 0.8),
                 aim=(0, 1, -0.1), one_hand=True, L=(-0.55, 0.85, -0.1, 1), feet=stand(0.75)),
          snap=0.2, hitstop=0.12, label="release",
          fx=[FX("burst", anchor="hand_l", size=3.0, count=36, dur=1.0, color="core", motif="petal"),
              FX("pillar", anchor="feet", radius=4, height=40, dur=0.7, color="main"),
              FX("flash", intensity=0.3, dur=0.15, color="core"),
              FX("ring", anchor="feet", radius=15, width=1.2, dur=0.6, color="second")]),
        # the throw is cocked behind her head, standard braced forward in her right hand
        K(0.22, S(lt=(8, 45, 0), lt_p=(0, -0.5, 0), ut=(8, 14, 0), R=(0.2, -0.3, -0.85, 0.78), aim=(0, 1, -0.1),
                  one_hand=True, L=(-0.4, 0.55, 0.75, 0.95), feet=lunge("R", 1.3)), hold=0.12, tremble=1.4),
        # hurled 50 studs: a sky-blue streak that rings as it pierces
        K(0.09, S(lt=(-24, -30, 0), lt_p=(0, -0.8, 0), ut=(-10, -16, 0), R=(0.6, -0.4, 0.1, 0.8), aim=(0, 1, 0.1),
                  one_hand=True, L=(0.0, 0.05, -1, 1), feet=lunge("R", 1.8)),
          snap=0.22, hitstop=0.12, hit=True, mark="Release",
          fx=[FX("projectile", anchor="hand_l", size=3.4, range=50, speed=210, trail=True, impact=True, color="main"),
              FX("beam", anchor="hand_l", length=50, width=3.5, dur=0.45, color="second"),
              FX("burst", anchor="hand_l", size=2.0, count=20, dur=0.6, color="second", motif="petal"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # held follow-through, then upright again with the hand pressed to the dressed wound
        K(0.12, S(lt=(-28, -34, 0), lt_p=(0, -0.85, 0), ut=(-12, -18, 0), R=(0.6, -0.4, 0.1, 0.8), aim=(0, 1, 0.1),
                  one_hand=True, L=(0.05, -0.1, -1, 1), feet=lunge("R", 1.85)), hold=0.25),
        K(0.35, S(lt=(2, -6, 0), lt_p=(0, -0.3, 0), ut=(4, -4, 0), head=(6, 0, 0), R=(0.35, -0.35, -0.35, 0.72),
                  aim=(0, 1, 0.0), one_hand=True, L=(0.95, 0.3, -0.35, 0.9), feet=stand(0.7)),
          ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="second", motif="petal")]),
    ], notes="Struck and hunched, she wrenches the bolt out of her shoulder, heals in petals, hurls it left-handed."),
    strike=strike("line", knock="none", power=8, reach=50, width=5, at="Release"),
    hold_fx=[FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_l", size=1.8, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Bells of Orleans
_PULL_UP = S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.2, 0.55, -0.7, 0.88),
             aim=(0, 1, -0.05), feet=wide(0.85))
_PULL_DOWN = S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(-4, 0, 0), R=(0.2, -0.5, -0.65, 0.88),
               aim=(0, 1, -0.05), feet=wide(1.0))


def _toll(n):
    return [FX("ring", anchor="feet", radius=35, width=2.6, count=2, dur=0.9, color="second"),
            FX("burst", anchor="tip", size=2.4, count=20, dur=0.7, color="main", motif="leaf"),
            FX("shake", intensity=0.25 + 0.05 * n, dur=0.25)]


V = Move(
    tap=Clip([
        # the standard lifted high overhead on her toes: a ring of gold bells appears
        K(0.35, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(18, 0, 0), R=(0.2, 0.9, -0.25, 0.95),
                  aim=(0, 1, -0.1), feet=tiptoe(0.55)), ease="inout", label="gather", hold=0.35, tremble=1.0,
          fx=[FX("hero", shape="emblem", species="halo", anchor="feet", dist=0, size=30, strike=0.45, dur=4.0,
                 color="main", color2="second"),
              FX("charge", anchor="tip", size=3.0, dur=0.6, color="main")]),
        # planted: driven down into the earth from a crouch - the first toll and the dome
        K(0.12, _PULL_DOWN, ease="in", hitstop=0.12, hit=True, label="release",
          fx=[FX("zone", anchor="feet", radius=35, dome=True, dur=3.2, color="second"),
              FX("cracks", anchor="feet", radius=10, dur=1.4, color="main")] + _toll(0)),
        # rung like a bell rope: up the pole, haul down - three more tolls
        K(0.3, _PULL_UP, ease="inout"),
        K(0.12, _PULL_DOWN, ease="in", hitstop=0.1, hold=0.18, hit=True, fx=_toll(1)),
        K(0.3, _PULL_UP, ease="inout"),
        K(0.12, _PULL_DOWN, ease="in", hitstop=0.1, hold=0.18, hit=True, fx=_toll(2)),
        K(0.3, tweak(_PULL_UP, lt_p=(0, 0.15, 0), feet=tiptoe(0.6)), ease="inout"),
        K(0.12, tweak(_PULL_DOWN, lt=(-24, 0, 0)), ease="in", hitstop=0.14, hit=True,
          fx=_toll(3) + [FX("flash", intensity=0.25, dur=0.12, color="core")]),
        # she rises beside the standard while lilies bloom round her allies
        K(0.35, S(lt=(4, 12, 0), lt_p=(0, -0.3, 0), ut=(6, 6, 0), head=(8, 0, 0), R=(0.3, -0.2, -0.55, 0.72),
                  aim=(0, 1, -0.02), one_hand=True, L=(-0.85, 0.25, -0.3, 0.9), feet=stand(0.75)),
          ease="inout", hold=0.5,
          fx=[FX("burst", anchor="feet", size=4.0, count=30, dur=1.8, color="accent", motif="petal")]),
    ], notes="Lifts the standard to the bells, plants it, rings it like a bell rope three more times; four tolls."),
    strike=strike("circle", knock="back", power=8, radius=35),
    hold_fx=[FX("zone", anchor="feet", radius=20, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: Crowned at Reims
_HIGH = S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(16, 0, 0), R=(0.15, 0.95, -0.2, 0.95), aim=(0, 1, 0.0),
          feet=stand(0.75))


def _beams(n0, dists):
    return [FX("pillar", anchor="front", dist=d, radius=6, height=150, dur=0.8, sky=True,
               color=("main", "second", "accent")[(n0 + i) % 3], delay=0.25 * i) for i, d in enumerate(dists)]


F = Move(
    tap=Clip([
        # she kneels beside the standard, both hands on the pole, head bowed: the rose window draws itself
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -1.3, 0), ut=(-4, 0, 0), head=(-18, 0, 0), R=(0.3, -0.2, -0.55, 0.65),
                 aim=(0, 1, 0.04), feet=kneel("R")), ease="inout", label="gather", hold=1.1, tremble=0.5,
          fx=[FX("darken", intensity=0.45, dur=7.5),
              FX("field", anchor="feet", radius=55, dur=6.5, color="main"),
              FX("hero", shape="emblem", species="sigil", anchor="feet", dist=0, size=55, strike=1.6, dur=5.5,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=55, width=2.0, dur=1.2, color="accent")]),
        # she rises and lifts the standard straight up: the window lifts into the sky
        K(0.6, _HIGH, ease="inout", label="release", mark="SuperArmorStart",
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.2, color="accent"),
              FX("lift", anchor="feet", radius=40, count=34, dur=1.6, color="second"),
              FX("flash", intensity=0.3, dur=0.2, color="core")]),
        # twelve beams spiral down while she waves the banner in great arcs and turns beneath them
        K(0.4, S(lt=(6, 26, 0), lt_p=(0, -0.3, 0), ut=(8, 10, 0), head=(12, 0, 0), R=(-0.4, 0.85, -0.2, 0.95),
                 aim=(-0.7, 0.7, 0.0), feet=stand(0.8)), ease="inout", hit=True,
          fx=_beams(0, (10, 22, 34, 18))),
        K(0.4, S(lt=(6, -26, 0), lt_p=(0, -0.3, 0), ut=(8, -10, 0), head=(12, 0, 0), R=(0.6, 0.75, -0.2, 0.95),
                 aim=(0.7, 0.7, 0.0), feet=stand(0.8)), ease="inout", hit=True,
          fx=_beams(1, (28, 8, 40, 14))),
        K(0.9, tweak(_HIGH, aim=(0.2, 1, 0.1)), spin=-360, hit=(-0.6, 0.0),
          fx=[FX("cyclone", anchor="root", radius=16, height=14, dur=1.0, color="second", delay=-0.7),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.4, color="accent", motif="shard", delay=-0.5)]
          + _beams(2, (30, 12, 46, 24))),
        # the last beam: the banner comes down to point at them and catches fire
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), R=(0.25, 0.9, 0.2, 0.92), aim=(0, 0.6, 0.8),
                 feet=lunge("L", 1.1)), ease="inout", hold=0.15, tremble=1.4),
        K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), R=(0.2, 0.05, -1, 1), aim=(0, 0.05, -1),
                  feet=lunge("L", 1.8)),
          ease="in", hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("pillar", anchor="front", dist=20, radius=14, height=160, dur=1.0, sky=True, color="core"),
              FX("burst", anchor="front", dist=20, size=8.0, count=50, dur=1.2, color="accent", motif="star"),
              FX("ring", anchor="front", dist=20, radius=30, width=4.0, count=2, dur=1.0, color="main"),
              FX("aura", anchor="tip", size=2.4, dur=3.0, color="accent"),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("shake", intensity=1.1, dur=0.8)]),
        # crowned: the burning standard upright, her hand on her heart, chin high
        K(0.45, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(6, 4, 0), head=(10, 0, 0), R=(0.35, -0.2, -0.5, 0.72),
                  aim=(0, 1, -0.02), one_hand=True, L=(0.95, 0.2, -0.45, 0.85), feet=stand(0.7)),
          ease="inout", hold=0.9, mark="SuperArmorEnd",
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="shard"),
              FX("zone", anchor="feet", radius=20, dur=2.0, color="accent")]),
    ], notes="Kneels as the rose window draws itself, lifts it to the sky, waves and turns under twelve beams, the last ignites."),
    strike=strike("circle", knock="up", power=8, radius=55),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.6, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== Awakening: The Heart That Would Not Burn
AWAKEN = Clip([
    # prayer: the standard leaned on her shoulder, her free hand over her heart, eyes on the sky
    K(0.6, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(16, 0, 0), R=(0.25, -0.15, -0.55, 0.55),
             aim=(0.2, 1, 0.35), one_hand=True, L=(0.95, 0.15, -0.45, 0.85), feet=stand(0.55)), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.45, dur=8.5), FX("aura", anchor="root", size=1.4, dur=1.8, color="second")]),
    # the flames rise round her: she sinks to one knee, curled over her heart, trembling
    K(0.7, S(lt=(-18, 0, 0), lt_p=(0, -1.3, 0), ut=(-16, 0, 0), head=(-14, 0, 0), R=(0.35, -0.3, -0.5, 0.7),
             aim=(0.15, 1, 0.2), one_hand=True, L=(0.9, 0.05, -0.5, 0.75), feet=kneel("L")),
      ease="inout", hold=0.9, tremble=1.4,
      fx=[FX("pillar", anchor="feet", radius=7, height=60, dur=1.6, color="second"),
          FX("aura", anchor="root", size=2.0, dur=1.6, color="second"),
          FX("charge", anchor="root", size=3.6, dur=1.6, color="accent")]),
    # the heart will not burn: she rises arching back, arms flung wide, the ember blazing through her breastplate
    K(0.22, S(lt=(14, 0, 0), lt_p=(0, 0.2, 0), ut=(16, 0, 0), head=(20, 0, 0), R=(0.85, 0.45, -0.15, 1),
              aim=(0.5, 0.85, 0.0), one_hand=True, L=(-0.85, 0.45, -0.15, 1), feet=tiptoe(0.6)),
      snap=0.2, hitstop=0.2, mark=["ModelSwap", "VFX_Awaken"],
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

KIT = Kit("Joan of Arc", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="The standard is a flag first: always lifted toward the sky.")
