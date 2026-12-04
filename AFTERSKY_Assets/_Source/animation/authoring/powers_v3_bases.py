"""AFTERSKY v3 power animations: the BASE ANIMATIONS, one per animation type.

Every constellation ability (and each kit's M1 string and Awakening) is assigned exactly one of these types by
powers_v3_build.py and derived from it. A base = named key poses (S specs, character space: X right, Y up,
-Z forward) + beats for the tap clip, the pose its hold/charge loop trembles in, and where the release starts.

Beat roles scale with the ability: windup (grade + tier), hold (tier, beams hold longer), snap (the near-instant
release), recover. Markers follow FORMAT.md (Release, HitStart/HitEnd, Teleport, ModelSwap, IFrame*, Parry*, VFX_*).
"""
from powers_v3_lib import S, B, REST

LIN = ("Linear", "In")
IO = ("Cubic", "InOut")
OUT = ("Cubic", "Out")

BASES = {}


def base(id_, title, desc, poses, tap, charge=None, flags=None, release_at=None, use=""):
    BASES[id_] = dict(id=id_, title=title, desc=desc, poses=poses, tap=tap, charge=charge, flags=flags or {},
                      release_at=release_at, use=use)


# ------------------------------------------------------------------------------------------------ 1
base("PALM_BLAST", "Palm Blast",
     "Coil the striking hand back at the hip, guide hand forward, then snap the palm out at full reach with the "
     "whole torso. The classic one-hand power shot.",
     dict(
         READY=S(lt=(0, -18, 0), ut=(4, -26, 0), lt_p=(0, -0.5, 0), R=(0.35, -0.15, 0.95, 0.55),
                 L=(-0.1, 0.05, -1, 0.85), feet={"R": (0.85, 0.55, 0), "L": (-0.75, -0.65, 0)}, aim=(0.1, 0.1, -1)),
         ACT=S(act=True, lt=(-6, 16, 0), ut=(-10, 22, 0), lt_p=(0, -0.6, 0), R=(0.02, 0.06, -1, 1.0), rw=(-60, 0, 0),
               L=(-0.35, -0.15, 0.7, 0.55), feet={"R": (0.85, 0.6, 0), "L": (-0.75, -0.7, 0)}, aim=(0, 0, -1)),
         FOLLOW=S(lt=(-3, 8, 0), ut=(-4, 10, 0), lt_p=(0, -0.35, 0), R=(0.1, -0.3, -0.9, 0.8),
                  L=(-0.3, -0.6, 0.3, 0.8), feet={"R": (0.8, 0.45, 0), "L": (-0.72, -0.55, 0)}),
     ),
     [B("READY", 0.13, "windup", m=["VFX_Windup"]), B("READY", 0.07, "hold", ease=LIN, shake=1.6),
      B("ACT", 0.06, "snap", m=["Release", "SFX_Cast"], overshoot=0.12, hitstop=True),
      B("ACT", 0.24, "hold", ease=LIN, shake=0.8), B("FOLLOW", 0.13, "recover", ease=IO)],
     charge="READY", flags={"projectile": True}, use="one-hand shots: bolts, darts, flicks, notes, seeds")

# ------------------------------------------------------------------------------------------------ 2
base("TWIN_BEAM", "Twin-Hand Beam",
     "Both hands cupped at the back hip, then thrust forward together in a wide, low stance and HELD while the "
     "beam or torrent pours out. The long hold trembles.",
     dict(
         READY=S(lt=(0, -22, 0), ut=(2, -34, 0), lt_p=(0, -0.6, 0), R=(0.55, -0.45, 0.45, 0.55),
                 L=(0.75, -0.35, 0.05, 0.72), feet={"R": (0.95, 0.5, 0), "L": (-0.9, -0.55, 0)}, one_hand=True),
         ACT=S(act=True, lt=(-8, 8, 0), ut=(-12, 10, 0), lt_p=(0, -0.75, 0), R=(-0.08, 0.05, -1, 1.0), rw=(-65, 0, 0),
               L=(0.08, 0.05, -1, 1.0), lw=(-65, 0, 0), feet={"R": (1.0, 0.75, 0), "L": (-0.95, -0.7, 0)},
               aim=(0, 0, -1), one_hand=True),
         FOLLOW=S(lt=(-4, 4, 0), ut=(-5, 5, 0), lt_p=(0, -0.45, 0), R=(0.1, -0.35, -0.9, 0.85),
                  L=(-0.1, -0.35, -0.9, 0.85), feet={"R": (0.9, 0.6, 0), "L": (-0.85, -0.6, 0)}, one_hand=True),
     ),
     [B("READY", 0.16, "windup", m=["VFX_Windup"]), B("READY", 0.12, "hold", ease=LIN, shake=2.0),
      B("ACT", 0.07, "snap", m=["Release", "SFX_Beam"], overshoot=0.1, hitstop=True),
      B("ACT", 0.25, "hold", ease=LIN, shake=1.3), B("ACT", 0.25, "hold", ease=LIN, shake=1.3),
      B("FOLLOW", 0.15, "recover", ease=IO)],
     charge="READY", flags={"projectile": True}, use="beams, breaths, torrents, lines of force")

# ------------------------------------------------------------------------------------------------ 3
base("HURL_OVERHEAD", "Overhead Hurl",
     "Lean back with the throwing arm cocked high behind the head and the other arm sighting the target, then "
     "whip the whole body through and follow through low across the body.",
     dict(
         READY=S(lt=(6, -20, 0), ut=(10, -28, 0), lt_p=(0, -0.35, 0), R=(0.45, 0.75, 0.7, 0.85), aim=(0.1, 0.35, -1),
                 L=(-0.05, 0.3, -1, 0.95), feet={"R": (0.85, 0.7, 0), "L": (-0.7, -0.8, 0)}, one_hand=True),
         ACT=S(act=True, lt=(-14, 18, 0), ut=(-20, 26, 0), lt_p=(0, -0.55, 0), R=(-0.25, -0.35, -1, 0.95),
               aim=(0, -0.3, -1), L=(-0.45, -0.6, 0.45, 0.6), feet={"R": (0.85, 0.7, 0), "L": (-0.7, -0.85, 0)},
               one_hand=True),
         FOLLOW=S(lt=(-6, 8, 0), ut=(-8, 10, 0), lt_p=(0, -0.35, 0), R=(0.0, -0.7, -0.6, 0.9),
                  L=(-0.3, -0.8, 0.2, 0.85), feet={"R": (0.8, 0.55, 0), "L": (-0.7, -0.65, 0)}, one_hand=True),
     ),
     [B("READY", 0.15, "windup", m=["VFX_Windup"]), B("READY", 0.08, "hold", ease=LIN, shake=1.4),
      B("ACT", 0.07, "snap", m=["Release", "SFX_Throw"], overshoot=0.14, hitstop=True),
      B("ACT", 0.18, "hold", ease=LIN, shake=0.6), B("FOLLOW", 0.14, "recover", ease=IO)],
     charge="READY", flags={"projectile": True}, use="thrown objects: spears, kegs, nuggets, slippers, mountains")

