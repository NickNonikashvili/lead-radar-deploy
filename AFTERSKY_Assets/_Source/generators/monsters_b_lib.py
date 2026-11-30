"""Shared helpers for the monsters_b* generators (late-game monsters, bosses, Depth Lords, factions).
Imported by monsters_b1.py / monsters_b2.py / monsters_b3.py. Not a generator by itself.

Anatomy helpers build skeleton graphs for K.skin_body (Skel), R15 humanoid bodies (human), quadruped
legs, hands, heads, and surface details (scatter, glow cracks, fur tufts, shards).  Asm collects parts and
which bone each rigid part belongs to, so rigs are one call.
"""
import sys, os, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import bpy, bmesh
from mathutils import Vector, Matrix
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, skin_body, make_bone, smooth, add_noise, subdivide, bend, taper, move, dup,
                               mirror, safe_name)

# ------------------------------------------------------------------------------------------------
# Materials (prefix mb_ = monsters_b)
# ------------------------------------------------------------------------------------------------
D = K.define_material
D("mb_glassfang", "glass", "d6e6de", rough=0.04)
D("mb_sandglass", "glass", "cdb98c", rough=0.1)
D("mb_smokeglass", "glass", "5d6660", rough=0.08)
D("mb_mirror", "metal", "d2d8d6", rough=0.06, wear=0.05)
D("mb_mirror_dull", "metal", "a9aea9", rough=0.16, wear=0.2)
D("mb_sandstone", "stone", "b09a74")
D("mb_sandstone_dk", "stone", "7d6a4e")
D("mb_glassrock", "stone", "8a8070")
D("mb_scorch_skin", "skin", "6f5a4c")
D("mb_hollow_skin", "skin", "77716b")
D("mb_husk_skin", "skin", "8a8178")
D("mb_burnt_skin", "ash", "2c2826")
D("mb_wolf_fur", "fur", "8a7e6c")
D("mb_wolf_fur_dk", "fur", "4a433b")
D("mb_ram_fur", "fur", "c9c2b2")
D("mb_fox_fur", "fur", "e2e0da")
D("mb_fox_fur_dk", "fur", "8f9aa3")
D("mb_hide", "leather", "5c5046")
D("mb_wrap", "fabric", "c2b498", weave=0.04)
D("mb_wrap_dk", "fabric", "8a7a62", weave=0.04)
D("mb_rustcloth", "fabric", "6e3423", weave=0.03)
D("mb_rustcloth_dk", "fabric", "43221a", weave=0.03)
D("mb_coat_navy", "fabric", "26303d", weave=0.02)
D("mb_coat_grey", "fabric", "4d5154", weave=0.02)
D("mb_frost_metal", "metal", "8e9aa3", rough=0.5, rust=0.25)
D("mb_old_brass", "metal", "8f7440", rough=0.45, tarnish=0.6)
D("mb_whitegold", "metal", "e8d9a8", rough=0.2, tarnish=0.05)
D("mb_engine_plate", "painted", "56594f", rust=0.5)
D("mb_engine_plate2", "painted", "6b5d45", rust=0.55)
D("mb_engine_dark", "metal", "2f3134", rough=0.5, rust=0.35)
D("mb_ink", "ink", "0c0a12")
D("mb_inkpaper", "paper", "cbbf9f", ink=0.7)
D("mb_chitin_ash", "chitin", "3b3633")
D("mb_star_rock", "stone", "4a4440")
D("mb_slag", "stone", "2d2724")
D("mb_whale_skin", "skin", "5d6670")
D("mb_whale_belly", "skin", "a7a49a")
D("mb_ray_skin", "skin", "4f5560")
D("mb_harpy_feather", "feather", "4e4c55")
D("mb_harpy_feather_lt", "feather", "9a9aa2")
D("mb_snowpack", "snow", "dfe6ea")
D("mb_bluestone", "stone", "6a737a")
D("mb_driftstone", "stone", "8a8478")
D("mb_char_cloth", "fabric", "2b2826", weave=0.03)
D("mb_wyrm_scale", "chitin", "3a332e")
D("mb_wyrm_belly", "bone", "6f6253")
D("mb_knight_steel", "metal", "4a4f55", rough=0.4)
D("mb_ink_gloss", "ink", "0a0810")
D("mb_heart_rock", "stone", "3a3330")
D("mb_star_crystal", "glass", "e9dfc0", rough=0.05)
D("mb_ray_belly", "skin", "b9b6ae")
D("mb_sentinel_stone", "stone", "9a958a")
D("mb_sentinel_metal", "metal", "b8a77a", rough=0.35, tarnish=0.4)
D("mb_harpy_skin", "skin", "8a8590")
D("mb_hair_storm", "fur", "3c3f48")
D("mb_whale_dark", "skin", "3f4650")
D("mb_barnacle", "stone", "8a8476")


def V(*a):
    return Vector(a[0]) if len(a) == 1 else Vector(a)


def nrm(v):
    v = Vector(v)
    return v.normalized() if v.length > 1e-9 else Vector((0, 0, 1))


def lerp(a, b, t):
    return Vector(a) * (1 - t) + Vector(b) * t


def _lerp_r(a, b, t):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a * (1 - t) + b * t
    a = (a, a) if isinstance(a, (int, float)) else a
    b = (b, b) if isinstance(b, (int, float)) else b
    return (a[0] * (1 - t) + b[0] * t, a[1] * (1 - t) + b[1] * t)


def _scale_r(r, s):
    if isinstance(r, (int, float)):
        return r * s
    return (r[0] * s, r[1] * s)


# ------------------------------------------------------------------------------------------------
# Transforms
# ------------------------------------------------------------------------------------------------
def _flip(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()


def xform(ob, M):
    ob.data.transform(M)
    if M.to_3x3().determinant() < 0:
        _flip(ob)
    ob.data.update()
    return ob


def orient(ob, d, loc=(0, 0, 0), roll=0.0):
    """Rotate an object built along local +Z so +Z points along d, then move it to loc."""
    q = Vector((0, 0, 1)).rotation_difference(nrm(d))
    M = Matrix.Translation(Vector(loc)) @ q.to_matrix().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, 'Z')
    return xform(ob, M)


def basis(ob, origin, X, Y, Z):
    """Map local coords -> world through the basis columns X, Y, Z (may include scale)."""
    X, Y, Z = Vector(X), Vector(Y), Vector(Z)
    M = Matrix(((X[0], Y[0], Z[0], origin[0]), (X[1], Y[1], Z[1], origin[1]),
                (X[2], Y[2], Z[2], origin[2]), (0, 0, 0, 1)))
    return xform(ob, M)


def frame(fwd, up_hint=(0, 0, 1)):
    """Right-handed frame with Y=fwd, Z close to up_hint."""
    Y = nrm(fwd)
    Z = Vector(up_hint)
    Z = Z - Y * Z.dot(Y)
    if Z.length < 1e-6:
        Z = Y.orthogonal()
    Z.normalize()
    X = Y.cross(Z).normalized()
    return X, Y, Z


