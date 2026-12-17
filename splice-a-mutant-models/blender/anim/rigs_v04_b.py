"""Walk rigs for the v0.4 bodies, batch B (see rigs.py for the bone spec).

Bodies in sam/bodies_v04_b.py: Raptor, Jellyfish, Panther, Mammoth, Basilisk, Minotaur, Manticore, Cerberus.
Legs drawn with _leg / _dleg, the Manticore's _wing_membrane wings and the Jellyfish's _kraken_tentacle
tentacles are found automatically (rigbuild.AUTO_*). Positions: front = -Y, up = +Z, +X = the creature's LEFT.
Most Body bones carry extra lines over the back / shoulders: pieces sitting there (back spikes, trait and
mutation bits) then ride the Body rather than the neck, the side heads or the tail.
"""
from rigs import rig, B, P

WALK_TWEAKS = {
    # quick bird-like strut, the head bobbing back and forth
    "Raptor": dict(T=0.56, A=28, head=3.5, head_push=0.06, head_yaw=-3.0, arm=8, tail=7, roll=2.5),
    # slow pulsing drift, tentacles trailing in a wave (a small bob: some tentacle tips rest on the ground;
    # head=0 keeps the head traits rigid with the bell)
    "Jellyfish": dict(T=2.2, bob=0.07, bob_up=True, lean=1.6, roll=1.4, arm=9, head=0.0, tent=11, tent_pitch=6),
    # low prowl: long steady stance, very little bounce, head level and still
    "Panther": dict(T=0.86, A=24, beta=0.66, bob=0.014, roll=1.0, pitch=0.4, head=1.2, head_yaw=-2.0, tail=9),
    # heavy sway, the head (and its trunk) swinging side to side
    "Mammoth": dict(T=1.08, A=20, bob=0.04, roll=3.2, body_yaw=2.0, head=2.0, head_yaw=-7.0, tail=10),
    # six-legged crawl with a strong body wiggle and a sweeping tail
    "Basilisk": dict(T=1.0, A=26, body_yaw=8.0, head_yaw=-6.0, tail=16),
    # heavy stomping swagger
    "Minotaur": dict(T=0.96, A=22, bob=0.05, roll=4.5, body_yaw=5.0, head=2.5, head_yaw=-4.0, arm=14, tail=10),
    # stalking lion walk, the scorpion tail swaying high over the back
    "Manticore": dict(T=0.86, A=25, roll=1.6, head=2.5, head_yaw=-3.0, tail=6, tail_curl=True, wing=6),
    # menacing trot, the side heads looking around
    "Cerberus": dict(T=0.68, A=26, bob=0.034, head=3.0, head_yaw=-3.0, heads_yaw=14, tail=12),
}

