"""The Boy Who Cried Wolf (Fable, a shepherd's crook): Wolf! Wolf!

v5: the Fake, Fake, Real tally and his Doubt show over his head and on the HUD; the Lie gets a tell (CrossedFingers)
and the failed cry at 3 Doubt its own clip (CryFails); Z, V and F are re-cut into recasts from v4's own second beats.
  M1   three sweeping crook swings (a high backhand from over the left shoulder, an overhead bonk from a hop, a low
       golf-swing scoop onto the toes) and the two-handed hook: lunging low, he hooks a leg and yanks it 5 studs in.
  Z    Cry from the Hilltop: hops onto a rock, shades his eyes, cups his hands and leans back, then "WOLF!" thrown
       forward on one leg (stage 1) | recast: Sic 'Em!, he points the crook and the wolf lunges again | tail: doubles
       over laughing.
  X    The Villagers Come Running: waves the crook like a flag, calls with a hand cupped and the crook held high,
       points out the spot, slams the crook down as they converge (stage 1) | tail: folds his arms, smug.
  C    This Time It's Real: a sly "shh", glances left and right at the fakes, a low spinning sweep that turns them all
       real, two thrusts that send them in (stage 1) | tail: the crook raised in triumph.
  V    The Wolf Scatters the Flock: crouched with the crook across his knees, three cries on three hops (left, right,
       forward), a leaping crook swing as the Real wolf launches (stage 1) | recast: Herd Them!, a herding spin turns
       the flock inward | tail: he watches, shading his eyes.
  F    Nobody Came: plants the crook and cries with all his might, drops to his knees screaming at a red sky, looks
       round for help, slumps, the alpha bursts out and he stumbles back (stage 1) | recast: Hunt!, he rallies,
       points, swings | tail: kneels on the crook.
  Awaken  The Warning Heard: kneeling with the crook across his lap, he raises the battered horn and blows a long note,
       slams the crook down to light the beacon, springs up spinning with it held high like a torch, lands ready.
  Extras  CrossedFingers (the Lie's tell, upper body), CryFails (the cry that fails at 3 Doubt).
"""
from powers_v4_lib import *  # noqa: F401,F403

CUP_R = (-0.6, 0.6, -0.5, 0.55)          # both hands cupped round the mouth (the crook pointing up out of the fist)
CUP_L = (0.6, 0.6, -0.5, 0.55)
SHADE = (0.55, 0.65, -0.35, 0.62)        # left hand over the brow
CROOK_UP = (0.15, 1, 0.3)                # crook aim while the right hand is at his mouth

