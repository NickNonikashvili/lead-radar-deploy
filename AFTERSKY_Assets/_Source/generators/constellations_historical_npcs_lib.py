"""Shared helpers for the constellations / historical missions / NPC generators (builder group 'chn').
Imported by constellations_historical_npcs_*.py.  Does not modify the shared kit."""
import sys, os, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import bpy, bmesh
from mathutils import Vector, Matrix
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet, wedge,
                               skin_body, make_bone, smooth, add_noise, subdivide, bend, taper, move, dup, mirror,
                               safe_name)

# ------------------------------------------------------------------------------------------------
# Materials (group prefix chn_)
# ------------------------------------------------------------------------------------------------
D = K.define_material
# constellation glow: _a = star points (-> <Name>_Glow1), _b = lines (-> <Name>_Glow2). Same hue per grade.
D("chn_a_hist", "glow", "ffb347"); D("chn_b_hist", "glow", "ffb347")
D("chn_a_fable", "glow", "9cc7ff"); D("chn_b_fable", "glow", "9cc7ff")
D("chn_a_god", "glow", "fff1c1"); D("chn_b_god", "glow", "fff1c1")
D("chn_a_void", "glow", "ffffff"); D("chn_b_void", "glow", "ffffff")
# skin tones / lips
D("chn_skin_fair", "skin", "d2b49c"); D("chn_skin_olive", "skin", "a98668"); D("chn_skin_brown", "skin", "7d5a43")
D("chn_skin_deep", "skin", "553a2c"); D("chn_skin_weather", "skin", "b08a70")
D("chn_lip", "skin", "8f5f55"); D("chn_lip_dark", "skin", "4e3029")
D("chn_eye_white", "bone", "e9e4da"); D("chn_iris", "gem", "2a2622", rough=0.2)
D("chn_iris_grey", "gem", "6a7278", rough=0.2)
# hair
D("chn_hair_black", "fur", "1d1a18"); D("chn_hair_brown", "fur", "4a3426"); D("chn_hair_grey", "fur", "8d8a85")
D("chn_hair_red", "fur", "6e3420"); D("chn_hair_white", "fur", "cfcac0"); D("chn_hair_dark", "fur", "2c2420")
# clothing extras (faded, desaturated)
D("chn_denim", "fabric", "3f4a58", weave=0.08); D("chn_coverall", "fabric", "5a5644", weave=0.06)
D("chn_lamp_coat", "fabric", "3b3a36", weave=0.05); D("chn_lamp_coat2", "fabric", "4a3b30", weave=0.05)
D("chn_wool_grey", "fabric", "6b6760", weave=0.1, coarse=1.0); D("chn_wool_cream", "fabric", "b8ae98", weave=0.1)
D("chn_robe_rust", "fabric", "6e3a26", weave=0.06); D("chn_cardigan", "fabric", "8a8478", weave=0.12, coarse=1.0)
D("chn_linen", "fabric", "a99f88", weave=0.07); D("chn_apron", "leather", "5b3b26")
D("chn_cap_red", "painted", "6b2a24", rust=0.2); D("chn_bottlecap", "painted", "8a3a2a", rust=0.5)
D("chn_bottlecap2", "painted", "b8a040", rust=0.5); D("chn_bottlecap3", "painted", "3a5a7a", rust=0.5)
# Forgotten (paper-thin people, ink-smudged faces) and mission materials
D("chn_paper_ash", "paper", "b9b2a2", ink=0.25); D("chn_paper_grey", "paper", "8f8a80", ink=0.45)
D("chn_paper_dark", "paper", "5e5a54", ink=0.55); D("chn_ink_smudge", "ink", "17141c")
D("chn_paper_sail", "paper", "cfc6ad", ink=0.3)
D("chn_bronze_old", "metal", "6e4a28", rough=0.5, tarnish=0.7)
D("chn_brass_bright", "metal", "b8923f", rough=0.28, tarnish=0.15)
D("chn_gold_leaf", "metal", "c99a2e", rough=0.3, tarnish=0.25)
D("chn_carpet", "fabric", "6a2e2a", weave=0.15, coarse=1.0); D("chn_carpet2", "fabric", "a07a3a", weave=0.15)
D("chn_flag_red", "fabric", "8a1f1b", weave=0.1)
D("chn_lily", "paper", "e8e4d8", ink=0.0)
D("chn_ceramic", "enamel", "cfc6b0"); D("chn_porcelain", "enamel", "e2ddd2")
D("chn_straw", "fabric", "a8945e", weave=0.2, coarse=1.0); D("chn_robe_red", "fabric", "6b2b26", weave=0.06)

GLOW = {"hist": ("chn_a_hist", "chn_b_hist"), "fable": ("chn_a_fable", "chn_b_fable"),
        "god": ("chn_a_god", "chn_b_god"), "void": ("chn_a_void", "chn_b_void")}


# ------------------------------------------------------------------------------------------------
# Small geometry helpers
# ------------------------------------------------------------------------------------------------
def _bm_obj(bm, name, color, hard=False):
    ob = K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=hard)
    return ob


