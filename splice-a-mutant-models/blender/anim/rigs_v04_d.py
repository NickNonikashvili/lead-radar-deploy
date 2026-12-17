"""Walk rigs for the v0.4 bodies, batch D (see rigs.py for the bone spec).

Bodies: sam/bodies_v04_d.py (Orbweaver, Skyserpent, Moonbear, Singularity, Quasar, Chronowyrm, Worldroot, Null).
Found by rigbuild.AUTO, so not declared here: the Orbweaver's eight _seg_leg legs, the leg() / _leg() legs of the
Moonbear, Quasar, Chronowyrm and Worldroot, the Chronowyrm's _dragon_wing wings and the Null's six
_kraken_tentacle tendrils (Tent1..6).
The Skyserpent's body is built as four overlapping tube pieces (neck, then three tail lengths), chained
Body -> Tail1 -> Tail2 -> Tail3 so the swim waves down it.
"""
from rigs import rig, B, P

WALK_TWEAKS = {            # per-body overrides of walks.FAMILY params (T, A, lift, arm, tail, wing, speed ...)
    "Orbweaver": dict(T=0.5, A=15, lift=0.15, bob=0.012, roll=0.8, head=1.2, tail=4, wing=4),
    "Skyserpent": dict(T=2.4, bob=0.1, pitch=2.5, tail=6, tail_axis="yaw", fin=12, wing=8, speed=2.6),  # S-slither
    "Moonbear": dict(T=1.05, A=22, lift=0.12, bob=0.06, roll=4.5, body_yaw=4.0, head=2.5, head_yaw=-4, tail=6),
    "Singularity": dict(T=2.8, bob=0.14, lean=3.5, roll=1.2, arm=9, head=3.0, tail=12, wing=10, speed=1.9),
    "Quasar": dict(T=0.86, A=24, lift=0.1, bob=0.018, roll=1.0, pitch=0.5, head=1.2, head_yaw=-3.5, tail=12),
    "Chronowyrm": dict(T=0.92, A=22, lift=0.1, bob=0.022, roll=1.0, pitch=0.4, head=1.6, head_yaw=-2, tail=8,
                       wing=4),
    "Worldroot": dict(T=1.25, A=18, lift=0.07, bob=0.05, roll=3.0, body_yaw=3.5, head=1.5, head_yaw=-3, arm=16,
                      tail=6),
    "Null": dict(T=1.6, bob=0.12, lean=2.0, roll=3.0, head=3.0, wing=10, tent=14, tent_pitch=8, step="constant",
                 keys=10, speed=2.8),
}

# ---------------------------------------------------------------- Celestial
rig("Orbweaver", "arach8", [
    B("Body", "Root", (0, -0.62, 1.55), P((0, -0.3, 1.62), (0, -0.9, 1.62)), sec=["# silver plates"]),
    B("Head", "Body", (0, -1.05, 1.6), P((0, -1.18, 1.6), (0, -1.0, 2.0)), tags=("head",),
      sec=["# eye cluster", "# chelicerae"]),
    B("Abdomen", "Body", (0, -0.05, 1.8), P((0, 0.3, 2.0), (0, 1.2, 2.4)),
      sec=["# pedicel", "# constellations", "# crescent moon"]),
    B("Tail", "Abdomen", (0, 1.6, 1.9), sec=["# ring of glowing web"], tags=("tail",)),
])

rig("Skyserpent", "swim", [
    B("Body", "Root", (0.0, -0.3, 1.5), P((-0.66, -1.16, 2.9), (-0.44, -0.82, 2.42), (-0.16, -0.5, 1.76),
                                         (0.06, -0.12, 1.36))),
    B("Head", "Body", (-0.66, -1.16, 2.9), P((-0.68, -1.52, 3.04), (-0.68, -2.4, 2.9)), tags=("head",),
      sec=["# head:", "# open jaw", "# glowing eyes", "# long whiskers", "# cheek frills", "# cloud mane"]),
    B("Arm", "Body", None, sec=["# two small clawed arms"], mirror=True, near=False, tags=("arm",)),
    B("Tail1", "Body", (0.06, -0.12, 1.36), P((0.06, -0.12, 1.36), (0.32, 0.12, 1.5), (0.52, 0.24, 2.14)),
      tags=("tail",)),
    B("Tail2", "Tail1", (0.52, 0.24, 2.14), P((0.52, 0.24, 2.14), (0.9, 0.48, 2.64), (1.28, 0.82, 2.48)),
      tags=("tail",)),
    B("Tail3", "Tail2", (1.28, 0.82, 2.48), P((1.28, 0.82, 2.48), (1.44, 1.14, 1.92), (1.34, 1.3, 1.44),
                                             (1.1, 1.2, 1.2)), tags=("tail",)),
], root_sec=["# a cloud bank on the ground"])

