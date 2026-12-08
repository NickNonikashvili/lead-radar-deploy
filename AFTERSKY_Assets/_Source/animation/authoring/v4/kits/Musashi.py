"""Musashi (Historical, katana in the right hand, the wakizashi in the left): Two Heavens as One.

The reference kit for v5 (staged moves, ring variants, extras, contact hitstop, sound cues). Every clip is its own
choreography, written from the ability's text and ABILITY_UPGRADE_PLAN.md section 4.1:
  M1   five different cuts: kesa diagonal, wakizashi backhand, rising cut, spinning double cut, the crossing X-cut.
  Z    Red Leaves Cut: iai crouch, both swords drawn up, crossed down onto the weapons, ripped out | tail: leaves, resheathe.
  X    Spark from the Flint: crouch, 18-stud lunge, rising launch, down low | recast on hit: Chasing Spark (air spin cut).
  C    Mountain-Sea Change: the brush circle, then the lit ring's technique - Earth (tap) crater cut, Water three
       flowing cuts on a dash, Fire five burning cuts, Wind airborne whirl into a 40-stud cyclone slash, Void the
       silent cut that lands 0.6 s late.
  V    The Hanging Pine of Ichijoji: blades into the earth, the pine sweeps a line | recast: String of Fish | tail: chiburi.
  F    The Oar at Ganryujima: bow, the phantom boat (hold: row on), carve the oar, rise, one blow | tail: sheathe.
  Awaken  Reigando: seiza, three brush strokes, five rings light, he floats up in ink and draws both blades.
  Extras  M1 hold quick-draw lunge; Cross-Block (loop) and Cross-Catch (passive); Ripen and Ripen idle (upper body).
"""
from powers_v4_lib import *  # noqa: F401,F403

# ---- recurring stances (only the guard is shared; every strike pose is written where it is used) -------------------
GUARD = S(lt=(-6, 18, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0),
          R=(0.35, -0.15, -0.9, 0.75), aim=(-0.15, 0.4, -1),          # katana forward, point at the throat
          L=(-0.25, -0.2, -0.9, 0.7), feet=lunge("L", 1.0))            # wakizashi low in front
IAI = S(lt=(-14, 35, 0), lt_p=(0, -0.95, 0), ut=(-6, 10, 0), head=(-12, -30, 0),
        R=(-0.5, -0.8, -0.2, 0.62), aim=(0.3, -0.25, 1),             # hand on the hilt at the left hip, blade back
        L=(-0.25, -0.9, -0.1, 0.6), feet=lunge("R", 1.1))            # the iai crouch: both swords "sheathed"

# =========================================================================================== M1: Two Heavens string
M1 = [
    # 1. kesa-giri: the katana falls from high right to low left as he steps in
    Clip([
        K(0.14, S(lt=(2, -28, 0), lt_p=(0, -0.5, 0), ut=(8, -22, 0), R=(0.7, 0.8, 0.25, 0.85), aim=(0.3, 0.5, 0.8),
                  L=(-0.4, -0.6, -0.5, 0.7), feet=lunge("L", 1.0))),
        K(0.09, S(lt=(-16, 30, 0), lt_p=(0, -0.75, 0), ut=(-10, 24, 0), R=(-0.6, -0.6, -0.6, 1.0),
                  aim=(-0.5, -0.7, -0.6), L=(-0.6, -0.4, 0.3, 0.7), feet=lunge("L", 1.45)),
          snap=0.15, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=160, tilt=55, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=1.0, count=8, dur=0.35, color="second", motif="leaf")]),
        K(0.16, S(lt=(-10, 24, 0), lt_p=(0, -0.65, 0), ut=(-4, 18, 0), R=(-0.4, -0.75, -0.4, 0.95),
                  aim=(-0.3, -0.6, -0.7), L=(-0.5, -0.5, 0.1, 0.7), feet=lunge("L", 1.4)), hold=0.08),
    ], notes="Kesa-giri: high-right to low-left diagonal with the katana on a long step."),
    # 2. the wakizashi answers backhand, flat across, as the katana pulls back over the shoulder
    Clip([
        K(0.12, S(lt=(0, -35, 0), lt_p=(0, -0.55, 0), ut=(0, -22, 0), L=(0.65, 0.1, -0.45, 0.75),
                  R=(0.5, 0.45, 0.35, 0.6), aim=(0, 1, 0.2), feet=lunge("L", 1.2))),
        K(0.08, S(lt=(-8, 38, 0), lt_p=(0, -0.7, 0), ut=(2, 32, 0), L=(-1.0, 0.05, -0.35, 1.0),
                  R=(0.6, 0.5, 0.3, 0.6), aim=(0.1, 1, 0.4), feet=lunge("R", 1.3)),
          snap=0.18, hitstop=0.05, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=8, arc=170, tilt=8, spin=1, width=1.0, dur=0.2, color="accent",
                 particles=True),
              FX("burst", anchor="front", dist=3.5, size=0.8, count=6, dur=0.3, color="second", motif="leaf")]),
        K(0.15, S(lt=(-4, 30, 0), lt_p=(0, -0.6, 0), ut=(0, 26, 0), L=(-0.85, -0.3, -0.2, 0.9),
                  R=(0.55, 0.35, 0.2, 0.62), aim=(0.1, 1, 0.3), feet=lunge("R", 1.25)), hold=0.1),
    ], notes="The wakizashi's backhand flat cut, katana cocked high behind."),
    # 3. gyaku-kesa: from a deep crouch the katana rips up from low left to high right, onto the toes
    Clip([
        K(0.13, S(lt=(-14, 40, 0), lt_p=(0, -1.0, 0), ut=(-8, 18, 0), R=(-0.5, -0.8, -0.3, 0.9),
                  aim=(-0.3, -0.8, -0.5), L=(-0.2, -0.4, -0.8, 0.75), feet=wide(0.95, 0.2))),
        K(0.09, S(lt=(10, -30, 0), lt_p=(0, 0.1, 0), ut=(8, -20, 0), head=(8, 0, 0), R=(0.6, 0.9, -0.3, 1.0),
                  aim=(0.4, 0.9, -0.2), L=(-0.7, -0.5, 0.2, 0.8), feet=tiptoe()),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12",
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=70, spin=-1, width=1.2, dur=0.22, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=0.9, count=6, dur=0.3, color="accent", motif="spark")]),
        K(0.16, S(lt=(4, -22, 0), lt_p=(0, -0.3, 0), ut=(4, -14, 0), R=(0.55, 0.7, -0.4, 0.95),
                  aim=(0.3, 0.8, -0.3), L=(-0.6, -0.6, 0.1, 0.8), feet=stand(0.7)), hold=0.08),
    ], notes="Gyaku-kesa: a rising cut from a crouch, finishing on the toes."),
    # 4. a full turn to the right with both blades out flat: two cuts in one spin
    Clip([
        K(0.1, S(lt=(-6, 34, 0), lt_p=(0, -0.7, 0), ut=(0, 20, 0), R=(-0.5, -0.1, -0.7, 0.8),
                 aim=(-0.8, 0, -0.5), L=(-0.85, -0.1, 0.2, 0.8), feet=wide(0.9)),
          fx=[FX("slash", anchor="root", radius=10, arc=340, tilt=4, spin=-1, width=1.4, dur=0.3, color="main",
                 particles=True, delay=0.06)]),
        K(0.24, S(lt=(-10, 0, 0), lt_p=(0, -0.75, 0), R=(1, 0, -0.25, 1), aim=(1, 0, -0.4),
                  L=(-1, 0, -0.25, 1), feet=wide(1.0)), spin=-360, hit=(-0.16, 0.04), mark="ComboWindow@+0.1"),
        K(0.1, S(lt=(-12, -12, 0), lt_p=(0, -0.8, 0), R=(0.8, -0.25, -0.5, 1), aim=(0.7, -0.3, -0.6),
                 L=(-0.8, -0.25, -0.5, 1), feet=wide(1.05)), hitstop=0.05,
          fx=[FX("burst", anchor="root", size=1.2, count=10, dur=0.4, color="second", motif="leaf")]),
        K(0.14, S(lt=(-6, -8, 0), lt_p=(0, -0.6, 0), R=(0.6, -0.5, -0.4, 0.9), aim=(0.5, -0.5, -0.7),
                  L=(-0.6, -0.5, -0.4, 0.9), feet=wide(0.95)), hold=0.06),
    ], notes="A spin to the right with both blades held out flat."),
    # 5. the crossing X-cut: blades crossed high before the face, then ripped down and apart (0.35 s stagger)
    Clip([
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(6, 0, 0), R=(-0.3, 0.85, -0.45, 0.8),
                  aim=(-0.55, 0.75, 0.25), L=(0.3, 0.85, -0.45, 0.8), feet=tiptoe(0.6)), hold=0.06, tremble=1.5),
        K(0.09, S(lt=(-22, 0, 0), lt_p=(0, -1.05, 0), ut=(-12, 0, 0), R=(0.8, -0.5, -0.55, 1),
                  aim=(0.6, -0.6, -0.6), L=(-0.8, -0.5, -0.55, 1), feet=lunge("L", 1.45)),
          snap=0.25, hitstop=0.12, hit=True,
          fx=[FX("slash", anchor="root", radius=10, arc=150, tilt=52, spin=-1, width=1.6, dur=0.28, color="main",
                 particles=True),
              FX("slash", anchor="root", radius=10, arc=150, tilt=-52, spin=1, width=1.6, dur=0.28, color="main"),
              FX("burst", anchor="front", dist=4, size=1.6, count=16, dur=0.6, color="second", motif="leaf"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.18, S(lt=(-14, 0, 0), lt_p=(0, -0.9, 0), ut=(-6, 0, 0), R=(0.75, -0.65, -0.3, 0.95),
                  aim=(0.5, -0.7, -0.4), L=(-0.75, -0.65, -0.3, 0.95), feet=lunge("L", 1.4)), hold=0.25),
    ], notes="Juji-giri: both blades crossed high, ripped down and outward; 0.35 s stagger."),
]

