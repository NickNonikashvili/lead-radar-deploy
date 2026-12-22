"""The Monkey King (Fable, the gold-banded Ruyi staff): One Staff, Every Size.

v5: the Ruyi staff's three sizes (Needle, Staff, Pillar) show on his body (GrowStaff, the bands flaring as it jolts
longer) and on the HUD; the needle's return, the swarm's cheering and the heaven-staff's slams become recasts, and his
cloud-somersault double jump gets its own clip.
  M1   five whirling strikes that grow (6 to 14 studs): a squatting one-handed poke, a kneeling spin-sweep at the
       ankles, a rising swat onto one leg, an overhead helicopter whirl from a hop, then he plants the staff and swings
       round it in a flying kick.
  Z    The Needle Behind His Ear: crouched, shading his eyes, he plucks the needle from behind his ear, flicks it and
       watches it fly on one leg (stage 1) | recast: Come Back!, it zips back into his hand and he twirls it overhead
       | tail: tucks it away with a grin.
  X    The Sea-Stilling Pillar: a hop, the staff driven down into the ground like a stake, pressed and twisted, then
       yanked up as the spike erupts 40 studs away (stage 1) | tail: a twirl, then he leans on the planted staff,
       ankles crossed.
  C    A Mouthful of Plucked Hairs: plucks hairs from his head, chews, spits them out ("Change!" as a text cue), the
       staff thrown up (stage 1) | recast: Pile On!, he hops and pumps the staff cheering the monkeys on | tail:
       squats scratching his head.
  V    A Hundred Thousand Heavenly Soldiers: coiled far round with the staff behind him, three spins that climb (low,
       standing, airborne), a slam to land (stage 1) | tail: he leans back laughing with a hand on his belly.
  F    The Great Sage Was Here: he scans the field under his hand, cloud-somersaults into the sky, sits on the cloud
       writing five strokes (stage 1) | recast: Grow!, the staff grows overhead, slams four pillars, back-flips down
       for the fifth | tail: the Great Sage on one leg, shading his eyes.
  Awaken  Victorious Fighting Buddha: curled inside the stone egg, it trembles, he bursts out arms flung wide, back-flips
       onto a cloud and meditates palms together, somersaults down and beckons: come on.
  Extras  CloudSomersault (the passive's double jump), GrowStaff (the signature's size step, upper body).
"""
from powers_v4_lib import *  # noqa: F401,F403

SHADE = (0.55, 0.65, -0.35, 0.62)              # left hand flat over the brow: the monkey looking far
EAR_R = (0.2, 0.85, 0.25, 0.42)                # right hand at the ear: the needle hides there
CLOUD_STAND = {"RightUpperLeg": (22, 0, 16), "RightLowerLeg": (-34, 0, 0), "LeftUpperLeg": (18, 0, -16),
               "LeftLowerLeg": (-30, 0, 0), "RightFoot": (10, 0, 0), "LeftFoot": (10, 0, 0)}   # standing on his cloud

