"""The Snow Queen (Fable, bare hands): The Troll Mirror's Splinters.

Andersen's ice queen as a prima ballerina on a frozen lake: every move is a ballet or skating figure (pirouettes,
arabesques, a speed-skater's push, a curtsy), regal and unhurried, with fingertip flicks that throw troll-mirror glass.
v5: the splinters (eye and heart, up to 3 each) show on every target and orbit her crown as a count of what she can
Shatter; X, V and F are re-cut into recasts from v4's own second beats, and C gets its Pull hold as its own release.
  M1   four fingertip figures (6 to 14 studs): a backhand flick unfolding from crossed arms onto her toes, a plie and
       an underhand toss rising to the left, a passe pirouette that ends in a flick, and a fencer's two-finger
       lunge at eye height that lodges the eye splinter.
  Z    A Splinter in the Eye: plucks a sliver from the air, peers through it, pirouettes on her toes and flicks it
       80 studs from a full arabesque (stage 1) | tail: curtsies.
  X    The Great White Sleigh: a speed-skater's crouch, then she rides upright holding the reins as the swan sleigh
       glides 50 studs; flings a frost tether and leans back dragging the catch (stage 1) | recast: Away With You!,
       she whips it forward and away | tail: a queen's wave. Hold: SleighTow.
  C    It Slipped and Shattered: looks down at the mirror in her hands, lifts it overhead on her toes, lets it spring
       from her fingers, sweeps down onto one knee as it bursts (60 studs), rises scattering the glitter, and closes
       a fist (stage 1) | tail: hands folded. Hold (Pull): arms flung wide, drawn in to a cupped palm.
  V    The Word Was Eternity: kneels tracing the word on the ice, then conjures the letters one by one with
       alternating hands as she rises (8 to 64 studs out) (stage 1) | recast: Eternity!, a clap overhead and the
       word flashes | tail: her hands drift down.
  F    A Hundred Halls of Drifted Snow: one slow arc of both arms raises the aurora, a pirouette lifts the snow walls
       in a 70-stud ring, two flicks free the snowflake beasts (stage 1) | recast: The Third Kiss, she glides in a
       low arabesque, kisses her fingertips and blows it from a deep lunge | tail: turns away, looking back.
  Awaken  Queen of the Mirror of Reason: gazes down at her reflection, kneels to touch the ice, rises and crowns
       herself with both hands, floats up in a slow double turn, arms wide, and settles regally.
  Extras  SleighTow (X hold loop), SecondKiss (the passive's kiss on the brow).
"""
from powers_v4_lib import *  # noqa: F401,F403

FOLDED_R = (-0.25, -0.6, -0.4, 0.6)       # hands folded at the waist
FOLDED_L = (0.25, -0.6, -0.4, 0.6)
ARABESQUE = {"RightUpperLeg": (-65, 0, 0), "RightLowerLeg": (-5, 0, 0)}
PASSE = knee_lift("R", 55, -115)
CURTSY = {"R": (-0.05, 0.45, 0), "L": (-0.25, -0.1, 0)}

