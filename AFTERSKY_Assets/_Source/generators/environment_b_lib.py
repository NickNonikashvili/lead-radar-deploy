"""Shared helpers for the environment_b generators (outer regions + sky).
Imported by environment_b_*.py. Only builds on the public kit API plus K._finish for raw meshes."""
import sys, os, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import bpy, bmesh
from mathutils import Vector, Matrix, noise as mn
from aftersky_kit import core as K
from aftersky_kit import materials as MAT
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, skin_body, smooth, add_noise, subdivide, bend, taper, move, dup, mirror,
                               safe_name)

TAU = math.pi * 2


# ------------------------------------------------------------------------------------------------
# raw mesh builders
# ------------------------------------------------------------------------------------------------
def mesh_obj(verts, faces, color="ash", name="mesh", hard=False, merge=0.0):
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        try:
            bm.faces.new([vs[i] for i in f])
        except ValueError:
            pass
    if merge > 0:
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge)
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=hard)


def revolve(profile, a0=0.0, a1=360.0, segs=24, color="ash", name="rev", hard=True, loc=(0, 0, 0), rot=(0, 0, 0),
            rfn=None):
    """Revolve a CLOSED profile polygon [(r, z), ...] about Z between angles a0..a1 (deg).
    Partial revolutions are capped. rfn(r, z, ang) -> r lets the caller deform the radius."""
    full = (a1 - a0) >= 359.99
    n = segs if full else segs + 1
    P = len(profile)
    verts, faces = [], []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / segs)
        c, s = math.cos(a), math.sin(a)
        for (r, z) in profile:
            rr = rfn(r, z, a) if rfn else r
            verts.append((rr * c, rr * s, z))
    for i in range(n if full else n - 1):
        i2 = (i + 1) % n
        for j in range(P):
            j2 = (j + 1) % P
            faces.append((i * P + j, i * P + j2, i2 * P + j2, i2 * P + j))
    if not full:
        faces.append(tuple(range(P)))
        faces.append(tuple((n - 1) * P + j for j in range(P)))
    ob = mesh_obj(verts, faces, color, name, hard=hard, merge=1e-5)
    if loc != (0, 0, 0) or rot != (0, 0, 0):
        move(ob, loc=loc, rot=rot)
    return ob


def loft(sections, color="ash", name="loft", cap=True, closed=True, hard=False):
    """Connect a list of cross-section loops (same point count each) into a skin. Caps the ends."""
    P = len(sections[0])
    verts, faces = [], []
    for s in sections:
        verts += [tuple(p) for p in s]
    for i in range(len(sections) - 1):
        for j in range(P if closed else P - 1):
            j2 = (j + 1) % P
            faces.append((i * P + j, i * P + j2, (i + 1) * P + j2, (i + 1) * P + j))
    if cap and closed:
        faces.append(tuple(reversed(range(P))))
        faces.append(tuple((len(sections) - 1) * P + j for j in range(P)))
    return mesh_obj(verts, faces, color, name, hard=hard, merge=1e-5)


def mound(fn, R, nr=12, nt=32, color="sand", name="mound", base=0.0, skirt=0.08, hard=False):
    """Closed mound over a polar footprint. R(theta)->edge radius, fn(x, y, u)->height above base (u=r/R)."""
    verts, faces = [], []
    verts.append((0, 0, base + fn(0.0, 0.0, 0.0)))
    for i in range(1, nr + 1):
        u = i / nr
        for k in range(nt):
            t = TAU * k / nt
            r = R(t) * u
            x, y = math.cos(t) * r, math.sin(t) * r
            verts.append((x, y, base + max(fn(x, y, u), skirt if i == nr else 0.02)))
    for k in range(nt):
        faces.append((0, 1 + k, 1 + (k + 1) % nt))
    for i in range(nr - 1):
        a, b = 1 + i * nt, 1 + (i + 1) * nt
        for k in range(nt):
            k2 = (k + 1) % nt
            faces.append((a + k, b + k, b + k2, a + k2))
    # skirt to the base plane + bottom cap
    o = 1 + (nr - 1) * nt
    bot = len(verts)
    for k in range(nt):
        x, y, _ = verts[o + k]
        verts.append((x, y, base))
    for k in range(nt):
        k2 = (k + 1) % nt
        faces.append((o + k, bot + k, bot + k2, o + k2))
    faces.append(tuple(reversed(range(bot, bot + nt))))
    return mesh_obj(verts, faces, color, name, hard=hard)


