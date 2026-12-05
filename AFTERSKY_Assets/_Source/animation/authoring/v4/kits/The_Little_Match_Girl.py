"""The Little Match Girl (Fable, bare hands and a box of matches): small, cold, and every match brighter than the last.

She is small and cold: hunched shoulders, knees together, shivers and hands cupped round a flame, and every strike
opens into something warm and huge. Every clip is its own scene from the tale:
  M1   a fingertip flick from the lips, a match shaken out overhead and whipped down into a lunge, both hands flicking sparks at the
       ground from a crouch, and the finisher: a match struck along her forearm and thrust out on a hop.
  Z    Struck Against the Wall: a shiver, she kneels and scrapes the match along the ground in a long low lunge (the
       fuse races off), springs up with it raised like a torch, then cups the little flame by her face.
  X    The Great Iron Stove: she draws the stove in the air, grips the door handle, yanks it open with her whole body
       (the heat roars out), leans in with palms and one foot to the warmth, startles back when it puffs away.
  C    The Goose with Knife and Fork: a flourish strike, she points it out far away, crouches and beckons, claps it
       on, braces arms-wide and catches it in a hug that spins her round, then bounces on her toes.
  V    Candles That Became Stars: on tiptoe she lights the top of the tree, kneels to wish, flings her arms up as the
       candles rise, flutters her fingers down with the falling stars, and points out the last, brightest one.
  F    The Whole Bundle at Once: the hush (she freezes), kneels round the bundle, strikes it all in one sweep, lifts the
       nova from her cupped hands, reaches up like a child and is lifted high, rains starlight, floats down.
  Awaken  No Cold, No Hunger, No Fear: huddled on the ground hugging her knees, one last match, a halo of flames
       lights over her head, she rises and opens into the dawn, a twirl in the air, and lands with a flame offered.
"""
from powers_v4_lib import *  # noqa: F401,F403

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

# =========================================================================================== Z: Struck Against the Wall
Z = Move(
    tap=Clip([
        # a shiver, hugging herself, knees together
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.3, -0.4, 0.92),
                 L=(0.86, -0.3, -0.4, 0.92), feet=stand(0.35)), ease="inout", hold=0.3, tremble=2.2,
          fx=[FX("burst", anchor="root", size=3.0, count=18, dur=1.0, color="accent", motif="snow")]),
        # down on one knee, the match pressed to the ground behind her, the other hand shielding
        K(0.28, S(lt=(-20, -14, 0), lt_p=(0, -1.35, 0), ut=(-8, -10, 0), head=(10, 10, 0), R=(0.55, -0.75, 0.4, 0.92),
                  L=(0.2, -0.2, -0.95, 0.8), lw=(30, 0, 0), feet=kneel("R")), ease="inout", label="gather",
          hold=0.25, tremble=1.6,
          fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.5, color="main")]),
        # the scrape: a long low lunge, her hand dragged forward along the floor, the fuse races away
        K(0.12, S(lt=(-38, 0, 0), lt_p=(0, -1.3, 0), ut=(-12, 0, 0), head=(22, 0, 0), R=(0.15, -0.75, -0.65, 0.95),
                  rw=(-40, 0, 0), L=(-0.7, -0.3, 0.45, 0.85), feet=lunge("L", 1.8)),
          snap=0.15, hitstop=0.12, mark="Release", hit=(0.0, 0.3), label="release",
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=35, speed=80, trail=True, impact=True,
                 color="main", motif="spark"),
              FX("slash", anchor="root", radius=8, arc=120, tilt=-4, spin=1, width=1.0, dur=0.25, color="second",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.8, count=22, dur=0.5, color="main", motif="spark"),
              FX("flash", intensity=0.25, dur=0.1, color="core")]),
        # she springs up and lifts the burning match like a torch, watching the fuse climb
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.2, 0.9, -0.35, 0.92),
                 L=(0.75, -0.3, -0.5, 0.85), feet=tiptoe(0.45)), snap=0.12, hold=0.3,
          fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.6, color="second", motif="spark"),
              FX("burst", anchor="front", dist=35, size=3.0, count=24, dur=0.7, color="main", motif="spark"),
              FX("ring", anchor="front", dist=35, radius=8, width=1.0, dur=0.5, color="main")]),
        # and cups the little flame by her face with both hands
        K(0.3, S(lt=(-6, 6, 0), lt_p=(0, -0.45, 0), ut=(-10, 4, 0), head=(-12, 0, 0), R=(-0.8, 0.35, -0.5, 0.82),
                 L=(0.8, 0.35, -0.5, 0.82), feet=stand(0.35)), ease="inout", hold=0.55, tremble=0.6,
          fx=[FX("aura", anchor="hands", size=1.4, dur=1.4, color="main"),
              FX("burst", anchor="hands", size=1.2, count=10, dur=1.2, color="second", motif="ember")]),
    ], notes="A shiver, a kneeling scrape along the ground (the fuse races off), the match raised like a torch."),
    strike=strike("line", knock="none", power=6, at="Release", reach=35, width=6),
    hold_fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, loop=True, color="main"),
             FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, loop=True, color="dark")],
)