# =========================================================================================== Z: Red Leaves Cut
# Stage 1 (committed, ends 1.14 s): iai crouch (the click is the warning), both swords drawn up, crossed down onto
# the weapons, ripped outward. Tail: red leaves fall while he holds zanshin, then resheathes.
Z = Move(
    tap=Clip([
        K(0.26, IAI, ease="inout", label="gather", hold=0.2, tremble=1.2,
          sfx=[SFX("musashi/tsuba_click"), SFX("musashi/breath", delay=0.1)],
          fx=[FX("charge", anchor="hand_r", size=2.2, dur=0.5, color="main"),
              FX("ring", anchor="feet", radius=6, dur=0.5, width=0.8, color="dark")]),
        # both swords leave the "sheath" upward, crossing in front of him
        K(0.09, S(lt=(6, -15, 0), lt_p=(0, -0.2, 0), ut=(10, -22, 0), head=(8, 0, 0), R=(0.5, 0.85, -0.2, 1),
                  aim=(0.3, 0.9, 0.2), L=(-0.5, 0.85, -0.2, 1), feet=lunge("R", 1.3)), snap=0.2, label="release",
          sfx=["musashi/draw"],
          fx=[FX("slash", anchor="root", radius=11, arc=200, tilt=62, spin=1, width=2.0, dur=0.3, color="main",
                 particles=True),
              FX("shake", intensity=0.25, dur=0.2)]),
        # the two crescents cross DOWNWARD: the disarming blow on the weapons
        K(0.1, S(lt=(-28, 0, 0), lt_p=(0, -1.15, 0), ut=(-14, 0, 0), head=(10, 0, 0), R=(-0.55, -0.55, -0.65, 1),
                 aim=(-0.45, -0.7, -0.55), L=(0.55, -0.55, -0.65, 1), feet=lunge("R", 1.6)),
          ease="in", hitstop=0.14, hit=True, sfx=["musashi/brush"],
          fx=[FX("slash", anchor="root", radius=14, arc=210, tilt=55, spin=-1, width=2.8, dur=0.35, color="main",
                 particles=True),
              FX("slash", anchor="root", radius=14, arc=210, tilt=-55, spin=1, width=2.8, dur=0.35, color="main"),
              FX("burst", anchor="front", dist=6, size=2.6, count=24, dur=0.7, color="second", motif="leaf"),
              FX("shake", intensity=0.55, dur=0.3)]),
        # the second blow: both blades ripped outward, flinging the weapons away as leaves
        K(0.16, S(lt=(-12, 0, 0), lt_p=(0, -0.7, 0), ut=(4, 0, 0), R=(1, -0.1, -0.45, 1), aim=(0.9, 0.1, -0.4),
                  L=(-1, -0.1, -0.45, 1), feet=lunge("R", 1.7)), snap=0.12, hitstop=0.1, hit=True,
          fx=[FX("cone", anchor="front", length=14, angle=70, dur=0.5, color="second"),
              FX("burst", anchor="front", dist=9, size=3.2, count=36, dur=1.2, color="accent", motif="leaf"),
              FX("ring", anchor="front", dist=7, radius=10, dur=0.6, width=1.6, color="main")]),
        K(0.14, S(lt=(-10, 4, 0), lt_p=(0, -0.65, 0), ut=(2, 2, 0), R=(0.85, -0.35, -0.35, 0.95),
                  aim=(0.7, -0.2, -0.6), L=(-0.85, -0.35, -0.35, 0.95), feet=lunge("R", 1.6)), hold=0.05),
        Tail("Zanshin while the red and gold leaves come down, then both blades back into the sash."),
        K(0.3, S(lt=(-4, 10, 0), lt_p=(0, -0.55, 0), ut=(0, 6, 0), head=(-6, 0, 0), R=(0.6, -0.75, -0.2, 0.95),
                 aim=(0.4, -0.5, -0.8), L=(-0.6, -0.75, -0.2, 0.95), feet=lunge("R", 1.4)), ease="inout",
          hold=0.45, sfx=["musashi/leaves"],
          fx=[FX("burst", anchor="root", size=4.0, count=30, dur=1.8, color="second", motif="leaf")]),
        K(0.3, S(lt=(-2, 6, 0), lt_p=(0, -0.3, 0), head=(-8, 0, 0), R=(-0.45, -0.8, -0.15, 0.62), aim=(0.3, -0.3, 1),
                 L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.7)), ease="inout", hold=0.15,
          sfx=[SFX("musashi/tsuba_click", delay=0.25)]),
    ], notes="Iai crouch, both swords drawn upward, crossed down onto the weapons and ripped outward (stage 1, "
             "1.1 s); tail: leaves fall, resheathe."),
    strike=strike("cone", knock="down", power=10, reach=14, angle=70),
    hold_fx=[FX("zone", anchor="feet", radius=10, dur=0.4, loop=True, color="dark"),
             FX("charge", anchor="hand_r", size=2.4, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.2, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== X: Spark from the Flint
# Stage 1 (ends 1.0 s): 0.25 s crouch, the 18-stud lunge, the rising launch, down into a low crouch.
# Recast, on hit only (0.6 s): Chasing Spark - he springs after the launched target for an airborne spin cut.
X = Move(
    tap=Clip([
        K(0.25, S(lt=(-22, -20, 0), lt_p=(0, -1.25, 0), ut=(-6, -10, 0), head=(14, 18, 0),
                  R=(0.25, -0.55, -0.45, 0.75), aim=(-0.1, 0.05, -1), L=(0.35, -0.5, -0.5, 0.75),
                  feet=lunge("L", 1.2)), label="gather", hold=0.1, tremble=1.8, sfx=["musashi/breath"],
          fx=[FX("charge", anchor="tip", size=1.8, dur=0.35, color="second")]),
        # the spark: body flat out, both blades driven forward together
        K(0.08, S(lt=(-38, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(26, 0, 0), R=(0.1, -0.1, -1, 1),
                  aim=(0, 0, -1), L=(0.2, -0.1, -1, 1), feet=lunge("L", 1.8)),
          snap=0.2, hitstop=0.12, hit=True, mark=["VFX_Dash", "IFrameStart"], label="release",
          sfx=["musashi/draw"],
          fx=[FX("trail", anchor="root", dur=0.35, width=2.2, afterimages=5, color="main"),
              FX("burst", anchor="front", dist=3, size=2.2, count=22, dur=0.5, color="second", motif="spark"),
              FX("flash", intensity=0.25, dur=0.1, color="core"),
              FX("shake", intensity=0.4, dur=0.2)]),
        # the launch: both blades rip upward, he follows on a hop
        K(0.12, S(lt=(14, 0, 0), lt_p=(0, 1.2, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.2, 1, -0.3, 1),
                  aim=(0.1, 1, -0.2), L=(-0.2, 1, -0.3, 1), feet=air(0.5, 0.4), air=True),
          snap=0.1, tier="Heavy", hit=True, mark="IFrameEnd",
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=88, spin=-1, width=1.6, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.5, color="accent", motif="spark")]),
        # down into a low crouch, eyes up on the target: the chase decision
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -1.15, 0), ut=(-4, 0, 0), head=(-18, 0, 0), R=(0.45, -0.45, -0.35, 0.85),
                 aim=(0.3, 0.6, -0.6), L=(-0.45, -0.45, -0.3, 0.85), feet=wide(1.0, 0.25)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=6, dur=0.35, width=0.8, color="second")]),
        K(0.1, S(lt=(-12, 0, 0), lt_p=(0, -1.05, 0), ut=(-2, 0, 0), head=(-22, 0, 0), R=(0.45, -0.35, -0.4, 0.85),
                 aim=(0.25, 0.75, -0.5), L=(-0.45, -0.4, -0.35, 0.85), feet=wide(1.0, 0.25))),
        Cut("Chasing Spark", window=0.6, on_hit=True,
            strike=strike("circle", knock="up", power=6, radius=9, centre=5),
            motion=leap("VFX_Jump", "Land", 9, 6),
            notes="Hit-confirm (0.6 s): spring after the launched target and cut once in a full airborne turn, "
                  "keeping them up. On Wind the chase reaches 27 studs."),
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, 1.9, 0), ut=(6, 0, 0), head=(-14, 0, 0), R=(0.6, 0.6, -0.3, 0.95),
                  aim=(0.6, 0.7, 0.1), L=(-0.6, 0.6, -0.3, 0.95), feet=air(0.5, 0.6), air=True),
          mark="VFX_Jump", fx=[FX("trail", anchor="root", dur=0.3, width=1.6, afterimages=3, color="second")]),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, 2.6, 0), R=(0.95, 0.1, -0.3, 1), aim=(1, 0.1, -0.3),
                 L=(-0.95, 0.1, -0.3, 1), feet=air(0.6, 0.8), air=True), spin=-360, hit=(-0.12, 0.0),
          hitstop=0.12, payoff=True, sfx=["musashi/brush"],
          fx=[FX("slash", anchor="root", radius=9, arc=340, tilt=10, spin=-1, width=1.6, dur=0.3, color="second",
                 particles=True, delay=-0.25),
              FX("burst", anchor="front", dist=3, size=1.8, count=16, dur=0.5, color="accent", motif="spark")]),
        K(0.22, S(lt=(-18, 0, 0), lt_p=(0, -1.2, 0), ut=(-6, 0, 0), R=(0.6, -0.4, 0.6, 0.9), aim=(0.5, -0.2, 0.8),
                  L=(-0.6, -0.4, 0.6, 0.9), feet=wide(1.05, 0.3)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.4, width=1.0, color="second")]),
        Tail("Rising from the low landing, blades crossed behind."),
        K(0.25, S(lt=(-8, 10, 0), lt_p=(0, -0.7, 0), R=(0.55, -0.6, 0.4, 0.9), aim=(0.4, -0.4, 0.8),
                  L=(-0.55, -0.6, 0.4, 0.9), feet=wide(0.95, 0.2)), ease="inout", hold=0.3),
    ], notes="Crouch, flat 18-stud lunge with both blades, rising launch, down low (stage 1, 1.0 s); recast on hit: "
             "Chasing Spark, an airborne spin cut after the launched target; tail: rise from the landing."),
    strike=strike("line", knock="up", power=9, reach=18, width=8),
    motion=dash("VFX_Dash", "HitEnd", 18),
    hold_fx=[FX("charge", anchor="tip", size=2.0, dur=0.4, loop=True, color="second"),
             FX("tether", anchor="hands", dist=4, width=0.3, dur=0.4, loop=True, color="dark")],
)


