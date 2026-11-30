"""Shared helpers for the AFTERSKY item generators (Items/Starstones, Materials, Boss_Trophies,
Currency_Special, Consumables).  Only builds on the public kit; core.py / materials.py are untouched.

Highlights
  gem(...)          faceted / cabochon / crystal stones with per-facet tone materials, chips, cracks, asterism
  surface_path(...) a polyline that crawls over a mesh surface (cracks, glowing veins, lightning)
  rope(...)         twisted multi-strand rope / braid along any path
  vessel(...)       lathe bottle split at a fill line into glass + liquid (liquid may be glow_*)
  heap(...)         a low natural pile (dust, ash, powder)
"""
import sys, os, math, random
ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source"
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import bpy, bmesh
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from aftersky_kit import core as K
from aftersky_kit import materials as MAT
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet, wedge,
                               skin_body, smooth, add_noise, subdivide, bend, taper, move, dup, mirror, safe_name)


# ----------------------------------------------------------------------------------------
# colour helpers (sRGB hex strings)
# ----------------------------------------------------------------------------------------
def _h2t(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _t2h(t):
    return "".join("%02x" % max(0, min(255, int(round(c)))) for c in t)


def hmix(a, b, t):
    A, B = _h2t(a), _h2t(b)
    return _t2h([x * (1 - t) + y * t for x, y in zip(A, B)])


def hshade(a, k):
    return _t2h([c * k for c in _h2t(a)])


HIGH = (0.85, -1.05, 1.35)     # preview camera for flat-lying piles (the model itself stays flat)


def nb(ob):
    """skip the export auto-bevel on a small detail part (saves triangles)"""
    ob["ak_nobevel"] = True
    return ob


def mat(name, kind, hexc, **p):
    """define a preset once (idempotent) and return its name"""
    if name not in MAT.PRESETS:
        K.define_material(name, kind, hexc, **p)
    return name


# ----------------------------------------------------------------------------------------
# raw mesh helpers
# ----------------------------------------------------------------------------------------
def from_bm(bm, color, name="part", hard=True, recalc=True, nobevel=False):
    ob = K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), None, recalc=recalc, hard=hard)
    if nobevel:
        ob["ak_nobevel"] = True
    return ob


def mesh(verts, faces, color, name="mesh", hard=True, nobevel=False):
    bm = bmesh.new()
    vv = [bm.verts.new(v) for v in verts]
    for f in faces:
        try:
            bm.faces.new([vv[i] for i in f])
        except ValueError:
            pass
    return from_bm(bm, color, name, hard=hard, nobevel=nobevel)


def add_materials(ob, names):
    """give an object extra material slots; returns slot indices"""
    idx = []
    for n in names:
        m = MAT.material(n)
        if m.name not in [x.name for x in ob.data.materials if x]:
            ob.data.materials.append(m)
        idx.append([x.name for x in ob.data.materials].index(m.name))
    return idx


def bvh(ob):
    me = ob.data
    return BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])


def surface_points(ob, count, seed=0, zmin=-1e9, zmax=1e9, normal_min_z=-2.0):
    """area-weighted random points on a mesh: [(point, normal)]"""
    rnd = random.Random(seed)
    me = ob.data
    me.calc_loop_triangles()
    tris = []
    for lt in me.loop_triangles:
        a, b, c = (me.vertices[i].co for i in lt.vertices)
        n = (b - a).cross(c - a)
        ar = n.length / 2
        if ar <= 1e-9:
            continue
        cen = (a + b + c) / 3
        if not (zmin <= cen.z <= zmax) or n.normalized().z < normal_min_z:
            continue
        tris.append((ar, a.copy(), b.copy(), c.copy(), n.normalized()))
    if not tris:
        return []
    tot = sum(t[0] for t in tris)
    out = []
    for _ in range(count):
        r = rnd.uniform(0, tot)
        acc = 0
        for ar, a, b, c, n in tris:
            acc += ar
            if acc >= r:
                u, v = rnd.random(), rnd.random()
                if u + v > 1:
                    u, v = 1 - u, 1 - v
                out.append((a + (b - a) * u + (c - a) * v, n))
                break
    return out


def surface_path(ob, start, direction, length, step=0.03, sink=0.0, wander=0.0, seed=0, tree=None,
                 zmin=-1e9, gravity=0.0):
    """Crawl over the surface of ob from `start`, heading along `direction` (projected onto the tangent
    plane each step). wander = random turning (radians/step). gravity pulls the heading toward -Z.
    sink moves each point that far INTO the surface along the normal (so a tube of radius r with
    sink ~0.4r sits half-embedded, like a crack or an inlaid vein)."""
    tree = tree or bvh(ob)
    rnd = random.Random(seed)
    p, n, _, _ = tree.find_nearest(Vector(start))
    if p is None:
        return []
    d = Vector(direction).normalized()
    pts = [(p.copy(), n.copy())]
    walked = 0.0
    while walked < length:
        dt = d - n * d.dot(n)
        if dt.length < 1e-4:
            dt = Vector((0, 0, -1)) - n * (-n.z)
            if dt.length < 1e-4:
                break
        dt.normalize()
        if wander:
            ax = n
            ang = rnd.uniform(-wander, wander)
            dt = (Matrix.Rotation(ang, 3, ax) @ dt).normalized()
        if gravity:
            dt = (dt + Vector((0, 0, -gravity))).normalized()
        q = p + dt * step
        p2, n2, _, _ = tree.find_nearest(q)
        if p2 is None or (p2 - p).length < step * 0.2:
            break
        d = (p2 - p).normalized()
        p, n = p2, n2
        if p.z < zmin:
            break
        pts.append((p.copy(), n.copy()))
        walked += step
    return [tuple(q - nn * sink) for q, nn in pts]


