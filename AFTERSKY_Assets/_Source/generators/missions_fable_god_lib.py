"""Shared helpers for the Fable / God Tier mission generators (missions_fable_god_*.py).

Parametric builders for the many mission figures (humanoids, quadrupeds, birds, serpents), plus trees,
chains, robes, cloaks, flames and candles.  Everything follows CONVENTIONS.md: 1 unit = 1 stud, Z up,
characters face -Y with feet on z=0 (their LEFT side is +X).
"""
import sys, os, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
from mathutils import Vector
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, skin_body, make_bone, smooth, add_noise, subdivide, bend, taper, move,
                               dup, mirror, safe_name)

FAB = "Missions/Fable/"
GOD = "Missions/God_Tier/"


def fcat(constellation):
    return FAB + safe_name(constellation)


def gcat(constellation):
    return GOD + safe_name(constellation)


# ------------------------------------------------------------------ materials (prefix msn_)
M = K.define_material
M("msn_paper_forgot", "paper", "a39d8f", ink=0.38)       # Forgotten: paper-thin, ink smudged
M("msn_paper_old", "paper", "d8ceb4", ink=0.12)
M("msn_paper_page", "paper", "e2d9c2", ink=0.45)          # W.'s journal page (illegible ink)
M("msn_paper_burnt", "paper", "6a5a44", ink=0.5)
M("msn_echo", "skin", "8d939b")                            # Fable echo (pale ash-blue grey)
M("msn_echo_cloth", "fabric", "6c727a")
M("msn_echo_dark", "fabric", "43474e")
M("msn_godash", "stone", "8f8a83")                         # God Tier echo: ash-stone lit from within
M("msn_godash_dark", "stone", "5c5853")
M("msn_whitegold", "metal", "e6d6a6", rough=0.22, tarnish=0.1)
M("msn_gold_old", "metal", "a88a42", rough=0.4, tarnish=0.45)
M("msn_wax", "wax", "e2cf9c")
M("msn_wax_white", "wax", "e8e2d0")
M("msn_straw", "fabric", "b49a5e", weave=0.25, coarse=1.0)
M("msn_brick", "stone", "7c4c3c")
M("msn_pumpkin", "plant", "a86a2e")
M("msn_peach", "skin", "c99a7e")
M("msn_jade", "stone", "62806e")
M("msn_candy_pink", "plastic", "b9969a")
M("msn_candy_mint", "plastic", "93b3a3")
M("msn_icing", "plastic", "ddd6c8", rough=0.6)
M("msn_gingerbread", "wood", "8a5a34")
M("msn_hay", "plant", "a89058")
M("msn_ghost", "skin", "a7b4c0")                           # ghostly (Rip Van Winkle crew, Taken)
M("msn_ogre", "skin", "6f6a5e")
M("msn_frog", "skin", "5d6a4a")
M("msn_snake", "chitin", "4f5244")
M("msn_snake_pale", "chitin", "8a8670")
M("msn_croc", "chitin", "4e5040")
M("msn_lionfur", "fur", "8a6e46")
M("msn_jaguar", "fur", "2a2724")
M("msn_feather_fire", "feather", "9a5a34")
M("msn_feather_gold", "feather", "a88a4a")
M("msn_ice_clear", "ice", "c6e2ee")
M("msn_teal_paint", "painted", "4f6f6c", rust=0.45)
M("msn_cream_paint", "painted", "c8bfa8", rust=0.4)
M("msn_bronze_old", "patina", "6f8a76")
M("msn_red_hood", "fabric", "7a2e2a")
M("msn_quilt", "fabric", "8a7a6a")
M("msn_porcelain", "enamel", "d9d4c8")
# (shared with both entry files)
M("msn_frost_skin", "skin", "b9c3cb")
M("msn_snow_gown", "fabric", "cfd7dc")
M("msn_motley_r", "fabric", "7a3a30")
M("msn_motley_y", "fabric", "8a7c44")
M("msn_ghost_cloth", "fabric", "7d8893")
M("msn_wool_ghost", "fur", "c3ccd6")
M("msn_coin_dark", "metal", "6b5a32", rough=0.5, tarnish=0.5)
M("msn_egg_stone", "stone", "a29d94")
M("msn_rose", "plant", "7a2830")
M("msn_vine", "plant", "56683f")
M("msn_gum", "plastic", "6e4a2a", rough=0.15)
M("msn_sign_green", "painted", "3d5a45", rust=0.5)
M("msn_gown_rose", "fabric", "8f7274")
M("msn_pheasant", "feather", "6a4a34")
M("msn_pheasant_head", "feather", "3e5048")


# ------------------------------------------------------------------ small geometry helpers
def V(*a):
    return Vector(a if len(a) == 3 else a[0])


def cloth(width=2.0, height=3.0, nx=12, ny=16, shape=None, thickness=0.06, loc=(0, 0, 0), rot=(0, 0, 0),
          color="cloth_grey", name="cloth"):
    """Workaround for core.sheet(): its bmesh solidify leaves the copy coplanar (z-fighting). Build the sheet
    single-sided, then thicken it with a real Solidify modifier."""
    ob = sheet(width, height, nx=nx, ny=ny, shape=shape, thickness=0.0, loc=loc, rot=rot, color=color, name=name)
    if thickness > 0:
        m = ob.modifiers.new("Solid", 'SOLIDIFY')
        m.thickness = thickness
        m.offset = 0.0
        m.use_even_offset = True
        K.apply_modifiers(ob)
    ob["ak_hard"] = False
    return ob


def orient(ob, d, loc=(0, 0, 0), axis='Z'):
    """Rotate an object built along local `axis` so that axis points along d, then move it to loc."""
    q = Vector(d).normalized().to_track_quat(axis, 'Y' if axis != 'Y' else 'Z')
    move(ob, rot=tuple(math.degrees(a) for a in q.to_euler()))
    move(ob, loc=tuple(loc))
    return ob


def rod(a, b, r=0.05, color="steel", segs=8):
    """Cylinder from point a to point b."""
    a, b = Vector(a), Vector(b)
    L = (b - a).length
    c = cyl(r, L, color=color, segs=segs)
    return orient(c, b - a, (a + b) / 2)


def shift_fig(F, off, prefix=None):
    """Translate every part and joint of a Fig; optionally prefix its bone names."""
    off = Vector(off)
    for o in F.parts:
        move(o, loc=tuple(off))
    for k, v in list(F.j.items()):
        if isinstance(v, Vector):
            F.j[k] = v + off
    nb = []
    ren = {}
    for (n, h, t, p) in F.bones:
        nn = (prefix + n) if prefix else n
        ren[n] = nn
        nb.append((nn, tuple(Vector(h) + off), tuple(Vector(t) + off), p))
    F.bones = [(n, h, t, (ren.get(p, p) if p else None)) for (n, h, t, p) in nb]
    if prefix:
        F.rigid = {ren.get(k, k): v for k, v in F.rigid.items()}
    return F


def merge_figs(A, B):
    A.parts += B.parts
    A.bones += B.bones
    for k, v in B.rigid.items():
        A.rigid.setdefault(k, []).extend(v)
    return A


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def dirvec(spread, fwd, side=1):
    """Unit direction hanging down, swung outward (toward side*X) by spread deg and forward (-Y) by fwd deg."""
    s, f = math.radians(spread), math.radians(fwd)
    v = Vector((side * math.sin(s) * math.cos(f), -math.sin(f), -math.cos(s) * math.cos(f)))
    return v.normalized()


def ripple(ob, n=9, amp=0.06, z0=None, z1=None, phase=0.0, cx=0.0, cy=0.0):
    """Radial vertical folds (robes, skirts, lampshades). Strength grows from z1 (top, 0) to z0 (bottom, 1)."""
    zs = [v.co.z for v in ob.data.vertices]
    lo = min(zs) if z0 is None else z0
    hi = max(zs) if z1 is None else z1
    for v in ob.data.vertices:
        dx, dy = v.co.x - cx, v.co.y - cy
        r = math.hypot(dx, dy)
        if r < 1e-5:
            continue
        t = max(0.0, min(1.0, (hi - v.co.z) / max(hi - lo, 1e-5)))
        a = math.atan2(dy, dx)
        k = 1.0 + amp * t * (math.sin(a * n + phase) + 0.35 * math.sin(a * n * 2.3 + 1.7 + phase))
        v.co.x, v.co.y = cx + dx * k, cy + dy * k
    ob.data.update()
    return ob


