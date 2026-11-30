"""Shared helpers + material presets for the weapons_b* generators
(spears/polearms, scythes, gauntlets, bows/crossbows, guns).

Orientation reminders (CONVENTIONS.md):
  melee / polearms / scythes : grip centre at origin, shaft +Z, cutting edge -Y
  guns / crossbows           : grip at origin, barrel/bolt -Y, top +Z
  bows                       : limbs along Z, string toward +Y, grip at origin, ~4.5 tall
  gauntlets                  : worn on R15 hands, centre (+-1.5, 0, 1.7); character faces -Y so LEFT = +X
"""
import sys, os, math, random, json
SRC = "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source"
if SRC not in sys.path:
    sys.path.insert(0, SRC)
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet, wedge,
                               skin_body, smooth, add_noise, subdivide, bend, taper, move, dup, mirror, safe_name)

# ----------------------------------------------------------------------------------------------
# Material presets (prefixed wpnb_)
# ----------------------------------------------------------------------------------------------
D = K.define_material
D("wpnb_galv", "metal", "8e9394", rough=0.55, rust=0.3)          # galvanised pipe
D("wpnb_galv_clean", "metal", "9a9fa1", rough=0.45, rust=0.08)
D("wpnb_iron_rusty", "metal", "4d4a47", rough=0.6, rust=0.55)
D("wpnb_whitegold", "metal", "f3e9cf", rough=0.34, tarnish=0.03, wear=0.15, dirt=0.12)
D("wpnb_whitegold_dk", "metal", "d2bf8e", rough=0.38, tarnish=0.06, wear=0.2, dirt=0.2)
D("wpnb_blacksteel", "metal", "2c2f34", rough=0.42, wear=0.4)
D("wpnb_steel_worn", "metal", "a4abb0", rough=0.5, wear=0.4)
D("wpnb_steel_dkworn", "metal", "6c737a", rough=0.52, wear=0.4)
D("wpnb_bronze_worn", "metal", "a8773e", rough=0.48, tarnish=0.3)
D("wpnb_brass_worn", "metal", "b08d45", rough=0.46, tarnish=0.25)
D("wpnb_copper_worn", "metal", "b56a40", rough=0.46, tarnish=0.3)
D("wpnb_gold_worn", "metal", "d6ad3c", rough=0.4, tarnish=0.12)
D("wpnb_silver_worn", "metal", "c4c9cd", rough=0.42)
D("wpnb_meteor", "metal", "2f2b29", rough=0.6, rust=0.2)
D("wpnb_fishline", "plastic", "b7c6c4", rough=0.2)
D("wpnb_porcelain", "plastic", "e4e1d8", rough=0.12)
D("wpnb_olive", "painted", "56593f", rust=0.15)
D("wpnb_lacquer", "painted", "1d1b1c", rust=0.04)
D("wpnb_lacquer_red", "painted", "5e2320", rust=0.04)
D("wpnb_flare_orange", "painted", "b8602c", rust=0.12)
D("wpnb_lighthouse_red", "painted", "8a2e27", rust=0.3)
D("wpnb_lighthouse_white", "painted", "d4cfc2", rust=0.25)
D("wpnb_sign_green", "painted", "3e5e45", rust=0.35)
D("wpnb_sign_yellow", "painted", "c6a23c", rust=0.3)
D("wpnb_reflect_white", "painted", "dedbd2", rust=0.2)
D("wpnb_peach", "enamel", "c98f7c")
D("wpnb_ashwood", "wood", "b29770")
D("wpnb_birch", "wood", "d6cbb5")
D("wpnb_charwood", "wood", "2a221d", weathered=0.3)
D("wpnb_linen", "fabric", "d3c9b0", weave=0.04)
D("wpnb_silk_sand", "fabric", "c9b48c", weave=0.02, rough=0.5)
D("wpnb_silk_white", "fabric", "e2dccd", weave=0.02, rough=0.5)
D("wpnb_rag", "fabric", "8a8273", weave=0.05, coarse=0.6)
D("wpnb_twine", "fabric", "9e8a62", weave=0.03, coarse=1.0)
D("wpnb_kelp_rope", "fabric", "4c5a3e", weave=0.04, coarse=1.0)
D("wpnb_blank_paper", "paper", "e6dfcc", ink=0.0)
D("wpnb_sinew", "leather", "9a8158")
D("wpnb_mirage_glass", "glass", "d8e6e2", rough=0.04)
D("wpnb_shard_glass", "glass", "a9c9cc", rough=0.05)
D("wpnb_sandstone", "stone", "b59f7a")
D("wpnb_fox_fur", "fur", "e4e0d8")
D("wpnb_storm_feather", "feather", "4a4d55")
D("wpnb_crow_feather", "feather", "1f1e24")
D("wpnb_ash_chitin", "chitin", "6a625a")
D("wpnb_rimehorn", "bone", "a99a7c")
D("wpnb_concrete_chunk", "concrete", "8f8c85")

