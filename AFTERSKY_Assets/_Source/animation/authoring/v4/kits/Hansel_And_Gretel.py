"""Hansel and Gretel (Fable, bare-handed: Hansel's pebble sling, Gretel's baker's peel mimed two-handed).

  M1   Hansel's pebbles: an overhead sling whirl and snap, a crouching side-arm skip-stone throw, an underhand lob
       from one knee, and the finisher: a hopping two-handed spray of a whole fistful of pebbles.
  Z    Hansel Took Her by the Hand: he reaches out for his sister's hand, is twirled round by it (the swap), and comes
       out of the turn as Gretel: a two-handed peel sweep through a 12-stud arc, a shove, then she dusts her hands.
  X    Pebbles Like Silver Coins: digs in his pocket, scatters pebbles low along a line, hauls the line taut like a
       tug-of-war rope, skips over it as it flashes, and lands pointing at both ends.
  C    One at a Time on the White Duck: hops onto the duck, rides it seated and bobbing for 40 studs, waves, leaps off
       into a two-armed splash landing and waves back for his sister.
  V    Nibble, Nibble, Little Mouse: a two-finger whistle, his finger traces the white bird's circle, the gingerbread
       house springs up under his raised arms, he nibbles a bit of it, then 'it's only the wind': a big shrug.
  F    The Iron Door Slams Shut: Gretel plays innocent, leans back against the sugary draft, bends to peer in, grabs the
       door, swings it round with her whole body and slams it with both palms; she leans on the shut door, claps.
  Awaken  Home with Pockets Full of Pearls: kneeling with cupped hands, rising as the pebbles start to orbit, flinging
       the pearls skyward in a star jump, a cloak-swirling twirl, a deep bow, and the sling stance.
"""
from powers_v4_lib import *  # noqa: F401,F403

# Hansel's sling stance: left hand pointing the way, right hand cocked at the ear with a pebble
SLING = S(lt=(-4, -20, 0), lt_p=(0, -0.4, 0), ut=(0, -10, 0), L=(-0.1, 0.15, -1, 0.9), lw=(0, 0, 0),
          R=(0.55, 0.45, 0.2, 0.55), rw=(20, 0, 0), feet=lunge("L", 1.0))