def scale_xy(ob, sx=1.0, sy=1.0, cx=0.0, cy=0.0):
    for v in ob.data.vertices:
        v.co.x = cx + (v.co.x - cx) * sx
        v.co.y = cy + (v.co.y - cy) * sy
    ob.data.update()
    return ob


def chain(points, link=0.25, wire=0.05, color="iron", sag=0.0, max_links=60):
    """Chain of alternating torus links along a polyline (sag adds catenary droop)."""
    P = [Vector(p) for p in points]
    path = []
    for i in range(len(P) - 1):
        path.append(P[i])
    path.append(P[-1])
    # resample by link pitch
    L = sum((P[i + 1] - P[i]).length for i in range(len(P) - 1))
    n = max(2, min(max_links, int(L / (link * 0.8)) + 1))
    out = []
    for k in range(n):
        t = k / (n - 1) * L
        acc = 0.0
        for i in range(len(P) - 1):
            seg = (P[i + 1] - P[i]).length
            if acc + seg >= t or i == len(P) - 2:
                u = (t - acc) / max(seg, 1e-6)
                p = P[i].lerp(P[i + 1], min(u, 1.0))
                d = (P[i + 1] - P[i]).normalized()
                break
            acc += seg
        p = p + Vector((0, 0, -sag * 4 * (k / (n - 1)) * (1 - k / (n - 1))))
        out.append((p, d))
    links = []
    for k, (p, d) in enumerate(out):
        q = d.to_track_quat('Y', 'Z')
        e = q.to_euler()
        ob = torus(link * 0.5, wire, color=color, seg=10, seg2=6, scale=(0.75, 1.0, 1.0))
        # torus lies in XY; long axis along Y; rotate 90 about Y for every other link
        if k % 2:
            move(ob, rot=(0, 90, 0))
        move(ob, rot=tuple(math.degrees(a) for a in e))
        move(ob, loc=tuple(p))
        links.append(ob)
    return links


def flame(loc, h=0.4, r=0.1, color="glow_fire", lean=(0, 0)):
    ob = lathe([(0.0, 0.0), (r * 0.8, h * 0.12), (r, h * 0.3), (r * 0.7, h * 0.6), (r * 0.25, h * 0.88), (0.0, h)],
               color=color, segs=10)
    if lean != (0, 0):
        for v in ob.data.vertices:
            t = v.co.z / h
            v.co.x += lean[0] * t * t
            v.co.y += lean[1] * t * t
    return move(ob, loc=loc)


def candle(loc, h=0.6, r=0.08, color="msn_wax", lit=True, flame_col="glow_fire", drip=True):
    x, y, z = loc
    p = [cyl(r, h, loc=(x, y, z + h / 2), color=color, segs=10)]
    if drip:
        p.append(torus(r * 0.95, r * 0.25, loc=(x, y, z + h * 0.92), color=color, seg=10, seg2=5))
    p.append(cyl(0.008 + r * 0.08, 0.08, loc=(x, y, z + h + 0.03), color="soot", segs=5))
    if lit:
        p.append(flame((x, y, z + h + 0.03), h=r * 3.2, r=r * 0.6, color=flame_col))
    return p


def leaf_clump(loc, r=1.0, color="leaf", seed=0, squash=0.75):
    ob = rock(r, loc=loc, color=color, seed=seed, subdiv=2, jitter=0.35, scale=(1, 1, squash))
    ob["ak_hard"] = False
    return ob


def plank_row(n, w, length, t, loc, axis="X", gap=0.04, color="wood", seed=0, rot=(0, 0, 0), jit=0.03):
    """n planks side by side. axis = direction of the plank length."""
    rnd = random.Random(seed)
    out = []
    total = n * w + (n - 1) * gap
    for i in range(n):
        off = -total / 2 + w / 2 + i * (w + gap)
        ll = length * rnd.uniform(0.94, 1.0)
        if axis == "X":
            b = box((ll, w, t), loc=(0, off, 0), rot=(rnd.uniform(-1, 1), 0, rnd.uniform(-1.2, 1.2)), color=color)
        else:
            b = box((w, ll, t), loc=(off, 0, 0), rot=(0, rnd.uniform(-1, 1), rnd.uniform(-1.2, 1.2)), color=color)
        b.location = (0, 0, 0)
        move(b, rot=rot)
        move(b, loc=loc)
        out.append(b)
    return out


def bolt_ring(center, R, n, r=0.05, h=0.06, axis_rot=(0, 0, 0), color="steel_dark"):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        b = cyl(r, h, loc=(math.cos(a) * R, math.sin(a) * R, 0), color=color, segs=6)
        move(b, rot=axis_rot)
        move(b, loc=center)
        out.append(b)
    return out


def cloth_strips(anchor_pts, length=0.8, width=0.12, color="msn_paper_forgot", seed=0, dir=(0, 0.2, -1)):
    """Torn paper / rag strips hanging from points (Forgotten look)."""
    rnd = random.Random(seed)
    out = []
    for i, p in enumerate(anchor_pts):
        L = length * rnd.uniform(0.6, 1.2)
        d = Vector(dir).normalized()
        pts = [Vector(p), Vector(p) + d * L * 0.5 + Vector((rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), 0)),
               Vector(p) + d * L + Vector((rnd.uniform(-.2, .2), rnd.uniform(-.2, .2), 0))]
        out.append(tube([tuple(q) for q in pts], [width, width * 0.8, 0.01], color=color, segs=4, flat=0.15, smooth=2))
    return out


# ------------------------------------------------------------------ figure container + rig
class Fig:
    def __init__(self):
        self.parts = []
        self.j = {}
        self.rigid = {}
        self.bones = []

    def add(self, obs, bone=None):
        if not isinstance(obs, (list, tuple)):
            obs = [obs]
        for o in obs:
            if o is None:
                continue
            self.parts.append(o)
            if bone:
                self.rigid.setdefault(bone, []).append(o)
        return obs[0] if len(obs) == 1 else obs

    def bone(self, name, head, tail, parent=None):
        self.bones.append((name, tuple(head), tuple(tail), parent))

    def rig(self):
        return [make_bone(n, h, t, parent=p, parts=self.rigid.get(n, [])) for (n, h, t, p) in self.bones]