# ------------------------------------------------------------------------------------------------ 4
base("SWEEP_ARC", "Sweeping Arc",
     "Coil the torso with the striking arm (or weapon) wrapped across the body, then unwind into a wide flat "
     "sweep that ends fully extended on the other side.",
     dict(
         READY=S(lt=(0, 26, 0), ut=(4, 36, 0), lt_p=(0, -0.5, 0), R=(-0.85, 0.05, -0.35, 0.8), aim=(-0.55, 0.1, 0.85),
                 L=(-0.55, -0.45, 0.55, 0.75), feet={"R": (0.9, 0.45, 0), "L": (-0.85, -0.5, 0)}),
         ACT=S(act=True, lt=(-4, -30, 0), ut=(-6, -40, 0), lt_p=(0, -0.65, 0), R=(0.95, 0.0, -0.3, 1.0),
               aim=(0.75, 0.0, -0.65), L=(-0.75, 0.15, -0.4, 0.85), feet={"R": (0.9, 0.5, 0), "L": (-0.85, -0.55, 0)}),
         FOLLOW=S(lt=(-2, -16, 0), ut=(-3, -18, 0), lt_p=(0, -0.4, 0), R=(0.6, -0.6, 0.3, 0.9), aim=(0.5, -0.5, -0.6),
                  L=(-0.4, -0.7, 0.2, 0.85), feet={"R": (0.85, 0.4, 0), "L": (-0.8, -0.45, 0)}),
     ),
     [B("READY", 0.13, "windup", m=["VFX_Windup"]), B("READY", 0.06, "hold", ease=LIN, shake=1.2),
      B("ACT", 0.07, "snap", m=["HitStart", "SFX_Swing"], overshoot=0.15, hitstop=True),
      B("ACT", 0.2, "hold", ease=LIN, shake=0.6, m=["HitEnd"]), B("FOLLOW", 0.13, "recover", ease=IO)],
     charge="READY", flags={"damaging": True}, use="cones, arcs, cuts and sweeps in front")

# ------------------------------------------------------------------------------------------------ 5
base("RISING_LAUNCH", "Rising Launcher",
     "Sink into a deep crouch with the arm low behind, then explode upward into a straight-up strike with a hop. "
     "The combo-starter launcher.",
     dict(
         READY=S(lt=(-16, -10, 0), ut=(-14, -14, 0), lt_p=(0, -0.95, 0), R=(0.35, -0.85, 0.4, 0.95),
                 aim=(0.2, -0.4, -0.9), L=(-0.25, -0.1, -0.95, 0.75), feet={"R": (0.8, 0.45, 0), "L": (-0.7, -0.5, 0)}),
         ACT=S(act=True, air=True, air_ok=False, lt=(8, 8, 0), ut=(10, 10, 0), lt_p=(0, 0.55, 0),
               R=(0.08, 1, -0.18, 1.0), aim=(0.05, 1, -0.25), L=(-0.5, -0.65, 0.3, 0.8),
               feet={"R": (0.65, 0.25, 0.35, -25), "L": (-0.65, -0.1, 0.2, -20)}),
         FOLLOW=S(lt=(-4, 0, 0), ut=(-2, 2, 0), lt_p=(0, -0.45, 0), R=(0.3, -0.4, -0.8, 0.85),
                  L=(-0.3, -0.6, 0.1, 0.85), feet={"R": (0.75, 0.3, 0), "L": (-0.7, -0.3, 0)}),
     ),
     [B("READY", 0.14, "windup", m=["VFX_Windup"]), B("READY", 0.06, "hold", ease=LIN, shake=1.4),
      B("ACT", 0.08, "snap", m=["HitStart", "SFX_Launch"], overshoot=0.1, hitstop=True),
      B("ACT", 0.16, "hold", ease=LIN, m=["HitEnd"]), B("FOLLOW", 0.14, "recover", ease=("Cubic", "In"))],
     charge="READY", flags={"damaging": True}, use="launchers: things that erupt under a target and flip it up")

# ------------------------------------------------------------------------------------------------ 6
base("LUNGE_DASH", "Lunge Dash",
     "Drop low and lean in, then fire into a deep front lunge with the strike fully extended (in place: gameplay "
     "moves the body). Held through the dash, then a quick recovery.",
     dict(
         READY=S(lt=(-14, -12, 0), ut=(-10, -16, 0), lt_p=(0, -0.7, 0), R=(0.4, -0.35, 0.85, 0.75), aim=(0.3, 0, -1),
                 L=(-0.15, 0.05, -1, 0.7), feet={"R": (0.7, 0.8, 0), "L": (-0.65, -0.55, 0)}),
         ACT=S(act=True, air_ok=False, lt=(-22, 10, 0), ut=(-14, 12, 0), lt_p=(0, -1.0, 0), R=(0.0, 0.0, -1, 1.0),
               aim=(0, 0, -1), L=(-0.45, -0.3, 0.8, 0.7), feet={"R": (0.75, 1.45, 0, 30), "L": (-0.7, -1.35, 0)}),
         FOLLOW=S(lt=(-10, 4, 0), ut=(-6, 6, 0), lt_p=(0, -0.6, 0), R=(0.2, -0.4, -0.85, 0.85),
                  L=(-0.3, -0.6, 0.3, 0.8), feet={"R": (0.7, 0.9, 0), "L": (-0.7, -0.8, 0)}),
     ),
     [B("READY", 0.12, "windup", m=["VFX_Windup"]), B("READY", 0.05, "hold", ease=LIN, shake=1.2),
      B("ACT", 0.07, "snap", m=["HitStart", "SFX_Dash"], overshoot=0.08),
      B("ACT", 0.3, "hold", ease=LIN, shake=0.5, m=["HitEnd"]), B("FOLLOW", 0.14, "recover", ease=IO)],
     charge="READY", flags={"damaging": True}, use="dashes, charges, lunges, darts")

# ------------------------------------------------------------------------------------------------ 7
base("LEAP_SLAM", "Leap and Slam",
     "Crouch, spring up with both arms (or the weapon) high overhead and the legs tucked, hang for a beat, then "
     "crash down into a low two-handed slam.",
     dict(
         CROUCH=S(lt=(-18, 0, 0), ut=(-12, 0, 0), lt_p=(0, -1.0, 0), R=(0.4, -0.7, 0.6, 0.9), L=(-0.4, -0.7, 0.6, 0.9),
                  feet={"R": (0.75, 0.15, 0), "L": (-0.75, -0.15, 0)}, aim=(0.2, 0, -1)),
         AIR=S(air=True, lt=(6, 0, 0), ut=(8, 0, 0), lt_p=(0, 1.7, 0), R=(0.25, 1, 0.15, 1.0), aim=(0, 0.55, 0.85),
               L=(-0.25, 1, 0.15, 1.0), feet={"R": (0.6, -0.3, 1.3, -30), "L": (-0.6, 0.2, 1.0, -30)}),
         IMPACT=S(lt=(-30, 0, 0), ut=(-22, 0, 0), lt_p=(0, -1.1, 0), R=(0.2, -0.75, -0.65, 1.0), aim=(0, -0.6, -0.8),
                  L=(-0.2, -0.75, -0.65, 1.0), feet={"R": (0.85, 0.55, 0), "L": (-0.8, -0.5, 0)}),
         FOLLOW=S(lt=(-12, 0, 0), ut=(-8, 0, 0), lt_p=(0, -0.6, 0), R=(0.35, -0.8, -0.3, 0.9), L=(-0.35, -0.8, -0.3, 0.9),
                  feet={"R": (0.8, 0.4, 0), "L": (-0.75, -0.4, 0)}),
     ),
     [B("CROUCH", 0.14, "windup", m=["VFX_Windup"]), B("AIR", 0.17, "move", ease=OUT, m=["SFX_Jump"]),
      B("AIR", 0.12, "hold", ease=LIN, shake=1.0),
      B("IMPACT", 0.08, "snap", ease=("Cubic", "In"), m=["HitStart", "VFX_Impact"], overshoot=0.1, hitstop=True),
      B("IMPACT", 0.2, "hold", ease=LIN, shake=1.0, m=["HitEnd"]), B("FOLLOW", 0.15, "recover", ease=IO)],
     charge="CROUCH", release_at=1, flags={"damaging": True}, use="jumps, drop-downs, divebombs, stomps from above")