# =========================================================================================== M1: crook swings and hook
M1 = [
    # 1. a high backhand: wound over the left shoulder, swept out to the right at head height
    Clip([
        K(0.13, S(lt=(4, 22, 0), lt_p=(0, -0.3, 0), ut=(6, 36, 0), R=(-0.6, 0.7, 0.1, 0.75), aim=(-0.5, 0.6, 0.6),
                  feet=lunge("R", 1.25)), ease="inout"),
        K(0.08, S(lt=(-10, -18, 0), lt_p=(0, -0.55, 0), ut=(-4, -36, 0), head=(6, 0, 0), R=(0.9, 0.3, -0.4, 1),
                  aim=(0.85, 0.35, -0.4), feet=lunge("R", 1.3)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.12", sfx=["the_boy_who_cried_wolf/crook_swish"],
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=-15, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=10, dur=0.4, color="second", motif="smoke")]),
        K(0.15, S(lt=(-6, -16, 0), lt_p=(0, -0.5, 0), ut=(-2, -30, 0), R=(0.85, 0.15, -0.35, 0.95),
                  aim=(0.8, 0.2, -0.5), feet=lunge("R", 1.3)), hold=0.08),
    ], notes="High backhand from over the left shoulder, swept out right at head height."),
    # 2. a hop, the crook overhead, bonked straight down
    Clip([
        K(0.13, S(lt=(12, 0, 0), lt_p=(0, 0.6, 0), ut=(12, 0, 0), R=(0.15, 1, 0.3, 1), aim=(0, 0.5, 0.9),
                  feet=air(0.5, 0.6), air=True)),
        K(0.09, S(lt=(-28, 0, 0), lt_p=(0, -0.65, 0), ut=(-12, 0, 0), head=(16, 0, 0), R=(0.1, -0.35, -0.9, 1),
                  aim=(0, -0.75, -0.65), feet=lunge("L", 1.3)), ease="in", snap=0.15, hitstop=0.07, hit=True,
          mark="ComboWindow@+0.12", sfx=["the_boy_who_cried_wolf/crook_thwack"],
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=88, spin=-1, width=1.3, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.2, count=12, dur=0.4, color="second", motif="smoke")]),
        K(0.15, S(lt=(-20, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.15, -0.45, -0.8, 0.95),
                  aim=(0, -0.8, -0.6), feet=lunge("L", 1.25)), hold=0.08),
    ], notes="A hop with the crook overhead, bonked straight down."),
    # 3. a golf-swing scoop: from low behind on the right to high in front, rising onto the toes
    Clip([
        K(0.13, S(lt=(-16, -24, 0), lt_p=(0, -0.6, 0), ut=(-8, -32, 0), R=(0.5, -0.85, 0.4, 0.95),
                  aim=(0.3, -0.7, 0.65), feet=wide(1.0))),
        K(0.09, S(lt=(8, 12, 0), lt_p=(0, -0.1, 0), ut=(10, 24, 0), head=(-6, 0, 0), R=(-0.2, 0.8, -0.55, 1),
                  aim=(-0.2, 0.85, -0.45), feet=tiptoe(0.7)), snap=0.2, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.12", sfx=["the_boy_who_cried_wolf/crook_swish"],
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=72, spin=1, width=1.3, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.0, count=10, dur=0.4, color="accent", motif="ember")]),
        K(0.16, S(lt=(4, 10, 0), lt_p=(0, -0.15, 0), ut=(6, 18, 0), R=(-0.15, 0.7, -0.6, 0.95),
                  aim=(-0.15, 0.8, -0.55), feet=tiptoe(0.7)), hold=0.08),
    ], notes="A golf-swing scoop from low behind to high in front, onto the toes."),
    # 4. the hook: a low lunge to hook a leg, then a two-handed yank back, weight thrown onto the back foot
    Clip([
        K(0.14, S(lt=(-30, 0, 0), lt_p=(0, -0.6, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(0.15, -0.3, -0.95, 1),
                  aim=(0, -0.35, -1), feet=lunge("L", 1.6)), snap=0.1, hitstop=0.06, hit=True,
          sfx=["the_boy_who_cried_wolf/crook_thwack"],
          fx=[FX("tether", anchor="hands", dist=6, width=0.8, dur=0.4, color="main")]),
        K(0.12, S(lt=(18, 0, 0), lt_p=(0, -0.45, 0.35), ut=(14, 0, 0), head=(-8, 0, 0), R=(0.2, -0.2, -0.35, 0.5),
                  aim=(0, 0.4, -1), feet=lunge("L", 1.4)), snap=0.2, hitstop=0.1,
          fx=[FX("burst", anchor="front", dist=3, size=2.0, count=18, dur=0.6, color="second", motif="smoke"),
              FX("ring", anchor="front", dist=4, radius=5, dur=0.4, width=1.0, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.18, S(lt=(10, 0, 0), lt_p=(0, -0.4, 0.3), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.25, -0.25, -0.4, 0.55),
                  aim=(0, 0.5, -1), feet=lunge("L", 1.35)), hold=0.18),
    ], notes="A low lunging hook on a leg, then a two-handed yank back; 0.4 s stagger."),
]

# =========================================================================================== Z: Cry from the Hilltop
# Stage 1: a hop onto a rock, a look under his hand, a deep breath with his hands cupped, then "WOLF!" (a text cue
# over his head) thrown forward on one leg: the cycle's wolf bursts out of the grass and lunges. Recast (on hit):
# Sic 'Em!, he points the crook and the same wolf lunges at a second enemy of his aim. Tail: doubled over laughing.
# the hold, Run down to the village: out of the deep breath he bolts, crying "WOLF!" all the way, the crook waving
# over his head and glancing back at the wolf racing at his heels (it lunges at the first enemy within 10 studs of his
# path); 40 studs in 0.8 s, then a skid to a stop. Tail: hands on his knees, then a cheeky grin back over his shoulder.
def _stride(front):
    back = "L" if front == "R" else "R"
    sx = 1 if front == "R" else -1
    return {front: (sx * 0.4, -0.95, 0), back: (-sx * 0.4, 0.95, 0.6, 50)}


Z_RUN = Clip([
    # bolting: pitched forward, the crook flung up, crying out
    K(0.1, S(lt=(-26, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), head=(20, 0, 0), R=(0.45, 0.8, 0.1, 0.95),
             aim=(0.2, 1, 0.2), one_hand=True, L=(-0.3, 0.6, -0.5, 0.8), feet=lunge("L", 1.35)), ease="in",
      hit=(0.0, 0.75), tier="Medium", mark="VFX_Run", sfx=["the_boy_who_cried_wolf/wolf_burst"],
      fx=[FX("ring", anchor="head", radius=8, dur=0.5, width=0.8, air=True, color="main"),
          FX("summon", anchor="root", count=1, size=4, dur=1.4, color="main"),
          FX("trail", anchor="root", dur=0.9, width=2.0, afterimages=3, color="main"),
          FX("burst", anchor="feet", size=2.0, count=14, dur=0.6, color="second", motif="smoke")]),
    # running: the crook waving high, glancing back over his shoulder at the wolf
    K(0.13, S(lt=(-20, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 14, 0), head=(10, 50, 0), R=(0.6, 0.75, 0.1, 0.95),
              aim=(0.3, 1, 0.1), one_hand=True, L=(-0.2, 0.2, -0.85, 0.8), feet=_stride("R")), ease="out"),
    K(0.11, S(lt=(-18, 0, 0), lt_p=(0, 0.25, 0), ut=(-4, 6, 0), head=(14, 20, 0), R=(0.55, 0.3, 0.4, 0.9),
              aim=(0.3, 0.6, 0.7), one_hand=True, L=(-0.3, 0.4, -0.6, 0.8), feet=air(0.4, 0.5), air=True)),
    # the other foot, the free hand flung up, crying out again
    K(0.13, S(lt=(-22, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, 0, 0), head=(18, 0, 0), R=(0.55, -0.3, 0.7, 0.95),
              aim=(0.3, -0.2, 0.9), one_hand=True, L=(-0.5, 0.8, 0.0, 0.9), feet=_stride("L")), ease="out",
      sfx=[SFX("the_boy_who_cried_wolf/wolf_call", delay=0.02)],
      fx=[FX("ring", anchor="head", radius=6, dur=0.4, width=0.6, air=True, color="main")]),
    K(0.11, S(lt=(-18, 0, 0), lt_p=(0, 0.25, 0), ut=(-4, 6, 0), head=(14, 20, 0), R=(0.55, 0.3, 0.4, 0.9),
              aim=(0.3, 0.6, 0.7), one_hand=True, L=(-0.3, 0.4, -0.6, 0.8), feet=air(0.4, 0.5), air=True)),
    K(0.13, S(lt=(-20, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 14, 0), head=(10, 50, 0), R=(0.6, 0.75, 0.1, 0.95),
              aim=(0.3, 1, 0.1), one_hand=True, L=(-0.2, 0.2, -0.85, 0.8), feet=_stride("R")), ease="out"),
    # a skid to a stop, leaning back, arms out for balance
    K(0.16, S(lt=(12, 0, 0), lt_p=(0, -0.5, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.9, 0.2, -0.2, 1),
              aim=(0.8, 0.5, -0.3), one_hand=True, L=(-0.9, 0.3, -0.1, 1), feet=lunge("R", 1.4)), ease="out",
      mark="VFX_RunEnd",
      fx=[FX("burst", anchor="feet", size=2.6, count=20, dur=0.8, color="second", motif="smoke"),
          FX("ring", anchor="feet", radius=5, width=1.0, dur=0.4, color="second")]),
    K(0.12, S(lt=(6, 0, 0), lt_p=(0, -0.45, 0), ut=(2, 0, 0), head=(0, 0, 0), R=(0.85, 0.05, -0.2, 0.95),
              aim=(0.7, 0.4, -0.4), one_hand=True, L=(-0.85, 0.1, -0.1, 0.95), feet=lunge("R", 1.35)),
      ease="inout", hold=0.06),
    Tail("He catches his breath, hands on his knees and the crook across them, then grins back over his shoulder."),
    K(0.25, S(lt=(-28, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.35, -0.75, -0.35, 0.72),
              aim=(-1, -0.05, -0.1), one_hand=True, L=(-0.35, -0.75, -0.35, 0.72), feet=wide(0.8)),
      ease="inout", hold=0.35, tremble=1.6),
    K(0.25, S(lt=(-4, 0, 0), lt_p=(0, -0.15, 0), ut=(0, 15, 0), head=(4, 45, 0), R=(0.35, 0.5, -0.15, 0.45),
              aim=(-0.3, 0.4, 0.85), one_hand=True, L=(-0.3, -1, 0.06, 0.95), feet=stand(0.6)), ease="inout",
      hold=0.4),
], notes="Hold, Run down to the village: he bolts crying 'WOLF!' with the crook waving, glancing back at the wolf at "
         "his heels, 40 studs, and skids to a stop; tail: hands on his knees, then a grin back.")

Z = Move(
    tap=Clip([
        # a hop up onto a rock
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, 0.9, 0), ut=(6, 0, 0), R=(0.3, 0.4, -0.3, 0.7), aim=(0, 1, 0), one_hand=True,
                  L=(-0.4, 0.5, -0.2, 0.7), feet=air(0.5, 0.7), air=True), ease="out"),
        # on his toes, crook planted, shading his eyes
        K(0.12, S(lt=(-4, 15, 0), lt_p=(0, -0.1, 0), ut=(0, 10, 0), head=(4, -8, 0), R=(0.4, -0.6, -0.4, 0.75),
                  aim=(0.05, -1, -0.1), one_hand=True, L=SHADE, feet=tiptoe(0.6)), ease="in", hold=0.1),
        # a deep breath: hands cupped, leaning back
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(16, 0, 0), head=(10, 0, 0), R=CUP_R, aim=CROOK_UP,
                  one_hand=True, L=CUP_L, feet=wide(0.8)), ease="inout", label="gather", hold=0.14, tremble=2.0,
          sfx=["the_boy_who_cried_wolf/wolf_call"],
          fx=[FX("charge", anchor="head", size=2.4, dur=0.3, color="main")]),
        # "WOLF!": thrown forward onto one leg; the wolf bursts out of the grass and lunges
        K(0.08, S(lt=(-24, 0, 0), lt_p=(0, -0.04, 0), ut=(-10, 0, 0), head=(22, 0, 0), R=(-0.55, 0.55, -0.6, 0.55),
                  aim=(0.3, 1, -0.2), one_hand=True, L=(0.55, 0.55, -0.6, 0.55), feet=one_leg("L"),
                  legs={"RightUpperLeg": (-30, 0, 0), "RightLowerLeg": (-70, 0, 0)}),
          snap=0.2, hitstop=0.12, hit=(0.0, 0.1), label="release", sfx=[SFX("the_boy_who_cried_wolf/wolf_burst",
                                                                             delay=0.08)],
          fx=[FX("ring", anchor="head", radius=8, dur=0.5, width=0.8, air=True, color="main"),
              FX("cone", anchor="head", length=20, angle=30, dur=0.4, color="main"),
              FX("summon", anchor="front", dist=50, count=1, size=4, dur=1.6, color="main"),
              FX("burst", anchor="front", dist=50, size=3.0, count=26, dur=0.8, color="main", motif="smoke"),
              FX("ring", anchor="front", dist=50, radius=15, dur=0.6, width=1.4, color="main"),
              FX("shake", intensity=0.25, dur=0.2)]),
        # down off the one leg, still leaning after it
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), head=(16, 0, 0), R=(-0.4, 0.4, -0.6, 0.55),
                  aim=(0.3, 1, -0.2), one_hand=True, L=(0.05, 0.05, -0.5, 0.6), feet=lunge("L", 1.0)),
          ease="inout", hold=0.05),
        Cut("Sic 'Em!", window=0.6, on_hit=True,
            strike=strike("circle", knock="none", power=4, radius=15, centre=70),
            notes="He points the crook: the same wolf lunges at a second enemy of his aim within 15 studs (Real: a "
                  "tier 1 nip and 0.3 s stun; Fake: a second 1.5 s taunt)."),
        # he points the crook as the wolf turns and lunges again
        K(0.1, S(lt=(-14, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), head=(12, 0, 0), R=(0.15, 0.15, -1, 1),
                 aim=(0, 0.05, -1), one_hand=True, L=(-0.5, -0.3, 0.4, 0.7), feet=lunge("L", 1.3)),
          snap=0.15, hitstop=0.1, payoff=True, hit=True, sfx=["the_boy_who_cried_wolf/fang_snap"],
          fx=[FX("burst", anchor="front", dist=50, size=2.4, count=20, dur=1.0, color="second", motif="smoke"),
              FX("trail", anchor="front", dist=50, dur=0.4, width=2.0, afterimages=3, color="main"),
              FX("ring", anchor="front", dist=55, radius=6, dur=0.5, width=1.0, color="accent")]),
        K(0.14, S(lt=(-12, 0, 0), lt_p=(0, -0.42, 0), ut=(-4, 0, 0), head=(10, 0, 0), R=(0.2, 0.1, -0.95, 0.95),
                  aim=(0, 0.1, -1), one_hand=True, L=(-0.45, -0.35, 0.35, 0.7), feet=lunge("L", 1.25)),
          ease="inout", hold=0.06),
        Tail("He doubles over laughing, slapping his knee."),
        K(0.25, S(lt=(-30, 0, 0), lt_p=(0, -0.45, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.3, -0.7, -0.35, 0.65),
                  aim=(0.1, -0.6, -0.8), one_hand=True, L=(-0.35, -0.45, -0.45, 0.55), feet=wide(0.8)),
          ease="inout", hold=0.6, tremble=2.6,
          fx=[FX("burst", anchor="head", size=1.4, count=10, dur=0.8, color="second", motif="smoke")]),
    ], notes="Hops onto a rock, shades his eyes, cups his hands, 'WOLF!' on one leg | Sic 'Em!: points the crook | "
             "tail: doubles over laughing."),
    strike=strike("circle", knock="none", power=6, radius=15, centre=70),
    # the hold (Z_RUN), Run down to the village: a 40-stud sprint in 0.8 s; the wolf at his heels lunges at the first
    # enemy within 10 studs of his path
    release=Z_RUN,
    release_strike=strike("line", knock="none", power=6, reach=40, width=20, first_only=True),
    release_motion=dash("VFX_Run", "VFX_RunEnd", 40),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=2, loop=True, color="main"),
             FX("ring", anchor="head", radius=6, dur=0.4, width=0.6, air=True, loop=True, color="main")],
)