rig("Raptor", "biped", [
    B("Body", "Root", (0, 0.2, 1.75),
      P((0, 0.45, 1.75), (0, -0.5, 1.9)) + P((0.5, 0.4, 2.5), (0.5, -0.4, 2.7)) + P((-0.5, 0.4, 2.5), (-0.5, -0.4, 2.7))
      + P((0.45, -0.8, 1.75), (0.5, -1.1, 1.9)) + P((-0.45, -0.8, 1.75), (-0.5, -1.1, 1.9)),
      sec=["# quills down the back"]),
    B("Head", "Body", (0, -0.68, 2.0), P((0, -0.7, 2.02), (0, -1.06, 2.56), (0, -1.2, 2.68), (0, -2.0, 2.53)),
      tags=("head",), sec=["# open jaws", "# slit eyes", "# crest of quill", "# quills down the back"]),
    B("Arm", "Body", (0.3, -0.7, 1.8), sec=["# small feathered arms"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", None, sec=["# long stiff tail"], tags=("tail",)),
])

rig("Jellyfish", "float", [
    B("Body", "Root", (0, 0, 2.6), P((0, 0, 2.3), (0, 0, 3.9))),
    B("Head", "Body", (0, -0.4, 3.2), P((0, -0.6, 3.3)), near=False, tags=("head",)),
    B("Arm", "Body", None, sec=["# frilly oral arms"], mirror=True, near=False, tags=("arm",)),
], root_sec=["# pink glow pool"])
# The bell is one piece: Head only carries the head traits. The 14 tentacles become Tent1..14.

rig("Panther", "quad", [
    B("Body", "Root", (0, 0.1, 1.5),
      P((0, -0.8, 1.5), (0, 0.9, 1.62)) + P((0, 0.8, 2.15), (0, -0.6, 2.15))),
    B("Head", "Body", (0, -0.95, 1.55), P((0, -1.0, 1.55), (0, -1.5, 1.56), (0, -1.95, 1.42)), tags=("head",),
      sec=["# lighter muzzle", "# nose, snarl", "# glowing violet eyes", "# glowing rune slash", "# tufted ears",
           "# cheek ruff"]),
    B("Tail", "Body", None, sec=["# long tail curling"], tags=("tail",)),
])

rig("Mammoth", "quad", [
    B("Body", "Root", (0, 0.2, 2.0), P((0, -0.5, 2.3), (0, 0.95, 2.0)) + P((0, 0.9, 2.85), (0, -0.2, 3.05)),
      sec=["# small ice crystals"]),
    B("Head", "Body", (0, -0.82, 2.5),
      P((0, -0.85, 2.5), (0, -1.18, 2.7), (0, -1.75, 2.1), (0, -1.9, 1.2), (0, -2.1, 0.55)), tags=("head",),
      sec=["# wrinkled trunk", "# long curling bone tusks", "# small fierce glowing eyes", "# small ragged ears",
           "# ice crust helm", "# beard hanging"]),
    B("Tail", "Body", None, sec=["# short tail"], tags=("tail",)),
])

rig("Basilisk", "sprawl", [
    B("Body", "Root", (0, 0.1, 1.0), P((0, -0.85, 1.5), (0, 0.95, 0.76)) + P((0, 0.9, 1.55), (0, -0.5, 2.0))),
    B("Head", "Body", (0, -0.9, 1.7), P((0, -0.92, 1.72), (0, -1.3, 2.26), (0, -1.42, 2.4), (0, -2.0, 2.26)),
      tags=("head",), sec=["# lower jaw", "# the glowing green stare", "# bony gold crown", "# spiky fan frill"]),
    B("Tail", "Body", None, sec=["# heavy armoured tail"], tags=("tail",)),
])

rig("Minotaur", "biped", [
    B("Body", "Root", (0, 0.12, 1.8),
      P((0, 0.12, 1.75), (0, -0.04, 2.8)) + P((0, 0.5, 2.3), (0, 0.4, 3.35)) + P((-0.75, 0.25, 3.1), (0.75, 0.25, 3.1)),
      sec=["# carved stone pauldron"]),
    B("Head", "Body", (0, -0.15, 3.05), P((0, -0.3, 3.15), (0, -0.52, 3.36), (0, -1.1, 3.1)), tags=("head",),
      sec=["# bull muzzle", "# brass nose ring", "# burning red eyes", "# floppy bull ears", "# shaggy forelock",
           "# huge curved horns"]),
    B("Arm", "Body", (0.9, 0.02, 2.95), sec=["# huge shoulders and arms"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", None, sec=["# long bull tail"], tags=("tail",)),
])

rig("Manticore", "quad", [
    B("Body", "Root", (0, 0.1, 1.75), P((0, -0.8, 1.9), (0, 0.85, 1.75)) + P((0, 0.9, 2.45), (0, -0.35, 2.65))),
    B("Head", "Body", (0, -0.85, 2.05), P((0, -0.85, 2.05), (0, -1.2, 2.46), (0, -1.75, 2.3)), tags=("head",),
      sec=["# snarling lion jaws", "# burning green eyes", "# round ears", "# big dark mane"]),
    # the extra Tail1 lines catch the Tail traits (they grow from the rump, behind and beside the sting)
    B("Tail1", "Body", (0, 1.15, 1.88),
      P((0, 1.18, 1.9), (0, 1.6, 2.28), (0, 1.8, 2.98)) + P((0, 1.3, 1.95), (0, 2.3, 2.5), (0, 2.7, 3.3))
      + P((0.25, 1.35, 2.0), (0.9, 1.9, 2.7), (1.2, 2.3, 3.6))
      + P((-0.25, 1.35, 2.0), (-0.9, 1.9, 2.7), (-1.2, 2.3, 3.6)),
      sec=["# segmented scorpion tail"], near=False, tags=("tail",)),
    B("Tail2", "Tail1", (0, 1.8, 2.98), P((0, 1.8, 3.0), (0, 1.52, 3.62), (0, 1.2, 3.88)),
      sec=["# segmented scorpion tail"], near=False, tags=("tail",)),
    B("Tail3", "Tail2", (0, 1.2, 3.88), P((0, 1.1, 3.95), (0, 0.42, 3.9), (0, 0.3, 3.4)),
      sec=["# segmented scorpion tail"], near=False, tags=("tail",)),
])

rig("Cerberus", "quad", [
    # spine, an arch over the shoulders, the chest front, the back and a line high over the back: these keep the
    # shoulder / back / ring traits on the Body instead of the side heads
    B("Body", "Root", (0, 0.15, 1.8),
      P((0, -0.9, 1.9), (0, 0.9, 1.8))
      + P((-1.35, -0.3, 1.95), (-0.85, -0.3, 1.85), (-0.55, -0.35, 2.45), (0.55, -0.35, 2.45), (0.85, -0.3, 1.85),
          (1.35, -0.3, 1.95))
      + P((-0.7, -1.25, 1.6), (0.7, -1.25, 1.6)) + P((0, -0.3, 2.5), (0, 1.0, 2.4))
      + P((-1.4, 0.6, 3.4), (1.4, 0.6, 3.4)),
      sec=["# massive legs"]),
    B("Head", "Body", (0, -0.7, 2.15), P((0, -0.72, 2.2), (0, -0.96, 2.62), (0, -1.22, 3.1), (0, -2.0, 2.95)),
      tags=("head",), sec=["# spiked steel collars"], bias=0.15),
    B("Head", "Body", (0.42, -0.75, 2.04), P((0.42, -0.78, 2.06), (0.8, -0.96, 2.22), (1.12, -1.12, 2.42),
                                               (1.5, -1.7, 2.3)), mirror=True, tags=("head",),
      sec=["# spiked steel collars"]),
    B("Tail", "Body", None, sec=["# thick spiked tail"], tags=("tail",)),
], root_sec=["# cracked lava ground"])
# Head is the middle head (the head traits' head_c); HeadL / HeadR are the side heads, each with its neck and
# collar. Shoulder plates stay on the Body ("# massive legs" claimed; the legs themselves are automatic).
