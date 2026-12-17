"""
Walk rigs for the 32 mutant bodies.

Every kit is cut into rigid pieces, one per bone, joined by Motor6Ds in Roblox. A bone here is
  name, parent, pivot (joint position), path (lines used to hand primitives to the nearest bone),
  sec (comment anchors of code sections in the body function whose primitives only this bone, or the other
  bones claiming the same section, may take), near (takes unclaimed primitives by distance), tags.
All positions are Blender body space: front = -Y, up = +Z, +X = the creature's LEFT.
mirror=True makes <name>L (as written, x >= 0) and <name>R (x negated).
pivot=None: the joint is put where the piece meets its parent (its vertex closest to the parent's path).

Limbs made by helper calls are found automatically (rigbuild.AUTO): leg(), _leg(), _dleg(), _seg_leg(),
_insect_leg() that reach the ground become Leg<L|R><n> (n = 1 at the front); wing helpers become WingL/WingR;
_kraken_tentacle() becomes Tent1..8; _crab_claw() Claw<L|R>.

Every body also gets WingL / WingR (at the body's wing anchor) so the Wings traits can flap, a Head bone
(the head traits ride on it) and the Root (the anchored part: ground pieces and auras stay on it).
"""


def B(name, parent, pivot=None, path=None, sec=(), near=None, tags=(), mirror=False, bias=0.0):
    return dict(name=name, parent=parent, pivot=pivot, path=path, sec=tuple(sec), near=near, tags=tuple(tags),
                mirror=mirror, bias=bias)


def P(*pts):
    """One polyline."""
    return [list(pts)]


RIGS = {}


def rig(body, family, bones, **kw):
    RIGS[body] = dict(family=family, bones=bones, **kw)


# ---------------------------------------------------------------- tier A
rig("Blob", "hop", [
    B("Body", "Root", (0, -0.2, 0.0), P((0, -0.2, 0.5), (0, -0.45, 2.5))),
    B("Head", "Body", (0, -0.35, 1.6), P((0, -0.9, 1.8), (0, -1.2, 1.5)), near=False, tags=("head",)),
    B("Arm", "Body", None, sec=["# two ooze arms"], mirror=True, tags=("arm",)),
])
# The Blob's face is part of its one-piece body: Head is a tag holder only (gets the head traits).

rig("Beetle", "insect6", [
    B("Body", "Root", (0, 0.0, 0.9), P((0, -0.35, 1.0), (0, 1.1, 1.0))),
    B("Head", "Body", (0, -0.5, 1.0), P((0, -0.7, 1.28), (0, -1.35, 1.35), (0, -1.6, 2.6)), tags=("head",),
      sec=["# the big horn on the head", "# small horns on the front", "# glowing eyes under the shield"]),
    B("LegL1", "Body", (0.5, -0.6, 0.62), P((0.5, -0.6, 0.62), (1.0, -0.82, 0.98), (1.3, -1.22, 0.3), (1.42, -1.52, 0.08)),
      sec=["# six stout hooked legs"], near=False, tags=("leg",), mirror=True),
    B("LegL2", "Body", (0.62, -0.05, 0.6), P((0.62, -0.05, 0.6), (1.18, 0.0, 0.96), (1.52, 0.12, 0.3), (1.7, 0.24, 0.08)),
      sec=["# six stout hooked legs"], near=False, tags=("leg",), mirror=True),
    B("LegL3", "Body", (0.56, 0.45, 0.6), P((0.56, 0.45, 0.6), (1.08, 0.76, 0.96), (1.4, 1.16, 0.3), (1.52, 1.45, 0.08)),
      sec=["# six stout hooked legs"], near=False, tags=("leg",), mirror=True),
])