# =========================================================================================== C: Mountain-Sea Change
# The brush circle (0.6 s, the warning: it shows which ring is lit), then the lit ring's own technique. Five clips:
# the tap is Earth; Water, Fire, Wind and Void are variants (selector "ring"). Every one locks at most 1.5 s.
def brush_circle(gather=False):
    """The dial turns: the katana tip draws a circle in the air; the last stroke clacks the dial."""
    return [
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), R=(0.8, 0.5, -0.4, 1), aim=(0.6, 0.7, -0.3),
                  L=(-0.15, 0.1, -0.6, 0.55), feet=stand(0.7)), sfx=["musashi/brush"],
          fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=-4, size=26, strike=0.5, dur=2.0,
                 color="main", color2="second")]),
        K(0.16, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), R=(-0.1, 1, -0.4, 1), aim=(-0.3, 0.9, -0.2),
                  L=(-0.15, 0.1, -0.6, 0.55), feet=stand(0.7)), ease="linear"),
        K(0.16, S(lt=(2, 0, 0), lt_p=(0, -0.35, 0), R=(-0.85, 0.3, -0.4, 1), aim=(-0.7, 0.2, -0.5),
                  L=(-0.15, 0.1, -0.6, 0.55), feet=stand(0.7)), ease="linear"),
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), R=(0.1, -0.2, -1, 1), aim=(0, 0.1, -1),
                  L=(-0.2, -0.3, -0.9, 0.7), feet=lunge("L", 1.0)), ease="linear",
          label="gather" if gather else None, hold=0.06, tremble=1.0, sfx=["musashi/clack"],
          fx=[FX("ring", anchor="feet", radius=8, dur=0.5, width=1.0, count=5, color="second")]),
    ]


