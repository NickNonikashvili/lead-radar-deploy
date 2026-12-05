"""The Sun Who Sails (God Tier, Element; bare hands): a whole day in his hands, noon and the night voyage.

He is royal and radiant: his rest is the crossed arms of the crook and the flail, his strikes are palms of light and
discs, and the boat is always under him: he rows it, stands at its prow, and rises from it as the sun.
  M1   the hours of the day: a rising palm thrust up from the hip, a setting palm chopped down from above, a low turn
       with the sun disc cradled at his chest flung out flat, and the crook and the flail torn open from his crossed
       arms in one big X.
  Z    Spear at the Prow: the left hand sights the target, the right reaches up and takes a spear of light from the
       sky, he strides onto the prow and hurls it, and sinks to one knee with the left palm raised to the sun.
  X    Barque of Morning, Barque of Night: he steps aboard, kneels and rows three long strokes as the boat sails,
       then stands at the prow with his arms flung wide as it rams, and steps off as it fades.
  C    The Eye Sent Forth: two fingers to his brow, the Eye flung out as a lioness of fire, and three commands: a
       clawing swipe left, a clawing swipe right, and a two-handed pounce; then the crossed arms again.
  V    Knives in the Seventh Hour: one palm on the ground wakes the serpent's coils in a ring, he rises lifting both
       hands to call the knives down, holds the glint, then hammers both fists down to pin the ring.
  F    Through the Twelve Gates: night falls over his crossed arms; he rows the night boat through the gates, stands
       and drives a spear into the chaos serpent, then rises as the sun (the change) with his hands joined overhead
       as the disc, rains sunfire, and dawn explodes from his flung-open arms.
  Awaken  Boat of a Million Years: stooped and old at evening, he sinks down and curls into the egg of the night,
       then unfurls young at dawn, lifts the disc overhead (the change, the cobra crown) and takes the crossed arms.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- recurring poses -----------------------------------------------------------------------------------------------
# the crook and the flail: forearms crossed on the chest, fists at the opposite shoulders, chin up
PHARAOH = S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-8, 0, 0), R=(-0.45, 0.45, -0.4, 0.45), rw=(0, 0, 30),
            L=(0.45, 0.45, -0.4, 0.45), lw=(0, 0, -30), feet=stand(0.5))
# kneeling in the boat on the right knee, an oar held across on the right side
ROW_REACH = S(lt=(-26, -14, 0), lt_p=(0, -1.6, 0), ut=(-14, -10, 0), head=(14, 10, 0), R=(0.55, -0.15, -0.8, 1),
              rw=(0, 0, -20), L=(0.25, 0.05, -0.75, 0.9), lw=(0, 0, -20), feet=kneel("R"))
ROW_PULL = S(lt=(10, -24, 0), lt_p=(0, -1.6, 0), ut=(10, -16, 0), head=(-6, 16, 0), R=(0.6, -0.45, 0.35, 0.8),
             rw=(0, 0, -20), L=(0.35, -0.3, 0.2, 0.6), lw=(0, 0, -20), feet=kneel("R"))

# =========================================================================================== M1: the hours of the day
M1 = [
    # 1. the rising palm: right palm drawn low at the hip, then thrust forward and up, fingers to the sky
    Clip([
        K(0.14, S(lt=(-10, 26, 0), lt_p=(0, -0.7, 0), ut=(-6, 14, 0), head=(6, -24, 0), R=(0.45, -0.55, 0.3, 0.65),
                  rw=(0, 0, 20), L=(-0.2, -0.05, -0.75, 0.75), lw=(-60, 0, 0), feet=lunge("L", 1.2))),
        K(0.08, S(lt=(-8, -22, 0), lt_p=(0, -0.5, 0), ut=(2, -14, 0), head=(-4, 22, 0), R=(0.1, 0.45, -1, 1),
                  rw=(-85, 0, 0), L=(-0.55, -0.4, 0.4, 0.8), feet=lunge("L", 1.45)),
          ease="linear", snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.45, color="main", motif="star"),
              FX("ring", anchor="hand_r", radius=6, dur=0.35, width=1.0, air=True, color="accent")]),
        K(0.2, S(lt=(-6, -18, 0), lt_p=(0, -0.5, 0), ut=(0, -12, 0), head=(-4, 18, 0), R=(0.1, 0.4, -0.95, 0.95),
                 rw=(-80, 0, 0), L=(-0.5, -0.45, 0.35, 0.8), feet=lunge("L", 1.45)), hold=0.12),
    ], notes="Right palm drawn low at the hip and thrust forward and up, fingers to the sky: the sun rising."),
    # 2. the setting palm: left palm raised high, then chopped down and forward as he sinks
    Clip([
        K(0.15, S(lt=(8, -24, 0), lt_p=(0, -0.35, 0), ut=(8, -14, 0), head=(-14, 24, 0), R=(0.35, -0.2, -0.65, 0.65),
                  rw=(-60, 0, 0), L=(-0.2, 1, -0.15, 1), lw=(20, 0, 0), feet=lunge("R", 1.1))),
        K(0.09, S(lt=(-28, 20, 0), lt_p=(0, -1.05, 0), ut=(-14, 12, 0), head=(16, -20, 0), R=(0.55, -0.5, 0.25, 0.8),
                  L=(-0.05, -0.3, -1, 1), lw=(70, 0, 0), feet=lunge("R", 1.45)),
          ease="linear", snap=0.18, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=150, tilt=85, spin=1, width=1.4, dur=0.22, color="accent",
                 particles=True),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.45, color="second", motif="star")]),
        K(0.2, S(lt=(-24, 18, 0), lt_p=(0, -1.0, 0), ut=(-10, 10, 0), head=(12, -18, 0), R=(0.5, -0.5, 0.25, 0.8),
                 L=(-0.05, -0.35, -0.95, 0.95), lw=(70, 0, 0), feet=lunge("R", 1.45)), hold=0.12),
    ], notes="Left palm raised high, chopped down and forward as he sinks low: the sun setting."),
    # 3. the sun disc: cradled at his chest in a low turn, then flung out flat from the right hand
    Clip([
        K(0.14, S(lt=(-14, 30, 0), lt_p=(0, -0.95, 0), ut=(-6, 18, 0), head=(8, -28, 0), R=(-0.25, -0.15, -0.5, 0.5),
                  rw=(0, 0, 60), L=(0.2, -0.3, -0.45, 0.5), lw=(0, 0, -60), feet=wide(1.15)),
          fx=[FX("charge", anchor="hands", size=1.6, dur=0.3, color="accent")]),
        K(0.28, S(lt=(-14, 30, 0), lt_p=(0, -0.95, 0), ut=(-6, 18, 0), head=(8, -28, 0), R=(-0.2, -0.1, -0.55, 0.5),
                  rw=(0, 0, 60), L=(0.25, -0.25, -0.5, 0.5), lw=(0, 0, -60), feet=wide(1.15)), spin=-360,
          ease="inout",
          fx=[FX("ring", anchor="root", radius=8, dur=0.4, width=1.4, color="main")]),
        K(0.08, S(lt=(-10, -30, 0), lt_p=(0, -0.9, 0), ut=(-4, -24, 0), head=(6, 28, 0), R=(1, 0.0, -0.3, 1),
                  rw=(0, 0, -10), L=(-0.4, -0.3, 0.3, 0.7), feet=wide(1.15)),
          ease="linear", snap=0.18, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=11, arc=220, tilt=0, spin=-1, width=2.0, dur=0.3, color="main",
                 particles=True, fly=8),
              FX("burst", anchor="hand_r", size=1.8, count=16, dur=0.5, color="accent", motif="spark")]),
        K(0.2, S(lt=(-8, -26, 0), lt_p=(0, -0.85, 0), ut=(-2, -20, 0), head=(4, 24, 0), R=(0.95, -0.1, -0.25, 1),
                 rw=(0, 0, -10), L=(-0.4, -0.35, 0.25, 0.7), feet=wide(1.15)), hold=0.12),
    ], notes="A low full turn with the sun disc cradled at his chest, flung out flat from the right hand."),
    # 4. the crook and the flail: arms crossed on the chest, then torn open and down in one big X (pull 5)
    Clip([
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(-0.45, 0.5, -0.4, 0.45),
                  rw=(0, 0, 30), L=(0.45, 0.5, -0.4, 0.45), lw=(0, 0, -30), feet=tiptoe(0.5)), hold=0.08,
          tremble=1.2,
          fx=[FX("charge", anchor="root", size=2.2, dur=0.3, color="main")]),
        K(0.09, S(lt=(-20, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.85, -0.45, -0.45, 1),
                  rw=(0, 0, -30), L=(-0.85, -0.45, -0.45, 1), lw=(0, 0, 30), feet=wide(1.1)),
          ease="linear", snap=0.18, hitstop=0.1, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=60, spin=1, width=1.4, dur=0.25, color="main",
                 particles=True),
              FX("slash", anchor="root", radius=9, arc=160, tilt=-60, spin=-1, width=1.4, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=3, size=2.2, count=20, dur=0.5, color="accent", motif="star"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.24, tweak(PHARAOH, lt_p=(0, -0.45, 0), feet=wide(0.8)), ease="inout", hold=0.14),
    ], notes="Arms crossed on the chest as crook and flail, torn open and down in one big X, back to the crossed arms."),
]

# =========================================================================================== Z: Spear at the Prow
Z = Move(
    tap=Clip([
        # the left hand sights the target
        K(0.3, S(lt=(2, 30, 0), lt_p=(0, -0.45, 0), ut=(2, 16, 0), head=(-2, -36, 0), R=(0.5, -0.6, -0.1, 0.85),
                 L=(-0.25, 0.25, -1, 1), lw=(0, 0, 0), feet=lunge("L", 1.1)), ease="inout", hold=0.15,
          fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.6, color="main", motif="star")]),
        # the right hand reaches up and takes a spear of light from the sky
        K(0.3, S(lt=(10, 34, 0), lt_p=(0, -0.4, 0), ut=(10, 20, 0), head=(-20, -34, 0), R=(0.3, 1, 0.15, 1),
                 rw=(30, 0, 0), L=(-0.25, 0.25, -1, 1), feet=lunge("L", 1.1)), ease="inout", hold=0.1,
          fx=[FX("pillar", anchor="hand_r", radius=3, height=40, sky=True, dur=0.6, color="core"),
              FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="accent", motif="star")]),
        # cocked back behind his head, trembling with heat
        K(0.22, S(lt=(16, 44, 0), lt_p=(0, -0.55, 0), ut=(12, 26, 0), head=(-6, -42, 0), R=(0.55, 0.6, 0.55, 0.9),
                  rw=(40, 0, 0), L=(-0.3, 0.25, -0.95, 1), feet=lunge("L", 1.3)), label="gather", hold=0.2,
          tremble=1.0,
          fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.5, color="core")]),
        # strides onto the prow and hurls it
        K(0.08, S(lt=(-22, -26, 0), lt_p=(0, -0.85, 0), ut=(-12, -18, 0), head=(14, 24, 0), R=(0.15, 0.2, -1, 1),
                  rw=(-30, 0, 0), L=(-0.55, -0.45, 0.4, 0.8), feet=lunge("L", 1.7)),
          ease="linear", snap=0.2, hitstop=0.12, hit=True, mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=4.0, range=90, speed=190, color="core", trail=True, impact=True),
              FX("beam", anchor="hand_r", length=90, width=3.5, dur=0.5, color="main"),
              FX("burst", anchor="hand_r", size=2.2, count=22, dur=0.6, color="accent", motif="spark"),
              FX("shake", intensity=0.35, dur=0.25)]),
        # sinks to one knee, the hurling arm still pointing, the left palm raised to the sun
        K(0.32, S(lt=(-12, -16, 0), lt_p=(0, -1.55, 0), ut=(-4, -10, 0), head=(6, 14, 0), R=(0.3, 0.05, -0.9, 0.9),
                  rw=(-30, 0, 0), L=(-0.4, 1, 0.1, 1), lw=(30, 0, 0), feet=kneel("R")), ease="inout", hold=0.55,
          fx=[FX("cracks", anchor="front", dist=45, radius=45, dur=2.0, color="accent"),
              FX("burst", anchor="hand_l", size=1.6, count=12, dur=1.4, color="main", motif="star")]),
    ], notes="Sights with the left hand, takes a spear of light from the sky, cocks it, strides onto the prow and "
             "hurls it, sinks to one knee with the left palm raised to the sun."),
    strike=strike("line", knock="back", power=6, reach=90, width=8),
    hold_fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, loop=True, color="core"),
             FX("pillar", anchor="hand_r", radius=2.5, height=30, sky=True, dur=0.5, loop=True, color="main")],
)

# =========================================================================================== X: Barque of Morning, Barque of Night
X = Move(
    tap=Clip([
        # he raises a palm and the golden boat forms under him; he steps aboard
        K(0.28, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(0.35, 0.8, -0.5, 1), rw=(30, 0, 0),
                  L=(-0.5, -0.5, 0.2, 0.85), feet=one_leg("L", 0.7)), ease="inout", label="gather", hold=0.15,
          fx=[FX("summon", anchor="feet", dist=0, count=1, size=8, dur=2.2, color="main"),
              FX("burst", anchor="feet", size=2.4, count=24, dur=0.8, color="accent", motif="star")]),
        # kneels and rows: three long strokes as the boat sails
        K(0.2, ROW_REACH, ease="in", mark=["VFX_Board", "IFrameStart"], label="release",
          fx=[FX("trail", anchor="root", dur=1.2, width=5.0, afterimages=5, color="main")]),
        K(0.24, ROW_PULL, ease="out",
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="accent", motif="spark")]),
        K(0.18, ROW_REACH, ease="inout"),
        K(0.24, ROW_PULL, ease="out",
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="accent", motif="spark")]),
        K(0.18, ROW_REACH, ease="inout"),
        K(0.24, ROW_PULL, ease="out",
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="accent", motif="spark")]),
        # stands at the prow with his arms flung wide as it rams
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.95, 0.35, -0.2, 1),
                  rw=(0, 0, 30), L=(-0.95, 0.35, -0.2, 1), lw=(0, 0, -30), feet=lunge("L", 1.3)),
          snap=0.15, hitstop=0.14, hit=True, mark=["VFX_Ram", "IFrameEnd"],
          fx=[FX("ring", anchor="front", dist=4, radius=15, dur=0.6, width=2.4, count=2, color="main"),
              FX("burst", anchor="front", dist=4, size=4.0, count=40, dur=0.9, color="accent", motif="star"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.3, S(lt=(12, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.9, 0.45, -0.15, 1),
                 rw=(0, 0, 30), L=(-0.9, 0.45, -0.15, 1), lw=(0, 0, -30), feet=lunge("L", 1.3)), hold=0.2),
        # steps off as the boat fades into light
        K(0.4, PHARAOH, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.4, color="main", motif="star")]),
    ], notes="Steps aboard the summoned boat, kneels and rows three long strokes as it sails, stands at the prow with "
             "arms flung wide as it rams, steps off into the crossed arms."),
    strike=strike("line", knock="up", power=8, reach=90, width=8),
    motion=dash("VFX_Board", "VFX_Ram", 90),
    hold_fx=[FX("summon", anchor="feet", dist=0, count=1, size=6, dur=1.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Eye Sent Forth
C = Move(
    tap=Clip([
        # two fingers to his brow: the Eye wakes
        K(0.3, S(lt=(2, 10, 0), lt_p=(0, -0.3, 0), ut=(2, 6, 0), head=(-6, -6, 0), R=(-0.08, 0.6, -0.3, 0.38),
                 rw=(0, 90, 0), L=(-0.45, -0.6, 0.0, 0.8), feet=stand(0.6)), ease="inout", label="gather", hold=0.35,
          tremble=0.8,
          fx=[FX("charge", anchor="head", size=2.0, dur=0.6, color="accent")]),
        # flung out from the brow as a lioness of fire
        K(0.1, S(lt=(-14, -10, 0), lt_p=(0, -0.6, 0), ut=(-6, -8, 0), head=(10, 8, 0), R=(0.2, 0.35, -1, 1),
                 rw=(-50, 0, 0), L=(-0.5, -0.5, 0.35, 0.8), feet=lunge("L", 1.35)),
          snap=0.2, hitstop=0.1, mark="Release", label="release",
          fx=[FX("hero", shape="beast", species="lion", anchor="front", dist=30, size=16, strike=0.4, dur=3.0,
                 color="accent", color2="main"),
              FX("burst", anchor="head", size=2.0, count=20, dur=0.6, color="accent", motif="ember"),
              FX("flash", intensity=0.25, dur=0.12, color="accent")]),
        # a clawing swipe to the left: the first pounce
        K(0.1, S(lt=(-16, 26, 0), lt_p=(0, -0.8, 0), ut=(-8, 16, 0), head=(10, -22, 0), R=(-0.6, -0.05, -0.8, 1),
                 rw=(0, 0, 30), L=(-0.55, -0.45, 0.35, 0.8), feet=wide(1.1)),
          ease="linear", snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="front", dist=30, radius=8, arc=150, tilt=70, spin=-1, width=1.6, dur=0.3,
                 color="accent", particles=True),
              FX("burst", anchor="front", dist=30, size=2.6, count=20, dur=0.6, color="accent", motif="ember")]),
        K(0.18, S(lt=(-12, 18, 0), lt_p=(0, -0.75, 0), ut=(-6, 10, 0), head=(8, -16, 0), R=(-0.55, -0.15, -0.75, 0.95),
                  rw=(0, 0, 30), L=(-0.5, -0.45, 0.35, 0.8), feet=wide(1.1)), hold=0.08),
        # a clawing swipe to the right: the second pounce
        K(0.1, S(lt=(-16, -26, 0), lt_p=(0, -0.8, 0), ut=(-8, -16, 0), head=(10, 22, 0), R=(0.55, -0.45, 0.35, 0.8),
                 L=(0.6, -0.05, -0.8, 1), lw=(0, 0, -30), feet=wide(1.1)),
          ease="linear", snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="front", dist=30, radius=8, arc=150, tilt=-70, spin=1, width=1.6, dur=0.3,
                 color="accent", particles=True),
              FX("burst", anchor="front", dist=30, size=2.6, count=20, dur=0.6, color="accent", motif="ember")]),
        K(0.18, S(lt=(-12, -18, 0), lt_p=(0, -0.75, 0), ut=(-6, -10, 0), head=(8, 16, 0), R=(0.5, -0.45, 0.35, 0.8),
                  L=(0.55, -0.15, -0.75, 0.95), lw=(0, 0, -30), feet=wide(1.1)), hold=0.08),
        # both hands raised as claws, then the full pounce: down on the target (knockdown)
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.4, 0.85, -0.3, 1),
                  rw=(40, 0, 0), L=(-0.4, 0.85, -0.3, 1), lw=(40, 0, 0), feet=tiptoe(0.55)), hold=0.1),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -1.2, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.3, -0.5, -0.85, 1),
                 rw=(60, 0, 0), L=(-0.3, -0.5, -0.85, 1), lw=(60, 0, 0), feet=lunge("L", 1.6)),
          ease="in", hitstop=0.16, hit=True,
          fx=[FX("ring", anchor="front", dist=30, radius=14, dur=0.7, width=2.4, color="accent"),
              FX("burst", anchor="front", dist=30, size=4.0, count=36, dur=0.9, color="main", motif="ember"),
              FX("cracks", anchor="front", dist=30, radius=14, dur=1.6, color="accent"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # the crossed arms: the Eye returns to his brow
        K(0.45, PHARAOH, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=1.0, color="accent", motif="star")]),
    ], notes="Two fingers to his brow, the Eye flung out as a lioness of fire, a clawing swipe left, one right, a "
             "two-handed pounce down, then the crossed arms."),
    strike=strike("point", knock="down", power=6, radius=14, centre=30),
    hold_fx=[FX("zone", anchor="front", dist=30, radius=25, dur=0.4, loop=True, color="accent"),
             FX("charge", anchor="head", size=1.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Knives in the Seventh Hour
V = Move(
    tap=Clip([
        # one palm flat on the ground: the serpent's coils burst up in a ring
        K(0.32, S(lt=(-32, 0, 0), lt_p=(0, -1.5, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.3, -0.85, -0.5, 1),
                  rw=(60, 0, 0), L=(-0.55, -0.3, 0.3, 0.75), feet=kneel("L")), ease="in", hold=0.15,
          mark="VFX_Erupt",
          fx=[FX("spikes", anchor="front", dist=40, pattern="ring", length=35, count=10, height=10, dur=1.4,
                 color="main"),
              FX("debris", anchor="front", dist=40, count=22, size=2.2, dur=1.4),
              FX("ring", anchor="front", dist=40, radius=35, dur=0.9, width=2.4, color="second"),
              FX("shake", intensity=0.5, dur=0.4)]),
        # he rises lifting both hands to call the knives down from the sky
        K(0.45, S(lt=(12, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(-28, 0, 0), R=(0.35, 1, -0.2, 1),
                  rw=(20, 0, 0), L=(-0.35, 1, -0.2, 1), lw=(20, 0, 0), feet=tiptoe(0.55)), ease="inout",
          label="gather", hold=0.4, tremble=1.2,
          fx=[FX("zone", anchor="front", dist=40, radius=35, dur=2.0, runes=True, color="main"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.0, color="core", motif="star")]),
        # both fists hammered down: the knives fall and pin the ring
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.2, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.25, -0.75, -0.6, 1),
                 L=(-0.25, -0.75, -0.6, 1), feet=wide(1.15)),
          ease="in", hitstop=0.18, hit=True, label="release",
          fx=[FX("meteor", anchor="front", dist=40, radius=35, count=15, size=4, dur=1.0, color="core"),
              FX("pillar", anchor="front", dist=40, radius=12, height=120, sky=True, dur=0.8, color="main"),
              FX("cracks", anchor="front", dist=40, radius=35, dur=2.2, color="accent"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.8, dur=0.5)]),
        # a second and a third volley as he pulls his fists in, dragging the ring inward
        K(0.22, S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.45, -0.35, -0.1, 0.65),
                  L=(-0.45, -0.35, -0.1, 0.65), feet=wide(1.15)), ease="out", hit=True,
          fx=[FX("meteor", anchor="front", dist=36, radius=28, count=12, size=3, dur=1.0, color="main"),
              FX("ring", anchor="front", dist=40, radius=35, dur=0.6, width=2.0, color="core")]),
        K(0.22, S(lt=(-10, 0, 0), lt_p=(0, -0.85, 0), ut=(0, 0, 0), head=(0, 0, 0), R=(0.4, -0.15, 0.2, 0.5),
                  L=(-0.4, -0.15, 0.2, 0.5), feet=wide(1.15)), ease="out", hit=True,
          fx=[FX("meteor", anchor="front", dist=32, radius=20, count=11, size=3, dur=1.0, color="accent")]),
        # the crossed arms, watching the knives burn
        K(0.45, PHARAOH, ease="inout", hold=0.55,
          fx=[FX("zone", anchor="front", dist=36, radius=20, dur=2.0, color="accent")]),
    ], notes="One palm on the ground wakes the coils in a ring, he rises with both hands up to call the knives, "
             "hammers both fists down, pulls the ring inward through two more volleys."),
    strike=strike("circle", knock="pull", power=12, radius=35, centre=40, at="VFX_Erupt"),
    hold_fx=[FX("zone", anchor="front", dist=40, radius=35, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=1.6, dur=0.4, loop=True, color="core")],
)

# =========================================================================================== F: Through the Twelve Gates
F = Move(
    tap=Clip([
        # night falls over his crossed arms, head bowed: twelve gates ring the field
        K(0.5, tweak(PHARAOH, head=(-26, 0, 0), lt_p=(0, -0.35, 0)), ease="inout", label="gather", hold=0.5,
          tremble=0.6,
          fx=[FX("darken", intensity=0.75, dur=7.0),
              FX("field", anchor="feet", radius=120, dur=6.0, color="second"),
              FX("ring", anchor="feet", radius=120, dur=1.4, width=3.0, count=2, color="second"),
              FX("summon", anchor="feet", dist=0, count=5, size=4, dur=3.0, color="second")]),
        # kneels in the night boat and rows through the gates
        K(0.3, ROW_REACH, ease="inout", label="release", mark="VFX_Night",
          fx=[FX("trail", anchor="root", dur=1.2, width=5.0, afterimages=5, color="second")]),
        K(0.26, ROW_PULL, ease="out",
          fx=[FX("ring", anchor="feet", radius=40, dur=0.6, width=2.0, color="second")]),
        K(0.2, ROW_REACH, ease="inout"),
        K(0.26, ROW_PULL, ease="out",
          fx=[FX("ring", anchor="feet", radius=60, dur=0.6, width=2.0, color="second")]),
        # the chaos serpent rears at the edge: he stands and drives a spear down into it with both hands
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.15, 0.85, 0.2, 0.9),
                 rw=(30, 0, 0), L=(-0.05, 0.6, 0.15, 0.7), lw=(30, 0, 0), feet=lunge("L", 1.2)), ease="inout",
          hold=0.15, tremble=1.0,
          fx=[FX("spikes", anchor="feet", pattern="ring", length=60, count=10, height=12, dur=1.4, color="main"),
              FX("debris", anchor="front", dist=30, count=20, size=2.2, dur=1.2)]),
        K(0.1, S(lt=(-34, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.1, -0.45, -0.9, 1),
                 rw=(-30, 0, 0), L=(-0.05, -0.2, -0.75, 0.8), lw=(-30, 0, 0), feet=lunge("L", 1.6)),
          ease="in", hitstop=0.18, hit=True,
          fx=[FX("beam", anchor="hands", length=40, width=4.0, dur=0.6, color="main", impact=True),
              FX("burst", anchor="front", dist=30, size=4.0, count=34, dur=1.0, color="core", motif="star"),
              FX("shake", intensity=0.8, dur=0.45)]),
        # he rises as the sun (the change): 40 studs up, hands joined overhead as the disc
        K(0.6, S(lt=(8, 0, 0), lt_p=(0, 3.8, 0), ut=(8, 0, 0), head=(-16, 0, 0), R=(-0.25, 1, 0.05, 0.92),
                 rw=(0, 0, 40), L=(0.25, 1, 0.05, 0.92), lw=(0, 0, -40), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", mark=["ModelSwap", "VFX_Transform", "IFrameStart"],
          fx=[FX("flash", intensity=0.5, dur=0.25, color="core"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="accent"),
              FX("hero", shape="orb", species="sun", anchor="feet", dist=0, size=60, strike=1.75, dur=5.0,
                 color="accent", color2="core"),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="accent")]),
        # raining sunfire: the disc pulsed down twice
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, 3.6, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(-0.2, 0.9, -0.3, 0.88),
                 rw=(0, 0, 40), L=(0.2, 0.9, -0.3, 0.88), lw=(0, 0, -40), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", hit=True,
          fx=[FX("meteor", anchor="front", dist=30, radius=40, count=14, size=4, dur=1.0, color="accent"),
              FX("ring", anchor="feet", radius=60, dur=0.8, width=2.4, color="accent")]),
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, 3.8, 0), ut=(10, 0, 0), head=(-18, 0, 0), R=(-0.25, 1, 0.05, 0.92),
                 rw=(0, 0, 40), L=(0.25, 1, 0.05, 0.92), lw=(0, 0, -40), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", hold=0.15, tremble=1.4,
          fx=[FX("meteor", anchor="front", dist=20, radius=40, count=14, size=4, dur=1.0, color="core"),
              FX("charge", anchor="root", size=6.0, dur=1.0, color="core")]),
        # the twelfth gate: dawn explodes from his flung-open arms (60 studs)
        K(0.14, S(lt=(16, 0, 0), lt_p=(0, 3.9, 0), ut=(14, 0, 0), head=(-24, 0, 0), R=(0.95, 0.45, 0.1, 1),
                  rw=(0, 0, 40), L=(-0.95, 0.45, 0.1, 1), lw=(0, 0, -40), feet=air(0.6, 0.3), legs=STAR_AIR, air=True),
          snap=0.15, hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate", "IFrameEnd"],
          fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
              FX("ring", anchor="feet", radius=60, dur=1.1, width=6.0, count=4, color="accent"),
              FX("burst", anchor="root", size=10.0, count=55, dur=1.6, color="accent", motif="star"),
              FX("burst", anchor="root", size=6.0, count=40, dur=1.4, color="main", motif="spark"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # floats down to the ground in the crossed arms, glowing
        K(0.7, S(lt=(4, 0, 0), lt_p=(0, 0.9, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(-0.45, 0.45, -0.4, 0.45),
                 rw=(0, 0, 30), L=(0.45, 0.45, -0.4, 0.45), lw=(0, 0, -30), feet=air(0.3, 0.2), air=True),
          ease="inout"),
        K(0.35, PHARAOH, ease="in", mark="Land", hold=0.6,
          fx=[FX("ring", anchor="feet", radius=20, dur=0.8, width=2.4, color="accent"),
              FX("aura", anchor="root", size=2.4, dur=2.0, color="accent")]),
    ], notes="Night falls over his crossed arms, he rows the night boat through the gates, spears the chaos serpent, "
             "rises as the sun (the change) raining sunfire, and dawn explodes from his flung-open arms."),
    strike=strike("circle", knock="back", power=25, at="VFX_Ultimate", radius=60),
    hold_fx=[FX("field", anchor="feet", radius=80, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Boat of a Million Years
AWAKEN = Clip([
    # old at evening: stooped, one hand on an unseen staff, the other at his back
    K(0.7, S(lt=(-24, 0, 0), lt_p=(0, -0.55, 0), ut=(-22, 0, 0), head=(20, 0, 0), R=(0.35, -0.3, -0.7, 0.8),
             rw=(-30, 0, 0), L=(-0.3, -0.35, 0.45, 0.55), lw=(0, 0, 40), feet=stand(0.55)), ease="inout", hold=0.6,
      tremble=0.5,
      fx=[FX("darken", intensity=0.6, dur=7.5),
          FX("aura", anchor="root", size=1.6, dur=1.6, color="second")]),
    # he sinks down into the night...
    K(0.7, S(lt=(-30, 0, 0), lt_p=(0, -1.55, 0), ut=(-24, 0, 0), head=(24, 0, 0), R=(0.3, -0.85, -0.5, 1),
             rw=(60, 0, 0), L=(-0.3, -0.85, -0.5, 1), lw=(60, 0, 0), feet=kneel("R")), ease="inout", hold=0.3,
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=1.2, color="second", motif="star")]),
    # ...and curls into the egg of the night, arms wrapped round himself
    K(0.6, S(lt=(-40, 0, 0), lt_p=(0, -1.85, 0), ut=(-30, 0, 0), head=(26, 0, 0), R=(-0.4, -0.2, -0.45, 0.5),
             rw=(0, 0, 40), L=(0.4, -0.2, -0.45, 0.5), lw=(0, 0, -40), feet=kneel("R"), legs=SEIZA), ease="inout",
      hold=0.7, tremble=1.0,
      fx=[FX("shield", anchor="root", radius=5, dur=1.4, color="second"),
          FX("charge", anchor="root", size=4.0, dur=1.2, color="accent")]),
    # unfurls young at dawn, rising onto his toes, arms sweeping up
    K(0.7, S(lt=(12, 0, 0), lt_p=(0, 0.0, 0), ut=(12, 0, 0), head=(-26, 0, 0), R=(0.7, 0.7, -0.1, 1), rw=(0, 0, 30),
             L=(-0.7, 0.7, -0.1, 1), lw=(0, 0, -30), feet=tiptoe(0.5)), ease="inout", mark="VFX_Windup",
      fx=[FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.2, color="accent"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="accent"),
          FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=20, strike=0.75, dur=4.5,
             color="accent", color2="second")]),
    # the disc lifted overhead in joined hands (the change): crowned with the sun and the cobra
    K(0.3, S(lt=(14, 0, 0), lt_p=(0, 0.05, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(-0.25, 1, 0.05, 0.92),
             rw=(0, 0, 40), L=(0.25, 1, 0.05, 0.92), lw=(0, 0, -40), feet=tiptoe(0.5)), ease="inout",
      hold=0.2, tremble=1.4),
    K(0.12, S(lt=(16, 0, 0), lt_p=(0, 0.1, 0), ut=(14, 0, 0), head=(-22, 0, 0), R=(-0.25, 1, 0.08, 0.95),
              rw=(0, 0, 40), L=(0.25, 1, 0.08, 0.95), lw=(0, 0, -40), feet=tiptoe(0.5)),
      snap=0.12, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="accent"),
          FX("burst", anchor="root", size=5.4, count=54, dur=0.9, color="accent", motif="star"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="main"),
          FX("shake", intensity=1.1, dur=0.7)]),
    # the arms come down and cross: crook and flail, glowing gold
    K(0.5, tweak(PHARAOH, feet=stand(0.55)), ease="inout", hold=1.0,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="accent")]),
], notes="Stooped and old at evening, he sinks down and curls into the egg of the night, unfurls young at dawn, "
         "lifts the disc overhead (the change, the cobra crown) and takes the crossed arms.")

KIT = Kit("The Sun Who Sails", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="God Tier, Element: the crossed arms of the crook and the flail, the boat always under him.")
