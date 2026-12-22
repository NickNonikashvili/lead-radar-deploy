"""King Arthur (Fable Valor, Excalibur in the right hand, the left hand free): the once and future king.

Noble and ceremonial: upright carriage, chin up, the sword used for salutes, knighting taps and oaths as much as for
cuts, and every blow finished in a held, regal pose. v5: staged moves, contact hitstop, sound cues, extras
(plans/King_Arthur.json). Every clip is its own scene from the legend:
  M1   a forehand flat cut on a step, a backhand diagonal from over the left shoulder, a fencer's lunge-thrust with the
       free arm raised behind, and a two-handed crosscut from overhead on a hop.
  Z    Rightwise King Born: a javelin wind-up, Excalibur hurled 35 studs, the stone and anvil burst up round it, he
       points at it | recast: Draw the Sword (he flies to the stone and rips it free in a rising cut) | tail: the
       sword held up to the sky. Hold: a two-handed heave 55 studs. Outcome: Recall (no draw in time).
  X    Kneel, Rise a Knight: the blade raised flat overhead (the tell), laid on the left shoulder, swung over and laid on
       the right | tail: the point planted, both hands on the pommel. Hold: he knights an ally.
  C    The Grail Comes to Camelot: kneeling in prayer on the planted sword, his head snaps up at the thunderclap, he
       rises into the sunbeam and turns after the Grail round the rim | tail: the sword raised in both hands.
       Hold: Swear the Quest, the knights of light ride out.
  V    The Table with No Head: a leap and the sword driven into the floor (the table draws), the horn, the signal,
       swept down at the centre (the knights strike inward) | recast on hit: Blades Crossed | tail: the blade on his
       shoulder. Hold: the table forms round him and every blade thrusts outward.
  F    Thrice Brandished Above the Mere: he hurls Excalibur at the sky, sinks low as the samite arm rises, and conducts
       its three strokes - left, right, a leap and the overhead - then draws it under | tail: kneeling as the mere
       settles. Hold: the scabbard raised high while he conducts.
  Awaken  Rex Quondam: asleep on the barge to Avalon with his hands on the hilt; he wakes, sits up, rises through a
       kneel, lifts the sword to the sky (the change), sweeps his cloak round in a full turn and levels the blade.
  Extras  ScabbardWard (passive: the once-per-45 s save), SeatKnight (overlay: saluting each filled seat), Z Recall.
"""
from powers_v4_lib import *  # noqa: F401,F403

KID = "king_arthur/"

# ---- lying on his back (Avalon) and sitting up from it: the only reused leg sets --------------------------------
LYING = {"RightUpperLeg": (8, 0, 5), "RightLowerLeg": (-4, 0, 0), "RightFoot": (24, 0, 0),
         "LeftUpperLeg": (8, 0, -5), "LeftLowerLeg": (-4, 0, 0), "LeftFoot": (24, 0, 0)}
SIT_UP = {"RightUpperLeg": (80, 0, 6), "RightLowerLeg": (-28, 0, 0), "RightFoot": (14, 0, 0),
          "LeftUpperLeg": (84, 0, -6), "LeftLowerLeg": (-10, 0, 0), "LeftFoot": (14, 0, 0)}

# =========================================================================================== M1: four Excalibur cuts
M1 = [
    # 1. forehand flat cut, right to left at chest height, stepping in on the right foot
    Clip([
        K(0.14, S(lt=(2, -30, 0), lt_p=(0, -0.4, 0), ut=(4, -20, 0), R=(0.8, 0.3, 0.3, 0.8), aim=(0.55, 0.3, 0.8),
                  L=(-0.5, -0.3, -0.6, 0.8), feet=stand(0.7))),
        K(0.09, S(lt=(-12, 34, 0), lt_p=(0, -0.65, 0), ut=(-4, 24, 0), R=(-0.6, 0.0, -0.75, 0.95),
                  aim=(-0.95, 0.05, -0.3), L=(-0.7, -0.4, 0.4, 0.8), feet=lunge("R", 1.3)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=4, spin=1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="accent", motif="smoke")]),
        K(0.16, S(lt=(-8, 30, 0), lt_p=(0, -0.55, 0), ut=(-2, 20, 0), R=(-0.7, -0.15, -0.6, 0.9),
                  aim=(-0.9, -0.1, -0.35), L=(-0.7, -0.4, 0.35, 0.8), feet=lunge("R", 1.25)), hold=0.08),
    ], notes="Forehand flat cut on a step of the right foot."),
    # 2. backhand diagonal: from over the left shoulder down to low right, turning the hips to the right
    Clip([
        K(0.13, S(lt=(6, 30, 0), lt_p=(0, -0.35, 0), ut=(8, 20, 0), R=(-0.55, 0.7, 0.25, 0.75), aim=(-0.3, 0.55, 0.8),
                  L=(-0.6, -0.5, -0.3, 0.8), feet=lunge("L", 0.9))),
        K(0.09, S(lt=(-18, -34, 0), lt_p=(0, -0.75, 0), ut=(-8, -22, 0), R=(0.75, -0.55, -0.35, 0.95),
                  aim=(0.55, -0.35, -0.75), L=(-0.85, 0.1, 0.1, 0.85), feet=lunge("L", 1.4)),
          snap=0.18, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=-50, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="accent", motif="smoke")]),
        K(0.16, S(lt=(-12, -28, 0), lt_p=(0, -0.65, 0), ut=(-4, -18, 0), R=(0.7, -0.65, -0.2, 0.9),
                  aim=(0.5, -0.5, -0.65), L=(-0.85, 0.0, 0.1, 0.85), feet=lunge("L", 1.35)), hold=0.08),
    ], notes="Backhand diagonal from over the left shoulder to low right."),
    # 3. the fencer's lunge: free arm raised behind, a long low thrust
    Clip([
        K(0.13, S(lt=(4, -40, 0), lt_p=(0, -0.45, 0), ut=(4, -30, 0), head=(0, 40, 0), R=(0.55, -0.1, -0.5, 0.6),
                  aim=(0.1, 0.1, -1), L=(-0.7, 0.55, 0.35, 0.9), feet=lunge("R", 0.7))),
        K(0.09, S(lt=(-28, -20, 0), lt_p=(0, -0.9, 0), ut=(-8, -10, 0), head=(18, 20, 0), R=(0.1, -0.05, -1, 0.95),
                  aim=(-0.05, 0.12, -1), L=(-0.65, 0.6, 0.5, 0.92), feet=lunge("R", 1.75)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("beam", anchor="tip", length=12, width=1.2, dur=0.2, color="main"),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.35, color="accent", motif="spark")]),
        K(0.16, S(lt=(-22, -18, 0), lt_p=(0, -0.82, 0), ut=(-6, -8, 0), head=(12, 18, 0), R=(0.15, -0.1, -0.95, 0.9),
                  aim=(0.0, 0.1, -1), L=(-0.6, 0.55, 0.5, 0.9), feet=lunge("R", 1.7)), hold=0.08),
    ], notes="A fencer's lunge-thrust, free arm raised behind."),
    # 4. the two-handed crosscut: both hands on the hilt overhead on a hop, cut down across onto a long step
    Clip([
        K(0.15, S(lt=(10, -22, 0), lt_p=(0, 0.7, 0), ut=(8, -14, 0), head=(-6, 10, 0), R=(-0.78, 0.55, -0.3, 0.96),
                  aim=(0.55, 0.5, 0.65), L=(0.78, 0.55, -0.3, 0.96), feet=air(0.5, 0.5), air=True),
          hold=0.05, tremble=1.2),
        K(0.1, S(lt=(-26, 30, 0), lt_p=(0, -0.95, 0), ut=(-10, 18, 0), head=(14, -10, 0), R=(-0.75, -0.35, -0.55, 0.96),
                 aim=(-0.8, -0.3, -0.5), L=(0.75, -0.35, -0.55, 0.96), feet=lunge("L", 1.6)), ease="in",
          snap=0.22, hitstop=0.12, hit=True, mark="Land",
          fx=[FX("slash", anchor="root", radius=11, arc=200, tilt=28, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=2.2, count=20, dur=0.6, color="accent", motif="smoke"),
              FX("cone", anchor="front", length=10, angle=60, dur=0.4, color="main"),
              FX("shake", intensity=0.4, dur=0.25)]),
        K(0.18, S(lt=(-16, 24, 0), lt_p=(0, -0.8, 0), ut=(-4, 14, 0), R=(-0.7, -0.5, -0.45, 0.94),
                  aim=(-0.7, -0.45, -0.55), L=(0.7, -0.5, -0.45, 0.94), feet=lunge("L", 1.5)), hold=0.25),
    ], notes="Two-handed crosscut from overhead on a hop onto a long step; knocks back 6 studs. 0.35 s stagger."),
]