# =========================================================================================== M1: fingertip figures
M1 = [
    # 1. a backhand flick: arms crossed at her chest, unfolded with the right hand flicked out on her toes
    Clip([
        K(0.13, S(lt=(0, 30, 0), lt_p=(0, -0.25, 0), ut=(0, 20, 0), head=(0, -10, 0), R=(-0.5, 0.4, -0.5, 0.55),
                  rw=(0, 0, 0), L=(0.4, 0.25, -0.5, 0.5), lw=(0, 0, 0), feet=stand(0.55))),
        K(0.09, S(lt=(-6, -25, 0), lt_p=(0, -0.1, 0), ut=(-4, -20, 0), head=(4, 10, 0), R=(1, 0.25, -0.35, 1),
                  rw=(0, 0, -30), L=(-0.6, -0.4, 0.3, 0.7), lw=(0, 0, 0), feet=tiptoe(0.55)), snap=0.2,
          hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=["the_snow_queen/glass_chime"],
          fx=[FX("slash", anchor="root", radius=7, arc=150, tilt=-10, spin=-1, width=0.8, dur=0.2, color="main",
                 particles=True),
              FX("burst", anchor="hand_r", size=1.0, count=12, dur=0.4, color="second", motif="shard")]),
        K(0.16, S(lt=(-4, -22, 0), lt_p=(0, -0.12, 0), ut=(-2, -18, 0), head=(4, 8, 0), R=(0.95, 0.2, -0.4, 0.98),
                  rw=(0, 0, -25), L=(-0.6, -0.45, 0.3, 0.7), lw=(0, 0, 0), feet=tiptoe(0.55)), hold=0.08),
    ], notes="Arms crossed at her chest, unfolded into a backhand flick out to the right, rising onto her toes."),
    # 2. a plie, then an underhand toss swept up from low right to high left
    Clip([
        K(0.14, S(lt=(-10, -20, 0), lt_p=(0, -0.5, 0), ut=(-8, -15, 0), head=(10, 10, 0), R=(0.6, 0.2, 0.3, 0.8),
                  rw=(0, 0, 0), L=(0.5, -0.8, -0.3, 0.9), lw=(0, 0, 0), feet=wide(0.9))),
        K(0.09, S(lt=(6, 22, 0), lt_p=(0, -0.08, 0), ut=(8, 18, 0), head=(-8, -6, 0), R=(0.7, -0.2, 0.4, 0.8),
                  rw=(0, 0, 0), L=(-0.5, 0.8, -0.5, 1), lw=(0, 0, 0), feet=tiptoe(0.7)), snap=0.2, hitstop=0.06,
          hit=True, mark="ComboWindow@+0.12", sfx=["the_snow_queen/glass_chime"],
          fx=[FX("slash", anchor="root", radius=8, arc=160, tilt=70, spin=1, width=0.9, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=1.4, count=16, dur=0.5, color="second", motif="snow")]),
        K(0.16, S(lt=(4, 20, 0), lt_p=(0, -0.1, 0), ut=(6, 16, 0), head=(-6, -4, 0), R=(0.7, -0.25, 0.4, 0.8),
                  rw=(0, 0, 0), L=(-0.45, 0.75, -0.5, 0.98), lw=(0, 0, 0), feet=tiptoe(0.7)), hold=0.08),
    ], notes="A plie, then an underhand toss swept up from low right to high left, rising onto her toes."),
    # 3. a passe pirouette: arms gathered in, a full turn on one leg, and a flick as she comes round
    Clip([
        K(0.12, S(lt=(0, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), R=(-0.4, 0.05, -0.5, 0.5), rw=(0, 0, 0),
                  L=(0.4, 0.05, -0.5, 0.5), lw=(0, 0, 0), feet=stand(0.5))),
        K(0.26, S(lt=(-4, 0, 0), lt_p=(0, -0.05, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.3, 0.25, -1, 1),
                  rw=(0, 0, -20), L=(-0.85, 0.3, 0.2, 0.95), lw=(0, 0, 0), feet=one_leg("L", 0.6), legs=PASSE),
          spin=360, hit=(-0.12, 0.02), hitstop=0.06, mark="ComboWindow@+0.12", sfx=["the_snow_queen/glass_chime"],
          fx=[FX("ring", anchor="feet", radius=8, dur=0.4, width=0.9, color="second"),
              FX("burst", anchor="hand_r", size=1.4, count=16, dur=0.5, color="main", motif="shard")]),
        K(0.16, S(lt=(-2, 0, 0), lt_p=(0, -0.06, 0), ut=(0, 0, 0), head=(4, 0, 0), R=(0.3, 0.2, -0.95, 0.98),
                  rw=(0, 0, -15), L=(-0.8, 0.3, 0.2, 0.95), lw=(0, 0, 0), feet=one_leg("L", 0.6), legs=PASSE),
          hold=0.08),
    ], notes="Arms gathered in, a full passe pirouette on one leg, a flick as she comes round."),
    # 4. the fencer: en garde, then a long two-finger lunge at eye height that lodges the splinter
    Clip([
        K(0.14, S(lt=(0, -30, 0), lt_p=(0, -0.4, 0), ut=(0, -10, 0), head=(0, 25, 0), R=(0.2, 0.15, -0.6, 0.6),
                  rw=(0, 0, 0), L=(-0.45, 0.65, 0.3, 0.6), lw=(0, 0, 0), feet=lunge("R", 0.9))),
        K(0.1, S(lt=(-12, -30, 0), lt_p=(0, -0.62, 0), ut=(-4, -10, 0), head=(4, 25, 0), R=(0.1, 0.2, -1, 1),
                 rw=(0, 0, 0), L=(-0.4, 0.75, 0.45, 0.85), lw=(0, 0, 0), feet=lunge("R", 1.6)), snap=0.2,
          hitstop=0.12, hit=True, sfx=["the_snow_queen/sliver_ping"],
          fx=[FX("burst", anchor="hand_r", size=2.0, count=22, dur=0.6, color="main", motif="shard"),
              FX("ring", anchor="hand_r", radius=5, dur=0.4, width=0.8, air=True, color="second"),
              FX("flash", intensity=0.15, dur=0.1, color="second")]),
        K(0.24, S(lt=(-10, -30, 0), lt_p=(0, -0.6, 0), ut=(-2, -10, 0), head=(4, 25, 0), R=(0.1, 0.22, -0.98, 0.98),
                  rw=(0, 0, 0), L=(-0.4, 0.75, 0.45, 0.85), lw=(0, 0, 0), feet=lunge("R", 1.55)), hold=0.25,
          fx=[FX("burst", anchor="front", dist=10, size=1.6, count=12, dur=1.0, color="second", motif="snow")]),
    ], notes="En garde, then a long fencer's lunge with two fingers at eye height; held while the splinter lodges."),
]

# =========================================================================================== Z: A Splinter in the Eye
Z = Move(
    tap=Clip([
        # she plucks a sliver of the troll mirror out of the air
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.05, 0), ut=(8, 0, 0), head=(18, 0, 0), R=(0.3, 1, -0.25, 1),
                  rw=(0, 0, 0), L=(-0.35, -0.5, -0.2, 0.6), lw=(0, 0, 0), feet=tiptoe(0.5)), ease="inout",
          sfx=["the_snow_queen/glass_chime"],
          fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.5, color="second", motif="spark")]),
        # and peers through it, the sliver at her eye
        K(0.16, S(lt=(-2, 10, 4), lt_p=(0, -0.2, 0), ut=(0, 8, 0), head=(0, -4, 8), R=(-0.35, 0.6, -0.7, 0.45),
                  rw=(0, 0, 0), L=(-0.45, -0.55, 0.15, 0.6), lw=(0, 0, 0), feet={"R": (0.35, -0.3, 0, -20),
                                                                                 "L": (-0.25, 0.05, 0)}),
          ease="inout", label="gather", hold=0.12, tremble=1.0,
          fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.3, color="main"),
              FX("flash", intensity=0.1, dur=0.1, color="second")]),
        # a pirouette on her toes, arms drawn in
        K(0.26, S(lt=(0, 0, 0), lt_p=(0, -0.05, 0), ut=(2, 0, 0), head=(4, 0, 0), R=(-0.4, 0.1, -0.5, 0.5),
                  rw=(0, 0, 0), L=(0.4, 0.1, -0.5, 0.5), lw=(0, 0, 0), feet=one_leg("L", 0.6), legs=PASSE),
          spin=-360,
          fx=[FX("ring", anchor="feet", radius=7, dur=0.4, width=0.8, color="second"),
              FX("trail", anchor="hand_r", dur=0.3, width=1.5, afterimages=2, color="main")]),
        # the arabesque: the sliver flicked away 80 studs
        K(0.1, S(lt=(-32, 0, 0), lt_p=(0, -0.15, 0), ut=(-6, 0, 0), head=(24, 0, 0), R=(0.3, 0.25, -0.95, 1),
                 rw=(0, 0, -25), L=(-0.45, 0.7, 0.55, 0.95), lw=(0, 0, 0), feet=one_leg("L", 0.3), legs=ARABESQUE),
          snap=0.2, hitstop=0.1, hit=(0.0, 0.1), mark="Release", label="release",
          sfx=["the_snow_queen/glass_flick", SFX("the_snow_queen/sliver_ping", delay=0.35)],
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=80, speed=225, trail=True, impact=True,
                 color="main", motif="shard"),
              FX("ring", anchor="hand_r", radius=5, dur=0.4, width=0.8, air=True, color="second"),
              FX("burst", anchor="hand_r", size=1.4, count=14, dur=0.5, color="second", motif="spark")]),
        # held, watching it go
        K(0.16, S(lt=(-30, 0, 0), lt_p=(0, -0.15, 0), ut=(-4, 0, 0), head=(22, 0, 0), R=(0.32, 0.28, -0.92, 0.98),
                  rw=(0, 0, -15), L=(-0.45, 0.72, 0.55, 0.95), lw=(0, 0, 0), feet=one_leg("L", 0.3),
                  legs=ARABESQUE), ease="inout", hold=0.12,
          fx=[FX("burst", anchor="front", dist=80, size=2.4, count=20, dur=0.8, color="main", motif="shard")]),
        Tail("She lowers the arabesque into a curtsy."),
        # the back leg drawn in under her first
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.55, -0.3, -0.4, 0.8),
                 rw=(0, 0, 0), L=(-0.55, -0.3, -0.3, 0.8), lw=(0, 0, 0), feet=one_leg("L", 0.4), legs=PASSE),
          ease="inout"),
        K(0.3, S(lt=(-8, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(-12, 0, 0), R=(0.7, -0.6, -0.2, 0.85),
                 rw=(0, 0, 0), L=(-0.7, -0.6, -0.2, 0.85), lw=(0, 0, 0), feet=CURTSY), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="second", motif="snow")]),
    ], notes="Plucks a sliver from the air, peers through it, pirouettes, flicks it 80 studs in arabesque | curtsy."),
    strike=strike("line", knock="none", power=4, reach=80, width=4),
    # the hold: a heavier shard (0.6 s) flies 60 studs and pierces everyone in its path, a heart splinter in each
    release_strike=strike("line", knock="none", power=4, reach=60, width=5, pierce=True),
    hold_fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_r", size=1.0, count=6, dur=0.4, loop=True, color="second", motif="shard")],
)

