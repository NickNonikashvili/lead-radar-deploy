"""Shared helpers for the melee weapons part A generators (swords, katanas, heavy weapons, daggers).

Conventions (CONVENTIONS.md): grip centre at the origin, blade/shaft along +Z, cutting edge toward -Y,
blade flats facing +-X.  1 unit = 1 stud.

Everything here builds on aftersky_kit.core; nothing in the kit is modified.  The main addition is
`loft()`: a mesh skinned through a list of cross-section rings, with per-ring-segment material
indices.  The blade builders use it to get real blade cross-sections (edge bevels, fullers, shinogi
ridge, hamon) where the edge bevel / hamon can be a second material on the same mesh.
"""
import sys, os, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
from aftersky_kit import core as K
from aftersky_kit import materials as MAT
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, skin_body, smooth, add_noise, subdivide, bend, taper, move, dup,
                               mirror, safe_name)

# Preview camera for every melee weapon: mostly from +X so the blade flat and the full silhouette
# (which lives in the YZ plane) read clearly, a bit from the front (-Y) and above.
VIEW = (1.0, -0.55, 0.3)

# ------------------------------------------------------------------------------------------------
# Material presets (prefix wma_ = weapons melee A)
# ------------------------------------------------------------------------------------------------
D = K.define_material
D("wma_blade", "metal", "aeb5bb", rough=0.46, wear=0.25, dirt=0.22)
D("wma_edge", "metal", "dde1e4", rough=0.42, wear=0.1, dirt=0.05)
D("wma_blade_worn", "metal", "9aa0a5", rough=0.5, dirt=0.6, rust=0.12)
D("wma_katana_body", "metal", "9aa1a7", rough=0.5, wear=0.15, dirt=0.12)
D("wma_hamon", "metal", "eceef0", rough=0.62, wear=0.05, dirt=0.04)
D("wma_blacksteel", "metal", "38383d", rough=0.5, wear=0.3, dirt=0.3)
D("wma_whitegold", "metal", "ecdcb0", rough=0.42, wear=0.12, dirt=0.05)
D("wma_whitegold_pale", "metal", "f5eedb", rough=0.42, wear=0.08, dirt=0.04)
D("wma_meteor", "metal", "8a857e", rough=0.56, wear=0.35, dirt=0.4, rust=0.08)
D("wma_glass_sea", "glass", "86b3a6")
D("wma_paper_steel", "metal", "d4cfc2", rough=0.48, wear=0.1, dirt=0.1)
D("wma_mirror_steel", "metal", "e2e8ec", rough=0.3, wear=0.05, dirt=0.03)
D("wma_same_black", "leather", "2c2b30")
D("wma_lacquer_vermilion", "enamel", "8c2a1c")
D("wma_ball_iron", "metal", "57544f", rough=0.62, rust=0.3, dirt=0.6)
D("wma_bark_grey", "bark", "4f463c")
D("wma_galv", "metal", "a3a8aa", rough=0.58, wear=0.3, dirt=0.6)
D("wma_stop_red", "enamel", "9c2b25")
D("wma_stop_white", "enamel", "d8d4c8")
D("wma_primer", "painted", "6b3a2c", rust=0.6)
D("wma_hazard", "painted", "c49a2c", rust=0.3)
D("wma_olive", "painted", "4c513b", rust=0.22)
D("wma_axe_red", "painted", "8a2e26", rust=0.45)
D("wma_lacquer_red", "enamel", "5e1814")
D("wma_lacquer_black", "enamel", "151318")
D("wma_same", "leather", "d6cfbe")
D("wma_ito_black", "fabric", "1c1b20", weave=0.02)
D("wma_ito_blue", "fabric", "3c5776", weave=0.02)
D("wma_ito_red", "fabric", "6a201c", weave=0.02)
D("wma_ito_white", "fabric", "cfcabd", weave=0.02)
D("wma_ivory", "bone", "e4d9bf")
D("wma_rat_tooth", "bone", "c2843c")
D("wma_gargoyle", "stone", "6a6763")
D("wma_creosote", "wood", "33261b", weathered=0.25)
D("wma_hickory", "wood", "9b7752")
D("wma_red_plastic", "plastic", "8a2a24")
D("wma_bottle_glass", "glass", "4d7448")
D("wma_tape_black", "fabric", "232326", rough=0.5, weave=0.05)
D("wma_twine", "fabric", "9a8762", weave=0.015, coarse=1.0)
D("wma_felt", "fabric", "8d8a84", weave=0.01)
D("wma_fang_stone", "stone", "8b8780")
D("wma_ash_crust", "stone", "26221f")
D("wma_forged", "metal", "7c7771", rough=0.56, rust=0.35, dirt=0.65)
D("wma_leather_blue", "leather", "34465e")
D("wma_steel_rough", "metal", "959ba0", rough=0.52, wear=0.3, dirt=0.4)
D("wma_meteor_rock", "stone", "34302d")