C_EARTH = Clip(brush_circle(gather=True) + [
    # Earth: a hop with the katana raised two-handed...
    K(0.18, S(lt=(10, 0, 0), lt_p=(0, 2.2, 0), ut=(8, 0, 0), R=(0.1, 1, 0.25, 0.95), aim=(0, 0.4, 1),
              L=(-0.1, 1, 0.25, 0.9), feet=air(0.5, 1.0), air=True), ease="out", mark="VFX_Jump", label="release"),
    # ...dropped straight into the ground: the crater cut that breaks guard
    K(0.16, S(lt=(-34, 0, 0), lt_p=(0, -1.6, 0), ut=(-16, 0, 0), head=(14, 0, 0), R=(0.05, -0.75, -0.65, 1),
              aim=(0, -0.85, -0.5), L=(-0.1, -0.7, -0.6, 0.95), feet=squat(1.05)),
      ease="in", hitstop=0.22, hit=True, mark="Impact", sfx=["musashi/brush"],
      fx=[FX("ring", anchor="feet", radius=16, dur=0.6, width=3.0, count=2, color="main"),
          FX("cracks", anchor="front", dist=3, radius=16, dur=1.4, color="second"),
          FX("debris", anchor="front", dist=3, count=16, size=1.6, dur=1.2),
          FX("burst", anchor="front", dist=3, size=3.0, count=26, dur=0.8, color="accent", motif="rock"),
          FX("shake", intensity=0.8, dur=0.45)]),
    K(0.12, S(lt=(-26, 0, 0), lt_p=(0, -1.4, 0), ut=(-12, 0, 0), head=(10, 0, 0), R=(0.08, -0.72, -0.62, 1),
              aim=(0, -0.85, -0.5), L=(-0.1, -0.68, -0.58, 0.95), feet=squat(1.05)), hold=0.06),
    Tail("He rises into a wide cross-guard while the dial settles."),
    K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.55, 0), R=(-0.4, 0.3, -0.85, 0.85), aim=(-0.4, 0.85, -0.2),
             L=(0.4, 0.3, -0.85, 0.85), feet=wide(0.95)), ease="inout", hold=0.4, tremble=0.6),
], notes="Earth: the brush circle, a hop, the dropped 16-stud crater cut that breaks guard; tail: cross-guard.")

C_WATER = Move(tap=Clip(brush_circle() + [
    # Water (new): three flowing cuts along a 20-stud dash, never stopping
    K(0.1, S(lt=(-24, 26, 0), lt_p=(0, -0.85, 0), ut=(-6, 20, 0), R=(-0.75, -0.25, -0.6, 1), aim=(-0.7, -0.2, -0.6),
             L=(-0.5, -0.4, 0.4, 0.75), feet=lunge("L", 1.6)), snap=0.12, hitstop=0.1, hit=True,
      mark="VFX_Dash", sfx=["musashi/drip"],
      fx=[FX("trail", anchor="root", dur=0.6, width=2.0, afterimages=6, color="main"),
          FX("slash", anchor="root", radius=10, arc=170, tilt=20, spin=-1, width=1.6, dur=0.3, color="main",
             particles=True),
          FX("burst", anchor="front", dist=3, size=1.4, count=14, dur=0.5, color="second", motif="drop")]),
    K(0.12, S(lt=(-20, -28, 0), lt_p=(0, -0.7, 0), ut=(-4, -20, 0), L=(0.8, -0.2, -0.5, 1),
              R=(0.7, 0.35, 0.3, 0.75), aim=(0.6, 0.5, 0.5), feet=lunge("R", 1.6)), snap=0.12, hitstop=0.1,
      hit=True, sfx=["musashi/drip"],
      fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=-25, spin=1, width=1.6, dur=0.3, color="second",
             particles=True),
          FX("burst", anchor="front", dist=3, size=1.4, count=14, dur=0.5, color="second", motif="drop")]),
    K(0.12, S(lt=(6, 20, 0), lt_p=(0, -0.2, 0), ut=(6, 14, 0), head=(4, 0, 0), R=(0.55, 0.85, -0.35, 1),
              aim=(0.4, 0.85, -0.3), L=(-0.6, -0.5, 0.25, 0.8), feet=lunge("L", 1.5)), snap=0.15, hitstop=0.12,
      hit=True, sfx=["musashi/drip"],
      fx=[FX("slash", anchor="root", radius=11, arc=180, tilt=75, spin=-1, width=2.0, dur=0.35, color="main",
             particles=True),
          FX("ring", anchor="front", dist=4, radius=10, dur=0.7, width=2.0, color="second"),
          FX("burst", anchor="front", dist=4, size=2.0, count=22, dur=0.8, color="second", motif="drop")]),
    K(0.12, S(lt=(-4, 14, 0), lt_p=(0, -0.4, 0), ut=(2, 10, 0), R=(0.5, 0.55, -0.35, 0.9), aim=(0.3, 0.7, -0.4),
              L=(-0.55, -0.55, 0.2, 0.8), feet=lunge("L", 1.4)), hold=0.05),
    Tail("The water settles: the katana lowered in a slow arc to the guard."),
    K(0.35, S(lt=(-6, 18, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=(0.35, -0.15, -0.9, 0.75), aim=(-0.15, 0.4, -1),
              L=(-0.25, -0.2, -0.9, 0.7), feet=lunge("L", 1.0)), ease="inout", hold=0.35),
], notes="Water (new): the brush circle, then three flowing cuts along a 20-stud dash; tail: back to guard."),
    strike=strike("line", knock="back", power=6, reach=20, width=8), motion=dash("VFX_Dash", "HitEnd", 20))


def _fire_cut(i):
    hi = (0.15, -0.2, 0.1, -0.25, 0.05)[i]
    return K(0.1, S(lt=(-8 - 2 * (i % 2), 0, 3 if i % 2 else -3), lt_p=(0, -0.7 - 0.08 * (i % 2), 0),
                    R=(1, hi, -0.2, 1), aim=(1, hi + 0.05, -0.3), L=(-1, -hi, -0.2, 1), feet=wide(1.0)),
             spin=-144, hit=True, hitstop=0.06, sfx=["musashi/crackle"] if i in (0, 2, 4) else None,
             fx=[FX("burst", anchor="front", dist=4, size=1.4, count=12, dur=0.5, color="accent", motif="ember")]
             + ([FX("slash", anchor="root", radius=12, arc=360, tilt=4, spin=-1, width=2.2, dur=0.5,
                    color="accent", particles=True, delay=-0.08),
                 FX("cyclone", anchor="root", radius=12, height=10, dur=0.8, color="second", delay=-0.08)]
                if i == 0 else []))


C_FIRE = Move(tap=Clip(brush_circle() + [_fire_cut(i) for i in range(5)] + [
    K(0.1, S(lt=(-10, 0, 0), lt_p=(0, -0.75, 0), R=(0.8, -0.3, -0.45, 1), aim=(0.7, -0.3, -0.6),
             L=(-0.8, -0.3, -0.45, 1), feet=wide(1.05)), hold=0.05,
      fx=[FX("ring", anchor="feet", radius=12, dur=0.6, width=2.0, color="accent")]),
    Tail("Embers drift down while he rises with both blades low."),
    K(0.35, S(lt=(-4, 6, 0), lt_p=(0, -0.45, 0), R=(0.6, -0.7, -0.25, 0.92), aim=(0.4, -0.5, -0.8),
              L=(-0.6, -0.7, -0.25, 0.92), feet=wide(0.9)), ease="inout", hold=0.35,
      fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="accent", motif="ember")]),
], notes="Fire: the brush circle, then two full turns with both blades out, five burning cuts in a 12-stud whirl."),
    strike=strike("circle", knock="none", power=4, radius=12))

