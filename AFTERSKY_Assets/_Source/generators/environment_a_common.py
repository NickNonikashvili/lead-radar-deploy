"""Shared helpers + material presets for the environment_a* generators (Graveyard of Trucks, Kindle,
Old Babel, Underway). Imported by environment_a_trucks/kindle/babel/underway.py.
All presets are prefixed `enva_`. Nothing here edits the shared toolkit."""
import sys, os, math, random
ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source"
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, skin_body, smooth, add_noise, subdivide, bend, taper, move, dup, mirror,
                               safe_name)

CAT_TRUCKS = "Environment/Graveyard_of_Trucks"
CAT_KINDLE = "Environment/Kindle"
CAT_BABEL = "Environment/Old_Babel"
CAT_UNDER = "Environment/Underway"

D = K.define_material
# ---------------- vehicle paints (faded, rusting) ----------------
D("enva_cab_red", "painted", "74302a", rust=0.62)
D("enva_cab_blue", "painted", "3a5068", rust=0.58)
D("enva_cab_cream", "painted", "b8ae94", rust=0.55)
D("enva_cab_green", "painted", "4d5a44", rust=0.62)
D("enva_cab_orange", "painted", "9c5a30", rust=0.66)
D("enva_cab_black", "painted", "2c2c2e", rust=0.55)
D("enva_trailer_white", "painted", "b3ae9f", rust=0.45)
D("enva_trailer_grey", "painted", "7d7f7c", rust=0.55)
D("enva_alu", "metal", "999d9e", rough=0.5, rust=0.12)
D("enva_chrome_pit", "metal", "aeb2b5", rough=0.3, rust=0.35)
D("enva_frame", "rust", "3c2a22", rust=0.85)
D("enva_bus_teal", "painted", "4a6b67", rust=0.55)
D("enva_bus_cream", "painted", "c4b897", rust=0.45)
D("enva_bus_yellow", "painted", "a8852f", rust=0.6)
D("enva_train_maroon", "painted", "5a2a25", rust=0.6)
D("enva_train_green", "painted", "3d4f45", rust=0.6)
D("enva_boxcar", "painted", "6a3424", rust=0.72)
D("enva_tanker", "painted", "8d8c86", rust=0.6)
D("enva_cont_blue", "painted", "34506a", rust=0.6)
D("enva_cont_orange", "painted", "9a4f2b", rust=0.65)
D("enva_cont_green", "painted", "4a5a44", rust=0.62)
D("enva_cont_grey", "painted", "86857e", rust=0.55)
D("enva_metro_silver", "metal", "8e9497", rough=0.45, rust=0.2)
D("enva_metro_band", "painted", "8a6b2e", rust=0.5)
# ---------------- interiors ----------------
D("enva_vinyl", "leather", "3a2c25")
D("enva_foam", "fabric", "857a5e", coarse=1.0, weave=0.1)
D("enva_dash", "plastic", "302e2c", rough=0.6)
D("enva_trim", "plastic", "5a5650", rough=0.65)
D("enva_gauge", "plastic", "c2bca8", rough=0.35)
D("enva_seat_cloth", "fabric", "4a4640")
D("enva_seat_blue", "fabric", "37465a")
# ---------------- glass ----------------
D("enva_glass", "glass", "41575b")
D("enva_glass_grime", "glass", "5f6658", rough=0.3)
D("enva_crack", "ash", "e9ecea")
D("enva_lens_amber", "glass", "8a5a2a")
D("enva_lens_red", "glass", "6a2420")
# ---------------- town / scrap ----------------
D("enva_cast_iron", "metal", "2a2c2e", rough=0.6, rust=0.22)
D("enva_brass_old", "metal", "8a6f38", rough=0.45, tarnish=0.6)
D("enva_galv", "metal", "8a8f92", rough=0.55, rust=0.38)
D("enva_galv_rusty", "metal", "7d8083", rough=0.6, rust=0.62)
D("enva_plank", "wood", "6b5843", weathered=0.6)
D("enva_plank_dark", "wood", "4a3a2c", weathered=0.4)
D("enva_plywood", "wood", "8a7558", weathered=0.45)
D("enva_brick", "stone", "6a4235")
D("enva_brick_dark", "stone", "4b3129")
D("enva_cloth_red", "fabric", "74403a")
D("enva_canvas", "fabric", "857b63", coarse=0.6, weave=0.08)
D("enva_tarp_green", "fabric", "4a5640", rough=0.6, weave=0.06)
D("enva_rope", "fabric", "8a7652", coarse=1.0, weave=0.04)
D("enva_sign_white", "painted", "b9b4a6", rust=0.5)
D("enva_sign_red", "painted", "8a3229", rust=0.5)
D("enva_sign_blue", "painted", "34506a", rust=0.5)
D("enva_sign_green", "painted", "3c5642", rust=0.5)
D("enva_sign_yellow", "painted", "a88a30", rust=0.55)
# ---------------- city / metro ----------------
D("enva_concrete", "concrete", "817f78")
D("enva_concrete_old", "concrete", "6e6c66")
D("enva_concrete_wet", "concrete", "55574f")
D("enva_cladding", "stone", "938d80")
D("enva_mullion", "metal", "4a4e51", rough=0.5, rust=0.25)
D("enva_glass_tower", "glass", "34474d")
D("enva_algae", "plant", "3e4a2e")
D("enva_barnacle", "bone", "aaa290")
D("enva_tile_cream", "enamel", "c4bca5")
D("enva_tile_green", "enamel", "4f6a5c")
D("enva_tile_dark", "enamel", "2f3a3a")
D("enva_ballast", "stone", "5d5a55")
D("enva_sleeper", "wood", "3e3227", weathered=0.7)
D("enva_rail", "metal", "5d5550", rough=0.45, rust=0.55)
D("enva_hazard", "painted", "a88a30", rust=0.45)
D("enva_ash", "ash", "67635d")
D("enva_moss", "plant", "3d4a30")