# =========================================================================================== X: The Villagers Come Running
# Stage 1: the crook waved overhead like a flag, the call with a hand cupped, he points out the spot (the villagers
# pour over the rim) and slams the crook butt down as they converge 0.6 s later. Tail: arms folded, smug.
X = Move(
    tap=Clip([
        # the crook waved overhead like a flag, side to side
        K(0.14, S(lt=(0, 0, 16), lt_p=(0, -0.2, 0), ut=(4, 0, 12), head=(4, 0, -8), R=(0.2, 1, 0.05, 1),
                  aim=(-0.6, 0.8, 0), one_hand=True, L=(-0.85, 0.5, 0, 0.95), feet=wide(1.0))),
        K(0.16, S(lt=(0, 0, -16), lt_p=(0, -0.25, 0), ut=(4, 0, -12), head=(4, 0, 8), R=(0.6, 0.85, 0.05, 1),
                  aim=(0.7, 0.7, 0), one_hand=True, L=(-0.3, 1, 0, 0.95), feet=wide(1.0)), ease="inout",
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=0.5, color="main", motif="ember")]),
        # the call: crook high in one hand, the other cupped at his mouth, on his toes
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(0.35, 1, 0, 1), aim=(0.1, 1, 0),
                  one_hand=True, L=CUP_L, feet=tiptoe(0.65)), label="gather", hold=0.1, tremble=2.0,
          sfx=["the_boy_who_cried_wolf/villagers_rush"],
          fx=[FX("ring", anchor="head", radius=7, dur=0.4, width=0.7, air=True, color="main"),
              FX("charge", anchor="tip", size=2.0, dur=0.3, color="main")]),
        # he points out the spot: the villagers pour in from the rim (trampled grass marks the circle)
        K(0.08, S(lt=(-16, 10, 0), lt_p=(0, -0.4, 0), ut=(-6, 8, 0), head=(10, 0, 0), R=(0.15, 0.15, -1, 1),
                  aim=(0, -0.15, -1), one_hand=True, L=(-0.5, -0.3, 0.4, 0.7), feet=lunge("L", 1.4)),
          snap=0.2, label="release", hold=0.45,
          fx=[FX("hero", shape="army", species="army", anchor="feet", dist=40, size=30, strike=0.6, dur=2.0,
                 color="main", color2="second"),
              FX("ring", anchor="front", dist=40, radius=30, dur=0.6, width=1.5, color="accent")]),
        # as they converge he slams the crook butt down
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -0.68, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.1, -0.3, -0.55, 0.7),
                  aim=(0, -1, -0.2), one_hand=True, L=(-0.7, -0.2, 0.3, 0.85), feet=squat(1.1)), ease="in",
          tier="Heavy", hit=True, sfx=["the_boy_who_cried_wolf/villagers_stomp"],
          fx=[FX("ring", anchor="front", dist=40, radius=30, dur=0.6, width=3.0, color="main"),
              FX("burst", anchor="front", dist=40, size=4.0, count=36, dur=0.9, color="main", motif="ember"),
              FX("cracks", anchor="front", dist=40, radius=12, dur=1.4, color="main"),
              FX("shake", intensity=0.6, dur=0.3)]),
        Tail("Arms folded, the crook tucked under one, chin up: told you."),
        # up out of the squat, the crook pulled up against his chest
        K(0.16, S(lt=(0, -8, 0), lt_p=(0, -0.3, 0), ut=(4, -5, 0), head=(4, 6, 0), R=(0.1, -0.05, -0.5, 0.55),
                  aim=(0.25, 0.85, 0.45), one_hand=True, L=(-0.3, -0.4, -0.2, 0.6), feet=stand(0.8)), ease="out"),
        K(0.2, S(lt=(6, -15, 0), lt_p=(0, -0.2, 0), ut=(8, -10, 0), head=(4, 12, 4), R=(-0.4, -0.15, -0.5, 0.5),
                 aim=(0.4, 0.5, 0.75), one_hand=True, L=(0.4, -0.05, -0.5, 0.5), feet=stand(0.75)), ease="inout",
          hold=0.55,
          fx=[FX("burst", anchor="front", dist=40, size=3.0, count=18, dur=1.4, color="accent", motif="ember")]),
    ], notes="Waves the crook like a flag, calls on tiptoe, points, slams it down as they converge | tail: smug."),
    strike=strike("circle", knock="pull", power=10, radius=30, centre=40),
    # the hold: the villagers search the hill, lanterns sweeping a 40-stud circle round him for 4 s; the first enemy
    # revealed is struck by their sticks (tier 3)
    release_strike=strike("circle", knock="none", power=6, radius=40, centre=0, duration=4, reveal=True),
    hold_fx=[FX("zone", anchor="feet", radius=40, dur=0.4, loop=True, color="accent"),
             FX("ring", anchor="feet", radius=40, dur=0.4, width=0.6, loop=True, color="main")],
)

