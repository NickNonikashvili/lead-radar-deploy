"""AFTERSKY wearables - shared helpers for wearables_head/chest/cloaks/handsfeet.py (not a batch itself).

Everything is built around the R15 reference body from CONVENTIONS.md (feet at z=0, facing -Y, character's
LEFT = +X). Garments are parametric surfaces (Surf) that hug that body; details (straps, seams, stitches,
buttons, rivets, buckles, patches) are placed ON those surfaces so nothing floats.

Env WR_FIT=1: instead of exporting, render each piece on the (never exported) R15 box body into
<scratchpad>/wr_fit/ to check the fit.
"""
import sys, os, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import bpy, bmesh
from mathutils import Vector, Matrix, noise as mnoise
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, smooth, add_noise, subdivide, bend, taper, move, dup, mirror, safe_name)

V = Vector
TAU = 2 * math.pi
SCRATCH = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad"
FIT = bool(os.environ.get("WR_FIT"))

# R15 attachment points (CONVENTIONS.md)
HAT = (0, 0, 5.2)
FACE = (0, -0.6, 4.6)
NECK = (0, 0, 4.0)
BODY_FRONT = (0, -0.5, 3.2)
BODY_BACK = (0, 0.5, 3.2)
HAND_L = (1.5, 0, 1.7)
FOOT_L = (0.5, 0, 0.0)

CAT_HEAD, CAT_CHEST, CAT_CLOAK = "Wearables/Head", "Wearables/Chest", "Wearables/Cloaks"
CAT_HANDS, CAT_FEET = "Wearables/Hands", "Wearables/Feet"

# ------------------------------------------------------------------------------------------------
# Materials (group prefix wr_)
# ------------------------------------------------------------------------------------------------
D = K.define_material
D("wr_fitbody", "plastic", "5d7390")
D("wr_whitegold", "metal", "e6dcb4", rough=0.18, tarnish=0.04, wear=0.12, dirt=0.12)
D("wr_whitegold_deep", "metal", "c8b47e", rough=0.26, tarnish=0.08, dirt=0.18)
D("wr_celest_silk", "fabric", "e9e3d2", weave=0.012, rough=0.62)
D("wr_celest_navy", "fabric", "1a2036", weave=0.012, rough=0.7)
D("wr_night_wool", "fabric", "1b1f2c", weave=0.02, coarse=0.3)
D("wr_hardhat", "plastic", "c9952a", rough=0.38)
D("wr_cone_band", "plastic", "d9d9d2", rough=0.25)
D("wr_reflective", "plastic", "c9cdc6", rough=0.3)
D("wr_hivis", "fabric", "b5c92f", weave=0.02, rough=0.82)
D("wr_mesh_hivis", "fabric", "a9bb2c", weave=0.04, coarse=0.6, rough=0.9)
D("wr_neoprene", "rubber", "1b1d21")
D("wr_neoprene_teal", "rubber", "2a4750")
D("wr_oilskin", "fabric", "a5832c", weave=0.012, rough=0.4)
D("wr_oilskin_dark", "fabric", "6e5520", weave=0.012, rough=0.45)
D("wr_clearglass", "glass", "a8cdd8", rough=0.03)
D("wr_porcelain", "enamel", "e5e0d4")
D("wr_lacquer_red", "enamel", "8c2a20")
D("wr_lacquer_black", "enamel", "18171c")
D("wr_pumpkin", "wax", "b25d27")
D("wr_pumpkin_dark", "wax", "7a3a16")
D("wr_felt_black", "fabric", "1d1c21", weave=0.01, rough=0.95)
D("wr_felt_navy", "fabric", "1e2534", weave=0.01, rough=0.93)
D("wr_witch_felt", "fabric", "26232a", weave=0.012, coarse=0.5, rough=0.95)
D("wr_lamp_wool", "fabric", "3d3127", weave=0.02, coarse=0.4)
D("wr_lamp_wool_dark", "fabric", "2a231d", weave=0.02, coarse=0.4)
D("wr_wool_grey", "fabric", "55524d", weave=0.025, coarse=0.6)
D("wr_silk_sand", "fabric", "cdb890", weave=0.008, rough=0.48)
D("wr_silk_rose", "fabric", "a7826e", weave=0.008, rough=0.5)
D("wr_suede", "leather", "7d5f44")
D("wr_leather_black", "leather", "201c1a")
D("wr_leather_brown", "leather", "5a3a22")
D("wr_leather_tan", "leather", "8a6440")
D("wr_leather_red", "leather", "5a2621")
D("wr_gargoyle", "stone", "6e6a66")
D("wr_gargoyle_dark", "stone", "4a4744")
D("wr_ashshell", "chitin", "807870")
D("wr_myth_olive", "painted", "4b5141", rust=0.25)
D("wr_myth_steel", "metal", "3b4046", rough=0.38)
D("wr_frost_steel", "metal", "8a99a6", rough=0.3, tarnish=0.1)
D("wr_choir_cloth", "fabric", "5e2f23", weave=0.02, coarse=0.4)
D("wr_choir_dark", "fabric", "2e1b16", weave=0.02, coarse=0.4)
D("wr_redhood", "fabric", "932a22", weave=0.02, coarse=0.2)
D("wr_redhood_dark", "fabric", "5e1a16", weave=0.02, coarse=0.2)
D("wr_aurora_fur", "fur", "c9dbd6")
D("wr_aurora_fur_dark", "fur", "7d948f")
D("wr_moth_wing", "feather", "a18f70")
D("wr_moth_dark", "feather", "4b3f33")
D("wr_skyray", "skin", "4c5b6b")
D("wr_skyray_belly", "skin", "aab5ba")
D("wr_starless", "fabric", "0d0d11", weave=0.015, rough=0.95)
D("wr_canvas_work", "fabric", "8a7a5a", weave=0.03, coarse=0.6)
D("wr_knit", "fabric", "4f4b45", weave=0.05, coarse=1.0)
D("wr_knit_dark", "fabric", "2e2c2a", weave=0.05, coarse=1.0)
D("wr_sneaker", "fabric", "b7b2a3", weave=0.02, coarse=0.3)
D("wr_sneaker_red", "fabric", "7a2e28", weave=0.02, coarse=0.3)
D("wr_sole_white", "rubber", "cdc6b4")
D("wr_wellie", "rubber", "3a4a34")
D("wr_paper_crown", "paper", "dcd1b5", ink=0.55)
D("wr_station_wool", "fabric", "1e2430", weave=0.015, rough=0.9)
D("wr_gold_braid", "metal", "c29a45", rough=0.42, tarnish=0.35)
D("wr_mirror_gold", "metal", "d6c48e", rough=0.05, wear=0.02, dirt=0.1)
D("wr_char_leather", "leather", "211b18")
D("wr_char_metal", "metal", "35302d", rough=0.7, rust=0.25)
D("wr_ice_steel", "metal", "6f7f8c", rough=0.32, rust=0.1)
D("wr_tricorn", "fabric", "1c1f29", weave=0.01, rough=0.94)
D("wr_sentinel", "enamel", "d5d1c4")
D("wr_bark_plate", "bark", "4d3d2e")
D("wr_wax_feather", "feather", "d3c8ae")
D("wr_wax", "wax", "e0c98e")
D("wr_patch_1", "fabric", "6b4a3a", weave=0.02, coarse=0.5)
D("wr_patch_2", "fabric", "4a5a4a", weave=0.02, coarse=0.5)
D("wr_patch_3", "fabric", "8a7a5a", weave=0.03, coarse=0.8)
D("wr_patch_4", "fabric", "3a4560", weave=0.02, coarse=0.4)
D("wr_patch_5", "fabric", "7a6a50", weave=0.02, coarse=0.7)
D("wr_patch_6", "fabric", "5a3040", weave=0.02, coarse=0.4)
D("wr_ash_cloth", "fabric", "6f6c68", weave=0.03, coarse=0.8)
D("wr_ash_cloth_dark", "fabric", "4a4846", weave=0.03, coarse=0.8)
D("wr_snow_silk", "fabric", "dfe6ea", weave=0.01, rough=0.6)
D("wr_snow_blue", "fabric", "8fa6b8", weave=0.01, rough=0.6)
D("wr_rider_cloth", "fabric", "17161a", weave=0.02, coarse=0.6)
D("wr_rider_lining", "fabric", "5a2018", weave=0.012, rough=0.6)
D("wr_rope", "fabric", "8c7a58", weave=0.04, coarse=1.0)
D("wr_crabqueen", "chitin", "7c3b2c")
D("wr_barnacle", "bone", "b9b0a0")
D("wr_copper_wire", "metal", "b4683a", rough=0.3, tarnish=0.4)
D("wr_insulator", "glass", "6a9a8a", rough=0.08)
D("wr_sealwax", "wax", "7a2a22")
D("wr_pumpkin_stem", "bark", "5e5a3c")
D("wr_kelp_bladder", "plant", "5a5230")
D("wr_rubber_red", "rubber", "7a2a24")
D("leather_brown_alt", "leather", "4e3420")
D("wr_galv", "metal", "8e9599", rough=0.42, tarnish=0.25, rust=0.12)
D("wr_ghost_pale", "enamel", "cfd6d8")
D("wr_lapis", "enamel", "23407a")
D("wr_bark_twig", "bark", "5a4632")
D("wr_obsidian_iron", "metal", "26242a", rough=0.5, rust=0.1)