# =========================================================================================== M1: Hansel's pebbles
M1 = [
    # 1. overhead sling: arm out, whirled over the head, snapped down at the target
    Clip([
        K(0.12, S(lt=(4, -10, 0), lt_p=(0, -0.3, 0), ut=(6, -12, 0), L=(-0.2, 0.1, -1, 0.9), lw=(0, 0, 0),
                  R=(0.7, 0.4, 0.3, 0.85), rw=(0, 0, 0), feet=stand(0.7))),
        K(0.1, S(lt=(8, -14, 0), lt_p=(0, -0.25, 0), ut=(10, -16, 0), L=(-0.2, 0.1, -1, 0.9), lw=(0, 0, 0),
                 R=(0.15, 0.9, -0.1, 0.85), rw=(0, 0, 0), feet=stand(0.7)), ease="linear",
          fx=[FX("slash", anchor="hand_r", radius=2.5, arc=300, tilt=0, spin=-1, width=0.5, dur=0.2, color="main")]),
        K(0.08, S(lt=(-22, 10, 0), lt_p=(0, -0.6, 0), ut=(-12, 14, 0), L=(-0.5, -0.3, 0.3, 0.8), lw=(0, 0, 0),
                  R=(0.1, -0.15, -1, 1), rw=(-50, 0, 0), feet=lunge("L", 1.35)),
          snap=0.2, hitstop=0.06, hit=True, mark=["Release", "ComboWindow@+0.1"],
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=30, speed=190, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_r", size=0.8, count=8, dur=0.35, color="core", motif="star")]),
        K(0.16, S(lt=(-16, 8, 0), lt_p=(0, -0.55, 0), ut=(-8, 10, 0), L=(-0.5, -0.4, 0.25, 0.8), lw=(0, 0, 0),
                  R=(0.1, -0.35, -0.9, 0.95), rw=(-30, 0, 0), feet=lunge("L", 1.3)), hold=0.08),
    ], notes="Overhead sling: whirled above the head, snapped down at the target on a long step."),
    # 2. side-arm skip-stone: crouched low, the arm whips flat across the body
    Clip([
        K(0.14, S(lt=(-14, -12, 0), lt_p=(0, -0.65, 0), ut=(-4, -38, 0), L=(-0.6, -0.2, -0.75, 0.85), lw=(0, 0, 0),
                  R=(0.85, -0.25, 0.45, 0.95), rw=(0, 0, 0), feet={"R": (1.0, 0, 0, 0, -10), "L": (-1.0, 0, 0, 0, 10)})),
        K(0.08, S(lt=(-24, 14, 0), lt_p=(0, -0.75, 0), ut=(-6, 36, 0), L=(-0.7, -0.3, 0.4, 0.85), lw=(0, 0, 0),
                  R=(-0.55, -0.15, -0.85, 1), rw=(0, 0, -40), feet={"R": (1.0, 0, 0, 0, -10), "L": (-1.0, 0, 0, 0, 10)}),
          snap=0.12, hitstop=0.06, hit=True, mark=["Release", "ComboWindow@+0.1"],
          fx=[FX("projectile", anchor="hand_r", size=2.8, range=30, speed=200, trail=True, impact=True,
                 color="main"),
              FX("slash", anchor="root", radius=6, arc=140, tilt=4, spin=1, width=0.8, dur=0.2, color="second")]),
        K(0.16, S(lt=(-18, 14, 0), lt_p=(0, -0.75, 0), ut=(-4, 30, 0), L=(-0.7, -0.4, 0.3, 0.85), lw=(0, 0, 0),
                  R=(-0.5, -0.3, -0.75, 0.95), rw=(0, 0, -20), feet={"R": (1.0, 0, 0, 0, -10), "L": (-1.0, 0, 0, 0, 10)}), hold=0.1),
    ], notes="Crouching side-arm skip-stone throw, flat across the body."),
    # 3. underhand lob from one knee
    Clip([
        K(0.15, S(lt=(-10, -8, 0), lt_p=(0, -1.5, 0), ut=(-6, -6, 0), head=(10, 0, 0), L=(-0.3, -0.35, -0.85, 0.85),
                  lw=(0, 0, 0), R=(0.35, -0.75, 0.55, 0.95), rw=(0, 0, 0), feet=kneel("R"))),
        K(0.09, S(lt=(10, 6, 0), lt_p=(0, -1.4, 0), ut=(10, 4, 0), head=(-8, 0, 0), L=(-0.55, -0.6, 0.2, 0.85),
                  lw=(0, 0, 0), R=(0.15, 0.35, -0.9, 1), rw=(-40, 0, 0), feet=kneel("R")),
          snap=0.18, hitstop=0.06, hit=True, mark=["Release", "ComboWindow@+0.1"],
          fx=[FX("projectile", anchor="hand_r", size=3.0, range=30, speed=120, lob=True, trail=True, impact=True,
                 color="main"),
              FX("burst", anchor="hand_r", size=0.9, count=8, dur=0.35, color="core", motif="star")]),
        K(0.16, S(lt=(6, 4, 0), lt_p=(0, -1.4, 0), ut=(6, 2, 0), head=(-12, 0, 0), L=(-0.55, -0.65, 0.15, 0.85),
                  lw=(0, 0, 0), R=(0.15, 0.45, -0.85, 0.95), rw=(-30, 0, 0), feet=kneel("R")), hold=0.1),
    ], notes="Underhand lob from one knee."),
    # 4. finisher: both hands scoop a fistful of pebbles and fling it in a fan on a forward hop
    Clip([
        K(0.15, S(lt=(-30, 0, 0), lt_p=(0, -1.0, 0), ut=(-14, 0, 0), head=(18, 0, 0), R=(-0.05, -0.9, -0.35, 0.95),
                  rw=(0, 0, 0), L=(0.05, -0.9, -0.35, 0.95), lw=(0, 0, 0), feet=squat(0.95)), hold=0.05),
        K(0.1, S(lt=(4, 0, 0), lt_p=(0, 0.9, 0), ut=(6, 0, 0), head=(-6, 0, 0), R=(0.65, 0.25, -0.75, 1),
                 rw=(-50, 0, 0), L=(-0.65, 0.25, -0.75, 1), lw=(-50, 0, 0), feet=air(0.7, 0.4), legs=STAR_AIR,
                 air=True),
          snap=0.2, hitstop=0.08, hit=True, mark=["Release", "ComboWindow@+0.1"],
          fx=[FX("cone", anchor="front", dist=1, length=30, angle=55, dur=0.45, color="main"),
              FX("burst", anchor="front", dist=6, size=2.2, count=26, dur=0.6, color="main", motif="star"),
              FX("burst", anchor="front", dist=18, size=1.6, count=16, dur=0.6, color="core", motif="star",
                 delay=0.1)]),
        K(0.16, S(lt=(-14, 0, 0), lt_p=(0, -0.85, 0), ut=(-6, 0, 0), R=(0.6, -0.1, -0.75, 0.95), rw=(-30, 0, 0),
                  L=(-0.6, -0.1, -0.75, 0.95), lw=(-30, 0, 0), feet=wide(1.05, 0.2)), ease="in", mark="Land",
          hold=0.18, fx=[FX("ring", anchor="feet", radius=6, dur=0.4, width=1.0, color="main")]),
    ], notes="Scoops a fistful of pebbles from a squat and flings them in a 30-stud fan on a hop; 0.25 s landing."),
]

# =========================================================================================== Z: Hansel Took Her by the Hand
Z = Move(
    tap=Clip([
        # he reaches out to his left for her hand
        K(0.25, S(lt=(-6, 26, 6), lt_p=(-0.3, -0.45, 0), ut=(0, 14, 8), head=(0, 30, 0), L=(-1, 0.1, -0.2, 0.95),
                  lw=(0, 0, 0), R=(0.45, -0.5, -0.45, 0.7), rw=(0, 0, 0), feet=lunge("L", 0.9)),
          ease="inout", label="gather", hold=0.25, tremble=1.0,
          fx=[FX("tether", anchor="hand_l", dist=12, width=0.7, dur=0.6, color="main", hand=True),
              FX("charge", anchor="hand_l", size=1.8, dur=0.5, color="core")]),
        # she pulls: he is whirled round by the hand and comes out of it as Gretel (control hops)
        K(0.36, S(lt=(4, 0, 0), lt_p=(0, 0.2, 0), ut=(6, 0, 0), L=(-0.95, 0.35, -0.1, 0.95), lw=(0, 0, 0),
                  R=(0.3, 0.1, -0.6, 0.55), rw=(0, 0, 0), feet=tiptoe(0.45)), spin=360, label="release",
          mark="Teleport",
          fx=[FX("burst", anchor="root", size=3.2, count=30, dur=0.9, color="core", motif="smoke"),
              FX("cyclone", anchor="root", radius=6, height=8, dur=0.6, color="main"),
              FX("flash", intensity=0.25, dur=0.12, color="core")]),
        # Gretel: the peel cocked over her right shoulder in both hands
        K(0.18, S(lt=(-4, -48, 0), lt_p=(0, -0.65, 0), ut=(2, -26, 0), head=(0, 30, 0), R=(0.75, 0.4, 0.35, 0.72),
                  rw=(0, 0, 0), L=(0.4, 0.45, 0.15, 0.62), lw=(0, 0, 0), feet=wide(1.05)), hold=0.08, tremble=1.2),
        # the peel sweeps flat through a 12-stud arc
        K(0.1, S(lt=(-14, 40, 0), lt_p=(0, -0.85, 0), ut=(-4, 28, 0), head=(0, -26, 0), R=(-0.55, 0.0, -0.85, 1),
                 rw=(0, 0, 0), L=(-0.8, 0.0, -0.55, 0.95), lw=(0, 0, 0), feet=wide(1.1)),
          snap=0.22, hitstop=0.14, hit=True,
          fx=[FX("slash", anchor="root", radius=12, arc=200, tilt=6, spin=1, width=2.4, dur=0.35, color="second",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=2.0, count=18, dur=0.6, color="second", motif="dust"),
              FX("shake", intensity=0.4, dur=0.25)]),
        # and the shove: both palms drive the peel straight out
        K(0.12, S(lt=(-26, 10, 0), lt_p=(0, -0.65, 0), ut=(-10, 2, 0), R=(0.12, 0.05, -1, 1), rw=(-60, 0, 0),
                 L=(-0.12, 0.05, -1, 1), lw=(-60, 0, 0), feet=lunge("L", 1.3)),
          snap=0.18, hitstop=0.1, hit=True,
          fx=[FX("cone", anchor="front", dist=1, length=12, angle=70, dur=0.45, color="second"),
              FX("ring", anchor="front", dist=5, radius=8, dur=0.5, width=1.4, color="main")]),
        # she dusts her hands off, chin up
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(-0.15, -0.5, -0.6, 0.62),
                 rw=(0, 0, 0), L=(0.15, -0.45, -0.6, 0.62), lw=(0, 0, 0), feet=stand(0.65)), ease="inout"),
        K(0.14, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(8, 0, 0), head=(-10, 0, 0), R=(0.1, -0.55, -0.6, 0.62),
                  rw=(0, 0, 0), L=(-0.1, -0.5, -0.6, 0.62), lw=(0, 0, 0), feet=stand(0.65)), hold=0.45,
          fx=[FX("burst", anchor="hands", size=1.6, count=16, dur=1.2, color="core", motif="dust")]),
    ], notes="Reaches for her hand, is twirled round by it (swap), comes out as Gretel: peel sweep, shove, dusts hands."),
    strike=strike("cone", knock="back", power=8, reach=12, angle=180),
    hold_fx=[FX("tether", anchor="hand_l", dist=16, width=0.7, dur=0.4, loop=True, color="main"),
             FX("aura", anchor="root", size=1.2, dur=0.4, loop=True, color="core")],
)