# =========================================================================================== C: This Time It's Real
# Stage 1: a sly "shh", glances at the fakes left and right, a low spinning sweep that turns them all Real, two
# thrusts that send them in (the second bite on one target is the Payoff). Tail: the crook raised in triumph.
C = Move(
    tap=Clip([
        # "shh": a finger to his lips, hunched and sly
        K(0.2, S(lt=(-10, -10, 0), lt_p=(0, -0.45, 0), ut=(-10, -8, 0), head=(-4, 10, 0), R=(0.45, -0.6, -0.25, 0.75),
                 aim=(0.1, 1, 0.05), one_hand=True, L=(0.55, 0.55, -0.55, 0.52), lw=(0, 0, 0), feet=stand(0.6)),
          ease="inout", label="gather", hold=0.14, tremble=0.8, sfx=["the_boy_who_cried_wolf/sneak"],
          fx=[FX("charge", anchor="head", size=1.4, dur=0.3, color="main")]),
        # a glance at the fakes to his left, then to his right
        K(0.13, S(lt=(-8, 25, 0), lt_p=(0, -0.45, 0), ut=(-8, 10, 0), head=(0, 30, 0), R=(0.45, -0.6, -0.25, 0.75),
                  aim=(0.1, 1, 0.05), one_hand=True, L=(0.5, 0.5, -0.55, 0.52), lw=(0, 0, 0), feet=stand(0.6)),
          ease="inout", hold=0.04),
        K(0.13, S(lt=(-8, -25, 0), lt_p=(0, -0.45, 0), ut=(-8, -10, 0), head=(0, -30, 0), R=(0.45, -0.6, -0.25, 0.75),
                  aim=(0.1, 1, 0.05), one_hand=True, L=(0.5, 0.5, -0.55, 0.52), lw=(0, 0, 0), feet=stand(0.6)),
          ease="inout", hold=0.04),
        # a low spinning sweep of the crook: every fake flashes crimson and grows fangs
        K(0.28, S(lt=(-12, 0, 0), lt_p=(0, -0.62, 0), ut=(-6, 0, 0), R=(0.95, -0.15, -0.2, 1), aim=(1, -0.1, -0.1),
                  one_hand=True, L=(-0.8, 0, -0.2, 0.8), feet=wide(1.0)), ease="inout", spin=-360, hit=(-0.2, 0.02),
          hitstop=0.05, label="release", sfx=[SFX("the_boy_who_cried_wolf/turn_real", delay=-0.2)],
          fx=[FX("slash", anchor="root", radius=20, arc=360, tilt=2, spin=-1, width=2.0, dur=0.32, color="main",
                 particles=True, delay=-0.24),
              FX("ring", anchor="feet", radius=20, dur=0.6, width=1.6, color="main"),
              FX("burst", anchor="root", size=3.0, count=26, dur=0.8, color="main", motif="note"),
              FX("flash", intensity=0.2, dur=0.12, color="main")]),
        # two thrusts of the crook, left then right: go!
        K(0.08, S(lt=(-14, 30, 0), lt_p=(0, -0.5, 0), ut=(-6, 25, 0), head=(6, 0, 0), R=(-0.2, 0.05, -1, 1),
                  aim=(-0.1, 0, -1), one_hand=True, L=(-0.6, -0.2, 0.5, 0.75), feet=lunge("L", 1.4)),
          snap=0.2, hitstop=0.1, hit=True, sfx=["the_boy_who_cried_wolf/fang_snap"],
          fx=[FX("burst", anchor="front", dist=14, size=2.4, count=22, dur=0.6, color="main", motif="smoke"),
              FX("ring", anchor="front", dist=14, radius=5, dur=0.4, width=1.0, color="accent")]),
        K(0.1, S(lt=(-14, -15, 0), lt_p=(0, -0.5, 0), ut=(-6, -35, 0), head=(6, 0, 0), R=(0.3, 0.05, -1, 1),
                 aim=(0.1, 0, -1), one_hand=True, L=(-0.35, -0.5, 0.45, 0.75), feet=lunge("L", 1.4)),
          snap=0.2, tier="Heavy", payoff=True, hit=True, sfx=["the_boy_who_cried_wolf/fang_snap"],
          fx=[FX("burst", anchor="front", dist=14, size=2.4, count=22, dur=0.6, color="main", motif="smoke"),
              FX("ring", anchor="front", dist=14, radius=5, dur=0.4, width=1.0, color="accent"),
              FX("shake", intensity=0.35, dur=0.2)]),
        Tail("The crook raised in triumph, a fist on his hip, on his toes."),
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, 0.0, 0), ut=(12, 0, 0), head=(4, 0, 0), R=(0.25, 1, 0, 1), aim=(0.1, 1, 0.1),
                  one_hand=True, L=(-0.35, -0.75, 0.25, 0.7), feet=tiptoe(0.65)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="tip", size=2.0, count=16, dur=1.0, color="accent", motif="note")]),
    ], notes="A sly 'shh', glances at the fakes, a low spin turns them real, two thrusts send them in | tail: crook "
             "raised."),
    strike=strike("circle", knock="none", power=8, radius=20),
    # the hold, Only joking: every Real wolf vanishes in a 12-stud wool burst (blind 1 s): no bite, no damage
    release_strike=strike("circle", knock="none", power=0, radius=12, blind=1.0, at_real_wolves=True, damage=False),
    hold_fx=[FX("burst", anchor="root", size=2.0, count=10, dur=0.4, loop=True, color="second", motif="smoke"),
             FX("charge", anchor="head", size=1.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: The Wolf Scatters the Flock
# Stage 1: crouched with the crook across his knees, three cries in one breath on three hops (left, right, forward):
# three wolves streak in, and a leaping crook swing as the Real one launches its target. Recast: Herd Them!, a low
# herding spin turns the bolting flock so the sheep shove enemies toward the zone's centre. Tail: he watches.
V = Move(
    tap=Clip([
        # crouched with the crook held across his knees, ready
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.55, -0.45, -0.45, 0.75),
                  aim=(-0.6, 0.75, -0.2), feet=squat(1.0)), ease="inout", label="gather", hold=0.1, tremble=1.8,
          fx=[FX("charge", anchor="head", size=2.0, dur=0.3, color="main"),
              FX("ring", anchor="front", dist=60, radius=30, dur=1.0, width=1.0, color="main")]),
        # cry one: a hop turned to the left
        K(0.12, S(lt=(4, 45, 0), lt_p=(0, 0.8, 0), ut=(8, 10, 0), head=(10, 0, 0), R=CUP_R, aim=CROOK_UP,
                  one_hand=True, L=CUP_L, feet=air(0.5, 0.6), air=True), snap=0.15, label="release",
          sfx=["the_boy_who_cried_wolf/wolf_call"],
          fx=[FX("ring", anchor="head", radius=6, dur=0.4, width=0.6, air=True, color="main"),
              FX("burst", anchor="front", dist=20, size=2.0, count=14, dur=0.6, color="second", motif="dust")]),
        K(0.08, S(lt=(-6, 20, 0), lt_p=(0, -0.5, 0), ut=(-2, 5, 0), R=CUP_R, aim=CROOK_UP, one_hand=True, L=CUP_L,
                  feet=wide(0.9)), ease="in"),
        # cry two: a hop turned to the right
        K(0.12, S(lt=(4, -45, 0), lt_p=(0, 0.8, 0), ut=(8, -10, 0), head=(10, 0, 0), R=CUP_R, aim=CROOK_UP,
                  one_hand=True, L=CUP_L, feet=air(0.5, 0.6), air=True), snap=0.15,
          sfx=["the_boy_who_cried_wolf/wolf_call"],
          fx=[FX("ring", anchor="head", radius=6, dur=0.4, width=0.6, air=True, color="main"),
              FX("burst", anchor="front", dist=20, size=2.0, count=14, dur=0.6, color="second", motif="dust")]),
        K(0.08, S(lt=(-6, -20, 0), lt_p=(0, -0.5, 0), ut=(-2, -5, 0), R=CUP_R, aim=CROOK_UP, one_hand=True,
                  L=CUP_L, feet=wide(0.9)), ease="in"),
        # cry three, straight ahead and loudest: the three wolves streak in
        K(0.1, S(lt=(-18, 0, 0), lt_p=(0, 0.1, 0), ut=(-8, 0, 0), head=(22, 0, 0), R=CUP_R, aim=CROOK_UP,
                 one_hand=True, L=CUP_L, feet=tiptoe(0.7)), hold=0.1, tremble=2.0,
          sfx=["the_boy_who_cried_wolf/wolf_call"],
          fx=[FX("hero", shape="beast", species="wolf", anchor="feet", dist=30, size=14, strike=0.4, dur=1.8,
                 color="main", color2="second"),
              FX("ring", anchor="head", radius=9, dur=0.5, width=0.9, air=True, color="main"),
              FX("trail", anchor="front", dist=30, dur=0.6, width=3.0, afterimages=3, color="second")]),
        # a leap with the crook swung up and over as the Real wolf launches its target
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.2, 1, 0.2, 1),
                  aim=(0, 0.7, 0.7), feet=air(0.6, 0.8), air=True)),
        K(0.05, S(lt=(-6, 0, 0), lt_p=(0, 0.9, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.15, 0.75, -0.55, 1),
                  aim=(0, 0.35, -0.95), feet=air(0.6, 0.6), air=True), ease="linear"),
        K(0.07, S(lt=(-24, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.1, -0.2, -0.95, 1),
                  aim=(0, -0.5, -0.85), feet=lunge("L", 1.4)), ease="in", tier="Heavy", hit=(-0.04, 0.0),
          sfx=["the_boy_who_cried_wolf/fang_snap", SFX("the_boy_who_cried_wolf/flock", delay=0.1)],
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=30, dur=0.8, color="main", motif="bolt"),
              FX("ring", anchor="front", dist=30, radius=30, dur=0.7, width=2.0, color="main"),
              FX("burst", anchor="front", dist=30, size=3.0, count=24, dur=1.0, color="second", motif="smoke",
                 delay=0.1),
              FX("shake", intensity=0.5, dur=0.3)]),
        Cut("Herd Them!", window=0.7,
            strike=strike("circle", knock="pull", power=10, radius=30, centre=60, damage=False),
            notes="A low herding spin of the crook turns the bolting flock: the sheep shove everyone in the zone 10 "
                  "studs toward its centre instead of outward, onto the lingering fakes."),
        # the flock turns: a low herding spin of the crook
        K(0.28, S(lt=(-14, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), R=(0.9, -0.35, -0.2, 1), aim=(0.9, -0.4, -0.1),
                  one_hand=True, L=(-0.85, -0.1, -0.1, 0.85), feet=wide(1.1)), spin=360, hit=(-0.18, 0.0),
          hitstop=0.08, sfx=[SFX("the_boy_who_cried_wolf/flock", delay=-0.18)],
          fx=[FX("burst", anchor="root", size=4.0, count=34, dur=1.0, color="second", motif="smoke", delay=-0.2),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="second", delay=-0.2),
              FX("ring", anchor="front", dist=60, radius=30, dur=0.6, width=2.0, color="second")]),
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-4, 0, 0), R=(0.85, -0.3, -0.25, 0.95),
                  aim=(0.85, -0.35, -0.2), one_hand=True, L=(-0.8, -0.15, -0.1, 0.8), feet=wide(1.05)),
          ease="inout", hold=0.06),
        Tail("He shades his eyes, crook on his shoulder, watching the flock scatter."),
        K(0.25, S(lt=(-4, -15, 0), lt_p=(0, -0.15, 0), ut=(0, -10, 0), head=(4, 12, 0), R=(0.45, 0.25, -0.15, 0.5),
                  aim=(0.3, 0.5, 0.8), one_hand=True, L=SHADE, feet=stand(0.7)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=18, dur=1.4, color="second", motif="dust")]),
    ], notes="Crouched, three cries on three hops (left, right, forward), a leaping swing | Herd Them!: a herding "
             "spin | tail: watching."),
    strike=strike("circle", knock="up", power=12, radius=30, centre=60),
    # the hold (all wolves Real) hits on the Real wolves' launch only: Herd Them!'s shove stays harmless
    release_strike=strike("circle", knock="up", power=12, radius=30, centre=60, times=[0.0]),
    hold_fx=[FX("aura", anchor="root", size=1.3, dur=0.4, loop=True, color="main"),
             FX("ring", anchor="front", dist=60, radius=30, dur=0.4, width=0.8, loop=True, color="main")],
)

