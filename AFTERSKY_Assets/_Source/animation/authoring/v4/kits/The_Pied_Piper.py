"""The Pied Piper (Fable, a long piper's pipe): The Unpaid Fee.

The stranger in pied clothes who plays Hamelin to ruin: he never stops dancing. Every clip is a step from a jig, a
march or a courtly bow, with the long pipe held steeply down from his lips whenever he plays. v5: staged moves timed to
his 0.75 s beat, contact hitstop, sound cues, extras (plans/The_Pied_Piper.json).
  M1   four dance steps (6 to 14 studs): a conductor's downbeat with a stamp, a jig kick with the pipe raised
       overhead, a skipping spin that sweeps the pipe out flat, and a shrill note blown from tiptoe (a 25-stud dart).
  Z    Three Shrill Notes: a swaying trill, an arched breath, the shrill note on tiptoe, pipe raised level (70 studs)
       | recast on hit: Come Along (skips back beckoning as the rats drag the target in) | tail: a bow.
  X    The Children Followed, Skipping: a two-hop jig while he plays, a crouch, a heel-click leap (the 25-stud cone
       of ribbons) | recast on hit: Follow the Leader (a skip back, a stamped note) | tail: a twirl, a dancer's pose.
  C    Down into the Weser: marches backward on high knees playing as the rat tide pours in from 50 studs over two
       beats, raises the pipe, leaps the tide, slams the pipe into the splash | tail: shakes the water off one leg.
  V    The Door in the Koppen Hill: traces the arch with the pipe, flings the stone doors open (45 studs) on a beat,
       plays them one beat, claps them shut with a stamp on the next | tail: tips his hat.
  F    The Day of Saints John and Paul: spins into the huntsman's coat holding his hat (1.2 s, a hunting horn), the
       first bar on the quickened 0.5 s beat | tail: marching in place. The song itself is the HuntsmanPlay overlay;
       its end is the LastNote clip (crescendo, leap, the stamped last note, a kneeling bow).
  Awaken  The Piper Who Was Never Paid: holds out his palm for the fee, clenches it, plays slowly, swaying, then
       whirls up in a double turn as the ghost rats rise behind him like a cape, and lands ready.
  Extras  Tempo (overlay loop: swaying to the beat), Collect (overlay: palm out, the debt coins fly in), PassThrough
       (passive: an M1 passes through him as notes), F: HuntsmanPlay (overlay loop) and LastNote (form).
"""
from powers_v4_lib import *  # noqa: F401,F403

KID = "the_pied_piper/"

# playing: the mouthpiece end of the long pipe at his lips, both hands down its length, the pipe running steeply
# down in front of him (the right hand low, the left just under his chin)
PIPE_R = (-0.38, -0.31, -0.87, 1.0)
PIPE_AIM = (0.02, -0.7, -0.7)
BLAST_R = (-0.3, -0.05, -0.95, 1.0)       # the pipe raised level for a shrill note
BLAST_AIM = (0.02, -0.45, -0.9)
HAT_L = (0.3, 0.85, -0.3, 0.55)           # left hand at his hat brim


def piping(**kw):
    kw.setdefault("R", PIPE_R)
    kw.setdefault("aim", PIPE_AIM)
    return S(**kw)


# =========================================================================================== M1: dance steps
M1 = [
    # 1. a conductor's downbeat: pipe and hand raised on tiptoe, slashed down together with a stamp
    Clip([
        K(0.14, S(lt=(6, 10, 0), lt_p=(0, -0.05, 0), ut=(8, 10, 0), head=(10, 0, 0), R=(0.3, 1, -0.1, 1),
                  aim=(0.1, 1, 0.2), one_hand=True, L=(-0.5, 0.8, -0.2, 0.9), feet=tiptoe(0.6))),
        K(0.09, S(lt=(-16, -15, 0), lt_p=(0, -0.5, 0), ut=(-8, -12, 0), head=(14, 0, 0), R=(0.6, -0.4, -0.7, 1),
                  aim=(0.5, -0.55, -0.65), one_hand=True, L=(-0.7, -0.4, -0.3, 0.9), feet=wide(0.9)), ease="in",
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=150, tilt=-70, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=5, size=1.4, count=14, dur=0.5, color="second", motif="note"),
              FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="accent")]),
        K(0.16, S(lt=(-12, -12, 0), lt_p=(0, -0.48, 0), ut=(-6, -10, 0), head=(12, 0, 0), R=(0.6, -0.45, -0.65, 0.98),
                  aim=(0.5, -0.6, -0.6), one_hand=True, L=(-0.7, -0.45, -0.3, 0.9), feet=wide(0.9)), hold=0.08),
    ], notes="A conductor's downbeat: pipe and hand raised on tiptoe, slashed down together with a stamp."),
    # 2. a jig kick: a hop with the knee tucked, then the leg kicked high as the pipe goes up overhead
    Clip([
        K(0.13, S(lt=(-4, 0, 0), lt_p=(0, 0.35, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=(0.4, 0.0, -0.5, 0.6),
                  aim=(-1, 0.1, 0), feet=one_leg("L", 0.8), legs=knee_lift("R", 90, -120), air=True)),
        K(0.09, S(lt=(14, 0, 0), lt_p=(0, 0.0, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.35, 0.9, -0.2, 1),
                  aim=(-1, 0.1, 0), feet=one_leg("L"), legs={"RightUpperLeg": (85, 0, 0),
                                                             "RightLowerLeg": (-5, 0, 0)}),
          snap=0.2, hitstop=0.07, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("burst", anchor="front", dist=4, size=1.6, count=16, dur=0.5, color="main", motif="note"),
              FX("ring", anchor="front", dist=4, radius=5, dur=0.4, width=0.9, air=True, color="second")]),
        K(0.16, S(lt=(10, 0, 0), lt_p=(0, -0.02, 0), ut=(4, 0, 0), head=(-2, 0, 0), R=(0.35, 0.85, -0.2, 0.98),
                  aim=(-1, 0.1, 0), feet=one_leg("L"), legs={"RightUpperLeg": (75, 0, 0),
                                                             "RightLowerLeg": (-10, 0, 0)}), hold=0.08),
    ], notes="A hop with the knee tucked, then the leg kicked high as the pipe is pushed up overhead."),
    # 3. a skipping spin: the pipe cocked out to the left, then a full turn sweeping it out flat
    Clip([
        K(0.13, S(lt=(-4, 30, 0), lt_p=(0, -0.3, 0), ut=(-2, 20, 0), head=(4, -10, 0), R=(-0.5, 0.2, -0.5, 0.8),
                  aim=(-0.7, 0.1, -0.6), one_hand=True, L=(0.3, -0.3, -0.4, 0.6), feet=stand(0.55))),
        K(0.26, S(lt=(-6, 0, 0), lt_p=(0, -0.1, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.95, 0.0, -0.2, 1),
                  aim=(1, 0.0, -0.2), one_hand=True, L=(-0.85, 0.3, 0.1, 0.9), feet=tiptoe(0.5)), spin=-360,
          hit=(-0.12, 0.02), hitstop=0.06, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=10, arc=360, tilt=3, spin=-1, width=1.2, dur=0.3, color="main",
                 particles=True, delay=-0.2),
              FX("burst", anchor="tip", size=1.4, count=14, dur=0.5, color="second", motif="note")]),
        K(0.16, S(lt=(-4, 0, 0), lt_p=(0, -0.12, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.9, 0.0, -0.25, 0.98),
                  aim=(0.95, 0.0, -0.3), one_hand=True, L=(-0.8, 0.3, 0.1, 0.9), feet=tiptoe(0.5)), hold=0.08),
    ], notes="The pipe cocked out to the left, then a skipping full turn sweeping it out flat."),
    # 4. the shrill note: pipe to his lips in a crouch, then blown tipped up from tiptoe, arched back
    Clip([
        K(0.15, piping(lt=(-12, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), head=(4, 0, 0), feet=wide(0.85))),
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(14, 0, 0), head=(10, 0, 0), R=BLAST_R, aim=BLAST_AIM,
                 one_hand=True, L=(-0.8, 0.3, 0.2, 0.9), feet=tiptoe(0.6)), snap=0.15, hitstop=0.08, hit=True,
          mark="Release",
          fx=[FX("projectile", anchor="tip", size=2.8, range=25, speed=160, trail=True, impact=True, color="main",
                 motif="note"),
              FX("ring", anchor="tip", radius=5, dur=0.4, width=0.8, air=True, color="second")]),
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.06, 0), ut=(12, 0, 0), head=(8, 0, 0), R=BLAST_R, aim=BLAST_AIM,
                 one_hand=True, L=(-0.8, 0.35, 0.2, 0.9), feet=tiptoe(0.6)), hold=0.3, tremble=1.4,
          fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=0.8, color="second", motif="note")]),
    ], notes="Pipe to his lips in a crouch, then a shrill note blown pipe-up from tiptoe, arched back, trilling."),
]

