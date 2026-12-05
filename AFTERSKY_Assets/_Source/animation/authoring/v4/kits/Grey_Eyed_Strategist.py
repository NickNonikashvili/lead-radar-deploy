"""The Grey-Eyed Strategist (God Tier, Valor; the spear in the right hand, the polished shield on the left forearm).

She fights as a hoplite: side-on, shield arm forward, the spear carried overhand above the shoulder. Every move is a
decision, not a flurry: a held read, then one exact strike. Every clip is its own scene:
  M1   five drill hits: a whirling one-handed thrust, a low thrust from behind the shield on a turn, a
       shoulder-led shield bash, a flat ankle sweep from a crouch, and a two-handed long lunge that pushes 10 studs.
  Z    She Guided the Spear Home: two fingers to her brow (the owl's eye), a flick of the silver glint, then her left
       hand traces the curving path the next blow will take while her spear points the way home.
  X    The Sky Trembled at Her Birth: curled small under a golden dome, she bursts out of it in the air with a war
       cry, arms flung wide, flies 25 studs spear-first, lands in a lunge and cries again from the ground.
  C    The Polished Shield: side-on behind the raised mirror shield (the guard window), she turns it outward so the
       move flies home as a silver echo, thrusts through the gap and resets her guard.
  V    The Horse Left at the Gates: three knocks of the spear butt on the floor, an open-armed presentation as the
       wooden horse rolls past, a raised fist held for the signal, and the spear dropped to open the hatch.
  F    Victory in Her Right Hand: the statue's pose, Victory lifted from her raised hand, three commanded dives in three
       directions, a crowning whirl of the spear overhead, and the final dive received on one knee.
  Awaken  Guardian of the City: kneeling on the ash, a palm on the ground; the olive shoot rises into her cupped hands,
       the tree grows as she stands and whirls, the crested helm flashes on (the change), and she takes her stance.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- recurring stances --------------------------------------------------------------------------------------------
# the hoplite guard: left shoulder and shield forward, spear overhand above the right shoulder, point at the enemy
HOPLITE = S(lt=(-6, -28, 0), lt_p=(0, -0.5, 0), ut=(0, -6, 0), head=(4, 24, 0),
            R=(0.5, 0.6, 0.3, 0.72), aim=(0.05, -0.15, -1), L=(0.05, 0.05, -0.9, 0.58), lw=(0, 70, 0),
            one_hand=True, feet=lunge("L", 1.1))

# =========================================================================================== M1: the spear-and-shield drill
M1 = [
    # 1. the whirling thrust: a full turn to her right with the spear drawn in close, then the shaft slides out
    #    through her hand to full length at shoulder height
    Clip([
        K(0.1, S(lt=(2, 20, 0), lt_p=(0, -0.35, 0), ut=(2, 10, 0), head=(0, -10, 0), R=(0.35, -0.2, 0.2, 0.55),
                 aim=(0.1, 0.9, 0.3), L=(0.2, 0.0, -0.5, 0.5), lw=(0, 70, 0), one_hand=True, feet=stand(0.55))),
        K(0.26, S(lt=(-4, -10, 0), lt_p=(0, -0.5, 0), ut=(-2, -6, 0), R=(0.3, -0.1, 0.25, 0.55), aim=(0.1, 0.9, 0.3),
                  L=(0.2, 0.05, -0.55, 0.5), lw=(0, 70, 0), one_hand=True, feet=stand(0.6)), spin=-360,
          fx=[FX("slash", anchor="root", radius=6, arc=330, tilt=80, spin=-1, width=0.8, dur=0.25, color="second",
                 delay=-0.22)]),
        K(0.07, S(lt=(-20, 46, 0), lt_p=(0, -0.75, 0), ut=(-6, 24, 0), head=(12, -40, 0), R=(-0.1, 0.12, -1, 1),
                  aim=(-0.05, 0.0, -1), L=(0.6, -0.1, 0.5, 0.7), lw=(0, 70, 0), one_hand=True, feet=lunge("R", 1.6)),
          snap=0.22, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="front", length=11, angle=18, dur=0.22, color="main"),
              FX("burst", anchor="tip", size=0.9, count=8, dur=0.3, color="accent", motif="glyph")]),
        K(0.16, S(lt=(-16, 40, 0), lt_p=(0, -0.7, 0), ut=(-4, 20, 0), head=(10, -36, 0), R=(-0.05, 0.1, -0.95, 0.95),
                  aim=(-0.05, 0.0, -1), L=(0.55, -0.15, 0.45, 0.7), lw=(0, 70, 0), one_hand=True,
                  feet=lunge("R", 1.55)), hold=0.1),
    ], notes="A full turn to the right with the spear drawn in, then a one-handed full-length thrust at shoulder height."),
    # 2. the hidden thrust: the spear drops to the hip and comes out low past the shield as she turns her hips in
    Clip([
        K(0.13, S(lt=(-8, -44, 0), lt_p=(0, -0.75, 0), ut=(-4, -14, 0), head=(8, 40, 0), R=(0.55, -0.4, 0.4, 0.75),
                  aim=(0, -0.1, -1), L=(0.2, 0.1, -0.85, 0.55), lw=(0, 70, 0), one_hand=True, feet=wide(1.05, 0.25))),
        K(0.08, S(lt=(-24, 26, 0), lt_p=(0, -1.0, 0), ut=(-8, 18, 0), head=(14, -26, 0), R=(0.05, -0.35, -1, 1),
                  aim=(0, -0.25, -1), L=(0.45, 0.15, -0.7, 0.55), lw=(0, 70, 0), one_hand=True, feet=wide(1.15, 0.45)),
          snap=0.22, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=90, tilt=-10, spin=1, width=0.9, dur=0.2, color="second"),
              FX("burst", anchor="tip", size=0.9, count=8, dur=0.3, color="main", motif="spark")]),
        K(0.16, S(lt=(-18, 20, 0), lt_p=(0, -0.9, 0), ut=(-6, 14, 0), head=(10, -20, 0), R=(0.1, -0.3, -0.95, 0.95),
                  aim=(0, -0.2, -1), L=(0.4, 0.1, -0.7, 0.55), lw=(0, 70, 0), one_hand=True, feet=wide(1.1, 0.4)),
          hold=0.1),
    ], notes="A low thrust out from behind the shield as the hips turn in, from a wide crouch."),
    # 3. the shield bash: spear cocked high behind, she drives the shield out with her whole shoulder (stagger)
    Clip([
        K(0.14, S(lt=(4, -50, 0), lt_p=(0, -0.5, 0), ut=(6, -20, 0), head=(-4, 48, 0), R=(0.6, 0.55, 0.55, 0.7),
                  aim=(0.1, 0.3, -1), L=(0.35, -0.05, -0.4, 0.45), lw=(0, 70, 0), one_hand=True, feet=stand(0.6))),
        K(0.09, S(lt=(-18, -58, 0), lt_p=(0, -0.8, 0), ut=(-8, -24, 0), head=(14, 56, 0), R=(0.65, 0.5, 0.6, 0.7),
                  aim=(0.1, 0.25, -1), L=(0.0, 0.05, -1, 0.95), lw=(0, 70, 0), one_hand=True, feet=lunge("L", 1.65)),
          ease="in", snap=0.15, hitstop=0.08, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("ring", anchor="front", dist=3, radius=6, dur=0.35, width=1.2, air=True, color="second"),
              FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.4, color="second", motif="star"),
              FX("shake", intensity=0.25, dur=0.18)]),
        K(0.17, S(lt=(-12, -52, 0), lt_p=(0, -0.7, 0), ut=(-4, -22, 0), head=(10, 50, 0), R=(0.6, 0.5, 0.55, 0.7),
                  aim=(0.1, 0.25, -1), L=(0.05, 0.05, -0.95, 0.85), lw=(0, 70, 0), one_hand=True,
                  feet=lunge("L", 1.55)), hold=0.12),
    ], notes="Shield bash with the whole shoulder behind it, spear cocked high behind (stagger)."),
    # 4. the low sweep: from a crouch the shaft sweeps flat across the ankles, right to left, her left leg slid out
    Clip([
        K(0.13, S(lt=(-14, -22, 0), lt_p=(0, -0.95, 0), ut=(-8, -32, 0), head=(14, 50, 0), R=(1, -0.55, 0.15, 1),
                  aim=(0.9, -0.4, 0.3), L=(0.2, 0.0, -0.8, 0.55), lw=(0, 70, 0), one_hand=True,
                  feet={"R": (0.6, 0.3, 0), "L": (-1.5, 0.0, 0)})),
        K(0.1, S(lt=(-20, 20, 0), lt_p=(0, -1.2, 0), ut=(-6, 30, 0), head=(16, -40, 0), R=(-0.55, -0.6, -0.65, 1),
                 aim=(-0.8, -0.45, -0.4), L=(-0.6, 0.15, 0.3, 0.7), lw=(0, 70, 0), one_hand=True,
                 feet={"R": (0.6, 0.3, 0), "L": (-1.5, 0.0, 0)}),
          ease="linear", snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=200, tilt=-4, spin=1, width=1.4, dur=0.26, color="main",
                 particles=True),
              FX("burst", anchor="feet", size=1.2, count=10, dur=0.4, color="second", motif="dust")]),
        K(0.16, S(lt=(-16, 16, 0), lt_p=(0, -1.15, 0), ut=(-4, 26, 0), head=(12, -34, 0), R=(-0.5, -0.65, -0.6, 0.95),
                  aim=(-0.75, -0.5, -0.4), L=(-0.55, 0.1, 0.35, 0.7), lw=(0, 70, 0), one_hand=True,
                  feet={"R": (0.6, 0.3, 0), "L": (-1.5, 0.0, 0)}), hold=0.1),
    ], notes="A flat ankle sweep with the shaft from a crouch, right to left, the left leg slid out."),
    # 5. the long lunge: coiled back on the right leg, then both hands drive the spear out on a flat lunge (push 10)
    Clip([
        K(0.16, S(lt=(8, -30, 0), lt_p=(0, -0.7, 0), ut=(6, -16, 0), head=(-4, 30, 0), R=(0.5, -0.25, 0.55, 0.7),
                  aim=(0, 0.05, -1), feet=lunge("L", 0.9)), hold=0.06, tremble=1.2),
        K(0.09, S(lt=(-34, 0, 0), lt_p=(0, -1.1, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.12, -0.05, -1, 1),
                  aim=(0, 0.02, -1), feet=lunge("L", 1.85)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("cone", anchor="front", length=14, angle=26, dur=0.35, color="main"),
              FX("trail", anchor="root", dur=0.3, width=2.0, afterimages=3, color="second"),
              FX("ring", anchor="front", dist=8, radius=6, dur=0.45, width=1.4, air=True, color="main"),
              FX("burst", anchor="front", dist=8, size=1.8, count=18, dur=0.6, color="accent", motif="glyph"),
              FX("shake", intensity=0.35, dur=0.22)]),
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(0.15, -0.1, -0.95, 0.95),
                 aim=(0, 0, -1), feet=lunge("L", 1.8)), hold=0.22),
    ], notes="Coiled back, then a flat two-handed long lunge that pushes 10 studs."),
]

# =========================================================================================== Z: She Guided the Spear Home
Z = Move(
    tap=Clip([
        # two fingers to her brow: the owl's eye finds the target; spear upright at her side
        K(0.32, S(lt=(-4, -10, 0), lt_p=(0, -0.3, 0), ut=(0, -6, 0), head=(-4, 12, 0), R=(0.5, -0.4, -0.15, 0.72),
                  aim=(0.2, 1, -0.3), L=(0.3, 0.75, -0.45, 0.42), lw=(-20, 0, 0), one_hand=True, feet=stand(0.6)),
          ease="inout", label="gather", hold=0.3, tremble=0.6,
          fx=[FX("charge", anchor="head", size=1.6, dur=0.6, color="main"),
              FX("burst", anchor="head", size=0.8, count=6, dur=0.6, color="main", motif="glyph")]),
        # the flick: the glint leaves her fingertips toward the target, 90 studs
        K(0.08, S(lt=(-10, 6, 0), lt_p=(0, -0.45, 0), ut=(-4, 4, 0), head=(4, -4, 0), R=(0.5, -0.4, -0.15, 0.72),
                  aim=(0.2, 1, -0.3), L=(-0.05, 0.25, -1, 1), lw=(-60, 0, 0), one_hand=True, feet=lunge("L", 1.0)),
          snap=0.2, hitstop=0.06, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=2.8, range=90, speed=70, color="main", trail=True),
              FX("burst", anchor="hand_l", size=1.0, count=10, dur=0.35, color="core", motif="glyph")]),
        # she traces the curve the guided blow will take: hand sweeps right, then hooks back left
        K(0.3, S(lt=(-6, -30, 0), lt_p=(0, -0.5, 0), ut=(-2, -20, 0), head=(0, 24, 0), R=(0.5, -0.4, -0.15, 0.72),
                 aim=(0.2, 1, -0.3), L=(0.8, 0.3, -0.7, 0.95), lw=(-30, 0, 0), one_hand=True, feet=wide(0.95)),
          ease="inout",
          fx=[FX("tether", anchor="hand_l", dist=30, width=0.7, dur=0.8, color="main")]),
        K(0.3, S(lt=(-8, 24, 0), lt_p=(0, -0.55, 0), ut=(-2, 18, 0), head=(0, -20, 0), R=(0.5, -0.4, -0.15, 0.72),
                 aim=(0.2, 1, -0.3), L=(-0.7, 0.05, -0.75, 0.95), lw=(-30, 0, 0), one_hand=True, feet=wide(0.95)),
          ease="inout",
          fx=[FX("tether", anchor="hand_l", dist=36, width=0.7, dur=0.8, color="second")]),
        # the spear shows the way home: cocked javelin-high, then levelled at the mark (she doesn't throw it)
        K(0.2, S(lt=(6, -30, 0), lt_p=(0, -0.4, 0), ut=(6, -14, 0), head=(-4, 30, 0), R=(0.55, 0.6, 0.55, 0.75),
                 aim=(0, 0.1, -1), L=(-0.1, 0.2, -1, 0.9), one_hand=True, feet=lunge("L", 1.2))),
        K(0.1, S(lt=(-12, -20, 0), lt_p=(0, -0.6, 0), ut=(-4, -8, 0), head=(6, 20, 0), R=(0.35, 0.35, -0.9, 0.95),
                 aim=(0, 0.0, -1), L=(-0.1, 0.25, -1, 0.95), lw=(-30, 0, 0), one_hand=True, feet=lunge("L", 1.45)),
          snap=0.15,
          fx=[FX("burst", anchor="front", dist=40, size=2.4, count=20, dur=1.6, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=40, radius=10, dur=0.8, width=1.0, color="accent")]),
        K(0.3, S(lt=(-8, -20, 0), lt_p=(0, -0.55, 0), ut=(-2, -8, 0), head=(4, 20, 0), R=(0.35, 0.3, -0.9, 0.95),
                 aim=(0, 0.0, -1), L=(-0.1, 0.2, -1, 0.95), lw=(-30, 0, 0), one_hand=True, feet=lunge("L", 1.4)),
          ease="inout", hold=0.55, tremble=0.4),
    ], notes="Fingers to her brow, flicks the owl-glint, traces the guided curve with her hand, levels the spear."),
    strike=strike("line", knock="none", power=6, reach=90, width=6),
    hold_fx=[FX("tether", anchor="hand_l", dist=20, width=0.7, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="head", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: The Sky Trembled at Her Birth
X = Move(
    tap=Clip([
        # curled small under the golden dome: kneeling, shield over her head, spear tucked upright
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -1.5, 0), ut=(-22, 0, 0), head=(-20, 0, 0), R=(0.4, -0.4, -0.35, 0.62),
                 aim=(0, 1, 0.1), L=(0.1, 0.6, -0.35, 0.5), lw=(0, 70, 0), one_hand=True, feet=kneel("R")),
          ease="inout", label="gather", hold=0.35, tremble=2.0,
          fx=[FX("shield", anchor="root", radius=6, dur=0.7, color="main"),
              FX("zone", anchor="feet", radius=7, dur=0.7, dome=True, color="main"),
              FX("charge", anchor="root", size=3.0, dur=0.6, color="core")]),
        # the dome splits like a brow: she bursts out upward, back arched, arms flung wide, crying out
        K(0.12, S(lt=(22, 0, 0), lt_p=(0, 2.4, 0), ut=(16, 0, 0), head=(-24, 0, 0), R=(0.75, 0.75, 0.1, 1),
                  aim=(0.3, 1, 0), L=(-0.85, 0.55, 0.1, 1), lw=(0, 70, 0), one_hand=True, feet=air(0.6, 0.4),
                  legs=STAR_AIR, air=True),
          snap=0.15, hitstop=0.12, hit=True, mark=["VFX_Burst", "SuperArmorStart"], label="release",
          fx=[FX("flash", intensity=0.5, dur=0.15, color="main"),
              FX("burst", anchor="root", size=4.0, count=40, dur=0.8, color="main", motif="smoke"),
              FX("ring", anchor="head", radius=30, dur=0.8, width=2.0, count=3, air=True, color="accent"),
              FX("lightning", anchor="front", dist=12, count=4, sky=True, dur=0.35, color="core"),
              FX("shake", intensity=0.7, dur=0.4)]),
        # flying forward spear-first, shield before her
        K(0.28, S(lt=(-28, 0, 0), lt_p=(0, 2.0, 0), ut=(-8, 0, 0), head=(20, 0, 0), R=(0.3, 0.2, -0.95, 1),
                  aim=(0, -0.2, -1), L=(0.05, 0.05, -0.9, 0.6), lw=(0, 70, 0), one_hand=True, feet=air(0.4, 0.9),
                  legs=DIVE_AIR, air=True), ease="inout",
          fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=4, color="main")]),
        # she lands in a lunge 25 studs on, spear driven out
        K(0.14, S(lt=(-26, -14, 0), lt_p=(0, -1.0, 0), ut=(-8, -6, 0), head=(16, 12, 0), R=(0.2, 0.15, -1, 1),
                  aim=(0, -0.15, -1), L=(0.1, 0.0, -0.85, 0.58), lw=(0, 70, 0), one_hand=True, feet=lunge("L", 1.7)),
          ease="in", hitstop=0.14, hit=True, mark=["Land", "SuperArmorEnd"],
          fx=[FX("ring", anchor="feet", radius=25, dur=0.7, width=2.6, color="main"),
              FX("burst", anchor="front", dist=4, size=2.8, count=26, dur=0.8, color="second", motif="star"),
              FX("debris", anchor="feet", count=12, size=1.6, dur=1.0)]),
        # and cries out again from the ground: chest up, spear and shield thrown wide, the clouds stall
        K(0.22, S(lt=(16, -6, 0), lt_p=(0, -0.55, 0), ut=(14, 0, 0), head=(-22, 6, 0), R=(0.7, 0.7, 0.0, 1),
                  aim=(0.2, 1, -0.2), L=(-0.8, 0.45, -0.2, 1), lw=(0, 70, 0), one_hand=True, feet=wide(1.1)),
          snap=0.12, hold=0.5, tremble=1.6,
          fx=[FX("ring", anchor="head", radius=30, dur=1.0, width=1.6, count=4, air=True, color="accent"),
              FX("darken", intensity=0.3, dur=1.6),
              FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="core", motif="star")]),
        K(0.3, tweak(HOPLITE, lt_p=(0, -0.6, 0)), ease="inout", hold=0.25),
    ], notes="Curled under a golden dome, bursts out in the air with a war cry, flies spear-first, lands, cries again."),
    strike=strike("circle", knock="back", power=8, radius=30),
    motion=leap("VFX_Burst", "Land", 25, 6),
    hold_fx=[FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=7, dur=0.4, loop=True, dome=True, color="main")],
)

# =========================================================================================== C: The Polished Shield
C = Move(
    tap=Clip([
        # side-on behind the raised mirror, spear held back overhead: the guard window
        K(0.14, S(lt=(-8, -50, 0), lt_p=(0, -0.6, 0), ut=(-2, -22, 0), head=(6, 60, 0), R=(0.55, 0.65, 0.45, 0.7),
                  aim=(0.05, -0.05, -1), L=(0.05, 0.3, -1, 0.62), lw=(0, 70, 0), one_hand=True, feet=lunge("L", 1.2)),
          snap=0.12, mark="ParryStart", label="gather", hold=0.7, tremble=0.4,
          fx=[FX("shield", anchor="front", dist=2, radius=4, dur=0.8, color="main"),
              FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.8, color="second", motif="star")]),
        # the reflection: the shield turns outward and the move flies home as a silver ghost of itself
        K(0.12, S(lt=(-10, -30, 0), lt_p=(0, -0.65, 0), ut=(-4, -4, 0), head=(6, 20, 0), R=(0.55, 0.6, 0.45, 0.7),
                  aim=(0.05, -0.05, -1), L=(-0.85, 0.25, -0.55, 0.9), lw=(0, 40, 0), one_hand=True,
                  feet=lunge("L", 1.2)),
          snap=0.2, hitstop=0.12, mark=["ParryEnd", "Release"], label="release",
          fx=[FX("flash", intensity=0.35, dur=0.12, color="second"),
              FX("projectile", anchor="hand_l", size=3.2, range=40, speed=110, color="second", trail=True),
              FX("burst", anchor="hand_l", size=2.0, count=20, dur=0.6, color="second", motif="star")]),
        # through the gap the mirror left: one overhand thrust
        K(0.08, S(lt=(-20, -12, 0), lt_p=(0, -0.72, 0), ut=(-8, 12, 0), head=(14, -6, 0), R=(0.15, 0.3, -1, 1),
                  aim=(0, -0.2, -1), L=(-0.8, 0.15, -0.3, 0.85), lw=(0, 40, 0), one_hand=True, feet=lunge("L", 1.2)),
          snap=0.15, hitstop=0.14, hit=True,
          fx=[FX("cone", anchor="front", length=15, angle=30, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=6, size=2.0, count=18, dur=0.6, color="accent", motif="spark"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # the shield comes back to her face, spear recocked: ready for the next one
        K(0.26, tweak(HOPLITE, lt=(-8, -40, 0), lt_p=(0, -0.6, 0), L=(0.05, 0.25, -0.95, 0.6)), ease="inout",
          hold=0.5,
          fx=[FX("burst", anchor="hand_l", size=1.6, count=14, dur=1.4, color="second", motif="star")]),
    ], notes="Side-on behind the raised mirror shield, turns it outward (a silver echo flies home), thrusts through."),
    strike=strike("line", knock="back", power=8, reach=15, width=6),
    hold_fx=[FX("shield", anchor="front", dist=2, radius=4, dur=0.4, loop=True, color="main"),
             FX("cone", anchor="root", length=15, angle=60, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Horse Left at the Gates
def _knock(up):
    """The spear butt lifted (up=True) or rapped on the floor, standing tall."""
    return S(lt=(4, -6, 0), lt_p=(0, -0.15 if up else -0.35, 0), ut=(4, -4, 0), head=(-4, 6, 0),
             R=(0.45, 0.15 if up else -0.4, -0.35, 0.72), aim=(0, 1, -0.08), L=(0.05, -0.1, -0.7, 0.5),
             lw=(0, 70, 0), one_hand=True, feet=stand(0.6))


V = Move(
    tap=Clip([
        # three knocks of the spear butt on the floor, like a herald at the gates
        K(0.2, _knock(True), ease="inout"),
        K(0.08, _knock(False), ease="in", hitstop=0.05,
          fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=0.8, color="main")]),
        K(0.12, _knock(True)),
        K(0.08, _knock(False), ease="in", hitstop=0.05,
          fx=[FX("ring", anchor="feet", radius=8, dur=0.4, width=0.8, color="main")]),
        K(0.12, _knock(True)),
        K(0.08, _knock(False), ease="in", hitstop=0.08, label="gather", hold=0.15, tremble=0.8,
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.0, color="accent")]),
        # the presentation: left arm sweeps open, spear swept forward; the wooden horse rolls out past her
        K(0.3, S(lt=(-14, 20, 0), lt_p=(0, -0.65, 0), ut=(-4, 16, 0), head=(4, -20, 0), R=(0.35, -0.1, -0.95, 0.95),
                 aim=(0, -0.2, -1), L=(-1, 0.15, -0.3, 1), lw=(20, 0, 0), one_hand=True, feet=lunge("R", 1.4)),
          snap=0.1, label="release", mark="VFX_Horse",
          fx=[FX("hero", shape="beast", species="horse", anchor="front", dist=12, size=30, strike=0.5, dur=4.0,
                 color="main", color2="second"),
              FX("burst", anchor="front", dist=8, size=3.0, count=24, dur=1.2, color="second", motif="spark")]),
        K(0.2, S(lt=(-18, 26, 0), lt_p=(0, -0.75, 0), ut=(-6, 18, 0), head=(6, -24, 0), R=(0.35, -0.15, -0.95, 0.95),
                 aim=(0, -0.25, -1), L=(-1, 0.1, -0.2, 1), lw=(20, 0, 0), one_hand=True, feet=lunge("R", 1.5)),
          hit=True, hitstop=0.1,
          fx=[FX("debris", anchor="front", dist=30, count=20, size=2.0, dur=1.4),
              FX("cracks", anchor="front", dist=30, radius=30, dur=1.6, color="second"),
              FX("shake", intensity=0.6, dur=0.4)]),
        # she raises her left fist for the signal and holds it
        K(0.3, S(lt=(6, -10, 0), lt_p=(0, -0.35, 0), ut=(8, -8, 0), head=(-10, 12, 0), R=(0.45, -0.35, -0.3, 0.72),
                 aim=(0, 1, -0.05), L=(-0.25, 1, -0.2, 0.9), lw=(0, 0, 0), one_hand=True, feet=stand(0.75)),
          ease="inout", hold=0.35, tremble=1.0),
        # ...and drops the spear point at the horse: the hatch bursts, the warriors pour out in a ring
        K(0.1, S(lt=(-22, -6, 0), lt_p=(0, -0.8, 0), ut=(-8, -4, 0), head=(14, 6, 0), R=(0.3, 0.2, -1, 1),
                 aim=(0, -0.35, -1), L=(-0.35, -0.6, 0.3, 0.8), one_hand=True, feet=lunge("L", 1.5)),
          snap=0.22, hitstop=0.16, hit=True, mark="VFX_Hatch",
          fx=[FX("summon", anchor="front", dist=30, count=5, size=4.0, dur=2.4, color="accent"),
              FX("hero", shape="army", species="army", anchor="front", dist=30, size=25, strike=0.2, dur=2.6,
                 color="accent", color2="main"),
              FX("ring", anchor="front", dist=30, radius=25, dur=0.9, width=2.6, count=2, color="main"),
              FX("flash", intensity=0.3, dur=0.15, color="accent"),
              FX("shake", intensity=0.6, dur=0.4)]),
        # spear raised overhead in triumph while the city opens
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.3, 1, -0.05, 0.95),
                 aim=(0.05, 1, -0.3), L=(-0.4, -0.7, -0.3, 0.7), one_hand=True, feet=wide(0.9)), ease="inout",
          hold=0.6, tremble=0.6,
          fx=[FX("burst", anchor="front", dist=30, size=5.0, count=34, dur=2.0, color="core", motif="star")]),
    ], notes="Three knocks of the spear butt, an open-armed presentation as the horse rolls, fist up, the hatch bursts."),
    strike=strike("line", knock="down", power=10, reach=60, width=30),
    hold_fx=[FX("ring", anchor="feet", radius=10, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Victory in Her Right Hand
F = Move(
    tap=Clip([
        # the statue's pose: right hand raised before her with the spear upright, silver light flooding outward
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-10, -8, 0), R=(0.3, 0.15, -0.9, 0.82),
                 aim=(0, 1, -0.05), L=(-0.3, -0.85, 0.05, 0.85), one_hand=True, feet=stand(0.65)),
          ease="inout", label="gather", hold=0.6, tremble=0.8,
          fx=[FX("field", anchor="feet", radius=120, dur=7.0, color="main"),
              FX("ring", anchor="feet", radius=120, dur=1.4, width=3.0, color="second"),
              FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.0, color="main"),
              FX("charge", anchor="hand_r", size=3.0, dur=1.0, color="core")]),
        # Victory lifts from her raised hand: arm up overhead, onto her toes
        K(0.6, S(lt=(10, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-26, 0, 0), R=(0.15, 1, -0.2, 0.98),
                 aim=(0, 1, 0), L=(-0.6, -0.5, -0.1, 0.85), one_hand=True, feet=tiptoe(0.6)),
          ease="inout", hold=0.35, label="release", mark="VFX_Victory",
          fx=[FX("hero", shape="bird", species="eagle", anchor="feet", dist=0, size=40, strike=4.1, dur=5.2,
                 color="main", color2="second"),
              FX("burst", anchor="hand_r", size=3.0, count=30, dur=1.2, color="main", motif="leaf"),
              FX("flash", intensity=0.3, dur=0.2, color="main")]),
        # three commanded dives: the spear point snaps to a target, ahead...
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.75, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.2, 0.25, -1, 1),
                  aim=(0, -0.1, -1), L=(-0.6, -0.3, 0.4, 0.8), one_hand=True, feet=lunge("L", 1.5)),
          snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("pillar", anchor="front", dist=30, radius=6, height=100, sky=True, dur=0.7, color="main"),
              FX("burst", anchor="front", dist=30, size=4.0, count=28, dur=1.0, color="main", motif="leaf")]),
        # ...to her left...
        K(0.2, S(lt=(-16, 56, 0), lt_p=(0, -0.7, 0), ut=(-4, 20, 0), head=(10, -50, 0), R=(-0.6, 0.25, -0.8, 1),
                 aim=(-0.7, -0.1, -0.7), L=(0.4, -0.3, 0.6, 0.8), one_hand=True, feet=wide(1.1, 0.2)),
          snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("pillar", anchor="front", dist=28, radius=6, height=100, sky=True, dur=0.7, color="second"),
              FX("burst", anchor="front", dist=28, size=4.0, count=28, dur=1.0, color="second", motif="leaf")]),
        # ...and behind her right shoulder, from a deep horse stance
        K(0.24, S(lt=(-8, -36, 0), lt_p=(0, -1.0, 0), ut=(-2, -34, 0), head=(8, 60, 0), R=(0.9, 0.3, 0.35, 1),
                  aim=(0.8, -0.05, 0.5), L=(-0.4, -0.2, -0.8, 0.8), one_hand=True, feet=wide(1.1, 0.2)),
          snap=0.2, hitstop=0.14, hit=True,
          fx=[FX("pillar", anchor="feet", dist=0, radius=6, height=100, sky=True, dur=0.7, color="main"),
              FX("burst", anchor="feet", size=4.0, count=28, dur=1.0, color="main", motif="leaf")]),
        # the crowning whirl: up again, spear spun flat over her head while laurel rains on her allies
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.25, 1, -0.1, 0.92),
                  aim=(1, 0.1, 0), L=(-0.85, 0.3, -0.2, 0.9), one_hand=True, feet=wide(0.85)), ease="inout"),
        K(0.42, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.25, 1, -0.1, 0.92),
                  aim=(0, 0.1, -1), L=(-0.85, 0.3, -0.2, 0.9), one_hand=True, feet=wide(0.85)), spin=360,
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=0, spin=1, width=2.0, dur=0.45, color="second",
                 particles=True, delay=-0.35),
              FX("burst", anchor="root", size=6.0, count=40, dur=2.0, color="main", motif="leaf")]),
        # the return: down on one knee, spear planted, left palm up to receive her; the last dive lands on them all
        K(0.4, S(lt=(-14, 0, 0), lt_p=(0, -1.55, 0), ut=(-10, 0, 0), head=(-14, 0, 0), R=(0.45, -0.3, -0.5, 0.8),
                 aim=(0, 1, -0.1), L=(-0.4, 0.15, -0.9, 0.9), lw=(30, 0, 0), one_hand=True, feet=kneel("R")),
          ease="inout", hold=0.15),
        K(0.08, S(lt=(-20, 0, 0), lt_p=(0, -1.6, 0), ut=(-14, 0, 0), head=(-8, 0, 0), R=(0.45, -0.4, -0.5, 0.8),
                  aim=(0, 1, -0.1), L=(-0.4, 0.05, -0.9, 0.9), lw=(30, 0, 0), one_hand=True, feet=kneel("R")),
          hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=60, dur=1.0, width=5.0, count=4, color="main"),
              FX("pillar", anchor="feet", radius=14, height=160, dur=1.0, sky=True, color="core"),
              FX("burst", anchor="root", size=9.0, count=55, dur=1.6, color="main", motif="leaf"),
              FX("zone", anchor="feet", radius=40, dur=2.6, runes=True, color="second"),
              FX("shake", intensity=1.1, dur=0.8)]),
        K(0.1, S(lt=(-16, 0, 0), lt_p=(0, -1.55, 0), ut=(-12, 0, 0), head=(-12, 0, 0), R=(0.45, -0.38, -0.5, 0.8),
                 aim=(0, 1, -0.1), L=(-0.4, 0.1, -0.9, 0.9), lw=(30, 0, 0), one_hand=True, feet=kneel("R")),
          hold=0.6, tremble=0.6),
        # she rises with Victory back in her hand: the statue again, held
        K(0.55, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-12, -8, 0), R=(0.3, 0.2, -0.9, 0.85),
                  aim=(0, 1, -0.05), L=(-0.3, -0.85, 0.05, 0.85), one_hand=True, feet=stand(0.7)), ease="inout",
          hold=0.55,
          fx=[FX("burst", anchor="hand_r", size=3.0, count=24, dur=2.0, color="main", motif="leaf")]),
    ], notes="The statue's pose; Victory lifts from her raised hand; three commanded dives; a crowning whirl; "
             "the final dive received on one knee; the statue again."),
    strike=strike("circle", knock="back", power=6, at="VFX_Ultimate", radius=60),
    hold_fx=[FX("field", anchor="feet", radius=60, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=2.6, dur=0.4, loop=True, color="core")],
)

# =========================================================================================== Awakening: Guardian of the City
AWAKEN = Clip([
    # on one knee in the ashes of the city, a palm on the ground, the spear upright, head bowed
    K(0.6, S(lt=(-16, 0, 0), lt_p=(0, -1.55, 0), ut=(-10, 0, 0), head=(-22, 0, 0), R=(0.55, -0.35, -0.3, 0.75),
             aim=(0, 1, -0.05), L=(-0.25, -0.85, -0.55, 0.95), one_hand=True, feet=kneel("R")), ease="inout",
      hold=0.7,
      fx=[FX("darken", intensity=0.45, dur=7.5), FX("burst", anchor="feet", size=3.0, count=20, dur=2.0,
                                                    color="accent", motif="smoke")]),
    # the shoot rises: her left hand lifts from the ground, cupped, following it up to her chest
    K(0.7, S(lt=(-6, 0, 0), lt_p=(0, -1.5, 0), ut=(-2, 0, 0), head=(-12, 0, 0), R=(0.55, -0.35, -0.3, 0.75),
             aim=(0, 1, -0.05), L=(0.05, -0.15, -0.8, 0.6), lw=(40, 0, 0), one_hand=True, feet=kneel("R")),
      ease="inout", hold=0.4, tremble=0.4,
      fx=[FX("hero", shape="tree", species="olive", anchor="feet", dist=3, size=26, strike=1.6, dur=5.0,
             color="second", color2="main"),
          FX("burst", anchor="hand_l", size=1.2, count=10, dur=1.4, color="second", motif="leaf")]),
    # she stands as the tree grows behind her, both arms opening upward
    K(0.8, S(lt=(10, 0, 0), lt_p=(0, 0.0, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.75, 0.6, -0.1, 0.95),
             aim=(0.2, 1, 0), L=(-0.75, 0.6, -0.1, 0.95), lw=(20, 0, 0), one_hand=True, feet=tiptoe(0.6)),
      ease="inout", hold=0.35, tremble=1.2, mark="VFX_Windup",
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="second"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="main")]),
    # a whirl in the falling leaves: one turn, arms drawn in...
    K(0.38, S(lt=(0, 0, 0), lt_p=(0, -0.3, 0), ut=(0, 0, 0), head=(-6, 0, 0), R=(0.3, 0.3, -0.5, 0.6),
              aim=(0, 1, 0), L=(-0.2, 0.3, -0.5, 0.5), one_hand=True, feet=stand(0.55)), spin=360,
      fx=[FX("cyclone", anchor="root", radius=8, height=12, dur=0.8, color="second", delay=-0.3)]),
    # ...the change: the crested helm flashes on and she snaps into the champion's stance, spear brandished high
    K(0.14, S(lt=(-10, -30, 0), lt_p=(0, -0.7, 0), ut=(-2, -10, 0), head=(4, 30, 0), R=(0.5, 0.85, 0.3, 0.95),
              aim=(0.1, 0.25, -1), L=(0.05, 0.15, -0.9, 0.6), lw=(0, 70, 0), one_hand=True, feet=lunge("L", 1.45)),
      snap=0.2, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="star"),
          FX("burst", anchor="root", size=3.2, count=30, dur=2.0, color="second", motif="leaf", delay=0.1),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="main"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.1, S(lt=(-8, -30, 0), lt_p=(0, -0.65, 0), ut=(0, -10, 0), head=(2, 30, 0), R=(0.5, 0.85, 0.3, 0.95),
             aim=(0.1, 0.25, -1), L=(0.05, 0.15, -0.9, 0.6), lw=(0, 70, 0), one_hand=True, feet=lunge("L", 1.45)),
      hold=0.8, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="second")]),
    # she settles into the guard, olive leaves drifting round her
    K(0.6, tweak(HOPLITE, lt_p=(0, -0.55, 0)), ease="inout", mark="Land", hold=0.6,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.4, color="second", motif="leaf")]),
], notes="Kneeling in the ashes, the olive shoot rises into her hands, she stands as the tree grows, whirls, the helm "
         "flashes on (the change) and she takes the champion's stance.")

KIT = Kit("The Grey-Eyed Strategist", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="God Tier, Valor: a hoplite with a spear and the polished shield.")