# ------------------------------------------------------------------------------------------------
# math helpers
# ------------------------------------------------------------------------------------------------
def clamp(x, lo=0.0, hi=1.0):
    return lo if x < lo else hi if x > hi else x


def lerp(a, b, t):
    return a + (b - a) * t


def sstep(e0, e1, x):
    t = clamp((x - e0) / (e1 - e0)) if e1 != e0 else (1.0 if x >= e1 else 0.0)
    return t * t * (3 - 2 * t)


def spow(x, p):
    return math.copysign(abs(x) ** p, x)


def nz(x, y=0.0, z=0.0, seed=0):
    """Smooth noise in [-1, 1]."""
    return mnoise.noise(V((x + seed * 1.37, y + seed * 2.11, z + seed * 0.53)))


def curve(points):
    """Catmull-Rom curve through points (tuples) -> f(t) for t in [0,1] (uniform per segment)."""
    P = [V(p) if len(p) == 3 else V((p[0], p[1], 0.0)) for p in points]
    n = len(P) - 1

    def f(t):
        t = clamp(t) * n
        i = min(int(t), n - 1)
        s = t - i
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n)]
        s2, s3 = s * s, s * s * s
        return 0.5 * ((2 * p1) + (-p0 + p2) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s2 + (-p0 + 3 * p1 - 3 * p2 + p3) * s3)
    return f


def sel(t, hx, hyf, hyb, n=4.0):
    """Superellipse ring offsets, polar-angle parametrised (even spread on flat faces).
    t in [0,1): 0 = front (-Y), 0.25 = +X (character's left), 0.5 = back (+Y), 0.75 = -X."""
    a = t * TAU
    s, c = math.sin(a), math.cos(a)
    hy = hyf if c > 0 else hyb
    r = 1.0 / ((abs(s) / hx) ** n + (abs(c) / hy) ** n) ** (1.0 / n)
    return r * s, -r * c