# =========================================================================================== Z: Three Shrill Notes
# Stage 1 (lock 1.0 s): a swaying trill (the warning), an arched breath, the shrill note-dart (70 studs) on tiptoe.
# Recast on hit (one beat, 0.75 s): Come Along - he skips back beckoning and the rats drag the target further in.
Z = Move(
    tap=Clip([
        # a trilling note, swaying to his left
        K(0.2, piping(lt=(0, 15, 10), lt_p=(0, -0.2, 0), ut=(0, 10, 6), head=(4, 0, -10),
                      feet={"L": (-0.45, 0.0, 0), "R": (0.5, -0.3, 0, -20)}), ease="inout", sfx=[KID + "trill"],
          fx=[FX("burst", anchor="tip", size=1.4, count=10, dur=0.6, color="main", motif="glyph"),
              FX("ring", anchor="head", radius=4, dur=0.4, width=0.6, air=True, color="main")]),
        # arched back for breath
        K(0.22, piping(lt=(12, 0, 0), lt_p=(0, -0.1, 0), ut=(14, 0, 0), head=(14, 0, 0), feet=tiptoe(0.55)),
          ease="inout", label="gather", hold=0.15, tremble=1.6,
          fx=[FX("charge", anchor="head", size=2.4, dur=0.4, color="main")]),
        # the shrill note, pipe up, on tiptoe: 70 studs
        K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.05, 0), ut=(-2, 0, 0), head=(6, 0, 0), R=BLAST_R, aim=BLAST_AIM,
                 one_hand=True, L=(-0.85, 0.35, 0.2, 0.95), feet=tiptoe(0.6)), snap=0.2, hit=True, tier="Medium",
          mark="Release", label="release", sfx=[KID + "shrill"],
          fx=[FX("projectile", anchor="tip", size=3.4, range=70, speed=200, trail=True, impact=True, color="main",
                 motif="glyph"),
              FX("ring", anchor="tip", radius=7, dur=0.5, width=1.0, air=True, color="second"),
              FX("burst", anchor="tip", size=1.8, count=16, dur=0.6, color="second", motif="note")]),
        # off the toes, the pipe still raised, watching it fly
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(0, 0, 0), head=(4, 0, 0), R=(-0.25, 0.0, -0.95, 0.95),
                 aim=(0.02, -0.35, -0.94), one_hand=True, L=(-0.8, 0.2, 0.25, 0.9), feet=stand(0.6)),
          ease="inout", hold=0.06),
        Cut("Come Along", window=0.75, on_hit=True,
            strike=strike("point", knock="pull", power=3),
            notes="Hit-confirm, one beat: he skips back beckoning and the rats boil up under the target and drag it "
                  "8 studs more toward him, nipping (tier 1). On the beat it adds a note."),
        # he skips backward, beckoning, as the rats drag the target in
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, 0.45, 0.3), ut=(6, 0, 0), head=(6, 0, 0), R=(0.25, 0.5, -0.65, 0.75),
                 aim=(0.1, 0.7, -0.7), one_hand=True, L=(-0.05, 0.25, -1, 0.92), feet=air(0.4, 0.6), air=True),
          ease="out", hit=(0.0, 0.4), tier="Light", payoff=True, sfx=[KID + "rats"],
          fx=[FX("summon", anchor="front", dist=40, count=5, size=3, dur=1.4, color="accent"),
              FX("tether", anchor="hand_l", dist=30, width=1.0, dur=0.7, color="main")]),
        K(0.18, S(lt=(-2, 0, 0), lt_p=(0, -0.25, 0.3), ut=(0, 0, 0), head=(6, 0, 0), R=(0.3, 0.45, -0.6, 0.72),
                  aim=(0.15, 0.7, -0.7), one_hand=True, L=(0.2, 0.4, -0.6, 0.55), lw=(-60, 0, 0), feet=stand(0.6)),
          ease="in", hold=0.12,
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=16, dur=0.8, color="accent", motif="rock")]),
        Tail("A bow: right foot back, the pipe across his belly, his left arm swept out behind."),
        K(0.35, S(lt=(-32, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(-10, 0, 0), R=(-0.4, -0.3, -0.5, 0.55),
                  aim=(-1, 0.1, 0.1), one_hand=True, L=(-0.6, 0.2, 0.7, 0.92),
                  feet={"L": (-0.35, -0.2, 0), "R": (0.4, 0.55, 0.05, 25)}), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="main", motif="glyph")]),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), head=(-2, 0, 0), R=(0.45, -0.6, -0.2, 0.85), aim=(0.2, -1, -0.1),
                 one_hand=True, L=(-0.3, -0.8, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
    ], notes="A swaying trill, an arched breath, the shrill note-dart on tiptoe (stage 1, 1.0 s); recast on hit: "
             "Come Along, skipping back beckoning as the rats drag the target in; tail: a bow."),
    strike=strike("line", knock="pull", power=10, reach=70, width=4),
    release_strike=strike("line", knock="pull", power=6, reach=70, width=4),
    hold_fx=[FX("ring", anchor="head", radius=5, dur=0.4, width=0.6, air=True, loop=True, color="main"),
             FX("burst", anchor="tip", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="note")],
)

