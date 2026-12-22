"""Scheherazade (Fable, bare hands and a ribbon of ink-black night): the storyteller who never finishes a tale.

v5: every move is staged the way her signature works. Stage 1 is the OPENING; the recast is the FINALE, held as a
Cliffhanger (a gold bookmark circling her lamp) for up to 6 s and told when she presses the key again, from wherever
she is. The stage-1 clip ends on the "best part" pose and the finale stage is cut from the same choreography.
  M1   ribbon lashes: a left underarm lash on a forward step, an overhead lasso cracked down to the right, a low
       sweep from one knee along the floor, and the finisher: she writes a gold word in the air and stabs the full stop.
  Z    The Jinni in the Fisherman's Jar: hauls the net, hefts the jar and peers at the seal, hurls it two-handed, wags
       a finger "not yet" | finale: a finger-snap, both arms flung up as the jinni bursts out | tail: dusts her palms.
  X    The Ebony Horse: vaults astride, turns the rising pin (click), a 1 s flight low over its neck, arm flung up,
       hops down | finale: the second pin, she rears with fists up and pounds down twice | tail: strokes its neck.
  C    Morning Overtook Her: finger to her lips for the 0.8 s hush, traces the frozen sketch | finale (only after a
       catch): blows the pages off her palm, stirs the whirl overhead | tail: curtsy.
  V    The Palace Built in a Night: kneels and rubs the lamp 0.6 s, springs up as the jinni bursts out, arms sweep
       open as the palace blooms 40 studs off | finale "New lamps for old!": the 0.5 s offer, the lamp-arm flung
       the way she aims, the palace carried and crashed down | tail: a deep salaam.
  F    Dawn After the Thousand and First Night: palms pressed like a closed book, opens it vast (1.2 s nightfall),
       reads, lights three sky lamps (super armour) | finale "Dawn": sinks hugging the book, springs into the dawn
       wave, floats in the gold light | tail: the queen's curtsy.
  Awaken  Queen of a Thousand and One Nights: lounging on her cushions telling the last tale with both hands, she closes
       it, rises off the cushions in a slow turn with the lamps circling, is crowned in the air, holds court on a
       floating throne, steps down, and takes her ready stance.
  Extras  SmokeSlip (passive, upper body: an M1 passes through her as lamp smoke); Bookmark and Cliffhanger (upper
       body: a finale banked, then the lamp carried high while finales are held); Unheard (C outcome: the hush
       catches nothing).
"""
from powers_v4_lib import *  # noqa: F401,F403
from powers_v4_lib import _auto_release

# ---- astride the ebony horse (knees out round its barrel), and the vault that gets her up there ------------------
RIDE = {"RightUpperLeg": (70, 0, 28), "RightLowerLeg": (-75, 0, 0), "RightFoot": (10, 0, 0),
        "LeftUpperLeg": (70, 0, -28), "LeftLowerLeg": (-75, 0, 0), "LeftFoot": (10, 0, 0)}
VAULT = {"RightUpperLeg": (60, 0, 60), "RightLowerLeg": (-20, 0, 0), "RightFoot": (0, 0, 0),
         "LeftUpperLeg": (20, 0, -8), "LeftLowerLeg": (-40, 0, 0), "LeftFoot": (-10, 0, 0)}
# ---- lounging on her cushions, legs stretched out before her ------------------------------------------------------
LOUNGE = {"RightUpperLeg": (74, 0, 9), "RightLowerLeg": (-6, 0, 0), "RightFoot": (12, 0, 0),
          "LeftUpperLeg": (70, 0, -9), "LeftLowerLeg": (-14, 0, 0), "LeftFoot": (12, 0, 0)}
SIT_KNEES = {"RightUpperLeg": (110, 0, 12), "RightLowerLeg": (-122, 0, 0), "RightFoot": (6, 0, 0),
             "LeftUpperLeg": (110, 0, -12), "LeftLowerLeg": (-122, 0, 0), "LeftFoot": (6, 0, 0)}
# ---- the curtsy: right foot drawn back behind the left, both knees bent -----------------------------------------
CURTSY = {"R": (0.3, 1.0, 0.05, 28), "L": (-0.3, -0.3, 0)}


def opening(clip):
    """The opening only (the beats before the first Cut): the hold versions end on the cliffhanger too, and the
    finale is told later with the same key."""
    beats = []
    for b in clip.beats:
        if isinstance(b, (Cut, Tail)):
            break
        beats.append(b)
    beats[-1] = beats[-1].copy(hold=beats[-1].hold + 0.15)       # the cliffhanger pose, held a little longer
    return _auto_release(Clip(beats, notes=clip.notes))


# Openings that deal no damage (X's flight, F's nightfall) carry one 0.1 s touch window with this harmless strike
# (damage=False: no damage, no hitstop; game code applies the opening's effect at that moment).
TOUCH = strike("point", knock="none", power=0, radius=0, damage=False)