def loft(rings, color, segs=20, name="loft", caps=True, hard=False):
    """Bridge elliptical rings bottom->top. ring = (z, rx, ry[, cy[, cx]]); rx/ry half-widths (X / Y)."""
    bm = bmesh.new()
    loops = []
    for r in rings:
        z, rx, ry = r[0], r[1], r[2]
        cy = r[3] if len(r) > 3 else 0.0
        cx = r[4] if len(r) > 4 else 0.0
        if rx <= 1e-5:
            loops.append([bm.verts.new((cx, cy, z))])
            continue
        loops.append([bm.verts.new((cx + math.cos(2 * math.pi * k / segs) * rx,
                                    cy + math.sin(2 * math.pi * k / segs) * ry, z)) for k in range(segs)])
    for a, b in zip(loops[:-1], loops[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        if len(a) == 1:
            for k in range(segs):
                bm.faces.new((a[0], b[k], b[(k + 1) % segs]))
        elif len(b) == 1:
            for k in range(segs):
                bm.faces.new((a[k], a[(k + 1) % segs], b[0]))
        else:
            for k in range(segs):
                bm.faces.new((a[k], a[(k + 1) % segs], b[(k + 1) % segs], b[k]))
    if caps:
        if len(loops[0]) > 1:
            bm.faces.new(list(reversed(loops[0])))
        if len(loops[-1]) > 1:
            bm.faces.new(loops[-1])
    return _bm_obj(bm, name, color, hard)


def bezier(p0, p1, p2, n=8):
    p0, p1, p2 = Vector(p0), Vector(p1), Vector(p2)
    return [tuple((1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2) for t in [i / n for i in range(n + 1)]]


def cubic(p0, p1, p2, p3, n=10):
    p0, p1, p2, p3 = Vector(p0), Vector(p1), Vector(p2), Vector(p3)
    out = []
    for i in range(n + 1):
        t = i / n
        out.append(tuple((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3))
    return out


def rivets(points, r=0.04, color="steel_dark", axis_rot=(90, 0, 0)):
    return [cyl(r, r * 0.9, loc=p, rot=axis_rot, color=color, segs=8) for p in points]


def chain(points, link=0.18, wire=0.035, color="iron", step=None):
    """Chain of alternating torus links along a polyline."""
    pts = K.smooth_path(points, 6) if len(points) > 2 else list(points)
    out = []
    step = step or link * 1.5
    # resample at constant spacing
    P = [Vector(p) for p in pts]
    dist = 0.0
    samples = [P[0]]
    for a, b in zip(P[:-1], P[1:]):
        seg = (b - a).length
        while dist + seg >= step:
            t = (step - dist) / seg
            a = a + (b - a) * t
            seg = (b - a).length
            samples.append(a.copy())
            dist = 0.0
        dist += seg
    for i in range(len(samples) - 1):
        a, b = samples[i], samples[i + 1]
        d = (b - a).normalized()
        c = (a + b) / 2
        q = d.to_track_quat('X', 'Z')
        e = q.to_euler()
        t = torus(link * 0.55, wire, color=color, seg=12, seg2=6, scale=(1.0, 0.62, 1.0))
        rot = Matrix.Rotation(math.radians(90 if i % 2 else 0), 4, 'X')
        t.data.transform(rot)
        t.data.transform(e.to_matrix().to_4x4())
        t.data.transform(Matrix.Translation(c))
        out.append(t)
    return out


def rope(points, r=0.05, color="burlap", smooth=4, segs=8):
    return tube(points, r, color=color, smooth=smooth, segs=segs)


def ring_pts(c, r, n, start=90.0, plane="XZ", jitter=0.0, seed=0):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        a = math.radians(start + 360.0 * i / n)
        rr = r * (1 + rnd.uniform(-jitter, jitter))
        if plane == "XZ":
            out.append((c[0] + math.cos(a) * rr, c[1], c[2] + math.sin(a) * rr))
        else:
            out.append((c[0] + math.cos(a) * rr, c[1] + math.sin(a) * rr, c[2]))
    return out


def plank(p0, p1, w=0.5, t=0.12, color="wood", up=(0, 0, 1), bevel=0.02):
    """A box spanning p0->p1 (length axis), width w, thickness t."""
    a, b = Vector(p0), Vector(p1)
    L = (b - a).length
    ob = box((L, w, t), color=color, bevel=bevel)
    d = (b - a).normalized()
    q = d.to_track_quat('X', 'Z')
    ob.data.transform(q.to_matrix().to_4x4())
    ob.data.transform(Matrix.Translation((a + b) / 2))
    return ob


def rod(p0, p1, r=0.05, color="steel", segs=10):
    return tube([p0, p1], r, color=color, segs=segs)


# ------------------------------------------------------------------------------------------------
# Constellations
# ------------------------------------------------------------------------------------------------
def constellation(name, grade, stars, edges, span=60.0, seed=None, notes=""):
    """stars: [(x, z[, kind])] normalised (-1..1); kind 'a' = alpha (bright), 's' = small, None = normal.
    edges: [(i, j[, bend[, wave]])]: bend = midpoint offset as fraction of length (+ = left of i->j),
    wave = S-curve amplitude (fraction of length)."""
    rnd = random.Random(seed if seed is not None else sum(map(ord, name)))
    xs = [s[0] for s in stars]; zs = [s[1] for s in stars]
    cx, cz = (max(xs) + min(xs)) / 2, (max(zs) + min(zs)) / 2
    ext = max(max(xs) - min(xs), max(zs) - min(zs))
    sc = span / ext
    P = [Vector(((s[0] - cx) * sc, 0.0, (s[1] - cz) * sc)) for s in stars]
    star_col, line_col = GLOW[grade]
    void = grade == "void"
    parts = []
    base = 0.95 + span / 200.0
    line_r = 0.17 + span / 600.0
    for (s, p) in zip(stars, P):
        kind = s[2] if len(s) > 2 else None
        var = rnd.uniform(0.78, 1.22)
        r = base * var * (2.0 if kind == "a" else 0.62 if kind == "s" else 1.0)
        if void:
            core = ico(r, loc=p, color="void", subdiv=3)
            parts.append(core)
            parts.append(torus(r * 1.12, max(0.07, r * 0.09), loc=p, rot=(90, 0, 0), color=star_col, seg=28, seg2=6))
            parts.append(torus(r * 1.0, max(0.05, r * 0.05), loc=p + Vector((0, -0.02, 0)), rot=(90, 0, 0),
                               color=star_col, seg=28, seg2=5))
        else:
            parts.append(ico(r, loc=p, color=star_col, subdiv=3 if kind == "a" else 2))
        if kind == "a":       # alpha star: 4 long + 4 short flare spikes in the sky plane
            for k in range(8):
                ang = 45.0 * k + rnd.uniform(-4, 4)
                ln = r * (2.5 if k % 2 == 0 else 1.5)
                sp = cyl(r * (0.2 if k % 2 == 0 else 0.15), ln, r_top=0.0, segs=6, color=star_col,
                         scale=(1, 0.45, 1))
                move(sp, loc=(0, 0, ln / 2 + r * 0.55))
                move(sp, rot=(0, ang, 0))
                move(sp, loc=p)
                parts.append(sp)
    for e in edges:
        i, j = e[0], e[1]
        bendf = e[2] if len(e) > 2 else 0.0
        wave = e[3] if len(e) > 3 else 0.0
        a, b = P[i], P[j]
        d = b - a
        L = d.length
        perp = Vector((-d.z, 0.0, d.x)).normalized()
        if abs(bendf) < 1e-4 and abs(wave) < 1e-4:
            pts = [a, b]
        elif abs(wave) > 1e-4:
            pts = cubic(a, a + d / 3 + perp * (wave * L + bendf * L), a + 2 * d / 3 - perp * (wave * L - bendf * L),
                        b, n=14)
        else:
            pts = bezier(a, (a + b) / 2 + perp * (bendf * L * 2), b, n=10)
        parts.append(tube(pts, line_r, color=line_col, segs=8, caps=True))
    mn, mx = K.bounds(parts)                      # fit the whole map (flares included) to the target span
    f = span / max(mx.x - mn.x, mx.z - mn.z)
    for o in parts:
        move(o, scale=(f, f, f))
    K.export_asset(parts, name, "Constellations/Living_Sky", origin="center", view=(0.0, -1.0, 0.04),
                   notes=notes or f"{grade} constellation star map, {span:.0f} studs across, XZ plane facing -Y.",
                   roblox=("Living Sky star map (anchored, CanCollide off). _Glow1 = star points, _Glow2 = connecting "
                           "lines (Neon; set lines Transparency ~0.35). Lies in XZ facing -Y: place high in the sky "
                           "facing the server camera; scale freely." + (" Star cores = void (black) body mesh."
                                                                        if void else "")))


# ------------------------------------------------------------------------------------------------
# Humans (rigged, R15 bone names)
# ------------------------------------------------------------------------------------------------
class Body:
    """Joint layout for a standing human facing -Y (character's left = +X)."""

    def __init__(self, H=5.7, sex="m", build=1.0, arm_out=12.0):
        self.H, self.sex, self.build = H, sex, build
        s = H / 5.7
        self.s = s
        f = sex == "f"
        w = build
        self.sw = (0.6 if f else 0.67) * s * (0.85 + 0.15 * w)        # shoulder joint half-width
        self.hw = (0.36 if f else 0.32) * s * (0.85 + 0.15 * w)       # hip joint half-width
        self.head_c = Vector((0, 0.0, 5.2 * s))
        self.head_r = Vector((0.262 * s * (0.94 if f else 1.0), 0.305 * s, 0.385 * s))
        self.neck_b = Vector((0, 0.04 * s, 4.55 * s))
        self.neck_t = Vector((0, 0.03 * s, 4.98 * s))
        self.chest_z = 4.0 * s
        self.waist_z = 3.42 * s
        self.pelvis_z = 2.95 * s
        self.crotch_z = 2.62 * s
        L = {}
        for side, sx in (("Left", 1), ("Right", -1)):
            sh = Vector((sx * self.sw, 0.02 * s, 4.38 * s))
            ao = math.radians(arm_out)
            el = sh + Vector((sx * math.sin(ao) * 0.98 * s, 0.05 * s, -math.cos(ao) * 0.96 * s))
            wr = el + Vector((sx * math.sin(ao * 0.8) * 0.82 * s, -0.08 * s, -math.cos(ao * 0.8) * 0.8 * s))
            ht = wr + Vector((sx * 0.05 * s, -0.04 * s, -0.42 * s))
            hp = Vector((sx * self.hw, 0.0, 2.85 * s))
            kn = Vector((sx * (self.hw + 0.03 * s), -0.03 * s, 1.62 * s))
            an = Vector((sx * (self.hw + 0.05 * s), 0.07 * s, 0.32 * s))
            to = Vector((sx * (self.hw + 0.08 * s), -0.42 * s, 0.07 * s))
            L[side] = dict(shoulder=sh, elbow=el, wrist=wr, hand=ht, hip=hp, knee=kn, ankle=an, toe=to, sx=sx)
        self.L = L

    def rig(self, head_parts=(), lhand=(), rhand=(), lfoot=(), rfoot=(), utorso=(), ltorso=(), extra=()):
        s = self.s
        r = [make_bone("LowerTorso", (0, 0, self.pelvis_z - 0.1 * s), (0, 0, self.waist_z), parts=list(ltorso)),
             make_bone("UpperTorso", (0, 0, self.waist_z), (0, 0.02 * s, self.neck_b.z), parent="LowerTorso",
                       parts=list(utorso)),
             make_bone("Head", tuple(self.neck_b), (0, 0, self.head_c.z + self.head_r.z), parent="UpperTorso",
                       parts=list(head_parts))]
        for side, hp, fp in (("Left", lhand, lfoot), ("Right", rhand, rfoot)):
            j = self.L[side]
            r += [make_bone(side + "UpperArm", tuple(j["shoulder"]), tuple(j["elbow"]), parent="UpperTorso"),
                  make_bone(side + "LowerArm", tuple(j["elbow"]), tuple(j["wrist"]), parent=side + "UpperArm"),
                  make_bone(side + "Hand", tuple(j["wrist"]), tuple(j["hand"]), parent=side + "LowerArm",
                            parts=list(hp)),
                  make_bone(side + "UpperLeg", tuple(j["hip"]), tuple(j["knee"]), parent="LowerTorso"),
                  make_bone(side + "LowerLeg", tuple(j["knee"]), tuple(j["ankle"]), parent=side + "UpperLeg"),
                  make_bone(side + "Foot", tuple(j["ankle"]), tuple(j["toe"]), parent=side + "LowerLeg",
                            parts=list(fp))]
        r += list(extra)
        return r


# ---- head -------------------------------------------------------------------------------------
def _head_deform(B, u, scale=1.0, jaw=1.0, chin=1.0):
    """Map a unit-sphere direction u (x, y fwd=-y, z) to a stylised-realistic head surface point."""
    x, y, z = u
    rx, ry, rz = B.head_r * scale
    X, Y, Z = x * rx, y * ry, z * rz
    if z < 0:                                       # jaw taper + receding lower back of head
        t = -z
        X *= 1 - 0.30 * jaw * t ** 1.4
        if y > 0:
            Y *= 1 - 0.5 * t
        else:
            Y *= 1 - 0.12 * t
        if y < -0.3 and z < -0.55:                  # chin forward
            Y -= 0.035 * chin * B.s * (-(z + 0.55) / 0.45)
    if y > 0 and z > -0.2:                          # cranium bulge at the back
        Y *= 1.06
    if y < 0 and z > 0.25:                          # flatter forehead
        Y *= 0.95
    # brow ridge
    g = math.exp(-((z - 0.2) / 0.1) ** 2) * max(0.0, -y) ** 3 * (1 - min(1, abs(x) / 0.7))
    Y -= 0.018 * B.s * g
    # eye sockets
    for ex in (-0.36, 0.36):
        d2 = ((x - ex) / 0.2) ** 2 + ((z - 0.05) / 0.13) ** 2
        if y < 0:
            Y += 0.03 * B.s * math.exp(-d2) * (-y)
    # cheekbones
    for ex in (-0.62, 0.62):
        d2 = ((x - ex) / 0.22) ** 2 + ((z + 0.12) / 0.15) ** 2
        if y < 0:
            X += 0.012 * B.s * math.exp(-d2) * (1 if ex > 0 else -1)
    return Vector((X, Y, Z)) + B.head_c


def _sphere_grid(segs=28, rings=18):
    pts = []
    for j in range(1, rings):
        th = math.pi * j / rings
        row = []
        for i in range(segs):
            ph = 2 * math.pi * i / segs
            row.append((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)))
        pts.append(row)
    return pts


def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def _grid_mesh(B, mask, scale, color, name, segs=28, rings=18, thick=0.0, jaw=1.0, chin=1.0, extra=None, inner=0.93):
    """Shell over the head. mask(u) -> 0..1 (bool ok): 1 = full shell offset `scale`, 0 = sunk under the skin
    (inner), so the visible edge is the smooth curve where the shell crosses the skin."""
    grid = _sphere_grid(segs, rings)
    bm = bmesh.new()

    def m(u):
        v = mask(u)
        return float(v) if not isinstance(v, bool) else (1.0 if v else 0.0)

    def pos(u):
        mm = m(u)
        sc = scale(u) if callable(scale) else scale
        k = inner + (sc - inner) * mm
        return _head_deform(B, u, k, jaw, chin) + (Vector(extra(u)) * mm if extra else Vector()), mm
    V, M = [], []
    for row in grid:
        pv = [pos(u) for u in row]
        V.append([bm.verts.new(p) for p, _ in pv])
        M.append([mm for _, mm in pv])
    tp, tm = pos((0, 0, 1))
    bp, bmm = pos((0, 0, -1))
    top, bot = bm.verts.new(tp), bm.verts.new(bp)
    for j in range(len(grid) - 1):
        for i in range(segs):
            i2 = (i + 1) % segs
            if max(M[j][i], M[j + 1][i], M[j + 1][i2], M[j][i2]) > 0.002:
                bm.faces.new((V[j][i], V[j + 1][i], V[j + 1][i2], V[j][i2]))
    for i in range(segs):
        i2 = (i + 1) % segs
        if max(tm, M[0][i], M[0][i2]) > 0.002:
            bm.faces.new((top, V[0][i], V[0][i2]))
        if max(bmm, M[-1][i], M[-1][i2]) > 0.002:
            bm.faces.new((bot, V[-1][i2], V[-1][i]))
    for v in [v for v in bm.verts if not v.link_faces]:
        bm.verts.remove(v)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if thick > 0:
        bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=thick)
    return _bm_obj(bm, name, color)


def head(B, skin, hair="short", hair_col="chn_hair_brown", brows=True, beard=None, eye_col="chn_iris",
         face="normal", jaw=1.0, chin=1.0, nose=1.0, mouth_open=0.0):
    """Returns list of head parts (bind all to the Head bone). face: normal | blank (Forgotten) | none."""
    s = B.s
    P = []
    P.append(_grid_mesh(B, lambda u: True, 1.0, skin, "head", jaw=jaw, chin=chin))
    fr = lambda x, z, sc=1.0: _head_deform(B, (x, -math.sqrt(max(0.0, 1 - x * x - z * z)), z), sc, jaw, chin)
    # ears
    for sx in (-1, 1):
        c = _head_deform(B, (sx * 0.985, 0.12, -0.02), 1.0, jaw, chin)
        e = sphere(0.09 * s, loc=c + Vector((sx * 0.004 * s, 0.01 * s, 0)), color=skin, segs=12, rings=8,
                   scale=(0.3, 0.6, 1.0))
        move(e, loc=(0, 0, 0))
        P.append(e)
        P.append(torus(0.052 * s, 0.012 * s, loc=c + Vector((sx * 0.02 * s, 0.01 * s, 0.005 * s)), rot=(0, 90, 0),
                       color=skin, seg=14, seg2=5, scale=(1.0, 0.75, 1.45)))
    neck = tube([B.neck_b, (B.neck_b + B.neck_t) / 2, B.neck_t + Vector((0, 0.02 * s, 0.05 * s))],
                [0.17 * s * (0.86 if B.sex == "f" else 1.0) * (0.9 + 0.1 * B.build)] * 3, color=skin, segs=16)
    P.append(neck)
    if face == "normal":
        # nose: bridge -> tip -> base, plus nostril wings
        br = fr(0.0, 0.06) + Vector((0, 0.012 * s, 0))
        tip = fr(0.0, -0.3) + Vector((0, -0.052 * s * nose, 0))
        base = fr(0.0, -0.4) + Vector((0, -0.006 * s, 0))
        P.append(tube([br, (br * 0.45 + tip * 0.55) + Vector((0, -0.004 * s, 0)), tip, base],
                      [0.02 * s, 0.026 * s, 0.033 * s * nose, 0.02 * s], color=skin, smooth=3, segs=10, flat=0.85))
        for sx in (-1, 1):
            P.append(sphere(0.03 * s * nose, loc=fr(sx * 0.11, -0.35) + Vector((0, -0.012 * s, 0)), color=skin,
                            segs=10, rings=6, scale=(1.0, 0.9, 0.75)))
        # eyes: sclera + iris, upper lid, lower lid
        for sx in (-1, 1):
            ec = fr(sx * 0.36, 0.05) + Vector((0, 0.018 * s, 0))
            P.append(sphere(0.046 * s, loc=ec, color="chn_eye_white", segs=14, rings=8))
            P.append(sphere(0.024 * s, loc=ec + Vector((0, -0.036 * s, 0)), color=eye_col, segs=10, rings=6,
                            scale=(1, 0.55, 1)))
            lid = sphere(0.05 * s, loc=ec + Vector((0, 0.002 * s, 0.026 * s)), color=skin, segs=14, rings=8,
                         scale=(1.04, 1.0, 0.5))
            P.append(lid)
            P.append(tube([ec + Vector((-0.045 * s, -0.022 * s, -0.03 * s)), ec + Vector((0, -0.036 * s, -0.042 * s)),
                           ec + Vector((0.045 * s, -0.022 * s, -0.03 * s))], 0.011 * s, color=skin, smooth=3, segs=6))
            if brows:
                bp = [fr(sx * 0.16, 0.25), fr(sx * 0.38, 0.29), fr(sx * 0.6, 0.22)]
                bp = [p + Vector((0, -0.008 * s, 0)) for p in bp]
                P.append(tube(bp, [0.016 * s, 0.017 * s, 0.01 * s], color=hair_col, smooth=3, segs=6, flat=0.55))
        # mouth (lips)
        ml = [fr(-0.2, -0.6), fr(0.0, -0.575), fr(0.2, -0.6)]
        P.append(tube([p + Vector((0, 0.004 * s, 0.006 * s)) for p in ml], [0.012 * s, 0.022 * s, 0.012 * s],
                      color="chn_lip", smooth=3, segs=8, flat=0.7))
        ll = [fr(-0.16, -0.645), fr(0.0, -0.67), fr(0.16, -0.645)]
        P.append(tube([p + Vector((0, 0.006 * s, 0)) for p in ll], [0.01 * s, 0.024 * s, 0.01 * s],
                      color="chn_lip", smooth=3, segs=8, flat=0.7))
        if mouth_open > 0:
            P.append(sphere(0.06 * s * mouth_open, loc=fr(0.0, -0.625) + Vector((0, 0.012 * s, 0)), color="soot",
                            segs=12, rings=6, scale=(1.3, 0.5, 0.8)))
    elif face == "blank":
        # ink smudge, as if a thumb was dragged across wet ink
        sm = _grid_mesh(B, lambda u: smoothstep((-u[1] - 0.5) / 0.15) * smoothstep((0.42 - abs(u[2] + 0.08)) / 0.15),
                        1.02, "chn_ink_smudge", "smudge", segs=36, rings=24, inner=0.97,
                        extra=lambda u: (0.0, 0.0, -0.05 * s * max(0.0, -u[1] - 0.55) * (1 if u[0] > 0 else 0.6)))
        P.append(sm)
    # hair
    if hair and hair != "none":
        P += hair_parts(B, hair, hair_col)
    if beard:
        P += beard_parts(B, beard, hair_col)
    return P


def _hairline(style):
    """-> mask(u) 0..1 for the hair shell on the unit head sphere."""
    def lerp(a, b, t):
        return a + (b - a) * max(0.0, min(1.0, t))

    def mask(u):
        x, y, z = u
        t = (y + 1) / 2                     # 0 front .. 1 back
        side = abs(x)
        if style in ("crop",):
            front, sidez, back = 0.46, 0.2, -0.42
        elif style in ("bob", "long", "messy"):
            front, sidez, back = 0.36, -0.7, -0.85
        elif style == "receding":
            front, sidez, back = 0.64, 0.12, -0.5
        else:
            front, sidez, back = 0.4, 0.08, -0.55
        if t < 0.5:
            zl = lerp(front, sidez, (t - 0.12) / 0.38 * (0.4 + 0.6 * side))
        else:
            zl = lerp(sidez, back, (t - 0.5) / 0.4)
        ang = math.atan2(y, x)
        zl += 0.035 * math.sin(ang * 7.0) + 0.02 * math.sin(ang * 13.0 + 1.0)
        if style in ("bob", "long", "messy") and y < -0.2 and side < 0.66:
            zl = max(zl, 0.3 if style != "messy" else 0.2)    # keep the face open
        if style == "messy" and y < -0.3:
            zl += 0.06 * math.sin(x * 23.0)                    # ragged fringe
        return smoothstep((z - zl) / 0.1)
    return mask


def hair_parts(B, style, col):
    s = B.s
    P = []
    vol = {"short": 1.055, "crop": 1.035, "bun": 1.045, "pony": 1.045, "bob": 1.09, "long": 1.08, "receding": 1.04,
           "messy": 1.1}.get(style, 1.055)

    def sc(u):
        return vol + 0.04 * max(0.0, u[2])           # more volume on top

    hm = _grid_mesh(B, _hairline(style), sc, col, "hair", segs=40, rings=26, inner=0.95)
    add_noise(hm, 0.02 * s, scale=7.0 / s, seed=3)
    P.append(hm)
    if style == "bun":
        P.append(sphere(0.15 * s, loc=B.head_c + Vector((0, 0.3 * s, 0.22 * s)), color=col, segs=14, rings=10,
                        scale=(1.0, 0.85, 0.9)))
    if style == "pony":
        base = B.head_c + Vector((0, 0.31 * s, 0.12 * s))
        P.append(tube([base, base + Vector((0, 0.1 * s, -0.18 * s)), base + Vector((0, 0.1 * s, -0.5 * s)),
                       base + Vector((0, 0.06 * s, -0.72 * s))], [0.07 * s, 0.08 * s, 0.06 * s, 0.015 * s],
                      color=col, smooth=3, segs=10))
        P.append(torus(0.06 * s, 0.018 * s, loc=base + Vector((0, 0.03 * s, -0.04 * s)), rot=(60, 0, 0),
                       color="cloth_red", seg=12, seg2=5))
    if style == "long":
        # hanging back panel to the shoulder blades
        def sh(u, v):
            return (0.0, 0.05 * math.sin(u * math.pi) * s + 0.08 * v * s, 0.0)
        bk = sheet(0.5 * s, 0.75 * s, nx=8, ny=10, shape=sh, thickness=0.04 * s, color=col)
        move(bk, loc=B.head_c + Vector((0, 0.27 * s, -0.08 * s)))
        add_noise(bk, 0.01 * s, scale=8.0, seed=5)
        P.append(bk)
    return P


def beard_parts(B, kind, col):
    s = B.s
    P = []
    if kind == "stache":
        return beard_parts(B, "stubble", col) + beard_parts(B, "moustache", col)
    if kind in ("stubble", "full", "long", "goatee"):
        def mouth_hole(u):
            return math.exp(-((u[0] / 0.26) ** 2 + ((u[2] + 0.62) / 0.1) ** 2)) if u[1] < -0.4 else 0.0
        if kind == "goatee":
            msk = lambda u: smoothstep((-0.68 - u[2]) / 0.08) * smoothstep((0.34 - abs(u[0])) / 0.1) * \
                smoothstep((-0.35 - u[1]) / 0.15)
        else:
            top = -0.3 if kind == "stubble" else -0.36
            msk = lambda u: smoothstep((top - u[2]) / 0.12) * smoothstep((0.08 - u[1]) / 0.12) * \
                (1 - smoothstep(mouth_hole(u) * 1.6))
        bm = _grid_mesh(B, msk, 1.018 if kind == "stubble" else 1.07, col, "beard", segs=40, rings=26, inner=0.96)
        if kind != "stubble":
            add_noise(bm, 0.01 * s, scale=10 / s, seed=8)
        P.append(bm)
    if kind in ("full", "long", "moustache"):
        fr = lambda x, z: _head_deform(B, (x, -math.sqrt(max(0.0, 1 - x * x - z * z)), z), 1.0)
        mp = [fr(-0.28, -0.62), fr(-0.12, -0.51), fr(0.0, -0.5), fr(0.12, -0.51), fr(0.28, -0.62)]
        P.append(tube([p + Vector((0, -0.012 * s, 0)) for p in mp], [0.012 * s, 0.024 * s, 0.026 * s, 0.024 * s,
                                                                      0.012 * s], color=col, smooth=2, segs=8,
                      flat=0.7))
    if kind == "long":
        c = B.head_c + Vector((0, -0.22 * s, -0.4 * s))
        P.append(skin_body([c, c + Vector((0, -0.04 * s, -0.35 * s)), c + Vector((0, -0.02 * s, -0.75 * s))],
                           [(0, 1), (1, 2)], [0.17 * s, 0.13 * s, 0.03 * s], color=col, subdiv=2, lumpy=0.01 * s))
    return P


# ---- hands / feet -------------------------------------------------------------------------------
def hand(B, side, skin, grip=0.0, glove=None):
    """Mitten palm + four fingers + thumb hanging from the wrist. grip 0..1 curls fingers (holding)."""
    s = B.s
    j = B.L[side]
    sx = j["sx"]
    wr, ht = j["wrist"], j["hand"]
    d = (ht - wr).normalized()
    col = glove or skin
    P = []
    palm_c = wr + d * 0.16 * s
    pm = sphere(0.1 * s, color=col, segs=14, rings=10, scale=(0.48, 0.95, 1.25))
    q = d.to_track_quat('Z', 'Y')
    pm.data.transform(q.to_matrix().to_4x4())
    move(pm, loc=palm_c)
    P.append(pm)
    P.append(tube([wr + d * -0.02 * s, wr + d * 0.08 * s], [0.07 * s, 0.075 * s], color=col, segs=12))
    fy = [-0.048, -0.016, 0.016, 0.046]
    grip = max(grip, 0.25)
    fl = [0.2, 0.23, 0.22, 0.17]
    inward = Vector((-sx, 0, 0))
    for k, (oy, L) in enumerate(zip(fy, fl)):
        b0 = palm_c + d * 0.1 * s + Vector((0, oy * s, 0))
        if grip > 0:
            m1 = b0 + d * L * 0.45 * s + inward * 0.04 * s * grip
            m2 = m1 + inward * 0.09 * s * grip + d * L * 0.25 * s * (1 - grip)
            m3 = m2 + d * -0.05 * s * grip + inward * 0.03 * s
            pts = [b0, m1, m2, m3]
        else:
            pts = [b0, b0 + d * L * 0.5 * s + inward * 0.012 * s, b0 + d * L * s + inward * 0.03 * s]
        P.append(tube(pts, [0.03 * s, 0.027 * s, 0.022 * s] + ([0.02 * s] if len(pts) > 3 else []), color=col,
                      smooth=2, segs=8))
    tb = palm_c + d * -0.02 * s + Vector((0, -0.08 * s, 0)) + inward * 0.02 * s
    P.append(tube([tb, tb + d * 0.1 * s + Vector((0, -0.04 * s, 0)) + inward * 0.03 * s,
                   tb + d * 0.18 * s + Vector((0, -0.03 * s, 0)) + inward * 0.06 * s * (1 + grip)],
                  [0.034 * s, 0.03 * s, 0.024 * s], color=col, smooth=2, segs=8))
    return P


def shoe(B, side, color="leather_dark", boot=0.0, sole="rubber"):
    """Shoe or boot (boot = shaft height in studs above the ankle)."""
    s = B.s
    j = B.L[side]
    a = j["ankle"]
    x = a.x
    nodes = [(x, 0.08 * s, 0.17 * s), (x, -0.12 * s, 0.14 * s), (x, -0.32 * s, 0.11 * s), (x, -0.43 * s, 0.09 * s),
             (x, 0.04 * s, 0.34 * s)]
    radii = [0.13 * s, 0.14 * s, 0.135 * s, 0.085 * s, 0.13 * s]
    ob = skin_body(nodes, [(0, 1), (1, 2), (2, 3), (0, 4)], radii, color=color, subdiv=2)
    for v in ob.data.vertices:
        if v.co.z < 0.045 * s:
            v.co.z = 0.045 * s
    P = [ob]
    P.append(slab([(-0.11 * s, 0.19 * s), (0.11 * s, 0.19 * s), (0.125 * s, -0.25 * s), (0.07 * s, -0.47 * s),
                   (-0.07 * s, -0.47 * s), (-0.125 * s, -0.25 * s)], 0.055 * s, loc=(x, 0, 0.0275 * s), color=sole))
    if boot > 0:
        P.append(loft([(0.25 * s, 0.135 * s, 0.15 * s, 0.03 * s, x), (0.32 * s + boot * 0.5, 0.135 * s, 0.14 * s,
                                                                         0.03 * s, x),
                       (0.32 * s + boot, 0.145 * s, 0.15 * s, 0.03 * s, x)], color, segs=16))
        P.append(torus(0.145 * s, 0.022 * s, loc=(x, 0.03 * s, 0.32 * s + boot), color=color, seg=16, seg2=6,
                       scale=(1, 1.03, 1)))
    return P


# ---- garments -----------------------------------------------------------------------------------
def torso(B, color, fit=1.0, length=None, chest=1.0, belly=0.0, collar=True, z0=None, open_front=False):
    """Shirt / jacket body from hips (or z0) to the neck. Elliptical lofted rings."""
    s, f = B.s, B.sex == "f"
    w = fit * (0.9 + 0.1 * B.build)
    z0 = z0 if z0 is not None else B.pelvis_z - 0.25 * s
    hipw = (0.53 if f else 0.48) * s * w
    rings = [(z0, hipw, 0.3 * s * w),
             (B.pelvis_z, hipw * 1.0, 0.31 * s * w),
             (B.waist_z, (0.44 if f else 0.47) * s * w + belly * 0.05 * s, 0.29 * s * w + belly * 0.12 * s,
              -belly * 0.06 * s),
             (B.chest_z - 0.2 * s, (0.5 if f else 0.55) * s * w, (0.31 * s + (0.05 * s if f else 0)) * w * chest,
              -0.02 * s * (2 if f else 1)),
             (B.chest_z + 0.2 * s, (0.56 if f else 0.62) * s * w, (0.31 * s + (0.04 * s if f else 0)) * w * chest,
              -0.02 * s),
             (4.34 * s, B.sw + 0.1 * s * w, 0.27 * s * w, 0.01 * s),
             (4.48 * s, B.sw + 0.04 * s * w, 0.25 * s * w, 0.02 * s),
             (4.58 * s, B.sw * 0.82, 0.22 * s * w, 0.03 * s),
             (4.68 * s, B.sw * 0.48, 0.18 * s * w, 0.035 * s),
             (4.76 * s, 0.2 * s, 0.15 * s, 0.035 * s)]
    P = [loft(rings, color, segs=24, name="torso")]
    if collar:
        P.append(torus(0.2 * s, 0.035 * s, loc=(0, 0.03 * s, 4.74 * s), rot=(-12, 0, 0), color=color, seg=18,
                       seg2=6, scale=(1.08, 1.0, 1.0)))
    return P


def sleeves(B, color, length="long", fit=1.0, cuff=None):
    """length: long | short | rolled | none."""
    s = B.s
    P = []
    for side in ("Left", "Right"):
        j = B.L[side]
        sh, el, wr = j["shoulder"], j["elbow"], j["wrist"]
        root = Vector((j["sx"] * B.sw * 0.55, 0.02 * s, 4.34 * s))
        if length == "long":
            pts = [sh + Vector((-j["sx"] * 0.12 * s, 0, 0.0)), sh, (sh + el) / 2, el, (el + wr) / 2,
                   wr + (wr - el).normalized() * -0.04 * s]
            rr = [0.16, 0.185, 0.17, 0.15, 0.13, 0.115]
        elif length == "short":
            pts = [sh + Vector((-j["sx"] * 0.12 * s, 0, 0.0)), sh, (sh * 0.6 + el * 0.4)]
            rr = [0.16, 0.185, 0.175]
        elif length == "rolled":
            pts = [sh + Vector((-j["sx"] * 0.12 * s, 0, 0.0)), sh, (sh + el) / 2, el + (wr - el) * 0.12]
            rr = [0.16, 0.185, 0.17, 0.16]
        else:
            continue
        P.append(tube(pts, [r * s * fit for r in rr], color=color, segs=14, smooth=2))
        if length == "rolled":
            c = el + (wr - el) * 0.12
            dd = (wr - el).normalized()
            t = torus(0.16 * s * fit, 0.045 * s, color=color, seg=16, seg2=6)
            t.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
            move(t, loc=c)
            P.append(t)
        if length == "short":
            c = sh * 0.6 + el * 0.4
            dd = (el - sh).normalized()
            t = torus(0.18 * s * fit, 0.03 * s, color=color, seg=16, seg2=6)
            t.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
            move(t, loc=c)
            P.append(t)
        if cuff and length == "long":
            dd = (wr - el).normalized()
            t = torus(0.12 * s * fit, 0.035 * s, color=cuff, seg=16, seg2=6)
            t.data.transform(dd.to_track_quat('Z', 'Y').to_matrix().to_4x4())
            move(t, loc=wr - dd * 0.06 * s)
            P.append(t)
    return P


def arms_bare(B, skin, from_="elbow"):
    """Bare forearms (from elbow) or whole arms (from shoulder)."""
    s = B.s
    P = []
    for side in ("Left", "Right"):
        j = B.L[side]
        sh, el, wr = j["shoulder"], j["elbow"], j["wrist"]
        if from_ == "shoulder":
            pts, rr = [sh + Vector((-j["sx"] * 0.08 * s, 0, 0)), (sh + el) / 2, el, (el + wr) / 2, wr], \
                [0.15, 0.13, 0.1, 0.095, 0.07]
        else:
            pts, rr = [el - (wr - el) * 0.1, el, (el + wr) / 2, wr], [0.11, 0.1, 0.09, 0.068]
        P.append(tube(pts, [r * s for r in rr], color=skin, segs=12, smooth=2))
    return P


def trousers(B, color, fit=1.0, cuff_z=None, tuck=False, flare=1.0):
    s = B.s
    w = fit * (0.9 + 0.1 * B.build)
    f = B.sex == "f"
    P = [loft([(B.crotch_z - 0.05 * s, 0.4 * s * w, 0.26 * s * w), (B.pelvis_z, (0.53 if f else 0.49) * s * w,
                                                                   0.3 * s * w),
               (B.waist_z + 0.02 * s, (0.45 if f else 0.47) * s * w, 0.28 * s * w)], color, segs=22, name="pelvis")]
    for side in ("Left", "Right"):
        j = B.L[side]
        hp, kn, an = j["hip"], j["knee"], j["ankle"]
        bot = an + Vector((0, -0.02 * s, (0.08 if not tuck else 0.35) * s if cuff_z is None else cuff_z - an.z))
        pts = [hp + Vector((0, 0, 0.12 * s)), (hp + kn) / 2, kn, (kn + bot) / 2, bot]
        rr = [0.25, 0.21, 0.165, 0.15 * flare, 0.145 * flare]
        P.append(tube(pts, [r * s * w for r in rr], color=color, segs=16, smooth=2))
    return P


def legs_bare(B, skin):
    s = B.s
    P = []
    for side in ("Left", "Right"):
        j = B.L[side]
        hp, kn, an = j["hip"], j["knee"], j["ankle"]
        P.append(tube([hp, (hp + kn) / 2, kn, (kn + an) / 2, an], [0.2 * s, 0.17 * s, 0.13 * s, 0.12 * s, 0.085 * s],
                      color=skin, segs=12, smooth=2))
    return P


def skirt(B, color, z_top=None, z_bot=None, top_r=None, flare=1.35, ry=0.72, segs=26, ragged=0.0, seed=0,
          front_open=0.0):
    """Lofted skirt / coat tail / robe from the waist down. front_open: half-angle gap at the front (deg)."""
    s = B.s
    z_top = z_top if z_top is not None else B.waist_z
    z_bot = z_bot if z_bot is not None else 1.6 * s
    top_r = top_r or 0.5 * s
    n = 6
    rings = []
    for k in range(n + 1):
        t = k / n
        z = z_top + (z_bot - z_top) * t
        r = top_r * (1 + (flare - 1) * t ** 1.3)
        rings.append((z, r, r * ry))
    rings = list(reversed(rings))
    ob = loft(rings, color, segs=segs, name="skirt", caps=False)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    if front_open > 0:
        rm = [f for f in bm.faces if abs(math.degrees(math.atan2(f.calc_center_median().x,
                                                                  -f.calc_center_median().y))) < front_open]
        bmesh.ops.delete(bm, geom=rm, context='FACES')
    if ragged > 0:
        rnd = random.Random(seed)
        zmin = min(v.co.z for v in bm.verts)
        for v in bm.verts:
            if v.co.z < zmin + 0.01:
                v.co.z += rnd.uniform(0, ragged)
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.04 * s)
    bm.to_mesh(ob.data)
    bm.free()
    return ob


def belt(B, color="leather_dark", buckle="brass", z=None, r=None):
    s = B.s
    z = z if z is not None else B.waist_z - 0.06 * s
    rr = r or 0.5 * s
    P = [torus(rr, 0.05 * s, loc=(0, 0, z), color=color, seg=28, seg2=4, scale=(1.0, 0.62, 1.8))]
    if buckle:
        P.append(box((0.17 * s, 0.05 * s, 0.14 * s), loc=(0, -rr * 0.62 - 0.03 * s, z), color=buckle,
                     bevel=0.01 * s))
    return P


def buttons(points, color="brass", r=0.035):
    return [cyl(r, r * 0.5, loc=p, rot=(90, 0, 0), color=color, segs=10) for p in points]


def body_core(B, skin):
    """Hidden-ish neck/shoulder base so no gaps show between garments (cheap)."""
    s = B.s
    return [loft([(4.3 * s, 0.4 * s, 0.22 * s), (4.62 * s, 0.25 * s, 0.17 * s), (4.8 * s, 0.12 * s, 0.11 * s,
                                                                                  0.03 * s)],
                 skin, segs=16, name="core")]


def export_human(B, parts, name, category, head_parts=(), lhand=(), rhand=(), extra_bones=(), notes="",
                 roblox=None, view=None, ltorso=(), utorso=()):
    rig = B.rig(head_parts=head_parts, lhand=lhand, rhand=rhand, extra=extra_bones, ltorso=ltorso, utorso=utorso)
    _export_and_closeup(B, parts, name, category, rig, view, notes, roblox)


def _export_and_closeup(B, parts, name, category, rig, view, notes, roblox):
    mn, mx = K.bounds(parts)
    org = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
    K.export_asset(parts, name, category, origin="bottom", rig=rig, view=view,
                   notes=notes or f"Rigged human ~{B.H:.1f} studs, R15 bone names.",
                   roblox=roblox or ("Rigged character (R15-named bones: LowerTorso, UpperTorso, Head, Left/Right "
                                     "UpperArm/LowerArm/Hand, UpperLeg/LowerLeg/Foot). Faces -Y, feet at origin. "
                                     "Import with the 3D Importer as a rig; anchor HumanoidRootPart for idle NPCs."))
    cdir = os.environ.get("CHN_CLOSEUP")
    if cdir:
        d = box((0.9 * B.s, 0.9 * B.s, 0.9 * B.s), loc=Vector((0, 0, B.head_c.z - 0.1 * B.s)) - org, color="ash")
        d.hide_render = True
        K._render_preview([d], os.path.join(cdir, name + "_face.png"), view=(0.45, -1.0, 0.12), res=384)


# ------------------------------------------------------------------------------------------------
# Posing, held items, armour and Forgotten (paper people) helpers
# ------------------------------------------------------------------------------------------------
def set_arm(B, side, elbow, wrist, hand=None):
    """Override an arm pose (absolute positions, studs)."""
    j = B.L[side]
    j["elbow"], j["wrist"] = Vector(elbow), Vector(wrist)
    d = (j["wrist"] - j["elbow"]).normalized()
    j["hand"] = Vector(hand) if hand is not None else j["wrist"] + d * 0.42 * B.s


def grip_point(B, side):
    j = B.L[side]
    d = (j["hand"] - j["wrist"]).normalized()
    return j["wrist"] + d * 0.17 * B.s + Vector((-j["sx"] * 0.07 * B.s, -0.01 * B.s, 0))


def along(ob, p0, p1):
    """Orient an object built along local +Z so that it runs from p0 toward p1 (origin at p0)."""
    d = (Vector(p1) - Vector(p0)).normalized()
    ob.data.transform(d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
    move(ob, loc=p0)
    return ob


def tatters(B, col, anchors, seed=0, length=0.5, width=0.16):
    """Torn paper / cloth strips hanging from anchor points."""
    rnd = random.Random(seed)
    s = B.s
    P = []
    for a in anchors:
        L = length * s * rnd.uniform(0.6, 1.3)
        w = width * s * rnd.uniform(0.6, 1.2)
        st = sheet(w, L, nx=2, ny=4, thickness=0.012 * s, color=col,
                   shape=lambda u, v, k=rnd.uniform(-1, 1): (0.04 * k * v * s, 0.05 * v * v * s * k,
                                                             0.0 if 0.2 < u < 0.8 else 0.12 * v * s * k))
        move(st, rot=(0, 0, rnd.uniform(-40, 40)), loc=a)
        P.append(st)
    return P


def cape(B, col, length=3.6, width=1.5, ragged=0.0, seed=0, z=None):
    s = B.s
    rnd = random.Random(seed)

    def shp(u, v):
        x = (u - 0.5) * 2
        rag = -ragged * s * max(0.0, math.sin(u * 37.0 + seed)) * v ** 6 if ragged else 0.0
        return (0.0, 0.18 * s * x * x * (1 - v) + 0.12 * s * v + 0.03 * s * math.sin(u * 11) * v, -rag)
    c = sheet(width * s, length * s, nx=12, ny=14, shape=shp, thickness=0.035 * s, color=col)
    move(c, loc=(0, 0.3 * s, (z or 4.62) * s))
    return [c]


def cuirass(B, col, fit=1.16, z_bot=None, rim=None, chest=1.0):
    s = B.s
    P = torso(B, col, fit=fit, collar=False, z0=z_bot or B.waist_z - 0.3 * s, chest=chest)
    if rim:
        P.append(torus(0.5 * s * fit, 0.035 * s, loc=(0, -0.01 * s, (z_bot or B.waist_z - 0.3 * s) + 0.03 * s),
                       color=rim, seg=28, seg2=5, scale=(1.0, 0.64, 1.0)))
    return P


def pauldrons(B, col, size=1.0, layers=2):
    s = B.s
    P = []
    for side in ("Left", "Right"):
        j = B.L[side]
        sx = j["sx"]
        for k in range(layers):
            pc = sphere(0.27 * s * size * (1 - 0.12 * k), color=col, segs=18, rings=10, scale=(1.0, 1.05, 0.55))
            bm = bmesh.new()
            bm.from_mesh(pc.data)
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.02 * s], context='VERTS')
            bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.03 * s)
            bm.to_mesh(pc.data); bm.free()
            move(pc, rot=(0, sx * 28, 0), loc=j["shoulder"] + Vector((sx * (0.04 + 0.05 * k) * s, 0.0,
                                                                           (0.1 - 0.12 * k) * s)))
            P.append(pc)
    return P


