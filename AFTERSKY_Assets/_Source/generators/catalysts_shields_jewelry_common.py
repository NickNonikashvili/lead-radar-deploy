"""Shared helpers for the catalysts / shields / jewelry generators (AFTERSKY).

Only used by catalysts_shields_jewelry*.py.  Adds:
  * extra geometry helpers (closed-profile revolve, loft, shaped panels, planar loop sweeps, chains)
  * export_ex(): K.export_asset + a separate TRANSPARENT "<Name>_Glass" mesh for parts made of the
    csj_clear_* / csj_polycarb presets (the kit bakes everything opaque, so see-through glass has to be
    its own MeshPart that is set to Material=Glass + Transparency in Studio).
"""
import sys, os, math, json, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
import bpy, bmesh
from mathutils import Vector, Matrix
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
                               wedge, skin_body, smooth, add_noise, subdivide, bend, taper, move, dup, mirror,
                               safe_name)

CAT_CAT = "Weapons/Catalysts"
CAT_SHD = "Weapons/Shields"
CAT_RNG = "Accessories/Rings"
CAT_AMU = "Accessories/Amulets"
CAT_REL = "Accessories/Relics"

# real-world millimetres -> studs (0.28 m per stud), scaled up 3x for ring pickups
MM3 = 3.0 / 280.0
MM = 1.0 / 280.0

# ------------------------------------------------------------------------------------------
# Materials (unique csj_ prefix)
# ------------------------------------------------------------------------------------------
D = K.define_material
D("csj_whitegold", "metal", "eadfc4", rough=0.4, tarnish=0.04)
D("csj_whitegold_satin", "metal", "dccfb0", rough=0.55, tarnish=0.06)
# jewelry metals: a little rougher than the kit presets so they catch the preview lights (polished
# presets reflect the dark preview world and read as black)
D("csj_silver", "metal", "c8ccd0", rough=0.5, tarnish=0.12)
D("csj_silver_dark", "metal", "8c9094", rough=0.55, tarnish=0.45)
D("csj_gold", "metal", "d6aa3e", rough=0.42, tarnish=0.08)
D("csj_steel", "metal", "a4abb1", rough=0.5)
D("csj_brass", "metal", "b8934a", rough=0.45, tarnish=0.3)
D("csj_bronze", "metal", "9c6b37", rough=0.48, tarnish=0.35)
D("csj_copper", "metal", "bd744b", rough=0.42, tarnish=0.25)
D("csj_iron_black", "metal", "3a3a3b", rough=0.6, rust=0.12)
D("csj_mirror", "metal", "e4ecef", rough=0.14, wear=0.05)
D("csj_cork", "wood", "a6845a")
D("csj_jade", "gem", "5e9c7e", rough=0.3)
D("csj_lead", "metal", "8b8f93", rough=0.72)
D("csj_blued", "metal", "2c3a58", rough=0.35)
D("csj_ink_liquid", "enamel", "120e1c")
D("csj_starshard", "gem", "e9eefc", rough=0.05)
D("csj_broomcorn", "wood", "b9a263")
D("csj_broom_tin", "painted", "56694c", rust=0.45)
D("csj_castiron", "metal", "3b3936", rough=0.72, rust=0.35)
D("csj_door_paint", "painted", "5f7682", rust=0.5)
D("csj_door_trim", "plastic", "37383a", rough=0.6)
D("csj_ledger_cloth", "fabric", "34463a")
D("csj_oxblood", "leather", "5a2420")
D("csj_sand_leather", "leather", "9a8462")
D("csj_night_enamel", "enamel", "151b30")
D("csj_meteoric", "metal", "2c2927", rough=0.62, rust=0.2)
D("csj_slag", "stone", "2b2522")
D("csj_bronze_bright", "metal", "b98042", rough=0.38, tarnish=0.25)
D("csj_tortoiseshell", "chitin", "6b4422")
D("csj_ticket_pink", "paper", "d6b6a6")
D("csj_ticket_green", "paper", "b8c6a6")
D("csj_ticket_blue", "paper", "a9b8c8")
D("csj_brine_pearl", "gem", "b9c6c3", rough=0.2)
D("csj_heartstone", "gem", "8c2b16", rough=0.12)
D("csj_thermos_green", "painted", "566e57", rust=0.18)
D("csj_moonstone", "gem", "d3dbe8", rough=0.08)
D("csj_lacquer", "enamel", "1c1917")
D("csj_bamboo", "wood", "a8935c")
D("csj_seaglass", "glass", "86ad9e", rough=0.45)
D("csj_aurora_pelt", "fur", "d9dde0")
D("csj_crab_shell", "chitin", "6f4b3f")
D("csj_crab_shell_dark", "chitin", "3e2c27")
D("csj_ice_blue_enamel", "enamel", "8fb1c4")
D("csj_dial_enamel", "enamel", "e7e2d4")
D("csj_aspis_red", "painted", "7d3329", rust=0.08)
D("csj_zinc", "metal", "b2b7ba", rough=0.55, rust=0.2)
D("csj_cap_paint", "painted", "86463a", rust=0.35)
D("csj_scrap_paper", "paper", "cfc6ad")
D("csj_ink_wet", "ink", "0d0b14")
D("csj_kraft", "paper", "a98d63")
D("csj_ribbon_red", "fabric", "7a2a26")
D("csj_wax_red", "wax", "7c2622")
D("csj_felt_green", "fabric", "2f4a36")
D("csj_foam", "rubber", "2a2a2c")
D("csj_sandstone", "stone", "b59a6c")
D("csj_lapis", "gem", "2a3f7a", rough=0.15)
D("csj_straw_gold", "metal", "d1a640", rough=0.3, tarnish=0.1)
D("csj_hare_fur", "fur", "b8ab98")
D("csj_birch", "wood", "c9bfae")
D("csj_glow_paper", "glow", "f6c88a")