# ------------------------------------------------------------------ humanoid
def humanoid(H=6.0, shoulders=1.0, hips=1.0, girth=1.0, belly=0.0, hunch=0.0, neck=1.0,
             skin="skin_pale", shirt="cloth_grey", pants="cloth_brown", shoes="leather_dark", hand_col=None,
             arm_l=(10, 0, 8), arm_r=(10, 0, 8), leg_l=(3, 0, 2), leg_r=(3, 0, 2),
             head="human", eyes="ink", hair=None, hair_col="fur_dark", beard=None, ears=True, nose=1.0,
             robe=None, robe_top=None, robe_hem=0.06, robe_flare=1.0, robe_folds=9,
             fists=(False, False), limb=1.0, torso_sub=2, lumpy=0.0, seed=0, fig=None, arm_len=1.0,
             leg_len=1.0, foot_len=1.0, head_scale=1.0, muscle=0.0):
    """Build a rigged-ready humanoid. Returns Fig with parts, joints (fig.j) and R15 bone specs.
    arm_* = (spread deg, forward deg, elbow bend deg); leg_* = (spread, forward, knee bend).
    head = "human" | None (headless) | callable(fig, neck_top, s) building a custom head (add to bone Head).
    robe = material name for a long skirt/robe from robe_top (default waist) to the ankles."""
    F = fig or Fig()
    s = H / 6.0
    hand_col = hand_col or skin
    sw, hw, g = shoulders, hips, girth
    # base torso joints
    J = {"pelvis": V(0, 0, 3.05), "waist": V(0, 0.02, 3.62), "chest": V(0, 0.0, 4.22),
         "uchest": V(0, 0.04, 4.68), "neck": V(0, 0.05, 4.98), "neck_top": V(0, 0.0, 5.16 + 0.12 * (neck - 1))}
    for k in J:
        J[k] = J[k] * s
    # legs
    for side, nm, pose in ((1, "L", leg_l), (-1, "R", leg_r)):
        sp, fw, kb = pose
        hip = V(side * 0.36 * hw, 0.0, 3.0) * s
        d1 = dirvec(sp, fw, side)
        knee = hip + d1 * 1.42 * s * leg_len
        d2 = dirvec(sp * 0.6, fw - kb, side)
        ankle = knee + d2 * 1.34 * s * leg_len
        J["hip" + nm], J["knee" + nm], J["ankle" + nm] = hip, knee, ankle
    # arms (relative to unhunched shoulders)
    for side, nm, pose in ((1, "L", arm_l), (-1, "R", arm_r)):
        sp, fw, eb = pose
        sh = V(side * 0.8 * sw, 0.06, 4.78) * s
        d1 = dirvec(sp, fw, side)
        el = sh + d1 * 1.0 * s * arm_len
        d2 = dirvec(sp * 0.85, fw + eb, side)
        wr = el + d2 * 0.92 * s * arm_len
        he = wr + d2 * 0.5 * s
        J["sh" + nm], J["el" + nm], J["wr" + nm], J["he" + nm] = sh, el, wr, he
    # hunch: rotate upper body (incl. arms) about the waist
    if hunch:
        piv = J["waist"]
        a = math.radians(hunch)
        for k in ["chest", "uchest", "neck", "neck_top", "shL", "elL", "wrL", "heL", "shR", "elR", "wrR", "heR"]:
            y, z = J[k].y - piv.y, J[k].z - piv.z
            J[k] = V(J[k].x, piv.y + y * math.cos(a) - z * math.sin(a), piv.z + y * math.sin(a) + z * math.cos(a))
    # feet: toe from ankle
    for nm, side in (("L", 1), ("R", -1)):
        a = J["ankle" + nm]
        J["toe" + nm] = a + V(side * 0.03, -0.5 * s * foot_len, -0.2 * s)
    # drop so the lowest ankle sits at 0.3*s
    dz = 0.3 * s - min(J["ankleL"].z, J["ankleR"].z)
    for k in J:
        J[k] = J[k] + V(0, 0, dz)
    F.j = J
    j = J

    # ---- torso
    tn = [j["pelvis"], j["waist"], j["chest"], j["uchest"], j["neck"], j["neck_top"]]
    tr = [(0.62 * hw * g, 0.42 * g), (0.52 * g + 0.25 * belly, 0.36 * g + 0.35 * belly),
          (0.62 * sw * g + 0.1 * belly, 0.42 * g + 0.15 * belly), (0.66 * sw * g, 0.38 * g),
          (0.2 * g, 0.2 * g), (0.17 * g, 0.17 * g)]
    tr = [(a * s, b * s) for a, b in tr]
    torso = skin_body([tuple(p) for p in tn], [(i, i + 1) for i in range(len(tn) - 1)], tr, color=shirt,
                      subdiv=torso_sub, lumpy=lumpy, seed=seed, name="torso")
    F.add(torso)
    # neck skin overlay (so the shirt reads as a collar)
    if skin != shirt and head is not None:
        F.add(tube([tuple(j["neck"] - V(0, 0, 0.05 * s)), tuple(j["neck_top"] + V(0, 0, 0.05 * s))],
                   0.19 * s * g, color=skin, segs=10))
    # ---- limbs
    for nm, side in (("L", 1), ("R", -1)):
        arm = skin_body([tuple(j["sh" + nm]), tuple(j["el" + nm]), tuple(j["wr" + nm])], [(0, 1), (1, 2)],
                        [0.25 * s * limb * g, 0.19 * s * limb, 0.14 * s * limb], color=shirt, subdiv=2,
                        name="arm" + nm)
        F.add(arm)
        F.add(_hand(j["wr" + nm], j["he" + nm], side, s * limb, hand_col, fists[0 if nm == "L" else 1]), "")
        leg = skin_body([tuple(j["hip" + nm]), tuple(j["knee" + nm]), tuple(j["ankle" + nm])], [(0, 1), (1, 2)],
                        [0.3 * s * hw * g, 0.2 * s * limb, 0.15 * s * limb], color=pants, subdiv=2, name="leg" + nm)
        F.add(leg)
        a, t = j["ankle" + nm], j["toe" + nm]
        mid = a.lerp(t, 0.45) + V(0, 0, -0.12 * s)
        foot = skin_body([tuple(a + V(0, 0.06 * s, 0.05 * s)), tuple(mid), tuple(t)], [(0, 1), (1, 2)],
                         [(0.17 * s, 0.17 * s), (0.18 * s, 0.13 * s), (0.13 * s, 0.09 * s)], color=shoes, subdiv=2,
                         name="foot" + nm)
        F.add(foot)
    # ---- muscle masses (brutes): deltoids, pecs, trapezius
    if muscle > 0:
        mcol = shirt
        for nm, side in (("L", 1), ("R", -1)):
            F.add(sphere(0.32 * s * muscle * g, loc=tuple(j["sh" + nm] + V(side * 0.05 * s, 0.0, 0.02 * s)), color=mcol, segs=12, rings=8,
                         scale=(1.0, 0.95, 1.05)))
            F.add(sphere(0.34 * s * muscle * g, loc=tuple(j["uchest"].lerp(j["chest"], 0.5) + V(side * 0.3 * s, -0.22 * s * g, 0)), color=mcol,
                         segs=12, rings=8, scale=(1.05, 0.55, 0.8)))
            F.add(tube([tuple(j["neck"] + V(side * 0.12 * s, 0.05 * s, 0)), tuple(j["sh" + nm] + V(-side * 0.1 * s, 0.08 * s, 0.1 * s))],
                       [0.2 * s * muscle, 0.18 * s * muscle], color=mcol, segs=10))
            F.add(sphere(0.22 * s * muscle * limb, loc=tuple(j["sh" + nm].lerp(j["el" + nm], 0.55) + V(0, -0.08 * s, 0)), color=mcol, segs=10,
                         rings=6, scale=(1.0, 1.0, 1.5)))
    # ---- robe
    if robe:
        top = (robe_top if robe_top is not None else j["waist"].z - 0.1 * s)
        zt, zb = top, robe_hem * s
        rw = 0.62 * s * hw * g
        prof = [(0.0, zb + 0.35 * s), (rw * 1.35 * robe_flare - 0.05 * s, zb + 0.35 * s),
                (rw * 1.55 * robe_flare - 0.06 * s, zb + 0.02 * s), (rw * 1.55 * robe_flare, zb),
                (rw * 1.45 * robe_flare, zb + (zt - zb) * 0.25), (rw * 1.22 * robe_flare, zb + (zt - zb) * 0.55),
                (rw * 1.05, zb + (zt - zb) * 0.85), (rw * 0.95, zt), (rw * 0.75, zt + 0.08 * s), (0.0, zt + 0.1 * s)]
        cy = (j["hipL"].y + j["hipR"].y) / 2
        rb = lathe(prof, loc=(0, cy, 0), color=robe, segs=28, scale=(1, 0.82, 1))
        ripple(rb, n=robe_folds, amp=0.07, z0=zb, z1=zt, cx=0, cy=cy, phase=seed)
        rb["ak_hard"] = False
        F.add(rb)
        F.j["robe_top"] = zt
    # ---- head
    if head == "human":
        _human_head(F, j["neck_top"], s * head_scale, skin, eyes, hair, hair_col, beard, ears, nose, seed)
    elif callable(head):
        head(F, j["neck_top"], s)
    # ---- bones
    F.bone("LowerTorso", j["pelvis"], j["waist"])
    F.bone("UpperTorso", j["waist"], j["neck"], "LowerTorso")
    F.bone("Head", j["neck"], j["neck_top"] + V(0, 0, 0.8 * s), "UpperTorso")
    for nm, full in (("L", "Left"), ("R", "Right")):
        F.bone(full + "UpperArm", j["sh" + nm], j["el" + nm], "UpperTorso")
        F.bone(full + "LowerArm", j["el" + nm], j["wr" + nm], full + "UpperArm")
        F.bone(full + "Hand", j["wr" + nm], j["he" + nm], full + "LowerArm")
        F.bone(full + "UpperLeg", j["hip" + nm], j["knee" + nm], "LowerTorso")
        F.bone(full + "LowerLeg", j["knee" + nm], j["ankle" + nm], full + "UpperLeg")
        F.bone(full + "Foot", j["ankle" + nm], j["toe" + nm], full + "LowerLeg")
    return F


