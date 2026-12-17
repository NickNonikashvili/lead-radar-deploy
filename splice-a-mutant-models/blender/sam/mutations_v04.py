"""
v0.4 mutations: 12 looks a mutant can catch in the world, each with an income multiplier
(design data: MUTATIONS in roster_v04.py). A mutation is an overlay: ice, moss, stone, lightning,
moon marks, lava, crystals, ghost wisps, chains, a sun corona, a starry sky, glitch voxels. It never
changes the body itself.

Every mutation is a function  fn(m, ctx)  that fits itself to ANY body through the body's own
primitives (ctx.prims, filled in by the kit; see _register in models_mutants.py):

  * the surface is sampled by triangle area over the body's paint primitives (eyes, mouths, neon,
    glass and tiny primitives such as teeth and claws are skipped; buried points are dropped). A big
    glass shell off the ground (a jellyfish bell) counts as surface. BodySlot_* parts are never used:
    a trait can swap them out;
  * pieces are placed by the surface normal: ice crust and moss on up-facing areas, icicles and
    drips under down-facing ones, cracks / veins / arcs as thin tubes that crawl along the surface,
    crystals growing out along the normal, floating bits (moon motes, stars, voxels) around the body;
  * nothing is placed on the face: a zone around every eye and mouth is kept clear;
  * a seeded random from ctx.name makes every kit build the same each time (the samples are taken in
    a canonical triangle order and picked by a stable hash, so the body's face order does not matter);
  * each mutation has a triangle budget (about 1.5k to 4k per body).

ROBLOX_FX suggests particle and light effects to add in Roblox for each look (kept light: about 150
mutants can be on screen at once).
"""
import math
import random
import zlib
from bisect import bisect_left
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from .core import align, catmull, star_poly, PALETTE
from .mutant_base import UP, FWD, SIDE, tangent_frame, taper, surf
from .roster_v04 import MUTATIONS as _SPEC

EYE_COLORS = {"EyeWhite", "Pupil"}
MOUTH_COLORS = {"Maw", "Gum", "Mouth", "Tongue"}
SKIP_COLORS = EYE_COLORS | MOUTH_COLORS | {"Black"}
_DEBUG = bool(__import__("os").environ.get("SAM_MUT_DEBUG"))


# ==========================================================================
# surface sampling + placement helpers
# ==========================================================================
def _rng(ctx, salt):
    return random.Random(zlib.crc32(("%s/%s" % (ctx.name or "Body", salt)).encode()))


def _tris_of(ob):
    return sum(len(p.vertices) - 2 for p in ob.data.polygons)


class _Budget:
    """Counts the triangles a mutation has emitted so far (parts added to m since it started)."""

    def __init__(self, m, limit):
        self.m, self.limit = m, limit
        self.idx = len(m.parts)
        self.n = 0
        self.marks = []

    def mark(self, label):
        if _DEBUG:
            self.marks.append((label, self.used()))
            print("    [mut] %-10s %5d" % (label, self.marks[-1][1]))

    def used(self):
        for ob in self.m.parts[self.idx:]:
            self.n += _tris_of(ob)
        self.idx = len(self.m.parts)
        return self.n

    def ok(self, reserve=0):
        return self.used() + reserve <= self.limit


class _Smp:
    __slots__ = ("P", "N", "pi", "col", "th", "face", "head", "id")

    def __init__(self, P, N, pi, col, id_=0):
        self.P, self.N, self.pi, self.col, self.th, self.face, self.head = P, N, pi, col, None, False, False
        self.id = id_       # stable number: random choices hash it, so one sample more or less changes nothing else


def _h01(a, b):
    """Stable hash of two ints to [0, 1)."""
    x = (a * 0x9E3779B1 + b * 0x85EBCA77 + 0x165667B1) & 0xFFFFFFFF
    x ^= x >> 16
    x = (x * 0x7FEB352D) & 0xFFFFFFFF
    x ^= x >> 15
    x = (x * 0x846CA68B) & 0xFFFFFFFF
    x ^= x >> 16
    return (x + 0.5) / 4294967296.0


class _Body:
    """Everything the mutations need to know about one body's surface (built once per ctx)."""

    def __init__(self, ctx):
        self.ctx = ctx
        self.k = max(0.72, min(1.15, ctx.s or 1.0))
        prims = [o for o in (ctx.prims or []) if o.data and len(o.data.polygons)]
        self.prims = prims
        # a big glass shell off the ground (a jellyfish bell) is the body's real surface; other glass
        # (bubbles, beams, discs on the ground) is left out
        area = [sum(p.area for p in o.data.polygons) for o in prims]
        paint = sum(a for o, a in zip(prims, area) if o.get("sam_cls") == "paint")
        self.shell = {pi for pi, o in enumerate(prims) if o.get("sam_cls") == "glass" and area[pi] > 0.25 * paint
                      and min(v.co.z for v in o.data.vertices) > 0.1}
        verts, polys = [], []
        allv = []
        self.poly_prim = []
        for pi, o in enumerate(prims):
            vs = [v.co.copy() for v in o.data.vertices]
            allv.extend(vs)
            if o.get("sam_cls") == "glass" and pi not in self.shell:
                continue
            # wind every primitive outward (a mirrored primitive has its faces inside out)
            cen = sum(vs, Vector()) / len(vs)
            vote = 0.0
            for p in o.data.polygons:
                vote += p.area * (1.0 if (p.center - cen).dot(p.normal) >= 0 else -1.0)
            b = len(verts)
            verts.extend(vs)
            if vote < 0:
                polys.extend([[b + i for i in reversed(p.vertices)] for p in o.data.polygons])
            else:
                polys.extend([[b + i for i in p.vertices] for p in o.data.polygons])
            self.poly_prim.extend([pi] * len(o.data.polygons))
        self.tree = BVHTree.FromPolygons(verts, polys) if polys else ctx.bvh
        if allv:
            self.mn = Vector((min(v.x for v in allv), min(v.y for v in allv), min(v.z for v in allv)))
            self.mx = Vector((max(v.x for v in allv), max(v.y for v in allv), max(v.z for v in allv)))
        else:
            cx, cy, rx, ry = ctx.foot
            self.mn, self.mx = Vector((cx - rx, cy - ry, 0)), Vector((cx + rx, cy + ry, 3.0))
        self.c = (self.mn + self.mx) * 0.5
        self.H = self.mx.z - max(0.0, self.mn.z)
        self._ptrees = {}
        self._hf = {}
        self.ok_prim = set()
        self._face_zones()
        self._sample()

    # ---- face: a zone around each eye and each mouth part is kept clear --------------------
    def _face_zones(self):
        zones = []          # (centre, radius)
        boxes = []          # (mn, mx) mouth boxes, grown
        eyes = []
        for o in self.prims:
            col = o.get("sam_color")
            if col not in EYE_COLORS and col not in MOUTH_COLORS:
                continue
            vs = [v.co for v in o.data.vertices]
            mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
            mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
            ext = max(mx - mn)
            if col in EYE_COLORS:
                if ext < 0.05:
                    continue            # eye glints
                c = (mn + mx) * 0.5
                r = ext * 0.5
                eyes.append((c, r))
                zones.append((c, 1.7 * r + 0.1 * self.k))
            else:
                g = Vector((0.1, 0.1, 0.1)) * self.k
                boxes.append((mn - g, mx + g))
        self.eyes, self.zones, self.boxes = eyes, zones, boxes
        # the face box: around the main eyes (the biggest, near the head) and the mouth parts near the head
        hc, hr = Vector(self.ctx.head_c), (self.ctx.head_r or 0.5)
        pts = []
        for c, r in sorted(eyes, key=lambda e: -e[1])[:4]:
            if (c - hc).length < 2.5 * hr + 0.5:
                pts += [c - Vector((r, r, r)), c + Vector((r, r, r))]
        for mn, mx in boxes:
            if ((mn + mx) * 0.5 - hc).length < 2.5 * hr + 0.5:
                pts += [mn + Vector((0.1, 0.1, 0.1)) * self.k, mx - Vector((0.1, 0.1, 0.1)) * self.k]
        self.fbox = None
        if pts:
            self.fbox = (Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))),
                         Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))))

    def face_front(self, p, pad=0.0):
        """True if p floats in front of the face (where it would hide the eyes in the icon)."""
        ctx = self.ctx
        hc, hr = Vector(ctx.head_c), ctx.head_r or 0.5
        if self.fbox is not None:
            mn, mx = self.fbox
            g = 0.15 + 0.25 * hr + pad
            return p.y < mx.y + 0.1 and mn.x - g < p.x < mx.x + g and mn.z - g < p.z < mx.z + g
        if self.eyes:
            big = sorted(self.eyes, key=lambda e: -e[1])[:2]
            F = sum((e[0] for e in big), Vector()) / len(big)
            W = max(hr * 0.9, (big[0][0] - big[-1][0]).length * 0.5 + 0.3) + pad
        else:
            F, W = hc + FWD * hr * 0.6, hr + pad
        return p.y < F.y + 0.15 and abs(p.x - F.x) < W and abs(p.z - F.z) < hr * 0.95 + pad

    def head_front(self, P, N):
        """The face and the front of the head (snout, cheeks, brow): small details may go there, big covers
        (plates, moss, rocks, nebulae) may not. The face box spans the eyes and the mouth."""
        hc, hr = Vector(self.ctx.head_c), (self.ctx.head_r or 0.5)
        d = P - hc
        if d.length < 0.9 * hr and d.dot(FWD) > 0.2 * hr:
            return True
        if self.fbox is None:
            return d.length < 1.2 * hr and (d.dot(FWD) > 0.05 * hr or N.dot(FWD) > 0.35)
        mn, mx = self.fbox
        g = 0.12 + 0.25 * hr
        return (mn.x - g <= P.x <= mx.x + g and mn.y - g <= P.y <= mx.y + g and mn.z - g <= P.z <= mx.z + g
                and N.dot(FWD) > -0.1)

    def in_face(self, P, pad=0.0):
        for c, r in self.zones:
            if (P - c).length < r + pad:
                return True
        for mn, mx in self.boxes:
            if (mn.x - pad <= P.x <= mx.x + pad and mn.y - pad <= P.y <= mx.y + pad
                    and mn.z - pad <= P.z <= mx.z + pad):
                return True
        return False

    # ---- area-weighted samples on the visible surface -------------------------------------
    def _sample(self, target=2600):
        k = self.k
        tris = []           # (a, b, c, n, prim index)
        cum = []
        tot = 0.0
        for pi, o in enumerate(self.prims):
            if (o.get("sam_cls") != "paint" and pi not in self.shell) or o.get("sam_color") in SKIP_COLORS:
                continue
            me = o.data
            me.calc_loop_triangles()
            vs = me.vertices
            lt = me.loop_triangles
            area = sum(t.area for t in lt)
            if area < 0.07 * k * k:
                continue                # teeth, claws, glints, tiny studs
            self.ok_prim.add(pi)
            cen = Vector((0, 0, 0))
            for v in vs:
                cen += v.co
            cen /= max(1, len(vs))
            vote = sum(t.area * (1 if (t.center - cen).dot(t.normal) >= 0 else -1) for t in lt)
            flip = -1.0 if vote < 0 else 1.0
            ptris = []
            for t in lt:
                if t.area < 1e-7:
                    continue
                a, b, c = (vs[i].co.copy() for i in t.vertices)
                ce = (a + b + c) / 3.0
                ptris.append(((round(ce.x, 4), round(ce.y, 4), round(ce.z, 4)), a, b, c, t.normal * flip, t.area))
            # a canonical order: the same body gives the same samples even if its faces come in another order
            ptris.sort(key=lambda e: e[0])
            for _key, a, b, c, n, ar in ptris:
                tot += ar
                tris.append((a, b, c, n, pi))
                cum.append(tot)
        self.samples = []
        self.area = tot
        if not tris:
            return
        rng = random.Random(zlib.crc32(("%s/samples" % (self.ctx.name or "Body")).encode()))
        tree = self.tree
        for it in range(int(target * 1.6)):
            j = min(len(tris) - 1, bisect_left(cum, rng.random() * tot))
            a, b, c, n, pi = tris[j]
            u, v = rng.random(), rng.random()
            if u + v > 1.0:
                u, v = 1.0 - u, 1.0 - v
            P = a + (b - a) * u + (c - a) * v
            if P.z < 0.05:
                continue
            N = n.normalized()
            hit = tree.ray_cast(P + N * 0.004, N, 0.16 * k)[0]
            if hit is not None:
                continue                # buried in another primitive or in a tight crevice
            s = _Smp(P, N, pi, self.prims[pi].get("sam_color"), it)
            if self.in_face(P):
                s.face = True
                continue
            s.head = self.head_front(P, N)
            self.samples.append(s)
            if len(self.samples) >= target:
                break

    # ---- local thickness of the primitive under a sample -------------------------------------
    def thick(self, s):
        if s.th is None:
            t = self._ptrees.get(s.pi)
            if t is None:
                me = self.prims[s.pi].data
                t = BVHTree.FromPolygons([v.co for v in me.vertices], [list(p.vertices) for p in me.polygons])
                self._ptrees[s.pi] = t
            hit = t.ray_cast(s.P - s.N * 0.003, -s.N, 8.0)[0]
            s.th = (hit - s.P).length if hit is not None else 0.4
            s.th = max(0.04, s.th)
        return s.th

    # ---- picking -----------------------------------------------------------------------------
    def pick(self, rng, n, weight, min_d, avoid=(), avoid_d=None, pool=None):
        """Up to n samples, chosen at random with probability ~ weight(s), at least min_d apart
        (and avoid_d away from every point in avoid)."""
        pool = self.samples if pool is None else pool
        seed = rng.getrandbits(32)          # one draw per call, whatever the pool
        keyed = []
        for s in pool:
            w = weight(s)
            if w > 0:
                keyed.append((_h01(seed, s.id) ** (1.0 / w), s))
        keyed.sort(key=lambda x: -x[0])
        out = []
        ad = min_d if avoid_d is None else avoid_d
        for _, s in keyed:
            if any((s.P - o.P).length < min_d for o in out):
                continue
            if any((s.P - Vector(a)).length < ad for a in avoid):
                continue
            out.append(s)
            if len(out) >= n:
                break
        return out

    # ---- surface queries --------------------------------------------------------------------
    def project(self, G, n, reach):
        """Outermost body surface near G, looking back along -n from G + n * reach."""
        n = Vector(n).normalized()
        hit, nrm, _, _ = self.tree.ray_cast(G + n * reach, -n, reach * 2.0)
        if hit is None:
            return None
        if nrm.dot(n) < 0:
            nrm = -nrm
        return hit, nrm.normalized()

    def walk(self, P, N, t, step, nsteps, rng, turn=0.35, pull=None, pull_w=0.0, face_ok=False):
        """Crawl along the surface from P (normal N) in tangent direction t. Returns [(P, N), ...]."""
        out = [(P.copy(), N.copy())]
        t = Vector(t)
        for _ in range(nsteps):
            if pull is not None and pull_w:
                t = t.normalized() + Vector(pull) * pull_w
            t = t - N * t.dot(N)
            if t.length < 1e-6:
                break
            t.normalize()
            t = Matrix.Rotation(rng.uniform(-turn, turn), 3, N) @ t
            r = self.project(P + t * step, N, step * 1.6)
            if r is None:
                break
            Q, NQ = r
            if (Q - P).length > step * 2.0 or (Q - P).length < step * 0.2:
                break
            if Q.z < 0.04 or (not face_ok and self.in_face(Q)):
                break
            t = (Q - P).normalized()
            P, N = Q, NQ
            out.append((P.copy(), N.copy()))
        return out

    def clear(self, P, d, dist):
        """True if nothing of the body is within dist of P along d."""
        return self.tree.ray_cast(Vector(P) + Vector(d).normalized() * 0.01, Vector(d), dist)[0] is None

    def conform(self, ob, P, N, lift=0.01, reach=0.3):
        """Wrap a flat part (built around P, facing N) onto the surface under it."""
        P, N = Vector(P), Vector(N).normalized()
        for v in ob.data.vertices:
            h = (v.co - P).dot(N)
            base = v.co - N * h
            r = self.project(base, N, reach)
            if r is not None and (r[0] - base).length < reach:
                v.co = r[0] + N * (h + lift)

    def inside(self, p):
        """Inside some primitive: most rays leave through a surface that faces along the ray."""
        p = Vector(p)
        votes = 0
        for d in ((1, 0.1, 0.05), (-1, 0.05, 0.1), (0.05, 1, -0.1), (0.1, -1, 0.05), (0.05, 0.1, 1)):
            d = Vector(d).normalized()
            hit, nrm, _, _ = self.tree.ray_cast(p, d, 20.0)
            if hit is not None and nrm.dot(d) > 0:
                votes += 1
        return votes >= 3

    def tips(self, min_z=0.3, max_n=14, min_d=0.4):
        """Pointy extremities: horn, spike, ear, tail, fin and wing tips (apex point + outward direction)."""
        cand = []
        for o in self.prims:
            if o.get("sam_cls") == "glass" or o.get("sam_color") in SKIP_COLORS:
                continue
            vs = [v.co for v in o.data.vertices]
            if len(vs) < 4:
                continue
            cen = Vector((0, 0, 0))
            for v in vs:
                cen += v
            cen /= len(vs)
            far = max(vs, key=lambda v: (v - cen).length_squared)
            L = (far - cen).length
            if L < 0.12 * self.k:
                continue
            d = (far - cen).normalized()
            # pointy = the primitive gets thin near the far end
            near = [v for v in vs if (v - far).dot(-d) < L * 0.25]
            spread = max(((v - far) - d * (v - far).dot(d)).length for v in near) if near else L
            if spread > L * 0.42:
                continue
            if far.z < min_z or self.in_face(far, 0.05):
                continue
            # sticking out: nothing of the body beyond the tip
            if not self.clear(far + d * 0.02, d, 0.6):
                continue
            cand.append((L * (1.0 + 0.4 * far.z / max(1.0, self.H)), far.copy(), d))
        cand.sort(key=lambda x: -x[0])
        out = []
        for L, p, d in cand:
            if all((p - q).length >= min_d for q, _ in out):
                out.append((p, d))
                if len(out) >= max_n:
                    break
        return out


    def heightfield(self, sp):
        """Rays straight down on a grid (spacing sp): what falls from the sky lands there.
        Returns (x0, y0, nx, ny, grid) with grid[i][j] = (P, N, prim index) or None."""
        key = round(sp, 4)
        if key in self._hf:
            return self._hf[key]
        x0, y0 = self.mn.x - sp, self.mn.y - sp
        nx = int((self.mx.x - self.mn.x) / sp) + 3
        ny = int((self.mx.y - self.mn.y) / sp) + 3
        top = self.mx.z + 1.0
        grid = []
        for i in range(nx):
            col = []
            for j in range(ny):
                o = Vector((x0 + i * sp, y0 + j * sp, top))
                hit, nrm, idx, _ = self.tree.ray_cast(o, Vector((0, 0, -1)), top + 1.0)
                if hit is None or idx is None or idx >= len(self.poly_prim):
                    col.append(None)
                    continue
                if nrm.z < 0:
                    nrm = -nrm
                col.append((hit, nrm.normalized(), self.poly_prim[idx]))
            grid.append(col)
        self._hf[key] = (x0, y0, nx, ny, grid)
        return self._hf[key]


