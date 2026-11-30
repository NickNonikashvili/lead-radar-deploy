"""AFTERSKY monsters: The Rootwild (Lv 40-150), a forest grown over a city.
Barkback Boar, Lantern Moth, Thorn Wolf, Paper Dryad, Root Hollowed, BOSS The Antlered Unwritten.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/generators/monsters_a_rootwild.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_a_lib import *
from monsters_a_lib import _co_nrm
from monsters_a_graveyard import place_axes, feather, hollowed_eyes, ink_wound, shard
from monsters_a_towking import between

CAT = "Monsters/Rootwild"


def build_quad(chain, legs, color, seed=0, lumpy=0.03, sub=2, leg_sub=1, name="body"):
    """chain: [(pt, radius, name?), ...] from tail tip to nose (single spine). legs: [(attach_name, pts, radii)]."""
    sk = Skel()
    c0 = chain[0]
    i = sk.add(c0[0], c0[1], c0[2] if len(c0) > 2 else None)
    sk.chain(i, [c[0] for c in chain[1:]], [c[1] for c in chain[1:]],
             names=[c[2] if len(c) > 2 else None for c in chain[1:]], sub=sub)
    for attach, pts, radii in legs:
        sk.chain(attach, pts, radii, sub=leg_sub)
    return sk.build(color, subdiv=2, lumpy=lumpy, seed=seed, name=name), sk


def hoof(p, direction=(0, -1, 0), s=1.0, color="horn"):
    """cloven hoof: two toe wedges"""
    out = []
    d = Vector(direction).normalized()
    side = Vector((-d.y, d.x, 0))
    for sx in (1, -1):
        h = cone(0.11 * s, 0.32 * s, color=color, segs=8, name="hoof", scale=(1.0, 1.6, 1.0))
        move(h, rot=(180, 0, 0))
        q = Vector((0, -1, 0)).rotation_difference(d)
        h.data.transform(q.to_matrix().to_4x4())
        move(h, loc=tuple(Vector(p) + side * sx * 0.07 * s + d * 0.05 * s + Vector((0, 0, 0.14 * s))))
        out.append(h)
    return out


def leaf_shape(L, W, color, thick=0.02, name="leaf"):
    o = [(0, 0), (L * 0.25, -W * 0.45), (L * 0.6, -W * 0.5), (L, 0.0), (L * 0.6, W * 0.5), (L * 0.25, W * 0.45)]
    return blade(o, thickness=thick, spine=0.0, flat=0.2, color=color, name=name)


def branch_tree(p0, d0, length, radius, depth, rnd, out_tubes, tips, color="bark", spread=35, up=(0, 0, 1),
                children=2, segs=6, droop=0.0):
    """Recursive branching (antlers, roots). Appends tubes; records tip points."""
    d0 = Vector(d0).normalized()
    p0 = Vector(p0)
    mid = p0 + d0 * length * 0.5 + Vector((rnd.uniform(-0.1, 0.1), rnd.uniform(-0.1, 0.1), -droop)) * length
    p1 = p0 + d0 * length + Vector((0, 0, -droop * length * 1.5))
    r1 = radius * 0.62
    out_tubes.append(tube([tuple(p0), tuple(mid), tuple(p1)], [radius, radius * 0.8, r1], color=color, segs=segs,
                          smooth=2, name="branch"))
    if depth <= 0:
        tips.append((p1, (p1 - mid).normalized()))
        return
    for k in range(children):
        ax = d0.orthogonal().normalized()
        ax = Matrix.Rotation(rnd.uniform(0, 6.28), 3, d0) @ ax
        ang = math.radians(rnd.uniform(spread * 0.6, spread * 1.2)) * (1 if k % 2 == 0 else -1)
        nd = (Matrix.Rotation(ang, 3, ax) @ d0 + Vector(up) * 0.25).normalized()
        branch_tree(p1, nd, length * rnd.uniform(0.6, 0.8), r1, depth - 1, rnd, out_tubes, tips, color, spread, up,
                    children, max(4, segs - 1), droop)


def paper_crane(center, size, color="ma_paper_clean", yaw=0.0):
    """origami crane from flat triangles"""
    parts = []
    b = slab([(0, -0.5), (0.25, 0), (0, 0.5), (-0.25, 0)], thickness=0.02, color=color, name="crane_body")
    move(b, rot=(90, 0, 0))
    parts.append(b)
    for sx in (1, -1):
        w = slab([(0, -0.25), (sx * 0.9, 0.15), (0, 0.3)], thickness=0.015, color=color, name="crane_wing")
        move(w, rot=(sx * 20, 0, 0), loc=(0, 0, 0.05))
        parts.append(w)
    nk = slab([(0, 0), (0.08, 0.0), (0.05, 0.7), (0.0, 0.75)], thickness=0.015, color=color, name="crane_neck")
    move(nk, rot=(90, 0, 90), loc=(0, -0.3, 0))
    move(nk, rot=(-50, 0, 0))
    tl = slab([(0, 0), (0.08, 0.0), (0.05, 0.6), (0.0, 0.6)], thickness=0.015, color=color, name="crane_tail")
    move(tl, rot=(90, 0, -90), loc=(0, 0.3, 0))
    move(tl, rot=(50, 0, 0))
    parts += [nk, tl]
    for o in parts:
        move(o, scale=(size, size, size), rot=(0, 0, yaw), loc=center)
    return parts


# =====================================================================================================
# BARKBACK BOAR
# =====================================================================================================
def barkback_boar():
    s = 1.0
    chain = [((0, 2.75, 1.9), 0.06), ((0, 2.45, 2.25), 0.12), ((0, 2.1, 2.45), (0.7, 0.72), "Rump"),
             ((0, 1.55, 2.7), (0.92, 0.95), "Hips"), ((0, 0.4, 2.95), (1.0, 1.05), "Back"),
             ((0, -0.85, 3.2), (1.0, 1.12), "Withers"), ((0, -1.7, 2.85), (0.8, 0.85), "Neck"),
             ((0, -2.35, 2.5), (0.72, 0.74), "HeadBase"), ((0, -2.95, 2.15), (0.55, 0.52)),
             ((0, -3.45, 1.8), (0.36, 0.32)), ((0, -3.72, 1.65), (0.3, 0.26), "Snout")]
    legs = []
    J = {}
    for side, L in ((1, "L"), (-1, "R")):
        fl = [(side * 0.62, -1.0, 2.45), (side * 0.66, -0.82, 1.5), (side * 0.6, -1.0, 0.78), (side * 0.58, -1.12, 0.32),
              (side * 0.58, -1.2, 0.16)]
        hl = [(side * 0.66, 1.75, 2.3), (side * 0.7, 1.25, 1.5), (side * 0.62, 1.85, 0.85), (side * 0.6, 1.68, 0.32),
              (side * 0.6, 1.6, 0.16)]
        legs.append(("Withers", fl, [(0.52, 0.58), (0.28, 0.3), 0.17, 0.14, 0.13]))
        legs.append(("Hips", hl, [(0.62, 0.68), (0.34, 0.36), 0.17, 0.14, 0.13]))
        J[L] = (fl, hl)
    body, sk = build_quad(chain, legs, "ma_boar_fur", seed=2, lumpy=0.04)
    ops = [("push", (0, 0.2, 2.1), (1.1, 1.6, 0.6), (0, 0, -0.15)),        # belly sag
           ("bulge", (0, -0.9, 3.9), (0.9, 1.0, 0.6), 0.15),              # shoulder hump
           ("bulge", (0.62, -2.55, 2.35), 0.4, 0.08), ("bulge", (-0.62, -2.55, 2.35), 0.4, 0.08),   # cheeks
           ("bulge", (0.4, -2.78, 2.58), 0.15, -0.05), ("bulge", (-0.4, -2.78, 2.58), 0.15, -0.05)]   # eye sockets
    for side in (1, -1):
        ops += [("bulge", (side * 0.75, 1.6, 2.4), 0.6, 0.1), ("bulge", (side * 0.7, -0.95, 2.4), 0.5, 0.08)]
    sculpt(body, ops)
    parts = [body]
    # snout disc with nostrils, tusks, ears, eyes
    disc = cyl(0.27, 0.12, color="ma_rat_skin", segs=16, name="snout_disc", scale=(1.0, 1.0, 1.0))
    orient_ob(disc, (0, -3.9, 1.63), (0, -1, -0.15))
    nost = [cyl(0.06, 0.06, color="soot", segs=8, name="nostril") for _ in (0, 1)]
    for k, sx in enumerate((1, -1)):
        orient_ob(nost[k], (sx * 0.1, -3.96, 1.63), (0, -1, -0.15))
    tusks = []
    for sx in (1, -1):
        tusks.append(tube([(sx * 0.26, -3.3, 1.55), (sx * 0.5, -3.55, 1.72), (sx * 0.58, -3.5, 2.07), (sx * 0.47, -3.2, 2.27)],
                          [0.08, 0.07, 0.05, 0.01], color="tooth", segs=8, smooth=3, name="tusk"))
    ears = []
    for sx in (1, -1):
        e = cone(0.22, 0.6, color="ma_boar_fur", segs=10, name="ear", scale=(1.0, 0.35, 1.0))
        move(e, rot=(-30, 0, sx * -40), loc=(sx * 0.52, -2.05, 3.2))
        ears.append(e)
    eyes = [sphere(0.075, loc=(sx * 0.42, -2.78, 2.55), color="glow_amber", segs=10, rings=6) for sx in (1, -1)]
    jaw = sphere(1.0, segs=12, rings=8, color="ma_boar_fur", scale=(0.36, 0.65, 0.2), name="jaw")
    move(jaw, rot=(-25, 0, 0), loc=(0, -3.05, 1.5))
    parts += [disc] + nost + tusks + ears + eyes + [jaw]
    # bark armour plates over the back (the barkhide), moss, twigs with leaves, a shelf fungus
    bark = pages_on(body, 44, 0.7, ["bark", "bark_dark", "ma_root", "bark"], seed=5,
                    region=lambda x, y, z: z > 2.95 and -1.9 < y < 2.2, lift=0.05, thick=0.14, curl=35, jag=0.22)
    moss = pages_on(body, 10, 0.5, ["moss"], seed=6, region=lambda x, y, z: z > 3.3, lift=0.12, thick=0.05, curl=5)
    twigs, leaves = [], []
    rnd = random.Random(4)
    for k in range(4):
        b0 = Vector((rnd.uniform(-0.45, 0.45), -0.9 + k * 0.75, 3.95 - abs(k - 1.5) * 0.08))
        tb, tips = [], []
        branch_tree(b0, (rnd.uniform(-0.5, 0.5), rnd.uniform(0.3, 0.7), 1.0), rnd.uniform(0.35, 0.55), 0.06, 2, rnd, tb,
                    tips, color="bark_dark", spread=45, segs=5)
        twigs += tb
        for p, d in tips:
            for j in range(2):
                lf = leaf_shape(0.32, 0.17, rnd.choice(["leaf", "leaf_dark", "leaf_dead"]))
                place_axes(lf, tuple(p), tuple((d + Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0))).normalized()),
                           (rnd.uniform(-1, 1), 0.3, 1))
                leaves.append(lf)
    fungus = []
    for k, (y, z) in enumerate(((0.6, 2.9), (0.75, 2.62), (0.45, 2.4))):
        loc, nrm = hit(body, (2.5, y, z), (-1, 0, 0))
        if loc is not None:
            f = cyl(0.32 - k * 0.07, 0.07, color="mushroom", segs=12, name="fungus", scale=(1.0, 1.0, 1.0))
            orient_ob(f, tuple(loc + nrm * 0.12), (0.2, 0, 1))
            fungus.append(f)
    bristles = []
    for k in range(12):
        y = -2.0 + k * 0.22
        z = 3.75 - abs(y + 0.8) * 0.15
        b = cone(0.06, 0.45 + 0.1 * (k % 3), color="fur_dark", segs=5, name="bristle")
        move(b, rot=(-35, rnd.uniform(-15, 15), 0), loc=(rnd.uniform(-0.08, 0.08), y, z))
        bristles.append(b)
    parts += bark + moss + twigs + leaves + fungus + bristles
    feet = []
    for side, L in ((1, "L"), (-1, "R")):
        fl, hl = J[L]
        feet += hoof((fl[-1][0], fl[-1][1] - 0.05, 0.0), s=1.3, color="bone_dark")
        feet += hoof((hl[-1][0], hl[-1][1] - 0.05, 0.0), s=1.3, color="bone_dark")
    tail = tube([(0, 2.7, 2.2), (0.08, 2.9, 1.8), (0.05, 2.95, 1.4)], [0.08, 0.05, 0.03], color="ma_boar_fur", segs=6,
                smooth=2, name="tail")
    tuft = cone(0.1, 0.3, loc=(0.05, 2.95, 1.25), rot=(180, 0, 0), color="fur_dark", segs=6)
    parts += feet + [tail, tuft]
    rig = [make_bone("Spine", (0, 2.1, 2.45), (0, 0.4, 2.95), parts=[tail, tuft]),
           make_bone("Chest", (0, 0.4, 2.95), (0, -0.85, 3.2), parent="Spine"),
           make_bone("Neck", (0, -0.85, 3.2), (0, -2.35, 2.45), parent="Chest"),
           make_bone("Head", (0, -2.35, 2.45), (0, -3.8, 1.5), parent="Neck", parts=[disc] + nost + tusks + ears + eyes),
           make_bone("Jaw", (0, -2.7, 1.6), (0, -3.5, 1.25), parent="Head", parts=[jaw])]
    for side, L in ((1, "L"), (-1, "R")):
        fl, hl = J[L]
        rig += [make_bone(f"LegF{L}_Upper", fl[0], fl[1], parent="Chest"),
                make_bone(f"LegF{L}_Lower", fl[1], fl[2], parent=f"LegF{L}_Upper"),
                make_bone(f"LegF{L}_Foot", fl[2], fl[4], parent=f"LegF{L}_Lower"),
                make_bone(f"LegB{L}_Upper", hl[0], hl[1], parent="Spine"),
                make_bone(f"LegB{L}_Lower", hl[1], hl[2], parent=f"LegB{L}_Upper"),
                make_bone(f"LegB{L}_Foot", hl[2], hl[4], parent=f"LegB{L}_Lower")]
    auto_parts(rig, bark + moss + twigs + leaves + fungus + bristles + feet)
    export(parts, "Barkback_Boar", CAT, rig=rig,
           roblox="Rigged quadruped (bones). Bark plates/twigs bound rigidly to spine bones. Eyes = _Glow (Neon amber).",
           notes="Ashborn. A massive wild boar whose back has grown a hide of bark plates, moss, twigs and a shelf "
                 "fungus; bristle mane, curved tusks. ~6.8 studs long, 4 studs at the shoulder hump.")


# =====================================================================================================
# THORN WOLF
# =====================================================================================================
def thorn_wolf():
    chain = [((0.55, 4.45, 1.3), 0.06), ((0.4, 3.95, 1.75), (0.17, 0.17)), ((0.15, 3.25, 2.5), (0.2, 0.21)),
             ((0, 2.55, 3.0), (0.17, 0.18)), ((0, 2.1, 3.15), (0.58, 0.64), "Hips"), ((0, 1.0, 3.15), (0.52, 0.57), "Waist"),
             ((0, -0.3, 3.35), (0.7, 0.88), "Chest"), ((0, -1.0, 3.4), (0.6, 0.7), "Withers"),
             ((0, -1.55, 3.15), (0.46, 0.5), "Neck"), ((0, -2.0, 2.92), (0.52, 0.48), "Skull"),
             ((0, -2.42, 2.74), (0.33, 0.29)), ((0, -2.78, 2.62), (0.2, 0.18)), ((0, -2.98, 2.58), (0.11, 0.11), "Nose")]
    legs, J = [], {}
    for side, L in ((1, "L"), (-1, "R")):
        st = 0.25 * side
        fl = [(side * 0.45, -0.75, 2.75), (side * 0.47, -0.45 + st, 1.75), (side * 0.43, -0.7 + st, 0.58),
              (side * 0.43, -0.85 + st, 0.14)]
        hl = [(side * 0.48, 2.0, 2.75), (side * 0.52, 1.35 - st, 1.85), (side * 0.48, 2.35 - st, 0.95),
              (side * 0.47, 2.0 - st, 0.14)]
        legs.append(("Withers", fl, [(0.38, 0.46), (0.2, 0.23), 0.12, (0.12, 0.1)]))
        legs.append(("Hips", hl, [(0.46, 0.56), (0.24, 0.28), 0.12, (0.12, 0.1)]))
        J[L] = (fl, hl)
    body, sk = build_quad(chain, legs, "ma_wolf_fur", seed=7, lumpy=0.035)
    ops = [("push", (0, 1.0, 2.6), (0.6, 0.8, 0.4), (0, 0, 0.18)),          # tucked belly
           ("bulge", (0.0, -0.6, 2.8), (0.5, 0.6, 0.5), 0.08),
           ("bulge", (0.25, -2.3, 2.98), 0.13, -0.04), ("bulge", (-0.25, -2.3, 2.98), 0.13, -0.04),
           ("ridge", (0, -2.0, 3.3), (0, -2.7, 2.85), 0.08, 0.03), ("bulge", (0, -1.9, 3.3), (0.35, 0.3, 0.2), 0.05)]
    for side in (1, -1):
        ops += [("bulge", (side * 0.55, 1.9, 2.55), 0.45, 0.07), ("bulge", (side * 0.5, -0.8, 2.6), 0.38, 0.06)]
    sculpt(body, ops)
    parts = [body]
    # shaggy ruff + mane (fur shell with tattered edge)
    ruff = garment(body, lambda x, y, z: -1.9 < y < -0.4 and z > 2.6, "ma_wolf_fur", offset=0.1, thick=0.06, tatter=0.35,
                   seed=3, noise=0.06, name="ruff", dec=0.6)
    jaw = tube([(0, -2.2, 2.52), (0, -2.55, 2.42), (0, -2.88, 2.34)], [0.2, 0.15, 0.09], color="ma_wolf_fur", segs=8,
               smooth=2, flat=0.6, name="jaw")
    teeth = []
    for sx in (1, -1):
        for k, (y, L) in enumerate(((-2.8, 0.2), (-2.62, 0.1), (-2.48, 0.08))):
            t = cone(0.035 if k else 0.045, L, color="tooth", segs=6, name="tooth")
            move(t, rot=(180, 0, 0), loc=(sx * 0.1, y, 2.48))
            teeth.append(t)
            t2 = cone(0.03, L * 0.8, color="tooth", segs=6, name="tooth")
            move(t2, loc=(sx * 0.09, y + 0.05, 2.36))
            teeth.append(t2)
    nose = sphere(0.11, loc=(0, -3.07, 2.62), color="soot", segs=10, rings=6, scale=(1.2, 0.9, 0.8))
    ears = []
    for sx in (1, -1):
        e = cone(0.2, 0.58, color="ma_wolf_fur", segs=8, name="ear", scale=(1.0, 0.45, 1.0))
        move(e, rot=(-15, 0, sx * -18), loc=(sx * 0.3, -1.82, 3.45))
        ears.append(e)
    eyes = [sphere(0.065, loc=(sx * 0.25, -2.33, 2.98), color="glow_green", segs=10, rings=6) for sx in (1, -1)]
    parts += [ruff, jaw, nose] + teeth + ears + eyes
    # paws
    paws = []
    for side, L in ((1, "L"), (-1, "R")):
        fl, hl = J[L]
        for p in (fl[-1], hl[-1]):
            paws += toes((p[0], p[1] - 0.12, 0.08), (0, -1, 0), 4, 0.24, 0.26, 0.065, "ma_wolf_fur", claws="obsidian",
                         down=0.03)
    parts += paws
    # thorn briars: vines spiralling around legs, neck and tail, thorns pointing out
    vines, thorns = [], []
    rnd = random.Random(9)
    vine_paths = []
    for side, L in ((1, "L"), (-1, "R")):
        fl, hl = J[L]
        vine_paths.append((helix_around([fl[0], fl[1]], 0.36, 1.1, phase=side, n=14, smooth_n=1), 0.04))
        vine_paths.append((helix_around([hl[0], hl[1]], 0.42, 1.0, phase=side * 2, n=14, smooth_n=1), 0.04))
    vine_paths.append((helix_around([(0, -0.6, 3.4), (0, -1.5, 3.2), (0, -1.9, 3.0)], 0.6, 1.5, n=24, smooth_n=2), 0.05))
    vine_paths.append((helix_around([(0, 1.6, 3.25), (0, 0.2, 3.35), (0, -0.6, 3.45)], 0.7, 1.3, phase=1, n=30,
                                    smooth_n=2), 0.05))
    vine_paths.append((helix_around([(0, 2.55, 3.0), (0.15, 3.25, 2.5), (0.4, 3.95, 1.75)], 0.2, 1.6, n=20, smooth_n=2),
                       0.03))
    for pts, r in vine_paths:
        vines.append(tube(pts, r, color="bark_dark", segs=5, name="briar"))
        P = [Vector(p) for p in pts]
        for k in range(2, len(P) - 1, 3):
            d = (P[k + 1] - P[k - 1]).normalized()
            out = d.orthogonal().normalized()
            out = Matrix.Rotation(rnd.uniform(0, 6.28), 3, d) @ out
            th = cone(r * 0.9, r * 4.5, color="thorn", segs=5, name="thorn")
            move(th, loc=(0, 0, r * 2.2))
            orient_ob(th, tuple(P[k]), tuple((out + d * 0.3).normalized()))
            thorns.append(th)
    # big thorn spikes erupting along the spine
    for k in range(9):
        y = -1.2 + k * 0.4
        z = 3.95 - abs(y - 0.2) * 0.12 - (0.3 if y > 1.3 else 0)
        L = 0.5 + 0.25 * math.sin(k * 1.7) ** 2
        th = cone(0.09, L, color="thorn", segs=6, name="spine_thorn")
        move(th, rot=(-30 - rnd.uniform(0, 20), rnd.uniform(-20, 20), 0), loc=(rnd.uniform(-0.1, 0.1), y, z + L * 0.3))
        thorns.append(th)
    parts += vines + thorns
    rig = [make_bone("Spine", (0, 2.1, 3.15), (0, -0.3, 3.35)),
           make_bone("Chest", (0, -0.3, 3.35), (0, -1.0, 3.4), parent="Spine"),
           make_bone("Neck", (0, -1.0, 3.4), (0, -2.0, 2.9), parent="Chest"),
           make_bone("Head", (0, -2.0, 2.9), (0, -3.15, 2.55), parent="Neck", parts=[nose] + ears + eyes + teeth[::2]),
           make_bone("Jaw", (0, -2.1, 2.55), (0, -3.0, 2.3), parent="Head", parts=[jaw] + teeth[1::2]),
           make_bone("Tail1", (0, 2.55, 3.0), (0.15, 3.25, 2.5), parent="Spine"),
           make_bone("Tail2", (0.15, 3.25, 2.5), (0.6, 4.6, 1.2), parent="Tail1")]
    for side, L in ((1, "L"), (-1, "R")):
        fl, hl = J[L]
        rig += [make_bone(f"LegF{L}_Upper", fl[0], fl[1], parent="Chest"),
                make_bone(f"LegF{L}_Lower", fl[1], fl[2], parent=f"LegF{L}_Upper"),
                make_bone(f"LegF{L}_Foot", fl[2], fl[3], parent=f"LegF{L}_Lower"),
                make_bone(f"LegB{L}_Upper", hl[0], hl[1], parent="Spine"),
                make_bone(f"LegB{L}_Lower", hl[1], hl[2], parent=f"LegB{L}_Upper"),
                make_bone(f"LegB{L}_Foot", hl[2], hl[3], parent=f"LegB{L}_Lower")]
    auto_parts(rig, paws + thorns)
    export(parts, "Thorn_Wolf", CAT, rig=rig,
           roblox="Rigged quadruped (bones). Briar vines skin-weighted, thorns bound to nearest bone. Eyes = _Glow (green).",
           notes="Ashborn. A lean grey wolf in a stalking pose, wrapped in thorny briars with thorn spikes erupting "
                 "along its spine, shaggy ruff, snarling jaw. ~8 studs long incl. tail, 3.5 studs at the shoulder.")


# =====================================================================================================
# LANTERN MOTH
# =====================================================================================================
def lantern_moth():
    Z = 2.6   # hover height of the thorax
    sk = Skel()
    a = sk.add((0, 2.55, Z - 1.55), 0.18, "AbdTip")
    sk.chain(a, [(0, 2.0, Z - 0.95), (0, 1.35, Z - 0.45), (0, 0.65, Z - 0.1), (0, 0.0, Z + 0.05), (0, -0.55, Z + 0.1),
                 (0, -0.85, Z + 0.05)],
             [0.38, 0.46, 0.44, 0.48, 0.55, 0.36, 0.34], names=[None, None, None, "Thorax", None, "Head"], sub=2)
    body = sk.build("ma_moth_fur", subdiv=2, lumpy=0.04, seed=3, name="moth")
    parts = [body]
    # abdomen segment rings (chitin) and the lantern glow between them
    ab = [Vector((0, 2.55, Z - 1.55)), Vector((0, 2.0, Z - 0.95)), Vector((0, 1.35, Z - 0.45)), Vector((0, 0.65, Z - 0.1))]
    rings, glow = [], []
    path = resample(K.smooth_path([tuple(p) for p in ab], 4), 9)
    for k in range(1, 8):
        p = path[k]
        d = (path[k + 1] - path[k - 1]).normalized()
        rr = 0.47 - abs(k - 3.5) * 0.04
        r = torus(rr, 0.07, color="chitin", seg=16, seg2=5, name="abd_ring")
        orient_ob(r, tuple(p), tuple(d))
        rings.append(r)
    core = sphere(1.0, segs=16, rings=10, color="glow_lantern", scale=(0.36, 0.55, 0.36), name="lantern_core")
    move(core, rot=(-45, 0, 0), loc=(0, 1.95, Z - 0.92))
    glow.append(core)
    tipl = sphere(0.2, loc=(0, 2.62, Z - 1.62), color="glow_lantern", segs=10, rings=6)
    glow.append(tipl)
    # paper-lantern ribs over the glowing abdomen
    for k in range(6):
        a_ = k / 6 * 2 * math.pi
        rib = tube([tuple(path[2] + Vector((math.cos(a_) * 0.43, 0, math.sin(a_) * 0.43))),
                    tuple(path[4] + Vector((math.cos(a_) * 0.5, 0, math.sin(a_) * 0.5))),
                    tuple(path[6] + Vector((math.cos(a_) * 0.44, 0, math.sin(a_) * 0.44)))], 0.03, color="bark_dark",
                   segs=4, smooth=2, name="rib")
        rings.append(rib)
    parts += rings + glow
    # head: big compound eyes, feathery antennae, curled proboscis, fur collar
    hc = Vector((0, -0.95, Z + 0.05))
    eyes = [sphere(0.24, loc=tuple(hc + Vector((sx * 0.24, -0.12, 0.05))), color="glass_dark", segs=14, rings=10)
            for sx in (1, -1)]
    collar = ico(0.62, loc=(0, -0.45, Z + 0.12), color="ma_moth_fur", subdiv=2, scale=(1.0, 0.7, 0.9))
    add_noise(collar, 0.07, scale=6, seed=2)
    ants = []
    for sx in (1, -1):
        base = hc + Vector((sx * 0.12, -0.15, 0.25))
        pts = [base, base + Vector((sx * 0.35, -0.35, 0.6)), base + Vector((sx * 0.75, -0.45, 1.05)),
               base + Vector((sx * 1.15, -0.3, 1.3))]
        ants.append(tube([tuple(p) for p in pts], [0.03, 0.025, 0.02, 0.01], color="chitin", segs=5, smooth=2, name="antenna"))
        sp = resample(K.smooth_path([tuple(p) for p in pts], 3), 14)
        for k in range(1, 13):
            d = (sp[k + 1] - sp[k - 1]).normalized()
            for side2 in (1, -1):
                o = d.cross(Vector((0, -1, 0.2))).normalized() * side2
                L = 0.22 * math.sin(math.pi * k / 13) + 0.04
                ants.append(tube([tuple(sp[k]), tuple(sp[k] + o * L + d * 0.04)], [0.012, 0.004], color="ma_moth_fur",
                                 segs=3, name="barb"))
    prob = tube([tuple(hc + Vector((0, -0.25, -0.15))), tuple(hc + Vector((0, -0.4, -0.35))), tuple(hc + Vector((0, -0.3, -0.5))),
                 tuple(hc + Vector((0, -0.18, -0.42))), tuple(hc + Vector((0, -0.22, -0.32)))], 0.025, color="chitin",
                segs=5, smooth=2, name="proboscis")
    parts += eyes + [collar, prob] + ants
    # wings: membranes between radiating veins, veins as raised tubes, glowing eye-spots
    wings = {}
    for side, L in ((1, "L"), (-1, "R")):
        root_f = Vector((side * 0.35, -0.35, Z + 0.25))
        root_b = Vector((side * 0.35, 0.15, Z + 0.15))
        fore_tips = [Vector((side * 0.9, -1.45, Z + 0.9)), Vector((side * 2.4, -1.75, Z + 1.55)), Vector((side * 3.9, -1.4, Z + 1.95)),
                     Vector((side * 4.6, -0.4, Z + 1.8)), Vector((side * 4.2, 0.5, Z + 1.35)), Vector((side * 3.0, 0.9, Z + 0.85)),
                     Vector((side * 1.5, 0.6, Z + 0.4))]
        back_tips = [Vector((side * 1.8, 0.6, Z + 0.3)), Vector((side * 3.3, 1.1, Z + 0.05)), Vector((side * 3.4, 2.1, Z - 0.45)),
                     Vector((side * 2.5, 2.9, Z - 0.85)), Vector((side * 1.2, 2.6, Z - 0.75)), Vector((side * 0.6, 1.4, Z - 0.3))]
        fw = membrane([[root_f, root_f.lerp(t, 0.5) + Vector((0, 0, 0.15)), t] for t in fore_tips], "ma_moth_wing", n=7, m=3,
                      sag=-0.12, thick=0.025, billow=0.08, normal_hint=(0, 0, 1), name="forewing")
        bw = membrane([[root_b, root_b.lerp(t, 0.5) + Vector((0, 0, 0.05)), t] for t in back_tips], "ma_moth_wing", n=6, m=3,
                      sag=-0.1, thick=0.025, billow=0.06, normal_hint=(0, 0, 1), name="hindwing")
        veins = []
        for t in fore_tips[1:-1:2]:
            veins.append(tube([tuple(root_f + Vector((0, 0, 0.02))), tuple(root_f.lerp(t, 0.5) + Vector((0, 0, 0.18))),
                               tuple(t + Vector((0, 0, 0.02)))], [0.035, 0.022, 0.008], color="ma_moth_fur", segs=4,
                              smooth=2, name="vein"))
        # eye-spot on the forewing (concentric discs, glowing pupil) and one on the hindwing
        spots, sglow = [], []
        for (c, n_, sz) in ((root_f.lerp(fore_tips[2], 0.62) + Vector((0, 0.15, 0.2)), (side * -0.25, 0, 1), 0.55),
                            (root_b.lerp(back_tips[1], 0.62) + Vector((0, 0.1, 0.06)), (side * -0.1, 0.25, 1), 0.38)):
            for k, (r, col) in enumerate(((sz, "ash_black"), (sz * 0.75, "bone"), (sz * 0.5, "ash_dark"))):
                d_ = cyl(r, 0.02, color=col, segs=18, name="eyespot")
                orient_ob(d_, tuple(c + Vector(n_).normalized() * (0.02 + k * 0.012)), n_)
                spots.append(d_)
            g = cyl(sz * 0.26, 0.03, color="glow_lantern", segs=14, name="spot_glow")
            orient_ob(g, tuple(c + Vector(n_).normalized() * 0.06), n_)
            sglow.append(g)
        wings[L] = ([fw] + veins + spots[:3] + sglow[:1], [bw] + spots[3:] + sglow[1:], root_f, root_b, fore_tips, back_tips)
        parts += [fw, bw] + veins + spots + sglow
    # six dangling legs
    legs = []
    for side in (1, -1):
        for k, y in enumerate((-0.45, -0.1, 0.25)):
            b0 = Vector((side * 0.3, y, Z - 0.3))
            pts = [b0, b0 + Vector((side * 0.55, -0.15 + k * 0.1, 0.1)), b0 + Vector((side * 0.75, -0.3 + k * 0.2, -0.9)),
                   b0 + Vector((side * 0.7, -0.45 + k * 0.25, -1.6 + k * 0.15))]
            legs.append(tube([tuple(p) for p in pts], [0.06, 0.05, 0.035, 0.015], color="chitin", segs=5, smooth=2,
                             name="leg"))
    parts += legs
    rig = [make_bone("Thorax", (0, 0.65, Z - 0.1), (0, -0.55, Z + 0.1), parts=[collar] + legs),
           make_bone("Head", (0, -0.55, Z + 0.1), tuple(hc + Vector((0, -0.4, 0))), parent="Thorax", parts=eyes + ants + [prob]),
           make_bone("Abdomen1", (0, 0.65, Z - 0.1), (0, 1.35, Z - 0.45), parent="Thorax"),
           make_bone("Abdomen2", (0, 1.35, Z - 0.45), (0, 2.6, Z - 1.6), parent="Abdomen1", parts=glow + rings)]
    for side, L in ((1, "L"), (-1, "R")):
        fwp, bwp, rf, rb, ft, bt = wings[L]
        rig += [make_bone(f"Wing{L}_Fore", tuple(rf), tuple(ft[2]), parent="Thorax", parts=fwp),
                make_bone(f"Wing{L}_Hind", tuple(rb), tuple(bt[1]), parent="Thorax", parts=bwp)]
    export(parts, "Lantern_Moth", CAT, rig=rig,
           roblox="Rigged flying creature (bones), hover pose; pivot at the bottom. Glow = lantern abdomen + wing "
                  "eye-spots (Neon warm lantern light).",
           notes="Ashborn. A giant furry moth whose abdomen glows like a paper lantern inside chitin ribs; feathery "
                 "antennae, eye-spotted wings. ~9 stud wingspan.")


# =====================================================================================================
# PAPER DRYAD (Forgotten)
# =====================================================================================================
def paper_dryad():
    h = humanoid(H=6.8, color="ma_paper_old", thin=0.66, flat=0.8, muscle=0.6, arm_len=1.12, leg_len=1.08,
                 finger_len=1.6, hand_curl=18, face="normal", hunch=4, head_tilt=-4, arm_a=28, elbow_bend=28,
                 seed=41, neck_len=1.35, head_s=0.92, stance=0.9, shoulders=0.85, lumpy=0.006, arm_fwd=12)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    rnd = random.Random(7)
    pages = pages_on(body, 40, 0.32, ["ma_paper_old", "ma_paper_clean", "ma_paper_inky"], seed=12,
                     region=lambda x, y, z: z > 2.5, lift=0.02, curl=12)
    parts += pages
    # skirt of overlapping paper leaves (shingled rows)
    pz = J["Pelvis"][2]
    skirt_leaves = []
    for row in range(5):
        z = pz + 0.35 - row * 0.42
        n = 14 + row * 2
        rr = 0.5 * s * 0.66 + row * 0.08
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * (row % 2)) / n
            base = Vector((math.cos(a) * rr * 1.05, math.sin(a) * rr * 0.8 + 0.03, z))
            d = Vector((math.cos(a) * 0.25, math.sin(a) * 0.2, -1.0)).normalized()
            lf = leaf_shape(0.9 + 0.1 * row + rnd.uniform(-0.1, 0.15), 0.34, rnd.choice(["ma_paper_old", "ma_paper_clean",
                                                                                       "ma_paper_dark", "ma_paper_inky"]),
                            thick=0.02)
            place_axes(lf, tuple(base), tuple(d), (math.cos(a), math.sin(a), 0.2))
            skirt_leaves.append(lf)
    parts += skirt_leaves
    # hair: a long cascade of paper leaves streaming back, plus a twig crown with paper cranes
    hc = Vector(J["Head"])
    hair = []
    for k in range(46):
        u = rnd.uniform(0, 1)
        a = rnd.uniform(-2.4, 2.4)
        base = hc + Vector((math.sin(a) * 0.3 * s * 0.92, 0.05 + math.cos(a) * 0.15 + 0.12, 0.15 + rnd.uniform(-0.1, 0.25)))
        d = Vector((math.sin(a) * 0.4, 0.6 + u * 0.5, -0.5 - u * 0.9)).normalized()
        lf = leaf_shape(0.65 + u * 0.7, 0.24, rnd.choice(["ma_paper_old", "ma_paper_clean", "ma_paper_dark"]), thick=0.015)
        place_axes(lf, tuple(base), tuple(d), (math.sin(a), 0.2, 0.6))
        hair.append(lf)
    crown_t, tips = [], []
    for k in range(7):
        a = math.radians(-75 + k * 25)
        b0 = hc + Vector((math.sin(a) * 0.28, math.cos(a) * 0.1 + 0.05, 0.32))
        branch_tree(b0, (math.sin(a) * 0.6, 0.15, 1.0), 0.35 + 0.15 * (k % 2), 0.04, 1, rnd, crown_t, tips,
                    color="bark_dark", spread=30, segs=5)
    cranes = paper_crane(tuple(tips[2][0] + Vector((0, 0, 0.12))), 0.28, yaw=30) + \
        paper_crane(tuple(tips[9][0] + Vector((0, 0, 0.1))), 0.22, yaw=-50)
    parts += hair + crown_t + cranes
    # roots: the legs end in roots spreading into the ground
    roots = []
    for nm in ("Left", "Right"):
        an = Vector(J[nm + "Ankle"])
        for k in range(5):
            a = rnd.uniform(0, 6.28)
            d = Vector((math.cos(a), math.sin(a), 0))
            roots.append(tube([tuple(an + Vector((0, 0, 0.35))), tuple(an + d * 0.35 + Vector((0, 0, 0.05))),
                               tuple(an + d * 0.8 + Vector((0, 0, -0.02))), tuple(an + d * 1.2 + Vector((0, 0, 0.0)))],
                              [0.12, 0.09, 0.05, 0.015], color="ma_root", segs=6, smooth=2, name="root"))
    parts += roots
    # twig fingers: bark tips on the fingers, a paper star in the left hand
    for nm in ("Left", "Right"):
        e = Vector(J[nm + "HandEnd"])
        d = Vector(J[nm + "HandDir"])
        for k in range(3):
            roots.append(tube([tuple(e + Vector((0.05 * (k - 1), 0.08 * (k - 1), 0.1))),
                               tuple(e + d * 0.35 + Vector((0.08 * (k - 1), 0.1 * (k - 1), 0)))], [0.03, 0.005],
                              color="bark_dark", segs=4, name="twig"))
    parts += roots[-6:]
    star = slab([(math.cos(math.radians(90 + 36 * k)) * (0.3 if k % 2 == 0 else 0.13),
                  math.sin(math.radians(90 + 36 * k)) * (0.3 if k % 2 == 0 else 0.13)) for k in range(10)],
                thickness=0.1, color="ma_paper_clean", name="paper_star")
    lw = Vector(J["LeftWrist"]) + Vector(J["LeftHandDir"]) * 0.4 * s
    move(star, rot=(90, 0, 20), loc=tuple(lw + Vector((-0.1, -0.25, 0))))
    star_glow = [sphere(0.07, loc=tuple(lw + Vector((-0.1, -0.31, 0))), color="glow_silverblue", segs=8, rings=6)]
    # silver-blue eyes (Fable light) + ink tears
    eyes = [sphere(0.045, loc=add(h["face"][k], (0, 0.01, 0)), color="glow_silverblue", segs=8, rings=6)
            for k in ("eyeL", "eyeR")]
    tears = [tube([add(h["face"][k], (0, -0.02, -0.05)), add(h["face"][k], (0.01, -0.03, -0.25)),
                   add(h["face"][k], (0.0, 0.0, -0.45))], [0.018, 0.014, 0.02], color="ma_ink_wet", segs=5, smooth=2,
                  name="ink_tear") for k in ("eyeL", "eyeR")]
    parts += [star] + star_glow + eyes + tears
    rig = r15_rig(J, head_parts=hair + crown_t + cranes + eyes + tears, hand_parts={"Left": h["hands"]["Left"] + [star] + star_glow,
                                                                                     "Right": h["hands"]["Right"]})
    auto_parts(rig, skirt_leaves + pages[:0])
    export(parts, "Paper_Dryad", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones). Paper-leaf skirt bound rigidly to nearest leg/hip bones. Glow = "
                  "silver-blue eyes and the paper star (Neon).",
           notes="Forgotten. A dryad folded from old book pages: shingled paper-leaf skirt, cascading paper-leaf hair, a "
                 "twig crown with origami cranes, roots for feet, ink tears. ~6.8 studs.")


# =====================================================================================================
# ROOT HOLLOWED
# =====================================================================================================
def root_hollowed():
    h = humanoid(H=5.9, color="ma_hull_skin", thin=0.9, muscle=0.9, gaunt=1.0, ribs=1.0, face="hollow", hunch=18,
                 head_tilt=-4, arm_a=20, elbow_bend=26, hand_curl=50, knee_bend=16, seed=51, stance=1.1)
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    pz, nz = J["Pelvis"][2], J["Neck0"][2]
    tunic = garment(body, lambda x, y, z: abs(x) < 0.8 * s and pz - 0.45 < z < nz and not (x > 0.2 and z > J["Chest"][2]),
                    "cloth_green", offset=0.07, thick=0.04, tatter=0.45, holes=0.04, seed=2, noise=0.04, name="tunic")
    wraps = garment(body, lambda x, y, z: 0.45 < z < J["LeftKnee"][2] + 0.4, "burlap", offset=0.05, thick=0.0,
                    tatter=0.2, holes=0.08, seed=3, noise=0.03, name="leg_wraps")
    shorts = garment(body, lambda x, y, z: abs(x) < 0.75 * s and J["LeftKnee"][2] + 0.3 < z < pz + 0.15, "cloth_brown",
                     offset=0.06, thick=0.0, tatter=0.3, seed=4, noise=0.03, name="shorts")
    parts += [tunic, wraps, shorts]
    # barkhide: bark plates grown over the skin, moss on the shoulders
    bark = pages_on(body, 30, 0.38, ["bark", "bark_dark", "ma_root"], seed=8,
                    region=lambda x, y, z: (abs(x) > 0.8 * s and z > 2.2) or (y > 0.15 and z > pz), lift=0.04, thick=0.08,
                    curl=20, jag=0.2)
    moss = pages_on(body, 8, 0.4, ["moss"], seed=9, region=lambda x, y, z: z > J["Chest"][2] and abs(x) > 0.4, lift=0.1,
                    thick=0.05, curl=5)
    parts += bark + moss
    # roots erupting from the back and coiling down the arms; a root tail anchoring it to the ground
    rnd = random.Random(3)
    roots = []
    up = Vector(J["Upper"])
    for k in range(4):
        b0 = up + Vector((rnd.uniform(-0.4, 0.4), 0.35, rnd.uniform(-0.6, 0.1)))
        tb, tips = [], []
        branch_tree(b0, (rnd.uniform(-0.6, 0.6), 0.7, rnd.uniform(0.3, 0.9)), rnd.uniform(0.7, 1.1), 0.12, 2, rnd, tb, tips,
                    color="ma_root", spread=40, segs=6)
        roots += tb
    for nm, side in (("Left", 1), ("Right", -1)):
        hp = helix_around([J[nm + "Shoulder"], J[nm + "Elbow"], J[nm + "Wrist"]], 0.2 * s, 2.5, phase=side, n=26,
                          smooth_n=2)
        roots.append(tube(hp, [0.07 - 0.04 * i / 25 for i in range(26)], color="ma_root", segs=5, name="arm_root"))
    tail_pts = [tuple(Vector(J["Pelvis"]) + Vector((0, 0.4, -0.2))), tuple(Vector(J["Pelvis"]) + Vector((0.2, 1.1, -1.3))),
                (0.5, 1.9 * s, 0.5), (0.4, 2.6 * s, 0.08), (0.9, 3.0 * s, 0.05)]
    roots.append(tube(tail_pts, [0.18, 0.14, 0.1, 0.06, 0.02], color="ma_root", segs=7, smooth=3, name="root_tail"))
    for k in range(3):
        a = rnd.uniform(-1, 1)
        p0 = Vector(tail_pts[3])
        roots.append(tube([tuple(p0), tuple(p0 + Vector((a * 0.6, 0.4, -0.02))), tuple(p0 + Vector((a * 1.1, 0.8, 0.0)))],
                          [0.06, 0.035, 0.01], color="ma_root", segs=5, smooth=2, name="rootlet"))
    # right hand became a root claw: long twisted root fingers
    rw, rd = Vector(J["RightWrist"]), Vector(J["RightHandDir"])
    claw = []
    for k in range(4):
        a = math.radians(-40 + k * 27)
        d = (rd + Vector((math.sin(a) * 0.5, -0.3, 0))).normalized()
        b0 = rw + rd * 0.3 * s
        claw.append(tube([tuple(b0), tuple(b0 + d * 0.5 + Vector((0, -0.15, 0))), tuple(b0 + d * 0.95 + Vector((0, -0.1, -0.1))),
                          tuple(b0 + d * 1.3 + Vector((0, 0.1, -0.25)))], [0.07, 0.055, 0.035, 0.01], color="ma_root", segs=5,
                         smooth=2, name="root_finger"))
    parts += roots + claw
    # thorn-fang necklace + hollow green eyes
    n1 = Vector(J["Neck0"])
    neck = tube([tuple(n1 + Vector((math.cos(a) * 0.32, math.sin(a) * 0.28 - 0.05, -0.12 - 0.12 * max(0, -math.sin(a)))))
                 for a in [i / 12 * 2 * math.pi for i in range(13)]], 0.015, color="cloth_brown", segs=4, name="cord")
    fangs = []
    for k in range(5):
        a = math.radians(-145 + k * 27)
        p = n1 + Vector((math.cos(a) * 0.3, math.sin(a) * 0.27 - 0.05, -0.12 - 0.12 * max(0, -math.sin(a)) - 0.08))
        f = cone(0.035, 0.22, color="thorn", segs=5, name="thorn_fang")
        move(f, rot=(180, 0, 0), loc=tuple(p))
        fangs.append(f)
    eyes = hollowed_eyes(h["face"], r=0.04, color="glow_green")
    parts += [neck] + fangs + eyes
    parts += ink_wound(tuple(Vector(J["LeftKnee"]).lerp(Vector(J["LeftHip"]), 0.5) + Vector((0.05, -0.25, 0))), (0, -1, 0),
                       L=0.3, seed=7)
    rig = r15_rig(J, head_parts=eyes, hand_parts={"Right": claw}, torso_parts=[neck] + fangs)
    rig.append(make_bone("RootTail", tail_pts[0], tail_pts[3], parent="LowerTorso"))
    export(parts, "Root_Hollowed", CAT, rig=rig,
           roblox="Rigged R15-style humanoid + RootTail bone. Eyes = _Glow (Neon green).",
           notes="Hollowed. A Stray the forest is taking back: barkhide plates and moss on grey skin, roots erupting from "
                 "its back and coiling down its arms, a root-claw right hand, a root tail anchoring it, thorn-fang "
                 "necklace, rags. ~5.9 studs.")


# =====================================================================================================
# BOSS: THE ANTLERED UNWRITTEN
# =====================================================================================================
def antlered_unwritten():
    S = 2.9   # scale of a ~6.5-stud-tall reference stag -> ~19 studs to the shoulder of the head, antlers above
    def v(x, y, z):
        return (x * S, y * S, z * S)
    chain = [(v(0, 3.05, 3.55), 0.05 * S), (v(0, 2.85, 3.85), 0.12 * S), (v(0, 2.55, 3.95), (0.5 * S, 0.55 * S), "Rump"),
             (v(0, 1.9, 3.95), (0.62 * S, 0.7 * S), "Hips"), (v(0, 0.7, 3.9), (0.6 * S, 0.68 * S), "Belly"),
             (v(0, -0.5, 4.05), (0.68 * S, 0.85 * S), "Chest"), (v(0, -1.05, 4.35), (0.55 * S, 0.66 * S), "Withers"),
             (v(0, -1.45, 5.05), (0.36 * S, 0.45 * S), "Neck1"), (v(0, -1.7, 5.75), (0.3 * S, 0.34 * S), "Neck2"),
             (v(0, -1.95, 6.15), (0.33 * S, 0.33 * S), "Skull"), (v(0, -2.4, 6.0), (0.24 * S, 0.22 * S)),
             (v(0, -2.75, 5.85), (0.14 * S, 0.13 * S), "Muzzle")]
    legs, J = [], {}
    for side, L in ((1, "L"), (-1, "R")):
        fl = [v(side * 0.45, -0.75, 3.55), v(side * 0.47, -0.55, 2.45), v(side * 0.42, -0.75, 1.2), v(side * 0.42, -0.85, 0.45),
              v(side * 0.42, -0.95, 0.13)]
        hl = [v(side * 0.5, 1.85, 3.55), v(side * 0.55, 1.25, 2.55), v(side * 0.48, 2.15, 1.45), v(side * 0.46, 1.95, 0.45),
              v(side * 0.46, 1.85, 0.13)]
        legs.append(("Chest", fl, [(0.36 * S, 0.44 * S), (0.17 * S, 0.2 * S), 0.1 * S, 0.085 * S, (0.09 * S, 0.08 * S)]))
        legs.append(("Hips", hl, [(0.44 * S, 0.55 * S), (0.22 * S, 0.26 * S), 0.1 * S, 0.085 * S, (0.09 * S, 0.08 * S)]))
        J[L] = (fl, hl)
    body, sk = build_quad(chain, legs, "ma_stag_hide", seed=11, lumpy=0.05, sub=2)
    ops = [("push", v(0, 0.7, 3.4), (0.6 * S, 0.9 * S, 0.4 * S), (0, 0, 0.12 * S)),
           ("bulge", v(0, -0.6, 3.55), (0.55 * S, 0.5 * S, 0.5 * S), 0.07 * S),
           # the blank face: flatten the front of the skull into a smooth mask, no eyes, no mouth
           ("flat", v(0, -2.4, 6.05), (0.3 * S, 0.45 * S, 0.25 * S), 0, 0.0)]
    for side in (1, -1):
        ops += [("bulge", v(side * 0.55, 1.75, 3.55), 0.5 * S, 0.06 * S), ("bulge", v(side * 0.5, -0.7, 3.5), 0.42 * S, 0.05 * S)]
    sculpt(body, ops)
    parts = [body]
    # shaggy chest ruff
    ruff = garment(body, lambda x, y, z: -1.9 * S < y < -0.6 * S and z > 3.5 * S and z < 5.8 * S, "ma_stag_fur", offset=0.18,
                   thick=0.1, tatter=1.1, seed=3, noise=0.12, name="ruff", dec=0.5)
    parts.append(ruff)
    # blank paper face-mask: smooth, featureless, slightly brighter than the hide, ink running from where eyes should be
    hc = Vector(v(0, -2.2, 6.05))
    mask = garment(body, lambda x, y, z: y < -2.0 * S and z > 5.55 * S, "ma_paper_clean", offset=0.08, thick=0.06,
                   tatter=0.0, seed=4, noise=0.0, name="blank_face", dec=0.8)
    inkrun = []
    for sx in (1, -1):
        p0 = Vector(v(sx * 0.27, -2.15, 6.12))
        inkrun.append(tube([tuple(p0), tuple(p0 + Vector((sx * 0.05, -0.15, -0.6))), tuple(p0 + Vector((sx * 0.06, -0.1, -1.4)))],
                           [0.07, 0.06, 0.08], color="ma_ink_wet", segs=6, smooth=2, name="ink_run"))
    ears = []
    for sx in (1, -1):
        e = cone(0.16 * S, 0.55 * S, color="ma_stag_hide", segs=10, name="ear", scale=(1.0, 0.4, 1.0))
        move(e, rot=(-20, 0, sx * -65), loc=v(sx * 0.42, -1.85, 6.35))
        ears.append(e)
    parts += [mask] + inkrun + ears
    # antlers: real branches, with paper leaves, hanging paper strips and silver-blue star motes at the tips
    rnd = random.Random(21)
    ant, tips = [], []
    for sx in (1, -1):
        b0 = Vector(v(sx * 0.22, -1.9, 6.45))
        branch_tree(b0, (sx * 0.55, 0.25, 1.0), 1.7 * S, 0.13 * S, 3, rnd, ant, tips, color="bark", spread=32,
                    up=(0, 0, 1), segs=7)
        branch_tree(b0 + Vector((0, -0.2, 0.2)), (sx * 0.25, -0.6, 0.8), 0.9 * S, 0.08 * S, 1, rnd, ant, tips, color="bark",
                    spread=30, segs=6)
    leaves, motes, strips_ = [], [], []
    for k, (p, d) in enumerate(tips):
        if k % 2 == 0:
            lf = leaf_shape(0.9, 0.4, rnd.choice(["ma_paper_old", "ma_paper_clean", "leaf_dead"]), thick=0.03)
            place_axes(lf, tuple(p), tuple((d + Vector((0, 0, -0.4))).normalized()), (rnd.uniform(-1, 1), 0.5, 1))
            leaves.append(lf)
        if k % 3 == 0:
            motes.append(sphere(0.16, loc=tuple(p + d * 0.12), color="glow_silverblue", segs=8, rings=6, name="mote"))
    for k in range(6):
        p, d = tips[rnd.randrange(len(tips))]
        strips_ += strips([tuple(p + Vector((0, 0, -0.1)))], 2.2, 0.32, rnd.choice(["ma_paper_old", "ma_paper_inky"]),
                          seed=30 + k, curl=0.3, thick=0.02)
    parts += ant + leaves + motes + strips_
    # hooves, ink dripping down the legs like it was written and left wet, tail
    feet, drips = [], []
    for side, L in ((1, "L"), (-1, "R")):
        fl, hl = J[L]
        for leg in (fl, hl):
            feet += hoof((leg[-1][0], leg[-1][1] - 0.1 * S, 0.0), s=S * 1.0, color="ma_ink_wet")
            p0 = Vector(leg[1])
            for k in range(2):
                q = p0 + Vector((side * 0.05 * S * (k * 2 - 1), -0.1 * S, 0))
                drips.append(tube([tuple(q), tuple(q.lerp(Vector(leg[2]), 0.6) + Vector((0, -0.05 * S, 0))),
                                   tuple(Vector(leg[3]) + Vector((side * 0.02 * S, -0.08 * S, 0.1)))],
                                  [0.07 * S, 0.05 * S, 0.07 * S], color="ma_ink_wet", segs=6, smooth=2, name="ink_leg"))
    tail = cone(0.18 * S, 0.5 * S, color="ma_stag_fur", segs=8, name="tail")
    move(tail, rot=(150, 0, 0), loc=v(0, 3.0, 3.7))
    # pages of unwritten script stuck to its flanks
    pg = pages_on(body, 22, 0.8, ["ma_paper_inky", "ma_paper_old"], seed=14,
                  region=lambda x, y, z: abs(x) > 0.4 * S and 3.3 * S < z < 4.5 * S, lift=0.06, thick=0.04, curl=10)
    parts += feet + drips + [tail] + pg
    rig = [make_bone("Spine", v(0, 1.9, 3.95), v(0, -0.5, 4.05), parts=[tail]),
           make_bone("Chest", v(0, -0.5, 4.05), v(0, -1.05, 4.35), parent="Spine"),
           make_bone("Neck1", v(0, -1.05, 4.35), v(0, -1.45, 5.05), parent="Chest"),
           make_bone("Neck2", v(0, -1.45, 5.05), v(0, -1.95, 6.15), parent="Neck1"),
           make_bone("Head", v(0, -1.95, 6.15), v(0, -2.8, 5.85), parent="Neck2", parts=[mask] + inkrun + ears)]
    for sx, L in ((1, "L"), (-1, "R")):
        ap = [o for o in ant + leaves + motes + strips_ if (_cx(o) * sx) > 0]
        rig.append(make_bone(f"Antler{L}", v(sx * 0.22, -1.9, 6.45), v(sx * 1.2, -1.6, 8.5), parent="Head", parts=ap))
    for side, L in ((1, "L"), (-1, "R")):
        fl, hl = J[L]
        rig += [make_bone(f"LegF{L}_Upper", fl[0], fl[1], parent="Chest"),
                make_bone(f"LegF{L}_Lower", fl[1], fl[2], parent=f"LegF{L}_Upper"),
                make_bone(f"LegF{L}_Foot", fl[2], fl[4], parent=f"LegF{L}_Lower"),
                make_bone(f"LegB{L}_Upper", hl[0], hl[1], parent="Spine"),
                make_bone(f"LegB{L}_Lower", hl[1], hl[2], parent=f"LegB{L}_Upper"),
                make_bone(f"LegB{L}_Foot", hl[2], hl[4], parent=f"LegB{L}_Lower")]
    auto_parts(rig, feet + pg)
    export(parts, "The_Antlered_Unwritten", CAT, rig=rig,
           roblox="Boss. Rigged quadruped (bones incl. AntlerL/R). Glow = silver-blue star motes in the antlers (Neon).",
           notes="Region boss (Forgotten). A colossal pale stag with a blank paper mask for a face, ink running where its "
                 "eyes should be and down its legs, tree branches for antlers hung with paper leaves, script pages and "
                 "silver-blue motes. ~25 studs tall to the antler tips.")


def _cx(o):
    co, _ = _co_nrm(o)
    return float(co[:, 0].mean()) if len(co) else 0.0


if __name__ == "__main__":
    K.run_batch([("Barkback_Boar", barkback_boar), ("Lantern_Moth", lantern_moth), ("Thorn_Wolf", thorn_wolf),
                 ("Paper_Dryad", paper_dryad), ("Root_Hollowed", root_hollowed),
                 ("The_Antlered_Unwritten", antlered_unwritten)])