# =========================================================================================== M1: ribbon of night
M1 = [
    # 1. a left underarm lash on a forward step, the right hand veiling her face
    Clip([
        K(0.14, S(lt=(6, 22, 0), lt_p=(0, -0.35, 0), ut=(4, 14, 0), head=(0, -14, 0), L=(-0.55, -0.55, 0.62, 0.9),
                  lw=(40, 0, 0), R=(-0.83, 0.35, -0.45, 0.81), feet=stand(0.5))),
        K(0.09, S(lt=(-12, -24, 0), lt_p=(0, -0.6, 0), ut=(-6, -16, 0), head=(4, 14, 0), L=(-0.25, 0.35, -0.9, 0.93),
                  lw=(-50, 0, 0), R=(-0.83, 0.35, -0.45, 0.81), feet=lunge("R", 1.3)), ease="out",
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=12, arc=160, tilt=-58, spin=-1, width=1.4, dur=0.24, color="accent",
                 particles=True),
              FX("burst", anchor="hand_l", size=0.9, count=10, dur=0.4, color="main", motif="spark")]),
        K(0.16, S(lt=(-8, -20, 0), lt_p=(0, -0.55, 0), ut=(-4, -12, 0), head=(2, 12, 0), L=(-0.3, 0.25, -0.9, 0.9),
                  lw=(-20, 0, 0), R=(-0.8, 0.3, -0.5, 0.8), feet=lunge("R", 1.25)), hold=0.1),
    ], notes="Left underarm ribbon lash on a forward step, the right hand veiling her face."),
    # 2. the ribbon lassoed round over her head, then cracked down and out to the right
    Clip([
        K(0.13, S(lt=(8, 10, 0), lt_p=(0, -0.3, 0), ut=(8, 6, 0), head=(-10, 0, 0), R=(-0.2, 0.85, 0.35, 0.9),
                  rw=(30, 0, 0), L=(-0.75, -0.2, -0.5, 0.8), feet=stand(0.6))),
        K(0.1, S(lt=(6, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.45, 0.8, -0.35, 0.9),
                 rw=(20, 0, 0), L=(-0.75, -0.2, -0.5, 0.8), feet=stand(0.6)), ease="linear"),
        K(0.08, S(lt=(-14, -28, 0), lt_p=(0, -0.7, 0), ut=(-6, -18, 0), head=(8, 16, 0), R=(0.75, -0.45, -0.45, 0.93),
                  rw=(-60, 0, 0), L=(-0.7, 0.35, 0.35, 0.85), feet=wide(1.15)), ease="in",
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=52, spin=1, width=1.4, dur=0.24, color="accent",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.4, color="main", motif="smoke")]),
        K(0.16, S(lt=(-10, -24, 0), lt_p=(0, -0.65, 0), ut=(-4, -14, 0), head=(6, 14, 0), R=(0.7, -0.5, -0.4, 0.9),
                  rw=(-30, 0, 0), L=(-0.7, 0.3, 0.35, 0.85), feet=wide(1.15)), hold=0.08),
    ], notes="Ribbon lassoed overhead, then cracked down and out to the right in a wide stance."),
    # 3. down onto one knee, the ribbon swept flat along the floor from left to right
    Clip([
        K(0.14, S(lt=(-10, 30, 0), lt_p=(0, -0.45, 0), ut=(-4, 20, 0), head=(6, -20, 0), R=(-0.8, -0.3, -0.4, 0.85),
                  L=(-0.6, 0.5, 0.4, 0.85), feet=lunge("R", 1.0))),
        K(0.1, S(lt=(-22, -34, 0), lt_p=(0, -0.95, 0), ut=(-10, -24, 0), head=(14, 24, 0), R=(0.85, -0.45, -0.25, 0.93),
                 rw=(-40, 0, 0), L=(-0.7, 0.55, 0.2, 0.88), feet=kneel("L")), ease="inout",
          snap=0.1, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=12, arc=180, tilt=0, spin=1, width=1.6, dur=0.26, color="accent",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.2, count=12, dur=0.45, color="main", motif="dust")]),
        K(0.18, S(lt=(-18, -30, 0), lt_p=(0, -0.95, 0), ut=(-8, -20, 0), head=(12, 20, 0), R=(0.8, -0.4, -0.3, 0.9),
                  rw=(-20, 0, 0), L=(-0.65, 0.5, 0.25, 0.86), feet=kneel("L")), hold=0.1),
    ], notes="Down on one knee, the ribbon swept flat along the floor from left to right."),
    # 4. she writes a gold word in the air (two strokes) and stabs the full stop into them
    Clip([
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(-0.1, 0.55, -0.8, 0.85),
                 rw=(-20, 0, 0), L=(-0.55, -0.4, -0.4, 0.7), feet=tiptoe(0.5))),
        K(0.08, S(lt=(4, -6, 0), lt_p=(0, -0.2, 0), ut=(4, -4, 0), head=(-4, 0, 0), R=(0.35, 0.2, -0.9, 0.88),
                  rw=(-20, 0, 0), L=(-0.55, -0.4, -0.4, 0.7), feet=tiptoe(0.5)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=0.8, count=8, dur=0.5, color="main", motif="glyph")]),
        K(0.08, S(lt=(4, 6, 0), lt_p=(0, -0.2, 0), ut=(4, 4, 0), head=(-4, 0, 0), R=(-0.25, 0.15, -0.92, 0.88),
                  rw=(-20, 0, 0), L=(-0.55, -0.4, -0.4, 0.7), feet=tiptoe(0.5)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=0.8, count=8, dur=0.5, color="main", motif="glyph")]),
        K(0.1, S(lt=(8, -12, 0), lt_p=(0, -0.1, 0), ut=(6, -8, 0), head=(-6, 8, 0), R=(0.3, 0.6, -0.55, 0.85),
                 rw=(20, 0, 0), L=(-0.6, -0.3, -0.45, 0.75), feet=tiptoe(0.5))),
        K(0.08, S(lt=(-22, -14, 0), lt_p=(0, -0.75, 0), ut=(-10, -8, 0), head=(10, 8, 0), R=(0.12, 0.0, -0.95, 0.92),
                  rw=(-40, 0, 0), L=(-0.6, 0.3, 0.6, 0.85), feet=lunge("R", 1.5)), ease="in",
          snap=0.25, hitstop=0.12, hit=True, sfx=["scheherazade/gold_word"],
          fx=[FX("burst", anchor="front", dist=5, size=2.4, count=24, dur=0.7, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=5, radius=8, width=1.2, dur=0.5, air=True, color="accent"),
              FX("cone", anchor="front", length=12, angle=50, dur=0.35, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.18, S(lt=(-16, -12, 0), lt_p=(0, -0.7, 0), ut=(-6, -6, 0), head=(8, 6, 0), R=(0.15, -0.05, -0.92, 0.9),
                  rw=(-20, 0, 0), L=(-0.6, 0.25, 0.6, 0.85), feet=lunge("R", 1.45)), hold=0.15),
    ], notes="Writes a gold word in the air in two strokes, then stabs the full stop: it waits for her next finale."),
]