# ------------------------------------------------------------------------------------------------ 8
base("GROUND_POUND", "Ground Pound",
     "Raise a knee high with both arms up, then stomp into a wide sumo squat and drive both fists (or the weapon) "
     "into the ground: the shockwave rolls out around the body.",
     dict(
         READY=S(lt=(8, 0, 0), ut=(10, 8, 0), lt_p=(0, -0.1, 0), R=(0.6, 0.8, 0.05, 0.95), aim=(0.2, 1, 0.3),
                 L=(-0.6, 0.8, 0.05, 0.95), feet={"R": (0.6, -0.25, 1.0, -10), "L": (-0.6, 0.0, 0)}),
         IMPACT=S(lt=(-12, 0, 0), ut=(-14, 0, 0), lt_p=(0, -1.0, 0), R=(0.55, -0.8, -0.25, 1.0), aim=(0.1, -0.7, -0.7),
                  L=(-0.55, -0.8, -0.25, 1.0), feet={"R": (1.15, 0.05, 0), "L": (-1.15, -0.05, 0)}),
         FOLLOW=S(lt=(-6, 0, 0), ut=(-4, 0, 0), lt_p=(0, -0.6, 0), R=(0.5, -0.85, 0, 0.9), L=(-0.5, -0.85, 0, 0.9),
                  feet={"R": (1.0, 0.0, 0), "L": (-1.0, 0.0, 0)}),
     ),
     [B("READY", 0.16, "windup", m=["VFX_Windup"]), B("READY", 0.08, "hold", ease=LIN, shake=1.6),
      B("IMPACT", 0.07, "snap", ease=("Cubic", "In"), m=["HitStart", "VFX_Impact"], overshoot=0.12, hitstop=True),
      B("IMPACT", 0.22, "hold", ease=LIN, shake=1.4, m=["HitEnd"]), B("FOLLOW", 0.15, "recover", ease=IO)],
     charge="READY", flags={"damaging": True}, use="quakes, slams into the ground, shockwave rings around the body")

# ------------------------------------------------------------------------------------------------ 9
_SPIN = S(lt=(0, 0, 0), ut=(-4, 0, 0), lt_p=(0, -0.5, 0), R=(1, 0.1, 0.05, 1.0), aim=(0.6, 0, -0.8),
          L=(-1, 0.1, 0.05, 1.0), feet={"R": (0.7, 0.0, 0.25), "L": (-0.45, 0.0, 0)})
base("CYCLONE_SPIN", "Cyclone Spin",
     "Coil, then whip two full turns with the arms (or weapon) flung out flat, and stop dead in a wide finishing "
     "pose. Rings and whirls around the body.",
     dict(
         READY=S(lt=(0, -30, 0), ut=(4, -40, 0), lt_p=(0, -0.6, 0), R=(-0.6, -0.1, -0.5, 0.6), aim=(-0.5, 0, 0.8),
                 L=(0.4, -0.3, -0.6, 0.55), feet={"R": (0.85, 0.3, 0), "L": (-0.85, -0.3, 0)}),
         SPIN=_SPIN,
         END=S(lt=(-6, 0, 0), ut=(-8, -10, 0), lt_p=(0, -0.7, 0), R=(0.9, -0.2, -0.35, 1.0), aim=(0.7, -0.1, -0.7),
               L=(-0.85, -0.2, 0.3, 0.9), feet={"R": (0.95, 0.35, 0), "L": (-0.95, -0.35, 0)}),
     ),
     [B("READY", 0.13, "windup", m=["VFX_Windup"]), B("READY", 0.05, "hold", ease=LIN, shake=1.2),
      B("SPIN", 0.07, "snap", ease=LIN, spin=120, m=["HitStart", "SFX_Whirl"]), B("SPIN", 0.07, "move", ease=LIN, spin=240),
      B("SPIN", 0.07, "move", ease=LIN, spin=360), B("SPIN", 0.07, "move", ease=LIN, spin=480),
      B("SPIN", 0.07, "move", ease=LIN, spin=600), B("END", 0.08, "snap", ease=OUT, spin=720, hitstop=True),
      B("END", 0.18, "hold", ease=LIN, spin=720, shake=0.8, m=["HitEnd"])],
     charge="READY", flags={"damaging": True}, use="whirls, spins, rings that burst out around the body")

# ------------------------------------------------------------------------------------------------ 10
base("GRAB_HAUL", "Grab and Haul",
     "Wind back, shoot the open hand out to full reach, clench, yank the catch back past the shoulder, then hurl "
     "it forward.",
     dict(
         WIND=S(lt=(4, -16, 0), ut=(6, -22, 0), lt_p=(0, -0.45, 0), R=(0.45, 0.2, 0.75, 0.7), L=(-0.15, 0.05, -1, 0.8),
                feet={"R": (0.75, 0.6, 0), "L": (-0.7, -0.65, 0)}, one_hand=True),
         REACH=S(act=True, lt=(-14, 10, 0), ut=(-12, 14, 0), lt_p=(0, -0.55, 0), R=(0.02, 0.08, -1, 1.0), rw=(-50, 0, 0),
                 L=(-0.35, -0.2, -0.75, 0.8), feet={"R": (0.75, 0.7, 0), "L": (-0.7, -0.75, 0)}, one_hand=True),
         HAUL=S(lt=(10, -20, 0), ut=(12, -30, 0), lt_p=(0, -0.6, 0), R=(0.45, 0.15, 0.55, 0.55),
                L=(-0.15, 0.0, -0.95, 0.9), feet={"R": (0.85, 0.75, 0), "L": (-0.7, -0.6, 0)}, one_hand=True),
         THROW=S(lt=(-12, 18, 0), ut=(-16, 24, 0), lt_p=(0, -0.5, 0), R=(-0.2, -0.3, -1, 0.95),
                 L=(-0.45, -0.55, 0.5, 0.6), feet={"R": (0.8, 0.65, 0), "L": (-0.7, -0.75, 0)}, one_hand=True),
     ),
     [B("WIND", 0.12, "windup", m=["VFX_Windup"]), B("REACH", 0.07, "snap", m=["HitStart", "VFX_Grab"], overshoot=0.08),
      B("REACH", 0.1, "hold", ease=LIN, m=["HitEnd"]), B("HAUL", 0.14, "move", ease=OUT, shake=1.2),
      B("HAUL", 0.12, "hold", ease=LIN, shake=1.6), B("THROW", 0.07, "snap", m=["Release", "SFX_Throw"], overshoot=0.1),
      B("THROW", 0.14, "hold", ease=LIN), ],
     charge="WIND", flags={"damaging": True}, use="grabs, pulls, hooks, tethers, swallows")