# =========================================================================================== Z: Rightwise King Born
Z = Move(
    tap=Clip([
        # the javelin wind-up: blade cocked over his head pointing ahead, free hand sighting the target
        K(0.2, S(lt=(14, -20, 0), lt_p=(0, -0.45, 0), ut=(10, -16, 0), head=(-4, 18, 0), R=(0.35, 0.75, 0.55, 0.85),
                 aim=(0.0, 0.25, -1), L=(0.05, 0.25, -1, 0.92), feet=lunge("L", 1.2)), ease="inout", label="gather",
          hold=0.12, tremble=1.6,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, color="main"),
              FX("ring", anchor="feet", radius=6, width=0.8, dur=0.4, color="second")]),
        # he hurls Excalibur, whipping his whole body through: it flies straight, 35 studs
        K(0.11, S(lt=(-26, 10, 0), lt_p=(0, -0.75, 0), ut=(-10, 8, 0), head=(18, -6, 0), R=(0.05, 0.1, -1, 0.95),
                  aim=(0.0, -0.4, -0.9), L=(-0.55, -0.6, 0.45, 0.85), feet=lunge("L", 1.7)), snap=0.2,
          mark=["Release", "PropDetach"], label="release", sfx=[KID + "sword_throw"],
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=35, speed=120, trail=True, impact=True,
                 color="main", motif="smoke"),
              FX("burst", anchor="hand_r", size=1.6, count=14, dur=0.5, color="accent", motif="spark"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # far off the stone and anvil burst up round the blade in a ring of gold letters (knockback 8)
        K(0.28, S(lt=(-16, 4, 0), lt_p=(0, -0.6, 0), ut=(-4, 2, 0), head=(10, 0, 0), R=(0.3, -0.5, -0.75, 0.8),
                  aim=(0.0, -0.4, -0.9), L=(-0.5, -0.6, 0.35, 0.8), feet=lunge("L", 1.5)), hold=0.06, hit=True,
          tier="Medium", sfx=[KID + "stone_burst"],
          fx=[FX("debris", anchor="front", dist=35, count=18, size=2.0, dur=1.4),
              FX("burst", anchor="front", dist=35, size=4.0, count=30, dur=0.9, color="second", motif="rock"),
              FX("ring", anchor="front", dist=35, radius=8, width=2.0, dur=1.6, color="main"),
              FX("burst", anchor="front", dist=35, size=3.0, count=20, dur=1.6, color="main", motif="glyph")]),
        # upright again, the free hand pointing at the stone where his sword stands: the ready pose
        K(0.2, S(lt=(2, -10, 0), lt_p=(0, -0.4, 0), ut=(4, -6, 0), head=(-4, 8, 0), R=(0.6, -0.6, 0.0, 0.8),
                 aim=(0.3, -0.5, -0.8), L=(0.0, 0.2, -1, 0.95), feet=lunge("L", 1.1)), ease="inout", hold=0.1),
        Cut("Draw the Sword", window=1.5, reoffer=4.0,
            strike=strike("circle", knock="up", power=6, radius=12),
            motion=leap("VFX_Fly", "PropAttach", 35, 8),
            notes="He flies 35 studs to the stone and rips Excalibur free in a rising cut: a 12-stud arc that pops "
                  "enemies 6 studs up (Payoff) and shields every Sworn ally within 35 studs for 6% max health. Skip "
                  "it and the sword flies back to his hand (Recall), keeping his ground and the 20% refund."),
        # he flies after it, arms reaching
        K(0.24, S(lt=(-34, 0, 0), lt_p=(0, 2.6, 0), ut=(-8, 0, 0), head=(24, 0, 0), R=(0.25, 0.1, -1, 0.9),
                  aim=(0.0, 0.5, -0.85), L=(-0.25, 0.1, -1, 0.9), legs=DIVE_AIR, air=True), mark="VFX_Fly@-0.18",
          fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=5, color="accent")]),
        # down at the stone, both hands on the hilt, straining like the barons who failed
        K(0.16, S(lt=(-22, 0, 0), lt_p=(0, -1.25, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(-0.6, -0.65, -0.45, 0.95),
                  aim=(0.0, -1, -0.15), L=(0.6, -0.65, -0.45, 0.95), feet=wide(1.05)), ease="in",
          mark=["Land", "PropAttach"], hold=0.12, tremble=2.4,
          fx=[FX("ring", anchor="feet", radius=10, width=1.6, dur=0.5, color="main"),
              FX("charge", anchor="tip", size=2.6, dur=0.3, color="main")]),
        # it comes free: the rising cut, up onto his toes, the bright ringing note
        K(0.11, S(lt=(16, 0, 0), lt_p=(0, 0.7, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(-0.5, 0.75, -0.4, 0.95),
                  aim=(0.0, 0.95, 0.25), L=(0.5, 0.75, -0.4, 0.95), feet=air(0.4, 0.4), air=True),
          snap=0.2, hit=True, tier="Heavy", payoff=True, sfx=[KID + "sword_draw"],
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=88, spin=-1, width=2.4, dur=0.35, color="main",
                 particles=True),
              FX("flash", intensity=0.5, dur=0.18, color="core"),
              FX("burst", anchor="tip", size=3.0, count=30, dur=0.7, color="core", motif="spark"),
              FX("ring", anchor="feet", radius=35, width=2.0, dur=0.9, color="main"),
              FX("shake", intensity=0.55, dur=0.3)]),
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.45, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.35, 0.55, -0.5, 0.9),
                 aim=(0.0, 0.9, -0.4), L=(0.7, -0.2, -0.5, 0.8), feet=stand(0.7)), ease="in", mark="Land",
          hold=0.1),
        Tail("Rightwise king born: the sword held up to the sky, a fist at his chest."),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.3, 0.9, -0.2, 0.95),
                 aim=(-0.1, 1, 0.2), L=(0.8, -0.1, -0.5, 0.8), feet=stand(0.7)), ease="inout", hold=0.6,
          fx=[FX("rays", anchor="feet", radius=20, count=7, height=150, dur=1.8, color="main"),
              FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="accent", motif="smoke")]),
    ], notes="Javelin wind-up, Excalibur hurled 35 studs at 0.50 s, the stone bursts up round it (0.78 s), he points "
             "at it (stage 1, 1.16 s); recast: Draw the Sword (he flies to the stone and rips it free in a rising "
             "cut); tail: the sword held up to the sky."),
    # the hold: a two-handed heave throws it 55 studs into a bigger stone the barons strain at
    release=Clip([
        K(0.14, S(lt=(16, -6, 0), lt_p=(0, -0.45, 0), ut=(12, -4, 0), head=(-6, 6, 0), R=(-0.45, 0.8, 0.35, 0.9),
                  aim=(0.0, 0.4, -0.9), L=(0.45, 0.8, 0.35, 0.9), feet=lunge("L", 1.3)), ease="inout"),
        K(0.12, S(lt=(-28, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(-0.1, 0.1, -1, 0.95),
                  aim=(0.0, -0.3, -0.95), L=(0.1, 0.1, -1, 0.95), feet=lunge("L", 1.8)), snap=0.2,
          mark=["Release", "PropDetach"], sfx=[KID + "sword_throw"],
          fx=[FX("projectile", anchor="hands", size=4.0, range=55, speed=140, trail=True, impact=True,
                 color="main", motif="smoke"),
              FX("burst", anchor="hands", size=2.0, count=18, dur=0.5, color="accent", motif="spark"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # the great stone heaves up at 55 studs: a 14-stud burst, the sword standing in it for 4 s
        K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.3, -0.6, -0.6, 0.85),
                 aim=(0.0, -0.5, -0.85), L=(-0.3, -0.6, -0.6, 0.85), feet=lunge("L", 1.6)), hit=True, tier="Medium",
          sfx=[KID + "stone_burst"],
          fx=[FX("debris", anchor="front", dist=55, count=24, size=2.6, dur=1.6),
              FX("burst", anchor="front", dist=55, size=5.0, count=36, dur=1.0, color="second", motif="rock"),
              FX("ring", anchor="front", dist=55, radius=14, width=2.4, dur=1.0, color="main"),
              FX("zone", anchor="front", dist=55, radius=10, dur=4.0, runes=True, color="main")]),
        # chin up, he points at it: let the barons strain at the hilt
        K(0.3, S(lt=(4, -12, 0), lt_p=(0, -0.35, 0), ut=(6, -8, 0), head=(-8, 10, 0), R=(0.6, -0.6, 0.0, 0.8),
                 aim=(0.3, -0.5, -0.8), L=(0.0, 0.25, -1, 0.95), feet=stand(0.7)), ease="inout", hold=0.45),
    ], notes="Hold: a two-handed heave from behind his head throws Excalibur 55 studs; a bigger stone heaves up "
             "(14-stud burst) and the sword stands in it 4 s, slowing everyone within 10 studs."),
    strike=strike("circle", knock="back", power=8, radius=8, centre=35),
    release_strike=strike("circle", knock="back", power=8, radius=14, centre=55),
    hold_fx=[FX("charge", anchor="tip", size=2.6, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=8, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== X: Kneel, Rise a Knight
X = Move(
    tap=Clip([
        # the tell: the blade raised flat overhead, hand on his belt
        K(0.22, S(lt=(8, 10, 0), lt_p=(0, -0.25, 0), ut=(10, 8, 0), head=(-6, -6, 0), R=(-0.2, 0.9, -0.3, 0.92),
                  aim=(-0.9, 0.3, 0.2), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.55)), ease="inout",
          label="gather", hold=0.12, tremble=1.4, sfx=[KID + "blade_raise"],
          fx=[FX("charge", anchor="tip", size=2.0, dur=0.3, color="main"),
              FX("burst", anchor="tip", size=1.2, count=10, dur=0.5, color="second", motif="star")]),
        # tap: the flat laid on the left shoulder of the one before him
        K(0.12, S(lt=(-16, 22, 0), lt_p=(0, -0.65, 0), ut=(-6, 14, 0), head=(10, -10, 0), R=(-0.5, 0.05, -0.85, 0.95),
                  aim=(-0.7, -0.35, -0.6), L=(0.3, -0.95, 0.1, 0.85), feet=lunge("L", 1.1)), ease="in",
          snap=0.12, hit=True, tier="Medium", label="release", sfx=[KID + "flat_tap"],
          fx=[FX("ring", anchor="front", dist=6, radius=12, width=1.6, dur=0.6, color="second"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="main", motif="star"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # the blade swung up and over
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), R=(0.15, 0.95, -0.2, 0.92), aim=(0.2, 0.55, 0.8),
                  L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
        # tap: the flat laid on the right shoulder: they are pressed to one knee (Kneel)
        K(0.12, S(lt=(-16, -22, 0), lt_p=(0, -0.65, 0), ut=(-6, -14, 0), head=(10, 10, 0), R=(0.55, 0.05, -0.85, 0.95),
                  aim=(0.7, -0.35, -0.6), L=(0.3, -0.95, 0.1, 0.85), feet=lunge("R", 1.1)), ease="in",
          snap=0.12, hit=True, tier="Heavy", sfx=[KID + "flat_tap", KID + "kneel"],
          fx=[FX("ring", anchor="front", dist=6, radius=12, width=2.4, count=2, dur=0.6, color="second"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="main", motif="star"),
              FX("flash", intensity=0.2, dur=0.1, color="core")]),
        # the blade held level before him, free hand open: the ready pose
        K(0.18, S(lt=(-4, -8, 0), lt_p=(0, -0.45, 0), ut=(0, -6, 0), head=(0, 6, 0), R=(0.4, -0.1, -0.8, 0.85),
                  aim=(-0.2, 0.15, -1), L=(-0.5, -0.5, -0.3, 0.8), feet=lunge("R", 0.9)), ease="inout", hold=0.1),
        Tail("Arise: the point planted before him, both hands on the pommel, chin up."),
        K(0.35, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(-0.65, -0.55, -0.5, 0.92),
                  aim=(0.0, -1, -0.15), L=(0.65, -0.55, -0.5, 0.92), feet=wide(0.8)), ease="inout", hold=0.6,
          fx=[FX("ring", anchor="feet", radius=12, width=1.6, dur=0.9, color="second"),
              FX("aura", anchor="root", size=1.6, dur=1.4, color="second")]),
    ], notes="Blade raised flat overhead (the 0.34 s tell), laid on the left shoulder (0.53 s), swung over and laid "
             "on the right (0.88 s): Kneel (stage 1, 1.16 s); tail: the point planted, hands on the pommel."),
    # the hold: he knights an ally: two gentle taps, then the salute
    release=Clip([
        K(0.22, S(lt=(-6, 14, 0), lt_p=(0, -0.4, 0), ut=(-2, 10, 0), head=(6, -8, 0), R=(-0.35, 0.35, -0.8, 0.85),
                  aim=(-0.8, 0.0, -0.55), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.6)), ease="inout",
          sfx=[KID + "flat_tap"],
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=0.6, color="main", motif="star")]),
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), R=(0.1, 0.8, -0.4, 0.9), aim=(0.3, 0.4, -0.85),
                  L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
        K(0.22, S(lt=(-6, -14, 0), lt_p=(0, -0.4, 0), ut=(-2, -10, 0), head=(6, 8, 0), R=(0.45, 0.35, -0.8, 0.85),
                  aim=(0.8, 0.0, -0.55), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.6)), ease="inout",
          sfx=[KID + "flat_tap"],
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=0.6, color="main", motif="star")]),
        # rise, Sir Knight: the hilt raised to his lips, the blade straight up in salute
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.2, 0.55, -0.55, 0.6),
                 aim=(0.0, 1, 0.05), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.6)), ease="inout", hold=0.5,
          hit=(0.0, 0.05), tier="Light", sfx=[KID + "seat_filled"],
          fx=[FX("pillar", anchor="front", dist=6, radius=3, height=60, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=1.2, color="main", motif="star"),
              FX("aura", anchor="root", size=1.4, dur=1.2, color="main")]),
    ], notes="Hold: he knights an ally: the flat laid gently on the left shoulder, then the right, then the hilt "
             "raised to his lips in salute as a gold surcoat with a red dragon settles on them."),
    strike=strike("cone", knock="down", power=9, reach=12, angle=90),
    release_strike=strike("cone", knock="none", power=0, reach=30, angle=40, damage=False),
    hold_fx=[FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="second"),
             FX("aura", anchor="root", size=1.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Grail Comes to Camelot
C = Move(
    tap=Clip([
        # kneeling in prayer, both hands on the hilt of the planted sword, head bowed; the sky darkens
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -1.4, 0), ut=(-8, 0, 0), head=(-20, 0, 0), R=(-0.7, -0.3, -0.6, 0.9),
                 aim=(0.0, -1, -0.2), L=(0.7, -0.3, -0.6, 0.9), feet=kneel("R")), ease="inout", label="gather",
          hold=0.12, tremble=0.8,
          fx=[FX("darken", intensity=0.4, dur=4.4),
              FX("ring", anchor="feet", radius=24, width=1.0, dur=0.5, color="second"),
              FX("charge", anchor="hands", size=2.4, dur=0.3, color="main")]),
        # the thunderclap: his head snaps up and the 24-stud sunbeam falls around him
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, -1.35, 0), ut=(6, 0, 0), head=(-22, 0, 0), R=(-0.7, -0.3, -0.6, 0.9),
                 aim=(0.0, -1, -0.2), L=(0.7, -0.3, -0.6, 0.9), feet=kneel("R")), snap=0.2, hit=True, tier="Light",
          sfx=[KID + "thunderclap"],
          fx=[FX("flash", intensity=0.6, dur=0.2, color="core"),
              FX("lightning", anchor="feet", dist=10, count=5, dur=0.35, color="second", sky=True),
              FX("pillar", anchor="feet", radius=24, height=160, dur=1.0, color="main"),
              FX("zone", anchor="feet", radius=24, dur=4.0, dome=True, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # he rises into the light, the free hand reaching for the veiled Grail, the sword lifted
        K(0.3, S(lt=(10, 14, 0), lt_p=(0, -0.2, 0), ut=(10, 8, 0), head=(-18, -10, 0), R=(0.35, 0.85, -0.25, 0.92),
                 aim=(-0.1, 1, 0.2), L=(-0.45, 0.65, -0.6, 0.95), feet=stand(0.6)), ease="inout", hit=True,
          tier="Light", label="release", sfx=[KID + "grail_hum"],
          fx=[FX("summon", anchor="front", dist=12, count=1, size=3, dur=3.6, color="second"),
              FX("burst", anchor="root", size=4.0, count=30, dur=1.2, color="main", motif="star")]),
        # a full turn following the Grail as it glides round the rim of the beam
        K(0.6, S(lt=(8, 14, 0), lt_p=(0, -0.3, 0), ut=(8, 8, 0), head=(-14, -10, 0), R=(0.35, 0.85, -0.25, 0.92),
                 aim=(-0.1, 1, 0.2), L=(-0.7, 0.45, -0.4, 0.95), feet=stand(0.6)), ease="inout", spin=360,
          hit=(-0.3, -0.1), tier="Light",
          fx=[FX("ring", anchor="feet", radius=24, width=1.6, dur=1.0, color="accent", delay=-0.4),
              FX("burst", anchor="root", size=5.0, count=30, dur=1.2, color="second", motif="star", delay=-0.3)]),
        Tail("Both hands on the hilt, the sword raised straight up into the light as the beam pours down."),
        K(0.3, S(lt=(14, 0, 0), lt_p=(0, -0.25, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(-0.78, 0.55, -0.3, 0.96),
                 aim=(0.0, 1, 0.15), L=(0.78, 0.55, -0.3, 0.96), feet=wide(0.8)), snap=0.1, hold=0.55, tremble=1.0,
          fx=[FX("flash", intensity=0.3, dur=0.15, color="core"),
              FX("rays", anchor="feet", radius=24, count=9, height=160, dur=1.8, color="main"),
              FX("burst", anchor="tip", size=3.0, count=24, dur=1.4, color="core", motif="star")]),
    ], notes="Kneels in prayer on the planted sword, his head snaps up at the thunderclap as the beam falls (0.49 s), "
             "rises into it reaching for the Grail and turns after it round the rim (stage 1, 1.39 s); tail: the "
             "sword raised in both hands."),
    # the hold: Swear the Quest: a knight of light rides out to each enemy, one per filled seat
    release=Clip([
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.2, 0.55, -0.55, 0.6),
                 aim=(0.0, 1, 0.05), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.65)), ease="inout", hold=0.3,
          tremble=0.8, sfx=[KID + "grail_hum"],
          fx=[FX("aura", anchor="root", size=1.8, dur=1.2, color="main"),
              FX("charge", anchor="tip", size=2.4, dur=0.4, color="main")]),
        # the sword swept out in a wide arc round the circle: the knights ride out
        K(0.16, S(lt=(-10, 30, 0), lt_p=(0, -0.55, 0), ut=(-4, 20, 0), head=(4, -20, 0), R=(-0.7, 0.2, -0.65, 0.95),
                  aim=(-0.9, 0.2, -0.4), L=(0.5, -0.6, 0.3, 0.8), feet=wide(1.0)), ease="inout",
          sfx=[KID + "quest_ride"],
          fx=[FX("summon", anchor="feet", dist=8, count=6, size=3, dur=1.2, color="main"),
              FX("ring", anchor="feet", radius=40, width=1.6, dur=1.0, color="main")]),
        K(0.36, S(lt=(-10, -30, 0), lt_p=(0, -0.55, 0), ut=(-4, -20, 0), head=(4, 20, 0), R=(0.8, 0.2, -0.5, 0.95),
                  aim=(0.9, 0.2, -0.4), L=(-0.5, -0.6, 0.3, 0.8), feet=wide(1.0)), ease="inout",
          fx=[FX("trail", anchor="tip", dur=0.4, width=2.0, afterimages=0, color="main"),
              FX("burst", anchor="feet", size=6.0, count=40, dur=1.2, color="main", motif="star")]),
        # and levelled straight ahead: go
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.2, 0.1, -1, 0.95),
                  aim=(0.0, 0.15, -1), L=(-0.6, -0.4, 0.2, 0.85), feet=lunge("R", 1.3)), snap=0.15, hold=0.5,
          hit=(0.0, 0.05), tier="Light",
          fx=[FX("beam", anchor="tip", length=40, width=0.8, dur=0.5, color="main")]),
    ], notes="Hold: Swear the Quest: the hilt raised to his lips, the sword swept round the circle as a knight of "
             "light rides out to each enemy (one per filled seat, max 6), then levelled ahead."),
    strike=strike("circle", knock="none", power=8, radius=24),
    release_strike=strike("circle", knock="none", power=0, radius=40, damage=False),
    hold_fx=[FX("pillar", anchor="feet", radius=10, height=80, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Table with No Head
V = Move(
    tap=Clip([
        # a leap, the sword reversed point-down above him in both hands
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(-0.75, 0.5, -0.4, 0.96),
                 aim=(0.0, -1, 0.15), L=(0.75, 0.5, -0.4, 0.96), feet=air(0.5, 0.7), air=True)),
        # driven into the floor from one knee: the round table and 12 seat-marks draw on the ground (1 s)
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -1.45, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(-0.65, -0.6, -0.5, 0.96),
                  aim=(0.0, -1, -0.1), L=(0.65, -0.6, -0.5, 0.96), feet=kneel("L")), ease="in", mark="VFX_Table",
          sfx=[KID + "table_draw"],
          fx=[FX("zone", anchor="front", dist=30, radius=40, dur=1.0, runes=True, color="main"),
              FX("ring", anchor="front", dist=30, radius=40, width=2.4, dur=1.0, color="second"),
              FX("hero", shape="army", species="army", anchor="feet", dist=30, size=40, strike=0.98, dur=2.6,
                 color="main", color2="second"),
              FX("cracks", anchor="feet", radius=10, dur=1.4, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the hunting horn at his lips as knights of light rise at every filled seat
        K(0.24, S(lt=(8, -10, 0), lt_p=(0, -0.3, 0), ut=(12, -6, 0), head=(-20, 0, 0), R=(0.6, -0.55, -0.35, 0.85),
                  aim=(0.35, -0.15, -0.95), L=(0.85, 0.4, -0.35, 0.88), feet=stand(0.7)), ease="inout",
          label="gather", hold=0.28, tremble=1.2, sfx=[KID + "horn"],
          fx=[FX("ring", anchor="head", radius=4, width=0.8, count=3, dur=1.0, air=True, color="main")]),
        # the sword up as the signal
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.45, 0.75, -0.45, 0.95),
                  aim=(0.0, 0.9, 0.4), L=(-0.7, 0.1, -0.6, 0.85), feet=stand(0.7)), snap=0.15, label="release"),
        # swept down to point at the centre: every knight strikes inward at once (pull 10)
        K(0.18, S(lt=(-24, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, -0.3, -0.95, 0.95),
                  aim=(-0.1, 0.2, -1), L=(-0.6, 0.2, -0.6, 0.85), feet=lunge("R", 1.5)), snap=0.2, hit=True,
          tier="Heavy", sfx=[KID + "blades_strike"],
          fx=[FX("spikes", anchor="front", dist=30, pattern="ring", length=40, count=12, height=10, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=30, size=6.0, count=40, dur=0.9, color="core", motif="glyph"),
              FX("ring", anchor="front", dist=30, radius=40, width=3.0, count=2, dur=0.7, color="main"),
              FX("shake", intensity=0.75, dur=0.4)]),
        # still pointing at the centre: the ready pose
        K(0.12, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.25, -0.2, -0.9, 0.92),
                  aim=(-0.1, 0.1, -1), L=(-0.6, 0.0, -0.6, 0.85), feet=lunge("R", 1.4)), ease="inout", hold=0.04),
        Cut("Blades Crossed", window=0.7, on_hit=True,
            strike=strike("circle", knock="down", power=8, radius=12, centre=30),
            notes="The knights' blades cross over the centre where they were pulled: a crash of steel on the whole "
                  "cluster (tier 2, Payoff, knockdown). Skip it to keep the 20% refund and let them scatter."),
        # held crosswise overhead in both hands as the blades cross with a crash of steel
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.55, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(-0.45, 0.85, -0.25, 0.95),
                  aim=(-1, 0.05, -0.1), L=(0.45, 0.85, -0.25, 0.95), feet=wide(1.05)), snap=0.15, hit=True,
          tier="Medium", payoff=True, sfx=[KID + "blades_cross"],
          fx=[FX("burst", anchor="front", dist=30, size=5.0, count=36, dur=0.8, color="accent", motif="spark"),
              FX("pillar", anchor="front", dist=30, radius=12, height=60, dur=0.6, color="main"),
              FX("flash", intensity=0.35, dur=0.15, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(-0.4, 0.75, -0.3, 0.92),
                 aim=(-1, 0.1, -0.1), L=(0.4, 0.75, -0.3, 0.92), feet=wide(1.0)), ease="inout", hold=0.1),
        Tail("He rests the blade on his shoulder and surveys the table."),
        K(0.35, S(lt=(4, 16, 0), lt_p=(0, -0.35, 0), ut=(6, 10, 0), head=(-6, -16, 0), R=(-0.35, 0.3, -0.2, 0.5),
                  aim=(0.3, 0.45, 0.85), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=30, dur=2.0, color="second", motif="glyph")]),
    ], notes="Leaps and drives the sword into the floor (the table draws at 0.32 s), the horn, the signal, points "
             "the knights inward at 1.30 s (pull 10) (stage 1, 1.46 s); recast on hit: Blades Crossed (the crash "
             "over the centre); tail: the blade on his shoulder."),
    # the hold: Arthur takes the centre himself, every blade turned outward
    release=Clip([
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(-0.6, -0.6, -0.5, 0.95),
                  aim=(0.0, -1, -0.1), L=(0.6, -0.6, -0.5, 0.95), feet=wide(1.1)), snap=0.15, mark="VFX_Table",
          sfx=[KID + "table_draw"],
          fx=[FX("zone", anchor="feet", radius=30, dur=1.2, runes=True, color="main"),
              FX("ring", anchor="feet", radius=30, width=2.4, dur=1.0, color="second"),
              FX("cracks", anchor="feet", radius=12, dur=1.4, color="main")]),
        # hands on the pommel, chin up, as every knight turns its blade outward
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.6, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.6, -0.55, -0.5, 0.92),
                 aim=(0.0, -1, -0.1), L=(0.6, -0.55, -0.5, 0.92), feet=wide(1.1)), ease="inout", hold=0.2,
          tremble=1.2, sfx=[KID + "horn"],
          fx=[FX("aura", anchor="root", size=2.0, dur=1.0, color="main")]),
        # he wrenches the sword up and sweeps it round at waist height: every blade thrusts out, 20 studs
        K(0.4, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.9, -0.1, -0.3, 0.95),
                 aim=(0.95, 0.0, -0.2), L=(-0.7, -0.3, -0.4, 0.85), feet=wide(1.05)), spin=360, hit=(-0.2, 0.0),
          tier="Heavy", sfx=[KID + "blades_strike"],
          fx=[FX("slash", anchor="root", radius=30, arc=360, tilt=0, spin=1, width=3.0, dur=0.4, color="main",
                 particles=True, delay=-0.2),
              FX("ring", anchor="feet", radius=30, width=3.0, count=2, dur=0.7, color="main"),
              FX("shield", anchor="root", radius=30, dur=1.0, color="second"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.35, S(lt=(4, 16, 0), lt_p=(0, -0.35, 0), ut=(6, 10, 0), head=(-6, -16, 0), R=(-0.35, 0.3, -0.2, 0.5),
                  aim=(0.3, 0.45, 0.85), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.45),
    ], notes="Hold: he drives the sword in at his own feet and the 30-stud table forms round him; he wrenches it up "
             "and sweeps it round as every knight thrusts outward (knockback 20); Sworn allies inside are shielded."),
    strike=strike("circle", knock="pull", power=11, radius=40, centre=30),
    release_strike=strike("circle", knock="back", power=20, radius=30),
    hold_fx=[FX("zone", anchor="feet", radius=30, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Thrice Brandished
F_GATHER = S(lt=(6, 0, 0), lt_p=(0, -1.2, 0), ut=(8, 0, 0), head=(-18, 0, 0), R=(0.6, 0.35, -0.7, 0.9),
             aim=(0.6, 0.6, -0.5), L=(-0.6, 0.35, -0.7, 0.9), feet=wide(1.1))
F = Move(
    tap=Clip([
        # a deep crouch, then Excalibur hurled straight up at the sky
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -1.15, 0), ut=(-8, 0, 0), head=(-6, 0, 0), R=(0.4, -0.6, -0.5, 0.75),
                 aim=(0.0, 0.6, -0.8), L=(-0.4, -0.6, -0.5, 0.75), feet=squat(1.0)), ease="inout", hold=0.1,
          tremble=1.4, mark="SuperArmorStart@-0.2",
          fx=[FX("darken", intensity=0.5, dur=7.0, delay=-0.2),
              FX("charge", anchor="tip", size=3.0, dur=0.3, color="second")]),
        # the sword flies up and lake mist floods 70 studs as a bell tolls (1.2 s)
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, 0.5, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.25, 0.92, -0.3, 0.95),
                  aim=(0.0, 1, 0.25), L=(-0.6, -0.2, -0.5, 0.85), feet=air(0.4, 0.3), air=True), snap=0.15,
          mark=["Release", "PropDetach"], sfx=[KID + "mere_bell"],
          fx=[FX("pillar", anchor="feet", radius=4, height=160, dur=0.6, color="second"),
              FX("field", anchor="feet", radius=70, dur=5.0, color="main"),
              FX("ring", anchor="feet", radius=70, width=2.4, dur=1.2, color="accent"),
              FX("burst", anchor="feet", size=10.0, count=50, dur=1.6, color="second", motif="smoke")]),
        # sunk low over the mere, palms raised to it: the arm in white samite rises with the 60-stud blade
        K(0.4, F_GATHER, ease="inout", label="gather", hold=0.5, tremble=1.0,
          fx=[FX("hero", shape="hand", species="hand", anchor="feet", dist=20, size=60, strike=0.6, dur=3.8,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=40, width=1.6, count=3, dur=1.2, color="accent"),
              FX("slash", anchor="root", radius=60, arc=200, tilt=4, spin=1, width=1.0, dur=0.4, color="dark",
                 delay=0.5)]),
        # the first stroke, LEFT (traced in mist first): he sweeps the whole lake with it, low and wide
        K(0.2, S(lt=(-16, 26, 0), lt_p=(0, -0.85, 0), ut=(-6, 30, 0), head=(10, -14, 0), R=(-0.7, -0.35, -0.6, 0.95),
                 aim=(-0.95, -0.15, -0.3), L=(-0.85, 0.2, 0.3, 0.85), feet=wide(1.05)), snap=0.2, hit=True,
          tier="Heavy", label="release", sfx=[KID + "samite_stroke"],
          fx=[FX("slash", anchor="root", radius=60, arc=200, tilt=4, spin=1, width=5.0, dur=0.6, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=20, size=5.0, count=34, dur=0.9, color="main", motif="drop"),
              FX("slash", anchor="root", radius=60, arc=220, tilt=-18, spin=-1, width=1.0, dur=0.3, color="dark",
                 delay=0.05),
              FX("shake", intensity=0.7, dur=0.35)]),
        # the second stroke, RIGHT: high, with a turn of the whole body
        K(0.32, S(lt=(-6, -34, 0), lt_p=(0, -0.5, 0), ut=(2, -24, 0), head=(0, 14, 0), R=(0.85, 0.35, -0.4, 0.95),
                  aim=(0.85, 0.45, -0.25), L=(0.55, -0.4, -0.6, 0.85), feet=wide(1.05)), spin=-360,
          hit=(-0.06, 0.12), tier="Heavy", sfx=[KID + "samite_stroke"],
          fx=[FX("slash", anchor="root", radius=60, arc=220, tilt=-18, spin=-1, width=5.0, dur=0.6, color="second",
                 particles=True, delay=-0.1),
              FX("burst", anchor="front", dist=20, size=5.0, count=34, dur=0.9, color="main", motif="drop"),
              FX("shake", intensity=0.7, dur=0.35)]),
        # a leap, both arms high (the overhead traced in mist)
        K(0.22, S(lt=(14, 0, 0), lt_p=(0, 3.2, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(-0.6, 0.75, -0.2, 0.96),
                  aim=(0.0, 0.5, 0.9), L=(0.6, 0.75, -0.2, 0.96), feet=air(0.5, 0.9), air=True), hold=0.15,
          tremble=1.6, mark="VFX_Top",
          fx=[FX("slash", anchor="root", radius=60, arc=180, tilt=88, spin=-1, width=1.0, dur=0.3, color="dark")]),
        # the third stroke, OVERHEAD, with an echo-blade for every filled seat: down onto one knee
        K(0.16, S(lt=(-36, 0, 0), lt_p=(0, -1.5, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(-0.6, -0.55, -0.6, 0.96),
                  aim=(0.0, -0.8, -0.6), L=(0.6, -0.55, -0.6, 0.96), feet=kneel("L")), ease="in", hit=True,
          tier="Ultimate", payoff=True, mark=["Impact", "VFX_Ultimate"], sfx=[KID + "samite_stroke"],
          fx=[FX("slash", anchor="root", radius=60, arc=180, tilt=88, spin=-1, width=6.0, dur=0.7, color="second",
                 particles=True),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("pillar", anchor="front", dist=20, radius=10, height=160, dur=1.0, color="second"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="accent"),
              FX("burst", anchor="front", dist=20, size=8.0, count=52, dur=1.0, color="main", motif="drop"),
              FX("shake", intensity=1.2, dur=0.9)]),
        # the hand draws the sword under: he hauls both fists in to his chest, everyone dragged 15 studs inward
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, -1.4, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(-0.75, -0.2, -0.5, 0.75),
                 aim=(0.0, -1, -0.1), L=(0.75, -0.2, -0.5, 0.75), feet=kneel("L")), ease="in", hit=True,
          tier="Heavy", hold=0.14, mark="SuperArmorEnd@+0.12", sfx=[KID + "draw_under"],
          fx=[FX("ring", anchor="feet", radius=40, width=3.0, count=3, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=20, size=6.0, count=30, dur=1.6, color="second", motif="star"),
              FX("shake", intensity=0.5, dur=0.6)]),
        Tail("Head bowed on one knee while the mere settles, then he rises and the sword is back in his hand."),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -1.45, 0), ut=(-8, 0, 0), head=(-20, 0, 0), R=(-0.7, -0.35, -0.55, 0.85),
                 aim=(0.0, -1, -0.15), L=(0.7, -0.35, -0.55, 0.85), feet=kneel("L")), ease="inout", hold=0.5,
          fx=[FX("ring", anchor="feet", radius=70, width=2.0, dur=1.4, color="accent")]),
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.35, -0.6, -0.55, 0.8),
                 aim=(0.0, 0.3, -1), L=(-0.4, -0.8, 0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.35,
          mark="PropAttach",
          fx=[FX("burst", anchor="tip", size=2.0, count=16, dur=1.0, color="main", motif="star")]),
    ], notes="Super armour from the press. Hurls Excalibur at the sky (0.39 s) as mist floods 70 studs and a bell "
             "tolls; the samite arm rises; strokes left (1.56 s), right (1.88 s), overhead (2.41 s, Ultimate); "
             "draws it under (2.71 s, pull 15); tail: kneeling as the mere settles, then the sword comes back."),
    # the hold: the scabbard raised high in his free hand while he conducts the three strokes
    release=Clip([
        K(0.2, S(lt=(-12, 22, 0), lt_p=(0, -0.8, 0), ut=(-4, 26, 0), head=(8, -12, 0), R=(-0.7, -0.35, -0.6, 0.95),
                 aim=(-0.95, -0.15, -0.3), L=(0.2, 0.9, -0.3, 0.9), feet=wide(1.05)), snap=0.2, hit=True,
          tier="Heavy", mark="PropDetach@-0.27", sfx=[KID + "samite_stroke", KID + "scabbard_ward"],
          fx=[FX("slash", anchor="root", radius=60, arc=200, tilt=4, spin=1, width=5.0, dur=0.6, color="second",
                 particles=True),
              FX("shield", anchor="root", radius=7, dur=3.0, color="main"),
              FX("burst", anchor="front", dist=20, size=5.0, count=34, dur=0.9, color="main", motif="drop")]),
        K(0.32, S(lt=(-6, -30, 0), lt_p=(0, -0.6, 0), ut=(2, -22, 0), head=(0, 14, 0), R=(0.85, 0.35, -0.4, 0.95),
                  aim=(0.85, 0.45, -0.25), L=(0.1, 0.9, -0.35, 0.9), feet=wide(1.05)), ease="inout",
          hit=(-0.06, 0.12), tier="Heavy", sfx=[KID + "samite_stroke"],
          fx=[FX("slash", anchor="root", radius=60, arc=220, tilt=-18, spin=-1, width=5.0, dur=0.6, color="second",
                 particles=True, delay=-0.1)]),
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.4, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.25, 0.9, 0.2, 0.92),
                 aim=(0.0, 0.6, 0.8), L=(0.15, 0.9, -0.35, 0.9), feet=wide(1.05)), ease="inout", hold=0.1,
          mark="VFX_Top"),
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.3, -0.5, -0.8, 0.95),
                  aim=(0.0, -0.8, -0.6), L=(0.15, 0.85, -0.45, 0.9), feet=wide(1.15)), ease="in", hit=True,
          tier="Ultimate", payoff=True, mark=["Impact", "VFX_Ultimate"], sfx=[KID + "samite_stroke"],
          fx=[FX("slash", anchor="root", radius=60, arc=180, tilt=88, spin=-1, width=6.0, dur=0.7, color="second",
                 particles=True),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="accent"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.9, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.6, -0.2, -0.55, 0.75),
                 aim=(0.0, -1, -0.1), L=(0.1, 0.85, -0.4, 0.9), feet=wide(1.1)), ease="in", hit=True, tier="Heavy",
          sfx=[KID + "draw_under"],
          fx=[FX("ring", anchor="feet", radius=40, width=3.0, count=3, dur=1.0, color="main"),
              FX("shake", intensity=0.5, dur=0.6)]),
        # the scabbard lowered at last, head bowed while the mere settles
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(-18, 0, 0), R=(-0.6, -0.3, -0.55, 0.8),
                  aim=(0.0, -1, -0.15), L=(0.6, -0.3, -0.55, 0.8), feet=wide(1.05)), ease="inout", hold=0.35,
          fx=[FX("ring", anchor="feet", radius=70, width=2.0, dur=1.4, color="accent")]),
        K(0.5, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.35, -0.6, -0.55, 0.8),
                 aim=(0.0, 0.3, -1), L=(-0.4, -0.8, 0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.35,
          mark="PropAttach"),
    ], notes="Hold: the scabbard raised high in his free hand (25% less damage to him and Sworn allies for 3 s) while "
             "his sword hand conducts the three strokes, left, right and overhead, then draws it under."),
    strike=strike("circle", knock="back", power=14, radius=60, centre=20),
    hold_fx=[FX("field", anchor="feet", radius=50, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Rex Quondam
AWAKEN = Clip([
    # asleep on the barge to Avalon: flat on his back, hands folded on the hilt, blade along his body
    K(0.7, S(lt=(82, 0, 0), lt_p=(0, -2.6, 0), head=(-6, 0, 0), R=(-0.38, 0.14, -0.91, 0.95), aim=(0.0, 0.35, -0.95),
             L=(0.38, 0.14, -0.91, 0.95), legs=LYING), ease="inout", hold=0.7, sfx=[KID + "mere_bell"],
      fx=[FX("darken", intensity=0.45, dur=8.5),
          FX("burst", anchor="root", size=5.0, count=30, dur=2.4, color="main", motif="petal"),
          FX("field", anchor="feet", radius=40, dur=3.0, color="main")]),
    # a breath: the chest rises, the apple blossom drifts
    K(0.5, S(lt=(76, 0, 0), lt_p=(0, -2.6, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(-0.38, 0.14, -0.91, 0.95),
             aim=(0.0, 0.35, -0.95), L=(0.38, 0.14, -0.91, 0.95), legs=LYING), ease="inout", hold=0.3,
      fx=[FX("burst", anchor="root", size=5.0, count=30, dur=2.0, color="second", motif="petal")]),
    # he wakes and sits up, the sword across his knees
    K(0.45, S(lt=(10, 0, 0), lt_p=(0, -2.6, 0), ut=(4, 0, 0), head=(-4, 0, 0), R=(0.3, -0.5, -0.75, 0.85),
              aim=(-1, 0.1, -0.1), L=(-0.3, -0.5, -0.75, 0.85), legs=SIT_UP), ease="inout", hold=0.25,
      fx=[FX("ring", anchor="feet", radius=10, width=1.2, dur=0.8, color="main")]),
    # up through a kneel, the sword point planted
    K(0.45, S(lt=(-10, 0, 0), lt_p=(0, -1.35, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.35, -0.55, -0.6, 0.8),
              aim=(0.0, -1, -0.2), L=(-0.4, -0.6, -0.5, 0.8), feet=kneel("R")), ease="inout", hold=0.2),
    # standing, he lifts Excalibur to the sky...
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(0.3, 0.9, -0.25, 0.95),
             aim=(-0.1, 1, 0.2), L=(-0.6, -0.4, -0.4, 0.85), feet=stand(0.7)), ease="inout", hold=0.35, tremble=1.0,
      mark="VFX_Rise", sfx=[KID + "sword_draw"],
      fx=[FX("rays", anchor="feet", radius=24, count=8, height=150, dur=2.2, color="accent"),
          FX("charge", anchor="tip", size=4.0, dur=0.8, color="main")]),
    # ...and the once and future king returns: moon-silver, red-dragon cloak
    K(0.16, S(lt=(14, 0, 0), lt_p=(0, 0.3, 0), ut=(14, 0, 0), head=(-18, 0, 0), R=(0.3, 0.92, -0.2, 0.95),
              aim=(-0.1, 1, 0.25), L=(-0.85, 0.3, -0.3, 0.9), feet=tiptoe(0.65)), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=30, strike=0.1, dur=4.5,
             color="accent", color2="main"),
          FX("pillar", anchor="feet", radius=9, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.6, count=54, dur=1.0, color="core", motif="star"),
          FX("burst", anchor="root", size=4.0, count=34, dur=1.8, color="main", motif="petal", delay=0.1),
          FX("ring", anchor="feet", radius=45, width=4.0, count=3, dur=0.9, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.3, 0.92, -0.2, 0.95),
             aim=(-0.1, 1, 0.25), L=(-0.85, 0.3, -0.3, 0.9), feet=stand(0.7)), hold=0.6, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # the cloak swept round in a full turn, the sword out flat at his side
    K(0.55, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.9, -0.2, 0.1, 0.92), aim=(0.7, 0.0, 0.7),
              L=(-0.9, 0.0, -0.3, 0.92), feet=wide(1.0)), spin=360, sfx=[KID + "horn"],
      fx=[FX("cyclone", anchor="root", radius=10, height=10, dur=0.7, color="second", delay=-0.4),
          FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="main", motif="petal", delay=-0.3)]),
    # Excalibur levelled at the world, the free hand open at his side
    K(0.35, S(lt=(-12, 24, 0), lt_p=(0, -0.65, 0), ut=(-4, 10, 0), head=(6, -24, 0), R=(0.25, 0.05, -0.95, 0.92),
              aim=(-0.1, 0.25, -1), L=(-0.9, -0.3, 0.2, 0.9), feet=lunge("R", 1.3)), snap=0.12, hold=0.6,
      mark="Land",
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="accent"),
          FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="core", motif="star")]),
], notes="Asleep on the barge to Avalon; wakes, sits up, rises, lifts Excalibur (the change), sweeps the cloak round.")