# =========================================================================================== X: The Children Followed, Skipping
# Stage 1 (lock 1.15 s): a two-hop jig while he plays (the warning), a crouch, the heel-click leap: the 25-stud
# cone of ribbons (stagger, In Step 3 s). Recast on hit (one beat): Follow the Leader - he skips back one beat and
# lands a stamped note; everything In Step skips after him. Tail: a twirl, then a dancer's pose.
JIG_R = {"RightUpperLeg": (50, 0, 0), "RightLowerLeg": (-15, 0, 0), "LeftUpperLeg": (8, 0, 0),
         "LeftLowerLeg": (-35, 0, 0)}
JIG_L = {"LeftUpperLeg": (50, 0, 0), "LeftLowerLeg": (-15, 0, 0), "RightUpperLeg": (8, 0, 0),
         "RightLowerLeg": (-35, 0, 0)}
HEEL_CLICK = {"RightUpperLeg": (15, 0, -18), "RightLowerLeg": (-55, 0, 0), "LeftUpperLeg": (15, 0, -38),
              "LeftLowerLeg": (-55, 0, 0)}
X = Move(
    tap=Clip([
        # a jig while he plays: hop, kick, land; hop, kick, land
        K(0.14, piping(lt=(4, 10, 0), lt_p=(0, 0.4, 0), ut=(4, 8, 0), head=(4, 0, -6), legs=JIG_R, air=True),
          ease="out", sfx=[KID + "jig"],
          fx=[FX("burst", anchor="feet", size=1.4, count=10, dur=0.5, color="main", motif="star")]),
        K(0.1, piping(lt=(-2, 5, 0), lt_p=(0, -0.25, 0), ut=(0, 4, 0), head=(4, 0, 0), feet=stand(0.55)),
          ease="in",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=0.9, color="second")]),
        K(0.14, piping(lt=(4, -10, 0), lt_p=(0, 0.4, 0), ut=(4, -8, 0), head=(4, 0, 6), legs=JIG_L, air=True),
          ease="out",
          fx=[FX("burst", anchor="feet", size=1.4, count=10, dur=0.5, color="main", motif="star")]),
        K(0.1, piping(lt=(-2, -5, 0), lt_p=(0, -0.25, 0), ut=(0, -4, 0), head=(4, 0, 0), feet=stand(0.55)),
          ease="in",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=0.9, color="second")]),
        # a crouch, still playing
        K(0.14, piping(lt=(-12, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(8, 0, 0), feet=squat(0.95)),
          ease="inout", label="gather", hold=0.1, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.0, dur=0.3, color="main")]),
        # the heel-click leap: a fan of red and yellow ribbons, 25 studs
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, 1.4, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.4, 1, -0.1, 0.95),
                  aim=(0.15, 1, 0.1), one_hand=True, L=(-0.9, 0.4, -0.1, 0.95), legs=HEEL_CLICK, air=True),
          snap=0.15, hit=True, tier="Medium", label="release", sfx=[KID + "ribbons"],
          fx=[FX("cone", anchor="root", length=25, angle=70, dur=0.5, color="main"),
              FX("burst", anchor="front", dist=12, size=3.0, count=34, dur=0.9, color="main", motif="star"),
              FX("burst", anchor="front", dist=18, size=2.4, count=24, dur=1.0, color="second", motif="spark",
                 delay=0.1),
              FX("shake", intensity=0.3, dur=0.2)]),
        # down on both feet, pipe back at his lips: ready to lead them
        K(0.2, piping(lt=(-6, 0, 0), lt_p=(0, -0.35, 0), ut=(-2, 0, 0), head=(6, 0, 0), feet=stand(0.6)),
          ease="in", mark="Land", hold=0.05,
          fx=[FX("ring", anchor="feet", radius=8, dur=0.4, width=1.0, color="second")]),
        Cut("Follow the Leader", window=0.75, on_hit=True,
            strike=strike("circle", knock="pull", power=4, radius=25),
            notes="Hit-confirm, one beat: he skips 8 studs backward playing and stamps a note on the beat; "
                  "everyone In Step skips 6 studs after him and is staggered again (0.3 s)."),
        # a skip backward, playing, one knee high
        K(0.24, piping(lt=(6, 0, 0), lt_p=(0, 0.7, 0.5), ut=(8, 0, 0), head=(6, 0, 0),
                       legs=knee_lift("L", 80, -95), feet=air(0.35, 0.5), air=True), ease="out", mark="VFX_Skip",
          fx=[FX("trail", anchor="root", dur=0.5, width=2.4, afterimages=3, color="main"),
              FX("tether", anchor="tip", dist=20, width=0.8, dur=0.5, color="second")]),
        # the stamped note on the beat
        K(0.12, piping(lt=(-10, 0, 0), lt_p=(0, -0.45, 0.4), ut=(-6, 0, 0), head=(8, 0, 0), feet=wide(0.8)),
          ease="in", snap=0.15, hit=True, tier="Light", payoff=True, mark="Land", sfx=[KID + "stamp"],
          fx=[FX("ring", anchor="feet", radius=25, dur=0.6, width=1.6, color="main"),
              FX("burst", anchor="feet", size=2.0, count=18, dur=0.6, color="second", motif="note")]),
        K(0.14, piping(lt=(-6, 0, 0), lt_p=(0, -0.35, 0.3), ut=(-4, 0, 0), head=(6, 0, 0), feet=wide(0.75)),
          hold=0.06),
        Tail("A twirl as the children dance in, then a dancer's pose: toe pointed, pipe held high."),
        K(0.3, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(0.9, 0.2, -0.2, 0.95),
                 aim=(0.8, 0.5, -0.2), one_hand=True, L=(-0.9, 0.2, -0.2, 0.95), feet=tiptoe(0.5)), ease="inout",
          spin=360,
          fx=[FX("ring", anchor="feet", radius=10, dur=0.5, width=1.2, color="second")]),
        K(0.3, S(lt=(4, -15, 0), lt_p=(0, -0.2, 0), ut=(6, -10, 0), head=(6, 12, 0), R=(0.45, 0.8, -0.3, 0.92),
                 aim=(0.4, 0.85, -0.2), one_hand=True, L=(-0.45, -0.4, 0.2, 0.5),
                 feet={"L": (-0.35, 0.1, 0), "R": (0.35, -0.6, 0.08, 30)}), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.4, color="second", motif="star")]),
        K(0.3, S(lt=(-2, -6, 0), lt_p=(0, -0.2, 0), ut=(0, -4, 0), head=(2, 4, 0), R=(0.45, -0.6, -0.2, 0.85),
                 aim=(0.2, -1, -0.1), one_hand=True, L=(-0.3, -0.8, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
    ], notes="A jig while playing, a crouch, the heel-click leap: the ribbon cone (stage 1, 1.15 s); recast on hit: "
             "Follow the Leader, a skip back and a stamped note; tail: a twirl and a dancer's pose."),
    strike=strike("cone", knock="back", power=4, reach=25, angle=70),
    release_strike=strike("circle", knock="pull", power=5, radius=25),
    hold_fx=[FX("ring", anchor="feet", radius=25, dur=0.4, width=0.8, loop=True, color="main"),
             FX("burst", anchor="tip", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="note")],
)