def mirror_x(objs):
    out = []
    for o in (objs if isinstance(objs, (list, tuple)) else [objs]):
        out.append(K.mirror(o, "X"))
    return out


def tri_count(ob):
    return sum(len(p.vertices) - 2 for p in ob.data.polygons)


def limit(ob, tris):
    """Decimate a single object down to ~tris triangles (keeps the rest of the budget for detail)."""
    t = tri_count(ob)
    if t <= tris:
        return ob
    m = ob.modifiers.new("Dec", 'DECIMATE')
    m.ratio = max(0.05, tris / t)
    K.apply_modifiers(ob)
    return ob


# ------------------------------------------------------------------------------------------------
# Skeleton graph -> skin_body
# ------------------------------------------------------------------------------------------------
class Skel:
    def __init__(s, scale=1.0):
        s.n, s.e, s.r = [], [], []
        s.k = scale

    def add(s, p, r, parent=None):
        s.n.append(tuple(p))
        s.r.append(r)
        i = len(s.n) - 1
        if parent is not None:
            s.e.append((parent, i))
        return i

    def path(s, parent, pts, rads, sub=1):
        """Add a chain from node `parent` through pts (not including the parent point). sub>1 resamples
        the chain with a Catmull-Rom spline (smoother limbs/necks/tails)."""
        pts = [tuple(p) for p in pts]
        rads = list(rads)
        if sub > 1 and len(pts) >= 2:
            P = [s.n[parent]] + pts
            R = [s.r[parent]] + rads
            sp = K.smooth_path(P, sub)
            RR = []
            for i in range(len(P) - 1):
                for k in range(sub):
                    RR.append(_lerp_r(R[i], R[i + 1], k / sub))
            RR.append(R[-1])
            pts, rads = sp[1:], RR[1:]
        ids, prev = [], parent
        for p, r in zip(pts, rads):
            prev = s.add(p, r, prev)
            ids.append(prev)
        return ids

    def build(s, color, subdiv=2, lumpy=0.0, seed=0, name="body"):
        return skin_body(s.n, s.e, s.r, color=color, subdiv=subdiv, lumpy=lumpy, seed=seed, name=name)


# ------------------------------------------------------------------------------------------------
# Assembly with per-bone rigid parts
# ------------------------------------------------------------------------------------------------
class Asm:
    def __init__(s):
        s.parts = []
        s.bp = {}

    def __call__(s, ob, bone=None):
        if ob is None:
            return ob
        if isinstance(ob, (list, tuple)):
            for o in ob:
                s(o, bone)
            return ob
        s.parts.append(ob)
        if bone:
            s.bp.setdefault(bone, []).append(ob)
        return ob

    def rig(s, specs):
        """specs: [(name, head, tail, parent), ...]  -> make_bone list with the registered rigid parts."""
        return [make_bone(n, tuple(h), tuple(t), p, parts=s.bp.get(n, [])) for (n, h, t, p) in specs]


# ------------------------------------------------------------------------------------------------
# Surface sampling and details
# ------------------------------------------------------------------------------------------------
def surf_pts(ob, n, filt=None, seed=0, min_dist=0.0):
    """Random (co, normal) samples on an object's vertices (world == mesh coords for our builders)."""
    me = ob.data
    me.update()
    rnd = random.Random(seed)
    vs = [(v.co.copy(), v.normal.copy()) for v in me.vertices]
    if filt:
        vs = [vn for vn in vs if filt(vn[0], vn[1])]
    rnd.shuffle(vs)
    out = []
    for co, nm in vs:
        if min_dist and any((co - o[0]).length < min_dist for o in out):
            continue
        out.append((co, nm))
        if len(out) >= n:
            break
    return out


def surface_lines(ob, n, steps, color, radius, seed=0, filt=None, lift=0.2, segs=5, stride=2, wander=0.8):
    """Glow cracks / veins / seams: random walks over the mesh surface turned into thin tubes."""
    me = ob.data
    me.update()
    adj = [[] for _ in me.vertices]
    for e in me.edges:
        a, b = e.vertices
        adj[a].append(b)
        adj[b].append(a)
    rnd = random.Random(seed)
    cand = [v.index for v in me.vertices if (filt is None or filt(v.co, v.normal))]
    out = []
    if not cand:
        return out
    for k in range(n):
        path = [rnd.choice(cand)]
        d = None
        for _ in range(steps):
            best, bs = None, -9
            for j in adj[path[-1]]:
                if j in path:
                    continue
                dv = (me.vertices[j].co - me.vertices[path[-1]].co)
                if dv.length < 1e-9:
                    continue
                sc = rnd.random() * wander + (dv.normalized().dot(d) if d is not None else 0)
                if sc > bs:
                    bs, best = sc, j
            if best is None:
                break
            d = (me.vertices[best].co - me.vertices[path[-1]].co).normalized()
            path.append(best)
        path = path[::stride] if len(path) > 2 * stride else path
        if len(path) < 3:
            continue
        pts = [me.vertices[i].co + me.vertices[i].normal * radius * lift for i in path]
        L = len(pts)
        rads = [radius * (0.35 + 0.65 * math.sin(math.pi * (i + 0.5) / L)) for i in range(L)]
        rads[0] = rads[-1] = radius * 0.15
        out.append(tube(pts, rads, color=color, segs=segs, smooth=2, name="crack"))
    return out


def shard(base, d, length, r, color, segs=6, tip=0.35, roll=0.0, name="shard"):
    """Crystal / glass shard: faceted prism with a pointed tip, built along d from base."""
    prof = [(0.0, -0.05 * length), (r * 0.8, 0.0), (r, length * 0.15), (r * 0.92, length * (1 - tip)),
            (0.0, length)]
    ob = lathe(prof, color=color, segs=segs, name=name)
    return orient(ob, d, base, roll)


def spike(base, d, length, r, color, segs=8, curve=0.0, name="spike"):
    """Curved horn / claw / spike as a tapered tube."""
    d = nrm(d)
    side = d.orthogonal().normalized()
    pts, rads = [], []
    n = 5
    for i in range(n):
        t = i / (n - 1)
        p = Vector(base) + d * length * t + side * curve * length * t * t
        pts.append(p)
        rads.append(r * (1 - t) + r * 0.04 * t)
    return tube(pts, rads, color=color, segs=segs, smooth=2, name=name)


def claw(base, d, length, r, color="horn", down=(0, 0, -1), segs=7):
    """Hooked claw: goes along d and curls toward `down`."""
    d, dn = nrm(d), nrm(down)
    pts = [Vector(base) + d * length * t + dn * length * 0.45 * t * t for t in (0, 0.33, 0.66, 1.0)]
    return tube(pts, [r, r * 0.75, r * 0.45, 0.0], color=color, segs=segs, smooth=2, name="claw")