def loop_loft(rings, color, name="loft", hard=True, close_loop=True):
    """Connect closed rings (equal vertex counts) in sequence. close_loop joins the last ring back to the
    first, giving a closed torus-like solid (a cross-section swept around a hole: cone bases, brims)."""
    bm = bmesh.new()
    R = [[bm.verts.new(V(p)) for p in r] for r in rings]
    n = len(R[0])
    pairs = list(zip(R[:-1], R[1:])) + ([(R[-1], R[0])] if close_loop else [])
    for a, b in pairs:
        for k in range(n):
            k2 = (k + 1) % n
            bm.faces.new((a[k], a[k2], b[k2], b[k]))
    if not close_loop:
        bm.faces.new(list(reversed(R[0])))
        bm.faces.new(R[-1])
    return _finish(bm, name, color, hard)


def frame(n, hint=(0, 0, 1)):
    z = V(n).normalized()
    h = V(hint)
    x = h - z * h.dot(z)
    if x.length < 1e-6:
        x = z.orthogonal()
    x.normalize()
    return x, z.cross(x), z


def place(ob, pos, n, hint=(0, 0, 1)):
    """ob modelled at the origin with local +Z = surface normal and local +X along `hint`."""
    x, y, z = frame(n, hint)
    M = Matrix.Identity(4)
    for r in range(3):
        M[r][0], M[r][1], M[r][2], M[r][3] = x[r], y[r], z[r], pos[r]
    ob.data.transform(M)
    ob.data.update()
    return ob


def warp(ob, fn):
    """Per-vertex deformation fn(Vector) -> Vector (world coords baked in mesh)."""
    for v in ob.data.vertices:
        v.co = V(fn(V(v.co)))
    ob.data.update()
    return ob


def flat(lst):
    out = []
    for x in lst:
        if isinstance(x, (list, tuple)):
            out += flat(x)
        elif x is not None:
            out.append(x)
    return out


def _finish(bm, name, color, hard=True):
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), recalc=True, hard=hard)


# ------------------------------------------------------------------------------------------------
# Solid grids and parametric surfaces
# ------------------------------------------------------------------------------------------------
def solid_grid(inn, out, closed, color, name="shell", hard=True, eps=1e-5):
    """inn/out: rows (v) of points (u). Builds a closed solid between the two surfaces."""
    bm = bmesh.new()

    def mkrow(row):
        if max((p - row[0]).length for p in row) < eps:
            v = bm.verts.new(row[0])
            return [v] * len(row), True
        return [bm.verts.new(p) for p in row], False
    I = [mkrow(r) for r in inn]
    O = [mkrow(r) for r in out]
    n = len(inn[0])
    cols = range(n) if closed else range(n - 1)

    def face(*vs):
        q = []
        for x in vs:
            if x not in q:
                q.append(x)
        if len(q) >= 3:
            try:
                bm.faces.new(q)
            except ValueError:
                pass
    for j in range(len(inn) - 1):
        for k in cols:
            k2 = (k + 1) % n
            face(O[j][0][k], O[j][0][k2], O[j + 1][0][k2], O[j + 1][0][k])
            face(I[j][0][k], I[j + 1][0][k], I[j + 1][0][k2], I[j][0][k2])
    for j in (0, len(inn) - 1):
        if I[j][1] and O[j][1]:
            continue
        for k in cols:
            k2 = (k + 1) % n
            face(I[j][0][k], I[j][0][k2], O[j][0][k2], O[j][0][k])
    if not closed:
        for k in (0, n - 1):
            for j in range(len(inn) - 1):
                face(I[j][0][k], I[j + 1][0][k], O[j + 1][0][k], O[j][0][k])
    return _finish(bm, name, color, hard)


class Surf:
    """Parametric garment surface. P(u, v) -> inner point (just outside the body).
    closed_u: P is periodic in u. fold(u, v) >= 0 pushes the surface outward (folds, wrinkles).
    Normals point away from the body (auto-detected from the centroid unless sign is given)."""

    def __init__(self, P, closed_u=True, fold=None, thick=0.05, sign=None):
        self.P, self.closed, self.fold, self.thick = P, closed_u, fold, thick
        self.sign = 1.0
        if sign is None:
            S = [(i / 10.0, 0.08 + 0.84 * j / 6.0) for i in range(10) for j in range(7)]
            cen = sum((V(P(u, v)) for u, v in S), V()) / len(S)
            tot = sum(self._n(u, v).dot(V(P(u, v)) - cen) for u, v in S)
            self.sign = 1.0 if tot >= 0 else -1.0
        else:
            self.sign = sign

    def _n(self, u, v):
        e = 1e-3
        for dv in (0.0, 0.01, -0.01, 0.03, -0.03, 0.06, -0.06):
            vv = clamp(v + dv)
            if self.closed:
                a = V(self.P(u + e, vv)) - V(self.P(u - e, vv))
            else:
                a = V(self.P(min(u + e, 1.0), vv)) - V(self.P(max(u - e, 0.0), vv))
            b = V(self.P(u, min(vv + e, 1.0))) - V(self.P(u, max(vv - e, 0.0)))
            n = a.cross(b)
            if n.length > 1e-12:
                return n.normalized()
        return V((0, 0, 1))

    def n(self, u, v):
        return self._n(u, v) * self.sign

    def inner(self, u, v):
        n = self.n(u, v)
        p = V(self.P(u, v))
        if self.fold:
            p = p + n * self.fold(u, v)
        return p, n

    def at(self, u, v, off=0.0):
        """Point on the OUTER face (+off) and its normal."""
        p, n = self.inner(u, v)
        return p + n * (self.thick + off), n

    def build(self, nu, nv, color, name="shell", hard=True, u0=0.0, u1=1.0, v0=0.0, v1=1.0, thick=None, off=0.0,
              bevel=None):
        th = self.thick if thick is None else thick
        closed = self.closed and u0 == 0.0 and u1 == 1.0
        us = [u0 + (u1 - u0) * i / nu for i in range(nu if closed else nu + 1)]
        vs = [v0 + (v1 - v0) * j / nv for j in range(nv + 1)]
        inn, out = [], []
        for v in vs:
            ri, ro = [], []
            for u in us:
                p, n = self.inner(u, v)
                p = p + n * off
                ri.append(p)
                ro.append(p + n * th)
            inn.append(ri)
            out.append(ro)
        ob = solid_grid(inn, out, closed, color, name, hard)
        if bevel is False or (bevel is None and (th < 0.03 or nu * nv >= 300)):
            ob["ak_nobevel"] = True
        return ob


