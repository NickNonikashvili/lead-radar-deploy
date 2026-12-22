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
v5: staged moves, tails, recasts, contact hitstop and sound cues. The Twelve Hours made visible: Z, C and V each have a
Day and a Night version (selector "hour"); Z Night recast Haul Them In (on hit), X recast Leap From the Prow (on hit),
C Day recast Let Her Rage (on hit), V Night recast The Ring Drawn Tight (on hit). Extras: Sunrise and Sunset (the
dial's state changes, upper body), HeatShimmer (the passive), Evening (the old man's idle late in the dial).
"""
from powers_v4_lib import *  # noqa: F401,F403

_K = "sun_who_sails/"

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
# The Twelve Hours: every move has a Day and a Night version (selector "hour"). Z's plain tap is the Night harpoon
# (it has the design's recast); Z_Day is the sunbeam spear.
# Night, stage 1 (lock ~0.95 s): the left hand sights, the right draws a lapis harpoon low from behind his hip (the rope
# of stars creaks: the warning) and hurls it flat: 70 studs, it tethers the first enemy hit for 2 s (tier 3).
# Recast (on hit, 1.5 s; the tether lasts 2 s): Haul Them In - both hands seize the rope of stars and he heaves back:
# the target is hauled 20 studs to him (Payoff on a pinned or knocked-down target). Skip it and they stay tethered, free
# to run the rope out or break line of sight.
Z = Move(
    tap=Clip([
        # the left hand sights the target
        K(0.16, S(lt=(2, 24, 0), lt_p=(0, -0.45, 0), ut=(2, 18, 0), head=(-2, -34, 0), R=(0.5, -0.6, -0.1, 0.85),
                  L=(-0.25, 0.25, -1, 1), lw=(0, 0, 0), feet=lunge("L", 1.1)), ease="inout", hold=0.04,
          fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.5, color="second", motif="star")]),
        # the right hand draws a lapis harpoon low from behind his hip, the rope of stars uncoiling
        K(0.2, S(lt=(-6, 20, 0), lt_p=(0, -0.6, 0), ut=(-4, 30, 0), head=(4, -36, 0), R=(0.55, -0.45, 0.6, 0.9),
                 rw=(30, 0, 0), L=(-0.25, 0.2, -1, 1), feet=lunge("L", 1.2)), ease="inout",
          sfx=[_K + "star_rope"],
          fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.5, color="second", motif="star")]),
        # cocked low at his hip, trembling
        K(0.14, S(lt=(-10, 22, 0), lt_p=(0, -0.7, 0), ut=(-6, 38, 0), head=(6, -38, 0), R=(0.6, -0.2, 0.7, 0.95),
                  rw=(30, 0, 0), L=(-0.25, 0.15, -1, 1), feet=lunge("L", 1.3)), label="gather", hold=0.1, tremble=0.9,
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.25, color="second")]),
        # hurled flat and hard, the left hand keeping hold of the rope
        K(0.08, S(lt=(-18, -10, 0), lt_p=(0, -0.8, 0), ut=(-10, -24, 0), head=(12, 22, 0), R=(0.1, 0.0, -1, 1),
                  rw=(-20, 0, 0), L=(-0.35, -0.1, -0.6, 0.7), feet=lunge("L", 1.6)),
          ease="linear", snap=0.2, hitstop=0.1, hit=True, mark="Release", label="release", sfx=[_K + "harpoon"],
          fx=[FX("projectile", anchor="hand_r", size=3.4, range=70, speed=150, color="second", trail=True,
                 impact=True),
              FX("tether", anchor="hand_l", dist=40, width=0.9, dur=1.6, color="second"),
              FX("burst", anchor="hand_r", size=1.8, count=18, dur=0.5, color="second", motif="star")]),
        K(0.14, S(lt=(-14, -8, 0), lt_p=(0, -0.78, 0), ut=(-8, -20, 0), head=(10, 18, 0), R=(0.15, 0.0, -0.95, 0.95),
                  rw=(-20, 0, 0), L=(-0.1, 0.0, -0.75, 0.8), feet=lunge("L", 1.6)), hold=0.04),
        Cut("Haul Them In", window=1.5, on_hit=True, reoffer=2.0,
            strike=strike("line", knock="pull", power=20, reach=70, width=6),
            notes="Both hands seize the rope of stars and he heaves back: the tethered target is hauled 20 studs to "
                  "him. Skip it and they stay tethered for the rest of the 2 s."),
        # both hands seize the rope, leaning into it
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, -6, 0), head=(12, 4, 0), R=(0.1, -0.1, -1, 1),
                  rw=(-20, 0, 0), L=(-0.05, -0.1, -1, 1), lw=(20, 0, 0), feet=lunge("L", 1.6)), ease="inout",
          tremble=1.2,
          fx=[FX("tether", anchor="hands", dist=40, width=1.2, dur=0.5, color="second")]),
        # ...and heaves back with his whole body: the target comes flying in along the rope
        K(0.1, S(lt=(14, 12, 0), lt_p=(0, -0.72, 0), ut=(10, 10, 0), head=(-14, -10, 0), R=(0.4, -0.25, -0.2, 0.6),
                 rw=(-20, 0, 0), L=(0.15, -0.2, -0.35, 0.5), lw=(20, 0, 0), feet=lunge("L", 1.6)),
          snap=0.15, hitstop=0.14, hit=True, payoff=True, sfx=[_K + "haul"],
          fx=[FX("tether", anchor="hands", dist=20, width=1.6, dur=0.4, color="second"),
              FX("cone", anchor="front", length=20, angle=20, dur=0.4, color="second"),
              FX("burst", anchor="front", dist=4, size=2.4, count=24, dur=0.7, color="second", motif="star"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.16, S(lt=(12, 10, 0), lt_p=(0, -0.7, 0), ut=(8, 8, 0), head=(-10, -8, 0), R=(0.4, -0.27, -0.18, 0.6),
                  rw=(-20, 0, 0), L=(0.15, -0.22, -0.33, 0.5), lw=(20, 0, 0), feet=lunge("L", 1.6)), hold=0.08),
        Tail("He loops the rope of stars over his forearm and folds into the crossed arms."),
        K(0.24, S(lt=(4, 6, 0), lt_p=(0, -0.4, 0), ut=(4, 4, 0), head=(-6, -4, 0), R=(-0.1, 0.0, -0.55, 0.5),
                  rw=(0, 0, 40), L=(0.3, 0.1, -0.5, 0.55), lw=(0, 0, -30), feet=stand(0.55)), ease="inout"),
        K(0.32, PHARAOH, ease="inout", hold=0.4),
    ], notes="Night: sights, draws the lapis harpoon low from behind his hip and hurls it flat (stage 1); recast: Haul "
             "Them In, both hands on the rope of stars, a full-body heave; tail: the rope looped, the crossed arms."),
    strike=strike("line", knock="none", power=0, reach=70, width=6),
    # hold (Night): he hauls himself along the rope of stars to the target instead
    release_motion=dash("Release", "StageEnd", 60),
    variants={"Day": Move(tap=Clip([
        # the left hand sights the target
        K(0.18, S(lt=(2, 24, 0), lt_p=(0, -0.45, 0), ut=(2, 18, 0), head=(-2, -34, 0), R=(0.5, -0.6, -0.1, 0.85),
                  L=(-0.25, 0.25, -1, 1), lw=(0, 0, 0), feet=lunge("L", 1.1)), ease="inout", hold=0.06,
          fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.6, color="main", motif="star")]),
        # the right hand reaches up and takes a spear of light from the sky
        K(0.2, S(lt=(10, 26, 0), lt_p=(0, -0.4, 0), ut=(10, 26, 0), head=(-20, -34, 0), R=(0.3, 1, 0.15, 1),
                 rw=(30, 0, 0), L=(-0.25, 0.25, -1, 1), feet=lunge("L", 1.1)), ease="inout", hold=0.06,
          sfx=[_K + "sky_spear"],
          fx=[FX("pillar", anchor="hand_r", radius=3, height=40, sky=True, dur=0.6, color="core"),
              FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="accent", motif="star")]),
        # cocked back behind his head, trembling with heat
        K(0.14, S(lt=(16, 30, 0), lt_p=(0, -0.55, 0), ut=(12, 36, 0), head=(-6, -42, 0), R=(0.55, 0.6, 0.55, 0.9),
                  rw=(40, 0, 0), L=(-0.3, 0.25, -0.95, 1), feet=lunge("L", 1.3)), label="gather", hold=0.12,
          tremble=1.0,
          fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.3, color="core")]),
        # strides onto the prow and hurls it: a sunbeam 90 studs that pierces the whole line
        K(0.08, S(lt=(-22, -12, 0), lt_p=(0, -0.85, 0), ut=(-12, -30, 0), head=(14, 24, 0), R=(0.15, 0.2, -1, 1),
                  rw=(-30, 0, 0), L=(-0.55, -0.45, 0.4, 0.8), feet=lunge("L", 1.7)),
          ease="linear", snap=0.2, hitstop=0.12, hit=True, mark="Release", label="release", sfx=[_K + "sunspear"],
          fx=[FX("projectile", anchor="hand_r", size=4.0, range=90, speed=190, color="core", trail=True, impact=True),
              FX("beam", anchor="hand_r", length=90, width=3.5, dur=0.5, color="main"),
              FX("burst", anchor="hand_r", size=2.2, count=22, dur=0.6, color="accent", motif="spark"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.12, S(lt=(-20, -10, 0), lt_p=(0, -0.85, 0), ut=(-10, -26, 0), head=(12, 20, 0), R=(0.18, 0.15, -0.97, 1),
                  rw=(-30, 0, 0), L=(-0.52, -0.45, 0.38, 0.8), feet=lunge("L", 1.7)), hold=0.04),
        Tail("He sinks to one knee, the hurling arm still pointing, the left palm raised to the sun."),
        K(0.32, S(lt=(-12, -16, 0), lt_p=(0, -1.5, 0), ut=(-4, -10, 0), head=(6, 14, 0), R=(0.3, 0.05, -0.9, 0.9),
                  rw=(-30, 0, 0), L=(-0.4, 1, 0.1, 1), lw=(30, 0, 0), feet=kneel("R")), ease="inout", hold=0.5,
          fx=[FX("cracks", anchor="front", dist=45, radius=45, dur=2.0, color="accent"),
              FX("burst", anchor="hand_l", size=1.6, count=12, dur=1.4, color="main", motif="star")]),
    ], notes="Day: sights, takes a spear of light from the sky, cocks it, strides onto the prow and hurls a 90-stud "
             "sunbeam that pierces and burns; tail: one knee, the left palm raised to the sun."),
        strike=strike("line", knock="back", power=6, reach=90, width=8))},
    selector="hour", tap_variant="Night",
    hold_fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, loop=True, color="core"),
             FX("pillar", anchor="hand_r", radius=2.5, height=30, sky=True, dur=0.5, loop=True, color="main")],
)

# =========================================================================================== X: Barque of Morning, Barque of Night
# Stage 1 (lock ~1.2 s): a palm raised and the boat forms under him (its creak and a bell: the warning), he steps
# aboard, kneels and rows two long strokes as it sails (Day: 90 studs through the air, climbing up to 35, up to 3
# allies aboard; Night: 60 studs along the ground dragging every enemy in its wake), and stands at the prow, arms
# flung wide, as it rams (Day: knockback 15; Night: the wake launches 8) - tier 3.
# Recast (on hit, 0.8 s): Leap From the Prow - he springs off the prow after the rammed enemies and comes down on them
# with both palms (tier 2: Day knocks down, Night keeps them airborne for the combo). Skip it and he stays aboard to
# the end of the route, carrying his allies.
X = Move(
    tap=Clip([
        # he raises a palm and the boat forms under him; he steps aboard
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(0.35, 0.8, -0.5, 1), rw=(30, 0, 0),
                 L=(-0.5, -0.5, 0.2, 0.85), feet=one_leg("L", 0.7)), ease="inout", label="gather", hold=0.06,
          sfx=[_K + "barque"],
          fx=[FX("summon", anchor="feet", dist=0, count=1, size=8, dur=2.0, color="main"),
              FX("burst", anchor="feet", size=2.4, count=24, dur=0.8, color="accent", motif="star")]),
        # kneels and rows: two long strokes as the boat sails
        K(0.16, ROW_REACH, ease="in", mark=["VFX_Board", "IFrameStart"], label="release",
          fx=[FX("trail", anchor="root", dur=1.0, width=5.0, afterimages=5, color="main")]),
        K(0.18, ROW_PULL, ease="out", sfx=[_K + "oar"],
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="accent", motif="spark")]),
        K(0.14, ROW_REACH, ease="inout"),
        K(0.18, ROW_PULL, ease="out", sfx=[_K + "oar"],
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.6, color="accent", motif="spark")]),
        # stands at the prow with his arms flung wide as it rams
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.95, 0.35, -0.2, 1),
                  rw=(0, 0, 30), L=(-0.95, 0.35, -0.2, 1), lw=(0, 0, -30), feet=lunge("L", 1.3)),
          snap=0.15, hitstop=0.14, hit=True, mark=["VFX_Ram", "IFrameEnd"], sfx=[_K + "ram"],
          fx=[FX("ring", anchor="front", dist=4, radius=15, dur=0.6, width=2.4, count=2, color="main"),
              FX("burst", anchor="front", dist=4, size=4.0, count=40, dur=0.9, color="accent", motif="star"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.9, 0.45, -0.15, 1),
                  rw=(0, 0, 30), L=(-0.9, 0.45, -0.15, 1), lw=(0, 0, -30), feet=lunge("L", 1.3)), hold=0.04),
        Cut("Leap From the Prow", window=0.8, on_hit=True,
            strike=strike("circle", knock="down", power=4, radius=10, centre=12, at="VFX_PalmsDown"),
            motion=leap("VFX_ProwLeap", "VFX_PalmsDown", 12, 6),
            notes="He springs off the prow after the rammed enemies and comes down on them with both palms (tier 2: "
                  "Day knocks them down, Night keeps them airborne). Skip it and he rides to the end of the route "
                  "with his allies."),
        # a crouch on the prow...
        K(0.1, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.6, -0.5, 0.4, 0.9),
                 rw=(0, 0, 20), L=(-0.6, -0.5, 0.4, 0.9), lw=(0, 0, -20), feet=lunge("L", 1.3)), ease="inout",
          tremble=0.8),
        # ...a leap off it, both palms raised high like the rising disc...
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, 2.0, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.3, 0.8, -0.45, 0.9),
                  rw=(0, 0, 40), L=(-0.3, 0.8, -0.45, 0.9), lw=(0, 0, -40), feet=air(0.3, 0.5), air=True),
          ease="out", mark="VFX_ProwLeap", sfx=["shared/launch"],
          fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=4, color="accent")]),
        # ...and down onto them with both palms
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.25, -0.6, -0.75, 1),
                  rw=(70, 0, 0), L=(-0.25, -0.6, -0.75, 1), lw=(70, 0, 0), feet=wide(1.1)),
          ease="in", hitstop=0.1, hit=True, mark=["VFX_PalmsDown", "Land"],
          fx=[FX("ring", anchor="front", dist=3, radius=10, dur=0.6, width=2.0, color="accent"),
              FX("burst", anchor="front", dist=3, size=3.0, count=30, dur=0.8, color="main", motif="star"),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -1.05, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.25, -0.58, -0.72, 1),
                  rw=(70, 0, 0), L=(-0.25, -0.58, -0.72, 1), lw=(70, 0, 0), feet=wide(1.1)), hold=0.08),
        Tail("He straightens into the crossed arms as the boat fades into light behind him."),
        K(0.4, PHARAOH, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.4, color="main", motif="star")]),
    ], notes="Steps aboard the summoned boat, kneels and rows two long strokes as it sails, stands at the prow with arms "
             "flung wide as it rams (stage 1); recast: Leap From the Prow, both palms down on the rammed; tail: the "
             "crossed arms."),
    strike=strike("line", knock="up", power=8, reach=90, width=8),
    motion=dash("VFX_Board", "VFX_Ram", 90),
    hold_fx=[FX("summon", anchor="feet", dist=0, count=1, size=6, dur=1.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.8, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Eye Sent Forth
# Day (plain tap), stage 1 (lock ~1.45 s): two fingers to his brow (the Eye wakes with a growl: the warning), the Eye
# flung out as a lioness of fire onto the enemy under his cursor within 60 studs, and three commands: a clawing swipe
# left, one right, and the two-handed pounce (tier 4; the last knocks down 0.8 s).
# Recast (on hit, 0.8 s): Let Her Rage - he sweeps his arm at a new victim: the lioness bounds to the nearest other
# enemy within 20 studs of her and pounces once more (tier 3, knockdown; Payoff on a target drowsy in the red beer).
# Skip it and she comes home to his brow (20% refunded).
# Night (C_Night): the Eye becomes a burning cobra that coils round him or an ally within 40 studs for 4 s (a 15% max
# health shield) and spits fire at their attackers (tier 2 each).
C = Move(
    tap=Clip([
        # two fingers to his brow: the Eye wakes
        K(0.22, S(lt=(2, 10, 0), lt_p=(0, -0.3, 0), ut=(2, 6, 0), head=(-6, -6, 0), R=(-0.08, 0.6, -0.3, 0.38),
                  rw=(0, 90, 0), L=(-0.45, -0.6, 0.0, 0.8), feet=stand(0.6)), ease="inout", label="gather",
          hold=0.12, tremble=0.8, sfx=[_K + "eye_wake"],
          fx=[FX("charge", anchor="head", size=2.0, dur=0.3, color="accent")]),
        # flung out from the brow as a lioness of fire
        K(0.1, S(lt=(-14, -10, 0), lt_p=(0, -0.6, 0), ut=(-6, -8, 0), head=(10, 8, 0), R=(0.2, 0.35, -1, 1),
                 rw=(-50, 0, 0), L=(-0.5, -0.5, 0.35, 0.8), feet=lunge("L", 1.35)),
          snap=0.2, mark="Release", label="release", sfx=[_K + "lioness"],
          fx=[FX("hero", shape="beast", species="lion", anchor="front", dist=30, size=16, strike=0.17, dur=3.0,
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
        K(0.1, S(lt=(-12, 18, 0), lt_p=(0, -0.75, 0), ut=(-6, 10, 0), head=(8, -16, 0), R=(-0.55, -0.15, -0.75, 0.95),
                 rw=(0, 0, 30), L=(-0.5, -0.45, 0.35, 0.8), feet=wide(1.1))),
        # a clawing swipe to the right: the second pounce
        K(0.1, S(lt=(-16, -26, 0), lt_p=(0, -0.8, 0), ut=(-8, -16, 0), head=(10, 22, 0), R=(0.55, -0.45, 0.35, 0.8),
                 L=(0.6, -0.05, -0.8, 1), lw=(0, 0, -30), feet=wide(1.1)),
          ease="linear", snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="front", dist=30, radius=8, arc=150, tilt=-70, spin=1, width=1.6, dur=0.3,
                 color="accent", particles=True),
              FX("burst", anchor="front", dist=30, size=2.6, count=20, dur=0.6, color="accent", motif="ember")]),
        # both hands raised as claws...
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.4, 0.85, -0.3, 1),
                  rw=(40, 0, 0), L=(-0.4, 0.85, -0.3, 1), lw=(40, 0, 0), feet=wide(0.9)), hold=0.04),
        # ...then the full pounce: down on the target (knockdown)
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.3, -0.5, -0.85, 1),
                 rw=(60, 0, 0), L=(-0.3, -0.5, -0.85, 1), lw=(60, 0, 0), feet=wide(1.1)),
          ease="in", hitstop=0.16, hit=True,
          fx=[FX("ring", anchor="front", dist=30, radius=14, dur=0.7, width=2.4, color="accent"),
              FX("burst", anchor="front", dist=30, size=4.0, count=36, dur=0.9, color="main", motif="ember"),
              FX("cracks", anchor="front", dist=30, radius=14, dur=1.6, color="accent"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.1, S(lt=(-28, 0, 0), lt_p=(0, -1.1, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.3, -0.48, -0.82, 1),
                 rw=(60, 0, 0), L=(-0.3, -0.48, -0.82, 1), lw=(60, 0, 0), feet=wide(1.1))),
        Cut("Let Her Rage", window=0.8, on_hit=True,
            strike=strike("point", knock="down", power=5, radius=10, centre=40),
            notes="He sweeps his arm at a new victim: the lioness bounds to the nearest other enemy within 20 studs of "
                  "her and pounces once more (tier 3, knockdown). Skip it and she comes home to his brow."),
        # he rises and sweeps his right arm out at a new victim...
        K(0.14, S(lt=(-4, -24, 0), lt_p=(0, -0.55, 0), ut=(-2, -20, 0), head=(4, 30, 0), R=(0.95, 0.15, -0.3, 1),
                  rw=(0, 0, -10), L=(-0.45, -0.5, 0.2, 0.8), feet=wide(1.1)), ease="out", sfx=[_K + "lioness"],
          fx=[FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.5, color="accent", motif="ember")]),
        # ...and both hands claw down with her as she lands on them
        K(0.1, S(lt=(-26, -16, 0), lt_p=(0, -1.0, 0), ut=(-12, -12, 0), head=(14, 18, 0), R=(0.5, -0.45, -0.75, 1),
                 rw=(60, 0, 0), L=(0.05, -0.45, -0.9, 1), lw=(60, 0, 0), feet=wide(1.1)),
          snap=0.15, hitstop=0.12, hit=True, payoff=True,
          fx=[FX("slash", anchor="front", dist=40, radius=9, arc=170, tilt=80, spin=1, width=1.8, dur=0.3,
                 color="accent", particles=True),
              FX("ring", anchor="front", dist=40, radius=10, dur=0.6, width=2.0, color="accent"),
              FX("burst", anchor="front", dist=40, size=3.4, count=30, dur=0.8, color="main", motif="ember")]),
        K(0.16, S(lt=(-22, -14, 0), lt_p=(0, -0.95, 0), ut=(-10, -10, 0), head=(12, 16, 0), R=(0.48, -0.43, -0.72, 1),
                  rw=(60, 0, 0), L=(0.05, -0.43, -0.87, 1), lw=(60, 0, 0), feet=wide(1.1)), hold=0.08),
        Tail("The crossed arms: the Eye returns to his brow."),
        K(0.45, PHARAOH, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=1.0, color="accent", motif="star")]),
    ], notes="Day: two fingers to his brow, the Eye flung out as a lioness of fire, a clawing swipe left, one right, a "
             "two-handed pounce (stage 1); recast: Let Her Rage, an arm swept at a new victim and one more pounce; "
             "tail: the crossed arms."),
    strike=strike("point", knock="down", power=6, radius=14, centre=30),
    # hold: the red beer poured as a 25-stud lake for 5 s (drowsy, slowed; no damage)
    release_strike=strike("circle", knock="none", power=0, radius=25, centre=40, damage=False),
    variants={"Night": Move(tap=Clip([
        # two fingers to his brow: the Eye wakes, cold and blue
        K(0.22, S(lt=(2, 10, 0), lt_p=(0, -0.3, 0), ut=(2, 6, 0), head=(-6, -6, 0), R=(-0.08, 0.6, -0.3, 0.38),
                  rw=(0, 90, 0), L=(-0.45, -0.6, 0.0, 0.8), feet=stand(0.6)), ease="inout", hold=0.12, tremble=0.8,
          sfx=[_K + "eye_wake"],
          fx=[FX("charge", anchor="head", size=2.0, dur=0.3, color="second")]),
        # the hand spirals down and round his waist: the cobra coils round him (or the ally he points at)
        K(0.22, S(lt=(-4, 30, 0), lt_p=(0, -0.45, 0), ut=(-2, 24, 0), head=(4, -24, 0), R=(-0.5, -0.4, -0.6, 0.85),
                  rw=(0, 0, 40), L=(-0.45, -0.55, 0.2, 0.8), feet=stand(0.6)), ease="inout", label="gather",
          fx=[FX("ring", anchor="root", radius=4, dur=0.6, width=1.0, color="second")]),
        K(0.2, S(lt=(-4, -20, 0), lt_p=(0, -0.45, 0), ut=(-2, -22, 0), head=(4, 20, 0), R=(0.6, -0.3, 0.3, 0.85),
                 rw=(0, 0, -30), L=(-0.45, -0.55, 0.2, 0.8), feet=stand(0.6)), ease="inout"),
        # the forearm rises as the cobra's hood, the wrist bent like its head; the left palm toward the ally
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.2, 0.75, -0.45, 0.72),
                  rw=(-70, 0, 0), L=(-0.55, 0.05, -0.8, 1), lw=(0, 0, -20), feet=lunge("L", 1.0)),
          snap=0.15, hitstop=0.06, hit=True, mark="Release", label="release", sfx=[_K + "cobra"],
          fx=[FX("hero", shape="serpent", species="serpent", anchor="feet", dist=0, size=12, strike=0.1, dur=4.0,
                 color="second", color2="main"),
              FX("shield", anchor="root", radius=4, dur=4.0, color="second"),
              FX("cone", anchor="front", length=12, angle=25, dur=0.3, color="second")]),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.2, 0.72, -0.42, 0.72),
                  rw=(-60, 0, 0), L=(-0.53, 0.05, -0.78, 1), lw=(0, 0, -20), feet=lunge("L", 1.0)), hold=0.1),
        Tail("The cobra settles; he folds into the crossed arms, its hood swaying over his shoulder."),
        K(0.45, PHARAOH, ease="inout", hold=0.45),
    ], notes="Night: two fingers to his brow, the hand spirals round his waist as the cobra coils, the forearm rises "
             "as its hood and it spits fire; tail: the crossed arms."),
        strike=strike("cone", knock="back", power=3, reach=12, angle=25))},
    selector="hour", tap_variant="Day",
    hold_fx=[FX("zone", anchor="front", dist=30, radius=25, dur=0.4, loop=True, color="accent"),
             FX("charge", anchor="head", size=1.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Knives in the Seventh Hour
# Night (plain tap), stage 1 (lock ~1.2 s): one palm flat on the ground wakes the chaos serpent's coils in a 35-stud
# ring within 70 studs, he rises lifting both hands (the knives glint 0.8 s ahead: the warning) and hammers both fists
# down: the knives pin every enemy inside (tier 5, root 1.5 s).
# Recast (on hit, 0.8 s): The Ring Drawn Tight - he pulls his fists in through two more volleys: the ring collapses
# inward and the pinned are dragged 12 studs to its centre (tier 3), freed from the root there. Pinned where they
# stand, or bunched in the middle for the red beer and the barque.
# Day (V_Day): sunlight blades fall in a burning ring that collapses inward, pulling enemies 12 studs to the centre.
V = Move(
    tap=Clip([
        # one palm flat on the ground: the serpent's coils burst up in a ring
        K(0.26, S(lt=(-30, 0, 0), lt_p=(0, -1.45, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.3, -0.85, -0.5, 1),
                  rw=(60, 0, 0), L=(-0.55, -0.3, 0.3, 0.75), feet=kneel("L")), ease="in", hold=0.08,
          mark="VFX_Erupt", sfx=[_K + "coils"],
          fx=[FX("spikes", anchor="front", dist=40, pattern="ring", length=35, count=10, height=10, dur=1.4,
                 color="main"),
              FX("debris", anchor="front", dist=40, count=22, size=2.2, dur=1.4),
              FX("ring", anchor="front", dist=40, radius=35, dur=0.9, width=2.4, color="second"),
              FX("shake", intensity=0.5, dur=0.4)]),
        # he rises lifting both hands to call the knives down: they glint over the ring
        K(0.3, S(lt=(12, 0, 0), lt_p=(0, -0.15, 0), ut=(12, 0, 0), head=(-28, 0, 0), R=(0.35, 1, -0.2, 1),
                 rw=(20, 0, 0), L=(-0.35, 1, -0.2, 1), lw=(20, 0, 0), feet=tiptoe(0.55)), ease="inout",
          label="gather", hold=0.24, tremble=1.2, mark="VFX_Glint", sfx=[SFX(_K + "knives", delay=-0.1)],
          fx=[FX("zone", anchor="front", dist=40, radius=35, dur=1.2, runes=True, color="main"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=0.8, color="core", motif="star")]),
        # both fists hammered down: the knives fall and pin the ring
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -1.2, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(0.25, -0.75, -0.6, 1),
                 L=(-0.25, -0.75, -0.6, 1), feet=wide(1.15)),
          ease="in", hitstop=0.18, hit=True, label="release",
          fx=[FX("meteor", anchor="front", dist=40, radius=35, count=15, size=4, dur=1.0, color="core"),
              FX("pillar", anchor="front", dist=40, radius=12, height=120, sky=True, dur=0.8, color="main"),
              FX("cracks", anchor="front", dist=40, radius=35, dur=2.2, color="accent"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.8, dur=0.5)]),
        K(0.16, S(lt=(-26, 0, 0), lt_p=(0, -1.15, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(0.25, -0.72, -0.57, 1),
                  L=(-0.25, -0.72, -0.57, 1), feet=wide(1.15)), hold=0.06),
        Cut("The Ring Drawn Tight", window=0.8, on_hit=True,
            strike=strike("circle", knock="pull", power=12, radius=35, centre=40),
            notes="He pulls his fists in through two more volleys: the ring collapses inward and the pinned are "
                  "dragged 12 studs to its centre (tier 3), freed from the root there."),
        # a second and a third volley as he pulls his fists in, dragging the ring inward
        K(0.18, S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.45, -0.35, -0.1, 0.65),
                  L=(-0.45, -0.35, -0.1, 0.65), feet=wide(1.15)), ease="out", hitstop=0.08, hit=True,
          sfx=[_K + "knives"],
          fx=[FX("meteor", anchor="front", dist=36, radius=28, count=12, size=3, dur=1.0, color="main"),
              FX("ring", anchor="front", dist=40, radius=35, dur=0.6, width=2.0, color="core")]),
        K(0.18, S(lt=(-10, 0, 0), lt_p=(0, -0.85, 0), ut=(0, 0, 0), head=(0, 0, 0), R=(0.4, -0.15, 0.2, 0.5),
                  L=(-0.4, -0.15, 0.2, 0.5), feet=wide(1.15)), ease="out", hitstop=0.1, hit=True, payoff=True,
          fx=[FX("meteor", anchor="front", dist=32, radius=20, count=11, size=3, dur=1.0, color="accent"),
              FX("ring", anchor="front", dist=40, radius=12, dur=0.5, width=2.4, color="accent")]),
        K(0.14, S(lt=(-8, 0, 0), lt_p=(0, -0.82, 0), ut=(2, 0, 0), head=(-2, 0, 0), R=(0.38, -0.17, 0.18, 0.5),
                  L=(-0.38, -0.17, 0.18, 0.5), feet=wide(1.15)), hold=0.06),
        Tail("The crossed arms, watching the knives burn."),
        K(0.45, PHARAOH, ease="inout", hold=0.5,
          fx=[FX("zone", anchor="front", dist=36, radius=20, dur=2.0, color="accent")]),
    ], notes="Night: one palm on the ground wakes the coils in a ring, he rises with both hands up as the knives glint, "
             "hammers both fists down to pin it (stage 1); recast: The Ring Drawn Tight, the fists pulled in through "
             "two volleys; tail: the crossed arms."),
    strike=strike("circle", knock="none", power=6, radius=35, centre=40, at="VFX_Erupt"),
    # hold: the dial jumped to the next Sunset or Sunrise and both versions fired at once: pin and pull (80% each)
    release_strike=strike("circle", knock="pull", power=12, radius=35, centre=40),
    variants={"Day": Move(tap=Clip([
        # both palms raised to the noon sky: the blades of light gather overhead (the glint)
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-30, 0, 0), R=(0.45, 0.95, -0.25, 1),
                  rw=(30, 0, 0), L=(-0.45, 0.95, -0.25, 1), lw=(30, 0, 0), feet=wide(0.9)), ease="inout",
          label="gather", hold=0.24, tremble=1.0, mark="VFX_Glint", sfx=[_K + "noon_blades"],
          fx=[FX("zone", anchor="front", dist=40, radius=35, dur=1.0, runes=True, color="accent"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=0.8, color="core", motif="star")]),
        # thrown down and wide: a burning ring of noon blades falls
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.85, -0.35, -0.45, 1),
                 rw=(0, 0, -30), L=(-0.85, -0.35, -0.45, 1), lw=(0, 0, 30), feet=wide(1.15)),
          snap=0.15, hitstop=0.12, hit=True, mark="VFX_Erupt", label="release",
          fx=[FX("meteor", anchor="front", dist=40, radius=35, count=16, size=4, dur=1.0, color="core"),
              FX("ring", anchor="front", dist=40, radius=35, dur=0.9, width=3.0, color="accent"),
              FX("flash", intensity=0.35, dur=0.15, color="core")]),
        # the fists hauled in to his chest: the ring collapses inward, pulling them 12 studs to the centre
        K(0.18, S(lt=(8, 0, 0), lt_p=(0, -0.8, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.3, -0.05, -0.2, 0.45),
                  L=(-0.3, -0.05, -0.2, 0.45), feet=wide(1.15)), ease="out", hitstop=0.1, hit=True,
          fx=[FX("ring", anchor="front", dist=40, radius=12, dur=0.6, width=3.0, color="accent"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=0.8, color="accent", motif="spark"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.78, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.3, -0.07, -0.18, 0.45),
                  L=(-0.3, -0.07, -0.18, 0.45), feet=wide(1.15)), hold=0.08),
        Tail("The crossed arms, as the noon ring burns down."),
        K(0.45, PHARAOH, ease="inout", hold=0.5,
          fx=[FX("zone", anchor="front", dist=40, radius=14, dur=2.0, color="accent")]),
    ], notes="Day: both palms raised to the noon sky as the blades glint, thrown down and wide as they fall in a "
             "burning ring, the fists hauled in as it collapses inward (pull 12); tail: the crossed arms."),
        strike=strike("circle", knock="pull", power=12, radius=35, centre=40, at="VFX_Erupt"))},
    selector="hour", tap_variant="Night",
    hold_fx=[FX("zone", anchor="front", dist=40, radius=35, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=1.6, dur=0.4, loop=True, color="core")],
)

# =========================================================================================== F: Through the Twelve Gates
# Committed under super armour: night falls over his crossed arms (the 1.5 s windup, 120 studs); he rows the night boat
# through the gates, the chaos serpent rears at the edge and he drives a spear of light into it (tier 4); he rises 40
# studs as the sun (the change, i-frames), rains sunfire, and at the twelfth gate dawn explodes 60 studs from his
# flung-open arms (Ultimate, Payoff). Tail: he floats down into the crossed arms.
F = Move(
    tap=Clip([
        # night falls over his crossed arms, head bowed: twelve gates ring the field
        K(0.5, tweak(PHARAOH, head=(-26, 0, 0), lt_p=(0, -0.35, 0)), ease="inout", label="gather", hold=0.5,
          tremble=0.6, mark="SuperArmorStart@-0.5", sfx=[SFX(_K + "night_fall", delay=-0.5)],
          fx=[FX("darken", intensity=0.75, dur=7.0),
              FX("field", anchor="feet", radius=120, dur=6.0, color="second"),
              FX("ring", anchor="feet", radius=120, dur=1.4, width=3.0, count=2, color="second"),
              FX("summon", anchor="feet", dist=0, count=5, size=4, dur=3.0, color="second")]),
        # kneels in the night boat and rows through the gates
        K(0.3, ROW_REACH, ease="inout", label="release", mark="VFX_Night",
          fx=[FX("trail", anchor="root", dur=1.2, width=5.0, afterimages=5, color="second")]),
        K(0.26, ROW_PULL, ease="out", sfx=[_K + "oar"],
          fx=[FX("ring", anchor="feet", radius=40, dur=0.6, width=2.0, color="second")]),
        K(0.2, ROW_REACH, ease="inout"),
        K(0.26, ROW_PULL, ease="out", sfx=[_K + "oar"],
          fx=[FX("ring", anchor="feet", radius=60, dur=0.6, width=2.0, color="second")]),
        # the chaos serpent rears at the edge: he stands and lifts a spear of light in both hands
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.15, 0.85, 0.2, 0.9),
                 rw=(30, 0, 0), L=(0.05, 0.6, -0.15, 0.7), lw=(30, 0, 0), feet=lunge("L", 1.2)), ease="inout",
          hold=0.15, tremble=1.0, sfx=[_K + "coils"],
          fx=[FX("spikes", anchor="feet", pattern="ring", length=60, count=10, height=12, dur=1.4, color="main"),
              FX("debris", anchor="front", dist=30, count=20, size=2.2, dur=1.2)]),
        # ...and drives it down into the serpent
        K(0.1, S(lt=(-34, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(16, 0, 0), R=(0.1, -0.45, -0.9, 1),
                 rw=(-30, 0, 0), L=(-0.05, -0.2, -0.75, 0.8), lw=(-30, 0, 0), feet=lunge("L", 1.6)),
          ease="in", hitstop=0.18, hit=True, sfx=[_K + "sunspear"],
          fx=[FX("beam", anchor="hands", length=40, width=4.0, dur=0.6, color="main", impact=True),
              FX("burst", anchor="front", dist=30, size=4.0, count=34, dur=1.0, color="core", motif="star"),
              FX("shake", intensity=0.8, dur=0.45)]),
        # he rises as the sun (the change): 40 studs up, hands joined overhead as the disc
        K(0.6, S(lt=(8, 0, 0), lt_p=(0, 3.8, 0), ut=(8, 0, 0), head=(-16, 0, 0), R=(-0.25, 1, 0.05, 0.92),
                 rw=(0, 0, 40), L=(0.25, 1, 0.05, 0.92), lw=(0, 0, -40), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", mark=["ModelSwap", "VFX_Transform", "IFrameStart"], sfx=[_K + "sunrise"],
          fx=[FX("flash", intensity=0.5, dur=0.25, color="core"),
              FX("pillar", anchor="feet", radius=10, height=150, dur=1.0, color="accent"),
              FX("hero", shape="orb", species="sun", anchor="feet", dist=0, size=60, strike=0.96, dur=5.0,
                 color="accent", color2="core"),
              FX("rays", anchor="feet", radius=60, count=9, height=160, dur=2.2, color="accent")]),
        # raining sunfire: the disc pulsed down twice
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, 3.6, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(-0.2, 0.9, -0.3, 0.88),
                 rw=(0, 0, 40), L=(0.2, 0.9, -0.3, 0.88), lw=(0, 0, -40), feet=air(0.2, 0.2), legs=DIVE_AIR, air=True),
          ease="inout", hit=True, tier="Light", sfx=[_K + "noon_blades"],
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
          snap=0.15, hitstop=0.3, hit=True, payoff=True,
          mark=["Impact", "VFX_Ultimate", "IFrameEnd", "SuperArmorEnd@+0.3"], sfx=[_K + "dawn_blast"],
          fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
              FX("ring", anchor="feet", radius=60, dur=1.1, width=6.0, count=4, color="accent"),
              FX("burst", anchor="root", size=10.0, count=55, dur=1.6, color="accent", motif="star"),
              FX("burst", anchor="root", size=6.0, count=40, dur=1.4, color="main", motif="spark"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.2, S(lt=(14, 0, 0), lt_p=(0, 3.7, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.92, 0.42, 0.1, 1),
                 rw=(0, 0, 40), L=(-0.92, 0.42, 0.1, 1), lw=(0, 0, -40), feet=air(0.6, 0.3), legs=STAR_AIR, air=True),
          hold=0.1),
        Tail("He floats down into the crossed arms, glowing."),
        K(0.7, S(lt=(4, 0, 0), lt_p=(0, 0.9, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(-0.45, 0.45, -0.4, 0.45),
                 rw=(0, 0, 30), L=(0.45, 0.45, -0.4, 0.45), lw=(0, 0, -30), feet=air(0.3, 0.2), air=True),
          ease="inout"),
        K(0.35, PHARAOH, ease="in", mark="Land", hold=0.6,
          fx=[FX("ring", anchor="feet", radius=20, dur=0.8, width=2.4, color="accent"),
              FX("aura", anchor="root", size=2.4, dur=2.0, color="accent")]),
    ], notes="Night falls over his crossed arms, he rows the night boat through the gates, spears the chaos serpent, "
             "rises as the sun (the change) raining sunfire, and dawn explodes from his flung-open arms; tail: he "
             "floats down into the crossed arms."),
    strike=strike("circle", knock="back", power=25, at="VFX_Ultimate", radius=60),
    hold_fx=[FX("field", anchor="feet", radius=80, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Boat of a Million Years
OLD = S(lt=(-24, 0, 0), lt_p=(0, -0.55, 0), ut=(-22, 0, 0), head=(20, 0, 0), R=(0.35, -0.3, -0.7, 0.8),
        rw=(-30, 0, 0), L=(-0.3, -0.35, 0.45, 0.55), lw=(0, 0, 40), feet=stand(0.55))
AWAKEN = Clip([
    # old at evening: stooped, one hand on an unseen staff, the other at his back
    K(0.7, OLD, ease="inout", hold=0.6, tremble=0.5, sfx=[_K + "sunset"],
      fx=[FX("darken", intensity=0.6, dur=7.5),
          FX("aura", anchor="root", size=1.6, dur=1.6, color="second")]),
    # he sinks down into the night...
    K(0.7, S(lt=(-30, 0, 0), lt_p=(0, -1.55, 0), ut=(-24, 0, 0), head=(24, 0, 0), R=(0.3, -0.85, -0.5, 1),
             rw=(60, 0, 0), L=(-0.3, -0.85, -0.5, 1), lw=(60, 0, 0), feet=kneel("R")), ease="inout", hold=0.3,
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=1.2, color="second", motif="star")]),
    # ...and curls into the egg of the night, arms wrapped round himself
    K(0.6, S(lt=(-40, 0, 0), lt_p=(0, -1.85, 0), ut=(-30, 0, 0), head=(26, 0, 0), R=(-0.4, -0.2, -0.45, 0.5),
             rw=(0, 0, 40), L=(0.4, -0.2, -0.45, 0.5), lw=(0, 0, -40), feet=kneel("R"), legs=SEIZA), ease="inout",
      hold=0.7, tremble=1.0, sfx=[_K + "night_fall"],
      fx=[FX("shield", anchor="root", radius=5, dur=1.4, color="second"),
          FX("charge", anchor="root", size=4.0, dur=1.2, color="accent")]),
    # unfurls young at dawn, rising onto his toes, arms sweeping up
    K(0.7, S(lt=(12, 0, 0), lt_p=(0, 0.0, 0), ut=(12, 0, 0), head=(-26, 0, 0), R=(0.7, 0.7, -0.1, 1), rw=(0, 0, 30),
             L=(-0.7, 0.7, -0.1, 1), lw=(0, 0, -30), feet=tiptoe(0.5)), ease="inout", mark="VFX_Windup",
      sfx=[_K + "sunrise"],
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
      snap=0.12, mark=["ModelSwap", "VFX_Awaken"], sfx=[_K + "dawn_blast"],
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


# =========================================================================================== v5 extras
# The Twelve Hours, Sunrise (passing hour 12): a 30-stud dawn flare (tier 2) that cleanses his debuffs and heals 8%.
# Upper body over walking: the palms sweep up from his waist and open wide overhead.
SUNRISE = Extra("Sunrise", Clip([
    K(0.16, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(-0.3, -0.5, -0.5, 0.55),
              rw=(0, 0, 40), L=(0.3, -0.5, -0.5, 0.55), lw=(0, 0, -40), feet=stand(0.55)), ease="inout",
      tremble=1.0, fx=[FX("charge", anchor="root", size=2.4, dur=0.2, color="accent")]),
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(14, 0, 0), head=(-24, 0, 0), R=(0.75, 0.75, -0.1, 1),
             rw=(0, 0, 30), L=(-0.75, 0.75, -0.1, 1), lw=(0, 0, -30), feet=stand(0.55)),
      snap=0.15, hitstop=0.06, hit=True, mark="VFX_Sunrise", sfx=[_K + "sunrise"],
      fx=[FX("flash", intensity=0.5, dur=0.2, color="core"),
          FX("ring", anchor="feet", radius=30, dur=0.8, width=3.0, color="accent"),
          FX("rays", anchor="feet", radius=30, count=9, height=60, dur=1.2, color="accent")]),
    K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.72, 0.72, -0.1, 1),
             rw=(0, 0, 30), L=(-0.72, 0.72, -0.1, 1), lw=(0, 0, -30), feet=stand(0.55)), ease="out", hold=0.1),
    K(0.3, PHARAOH, ease="inout"),
], mask="upper", end_rest=False, notes="Sunrise (upper body): the palms sweep up from his waist and open wide overhead "
                                       "in the 30-stud dawn flare."),
    role="overlay", strike=strike("circle", knock="back", power=3, radius=30))

# The Twelve Hours, Sunset (passing hour 6 into Night): he lowers his head and folds into the crossed arms as the
# lapis trails gather round him (upper body).
SUNSET = Extra("Sunset", Clip([
    K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(18, 0, 0), R=(0.5, -0.7, 0.1, 0.9),
             rw=(0, 0, 20), L=(-0.5, -0.7, 0.1, 0.9), lw=(0, 0, -20), feet=stand(0.55)), ease="inout",
      sfx=[_K + "sunset"],
      fx=[FX("aura", anchor="root", size=1.8, dur=1.2, color="second")]),
    K(0.35, tweak(PHARAOH, head=(22, 0, 0)), ease="inout", hold=0.3),
    K(0.3, PHARAOH, ease="inout"),
], mask="upper", end_rest=False, notes="Sunset (upper body): the head lowered, the arms folded slowly into the crook "
                                       "and the flail as the lapis night gathers."), role="overlay")

# Passive, Old at Evening, Young at Dawn: an M1 from a player without Iron Will passes through him as heat shimmer. He
# barely leans aside, arms still crossed, his body wavering.
SHIMMER = Extra("HeatShimmer", Clip([
    K(0.08, S(lt=(4, -22, -14), lt_p=(0.25, -0.3, 0), ut=(6, -14, -12), head=(-10, 20, 14), R=(-0.45, 0.45, -0.4, 0.45),
              rw=(0, 0, 30), L=(0.45, 0.45, -0.4, 0.45), lw=(0, 0, -30), feet=stand(0.5)), snap=0.1,
      sfx=[_K + "shimmer"], mark="VFX_Shimmer",
      fx=[FX("aura", anchor="root", size=1.6, dur=0.6, color="accent")]),
    K(0.3, S(lt=(4, -20, -12), lt_p=(0.25, -0.3, 0), ut=(6, -12, -10), head=(-12, 16, 10), R=(-0.45, 0.45, -0.4, 0.45),
             rw=(0, 0, 30), L=(0.45, 0.45, -0.4, 0.45), lw=(0, 0, -30), feet=stand(0.5)), ease="inout", hold=0.1,
      tremble=1.4),
    K(0.3, PHARAOH, ease="inout", hold=0.1),
], notes="Passive: an M1 passes through him as heat shimmer; he barely leans aside, arms still crossed, wavering."),
    role="passive")

# Body tell of the dial: late in the day (hours 9-12) he idles old - leaning with both hands stacked on an unseen staff
# planted at his right, head bowed, breathing slow and tired (loop). At Sunrise he stands young again.
EVENING_A = S(lt=(-8, 10, 0), lt_p=(0, -0.4, 0), ut=(-14, -6, 0), head=(24, 4, 0), R=(0.35, -0.05, -0.55, 0.6),
              rw=(0, 0, -20), L=(0.22, 0.02, -0.55, 0.55), lw=(0, 0, -30), feet=stand(0.45))
EVENING = Extra("Evening", Clip([
    K(0, EVENING_A),
    K(0.8, tweak(EVENING_A, ut=(-8, -6, 0), head=(16, 2, 0), lt_p=(0, -0.37, 0)), ease="inout"),
    K(0.8, EVENING_A, ease="inout"),
], loop=True, notes="Late in the dial (loop): old, leaning with both hands stacked on an unseen staff at his right, "
                    "head bowed, a slow tired breath."), role="loop")

KIT = Kit("The Sun Who Sails", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SUNRISE, SUNSET, SHIMMER, EVENING],
          notes="God Tier, Element: the crossed arms of the crook and the flail, the boat always under him. v5: Day and "
                "Night versions of Z, C and V; Z Night with Haul Them In, X with Leap From the Prow, C Day with Let Her "
                "Rage, V Night with The Ring Drawn Tight.")