# =========================================================================================== F: Nobody Came
# Stage 1: he plants the crook and cries with all his might (1.2 s, the sky turns warning-red), drops to his knees
# screaming at the sky, looks round for help, slumps; the alpha bursts out of the hillside and he stumbles back.
# Recast (or when the window runs out): Hunt!, he rallies and points the crook at a target: the alpha's first bite,
# then two crook swings as it hunts. Tail: he kneels on the planted crook under the red sky.
F = Move(
    tap=Clip([
        # he plants the crook and fills his lungs
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(10, 0, 0), R=CUP_R, aim=CROOK_UP,
                 one_hand=True, L=CUP_L, feet=wide(0.8)), ease="inout", hold=0.15, tremble=1.6,
          fx=[FX("charge", anchor="head", size=3.0, dur=0.45, color="main")]),
        # the cry with all his might (1.2 s): the sky turns warning-red
        K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -0.35, 0), ut=(-12, 0, 0), head=(24, 0, 0), R=CUP_R, aim=(0.3, 1, -0.2),
                  one_hand=True, L=CUP_L, feet=lunge("L", 1.3)), snap=0.15, label="gather", hold=0.6, tremble=3.0,
          mark="SuperArmorStart", sfx=["the_boy_who_cried_wolf/red_sky"],
          fx=[FX("darken", intensity=0.6, dur=8.0),
              FX("field", anchor="feet", radius=60, dur=8.0, color="main"),
              FX("ring", anchor="feet", radius=60, dur=1.2, width=2.0, color="main"),
              FX("ring", anchor="head", radius=9, dur=0.6, width=0.9, count=2, air=True, color="main"),
              FX("shake", intensity=0.4, dur=0.8)]),
        # down onto his knees, arms flung wide, screaming at the sky
        K(0.2, S(lt=(14, 0, 0), lt_p=(0, -0.8, 0), ut=(18, 0, 0), head=(30, 0, 0), R=(0.8, 0.4, 0.2, 0.95),
                 aim=(0.6, 0.8, 0), one_hand=True, L=(-0.8, 0.4, 0.2, 0.95), feet=kneel("R")), hold=0.3, tremble=2.2,
          label="release",
          fx=[FX("rays", anchor="feet", radius=30, count=8, height=160, dur=1.8, color="main"),
              FX("ring", anchor="head", radius=7, dur=0.6, width=0.8, air=True, color="main")]),
        # he looks round: left... right... nobody is coming (the villager silhouettes turn their backs)
        K(0.26, S(lt=(-4, 30, 0), lt_p=(0, -0.3, 0), ut=(-4, 15, 0), head=(4, 25, 0), R=(0.4, -0.75, -0.1, 0.85),
                  aim=(0.1, -1, -0.1), one_hand=True, L=(-0.3, -0.9, 0.05, 0.9), feet=stand(0.65)), ease="inout",
          hold=0.1,
          fx=[FX("summon", anchor="front", dist=50, count=5, size=6, dur=2.0, color="second")]),
        K(0.24, S(lt=(-4, -30, 0), lt_p=(0, -0.3, 0), ut=(-4, -15, 0), head=(4, -25, 0), R=(0.4, -0.75, -0.1, 0.85),
                  aim=(0.1, -1, -0.1), one_hand=True, L=(-0.3, -0.9, 0.05, 0.9), feet=stand(0.65)), ease="inout",
          hold=0.1),
        # he slumps, the crook dragging
        K(0.28, S(lt=(-14, 0, 0), lt_p=(0, -0.35, 0), ut=(-14, 0, 0), head=(-26, 0, 0), R=(0.3, -0.95, 0.05, 0.95),
                  aim=(0.1, -0.8, -0.6), one_hand=True, L=(-0.25, -0.95, 0.05, 0.95), feet=stand(0.5)), ease="inout",
          hold=0.2),
        # the alpha bursts out of the hillside: he stumbles back, an arm up
        K(0.14, S(lt=(16, 0, 0), lt_p=(0, -0.4, 0.4), ut=(14, 0, 0), head=(-6, 0, 0), R=(0.4, 0.6, -0.4, 0.8),
                  aim=(0.2, 1, 0), one_hand=True, L=(-0.3, 0.55, -0.5, 0.7), feet=lunge("L", 1.1)), snap=0.15,
          tier="Heavy", hit=(0.0, 0.1),
          fx=[FX("hero", shape="beast", species="wolf", anchor="feet", dist=14, size=60, strike=0.3, dur=4.5,
                 color="second", color2="main"),
              FX("burst", anchor="front", dist=14, size=5.0, count=40, dur=1.2, color="second", motif="smoke"),
              FX("shake", intensity=0.9, dur=0.6)]),
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.42, 0.3), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.35, 0.45, -0.45, 0.78),
                  aim=(0.2, 1, -0.1), one_hand=True, L=(-0.3, 0.35, -0.5, 0.7), feet=lunge("L", 1.1)), ease="inout",
          hold=0.1),
        Cut("Hunt!", window=1.5, reoffer=7.5,
            strike=strike("circle", knock="down", power=10, at="VFX_Ultimate", radius=30, centre=14),
            notes="Any time in the 8 s hunt: he rallies and points the crook and the alpha pounces on the enemy he "
                  "aims at (Ultimate, 1.4 s stun), two crook swings following it in; until then the alpha hunts the "
                  "nearest enemies by itself."),
        # ...then rallies and points the crook: the first bite lands
        K(0.2, S(lt=(-22, 10, 0), lt_p=(0, -0.55, 0), ut=(-8, 8, 0), head=(16, 0, 0), R=(0.15, 0.15, -1, 1),
                 aim=(0, 0.05, -1), one_hand=True, L=(-0.5, -0.3, 0.5, 0.8), feet=lunge("L", 1.6)),
          snap=0.2, hitstop=0.3, payoff=True, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="main"),
              FX("ring", anchor="front", dist=14, radius=25, dur=0.9, width=4.0, count=3, color="main"),
              FX("burst", anchor="front", dist=14, size=7.0, count=50, dur=1.2, color="accent", motif="ember"),
              FX("debris", anchor="front", dist=14, count=22, size=2.2, dur=1.6),
              FX("shake", intensity=1.2, dur=0.8)]),
        # two crook swings as the alpha hunts
        K(0.1, S(lt=(-10, -30, 0), lt_p=(0, -0.6, 0), ut=(-4, -25, 0), R=(0.85, 0.2, -0.5, 1), aim=(0.85, 0.25, -0.4),
                 feet=lunge("L", 1.55)), snap=0.2, hitstop=0.1, hit=True, sfx=["the_boy_who_cried_wolf/crook_swish"],
          fx=[FX("slash", anchor="root", radius=14, arc=170, tilt=-20, spin=-1, width=1.8, dur=0.3, color="main",
                 particles=True)]),
        K(0.12, S(lt=(-14, 30, 0), lt_p=(0, -0.65, 0), ut=(-6, 25, 0), R=(-0.6, -0.3, -0.75, 1),
                  aim=(-0.7, -0.3, -0.6), feet=lunge("L", 1.5)), snap=0.2, hitstop=0.12, hit=True,
          mark="SuperArmorEnd@+0.2", sfx=["the_boy_who_cried_wolf/crook_swish"],
          fx=[FX("slash", anchor="root", radius=14, arc=170, tilt=30, spin=1, width=1.8, dur=0.3, color="second",
                 particles=True)]),
        Tail("He kneels, both hands on the planted crook, head bowed, under the red sky."),
        K(0.45, S(lt=(-6, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(-20, 0, 0), R=(0.15, 0.1, -0.6, 0.62),
                  aim=(0, -1, -0.1), one_hand=True, L=(0.3, 0.15, -0.6, 0.62), feet=kneel("R")), ease="inout",
          hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.2, color="main", motif="ember"),
              FX("zone", anchor="front", dist=14, radius=30, dur=2.4, color="main")]),
    ], notes="Cries with all his might, kneels screaming at a red sky, looks round, slumps, the alpha bursts out | "
             "Hunt!: rallies, points, two swings | tail: kneels."),
    strike=strike("circle", knock="back", power=8, radius=14, centre=14),
)

