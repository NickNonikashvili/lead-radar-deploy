"""Anansi (Fable Form, bare silk-wrapped hands): the spider who bought every story in the world by wit alone.

He is low, splayed and sly: knees wide, elbows out like spider legs, always about to giggle. v5: staged moves, contact
hitstop, sound cues, extras (plans/Anansi.json). Every clip is one of his tricks from the Ashanti tales:
  M1   tapped out like a talking drum: a two-palm drum slap from a spider crouch, a turned-side spider kick, a
       two-hand scoop that pops them up off the ground, and a spread-eagle pounce that splats a blob of gum.
  Z    Strings to Every Feast: silk spun between his fingers like a cat's cradle, three strings fanned out with both
       arms, crouched on them | recast: All Pull Together (he leans back, yanks with his whole body and claps as two
       heads bonk) | tail: he plucks one string like a kora. Hold: tied to the ground and slung 50 studs.
  X    Osebo's Covered Pit: two cartoon tiptoe sneak steps, the rolled leaf mat at his hip, a sidearm flick that lays
       it 30 studs off, he reaches for the sapling | recast: Let the Sapling Go (hauls it down, lets go with a hop,
       the snare pings up) | tail: points at the dangling catch laughing. Hold: the sapling whipped out as a lash.
  C    The Gum Doll and the Yam Bowl: kneeling, he pats a gum doll into shape, offers the yam bowl into its hands and
       hides behind it giggling | tail: peeking out. Outcome C_Pop: he springs up as it pops, tugs a foot stuck in
       the gum and laughs holding his belly. Hold: gummed himself, stiff as the doll.
  V    Shelter in My Calabash: the gourd whirled round his head with a full turn, wound low, slung high into the sky,
       "The rains have come!" mimed through cupped hands, the lid slapped on | tail: a little calabash shaken by his
       ear. Hold: plugged and hurled, it bursts in hornets.
  F    Nyame's Box of Stories: he spins a 60-stud web with both arms, leaps for a thread and climbs it hand over hand,
       spins down it splayed as the Story Spider | tail: splayed, fingers wiggling. Recast F_BoxSnap: he rises with
       arms flung wide under the giant box and claps it shut. F_Scuttle: the form's drum-beat scuttle.
  Awaken  Anansesem: kneeling low before Nyame, he rises on his knees to receive the box, flings it open (every
       story pours out), floats up in a cloak-spin, lands and tells the tale with both hands, then splays ready.
  Extras  Rafters (passive: the wall cling), StealStory and TellStory (overlays: the signature), C_Pop, F_BoxSnap,
       F_Scuttle.
"""
from powers_v4_lib import *  # noqa: F401,F403