# =========================================================================================== Z: The Jinni in the Jar
# Opening (lock 1.27 s): one haul of the net, the jar hefted and its seal peered at (the rattle is the warning), the
# two-handed hurl at 0.77 s, the bonk 35 studs off at 1.16 s, a finger raised: "not yet".
# Finale (on hit, held up to 6 s): a finger-snap pops the seal and both arms fling up as the jinni bursts out of
# the jar on its wearer, wherever they are (launch 12 studs). Tail: she dusts her palms.
Z = Move(
    tap=Clip([
        # she hauls the fisherman's net in, hand over hand, leaning back on it
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, -0.55, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.25, -0.3, -0.92, 0.88),
                  L=(-0.3, -0.05, -0.6, 0.6), feet=lunge("L", 1.2)),
          fx=[FX("burst", anchor="front", dist=6, size=1.2, count=10, dur=0.6, color="accent", motif="smoke")]),
        K(0.12, S(lt=(18, 0, 0), lt_p=(0, -0.6, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.3, -0.05, -0.6, 0.6),
                  L=(-0.25, -0.3, -0.92, 0.88), feet=lunge("L", 1.2))),
        # the jar hefted onto her right shoulder; she peers at the gold seal and it rattles
        K(0.14, S(lt=(2, -14, 0), lt_p=(0, -0.3, 0), ut=(4, -8, 0), head=(-6, 20, -8), R=(-0.2, 0.9, 0.1, 0.45),
                  L=(0.89, 0.21, -0.41, 0.88), feet=stand(0.55)), ease="inout", hold=0.04,
          sfx=["scheherazade/jar_rattle"],
          fx=[FX("aura", anchor="hand_r", size=1.4, dur=0.6, color="main"),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.6, color="second", motif="smoke")]),
        # wound behind her head in both hands, back arched, trembling
        K(0.12, S(lt=(16, 0, 0), lt_p=(0, -0.25, 0), ut=(16, 0, 0), head=(-10, 0, 0), R=(-0.65, 0.68, 0.35, 0.88),
                  L=(0.65, 0.68, 0.35, 0.88), feet=lunge("L", 1.0)), label="gather", hold=0.05, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.8, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=9, width=0.9, dur=0.4, color="second")]),
        # the two-handed hurl, whipping forward through a long step; the jar bonks home 35 studs off 0.39 s later
        K(0.09, S(lt=(-26, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(-0.25, 0.35, -0.9, 0.92),
                  L=(0.25, 0.35, -0.9, 0.92), feet=lunge("L", 1.6)), snap=0.2, tier="Medium",
          mark="Release", hit=(0.39, 0.48), label="release",
          fx=[FX("projectile", anchor="hands", size=3.4, range=35, speed=90, trail=True, impact=True,
                 color="main", motif="smoke"),
              FX("slash", anchor="root", radius=10, arc=160, tilt=88, spin=1, width=1.2, dur=0.25, color="second"),
              FX("burst", anchor="hands", size=1.4, count=14, dur=0.5, color="main", motif="spark"),
              FX("burst", anchor="front", dist=35, size=2.6, count=20, dur=1.0, color="second", motif="smoke",
                 delay=0.39),
              FX("ring", anchor="front", dist=35, radius=6, width=0.9, dur=0.5, color="main", delay=0.39)],
          sfx=[SFX("scheherazade/jar_rattle", delay=0.39)]),
        # it clamps on, rattling; she raises a finger: not yet (the cliffhanger, held)
        K(0.25, S(lt=(-6, 0, 4), lt_p=(0, -0.35, 0), ut=(-2, 0, 4), head=(2, 0, 6), R=(-0.35, 0.55, -0.75, 0.8),
                  rw=(30, 0, 0), L=(-0.4, -0.85, 0.25, 0.75), feet=stand(0.55)), ease="inout", hold=0.25,
          sfx=[SFX("scheherazade/bookmark", delay=0.14)]),
        Cut("The Seal Pops", window=0.8, on_hit=True, reoffer=6.0,
            strike=strike("circle", knock="up", power=12, radius=8, centre=0),
            notes="Tell the finale (now, or press Z any time in the next 6 s, from anywhere): a finger-snap pops "
                  "the seal and the jinni bursts out of the jar on its wearer, launching them 12 studs up."),
        # the wag: finger swung across, then the snap high to her right: the seal pops
        K(0.12, S(lt=(-6, 0, 4), lt_p=(0, -0.35, 0), ut=(-2, 0, 4), head=(2, 0, -4), R=(-0.12, 0.6, -0.75, 0.8),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.25, 0.75), feet=stand(0.55))),
        K(0.1, S(lt=(6, -10, 0), lt_p=(0, -0.15, 0), ut=(6, -8, 0), head=(-12, 6, 0), R=(0.55, 0.75, -0.3, 0.88),
                 rw=(-40, 0, 0), L=(-0.4, -0.85, 0.25, 0.75), feet=tiptoe(0.55)), snap=0.2,
          sfx=["scheherazade/tell"],
          fx=[FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.4, color="main", motif="spark")]),
        # both arms flung up with the jinni: he bursts out of the jar in a pillar of smoke and they go up 12 studs
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, -0.05, 0), ut=(12, 0, 0), head=(-22, 0, 0), R=(0.4, 0.85, -0.2, 0.92),
                  L=(-0.4, 0.85, -0.2, 0.92), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=tiptoe(0.6)), snap=0.15,
          hit=True, tier="Heavy", payoff=True, mark="VFX_Jinni", sfx=["scheherazade/jinni_boom"],
          fx=[FX("hero", shape="giant", species="avatar", anchor="front", dist=20, size=30, strike=0.15, dur=2.2,
                 color="second", color2="main"),
              FX("pillar", anchor="front", dist=20, radius=8, height=70, dur=0.9, color="second"),
              FX("burst", anchor="front", dist=20, size=4.0, count=34, dur=1.2, color="second", motif="smoke"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-18, 0, 0), R=(0.45, 0.8, -0.25, 0.9),
                 rw=(-20, 0, 0), L=(-0.45, 0.8, -0.25, 0.9), lw=(-20, 0, 0), feet=stand(0.6)), ease="inout",
          hold=0.15),
        Tail("The tale told: she lowers her arms and dusts her palms together."),
        K(0.25, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(-0.5, -0.2, -0.8, 0.62),
                  L=(0.5, -0.25, -0.8, 0.6), feet=stand(0.55)), ease="inout"),
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(-0.35, -0.3, -0.85, 0.6),
                  L=(0.35, -0.15, -0.85, 0.6), feet=stand(0.55)), ease="linear",
          fx=[FX("burst", anchor="hands", size=0.9, count=8, dur=0.6, color="second", motif="smoke")]),
        K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), head=(-4, 0, 0), R=(0.4, -0.85, 0.1, 0.8),
                  L=(-0.4, -0.85, 0.1, 0.8), feet=stand(0.55)), ease="inout", hold=0.2),
    ], notes="Hauls the net, peers at the seal, hurls the jar, raises a finger 'not yet' (opening, 1.27 s); finale: "
             "finger-snap, arms flung up as the jinni bursts out; tail: dusts her palms."),
    strike=strike("point", knock="none", power=6, radius=4, centre=35),
    # hold: the jar is lobbed 50 studs onto the ground as a rattling trap (no damage on landing)
    release_strike=strike("circle", knock="none", power=0, radius=10, centre=50, damage=False),
    hold_fx=[FX("zone", anchor="front", dist=50, radius=10, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main")],
)
Z.release = opening(Z.tap)

# =========================================================================================== X: The Ebony Horse
# Opening (lock 1.28 s): a coiled step, the vault astride, the rising pin's click at 0.28 s, then the fixed 1 s
# flight (low over its neck, high with her arm flung up, hopping down) to the landing. M1s can't touch her in the air.
# Finale (held up to 6 s): the second pin: she rears with both fists up like forehooves, the spectral horse beside
# her, and pounds down twice (20-stud cone, knockback 14). Tail: she strokes its neck as it fades.
X = Move(
    tap=Clip([
        # a coiled step, arms swept back...
        K(0.08, S(lt=(-16, 0, 0), lt_p=(0, -0.55, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.4, -0.6, 0.6, 0.85),
                  L=(-0.4, -0.6, 0.6, 0.85), feet=lunge("L", 1.2)),
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=14, strike=0.2, dur=1.4,
                 color="dark", color2="main")]),
        # ...and the vault: her right leg swings high over the horse's back
        K(0.1, S(lt=(4, 30, 0), lt_p=(0, 1.4, 0), ut=(4, 20, 0), head=(-6, -20, 0), R=(0.5, 0.6, -0.5, 0.88),
                 L=(-0.3, 0.2, -0.85, 0.85), legs=VAULT, air=True), ease="out",
          fx=[FX("trail", anchor="root", dur=0.3, width=2.4, afterimages=3, color="accent")]),
        # astride, the reins in her left hand, her right hand turning the rising pin: CLICK, and the flight starts
        K(0.1, S(lt=(-8, 0, 0), lt_p=(0, 1.2, 0), ut=(-6, 0, 0), head=(10, 0, 0), L=(-0.3, -0.35, -0.88, 0.82),
                 R=(-0.35, -0.25, -0.9, 0.7), rw=(0, 0, -60), legs=RIDE, air=True), ease="inout", label="gather",
          mark=["VFX_Fly", "IFrameStart"], sfx=["scheherazade/pin_click"],
          fx=[FX("burst", anchor="hand_r", size=0.9, count=8, dur=0.5, color="core", motif="spark")]),
        # up and away, low over its neck, both hands on the reins
        K(0.22, S(lt=(-30, 0, 0), lt_p=(0, 2.6, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.2, -0.4, -0.9, 0.85),
                  L=(-0.2, -0.4, -0.9, 0.85), legs=RIDE, air=True), snap=0.1, label="release", hit=(0.0, 0.1),
          tier="Light",
          fx=[FX("trail", anchor="root", dur=0.9, width=3.0, afterimages=5, color="accent"),
              FX("ring", anchor="feet", radius=14, width=1.4, dur=0.6, color="second"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.8, color="accent", motif="spark")]),
        # high in the night sky: her right arm flung up, the ribbon streaming
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, 3.6, 0), ut=(4, 0, 0), head=(-14, 0, 0), R=(0.35, 0.8, 0.4, 0.9),
                 L=(-0.2, -0.4, -0.9, 0.85), legs=RIDE, air=True), ease="inout",
          fx=[FX("trail", anchor="hand_r", dur=0.6, width=2.0, afterimages=0, color="main"),
              FX("burst", anchor="root", size=2.0, count=16, dur=1.0, color="main", motif="star")]),
        # she swings off as it comes down, knees up
        K(0.25, S(lt=(-4, 0, 0), lt_p=(0, 1.5, 0), ut=(0, 0, 0), head=(4, 0, 0), R=(0.55, 0.2, -0.5, 0.8),
                  L=(-0.55, 0.2, -0.5, 0.8), feet=air(0.6, 0.6), air=True), ease="inout"),
        # down into a wide crouch; the horse breaks into blue sparks (the cliffhanger)
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.65, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.6, -0.2, -0.5, 0.8),
                  L=(-0.6, -0.2, -0.5, 0.8), feet=wide(1.05)), ease="in", mark=["Land", "IFrameEnd"],
          sfx=[SFX("scheherazade/bookmark", delay=0.05)],
          fx=[FX("ring", anchor="feet", radius=10, width=1.2, dur=0.5, color="accent"),
              FX("burst", anchor="root", size=2.0, count=16, dur=0.8, color="accent", motif="spark")]),
        Cut("The Second Pin", window=0.8, reoffer=6.0, strike=strike("cone", knock="back", power=14, reach=20, angle=70),
            notes="Tell the finale (now, or press X any time in the next 6 s, from wherever she is): she turns the "
                  "second pin, the spectral horse rears beside her and its hooves strike a 20-stud cone ahead."),
        # the second pin: the spectral horse rears beside her; she rises tall, both fists up like forehooves
        K(0.16, S(lt=(16, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.45, 0.7, -0.5, 0.7),
                  L=(-0.45, 0.7, -0.5, 0.7), feet=tiptoe(0.6)), ease="inout", hold=0.1, tremble=1.0,
          sfx=["scheherazade/pin_click", "scheherazade/tell"],
          fx=[FX("hero", shape="beast", species="horse", anchor="front", dist=3, size=16, strike=0.3, dur=1.6,
                 color="dark", color2="main"),
              FX("charge", anchor="hands", size=2.6, dur=0.3, color="main")]),
        # hooves down: both fists pound (first clap)
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.3, -0.5, -0.8, 0.9),
                 L=(-0.3, -0.5, -0.8, 0.9), feet=wide(1.1)), ease="in", snap=0.2, hitstop=0.1, hit=True,
          sfx=["scheherazade/hooves"],
          fx=[FX("cone", anchor="front", length=20, angle=70, dur=0.45, color="main"),
              FX("ring", anchor="front", dist=4, radius=10, width=1.4, dur=0.5, color="accent"),
              FX("debris", anchor="front", dist=6, count=14, size=1.8, dur=1.0),
              FX("shake", intensity=0.5, dur=0.3)]),
        # up onto her toes, fists high, and down again (second clap: the big kick)
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.4, 0.65, -0.55, 0.75),
                  L=(-0.4, 0.65, -0.55, 0.75), feet=tiptoe(0.6))),
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.3, -0.5, -0.8, 0.9),
                 L=(-0.3, -0.5, -0.8, 0.9), feet=wide(1.1)), ease="in", snap=0.2, tier="Heavy", hit=True,
          sfx=["scheherazade/hooves"],
          fx=[FX("cone", anchor="front", length=20, angle=70, dur=0.45, color="main"),
              FX("ring", anchor="front", dist=10, radius=14, width=1.6, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=10, size=3.0, count=24, dur=0.8, color="main", motif="spark"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -0.85, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.3, -0.55, -0.75, 0.88),
                  L=(-0.3, -0.55, -0.75, 0.88), feet=wide(1.1)), hold=0.1),
        Tail("She rises and strokes the spectral horse's neck beside her as it fades, a hand on her hip."),
        K(0.35, S(lt=(0, 20, 0), lt_p=(0, -0.3, 0), ut=(2, 12, 0), head=(0, -20, 0), R=(0.55, 0.25, -0.75, 0.85),
                  rw=(-30, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=stand(0.6)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=1.2, color="accent", motif="spark")]),
    ], notes="Vaults astride, the rising pin clicks, a 1 s flight, hops down (opening, 1.28 s); finale: the second "
             "pin, rears with fists up and pounds down twice; tail: strokes the horse's neck."),
    strike=TOUCH,
    motion=leap("VFX_Fly", "Land", 40, 20),
    # hold: she rises straight up 30 studs and hovers up to 2 s (then glides up to 50 studs where she aims)
    release_motion=rise("IFrameStart", "Land", 30, 2.0),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=2, loop=True, color="accent"),
             FX("ring", anchor="feet", radius=10, dur=0.4, width=0.9, loop=True, color="main")],
)
X.release = opening(X.tap)