def _cap(m, B, sp, field, thick, color, wall=None, smooth=False, bump=0.0, seed=0.0, max_dz=None,
         cls="paint", alpha=1.0, min_cells=3, max_tris=1400):
    """A sheet lying on the top of the body (snow, moss, stone): every grid point whose ray from the sky
    lands on an eligible primitive gets a value field(P, N); the sheet covers field >= 0, with a smooth
    (marching squares) border. thick(P, N, f) = sheet thickness. wall = colour of the border rim.
    The grid gets coarser until the sheet fits in about max_tris triangles.
    Returns the border points [(P, N), ...] (on the surface, for icicles / drips)."""
    import bmesh
    from mathutils import noise
    for _ in range(4):
        x0, y0, nx, ny, grid = B.heightfield(sp)
        F = {}
        n_in = 0
        for i in range(nx):
            for j in range(ny):
                g = grid[i][j]
                if g is not None and g[2] in B.ok_prim and field(g[0], g[1]) >= 0:
                    n_in += 1
        if 2.1 * n_in + 8.0 * math.sqrt(n_in) <= max_tris:
            break
        sp *= 1.2
    max_dz = max_dz or sp * 2.2

    def fval(i, j):
        if (i, j) in F:
            return F[(i, j)]
        g = grid[i][j] if 0 <= i < nx and 0 <= j < ny else None
        if g is None or g[2] not in B.ok_prim or B.in_face(g[0], 0.04):
            v = None
        else:
            v = field(g[0], g[1])
        F[(i, j)] = v
        return v

    bm = bmesh.new()
    vmap = {}
    tops = []

    def vert(key, P, N, f):
        if key not in vmap:
            t = thick(P, N, f)
            if bump:
                t += bump * noise.noise(P * (2.6 / max(0.3, B.k)) + Vector((seed, 0, 0)))
            vmap[key] = bm.verts.new(P + N * max(0.004, t))
            tops.append((P, N))
        return vmap[key]

    cells = 0
    border = []
    walls = []
    for i in range(nx - 1):
        for j in range(ny - 1):
            cs = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            fs = [fval(*c) for c in cs]
            if all(f is None or f < 0 for f in fs) or any(grid[c[0]][c[1]] is None for c in cs):
                continue
            gs = [grid[c[0]][c[1]] for c in cs]
            if any(abs(gs[a][0].z - gs[(a + 1) % 4][0].z) > max_dz for a in range(4)):
                continue
            fs = [(-0.2 if f is None else f) for f in fs]
            poly = []          # (key, P, N, f, is_border)
            for a in range(4):
                b = (a + 1) % 4
                Pa, Na, _ = gs[a]
                if fs[a] >= 0:
                    poly.append((cs[a], Pa, Na, fs[a], False))
                if (fs[a] >= 0) != (fs[b] >= 0):
                    t = fs[a] / (fs[a] - fs[b])
                    Pb, Nb, _ = gs[b]
                    key = tuple(sorted((cs[a], cs[b])))
                    P = Pa.lerp(Pb, t)
                    N = Na.lerp(Nb, t).normalized()
                    poly.append((key, P, N, 0.0, True))
            if len(poly) < 3:
                continue
            vs = [vert(p[0], p[1], p[2], p[3]) for p in poly]
            for q in range(1, len(vs) - 1):
                try:
                    bm.faces.new((vs[0], vs[q], vs[q + 1]))
                except ValueError:
                    pass
            cells += 1
            n = len(poly)
            for q in range(n):
                p1, p2 = poly[q], poly[(q + 1) % n]
                if p1[4] and p2[4]:
                    walls.append((p1, p2, vmap[p1[0]], vmap[p2[0]]))
                    border.append((p1[1], p1[2]))
    if cells < min_cells:
        bm.free()
        return []
    # rim: from the sheet's top edge down into the surface
    wm = bmesh.new() if wall else bm
    for p1, p2, v1, v2 in walls:
        a1 = wm.verts.new(v1.co) if wall else v1
        a2 = wm.verts.new(v2.co) if wall else v2
        b1 = wm.verts.new(p1[1] - p1[2] * 0.01)
        b2 = wm.verts.new(p2[1] - p2[2] * 0.01)
        try:
            wm.faces.new((a1, b1, b2, a2))
        except ValueError:
            pass
    m._emit(bm, color, cls, alpha, smooth)          # faces are wound counter-clockwise seen from above
    if wall:
        m._emit(wm, wall, cls, alpha, smooth)
    return border


def _body(ctx):
    b = ctx.get("_mut_body")
    if b is None or b.ctx is not ctx:
        b = _Body(ctx)
        ctx["_mut_body"] = b
    return b


def _count(B, per_area, lo, hi):
    return int(max(lo, min(hi, round(B.area * per_area))))


def _frame(N, rng=None):
    t1, t2 = tangent_frame(N)
    if rng is not None:
        a = rng.uniform(0, 2 * math.pi)
        t1, t2 = t1 * math.cos(a) + t2 * math.sin(a), -t1 * math.sin(a) + t2 * math.cos(a)
    return t1, t2


def _rot_frame(t1, t2, n):
    return Matrix((t1, t2, n)).transposed()


def _blob_poly(rng, r, n=9, jag=0.3):
    out = []
    for i in range(n):
        a = 2 * math.pi * (i + rng.uniform(-0.25, 0.25)) / n
        rr = r * (1.0 + rng.uniform(-jag, jag))
        out.append((math.cos(a) * rr, math.sin(a) * rr))
    return out


def _patch(m, B, P, N, poly, thick, color, rng, lift=0.006, cls="paint", alpha=1.0, bevel=0.0, frame=None):
    """A flat polygon (local XY around P) laid on the surface and bent to follow it."""
    t1, t2 = frame or _frame(N, rng)
    ob = m.extrude(poly, thick, color, loc=P + N * (thick * 0.5), rot=_rot_frame(t1, t2, N), cls=cls,
                   alpha=alpha, bevel=bevel)
    reach = max(0.12, max(max(abs(x), abs(y)) for x, y in poly) * 0.9)
    B.conform(ob, P, N, lift, reach)
    return ob


def _surf_pts(B, P, N, t1, t2, pts2d, lift, reach=0.25):
    """2D points (in the tangent frame at P) dropped onto the surface; None if one misses."""
    out = []
    for x, y in pts2d:
        r = B.project(P + t1 * x + t2 * y, N, reach)
        if r is None:
            return None
        out.append(r[0] + r[1] * lift)
    return out