def tufts(ob, n, color, length=0.25, r=0.06, filt=None, seed=0, droop=0.4, segs=5, lift=0.3, flat=0.35,
          back=(0, 1, 0)):
    """Fur clumps: flattened, pointed cards lying almost flat on the body, combed toward `back` and
    drooping by `droop`. lift = how much they stand off the surface (0 = flat)."""
    out = []
    rnd = random.Random(seed * 7 + 1)
    for co, nm in surf_pts(ob, n, filt, seed):
        nm = nrm(nm)
        comb = nrm(Vector(back) + Vector((0, 0, -1)) * droop)
        t = comb - nm * comb.dot(nm)
        if t.length < 1e-3:
            t = nm.orthogonal()
        d = nrm(t.normalized() + nm * lift)
        L = length * rnd.uniform(0.7, 1.3)
        c = cone(r * rnd.uniform(0.8, 1.25), L, segs=segs, color=color, name="tuft")
        move(c, scale=(1, flat, 1))                 # flatten (local Y) -> lies on the skin
        side = nrm(d.cross(nm))
        # local X -> side, local Y -> surface normal, local Z -> comb direction
        basis(c, co + d * L * 0.42 - nm * r * 0.25, side, nrm(d.cross(side)), d)
        out.append(c)
    return out


def eye(loc, r, color="glow_amber", lid=None, lid_color="hollow_grey", d=(0, -1, 0)):
    """Glowing eye sphere (+ optional brow lid tube over it)."""
    out = [sphere(r, loc=loc, color=color, segs=12, rings=8, name="eye")]
    if lid:
        p = Vector(loc)
        X, Y, Z = frame(d)
        pts = [p - X * r * 1.3 + Z * r * 0.6, p + Z * r * 1.05 + Y * r * 0.3, p + X * r * 1.3 + Z * r * 0.6]
        out.append(tube(pts, [r * 0.35, r * 0.55, r * 0.35], color=lid_color, segs=8, smooth=3, name="lid"))
    return out


def teeth_row(pts, d, length, r, color="tooth", segs=6, jitter=0.15, seed=0):
    rnd = random.Random(seed)
    out = []
    for p in pts:
        L = length * rnd.uniform(1 - jitter, 1 + jitter)
        out.append(orient(cone(r, L, segs=segs, color=color, name="tooth"), d, Vector(p) + nrm(d) * L * 0.4))
    return out


def rivets(pts, r, color="steel_dark", d=(0, -1, 0), h=None):
    out = []
    for p in pts:
        out.append(orient(cyl(r, h or r * 1.2, segs=8, color=color, name="rivet"), d, p))
    return out


def ring_band(a, b, r, color, thick=0.03, seg=20, seg2=6, flat=1.0):
    """Torus wrapped around the segment a->b at its start (a). Used for wraps, bands, collars."""
    t = torus(r, thick, seg=seg, seg2=seg2, color=color, name="band")
    if flat != 1.0:
        move(t, scale=(1, flat, 1))
    return orient(t, nrm(V(b) - V(a)), a)


def wraps(a, b, r0, r1, n, color, thick=0.035, tilt=8):
    """Bandage / cloth wraps along a limb from a to b with radius r0 -> r1."""
    out = []
    a, b = V(a), V(b)
    d = nrm(b - a)
    for i in range(n):
        t = (i + 0.5) / n
        p = lerp(a, b, t)
        rr = r0 * (1 - t) + r1 * t
        to = torus(rr + thick * 0.4, thick, seg=18, seg2=5, color=color, name="wrap")
        move(to, rot=(tilt if i % 2 else -tilt, 0, 0))
        out.append(orient(to, d, p, roll=37 * i))
    return out


def gear(R, thick, teeth=12, loc=(0, 0, 0), d=(0, -1, 0), color="mb_old_brass", hole=0.3, name="gear"):
    """Toothed gear disc (in the plane normal to d)."""
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        rr = R if (i % 4) in (1, 2) else R * 0.84
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    g = slab(pts, thick, color=color, name=name)
    out = [orient(g, d, loc)]
    out.append(orient(cyl(R * hole, thick * 1.5, segs=12, color="steel_dark", name="hub"), d, loc))
    return out


def piston(a, b, r, color="steel_light", sleeve="mb_engine_dark"):
    a, b = V(a), V(b)
    L = (b - a).length
    d = nrm(b - a)
    m = lerp(a, b, 0.55)
    out = [orient(cyl(r * 1.45, L * 0.55, segs=14, color=sleeve, name="pist_s"), d, lerp(a, m, 0.5)),
           orient(cyl(r, L * 0.55, segs=12, color=color, name="pist_r"), d, lerp(m, b, 0.45)),
           orient(cyl(r * 1.7, r * 1.2, segs=12, color=sleeve, name="pist_e"), d, a),
           orient(cyl(r * 1.5, r * 1.2, segs=12, color=sleeve, name="pist_e"), d, b)]
    return out


def cable(pts, r, color="rubber", sag=0.0, segs=8):
    pts = [V(p) for p in pts]
    if sag and len(pts) == 2:
        m = lerp(pts[0], pts[1], 0.5) + Vector((0, 0, -sag))
        pts = [pts[0], m, pts[1]]
    return tube(pts, r, color=color, segs=segs, smooth=4 if len(pts) >= 3 else 0, name="cable")


def plate(size, loc, rot=(0, 0, 0), color="mb_engine_plate", bevel=0.05, curve=0.0, cuts=4, axis="X"):
    """Armour plate: box, optionally bent into a curve (bend around its long axis). Curved plates are
    subdivided first and bevelled automatically at export."""
    if not curve:
        return box(size, color=color, bevel=bevel, segments=2, name="plate", loc=loc, rot=rot)
    b = box(size, color=color, name="plate")
    bm = bmesh.new()
    bm.from_mesh(b.data)
    li = "XYZ".index(axis)
    edges = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co)[li]) > 1e-6]
    bmesh.ops.subdivide_edges(bm, edges=edges, cuts=cuts, use_grid_fill=True)
    bm.to_mesh(b.data)
    bm.free()
    bend(b, axis_len=axis, bend_axis="Y" if axis != "Y" else "Z", angle_deg=curve)
    c = sum((v.co for v in b.data.vertices), Vector()) / len(b.data.vertices)
    b.data.transform(Matrix.Translation(-c))
    return move(b, loc=loc, rot=rot)