KID = "anansi/"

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
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.1", sfx=[KID + "talking_drum"],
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
          snap=0.25, hitstop=0.12, hit=True, mark="Land", sfx=[KID + "gum_squelch"],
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
        K(0.18, S(lt=(-14, -10, 0), lt_p=(0, -0.7, 0), ut=(-8, -6, 0), head=(10, 0, 0), R=(-0.55, -0.05, -0.75, 0.7),
                  L=(0.55, 0.12, -0.75, 0.7), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.2)), sfx=[KID + "silk_spin"],
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, color="second"),
              FX("burst", anchor="hands", size=0.9, count=8, dur=0.4, color="main", motif="glyph")]),
        K(0.14, S(lt=(-14, 10, 0), lt_p=(0, -0.75, 0), ut=(-8, 6, 0), head=(10, 0, 0), R=(-0.55, 0.12, -0.75, 0.7),
                  L=(0.55, -0.05, -0.75, 0.7), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.2)), label="gather",
          hold=0.08, tremble=0.8),
        # the fan: both arms fling open and three strings fly 40 studs, tying to the first thing each touches
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.8, 0.15, -0.55, 0.92),
                  L=(-0.8, 0.15, -0.55, 0.92), rw=(-50, 0, 0), lw=(-50, 0, 0), feet=lunge("L", 1.2)),
          snap=0.2, hit=True, tier="Light", hold=0.06, sfx=[KID + "strings_fan"],
          fx=[FX("tether", anchor="hand_r", dist=40, width=0.9, dur=1.6, color="second"),
              FX("tether", anchor="hand_l", dist=40, width=0.9, dur=1.6, color="second"),
              FX("tether", anchor="hands", dist=40, width=1.1, dur=1.6, color="main"),
              FX("slash", anchor="root", radius=16, arc=170, tilt=0, spin=1, width=1.2, dur=0.3, color="second",
                 particles=True),
              FX("burst", anchor="hands", size=1.2, count=12, dur=0.5, color="main", motif="glyph")]),
        # crouched low with a taut string in each fist, grinning down them: the ready pose
        K(0.22, S(lt=(8, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), head=(-2, 0, 0), R=(-0.5, -0.15, -0.7, 0.65),
                  L=(0.5, -0.15, -0.7, 0.65), feet=lunge("L", 1.3)), ease="inout", hold=0.1),
        Cut("All Pull Together", window=1.5, reoffer=3.0,
            strike=strike("point", knock="pull", power=12, at="VFX_Grab", radius=17.5, centre=30),
            notes="Every village pulls at once: all three strings yank tied enemies 12 studs toward the middle and any "
                  "two who meet bonk heads for a 0.6 s stun (Payoff); a string tied to a wall flings him along it "
                  "instead. Skip it and the strings fall slack: no pull, the 20% refund."),
        # he digs his heels in and leans way back on the strings, fists at his chest, trembling
        K(0.14, S(lt=(26, 0, 0), lt_p=(0, -0.75, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(-0.6, -0.3, -0.6, 0.6),
                  L=(0.6, -0.3, -0.6, 0.6), feet=lunge("L", 1.5)), ease="in", hold=0.1, tremble=1.8,
          fx=[FX("tether", anchor="hands", dist=40, width=1.4, dur=0.4, color="second"),
              FX("charge", anchor="hands", size=2.6, dur=0.3, color="main")]),
        # the YANK: a whole-body heave to the right that hops him off his feet, fists ripped back past his hip
        K(0.1, S(lt=(24, -58, 0), lt_p=(0, 0.55, 0), ut=(14, -30, 0), head=(-4, 44, 0), R=(0.6, -0.55, 0.6, 0.9),
                 L=(0.35, -0.55, 0.5, 0.88), feet=air(0.8, 0.5), air=True), snap=0.2, hit=True, tier="Medium",
          mark="VFX_Grab", sfx=[KID + "strings_yank"],
          fx=[FX("tether", anchor="hands", dist=30, width=1.6, dur=0.5, hand=True, color="main"),
              FX("burst", anchor="front", dist=30, size=3.0, count=24, dur=0.7, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=30, radius=17, width=1.4, dur=0.6, color="second"),
              FX("shake", intensity=0.45, dur=0.3)]),
        # BONK: he claps his hands together at his chest as two heads meet (the stun)
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(-0.9, 0.0, -0.42, 0.84),
                  L=(0.9, 0.0, -0.42, 0.84), feet=stand(0.4)), snap=0.15, hit=True, tier="Heavy", payoff=True,
          hold=0.06, sfx=[KID + "bonk"],
          fx=[FX("burst", anchor="front", dist=30, size=3.4, count=26, dur=0.7, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=30, radius=8, width=1.0, dur=0.5, air=True, color="second"),
              FX("burst", anchor="hands", size=1.0, count=8, dur=0.4, color="second", motif="star")]),
        K(0.16, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(-0.7, -0.1, -0.5, 0.8),
                  L=(0.7, -0.1, -0.5, 0.8), feet=stand(0.5)), ease="inout", hold=0.06),
        Tail("He plucks one string like a kora, head cocked to hear it hum."),
        K(0.3, S(lt=(4, 14, 6), lt_p=(0, -0.3, 0), ut=(4, 10, 0), head=(-4, -10, 14), L=(-0.35, 0.8, -0.45, 0.9),
                 R=(-0.6, -0.3, -0.6, 0.7), rw=(-30, 0, 0), feet=stand(0.55)), ease="inout", hold=0.55,
          sfx=[KID + "kora_pluck"],
          fx=[FX("tether", anchor="hand_l", dist=14, width=0.7, dur=0.6, color="second"),
              FX("burst", anchor="hand_r", size=0.9, count=8, dur=0.8, color="main", motif="glyph")]),
    ], notes="Cat's-cradle silk, three strings fanned 40 studs at 0.59 s, crouched on them (stage 1, 0.97 s); "
             "recast: All Pull Together (leans back, yanks, claps as two heads bonk); tail: plucks a string."),
    # the hold: the strings tied to the ground round him, drawn back like a slingshot, and he flings himself 50 studs
    release=Clip([
        K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(0.7, -0.7, -0.2, 0.9),
                  L=(-0.7, -0.7, -0.2, 0.9), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=wide(1.4)), snap=0.1,
          sfx=[KID + "strings_fan"],
          fx=[FX("tether", anchor="hand_r", dist=6, width=1.0, dur=1.0, color="second"),
              FX("tether", anchor="hand_l", dist=6, width=1.0, dur=1.0, color="second"),
              FX("ring", anchor="feet", radius=6, width=1.0, dur=0.6, color="main")]),
        # drawn back like a slingshot, leaning far back, heels dug in
        K(0.3, S(lt=(30, 0, 0), lt_p=(0, -0.9, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.5, -0.5, 0.3, 0.75),
                 L=(-0.5, -0.5, 0.3, 0.75), feet=lunge("L", 1.7)), ease="inout", hold=0.15, tremble=1.8,
          fx=[FX("charge", anchor="root", size=2.8, dur=0.45, color="main")]),
        # LET GO: he is flung 50 studs, limbs streaming, a silk line paying out behind him
        K(0.12, S(lt=(-60, 0, 0), lt_p=(0, 1.4, 0), ut=(-10, 0, 0), head=(40, 0, 0), R=(0.3, 0.2, -1, 0.9),
                  L=(-0.3, 0.2, -1, 0.9), legs=DIVE_AIR, air=True), snap=0.2, mark="VFX_Dash",
          sfx=[KID + "strings_yank"],
          fx=[FX("trail", anchor="root", dur=0.6, width=2.4, afterimages=5, color="second"),
              FX("tether", anchor="root", dist=50, width=0.8, dur=6.0, color="main")]),
        K(0.3, S(lt=(-50, 0, 0), lt_p=(0, 1.0, 0), ut=(-8, 0, 0), head=(36, 0, 0), R=(0.85, 0.3, -0.4, 0.9),
                 L=(-0.85, 0.3, -0.4, 0.9), legs=STAR_AIR, air=True)),
        # down 50 studs off, splayed; the silk line stays strung behind him for 6 s
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.1, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.9, -0.4, -0.2, 0.9),
                  L=(-0.9, -0.4, -0.2, 0.9), rw=(40, 0, 0), lw=(40, 0, 0), feet=squat(1.4)), ease="in",
          mark="Land", hit=(0.0, 0.05), tier="Light",
          fx=[FX("ring", anchor="feet", radius=10, width=1.4, dur=0.5, color="main"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.6, color="second", motif="glyph")]),
        K(0.3, tweak(SPIDER, lt_p=(0, -0.85, 0)), ease="inout", hold=0.4, tremble=0.5),
    ], notes="Hold: the three strings tied to the ground round him, drawn back like a slingshot, then he is flung 50 "
             "studs, leaving a silk line he can run along for 6 s."),
    strike=strike("cone", knock="none", power=4, reach=40, angle=60),
    release_strike=strike("circle", knock="none", power=0, radius=6, damage=False),
    release_motion=leap("VFX_Dash", "Land", 50, 8),
    hold_fx=[FX("ring", anchor="feet", radius=14, dur=0.4, width=0.9, loop=True, color="second"),
             FX("tether", anchor="hands", dist=20, width=1.0, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== X: Osebo's Covered Pit
X = Move(
    tap=Clip([
        # cartoon sneak: on tiptoe, right knee high, paws up, peering left
        K(0.16, S(lt=(-18, 10, 0), lt_p=(0, -0.35, 0), ut=(-10, 6, 0), head=(6, 30, 0), R=(0.35, 0.05, -0.65, 0.55),
                  L=(-0.35, 0.05, -0.65, 0.55), rw=(60, 0, 0), lw=(60, 0, 0), feet=one_leg("L", 1.1)),
          ease="inout", hold=0.04, sfx=[KID + "sneak_step"]),
        # ...left knee high, peering right
        K(0.16, S(lt=(-18, -10, 0), lt_p=(0, -0.35, 0), ut=(-10, -6, 0), head=(6, -30, 0),
                  R=(0.35, 0.05, -0.65, 0.55), L=(-0.35, 0.05, -0.65, 0.55), rw=(60, 0, 0), lw=(60, 0, 0),
                  feet=one_leg("R", 1.1)), ease="inout", hold=0.04, sfx=[KID + "sneak_step"]),
        # down on one knee, the rolled leaf mat at his right hip in both hands, trembling to throw
        K(0.14, S(lt=(-16, -30, 0), lt_p=(0, -1.0, 0), ut=(-8, -20, 0), head=(10, 24, 0), R=(0.5, -0.78, 0.2, 0.8),
                  L=(0.75, -0.6, -0.25, 0.85), feet=kneel("R")), label="gather", hold=0.1, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.4, dur=0.3, color="main"),
              FX("burst", anchor="hands", size=1.0, count=10, dur=0.4, color="second", motif="leaf")]),
        # the flick: a sidearm sweep from the hip, rising into a long lunge, the mat sails 30 studs off
        K(0.1, S(lt=(-14, 26, 0), lt_p=(0, -0.55, 0), ut=(-6, 18, 0), head=(6, -14, 0), R=(-0.3, 0.0, -0.95, 0.92),
                 rw=(-40, 0, 0), L=(-0.7, -0.3, 0.5, 0.85), feet=lunge("L", 1.4)), snap=0.2,
          mark="Release", sfx=[KID + "leaf_mat"],
          fx=[FX("projectile", anchor="hand_r", size=3.2, range=30, speed=90, lob=True, trail=True, impact=True,
                 color="main", motif="leaf"),
              FX("slash", anchor="root", radius=10, arc=170, tilt=4, spin=1, width=1.1, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.45, color="main", motif="leaf")]),
        # the mat settles over a hole (the pit arms, hidden for 10 s); up on his toes he reaches for the bent sapling
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(-20, 0, 0), R=(0.22, 0.82, -0.45, 0.92),
                 L=(-0.22, 0.82, -0.45, 0.92), feet=tiptoe(0.5)), ease="inout", hold=0.1, hit=(0.03, 0.08),
          tier="Light",
          fx=[FX("zone", anchor="front", dist=30, radius=12, dur=10.0, runes=True, color="main", delay=0.03),
              FX("burst", anchor="front", dist=30, size=2.6, count=18, dur=0.9, color="second", motif="leaf",
                 delay=0.03)]),
        Cut("Let the Sapling Go", window=0.8,
            strike=strike("circle", knock="up", power=8, radius=12, centre=30),
            notes="Don't wait for a step: he hauls the sapling down and lets go, and the snare pings up at the pit "
                  "now, hanging anyone already over the mat upside down for 0.6 s (Payoff). The pit is spent. Skip "
                  "it and the pit stays hidden 10 s for the full 1.0 s hang and +15%."),
        # he hauls the sapling down to his hip, squatting, straining
        K(0.14, S(lt=(-24, -20, 0), lt_p=(0, -1.0, 0), ut=(-10, -14, 0), head=(14, 20, 0), R=(0.4, -0.8, 0.3, 0.82),
                  L=(0.4, -0.72, -0.2, 0.8), feet=squat(1.1)), ease="in", hold=0.1, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.0, dur=0.25, color="second")]),
        # lets go with a hop back, hands flung up: the snare pings up at the pit
        K(0.1, S(lt=(16, 0, 0), lt_p=(0, 0.9, 0), ut=(10, 0, 0), head=(-16, 0, 0), R=(0.6, 0.7, 0.25, 0.9),
                 L=(-0.6, 0.7, 0.25, 0.9), feet=air(0.7, 0.6), air=True), snap=0.15, hit=True, tier="Medium",
          payoff=True, sfx=[KID + "sapling_ping"],
          fx=[FX("pillar", anchor="front", dist=30, radius=3, height=30, dur=0.6, color="main"),
              FX("burst", anchor="front", dist=30, size=3.4, count=24, dur=0.8, color="second", motif="leaf"),
              FX("ring", anchor="front", dist=30, radius=12, width=1.2, dur=0.5, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.6, -0.4, -0.5, 0.8),
                  L=(-0.6, -0.4, -0.5, 0.8), feet=wide(1.0)), ease="in", mark="Land", hold=0.06),
        Tail("He points at the catch spinning upside down, rocking back with laughter."),
        K(0.3, S(lt=(12, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-18, 0, 0), L=(-0.25, 0.4, -0.88, 0.92),
                 R=(-0.55, -0.5, -0.55, 0.72), feet=stand(0.6)), ease="inout", hold=0.55, tremble=0.6,
          sfx=[KID + "giggle"],
          fx=[FX("burst", anchor="front", dist=30, size=2.0, count=12, dur=1.4, color="main", motif="star")]),
    ], notes="Two quick tiptoe sneak steps, the leaf mat flicked 30 studs off (0.81 s), the pit arms as he reaches "
             "for the sapling (stage 1, 1.21 s); recast: Let the Sapling Go (hauls it down, lets go, the snare pings "
             "up now); tail: points at the catch, laughing."),
    # the hold: no pit: the bent sapling whipped straight out, a 25-stud lash that snares the first one hit
    release=Clip([
        K(0.12, S(lt=(10, -30, 0), lt_p=(0, -0.5, 0), ut=(8, -20, 0), head=(-6, 20, 0), R=(0.5, 0.75, 0.45, 0.9),
                  L=(-0.5, 0.1, -0.7, 0.85), feet=lunge("L", 1.1)), ease="inout", hold=0.12, tremble=1.6,
          fx=[FX("charge", anchor="hand_r", size=2.2, dur=0.24, color="main")]),
        K(0.1, S(lt=(-18, 20, 0), lt_p=(0, -0.6, 0), ut=(-8, 16, 0), head=(8, -12, 0), R=(-0.1, 0.05, -1, 0.95),
                 L=(-0.6, -0.4, 0.3, 0.85), feet=lunge("L", 1.6)), snap=0.2, hit=True, tier="Medium",
          sfx=[KID + "sapling_ping"],
          fx=[FX("beam", anchor="hand_r", length=25, width=0.7, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=25, size=2.4, count=18, dur=0.7, color="second", motif="leaf")]),
        # the arm yanked up high: the catch hoisted upside down in the snare
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-16, 0, 0), R=(0.2, 0.95, -0.1, 0.92),
                  L=(-0.6, -0.4, -0.4, 0.8), feet=stand(0.6)), ease="out",
          fx=[FX("pillar", anchor="front", dist=25, radius=3, height=12, dur=0.8, color="main")]),
        K(0.3, S(lt=(16, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(-0.55, -0.6, -0.45, 0.68),
                 L=(0.55, -0.6, -0.45, 0.68), feet=stand(0.6)), ease="inout", hold=0.45, tremble=0.6,
          sfx=[KID + "giggle"]),
    ], notes="Hold: no pit: the bent sapling whipped straight out, a 25-stud lash (0.3 s windup) that hoists the "
             "first enemy hit upside down for 0.8 s; he yanks his arm up and laughs."),
    strike=strike("circle", knock="none", power=0, radius=12, centre=30, damage=False),
    release_strike=strike("line", knock="up", power=8, reach=25, width=4),
    hold_fx=[FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="feet", radius=10, dur=0.4, width=0.8, loop=True, color="second")],
)