def top_point(ob, xy=(0, 0)):
    tree = bvh(ob)
    loc, nrm, _, _ = tree.ray_cast(Vector((xy[0], xy[1], 50)), Vector((0, 0, -1)))
    return loc, nrm, tree


def vein(ob, start, direction, length, radius, color, step=None, sink=0.45, wander=0.25, seed=0, tree=None,
         taper_end=True, segs=6, gravity=0.0):
    """a tube crawling over ob's surface (crack / glowing vein / inlay)"""
    step = step or max(radius * 2.5, 0.012)
    pts = surface_path(ob, start, direction, length, step, sink=radius * sink, wander=wander, seed=seed, tree=tree,
                       gravity=gravity)
    if len(pts) < 3:
        return None
    rr = [radius * (1.0 - 0.75 * (i / (len(pts) - 1)) if taper_end else 1.0) for i in range(len(pts))]
    if taper_end:
        rr[0] *= 0.6
    return tube(pts, rr, color=color, segs=segs, name="vein")


def branching_cracks(ob, color, radius, count=3, length=0.4, seed=0, zmin=-1e9, sink=0.45, segs=5, branch=True,
                     wander=0.5, normal_min_z=-2.0, zmax=1e9, gravity=0.0):
    """random crack network over a surface"""
    rnd = random.Random(seed)
    tree = bvh(ob)
    parts = []
    for k, (p, n) in enumerate(surface_points(ob, count, seed=seed, zmin=zmin, zmax=zmax, normal_min_z=normal_min_z)):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)))
        v = vein(ob, p, d, length * rnd.uniform(0.6, 1.2), radius, color, sink=sink, wander=wander,
                 seed=seed * 31 + k, tree=tree, segs=segs, gravity=gravity)
        if v:
            parts.append(v)
            if branch:
                me = v.data
                mid = me.vertices[len(me.vertices) // 2].co.copy()
                v2 = vein(ob, mid, Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))),
                          length * 0.45, radius * 0.7, color, sink=sink, wander=wander, seed=seed * 17 + k, tree=tree,
                          segs=segs)
                if v2:
                    parts.append(v2)
    return parts