# =========================================================================================== X: The Great Iron Stove
X = Move(
    tap=Clip([
        # she draws the stove in the air: hands together up high...
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(-0.45, 0.55, -0.7, 0.88), L=(0.45, 0.55, -0.7, 0.88),
                 feet=stand(0.45)),
          fx=[FX("summon", anchor="front", dist=6, count=1, size=6, dur=3.0, color="dark")]),
        # ...apart across the top...
        K(0.18, S(lt=(4, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), R=(0.45, 0.45, -0.75, 0.92), L=(-0.45, 0.45, -0.75, 0.92),
                  feet=stand(0.45)), ease="linear"),
        # ...and down its sides
        K(0.18, S(lt=(-10, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), R=(0.4, -0.55, -0.7, 0.92),
                  L=(-0.4, -0.55, -0.7, 0.92), feet=stand(0.5)), ease="linear",
          fx=[FX("burst", anchor="front", dist=6, size=3.0, count=24, dur=0.8, color="second", motif="snow")]),
        # she grips the door handle, braced against the stove, straining
        K(0.22, S(lt=(-12, 10, 0), lt_p=(0, -0.7, 0), ut=(-6, 6, 0), R=(-0.1, -0.1, -1, 0.85),
                  L=(0.1, 0.2, -1, 0.82), lw=(-60, 0, 0), feet=lunge("L", 0.9)), label="gather", hold=0.25,
          tremble=1.8,
          fx=[FX("charge", anchor="front", dist=6, size=3.0, dur=0.5, color="accent")]),
        # the door bangs open: she yanks it round with her whole body and the heat roars out
        K(0.12, S(lt=(10, -30, 0), lt_p=(0, -0.5, 0), ut=(8, -36, 0), head=(-10, 36, 0), R=(0.9, 0.0, 0.4, 0.9),
                  L=(-0.4, -0.2, -0.85, 0.85), feet=lunge("L", 1.1)), snap=0.12, hitstop=0.16, hit=True,
          label="release",
          fx=[FX("cone", anchor="front", length=25, angle=60, dur=0.6, color="accent"),
              FX("burst", anchor="front", dist=10, size=4.0, count=36, dur=0.8, color="main", motif="smoke"),
              FX("burst", anchor="front", dist=6, size=2.4, count=20, dur=0.6, color="accent", motif="ember"),
              FX("flash", intensity=0.35, dur=0.15, color="accent"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # she leans into the warmth, palms out, one bare foot stretched toward it
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.3, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.3, 0.1, -0.95, 0.9),
                 rw=(-70, 0, 0), L=(-0.3, 0.1, -0.95, 0.9), lw=(-70, 0, 0), feet=one_leg("L", 0.9)), ease="inout",
          hold=0.45, tremble=0.6,
          fx=[FX("aura", anchor="root", size=1.6, dur=1.2, color="accent"),
              FX("burst", anchor="front", dist=6, size=3.0, count=20, dur=1.0, color="accent", motif="ember")]),
        # it vanishes in a soft white puff: she starts back, hands up by her face
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 0.5, 0), ut=(10, 0, 0), head=(-8, 0, 0), R=(-0.4, 0.6, -0.65, 0.7),
                  rw=(-60, 0, 0), L=(0.4, 0.6, -0.65, 0.7), lw=(-60, 0, 0), feet=air(0.4, 0.4), air=True),
          snap=0.15,
          fx=[FX("burst", anchor="front", dist=6, size=5.0, count=30, dur=1.0, color="second", motif="snow"),
              FX("ring", anchor="front", dist=6, radius=10, width=1.4, dur=0.6, color="second")]),
        # and hugs herself again in the cold
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-14, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.3, -0.4, 0.92),
                 L=(0.86, -0.3, -0.4, 0.92), feet=stand(0.35)), ease="in", hold=0.45, tremble=1.6, mark="Land",
          fx=[FX("burst", anchor="root", size=3.0, count=16, dur=1.4, color="second", motif="snow")]),
    ], notes="Draws the stove in the air, yanks the door open (a 25-stud roar of heat), leans in, startles at the puff."),
    strike=strike("cone", knock="up", power=10, reach=25, angle=60),
    hold_fx=[FX("aura", anchor="front", dist=6, size=1.6, dur=0.4, loop=True, color="accent"),
             FX("charge", anchor="front", dist=6, size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Goose
C = Move(
    tap=Clip([
        # a flourish: the match struck from her left hip up high to the right, on her toes
        K(0.12, S(lt=(-6, 24, 0), lt_p=(0, -0.45, 0), ut=(-4, 14, 0), R=(-0.6, -0.65, -0.3, 0.9),
                  L=(0.5, -0.6, -0.4, 0.85), feet=stand(0.45))),
        K(0.14, S(lt=(10, -18, 0), lt_p=(0, 0.0, 0), ut=(10, -10, 0), head=(-10, 10, 0), R=(0.6, 0.75, -0.2, 0.95),
                  rw=(-40, 0, 0), L=(-0.4, -0.6, 0.3, 0.85), feet=tiptoe(0.45)), snap=0.15,
          fx=[FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.5, color="second", motif="spark")]),
        # she points it out, far away: the goose hops off its dish
        K(0.22, S(lt=(-10, 6, 0), lt_p=(0, -0.35, 0), ut=(-4, 4, 0), R=(0.1, 0.35, -0.95, 0.95), rw=(-20, 0, 0),
                  L=(-0.5, -0.65, -0.3, 0.85), feet=lunge("R", 1.0)), hold=0.2,
          fx=[FX("summon", anchor="front", dist=40, count=1, size=5, dur=2.6, color="main"),
              FX("burst", anchor="front", dist=40, size=3.0, count=20, dur=0.8, color="accent", motif="star")]),
        # a crouch, beckoning with both hands: come here!
        K(0.22, S(lt=(-18, 0, 0), lt_p=(0, -1.0, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(0.3, -0.35, -0.9, 0.9),
                  rw=(50, 0, 0), L=(-0.3, -0.35, -0.9, 0.9), lw=(50, 0, 0), feet=squat(0.7)), ease="inout",
          label="gather", hold=0.15, tremble=1.4),
        K(0.16, S(lt=(-16, 0, 0), lt_p=(0, -0.95, 0), ut=(-4, 0, 0), head=(8, 0, 0), R=(-0.5, -0.3, -0.6, 0.65),
                  rw=(60, 0, 0), L=(0.5, -0.3, -0.6, 0.65), lw=(60, 0, 0), feet=squat(0.7)), ease="inout"),
        # a clap on a little hop: it comes waddling down the line, trampling
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, 0.6, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(-0.75, 0.1, -0.65, 0.88),
                  L=(0.75, 0.1, -0.65, 0.88), feet=air(0.35, 0.5), air=True), snap=0.15, hitstop=0.08, hit=True,
          label="release",
          fx=[FX("burst", anchor="hands", size=1.4, count=14, dur=0.4, color="accent", motif="star"),
              FX("trail", anchor="front", dist=30, dur=1.0, width=4.0, afterimages=4, color="main"),
              FX("debris", anchor="front", dist=30, count=14, size=1.6, dur=1.0)]),
        # she braces, arms flung wide to catch it, leaning back on her heel
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, -0.65, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.85, 0.25, -0.45, 0.95),
                 L=(-0.85, 0.25, -0.45, 0.95), feet=lunge("L", 1.1)), ease="in", hit=True,
          fx=[FX("debris", anchor="front", dist=14, count=14, size=1.6, dur=1.0),
              FX("burst", anchor="front", dist=12, size=2.4, count=18, dur=0.6, color="main", motif="star")]),
        # the catch: she hugs it and it spins her right round, bursting into the feast
        K(0.36, S(lt=(-4, 0, 0), lt_p=(0, -0.5, 0), ut=(-10, 0, 0), head=(-6, 0, 0), R=(-0.6, -0.35, -0.7, 0.9),
                  L=(0.6, -0.35, -0.7, 0.9), feet=stand(0.5)), spin=-360, hit=(-0.3, 0.0),
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=1.0, color="accent", motif="star", delay=-0.3),
              FX("ring", anchor="feet", radius=12, width=1.6, dur=0.6, color="main", delay=-0.3),
              FX("rays", anchor="feet", radius=16, count=7, height=120, dur=1.6, color="accent")]),
        # bouncing on her toes, hands clasped with delight
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, 0.1, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.15, -0.45, 0.9),
                  L=(0.86, -0.15, -0.45, 0.9), feet=tiptoe(0.4)), ease="inout", hold=0.35, tremble=1.2,
          fx=[FX("aura", anchor="root", size=1.6, dur=1.4, color="main"),
              FX("burst", anchor="root", size=3.0, count=18, dur=1.4, color="second", motif="spark")]),
    ], notes="Flourish strike, points out the goose, beckons, claps it on, catches it in a hug that spins her round."),
    strike=strike("line", knock="down", power=9, reach=40, width=8),
    hold_fx=[FX("ring", anchor="feet", radius=15, dur=0.4, width=1.0, loop=True, color="main"),
             FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== V: Candles That Became Stars
V = Move(
    tap=Clip([
        # on tiptoe she reaches the match up to the top candle of the tree
        K(0.3, S(lt=(12, 0, 0), lt_p=(0, 0.05, 0), ut=(10, 0, 0), head=(-20, 0, 0), R=(0.1, 0.9, -0.4, 0.95),
                 L=(0.75, -0.15, -0.6, 0.85), feet=tiptoe(0.45)), ease="inout", hold=0.2,
          fx=[FX("hero", shape="tree", species="fir", anchor="feet", dist=30, size=30, strike=1.4, dur=3.6,
                 color="main", color2="second"),
              FX("zone", anchor="front", dist=30, radius=40, dur=1.6, color="main")]),
        # kneeling, hands clasped at her chin: a wish
        K(0.3, S(lt=(-10, 0, 0), lt_p=(0, -1.4, 0), ut=(-6, 0, 0), head=(-14, 0, 0), R=(-0.85, 0.2, -0.5, 0.8),
                 L=(0.85, 0.2, -0.5, 0.8), feet=kneel("L")), ease="inout", label="gather", hold=0.3, tremble=1.0,
          fx=[FX("charge", anchor="hands", size=2.2, dur=0.6, color="main")]),
        # she flings her arms up as the candles lift into the sky as stars
        K(0.18, S(lt=(16, 0, 0), lt_p=(0, 0.8, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(0.55, 0.8, -0.2, 0.95),
                  rw=(-40, 0, 0), L=(-0.55, 0.8, -0.2, 0.95), lw=(-40, 0, 0), feet=air(0.35, 0.4), air=True),
          snap=0.15, label="release",
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=46, dur=1.2, color="main", motif="ember"),
              FX("rays", anchor="front", dist=30, radius=30, count=9, height=160, dur=2.0, color="second"),
              FX("flash", intensity=0.3, dur=0.12, color="core")]),
        # the stars fall: fluttering fingers coming down, right then left
        K(0.2, S(lt=(-6, -14, 0), lt_p=(0, -0.4, 0), ut=(-4, -8, 0), head=(-6, 0, 0), R=(0.5, -0.1, -0.85, 0.95),
                 rw=(50, 0, 0), L=(-0.5, 0.4, -0.75, 0.9), feet=lunge("R", 0.9)), ease="in", hitstop=0.08, hit=True,
          mark="Land",
          fx=[FX("meteor", anchor="front", dist=30, radius=40, count=14, size=3.0, dur=1.2, color="second"),
              FX("burst", anchor="front", dist=24, size=3.0, count=20, dur=0.6, color="second", motif="star")]),
        K(0.2, S(lt=(-6, 14, 0), lt_p=(0, -0.45, 0), ut=(-4, 8, 0), head=(-6, 0, 0), L=(-0.5, -0.1, -0.85, 0.95),
                 lw=(50, 0, 0), R=(0.5, 0.4, -0.75, 0.9), feet=lunge("L", 0.9)), ease="in", hitstop=0.08, hit=True,
          fx=[FX("burst", anchor="front", dist=36, size=3.0, count=20, dur=0.6, color="second", motif="star")]),
        # the last, brightest star: she points it down onto them
        K(0.12, S(lt=(-20, -6, 0), lt_p=(0, -0.75, 0), ut=(-8, -4, 0), head=(10, 0, 0), R=(0.2, 0.15, -0.95, 0.9),
                  L=(-0.75, -0.4, -0.2, 0.88), feet=lunge("R", 1.5)), snap=0.2, hitstop=0.18, hit=True,
          mark="Impact",
          fx=[FX("pillar", anchor="front", dist=34, radius=6, height=150, dur=0.9, sky=True, color="core"),
              FX("ring", anchor="front", dist=34, radius=12, width=2.4, dur=0.7, color="second"),
              FX("burst", anchor="front", dist=34, size=4.0, count=30, dur=0.9, color="core", motif="star"),
              FX("shake", intensity=0.6, dur=0.35)]),
        # hands to her chest, face lifted to the streak going up
        K(0.35, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-22, 0, 0), R=(-0.86, -0.2, -0.45, 0.9),
                  L=(0.86, -0.2, -0.45, 0.9), feet=stand(0.4)), ease="inout", hold=0.55, tremble=0.5,
          fx=[FX("burst", anchor="front", dist=30, size=6.0, count=30, dur=2.0, color="second", motif="star")]),
    ], notes="Lights the tree on tiptoe, kneels to wish, flings the candles up, flutters the stars down, points the last."),
    strike=strike("circle", knock="down", power=11, radius=40, centre=30),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.4, afterimages=2, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.2, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: The Whole Bundle at Once