def _hand(wr, he, side, s, col, fist):
    d = (he - wr).normalized()
    side_v = Vector((1, 0, 0)) if abs(d.x) < 0.9 else Vector((0, 1, 0))
    across = d.cross(side_v).normalized()
    if across.length < 0.1:
        across = Vector((0, 1, 0))
    lat = d.cross(across).normalized()
    palm_c = wr + d * 0.16 * s
    out = []
    palm = sphere(0.13 * s, loc=(0, 0, 0), color=col, segs=10, rings=7, scale=(1.0, 0.65, 1.25))
    # orient palm: z along d
    q = d.to_track_quat('Z', 'Y')
    move(palm, rot=tuple(math.degrees(a) for a in q.to_euler()))
    move(palm, loc=tuple(palm_c))
    out.append(palm)
    if fist:
        f = sphere(0.12 * s, loc=tuple(palm_c + d * 0.14 * s + across * 0.03 * s), color=col, segs=10, rings=6)
        out.append(f)
        out.append(tube([tuple(palm_c + lat * side * 0.1 * s), tuple(palm_c + lat * side * 0.14 * s + d * 0.12 * s
                                                                       - across * 0.06 * s)],
                        [0.045 * s, 0.035 * s], color=col, segs=6))
        return out
    for k in range(4):
        o = (k - 1.5) * 0.06 * s
        base = palm_c + d * 0.12 * s + lat * o
        L = (0.2 - abs(k - 1.5) * 0.025) * s
        pts = [base, base + d * L * 0.55 - across * 0.02 * s, base + d * L - across * 0.06 * s]
        out.append(tube([tuple(p) for p in pts], [0.032 * s, 0.028 * s, 0.02 * s], color=col, segs=6))
    tb = palm_c + lat * side * 0.1 * s - across * 0.02 * s
    out.append(tube([tuple(tb), tuple(tb + lat * side * 0.06 * s + d * 0.08 * s - across * 0.06 * s),
                     tuple(tb + lat * side * 0.07 * s + d * 0.16 * s - across * 0.08 * s)],
                    [0.04 * s, 0.033 * s, 0.024 * s], color=col, segs=6))
    return out


def _human_head(F, nt, s, skin, eyes, hair, hair_col, beard, ears, nose, seed):
    c = nt + V(0, -0.02 * s, 0.42 * s)
    hd = skin_body([tuple(nt + V(0, 0, 0.02 * s)), tuple(c + V(0, -0.1 * s, -0.18 * s)), tuple(c + V(0, 0.02 * s, 0.06 * s)),
                    tuple(c + V(0, 0.04 * s, 0.26 * s))], [(0, 1), (1, 2), (2, 3)],
                   [(0.17 * s, 0.17 * s), (0.25 * s, 0.27 * s), (0.31 * s, 0.34 * s), (0.2 * s, 0.22 * s)],
                   color=skin, subdiv=2, name="head", seed=seed)
    F.add(hd, "Head")
    # brow + nose + cheeks
    F.add(sphere(0.2 * s, loc=tuple(c + V(0, -0.2 * s, 0.1 * s)), color=skin, segs=12, rings=6, scale=(1.2, 0.5, 0.35)), "Head")
    if nose:
        F.add(tube([tuple(c + V(0, -0.29 * s, 0.07 * s)), tuple(c + V(0, -0.37 * s * nose, -0.06 * s)),
                    tuple(c + V(0, -0.33 * s, -0.12 * s))], [0.035 * s, 0.05 * s * nose, 0.04 * s], color=skin, segs=8), "Head")
    if eyes:
        for x in (-1, 1):
            F.add(sphere(0.045 * s, loc=tuple(c + V(x * 0.12 * s, -0.255 * s, 0.03 * s)), color=eyes, segs=8, rings=6), "Head")
    if ears:
        for x in (-1, 1):
            F.add(sphere(0.08 * s, loc=tuple(c + V(x * 0.3 * s, 0.03 * s, -0.02 * s)), color=skin, segs=8, rings=6,
                         scale=(0.45, 0.8, 1.15)), "Head")
    if hair == "cap":
        F.add(sphere(0.335 * s, loc=tuple(c + V(0, 0.05 * s, 0.1 * s)), color=hair_col, segs=16, rings=10,
                     scale=(1.0, 1.06, 0.82)), "Head")
    elif hair == "long":
        F.add(sphere(0.34 * s, loc=tuple(c + V(0, 0.05 * s, 0.1 * s)), color=hair_col, segs=16, rings=10,
                     scale=(1.03, 1.08, 0.85)), "Head")
        F.add(cloth(0.62 * s, 1.3 * s, nx=8, ny=10, color=hair_col, thickness=0.06 * s,
                    shape=lambda u, v: (0, 0.12 * math.sin(u * math.pi) * s + 0.1 * v * s, 0),
                    loc=tuple(c + V(0, 0.22 * s, 0.25 * s))), "Head")
    elif hair == "bun":
        F.add(sphere(0.33 * s, loc=tuple(c + V(0, 0.05 * s, 0.1 * s)), color=hair_col, segs=16, rings=10,
                     scale=(1.0, 1.05, 0.8)), "Head")
        F.add(sphere(0.16 * s, loc=tuple(c + V(0, 0.28 * s, 0.25 * s)), color=hair_col, segs=10, rings=8), "Head")
    elif hair == "wild":
        rnd = random.Random(seed)
        F.add(sphere(0.34 * s, loc=tuple(c + V(0, 0.05 * s, 0.1 * s)), color=hair_col, segs=14, rings=8,
                     scale=(1.05, 1.08, 0.85)), "Head")
        for i in range(14):
            a = rnd.uniform(0, 2 * math.pi)
            st = c + V(math.cos(a) * 0.25 * s, 0.1 * s + abs(math.sin(a)) * 0.15 * s, 0.15 * s)
            en = st + V(math.cos(a) * 0.4 * s, 0.25 * s + rnd.uniform(0, 0.3) * s, -rnd.uniform(0.4, 1.1) * s)
            F.add(tube([tuple(st), tuple(st.lerp(en, 0.5) + V(0, 0.05 * s, 0)), tuple(en)], [0.07 * s, 0.05 * s, 0.01 * s],
                       color=hair_col, segs=5, smooth=2), "Head")
    if beard:
        F.add(skin_body([tuple(c + V(0, -0.18 * s, -0.2 * s)), tuple(c + V(0, -0.24 * s, -0.45 * s * beard)),
                         tuple(c + V(0, -0.22 * s, -0.75 * s * beard))], [(0, 1), (1, 2)],
                        [(0.24 * s, 0.14 * s), (0.2 * s, 0.12 * s), (0.04 * s, 0.04 * s)], color=hair_col, subdiv=2,
                        name="beard"), "Head")
    F.j["head_c"] = c
    return c


def faceless_head(F, nt, s, col="msn_paper_forgot", smear="ink", glow=None):
    """Forgotten head: smooth blank paper face with an ink smudge where the features should be."""
    c = nt + V(0, -0.02 * s, 0.42 * s)
    hd = skin_body([tuple(nt), tuple(c + V(0, -0.06 * s, -0.12 * s)), tuple(c + V(0, 0.02 * s, 0.1 * s)),
                    tuple(c + V(0, 0.03 * s, 0.28 * s))], [(0, 1), (1, 2), (2, 3)],
                   [(0.16 * s, 0.16 * s), (0.25 * s, 0.27 * s), (0.3 * s, 0.32 * s), (0.18 * s, 0.2 * s)],
                   color=col, subdiv=2, name="fhead")
    F.add(hd, "Head")
    F.add(sphere(0.2 * s, loc=tuple(c + V(0.02 * s, -0.25 * s, 0.02 * s)), color=smear, segs=12, rings=8,
                 scale=(1.0, 0.25, 0.8), rot=(0, 18, 0)), "Head")
    if glow:
        for x in (-1, 1):
            F.add(sphere(0.04 * s, loc=tuple(c + V(x * 0.1 * s, -0.3 * s, 0.05 * s)), color=glow, segs=8, rings=6), "Head")
    F.j["head_c"] = c
    return c