rig("Rat", "biped", [
    B("Body", "Root", (0, 0.2, 0.75), P((0, 0.25, 0.75), (0, -0.35, 1.8))),
    B("Head", "Body", (0, -0.5, 1.95), P((0, -0.8, 2.14), (0, -1.6, 1.95)), tags=("head",),
      sec=["# nose, jaw", "# glowing eyes under spiky", "# ears: the left", "# a scar slashed"]),
    B("Arm", "Body", (0.42, -0.42, 1.82), sec=["# long arms with clawed paws"], mirror=True, tags=("arm",)),
    B("Leg", "Body", (0.48, 0.3, 0.82), sec=["# crouched hind legs"], mirror=True, tags=("leg",)),
    B("Tail", "Body", (0, 0.9, 0.66), sec=["# whip tail"], tags=("tail",)),
])

rig("Slug", "glide", [
    B("Body", "Root", (0, 0.5, 0.0), P((0, 2.1, 0.2), (0, 0.6, 0.4), (0, -0.6, 0.9), (0, -1.08, 1.52)),
      sec=["# eye stalks"]),
    B("Head", "Body", (0, -0.8, 1.2), P((0, -1.08, 1.52)), near=False, tags=("head",)),
    B("Stalk", "Body", (0.3, -1.1, 1.9), P((0.34, -1.15, 2.1), (0.45, -1.3, 2.55)), sec=["# eye stalks"],
      near=False, mirror=True),
])

rig("Scorpion", "arach8", [
    B("Body", "Root", (0, 0.0, 0.9), P((0, -0.9, 1.0), (0, 1.0, 1.0)),
      sec=["# tergite plates", "# eyes: a glowing pair", "# chelicerae"]),
    B("Head", "Body", (0, -0.5, 0.97), P((0, -0.5, 0.97)), near=False, tags=("head",)),
    B("Claw", "Body", None, sec=["# pincers"], mirror=True, tags=("arm",)),
    B("Tail1", "Body", (0, 1.25, 0.95), P((0, 1.28, 0.95), (0, 1.72, 1.32), (0, 1.9, 2.0)),
      sec=["# segmented tail arching"], tags=("tail",)),
    B("Tail2", "Tail1", (0, 1.9, 2.05), P((0, 1.9, 2.1), (0, 1.66, 2.68), (0, 1.12, 3.08), (0, 0.62, 3.06), (0, 0.5, 2.7)),
      sec=["# segmented tail arching"], tags=("tail",)),
])

rig("Crab", "arach8", [
    B("Body", "Root", (0, 0.1, 1.3), P((0, -0.5, 1.45), (0, 0.7, 1.4)), sec=["# the huge crusher claw"]),
    B("Head", "Body", (0, -0.6, 1.6), P((0, -0.75, 2.2)), tags=("head",), sec=["# eyes on short stalks"]),
    B("Claw", "Body", None, sec=["# the huge crusher claw"], mirror=True, near=False, tags=("arm",)),
])

rig("Axolotl", "sprawl", [
    B("Body", "Root", (0, -0.1, 1.0), P((0, -0.65, 1.15), (0, 0.6, 0.9))),
    B("Head", "Body", (0, -0.85, 1.3), P((0, -1.32, 1.6), (0, -1.85, 1.5)), tags=("head",),
      sec=["# small fierce eyes", "# three neon gill fronds"]),
    B("Tail", "Body", None, sec=["# long finned tail"], tags=("tail",)),
    B("LegL1", "Body", (0.36, -0.66, 1.0), P((0.36, -0.66, 1.0), (0.88, -0.62, 0.66), (0.92, -0.9, 0.1), (0.92, -1.25, 0.05)),
      sec=["# splayed legs"], near=False, tags=("leg",), mirror=True),
    B("LegL2", "Body", (0.3, 0.62, 0.68), P((0.3, 0.62, 0.68), (0.84, 0.74, 0.52), (0.9, 0.52, 0.1), (0.9, 0.15, 0.05)),
      sec=["# splayed legs"], near=False, tags=("leg",), mirror=True),
])