def bark_column(rfn, h, nz=24, segs=96, seed=0, color="bark", name="trunk", A1=0.9, A2=0.35, k1=2.2, k2=5.5,
                lump=0.7, z0=0.0, ends_match=True, twist=0.0, sway=0.0):
    """Giant tree trunk: a lathe with ridged-noise bark plates and deep vertical furrows. rfn(z)->radius.
    With ends_match the bark pattern at z=0 and z=h is the same for every seed, so sections whose end radius
    matches stack seamlessly (rotate them only by multiples of 360/segs deg... or not at all)."""
    _r = random.Random(seed * 7919 + 13)
    oa = Vector((_r.uniform(-1, 1), _r.uniform(-1, 1), _r.uniform(-1, 1))).normalized() * 2.6
    ob_ = Vector((_r.uniform(-1, 1), _r.uniform(-1, 1), _r.uniform(-1, 1))).normalized() * 1.8
    verts, faces = [], []
    for i in range(nz + 1):
        z = h * i / nz
        s1 = math.sin(math.pi * i / nz)
        s2 = math.sin(TAU * i / nz)
        if not ends_match:
            s1, s2 = 1.0 + z / h, z / h
        off = oa * s1 + ob_ * s2
        r0 = rfn(z)
        tw = math.radians(twist) * z / h
        sx = sway * math.sin(math.pi * z / h) * math.cos(seed * 2.1)
        sy = sway * math.sin(math.pi * z / h) * math.sin(seed * 2.1)
        for k in range(segs):
            t = TAU * k / segs
            c, si = math.cos(t - tw), math.sin(t - tw)
            q1 = Vector((c * k1, si * k1, 0)) + off
            q2 = Vector((c * k2, si * k2, 0)) + off * 1.3
            f = A1 * (min(abs(mn.noise(q1)) * 2.5, 1.0) - 0.5) + A2 * (min(abs(mn.noise(q2)) * 2.5, 1.0) - 0.5)
            lumps = lump * s1 * mn.noise(Vector((c * 1.1, si * 1.1, z * 0.07)) + oa)
            rr = r0 + f + lumps
            verts.append((math.cos(t) * rr + sx, math.sin(t) * rr + sy, z + z0))
    for i in range(nz):
        for k in range(segs):
            k2_ = (k + 1) % segs
            a, b = i * segs, (i + 1) * segs
            faces.append((a + k, a + k2_, b + k2_, b + k))
    faces.append(tuple(reversed(range(segs))))
    faces.append(tuple(nz * segs + k for k in range(segs)))
    return mesh_obj(verts, faces, color, name, hard=False)


def buttress_fin(ang, r_in, r_out, h0, w0=2.2, seed=0, color="bark", sway=0.25, nsec=10, nloop=14):
    """Plank buttress root: a tall thin fin from the trunk (r_in, height h0) down to the ground at r_out."""
    rnd = random.Random(seed)
    secs = []
    for i in range(nsec + 1):
        t = i / nsec
        s = r_in + (r_out - r_in) * t
        h = h0 * (1 - t) ** 1.7 + 0.5
        w = w0 * (0.55 + 0.45 * (1 - t)) + 0.35
        a = ang + sway * math.sin(t * 2.4 + seed) * t
        ca, sa = math.cos(a), math.sin(a)
        loop = []
        for j in range(nloop):
            ph = TAU * j / nloop
            z = h * (0.5 - 0.5 * math.cos(ph))
            lat = 0.5 * w * math.sin(ph) * (1.25 - 0.85 * z / h)
            x, y = ca * s - sa * lat, sa * s + ca * lat
            loop.append((x, y, z - 0.4))
        secs.append(loop)
    ob = loft(secs, color=color, name="fin")
    smooth(ob, 1)
    add_noise(ob, 0.25, scale=0.35, seed=seed)
    clamp_z(ob, 0.0)
    return ob