def hood(F, s, col, depth=1.0, peak=0.0):
    c = F.j["head_c"]
    h = sphere(0.42 * s, loc=tuple(c + V(0, 0.06 * s, 0.06 * s)), color=col, segs=18, rings=12,
               scale=(1.0, 1.05 * depth, 1.05))
    # open the face: push front verts back
    for v in h.data.vertices:
        if v.co.y < c.y - 0.12 * s and v.co.z < c.z + 0.28 * s and abs(v.co.x - c.x) < 0.28 * s:
            v.co.y = c.y - 0.12 * s + (v.co.y - (c.y - 0.12 * s)) * 0.15
        if peak and v.co.z > c.z + 0.3 * s:
            v.co.z += peak * s * (v.co.z - c.z - 0.3 * s) * 2
            v.co.y += peak * s * 0.6
    h.data.update()
    F.add(h, "Head")
    return h


def cloak(F, s, col, length=None, width=1.8, flare=0.5, wrap=0.55, seed=0, top=None, collar=False):
    j = F.j
    top_z = top if top is not None else j["uchest"].z + 0.18 * s
    L = length if length is not None else top_z - 0.15 * s
    y0 = j["uchest"].y + 0.42 * s
    rnd = random.Random(seed)
    ph = rnd.uniform(0, 6)

    def shp(u, v):
        x = (u - 0.5) * 2
        dy = -wrap * s * (x * x) * (1 - 0.6 * v) + flare * s * v * v + 0.05 * s * math.sin(u * 17 + ph) * v
        dx = x * flare * 0.35 * s * v
        dz = 0.06 * s * math.sin(u * 9 + ph) * v
        return (dx, dy, dz)
    c = cloth(width * s, L, nx=14, ny=16, shape=shp, thickness=0.06 * s, color=col, loc=(0, y0, top_z))
    F.add(c)
    if collar:
        F.add(torus(0.55 * s, 0.11 * s, loc=tuple(j["neck"] + V(0, 0.1 * s, -0.05 * s)), color=col, seg=18, seg2=8,
                    scale=(1.15, 0.85, 1.0)), "UpperTorso")
    return c


def belt(F, s, col="leather_dark", buckle="brass", z=None, rx=None, ry=None):
    j = F.j
    zz = z if z is not None else j["waist"].z - 0.18 * s
    t = torus(1.0, 0.07 * s, loc=(0, j["waist"].y, zz), color=col, seg=24, seg2=6,
              scale=(rx or 0.6 * s, ry or 0.42 * s, 1.0))
    F.add(t, "LowerTorso")
    if buckle:
        F.add(box((0.22 * s, 0.06 * s, 0.18 * s), loc=(0, j["waist"].y - (ry or 0.42 * s) - 0.03 * s, zz), color=buckle,
                  bevel=0.015 * s), "LowerTorso")


def grip_point(F, side="R"):
    """Centre of a closed hand, to place held props."""
    j = F.j
    return j["wr" + side].lerp(j["he" + side], 0.4)


def export_fig(F, name, cat, roblox, notes="", view=None, tex=None):
    return K.export_asset(F.parts, name, cat, origin="bottom", rig=F.rig(), roblox=roblox, notes=notes, view=view,
                          tex=tex)


# ------------------------------------------------------------------ quadruped
def quadruped(L=4.0, H=3.0, W=1.0, fur="fur_grey", leg_col=None, paw_col=None, neck_up=1.0, head="wolf",
              head_col=None, eyes="ink", tail=1.0, tail_col=None, leg_t=1.0, chest=1.0, belly=1.0, hoof=False,
              lumpy=0.03, seed=0, fig=None, crouch=0.0, head_scale=1.0, back_arch=0.0, stride=0.0, tail_r=1.0):
    """Four-legged creature facing -Y. L ~ body length, H ~ shoulder height, W width factor.
    head: "wolf" | "horse" | "hare" | "sheep" | "bull" | "dog" | callable(F, neck_end, s)."""
    F = fig or Fig()
    leg_col = leg_col or fur
    paw_col = paw_col or leg_col
    head_col = head_col or fur
    tail_col = tail_col or fur
    s = H / 3.0
    hb = H * (0.95 - crouch * 0.25)
    J = {}
    J["hips"] = V(0, L * 0.36, hb * 0.98)
    J["mid"] = V(0, 0, hb * (0.98 + back_arch * 0.1))
    J["chest"] = V(0, -L * 0.33, hb * 1.0)
    J["neck0"] = V(0, -L * 0.45, hb * 1.06)
    J["neck1"] = V(0, -L * 0.56, hb * (1.06 + 0.22 * neck_up))
    for nm, side in (("L", 1), ("R", -1)):
        x = side * 0.3 * W * s
        f0 = V(x, -L * 0.33, hb * 0.82)
        J["FU" + nm] = f0
        J["FE" + nm] = V(x * 1.05, -L * 0.30 - stride * side * 0.3, hb * 0.46)
        J["FW" + nm] = V(x * 1.05, -L * 0.33 - stride * side * 0.5, hb * 0.16)
        J["FP" + nm] = V(x * 1.05, -L * 0.37 - stride * side * 0.55, 0.0)
        b0 = V(x, L * 0.36, hb * 0.8)
        J["BU" + nm] = b0
        J["BK" + nm] = V(x * 1.08, L * 0.27 + stride * side * 0.3, hb * 0.5)
        J["BH" + nm] = V(x * 1.05, L * 0.44 + stride * side * 0.4, hb * 0.24)
        J["BP" + nm] = V(x * 1.05, L * 0.40 + stride * side * 0.5, 0.0)
    F.j = J
    j = J
    rb = 0.48 * W * s * chest
    body = skin_body([tuple(j["mid"]), tuple(j["chest"]), tuple(j["neck0"]), tuple(j["neck1"]), tuple(j["hips"]),
                      tuple(j["hips"] + V(0, L * 0.1, -0.05 * s))],
                     [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5)],
                     [(rb * 0.95, rb * 1.05 * belly), (rb * 1.0, rb * 1.25), (rb * 0.85, rb * 0.95), (rb * 0.62, rb * 0.66),
                      (rb * 0.98, rb * 1.05), (rb * 0.55, rb * 0.55)],
                     color=fur, subdiv=2, lumpy=lumpy, seed=seed, name="qbody")
    F.add(body)
    lr = 0.15 * s * leg_t
    for nm in ("L", "R"):
        fl = skin_body([tuple(j["FU" + nm] + V(0, 0, 0.15 * s)), tuple(j["FE" + nm]), tuple(j["FW" + nm]),
                        tuple(j["FP" + nm] + V(0, -0.05 * s, 0.07 * s))], [(0, 1), (1, 2), (2, 3)],
                       [(lr * 2.0, lr * 2.6), (lr * 1.4, lr * 1.6), lr * 0.95, lr * 1.0], color=leg_col, subdiv=2, name="fl" + nm)
        bl = skin_body([tuple(j["BU" + nm] + V(0, 0, 0.15 * s)), tuple(j["BK" + nm]), tuple(j["BH" + nm]),
                        tuple(j["BP" + nm] + V(0, -0.05 * s, 0.07 * s))], [(0, 1), (1, 2), (2, 3)],
                       [(lr * 2.4, lr * 3.3), (lr * 1.6, lr * 1.9), lr * 0.9, lr * 1.0], color=leg_col, subdiv=2, name="bl" + nm)
        F.add([fl, bl])
        for key in ("FP", "BP"):
            p = j[key + nm]
            if hoof:
                F.add(lathe([(0.0, 0.0), (lr * 1.25, 0.0), (lr * 1.15, lr * 1.6), (lr * 0.95, lr * 1.9), (0.0, lr * 1.95)],
                            loc=(p.x, p.y - 0.04 * s, 0), color=paw_col, segs=12))
            else:
                F.add(sphere(lr * 1.25, loc=(p.x, p.y - 0.12 * s, lr * 0.6), color=paw_col, segs=10, rings=6,
                             scale=(1.0, 1.4, 0.6)))
                for t in (-1, 0, 1):
                    F.add(cone(0.03 * s, 0.12 * s, loc=(p.x + t * lr * 0.5, p.y - 0.12 * s - lr * 1.5, lr * 0.4),
                               rot=(-100, 0, 0), color="horn", segs=5))
    # tail
    if tail:
        t0 = j["hips"] + V(0, L * 0.14, 0.1 * s)
        pts = [t0, t0 + V(0, 0.35 * L * tail, -0.15 * s), t0 + V(0.1 * s, 0.6 * L * tail, -0.55 * s * tail),
               t0 + V(0.15 * s, 0.72 * L * tail, -1.0 * s * tail)]
        J["tail"] = pts
        F.add(tube([tuple(p) for p in pts], [0.2 * s * tail_r, 0.27 * s * tail_r, 0.2 * s * tail_r, 0.04 * s], color=tail_col,
                   segs=10, smooth=3))
    # head
    nt = j["neck1"]
    if head == "wolf" or head == "dog":
        _wolf_head(F, nt, s * head_scale, head_col, eyes, dog=(head == "dog"))
    elif head == "horse":
        _horse_head(F, nt, s * head_scale, head_col, eyes)
    elif head == "hare":
        _hare_head(F, nt, s * head_scale, head_col, eyes)
    elif callable(head):
        head(F, nt, s * head_scale)
    # bones
    F.bone("Spine", j["hips"], j["mid"])
    F.bone("Chest", j["mid"], j["chest"], "Spine")
    F.bone("Neck", j["neck0"], j["neck1"], "Chest")
    F.bone("Head", j["neck1"], F.j.get("snout", j["neck1"] + V(0, -0.8 * s, 0)), "Neck")
    if tail:
        F.bone("Tail1", J["tail"][0], J["tail"][1], "Spine")
        F.bone("Tail2", J["tail"][1], J["tail"][3], "Tail1")
    for nm, full in (("L", "L"), ("R", "R")):
        F.bone("LegF%s_Upper" % full, j["FU" + nm], j["FE" + nm], "Chest")
        F.bone("LegF%s_Lower" % full, j["FE" + nm], j["FW" + nm], "LegF%s_Upper" % full)
        F.bone("LegF%s_Foot" % full, j["FW" + nm], j["FP" + nm], "LegF%s_Lower" % full)
        F.bone("LegB%s_Upper" % full, j["BU" + nm], j["BK" + nm], "Spine")
        F.bone("LegB%s_Lower" % full, j["BK" + nm], j["BH" + nm], "LegB%s_Upper" % full)
        F.bone("LegB%s_Foot" % full, j["BH" + nm], j["BP" + nm], "LegB%s_Lower" % full)
    return F


