"""The Little Match Girl (Fable, bare hands and a box of matches): small, cold, and every match brighter than the last.

She is small and cold: hunched shoulders, knees together, shivers and hands cupped round a flame, and every strike
opens into something warm and huge. v5: staged moves, contact hitstop, sound cues, extras
(plans/The_Little_Match_Girl.json). Every clip is its own scene from the tale:
  M1   a fingertip flick from the lips, a match shaken out overhead and whipped down into a lunge, both hands flicking
       sparks at the ground from a crouch, and the finisher: sparks drawn along her forearm and thrust out on a hop.
  Z    Struck Against the Wall: a shiver, she kneels and scrapes the match along the ground (the fuse races off at
       0.67 s) and watches it run | recast on hit: Flare Up (the match raised like a torch, the whole fuse flares) |
       tail: the little flame cupped by her face. Hold: a dart between two spectral coaches.
  X    The Great Iron Stove: she draws the stove in the air at the press, grips the handle and yanks the door open
       (0.83 s, launch) and leans into the warmth | recast on hit: Gone in a Puff (it vanishes, slamming them down) |
       tail: hugging herself in the cold. Hold: the stove set out 40 studs away, then gone in an implosion.
  C    The Goose with Knife and Fork: a flourish strike, she points out the goose 60 studs off, beckons, claps it on,
       braces and catches it in a hug that spins her round as it bursts into the feast | tail: bouncing on her toes.
  V    Candles That Became Stars: on tiptoe she lights the tree (the 1 s gold marker), kneels to wish, flings the
       candles up, flutters her fingers down with the falling stars | recast: The Brightest Star (pointed down at
       once) | tail: hands to her chest. Hold: she rides the falling star.
  F    The Whole Bundle at Once: the 1.2 s hush, kneels round the bundle, strikes it all, the nova and Grandmother,
       lifted up high, rains starlight | tail: held up in the light. Form extras: Starlight and SetDown (the recast).
  Awaken  No Cold, No Hunger, No Fear: huddled on the ground hugging her knees, one last match, a halo of flames
       lights over her head, she rises and opens into the dawn, a twirl in the air, and lands with a flame offered.
  Extras  SparkPass (passive: a blow passes through her), Blaze (overlay: the brightness-step tell), Grandmother
       (overlay: the last match).
"""
from powers_v4_lib import *  # noqa: F401,F403

KID = "the_little_match_girl/"

# ---- huddled on the ground, knees drawn up to the chest (the Awakening's corner between two houses) -------------
HUDDLE = {"RightUpperLeg": (118, 0, 6), "RightLowerLeg": (-128, 0, 0), "RightFoot": (-10, 0, 0),
          "LeftUpperLeg": (118, 0, -6), "LeftLowerLeg": (-128, 0, 0), "LeftFoot": (-10, 0, 0)}
CROUCH = {"RightUpperLeg": (96, 0, 10), "RightLowerLeg": (-132, 0, 0), "RightFoot": (36, 0, 0),
          "LeftUpperLeg": (96, 0, -10), "LeftLowerLeg": (-132, 0, 0), "LeftFoot": (36, 0, 0)}

# =========================================================================================== M1: four spark flicks
M1 = [
    # 1. fingers warmed at her lips, then a spark flicked straight out
    Clip([
        K(0.13, S(lt=(-6, 8, 0), lt_p=(0, -0.4, 0), ut=(-10, 4, 0), head=(-6, 0, 0), R=(-0.85, 0.35, -0.4, 0.86),
                  rw=(40, 0, 0), L=(0.75, -0.35, -0.5, 0.85), feet=stand(0.4))),
        K(0.08, S(lt=(-12, -10, 0), lt_p=(0, -0.5, 0), ut=(-4, -8, 0), R=(0.15, 0.05, -1, 0.95), rw=(-65, 0, 0),
                  L=(0.6, -0.5, -0.5, 0.85), feet=lunge("R", 0.9)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("beam", anchor="hand_r", length=14, width=1.2, dur=0.2, color="main"),
              FX("burst", anchor="hand_r", size=0.8, count=10, dur=0.35, color="second", motif="spark")]),
        K(0.15, S(lt=(-8, -8, 0), lt_p=(0, -0.45, 0), ut=(-6, -6, 0), R=(0.2, -0.1, -0.95, 0.9), rw=(-40, 0, 0),
                  L=(0.6, -0.5, -0.5, 0.85), feet=lunge("R", 0.85)), hold=0.08),
    ], notes="Fingers warmed at the lips, a spark flicked straight out."),
    # 2. the shake-out: the match whirled high overhead on her toes, then whipped down across her body into a lunge
    Clip([
        K(0.14, S(lt=(12, -14, 0), lt_p=(0, 0.1, 0), ut=(10, -10, 0), head=(-14, 0, 0), R=(0.35, 0.85, 0.3, 0.9),
                  rw=(60, 0, 0), L=(0.55, -0.35, -0.65, 0.78), feet=tiptoe(0.35))),
        K(0.08, S(lt=(-36, 16, 0), lt_p=(0, -1.0, 0), ut=(-14, 10, 0), head=(18, 0, 0), R=(-0.3, -0.6, -0.72, 0.95),
                  rw=(-60, 0, 0), L=(-0.55, -0.15, 0.75, 0.9), feet=lunge("R", 1.3)), ease="in",
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("slash", anchor="root", radius=8, arc=150, tilt=80, spin=-1, width=0.9, dur=0.2, color="main",
                 particles=True),
              FX("burst", anchor="hand_r", size=0.9, count=12, dur=0.35, color="second", motif="spark")]),
        K(0.15, S(lt=(-28, 12, 0), lt_p=(0, -0.9, 0), ut=(-10, 8, 0), head=(14, 0, 0), R=(-0.2, -0.65, -0.7, 0.9),
                  rw=(-30, 0, 0), L=(-0.5, -0.25, 0.7, 0.88), feet=lunge("R", 1.25)), hold=0.08),
    ], notes="The shake-out: match whirled overhead on her toes, whipped down across the body into a deep lunge."),
    # 3. down in a crouch, both hands flick a spray of sparks along the ground
    Clip([
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), R=(-0.4, 0.2, -0.6, 0.6), rw=(50, 0, 0),
                  L=(0.4, 0.2, -0.6, 0.6), lw=(50, 0, 0), feet=stand(0.5))),
        K(0.09, S(lt=(-30, 0, 0), lt_p=(0, -1.2, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.2, -0.7, -0.7, 0.95),
                  rw=(-60, 0, 0), L=(-0.2, -0.7, -0.7, 0.95), lw=(-60, 0, 0), feet=squat(0.8)), ease="in",
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("cone", anchor="front", length=14, angle=40, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=4, size=1.0, count=14, dur=0.4, color="second", motif="spark")]),
        K(0.15, S(lt=(-22, 0, 0), lt_p=(0, -1.05, 0), ut=(-8, 0, 0), R=(0.3, -0.6, -0.7, 0.9), rw=(-30, 0, 0),
                  L=(-0.3, -0.6, -0.7, 0.9), lw=(-30, 0, 0), feet=squat(0.8)), hold=0.08),
    ], notes="Down in a crouch, both hands flicking sparks along the ground."),
    # 4. the strike: a match drawn along her left forearm, then thrust out on a hop
    Clip([
        K(0.12, S(lt=(-4, 24, 0), lt_p=(0, -0.45, 0), ut=(-2, 14, 0), L=(-0.2, 0.0, -0.95, 0.9),
                  R=(-0.95, 0.05, -0.3, 0.6), feet=lunge("L", 0.8))),
        K(0.1, S(lt=(-4, 30, 0), lt_p=(0, -0.45, 0), ut=(-2, 18, 0), L=(-0.2, 0.0, -0.95, 0.9),
                 R=(-0.55, 0.15, -0.8, 0.95), rw=(-30, 0, 0), feet=lunge("L", 0.8)), ease="linear",
          fx=[FX("burst", anchor="hand_r", size=1.2, count=14, dur=0.4, color="main", motif="spark")]),
        K(0.1, S(lt=(-24, -12, 0), lt_p=(0, 0.6, 0), ut=(-8, -8, 0), head=(14, 0, 0), R=(0.1, 0.1, -1, 0.95),
                 rw=(-60, 0, 0), L=(-0.7, -0.3, 0.5, 0.85), feet=air(0.45, 0.5), air=True),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("beam", anchor="hand_r", length=16, width=2.0, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=6, size=2.0, count=20, dur=0.6, color="second", motif="ember"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.16, S(lt=(-14, -8, 0), lt_p=(0, -0.65, 0), ut=(-4, -6, 0), R=(0.2, 0.0, -0.95, 0.9), rw=(-30, 0, 0),
                  L=(-0.6, -0.4, 0.45, 0.85), feet=lunge("R", 1.2)), ease="in", hold=0.25, mark="Land"),
    ], notes="A match struck along her forearm, then thrust out on a hop; it sets them smouldering. 0.35 s stagger."),
]