def _crawl(B, rng, P, N, t, step, n, zig=0.7, lift=0.0, wander=0.25):
    """Jagged path along the surface: straight steps zigzagging about a slowly wandering heading
    (lightning, cracks, veins). Returns [(point lifted off the surface, normal), ...]."""
    out = [(P + N * lift, N)]
    sgn = 1 if rng.random() < 0.5 else -1
    h = Vector(t)
    for _ in range(n):
        h = h - N * h.dot(N)
        if h.length < 1e-6:
            break
        h.normalize()
        h = Matrix.Rotation(rng.uniform(-wander, wander), 3, N) @ h
        d = Matrix.Rotation(sgn * rng.uniform(zig * 0.5, zig), 3, N) @ h
        sgn = -sgn
        r = B.project(P + d * step * rng.uniform(0.7, 1.2), N, step * 1.6)
        if r is None:
            break
        Q, NQ = r
        if (Q - P).length > step * 2.2 or Q.z < 0.05 or B.in_face(Q):
            break
        P, N = Q, NQ
        out.append((P + N * lift, N))
    return out


def _plane_ring(B, c, u, v, off, n=40, bvh=None, misses=None):
    """A closed loop around point c in the plane (u, v): the outer surface seen from c, off studs out."""
    tree = bvh or B.tree
    out = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        d = (u * math.cos(a) + v * math.sin(a)).normalized()
        hit = tree.ray_cast(c + d * 12.0, -d, 12.0)[0]
        if hit is None:
            if misses is not None:
                misses.append(i)
            out.append(c + d * 0.3)
        else:
            out.append(hit + d * off)
    return out


def _wisp_ring(B, z, a0, a1, off, n=12, tilt=0.0, rise=0.0, bvh=None, centre=None, misses=None):
    """Points around the body at height z (angles in degrees, 0 = +X, 90 = back +Y), off studs out.
    misses: a list that gets the indices of rays that hit nothing."""
    tree = bvh or B.tree
    cx, cy = (centre.x, centre.y) if centre is not None else (B.c.x, B.c.y)
    out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        d = Vector((math.cos(a), math.sin(a), 0.0))
        zz = z + rise * i / n + tilt * math.sin(a)
        o = Vector((cx, cy, zz))
        hit = tree.ray_cast(o + d * 12.0, -d, 12.0)[0]
        if hit is None and misses is not None:
            misses.append(i)
        r = (Vector((hit.x, hit.y, 0)) - Vector((cx, cy, 0))).length if hit is not None else 0.3
        out.append(Vector((cx, cy, zz)) + d * (r + off))
    return out


# ==========================================================================
# 1. FROZEN - icy crust on top, icicles underneath, frost on the tips
# ==========================================================================
def mut_frozen(m, ctx):
    from mathutils import noise
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "frozen")
    bud = _Budget(m, 3600)
    sd = rng.uniform(0, 50)
    top = B.mx.z

    # icy crust: a sheet of ice on everything that faces the sky, thick in the middle, with a blue rim
    def field(P, N):
        return N.z - 0.52 + 0.2 * noise.noise(P * 1.6 + Vector((sd, 0, 0)))

    def thick(P, N, f):
        return (0.045 + 0.07 * min(1.0, f / 0.25)) * k

    pale = _top_lum(B) > 0.66            # on a pale body the ice is blue, with a darker rim, to stand out
    ice = "IceBlue" if pale else "Ice"
    border = _cap(m, B, 0.12 * k, field, thick, ice, wall="FrostDark" if pale else "IceBlue", smooth=False,
                  bump=0.02 * k, seed=sd)
    border = [_Smp(P, N, -1, None, 10 ** 6 + i) for i, (P, N) in enumerate(border)]
    bud.mark("crust")
    # frozen drips running down from the rim of the crust
    for s in B.pick(rng, _count(B, 0.55, 5, 11), lambda s: 1.0, 0.36 * k, pool=border):
        step = 0.055 * k
        L = rng.uniform(0.22, 0.5) * k
        pts = B.walk(s.P, s.N, -UP, step, int(L / step), rng, turn=0.12, pull=-UP, pull_w=1.0)
        if len(pts) < 3:
            continue
        rad = taper(len(pts), 0.05 * k, 0.018 * k)
        path = [p + n * (r * 0.5) for (p, n), r in zip(pts, rad)]
        m.tube(path, rad, ice, sides=5)
        p, n = pts[-1]
        m.cone(path[-1] + UP * 0.01, rad[-1] * 1.4, 0.1 * k, "IceBlue", rot=align((-UP + n * 0.3).normalized()),
               segs=5, smooth=False)
    bud.mark("drips")
    crusted = [s for s in B.samples if s.N.z > 0.45 and field(s.P, s.N) > 0.04]
    # thin parts (legs, arms, tails) the sheet misses: small ice chunks on their tops
    thin = B.pick(rng, 14, lambda s: (max(0.0, s.N.z - 0.45) if B.thick(s) < 0.3 * k else 0.0), 0.3 * k,
                  avoid=[s.P for s in crusted if s.id % 3 == 0], avoid_d=0.25 * k)
    for s in thin:
        r = min(0.13 * k, B.thick(s) * 0.8)
        t1, t2 = _frame(s.N, rng)
        m.ico(s.P + s.N * r * 0.1, (r * 1.3, r, r * 0.5), ice, rot=_rot_frame(t1, t2, s.N))
    bud.mark("thin")
    # frost patches on the sides the crust cannot reach (they face the camera)
    sides = B.pick(rng, _count(B, 0.4, 3, 9), lambda x: (1.0 - abs(x.N.z)) * (0.3 + _see(x)) * (0 if x.head else 1),
                   0.6 * k, avoid=[x.P for x in crusted if x.id % 4 == 0] + [x.P for x in border[::3]],
                   avoid_d=0.35 * k)
    for x in sides:
        R = min(0.26 * k, B.thick(x) * 0.75)
        if R < 0.08 * k:
            continue
        _patch(m, B, x.P, x.N, _blob_poly(rng, R, n=9, jag=0.4), 0.035 * k, ice, rng, lift=0.004)
        _patch(m, B, x.P, x.N, _blob_poly(rng, R * 0.5, n=7, jag=0.35), 0.03 * k, "Snow", rng, lift=0.02 * k)
    bud.mark("frost")
    # glassy ice shards growing out of the crust
    for s in B.pick(rng, 5 if B.area > 14 else 3, lambda s: 1.0 if s in crusted else 0.0, 0.7 * k):
        h = min(0.42 * k, B.thick(s) * 1.2) * rng.uniform(0.75, 1.1)
        t1, t2 = _frame(s.N, rng)
        d = (s.N + t1 * rng.uniform(-0.4, 0.4) + UP * 0.4).normalized()
        for j, (sc, off) in enumerate(((1.0, 0.0), (0.6, 0.16))):
            q = s.P + t2 * off * k - d * h * 0.15
            m.crystal(q, h * 0.2 * sc, h * sc, "Crystal" if j == 0 else "Ice", rot=align(
                (d + t2 * 0.35 * j).normalized(), roll=rng.uniform(0, 60)), sides=5, tip=0.45,
                cls="glass", alpha=0.6)
    bud.mark("shards")
    # icicles: from the crust rim and from everything that overhangs, wherever there is room below
    n_ice = _count(B, 1.6, 10, 26)
    hang = B.pick(rng, n_ice * 4, lambda s: (max(0.0, 0.25 - s.N.z) ** 1.2 * (0.3 + s.P.z / top)) if s.pi >= 0
                  else 1.4, 0.2 * k, pool=B.samples + border)
    placed = 0
    for s in hang:
        if placed >= n_ice or not bud.ok(150):
            break
        L = (0.4 * k if s.pi < 0 else min(0.46 * k, 0.6 * B.thick(s) + 0.12 * k)) * rng.uniform(0.7, 1.15)
        root = s.P + s.N * (0.05 * k if s.pi < 0 else 0.015)
        ok = root.z - L > 0.08 and B.clear(root + s.N * 0.03, -UP, L + 0.06)
        if not ok:
            L = min(L * 0.6, root.z - 0.1)
            if L < 0.12 * k or not B.clear(root + s.N * 0.03, -UP, L + 0.06):
                continue
        r = L * rng.uniform(0.16, 0.2)
        d = (-UP + s.N * 0.12).normalized()
        m.sphere(root, (r * 1.6, r * 1.6, r * 0.8), "Ice", rot=align(s.N), segs=8, rings=4)
        m.cone(root + UP * r * 0.4, r, L, "IceBlue" if rng.random() < 0.6 else "Ice", rot=align(d), segs=5,
               smooth=False)
        t1 = (s.N.cross(UP)).normalized() if abs(s.N.z) < 0.95 else _frame(s.N, rng)[0]
        for sgn in (-1, 1):                     # shorter ones on each side
            if rng.random() < 0.8:
                q = root + t1 * sgn * r * 1.7
                m.cone(q + UP * r * 0.3, r * 0.75, L * rng.uniform(0.35, 0.65), "Ice", rot=align(d), segs=5,
                       smooth=False)
        placed += 1
    bud.mark("icicles")
    # frost on the tips: a snow cap and a little ice spike on every pointy extremity
    for p, d in B.tips(min_z=0.35, max_n=12, min_d=0.45 * k):
        if not bud.ok(60):
            break
        r = 0.065 * k
        m.ico(p - d * r * 0.3, (r * 1.25, r * 1.25, r * 1.1), "Snow", rot=align(d, roll=rng.uniform(0, 90)))
        m.crystal(p - d * r * 0.4, r * 0.45, r * 2.6, "Ice", rot=align((d + UP * 0.3).normalized()), sides=4,
                  tip=0.5)
    bud.mark("tips")


# ==========================================================================
# shared little pieces
# ==========================================================================
_HEX = dict(PALETTE)


def _top_lum(B):
    """Mean brightness (0..1) of the body surface that faces the sky (a white body needs bluer ice)."""
    vals = []
    for x in B.samples:
        hx = _HEX.get(x.col)
        if hx and x.N.z > 0.4:
            r, g, b = (int(hx[i:i + 2], 16) / 255.0 for i in (1, 3, 5))
            vals.append(0.3 * r + 0.59 * g + 0.11 * b)
    return sum(vals) / len(vals) if vals else 0.5
VIEW = Vector((0.75, -0.85, 0.5)).normalized()     # the icon camera (front-right, from above)


def _see(s):
    """0..1: how much a sample faces the icon camera (to put a few hero details where icons show them)."""
    return max(0.0, s.N.dot(VIEW))


def _spark(m, p, n, r, color, thick=None):
    """Flat four-point star (a spark / glint) facing n."""
    m.extrude(star_poly(r, r * 0.24, 4, rot=rng_free_rot(p)), thick or r * 0.22, color, loc=p, rot=align(n),
              cls="neon")


def rng_free_rot(p):
    return 45.0 * ((int(abs(p.x * 37.0 + p.y * 11.0 + p.z * 23.0))) % 2)