CATS = {"spear": "Weapons/Spears_Polearms", "scythe": "Weapons/Scythes", "gauntlet": "Weapons/Gauntlets",
        "bow": "Weapons/Bows_Crossbows", "gun": "Weapons/Guns"}


# ----------------------------------------------------------------------------------------------
# Transform helpers
# ----------------------------------------------------------------------------------------------
def xfm(objs, M):
    """Apply a 4x4 matrix to one object or a list of objects (baked into the mesh)."""
    if not isinstance(objs, (list, tuple)):
        objs = [objs]
    for o in objs:
        o.data.transform(M)
        o.data.update()
    return objs


def xf(objs, loc=(0, 0, 0), rot=(0, 0, 0), scale=None):
    if not isinstance(objs, (list, tuple)):
        objs = [objs]
    for o in objs:
        K.move(o, loc=loc, rot=rot, scale=scale)
    return objs


def rot_to(d, up="Y"):
    """Rotation matrix that maps local +Z onto direction d."""
    d = Vector(d).normalized()
    if d.z > 0.99999:
        return Matrix.Identity(4)
    if d.z < -0.99999:
        return Matrix.Rotation(math.pi, 4, 'X')
    return d.to_track_quat('Z', up).to_matrix().to_4x4()


def rod(p0, p1, r=0.05, color="steel", segs=12, r1=None, name="rod", caps=True):
    """Cylinder from point p0 to point p1 (optionally tapering to r1)."""
    p0, p1 = Vector(p0), Vector(p1)
    L = (p1 - p0).length
    ob = cyl(r, L, color=color, segs=segs, r_top=r1, caps=caps, name=name)
    xfm(ob, Matrix.Translation((p0 + p1) / 2) @ rot_to(p1 - p0))
    return ob


def lathe_on(p0, p1, profile, color="steel", segs=16, name="lathe"):
    """lathe() whose local z=0..1 (profile z given as FRACTION of length) is mapped from p0 to p1."""
    p0, p1 = Vector(p0), Vector(p1)
    L = (p1 - p0).length
    prof = [(r, z * L) for r, z in profile]
    ob = lathe(prof, color=color, segs=segs, name=name)
    xfm(ob, Matrix.Translation(p0) @ rot_to(p1 - p0))
    return ob


def mirror_x_inplace(ob):
    ob.data.transform(Matrix.Diagonal((-1, 1, 1, 1)))
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    return ob