# ------------------------------------------------------------------------------------------------
# Heads, hands, feet
# ------------------------------------------------------------------------------------------------
def head_mesh(center, size=1.0, color="mb_hollow_skin", gaunt=0.0, jaw=1.0, nose=1.0, sockets=1.0,
              brow=1.0, ears=True, segs=28, rings=20, name="head"):
    """A sculpted human-like head (faces -Y), height ~= size. gaunt>0 hollows the cheeks (husks)."""
    ob = sphere(0.5, segs=segs, rings=rings, color=color, name=name)
    ex = math.exp
    for v in ob.data.vertices:
        d = v.co.normalized()
        x, y, z = d
        px, py, pz = x * 0.40, y * 0.47, z * 0.52
        if y > -0.2 and z > -0.3:                    # cranium bulges back
            py += 0.05 * max(0.0, y + 0.2)
        if z < -0.05:                                # jaw / chin narrows and drops
            t = min(1.0, (-z - 0.05) / 0.9)
            px *= 1 - 0.38 * t * (0.6 + 0.4 * max(0.0, -y))
            if y < 0.2:
                pz -= 0.07 * t * jaw * (0.4 + 0.6 * max(0.0, -y))
            if y > 0.3:                              # under the jaw tucks in toward the neck
                py *= 1 - 0.3 * t
        if y < -0.3:                                 # flatter face plane
            py *= 0.93
        if y < 0:
            fy = -y
            for sx in (-1, 1):                       # eye sockets
                w = ex(-(((x - sx * 0.36) ** 2) / 0.018 + ((z - 0.1) ** 2) / 0.012))
                py += 0.06 * w * sockets * fy
            w = ex(-((z - 0.27) ** 2) / 0.006) * max(0.0, 1 - abs(x) / 0.75)      # brow ridge
            py -= 0.035 * w * brow * fy
            w = ex(-(x * x) / 0.01 - ((z + 0.05) ** 2) / 0.035)                   # nose
            py -= 0.09 * w * nose * fy
            w = ex(-(x * x) / 0.03 - ((z + 0.26) ** 2) / 0.006)                   # lips
            py -= 0.02 * w * fy
            if gaunt:
                for sx in (-1, 1):                   # hollow cheeks
                    w = ex(-(((x - sx * 0.5) ** 2) / 0.03 + ((z + 0.15) ** 2) / 0.02))
                    px -= sx * 0.04 * w * gaunt
            for sx in (-1, 1):                       # cheekbones
                w = ex(-(((x - sx * 0.55) ** 2) / 0.02 + ((z + 0.0) ** 2) / 0.01))
                px += sx * 0.015 * w
        v.co = Vector((px, py, pz)) * size + Vector(center)
    ob.data.update()
    out = [ob]
    if ears:
        for sx in (-1, 1):
            e = sphere(0.5, segs=10, rings=8, color=color, scale=(0.05, 0.13, 0.2), name="ear")
            move(e, rot=(0, 0, sx * -15), loc=(center[0] + sx * 0.39 * size, center[1] + 0.03 * size,
                                               center[2] + 0.0 * size))
            out.append(e)
    return out


def hand(wrist, fwd, back, size=1.0, color="mb_hollow_skin", side=1, curl=35, spread=6, claws=None,
         claw_len=0.12, finger_len=1.0, fingers=4, thumb=True, fat=1.0):
    """Hand with palm, jointed fingers and thumb. fwd = wrist->fingers, back = back-of-hand direction.
    side=+1 left hand, -1 right hand (thumb placement). Returns list of objects."""
    X, Y, Z = frame(fwd, back)
    out = []
    s = size
    w = V(wrist)
    palm = sphere(1.0, segs=12, rings=8, color=color, scale=(0.115 * fat, 0.14, 0.05 * fat), name="palm")
    basis(palm, w + Y * 0.12 * s, X * s, Y * s, Z * s)
    out.append(palm)
    cr = math.radians(curl)
    for i in range(fingers):
        u = (i - (fingers - 1) / 2) / max(1, fingers - 1)          # -0.5..0.5
        x0 = u * 0.17 * fat
        L = [0.09, 0.065, 0.05]
        Lm = finger_len * (1.0 - 0.25 * abs(u + 0.15) * 1.6)
        p = Vector((x0, 0.23, 0.0))
        ang = math.radians(spread) * u * 2
        dirv = Vector((math.sin(ang), math.cos(ang), 0))
        pts = [p.copy()]
        a = 0.0
        for seg in L:
            a += cr
            dd = Vector((dirv.x, dirv.y * math.cos(a), -math.sin(a)))
            p = p + dd.normalized() * seg * Lm
            pts.append(p.copy())
        rr = [0.032 * fat, 0.028 * fat, 0.024 * fat, 0.018 * fat]
        f = tube(pts, rr, color=color, segs=6, smooth=2, name="finger")
        basis(f, w, X * s, Y * s, Z * s)
        out.append(f)
        if claws:
            tip = pts[-1]
            dd = (pts[-1] - pts[-2]).normalized()
            c = claw(tip - dd * 0.01, dd, claw_len, 0.022, color=claws, down=(0, 0, -1), segs=6)
            basis(c, w, X * s, Y * s, Z * s)
            out.append(c)
    if thumb:
        sx = 0.11 * side * fat
        pts = [Vector((sx * 0.6, 0.06, -0.02)), Vector((sx * 1.1, 0.14, -0.05)),
               Vector((sx * 1.25, 0.22, -0.09)), Vector((sx * 1.2, 0.28, -0.12))]
        t = tube(pts, [0.04 * fat, 0.034 * fat, 0.028 * fat, 0.02 * fat], color=color, segs=6, smooth=2,
                 name="thumb")
        basis(t, w, X * s, Y * s, Z * s)
        out.append(t)
        if claws:
            c = claw(pts[-1], pts[-1] - pts[-2], claw_len * 0.8, 0.02, color=claws, down=(0, 0, -1), segs=6)
            basis(c, w, X * s, Y * s, Z * s)
            out.append(c)
    return out


def boot(ankle, size=1.0, color="leather_dark", sole="rubber", top=0.55, cuff=None, toe_cap=None):
    """Boot around an ankle point (faces -Y). Returns objects."""
    a = V(ankle)
    s = size
    sk = Skel()
    r0 = sk.add((a.x, a.y + 0.02 * s, top * s), (0.17 * s, 0.18 * s))
    r1 = sk.path(r0, [(a.x, a.y + 0.02 * s, 0.28 * s)], [(0.16 * s, 0.17 * s)])[0]
    sk.path(r1, [(a.x, a.y - 0.18 * s, 0.17 * s), (a.x, a.y - 0.42 * s, 0.12 * s)],
            [(0.16 * s, 0.13 * s), (0.13 * s, 0.09 * s)])
    sk.path(r1, [(a.x, a.y + 0.14 * s, 0.13 * s)], [(0.14 * s, 0.12 * s)])
    b = sk.build(color, subdiv=2, name="boot")
    out = [b]
    out.append(box((0.32 * s, 0.72 * s, 0.07 * s), loc=(a.x, a.y - 0.14 * s, 0.035 * s), color=sole,
                   bevel=0.025 * s, name="sole"))
    if cuff:
        out.append(torus(0.18 * s, 0.035 * s, loc=(a.x, a.y + 0.02 * s, top * s - 0.03 * s), color=cuff,
                         seg=16, seg2=6, name="cuff"))
    if toe_cap:
        out.append(sphere(1.0, loc=(a.x, a.y - 0.36 * s, 0.13 * s), scale=(0.14 * s, 0.13 * s, 0.09 * s),
                          color=toe_cap, segs=12, rings=8, name="toecap"))
    return out