# ------------------------------------------------------------------------------------------------ 11
base("POWER_SURGE", "Power Surge",
     "Curl in with the arms crossed and the head down while power gathers, then burst open: chest out, arms flung "
     "wide, head up, aura exploding. Buffs and self-empowerment.",
     dict(
         GATHER=S(lt=(-10, 0, 0), ut=(-14, 0, 0), lt_p=(0, -0.65, 0), head=(-25, 0, 0), R=(-0.55, 0.15, -0.7, 0.45),
                  L=(0.55, 0.15, -0.7, 0.45), feet={"R": (0.75, 0.1, 0), "L": (-0.75, -0.1, 0)}, one_hand=True),
         BURST=S(act=True, lt=(8, 0, 0), ut=(12, 0, 0), lt_p=(0, 0.0, 0), head=(18, 0, 0), R=(0.85, -0.3, 0.25, 1.0),
                 L=(-0.85, -0.3, 0.25, 1.0), feet={"R": (0.9, 0.1, 0), "L": (-0.9, -0.1, 0)}, one_hand=True),
         SETTLE=S(lt=(-4, 0, 0), ut=(-2, 0, 0), lt_p=(0, -0.4, 0), R=(0.6, -0.7, 0.1, 0.85), L=(-0.6, -0.7, 0.1, 0.85),
                  feet={"R": (0.85, 0.1, 0), "L": (-0.85, -0.1, 0)}, one_hand=True),
     ),
     [B("GATHER", 0.16, "windup", m=["VFX_Windup"]), B("GATHER", 0.14, "hold", ease=LIN, shake=2.2),
      B("BURST", 0.08, "snap", m=["VFX_Aura", "SFX_PowerUp"], overshoot=0.12, hitstop=True),
      B("BURST", 0.3, "hold", ease=LIN, shake=1.2), B("SETTLE", 0.16, "recover", ease=IO)],
     charge="GATHER", use="buffs, cleanses, drinks and meals, self power-ups")

# ------------------------------------------------------------------------------------------------ 12
base("SKY_CALL", "Call from the Sky",
     "Thrust one arm straight up and look to the sky while the call goes out, then sweep it down to point at the "
     "target as the strike falls.",
     dict(
         RAISE=S(lt=(6, 0, 0), ut=(10, -10, 0), lt_p=(0, -0.25, 0), head=(30, 0, 0), R=(0.12, 1, 0.05, 1.0),
                 aim=(0, 1, 0.1), L=(-0.75, -0.45, 0.1, 0.95), feet={"R": (0.85, 0.25, 0), "L": (-0.8, -0.3, 0)},
                 one_hand=True),
         CALL=S(act=True, lt=(-10, 14, 0), ut=(-12, 18, 0), lt_p=(0, -0.55, 0), head=(-6, 0, 0), R=(0.05, -0.2, -1, 1.0),
                aim=(0, -0.3, -1), L=(-0.55, -0.35, 0.6, 0.75), feet={"R": (0.85, 0.45, 0), "L": (-0.8, -0.6, 0)},
                one_hand=True),
         FOLLOW=S(lt=(-4, 6, 0), ut=(-5, 8, 0), lt_p=(0, -0.35, 0), R=(0.2, -0.6, -0.7, 0.9), L=(-0.4, -0.7, 0.3, 0.85),
                  feet={"R": (0.8, 0.35, 0), "L": (-0.75, -0.45, 0)}, one_hand=True),
     ),
     [B("RAISE", 0.16, "windup", m=["VFX_Windup", "SFX_Call"]), B("RAISE", 0.16, "hold", ease=LIN, shake=1.6),
      B("CALL", 0.08, "snap", m=["Release"], overshoot=0.12, hitstop=True), B("CALL", 0.24, "hold", ease=LIN, shake=0.7),
      B("FOLLOW", 0.14, "recover", ease=IO)],
     charge="RAISE", flags={"projectile": True}, use="strikes that fall from above: meteors, columns, divers, rain")

# ------------------------------------------------------------------------------------------------ 13
base("EARTH_RAISE", "Raise from the Earth",
     "Sink low with both palms to the ground, then rise and lift both arms up as whatever is summoned bursts out "
     "of the ground.",
     dict(
         LOW=S(lt=(-24, 0, 0), ut=(-18, 0, 0), lt_p=(0, -1.0, 0), head=(10, 0, 0), R=(0.3, -0.75, -0.6, 1.0),
               rw=(60, 0, 0), L=(-0.3, -0.75, -0.6, 1.0), lw=(60, 0, 0), feet={"R": (0.85, 0.35, 0), "L": (-0.85, -0.2, 0)},
               one_hand=True, aim=(0, -0.8, -0.6)),
         RISE=S(act=True, lt=(8, 0, 0), ut=(10, 0, 0), lt_p=(0, -0.2, 0), head=(15, 0, 0), R=(0.35, 0.85, -0.45, 1.0),
                L=(-0.35, 0.85, -0.45, 1.0), feet={"R": (0.85, 0.35, 0), "L": (-0.85, -0.2, 0)}, one_hand=True,
                aim=(0.1, 0.8, -0.5)),
         FOLLOW=S(lt=(-2, 0, 0), ut=(0, 0, 0), lt_p=(0, -0.35, 0), R=(0.45, -0.3, -0.8, 0.9), L=(-0.45, -0.3, -0.8, 0.9),
                  feet={"R": (0.8, 0.3, 0), "L": (-0.8, -0.2, 0)}, one_hand=True),
     ),
     [B("LOW", 0.16, "windup", m=["VFX_Windup"]), B("LOW", 0.12, "hold", ease=LIN, shake=1.8),
      B("RISE", 0.09, "snap", m=["Release", "VFX_Erupt"], overshoot=0.12, hitstop=True),
      B("RISE", 0.24, "hold", ease=LIN, shake=1.0), B("FOLLOW", 0.15, "recover", ease=IO)],
     charge="LOW", flags={"projectile": True}, use="walls, towers, groves, constructs and beasts that rise from the ground")

# ------------------------------------------------------------------------------------------------ 14
base("PLANT_SIGIL", "Plant the Sigil",
     "Lift the hand (or the weapon point-down), then drop to one knee and drive it into the ground; the zone or "
     "trap spreads from the planted point while the kneel holds.",
     dict(
         LIFT=S(lt=(4, -10, 0), ut=(8, -12, 0), lt_p=(0, -0.2, 0), R=(0.25, 1, 0.0, 1.0), aim=(0.0, -0.6, -0.8),
                L=(-0.55, 0.0, -0.6, 0.8), feet={"R": (0.7, 0.3, 0), "L": (-0.7, -0.4, 0)}, one_hand=True),
         PLANT=S(act=True, air_ok=False, lt=(-18, 6, 0), ut=(-16, 8, 0), lt_p=(0, -1.15, 0), R=(0.15, -0.85, -0.5, 1.0),
                 aim=(0, -1, -0.15), rw=(70, 0, 0), L=(-0.65, 0.05, 0.4, 0.9),
                 feet={"R": (0.7, 0.95, 0, 45), "L": (-0.7, -0.75, 0)}, one_hand=True),
         RISE=S(lt=(-6, 2, 0), ut=(-4, 4, 0), lt_p=(0, -0.5, 0), R=(0.3, -0.7, -0.4, 0.9), L=(-0.45, -0.6, 0.2, 0.85),
                feet={"R": (0.7, 0.6, 0), "L": (-0.7, -0.6, 0)}, one_hand=True),
     ),
     [B("LIFT", 0.15, "windup", m=["VFX_Windup"]), B("LIFT", 0.08, "hold", ease=LIN, shake=1.0),
      B("PLANT", 0.08, "snap", ease=("Cubic", "In"), m=["Release", "VFX_Impact"], overshoot=0.08, hitstop=True),
      B("PLANT", 0.3, "hold", ease=LIN, shake=1.0), B("RISE", 0.18, "recover", ease=IO)],
     charge="PLANT", release_at=0, flags={"projectile": True},
     use="zones, domes, circles and traps planted at the feet or a marked point")

