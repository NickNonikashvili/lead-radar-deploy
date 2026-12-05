"""Scheherazade (Fable, bare hands and a ribbon of ink-black night): the storyteller who never finishes a tale.

She moves like a teller holding a hall: big theatrical gestures, a queen's posture, and every move a tale she
leaves on a cliffhanger. Every clip is its own story from the Thousand and One Nights:
  M1   ribbon lashes: a left underarm lash on a forward step, an overhead lasso cracked down to the right, a low
       sweep from one knee along the floor, and the finisher: she writes a gold word in the air and stabs the full stop.
  Z    The Jinni in the Fisherman's Jar: she hauls the fisherman's net hand over hand, hefts the jar onto her shoulder
       and peers at the seal, winds it behind her head and hurls it two-handed, then wags a finger: not yet.
  X    The Ebony Horse: a vault astride the ebony horse, she turns the rising pin, leans low over its neck and flies,
       flings an arm up high in the sky, then leans back as the spectral horse rears and pounds down twice.
  C    Morning Overtook Her: a finger to her lips and a palm held out (the hush), she traces the frozen attack's
       outline, blows the pages off her palm at the attacker, stirs the whirl over her head, and curtsies.
  V    The Palace Built in a Night: kneeling, she rubs the lamp; springs up holding it high as the jinni bursts out,
       sweeps both arms open as the palace blooms 40 studs off, offers "new lamps for old", and bows a deep salaam.
  F    Dawn After the Thousand and First Night: palms pressed like a closed book, she opens it vast (night falls on 70
       studs), reads, lights three sky lamps with a fingertip, sinks hugging the book, then springs up into the dawn
       wave with arms in a V, floats in the gold light, and sinks into the queen's curtsy.
  Awaken  Queen of a Thousand and One Nights: lounging on her cushions telling the last tale with both hands, she closes
       it, rises off the cushions in a slow turn with the lamps circling, is crowned in the air, holds court on a
       floating throne, steps down, and takes her ready stance.
"""
from powers_v4_lib import *  # noqa: F401,F403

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
        K(0.14, S(lt=(-10, 30, 0), lt_p=(0, -0.6, 0), ut=(-4, 20, 0), head=(6, -20, 0), R=(-0.8, -0.3, -0.4, 0.85),
                  L=(-0.6, 0.5, 0.4, 0.85), feet=lunge("R", 1.0))),
        K(0.09, S(lt=(-22, -34, 0), lt_p=(0, -1.0, 0), ut=(-10, -24, 0), head=(14, 24, 0), R=(0.85, -0.45, -0.25, 0.93),
                  rw=(-40, 0, 0), L=(-0.7, 0.55, 0.2, 0.88), feet=kneel("L")), ease="out",
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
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
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=5, size=2.4, count=24, dur=0.7, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=5, radius=8, width=1.2, dur=0.5, air=True, color="accent"),
              FX("cone", anchor="front", length=12, angle=50, dur=0.35, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.18, S(lt=(-16, -12, 0), lt_p=(0, -0.7, 0), ut=(-6, -6, 0), head=(8, 6, 0), R=(0.15, -0.05, -0.92, 0.9),
                  rw=(-20, 0, 0), L=(-0.6, 0.25, 0.6, 0.85), feet=lunge("R", 1.45)), hold=0.15),
    ], notes="Writes a gold word in the air in two strokes, then stabs the full stop: it waits for her next finale."),
]