def greaves(B, col):
    s = B.s
    P = []
    for side in ("Left", "Right"):
        j = B.L[side]
        kn, an = j["knee"], j["ankle"]
        P.append(tube([kn + Vector((0, -0.02 * s, 0.08 * s)), (kn + an) / 2 + Vector((0, -0.02 * s, 0)),
                       an + Vector((0, 0, 0.2 * s))], [0.17 * s, 0.165 * s, 0.135 * s], color=col, segs=14))
        P.append(sphere(0.12 * s, loc=kn + Vector((0, -0.12 * s, 0.03 * s)), color=col, segs=12, rings=8,
                        scale=(1, 0.6, 1)))
    return P


def plate_skirt(B, col, z_top, z_bot, n=9, r=0.55, ry=0.66, front_gap=True, width=0.24):
    s = B.s
    P = []
    for k in range(n):
        a = math.radians(-90 + 360.0 * (k + 0.5) / n)
        if front_gap and abs(math.degrees(a) + 90) < 8:
            continue
        p = Vector((math.cos(a) * r * s, math.sin(a) * r * s * ry, (z_top + z_bot) / 2))
        pl = box((width * s, 0.035 * s, z_top - z_bot), color=col, bevel=0.01 * s)
        move(pl, rot=(-10, 0, 0))
        move(pl, rot=(0, 0, math.degrees(a) + 90))
        move(pl, loc=p)
        P.append(pl)
    return P