# ---- her poses: hugging herself in the cold, cupping a flame, hands at her heart, carried high in Grandmother's arms
HUG = S(lt=(-8, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.3, -0.4, 0.92),
        L=(0.86, -0.3, -0.4, 0.92), feet=stand(0.35))
CUP = S(lt=(-6, 6, 0), lt_p=(0, -0.45, 0), ut=(-10, 4, 0), head=(-12, 0, 0), R=(-0.8, 0.35, -0.5, 0.82),
        L=(0.8, 0.35, -0.5, 0.82), feet=stand(0.35))
HEART = S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.2, -0.45, 0.9),
          L=(0.86, -0.2, -0.45, 0.9), feet=stand(0.4))
CRADLED = S(lt=(-4, 0, 0), lt_p=(0, 3.4, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(-0.6, 0.45, -0.65, 0.85),
            L=(0.6, 0.45, -0.65, 0.85), feet=air(0.2, 0.6), air=True)
ALOFT = S(lt=(8, 0, 0), lt_p=(0, 3.5, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.9, 0.25, -0.3, 0.95),
          L=(-0.9, 0.25, -0.3, 0.95), feet=air(0.2, 0.4), air=True)

# =========================================================================================== Z: Struck Against the Wall
Z = Move(
    tap=Clip([
        # a shiver, hugging herself, knees together, as she draws one match from the box
        K(0.14, HUG, ease="inout", hold=0.06, tremble=2.2,
          fx=[FX("burst", anchor="root", size=3.0, count=18, dur=0.8, color="accent", motif="snow")]),
        # down on one knee, the match pressed to the ground behind her, the other hand shielding: the scratch
        K(0.2, S(lt=(-20, -14, 0), lt_p=(0, -1.35, 0), ut=(-8, -10, 0), head=(10, 10, 0), R=(0.55, -0.75, 0.4, 0.92),
                 L=(0.2, -0.2, -0.95, 0.8), lw=(30, 0, 0), feet=kneel("R")), ease="inout", label="gather",
          hold=0.08, tremble=1.6, sfx=[KID + "match_strike"],
          fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.3, color="main"),
              FX("burst", anchor="hand_r", size=1.0, count=10, dur=0.3, color="main", motif="spark")]),
        # the scrape: a long low lunge, her hand dragged forward along the ground, the fuse races 35 studs off
        K(0.12, S(lt=(-38, 0, 0), lt_p=(0, -1.3, 0), ut=(-12, 0, 0), head=(22, 0, 0), R=(0.15, -0.75, -0.65, 0.95),
                  rw=(-40, 0, 0), L=(-0.7, -0.3, 0.45, 0.85), feet=lunge("L", 1.8)),
          snap=0.15, mark="Release", hit=(0.0, 0.25), tier="Medium", label="release", sfx=[KID + "fuse"],
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=35, speed=80, trail=True, impact=True,
                 color="main", motif="spark"),
              FX("slash", anchor="root", radius=8, arc=120, tilt=-4, spin=1, width=1.0, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.8, count=22, dur=0.5, color="main", motif="spark"),
              FX("flash", intensity=0.25, dur=0.1, color="core")]),
        # she stays low and watches the fuse run, the match smoking in her fingers: the ready pose
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.35, -0.55, -0.7, 0.9),
                 rw=(-20, 0, 0), L=(-0.5, -0.1, -0.55, 0.8), feet=lunge("L", 1.5)), ease="inout", hold=0.1,
          fx=[FX("burst", anchor="hand_r", size=0.8, count=6, dur=0.6, color="second", motif="smoke")]),
        Cut("Flare Up", window=0.7, on_hit=True,
            strike=strike("line", knock="up", power=5, reach=35, width=8),
            notes="She springs up and lifts the match like a torch: the whole 35-stud fuse flares at once, popping "
                  "up everyone it burned (tier 1, Payoff, burn reset to 3 s). Skip it to stay low and keep the 20% "
                  "refund."),
        # she springs up on her toes and lifts the burning match like a torch: the whole fuse flares at once
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.2, 0.9, -0.35, 0.92),
                  L=(0.75, -0.3, -0.5, 0.85), feet=tiptoe(0.45)), snap=0.12, hit=True, tier="Medium", payoff=True,
          sfx=[KID + "flare"],
          fx=[FX("spikes", anchor="front", dist=2, pattern="line", length=35, count=7, height=7, dur=0.8,
                 color="main"),
              FX("burst", anchor="front", dist=35, size=3.0, count=24, dur=0.7, color="main", motif="spark"),
              FX("ring", anchor="front", dist=35, radius=8, width=1.0, dur=0.5, color="main"),
              FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.6, color="second", motif="spark")]),
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.25, 0.8, -0.4, 0.92),
                 L=(0.7, -0.3, -0.5, 0.85), feet=stand(0.45)), ease="inout", hold=0.12),
        Tail("She cups the little flame by her face with both hands, shivering a little less."),
        K(0.3, CUP, ease="inout", hold=0.5, tremble=0.6,
          fx=[FX("aura", anchor="hands", size=1.4, dur=1.4, color="main"),
              FX("burst", anchor="hands", size=1.2, count=10, dur=1.2, color="second", motif="ember")]),
    ], notes="A shiver, a kneeling scrape along the ground at 0.67 s (the 35-stud fuse races off), she watches it "
             "run (stage 1, 0.97 s); recast on hit: Flare Up (the match raised like a torch, the whole fuse "
             "flares); tail: the flame cupped by her face."),
    # the hold: dart between the carriages, two spectral coaches thundering past on either side
    release=Clip([
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.65, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(-0.5, -0.3, -0.6, 0.82),
                  L=(0.5, -0.3, -0.6, 0.82), feet=lunge("L", 1.3)), ease="out", mark="VFX_Dash",
          sfx=[KID + "coaches"],
          fx=[FX("summon", anchor="front", dist=4, count=2, size=6, dur=1.0, color="dark"),
              FX("trail", anchor="root", dur=0.8, width=5.0, afterimages=5, color="dark")]),
        K(0.18, S(lt=(-22, 6, 0), lt_p=(0, -0.55, 0), ut=(-6, 4, 0), head=(10, -18, 0), R=(-0.5, -0.3, -0.6, 0.82),
                  L=(0.5, -0.3, -0.6, 0.82), feet=lunge("R", 1.4)), ease="inout", hit=(0.0, 0.45), tier="Medium",
          fx=[FX("debris", anchor="root", count=14, size=1.6, dur=1.0),
              FX("burst", anchor="root", size=4.0, count=30, dur=1.0, color="accent", motif="snow")]),
        K(0.18, S(lt=(-22, -6, 0), lt_p=(0, -0.55, 0), ut=(-6, -4, 0), head=(10, 18, 0), R=(-0.5, -0.3, -0.6, 0.82),
                  L=(0.5, -0.3, -0.6, 0.82), feet=lunge("L", 1.4)), ease="inout",
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=0.6, color="main", motif="spark")]),
        K(0.18, S(lt=(-22, 6, 0), lt_p=(0, -0.55, 0), ut=(-6, 4, 0), head=(10, -10, 0), R=(-0.5, -0.3, -0.6, 0.82),
                  L=(0.5, -0.3, -0.6, 0.82), feet=lunge("R", 1.4)), ease="inout"),
        # out the far end: she skids to a stop and looks back over her shoulder, hugging herself
        K(0.2, S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-10, -16, 0), head=(-6, -34, 0), R=(-0.86, -0.3, -0.4, 0.92),
                 L=(0.86, -0.3, -0.4, 0.92), feet=wide(0.8)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=10, width=1.2, dur=0.5, color="accent"),
              FX("burst", anchor="feet", size=2.4, count=16, dur=0.8, color="accent", motif="snow")]),
        K(0.3, HUG, ease="inout", hold=0.35, tremble=1.2),
    ], notes="Hold: up out of the kneel into a barefoot dart 30 studs forward between two spectral coaches "
             "(trampling, knockback 10), a skid, a look back over her shoulder."),
    strike=strike("line", knock="none", power=6, at="Release", reach=35, width=6),
    release_strike=strike("line", knock="back", power=10, reach=30, width=10),
    release_motion=dash("VFX_Dash", "Land", 30),
    hold_fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, loop=True, color="main"),
             FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, loop=True, color="dark")],
)