# =========================================================================================== C: Morning Overtook Her
# Opening (lock 1.36 s): the hush, a finger to her lips for 0.8 s (ParryStart-ParryEnd; the lamps dim: the warning),
# then she traces the frozen gold sketch of whatever she caught. Finale (only after a catch, held up to 6 s): she
# blows the pages off her palm and stirs the whirl round the attacker, wherever they are (16 studs). Tail: curtsy.
# If nothing touched her, game code plays the Unheard outcome at ParryEnd instead of the trace (60% cooldown back).
C = Move(
    tap=Clip([
        # the hush: the lamps dim; a finger to her lips, the other palm held out, poised on one leg
        K(0.12, S(lt=(4, 10, 0), lt_p=(0, -0.2, 0), ut=(2, 6, 0), head=(-4, -6, 0), R=(-0.87, 0.38, -0.32, 0.9),
                  L=(-0.2, 0.35, -0.92, 0.88), lw=(50, 0, 0), feet=one_leg("L", 0.7)), snap=0.1,
          mark=["ParryStart@-0.19", "ParryEnd@+0.61"], label="gather", hold=0.62, tremble=0.5,
          sfx=[SFX("scheherazade/hush", delay=-0.19)],
          fx=[FX("darken", intensity=0.6, dur=1.4, delay=-0.19),
              FX("shield", anchor="root", radius=6, dur=0.8, color="main", delay=-0.19),
              FX("ring", anchor="feet", radius=16, width=1.0, dur=0.8, color="accent", delay=-0.19)]),
        # the attack hangs frozen as a gold sketch (the rooster crows): she traces its outline with a fingertip
        K(0.14, S(lt=(-4, -10, 0), lt_p=(0, -0.35, 0), ut=(-2, -6, 0), head=(0, 10, 0), R=(0.3, 0.6, -0.72, 0.88),
                  rw=(-20, 0, 0), L=(-0.6, -0.5, -0.4, 0.7), feet=stand(0.5)), sfx=["scheherazade/rooster"],
          hit=True, tier="Heavy",
          fx=[FX("burst", anchor="front", dist=6, size=1.6, count=14, dur=1.2, color="main", motif="ink")]),
        K(0.12, S(lt=(-4, -16, 0), lt_p=(0, -0.4, 0), ut=(-2, -10, 0), head=(0, 14, 0), R=(0.6, -0.1, -0.75, 0.9),
                  rw=(-20, 0, 0), L=(-0.6, -0.5, -0.4, 0.7), feet=stand(0.5)), ease="linear"),
        K(0.12, S(lt=(-4, 6, 0), lt_p=(0, -0.4, 0), ut=(-2, 4, 0), head=(0, -6, 0), R=(-0.35, -0.2, -0.9, 0.88),
                  rw=(-20, 0, 0), L=(-0.6, -0.5, -0.4, 0.7), feet=stand(0.5)), ease="linear", hold=0.05,
          sfx=[SFX("scheherazade/bookmark", delay=0.02)],
          fx=[FX("burst", anchor="front", dist=6, size=1.4, count=12, dur=1.0, color="main", motif="card")]),
        Cut("The Sketch Bursts", window=0.8, on_hit=True, reoffer=6.0, strike=strike("circle", knock="back", power=10, radius=16),
            notes="Only after the hush caught an attack. Tell it (now, or press C within 6 s): the frozen sketch "
                  "bursts into whirling pages round the attacker, wherever they are (16 studs)."),
        # her palm cupped before her lips...
        K(0.18, S(lt=(10, -20, 0), lt_p=(0, -0.3, 0), ut=(8, -12, 0), head=(-6, 14, 0), R=(-0.8, 0.36, -0.48, 0.87),
                  rw=(40, 0, 0), L=(-0.5, -0.6, 0.4, 0.75), feet=lunge("R", 0.9)), ease="inout", hold=0.08,
          sfx=["scheherazade/tell"]),
        # ...and she blows: the arm sweeps forward and the pages fly at the attacker
        K(0.1, S(lt=(-18, 20, 0), lt_p=(0, -0.55, 0), ut=(-8, 14, 0), head=(6, -10, 0), R=(0.3, 0.15, -0.92, 0.9),
                 rw=(-30, 0, 0), L=(-0.7, -0.2, 0.6, 0.85), feet=lunge("R", 1.3)), snap=0.1, hitstop=0.1, hit=True,
          payoff=True, label="release", sfx=["scheherazade/pages"],
          fx=[FX("cone", anchor="front", length=16, angle=70, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=10, size=3.0, count=30, dur=1.0, color="main", motif="card"),
              FX("burst", anchor="front", dist=10, size=2.0, count=16, dur=0.8, color="accent", motif="ink")]),
        # she stirs the whirl with a fingertip circling over her head (the second hit)
        K(0.15, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.3, 0.85, -0.3, 0.85),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=tiptoe(0.5))),
        K(0.15, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-16, 0, 0), R=(-0.3, 0.85, 0.25, 0.85),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=tiptoe(0.5)), hit=True, hitstop=0.1,
          fx=[FX("burst", anchor="front", dist=10, size=3.4, count=30, dur=1.2, color="main", motif="card"),
              FX("cyclone", anchor="front", dist=10, radius=8, height=12, dur=0.8, color="main"),
              FX("ring", anchor="front", dist=10, radius=8, width=1.0, dur=0.6, air=True, color="accent")]),
        K(0.15, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.35, 0.82, 0.3, 0.85),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=tiptoe(0.5))),
        Tail("A curtsy, both hands lifting her skirts out at the sides, as the last pages flutter down."),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.55, -0.7, -0.15, 0.85),
                 L=(-0.55, -0.7, -0.15, 0.85), feet=CURTSY), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.4, color="main", motif="card")]),
    ], notes="Finger to her lips for the 0.8 s hush, traces the frozen sketch (opening, 1.36 s); finale after a "
             "catch: blows the pages away, stirs the whirl; tail: curtsy."),
    strike=strike("point", knock="none", power=0, damage=False),   # the opening's contact is the 0.8 s freeze
    # hold: Dunyazad's nested tale tells every held finale at once: the bursts hit
    release_strike=strike("circle", knock="back", power=10, radius=16),
    hold_fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=12, dur=0.4, width=0.8, loop=True, color="accent")],
)