# =========================================================================================== C: The Gum Doll
C = Move(
    tap=Clip([
        # kneeling, he pats a gum doll into shape with both hands, one high, one low
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(-0.25, -0.55, -0.8, 0.9),
                  L=(0.25, -0.3, -0.8, 0.85), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=kneel("L")),
          sfx=[SFX(KID + "doll_set", delay=-0.14)],
          fx=[FX("summon", anchor="front", dist=8, count=1, size=4, dur=8.0, color="main", delay=-0.14),
              FX("burst", anchor="hands", size=1.0, count=10, dur=0.5, color="main", motif="glyph")]),
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(18, 0, 0), R=(-0.25, -0.3, -0.8, 0.85),
                  L=(0.25, -0.55, -0.8, 0.9), rw=(-40, 0, 0), lw=(-40, 0, 0), feet=kneel("L")), snap=0.1),
        # up, and the yam bowl set in its hands with a little bow: the doll is live
        K(0.2, S(lt=(-20, 0, 0), lt_p=(0, -0.4, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(-0.3, -0.15, -0.9, 0.9),
                 L=(0.3, -0.15, -0.9, 0.9), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.5)), ease="inout",
          hit=True, tier="Light", hold=0.08,
          fx=[FX("burst", anchor="front", dist=8, size=1.2, count=10, dur=1.0, color="core", motif="smoke"),
              FX("ring", anchor="front", dist=8, radius=4, width=0.8, dur=0.6, color="main")]),
        # he ducks behind it, small, arms over his head, peeking out and shaking with giggles
        K(0.2, S(lt=(-30, 30, 0), lt_p=(0, -1.1, 0), ut=(-14, 20, 0), head=(20, -30, 0), R=(-0.3, 0.75, -0.4, 0.6),
                 L=(0.1, 0.75, -0.45, 0.62), feet=squat(0.7)), label="gather", hold=0.2, tremble=1.0,
          sfx=[KID + "giggle"],
          fx=[FX("charge", anchor="root", size=2.0, dur=0.3, color="main"),
              FX("aura", anchor="root", size=1.6, dur=0.8, color="main")]),
        Tail("He peeks out from behind it, fingers wiggling at whoever comes near."),
        K(0.3, S(lt=(-20, -20, 0), lt_p=(0, -0.85, 0), ut=(-8, -14, 0), head=(10, 24, 10), R=(0.4, 0.3, -0.6, 0.7),
                 rw=(30, 0, 0), L=(0.1, 0.7, -0.4, 0.6), feet=squat(0.8)), ease="inout", hold=0.5, tremble=0.6),
    ], notes="Pats a gum doll into shape, offers the yam bowl into its hands (the doll is live, 0.53 s), hides behind "
             "it giggling (stage 1, 1.01 s); tail: peeking out. Outcome C_Pop when something touches it."),
    # the hold: he coats himself in gum and stands stiff as the doll for 1.2 s
    release=Clip([
        K(0.14, S(lt=(-6, 10, 0), lt_p=(0, -0.5, 0), ut=(-4, 8, 0), head=(10, -10, 0), R=(0.0, 0.1, -0.6, 0.6),
                  L=(0.1, 0.15, -0.7, 0.85), feet=wide(1.0)), snap=0.1, sfx=[KID + "gum_squelch"],
          fx=[FX("burst", anchor="hands", size=1.2, count=12, dur=0.5, color="main", motif="glyph")]),
        K(0.12, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(-0.25, 0.1, -0.35, 0.45),
                  L=(0.25, 0.1, -0.35, 0.45), feet=wide(0.9)), snap=0.1,
          fx=[FX("aura", anchor="root", size=1.8, dur=1.6, color="main")]),
        # stiff as the doll, feet together, holding an invisible yam bowl out, grinning: the next hit sticks
        K(0.2, S(lt=(0, 0, 0), lt_p=(0, -0.1, 0), ut=(0, 0, 0), head=(-6, 0, 0), R=(-0.3, -0.15, -0.9, 0.9),
                 L=(0.3, -0.15, -0.9, 0.9), rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.35)), ease="out", hold=0.8,
          hit=(0.0, 0.6), tier="Light", sfx=[KID + "doll_set"],
          fx=[FX("shield", anchor="root", radius=5, dur=1.2, color="main"),
              FX("burst", anchor="root", size=2.0, count=16, dur=1.2, color="core", motif="glyph")]),
        K(0.3, tweak(SPIDER, lt_p=(0, -0.85, 0)), ease="inout", hold=0.3),
    ], notes="Hold: he slaps gum on his arms and chest and stands stiff as the doll for 1.2 s; the next enemy move "
             "that hits him sticks (half damage, its Story stolen onto C, the attacker glued 1.0 s)."),
    strike=strike("circle", knock="none", power=0, radius=6, centre=8, damage=False),
    release_strike=strike("circle", knock="none", power=0, radius=4, damage=False),
    hold_fx=[FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main"),
             FX("shield", anchor="root", radius=6, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: Shelter in My Calabash
V = Move(
    tap=Clip([
        # the gourd whirled round his head, his whole body turning under it
        K(0.14, S(lt=(4, 30, 0), lt_p=(0, -0.4, 0), ut=(6, 20, 0), head=(-10, 0, 0), R=(0.2, 0.85, -0.45, 0.9),
                  L=(-0.7, -0.3, -0.45, 0.8), feet=wide(0.9)), sfx=[KID + "gourd_whirl"],
          fx=[FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.4, color="main", motif="drop")]),
        K(0.3, S(lt=(4, 30, 0), lt_p=(0, -0.45, 0), ut=(6, 20, 0), head=(-10, 0, 0), R=(0.35, 0.82, 0.3, 0.9),
                 L=(-0.7, -0.3, -0.45, 0.8), feet=wide(0.9)), spin=360,
          fx=[FX("ring", anchor="hand_r", radius=6, width=0.9, dur=0.4, color="main", delay=-0.2),
              FX("trail", anchor="root", dur=0.3, width=2.0, afterimages=2, color="second", delay=-0.2)]),
        # wound low, the gourd swung back behind his right hip, the left hand pointing at the sky
        K(0.14, S(lt=(-10, -34, 0), lt_p=(0, -0.85, 0), ut=(-4, -22, 0), head=(-14, 26, 0), R=(0.45, -0.55, 0.65, 0.9),
                  L=(-0.3, 0.55, -0.75, 0.9), feet=lunge("L", 1.3)), label="gather", hold=0.1, tremble=1.5,
          fx=[FX("charge", anchor="hand_r", size=2.6, dur=0.3, color="main"),
              FX("ring", anchor="feet", radius=10, width=0.9, dur=0.4, color="second")]),
        # slung underarm high into the sky, up onto one foot, the right arm high in front
        K(0.1, S(lt=(10, 20, 0), lt_p=(0, -0.1, 0), ut=(10, 14, 0), head=(-24, 0, 0), R=(-0.1, 0.75, -0.65, 0.92),
                 L=(-0.55, -0.4, 0.6, 0.85), feet=one_leg("L", 0.8)), snap=0.2, mark="Release",
          fx=[FX("projectile", anchor="hand_r", size=3.6, range=40, speed=90, lob=True, trail=True, impact=True,
                 color="main", motif="drop"),
              FX("slash", anchor="root", radius=9, arc=160, tilt=80, spin=-1, width=1.0, dur=0.25, color="second"),
              FX("burst", anchor="hand_r", size=1.2, count=12, dur=0.45, color="main", motif="drop")]),
        # "The rains have come!": hands cupped round his mouth (mimed), looking up at the gathering cloud
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.35, 0), ut=(10, 0, 0), head=(-20, 0, 0), R=(-0.74, 0.42, -0.53, 0.76),
                 L=(0.74, 0.42, -0.53, 0.76), feet=stand(0.55)), hold=0.08,
          sfx=[SFX(KID + "rain_fall", delay=0.24)],
          fx=[FX("darken", intensity=0.4, dur=5.0)]),
        # the lid slapped on as the gourd lands: the 30-stud shower falls and the golden hornets loose
        K(0.1, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(0.3, -0.55, -0.75, 0.82),
                 R=(-0.3, -0.35, -0.85, 0.85), rw=(-30, 0, 0), feet=wide(1.0)), snap=0.15, hit=True, tier="Medium",
          sfx=[KID + "lid_slap"],
          fx=[FX("zone", anchor="front", dist=40, radius=30, dur=5.0, color="main"),
              FX("meteor", anchor="front", dist=40, radius=30, count=14, size=3, dur=1.2, color="main", motif="drop"),
              FX("burst", anchor="front", dist=40, size=4.0, count=30, dur=1.0, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=40, radius=30, width=1.4, dur=0.6, color="second"),
              FX("burst", anchor="hands", size=1.0, count=8, dur=0.4, color="main", motif="drop")]),
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(10, 0, 0), L=(0.3, -0.5, -0.7, 0.8),
                  R=(-0.3, -0.4, -0.75, 0.8), rw=(-20, 0, 0), feet=wide(1.0)), ease="inout", hold=0.04),
        Tail("He lifts a little calabash from his hip to his ear and shakes it, grinning at the buzz."),
        K(0.3, S(lt=(6, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, 6), head=(0, -10, -18), R=(-0.72, 0.66, -0.15, 0.62),
                 L=(-0.3, -0.9, 0.1, 0.85), feet=stand(0.5)), ease="inout", hold=0.6, tremble=0.9,
          sfx=[KID + "hornet_buzz"],
          fx=[FX("burst", anchor="hand_r", size=0.9, count=10, dur=1.2, color="accent", motif="spark")]),
        # the little calabash tucked back at his hip
        K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), head=(-4, 0, 0), R=(0.45, -0.55, -0.3, 0.75),
                  L=(-0.3, -0.9, 0.1, 0.85), feet=stand(0.5)), ease="inout"),
    ], notes="The gourd whirled overhead with a full turn, slung 40 studs into the sky (0.85 s), the rain call, the lid "
             "slapped on as the shower falls and the hornets loose (1.30 s) (stage 1, 1.46 s); tail: a little "
             "calabash shaken by his ear."),
    # the hold: the calabash plugged and hurled 35 studs: it bursts in a cloud of hornets telling every Story at once
    release=Clip([
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(16, 0, 0), L=(0.3, -0.55, -0.75, 0.82),
                  R=(-0.3, -0.35, -0.85, 0.85), rw=(-30, 0, 0), feet=wide(1.0)), snap=0.15, sfx=[KID + "lid_slap"],
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.4, color="main", motif="drop")]),
        K(0.22, S(lt=(6, 0, 8), lt_p=(0, -0.3, 0), ut=(4, 0, 6), head=(0, -10, -18), R=(-0.72, 0.66, -0.15, 0.62),
                  L=(-0.3, -0.9, 0.1, 0.85), feet=stand(0.5)), ease="inout", hold=0.12, tremble=1.2,
          sfx=[KID + "hornet_buzz"],
          fx=[FX("burst", anchor="hand_r", size=1.0, count=12, dur=0.6, color="accent", motif="spark")]),
        K(0.14, S(lt=(14, -20, 0), lt_p=(0, -0.45, 0), ut=(10, -14, 0), head=(-6, 16, 0), R=(0.45, 0.85, 0.45, 0.9),
                  L=(-0.2, 0.4, -0.9, 0.9), feet=lunge("L", 1.3)), ease="inout"),
        K(0.1, S(lt=(-24, 16, 0), lt_p=(0, -0.7, 0), ut=(-10, 10, 0), head=(14, -10, 0), R=(-0.1, 0.1, -1, 0.95),
                 L=(-0.6, -0.5, 0.35, 0.85), feet=lunge("L", 1.7)), snap=0.2, mark="Release",
          sfx=[KID + "gourd_whirl"],
          fx=[FX("projectile", anchor="hand_r", size=3.6, range=35, speed=100, trail=True, impact=True,
                 color="accent", motif="drop")]),
        # it bursts 35 studs off: an 18-stud cloud of hornets, every held Story told at once
        K(0.35, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.2, -0.2, -0.95, 0.9),
                  L=(-0.5, -0.4, -0.4, 0.8), feet=lunge("L", 1.4)), ease="out", hit=True, tier="Heavy", payoff=True,
          sfx=[KID + "calabash_burst"],
          fx=[FX("burst", anchor="front", dist=35, size=6.0, count=44, dur=1.2, color="accent", motif="spark"),
              FX("burst", anchor="front", dist=35, size=4.0, count=20, dur=1.4, color="second", motif="card"),
              FX("ring", anchor="front", dist=35, radius=18, width=2.4, dur=0.7, color="main"),
              FX("shake", intensity=0.5, dur=0.35)]),
        K(0.3, S(lt=(16, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(-0.55, -0.6, -0.45, 0.68),
                 L=(0.55, -0.6, -0.45, 0.68), feet=stand(0.6)), ease="inout", hold=0.4, tremble=0.6,
          sfx=[KID + "giggle"]),
    ], notes="Hold: the lid slapped on, the calabash shaken by his ear, then hurled 35 studs: it bursts in an 18-stud "
             "cloud of hornets (knockback 10) and tells every Story he holds at half strength."),
    strike=strike("circle", knock="none", power=6, radius=30, centre=40),
    release_strike=strike("circle", knock="back", power=10, radius=18, centre=35),
    hold_fx=[FX("zone", anchor="front", dist=35, radius=18, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== F: Nyame's Box of Stories
F = Move(
    tap=Clip([
        # spider crouch: both arms sweep out wide, spinning the 60-stud web
        K(0.24, S(lt=(-20, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(14, 0, 0), R=(0.85, -0.35, -0.4, 0.85),
                  L=(-0.85, -0.35, -0.4, 0.85), feet=wide(1.4)), sfx=[SFX(KID + "web_spin", delay=-0.2)],
          fx=[FX("darken", intensity=0.6, dur=4.0, delay=-0.2),
              FX("field", anchor="feet", radius=60, dur=2.4, color="second", delay=-0.2)]),
        K(0.24, S(lt=(-12, 0, 0), lt_p=(0, -0.8, 0), ut=(2, 0, 0), head=(6, 0, 0), R=(0.6, 0.55, -0.55, 0.88),
                  L=(-0.6, 0.55, -0.55, 0.88), feet=wide(1.4)), hold=0.08, hit=True, tier="Light",
          fx=[FX("ring", anchor="feet", radius=60, width=2.0, dur=1.0, color="second"),
              FX("burst", anchor="hands", size=1.6, count=14, dur=0.6, color="main", motif="glyph")]),
        # a leap: he catches the thread overhead
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, 1.6, 0), ut=(4, 0, 0), head=(-20, 0, 0), R=(-0.15, 0.88, -0.45, 0.92),
                  L=(0.1, 0.88, -0.45, 0.92), feet=air(0.4, 0.5), air=True), snap=0.15, mark="VFX_Lift",
          fx=[FX("pillar", anchor="feet", radius=2.5, height=60, dur=0.8, color="second"),
              FX("burst", anchor="hands", size=1.4, count=12, dur=0.5, color="main", motif="glyph")]),
        # hand over hand up the thread, knees tucked
        K(0.2, S(lt=(-6, 8, 0), lt_p=(0, 2.4, 0), ut=(-4, 6, 0), head=(-14, 0, 0), R=(-0.15, 0.88, -0.45, 0.92),
                 L=(0.85, 0.2, -0.5, 0.75), legs=TUCK, air=True), hold=0.04),
        K(0.2, S(lt=(-6, -8, 0), lt_p=(0, 3.1, 0), ut=(-4, -6, 0), head=(-14, 0, 0), R=(-0.85, 0.2, -0.5, 0.75),
                 L=(0.15, 0.88, -0.45, 0.92), legs=TUCK, air=True), hold=0.04),
        K(0.2, S(lt=(-6, 8, 0), lt_p=(0, 3.7, 0), ut=(-4, 6, 0), head=(-20, 0, 0), R=(-0.15, 0.88, -0.45, 0.92),
                 L=(0.85, 0.2, -0.5, 0.75), legs=TUCK, air=True), mark="VFX_Top", hold=0.08,
          fx=[FX("burst", anchor="root", size=2.4, count=18, dur=0.7, color="second", motif="glyph")]),
        # he lets go and spins down his thread, every limb splayed: the Story Spider
        K(0.36, S(lt=(-8, 0, 0), lt_p=(0, 1.8, 0), ut=(-4, 0, 0), head=(14, 0, 0), R=(0.85, 0.3, -0.3, 0.9),
                  L=(-0.85, 0.3, -0.3, 0.9), rw=(40, 0, 0), lw=(40, 0, 0), feet=air(1.1, 0.5), air=True), spin=720,
          ease="in", mark=["ModelSwap", "IFrameStart"],
          fx=[FX("burst", anchor="root", size=5.0, count=36, dur=0.9, color="main", motif="glyph"),
              FX("flash", intensity=0.45, dur=0.2, color="second"),
              FX("aura", anchor="root", size=2.4, dur=14.0, persist=True, color="second")]),
        # lands huge and splayed, every limb out like a spider's leg, on the talking drum's beat
        K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.2, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.9, -0.4, -0.2, 0.9),
                  L=(-0.9, -0.4, -0.2, 0.9), rw=(40, 0, 0), lw=(40, 0, 0), feet=squat(1.4)), ease="in",
          snap=0.2, hit=True, tier="Medium", mark=["Land", "IFrameEnd"], sfx=[KID + "talking_drum"],
          fx=[FX("ring", anchor="feet", radius=30, width=2.4, dur=0.7, color="main"),
              FX("debris", anchor="feet", count=16, size=1.8, dur=1.0),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.3, S(lt=(-20, 0, 0), lt_p=(0, -0.95, 0), ut=(-6, 0, 0), head=(16, 0, 0), R=(0.85, -0.15, -0.45, 0.8),
                 L=(-0.85, -0.15, -0.45, 0.8), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.4)), ease="inout",
          hold=0.1),
        Tail("Up into the splayed spider stance, elbows out, fingers wiggling: the 14 s form begins."),
        K(0.35, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(0.8, -0.1, -0.55, 0.75),
                  L=(-0.8, -0.1, -0.55, 0.75), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.3)), ease="inout",
          hold=0.5, tremble=0.5),
    ], notes="Spins a 60-stud web (it catches everyone inside at 0.56 s), leaps for a thread and climbs it, spins down "
             "it as the Story Spider and lands splayed (2.08 s) (stage 1, 2.48 s). The box snap is the F recast "
             "(F_BoxSnap); the form's movement is F_Scuttle."),
    strike=strike("circle", knock="none", power=0, radius=60, damage=False),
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
      hitstop=0.08, mark="VFX_Windup", sfx=[KID + "tell_story"],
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
             L=(-0.8, -0.3, -0.45, 0.8), feet=wide(1.3)), ease="in", mark="Land", sfx=[KID + "talking_drum"],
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