def patch(surf, u0, u1, v0, v1, thick, color, off=0.0, nu=6, nv=6, shape=None, name="patch", hard=True, lift=None):
    """A panel/plate/pocket hugging `surf` over a (u, v) window (or shape(a, b) -> (u, v)).
    lift(a, b) adds extra offset (domed plates)."""
    inn, out = [], []
    for j in range(nv + 1):
        b = j / nv
        ri, ro = [], []
        for i in range(nu + 1):
            a = i / nu
            u, v = shape(a, b) if shape else (lerp(u0, u1, a), lerp(v0, v1, b))
            p, n = surf.at(u, v, off + (lift(a, b) if lift else 0.0))
            ri.append(p)
            ro.append(p + n * thick)
        inn.append(ri)
        out.append(ro)
    ob = solid_grid(inn, out, False, color, name, hard)
    if thick < 0.03:
        ob["ak_nobevel"] = True
    return ob


def ribbon(pts, nrms, width, thick, color, name="strap", closed=False, hard=True):
    """Flat strap: base on the path, rising `thick` along nrms, `width` across. width may be a list."""
    pts = [V(p) for p in pts]
    nrms = [V(n).normalized() for n in nrms]
    N = len(pts)
    ws = width if isinstance(width, (list, tuple)) else [width] * N
    bm = bmesh.new()
    rings = []
    for i in range(N):
        if closed:
            t = pts[(i + 1) % N] - pts[(i - 1) % N]
        else:
            t = pts[min(i + 1, N - 1)] - pts[max(i - 1, 0)]
        n = nrms[i]
        w = n.cross(t)
        if w.length < 1e-9:
            w = n.orthogonal()
        w.normalize()
        p, hw = pts[i], ws[i] / 2
        ring = [p - w * hw, p + w * hw, p + w * hw + n * thick, p - w * hw + n * thick]
        rings.append([bm.verts.new(c) for c in ring])
    for i in (range(N) if closed else range(N - 1)):
        a, b = rings[i], rings[(i + 1) % N]
        for k in range(4):
            k2 = (k + 1) % 4
            bm.faces.new((a[k], a[k2], b[k2], b[k]))
    if not closed:
        bm.faces.new(list(reversed(rings[0])))
        bm.faces.new(rings[-1])
    ob = _finish(bm, name, color, hard)
    if thick < 0.025:
        ob["ak_nobevel"] = True
    return ob