def bare_foot(ankle, size=1.0, color="mb_hollow_skin", toes=5, claws=None):
    a = V(ankle)
    s = size
    sk = Skel()
    r0 = sk.add((a.x, a.y, a.z), (0.12 * s, 0.13 * s))
    sk.path(r0, [(a.x, a.y - 0.18 * s, 0.1 * s), (a.x, a.y - 0.36 * s, 0.07 * s)],
            [(0.13 * s, 0.08 * s), (0.14 * s, 0.06 * s)])
    sk.path(r0, [(a.x, a.y + 0.1 * s, 0.08 * s)], [(0.1 * s, 0.08 * s)])
    out = [sk.build(color, subdiv=2, name="foot")]
    for i in range(toes):
        u = (i - (toes - 1) / 2) / max(1, toes - 1)
        p0 = V((a.x + u * 0.2 * s, a.y - 0.36 * s, 0.06 * s))
        p1 = p0 + V((u * 0.02, -0.1, -0.02)) * s
        out.append(tube([p0, p1], [0.035 * s * (1.2 - abs(u)), 0.03 * s], color=color, segs=6, name="toe"))
        if claws:
            out.append(claw(p1, (0, -1, 0), 0.07 * s, 0.025 * s, color=claws, down=(0, 0, -1)))
    return out


# ------------------------------------------------------------------------------------------------
# Humanoid body (R15)
# ------------------------------------------------------------------------------------------------
def human_joints(H=5.6, sw=1.0, arm_out=32, elbow_bend=12, stoop=0.0, hip_w=1.0, leg_len=1.0, arm_len=1.0,
                 knee_bend=4, digi=False):
    """Joint positions for a humanoid facing -Y, feet on z=0, height ~H. Left = +X.
    stoop>0 hunches the upper body forward (degrees-ish 0..1)."""
    u = H / 5.6
    J = {}
    leg_scale = leg_len
    hipz = 2.85 * u * leg_scale
    off = hipz - 2.85 * u                                     # upper body shifts with leg length
    def U(x, y, z):
        return Vector((x * u, y * u, z * u + off))
    J['pelvis'] = U(0, 0.02, 2.98)
    J['waist'] = U(0, 0.04, 3.38)
    J['chest'] = U(0, 0.0, 3.86)
    J['upchest'] = U(0, 0.03, 4.24)
    J['neck'] = U(0, 0.06, 4.55)
    J['neck2'] = U(0, 0.02, 4.75)
    J['head'] = U(0, -0.02, 5.08)
    J['headtop'] = U(0, -0.02, 5.6)
    # stoop: rotate everything above the waist about the waist around X
    if stoop:
        piv = J['waist']
        R = Matrix.Rotation(math.radians(-28 * stoop), 3, 'X')
        for k in ('chest', 'upchest', 'neck', 'neck2', 'head', 'headtop'):
            J[k] = piv + R @ (J[k] - piv)
            J[k].y -= 0.0
    for side, sx in (('L', 1), ('R', -1)):
        sh = J['upchest'] + Vector((sx * 0.8 * u * sw, 0.03 * u, 0.1 * u))
        J['clav' + side] = J['upchest'] + Vector((sx * 0.42 * u * sw, 0.0, 0.08 * u))
        J['sh' + side] = sh
        a = math.radians(arm_out)
        d1 = Vector((sx * math.sin(a), 0.06, -math.cos(a))).normalized()
        el = sh + d1 * 1.08 * u * arm_len
        b = math.radians(elbow_bend)
        d2 = Vector((sx * math.sin(a * 0.8), -math.sin(b) - 0.02, -math.cos(a * 0.8))).normalized()
        wr = el + d2 * 0.98 * u * arm_len
        J['el' + side], J['wr' + side] = el, wr
        J['tip' + side] = wr + d2 * 0.6 * u
        J['armdir' + side] = d2
        hp = Vector((sx * 0.42 * u * hip_w, 0.0, hipz))
        kb = math.radians(knee_bend)
        kn = Vector((sx * 0.4 * u * hip_w, -0.08 * u - math.sin(kb) * 0.4 * u, hipz * 0.57))
        an = Vector((sx * 0.4 * u * hip_w, 0.08 * u, 0.33 * u))
        J['hip' + side], J['kn' + side], J['an' + side] = hp, kn, an
        J['toe' + side] = Vector((an.x, an.y - 0.55 * u, 0.06 * u))
        if digi:                                   # digitigrade: knee forward, hock high and back, walk on toes
            J['kn' + side] = Vector((sx * 0.44 * u * hip_w, -0.45 * u, hipz * 0.6))
            J['hock' + side] = Vector((sx * 0.42 * u * hip_w, 0.45 * u, hipz * 0.24))
            J['an' + side] = Vector((sx * 0.42 * u * hip_w, -0.05 * u, 0.14 * u))
            J['toe' + side] = Vector((sx * 0.42 * u * hip_w, -0.5 * u, 0.05 * u))
    J['digi'] = digi
    J['u'] = u
    return J