def register_big_bark():
    """Runtime-only material kind (this process only): bark with plate/furrow features sized for
    20-40 stud trunks, so the baked texture reads at giant-tree scale."""
    if "bark_big" in MAT.KINDS:
        return

    def _k_bark_big(g, base, p):
        s = p.get("scale", 0.3)
        st = p.get("stretch", (1, 1, 0.2))
        v = g.vec((s * st[0], s * st[1], s * st[2]))
        fur = g.voronoi(3, "DISTANCE_TO_EDGE", "Distance", vec=v)
        n = g.noise(5, 8, 0.65, vec=v)
        fine = g.noise(14, 6, 0.6, vec=g.vec((1, 1, 0.3)))
        h = g.math('ADD', g.math('MULTIPLY', g.ramp(fur, [(0.0, 0.0), (0.1, 1.0)]), 0.55), g.math('MULTIPLY', n, 0.3))
        h = g.math('ADD', h, g.math('MULTIPLY', fine, 0.15))
        col = g.ramp(h, [(0.1, MAT._shade(base, 0.35)), (0.55, base), (1.0, MAT._shade(base, 1.35))])
        moss = g.ramp(g.noise(0.35, 6, 0.6), [(0.55, 0.0), (0.7, 1.0)])
        col = g.mix(g.math('MULTIPLY', moss, p.get("moss", 0.55)), col, MAT.hex_rgb("47603a"))
        lich = g.ramp(g.noise(1.2, 4, 0.6), [(0.68, 0.0), (0.74, 1.0)])
        col = g.mix(g.math('MULTIPLY', lich, 0.35), col, MAT.hex_rgb("8a8f78"))
        col = MAT._dirt(g, col, 0.6, 1.0)
        g.bump(h, 0.9, 0.25)
        g.out_color(col); g.out_rough(0.92); g.out_metal(0.0)
    MAT.KINDS["bark_big"] = _k_bark_big


# ------------------------------------------------------------------------------------------------
# placement helpers
# ------------------------------------------------------------------------------------------------
def _basis(d, up=(0, 0, 1)):
    d = Vector(d).normalized()
    u = Vector(up)
    if abs(d.dot(u)) > 0.98:
        u = Vector((1, 0, 0)) if abs(d.x) < 0.9 else Vector((0, 1, 0))
    x = d.cross(u).normalized()
    z = x.cross(d).normalized()
    return x, d, z


def beam(p1, p2, w=0.3, h=0.3, color="steel", up=(0, 0, 1), bevel=0.0, segments=1, name="beam", ext=0.0):
    """Box whose length (local Y) runs from p1 to p2 (extended by ext at both ends)."""
    p1, p2 = Vector(p1), Vector(p2)
    L = (p2 - p1).length + 2 * ext
    ob = box((w, L, h), color=color, bevel=bevel, segments=segments, name=name)
    x, y, z = _basis(p2 - p1, up)
    M = Matrix(((x.x, y.x, z.x, 0), (x.y, y.y, z.y, 0), (x.z, y.z, z.z, 0), (0, 0, 0, 1)))
    ob.data.transform(M)
    ob.data.transform(Matrix.Translation((p1 + p2) / 2))
    ob.data.update()
    return ob


def strut(p1, p2, r=0.15, color="steel", segs=6, name="strut"):
    return tube([p1, p2], r, color=color, segs=segs, name=name)