C_WIND = Move(tap=Clip(brush_circle() + [
    # Wind: up into an airborne whirl...
    K(0.28, S(lt=(-4, 0, 6), lt_p=(0, 2.3, 0), R=(1, 0.35, -0.2, 1), aim=(1, 0.3, -0.2),
              L=(-1, -0.25, -0.2, 1), feet=air(0.6, 0.9), air=True), spin=-360, mark="VFX_Jump", sfx=["musashi/gust"],
      fx=[FX("cyclone", anchor="root", radius=8, height=14, dur=0.8, color="second", delay=-0.2)]),
    # ...landing in one huge flat cut that flies 40 studs as a cyclone slash
    K(0.1, S(lt=(-18, -10, 0), lt_p=(0, -0.8, 0), ut=(-6, -8, 0), R=(0.2, 0.0, -1, 1), aim=(0.05, 0.05, -1),
             L=(0.3, -0.4, 0.5, 0.75), feet=lunge("L", 1.6)), ease="in", mark="Land"),
    K(0.08, S(lt=(-22, -30, 0), lt_p=(0, -0.9, 0), ut=(-8, -24, 0), R=(-0.95, -0.05, -0.35, 0.95),
              aim=(-0.9, 0.05, -0.45), L=(0.4, -0.4, 0.5, 0.75), feet=lunge("L", 1.7)), snap=0.12,
      hitstop=0.2, hit=True, sfx=["musashi/gust"],
      fx=[FX("slash", anchor="root", radius=14, arc=200, tilt=6, spin=1, width=3.0, dur=0.6, color="main",
             particles=True, fly=40),
          FX("cone", anchor="front", length=40, angle=30, dur=0.6, color="second"),
          FX("shake", intensity=0.5, dur=0.3)]),
    K(0.12, S(lt=(-16, -26, 0), lt_p=(0, -0.8, 0), ut=(-6, -20, 0), R=(-0.85, -0.2, -0.3, 1),
              aim=(-0.85, -0.1, -0.45), L=(0.4, -0.45, 0.45, 0.75), feet=lunge("L", 1.6)), hold=0.05),
    Tail("He straightens as the cyclone tears away down the line."),
    K(0.35, S(lt=(-2, -8, 0), lt_p=(0, -0.4, 0), R=(0.4, -0.8, -0.2, 0.9), aim=(0.2, -0.5, -0.8),
              L=(-0.4, -0.8, -0.2, 0.9), feet=stand(0.75)), ease="inout", hold=0.4),
], notes="Wind: the brush circle, an airborne whirl, a landing flat cut that flies 40 studs as a cyclone slash."),
    strike=strike("line", knock="back", power=15, reach=40, width=10))

C_VOID = Move(tap=Clip(brush_circle() + [
    # Void (new): a slow sheathe; a click; silence; the cut lands 0.6 s later on everything within 18 studs
    K(0.22, S(lt=(-2, 0, 0), lt_p=(0, -0.35, 0), head=(-12, 0, 0), R=(-0.45, -0.75, -0.2, 0.64),
              aim=(0.35, -0.25, 1), L=(-0.25, -0.85, -0.1, 0.6), feet=stand(0.65)), ease="inout"),
    K(0.05, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), head=(-14, 0, 0), R=(-0.45, -0.8, -0.15, 0.62), aim=(0.3, -0.3, 1),
              L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.65)), hit=(0.6, 0.72), tier="Heavy", payoff=True,
      mark="VFX_Void", sfx=["musashi/void_ting"],
      fx=[FX("darken", intensity=0.35, dur=1.0),
          FX("slash", anchor="root", radius=18, arc=360, tilt=2, spin=-1, width=0.8, dur=0.4, color="dark",
             delay=0.6),
          FX("slash", anchor="root", radius=18, arc=360, tilt=-2, spin=1, width=0.5, dur=0.4, color="rim",
             delay=0.62),
          FX("flash", intensity=0.5, dur=0.12, color="rim", delay=0.6),
          FX("ring", anchor="feet", radius=18, dur=0.7, width=1.2, color="rim", delay=0.6)]),
    K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -0.42, 0), head=(-16, 0, 0), R=(-0.45, -0.8, -0.15, 0.62), aim=(0.3, -0.3, 1),
             L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.65)), ease="linear"),
    Tail("Still as stone while the late cut lands and everything around him falls; he lifts his head."),
    K(0.45, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), head=(-4, 0, 0), R=(-0.45, -0.8, -0.15, 0.62), aim=(0.3, -0.3, 1),
              L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.65)), ease="inout", hold=0.3),
    K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.3, 0), R=(0.2, -0.9, 0.05, 0.85), aim=(0.15, -0.7, 0.6),
             L=(-0.3, -0.9, -0.05, 0.85), feet=stand(0.65)), ease="inout"),
], notes="Void (new): the brush circle, a slow sheathe, a click, silence: the cut lands 0.6 s later within 18 studs."),
    strike=strike("circle", knock="none", power=8, radius=18, at="VFX_Void"))