# ------------------------------------------------------------------------------------------------ 15
base("COUNTER_GUARD", "Counter Guard",
     "Snap into a crossed-arm (or weapon-up) guard at once and hold it; if it triggers, riposte with a palm or "
     "weapon strike straight out.",
     dict(
         GUARD=S(lt=(0, -10, 0), ut=(-4, -12, 0), lt_p=(0, -0.5, 0), R=(-0.35, 0.55, -0.75, 0.6), aim=(-0.8, 0.5, -0.3),
                 L=(0.35, 0.55, -0.75, 0.6), feet={"R": (0.8, 0.5, 0), "L": (-0.75, -0.5, 0)}),
         RIPOSTE=S(act=True, lt=(-10, 18, 0), ut=(-12, 22, 0), lt_p=(0, -0.65, 0), R=(0.05, 0.05, -1, 1.0),
                   rw=(-60, 0, 0), aim=(0, 0, -1), L=(-0.35, -0.25, 0.7, 0.6),
                   feet={"R": (0.85, 0.7, 0), "L": (-0.7, -0.75, 0)}),
         FOLLOW=S(lt=(-4, 8, 0), ut=(-5, 10, 0), lt_p=(0, -0.4, 0), R=(0.15, -0.4, -0.85, 0.85),
                  L=(-0.3, -0.6, 0.3, 0.8), feet={"R": (0.8, 0.5, 0), "L": (-0.72, -0.55, 0)}),
     ),
     [B("GUARD", 0.07, "snap", m=["ParryStart", "VFX_Guard"]), B("GUARD", 0.32, "hold", ease=LIN, shake=0.8,
                                                                    m=["ParryEnd"]),
      B("RIPOSTE", 0.07, "snap", m=["HitStart", "SFX_Counter"], overshoot=0.12, hitstop=True),
      B("RIPOSTE", 0.16, "hold", ease=LIN, m=["HitEnd"]), B("FOLLOW", 0.13, "recover", ease=IO)],
     charge="GUARD", release_at=2, flags={"damaging": True}, use="counters, parries, guarded windows")

# ------------------------------------------------------------------------------------------------ 16
base("FLASH_STEP", "Flash Step",
     "A sharp crouch-twist with the arms swept back (the vanish frame, i-frames, Teleport), then the reappear "
     "frame already striking.",
     dict(
         VANISH=S(lt=(-28, -20, 0), ut=(-20, -20, 0), lt_p=(0, -0.9, 0), R=(0.4, -0.45, 0.8, 0.8), aim=(0.2, -0.2, 1),
                  L=(-0.4, -0.45, 0.8, 0.8), feet={"R": (0.7, 0.4, 0), "L": (-0.7, -0.4, 0)}),
         APPEAR=S(act=True, lt=(-10, 14, 0), ut=(-8, 20, 0), lt_p=(0, -0.6, 0), R=(0.1, 0.05, -1, 1.0), aim=(0, 0, -1),
                  L=(-0.4, -0.2, 0.7, 0.6), feet={"R": (0.75, 0.65, 0), "L": (-0.7, -0.6, 0)}),
         FOLLOW=S(lt=(-4, 6, 0), ut=(-4, 8, 0), lt_p=(0, -0.4, 0), R=(0.2, -0.45, -0.8, 0.85), L=(-0.3, -0.6, 0.3, 0.8),
                  feet={"R": (0.72, 0.5, 0), "L": (-0.7, -0.5, 0)}),
     ),
     [B("VANISH", 0.08, "snap", m=["IFrameStart", "VFX_Vanish"]), B("VANISH", 0.12, "hold", ease=LIN, m=["Teleport"]),
      B("APPEAR", 0.06, "snap", m=["IFrameEnd", "HitStart", "VFX_Appear"], overshoot=0.1, hitstop=True),
      B("APPEAR", 0.16, "hold", ease=LIN, m=["HitEnd"]), B("FOLLOW", 0.13, "recover", ease=IO)],
     charge="VANISH", release_at=1, flags={"damaging": True, "dodge": True},
     use="blinks, swaps, shadow steps, dives under the ground")

# ------------------------------------------------------------------------------------------------ 17
base("TRANSFORM_BURST", "Transformation Burst",
     "Curl into a trembling ball of power, then explode into a star-shaped burst (ModelSwap) and land in the new "
     "form's wide stance.",
     dict(
         CURL=S(lt=(-24, 0, 0), ut=(-22, 0, 0), lt_p=(0, -1.0, 0), head=(-30, 0, 0), R=(-0.55, -0.15, -0.55, 0.45),
                L=(0.55, -0.15, -0.55, 0.45), feet={"R": (0.6, 0.05, 0), "L": (-0.6, -0.05, 0)}, one_hand=True),
         BURST=S(act=True, air=True, air_ok=False, lt=(12, 0, 0), ut=(14, 0, 0), lt_p=(0, 0.6, 0), head=(25, 0, 0),
                 R=(0.8, 0.6, 0.05, 1.0), L=(-0.8, 0.6, 0.05, 1.0), feet={"R": (1.0, 0.1, 0.25), "L": (-1.0, -0.1, 0.25)},
                 one_hand=True),
         FORM=S(lt=(-10, 0, 0), ut=(-8, 0, 0), lt_p=(0, -0.75, 0), R=(0.7, 0.1, -0.6, 0.85), rw=(30, 0, 0),
                L=(-0.7, 0.1, -0.6, 0.85), lw=(30, 0, 0), feet={"R": (1.0, 0.2, 0), "L": (-1.0, -0.3, 0)}, one_hand=True),
     ),
     [B("CURL", 0.2, "windup", m=["VFX_Windup"]), B("CURL", 0.22, "hold", ease=LIN, shake=3.0),
      B("BURST", 0.09, "snap", m=["ModelSwap", "VFX_Transform", "SFX_Transform"], overshoot=0.12, hitstop=True),
      B("BURST", 0.25, "hold", ease=LIN, shake=1.5), B("FORM", 0.2, "move", ease=("Cubic", "In")),
      B("FORM", 0.2, "hold", ease=LIN, shake=0.8)],
     charge="CURL", use="transformations: forms, colossi, beasts, awakened shapes")

