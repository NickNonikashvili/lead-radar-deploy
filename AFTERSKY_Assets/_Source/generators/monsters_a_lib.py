"""Shared helpers for the monsters_a_* generators (AFTERSKY monsters + region bosses, regions 1-5).

Adds on top of aftersky_kit.core:
  Skel          skeleton-graph builder for skin_body with resampled (smooth) chains
  sculpt        gaussian-ish bulge / push / ridge displacement for musculature and faces
  garment       clothing shell cut from a body mesh (inflated, solidified, tattered)
  skirt         hanging coat tails / robes
  hand / head   anatomical hands and sculpted heads
  humanoid      parametric anatomical human (R15 joint dict + rig helper)
  leg helpers   for quadrupeds
  export        wrapper: MA_SHAPE=1 renders fast workbench turnarounds instead of baking
"""
import sys, os, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import bpy, bmesh
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, skin_body, make_bone, smooth, add_noise, subdivide, bend, taper, move, dup,
                               mirror, safe_name)

SCRATCH = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/ma"

# ------------------------------------------------------------------------------------------------
# materials (group prefix ma_)
# ------------------------------------------------------------------------------------------------
K.define_material("ma_tow_paint", "painted", "9c5a22", rust=0.75)
K.define_material("ma_cab_paint", "painted", "6e2a22", rust=0.7)
K.define_material("ma_bus_paint", "painted", "b08a3a", rust=0.7)
K.define_material("ma_hull_skin", "skin", "5f5d60")          # Hollowed husk skin
K.define_material("ma_hull_skin_pale", "skin", "8a8682")
K.define_material("ma_drowned_skin", "skin", "6d7a7a")
K.define_material("ma_ghoul_skin", "skin", "6a6460")
K.define_material("ma_paper_old", "paper", "d9cfb6", ink=0.25)
K.define_material("ma_paper_blank", "paper", "e6e0d0", ink=0.0)
K.define_material("ma_paper_clean", "paper", "ebe6d8", ink=0.08)
K.define_material("ma_paper_dark", "paper", "a89c80", ink=0.45)
K.define_material("ma_paper_inky", "paper", "c9c0a8", ink=0.7)
K.define_material("ma_ink_wet", "ink", "0d0b12")
K.define_material("ma_suit", "fabric", "2a2a30")
K.define_material("ma_coat_wet", "fabric", "3b4140")
K.define_material("ma_oilskin", "leather", "8a7a30")
K.define_material("ma_uniform", "fabric", "23283a")
K.define_material("ma_rat_fur", "fur", "4a433c")
K.define_material("ma_rat_fur_dark", "fur", "2e2a26")
K.define_material("ma_rat_skin", "skin", "a88a80")
K.define_material("ma_boar_fur", "fur", "3f342b")
K.define_material("ma_wolf_fur", "fur", "55514b")
K.define_material("ma_stag_hide", "skin", "d8d2c2")
K.define_material("ma_stag_fur", "fur", "cfc8b6")
K.define_material("ma_crow_feather", "feather", "1e1e24")
K.define_material("ma_gargoyle", "stone", "4f4d4c")
K.define_material("ma_gargoyle_skin", "skin", "55524f")
K.define_material("ma_crane_feather", "feather", "8d8a86")
K.define_material("ma_moth_wing", "feather", "8a7d68")
K.define_material("ma_moth_fur", "fur", "9a8c72")
K.define_material("ma_bat_fur", "fur", "3a3330")
K.define_material("ma_bat_wing", "skin", "4a3f3a")
K.define_material("ma_crab_shell", "chitin", "6a4a40")
K.define_material("ma_crab_shell_ash", "chitin", "5d5754")
K.define_material("ma_crab_leg", "chitin", "8a5a48")
K.define_material("ma_queen_shell", "chitin", "6e3a30")
K.define_material("ma_kelp_dark", "plant", "2f4632")
K.define_material("ma_barnacle", "stone", "a59c8c")
K.define_material("ma_wraith_cloth", "fabric", "2c3438")
K.define_material("ma_brass_old", "metal", "8a7240", rough=0.45, tarnish=0.6)
K.define_material("ma_train_iron", "metal", "2a2c30", rough=0.55, rust=0.35)
K.define_material("ma_train_paint", "painted", "2c3a36", rust=0.55)
K.define_material("ma_carriage_paint", "painted", "4a2a26", rust=0.5)
K.define_material("ma_warden_stone", "concrete", "77746e")
K.define_material("ma_warden_dark", "concrete", "4e4c48")
K.define_material("ma_hivis_dirty", "painted", "a8a83a", rust=0.3)
K.define_material("ma_wetsuit", "rubber", "1d2224")
K.define_material("ma_root", "bark", "3d3024")


# ------------------------------------------------------------------------------------------------
# small vector helpers
# ------------------------------------------------------------------------------------------------
def V(p):
    return Vector(p)


def lerp(a, b, t):
    a, b = Vector(a), Vector(b)
    return tuple(a + (b - a) * t)


def add(a, b):
    return tuple(Vector(a) + Vector(b))


def mx(p):
    """mirror point across X"""
    return (-p[0], p[1], p[2])


def rlerp(a, b, t):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a + (b - a) * t
    a = (a, a) if isinstance(a, (int, float)) else a
    b = (b, b) if isinstance(b, (int, float)) else b
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def rscale(r, s):
    if isinstance(r, (int, float)):
        return r * s
    return (r[0] * s, r[1] * s)


# ------------------------------------------------------------------------------------------------
# Skeleton graph -> skin_body
# ------------------------------------------------------------------------------------------------
class Skel:
    """Graph for skin_body. add() a node, chain() a smooth (Catmull-Rom) resampled chain from an existing node."""

    def __init__(self):
        self.nodes, self.radii, self.edges, self.named = [], [], [], {}

    def add(self, p, r, name=None, parent=None):
        self.nodes.append(tuple(p))
        self.radii.append(r)
        i = len(self.nodes) - 1
        if name:
            self.named[name] = i
        if parent is not None:
            self.link(parent, i)
        return i

    def idx(self, k):
        return self.named[k] if isinstance(k, str) else k

    def link(self, a, b):
        self.edges.append((self.idx(a), self.idx(b)))

    def p(self, k):
        return self.nodes[self.idx(k)]

    def chain(self, start, pts, radii, names=None, sub=1):
        """Chain from node `start` through pts (list of points) with radii. sub>1 inserts smooth intermediate
        nodes. Returns node indices of the given pts (last = end)."""
        start = self.idx(start)
        P = [Vector(self.nodes[start])] + [Vector(p) for p in pts]
        R = [self.radii[start]] + list(radii)
        out = []
        prev = start
        for i in range(1, len(P)):
            for s in range(1, sub + 1):
                t = s / sub
                if sub > 1 and s < sub:
                    p0, p1, p2 = P[max(i - 2, 0)], P[i - 1], P[i]
                    p3 = P[min(i + 1, len(P) - 1)]
                    t2, t3 = t * t, t * t * t
                    q = 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                               + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)
                    prev = self.add(tuple(q), rlerp(R[i - 1], R[i], t), parent=prev)
                else:
                    nm = names[i - 1] if names else None
                    prev = self.add(tuple(P[i]), R[i], name=nm, parent=prev)
                    out.append(prev)
        return out

    def build(self, color, subdiv=2, lumpy=0.02, seed=0, name="body", root=None):
        """The skin root goes on a LEAF node (a mid-chain root makes boxy fins with dense chains)."""
        deg = [0] * len(self.nodes)
        for a, b in self.edges:
            deg[a] += 1
            deg[b] += 1
        r = self.idx(root) if root is not None else next((i for i, d in enumerate(deg) if d == 1), 0)
        order = [r] + [i for i in range(len(self.nodes)) if i != r]
        remap = {o: n for n, o in enumerate(order)}
        nodes = [self.nodes[o] for o in order]
        radii = [self.radii[o] for o in order]
        edges = [(remap[a], remap[b]) for a, b in self.edges]
        return skin_body(nodes, edges, radii, color=color, subdiv=subdiv, lumpy=lumpy, seed=seed, name=name)