# =========================================================================================== X: Pebbles Like Silver Coins
X = Move(
    tap=Clip([
        # a hand in his pocket for the pebbles
        K(0.22, S(lt=(-10, 18, 0), lt_p=(0, -0.45, 0), ut=(-8, 10, 0), head=(-20, -10, 0), R=(0.45, -0.75, 0.15, 0.62),
                  rw=(0, 0, 0), L=(-0.4, -0.5, -0.5, 0.7), lw=(0, 0, 0), feet=stand(0.65)), ease="inout", hold=0.12),
        # scattering them low along a line, left to right
        K(0.2, S(lt=(-34, 28, 0), lt_p=(0, -1.0, 0), ut=(-10, 18, 0), head=(16, 0, 0), R=(-0.5, -0.8, -0.35, 1),
                 rw=(0, 0, 0), L=(-0.6, -0.4, 0.4, 0.8), lw=(0, 0, 0), feet=wide(1.1))),
        K(0.24, S(lt=(-34, -28, 0), lt_p=(0, -1.0, 0), ut=(-10, -20, 0), head=(16, 0, 0), R=(0.85, -0.55, -0.3, 1),
                  rw=(0, 0, -30), L=(-0.4, -0.5, -0.5, 0.8), lw=(0, 0, 0), feet=wide(1.1)), ease="linear",
          fx=[FX("burst", anchor="front", dist=6, size=1.4, count=12, dur=1.6, color="main", motif="star"),
              FX("burst", anchor="front", dist=16, size=1.4, count=12, dur=1.6, color="main", motif="star",
                 delay=0.08),
              FX("burst", anchor="front", dist=28, size=1.4, count=12, dur=1.6, color="main", motif="star",
                 delay=0.16)]),
        # grab the line and lean back on it like a tug-of-war rope
        K(0.25, S(lt=(18, 0, 0), lt_p=(0, -0.7, 0.3), ut=(10, 0, 0), head=(-6, 0, 0), R=(0.15, -0.1, -0.7, 0.6),
                  rw=(0, 0, 0), L=(-0.15, -0.1, -0.7, 0.6), lw=(0, 0, 0), feet=lunge("L", 1.3)),
          ease="inout", label="gather", hold=0.2, tremble=2.0,
          fx=[FX("tether", anchor="hands", dist=45, width=1.0, dur=0.6, color="main")]),
        # SNAP: the line goes taut and flashes
        K(0.08, S(lt=(26, 0, 0), lt_p=(0, -0.8, 0.5), ut=(16, 0, 0), head=(-4, 0, 0), R=(0.2, -0.2, -0.45, 0.48),
                  rw=(0, 0, 0), L=(-0.2, -0.2, -0.45, 0.48), lw=(0, 0, 0), feet=lunge("L", 1.45)),
          snap=0.2, hitstop=0.14, hit=True, label="release",
          fx=[FX("spikes", anchor="front", dist=2, pattern="line", length=45, count=10, height=3, dur=1.0,
                 color="main"),
              FX("tether", anchor="front", dist=45, width=1.6, dur=0.6, color="core"),
              FX("flash", intensity=0.25, dur=0.12, color="core"),
              FX("shake", intensity=0.35, dur=0.2)]),
        # he skips over the line like a skipping rope as it whips round
        K(0.16, S(lt=(-6, 0, 0), lt_p=(0, 1.8, 0), ut=(0, 0, 0), R=(0.5, -0.2, -0.75, 0.9), rw=(0, 0, 0),
                  L=(-0.5, -0.2, -0.75, 0.9), lw=(0, 0, 0), feet=air(0.5, 1.0), legs=TUCK, air=True),
          hit=True,
          fx=[FX("slash", anchor="root", radius=5, arc=330, tilt=88, spin=-1, width=1.0, dur=0.3, color="main"),
              FX("burst", anchor="front", dist=12, size=2.4, count=24, dur=0.8, color="core", motif="star")]),
        K(0.18, S(lt=(-16, 0, 0), lt_p=(0, -0.8, 0), ut=(-6, 0, 0), R=(0.5, 0.1, -0.75, 0.9), rw=(0, 0, 0),
                  L=(-0.5, 0.1, -0.75, 0.9), lw=(0, 0, 0), feet=wide(0.95, 0.1)), ease="in", mark="Land",
          fx=[FX("ring", anchor="feet", radius=7, dur=0.4, width=1.0, color="main")]),
        # arms out to both ends of the moonlit line
        K(0.25, S(lt=(-2, 0, 0), lt_p=(0, -0.5, 0), ut=(4, 0, 0), head=(-6, 0, 0), R=(1, 0.15, -0.2, 1), rw=(0, 0, 0),
                  L=(-1, 0.15, -0.2, 1), lw=(0, 0, 0), feet=wide(1.0)), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=2.6, count=20, dur=1.6, color="main", motif="star")]),
    ], notes="Pocket, scatters pebbles in a line, hauls it taut, skips over it as it flashes, arms out to both ends."),
    strike=strike("line", knock="up", power=4, reach=45, width=5),
    hold_fx=[FX("tether", anchor="hands", dist=30, width=0.8, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=0.8, count=4, dur=0.4, loop=True, color="main", motif="star")],
)