# ------------------------------------------------------------------------------------------------ 18
base("WAR_CRY", "War Cry",
     "Lean back and inhale with the arms drawn back, then lunge the chest forward and roar, sing or blow with the "
     "arms flung wide; the held cry trembles.",
     dict(
         INHALE=S(lt=(10, 0, 0), ut=(16, 0, 0), lt_p=(0, -0.2, 0), head=(22, 0, 0), R=(0.5, -0.3, 0.8, 0.8),
                  L=(-0.5, -0.3, 0.8, 0.8), feet={"R": (0.85, 0.3, 0), "L": (-0.85, -0.3, 0)}, one_hand=True),
         ROAR=S(act=True, lt=(-12, 0, 0), ut=(-16, 0, 0), lt_p=(0, -0.6, 0), head=(-4, 0, 0), R=(0.75, 0.15, -0.6, 1.0),
                L=(-0.75, 0.15, -0.6, 1.0), feet={"R": (0.95, 0.4, 0), "L": (-0.95, -0.45, 0)}, one_hand=True),
         FOLLOW=S(lt=(-4, 0, 0), ut=(-5, 0, 0), lt_p=(0, -0.35, 0), R=(0.5, -0.6, -0.4, 0.9), L=(-0.5, -0.6, -0.4, 0.9),
                  feet={"R": (0.85, 0.3, 0), "L": (-0.85, -0.35, 0)}, one_hand=True),
     ),
     [B("INHALE", 0.18, "windup", m=["VFX_Windup"]), B("INHALE", 0.08, "hold", ease=LIN, shake=1.0),
      B("ROAR", 0.08, "snap", m=["Release", "SFX_Roar"], overshoot=0.12, hitstop=True),
      B("ROAR", 0.3, "hold", ease=LIN, shake=1.8), B("FOLLOW", 0.15, "recover", ease=IO)],
     charge="INHALE", flags={"projectile": True}, use="roars, songs, gusts, gazes, curses spoken or played")

# ------------------------------------------------------------------------------------------------ 19
base("SUMMON_COMMAND", "Summon and Command",
     "Beckon with the palm up at the shoulder and the other hand on the hip, then snap the arm out to point: the "
     "summoned ally charges where it points.",
     dict(
         BECKON=S(lt=(2, -14, 0), ut=(6, -20, 0), lt_p=(0, -0.25, 0), R=(0.6, 0.5, 0.35, 0.7), rw=(30, 0, 0),
                  aim=(0.2, 0.9, 0.2), L=(-0.65, -0.6, 0.25, 0.62), feet={"R": (0.75, 0.35, 0), "L": (-0.7, -0.35, 0)},
                  one_hand=True),
         COMMAND=S(act=True, lt=(-8, 14, 0), ut=(-10, 18, 0), lt_p=(0, -0.5, 0), R=(0.05, 0.12, -1, 1.0),
                   aim=(0, 0.1, -1), L=(-0.6, -0.6, 0.3, 0.6), feet={"R": (0.75, 0.6, 0), "L": (-0.7, -0.75, 0)},
                   one_hand=True),
         FOLLOW=S(lt=(-3, 6, 0), ut=(-4, 8, 0), lt_p=(0, -0.3, 0), R=(0.25, -0.5, -0.7, 0.9), L=(-0.5, -0.7, 0.2, 0.8),
                  feet={"R": (0.72, 0.45, 0), "L": (-0.7, -0.55, 0)}, one_hand=True),
     ),
     [B("BECKON", 0.15, "windup", m=["VFX_Windup", "SFX_Summon"]), B("BECKON", 0.12, "hold", ease=LIN, shake=1.0),
      B("COMMAND", 0.07, "snap", m=["Release"], overshoot=0.14, hitstop=True),
      B("COMMAND", 0.26, "hold", ease=LIN, shake=0.6), B("FOLLOW", 0.14, "recover", ease=IO)],
     charge="BECKON", flags={"projectile": True}, use="summoned allies, beasts and crews sent at a target")

# ------------------------------------------------------------------------------------------------ 20
_RIDE_LEGS = {"RightUpperLeg": (72, 0, 16), "RightLowerLeg": (-78, 0, 0), "RightFoot": (12, 0, 0),
              "LeftUpperLeg": (72, 0, -16), "LeftLowerLeg": (-78, 0, 0), "LeftFoot": (12, 0, 0)}
base("MOUNT_CHARGE", "Mount and Charge",
     "Hop up as the steed (chariot, sleigh, mortar, duck...) appears under you, settle into the riding seat with "
     "the reins forward and the weapon couched, then lean into the charge.",
     dict(
         HOP=S(air=True, lt=(4, 0, 0), ut=(6, 0, 0), lt_p=(0, 0.9, 0), R=(0.25, -0.2, -0.95, 0.8), aim=(0.1, 0.2, -1),
               L=(-0.25, -0.2, -0.95, 0.8), feet={"R": (1.0, 0.1, 0.8), "L": (-1.0, 0.1, 0.8)}),
         RIDE=S(air=True, lt=(-14, 0, 0), ut=(-10, 0, 0), lt_p=(0, -0.2, 0), legs=_RIDE_LEGS,
                R=(0.3, 0.45, -0.85, 0.95), aim=(0.1, 0.3, -1), L=(-0.15, -0.35, -0.9, 0.7),
                feet={"R": (0.9, -0.6, 0.6), "L": (-0.9, -0.6, 0.6)}),
         CHARGE=S(act=True, air=True, air_ok=False, lt=(-24, 0, 0), ut=(-16, 0, 0), lt_p=(0, -0.25, 0), legs=_RIDE_LEGS,
                  R=(0.15, 0.1, -1, 1.0), aim=(0, 0.05, -1), L=(-0.15, -0.4, -0.9, 0.7),
                  feet={"R": (0.9, -0.6, 0.6), "L": (-0.9, -0.6, 0.6)}),
     ),
     [B("HOP", 0.14, "windup", ease=OUT, m=["VFX_Mount", "SFX_Mount"]), B("RIDE", 0.12, "move", ease=("Cubic", "In")),
      B("CHARGE", 0.08, "snap", m=["HitStart", "SFX_Charge"], overshoot=0.08),
      B("CHARGE", 0.25, "hold", ease=LIN, shake=1.6), B("CHARGE", 0.25, "hold", ease=LIN, shake=1.6),
      B("RIDE", 0.12, "move", m=["HitEnd"]), B("HOP", 0.12, "move", ease=OUT, m=["VFX_Dismount"])],
     charge="RIDE", release_at=2, flags={"damaging": True}, use="mounted charges: horses, chariots, sleighs, mortars, barques")

# ------------------------------------------------------------------------------------------------ 21
base("ULT_ASCEND", "Ultimate: Ascend",
     "Gather low and trembling, rise into the air with the arms spread to the sky and HOLD while the ultimate "
     "builds, then thrust both hands down at the target and hang there as it lands; descend.",
     dict(
         GATHER=S(lt=(-14, 0, 0), ut=(-16, 0, 0), lt_p=(0, -0.8, 0), head=(-20, 0, 0), R=(-0.5, -0.3, -0.6, 0.45),
                  L=(0.5, -0.3, -0.6, 0.45), feet={"R": (0.75, 0.1, 0), "L": (-0.75, -0.1, 0)}, one_hand=True),
         RISE=S(air=True, lt=(6, 0, 0), ut=(10, 0, 0), lt_p=(0, 1.7, 0), head=(25, 0, 0), R=(0.8, 0.55, 0.1, 1.0),
                aim=(0.4, 1, 0), L=(-0.8, 0.55, 0.1, 1.0), feet={"R": (0.45, 0.25, 1.3, -35), "L": (-0.45, 0.05, 1.5, -35)},
                one_hand=True),
         CAST=S(air=True, lt=(-20, 0, 0), ut=(-18, 0, 0), lt_p=(0, 1.5, 0), head=(-10, 0, 0), R=(0.18, -0.45, -0.9, 1.0),
                rw=(-60, 0, 0), aim=(0, -0.5, -0.9), L=(-0.18, -0.45, -0.9, 1.0), lw=(-60, 0, 0),
                feet={"R": (0.5, 0.45, 1.1, -30), "L": (-0.5, 0.6, 1.25, -30)}, one_hand=True),
         LAND=S(lt=(-10, 0, 0), ut=(-6, 0, 0), lt_p=(0, -0.7, 0), R=(0.5, -0.8, -0.1, 0.9), L=(-0.5, -0.8, -0.1, 0.9),
                feet={"R": (0.85, 0.2, 0), "L": (-0.85, -0.2, 0)}, one_hand=True),
     ),
     [B("GATHER", 0.25, "windup", m=["VFX_Windup"]), B("GATHER", 0.2, "hold", ease=LIN, shake=3.0),
      B("RISE", 0.35, "move", ease=IO, m=["SFX_Rise"]), B("RISE", 0.3, "hold", ease=LIN, shake=2.0, m=["VFX_Gather"]),
      B("RISE", 0.25, "hold", ease=LIN, shake=2.4),
      B("CAST", 0.09, "snap", m=["Release", "VFX_Ultimate", "SFX_Ultimate"], overshoot=0.12, hitstop=True),
      B("CAST", 0.3, "hold", ease=LIN, shake=1.5), B("CAST", 0.3, "hold", ease=LIN, shake=1.5),
      B("LAND", 0.3, "move", ease=("Cubic", "In")), B("LAND", 0.12, "hold", ease=LIN)],
     charge="RISE", release_at=5, flags={"projectile": True},
     use="ultimates cast from the air: thrones, rises, somersaults, the sky opening")