# =========================================================================================== X: The Great White Sleigh
X = Move(
    tap=Clip([
        # the speed-skater's crouch: one leg out to the side, an arm swung back
        K(0.2, S(lt=(-30, 0, 0), lt_p=(0, -0.55, 0), ut=(-8, 0, 0), head=(20, 0, 0), R=(0.4, -0.3, 0.85, 0.9),
                 rw=(0, 0, 0), L=(0.4, 0.0, -0.8, 0.8), lw=(0, 0, 0),
                 feet={"L": (-0.2, 0.0, 0), "R": (1.2, 0.3, 0, 0, 25)}), ease="inout", label="gather", hold=0.12,
          tremble=1.4, sfx=["the_snow_queen/sleigh_bells"],
          fx=[FX("charge", anchor="feet", size=2.4, dur=0.3, color="main"),
              FX("burst", anchor="feet", size=1.4, count=10, dur=0.5, color="second", motif="snow")]),
        # upright in the swan sleigh, holding the reins: the glide
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, 0.5, 0), ut=(6, 0, 0), head=(4, 0, 0), R=(-0.1, 0.0, -1, 0.7),
                  rw=(0, 0, 0), L=(0.1, 0.0, -1, 0.7), lw=(0, 0, 0), feet=stand(0.45), air=True), ease="out",
          label="release", mark="VFX_Glide",
          fx=[FX("hero", shape="bird", species="swan", anchor="feet", dist=2, size=12, strike=0.1, dur=2.0,
                 color="main", color2="second"),
              FX("trail", anchor="root", dur=1.0, width=5.0, afterimages=4, color="second"),
              FX("burst", anchor="feet", size=2.4, count=20, dur=0.8, color="main", motif="snow")]),
        # the frost tether flung out with the left hand: the first one she passes is hitched
        K(0.1, S(lt=(-6, 20, 0), lt_p=(0, 0.55, 0), ut=(-2, 20, 0), head=(6, -10, 0), R=(-0.1, 0.0, -1, 0.7),
                 rw=(0, 0, 0), L=(-0.4, 0.2, -1, 1), lw=(0, 0, 0), feet=stand(0.45), air=True), snap=0.2,
          hitstop=0.08, hit=(0.0, 0.1), sfx=["the_snow_queen/tether_snap"],
          fx=[FX("tether", anchor="hand_l", dist=18, width=1.2, dur=0.8, hand=True, color="second"),
              FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.5, color="main", motif="shard")]),
        # she leans back, dragging the catch behind the sleigh
        K(0.22, S(lt=(14, -10, 0), lt_p=(0, 0.5, 0), ut=(8, -10, 0), head=(-4, 15, 0), R=(-0.05, 0.3, -0.95, 0.75),
                  rw=(0, 0, 0), L=(-0.35, -0.3, 0.45, 0.65), lw=(0, 0, 0), feet=stand(0.45), air=True),
          ease="inout", hold=0.15, mark="VFX_GlideEnd",
          fx=[FX("trail", anchor="hand_l", dur=0.5, width=2.0, afterimages=2, color="second")]),
        Cut("Away With You!", window=0.7, on_hit=True,
            strike=strike("line", knock="back", power=12, reach=12, width=8),
            notes="She steps down off the sleigh and whips the tether forward: the hitched enemy is flung where she "
                  "aims (tier 3, a heart splinter, 0.8 s stun as they tumble). Without it they are dropped where the "
                  "glide ends."),
        # and whips it forward and away
        K(0.12, S(lt=(-24, 15, 0), lt_p=(0, -0.45, 0), ut=(-10, 15, 0), head=(14, 0, 0), R=(0.6, -0.2, 0.4, 0.8),
                  rw=(0, 0, 0), L=(-0.2, 0.0, -1, 1), lw=(0, 0, 0), feet=lunge("L", 1.4)), snap=0.2, hitstop=0.14,
          hit=(0.0, 0.1), payoff=True, mark="Throw", sfx=["the_snow_queen/toss"],
          fx=[FX("burst", anchor="front", dist=12, size=3.4, count=30, dur=0.8, color="main", motif="shard"),
              FX("ring", anchor="front", dist=12, radius=12, dur=0.6, width=2.0, color="second"),
              FX("shake", intensity=0.45, dur=0.25)]),
        K(0.16, S(lt=(-16, 10, 0), lt_p=(0, -0.4, 0), ut=(-6, 10, 0), head=(10, 0, 0), R=(0.55, -0.25, 0.35, 0.8),
                  rw=(0, 0, 0), L=(-0.25, -0.1, -0.9, 0.95), lw=(0, 0, 0), feet=lunge("L", 1.35)), ease="out",
          hold=0.05),
        Tail("A queen's wave, chin up."),
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(6, -10, 0), R=(0.5, 0.6, -0.3, 0.7),
                 rw=(0, 0, 0), L=FOLDED_L, lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=2.4, count=16, dur=1.4, color="second", motif="snow")]),
    ], notes="Speed-skater crouch, rides the swan sleigh, flings a tether, drags | Away With You! | a queen's wave."),
    strike=strike("line", knock="none", power=4, reach=50, width=8),
    motion=dash("VFX_Glide", "VFX_GlideEnd", 50),
    # the hold: the frost tether catches an enemy within 30 studs and tows them behind the glide (SleighTow, up to 3 s)
    release_strike=strike("line", knock="pull", power=4, reach=30, width=6, tow=3.0),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="second"),
             FX("tether", anchor="hand_l", dist=20, width=1.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: It Slipped and Shattered
# The hold: Pull. Arms flung wide, then drawn in to a cupped palm as every splinter streams back through the enemies
C_PULL = Clip([
    K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.1, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.95, 0.35, -0.05, 1),
              rw=(0, 0, 0), L=(-0.95, 0.35, -0.05, 1), lw=(0, 0, 0), feet=tiptoe(0.55)), ease="out",
      hold=0.15, tremble=1.2, mark="VFX_Pull", sfx=["the_snow_queen/pull_stream"],
      fx=[FX("ring", anchor="feet", radius=60, dur=0.6, width=1.0, color="second"),
          FX("lift", anchor="feet", radius=60, count=40, dur=1.0, color="main")]),
    # drawn in: the silver needles stream into her cupped right hand
    K(0.14, S(lt=(-10, -15, 0), lt_p=(0, -0.35, 0), ut=(-6, -10, 0), head=(-8, 10, 0), R=(0.1, 0.0, -0.45, 0.45),
              rw=(0, 0, 60), L=(-0.15, 0.1, -0.5, 0.45), lw=(0, 0, 0), feet=wide(0.75)), ease="in", snap=0.15,
      hitstop=0.12, hit=(-0.08, 0.04),
      fx=[FX("trail", anchor="hand_r", dur=0.6, width=2.0, afterimages=3, color="main"),
          FX("burst", anchor="hand_r", size=3.0, count=40, dur=0.8, color="main", motif="shard"),
          FX("flash", intensity=0.2, dur=0.12, color="second")]),
    K(0.2, S(lt=(-6, -10, 0), lt_p=(0, -0.3, 0), ut=(-2, -6, 0), head=(-14, 6, 0), R=(0.05, 0.1, -0.4, 0.42),
             rw=(0, 0, 60), L=(-0.2, 0.15, -0.45, 0.42), lw=(0, 0, 0), feet=wide(0.75)), ease="out", hold=0.2,
      tremble=0.8,
      fx=[FX("aura", anchor="hand_r", size=1.4, dur=1.2, color="main")]),
    Tail("She looks down at the glittering handful, then folds her hands at her waist."),
    K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=FOLDED_R, rw=(0, 0, 0),
             L=FOLDED_L, lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.4),
], notes="Hold, Pull: arms flung wide, drawn in to a cupped palm as every splinter streams back to her.")