# ------------------------------------------------------------------------------------------------
# geometry helpers
# ------------------------------------------------------------------------------------------------


def nob(ob):
    """Disable the automatic export bevel on this object (saves triangles on small/complex parts)."""
    ob["ak_nobevel"] = True
    return ob


def bx(size, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", b=0.03, seg=1, taper=None, name="bx"):
    """Box with a cheap explicit chamfer (one segment) instead of the 2-segment auto bevel.
    b=0 -> plain 12-triangle box (tiny details)."""
    if b <= 0:
        return nob(box(size, loc=loc, rot=rot, color=color, bevel=0.0, taper=taper, name=name))
    return box(size, loc=loc, rot=rot, color=color, bevel=b, segments=seg, taper=taper, name=name)


def cy(r, h, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", segs=12, r_top=None, bev=True, name="cy"):
    o = cyl(r, h, loc=loc, rot=rot, color=color, segs=segs, r_top=r_top, name=name)
    if not bev:
        nob(o)
    return o


def xf(parts, loc=(0, 0, 0), rot=(0, 0, 0), scale=None):
    """Bake a transform into many parts (rotate about world origin, then translate)."""
    for p in parts:
        if p is not None:
            K.move(p, loc=loc, rot=rot, scale=scale)
    return parts


def mesh(verts, faces, color, name="mesh", hard=True):
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts]
    for f in faces:
        try:
            bm.faces.new([vs[i] for i in f])
        except ValueError:
            pass
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=hard)


def sweep(profile, path, color, side=None, closed=True, caps=True, scales=None, name="sweep", hard=True):
    """Sweep a closed 2-D profile [(u, v)] along a 3-D path. u runs along `side` (default: tangent x Z,
    i.e. horizontal), v along side x tangent (up for horizontal paths). scales: per-point profile scale."""
    P = [Vector(p) for p in path]
    n = len(P)
    bm = bmesh.new()
    rings = []
    for i in range(n):
        if i == 0:
            t = P[1] - P[0]
        elif i == n - 1:
            t = P[-1] - P[-2]
        else:
            t = (P[i + 1] - P[i]).normalized() + (P[i] - P[i - 1]).normalized()
        t.normalize()
        if side is None:
            s = t.cross(Vector((0, 0, 1)))
            if s.length < 1e-6:
                s = Vector((1, 0, 0))
        else:
            s = Vector(side)
            s = s - t * s.dot(t)
        s.normalize()
        up = s.cross(t).normalized()
        sc = scales[i] if scales else 1.0
        su, sv = (sc, sc) if isinstance(sc, (int, float)) else sc
        rings.append([bm.verts.new(P[i] + s * (u * su) + up * (v * sv)) for (u, v) in profile])
    m = len(profile)
    for a, b in zip(rings[:-1], rings[1:]):
        for k in range(m if closed else m - 1):
            k2 = (k + 1) % m
            bm.faces.new((a[k], a[k2], b[k2], b[k]))
    if caps and closed:
        bm.faces.new(list(reversed(rings[0])))
        bm.faces.new(rings[-1])
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=hard)


def revolve(profile, color, segs=24, loc=(0, 0, 0), rot=(0, 0, 0), name="rev", hard=False, mod=None):
    """Revolve a CLOSED profile [(r, z)] around local Z (torus-like solid, e.g. tyres, rings).
    mod(k, j, r, z) -> r' lets the caller modulate the radius (tread blocks, flutes)."""
    bm = bmesh.new()
    rings = []
    for j, (r, z) in enumerate(profile):
        ring = []
        for k in range(segs):
            a = 2 * math.pi * k / segs
            rr = mod(k, j, r, z) if mod else r
            ring.append(bm.verts.new((math.cos(a) * rr, math.sin(a) * rr, z)))
        rings.append(ring)
    m = len(rings)
    for j in range(m):
        a, b = rings[j], rings[(j + 1) % m]
        for k in range(segs):
            bm.faces.new((a[k], a[(k + 1) % segs], b[(k + 1) % segs], b[k]))
    return K._finish(bm, name, color, loc, rot, hard=hard)


def arc_pts(c, R, a0, a1, n, plane="XY", z=0.0):
    """Points on an arc (degrees). plane XY: (cx + R cos, cy + R sin, z). plane YZ: (x=z, cy + R cos, cz + R sin)."""
    out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        if plane == "XY":
            out.append((c[0] + R * math.cos(a), c[1] + R * math.sin(a), z))
        elif plane == "YZ":
            out.append((z, c[0] + R * math.cos(a), c[1] + R * math.sin(a)))
        else:  # XZ
            out.append((c[0] + R * math.cos(a), z, c[1] + R * math.sin(a)))
    return out


def corrugated(w, h, color, pitch=0.85, depth=0.16, thick=0.05, loc=(0, 0, 0), rot=(0, 0, 0), name="corr"):
    """Corrugated sheet: w along X, h along Z (ridges run along Z), relief toward -Y. Centered at loc."""
    n = max(2, int(round(w / pitch)))
    q = w / n
    pts = []
    for i in range(n):
        x0 = -w / 2 + i * q
        pts += [(x0, 0.0), (x0 + q * 0.18, -depth), (x0 + q * 0.5, -depth), (x0 + q * 0.68, 0.0)]
    pts.append((w / 2, 0.0))
    back = [(x, y + thick) for (x, y) in reversed(pts)]
    ob = slab(pts + back, thickness=h, color=color, name=name)
    K.move(ob, loc=(0, depth / 2, 0))
    K.move(ob, rot=rot, loc=loc)
    return nob(ob)