# ----------------------------------------------------------------------------------------
# outlines
# ----------------------------------------------------------------------------------------
def resample(poly, n, start_frac=0.0):
    """resample a closed polygon [(x,y)] to n points evenly by perimeter"""
    P = [Vector((x, y)) for x, y in poly]
    segs = [(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]
    lens = [(b - a).length for a, b in segs]
    tot = sum(lens)
    out = []
    for k in range(n):
        t = ((k / n + start_frac) % 1.0) * tot
        for (a, b), L in zip(segs, lens):
            if t <= L or (a, b) == segs[-1]:
                u = 0 if L == 0 else min(t / L, 1)
                q = a + (b - a) * u
                out.append((q.x, q.y))
                break
            t -= L
    return out


def outline(shape, n, w, l=None, seed=0):
    """closed girdle outline (n points, CCW) of a gem shape, width w along X, length l along Y"""
    l = l or w
    a, b = w / 2, l / 2
    pts = []
    if shape in ("round", "oval"):
        for k in range(n):
            t = 2 * math.pi * k / n
            pts.append((a * math.cos(t), b * math.sin(t)))
    elif shape == "cushion":
        for k in range(n):
            t = 2 * math.pi * k / n + math.pi / n
            c, s = math.cos(t), math.sin(t)
            pts.append((a * math.copysign(abs(c) ** 0.5, c), b * math.copysign(abs(s) ** 0.5, s)))
    elif shape == "marquise":
        for k in range(n):
            t = 2 * math.pi * k / n
            c, s = math.cos(t), math.sin(t)
            pts.append((a * math.copysign(abs(s) ** 1.7, s), b * c))
    elif shape == "pear":
        for k in range(n):
            t = 2 * math.pi * k / n
            c, s = math.cos(t), math.sin(t)
            e = 1.7 if c > 0 else 1.0
            pts.append((a * math.copysign(abs(s) ** e, s), b * c * (1.0 if c > 0 else 0.8) + b * 0.1))
    elif shape == "trillion":
        cs = [Vector((math.cos(math.radians(90 + 120 * i)), math.sin(math.radians(90 + 120 * i)))) * a for i in range(3)]
        m = n // 3
        for i in range(3):
            A, B = cs[i], cs[(i + 1) % 3]
            mid = (A + B) / 2
            outn = mid.normalized()
            for j in range(m):
                u = j / m
                q = A + (B - A) * u + outn * (math.sin(math.pi * u) * a * 0.16)
                pts.append((q.x, q.y))
    elif shape in ("emerald", "octagon"):
        c = min(a, b) * (0.32 if shape == "emerald" else 0.42)
        poly = [(a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c), (-a + c, -b), (a - c, -b)]
        pts = poly if n <= 8 else resample(poly, n)
    elif shape == "square":
        c = min(a, b) * 0.1
        poly = [(a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c), (-a + c, -b), (a - c, -b)]
        pts = poly if n <= 8 else resample(poly, n)
    elif shape == "hex":
        for k in range(6):
            t = math.radians(60 * k + 30)
            pts.append((a * math.cos(t), b * math.sin(t)))
        if n > 6:
            pts = resample(pts, n)
    return pts


def star_poly(points=5, r_out=1.0, r_in=0.45, rot=90.0):
    out = []
    for k in range(points * 2):
        r = r_out if k % 2 == 0 else r_in
        t = math.radians(rot + 180.0 * k / points)
        out.append((r * math.cos(t), r * math.sin(t)))
    return out


# ----------------------------------------------------------------------------------------
# gems
# ----------------------------------------------------------------------------------------
def gem_mesh(outl, rings, jitter=0.0, seed=0):
    """outl: closed outline [(x,y)]; rings: bottom->top list of (sx, sy, z, offset) where offset=True puts the
    ring's vertices at the outline edge midpoints (brilliant-style triangles). sx = 0 and sy = 0 makes a point.
    Returns a closed bmesh."""
    rnd = random.Random(seed)
    n = len(outl)
    P = [Vector((x, y, 0)) for x, y in outl]
    M = [(P[i] + P[(i + 1) % n]) / 2 for i in range(n)]
    bm = bmesh.new()
    R = []
    for (sx, sy, z, off) in rings:
        if sx <= 1e-6 and sy <= 1e-6:
            R.append(("pt", [bm.verts.new((0, 0, z))]))
            continue
        base = M if off else P
        ring = []
        for q in base:
            v = Vector((q.x * sx, q.y * sy, z))
            if jitter:
                v += Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1) * 0.6)) * jitter
            ring.append(bm.verts.new(v))
        R.append(("B" if off else "A", ring))

    def F(*vs):
        try:
            bm.faces.new(vs)
        except ValueError:
            pass

    for (ta, a), (tb, b) in zip(R[:-1], R[1:]):
        if ta == "pt" and tb == "pt":
            continue
        if ta == "pt":
            for i in range(n):
                F(a[0], b[(i + 1) % n], b[i])
            continue
        if tb == "pt":
            for i in range(n):
                F(a[i], a[(i + 1) % n], b[0])
            continue
        for i in range(n):
            j = (i + 1) % n
            if ta == tb:
                F(a[i], a[j], b[j], b[i])
            elif ta == "A" and tb == "B":
                F(a[i], a[j], b[i])
                F(b[i], a[j], b[j])
            else:  # B -> A
                F(b[i - 1], a[i], b[i])
                F(a[i], a[j], b[i])
    if R[0][0] != "pt":
        F(*reversed(R[0][1]))
    if R[-1][0] != "pt":
        F(*R[-1][1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def chip_cuts(bm, count, size, seed=0, depth=(0.05, 0.14), zrange=(-0.55, 0.45)):
    """slice off random corners (planar chips). Returns the list of new cap faces."""
    rnd = random.Random(seed)
    caps = []
    for k in range(count):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.7, 0.9))).normalized()
        if zrange:
            d.z = max(min(d.z, zrange[1]), zrange[0])
            d.normalize()
        far = max(v.co.dot(d) for v in bm.verts)
        co = d * (far - size * rnd.uniform(*depth))
        nrm = (d + Vector((rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), rnd.uniform(-.3, .3)))).normalized()
        geom = list(bm.verts) + list(bm.edges) + list(bm.faces)
        res = bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-5, plane_co=co, plane_no=nrm, clear_outer=True)
        bnd = [e for e in bm.edges if e.is_boundary]
        if bnd:
            r = bmesh.ops.holes_fill(bm, edges=bnd, sides=0)
            caps += r["faces"]
    caps = [f for f in caps if f.is_valid]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return caps


GEM_BASE = {"ruby": "a8162a", "sapphire": "1d48a8", "emerald": "1b8a4c", "topaz": "cf7a0e", "amethyst": "7a3db0",
            "onyx": "141217", "opal": "cfdcdc", "diamond": "e4f0fb"}


def gem_tones(gtype, clarity):
    """-> (dark, mid, light, chip) preset names for a gem type at clarity 0 (cloudy) .. 3 (perfect)"""
    base = GEM_BASE[gtype]
    cloud = [0.42, 0.24, 0.08, 0.0][clarity]
    rough = [0.42, 0.24, 0.09, 0.03][clarity]
    milky = "8e8c88" if gtype not in ("onyx",) else "3a383c"
    b = hmix(base, milky, cloud)
    if gtype == "diamond":
        dark, mid, light = hmix("56606c", milky, cloud), hmix("c4d2de", milky, cloud * 0.6), "fbfdff"
    elif gtype == "onyx":
        dark, mid, light = "070609", b, hmix("44424a", milky, cloud)
    elif gtype == "opal":
        dark, mid, light = hmix("9fb2b0", milky, cloud), b, "f4f8f4"
    else:
        dark = hshade(b, 0.42)
        mid = b
        light = hmix(b, "ffffff", 0.38 - cloud * 0.3)
    if clarity == 3 and gtype not in ("onyx", "diamond", "opal"):
        mid = hmix(mid, hshade(mid, 1.25), 0.5)
    pre = f"itm_{gtype}_{clarity}_"
    return (mat(pre + "d", "gem", dark, rough=rough), mat(pre + "m", "gem", mid, rough=rough),
            mat(pre + "l", "gem", light, rough=rough * 0.8),
            mat(pre + "chip", "gem", hmix(light, "d8d8d4", 0.5), rough=0.55))


