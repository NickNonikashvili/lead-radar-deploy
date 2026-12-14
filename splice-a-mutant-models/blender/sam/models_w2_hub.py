"""World redesign: the Hub (Helix Tower, spawn, quest board, Gateway, Sky Climb, daily chest)."""
import math

from mathutils import Vector, Matrix

from .core import model, align, catmull
from . import w2kit as K

CAT = "W2_Hub"
CYAN = K.ACCENT["hub"]


@model("Hub_HelixTower", CAT, "The island's landmark: a glass seed-vault drum at the base, a tapered graphite spire "
                              "wrapped in a DNA helix, and a big glass seed on a crown of ribs. Top deck at 66 studs.")
def helix_tower(b):
    DECK = 66.0
    DRUM_R, DRUM_H = 8.2, 8.0
    # podium: two octagonal tiers
    z = K.round_plinth(b, (0, 0, 0), 13.0, 0.9, segs=8)
    z = K.round_plinth(b, (0, 0, z - 0.02), 11.2, 0.7, color="SlabLight", segs=8)
    b.torus((0, 0, z + 0.1), 10.2, 0.16, CYAN, cls="neon", segs=8, rsegs=4, rot=(0, 0, 22.5))
    z0 = z
    # the seed-vault drum: glass between graphite ribs, a bone band on top, glowing seeds inside
    b.cyl((0, 0, z0), DRUM_R, 0.8, "GraphiteDark", segs=24, bevel=0.2)
    b.cyl((0, 0, z0 + 0.6), DRUM_R - 0.25, DRUM_H - 1.6, "GlassGreen", cls="glass", alpha=0.35, segs=24, cap=False)
    for i in range(12):
        a = math.radians(i * 30 + 15)
        b.box((math.cos(a) * DRUM_R, math.sin(a) * DRUM_R, z0 + DRUM_H * 0.5), (0.8, 0.8, DRUM_H - 0.2), "Graphite",
              rot=K.rotz(i * 30 + 15), bevel=0.15)
    b.cyl((0, 0, z0 + DRUM_H - 1.1), DRUM_R + 0.35, 1.3, "Panel", segs=24, bevel=0.25)
    b.torus((0, 0, z0 + DRUM_H - 0.45), DRUM_R + 0.38, 0.12, CYAN, cls="neon", segs=48, rsegs=4)
    b.cyl((0, 0, z0 + 0.7), 5.6, 1.0, "Verdigris", segs=24, bevel=0.2)
    for i in range(6):
        a = math.radians(i * 60)
        p = Vector((math.cos(a) * 3.8, math.sin(a) * 3.8, z0 + 2.4))
        b.cyl(p - Vector((0, 0, 0.7)), 0.55, 1.0, "GraphiteDark", segs=10)
        b.ico(p + Vector((0, 0, 0.6)), 0.75, ("NeonGreen", "NeonMint", "NeonCyan")[i % 3], subdiv=1, cls="neon")
    K.moss(b, (DRUM_R * 0.7, -DRUM_R * 0.7, z0 + DRUM_H + 0.2), 1.6, seed=3)
    K.moss(b, (-DRUM_R * 0.8, DRUM_R * 0.5, z0 + DRUM_H + 0.2), 1.3, seed=7)
    # four short fins tie the drum to the podium
    for i in range(4):
        ang = 45 + 90 * i
        a = math.radians(ang)
        d = Vector((math.cos(a), math.sin(a), 0))
        b.extrude([(0, 0), (3.6, 0), (0.0, 5.6)], 0.9, "Graphite", loc=d * DRUM_R + Vector((0, 0, z0)),
                  rot=K.rotz(ang) @ Matrix.Rotation(math.radians(90), 3, "X"), bevel=0.15)
        K.vine(b, [d * (DRUM_R + 3.2) + Vector((0, 0, z0 + 0.3)), d * (DRUM_R + 1.0) + Vector((0, 0, z0 + 3.6)),
                   d * (DRUM_R + 0.4) + Vector((0.4, 0, z0 + 6.4))], r=0.17, pods=2)
    zc = z0 + DRUM_H + 0.2
    # tapered core with bone bands
    prof = [(5.4, zc - 0.4), (5.2, zc + 2.0), (4.4, 30.0), (3.8, DECK - 6.0), (4.4, DECK - 3.2), (8.0, DECK - 1.4)]
    b.lathe([(0.0, prof[0][1])] + prof + [(0.0, prof[-1][1])], "Graphite", segs=24)
    for zz in range(int(zc) + 6, int(DECK) - 8, 9):
        r_ = 5.4 - (zz - zc) / (DECK - 6 - zc) * 1.6
        b.cyl((0, 0, zz), r_ + 0.35, 0.9, "Panel", segs=24, bevel=0.2)
    # the helix: two bone strands with neon rungs (cyan / green)
    # (own part so the code can pulse the rungs; don't rotate it: the Sky Climb arms pass through it)
    b.set_group("Hub_HelixTower_Helix")
    K.helix(b, (0, 0, zc + 0.6), 6.6, DECK - 4.6 - zc, 3.25, 0.7, rung_every=2.1, rung_cols=("NeonCyan", "NeonGreen"),
            steps_per_turn=26, rung_r=0.24)
    b.set_group("Hub_HelixTower")
    # top deck: a round platform with a railing (the chest sits on its front edge)
    b.cyl((0, 0, DECK - 1.0), 9.4, 1.0, "GraphiteDark", segs=32, bevel=0.25)
    b.cyl((0, 0, DECK - 0.06), 9.0, 0.06, "Slab", segs=32)
    b.torus((0, 0, DECK - 0.5), 9.45, 0.14, CYAN, cls="neon", segs=48, rsegs=4)
    # the Sky Climb arrives from compass 144 deg (world) with the tower at yaw 180: local maths angle 234 deg.
    # A landing arm reaches out towards the last step; the railing opens there.
    ARM = 234.0
    K.ring_railing(b, (0, 0), 9.0, DECK, h=2.2, n=24, gap=(ARM, 14))
    a = math.radians(ARM)
    d = Vector((math.cos(a), math.sin(a), 0))
    side = Vector((-d.y, d.x, 0))
    mid = d * 11.6 + Vector((0, 0, DECK - 0.5))
    b.box(mid, (5.6, 3.4, 1.0), "GraphiteDark", rot=K.rotz(ARM), bevel=0.2)
    b.box(mid + Vector((0, 0, 0.47)), (5.2, 3.0, 0.06), "Slab", rot=K.rotz(ARM), bevel=0.02)
    K.beam(b, d * 7.0 + Vector((0, 0, DECK - 5.0)), d * 13.6 + Vector((0, 0, DECK - 1.0)), 0.7, "Graphite")
    for s_ in (-1, 1):
        K.glow_strip(b, d * 9.2 + side * s_ * 1.72 + Vector((0, 0, DECK - 0.5)),
                     d * 14.3 + side * s_ * 1.72 + Vector((0, 0, DECK - 0.5)), 0.1, CYAN)
    # crown: four verdigris ribs from the deck rim hold the big glass seed over the middle
    SEED_Z, SEED_R = DECK + 12.5, 5.6
    for i in range(4):
        ang = 0 + 90 * i
        a = math.radians(ang)
        d2 = Vector((math.cos(a), math.sin(a), 0))
        p0 = d2 * 8.6 + Vector((0, 0, DECK))
        p1 = d2 * 8.4 + Vector((0, 0, DECK + 6.0))
        p2 = d2 * 5.6 + Vector((0, 0, SEED_Z - 2.6))
        p3 = d2 * 2.4 + Vector((0, 0, SEED_Z - SEED_R + 0.6))
        path = catmull([p0, p1, p2, p3], 4)
        b.tube(path, [0.55 - 0.2 * j / (len(path) - 1) for j in range(len(path))], "Verdigris", sides=8)
        b.box(p0 + Vector((0, 0, 0.5)), (1.6, 1.6, 1.0), "GraphiteDark", rot=K.rotz(ang), bevel=0.2)
        b.sphere(p1, 0.7, "VerdigrisLight", segs=10, rings=6)
    b.cyl((0, 0, SEED_Z - SEED_R - 0.6), 2.6, 1.2, "Graphite", r2=3.4, segs=16, bevel=0.2)
    b.sphere((0, 0, SEED_Z), (SEED_R, SEED_R, SEED_R * 1.12), "GlassGreen", cls="glass", alpha=0.4, segs=28, rings=16)
    b.ico((0, 0, SEED_Z - 0.6), 2.5, "NeonGreen", subdiv=1, cls="neon")
    b.ico((0.6, -0.4, SEED_Z + 1.9), 1.3, "NeonMint", subdiv=1, cls="neon")
    b.ico((-1.0, 0.7, SEED_Z + 0.9), 0.9, "NeonCyan", subdiv=1, cls="neon")
    b.cyl((0, 0, SEED_Z + SEED_R * 1.08), 1.4, 1.0, "Graphite", r2=0.6, segs=12)
    b.cone((0, 0, SEED_Z + SEED_R * 1.08 + 0.9), 0.55, 3.4, "Verdigris", segs=8)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.22), margin=1.02)
    b.meta["deck_height"] = DECK