def uv_line(surf, uvs, samples=24, off=0.0, smooth_path=True):
    """Sample a polyline given in (u, v) on the surface -> (points, normals) on the outer face."""
    if len(uvs) >= 3 and smooth_path:
        f = curve([(u, v, 0) for u, v in uvs])
        prm = [f(i / samples) for i in range(samples + 1)]
        uvl = [(p.x, p.y) for p in prm]
    else:
        uvl = []
        segs = len(uvs) - 1
        per = max(1, samples // segs)
        for s in range(segs):
            (ua, va), (ub, vb) = uvs[s], uvs[s + 1]
            for i in range(per):
                t = i / per
                uvl.append((lerp(ua, ub, t), lerp(va, vb, t)))
        uvl.append(uvs[-1])
    P, N = [], []
    for u, v in uvl:
        p, n = surf.at(u, v, off)
        P.append(p)
        N.append(n)
    return P, N


def strap_on(surf, uvs, width, thick, color, samples=24, off=0.004, name="strap", closed=False):
    P, N = uv_line(surf, uvs, samples, off)
    if closed:
        P, N = P[:-1], N[:-1]
    return ribbon(P, N, width, thick, color, name, closed=closed)


def welt_on(surf, uvs, r=0.014, color=None, samples=24, off=0.0, name="seam"):
    """Raised seam welt (thin half-buried tube) along a uv path."""
    P, N = uv_line(surf, uvs, samples, off + r * 0.25)
    return tube([tuple(p) for p in P], r, color=color or "leather_dark", segs=6, name=name)


def dashes(pts, nrms, length=0.05, gap=0.035, width=0.014, height=0.012, color="cloth_white", name="stitch"):
    """Stitch dashes along a path (one mesh)."""
    pts = [V(p) for p in pts]
    nrms = [V(n) for n in nrms]
    L = [0.0]
    for a, b in zip(pts[:-1], pts[1:]):
        L.append(L[-1] + (b - a).length)
    tot = L[-1]
    bm = bmesh.new()
    s = gap * 0.5
    k = 0

    def sample(d):
        while k_idx[0] < len(L) - 2 and L[k_idx[0] + 1] < d:
            k_idx[0] += 1
        i = k_idx[0]
        seg = max(L[i + 1] - L[i], 1e-9)
        t = (d - L[i]) / seg
        return pts[i].lerp(pts[i + 1], t), nrms[i].lerp(nrms[i + 1], t).normalized(), (pts[i + 1] - pts[i]).normalized()
    k_idx = [0]
    while s + length <= tot:
        p0, n0, t0 = sample(s)
        p1, n1, t1 = sample(s + length)
        w = n0.cross(t0)
        if w.length < 1e-9:
            w = n0.orthogonal()
        w = w.normalized() * width / 2
        vs = []
        for p, n in ((p0, n0), (p1, n1)):
            for c in (-w, w):
                vs.append(bm.verts.new(p + c - n * height * 0.3))
                vs.append(bm.verts.new(p + c + n * height))
        a0, a1, b0, b1, c0, c1, d0, d1 = vs  # (p0,-w,lo),(p0,-w,hi),(p0,w,lo),(p0,w,hi),(p1,-w,lo),(p1,-w,hi),(p1,w,lo),(p1,w,hi)
        for f in ((a0, b0, b1, a1), (c0, c1, d1, d0), (a1, b1, d1, c1), (a0, c0, d0, b0), (a0, a1, c1, c0), (b0, d0, d1, b1)):
            bm.faces.new(f)
        s += length + gap
        k += 1
    if k == 0:
        bm.free()
        return None
    return _finish(bm, name, color, hard=False)


def stitch_on(surf, uvs, color="cloth_white", samples=40, off=0.0, **kw):
    P, N = uv_line(surf, uvs, samples, off)
    return dashes(P, N, color=color, **kw)


def cut(ob, cutters):
    """Boolean-difference one or more cutter objects out of ob (exact solver), then delete the cutters.
    Cutters get ob's material first so the cut walls match."""
    cutters = flat(cutters)
    if not cutters:
        return ob
    col = ob.get("ak_color", "ash")
    for c in cutters:
        K.set_color(c, col)
    cj = K.join(cutters, "cutter") if len(cutters) > 1 else cutters[0]
    m = ob.modifiers.new("cut", 'BOOLEAN')
    m.operation = 'DIFFERENCE'
    m.object = cj
    m.solver = 'EXACT'
    K.apply_modifiers(ob)
    K.delete(cj)
    return ob


def visor_P(r0=0.68, r1=1.08, a0=-0.16, a1=0.16, z0=5.02, droop=0.12, sy=1.1, cy=0.0, round_=0.12, up=0.0):
    """Cap visor / brim segment: u across (angle a0..a1 turns around the front), v from the band outward."""
    def P(u, v):
        a = lerp(a0, a1, u) * TAU
        s = 2 * u - 1
        rr = lerp(r0, r1 - round_ * s * s, v)
        return (rr * math.sin(a), cy - rr * math.cos(a) * sy, z0 - droop * v ** 1.4 + up * s * s * v)
    return P


# ------------------------------------------------------------------------------------------------
# Small hardware
# ------------------------------------------------------------------------------------------------
def rivet(pos, n, r=0.035, color="brass", segs=8):
    ob = sphere(r, segs=segs, rings=5, color=color, scale=(1, 1, 0.55))
    return place(ob, pos, n)


def button(pos, n, r=0.055, h=0.035, color="brass", segs=12, hint=(0, 0, 1)):
    ob = lathe([(0, -h * 0.3), (r, -h * 0.3), (r, h * 0.55), (r * 0.82, h), (r * 0.45, h * 0.8), (0, h * 0.78)],
               color=color, segs=segs)
    return place(ob, pos, n, hint)


def buckle(pos, n, along, w=0.2, l=0.16, bar=0.03, depth=0.03, color="steel"):
    """Rectangular strap buckle with prong. `along` = strap direction (local X)."""
    parts = [box((l, bar, depth), loc=(0, (w - bar) / 2, depth / 2), color=color),
             box((l, bar, depth), loc=(0, -(w - bar) / 2, depth / 2), color=color),
             box((bar, w, depth), loc=((l - bar) / 2, 0, depth / 2), color=color),
             box((bar, w, depth), loc=(-(l - bar) / 2, 0, depth / 2), color=color),
             box((l * 0.62, bar * 0.55, depth * 0.7), loc=(l * 0.15, 0, depth * 0.95), color=color)]
    for p in parts:
        place(p, pos, n, along)
    return parts


def grommet(pos, n, r=0.045, color="steel", hint=(0, 0, 1)):
    ob = torus(r, r * 0.32, color=color, seg=12, seg2=6)
    place(ob, pos, n, hint)
    return ob


def star_shape(r_out, r_in, points=5, rot=90.0):
    out = []
    for i in range(points * 2):
        a = math.radians(rot) + math.pi * i / points
        r = r_out if i % 2 == 0 else r_in
        out.append((math.cos(a) * r, math.sin(a) * r))
    return out


def star(pos, n, r=0.12, depth=0.04, color="glow_star", points=5, hint=(0, 0, 1), inner=0.42):
    """Faceted star badge facing along n."""
    bm = bmesh.new()
    pts = star_shape(r, r * inner, points)
    top = bm.verts.new((0, 0, depth))
    bot = bm.verts.new((0, 0, -depth * 0.3))
    ring = [bm.verts.new((x, y, 0)) for x, y in pts]
    m = len(ring)
    for i in range(m):
        bm.faces.new((ring[i], ring[(i + 1) % m], top))
        bm.faces.new((ring[(i + 1) % m], ring[i], bot))
    ob = _finish(bm, "star", color, hard=False)
    return place(ob, pos, n, hint)


def gem(pos, n, r=0.07, color="sapphire", segs=8, hint=(0, 0, 1)):
    """Cut gem (table + crown + pavilion) with a metal setting expected underneath."""
    ob = lathe([(0, -r * 0.55), (r, 0), (r * 0.62, r * 0.42), (0, r * 0.42)], color=color, segs=segs)
    ob["ak_nobevel"] = True
    return place(ob, pos, n, hint)


def setting(pos, n, r=0.09, h=0.04, color="gold", segs=12):
    ob = lathe([(0, 0), (r, 0), (r, h * 0.6), (r * 0.85, h), (r * 0.7, h), (0, h * 0.7)], color=color, segs=segs)
    return place(ob, pos, n)


# ------------------------------------------------------------------------------------------------
# Common garment surfaces
# ------------------------------------------------------------------------------------------------
def torso_P(z0=2.25, z_sh=3.98, hw=1.1, hd=0.6, nexp=6.0, flare=0.0, flare_y=None, neck=(0.68, 0.63), z_neck=4.12,
            v_sh=0.8, gap=None, chest=0.04, back_round=0.0, neck_front_drop=0.0):
    """Torso garment surface around the R15 UpperTorso (2 x 1 x 1.6, centre z=3.2).
    u around (0 = front), v from the hem (0) up the body to the shoulder line (v_sh), then over the
    shoulders to the neckline (1). gap(v) -> half-width (in u) of an open front, or None for closed."""
    fy = flare if flare_y is None else flare_y

    def P(u, v):
        g = gap(v) if gap else 0.0
        t = (g + (1 - 2 * g) * (u % 1.0)) if gap else u
        if v <= v_sh:
            k = v / v_sh
            z = lerp(z0, z_sh, k)
            fl = (1 - k) ** 2
            bz = math.exp(-((z - 3.45) / 0.35) ** 2)
            x, y = sel(t, hw + flare * fl, hd + fy * fl + chest * bz, hd + fy * fl + back_round * bz, nexp)
            return (x, y, z)
        w = (v - v_sh) / (1 - v_sh)
        ax, ay = sel(t, hw, hd, hd, nexp)
        a = t * TAU
        bx, by = neck[0] * math.sin(a), -neck[1] * math.cos(a)
        ww = 1 - (1 - w) ** 1.6
        x, y = lerp(ax, bx, ww), lerp(ay, by, ww)
        zn = z_neck - neck_front_drop * max(0.0, math.cos(a)) ** 3
        z = z_sh + (zn - z_sh) * (1 - (1 - w) ** 3)
        return (x, y, z)
    return P


def revolve_P(profile, sx=1.0, sy=1.0, cx=0.0, cy=0.0, warp_fn=None):
    """Surface of revolution about Z through (cx, cy). profile = [(r, z), ...] bottom/outer -> top/inner;
    Catmull-Rom smoothed. warp_fn(u, v, x, y, z) -> (x, y, z) for asymmetric shapes."""
    f = curve([(r, z, 0) for r, z in profile])

    def P(u, v):
        q = f(v)
        r, z = max(q.x, 0.0), q.y
        a = u * TAU
        x, y = cx + r * math.sin(a) * sx, cy - r * math.cos(a) * sy
        if warp_fn:
            return warp_fn(u, v, x, y, z)
        return (x, y, z)
    return P


def limb_P(prof, cx=0.0, cy=0.0, nexp=4.0):
    """Lofted superellipse rings. prof = [(hx, hyf, hyb, z, dy), ...] for v = 0..1 (Catmull-Rom).
    Rings centred on (cx, cy + dy). A ring of zero size closes the end (pole)."""
    fa = curve([(a, b, c) for a, b, c, _, _ in prof])
    fb = curve([(z, dy, 0) for _, _, _, z, dy in prof])

    def P(u, v):
        A, B = fa(v), fb(v)
        hx, hf, hb = max(A.x, 0.0), max(A.y, 0.0), max(A.z, 0.0)
        if min(hx, hf, hb) < 1e-5:
            return (cx, cy + B.y, B.x)
        x, y = sel(u, hx, hf, hb, nexp)
        return (cx + x, cy + B.y + y, B.x)
    return P


def digit(points, r, color, tip=True, segs=10, name="finger"):
    """Finger/toe tube with a rounded tip. r = float or list per point."""
    pts = [V(p) for p in points]
    rr = list(r) if isinstance(r, (list, tuple)) else [r] * len(pts)
    if tip:
        d = (pts[-1] - pts[-2]).normalized()
        e = rr[-1]
        pts += [pts[-1] + d * e * 0.55, pts[-1] + d * e * 0.9, pts[-1] + d * e]
        rr += [e * 0.84, e * 0.45, 0.0]
    return tube([tuple(p) for p in pts], rr, color=color, segs=segs, name=name, smooth=3)


def ring_band(r, z0, z1, thick, color, sx=1.0, sy=1.0, cx=0.0, cy=0.0, segs=40, name="band", flare=0.0):
    """Short thick cylindrical band (hat bands, cuffs, crown rings) open top and bottom."""
    P = revolve_P([(r, z0), (r + flare * 0.5, (z0 + z1) / 2), (r + flare, z1)], sx, sy, cx, cy)
    return Surf(P, True, thick=thick, sign=1.0).build(segs, 2, color, name)


def interp(xs, ys, x):
    """Smooth (cosine-eased) piecewise interpolation of ys over sorted xs."""
    if x <= xs[0]:
        return ys[0]
    for i in range(len(xs) - 1):
        if x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            t = 0.5 - 0.5 * math.cos(math.pi * t)
            return lerp(ys[i], ys[i + 1], t)
    return ys[-1]


def hood_P(profile=((1.08, 4.02), (0.86, 4.2), (0.8, 4.45), (0.8, 4.85), (0.74, 5.2), (0.56, 5.48), (0.0, 5.66)),
           gap_v=(0.0, 0.15, 0.35, 0.55, 0.7, 0.8, 1.0), gap_g=(0.03, 0.1, 0.155, 0.14, 0.07, 0.0, 0.0),
           ry_f=0.97, ry_b=1.14, ry_bot=(0.6, 0.6), cy=0.04, peak=0.0, droop=0.22, wob=0.02, seed=0):
    """Hood (up) around the R15 head: rings about the vertical axis, face opening cut at the front.
    u across (0 = left side of the face opening, around the back, 1 = right side), v from the shoulder
    capelet (0) to the crown (1). gap = half-width of the face opening in turns. The capelet ring is a
    superellipse that clears the torso box, drooping over the chest and back."""
    f = curve([(r, z, 0) for r, z in profile])

    def P(u, v):
        g = interp(gap_v, gap_g, v)
        t = g + (1 - 2 * g) * u
        q = f(v)
        r, z = max(q.x, 0.0), q.y
        k0 = sstep(0.0, 0.3, v)
        rf, rb = lerp(ry_bot[0], ry_f, k0), lerp(ry_bot[1], ry_b, k0)
        ne = lerp(6.0, 2.0, k0)
        if r < 1e-5:
            x, y = 0.0, 0.0
        else:
            x, y = sel(t, r, r * rf, r * rb, ne)
        c = math.cos(t * TAU)
        back = max(0.0, -c)
        y += peak * sstep(0.45, 0.95, v) * back ** 2
        z += peak * 0.5 * sstep(0.6, 1.0, v) * back ** 2
        z -= droop * (1 - sstep(0.0, 0.22, v)) * abs(c) ** 1.5
        k = 1 + wob * nz(x * 2.5, y * 2.5, z * 2.5, seed)
        return (x * k, cy + y * k, z)
    return P


# ------------------------------------------------------------------------------------------------
# Cloak drape (built with core.sheet: width=height=0, shape returns absolute coordinates)
# ------------------------------------------------------------------------------------------------
def cape_fn(length=3.0, w_top=1.12, flare=0.35, wrap=0.62, back=0.62, back_flare=0.35, folds=5, fold_amp=0.09,
            hem_rag=0.0, hem_curve=0.12, z_top=4.04, seed=0, collar_lift=0.06, side_drop=0.0, fold_phase=0.0,
            hem_point=0.0, flutter=0.02, w_bottom=None):
    """Draped cape hanging from the shoulders at the back. Returns f(u, v) -> absolute (x, y, z).
    u across (0 = character's right/-X ... 1 = left/+X), v from collar (0) to hem (1)."""
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, TAU) for _ in range(4)]

    def f(u, v):
        s = 2 * u - 1
        a = abs(s)
        # top edge: wraps from behind the neck over the shoulder tops
        x0 = s * w_top
        y0 = back - wrap * a ** 2.2
        z0 = z_top + collar_lift * (1 - s * s)
        # leave the shoulder going back/down
        k = sstep(0.0, 0.16, v)
        wb = w_top + flare * v ** 1.1 if w_bottom is None else lerp(w_top, w_bottom, v ** 1.1)
        x = s * lerp(w_top, wb, 1.0)
        yb = back + back_flare * v ** 1.4
        y = lerp(y0, yb, k)
        z = z0 - length * v - side_drop * a * v
        # vertical folds (outward only), deeper toward the hem
        A = fold_amp * sstep(0.02, 0.55, v) * (0.6 + 0.4 * v)
        fold = 0.5 - 0.5 * math.cos(TAU * folds * u + ph[0] + fold_phase + 0.6 * math.sin(TAU * u * 1.3 + ph[1]))
        y += A * fold + flutter * nz(u * 6, v * 4, 0, seed) * v
        x += A * 0.35 * math.sin(TAU * folds * u + ph[0]) * v
        # hem shape: curved up at the sides, optional point and rag
        z += hem_curve * a ** 2 * v ** 3
        z -= hem_point * (1 - a) ** 2 * v ** 4
        if hem_rag:
            z += hem_rag * (0.5 + 0.5 * nz(u * 9.0, 0.3, 0, seed + 7)) * v ** 6 * 1.0
            z += hem_rag * 0.6 * abs(math.sin(u * TAU * 7 + ph[2])) * v ** 8
        return (x, y, z)
    return f