def tone_faces(ob, tones, chip_faces_idx=(), chip_tone=None, seed=0, light_dir=(-0.4, -0.6, 0.7), smooth_gem=False):
    """assign per-facet tone materials (simulated internal reflections of a cut stone)"""
    slots = add_materials(ob, list(tones) + ([chip_tone] if chip_tone else []))
    rnd = random.Random(seed)
    L = Vector(light_dir).normalized()
    chip_set = set(chip_faces_idx)
    for p in ob.data.polygons:
        if p.index in chip_set and chip_tone:
            p.material_index = slots[-1]
            continue
        if smooth_gem:
            p.material_index = slots[1]
            continue
        v = 0.55 * p.normal.dot(L) + 0.45 * rnd.uniform(-1, 1)
        if p.normal.z > 0.97:          # table: mid / light
            v = 0.25
        p.material_index = slots[0] if v < -0.15 else (slots[2] if v > 0.35 else slots[1])
    ob.data.update()


def gem(outl, rings, gtype, clarity, jitter=0.0, chips=0, size=1.0, seed=0, flat=True, smooth_gem=False,
        name="gem"):
    """full stone: geometry + chips + tone materials. Returns (object, chip_count)"""
    bm = gem_mesh(outl, rings, jitter=jitter, seed=seed)
    caps = chip_cuts(bm, chips, size, seed=seed + 7) if chips else []
    bm.faces.index_update()
    cap_idx = [f.index for f in caps if f.is_valid]
    if flat:
        bmesh.ops.split_edges(bm, edges=list(bm.edges))
    tones = gem_tones(gtype, clarity)
    ob = from_bm(bm, tones[1], name, hard=not flat, recalc=False, nobevel=flat)
    tone_faces(ob, tones[:3], cap_idx, tones[3], seed=seed, smooth_gem=smooth_gem)
    if not flat:
        ob["ak_hard"] = False
    return ob


# ----------------------------------------------------------------------------------------
# rope / coils / misc shapes
# ----------------------------------------------------------------------------------------
def helix(radius, pitch, turns, z0=0.0, n_per_turn=24, phase=0.0, r_end=None):
    pts = []
    N = max(int(turns * n_per_turn), 2)
    for k in range(N + 1):
        t = k / N
        a = phase + 2 * math.pi * turns * t
        r = radius if r_end is None else radius + (r_end - radius) * t
        pts.append((r * math.cos(a), r * math.sin(a), z0 + pitch * turns * t))
    return pts


def rope(path, radius, color, strands=3, twist=6.0, segs=6, smooth_n=3, name="rope"):
    """twisted rope along a path: `strands` tubes wound around the centreline (twist = turns per stud)"""
    pts = K.smooth_path(path, smooth_n) if smooth_n and len(path) >= 3 else [tuple(p) for p in path]
    fr = K._frames(pts)
    out = []
    sr = radius * (0.55 if strands > 1 else 1.0)
    off = radius - sr * 0.85 if strands > 1 else 0.0
    for s in range(strands):
        sp = []
        dist = 0.0
        prev = None
        for (p, t, n, b) in fr:
            if prev is not None:
                dist += (p - prev).length
            prev = p
            a = 2 * math.pi * (s / strands + twist * dist)
            sp.append(tuple(p + (n * math.cos(a) + b * math.sin(a)) * off))
        out.append(tube(sp, sr, color=color, segs=segs, name=name))
    return out


def heap(r, h, color, seed=0, loc=(0, 0, 0), jitter=0.16, subdiv=3, name="heap"):
    """a low natural pile with a flat bottom sitting on loc.z"""
    ob = rock(r, color=color, seed=seed, subdiv=subdiv, jitter=jitter, name=name)
    me = ob.data
    for v in me.vertices:
        z = v.co.z
        if z < 0:
            v.co.z = z * 0.06
        else:
            v.co.z = z * (h / r)
        # spread the base a little
        f = 1.0 + 0.15 * max(0.0, 1.0 - v.co.z / max(h, 1e-6))
        v.co.x *= f
        v.co.y *= f
    me.update()
    move(ob, loc=(loc[0], loc[1], loc[2] + r * 0.06 * 0.5))
    return ob