def _wolf_head(F, nt, s, col, eyes, dog=False, jaw_open=0.0, bone="Head"):
    sn = 0.75 if dog else 1.0
    c = nt + V(0, -0.35 * s, 0.12 * s)
    tip = c + V(0, -0.95 * s * sn, -0.18 * s)
    hd = skin_body([tuple(nt), tuple(c), tuple(c.lerp(tip, 0.5) + V(0, 0, 0.02 * s)), tuple(tip)],
                   [(0, 1), (1, 2), (2, 3)], [(0.3 * s, 0.32 * s), (0.36 * s, 0.34 * s), (0.2 * s, 0.17 * s),
                                              (0.12 * s, 0.1 * s)], color=col, subdiv=2, name="whead")
    F.add(hd, bone)
    F.add(sphere(0.07 * s, loc=tuple(tip + V(0, -0.06 * s, 0.05 * s)), color="soot", segs=8, rings=6), bone)  # nose
    # lower jaw
    jaw0 = c + V(0, -0.1 * s, -0.2 * s)
    jaw1 = tip + V(0, 0.12 * s, -0.16 * s - jaw_open * s)
    F.add(tube([tuple(jaw0), tuple(jaw0.lerp(jaw1, 0.5) + V(0, 0, -0.03 * s)), tuple(jaw1)],
               [0.2 * s, 0.13 * s, 0.07 * s], color=col, segs=10, flat=0.6), bone)
    for x in (-1, 1):
        F.add(cone(0.04 * s, 0.16 * s, loc=tuple(tip + V(x * 0.08 * s, 0.1 * s, -0.12 * s)), rot=(180, 0, 0),
                   color="tooth", segs=6), bone)
        F.add(sphere(0.06 * s, loc=tuple(c + V(x * 0.19 * s, -0.27 * s, 0.13 * s)), color=eyes, segs=8, rings=6), bone)
        ear = cone(0.15 * s, 0.38 * s * (0.8 if dog else 1.0), loc=tuple(c + V(x * 0.2 * s, 0.08 * s, 0.4 * s)),
                   rot=(-15, x * 18, 0), color=col, segs=8)
        scale_xy(ear, 1.0, 0.5, cx=c.x + x * 0.2 * s, cy=c.y + 0.08 * s)
        F.add(ear, bone)
    F.j["snout"] = tip
    F.j["head_c"] = c


def _horse_head(F, nt, s, col, eyes, bone="Head"):
    c = nt + V(0, -0.25 * s, 0.25 * s)
    tip = c + V(0, -0.85 * s, -0.55 * s)
    hd = skin_body([tuple(nt), tuple(c), tuple(c.lerp(tip, 0.55)), tuple(tip)], [(0, 1), (1, 2), (2, 3)],
                   [(0.26 * s, 0.3 * s), (0.28 * s, 0.32 * s), (0.2 * s, 0.22 * s), (0.17 * s, 0.17 * s)],
                   color=col, subdiv=2, name="hhead")
    F.add(hd, bone)
    for x in (-1, 1):
        F.add(sphere(0.06 * s, loc=tuple(c + V(x * 0.22 * s, -0.12 * s, 0.02 * s)), color=eyes, segs=8, rings=6), bone)
        F.add(sphere(0.045 * s, loc=tuple(tip + V(x * 0.08 * s, -0.12 * s, 0.02 * s)), color="soot", segs=6, rings=4), bone)
        e = cone(0.08 * s, 0.3 * s, loc=tuple(c + V(x * 0.14 * s, 0.12 * s, 0.32 * s)), rot=(-10, x * 10, 0), color=col, segs=6)
        F.add(e, bone)
    F.j["snout"] = tip
    F.j["head_c"] = c


def _hare_head(F, nt, s, col, eyes, bone="Head"):
    c = nt + V(0, -0.25 * s, 0.1 * s)
    tip = c + V(0, -0.45 * s, -0.12 * s)
    hd = skin_body([tuple(nt), tuple(c), tuple(tip)], [(0, 1), (1, 2)],
                   [(0.26 * s, 0.28 * s), (0.32 * s, 0.32 * s), (0.17 * s, 0.17 * s)], color=col, subdiv=2, name="hhd")
    F.add(hd, bone)
    for x in (-1, 1):
        F.add(sphere(0.085 * s, loc=tuple(c + V(x * 0.24 * s, -0.12 * s, 0.1 * s)), color=eyes, segs=8, rings=6), bone)
        ear = tube([tuple(c + V(x * 0.1 * s, 0.1 * s, 0.25 * s)), tuple(c + V(x * 0.2 * s, 0.35 * s, 0.9 * s)),
                    tuple(c + V(x * 0.28 * s, 0.6 * s, 1.45 * s))], [0.1 * s, 0.14 * s, 0.03 * s], color=col, segs=8,
                   flat=0.35, smooth=3)
        F.add(ear, bone)
    F.add(sphere(0.05 * s, loc=tuple(tip + V(0, -0.12 * s, 0.03 * s)), color="skin_pale", segs=6, rings=4), bone)
    F.j["snout"] = tip
    F.j["head_c"] = c