def cape(fn, nx=28, ny=30, thick=0.05, color="cloth_red", name="cape", u0=0.0, u1=1.0, v0=0.0, v1=1.0):
    """Build the drape with core.sheet over a (u, v) window of fn."""
    def shape(uu, vv):
        return fn(lerp(u0, u1, uu), lerp(v0, v1, vv))
    return sheet(0.0, 0.0, nx=nx, ny=ny, shape=shape, thickness=thick, color=color, name=name)


def fn_normal(fn, u, v, ref=(0, 0.3, 3.2)):
    """Outward (away from ref point) normal of a drape function."""
    e = 1e-3
    a = V(fn(min(u + e, 1), v)) - V(fn(max(u - e, 0), v))
    b = V(fn(u, min(v + e, 1))) - V(fn(u, max(v - e, 0)))
    n = a.cross(b)
    if n.length < 1e-12:
        return V((0, 1, 0))
    n.normalize()
    if n.dot(V(fn(u, v)) - V(ref)) < 0:
        n = -n
    return n


def fn_surf(fn, thick, ref=(0, 0.3, 3.2)):
    """Wrap a drape function as a Surf (for placing details); outer face ~ thick/2 off the sheet mid."""
    p0 = V(fn(0.5, 0.5))
    s = Surf(fn, closed_u=False, thick=thick * 0.5, sign=1.0)
    n = s._n(0.5, 0.5)
    if n.dot(p0 - V(ref)) < 0:
        s.sign = -1.0
    return s