def vessel(profile, fill_z, glass="glass", liquid="water", segs=24, loc=(0, 0, 0), rot=(0, 0, 0), name="vessel"):
    """lathe vessel split at fill_z: liquid colour below (as if seen through the glass), glass above.
    Returns [liquid_part, glass_part] (either may be None)."""
    lower, upper = [], []
    for i, (r, z) in enumerate(profile):
        if z <= fill_z:
            lower.append((r, z))
        if z >= fill_z:
            upper.append((r, z))
    for i in range(len(profile) - 1):
        (r0, z0), (r1, z1) = profile[i], profile[i + 1]
        if (z0 - fill_z) * (z1 - fill_z) < 0:
            t = (fill_z - z0) / (z1 - z0)
            rf = r0 + (r1 - r0) * t
            lower.append((rf, fill_z))
            upper.insert(0, (rf, fill_z))
    out = []
    if len(lower) >= 2:
        lq = lathe(lower, loc=loc, rot=rot, color=liquid, segs=segs, name=name + "_liq")
        lq["ak_nobevel"] = True
        out.append(lq)
    else:
        out.append(None)
    if len(upper) >= 2:
        gl = lathe(upper, loc=loc, rot=rot, color=glass, segs=segs, name=name + "_glass")
        gl["ak_nobevel"] = True
        out.append(gl)
    else:
        out.append(None)
    return out


def hex_bolt(length=0.5, d=0.12, loc=(0, 0, 0), rot=(0, 0, 0), color="rust", threads=True, head=True):
    """hex-head bolt along +Z from the head (head at z=0)"""
    parts = []
    hh = d * 0.65
    if head:
        parts.append(cyl(d * 0.95, hh, loc=(0, 0, hh / 2), color=color, segs=6))
        parts.append(nb(cyl(d * 0.9, 0.012, loc=(0, 0, hh + 0.004), color=color, segs=12)))   # washer face
    parts.append(nb(cyl(d / 2, length, loc=(0, 0, hh + length / 2), color=color, segs=10)))
    if threads:
        tl = length * 0.6
        hp = helix(d / 2, d * 0.3, tl / (d * 0.3), z0=hh + length - tl, n_per_turn=8)
        parts.append(tube(hp, d * 0.075, color=color, segs=4, caps=True, name="thread"))
    for p in parts:
        move(p, rot=rot, loc=loc)
    return parts


def revolve(profile, color, segs=24, loc=(0, 0, 0), rot=(0, 0, 0), name="rev", closed=True, scale=None):
    """revolve a CLOSED cross-section [(r, z), ...] around Z with no caps (rings, nuts, washers, rims)"""
    bm = bmesh.new()
    rings = []
    for (r, z) in profile:
        rings.append([bm.verts.new((math.cos(2 * math.pi * k / segs) * r, math.sin(2 * math.pi * k / segs) * r, z))
                      for k in range(segs)])
    m = len(rings)
    for i in range(m if closed else m - 1):
        a, b = rings[i], rings[(i + 1) % m]
        for k in range(segs):
            bm.faces.new((a[k], a[(k + 1) % segs], b[(k + 1) % segs], b[k]))
    ob = K._finish(bm, name, color, loc, rot, scale)
    return ob


def hex_nut(d=0.12, loc=(0, 0, 0), rot=(0, 0, 0), color="rust"):
    h = d * 0.35
    # hex outer (6 segs) needs a separate ring: build the outer prism + inner bore
    o = revolve([(d * 0.5, -h), (d * 1.0, -h), (d * 1.0, h), (d * 0.5, h)], color, segs=6, name="nut")
    move(o, rot=rot, loc=loc)
    return o