def mirror_z_copy(ob):
    o2 = dup(ob, scale=(1, 1, -1))
    bm = bmesh.new()
    bm.from_mesh(o2.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(o2.data)
    bm.free()
    return o2


def _resample(points, vals, n):
    """Catmull-Rom resample of points (+ linear resample of per-point value lists)."""
    pts = K.smooth_path([tuple(p) for p in points], n)
    out_vals = []
    for v in vals:
        if not isinstance(v, (list, tuple)):
            out_vals.append(v)
            continue
        rr = []
        for i in range(len(points) - 1):
            for s in range(n):
                t = s / n
                rr.append(v[i] * (1 - t) + v[i + 1] * t)
        rr.append(v[-1])
        out_vals.append(rr)
    return pts, out_vals


# ----------------------------------------------------------------------------------------------
# Shape helpers
# ----------------------------------------------------------------------------------------------
def blade_up(outline, thickness=0.06, spine=0.0, flat=0.45, color="steel", z0=0.0, x0=0.0, name="blade"):
    """K.blade() oriented melee-style: length along +Z starting at z0, cutting edge (negative local y) -> -Y,
    flat faces +-X."""
    b = blade(outline, thickness=thickness, spine=spine, flat=flat, color=color, name=name)
    K.move(b, rot=(0, -90, 0), loc=(x0, 0, z0))
    return b


def sweep_blade(path, widths, thick, color="steel", flat=0.5, side=-1, back=0.3, smooth_n=4, name="sblade"):
    """Curved sharpened blade in the local XY plane (thickness along Z).
    path: spine centreline [(x, y)]; widths: spine->edge distance per point; thick: spine thickness per point.
    The edge lies on the LEFT normal of the path when side=+1, right normal when side=-1."""
    n0 = len(path)
    W = list(widths) if isinstance(widths, (list, tuple)) else [widths] * n0
    T = list(thick) if isinstance(thick, (list, tuple)) else [thick] * n0
    pts3 = [(p[0], p[1], 0.0) for p in path]
    if smooth_n and n0 >= 3:
        pts3, (W, T) = _resample(pts3, [W, T], smooth_n)
    P = [Vector(p) for p in pts3]
    n = len(P)
    bm = bmesh.new()
    rings = []
    for i in range(n):
        if i == 0:
            t = P[1] - P[0]
        elif i == n - 1:
            t = P[-1] - P[-2]
        else:
            t = P[i + 1] - P[i - 1]
        t.normalize()
        nrm = Vector((-t.y, t.x, 0)) * side
        w, th = max(W[i], 0.004), max(T[i], 0.003)
        sec = [(-th * back, 0.0), (0.0, th / 2), (w * flat, th * 0.42), (w, 0.0), (w * flat, -th * 0.42), (0.0, -th / 2)]
        rings.append([bm.verts.new(P[i] + nrm * u + Vector((0, 0, z))) for u, z in sec])
    m = 6
    for a, b in zip(rings[:-1], rings[1:]):
        for k in range(m):
            bm.faces.new((a[k], a[(k + 1) % m], b[(k + 1) % m], b[k]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    ob = K._finish(bm, name, color, (0, 0, 0), (0, 0, 0))
    ob["ak_nobevel"] = True
    return ob


def edge_path(path, widths, side=-1, smooth_n=4, inset=0.0):
    """Points along the cutting edge of a sweep_blade (for glow/edge-highlight strips). Returns 3D local pts."""
    n0 = len(path)
    W = list(widths) if isinstance(widths, (list, tuple)) else [widths] * n0
    pts3 = [(p[0], p[1], 0.0) for p in path]
    if smooth_n and n0 >= 3:
        pts3, (W,) = _resample(pts3, [W], smooth_n)
    P = [Vector(p) for p in pts3]
    out = []
    for i in range(len(P)):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        nrm = Vector((-t.y, t.x, 0)) * side
        out.append(tuple(P[i] + nrm * (W[i] - inset)))
    return out


def helix(r, z0, z1, turns, tr=0.015, color="cloth_grey", center=(0, 0), phase=0.0, flat=1.0, segs=6, per_turn=14,
          name="helix"):
    """Wrap around the local Z axis (tape, cord, wire). flat>1 makes a tape (wide along the axis)."""
    n = max(int(turns * per_turn), 4)
    pts = []
    for i in range(n + 1):
        a = phase + 2 * math.pi * turns * i / n
        pts.append((center[0] + r * math.cos(a), center[1] + r * math.sin(a), z0 + (z1 - z0) * i / n))
    return tube(pts, radius=tr, color=color, segs=segs, flat=flat, name=name)


def wrap(r, z0, z1, turns, w=0.1, t=0.014, color="tape_grey", center=(0, 0), per_turn=16, phase=0.0, sink=0.004,
         name="wrap"):
    """Flat ribbon wound around the local Z axis (tape, leather, cloth). Inner face sits just inside radius r;
    consecutive turns are shingled so overlaps never become coplanar."""
    n = max(int(turns * per_turn), 4)
    bm = bmesh.new()
    rings = []
    sh = t * 1.3
    for i in range(n + 1):
        a = phase + 2 * math.pi * turns * i / n
        z = z0 + (z1 - z0) * i / n
        rad = Vector((math.cos(a), math.sin(a), 0))
        c = Vector((center[0], center[1], z))
        ri = r - sink
        rings.append([bm.verts.new(c + rad * ri + Vector((0, 0, -w / 2))),
                      bm.verts.new(c + rad * (ri + t) + Vector((0, 0, -w / 2))),
                      bm.verts.new(c + rad * (ri + t + sh) + Vector((0, 0, w / 2))),
                      bm.verts.new(c + rad * (ri + sh) + Vector((0, 0, w / 2)))])
    for a_, b_ in zip(rings[:-1], rings[1:]):
        for j in range(4):
            bm.faces.new((a_[j], a_[(j + 1) % 4], b_[(j + 1) % 4], b_[j]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=False)


def ribbon(points, w=0.08, t=0.01, color="cloth_red", up=(1, 0, 0), smooth_n=3, twist=0.0, taper=None,
           name="ribbon"):
    """Flat strip along a path whose width stays aligned with `up` (projected off the tangent); twist in degrees
    over the whole length; taper = end width factor."""
    pts = K.smooth_path([tuple(p) for p in points], smooth_n) if smooth_n and len(points) >= 3 else points
    P = [Vector(p) for p in pts]
    n = len(P)
    U = Vector(up).normalized()
    bm = bmesh.new()
    rings = []
    for i in range(n):
        tg = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized()
        sd = U - tg * U.dot(tg)
        if sd.length < 1e-5:
            sd = tg.orthogonal()
        sd.normalize()
        if twist:
            sd = Matrix.Rotation(math.radians(twist) * i / max(n - 1, 1), 3, tg) @ sd
        nm = tg.cross(sd).normalized()
        ww = w * (1 + ((taper if taper is not None else 1.0) - 1) * i / max(n - 1, 1)) / 2
        c = P[i]
        rings.append([bm.verts.new(c - sd * ww - nm * t / 2), bm.verts.new(c + sd * ww - nm * t / 2),
                      bm.verts.new(c + sd * ww + nm * t / 2), bm.verts.new(c - sd * ww + nm * t / 2)])
    for a_, b_ in zip(rings[:-1], rings[1:]):
        for j in range(4):
            bm.faces.new((a_[j], a_[(j + 1) % 4], b_[(j + 1) % 4], b_[j]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=False)


def loop_tube(rx, ry, z, r=0.03, color="steel", p=2.0, n=36, center=(0, 0), segs=8, name="loop"):
    """Closed round tube around a superellipse in the plane z (rims, beads strings, piping)."""
    pts = []
    for k in range(n + 1):
        a = 2 * math.pi * k / n
        c, s = math.cos(a), math.sin(a)
        pts.append((center[0] + rx * math.copysign(abs(c) ** (2 / p), c),
                    center[1] + ry * math.copysign(abs(s) ** (2 / p), s), z))
    return tube(pts, radius=r, color=color, segs=segs, caps=False, name=name)


def shard(base, d, L=0.4, r=0.06, color="crystal", segs=6):
    """Hexagonal crystal shard from base along d."""
    o = lathe([(0.0, -0.02), (r * 0.9, 0.0), (r, L * 0.65), (r * 0.6, L * 0.85), (0.0, L)], color=color, segs=segs,
              name="shard")
    xfm(o, Matrix.Translation(base) @ rot_to(d))
    return o


def star_outline(n=5, r_out=0.2, r_in=0.08, rot=90.0):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot) + math.pi * i / n
        r = r_out if i % 2 == 0 else r_in
        pts.append((r * math.cos(a), r * math.sin(a)))
    return pts


def cage_lantern(top, h=0.36, r=0.1, frame="brass", flame="glow_lantern", bars=4, hook=True):
    """Small open-cage lantern hanging with its top (ring) at `top`. The flame is a glow part visible
    between the bars. Returns list."""
    x, y, z = top
    p = []
    zt = z - 0.06
    p.append(torus(0.035, 0.009, loc=(x, y, z - 0.02), rot=(90, 0, 0), color=frame, seg=12, seg2=5))
    p.append(lathe([(0.0, zt + 0.02), (r * 0.35, zt), (r * 1.05, zt - 0.06), (r * 1.1, zt - 0.08),
                    (r * 0.9, zt - 0.09)], loc=(x, y, 0), color=frame, segs=14))
    zb = zt - h
    p.append(lathe([(r * 0.9, zb + 0.02), (r * 1.1, zb + 0.01), (r * 1.05, zb - 0.03), (r * 0.6, zb - 0.06),
                    (0.0, zb - 0.07)], loc=(x, y, 0), color=frame, segs=14))
    for k in range(bars):
        a = 2 * math.pi * (k + 0.5) / bars
        bx, by = x + math.cos(a) * r, y + math.sin(a) * r
        p.append(rod((bx, by, zb + 0.01), (bx, by, zt - 0.08), 0.011, frame, segs=6))
    p.append(cyl(r * 0.35, 0.05, loc=(x, y, zb + 0.04), color="wax", segs=10))
    p.append(sphere(r * 0.32, loc=(x, y, zb + 0.13), scale=(1, 1, 1.7), color=flame, segs=10, rings=7))
    return p


def coin(loc, d=(1, 0, 0), r=0.07, color="silver"):
    o = lathe([(0.0, -0.008), (r * 0.95, -0.008), (r, -0.004), (r, 0.004), (r * 0.95, 0.008), (0.0, 0.008)],
              color=color, segs=14, name="coin")
    xfm(o, Matrix.Translation(loc) @ rot_to(d))
    return o


def band(rx, ry, w, t, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", n=32, p=2.0, name="band", hard=False):
    """Closed strap / ring of rectangular section around a superellipse (rx, ry; exponent p, 2=ellipse).
    w = height along local Z, t = radial thickness (grows outward from the superellipse)."""
    bm = bmesh.new()
    base = []
    for k in range(n):
        a = 2 * math.pi * k / n
        c, s = math.cos(a), math.sin(a)
        x = rx * math.copysign(abs(c) ** (2 / p), c)
        y = ry * math.copysign(abs(s) ** (2 / p), s)
        base.append(Vector((x, y, 0)))
    rings = []
    for k in range(n):
        tng = (base[(k + 1) % n] - base[k - 1]).normalized()
        nrm = Vector((tng.y, -tng.x, 0))
        if nrm.dot(base[k]) < 0:
            nrm = -nrm
        b = base[k]
        rings.append([bm.verts.new(b + Vector((0, 0, -w / 2))), bm.verts.new(b + nrm * t + Vector((0, 0, -w / 2))),
                      bm.verts.new(b + nrm * t + Vector((0, 0, w / 2))), bm.verts.new(b + Vector((0, 0, w / 2)))])
    for k in range(n):
        a, c = rings[k], rings[(k + 1) % n]
        for j in range(4):
            bm.faces.new((a[j], a[(j + 1) % 4], c[(j + 1) % 4], c[j]))
    ob = K._finish(bm, name, color, loc, rot, hard=hard)
    return ob


def collar(z, r, h, color="steel", segs=16, lip=0.012, loc=(0, 0), name="collar"):
    """Ring/ferrule around the Z axis centred at height z with small rounded lips."""
    p = [(r * 0.96, z - h / 2), (r + lip * 0.5, z - h / 2 + lip * 0.2), (r + lip, z - h / 2 + lip),
         (r + lip, z + h / 2 - lip), (r + lip * 0.5, z + h / 2 - lip * 0.2), (r * 0.96, z + h / 2)]
    return lathe(p, loc=(loc[0], loc[1], 0), color=color, segs=segs, name=name)


def chain(points, link=0.12, wire=0.018, color="rust", smooth_n=4, name="link"):
    """Chain of oval links along a polyline (alternating 90 degree twist)."""
    pts = [Vector(p) for p in (K.smooth_path([tuple(p) for p in points], smooth_n) if len(points) >= 3 and smooth_n
                               else points)]
    # resample at link spacing
    seq = [pts[0]]
    acc = 0.0
    step = link * 0.78
    for a, b in zip(pts[:-1], pts[1:]):
        seg = (b - a).length
        d = 0.0
        while acc + seg - d >= step:
            d += step - acc
            acc = 0.0
            seq.append(a + (b - a) * (d / seg))
        acc += seg - d
    objs = []
    for i in range(len(seq) - 1):
        a, b = seq[i], seq[i + 1]
        d = (b - a)
        if d.length < 1e-6:
            continue
        c = (a + b) / 2
        R = (link - wire * 2) / 2
        o = torus(R, wire, color=color, seg=12, seg2=6, name=name, scale=(1.55, 1.0, 1.0))
        q = d.normalized().to_track_quat('X', 'Z').to_matrix().to_4x4()
        tw = Matrix.Rotation(math.pi / 2 * (i % 2), 4, 'X')
        xfm(o, Matrix.Translation(c) @ q @ tw)
        objs.append(o)
    return objs


def rivet(loc, d=(0, 0, 1), r=0.03, h=0.03, color="steel", segs=8):
    """Dome-headed rivet/bolt head sitting on a surface with outward normal d."""
    o = lathe([(r, 0.0), (r, h * 0.35), (r * 0.75, h * 0.8), (0.0, h)], color=color, segs=segs, name="rivet")
    xfm(o, Matrix.Translation(Vector(loc) - Vector(d).normalized() * h * 0.3) @ rot_to(d))
    return o


def hexnut(loc, d=(0, 0, 1), r=0.05, h=0.04, color="steel"):
    o = cyl(r, h, segs=6, color=color, name="nut")
    xfm(o, Matrix.Translation(loc) @ rot_to(d))
    return o


def feather(L=0.6, W=0.11, color="feather", rachis="bone", curve=12.0, notch=True, seed=0):
    """Flat feather along local +X (base at origin), vane width in Y, thin along Z. Returns [vane, rachis]."""
    rnd = random.Random(seed)
    n = 9
    top, bot = [], []
    for i in range(n + 1):
        s = i / n
        x = L * s
        prof = math.sin(math.pi * min(1.0, 0.15 + s * 0.95)) ** 0.6 if s < 1 else 0.0
        wt = W * (0.55 + 0.45 * prof) * (1 - s ** 3)
        wb = W * 0.75 * (0.5 + 0.5 * prof) * (1 - s ** 2.5)
        if notch and 0.3 < s < 0.8 and rnd.random() < 0.35:
            wt *= 0.7
        top.append((x, max(wt, 0.004)))
        bot.append((x, -max(wb, 0.004)))
    outline = [(0.0, 0.0)] + top[1:] + list(reversed(bot[1:-1]))
    vane = slab(outline, thickness=0.012, color=color, name="vane")
    vane["ak_nobevel"] = True
    bend(vane, "X", "Z", curve)
    shaft = tube([(-0.06, 0, 0), (L * 0.5, 0, 0.004), (L * 1.0, 0, 0.0)], radius=[0.011, 0.008, 0.002],
                 color=rachis, segs=6, name="rachis")
    bend(shaft, "X", "Z", curve)
    return [vane, shaft]


def leaf(L=0.3, W=0.12, color="leaf", curve=20.0):
    n = 8
    top = [(L * i / n, W * 0.5 * math.sin(math.pi * i / n) ** 0.8) for i in range(n + 1)]
    bot = [(x, -y) for x, y in reversed(top[1:-1])]
    o = slab(top + bot, thickness=0.01, color=color, name="leaf")
    o["ak_nobevel"] = True
    bend(o, "X", "Z", curve)
    return o


def arrow(length=2.2, color_shaft="wood_light", color_head="steel", color_fletch="feather", head="broad",
          shaft_r=0.022):
    """Arrow along local -Y: nock at y=0 (string), head at y=-length. Returns list."""
    p = []
    p.append(rod((0, -0.06, 0), (0, -length + 0.2, 0), shaft_r, color_shaft, segs=8))
    nock = lathe([(0.0, 0.0), (shaft_r * 1.3, 0.0), (shaft_r * 1.3, 0.08), (shaft_r, 0.1)], color="plastic_black",
                 segs=8)
    xfm(nock, Matrix.Rotation(math.radians(90), 4, 'X'))  # +z -> -y
    p.append(nock)
    if head == "broad":
        hb = blade([(0.0, -0.07), (0.12, -0.075), (0.26, 0.0), (0.12, 0.075), (0.0, 0.07)], thickness=0.02, flat=0.4,
                   color=color_head)
        K.move(hb, rot=(0, 0, -90), loc=(0, -length + 0.2, 0))
        p.append(hb)
        p.append(rod((0, -length + 0.12, 0), (0, -length + 0.26, 0), shaft_r * 1.3, color_head, segs=8, r1=shaft_r))
    for k in range(3):
        a = 90 + 120 * k
        f = slab([(0, 0), (0.32, 0), (0.3, 0.07), (0.12, 0.085), (0.02, 0.05)], thickness=0.006,
                 color=color_fletch, name="fletch")
        f["ak_nobevel"] = True
        # local x along shaft (-> -y), local y radial
        K.move(f, rot=(0, 0, -90), loc=(0, -0.08, 0))
        K.move(f, rot=(0, a - 90, 0))
        p.append(f)
    return p


def bow_string(upper_pts, lower_pts, r=0.012, color="wpnb_sinew", offset=0.0, contact=None):
    """Taut string: from top nock, along the belly of the limb to the contact point, straight across, back to
    the bottom nock. upper_pts / lower_pts are limb centre points from grip to tip (y toward string = +Y)."""
    def side(pts):
        # contact = index of the max-y point (string leaves the limb there)
        ci = contact if contact is not None else max(range(len(pts)), key=lambda i: pts[i][1])
        seg = [Vector(pts[i]) + Vector((0, offset, 0)) for i in range(len(pts) - 1, ci - 1, -1)]
        return seg
    up = side(upper_pts)
    lo = list(reversed(side(lower_pts)))
    path = [tuple(v) for v in up] + [tuple(v) for v in lo]
    # de-duplicate consecutive identical points
    clean = [path[0]]
    for q in path[1:]:
        if (Vector(q) - Vector(clean[-1])).length > 1e-4:
            clean.append(q)
    return tube(clean, radius=r, color=color, segs=6, name="string")


def limb_points(ctrl, n=4):
    return [tuple(p) for p in K.smooth_path(ctrl, n)]


# ----------------------------------------------------------------------------------------------
# Gauntlet base: a closed fist (LEFT hand, local frame: hand centre at origin, back of hand +X,
# thumb toward -Y (front), knuckles down -Z, forearm up +Z).
# ----------------------------------------------------------------------------------------------
FINGER_Y = [-0.36, -0.12, 0.12, 0.35]
FINGER_R = [0.116, 0.119, 0.114, 0.1]


def finger_path(yk, scale=1.0):
    pts = [(0.30, yk, -0.26), (0.20, yk, -0.46), (-0.05, yk, -0.53), (-0.30, yk, -0.45), (-0.42, yk, -0.24),
           (-0.44, yk, -0.08)]
    return [(x * scale, y, z * scale) for x, y, z in pts]


def thumb_path(scale=1.0):
    pts = [(-0.02, -0.44, 0.12), (-0.22, -0.5, -0.06), (-0.44, -0.4, -0.22), (-0.57, -0.16, -0.27),
           (-0.58, 0.0, -0.24)]
    return [(x * scale, y, z * scale) for x, y, z in pts]


def fist_base(color="leather_dark", palm_color=None, finger_r=1.0, knuckle_pad=False):
    """Closed gloved fist. Returns list of parts."""
    p = []
    palm_color = palm_color or color
    p.append(box((0.86, 1.0, 0.66), loc=(0.02, 0.0, -0.04), color=color, bevel=0.2, segments=3, name="palm"))
    for yk, r in zip(FINGER_Y, FINGER_R):
        p.append(tube(finger_path(yk), radius=[r * finger_r * 1.04, r * finger_r, r * finger_r, r * finger_r * 0.95,
                                              r * finger_r * 0.9, r * finger_r * 0.85],
                      color=color, segs=10, smooth=3, name="finger"))
    p.append(tube(thumb_path(), radius=[0.15, 0.13, 0.115, 0.1, 0.085], color=palm_color, segs=10, smooth=3,
                  name="thumb"))
    return p


def place_hand(parts, side):
    """Move a LEFT-hand-local build onto the R15 reference hand. side='L' (+X) or 'R' (-X, mirrored)."""
    for o in parts:
        if side == "R":
            mirror_x_inplace(o)
        K.move(o, loc=(1.5 if side == "L" else -1.5, 0, 1.7))
    return parts


HAND_ORIGIN = {"L": (1.5, 0, 1.7), "R": (-1.5, 0, 1.7)}


def gauntlet_pair(builder, gdd_name, notes=""):
    """Returns two (name, fn) batch entries for <Name>_L and <Name>_R."""
    base = safe_name(gdd_name)
    out = []
    for side in ("L", "R"):
        att = "LeftGripAttachment" if side == "L" else "RightGripAttachment"
        hand = "LeftHand" if side == "L" else "RightHand"

        def fn(side=side, att=att, hand=hand):
            parts = builder(side)
            place_hand(parts, side)
            view = (1.0, -0.8, -0.22) if side == "L" else (-1.0, -0.8, -0.22)
            K.export_asset(parts, f"{base}_{side}", CATS["gauntlet"], origin=HAND_ORIGIN[side], view=view,
                           notes=(notes + " " if notes else "") + f"Worn on the {hand}; pair with {base}_"
                                 f"{'R' if side == 'L' else 'L'}.",
                           roblox=f"Accessory, {att} ({hand}). Pivot = R15 hand centre "
                                  f"({HAND_ORIGIN[side][0]:+.1f}, 0, 1.7); refit with the Accessory Fitting Tool.")
        out.append((f"{base}_{side}", fn))
    return out


# ----------------------------------------------------------------------------------------------
# Manifest hygiene: export_asset appends; keep only the newest record per asset in OUR category files.
# ----------------------------------------------------------------------------------------------
def dedupe_manifest(categories):
    mdir = os.path.join(K.OUT_ROOT, "_Source", "manifest_parts")
    for cat in categories:
        fp = os.path.join(mdir, cat.replace("/", "__") + ".jsonl")
        if not os.path.exists(fp):
            continue
        recs = {}
        order = []
        with open(fp) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except Exception:
                    continue
                if r["name"] not in recs:
                    order.append(r["name"])
                recs[r["name"]] = r
        with open(fp, "w") as f:
            for nm in order:
                f.write(json.dumps(recs[nm]) + "\n")