F = Move(
    tap=Clip([
        # the hush: the snow stops in mid-air and she freezes, hugging herself, looking round
        K(0.4, S(lt=(-8, 14, 0), lt_p=(0, -0.4, 0), ut=(-12, 8, 0), head=(-6, -20, 0), R=(-0.86, -0.3, -0.4, 0.92),
                 L=(0.86, -0.3, -0.4, 0.92), feet=stand(0.35)), ease="inout", hold=0.5, tremble=0.4,
          fx=[FX("darken", intensity=0.6, dur=8.0),
              FX("burst", anchor="root", size=10.0, count=50, dur=2.0, color="second", motif="snow"),
              FX("ring", anchor="feet", radius=70, width=2.0, dur=1.2, color="second")]),
        # she kneels round the whole bundle, cupped in both hands at her chest
        K(0.35, S(lt=(-16, 0, 0), lt_p=(0, -1.4, 0), ut=(-12, 0, 0), head=(-14, 0, 0), R=(-0.7, -0.35, -0.6, 0.85),
                  L=(0.7, -0.35, -0.6, 0.85), feet=kneel("R")), ease="inout", hold=0.35, tremble=1.6,
          fx=[FX("charge", anchor="hands", size=4.0, dur=0.7, color="main"),
              FX("field", anchor="feet", radius=70, dur=5.0, color="main")]),
        # every match struck at once: a long sweep of both hands from right to left
        K(0.12, S(lt=(-20, -30, 0), lt_p=(0, -1.3, 0), ut=(-8, -20, 0), R=(0.85, -0.5, -0.1, 0.92),
                  L=(0.6, -0.55, -0.55, 0.88), feet=kneel("R"))),
        K(0.12, S(lt=(-18, 34, 0), lt_p=(0, -1.25, 0), ut=(-6, 22, 0), head=(6, -10, 0), R=(-0.7, -0.3, -0.6, 0.92),
                  L=(-0.9, -0.25, 0.1, 0.92), feet=kneel("R")), snap=0.15,
          fx=[FX("slash", anchor="root", radius=8, arc=180, tilt=-6, spin=1, width=1.6, dur=0.3, color="accent",
                 particles=True),
              FX("burst", anchor="hands", size=3.0, count=36, dur=0.6, color="accent", motif="spark")]),
        # the nova blooms from her cupped hands, lifted to the sky
        K(0.2, S(lt=(16, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(-20, 0, 0), R=(-0.4, 0.8, -0.45, 0.92),
                 L=(0.4, 0.8, -0.45, 0.92), feet=tiptoe(0.45)), snap=0.12, hitstop=0.3, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="main"),
              FX("burst", anchor="root", size=9.0, count=55, dur=1.1, color="core", motif="star"),
              FX("pillar", anchor="feet", radius=10, height=160, dur=1.0, color="main"),
              FX("hero", shape="giant", species="avatar", anchor="feet", dist=-6, size=40, strike=0.0, dur=5.0,
                 color="second", color2="main"),
              FX("shake", intensity=1.1, dur=0.8)]),
        # she reaches up with both arms like a child asking to be carried...
        K(0.3, S(lt=(10, 0, 0), lt_p=(0, 0.2, 0), ut=(10, 0, 0), head=(-18, 0, 0), R=(-0.25, 0.85, -0.45, 0.92),
                 L=(0.25, 0.85, -0.45, 0.92), feet=tiptoe(0.4)), ease="inout", mark="VFX_Lift", hold=0.2),
        # ...and is lifted high into the brightness, arms round her grandmother's neck
        K(0.7, S(lt=(-4, 0, 0), lt_p=(0, 3.4, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(-0.6, 0.45, -0.65, 0.85),
                 L=(0.6, 0.45, -0.65, 0.85), feet=air(0.2, 0.6), air=True), ease="inout", mark="VFX_Top",
          fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.2, color="second"),
              FX("lift", anchor="feet", radius=40, count=34, dur=2.0, color="second"),
              FX("aura", anchor="root", size=2.4, dur=4.0, color="second")]),
        # starlight rained down: a flick of the right hand, then the left
        K(0.18, S(lt=(-16, -12, 0), lt_p=(0, 3.3, 0), ut=(-8, -8, 0), head=(10, 0, 0), R=(0.35, -0.55, -0.75, 0.92),
                  rw=(-50, 0, 0), L=(0.6, 0.4, -0.65, 0.85), feet=air(0.25, 0.6), air=True), snap=0.15,
          hitstop=0.1, hit=True,
          fx=[FX("meteor", anchor="front", dist=20, radius=40, count=14, size=3.0, dur=1.2, color="second"),
              FX("burst", anchor="hand_r", size=1.6, count=16, dur=0.6, color="main", motif="star")]),
        K(0.18, S(lt=(-16, 12, 0), lt_p=(0, 3.3, 0), ut=(-8, 8, 0), head=(10, 0, 0), L=(-0.35, -0.55, -0.75, 0.92),
                  lw=(-50, 0, 0), R=(-0.6, 0.4, -0.65, 0.85), feet=air(0.25, 0.6), air=True), snap=0.15,
          hitstop=0.1, hit=True,
          fx=[FX("meteor", anchor="front", dist=30, radius=40, count=13, size=3.0, dur=1.2, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=16, dur=0.6, color="main", motif="star")]),
        # held up in the light, arms open, no cold at all
        K(0.4, S(lt=(8, 0, 0), lt_p=(0, 3.5, 0), ut=(8, 0, 0), head=(-12, 0, 0), R=(0.9, 0.25, -0.3, 0.95),
                 L=(-0.9, 0.25, -0.3, 0.95), feet=air(0.2, 0.4), air=True), ease="inout", hold=0.9, tremble=0.5,
          fx=[FX("burst", anchor="root", size=6.0, count=34, dur=2.0, color="second", motif="star")]),
        # and set gently down, hands folded at her heart
        K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), head=(-10, 0, 0), R=(-0.86, -0.2, -0.45, 0.9),
                 L=(0.86, -0.2, -0.45, 0.9), feet=stand(0.4)), ease="inout", mark="Land", hold=0.35,
          fx=[FX("ring", anchor="feet", radius=16, width=1.6, dur=0.8, color="second")]),
    ], notes="The hush; kneels round the bundle; strikes it all; the nova; lifted up high; rains starlight; set down."),
    strike=strike("circle", knock="back", power=14, at="VFX_Ultimate", radius=60),
    motion=rise("VFX_Lift", "VFX_Top", 25, 2.0),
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
             rw=(-30, 0, 0), L=(0.6, -0.6, -0.5, 0.95), legs=HUDDLE), snap=0.12, hold=0.5,
      fx=[FX("burst", anchor="hand_r", size=1.4, count=14, dur=0.6, color="main", motif="spark"),
          FX("charge", anchor="hand_r", size=2.0, dur=1.0, color="second")]),
    # a halo of match flames lights over her head, one ring at a time
    K(0.4, S(lt=(4, 0, 0), lt_p=(0, -2.6, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(-0.8, 0.3, -0.5, 0.82),
             L=(0.8, 0.3, -0.5, 0.82), legs=HUDDLE), ease="inout", hold=0.6, tremble=0.5,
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

KIT = Kit("The Little Match Girl", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          notes="The Little Match Girl v4: small and cold, every match brighter than the last.")