# =========================================================================================== X: The Great Iron Stove
X = Move(
    tap=Clip([
        # she draws the stove in the air at the press: it forms out of snow-light before her (the warning)
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(-0.45, 0.55, -0.7, 0.88), L=(0.45, 0.55, -0.7, 0.88),
                  feet=stand(0.45)), sfx=[SFX(KID + "stove_appear", delay=-0.14)],
          fx=[FX("summon", anchor="front", dist=6, count=1, size=6, dur=2.4, color="dark", delay=-0.14)]),
        # ...apart across its top...
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.45, 0.45, -0.75, 0.92), L=(-0.45, 0.45, -0.75, 0.92),
                  feet=stand(0.45)), ease="linear"),
        # ...and down its sides
        K(0.12, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), R=(0.4, -0.55, -0.7, 0.92),
                  L=(-0.4, -0.55, -0.7, 0.92), feet=stand(0.5)), ease="linear",
          fx=[FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=0.8, color="second", motif="snow")]),
        # two matches struck on the brass knob: she grips the door handle, braced and straining
        K(0.16, S(lt=(-12, 10, 0), lt_p=(0, -0.7, 0), ut=(-6, 6, 0), R=(-0.1, -0.1, -1, 0.85),
                  L=(0.1, 0.2, -1, 0.82), lw=(-60, 0, 0), feet=lunge("L", 0.9)), label="gather", hold=0.1,
          tremble=1.8, sfx=[KID + "match_strike"],
          fx=[FX("charge", anchor="front", dist=6, size=3.0, dur=0.3, color="accent")]),
        # the door bangs open: she yanks it round with her whole body and the heat roars out (launch 12)
        K(0.12, S(lt=(10, -30, 0), lt_p=(0, -0.5, 0), ut=(8, -36, 0), head=(-10, 36, 0), R=(0.9, 0.0, 0.4, 0.9),
                  L=(-0.4, -0.2, -0.85, 0.85), feet=lunge("L", 1.1)), snap=0.12, hit=True, tier="Heavy",
          label="release", sfx=[KID + "stove_door"],
          fx=[FX("cone", anchor="front", length=25, angle=60, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=10, size=4.0, count=36, dur=0.8, color="main", motif="smoke"),
              FX("burst", anchor="front", dist=6, size=2.4, count=20, dur=0.6, color="accent", motif="ember"),
              FX("flash", intensity=0.35, dur=0.15, color="accent"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # she leans into the warmth with both palms out: the ready pose
        K(0.22, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.3, 0.1, -0.95, 0.9),
                  rw=(-70, 0, 0), L=(-0.3, 0.1, -0.95, 0.9), lw=(-70, 0, 0), feet=lunge("L", 0.9)), ease="inout",
          hold=0.12, tremble=0.6,
          fx=[FX("aura", anchor="root", size=1.6, dur=1.0, color="accent"),
              FX("burst", anchor="front", dist=6, size=3.0, count=20, dur=1.0, color="accent", motif="ember")]),
        Cut("Gone in a Puff", window=0.7, on_hit=True,
            strike=strike("circle", knock="down", power=8, radius=12, centre=10),
            notes="As in the tale, the stove vanishes: a soft white puff slams the launched enemies straight down "
                  "where they hang (tier 2, Payoff, knockdown) and she starts back a step. Skip it to let them "
                  "fall 12 studs away and keep the 20% refund."),
        # it vanishes in a soft white puff: she starts back, hands up by her face
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 0.5, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(-0.4, 0.6, -0.65, 0.7),
                  rw=(-60, 0, 0), L=(0.4, 0.6, -0.65, 0.7), lw=(-60, 0, 0), feet=air(0.4, 0.4), air=True),
          snap=0.15, hit=True, tier="Medium", payoff=True, sfx=[KID + "stove_puff"],
          fx=[FX("burst", anchor="front", dist=10, size=5.0, count=30, dur=1.0, color="second", motif="snow"),
              FX("ring", anchor="front", dist=10, radius=12, width=1.4, dur=0.6, color="second"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.18, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(-8, 0, 0), head=(-6, 0, 0), R=(-0.45, 0.45, -0.7, 0.7),
                  rw=(-40, 0, 0), L=(0.45, 0.45, -0.7, 0.7), lw=(-40, 0, 0), feet=stand(0.45)), ease="in",
          mark="Land", hold=0.1),
        Tail("She hugs herself again in the cold, shivering, snow settling where the stove stood."),
        K(0.3, HUG, ease="inout", hold=0.45, tremble=1.6,
          fx=[FX("burst", anchor="root", size=3.0, count=16, dur=1.4, color="second", motif="snow")]),
    ], notes="Draws the stove in the air at the press (it stands there 0.83 s before the door opens), yanks the door "
             "open (25-stud cone, launch 12), leans into the warmth (stage 1, 1.17 s); recast on hit: Gone in a "
             "Puff (the stove vanishes, slamming them down); tail: hugging herself in the cold."),
    # the hold: the stove set out up to 40 studs away for 3 s (it warms her within 12 studs), then gone in a puff
    release=Clip([
        # both palms shove the stove away: it slides out and sets down, scorching whoever is beside it
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.2, 0.1, -1, 0.95),
                  rw=(-70, 0, 0), L=(-0.2, 0.1, -1, 0.95), lw=(-70, 0, 0), feet=lunge("L", 1.4)), snap=0.12,
          mark="Release", hit=True, tier="Light",
          sfx=[KID + "stove_door", SFX(KID + "stove_puff", delay=3.0)],
          fx=[FX("summon", anchor="front", dist=40, count=1, size=6, dur=3.2, color="dark"),
              FX("trail", anchor="front", dist=6, dur=0.5, width=3.0, afterimages=3, color="dark"),
              FX("zone", anchor="front", dist=40, radius=12, dur=3.0, color="accent"),
              FX("burst", anchor="front", dist=40, size=3.0, count=24, dur=1.0, color="accent", motif="ember"),
              # 3 s later, as in the tale, it vanishes: a 20-stud implosion of heat that pulls them in 8 studs
              FX("cyclone", anchor="front", dist=40, radius=20, height=10, dur=0.6, color="second", delay=3.0),
              FX("ring", anchor="front", dist=40, radius=20, width=2.4, dur=0.6, color="second", delay=3.0),
              FX("burst", anchor="front", dist=40, size=6.0, count=40, dur=1.2, color="second", motif="snow",
                 delay=3.0)]),
        # she straightens and points at it on her toes, eager for the warmth...
        K(0.2, S(lt=(6, 6, 0), lt_p=(0, -0.1, 0), ut=(8, 4, 0), head=(-6, 0, 0), R=(0.15, 0.3, -0.95, 0.95),
                 rw=(-20, 0, 0), L=(0.7, -0.2, -0.5, 0.85), feet=tiptoe(0.45)), ease="inout", hold=0.15,
          fx=[FX("aura", anchor="root", size=1.4, dur=1.0, color="accent")]),
        # ...and hugs herself, leaning toward it, ready to run to it
        K(0.28, S(lt=(-12, 0, 0), lt_p=(0, -0.45, 0), ut=(-12, 0, 0), head=(4, 0, 0), R=(-0.86, -0.3, -0.4, 0.92),
                  L=(0.86, -0.3, -0.4, 0.92), feet=lunge("L", 0.8)), ease="inout", hold=0.25, tremble=1.0),
    ], notes="Hold: both palms shove the stove out to a point up to 40 studs away (it warms her within 12 studs "
             "for 3 s); she points at it and hugs herself, free to run to it; 3 s later it vanishes in a 20-stud "
             "implosion (tier 4, pull 8)."),
    strike=strike("cone", knock="up", power=12, reach=25, angle=60),
    release_strike=strike("circle", knock="none", power=2, radius=12, centre=40),
    hold_fx=[FX("aura", anchor="front", dist=6, size=1.6, dur=0.4, loop=True, color="accent"),
             FX("charge", anchor="front", dist=6, size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Goose
C = Move(
    tap=Clip([
        # a flourish: three matches struck from her left hip up high to the right, on her toes
        K(0.1, S(lt=(-6, 24, 0), lt_p=(0, -0.45, 0), ut=(-4, 14, 0), R=(-0.6, -0.65, -0.3, 0.9),
                 L=(0.5, -0.6, -0.4, 0.85), feet=stand(0.45))),
        K(0.12, S(lt=(10, -18, 0), lt_p=(0, 0.0, 0), ut=(10, -10, 0), head=(-10, 10, 0), R=(0.6, 0.75, -0.2, 0.95),
                  rw=(-40, 0, 0), L=(-0.4, -0.6, 0.3, 0.85), feet=tiptoe(0.45)), snap=0.15,
          sfx=[KID + "match_strike"],
          fx=[FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.5, color="second", motif="spark")]),
        # she points it out, far away: the goose hops off its dish 60 studs off and honks (the warning)
        K(0.16, S(lt=(-10, 6, 0), lt_p=(0, -0.35, 0), ut=(-4, 4, 0), R=(0.1, 0.35, -0.95, 0.95), rw=(-20, 0, 0),
                  L=(-0.5, -0.65, -0.3, 0.85), feet=lunge("R", 1.0)), hold=0.08, sfx=[KID + "goose_honk"],
          fx=[FX("summon", anchor="front", dist=60, count=1, size=5, dur=1.4, color="main"),
              FX("burst", anchor="front", dist=60, size=3.0, count=20, dur=0.8, color="accent", motif="star"),
              FX("zone", anchor="front", dist=30, radius=4, dur=1.0, color="accent")]),
        # a crouch, beckoning with both hands: come here!
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.3, -0.35, -0.9, 0.9),
                  rw=(50, 0, 0), L=(-0.3, -0.35, -0.9, 0.9), lw=(50, 0, 0), feet=squat(0.7)), ease="inout",
          label="gather", hold=0.06, tremble=1.4),
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.95, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(-0.5, -0.3, -0.6, 0.65),
                  rw=(60, 0, 0), L=(0.5, -0.3, -0.6, 0.65), lw=(60, 0, 0), feet=squat(0.7)), ease="inout"),
        # a clap on a little hop: it comes waddling down the line, trampling
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, 0.6, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(-0.75, 0.1, -0.65, 0.88),
                 L=(0.75, 0.1, -0.65, 0.88), feet=air(0.35, 0.5), air=True), snap=0.15, hit=(0.0, 0.1),
          tier="Light", label="release",
          fx=[FX("burst", anchor="hands", size=1.4, count=14, dur=0.4, color="accent", motif="star"),
              FX("trail", anchor="front", dist=40, dur=0.6, width=4.0, afterimages=4, color="main"),
              FX("debris", anchor="front", dist=40, count=14, size=1.6, dur=1.0)]),
        # she braces, arms flung wide to catch it, leaning back on her heel
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.65, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.85, 0.25, -0.45, 0.95),
                  L=(-0.85, 0.25, -0.45, 0.95), feet=lunge("L", 1.1)), ease="in", hit=(0.0, 0.08), tier="Light",
          fx=[FX("debris", anchor="front", dist=14, count=14, size=1.6, dur=1.0),
              FX("trail", anchor="front", dist=16, dur=0.4, width=4.0, afterimages=3, color="main")]),
        # the catch: she hugs it and it spins her right round, bursting into the feast
        K(0.26, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(-6, 0, 0), R=(-0.6, -0.35, -0.7, 0.9),
                  L=(0.6, -0.35, -0.7, 0.9), feet=stand(0.5)), spin=-360, hit=(-0.12, 0.0), tier="Medium",
          sfx=[SFX(KID + "goose_feast", delay=-0.1)],
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=1.0, color="accent", motif="star", delay=-0.12),
              FX("ring", anchor="feet", radius=12, width=1.6, dur=0.6, color="main", delay=-0.12),
              FX("rays", anchor="feet", radius=16, count=7, height=120, dur=1.6, color="accent")]),
        Tail("Bouncing on her toes, hands clasped with delight, the feast glowing round her."),
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, 0.1, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.15, -0.45, 0.9),
                  L=(0.86, -0.15, -0.45, 0.9), feet=tiptoe(0.4)), ease="inout", hold=0.35, tremble=1.2,
          fx=[FX("aura", anchor="root", size=1.6, dur=1.4, color="main"),
              FX("burst", anchor="root", size=3.0, count=18, dur=1.4, color="second", motif="spark")]),
    ], notes="Flourish strike, points out the goose 60 studs off (it honks), beckons, claps it on at 1.04 s: it "
             "waddles in trampling the line and bursts into the feast in her arms (stage 1, 1.46 s); tail: "
             "bouncing on her toes."),
    # the hold: the goose waddles a 15-stud circle round her for 3 s, its knife and fork flying out
    release=Clip([
        K(0.16, S(lt=(4, -20, 0), lt_p=(0, -0.3, 0), ut=(6, -14, 0), head=(-6, 20, 0), R=(0.85, 0.2, -0.4, 0.95),
                  rw=(-20, 0, 0), L=(-0.5, -0.5, -0.4, 0.8), feet=stand(0.5)), ease="out",
          sfx=[KID + "goose_honk"],
          fx=[FX("summon", anchor="feet", dist=15, count=1, size=5, dur=3.0, color="main"),
              FX("ring", anchor="feet", radius=15, width=1.2, dur=3.0, color="main")]),
        # turning on her toes, the match pointed out at it as it waddles round her
        K(0.7, S(lt=(4, -20, 0), lt_p=(0, -0.2, 0), ut=(6, -14, 0), head=(-6, 20, 0), R=(0.85, 0.25, -0.4, 0.95),
                 rw=(-20, 0, 0), L=(-0.5, -0.5, -0.4, 0.8), feet=tiptoe(0.45)), spin=360,
          fx=[FX("trail", anchor="hand_r", dur=0.7, width=1.6, afterimages=0, color="main")]),
        # knife and fork flicked out: a sharp point to the right...
        K(0.1, S(lt=(-10, -30, 0), lt_p=(0, -0.45, 0), ut=(-4, -20, 0), head=(4, 26, 0), R=(0.95, 0.1, -0.3, 0.95),
                 rw=(-50, 0, 0), L=(-0.3, -0.5, -0.6, 0.8), feet=wide(0.85)), snap=0.15, hit=True, tier="Light",
          sfx=[KID + "knife_fork"],
          fx=[FX("burst", anchor="feet", dist=15, size=2.4, count=18, dur=0.5, color="accent", motif="star"),
              FX("slash", anchor="root", radius=15, arc=90, tilt=0, spin=1, width=1.0, dur=0.25, color="main")]),
        K(0.16, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(0, 0, 0), R=(0.3, -0.4, -0.6, 0.85),
                  L=(-0.3, -0.4, -0.6, 0.85), feet=wide(0.85)), ease="inout"),
        # ...then the left
        K(0.1, S(lt=(-10, 30, 0), lt_p=(0, -0.45, 0), ut=(-4, 20, 0), head=(4, -26, 0), L=(-0.95, 0.1, -0.3, 0.95),
                 lw=(-50, 0, 0), R=(0.3, -0.5, -0.6, 0.8), feet=wide(0.85)), snap=0.15, hit=True, tier="Light",
          sfx=[KID + "knife_fork"],
          fx=[FX("burst", anchor="feet", dist=15, size=2.4, count=18, dur=0.5, color="accent", motif="star"),
              FX("slash", anchor="root", radius=15, arc=90, tilt=0, spin=-1, width=1.0, dur=0.25, color="main")]),
        K(0.3, S(lt=(6, 0, 0), lt_p=(0, 0.1, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.15, -0.45, 0.9),
                 L=(0.86, -0.15, -0.45, 0.9), feet=tiptoe(0.4)), ease="inout", hold=0.35, tremble=1.0),
    ], notes="Hold: the goose waddles a 15-stud circle round her as she turns on her toes pointing it on; its "
             "knife and fork fly out right, then left."),
    strike=strike("line", knock="down", power=9, reach=60, width=8),
    release_strike=strike("circle", knock="down", power=4, radius=15),
    hold_fx=[FX("ring", anchor="feet", radius=15, dur=0.4, width=1.0, loop=True, color="main"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Candles That Became Stars
V = Move(
    tap=Clip([
        # on tiptoe she reaches four matches up to the top candle: the tree and its 1 s gold marker
        K(0.16, S(lt=(12, 0, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(-20, 0, 0), R=(0.1, 0.9, -0.4, 0.95),
                  L=(0.75, -0.15, -0.6, 0.85), feet=tiptoe(0.45)), ease="inout", hold=0.06,
          sfx=[SFX(KID + "tree_chime", delay=-0.16)],
          fx=[FX("hero", shape="tree", species="fir", anchor="feet", dist=30, size=30, strike=1.0, dur=3.6,
                 color="main", color2="second", delay=-0.16),
              FX("zone", anchor="front", dist=30, radius=40, dur=1.0, color="main", delay=-0.16)]),
        # kneeling, hands clasped at her chin: a wish
        K(0.2, S(lt=(-10, 0, 0), lt_p=(0, -1.4, 0), ut=(-6, 0, 0), head=(-14, 0, 0), R=(-0.85, 0.2, -0.5, 0.8),
                 L=(0.85, 0.2, -0.5, 0.8), feet=kneel("L")), ease="inout", label="gather", hold=0.12, tremble=1.0,
          fx=[FX("charge", anchor="hands", size=2.2, dur=0.4, color="main")]),
        # she flings her arms up as the candles lift into the sky as stars
        K(0.14, S(lt=(16, 0, 0), lt_p=(0, 0.8, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.55, 0.8, -0.2, 0.95),
                  rw=(-40, 0, 0), L=(-0.55, 0.8, -0.2, 0.95), lw=(-40, 0, 0), feet=air(0.35, 0.4), air=True),
          snap=0.15, label="release",
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=46, dur=1.2, color="main", motif="ember"),
              FX("rays", anchor="front", dist=30, radius=30, count=9, height=160, dur=2.0, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="core")]),
        # the stars fall from 1.0 s: fluttering fingers coming down, right...
        K(0.25, S(lt=(-6, -14, 0), lt_p=(0, -0.4, 0), ut=(-4, -8, 0), head=(-6, 0, 0), R=(0.5, -0.1, -0.85, 0.95),
                  rw=(50, 0, 0), L=(-0.5, 0.4, -0.75, 0.9), feet=lunge("R", 0.9)), ease="in", hit=True,
          tier="Light", mark="Land", sfx=[KID + "star_fall"],
          fx=[FX("meteor", anchor="front", dist=30, radius=40, count=16, size=3.0, dur=2.0, color="second"),
              FX("burst", anchor="front", dist=24, size=3.0, count=20, dur=0.6, color="second", motif="star")]),
        # ...then left
        K(0.2, S(lt=(-6, 14, 0), lt_p=(0, -0.45, 0), ut=(-4, 8, 0), head=(-6, 0, 0), L=(-0.5, -0.1, -0.85, 0.95),
                 lw=(50, 0, 0), R=(0.5, 0.4, -0.75, 0.9), feet=lunge("L", 0.9)), ease="in", hit=True, tier="Light",
          fx=[FX("burst", anchor="front", dist=36, size=3.0, count=20, dur=0.6, color="second", motif="star")]),
        # she straightens, hands drifting down with the stars, watching the brightest one hang: the ready pose
        K(0.16, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(4, 0, 0), head=(-16, 0, 0), R=(0.45, 0.3, -0.7, 0.85),
                  L=(-0.45, 0.3, -0.7, 0.85), feet=stand(0.5)), ease="inout", hold=0.08),
        Cut("The Brightest Star", window=0.7,
            strike=strike("circle", knock="down", power=12, radius=12, centre=34),
            notes="She points the last, brightest star down now: every star still falling gathers into it and "
                  "it lands at once on the weakest enemy inside (tier 3, Payoff, 1.2 s stun). Skip it to let the "
                  "stars keep falling the full 2 s (the last one at the end) and keep the 20% refund."),
        # the last, brightest star: she points it down onto them
        K(0.12, S(lt=(-20, -6, 0), lt_p=(0, -0.75, 0), ut=(-8, -4, 0), head=(10, 0, 0), R=(0.2, 0.15, -0.95, 0.9),
                  L=(-0.75, -0.4, -0.2, 0.88), feet=lunge("R", 1.5)), snap=0.2, hit=True, tier="Heavy",
          payoff=True, mark="Impact", sfx=[KID + "brightest_star"],
          fx=[FX("pillar", anchor="front", dist=34, radius=6, height=150, dur=0.9, sky=True, color="core"),
              FX("ring", anchor="front", dist=34, radius=12, width=2.4, dur=0.7, color="second"),
              FX("burst", anchor="front", dist=34, size=4.0, count=30, dur=0.9, color="core", motif="star"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.2, S(lt=(-14, -6, 0), lt_p=(0, -0.65, 0), ut=(-6, -4, 0), head=(4, 0, 0), R=(0.25, 0.05, -0.9, 0.88),
                 L=(-0.7, -0.4, -0.2, 0.85), feet=lunge("R", 1.4)), ease="inout", hold=0.1),
        Tail("Hands to her chest, face lifted to the long streak going up into the sky."),
        K(0.35, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-22, 0, 0), R=(-0.86, -0.2, -0.45, 0.9),
                  L=(0.86, -0.2, -0.45, 0.9), feet=stand(0.4)), ease="inout", hold=0.55, tremble=0.5,
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=30, dur=2.0, color="second", motif="star")]),
    ], notes="Lights the tree on tiptoe (the 1 s gold marker), kneels to wish, flings the candles up; the stars "
             "fall from 1.0 s as her fingers flutter down (stage 1, 1.44 s); recast: The Brightest Star (pointed "
             "down at once); tail: hands to her chest."),
    # the hold: ride the falling star 50 studs along her aim, landing in a 15-stud burst
    release=Clip([
        K(0.14, S(lt=(16, 0, 0), lt_p=(0, 0.9, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.3, 0.9, -0.2, 0.95),
                  L=(-0.3, 0.9, -0.2, 0.95), feet=air(0.35, 0.4), air=True), snap=0.12, mark="VFX_Jump",
          sfx=[KID + "brightest_star"],
          fx=[FX("pillar", anchor="feet", radius=4, height=120, dur=0.5, sky=True, color="core"),
              FX("flash", intensity=0.3, dur=0.12, color="core")]),
        # streaking along her aim, stretched flat in a trail of fire
        K(0.36, S(lt=(-38, 0, 0), lt_p=(0, 2.2, 0), ut=(-6, 0, 0), head=(26, 0, 0), R=(0.25, 0.1, -1, 0.92),
                  L=(-0.25, 0.1, -1, 0.92), legs=DIVE_AIR, air=True), ease="out", mark="VFX_Dash@-0.34",
          hit=(-0.3, 0.0), tier="Medium",
          fx=[FX("trail", anchor="root", dur=0.5, width=4.0, afterimages=6, color="main"),
              FX("burst", anchor="root", size=3.0, count=30, dur=0.6, color="second", motif="star")]),
        # landing in a 15-stud burst of starlight
        K(0.12, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.6, -0.6, -0.3, 0.9),
                  L=(-0.6, -0.6, -0.3, 0.9), feet=squat(0.9)), ease="in", hit=True, tier="Heavy",
          mark=["Impact", "Land"], sfx=[KID + "star_fall"],
          fx=[FX("ring", anchor="feet", radius=15, width=2.4, count=2, dur=0.7, color="second"),
              FX("burst", anchor="root", size=5.0, count=36, dur=0.9, color="core", motif="star"),
              FX("shake", intensity=0.6, dur=0.35)]),
        K(0.35, HEART, ease="inout", hold=0.45, tremble=0.5),
    ], notes="Hold: she springs up to catch the falling star and rides it 50 studs along her aim, stretched flat "
             "in a trail of fire, landing in a 15-stud burst."),
    strike=strike("circle", knock="down", power=11, radius=40, centre=30),
    release_strike=strike("line", knock="back", power=8, reach=50, width=15),
    release_motion=dash("VFX_Dash", "Land", 50),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=2, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: The Whole Bundle at Once