# =========================================================================================== v5 extras
# The passive, Up in the Rafters: he springs up and splays onto a wall or ceiling, peeking down, giggling.
RAFTERS = Extra("Rafters", Clip([
    K(0.12, S(lt=(-30, 0, 0), lt_p=(0, -1.05, 0), ut=(-10, 0, 0), head=(24, 0, 0), R=(0.5, -0.6, 0.6, 0.85),
              L=(-0.5, -0.6, 0.6, 0.85), feet=squat(1.2)), ease="inout"),
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-20, 0, 0), R=(0.45, 0.85, -0.3, 0.95),
              L=(-0.45, 0.85, -0.3, 0.95), feet=air(0.5, 0.6), air=True), ease="out", mark="VFX_Jump"),
    # splat: every limb spread on the wall, knees out, fingers gripping
    K(0.12, S(lt=(-30, 0, 0), lt_p=(0, 2.0, 0), ut=(-10, 0, 0), head=(30, 0, 0), R=(0.85, 0.5, -0.4, 0.92),
              L=(-0.85, 0.5, -0.4, 0.92), rw=(40, 0, 0), lw=(40, 0, 0), legs=STAR_AIR, air=True), snap=0.15,
      sfx=[KID + "cling"],
      fx=[FX("burst", anchor="root", size=2.0, count=16, dur=0.6, color="second", motif="glyph"),
          FX("ring", anchor="root", radius=5, width=0.8, dur=0.4, color="main")]),
    # he peeks back down over his shoulder, one hand wiggling its fingers
    K(0.3, S(lt=(-26, 10, 0), lt_p=(0, 2.0, 0), ut=(-8, 14, 0), head=(36, -30, 10), R=(0.85, 0.5, -0.4, 0.92),
             L=(-0.6, -0.1, -0.6, 0.8), lw=(40, 0, 0), legs=STAR_AIR, air=True), ease="inout", hold=0.45,
      tremble=0.6),
], end_rest=False, notes="Up in the Rafters (passive): he coils, springs and splats onto the wall or ceiling with "
                         "every limb spread, then peeks back down, fingers wiggling."), role="passive")