# =========================================================================================== V: The Palace Built in a Night
# Opening (lock 1.38 s): kneeling, she rubs the lamp for 0.6 s (the squeak and shimmer are the warning), springs up
# with it held high as the jinni bursts out, and sweeps both arms open as the palace blooms 40 studs off (tier 4,
# 30% slow inside). Finale (held up to 6 s), "New lamps for old!": the merchant's offer (the 0.5 s gold arrow on
# the roof), the lamp-arm flung the way she aims, the palace carried 40 studs and crashed down. Tail: the salaam.
V = Move(
    tap=Clip([
        # kneeling, the lamp in her left palm, she rubs it with her right hand, smoke curling up
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(0.3, -0.35, -0.88, 0.78),
                  lw=(40, 0, 0), R=(-0.45, -0.2, -0.85, 0.8), feet=kneel("R")), ease="inout",
          sfx=["scheherazade/lamp_rub"],
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.6, color="second", motif="smoke")]),
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(0.3, -0.35, -0.88, 0.78),
                  lw=(40, 0, 0), R=(-0.2, -0.3, -0.9, 0.82), feet=kneel("R")), ease="linear"),
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), L=(0.3, -0.35, -0.88, 0.78),
                  lw=(40, 0, 0), R=(-0.5, -0.15, -0.85, 0.8), feet=kneel("R")), label="gather", hold=0.16,
          tremble=1.2,
          fx=[FX("charge", anchor="hands", size=2.8, dur=0.3, color="main"),
              FX("burst", anchor="hands", size=1.6, count=14, dur=0.6, color="second", motif="smoke")]),
        # the jinni bursts out: she springs up and holds the lamp high in both hands
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(-0.25, 0.85, -0.4, 0.92),
                  L=(0.25, 0.85, -0.4, 0.92), feet=tiptoe(0.55)), snap=0.2, mark="VFX_Erupt", label="release",
          fx=[FX("pillar", anchor="feet", radius=4, height=60, dur=0.9, color="second"),
              FX("burst", anchor="hands", size=3.0, count=26, dur=1.0, color="second", motif="smoke"),
              FX("hero", shape="tower", anchor="front", dist=40, size=40, strike=0.25, dur=4.0, color="main",
                 color2="second")]),
        # the palace blooms out of the sand 40 studs off: both arms sweep open, she arches back
        K(0.14, S(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.85, 0.2, -0.4, 0.92),
                  L=(-0.85, 0.2, -0.4, 0.92), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(0.9)), snap=0.2,
          hitstop=0.12, hit=True,
          fx=[FX("ring", anchor="front", dist=40, radius=26, width=2.4, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=40, size=6.0, count=40, dur=1.2, color="main", motif="dust"),
              FX("zone", anchor="front", dist=40, radius=26, dur=3.0, color="main"),
              FX("shake", intensity=0.5, dur=0.35)]),
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.8, 0.05, -0.45, 0.88),
                 L=(-0.8, 0.05, -0.45, 0.88), rw=(20, 0, 0), lw=(20, 0, 0), feet=wide(0.9)), ease="inout",
          hold=0.15, sfx=[SFX("scheherazade/bookmark", delay=0.1)]),
        Cut("New Lamps for Old!", window=0.8, reoffer=6.0,
            strike=strike("circle", knock="down", power=8, radius=26, centre=40, at="VFX_Lift"),
            notes="Tell the finale (now, or press V within 6 s, from wherever she is): 'New lamps for old!' - a gold "
                  "arrow shows on the roof 0.5 s, then the jinni carries the palace and everyone inside 40 studs "
                  "the way she aims and crashes it down (0.8 s knockdown)."),
        # "New lamps for old!": the lamp held out like a merchant, her other hand on her heart (the 0.5 s arrow)
        K(0.22, S(lt=(-6, -16, 0), lt_p=(0, -0.3, 0), ut=(-4, -10, 0), head=(0, 10, 0), R=(0.45, -0.05, -0.88, 0.88),
                  rw=(40, 0, 0), L=(0.87, 0.11, -0.47, 0.71), feet=lunge("R", 0.8)), ease="inout", hold=0.28,
          sfx=["scheherazade/tell", "scheherazade/palace_lift"],
          fx=[FX("aura", anchor="hand_r", size=1.4, dur=0.8, color="main")]),
        # the lamp-arm flung up and across the way she aims: the jinni cups the palace and lifts it
        K(0.14, S(lt=(6, 24, 0), lt_p=(0, -0.2, 0), ut=(8, 16, 0), head=(-12, -14, 0), R=(-0.3, 0.85, -0.42, 0.92),
                  rw=(-30, 0, 0), L=(0.6, -0.4, -0.5, 0.7), feet=lunge("R", 1.0)), snap=0.15, mark="VFX_Lift",
          sfx=["scheherazade/jinni_boom"],
          fx=[FX("hero", shape="giant", species="avatar", anchor="front", dist=40, size=60, strike=0.6, dur=2.0,
                 color="second", color2="main"),
              FX("lift", anchor="front", dist=40, radius=26, count=30, dur=0.8, color="main")]),
        # she guides it across the sky, the arm sweeping over to her left
        K(0.36, S(lt=(4, -10, 0), lt_p=(0, -0.25, 0), ut=(6, -8, 0), head=(-14, 10, 0), R=(0.55, 0.75, -0.35, 0.9),
                  rw=(-30, 0, 0), L=(0.5, -0.45, -0.5, 0.7), feet=lunge("R", 1.0)), ease="inout"),
        # and brings the hand down: the palace is set down with a crash
        K(0.12, S(lt=(-22, -14, 0), lt_p=(0, -0.7, 0), ut=(-10, -10, 0), head=(10, 10, 0), R=(0.45, -0.45, -0.75, 0.9),
                  rw=(-30, 0, 0), L=(-0.3, -0.6, 0.5, 0.75), feet=lunge("R", 1.4)), ease="in", snap=0.15,
          tier="Heavy", hit=True, payoff=True, mark="Impact", sfx=["scheherazade/palace_crash"],
          fx=[FX("ring", anchor="front", dist=40, radius=28, width=3.0, dur=0.8, color="main"),
              FX("debris", anchor="front", dist=40, count=24, size=2.4, dur=1.4),
              FX("burst", anchor="front", dist=40, size=6.0, count=40, dur=1.2, color="main", motif="dust"),
              FX("shake", intensity=0.7, dur=0.4)]),
        K(0.16, S(lt=(-18, -12, 0), lt_p=(0, -0.65, 0), ut=(-8, -8, 0), head=(8, 8, 0), R=(0.45, -0.5, -0.7, 0.88),
                  rw=(-20, 0, 0), L=(-0.3, -0.6, 0.5, 0.75), feet=lunge("R", 1.35)), hold=0.1),
        Tail("The salaam: her right hand touches her brow, then sweeps down and out as she bows deep."),
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(2, 0, 0), head=(-4, 0, 0), R=(-0.73, 0.58, -0.35, 0.89),
                  L=(-0.4, -0.85, 0.2, 0.75), feet=stand(0.5)), ease="inout", hold=0.1),
        K(0.4, S(lt=(-40, 0, 0), lt_p=(0, -0.55, 0), ut=(-14, 0, 0), head=(6, 0, 0), R=(0.6, -0.7, -0.3, 0.9),
                 L=(-0.6, 0.1, 0.75, 0.85), feet=lunge("R", 1.0)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=1.6, color="main", motif="dust")]),
    ], notes="Rubs the lamp 0.6 s, holds it high as the jinni bursts out, sweeps open as the palace blooms (opening, "
             "1.38 s); finale 'New lamps for old!': the offer, the fling, the carry, the crash; tail: salaam."),
    strike=strike("circle", knock="none", power=8, radius=26, centre=40),
    # hold: the palace rises around herself as a shelter (walls block projectiles), no damage
    release_strike=strike("circle", knock="none", power=0, radius=26, damage=False),
    hold_fx=[FX("zone", anchor="feet", radius=26, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="second")],
)
V.release = opening(V.tap)