C = Move(
    tap=C_EARTH,
    variants={"Water": C_WATER, "Fire": C_FIRE, "Wind": C_WIND, "Void": C_VOID},
    selector="ring", tap_variant="Earth",
    strike=strike("circle", knock="back", power=14, radius=16),
    hold_fx=[FX("ring", anchor="feet", radius=8, dur=0.4, width=0.9, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.2, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== V: The Hanging Pine
# Stage 1 (ends 1.1 s): blades into the earth, the pine bursts up, the branches sweep everyone into a line.
# Recast (0.8 s): String of Fish - he blurs down the line, four cuts and a launch, with i-frames. Without the
# recast the pine stands 3 s as cover that blocks projectiles (game code).
V = Move(
    tap=Clip([
        K(0.28, S(lt=(-26, 0, 0), lt_p=(0, -1.55, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.25, -0.85, -0.5, 0.95),
                  aim=(0, -1, -0.1), L=(-0.25, -0.85, -0.5, 0.95), feet=kneel("R")), ease="in", label="gather",
          hold=0.4, tremble=1.6, sfx=["musashi/creak"],
          fx=[FX("cracks", anchor="front", dist=6, radius=26, dur=1.0, color="dark"),
              FX("hero", shape="tree", species="pine", anchor="feet", dist=20, size=34, strike=0.45, dur=3.6,
                 color="dark", color2="main"),
              FX("shake", intensity=0.3, dur=0.5)]),
        # he rips the blades out and up: the branches lash and sweep everyone into a line
        K(0.14, S(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(0.85, 0.75, -0.2, 1),
                  aim=(0.6, 0.8, 0), L=(-0.85, 0.75, -0.2, 1), feet=stand(0.75)), snap=0.2, label="release",
          hit=True, hitstop=0.06,
          fx=[FX("tether", anchor="front", dist=26, width=1.2, dur=0.6, color="dark"),
              FX("cone", anchor="front", length=26, angle=60, dur=0.6, color="dark")]),
        K(0.18, S(lt=(-18, 16, 0), lt_p=(0, -0.85, 0), ut=(-4, 10, 0), head=(10, 0, 0), R=(-0.4, -0.35, -0.7, 0.95),
                  aim=(-0.5, -0.2, -0.8), L=(-0.5, -0.45, 0.35, 0.8), feet=lunge("L", 1.4)), ease="inout"),
        Cut("String of Fish", window=0.8,
            strike=strike("line", knock="up", power=10, reach=26, width=8),
            motion=dash("VFX_Dash", "IFrameEnd", 26),
            notes="Blur down the line with i-frames: four alternating cuts on everyone in it and a launch."),
        K(0.1, S(lt=(-30, 20, 0), lt_p=(0, -0.78, 0), ut=(-6, 14, 0), R=(-0.6, -0.3, -0.75, 1),
                 aim=(-0.6, -0.3, -0.7), L=(-0.6, -0.4, 0.4, 0.8), feet=lunge("L", 1.6)),
          hitstop=0.05, hit=True, mark=["VFX_Dash", "IFrameStart"], sfx=["musashi/brush"],
          fx=[FX("trail", anchor="root", dur=0.8, width=1.8, afterimages=7, color="main"),
              FX("slash", anchor="root", radius=9, arc=150, tilt=30, spin=-1, width=1.2, dur=0.18, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        K(0.1, S(lt=(-30, -22, 0), lt_p=(0, -0.78, 0), ut=(-6, -16, 0), L=(0.7, -0.3, -0.7, 1),
                 R=(0.5, 0.3, 0.5, 0.7), aim=(0.3, 0.6, 0.6), feet=lunge("L", 1.5)), hitstop=0.05, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=-30, spin=1, width=1.2, dur=0.18, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        K(0.1, S(lt=(-32, 26, 0), lt_p=(0, -0.86, 0), ut=(-8, 16, 0), R=(-0.7, -0.5, -0.5, 1),
                 aim=(-0.7, -0.5, -0.5), L=(-0.5, -0.5, 0.5, 0.8), feet=lunge("L", 1.7)), hitstop=0.05, hit=True,
          sfx=["musashi/brush"],
          fx=[FX("slash", anchor="root", radius=9, arc=150, tilt=50, spin=-1, width=1.2, dur=0.18, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        K(0.1, S(lt=(-26, -24, 0), lt_p=(0, -0.78, 0), ut=(-6, -16, 0), L=(0.8, -0.5, -0.4, 1),
                 R=(0.6, -0.5, -0.5, 1), aim=(0.6, -0.5, -0.6), feet=lunge("L", 1.5)), hitstop=0.05, hit=True,
          fx=[FX("slash", anchor="root", radius=9, arc=170, tilt=-45, spin=1, width=1.4, dur=0.2, color="main"),
              FX("burst", anchor="front", dist=3, size=1.4, count=12, dur=0.6, color="dark", motif="ink")]),
        # the last cut launches them: both blades swept up, he leaves the ground with it
        K(0.13, S(lt=(16, 0, 0), lt_p=(0, 1.4, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.3, 1, -0.3, 1),
                  aim=(0.2, 1, -0.2), L=(-0.3, 1, -0.3, 1), feet=air(0.5, 0.5), air=True),
          snap=0.15, tier="Heavy", hit=True, mark="IFrameEnd",
          fx=[FX("slash", anchor="root", radius=12, arc=170, tilt=88, spin=-1, width=2.4, dur=0.35, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=4, size=3.2, count=34, dur=1.4, color="dark", motif="ink"),
              FX("shake", intensity=0.6, dur=0.3)]),
        K(0.22, S(lt=(-14, 0, 0), lt_p=(0, -1.1, 0), R=(0.7, -0.55, -0.2, 0.95), aim=(0.5, -0.6, -0.5),
                  L=(-0.7, -0.55, -0.2, 0.95), feet=wide(1.0, 0.2)), ease="in", mark="Land"),
        Tail("Chiburi: the ink flicked off both blades, then a held stance."),
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, -0.6, 0), R=(0.95, -0.25, 0.1, 1), aim=(0.8, -0.5, 0.2),
                  L=(-0.95, -0.25, 0.1, 1), feet=wide(0.95, 0.1)), snap=0.1, sfx=["musashi/chiburi"],
          fx=[FX("burst", anchor="hands", size=1.0, count=10, dur=0.5, color="dark", motif="ink")]),
        K(0.3, S(lt=(0, 0, 0), lt_p=(0, -0.4, 0), R=(0.4, -0.85, -0.1, 0.9), aim=(0.2, -0.6, -0.8),
                 L=(-0.4, -0.85, -0.1, 0.9), feet=stand(0.75)), ease="inout", hold=0.35),
    ], notes="Blades into the ground, the pine bursts up, the branches sweep a line (stage 1, 1.1 s); recast: "
             "String of Fish, four cuts down the line and a launch; tail: chiburi."),
    strike=strike("line", knock="pull", power=4, reach=26, width=10),
    motion=dash("VFX_Dash", "IFrameEnd", 26),
    hold_fx=[FX("cracks", anchor="front", dist=10, radius=14, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.1, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== F: The Oar at Ganryujima
# Committed under i-frames (bow, the boat, the carving, the rise, one blow at 4.3 s). The hold rows longer: its
# loop is the rowing (the boat is steered with the move stick). Tail: he stands up out of the blow and sheathes.
ROW_FWD = S(lt=(-26, 0, 0), lt_p=(0, -1.5, 0), ut=(-10, 0, 0), R=(0.3, -0.35, -1, 1), aim=(0.1, -0.8, -0.4),
            L=(-0.3, -0.35, -1, 1), feet=kneel("L"))
ROW_BACK = S(lt=(14, 0, 0), lt_p=(0, -1.6, 0), ut=(10, 0, 0), R=(0.45, -0.4, 0.1, 0.55), aim=(0.1, -0.8, 0.5),
             L=(-0.45, -0.4, 0.1, 0.55), feet=kneel("L"))
F = Move(
    tap=Clip([
        K(0.4, S(lt=(-8, 0, 0), lt_p=(0, -0.25, 0), head=(-18, 0, 0), R=(-0.45, -0.8, -0.15, 0.62),
                 aim=(0.3, -0.3, 1), L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.6)), ease="inout", hold=0.3,
          sfx=["musashi/bell"],
          fx=[FX("darken", intensity=0.5, dur=6.0),
              FX("field", anchor="feet", radius=60, dur=6.0, color="dark"),
              FX("ring", anchor="feet", radius=58, dur=1.2, width=2.0, color="second")]),
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -1.6, 0), head=(-6, 0, 0), R=(0.3, -0.7, -0.6, 0.8), aim=(0, 0.5, -1),
                  L=(-0.3, -0.7, -0.6, 0.8), feet=kneel("L")), ease="inout", mark=["Teleport", "IFrameStart"],
          fx=[FX("summon", anchor="feet", dist=0, count=1, size=10, dur=3.0, color="dark"),
              FX("trail", anchor="root", dur=2.0, width=3.0, afterimages=4, color="dark")]),
        K(0.3, ROW_FWD, ease="inout"),
        K(0.38, ROW_BACK, ease="inout", sfx=["musashi/oar_splash"],
          fx=[FX("ring", anchor="feet", radius=12, dur=0.8, width=1.4, color="dark")]),
        K(0.3, ROW_FWD, ease="inout"),
        K(0.38, ROW_BACK, ease="inout", label="gather", sfx=["musashi/oar_splash"],
          fx=[FX("ring", anchor="feet", radius=12, dur=0.8, width=1.4, color="dark")]),
        # carving the oar across his knee: three quick strokes of the wakizashi
        K(0.2, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(0.1, -0.3, -0.6, 0.6), feet=kneel("L")), hold=0.1, label="release"),
        K(0.1, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(-0.35, -0.5, -0.5, 0.75), feet=kneel("L")), snap=0.15,
          sfx=["musashi/clack"],
          fx=[FX("burst", anchor="hands", size=0.8, count=8, dur=0.4, color="accent", motif="spark")]),
        K(0.1, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(0.1, -0.3, -0.6, 0.6), feet=kneel("L"))),
        K(0.1, S(lt=(-14, 10, 0), lt_p=(0, -1.6, 0), ut=(-8, 12, 0), head=(18, 0, 0), R=(0.1, -0.5, -0.7, 0.7),
                 aim=(-1, 0, -0.1), L=(-0.4, -0.55, -0.45, 0.78), feet=kneel("L")), snap=0.15,
          sfx=["musashi/clack"],
          fx=[FX("burst", anchor="hands", size=0.8, count=8, dur=0.4, color="accent", motif="spark")]),
        # he rises at the target out of the ink, oar-sword lifted high in both hands
        K(0.45, S(lt=(16, 0, 0), lt_p=(0, 3.6, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.12, 1, 0.3, 0.95),
                  aim=(0, 0.45, 1), L=(-0.12, 1, 0.3, 0.92), feet=air(0.5, 1.0), air=True),
          ease="out", mark=["VFX_Rise", "IFrameEnd", "SuperArmorStart"], hold=0.55, tremble=1.6,
          fx=[FX("hero", shape="blade", species="oar", anchor="feet", dist=10, size=48, strike=0.7, dur=2.6,
                 color="main", color2="second"),
              FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.0, color="accent"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.2, color="dark"),
              FX("flash", intensity=0.35, dur=0.2, color="accent")]),
        # ONE overhead blow: all five rings at once
        K(0.16, S(lt=(-40, 0, 0), lt_p=(0, -1.7, 0), ut=(-18, 0, 0), head=(18, 0, 0), R=(0.06, -0.7, -0.75, 1),
                  aim=(0, -0.9, -0.45), L=(-0.06, -0.68, -0.72, 0.98), feet=squat(1.1)),
          ease="in", hitstop=0.32, hit=True, mark=["Impact", "VFX_Ultimate", "SuperArmorEnd@+0.3"],
          sfx=["musashi/bell", "musashi/brush"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=26, dur=0.9, width=4.0, count=5, color="main"),
              FX("pillar", anchor="front", dist=6, radius=8, height=140, dur=0.9, color="accent"),
              FX("cracks", anchor="front", dist=6, radius=26, dur=2.4, color="second"),
              FX("debris", anchor="front", dist=6, count=26, size=2.2, dur=1.8),
              FX("burst", anchor="front", dist=6, size=8.0, count=50, dur=1.0, color="core"),
              FX("zone", anchor="front", dist=6, radius=26, dur=2.2, dome=True, color="second"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -1.65, 0), ut=(-16, 0, 0), head=(16, 0, 0), R=(0.06, -0.72, -0.72, 1),
                 aim=(0, -0.9, -0.45), L=(-0.06, -0.7, -0.7, 0.98), feet=squat(1.1)), hold=0.5, tremble=0.8),
        Tail("He stands up out of the blow and sheathes both blades."),
        K(0.5, S(lt=(-4, 0, 0), lt_p=(0, -0.4, 0), head=(-10, 0, 0), R=(-0.45, -0.8, -0.15, 0.62), aim=(0.3, -0.3, 1),
                 L=(-0.25, -0.9, -0.1, 0.6), feet=stand(0.65)), ease="inout", hold=0.5,
          sfx=[SFX("musashi/tsuba_click", delay=0.45)],
          fx=[FX("burst", anchor="root", size=3.0, count=20, dur=1.6, color="second", motif="ink")]),
    ], notes="Bow, kneel into the phantom boat, row twice (the boat is steered), carve the oar, rise out of the ink, "
             "one overhead blow; tail: stand and sheathe."),
    charge=Clip([K(0, ROW_BACK, mark="VFX_ChargeLoop"), K(0.36, ROW_FWD, ease="inout"),
                 K(0.44, ROW_BACK, ease="inout", sfx=["musashi/oar_splash"])], loop=True,
                notes="Hold: rowing on, up to 3 s more, steering the boat (untargetable)."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=26, centre=6),
    motion=leap("VFX_Rise", "VFX_Ultimate", 30, 18),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="dark"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="dark")],
)