# =========================================================================================== v5 extras
# The passive, Worth Ten Swords: once per 45 s a blow that would drop him under 25% is caught by the scabbard ward.
# Driven to one knee, he sweeps the scabbard up across his chest in his free hand; a golden ward flares; he rises.
SCABBARD_WARD = Extra("ScabbardWard", Clip([
    K(0.12, S(lt=(10, 14, 0), lt_p=(0, -1.1, 0), ut=(8, 10, 0), head=(-8, -10, 0), R=(0.6, -0.5, 0.2, 0.85),
              aim=(0.4, -0.6, 0.7), L=(0.35, 0.45, -0.75, 0.9), feet=kneel("R")), ease="out",
      sfx=[KID + "scabbard_ward"],
      fx=[FX("shield", anchor="root", radius=5, dur=3.0, color="main"),
          FX("flash", intensity=0.3, dur=0.15, color="core"),
          FX("burst", anchor="root", size=3.0, count=24, dur=0.8, color="main", motif="glyph")]),
    K(0.26, S(lt=(4, 10, 0), lt_p=(0, -1.15, 0), ut=(4, 8, 0), head=(-4, -8, 0), R=(0.6, -0.5, 0.0, 0.85),
              aim=(0.3, -0.7, 0.6), L=(0.3, 0.5, -0.75, 0.9), feet=kneel("R")), ease="inout", hold=0.3,
      tremble=1.2),
    # he rises behind the golden ward, the scabbard still raised, the sword back on guard
    K(0.35, S(lt=(-6, -10, 0), lt_p=(0, -0.45, 0), ut=(-2, -6, 0), head=(-4, 8, 0), R=(0.4, -0.2, -0.8, 0.85),
              aim=(-0.1, 0.4, -0.9), L=(0.2, 0.55, -0.75, 0.9), feet=lunge("L", 1.0)), ease="inout", hold=0.35),
], notes="Worth Ten Swords (passive, once per 45 s): driven to one knee, he sweeps the scabbard up across his chest "
         "and a golden ward flares; he rises behind it, the sword back on guard."), role="passive")

