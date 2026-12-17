"""Walk rigs for the v0.4 bodies, batch C (see rigs.py for the bone spec).

Bodies: sam/bodies_v04_c.py (Thunderbird, Wyvern, Prismstag, Shardback, Glasswing, Qilin, Haloray, Sunscarab).
Helper legs (_dleg, _leg, _insect_leg) and helper wings (_feather_wing, _wing_membrane, _moth_wing) are found by
rigbuild.AUTO, so they are not declared here. The Haloray's manta wings are a custom loft: they are the Fin bones.
"""
from rigs import rig, B, P

WALK_TWEAKS = {            # per-body overrides of walks.FAMILY params (T, A, lift, arm, tail, wing, speed ...)
    "Thunderbird": dict(T=0.8, A=24, lift=0.16, bob=0.04, roll=3.0, head=4.0, head_push=0.11, tail=8, wing=7,
                        wingf=2),
    "Wyvern": dict(T=0.92, A=20, lift=0.08, bob=0.06, roll=4.0, pitch=1.5, head=4.0, tail=12, wing=12),
    "Prismstag": dict(T=0.8, A=26, lift=0.2, bob=0.03, roll=1.2, head=3.5, tail=10),
    "Shardback": dict(T=1.12, A=18, lift=0.07, bob=0.05, roll=2.5, body_yaw=3.0, head=2.5, head_yaw=-4, tail=10),
    "Glasswing": dict(T=0.6, A=20, lift=0.1, bob=0.025, roll=1.0, head=2.0, head_yaw=4, tail=6, wing=8, wingf=2,
                      arm=6),
    "Qilin": dict(T=0.6, A=28, lift=0.2, bob=0.04, roll=1.6, pitch=1.2, head=4.0, tail=18),
    "Haloray": dict(T=2.6, bob=0.1, pitch=2.0, tail=12, fin=24, wing=6, speed=2.4),
    "Sunscarab": dict(T=0.62, A=18, lift=0.08, bob=0.012, roll=0.6, head=0.6, head_yaw=1.0, tail=4, wing=5),
}

# ---------------------------------------------------------------- Mythic
rig("Thunderbird", "bird", [
    B("Body", "Root", (0, 0.15, 1.3), P((0, 0.35, 1.3), (0, -0.25, 2.1))),
    B("Head", "Body", (0, -0.42, 2.55), P((0, -0.5, 2.75), (0, -0.6, 2.95), (0, -0.98, 2.85)), tags=("head",),
      sec=["# hooked gold beak", "# glowing eyes under a heavy storm", "# cheek and throat feathers",
           "# crest of jagged storm feathers"]),
    B("Tail", "Body", None, sec=["# fanned tail of broad feathers"], tags=("tail",)),
])

rig("Wyvern", "flapwalk", [
    B("Body", "Root", (0, 0.35, 1.55), P((0, 0.75, 1.5), (0, -0.3, 2.0))),
    B("Head", "Body", (0, -0.42, 2.12), P((0, -0.55, 2.3), (0, -0.74, 2.6), (0, -0.74, 3.1), (0, -1.0, 3.52),
                                         (0, -1.7, 3.36)), tags=("head",),
      sec=["# jaws: open lower jaw", "# slit eyes under bony brows", "# horned crest",
           "# back ridge of dark spines down the neck"]),
    B("Wing", "Body", (0.44, -0.08, 2.18), sec=["# wing-arms raised half open"], mirror=True, near=False,
      tags=("wing",)),
    B("Tail", "Body", None, sec=["# long barbed tail"], tags=("tail",)),
])
# The Wyvern's wing-arms are declared (not AUTO) so they hinge at the shoulder, not where the membrane meets the hip.

# ---------------------------------------------------------------- Chromatic
rig("Prismstag", "quad", [
    B("Body", "Root", (0, 0.05, 1.6), P((0, -0.5, 1.65), (0, 0.65, 1.65))),
    B("Head", "Body", (0, -0.74, 1.92), P((0, -0.95, 2.28), (0, -1.1, 2.8), (0, -1.68, 2.48)), tags=("head",),
      sec=["# dark nose, mouth line", "# glowing cyan eyes", "# broad leaf ears", "# huge rainbow crystal antlers",
           "# glowing rune on the forehead", "# short spiky mane down the neck"]),
    B("Tail", "Body", None, sec=["# tail: a short white flag"], tags=("tail",)),
])

rig("Shardback", "march", [
    B("Body", "Root", (0, 0.2, 1.05), P((0, -0.62, 1.05), (0, 1.0, 1.15))),
    B("Head", "Body", (0, -0.86, 1.06), P((0, -1.05, 1.1), (0, -1.3, 1.12), (0, -1.75, 1.02)), tags=("head",),
      sec=["# armoured head: brow plates", "# small fierce glowing eyes", "# head horns pointing back"]),
    B("Tail", "Body", None, sec=["# heavy tail swinging"], tags=("tail",)),
])

rig("Glasswing", "insect4", [
    B("Body", "Root", (0, 0.1, 1.5), P((0, -0.15, 1.65), (0, 0.05, 1.6), (0, 0.82, 1.26), (0, 1.26, 0.66))),
    B("Head", "Body", (0, -0.3, 1.78), P((0, -0.48, 1.84), (0, -0.72, 1.66)), tags=("head",),
      sec=["# face: big glowing white eyes", "# curled antennae"]),
    B("Fore", "Body", (0.2, -0.3, 1.38), sec=["# small forelegs folded"], mirror=True, near=False, tags=("arm",)),
])

# ---------------------------------------------------------------- Divine
rig("Qilin", "quad", [
    B("Body", "Root", (0, 0.1, 1.75), P((0, -0.55, 1.8), (0, 0.7, 1.8))),
    B("Head", "Body", (0, -0.74, 2.02), P((0, -0.98, 2.5), (0, -1.12, 3.06), (0, -1.86, 2.88)), tags=("head",),
      sec=["# dragon muzzle", "# glowing gold eyes under heavy brows", "# white flame beard",
           "# flame tufts at the cheeks", "# jade antlers", "# glowing pearl on the brow"]),
    B("Tail", "Body", None, sec=["# ox tail ending"], tags=("tail",)),
])

rig("Haloray", "swim", [
    B("Body", "Root", (0, 0.0, 2.1), P((0, -0.85, 2.12), (0, 0.95, 2.08))),
    B("Head", "Body", (0, -0.72, 2.12), P((0, -1.0, 2.08), (0, -1.36, 2.3)), near=False, tags=("head",),
      sec=["# head: horn fins curling forward"]),
    B("Fin", "Body", (0.45, -0.05, 2.12), sec=["# pectoral wings", "# gold wing patterns"], mirror=True, near=False,
      tags=("arm",)),
    B("Tail", "Body", None, sec=["# long whip tail"], tags=("tail",)),
], root_sec=["# pillar of holy light"])

rig("Sunscarab", "insect6", [
    B("Body", "Root", (0, 0.1, 1.15), P((0, -0.62, 1.25), (0, 1.25, 1.15)), sec=["# gold shield over the shoulders"]),
    B("Head", "Body", (0, -0.9, 1.22), P((0, -1.06, 1.18), (0, -1.26, 1.7), (0, -1.3, 2.3), (0, -1.24, 3.04)),
      tags=("head",),
      sec=["# sun-ray rake", "# glowing gold eyes under the shield", "# the great horn"]),
])