# =========================================================================================== M1: the staff grows
M1 = [
    # 1. from a deep monkey squat, free hand on the ground, a one-handed poke that springs him forward (6 studs)
    Clip([
        K(0.12, S(lt=(-10, -15, 0), lt_p=(0, -0.62, 0), ut=(-4, -20, 0), head=(6, 10, 0), R=(0.55, -0.25, 0.35, 0.6),
                  aim=(0.1, 0.05, -1), one_hand=True, L=(-0.4, -0.85, -0.3, 0.95), feet=lunge("L", 1.0))),
        K(0.08, S(lt=(-26, 10, 0), lt_p=(0, -0.6, 0), ut=(-10, 12, 0), head=(16, 0, 0), R=(0.15, 0.05, -1, 1),
                  aim=(0, 0.1, -1), one_hand=True, L=(-0.45, -0.9, -0.1, 0.95), feet=lunge("L", 1.45)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=["the_monkey_king/staff_crack"],
          fx=[FX("burst", anchor="tip", size=1.0, count=10, dur=0.3, color="main", motif="spark"),
              FX("ring", anchor="front", dist=6, radius=2.5, dur=0.3, width=0.6, air=True, color="second")]),
        K(0.16, S(lt=(4, -10, 0), lt_p=(0, -0.25, 0), ut=(6, -8, 0), head=(0, 6, 6), R=(0.55, 0.45, 0.1, 0.55),
                  aim=(0.2, 0.45, 1), one_hand=True, L=(-0.3, 0.25, -0.6, 0.5), feet=lunge("L", 1.2)), hold=0.1),
    ], notes="From a deep squat with a hand on the ground, a one-handed springing poke, flipped onto the shoulder."),
    # 2. down on one knee, a full spinning sweep at ankle height (8 studs)
    Clip([
        K(0.11, S(lt=(-12, -25, 0), lt_p=(0, -0.8, 0), ut=(-6, -25, 0), head=(8, 20, 0), R=(0.7, -0.4, 0.3, 0.85),
                  aim=(0.7, -0.35, 0.6), feet=kneel("L"))),
        K(0.26, S(lt=(-16, 15, 0), lt_p=(0, -0.8, 0), ut=(-8, 15, 0), head=(10, 0, 0), R=(-0.3, -0.55, -0.8, 1),
                  aim=(-0.6, -0.35, -0.7), feet=kneel("L")), spin=360, hit=(-0.15, 0.03),
          mark="ComboWindow@+0.1", sfx=[SFX("the_monkey_king/staff_whirl", delay=-0.15)],
          fx=[FX("slash", anchor="root", radius=8, arc=360, tilt=3, spin=1, width=1.3, dur=0.28, color="main",
                 particles=True, delay=-0.2),
              FX("burst", anchor="feet", size=1.4, count=14, dur=0.4, color="second", motif="spark")]),
        K(0.13, S(lt=(-14, 12, 0), lt_p=(0, -0.8, 0), ut=(-6, 12, 0), head=(8, 0, 0), R=(-0.35, -0.6, -0.7, 0.95),
                  aim=(-0.7, -0.35, -0.6), feet=kneel("L")), hitstop=0.05, hold=0.08),
    ], notes="On one knee, a full spinning sweep at ankle height, 8 studs."),
    # 3. a rising swat from low left to high right that lifts him onto one leg (10 studs)
    Clip([
        K(0.12, S(lt=(-10, 30, 0), lt_p=(0, -0.7, 0), ut=(-6, 20, 0), R=(-0.4, -0.7, -0.3, 0.85),
                  aim=(-0.6, -0.7, -0.3), feet=lunge("R", 1.1))),
        K(0.09, S(lt=(8, -25, 0), lt_p=(0, 0.0, 0), ut=(10, -20, 0), head=(-6, 0, 0), R=(0.6, 0.85, -0.3, 1),
                  aim=(0.5, 0.85, -0.2), feet=one_leg("R"), legs=knee_lift("L", 95, -100)),
          snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.12", sfx=["the_monkey_king/staff_crack"],
          fx=[FX("slash", anchor="root", radius=10, arc=170, tilt=-62, spin=-1, width=1.3, dur=0.24, color="main",
                 particles=True),
              FX("burst", anchor="tip", size=1.2, count=12, dur=0.35, color="accent", motif="star")]),
        K(0.16, S(lt=(4, -20, 0), lt_p=(0, -0.05, 0), ut=(6, -16, 0), R=(0.55, 0.75, -0.35, 0.95),
                  aim=(0.4, 0.85, -0.3), feet=one_leg("R"), legs=knee_lift("L", 90, -100)), hold=0.1),
    ], notes="A rising swat onto one leg, 10 studs."),
    # 4. a hop and a full turn with the staff whirled flat over his head like a rotor (12 studs)
    Clip([
        K(0.1, S(lt=(-4, -20, 0), lt_p=(0, -0.55, 0), R=(0.3, 0.95, -0.1, 0.95), aim=(1, 0.05, 0.1),
                 feet=wide(0.9))),
        K(0.26, S(lt=(0, 10, 0), lt_p=(0, 1.1, 0), R=(0.2, 1, 0.0, 1), aim=(-1, 0.05, -0.1),
                  feet=air(0.5, 0.7), air=True), spin=-360, hit=(-0.18, 0.02), mark="ComboWindow@+0.1",
          sfx=[SFX("the_monkey_king/staff_whirl", delay=-0.18)],
          fx=[FX("slash", anchor="root", radius=12, arc=360, tilt=0, spin=-1, width=1.6, dur=0.3, color="main",
                 particles=True, delay=-0.22),
              FX("burst", anchor="root", size=1.4, count=12, dur=0.4, color="second", motif="spark")]),
        K(0.14, S(lt=(-12, 10, 0), lt_p=(0, -0.6, 0), R=(0.3, 0.85, -0.3, 0.95), aim=(-1, 0.1, -0.2),
                  feet=wide(1.0)), ease="in", hitstop=0.05, hold=0.08),
    ], notes="Hop and whirl the staff flat overhead through a full turn, 12 studs."),
    # 5. the staff planted ahead; he swings round it, legs out, in a flying kick (14 studs, 0.4 s stagger)
    Clip([
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.3, 0), ut=(-6, 0, 0), R=(0.1, 0.4, -0.85, 0.95),
                  aim=(0, -0.9, -0.35), feet=lunge("L", 1.3)),
          fx=[FX("ring", anchor="front", dist=3, radius=4, dur=0.3, width=0.8, color="second")]),
        K(0.3, S(lt=(-6, 0, 24), lt_p=(0, 1.8, 0), ut=(0, 0, 10), R=(0.05, 0.2, -0.9, 0.8), aim=(0, -0.9, -0.35),
                 legs=SPLIT_AIR, feet=air(0.6, 0.2), air=True), spin=360, hit=(-0.16, 0.04),
          sfx=[SFX("the_monkey_king/staff_whirl", delay=-0.16)],
          fx=[FX("slash", anchor="root", radius=14, arc=360, tilt=-14, spin=1, width=2.0, dur=0.32, color="main",
                 particles=True, delay=-0.25),
              FX("trail", anchor="root", dur=0.35, width=2.0, afterimages=4, color="accent", delay=-0.25)]),
        K(0.14, S(lt=(-18, 0, 0), lt_p=(0, -0.7, 0), ut=(-8, 0, 0), R=(0.2, -0.2, -0.8, 0.85),
                  aim=(0.1, -0.5, -0.85), feet=wide(1.05)), ease="in", hitstop=0.12, mark="Land", sfx=["the_monkey_king/staff_crack"],
          fx=[FX("burst", anchor="front", dist=6, size=2.2, count=22, dur=0.5, color="accent", motif="star"),
              FX("ring", anchor="feet", radius=10, dur=0.4, width=1.4, color="second"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.16, S(lt=(-8, 0, 0), lt_p=(0, -0.55, 0), R=(0.25, -0.3, -0.7, 0.85), aim=(0.1, -0.6, -0.8),
                  feet=wide(1.0)), hold=0.08),
    ], notes="Plant the staff, swing round it airborne in a splits kick, land; 0.4 s stagger."),
]