# ------------------------------------------------------------------------------------------------ 22
base("ULT_GROUND", "Ultimate: Cataclysm",
     "Plant a huge stance, raise the arms (or weapon) overhead, circle them out to the sides, gather at the back "
     "hip trembling, then unload everything forward in one massive two-handed release held while the world breaks.",
     dict(
         OPEN=S(lt=(4, 0, 0), ut=(6, 0, 0), lt_p=(0, -0.75, 0), head=(20, 0, 0), R=(0.15, 1, 0.1, 1.0), aim=(0, 1, 0.2),
                L=(-0.15, 1, 0.1, 1.0), feet={"R": (1.1, 0.2, 0), "L": (-1.1, -0.2, 0)}),
         CIRCLE=S(lt=(0, 0, 0), ut=(2, 0, 0), lt_p=(0, -0.85, 0), R=(1, 0.15, 0.1, 1.0), aim=(0.7, 0.2, -0.7),
                  L=(-1, 0.15, 0.1, 1.0), feet={"R": (1.1, 0.2, 0), "L": (-1.1, -0.2, 0)}),
         GATHER=S(lt=(0, -20, 0), ut=(4, -30, 0), lt_p=(0, -0.95, 0), R=(0.55, -0.4, 0.45, 0.6), aim=(0.3, 0.6, 0.7),
                  L=(0.75, -0.3, 0.05, 0.62), feet={"R": (1.1, 0.45, 0), "L": (-1.0, -0.5, 0)}),
         BLAST=S(act=True, lt=(-18, 8, 0), ut=(-20, 10, 0), lt_p=(0, -1.05, 0), R=(-0.08, 0.0, -1, 1.0),
                 aim=(0, -0.25, -1), rw=(-65, 0, 0), L=(0.08, 0.0, -1, 1.0), lw=(-65, 0, 0),
                 feet={"R": (1.15, 0.85, 0), "L": (-1.05, -0.8, 0)}),
     ),
     [B("OPEN", 0.3, "windup", m=["VFX_Windup"]), B("CIRCLE", 0.25, "move", ease=IO, shake=2.0),
      B("GATHER", 0.25, "move", ease=IO), B("GATHER", 0.4, "hold", ease=LIN, shake=3.0, m=["VFX_Gather"]),
      B("BLAST", 0.09, "snap", m=["Release", "VFX_Ultimate", "SFX_Ultimate"], overshoot=0.14, hitstop=True),
      B("BLAST", 0.35, "hold", ease=LIN, shake=1.6), B("BLAST", 0.35, "hold", ease=LIN, shake=1.6)],
     charge="GATHER", release_at=4, flags={"projectile": True},
     use="grounded ultimates: cataclysms, fields, armies and storms unleashed from a planted stance")

# ------------------------------------------------------------------------------------------------ 23
base("AWAKEN", "Awakening",
     "Kneel with the head bowed, rise slowly with the fists clenched and trembling, then throw the head back and "
     "the arms out as the Awakening explodes (ModelSwap), and settle into the awakened stance.",
     dict(
         KNEEL=S(lt=(-20, 0, 0), ut=(-24, 0, 0), lt_p=(0, -1.15, 0), head=(-30, 0, 0), R=(0.4, -0.9, -0.2, 0.95),
                 L=(-0.55, -0.6, 0.1, 0.8), feet={"R": (0.65, 0.95, 0, 45), "L": (-0.65, -0.7, 0)}, one_hand=True),
         RISE=S(lt=(0, 0, 0), ut=(4, 0, 0), lt_p=(0, -0.35, 0), R=(0.5, -0.85, 0.05, 0.75), L=(-0.5, -0.85, 0.05, 0.75),
                feet={"R": (0.9, 0.1, 0), "L": (-0.9, -0.1, 0)}, one_hand=True),
         SCREAM=S(act=True, lt=(14, 0, 0), ut=(18, 0, 0), lt_p=(0, -0.15, 0), head=(35, 0, 0), R=(0.8, 0.25, 0.5, 1.0),
                  L=(-0.8, 0.25, 0.5, 1.0), feet={"R": (1.0, 0.1, 0), "L": (-1.0, -0.1, 0)}, one_hand=True),
         STANCE=S(lt=(-6, -12, 0), ut=(-4, -14, 0), lt_p=(0, -0.55, 0), R=(0.6, -0.2, -0.6, 0.8),
                  L=(-0.3, 0.1, -0.8, 0.8), feet={"R": (0.9, 0.45, 0), "L": (-0.8, -0.45, 0)}, one_hand=True),
     ),
     [B("KNEEL", 0.25, "windup"), B("KNEEL", 0.3, "hold", ease=LIN, shake=1.5, m=["VFX_Windup"]),
      B("RISE", 0.45, "move", ease=IO, shake=2.0),
      B("SCREAM", 0.1, "snap", m=["ModelSwap", "VFX_Awaken", "SFX_Awaken"], overshoot=0.14, hitstop=True),
      B("SCREAM", 0.3, "hold", ease=LIN, shake=2.5), B("SCREAM", 0.3, "hold", ease=LIN, shake=2.5),
      B("STANCE", 0.3, "recover", ease=IO), B("STANCE", 0.2, "hold", ease=LIN)],
     use="each kit's Awakening at Mastery 500")