# =========================================================================================== Awakening: The Warning Heard
AWAKEN = Clip([
    # kneeling, the crook across his lap, head down
    K(0.6, S(lt=(-8, 0, 0), lt_p=(0, -1.9, 0), head=(-22, 0, 0), R=(0.35, -0.6, -0.45, 0.62), aim=(-1, 0.05, -0.25),
             feet=kneel("R"), legs=SEIZA), ease="inout", hold=0.8,
      fx=[FX("darken", intensity=0.5, dur=7.0), FX("aura", anchor="root", size=1.4, dur=1.6, color="second")]),
    # he shifts his weight forward off his heels before rising
    K(0.2, S(lt=(-4, 4, 0), lt_p=(0, -1.25, 0), head=(-14, 10, 0), R=(0.3, -0.35, -0.55, 0.62),
             aim=(0.05, -1, -0.2), one_hand=True, L=(-0.3, -0.75, -0.25, 0.7), feet=kneel("R")), ease="inout"),
    # up onto one knee, leaning on the planted crook, listening
    K(0.3, S(lt=(-6, 10, 0), lt_p=(0, -0.85, 0), ut=(0, 5, 0), head=(-2, 20, 0), R=(0.3, -0.25, -0.6, 0.62),
              aim=(0.05, -1, -0.15), one_hand=True, L=(-0.3, -0.7, -0.3, 0.7), feet=kneel("R")), ease="inout",
      hold=0.3),
    # he stands, the crook planted, and lifts the battered horn from his hip to his lips
    K(0.7, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.4, -0.7, -0.2, 0.8),
             aim=(0.05, -1, -0.1), one_hand=True, L=(0.45, 0.55, -0.6, 0.55), feet=stand(0.7)), ease="inout",
      hold=0.2),
    # one long note, tipped to the sky
    K(0.4, S(lt=(16, 0, 0), lt_p=(0, -0.15, 0), ut=(20, 0, 0), head=(20, 0, 0), R=(0.4, -0.6, -0.3, 0.78),
             aim=(0.05, -1, -0.1), one_hand=True, L=(0.3, 0.85, -0.55, 0.75), feet=wide(0.85)), ease="inout",
      hold=1.0, tremble=1.6, sfx=["the_boy_who_cried_wolf/horn_note"],
      fx=[FX("ring", anchor="head", radius=6, dur=1.2, width=0.6, count=3, air=True, color="main"),
          FX("burst", anchor="head", size=2.0, count=16, dur=1.2, color="second", motif="note"),
          FX("charge", anchor="root", size=4.0, dur=1.2, color="main")]),
    # the crook slammed down: the beacon lights - the change
    K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.2, -0.35, -0.55, 0.72),
              aim=(0, -1, -0.05), one_hand=True, L=(-0.5, 0.3, 0.4, 0.8), feet=squat(1.0)), snap=0.15, hitstop=0.2,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="main"),
          FX("hero", shape="tower", species="beacon", anchor="feet", dist=-8, size=26, strike=0.1, dur=4.0,
             color="main", color2="accent"),
          FX("pillar", anchor="feet", radius=9, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.0, count=50, dur=1.0, color="main", motif="ember"),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # he springs up out of the flames turning a full circle, the crook raised high like a torch
    K(0.5, S(lt=(8, 0, 0), lt_p=(0, 2.4, 0), ut=(12, 0, 0), head=(6, 0, 0), R=(0.2, 1, 0, 1), aim=(0.05, 1, 0.05),
             one_hand=True, L=(-0.85, 0.3, 0.1, 0.95), feet=air(0.5, 0.5), air=True), ease="out", spin=360,
      mark="VFX_Jump", sfx=["the_boy_who_cried_wolf/tally_real"],
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("cyclone", anchor="feet", radius=8, height=26, dur=1.2, color="main"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.0, color="main")]),
    K(0.3, S(lt=(6, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(4, 0, 0), R=(0.2, 1, 0, 1), aim=(0.05, 1, 0.05),
             one_hand=True, L=(-0.8, 0.45, 0.1, 0.95), feet=air(0.6, 0.4), air=True), ease="inout", hold=0.5,
      tremble=0.6,
      fx=[FX("burst", anchor="tip", size=3.0, count=24, dur=1.2, color="main", motif="ember")]),
    # lands ready: crook forward in both hands
    K(0.3, S(lt=(-12, 15, 0), lt_p=(0, -0.6, 0), ut=(-4, 8, 0), head=(8, 0, 0), R=(0.3, -0.1, -0.85, 0.8),
              aim=(0, 0.3, -1), feet=lunge("L", 1.2)), ease="in", mark="Land", hold=0.7,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="accent")]),
], notes="Kneeling, crook across his lap; the battered horn's long note; crook slammed down, beacon lit; torch; ready.")