def orient(ob, d, up=(0, 0, 1), loc=(0, 0, 0)):
    """Rotate an object built along +Z so its +Z points along d, then translate."""
    d = Vector(d).normalized()
    q = Vector((0, 0, 1)).rotation_difference(d)
    ob.data.transform(q.to_matrix().to_4x4())
    ob.data.transform(Matrix.Translation(Vector(loc)))
    ob.data.update()
    return ob


def clamp_z(ob, zmin=None, zmax=None):
    for v in ob.data.vertices:
        if zmin is not None and v.co.z < zmin:
            v.co.z = zmin
        if zmax is not None and v.co.z > zmax:
            v.co.z = zmax
    ob.data.update()
    return ob


def displace(ob, fn):
    """fn(Vector co) -> Vector new co"""
    for v in ob.data.vertices:
        v.co = fn(v.co.copy())
    ob.data.update()
    return ob


def noise_world(ob, amount=0.3, scale=0.2, seed=0, axis=None):
    """Displace by 3D noise in world space (axis=None -> along vertex normals)."""
    off = Vector((seed * 1.9, seed * 4.1, seed * 2.3))
    me = ob.data
    me.update()
    for v in me.vertices:
        p = v.co * scale + off
        n = mn.noise(p) + 0.5 * mn.noise(p * 2.2)
        d = v.normal if axis is None else Vector(axis)
        v.co += d * n * amount
    me.update()
    return ob


def cap_layer(src, color="snow", thresh=0.45, thick=0.25, lift=0.04, noise_amt=0.0, seed=0, name="cap",
              min_z=None, ragged=0.25):
    """A layer (snow, moss, ash) covering the up-facing faces of src. Returns a new solid object."""
    bm = bmesh.new()
    bm.from_mesh(src.data)
    bm.transform(src.matrix_world)
    bm.normal_update()
    offk = Vector((seed * 1.3 + 5, seed * 0.9 - 2, seed * 2.1))
    def _th(f):
        c = f.calc_center_median()
        return thresh + ragged * mn.noise(c * 0.35 + offk)
    kill = [f for f in bm.faces if f.normal.z < _th(f) or (min_z is not None and f.calc_center_median().z < min_z)]
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context='VERTS')
    if not bm.faces:
        bm.free()
        return None
    bm.normal_update()
    off = Vector((seed * 2.3, seed * 0.7, seed * 1.1))
    for v in bm.verts:
        n = v.normal
        k = lift
        if noise_amt:
            k += noise_amt * max(0.0, 0.6 + mn.noise(v.co * 0.6 + off))
        v.co += n * k
    # thin the rim so the layer feathers out
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=-thick)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob["ak_hard"] = False
    return K.set_color(ob, color)


def set_face_colors(ob, colors, fn):
    """Multi-material object. colors: list of presets; fn(face_center, face_normal) -> index."""
    ob.data.materials.clear()
    for c in colors:
        ob.data.materials.append(MAT.material(c))
    for p in ob.data.polygons:
        p.material_index = fn(p.center, p.normal)
    ob["ak_color"] = colors[0]
    return ob


def jag(outline_pts, amt=0.3, seed=0, closed=True):
    """Subdivide a polygon outline and jitter it for broken/jagged edges."""
    rnd = random.Random(seed)
    out = []
    n = len(outline_pts)
    for i in range(n if closed else n - 1):
        a = Vector(outline_pts[i])
        b = Vector(outline_pts[(i + 1) % n])
        L = (b - a).length
        steps = max(1, int(L / max(amt * 2.0, 0.05)))
        nrm = Vector((-(b - a).y, (b - a).x)).normalized() if L > 0 else Vector((0, 0))
        for s in range(steps):
            t = s / steps
            p = a.lerp(b, t)
            if s > 0:
                p = p + nrm * rnd.uniform(-amt, amt)
            out.append((p.x, p.y))
    if not closed:
        out.append(tuple(outline_pts[-1]))
    return out