# ------------------------------------------------------------------ bird
def bird(size=1.0, body_col="feather", wing_col=None, head_col=None, beak_col="horn", leg_col="horn", eyes="ink",
         spread=0.0, tail_len=1.0, tail_fan=0.4, neck=0.5, crest=0, glow_tips=None, perch=True, fig=None,
         feather_n=9, upright=0.5):
    """Bird facing -Y standing on z=0. size = body length in studs. spread 0 = folded, 1 = wings out."""
    F = fig or Fig()
    s = size
    wing_col = wing_col or body_col
    head_col = head_col or body_col
    leg_h = 0.45 * s if perch else 0.2 * s
    bc = V(0, 0.05 * s, leg_h + 0.32 * s)
    up = upright
    chest = bc + V(0, -0.35 * s, 0.12 * s + 0.2 * s * up)
    rear = bc + V(0, 0.4 * s, -0.05 * s - 0.15 * s * up)
    nk = chest + V(0, -0.12 * s, 0.25 * s + neck * 0.4 * s)
    hc = nk + V(0, -0.08 * s, 0.12 * s)
    J = {"body": bc, "chest": chest, "rear": rear, "neck": nk, "head": hc}
    F.j = J
    body = skin_body([tuple(bc), tuple(chest), tuple(nk), tuple(hc), tuple(rear)], [(0, 1), (1, 2), (2, 3), (0, 4)],
                     [(0.3 * s, 0.3 * s), (0.27 * s, 0.28 * s), (0.13 * s, 0.13 * s), (0.17 * s, 0.17 * s),
                      (0.16 * s, 0.12 * s)], color=body_col, subdiv=2, name="bbody")
    F.add(body)
    F.add(sphere(0.18 * s, loc=tuple(hc + V(0, 0, 0.02 * s)), color=head_col, segs=12, rings=8), "Head")
    F.add(cone(0.07 * s, 0.22 * s, loc=tuple(hc + V(0, -0.24 * s, -0.02 * s)), rot=(97, 0, 0), color=beak_col, segs=8), "Head")
    for x in (-1, 1):
        F.add(sphere(0.035 * s, loc=tuple(hc + V(x * 0.11 * s, -0.1 * s, 0.05 * s)), color=eyes, segs=8, rings=6), "Head")
    for i in range(crest):
        a = (i - (crest - 1) / 2) * 12
        F.add(tube([tuple(hc + V(0, 0.02 * s, 0.14 * s)), tuple(hc + V(math.sin(math.radians(a)) * 0.15 * s, 0.25 * s,
                                                                         0.45 * s))],
                   [0.02 * s, 0.005 * s], color=glow_tips or head_col, segs=4), "Head")
    # wings
    feathers = []
    for side, nm in ((1, "L"), (-1, "R")):
        root = bc + V(side * 0.22 * s, -0.15 * s, 0.15 * s)
        wing = []
        if spread > 0.01:
            tipd = V(side * 1.0, 0.2, 0.35 * spread).normalized()
            span = 1.6 * s * (0.5 + spread)
        else:
            tipd = V(side * 0.15, 1.0, -0.15).normalized()
            span = 0.8 * s
        for k in range(feather_n):
            t = k / (feather_n - 1)
            base = root + tipd * span * t * 0.55
            if spread > 0.01:
                fdir = (tipd * (0.3 + t * 0.7) + V(0, 0.9 - 0.5 * t, -0.15)).normalized()
            else:
                fdir = (V(side * 0.05, 1.0, -0.25 - 0.1 * t)).normalized()
            flen = (0.45 + 0.6 * t) * s * (1.0 if spread > 0.01 else 0.75)
            p1 = base + fdir * flen
            fw = 0.09 * s
            ftube = tube([tuple(base), tuple(base.lerp(p1, 0.5)), tuple(p1)], [fw, fw * 1.1, 0.01 * s], color=wing_col,
                         segs=6, flat=0.18)
            wing.append(ftube)
            if glow_tips and k % 2 == 0:
                wing.append(tube([tuple(base.lerp(p1, 0.7)), tuple(p1 + fdir * 0.05 * s)], [fw * 0.6, 0.005 * s],
                                 color=glow_tips, segs=5, flat=0.25))
        # covert (wing arm)
        wing.append(skin_body([tuple(root), tuple(root + tipd * span * 0.3), tuple(root + tipd * span * 0.55)],
                              [(0, 1), (1, 2)], [(0.15 * s, 0.07 * s), (0.12 * s, 0.05 * s), (0.06 * s, 0.03 * s)],
                              color=wing_col, subdiv=1, name="wingarm"))
        F.add(wing, "Wing" + nm)
        J["wing" + nm] = (root, root + tipd * span)
    # tail fan
    tl = []
    for k in range(7):
        a = (k - 3) / 3.0 * tail_fan
        base = rear + V(0, 0.05 * s, 0)
        d = V(math.sin(a), 1.0, -0.25).normalized()
        p1 = base + d * 0.8 * s * tail_len
        tl.append(tube([tuple(base), tuple(base.lerp(p1, 0.5)), tuple(p1)], [0.07 * s, 0.09 * s, 0.02 * s],
                       color=wing_col, segs=6, flat=0.15))
        if glow_tips and k % 2 == 1:
            tl.append(tube([tuple(base.lerp(p1, 0.75)), tuple(p1 + d * 0.08 * s)], [0.05 * s, 0.005 * s],
                           color=glow_tips, segs=5, flat=0.2))
    F.add(tl, "Tail")
    # legs
    for side, nm in ((1, "L"), (-1, "R")):
        hip = bc + V(side * 0.12 * s, 0.05 * s, -0.2 * s)
        ft = V(hip.x, hip.y - 0.05 * s, 0.03 * s)
        F.add(tube([tuple(hip), tuple(hip.lerp(ft, 0.5) + V(0, 0.06 * s, 0)), tuple(ft)], [0.05 * s, 0.03 * s, 0.03 * s],
                   color=leg_col, segs=6))
        for a in (-30, 0, 30, 180):
            d = V(math.sin(math.radians(a)), -math.cos(math.radians(a)), 0)
            F.add(tube([tuple(ft), tuple(ft + d * 0.18 * s + V(0, 0, -0.02 * s))], [0.022 * s, 0.012 * s],
                       color=leg_col, segs=5))
        J["leg" + nm] = (hip, ft)
    F.bone("Body", rear, chest)
    F.bone("Neck", chest, nk, "Body")
    F.bone("Head", nk, hc + V(0, -0.3 * s, 0), "Neck")
    for nm in ("L", "R"):
        F.bone("Wing" + nm, J["wing" + nm][0], J["wing" + nm][1], "Body")
        F.bone("Leg" + nm, J["leg" + nm][0], J["leg" + nm][1], "Body")
    F.bone("Tail", rear, rear + V(0, 0.8 * s, -0.2 * s), "Body")
    return F


# ------------------------------------------------------------------ serpent
def serpent_path(n=40, L=30.0, amp=3.0, waves=1.5, rise=0.0, coil=None):
    pts = []
    for i in range(n):
        t = i / (n - 1)
        if coil:
            R, turns, h = coil
            a = t * turns * 2 * math.pi
            pts.append((math.cos(a) * R * (1 - 0.15 * t), math.sin(a) * R * (1 - 0.15 * t), h * t))
        else:
            pts.append((math.sin(t * waves * 2 * math.pi) * amp, (0.5 - t) * L, rise * t))
    return pts


def serpent(path, r=1.0, col="msn_snake", belly="msn_snake_pale", head_scale=1.0, eyes="ink", fig=None,
            nbones=6, fangs=True, crest=None, jaw_open=0.25, head_up=0.0):
    """Snake body along path (path[0] = head end). Adds head with jaw and a chain of bones."""
    F = fig or Fig()
    P = [Vector(p) for p in path]
    n = len(P)
    radii = []
    for i in range(n):
        t = i / (n - 1)
        radii.append(r * (0.75 + 0.35 * math.sin(min(t * 3.0, 1.0) * math.pi / 2)) * (1 - t) ** 0.6 + 0.02)
    radii[0] = r * 0.8
    body = tube([tuple(p) for p in P], radii, color=col, segs=14, smooth=2)
    F.add(body)
    # belly scutes (flattened band under the body)
    bel = []
    for i in range(1, n - 3, 1):
        p = P[i]
        d = (P[i + 1] - P[i - 1]).normalized()
        rr = radii[i]
        b = box((rr * 1.1, rr * 0.5, rr * 0.18), loc=(0, 0, 0), color=belly)
        q = d.to_track_quat('Y', 'Z')
        move(b, rot=tuple(math.degrees(a) for a in q.to_euler()))
        move(b, loc=tuple(p + Vector((0, 0, -rr * 0.86))))
        bel.append(b)
    F.add(bel)
    # head
    h0 = P[0]
    d = (P[0] - P[1]).normalized()
    hs = r * head_scale
    hc = h0 + d * hs * 0.8 + Vector((0, 0, head_up * hs))
    tip = hc + d * hs * 1.4
    side = d.cross(Vector((0, 0, 1))).normalized()
    hd = skin_body([tuple(h0), tuple(hc), tuple(tip)], [(0, 1), (1, 2)],
                   [(hs * 0.95, hs * 0.75), (hs * 1.15, hs * 0.65), (hs * 0.6, hs * 0.35)], color=col, subdiv=2,
                   name="shead")
    F.add(hd, "Head")
    jaw = tube([tuple(h0 + Vector((0, 0, -hs * 0.35))), tuple(hc + Vector((0, 0, -hs * 0.55 - jaw_open * hs))),
                tuple(tip + Vector((0, 0, -hs * 0.35 - jaw_open * hs * 1.6)) - d * hs * 0.2)],
               [hs * 0.7, hs * 0.6, hs * 0.25], color=belly, segs=10, flat=0.45)
    F.add(jaw, "Jaw")
    for sg in (-1, 1):
        F.add(sphere(hs * 0.16, loc=tuple(hc + side * sg * hs * 0.7 + Vector((0, 0, hs * 0.3))), color=eyes, segs=8,
                     rings=6), "Head")
        F.add(sphere(hs * 0.28, loc=tuple(hc + side * sg * hs * 0.62 + Vector((0, 0, hs * 0.38)) - d * hs * 0.1),
                     color=col, segs=8, rings=6, scale=(1, 1, 0.5)), "Head")
        if fangs:
            F.add(cone(hs * 0.09, hs * 0.55, loc=tuple(tip - d * hs * 0.35 + side * sg * hs * 0.25 - Vector((0, 0, hs * 0.45))),
                       rot=(180, 0, 0), color="tooth", segs=6), "Head")
    if crest:
        for k in range(6):
            p = hc - d * hs * (0.2 + k * 0.35) + Vector((0, 0, hs * (0.7 - k * 0.05)))
            F.add(cone(hs * 0.18, hs * (0.7 - k * 0.08), loc=tuple(p), rot=(-25, 0, 0), color=crest, segs=6), "Head")
    # bones along the body
    idx = [int(round(i * (n - 1) / nbones)) for i in range(nbones + 1)]
    prev = None
    for b in range(nbones, 0, -1):
        a, c = P[idx[b]], P[idx[b - 1]]
        nm = "Spine%d" % (nbones - b + 1)
        F.bone(nm, tuple(a), tuple(c), prev)
        prev = nm
    F.bone("Head", tuple(P[0]), tuple(tip), prev)
    F.bone("Jaw", tuple(h0), tuple(tip - Vector((0, 0, hs * 0.5))), "Head")
    return F