# The signature's body tell: each time a seat fills (an ally Sworn, or a spectral knight seated), he salutes it,
# the hilt raised to his lips, the blade straight up, then swept down to his side (upper body, over walking).
SEAT_KNIGHT = Extra("SeatKnight", Clip([
    K(0.2, S(lt=(4, 0, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(-0.2, 0.55, -0.55, 0.6), aim=(0.0, 1, 0.05),
             L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.6)), ease="inout", hold=0.25, sfx=[KID + "seat_filled"],
      fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=0.6, color="main", motif="star"),
          FX("summon", anchor="feet", dist=-4, count=1, size=4, dur=1.4, color="second")]),
    K(0.18, S(lt=(-2, -10, 0), ut=(0, -8, 0), head=(-2, 10, 0), R=(0.75, -0.45, -0.3, 0.9), aim=(0.6, -0.6, -0.5),
              L=(-0.4, -0.7, -0.2, 0.8), feet=stand(0.6)), ease="in", hold=0.3),
    K(0.3, S(lt=(-2, 0, 0), ut=(-2, 0, 0), head=(-4, 0, 0), R=(0.22, -1, 0.06, 0.96), aim=(0.0, -0.3, -1),
             L=(-0.22, -1, 0.06, 0.96), feet=stand(0.6)), ease="inout"),
], mask="upper", notes="A seat fills (upper body): he salutes it, hilt to his lips and blade straight up, then "
                       "sweeps it down to his side as a knight of light takes its place behind him."),
    role="overlay")