# ------------------------------------------------------------------------------------------------
# Fit test body + export
# ------------------------------------------------------------------------------------------------
def r15_body(region="all"):
    c = "wr_fitbody"
    b = []
    if region in ("all", "head", "upper"):
        b.append(lathe([(0, 4.0), (0.45, 4.0), (0.58, 4.06), (0.6, 4.2), (0.6, 5.0), (0.58, 5.14), (0.45, 5.2), (0, 5.2)],
                       color=c, segs=24))
        for x in (-0.22, 0.22):
            b.append(cyl(0.07, 0.04, loc=(x, -0.6, 4.72), rot=(90, 0, 0), color="cloth_black", segs=10))
    if region in ("all", "upper", "torso"):
        b.append(box((2, 1, 1.6), loc=(0, 0, 3.2), color=c))
        b.append(box((2, 1, 0.4), loc=(0, 0, 2.2), color=c))
        for x in (-1.5, 1.5):
            b.append(box((1, 1, 2.0), loc=(x, 0, 3.0), color=c))
            b.append(box((1, 1, 0.6), loc=(x, 0, 1.7), color=c))
    if region in ("all", "legs"):
        for x in (-0.5, 0.5):
            b.append(box((1, 1, 1.6), loc=(x, 0, 1.2), color=c))
            b.append(box((1, 1.2, 0.4), loc=(x, 0, 0.2), color=c))
    if region == "hands":
        for x in (-1.5, 1.5):
            b.append(box((1, 1, 2.0), loc=(x, 0, 3.0), color=c))
            b.append(box((1, 1, 0.6), loc=(x, 0, 1.7), color=c))
    return b