# =========================================================================================== C: Down into the Weser
# Stage 1 (lock 1.45 s): the rats boil out 50 studs ahead at the press and flood back to him over 1.45 s (two beats)
# while he marches backward on high knees playing, raises the pipe, leaps the tide and slams the pipe down into the
# splash at his feet. Tail: up on one foot shaking the water off the other.
C = Move(
    tap=Clip([
        # marching backward on high knees, playing, as the rat tide boils up 50 studs out
        K(0.15, piping(lt=(4, 0, 0), lt_p=(0, -0.1, 0.2), ut=(4, 0, 0), head=(4, 0, 0), feet=one_leg("L", 0.9),
                       legs=knee_lift("R", 95, -100)), ease="inout",
          sfx=[SFX(KID + "tide", delay=-0.15)],
          fx=[FX("summon", anchor="front", dist=50, count=5, size=3, dur=1.6, color="main", delay=-0.15),
              FX("hero", shape="wave", species="wave", anchor="feet", dist=45, size=16, strike=1.45, dur=2.0,
                 color="main", color2="accent", delay=-0.15)]),
        K(0.22, piping(lt=(4, 0, 0), lt_p=(0, -0.1, 0.35), ut=(4, 0, 0), head=(4, 0, 0), feet=one_leg("R", 0.9),
                       legs=knee_lift("L", 95, -100)), ease="inout",
          fx=[FX("burst", anchor="front", dist=35, size=2.4, count=16, dur=0.6, color="accent", motif="drop")]),
        K(0.22, piping(lt=(4, 0, 0), lt_p=(0, -0.1, 0.5), ut=(4, 0, 0), head=(4, 0, 0), feet=one_leg("L", 0.9),
                       legs=knee_lift("R", 95, -100)), ease="inout",
          fx=[FX("burst", anchor="front", dist=22, size=2.4, count=16, dur=0.6, color="accent", motif="drop")]),
        # he stops and raises the pipe like a baton
        K(0.18, S(lt=(6, 0, 0), lt_p=(0, -0.25, 0.5), ut=(10, 0, 0), head=(12, 0, 0), R=(0.3, 1, -0.1, 0.95),
                  aim=(0.1, 1, 0.1), one_hand=True, L=(-0.6, 0.5, -0.2, 0.8), feet=wide(0.8)), ease="out",
          label="gather", hold=0.2, tremble=1.4,
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.4, color="main")]),
        # leaps over the tide as it reaches him
        K(0.29, S(lt=(8, 0, 0), lt_p=(0, 1.6, 0.3), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.25, 0.9, -0.2, 0.95),
                  aim=(0.05, 0.6, 0.8), one_hand=True, L=(-0.6, 0.6, -0.2, 0.85), feet=air(0.5, 0.9), air=True),
          ease="out", label="release",
          fx=[FX("trail", anchor="root", dur=0.5, width=3.0, afterimages=3, color="accent")]),
        # and slams the pipe down in the splash of the Weser
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.15, -0.3, -0.55, 0.72),
                  aim=(0, -1, -0.1), feet=squat(1.0)), ease="in", snap=0.15, hit=True, tier="Heavy", mark="Impact",
          sfx=[KID + "splash"],
          fx=[FX("burst", anchor="feet", size=5.0, count=44, dur=1.0, color="second", motif="drop"),
              FX("ring", anchor="feet", radius=12, dur=0.6, width=2.5, count=2, color="accent"),
              FX("pillar", anchor="feet", radius=6, height=40, dur=0.7, color="second"),
              FX("shake", intensity=0.6, dur=0.35)]),
        Tail("Up on one foot, shaking the river water off the other, the pipe on his shoulder."),
        K(0.22, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                  aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                  legs=knee_lift("L", 60, -60)), ease="inout"),
        K(0.1, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                 aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                 legs=knee_lift("L", 50, -20)),
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.6, color="second", motif="drop")]),
        K(0.1, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                 aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                 legs=knee_lift("L", 60, -70))),
        K(0.1, S(lt=(4, 0, 6), lt_p=(0, -0.05, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.45, 0.25, -0.15, 0.5),
                 aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.8, 0.1, 0.0, 0.9), feet=one_leg("R", 0.7),
                 legs=knee_lift("L", 50, -20)), hold=0.3,
          fx=[FX("burst", anchor="feet", size=1.6, count=12, dur=0.8, color="second", motif="drop")]),
        K(0.25, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(0, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.2, -1, -0.1), one_hand=True, L=(-0.3, -0.8, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
    ], notes="Marches backward playing as the rat tide pours in from 50 studs over two beats, leaps it, slams the pipe "
             "into the splash (stage 1, 1.45 s); tail: shakes the water off one leg."),
    release=Clip([
        # the baton swept down to the ground: the rats boil up round his feet
        K(0.14, S(lt=(-14, 0, 0), lt_p=(0, -0.6, 0.35), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.35, -0.7, -0.5, 0.9),
                  aim=(0.2, -0.9, -0.4), one_hand=True, L=(-0.6, 0.3, -0.2, 0.8), feet=squat(0.9)), ease="in",
          snap=0.12, sfx=[KID + "tide"],
          fx=[FX("summon", anchor="feet", count=5, size=3, dur=1.0, color="main"),
              FX("burst", anchor="feet", size=2.6, count=20, dur=0.6, color="accent", motif="drop")]),
        # he hops up onto the carpet of rats
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, 0.8, 0.2), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.35, 0.6, -0.7, 0.95),
                  aim=(0.1, 0.5, -0.85), one_hand=True, L=HAT_L, feet=air(0.5, 0.8), air=True), ease="out",
          mark="VFX_Ride", sfx=[KID + "rats"],
          fx=[FX("hero", shape="wave", species="wave", anchor="feet", dist=0, size=14, strike=0.15, dur=2.4,
                 color="main", color2="accent"),
              FX("trail", anchor="root", dur=2.2, width=3.0, afterimages=3, color="main")]),
        # riding the tide in a crouch, one hand on his hat, conducting the rats with the pipe
        K(0.14, S(lt=(-10, 0, -6), lt_p=(0, -0.45, 0), ut=(-6, 0, -4), head=(8, 0, 0), R=(0.6, 0.2, -0.75, 0.95),
                  aim=(0.35, 0.3, -0.9), one_hand=True, L=HAT_L, feet=lunge("L", 0.7)), ease="in",
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=0.5, color="accent", motif="drop")]),
        K(0.2, S(lt=(-6, 0, 6), lt_p=(0, -0.25, 0), ut=(-4, 0, 4), head=(6, 0, 0), R=(0.15, 0.4, -0.9, 0.95),
                 aim=(-0.1, 0.4, -0.9), one_hand=True, L=HAT_L, feet=lunge("L", 0.7)), ease="inout",
          hit=(0.0, 0.1), tier="Light",
          fx=[FX("ring", anchor="feet", radius=8, dur=0.3, width=1.0, color="main"),
              FX("burst", anchor="feet", size=2.0, count=14, dur=0.4, color="accent", motif="drop")]),
        K(0.2, S(lt=(-10, 0, -6), lt_p=(0, -0.45, 0), ut=(-6, 0, -4), head=(8, 0, 0), R=(0.6, 0.2, -0.75, 0.95),
                 aim=(0.35, 0.3, -0.9), one_hand=True, L=HAT_L, feet=lunge("L", 0.7)), ease="inout"),
        K(0.2, S(lt=(-6, 0, 6), lt_p=(0, -0.25, 0), ut=(-4, 0, 4), head=(6, 0, 0), R=(0.15, 0.4, -0.9, 0.95),
                 aim=(-0.1, 0.4, -0.9), one_hand=True, L=HAT_L, feet=lunge("L", 0.7)), ease="inout",
          hit=(0.0, 0.1), tier="Light",
          fx=[FX("ring", anchor="feet", radius=8, dur=0.3, width=1.0, color="main"),
              FX("burst", anchor="feet", size=2.0, count=14, dur=0.4, color="accent", motif="drop")]),
        # up on the crest, the pipe raised: the tide surges faster
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(6, 0, 0), head=(-4, 0, 0), R=(0.4, 0.85, -0.3, 0.95),
                 aim=(0.15, 0.95, -0.2), one_hand=True, L=HAT_L, feet=lunge("L", 0.6)), ease="inout",
          fx=[FX("burst", anchor="feet", size=2.6, count=20, dur=0.5, color="accent", motif="drop")]),
        K(0.2, S(lt=(-10, 0, -6), lt_p=(0, -0.45, 0), ut=(-6, 0, -4), head=(8, 0, 0), R=(0.6, 0.2, -0.75, 0.95),
                 aim=(0.35, 0.3, -0.9), one_hand=True, L=HAT_L, feet=lunge("L", 0.7)), ease="in",
          hit=(0.0, 0.1), tier="Light",
          fx=[FX("ring", anchor="feet", radius=8, dur=0.3, width=1.0, color="main"),
              FX("burst", anchor="feet", size=2.0, count=14, dur=0.4, color="accent", motif="drop")]),
        K(0.2, S(lt=(-6, 0, 6), lt_p=(0, -0.25, 0), ut=(-4, 0, 4), head=(6, 0, 0), R=(0.15, 0.4, -0.9, 0.95),
                 aim=(-0.1, 0.4, -0.9), one_hand=True, L=HAT_L, feet=lunge("L", 0.7)), ease="inout"),
        K(0.2, S(lt=(-10, 0, -6), lt_p=(0, -0.45, 0), ut=(-6, 0, -4), head=(8, 0, 0), R=(0.6, 0.2, -0.75, 0.95),
                 aim=(0.35, 0.3, -0.9), one_hand=True, L=HAT_L, feet=lunge("L", 0.7)), ease="inout",
          hit=(0.0, 0.1), tier="Light",
          fx=[FX("ring", anchor="feet", radius=8, dur=0.3, width=1.0, color="main"),
              FX("burst", anchor="feet", size=2.0, count=14, dur=0.4, color="accent", motif="drop")]),
        # the tide dives into the ground: he springs off it, arms flung wide
        K(0.24, S(lt=(8, 0, 0), lt_p=(0, 1.2, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.6, 0.7, -0.2, 0.95),
                  aim=(0.3, 0.9, -0.2), one_hand=True, L=(-0.7, 0.6, -0.2, 0.85), feet=air(0.6, 0.7), air=True),
          ease="out",
          fx=[FX("burst", anchor="feet", size=3.4, count=30, dur=0.8, color="second", motif="drop"),
              FX("ring", anchor="feet", radius=10, dur=0.5, width=1.6, color="accent")]),
        # and lands with a heel stamp on the beat
        K(0.22, S(lt=(-10, 0, 0), lt_p=(0, -0.55, 0), ut=(-4, 0, 0), head=(10, 0, 0), R=(0.6, 0.3, -0.3, 0.9),
                  aim=(0.4, 0.6, -0.5), one_hand=True, L=(-0.7, 0.2, -0.3, 0.85), feet=wide(0.9)), ease="in",
          mark="Land", sfx=[KID + "stamp"],
          fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=1.2, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.5, color="second", motif="note")]),
        # a tip of the hat, the pipe on his shoulder
        K(0.24, S(lt=(4, 0, 4), lt_p=(0, -0.1, 0), ut=(8, 0, 2), head=(10, 0, -6), R=(0.45, 0.25, -0.15, 0.5),
                  aim=(0.3, 0.5, 0.8), one_hand=True, L=(-0.25, 0.75, -0.55, 0.7), feet=stand(0.6)), ease="inout",
          hold=0.35),
        K(0.25, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(0, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.2, -1, -0.1), one_hand=True, L=(-0.3, -0.8, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
    ], notes="Hold: the rat ride. The baton sweeps down and the rats boil up, he hops on and rides the tide 60 studs "
             "in a crouch, one hand on his hat, conducting them with the pipe as they bite whoever he passes (four "
             "bites); the tide dives into the ground, he springs off, lands with a heel stamp and tips his hat."),
    strike=strike("circle", knock="back", power=15, radius=12),
    release_strike=strike("circle", knock="none", power=0, radius=8),
    release_motion=dash("VFX_Ride", "Land", 60),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=8, dur=0.4, loop=True, color="accent", motif="drop")],
)