def human_body(J, color="mb_hollow_skin", build=1.0, belly=1.0, chest=1.0, arm_th=1.0, leg_th=1.0,
               neck=1.0, lumpy=0.015, seed=0, legs=True, arms=True, sub=2, wrists=True):
    """Muscled humanoid skin_body (torso, neck, arms to wrist, legs to ankle). Head/hands/feet separate."""
    u = J['u']
    b = build * u
    sk = Skel()
    pel = sk.add(J['pelvis'], (0.6 * b, 0.42 * b))
    wst = sk.path(pel, [J['waist']], [(0.5 * b * belly, 0.37 * b * belly)])[0]
    ch = sk.path(wst, [J['chest']], [(0.64 * b * chest, 0.43 * b * chest)])[0]
    up = sk.path(ch, [J['upchest']], [(0.72 * b * chest, 0.42 * b * chest)])[0]
    nk = sk.path(up, [J['neck'], J['neck2']], [(0.27 * u * neck, 0.27 * u * neck), (0.22 * u * neck, 0.23 * u * neck)])
    if arms:
        for s in ('L', 'R'):
            cl = sk.path(up, [J['clav' + s]], [(0.3 * b, 0.27 * b)])[0]
            sh, el, wr = J['sh' + s], J['el' + s], J['wr' + s]
            delt = sh + (el - sh) * 0.12
            bic = sh + (el - sh) * 0.5
            fa = el + (wr - el) * 0.3
            a = arm_th * b
            sk.path(cl, [sh, delt, bic, el, fa, wr],
                    [(0.29 * a, 0.29 * a), (0.27 * a, 0.27 * a), (0.21 * a, 0.22 * a), (0.15 * a, 0.15 * a),
                     (0.17 * a, 0.16 * a), (0.105 * a, 0.09 * a) if wrists else (0.14 * a, 0.12 * a)], sub=1)
    if legs:
        for s in ('L', 'R'):
            hp, kn, an = J['hip' + s], J['kn' + s], J['an' + s]
            l = leg_th * b
            th = hp + (kn - hp) * 0.35
            ak = hp + (kn - hp) * 0.85
            calf = kn + (an - kn) * 0.3 + Vector((0, 0.06 * u, 0))
            shin = kn + (an - kn) * 0.7
            if J.get('digi'):
                hk = J['hock' + s]
                sk.path(pel, [hp, th, kn, lerp(kn, hk, 0.35), hk, lerp(hk, an, 0.5), an],
                        [(0.33 * l, 0.38 * l), (0.3 * l, 0.34 * l), (0.17 * l, 0.18 * l), (0.17 * l, 0.2 * l),
                         (0.11 * l, 0.12 * l), (0.1 * l, 0.1 * l), (0.11 * l, 0.09 * l)])
                continue
            sk.path(pel, [hp, th, ak, kn, calf, shin, an],
                    [(0.33 * l, 0.36 * l), (0.3 * l, 0.31 * l), (0.21 * l, 0.22 * l), (0.18 * l, 0.19 * l),
                     (0.19 * l, 0.22 * l), (0.14 * l, 0.15 * l), (0.11 * l, 0.12 * l)])
    return sk.build(color, subdiv=sub, lumpy=lumpy * u, seed=seed, name="body")


def r15_specs(J, extra=()):
    S = [("LowerTorso", J['pelvis'], J['waist'], None),
         ("UpperTorso", J['waist'], J['neck'], "LowerTorso"),
         ("Head", J['neck'], J['headtop'], "UpperTorso")]
    for s, nm in (('L', 'Left'), ('R', 'Right')):
        S += [(nm + "UpperArm", J['sh' + s], J['el' + s], "UpperTorso"),
              (nm + "LowerArm", J['el' + s], J['wr' + s], nm + "UpperArm"),
              (nm + "Hand", J['wr' + s], J['tip' + s], nm + "LowerArm"),
              (nm + "UpperLeg", J['hip' + s], J['kn' + s], "LowerTorso"),
              (nm + "LowerLeg", J['kn' + s], J.get('hock' + s, J['an' + s]), nm + "UpperLeg"),
              (nm + "Foot", J.get('hock' + s, J['an' + s]), J['toe' + s], nm + "LowerLeg")]
    return S + list(extra)


def human_hands(A, J, color, size=1.0, curl=35, claws=None, claw_len=0.12, fat=1.0, finger_len=1.0, fingers=4):
    u = J['u']
    for s, nm, sx in (('L', 'Left', 1), ('R', 'Right', -1)):
        d = J['armdir' + s]
        back = Vector((sx, 0.0, 0.25))
        A(hand(J['wr' + s], d, back, size * u, color, side=sx, curl=curl, claws=claws, claw_len=claw_len,
               fat=fat, finger_len=finger_len, fingers=fingers), nm + "Hand")


def robe(z_top, z_bot, r_top, r_bot, color, center=(0, 0, 0), folds=9, fold_amp=0.06, segs=40, rings=10,
         depth=0.8, hem_jag=0.0, seed=0, open_front=0.0):
    """Long robe / skirt / coat tail: a flared lathe with vertical folds and an uneven hem."""
    rnd = random.Random(seed)
    prof = []
    for i in range(rings + 1):
        t = i / rings
        z = z_top + (z_bot - z_top) * t
        r = r_top + (r_bot - r_top) * (t ** 0.85)
        prof.append((r, z))
    prof = list(reversed(prof))                          # lathe wants bottom->top
    ob = lathe(prof, color=color, segs=segs, name="robe")
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    H = max(1e-6, z_top - z_bot)
    me = ob.data
    for v in me.vertices:
        x, y, z = v.co
        r = math.hypot(x, y)
        if r < 1e-6:
            continue
        th = math.atan2(y, x)
        t = (z_top - z) / H
        f = fold_amp * t * (math.sin(th * folds + ph[0]) + 0.4 * math.sin(th * folds * 2.3 + ph[1]))
        nr = r + f * r / max(r_bot, 1e-3) * r_bot
        if z < z_bot + 1e-4 and hem_jag:
            v.co.z += hem_jag * (0.5 + 0.5 * math.sin(th * 7 + ph[2])) * rnd.uniform(0.3, 1.0)
        if open_front and t > 0.05:
            # pull the front open (a split in the coat at -Y)
            a = abs(((th + math.pi / 2 + math.pi) % (2 * math.pi)) - math.pi)
            if a < open_front:
                nr *= 0.97
        v.co.x, v.co.y = x / r * nr, y / r * nr * depth
    me.update()
    ob["ak_hard"] = False
    return move(ob, loc=center)


def hood(center, size, color, depth=1.0, peak=0.25, seed=0):
    """Deep cowl: an open-front shell around a head center. Faces -Y."""
    c = V(center)
    ob = sphere(0.5, segs=24, rings=16, color=color, name="hood")
    me = ob.data
    for v in me.vertices:
        d = v.co.normalized()
        x, y, z = d
        sc = 1.0
        if z > 0.6:
            y += peak * (z - 0.6) * 1.5               # pointed back-peak
        v.co = Vector((x * 0.45, (y * 0.5 + 0.07) * depth, z * 0.53 + 0.02)) * size
    # cut the face opening: delete verts in front
    bm = bmesh.new()
    bm.from_mesh(me)
    kill = [v for v in bm.verts if v.co.y < -0.2 * size and abs(v.co.x) < 0.3 * size and -0.45 * size < v.co.z < 0.3 * size]
    bmesh.ops.delete(bm, geom=kill, context='VERTS')
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.05 * size)
    bm.to_mesh(me)
    bm.free()
    me.update()
    ob["ak_hard"] = False
    return move(ob, loc=c)