# =========================================================================================== Extras
# Signature, the Lie (tap Block while crying): the tally doesn't show it, but sharp eyes can. His free hand slips
# behind his back with the fingers crossed while he glances away with a little grin. Upper body, over any cry.
CROSSED_FINGERS = Extra("CrossedFingers", Clip([
    K(0.1, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(2, -8, 0), head=(-2, -14, 0), R=(0.4, -0.75, -0.1, 0.85),
             aim=(0.1, -1, -0.1), one_hand=True, L=(-0.2, -0.3, 0.45, 0.62), lw=(0, 0, 40), feet=stand()),
      ease="out", mark="VFX_Lie", sfx=["the_boy_who_cried_wolf/lie"],
      fx=[FX("burst", anchor="hand_l", size=0.5, count=5, dur=0.4, color="accent", motif="spark")]),
    # a sly glance away, chin tucked, a little grin
    K(0.12, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(4, -12, 0), head=(4, -26, 8), R=(0.4, -0.75, -0.1, 0.85),
              aim=(0.1, -1, -0.1), one_hand=True, L=(-0.18, -0.32, 0.48, 0.62), lw=(0, 0, 55), feet=stand()),
      ease="inout", hold=0.25),
    K(0.14, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(2, -4, 0), head=(0, 4, 0), R=(0.4, -0.75, -0.1, 0.85),
              aim=(0.1, -1, -0.1), one_hand=True, L=(-0.4, -0.85, 0.15, 0.9), feet=stand()), ease="inout"),
], mask="upper", notes="The Lie: fingers crossed behind his back, a sly glance away (a tell only from behind)."),
    role="overlay")