# ------------------------------------------------------------------ trees
def tree(height=14.0, trunk_r=0.7, col="bark", leaf="leaf", seed=0, branches=6, crown=1.0, clumps=True,
         lean=0.0, roots=True, spread=1.0, gnarl=0.25):
    """Organic tree from a skin_body graph. Returns (parts, branch_tips)."""
    rnd = random.Random(seed)
    nodes = [(0, 0, -0.2)]
    radii = [trunk_r * 1.35]
    edges = []
    trunk_pts = []
    nt = 5
    for i in range(1, nt + 1):
        t = i / nt
        x = math.sin(t * 2.2 + seed) * gnarl + lean * t * height * 0.15
        y = math.cos(t * 1.7 + seed) * gnarl * 0.8
        nodes.append((x, y, t * height * 0.62))
        radii.append(trunk_r * (1.0 - 0.55 * t))
        edges.append((len(nodes) - 2, len(nodes) - 1))
        trunk_pts.append(len(nodes) - 1)
    tips = []
    for b in range(branches):
        base_i = trunk_pts[min(len(trunk_pts) - 1, 2 + b * (len(trunk_pts) - 2) // max(branches, 1))]
        bx, by, bz = nodes[base_i]
        a = b * 2.4 + rnd.uniform(-0.4, 0.4)
        L = height * rnd.uniform(0.28, 0.42) * spread
        prev = base_i
        for k in range(1, 4):
            t = k / 3
            nodes.append((bx + math.cos(a) * L * t, by + math.sin(a) * L * t, bz + L * 0.55 * t + rnd.uniform(-.3, .3)))
            radii.append(max(trunk_r * 0.45 * (1 - t * 0.7), 0.06))
            edges.append((prev, len(nodes) - 1))
            prev = len(nodes) - 1
        tips.append(Vector(nodes[-1]))
    if roots:
        for r in range(5):
            a = r * 1.26 + rnd.uniform(-0.2, 0.2)
            nodes.append((math.cos(a) * trunk_r * 2.6, math.sin(a) * trunk_r * 2.6, -0.1))
            radii.append(trunk_r * 0.35)
            edges.append((1, len(nodes) - 1))
    tr = skin_body(nodes, edges, radii, color=col, subdiv=2, lumpy=0.04, seed=seed, name="tree")
    parts = [tr]
    top = Vector(nodes[trunk_pts[-1]])
    if clumps and leaf:
        for i, tp in enumerate(tips + [top + Vector((0, 0, 0.6))]):
            parts.append(leaf_clump(tuple(tp + Vector((0, 0, 0.6))), r=height * 0.13 * crown, color=leaf, seed=seed + i))
    return parts, tips + [top]


def ground_disc(r=3.0, h=0.3, col="dirt", seed=0, loc=(0, 0, 0)):
    ob = rock(r, loc=(loc[0], loc[1], loc[2]), color=col, seed=seed, subdiv=3, jitter=0.08, scale=(1, 1, h / r))
    return ob


# ------------------------------------------------------------------ shared small props
def feather_vane(L=1.6, W=0.35, col="feather_white", seed=0):
    """Single flight feather lying along +Y (quill at origin), vane in the XY plane."""
    rnd = random.Random(seed)
    n = 12
    pts, back = [], []
    for i in range(n + 1):
        t = i / n
        w = W * math.sin(min(t * 1.15, 1.0) * math.pi) ** 0.7 * (0.9 if t > 0.1 else 0.2)
        pts.append((w * 0.55 + (rnd.uniform(-0.03, 0.0) if i % 3 == 1 else 0), 0.25 * L + t * 0.75 * L))
    for i in range(n, -1, -1):
        t = i / n
        w = W * math.sin(min(t * 1.15, 1.0) * math.pi) ** 0.7 * (0.9 if t > 0.1 else 0.2)
        back.append((-w * 0.45 + (rnd.uniform(0.0, 0.03) if i % 4 == 2 else 0), 0.25 * L + t * 0.75 * L))
    out = [slab(pts + back, 0.02, color=col)]
    out.append(tube([(0, 0, 0), (0, 0.5 * L, 0.015), (0, L, 0.0)], [0.03, 0.022, 0.004], color="horn", segs=6, smooth=2))
    return out


def straight_sword(blade_len=3.0, col="steel", grip_col="leather_dark", guard_col="iron", width=0.14):
    """Sword along +Z, guard at z~0.06, grip below (origin = top of grip)."""
    bl = blade([(0.0, -width), (blade_len * 0.85, -width * 0.85), (blade_len, 0.0), (blade_len * 0.85, width * 0.85), (0.0, width)],
               thickness=0.07, spine=0.0, flat=0.4, color=col)
    move(bl, rot=(90, -90, 0), loc=(0, 0, 0.12))
    return [bl, box((0.13, 0.85, 0.12), loc=(0, 0, 0.06), color=guard_col, bevel=0.03),
            cyl(0.06, 0.7, loc=(0, 0, -0.35), color=grip_col, segs=8), sphere(0.1, loc=(0, 0, -0.75), color=guard_col, segs=10, rings=6)]


def glow_seams(F, s, color="glow_whitegold", n=6, seed=0, keys=None):
    """God-echo look: thin glowing cracks over the ash-stone body (bound to nearby bones)."""
    rnd = random.Random(seed)
    j = F.j
    keys = keys or [("chest", "uchest", "UpperTorso"), ("waist", "chest", "UpperTorso"), ("shL", "elL", "LeftUpperArm"),
                    ("shR", "elR", "RightUpperArm"), ("elL", "wrL", "LeftLowerArm"), ("elR", "wrR", "RightLowerArm"),
                    ("hipL", "kneeL", "LeftUpperLeg"), ("hipR", "kneeR", "RightUpperLeg")]
    for k in range(n):
        a, b, bone = keys[k % len(keys)]
        pa, pb = j[a], j[b]
        d = (pb - pa)
        side = d.cross(Vector((0, 0, 1)))
        if side.length < 1e-3:
            side = Vector((1, 0, 0))
        side.normalize()
        front = Vector((0, -1, 0))
        r = (0.5 if "chest" in a or "waist" in a else 0.2) * s
        pts = []
        for i in range(5):
            t = 0.15 + 0.7 * i / 4
            q = pa.lerp(pb, t) + front * r * 1.05 + side * rnd.uniform(-0.6, 0.6) * r
            pts.append(tuple(q))
        F.add(tube(pts, 0.025 * s, color=color, segs=4), bone)