def helm(B, col, kind="dome", crest=None, plume=None):
    """Helmet shell over the head: dome | corinthian | kabuto | full (closed, blank)."""
    s = B.s
    P = []
    if kind == "corinthian":
        msk = lambda u: 1 - smoothstep((0.16 - abs(u[0])) / 0.06) * smoothstep((-u[1] - 0.5) / 0.1) * \
            smoothstep((0.1 - u[2]) / 0.05) - smoothstep((0.55 - abs(u[0] + 0.0)) / 0.06) * \
            smoothstep((-u[1] - 0.55) / 0.1) * smoothstep((0.12 - abs(u[2] - 0.0)) / 0.05) * 0.0
        sh = _grid_mesh(B, lambda u: max(0.0, min(1.0, 1 - (smoothstep((0.2 - abs(u[0])) / 0.07)
                                                          * smoothstep((-u[1] - 0.55) / 0.1)
                                                          * smoothstep((-0.05 - u[2]) / 0.06))
                                                         - smoothstep((0.6 - abs(u[0])) / 0.08)
                                                         * smoothstep((0.16 - abs(u[2] - 0.04)) / 0.05)
                                                         * smoothstep((-u[1] - 0.45) / 0.12))),
                        1.14, col, "helm", segs=36, rings=24, thick=0.03 * s, inner=0.98)
        P.append(sh)
    elif kind == "full":
        P.append(_grid_mesh(B, lambda u: 1.0, 1.12, col, "helm", segs=32, rings=20))
        for z in (0.05,):
            P.append(box((0.42 * s, 0.03 * s, 0.035 * s), loc=B.head_c + Vector((0, -0.34 * s, z * s)),
                         color="soot"))
    elif kind == "kabuto":
        P.append(_grid_mesh(B, lambda u: smoothstep((u[2] - 0.15) / 0.1), 1.16, col, "helm", segs=32, rings=20,
                            thick=0.03 * s, inner=0.98))
        # flared neck guard (shikoro)
        P.append(skirt(B, col, z_top=B.head_c.z + 0.12 * s, z_bot=B.head_c.z - 0.3 * s, top_r=0.34 * s, flare=1.7,
                       ry=1.0, front_open=55))
    else:
        P.append(_grid_mesh(B, lambda u: smoothstep((u[2] - 0.05) / 0.12), 1.13, col, "helm", segs=32, rings=20,
                            thick=0.03 * s, inner=0.98))
        P.append(torus(B.head_r.x * 1.13, 0.03 * s, loc=B.head_c + Vector((0, 0, 0.05 * s)), color=col, seg=28,
                       seg2=5, scale=(1.0, B.head_r.y / B.head_r.x, 1.0)))
    if crest:
        P.append(tube([B.head_c + Vector((0, -0.25 * s, 0.38 * s)), B.head_c + Vector((0, 0.0, 0.62 * s)),
                       B.head_c + Vector((0, 0.32 * s, 0.5 * s)), B.head_c + Vector((0, 0.48 * s, 0.1 * s))],
                      [0.05 * s, 0.07 * s, 0.07 * s, 0.03 * s], color=crest, smooth=4, segs=10, flat=0.35))
    return P