# ------------------------------------------------------------------------------------------------
# Low-level mesh building
# ------------------------------------------------------------------------------------------------
def mesh_obj(verts, faces, color, name="mesh", hard=True, nobevel=False, mats=None, face_mats=None):
    """Mesh object from raw verts/faces. mats = extra material presets; face_mats = material index per face."""
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    bm.verts.ensure_lookup_table()
    for f in faces:
        try:
            bm.faces.new([vs[i] for i in f])
        except ValueError:
            pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob["ak_hard"] = bool(hard)
    K.set_color(ob, color)
    for m in (mats or []):
        ob.data.materials.append(MAT.material(m))
    if face_mats is not None and len(face_mats) == len(me.polygons):
        me.polygons.foreach_set("material_index", face_mats)
        me.update()
    if nobevel:
        ob["ak_nobevel"] = True
    return ob


def loft(sections, color, seg_mats=None, mats=None, cap0=True, cap1=True, name="loft", hard=True,
         nobevel=True, cap_mat=0, strip_mats=None):
    """Skin a list of rings. Each ring is a list of (x,y,z) with the same point count, or a single
    point (pole). seg_mats[k] = material index for the strip between ring point k and k+1.
    Caps are fans around the ring centroid (robust for non-planar rings)."""
    verts, faces, fm = [], [], []
    rings = []
    for sec in sections:
        idx = []
        for p in sec:
            idx.append(len(verts))
            verts.append(tuple(p))
        rings.append(idx)
    n = max(len(r) for r in rings)
    sm = seg_mats or [0] * n
    for si, (a, b) in enumerate(zip(rings[:-1], rings[1:])):
        if len(a) == 1 and len(b) == 1:
            continue
        for k in range(n):
            k2 = (k + 1) % n
            if len(a) == 1:
                faces.append((a[0], b[k], b[k2]))
            elif len(b) == 1:
                faces.append((a[k], a[k2], b[0]))
            else:
                faces.append((a[k], a[k2], b[k2], b[k]))
            fm.append(strip_mats[si] if strip_mats else sm[k])
    for ring, use in ((rings[0], cap0), (rings[-1], cap1)):
        if use and len(ring) > 2:
            c = Vector((0, 0, 0))
            for i in ring:
                c += Vector(verts[i])
            c /= len(ring)
            ci = len(verts)
            verts.append(tuple(c))
            for k in range(len(ring)):
                faces.append((ring[k], ring[(k + 1) % len(ring)], ci))
                fm.append(cap_mat)
    return mesh_obj(verts, faces, color, name=name, hard=hard, nobevel=nobevel, mats=mats, face_mats=fm)


def xform(ob, M):
    ob.data.transform(M)
    ob.data.update()
    return ob


def align_z(ob, p0, p1, roll=0.0):
    """Object modelled along local +Z starting at the origin -> rotate so +Z points p0->p1, move to p0."""
    d = Vector(p1) - Vector(p0)
    q = d.normalized().to_track_quat('Z', 'Y')
    R = q.to_matrix().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, 'Z')
    return xform(ob, Matrix.Translation(Vector(p0)) @ R)


def lerp(a, b, t):
    return a + (b - a) * t