# Passive, No One Believes a Liar: at 3 Doubt his next cry fails silently. He cups his hands and cries, nothing comes,
# he looks left and right, shrugs with his palms up and scratches his head (Doubt resets).
CRY_FAILS = Extra("CryFails", Clip([
    K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.2, 0), ut=(16, 0, 0), head=(10, 0, 0), R=CUP_R, aim=CROOK_UP,
              one_hand=True, L=CUP_L, feet=wide(0.8)), ease="inout", hold=0.1),
    K(0.08, S(lt=(-22, 0, 0), lt_p=(0, -0.2, 0), ut=(-10, 0, 0), head=(20, 0, 0), R=(-0.55, 0.55, -0.6, 0.55),
              aim=(0.3, 1, -0.2), one_hand=True, L=(0.55, 0.55, -0.6, 0.55), feet=lunge("L", 1.0)), snap=0.15,
      mark="VFX_Fail", fx=[FX("ring", anchor="head", radius=4, dur=0.3, width=0.4, air=True, color="second")]),
    # ...nothing. He looks left, then right
    K(0.22, S(lt=(-4, 25, 0), lt_p=(0, -0.3, 0), ut=(-2, 12, 0), head=(4, 25, 0), R=(0.4, -0.75, -0.1, 0.85),
              aim=(0.1, -1, -0.1), one_hand=True, L=(-0.3, -0.9, 0.05, 0.9), feet=stand(0.7)), ease="inout",
      hold=0.15),
    K(0.22, S(lt=(-4, -25, 0), lt_p=(0, -0.3, 0), ut=(-2, -12, 0), head=(4, -25, 0), R=(0.4, -0.75, -0.1, 0.85),
              aim=(0.1, -1, -0.1), one_hand=True, L=(-0.3, -0.9, 0.05, 0.9), feet=stand(0.7)), ease="inout",
      hold=0.1),
    # a shrug, palms up, head tilted
    K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(0, 0, 14), R=(0.5, 0.0, -0.35, 0.6),
             aim=(0.2, 1, 0.1), one_hand=True, L=(-0.5, 0.0, -0.35, 0.6), lw=(0, 0, -70), feet=stand(0.7)),
      ease="out", hold=0.3, sfx=["the_boy_who_cried_wolf/sad_horn"]),
    # and scratches his head
    K(0.22, S(lt=(-2, 0, 0), lt_p=(0, -0.25, 0), ut=(2, 0, 0), head=(4, 0, 12), R=(0.4, -0.75, -0.1, 0.85),
              aim=(0.1, -1, -0.1), one_hand=True, L=(0.2, 0.95, 0.2, 0.6), feet=stand(0.7)), ease="inout", hold=0.3,
      fx=[FX("burst", anchor="head", size=1.0, count=6, dur=0.8, color="second", motif="smoke")]),
], notes="At 3 Doubt the cry fails: he cries, nothing comes, he looks round, shrugs and scratches his head."),
    role="outcome", key="Z")

KIT = Kit("The Boy Who Cried Wolf", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[CROSSED_FINGERS, CRY_FAILS],
          notes="v5: the Fake-Fake-Real tally and Doubt made visible; Z, V and F re-cut into recasts.")