# transparent parts -> "<Name>_Glass" mesh.  value = (alpha in preview, Roblox Transparency)
GLASS = {}


def define_glass(name, hex_color, alpha=0.3, transparency=0.6, rough=0.05):
    D(name, "glass", hex_color, rough=rough)
    GLASS[name] = (alpha, transparency)
    return name


define_glass("csj_clear_glass", "dfeef0", alpha=0.22, transparency=0.65)
define_glass("csj_polycarb", "d5e3e6", alpha=0.16, transparency=0.7)
define_glass("csj_lamp_glass", "f2e6cc", alpha=0.26, transparency=0.55)
define_glass("csj_rose_glass", "e9cfd0", alpha=0.32, transparency=0.5)
define_glass("csj_ink_glass", "c7d2cf", alpha=0.12, transparency=0.6)


# ------------------------------------------------------------------------------------------
# Geometry helpers
# ------------------------------------------------------------------------------------------
def V(*a):
    return Vector(a if len(a) == 3 else a[0])


def revolve(loop, segs=32, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", name="rev", fn=None, hard=True,
            scale=None, arc=None):
    """Revolve a CLOSED 2D profile loop [(r, z), ...] around local Z (a torus-like ring, no caps).
    fn(theta, r, z) -> (r, z) may modulate the profile around the ring (theta=90 deg is local +Y).
    arc=(a0, a1) degrees makes an open, end-capped segment instead of a full ring."""
    bm = bmesh.new()
    rings = []
    nk = segs + 1 if arc else segs
    for k in range(nk):
        th = (math.radians(arc[0]) + (math.radians(arc[1]) - math.radians(arc[0])) * k / segs) if arc \
            else 2 * math.pi * k / segs
        c, s = math.cos(th), math.sin(th)
        row = []
        for (r, z) in loop:
            if fn:
                r, z = fn(th, r, z)
            row.append(bm.verts.new((c * r, s * r, z)))
        rings.append(row)
    n = len(loop)
    for k in range(segs):
        a, b = rings[k], rings[(k + 1) % nk]
        for j in range(n):
            j2 = (j + 1) % n
            bm.faces.new((a[j], b[j], b[j2], a[j2]))
    if arc:
        bm.faces.new(rings[0])
        bm.faces.new(list(reversed(rings[-1])))
    return K._finish(bm, name, color, loc, rot, scale, hard=hard)


def lathe2(profile, segs=24, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", name="lathe2", fn=None, hard=True,
           scale=None):
    """Like K.lathe but fn(theta, r, z) -> r can modulate the radius (flutes, scallops, crimps)."""
    bm = bmesh.new()
    rings = []
    for (rad, z) in profile:
        if rad <= 1e-6:
            rings.append([bm.verts.new((0, 0, z))])
        else:
            row = []
            for k in range(segs):
                th = 2 * math.pi * k / segs
                r = fn(th, rad, z) if fn else rad
                row.append(bm.verts.new((math.cos(th) * r, math.sin(th) * r, z)))
            rings.append(row)
    for a, b in zip(rings[:-1], rings[1:]):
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
    if len(rings[0]) > 1:
        bm.faces.new(list(reversed(rings[0])))
    if len(rings[-1]) > 1:
        bm.faces.new(rings[-1])
    return K._finish(bm, name, color, loc, rot, scale, hard=hard)