@model("Hub_SpawnPad", CAT, "Spawn / arrival pad: a low hex pad with a cyan ring and a DNA inlay.")
def spawn_pad(b):
    b.cyl((0, 0, 0), 7.0, 0.5, "SlabDark", segs=6, bevel=0.18)
    b.cyl((0, 0, 0.48), 6.4, 0.2, "Slab", segs=6, bevel=0.06)
    b.torus((0, 0, 0.72), 5.2, 0.16, CYAN, rot=(0, 0, 30), segs=6, rsegs=4, cls="neon")
    b.cyl((0, 0, 0.66), 3.2, 0.12, "Verdigris", segs=6)
    # helix emblem flat on the pad
    for i in range(7):
        t = i / 6.0
        y = -2.4 + t * 4.8
        x = math.sin(t * math.pi * 2) * 1.0
        b.cyl((x, y, 0.75), 0.36, 0.08, "Panel", segs=10)
        b.cyl((-x, y, 0.75), 0.36, 0.08, "Panel", segs=10)
        K.rod(b, (x, y, 0.8), (-x, y, 0.8), 0.1, "NeonCyan" if i % 2 else "NeonGreen", segs=6, cls="neon")
    for i in range(6):
        a = math.radians(30 + 60 * i)
        b.box((math.cos(a) * 6.55, math.sin(a) * 6.55, 0.62), (1.4, 0.5, 0.3), "Graphite", rot=K.rotz(60 * i + 120),
              bevel=0.08)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.9))