# =========================================================================================== Awakening: Reigando
AWAKEN = Clip([
    # seiza: he kneels, hands on his knees, head bowed (the cave)
    K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -1.95, 0), head=(-16, 0, 0), R=(0.3, -0.6, -0.55, 0.62), aim=(0.3, -0.3, 1),
             L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout", hold=0.7,
      fx=[FX("darken", intensity=0.4, dur=7.5), FX("aura", anchor="root", size=1.6, dur=1.6, color="dark")]),
    # three brush strokes in the air with two fingers: the Void Scroll
    K(0.3, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(0.35, 0.3, -0.85, 0.85), rw=(-30, 0, 0),
             aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout"),
    K(0.24, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(-0.25, -0.15, -0.9, 0.85), rw=(-30, 0, 0),
              aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA),
      sfx=["musashi/brush"],
      fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=4, size=14, strike=0.4, dur=5.0,
             color="dark", color2="main")]),
    K(0.24, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(0.35, 0.05, -0.85, 0.85), rw=(-30, 0, 0),
              aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA)),
    K(0.24, S(lt=(2, 0, 0), lt_p=(0, -1.9, 0), head=(-4, 0, 0), R=(0.0, -0.45, -0.9, 0.85), rw=(-30, 0, 0),
              aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), hold=0.3),
    # the five rings light behind him one by one: Earth, Water, Fire, Wind, Void (a breath per ring)
    K(0.3, S(lt=(6, 0, 0), lt_p=(0, -1.85, 0), head=(-2, 0, 0), R=(0.3, -0.6, -0.55, 0.62), aim=(0.3, -0.3, 1),
             L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout",
      sfx=[SFX("musashi/clack", delay=d) for d in (0.0, 0.3, 0.6, 0.9)] + [SFX("musashi/bell", delay=1.2)],
      fx=[FX("ring", anchor="head", radius=3, dur=5.5, width=0.4, air=True, color="second"),
          FX("ring", anchor="head", radius=4, dur=5.2, width=0.4, air=True, color="main", delay=0.3),
          FX("ring", anchor="head", radius=5, dur=4.9, width=0.4, air=True, color="accent", delay=0.6),
          FX("ring", anchor="head", radius=6, dur=4.6, width=0.4, air=True, color="core", delay=0.9),
          FX("ring", anchor="head", radius=7, dur=4.3, width=0.4, air=True, color="dark", delay=1.2)]),
    K(0.3, S(lt=(10, 0, 0), lt_p=(0, -1.8, 0), ut=(4, 0, 0), head=(4, 0, 0), R=(0.3, -0.6, -0.55, 0.62),
             aim=(0.3, -0.3, 1), L=(-0.3, -0.6, -0.55, 0.62), feet=kneel("R"), legs=SEIZA), ease="inout",
      hold=0.9, tremble=0.5),
    # he floats up out of seiza, robes turning to ink, arms opening
    K(0.9, S(lt=(4, 0, 0), lt_p=(0, 2.6, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.8, -0.3, -0.3, 0.9),
             aim=(0.6, -0.6, -0.4), L=(-0.8, -0.3, -0.3, 0.9), feet=air(0.45, 0.3), legs=CROSS_LEGGED, air=True),
      ease="inout", mark="VFX_Windup",
      fx=[FX("lift", anchor="feet", radius=30, count=30, dur=1.6, color="dark"),
          FX("rays", anchor="feet", radius=24, count=7, height=150, dur=2.2, color="accent")]),
    # the change: both blades drawn and crossed before his face
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(8, 0, 0), R=(-0.3, 0.8, -0.5, 0.82), aim=(-0.55, 0.8, 0.2),
             L=(0.3, 0.8, -0.5, 0.82), feet=air(0.5, 0.6), air=True), snap=0.15,
      mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=0.9, color="core"),
          FX("burst", anchor="root", size=3.2, count=27, dur=1.4, color="dark", motif="ink", delay=0.1),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="second"),
          FX("shake", intensity=1.1, dur=0.7)]),
    # ...ripped apart to his sides: the aura of the Void, held in the air
    K(0.16, S(lt=(6, 0, 0), lt_p=(0, 3.1, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(1, 0.15, -0.2, 1),
              aim=(1, 0.3, -0.1), L=(-1, 0.15, -0.2, 1), feet=air(0.6, 0.5), legs=STAR_AIR, air=True),
      snap=0.12, hold=1.0, tremble=1.2,
      fx=[FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="dark"),
          FX("field", anchor="feet", radius=44, dur=2.6, color="main")]),
    # he settles to the ground in the two-sword guard
    K(0.7, S(lt=(-8, 18, 0), lt_p=(0, -0.6, 0), ut=(0, -8, 0), R=(0.35, -0.15, -0.9, 0.75), aim=(-0.15, 0.4, -1),
             L=(-0.25, -0.2, -0.9, 0.7), feet=lunge("L", 1.1)), ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="dark")]),
], notes="Seiza; three brush strokes; five rings light one by one; he floats up in ink, draws both blades; lands.")