# =========================================================================================== F: Dawn After the Last Night
# Opening, under super armour: palms pressed like a closed book, she opens it vast (night falls over 70 studs in
# 1.2 s), reads, lights three sky lamps. Then she is free for the 10 s night. Finale (F again, or at 10 s): the lamps
# flare as she sinks hugging the book (0.5 s warning), then springs into the dawn wave (Ultimate). Tail: curtsy.
F = Move(
    tap=Clip([
        # palms pressed together before her like a closed book, eyes down
        K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(-0.85, 0.05, -0.5, 0.86),
                 L=(0.85, 0.05, -0.5, 0.86), feet=stand(0.5)), ease="inout", hold=0.2,
          mark="SuperArmorStart@-0.3", sfx=[SFX("scheherazade/book_open", delay=-0.3)],
          fx=[FX("darken", intensity=0.75, dur=10.0),
              FX("charge", anchor="hands", size=2.6, dur=0.5, color="main")]),
        # she opens it vast: arms swing open like covers, up onto her toes; night falls over 70 studs (1.2 s)
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.8, 0.15, -0.55, 0.92),
                  L=(-0.8, 0.15, -0.55, 0.92), rw=(30, 0, 0), lw=(30, 0, 0), feet=tiptoe(0.55)), snap=0.15,
          hold=0.38, hit=(0.0, 0.1), tier="Light",
          fx=[FX("field", anchor="feet", radius=70, dur=10.0, color="accent"),
              FX("ring", anchor="feet", radius=70, width=3.0, dur=1.0, color="accent"),
              FX("burst", anchor="hands", size=2.4, count=24, dur=1.0, color="main", motif="ink")]),
        # she reads: the book along her left forearm, a fingertip running along the lines
        K(0.3, S(lt=(-6, 10, 0), lt_p=(0, -0.3, 0), ut=(-8, 6, 0), head=(18, -6, 0), L=(0.3, -0.2, -0.9, 0.75),
                 lw=(40, 0, 0), R=(-0.35, -0.2, -0.9, 0.75), feet=stand(0.55)), ease="inout", hold=0.2,
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=1.0, color="main", motif="ink")]),
        # a fingertip lights the sky lamps one by one: high left, high right, overhead
        K(0.14, S(lt=(4, 24, 0), lt_p=(0, -0.25, 0), ut=(6, 14, 0), head=(-24, 16, 0), L=(-0.5, 0.75, -0.4, 0.92),
                  R=(-0.4, -0.6, -0.5, 0.7), feet=stand(0.55)), snap=0.15, hold=0.1, sfx=["scheherazade/sky_lamp"],
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=16, dur=1.6, color="main", motif="star")]),
        K(0.14, S(lt=(4, -24, 0), lt_p=(0, -0.25, 0), ut=(6, -14, 0), head=(-24, -16, 0), R=(0.5, 0.75, -0.4, 0.92),
                  L=(0.4, -0.6, -0.5, 0.7), feet=stand(0.55)), snap=0.15, hold=0.1, sfx=["scheherazade/sky_lamp"],
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=16, dur=1.6, color="main", motif="star")]),
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-28, 0, 0), R=(0.15, 0.88, -0.42, 0.92),
                  L=(-0.4, -0.6, -0.5, 0.7), feet=tiptoe(0.55)), snap=0.15, hold=0.15, sfx=["scheherazade/sky_lamp"],
          mark="SuperArmorEnd@+0.14",
          fx=[FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.0, color="main")]),
        Cut("Dawn", window=0.8, reoffer=7.0, strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=70),
            notes="Press F again during the 10 s night (or it breaks by itself at 10 s): the lamps flare, she sinks "
                  "hugging the book, and dawn rolls out from her telling every held finale at once, nested."),
        # the lamps flare: night at its deepest, she sinks low hugging the book, trembling (0.5 s warning)
        K(0.25, S(lt=(-30, 0, 0), lt_p=(0, -1.05, 0), ut=(-16, 0, 0), head=(-14, 0, 0), R=(-0.85, -0.1, -0.45, 0.82),
                  L=(0.85, -0.1, -0.45, 0.82), feet=squat(0.9)), ease="in", hold=0.3, tremble=1.6,
          mark="SuperArmorStart@-0.25", sfx=[SFX("scheherazade/sky_lamp", delay=-0.25)],
          fx=[FX("charge", anchor="root", size=4.0, dur=0.55, color="main"),
              FX("hero", shape="orb", species="sun", anchor="feet", dist=0, size=60, strike=0.55, dur=4.0,
                 color="main", color2="second")]),
        # DAWN: she springs up, arms sweeping into a V, and the gold wave rolls out
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.8, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.55, 0.75, -0.3, 0.92),
                  L=(-0.55, 0.75, -0.3, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=air(0.4, 0.3), air=True),
          snap=0.25, tier="Ultimate", hit=True, mark=["Impact", "VFX_Ultimate"], sfx=["scheherazade/dawn"],
          fx=[FX("ring", anchor="feet", radius=70, width=5.0, dur=1.0, color="main"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.4, color="main", motif="star"),
              FX("flash", intensity=0.6, dur=0.3, color="main"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # she floats in the dawn light as the wave rolls on: doves, then fireworks
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, 1.8, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.75, 0.5, -0.3, 0.92),
                 L=(-0.75, 0.5, -0.3, 0.92), feet=air(0.5, 0.2), air=True), ease="out",
          fx=[FX("ring", anchor="feet", radius=50, width=3.0, dur=0.9, color="main"),
              FX("burst", anchor="root", size=5.0, count=36, dur=1.4, color="core", motif="feather")]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, 2.0, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.85, 0.25, -0.35, 0.92),
                 L=(-0.85, 0.25, -0.35, 0.92), feet=air(0.5, 0.2), air=True), ease="inout", hold=0.25,
          fx=[FX("ring", anchor="feet", radius=70, width=3.0, dur=0.9, color="second"),
              FX("burst", anchor="root", size=5.0, count=40, dur=1.6, color="main", motif="spark")]),
        # down
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.7, -0.5, -0.3, 0.85),
                 L=(-0.7, -0.5, -0.3, 0.85), feet=stand(0.55)), ease="in", mark=["Land", "SuperArmorEnd"],
          fx=[FX("ring", anchor="feet", radius=14, width=1.2, dur=0.6, color="main")]),
        Tail("The queen's curtsy, arms sweeping low out to the sides, as the fireworks fall."),
        K(0.45, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-14, 0, 0), head=(10, 0, 0), R=(0.75, -0.55, 0.1, 0.9),
                  L=(-0.75, -0.55, 0.1, 0.9), feet=CURTSY), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=2.0, color="main", motif="star")]),
    ], notes="Opens the vast book (1.2 s nightfall), reads, lights three sky lamps (opening, armoured); finale 'Dawn': "
             "sinks hugging the book, springs into the dawn wave, floats; tail: curtsy."),
    strike=TOUCH,
)