@model("Hub_QuestBoard", CAT, "Quest Board: a graphite frame with a screen, a small canopy and pinned job cards.")
def quest_board(b):
    for x in (-3.9, 3.9):
        K.post(b, (x, 0, 0), 6.4, 0.7)
        b.box((x, 0, 0.3), (1.4, 1.4, 0.6), "SlabDark", bevel=0.18)
    K.board(b, (0, 0, 3.9), 7.6, 4.4, group="Hub_QuestBoard_Board", face="Screen")
    # pinned cards (paper) around the screen edge so it still reads as a board from far
    for i, (x, zz, rz) in enumerate(((-3.0, 5.6, 6), (-1.4, 5.75, -4), (1.6, 5.65, 3), (3.1, 2.1, -7))):
        b.box((x, -0.42, zz), (1.1, 0.06, 0.8), "Panel", rot=(0, rz, 0), bevel=0.02)
        b.sphere((x, -0.47, zz + 0.32), 0.1, "NeonGreen", cls="neon", segs=6, rings=4)
    # canopy
    b.box((0, -0.2, 6.9), (9.4, 2.4, 0.35), "Verdigris", rot=(-12, 0, 0), bevel=0.12)
    K.glow_strip(b, (-4.6, -1.35, 6.63), (4.6, -1.35, 6.63), 0.14, CYAN)
    # header plate
    b.box((0, -0.35, 6.25), (4.6, 0.3, 0.9), "Graphite", bevel=0.1)
    K.neon_text(b, "QUESTS", (0, -0.55, 6.25), 0.62, "NeonGreen", depth=0.12)
    K.moss(b, (3.8, 0.1, 7.1), 0.7, seed=2)
    b.meta["render"] = dict(view=(0.45, -1.0, 0.3))


@model("Hub_Gateway", CAT, "Gateway: one frame with two portal rings (Mutant Simulator on the left, Feral Wilds on "
                           "the right), name boards above each.")