rig("Spider", "arach8", [
    B("Body", "Root", (0, -0.45, 1.5), P((0, -0.2, 1.6), (0, -1.0, 1.7))),
    B("Head", "Body", (0, -0.8, 1.7), P((0, -1.05, 1.85)), tags=("head",), sec=["# eye cluster"]),
    B("Abdomen", "Body", (0, 0.05, 1.85), P((0, 0.35, 2.05), (0, 1.8, 2.2)),
      sec=["# neon hourglass", "# glossy highlight and bristle"]),
])

# ---------------------------------------------------------------- tier B
rig("Wolf", "quad", [
    B("Body", "Root", (0, 0.05, 1.45), P((0, -0.6, 1.6), (0, 0.7, 1.5))),
    B("Head", "Body", (0, -0.85, 1.95), P((0, -1.25, 2.42), (0, -1.95, 2.25)), tags=("head",),
      sec=["# nose, lower jaw", "# glowing eyes under a heavy", "# ears"]),
    B("Tail", "Body", (0, 1.0, 1.62), sec=["# tail (the Tail traits"], tags=("tail",)),
])

rig("Frog", "hop", [
    B("Body", "Root", (0, 0.2, 0.0), P((0, 0.35, 0.8), (0, -0.4, 1.7))),
    B("Head", "Body", (0, -0.5, 1.7), P((0, -0.74, 2.16)), near=False, tags=("head",)),
    B("Arm", "Body", None, sec=["# front legs: elbows out"], mirror=True, tags=("arm",)),
    B("Leg", "Body", None, sec=["# folded hind legs"], mirror=True, tags=("leg",)),
])

rig("Mantis", "insect4", [
    B("Body", "Root", (0, 0.0, 1.45), P((0, 0.1, 1.45), (0, 1.9, 1.05)), sec=["# abdomen segments"]),
    B("Chest", "Body", (0, -0.05, 1.65), P((0, -0.15, 1.9), (0, -0.45, 2.65)), sec=["# prothorax"]),
    B("Head", "Chest", (0, -0.5, 2.8), P((0, -0.54, 3.08)), tags=("head",),
      sec=["# big glowing compound eyes", "# pointed head crest"]),
    B("Scythe", "Chest", None, sec=["# raptorial forelegs"], mirror=True, near=False, tags=("arm",)),
    B("Wing", "Body", (0.0, 0.0, 1.75), sec=["# folded wings hugging"], mirror=True, near=False, tags=("wing",)),
])