F = Move(
    tap=Clip([
        # the hush (1.2 s): the snow stops in mid-air and she freezes, hugging herself, looking round
        K(0.3, S(lt=(-8, 14, 0), lt_p=(0, -0.4, 0), ut=(-12, 8, 0), head=(-6, -20, 0), R=(-0.86, -0.3, -0.4, 0.92),
                 L=(0.86, -0.3, -0.4, 0.92), feet=stand(0.35)), ease="inout", hold=0.3, tremble=0.4,
          mark="SuperArmorStart@-0.3", sfx=[SFX(KID + "hush", delay=-0.3)],
          fx=[FX("darken", intensity=0.6, dur=8.0, delay=-0.3),
              FX("burst", anchor="root", size=10.0, count=50, dur=2.0, color="second", motif="snow", delay=-0.3),
              FX("ring", anchor="feet", radius=70, width=2.0, dur=1.2, color="second", delay=-0.3)]),
        # she kneels round the whole bundle, cupped in both hands at her chest
        K(0.22, S(lt=(-16, 0, 0), lt_p=(0, -1.4, 0), ut=(-12, 0, 0), head=(-14, 0, 0), R=(-0.7, -0.35, -0.6, 0.85),
                  L=(0.7, -0.35, -0.6, 0.85), feet=kneel("R")), ease="inout", hold=0.12, tremble=1.6,
          fx=[FX("charge", anchor="hands", size=4.0, dur=0.3, color="main"),
              FX("field", anchor="feet", radius=70, dur=5.0, color="main")]),
        # every match struck at once at 1.2 s: a long sweep of both hands from right to left
        K(0.1, S(lt=(-20, -30, 0), lt_p=(0, -1.3, 0), ut=(-8, -20, 0), R=(0.85, -0.5, -0.1, 0.92),
                 L=(0.6, -0.55, -0.55, 0.88), feet=kneel("R"))),
        K(0.1, S(lt=(-18, 34, 0), lt_p=(0, -1.25, 0), ut=(-6, 22, 0), head=(6, -10, 0), R=(-0.7, -0.3, -0.6, 0.92),
                 L=(-0.9, -0.25, 0.1, 0.92), feet=kneel("R")), snap=0.15, sfx=[KID + "bundle_strike"],
          fx=[FX("slash", anchor="root", radius=8, arc=180, tilt=-6, spin=1, width=1.6, dur=0.3, color="accent",
                 particles=True),
              FX("burst", anchor="hands", size=3.0, count=36, dur=0.6, color="accent", motif="spark")]),
        # the nova blooms from her cupped hands, lifted to the sky: Grandmother rises behind her
        K(0.1, S(lt=(16, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(-0.4, 0.8, -0.45, 0.92),
                 L=(0.4, 0.8, -0.45, 0.92), feet=tiptoe(0.45)), snap=0.12, hit=True, tier="Ultimate",
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="main"),
              FX("burst", anchor="root", size=9.0, count=55, dur=1.1, color="core", motif="star"),
              FX("pillar", anchor="feet", radius=10, height=160, dur=1.0, color="main"),
              FX("hero", shape="giant", species="avatar", anchor="feet", dist=-6, size=40, strike=0.0, dur=7.0,
                 color="second", color2="main"),
              FX("shake", intensity=1.1, dur=0.8)]),
        # she reaches up with both arms like a child asking to be carried...
        K(0.26, S(lt=(10, 0, 0), lt_p=(0, 0.2, 0), ut=(10, 0, 0), head=(-18, 0, 0), R=(-0.25, 0.85, -0.45, 0.92),
                  L=(0.25, 0.85, -0.45, 0.92), feet=tiptoe(0.4)), ease="inout", mark="VFX_Lift", hold=0.12),
        # ...and is lifted high into the brightness, arms round her grandmother's neck
        K(0.6, CRADLED, ease="inout", mark=["VFX_Top", "SuperArmorEnd"],
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.2, color="second"),
              FX("lift", anchor="feet", radius=40, count=34, dur=2.0, color="second"),
              FX("aura", anchor="root", size=2.4, dur=6.0, color="second")]),
        # starlight rained down: a flick of the right hand, then the left
        K(0.16, S(lt=(-16, -12, 0), lt_p=(0, 3.3, 0), ut=(-8, -8, 0), head=(10, 0, 0), R=(0.35, -0.55, -0.75, 0.92),
                  rw=(-50, 0, 0), L=(0.6, 0.4, -0.65, 0.85), feet=air(0.25, 0.6), air=True), snap=0.15,
          hit=True, tier="Light", sfx=[KID + "star_fall"],
          fx=[FX("meteor", anchor="front", dist=20, radius=40, count=14, size=3.0, dur=1.2, color="second"),
              FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.6, color="main", motif="star")]),
        K(0.16, S(lt=(-16, 12, 0), lt_p=(0, 3.3, 0), ut=(-8, 8, 0), head=(10, 0, 0), L=(-0.35, -0.55, -0.75, 0.92),
                  lw=(-50, 0, 0), R=(-0.6, 0.4, -0.65, 0.85), feet=air(0.25, 0.6), air=True), snap=0.15,
          hit=True, tier="Light", hold=0.14,
          fx=[FX("meteor", anchor="front", dist=30, radius=40, count=13, size=3.0, dur=1.2, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=16, dur=0.6, color="main", motif="star")]),
        Tail("Held up in the light in Grandmother's arms, her own arms opened wide: no cold at all."),
        K(0.4, ALOFT, ease="inout", hold=0.8, tremble=0.5,
          fx=[FX("burst", anchor="root", size=6.0, count=34, dur=2.0, color="second", motif="star")]),
    ], end_rest=False,
        notes="The 1.2 s hush (snow hangs, super armour); kneels round the bundle; strikes it all at 1.2 s; the "
              "nova at 1.38 s and Grandmother rises; lifted 25 studs up; rains starlight; tail: held up in the "
              "light. Form extras: Starlight (in her arms) and SetDown (the recast)."),
    strike=strike("circle", knock="back", power=14, at="VFX_Ultimate", radius=60),
    motion=rise("VFX_Lift", "VFX_Top", 25, 6.0),
    hold_fx=[FX("aura", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== Awakening: No Cold, No Fear
AWAKEN = Clip([
    # huddled in the corner between two houses: knees drawn up, arms wrapped round them, shivering
    K(0.6, S(lt=(-14, 0, 0), lt_p=(0, -2.6, 0), ut=(-14, 0, 0), head=(-18, 0, 0), R=(-0.6, -0.6, -0.5, 0.95),
             L=(0.6, -0.6, -0.5, 0.95), legs=HUDDLE), ease="inout", hold=0.6, tremble=1.6,
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("burst", anchor="root", size=6.0, count=40, dur=2.4, color="accent", motif="snow")]),
    # one last match, struck and held up close to her face
    K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -2.6, 0), ut=(-6, 0, 0), head=(-4, 0, 0), R=(-0.75, 0.4, -0.55, 0.8),
             rw=(-30, 0, 0), L=(0.6, -0.6, -0.5, 0.95), legs=HUDDLE), snap=0.12, hold=0.5, sfx=[KID + "last_match"],
      fx=[FX("burst", anchor="hand_r", size=1.4, count=14, dur=0.6, color="main", motif="spark"),
          FX("charge", anchor="hand_r", size=2.0, dur=1.0, color="second")]),
    # a halo of match flames lights over her head, one ring at a time
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -2.6, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(-0.8, 0.3, -0.5, 0.82),
             L=(0.8, 0.3, -0.5, 0.82), legs=HUDDLE), ease="inout", hold=0.6, tremble=0.5, sfx=[KID + "flame_up"],
      fx=[FX("ring", anchor="head", radius=2.5, width=0.4, dur=5.5, air=True, color="main"),
          FX("ring", anchor="head", radius=3.5, width=0.4, dur=5.2, air=True, color="second", delay=0.3),
          FX("ring", anchor="head", radius=4.5, width=0.4, dur=4.9, air=True, color="main", delay=0.6)]),
    # she gets up onto one knee, then stands, unwrapping, face lifted to the light
    K(0.5, S(lt=(-26, 0, 0), lt_p=(0, -2.6, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.2, -0.45, 0.9),
             L=(0.86, -0.2, -0.45, 0.9), legs=CROUCH), ease="inout", hold=0.2),
    K(0.6, S(lt=(8, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(-20, 0, 0), R=(0.6, -0.3, -0.7, 0.9),
             rw=(40, 0, 0), L=(-0.6, -0.3, -0.7, 0.9), lw=(40, 0, 0), feet=stand(0.45)), ease="inout",
      mark="VFX_Rise",
      fx=[FX("rays", anchor="feet", radius=24, count=8, height=150, dur=2.2, color="second"),
          FX("lift", anchor="feet", radius=26, count=28, dur=1.6, color="second")]),
    # the change: she opens wide into the dawn and floats up off the snow
    K(0.2, S(lt=(16, 0, 0), lt_p=(0, 1.6, 0), ut=(14, 0, 0), head=(-18, 0, 0), R=(0.7, 0.65, -0.2, 0.95),
             L=(-0.7, 0.65, -0.2, 0.95), feet=air(0.25, 0.3), air=True), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("hero", shape="orb", species="sun", anchor="feet", dist=-8, size=40, strike=0.2, dur=4.5,
             color="second", color2="main"),
          FX("pillar", anchor="feet", radius=9, height=150, dur=1.0, color="second"),
          FX("burst", anchor="root", size=5.6, count=54, dur=1.0, color="core", motif="star"),
          FX("burst", anchor="feet", size=6.0, count=34, dur=1.4, color="accent", motif="snow", delay=0.1),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="main"),
          FX("shake", intensity=0.9, dur=0.6)]),
    K(0.25, S(lt=(12, 0, 0), lt_p=(0, 1.9, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.75, 0.55, -0.2, 0.95),
              L=(-0.75, 0.55, -0.2, 0.95), feet=air(0.2, 0.3), air=True), hold=0.7, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main")]),
    # a slow, happy turn in the air with her arms open
    K(0.55, S(lt=(4, 0, 0), lt_p=(0, 1.6, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.9, 0.1, -0.35, 0.95),
              L=(-0.9, 0.1, -0.35, 0.95), feet=air(0.3, 0.5), air=True), spin=360,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.4, color="second", motif="star", delay=-0.3)]),
    # she lands softly and offers a flame in her open palm
    K(0.5, S(lt=(-6, 10, 0), lt_p=(0, -0.45, 0), ut=(-2, 6, 0), head=(-4, -8, 0), R=(0.25, -0.1, -0.95, 0.85),
             rw=(40, 0, 0), L=(0.86, -0.2, -0.45, 0.9), feet=lunge("R", 0.9)), ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="main"),
          FX("aura", anchor="hand_r", size=1.4, dur=1.6, color="main")]),
], notes="Huddled hugging her knees, one last match, a halo of flames, she rises into the dawn and floats up.")