def cape(top_center, width, length, color, depth=0.0, sway=0.15, nx=12, ny=14, seed=0, jag=0.1, rot=(0, 0, 0)):
    rnd = random.Random(seed)
    ph = rnd.uniform(0, 6.28)

    def shape(u, v):
        dy = math.sin(u * math.pi * 5 + ph) * 0.06 * v + v * v * sway + depth * math.sin(u * math.pi)
        dz = 0.0
        if v > 0.97:
            dz = jag * (0.5 + 0.5 * math.sin(u * 23 + ph)) * rnd.uniform(0.2, 1.0)
        dx = (u - 0.5) * width * 0.25 * v
        return (dx, dy, dz)
    s = sheet(width, length, nx=nx, ny=ny, shape=shape, color=color, thickness=0.05, name="cape")
    return move(s, rot=rot, loc=top_center)


def band(z, rx, ry, h, color, center=(0, 0, 0), thick=0.05, segs=32):
    """Flat band around a body (belt, collar, girdle): a short open tube with thickness."""
    c = V(center)
    prof = [(1.0, -h / 2), (1.0 + thick / max(rx, 1e-3), -h / 2 + 0.01), (1.0 + thick / max(rx, 1e-3), h / 2 - 0.01),
            (1.0, h / 2)]
    ob = lathe(prof, color=color, segs=segs, name="band")
    for v in ob.data.vertices:
        v.co.x *= rx
        v.co.y *= ry
    ob.data.update()
    return move(ob, loc=(c.x, c.y, z))


def belt(z, rx, ry, color="leather_dark", thick=0.06, h=0.18, center=(0, 0, 0), buckle="steel"):
    c = V(center)
    out = [band(z, rx, ry, h, color, center=c, thick=thick)]
    if buckle:
        out.append(box((0.22, 0.06, h * 1.05), loc=(c.x, c.y - ry - thick - 0.01, z), color=buckle, bevel=0.02))
    return out


def strap(pts, w, color="leather_dark", thick=0.035):
    return tube([V(p) for p in pts], w, color=color, segs=6, flat=thick / w, smooth=3, name="strap")