# =========================================================================================== C: One at a Time on the White Duck
C = Move(
    tap=Clip([
        # a crouch to hop on
        K(0.18, S(lt=(-24, 0, 0), lt_p=(0, -0.95, 0), ut=(-8, 0, 0), R=(0.4, -0.6, 0.3, 0.9), rw=(0, 0, 0),
                  L=(-0.4, -0.6, 0.3, 0.9), lw=(0, 0, 0), feet=squat(0.9)), ease="inout",
          fx=[FX("hero", shape="bird", species="swan", anchor="feet", dist=0, size=12, strike=0.3, dur=2.4,
                 color="main", color2="second")]),
        # up onto the duck's back, seated, hands round its neck
        K(0.2, S(lt=(-14, 0, 0), lt_p=(0, 1.3, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.2, -0.35, -0.85, 0.7),
                 rw=(0, 0, 0), L=(-0.2, -0.35, -0.85, 0.7), lw=(0, 0, 0), legs=SEATED, air=True),
          mark=["VFX_Ride", "IFrameStart"], label="gather",
          fx=[FX("trail", anchor="root", dur=1.0, width=3.0, afterimages=2, color="main"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.8, color="main", motif="drop")]),
        # bobbing along through the air on a ribbon of water
        K(0.24, S(lt=(-8, 6, 8), lt_p=(0, 1.6, 0), ut=(-2, 4, 4), head=(2, -6, 0), R=(0.25, -0.3, -0.85, 0.7),
                  rw=(0, 0, 0), L=(-0.15, -0.35, -0.85, 0.7), lw=(0, 0, 0), legs=SEATED, air=True), ease="inout",
          label="release"),
        # a happy wave as they fly
        K(0.24, S(lt=(-6, -10, -8), lt_p=(0, 1.2, 0), ut=(2, -8, -4), head=(0, 14, 0), R=(0.8, 0.5, -0.2, 0.85),
                  rw=(0, 0, 20), L=(-0.2, -0.35, -0.85, 0.7), lw=(0, 0, 0), legs=SEATED, air=True), ease="inout"),
        K(0.18, S(lt=(-6, -8, 4), lt_p=(0, 1.6, 0), ut=(2, -6, 2), head=(0, 14, 0), R=(0.6, 0.65, -0.3, 0.85),
                  rw=(0, 0, -20), L=(-0.2, -0.35, -0.85, 0.7), lw=(0, 0, 0), legs=SEATED, air=True), ease="inout",
          fx=[FX("burst", anchor="root", size=1.6, count=12, dur=0.7, color="core", motif="drop")]),
        # he springs off its back, arms spread
        K(0.2, S(lt=(10, 0, 0), lt_p=(0, 2.4, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.85, 0.4, -0.1, 0.95),
                 rw=(0, 0, 0), L=(-0.85, 0.4, -0.1, 0.95), lw=(0, 0, 0), feet=air(0.6, 0.6), legs=STAR_AIR, air=True),
          mark="VFX_Hop"),
        # SPLASH: down into a squat, both arms flung out low
        K(0.16, S(lt=(-26, 0, 0), lt_p=(0, -1.05, 0), ut=(-10, 0, 0), head=(14, 0, 0), R=(0.9, -0.45, -0.25, 1),
                  rw=(0, 0, 0), L=(-0.9, -0.45, -0.25, 1), lw=(0, 0, 0), feet=squat(1.05)),
          ease="in", hitstop=0.16, hit=True, mark=["Land", "IFrameEnd"],
          fx=[FX("ring", anchor="feet", radius=16, dur=0.7, width=2.6, count=2, color="main"),
              FX("burst", anchor="root", size=4.0, count=40, dur=1.1, color="main", motif="drop"),
              FX("pillar", anchor="feet", radius=4, height=30, dur=0.6, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # stands and waves back across the water for his sister
        K(0.3, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 20, 0), head=(-4, 40, 0), R=(0.85, 0.45, 0.0, 0.88),
                 rw=(0, 0, 20), L=(-0.35, -0.8, 0.1, 0.85), lw=(0, 0, 0), feet=stand(0.65)), ease="inout"),
        K(0.2, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 24, 0), head=(-4, 40, 0), R=(0.6, 0.6, 0.05, 0.88),
                 rw=(0, 0, -20), L=(-0.35, -0.8, 0.1, 0.85), lw=(0, 0, 0), feet=stand(0.65)), ease="inout", hold=0.3,
          fx=[FX("burst", anchor="feet", size=2.4, count=18, dur=1.4, color="core", motif="drop")]),
    ], notes="Hops onto the duck, rides seated and bobbing, waves, springs off into a splash landing, waves back."),
    strike=strike("circle", knock="back", power=10, radius=16),
    motion=dash("VFX_Ride", "VFX_Hop", 40),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=2.0, loop=True, color="main"),
             FX("burst", anchor="feet", size=0.8, count=4, dur=0.4, loop=True, color="main", motif="drop")],
)