# =========================================================================================== Awakening: the Queen
AWAKEN = Clip([
    # she sinks down onto her cushions
    K(0.25, S(lt=(-10, 0, 0), lt_p=(0, -1.4, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.5, -0.6, -0.4, 0.8),
              L=(-0.5, -0.6, -0.4, 0.8), feet=squat(0.9)), ease="inout"),
    K(0.2, S(lt=(4, 0, 0), lt_p=(0, -2.6, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.5, -0.6, -0.4, 0.8),
             L=(-0.5, -0.6, -0.4, 0.8), legs=SIT_KNEES), ease="inout"),
    # lounging on her cushions, legs stretched out, telling the last tale: one hand gesturing, the other on her knee
    K(0.3, S(lt=(12, 0, 0), lt_p=(0, -2.6, 0), ut=(-8, 8, 0), head=(-4, -8, 0), R=(-0.4, 0.35, -0.85, 0.75),
             rw=(30, 0, 0), L=(-0.3, -0.75, -0.5, 0.8), legs=LOUNGE), ease="inout", hold=0.4,
      fx=[FX("darken", intensity=0.55, dur=8.5),
          FX("burst", anchor="hand_r", size=1.2, count=10, dur=1.0, color="main", motif="ink")]),
    # ...the other hand takes up the tale
    K(0.4, S(lt=(12, 0, 0), lt_p=(0, -2.6, 0), ut=(-8, -8, 0), head=(-4, 8, 0), L=(0.4, 0.35, -0.85, 0.75),
             lw=(30, 0, 0), R=(0.3, -0.75, -0.5, 0.8), legs=LOUNGE), ease="inout", hold=0.35,
      fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=1.0, color="main", motif="card")]),
    # the end: palms pressed together at her chest, head bowed
    K(0.4, S(lt=(8, 0, 0), lt_p=(0, -2.6, 0), ut=(-14, 0, 0), head=(14, 0, 0), R=(-0.85, 0.05, -0.5, 0.86),
             L=(0.85, 0.05, -0.5, 0.86), legs=LOUNGE), ease="inout", hold=0.4, mark="VFX_Windup",
      sfx=["scheherazade/bookmark"],
      fx=[FX("charge", anchor="hands", size=3.0, dur=0.8, color="main")]),
    # she rises off the cushions, legs folding up beneath her, turning slowly, the lamps circling her
    K(0.7, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.75, 0.05, -0.6, 0.85),
             L=(-0.75, 0.05, -0.6, 0.85), legs=CROSS_LEGGED, air=True), spin=360, ease="inout",
      sfx=[SFX("scheherazade/sky_lamp", delay=d) for d in (-0.5, -0.3, -0.1)],
      fx=[FX("ring", anchor="root", radius=8, width=1.0, dur=1.4, air=True, color="main"),
          FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="main", motif="star"),
          FX("cyclone", anchor="root", radius=10, height=12, dur=1.0, color="accent")]),
    # crowned in the air: both hands lifted to the crown on her head
    K(0.3, S(lt=(8, 0, 0), lt_p=(0, 3.0, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.45, 0.72, -0.5, 0.86),
             L=(0.45, 0.72, -0.5, 0.86), feet=air(0.4, 0.3), air=True), snap=0.15, hitstop=0.08,
      mark=["ModelSwap", "VFX_Awaken"], sfx=["scheherazade/tell"],
      fx=[FX("hero", shape="orb", species="moon", anchor="feet", dist=0, size=40, strike=0.1, dur=4.5,
             color="main", color2="second"),
          FX("ring", anchor="feet", radius=40, width=3.0, dur=1.0, color="main"),
          FX("flash", intensity=0.45, dur=0.2, color="second"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # the floating throne: she sits on the air, an arm on an unseen armrest, the other hand raised, holding court
    K(0.4, S(lt=(-4, 0, 0), lt_p=(0, 2.2, 0), ut=(4, 10, 0), head=(-6, -10, 0), R=(0.7, -0.45, -0.2, 0.6),
             L=(-0.3, 0.4, -0.85, 0.8), lw=(30, 0, 0), legs=SEATED, air=True), ease="inout", hold=0.8,
      fx=[FX("burst", anchor="root", size=2.4, count=18, dur=1.6, color="second", motif="star"),
          FX("ring", anchor="head", radius=6, width=0.9, dur=1.4, air=True, color="second")]),
    # she steps down from the throne
    K(0.35, S(lt=(-6, 0, 0), lt_p=(0, 0.6, 0), ut=(-4, 0, 0), head=(6, 0, 0), R=(0.6, -0.5, -0.4, 0.8),
              L=(-0.6, -0.5, -0.4, 0.8), feet=air(0.4, 0.4), air=True), ease="inout"),
    K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.6, -0.55, -0.4, 0.8),
             L=(-0.6, -0.55, -0.4, 0.8), feet=stand(0.55)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=16, width=1.4, dur=0.6, color="main")]),
    # ready: the ribbon hand raised behind her, the other hand forward palm up, weight on the back foot
    K(0.35, S(lt=(4, -20, 0), lt_p=(0, -0.45, 0), ut=(4, -12, 0), head=(0, 16, 0), R=(0.5, 0.7, 0.45, 0.85),
              rw=(30, 0, 0), L=(-0.2, 0.0, -0.95, 0.85), lw=(40, 0, 0), feet=lunge("L", 1.0)), ease="inout",
      hold=0.5,
      fx=[FX("trail", anchor="hand_r", dur=0.8, width=1.6, afterimages=0, color="accent")]),
], notes="Tells the last tale lounging on cushions, closes it, rises turning with the lamps, is crowned, holds court, steps down.")


