"""Walk rigs for the v0.4 bodies, batch A (see rigs.py for the bone spec).

Bodies: sam/bodies_v04_a.py (Ant, Gecko, Mole, Hornet, Piranha, Porcupine, Owl, Cobra).
Helper legs (_leg, _dleg, _insect_leg) and helper wings (_moth_wing, _feather_wing) are found by rigbuild.AUTO,
so they are not declared here.
"""
from rigs import rig, B, P

WALK_TWEAKS = {            # per-body overrides of walks.FAMILY params (T, A, lift, arm, tail, wing, speed ...)
    "Ant": dict(T=0.38, A=13, lift=0.11, head=2.5, head_yaw=7, roll=1.8, tail=6),
    "Gecko": dict(T=0.86, body_yaw=10, head_yaw=-8, tail=24),
    "Mole": dict(T=0.62, A=20, roll=6.0, bob=0.045, body_yaw=4, arm=12, tail=14),
    "Hornet": dict(T=1.5, bob=0.14, lean=4.0, roll=2.5, arm=9, head=3.0, tail=10, wing=36, wingf=5),
    "Piranha": dict(T=1.5, bob=0.08, pitch=2.5, tail=18, tail_axis="yaw", fin=24),
    "Porcupine": dict(T=0.7, A=27, lift=0.1, bob=0.022, roll=3.2, pitch=1.2, head=2.5, tail=10),
    "Owl": dict(T=0.86, A=24, bob=0.07, roll=5.0, head=4.5, head_push=0.1, tail=5, wing=3),
    "Cobra": dict(T=1.6, body_yaw=6.0, roll=3.0, head=4.0, head_yaw=-11, tail=7),
}

# ---------------------------------------------------------------- Common
rig("Ant", "insect6", [
    B("Body", "Root", (0, 0.0, 1.6), P((0, -0.46, 1.7), (0, 0.4, 1.66))),
    B("Head", "Body", (0, -0.56, 1.76), P((0, -1.02, 1.92), (0, -1.5, 1.7)), tags=("head",),
      sec=["# the wedge head", "# huge serrated mandibles", "# elbowed antennae"]),
    B("Abdomen", "Body", (0, 0.42, 1.64), P((0, 0.6, 1.58), (0, 1.3, 1.45), (0, 1.85, 1.15)),
      sec=["# petiole", "# acid sac", "# gaster armour"]),
    B("Tail", "Abdomen", None, sec=["# stinger under"], tags=("tail",)),
])

rig("Gecko", "sprawl", [
    B("Body", "Root", (0, 0.1, 0.72), P((0, 0.95, 0.6), (0, 0.15, 0.7), (0, -0.62, 0.98))),
    B("Head", "Body", (0, -0.72, 1.04), P((0, -1.0, 1.22), (0, -1.22, 1.32), (0, -1.8, 1.2)), tags=("head",),
      sec=["# wide mouth line", "# big lidless slit eyes"]),
    B("Tail", "Body", (0, 0.88, 0.6), sec=["# thick tail curled"], tags=("tail",)),
])

rig("Mole", "biped", [
    B("Body", "Root", (0, 0.05, 0.9), P((0, 0.05, 0.8), (0, 0.0, 1.95))),
    B("Head", "Body", (0, -0.2, 2.05), P((0, -0.36, 2.4), (0, -1.3, 2.18)), tags=("head",),
      sec=["# the star nose", "# bony skull plate", "# tiny glowing eyes", "# small fanged mouth"]),
    B("Arm", "Body", (0.62, -0.3, 1.95), sec=["# stout arms"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", None, sec=["# stubby bristled tail"], tags=("tail",)),
])

# ---------------------------------------------------------------- Uncommon
rig("Hornet", "float", [
    B("Body", "Root", (0, 0.0, 2.3), P((0, -0.35, 2.4), (0, 0.3, 2.3), (0, 1.1, 1.85), (0, 1.3, 1.0))),
    B("Head", "Body", (0, -0.5, 2.42), P((0, -0.74, 2.46), (0, -1.1, 2.2)), tags=("head",),
      sec=["# face:", "# toothed mandibles", "# elbowed antennae"]),
    B("Leg", "Body", (0.2, -0.02, 2.0), sec=["# legs dangling"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", None, sec=["# long stinger"], tags=("tail",)),
])

rig("Piranha", "swim", [
    B("Body", "Root", (0, 0.0, 2.1), P((0, -0.95, 2.15), (0, 1.25, 2.2))),
    B("Head", "Body", (0, -0.8, 2.1), P((0, -1.3, 1.6), (0, -1.45, 2.1)), tags=("head",),
      sec=["# underbite", "# glowing red eyes", "# bony forehead keel"]),
    B("Fin", "Body", None, sec=["# pectoral fins"], mirror=True, near=False, tags=("arm",)),
    B("Pelvic", "Body", None, sec=["# small pelvic fins"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", (0, 1.3, 2.2), sec=["# forked tail"], tags=("tail",)),
])

rig("Porcupine", "quad", [
    B("Body", "Root", (0, 0.15, 0.95), P((0, -0.6, 1.0), (0, 0.9, 1.0))),
    B("Head", "Body", (0, -0.72, 0.95), P((0, -0.98, 0.95), (0, -1.84, 0.7)), tags=("head",),
      sec=["# black nose", "# small glowing eyes", "# quills over the crown"]),
    B("Tail", "Body", (0, 1.05, 0.85), sec=["# short club tail"], tags=("tail",)),
])

# ---------------------------------------------------------------- Rare
rig("Owl", "bird", [
    B("Body", "Root", (0, 0.1, 1.0), P((0, 0.12, 0.9), (0, 0.05, 2.2))),
    B("Head", "Body", (0, -0.06, 2.24), P((0, -0.12, 2.74), (0, -0.72, 2.7)), tags=("head",),
      sec=["# facial disc", "# huge glowing eyes", "# dark streaks over the crown", "# hooked beak",
           "# sharp ear tufts"]),
    B("Tail", "Body", (0, 0.6, 0.92), sec=["# short barred tail fan"], tags=("tail",)),
])

rig("Cobra", "rear", [
    B("Body", "Root", (0, 0.32, 0.0),
      [[(1.1, 0.32, 0.3), (0, 1.42, 0.3), (-1.1, 0.32, 0.3), (0, -0.78, 0.3), (1.1, 0.32, 0.3)],
       [(-0.28, 0.98, 0.62), (-0.1, 0.74, 1.2), (0, 0.44, 1.9), (0, 0.22, 2.5), (0, 0.12, 3.0),
        (0, -0.06, 3.32)]]),
    B("Head", "Body", (0, 0.12, 2.95), P((0, -0.32, 3.28), (0, -0.75, 3.18)), tags=("head",),
      sec=["# the hood", "# glowing eye markings", "# open mouth", "# fierce glowing eyes"]),
    B("Tail", "Body", (1.3, 0.43, 0.18), sec=["# thin tail tip"], tags=("tail",)),
])