# =========================================================================================== v5 extras
UPPER_REST = dict(lt=(-2, 0, 0), ut=(-2, 0, 0), head=(-4, 0, 0), R=(0.22, -1, 0.06, 0.96), L=(-0.22, -1, 0.06, 0.96))

# The passive, Barefoot in the Snow: an M1 from a player without Iron Will passes straight through her element body.
# She flickers into sparks and rocks sideways onto one bare foot, arms flung out, then steadies hugging herself.
SPARK_PASS = Extra("SparkPass", Clip([
    K(0.07, S(lt=(4, -18, 14), lt_p=(0, -0.3, 0), ut=(6, -12, 10), head=(-6, 16, 8), R=(0.9, 0.35, 0.2, 0.9),
              L=(-0.75, 0.45, -0.3, 0.85), feet=one_leg("L", 0.5)), ease="out", sfx=[KID + "spark_pass"],
      fx=[FX("burst", anchor="root", size=2.6, count=28, dur=0.5, color="main", motif="spark"),
          FX("trail", anchor="root", dur=0.3, width=1.6, afterimages=3, color="second")]),
    K(0.16, S(lt=(-2, 10, -8), lt_p=(0, -0.35, 0), ut=(-2, 8, -6), head=(4, -10, -6), R=(0.6, 0.1, -0.4, 0.85),
              L=(-0.7, 0.2, -0.3, 0.85), feet=stand(0.45)), ease="inout", hold=0.06, tremble=1.2,
      fx=[FX("burst", anchor="root", size=1.6, count=12, dur=0.5, color="second", motif="ember")]),
    K(0.24, HUG, ease="inout", hold=0.12),
], notes="Barefoot in the Snow (passive): a blow passes straight through her in a flicker of sparks; she rocks onto "
         "one bare foot with her arms flung out, then steadies, hugging herself."), role="passive")