def washer(r=0.12, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", t=0.02):
    return revolve([(r * 0.45, -t / 2), (r, -t / 2), (r, t / 2), (r * 0.45, t / 2)], color, segs=18, loc=loc, rot=rot,
                   name="washer")


def cork(r_bot, r_top, h, loc=(0, 0, 0), rot=(0, 0, 0)):
    c = cyl(r_bot, h, r_top=r_top, loc=loc, rot=rot, color=mat("itm_cork", "wood", "9c7650"), segs=14)
    return c


def feather(length=1.0, width=0.22, loc=(0, 0, 0), rot=(0, 0, 0), color="feather", quill="bone_white", curve=12,
            split=True, seed=0, tip_glow=None):
    """a flight feather lying in the XZ plane along +Z: quill + two vanes"""
    rnd = random.Random(seed)
    parts = []
    L = length
    q = tube([(0, 0, -0.12 * L), (0, 0, 0.2 * L), (0, 0, 0.6 * L), (0, 0, 0.98 * L)],
             [0.018 * L, 0.016 * L, 0.011 * L, 0.003 * L], color=quill, segs=8, smooth=3, name="quill")
    parts.append(q)
    for side in (-1, 1):
        o = []
        n = 9
        for i in range(n + 1):
            u = i / n
            z = L * (0.05 + 0.93 * u)
            w = width * (0.55 + 0.45 * math.sin(math.pi * min(1.0, u * 1.05))) * (1 - u ** 3)
            if side == 1:
                w *= 0.7
            if split and 0.3 < u < 0.8 and i % 3 == 1:
                w *= 0.8
            o.append((side * w, z))
        outl = [(0.0, 0.05 * L)] + o + [(0.0, 0.99 * L)]
        if side == -1:
            outl = list(reversed(outl))
        v = slab(outl, thickness=0.012 * L, color=color, name="vane")
        move(v, rot=(90, 0, 0))   # XY slab -> XZ plane
        parts.append(v)
    for p in parts:
        subdivide(p, 2)
        bend(p, "Z", "Y", curve)
        move(p, rot=rot, loc=loc)
    return parts


def gear_outline(teeth, r_root, r_tip, tooth_frac=0.45, n_per=4):
    pts = []
    for k in range(teeth):
        a0 = 2 * math.pi * k / teeth
        da = 2 * math.pi / teeth
        w = da * tooth_frac
        for (a, r) in ((a0, r_root), (a0 + (da - w) / 2 - w * 0.12, r_root), (a0 + (da - w) / 2 + w * 0.12, r_tip),
                       (a0 + (da + w) / 2 - w * 0.12, r_tip), (a0 + (da + w) / 2 + w * 0.12, r_root)):
            pts.append((r * math.cos(a), r * math.sin(a)))
    return pts


def ring_slab(r_in, r_out, t, color, segs=32, loc=(0, 0, 0), rot=(0, 0, 0), name="ring"):
    """flat washer / ring"""
    return revolve([(r_in, -t / 2), (r_out, -t / 2), (r_out, t / 2), (r_in, t / 2)], color, segs=segs, loc=loc, rot=rot,
                   name=name)


def sparkle(r, color="glow_star", loc=(0, 0, 0), rot=(0, 0, 0), points=4, thick=None, inner=0.28):
    """a 4/5/6-point star twinkle (slab) for glow accents"""
    s = slab(star_poly(points, r, r * inner, rot=90), thickness=thick or r * 0.25, color=color, name="sparkle")
    move(s, rot=rot, loc=loc)
    return s


def strap_ring(R, w, t, color, loc=(0, 0, 0), rot=(0, 0, 0), segs=28, scale=None):
    """band wrapped around something (a ring of width w along Z and thickness t outside radius R)"""
    o = revolve([(R, -w / 2), (R + t, -w / 2), (R + t, w / 2), (R, w / 2)], color, segs=segs, name="strap", scale=scale)
    move(o, rot=rot, loc=loc)
    return o


# ----------------------------------------------------------------------------------------
# more shapes
# ----------------------------------------------------------------------------------------
def rand_poly(n, rx, ry, seed=0, irregular=0.35):
    rnd = random.Random(seed)
    angs = sorted(rnd.uniform(0, 2 * math.pi) for _ in range(n))
    return [(math.cos(a) * rx * rnd.uniform(1 - irregular, 1), math.sin(a) * ry * rnd.uniform(1 - irregular, 1))
            for a in angs]


def curved_shard(R, t, arc_deg, h, color, seed=0, n=7, name="shard"):
    """a piece of bottle glass: a jagged patch of a cylindrical shell (radius R, thickness t)"""
    rnd = random.Random(seed)
    cols = n
    bot = [h * rnd.uniform(0.0, 0.35) for _ in range(cols)]
    top = [h * rnd.uniform(0.65, 1.0) for _ in range(cols)]
    top[0] = top[-1] = (top[0] + bot[0]) / 2 + h * 0.1
    bot[0] = bot[-1] = top[0] - h * 0.15
    bm = bmesh.new()
    rows = []
    for i in range(cols):
        a = math.radians(-arc_deg / 2 + arc_deg * i / (cols - 1))
        ring = []
        for (rr, z) in ((R, bot[i]), (R, top[i]), (R - t, top[i]), (R - t, bot[i])):
            ring.append(bm.verts.new((math.cos(a) * rr, math.sin(a) * rr, z - h / 2)))
        rows.append(ring)
    for i in range(cols - 1):
        a, b = rows[i], rows[i + 1]
        for k in range(4):
            bm.faces.new((a[k], a[(k + 1) % 4], b[(k + 1) % 4], b[k]))
    bm.faces.new(list(reversed(rows[0])))
    bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = from_bm(bm, color, name, hard=True, recalc=False)
    move(ob, loc=(-R + t / 2, 0, 0))   # centre the shard on the origin (outer face toward +X)
    return ob


def holed_slab(outer_pts, inner_r, t, color, inner_pts=None, name="holed"):
    """flat slab with one central hole (gears, rims, bezels): outer outline + inner circle (same vertex count)"""
    n = len(outer_pts)
    if inner_pts is None:
        inner_pts = []
        for x, y in outer_pts:
            a = math.atan2(y, x)
            inner_pts.append((math.cos(a) * inner_r, math.sin(a) * inner_r))
    bm = bmesh.new()
    h = t / 2
    ot = [bm.verts.new((x, y, h)) for x, y in outer_pts]
    ob_ = [bm.verts.new((x, y, -h)) for x, y in outer_pts]
    it = [bm.verts.new((x, y, h)) for x, y in inner_pts]
    ib = [bm.verts.new((x, y, -h)) for x, y in inner_pts]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((ot[i], ot[j], it[j], it[i]))
        bm.faces.new((ob_[j], ob_[i], ib[i], ib[j]))
        bm.faces.new((ob_[i], ob_[j], ot[j], ot[i]))
        bm.faces.new((ib[j], ib[i], it[i], it[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return from_bm(bm, color, name, recalc=False)


def shell_bowl(rx, ry, rz, thick, color, inner_color=None, segs=24, rings=12, ribs=0, rib_amp=0.0, seed=0,
               name="bowl"):
    """open half-ellipsoid bowl (opening up), solid wall. inner_color paints the inside faces."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    for v in bm.verts:
        if ribs:
            a = math.atan2(v.co.y, v.co.x)
            f = 1.0 + rib_amp * max(0.0, math.cos(a * ribs)) * min(1.0, -v.co.z * 1.5 + 0.1)
            v.co.x *= f
            v.co.y *= f
        v.co.x *= rx
        v.co.y *= ry
        v.co.z *= rz
    geom = list(bm.verts) + list(bm.edges) + list(bm.faces)
    bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-6, plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_outer=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    res = bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = from_bm(bm, color, name, hard=False, recalc=False)
    if inner_color:
        sl = add_materials(ob, [inner_color])[0]
        for p in ob.data.polygons:
            c = p.center
            if p.normal.dot(Vector((0, 0, rz * 0.3)) - c) > 0 and c.z < -thick * 0.2:
                p.material_index = sl
    return ob


def chain(path, link_r, wire_r, color, name="chain", spacing=None):
    """chain of alternating torus links along a polyline"""
    pts = K.smooth_path(path, 4) if len(path) >= 3 else path
    # resample by arc length
    P = [Vector(p) for p in pts]
    L = [0.0]
    for a, b in zip(P[:-1], P[1:]):
        L.append(L[-1] + (b - a).length)
    step = spacing or link_r * 1.55
    out = []
    k = 0
    d = 0.0
    while d <= L[-1]:
        i = max(j for j in range(len(L)) if L[j] <= d)
        i = min(i, len(P) - 2)
        u = (d - L[i]) / max(L[i + 1] - L[i], 1e-9)
        c = P[i] + (P[i + 1] - P[i]) * u
        tdir = (P[i + 1] - P[i]).normalized()
        lk = torus(link_r, wire_r, color=color, seg=10, seg2=4, name=name, scale=(1.0, 0.62, 1.0))
        # torus lies in XY; long axis X -> align with tangent; alternate roll 90 deg
        q = Vector((1, 0, 0)).rotation_difference(tdir)
        roll = Matrix.Rotation(math.radians(90 * (k % 2)), 4, 'X')
        lk.data.transform(roll)
        lk.data.transform(q.to_matrix().to_4x4())
        lk.data.transform(Matrix.Translation(c))
        out.append(lk)
        d += step
        k += 1
    return out


def torn_sheet(w, h, color, nx=10, ny=8, seed=0, crumple=0.012, tear=0.05, curl=0.0, thick=0.008, name="sheet"):
    """flat paper/cloth sheet lying in XY (z up), with torn edges and crumple"""
    rnd = random.Random(seed)
    from mathutils import noise as mn
    off = Vector((seed * 1.3, seed * 2.1, 0.5))

    def shp(u, v):
        dx = dz = 0.0
        e = tear * (0.5 + 0.5 * mn.noise(Vector((u * 9, v * 9, seed)) + off))
        if u < 0.01:
            dx += e
        if u > 0.99:
            dx -= e
        if v < 0.01:
            dz -= e
        if v > 0.99:
            dz += e
        dy = crumple * mn.noise(Vector((u * 3.1, v * 3.1, 0.3)) + off) + curl * ((u - 0.5) ** 2) * 4
        return (dx, dy, dz)
    ob = sheet(w, h, nx=nx, ny=ny, shape=shp, thickness=thick, color=color, name=name)
    move(ob, rot=(90, 0, 0), loc=(0, -h / 2, 0))   # lie flat in XY, centred
    return ob


def leaf(length, width, color="leaf", loc=(0, 0, 0), rot=(0, 0, 0), curl=20, name="leaf"):
    """simple leaf blade along +Y in XY plane, curled"""
    o = []
    n = 8
    for i in range(n + 1):
        u = i / n
        o.append((width / 2 * math.sin(math.pi * u) ** 0.8, length * u))
    outl = o + [(-x, y) for x, y in reversed(o[1:-1])]
    lf = slab(outl, thickness=0.01, color=color, name=name)
    subdivide(lf, 2)
    bend(lf, "Y", "Z", curl)
    move(lf, rot=rot, loc=loc)
    return lf


def fan_membrane(r0, R, ang_deg, pleats, amp, color, rib_color=None, rib_r=0.012, seed=0, nr=6, name="fan"):
    """pleated fan (folded wing membrane / folding fan) lying in XY, pointing +Y. Returns parts."""
    nseg = pleats * 2
    bm = bmesh.new()
    grid = []
    for i in range(nr + 1):
        r = r0 + (R - r0) * i / nr
        row = []
        for j in range(nseg + 1):
            a = math.radians(-ang_deg / 2 + ang_deg * j / nseg)
            z = (amp if j % 2 == 0 else -amp) * (r / R)
            rr = r * (1 - 0.06 * (j % 2) * (i == nr))
            row.append(bm.verts.new((math.sin(a) * rr, math.cos(a) * rr, z)))
        grid.append(row)
    for i in range(nr):
        for j in range(nseg):
            bm.faces.new((grid[i][j], grid[i][j + 1], grid[i + 1][j + 1], grid[i + 1][j]))
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.012)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = from_bm(bm, color, name, hard=False, recalc=False)
    parts = [ob]
    if rib_color:
        for j in range(0, nseg + 1, 2):
            a = math.radians(-ang_deg / 2 + ang_deg * j / nseg)
            pts = [(math.sin(a) * r, math.cos(a) * r, amp * r / R + 0.004) for r in (r0 * 0.6, (r0 + R) / 2, R * 1.02)]
            parts.append(tube(pts, [rib_r * 1.3, rib_r, rib_r * 0.5], color=rib_color, segs=6, name="rib"))
    return parts


def rolled_end_spiral(r, color, loc=(0, 0, 0), rot=(0, 0, 0), turns=3.0, wire=0.01):
    """spiral line for the end of a rolled sheet (lies in XY, faces +Z)"""
    pts = [(math.cos(a) * r * (0.12 + 0.88 * a / (2 * math.pi * turns)), math.sin(a) * r * (0.12 + 0.88 * a / (2 * math.pi * turns)), 0)
           for a in [2 * math.pi * turns * k / (int(turns * 20)) for k in range(int(turns * 20) + 1)]]
    t = tube(pts, wire, color=color, segs=5, name="spiral")
    move(t, rot=rot, loc=loc)
    return t


def orient_to(ob, normal, point, spin=0.0):
    """rotate an object built around the origin (up=+Z) so +Z follows `normal`, then move it to `point`"""
    q = Vector((0, 0, 1)).rotation_difference(Vector(normal).normalized())
    if spin:
        ob.data.transform(Matrix.Rotation(spin, 4, 'Z'))
    ob.data.transform(q.to_matrix().to_4x4())
    ob.data.transform(Matrix.Translation(Vector(point)))
    return ob


def scatter(base_ob, maker, count, seed=0, sink=0.3, zmin=-1e9, normal_min_z=-2.0, zmax=1e9):
    """place maker(k, rnd) objects (built at origin, up=+Z) on random surface points of base_ob"""
    rnd = random.Random(seed)
    out = []
    for k, (p, n) in enumerate(surface_points(base_ob, count, seed=seed, zmin=zmin, zmax=zmax,
                                              normal_min_z=normal_min_z)):
        o = maker(k, rnd)
        if o is None:
            continue
        orient_to(o, n, p - n * sink, spin=rnd.uniform(0, 6.283))
        out.append(o)
    return out



def crystal_point(width, length, color, sides=6, tip=0.7, seed=0, jitter=0.0, base_tip=False, flat=True,
                  name="crystal"):
    """a natural crystal prism (base at z=0, point at +Z) with flat facets"""
    outl = outline("hex", 6, width) if sides == 6 else [(math.cos(2 * math.pi * k / sides) * width / 2,
                                                         math.sin(2 * math.pi * k / sides) * width / 2)
                                                        for k in range(sides)]
    rings = ([(0, 0, -width * tip * 0.6, False)] if base_tip else [(0.9, 0.9, 0.0, False)])
    rings += [(1, 1, width * 0.05, False), (1, 1, length - width * tip, False), (0, 0, length, False)]
    bm = gem_mesh(outl, rings, jitter=jitter, seed=seed)
    if flat:
        bmesh.ops.split_edges(bm, edges=list(bm.edges))
    return from_bm(bm, color, name, hard=not flat, recalc=False, nobevel=flat)


def chip_object(ob, count, size, seed=0, depth=(0.05, 0.14), zrange=(-0.55, 0.45)):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    chip_cuts(bm, count, size, seed=seed, depth=depth, zrange=zrange)
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    return ob


def bend_all(objs, axis_len, bend_axis, angle_deg, lo, hi):
    """bend several objects consistently (same lo/hi extent along axis_len), like core.bend"""
    li, bi = "XYZ".index(axis_len), "XYZ".index(bend_axis)
    L = max(hi - lo, 1e-6)
    ang = math.radians(angle_deg)
    R = L / ang
    for ob in objs:
        for v in ob.data.vertices:
            a = ang * (v.co[li] - lo) / L
            rr = R - v.co[bi]
            v.co[li] = lo + math.sin(a) * rr
            v.co[bi] = R - math.cos(a) * rr
        ob.data.update()
    return objs


def stadium_loop(cx, cy, cz, half_a, half_b, plane="YZ", n=24):
    """closed rounded-rectangle-ish loop path (superellipse) in a plane"""
    pts = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        c, s_ = math.cos(t), math.sin(t)
        a = half_a * math.copysign(abs(c) ** 0.45, c)
        b = half_b * math.copysign(abs(s_) ** 0.45, s_)
        if plane == "YZ":
            pts.append((cx, cy + a, cz + b))
        elif plane == "XZ":
            pts.append((cx + a, cy, cz + b))
        else:
            pts.append((cx + a, cy + b, cz))
    return pts


def export(parts, name, cat, note, origin="center", **kw):
    return K.export_asset(parts, name, cat, origin=origin, roblox=note, **kw)