rig("Moonbear", "ape", [
    B("Body", "Root", (0, 0.25, 1.25), [[(0, 0.3, 1.25), (0, 0.02, 2.1), (0, -0.3, 2.45)],
                                        [(-1.0, -0.1, 2.7), (-0.45, -0.1, 2.85)],
                                        [(1.0, -0.1, 2.7), (0.45, -0.1, 2.85)]]),
    B("Head", "Body", (0, -0.55, 2.55), P((0, -0.86, 2.72), (0, -1.5, 2.62)), tags=("head",),
      sec=["# muzzle", "# glowing eyes", "# round ears"]),
    B("Arm", "Body", (1.0, -0.14, 2.24), sec=["# long heavy arms"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", (0, 0.88, 1.3), sec=["# short tail tuft"], tags=("tail",)),
])

# ---------------------------------------------------------------- Cosmic
rig("Singularity", "float", [
    B("Body", "Root", (0, 0.2, 2.1), [[(0, 0.36, 1.8), (0, 0.3, 2.9)],
                                      [(-0.85, 0.24, 2.84), (-0.45, 0.28, 2.86)],
                                      [(0.85, 0.24, 2.84), (0.45, 0.28, 2.86)]]),
    B("Head", "Body", (0, 0.1, 2.9), [[(0, 0.02, 3.2), (0, -0.4, 3.15)], [(-0.38, 0.02, 3.15), (0.38, 0.02, 3.15)]],
      tags=("head",), sec=["# one-eyed mask"]),
    B("Arm", "Body", (0.9, 0.22, 2.7), P((0.9, 0.22, 2.7), (1.42, 0.12, 2.32), (1.5, -0.42, 2.02)),
      sec=["# two long arms"], mirror=True, near=False, tags=("arm",)),
    B("HandL", "ArmL", (1.5, -0.42, 2.02), P((1.5, -0.42, 2.02), (1.62, -0.95, 1.85)),
      sec=["# two long arms"], near=False, tags=("arm",)),
    B("HandR", "ArmR", (-1.5, -0.42, 2.02), P((-1.5, -0.42, 2.02), (-1.62, -0.95, 1.85)),
      sec=["# two long arms"], near=False, tags=("arm",)),
    B("Grab", "Body", (0, 0.3, 1.66), P((0, 0.3, 1.66), (0, 0.14, 1.2), (0, -0.28, 0.92)),
      sec=["# third arm hanging"], near=False, tags=("arm",)),
    B("Grip", "Grab", (0, -0.28, 0.92), P((0, -0.28, 0.92), (0, -0.5, 0.8), (0, -0.75, 0.45)),
      sec=["# third arm hanging"], near=False, tags=("arm",)),
    B("Tail", "Body", (0.42, 0.5, 1.72),
      P((0.42, 0.5, 1.72), (0.59, 0.7, 1.32), (0.71, 0.92, 0.92), (0.63, 1.0, 0.62)),
      sec=["# nebula wisps"], mirror=True, near=False, tags=("tail",)),
    B("TailM", "Body", (0, 0.72, 1.72), P((0, 0.72, 1.72), (0, 0.92, 1.32), (0, 1.14, 0.92), (0, 1.22, 0.42)),
      sec=["# nebula wisps"], near=False, tags=("tail",), bias=0.3),
], root_sec=["# gravity well"])
# The three nebula wisps are TailL / TailM / TailR (staggered sway); the bias keeps the Tail traits on TailM.
# Body's shoulder lines and Head's line across the hood keep shoulder traits on Body and neck bolts on Head.

rig("Quasar", "quad", [
    B("Body", "Root", (0, 0.1, 1.9), [[(0, -0.5, 1.9), (0, 0.7, 1.95)], [(0, -0.45, 2.45), (0, 0.75, 2.5)],
                                      [(0, -0.85, 1.55), (0, -0.95, 1.95)]]),
    B("Head", "Body", (0, -0.7, 2.15), P((0, -0.98, 2.58), (0, -1.12, 2.66), (0, -1.62, 2.5)), tags=("head",),
      sec=["# pale muzzle", "# glowing slit eyes", "# tall ears", "# cheek ruff"]),
    B("Tail", "Body", (0, 1.0, 2.1), sec=["# short bobtail"], tags=("tail",)),
])
# Quasar / Chronowyrm: Body's second and third lines (along the top of the back, down the chest) keep the back
# and waist traits (Jetpack, RuneRing ...) off the neck, which rides the Head.

# ---------------------------------------------------------------- Eternal
rig("Chronowyrm", "quad", [
    B("Body", "Root", (0, 0.2, 1.45), [[(0, -0.5, 1.55), (0, 0.9, 1.42)], [(0, -0.45, 2.15), (0, 0.85, 2.0)],
                                       [(0, -0.9, 1.2), (0, -0.95, 1.7)]]),
    B("Head", "Body", (0, -0.62, 1.85), P((0, -0.7, 1.95), (0, -1.1, 2.25), (0, -1.5, 2.66), (0, -2.3, 2.46)),
      tags=("head",),
      sec=["# wedge snout", "# heavy brow ridges", "# cheek frills"]),
    B("Tail", "Body", (0, 1.12, 1.5), sec=["# long dragon tail"], tags=("tail",)),
])

rig("Worldroot", "march", [
    B("Body", "Root", (0, 0.2, 1.35), P((0, 0.2, 1.38), (0, 0.06, 2.22), (0, 0.5, 2.9))),
    B("Head", "Body", (0, -0.5, 2.6), P((0, -0.74, 2.66), (0, -1.2, 2.6)), tags=("head",),
      sec=["# face:", "# moss beard"]),
    B("Arm", "Body", (0.98, -0.02, 2.56), sec=["# long branch arms"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", (0, 0.62, 1.38), sec=["# a trailing root"], tags=("tail",)),
])

# ---------------------------------------------------------------- tier 12
rig("Null", "float", [
    B("Body", "Root", (0, 0.0, 2.55), P((0, 0.0, 1.9), (0, 0.0, 3.2))),
    B("Head", "Body", (0, 0.0, 3.35), P((0, 0.0, 3.45)), near=False, tags=("head",)),
], root_sec=["# a square pixel ring and a black shadow"])
# The Null is one cube: Head is a holder for the head traits (and the glitch shards on top).