# The signature's body tell at each brightness step (Flame at 13 matches, Blaze at 6): her match flares, she lifts it
# high over her head as it blazes, then holds it out burning on her open palm (upper body, over walking).
BLAZE = Extra("Blaze", Clip([
    K(0.16, S(lt=(-4, 0, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(-0.7, -0.1, -0.7, 0.7), L=(0.7, -0.1, -0.7, 0.7),
              feet=stand(0.45)), ease="inout", hold=0.08, sfx=[KID + "flame_up"],
      fx=[FX("charge", anchor="hands", size=2.0, dur=0.3, color="main")]),
    K(0.14, S(lt=(8, 0, 0), ut=(12, 0, 0), head=(-22, 0, 0), R=(-0.3, 0.9, -0.3, 0.85), L=(0.3, 0.9, -0.3, 0.85),
              feet=stand(0.45)), snap=0.12,
      fx=[FX("burst", anchor="hands", size=2.6, count=26, dur=0.8, color="accent", motif="ember"),
          FX("ring", anchor="head", radius=3, width=0.6, dur=0.8, air=True, color="main"),
          FX("flash", intensity=0.2, dur=0.12, color="accent")]),
    K(0.3, S(lt=(-2, -14, 0), ut=(2, -10, 0), head=(4, 18, 0), R=(0.85, 0.15, -0.4, 0.9), rw=(40, 0, 0),
             L=(-0.8, -0.2, -0.45, 0.85), feet=stand(0.45)), ease="inout", hold=0.5,
      fx=[FX("aura", anchor="hand_r", size=1.8, dur=1.2, color="accent"),
          FX("aura", anchor="root", size=1.6, dur=1.2, color="main")]),
    K(0.3, S(feet=stand(0.45), **UPPER_REST), ease="inout"),
], mask="upper", notes="Brighter (upper body, each brightness step): her match flares in her cupped hands, she lifts "
                       "it high over her head as it blazes, then holds it out burning on her open palm."),
    role="overlay")

# Striking the last match calls Grandmother for 5 s: a tall gentle grandmother of white light behind her. The girl
# looks up and back, leans into her arms with her hands over Grandmother's at her chest, then folds them at her heart.
GRANDMOTHER = Extra("Grandmother", Clip([
    K(0.16, S(lt=(6, 0, 0), ut=(8, 0, 0), head=(-20, -16, 0), R=(0.5, 0.3, -0.6, 0.8), L=(-0.5, 0.3, -0.6, 0.8),
              feet=stand(0.45)), snap=0.12, sfx=[KID + "last_match"],
      fx=[FX("flash", intensity=0.4, dur=0.2, color="core"),
          FX("burst", anchor="root", size=4.0, count=30, dur=1.0, color="second", motif="star"),
          FX("hero", shape="giant", species="avatar", anchor="feet", dist=-3, size=14, strike=0.0, dur=5.0,
             color="second", color2="main")]),
    K(0.3, S(lt=(12, 0, 0), ut=(14, 0, 0), head=(-24, 0, 0), R=(-0.75, 0.35, -0.3, 0.75),
             L=(0.75, 0.35, -0.3, 0.75), feet=stand(0.45)), ease="inout", hold=0.7, tremble=0.3,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, color="second"),
          FX("ring", anchor="feet", radius=6, width=1.0, dur=1.0, color="second")]),
    K(0.3, S(lt=(-4, 0, 0), ut=(-2, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.2, -0.45, 0.9), L=(0.86, -0.2, -0.45, 0.9),
             feet=stand(0.45)), ease="inout", hold=0.5),
    K(0.3, S(feet=stand(0.45), **UPPER_REST), ease="inout"),
], mask="upper", notes="Grandmother (upper body, the last match): she looks up and back as a grandmother of white "
                       "light appears, leans into her arms with her hands over hers, then folds them at her heart."),
    role="overlay")