C = Move(
    tap=Clip([
        # she looks down at the mirror in her hands
        K(0.16, S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, 0, 0), head=(-18, 0, 0), R=(-0.35, 0.1, -0.7, 0.5),
                  rw=(0, 0, 0), L=(0.35, 0.1, -0.7, 0.5), lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.06,
          sfx=["the_snow_queen/mirror_hum"]),
        # and lifts it overhead, on her toes: every lodged splinter glows
        K(0.2, S(lt=(8, 0, 0), lt_p=(0, -0.05, 0), ut=(12, 0, 0), head=(20, 0, 0), R=(-0.15, 1, -0.2, 1),
                 rw=(0, 0, 0), L=(0.15, 1, -0.2, 1), lw=(0, 0, 0), feet=tiptoe(0.5)), ease="inout", label="gather",
          hold=0.14, tremble=1.4,
          fx=[FX("charge", anchor="hands", size=2.6, dur=0.35, color="main"),
              FX("burst", anchor="hands", size=1.2, count=10, dur=0.6, color="second", motif="star")]),
        # it springs from her fingers...
        K(0.08, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(14, 0, 0), head=(24, 0, 0), R=(0.7, 0.7, -0.1, 1),
                  rw=(0, 0, 0), L=(-0.7, 0.7, -0.1, 1), lw=(0, 0, 0), feet=tiptoe(0.5)), snap=0.2, label="release",
          fx=[FX("flash", intensity=0.3, dur=0.15, color="second"),
              FX("burst", anchor="head", size=2.0, count=20, dur=0.6, color="second", motif="shard")]),
        # ...and bursts as she sweeps down onto one knee: every splinter shatters
        K(0.14, S(lt=(-16, 0, 0), lt_p=(0, -0.82, 0), ut=(-8, 0, 0), head=(-10, 0, 0), R=(0.8, -0.5, -0.2, 1),
                  rw=(0, 0, 0), L=(-0.8, -0.5, -0.2, 1), lw=(0, 0, 0), feet=kneel("R")), ease="in", hitstop=0.15,
          hit=(0.0, 0.1), payoff=True, sfx=["the_snow_queen/shatter"],
          fx=[FX("ring", anchor="feet", radius=60, dur=0.9, width=3.0, count=2, color="main"),
              FX("burst", anchor="root", size=6.0, count=55, dur=1.0, color="second", motif="shard"),
              FX("flash", intensity=0.35, dur=0.15, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # she rises, fingers spread, scattering the glitter
        K(0.24, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(6, 0, 0), R=(0.95, 0.15, -0.1, 1),
                  rw=(0, 0, 0), L=(-0.95, 0.15, -0.1, 1), lw=(0, 0, 0), feet=stand(0.55)), ease="inout", hold=0.06,
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=1.4, color="main", motif="star"),
              FX("zone", anchor="feet", radius=40, dur=1.8, color="second")]),
        # and closes her fist: the hearts crack, three of them freeze solid
        K(0.08, S(lt=(-10, 15, 0), lt_p=(0, -0.3, 0), ut=(-6, 10, 0), head=(8, 0, 0), R=(-0.2, 0.2, -0.55, 0.4),
                  rw=(0, 0, 0), L=(-0.7, -0.2, 0.2, 0.8), lw=(0, 0, 0), feet=stand(0.55)), snap=0.2, hitstop=0.12,
          hit=(0.0, 0.1), sfx=["the_snow_queen/frozen"],
          fx=[FX("burst", anchor="front", dist=30, size=4.0, count=34, dur=0.8, color="second", motif="shard"),
              FX("cracks", anchor="feet", radius=40, dur=1.6, color="main"),
              FX("shake", intensity=0.35, dur=0.2)]),
        K(0.14, S(lt=(-6, 12, 0), lt_p=(0, -0.25, 0), ut=(-3, 8, 0), head=(8, 0, 0), R=(-0.2, 0.15, -0.5, 0.42),
                  rw=(0, 0, 0), L=(-0.65, -0.3, 0.15, 0.8), lw=(0, 0, 0), feet=stand(0.55)), ease="out"),
        Tail("Regal: her hands fold at her waist."),
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.15, 0), ut=(6, 0, 0), head=(4, 0, 0), R=FOLDED_R, rw=(0, 0, 0),
                 L=FOLDED_L, lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="second", motif="snow")]),
    ], notes="Looks into the mirror, lifts it, lets it spring, kneels as it bursts, scatters the glitter, closes a fist."),
    release=C_PULL,
    strike=strike("circle", knock="none", power=4, radius=60),
    hold_fx=[FX("ring", anchor="feet", radius=60, dur=0.4, width=0.8, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.0, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: The Word Was Eternity
V = Move(
    tap=Clip([
        # down on one knee, tracing the word on the ice with a fingertip: the frost crack runs out 70 studs
        K(0.2, S(lt=(-18, 0, 0), lt_p=(0, -0.82, 0), ut=(-10, 0, 0), head=(-14, 0, 0), R=(-0.1, -0.8, -0.6, 1),
                 rw=(0, 0, 0), L=(-0.3, -0.5, -0.4, 0.6), lw=(0, 0, 0), feet=kneel("R")), ease="inout",
          sfx=["the_snow_queen/frost_crack"],
          fx=[FX("cracks", anchor="front", dist=35, radius=35, dur=1.6, color="main")]),
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, -0.82, 0), ut=(-10, 0, 0), head=(-14, 0, 0), R=(0.4, -0.8, -0.6, 1),
                  rw=(0, 0, 0), L=(-0.3, -0.5, -0.4, 0.6), lw=(0, 0, 0), feet=kneel("R")), ease="inout",
          label="gather", hold=0.1, tremble=0.8,
          fx=[FX("charge", anchor="hand_r", size=2.0, dur=0.3, color="main"),
              FX("zone", anchor="front", dist=35, radius=12, dur=1.6, color="second")]),
        # the letters, one by one: E-T...
        K(0.14, S(lt=(-10, 0, 0), lt_p=(0, -0.8, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.4, 0.3, -0.8, 1),
                  rw=(0, 0, 0), L=(-0.3, -0.5, -0.4, 0.6), lw=(0, 0, 0), feet=kneel("R")), snap=0.1, hitstop=0.05,
          hit=(0.0, 0.08), label="release", sfx=["the_snow_queen/letter_rise"],
          fx=[FX("spikes", anchor="front", dist=8, pattern="line", length=20, count=2, height=10, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=12, size=2.0, count=12, dur=0.8, color="second", motif="glyph")]),
        # ...E-R...
        K(0.14, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), head=(4, 0, 0), R=(0.6, -0.3, -0.3, 0.8),
                  rw=(0, 0, 0), L=(-0.4, 0.4, -0.8, 1), lw=(0, 0, 0), feet=lunge("L", 1.2)), snap=0.1, hitstop=0.05,
          hit=(0.0, 0.08), sfx=["the_snow_queen/letter_rise"],
          fx=[FX("spikes", anchor="front", dist=24, pattern="line", length=20, count=2, height=10, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=28, size=2.0, count=12, dur=0.8, color="second", motif="glyph")]),
        # ...N-I...
        K(0.14, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.3, 0.8, -0.5, 1), rw=(0, 0, 0),
                  L=(-0.6, -0.3, -0.3, 0.8), lw=(0, 0, 0), feet=stand(0.55)), snap=0.1, hitstop=0.05,
          hit=(0.0, 0.08), sfx=["the_snow_queen/letter_rise"],
          fx=[FX("spikes", anchor="front", dist=40, pattern="line", length=20, count=2, height=11, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=44, size=2.2, count=12, dur=0.8, color="second", motif="glyph")]),
        # ...T-Y
        K(0.14, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(0.6, -0.3, -0.3, 0.8),
                  rw=(0, 0, 0), L=(-0.3, 0.85, -0.5, 1), lw=(0, 0, 0), feet=tiptoe(0.55)), snap=0.1, hitstop=0.05,
          hit=(0.0, 0.08), sfx=["the_snow_queen/letter_rise"],
          fx=[FX("spikes", anchor="front", dist=56, pattern="line", length=20, count=2, height=12, dur=1.2,
                 color="main"),
              FX("burst", anchor="front", dist=60, size=2.4, count=14, dur=0.8, color="second", motif="glyph")]),
        # both hands drawn apart and up, palms open: the word stands waiting
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(14, 0, 0), R=(0.6, 0.6, -0.4, 0.95),
                  rw=(0, 0, 0), L=(-0.6, 0.6, -0.4, 0.95), lw=(0, 0, 0), feet=tiptoe(0.55)), ease="out",
          hold=0.05, tremble=0.8),
        Cut("Eternity!", window=0.8,
            strike=strike("line", knock="none", power=4, reach=70, width=10),
            notes="A clap overhead: the whole word flashes now and freezes everyone carrying 3+ splinters for 1.2 s. "
                  "Without it the word flashes by itself when the window closes; recast early to catch them before "
                  "they shed splinters, or wait for one more to land."),
        # a clap overhead: the whole word flashes and freezes
        K(0.12, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(14, 0, 0), head=(18, 0, 0), R=(-0.12, 1, -0.1, 1),
                  rw=(0, 0, 0), L=(0.12, 1, -0.1, 1), lw=(0, 0, 0), feet=tiptoe(0.5)), snap=0.2, hitstop=0.2,
          hit=(0.0, 0.1), payoff=True, sfx=["the_snow_queen/word_chime"],
          fx=[FX("flash", intensity=0.4, dur=0.2, color="main"),
              FX("burst", anchor="front", dist=35, size=6.0, count=44, dur=1.0, color="main", motif="glyph"),
              FX("ring", anchor="front", dist=35, radius=35, dur=0.8, width=2.5, color="second"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.08, 0), ut=(10, 0, 0), head=(14, 0, 0), R=(-0.1, 0.95, -0.15, 0.95),
                  rw=(0, 0, 0), L=(0.1, 0.95, -0.15, 0.95), lw=(0, 0, 0), feet=tiptoe(0.5)), hold=0.1),
        Tail("Her hands drift down to her sides, palms down."),
        K(0.45, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(2, 0, 6), R=(0.75, -0.45, -0.2, 0.95),
                  rw=(0, 0, 0), L=(-0.75, -0.45, -0.2, 0.95), lw=(0, 0, 0), feet=stand(0.5)), ease="inout",
          hold=0.5,
          fx=[FX("burst", anchor="front", dist=35, size=3.0, count=20, dur=1.6, color="second", motif="snow")]),
    ], notes="Kneels tracing the word, conjures the letters with alternating hands as she rises | Eternity! | hands down."),
    strike=strike("line", knock="up", power=10, reach=70, width=10),
    # the hold: the letters orbit her once in a 20-stud ring over 2 s, hitting each enemy up to twice
    release_strike=strike("circle", knock="none", power=4, radius=20, centre=0, orbit=2.0, max_hits=2),
    hold_fx=[FX("ring", anchor="feet", radius=20, dur=0.4, width=0.8, loop=True, color="main"),
             FX("burst", anchor="root", size=2.0, count=8, dur=0.4, loop=True, color="second", motif="glyph")],
)