def wall_pieces(L, H, openings, make):
    """Split a wall [0..L]x[0..H] around rectangular openings (x0, x1, z0, z1) into solid pieces.
    make(x0, x1, z0, z1) -> object. Openings must not overlap in X."""
    ops = sorted(openings)
    xs = [0.0]
    for o in ops:
        xs += [o[0], o[1]]
    xs.append(L)
    parts = []
    oi = 0
    for i in range(len(xs) - 1):
        x0, x1 = xs[i], xs[i + 1]
        if x1 - x0 < 1e-4:
            continue
        if i % 2 == 1:  # an opening interval
            o = ops[i // 2]
            if o[2] > 1e-4:
                parts.append(make(x0, x1, 0.0, o[2]))
            if o[3] < H - 1e-4:
                parts.append(make(x0, x1, o[3], H))
        else:
            parts.append(make(x0, x1, 0.0, H))
    return [p for p in parts if p is not None]


def frond(length=3.0, width=0.6, arch=0.6, n=11, color="leaf", name="frond", serr=6, droop=0.0):
    """Fern frond built along +X from the origin: a serrated, V-folded strip arching up then down."""
    verts, faces = [], []
    pts = []
    for i in range(n + 1):
        t = i / n
        x = length * t
        z = arch * math.sin(math.pi * t * 0.85) - droop * t * t * length * 0.3
        w = width * math.sin(math.pi * min(1.0, t * 1.1 + 0.05)) * (1.0 - 0.15 * t)
        s = 0.55 + 0.45 * abs(math.sin(math.pi * serr * t))
        pts.append((x, z, w * s))
    for (x, z, w) in pts:
        verts += [(x, -w, z - 0.15 * w), (x, 0.0, z + 0.03), (x, w, z - 0.15 * w)]
    for i in range(n):
        a, b = i * 3, (i + 1) * 3
        faces.append((a, b, b + 1, a + 1))
        faces.append((a + 1, b + 1, b + 2, a + 2))
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.03)
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=False)


def leaf_spray(size=1.0, color="leaf", lobes=5, seed=0, name="spray"):
    """Star-shaped card that reads as a little cluster of leaves (for foliage masses)."""
    rnd = random.Random(seed)
    o = []
    for k in range(lobes * 2):
        a = TAU * k / (lobes * 2)
        r = size * (rnd.uniform(0.8, 1.05) if k % 2 == 0 else rnd.uniform(0.3, 0.45))
        o.append((math.cos(a) * r, math.sin(a) * r))
    return slab(o, 0.04, color=color, name=name)


def leaf_slab(size=0.6, color="leaf", loc=(0, 0, 0), rot=(0, 0, 0), name="leaf"):
    o = [(0, 0), (0.3, 0.22), (0.65, 0.2), (1.0, 0.0), (0.65, -0.2), (0.3, -0.22)]
    o = [(x * size, y * size) for x, y in o]
    return slab(o, 0.03, loc=loc, rot=rot, color=color, name=name)


def vine(points, r=0.12, color="bark_dark", leaves=0, leaf_color="leaf_dark", seed=0, leaf_size=0.5, smooth_n=3):
    """A vine/creeper tube with optional leaves along it. Returns a list of objects."""
    rnd = random.Random(seed)
    parts = [tube(points, r, color=color, segs=6, smooth=smooth_n, name="vine")]
    if leaves:
        pts = K.smooth_path(points, 4)
        for i in range(leaves):
            j = rnd.randrange(1, len(pts) - 1)
            p = Vector(pts[j])
            parts.append(leaf_slab(leaf_size * rnd.uniform(0.7, 1.3), leaf_color, loc=tuple(p),
                                   rot=(rnd.uniform(-60, 60), rnd.uniform(-40, 40), rnd.uniform(0, 360))))
    return parts