# =========================================================================================== V: The Door in the Koppen Hill
# Stage 1 (lock 1.4 s): the pipe traces the arch in two quick strokes, the doors are flung open 45 studs away on a
# beat (the warning: grinding stone and a far-off melody); he plays them exactly one beat (0.75 s, the pull), then
# claps them shut with a stamp on the next beat. Tail: he tips his hat.
V = Move(
    tap=Clip([
        # the pipe tip traces an arch in the air: up the left side and over the top
        K(0.18, S(lt=(-4, 15, 0), lt_p=(0, -0.3, 0), ut=(-2, 10, 0), head=(6, 0, 0), R=(-0.3, 0.25, -0.9, 0.95),
                  aim=(-0.5, 0.2, -0.85), one_hand=True, L=(-0.45, -0.4, 0.2, 0.5), feet=stand(0.6)), ease="inout"),
        K(0.18, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(14, 0, 0), R=(0.15, 0.6, -0.8, 0.95),
                  aim=(0, 0.6, -0.8), one_hand=True, L=(-0.45, -0.4, 0.2, 0.5), feet=tiptoe(0.6)), ease="inout",
          fx=[FX("burst", anchor="tip", size=1.4, count=12, dur=0.8, color="main", motif="rock")]),
        # the doors flung open with both arms: a stone arch splits glowing gold, 45 studs off
        K(0.12, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.95, 0.25, -0.15, 0.95),
                  aim=(0.8, 0.5, -0.2), one_hand=True, L=(-0.95, 0.25, -0.15, 0.95), feet=tiptoe(0.6)), snap=0.15,
          mark="VFX_DoorOpen", sfx=[KID + "door_open"],
          fx=[FX("hero", shape="wall", species="stone", anchor="feet", dist=45, size=18, strike=0.75, dur=2.2,
                 color="main", color2="second"),
              FX("rays", anchor="front", dist=45, radius=20, count=7, height=120, dur=1.4, color="main"),
              FX("flash", intensity=0.25, dur=0.15, color="main")]),
        # he plays them one beat: the pull
        K(0.24, piping(lt=(-4, 0, 6), lt_p=(0, -0.25, 0), ut=(-2, 0, 4), head=(4, 0, -8), feet=stand(0.6)),
          ease="inout", label="gather", hold=0.34, tremble=1.0,
          fx=[FX("zone", anchor="front", dist=45, radius=20, dur=0.8, color="main"),
              FX("ring", anchor="front", dist=45, radius=20, dur=0.7, width=1.4, color="second"),
              FX("burst", anchor="tip", size=1.6, count=12, dur=0.6, color="main", motif="note")]),
        # and claps them shut with a stamp, on the next beat
        K(0.1, S(lt=(-16, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(-0.1, 0.2, -0.9, 0.92),
                 aim=(0, 0.6, -0.8), one_hand=True, L=(0.1, 0.2, -0.9, 0.92), feet=wide(0.9)), snap=0.2,
          hit=True, tier="Heavy", label="release", mark="Impact", sfx=[KID + "door_slam"],
          fx=[FX("burst", anchor="front", dist=45, size=5.0, count=40, dur=1.0, color="main", motif="rock"),
              FX("ring", anchor="front", dist=45, radius=8, dur=0.6, width=3.0, color="main"),
              FX("ring", anchor="front", dist=45, radius=20, dur=0.8, width=2.0, color="second", delay=0.08),
              FX("debris", anchor="front", dist=45, count=20, size=2.2, dur=1.4),
              FX("shake", intensity=0.7, dur=0.4)]),
        K(0.12, S(lt=(-12, 0, 0), lt_p=(0, -0.5, 0), ut=(-6, 0, 0), head=(10, 0, 0), R=(-0.05, 0.1, -0.85, 0.9),
                  aim=(0, 0.5, -0.85), one_hand=True, L=(0.05, 0.1, -0.85, 0.9), feet=wide(0.9))),
        Tail("He tips his hat to the closed hill, then lowers the pipe."),
        K(0.25, S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 0, 0), head=(-6, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.2, -1, -0.1), one_hand=True, L=HAT_L, feet=stand(0.6)), ease="inout", hold=0.2),
        K(0.25, S(lt=(-14, 0, 0), lt_p=(0, -0.25, 0), ut=(-8, 0, 0), head=(-10, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
                  aim=(0.2, -1, -0.1), one_hand=True, L=(-0.6, 0.3, -0.5, 0.85), feet=stand(0.6)), ease="inout",
          hold=0.4,
          fx=[FX("burst", anchor="front", dist=45, size=3.0, count=18, dur=1.6, color="main", motif="note")]),
        K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), head=(-2, 0, 0), R=(0.45, -0.6, -0.2, 0.85), aim=(0.2, -1, -0.1),
                 one_hand=True, L=(-0.3, -0.8, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
    ], notes="Traces the arch, flings the stone doors open on a beat, plays them one beat, claps them shut on the "
             "next (stage 1, 1.4 s); tail: tips his hat."),
    strike=strike("circle", knock="back", power=15, radius=8, centre=45),
    hold_fx=[FX("zone", anchor="front", dist=45, radius=20, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="tip", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="note")],
)