# =========================================================================================== F: A Hundred Halls of Drifted Snow
F = Move(
    tap=Clip([
        # arms low, then one slow arc of both arms out and up to the sky: the aurora flares
        K(0.2, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), head=(-10, 0, 0), R=(0.35, -0.85, -0.25, 0.9),
                 rw=(0, 0, 0), L=(-0.35, -0.85, -0.25, 0.9), lw=(0, 0, 0), feet=stand(0.5)), ease="inout",
          mark="SuperArmorStart",
          fx=[FX("darken", intensity=0.5, dur=8.0)]),
        K(0.6, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(14, 0, 0), head=(22, 0, 0), R=(0.3, 1, 0.1, 1), rw=(0, 0, 0),
                 L=(-0.3, 1, 0.1, 1), lw=(0, 0, 0), feet=tiptoe(0.5)), ease="inout", hold=0.25, tremble=1.0,
          sfx=["the_snow_queen/aurora_flare"],
          fx=[FX("rays", anchor="feet", radius=50, count=9, height=160, dur=2.2, color="main"),
              FX("field", anchor="feet", radius=70, dur=7.0, color="second"),
              FX("lift", anchor="feet", radius=50, count=34, dur=2.0, color="main")]),
        # a pirouette, arms out: the snow walls rise all round, a hundred halls
        K(0.45, S(lt=(0, 0, 0), lt_p=(0, -0.05, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.95, 0.2, -0.1, 1),
                  rw=(0, 0, 0), L=(-0.95, 0.2, -0.1, 1), lw=(0, 0, 0), feet=one_leg("L", 0.6), legs=PASSE),
          spin=360, hold=0.12, hit=(-0.1, 0.0), hitstop=0.08, sfx=["the_snow_queen/snow_walls"],
          fx=[FX("spikes", anchor="feet", pattern="ring", length=63, count=10, height=12, dur=1.2, color="main"),
              FX("zone", anchor="feet", radius=70, dur=3.0, dome=True, color="second"),
              FX("ring", anchor="feet", radius=70, dur=1.2, width=3.0, color="main"),
              FX("shake", intensity=0.5, dur=0.5)]),
        # two flicks free the living snowflakes from the drifts
        K(0.13, S(lt=(-4, -25, 0), lt_p=(0, -0.2, 0), ut=(-2, -20, 0), head=(4, 10, 0), R=(1, 0.0, -0.35, 1),
                  rw=(0, 0, -30), L=(-0.4, -0.3, -0.4, 0.6), lw=(0, 0, 0), feet=stand(0.55)), snap=0.15,
          sfx=["the_snow_queen/snowflake_beasts"],
          fx=[FX("summon", anchor="front", dist=35, count=3, size=4, dur=2.4, color="second")]),
        K(0.13, S(lt=(-4, 25, 0), lt_p=(0, -0.2, 0), ut=(-2, 20, 0), head=(4, -10, 0), R=(0.4, -0.3, -0.4, 0.6),
                  rw=(0, 0, 0), L=(-1, 0.0, -0.35, 1), lw=(0, 0, 30), feet=stand(0.55)), snap=0.15,
          fx=[FX("summon", anchor="front", dist=50, count=3, size=4, dur=2.4, color="main")]),
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.15, 0), ut=(4, 0, 0), head=(6, 0, 0), R=FOLDED_R, rw=(0, 0, 0),
                 L=FOLDED_L, lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.1),
        Cut("The Third Kiss", window=1.5, reoffer=9.0,
            strike=strike("circle", knock="none", power=8, at="VFX_Ultimate", radius=30, centre=20),
            motion=dash("VFX_Glide", "Impact", 25),
            notes="Any time while the palace stands (9 s; when it runs out she goes by herself): she glides to "
                  "the enemy with the most splinters and blows the Third Kiss, frozen 1.5 s."),
        # she glides in a low arabesque toward the one with the most splinters
        K(0.35, S(lt=(-26, 0, 0), lt_p=(0, -0.2, 0), ut=(-6, 0, 0), head=(22, 0, 0), R=(0.85, 0.0, -0.45, 1),
                  rw=(0, 0, 0), L=(-0.85, 0.0, -0.45, 1), lw=(0, 0, 0), feet=one_leg("L", 0.3), legs=ARABESQUE),
          ease="inout", hold=0.2, mark="VFX_Glide",
          fx=[FX("trail", anchor="root", dur=0.8, width=5.0, afterimages=5, color="second"),
              FX("hero", shape="tower", species="crystal", anchor="feet", dist=-14, size=60, strike=0.81, dur=4.0,
                 color="main", color2="second")]),
        # fingertips to her lips...
        K(0.22, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-2, 0, 0), head=(0, 0, 6), R=(-0.4, 0.55, -0.65, 0.5),
                  rw=(0, 0, 0), L=(-0.55, -0.3, 0.3, 0.65), lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.2,
          sfx=["the_snow_queen/kiss"],
          fx=[FX("charge", anchor="hand_r", size=3.0, dur=0.4, color="main")]),
        # ...and the Third Kiss, blown from a deep lunge
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.6, 0), ut=(-6, 0, 0), head=(10, 0, 8), R=(0.1, 0.35, -1, 1),
                  rw=(0, 0, 0), L=(-0.55, 0.5, 0.45, 0.9), lw=(0, 0, 0), feet=lunge("R", 1.6)), snap=0.2,
          hitstop=0.3, hit=(0.0, 0.1), payoff=True, mark=["Impact", "VFX_Ultimate", "Release",
                                                          "SuperArmorEnd@+0.3"],
          sfx=["the_snow_queen/frozen"],
          fx=[FX("flash", intensity=0.6, dur=0.3, color="main"),
              FX("projectile", anchor="hand_r", size=3.4, range=30, speed=120, trail=True, impact=True,
                 color="main", motif="snow"),
              FX("burst", anchor="front", dist=20, size=7.0, count=50, dur=1.4, color="main", motif="star"),
              FX("ring", anchor="feet", radius=70, dur=1.0, width=4.0, count=3, color="second"),
              FX("shake", intensity=0.9, dur=0.6)]),
        K(0.25, S(lt=(-12, 0, 0), lt_p=(0, -0.58, 0), ut=(-4, 0, 0), head=(8, 0, 8), R=(0.12, 0.35, -0.98, 0.98),
                  rw=(0, 0, 0), L=(-0.55, 0.5, 0.45, 0.9), lw=(0, 0, 0), feet=lunge("R", 1.55)), hold=0.2),
        Tail("She turns away, looking back over her shoulder, a hand lifted."),
        K(0.45, S(lt=(4, 60, 0), lt_p=(0, -0.15, 0), ut=(6, 10, 0), head=(4, -50, 0), R=(0.5, 0.55, -0.3, 0.7),
                  rw=(0, 0, 0), L=(-0.35, -0.9, 0.1, 0.92), lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.8,
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=2.2, color="second", motif="snow"),
              FX("zone", anchor="feet", radius=70, dur=2.4, color="main")]),
    ], notes="Arms arc up (aurora), pirouette (snow walls), flicks free the snowflakes | The Third Kiss | turns away."),
    # the walls rise harmlessly: the palace holds, it doesn't hit
    strike=strike("circle", knock="none", power=0, radius=70, damage=False),
)


