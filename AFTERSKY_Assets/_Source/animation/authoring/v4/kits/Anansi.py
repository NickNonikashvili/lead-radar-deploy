"""Anansi (Fable Form, bare silk-wrapped hands): the spider who bought every story in the world by wit alone.

He is low, splayed and sly: knees wide, elbows out like spider legs, always about to giggle. Every clip is one of his
tricks from the Ashanti tales:
  M1   tapped out like a talking drum: a two-palm drum slap from a spider crouch, a turned-side spider kick, a
       two-hand scoop that pops them up off the ground, and a spread-eagle pounce that splats a blob of gum.
  Z    Strings to Every Feast: silk spun between his fingers like a cat's cradle, three strings fanned out with both
       arms, he digs his heels in and leans back on them, yanks with his whole body, claps (two heads bonk), and
       plucks one string like a kora to hear it hum.
  X    Osebo's Covered Pit: two cartoon tiptoe sneak steps, the rolled leaf mat at his hip, a sidearm flick that
       lays it 30 studs off, he hauls a sapling down to his hip, lets go with a hop (the snare pings up), and points
       at the dangling catch laughing.
  C    The Gum Doll and the Yam Bowl: kneeling, he pats a gum doll into shape, offers the yam bowl into its hands,
       hides behind it giggling, springs up as it pops, tugs a foot stuck in the gum, then laughs holding his belly.
  V    Shelter in My Calabash: the gourd whirled round his head with a full turn, wound low, slung high into the
       sky, "The rains have come!" called through cupped hands, the lid slapped on, the gourd shaken by his ear.
  F    Nyame's Box of Stories: he spins a 60-stud web with both arms, leaps for a thread and climbs it hand over
       hand, spins down it splayed as the Story Spider, scuttles side to side to a drum, rises with arms flung wide under
       the giant box and claps it shut on everyone in the web.
  Awaken  Anansesem: kneeling low before Nyame, he rises on his knees to receive the box, flings it open (every
       story pours out), floats up in a cloak-spin, lands and tells the tale with both hands, then splays ready.
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- his spider crouch: knees wide, elbows out like legs ---------------------------------------------------------
SPIDER = S(lt=(-22, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(18, 0, 0), R=(0.85, -0.25, -0.45, 0.72),
           L=(-0.85, -0.25, -0.45, 0.72), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.4))

# =========================================================================================== M1: the talking drum
M1 = [
    # 1. a two-palm drum slap: both hands up high, then down together on the drum in front of him
    Clip([
        K(0.16, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.45, 0.78, -0.35, 0.85),
                  L=(-0.45, 0.78, -0.35, 0.85), rw=(40, 0, 0), lw=(40, 0, 0), feet=wide(1.3))),
        K(0.09, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(20, 0, 0), R=(0.25, -0.55, -0.8, 0.92),
                  L=(-0.25, -0.55, -0.8, 0.92), rw=(-20, 0, 0), lw=(-20, 0, 0), feet=wide(1.3)), ease="in",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="front", length=10, angle=80, dur=0.3, color="second"),
              FX("ring", anchor="front", dist=3, radius=7, width=0.9, dur=0.35, color="main"),
              FX("burst", anchor="hands", size=0.9, count=10, dur=0.35, color="main", motif="smoke")]),
        K(0.2, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.4, -0.5, -0.75, 0.88),
                 L=(-0.4, -0.5, -0.75, 0.88), rw=(10, 0, 0), lw=(10, 0, 0), feet=wide(1.3)), hold=0.1),
    ], notes="A two-palm drum slap: both hands high, then down together on the drum in front."),
    # 2. the spider kick: turned side-on, the left hand bracing low behind, the right foot snaps out ahead
    Clip([
        K(0.15, S(lt=(6, 64, 0), lt_p=(0, -0.45, 0), ut=(4, 10, 0), head=(0, -50, 0), R=(0.3, 0.3, -0.7, 0.6),
                  L=(-0.6, -0.6, 0.4, 0.8), feet=one_leg("L", 1.2))),
        K(0.08, S(lt=(16, 72, 0), lt_p=(0, -0.55, 0), ut=(6, 8, 0), head=(0, -60, 0), R=(0.55, 0.45, 0.5, 0.75),
                  L=(-0.45, -0.85, 0.35, 0.92), feet={"L": (-0.55, 0.35, 0), "R": (0.25, -1.9, 1.45, -10)}),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="front", length=10, angle=80, dur=0.3, color="second"),
              FX("burst", anchor="front", dist=3, size=1.0, count=10, dur=0.35, color="main", motif="spark"),
              FX("trail", anchor="root", dur=0.2, width=2.0, afterimages=2, color="second")]),
        K(0.18, S(lt=(-14, 30, 0), lt_p=(0, -0.9, 0), ut=(-6, 6, 0), head=(14, -24, 0), R=(0.8, -0.2, -0.5, 0.75),
                  L=(-0.85, -0.3, -0.35, 0.75), feet=wide(1.3)), ease="in", hold=0.1),
    ], notes="Spider kick: turned side-on, a hand bracing low behind, the right foot snapped out ahead."),
    # 3. the scoop: down in a deep squat, both hands scoop up from the ground and fling them up onto his toes
    Clip([
        K(0.15, S(lt=(-32, 0, 0), lt_p=(0, -1.15, 0), ut=(-12, 0, 0), head=(22, 0, 0), R=(-0.12, -0.85, -0.5, 0.9),
                  L=(0.12, -0.85, -0.5, 0.9), rw=(40, 0, 0), lw=(40, 0, 0), feet=squat(1.1))),
        K(0.09, S(lt=(12, 0, 0), lt_p=(0, 0.1, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(0.3, 0.82, -0.45, 0.92),
                  L=(-0.3, 0.82, -0.45, 0.92), rw=(-50, 0, 0), lw=(-50, 0, 0), feet=tiptoe(0.6)), ease="out",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=88, spin=1, width=1.0, dur=0.22, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.2, count=14, dur=0.45, color="main", motif="smoke")]),
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.45, 0.6, -0.5, 0.85),
                  L=(-0.45, 0.6, -0.5, 0.85), rw=(-20, 0, 0), lw=(-20, 0, 0), feet=stand(0.6)), hold=0.1),
    ], notes="Two-hand scoop from a deep squat, flung up onto the toes: pops them off the ground."),
    # 4. the gum pounce: coiled low, a spread-eagle hop, both palms splat down in front (the gum sticks)
    Clip([
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.05, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.5, -0.6, 0.6, 0.85),
                  L=(-0.5, -0.6, 0.6, 0.85), feet=squat(1.2))),
        K(0.14, S(lt=(-28, 0, 0), lt_p=(0, 1.4, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.85, 0.2, -0.45, 0.9),
                  L=(-0.85, 0.2, -0.45, 0.9), rw=(40, 0, 0), lw=(40, 0, 0), feet=air(1.0, 0.9), air=True),
          ease="out"),
        K(0.09, S(lt=(-44, 0, 0), lt_p=(0, -1.2, 0), ut=(-14, 0, 0), head=(30, 0, 0), R=(0.3, -0.8, -0.5, 0.95),
                  L=(-0.3, -0.8, -0.5, 0.95), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=squat(1.3)), ease="in",
          snap=0.25, hitstop=0.12, hit=True, mark="Land",
          fx=[FX("cone", anchor="front", length=11, angle=80, dur=0.35, color="second"),
              FX("burst", anchor="front", dist=3, size=2.0, count=20, dur=0.6, color="main", motif="glyph"),
              FX("ring", anchor="feet", radius=9, width=1.0, dur=0.45, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.22, S(lt=(-36, 0, 0), lt_p=(0, -1.1, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.35, -0.75, -0.55, 0.92),
                  L=(-0.35, -0.75, -0.55, 0.92), rw=(-20, 0, 0), lw=(-20, 0, 0), feet=squat(1.3)), hold=0.2),
    ], notes="A spread-eagle pounce, both palms splat down in front: the gum blob slows them 20%. 0.35 s stagger."),
]

# =========================================================================================== Z: Strings to Every Feast
Z = Move(
    tap=Clip([
        # crouched, he spins silk between his fingers like a cat's cradle
        K(0.25, S(lt=(-14, -10, 0), lt_p=(0, -0.7, 0), ut=(-8, -6, 0), head=(10, 0, 0), R=(-0.55, -0.05, -0.75, 0.7),
                  L=(0.55, 0.12, -0.75, 0.7), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.2)),
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.6, color="second"),
              FX("burst", anchor="hands", size=0.9, count=8, dur=0.6, color="main", motif="glyph")]),
        K(0.2, S(lt=(-14, 10, 0), lt_p=(0, -0.75, 0), ut=(-8, 6, 0), head=(10, 0, 0), R=(-0.55, 0.12, -0.75, 0.7),
                 L=(0.55, -0.05, -0.75, 0.7), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.2)), hold=0.1, tremble=0.6),
        # the fan: both arms fling open and three strings fly, left, centre and right
        K(0.16, S(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.8, 0.15, -0.55, 0.92),
                  L=(-0.8, 0.15, -0.55, 0.92), rw=(-50, 0, 0), lw=(-50, 0, 0), feet=lunge("L", 1.2)),
          snap=0.2, hitstop=0.06,
          fx=[FX("tether", anchor="hand_r", dist=40, width=0.9, dur=0.8, color="second"),
              FX("tether", anchor="hand_l", dist=40, width=0.9, dur=0.8, color="second"),
              FX("tether", anchor="hands", dist=40, width=1.1, dur=0.8, color="main"),
              FX("slash", anchor="root", radius=16, arc=170, tilt=0, spin=1, width=1.2, dur=0.3, color="second",
                 particles=True),
              FX("burst", anchor="hands", size=1.2, count=12, dur=0.5, color="main", motif="glyph")]),
        # he digs his heels in and leans way back on the strings, fists at his chest, trembling
        K(0.3, S(lt=(26, 0, 0), lt_p=(0, -0.75, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(-0.6, -0.3, -0.6, 0.6),
                 L=(0.6, -0.3, -0.6, 0.6), feet=lunge("L", 1.5)), label="gather", hold=0.35, tremble=1.6,
          fx=[FX("tether", anchor="hands", dist=40, width=1.4, dur=0.8, color="second"),
              FX("charge", anchor="hands", size=2.8, dur=0.7, color="main"),
              FX("ring", anchor="feet", radius=8, width=0.9, dur=0.5, color="second")]),
        # the YANK: a whole-body heave to the right that hops him off his feet, fists ripped back past his hip
        K(0.14, S(lt=(24, -58, 0), lt_p=(0, 0.55, 0), ut=(14, -30, 0), head=(-4, 44, 0), R=(0.6, -0.55, 0.6, 0.9),
                  L=(0.35, -0.55, 0.5, 0.88), feet=air(0.8, 0.5), air=True), snap=0.2, hitstop=0.1, hit=True,
          mark="VFX_Grab", label="release",
          fx=[FX("tether", anchor="hands", dist=30, width=1.6, dur=0.5, hand=True, color="main"),
              FX("burst", anchor="front", dist=30, size=3.0, count=24, dur=0.7, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=30, radius=17, width=1.4, dur=0.6, color="second"),
              FX("shake", intensity=0.45, dur=0.3)]),
        # bonk: he claps his hands together at his chest as the two heads meet (the stun)
        K(0.18, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(-0.9, 0.0, -0.42, 0.84),
                  L=(0.9, 0.0, -0.42, 0.84), feet=stand(0.4)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="front", dist=30, size=3.4, count=26, dur=0.7, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=30, radius=8, width=1.0, dur=0.5, air=True, color="second"),
              FX("burst", anchor="hands", size=1.0, count=8, dur=0.4, color="second", motif="star")]),
        # he plucks one string like a kora, head cocked to hear it hum
        K(0.3, S(lt=(4, 14, 6), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(-4, -10, 14), L=(-0.35, 0.8, -0.45, 0.9),
                 R=(-0.6, -0.3, -0.6, 0.7), rw=(-30, 0, 0), feet=stand(0.55)), ease="inout", hold=0.55,
          fx=[FX("tether", anchor="hand_l", dist=14, width=0.7, dur=0.6, color="second"),
              FX("burst", anchor="hand_r", size=0.9, count=8, dur=0.8, color="main", motif="glyph")]),
    ], notes="Cat's-cradle silk, three strings fanned out, leans back on them, yanks, claps as heads bonk, plucks a string."),
    strike=strike("point", knock="pull", power=12, at="VFX_Grab", radius=17.5, centre=30),
    hold_fx=[FX("ring", anchor="feet", radius=14, dur=0.4, width=0.9, loop=True, color="second"),
             FX("tether", anchor="hands", dist=20, width=1.0, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Osebo's Covered Pit
X = Move(
    tap=Clip([
        # cartoon sneak: on tiptoe, right knee high, paws up, peering left
        K(0.28, S(lt=(-18, 10, 0), lt_p=(0, -0.35, 0), ut=(-10, 6, 0), head=(6, 30, 0), R=(0.35, 0.05, -0.65, 0.55),
                  L=(-0.35, 0.05, -0.65, 0.55), rw=(60, 0, 0), lw=(60, 0, 0), feet=one_leg("L", 1.1)),
          ease="inout", hold=0.12),
        # ...left knee high, peering right
        K(0.28, S(lt=(-18, -10, 0), lt_p=(0, -0.35, 0), ut=(-10, -6, 0), head=(6, -30, 0),
                  R=(0.35, 0.05, -0.65, 0.55), L=(-0.35, 0.05, -0.65, 0.55), rw=(60, 0, 0), lw=(60, 0, 0),
                  feet=one_leg("R", 1.1)), ease="inout", hold=0.12),
        # down on one knee, the rolled leaf mat at his right hip in both hands, trembling to throw
        K(0.25, S(lt=(-16, -30, 0), lt_p=(0, -1.0, 0), ut=(-8, -20, 0), head=(10, 24, 0), R=(0.5, -0.78, 0.2, 0.8),
                  L=(0.75, -0.6, -0.25, 0.85), feet=kneel("R")), label="gather", hold=0.3, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.6, color="main"),
              FX("burst", anchor="hands", size=1.0, count=10, dur=0.6, color="second", motif="leaf")]),
        # the flick: a sidearm sweep from the hip, rising into a long lunge, the mat sails off
        K(0.14, S(lt=(-14, 26, 0), lt_p=(0, -0.55, 0), ut=(-6, 18, 0), head=(6, -14, 0), R=(-0.3, 0.0, -0.95, 0.92),
                  rw=(-40, 0, 0), L=(-0.7, -0.3, 0.5, 0.85), feet=lunge("L", 1.4)), snap=0.2, hitstop=0.05,
          mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=30, speed=70, lob=True, trail=True, impact=True,
                 color="main", motif="leaf"),
              FX("slash", anchor="root", radius=10, arc=170, tilt=4, spin=1, width=1.1, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.45, color="main", motif="leaf")]),
        # the mat settles 30 studs off; he reaches up high for the sapling, on his toes
        K(0.26, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-20, 0, 0), R=(0.22, 0.82, -0.45, 0.92),
                  L=(-0.22, 0.82, -0.45, 0.92), feet=tiptoe(0.5)), ease="inout", hold=0.1,
          fx=[FX("zone", anchor="front", dist=30, radius=12, dur=3.0, runes=True, color="main"),
              FX("burst", anchor="front", dist=30, size=2.6, count=18, dur=0.9, color="second", motif="leaf")]),
        # hauls it down to his hip, squatting, straining
        K(0.3, S(lt=(-24, -20, 0), lt_p=(0, -1.0, 0), ut=(-10, -14, 0), head=(14, 20, 0), R=(0.4, -0.8, 0.3, 0.82),
                 L=(0.4, -0.72, -0.2, 0.8), feet=squat(1.1)), ease="in", hold=0.25, tremble=1.2,
          fx=[FX("charge", anchor="hands", size=2.0, dur=0.5, color="second")]),
        # lets go with a hop back, hands flung up: the snare pings up at the pit
        K(0.12, S(lt=(16, 0, 0), lt_p=(0, 0.9, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(0.6, 0.7, 0.25, 0.9),
                  L=(-0.6, 0.7, 0.25, 0.9), feet=air(0.7, 0.6), air=True), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("pillar", anchor="front", dist=30, radius=3, height=30, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=30, size=3.4, count=24, dur=0.8, color="second", motif="leaf"),
              FX("ring", anchor="front", dist=30, radius=12, width=1.2, dur=0.5, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # lands and points at the catch spinning upside down, rocking back with laughter
        K(0.16, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.6, -0.4, -0.5, 0.8),
                  L=(-0.6, -0.4, -0.5, 0.8), feet=wide(1.0)), ease="in", mark="Land"),
        K(0.3, S(lt=(12, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-18, 0, 0), L=(-0.25, 0.4, -0.88, 0.92),
                 R=(-0.55, -0.5, -0.55, 0.72), feet=stand(0.6)), ease="inout", hold=0.6, tremble=0.6,
          fx=[FX("burst", anchor="front", dist=30, size=2.0, count=12, dur=1.4, color="main", motif="star")]),
    ], notes="Two tiptoe sneak steps, the leaf mat flicked 30 studs off, a sapling hauled down and let go, laughing."),
    strike=strike("circle", knock="up", power=10, radius=12, centre=30),
    hold_fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=10, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== C: The Gum Doll
C = Move(
    tap=Clip([
        # kneeling, he pats a gum doll into shape with both hands, one high, one low
        K(0.25, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(-0.25, -0.55, -0.8, 0.9),
                  L=(0.25, -0.3, -0.8, 0.85), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=kneel("L")),
          fx=[FX("summon", anchor="front", dist=6, count=1, size=4, dur=2.6, color="main"),
              FX("burst", anchor="hands", size=1.0, count=10, dur=0.5, color="main", motif="glyph")]),
        K(0.18, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(-0.25, -0.3, -0.8, 0.85),
                  L=(0.25, -0.55, -0.8, 0.9), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=kneel("L")), snap=0.1),
        K(0.18, S(lt=(-22, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), head=(14, 0, 0), R=(-0.3, -0.05, -0.85, 0.85),
                  L=(0.3, -0.05, -0.85, 0.85), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=kneel("L")), snap=0.1, hold=0.1,
          fx=[FX("burst", anchor="front", dist=5, size=1.4, count=12, dur=0.6, color="main", motif="glyph")]),
        # up, and the yam bowl set in its hands: both cupped hands offered forward with a little bow
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, -0.4, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(-0.3, -0.15, -0.9, 0.9),
                 L=(0.3, -0.15, -0.9, 0.9), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.5)), ease="inout", hold=0.25,
          fx=[FX("burst", anchor="front", dist=5, size=1.2, count=10, dur=1.0, color="core", motif="smoke")]),
        # he ducks behind it, small, arms over his head, peeking out and shaking with giggles
        K(0.25, S(lt=(-30, 30, 0), lt_p=(0, -1.1, 0), ut=(-14, 20, 0), head=(20, -30, 0), R=(-0.3, 0.75, -0.4, 0.6),
                  L=(0.1, 0.75, -0.45, 0.62), feet=squat(0.7)), label="gather", hold=0.35, tremble=1.0,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.6, color="main"),
              FX("aura", anchor="root", size=1.6, dur=1.0, color="main")]),
        # SQUELCH: the doll is struck and pops; he springs up with knees tucked and arms flung out
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, 1.3, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.8, 0.5, -0.2, 0.92),
                  L=(-0.8, 0.5, -0.2, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), legs=TUCK, air=True), snap=0.2,
          hitstop=0.1, hit=True, mark="VFX_Impact", label="release",
          fx=[FX("ring", anchor="feet", radius=20, width=1.6, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=6, size=4.0, count=30, dur=0.8, color="main", motif="glyph"),
              FX("burst", anchor="front", dist=6, size=2.0, count=16, dur=0.6, color="second", motif="spark"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # lands with a foot stuck fast in the gum: he tugs it up with both hands at his knee
        K(0.15, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(16, 0, 0), R=(0.3, -0.7, -0.55, 0.8),
                  L=(-0.3, -0.7, -0.55, 0.8), feet=wide(0.9)), ease="in", mark="Land"),
        K(0.3, S(lt=(-24, -10, 0), lt_p=(0, -0.55, 0), ut=(-10, -6, 0), head=(20, 10, 0), R=(0.25, -0.8, -0.45, 0.85),
                 L=(0.0, -0.8, -0.5, 0.85), feet=one_leg("L", 0.7)), ease="inout", hold=0.2, tremble=1.2,
          fx=[FX("burst", anchor="feet", size=1.2, count=10, dur=0.6, color="main", motif="glyph")]),
        # free! he rocks back laughing, hands on his belly
        K(0.3, S(lt=(16, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(-0.55, -0.6, -0.45, 0.68),
                 L=(0.55, -0.6, -0.45, 0.68), feet=stand(0.6)), ease="inout", hold=0.5, tremble=0.6),
    ], notes="Pats a gum doll into shape, offers the yam bowl, hides giggling, springs up as it pops, tugs a stuck foot."),
    strike=strike("circle", knock="back", power=10, at="VFX_Impact", radius=20),
    hold_fx=[FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Shelter in My Calabash
V = Move(
    tap=Clip([
        # the gourd whirled round his head, his whole body turning under it
        K(0.22, S(lt=(4, 30, 0), lt_p=(0, -0.4, 0), ut=(6, 20, 0), head=(-10, 0, 0), R=(0.2, 0.85, -0.45, 0.9),
                  L=(-0.7, -0.3, -0.45, 0.8), feet=wide(0.9)),
          fx=[FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.5, color="main", motif="drop")]),
        K(0.4, S(lt=(4, 30, 0), lt_p=(0, -0.45, 0), ut=(6, 20, 0), head=(-10, 0, 0), R=(0.35, 0.82, 0.3, 0.9),
                 L=(-0.7, -0.3, -0.45, 0.8), feet=wide(0.9)), spin=360,
          fx=[FX("ring", anchor="hand_r", radius=6, width=0.9, dur=0.5, color="main"),
              FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, color="second")]),
        # wound low, the gourd swung back behind his right hip, the left hand pointing at the sky
        K(0.25, S(lt=(-10, -34, 0), lt_p=(0, -0.85, 0), ut=(-4, -22, 0), head=(-14, 26, 0), R=(0.45, -0.55, 0.65, 0.9),
                  L=(-0.3, 0.55, -0.75, 0.9), feet=lunge("L", 1.3)), label="gather", hold=0.3, tremble=1.5,
          fx=[FX("charge", anchor="hand_r", size=2.6, dur=0.6, color="main"),
              FX("ring", anchor="feet", radius=10, width=0.9, dur=0.5, color="second")]),
        # slung underarm high into the sky, up onto one foot, the right arm high in front
        K(0.14, S(lt=(10, 20, 0), lt_p=(0, -0.1, 0), ut=(10, 14, 0), head=(-24, 0, 0), R=(-0.1, 0.75, -0.65, 0.92),
                  L=(-0.55, -0.4, 0.6, 0.85), feet=one_leg("L", 0.8)), snap=0.2, hitstop=0.05,
          mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_r", size=3.6, range=40, speed=75, lob=True, trail=True, impact=True,
                 color="main", motif="drop"),
              FX("slash", anchor="root", radius=9, arc=160, tilt=80, spin=-1, width=1.0, dur=0.25, color="second"),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.45, color="main", motif="drop")]),
        # "The rains have come!": hands cupped round his mouth, calling up to the cloud (the shower starts)
        K(0.22, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-20, 0, 0), R=(-0.74, 0.42, -0.53, 0.76),
                  L=(0.74, 0.42, -0.53, 0.76), feet=stand(0.55)), hit=True, hold=0.4,
          fx=[FX("zone", anchor="front", dist=40, radius=30, dur=3.0, color="main"),
              FX("meteor", anchor="front", dist=40, radius=30, count=14, size=3, dur=1.2, color="main", motif="drop"),
              FX("darken", intensity=0.4, dur=3.0)]),
        # the lid slapped on: left hand cupping the gourd low, the right palm slaps down on top
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(0.3, -0.55, -0.75, 0.82),
                  R=(-0.3, -0.35, -0.85, 0.85), rw=(-30, 0, 0), feet=wide(1.0)), snap=0.15, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.0, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=40, radius=30, width=1.4, dur=0.6, color="second"),
              FX("burst", anchor="hands", size=1.0, count=8, dur=0.4, color="main", motif="drop")]),
        # he lifts it to his ear and shakes it, head cocked, grinning at the buzz
        K(0.3, S(lt=(6, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, 6), head=(0, -10, -18), R=(-0.72, 0.66, -0.15, 0.62),
                 L=(-0.3, -0.9, 0.1, 0.85), feet=stand(0.5)), ease="inout", hold=0.6, tremble=0.9,
          fx=[FX("burst", anchor="hand_r", size=0.9, count=10, dur=1.2, color="accent", motif="spark")]),
    ], notes="The gourd whirled overhead with a full turn, slung into the sky, 'The rains have come!', lid slapped on, shaken."),
    strike=strike("circle", knock="back", power=10, radius=30, centre=40),
    hold_fx=[FX("zone", anchor="front", dist=35, radius=18, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== F: Nyame's Box of Stories
F = Move(
    tap=Clip([
        # spider crouch: both arms sweep out wide, spinning the web
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.85, -0.35, -0.4, 0.85),
                 L=(-0.85, -0.35, -0.4, 0.85), feet=wide(1.4)),
          fx=[FX("darken", intensity=0.6, dur=6.0),
              FX("field", anchor="feet", radius=60, dur=4.5, color="second")]),
        K(0.3, S(lt=(-12, 0, 0), lt_p=(0, -0.8, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(0.6, 0.55, -0.55, 0.88),
                 L=(-0.6, 0.55, -0.55, 0.88), feet=wide(1.4)), hold=0.1,
          fx=[FX("ring", anchor="feet", radius=60, width=2.0, dur=1.0, color="second"),
              FX("burst", anchor="hands", size=1.6, count=14, dur=0.6, color="main", motif="glyph")]),
        # a leap: he catches the thread overhead
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, 1.6, 0), ut=(4, 0, 0), head=(-20, 0, 0), R=(-0.15, 0.88, -0.45, 0.92),
                  L=(0.1, 0.88, -0.45, 0.92), feet=air(0.4, 0.5), air=True), snap=0.15, mark="VFX_Lift",
          fx=[FX("pillar", anchor="feet", radius=2.5, height=60, dur=0.8, color="second"),
              FX("burst", anchor="hands", size=1.4, count=12, dur=0.5, color="main", motif="glyph")]),
        # hand over hand up the thread, knees tucked
        K(0.24, S(lt=(-6, 8, 0), lt_p=(0, 2.4, 0), ut=(-4, 6, 0), head=(-14, 0, 0), R=(-0.15, 0.88, -0.45, 0.92),
                  L=(0.85, 0.2, -0.5, 0.75), legs=TUCK, air=True), hold=0.04),
        K(0.24, S(lt=(-6, -8, 0), lt_p=(0, 3.1, 0), ut=(-4, -6, 0), head=(-14, 0, 0), R=(-0.85, 0.2, -0.5, 0.75),
                  L=(0.15, 0.88, -0.45, 0.92), legs=TUCK, air=True), hold=0.04),
        K(0.24, S(lt=(-6, 8, 0), lt_p=(0, 3.7, 0), ut=(-4, 6, 0), head=(-20, 0, 0), R=(-0.15, 0.88, -0.45, 0.92),
                  L=(0.85, 0.2, -0.5, 0.75), legs=TUCK, air=True), mark="VFX_Top", hold=0.1,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=0.7, color="second", motif="glyph")]),
        # he lets go and spins down his thread, every limb splayed: the Story Spider
        K(0.4, S(lt=(-8, 0, 0), lt_p=(0, 1.8, 0), ut=(-4, 0, 0), head=(14, 0, 0), R=(0.85, 0.3, -0.3, 0.9),
                 L=(-0.85, 0.3, -0.3, 0.9), rw=(40, 0, 0), lw=(40, 0, 0), feet=air(1.1, 0.5), air=True), spin=720,
          ease="in", mark=["ModelSwap", "IFrameStart"],
          fx=[FX("burst", anchor="root", size=5.0, count=36, dur=0.9, color="main", motif="glyph"),
              FX("flash", intensity=0.45, dur=0.2, color="second"),
              FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="second")]),
        # lands huge and splayed, every limb out like a spider's leg
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -1.2, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.9, -0.4, -0.2, 0.9),
                  L=(-0.9, -0.4, -0.2, 0.9), rw=(40, 0, 0), lw=(40, 0, 0), feet=squat(1.4)), ease="in",
          snap=0.2, hitstop=0.08, mark=["Land", "IFrameEnd"],
          fx=[FX("ring", anchor="feet", radius=30, width=2.4, dur=0.7, color="main"),
              FX("debris", anchor="feet", count=16, size=1.8, dur=1.0),
              FX("shake", intensity=0.6, dur=0.35)]),
        # scuttle: side to side to the talking drum, raking forward with alternate arms
        K(0.16, S(lt=(-28, -14, 0), lt_p=(0.5, -1.0, 0), ut=(-10, -8, 0), head=(22, 10, 0), R=(0.45, -0.3, -0.8, 0.9),
                  L=(-0.9, -0.3, 0.1, 0.85), feet=wide(1.5)),
          fx=[FX("ring", anchor="feet", radius=10, width=1.0, dur=0.35, color="main")]),
        K(0.16, S(lt=(-28, 14, 0), lt_p=(-0.5, -1.0, 0), ut=(-10, 8, 0), head=(22, -10, 0), R=(0.9, -0.3, 0.1, 0.85),
                  L=(-0.45, -0.3, -0.8, 0.9), feet=wide(1.5)),
          fx=[FX("ring", anchor="feet", radius=10, width=1.0, dur=0.35, color="main")]),
        K(0.16, S(lt=(-28, -14, 0), lt_p=(0.5, -1.0, 0), ut=(-10, -8, 0), head=(22, 10, 0), R=(0.45, -0.3, -0.8, 0.9),
                  L=(-0.9, -0.3, 0.1, 0.85), feet=wide(1.5)),
          fx=[FX("ring", anchor="feet", radius=10, width=1.0, dur=0.35, color="main")]),
        # he rises tall, arms flung wide and high: the giant box opens over the web
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, 0.1, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(0.75, 0.6, -0.12, 0.92),
                 L=(-0.75, 0.6, -0.12, 0.92), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=tiptoe(0.7)), ease="out",
          hold=0.3, tremble=1.3,
          fx=[FX("hero", shape="cage", anchor="feet", dist=20, size=60, strike=0.78, dur=3.6, color="main",
                 color2="second"),
              FX("charge", anchor="hands", size=3.2, dur=0.7, color="main")]),
        # SNAP: both hands clap down in front as the box slams shut on the web
        K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(24, 0, 0), R=(-0.55, -0.45, -0.7, 0.92),
                  L=(0.55, -0.45, -0.7, 0.92), feet=wide(1.5)), snap=0.25, hitstop=0.16, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("ring", anchor="feet", radius=60, width=4.0, dur=0.9, color="main"),
              FX("burst", anchor="front", dist=20, size=8.0, count=50, dur=1.2, color="main", motif="glyph"),
              FX("cracks", anchor="feet", radius=40, dur=2.0, color="second"),
              FX("flash", intensity=0.6, dur=0.25, color="main"),
              FX("shake", intensity=1.0, dur=0.7)]),
        # held low among the falling glyphs, then up into the splayed spider stance, fingers wiggling
        K(0.3, S(lt=(-32, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(-0.5, -0.5, -0.7, 0.9),
                 L=(0.5, -0.5, -0.7, 0.9), feet=wide(1.5)), hold=0.3,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="second", motif="glyph")]),
        K(0.35, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(0.8, -0.1, -0.55, 0.75),
                  L=(-0.8, -0.1, -0.55, 0.75), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.3)), ease="inout",
          hold=0.5, tremble=0.5),
    ], notes="Spins a 60-stud web, climbs a thread hand over hand, spins down it as the Story Spider, scuttles, claps the box shut."),
    strike=strike("circle", knock="back", power=15, at="VFX_Ultimate", radius=60),
    motion=rise("VFX_Lift", "VFX_Top", 12, hold=0.3),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening: Anansesem
AWAKEN = Clip([
    # down on both knees before Nyame and the sky court
    K(0.45, S(lt=(-6, 0, 0), lt_p=(0, -2.6, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.3, -0.75, -0.45, 0.7),
             L=(-0.3, -0.75, -0.55, 0.8), legs=SEIZA), ease="inout",
      fx=[FX("darken", intensity=0.55, dur=8.0),
          FX("rays", anchor="feet", radius=40, count=8, height=160, dur=2.2, color="main")]),
    # sitting back on his heels, a deep bow, hands forward on the floor
    K(0.5, S(lt=(-46, 0, 0), lt_p=(0, -2.6, 0), ut=(-16, 0, 0), head=(-6, 0, 0), R=(-0.1, -0.7, -0.7, 0.92),
             L=(0.1, -0.7, -0.7, 0.92), legs=SEIZA), ease="inout", hold=0.5,
      fx=[FX("burst", anchor="root", size=1.6, count=12, dur=1.2, color="second", motif="card")]),
    # upright on his heels, both hands raised to receive the box
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -2.6, 0), ut=(6, 0, 0), head=(-18, 0, 0), R=(-0.3, 0.55, -0.78, 0.88),
             L=(0.3, 0.55, -0.78, 0.88), rw=(30, 0, 0), lw=(30, 0, 0), legs=SEIZA), ease="inout", hold=0.4,
      tremble=0.7,
      fx=[FX("charge", anchor="hands", size=3.0, dur=0.8, color="second")]),
    # he flings it open: every story in the world pours out
    K(0.14, S(lt=(14, 0, 0), lt_p=(0, -2.6, 0), ut=(12, 0, 0), head=(-24, 0, 0), R=(0.75, 0.55, -0.25, 0.92),
              L=(-0.75, 0.55, -0.25, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), legs=SEIZA), snap=0.2,
      hitstop=0.08, mark="VFX_Windup",
      fx=[FX("burst", anchor="front", dist=2, size=5.0, count=45, dur=1.4, color="second", motif="card"),
          FX("burst", anchor="front", dist=2, size=3.0, count=24, dur=1.2, color="main", motif="star"),
          FX("flash", intensity=0.4, dur=0.2, color="second")]),
    # back onto his feet through a crouch
    K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.7, 0.2, -0.5, 0.8),
             L=(-0.7, 0.2, -0.5, 0.8), feet=squat(1.0)), ease="inout"),
    # he floats up in a cloak-spin, arms sweeping low and wide: the kente cloak of silk pages
    K(0.55, S(lt=(4, 0, 0), lt_p=(0, 2.6, 0), ut=(4, 0, 0), head=(-10, 0, 0), R=(0.85, -0.3, -0.3, 0.9),
              L=(-0.85, -0.3, 0.3, 0.9), feet=air(0.5, 0.5), air=True), spin=360, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=0, size=40, strike=0.1, dur=4.5,
             color="main", color2="second"),
          FX("ring", anchor="feet", radius=40, width=3.0, dur=1.0, color="main"),
          FX("cyclone", anchor="root", radius=12, height=14, dur=0.9, color="second"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # held in the air, arms spread, the ring of glyphs turning over his head
    K(0.4, S(lt=(8, 0, 0), lt_p=(0, 3.0, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.8, 0.45, -0.25, 0.9),
             L=(-0.8, 0.45, -0.25, 0.9), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=air(0.6, 0.3), air=True),
      ease="inout", hold=0.6,
      fx=[FX("ring", anchor="head", radius=7, width=1.0, dur=1.2, air=True, color="second"),
          FX("burst", anchor="head", size=2.0, count=16, dur=1.4, color="second", motif="glyph")]),
    # down, light as a spider on its line
    K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.8, -0.3, -0.45, 0.8),
             L=(-0.8, -0.3, -0.45, 0.8), feet=wide(1.3)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=16, width=1.4, dur=0.6, color="second")]),
    # the storyteller: one hand open by his face, the other sweeping out low, leaning in to the listeners
    K(0.4, S(lt=(-10, 20, 0), lt_p=(0, -0.4, 0), ut=(-6, 12, 0), head=(4, -16, 0), R=(-0.6, 0.6, -0.5, 0.72),
             rw=(-30, 0, 0), L=(-0.8, -0.35, -0.45, 0.9), lw=(-30, 0, 0), feet=lunge("L", 0.9)), ease="inout",
      hold=0.45,
      fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=1.0, color="second", motif="card")]),
    # "...and that is why": both hands spread wide, palms up, shoulders shrugging
    K(0.35, S(lt=(8, -10, 0), lt_p=(0, -0.3, 0), ut=(8, -6, 0), head=(-8, 10, 8), R=(0.75, 0.1, -0.6, 0.85),
              L=(-0.75, 0.1, -0.6, 0.85), rw=(40, 0, 0), lw=(40, 0, 0), feet=stand(0.6)), ease="inout", hold=0.45,
      fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=1.0, color="main", motif="star")]),
    # spider-ready: splayed low, elbows out, fingers wiggling
    K(0.35, tweak(SPIDER, lt_p=(0, -0.85, 0)), ease="inout", hold=0.5, tremble=0.5),
], notes="Kneels before Nyame, receives the box, flings it open, floats up in a cloak-spin, tells the tale, splays ready.")

KIT = Kit("Anansi", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="Spider trickster: splayed crouches, sly sneaking, every move a trick from the Ashanti tales.")