# The signature's body tell: a Story stolen (upper body, over running): he snatches a glowing page out of the air and
# tucks it over his shoulder onto his back with the others, rubbing his hands.
STEAL_STORY = Extra("StealStory", Clip([
    K(0.1, S(lt=(-4, -10, 0), ut=(-2, -8, 0), head=(-6, 8, 0), R=(0.2, 0.5, -0.95, 0.95), rw=(-20, 0, 0),
             L=(-0.6, -0.2, -0.5, 0.75), feet=stand(0.55)), snap=0.15, sfx=[KID + "steal_page"],
      fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.5, color="second", motif="card"),
          FX("flash", intensity=0.15, dur=0.08, color="core")]),
    K(0.2, S(lt=(4, 10, 0), ut=(4, 10, 0), head=(0, 20, 0), R=(0.3, 0.7, 0.4, 0.6), L=(-0.6, -0.2, -0.5, 0.75),
             feet=stand(0.55)), ease="inout", hold=0.08,
      fx=[FX("burst", anchor="root", size=1.4, count=10, dur=0.6, color="main", motif="glyph")]),
    K(0.25, S(lt=(-6, 0, 0), ut=(-4, 0, 0), head=(10, 0, 0), R=(-0.1, 0.0, -0.5, 0.45), L=(0.1, 0.0, -0.5, 0.45),
              rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.55)), ease="inout", hold=0.2, tremble=1.0),
], mask="upper", notes="A Story stolen (upper body): he snatches a glowing page out of the air, tucks it over his "
                       "shoulder onto his back with the others and rubs his hands together."), role="overlay")