def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------------------------------------
# Blades
# ------------------------------------------------------------------------------------------------
def blade2(z0, z1, width, thick, n=24, center=None, fuller=None, fuller_w=0.2, bevel=0.32,
           color="wma_blade", edge_color="wma_edge", fuller_color=None, name="blade", tip_point=True,
           xoff=None):
    """Double-edged blade from z0 to z1. width(t)/thick(t) are full width/thickness at t in [0,1].
    center(t) = Y offset of the centreline (curves, waves). fuller(t) = groove depth as a fraction of
    half-thickness (0 = none). bevel = edge-bevel band as a fraction of half-width.
    Edge bevels use edge_color (2nd material); fuller faces can use fuller_color (3rd material)."""
    center = center or (lambda t: 0.0)
    fuller = fuller or (lambda t: 0.0)
    xoff = xoff or (lambda t: 0.0)
    secs = []
    bf = 1.0 - bevel
    for i in range(n + 1):
        t = i / n
        z = lerp(z0, z1, t)
        w = width(t) / 2
        h = thick(t) / 2
        c = center(t)
        xo = xoff(t)
        if i == n and tip_point and w < 1e-4:
            secs.append([(xo, c, z)])
            continue
        f = fuller(t)
        fw = min(fuller_w, bf * 0.8)
        pos = [(0, -w), (h, -w * bf), (h, -w * fw), (h * (1 - f), 0), (h, w * fw), (h, w * bf), (0, w),
               (-h, w * bf), (-h, w * fw), (-h * (1 - f), 0), (-h, -w * fw), (-h, -w * bf)]
        secs.append([(x + xo, y + c, z) for x, y in pos])
    fm = 2 if fuller_color else 0
    seg = [1, 0, fm, fm, 0, 1, 1, 0, fm, fm, 0, 1]
    mats = [edge_color] + ([fuller_color] if fuller_color else [])
    return loft(secs, color, seg_mats=seg, mats=mats, name=name)