def _clip(poly, nx, ny, c):
    """Keep the part of a 2D polygon where nx*x + ny*y >= c (Sutherland-Hodgman)."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        da, db = nx * a[0] + ny * a[1] - c, nx * b[0] + ny * b[1] - c
        if da >= 0:
            out.append(a)
        if (da >= 0) != (db >= 0):
            t = da / (da - db)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def _split(rng, poly, gap):
    """Split a polygon in two along a random line through it, with a gap between the halves."""
    a = rng.uniform(0, math.pi)
    nx, ny = math.cos(a), math.sin(a)
    c = rng.uniform(-0.25, 0.25) * max(abs(x) for x, _ in poly)
    p1 = _clip(poly, nx, ny, c + gap * 0.5)
    p2 = _clip(poly, -nx, -ny, -c + gap * 0.5)
    return [q for q in (p1, p2) if len(q) >= 3]


def _tube_path(pts):
    return [p for p, _ in pts]


def _flower_poly(r, petals=5, n=20):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        out.append((math.cos(a) * r * (0.42 + 0.58 * abs(math.cos(petals * a / 2)) ** 0.8),
                    math.sin(a) * r * (0.42 + 0.58 * abs(math.cos(petals * a / 2)) ** 0.8)))
    return out


def _crescent_poly(r, n=9):
    d, ri = 0.45 * r, 0.8 * r
    x = (r * r - ri * ri + d * d) / (2 * d)
    y = math.sqrt(max(1e-6, r * r - x * x))
    a0 = math.atan2(y, x)
    b0 = math.atan2(y, x - d)
    out = []
    for i in range(n + 1):                       # outer rim, through the left
        a = a0 + (2 * math.pi - 2 * a0) * i / n
        out.append((math.cos(a) * r, math.sin(a) * r))
    for i in range(1, n):                        # inner rim back
        a = (2 * math.pi - b0) - (2 * math.pi - 2 * b0) * i / n
        out.append((d + math.cos(a) * ri, math.sin(a) * ri))
    return out


def _upright(N):
    """Tangent frame with t1 horizontal (so marks and pixels stand upright on the body)."""
    t1 = N.cross(UP)
    if t1.length < 0.2:
        t1 = SIDE - N * SIDE.dot(N)
    t1.normalize()
    t2 = N.cross(t1).normalized()
    return t1, t2


# ==========================================================================
# 2. OVERGROWN - moss patches, creeping vines, a few small glowing flowers
# ==========================================================================
def mut_overgrown(m, ctx):
    from mathutils import noise
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "overgrown")
    bud = _Budget(m, 3600)
    sd = rng.uniform(0, 50)

    def field(P, N):
        if B.head_front(P, N):
            return -1.0
        return N.z - 0.42 + 0.45 * noise.noise(P * 1.9 + Vector((sd, 3.1, 0.0)))

    def thick(P, N, f):
        return (0.03 + 0.06 * min(1.0, f / 0.3)) * k

    def field2(P, N):
        return field(P, N) - 0.26 + 0.22 * noise.noise(P * 4.2 + Vector((0.0, sd, 1.7)))

    def thick2(P, N, f):
        return thick(P, N, field(P, N)) + (0.045 + 0.05 * min(1.0, f / 0.15)) * k

    border = _cap(m, B, 0.11 * k, field, thick, "Moss", wall="MossDark", smooth=True, bump=0.025 * k, seed=sd,
                  max_tris=1250)
    _cap(m, B, 0.11 * k, field2, thick2, "MossLight", smooth=True, bump=0.02 * k, seed=sd + 7, max_tris=700)
    bud.mark("moss")
    mossy = [x for x in B.samples if x.N.z > 0.3 and field(x.P, x.N) > 0.06]
    # moss patches on the sides too (the sheet only catches what faces up)
    sides = B.pick(rng, _count(B, 0.35, 3, 8), lambda x: (1.0 - abs(x.N.z)) * (0.4 + _see(x)) * (0 if x.head else 1),
                   0.7 * k, avoid=[x.P for x in mossy if x.id % 4 == 0] + [P for P, _ in border[::3]], avoid_d=0.35 * k)
    for x in sides:
        R = min(0.28 * k, B.thick(x) * 0.7)
        if R < 0.08 * k:
            continue
        _patch(m, B, x.P, x.N, _blob_poly(rng, R, n=10, jag=0.3), 0.05 * k, "Moss", rng, lift=0.004)
        _patch(m, B, x.P, x.N, _blob_poly(rng, R * 0.55, n=8, jag=0.3), 0.04 * k, "MossLight", rng, lift=0.03 * k)
    bud.mark("sides")
    # creeping vines with leaves, from the top down the body
    starts = B.pick(rng, _count(B, 0.22, 3, 6), lambda x: (0.3 + max(0.0, x.N.z) + _see(x)) * (0.2 if x.head else 1),
                    0.9 * k)
    for x in starts:
        if not bud.ok(1500):
            break
        t1, _ = _frame(x.N, rng)
        step = 0.08 * k
        pts = B.walk(x.P, x.N, (t1 - UP).normalized(), step, rng.randint(10, 16), rng, turn=0.55, pull=-UP,
                     pull_w=0.25)
        if len(pts) < 4:
            continue
        rad = taper(len(pts), 0.042 * k, 0.018 * k)
        path = [p + n * (r * 0.7) for (p, n), r in zip(pts, rad)]
        m.tube(path, rad, "LeafDark", sides=5)
        for j in range(1, len(pts) - 1, 2):
            p, n = pts[j]
            t = (path[j + 1] - path[j - 1]).normalized()
            side = n.cross(t).normalized() * (1 if j % 4 == 1 else -1)
            ld = (side * 0.8 + t * 0.5).normalized()
            Lf = rng.uniform(0.1, 0.13) * k
            M = Matrix((ld, n.cross(ld).normalized(), n)).transposed()
            m.sphere(path[j] + ld * Lf * 0.85 + n * 0.012, (Lf, Lf * 0.52, Lf * 0.16), "Leaf" if j % 3 else "LeafLight",
                     rot=M, segs=6, rings=4)
    bud.mark("vines")
    # small glowing flowers
    fl = B.pick(rng, _count(B, 0.36, 5, 9), lambda x: (0.3 + (1.5 if x in mossy else 0.0)) * (0.5 + _see(x))
                * (0.2 if x.head else 1), 0.5 * k)
    for i, x in enumerate(fl):
        if not bud.ok(130):
            break
        r = rng.uniform(0.13, 0.16) * k
        n = (x.N + UP * 0.3 + VIEW * 0.2).normalized()
        base = x.P + x.N * (0.07 * k if x in mossy else 0.0)
        top = base + n * 0.07 * k
        m.tube([x.P - x.N * 0.02, top], 0.016 * k, "Stem", sides=4)
        col = ("NeonPink", "NeonCyan", "NeonPink", "NeonPurple")[i % 4]
        t1, t2 = _frame(n, rng)
        m.extrude(_flower_poly(r), 0.026 * k, col, loc=top, rot=_rot_frame(t1, t2, n), cls="neon")
        m.sphere(top + n * 0.016 * k, r * 0.3, "NeonYellow", segs=6, rings=4, cls="neon")
    bud.mark("flowers")


# ==========================================================================
# 3. FOSSILIZED - stone crust plates with spiral fossil prints and cracks
# ==========================================================================
def mut_fossilized(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "fossil")
    bud = _Budget(m, 3500)
    cols = ("Stone", "StoneDark", "Slab", "SlabDark", "Stone", "Slab")
    n = _count(B, 1.7, 14, 34)
    plates = B.pick(rng, n, lambda x: (0.35 + max(0.0, x.N.z + 0.2) + 0.5 * _see(x)) * (0.0 if x.head else 1.0),
                    0.42 * k)
    fossils = 0
    nf = 3 if B.area < 14 else 4
    plates.sort(key=lambda x: -(_see(x) + 0.3 * x.N.z))
    for i, x in enumerate(plates):
        if not bud.ok(120):
            break
        th = B.thick(x)
        R = min(0.32 * k, th * 0.85) * rng.uniform(0.85, 1.15)
        if R < 0.09 * k:
            continue
        frame = _frame(x.N, rng)
        poly = _blob_poly(rng, R, n=7, jag=0.25)
        T = 0.07 * k
        fossil = fossils < nf and R > 0.2 * k
        col = "StoneDark" if fossil else cols[i % len(cols)]
        if not fossil and rng.random() < 0.6:
            # cracked plate: two halves with a dark gap between them
            _patch(m, B, x.P, x.N, [(a * 0.94, b * 0.94) for a, b in poly], T * 0.5, "Charcoal", rng, lift=0.003,
                   frame=frame)
            for part in _split(rng, poly, 0.05 * k):
                _patch(m, B, x.P, x.N, part, T, col, rng, lift=0.008, frame=frame)
        else:
            _patch(m, B, x.P, x.N, poly, T, col, rng, lift=0.008, frame=frame)
        if fossil:
            # ammonite print: a raised spiral shell with a few ribs
            t1, t2 = frame
            Rf = R * 0.66
            pts2 = []
            for j in range(26):
                a = 2.4 * math.pi * j / 25
                rr = Rf * (0.12 + 0.88 * j / 25)
                pts2.append((math.cos(a) * rr, math.sin(a) * rr))
            path = _surf_pts(B, x.P, x.N, t1, t2, pts2, T + 0.012, reach=0.3)
            if path:
                m.tube(path, taper(len(path), 0.014 * k, 0.032 * k), "Bone", sides=5)
                for j in range(13, 26, 3):
                    a = 2.4 * math.pi * j / 25
                    rr = Rf * (0.12 + 0.88 * j / 25)
                    rib = _surf_pts(B, x.P, x.N, t1, t2, [(math.cos(a) * rr * 0.68, math.sin(a) * rr * 0.68),
                                                          (math.cos(a) * rr * 1.0, math.sin(a) * rr * 1.0)],
                                    T + 0.012, reach=0.3)
                    if rib:
                        m.tube(rib, 0.012 * k, "BoneDark", sides=4)
                fossils += 1
    bud.mark("plates")
    # hairline cracks running over the body between the plates
    for x in B.pick(rng, _count(B, 0.3, 3, 7), lambda x: 0.4 + _see(x), 0.8 * k):
        if not bud.ok(150):
            break
        t1, _ = _frame(x.N, rng)
        pts = _crawl(B, rng, x.P, x.N, t1, 0.11 * k, rng.randint(4, 7), zig=0.55, lift=0.004)
        if len(pts) >= 3:
            m.tube(_tube_path(pts), taper(len(pts), 0.026 * k, 0.008 * k), "Charcoal", sides=4)
    bud.mark("cracks")


# ==========================================================================
# 4. SHOCKED - yellow lightning arcs crawling over the body, with spark points
# ==========================================================================
def mut_shocked(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "shock")
    bud = _Budget(m, 3200)
    ends = []
    for x in B.pick(rng, _count(B, 0.75, 9, 15), lambda x: 0.35 + max(0.0, x.N.z) * 0.5 + _see(x), 0.55 * k):
        if not bud.ok(700):
            break
        t1, _ = _frame(x.N, rng)
        pts = _crawl(B, rng, x.P, x.N, t1, 0.16 * k, rng.randint(6, 9), zig=1.05, lift=0.035 * k, wander=0.2)
        if len(pts) < 3:
            continue
        m.tube(_tube_path(pts), taper(len(pts), 0.055 * k, 0.022 * k), "NeonYellow", sides=4, cls="neon")
        ends.append(pts[-1])
        if len(pts) >= 4 and rng.random() < 0.8:          # a fork
            j = rng.randint(1, len(pts) - 2)
            p, n = pts[j]
            tb = Matrix.Rotation(rng.choice((-1, 1)) * 0.9, 3, n) @ (pts[j + 1][0] - pts[j - 1][0]).normalized()
            br = _crawl(B, rng, p - n * 0.035 * k, n, tb, 0.12 * k, rng.randint(2, 4), zig=1.0, lift=0.035 * k)
            if len(br) >= 2:
                m.tube(_tube_path(br), taper(len(br), 0.03 * k, 0.012 * k), "NeonYellow", sides=4, cls="neon")
                ends.append(br[-1])
    bud.mark("arcs")
    # bolts leaping off the tips into the air
    for p, d in B.tips(min_z=0.5, max_n=5, min_d=0.7 * k):
        if not bud.ok(400):
            break
        dd = (d + UP * 0.5).normalized()
        L = rng.uniform(0.45, 0.62) * k
        if B.face_front(p + dd * L, 0.1) or B.face_front(p + dd * L * 0.5, 0.1):
            continue
        side = dd.cross(UP if abs(dd.z) < 0.9 else SIDE).normalized()
        pts = [p]
        for j in range(1, 6):
            pts.append(p + dd * L * j / 5 + side * (0.08 * k * (1 if j % 2 else -1)) * (1 if j < 5 else 0.3))
        m.tube(pts, taper(len(pts), 0.035 * k, 0.014 * k), "NeonYellow", sides=4, cls="neon")
        ends.append((pts[-1], dd))
    # discharge bolts jumping up off the top of the body (they read best at icon size)
    nb = 0
    for x in B.pick(rng, 8, lambda x: max(0.0, x.N.z - 0.3) * (0.3 + _see(x)) * (0.4 + x.P.z / B.mx.z)
                    * (0.1 if x.head else 1.0), 0.6 * k):
        if nb >= 3 or not bud.ok(300):
            break
        lat = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), 0)) * 0.35
        dd = (x.N + UP * 0.8 + lat).normalized()
        L = rng.uniform(0.55, 0.75) * k
        if not B.clear(x.P + x.N * 0.03, dd, L + 0.1) or any(B.face_front(x.P + dd * L * f, 0.12) for f in
                                                              (0.3, 0.6, 1.0)):
            continue
        side = dd.cross(UP if abs(dd.z) < 0.9 else SIDE).normalized()
        sg = rng.choice((-1, 1))
        pts = [x.P - x.N * 0.02 * k]
        for j in range(1, 7):
            w = 0.1 * k * (1 if (j + (sg > 0)) % 2 else -1) * (1.0 if j < 6 else 0.3)
            pts.append(x.P + dd * L * j / 6 + side * w)
        m.tube(pts, taper(len(pts), 0.055 * k, 0.016 * k), "NeonYellow", sides=4, cls="neon")
        ends.append((pts[-1], dd))
        f0 = pts[3]
        fd = (Matrix.Rotation(sg * 0.75, 3, dd.cross(side)) @ dd).normalized()
        fk = [f0, f0 + fd * 0.12 * k + side * 0.05 * k * sg, f0 + fd * 0.26 * k]
        m.tube(fk, taper(3, 0.035 * k, 0.012 * k), "NeonYellow", sides=4, cls="neon")
        ends.append((fk[-1], fd))
        nb += 1
    # arcs jumping between two points of the back, bulging out
    tops = B.pick(rng, 4, lambda x: max(0.0, x.N.z - 0.2) * (0.3 + x.P.z / B.mx.z) * (0.2 if x.head else 1.0),
                  0.5 * k)
    for a, b in ((tops[0], tops[1]), (tops[2], tops[3])) if len(tops) >= 4 else ():
        if (a.P - b.P).length > 1.6 * k or not bud.ok(300):
            continue
        nrm = (a.N + b.N).normalized()
        mid = (a.P + b.P) * 0.5 + nrm * (0.25 * k + (a.P - b.P).length * 0.35)
        side = (b.P - a.P).cross(nrm).normalized()
        pts = []
        for j in range(9):
            t = j / 8
            q = a.P * (1 - t) ** 2 + mid * 2 * t * (1 - t) + b.P * t * t
            if 0 < j < 8:
                q += side * (0.07 * k * (1 if j % 2 else -1)) + nrm * rng.uniform(-0.04, 0.04) * k
            pts.append(q)
        if not any(B.face_front(q) for q in pts):
            m.tube(pts, 0.03 * k, "NeonYellow", sides=4, cls="neon")
            ends += [(a.P + a.N * 0.03, a.N), (b.P + b.N * 0.03, b.N)]
    bud.mark("bolts")
    # spark points: four-point stars with a white-hot dot
    for i, (p, n) in enumerate(ends):
        if not bud.ok(50):
            break
        nn = (n + VIEW * 0.8).normalized()
        r = (0.15 if i % 3 == 0 else 0.11) * k
        _spark(m, p + n * 0.02 * k, nn, r, "NeonYellow" if i % 2 else "NeonWhite")
        m.ico(p + n * 0.03 * k, 0.04 * k, "NeonWhite", cls="neon", smooth=True)
    bud.mark("sparks")


# ==========================================================================
# 5. MOONLIT - silver crescent marks on the body, small moon motes floating around it
# ==========================================================================
def mut_moonlit(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "moon")
    bud = _Budget(m, 3000)
    marks = B.pick(rng, _count(B, 0.6, 6, 12), lambda x: (0.3 + _see(x)) * (0.4 + max(0.0, 1.0 - abs(x.N.z))),
                   0.62 * k)
    for x in marks:
        R = min(0.27 * k, B.thick(x) * 0.9) * rng.uniform(0.85, 1.15)
        if R < 0.08 * k:
            continue
        t1, t2 = _upright(x.N)
        a = math.radians(rng.uniform(-30, 30) + 25)
        fr = (t1 * math.cos(a) + t2 * math.sin(a), -t1 * math.sin(a) + t2 * math.cos(a))
        cp = _crescent_poly(R)
        _patch(m, B, x.P, x.N, [(u * 1.22 - R * 0.06, v * 1.22) for u, v in cp], 0.02 * k, "NightDark", rng,
               lift=0.004, frame=fr)
        _patch(m, B, x.P, x.N, cp, 0.024 * k, "Silver", rng, lift=0.02 * k, cls="neon", frame=fr)
    bud.mark("marks")
    # moon motes: little glowing orbs in a soft glass halo, floating close around the body
    n = _count(B, 0.5, 7, 11)
    placed = []
    for x in B.pick(rng, n * 3, lambda x: (0.3 + max(0.0, x.N.z + 0.3)) * (0.5 + x.P.z / B.mx.z), 0.5 * k):
        if len(placed) >= n or not bud.ok(120):
            break
        off = rng.uniform(0.32, 0.6) * k
        p = x.P + x.N * off + UP * rng.uniform(0.0, 0.25) * k
        if p.z < 0.35 or B.face_front(p, 0.1) or not B.clear(x.P + x.N * 0.02, (p - x.P), (p - x.P).length + 0.15):
            continue
        if any((p - q).length < 0.45 * k for q in placed):
            continue
        r = rng.uniform(0.055, 0.085) * k
        m.ico(p, r, "NeonWhite", cls="neon", smooth=True)
        m.ico(p, r * 2.1, "Lunar", subdiv=2, cls="glass", alpha=0.3, smooth=True)
        placed.append(p)
    # two tiny crescent moons among them
    for j, x in enumerate(B.pick(rng, 6, lambda x: max(0.0, x.N.z + 0.2) * (0.4 + x.P.z / B.mx.z), 0.9 * k)):
        if j >= 2 or not bud.ok(80):
            break
        p = x.P + x.N * 0.55 * k + UP * 0.2 * k
        if B.face_front(p, 0.1) or any((p - q).length < 0.4 * k for q in placed):
            continue
        nn = (VIEW + x.N * 0.3).normalized()
        t1, t2 = _upright(nn)
        m.extrude(_crescent_poly(0.17 * k), 0.04 * k, "Silver", loc=p, rot=_rot_frame(t1, t2, nn), cls="neon")
    bud.mark("motes")


# ==========================================================================
# 6. MOLTEN - glowing lava cracks, patches of cooled black rock and ember drips
# ==========================================================================
def mut_molten(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "molten")
    bud = _Budget(m, 3400)
    rocks = B.pick(rng, _count(B, 0.6, 6, 13), lambda x: (0.4 + max(0.0, x.N.z) + 0.5 * _see(x))
                   * (0.0 if x.head else 1.0), 0.7 * k)
    for i, x in enumerate(rocks):
        if not bud.ok(1300):
            break
        R = min(0.36 * k, B.thick(x) * 0.85) * rng.uniform(0.85, 1.15)
        if R < 0.1 * k:
            continue
        frame = _frame(x.N, rng)
        poly = _blob_poly(rng, R, n=8, jag=0.3)
        _patch(m, B, x.P, x.N, [(a * 1.16, b * 1.16) for a, b in poly], 0.03 * k, "NeonOrange", rng, lift=0.003,
               cls="neon", frame=frame)
        col = ("Obsidian", "ObsidianLight", "BasaltDark")[i % 3]
        parts = _split(rng, poly, 0.055 * k) if rng.random() < 0.6 else [poly]
        for part in parts:
            _patch(m, B, x.P, x.N, part, 0.075 * k, col, rng, lift=0.01, frame=frame)
    bud.mark("rocks")
    # lava cracks
    for x in B.pick(rng, _count(B, 0.45, 5, 10), lambda x: 0.4 + _see(x), 0.6 * k,
                    avoid=[r.P for r in rocks], avoid_d=0.3 * k):
        if not bud.ok(900):
            break
        t1, _ = _frame(x.N, rng)
        pts = _crawl(B, rng, x.P, x.N, t1, 0.12 * k, rng.randint(4, 8), zig=0.6, lift=0.008)
        if len(pts) < 3:
            continue
        m.tube(_tube_path(pts), taper(len(pts), 0.042 * k, 0.014 * k), "NeonOrange", sides=4, cls="neon")
        if len(pts) >= 4:
            j = rng.randint(1, len(pts) - 2)
            p, n = pts[j]
            tb = Matrix.Rotation(rng.choice((-1, 1)) * 1.0, 3, n) @ (pts[j + 1][0] - pts[j - 1][0]).normalized()
            br = _crawl(B, rng, p - n * 0.008, n, tb, 0.1 * k, rng.randint(2, 3), zig=0.6, lift=0.008)
            if len(br) >= 2:
                m.tube(_tube_path(br), taper(len(br), 0.028 * k, 0.01 * k), "NeonOrange", sides=4, cls="neon")
    bud.mark("cracks")
    # ember drips: molten drops running down and hanging off the body
    nd = 0
    for x in B.pick(rng, 30, lambda x: max(0.0, 0.3 - x.N.z) * (0.3 + _see(x)), 0.4 * k):
        if nd >= _count(B, 0.3, 4, 7) or not bud.ok(120):
            break
        step = 0.06 * k
        pts = B.walk(x.P, x.N, -UP, step, 3, rng, turn=0.1, pull=-UP, pull_w=1.0)
        p, n = pts[-1]
        drop = p + n * 0.035 * k - UP * 0.08 * k
        if drop.z < 0.15 or not B.clear(p + n * 0.05 * k, -UP, 0.22 * k):
            continue
        if len(pts) >= 2:
            rad = taper(len(pts), 0.03 * k, 0.036 * k)
            m.tube([q + nn * r * 0.6 for (q, nn), r in zip(pts, rad)], rad, "NeonOrange", sides=4, cls="neon")
        m.sphere(drop, (0.05 * k, 0.05 * k, 0.085 * k), "NeonOrange", segs=6, rings=5, cls="neon")
        m.ico(drop - UP * 0.06 * k, 0.026 * k, "NeonYellow", cls="neon", smooth=True)
        nd += 1
    # embers rising off the top
    for x in B.pick(rng, 7, lambda x: max(0.0, x.N.z - 0.3), 0.6 * k):
        p = x.P + x.N * rng.uniform(0.25, 0.5) * k + UP * rng.uniform(0.1, 0.45) * k
        if B.face_front(p, 0.1):
            continue
        m.ico(p, rng.uniform(0.03, 0.05) * k, "NeonOrange" if rng.random() < 0.6 else "NeonYellow", cls="neon",
              rot=(rng.uniform(0, 90), rng.uniform(0, 90), 0))
    bud.mark("drips")


# ==========================================================================
# 7. CRYSTALLIZED - clusters of pink and blue crystals growing out of the back and shoulders
# ==========================================================================
def mut_crystallized(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "crystal")
    bud = _Budget(m, 3300)
    top = B.mx.z

    def w(x):
        if x.head:
            return 0.0
        return (max(0.0, x.N.z + 0.15) * (0.35 + max(0.0, x.N.y) * 0.9 + abs(x.N.x) * 0.5)
                * (0.25 + x.P.z / top) ** 2)
    clusters = B.pick(rng, _count(B, 0.35, 5, 8), w, 0.75 * k)
    for i, x in enumerate(clusters):
        if not bud.ok(320):
            break
        pink = i % 2 == 0
        sc = max(0.5, min(1.0, B.thick(x) / (0.45 * k)))
        big, small, core = (("CrystalPink", ("Pink", "CrystalPink", "HotPink"), "NeonPink") if pink else
                            ("Crystal", ("CrystalDark", "Crystal", "Blue"), "NeonCyan"))
        t1, t2 = _frame(x.N, rng)
        d0 = (x.N + UP * 0.5 + t1 * rng.uniform(-0.2, 0.2)).normalized()
        h = rng.uniform(0.75, 1.05) * k * sc
        r = 0.16 * k * sc
        m.ico(x.P + x.N * 0.01, (r * 1.8, r * 1.8, r * 0.6), "ObsidianLight", rot=_rot_frame(t1, t2, x.N))
        m.crystal(x.P - d0 * h * 0.1, r, h, big, rot=align(d0, roll=rng.uniform(0, 60)), sides=6, tip=0.35)
        dc = (d0 + t2 * 0.4).normalized()
        m.crystal(x.P + t2 * r * 0.9 - dc * h * 0.1, r * 0.55, h * 0.72, core, rot=align(dc, roll=20), sides=5,
                  tip=0.4, cls="neon")
        for j in range(4):
            a = 2 * math.pi * (j + rng.uniform(-0.2, 0.2)) / 4 + 0.8
            off = t1 * math.cos(a) + t2 * math.sin(a)
            rr = B.project(x.P + off * r * rng.uniform(1.2, 1.7), x.N, 0.3)
            if rr is None:
                continue
            q, nq = rr
            dd = (nq + UP * 0.35 + off * 0.6).normalized()
            hh = h * rng.uniform(0.38, 0.62)
            m.crystal(q - dd * hh * 0.12, r * rng.uniform(0.5, 0.7), hh, small[j % 3], rot=align(dd, roll=a * 40),
                      sides=6, tip=0.4)
    bud.mark("clusters")
    # small single crystals sprinkled over the upper body
    for i, x in enumerate(B.pick(rng, _count(B, 0.6, 5, 12), lambda x: max(0.0, x.N.z + 0.1) * (0.3 + x.P.z / top)
                                 * (0.3 if x.head else 1.0), 0.45 * k, avoid=[c.P for c in clusters],
                                 avoid_d=0.5 * k)):
        if not bud.ok(60):
            break
        sc = max(0.45, min(1.0, B.thick(x) / (0.35 * k)))
        d = (x.N + UP * 0.3).normalized()
        hh = rng.uniform(0.22, 0.36) * k * sc
        m.crystal(x.P - d * hh * 0.12, 0.065 * k * sc, hh, ("CrystalPink", "Crystal")[i % 2],
                  rot=align(d, roll=i * 23), sides=5, tip=0.4)
    bud.mark("sprinkle")


# ==========================================================================
# 8. GHOSTLY - pale glowing wisps curling around the body, a faint ghost flame on the back
# ==========================================================================
def mut_ghostly(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "ghost")
    bud = _Budget(m, 3200)
    z0, H = max(0.0, B.mn.z), B.H
    specs = [(0.55, -40, 215, 0.35, 0.3), (0.2, 150, 395, 0.15, 0.26), (0.85, 20, 165, 0.2, 0.24)]
    for zf, a0, a1, rise, off in specs:
        if not bud.ok(700):
            break
        ctrl = _wisp_ring(B, z0 + H * zf, a0, a1, off * k, n=9, rise=rise * H, tilt=0.08 * H)
        pts = catmull(ctrl, 3)
        # curl at the end
        e, t = pts[-1], (pts[-1] - pts[-2]).normalized()
        out = Vector((t.y, -t.x, 0)).normalized() if abs(t.z) < 0.95 else SIDE
        cr = 0.15 * k
        cc = e + out * cr
        for j in range(1, 8):
            a = math.pi + j * 0.75
            rr = cr * (1 - j * 0.07)
            pts.append(cc - out * math.cos(a) * rr + UP * math.sin(a) * rr)
        # cut what passes in front of the face
        segs, cur = [], []
        for p in pts:
            if B.face_front(p, 0.15) or p.z < 0.12:
                if len(cur) >= 5:
                    segs.append(cur)
                cur = []
            else:
                cur.append(p)
        if len(cur) >= 5:
            segs.append(cur)
        for seg in segs:
            nn = len(seg)
            rad = [0.085 * k * max(0.1, math.sin(math.pi * min(1.0, (j / (nn - 1)) ** 0.75))) for j in range(nn)]
            m.tube(seg, rad, "GlassTint", sides=6, cls="glass", alpha=0.45)
            m.tube(seg, [r * 0.4 for r in rad], "NeonMint", sides=4, cls="neon")
    bud.mark("wisps")
    # ghost flame on the back: swaying tongues, glass outside, glowing inside
    P, N = _back_top(B, ctx)
    h = 0.9 * k
    Y = Vector((0, 1, 0))
    # a soft glowing bulb at the root, so it reads as one flame and not as separate spikes
    m.ico(P + N * 0.06 * k + UP * 0.08 * k, (0.3 * k, 0.28 * k, 0.2 * k), "GlassTint", subdiv=2, cls="glass",
          alpha=0.4, smooth=True)
    m.ico(P + N * 0.06 * k + UP * 0.1 * k, (0.15 * k, 0.14 * k, 0.11 * k), "NeonMint", cls="neon", smooth=True)
    for j, (ox, oy, hf, ph) in enumerate(((0.0, 0.0, 1.0, 0.0), (-0.15, 0.06, 0.66, 1.9), (0.16, 0.05, 0.6, 3.6),
                                          (0.02, 0.17, 0.5, 5.0))):
        base = P - N * 0.07 * k + (SIDE * ox + Y * oy) * k
        hh = h * hf
        pts, rad = [], []
        for i in range(8):
            t = i / 7
            sway = math.sin(t * math.pi * 1.4 + ph) * 0.09 * k * t
            pts.append(base + UP * hh * t + SIDE * (sway + ox * 0.9 * t * k) + Y * (0.12 * t + 0.22 * t * t) * hh)
            rad.append(0.2 * k * (0.55 + 0.45 * hf) * max(0.0, 1.0 - t) ** 0.8 * (1.0 + 0.3 * math.sin(t * math.pi)))
        m.tube(pts, rad, "GlassTint", sides=8, cls="glass", alpha=0.45)
        m.tube(pts[:-1] + [pts[-2].lerp(pts[-1], 0.6)], [r * 0.48 for r in rad], "NeonMint", sides=5, cls="neon")
    bud.mark("flame")
    # a few will-o'-wisp orbs
    n = 0
    for x in B.pick(rng, 10, lambda x: max(0.0, x.N.z + 0.4) * (0.3 + x.P.z / B.mx.z) * (0.3 + _see(x)), 0.9 * k):
        p = x.P + x.N * 0.45 * k + UP * 0.15 * k
        if n >= 4 or B.face_front(p, 0.1) or not bud.ok(100):
            continue
        m.ico(p, 0.06 * k, "NeonMint", cls="neon", smooth=True)
        m.ico(p, 0.13 * k, "GlassTint", subdiv=2, cls="glass", alpha=0.35, smooth=True)
        n += 1
    bud.mark("orbs")


# ==========================================================================
# 9. CURSED - dark chains wrapped around the body, glowing purple runes, wisps of purple smoke
# ==========================================================================
RUNES = [   # original glyphs (no letters): polylines in a -1..1 box
    [[(0, -1), (0, 1)], [(-0.6, 0.35), (0, 1), (0.6, 0.35)]],
    [[(0, 1), (0.6, 0), (0, -1), (-0.6, 0), (0, 1)], [(0, 0.3), (0, -0.3)]],
    [[(0, -1), (0, 0.5)], [(-0.6, 1), (-0.6, 0.15), (0.6, 0.15), (0.6, 1)]],
    [[(-0.75, 0), (0, 0.5), (0.75, 0), (0, -0.5), (-0.75, 0)], [(0, 0.5), (0, 1)], [(0, -0.5), (0, -1)]],
    [[(-0.6, -1), (0.6, 1)], [(0.6, -1), (-0.6, 1)], [(-0.7, 0), (0.7, 0)]],
    [[(0, -1), (0, 1)], [(0, 0.1), (0.6, 0.7)], [(0, -0.4), (-0.6, 0.2)]],
    [[(-0.6, 1), (0.6, 1), (-0.6, -1), (0.6, -1), (-0.6, 1)]],
]


def mut_cursed(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "curse")
    bud = _Budget(m, 3500)
    z0, H = max(0.0, B.mn.z), B.H
    # the chain: one tilted loop hugging the body (around everything at that height)
    # the torso: the middle of the body behind the head
    hc, hr = Vector(ctx.head_c), ctx.head_r or 0.5
    back = [x.P for x in B.samples if x.P.y > hc.y + 0.4 * hr and x.P.z > z0 + 0.3 * H and not x.head]
    torso = sum(back, Vector()) / len(back) if len(back) > 20 else B.c
    best = None

    def good(ring, miss):
        if miss or any(B.face_front(p, 0.05) or B.in_face(p, 0.12) for p in ring):
            return False
        L = sum((ring[i + 1] - ring[i]).length for i in range(len(ring) - 1))
        if not 1.5 * k < L < 12.0 * k:
            return False
        # a loop around the main shell only can end up buried in the other body parts
        return sum(1 for p in ring[::2] if B.inside(p)) <= 0.2 * len(ring[::2])
    # every loop that fits is scored by how much of it the icon camera sees; the best one wins
    cands = []

    def consider(ring, miss, order, label):
        if good(ring, miss):
            vis = sum(1 for p in ring[::2] if B.clear(p, VIEW, 12.0)) / len(ring[::2])
            cands.append((vis - 0.012 * order, order, ring, label))
    order = 0
    for tree in (None, ctx.bvh):            # around everything at that height, else around the main shell
        for centre, zs in ((B.c, (0.52, 0.44, 0.6, 0.36, 0.68, 0.28, 0.2)), (torso, (0.0, -0.15, 0.15))):
            for zf in zs:
                zz = z0 + H * zf if centre is B.c else torso.z + H * zf
                miss = []
                ring = _wisp_ring(B, zz, -90, 270, 0.07 * k, n=40, tilt=0.1 * H, bvh=tree, centre=centre,
                                  misses=miss)
                consider(ring, miss, order, ("ring", tree is None, centre is B.c, zf))
                order += 1
    # a loop strapped over the back and under the belly, behind the head
    for tree in (ctx.bvh, None):
        for dy in (0.0, 0.25, -0.2, 0.5):
            c = torso + Vector((0, dy * H, 0))
            u = Matrix.Rotation(math.radians(18), 3, "Z") @ SIDE
            miss = []
            ring = _plane_ring(B, c, u, UP, 0.07 * k, n=40, bvh=tree, misses=miss)
            consider(ring, miss, order, ("strap", tree is None, dy))
            order += 1
    if cands:
        sc, _o, ring, label = max(cands, key=lambda c: (c[0], -c[1]))
        if _DEBUG:
            print("    [mut] chain", label, "seen %.2f" % (sc + 0.012 * _o), "of", len(cands))
        if sc >= 0.2:
            best = ring
    closed = best is not None
    if best is None:
        # last resort (rings, coils): a chain lying along the surface, pinned at both ends
        for x in B.pick(rng, 6, lambda x: (0.3 + _see(x)) * (0.0 if x.head else 1.0) * min(1.0, B.thick(x)), 0.5):
            t1, _ = _upright(x.N)
            w1 = B.walk(x.P, x.N, t1, 0.12 * k, 14, rng, turn=0.08)
            w2 = B.walk(x.P, x.N, -t1, 0.12 * k, 14, rng, turn=0.08)
            path = list(reversed(w2[1:])) + w1
            if len(path) >= 10:
                best = [p + n * 0.07 * k for p, n in path]
                break
    if best:
        pts = catmull(best[:-1] + [best[0], best[1]], 3)[: 3 * (len(best) - 1) + 1] if closed else catmull(best, 3)
        L = sum((pts[i] - pts[i - 1]).length for i in range(1, len(pts)))
        step = max(0.27 * k, L / 26.0)
        out, acc = [pts[0]], 0.0
        for i in range(1, len(pts)):
            seg = (pts[i] - pts[i - 1]).length
            acc += seg
            while acc >= step:
                acc -= step
                f = 1.0 - acc / max(1e-6, seg)
                out.append(pts[i - 1].lerp(pts[i], f))
        sc = step / (0.27 * k)
        for i in range(len(out)):
            if not bud.ok(400):
                break
            p = out[i]
            if closed:
                t = (out[(i + 1) % len(out)] - out[i - 1]).normalized()
            else:
                t = (out[min(i + 1, len(out) - 1)] - out[max(i - 1, 0)]).normalized()
            n = p - B.c
            n = (n - t * n.dot(t)).normalized()
            if i % 2:
                n = t.cross(n).normalized()
            M = Matrix((t, n.cross(t).normalized(), n)).transposed()   # link ring in the plane of t and n x t
            m.torus(p, 0.11 * k * sc, 0.034 * k * sc, "SteelDark" if i % 2 else "DarkGrey", rot=M, scale=(1.4, 1, 1),
                    segs=8, rsegs=4)
        if not closed:
            for p in (out[0], out[-1]):         # iron pins holding the ends
                r = B.project(p, (p - B.c).normalized(), 0.4)
                if r:
                    m.cyl(r[0] - r[1] * 0.04, 0.07 * k, 0.1 * k, "Charcoal", r2=0.05 * k, rot=align(r[1]), segs=6)
        # padlock hanging off the chain, on the right-front side
        cand = sorted(out, key=lambda q: abs(math.degrees(math.atan2(q.y - B.c.y, q.x - B.c.x)) + 35))
        for q in cand[:8]:
            o = (q - Vector((B.c.x, B.c.y, q.z))).normalized()
            c = q - UP * 0.24 * k + o * 0.08 * k
            if c.z < 0.25 or B.face_front(c, 0.15) or B.inside(c):
                continue
            Ro = look_rot_free(-o)
            m.torus(c + UP * 0.12 * k, 0.08 * k, 0.024 * k, "SteelDark", rot=Ro @ Matrix.Rotation(math.radians(90), 3,
                                                                                                 "X"),
                    segs=10, rsegs=4)
            m.box(c, (0.24 * k, 0.1 * k, 0.2 * k), "Charcoal", rot=Ro, bevel=0.03 * k, bseg=1)
            m.sphere(c + o * 0.052 * k + UP * 0.025 * k, (0.032 * k, 0.014 * k, 0.032 * k), "NeonPurple", rot=Ro,
                     segs=6, rings=4, cls="neon")
            m.box(c + o * 0.05 * k - UP * 0.02 * k, (0.024 * k, 0.012 * k, 0.06 * k), "NeonPurple", rot=Ro,
                  bevel=0.0, cls="neon")
            break
    bud.mark("chain")
    # glowing runes
    for i, x in enumerate(B.pick(rng, _count(B, 0.45, 5, 9), lambda x: (0.3 + _see(x)) * (1.0 - 0.5 * abs(x.N.z))
                                 * (0.3 if x.head else 1.0), 0.6 * k)):
        if not bud.ok(140):
            break
        sz = min(0.2 * k, B.thick(x) * 0.7)
        if sz < 0.08 * k:
            continue
        t1, t2 = _upright(x.N)
        for stroke in RUNES[(i + rng.randint(0, 6)) % len(RUNES)]:
            pts2 = []
            for (ax, ay), (bx, by) in zip(stroke[:-1], stroke[1:]):
                for f in (0.0, 0.5):
                    pts2.append((ax + (bx - ax) * f, ay + (by - ay) * f))
            pts2.append(stroke[-1])
            path = _surf_pts(B, x.P, x.N, t1, t2, [(a * sz, b * sz) for a, b in pts2], 0.014 * k)
            if path:
                m.tube(path, 0.027 * k, "NeonPurple", sides=4, cls="neon")
    bud.mark("runes")
    # wisps of purple smoke curling up off the top of the body
    top = B.mx.z
    for x in B.pick(rng, 3, lambda x: max(0.0, x.N.z - 0.2) * (x.P.z / top) ** 4 * (0.1 if x.head else 1.0),
                    0.7 * k):
        if not bud.ok(420):
            break
        drift = Vector((rng.uniform(-0.3, 0.3), rng.uniform(0.1, 0.4), 0))
        for j in range(5):
            p = x.P + x.N * 0.05 * k + (UP * (0.1 + 0.2 * j) + drift * 0.09 * j * j) * k
            p += Vector((math.sin(j * 1.7) * 0.07, math.cos(j * 1.3) * 0.05, 0)) * k
            if B.face_front(p, 0.1):
                break
            r = (0.17 - 0.025 * j) * k
            m.ico(p, r, "Purple" if j % 2 else "VoidPurple", subdiv=2, cls="glass", alpha=0.62 - 0.07 * j,
                  smooth=True)
            if j == 1:
                m.ico(p, r * 0.35, "NeonPurple", cls="neon", smooth=True)
    bud.mark("smoke")


def look_rot_free(o):
    """Rotation whose local +Y points along o (horizontal), +Z up."""
    y = Vector((o.x, o.y, 0)).normalized() if Vector((o.x, o.y, 0)).length > 1e-4 else Vector((0, -1, 0))
    x = y.cross(UP).normalized()
    return Matrix((x, y, UP)).transposed()


# ==========================================================================
# 10. RADIANT - a golden sun corona behind the head, gold veins glowing on the body
# ==========================================================================
def mut_radiant(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "sun")
    bud = _Budget(m, 3200)
    hc, hr = Vector(ctx.head_c), ctx.head_r or 0.5
    R = max(0.62 * k, min(1.05 * k, hr * 1.45))
    tilt = Matrix.Rotation(math.radians(-12), 3, "X")
    ex, ey = tilt @ SIDE, tilt @ UP

    def P(c, a, rr):
        return c + (ex * math.cos(a) + ey * math.sin(a)) * rr
    # behind the head; lifted (or brought forward) until the body hides little of it
    best = None
    for iz, dz in enumerate((0.12, 0.45, 0.8, 1.15, 1.6, 2.1)):
        for dy in (0.55, 0.3, 0.85, 0.1):
            c = hc + Vector((0, hr * dy + 0.12, hr * dz))
            probe = [P(c, math.radians(-25 + 230 * j / 11), R * f) for j in range(12) for f in (1.0, 1.35)]
            hidden = sum(1 for q in probe if not B.clear(q, VIEW, 12.0)) / len(probe)
            bad = sum(1 for q in probe if B.inside(q)) / len(probe) + 0.7 * hidden + 0.03 * iz
            if best is None or bad < best[0]:
                best = (bad, c)
        if best[0] <= 0.1:
            break
    c = best[1]
    arcs, cur = [], []
    for j in range(33):
        q = P(c, math.radians(-25 + 230 * j / 32), R)
        if B.inside(q):
            if len(cur) >= 3:
                arcs.append(cur)
            cur = []
        else:
            cur.append(q)
    if len(cur) >= 3:
        arcs.append(cur)
    for arc in arcs:
        m.tube(arc, 0.055 * k, "NeonGold", sides=6, cls="neon")
        m.tube([c + (q - c) * 0.83 for q in arc], 0.026 * k, "Gold", sides=5)
    nr = 15
    for j in range(nr):
        a = math.radians(-25 + 230 * (j + 0.5) / nr)
        L = (0.55 if j % 2 == 0 else 0.3) * R
        base, tip = P(c, a, R * 1.02), P(c, a, R * 1.02 + L)
        if B.inside(base) or B.inside(tip):
            continue
        d = (tip - base).normalized()
        m.cone(base - d * 0.02, (0.085 if j % 2 == 0 else 0.06) * k, L, "NeonGold" if j % 2 == 0 else "GoldLight",
               rot=align(d, roll=45), segs=4, smooth=False, cls="neon")
    bud.mark("corona")
    # glowing gold veins over the body
    for x in B.pick(rng, _count(B, 0.38, 4, 9), lambda x: 0.4 + _see(x), 0.75 * k):
        if not bud.ok(260):
            break
        t1, _ = _frame(x.N, rng)
        pts = B.walk(x.P, x.N, t1, 0.09 * k, rng.randint(7, 12), rng, turn=0.45)
        if len(pts) < 4:
            continue
        path = [p + n * 0.014 for p, n in pts]
        m.tube(path, taper(len(path), 0.036 * k, 0.012 * k), "NeonGold", sides=4, cls="neon")
        m.sphere(path[0], 0.05 * k, "Gold", segs=8, rings=5)
        for _ in range(rng.randint(1, 2)):
            j = rng.randint(1, len(pts) - 2)
            p, n = pts[j]
            tb = Matrix.Rotation(rng.choice((-1, 1)) * 0.8, 3, n) @ (pts[j + 1][0] - pts[j - 1][0]).normalized()
            br = B.walk(p, n, tb, 0.08 * k, rng.randint(3, 5), rng, turn=0.45)
            if len(br) >= 3:
                m.tube([q + nn * 0.014 for q, nn in br], taper(len(br), 0.024 * k, 0.009 * k), "NeonGold", sides=4,
                       cls="neon")
    bud.mark("veins")


# ==========================================================================
# 11. GALACTIC - star speckles and nebula patches across the body, tiny stars circling it
# ==========================================================================
def mut_galactic(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "galaxy")
    bud = _Budget(m, 3400)
    neb = B.pick(rng, _count(B, 0.45, 6, 11), lambda x: (0.4 + _see(x) + 0.3 * max(0.0, x.N.z))
                 * (0.0 if x.head else 1.0), 0.72 * k)
    for i, x in enumerate(neb):
        if not bud.ok(900):
            break
        R = min(0.5 * k, B.thick(x) * 1.1) * rng.uniform(0.85, 1.15)
        if R < 0.12 * k:
            continue
        fr = _frame(x.N, rng)
        _patch(m, B, x.P, x.N, _blob_poly(rng, R, n=12, jag=0.24), 0.018 * k, "Nebula", rng, lift=0.004, frame=fr)
        t1, t2 = fr
        r2 = B.project(x.P + t1 * R * 0.18, x.N, 0.3)
        if r2:
            _patch(m, B, r2[0], x.N, _blob_poly(rng, R * 0.66, n=10, jag=0.28), 0.018 * k, "NebulaLight", rng,
                   lift=0.018 * k, frame=fr)
        r3 = B.project(x.P + t2 * R * 0.18 - t1 * R * 0.1, x.N, 0.3)
        if r3:
            _patch(m, B, r3[0], x.N, _blob_poly(rng, R * 0.34, n=8, jag=0.28), 0.016 * k,
                   ("NeonPink", "NeonCyan", "NeonPurple")[i % 3], rng, lift=0.034 * k, cls="neon", frame=fr)
    bud.mark("nebula")
    # star speckles (more of them on the nebulae)
    for i, x in enumerate(B.pick(rng, _count(B, 1.6, 18, 36), lambda x: 0.4 + _see(x) + (
            1.2 if any((x.P - n.P).length < 0.45 * k for n in neb) else 0.0), 0.26 * k)):
        if not bud.ok(420):
            break
        lift = 0.05 * k
        if i % 3 == 0:
            m.ico(x.P + x.N * lift, 0.03 * k, "NeonWhite", cls="neon", smooth=True)
        else:
            r = (0.09 if i % 3 == 1 else 0.065) * k
            m.extrude(star_poly(r, r * 0.26, 4), 0.02 * k, "Star", loc=x.P + x.N * lift, rot=align(x.N), cls="neon")
    bud.mark("speckles")
    # tiny stars circling the body, with light trails
    rx = min(2.4, (B.mx.x - B.mn.x) * 0.5 + 0.4 * k)
    ry = min(2.4, (B.mx.y - B.mn.y) * 0.5 + 0.4 * k)
    z0, H = max(0.0, B.mn.z), B.H
    T = Matrix.Rotation(math.radians(14), 3, "X") @ Matrix.Rotation(math.radians(-10), 3, "Y")
    oc = None
    for zf in (0.45, 0.35, 0.55, 0.25, 0.65, 0.18):
        c = Vector((B.c.x, B.c.y, z0 + H * zf))
        if not any(B.face_front(c + T @ Vector((math.cos(a) * rx, math.sin(a) * ry, 0)), 0.1)
                   for a in [2 * math.pi * j / 24 for j in range(24)]):
            oc = c
            break
    if oc is None:
        oc = Vector((B.c.x, B.c.y, z0 + H * 0.2))
    ns = 6
    for j in range(ns):
        if not bud.ok(150):
            break
        a0 = 2 * math.pi * (j + 0.3 * rng.random()) / ns
        pts = [oc + T @ Vector((math.cos(a0 - 0.8 * q / 8) * rx, math.sin(a0 - 0.8 * q / 8) * ry, 0))
               for q in range(9)]
        if any(B.face_front(p, 0.1) for p in pts[:3]):
            continue
        m.tube(pts, taper(len(pts), 0.03 * k, 0.004 * k), "NeonWhite" if j % 2 else "NeonCyan", sides=4, cls="neon")
        out = (pts[0] - oc).normalized()
        nn = (out * 0.5 + VIEW).normalized()
        r = (0.15 if j % 2 == 0 else 0.11) * k
        m.extrude(star_poly(r, r * 0.45, 5), 0.05 * k, "Star", loc=pts[0], rot=align(nn), cls="neon")
    bud.mark("orbit")


# ==========================================================================
# 12. CORRUPTED - cyan and magenta voxel cubes drifting off the body, dead-pixel squares on it
# ==========================================================================
PIX = [("Glitch", "paint"), ("Glitch", "paint"), ("NeonCyan", "neon"), ("NeonMagenta", "neon"),
       ("Glitch", "paint"), ("NeonCyan", "neon"), ("NeonMagenta", "neon"), ("NeonWhite", "neon")]
SHAPES = [[(0, 0), (1, 0), (0, 1), (1, 1)], [(0, 0), (1, 0), (2, 0), (1, 1)], [(0, 0), (0, 1), (1, 1), (1, 2)],
          [(0, 0), (1, 0), (1, 1)], [(0, 0), (1, 1), (2, 0), (2, 1)], [(0, 0), (1, 0), (2, 0), (0, 1), (2, 1)]]


def mut_corrupted(m, ctx):
    B = _body(ctx)
    k = B.k
    rng = _rng(ctx, "glitch")
    bud = _Budget(m, 3300)
    body_cols = [c for c in (ctx.dark, ctx.color, ctx.light) if c] or ["Glitch"]
    # the body breaking up into voxels: cubes of its own colour half sunk into the surface
    for i, x in enumerate(B.pick(rng, _count(B, 0.6, 8, 15), lambda x: (0.3 + _see(x)) * (0.0 if x.head else 1.0),
                                 0.55 * k)):
        sz = min(0.26 * k, B.thick(x) * 0.9) * rng.uniform(0.75, 1.0)
        if sz < 0.08 * k:
            continue
        m.box(x.P + x.N * sz * 0.15, (sz, sz, sz), body_cols[i % len(body_cols)], bevel=0.0)
        if i % 3 != 2:
            q = x.P + x.N * sz * 0.5 + Vector((sz * 0.5, -sz * 0.5, sz * 0.5)) * rng.choice((1, -1))
            m.box(q, (sz * 0.5,) * 3, ("NeonCyan", "NeonMagenta")[i % 4 // 2], bevel=0.0, cls="neon")
    bud.mark("chunks")
    # dead-pixel squares stuck on the body (upright pixel grid)
    for i, x in enumerate(B.pick(rng, _count(B, 1.1, 12, 26), lambda x: (0.4 + _see(x)) * (0.12 if x.head else 1.0),
                                 0.4 * k)):
        if not bud.ok(1000):
            break
        px = rng.uniform(0.1, 0.14) * k
        if B.thick(x) < px * 1.1:
            continue
        t1, t2 = _upright(x.N)
        M = _rot_frame(t1, t2, x.N)
        shape = SHAPES[(i + rng.randint(0, 5)) % len(SHAPES)]
        for j, (u, v) in enumerate(shape):
            q = B.project(x.P + (t1 * (u - 0.5) + t2 * (v - 0.5)) * px, x.N, 0.25)
            if q is None or B.in_face(q[0], 0.03):
                continue
            col, cls = PIX[(i * 3 + j + rng.randint(0, 7)) % len(PIX)]
            m.box(q[0] + x.N * 0.015 * k, (px * 0.97, px * 0.97, 0.05 * k), col, rot=M, bevel=0.0, cls=cls)
    bud.mark("pixels")
    # voxel cubes breaking off and drifting away (up and back), shrinking as they go
    for si, x in enumerate(B.pick(rng, 5 if B.area > 12 else 4,
                                  lambda x: max(0.0, x.N.z + 0.3) * (0.3 + max(0.0, x.N.y) + _see(x) * 0.6)
                                  * (0.2 + x.P.z / B.mx.z) * (0.0 if x.head else 1.0), 0.8 * k)):
        if not bud.ok(150):
            break
        d = (x.N * 0.6 + UP * 0.75 + Vector((rng.uniform(-0.35, 0.35), 0.4, 0))).normalized()
        side = d.cross(UP).normalized() if abs(d.z) < 0.95 else SIDE
        for j in range(12):
            s = (0.21 - 0.014 * j) * k
            p = x.P + d * (0.06 + 0.17 * j + 0.012 * j * j) * k + side * math.sin(j * 1.9 + si) * 0.07 * k * min(j, 4)
            if j >= 2 and B.face_front(p, 0.1):
                break
            col, cls = (("NeonCyan", "neon"), ("NeonMagenta", "neon"), ("Glitch", "paint"),
                        ("NeonMagenta", "neon"), ("NeonCyan", "neon"))[(j + si) % 5]
            m.box(p, (s, s, s), col, bevel=0.0, cls=cls)
    bud.mark("voxels")
    # glitch scanlines: short flat neon bands slipping around the body
    for j in range(5):
        if not bud.ok(100):
            break
        zf = 0.18 + 0.14 * j + rng.uniform(-0.05, 0.05)
        a0 = rng.uniform(-80, 100)
        ring = _wisp_ring(B, max(0.0, B.mn.z) + B.H * zf, a0, a0 + rng.uniform(55, 95), 0.03 * k, n=8)
        if any(B.face_front(p, 0.1) for p in ring):
            continue
        m.tube(ring, 0.03 * k, ("NeonCyan", "NeonMagenta")[j % 2], sides=4, cls="neon", sy=0.4)
    bud.mark("scan")


def _back_top(B, ctx):
    """The top of the back, behind the head (for a flame or smoke): (P, N)."""
    hc, hr = Vector(ctx.head_c), ctx.head_r or 0.5
    back = [x for x in B.samples if x.N.z > 0.35 and not x.head and x.P.y > hc.y + 0.6 * hr
            and (x.P - hc).length > 1.25 * hr]
    if back:
        x = max(back, key=lambda x: x.P.z - 0.5 * abs(x.P.x - B.c.x) + 0.15 * (x.P.y - hc.y))
        return x.P, x.N
    return surf(ctx, *(ctx.wings or ((B.c.x, B.c.y, B.c.z), (0, 1, 0.4))))


# ==========================================================================
MUTATIONS = dict(Frozen=mut_frozen, Overgrown=mut_overgrown, Fossilized=mut_fossilized, Shocked=mut_shocked,
                 Moonlit=mut_moonlit, Molten=mut_molten, Crystallized=mut_crystallized, Ghostly=mut_ghostly,
                 Cursed=mut_cursed, Radiant=mut_radiant, Galactic=mut_galactic, Corrupted=mut_corrupted)
# "x<multiplier> income - <look>", from the design data (roster_v04.MUTATIONS)
MUTATION_DESC = {mid: "x%g income - %s" % (mult, look) for mid, _name, mult, _how, look in _SPEC}
MUTATION_ORDER = [mid for mid, *_ in _SPEC if mid in MUTATIONS]

# --------------------------------------------------------------------------
# Suggested Roblox effects for each look (ParticleEmitter + optional PointLight). Kept light: with about
# 150 mutants on screen, each mutant keeps fewer than ~8 particles alive (rate x lifetime) and lights have
# Shadows = false; switch the lights on only for mutants near the camera (e.g. within 60 studs, or the
# player's own garden). Colours are palette swatches (name, hex). Sizes are in studs at Blob scale:
# multiply by the mutant's ScaleTo factor. attach = where to put the Attachment on the kit.
# --------------------------------------------------------------------------
def _pe(texture, colors, rate, lifetime, size, speed, attach, light_emission=0.0, transparency=(0.0, 1.0),
        accel=(0, 0, 0), spread=180, rot_speed=(0, 0), drag=0.0, shape="Box", note=""):
    return dict(texture=texture, colors=colors, rate=rate, lifetime=lifetime, size=size, speed=speed,
                acceleration=accel, spread_angle=spread, rot_speed=rot_speed, drag=drag,
                light_emission=light_emission, transparency=transparency, attach=attach, emitter_shape=shape,
                note=note)


def _light(color, brightness, range_, note=""):
    return dict(kind="PointLight", color=color, brightness=brightness, range=range_, shadows=False, note=note)


ROBLOX_FX = dict(
    Frozen=dict(
        particles=[_pe("soft six-armed snowflake (white, faint blue rim)",
                       [("Snow", "#F7FCFF"), ("IceBlue", "#9ADFFF")],
                       3, (1.6, 2.4), (0.22, 0.1), (0.2, 0.5), "top centre of the body, Box shape the size of the "
                       "footprint", 0.2, (0.1, 1.0), accel=(0, -1.2, 0), rot_speed=(-40, 40))],
        light=None,
        notes="Snow drifting down around it; no light (ice is not a light source)."),
    Overgrown=dict(
        particles=[_pe("small soft glowing pollen dot", [("NeonPink", "#FF3DB8"), ("NeonYellow", "#FFE83D")],
                       2, (2.0, 3.0), (0.12, 0.0), (0.15, 0.4), "body centre, Box shape a bit bigger than the body",
                       0.8, (0.2, 1.0), accel=(0, 0.3, 0)),
                   _pe("tiny leaf silhouette", [("Leaf", "#62C653"), ("LeafLight", "#A6E66F")], 0.5, (2.0, 2.5),
                       (0.2, 0.2), (0.2, 0.4), "top of the body", 0.0, (0.0, 1.0), accel=(0, -0.8, 0),
                       rot_speed=(-90, 90))],
        light=None,
        notes="Pollen floating up from the flowers, now and then a leaf falling."),
    Fossilized=dict(
        particles=[_pe("small dusty grit puff", [("Stone", "#C2BDB1"), ("StoneDark", "#959084")], 1.5, (1.0, 1.5),
                       (0.18, 0.4), (0.1, 0.3), "body centre, Box shape the size of the body", 0.0, (0.5, 1.0),
                       accel=(0, -2.0, 0))],
        light=None,
        notes="Grit trickling off the stone crust. No light."),
    Shocked=dict(
        particles=[_pe("sharp four-point spark", [("NeonYellow", "#FFE83D"), ("NeonWhite", "#F4F7FF")], 5,
                       (0.15, 0.3), (0.3, 0.0), (4, 7), "body centre, Box shape the size of the body", 1.0,
                       (0.0, 0.3), drag=6, note="emit in bursts of 4-6 every 0.6-1.5 s instead of a steady rate")],
        light=_light(("NeonYellow", "#FFE83D"), 1.4, 7,
                     "flicker it gently: a new random brightness 0.6..1.6 every 0.35 s (never more than 3 "
                     "changes a second); steady at 1.0 with Reduced Motion"),
        notes="Spark bursts plus a flickering yellow light (the light flicker is the cheapest strong effect)."),
    Moonlit=dict(
        particles=[_pe("soft round glow", [("NeonWhite", "#F4F7FF"), ("Lunar", "#D8DBEF")], 1.5, (3.0, 4.0),
                       (0.16, 0.04), (0.1, 0.25), "body centre, Box shape a bit bigger than the body", 1.0,
                       (0.3, 1.0), accel=(0, 0.15, 0))],
        light=_light(("Lunar", "#D8DBEF"), 0.6, 6),
        notes="More motes drifting slowly upward; a soft silver glow."),
    Molten=dict(
        particles=[_pe("small soft ember dot", [("NeonOrange", "#FF7A1A"), ("NeonYellow", "#FFE83D")], 4,
                       (0.8, 1.4), (0.14, 0.0), (1.0, 2.0), "top of the body", 1.0, (0.0, 1.0), accel=(0, 2.0, 0),
                       spread=25),
                   _pe("soft smoke puff", [("Ash", "#4A4552")], 1, (1.2, 1.8), (0.4, 1.0), (0.4, 0.8),
                       "top of the body", 0.0, (0.6, 1.0), accel=(0, 0.6, 0), spread=20, rot_speed=(-30, 30))],
        light=_light(("NeonOrange", "#FF7A1A"), 1.0, 6, "a slow pulse (0.7..1.1, 1.5 s) reads as heat"),
        notes="Embers and a thin smoke rising, warm orange light."),
    Crystallized=dict(
        particles=[_pe("four-point twinkle star", [("NeonPink", "#FF3DB8"), ("NeonCyan", "#2EF2FF"),
                                                    ("NeonWhite", "#F4F7FF")], 2, (0.4, 0.7),
                       (0.0, 0.35), (0, 0), "upper back (where the clusters grow), Box shape over the back", 1.0,
                       (0.0, 0.2), note="size as a NumberSequence 0 -> 0.35 -> 0 so each glint pops")],
        light=_light(("CrystalPink", "#F7A8FF"), 0.5, 5),
        notes="Glints popping on the crystals."),
    Ghostly=dict(
        particles=[_pe("soft curled wisp", [("GlassTint", "#D6F7FF"), ("NeonMint", "#3DFFB5")], 2, (1.5, 2.5),
                       (0.4, 0.8), (0.3, 0.6), "on the back, at the ghost flame", 0.6, (0.4, 1.0), accel=(0, 0.6, 0),
                       spread=30, rot_speed=(-30, 30))],
        light=_light(("NeonMint", "#3DFFB5"), 0.6, 6),
        notes="Wisps rising from the ghost flame; optional: tween the Mutation part's Transparency 0..0.3 "
              "slowly for a fading look."),
    Cursed=dict(
        particles=[_pe("soft smoke puff", [("VoidPurple", "#4B2380"), ("Purple", "#A86BFF")], 2, (1.5, 2.0),
                       (0.4, 1.0), (0.4, 0.8), "top of the back", 0.3, (0.4, 1.0), accel=(0, 0.8, 0), spread=25,
                       rot_speed=(-40, 40)),
                   _pe("glowing rune glyph", [("NeonPurple", "#B04DFF")], 0.5, (1.0, 1.4), (0.35, 0.35),
                       (0.4, 0.6), "body centre, Box shape the size of the body", 1.0, (0.0, 1.0), spread=180)],
        light=_light(("NeonPurple", "#B04DFF"), 0.7, 6),
        notes="Purple smoke curling up and a rune now and then floating off."),
    Radiant=dict(
        particles=[_pe("four-point twinkle star", [("NeonGold", "#FFC93D"), ("GoldLight", "#FFE58A")], 3,
                       (0.6, 1.0), (0.3, 0.0), (0.5, 1.0), "the corona centre (behind the head), Sphere shape the "
                       "corona radius", 1.0, (0.0, 1.0), shape="Sphere")],
        light=_light(("NeonGold", "#FFC93D"), 1.2, 8),
        notes="Sparkles off the corona and a warm gold light. Optional: slowly spin the corona (it is centred "
              "behind the head) - only if it gets its own part."),
    Galactic=dict(
        particles=[_pe("four-point twinkle star", [("Star", "#FFF3A6"), ("NeonCyan", "#2EF2FF"),
                                                    ("NeonPink", "#FF3DB8")], 3, (0.8, 1.5), (0.0, 0.3),
                       (0.1, 0.3), "body centre, Box shape a bit bigger than the body", 1.0, (0.0, 0.3),
                       note="size as a NumberSequence 0 -> 0.3 -> 0")],
        light=_light(("NebulaLight", "#6A2DB8"), 0.6, 6),
        notes="Twinkling stars all around it and a violet glow."),
    Corrupted=dict(
        particles=[_pe("hard-edged square pixel", [("NeonCyan", "#2EF2FF"), ("NeonMagenta", "#FF00D4"),
                                                   ("Glitch", "#101014")], 5, (0.5, 1.0), (0.2, 0.2), (0.5, 1.5),
                       "top of the back", 1.0, (0.0, 0.0), accel=(0, 1.0, 0), spread=60,
                       note="Transparency 0 until the very end, then 1 (pixels blink out, no fade)")],
        light=_light(("NeonMagenta", "#FF00D4"), 0.6, 5, "dip it to 0.2 for 0.15 s every 1-3 s; steady with Reduced Motion"),
        notes="Pixels breaking off upward. Optional cheap glitch: every 1-3 s move the Mutation part 0.1 stud "
              "sideways for one frame."),
)
