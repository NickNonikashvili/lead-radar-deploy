"""AFTERSKY monsters: The Graveyard of Trucks (Lv 1-15).
Paper Shade, Rust Rat, Hollowed Scavenger, Glass Crow, BOSS The Tow-King.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/generators/monsters_a_graveyard.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monsters_a_lib import *

CAT = "Monsters/Graveyard_of_Trucks"


def place_axes(ob, origin, xdir, zdir):
    """Object built in local axes -> world: local X along xdir, local Z along zdir (orthogonalised)."""
    x = Vector(xdir).normalized()
    z = Vector(zdir)
    z = (z - x * z.dot(x)).normalized()
    y = z.cross(x)
    M = Matrix(((x.x, y.x, z.x, 0), (x.y, y.y, z.y, 0), (x.z, y.z, z.z, 0), (0, 0, 0, 1)))
    ob.data.transform(M)
    ob.data.transform(Matrix.Translation(Vector(origin)))
    ob.data.update()
    return ob


def feather(base, direction, normal, L, W, color, thick=0.035, name="feather", notch=0.0):
    o = [(0.0, -W * 0.3), (L * 0.25, -W * 0.5), (L * 0.75, -W * 0.42), (L * (0.96 - notch), -W * 0.12),
         (L, W * 0.05), (L * 0.8, W * 0.5), (L * 0.3, W * 0.5), (0.0, W * 0.3)]
    f = blade(o, thickness=thick, spine=0.0, flat=0.25, color=color, name=name)
    return place_axes(f, base, direction, normal)


def shard(base, direction, normal, L, W, color="mirror", thick=0.04, seed=0):
    rnd = random.Random(seed)
    o = [(0, -W * 0.5), (L * rnd.uniform(0.4, 0.6), -W * rnd.uniform(0.4, 0.6)), (L, rnd.uniform(-0.1, 0.1) * W),
         (L * rnd.uniform(0.3, 0.5), W * 0.5), (0, W * 0.35)]
    s = slab(o, thickness=thick, color=color, name="shard")
    return place_axes(s, base, direction, normal)


# =====================================================================================================
# PAPER SHADE  (Forgotten, first enemy of the game)
# =====================================================================================================
def paper_shade():
    h = humanoid(H=6.3, color="ma_paper_old", thin=0.62, flat=0.42, muscle=0.7, arm_len=1.14, leg_len=1.04,
                 finger_len=1.45, hand_curl=35, face="smudge", hunch=10, head_tilt=12, arm_a=22, elbow_bend=24,
                 lumpy=0.01, seed=3, neck_len=1.25, head_s=0.95, knee_bend=10, stance=1.05)
    J, s = h["J"], h["s"]
    body = h["body"]
    parts = list(h["parts"])
    # paper layering: two torn sheet layers wrapped over the body
    lay1 = garment(body, lambda x, y, z: 2.4 < z < 5.05 and abs(x) < 0.75, "ma_paper_dark", offset=0.03, thick=0.015,
                   tatter=0.45, holes=0.03, seed=4, noise=0.02, name="paper_layer1")
    pages = pages_on(body, 38, 0.36, ["ma_paper_old", "ma_paper_clean", "ma_paper_inky", "ma_paper_dark"], seed=3,
                     region=lambda x, y, z: (z > 2.3 and abs(x) < 0.6) or (1.2 < z < 3.0 and abs(x) < 0.7), lift=0.02,
                     curl=10)
    pages += pages_on(h["head"][0], 6, 0.3, ["ma_paper_old", "ma_paper_clean"], seed=8,
                      region=lambda x, y, z: y > J["Head"][1] - 0.05, lift=0.02)
    parts += [lay1] + pages
    # torn paper strips hanging from forearms, hips and shoulders (some charred to ash)
    tops = []
    for nm in ("Left", "Right"):
        for t in (0.2, 0.5, 0.8):
            tops.append(lerp(J[nm + "Elbow"], J[nm + "Wrist"], t))
        tops.append(add(J[nm + "Shoulder"], (0, 0.05, -0.1)))
        tops.append(add(J[nm + "Hip"], (0, -0.05, 0.1)))
    tops += [add(J["Pelvis"], (x, y, 0.05)) for x, y in ((-0.3, -0.25), (0.25, -0.22), (0.0, 0.3), (0.35, 0.2))]
    st1 = strips(tops[:9], 1.2, 0.32, "ma_paper_old", seed=1, curl=0.25, thick=0.012)
    st2 = strips(tops[9:], 1.5, 0.4, "ma_paper_inky", seed=2, curl=0.3, thick=0.012)
    char = strips([lerp(J["LeftElbow"], J["LeftWrist"], 0.6), lerp(J["RightElbow"], J["RightWrist"], 0.4),
                   add(J["Pelvis"], (0.1, 0.25, -0.1))], 0.9, 0.25, "ash_dark", seed=5, curl=0.2, thick=0.012)
    parts += st1 + st2 + char
    # the smudge: an ink smear dragged diagonally down across the face, with drips
    f = h["face"]["face"]
    fc = Vector(f)
    fn = (Vector(f) - Vector(J["Head"])).normalized()
    smv = [decal(h["head"][0], tuple(fc + Vector((0.03, 0, 0.06))), tuple(fn), (0, 0, 1), 0.72, 0.5, angle=-25,
                 offset=0.012, thick=0.012, taper=0.35, name="smudge"),
           decal(h["head"][0], tuple(fc + Vector((-0.08, 0, -0.18))), tuple(fn), (0, 0, 1), 0.4, 0.16, angle=-30,
                 offset=0.018, thick=0.01, taper=0.3, name="smudge2")]
    parts += smv
    for k, (dx, L) in enumerate(((-0.08, 0.5), (0.02, 0.32), (-0.14, 0.7))):
        p0 = fc + Vector((dx, -0.02, -0.15))
        d = tube([tuple(p0), tuple(p0 + Vector((0.0, 0.02, -L * 0.5))), tuple(p0 + Vector((0.01, 0.05, -L)))],
                 [0.025, 0.018, 0.026], color="ma_ink_wet", segs=6, smooth=2, name="drip")
        parts.append(d)
    # ink running from the fingertips
    for nm in ("Left", "Right"):
        e = Vector(J[nm + "HandEnd"])
        parts.append(tube([tuple(e), tuple(e + Vector((0, 0, -0.35)))], [0.03, 0.018], color="ma_ink_wet", segs=6,
                          name="inkdrip"))
    # two faint silver-blue glints inside the smudge (what is left of its eyes)
    glints = [sphere(0.028, loc=tuple(fc + fn * 0.005 + Vector((sx * 0.1, 0, 0.05))), color="glow_silverblue", segs=8,
                     rings=6, name="glint") for sx in (1, -1)]
    parts += glints
    rig = r15_rig(J, head_parts=smv + glints, hand_parts={k: v for k, v in h["hands"].items()})
    export(parts, "Paper_Shade", CAT, rig=rig,
           roblox="Rigged R15-style creature (bones). Glow = faint eye glints inside the ink smudge (Neon).",
           notes="Forgotten. Paper-thin humanoid of layered torn paper; face smudged with wet ink. ~6.3 studs tall.")


# =====================================================================================================
# RUST RAT (Ashborn)
# =====================================================================================================
def rat_body(s=1.0, color="ma_rat_fur", seed=0, pose=0.0, mutation=True, tail_curve=0.6, head_turn=0.0,
             origin=(0, 0, 0), yaw=0.0, rear=0.0):
    """Anatomical rat (front -Y). Body length ~3.4*s without tail. Returns (parts, bones, info)."""
    sk = Skel()
    # spine: tail base -> hips -> back -> shoulders -> neck
    sp = [(0, 1.55, 1.0), (0, 1.05, 1.22), (0, 0.35, 1.32), (0, -0.35, 1.22), (0, -0.85, 1.12)]
    sp = [(x * s, y * s, z * s) for x, y, z in sp]
    root = sk.add(sp[2], (0.68 * s, 0.6 * s), "Back")
    sk.chain(root, [sp[1], sp[0]], [(0.66 * s, 0.6 * s), (0.22 * s, 0.22 * s)], names=["Hips", "TailBase"], sub=2)
    sk.chain(root, [sp[3], sp[4]], [(0.56 * s, 0.52 * s), (0.4 * s, 0.4 * s)], names=["Shoulders", "Neck"], sub=2)
    # head
    hb = (0, -1.25 * s, 1.12 * s + rear * 0.3 * s)
    sk.chain("Neck", [hb, (0, -1.62 * s, 1.03 * s), (0, -1.98 * s, 0.9 * s), (0, -2.2 * s, 0.83 * s)],
             [(0.36 * s, 0.34 * s), (0.27 * s, 0.25 * s), (0.15 * s, 0.13 * s), (0.08 * s, 0.07 * s)],
             names=["HeadBase", "Cheek", "Snout", "Nose"])
    # legs: front (short, hand-like paws)
    for side in (1, -1):
        sh = (side * 0.38 * s, -0.55 * s, 0.95 * s)
        sk.chain("Shoulders", [sh, (side * 0.45 * s, -0.7 * s, 0.45 * s), (side * 0.47 * s, -0.86 * s, 0.12 * s)],
                 [(0.2 * s, 0.22 * s), (0.11 * s, 0.11 * s), (0.08 * s, 0.07 * s)], sub=2)
        # hind: big haunch, long foot
        hp = (side * 0.5 * s, 0.95 * s, 0.95 * s)
        sk.chain("Hips", [hp, (side * 0.62 * s, 0.6 * s, 0.55 * s), (side * 0.6 * s, 1.0 * s, 0.22 * s),
                          (side * 0.6 * s, 0.5 * s, 0.09 * s)],
                 [(0.36 * s, 0.38 * s), (0.2 * s, 0.2 * s), (0.1 * s, 0.1 * s), (0.09 * s, 0.06 * s)], sub=2)
    body = sk.build(color, subdiv=2, lumpy=0.03 * s, seed=seed, name="rat")
    sculpt(body, [("bulge", (0, -1.75 * s, 1.0 * s), (0.25 * s, 0.2 * s, 0.15 * s), 0.03 * s),        # whisker pads
                  ("bulge", (0.18 * s, -1.5 * s, 1.17 * s), 0.12 * s, -0.04 * s),                     # eye sockets
                  ("bulge", (-0.18 * s, -1.5 * s, 1.17 * s), 0.12 * s, -0.04 * s),
                  ("ridge", (0, 0.9 * s, 1.75 * s), (0, -0.5 * s, 1.7 * s), 0.25 * s, 0.03 * s),        # spine ridge
                  ("bulge", (0.5 * s, 0.85 * s, 1.0 * s), 0.4 * s, 0.06 * s),                          # haunches
                  ("bulge", (-0.5 * s, 0.85 * s, 1.0 * s), 0.4 * s, 0.06 * s)])
    parts = [body]
    # tail (scaly, ringed)
    tp = [(0, 1.5 * s, 0.98 * s), (0.15 * s * tail_curve, 2.3 * s, 0.6 * s), (0.6 * s * tail_curve, 3.1 * s, 0.35 * s),
          (1.3 * s * tail_curve, 3.6 * s, 0.25 * s), (2.0 * s * tail_curve, 3.75 * s, 0.4 * s),
          (2.5 * s * tail_curve, 3.6 * s, 0.6 * s)]
    tail = tube(tp, [0.2 * s, 0.14 * s, 0.1 * s, 0.075 * s, 0.05 * s, 0.02 * s], color="ma_rat_skin", segs=10, smooth=4,
                name="tail")
    pts = smooth_path_pts(tp, 4)
    for i in range(3, len(pts) - 2, 1):
        sculpt(tail, [("bulge", pts[i], 0.07 * s, 0.006 * s)])
    parts.append(tail)
    # ears
    ears = []
    for side in (1, -1):
        e = sphere(0.24 * s, color="ma_rat_skin", segs=14, rings=8, scale=(1.0, 0.25, 0.95), name="ear")
        sculpt(e, [("bulge", (0, -0.06 * s, 0), (0.18 * s, 0.1 * s, 0.18 * s), -0.04 * s)])
        move(e, rot=(-15, 0, side * -30), loc=(side * 0.3 * s, -1.18 * s, 1.48 * s))
        ears.append(e)
    parts += ears
    # nose, eyes, incisors, whiskers
    nose = sphere(0.075 * s, loc=(0, -2.27 * s, 0.85 * s), color="ma_rat_skin", segs=10, rings=6, scale=(1.2, 0.8, 0.8))
    eyes = [sphere(0.075 * s, loc=(sx * 0.2 * s, -1.53 * s, 1.18 * s), color="glow_ember", segs=10, rings=6) for sx in (1, -1)]
    teeth = []
    for sx in (1, -1):
        t = tube([(sx * 0.035 * s, -2.12 * s, 0.76 * s), (sx * 0.035 * s, -2.2 * s, 0.62 * s),
                  (sx * 0.03 * s, -2.17 * s, 0.5 * s)], [0.035 * s, 0.032 * s, 0.012 * s], color="tooth", segs=6,
                 smooth=2, flat=0.6, name="incisor")
        teeth.append(t)
    wh = []
    for sx in (1, -1):
        for k in range(4):
            a = -25 + k * 14
            p0 = Vector((sx * 0.12 * s, -1.95 * s, 0.93 * s - k * 0.02 * s))
            d = Vector((sx * math.cos(math.radians(a)), -0.35, math.sin(math.radians(a)) * 0.5)).normalized()
            wh.append(tube([tuple(p0), tuple(p0 + d * 0.45 * s), tuple(p0 + d * 0.85 * s + Vector((0, 0.1 * s, -0.08 * s)))],
                           [0.012 * s, 0.008 * s, 0.003 * s], color="bone_dark", segs=4, smooth=2, name="whisker"))
    parts += [nose] + eyes + teeth + wh
    # toes / claws
    feet = {}
    for side in (1, -1):
        fl = toes((side * 0.48 * s, -0.9 * s, 0.07 * s), (side * 0.15, -1, 0), 4, 0.16 * s, 0.14 * s, 0.03 * s,
                  "ma_rat_skin", claws="bone_dark", s=s)
        hl = toes((side * 0.6 * s, 0.4 * s, 0.06 * s), (side * 0.1, -1, 0), 5, 0.2 * s, 0.17 * s, 0.032 * s,
                  "ma_rat_skin", claws="bone_dark", s=s)
        feet[side] = (fl, hl)
        parts += fl + hl
    plates, spikes = [], []
    if mutation:
        # rusted scrap grown into the back, bolts and nails pushed out along the spine like quills
        for k, (x, y, z, rx, ry, rz, w, l, c) in enumerate(((0.12, 0.45, 1.8, 6, 12, 20, 0.62, 0.75, "rust"),
                                                            (-0.18, -0.25, 1.72, -12, -16, -15, 0.5, 0.55, "rust_dark"),
                                                            (0.08, 1.0, 1.7, 18, 8, 40, 0.45, 0.5, "rust_light"))):
            pl = torn_sheet(w * s, l * s, c, seed=k + 3, jag=0.18, nx=4, ny=4, bx=-0.1 * s, thick=0.06 * s,
                            name="plate")
            move(pl, rot=(rx, ry, rz), loc=(x * s, y * s, z * s))
            plates.append(pl)
        random.seed(seed + 11)
        for k in range(7):
            y = (-0.5 + k * 0.26) * s
            z = (1.72 + 0.1 * math.sin(k)) * s
            x = random.uniform(-0.3, 0.3) * s
            Lq = random.uniform(0.18, 0.32) * s
            d = Vector((x * 1.2, 0.6, 1.0)).normalized()
            n = cyl(0.035 * s, Lq, color="rust_dark", segs=6, name="nail")
            move(n, loc=(0, 0, Lq / 2))
            orient_ob(n, (x, y, z - 0.12 * s), tuple(d))
            hd = cyl(0.065 * s, 0.035 * s, color="rust", segs=8, name="nailhead")
            move(hd, loc=(0, 0, Lq))
            orient_ob(hd, (x, y, z - 0.12 * s), tuple(d))
            spikes += [n, hd]
        bl = bolts_on([(0.38 * s, 0.25 * s, 1.83 * s), (-0.3 * s, 0.7 * s, 1.8 * s), (0.3 * s, -0.5 * s, 1.72 * s)],
                      r=0.06 * s, h=0.1 * s, color="steel_dark")
        spikes += bl
    parts += plates + spikes
    info = {"eyes": eyes, "ears": ears, "teeth": teeth, "nose": [nose], "whiskers": wh, "plates": plates,
            "spikes": spikes, "tail": tail, "feet": feet}
    # bones (unrotated)
    bones = [("Spine", (0, 1.05, 1.15), (0, -0.35, 1.2), None), ("Chest", (0, -0.35, 1.2), (0, -0.85, 1.12), "Spine"),
             ("Neck", (0, -0.85, 1.12), (0, -1.25, 1.12), "Chest"), ("Head", (0, -1.25, 1.12), (0, -2.2, 0.85), "Neck"),
             ("Tail1", (0, 1.5, 0.98), (0.6 * tail_curve, 3.1, 0.35), "Spine"),
             ("Tail2", (0.6 * tail_curve, 3.1, 0.35), (2.5 * tail_curve, 3.6, 0.6), "Tail1")]
    for side, L in ((1, "L"), (-1, "R")):
        bones += [(f"LegF{L}_Upper", (side * 0.38, -0.55, 0.95), (side * 0.45, -0.7, 0.45), "Chest"),
                  (f"LegF{L}_Lower", (side * 0.45, -0.7, 0.45), (side * 0.47, -0.95, 0.08), f"LegF{L}_Upper"),
                  (f"LegB{L}_Upper", (side * 0.5, 0.95, 0.95), (side * 0.62, 0.6, 0.55), "Spine"),
                  (f"LegB{L}_Lower", (side * 0.62, 0.6, 0.55), (side * 0.6, 1.0, 0.22), f"LegB{L}_Upper"),
                  (f"LegB{L}_Foot", (side * 0.6, 1.0, 0.22), (side * 0.6, 0.35, 0.06), f"LegB{L}_Lower")]
    bones = [(n, tuple(c * s for c in a), tuple(c * s for c in b), p) for n, a, b, p in bones]
    # place (yaw about Z, then translate)
    if yaw or origin != (0, 0, 0):
        for o in parts:
            move(o, rot=(0, 0, yaw), loc=origin)
        R = Matrix.Rotation(math.radians(yaw), 3, 'Z')
        bones = [(n, tuple(R @ Vector(a) + Vector(origin)), tuple(R @ Vector(b) + Vector(origin)), p)
                 for n, a, b, p in bones]
    return parts, bones, info


def smooth_path_pts(pts, n):
    return K.smooth_path(pts, n)


def rust_rat():
    parts, bones, info = rat_body(s=1.0, color="ma_rat_fur", seed=2)
    owner = {"Head": info["eyes"] + info["ears"] + info["teeth"] + info["nose"] + info["whiskers"],
             "Spine": info["plates"][::2] + info["spikes"][:10], "Chest": info["plates"][1:2] + info["spikes"][10:]}
    rig = [make_bone(n, a, b, parent=p, parts=owner.get(n, [])) for n, a, b, p in bones]
    export(parts, "Rust_Rat", CAT, rig=rig,
           roblox="Rigged quadruped (bones). Eyes = _Glow mesh (Neon).",
           notes="Ashborn. Dog-sized mutated rat, scrap plates and rusted nails grown into its back. ~7.5 studs incl. tail.")


# =====================================================================================================
# HOLLOWED SCAVENGER
# =====================================================================================================
def hollowed_eyes(face, r=0.04, color="glow_white"):
    return [sphere(r, loc=add(face["eyeL"], (0, 0.03, 0)), color=color, segs=8, rings=6, name="hollow_eye"),
            sphere(r, loc=add(face["eyeR"], (0, 0.03, 0)), color=color, segs=8, rings=6, name="hollow_eye")]


def ink_wound(center, normal, L=0.35, W=0.08, seed=0):
    """No gore: a crack in the husk leaking ink, with ash flakes."""
    rnd = random.Random(seed)
    parts = []
    c = sphere(1.0, color="ma_ink_wet", segs=10, rings=6, scale=(W, L / 2, W * 0.5), name="wound")
    q = Vector((0, 0, 1)).rotation_difference(Vector(normal).normalized())
    c.data.transform(q.to_matrix().to_4x4())
    move(c, loc=center)
    parts.append(c)
    for k in range(4):
        a = ico(0.025 + rnd.uniform(0, 0.02), subdiv=1, color="ash_light", name="ashflake")
        move(a, loc=add(center, (rnd.uniform(-W, W), rnd.uniform(-L / 2, L / 2), rnd.uniform(-W, W))))
        parts.append(a)
    return parts


def hollowed_scavenger():
    h = humanoid(H=5.7, color="ma_hull_skin", thin=0.86, muscle=0.85, gaunt=1.0, ribs=0.8, face="hollow", hunch=16,
                 head_tilt=-6, arm_a=16, elbow_bend=30, seed=11, hand_curl=55, knee_bend=14, stance=1.12,
                 hand_color="ma_hull_skin")
    J, s, body = h["J"], h["s"], h["body"]
    parts = list(h["parts"])
    zk = J["LeftKnee"][2]
    # clothing shells
    hoodie = garment(body, lambda x, y, z: z > J["Pelvis"][2] - 0.25 and z < J["Neck0"][2] + 0.05 and
                     abs(x) < 1.15 + 0.0 * z, "cloth_grey", offset=0.07, thick=0.05, tatter=0.3, holes=0.03, seed=2,
                     noise=0.03, name="hoodie")
    sleeves = garment(body, lambda x, y, z: abs(x) >= 0.9 and z > J["LeftElbow"][2] - 0.35, "cloth_grey", offset=0.06,
                      thick=0.05, tatter=0.25, holes=0.05, seed=3, noise=0.03, name="sleeves")
    pants = garment(body, lambda x, y, z: z < J["Pelvis"][2] + 0.25 and z > 0.55, "canvas", offset=0.055,
                    thick=0.05, tatter=0.25, holes=0.03, seed=5, noise=0.03, name="pants")
    boots = garment(body, lambda x, y, z: z < 0.85, "leather_dark", offset=0.06, thick=0.06, tatter=0.0, seed=6,
                    noise=0.01, name="boots")
    vest = garment(body, lambda x, y, z: J["Waist"][2] - 0.2 < z < J["Upper"][2] + 0.05 and abs(x) < 0.62,
                   "ma_hivis_dirty", offset=0.13, thick=0.03, tatter=0.2, holes=0.12, seed=8, noise=0.02, name="vest")
    parts += [hoodie, sleeves, pants, boots, vest]
    for side in (1, -1):  # boot soles + toe caps
        a = J["LeftAnkle" if side > 0 else "RightAnkle"]
        parts.append(box((0.42 * s, 1.05 * s, 0.1 * s), loc=(a[0], -0.22 * s, 0.05 * s), color="rubber", bevel=0.03))
    # hood (shell of the back/top of the head, pulled forward)
    head = h["head"][0]
    hc = Vector(J["Head"])
    beanie = garment(head, lambda x, y, z: z > hc.z + 0.12 and not (y < hc.y - 0.2 and z < hc.z + 0.2),
                     "cloth_black", offset=0.05, thick=0.04, tatter=0.06, holes=0.02, seed=9, noise=0.02, name="beanie")
    sculpt(beanie, [("push", tuple(hc + Vector((0.05, 0.1, 0.45))), 0.3, (0.02, 0.06, 0.05))])
    # welding goggles pushed up on the forehead, strap around the head
    gog = []
    for sx in (1, -1):
        g = lathe([(0.0, 0.0), (0.1, 0.0), (0.11, 0.05), (0.1, 0.1), (0.075, 0.11), (0.0, 0.1)], color="steel_dark",
                  segs=14, name="goggle")
        orient_ob(g, tuple(hc + Vector((sx * 0.12, -0.31, 0.21))), (0, -1, 0.35))
        ln = cyl(0.075, 0.02, color="glass_dark", segs=14, name="goggle_lens")
        orient_ob(ln, tuple(hc + Vector((sx * 0.12, -0.42, 0.25))), (0, -1, 0.35))
        gog += [g, ln]
    strap = torus(0.33, 0.03, color="rubber", seg=24, seg2=5, scale=(1.0, 1.15, 1.0), name="goggle_strap")
    move(strap, rot=(-18, 0, 0), loc=tuple(hc + Vector((0, 0.0, 0.2))))
    gog.append(strap)
    hood = beanie
    parts += [beanie] + gog
    # face wrap (scarf) over mouth + neck
    n1 = Vector(J["Neck0"]).lerp(Vector(J["Neck1"]), 0.35)
    scarf = torus(0.3, 0.1, color="cloth_red", seg=18, seg2=7, scale=(1.0, 1.1, 1.0), name="scarf")
    move(scarf, rot=(-20, 0, 0), loc=tuple(n1 + Vector((0, -0.02, 0))))
    add_noise(scarf, 0.03, scale=6.0, seed=3)
    tail = tube([tuple(n1 + Vector((0.2, 0.25, -0.05))), tuple(n1 + Vector((0.32, 0.42, -0.5))),
                 tuple(n1 + Vector((0.3, 0.48, -1.0)))], [0.09, 0.08, 0.06], color="cloth_red", segs=6, smooth=2,
                flat=0.35, name="scarf_tail")
    parts += [scarf, tail]
    eyes = hollowed_eyes(h["face"])
    parts += eyes
    # dog tag + hollowed tag on a ball chain
    ch_pts = [add(J["Neck1"], (x, y, z)) for x, y, z in ((0.2, -0.05, -0.1), (0.15, -0.3, -0.45), (0, -0.4, -0.7),
                                                      (-0.15, -0.3, -0.45), (-0.2, -0.05, -0.1))]
    parts.append(tube(ch_pts, 0.012, color="steel", segs=5, smooth=2, caps=True, name="tagchain"))
    tag = box((0.14, 0.03, 0.22), loc=add(J["Neck1"], (0.02, -0.43, -0.82)), rot=(8, 0, 10), color="steel_light",
              bevel=0.02)
    tag2 = box((0.13, 0.03, 0.2), loc=add(J["Neck1"], (-0.06, -0.45, -0.85)), rot=(5, 0, -12), color="rust_light",
               bevel=0.02)
    parts += [tag, tag2]
    # tire-rubber pauldron strapped with a seatbelt on the right shoulder
    rs = Vector(J["RightShoulder"])
    tire = torus(0.42, 0.14, color="rubber", seg=20, seg2=8, arc=150, name="tire_pad")
    move(tire, rot=(90, 0, 0))
    move(tire, rot=(0, 0, 90), loc=tuple(rs + Vector((-0.03, 0.0, -0.05))))
    belt = tube([tuple(rs + Vector((0.15, -0.35, 0.2))), tuple(Vector(J["Chest"]) + Vector((0.2, -0.47, -0.2))),
                 tuple(Vector(J["Waist"]) + Vector((0.55, -0.3, 0.0))), tuple(Vector(J["Waist"]) + Vector((0.55, 0.3, 0.1))),
                 tuple(Vector(J["Chest"]) + Vector((0.1, 0.5, 0.0))), tuple(rs + Vector((0.15, 0.35, 0.2)))],
                0.06, color="cloth_black", segs=6, smooth=3, flat=0.25, name="seatbelt")
    buckle = box((0.16, 0.05, 0.2), loc=tuple(Vector(J["Chest"]) + Vector((0.2, -0.52, -0.2))), color="chrome", bevel=0.02)
    parts += [tire, belt, buckle]
    # hubcap buckler on the left forearm
    lw, le = Vector(J["LeftWrist"]), Vector(J["LeftElbow"])
    mid = le.lerp(lw, 0.5)
    hub = lathe([(0.0, 0.12), (0.25, 0.11), (0.5, 0.06), (0.62, 0.0), (0.64, -0.03), (0.58, -0.02), (0.0, 0.02)],
                color="steel_light", segs=28, name="hubcap")
    for k in range(5):
        a = k * 72
        sp = box((0.06, 0.4, 0.04), loc=(0, 0.3, 0.09), color="steel", bevel=0.01, name="spoke")
        move(sp, rot=(0, 0, a))
        parts.append(place_axes(sp, tuple(mid + Vector((0.18, -0.05, 0))), (0, 1, 0), (1, 0, 0)))
    place_axes(hub, tuple(mid + Vector((0.18, -0.05, 0))), (0, 1, 0), (1, 0, 0))
    straps = []
    for t in (0.3, 0.7):
        st = torus(0.15, 0.03, color="leather", seg=12, seg2=5, name="strap")
        orient_ob(st, tuple(le.lerp(lw, t)), tuple(lw - le))
        straps.append(st)
    parts += [hub] + straps
    # rebar blade in the right hand (bent rebar, taped grip, sharpened flattened end)
    rw = Vector(J["RightWrist"])
    hd = Vector(J["RightHandDir"])
    grip = rw + hd * 0.33 * s
    fwd = Vector((-0.15, -1.0, 0.35)).normalized()
    reb_pts = [tuple(grip - fwd * 0.5), tuple(grip + fwd * 0.6), tuple(grip + fwd * 1.8 + Vector((0, 0, 0.1))),
               tuple(grip + fwd * 2.9 + Vector((0.05, 0, 0.05)))]
    rebar = tube(reb_pts, [0.07, 0.07, 0.065, 0.06], color="rust", segs=8, smooth=2, name="rebar")
    ribs_ = []
    for t in range(2, 11):
        p = grip + fwd * (0.6 + t * 0.2)
        r = torus(0.07, 0.014, color="rust_dark", seg=8, seg2=4, name="rebar_rib")
        orient_ob(r, (0, 0, 0), tuple(fwd))
        move(r, rot=(0, 0, 0), loc=tuple(p))
        ribs_.append(r)
    edge = blade([(0, -0.1), (0.9, -0.12), (1.25, 0.0), (0.9, 0.06), (0, 0.05)], thickness=0.06, color="steel_dark",
                 name="rebar_edge")
    place_axes(edge, tuple(grip + fwd * 2.1), tuple(fwd), (1, 0, 0))
    tape = []
    for k in range(9):
        t = torus(0.085, 0.022, color="tape_grey", seg=10, seg2=4, name="tape")
        orient_ob(t, (0, 0, 0), tuple(fwd))
        move(t, loc=tuple(grip + fwd * (-0.4 + k * 0.1)))
        tape.append(t)
    weapon = [rebar, edge] + ribs_ + tape
    parts += weapon
    # scavenger's sack on the back
    bag = rock(0.55, loc=tuple(Vector(J["Chest"]) + Vector((0.05, 0.65, -0.1))), color="burlap", seed=4, subdiv=2,
               jitter=0.12, scale=(1.0, 0.6, 1.1))
    bag_tie = torus(0.2, 0.05, loc=tuple(Vector(J["Chest"]) + Vector((0.05, 0.66, 0.5))), color="cloth_brown", seg=10, seg2=5)
    pipe = cyl(0.08, 1.7, loc=tuple(Vector(J["Chest"]) + Vector((-0.35, 0.75, 0.4))), rot=(10, -25, 0), color="rust_light")
    parts += [bag, bag_tie, pipe]
    # ink wounds (no gore)
    parts += ink_wound(tuple(Vector(J["LeftElbow"]).lerp(Vector(J["LeftShoulder"]), 0.5) + Vector((0.1, -0.12, 0))),
                       (0.3, -1, 0), seed=1)
    parts += ink_wound(tuple(Vector(J["RightKnee"]) + Vector((0, -0.22, 0.3))), (0, -1, 0), L=0.25, seed=2)
    rig = r15_rig(J, head_parts=eyes + gog + [beanie],
                  hand_parts={"Left": h["hands"]["Left"], "Right": h["hands"]["Right"] + weapon},
                  torso_parts=[tag, tag2, buckle, bag, bag_tie, pipe])
    for b in rig:
        if b["name"] == "LeftLowerArm":
            b["parts"] += [hub] + straps + [p for p in parts if p.name.startswith("spoke")]
        if b["name"] == "RightUpperArm":
            b["parts"].append(tire)
    export(parts, "Hollowed_Scavenger", CAT, rig=rig,
           roblox="Rigged R15-style humanoid (bones). Rebar blade bound to RightHand, hubcap buckler to LeftLowerArm. "
                  "Hollow eye glints = _Glow (Neon).",
           notes="Hollowed. Ragged Stray husk in a hoodie, torn hi-vis vest, seatbelt bandolier, tire pauldron. ~5.7 studs.")


# =====================================================================================================
# GLASS CROW (Ashborn)
# =====================================================================================================
def glass_crow():
    s = 1.25
    sk = Skel()
    root = sk.add((0, 0.05 * s, 1.55 * s), (0.6 * s, 0.62 * s), "Body")
    sk.chain(root, [(0, 0.65 * s, 1.35 * s), (0, 1.1 * s, 1.2 * s)], [(0.48 * s, 0.45 * s), (0.2 * s, 0.14 * s)],
             names=["Rump", "TailBase"], sub=2)
    sk.chain(root, [(0, -0.45 * s, 1.95 * s), (0, -0.62 * s, 2.35 * s), (0, -0.7 * s, 2.7 * s)],
             [(0.52 * s, 0.5 * s), (0.3 * s, 0.3 * s), (0.36 * s, 0.38 * s)], names=["Chest", "Neck", "Head"], sub=2)
    for side in (1, -1):  # feathered thighs
        sk.chain(root, [(side * 0.28 * s, 0.05 * s, 1.15 * s), (side * 0.26 * s, 0.12 * s, 0.85 * s)],
                 [(0.25 * s, 0.25 * s), (0.12 * s, 0.12 * s)], sub=1)
    body = sk.build("ma_crow_feather", subdiv=2, lumpy=0.02, seed=5, name="crow")
    sculpt(body, [("bulge", (0, -0.85 * s, 2.72 * s), (0.25 * s, 0.25 * s, 0.25 * s), 0.04 * s),   # forehead
                  ("push", (0, -0.6 * s, 2.15 * s), (0.4 * s, 0.3 * s, 0.4 * s), (0, -0.06 * s, 0)),     # throat hackles
                  ("bulge", (0, -0.3 * s, 1.8 * s), (0.5 * s, 0.4 * s, 0.5 * s), 0.05 * s)])
    parts = [body]
    hc = Vector((0, -0.7 * s, 2.7 * s))
    # beak: upper + lower mandible (heavy crow beak)
    up = tube([tuple(hc + Vector((0, -0.25 * s, 0.05 * s))), tuple(hc + Vector((0, -0.55 * s, 0.03 * s))),
               tuple(hc + Vector((0, -0.85 * s, -0.04 * s))), tuple(hc + Vector((0, -1.0 * s, -0.14 * s)))],
              [0.17 * s, 0.12 * s, 0.06 * s, 0.01 * s], color="obsidian", segs=10, smooth=3, flat=0.75, name="beak_up")
    lo = tube([tuple(hc + Vector((0, -0.25 * s, -0.08 * s))), tuple(hc + Vector((0, -0.55 * s, -0.1 * s))),
               tuple(hc + Vector((0, -0.82 * s, -0.12 * s)))], [0.13 * s, 0.08 * s, 0.02 * s], color="obsidian", segs=10,
              smooth=3, flat=0.6, name="beak_lo")
    sculpt(up, [("ridge", tuple(hc + Vector((0, -0.25 * s, 0.17 * s))), tuple(hc + Vector((0, -0.85 * s, 0.03 * s))),
                 0.06 * s, 0.02 * s)])
    parts += [up, lo]
    eyes = [sphere(0.07 * s, loc=tuple(hc + Vector((sx * 0.25 * s, -0.2 * s, 0.07 * s))), color="glow_amber", segs=10,
                   rings=6) for sx in (1, -1)]
    parts += eyes
    # legs (scaly) + toes + talons
    legs = []
    for side in (1, -1):
        knee = Vector((side * 0.26 * s, 0.14 * s, 0.85 * s))
        foot = Vector((side * 0.3 * s, -0.02 * s, 0.1 * s))
        legs.append(tube([tuple(knee), tuple(knee.lerp(foot, 0.5) + Vector((0, 0.03, 0))), tuple(foot)],
                         [0.08 * s, 0.055 * s, 0.06 * s], color="chitin", segs=8, smooth=2, name="tarsus"))
        legs += toes(tuple(foot + Vector((0, -0.05, -0.04))), (side * 0.1, -1, 0), 3, 0.3 * s, 0.38 * s, 0.035 * s,
                     "chitin", claws="obsidian", s=s, down=0.05)
        legs += toes(tuple(foot + Vector((0, 0.05, -0.04))), (0, 1, 0), 1, 0.0, 0.25 * s, 0.035 * s, "chitin",
                     claws="obsidian", s=s, down=0.05)
    parts += legs
    # wings: half-raised, threatening.  Arm bones as skin tubes + layered feathers + glass shards.
    wing_parts = {}
    for side, L in ((1, "L"), (-1, "R")):
        S = Vector((side * 0.42 * s, -0.25 * s, 1.95 * s))
        E = Vector((side * 1.05 * s, 0.2 * s, 2.45 * s))
        W = Vector((side * 1.8 * s, 0.05 * s, 3.05 * s))
        T = Vector((side * 2.35 * s, 0.25 * s, 3.5 * s))
        arm = tube([tuple(S), tuple(E), tuple(W), tuple(T)], [0.2 * s, 0.14 * s, 0.1 * s, 0.05 * s],
                   color="ma_crow_feather", segs=10, smooth=2, flat=0.7, name="wingarm")
        back = Vector((0, 1, -0.35)).normalized()
        nrm = (W - S).cross(back).normalized() * side
        if nrm.z < 0:
            nrm = -nrm
        f2, f3, sh_ = [arm], [], []
        rnd = random.Random(7 + side)
        # primaries off the hand: fan from along-arm to backwards
        for k in range(9):
            t = k / 8
            base = W.lerp(T, 1 - t * 0.9)
            dirv = ((T - W).normalized() * (1 - t) + (back + Vector((side * 0.15, 0, -0.2))) * t).normalized()
            Lf = (1.9 - t * 0.5) * s
            col = "ma_crow_feather"
            if k in (2, 5):
                f3.append(shard(tuple(base), tuple(dirv), tuple(nrm), Lf * 0.9, 0.32 * s, "mirror", 0.05, seed=k))
                continue
            f3.append(feather(tuple(base - nrm * 0.02 * k), tuple(dirv), tuple(nrm), Lf, 0.28 * s, col, notch=0.06))
        # secondaries along forearm
        for k in range(8):
            t = k / 7
            base = E.lerp(W, t)
            dirv = (back + Vector((side * 0.12 * (1 - t), 0, -0.1))).normalized()
            Lf = (1.3 + 0.15 * t) * s
            if k == 3:
                f2.append(shard(tuple(base), tuple(dirv), tuple(nrm), Lf, 0.35 * s, "glass", 0.05, seed=20 + k))
                continue
            f2.append(feather(tuple(base - nrm * 0.015 * k), tuple(dirv), tuple(nrm), Lf, 0.3 * s, "ma_crow_feather"))
        # tertials / coverts (shorter, on top)
        for k in range(10):
            t = k / 9
            base = S.lerp(W, 0.15 + 0.85 * t) + nrm * 0.06 * s
            dirv = (back + Vector((side * 0.2, 0, 0.05))).normalized()
            f2.append(feather(tuple(base), tuple(dirv), tuple(nrm), (0.75 - 0.2 * t) * s, 0.26 * s, "ma_crow_feather",
                              thick=0.03))
        # glass shards breaking out along the leading edge
        for k in range(4):
            base = E.lerp(W, 0.15 + k * 0.25) + nrm * 0.05
            d = (nrm * 0.6 + (W - E).normalized() * 0.2 + Vector((0, -0.4, 0.3))).normalized()
            sh_.append(shard(tuple(base), tuple(d), tuple(Vector((0, 1, 0)).cross(d)), rnd.uniform(0.35, 0.6) * s,
                             0.16 * s, "mirror" if k % 2 else "glass", 0.04, seed=40 + k))
        wing_parts[L] = (S, E, W, T, [arm], f2, f3, sh_)
        parts += f2 + f3 + sh_ + [arm]
    # tail fan
    tail = []
    for k in range(7):
        t = (k - 3) / 3
        d = Vector((t * 0.4, 1.0, -0.35)).normalized()
        b = Vector((t * 0.08 * s, 1.0 * s, 1.25 * s))
        if k == 4:
            tail.append(shard(tuple(b), tuple(d), (0, 0.3, 1), 1.2 * s, 0.25 * s, "mirror", 0.04, seed=60))
        else:
            tail.append(feather(tuple(b + Vector((0, 0, 0.01 * abs(k - 3)))), tuple(d), (0, 0.35, 1), 1.5 * s * (1 - abs(t) * 0.15),
                                0.3 * s, "ma_crow_feather"))
    parts += tail
    # back shards (crow glass growing out of the feathers)
    back_sh = []
    for k, (x, y, z, L) in enumerate(((0.1, 0.1, 2.05, 0.6), (-0.15, 0.35, 1.95, 0.45), (0.2, -0.2, 2.2, 0.5),
                                      (-0.05, 0.55, 1.75, 0.38))):
        d = Vector((x * 1.5, 0.5, 1.0)).normalized()
        back_sh.append(shard((x * s, y * s, z * s - 0.1), tuple(d), (1, 0, 0), L * s, 0.2 * s, "mirror" if k % 2 else "glass",
                             0.05, seed=80 + k))
    parts += back_sh
    rig = [make_bone("Body", (0, 0.9 * s, 1.3 * s), (0, -0.45 * s, 1.95 * s), parts=back_sh),
           make_bone("Neck", (0, -0.45 * s, 1.95 * s), (0, -0.65 * s, 2.45 * s), parent="Body"),
           make_bone("Head", (0, -0.65 * s, 2.45 * s), tuple(hc + Vector((0, -0.9 * s, 0))), parent="Neck",
                     parts=[up] + eyes),
           make_bone("Jaw", tuple(hc + Vector((0, -0.2 * s, -0.08 * s))), tuple(hc + Vector((0, -0.8 * s, -0.12 * s))),
                     parent="Head", parts=[lo]),
           make_bone("Tail", (0, 1.0 * s, 1.25 * s), (0, 2.3 * s, 0.8 * s), parent="Body", parts=tail)]
    for side, L in ((1, "L"), (-1, "R")):
        S, E, W, T, arm, f2, f3, sh_ = wing_parts[L]
        rig += [make_bone(f"Wing{L}_Upper", tuple(S), tuple(E), parent="Body"),
                make_bone(f"Wing{L}_Lower", tuple(E), tuple(W), parent=f"Wing{L}_Upper", parts=f2 + sh_),
                make_bone(f"Wing{L}_Hand", tuple(W), tuple(T), parent=f"Wing{L}_Lower", parts=f3),
                make_bone(f"Leg{L}_Upper", (side * 0.26 * s, 0.05 * s, 1.3 * s), (side * 0.26 * s, 0.14 * s, 0.85 * s),
                          parent="Body"),
                make_bone(f"Leg{L}_Lower", (side * 0.26 * s, 0.14 * s, 0.85 * s), (side * 0.3 * s, -0.02 * s, 0.1 * s),
                          parent=f"Leg{L}_Upper")]
    export(parts, "Glass_Crow", CAT, rig=rig,
           roblox="Rigged bird (bones). Wings half-raised; feathers bound rigidly to wing bones. Eyes = _Glow (Neon).",
           notes="Ashborn. Oversized crow with mirror-glass shards growing through its feathers (Crow Glass). "
                 "~4.4 studs tall, ~6 stud wingspan.")


if __name__ == "__main__":
    B = [("Paper_Shade", paper_shade), ("Rust_Rat", rust_rat), ("Hollowed_Scavenger", hollowed_scavenger),
         ("Glass_Crow", glass_crow)]
    try:
        from monsters_a_towking import tow_king
        B.append(("The_Tow_King", tow_king))
    except ImportError:
        pass
    K.run_batch(B)