# =========================================================================================== Awakening: Queen of the Mirror of Reason
AWAKEN = Clip([
    # she gazes down at her reflection in the frozen lake
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.2, 0), ut=(-8, 0, 0), head=(-24, 0, 0), R=FOLDED_R, rw=(0, 0, 0), L=FOLDED_L,
             lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.6,
      fx=[FX("darken", intensity=0.5, dur=8.0), FX("zone", anchor="feet", radius=30, dur=3.0, color="main")]),
    # kneels and lays her palm on the ice
    K(0.6, S(lt=(-16, 0, 0), lt_p=(0, -0.82, 0), ut=(-10, 0, 0), head=(-16, 0, 0), R=(0.15, -0.85, -0.45, 1),
             rw=(0, 0, 0), L=(-0.3, -0.5, -0.4, 0.6), lw=(0, 0, 0), feet=kneel("R")), ease="inout", hold=0.5,
      fx=[FX("cracks", anchor="feet", radius=30, dur=2.0, color="main"),
          FX("ring", anchor="feet", radius=30, dur=1.0, width=1.5, color="second"),
          FX("charge", anchor="root", size=4.0, dur=1.2, color="main")]),
    # rises, lifting the crown high in both hands...
    K(0.6, S(lt=(6, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(16, 0, 0), R=(-0.2, 1, -0.15, 1), rw=(0, 0, 0),
             L=(0.2, 1, -0.15, 1), lw=(0, 0, 0), feet=tiptoe(0.5)), ease="inout", hold=0.2, mark="VFX_Windup",
      fx=[FX("rays", anchor="feet", radius=30, count=8, height=160, dur=2.0, color="main")]),
    # ...and crowns herself: the change
    K(0.16, S(lt=(2, 0, 0), lt_p=(0, -0.1, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(-0.2, 0.95, 0.05, 0.62),
              rw=(0, 0, 0), L=(0.2, 0.95, 0.05, 0.62), lw=(0, 0, 0), feet=stand(0.5)), snap=0.15, hitstop=0.25,
      hold=0.5, mark=["ModelSwap", "VFX_Awaken"], sfx=["the_snow_queen/word_chime"],
      fx=[FX("flash", intensity=0.8, dur=0.35, color="main"),
          FX("hero", shape="emblem", species="crown", anchor="feet", dist=0, size=16, strike=0.1, dur=5.0,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=10, height=160, dur=1.0, color="second"),
          FX("ring", anchor="feet", radius=45, dur=1.0, width=4.0, count=3, color="main"),
          FX("burst", anchor="root", size=6.0, count=50, dur=1.2, color="second", motif="shard"),
          FX("shake", intensity=0.8, dur=0.5)]),
    # she floats up in a slow turn, arms wide...
    K(0.8, S(lt=(4, 0, 0), lt_p=(0, 1.8, 0), ut=(8, 0, 0), head=(10, 0, 0), R=(0.95, 0.25, -0.1, 1), rw=(0, 0, 0),
             L=(-0.95, 0.25, -0.1, 1), lw=(0, 0, 0), feet=air(0.2, 0.2), legs=PASSE, air=True), ease="inout",
      spin=360,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("cyclone", anchor="feet", radius=10, height=16, dur=1.0, color="second"),
          FX("lift", anchor="feet", radius=40, count=34, dur=1.8, color="main")]),
    # ...and a second turn as she settles back onto the ice
    K(0.8, S(lt=(2, 0, 0), lt_p=(0, -0.1, 0), ut=(4, 0, 0), head=(6, 0, 0), R=(0.9, 0.0, -0.2, 0.98), rw=(0, 0, 0),
             L=(-0.9, 0.0, -0.2, 0.98), lw=(0, 0, 0), feet=tiptoe(0.5)), ease="inout", spin=360, mark="Land",
      fx=[FX("ring", anchor="feet", radius=30, dur=1.0, width=2.0, color="second"),
          FX("burst", anchor="root", size=4.0, count=30, dur=1.6, color="main", motif="star")]),
    # regal and ready: one hand extended palm up, the other folded at her waist
    K(0.4, S(lt=(2, -15, 0), lt_p=(0, -0.2, 0), ut=(4, -10, 0), head=(4, 12, 0), R=(0.4, 0.15, -0.9, 0.95),
             rw=(0, 0, 0), L=FOLDED_L, lw=(0, 0, 0), feet={"R": (0.35, -0.3, 0, -20), "L": (-0.25, 0.05, 0)}),
      ease="inout", hold=0.8,
      fx=[FX("burst", anchor="hand_r", size=2.4, count=20, dur=1.6, color="second", motif="snow")]),
], notes="Gazes at her reflection, kneels to touch the ice, crowns herself, floats up in a slow double turn, ready.")