# F form, in Grandmother's arms: she leans out over her shoulder and flicks starlight down on the enemies below.
STARLIGHT = Extra("Starlight", Clip([
    K(0, CRADLED),
    K(0.12, S(lt=(-12, -14, 0), lt_p=(0, 3.35, 0), ut=(-6, -10, 0), head=(14, 0, 0), R=(0.45, 0.35, -0.7, 0.88),
              rw=(40, 0, 0), L=(0.6, 0.45, -0.6, 0.85), feet=air(0.25, 0.6), air=True), ease="inout"),
    K(0.1, S(lt=(-20, -14, 0), lt_p=(0, 3.3, 0), ut=(-10, -10, 0), head=(18, 0, 0), R=(0.3, -0.6, -0.75, 0.92),
             rw=(-50, 0, 0), L=(0.6, 0.45, -0.6, 0.85), feet=air(0.25, 0.6), air=True), snap=0.15, hit=True,
      tier="Light", sfx=[KID + "star_fall"],
      fx=[FX("meteor", anchor="front", dist=8, radius=10, count=6, size=2.4, dur=0.8, color="second"),
          FX("burst", anchor="hand_r", size=1.4, count=14, dur=0.5, color="main", motif="star")]),
    K(0.1, S(lt=(-12, 14, 0), lt_p=(0, 3.35, 0), ut=(-6, 10, 0), head=(14, 0, 0), L=(-0.45, 0.35, -0.7, 0.88),
             lw=(40, 0, 0), R=(-0.6, 0.45, -0.6, 0.85), feet=air(0.25, 0.6), air=True), ease="inout"),
    K(0.1, S(lt=(-20, 14, 0), lt_p=(0, 3.3, 0), ut=(-10, 10, 0), head=(18, 0, 0), L=(-0.3, -0.6, -0.75, 0.92),
             lw=(-50, 0, 0), R=(-0.6, 0.45, -0.6, 0.85), feet=air(0.25, 0.6), air=True), snap=0.15, hit=True,
      tier="Light",
      fx=[FX("meteor", anchor="front", dist=8, radius=10, count=6, size=2.4, dur=0.8, color="main"),
          FX("burst", anchor="hand_l", size=1.4, count=14, dur=0.5, color="main", motif="star")]),
    K(0.25, CRADLED, ease="inout", hold=0.1),
], end_rest=False, notes="F form M1, carried in Grandmother's arms: she leans out over her shoulder and flicks "
                         "starlight down, right hand then left, on whoever is below."),
    role="form", key="F", strike=strike("circle", knock="none", power=5, radius=10, centre=8))