# =========================================================================================== F: The Day of Saints John and Paul
# Committed under super armour: the 1.2 s telegraph (he spins into the huntsman's green coat, holding the strange red
# hat on, a hunting horn sounds), then the first bar on the quickened 0.5 s beat. The 8 s song is played over walking
# (HuntsmanPlay overlay); the last note is the LastNote form clip (at 8 s, or early with the F recast).
MARCH = dict(lt=(4, 0, 0), lt_p=(0, -0.08, 0), ut=(4, 0, 0), head=(6, 0, 0))
F = Move(
    tap=Clip([
        # a spin into the huntsman's green coat, holding the strange red hat on
        K(0.6, S(lt=(2, 0, 0), lt_p=(0, -0.1, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.1, -0.2, 0.95),
                 aim=(0.7, -0.6, -0.2), one_hand=True, L=HAT_L, feet=tiptoe(0.5)), ease="inout", spin=360,
          hold=0.6, mark="SuperArmorStart@-0.6", sfx=[SFX(KID + "huntsman_horn", delay=-0.6)],
          fx=[FX("darken", intensity=0.45, dur=8.0, delay=-0.6),
              FX("cyclone", anchor="feet", radius=8, height=14, dur=1.0, color="second", delay=-0.5),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.2, color="second", motif="spark"),
              FX("flash", intensity=0.3, dur=0.2, color="second")]),
        # the song begins: the beat quickens to 0.5 s and a giant metronome face fills the sky
        K(0.25, piping(feet=one_leg("L", 0.9), legs=knee_lift("R", 95, -100), **MARCH), ease="inout",
          hit=True, tier="Light",
          mark="SuperArmorEnd@+0.1", sfx=[KID + "tick"],
          fx=[FX("hero", shape="emblem", species="clock", anchor="feet", dist=0, size=60, strike=0.25, dur=4.0,
                 color="main", color2="second"),
              FX("field", anchor="feet", radius=70, dur=6.0, color="main"),
              FX("ring", anchor="feet", radius=70, dur=0.5, width=1.6, color="second")]),
        Tail("He marches in place playing while the 0.5 s beat floods the field (any input breaks into the song)."),
        K(0.5, piping(feet=one_leg("R", 0.9), legs=knee_lift("L", 95, -100), **MARCH), ease="inout",
          sfx=[KID + "tick"],
          fx=[FX("ring", anchor="feet", radius=70, dur=0.45, width=1.8, color="accent"),
              FX("summon", anchor="front", dist=40, count=5, size=3, dur=2.4, color="dark")]),
        K(0.5, piping(feet=one_leg("L", 0.9), legs=knee_lift("R", 95, -100), **MARCH), ease="inout",
          sfx=[KID + "tick"],
          fx=[FX("ring", anchor="feet", radius=70, dur=0.45, width=1.8, color="second")]),
        K(0.5, piping(feet=one_leg("R", 0.9), legs=knee_lift("L", 95, -100), **MARCH), ease="inout",
          sfx=[KID + "tick"],
          fx=[FX("ring", anchor="feet", radius=70, dur=0.45, width=1.8, color="accent")]),
        K(0.5, piping(feet=one_leg("L", 0.9), legs=knee_lift("R", 95, -100), **MARCH), ease="inout",
          sfx=[KID + "tick"],
          fx=[FX("ring", anchor="feet", radius=70, dur=0.45, width=1.8, color="second")]),
        K(0.4, piping(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(2, 0, 0), head=(4, 0, 0), feet=stand(0.6)),
          ease="inout", hold=0.2),
    ], notes="Spins into the huntsman's coat to a hunting horn (1.2 s), then marches playing on the quickened beat; "
             "tail: the march goes on in place."),
    strike=strike("circle", knock="pull", power=4, radius=70),
)

