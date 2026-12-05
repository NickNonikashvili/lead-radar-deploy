"""Medusa (Fable Form, bare hands, a crown of serpents): the Gorgon whose glance turns her foes to stone.

She moves like her serpents: sinuous, coiled, then striking all at once. Her head and chest do the lashing (the hair
is the weapon), her hands are cobra hoods, and her eyes are the set-piece. Every clip is a scene from the myth:
  M1   serpent-hair lashes: a forward whip of the head from an arch, a side whip with both arms swung the other way,
       a rising arch from a crouch that flings the serpents up, and a corkscrew turn into a two-handed cobra strike.
  Z    Turned at a Glance: the serpents rear as her arms rise behind her head, she frames her eyes with both hands,
       throws them open for the first emerald flash, sweeps her gaze, stamps into the second flash, and sways.
  X    Every Strand a Serpent: she plucks a serpent from her hair, lays it along her arm like a javelin, whip-casts
       it 30 studs, points from her own eyes to the target ("look at me") and beckons them in, twice.
  C    Golden Wings of the Gorgons: crouched with her wings folded behind her, she snaps them open in a leap (the
       16-stud buffet), beats them twice in the air, glides, lands with them spread wide, and folds them away.
  V    The Road of Statues: her gaze sweeps the fan, she presses both palms to the ground, lifts the statues up out
       of it with both arms, frames her face for the petrifying flash, then stands as a statue herself.
  F    Seen Only in the Mirrored Shield: veiled behind her crossed arms, she stamps and eight bronze shields burst up
       in a 60-stud ring, rises unveiling as the Gorgon, lands, snaps through four quarter-turns (a flash at every
       shield), and sinks into a cobra coil.
  Awaken  The Face on Every Shield: a stone guardian with arms crossed, she trembles, cracks and bursts free into the
       air, beats her golden wings, lands, frames her face like the emblem on a shield, and coils ready.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- her cobra-hood ready stance: low and wide, one hand reared by her head, the other low and forward -----------
COBRA = S(lt=(-16, 14, 0), lt_p=(0, -0.75, 0), ut=(-6, 8, 0), head=(14, -12, 0), R=(0.3, 0.55, -0.55, 0.62),
          rw=(-60, 0, 0), L=(-0.3, -0.2, -0.9, 0.8), lw=(-60, 0, 0), feet=wide(1.2))

# =========================================================================================== M1: serpent-hair lashes
M1 = [
    # 1. arched back, then the head and chest whip forward and down, both hands hooded by her shoulders
    Clip([
        K(0.14, S(lt=(12, 0, 0), lt_p=(0, -0.3, 0), ut=(14, 0, 0), head=(-22, 0, 0), R=(0.5, 0.35, -0.35, 0.5),
                  rw=(-60, 0, 0), L=(-0.5, 0.35, -0.35, 0.5), lw=(-60, 0, 0), feet=stand(0.6))),
        K(0.08, S(lt=(-26, 0, 0), lt_p=(0, -0.7, 0), ut=(-24, 0, 0), head=(26, 0, 0), R=(0.55, 0.1, -0.6, 0.55),
                  rw=(-60, 0, 0), L=(-0.55, 0.1, -0.6, 0.55), lw=(-60, 0, 0), feet=lunge("L", 1.0)), ease="in",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=160, tilt=86, spin=1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="head", size=1.0, count=10, dur=0.4, color="second", motif="snow")]),
        K(0.16, S(lt=(-20, 0, 0), lt_p=(0, -0.65, 0), ut=(-18, 0, 0), head=(22, 0, 0), R=(0.55, 0.05, -0.6, 0.55),
                  rw=(-40, 0, 0), L=(-0.55, 0.05, -0.6, 0.55), lw=(-40, 0, 0), feet=lunge("L", 1.0)), hold=0.1),
    ], notes="Arched back, then a forward whip of the head and chest; the serpents lash down at them."),
    # 2. a side whip: head and chest lash right to left while both arms swing out to the right
    Clip([
        K(0.14, S(lt=(-4, -18, 0), lt_p=(0, -0.55, 0), ut=(-2, -30, -10), head=(0, -20, -14),
                  R=(0.65, -0.3, -0.65, 0.8), L=(0.45, -0.4, -0.75, 0.8), feet=wide(1.0))),
        K(0.08, S(lt=(-10, 18, 8), lt_p=(0, -0.65, 0), ut=(-6, 32, 14), head=(4, 24, 16), R=(0.7, 0.05, 0.6, 0.8),
                  rw=(-50, 0, 0), L=(0.35, -0.45, 0.7, 0.8), feet=wide(1.0)), ease="in",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=-10, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="head", size=1.0, count=10, dur=0.4, color="second", motif="snow")]),
        K(0.16, S(lt=(-8, 16, 6), lt_p=(0, -0.6, 0), ut=(-4, 26, 10), head=(2, 20, 12), R=(0.68, 0.0, 0.62, 0.8),
                  rw=(-30, 0, 0), L=(0.35, -0.5, 0.68, 0.8), feet=wide(1.0)), hold=0.1),
    ], notes="Side whip: head and chest lash right to left, both arms swung the other way to the right."),
    # 3. down in a crouch, head bowed, then a rising arch that flings the serpents up, arms coiling out
    Clip([
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-16, 0, 0), head=(20, 0, 0), R=(-0.4, -0.5, -0.75, 0.72),
                  L=(0.4, -0.5, -0.75, 0.72), feet=squat(0.9))),
        K(0.09, S(lt=(16, 0, 0), lt_p=(0, 0.0, 0), ut=(18, 0, 0), head=(-28, 0, 0), R=(0.8, 0.45, 0.2, 0.86),
                  rw=(-50, 0, 0), L=(-0.8, 0.45, 0.2, 0.86), lw=(-50, 0, 0), feet=tiptoe(0.55)), ease="out",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=80, spin=-1, width=1.3, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="head", size=1.4, count=14, dur=0.5, color="second", motif="star")]),
        K(0.18, S(lt=(8, 0, 0), lt_p=(0, -0.25, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(0.75, 0.35, 0.15, 0.85),
                  rw=(-30, 0, 0), L=(-0.75, 0.35, 0.15, 0.85), lw=(-30, 0, 0), feet=stand(0.6)), hold=0.1),
    ], notes="From a bowed crouch, a rising arch flings the serpents up: pops them off the ground."),
    # 4. a corkscrew turn rising, arms hugged to her chest, then a two-handed cobra strike into a lunge
    Clip([
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(-0.85, -0.1, -0.45, 0.78),
                 L=(0.85, -0.1, -0.45, 0.78), feet=squat(0.8))),
        K(0.24, S(lt=(10, 0, 8), lt_p=(0, -0.1, 0), ut=(8, 0, 6), head=(-16, 0, 10), R=(-0.85, 0.0, -0.45, 0.8),
                  L=(0.85, 0.0, -0.45, 0.8), feet=tiptoe(0.45)), spin=-360, ease="inout",
          fx=[FX("cyclone", anchor="root", radius=9, height=10, dur=0.5, color="main"),
              FX("slash", anchor="root", radius=10, arc=340, tilt=14, spin=-1, width=1.2, dur=0.3, color="second",
                 particles=True)]),
        K(0.08, S(lt=(-28, 0, 0), lt_p=(0, -0.8, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.15, 0.05, -0.95, 0.92),
                  rw=(-60, 0, 0), L=(-0.15, 0.05, -0.95, 0.92), lw=(-60, 0, 0), feet=lunge("L", 1.6)), ease="in",
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("cone", anchor="front", length=11, angle=60, dur=0.35, color="main"),
              FX("burst", anchor="hands", size=2.0, count=20, dur=0.6, color="second", motif="shard"),
              FX("ring", anchor="front", dist=3, radius=8, width=1.0, dur=0.45, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.18, S(lt=(-22, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, 0.0, -0.92, 0.88),
                  rw=(-40, 0, 0), L=(-0.2, 0.0, -0.92, 0.88), lw=(-40, 0, 0), feet=lunge("L", 1.55)), hold=0.2),
    ], notes="Corkscrew turn rising with arms hugged in, then a two-handed cobra strike. 0.35 s stagger."),
]

# =========================================================================================== Z: Turned at a Glance
Z = Move(
    tap=Clip([
        # the serpents rear: her arms rise up behind her head, hands hooded, the head shaking side to side
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-6, 18, 0), R=(0.45, 0.75, 0.35, 0.8),
                  rw=(-60, 0, 0), L=(-0.45, 0.75, 0.35, 0.8), lw=(-60, 0, 0), feet=stand(0.6)),
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=0.8, color="main", motif="snow")]),
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-6, -18, 0), R=(0.4, 0.8, 0.3, 0.8),
                  rw=(-60, 0, 0), L=(-0.4, 0.8, 0.3, 0.8), lw=(-60, 0, 0), feet=stand(0.6)), hold=0.05),
        # crouched forward, both hands framing her eyes, trembling with the build-up
        K(0.25, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  rw=(30, 0, 0), L=(0.73, 0.57, -0.38, 0.82), lw=(30, 0, 0), feet=wide(1.1)), label="gather",
          hold=0.35, tremble=1.5,
          fx=[FX("charge", anchor="head", size=2.6, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=10, width=0.9, dur=0.5, color="second")]),
        # FLASH: hands thrown open, chest and face thrust forward, eyes blazing
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.8, 0.35, 0.45, 0.9),
                 L=(-0.8, 0.35, 0.45, 0.9), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.1, hit=True,
          mark="Release", label="release",
          fx=[FX("flash", intensity=0.6, dur=0.2, color="main"),
              FX("cone", anchor="front", length=50, angle=90, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=50, width=2.0, dur=0.8, color="second"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # the gaze sweeps slowly from right to left
        K(0.3, S(lt=(-10, -20, 0), lt_p=(0, -0.5, 0), ut=(2, -12, 0), head=(-4, -16, 0), R=(0.8, 0.3, 0.4, 0.88),
                 L=(-0.8, 0.3, 0.4, 0.88), feet=lunge("L", 1.3)), ease="inout"),
        K(0.3, S(lt=(-10, 20, 0), lt_p=(0, -0.5, 0), ut=(2, 12, 0), head=(-4, 16, 0), R=(0.8, 0.3, 0.4, 0.88),
                 L=(-0.8, 0.3, 0.4, 0.88), feet=lunge("L", 1.3)), ease="inout",
          fx=[FX("cracks", anchor="front", dist=20, radius=30, dur=1.6, color="second")]),
        # a stamp and the second flash
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.75, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.75, 0.2, 0.55, 0.9),
                 L=(-0.75, 0.2, 0.55, 0.9), feet=wide(1.2)), snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("flash", intensity=0.55, dur=0.2, color="main"),
              FX("cone", anchor="front", length=50, angle=90, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=1.0, color="accent", motif="snow")]),
        # she sways like a serpent, chest one way, hips the other, arms waving
        K(0.3, S(lt=(-4, 0, 12), lt_p=(0, -0.4, 0), ut=(2, 0, -18), head=(-2, 0, 12), R=(0.7, 0.25, -0.55, 0.78),
                 rw=(-40, 0, 0), L=(-0.7, -0.2, -0.5, 0.78), lw=(30, 0, 0), feet=stand(0.6)), ease="inout"),
        K(0.3, S(lt=(-4, 0, -12), lt_p=(0, -0.4, 0), ut=(2, 0, 18), head=(-2, 0, -12), R=(0.7, -0.2, -0.5, 0.78),
                 rw=(30, 0, 0), L=(-0.7, 0.25, -0.55, 0.78), lw=(-40, 0, 0), feet=stand(0.6)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.2, color="second", motif="star")]),
    ], notes="Serpents rear, hands frame her eyes, first emerald flash, the gaze sweeps, a stamp and the second flash, sway."),
    strike=strike("cone", knock="none", power=8, reach=50, angle=90),
    hold_fx=[FX("charge", anchor="head", size=2.4, dur=0.4, loop=True, color="main"),
             FX("beam", anchor="head", length=70, width=1.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Every Strand a Serpent
X = Move(
    tap=Clip([
        # she reaches up and plucks one serpent from the crown of her head, head tilted to it
        K(0.25, S(lt=(4, -8, 6), lt_p=(0, -0.3, 0), ut=(4, -6, 4), head=(-4, 10, 14), R=(-0.4, 0.8, -0.3, 0.62),
                  rw=(-30, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=stand(0.55)), ease="inout", hold=0.1,
          fx=[FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.6, color="main", motif="glyph")]),
        # laid along her arm like a javelin, drawn back high, the left hand sighting the target
        K(0.25, S(lt=(4, -50, 0), lt_p=(0, -0.45, 0), ut=(6, -24, 0), head=(-2, 46, 0), R=(0.5, 0.5, 0.7, 0.85),
                  rw=(30, 0, 0), L=(-0.3, 0.2, -0.93, 0.9), feet=lunge("L", 1.3)), label="gather", hold=0.3,
          tremble=1.4,
          fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=8, width=0.9, dur=0.5, color="second")]),
        # the whip-cast: overhand, through a long lunge, the serpent darts off hissing
        K(0.12, S(lt=(-22, 24, 0), lt_p=(0, -0.7, 0), ut=(-10, 16, 0), head=(10, -14, 0), R=(-0.1, -0.15, -0.95, 0.92),
                  rw=(-60, 0, 0), L=(-0.55, -0.45, 0.6, 0.85), feet=lunge("L", 1.7)), snap=0.2, hitstop=0.06,
          mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=30, speed=110, trail=True, impact=True,
                 color="main", motif="glyph"),
              FX("slash", anchor="root", radius=10, arc=160, tilt=70, spin=1, width=1.1, dur=0.24, color="second"),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.45, color="main", motif="spark")]),
        # "look at me": two fingers to her own eyes...
        K(0.22, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), ut=(0, 0, 0), head=(-2, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  rw=(0, 0, 0), L=(-0.45, -0.8, 0.2, 0.75), feet=stand(0.6)), ease="inout", hold=0.15),
        # ...then flipped out to point at the target: the serpent turns their head to her
        K(0.1, S(lt=(-12, 6, 0), lt_p=(0, -0.5, 0), ut=(-4, 4, 0), head=(4, -4, 0), R=(0.1, 0.1, -0.95, 0.92),
                 rw=(-30, 0, 0), L=(-0.45, -0.8, 0.2, 0.75), feet=lunge("L", 1.1)), snap=0.2, hitstop=0.1,
          hit=True, mark="VFX_Grab",
          fx=[FX("tether", anchor="hand_r", dist=30, width=1.2, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=30, size=2.6, count=20, dur=0.8, color="main", motif="glyph"),
              FX("flash", intensity=0.3, dur=0.15, color="main")]),
        # she beckons them in with a curl of her fingers, twice, head tilted
        K(0.22, S(lt=(6, -10, 6), lt_p=(0, -0.35, 0), ut=(6, -6, 4), head=(-6, 8, 12), L=(-0.3, 0.1, -0.92, 0.8),
                  lw=(40, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6)), ease="inout",
          fx=[FX("tether", anchor="hand_l", dist=24, width=0.9, dur=0.6, color="second")]),
        K(0.14, S(lt=(8, -10, 6), lt_p=(0, -0.35, 0), ut=(8, -6, 4), head=(-8, 8, 12), L=(-0.3, 0.2, -0.75, 0.6),
                  lw=(-60, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6))),
        K(0.14, S(lt=(6, -10, 6), lt_p=(0, -0.35, 0), ut=(6, -6, 4), head=(-6, 8, 12), L=(-0.3, 0.1, -0.92, 0.8),
                  lw=(40, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6))),
        K(0.14, S(lt=(8, -10, 6), lt_p=(0, -0.35, 0), ut=(8, -6, 4), head=(-8, 8, 12), L=(-0.3, 0.2, -0.75, 0.6),
                  lw=(-60, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6)), hold=0.45,
          fx=[FX("burst", anchor="front", dist=18, size=1.8, count=14, dur=1.0, color="second", motif="spark")]),
    ], notes="Plucks a serpent from her hair, javelin gather, whip-casts it, 'look at me' locks their head, beckons twice."),
    strike=strike("point", knock="pull", power=10, at="VFX_Grab", radius=10.5, centre=18),
    hold_fx=[FX("ring", anchor="feet", radius=25, dur=0.4, width=1.2, loop=True, color="main"),
             FX("charge", anchor="head", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Golden Wings
C = Move(
    tap=Clip([
        # crouched low, wings folded tight behind her, head bowed, trembling to spring
        K(0.28, S(lt=(-28, 0, 0), lt_p=(0, -1.05, 0), ut=(-14, 0, 0), head=(-6, 0, 0), R=(0.35, -0.35, 0.85, 0.82),
                  L=(-0.35, -0.35, 0.85, 0.82), feet=squat(0.9)), label="gather", hold=0.3, tremble=1.5,
          fx=[FX("charge", anchor="root", size=3.0, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=10, width=0.9, dur=0.5, color="main")]),
        # the wings SNAP open as she leaps: the 16-stud buffet
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.75, 0.6, 0.2, 0.92),
                  L=(-0.75, 0.6, 0.2, 0.92), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=air(0.4, 0.5), air=True),
          snap=0.2, hitstop=0.1, hit=True, mark=["VFX_Impact", "VFX_Wing"], label="release",
          fx=[FX("ring", anchor="feet", radius=16, width=2.0, dur=0.6, color="main"),
              FX("burst", anchor="root", size=4.0, count=34, dur=1.0, color="main", motif="feather"),
              FX("debris", anchor="feet", count=14, size=1.6, dur=0.9),
              FX("shake", intensity=0.45, dur=0.3)]),
        # flying: low over the ground, a downbeat...
        K(0.2, S(lt=(-46, 0, 0), lt_p=(0, 2.6, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.8, -0.45, 0.2, 0.92),
                 L=(-0.8, -0.45, 0.2, 0.92), legs=DIVE_AIR, air=True), ease="in",
          fx=[FX("trail", anchor="root", dur=1.0, width=3.0, afterimages=4, color="main"),
              FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="main", motif="feather")]),
        # ...an upbeat...
        K(0.2, S(lt=(-44, 0, 0), lt_p=(0, 3.0, 0), ut=(-6, 0, 0), head=(28, 0, 0), R=(0.7, 0.6, 0.3, 0.9),
                 L=(-0.7, 0.6, 0.3, 0.9), legs=DIVE_AIR, air=True), ease="out"),
        # ...a second downbeat, then the long glide, wings spread
        K(0.18, S(lt=(-46, 0, 0), lt_p=(0, 3.1, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.8, -0.45, 0.2, 0.92),
                  L=(-0.8, -0.45, 0.2, 0.92), legs=DIVE_AIR, air=True), ease="in",
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="main", motif="feather"),
              FX("ring", anchor="feet", radius=30, width=1.2, dur=0.8, color="second")]),
        K(0.35, S(lt=(-36, 0, 0), lt_p=(0, 2.2, 0), ut=(-6, 0, 0), head=(26, 0, 0), R=(0.88, 0.1, 0.3, 0.92),
                  L=(-0.88, 0.1, 0.3, 0.92), legs=DIVE_AIR, air=True), ease="inout", hold=0.1),
        # touch-down: a crouch with the wings spread wide behind her, chin up, facing them
        K(0.18, S(lt=(-6, 0, 0), lt_p=(0, 0.5, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.8, 0.05, 0.35, 0.9),
                  L=(-0.8, 0.05, 0.35, 0.9), feet=air(0.6, 0.4), air=True), ease="inout"),
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.8, 0.2, 0.45, 0.9),
                  L=(-0.8, 0.2, 0.45, 0.9), feet=wide(1.2)), ease="in", snap=0.15, hitstop=0.06, mark="Land",
          fx=[FX("ring", anchor="feet", radius=14, width=1.4, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=1.0, color="main", motif="feather")]),
        # she rises and folds them away, arms sweeping down to her sides
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.35, -0.85, 0.35, 0.85),
                 L=(-0.35, -0.85, 0.35, 0.85), feet=stand(0.55)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.6, color="main", motif="feather")]),
    ], notes="Folded-wing crouch, wings snap open in a leap (buffet), two wing beats, a glide, lands with wings spread."),
    strike=strike("circle", knock="back", power=12, at="VFX_Impact", radius=16),
    motion=leap("VFX_Wing", "Land", 45, 18),
    hold_fx=[FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=30, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Road of Statues
V = Move(
    tap=Clip([
        # the gaze sweeps the fan: an arm held out palm-first carries it from right to left
        K(0.28, S(lt=(-6, -30, 0), lt_p=(0, -0.45, 0), ut=(-2, -20, 0), head=(0, -14, 0), L=(0.4, 0.2, -0.9, 0.88),
                  lw=(50, 0, 0), R=(0.3, -0.9, 0.2, 0.85), feet=wide(1.0)), ease="inout"),
        K(0.4, S(lt=(-6, 30, 0), lt_p=(0, -0.45, 0), ut=(-2, 20, 0), head=(0, 14, 0), L=(-0.6, 0.2, -0.75, 0.88),
                 lw=(50, 0, 0), R=(0.3, -0.9, 0.2, 0.85), feet=wide(1.0)), ease="inout",
          fx=[FX("cone", anchor="front", length=50, angle=90, dur=0.8, color="second")]),
        # down on her knees, both palms pressed to the ground; marble veins race out
        K(0.25, S(lt=(-36, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(22, 0, 0), R=(-0.1, -0.75, -0.65, 0.95),
                  L=(0.1, -0.75, -0.65, 0.95), feet=kneel("R")), ease="in", label="gather", hold=0.35, tremble=1.3,
          fx=[FX("cracks", anchor="front", dist=25, radius=50, dur=2.2, color="accent"),
              FX("charge", anchor="hands", size=2.6, dur=0.6, color="main")]),
        # she lifts the statues up out of the earth with both arms
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.45, 0.8, -0.35, 0.92),
                  L=(-0.45, 0.8, -0.35, 0.92), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=tiptoe(0.6)), snap=0.2,
          hitstop=0.1, hit=True, label="release",
          fx=[FX("spikes", anchor="front", dist=4, pattern="line", length=50, count=10, height=12, dur=1.2,
                 color="accent"),
              FX("hero", shape="army", species="army", anchor="front", dist=45, size=36, strike=0.0, dur=3.2,
                 color="accent", color2="main"),
              FX("burst", anchor="front", dist=30, size=5.0, count=36, dur=1.2, color="accent", motif="shard"),
              FX("shake", intensity=0.5, dur=0.35)]),
        # hands snap to frame her face: the petrifying flash
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                 L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.0)), snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("flash", intensity=0.65, dur=0.25, color="accent"),
              FX("cone", anchor="front", length=50, angle=90, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.4, color="accent", motif="snow")]),
        # and she stands as a statue herself: weight on one leg, hip cocked, a hand behind her head
        K(0.35, S(lt=(0, 10, 10), lt_p=(0, -0.2, 0), ut=(2, 6, -8), head=(-6, -16, 8), R=(-0.45, 0.82, 0.25, 0.62),
                  L=(-0.25, -0.9, 0.1, 0.92), feet={"R": (0.35, -0.1, 0), "L": (-0.5, 0.4, 0.05, 20)}),
          ease="inout", hold=0.8,
          fx=[FX("burst", anchor="root", size=2.2, count=16, dur=1.6, color="accent", motif="snow"),
              FX("aura", anchor="root", size=1.6, dur=1.4, color="accent")]),
    ], notes="Gaze sweeps the fan, palms to the ground, lifts the statues up, frames her face for the flash, poses as a statue."),
    strike=strike("cone", knock="back", power=10, reach=50, angle=90),
    hold_fx=[FX("charge", anchor="head", size=2.6, dur=0.4, loop=True, color="accent"),
             FX("zone", anchor="front", dist=30, radius=10, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: The Mirrored Shield
F = Move(
    tap=Clip([
        # veiled behind her crossed forearms, crouched
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(-0.78, 0.45, -0.45, 0.72),
                 L=(0.78, 0.4, -0.45, 0.72), feet=stand(0.55)), ease="inout", hold=0.45, tremble=0.6,
          fx=[FX("darken", intensity=0.65, dur=6.5),
              FX("aura", anchor="root", size=1.6, dur=1.2, color="second")]),
        # a knee raised...
        K(0.22, S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(-0.78, 0.45, -0.45, 0.72),
                  L=(0.78, 0.4, -0.45, 0.72), feet=one_leg("L", 1.2)), ease="out"),
        # ...STAMP: eight bronze shields burst up in a ring 60 studs out
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(-0.78, 0.45, -0.45, 0.72),
                 L=(0.78, 0.4, -0.45, 0.72), feet=wide(1.2)), ease="in", snap=0.2, hitstop=0.1,
          fx=[FX("spikes", anchor="feet", pattern="ring", length=60, count=8, height=12, dur=1.2, color="main"),
              FX("ring", anchor="feet", radius=60, width=3.0, dur=1.0, color="main"),
              FX("shake", intensity=0.6, dur=0.4)]),
        # she rises into the air, unveiling: arms sweep apart from her face (the Gorgon Unveiled)
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 2.2, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.8, 0.4, -0.3, 0.92),
                 L=(-0.8, 0.4, -0.3, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=air(0.5, 0.3), air=True),
          ease="out", mark=["ModelSwap", "VFX_Transform", "IFrameStart"],
          fx=[FX("hero", shape="eye", anchor="feet", dist=0, size=60, strike=1.1, dur=4.2, color="main",
                 color2="accent"),
              FX("flash", intensity=0.5, dur=0.25, color="main"),
              FX("burst", anchor="root", size=5.0, count=40, dur=1.2, color="accent", motif="shard"),
              FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main")]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, 2.5, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.85, 0.25, -0.3, 0.92),
                 L=(-0.85, 0.25, -0.3, 0.92), feet=air(0.5, 0.3), air=True), ease="inout", hold=0.35),
        # down, wide and low
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.7, 0.2, -0.5, 0.88),
                  L=(-0.7, 0.2, -0.5, 0.88), feet=wide(1.3)), ease="in", mark=["Land", "IFrameEnd"],
          fx=[FX("ring", anchor="feet", radius=20, width=1.6, dur=0.6, color="main")]),
        # The Last Reflection: four snap quarter-turns, her hands framing her eyes, a flash at every shield
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, snap=0.2, hitstop=0.1, hit=True,
          mark="VFX_Ultimate",
          fx=[FX("flash", intensity=0.5, dur=0.15, color="main"),
              FX("cone", anchor="front", length=60, angle=90, dur=0.4, color="main")]),
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("flash", intensity=0.5, dur=0.15, color="main"),
              FX("cone", anchor="front", length=60, angle=90, dur=0.4, color="main")]),
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("flash", intensity=0.5, dur=0.15, color="main"),
              FX("cone", anchor="front", length=60, angle=90, dur=0.4, color="main")]),
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, snap=0.2, hitstop=0.16, hit=True,
          mark="Impact",
          fx=[FX("flash", intensity=0.7, dur=0.3, color="accent"),
              FX("ring", anchor="feet", radius=60, width=4.0, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=6.0, count=46, dur=1.4, color="accent", motif="snow"),
              FX("shake", intensity=0.9, dur=0.6)]),
        # she sinks into a cobra coil, one hand reared by her head, the other low and forward
        K(0.4, COBRA, ease="inout", hold=0.85, tremble=0.4,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=2.0, color="accent", motif="snow")]),
    ], notes="Veiled, she stamps up eight shields, rises unveiled as the Gorgon, lands, four flash quarter-turns, cobra coil."),
    strike=strike("circle", knock="back", power=10, at="VFX_Ultimate", radius=60),
    hold_fx=[FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: the Face on Every Shield
AWAKEN = Clip([
    # a stone guardian: standing straight and still, arms crossed on her chest, head bowed
    K(0.5, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(0, 0, 0), head=(16, 0, 0), R=(-0.88, 0.0, -0.45, 0.66),
             L=(0.88, 0.05, -0.45, 0.66), feet=stand(0.45)), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("aura", anchor="root", size=1.6, dur=1.6, color="accent")]),
    # the stone trembles and cracks
    K(0.4, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(18, 0, 0), R=(-0.88, 0.0, -0.45, 0.66),
             L=(0.88, 0.05, -0.45, 0.66), feet=stand(0.5)), ease="inout", hold=0.5, tremble=1.6,
      mark="VFX_Windup",
      fx=[FX("cracks", anchor="feet", radius=24, dur=2.0, color="main"),
          FX("burst", anchor="root", size=2.0, count=16, dur=1.0, color="accent", motif="shard")]),
    # she bursts free into the air: the crossed arms open forward...
    K(0.1, S(lt=(4, 0, 0), lt_p=(0, 0.6, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(0.45, 0.2, -0.85, 0.85),
             L=(-0.45, 0.2, -0.85, 0.85), feet=air(0.5, 0.3), air=True), ease="out"),
    # ...and fling wide, chest up, head back
    K(0.16, S(lt=(14, 0, 0), lt_p=(0, 2.0, 0), ut=(14, 0, 0), head=(-24, 0, 0), R=(0.8, 0.45, 0.25, 0.92),
              L=(-0.8, 0.45, 0.25, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=air(0.5, 0.3), air=True), snap=0.2,
      hitstop=0.1, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("hero", shape="emblem", species="halo", anchor="feet", dist=0, size=40, strike=0.1, dur=4.5,
             color="main", color2="accent"),
          FX("burst", anchor="root", size=6.0, count=50, dur=1.4, color="accent", motif="shard"),
          FX("ring", anchor="feet", radius=40, width=3.0, dur=1.0, color="main"),
          FX("flash", intensity=0.5, dur=0.25, color="main"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # golden wing beats high in the air: down, up, down
    K(0.22, S(lt=(-4, 0, 0), lt_p=(0, 2.8, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(0.8, -0.45, 0.2, 0.92),
              L=(-0.8, -0.45, 0.2, 0.92), feet=air(0.4, 0.3), air=True), ease="in",
      fx=[FX("burst", anchor="root", size=2.4, count=18, dur=0.8, color="main", motif="feather")]),
    K(0.22, S(lt=(6, 0, 0), lt_p=(0, 3.2, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.7, 0.6, 0.3, 0.9),
              L=(-0.7, 0.6, 0.3, 0.9), feet=air(0.4, 0.3), air=True), ease="out"),
    K(0.22, S(lt=(-4, 0, 0), lt_p=(0, 3.3, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(0.8, -0.45, 0.2, 0.92),
              L=(-0.8, -0.45, 0.2, 0.92), feet=air(0.4, 0.3), air=True), ease="in",
      fx=[FX("burst", anchor="root", size=2.4, count=18, dur=0.8, color="main", motif="feather"),
          FX("ring", anchor="feet", radius=24, width=1.4, dur=0.8, color="second")]),
    # gliding down, wings spread
    K(0.45, S(lt=(-10, 0, 0), lt_p=(0, 1.0, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.88, 0.1, 0.3, 0.92),
              L=(-0.88, 0.1, 0.3, 0.92), feet=air(0.5, 0.4), air=True), ease="inout"),
    K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.8, 0.1, 0.4, 0.9),
              L=(-0.8, 0.1, 0.4, 0.9), feet=wide(1.1)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=16, width=1.4, dur=0.6, color="main")]),
    # the face on every shield: both hands spread either side of her face, eyes blazing
    K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(2, 0, 0), head=(-4, 0, 0), R=(-0.6, 0.62, -0.5, 0.86),
              rw=(40, 0, 0), L=(0.6, 0.62, -0.5, 0.86), lw=(40, 0, 0), feet=stand(0.6)), ease="inout", hold=0.7,
      tremble=0.4,
      fx=[FX("burst", anchor="head", size=2.4, count=20, dur=1.6, color="main", motif="star"),
          FX("ring", anchor="head", radius=6, width=1.0, dur=1.2, air=True, color="main")]),
    # ready: the cobra coil
    K(0.4, COBRA, ease="inout", hold=0.5, tremble=0.3),
], notes="A stone guardian cracks and bursts free into the air, beats her golden wings, lands, frames her face, coils.")

KIT = Kit("Medusa", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="The Gorgon: sinuous serpent coils that strike all at once; her head lashes and her eyes are the set-piece.")