# F recast during the flight: Set Down Gently. Grandmother lowers her early; she lands in a 20-stud ring of warm light.
SET_DOWN = Extra("SetDown", Clip([
    K(0, CRADLED),
    K(0.3, S(lt=(6, 0, 0), lt_p=(0, 2.0, 0), ut=(6, 0, 0), head=(-16, 0, 0), R=(0.85, 0.35, -0.3, 0.95),
             L=(-0.85, 0.35, -0.3, 0.95), feet=air(0.2, 0.3), air=True), ease="inout", hold=0.12, tremble=0.6,
      mark="VFX_Descend",
      fx=[FX("rays", anchor="feet", radius=20, count=7, height=140, dur=1.2, color="second"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.0, color="second", motif="star")]),
    K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(4, 0, 0), R=(0.7, -0.6, -0.3, 0.9),
              L=(-0.7, -0.6, -0.3, 0.9), feet=squat(0.85)), ease="in", hit=True, tier="Heavy", payoff=True,
      mark=["Impact", "Land"], sfx=[KID + "set_down"],
      fx=[FX("ring", anchor="feet", radius=20, width=3.0, count=2, dur=0.8, color="main"),
          FX("pillar", anchor="feet", radius=8, height=120, dur=0.8, color="second"),
          FX("burst", anchor="root", size=5.0, count=40, dur=1.0, color="core", motif="star"),
          FX("shake", intensity=0.6, dur=0.35)]),
    K(0.4, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), ut=(4, 0, 0), head=(-22, 0, 0), R=(-0.86, -0.2, -0.45, 0.9),
             L=(0.86, -0.2, -0.45, 0.9), feet=stand(0.4)), ease="inout", hold=0.5,
      fx=[FX("aura", anchor="root", size=1.6, dur=1.2, color="second")]),
], notes="Set Down Gently (F recast in the flight): Grandmother lowers her early, arms open; she lands in a 20-stud "
         "ring of warm light and rises with her hands at her heart, looking up after her."),
    role="form", key="F", strike=strike("circle", knock="back", power=12, radius=20))

KIT = Kit("The Little Match Girl", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SPARK_PASS, BLAZE, GRANDMOTHER, STARLIGHT, SET_DOWN],
          notes="v5: small and cold, every match brighter than the last, and the last one calls Grandmother.")