def gateway(b):
    W = 44.0
    K.plinth(b, (0, 0, 0), (W + 2, 9.0, 0.7))
    for side, label, acc in ((-1, "SIMULATOR", "NeonCyan"), (1, "FERAL WILDS", "NeonOrange")):
        cx = side * 11.0
        grp = "Hub_Gateway_Portal%s" % ("Sim" if side < 0 else "Wilds")
        # portal ring: a thick verdigris torus with graphite clamps
        b.torus((cx, 0, 9.2), 7.0, 0.9, "Graphite", rot=(90, 0, 0), segs=40, rsegs=10)
        b.torus((cx, -0.45, 9.2), 6.2, 0.28, acc, rot=(90, 0, 0), segs=40, rsegs=6, cls="neon")
        old = b.group
        b.set_group(grp)
        b.cyl((cx, 0.15, 9.2), 6.1, 0.12, "DNA" if side < 0 else "Orange", rot=(90, 0, 0), segs=40, cls="glass",
              alpha=0.55)
        b.set_group(old)
        for k in range(6):
            a = math.radians(30 + 60 * k)
            p = Vector((cx + math.cos(a) * 7.0, 0, 9.2 + math.sin(a) * 7.0))
            b.box(p, (1.4, 2.0, 1.4), "GraphiteDark", rot=(0, -math.degrees(a), 0), bevel=0.2)
        # foot blocks
        b.box((cx - 4.6, 0, 1.6), (2.6, 3.4, 2.2), "Graphite", bevel=0.3)
        b.box((cx + 4.6, 0, 1.6), (2.6, 3.4, 2.2), "Graphite", bevel=0.3)
        # name board above the ring
        K.board(b, (cx, 0, 18.4), 13.0, 2.6, group="Hub_Gateway_Sign%s" % ("Sim" if side < 0 else "Wilds"),
                face="Screen")
        K.neon_text(b, label, (cx, -0.45, 18.4), 1.35 if side < 0 else 1.15, acc, depth=0.16)
    # the central spine between the two rings: a pylon with the island name
    b.box((0, 0, 7.5), (3.6, 4.2, 15.0), "Graphite", bevel=0.4)
    b.box((0, 0, 15.4), (4.4, 5.0, 0.8), "Verdigris", bevel=0.2)
    K.glow_strip(b, (0, -2.15, 1.5), (0, -2.15, 13.8), 0.3, CYAN)
    K.helix(b, (0, -2.6, 15.8), 1.1, 6.0, 1.5, 0.22, rung_every=0.9, steps_per_turn=20)
    b.sphere((0, -2.6, 22.6), 0.8, "NeonCyan", cls="neon", segs=12, rings=8)
    # top beam joining everything
    b.box((0, 0, 20.4), (W - 6, 3.0, 1.1), "GraphiteDark", bevel=0.3)
    for x in (-21, 21):
        b.box((x, 0, 10.6), (2.4, 3.6, 20.4), "Graphite", bevel=0.35)
        b.box((x, 0, 21.1), (3.2, 4.2, 0.9), "Verdigris", bevel=0.2)
        K.moss(b, (x, 0, 21.55), 1.3, seed=int(x))
        K.vine(b, [(x - 1.2, -1.9, 21), (x - 1.4, -2.0, 15), (x - 0.9, -1.9, 8)], r=0.2, pods=3)
    b.meta["render"] = dict(view=(0.35, -1.0, 0.22), margin=1.0)


STEP_TOP = 3.0   # every Sky Climb piece stands on z = 0 and its walking surface is 3 studs up


def _climb_arm(b, x0, reach, T):
    """Bracket arm from under a step to the tower (the tower is towards local -X; its clamp ends at x = -reach)."""
    zt = T - 1.25
    K.beam(b, (x0, 0, zt), (-reach + 0.4, 0, zt), 0.7, "Graphite", d=0.9)
    K.beam(b, (-reach + 0.8, 0, T - 4.2), (x0 - 0.2, 0, zt - 0.3), 0.45, "GraphiteDark")
    b.box((-reach + 0.3, 0, T - 2.4), (0.6, 1.8, 3.2), "Verdigris", bevel=0.15)
    K.glow_strip(b, (x0 - 0.3, -0.47, zt), (-reach + 1.0, -0.47, zt), 0.08, CYAN)