def hanging_strands(top_pts, length_fn, r=0.1, color="kelp", seed=0, sway=0.4, segs=5):
    rnd = random.Random(seed)
    out = []
    for p in top_pts:
        L = length_fn(rnd)
        n = 5
        pts = [(p[0] + rnd.uniform(-sway, sway) * (i / n), p[1] + rnd.uniform(-sway, sway) * (i / n),
                p[2] - L * i / n) for i in range(n + 1)]
        out.append(tube(pts, [r * (1 - 0.7 * i / n) + 0.01 for i in range(n + 1)], color=color, segs=segs,
                        smooth=2, name="strand"))
    return out


def rebar(start, direction, length, seed=0, r=0.07, kinks=3, color="rust"):
    rnd = random.Random(seed)
    d = Vector(direction).normalized()
    p = Vector(start)
    pts = [tuple(p)]
    for i in range(kinks):
        d = (d + Vector((rnd.uniform(-0.5, 0.5), rnd.uniform(-0.5, 0.5), rnd.uniform(-0.5, 0.3)))).normalized()
        p = p + d * (length / kinks)
        pts.append(tuple(p))
    return tube(pts, r, color=color, segs=6, name="rebar")


def bolt_ring(center, R, n, r=0.08, h=0.08, axis_rot=(0, 0, 0), color="steel_dark"):
    out = []
    for i in range(n):
        a = TAU * i / n
        b = cyl(r, h, loc=(math.cos(a) * R, math.sin(a) * R, 0), color=color, segs=6)
        move(b, rot=axis_rot, loc=center)
        out.append(b)
    return out


def chunk(size, loc=(0, 0, 0), rot=(0, 0, 0), color="concrete", seed=0, noise_amt=0.08, cuts=2):
    """Broken concrete/stone chunk: subdivided box with noisy surface."""
    b = box(size, color=color)
    subdivide(b, cuts)
    rnd = random.Random(seed)
    for v in b.data.vertices:
        v.co += Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * noise_amt * min(size)
    b.data.update()
    b["ak_hard"] = True
    b["ak_nobevel"] = True
    move(b, rot=rot, loc=loc)
    return b


def hard_edges(ob, angle=50.0):
    """Split edges sharper than `angle` so smooth shading cannot blend across hard corners."""
    m = ob.modifiers.new("EdgeSplit", 'EDGE_SPLIT')
    m.split_angle = math.radians(angle)
    m.use_edge_angle = True
    m.use_edge_sharp = False
    return ob


def export(parts, name, cat, origin="bottom", notes="", roblox="Anchored static environment piece.", view=None, tex=None):
    parts = [p for p in parts if p is not None]
    for p in parts:
        # hard-surface parts that the kit will not auto-bevel get split normals at sharp edges
        kind = MAT.PRESETS.get(p.get("ak_color", "ash"), ("ash",))[0]
        if p.get("ak_hard") and (p.get("ak_nobevel") or kind not in K.HARD_KINDS) and kind not in ("glow", "void"):
            hard_edges(p)
    return K.export_asset(parts, name, cat, origin=origin, notes=notes, roblox=roblox, view=view, tex=tex)


def flat(lst):
    out = []
    for x in lst:
        if isinstance(x, (list, tuple)):
            out += flat(x)
        elif x is not None:
            out.append(x)
    return out


def register_lowao(kind, dist=0.04):
    """Runtime-only variant '<kind>_lowao' of an existing kind without AO-based grime.
    Used for stepped geometry (clapboards, shingles) where normal-range AO turns every board into grime."""
    name = kind + "_lowao"
    if name in MAT.KINDS:
        return name
    base_fn = MAT.KINDS[kind]

    def _k(g, base, p):
        orig = g.cavity
        g.cavity = lambda *a, **k: g.math('MULTIPLY', 0.0, 0.0)   # no AO grime (stepped geometry reads as dirt)
        try:
            base_fn(g, base, p)
        finally:
            g.cavity = orig
    MAT.KINDS[name] = _k
    return name


register_big_bark()
for _k in ("painted", "asphalt", "wood", "concrete"):
    K.HARD_KINDS.add(register_lowao(_k))