# =========================================================================================== Awakening: The Piper Who Was Never Paid
AWAKEN = Clip([
    # he holds out his palm for the fee, waiting
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), head=(0, -8, 0), R=(0.45, -0.6, -0.2, 0.85),
             aim=(0.2, -1, -0.1), one_hand=True, L=(-0.05, 0.0, -0.95, 0.85), feet=stand(0.6)), ease="inout",
      hold=0.9, sfx=[KID + "coin"],
      fx=[FX("darken", intensity=0.5, dur=8.0),
          FX("burst", anchor="hand_l", size=1.4, count=10, dur=1.2, color="main", motif="glyph")]),
    # nothing: the hand clenches and draws in
    K(0.25, S(lt=(-10, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), head=(6, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
              aim=(0.2, -1, -0.1), one_hand=True, L=(0.1, 0.1, -0.5, 0.45), feet=stand(0.6)), snap=0.1, hold=0.5,
      tremble=1.4,
      fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.8, color="main")]),
    # he plays, slowly, swaying
    K(0.4, piping(lt=(0, 12, 8), lt_p=(0, -0.25, 0), ut=(0, 8, 6), head=(4, 0, -10),
                  feet={"L": (-0.45, 0.0, 0), "R": (0.5, -0.3, 0, -20)}), ease="inout",
      fx=[FX("ring", anchor="head", radius=5, dur=0.8, width=0.6, count=2, air=True, color="main"),
          FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="second", motif="note")]),
    K(0.45, piping(lt=(0, -12, -8), lt_p=(0, -0.25, 0), ut=(0, -8, -6), head=(4, 0, 10),
                   feet={"R": (0.45, 0.0, 0), "L": (-0.5, -0.3, 0, -20)}), ease="inout",
      fx=[FX("burst", anchor="tip", size=1.6, count=14, dur=1.0, color="second", motif="note"),
          FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="main")]),
    K(0.4, piping(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(10, 0, 0), feet=squat(0.9)),
      ease="inout", hold=0.2, tremble=1.0, mark="VFX_Windup", sfx=[KID + "crescendo"],
      fx=[FX("charge", anchor="root", size=4.0, dur=0.8, color="main")]),
    # he whirls up in a double turn: the ghost rats rise behind him like a cape - the change
    K(0.7, S(lt=(4, 0, 0), lt_p=(0, 2.2, 0), ut=(8, 0, 0), head=(8, 0, 0), R=(0.3, 1, -0.1, 1), aim=(0.1, 1, 0.1),
             one_hand=True, L=(-0.9, 0.3, -0.1, 0.95), feet=air(0.3, 0.4), legs=STAR_AIR, air=True), ease="out",
      spin=720, mark=["ModelSwap", "VFX_Awaken"], sfx=[KID + "rats"],
      fx=[FX("flash", intensity=0.7, dur=0.3, color="main"),
          FX("hero", shape="army", species="ghosts", anchor="feet", dist=-8, size=30, strike=0.4, dur=5.0,
             color="dark", color2="main"),
          FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("cyclone", anchor="feet", radius=10, height=16, dur=1.0, color="second"),
          FX("pillar", anchor="feet", radius=9, height=160, dur=1.0, color="main")]),
    # hanging in the air, pipe at his lips
    K(0.3, piping(lt=(6, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(8, 0, 0), feet=air(0.3, 0.5), air=True),
      ease="inout", hold=0.4, tremble=0.8,
      fx=[FX("ring", anchor="head", radius=8, dur=1.0, width=0.8, count=3, air=True, color="main"),
          FX("burst", anchor="root", size=4.0, count=34, dur=1.4, color="second", motif="star")]),
    # lands ready, the pipe levelled in both hands
    K(0.3, S(lt=(-12, 15, 0), lt_p=(0, -0.6, 0), ut=(-4, 8, 0), head=(8, 0, 0), R=(0.3, -0.1, -0.85, 0.8),
             aim=(0, 0.3, -1), feet=lunge("L", 1.2)), ease="in", mark="Land", hold=0.8,
      fx=[FX("ring", anchor="feet", radius=25, dur=0.8, width=2.5, color="main"),
          FX("burst", anchor="feet", size=3.0, count=24, dur=1.6, color="second", motif="glyph")]),
], notes="Holds out his palm for the fee, clenches it, plays slowly swaying, whirls up as the ghost rats rise, lands.")


# =========================================================================================== v5 extras
# The signature's body tell: he sways to his own metronome, one lean per 0.75 s beat, the pipe bobbing at his lips;
# the pipe tip and the ring under him flash on every beat (upper body loop of two beats, over walking).
TEMPO = Extra("Tempo", Clip([
    K(0, piping(lt=(0, 8, 6), ut=(2, 8, 6), head=(4, 0, -8)), sfx=[KID + "tick"],
      fx=[FX("ring", anchor="feet", radius=5, dur=0.3, width=0.6, color="main"),
          FX("burst", anchor="tip", size=0.8, count=4, dur=0.3, color="main", motif="note")]),
    K(0.75, piping(lt=(0, -8, -6), ut=(2, -8, -6), head=(4, 0, 8)), ease="inout", sfx=[KID + "tick"],
      fx=[FX("ring", anchor="feet", radius=5, dur=0.3, width=0.6, color="main"),
          FX("burst", anchor="tip", size=0.8, count=4, dur=0.3, color="main", motif="note")]),
    K(0.75, piping(lt=(0, 8, 6), ut=(2, 8, 6), head=(4, 0, -8)), ease="inout"),
], loop=True, mask="upper", notes="Tempo (upper body loop): he sways to the metronome, one lean per 0.75 s beat; the "
                                   "pipe tip and the ring under him flash on every beat."), role="overlay")