@model("Climb_Pad", CAT, "Sky Climb: round step, 4.2 across, on a bracket arm that reaches 11.9 studs back to the "
                         "tower (towards the step's right, local -X). Walking surface 3 studs above the pivot.")
def climb_pad(b):
    T = STEP_TOP
    _climb_arm(b, -1.2, 11.9, T)
    b.cyl((0, 0, T - 1.5), 1.0, 0.7, "GraphiteDark", r2=1.9, segs=16)
    b.cyl((0, 0, T - 0.9), 2.1, 0.9, "Graphite", segs=20, bevel=0.2)
    b.cyl((0, 0, T - 0.04), 1.85, 0.06, "Slab", segs=20)
    b.torus((0, 0, T - 0.45), 2.12, 0.1, CYAN, cls="neon", segs=28, rsegs=4)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.6))


@model("Climb_Beam", CAT, "Sky Climb: narrow beam step, 7 long and 1.6 wide, on a bracket arm that reaches 13.9 "
                          "studs back to the tower (local -X). Walking surface 3 studs above the pivot.")
def climb_beam(b):
    T = STEP_TOP
    _climb_arm(b, -0.4, 13.9, T)
    b.box((0, 0, T - 0.45), (1.6, 7.0, 0.9), "Graphite", bevel=0.2)
    b.box((0, 0, T - 0.02), (1.3, 6.6, 0.06), "Slab", bevel=0.02)
    for y in (-3.4, 3.4):
        b.box((0, y, T - 0.45), (1.75, 0.3, 0.6), "Verdigris", bevel=0.08)
    K.glow_strip(b, (0.82, -3.2, T - 0.45), (0.82, 3.2, T - 0.45), 0.1, CYAN)
    K.glow_strip(b, (-0.82, -3.2, T - 0.45), (-0.82, 3.2, T - 0.45), 0.1, CYAN)
    b.meta["render"] = dict(view=(0.6, -1.0, 0.6))


@model("Climb_Ledge", CAT, "Sky Climb: wide ledge, 6 x 3.4, a rest stop, on a bracket arm that reaches 11.9 studs "
                           "back to the tower (local -X). Walking surface 3 studs above the pivot.")
def climb_ledge(b):
    T = STEP_TOP
    _climb_arm(b, -2.6, 11.9, T)
    b.box((0, 0, T - 1.4), (3.0, 1.6, 1.0), "GraphiteDark", bevel=0.3)
    b.box((0, 0, T - 0.5), (6.0, 3.4, 1.0), "Graphite", bevel=0.35)
    b.box((0, 0, T - 0.02), (5.6, 3.0, 0.06), "Slab", bevel=0.05)
    K.moss(b, (2.2, 1.0, T), 0.7, seed=3)
    K.glow_strip(b, (-2.9, -1.72, T - 0.5), (2.9, -1.72, T - 0.5), 0.12, CYAN)
    b.meta["render"] = dict(view=(0.6, -1.0, 0.6))


@model("Hub_DailyChest", CAT, "The Sky Climb reward chest on the tower deck: graphite and brass, glowing seams.")
def daily_chest(b):
    b.box((0, 0, 1.0), (4.2, 2.8, 2.0), "Graphite", bevel=0.3)
    b.set_group("Hub_DailyChest_Lid")
    b.box((0, 0, 2.45), (4.3, 2.9, 0.9), "Graphite", bevel=0.35)
    b.box((0, 0, 2.95), (3.6, 2.2, 0.35), "Verdigris", bevel=0.12)
    b.set_group("Hub_DailyChest")
    for x in (-1.75, 1.75):
        b.box((x, 0, 1.6), (0.4, 3.0, 3.1), "Brass", bevel=0.1)
    K.glow_strip(b, (-2.0, -1.45, 2.02), (2.0, -1.45, 2.02), 0.14, "NeonGold")
    b.box((0, -1.5, 1.7), (0.9, 0.3, 1.0), "Brass", bevel=0.1)
    b.sphere((0, -1.66, 1.75), 0.24, "NeonGold", cls="neon", segs=8, rings=6)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.5))