rig("Shark", "biped", [
    B("Body", "Root", (0, 0.05, 1.25), P((0, 0.1, 1.3), (0, -0.15, 2.4))),
    B("Head", "Body", (0, -0.3, 2.55), P((0, -0.5, 3.06), (0, -1.2, 2.9)), tags=("head",),
      sec=["# open jaw", "# small cold eyes"]),
    B("Arm", "Body", None, sec=["# pectoral fins as clawed arms"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", None, sec=["# tail with a crescent"], tags=("tail",)),
])

rig("Bat", "flapwalk", [
    B("Body", "Root", (0, 0.1, 0.95), P((0, 0.1, 1.0), (0, -0.1, 1.8))),
    B("Head", "Body", (0, -0.3, 1.85), P((0, -0.5, 2.06), (0, -0.9, 2.0)), tags=("head",),
      sec=["# leaf nose", "# glowing red eyes", "# huge pointed ears"]),
    B("Leg", "Body", None, sec=["# crouched hind legs"], mirror=True, near=False, tags=("leg",)),
    B("Wing", "Body", None, sec=["# wings raised like a cape"], mirror=True, near=False, tags=("wing",)),
])

rig("Worm", "rear", [
    B("Body", "Root", (0, 0.55, 0.0), P((0, 0.5, 0.7), (0, 0.14, 1.6), (0, -0.1, 2.3))),
    B("Head", "Body", (0, -0.15, 2.45), P((0, -0.52, 2.86), (0, -0.98, 2.88)), tags=("head",),
      sec=["# the maw: a gum funnel", "# armoured jaw plates", "# a small ring of glowing eyes"]),
    B("Tail", "Root", None, sec=["# the tail breaking the sand"], tags=("tail",)),
])

rig("Yeti", "ape", [
    B("Body", "Root", (0, 0.1, 1.05), P((0, 0.1, 1.3), (0, -0.3, 2.3)), sec=["# ice-crystal shoulder armour"]),
    B("Head", "Body", (0, -0.5, 2.4), P((0, -0.74, 2.56), (0, -1.1, 2.5)), tags=("head",),
      sec=["# dark face mask", "# dark curved horns", "# head fur crest"]),
    B("Arm", "Body", None, sec=["# long heavy arms"], mirror=True, near=False, tags=("arm",)),
    B("Leg", "Body", None, sec=["# short thick legs"], mirror=True, near=False, tags=("leg",)),
])

# ---------------------------------------------------------------- tier C
rig("Kraken", "tentacle", [
    B("Body", "Root", (0, 0.2, 1.0), P((0, 0.2, 1.4), (0, 0.3, 3.2))),
    B("Head", "Body", (0, -0.2, 1.9), P((0, -0.6, 2.1)), near=False, tags=("head",)),
])

rig("Griffin", "quad", [
    B("Body", "Root", (0, 0.1, 1.6), P((0, -0.55, 1.8), (0, 0.85, 1.6))),
    B("Head", "Body", (0, -0.8, 2.3), P((0, -1.14, 2.82), (0, -1.6, 2.75)), tags=("head",),
      sec=["# hooked gold beak", "# dark eye stripe", "# swept-back crest"]),
    B("Tail", "Body", None, sec=["# lion tail"], tags=("tail",)),
    B("LegL1", "Body", (0.35, -0.55, 1.25),
      P((0.35, -0.55, 1.2), (0.37, -0.6, 0.95), (0.38, -0.66, 0.68), (0.39, -0.72, 0.17), (0.39, -1.0, 0.05)),
      sec=["# eagle forelegs"], near=False, tags=("leg",), mirror=True),
    B("LegL2", "Body", (0.36, 0.8, 1.12), P((0.36, 0.8, 1.12), (0.39, 1.08, 0.55), (0.38, 0.86, 0.0), (0.38, 0.6, 0.02)),
      sec=["# lion hind legs"], near=False, tags=("leg",), mirror=True),
])

rig("Hydra", "quad", [
    B("Body", "Root", (0, 0.3, 1.0), P((0, -0.25, 1.1), (0, 0.85, 1.0))),
    B("Head", "Body", (0, -0.45, 1.5),
      P((0, -0.68, 1.95), (0, -0.72, 2.15), (0, -0.6, 2.8), (0, -0.78, 3.28), (0, -1.0, 3.38), (0, -1.45, 3.3)),
      tags=("head",)),
    B("HeadL", "Body", (0.35, -0.5, 1.42),
      P((0.7, -0.62, 1.75), (0.85, -0.68, 1.92), (1.22, -0.6, 2.42), (1.42, -0.82, 2.78), (1.48, -1.0, 2.86),
        (1.62, -1.4, 2.78)), tags=("head",)),
    B("HeadR", "Body", (-0.35, -0.5, 1.42),
      P((-0.7, -0.62, 1.75), (-0.85, -0.68, 1.92), (-1.22, -0.6, 2.42), (-1.42, -0.82, 2.78), (-1.48, -1.0, 2.86),
        (-1.62, -1.4, 2.78)), tags=("head",)),
    B("Tail", "Body", None, sec=["# spiked tail curling"], tags=("tail",)),
])

rig("Kitsune", "quad", [
    B("Body", "Root", (0, 0.0, 1.6), P((0, -0.5, 1.75), (0, 0.8, 1.6)), sec=["# spirit rope collar"]),
    B("Head", "Body", (0, -0.75, 2.1), P((0, -1.1, 2.66), (0, -1.65, 2.5)), tags=("head",),
      sec=["# nose, thin mouth", "# narrow glowing eyes", "# red stripe down the muzzle", "# tall sharp ears",
           "# forehead spirit gem"]),
])

rig("Unicorn", "quad", [
    B("Body", "Root", (0, -0.1, 1.8), P((0, -0.6, 1.9), (0, 0.9, 1.85)), sec=["# legs: long and straight"]),
    B("Head", "Body", (0, -0.85, 2.25), P((0, -1.0, 2.65), (0, -1.24, 3.1), (0, -1.75, 2.85)), tags=("head",),
      sec=["# nostrils", "# chanfron", "# glowing eyes", "# ears", "# crystal horn"]),
    B("LegL1", "Body", (0.32, -0.55, 1.42), P((0.32, -0.6, 1.3), (0.33, -0.6, 0.95), (0.33, -0.62, 0.62), (0.33, -0.66, 0.17), (0.33, -0.68, 0.02)),
      sec=["# legs: long and straight"], near=False, tags=("leg",)),
    B("LegR1", "Body", (-0.32, -0.55, 1.42), P((-0.32, -0.62, 1.3), (-0.33, -0.92, 1.04), (-0.33, -0.8, 0.62), (-0.33, -0.74, 0.5)),
      sec=["# legs: long and straight"], near=False, tags=("leg",)),
    B("LegL2", "Body", (0.33, 0.8, 1.42), P((0.33, 0.78, 1.3), (0.36, 0.62, 1.0), (0.35, 0.98, 0.66), (0.35, 0.86, 0.17), (0.35, 0.85, 0.02)),
      sec=["# legs: long and straight"], near=False, tags=("leg",), mirror=True),
    B("Tail", "Body", None, sec=["# blade tail"], tags=("tail",)),
])

rig("Dragon", "quad", [
    B("Body", "Root", (0, 0.2, 1.45), P((0, -0.5, 1.6), (0, 0.85, 1.4)), sec=["# shoulder and hip armour"]),
    B("Head", "Body", (0, -0.65, 2.2), P((0, -0.9, 2.7), (0, -1.24, 3.42), (0, -1.85, 3.3)), tags=("head",),
      sec=["# open jaws", "# slit eyes", "# gold horns"]),
    B("Tail", "Body", None, sec=["# long spiked tail"], tags=("tail",)),
])

# ---------------------------------------------------------------- tier D
rig("Reaper", "float", [
    B("Body", "Root", (0, 0.1, 1.4), P((0, 0.1, 0.8), (0, -0.1, 2.6)), sec=["# shoulder mantle"]),
    B("Head", "Body", (0, -0.15, 2.95), P((0, -0.33, 3.37), (0, -0.1, 3.9)), tags=("head",),
      sec=["# --- hood", "# pointed cowl peak", "# glowing eyes deep"]),
    B("Arm", "Body", None, sec=["# --- arms: bell sleeves", "# the scythe", "# collar, skull and hooked"],
      mirror=True, near=False, tags=("arm",)),
])

rig("Golem", "ape", [
    B("Body", "Root", (0, 0.1, 1.3),
      [[(0, 0.1, 1.15), (0, 0.0, 2.1)], [(-1.06, -0.05, 2.58), (0, 0.0, 2.3), (1.06, -0.05, 2.58)]],
      sec=["# huge shoulders"]),
    B("Head", "Body", (0, -0.7, 2.75), P((0, -0.86, 2.95), (0, -1.0, 2.7)), tags=("head",), sec=["# head: heavy brow"]),
    B("Arm", "Body", (1.06, -0.05, 2.4), P((1.36, -0.12, 1.92), (1.5, -0.42, 1.18), (1.58, -0.62, 0.44), (1.58, -1.08, 0.5)),
      sec=["# huge shoulders"], mirror=True, near=False, tags=("arm",)),
    B("Leg", "Body", (0.55, 0.25, 1.15), P((0.55, 0.28, 0.86), (0.6, 0.08, 0.3), (0.6, -0.38, 0.1)),
      sec=["# huge shoulders"], mirror=True, near=False, tags=("leg",)),
])

rig("Demon", "biped", [
    B("Body", "Root", (0, 0.1, 1.75), P((0, 0.05, 1.7), (0, -0.05, 2.65)), sec=["# shoulders: black spiked"]),
    B("Head", "Body", (0, -0.15, 2.95), P((0, -0.27, 3.22), (0, -0.6, 3.15)), tags=("head",),
      sec=["# face: brow", "# horns (the Horns"]),
    B("Arm", "Body", None, sec=["# arms: muscular"], mirror=True, near=False, tags=("arm",)),
    B("Leg", "Body", None, sec=["# digitigrade legs"], mirror=True, near=False, tags=("leg",)),
    B("Wing", "Body", None, sec=["# bat wings"], mirror=True, near=False, tags=("wing",)),
    B("Tail", "Body", None, sec=["# spade tail"], tags=("tail",)),
])

rig("Angel", "float", [
    B("Body", "Root", (0, 0.0, 2.0), P((0, 0.0, 1.0), (0, 0.0, 2.85)), sec=["# layered pauldrons"]),
    B("Head", "Body", (0, -0.05, 3.1), P((0, -0.06, 3.42)), tags=("head",), sec=["# helm: crest fin", "# sun halo"]),
    B("Arm", "Body", None, sec=["# arms: robe sleeves", "# left hand cradles", "# sword lowered"],
      mirror=True, near=False, tags=("arm",)),
    B("Leg", "Body", None, sec=["# armoured legs hanging"], mirror=True, near=False, tags=("leg",)),
    B("Wing", "Body", None, sec=["# four wings"], mirror=True, near=False, tags=("wing",)),
])

rig("Phoenix", "bird", [
    B("Body", "Root", (0, 0.1, 1.3), P((0, 0.15, 1.2), (0, -0.3, 2.2))),
    B("Head", "Body", (0, -0.4, 2.5), P((0, -0.55, 2.9), (0, -1.0, 2.8)), tags=("head",),
      sec=["# hooked beak", "# fierce glowing eyes", "# flaming crest"]),
    B("Leg", "Body", None, sec=["# legs: feathered thighs"], mirror=True, near=False, tags=("leg",)),
    B("Wing", "Body", None, sec=["# swept burning wings"], mirror=True, near=False, tags=("wing",)),
    B("Tail", "Body", None, sec=["# long burning tail"], tags=("tail",)),
])

# ---------------------------------------------------------------- tier E
rig("Moonmoth", "insect4", [
    B("Body", "Root", (0, 0.1, 1.5), P((0, -0.3, 1.6), (0, 1.05, 0.95))),
    B("Head", "Body", (0, -0.35, 1.85), P((0, -0.54, 1.98), (0, -0.9, 1.9)), tags=("head",),
      sec=["# face: glowing almond", "# feathery antennae"]),
    B("Wing", "Body", None, sec=["# huge night wings"], mirror=True, near=False, tags=("wing",)),
    B("Fore", "Body", (0.26, -0.3, 1.32), P((0.64, -0.74, 1.56), (0.62, -1.04, 1.1), (0.5, -1.16, 0.8)),
      near=True, mirror=True, tags=("arm",)),
])

rig("Starwhale", "swim", [
    B("Body", "Root", (0, 0.0, 1.75), P((0, -1.1, 2.2), (0, 1.0, 2.2))),
    B("Head", "Body", (0, -0.9, 2.2), P((0, -1.45, 2.48)), near=False, tags=("head",)),
    B("Fin", "Body", None, sec=["# pectoral fins"], mirror=True, near=False, tags=("arm",)),
    B("Tail", "Body", None, sec=["# tail flukes"], tags=("tail",)),
], root_sec=["# stardust trail spiralling"])

rig("Leviathan", "rear", [
    B("Body", "Root", (0, 0.3, 0.0), [[(1.3, 0.3, 0.3), (0, 1.5, 0.3), (-1.3, 0.3, 0.3), (0, -0.9, 0.3), (1.3, 0.3, 0.3)],
                                      [(-0.5, 1.12, 0.3), (-0.68, 0.85, 0.75), (-0.4, 0.55, 1.6), (0.1, 0.32, 2.4),
                                       (0.18, 0.0, 3.0)]]),
    B("Head", "Body", (0.15, -0.1, 3.05), P((0, -0.51, 3.46), (0, -1.2, 3.4)), tags=("head",),
      sec=["# head: long horned skull", "# keel ridge along the snout", "# lower jaw hanging", "# eyes under heavy"]),
])

rig("Sentinel", "march", [
    B("Body", "Root", (0, 0.05, 2.0),
      [[(0, 0.05, 1.45), (0, 0.0, 3.0)], [(-1.25, 0.0, 2.9), (0, 0.0, 3.0), (1.25, 0.0, 2.9)]],
      sec=["# shoulders: stacked pauldrons"]),
    B("Head", "Body", (0, 0.0, 3.45), P((0, 0.0, 3.74)), tags=("head",), sec=["# floating helm"]),
    B("Arm", "Body", (1.1, 0.0, 2.72),
      P((1.24, 0.02, 2.4), (1.34, -0.02, 2.07), (1.44, -0.1, 1.7), (1.52, -0.22, 1.3), (1.52, -0.35, 0.85)),
      sec=["# shoulders: stacked pauldrons"], mirror=True, near=False, tags=("arm",)),
    B("Leg", "Body", (0.44, 0.06, 1.36),
      P((0.46, 0.05, 1.2), (0.52, 0.0, 0.81), (0.54, 0.0, 0.54), (0.56, -0.1, 0.27), (0.56, -0.5, 0.25)),
      sec=["# shoulders: stacked pauldrons"], mirror=True, near=False, tags=("leg",)),
])

rig("Ouroboros", "roll", [
    B("Hub", "Root", (0, 0, 1.98), P((0, 0, 1.98)), near=False),
    B("Ring", "Hub", (0, 0, 1.98), P((0, 0, 1.98)), near=True, tags=("head", "tail")),
], main="Ring", element_bone="Hub")

rig("Glitch", "quad", [
    B("Body", "Root", (0, 0.1, 1.95), P((0, -0.7, 2.26), (0, 0.8, 1.96))),
    B("Head", "Body", (0, -0.85, 2.4), P((0, -1.38, 2.64), (0, -1.92, 2.62), (0, -1.7, 2.17)), tags=("head",),
      sec=["# face: pixel eyes"]),
    B("LegL1", "Body", (0.36, -0.5, 1.6), P((0.42, -0.62, 0.96), (0.42, -0.72, 0.14), (0.42, -0.84, 0.06)),
      near=True, tags=("leg",), mirror=True),
    B("LegL2", "Body", (0.38, 0.82, 1.62), P((0.42, 1.24, 1.05), (0.42, 1.02, 0.46), (0.42, 1.0, 0.12), (0.42, 0.96, 0.06)),
      near=True, tags=("leg",), mirror=True),
    B("Tail", "Body", (0, 1.15, 2.0), sec=["# tail: a chain of cubes"], tags=("tail",)),
], step="constant")


# ---------------------------------------------------------------- v0.4: the 32 new bodies
# Their rigs live in rigs_v04_a.py .. rigs_v04_d.py (one per body module, sam/bodies_v04_<x>.py). Each defines
# its rigs with rig(...) from this module and may add WALK_TWEAKS = {body: dict(...)} (per-body walk settings,
# merged into walks.BODY).
WALK_TWEAKS = {}


def _load_v04():
    import importlib
    for name in ("rigs_v04_a", "rigs_v04_b", "rigs_v04_c", "rigs_v04_d"):
        try:
            mod = importlib.import_module(name)
        except ModuleNotFoundError as e:
            if e.name != name:
                raise
            continue
        WALK_TWEAKS.update(getattr(mod, "WALK_TWEAKS", {}))


_load_v04()
