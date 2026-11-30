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


# =====================================================================================================
# BOSS: THE TOW-KING  (a tow truck rebuilt into a crawling scrap giant)
# =====================================================================================================
def box1(size=(1, 1, 1), loc=(0, 0, 0), rot=(0, 0, 0), color="ash", bevel=0.0, name="box", taper=None, segments=1):
    """single-segment bevel boxes keep the boss under the triangle budget"""
    return K.box(size, loc, rot, color, bevel, name, taper, segments)


def tow_king():
    P = {}   # parts per bone
    def put(bone, *objs):
        for o in objs:
            if isinstance(o, (list, tuple)):
                P.setdefault(bone, []).extend(o)
            else:
                P.setdefault(bone, []).append(o)

    # ---------------- cab = head (tilted down/forward) ----------------
    cab = []
    cab.append(box1((8.0, 6.2, 3.6), loc=(0, 0, 1.8), color="ma_tow_paint", bevel=0.25, segments=2))
    cab.append(box1((7.6, 4.6, 3.1), loc=(0, 0.6, 5.1), color="ma_tow_paint", bevel=0.3, taper=(0.96, 0.84), segments=2))
    cab.append(box1((6.6, 0.14, 2.3), loc=(0, -1.58, 5.15), rot=(-16, 0, 0), color="glass_dark"))        # windscreen
    # windscreen cracks (thin dark ridges)
    for k in range(5):
        a = k * 37 + 10
        cr = box1((0.05, 0.06, 1.2 + k * 0.15), loc=(0.8, -1.66, 5.1), rot=(-16, a, 0), color="soot")
        cab.append(cr)
    for x in (-3.84, 3.84):
        cab.append(box1((0.12, 2.6, 1.8), loc=(x, 0.6, 5.2), color="glass_dark"))                         # side window
        cab.append(box1((0.15, 0.5, 0.18), loc=(x * 1.02, -0.3, 3.2), color="chrome", bevel=0.04))        # handle
        cab.append(box1((0.1, 0.25, 0.9), loc=(x * 1.04, -1.6, 5.6), rot=(0, 0, 0), color="steel_dark"))  # mirror arm
        cab.append(box1((0.25, 0.7, 1.1), loc=(x * 1.12, -1.7, 5.9), color="chrome", bevel=0.05))         # mirror
    # upper grille (stays with the head) + headlights = eyes
    cab.append(box1((6.4, 0.5, 1.6), loc=(0, -3.2, 2.6), color="steel_dark", bevel=0.08))
    for i in range(5):
        cab.append(box1((6.0, 0.25, 0.1), loc=(0, -3.45, 2.0 + i * 0.3), color="chrome", bevel=0.02))
    eyes = []
    for x in (-2.75, 2.75):
        cab.append(cyl(0.62, 0.3, loc=(x, -3.25, 2.55), rot=(90, 0, 0), color="chrome", segs=20))
        eyes.append(cyl(0.5, 0.2, loc=(x, -3.38, 2.55), rot=(90, 0, 0), color="glow_amber", segs=20))
        eyes.append(cyl(0.22, 0.12, loc=(x * 0.78, -3.3, 1.55), rot=(90, 0, 0), color="glow_amber", segs=12))
    # roof light bar = the crown, with rebar spikes
    cab.append(box1((5.6, 0.9, 0.35), loc=(0, 0.2, 6.75), color="steel_dark", bevel=0.06))
    for k in range(6):
        x = -2.3 + k * 0.92
        eyes.append(box1((0.62, 0.7, 0.4), loc=(x, 0.2, 7.05), color="glow_amber", bevel=0.08))
    for k in range(7):
        x = -3.0 + k * 1.0
        h = 1.6 + (0.9 if k == 3 else 0.4 * (k % 2))
        sp = cone(0.12, h, color="rust_dark", segs=6, name="crown_spike")
        move(sp, rot=(-10 + 4 * (k - 3), (k - 3) * 6, 0), loc=(x, 0.65, 6.95 + h / 2))
        cab.append(sp)
    # cab furniture: sun visor, roof marker lights
    cab.append(box1((7.0, 0.8, 0.12), loc=(0, -1.6, 6.55), rot=(-8, 0, 0), color="ma_tow_paint", bevel=0.03))
    # ---- transform head: tilt down 14 deg about the back-bottom edge, then place
    for o in cab + eyes:
        move(o, rot=(-14, 0, 0), loc=(0, -9.0, 4.2))
    put("Head", cab, eyes)
    # ---------------- jaw = bumper + lower grille, dropped open ----------------
    jaw = []
    jaw.append(box1((8.8, 1.0, 1.0), loc=(0, -0.6, -0.4), color="steel_dark", bevel=0.15))              # bumper
    jaw.append(box1((6.2, 0.8, 1.2), loc=(0, -0.2, 0.4), color="rust", bevel=0.08))
    for k in range(9):                                                                                 # teeth
        x = -3.6 + k * 0.9
        t = cone(0.22, 1.1 + 0.3 * (k % 2), color="steel", segs=6, name="tooth")
        move(t, loc=(x, -0.5, 1.4 + 0.15 * (k % 2)))
        jaw.append(t)
    for x in (-4.2, 4.2):
        jaw.append(box1((0.7, 1.1, 0.35), loc=(x, -0.5, -0.4), color="paint_yellow", bevel=0.04))      # hazard ends
    for o in jaw:
        move(o, rot=(34, 0, 0), loc=(0, -11.6, 4.0))
    put("Jaw", jaw)
    # ---------------- body: chassis, engine, toolboxes, fuel tank, spine of tires ----------------
    body = []
    for x in (-1.9, 1.9):
        body.append(beam((x, -7.5, 5.0), (x, 3.0, 4.4), 0.45, 0.9, "rust_dark", bevel=0.05))
        body.append(beam((x, 3.0, 4.4), (x, 12.5, 3.6), 0.45, 0.9, "rust_dark", bevel=0.05))
    for y in (-6.0, -1.0, 4.0, 9.0):
        body.append(beam((-2.2, y, 4.6 - y * 0.06), (2.2, y, 4.6 - y * 0.06), 0.35, 0.6, "steel_dark", bevel=0.04))
    # engine block behind the head (exposed heart)
    body.append(box1((3.4, 3.6, 2.4), loc=(0, -6.0, 6.3), color="iron", bevel=0.12))
    for x in (-1.0, 1.0):
        body.append(box1((0.9, 3.4, 0.6), loc=(x, -6.0, 7.75), color="rust", bevel=0.08))               # valve covers
    body.append(cyl(0.7, 0.35, loc=(0, -7.9, 6.8), rot=(90, 0, 0), color="steel_dark", segs=16))        # pulley
    heart = [box1((2.4, 0.2, 1.0), loc=(0, -4.15, 6.0), color="glow_ember", bevel=0.05)]               # furnace glow
    for x in (-1.75, 1.75):
        for k in range(3):
            heart.append(box1((0.12, 0.6, 0.35), loc=(x, -6.9 + k * 1.0, 6.0), color="glow_ember"))
    body += [cyl(0.32, 6.5, loc=(x, -3.4, 9.3), rot=(-8, 4 * (1 if x > 0 else -1), 0), color="rust_dark", segs=10)
             for x in (-2.6, 2.6)]                                                                     # exhaust stacks
    body += [cyl(0.4, 0.5, loc=(x, -3.0, 12.45), rot=(-30, 0, 0), color="soot", segs=10) for x in (-2.75, 2.75)]
    # bonnet bent over the engine like a carapace, fenders over the shoulder wheels, crane housing
    hood = box1((5.0, 4.4, 0.25), loc=(0, 0, 0), color="ma_tow_paint", bevel=0.08, name="bonnet", segments=1)
    subdivide(hood, 4)
    sculpt(hood, [("push", (0, 0, 0), (3.2, 3.0, 2.0), (0, 0, 0.6))])
    move(hood, rot=(-6, 0, 0), loc=(0, -6.2, 8.4))
    body.append(hood)
    for side in (1, -1):
        fd = torus(1.95, 0.22, color="ma_tow_paint", seg=14, seg2=5, arc=170, name="fender")
        move(fd, rot=(0, 90, 0))
        move(fd, loc=(side * 4.9, -5.5, 7.4))
        body.append(fd)
    body.append(box1((4.6, 5.2, 3.0), loc=(0, 1.2, 7.0), rot=(5, 0, 0), color="ma_tow_paint", bevel=0.15))
    body.append(box1((4.7, 0.25, 2.6), loc=(0, -1.45, 7.1), color="steel_dark", bevel=0.04))
    for k in range(4):
        body.append(box1((4.65, 0.18, 0.12), loc=(0, 3.83, 5.9 + k * 0.6), color="steel", bevel=0.02, segments=1))
    # wrecker body: side toolboxes + deck
    for x in (-3.3, 3.3):
        body.append(box1((1.6, 5.2, 2.2), loc=(x, 2.0, 5.2), color="ma_tow_paint", bevel=0.1))
        body.append(box1((1.65, 5.0, 0.08), loc=(x, 2.0, 6.0), color="steel", bevel=0.02))
        for k in range(3):
            body.append(box1((0.08, 1.4, 1.6), loc=(x * 1.25, 0.4 + k * 1.65, 5.1), color="ma_tow_paint", bevel=0.03))
            body.append(box1((0.12, 0.4, 0.12), loc=(x * 1.28, 0.4 + k * 1.65, 5.6), color="chrome", bevel=0.02))
    body.append(box1((5.2, 9.0, 0.35), loc=(0, 6.5, 4.6), rot=(4, 0, 0), color="steel", bevel=0.05))      # deck plate
    body.append(cyl(0.85, 3.0, loc=(-3.0, -3.0, 4.6), rot=(0, 90, 0), color="chrome", segs=16))          # fuel tank
    for t in (-0.9, 0.9):
        body.append(torus(0.88, 0.05, loc=(-3.0 + t, -3.0, 4.6), rot=(0, 90, 0), color="steel_dark", seg=16, seg2=4))
    # spine: stacked tires and bent rebar spines along the back
    for k, (y, z) in enumerate(((-2.6, 8.9), (4.6, 8.0), (8.4, 6.0))):
        body += wheel((0, y, z), r=1.45, w=0.85, axis=(0, 0.25 + 0.1 * k, 1), hub=False, segs=16)
    for k in range(6):
        y = -3.2 + k * 1.8
        z = 7.6 - k * 0.25
        sp = tube([(0.0, y, z), (0.15, y + 0.4, z + 1.2), (0.0, y + 1.0, z + 2.0 - k * 0.12)], [0.11, 0.09, 0.02],
                  color="rust", segs=6, smooth=2, name="rebar_spine")
        body.append(sp)
    # rear axle wheels (it drags its hind end on dual wheels) + fenders
    rear = {}
    for y, tag in ((8.2, "1"), (11.6, "2")):
        for side, L in ((1, "L"), (-1, "R")):
            w = wheel((side * 3.7, y, 1.75), r=1.75, w=1.15, axis=(side, 0, 0))
            w2 = wheel((side * 2.5, y, 1.75), r=1.7, w=1.0, axis=(side, 0, 0), hub=False, segs=18)
            rear[L + tag] = w + w2
        body.append(beam((-3.2, y, 1.75), (3.2, y, 1.75), 0.5, 0.5, "steel_dark", bevel=0.05))           # axle
    for side in (1, -1):
        body.append(box1((1.6, 7.0, 0.25), loc=(side * 3.6, 9.9, 3.75), rot=(0, side * 8, 0), color="rust", bevel=0.05))
        body.append(beam((side * 1.9, 9.9, 3.7), (side * 3.0, 9.9, 2.2), 0.5, 0.5, "rust_dark"))           # springs hanger
    # tail lights (small glow)
    tails = [box1((0.6, 0.15, 0.4), loc=(x, 13.5, 3.6), color="glow_ember", bevel=0.03) for x in (-2.0, 2.0)]
    body.append(box1((5.0, 0.4, 0.8), loc=(0, 13.4, 3.4), color="steel_dark", bevel=0.06))                  # rear bumper
    put("Body", body, heart, tails)
    # ---------------- crawling arms ----------------
    for side, L in ((1, "L"), (-1, "R")):
        S = Vector((side * 4.6, -5.5, 7.4))
        E = Vector((side * 8.6, -8.4, 7.0))
        Wr = Vector((side * 7.8, -13.6, 1.5))
        upper, lower, handp = [], [], []
        upper += wheel(tuple(S), r=1.6, w=1.1, axis=(side, 0, 0), lugs=True)                                         # shoulder wheel
        upper.append(beam(tuple(S), tuple(E), 1.4, 1.9, "ma_tow_paint", bevel=0.1, roll=side * 20))
        upper.append(beam(tuple(S + Vector((0, 0.5, 0.9))), tuple(E + Vector((0, 0.4, 0.8))), 0.9, 0.5, "rust", bevel=0.05))
        upper.append(beam(tuple(S + Vector((0, 0, -0.9))), tuple(E + Vector((0, 0, -0.75))), 0.25, 0.6, "steel_dark",
                          bevel=0.03))
        upper += piston(tuple(S + Vector((side * 0.2, 0.6, 1.2))), tuple(E + Vector((-side * 0.3, 0.8, 0.9))), 0.3)
        # car door armour on the upper arm
        dr = box1((0.15, 3.0, 2.0), color="ma_cab_paint", bevel=0.06, name="door")
        place = S.lerp(E, 0.5) + Vector((side * 0.6, 0, 0.3))
        move(dr, rot=(0, side * 12, -side * 38), loc=tuple(place))
        upper.append(dr)
        upper.append(box1((0.12, 1.6, 0.8), loc=tuple(place + Vector((side * 0.09, -0.2, 0.45))), rot=(0, side * 12, -side * 38),
                         color="glass_dark"))
        # elbow joint
        lower += wheel(tuple(E), r=1.05, w=0.9, axis=(side, 0.2, 0), hub=True, segs=18)
        # forearm: leaf-spring stack + axle tube + ram
        for k in range(4):
            off = Vector((0, 0, 0.18 * k))
            lower.append(beam(tuple(E + off + Vector((0, 0, -0.2))), tuple(Wr + off * 0.6 + Vector((0, 0.3, 0.3))),
                              0.7 - 0.08 * k, 0.14, "steel_dark", bevel=0.02))
        lower.append(beam(tuple(E + Vector((side * 0.4, 0, 0.2))), tuple(Wr + Vector((side * 0.3, 0.2, 0.6))), 1.1, 1.0,
                          "rust", bevel=0.06))
        lower.append(beam(tuple(E.lerp(Wr, 0.1) + Vector((side * 0.6, 0, 0.5))), tuple(E.lerp(Wr, 0.75) + Vector((side * 0.7, 0.2, 0.7))),
                          0.12, 1.5, "ma_cab_paint", bevel=0.03))
        lower += piston(tuple(E + Vector((-side * 0.5, -0.2, 0.9))), tuple(Wr + Vector((-side * 0.5, 0.6, 0.9))), 0.24)
        lower += chain_links(tuple(E + Vector((side * 0.5, -0.5, -0.6))), tuple(Wr + Vector((side * 0.8, 1.2, 0.8))),
                             link=0.7, wire=0.1, color="steel_dark", sag=0.9)
        # hand: wheel-rim palm + four crowbar fingers + thumb, gripping the ground
        palm = lathe([(0.0, -0.3), (0.9, -0.3), (1.1, -0.15), (1.1, 0.15), (0.9, 0.3), (0.0, 0.3)], color="rust", segs=16,
                     name="palm")
        orient_ob(palm, tuple(Wr + Vector((0, -0.4, -0.2))), (0, -0.3, 1))
        handp.append(palm)
        for k in range(4):
            a = math.radians(-50 + k * 33)
            d = Vector((side * math.sin(a), -math.cos(a), 0))
            b = Wr + Vector((0, -0.3, 0.0)) + d * 0.8
            f = tube([tuple(b), tuple(b + d * 1.3 + Vector((0, 0, 0.3))), tuple(b + d * 2.4 + Vector((0, 0, -0.4))),
                      tuple(b + d * 2.9 + Vector((0, 0, -1.25)))], [0.26, 0.23, 0.2, 0.08], color="steel_dark", segs=8,
                     smooth=2, name="finger")
            handp.append(f)
            for t in (0.35, 0.7):
                kn = sphere(0.27, loc=tuple(b + d * (2.9 * t) + Vector((0, 0, 0.2 if t < 0.5 else 0.0))),
                            color="rust", segs=7, rings=5, name="knuckle")
                handp.append(kn)
        th = tube([tuple(Wr + Vector((-side * 0.6, 0.2, 0.0))), tuple(Wr + Vector((-side * 1.6, -0.6, 0.0))),
                   tuple(Wr + Vector((-side * 2.1, -1.4, -1.2)))], [0.26, 0.2, 0.08], color="steel_dark", segs=8,
                  smooth=2, name="thumb")
        handp.append(th)
        put(f"Arm{L}_Upper", upper)
        put(f"Arm{L}_Lower", lower)
        put(f"Hand{L}", handp)
        P.setdefault("_joints", {})[L] = (S, E, Wr)
        # outrigger leg (wrecker stabiliser) at the rear
        O0 = Vector((side * 2.6, 12.6, 3.8))
        O1 = Vector((side * 6.0, 13.2, 3.0))
        O2 = Vector((side * 6.6, 13.6, 0.45))
        og = [beam(tuple(O0), tuple(O1), 0.7, 0.7, "paint_yellow", bevel=0.05),
              beam(tuple(O1 + Vector((0, 0, 0.3))), tuple(O2 + Vector((0, 0, 0.3))), 0.55, 0.55, "steel_dark", bevel=0.04),
              cyl(1.0, 0.3, loc=tuple(O2 + Vector((0, 0, -0.25))), color="steel_dark", segs=14),
              box1((0.75, 0.75, 0.4), loc=tuple(O1), color="ma_tow_paint", bevel=0.05)]
        for k in range(4):                                                                              # hazard stripes
            og.append(box1((0.72, 0.36, 0.72), loc=tuple(O0.lerp(O1, 0.15 + k * 0.22)), rot=(0, 0, 0),
                          color="steel_dark" if k % 2 else "paint_yellow", bevel=0.03))
        put(f"Outrigger{L}", og)
        P.setdefault("_out", {})[L] = (O0, O1, O2)
    for k, v in rear.items():
        put("Wheel" + k, v)
    # ---------------- tow boom (scorpion tail) carrying the hook like a lure ----------------
    B0 = Vector((0, 9.5, 5.0))
    B1 = Vector((0, 6.0, 15.0))
    B2 = Vector((0, -3.5, 19.0))
    boom1 = [beam(tuple(B0), tuple(B1), 1.3, 1.5, "ma_tow_paint", bevel=0.1),
             beam(tuple(B0 + Vector((0, 0.3, -0.2))), tuple(B1 + Vector((0, 0.5, 0.3))), 0.5, 2.0, "steel_dark", bevel=0.05)]
    boom1 += piston((0, 12.0, 4.2), tuple(B0.lerp(B1, 0.6) + Vector((0, 0.9, 0))), 0.38)
    drum = cyl(0.9, 1.8, loc=tuple(B0 + Vector((0, -0.6, 1.2))), rot=(0, 90, 0), color="steel_dark", segs=16)
    wraps = [torus(0.92, 0.07, loc=tuple(B0 + Vector((x, -0.6, 1.2))), rot=(0, 90, 0), color="steel_light", seg=14, seg2=4)
             for x in (-0.6, -0.3, 0.0, 0.3, 0.6)]
    boom1 += [drum] + wraps
    boom1 += wheel(tuple(B1), r=0.9, w=1.7, axis=(1, 0, 0), hub=True, segs=16)
    boom2 = [beam(tuple(B1), tuple(B2), 1.0, 1.2, "ma_tow_paint", bevel=0.08),
             beam(tuple(B1.lerp(B2, 0.1)), tuple(B2), 0.7, 0.85, "paint_yellow", bevel=0.06)]
    for k in range(5):
        boom2.append(box1((1.04, 0.5, 1.24), loc=tuple(B1.lerp(B2, 0.15 + k * 0.17)), rot=(0, 0, 0),
                         color="steel_dark" if k % 2 else "paint_yellow", bevel=0.03))
    sheave = cyl(0.7, 0.6, loc=tuple(B2 + Vector((0, -0.4, -0.3))), rot=(0, 90, 0), color="steel", segs=16)
    boom2.append(sheave)
    beacon = [cyl(0.4, 0.6, loc=tuple(B2 + Vector((0, 0.3, 0.9))), color="glow_amber", segs=12)]
    boom2.append(cyl(0.45, 0.2, loc=tuple(B2 + Vector((0, 0.3, 0.55))), color="steel_dark", segs=12))
    # cable along boom + down to hook block
    cab_pts = [tuple(B0 + Vector((0, -0.6, 2.1))), tuple(B1 + Vector((0, -0.9, 0.2))), tuple(B2 + Vector((0, -0.5, 0.45)))]
    cable1 = tube(cab_pts, 0.08, color="steel_light", segs=6, name="cable")
    boom2.append(cable1)
    H0 = B2 + Vector((0, -1.0, -0.4))
    H1 = Vector((0, -4.8, 9.4))
    cable2 = tube([tuple(H0), tuple(H0.lerp(H1, 0.5) + Vector((0.1, 0, 0))), tuple(H1)], 0.08, color="steel_light", segs=6,
                  name="cable")
    hook = [cable2]
    hook.append(box1((0.9, 0.55, 1.2), loc=tuple(H1 + Vector((0, 0, -0.5))), color="paint_yellow", bevel=0.08))  # block
    hook.append(cyl(0.38, 0.62, loc=tuple(H1 + Vector((0, 0, -0.4))), rot=(0, 90, 0), color="steel_dark", segs=12))
    hk = tube([tuple(H1 + Vector((0, 0, -1.1))), tuple(H1 + Vector((0, 0, -2.0))), tuple(H1 + Vector((0, 0.15, -3.0))),
               tuple(H1 + Vector((0, -0.6, -3.7))), tuple(H1 + Vector((0, -1.4, -3.4))), tuple(H1 + Vector((0, -1.6, -2.5))),
               tuple(H1 + Vector((0, -1.35, -2.0)))], [0.35, 0.38, 0.42, 0.42, 0.36, 0.26, 0.12], color="steel_dark",
              segs=10, smooth=3, flat=0.7, name="hook")
    hook.append(hk)
    hook.append(cone(0.18, 0.6, loc=tuple(H1 + Vector((0, -1.3, -1.75))), rot=(-20, 0, 0), color="chrome", segs=8))
    hook += chain_links(tuple(H1 + Vector((0.3, 0, -1.2))), tuple(H1 + Vector((1.2, 0.2, -4.5))), link=0.55, wire=0.09,
                        color="rust_dark", sag=0.0)
    put("Boom1", boom1)
    put("Boom2", boom2, beacon)
    for o in hook[1:]:
        move(o, loc=tuple(-H1))
        move(o, scale=(1.5, 1.5, 1.5))
        move(o, loc=tuple(H1))
    put("Hook", hook)
    # hanging chains from the boom
    hang = chain_links(tuple(B1.lerp(B2, 0.4) + Vector((0.5, 0, -0.6))), tuple(B1.lerp(B2, 0.4) + Vector((0.8, 0.0, -5.0))),
                       link=0.55, wire=0.09, color="rust", sag=0.0)
    put("Boom2", hang)

    parts = []
    for k, v in P.items():
        if not k.startswith("_"):
            parts += v
    J = P["_joints"]
    O = P["_out"]
    rig = [make_bone("Body", (0, 12.0, 4.0), (0, -5.5, 6.5), parts=P["Body"]),
           make_bone("Head", (0, -7.5, 5.5), (0, -12.5, 5.5), parent="Body", parts=P["Head"]),
           make_bone("Jaw", (0, -11.6, 4.0), (0, -13.0, 2.0), parent="Head", parts=P["Jaw"]),
           make_bone("Boom1", tuple(B0), tuple(B1), parent="Body", parts=P["Boom1"]),
           make_bone("Boom2", tuple(B1), tuple(B2), parent="Boom1", parts=P["Boom2"]),
           make_bone("Hook", tuple(H0), tuple(H1 + Vector((0, 0, -3.0))), parent="Boom2", parts=P["Hook"])]
    for L in ("L", "R"):
        S, E, Wr = J[L]
        O0, O1, O2 = O[L]
        rig += [make_bone(f"Arm{L}_Upper", tuple(S), tuple(E), parent="Body", parts=P[f"Arm{L}_Upper"]),
                make_bone(f"Arm{L}_Lower", tuple(E), tuple(Wr), parent=f"Arm{L}_Upper", parts=P[f"Arm{L}_Lower"]),
                make_bone(f"Hand{L}", tuple(Wr), tuple(Wr + Vector((0, -2.5, -1.0))), parent=f"Arm{L}_Lower",
                          parts=P[f"Hand{L}"]),
                make_bone(f"Outrigger{L}", tuple(O0), tuple(O2), parent="Body", parts=P[f"Outrigger{L}"])]
        for tag, y in (("1", 8.2), ("2", 11.6)):
            sx = 1 if L == "L" else -1
            rig.append(make_bone(f"Wheel{L}{tag}", (sx * 2.4, y, 1.75), (sx * 4.3, y, 1.75), parent="Body",
                                 parts=P["Wheel" + L + tag]))
    export(parts, "The_Tow_King", CAT, rig=rig,
           roblox="Boss. Rigged mechanical creature (bones, every part bound rigidly). Glow meshes: amber headlights/"
                  "light-bar/beacon, ember furnace heart + tail lights (Neon).",
           notes="Region boss. A wrecker tow truck rebuilt into a crawling scrap giant: cab head with bumper jaw, hydraulic "
                 "crawling arms with crowbar fingers, outrigger hind legs, dual rear wheels, tow boom carrying the "
                 "Tow-King's Hook over its head like a lure. ~30 studs long, ~20 tall.")


if __name__ == "__main__":
    K.run_batch([("Paper_Shade", paper_shade), ("Rust_Rat", rust_rat), ("Hollowed_Scavenger", hollowed_scavenger),
                 ("Glass_Crow", glass_crow), ("The_Tow_King", tow_king)])