# =========================================================================================== V: Nibble, Nibble, Little Mouse
V = Move(
    tap=Clip([
        # a two-finger whistle for the white bird
        K(0.25, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-12, 0, 0), R=(-0.45, 0.6, -0.65, 0.42),
                  rw=(-20, 0, 0), L=(-0.45, -0.6, -0.2, 0.62), lw=(0, 0, 0), feet=stand(0.6)), ease="inout",
          hold=0.2, fx=[FX("burst", anchor="head", size=1.0, count=8, dur=0.5, color="main", motif="note")]),
        # his finger traces the bird's circle over the spot
        K(0.22, S(lt=(4, -16, 0), lt_p=(0, -0.3, 0), ut=(6, -12, 0), head=(-14, -10, 0), R=(0.5, 0.65, -0.55, 0.95),
                  rw=(0, 0, 0), L=(-0.45, -0.6, -0.2, 0.62), lw=(0, 0, 0), feet=stand(0.6)), ease="inout",
          fx=[FX("hero", shape="bird", species="dove", anchor="front", dist=30, size=8, strike=0.8, dur=1.6,
                 color="main", color2="accent"),
              FX("ring", anchor="front", dist=30, radius=13, dur=1.0, width=1.0, color="main")]),
        K(0.2, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(-18, 0, 0), R=(0.0, 0.88, -0.45, 0.95),
                 rw=(0, 0, 0), L=(-0.45, -0.6, -0.2, 0.62), lw=(0, 0, 0), feet=stand(0.6)), ease="linear"),
        K(0.2, S(lt=(4, 16, 0), lt_p=(0, -0.3, 0), ut=(6, 12, 0), head=(-14, 10, 0), R=(-0.5, 0.65, -0.55, 0.95),
                 rw=(0, 0, 0), L=(-0.45, -0.6, -0.2, 0.62), lw=(0, 0, 0), feet=stand(0.6)), ease="linear"),
        # gather: down low, palms up near the floor
        K(0.22, S(lt=(-30, 0, 0), lt_p=(0, -1.05, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.3, -0.85, -0.4, 0.95),
                  rw=(0, 0, 90), L=(-0.3, -0.85, -0.4, 0.95), lw=(0, 0, -90), feet=squat(1.0)),
          label="gather", hold=0.2, tremble=1.6,
          fx=[FX("cracks", anchor="front", dist=30, radius=13, dur=0.8, color="second")]),
        # UP: the house of bread and cake springs up under his raised arms
        K(0.12, S(lt=(12, 0, 0), lt_p=(0, 1.4, 0), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.4, 0.82, -0.35, 0.9),
                  rw=(0, 0, 0), L=(-0.4, 0.82, -0.35, 0.9), lw=(0, 0, 0), feet=air(0.5, 0.3), air=True),
          snap=0.15, hitstop=0.16, hit=True, label="release",
          fx=[FX("hero", shape="tower", species="gingerbread", anchor="front", dist=30, size=26, strike=0.1, dur=3.0,
                 color="second", color2="accent"),
              FX("burst", anchor="front", dist=30, size=6.0, count=44, dur=1.2, color="accent", motif="shard"),
              FX("ring", anchor="front", dist=30, radius=13, dur=0.6, width=2.4, color="main"),
              FX("debris", anchor="front", dist=30, count=16, size=1.8, dur=1.2),
              FX("shake", intensity=0.55, dur=0.3)]),
        K(0.16, S(lt=(-10, 0, 0), lt_p=(0, -0.6, 0), ut=(-2, 0, 0), R=(0.4, -0.2, -0.75, 0.8), rw=(0, 0, 0),
                  L=(-0.4, -0.2, -0.75, 0.8), lw=(0, 0, 0), feet=stand(0.75)), ease="in", mark="Land"),
        # nibble: he breaks off a piece of windowsill and munches
        K(0.18, S(lt=(-8, 8, 0), lt_p=(0, -0.4, 0), ut=(-4, 6, 0), head=(6, 0, 0), R=(0.25, 0.15, -0.95, 0.95),
                  rw=(-20, 0, 0), L=(-0.3, -0.7, -0.2, 0.7), lw=(0, 0, 0), feet=stand(0.65))),
        K(0.16, S(lt=(-2, 6, 0), lt_p=(0, -0.35, 0), ut=(-6, 4, 0), head=(10, 0, 0), R=(-0.45, 0.55, -0.65, 0.42),
                  rw=(-20, 0, 0), L=(-0.3, -0.7, -0.2, 0.7), lw=(0, 0, 0), feet=stand(0.65)),
          fx=[FX("burst", anchor="head", size=1.2, count=12, dur=0.6, color="second", motif="dust")]),
        K(0.12, S(lt=(-2, 6, 0), lt_p=(0, -0.4, 0), ut=(-2, 4, 0), head=(-4, 0, 0), R=(-0.45, 0.55, -0.65, 0.42),
                  rw=(-20, 0, 0), L=(-0.3, -0.7, -0.2, 0.7), lw=(0, 0, 0), feet=stand(0.65))),
        # 'who is nibbling at my house?' ... 'only the wind!': the big shrug
        K(0.16, S(lt=(2, 0, 0), lt_p=(0, -0.25, 0), ut=(6, 0, 0), head=(0, 0, 18), R=(0.85, 0.15, -0.35, 0.55),
                  rw=(0, 0, 80), L=(-0.85, 0.15, -0.35, 0.55), lw=(0, 0, -80), feet=stand(0.6)),
          snap=0.15, hold=0.6,
          fx=[FX("burst", anchor="front", dist=30, size=3.0, count=24, dur=1.8, color="accent", motif="shard")]),
    ], notes="Whistle, his finger traces the bird's circle, the house springs up under his arms, a nibble, a big shrug."),
    strike=strike("circle", knock="up", power=16, radius=13, centre=30),
    hold_fx=[FX("ring", anchor="front", dist=30, radius=13, dur=0.4, width=0.8, loop=True, color="main"),
             FX("charge", anchor="hands", size=1.6, dur=0.4, loop=True, color="second")],
)