# Telling a stolen Story (upper body): a page plucked from his back, flicked open and flung like a card; the stolen
# move then plays out in violet silk and gold thread.
TELL_STORY = Extra("TellStory", Clip([
    K(0.12, S(lt=(4, 8, 0), ut=(2, 8, 0), head=(-4, 16, 0), R=(0.3, 0.8, 0.35, 0.6), L=(-0.5, -0.3, -0.5, 0.75),
              feet=stand(0.55)), ease="out", sfx=[KID + "tell_story"]),
    K(0.1, S(lt=(-2, 0, 0), ut=(0, 0, 0), head=(4, 0, 0), R=(-0.1, 0.45, -0.6, 0.7), L=(0.1, 0.45, -0.6, 0.7),
             feet=stand(0.55)), snap=0.12,
      fx=[FX("burst", anchor="hands", size=1.6, count=14, dur=0.5, color="second", motif="card")]),
    K(0.1, S(lt=(-6, -16, 0), ut=(-4, -12, 0), head=(6, 12, 0), R=(0.2, 0.2, -1, 0.95), rw=(-30, 0, 0),
             L=(-0.6, -0.3, 0.3, 0.8), feet=stand(0.55)), snap=0.2,
      fx=[FX("burst", anchor="front", dist=4, size=2.0, count=18, dur=0.6, color="main", motif="glyph"),
          FX("trail", anchor="hand_r", dur=0.25, width=1.2, afterimages=0, color="second")]),
    K(0.3, S(lt=(4, 0, 0), ut=(4, 0, 0), head=(-8, 0, 0), R=(0.6, -0.2, -0.6, 0.8), L=(-0.6, -0.2, -0.6, 0.8),
             rw=(30, 0, 0), lw=(30, 0, 0), feet=stand(0.55)), ease="inout", hold=0.2),
], mask="upper", notes="Telling a stolen Story (upper body): a page plucked from his back, flicked open and flung "
                       "like a card as the stolen move plays out in violet silk and gold."), role="overlay")