def forgotten(B, skin="chn_paper_ash", face="blank", hair=None, hair_col="chn_paper_dark", eyes_glow=None, **kw):
    """Head for a Forgotten: paper skin, an ink smudge where the face should be. eyes_glow adds two points."""
    s = B.s
    hp = head(B, skin, hair=hair, hair_col=hair_col, face=face, brows=False, **kw)
    if eyes_glow:
        for sx in (-1, 1):
            hp.append(ico(0.035 * s, loc=_head_deform(B, (sx * 0.34, -0.93, 0.05), 1.03), color=eyes_glow, subdiv=1,
                          scale=(1.3, 0.6, 0.8)))
    return hp


def paper_limbs(B, skin, arms=True, legs=False):
    P = []
    if arms:
        P += arms_bare(B, skin, from_="shoulder")
    if legs:
        P += legs_bare(B, skin)
    return P


def hull(length, beam, depth, color="wood", stations=16, sec=12, sheer=0.35, transom=0.55, thick=0.12,
         bow_curve=1.0, flat_floor=0.0, name="hull"):
    """Open boat hull along +Y (stern at y=-L/2, bow at +L/2), gunwale at z=0, keel at z=-depth.
    transom = stern half-width fraction (0 = pointed double-ender)."""
    bm = bmesh.new()
    rows = []
    for i in range(stations + 1):
        t = i / stations
        y = -length / 2 + length * t
        # half-width: full amidships, pointed bow, optional transom stern
        wb = math.sin(math.pi * min(1.0, 0.5 + 0.5 * t if t > 0.5 else 0.5)) if t > 0.5 else 1.0
        if t > 0.5:
            wf = math.cos((t - 0.5) / 0.5 * math.pi / 2) ** (0.75 * bow_curve)
        else:
            wf = transom + (1 - transom) * math.sin(t / 0.5 * math.pi / 2) ** 0.6
        w = max(0.015, beam / 2 * wf)
        dd = depth * (0.55 + 0.45 * (wf ** 0.5)) if t > 0.5 else depth * (0.7 + 0.3 * wf)
        zt = sheer * (2 * t - 1) ** 2
        row = []
        for k in range(sec + 1):
            th = math.pi * k / sec
            x = w * math.cos(th)
            sn = math.sin(th)
            z = zt - (dd + zt) * (sn ** (0.6 + flat_floor))
            row.append(bm.verts.new((x, y, z)))
        rows.append(row)
    for i in range(stations):
        for k in range(sec):
            bm.faces.new((rows[i][k], rows[i][k + 1], rows[i + 1][k + 1], rows[i + 1][k]))
    if transom > 0.05:
        bm.faces.new(list(reversed(rows[0])))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if thick > 0:
        bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=thick)
    ob = _bm_obj(bm, name, color)
    return ob


