"""Medusa (Fable Form, bare hands, a crown of serpents): the Gorgon whose glance turns her foes to stone.

She moves like her serpents: sinuous, coiled, then striking all at once. Her head and chest do the lashing (the hair
is the weapon), her hands are cobra hoods, and her eyes are the set-piece. v5: every move is staged.
  M1   serpent-hair lashes: a forward whip of the head from an arch, a side whip with both arms swung the other way,
       a rising arch from a crouch that flings the serpents up, and a corkscrew turn into a two-handed cobra strike.
  Z    Turned at a Glance: the serpents rear and hiss 0.3 s ahead, hands frame her eyes, the FLASH and its 0.5 s
       sweeping surge | recast: Second Glance (a stamp and a narrower flash) | tail: serpent sway.
  X    Every Strand a Serpent: plucks a serpent, javelin gather, whip-casts it 30 studs, "look at me" as it locks
       their head | recast on hit: Come Closer (two beckons reel them in 10 studs) | tail: strokes it back.
  C    Golden Wings of the Gorgons: a short folded crouch, the wings snap open in a leap (the buffet), two beats
       and a glide over 1 s, lands with wings spread | tail: folds them away.
  V    The Road of Statues: her palm carries the gaze across the fan as marble veins race out (1 s), palms to the
       ground, the statues surge up, the petrifying flash | tail: she poses as a statue.
  F    Seen Only in the Mirrored Shield: veiled, she stamps up eight bronze shields, rises unveiled as the Gorgon,
       lands | recast: The Last Reflection (four flash quarter-turns) | tail: cobra coil.
  Awaken  The Face on Every Shield: a stone guardian with arms crossed, she trembles, cracks and bursts free into the
       air, beats her golden wings, lands, frames her face like the emblem on a shield, and coils ready.
  Extras  BackGlare (passive, upper body: her serpents snap round at whoever struck her back); Hover (C hold loop:
       wings beating slowly, her gaze turned straight down); Reflected (Z outcome: her gaze bounced back by a
       Mirror Shield).
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- her cobra-hood ready stance: low and wide, one hand reared by her head, the other low and forward -----------
COBRA = S(lt=(-16, 14, 0), lt_p=(0, -0.75, 0), ut=(-6, 8, 0), head=(14, -12, 0), R=(0.3, 0.55, -0.55, 0.62),
          rw=(-60, 0, 0), L=(-0.3, -0.2, -0.9, 0.8), lw=(-60, 0, 0), feet=wide(1.2))

# F's first stage (the shields rising) deals no damage: its one 0.1 s touch window uses this harmless strike
# (damage=False: no damage, no hitstop).
TOUCH = strike("point", knock="none", power=0, radius=0, damage=False)

# =========================================================================================== M1: serpent-hair lashes
M1 = [
    # 1. arched back, then the head and chest whip forward and down, both hands hooded by her shoulders
    Clip([
        K(0.14, S(lt=(12, 0, 0), lt_p=(0, -0.3, 0), ut=(14, 0, 0), head=(-22, 0, 0), R=(0.5, 0.35, -0.35, 0.5),
                  rw=(-60, 0, 0), L=(-0.5, 0.35, -0.35, 0.5), lw=(-60, 0, 0), feet=stand(0.6))),
        K(0.08, S(lt=(-26, 0, 0), lt_p=(0, -0.7, 0), ut=(-24, 0, 0), head=(26, 0, 0), R=(0.55, 0.1, -0.6, 0.55),
                  rw=(-60, 0, 0), L=(-0.55, 0.1, -0.6, 0.55), lw=(-60, 0, 0), feet=lunge("L", 1.0)), ease="in",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1", sfx=["medusa/stone_tick"],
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
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1", sfx=["medusa/stone_tick"],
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
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1", sfx=["medusa/stone_tick"],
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
          snap=0.25, hitstop=0.12, hit=True, sfx=["medusa/stone_tick"],
          fx=[FX("cone", anchor="front", length=11, angle=60, dur=0.35, color="main"),
              FX("burst", anchor="hands", size=2.0, count=20, dur=0.6, color="second", motif="shard"),
              FX("ring", anchor="front", dist=3, radius=8, width=1.0, dur=0.45, air=True, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.18, S(lt=(-22, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(0.2, 0.0, -0.92, 0.88),
                  rw=(-40, 0, 0), L=(-0.2, 0.0, -0.92, 0.88), lw=(-40, 0, 0), feet=lunge("L", 1.55)), hold=0.2),
    ], notes="Corkscrew turn rising with arms hugged in, then a two-handed cobra strike. 0.35 s stagger."),
]

# =========================================================================================== Z: Turned at a Glance
# Stage 1 (lock 1.13 s): the serpents rear and hiss 0.3 s before the flash (the warning), her hands frame her eyes,
# the FLASH at 0.58 s, and the 0.5 s surge (90 degrees, 50 studs) as her gaze sweeps right to left.
# Recast (new, 0.6 s): Second Glance - a stamp and a narrower second flash that catches anyone who turned back too soon.
# Tail: she sways like a serpent.
Z = Move(
    tap=Clip([
        # the serpents rear: her arms rise up behind her head, hands hooded, the head shaking side to side
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-6, 18, 0), R=(0.45, 0.75, 0.35, 0.8),
                  rw=(-60, 0, 0), L=(-0.45, 0.75, 0.35, 0.8), lw=(-60, 0, 0), feet=stand(0.6)), ease="inout",
          fx=[FX("burst", anchor="head", size=1.6, count=14, dur=0.6, color="main", motif="snow")]),
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-6, -18, 0), R=(0.4, 0.8, 0.3, 0.8),
                 rw=(-60, 0, 0), L=(-0.4, 0.8, 0.3, 0.8), lw=(-60, 0, 0), feet=stand(0.6)),
          sfx=[SFX("medusa/hiss", delay=0.04)]),
        # crouched forward, both hands framing her eyes, trembling with the build-up
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  rw=(30, 0, 0), L=(0.73, 0.57, -0.38, 0.82), lw=(30, 0, 0), feet=wide(1.1)), label="gather",
          hold=0.05, tremble=1.5,
          fx=[FX("charge", anchor="head", size=2.6, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=10, width=0.9, dur=0.4, color="second")]),
        # FLASH: hands thrown open, chest and face thrust forward, eyes blazing: the 0.5 s surge begins
        K(0.08, S(lt=(-14, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.8, 0.35, 0.45, 0.9),
                  L=(-0.8, 0.35, 0.45, 0.9), feet=lunge("L", 1.3)), snap=0.2, hitstop=0.1, hit=(0.0, 0.5),
          mark="Release", label="release", sfx=["medusa/eye_flash"],
          fx=[FX("flash", intensity=0.6, dur=0.2, color="main"),
              FX("cone", anchor="front", length=50, angle=90, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=50, width=2.0, dur=0.8, color="second")]),
        # the gaze sweeps from right to left through the surge
        K(0.22, S(lt=(-10, -20, 0), lt_p=(0, -0.5, 0), ut=(2, -12, 0), head=(-4, -16, 0), R=(0.8, 0.3, 0.4, 0.88),
                  L=(-0.8, 0.3, 0.4, 0.88), feet=lunge("L", 1.3)), ease="inout"),
        K(0.25, S(lt=(-10, 20, 0), lt_p=(0, -0.5, 0), ut=(2, 12, 0), head=(-4, 16, 0), R=(0.8, 0.3, 0.4, 0.88),
                  L=(-0.8, 0.3, 0.4, 0.88), feet=lunge("L", 1.3)), ease="inout", hold=0.06,
          fx=[FX("cracks", anchor="front", dist=20, radius=30, dur=1.6, color="second")]),
        Cut("Second Glance", window=0.6,
            strike=strike("cone", knock="none", power=4, reach=40, angle=60),
            notes="A stamp and a second, narrower flash (60 degrees, 40 studs): +1 Stone on anyone who turned back "
                  "to face her too soon."),
        # a stamp and the second flash
        K(0.1, S(lt=(-22, 0, 0), lt_p=(0, -0.75, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.75, 0.2, 0.55, 0.9),
                 L=(-0.75, 0.2, 0.55, 0.9), feet=wide(1.2)), snap=0.2, hitstop=0.1, hit=True, payoff=True,
          sfx=["medusa/stamp", "medusa/eye_flash"],
          fx=[FX("flash", intensity=0.55, dur=0.2, color="main"),
              FX("cone", anchor="front", length=40, angle=60, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=1.0, color="accent", motif="snow")]),
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(0, 0, 0), head=(0, 0, 0), R=(0.72, 0.15, 0.5, 0.88),
                  L=(-0.72, 0.15, 0.5, 0.88), feet=wide(1.2)), hold=0.1),
        Tail("She sways like a serpent, chest one way and hips the other, arms waving."),
        K(0.3, S(lt=(-4, 0, 12), lt_p=(0, -0.4, 0), ut=(2, 0, -18), head=(-2, 0, 12), R=(0.7, 0.25, -0.55, 0.78),
                 rw=(-40, 0, 0), L=(-0.7, -0.2, -0.5, 0.78), lw=(30, 0, 0), feet=stand(0.6)), ease="inout"),
        K(0.3, S(lt=(-4, 0, -12), lt_p=(0, -0.4, 0), ut=(2, 0, 18), head=(-2, 0, -12), R=(0.7, -0.2, -0.5, 0.78),
                 rw=(30, 0, 0), L=(-0.7, 0.25, -0.55, 0.78), lw=(-40, 0, 0), feet=stand(0.6)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.2, color="second", motif="star")]),
    ], notes="Serpents rear and hiss, hands frame her eyes, the flash and its 0.5 s sweeping surge (stage 1, 1.13 s); "
             "recast: Second Glance, a stamp and a narrower flash; tail: serpent sway."),
    strike=strike("cone", knock="none", power=8, reach=50, angle=90),
    # hold: the narrowed 15-degree stare reaching 70 studs, released as a flash
    release_strike=strike("cone", knock="none", power=8, reach=70, angle=15),
    hold_fx=[FX("charge", anchor="head", size=2.4, dur=0.4, loop=True, color="main"),
             FX("beam", anchor="head", length=70, width=1.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: Every Strand a Serpent
# Stage 1 (lock 1.12 s): she plucks a serpent from her hair (its rattle-hiss is the warning), lays it along her arm,
# whip-casts it 30 studs (Release 0.61 s); as it strikes (0.88 s) her two fingers flip from her eyes to the target:
# "look at me", the 1.0 s facing lock. Recast on hit (new, 0.6 s): Come Closer - she beckons twice and the serpent
# reels the locked enemy 10 studs toward her, still facing her. Tail: she strokes the serpent back into her hair.
X = Move(
    tap=Clip([
        # she reaches up and plucks one serpent from the crown of her head, head tilted to it
        K(0.16, S(lt=(4, -8, 6), lt_p=(0, -0.3, 0), ut=(4, -6, 4), head=(-4, 10, 14), R=(-0.4, 0.8, -0.3, 0.62),
                  rw=(-30, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=stand(0.55)), ease="inout", hold=0.04,
          sfx=["medusa/pluck"],
          fx=[FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.5, color="main", motif="glyph")]),
        # laid along her arm like a javelin, drawn back high, the left hand sighting the target
        K(0.16, S(lt=(4, -50, 0), lt_p=(0, -0.45, 0), ut=(6, -24, 0), head=(-2, 46, 0), R=(0.5, 0.5, 0.7, 0.85),
                  rw=(30, 0, 0), L=(-0.3, 0.2, -0.93, 0.9), feet=lunge("L", 1.3)), label="gather", hold=0.08,
          tremble=1.4,
          fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=8, width=0.9, dur=0.4, color="second")]),
        # the whip-cast: the arm comes over the top...
        K(0.05, S(lt=(-6, -14, 0), lt_p=(0, -0.55, 0), ut=(-2, -6, 0), head=(4, 18, 0), R=(0.3, 0.85, 0.05, 0.9),
                  rw=(0, 0, 0), L=(-0.45, -0.1, -0.2, 0.8), feet=lunge("L", 1.5)), ease="linear"),
        # ...and down through a long lunge, the serpent darting off hissing (30 studs in 0.27 s)
        K(0.07, S(lt=(-22, 24, 0), lt_p=(0, -0.7, 0), ut=(-10, 16, 0), head=(10, -14, 0), R=(-0.1, -0.15, -0.95, 0.92),
                 rw=(-60, 0, 0), L=(-0.55, -0.45, 0.6, 0.85), feet=lunge("L", 1.7)), snap=0.2,
          mark="Release", label="release", sfx=["medusa/serpent_dart"],
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=30, speed=110, trail=True, impact=True,
                 color="main", motif="glyph"),
              FX("slash", anchor="root", radius=10, arc=160, tilt=70, spin=1, width=1.1, dur=0.24, color="second"),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.45, color="main", motif="spark")]),
        # "look at me": two fingers to her own eyes...
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(0, 0, 0), head=(-2, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  rw=(0, 0, 0), L=(-0.45, -0.8, 0.2, 0.75), feet=stand(0.6)), ease="inout"),
        # ...flipped out to point at the target as the serpent strikes: it coils under their chin and turns their head
        K(0.08, S(lt=(-12, 6, 0), lt_p=(0, -0.5, 0), ut=(-4, 4, 0), head=(4, -4, 0), R=(0.1, 0.1, -0.95, 0.92),
                  rw=(-30, 0, 0), L=(-0.45, -0.8, 0.2, 0.75), feet=lunge("L", 1.1)), snap=0.2, tier="Heavy",
          hit=True, mark="VFX_Grab", sfx=["medusa/coil"],
          fx=[FX("tether", anchor="hand_r", dist=30, width=1.2, dur=1.0, color="main"),
              FX("burst", anchor="front", dist=30, size=2.6, count=20, dur=0.8, color="main", motif="glyph"),
              FX("flash", intensity=0.3, dur=0.15, color="main")]),
        K(0.16, S(lt=(-10, 4, 0), lt_p=(0, -0.48, 0), ut=(-3, 3, 0), head=(2, -3, 0), R=(0.12, 0.12, -0.93, 0.9),
                  rw=(-20, 0, 0), L=(-0.45, -0.8, 0.2, 0.75), feet=lunge("L", 1.1)), ease="inout", hold=0.08),
        Cut("Come Closer", window=0.6, on_hit=True,
            strike=strike("line", knock="pull", power=3, reach=30, width=4, at="VFX_Reel"),
            notes="On hit: she beckons twice and the serpent reels the locked enemy 10 studs toward her, still facing "
                  "her (into M1 range, inside her gaze)."),
        # she beckons them in with a curl of her fingers, twice, head tilted: the serpent reels them in
        K(0.16, S(lt=(6, -10, 6), lt_p=(0, -0.35, 0), ut=(6, -6, 4), head=(-6, 8, 12), L=(-0.3, 0.1, -0.92, 0.8),
                  lw=(40, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6)), ease="inout",
          sfx=["medusa/beckon"],
          fx=[FX("tether", anchor="hand_l", dist=24, width=0.9, dur=0.6, color="second")]),
        K(0.12, S(lt=(8, -10, 6), lt_p=(0, -0.35, 0), ut=(8, -6, 4), head=(-8, 8, 12), L=(-0.3, 0.2, -0.75, 0.6),
                  lw=(-60, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6)), tier="Medium", hit=True, payoff=True,
          mark="VFX_Reel",
          fx=[FX("tether", anchor="hand_l", dist=18, width=1.1, dur=0.5, color="main")]),
        K(0.12, S(lt=(6, -10, 6), lt_p=(0, -0.35, 0), ut=(6, -6, 4), head=(-6, 8, 12), L=(-0.3, 0.1, -0.92, 0.8),
                  lw=(40, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6))),
        K(0.12, S(lt=(8, -10, 6), lt_p=(0, -0.35, 0), ut=(8, -6, 4), head=(-8, 8, 12), L=(-0.3, 0.2, -0.75, 0.6),
                  lw=(-60, 0, 0), R=(0.45, -0.8, 0.2, 0.75), feet=stand(0.6)), hold=0.15,
          fx=[FX("burst", anchor="front", dist=12, size=1.8, count=14, dur=1.0, color="second", motif="spark")]),
        Tail("She strokes the serpent back into her hair, head tilted to it."),
        K(0.3, S(lt=(4, -8, 6), lt_p=(0, -0.3, 0), ut=(4, -6, 4), head=(-4, 10, 14), R=(-0.4, 0.8, -0.3, 0.62),
                 rw=(-30, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=stand(0.55)), ease="inout", hold=0.3),
    ], notes="Plucks a serpent, javelin gather, whip-casts it, 'look at me' locks their head (stage 1, 1.12 s); recast "
             "on hit: Come Closer, two beckons reel them in; tail: the serpent back into her hair."),
    strike=strike("point", knock="none", power=10, at="VFX_Grab", radius=4, centre=30),
    # hold: a hundred serpents hiss in a 25-stud ring: everyone inside snaps round to face her (no damage)
    release_strike=strike("circle", knock="none", power=0, radius=25, damage=False),
    hold_fx=[FX("ring", anchor="feet", radius=25, dur=0.4, width=1.2, loop=True, color="main"),
             FX("charge", anchor="head", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== C: Golden Wings
# Stage 1 (lock 1.39 s): a short folded-wing crouch, the wings SNAP open in a leap (the 16-stud buffet at 0.33 s,
# knockback 12), then the 1 s flight: two wing beats and a glide, landing with the wings spread wide.
# No recast. Tail: she rises and folds them away. The hold hovers (Hover loop).
C = Move(
    tap=Clip([
        # crouched low, wings folded tight behind her, head bowed, trembling to spring
        K(0.14, S(lt=(-28, 0, 0), lt_p=(0, -1.05, 0), ut=(-14, 0, 0), head=(-6, 0, 0), R=(0.35, -0.35, 0.85, 0.82),
                  L=(-0.35, -0.35, 0.85, 0.82), feet=squat(0.9)), ease="inout", label="gather", hold=0.05,
          tremble=1.5,
          fx=[FX("charge", anchor="root", size=3.0, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=10, width=0.9, dur=0.4, color="main")]),
        # the wings SNAP open as she leaps: the 16-stud buffet
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.75, 0.6, 0.2, 0.92),
                  L=(-0.75, 0.6, 0.2, 0.92), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=air(0.4, 0.5), air=True),
          snap=0.2, hitstop=0.1, hit=True, mark=["VFX_Impact", "VFX_Wing"], label="release",
          sfx=["medusa/wings"],
          fx=[FX("ring", anchor="feet", radius=16, width=2.0, dur=0.6, color="main"),
              FX("burst", anchor="root", size=4.0, count=34, dur=1.0, color="main", motif="feather"),
              FX("debris", anchor="feet", count=14, size=1.6, dur=0.9),
              FX("shake", intensity=0.45, dur=0.3)]),
        # flying: low over the ground, a downbeat...
        K(0.18, S(lt=(-46, 0, 0), lt_p=(0, 2.6, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.8, -0.45, 0.2, 0.92),
                  L=(-0.8, -0.45, 0.2, 0.92), legs=DIVE_AIR, air=True), ease="in", sfx=["medusa/wingbeat"],
          fx=[FX("trail", anchor="root", dur=0.9, width=3.0, afterimages=4, color="main"),
              FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="main", motif="feather")]),
        # ...an upbeat...
        K(0.16, S(lt=(-44, 0, 0), lt_p=(0, 3.0, 0), ut=(-6, 0, 0), head=(28, 0, 0), R=(0.7, 0.6, 0.3, 0.9),
                  L=(-0.7, 0.6, 0.3, 0.9), legs=DIVE_AIR, air=True), ease="out"),
        # ...a second downbeat, then the glide, wings spread, her shadow ringed in green below
        K(0.16, S(lt=(-46, 0, 0), lt_p=(0, 3.1, 0), ut=(-8, 0, 0), head=(30, 0, 0), R=(0.8, -0.45, 0.2, 0.92),
                  L=(-0.8, -0.45, 0.2, 0.92), legs=DIVE_AIR, air=True), ease="in", sfx=["medusa/wingbeat"],
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="main", motif="feather"),
              FX("ring", anchor="feet", radius=30, width=1.2, dur=0.8, color="second")]),
        K(0.24, S(lt=(-36, 0, 0), lt_p=(0, 2.2, 0), ut=(-6, 0, 0), head=(26, 0, 0), R=(0.88, 0.1, 0.3, 0.92),
                  L=(-0.88, 0.1, 0.3, 0.92), legs=DIVE_AIR, air=True), ease="inout"),
        # touch-down: a crouch with the wings spread wide behind her, chin up, facing them
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, 0.5, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.8, 0.05, 0.35, 0.9),
                  L=(-0.8, 0.05, 0.35, 0.9), feet=air(0.6, 0.4), air=True), ease="inout"),
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.8, 0.2, 0.45, 0.9),
                  L=(-0.8, 0.2, 0.45, 0.9), feet=wide(1.2)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=14, width=1.4, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=1.0, color="main", motif="feather")]),
        Tail("She rises and folds the golden wings away, arms sweeping down to her sides."),
        K(0.4, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.35, -0.85, 0.35, 0.85),
                 L=(-0.35, -0.85, 0.35, 0.85), feet=stand(0.55)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.6, color="main", motif="feather")]),
    ], notes="Folded-wing crouch, the wings snap open in a leap (buffet), two wing beats and a glide over 1 s, lands "
             "with wings spread (stage 1, 1.39 s); tail: folds them away."),
    strike=strike("circle", knock="back", power=12, at="VFX_Impact", radius=16),
    motion=leap("VFX_Wing", "Land", 45, 18),
    # hold: she hovers 20 studs up for up to 3 s (drifting where she steers), her gaze a 30-stud circle below
    release_strike=strike("circle", knock="none", power=0, radius=30, damage=False),
    release_motion=rise("VFX_Wing", "Land", 20, 3.0),
    hold_fx=[FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main"),
             FX("zone", anchor="feet", radius=30, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Road of Statues
# Stage 1 (lock 1.42 s): her open palm carries her gaze across the fan while marble veins race through it for 1 s
# (the warning), down on her knees with both palms to the ground, the statues surge up at 1.01 s (tier 4, +10% per
# Stone) and her hands snap to frame her face for the petrifying flash (3+ Stone: 1.2 s). No recast.
# Tail: she stands as a statue herself.
V = Move(
    tap=Clip([
        # the gaze sweeps the fan: an arm held out palm-first carries it from right to left; the veins race out
        K(0.2, S(lt=(-6, -30, 0), lt_p=(0, -0.45, 0), ut=(-2, -20, 0), head=(0, -14, 0), L=(0.4, 0.2, -0.9, 0.88),
                 lw=(50, 0, 0), R=(0.3, -0.9, 0.2, 0.85), feet=wide(1.0)), ease="inout",
          sfx=[SFX("medusa/veins", delay=-0.2)],
          fx=[FX("cracks", anchor="front", dist=25, radius=50, dur=2.2, color="accent", delay=-0.2)]),
        K(0.28, S(lt=(-6, 30, 0), lt_p=(0, -0.45, 0), ut=(-2, 20, 0), head=(0, 14, 0), L=(-0.6, 0.2, -0.75, 0.88),
                  lw=(50, 0, 0), R=(0.3, -0.9, 0.2, 0.85), feet=wide(1.0)), ease="inout",
          fx=[FX("cone", anchor="front", length=50, angle=90, dur=0.6, color="second")]),
        # down on her knees, both palms pressed to the ground
        K(0.22, S(lt=(-36, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(22, 0, 0), R=(-0.1, -0.75, -0.65, 0.95),
                  L=(0.1, -0.75, -0.65, 0.95), feet=kneel("R")), ease="in", label="gather", hold=0.12, tremble=1.3,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.3, color="main")]),
        # she lifts the statues up out of the earth with both arms
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-18, 0, 0), R=(0.45, 0.8, -0.35, 0.92),
                  L=(-0.45, 0.8, -0.35, 0.92), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=tiptoe(0.6)), snap=0.2,
          tier="Heavy", hit=True, label="release",
          fx=[FX("spikes", anchor="front", dist=4, pattern="line", length=50, count=10, height=12, dur=1.2,
                 color="accent"),
              FX("hero", shape="army", species="army", anchor="front", dist=45, size=36, strike=0.0, dur=3.2,
                 color="accent", color2="main"),
              FX("burst", anchor="front", dist=30, size=5.0, count=36, dur=1.2, color="accent", motif="shard"),
              FX("shake", intensity=0.5, dur=0.35)]),
        # hands snap to frame her face: the petrifying flash
        K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                 L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.0)), snap=0.2, tier="Heavy", hit=True, payoff=True,
          sfx=["medusa/eye_flash"],
          fx=[FX("flash", intensity=0.65, dur=0.25, color="accent"),
              FX("cone", anchor="front", length=50, angle=90, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.4, color="accent", motif="snow")]),
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(0, 0, 0), head=(2, 0, 0), R=(-0.7, 0.55, -0.4, 0.82),
                  L=(0.7, 0.55, -0.4, 0.82), feet=wide(1.0)), hold=0.1),
        Tail("She stands as a statue herself: weight on one leg, hip cocked, a hand behind her head."),
        K(0.35, S(lt=(0, 10, 10), lt_p=(0, -0.2, 0), ut=(2, 6, -8), head=(-6, -16, 8), R=(-0.45, 0.82, 0.25, 0.62),
                  L=(-0.25, -0.9, 0.1, 0.92), feet={"R": (0.35, -0.1, 0), "L": (-0.5, 0.4, 0.05, 20)}),
          ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=2.2, count=16, dur=1.6, color="accent", motif="snow"),
              FX("aura", anchor="root", size=1.6, dur=1.4, color="accent")]),
    ], notes="Gaze sweeps the fan as the marble veins race out (1 s), palms to the ground, the statues surge up, the "
             "petrifying flash (stage 1, 1.42 s); tail: she poses as a statue."),
    strike=strike("cone", knock="back", power=10, reach=50, angle=90),
    # hold: Make Them a Monument: one aimed enemy within 50 studs (3+ Stone) petrifies 1.2 s at tier 5
    release_strike=strike("point", knock="none", power=16, radius=4),
    hold_fx=[FX("charge", anchor="head", size=2.6, dur=0.4, loop=True, color="accent"),
             FX("zone", anchor="front", dist=30, radius=10, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: The Mirrored Shield
# Stage 1 (super armour): veiled behind her crossed arms, a knee raised, the STAMP, and eight bronze shields burst up
# in a 60-stud ring over 1.5 s (leave now); she rises unveiled as the Gorgon (the form swap) and lands. For 10 s every
# shield carries her gaze. Recast (the design's own, within the 10 s): The Last Reflection - four quarter-turns, a
# flash at every pair of shields, petrifying anyone at 3+ Stone for 1.5 s. Tail: a cobra coil.
F = Move(
    tap=Clip([
        # veiled behind her crossed forearms, crouched
        K(0.3, S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(-0.78, 0.45, -0.45, 0.72),
                 L=(0.78, 0.4, -0.45, 0.72), feet=stand(0.55)), ease="inout", hold=0.3, tremble=0.6,
          mark="SuperArmorStart@-0.3",
          fx=[FX("darken", intensity=0.65, dur=10.0),
              FX("aura", anchor="root", size=1.6, dur=1.0, color="second")]),
        # a knee raised...
        K(0.2, S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(-0.78, 0.45, -0.45, 0.72),
                 L=(0.78, 0.4, -0.45, 0.72), feet=one_leg("L", 1.2)), ease="out"),
        # ...STAMP: eight bronze shields burst up in a ring 60 studs out (1.5 s rise)
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.85, 0), ut=(-12, 0, 0), head=(12, 0, 0), R=(-0.78, 0.45, -0.45, 0.72),
                 L=(0.78, 0.4, -0.45, 0.72), feet=wide(1.2)), ease="in", snap=0.2, hitstop=0.1,
          hit=(0.0, 0.1), tier="Light", sfx=["medusa/shields_rise"],
          fx=[FX("spikes", anchor="feet", pattern="ring", length=60, count=8, height=12, dur=1.5, color="main"),
              FX("ring", anchor="feet", radius=60, width=3.0, dur=1.0, color="main"),
              FX("shake", intensity=0.6, dur=0.4)]),
        # she rises into the air, unveiling: arms sweep apart from her face (the Gorgon Unveiled)
        K(0.4, S(lt=(10, 0, 0), lt_p=(0, 2.2, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.8, 0.4, -0.3, 0.92),
                 L=(-0.8, 0.4, -0.3, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=air(0.5, 0.3), air=True),
          ease="out", mark=["ModelSwap", "VFX_Transform", "IFrameStart"], sfx=["medusa/eye_flash"],
          fx=[FX("hero", shape="eye", anchor="feet", dist=0, size=60, strike=1.6, dur=5.0, color="main",
                 color2="accent"),
              FX("flash", intensity=0.5, dur=0.25, color="main"),
              FX("burst", anchor="root", size=5.0, count=40, dur=1.2, color="accent", motif="shard"),
              FX("aura", anchor="root", size=2.4, dur=10.0, persist=True, color="main")]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, 2.5, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.85, 0.25, -0.3, 0.92),
                 L=(-0.85, 0.25, -0.3, 0.92), feet=air(0.5, 0.3), air=True), ease="inout", hold=0.3),
        # down, wide and low
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.7, 0.2, -0.5, 0.88),
                  L=(-0.7, 0.2, -0.5, 0.88), feet=wide(1.3)), ease="in", mark=["Land", "IFrameEnd", "SuperArmorEnd"],
          fx=[FX("ring", anchor="feet", radius=20, width=1.6, dur=0.6, color="main")]),
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.85, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(0.68, 0.25, -0.5, 0.86),
                  L=(-0.68, 0.25, -0.5, 0.86), feet=wide(1.3)), hold=0.06),
        Cut("The Last Reflection", window=0.8, reoffer=9.0,
            strike=strike("circle", knock="back", power=10, at="VFX_Ultimate", radius=60),
            notes="Press F again during the 10 s (or it fires as the shields fall): four quarter-turns, every shield "
                  "flashes (tier 5 to all inside), petrifying anyone at 3+ Stone for 1.5 s."),
        # The Last Reflection: four snap quarter-turns, her hands framing her eyes, a flash at every pair of shields
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, hit=True, hitstop=0.1,
          mark=["VFX_Ultimate", "SuperArmorStart@-0.14"], sfx=["medusa/reflection"],
          fx=[FX("flash", intensity=0.5, dur=0.15, color="main"),
              FX("cone", anchor="front", length=60, angle=90, dur=0.4, color="main")]),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, hit=True, hitstop=0.1,
          sfx=["medusa/reflection"],
          fx=[FX("flash", intensity=0.5, dur=0.15, color="main"),
              FX("cone", anchor="front", length=60, angle=90, dur=0.4, color="main")]),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, hit=True, hitstop=0.1,
          sfx=["medusa/reflection"],
          fx=[FX("flash", intensity=0.5, dur=0.15, color="main"),
              FX("cone", anchor="front", length=60, angle=90, dur=0.4, color="main")]),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(-0.73, 0.57, -0.38, 0.82),
                  L=(0.73, 0.57, -0.38, 0.82), feet=wide(1.2)), spin=90, tier="Ultimate", hit=True, payoff=True,
          mark=["Impact", "SuperArmorEnd@+0.3"], sfx=["medusa/reflection"],
          fx=[FX("flash", intensity=0.7, dur=0.3, color="accent"),
              FX("ring", anchor="feet", radius=60, width=4.0, dur=1.0, color="accent"),
              FX("burst", anchor="root", size=6.0, count=46, dur=1.4, color="accent", motif="snow"),
              FX("shake", intensity=0.9, dur=0.6)]),
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.82, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(-0.7, 0.55, -0.4, 0.82),
                  L=(0.7, 0.55, -0.4, 0.82), feet=wide(1.2)), hold=0.2, tremble=0.6),
        Tail("She sinks into a cobra coil, one hand reared by her head, the other low and forward."),
        K(0.4, COBRA, ease="inout", hold=0.7, tremble=0.4,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=2.0, color="accent", motif="snow")]),
    ], notes="Veiled, she stamps up eight shields (1.5 s rise), rises unveiled as the Gorgon, lands (stage 1); recast: "
             "The Last Reflection, four flash quarter-turns; tail: cobra coil."),
    strike=TOUCH,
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
      mark="VFX_Windup", sfx=["medusa/stone_crack"],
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
              L=(-0.8, -0.45, 0.2, 0.92), feet=air(0.4, 0.3), air=True), ease="in", sfx=["medusa/wingbeat"],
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
      tremble=0.4, sfx=["medusa/eye_flash"],
      fx=[FX("burst", anchor="head", size=2.4, count=20, dur=1.6, color="main", motif="star"),
          FX("ring", anchor="head", radius=6, width=1.0, dur=1.2, air=True, color="main")]),
    # ready: the cobra coil
    K(0.4, COBRA, ease="inout", hold=0.5, tremble=0.3),
], notes="A stone guardian cracks and bursts free into the air, beats her golden wings, lands, frames her face, coils.")


# =========================================================================================== v5 extras
# Passive "While the Serpents Wake": whoever strikes her back meets a serpent's eyes (+1 Stone). Upper body: her head
# and chest snap round over her shoulder, a hooded hand reared by her head, the serpents glaring back.
BACK_GLARE = Extra("BackGlare", Clip([
    K(0.07, S(ut=(10, -38, -6), head=(-8, -50, 0), R=(0.55, 0.6, 0.45, 0.62), rw=(-60, 0, 0),
              L=(-0.45, -0.3, -0.75, 0.7), lw=(-60, 0, 0), feet=stand(0.6)), snap=0.2,
      sfx=["medusa/back_glare"],
      fx=[FX("burst", anchor="head", size=1.4, count=14, dur=0.5, color="main", motif="snow"),
          FX("ring", anchor="head", radius=4, width=0.6, dur=0.4, air=True, color="second")]),
    K(0.16, S(ut=(8, -32, -4), head=(-6, -44, 0), R=(0.5, 0.55, 0.4, 0.6), rw=(-50, 0, 0),
              L=(-0.45, -0.35, -0.72, 0.7), lw=(-50, 0, 0), feet=stand(0.6)), hold=0.12, tremble=0.8),
    K(0.25, S(ut=(0, 0, 0), head=(0, 0, 0), R=(0.3, -0.85, 0.1, 0.8), L=(-0.3, -0.85, 0.1, 0.8), feet=stand(0.6)),
      ease="inout"),
], mask="upper", notes="Passive: struck from behind, her serpents snap round and glare back over her shoulder "
                       "(+1 Stone on the attacker; upper body)."), role="passive")

# C hold: hovering 20 studs up, wings beating slowly, her gaze turned straight down as a 30-stud circle.
HOVER_UP = S(lt=(-6, 0, 0), lt_p=(0, 2.4, 0), ut=(-10, 0, 0), head=(-30, 0, 0), R=(0.8, 0.45, 0.3, 0.9),
             L=(-0.8, 0.45, 0.3, 0.9), feet=air(0.5, 0.35), air=True)
HOVER = Extra("Hover", Clip([
    K(0, HOVER_UP, mark="VFX_Hover",
      fx=[FX("zone", anchor="feet", radius=30, dur=1.2, color="second")]),
    K(0.35, S(lt=(-8, 0, 0), lt_p=(0, 2.2, 0), ut=(-12, 0, 0), head=(-32, 0, 0), R=(0.8, -0.45, 0.25, 0.9),
              L=(-0.8, -0.45, 0.25, 0.9), feet=air(0.5, 0.4), air=True), ease="in", sfx=["medusa/wingbeat"],
      fx=[FX("burst", anchor="root", size=1.6, count=10, dur=0.6, color="main", motif="feather")]),
    K(0.45, HOVER_UP, ease="inout"),
], loop=True, notes="C hold: hovering 20 studs up, slow wing beats, her gaze turned straight down on a 30-stud "
                    "circle."), role="loop", key="C")

# Z outcome: a Mirror Shield bounces her flash back: she flinches from her own reflection, a forearm thrown across
# her eyes, marble frost creeping up her shins (the 2 Stone land on her), then shakes it off.
REFLECTED = Extra("Reflected", Clip([
    K(0.1, S(lt=(14, 0, -6), lt_p=(0, -0.4, 0), ut=(10, 16, -8), head=(-14, 20, 0), R=(-0.75, 0.55, -0.3, 0.7),
             L=(-0.5, -0.4, 0.6, 0.8), feet=lunge("R", 0.9)), snap=0.2, sfx=["medusa/mirror_bounce"],
      fx=[FX("flash", intensity=0.3, dur=0.12, color="main"),
          FX("burst", anchor="feet", size=1.8, count=16, dur=1.0, color="accent", motif="snow")]),
    K(0.3, S(lt=(10, 0, -4), lt_p=(0, -0.5, 0), ut=(8, 14, -6), head=(-10, 18, 0), R=(-0.72, 0.5, -0.35, 0.7),
             L=(-0.55, -0.45, 0.55, 0.8), feet=lunge("R", 0.9)), hold=0.2, tremble=1.8, sfx=["medusa/stone_tick"]),
    # she shakes the frost off her legs, chest rolling, hands flicking down
    K(0.2, S(lt=(-10, -10, 6), lt_p=(0, -0.55, 0), ut=(-6, -12, 8), head=(8, -6, 0), R=(0.6, -0.7, -0.2, 0.85),
             rw=(40, 0, 0), L=(-0.6, -0.7, -0.2, 0.85), lw=(40, 0, 0), feet=wide(1.0)), ease="inout",
      fx=[FX("burst", anchor="feet", size=1.4, count=12, dur=0.6, color="accent", motif="dust")]),
    K(0.3, COBRA, ease="inout", hold=0.15),
], notes="Z outcome: a Mirror Shield bounces her flash back; she flinches behind a forearm as frost creeps up her "
         "shins, then shakes it off into the cobra coil."), role="outcome", key="Z")

KIT = Kit("Medusa", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN, extras=[BACK_GLARE, HOVER, REFLECTED],
          notes="The Gorgon: sinuous serpent coils that strike all at once; her head lashes and her eyes are the set-piece.")