# ------------------------------------------------------------------------------------------------
# Sculpting
# ------------------------------------------------------------------------------------------------
def _co_nrm(ob):
    me = ob.data
    n = len(me.vertices)
    co = np.empty(n * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    nr = np.empty(n * 3, dtype=np.float64)
    me.vertex_normals.foreach_get("vector", nr)
    return co.reshape(-1, 3), nr.reshape(-1, 3)


def _set_co(ob, co):
    ob.data.vertices.foreach_set("co", co.ravel())
    ob.data.update()


def _fall(co, c, r):
    r = np.array(r if isinstance(r, (tuple, list)) else (r, r, r), dtype=np.float64)
    d = np.linalg.norm((co - np.array(c)) / r, axis=1)
    q = np.clip(d, 0, 1)
    return (1 - q * q) ** 2


def _seg_fall(co, a, b, r):
    a, b = np.array(a, dtype=np.float64), np.array(b, dtype=np.float64)
    ab = b - a
    t = np.clip(((co - a) @ ab) / max(float(ab @ ab), 1e-9), 0, 1)
    d = np.linalg.norm(co - (a + t[:, None] * ab), axis=1) / r
    q = np.clip(d, 0, 1)
    return (1 - q * q) ** 2


def sculpt(ob, ops):
    """ops: ("bulge", center, radius|(rx,ry,rz), amount)   push along vertex normals (negative = dent)
            ("push", center, radius|(rx,ry,rz), (dx,dy,dz)) move verts by a vector
            ("ridge", a, b, radius, amount)                  bulge along a segment (ridges, grooves, ribs)
            ("rpush", a, b, radius, (dx,dy,dz))              push along a segment
            ("scale", center, radius, (sx,sy,sz))            scale region about center
            ("flat", center, radius, axis, value)            flatten coordinate toward value (axis 0/1/2)"""
    co, nr = _co_nrm(ob)
    for op in ops:
        k = op[0]
        if k == "bulge":
            f = _fall(co, op[1], op[2])
            co += nr * (f * op[3])[:, None]
        elif k == "push":
            f = _fall(co, op[1], op[2])
            co += np.outer(f, np.array(op[3]))
        elif k == "ridge":
            f = _seg_fall(co, op[1], op[2], op[3])
            co += nr * (f * op[4])[:, None]
        elif k == "rpush":
            f = _seg_fall(co, op[1], op[2], op[3])
            co += np.outer(f, np.array(op[4]))
        elif k == "scale":
            f = _fall(co, op[1], op[2])[:, None]
            c = np.array(op[1])
            co = c + (co - c) * (1 + f * (np.array(op[3]) - 1))
        elif k == "flat":
            f = _fall(co, op[1], op[2])
            ax = op[3]
            co[:, ax] = co[:, ax] + (op[4] - co[:, ax]) * f
    _set_co(ob, co)
    return ob


def floor_clamp(ob, z=0.0):
    co, _ = _co_nrm(ob)
    co[:, 2] = np.maximum(co[:, 2], z)
    _set_co(ob, co)
    return ob


def bend_points(pts, pivot, axis, deg):
    """rotate points about pivot around world axis ('X','Y','Z')"""
    R = Matrix.Rotation(math.radians(deg), 4, axis)
    pv = Vector(pivot)
    return [tuple(pv + R @ (Vector(p) - pv)) for p in pts]


def rot_ob(ob, pivot, rot):
    """rotate object mesh about a pivot (degrees XYZ)"""
    move(ob, loc=tuple(-Vector(pivot)))
    move(ob, rot=rot)
    move(ob, loc=tuple(pivot))
    return ob


def orient_ob(ob, base, direction, up_hint=None, roll=0.0):
    """Object built along local +Z with base at origin: orient so +Z points along `direction`, then move to base."""
    d = Vector(direction).normalized()
    q = Vector((0, 0, 1)).rotation_difference(d)
    M = q.to_matrix().to_4x4()
    if roll:
        M = M @ Matrix.Rotation(math.radians(roll), 4, 'Z')
    ob.data.transform(M)
    ob.data.transform(Matrix.Translation(Vector(base)))
    ob.data.update()
    return ob


# ------------------------------------------------------------------------------------------------
# Mesh cutting / clothing
# ------------------------------------------------------------------------------------------------
def cut_copy(src, keep, color, name="cut"):
    """Copy of src keeping faces whose centre passes keep(x,y,z)."""
    o = dup(src, color=color, name=name)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    kill = [f for f in bm.faces if not keep(*f.calc_center_median())]
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    bm.to_mesh(o.data)
    bm.free()
    o.data.update()
    return o


def garment(src, keep, color, offset=0.05, thick=0.04, tatter=0.0, holes=0.0, seed=0, noise=0.02, name="garment",
            sag=0.0, dec=0.5):
    """Clothing shell: faces of src passing keep() are copied, inflated along normals by `offset`,
    tattered (boundary verts jittered/dropped), holes punched, then solidified."""
    rnd = random.Random(seed)
    o = cut_copy(src, keep, color, name)
    me = o.data
    me.update()
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.normal_update()
    for v in bm.verts:
        v.co += v.normal * offset
    if holes > 0:
        cand = [f for f in bm.faces if rnd.random() < holes]
        bmesh.ops.delete(bm, geom=cand, context='FACES')
    if tatter > 0:
        bverts = [v for v in bm.verts if v.is_boundary]
        for v in bverts:
            v.co.z -= rnd.uniform(0, tatter) * (1.0 if rnd.random() < 0.7 else -0.3)
            v.co += v.normal * rnd.uniform(-0.3, 0.6) * tatter * 0.3
        # drop some boundary faces for ragged edges
        bf = [f for f in bm.faces if any(e.is_boundary for e in f.edges) and rnd.random() < 0.25]
        bmesh.ops.delete(bm, geom=bf, context='FACES')
    if sag:
        for v in bm.verts:
            v.co.z -= sag * max(0.0, -v.normal.z)
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(me)
    bm.free()
    if noise:
        add_noise(o, noise, scale=3.0, seed=seed)
    if dec and len(o.data.polygons) > 400:
        decimate(o, dec)
    if thick:
        solidify(o, thick)
    o["ak_hard"] = False
    return o


def decimate(o, ratio):
    """Collapse-decimate a smooth organic mesh (keeps silhouette well on dense subdiv meshes)."""
    if ratio >= 0.999:
        return o
    m = o.modifiers.new("Dec", 'DECIMATE')
    m.ratio = ratio
    m.use_collapse_triangulate = False
    K.apply_modifiers(o)
    return o


def remove_faces(o, kill):
    """Delete faces whose centre passes kill(x,y,z) (e.g. body hidden under clothing)."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    dead = [f for f in bm.faces if kill(*f.calc_center_median())]
    bmesh.ops.delete(bm, geom=dead, context='FACES')
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(o.data)
    bm.free()
    o.data.update()
    return o


def solidify(o, thick):
    m = o.modifiers.new("Solid", 'SOLIDIFY')
    m.thickness = thick
    m.offset = 0.0
    m.use_even_offset = False
    m.use_rim = True
    K.apply_modifiers(o)
    return o


def skirt(center, rx, ry, z_top, z_bot, color, flare=1.35, segs=28, rows=10, gap=0.0, gap_dir=-90.0,
          tatter=0.2, seed=0, wave=0.04, thick=0.05, name="skirt", tilt=(0, 0)):
    """Hanging tube (coat tails, robes, skirts). gap = opening angle in degrees centred on gap_dir
    (-90 = front, -Y). Bottom edge tattered."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    a0 = math.radians(gap_dir + gap / 2)
    span = 2 * math.pi - math.radians(gap)
    closed = gap <= 0
    ncol = segs if closed else segs + 1
    grid = []
    tat = [rnd.uniform(0, tatter) for _ in range(ncol)]
    for j in range(rows + 1):
        v = j / rows
        z = z_top + (z_bot - z_top) * v
        f = 1 + (flare - 1) * v ** 1.3
        row = []
        for i in range(ncol):
            a = a0 + span * i / segs
            w = 1 + wave * math.sin(a * 7 + seed) * v * 3
            x = center[0] + math.cos(a) * rx * f * w + tilt[0] * v
            y = center[1] + math.sin(a) * ry * f * w + tilt[1] * v
            zz = z - (tat[i] * v ** 4 if j == rows else tat[i] * 0.3 * v ** 4)
            row.append(bm.verts.new((x, y, zz)))
        grid.append(row)
    for j in range(rows):
        for i in range(segs if closed else ncol - 1):
            i2 = (i + 1) % ncol
            bm.faces.new((grid[j][i], grid[j][i2], grid[j + 1][i2], grid[j + 1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    K.set_color(ob, color)
    if thick:
        solidify(ob, thick)
    ob["ak_hard"] = False
    return ob


def strips(top_pts, length, width, color, seed=0, curl=0.15, thick=0.02, name="strip"):
    """Hanging ragged strips (paper, cloth, kelp) from a list of top points."""
    rnd = random.Random(seed)
    out = []
    for i, p in enumerate(top_pts):
        L = length * rnd.uniform(0.6, 1.2)
        w = width * rnd.uniform(0.7, 1.3)
        ph = rnd.uniform(0, 6.28)
        s = sheet(w, L, nx=2, ny=6, thickness=thick, color=color, name=name,
                  shape=lambda u, v, ph=ph: (math.sin(v * 3 + ph) * curl * v, math.cos(v * 4 + ph) * curl * v
                                             + (u - 0.5) ** 2 * w * 0.6, 0))
        # pointed / torn end
        bm = bmesh.new()
        bm.from_mesh(s.data)
        for vv in bm.verts:
            if vv.co.z < -L * 0.9:
                vv.co.x *= 0.4
        bm.to_mesh(s.data)
        bm.free()
        move(s, rot=(0, 0, rnd.uniform(-180, 180)))
        move(s, loc=p)
        out.append(s)
    return out


# ------------------------------------------------------------------------------------------------
# Hands, feet, heads
# ------------------------------------------------------------------------------------------------
def hand(wrist, direction, side=1, s=1.0, color="skin_pale", curl=25.0, spread=1.0, claws=None, fingers=5,
         finger_len=1.0, thick=1.0, nail=None, seed=0, palm_in=True):
    """Anatomical hand. Built hanging along -Z with the palm facing -X*side (toward the body for side=+1 at +X),
    thumb toward -Y, then aimed along `direction` from `wrist`. Returns list of parts."""
    parts = []
    sk = Skel()
    w = sk.add((0, 0, 0), (0.07 * s * thick, 0.1 * s), "w")
    sk.chain(w, [(0, 0, -0.16 * s), (0.0, 0, -0.34 * s)], [(0.065 * s * thick, 0.135 * s), (0.055 * s * thick, 0.14 * s)])
    palm = sk.build(color, subdiv=2, lumpy=0.0, name="palm")
    parts.append(palm)
    rnd = random.Random(seed)
    names = ["index", "middle", "ring", "pinky"][:max(0, fingers - 1)]
    ys = {"index": -0.095, "middle": -0.03, "ring": 0.035, "pinky": 0.095}
    lens = {"index": 0.36, "middle": 0.4, "ring": 0.37, "pinky": 0.29}
    rads = {"index": 0.038, "middle": 0.04, "ring": 0.037, "pinky": 0.032}
    if fingers == 4:  # 3 fingers + thumb (monstrous)
        names = ["index", "middle", "pinky"]
        ys = {"index": -0.09, "middle": 0.0, "pinky": 0.09}
    for nm in names:
        L = lens[nm] * s * finger_len
        r = rads[nm] * s * thick
        y = ys[nm] * s * spread
        base = Vector((0.0, y, -0.33 * s))
        c = math.radians(curl + rnd.uniform(-6, 6))
        pts, ang = [base], 0.0
        seglen = [L * 0.45, L * 0.32, L * 0.23]
        p = base.copy()
        for k in range(3):
            ang += c * (0.6 if k == 0 else 1.0)
            d = Vector((-math.sin(ang), y * 0.25, -math.cos(ang))).normalized()
            p = p + d * seglen[k]
            pts.append(p.copy())
        f = tube([tuple(q) for q in pts], [r * 1.05, r * 0.95, r * 0.85, r * 0.6], color=color, segs=7, smooth=2,
                 name="finger")
        parts.append(f)
        if claws:
            d = (pts[-1] - pts[-2]).normalized()
            cl = cone(r * 0.75, r * 4.0, color=claws, segs=6, name="claw")
            orient_ob(cl, (0, 0, 0), (0, 0, 1))
            move(cl, loc=(0, 0, r * 2.0))
            orient_ob(cl, tuple(pts[-1] - d * r * 0.8), tuple(d))
            parts.append(cl)
        elif nail:
            n = sphere(r * 0.7, color=nail, segs=6, rings=4, scale=(0.4, 1, 1.3), name="nail")
            move(n, loc=tuple(pts[-1] + Vector((-r * 0.55, 0, r * 0.4))))
            parts.append(n)
    # thumb
    tb = [Vector((-0.03 * s, -0.09 * s * spread, -0.08 * s)), Vector((-0.08 * s, -0.16 * s * spread, -0.18 * s)),
          Vector((-0.13 * s, -0.19 * s * spread, -0.27 * s)), Vector((-0.17 * s, -0.19 * s * spread, -0.35 * s))]
    th = tube([tuple(q) for q in tb], [0.05 * s * thick, 0.045 * s * thick, 0.038 * s * thick, 0.028 * s * thick],
              color=color, segs=7, smooth=2, name="thumb")
    parts.append(th)
    if claws:
        d = (tb[-1] - tb[-2]).normalized()
        cl = cone(0.03 * s, 0.12 * s, color=claws, segs=6, name="claw")
        move(cl, loc=(0, 0, 0.04 * s))
        orient_ob(cl, tuple(tb[-1] - d * 0.02 * s), tuple(d))
        parts.append(cl)
    # orient: local -Z -> direction ; mirror for side
    dvec = Vector(direction).normalized()
    q = Vector((0, 0, -1)).rotation_difference(dvec)
    M = Matrix.Translation(Vector(wrist)) @ q.to_matrix().to_4x4()
    for o in parts:
        if side < 0:
            o.data.transform(Matrix.Diagonal((-1, 1, 1, 1)))
            _flip(o)
        o.data.transform(M)
        o.data.update()
    return parts


def _flip(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(o.data)
    bm.free()


def human_head(center, s=1.0, color="skin_pale", face="normal", seed=0, jaw=1.0, gaunt=0.0, brow=1.0, nose=1.0,
               ears=True, segs=36, rings=24, tilt=0.0):
    """Sculpted human head. Built at origin (chin ~ -0.42*s, crown ~ +0.45*s, face toward -Y), then moved to centre.
    face: 'normal' | 'blank' (smooth, no features) | 'hollow' (deep sockets) | 'smudge' (flat featureless front).
    Returns (head, info) where info has eye sockets / mouth positions in world space."""
    h = sphere(1.0, segs=segs, rings=rings, color=color, scale=(0.3 * s, 0.36 * s, 0.4 * s), name="head")
    S = s
    ops = [
        ("push", (0, -0.1 * S, -0.35 * S), (0.28 * S, 0.3 * S, 0.25 * S), (0, -0.04 * S * jaw, -0.1 * S * jaw)),  # jaw down/fwd
        ("scale", (0, 0.0, -0.3 * S), (0.35 * S, 0.45 * S, 0.25 * S), (0.82, 0.9, 1.0)),       # narrow jaw
        ("push", (0, 0.2 * S, 0.1 * S), (0.3 * S, 0.25 * S, 0.3 * S), (0, 0.06 * S, 0.02 * S)),  # occiput
        ("flat", (0, -0.36 * S, 0.0), (0.3 * S, 0.12 * S, 0.45 * S), 1, -0.33 * S),             # flatter face plane
    ]
    if face in ("normal", "hollow"):
        ex = 0.105 * S
        ops += [
            ("ridge", (-0.16 * S, -0.33 * S, 0.1 * S), (0.16 * S, -0.33 * S, 0.1 * S), 0.07 * S, 0.025 * S * brow),  # brow
            ("bulge", (ex, -0.36 * S, 0.03 * S), (0.075 * S, 0.08 * S, 0.06 * S), -0.05 * S * (1.6 if face == "hollow" else 1.0)),
            ("bulge", (-ex, -0.36 * S, 0.03 * S), (0.075 * S, 0.08 * S, 0.06 * S), -0.05 * S * (1.6 if face == "hollow" else 1.0)),
            ("rpush", (0, -0.36 * S, 0.02 * S), (0, -0.39 * S, -0.12 * S), 0.045 * S, (0, -0.07 * S * nose, 0)),  # nose
            ("bulge", (0, -0.39 * S, -0.13 * S), (0.05 * S, 0.04 * S, 0.03 * S), 0.012 * S * nose),
            ("bulge", (0.15 * S, -0.3 * S, -0.06 * S), (0.07 * S, 0.08 * S, 0.06 * S), 0.02 * S),   # cheekbones
            ("bulge", (-0.15 * S, -0.3 * S, -0.06 * S), (0.07 * S, 0.08 * S, 0.06 * S), 0.02 * S),
            ("ridge", (-0.07 * S, -0.36 * S, -0.22 * S), (0.07 * S, -0.36 * S, -0.22 * S), 0.018 * S, -0.012 * S),  # mouth
            ("bulge", (0, -0.36 * S, -0.33 * S), (0.07 * S, 0.06 * S, 0.05 * S), 0.015 * S),        # chin
        ]
        if gaunt:
            ops += [("bulge", (0.14 * S, -0.27 * S, -0.17 * S), (0.07 * S, 0.08 * S, 0.07 * S), -0.035 * S * gaunt),
                    ("bulge", (-0.14 * S, -0.27 * S, -0.17 * S), (0.07 * S, 0.08 * S, 0.07 * S), -0.035 * S * gaunt),
                    ("bulge", (0.26 * S, -0.1 * S, 0.12 * S), (0.06 * S, 0.1 * S, 0.08 * S), -0.02 * S * gaunt),
                    ("bulge", (-0.26 * S, -0.1 * S, 0.12 * S), (0.06 * S, 0.1 * S, 0.08 * S), -0.02 * S * gaunt)]
    elif face == "smudge":
        ops += [("flat", (0, -0.36 * S, 0.0), (0.26 * S, 0.1 * S, 0.3 * S), 1, -0.31 * S)]
    elif face == "blank":
        ops += [("ridge", (-0.14 * S, -0.33 * S, 0.08 * S), (0.14 * S, -0.33 * S, 0.08 * S), 0.08 * S, 0.012 * S),
                ("rpush", (0, -0.35 * S, 0.0), (0, -0.37 * S, -0.1 * S), 0.07 * S, (0, -0.025 * S, 0))]
    sculpt(h, ops)
    parts = [h]
    if ears and face != "blank":
        for sx in (1, -1):
            e = sphere(0.1 * S, segs=10, rings=8, color=color, scale=(0.35, 0.75, 1.1), name="ear")
            sculpt(e, [("bulge", (-0.03 * S, 0, 0), 0.06 * S, -0.015 * S)])
            move(e, rot=(0, 0, sx * 15), loc=(sx * 0.29 * S, 0.02 * S, 0.0))
            parts.append(e)
    if tilt:
        for o in parts:
            move(o, rot=(tilt, 0, 0))
    for o in parts:
        move(o, loc=center)
    c = Vector(center)
    R = Matrix.Rotation(math.radians(tilt), 3, 'X')
    info = {"eyeL": tuple(c + R @ Vector((0.105 * S, -0.3 * S, 0.03 * S))),
            "eyeR": tuple(c + R @ Vector((-0.105 * S, -0.3 * S, 0.03 * S))),
            "mouth": tuple(c + R @ Vector((0, -0.36 * S, -0.22 * S))),
            "top": tuple(c + R @ Vector((0, 0, 0.4 * S))),
            "face": tuple(c + R @ Vector((0, -0.36 * S, 0.0)))}
    return parts, info


# ------------------------------------------------------------------------------------------------
# Humanoid
# ------------------------------------------------------------------------------------------------
def humanoid(H=6.0, color="skin_pale", thin=1.0, muscle=1.0, shoulders=1.0, hunch=0.0, arm_a=18.0, arm_len=1.0,
             leg_len=1.0, knee_bend=6.0, elbow_bend=14.0, head_s=1.0, neck_len=1.0, belly=0.0, ribs=0.0,
             flat=1.0, lumpy=0.015, seed=0, feet=True, head=True, face="normal", claws=None, fingers=5,
             finger_len=1.0, hand_curl=25.0, hand_s=1.0, head_color=None, hand_color=None, gaunt=0.0,
             stance=1.0, head_tilt=0.0, arm_fwd=0.0, subdiv=2, body_dec=0.62):
    """Parametric anatomical humanoid facing -Y, feet at z=0.  Returns dict:
       body, head(list), hands(dict L/R lists), J (joint positions), parts (all organic parts)."""
    s = H / 6.0
    T = thin
    J = {}
    # --- core joints (H = 6 reference) ---
    pelvis = (0, 0.02 * s, (0.36 + 2.84 * leg_len) * s)
    pz = pelvis[2]
    up = pz - 3.2 * s       # vertical shift of the trunk when legs are longer/shorter
    J["Pelvis"] = pelvis
    trunk = {
        "Waist": (0, 0.0, 3.62 * s + up), "Ribs": (0, -0.02 * s, 4.02 * s + up), "Chest": (0, -0.03 * s, 4.42 * s + up),
        "Upper": (0, 0.0, 4.74 * s + up), "Neck0": (0, 0.05 * s, 5.0 * s + up),
        "Neck1": (0, 0.02 * s, (5.0 + 0.26 * neck_len) * s + up)}
    # hunch: rotate upper trunk forward about the waist
    keys = ["Ribs", "Chest", "Upper", "Neck0", "Neck1"]
    if hunch:
        pts = bend_points([trunk[k] for k in keys], trunk["Waist"], 'X', hunch)
        for k, p in zip(keys, pts):
            trunk[k] = p
    J.update(trunk)
    sw = shoulders
    up_v = Vector(trunk["Upper"])
    Rh = Matrix.Rotation(math.radians(hunch), 3, 'X')
    for side, nm in ((1, "Left"), (-1, "Right")):
        cl = up_v + Rh @ Vector((side * 0.42 * s * sw, 0.0, 0.06 * s))
        sh = up_v + Rh @ Vector((side * 0.78 * s * sw, 0.02 * s, -0.02 * s))
        a = math.radians(arm_a)
        L1, L2 = 1.18 * s * arm_len, 1.02 * s * arm_len
        d1 = Vector((side * math.sin(a), -math.sin(math.radians(arm_fwd)), -math.cos(a))).normalized()
        el = sh + d1 * L1
        b = math.radians(elbow_bend)
        d2 = Vector((side * math.sin(a * 0.75), -math.sin(b + math.radians(arm_fwd)), -math.cos(a * 0.75))).normalized()
        wr = el + d2 * L2
        J[nm + "Clav"], J[nm + "Shoulder"], J[nm + "Elbow"], J[nm + "Wrist"] = tuple(cl), tuple(sh), tuple(el), tuple(wr)
        J[nm + "HandDir"] = tuple(d2)
        hp = Vector((side * 0.37 * s * stance, 0.02 * s, pz - 0.18 * s))
        kn = Vector((side * 0.36 * s * stance, -0.05 * s - math.sin(math.radians(knee_bend)) * 0.4 * s,
                     (0.36 + 1.38 * leg_len) * s))
        an = Vector((side * 0.39 * s * stance, 0.06 * s, 0.36 * s))
        J[nm + "Hip"], J[nm + "Knee"], J[nm + "Ankle"] = tuple(hp), tuple(kn), tuple(an)
        J[nm + "Toe"] = (side * 0.42 * s * stance, -0.66 * s, 0.07 * s)
    m = muscle
    sk = Skel()
    P = sk.add(pelvis, (0.6 * s * T, 0.42 * s * T * flat), "Pelvis")
    sk.chain(P, [trunk["Waist"], trunk["Ribs"], trunk["Chest"], trunk["Upper"]],
             [(0.49 * s * T * (1 + belly * 0.3), (0.35 + belly * 0.25) * s * T * flat),
              (0.58 * s * T, 0.41 * s * T * flat),
              (0.66 * s * T * m, 0.44 * s * T * flat * m), (0.6 * s * T * m, 0.38 * s * T * flat)],
             names=["Waist", "Ribs", "Chest", "Upper"], sub=2)
    sk.chain("Upper", [trunk["Neck0"], trunk["Neck1"]], [0.23 * s * T * m, 0.19 * s * T], names=["Neck0", "Neck1"])
    for side, nm in ((1, "Left"), (-1, "Right")):
        cl = sk.add(J[nm + "Clav"], 0.21 * s * T * m, nm + "Clav", parent="Upper")
        sh, el, wr = Vector(J[nm + "Shoulder"]), Vector(J[nm + "Elbow"]), Vector(J[nm + "Wrist"])
        sk.chain(cl, [tuple(sh), lerp(sh, el, 0.4), lerp(sh, el, 0.75), tuple(el),
                      lerp(el, wr, 0.28), lerp(el, wr, 0.65), tuple(wr)],
                 [0.25 * s * T * m, (0.2 * s * T * m, 0.22 * s * T * m), (0.17 * s * T * m, 0.18 * s * T * m),
                  0.135 * s * T, (0.16 * s * T * m, 0.15 * s * T * m), (0.125 * s * T, 0.11 * s * T),
                  (0.105 * s * T, 0.08 * s * T)],
                 names=[nm + "Shoulder", None, None, nm + "Elbow", None, None, nm + "Wrist"])
        hp, kn, an = Vector(J[nm + "Hip"]), Vector(J[nm + "Knee"]), Vector(J[nm + "Ankle"])
        hip = sk.add(tuple(hp), 0.37 * s * T, nm + "Hip", parent=P)
        sk.chain(hip, [lerp(hp, kn, 0.35), lerp(hp, kn, 0.75), tuple(kn), lerp(kn, an, 0.22), lerp(kn, an, 0.55),
                       tuple(an)],
                 [(0.31 * s * T * m, 0.32 * s * T * m), (0.24 * s * T * m, 0.25 * s * T), 0.185 * s * T,
                  (0.2 * s * T * m, 0.24 * s * T * m), (0.15 * s * T, 0.16 * s * T), (0.115 * s * T, 0.12 * s * T)],
                 names=[None, None, nm + "Knee", None, None, nm + "Ankle"])
        if feet:
            a = Vector(J[nm + "Ankle"])
            sk.chain(nm + "Ankle", [(a.x, -0.06 * s, 0.13 * s), (a.x + side * 0.02 * s, -0.42 * s, 0.09 * s),
                                    J[nm + "Toe"]],
                     [(0.14 * s * T ** 0.5, 0.12 * s), (0.17 * s * T ** 0.5, 0.085 * s), (0.14 * s * T ** 0.5, 0.06 * s)],
                     names=[None, None, nm + "ToeN"])
    body = sk.build(color, subdiv=subdiv, lumpy=lumpy, seed=seed, name="body")
    # --- musculature / anatomy sculpt ---
    C, U, W, Pl = Vector(trunk["Chest"]), Vector(trunk["Upper"]), Vector(trunk["Waist"]), Vector(pelvis)
    ops = []
    for side, nm in ((1, "Left"), (-1, "Right")):
        sh, el = Vector(J[nm + "Shoulder"]), Vector(J[nm + "Elbow"])
        ops += [("bulge", tuple(C + Vector((side * 0.32 * s, -0.3 * s, 0.12 * s))), (0.33 * s, 0.25 * s, 0.22 * s),
                 0.05 * s * m * T),                                                                  # pectoral
                ("bulge", tuple(sh + Vector((side * 0.06 * s, -0.02 * s, 0.02 * s))), 0.3 * s, 0.035 * s * m),   # deltoid
                ("bulge", lerp(sh, el, 0.5), (0.2 * s, 0.2 * s, 0.3 * s), 0.02 * s * m),             # biceps
                ("ridge", tuple(Vector(J[nm + "Clav"]) + Vector((0, -0.18 * s, 0.02 * s))),
                 tuple(Vector(J[nm + "Shoulder"]) + Vector((-side * 0.1 * s, -0.15 * s, 0.1 * s))), 0.06 * s, 0.02 * s),  # collarbone
                ("bulge", tuple(U + Vector((side * 0.25 * s, 0.2 * s, -0.25 * s))), (0.25 * s, 0.15 * s, 0.3 * s),
                 0.03 * s * m),                                                                      # scapula
                ("bulge", tuple(Pl + Vector((side * 0.28 * s, 0.32 * s, -0.12 * s))), 0.3 * s, 0.05 * s * m),  # glute
                ("bulge", lerp(J[nm + "Hip"], J[nm + "Knee"], 0.5), (0.25 * s, 0.25 * s, 0.4 * s), 0.02 * s * m),
                ]
        a = Vector(J[nm + "Ankle"])
        ops += [("push", (a.x, 0.12 * s, 0.1 * s), (0.17 * s, 0.2 * s, 0.14 * s), (0, 0.13 * s, -0.01 * s)),   # heel
                ("ridge", tuple(Vector(trunk["Neck0"]) + Vector((side * 0.12 * s, 0.05 * s, 0))),
                 tuple(Vector(J[nm + "Shoulder"]) + Vector((-side * 0.12 * s, 0.05 * s, 0.12 * s))), 0.16 * s,
                 0.05 * s * m),                                                                     # trapezius
                ("ridge", tuple(Vector(trunk["Neck1"]) + Vector((side * 0.08 * s, -0.1 * s, 0.05 * s))),
                 tuple(Vector(trunk["Upper"]) + Vector((side * 0.05 * s, -0.3 * s, 0.05 * s))), 0.06 * s, 0.025 * s),  # neck tendon
                ("bulge", lerp(J[nm + "Knee"], J[nm + "Ankle"], 0.25), (0.2 * s, 0.2 * s, 0.3 * s), 0.02 * s * m),  # calf
                ("bulge", tuple(Vector(J[nm + "Knee"]) + Vector((0, -0.17 * s, 0.02 * s))), 0.1 * s, 0.02 * s),   # kneecap
                ("bulge", lerp(J[nm + "Elbow"], J[nm + "Wrist"], 0.25), (0.15 * s, 0.15 * s, 0.25 * s), 0.015 * s * m)]
        if ribs:
            for k in range(5):
                z = C.z - 0.05 * s - k * 0.13 * s
                ops.append(("ridge", (side * 0.12 * s, C.y - 0.38 * s, z), (side * 0.5 * s, C.y - 0.05 * s, z - 0.12 * s),
                            0.045 * s, 0.022 * s * ribs))
    ops += [("ridge", tuple(U + Vector((0, 0.36 * s, 0))), tuple(W + Vector((0, 0.38 * s, 0))), 0.06 * s, -0.03 * s),  # spine groove
            ("ridge", tuple(C + Vector((0, -0.42 * s, 0.1 * s))), tuple(C + Vector((0, -0.42 * s, -0.3 * s))), 0.04 * s,
             -0.015 * s)]  # sternum line
    if belly:
        ops.append(("bulge", tuple(W + Vector((0, -0.35 * s, -0.1 * s))), (0.4 * s, 0.3 * s, 0.4 * s), 0.08 * s * belly))
    sculpt(body, ops)
    decimate(body, body_dec)
    out = {"body": body, "J": J, "s": s, "head": [], "hands": {}, "parts": [body]}
    if head:
        hc = Vector(trunk["Neck1"]) + Rh @ Vector((0, -0.04 * s, 0.33 * s * head_s))
        hparts, info = human_head(tuple(hc), s=s * head_s, color=head_color or color, face=face, seed=seed,
                                  gaunt=gaunt, tilt=hunch * 0.5 + head_tilt)
        out["head"], out["face"] = hparts, info
        J["Head"] = tuple(hc)
        J["HeadTop"] = info["top"]
        out["parts"] += hparts
    for side, nm in ((1, "Left"), (-1, "Right")):
        hp = hand(J[nm + "Wrist"], J[nm + "HandDir"], side=side, s=s * hand_s, color=hand_color or color,
                  curl=hand_curl, claws=claws, fingers=fingers, finger_len=finger_len, thick=T ** 0.5, seed=seed + side)
        out["hands"][nm] = hp
        out["parts"] += hp
        J[nm + "HandEnd"] = tuple(Vector(J[nm + "Wrist"]) + Vector(J[nm + "HandDir"]) * 0.62 * s * hand_s)
    return out


def r15_rig(J, extra=None, head_parts=(), hand_parts=None, foot_parts=None, torso_parts=(), lower_parts=()):
    """R15-style bone list from a humanoid joint dict."""
    hand_parts = hand_parts or {}
    foot_parts = foot_parts or {}
    rig = [make_bone("LowerTorso", J["Pelvis"], J["Waist"], parts=list(lower_parts)),
           make_bone("UpperTorso", J["Waist"], J["Neck0"], parent="LowerTorso", parts=list(torso_parts)),
           make_bone("Head", J["Neck0"], J.get("HeadTop", add(J["Neck1"], (0, 0, 0.6))), parent="UpperTorso",
                     parts=list(head_parts))]
    for nm in ("Left", "Right"):
        rig += [make_bone(nm + "UpperArm", J[nm + "Shoulder"], J[nm + "Elbow"], parent="UpperTorso"),
                make_bone(nm + "LowerArm", J[nm + "Elbow"], J[nm + "Wrist"], parent=nm + "UpperArm"),
                make_bone(nm + "Hand", J[nm + "Wrist"], J[nm + "HandEnd"], parent=nm + "LowerArm",
                          parts=list(hand_parts.get(nm, []))),
                make_bone(nm + "UpperLeg", J[nm + "Hip"], J[nm + "Knee"], parent="LowerTorso"),
                make_bone(nm + "LowerLeg", J[nm + "Knee"], J[nm + "Ankle"], parent=nm + "UpperLeg"),
                make_bone(nm + "Foot", J[nm + "Ankle"], J.get(nm + "Toe", add(J[nm + "Ankle"], (0, -0.6, -0.3))),
                          parent=nm + "LowerLeg", parts=list(foot_parts.get(nm, [])))]
    if extra:
        rig += extra
    return rig


# ------------------------------------------------------------------------------------------------
# Quadruped helpers
# ------------------------------------------------------------------------------------------------
def leg_chain(sk, attach, pts, radii, sub=2, names=None):
    return sk.chain(attach, pts, radii, names=names, sub=sub)


def toes(base, direction, n, spread, length, r, color, claws=None, s=1.0, down=0.0):
    """Row of toes from `base` pointing along direction (in XY), with optional claws. Returns parts."""
    parts = []
    d = Vector(direction).normalized()
    side = Vector((-d.y, d.x, 0)).normalized()
    for i in range(n):
        t = (i - (n - 1) / 2) / max(n - 1, 1)
        b = Vector(base) + side * spread * t
        dd = (d + side * t * 0.4).normalized()
        L = length * (1 - abs(t) * 0.35)
        p1 = b + dd * L * 0.5 + Vector((0, 0, 0.02 * s))
        p2 = b + dd * L + Vector((0, 0, -down))
        parts.append(tube([tuple(b), tuple(p1), tuple(p2)], [r, r * 0.9, r * 0.7], color=color, segs=7, smooth=2,
                          name="toe"))
        if claws:
            cl = cone(r * 0.6, r * 2.4, color=claws, segs=6, name="claw")
            move(cl, loc=(0, 0, r * 1.0))
            dd2 = (p2 - p1).normalized() + Vector((0, 0, -0.5))
            orient_ob(cl, tuple(p2 - (p2 - p1).normalized() * r * 0.3), tuple(dd2))
            parts.append(cl)
    return parts


def eye(center, r, glow="glow_amber", lid=None, look=(0, -1, 0), socket=None):
    """Glowing eye ball (+ optional lid ring)."""
    parts = [sphere(r, loc=center, color=glow, segs=12, rings=8, name="eye")]
    if lid:
        t = torus(r * 1.02, r * 0.28, color=lid, seg=14, seg2=6, name="lid")
        orient_ob(t, (0, 0, 0), look)
        move(t, loc=center)
        parts.append(t)
    return parts


def bolts_on(points, r=0.05, h=0.08, color="steel", normal=(0, 0, 1)):
    out = []
    for p in points:
        b = cyl(r, h, color=color, segs=6, name="bolt")
        orient_ob(b, p, normal)
        out.append(b)
    return out


def chain_links(p0, p1, link=0.18, wire=0.035, color="steel_dark", sag=0.0):
    """Chain of alternating links between two points (sag lowers the middle)."""
    a, b = Vector(p0), Vector(p1)
    L = (b - a).length
    n = max(2, int(L / (link * 1.6)))
    out = []
    for i in range(n + 1):
        t = i / n
        p = a.lerp(b, t) + Vector((0, 0, -sag * 4 * t * (1 - t)))
        tn = (b - a).normalized()
        if sag:
            dz = -sag * 4 * (1 - 2 * t)
            tn = ((b - a) + Vector((0, 0, dz * L / max(L, 1e-6)))).normalized()
        tr = torus(link * 0.5, wire, color=color, seg=10, seg2=5, scale=(1.0, 0.6, 1.0), name="link")
        # torus in XY with major axis along X: align X with tn, alternate 90 deg roll
        q = Vector((1, 0, 0)).rotation_difference(tn)
        M = q.to_matrix().to_4x4() @ Matrix.Rotation(math.radians(90 * (i % 2)), 4, 'X')
        tr.data.transform(M)
        move(tr, loc=tuple(p))
        out.append(tr)
    return out


# ------------------------------------------------------------------------------------------------
# Export wrapper with fast shape preview
# ------------------------------------------------------------------------------------------------
def _workbench_views(objs, name, cat):
    scn = bpy.context.scene
    scn.render.engine = 'BLENDER_WORKBENCH'
    sh = scn.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'MATERIAL'
    sh.show_cavity = True
    sh.cavity_type = 'BOTH'
    sh.show_shadows = False
    scn.render.resolution_x = 360
    scn.render.resolution_y = 360
    for o in objs:
        for m in o.data.materials:
            if m and K.is_glow(m.get("ak_color", "")):
                m.diffuse_color = (1.0, 0.85, 0.3, 1)
        if o.data.polygons:
            o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    mn, mxx = K.bounds(objs)
    c = (mn + mxx) / 2
    rad = max((mxx - mn).length / 2, 0.05)
    imgs = []
    out_dir = os.path.join(SCRATCH, "shape", cat.replace("/", "_"))
    os.makedirs(out_dir, exist_ok=True)
    for k, view in enumerate([(1.0, -1.3, 0.6), (0.0, -1.0, 0.12), (1.0, 0.0, 0.1), (-0.8, 1.0, 0.5)]):
        cd = bpy.data.cameras.new("C")
        cd.lens = 50
        fov = 2 * math.atan(18 / 50)
        dist = rad / math.sin(fov / 2) * 1.02
        cd.clip_end = dist * 10
        cam = bpy.data.objects.new("C", cd)
        scn.collection.objects.link(cam)
        d = Vector(view).normalized()
        cam.location = c + d * dist
        cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
        scn.camera = cam
        p = os.path.join(out_dir, f"{name}_{k}.png")
        scn.render.filepath = p
        bpy.ops.render.render(write_still=True)
        imgs.append(p)
        bpy.data.objects.remove(cam, do_unlink=True)
    tris = 0
    agg = {}
    for o in objs:
        t = sum(len(pp.vertices) - 2 for pp in o.data.polygons)
        tris += t
        k = o.name.split(".")[0]
        agg[k] = agg.get(k, 0) + t
    top = sorted(agg.items(), key=lambda kv: -kv[1])[:8]
    print(f"[AK] SHAPE {name} top: " + ", ".join(f"{k}={v}" for k, v in top))
    print(f"[AK] SHAPE {name}: {tris} tris (pre-bevel), size {[round(x, 2) for x in (mxx - mn)]}")


def export(parts, name, cat, rig=None, roblox="", notes="", origin="bottom", tex=None, view=None):
    parts = [o for o in parts if o is not None]
    # small hard parts don't need the auto-bevel (it nearly doubles triangles on detailed bosses)
    mn, mxx = K.bounds(parts)
    thr = max(mxx - mn) * 0.045
    for o in parts:
        if o.get("ak_hard") and not o.get("ak_nobevel") and max(o.dimensions) < thr:
            o["ak_nobevel"] = True
    if os.environ.get("MA_SHAPE"):
        for o in parts:
            if o.modifiers:
                K.apply_modifiers(o)
        _workbench_views(parts, name, cat)
        return
    return K.export_asset(parts, name, cat, origin=origin, rig=rig, roblox=roblox, notes=notes, tex=tex, view=view)


def count_tris(parts):
    return sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in parts if o is not None)


def torn_outline(w, h, seed=0, jag=0.08, n=5):
    """Rectangle outline with torn (jagged) edges, centred at origin."""
    rnd = random.Random(seed)
    pts = []
    corners = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    for i in range(4):
        a, b = corners[i], corners[(i + 1) % 4]
        for k in range(n):
            t = k / n
            x = a[0] + (b[0] - a[0]) * t
            y = a[1] + (b[1] - a[1]) * t
            if k > 0:
                ex, ey = -(b[1] - a[1]), (b[0] - a[0])
                L = math.hypot(ex, ey) or 1
                j = rnd.uniform(-jag, jag) * min(w, h)
                x += ex / L * j
                y += ey / L * j
            pts.append((x, y))
    return pts


def pages_on(src, count, size, colors, seed=0, region=None, lift=0.02, thick=0.012, curl=25.0, jag=0.12):
    """Papier-mache: torn paper pages stuck onto the surface of src (normals outward)."""
    rnd = random.Random(seed)
    co, nr = _co_nrm(src)
    idx = list(range(len(co)))
    if region:
        idx = [i for i in idx if region(*co[i])]
    out = []
    if not idx:
        return out
    for k in range(count):
        i = rnd.choice(idx)
        p, n = Vector(co[i]), Vector(nr[i]).normalized()
        w = size * rnd.uniform(0.7, 1.3)
        h = size * rnd.uniform(0.9, 1.6)
        cv = rnd.uniform(-curl, curl) / 90.0 * h * 0.4
        sl = torn_sheet(w, h, rnd.choice(colors), seed=seed * 100 + k, jag=jag, nx=3, ny=4, by=cv, thick=thick,
                        name="page")
        move(sl, rot=(0, 0, rnd.uniform(0, 360)))
        q = Vector((0, 0, 1)).rotation_difference(n)
        sl.data.transform(q.to_matrix().to_4x4())
        move(sl, loc=tuple(p + n * lift))
        sl["ak_hard"] = False
        out.append(sl)
    return out


def smear(center, normal, up, length, width, color="ma_ink_wet", angle=0.0, thick=0.02, blobs=4, taper=0.35):
    """Flat smear on a surface (thumb dragged through wet ink): overlapping flattened blobs along a direction."""
    n = Vector(normal).normalized()
    u = Vector(up)
    u = (u - n * u.dot(n)).normalized()
    u = Matrix.Rotation(math.radians(angle), 3, n) @ u
    r = n.cross(u)
    M = Matrix(((r.x, u.x, n.x), (r.y, u.y, n.y), (r.z, u.z, n.z))).to_4x4()
    out = []
    for k in range(blobs):
        t = k / max(blobs - 1, 1)
        w = width * (1 - t * (1 - taper))
        b = sphere(1.0, color=color, segs=14, rings=8, scale=(w / 2, length / blobs * 0.9, thick), name="smear")
        b.data.transform(Matrix.Translation(Vector((0, -length * (t - 0.5), 0))))
        b.data.transform(M)
        move(b, loc=center)
        out.append(b)
    return out


def torn_sheet(w, h, color, seed=0, jag=0.12, nx=6, ny=8, bx=0.0, by=0.0, thick=0.02, name="tsheet"):
    """Grid sheet in local XY (centred), boundary torn by pulling edge verts inward randomly, curved by
    z = bx*(2x/w)^2 + by*(2y/h)^2, solidified. Clean quads (bends well)."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    g = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            u, v = i / nx - 0.5, j / ny - 0.5
            x, y = u * w, v * h
            if i in (0, nx) or j in (0, ny):
                k = rnd.uniform(0, jag) * min(w, h)
                x -= math.copysign(k, u) if i in (0, nx) else 0
                y -= math.copysign(k, v) if j in (0, ny) else 0
            z = bx * (2 * u) ** 2 + by * (2 * v) ** 2
            row.append(bm.verts.new((x, y, z)))
        g.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    K.set_color(ob, color)
    if thick:
        solidify(ob, thick)
    ob["ak_hard"] = False
    ob["ak_nobevel"] = True
    return ob


def decal(src, center, normal, up, length, width, color="ma_ink_wet", angle=0.0, offset=0.012, thick=0.01,
          taper=0.4, depth=0.25, name="decal"):
    """Surface-conforming decal shell cut from src: an ellipse/teardrop (wide at the 'up' end) on the surface."""
    n = Vector(normal).normalized()
    u = Vector(up)
    u = (u - n * u.dot(n)).normalized()
    u = Matrix.Rotation(math.radians(angle), 3, n) @ u
    r = n.cross(u)
    c = Vector(center)

    def keep(x, y, z):
        d = Vector((x, y, z)) - c
        if d.dot(n) < -depth:
            return False
        uu = d.dot(u) / (length / 2)
        if abs(uu) > 1:
            return False
        wloc = width / 2 * (taper + (1 - taper) * (uu + 1) / 2)
        return (d.dot(r) / wloc) ** 2 + uu ** 2 * 0.3 < 1
    return garment(src, keep, color, offset=offset, thick=thick, noise=0.0, name=name)


def resample(pts, n):
    """resample a polyline to n points evenly by length"""
    P = [Vector(p) for p in pts]
    L = [0.0]
    for a, b in zip(P[:-1], P[1:]):
        L.append(L[-1] + (b - a).length)
    tot = L[-1] or 1.0
    out = []
    for i in range(n):
        t = tot * i / (n - 1)
        k = 0
        while k < len(L) - 2 and L[k + 1] < t:
            k += 1
        seg = (L[k + 1] - L[k]) or 1.0
        out.append(P[k].lerp(P[k + 1], (t - L[k]) / seg))
    return out


def membrane(rays, color, n=8, m=5, sag=0.25, thick=0.03, name="membrane", billow=0.0, normal_hint=(0, 0, 1)):
    """Wing / web membrane between consecutive rays (each a polyline root->tip). The free edge between two
    tips is scalloped toward the roots by `sag` (fraction); billow pushes the middle along normal_hint."""
    bm = bmesh.new()
    R = [resample(r, n) for r in rays]
    nh = Vector(normal_hint)
    for a, b in zip(R[:-1], R[1:]):
        grid = []
        for i in range(n):
            u = i / (n - 1)
            row = []
            for j in range(m + 1):
                v = j / m
                p = a[i].lerp(b[i], v)
                root = a[0].lerp(b[0], v)
                p = p.lerp(root, sag * math.sin(math.pi * v) * u ** 2)
                p += nh * billow * math.sin(math.pi * v) * math.sin(math.pi * u * 0.9)
                row.append(bm.verts.new(p))
            grid.append(row)
        for i in range(n - 1):
            for j in range(m):
                bm.faces.new((grid[i][j], grid[i][j + 1], grid[i + 1][j + 1], grid[i + 1][j]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    K.set_color(ob, color)
    if thick:
        solidify(ob, thick)
    ob["ak_hard"] = False
    return ob


def auto_parts(rig, parts, skip=()):
    """Bind every rigid part (not in skip, not already bound) to the bone segment nearest its centre."""
    bound = set(id(p) for b in rig for p in b["parts"])
    skipped = set(id(p) for p in skip)
    for o in parts:
        if id(o) in bound or id(o) in skipped:
            continue
        co, _ = _co_nrm(o)
        c = co.mean(axis=0) if len(co) else np.zeros(3)
        best, bd = None, 1e18
        for b in rig:
            a, bb = np.array(b["head"]), np.array(b["tail"])
            ab = bb - a
            t = np.clip(((c - a) @ ab) / max(float(ab @ ab), 1e-9), 0, 1)
            d = np.linalg.norm(c - (a + t * ab))
            if d < bd:
                best, bd = b, d
        best["parts"].append(o)
    return rig


def hit(ob, origin, direction, dist=50.0):
    """Ray-cast onto an object's mesh (world == local here). Returns (location, normal) or (None, None)."""
    ok, loc, nrm, _ = ob.ray_cast(Vector(origin), Vector(direction).normalized(), distance=dist)
    if not ok:
        return None, None
    return loc, nrm


def surface_line(ob, pts, direction=(0, -1, 0), back=3.0, dist=60.0):
    """Project points onto ob along `direction` (rays start `back` studs before each point)."""
    d = Vector(direction).normalized()
    bpy.context.view_layer.update()
    out = []
    for p in pts:
        loc, n = hit(ob, Vector(p) - d * back, d, dist)
        if loc is not None:
            out.append((loc, n))
    return out


def ribbon(samples, widths, color, lift=0.02, thick=0.02, name="ribbon", side_hint=None):
    """Flat strip following surface samples [(loc, normal)], width per sample (ties, straps, lapels)."""
    bm = bmesh.new()
    rows = []
    n = len(samples)
    for i, (p, nr) in enumerate(samples):
        t = (samples[min(i + 1, n - 1)][0] - samples[max(i - 1, 0)][0])
        if t.length < 1e-6:
            t = Vector((0, 0, -1))
        t.normalize()
        side = t.cross(nr).normalized() if side_hint is None else Vector(side_hint)
        w = widths[i] if isinstance(widths, (list, tuple)) else widths
        c = p + nr * lift
        rows.append((bm.verts.new(c - side * w / 2), bm.verts.new(c + side * w / 2)))
    for a, b in zip(rows[:-1], rows[1:]):
        bm.faces.new((a[0], a[1], b[1], b[0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    K.set_color(ob, color)
    if thick:
        solidify(ob, thick)
    ob["ak_hard"] = False
    return ob


def helix_around(path, radius, turns, phase=0.0, n=60, smooth_n=4):
    """Points of a helix winding around a (smoothed) path."""
    P = resample(K.smooth_path(path, smooth_n), n)
    fr = K._frames([tuple(p) for p in P])
    out = []
    for i, (p, t, nn, b) in enumerate(fr):
        a = phase + 2 * math.pi * turns * i / (n - 1)
        r = radius(i / (n - 1)) if callable(radius) else radius
        out.append(tuple(p + (nn * math.cos(a) + b * math.sin(a)) * r))
    return out


# ------------------------------------------------------------------------------------------------
# Mechanical helpers (bosses, vehicles)
# ------------------------------------------------------------------------------------------------
def between(make, p0, p1, roll=0.0):
    """make(L) builds a part along local +Z centred at origin; orient it from p0 to p1."""
    a, b = Vector(p0), Vector(p1)
    L = (b - a).length
    ob = make(L)
    orient_ob(ob, tuple((a + b) / 2), tuple(b - a), roll=roll)
    return ob


def beam(p0, p1, w, h, color, bevel=0.06, roll=0.0):
    return between(lambda L: box((w, h, L), color=color, bevel=bevel, name="beam", segments=1), p0, p1, roll)


def piston(p0, p1, r, ext=0.55):
    """hydraulic ram: barrel from p0, chrome rod to p1"""
    a, b = Vector(p0), Vector(p1)
    m = a.lerp(b, ext)
    barrel = between(lambda L: cyl(r, L, color="steel_dark", segs=12, name="barrel"), tuple(a), tuple(m))
    rod = between(lambda L: cyl(r * 0.55, L, color="chrome", segs=10, name="rod"), tuple(m), tuple(b))
    cap = between(lambda L: cyl(r * 1.15, L, color="steel", segs=12, name="gland"), tuple(m - (m - a).normalized() * 0.15),
                  tuple(m + (b - a).normalized() * 0.05))
    eyes = []
    for p in (a, b):
        e = cyl(r * 0.9, r * 1.4, color="steel_dark", segs=10, name="pin")
        orient_ob(e, tuple(p), (1, 0, 0))
        eyes.append(e)
    return [barrel, rod, cap] + eyes


def wheel(center, r=1.55, w=1.0, axis=(1, 0, 0), rim="rust", tire="rubber", segs=18, hub=True, lugs=False):
    prof = [(0.0, -w / 2), (r * 0.72, -w / 2), (r * 0.95, -w * 0.44), (r, -w * 0.15), (r, w * 0.15), (r * 0.95, w * 0.44),
            (r * 0.72, w / 2), (0.0, w / 2)]
    t = lathe(prof, color=tire, segs=segs, name="tire")
    orient_ob(t, center, axis)
    parts = [t]
    if hub:
        rm = lathe([(0.0, -w * 0.53), (r * 0.5, -w * 0.53), (r * 0.62, -w * 0.45), (r * 0.62, w * 0.45),
                    (r * 0.5, w * 0.53), (0.0, w * 0.53)], color=rim, segs=16, name="rim")
        orient_ob(rm, center, axis)
        parts.append(rm)
        ax = Vector(axis).normalized()
        for k in range(6 if lugs else 0):
            a = 2 * math.pi * k / 6
            u = ax.orthogonal().normalized()
            v = ax.cross(u)
            p = Vector(center) + ax * w * 0.55 + (u * math.cos(a) + v * math.sin(a)) * r * 0.32
            n = cyl(0.07 * r, 0.12 * r, color="steel", segs=6, name="lugnut")
            orient_ob(n, tuple(p), tuple(ax))
            parts.append(n)
    return parts