# C outcome: something touched the gum doll: it pops, he springs up, tugs a foot stuck in the gum, and laughs.
DOLL_POP = Extra("Pop", Clip([
    K(0, S(lt=(-30, 30, 0), lt_p=(0, -1.1, 0), ut=(-14, 20, 0), head=(20, -30, 0), R=(-0.3, 0.75, -0.4, 0.6),
           L=(0.1, 0.75, -0.45, 0.62), feet=squat(0.7))),
    K(0.14, S(lt=(10, 0, 0), lt_p=(0, 1.3, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.8, 0.5, -0.2, 0.92),
              L=(-0.8, 0.5, -0.2, 0.92), rw=(-40, 0, 0), lw=(-40, 0, 0), legs=TUCK, air=True), snap=0.2, hit=True,
      tier="Heavy", payoff=True, mark="VFX_Impact", sfx=[KID + "gum_squelch"],
      fx=[FX("ring", anchor="front", dist=8, radius=8, width=1.6, dur=0.6, color="main"),
          FX("burst", anchor="front", dist=8, size=4.0, count=30, dur=0.8, color="main", motif="glyph"),
          FX("burst", anchor="front", dist=8, size=2.0, count=14, dur=0.8, color="second", motif="card"),
          FX("shake", intensity=0.4, dur=0.25)]),
    K(0.15, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(16, 0, 0), R=(0.3, -0.7, -0.55, 0.8),
              L=(-0.3, -0.7, -0.55, 0.8), feet=wide(0.9)), ease="in", mark="Land"),
    # a foot stuck fast in the gum: he tugs it up with both hands at his knee
    K(0.3, S(lt=(-24, -10, 0), lt_p=(0, -0.55, 0), ut=(-10, -6, 0), head=(20, 10, 0), R=(0.25, -0.8, -0.45, 0.85),
             L=(0.0, -0.8, -0.5, 0.85), feet=one_leg("L", 0.7)), ease="inout", hold=0.2, tremble=1.2,
      fx=[FX("burst", anchor="feet", size=1.2, count=10, dur=0.6, color="main", motif="glyph")]),
    # free! he rocks back laughing, hands on his belly
    K(0.3, S(lt=(16, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-20, 0, 0), R=(-0.55, -0.6, -0.45, 0.68),
             L=(0.55, -0.6, -0.45, 0.68), feet=stand(0.6)), ease="inout", hold=0.4, tremble=0.6,
      sfx=[KID + "giggle"]),
], notes="The gum doll pops (C outcome): the attacker's move sticks fast and its Story is his; he springs up with "
         "knees tucked, tugs a foot stuck in the gum, then rocks back laughing."),
    role="outcome", key="C", strike=strike("circle", knock="none", power=6, radius=8, centre=8))