# ------------------------------------------------------------------------------------------------ 24
_FEET_M1 = {"R": (0.75, 0.45, 0), "L": (-0.7, -0.5, 0)}
base("M1_STRIKE", "M1 String: Strikes",
     "The unarmed / elemental basic string: right palm jab, left cross, a spinning backfist, and a two-palm push "
     "finisher (a launching uppercut as the fifth hit when a kit has five).",
     dict(
         W1=S(lt=(0, -12, 0), ut=(0, -16, 0), lt_p=(0, -0.4, 0), R=(0.35, -0.1, 0.6, 0.55), L=(-0.2, 0.1, -0.9, 0.7),
              feet=_FEET_M1, one_hand=True),
         A1=S(act=True, lt=(-6, 12, 0), ut=(-6, 16, 0), lt_p=(0, -0.45, 0), R=(0.02, 0.1, -1, 1.0), rw=(-50, 0, 0),
              L=(-0.35, -0.1, 0.5, 0.55), feet=_FEET_M1, one_hand=True),
         W2=S(lt=(0, 12, 0), ut=(0, 16, 0), lt_p=(0, -0.4, 0), L=(-0.35, -0.1, 0.6, 0.55), R=(0.2, 0.1, -0.9, 0.7),
              feet=_FEET_M1, one_hand=True),
         A2=S(act=True, lt=(-6, -14, 0), ut=(-6, -18, 0), lt_p=(0, -0.45, 0), L=(-0.02, 0.1, -1, 1.0), lw=(-50, 0, 0),
              R=(0.35, -0.1, 0.5, 0.55), feet=_FEET_M1, one_hand=True),
         W3=S(lt=(0, 24, 0), ut=(2, 30, 0), lt_p=(0, -0.55, 0), R=(-0.6, -0.3, -0.4, 0.7), L=(-0.4, -0.4, 0.5, 0.6),
              feet=_FEET_M1, one_hand=True),
         A3=S(act=True, lt=(-4, -26, 0), ut=(-4, -34, 0), lt_p=(0, -0.55, 0), R=(0.9, 0.3, -0.35, 1.0),
              L=(-0.5, -0.2, -0.6, 0.7), feet=_FEET_M1, one_hand=True),
         W4=S(lt=(4, -16, 0), ut=(6, -24, 0), lt_p=(0, -0.55, 0), R=(0.5, -0.3, 0.5, 0.55), L=(0.7, -0.25, 0.0, 0.7),
              feet=_FEET_M1, one_hand=True),
         A4=S(act=True, lt=(-12, 6, 0), ut=(-14, 8, 0), lt_p=(0, -0.7, 0), R=(-0.05, 0.05, -1, 1.0), rw=(-60, 0, 0),
              L=(0.05, 0.05, -1, 1.0), lw=(-60, 0, 0), feet={"R": (0.9, 0.75, 0), "L": (-0.8, -0.75, 0)}, one_hand=True),
         W5=S(lt=(-16, -10, 0), ut=(-14, -14, 0), lt_p=(0, -0.9, 0), R=(0.35, -0.85, 0.4, 0.95), L=(-0.25, -0.1, -0.95, 0.75),
              feet=_FEET_M1, one_hand=True),
         A5=S(act=True, lt=(6, 8, 0), ut=(8, 10, 0), lt_p=(0, -0.1, 0), R=(0.08, 1, -0.18, 1.0), L=(-0.5, -0.65, 0.3, 0.8),
              feet=_FEET_M1, one_hand=True),
     ),
     [], use="every kit's M1 string when it has no weapon")

# ------------------------------------------------------------------------------------------------ 25
base("M1_WEAPON", "M1 String: Weapon",
     "The armed basic string: a diagonal cut from over the left shoulder, a rising backhand, a lunging thrust, and an "
     "overhead slam finisher (a wide spin-cut as the fifth hit).",
     dict(
         W1=S(lt=(0, 18, 0), ut=(2, 24, 0), lt_p=(0, -0.4, 0), R=(-0.35, 0.75, 0.2, 0.75), aim=(-0.3, 0.6, 0.75),
              L=(-0.4, -0.3, -0.6, 0.7), feet=_FEET_M1),
         A1=S(act=True, lt=(-8, -16, 0), ut=(-10, -22, 0), lt_p=(0, -0.5, 0), R=(0.6, -0.45, -0.6, 1.0),
              aim=(0.55, -0.55, -0.6), L=(-0.5, -0.2, 0.3, 0.7), feet=_FEET_M1),
         W2=S(lt=(0, -20, 0), ut=(0, -28, 0), lt_p=(0, -0.45, 0), R=(0.75, -0.4, -0.35, 0.85), aim=(0.7, -0.5, 0.3),
              L=(-0.4, -0.3, -0.6, 0.7), feet=_FEET_M1),
         A2=S(act=True, lt=(-6, 18, 0), ut=(-6, 24, 0), lt_p=(0, -0.5, 0), R=(-0.6, 0.5, -0.55, 1.0), aim=(-0.6, 0.6, -0.5),
              L=(-0.5, -0.4, 0.4, 0.7), feet=_FEET_M1),
         W3=S(lt=(0, -14, 0), ut=(0, -18, 0), lt_p=(0, -0.5, 0), R=(0.3, -0.1, 0.8, 0.55), aim=(0, 0, -1),
              L=(-0.2, 0.0, -0.9, 0.7), feet=_FEET_M1),
         A3=S(act=True, lt=(-14, 10, 0), ut=(-10, 12, 0), lt_p=(0, -0.85, 0), R=(0, 0, -1, 1.0), aim=(0, 0, -1),
              L=(-0.45, -0.3, 0.7, 0.7), feet={"R": (0.75, 1.0, 0), "L": (-0.7, -1.0, 0)}),
         W4=S(lt=(8, 0, 0), ut=(10, 0, 0), lt_p=(0, -0.3, 0), R=(0.15, 1, 0.25, 1.0), aim=(0, 0.7, 0.7),
              L=(-0.15, 1, 0.25, 1.0), feet=_FEET_M1),
         A4=S(act=True, lt=(-22, 0, 0), ut=(-18, 0, 0), lt_p=(0, -0.95, 0), R=(0.1, -0.6, -0.8, 1.0),
              aim=(0, -0.55, -0.85), L=(-0.1, -0.6, -0.8, 1.0), feet={"R": (0.85, 0.6, 0), "L": (-0.8, -0.6, 0)}),
         W5=S(lt=(0, 26, 0), ut=(4, 36, 0), lt_p=(0, -0.5, 0), R=(-0.85, 0.05, -0.35, 0.8), aim=(-0.55, 0.1, 0.85),
              L=(-0.55, -0.45, 0.55, 0.75), feet=_FEET_M1),
         A5=S(act=True, lt=(-4, -30, 0), ut=(-6, -40, 0), lt_p=(0, -0.65, 0), R=(0.95, 0.0, -0.3, 1.0),
              aim=(0.75, 0.0, -0.65), L=(-0.75, 0.15, -0.4, 0.85), feet=_FEET_M1),
     ),
     [], use="every kit's M1 string when it fights with a weapon")


def m1_beats(i, last):
    w, a = "W%d" % i, "A%d" % i
    hold = 0.16 if last else 0.1
    return [B(w, 0.11, "windup"), B(a, 0.06, "snap", m=["HitStart", "SFX_Swing"], overshoot=0.08, hitstop=last),
            B(a, hold, "hold", ease=LIN, m=["HitEnd", "ComboWindow"] if not last else ["HitEnd"])]


ORDER = ["PALM_BLAST", "TWIN_BEAM", "HURL_OVERHEAD", "SWEEP_ARC", "RISING_LAUNCH", "LUNGE_DASH", "LEAP_SLAM",
         "GROUND_POUND", "CYCLONE_SPIN", "GRAB_HAUL", "POWER_SURGE", "SKY_CALL", "EARTH_RAISE", "PLANT_SIGIL",
         "COUNTER_GUARD", "FLASH_STEP", "TRANSFORM_BURST", "WAR_CRY", "SUMMON_COMMAND", "MOUNT_CHARGE", "ULT_ASCEND",
         "ULT_GROUND", "AWAKEN", "M1_STRIKE", "M1_WEAPON"]
assert set(ORDER) == set(BASES), set(BASES) ^ set(ORDER)