# =========================================================================================== Z: The Jinni in the Jar
Z = Move(
    tap=Clip([
        # she hauls the fisherman's net in, hand over hand, leaning back on it
        K(0.25, S(lt=(14, 0, 0), lt_p=(0, -0.6, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.25, -0.3, -0.92, 0.88),
                  L=(-0.3, -0.05, -0.6, 0.6), feet=lunge("L", 1.2)),
          fx=[FX("burst", anchor="front", dist=6, size=1.2, count=10, dur=0.6, color="accent", motif="smoke")]),
        K(0.25, S(lt=(18, 0, 0), lt_p=(0, -0.65, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.3, -0.05, -0.6, 0.6),
                  L=(-0.25, -0.3, -0.92, 0.88), feet=lunge("L", 1.2)), hold=0.05),
        # the jar hefted onto her right shoulder; she peers at the gold seal
        K(0.3, S(lt=(2, -14, 0), lt_p=(0, -0.3, 0), ut=(4, -8, 0), head=(-6, 20, -8), R=(-0.2, 0.9, 0.1, 0.45),
                 L=(0.89, 0.21, -0.41, 0.88), feet=stand(0.55)), ease="inout", hold=0.3,
          fx=[FX("aura", anchor="hand_r", size=1.4, dur=1.0, color="main"),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.8, color="second", motif="smoke")]),
        # wound behind her head in both hands, back arched, trembling
        K(0.28, S(lt=(16, 0, 0), lt_p=(0, -0.25, 0), ut=(16, 0, 0), head=(-10, 0, 0), R=(-0.65, 0.68, 0.35, 0.88),
                  L=(0.65, 0.68, 0.35, 0.88), feet=lunge("L", 1.0)), label="gather", hold=0.3, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.8, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=9, width=0.9, dur=0.5, color="second")]),
        # the two-handed hurl, whipping forward through a long step
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.7, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(-0.25, 0.35, -0.9, 0.92),
                  L=(0.25, 0.35, -0.9, 0.92), feet=lunge("L", 1.6)), snap=0.2, hitstop=0.06,
          mark="Release", hit=(0.0, 0.3), label="release",
          fx=[FX("projectile", anchor="hands", size=3.4, range=35, speed=80, trail=True, impact=True,
                 color="main", motif="smoke"),
              FX("slash", anchor="root", radius=10, arc=160, tilt=88, spin=1, width=1.2, dur=0.25, color="second"),
              FX("burst", anchor="hands", size=1.4, count=14, dur=0.5, color="main", motif="spark")]),
        # it bonks home 35 studs off and clamps on, rattling; she wags a finger: not yet
        K(0.25, S(lt=(-6, 0, 4), lt_p=(0, -0.35, 0), ut=(-2, 0, 4), head=(2, 0, 6), R=(-0.35, 0.55, -0.75, 0.8),
                  rw=(30, 0, 0), L=(-0.4, -0.85, 0.25, 0.75), feet=stand(0.55)), ease="inout", hold=0.15,
          fx=[FX("burst", anchor="front", dist=35, size=2.6, count=20, dur=1.0, color="second", motif="smoke"),
              FX("ring", anchor="front", dist=35, radius=6, width=0.9, dur=0.5, color="main")]),
        K(0.14, S(lt=(-6, 0, 4), lt_p=(0, -0.35, 0), ut=(-2, 0, 4), head=(2, 0, -4), R=(-0.12, 0.6, -0.75, 0.8),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.25, 0.75), feet=stand(0.55))),
        K(0.14, S(lt=(-6, 0, 4), lt_p=(0, -0.35, 0), ut=(-2, 0, 4), head=(2, 0, 8), R=(-0.4, 0.55, -0.72, 0.8),
                  rw=(30, 0, 0), L=(-0.4, -0.85, 0.25, 0.75), feet=stand(0.55)), hold=0.45,
          fx=[FX("burst", anchor="hand_r", size=0.8, count=8, dur=0.8, color="main", motif="spark")]),
    ], notes="Hauls in the net, peers at the jar's seal, winds it behind her head, hurls it two-handed, wags 'not yet'."),
    strike=strike("point", knock="up", power=12, at="Release", radius=8, centre=35),
    hold_fx=[FX("zone", anchor="front", dist=50, radius=10, dur=0.4, loop=True, color="second"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: The Ebony Horse
X = Move(
    tap=Clip([
        # a coiled step, arms swept back...
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.4, -0.6, 0.6, 0.85),
                 L=(-0.4, -0.6, 0.6, 0.85), feet=lunge("L", 1.2)),
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=0, size=14, strike=3.2, dur=4.4,
                 color="dark", color2="main")]),
        # ...and the vault: her right leg swings high over the horse's back
        K(0.18, S(lt=(4, 30, 0), lt_p=(0, 1.4, 0), ut=(4, 20, 0), head=(-6, -20, 0), R=(0.5, 0.6, -0.5, 0.88),
                  L=(-0.3, 0.2, -0.85, 0.85), legs=VAULT, air=True), ease="out",
          fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=3, color="accent")]),
        # astride, the reins in her left hand, her right hand turning the rising pin at its neck
        K(0.22, S(lt=(-6, 0, 0), lt_p=(0, 1.2, 0), ut=(-4, 0, 0), head=(8, 0, 0), L=(-0.3, -0.35, -0.88, 0.82),
                  R=(-0.35, -0.25, -0.9, 0.7), rw=(0, 0, 60), legs=RIDE, air=True), ease="inout"),
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, 1.1, 0), ut=(-6, 0, 0), head=(10, 0, 0), L=(-0.3, -0.35, -0.88, 0.82),
                 R=(-0.35, -0.25, -0.9, 0.7), rw=(0, 0, -60), legs=RIDE, air=True), label="gather", hold=0.3,
          tremble=1.2,
          fx=[FX("charge", anchor="hand_r", size=2.4, dur=0.6, color="main"),
              FX("burst", anchor="hand_r", size=0.9, count=8, dur=0.5, color="core", motif="spark")]),
        # click: up and away, low over its neck, both hands on the reins
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, 2.6, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(0.2, -0.4, -0.9, 0.85),
                 L=(-0.2, -0.4, -0.9, 0.85), legs=RIDE, air=True), snap=0.15, mark=["VFX_Fly", "IFrameStart"],
          label="release",
          fx=[FX("trail", anchor="root", dur=1.0, width=3.0, afterimages=5, color="accent"),
              FX("ring", anchor="feet", radius=14, width=1.4, dur=0.6, color="second"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.8, color="accent", motif="spark")]),
        # high in the night sky: her right arm flung up, the ribbon streaming
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, 3.6, 0), ut=(4, 0, 0), head=(-14, 0, 0), R=(0.35, 0.8, 0.4, 0.9),
                 L=(-0.2, -0.4, -0.9, 0.85), legs=RIDE, air=True), ease="inout", hold=0.1,
          fx=[FX("trail", anchor="hand_r", dur=0.8, width=2.0, afterimages=0, color="main"),
              FX("burst", anchor="root", size=2.0, count=16, dur=1.0, color="main", motif="star")]),
        # the second pin: the spectral horse rears, she leans back with both fists up like forehooves
        K(0.25, S(lt=(18, 0, 0), lt_p=(0, 1.6, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.45, 0.7, -0.5, 0.7),
                  L=(-0.45, 0.7, -0.5, 0.7), legs=RIDE, air=True), ease="inout", hold=0.15, tremble=1.0,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.5, color="main")]),
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, 0.6, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.45, 0.65, -0.55, 0.72),
                  L=(-0.45, 0.65, -0.55, 0.72), feet=air(0.6, 0.4), air=True)),
        # hooves down: both fists pound as she lands (first clap)
        K(0.1, S(lt=(-30, 0, 0), lt_p=(0, -0.9, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.3, -0.5, -0.8, 0.9),
                 L=(-0.3, -0.5, -0.8, 0.9), feet=wide(1.1)), ease="in", snap=0.2, hitstop=0.1, hit=True,
          mark=["Land", "IFrameEnd"],
          fx=[FX("cone", anchor="front", length=20, angle=70, dur=0.45, color="main"),
              FX("ring", anchor="front", dist=4, radius=10, width=1.4, dur=0.5, color="accent"),
              FX("debris", anchor="front", dist=6, count=14, size=1.8, dur=1.0),
              FX("shake", intensity=0.5, dur=0.3)]),
        # up onto her toes, fists high, and down again (second clap)
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.4, 0.65, -0.55, 0.75),
                  L=(-0.4, 0.65, -0.55, 0.75), feet=tiptoe(0.6))),
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.3, -0.5, -0.8, 0.9),
                 L=(-0.3, -0.5, -0.8, 0.9), feet=wide(1.1)), ease="in", snap=0.2, hitstop=0.12, hit=True,
          fx=[FX("cone", anchor="front", length=20, angle=70, dur=0.45, color="main"),
              FX("ring", anchor="front", dist=10, radius=14, width=1.6, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=10, size=3.0, count=24, dur=0.8, color="main", motif="spark"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # she rises and strokes the horse's neck beside her, a hand on her hip
        K(0.35, S(lt=(0, 20, 0), lt_p=(0, -0.3, 0), ut=(2, 12, 0), head=(0, -20, 0), R=(0.55, 0.25, -0.75, 0.85),
                  rw=(-30, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=stand(0.6)), ease="inout", hold=0.4,
          fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=1.2, color="accent", motif="spark")]),
    ], notes="Vaults astride, turns the rising pin, flies low over its neck, arm flung up, rears and pounds down twice."),
    strike=strike("cone", knock="back", power=14, reach=20, angle=70),
    motion=leap("VFX_Fly", "Land", 40, 20),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=2, loop=True, color="accent"),
             FX("ring", anchor="feet", radius=10, dur=0.4, width=0.9, loop=True, color="main")],
)