def hull_width(length, beam, y, transom=0.55, bow_curve=1.0):
    t = (y + length / 2) / length
    if t > 0.5:
        wf = math.cos((t - 0.5) / 0.5 * math.pi / 2) ** (0.75 * bow_curve)
    else:
        wf = transom + (1 - transom) * math.sin(max(t, 0) / 0.5 * math.pi / 2) ** 0.6
    return beam / 2 * wf


def spoked_wheel(R=2.3, width=0.35, spokes=12, wood="wood", tyre="iron", hub="wood_dark", axis="X", scythe=None):
    """Wooden spoked wheel centred at the origin, axle along X."""
    P = [torus(R - 0.12, 0.16, color=wood, seg=40, seg2=8, scale=(1, 1, width / 0.32)),
         torus(R, 0.07, color=tyre, seg=44, seg2=6, scale=(1, 1, width / 0.14 * 0.5)),
         lathe([(0.0, -0.45), (0.2, -0.45), (0.28, -0.3), (0.32, 0.0), (0.28, 0.3), (0.2, 0.45), (0.0, 0.45)],
               color=hub, segs=16)]
    for k in range(spokes):
        a = 2 * math.pi * k / spokes
        P.append(tube([(math.cos(a) * 0.25, math.sin(a) * 0.25, 0), (math.cos(a) * (R - 0.15), math.sin(a) * (R - 0.15),
                                                                     0)],
                      [0.075, 0.055], color=wood, segs=8))
    for k in range(spokes):
        a = 2 * math.pi * (k + 0.5) / spokes
        P.append(cyl(0.04, 0.12, loc=(math.cos(a) * R, math.sin(a) * R, width * 0.25), color=tyre, segs=6,
                     rot=(0, 0, 0)))
    if scythe:
        bl = blade([(0.0, -0.12), (1.8, -0.25), (2.6, 0.0), (1.8, 0.12), (0.0, 0.12)], thickness=0.06, color=scythe,
                   spine=0.1, flat=0.4)
        move(bl, rot=(0, 0, 0), loc=(0, 0, 0.5))
        P.append(bl)
    for o in P:
        if axis == "X":
            move(o, rot=(0, 90, 0))
    return P