# =========================================================================================== Z: The Needle Behind His Ear
# Stage 1: crouched shading his eyes, he plucks the needle from behind his ear and flicks it (a 90-stud golden
# streak, pierces 3), then watches it fly on one leg. Recast: Come Back!, the needle reverses and zips back through
# them into his hand, a twirl overhead. Tail: tucked behind the ear with a grin.
Z = Move(
    tap=Clip([
        K(0.08, S(lt=(-4, 5, 0), lt_p=(0, -0.4, 0), R=(0.35, 0.2, -0.5, 0.6), aim=(0, 1, -0.1), one_hand=True,
                  L=(-0.3, -0.6, -0.3, 0.7), feet=stand(0.8))),
        # crouched like a monkey on a rock, shading his eyes, the right hand at his ear: the needle glints there
        K(0.16, S(lt=(-8, 10, 0), lt_p=(0, -0.75, 0), ut=(-6, 8, 0), head=(4, -10, 0), R=EAR_R, aim=(0, 1, 0.15),
                  one_hand=True, L=SHADE, feet=squat(0.9)), ease="inout", label="gather", hold=0.12, tremble=1.0,
          sfx=["the_monkey_king/needle_glint"],
          fx=[FX("charge", anchor="hand_r", size=1.4, dur=0.4, color="main"),
              FX("burst", anchor="hand_r", size=0.6, count=6, dur=0.3, color="accent", motif="star")]),
        # cocked back
        K(0.1, S(lt=(4, -35, 0), lt_p=(0, -0.4, 0), ut=(6, -25, 0), R=(0.7, 0.35, 0.5, 0.85), aim=(0.3, 0.3, 0.9),
                 one_hand=True, L=(-0.6, 0.1, -0.6, 0.8), feet=lunge("L", 1.2))),
        # the flick: a needle-thin golden streak, 90 studs
        K(0.06, S(lt=(-16, 30, 0), lt_p=(0, -0.55, 0), ut=(-8, 25, 0), head=(8, 0, 0), R=(-0.1, 0.05, -1, 1),
                  aim=(-0.05, 0.05, -1), one_hand=True, L=(-0.7, -0.2, 0.4, 0.8), feet=lunge("L", 1.6)),
          snap=0.25, hitstop=0.1, hit=True, mark="Release", label="release", sfx=["the_monkey_king/needle_ping"],
          fx=[FX("projectile", anchor="tip", size=2.8, range=90, speed=225, color="main"),
              FX("burst", anchor="tip", size=1.2, count=14, dur=0.4, color="accent", motif="star"),
              FX("flash", intensity=0.15, dur=0.1, color="main")]),
        # the back leg folds up behind him as he rises out of the lunge...
        K(0.07, S(lt=(-10, 22, 0), lt_p=(0, -0.25, 0), ut=(-4, 18, 0), head=(4, -4, 0), R=(0.0, 0.08, -1, 0.97),
                  aim=(0, 0.08, -1), one_hand=True, L=(-0.15, 0.2, -0.1, 0.7),
                  feet={"L": (-0.55, 0.0, 0), "R": (0.6, 0.55, 0.55, 15)}), ease="inout"),
        # ...onto one leg, shading his eyes, watching it fly
        K(0.12, S(lt=(-4, 15, 0), lt_p=(0, -0.1, 0), ut=(0, 10, 0), head=(0, -10, 0), R=(0.1, 0.1, -1, 0.95),
                  aim=(0, 0.1, -1), one_hand=True, L=SHADE, feet=one_leg("L"), legs=knee_lift("R", 80, -90)),
          hold=0.11),
        Cut("Come Back!", window=0.8,
            strike=strike("line", knock="pull", power=10, reach=90, width=4),
            notes="The needle reverses wherever it is and zips back through everyone between, dragging the first "
                  "enemy it pierced 10 studs toward him; he catches it and twirls it overhead."),
        # the free hand thrown out, palm open: come back!
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-2, 0, 0), R=(0.35, 0.3, -0.6, 0.7),
                 aim=(0, 1, -0.1), one_hand=True, L=(-0.25, 0.15, -1, 1), lw=(-70, 0, 0), feet=wide(0.9)),
          ease="out", sfx=["the_monkey_king/needle_return"]),
        # it zips back through them into his hand
        K(0.08, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), R=(0.3, 0.5, -0.7, 0.8), aim=(0, 1, 0),
                  one_hand=True, L=(-0.5, -0.3, -0.3, 0.6), feet=wide(0.9)), snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("burst", anchor="hand_r", size=1.4, count=16, dur=0.4, color="main", motif="star"),
              FX("ring", anchor="hand_r", radius=4, dur=0.35, width=0.6, air=True, color="accent"),
              FX("trail", anchor="hand_r", dur=0.3, width=1.0, afterimages=3, color="main", delay=-0.1)]),
        # a hop and a twirl overhead
        K(0.3, S(lt=(0, 0, 0), lt_p=(0, 0.6, 0), R=(0.2, 1, -0.1, 0.95), aim=(1, 0.05, 0), one_hand=True,
                 L=(-0.6, 0.5, 0, 0.7), feet=air(0.4, 0.5), air=True), spin=-360,
          fx=[FX("slash", anchor="root", radius=7, arc=360, tilt=0, spin=-1, width=1.0, dur=0.3, color="second",
                 delay=-0.25)]),
        K(0.12, S(lt=(0, -5, 0), lt_p=(0, -0.2, 0), R=(0.35, 0.35, -0.5, 0.65), aim=(0, 1, -0.1), one_hand=True,
                  L=(-0.5, 0.0, -0.3, 0.6), feet=stand(0.75)), ease="in", mark="Land"),
        Tail("He tucks the needle back behind his ear, a hand on his hip, and grins."),
        K(0.18, S(lt=(4, -10, 0), lt_p=(0, -0.35, 0), ut=(6, -8, 0), head=(0, 8, 8), R=EAR_R, aim=(0, 1, 0.15),
                  one_hand=True, L=(-0.45, -0.35, 0.2, 0.5), feet=stand(0.7)), ease="inout", hold=0.45,
          fx=[FX("burst", anchor="hand_r", size=0.8, count=8, dur=0.6, color="accent", motif="star")]),
    ], notes="Crouched shading his eyes, needle from behind the ear, flick, watch on one leg | Come Back!: catch, "
             "twirl | tail: tucked behind the ear."),
    strike=strike("line", knock="none", power=6, reach=90, width=4),
    # Pillar hold: the needle grows in flight and topples as a 40-stud iron pillar along his aim (0.7 s shadow)
    release_strike=strike("line", knock="down", power=8, reach=40, width=6, telegraph=0.7),
    hold_fx=[FX("charge", anchor="hand_r", size=1.8, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.1, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== X: The Sea-Stilling Pillar
# Stage 1: a hop, the staff driven down like a stake, pressed and twisted while a gold ripple marks the spot 40 studs
# out, then yanked up onto his toes: the spike shoots up under the target and launches it 15 studs.
# Tail: a twirl overhead, then he leans on the planted staff with his ankles crossed.
X = Move(
    tap=Clip([
        # a hop, the staff raised point-down like a stake
        K(0.14, S(lt=(10, 0, 0), lt_p=(0, 1.6, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(0.15, 0.9, -0.3, 0.9),
                  aim=(0, -1, -0.1), feet=air(0.4, 0.8), air=True), ease="out",
          fx=[FX("burst", anchor="feet", size=2.0, count=16, dur=0.5, color="main", motif="drop")]),
        # driven down into the ground
        K(0.12, S(lt=(-22, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.08, -0.2, -0.6, 0.7),
                  aim=(0, -1, -0.15), feet=squat(1.0)), ease="in", hitstop=0.08, mark="Impact",
          sfx=["the_monkey_king/stake"],
          fx=[FX("ring", anchor="feet", radius=8, dur=0.5, width=1.4, color="second"),
              FX("cracks", anchor="front", dist=20, radius=20, dur=1.4, color="main"),
              FX("burst", anchor="feet", size=2.0, count=18, dur=0.6, color="main", motif="drop")]),
        # pressed and twisted: a gold ripple marks the spot 40 studs out
        K(0.12, S(lt=(-26, 15, 0), lt_p=(0, -0.8, 0), ut=(-12, 10, 0), head=(18, -10, 0), R=(0.1, -0.35, -0.55, 0.65),
                  aim=(0.05, -1, -0.1), feet=squat(1.0)), label="gather", hold=0.3, tremble=2.2,
          sfx=["the_monkey_king/sea_rumble"],
          fx=[FX("charge", anchor="tip", size=3.0, dur=0.45, color="second"),
              FX("ring", anchor="front", dist=40, radius=5, dur=0.5, width=1.0, color="second"),
              FX("shake", intensity=0.3, dur=0.4)]),
        # yanked up onto his toes: the spike shoots up under the target
        K(0.08, S(lt=(10, 0, 0), lt_p=(0, 0.2, 0), ut=(12, 0, 0), head=(-6, 0, 0), R=(0.1, 0.6, -0.5, 0.8),
                  aim=(0, 1, -0.05), feet=tiptoe(0.7)), snap=0.2, tier="Heavy", hit=True, label="release",
          sfx=["the_monkey_king/sea_spray"],
          fx=[FX("hero", shape="tower", species="pillar", anchor="feet", dist=40, size=30, strike=0.1, dur=2.2,
                 color="second", color2="main"),
              FX("pillar", anchor="front", dist=40, radius=5, height=70, dur=0.8, color="main"),
              FX("burst", anchor="front", dist=40, size=4.0, count=36, dur=1.0, color="main", motif="drop"),
              FX("ring", anchor="front", dist=40, radius=10, dur=0.7, width=2.0, color="main"),
              FX("shake", intensity=0.5, dur=0.3)]),
        Tail("A celebratory twirl overhead, then he leans on the planted staff, ankles crossed, while the spike "
             "sinks back into the ground."),
        K(0.3, S(lt=(0, 0, 0), lt_p=(0, 0.5, 0), R=(0.15, 1, -0.1, 0.95), aim=(1, 0, 0.1), one_hand=True,
                 L=(-0.7, 0.3, 0, 0.8), feet=air(0.4, 0.5), air=True), spin=360,
          fx=[FX("slash", anchor="root", radius=6, arc=360, tilt=0, spin=1, width=1.0, dur=0.3, color="second",
                 delay=-0.25)]),
        # he plants the staff and leans on it, both hands stacked on top, one foot crossed over the other
        K(0.25, S(lt=(-6, 12, 4), lt_p=(0, -0.3, 0), ut=(-4, 8, 0), head=(0, 0, 10), R=(0.15, 0.1, -0.65, 0.62),
                  aim=(0.05, -1, -0.15), one_hand=True, L=(0.35, 0.15, -0.6, 0.62),
                  feet={"R": (0.3, 0.0, 0.0), "L": (0.15, -0.35, 0.04, 25)}), ease="in", mark="Land", hold=0.3,
          fx=[FX("burst", anchor="root", size=2.0, count=14, dur=1.2, color="main", motif="drop")]),
        K(0.25, S(lt=(-8, 16, 6), lt_p=(0, -0.32, 0), ut=(-4, 12, 0), head=(4, -8, 12), R=(0.15, 0.1, -0.65, 0.62),
                  aim=(0.05, -1, -0.15), one_hand=True, L=(0.35, 0.15, -0.6, 0.62),
                  feet={"R": (0.3, 0.0, 0.0), "L": (0.15, -0.35, 0.04, 25)}), ease="inout", hold=0.25),
    ], notes="Hop, staff driven down like a stake, pressed and twisted, yanked up as the spike erupts | tail: a "
             "twirl, then he leans on it."),
    strike=strike("circle", knock="up", power=15, radius=6, centre=40),
    # Pillar hold: a 20-stud-wide pillar in a ring of sea-spray, launch 25, smashes constructs
    release_strike=strike("circle", knock="up", power=25, radius=10, centre=40, smash_constructs=True),
    hold_fx=[FX("ring", anchor="front", dist=40, radius=5, dur=0.4, width=0.8, loop=True, color="second"),
             FX("charge", anchor="tip", size=2.4, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: A Mouthful of Plucked Hairs
# Stage 1: plucks hairs from his crown, chews, spits them out ("Change!" as a text cue): 30 thumb-sized monkeys pile
# onto the nearest enemy. Recast: Pile On!, he hops and pumps the staff twice, cheering, and they pile on harder.
# Tail: squats on his heels scratching his head.
C = Move(
    tap=Clip([
        # the free hand reaches up to the crown of his head
        K(0.14, S(lt=(4, 0, 6), lt_p=(0, -0.3, 0), ut=(6, 0, 4), head=(-6, 0, -8), R=(0.35, -0.9, 0.05, 0.95),
                  aim=(0, -1, 0.05), one_hand=True, L=(0.15, 0.85, 0.25, 0.6), feet=stand(0.7))),
        # plucked!
        K(0.07, S(lt=(4, 0, 2), lt_p=(0, -0.25, 0), ut=(8, 0, 0), head=(-2, 0, -4), R=(0.35, -0.9, 0.05, 0.95),
                  aim=(0, -1, 0.05), one_hand=True, L=(-0.35, 1, 0.1, 0.95), feet=stand(0.7)), snap=0.2,
          sfx=["the_monkey_king/pluck"],
          fx=[FX("burst", anchor="hand_l", size=1.0, count=14, dur=0.5, color="main", motif="spark")]),
        # into the mouth, and chew
        K(0.12, S(lt=(-6, 0, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), head=(-4, 0, 0), R=(0.35, -0.9, 0.05, 0.95),
                  aim=(0, -1, 0.05), one_hand=True, L=(0.65, 0.6, -0.5, 0.55), feet=stand(0.75))),
        K(0.1, S(lt=(-8, 0, 0), lt_p=(0, -0.5, 0), ut=(-2, 0, 0), head=(8, 0, 0), R=(0.35, -0.9, 0.05, 0.95),
                 aim=(0, -1, 0.05), one_hand=True, L=(0.6, 0.55, -0.5, 0.52), feet=stand(0.75)),
          label="gather", hold=0.16, tremble=1.6,
          fx=[FX("charge", anchor="head", size=2.0, dur=0.3, color="main")]),
        # "Change!": he spits the cloud out, the free hand flung open, the staff thrown up
        K(0.08, S(lt=(-22, 0, 0), lt_p=(0, -0.55, 0), ut=(-12, 0, 0), head=(18, 0, 0), R=(0.3, 1, 0, 0.95),
                  aim=(0.1, 1, 0.2), one_hand=True, L=(-0.1, 0.1, -1, 1), lw=(-60, 0, 0), feet=lunge("L", 1.5)),
          snap=0.22, hitstop=0.12, hit=(0.0, 0.1), mark="Release", label="release",
          sfx=["the_monkey_king/change_puff", SFX("the_monkey_king/monkey_chatter", delay=0.15)],
          fx=[FX("cone", anchor="head", length=14, angle=50, dur=0.5, color="second"),
              FX("summon", anchor="front", dist=15, count=5, size=1.5, dur=2.2, color="main"),
              FX("burst", anchor="front", dist=8, size=3.0, count=40, dur=0.9, color="main", motif="spark"),
              FX("shake", intensity=0.3, dur=0.2)]),
        K(0.12, S(lt=(-16, 0, 0), lt_p=(0, -0.52, 0), ut=(-8, 0, 0), head=(12, 0, 0), R=(0.3, 0.95, 0.05, 0.95),
                  aim=(0.1, 1, 0.15), one_hand=True, L=(-0.2, 0.0, -0.85, 0.9), feet=lunge("L", 1.5)), ease="inout",
          hold=0.06),
        Cut("Pile On!", window=0.8,
            notes="He hops and pumps the staff twice, cheering the swarm on: two more jab bursts, the slow deepens to "
                  "60% and the target is pinned (no jumping or dashing) for the rest of the 2 s; a target X launched "
                  "is dragged out of the air (knockdown, Payoff)."),
        # he hops and pumps the staff, cheering them on as they pile on and jab
        K(0.14, S(lt=(6, 20, 0), lt_p=(0, 0.7, 0), ut=(6, 10, 0), R=(0.2, 1, -0.2, 1), aim=(0, 1, -0.1),
                  one_hand=True, L=(-0.5, 0.6, -0.2, 0.8), feet=air(0.5, 0.6), air=True), hit=True, hitstop=0.05,
          sfx=["the_monkey_king/pile_on"],
          fx=[FX("burst", anchor="front", dist=30, size=2.0, count=16, dur=0.5, color="accent", motif="spark")]),
        K(0.14, S(lt=(-8, 10, 0), lt_p=(0, -0.6, 0), ut=(-4, 6, 0), R=(0.4, 0.2, -0.5, 0.7), aim=(0, 1, -0.1),
                  one_hand=True, L=(-0.5, -0.1, -0.4, 0.6), feet=wide(1.0)), ease="in"),
        K(0.14, S(lt=(6, -20, 0), lt_p=(0, 0.7, 0), ut=(6, -10, 0), R=(0.3, 1, -0.2, 1), aim=(0.1, 1, -0.1),
                  one_hand=True, L=(-0.4, 0.7, -0.2, 0.8), feet=air(0.5, 0.6), air=True), hit=True, tier="Heavy",
          payoff=True, sfx=["the_monkey_king/pile_on"],
          fx=[FX("burst", anchor="front", dist=30, size=2.6, count=24, dur=0.6, color="accent", motif="spark"),
              FX("ring", anchor="front", dist=30, radius=5, dur=0.5, width=1.0, color="main")]),
        Tail("He squats on his heels scratching his head while the little monkeys chatter and jab."),
        K(0.25, S(lt=(-8, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), head=(0, 0, 12), R=(0.45, -0.5, -0.4, 0.75),
                  aim=(0.1, 1, 0.2), one_hand=True, L=(0.25, 0.95, 0.2, 0.6), feet=squat(0.9)), ease="in",
          mark="Land", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.0, count=12, dur=1.2, color="second", motif="smoke")]),
    ], notes="Plucks hairs from his crown, chews, spits them out ('Change!') | Pile On!: hops cheering, pumps the "
             "staff twice | tail: squats scratching his head."),
    strike=strike("circle", knock="none", power=4, radius=8, centre=20),
    # Pillar hold: a hundred monkeys whirl round him in a 20-stud cloud for 3 s that blocks shots from outside
    release_strike=strike("circle", knock="none", power=4, radius=20, centre=0, duration=3, block_projectiles=True),
    hold_fx=[FX("cyclone", anchor="root", radius=10, height=10, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="head", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== V: A Hundred Thousand Heavenly Soldiers
# Stage 1: coiled far round with the staff behind him, three spins that climb (low, standing, airborne) inside a
# 0.8 s deflect, a slam to land. Tail: he leans back laughing with a hand on his belly.
V = Move(
    tap=Clip([
        # coiled far round to the right, the staff pointing back; a golden arc shows on the ground
        K(0.18, S(lt=(-10, -55, 0), lt_p=(0, -0.75, 0), ut=(-6, -30, 0), R=(0.6, 0.1, 0.75, 0.9), aim=(0.4, 0.05, 1),
                  feet=lunge("L", 1.4)), ease="inout", label="gather", hold=0.1, tremble=2.0,
          sfx=["the_monkey_king/whirl"],
          fx=[FX("charge", anchor="tip", size=2.4, dur=0.3, color="main"),
              FX("slash", anchor="root", radius=30, arc=180, tilt=0, spin=1, width=0.6, dur=0.4, color="second")]),
        # spin one, low: the staff flat out, sweeping knees
        K(0.24, S(lt=(-14, 10, 0), lt_p=(0, -0.8, 0), ut=(-6, 6, 0), R=(0.95, -0.05, -0.3, 1), aim=(1, -0.05, -0.15),
                  one_hand=True, L=(-0.8, 0.1, -0.2, 0.8), feet=wide(1.1)), spin=360, hit=(-0.18, 0.0),
          hitstop=0.05, label="release", mark="ParryStart@-0.22",
          fx=[FX("slash", anchor="root", radius=30, arc=360, tilt=2, spin=1, width=3.0, dur=0.32, color="main",
                 particles=True, delay=-0.22),
              FX("ring", anchor="feet", radius=30, dur=0.5, width=1.4, color="second")]),
        # spin two, standing, tilted
        K(0.24, S(lt=(-4, 0, 6), lt_p=(0, -0.3, 0), R=(0.95, 0.25, -0.2, 1), aim=(1, 0.2, -0.1), one_hand=True,
                  L=(-0.85, 0.3, 0, 0.85), feet=wide(0.9)), spin=360, hit=(-0.18, 0.0), hitstop=0.05,
          fx=[FX("slash", anchor="root", radius=28, arc=360, tilt=14, spin=1, width=2.6, dur=0.32, color="second",
                 delay=-0.22),
              FX("cyclone", anchor="root", radius=12, height=12, dur=0.6, color="main", delay=-0.22)]),
        # spin three, airborne: it sweeps anyone already in the air (Payoff)
        K(0.26, S(lt=(4, 0, -8), lt_p=(0, 2.2, 0), R=(0.9, 0.4, -0.1, 1), aim=(1, 0.4, 0), one_hand=True,
                  L=(-0.8, 0.5, 0.1, 0.85), feet=air(0.6, 0.8), air=True), spin=360, hit=(-0.2, 0.0),
          hitstop=0.1, payoff=True, mark="ParryEnd@+0.06",
          fx=[FX("slash", anchor="root", radius=30, arc=360, tilt=25, spin=1, width=3.0, dur=0.32, color="main",
                 particles=True, delay=-0.24),
              FX("burst", anchor="root", size=2.6, count=24, dur=0.6, color="accent", motif="star")]),
        # land with a slam
        K(0.14, S(lt=(-20, 0, 0), lt_p=(0, -0.7, 0), ut=(-10, 0, 0), R=(0.3, -0.4, -0.7, 0.9), aim=(0, -0.6, -0.8),
                  feet=lunge("R", 1.3)), ease="in", hitstop=0.08, mark="Land", sfx=["the_monkey_king/staff_crack"],
          fx=[FX("ring", anchor="feet", radius=14, dur=0.5, width=2.0, color="second"),
              FX("burst", anchor="front", dist=4, size=2.0, count=18, dur=0.5, color="main", motif="star")]),
        Tail("He leans back with a booming laugh, staff planted, a hand on his belly."),
        K(0.25, S(lt=(14, 0, 0), lt_p=(0, -0.35, 0), ut=(18, 0, 0), head=(16, 0, 0), R=(0.4, -0.85, -0.05, 0.95),
                  aim=(0, -1, 0), one_hand=True, L=(0.35, -0.25, -0.5, 0.5), feet=wide(0.85)), hold=0.55,
          tremble=2.5,
          fx=[FX("ring", anchor="head", radius=5, dur=0.6, width=0.6, air=True, color="main"),
              FX("burst", anchor="head", size=1.6, count=14, dur=0.9, color="second", motif="smoke"),
              FX("shake", intensity=0.25, dur=0.5)]),
    ], notes="Coiled with the staff behind, three climbing spins (low, standing, airborne), a slam | tail: a belly "
             "laugh."),
    strike=strike("circle", knock="back", power=15, radius=30),
    # Pillar hold: the staff grows to 70 studs and sweeps a 180-degree arc: knockdown, knockback 30, flattens constructs
    release_strike=strike("cone", knock="back", power=30, reach=70, angle=180, knockdown=1.0, smash_constructs=True),
    hold_fx=[FX("slash", anchor="root", radius=30, arc=180, tilt=0, spin=1, width=0.6, dur=0.4, loop=True,
                color="second"),
             FX("charge", anchor="tip", size=2.6, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== F: The Great Sage Was Here
# Stage 1: he scans the field under his hand, cloud-somersaults into the sky (untargetable) and writes five strokes
# sitting on his cloud: each stroke marks a pillar. Recast (or when the window runs out): Grow!, the staff grows to the
# height of heaven and slams the four pillars 0.4 s apart, then he back-flips down onto the fifth.
# Tail: the Great Sage on one leg, shading his eyes, peach petals falling.
_WRITE = dict(lt_p=(0, 3.6, 0), head=(6, 0, 0), one_hand=True, L=(-0.4, -0.3, -0.4, 0.5), legs=CROSS_LEGGED,
              air=True)
_GROWN = S(lt=(8, 0, 0), lt_p=(0, 3.8, 0), ut=(10, 0, 0), R=(0.15, 1, 0.2, 0.95), aim=(0, 0.95, 0.3),
           legs=CLOUD_STAND, air=True)


def _slam(yaw, dist):
    """One heaven-staff slam onto a pillar `dist` studs out, turned by `yaw`, then the staff back up (0.4 s)."""
    return [
        K(0.1, S(lt=(-37, yaw, 0), lt_p=(0, 3.5, 0), ut=(-16, yaw * 0.6, 0),
                 head=(18, 0, 0), R=(0.05, -0.4, -0.9, 1), aim=(0, -0.8, -0.6), legs=CLOUD_STAND, air=True),
          ease="in", hitstop=0.1, hit=True, sfx=["the_monkey_king/heaven_slam"],
          fx=[FX("pillar", anchor="front", dist=dist, radius=6, height=150, dur=0.6, color="second", sky=True),
              FX("ring", anchor="front", dist=dist, radius=25, dur=0.6, width=2.0, color="main"),
              FX("burst", anchor="front", dist=dist, size=3.0, count=18, dur=0.8, color="accent", motif="petal")]),
        K(0.22, tweak(_GROWN, lt=(8, -yaw * 0.3, 0), ut=(10, -yaw * 0.2, 0)), ease="out", hold=0.08),
    ]


F = Move(
    tap=Clip([
        # squatting low, shading his eyes, he scans left then right for the five pillars
        K(0.28, S(lt=(-10, 25, 0), lt_p=(0, -0.8, 0), ut=(-4, 10, 0), head=(4, 10, 0), R=(0.45, -0.3, -0.2, 0.6),
                  aim=(0.1, 1, 0.1), one_hand=True, L=SHADE, feet=squat(0.9)), ease="inout", hold=0.1,
          sfx=["the_monkey_king/size_pillar"],
          fx=[FX("darken", intensity=0.5, dur=6.5),
              FX("field", anchor="feet", radius=80, dur=6.0, color="main")]),
        K(0.28, S(lt=(-10, -25, 0), lt_p=(0, -0.8, 0), ut=(-4, -10, 0), head=(4, -10, 0), R=(0.45, -0.3, -0.2, 0.6),
                  aim=(0.1, 1, 0.1), one_hand=True, L=SHADE, feet=squat(0.9)), ease="inout", hold=0.05),
        # coiled to spring
        K(0.16, S(lt=(-24, 0, 0), lt_p=(0, -0.8, 0), ut=(-10, 0, 0), head=(16, 0, 0), R=(0.5, -0.5, 0.5, 0.85),
                  aim=(0.2, 0.3, 1), L=(-0.5, -0.5, 0.5, 0.85), one_hand=True, feet=squat(1.0)),
          label="gather", hold=0.12, tremble=2.0, fx=[FX("charge", anchor="feet", size=3.0, dur=0.3, color="second")]),
        # the cloud somersault: up, and over forward
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, 2.6, 0), R=(0.3, 0.9, 0.1, 0.9), aim=(0.1, 1, 0.2), one_hand=True,
                  L=(-0.3, 0.9, 0.1, 0.9), feet=air(0.4, 0.4), air=True), label="release",
          hit=(-0.06, 0.04), hitstop=0.04, mark=["VFX_Cloud", "IFrameStart"], sfx=["the_monkey_king/cloud_puff"],
          fx=[FX("burst", anchor="feet", size=4.0, count=40, dur=1.0, color="second", motif="smoke"),
              FX("ring", anchor="feet", radius=12, dur=0.5, width=1.6, color="second"),
              FX("trail", anchor="root", dur=0.8, width=4.0, afterimages=6, color="second")]),
        K(0.3, S(lt=(-6, 0, 0), lt_p=(0, 3.8, 0), R=(0.3, 0.2, -0.6, 0.6), aim=(0, 1, 0.2), one_hand=True,
                 L=(-0.3, 0.2, -0.6, 0.6), feet=air(0.4, 0.9), air=True), flip=-360),
        # sitting cross-legged on his cloud, he writes five strokes with the staff as a brush: each one a pillar
        K(0.18, S(lt=(-6, 0, 0), R=(0.6, 0.3, -0.7, 0.9), aim=(0.3, 0.2, -1), **_WRITE), ease="inout",
          mark="VFX_Write", sfx=["the_monkey_king/calligraphy"],
          fx=[FX("burst", anchor="feet", size=3.0, count=24, dur=2.4, color="second", motif="smoke")]),
        K(0.14, S(lt=(-8, 15, 0), R=(-0.3, -0.2, -0.9, 0.95), aim=(-0.2, -0.3, -1), **_WRITE), ease="linear",
          fx=[FX("burst", anchor="front", dist=30, size=2.4, count=14, dur=2.4, color="main", motif="ink")]),
        K(0.14, S(lt=(-8, -10, 0), R=(0.45, -0.1, -0.85, 0.95), aim=(0.3, -0.2, -1), **_WRITE), ease="linear",
          fx=[FX("burst", anchor="front", dist=45, size=2.4, count=14, dur=2.4, color="main", motif="ink")]),
        K(0.14, S(lt=(-8, 20, 0), R=(-0.2, 0.4, -0.85, 0.95), aim=(-0.2, 0.3, -1), **_WRITE), ease="linear",
          fx=[FX("burst", anchor="front", dist=60, size=2.4, count=14, dur=2.4, color="main", motif="ink")]),
        K(0.14, S(lt=(-10, -20, 0), R=(0.25, -0.4, -0.9, 0.95), aim=(0.2, -0.4, -1), **_WRITE), ease="linear",
          fx=[FX("burst", anchor="front", dist=75, size=2.4, count=14, dur=2.4, color="main", motif="ink")]),
        K(0.14, S(lt=(-10, 0, 0), R=(0.1, 0.05, -1, 1), aim=(0, 0, -1), **_WRITE), ease="linear", hold=0.15,
          fx=[FX("burst", anchor="front", dist=8, size=3.0, count=20, dur=2.4, color="accent", motif="ink")]),
        Cut("Grow!", window=1.5,
            strike=strike("circle", knock="down", power=8, radius=25, centre=40),
            motion=leap("VFX_Drop", "Impact", 8, 2),
            notes="The staff grows to the height of heaven and slams the four pillars 0.4 s apart (each at least "
                  "1.2 s after its stroke), then he back-flips down onto the fifth; it falls by itself when the "
                  "window runs out."),
        # he stands on the cloud and the staff grows to the height of heaven above him
        K(0.3, _GROWN, ease="inout", hold=0.3, tremble=1.8, mark="VFX_Grow", sfx=["the_monkey_king/size_pillar"],
          fx=[FX("hero", shape="blade", species="spear", anchor="feet", dist=40, size=90, strike=2.1, dur=3.4,
                 color="main", color2="second"),
              FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="main"),
              FX("flash", intensity=0.3, dur=0.2, color="main")]),
        # four slams, 0.4 s apart, each turned toward a different pillar
        *_slam(35, 30), *_slam(-35, 45), *_slam(18, 60), *_slam(-24, 75),
        # the fifth: a back flip off the cloud, the staff carried down onto the last pillar
        K(0.34, S(lt=(10, 0, 0), lt_p=(0, 2.2, 0), ut=(10, 0, 0), R=(0.15, 1, 0.2, 0.95), aim=(0, 0.95, 0.3),
                  feet=air(0.5, 0.8), air=True), flip=360, mark="VFX_Drop"),
        K(0.14, S(lt=(-40, 0, 0), lt_p=(0, -0.8, 0), ut=(-18, 0, 0), head=(20, 0, 0), R=(0.05, -0.65, -0.8, 1),
                  aim=(0, -0.85, -0.5), feet=squat(1.1)), ease="in", hitstop=0.32, payoff=True, hit=True,
          mark=["Impact", "VFX_Ultimate", "IFrameEnd", "Land"], sfx=["the_monkey_king/heaven_slam"],
          fx=[FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="front", dist=8, radius=35, dur=0.9, width=4.0, count=3, color="main"),
              FX("pillar", anchor="front", dist=8, radius=10, height=160, dur=0.9, color="second"),
              FX("cracks", anchor="front", dist=8, radius=30, dur=2.4, color="second"),
              FX("debris", anchor="front", dist=8, count=26, size=2.4, dur=1.8),
              FX("burst", anchor="front", dist=8, size=8.0, count=54, dur=1.2, color="accent", motif="petal"),
              FX("shake", intensity=1.2, dur=0.9)]),
        K(0.1, S(lt=(-36, 0, 0), lt_p=(0, -0.78, 0), ut=(-16, 0, 0), head=(18, 0, 0), R=(0.05, -0.68, -0.78, 1),
                 aim=(0, -0.85, -0.5), feet=squat(1.1)), hold=0.3, tremble=0.8),
        Tail("The Great Sage on one leg, shading his eyes, staff upright, peach petals falling."),
        K(0.4, S(lt=(2, 15, 0), lt_p=(0, -0.05, 0), ut=(4, 10, 0), head=(0, -12, 0), R=(0.45, -0.2, -0.3, 0.65),
                 aim=(0.05, 1, 0.05), one_hand=True, L=SHADE, feet=one_leg("L"), legs=knee_lift("R", 95, -110)),
          ease="inout", hold=0.7,
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=2.4, color="accent", motif="petal"),
              FX("zone", anchor="front", dist=8, radius=30, dur=2.4, color="second")]),
    ], notes="Scans under his hand, cloud-somersaults up, writes five strokes on his cloud | Grow!: the staff grows, "
             "four slams, the fifth from a back flip | tail: on one leg, shading his eyes."),
    # the cloud's takeoff puff only buffets: no damage
    strike=strike("circle", knock="none", power=2, radius=8, centre=0, damage=False),
    motion=rise("VFX_Cloud", "VFX_Write", 18, hold=1.5),
    # the hold writes on a single enemy: all five slams fall on them in one 35-stud column (still capped)
    release_strike=strike("circle", knock="down", power=8, at="VFX_Grow", radius=35, centre=40, single_target=True),
    hold_fx=[FX("field", anchor="feet", radius=40, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # curled tight inside the stone egg on the Mountain of Flowers and Fruit
    K(0.6, S(lt=(-30, 0, 0), lt_p=(0, -0.8, 0), ut=(-24, 0, 0), head=(-22, 0, 0), R=(-0.3, -0.6, -0.6, 0.5),
             aim=(-0.2, -0.5, -0.85), one_hand=True, L=(0.4, -0.6, -0.55, 0.5), feet=squat(0.8)), ease="inout",
      hold=0.8,
      fx=[FX("darken", intensity=0.45, dur=9.0),
          FX("hero", shape="orb", species="egg", anchor="feet", dist=0, size=9, strike=2.4, dur=3.4, color="main",
             color2="accent")]),
    # the egg trembles and cracks
    K(0.3, S(lt=(-26, 0, 0), lt_p=(0, -0.78, 0), ut=(-20, 0, 0), head=(-14, 0, 0), R=(-0.3, -0.55, -0.6, 0.52),
             aim=(-0.2, -0.5, -0.85), one_hand=True, L=(0.4, -0.55, -0.55, 0.52), feet=squat(0.8)), hold=0.7, tremble=2.2,
      sfx=["the_monkey_king/egg_crack"],
      fx=[FX("cracks", anchor="feet", radius=8, dur=1.2, color="main"),
          FX("charge", anchor="root", size=4.0, dur=1.0, color="main"),
          FX("burst", anchor="root", size=1.6, count=12, dur=0.6, color="second", motif="rock")]),
    # he bursts out, arms flung wide: the change
    K(0.16, S(lt=(10, 0, 0), lt_p=(0, 3.0, 0), ut=(14, 0, 0), head=(-10, 0, 0), R=(0.7, 0.7, -0.1, 1),
              aim=(0.3, 1, 0), one_hand=True, L=(-0.75, 0.65, -0.1, 1), legs=STAR_AIR, feet=air(0.7, 0.3), air=True),
      snap=0.2, hold=0.4, tremble=1.4, mark=["ModelSwap", "VFX_Awaken"], sfx=["the_monkey_king/size_pillar"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=150, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.0, count=54, dur=1.0, color="main", motif="feather"),
          FX("burst", anchor="root", size=3.0, count=24, dur=1.2, color="second", motif="rock", delay=0.05),
          FX("ring", anchor="feet", radius=40, dur=0.9, width=4.0, count=3, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    # a back flip onto a cloud, where he sits cross-legged, palms together: the Victorious Fighting Buddha
    K(0.42, S(lt=(0, 0, 0), lt_p=(0, 2.4, 0), head=(-6, 0, 0), R=(-0.2, 0.15, -0.55, 0.42), aim=(0, 1, 0.05),
              one_hand=True, L=(0.2, 0.15, -0.55, 0.42), legs=CROSS_LEGGED, air=True), flip=360,
      sfx=["the_monkey_king/cloud_puff"]),
    K(0.2, S(lt=(2, 0, 0), lt_p=(0, 2.3, 0), head=(-8, 0, 0), R=(-0.2, 0.15, -0.55, 0.42), aim=(0, 1, 0.05),
             one_hand=True, L=(0.2, 0.15, -0.55, 0.42), legs=CROSS_LEGGED, air=True), ease="inout", hold=1.1,
      tremble=0.5,
      fx=[FX("aura", anchor="root", size=2.4, dur=5.0, persist=True, color="main"),
          FX("rays", anchor="feet", radius=30, count=9, height=160, dur=2.2, color="main"),
          FX("burst", anchor="feet", size=3.0, count=24, dur=2.0, color="second", motif="smoke"),
          FX("ring", anchor="head", radius=4, dur=1.4, width=0.5, air=True, color="accent")]),
    # he somersaults down off the cloud...
    K(0.42, S(lt=(-6, 0, 0), lt_p=(0, 1.7, 0), R=(0.3, 0.2, -0.6, 0.6), aim=(0, 1, 0.2), one_hand=True,
              L=(-0.3, 0.2, -0.6, 0.6), feet=air(0.4, 0.9), air=True), flip=-360),
    # ...lands low, staff held behind him, and beckons: come on
    K(0.25, S(lt=(-14, 20, 0), lt_p=(0, -0.75, 0), ut=(-4, 12, 0), head=(6, -14, 0), R=(0.7, -0.2, 0.55, 0.85),
              aim=(-0.4, 0.15, 0.9), one_hand=True, L=(-0.1, 0.1, -1, 0.9), lw=(-50, 0, 0), feet=wide(1.15)),
      ease="in", mark="Land", hold=0.3,
      fx=[FX("ring", anchor="feet", radius=18, dur=0.8, width=2.0, color="accent"),
          FX("burst", anchor="feet", size=3.0, count=20, dur=1.0, color="second", motif="smoke")]),
    K(0.15, S(lt=(-14, 20, 0), lt_p=(0, -0.75, 0), ut=(-4, 12, 0), head=(6, -14, 0), R=(0.7, -0.2, 0.55, 0.85),
              aim=(-0.4, 0.15, 0.9), one_hand=True, L=(-0.15, 0.25, -0.8, 0.7), lw=(50, 0, 0), feet=wide(1.15)),
      hold=0.45, fx=[FX("burst", anchor="hand_l", size=1.0, count=8, dur=0.6, color="accent", motif="star")]),
], notes="Curled in the stone egg; it cracks; he bursts out; back-flips onto a cloud to meditate; flips down; beckons.")

# =========================================================================================== Extras
# Passive, The Cloud Somersault: his double jump, a 30-stud forward flip off a puff of cloud; he comes out of it
# standing on a little cloud with the staff's bands flashing gold (the next move within 1 s of landing grows a size).
CLOUD_SOMERSAULT = Extra("CloudSomersault", Clip([
    # knees tucked, the staff tucked under his arm, a puff of cloud bursts under his feet
    K(0.08, S(lt=(-12, 0, 0), lt_p=(0, 0.7, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.4, -0.1, 0.35, 0.7),
              aim=(0, 0.2, 1), one_hand=True, L=(-0.4, 0.1, -0.45, 0.6), feet=air(0.4, 0.9), air=True), ease="out",
      mark="VFX_Cloud", sfx=["the_monkey_king/cloud_puff"],
      fx=[FX("burst", anchor="feet", size=3.0, count=26, dur=0.8, color="second", motif="smoke"),
          FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="second")]),
    # over forward in one flip
    K(0.34, S(lt=(-6, 0, 0), lt_p=(0, 1.4, 0), R=(0.4, -0.1, 0.35, 0.7), aim=(0, 0.2, 1), one_hand=True,
              L=(-0.4, 0.1, -0.45, 0.6), feet=air(0.4, 0.9), air=True), flip=-360,
      fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=5, color="second")]),
    # out of it standing on a small cloud, shading his eyes, the staff's bands flashing gold
    K(0.16, S(lt=(4, 0, 0), lt_p=(0, 1.2, 0), ut=(4, 0, 0), head=(-2, -10, 0), R=(0.45, -0.2, -0.3, 0.65),
              aim=(0.05, 1, 0.05), one_hand=True, L=SHADE, legs=CLOUD_STAND, air=True), ease="inout", hold=0.14,
      mark="VFX_CloudStand", sfx=["the_monkey_king/free_size"],
      fx=[FX("burst", anchor="feet", size=2.4, count=20, dur=1.0, color="second", motif="smoke"),
          FX("charge", anchor="tip", size=1.6, dur=0.6, color="main"),
          FX("burst", anchor="tip", size=0.8, count=8, dur=0.5, color="accent", motif="star")]),
], end_rest=False, notes="The double jump: a forward flip off a puff of cloud, out of it standing on a little "
                         "cloud shading his eyes, the staff's bands flashing (the next move grows a size)."),
    role="passive", motion=leap("VFX_Cloud", "VFX_CloudStand", 30, 6))

# Signature, The Ruyi Staff: the body tell at each size step of a held move. He pushes the staff up in both hands and
# it jolts longer, its crimson bands flaring (0.4 s: Staff; 1 s: Pillar). Upper body only, so it plays over a walk.
GROW_STAFF = Extra("GrowStaff", Clip([
    # both hands together on the upright staff at his chest
    K(0.1, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 0, 0), head=(4, 0, 0), R=(0.25, 0.35, -0.4, 0.62),
             aim=(0, 1, 0.05), one_hand=True, L=(-0.15, 0.2, -0.42, 0.6), feet=stand()), ease="inout"),
    # pushed straight up overhead in both hands: it grows with a jolt
    K(0.07, S(lt=(0, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(-14, 0, 0), R=(0.18, 1, -0.05, 1),
              aim=(0, 1, 0), one_hand=True, L=(-0.12, 0.82, -0.08, 0.85), feet=stand()), snap=0.2, tremble=1.2,
      mark="VFX_Grow",
      sfx=["the_monkey_king/size_staff"],
      fx=[FX("flash", intensity=0.2, dur=0.12, color="main"),
          FX("burst", anchor="tip", size=1.4, count=14, dur=0.5, color="accent", motif="star"),
          FX("ring", anchor="hand_r", radius=3, dur=0.35, width=0.6, air=True, color="main")]),
    # brought down to his shoulder, grinning at how big it is now
    K(0.2, S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(0, 10, 8), R=(0.35, 0.35, -0.5, 0.65),
             aim=(0, 1, -0.1), one_hand=True, L=(-0.45, -0.35, 0.2, 0.5), feet=stand()), ease="inout", hold=0.12),
], mask="upper", notes="Signature size step: the staff pushed up overhead in both hands jolts longer, bands flaring, "
                       "then rests on his shoulder."),
    role="overlay")

KIT = Kit("The Monkey King", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN,
          extras=[CLOUD_SOMERSAULT, GROW_STAFF],
          notes="v5: the Ruyi staff's three sizes shown on his body and HUD; Z, C and F re-cut into recasts.")