FIT_REGION = {CAT_HEAD: "head", CAT_CHEST: "upper", CAT_CLOAK: "all", CAT_HANDS: "hands", CAT_FEET: "legs"}


def fill_light(direction=(-0.3, 0.9, 0.5), energy=2.2):
    """Extra sun from behind for previews of back-facing pieces (cloaks). Lights are never exported."""
    ld = bpy.data.lights.new("WR_Fill", 'SUN')
    ld.energy = energy
    lo = bpy.data.objects.new("WR_Fill", ld)
    d = V(direction).normalized()
    lo.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.collection.objects.link(lo)
    return lo


def export(parts, name, category, origin, roblox, notes="", tex=None, view=None, fit_views=None):
    parts = flat(parts)
    if category == CAT_CLOAK:
        fill_light((0.4, 1.0, 0.6), 2.6)
        view = view or (1.25, 1.1, 0.45)
    if FIT:
        out = os.path.join(SCRATCH, "wr_fit")
        os.makedirs(out, exist_ok=True)
        for o in parts:
            if o.modifiers:
                K.apply_modifiers(o)
        body = r15_body(FIT_REGION.get(category, "all"))
        frame_objs = parts + (body if category in (CAT_FEET,) else [])
        if category == CAT_HEAD:
            frame_objs = parts + body[:1]
        views = fit_views or [(1.0, -1.3, 0.5), (-1.0, 1.3, 0.45), (1, 0, 0.1)]
        for i, vw in enumerate(views):
            K._render_preview(frame_objs, os.path.join(out, f"{name}_{i}.png"), view=vw, res=360)
        tris = sum(len(o.data.polygons) for o in parts)
        print(f"[AK] FIT {name}: {len(parts)} parts, ~{tris} faces")
        return
    K.export_asset(parts, name, category, origin=origin, roblox=roblox, notes=notes, tex=tex, view=view)


def mirror_x(objs):
    """Mirror parts across X (left -> right) in place, fixing normals."""
    for ob in objs:
        ob.data.transform(Matrix.Diagonal((-1.0, 1.0, 1.0, 1.0)))
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()
    return objs


def export_pair(build_left, name, category, origin_left, attach, notes="", view_l=None, view_r=None):
    """build_left() builds the LEFT piece (character's left = +X). Exports <name>_L and mirrored <name>_R."""
    parts = flat(build_left())
    export(parts, name + "_L", category, origin_left, f"Accessory, Left{attach}. Pivot = {pivot_note(category)}",
           notes, view=view_l or (1.3, -1.0, 0.45))
    K.reset()
    parts = mirror_x(flat(build_left()))
    o = (-origin_left[0], origin_left[1], origin_left[2])
    export(parts, name + "_R", category, o, f"Accessory, Right{attach}. Pivot = {pivot_note(category)}",
           notes, view=view_r or (-1.3, -1.0, 0.45))


def pivot_note(category):
    if category == CAT_HANDS:
        return "hand centre (R15 hand ~(+-1.5, 0, 1.7)); fit with the Accessory Fitting Tool"
    return "bottom-centre of the foot (R15 FootAttachment, foot sole)"