def superellipse(a, b, p=2.0, n=24, cx=0.0, cy=0.0, start=0.0):
    pts = []
    for i in range(n):
        t = start + 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        x = a * math.copysign(abs(c) ** (2.0 / p), c)
        y = b * math.copysign(abs(s) ** (2.0 / p), s)
        pts.append((cx + x, cy + y))
    return pts


def loft(sections, n=24, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", name="loft", caps=True, hard=True):
    """Loft superellipse sections along local Z. sections: [(z, a, b, p, cx, cy), ...] (p, cx, cy optional).
    a/b = half-sizes along X/Y. a or b == 0 closes to a point."""
    bm = bmesh.new()
    rings = []
    for s in sections:
        z, a, b = s[0], s[1], s[2]
        p = s[3] if len(s) > 3 else 2.0
        cx = s[4] if len(s) > 4 else 0.0
        cy = s[5] if len(s) > 5 else 0.0
        if a <= 1e-6 or b <= 1e-6:
            rings.append([bm.verts.new((cx, cy, z))])
        else:
            rings.append([bm.verts.new((x, y, z)) for x, y in superellipse(a, b, p, n, cx, cy)])
    for r1, r2 in zip(rings[:-1], rings[1:]):
        if len(r1) == 1 and len(r2) == 1:
            continue
        if len(r1) == 1:
            for k in range(n):
                bm.faces.new((r1[0], r2[k], r2[(k + 1) % n]))
        elif len(r2) == 1:
            for k in range(n):
                bm.faces.new((r1[k], r1[(k + 1) % n], r2[0]))
        else:
            for k in range(n):
                bm.faces.new((r1[k], r1[(k + 1) % n], r2[(k + 1) % n], r2[k]))
    if caps:
        if len(rings[0]) > 1:
            bm.faces.new(list(reversed(rings[0])))
        if len(rings[-1]) > 1:
            bm.faces.new(rings[-1])
    return K._finish(bm, name, color, loc, rot, hard=hard)


def rrect(w, h, r, n=5, cx=0.0, cy=0.0):
    """Rounded rectangle outline (CCW) in XY."""
    pts = []
    r = min(r, w / 2 - 1e-4, h / 2 - 1e-4)
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        kx, ky = cx + sx * (w / 2 - r), cy + sy * (h / 2 - r)
        for i in range(n + 1):
            a = math.radians(a0 + 90.0 * i / n)
            pts.append((kx + r * math.cos(a), ky + r * math.sin(a)))
    return pts


def circle_pts(r, n=24, cx=0.0, cy=0.0, start=0.0):
    return [(cx + r * math.cos(start + 2 * math.pi * i / n), cy + r * math.sin(start + 2 * math.pi * i / n))
            for i in range(n)]


def star_pts(n, ro, ri, start=90.0, cx=0.0, cy=0.0):
    pts = []
    for i in range(2 * n):
        a = math.radians(start + 180.0 * i / n)
        r = ro if i % 2 == 0 else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def heart_pts(size=1.0, n=40):
    """Classic heart outline, ~size tall, point at the bottom, centred on the origin."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((x, y))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    s = size / (max(ys) - min(ys))
    cy = (max(ys) + min(ys)) / 2
    return [(x * s, (y - cy) * s) for x, y in pts][::-1]


def loop_sweep(loop2d, r, seg2=6, loc=(0, 0, 0), rot=(0, 0, 0), color="steel", name="loopsweep", flat=1.0,
               hard=False, z_fn=None):
    """Sweep a circle (radius r, squashed by flat in Z) along a CLOSED planar loop in XY (rims, frames, links).
    z_fn(i, x, y) -> z offset per loop point (for gently non-planar rims)."""
    bm = bmesh.new()
    n = len(loop2d)
    rings = []
    for i in range(n):
        p = Vector((loop2d[i][0], loop2d[i][1], 0))
        pp = Vector((loop2d[i - 1][0], loop2d[i - 1][1], 0))
        pn = Vector((loop2d[(i + 1) % n][0], loop2d[(i + 1) % n][1], 0))
        t = (pn - pp)
        t.z = 0
        t.normalize()
        nrm = Vector((t.y, -t.x, 0))
        if z_fn:
            p.z = z_fn(i, p.x, p.y)
        rings.append([bm.verts.new(p + nrm * (math.cos(2 * math.pi * j / seg2) * r)
                                   + Vector((0, 0, math.sin(2 * math.pi * j / seg2) * r * flat)))
                      for j in range(seg2)])
    for i in range(n):
        a, b = rings[i], rings[(i + 1) % n]
        for j in range(seg2):
            bm.faces.new((a[j], a[(j + 1) % seg2], b[(j + 1) % seg2], b[j]))
    return K._finish(bm, name, color, loc, rot, hard=hard)


def stadium(L, W, n=5):
    """Closed stadium (chain-link centreline) loop: length L along X, width W."""
    r = W / 2
    pts = []
    for cx, a0 in ((L / 2 - r, -90), (-(L / 2 - r), 90)):
        for i in range(n + 1):
            a = math.radians(a0 + 180.0 * i / n)
            pts.append((cx + r * math.cos(a), r * math.sin(a)))
    return pts


def orient(ob, loc, xdir, zdir):
    """Bake a frame into the mesh: local X -> xdir, local Z -> zdir (orthogonalised), then translate to loc."""
    x = Vector(xdir).normalized()
    z = Vector(zdir)
    z = (z - x * z.dot(x)).normalized()
    y = z.cross(x)
    M = Matrix(((x.x, y.x, z.x, loc[0]), (x.y, y.y, z.y, loc[1]), (x.z, y.z, z.z, loc[2]), (0, 0, 0, 1)))
    ob.data.transform(M)
    ob.data.update()
    return ob


def aim_z(ob, loc, zdir):
    """Rotate so local Z points along zdir, then translate to loc."""
    q = Vector((0, 0, 1)).rotation_difference(Vector(zdir).normalized())
    M = Matrix.Translation(Vector(loc)) @ q.to_matrix().to_4x4()
    ob.data.transform(M)
    ob.data.update()
    return ob


def resample(points, step, smooth_n=8):
    pts = [Vector(p) for p in (K.smooth_path(points, smooth_n) if smooth_n and len(points) >= 3 else points)]
    out = [pts[0].copy()]
    acc = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        seg = (b - a).length
        d = step - acc
        while d <= seg:
            out.append(a + (b - a) * (d / seg))
            d += step
        acc = seg - (d - step)
    return out


def chain(points, link_len=0.06, wire=0.008, color="silver", smooth_n=8, n=3, seg2=4, width=0.62):
    """Cable chain of alternating oval links following a path (open)."""
    path = resample(points, link_len - 2.2 * wire, smooth_n)
    out = []
    loop = stadium(link_len - 2 * wire, link_len * width - 2 * wire, n)
    prev_side = None
    for i in range(len(path) - 1):
        p0, p1 = path[i], path[i + 1]
        c = (p0 + p1) / 2
        t = (p1 - p0)
        if t.length < 1e-6:
            continue
        t.normalize()
        ref = Vector((0, 0, 1)) if abs(t.z) < 0.85 else Vector((1, 0, 0))
        s1 = t.cross(ref).normalized()
        s2 = t.cross(s1).normalized()
        z = s1 if i % 2 == 0 else s2
        lk = loop_sweep(loop, wire, seg2=seg2, color=color, name="link")
        orient(lk, c, t, z)
        out.append(lk)
    return out


def ball_chain(points, ball_r=0.013, spacing=0.038, color="steel", smooth_n=8):
    path = resample(points, spacing, smooth_n)
    out = [sphere(ball_r, loc=tuple(p), segs=6, rings=4, color=color, name="ball") for p in path]
    out.append(tube([tuple(p) for p in path], radius=ball_r * 0.35, segs=4, color=color, name="ballwire"))
    return out


def cord(points, r=0.015, color="leather_dark", smooth_n=6, segs=6, flat=1.0):
    return tube(points, radius=r, segs=segs, color=color, smooth=smooth_n, flat=flat, name="cord")


def cyl_between(p0, p1, r, color="steel", segs=10, r1=None, name="cylb"):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    ob = cyl(r, d.length, color=color, segs=segs, r_top=r1, name=name)
    aim_z(ob, (p0 + p1) / 2, d)
    return ob


def bolt_head(loc, normal, r=0.03, h=0.02, color="steel_dark", segs=8, dome=True):
    if dome:
        ob = lathe([(r, 0.0), (r, h * 0.4), (r * 0.75, h * 0.85), (0.0, h)], color=color, segs=segs, name="bolt")
    else:
        ob = cyl(r, h, loc=(0, 0, h / 2), color=color, segs=6, name="nut")
    aim_z(ob, loc, normal)
    return ob


def shaped_panel(rows, nx=16, thick=0.08, ydisp=None, color="steel", name="panel", y0=0.0):
    """Curvable panel in the XZ plane (thickness along -Y from y0, outer face toward -Y).
    rows: [(z, x_left, x_right), ...] from top to bottom (any count >= 2).
    ydisp(x, z) -> y offset of the surface (negative = toward the outer face)."""
    bm = bmesh.new()
    grid = []
    for (z, xl, xr) in rows:
        row = []
        for i in range(nx + 1):
            x = xl + (xr - xl) * i / nx
            y = y0 + (ydisp(x, z) if ydisp else 0.0)
            row.append(bm.verts.new((x, y, z)))
        grid.append(row)
    for j in range(len(rows) - 1):
        for i in range(nx):
            a, b, c, d = grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]
            try:
                bm.faces.new((a, b, c, d))
            except ValueError:
                pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # make the faces point toward -Y before solidifying (solidify pushes against the normal)
    if bm.faces:
        bm.normal_update()
        avg = sum((f.normal for f in bm.faces), Vector())
        if avg.y > 0:
            bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=-thick)
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=True)


def rrect_rows(w, h, r, top, n_mid=6, n_corner=5):
    """rows for shaped_panel describing a rounded rectangle (top edge at z=top)."""
    rows = []
    for i in range(n_corner + 1):          # top corners
        a = math.radians(90 - 90.0 * i / n_corner)
        dz = r * math.sin(a)
        ext = w / 2 - r + r * math.cos(a)
        rows.append((top - r + dz, -ext, ext))
    for i in range(1, n_mid):
        z = top - r - (h - 2 * r) * i / n_mid
        rows.append((z, -w / 2, w / 2))
    for i in range(n_corner + 1):          # bottom corners
        a = math.radians(90.0 * i / n_corner)
        dz = r * math.sin(a)
        ext = w / 2 - r + r * math.cos(a)
        rows.append((top - h + r - dz, -ext, ext))
    return rows


def outline3d_rrect(w, h, r, top, ydisp, n=5, y0=0.0):
    pts = []
    for (x, z) in rrect(w, h, r, n, cy=top - h / 2):
        pts.append((x, y0 + ydisp(x, z), z))
    pts.append(pts[0])
    return pts


def ribbon(points, w=0.12, t=0.025, wdir=(0, 0, 1), color="leather_dark", smooth_n=6, name="ribbon", hard=False,
           taper=None):
    """Flat strap / ribbon along a path. wdir = direction of the strap WIDTH (vector or f(i, p) -> vector);
    the thickness is perpendicular to both the path and wdir. taper=[w factor per output point] optional."""
    pts = [Vector(p) for p in (K.smooth_path(points, smooth_n) if smooth_n and len(points) >= 3 else points)]
    bm = bmesh.new()
    rings = []
    n = len(pts)
    for i, p in enumerate(pts):
        if i == 0:
            tg = pts[1] - pts[0]
        elif i == n - 1:
            tg = pts[-1] - pts[-2]
        else:
            tg = (pts[i + 1] - pts[i]).normalized() + (pts[i] - pts[i - 1]).normalized()
        tg.normalize()
        wd = Vector(wdir(i, p) if callable(wdir) else wdir)
        side = (wd - tg * wd.dot(tg))
        if side.length < 1e-6:
            side = tg.orthogonal()
        side.normalize()
        nrm = tg.cross(side).normalized()
        f = taper[i] if taper else 1.0
        hw, ht = w / 2 * f, t / 2
        cs = [(-hw, -ht), (hw, -ht), (hw * 1.02, 0), (hw, ht), (-hw, ht), (-hw * 1.02, 0)]
        rings.append([bm.verts.new(p + side * a + nrm * b) for a, b in cs])
    m = 6
    for a, b in zip(rings[:-1], rings[1:]):
        for j in range(m):
            bm.faces.new((a[j], a[(j + 1) % m], b[(j + 1) % m], b[j]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=hard)


def strap(points, w=0.12, t=0.025, color="leather_dark", smooth_n=6, wdir=(0, 0, 1)):
    return ribbon(points, w=w, t=t, wdir=wdir, color=color, smooth_n=smooth_n, name="strap")


def loft_outlines(sections, color="steel", name="loft_o", caps=True, hard=False):
    """Loft a list of 3D outlines (each a list of the same number of (x,y,z) points). A section with a
    single point closes the end to that point."""
    bm = bmesh.new()
    rings = [[bm.verts.new(p) for p in sec] for sec in sections]
    n = max(len(r) for r in rings)
    for r1, r2 in zip(rings[:-1], rings[1:]):
        if len(r1) == 1:
            for k in range(n):
                bm.faces.new((r1[0], r2[k], r2[(k + 1) % n]))
        elif len(r2) == 1:
            for k in range(n):
                bm.faces.new((r1[k], r1[(k + 1) % n], r2[0]))
        else:
            for k in range(n):
                bm.faces.new((r1[k], r1[(k + 1) % n], r2[(k + 1) % n], r2[k]))
    if caps:
        if len(rings[0]) > 1:
            bm.faces.new(list(reversed(rings[0])))
        if len(rings[-1]) > 1:
            bm.faces.new(rings[-1])
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=hard)


def facet_gem(r, h_crown=None, h_pav=None, loc=(0, 0, 0), rot=(0, 0, 0), color="diamond", n=8, table=0.55):
    """Faceted round brilliant-ish gem: table on top (+Z), girdle, pointed pavilion."""
    hc = h_crown if h_crown is not None else r * 0.35
    hp = h_pav if h_pav is not None else r * 0.85
    ob = lathe([(0.0, -hp), (r, 0.0), (r, r * 0.06), (r * table, hc), (0.0, hc)], segs=n, loc=loc, rot=rot,
               color=color, name="gem")
    return ob


def cabochon(r, h, loc=(0, 0, 0), rot=(0, 0, 0), color="moonstone", segs=20, scale=None):
    prof = [(0.0, 0.0)] + [(r * math.cos(math.radians(a)), h * math.sin(math.radians(a))) for a in (0, 25, 50, 70, 85)] + [(0.0, h)]
    return lathe(prof, segs=segs, loc=loc, rot=rot, color=color, name="cab", scale=scale)


# ------------------------------------------------------------------------------------------
# Necklace path around the R15 reference body (Neck at (0,0,4.0), chest front face y=-0.5)
# ------------------------------------------------------------------------------------------
NECK = (0.0, 0.0, 4.0)


def neck_loop(bail_z=3.45, bail_y=-0.575, spread=0.0):
    """Open path from the pendant bail, up the left side, round the back of the neck and down the right."""
    left = [(-0.012 - spread, bail_y, bail_z + 0.01),
            (-0.07 - spread, bail_y + 0.012, bail_z + 0.14),
            (-0.17, -0.553, 3.72),
            (-0.27, -0.538, 3.9),
            (-0.34, -0.52, 3.99),
            (-0.42, -0.42, 4.035),
            (-0.53, -0.16, 4.05),
            (-0.52, 0.17, 4.055),
            (-0.32, 0.4, 4.06),
            (0.0, 0.46, 4.06)]
    right = [(-x, y, z) for (x, y, z) in reversed(left[:-1])]
    return left + right


# ------------------------------------------------------------------------------------------
# Generic hardcover book (standing on its tail edge, front cover -> -Y, spine on -X)
# ------------------------------------------------------------------------------------------
def book(W=1.2, H=1.6, T=0.42, bt=0.045, cover="leather", spine=None, pages="paper", sq=0.035,
         bands=4, band_color=None, headband="csj_ribbon_red", round_spine=True, cover_outline=None, n=6):
    """Returns (parts, info). Covers are slabs; page block is concave at the fore-edge; rounded spine
    with raised bands.  info has keys: x0 (spine x), x1 (fore-edge x), yf/yb (outer face y of covers)."""
    spine = spine or cover
    band_color = band_color or spine
    parts = []
    x0, x1 = -W / 2, W / 2
    yf, yb = -T / 2, T / 2
    tp = T - 2 * bt                                     # page block thickness
    rs = T / 2                                          # spine radius
    xs = x0 + rs * 0.55                                 # spine arc centre (x)
    # covers (rounded fore-edge corners)
    out = cover_outline or rrect(W - rs * 0.55, H, 0.05, 3, cx=(xs + x1) / 2)
    for y in (yf + bt / 2, yb - bt / 2):
        c = slab(out, bt, rot=(90, 0, 0), color=cover, name="cover")
        move(c, loc=(0, y, 0))
        parts.append(c)
    # page block: concave fore-edge, convex spine edge (outline in XY, extruded along Z)
    pb = []
    m = 10
    xf = x1 - sq
    for i in range(m + 1):
        y = -tp / 2 + tp * i / m
        k = 1 - (2 * y / tp) ** 2
        pb.append((xf - 0.03 * k, y))
    for i in range(m + 1):
        y = tp / 2 - tp * i / m
        k = 1 - (2 * y / tp) ** 2
        pb.append((xs - 0.05 * k * (1 if round_spine else 0), y))
    pg = slab(pb, H - 2 * sq, color=pages, name="pages")
    parts.append(pg)
    # spine: arc band from back to front cover
    arc = []
    a_n = 12
    for i in range(a_n + 1):
        a = math.radians(90 + 180.0 * i / a_n)
        arc.append((xs + rs * math.cos(a) * (0.75 if round_spine else 0.45), rs * math.sin(a)))
    inner = []
    for i in range(a_n + 1):
        a = math.radians(270 - 180.0 * i / a_n)
        inner.append((xs + (rs - bt) * math.cos(a) * (0.75 if round_spine else 0.45), (rs - bt) * math.sin(a)))
    sp = slab(arc + inner, H, color=spine, name="spine")
    parts.append(sp)
    # raised bands on the spine
    if bands:
        for i in range(bands):
            z = -H / 2 + H * (i + 1) / (bands + 1)
            bo = []
            for j in range(a_n + 1):
                a = math.radians(95 + 170.0 * j / a_n)
                bo.append((xs + (rs + 0.018) * math.cos(a) * (0.75 if round_spine else 0.45), (rs + 0.012) * math.sin(a)))
            for j in range(a_n + 1):
                a = math.radians(265 - 170.0 * j / a_n)
                bo.append((xs + (rs - bt * 0.5) * math.cos(a) * (0.75 if round_spine else 0.45), (rs - bt * 0.5) * math.sin(a)))
            parts.append(slab(bo, 0.055, loc=(0, 0, z), color=band_color, name="band"))
    # headbands
    if headband:
        for zz in (H / 2 - sq * 0.9, -H / 2 + sq * 0.9):
            hb = [(xs - 0.045 * (1 - (2 * (-tp / 2 + tp * i / 8) / tp) ** 2) + 0.012, -tp / 2 + tp * i / 8, zz)
                  for i in range(9)]
            parts.append(tube(hb, radius=0.016, segs=6, color=headband, name="headband"))
    info = dict(x0=x0 - rs * 0.2, x1=x1, xs=xs, yf=yf, yb=yb, H=H, W=W, T=T, bt=bt, rs=rs, tp=tp, sq=sq)
    return parts, info


def corner_caps(info, color="brass", size=0.16, both=True, t=0.014):
    """Triangular metal corner protectors on the fore-edge corners of both covers."""
    out = []
    x1, H, yf, yb = info["x1"], info["H"], info["yf"], info["yb"]
    for sz in (1, -1):
        tri = [(x1 + 0.006, sz * (H / 2 + 0.006)), (x1 - size, sz * (H / 2 + 0.006)), (x1 + 0.006, sz * (H / 2 - size))]
        if sz < 0:
            tri = tri[::-1]
        for y, s in ((yf - t / 2 + 0.003, -1), (yb + t / 2 - 0.003, 1)):
            if not both and s > 0:
                continue
            c = slab(tri, t, rot=(90, 0, 0), color=color, name="corner")
            move(c, loc=(0, y, 0))
            out.append(c)
        # the folded-over edge
        out.append(box((size * 0.55, info["T"] + 0.02, 0.016), loc=(x1 - size * 0.25, 0, sz * (H / 2 + 0.002)),
                       color=color, bevel=0.005))
        out.append(box((0.016, info["T"] + 0.02, size * 0.55), loc=(x1 + 0.002, 0, sz * (H / 2 - size * 0.25)),
                       color=color, bevel=0.005))
    return out


# ------------------------------------------------------------------------------------------
# Shield grip (origin = hand grip; strap above it)
# ------------------------------------------------------------------------------------------
def shield_grip(back_y, grip_w=0.62, strap_z=0.7, strap_w=0.95, grip_color="leather_dark",
                metal="steel_dark", strap_color="leather", strap_stand=0.3, bolts=True):
    """Hand grip bar along X through the origin + arched forearm strap at z=strap_z.
    back_y = y of the shield's back surface at the grip (negative: the plate is in front of the hand)."""
    p = []
    by = back_y
    # grip bar
    p.append(cyl(0.065, grip_w * 0.78, rot=(0, 90, 0), color=grip_color, segs=12, name="grip"))
    for i in range(6):
        p.append(torus(0.068, 0.014, loc=(-grip_w * 0.3 + i * grip_w * 0.12, 0, 0), rot=(0, 90, 8 if i % 2 else -8),
                       color=grip_color, seg=12, seg2=5))
    for sx in (-1, 1):
        x = sx * grip_w / 2
        p.append(cyl_between((x - sx * 0.02, 0.0, 0), (x - sx * 0.02, by + 0.01, 0), 0.045, color=metal, segs=10))
        p.append(box((0.16, 0.035, 0.2), loc=(x - sx * 0.02, by + 0.012, 0), color=metal, bevel=0.01))
        if bolts:
            for dz in (-0.06, 0.06):
                p.append(bolt_head((x - sx * 0.02, by + 0.03, dz), (0, 1, 0), r=0.022, h=0.018, color=metal))
    # forearm strap (arched)
    pts = []
    for i in range(9):
        u = -1 + 2 * i / 8
        x = u * strap_w / 2
        y = by + 0.03 + strap_stand * (1 - u * u) ** 0.6
        pts.append((x, y, strap_z))
    p.append(strap(pts, w=0.17, t=0.03, color=strap_color))
    for sx in (-1, 1):
        p.append(box((0.12, 0.03, 0.22), loc=(sx * strap_w / 2, by + 0.02, strap_z), color=metal, bevel=0.008))
        if bolts:
            p.append(bolt_head((sx * strap_w / 2, by + 0.035, strap_z), (0, 1, 0), r=0.025, h=0.02, color=metal))
    return p


# ------------------------------------------------------------------------------------------
# Export with an optional transparent glass mesh
# ------------------------------------------------------------------------------------------
def _glass_material(color):
    alpha, _ = GLASS[color]
    m = bpy.data.materials.new("Glass_" + color)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    from aftersky_kit import materials as MAT
    rgb = MAT.hex_rgb(MAT.PRESETS[color][1])
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = 0.04
    b.inputs["Alpha"].default_value = alpha
    for key, val in (("Coat Weight", 0.0), ("Specular IOR Level", 0.25)):
        try:
            b.inputs[key].default_value = val
        except Exception:
            pass
    m.blend_method = 'BLEND'
    try:
        m.shadow_method = 'NONE'
    except Exception:
        pass
    m.show_transparent_back = False
    m.use_backface_culling = False
    return m


def _patch_manifest(category, name, patch):
    p = os.path.join(K.OUT_ROOT, "_Source", "manifest_parts", category.replace("/", "__") + ".jsonl")
    if not os.path.exists(p):
        return
    with open(p) as f:
        lines = f.read().splitlines()
    for i in range(len(lines) - 1, -1, -1):
        try:
            rec = json.loads(lines[i])
        except Exception:
            continue
        if rec.get("name") == name:
            patch(rec)
            lines[i] = json.dumps(rec)
            break
    with open(p, "w") as f:
        f.write("\n".join(lines) + "\n")


def export_ex(parts, name, category, origin=(0, 0, 0), roblox="", notes="", view=None, tex=None, meta=None):
    parts = [p for p in parts if p is not None]
    glass = [p for p in parts if p.get("ak_color") in GLASS]
    rest = [p for p in parts if p.get("ak_color") not in GLASS]
    if not glass:
        return K.export_asset(rest, name, category, origin=origin, roblox=roblox, notes=notes, view=view,
                              tex=tex, meta=meta)
    for o in parts:
        if o.modifiers:
            K.apply_modifiers(o)
        K.bake_world(o)
    if isinstance(origin, str):
        mn, mx = K.bounds(parts)
        org = K._origin_point(mn, mx, origin)
    else:
        org = Vector(origin)
    gcolors = sorted(set(p["ak_color"] for p in glass))
    tr = GLASS[gcolors[0]][1]
    roblox = (roblox + f" {name}_Glass = clear part: set Material=Glass, Transparency={tr} (not Neon).").strip()
    rec = K.export_asset(rest, name, category, origin=tuple(org), roblox=roblox, notes=notes, view=view,
                         tex=tex, meta=meta, preview=False)
    g = K.join(glass, name + "_Glass")
    g.data.transform(Matrix.Translation(-org))
    K._triangulate(g)
    K._shade_smooth(g)
    g.data.materials.clear()
    g.data.materials.append(_glass_material(gcolors[0]))
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH' and
              (o.name == name or o.name.startswith(name + "_Glow"))] + [g]
    out_dir = os.path.join(K.OUT_ROOT, category, name)
    fbx_path = os.path.join(out_dir, name + ".fbx")
    for o in bpy.context.scene.objects:
        o.select_set(False)
    for o in meshes:
        o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.export_scene.fbx(
        filepath=fbx_path, use_selection=True, object_types={'MESH'},
        apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS',
        axis_forward='-Z', axis_up='Y', bake_space_transform=False,
        mesh_smooth_type='FACE', use_mesh_modifiers=True, use_tspace=True,
        add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X',
        use_armature_deform_only=False, armature_nodetype='NULL', bake_anim=False,
        path_mode='STRIP', embed_textures=False)
    K._render_preview(meshes, os.path.join(K.OUT_ROOT, "_Previews", category, name + ".png"), view=view)
    gt = len(g.data.polygons)
    mn2, mx2 = K.bounds(meshes)
    dims = [round(x, 2) for x in (mx2 - mn2)]

    def patch(r):
        r["meshes"][g.name] = gt
        r["triangles"] = sum(r["meshes"].values())
        r["size_studs"] = dims
        r["glass_meshes"] = {g.name: f"Material=Glass, Transparency={tr}"}
    _patch_manifest(category, name, patch)
    print(f"[AK] + glass mesh {g.name}: {gt} tris, size {dims}")
    return rec