def glow_core(loc, r, color="glow_whitegold", shell=None, shell_color="mb_glassrock", segs=16):
    out = [sphere(r, loc=loc, color=color, segs=segs, rings=max(8, segs // 2), name="core")]
    return out


# ------------------------------------------------------------------------------------------------
# Quadrupeds
# ------------------------------------------------------------------------------------------------
def _mx(p):
    return (-p[0], p[1], p[2])


def quad_body(P, color, sub=2, lumpy=0.02, seed=0, head_color=None):
    """Quadruped skin_body from a dict of (point, radius) chains. Left legs are given; right are mirrored.
    P['spine'] rump->forechest (spine[0] is the root), P['neck'] (attached to spine[P['neck_at']]),
    P['head'] (continues the neck), P['tail'] (attached to spine[0]), P['fl'] front-left leg from the
    scapula down to the paw (attached to spine[P['fl_at']]), P['hl'] hind-left leg (attached to
    spine[P['hl_at']]). Radii: float or (rx, ry)."""
    sk = Skel()
    sp = P['spine']
    ids = [sk.add(sp[0][0], sp[0][1])]
    ids += sk.path(ids[0], [p for p, r in sp[1:]], [r for p, r in sp[1:]], sub=P.get('spine_sub', 1))
    # map original spine indices onto resampled ids
    ss = P.get('spine_sub', 1)
    spine_id = lambda k: ids[k * ss] if ss > 1 else ids[k]
    nk = P['neck'] + P.get('head', [])
    if nk:
        sk.path(spine_id(P['neck_at']), [p for p, r in nk], [r for p, r in nk], sub=P.get('neck_sub', 2))
    tail_ob = None
    if P.get('tail') and P.get('tail_skin'):
        sk.path(ids[0], [p for p, r in P['tail']], [r for p, r in P['tail']], sub=P.get('tail_sub', 2))
    elif P.get('tail'):
        tp = [V(sp[0][0])] + [V(p) for p, r in P['tail']]
        r0 = sp[0][1] if isinstance(sp[0][1], (int, float)) else min(sp[0][1])
        tr = [min(r0 * 0.7, P['tail'][0][1] * 1.4)] + [r if isinstance(r, (int, float)) else min(r) for p, r in P['tail']]
        tail_ob = tube(tp, tr, color=color, segs=12, smooth=3, name="tail")
    for key, at in (('fl', 'fl_at'), ('hl', 'hl_at')):
        if not P.get(key):
            continue
        L = P[key]
        for mirror_side in (False, True):
            pts = [(_mx(p) if mirror_side else p) for p, r in L]
            sk.path(spine_id(P[at]), pts, [r for p, r in L], sub=P.get('leg_sub', 2))
    for extra in P.get('extra', []):          # [(attach spine index, [(p, r)...], mirror?)]
        at, chain, mir = extra
        sk.path(spine_id(at), [p for p, r in chain], [r for p, r in chain], sub=2)
        if mir:
            sk.path(spine_id(at), [_mx(p) for p, r in chain], [r for p, r in chain], sub=2)
    body = sk.build(color, subdiv=sub, lumpy=lumpy, seed=seed, name="body")
    if tail_ob is not None:
        if lumpy:
            add_noise(tail_ob, lumpy * 0.5, seed=seed)
        P['_tail_ob'] = tail_ob
    return body


def quad_tail(P):
    """The separate tail tube made by quad_body (add it to your parts)."""
    return P.get('_tail_ob')


def quad_specs(P, jaw=None, tail_bones=3, extra=()):
    sp = [V(p) for p, r in P['spine']]
    nk = [V(p) for p, r in P['neck']]
    hd = [V(p) for p, r in P.get('head', [])]
    S = [("Spine", sp[P['hl_at']], sp[P['fl_at']], None),
         ("Chest", sp[P['fl_at']], nk[0], "Spine"),
         ("Neck", nk[0], nk[-1], "Chest"),
         ("Head", nk[-1], hd[-1] if hd else nk[-1] + Vector((0, -1, 0)), "Neck")]
    if jaw:
        S.append(("Jaw", jaw[0], jaw[1], "Head"))
    tl = [V(p) for p, r in P.get('tail', [])]
    if tl:
        pts = [sp[0]] + tl
        n = min(tail_bones, len(pts) - 1)
        idx = [round(i * (len(pts) - 1) / n) for i in range(n + 1)]
        par = "Spine"
        for i in range(n):
            S.append((f"Tail{i + 1}", pts[idx[i]], pts[idx[i + 1]], par))
            par = f"Tail{i + 1}"
    for key, tag, par in (('fl', 'F', "Chest"), ('hl', 'B', "Spine")):
        L = [V(p) for p, r in P.get(key, [])]
        if not L:
            continue
        for side in ('L', 'R'):
            pts = L if side == 'L' else [V(_mx(p)) for p in L]
            nm = f"Leg{tag}{side}"
            S += [(nm + "_Upper", pts[1], pts[2], par),
                  (nm + "_Lower", pts[2], pts[-2], nm + "_Upper"),
                  (nm + "_Foot", pts[-2], pts[-1], nm + "_Lower")]
    return S + list(extra)


def paw(A, center, size, color, claw_color="horn", fwd=(0, -1, 0), toes=4, bone=None, claw_len=0.18,
        toe_color=None):
    """Toes + claws around a paw center (on the ground)."""
    c = V(center)
    X, Y, Z = frame(fwd)
    out = []
    for i in range(toes):
        u = (i - (toes - 1) / 2) / max(1, toes - 1)
        p = c + X * u * size * 0.9 + Y * size * (0.55 - 0.25 * abs(u) * 1.6) + Z * size * 0.05
        t = sphere(1.0, segs=10, rings=6, color=toe_color or color, scale=(size * 0.26, size * 0.36, size * 0.24),
                   name="toe")
        move(t, loc=p)
        out.append(t)
        out.append(claw(p + Y * size * 0.25 + Z * size * 0.02, Y + Z * -0.3, claw_len * size, size * 0.08,
                        color=claw_color, segs=6))
    A(out, bone)
    return out


def feather_wing(root, span, color, color2=None, up=40, back=35, n=9, fold=0.0, flen=None, fw=None,
                 side=1, feather_fn=None, layers=((1.0, 0.0), (0.6, 0.06)), droop=(0.55, -1.0), spread=0.35,
                 arm_r=0.035):
    """Bird / harpy style wing: arm (tube) + layered blade feathers lying in the wing plane.
    root = shoulder point. side=+1 left (+X), -1 right. Returns (parts, [shoulder, elbow, wrist, tip])."""
    r = V(root)
    a_up, a_back = math.radians(up), math.radians(back)
    d = Vector((side * math.cos(a_up) * math.cos(a_back), math.sin(a_back), math.sin(a_up))).normalized()
    el = r + d * span * 0.32
    d2 = Vector((d.x, d.y + 0.25 * fold, d.z - 0.25)).normalized()
    wr = el + d2 * span * 0.3
    d3 = Vector((d2.x, d2.y + 0.3 * fold, d2.z - 0.35)).normalized()
    tip = wr + d3 * span * 0.38
    parts = [tube([r, el, wr, tip], [span * arm_r, span * arm_r * 0.8, span * arm_r * 0.55, span * 0.008],
                  color=color, segs=8, smooth=3, name="wingarm")]
    flen = flen or span * 0.45
    fw = fw or span * 0.06
    pts = [V(p) for p in K.smooth_path([r, el, wr, tip], 6)]
    m = len(pts)
    for i in range(n):
        t = 0.1 + 0.9 * i / (n - 1)
        k = min(m - 2, int(t * (m - 1)))
        p = pts[k]
        tan = nrm(pts[k + 1] - pts[k])
        L = flen * (0.55 + 0.6 * t)
        fd = nrm(Vector((side * spread * t, droop[0] + 0.2 * (1 - t), droop[1] + 0.6 * t)))
        nz = tan.cross(fd)
        if nz.length < 1e-4:
            nz = Vector((0, 1, 0))
        Z = nrm(nz)
        fd = nrm(fd - Z * fd.dot(Z))
        if feather_fn:
            parts += feather_fn(p, fd, L, fw * (1.1 - 0.3 * t), i, Z)
            continue
        Y = Z.cross(fd).normalized()
        for li, (sc, off) in enumerate(layers):
            col = (color2 or color) if li == 0 else color
            ol = [(0, -fw * 0.45), (L * sc * 0.65, -fw * 0.5), (L * sc, 0.0), (L * sc * 0.65, fw * 0.5), (0, fw * 0.4)]
            f = blade(ol, thickness=fw * 0.1, spine=0.0, flat=0.5, color=col, name="feather")
            basis(f, p + Z * off * fw * (1 if li else 0) + Z * fw * 0.05 * (i % 2), fd, Y, Z)
            parts.append(f)
    return parts, [r, el, wr, tip]


def chunk(r, loc=(0, 0, 0), color="stone", seed=0, cuts=7, scale=(1, 1, 1), jitter=0.12, depth=(0.55, 0.85),
          subdiv=2):
    """Fractured, faceted rock: noisy icosphere sliced by random planes (sharp planar breaks)."""
    rnd = random.Random(seed)
    ob = rock(1.0, seed=seed, color=color, subdiv=subdiv, jitter=jitter)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    for i in range(cuts):
        n = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized()
        dpt = rnd.uniform(*depth)
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        res = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=n * dpt, plane_no=n, clear_outer=True)
        edges = [e for e in res['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
        if edges:
            try:
                bmesh.ops.holes_fill(bm, edges=edges, sides=0)
            except Exception:
                pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()
    ob["ak_hard"] = True
    move(ob, scale=(r * scale[0], r * scale[1], r * scale[2]), loc=loc)
    return ob


def head_wrap(center, size, color, color2=None, layers=5, tail=True, seed=0):
    """Turban / shemagh: stacked tilted cloth rolls around the skull + a hanging tail at the back."""
    c = V(center)
    rnd = random.Random(seed)
    out = []
    for i in range(layers):
        t = i / max(1, layers - 1)
        R = size * (0.47 - 0.1 * t * t)
        tt = torus(R, size * 0.075, seg=26, seg2=7, color=(color2 if (color2 and i % 2) else color), name="wrapr")
        move(tt, scale=(0.95, 1.05, 1.0), rot=(rnd.uniform(-14, 14) + 10, rnd.uniform(-8, 8), rnd.uniform(0, 90)),
             loc=c + Vector((0, 0.03 * size, size * (0.12 + 0.11 * i))))
        out.append(tt)
    out.append(sphere(1.0, loc=c + Vector((0, 0.04 * size, 0.33 * size)), scale=(0.42 * size, 0.46 * size, 0.3 * size),
                      color=color, segs=16, rings=10, name="wrapcap"))
    if tail:
        out.append(tube([c + Vector((0.18 * size, 0.42 * size, 0.2 * size)), c + Vector((0.25 * size, 0.6 * size, -0.2 * size)),
                         c + Vector((0.3 * size, 0.66 * size, -0.75 * size))],
                        [0.09 * size, 0.08 * size, 0.06 * size], color=color, segs=8, flat=0.35, smooth=3, name="wraptail"))
    return out


def wool(ob, n, color, r=0.12, filt=None, seed=0, flat=0.55, min_dist=0.0):
    """Curly fleece / lumpy growths: small flattened blobs half-sunk into the surface."""
    rnd = random.Random(seed + 13)
    out = []
    for co, nm in surf_pts(ob, n, filt, seed, min_dist=min_dist):
        rr = r * rnd.uniform(0.7, 1.3)
        s_ = sphere(rr, segs=8, rings=5, color=color, name="wool")
        move(s_, scale=(1, 1, flat), rot=(0, 0, rnd.uniform(0, 90)))
        out.append(orient(s_, nm, co + nrm(nm) * rr * 0.1))
    return out