# =========================================================================================== v5 extras
# Passive "The King Had to Know the Ending": an enemy M1 passes through her as lamp smoke (upper body, over anything).
SMOKE_SLIP = Extra("SmokeSlip", Clip([
    K(0.07, S(ut=(4, 24, -10), head=(0, -14, 6), R=(0.85, 0.3, 0.2, 0.8), rw=(30, 0, 0), L=(-0.3, 0.45, -0.85, 0.8),
              lw=(50, 0, 0), feet=stand(0.55)), snap=0.15, sfx=["scheherazade/smoke_slip"],
      fx=[FX("burst", anchor="root", size=2.2, count=22, dur=0.7, color="second", motif="smoke"),
          FX("ring", anchor="root", radius=6, width=0.8, dur=0.4, air=True, color="accent")]),
    # a hand waves the smoke back together where the blow went through
    K(0.22, S(ut=(2, -10, 4), head=(0, 6, -2), R=(0.6, -0.3, -0.4, 0.75), L=(-0.85, 0.2, -0.2, 0.8), lw=(30, 0, 0),
              feet=stand(0.55)), ease="inout",
      fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.5, color="second", motif="smoke")]),
    K(0.2, S(ut=(0, 0, 0), R=(0.3, -0.9, 0.1, 0.8), L=(-0.3, -0.9, 0.1, 0.8), feet=stand(0.55)), ease="inout"),
], mask="upper", notes="Passive: an enemy M1 passes through her as lamp smoke; her torso ripples aside and a hand "
                       "waves the smoke back together (upper body)."), role="passive")

# To Be Continued, on the body: a finale banked (Bookmark), then the lamp carried high while she holds any
# (Cliffhanger loop). The gold bookmarks circle the lamp in her raised left hand, one per held finale.
LAMP_HIGH = S(ut=(4, -6, 0), head=(-6, 8, 0), L=(-0.35, 0.55, -0.7, 0.72), lw=(40, 0, 0), R=(0.3, -0.85, 0.15, 0.8),
              feet=stand(0.55))
BOOKMARK = Extra("Bookmark", Clip([
    K(0.16, S(ut=(6, -10, 0), head=(-10, 10, 0), L=(-0.3, 0.6, -0.7, 0.75), lw=(40, 0, 0),
              R=(-0.3, 0.35, -0.85, 0.75), rw=(-30, 0, 0), feet=stand(0.55)), ease="inout",
      sfx=["scheherazade/bookmark"],
      fx=[FX("ring", anchor="hand_l", radius=2.5, width=0.4, dur=0.8, air=True, color="main"),
          FX("burst", anchor="hand_l", size=0.9, count=10, dur=0.6, color="main", motif="card")]),
    K(0.24, LAMP_HIGH, ease="inout", hold=0.1),
], mask="upper", end_rest=False, notes="A finale banked: she lifts the lamp in her left hand and tucks a gold "
                                         "bookmark into its orbit with the right (upper body)."), role="overlay")
CLIFFHANGER = Extra("Cliffhanger", Clip([
    K(0, LAMP_HIGH),
    K(0.8, tweak(LAMP_HIGH, ut=(6, -12, 0), head=(-10, 14, 0), L=(-0.4, 0.6, -0.65, 0.72)), ease="inout"),
    K(0.8, LAMP_HIGH, ease="inout"),
], loop=True, mask="upper", notes="Holding finales (upper body loop): the lamp carried high in her left hand, "
                                    "turning slowly, the gold bookmarks circling it."), role="overlay")

# C outcome: the hush caught nothing. The lamps come back up, she lowers the finger and shrugs: another night.
UNHEARD = Extra("Unheard", Clip([
    K(0.1, S(lt=(4, 10, 0), lt_p=(0, -0.25, 0), ut=(2, 6, 0), head=(-4, -6, 0), R=(-0.87, 0.38, -0.32, 0.88),
             L=(-0.2, 0.3, -0.9, 0.85), lw=(50, 0, 0), feet=stand(0.5))),
    K(0.28, S(lt=(-2, -8, 6), lt_p=(0, -0.35, 0), ut=(2, -6, 8), head=(0, 8, 14), R=(0.55, -0.15, -0.6, 0.7),
              rw=(50, 0, 0), L=(-0.55, -0.15, -0.6, 0.7), lw=(50, 0, 0), feet=stand(0.6)), ease="inout",
      hold=0.25, sfx=["scheherazade/unheard"],
      fx=[FX("burst", anchor="hands", size=0.9, count=8, dur=0.6, color="second", motif="smoke")]),
    K(0.3, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), head=(-4, 0, 0), R=(0.35, -0.85, 0.1, 0.8),
             L=(-0.35, -0.85, 0.1, 0.8), feet=stand(0.55)), ease="inout"),
], notes="C outcome: the hush catches nothing; the lamps come back up, she lowers her finger and shrugs, palms up "
         "(60% of the cooldown returns)."), role="outcome", key="C")

KIT = Kit("Scheherazade", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SMOKE_SLIP, BOOKMARK, CLIFFHANGER, UNHEARD],
          notes="The storyteller: every move an opening and a finale held as a Cliffhanger (v5 stages).")