# =========================================================================================== F: The Iron Door Slams Shut
F = Move(
    tap=Clip([
        # Gretel plays innocent: finger at her chin, head tilted, as the oven rises
        K(0.4, S(lt=(4, 10, 6), lt_p=(0, -0.3, 0), ut=(6, 8, 4), head=(4, 0, 16), R=(-0.4, 0.5, -0.65, 0.42),
                 rw=(-30, 0, 0), L=(-0.3, -0.6, -0.5, 0.6), lw=(0, 0, 0), feet=stand(0.55)), ease="inout", hold=0.4,
          fx=[FX("darken", intensity=0.5, dur=6.5),
              FX("hero", shape="cage", species="oven", anchor="front", dist=20, size=24, strike=4.1, dur=5.8,
                 color="dark", color2="main"),
              FX("field", anchor="feet", radius=45, dur=6.0, color="main"),
              FX("zone", anchor="front", dist=20, radius=12, dur=2.6, runes=True, color="main")]),
        # the sugary draft: she leans back against it, arms windmilling
        K(0.3, S(lt=(18, 0, -8), lt_p=(0, -0.65, 0.4), ut=(10, 0, -4), head=(-8, 0, 0), R=(0.75, 0.55, 0.2, 0.9),
                 rw=(0, 0, 0), L=(-0.6, 0.1, -0.7, 0.9), lw=(0, 0, 0), feet=lunge("L", 1.3)), ease="inout",
          hold=0.15, tremble=1.4,
          fx=[FX("tether", anchor="front", dist=35, width=1.4, dur=0.8, color="second"),
              FX("lift", anchor="front", dist=20, radius=35, count=30, dur=1.6, color="second")]),
        K(0.3, S(lt=(18, 0, 8), lt_p=(0, -0.65, 0.4), ut=(10, 0, 4), head=(-8, 0, 0), R=(0.6, 0.1, -0.7, 0.9),
                 rw=(0, 0, 0), L=(-0.75, 0.55, 0.2, 0.9), lw=(0, 0, 0), feet=lunge("L", 1.3)), ease="inout",
          hold=0.15, tremble=1.4),
        # 'show me how': she bends right over, hands on her knees, peering into the glowing oven
        K(0.35, S(lt=(-40, 0, 0), lt_p=(0, -0.55, 0), ut=(-16, 0, 0), head=(22, 0, 0), R=(0.15, -0.8, -0.45, 0.62),
                  rw=(0, 0, 0), L=(-0.15, -0.8, -0.45, 0.62), lw=(0, 0, 0), feet=stand(0.75)), ease="inout",
          hold=0.45, tremble=0.6,
          fx=[FX("charge", anchor="front", dist=20, size=6.0, dur=0.8, color="second"),
              FX("burst", anchor="front", dist=20, size=2.4, count=18, dur=1.0, color="second", motif="smoke")]),
        # gather: she grips the door with both hands out to her right, body coiled
        K(0.3, S(lt=(-8, -32, 0), lt_p=(0, -0.7, 0), ut=(-2, -40, 0), head=(0, 30, 0), R=(0.85, 0.05, -0.4, 0.9),
                 rw=(0, 0, 0), L=(0.55, 0.05, -0.65, 0.88), lw=(0, 0, 0), feet=wide(1.1)), ease="inout",
          label="gather", hold=0.3, tremble=2.0,
          fx=[FX("charge", anchor="hands", size=3.0, dur=0.6, color="main")]),
        # she heaves it round with her whole body, off her feet
        K(0.16, S(lt=(0, 10, 0), lt_p=(0, 0.9, 0), ut=(4, 26, 0), head=(0, -10, 0), R=(0.1, 0.1, -0.95, 0.95),
                  rw=(0, 0, 0), L=(-0.3, 0.1, -0.9, 0.92), lw=(0, 0, 0), feet=air(0.6, 0.5), air=True),
          ease="inout", label="release",
          fx=[FX("slash", anchor="root", radius=10, arc=180, tilt=4, spin=1, width=2.2, dur=0.3, color="main")]),
        # CLANG: both palms slam the iron door shut
        K(0.12, S(lt=(-32, 0, 0), lt_p=(0, -0.95, 0), ut=(-12, 0, 0), head=(14, 0, 0), R=(0.15, 0.15, -1, 1),
                  rw=(-70, 0, 0), L=(-0.15, 0.15, -1, 1), lw=(-70, 0, 0), feet=lunge("L", 1.65)),
          ease="in", snap=0.15, hitstop=0.3, hit=True, mark=["Impact", "VFX_Ultimate"],
          fx=[FX("flash", intensity=0.8, dur=0.3, color="core"),
              FX("ring", anchor="front", dist=20, radius=40, dur=1.0, width=5.0, count=3, color="main"),
              FX("burst", anchor="front", dist=20, size=9.0, count=55, dur=1.6, color="accent", motif="smoke"),
              FX("burst", anchor="front", dist=20, size=5.0, count=40, dur=1.2, color="main", motif="spark"),
              FX("pillar", anchor="front", dist=20, radius=10, height=120, dur=0.9, color="accent"),
              FX("cone", anchor="front", dist=1, length=40, angle=70, dur=0.6, color="main"),
              FX("shake", intensity=1.2, dur=0.8)]),
        K(0.1, S(lt=(-28, 0, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.15, 0.1, -1, 1),
                 rw=(-70, 0, 0), L=(-0.15, 0.1, -1, 1), lw=(-70, 0, 0), feet=lunge("L", 1.6)), hold=0.3, tremble=1.5),
        # she turns and leans her back against the shut door while the seams spray pearls and sparks
        K(0.35, S(lt=(20, 0, 0), lt_p=(0, -0.55, -0.4), ut=(12, 0, 0), head=(-14, 0, 0), R=(0.9, -0.25, 0.35, 0.95),
                  rw=(0, 0, 0), L=(-0.9, -0.25, 0.35, 0.95), lw=(0, 0, 0), feet=lunge("R", 1.0)), ease="inout",
          hold=0.5, tremble=0.8,
          fx=[FX("burst", anchor="front", dist=20, size=4.0, count=34, dur=2.0, color="core", motif="star"),
              FX("burst", anchor="front", dist=20, size=3.0, count=24, dur=1.8, color="accent", motif="smoke",
                 delay=0.3),
              FX("zone", anchor="front", dist=20, radius=10, dur=2.0, color="accent")]),
        # two brisk claps: done
        K(0.2, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(-0.1, -0.1, -0.7, 0.55),
                 rw=(0, 0, 90), L=(0.1, -0.1, -0.7, 0.55), lw=(0, 0, -90), feet=stand(0.6)), ease="inout",
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="second", motif="dust")]),
        K(0.1, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(0.4, -0.2, -0.6, 0.62),
                 rw=(0, 0, 90), L=(-0.4, -0.2, -0.6, 0.62), lw=(0, 0, -90), feet=stand(0.6))),
        K(0.1, S(lt=(2, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(-8, 0, 0), R=(-0.1, -0.1, -0.7, 0.55),
                 rw=(0, 0, 90), L=(0.1, -0.1, -0.7, 0.55), lw=(0, 0, -90), feet=stand(0.6)), hold=0.45,
          fx=[FX("burst", anchor="hands", size=1.2, count=10, dur=0.5, color="second", motif="dust")]),
    ], notes="Gretel plays innocent, leans against the draft, grips the door, swings it round and slams it with both "
             "palms; leans on it as pearls spray; two claps."),
    strike=strike("circle", knock="back", power=20, at="VFX_Ultimate", radius=40, centre=20),
    hold_fx=[FX("field", anchor="feet", radius=30, dur=0.4, loop=True, color="main"),
             FX("charge", anchor="hands", size=2.4, dur=0.4, loop=True, color="accent")],
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # kneeling, both hands cupped full of pearls at his chest, head bowed
    K(0.6, S(lt=(-6, 0, 0), lt_p=(0, -1.6, 0), ut=(-6, 0, 0), head=(-20, 0, 0), R=(-0.3, -0.15, -0.65, 0.45),
             rw=(0, 0, 60), L=(0.3, -0.15, -0.65, 0.45), lw=(0, 0, -60), feet=kneel("R")), ease="inout", hold=0.7,
      fx=[FX("darken", intensity=0.35, dur=8.0), FX("aura", anchor="root", size=1.4, dur=1.6, color="main"),
          FX("charge", anchor="hands", size=1.6, dur=1.2, color="core")]),
    # he rises slowly, lifting the cupped hands to his face; the moon-white pebbles begin to orbit
    K(0.9, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(-6, 0, 0), R=(-0.3, 0.3, -0.75, 0.55),
             rw=(0, 0, 60), L=(0.3, 0.3, -0.75, 0.55), lw=(0, 0, -60), feet=stand(0.55)), ease="inout", hold=0.4,
      tremble=0.8,
      fx=[FX("ring", anchor="root", radius=4, dur=3.0, width=0.5, air=True, color="main"),
          FX("ring", anchor="root", radius=6, dur=2.8, width=0.5, air=True, color="core", delay=0.4),
          FX("lift", anchor="feet", radius=24, count=30, dur=1.8, color="main")]),
    K(0.3, S(lt=(-14, 0, 0), lt_p=(0, -0.75, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(-0.2, -0.3, -0.75, 0.6),
             rw=(0, 0, 60), L=(0.2, -0.3, -0.75, 0.6), lw=(0, 0, -60), feet=squat(0.8)), ease="inout", hold=0.15,
      tremble=1.4),
    # the change: he flings the pearls skyward in a star jump
    K(0.22, S(lt=(10, 0, 0), lt_p=(0, 2.6, 0), ut=(10, 0, 0), head=(-14, 0, 0), R=(0.55, 0.78, -0.2, 0.9),
              rw=(0, 0, 0), L=(-0.55, 0.78, -0.2, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.3), legs=STAR_AIR, air=True),
      snap=0.15, mark=["ModelSwap", "VFX_Awaken"],
      fx=[FX("flash", intensity=0.85, dur=0.35, color="core"),
          FX("hero", shape="orb", species="moon", anchor="root", dist=0, size=30, strike=0.1, dur=4.5,
             color="main", color2="second"),
          FX("pillar", anchor="feet", radius=8, height=140, dur=1.0, color="main"),
          FX("burst", anchor="root", size=6.0, count=55, dur=1.4, color="core", motif="star"),
          FX("ring", anchor="feet", radius=36, dur=1.0, width=4.0, count=3, color="accent"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.12, S(lt=(14, 0, 0), lt_p=(0, 2.8, 0), ut=(12, 0, 0), head=(-16, 0, 0), R=(0.6, 0.72, -0.25, 0.9),
              rw=(0, 0, 0), L=(-0.6, 0.72, -0.25, 0.9), lw=(0, 0, 0), feet=air(0.6, 0.2), legs=STAR_AIR, air=True),
      hold=0.5, tremble=1.0,
      fx=[FX("aura", anchor="root", size=2.0, dur=5.0, persist=True, color="main"),
          FX("burst", anchor="root", size=4.0, count=30, dur=2.0, color="second", motif="star")]),
    # down, and a full twirl to swirl the new pearl-studded cloak
    K(0.4, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(0, 0, 0), R=(0.9, 0.0, -0.3, 0.95), rw=(0, 0, 0),
             L=(-0.9, 0.0, -0.3, 0.95), lw=(0, 0, 0), feet=stand(0.6)), ease="in", mark="Land",
      fx=[FX("ring", anchor="feet", radius=14, dur=0.6, width=1.6, color="main")]),
    K(0.4, S(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ut=(2, 0, 0), R=(0.95, 0.1, -0.2, 0.95), rw=(0, 0, 0),
             L=(-0.95, 0.1, -0.2, 0.95), lw=(0, 0, 0), feet=tiptoe(0.5)), spin=360,
      fx=[FX("cyclone", anchor="root", radius=7, height=9, dur=0.7, color="main", delay=-0.3)]),
    # a deep bow, one hand across the waist, the other swept back
    K(0.35, S(lt=(-36, 0, 0), lt_p=(0, -0.5, 0), ut=(-12, 0, 0), head=(-6, 0, 0), R=(-0.35, -0.3, -0.6, 0.55),
              rw=(0, 0, 0), L=(-0.8, -0.2, 0.5, 0.95), lw=(0, 0, 0), feet=lunge("L", 0.9)), ease="inout", hold=0.6),
    # back up into the sling stance
    K(0.4, SLING, ease="inout", hold=0.5,
      fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.8, color="core", motif="star")]),
], notes="Kneeling with cupped pearls; rises as pebbles orbit; flings the pearls skyward (ModelSwap); twirl; bow.")

KIT = Kit("Hansel and Gretel", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