# ---- generic prop helpers (shared by the mission generators) -------------------------------------
def xf(parts, M):
    for o in parts:
        o.data.transform(M)
    return parts


def rotm(rx=0, ry=0, rz=0):
    from mathutils import Euler
    return Euler([math.radians(a) for a in (rx, ry, rz)], 'XYZ').to_matrix().to_4x4()


def place(parts, loc=(0, 0, 0), rot=(0, 0, 0)):
    return xf(parts, Matrix.Translation(Vector(loc)) @ rotm(*rot))


def ink_patch(loc, size, rot=(0, 0, 0), seed=0):
    p = sphere(size, loc=loc, rot=rot, color="chn_ink_smudge", segs=12, rings=6, scale=(1.0, 0.08, 0.6))
    add_noise(p, size * 0.15, scale=3.0, seed=seed)
    return p


def gear(r, thick=0.3, teeth=16, color="chn_brass_bright", hub="steel_dark", loc=(0, 0, 0), axis="Y", spokes=4):
    """Spur gear centred at loc, axle along `axis`."""
    P = [torus(r * 0.86, r * 0.1, color=color, seg=max(16, teeth * 2), seg2=6, scale=(1, 1, thick / (r * 0.2))),
         cyl(r * 0.2, thick * 1.3, color=hub, segs=12)]
    tw = 2 * math.pi * r / teeth * 0.5
    for k in range(teeth):
        a = 2 * math.pi * k / teeth
        t = box((r * 0.2, tw, thick), loc=(math.cos(a) * r * 0.98, math.sin(a) * r * 0.98, 0), rot=(0, 0, math.degrees(a)),
                color=color)
        t["ak_nobevel"] = True
        P.append(t)
    for k in range(spokes):
        a = 2 * math.pi * k / spokes
        P.append(box((r * 0.7, r * 0.12, thick * 0.6), loc=(math.cos(a) * r * 0.45, math.sin(a) * r * 0.45, 0),
                     rot=(0, 0, math.degrees(a)), color=color))
    if axis == "Y":
        xf(P, rotm(90, 0, 0))
    elif axis == "X":
        xf(P, rotm(0, 90, 0))
    xf(P, Matrix.Translation(Vector(loc)))
    return P


def sword_simple(length=3.6, curve=0.0, color="steel", guard="iron", grip="leather_dark", grip_len=0.9, width=0.16):
    """Generic sword built along +Z with the grip centre at the origin, edge toward -Y."""
    L = length - grip_len
    n = 10
    cv = lambda x: curve * (x / L) ** 2
    edge = [(L * i / n, -width + cv(L * i / n)) for i in range(n)] + [(L, cv(L) + width * 0.3)]
    spine = [(L * i / n, width * 0.8 + cv(L * i / n)) for i in range(n - 1, -1, -1)]
    b = blade(edge + spine, thickness=0.07, color=color, flat=0.4, spine=lambda x: width * 0.6 + cv(x))
    K.move(b, rot=(90, -90, 0), loc=(0, 0, grip_len / 2 + 0.05))
    P = [b, cyl(width * 1.8, 0.06, loc=(0, 0, grip_len / 2), color=guard, segs=16, scale=(0.8, 1.0, 1.0)),
         cyl(0.07, grip_len, color=grip, segs=10), sphere(0.09, loc=(0, 0, -grip_len / 2 - 0.04), color=guard, segs=10,
                                                          rings=6)]
    return P