def tiles(w, h, tw, th, color, loc=(0, 0, 0), rot=(0, 0, 0), gap=0.05, depth=0.06, missing=0.0, seed=0,
          stagger=False, chip=0.02, name="tiles"):
    """Grid of separate bevelled tiles in the XZ plane, faces toward -Y, back at y=0. Missing tiles leave
    gaps (show what is behind). Returns one object."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    nx, nz = max(1, int(round(w / tw))), max(1, int(round(h / th)))
    tw, th = w / nx, h / nz
    for j in range(nz):
        off = (tw / 2 if (stagger and j % 2) else 0.0)
        for i in range(nx + (1 if off else 0)):
            if rnd.random() < missing:
                continue
            x0 = -w / 2 + i * tw - off + gap / 2
            x1 = x0 + tw - gap
            x0, x1 = max(x0, -w / 2), min(x1, w / 2)
            if x1 - x0 < 0.1:
                continue
            z0 = -h / 2 + j * th + gap / 2
            z1 = z0 + th - gap
            dz = rnd.uniform(-1, 1) * 0.008
            d = depth + dz
            c = chip
            b = [bm.verts.new(v) for v in ((x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1))]
            f = [bm.verts.new(v) for v in ((x0 + c, -d, z0 + c), (x1 - c, -d, z0 + c), (x1 - c, -d, z1 - c),
                                           (x0 + c, -d, z1 - c))]
            bm.faces.new((f[0], f[1], f[2], f[3]))
            for k in range(4):
                k2 = (k + 1) % 4
                bm.faces.new((b[k], b[k2], f[k2], f[k]))
    ob = K._finish(bm, name, color, loc, rot, recalc=False, hard=False)
    return nob(ob)


def wheel(loc, r=1.75, w=1.05, side=1, detail=2, flat=0.0, tire="rubber", rim="rust", segs=22, hub_color=None):
    """Truck wheel, axis along X. side=+1: outer face toward +X. detail 0 = tyre + plain dark disc (inner
    duals), 1 = dished rim + hub + lug nuts, 2 = adds hand holes. flat>0 squashes the bottom (flat tyre)."""
    parts = []
    hw = w / 2
    prof = [(r * 0.64, -hw * 0.86), (r * 0.88, -hw), (r, -hw * 0.62), (r, hw * 0.62), (r * 0.88, hw),
            (r * 0.64, hw * 0.86), (r * 0.62, 0.0)]
    if detail == 0:
        prof = [(r * 0.66, -hw), (r, -hw * 0.75), (r, hw * 0.75), (r * 0.66, hw)]
    sg = segs if detail else max(14, segs - 6)

    def tread(k, j, rr, z):
        if ((j in (2, 3) and detail) or (j in (1, 2) and not detail)) and k % 2 == 0:
            return rr - 0.06
        return rr
    t = revolve(prof, tire, segs=sg, mod=tread, name="tyre")
    rimr = r * 0.64
    parts.append(t)
    if detail == 0:
        parts.append(nob(cyl(rimr * 1.01, hw * 1.3, color="soot", segs=sg, name="rimdisc")))
    else:
        rp = [(rimr * 0.3, hw * 0.42), (rimr * 0.5, hw * 0.22), (rimr * 0.92, hw * 0.28), (rimr * 1.02, hw * 0.75),
              (rimr * 1.02, -hw * 0.7), (0.0, -hw * 0.7)]
        parts.append(nob(lathe(rp, color=rim, segs=segs, name="rim")))
        parts.append(nob(cyl(rimr * 0.31, hw * 0.4, loc=(0, 0, hw * 0.5), color=hub_color or "steel_dark", segs=10, name="hub")))
    if detail >= 2:
        for i in range(6):
            a = 2 * math.pi * (i + 0.5) / 6
            parts.append(nob(cyl(0.055, 0.12, loc=(math.cos(a) * rimr * 0.4, math.sin(a) * rimr * 0.4, hw * 0.48),
                                 color="steel", segs=6, name="lug")))
    if detail >= 2:
        for i in range(5):
            a = 2 * math.pi * i / 5
            parts.append(nob(cyl(rimr * 0.12, 0.05, loc=(math.cos(a) * rimr * 0.68, math.sin(a) * rimr * 0.68,
                                                          hw * 0.27), color="soot", segs=8, name="hole")))
    ry = 90 if side > 0 else -90
    xf(parts, rot=(0, ry, 0), loc=loc)
    if flat > 0:
        zb = loc[2] - r * (1 - flat)
        for v in t.data.vertices:
            if v.co.z < zb:
                v.co.z = zb + (v.co.z - zb) * 0.15
                v.co.x = loc[0] + (v.co.x - loc[0]) * 1.12
        t.data.update()
    return parts


def ash_drift(loc, size=(2, 1.5, 0.4), seed=0, color="enva_ash", rot=0.0):
    """Low, irregular drift of ash/dust resting on a surface (base at loc z): a main lump plus 2-3 smaller
    satellite lumps so the outline is ragged rather than a clean oval."""
    rnd = random.Random(seed)
    parts = []
    for i in range(3):
        f = 1.0 if i == 0 else rnd.uniform(0.35, 0.55)
        o = rock(1.0, color=color, seed=seed * 7 + i, subdiv=2, jitter=0.5, flat_bottom=True)
        K.move(o, loc=(0, 0, 0.3))
        K.move(o, scale=(size[0] / 2 * f, size[1] / 2 * f * rnd.uniform(0.7, 1.1), size[2] / 1.4 * (f ** 0.5)))
        off = (0, 0) if i == 0 else (rnd.uniform(-0.5, 0.5) * size[0], rnd.uniform(-0.5, 0.5) * size[1])
        K.move(o, loc=(off[0], off[1], -0.02))
        parts.append(o)
    me_objs = parts
    import bmesh as _bm
    bm = _bm.new()
    for o in me_objs:
        bm.from_mesh(o.data)
    for o in me_objs[1:]:
        K.delete(o)
    bm.to_mesh(me_objs[0].data)
    bm.free()
    o = me_objs[0]
    K.move(o, rot=(0, 0, rot), loc=loc)
    o["ak_hard"] = False
    return o


def moss(loc, size=(1.5, 1.2, 0.15), seed=0, rot=(0, 0, 0), color="enva_moss"):
    o = rock(1.0, color=color, seed=seed + 50, subdiv=2, jitter=0.5, flat_bottom=True)
    K.move(o, loc=(0, 0, 0.3))
    K.move(o, scale=(size[0] / 2, size[1] / 2, size[2] / 1.3))
    K.move(o, rot=rot, loc=loc)
    return o


def rivet_row(p0, p1, n, axis="Y", r=0.05, h=0.08, color="steel_dark", segs=6):
    """n rivets between p0 and p1; axis = direction the rivet head faces (X/Y/Z, sign via h)."""
    rot = {"X": (0, 90, 0), "Y": (90, 0, 0), "Z": (0, 0, 0)}[axis]
    out = []
    for i in range(n):
        t = i / max(n - 1, 1)
        p = [a + (b - a) * t for a, b in zip(p0, p1)]
        out.append(nob(cyl(r, h, loc=p, rot=rot, color=color, segs=segs)))
    return out


def crack_web(center, w, h, color="enva_crack", rays=11, rings=4, seed=0, plane="XZ", y=0.0, thick=0.026,
              rmax=None):
    """Spiderweb crack lines on a pane. plane XZ: the pane lies at y (normal Y); center=(x, z).
    Returns tubes (radial cracks + concentric rings) clipped to the pane rectangle [-w/2,w/2]x[-h/2,h/2]
    around the pane centre (0,0) in pane coordinates; center is in pane coordinates too."""
    rnd = random.Random(seed)
    cx, cz = center
    out = []
    rmax = rmax or max(w, h) * 1.2
    angs = sorted(rnd.uniform(0, 360) for _ in range(rays))

    def clip(x, z):
        return max(-w / 2 + 0.03, min(w / 2 - 0.03, x)), max(-h / 2 + 0.03, min(h / 2 - 0.03, z))

    def P(x, z):
        return (x, y, z) if plane == "XZ" else (y, x, z)
    ring_r = [rmax * (0.06 + 0.11 * i + 0.05 * i * i) for i in range(rings)]
    for a in angs:
        pts = []
        L = rmax * rnd.uniform(0.6, 1.0)
        aa = math.radians(a)
        for s in range(7):
            d = L * s / 6
            aa += math.radians(rnd.uniform(-9, 9))
            x, z = cx + math.cos(aa) * d, cz + math.sin(aa) * d
            xc, zc = clip(x, z)
            pts.append(P(xc, zc))
            if (xc, zc) != (x, z):
                break
        if len(pts) >= 2:
            out.append(nob(tube(pts, radius=[thick] * len(pts), color=color, segs=4)))
    for rr in ring_r:
        pts = []
        for k in range(len(angs) + 1):
            a = math.radians(angs[k % len(angs)])
            r2 = rr * rnd.uniform(0.8, 1.2)
            x, z = clip(cx + math.cos(a) * r2, cz + math.sin(a) * r2)
            pts.append(P(x, z))
        out.append(nob(tube(pts, radius=[thick * 0.85] * len(pts), color=color, segs=4)))
    out.append(nob(ico(0.12, loc=P(cx, cz), color=color, subdiv=1, scale=(1, 0.35, 1) if plane == "XZ" else (0.35, 1, 1))))
    return out


def shards(x0, x1, z0, z1, y, color="enva_glass", n=4, seed=0, thick=0.04, plane="XZ"):
    """Jagged broken-glass shards still stuck in a window frame (pane in plane XZ at y)."""
    rnd = random.Random(seed)
    out = []
    edges = ["b", "t", "l", "r"]
    for i in range(n):
        e = edges[rnd.randrange(4)] if i >= 2 else ("b" if i == 0 else edges[rnd.randrange(4)])
        if e in ("b", "t"):
            zb = z0 if e == "b" else z1
            sgn = 1 if e == "b" else -1
            xa = rnd.uniform(x0, x1 - 0.4)
            xb = min(x1, xa + rnd.uniform(0.4, (x1 - x0) * 0.5))
            tip = (rnd.uniform(xa, xb), zb + sgn * rnd.uniform(0.3, (z1 - z0) * 0.45))
            pts = [(xa, zb), (xb, zb), tip]
        else:
            xb_ = x0 if e == "l" else x1
            sgn = 1 if e == "l" else -1
            za = rnd.uniform(z0, z1 - 0.4)
            zb2 = min(z1, za + rnd.uniform(0.4, (z1 - z0) * 0.5))
            tip = (xb_ + sgn * rnd.uniform(0.3, (x1 - x0) * 0.4), rnd.uniform(za, zb2))
            pts = [(xb_, za), tip, (xb_, zb2)]
        # slab outline is XY; rotate to XZ
        o = slab(pts, thickness=thick, color=color, name="shard")
        K.move(o, rot=(90, 0, 0))
        K.move(o, loc=(0, y, 0))
        if plane == "YZ":
            K.move(o, rot=(0, 0, 90))
        out.append(nob(o))
    return out


def chain(p0, p1, sag=0.5, links=None, r=0.09, color="steel_dark"):
    """Hanging chain from p0 to p1 made of alternating torus links."""
    a, b = Vector(p0), Vector(p1)
    L = (b - a).length
    n = links or max(3, int(L / (r * 4.2)))
    out = []
    for i in range(n):
        t = (i + 0.5) / n
        p = a.lerp(b, t)
        p.z -= sag * 4 * t * (1 - t)
        t2 = (i + 1.5) / n
        q = a.lerp(b, min(t2, 1.0))
        q.z -= sag * 4 * min(t2, 1) * (1 - min(t2, 1))
        d = (q - p).normalized() if (q - p).length > 1e-6 else (b - a).normalized()
        yaw = math.degrees(math.atan2(d.y, d.x))
        pitch = -math.degrees(math.asin(max(-1, min(1, d.z))))
        o = torus(r * 1.6, r * 0.38, color=color, seg=10, seg2=5, scale=(1.4, 1, 1))
        K.move(o, rot=(90 if i % 2 else 0, 0, 0))
        K.move(o, rot=(0, pitch, yaw), loc=tuple(p))
        out.append(o)
    return out


def catenary(p0, p1, sag, n=16):
    a, b = Vector(p0), Vector(p1)
    pts = []
    for i in range(n + 1):
        t = i / n
        p = a.lerp(b, t)
        p.z -= sag * 4 * t * (1 - t)
        pts.append(tuple(p))
    return pts


def plank_wall(w, h, color, loc=(0, 0, 0), rot=(0, 0, 0), pw=0.9, thick=0.15, seed=0, gaps=0.04, ragged=0.0,
               horizontal=False):
    """Wall of individual planks in the XZ plane (faces -Y). Vertical boards by default."""
    rnd = random.Random(seed)
    out = []
    if not horizontal:
        n = max(1, int(round(w / pw)))
        q = w / n
        for i in range(n):
            hh = h - rnd.uniform(0, ragged)
            o = bx((q - gaps, thick, hh), loc=(-w / 2 + (i + 0.5) * q, rnd.uniform(-0.03, 0.03), -h / 2 + hh / 2),
                   rot=(0, rnd.uniform(-0.8, 0.8), 0), color=color, b=0.025)
            out.append(o)
    else:
        n = max(1, int(round(h / pw)))
        q = h / n
        for i in range(n):
            ww = w - rnd.uniform(0, ragged)
            o = bx((ww, thick, q - gaps), loc=(rnd.uniform(-ragged, ragged) * 0.3, rnd.uniform(-0.03, 0.03),
                                               -h / 2 + (i + 0.5) * q),
                   rot=(rnd.uniform(-0.6, 0.6), 0, 0), color=color, b=0.025)
            out.append(o)
    return xf(out, rot=rot, loc=loc)


def window_frame(w, h, color, depth=0.3, bar=0.18, loc=(0, 0, 0), rot=(0, 0, 0), mullions=0, transoms=0):
    """Rectangular frame in the XZ plane (centered)."""
    out = [bx((w, depth, bar), loc=(0, 0, h / 2 - bar / 2), color=color),
           bx((w, depth, bar), loc=(0, 0, -h / 2 + bar / 2), color=color),
           bx((bar, depth, h - 2 * bar), loc=(-w / 2 + bar / 2, 0, 0), color=color),
           bx((bar, depth, h - 2 * bar), loc=(w / 2 - bar / 2, 0, 0), color=color)]
    for i in range(mullions):
        x = -w / 2 + w * (i + 1) / (mullions + 1)
        out.append(bx((bar * 0.7, depth * 0.9, h - 2 * bar), loc=(x, 0, 0), color=color))
    for i in range(transoms):
        z = -h / 2 + h * (i + 1) / (transoms + 1)
        out.append(bx((w - 2 * bar, depth * 0.9, bar * 0.7), loc=(0, 0, z), color=color))
    return xf(out, rot=rot, loc=loc)


def rebar(p0, dirn, length, seed=0, r=0.06, color="rust_dark", kink=0.3):
    """Bent rebar sticking out of broken concrete."""
    rnd = random.Random(seed)
    d = Vector(dirn).normalized()
    side = d.orthogonal().normalized()
    pts = [Vector(p0)]
    for i in range(1, 4):
        q = Vector(p0) + d * (length * i / 3) + side * (rnd.uniform(-kink, kink) * i / 3) + Vector((0, 0, -kink * 0.6 * (i / 3) ** 2))
        pts.append(q)
    return nob(tube([tuple(p) for p in pts], radius=r, color=color, segs=5, smooth=2))


def tri_count(parts):
    return sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in parts if o is not None)


def report(parts, name, top=0):
    print(f"[AK] {name}: pre-export ~{tri_count(parts)} tris over {len(parts)} parts")
    if top or os.environ.get("ENVA_TOP"):
        agg = {}
        for o in parts:
            if o is None:
                continue
            k = o.name.split(".")[0]
            agg[k] = agg.get(k, 0) + tri_count([o])
        for k, v in sorted(agg.items(), key=lambda kv: -kv[1])[:top or 12]:
            print(f"[AK]    {k}: {v}")


def mirror_parts(parts, axis="X"):
    """Mirrored copies of parts; the originals are deleted from the scene (they would show in previews)."""
    out = [K.mirror(o, axis) for o in parts]
    for o in parts:
        K.delete(o)
    return out


def cleanup_scene(keep):
    """Delete any mesh objects in the scene that are not in keep (stray helpers)."""
    ks = set(o.name for o in keep if o is not None)
    for o in list(bpy.context.scene.objects):
        if o.type == 'MESH' and o.name not in ks:
            K.delete(o)


DEBUG_DIR = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/enva_debug"


def origin_of(parts):
    mn, mx = K.bounds([o for o in parts if o is not None])
    return Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))


def debug_view(name, cam, target, lens=24, res=512, org=None):
    """Extra render of the exported scene from a custom camera (only when ENVA_DEBUG is set).
    cam/target are in build coordinates; org = origin_of(parts) computed before export."""
    if not os.environ.get("ENVA_DEBUG"):
        return
    if org is not None:
        cam = Vector(cam) - org
        target = Vector(target) - org
    scn = bpy.context.scene
    cd = bpy.data.cameras.new("DbgCam")
    cd.lens = lens
    cd.clip_start = 0.05
    cd.clip_end = 500
    co = bpy.data.objects.new("DbgCam", cd)
    scn.collection.objects.link(co)
    co.location = Vector(cam)
    co.rotation_euler = (Vector(target) - Vector(cam)).to_track_quat('-Z', 'Y').to_euler()
    scn.camera = co
    lights = []
    for nm, energy, rot in (("Key", 3.2, (50, 10, 35)), ("Rim", 2.0, (-60, 0, 200))):
        ld = bpy.data.lights.new(nm, 'SUN')
        ld.energy = energy
        lo = bpy.data.objects.new(nm, ld)
        lo.rotation_euler = [math.radians(a) for a in rot]
        scn.collection.objects.link(lo)
        lights.append(lo)
    os.makedirs(DEBUG_DIR, exist_ok=True)
    scn.render.resolution_x = res
    scn.render.resolution_y = res
    scn.render.filepath = os.path.join(DEBUG_DIR, name + ".png")
    bpy.ops.render.render(write_still=True)
    for lo in lights:
        bpy.data.objects.remove(lo, do_unlink=True)
    bpy.data.objects.remove(co, do_unlink=True)


def fluted(r0, r1, z0, z1, color, flutes=12, depth=0.06, per=4, loc=(0, 0, 0), rings=2, name="fluted"):
    """Closed fluted column shaft (radius r0 at z0 -> r1 at z1) with concave flutes."""
    bm = bmesh.new()
    N = flutes * per
    levels = []
    for li in range(rings):
        t = li / (rings - 1)
        z = z0 + (z1 - z0) * t
        r = r0 + (r1 - r0) * t
        ring = []
        for k in range(N):
            a = 2 * math.pi * k / N
            f = 0.5 - 0.5 * math.cos(2 * math.pi * (k % per) / per)
            rr = r - depth * f
            ring.append(bm.verts.new((math.cos(a) * rr, math.sin(a) * rr, z)))
        levels.append(ring)
    for a, b in zip(levels[:-1], levels[1:]):
        for k in range(N):
            bm.faces.new((a[k], a[(k + 1) % N], b[(k + 1) % N], b[k]))
    bm.faces.new(list(reversed(levels[0])))
    bm.faces.new(levels[-1])
    return nob(K._finish(bm, name, color, loc, (0, 0, 0), hard=False))


def star_outline(ro, ri, n=5, rot=90.0):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + 180.0 * i / n)
        r = ro if i % 2 == 0 else ri
        pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


def hanging_strip(top, length, width, color, seed=0, sway=0.15, thick=0.02):
    """Thin cloth/paper strip hanging straight down from `top` (a ribbon, a tag)."""
    rnd = random.Random(seed)
    ph = rnd.uniform(0, 6)
    s = sheet(width, length, nx=2, ny=6, thickness=thick, color=color,
              shape=lambda u, v: (sway * v * math.sin(ph + v * 3), 0.1 * v * v * math.cos(ph), 0))
    return xf([s], rot=(0, 0, rnd.uniform(0, 180)), loc=top)[0]


def ibeam(x, y, z0, z1, color="enva_frame", w=0.7):
    h = z1 - z0
    return [bx((w, 0.12, h), loc=(x, y - w / 2 + 0.06, z0 + h / 2), color=color, b=0.01),
            bx((w, 0.12, h), loc=(x, y + w / 2 - 0.06, z0 + h / 2), color=color, b=0.01),
            bx((0.1, w, h), loc=(x, y, z0 + h / 2), color=color, b=0.01)]


def portal_wall(w, h, holes, thick=1.0, color="enva_concrete", segs=24, y=0.0, name="portal"):
    """Rectangular wall in the XZ plane (x in [-w/2,w/2], z in [0,h]) with circular holes [(cx, cz, r)], thickness
    along Y centred on y. Built as one closed mesh: each hole is bridged to its own vertical strip of the wall."""
    holes = sorted(holes)
    bm = bmesh.new()
    edges_x = [-w / 2]
    for i in range(len(holes) - 1):
        edges_x.append((holes[i][0] + holes[i + 1][0]) / 2)
    edges_x.append(w / 2)
    hy = thick / 2
    for i, (cx, cz, r) in enumerate(holes):
        x0, x1 = edges_x[i], edges_x[i + 1]
        front, back = [], []
        for k in range(segs):
            a = 2 * math.pi * k / segs
            px, pz = cx + math.cos(a) * r, cz + math.sin(a) * r
            dx, dz = math.cos(a), math.sin(a)
            tx = ((x1 if dx > 0 else x0) - cx) / dx if abs(dx) > 1e-6 else 1e9
            tz = ((h if dz > 0 else 0.0) - cz) / dz if abs(dz) > 1e-6 else 1e9
            t = min(tx, tz)
            ox, oz = cx + dx * t, cz + dz * t
            front.append((bm.verts.new((px, y - hy, pz)), bm.verts.new((ox, y - hy, oz))))
            back.append((bm.verts.new((px, y + hy, pz)), bm.verts.new((ox, y + hy, oz))))
        # corners of the strip so the outer boundary is a true rectangle
        for k in range(segs):
            k2 = (k + 1) % segs
            bm.faces.new((front[k][0], front[k][1], front[k2][1], front[k2][0]))
            bm.faces.new((back[k2][0], back[k2][1], back[k][1], back[k][0]))
            bm.faces.new((front[k2][0], back[k2][0], back[k][0], front[k][0]))
            bm.faces.new((front[k][1], back[k][1], back[k2][1], front[k2][1]))
        # fill the four rectangle corners missed by the radial projection
        for (qx, qz) in ((x0, 0.0), (x1, 0.0), (x1, h), (x0, h)):
            best = min(range(segs), key=lambda k: (front[k][1].co.x - qx) ** 2 + (front[k][1].co.z - qz) ** 2)
            front[best][1].co.x, front[best][1].co.z = qx, qz
            back[best][1].co.x, back[best][1].co.z = qx, qz
    ob = K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=False)
    return nob(ob)


def ash_on(parts_out, specs):
    for i, (loc, size, rot) in enumerate(specs):
        parts_out.append(ash_drift(loc, size, seed=i + 3, rot=rot))


# ---- vehicle / rail builders shared by the trucks, kindle and underway generators ----
def side_mirror(x_mount, y, z, sx):
    p = [nob(tube([(x_mount, y, z - 0.7), (x_mount + sx * 1.0, y - 0.15, z - 0.6)], radius=0.06, color="steel", segs=6)),
         nob(tube([(x_mount, y, z + 0.7), (x_mount + sx * 1.0, y - 0.15, z + 0.6)], radius=0.06, color="steel", segs=6)),
         bx((0.85, 0.22, 1.9), loc=(x_mount + sx * 1.3, y - 0.15, z), color="enva_cab_black", b=0.06),
         bx((0.72, 0.04, 1.72), loc=(x_mount + sx * 1.3, y - 0.03, z), color="mirror", b=0.01)]
    return p


def crushed_car(size=(14.0, 6.5, 4.2), paint="enva_cab_blue", seed=0):
    """A car flattened by a crusher: crumpled layers (floor pan, door band, squashed seats, roof skin) with
    pinched glass, a flattened wheel in its arch, bumpers, a lamp, torn flaps. Base on z=0, long axis X."""
    rnd = random.Random(seed)
    L, W, H = size
    p = []
    layers = [(0.0, 0.2, "enva_frame"), (0.2, 0.32, paint), (0.52, 0.16, "enva_seat_cloth"), (0.68, 0.32, paint)]
    for i, (z0, f, col) in enumerate(layers):
        h = H * f
        b = box((L * rnd.uniform(0.9, 1.0), W * rnd.uniform(0.88, 1.0), h), loc=(rnd.uniform(-0.3, 0.3), rnd.uniform(-0.2, 0.2), H * z0 + h / 2),
                rot=(rnd.uniform(-2, 2), rnd.uniform(-2, 2), rnd.uniform(-2.5, 2.5)), color=col, bevel=0.0)
        subdivide(b, cuts=6)
        add_noise(b, amount=0.32, scale=0.45, seed=seed + i)
        add_noise(b, amount=0.08, scale=2.2, seed=seed + 10 + i)
        p.append(nob(b))
    for sy in (-1, 1):                                          # pinched window strip
        for i in range(4):
            x = -L * 0.32 + i * L * 0.2 + rnd.uniform(-0.3, 0.3)
            p.append(bx((L * 0.16, 0.08, H * 0.1), loc=(x, sy * (W / 2 - 0.05), H * 0.6), rot=(rnd.uniform(-6, 6), 0, 0), color="enva_glass", b=0))
            p.append(bx((0.25, 0.15, H * 0.16), loc=(x - L * 0.1, sy * (W / 2 - 0.02), H * 0.6), rot=(0, rnd.uniform(-50, 50), 0), color=paint, b=0.02))
        p.append(bx((0.06, 0.1, H * 0.25), loc=(rnd.uniform(-1, 1), sy * (W / 2 + 0.02), H * 0.36), color="soot", b=0))
    w1 = wheel((0, 0, 0), r=1.25, w=0.7, side=-1, detail=1, rim="enva_chrome_pit", segs=18)
    xf(w1, scale=(1, 1, 0.6), loc=(L * 0.3, -W / 2 + 0.05, H * 0.33))
    w2 = wheel((0, 0, 0), r=1.25, w=0.7, side=-1, detail=0, segs=16)
    xf(w2, scale=(1, 1, 0.6), loc=(-L * 0.3, -W / 2 + 0.05, H * 0.3))
    p += w1 + w2
    p.append(box((0.8, W * 0.95, 0.7), loc=(-L / 2 - 0.2, 0, H * 0.3), rot=(0, 8, 0), color="enva_chrome_pit", bevel=0.12, segments=2))
    p.append(box((0.6, W * 0.9, 0.6), loc=(L / 2 + 0.15, 0, H * 0.38), rot=(0, -12, 3), color="steel_dark", bevel=0.1, segments=2))
    for sy in (-1, 1):
        p.append(bx((0.2, 1.1, 0.45), loc=(-L / 2 - 0.05, sy * (W / 2 - 1.0), H * 0.48), rot=(0, 10, 0), color="enva_glass_grime", b=0.02))
    p.append(bx((0.1, 1.6, 0.55), loc=(-L / 2 - 0.65, 0, H * 0.3), rot=(0, 8, 0), color="enva_sign_white", b=0.02))
    for i in range(3):                                          # torn sheet-metal flaps
        fl = sheet(rnd.uniform(1.2, 2.2), rnd.uniform(0.8, 1.5), nx=4, ny=4, thickness=0.04, color=paint,
                   shape=lambda u, v, k=i: (0, 0.5 * v * v + 0.2 * math.sin(u * 4 + k), 0))
        xf([fl], rot=(rnd.uniform(-30, 30), 0, 180 if i % 2 else 0), loc=(rnd.uniform(-L / 3, L / 3), (W / 2 if i % 2 == 0 else -W / 2), H * rnd.uniform(0.55, 0.95)))
        p.append(fl)
    p.append(nob(tube([(-L / 2 + 0.5, W / 2 - 0.5, H * 0.15), (-L / 2 - 0.8, W / 2 - 0.2, H * 0.1), (-L / 2 - 1.4, W / 2 + 0.3, H * 0.25)],
                      radius=0.12, color="rust", segs=6)))
    return p


def rail_wheelset(y, gauge=4.7, r=1.1):
    out = [cy(0.18, gauge + 0.8, loc=(0, y, r), rot=(0, 90, 0), color="steel_dark", segs=8, bev=False)]
    for sx in (-1, 1):
        out.append(nob(lathe([(0.0, -0.22), (r * 1.12, -0.22), (r * 1.12, -0.12), (r, -0.08), (r * 0.96, 0.2), (0.3, 0.22), (0.0, 0.28)],
                             loc=(sx * gauge / 2, y, r), rot=(0, sx * 90, 0), color="enva_rail", segs=18)))
    return out


def bogie(yc, wb=5.6, gauge=4.7, r=1.1, color="enva_frame"):
    p = []
    for y in (yc - wb / 2, yc + wb / 2):
        p += rail_wheelset(y, gauge, r)
    for sx in (-1, 1):
        x = sx * (gauge / 2 + 0.45)
        p.append(bx((0.35, wb + 2.0, 1.0), loc=(x, yc, r + 0.25), color=color, b=0.05))
        for y in (yc - wb / 2, yc + wb / 2):
            p.append(bx((0.6, 1.0, 0.9), loc=(x, y, r), color=color, b=0.06))
        for k in (-1, 1):
            p.append(nob(cyl(0.22, 0.8, loc=(x, yc + k * 0.6, r + 0.95), color="steel", segs=8)))
    p.append(bx((gauge + 0.6, 1.4, 0.8), loc=(0, yc, r + 1.4), color=color, b=0.05))
    return p


def coupler(y, z, sgn):
    return [bx((0.7, 1.6, 0.6), loc=(0, y + sgn * 0.8, z), color="steel_dark", b=0.06),
            bx((1.1, 0.7, 0.9), loc=(0, y + sgn * 1.7, z), color="steel_dark", b=0.08)]


def container(L=20.0, paint="enva_cont_blue", seed=0, doors=(0, 0), ash=True, pitch=0.95, open_side=0):
    """ISO container (L x 8 x 8.5 studs), doors at +Y. doors = open angles of the two leaves (deg)."""
    rnd = random.Random(seed)
    p = []
    W, H = 8.0, 8.5
    y0, y1 = -L / 2, L / 2
    for sx in (-1, 1):
        if sx == open_side:
            continue
        o = corrugated(L - 1.0, H - 1.0, paint, pitch=pitch, depth=0.17, thick=0.05, loc=(sx * (W / 2 - 0.12), 0, H / 2), rot=(0, 0, 90 if sx > 0 else -90))
        p.append(o)
    p.append(corrugated(W - 1.0, H - 1.0, paint, pitch=pitch, depth=0.17, loc=(0, y0 + 0.12, H / 2), rot=(0, 0, 0)))
    p.append(bx((W - 0.2, L - 0.2, 0.15), loc=(0, 0, H - 0.25), color=paint, b=0.02))
    for i in range(int(L / 1.2)):
        p.append(bx((W - 0.6, 0.35, 0.06), loc=(0, y0 + 0.8 + i * 1.2, H - 0.15), color=paint, b=0))
    for sx in (-1, 1):
        for zz, hh in ((0.35, 0.7), (H - 0.3, 0.6)):
            p.append(bx((0.4, L - 0.8, hh), loc=(sx * (W / 2 - 0.2), 0, zz), color=paint, b=0.04))
    for yy in (y0 + 0.2, y1 - 0.2):
        for zz, hh in ((0.35, 0.7), (H - 0.3, 0.6)):
            p.append(bx((W - 0.8, 0.4, hh), loc=(0, yy, zz), color=paint, b=0.04))
    p.append(bx((W - 0.4, L - 0.4, 0.25), loc=(0, 0, 0.35), color="enva_plank_dark", b=0.02))
    for sx in (-1, 1):
        for yy in (y0 + 0.2, y1 - 0.2):
            p.append(bx((0.4, 0.4, H), loc=(sx * (W / 2 - 0.2), yy, H / 2), color=paint, b=0.03))
            for zz in (0.3, H - 0.3):
                p.append(bx((0.62, 0.62, 0.55), loc=(sx * (W / 2 - 0.28), yy - math.copysign(0.08, yy), zz), color="steel_dark", b=0.05))
                p.append(bx((0.32, 0.05, 0.22), loc=(sx * (W / 2 - 0.28), yy + math.copysign(0.24, yy), zz), color="soot", b=0))
    # doors at +Y (two leaves, 4 locking bars)
    for k, (sx, ang) in enumerate(((-1, doors[0]), (1, doors[1]))):
        lf = [bx(((W - 0.8) / 2, 0.12, H - 1.0), loc=(-sx * (W - 0.8) / 4, 0, 0), color=paint, b=0.02)]
        for kk in range(4):
            lf.append(bx(((W - 0.8) / 2 - 0.3, 0.1, 0.35), loc=(-sx * (W - 0.8) / 4, 0.08, -3.0 + kk * 2.0), color=paint, b=0.02))
        for bxp in (0.9, 2.6):
            xx = -sx * bxp
            lf.append(nob(cyl(0.07, H - 0.9, loc=(xx, 0.25, 0), color="steel", segs=6)))
            lf.append(bx((0.12, 0.3, 0.9), loc=(xx + sx * 0.25, 0.32, -0.9), color="steel_dark", b=0.02))
            for zz in (-(H - 1.0) / 2 + 0.15, (H - 1.0) / 2 - 0.15):
                lf.append(bx((0.32, 0.3, 0.28), loc=(xx, 0.2, zz), color="steel_dark", b=0.02))
        for zz in (-3.2, -1.1, 1.1, 3.2):
            lf.append(bx((0.35, 0.22, 0.3), loc=(-0.1 * sx, 0.12, zz), color="steel_dark", b=0.02))
        xf(lf, rot=(0, 0, -sx * ang), loc=(sx * (W / 2 - 0.4), y1 - 0.06, H / 2))
        p += lf
    if doors[0] or doors[1]:
        p.append(bx((W - 0.6, 0.05, H - 1.2), loc=(0, y0 + 0.4, H / 2), color="soot", b=0.005))
    if ash:
        ash_on(p, [((rnd.uniform(-1, 1), rnd.uniform(-L / 4, L / 4), H - 0.1), (4.0, min(L * 0.4, 8.0), 0.35), rnd.uniform(0, 40))])
    return p