# =========================================================================================== C: Morning Overtook Her
C = Move(
    tap=Clip([
        # the hush: the lamps dim; a finger to her lips, the other palm held out, poised on one leg
        K(0.18, S(lt=(4, 10, 0), lt_p=(0, -0.2, 0), ut=(2, 6, 0), head=(-4, -6, 0), R=(-0.87, 0.38, -0.32, 0.9),
                  L=(-0.2, 0.35, -0.92, 0.88), lw=(50, 0, 0), feet=one_leg("L", 0.7)), snap=0.15,
          mark="ParryStart", label="gather", hold=0.62, tremble=0.5,
          fx=[FX("darken", intensity=0.6, dur=2.6),
              FX("shield", anchor="root", radius=6, dur=0.8, color="main"),
              FX("ring", anchor="feet", radius=16, width=1.0, dur=0.8, color="accent")]),
        # the attack hangs frozen as a gold sketch: she traces its outline with a fingertip
        K(0.2, S(lt=(-4, -10, 0), lt_p=(0, -0.35, 0), ut=(-2, -6, 0), head=(0, 10, 0), R=(0.3, 0.6, -0.72, 0.88),
                 rw=(-20, 0, 0), L=(-0.6, -0.5, -0.4, 0.7), feet=stand(0.5)), mark="ParryEnd",
          fx=[FX("burst", anchor="front", dist=6, size=1.6, count=14, dur=1.2, color="main", motif="ink")]),
        K(0.18, S(lt=(-4, -16, 0), lt_p=(0, -0.4, 0), ut=(-2, -10, 0), head=(0, 14, 0), R=(0.6, -0.1, -0.75, 0.9),
                  rw=(-20, 0, 0), L=(-0.6, -0.5, -0.4, 0.7), feet=stand(0.5)), ease="linear"),
        K(0.18, S(lt=(-4, 6, 0), lt_p=(0, -0.4, 0), ut=(-2, 4, 0), head=(0, -6, 0), R=(-0.35, -0.2, -0.9, 0.88),
                  rw=(-20, 0, 0), L=(-0.6, -0.5, -0.4, 0.7), feet=stand(0.5)), ease="linear", hold=0.1,
          fx=[FX("burst", anchor="front", dist=6, size=1.4, count=12, dur=1.0, color="main", motif="card")]),
        # her palm cupped before her lips...
        K(0.22, S(lt=(10, -20, 0), lt_p=(0, -0.3, 0), ut=(8, -12, 0), head=(-6, 14, 0), R=(-0.8, 0.36, -0.48, 0.87),
                  rw=(40, 0, 0), L=(-0.5, -0.6, 0.4, 0.75), feet=lunge("R", 0.9)), ease="inout", hold=0.15),
        # ...and she blows: the arm sweeps forward and the pages fly at the attacker
        K(0.12, S(lt=(-18, 20, 0), lt_p=(0, -0.55, 0), ut=(-8, 14, 0), head=(6, -10, 0), R=(0.3, 0.15, -0.92, 0.9),
                  rw=(-30, 0, 0), L=(-0.7, -0.2, 0.6, 0.85), feet=lunge("R", 1.4)), snap=0.2, hitstop=0.08, hit=True,
          label="release",
          fx=[FX("cone", anchor="front", length=16, angle=70, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=10, size=3.0, count=30, dur=1.0, color="main", motif="card"),
              FX("burst", anchor="front", dist=10, size=2.0, count=16, dur=0.8, color="accent", motif="ink")]),
        # she stirs the whirl with a fingertip circling over her head (the second hit)
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.3, 0.85, -0.3, 0.85),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=tiptoe(0.5))),
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-16, 0, 0), R=(-0.3, 0.85, 0.25, 0.85),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=tiptoe(0.5)), hit=True,
          fx=[FX("burst", anchor="front", dist=10, size=3.4, count=30, dur=1.2, color="main", motif="card"),
              FX("ring", anchor="front", dist=10, radius=8, width=1.0, dur=0.6, air=True, color="accent")]),
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.35, 0.82, 0.3, 0.85),
                  rw=(-20, 0, 0), L=(-0.4, -0.85, 0.2, 0.75), feet=tiptoe(0.5))),
        # a curtsy, both hands lifting her skirts out at the sides
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.55, -0.7, -0.15, 0.85),
                 L=(-0.55, -0.7, -0.15, 0.85), feet=CURTSY), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.4, color="main", motif="card")]),
    ], notes="Finger to her lips (the hush counter), traces the frozen sketch, blows the pages away, stirs the whirl, curtsies."),
    strike=strike("cone", knock="back", power=10, reach=16, angle=70),
    hold_fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=12, dur=0.4, width=0.8, loop=True, color="accent")],
)