# =========================================================================================== Extras
# X hold: the frost tether thrown at one enemy and towed behind her glide for up to 3 s: upright in the sleigh, the
# reins in her right hand, leaning back on the braid of frost in her left
SLEIGH_TOW = Extra("SleighTow", Clip([
    K(0, S(lt=(12, -10, 0), lt_p=(0, 0.5, 0), ut=(8, -10, 0), head=(-4, 15, 0), R=(-0.05, 0.25, -0.95, 0.75),
           rw=(0, 0, 0), L=(-0.35, -0.3, 0.45, 0.65), lw=(0, 0, 0), feet=stand(0.45), air=True),
      sfx=["the_snow_queen/sleigh_bells"],
      fx=[FX("trail", anchor="root", dur=1.0, width=4.0, afterimages=3, color="second"),
          FX("tether", anchor="hand_l", dist=18, width=1.2, dur=1.0, hand=True, color="second")]),
    # a tug on the tether, glancing back at the catch
    K(0.35, S(lt=(18, -16, 0), lt_p=(0, 0.52, 0), ut=(10, -16, 0), head=(-2, 30, 0), R=(-0.05, 0.3, -0.95, 0.75),
              rw=(0, 0, 0), L=(-0.3, -0.35, 0.6, 0.75), lw=(0, 0, 0), feet=stand(0.45), air=True), ease="inout",
      fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.5, color="main", motif="shard")]),
    K(0.35, S(lt=(12, -10, 0), lt_p=(0, 0.5, 0), ut=(8, -10, 0), head=(-4, 15, 0), R=(-0.05, 0.25, -0.95, 0.75),
              rw=(0, 0, 0), L=(-0.35, -0.3, 0.45, 0.65), lw=(0, 0, 0), feet=stand(0.45), air=True), ease="inout"),
], loop=True, notes="X hold (up to 3 s): upright in the swan sleigh, the reins in one hand, leaning back on the frost "
                    "tether in the other and glancing back at the towed enemy."), role="loop", key="X")