def blade1(z0, z1, edge, spine, thick, n=30, ridge=0.6, hamon=None, back="peak", curve=None,
           color="wma_blade", edge_color="wma_edge", name="blade1", tip_point=True, groove=None):
    """Single-edged blade. edge(t)/spine(t) = Y of the cutting edge (negative side) and the back.
    thick(t) = thickness at the ridge. ridge = ridge line position as a fraction edge->spine
    (shinogi for katanas). hamon(t) = fraction edge->spine where the edge material stops (default 0.18).
    back: 'peak' (katana iori-mune), 'round', 'square'. curve(t) = extra Y offset (sori).
    groove(t) = bo-hi depth fraction cut into the face between ridge and back (0 = none)."""
    hamon = hamon or (lambda t: 0.18)
    curve = curve or (lambda t: 0.0)
    groove = groove or (lambda t: 0.0)
    secs = []
    for i in range(n + 1):
        t = i / n
        z = lerp(z0, z1, t)
        ye, ys = edge(t), spine(t)
        wdt = ys - ye
        h = thick(t) / 2
        c = curve(t)
        if i == n and tip_point and wdt < 1e-4:
            secs.append([(0, ys + c, z)])
            continue
        yr = ye + ridge * wdt
        yh = ye + min(hamon(t), ridge * 0.92) * wdt
        xh = h * (yh - ye) / max(yr - ye, 1e-6)
        g = groove(t)
        yg = yr + 0.45 * (ys - yr)
        if back == "peak":
            sx, sy = h * 0.72, ys - min(h * 0.9, wdt * 0.12)
        elif back == "round":
            sx, sy = h * 0.8, ys - min(h * 0.5, wdt * 0.1)
        else:
            sx, sy = h * 0.98, ys - min(h * 0.12, wdt * 0.05)
        gx = h * (1 - g) + (sx - h) * 0.45
        pos = [(0, ye), (xh, yh), (h, yr), (gx, yg), (sx, sy), (0, ys), (-sx, sy), (-gx, yg), (-h, yr), (-xh, yh)]
        secs.append([(x, y + c, z) for x, y in pos])
    seg = [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
    return loft(secs, color, seg_mats=seg, mats=[edge_color], name=name)


def kissaki(t, t_k, w_base):
    """Katana/fukura tip helper: width multiplier that rounds the edge up into the point after t_k."""
    if t <= t_k:
        return 1.0
    u = (t - t_k) / (1 - t_k)
    return math.sqrt(max(0.0, 1 - u * u))


# ------------------------------------------------------------------------------------------------
# Hilt parts
# ------------------------------------------------------------------------------------------------
def helix(z0, z1, r, turns, cord, color, segs=6, phase=0.0, ry=None, pts_per_turn=14, name="helix", flat=1.0):
    ry = ry if ry is not None else r
    if cord < 0.013:
        segs, pts_per_turn = min(segs, 4), min(pts_per_turn, 10)
    N = max(int(turns * pts_per_turn), 4)
    pts = []
    for i in range(N + 1):
        t = i / N
        a = phase + 2 * math.pi * turns * t
        pts.append((math.cos(a) * r, math.sin(a) * ry, lerp(z0, z1, t)))
    return tube(pts, cord, color=color, segs=segs, name=name, flat=flat)


def bands(z0, z1, r, n, cord, color, tilt=8, seg=16, seg2=6, rx=None, ry=None, name="band"):
    """n wrapped bands (leather/cloth/tape strips) alternately tilted, like the example machete."""
    out = []
    for i in range(n):
        z = lerp(z0, z1, (i + 0.5) / n)
        if rx or ry:
            out.append(wire_ring(z, r, cord, color, rx=rx, ry=ry, n=seg, tilt=tilt if i % 2 else -tilt))
        else:
            out.append(torus(r, cord, loc=(0, 0, z), rot=(tilt if i % 2 else -tilt, 0, 0), color=color, seg=seg,
                             seg2=seg2, name=name))
    return out


def flat_bands(z0, z1, r, n, width, thick, color, tilt=10, segs=18, rx=None, ry=None):
    """Overlapping flat strap wraps (leather/tape): short wide tubes (ribbons) around the grip."""
    out = []
    rx = rx or r
    ry = ry or r
    for i in range(n):
        z = lerp(z0, z1, (i + 0.5) / n)
        a = math.radians(tilt if i % 2 else -tilt)
        pts = []
        for k in range(segs + 1):
            u = 2 * math.pi * k / segs
            x, y = math.cos(u) * rx, math.sin(u) * ry
            pts.append((x, y, z + math.tan(a) * y))
        # ribbon: lathe-like strip via loft of 4-point cross-sections
        secs = []
        for k in range(segs):
            u = 2 * math.pi * k / segs
            nx, ny = math.cos(u), math.sin(u)
            x, y = nx * rx, ny * ry
            zz = z + math.tan(a) * y
            secs.append((x, y, zz, nx, ny))
        verts, faces = [], []
        for (x, y, zz, nx, ny) in secs:
            for (dn, dz) in ((0, -width / 2), (thick, -width / 2 + thick * 0.5), (thick, width / 2 - thick * 0.5), (0, width / 2)):
                verts.append((x + nx * dn, y + ny * dn, zz + dz))
        m = len(secs)
        for k in range(m):
            a0, b0 = k * 4, ((k + 1) % m) * 4
            for j in range(3):
                faces.append((a0 + j, b0 + j, b0 + j + 1, a0 + j + 1))
            faces.append((a0 + 3, b0 + 3, b0, a0))
        out.append(mesh_obj(verts, faces, color, name="strap", hard=False))
    return out


def ito(z0, z1, ax, ay, n, color, cord=0.05, under=None, segs=4, flat=0.4):
    """Japanese diamond (hishigami) cord wrap over an elliptical grip (ax = half-thickness X,
    ay = half-width Y). Returns cord tubes. The diamonds between them show the grip underneath."""
    out = []
    step = (z1 - z0) / n
    for i in range(n):
        za, zb = z0 + i * step, z0 + (i + 1) * step
        for side in (1, -1):
            for flip in (0, 1):
                pts = []
                for k in range(7):
                    u = k / 6
                    ang = math.pi * u   # from -Y edge over the +/-X face to +Y edge
                    y = -math.cos(ang) * (ay + cord * 0.5)
                    x = side * math.sin(ang) * (ax + cord * 0.6)
                    zz = lerp(za, zb, u) if flip == 0 else lerp(zb, za, u)
                    pts.append((x, y if flip == 0 else y, zz))
                out.append(tube(pts, cord, color=color, segs=segs, flat=flat, name="ito"))
    return out


def rivet(p, axis="X", r=0.03, length=0.2, color="brass", head=None, segs=8):
    """Rivet through a part: a pin plus two domed heads at +-length/2 along the axis."""
    out = []
    rot = {"X": (0, 90, 0), "Y": (90, 0, 0), "Z": (0, 0, 0)}[axis]
    hr = head or r * 1.5
    for s in (-1, 1):
        o = [0, 0, 0]
        o["XYZ".index(axis)] = s * length / 2
        prof = [(hr, -0.002), (hr * 0.92, hr * 0.25), (hr * 0.55, hr * 0.5), (0, hr * 0.6)]
        d = lathe(prof, color=color, segs=segs, name="rivet")
        if s < 0:
            move(d, rot=(180, 0, 0))
        move(d, rot=rot)
        move(d, loc=(p[0] + o[0], p[1] + o[1], p[2] + o[2]))
        out.append(d)
    return out


def hexbolt(p, axis="X", size=0.06, length=0.3, color="steel_dark", nut=True, washer=True):
    """Hex bolt head on the +axis side, nut on the -axis side, washer under each."""
    out = []
    rot = {"X": (0, 90, 0), "Y": (90, 0, 0), "Z": (0, 0, 0)}[axis]
    ai = "XYZ".index(axis)

    def at(off):
        q = list(p)
        q[ai] += off
        return tuple(q)
    out.append(cyl(size, size * 0.7, loc=at(length / 2 + size * 0.35 + (0.012 if washer else 0)), rot=rot, color=color, segs=6))
    if washer:
        out.append(cyl(size * 1.45, 0.024, loc=at(length / 2 + 0.012), rot=rot, color="steel", segs=14))
    if nut:
        out.append(cyl(size, size * 0.8, loc=at(-length / 2 - size * 0.4 - (0.012 if washer else 0)), rot=rot, color=color, segs=6))
        if washer:
            out.append(cyl(size * 1.45, 0.024, loc=at(-length / 2 - 0.012), rot=rot, color="steel", segs=14))
        out.append(cyl(size * 0.5, length + size * 2.2, loc=at(-size * 0.3), rot=rot, color=color, segs=8))
    return out


def closed_tube(points, radius, color, segs=8, name="ctube", flat=1.0):
    """Closed tube around a (roughly planar) loop of points: rings, chain links, wire loops."""
    P = [Vector(p) for p in points]
    n = len(P)
    C = sum(P, Vector((0, 0, 0))) / n
    N = Vector((0, 0, 0))
    for i in range(n):
        N += (P[i] - C).cross(P[(i + 1) % n] - C)
    N = N.normalized() if N.length > 1e-9 else Vector((0, 0, 1))
    verts, faces = [], []
    for i in range(n):
        T = (P[(i + 1) % n] - P[i - 1]).normalized()
        S = T.cross(N).normalized()
        for k in range(segs):
            a = 2 * math.pi * k / segs
            verts.append(tuple(P[i] + S * (math.cos(a) * radius) + N * (math.sin(a) * radius * flat)))
    for i in range(n):
        for k in range(segs):
            a, b = i * segs + k, i * segs + (k + 1) % segs
            c, d = ((i + 1) % n) * segs + (k + 1) % segs, ((i + 1) % n) * segs + k
            faces.append((a, b, c, d))
    return mesh_obj(verts, faces, color, name=name, hard=False)


def oval(rx, ry, n=16, z=0.0):
    return [(math.cos(2 * math.pi * i / n) * rx, math.sin(2 * math.pi * i / n) * ry, z) for i in range(n)]


def chain(points, link_len=0.3, wire=0.04, color="steel_dark", segs=6, width=None, n=14):
    """Chain of oval links along a polyline (consecutive links rotated 90 deg about the path)."""
    out = []
    path = K.smooth_path(points, 6) if len(points) > 2 else [tuple(p) for p in points]
    P = [Vector(p) for p in path]
    L = [0.0]
    for a, b in zip(P[:-1], P[1:]):
        L.append(L[-1] + (b - a).length)
    total = L[-1]
    step = link_len - wire * 2.2
    nlinks = max(1, int(round(total / step)))
    w = width or link_len * 0.62

    def at(s):
        for i in range(len(L) - 1):
            if L[i + 1] >= s:
                u = (s - L[i]) / max(L[i + 1] - L[i], 1e-9)
                return P[i].lerp(P[i + 1], u), (P[i + 1] - P[i]).normalized()
        return P[-1], (P[-1] - P[-2]).normalized()
    for i in range(nlinks):
        c, tdir = at((i + 0.5) * total / nlinks)
        lk = closed_tube(oval(w / 2 - wire, link_len / 2 - wire, n), wire, color, segs=segs, name="link")
        q = tdir.to_track_quat('Y', 'Z')
        R = q.to_matrix().to_4x4() @ Matrix.Rotation(math.radians(90 * (i % 2)), 4, 'Y')
        xform(lk, Matrix.Translation(c) @ R)
        out.append(lk)
    return out


def wire_ring(z, r, cord, color, rx=None, ry=None, n=18, tilt=0.0):
    ob = closed_tube(oval(rx or r, ry or r, n), cord, color, segs=6, name="ring")
    if tilt:
        move(ob, rot=(tilt, 0, 0))
    return move(ob, loc=(0, 0, z))


def octagon(r, rot_off=22.5):
    return [(math.cos(math.radians(rot_off + 45 * i)) * r, math.sin(math.radians(rot_off + 45 * i)) * r) for i in range(8)]


def prep_normals(objs, angle=38):
    """WORKAROUND for a kit issue: core._triangulate keeps custom normals while faces are still flat, and
    core._shade_smooth then flips faces to smooth, which reinterprets those normals and rounds off every
    hard edge. Setting smooth + auto-smooth on each part *before* export makes the frozen normals correct."""
    for o in objs:
        me = o.data
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.use_auto_smooth = True
        me.auto_smooth_angle = math.radians(angle)
        me.update()


def export(parts, gdd_name, category, roblox, notes="", tex=None, fit=None):
    """Export with the melee conventions (grip centre = origin). fit = max overall length along Z:
    if the model is longer it is scaled down uniformly about the grip."""
    parts = [o for o in parts if o is not None]
    if fit:
        mn, mx = K.bounds(parts)
        L = mx.z - mn.z
        if L > fit:
            s = fit / L
            for o in parts:
                move(o, scale=(s, s, s))
    prep_normals(parts)
    return K.export_asset(parts, safe_name(gdd_name), category, origin=(0, 0, 0), roblox=roblox, notes=notes,
                          view=VIEW, tex=tex)


def cut(ob, cutters, solver='EXACT'):
    """Boolean-difference the cutters out of ob (then delete the cutters)."""
    for c in cutters:
        m = ob.modifiers.new("cut", 'BOOLEAN')
        m.operation = 'DIFFERENCE'
        m.solver = solver
        m.object = c
        c.hide_render = True
        K.apply_modifiers(ob)
    for c in cutters:
        K.delete(c)
    return ob


def yz_slab(outline_yz, thickness, x=0.0, color="steel", name="yzslab"):
    """Flat plate whose outline is given in (y, z) and whose thickness runs along X (centred on x)."""
    ob = slab([(y, z) for y, z in outline_yz], thickness, color=color, name=name)
    # local x -> world Y, local y -> world Z, local z -> world X
    M = Matrix(((0, 0, 1, x), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    return xform(ob, M)


def yz_blade(outline_yz, thickness, spine, flat=0.4, color="steel", name="yzblade"):
    """K.blade() whose outline is given in (y, z): edges sharpened toward the outline, flat faces +-X.
    spine = the y value the inner flat is pulled toward (float or f(z))."""
    sp = spine if callable(spine) else (lambda u, s=spine: s)
    ob = blade([(z, y) for y, z in outline_yz], thickness=thickness, spine=lambda u: sp(u), flat=flat,
               color=color, name=name)
    return move(ob, rot=(0, -90, 0))


def ell_loft(zs, rx, ry, color, n=16, name="ell", hard=True, nobevel=False, cx=None, cy=None):
    """Loft of ellipses at heights zs with radii lists rx/ry (grips, ferrules, collars)."""
    secs = []
    for i, z in enumerate(zs):
        a, b = rx[i], ry[i]
        ox = cx[i] if cx else 0.0
        oy = cy[i] if cy else 0.0
        if a < 1e-5 and b < 1e-5:
            secs.append([(ox, oy, z)])
        else:
            secs.append([(ox + math.cos(2 * math.pi * k / n) * a, oy + math.sin(2 * math.pi * k / n) * b, z)
                         for k in range(n)])
    return loft(secs, color, name=name, hard=hard, nobevel=nobevel)


def outline_from(z0, z1, front, back, n=12):
    """Closed (y, z) outline from a front (-Y side) and back (+Y side) profile function of t in [0,1]."""
    up = [(back(i / n), lerp(z0, z1, i / n)) for i in range(n + 1)]
    down = [(front(i / n), lerp(z0, z1, i / n)) for i in range(n, -1, -1)]
    return up + down


def head_loft(stations, color, n=16, ex=0.7, ez=0.3, mats=None, strip_mats=None, warp=None, name="head"):
    """Loft along Y through XZ cross-sections (axe/hammer heads, antler palms).
    stations: [(y, half_thickness_x, z_bottom, z_top), ...]. Sections are rounded rectangles
    (superellipse exponents ex in X, ez in Z; smaller = boxier). warp(i, x, y, z) -> (x, y, z)."""
    secs = []
    for i, (y, hx, zb, zt) in enumerate(stations):
        zc, hz = (zb + zt) / 2, (zt - zb) / 2
        ring = []
        for k in range(n):
            a = 2 * math.pi * k / n
            c, s_ = math.cos(a), math.sin(a)
            x = hx * math.copysign(abs(c) ** ex, c)
            z = zc + hz * math.copysign(abs(s_) ** ez, s_)
            q = (x, y, z)
            if warp:
                q = warp(i, *q)
            ring.append(q)
        secs.append(ring)
    return loft(secs, color, mats=mats, strip_mats=strip_mats, name=name, nobevel=False)