# F recast (or at 14 s): Nyame's box snaps shut on everyone on the web, and the Story Spider is Anansi again.
BOX_SNAP = Extra("BoxSnap", Clip([
    K(0, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(0.8, -0.1, -0.55, 0.75),
           L=(-0.8, -0.1, -0.55, 0.75), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.3))),
    # he rises tall, arms flung wide and high: the giant box opens over the web
    K(0.3, S(lt=(10, 0, 0), lt_p=(0, 0.1, 0), ut=(10, 0, 0), head=(-22, 0, 0), R=(0.75, 0.6, -0.12, 0.92),
             L=(-0.75, 0.6, -0.12, 0.92), rw=(-30, 0, 0), lw=(-30, 0, 0), feet=tiptoe(0.7)), ease="out",
      hold=0.3, tremble=1.3,
      fx=[FX("hero", shape="cage", species="box", anchor="feet", dist=20, size=60, strike=0.49, dur=3.0,
             color="main", color2="second"),
          FX("charge", anchor="hands", size=3.2, dur=0.45, color="main")]),
    # SNAP: both hands clap down in front as the box slams shut on the web
    K(0.12, S(lt=(-36, 0, 0), lt_p=(0, -1.1, 0), ut=(-14, 0, 0), head=(24, 0, 0), R=(-0.55, -0.45, -0.7, 0.92),
              L=(0.55, -0.45, -0.7, 0.92), feet=wide(1.5)), snap=0.25, hit=True, tier="Ultimate", payoff=True,
      mark=["Impact", "VFX_Ultimate"], sfx=[KID + "box_snap"],
      fx=[FX("ring", anchor="feet", radius=60, width=4.0, dur=0.9, color="main"),
          FX("burst", anchor="front", dist=20, size=8.0, count=50, dur=1.2, color="main", motif="glyph"),
          FX("cracks", anchor="feet", radius=40, dur=2.0, color="second"),
          FX("flash", intensity=0.6, dur=0.25, color="main"),
          FX("shake", intensity=1.0, dur=0.7)]),
    # held low among the falling glyphs as the spider shape falls away
    K(0.3, S(lt=(-32, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=(-0.5, -0.5, -0.7, 0.9),
             L=(0.5, -0.5, -0.7, 0.9), feet=wide(1.5)), hold=0.3, mark="ModelSwap@+0.2",
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="second", motif="glyph")]),
    K(0.35, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-4, 0, 0), head=(12, 0, 0), R=(0.8, -0.1, -0.55, 0.75),
              L=(-0.8, -0.1, -0.55, 0.75), rw=(30, 0, 0), lw=(30, 0, 0), feet=wide(1.3)), ease="inout",
      hold=0.4, tremble=0.5),
], notes="Snap the Box Shut (F recast, or at 14 s): he rises tall with arms flung wide as Nyame's giant box opens "
         "over the web, then claps it shut on everyone on it (tier 5, +6% per Story told) and is Anansi again."),
    role="form", key="F", strike=strike("circle", knock="back", power=15, radius=60))

# The Story Spider's movement: scuttling side to side to the talking drum, raking forward with alternate arms.
SCUTTLE = Extra("Scuttle", Clip([
    K(0, S(lt=(-28, -14, 0), lt_p=(0.5, -1.0, 0), ut=(-10, -8, 0), head=(22, 10, 0), R=(0.45, -0.3, -0.8, 0.9),
           L=(-0.9, -0.3, 0.1, 0.85), feet=wide(1.5))),
    K(0.2, S(lt=(-28, 14, 0), lt_p=(-0.5, -1.0, 0), ut=(-10, 8, 0), head=(22, -10, 0), R=(0.9, -0.3, 0.1, 0.85),
             L=(-0.45, -0.3, -0.8, 0.9), feet=wide(1.5)), sfx=[KID + "talking_drum"],
      fx=[FX("ring", anchor="feet", radius=10, width=1.0, dur=0.35, color="main")]),
    K(0.2, S(lt=(-28, -14, 0), lt_p=(0.5, -1.0, 0), ut=(-10, -8, 0), head=(22, 10, 0), R=(0.45, -0.3, -0.8, 0.9),
             L=(-0.9, -0.3, 0.1, 0.85), feet=wide(1.5)), sfx=[KID + "talking_drum"],
      fx=[FX("ring", anchor="feet", radius=10, width=1.0, dur=0.35, color="main")]),
], loop=True, notes="The Story Spider's scuttle (F form, looping): side to side to the talking drum, raking forward "
                    "with alternate arms."), role="form", key="F")

KIT = Kit("Anansi", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[RAFTERS, STEAL_STORY, TELL_STORY, DOLL_POP, BOX_SNAP, SCUTTLE],
          notes="v5: the spider trickster who steals every enemy's last move and tells it back in gold thread.")