# Passive, The Second Kiss (once every 20 s): her first M1 on an enemy carrying 3 heart splinters becomes a kiss on
# the brow. She glides in, kisses her fingertips and lays them on the target's brow; a frost rose blooms there and
# their hotbar goes blank for 4 s.
SECOND_KISS = Extra("SecondKiss", Clip([
    K(0.16, S(lt=(-10, 0, 0), lt_p=(0, -0.25, 0), ut=(-4, 0, 0), head=(4, 0, 6), R=(-0.4, 0.55, -0.65, 0.5),
              rw=(0, 0, 0), L=(-0.6, -0.4, 0.25, 0.7), lw=(0, 0, 0), feet=lunge("L", 0.9)), ease="inout",
      hold=0.12, sfx=["the_snow_queen/kiss"],
      fx=[FX("charge", anchor="hand_r", size=1.6, dur=0.3, color="main")]),
    # her fingertips laid on their brow, head tilted
    K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.35, 0), ut=(-6, 0, 0), head=(6, 0, 12), R=(0.1, 0.4, -1, 1),
              rw=(0, 0, 0), L=(-0.6, -0.4, 0.3, 0.7), lw=(0, 0, 0), feet=lunge("L", 1.25)), ease="out",
      hitstop=0.08, hit=(0.0, 0.1), payoff=True, mark="VFX_Kiss", sfx=["the_snow_queen/forget"],
      fx=[FX("burst", anchor="hand_r", size=1.8, count=18, dur=0.8, color="main", motif="snow"),
          FX("ring", anchor="hand_r", radius=4, dur=0.6, width=0.6, air=True, color="second")]),
    K(0.2, S(lt=(-14, 0, 0), lt_p=(0, -0.35, 0), ut=(-4, 0, 0), head=(6, 0, 14), R=(0.1, 0.42, -0.98, 0.98),
             rw=(0, 0, 0), L=(-0.6, -0.4, 0.3, 0.7), lw=(0, 0, 0), feet=lunge("L", 1.2)), hold=0.2),
    # she withdraws the hand and folds it at her waist
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(4, 0, 4), R=FOLDED_R, rw=(0, 0, 0),
             L=FOLDED_L, lw=(0, 0, 0), feet=stand(0.5)), ease="inout", hold=0.25),
], notes="Passive, The Second Kiss: fingertips kissed, then laid on the target's brow; a frost rose blooms and they "
         "forget their moves for 4 s."), role="passive")

KIT = Kit("The Snow Queen", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[SLEIGH_TOW, SECOND_KISS],
          notes="v5: the troll-mirror splinters (eye and heart) made visible; X, V and F re-cut into recasts; C gets "
                "its Pull hold.")