# The passive's payday: his next In Tune move on a debtor collects the Debt coins (palm out, the coins fly to it).
COLLECT = Extra("Collect", Clip([
    K(0.16, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), head=(0, -8, 0), R=(0.45, -0.6, -0.2, 0.85),
              aim=(0.2, -1, -0.1), one_hand=True, L=(-0.05, 0.0, -0.95, 0.85), feet=stand(0.6)), ease="out",
      hold=0.2, sfx=[KID + "coin"],
      fx=[FX("tether", anchor="hand_l", dist=20, width=0.6, dur=0.4, color="main"),
          FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.6, color="main", motif="coin")]),
    K(0.12, S(lt=(-8, 0, 0), lt_p=(0, -0.25, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.45, -0.6, -0.2, 0.85),
              aim=(0.2, -1, -0.1), one_hand=True, L=(0.1, 0.1, -0.5, 0.45), feet=stand(0.6)), snap=0.1, hold=0.15,
      fx=[FX("flash", intensity=0.15, dur=0.1, color="main")]),
    K(0.25, S(lt=(-2, 0, 0), lt_p=(0, -0.15, 0), head=(0, 0, 0), R=(0.45, -0.6, -0.2, 0.85), aim=(0.2, -1, -0.1),
              one_hand=True, L=(-0.3, -0.8, 0.1, 0.85), feet=stand(0.6)), ease="inout"),
], mask="upper", notes="Collect (upper body): palm held out for the fee, the debt coins fly into it, the fist closes."),
    role="overlay")

# Passive: an enemy M1 passes through him as a scatter of notes - his body ripples aside like a plucked string.
PASS_THROUGH = Extra("PassThrough", Clip([
    K(0.08, S(lt=(10, -25, -14), lt_p=(0, -0.3, 0), ut=(12, -20, -10), head=(-8, 10, 0), R=(0.7, 0.1, 0.3, 0.8),
              aim=(0.5, 0.6, 0.5), one_hand=True, L=(-0.8, 0.3, 0.3, 0.85), feet=wide(0.75)), ease="out",
      sfx=[KID + "note_scatter"],
      fx=[FX("burst", anchor="root", size=2.2, count=22, dur=0.6, color="main", motif="note"),
          FX("ring", anchor="root", radius=4, dur=0.3, width=0.6, air=True, color="second")]),
    K(0.14, S(lt=(-6, 20, 12), lt_p=(0, -0.35, 0), ut=(-8, 16, 8), head=(6, -8, 0), R=(-0.2, -0.3, -0.8, 0.85),
              aim=(-0.3, 0.2, -0.9), one_hand=True, L=(-0.6, -0.4, 0.3, 0.8), feet=wide(0.75)), ease="inout"),
    K(0.16, piping(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 0, 0), head=(4, 0, 0), feet=stand(0.6)), ease="inout"),
], notes="Passive: an enemy M1 passes through him as a scatter of golden notes; his body ripples aside and back to "
         "the pipe."), role="passive")

# F: while the 8 s song plays he walks at half speed, marching to the 0.5 s beat with the pipe at his lips.
HUNTSMAN_PLAY = Extra("HuntsmanPlay", Clip([
    K(0, piping(lt=(4, 6, 4), ut=(6, 6, 4), head=(6, 0, -6)), sfx=[KID + "tick"],
      fx=[FX("ring", anchor="feet", radius=70, dur=0.4, width=1.6, color="second")]),
    K(0.5, piping(lt=(4, -6, -4), ut=(6, -6, -4), head=(6, 0, 6)), ease="inout", sfx=[KID + "tick"],
      fx=[FX("ring", anchor="feet", radius=70, dur=0.4, width=1.6, color="accent")]),
    K(0.5, piping(lt=(4, 6, 4), ut=(6, 6, 4), head=(6, 0, -6)), ease="inout"),
], loop=True, mask="upper", notes="F song (upper body loop): the huntsman marches to the quickened 0.5 s beat, piping, "
                                   "the beat ring flooding 70 studs."), role="overlay", key="F")

# F: the last note (at the end of the 8 s, or early with the F recast): crescendo, leap, the stamp that collects every
# Debt coin in a 40-stud shockwave, a kneeling bow with the hat.
LAST_NOTE = Extra("LastNote", Clip([
    K(0.3, S(lt=(14, 0, 0), lt_p=(0, -0.05, 0), ut=(18, 0, 0), head=(22, 0, 0), R=(-0.25, 0.2, -0.95, 0.95),
             aim=(0.02, -0.2, -0.98), one_hand=True, L=(-0.85, 0.4, 0.2, 0.92), feet=tiptoe(0.55)), ease="inout",
      hold=0.35, tremble=2.4, sfx=[KID + "crescendo"],
      fx=[FX("rays", anchor="feet", radius=40, count=9, height=160, dur=1.6, color="main"),
          FX("lift", anchor="feet", radius=50, count=34, dur=1.0, color="second"),
          FX("hero", shape="rain", species="coins", anchor="feet", dist=10, size=40, strike=0.8, dur=2.4,
             color="main", color2="second")]),
    K(0.22, S(lt=(6, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(4, 0, 0), R=(0.3, 1, -0.1, 0.95),
              aim=(0.1, 1, 0.1), one_hand=True, L=(-0.7, 0.6, -0.2, 0.9), feet=air(0.5, 0.7), air=True),
      ease="out", mark="VFX_Jump"),
    K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.65, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.15, -0.3, -0.55, 0.72),
              aim=(0, -1, -0.1), feet=squat(1.05)), ease="in", snap=0.15, hit=True, tier="Ultimate", payoff=True,
      mark=["Impact", "VFX_Ultimate"], sfx=[KID + "stamp", KID + "coin"],
      fx=[FX("flash", intensity=0.7, dur=0.3, color="second"),
          FX("ring", anchor="feet", radius=40, dur=1.0, width=5.0, count=3, color="main"),
          FX("burst", anchor="root", size=7.0, count=55, dur=1.2, color="main", motif="coin"),
          FX("cracks", anchor="feet", radius=30, dur=2.0, color="main"),
          FX("shake", intensity=1.1, dur=0.8)]),
    K(0.3, S(lt=(-18, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.15, -0.3, -0.5, 0.7),
             aim=(0, -1, -0.1), feet=squat(1.05)), hold=0.15),
    K(0.45, S(lt=(-24, 0, 0), lt_p=(0, -0.82, 0), ut=(-12, 0, 0), head=(-12, 0, 0), R=(0.3, -0.45, -0.5, 0.75),
              aim=(0.05, -1, -0.15), one_hand=True, L=(-0.85, 0.1, -0.3, 0.92), feet=kneel("R")), ease="inout",
      hold=0.6,
      fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="spark"),
          FX("zone", anchor="feet", radius=40, dur=2.0, color="main")]),
], notes="F last note: arched back on tiptoe for the crescendo, a leap, the stamped last note (40-stud shockwave, every "
         "Debt coin collected, 1.5 s stun), a kneeling bow with the hat."),
    role="form", key="F", strike=strike("circle", knock="back", power=10, radius=40))

KIT = Kit("The Pied Piper", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[TEMPO, COLLECT, PASS_THROUGH, HUNTSMAN_PLAY, LAST_NOTE],
          notes="v5: the stranger in pied clothes, who never stops dancing, plays the fight to his own beat.")