# Z outcome: 4 s pass without the draw, and Excalibur flies back out of the stone into his raised hand.
RECALL = Extra("Recall", Clip([
    K(0.2, S(lt=(-8, -16, 0), lt_p=(0, -0.45, 0), ut=(-2, -10, 0), head=(4, 12, 0), R=(0.2, 0.25, -0.95, 0.95),
             aim=(0.0, 0.3, -0.95), L=(-0.4, -0.7, 0.2, 0.8), feet=lunge("R", 1.0)), ease="inout", hold=0.15,
      sfx=[KID + "recall"],
      fx=[FX("tether", anchor="hand_r", dist=35, width=0.8, dur=0.4, color="main"),
          FX("charge", anchor="hand_r", size=1.8, dur=0.35, color="main")]),
    # it whirls back and he catches it high overhead
    K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.2, 0.92, -0.2, 0.95),
             aim=(0.0, 1, 0.2), L=(-0.6, -0.4, -0.3, 0.85), feet=stand(0.7)), snap=0.15, mark="PropAttach",
      fx=[FX("burst", anchor="tip", size=2.0, count=18, dur=0.6, color="core", motif="star"),
          FX("flash", intensity=0.25, dur=0.12, color="core")]),
    # the blade spun down into a low salute at his side
    K(0.3, S(lt=(-4, 10, 0), lt_p=(0, -0.4, 0), ut=(-2, 6, 0), head=(-2, -8, 0), R=(0.75, -0.5, -0.3, 0.9),
             aim=(0.5, -0.6, -0.6), L=(0.3, -0.95, 0.1, 0.85), feet=stand(0.7)), ease="inout", hold=0.3),
], notes="Recall (Z outcome, no draw in time): an open hand held out to the stone, Excalibur whirls back into his "
         "raised hand, and he spins it down into a low salute."), role="outcome", key="Z")

KIT = Kit("King Arthur", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SCABBARD_WARD, SEAT_KNIGHT, RECALL],
          notes="v5: the once and future king; every filled seat at the Round Table strengthens him.")