# =========================================================================================== v5 extras
# M1 hold: the quick-draw lunge from the sheath (12 studs).
M1_HOLD = Extra("M1Hold", Clip([
    K(0.16, S(lt=(-8, 30, 0), lt_p=(0, -0.6, 0), ut=(-4, 8, 0), head=(-8, -26, 0), R=(-0.5, -0.75, -0.2, 0.62),
              aim=(0.3, -0.2, 1), L=(-0.25, -0.85, -0.1, 0.6), feet=lunge("R", 1.0)), ease="inout", hold=0.1,
      tremble=1.0,
      sfx=["musashi/tsuba_click"]),
    K(0.08, S(lt=(-24, -34, 0), lt_p=(0, -0.85, 0), ut=(-8, -28, 0), head=(10, 20, 0), R=(0.95, -0.05, -0.35, 1),
              aim=(0.9, 0.0, -0.45), L=(-0.4, -0.75, 0.15, 0.7), feet=lunge("R", 1.75)), snap=0.2, hitstop=0.1,
      hit=True, mark="VFX_Dash", sfx=["musashi/draw"],
      fx=[FX("trail", anchor="root", dur=0.3, width=1.6, afterimages=4, color="main"),
          FX("slash", anchor="root", radius=12, arc=160, tilt=4, spin=1, width=1.8, dur=0.28, color="main",
             particles=True)]),
    K(0.22, S(lt=(-16, -40, 0), lt_p=(0, -0.7, 0), ut=(-4, -30, 0), head=(6, 24, 0), R=(0.85, 0.2, 0.1, 0.95),
              aim=(0.85, 0.25, 0.3), L=(-0.4, -0.75, 0.15, 0.7), feet=lunge("R", 1.6)), ease="inout", hold=0.15),
    K(0.22, S(lt=(-6, -14, 0), lt_p=(0, -0.45, 0), ut=(0, -10, 0), R=(0.5, -0.6, -0.35, 0.9), aim=(0.4, -0.5, -0.8),
              L=(-0.3, -0.8, 0.05, 0.75), feet=lunge("R", 1.2)), ease="inout"),
], notes="Hold M1: a quick-draw lunge from the sheath, one flat cut 12 studs ahead."), role="m1_hold",
    strike=strike("line", knock="back", power=6, reach=12, width=5), motion=dash("VFX_Dash", "HitEnd", 12))

# Passive Jujidome: the crossed-blades block (held) and the perfect-block catch.
CROSS = S(lt=(-6, 8, 0), lt_p=(0, -0.55, 0), ut=(-2, 4, 0), head=(-4, 0, 0), R=(-0.3, 0.5, -0.75, 0.8),
          aim=(-0.6, 0.75, -0.15), L=(0.3, 0.5, -0.75, 0.8), feet=lunge("L", 1.1))
CROSS_BLOCK = Extra("CrossBlock", Clip([
    K(0, CROSS),
    K(0.5, tweak(CROSS, lt_p=(0, -0.62, 0), ut=(-4, 4, 0)), ease="inout"),
    K(0.5, CROSS, ease="inout"),
], loop=True, notes="Passive: both swords crossed before him, the 180-degree cross-block (held loop)."),
    role="passive")
CROSS_CATCH = Extra("CrossCatch", Clip([
    K(0.06, tweak(CROSS, lt_p=(0, -0.45, 0), ut=(2, 4, 0)), hit=True, tier="Heavy", payoff=True,
      mark=["ParryStart"], sfx=["musashi/catch"],
      fx=[FX("burst", anchor="hands", size=1.6, count=18, dur=0.4, color="core", motif="spark"),
          FX("flash", intensity=0.25, dur=0.1, color="core")]),
    K(0.14, S(lt=(-10, -30, 0), lt_p=(0, -0.7, 0), ut=(-4, -22, 0), head=(0, 10, 0), R=(0.6, 0.35, -0.6, 0.85),
              aim=(0.8, 0.4, 0.2), L=(0.7, 0.2, -0.5, 0.8), feet=lunge("L", 1.3)), snap=0.15, mark="ParryEnd",
      sfx=["musashi/clack"],
      fx=[FX("slash", anchor="root", radius=7, arc=120, tilt=-20, spin=-1, width=1.0, dur=0.25, color="main")]),
    K(0.25, S(lt=(-6, 18, 0), lt_p=(0, -0.45, 0), ut=(0, -8, 0), R=(0.35, -0.15, -0.9, 0.75), aim=(-0.15, 0.4, -1),
              L=(-0.25, -0.2, -0.9, 0.7), feet=lunge("L", 1.0)), ease="inout", hold=0.15),
], notes="Passive: a perfect block catches the weapon in the cross and twists it aside; the dial steps for free."),
    role="passive", strike=strike("point", knock="none", power=0))

# Ripen: after 2.5 s without a move he slides the katana half into its sheath (upper body, over walking).
HALF_SHEATHED = S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(-2, 8, 0), head=(-10, -6, 0), R=(-0.42, -0.72, -0.25, 0.66),
                  aim=(0.45, -0.1, 1), L=(-0.25, -0.82, -0.12, 0.6), feet=stand(0.6))
RIPEN = Extra("Ripen", Clip([
    K(0.28, HALF_SHEATHED, ease="inout", sfx=["musashi/bell"],
      fx=[FX("hero", shape="emblem", species="sigil", anchor="feet", dist=0, size=10, strike=0.3, dur=2.0,
             color="main", color2="rim"),
          FX("ring", anchor="feet", radius=9, dur=0.9, width=0.7, color="main")]),
    K(0.3, tweak(HALF_SHEATHED, ut=(0, 10, 0)), ease="inout", hold=0.1),
], mask="upper", end_rest=False, notes="Ripen (upper body): the katana slides half into the sheath, the ring's "
                                         "glyph paints itself under him, one temple bell."), role="overlay")
RIPEN_IDLE = Extra("RipenIdle", Clip([
    K(0, tweak(HALF_SHEATHED, ut=(0, 10, 0))),
    K(0.7, tweak(HALF_SHEATHED, ut=(2, 12, 0), head=(-12, -8, 0)), ease="inout"),
    K(0.7, tweak(HALF_SHEATHED, ut=(0, 10, 0)), ease="inout"),
], loop=True, mask="upper", notes="Ripened (upper body loop): hand on the half-drawn hilt, waiting."), role="overlay")

KIT = Kit("Musashi", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[M1_HOLD, CROSS_BLOCK, CROSS_CATCH, RIPEN, RIPEN_IDLE],
          notes="Reference kit for the v5 format: stages, ring variants, extras, contact hitstop and sound cues.")