# =========================================================================================== V: The Palace Built in a Night
V = Move(
    tap=Clip([
        # kneeling, the lamp in her left palm, she rubs it with her right hand, smoke curling up
        K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(0.3, -0.35, -0.88, 0.78),
                 lw=(40, 0, 0), R=(-0.45, -0.2, -0.85, 0.8), feet=kneel("R")),
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.8, color="second", motif="smoke")]),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(0.3, -0.35, -0.88, 0.78),
                  lw=(40, 0, 0), R=(-0.2, -0.3, -0.9, 0.82), feet=kneel("R")), ease="linear"),
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), L=(0.3, -0.35, -0.88, 0.78),
                  lw=(40, 0, 0), R=(-0.5, -0.15, -0.85, 0.8), feet=kneel("R")), label="gather", hold=0.3,
          tremble=1.2,
          fx=[FX("charge", anchor="hands", size=2.8, dur=0.6, color="main"),
              FX("burst", anchor="hands", size=1.6, count=14, dur=0.8, color="second", motif="smoke")]),
        # the jinni bursts out: she springs up and holds the lamp high in both hands
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(-0.25, 0.85, -0.4, 0.92),
                  L=(0.25, 0.85, -0.4, 0.92), feet=tiptoe(0.55)), snap=0.2, mark="VFX_Erupt", label="release",
          fx=[FX("pillar", anchor="feet", radius=4, height=60, dur=0.9, color="second"),
              FX("burst", anchor="hands", size=3.0, count=26, dur=1.0, color="second", motif="smoke"),
              FX("hero", shape="tower", anchor="front", dist=40, size=40, strike=0.3, dur=4.0, color="main",
                 color2="second")]),
        # the palace blooms out of the sand 40 studs off: both arms sweep open, she arches back
        K(0.16, S(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.85, 0.2, -0.4, 0.92),
                  L=(-0.85, 0.2, -0.4, 0.92), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(0.9)), snap=0.2,
          hitstop=0.1, hit=True,
          fx=[FX("ring", anchor="front", dist=40, radius=26, width=2.4, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=40, size=6.0, count=40, dur=1.2, color="main", motif="dust"),
              FX("zone", anchor="front", dist=40, radius=26, dur=3.0, color="main"),
              FX("shake", intensity=0.5, dur=0.35)]),
        # "New lamps for old!": the lamp held out like a merchant, her other hand on her heart
        K(0.3, S(lt=(-6, -16, 0), lt_p=(0, -0.3, 0), ut=(-4, -10, 0), head=(0, 10, 0), R=(0.45, -0.05, -0.88, 0.88),
                 rw=(40, 0, 0), L=(0.87, 0.11, -0.47, 0.71), feet=lunge("R", 0.8)), ease="inout", hold=0.35,
          fx=[FX("aura", anchor="hand_r", size=1.4, dur=1.2, color="main")]),
        # the salaam: her right hand touches her brow, then sweeps down and out as she bows deep
        K(0.25, S(lt=(4, 0, 0), lt_p=(0, -0.25, 0), ut=(2, 0, 0), head=(-4, 0, 0), R=(-0.73, 0.58, -0.35, 0.89),
                  L=(-0.4, -0.85, 0.2, 0.75), feet=stand(0.5)), ease="inout", hold=0.1),
        K(0.4, S(lt=(-40, 0, 0), lt_p=(0, -0.55, 0), ut=(-14, 0, 0), head=(6, 0, 0), R=(0.6, -0.7, -0.3, 0.9),
                 L=(-0.6, 0.1, 0.75, 0.85), feet=lunge("R", 1.0)), ease="inout", hold=0.55,
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=1.6, color="main", motif="dust")]),
    ], notes="Rubs the lamp, holds it high as the jinni bursts out, sweeps open as the palace blooms, offers it, salaams."),
    strike=strike("circle", knock="down", power=6, radius=26, centre=40),
    hold_fx=[FX("zone", anchor="feet", radius=26, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: Dawn After the Last Night
F = Move(
    tap=Clip([
        # palms pressed together before her like a closed book, eyes down
        K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(-0.85, 0.05, -0.5, 0.86),
                 L=(0.85, 0.05, -0.5, 0.86), feet=stand(0.5)), ease="inout", hold=0.2,
          fx=[FX("darken", intensity=0.75, dur=7.0),
              FX("charge", anchor="hands", size=2.6, dur=0.6, color="main")]),
        # she opens it vast: arms swing open like covers, up onto her toes; night falls over 70 studs
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.8, 0.15, -0.55, 0.92),
                  L=(-0.8, 0.15, -0.55, 0.92), rw=(30, 0, 0), lw=(30, 0, 0), feet=tiptoe(0.55)), snap=0.15, hold=0.3,
          fx=[FX("field", anchor="feet", radius=70, dur=5.0, color="accent"),
              FX("ring", anchor="feet", radius=70, width=3.0, dur=1.0, color="accent"),
              FX("burst", anchor="hands", size=2.4, count=24, dur=1.0, color="main", motif="ink")]),
        # she reads: the book along her left forearm, a fingertip running along the lines
        K(0.35, S(lt=(-6, 10, 0), lt_p=(0, -0.3, 0), ut=(-8, 6, 0), head=(18, -6, 0), L=(0.3, -0.2, -0.9, 0.75),
                  lw=(40, 0, 0), R=(-0.35, -0.2, -0.9, 0.75), feet=stand(0.55)), ease="inout", hold=0.35,
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=1.0, color="main", motif="ink")]),
        # a fingertip lights the sky lamps one by one: high left, high right, overhead
        K(0.16, S(lt=(4, 24, 0), lt_p=(0, -0.25, 0), ut=(6, 14, 0), head=(-24, 16, 0), L=(-0.5, 0.75, -0.4, 0.92),
                  R=(-0.4, -0.6, -0.5, 0.7), feet=stand(0.55)), snap=0.15, hold=0.15,
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=16, dur=1.6, color="main", motif="star")]),
        K(0.16, S(lt=(4, -24, 0), lt_p=(0, -0.25, 0), ut=(6, -14, 0), head=(-24, -16, 0), R=(0.5, 0.75, -0.4, 0.92),
                  L=(0.4, -0.6, -0.5, 0.7), feet=stand(0.55)), snap=0.15, hold=0.15,
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=16, dur=1.6, color="main", motif="star")]),
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-28, 0, 0), R=(0.15, 0.88, -0.42, 0.92),
                  L=(-0.4, -0.6, -0.5, 0.7), feet=tiptoe(0.55)), snap=0.15, hold=0.2,
          fx=[FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.0, color="main")]),
        # night at its deepest: she sinks low hugging the book, trembling
        K(0.3, S(lt=(-30, 0, 0), lt_p=(0, -1.05, 0), ut=(-16, 0, 0), head=(-14, 0, 0), R=(-0.85, -0.1, -0.45, 0.82),
                 L=(0.85, -0.1, -0.45, 0.82), feet=squat(0.9)), ease="in", hold=0.35, tremble=1.6,
          fx=[FX("charge", anchor="root", size=4.0, dur=0.7, color="main"),
              FX("hero", shape="orb", species="sun", anchor="feet", dist=0, size=60, strike=0.7, dur=4.0,
                 color="main", color2="second")]),
        # DAWN: she springs up, arms sweeping into a V, and the gold wave rolls out
        K(0.14, S(lt=(14, 0, 0), lt_p=(0, 0.8, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(0.55, 0.75, -0.3, 0.92),
                  L=(-0.55, 0.75, -0.3, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=air(0.4, 0.3), air=True),
          snap=0.25, hitstop=0.14, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("ring", anchor="feet", radius=70, width=5.0, dur=1.0, color="main"),
              FX("burst", anchor="root", size=6.0, count=50, dur=1.4, color="main", motif="star"),
              FX("flash", intensity=0.6, dur=0.3, color="main"),
              FX("shake", intensity=1.0, dur=0.6)]),
        # she floats in the dawn light as the wave rolls on: doves, then fireworks
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, 1.8, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.75, 0.5, -0.3, 0.92),
                 L=(-0.75, 0.5, -0.3, 0.92), feet=air(0.5, 0.2), air=True), ease="out", hit=True,
          fx=[FX("ring", anchor="feet", radius=50, width=3.0, dur=0.9, color="main"),
              FX("burst", anchor="root", size=5.0, count=36, dur=1.4, color="core", motif="feather")]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, 2.0, 0), ut=(6, 0, 0), head=(-10, 0, 0), R=(0.85, 0.25, -0.35, 0.92),
                 L=(-0.85, 0.25, -0.35, 0.92), feet=air(0.5, 0.2), air=True), ease="inout", hit=True, hold=0.3,
          fx=[FX("ring", anchor="feet", radius=70, width=3.0, dur=0.9, color="second"),
              FX("burst", anchor="root", size=5.0, count=40, dur=1.6, color="main", motif="spark")]),
        # down, and the queen's curtsy: arms sweeping low out to the sides
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(8, 0, 0), R=(0.7, -0.5, -0.3, 0.85),
                 L=(-0.7, -0.5, -0.3, 0.85), feet=stand(0.55)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=14, width=1.2, dur=0.6, color="main")]),
        K(0.45, S(lt=(-26, 0, 0), lt_p=(0, -0.8, 0), ut=(-14, 0, 0), head=(10, 0, 0), R=(0.75, -0.55, 0.1, 0.9),
                  L=(-0.75, -0.55, 0.1, 0.9), feet=CURTSY), ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=2.0, color="main", motif="star")]),
    ], notes="Opens the vast book (night), reads, lights three sky lamps, sinks hugging it, springs into the dawn wave, curtsies."),
    strike=strike("circle", knock="up", power=14, at="VFX_Ultimate", radius=70),
    hold_fx=[FX("field", anchor="feet", radius=50, dur=0.4, loop=True, color="accent")],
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
      fx=[FX("charge", anchor="hands", size=3.0, dur=0.8, color="main")]),
    # she rises off the cushions, legs folding up beneath her, turning slowly, the lamps circling her
    K(0.7, S(lt=(4, 0, 0), lt_p=(0, 2.4, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.75, 0.05, -0.6, 0.85),
             L=(-0.75, 0.05, -0.6, 0.85), legs=CROSS_LEGGED, air=True), spin=360, ease="inout",
      fx=[FX("ring", anchor="root", radius=8, width=1.0, dur=1.4, air=True, color="main"),
          FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="main", motif="star"),
          FX("cyclone", anchor="root", radius=10, height=12, dur=1.0, color="accent")]),
    # crowned in the air: both hands lifted to the crown on her head
    K(0.3, S(lt=(8, 0, 0), lt_p=(0, 3.0, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.45, 0.72, -0.5, 0.86),
             L=(0.45, 0.72, -0.5, 0.86), feet=air(0.4, 0.3), air=True), snap=0.15, hitstop=0.08,
      mark=["ModelSwap", "VFX_Awaken"],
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

KIT = Kit("Scheherazade", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="The storyteller: theatrical gestures and a queen's posture, every move a tale left on a cliffhanger.")
