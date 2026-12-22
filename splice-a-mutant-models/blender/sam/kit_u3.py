"""Update 3: shared helpers for the swords, pistols and props (models_u3_*.py).

Weapon frame (Blender): the grip is at the origin, the blade or barrel points -Y (Roblox -Z), up is +Z (Roblox +Y).
Sword blades are flat in the Y-Z plane: the edge points down (-Z), the spine or second edge up, the flat faces +-X.
"""
import math

import bmesh
from mathutils import Vector

RY = (90, 0, 0)          # rotation that turns a cylinder's +Z into -Y (base at loc, runs forward)


# ------------------------------------------------------------------ generic geometry
def loft(b, secs, color, cls="paint", alpha=1.0, smooth=False, caps=True, sharp=None):
    """Skin a list of rings (each a list of points, same count) into one closed mesh."""
    bm = bmesh.new()
    rings = [[bm.verts.new(Vector(p)) for p in sec] for sec in secs]
    n = len(secs[0])
    for a, c in zip(rings[:-1], rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], c[j], c[i]))
    if caps:
        bm.faces.new(list(reversed(rings[0])))
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return b._emit(bm, color, cls, alpha, smooth, sharp=sharp)


def ycyl(b, y0, length, r, color, z=0.0, x=0.0, r2=None, segs=10, bevel=0.0, cls="paint", alpha=1.0, smooth=True):
    """Cylinder (or cone with r2) from y0 forward (towards -Y)."""
    return b.cyl((x, y0, z), r, length, color, r2=r2, rot=RY, segs=segs, bevel=bevel, cls=cls, alpha=alpha,
                 smooth=smooth)


def yring(b, y, R, r, color, z=0.0, x=0.0, segs=12, rsegs=5, cls="paint", alpha=1.0, scale=None):
    """Torus around the Y axis (a ring on a grip or a barrel)."""
    return b.torus((x, y, z), R, r, color, rot=RY, segs=segs, rsegs=rsegs, cls=cls, alpha=alpha, scale=scale)


def marker(b, name, loc):
    """Tiny marker part <Model>_Att_<name>: the code puts an Attachment at its centre and hides it."""
    b.set_group("%s_Att_%s" % (b.name, name))
    b.box(loc, (0.05, 0.05, 0.05), "Magenta", bevel=0.0)
    b.set_group(b.name)
    b.meta.setdefault("markers", {})[name] = [round(float(c), 3) for c in loc]


# ------------------------------------------------------------------ blades
def stations(L, w, c=None, t=None, sp=None, n=10, tip=0.25, tip_at="mid"):
    """Blade stations (s, top, bot, half_thickness, spine_half_width) from the guard (s = 0) to the tip (s = L).
    w, c, t, sp: functions of u in 0..1 (width, centre height, half thickness, spine half width).
    tip_at: "mid" (double edge), "top" (single edge, the tip sits on the spine) or a number (height)."""
    c = c or (lambda u: 0.0)
    t = t or (lambda u: 0.06)
    sp = sp or (lambda u: 0.0)
    out = []
    for i in range(n + 1):
        u = i / n
        s = u * (L - tip)
        ww, cc = w(u), c(u)
        out.append((s, cc + ww / 2, cc - ww / 2, t(u), sp(u)))
    s, top, bot, _, _ = out[-1]
    if tip_at == "mid":
        tz = (top + bot) / 2
    elif tip_at == "top":
        tz = top - 0.02
    else:
        tz = tip_at
    out.append((L, tz + 0.006, tz - 0.006, 0.008, 0.0))
    return out


def _mid(top, bot, sp):
    return top - (top - bot) * (0.5 if sp <= 0.012 else 0.3)


def blade(b, st, color, y0, z0=0.0, cls="paint", alpha=1.0, edge=None, edge_cls="paint", top_edge=None,
          top_edge_cls="paint", core=None, core_cls="neon", edge_h=0.075):
    """A sharp blade lofted through `st` (see stations). Cross-section: a flat spine on top (or a second edge),
    widest at mid, a sharp edge at the bottom. Optional edge strips (bottom / top) and a glowing core line."""
    secs = []
    for s, top, bot, t, sp in st:
        y = y0 - s
        m = _mid(top, bot, sp)
        spw = max(sp, 0.004)
        secs.append([(-spw, y, z0 + top), (spw, y, z0 + top), (t, y, z0 + m), (0.0, y, z0 + bot), (-t, y, z0 + m)])
    loft(b, secs, color, cls=cls, alpha=alpha)
    if edge:
        es = []
        for s, top, bot, t, sp in st:
            y = y0 - s
            m = _mid(top, bot, sp)
            h = min(edge_h, (m - bot) * 0.45)
            k = t * (h / max(m - bot, 1e-4)) + 0.011
            es.append([(-k, y, z0 + bot + h), (k, y, z0 + bot + h), (0.0, y, z0 + bot - 0.012)])
        loft(b, es, edge, cls=edge_cls)
    if top_edge:
        es = []
        for s, top, bot, t, sp in st:
            y = y0 - s
            m = _mid(top, bot, sp)
            h = min(edge_h, (top - m) * 0.45)
            k = t * (h / max(top - m, 1e-4)) + 0.011
            es.append([(k, y, z0 + top - h), (-k, y, z0 + top - h), (0.0, y, z0 + top + 0.012)])
        loft(b, es, top_edge, cls=top_edge_cls)
    if core:
        cs = []
        last = len(st) - 2
        for i, (s, top, bot, t, sp) in enumerate(st[:-1]):
            if i == 0 or i > last:
                continue
            y = y0 - s
            m = _mid(top, bot, sp)
            hh = min(0.035, (top - bot) * 0.08)
            k = t + 0.008
            cs.append([(-k, y, z0 + m + hh), (k, y, z0 + m + hh), (k, y, z0 + m - hh), (-k, y, z0 + m - hh)])
        if len(cs) >= 2:
            loft(b, cs, core, cls=core_cls)
    return secs


def blade_point(st, u, z0=0.0, y0=0.0, where="mid", side=1, dz=0.0, lift=0.0):
    """A point on the blade at fraction u of its length (for decorations). where = top / bot / mid / face.
    face: on the flat face of `side` (-1 / +1), dz above (+) or below (-) the widest line, lifted `lift` off it."""
    L = st[-1][0]
    s = u * L
    vals = list(st[-1])
    for a, c in zip(st[:-1], st[1:]):
        if a[0] <= s <= c[0]:
            f = (s - a[0]) / max(c[0] - a[0], 1e-6)
            vals = [a[k] + (c[k] - a[k]) * f for k in range(5)]
            break
    _, top, bot, t, sp = vals
    m = _mid(top, bot, sp)
    if where == "top":
        return Vector((0, y0 - s, z0 + top))
    if where == "bot":
        return Vector((0, y0 - s, z0 + bot))
    if where == "face":
        if dz >= 0:
            f = min(dz / max(top - m, 1e-4), 1.0)
            x = t + (max(sp, 0.004) - t) * f
        else:
            f = min(-dz / max(m - bot, 1e-4), 1.0)
            x = t * (1 - f)
        return Vector((side * (x + lift), y0 - s, z0 + m + dz))
    return Vector((0, y0 - s, z0 + m))


# ------------------------------------------------------------------ hilts
def grip(b, length, r, color, wrap=None, n_wrap=5, segs=10, wrap_r=None, z=0.0):
    """Grip centred on the origin, running from +length/2 (pommel side) to -length/2 (guard side)."""
    ycyl(b, length / 2, length, r, color, z=z, segs=segs, bevel=0.02)
    if wrap:
        for i in range(n_wrap):
            y = length / 2 - (i + 0.5) * length / n_wrap
            yring(b, y, r * 1.0, wrap_r or r * 0.28, wrap, z=z, segs=segs, rsegs=4)


def bar_guard(b, y, width, color, depth=0.16, thick=0.2, end_r=None, end_col=None, z=0.0):
    """A straight cross-guard: a bar across the blade (along Z) with optional ball ends."""
    b.box((0, y, z), (thick, depth, width), color, bevel=0.05)
    if end_r:
        for sz in (-1, 1):
            b.sphere((0, y, z + sz * width / 2), end_r, end_col or color, segs=10, rings=7)


# ------------------------------------------------------------------ pistols
def p_grip(b, color, tilt=14.0, h=0.6, w=0.17, d=0.26, lines=None, y=0.02, z=-0.02):
    """Pistol grip centred near the origin, leaning back (+Y at the bottom). lines: colour of 3 finger grooves."""
    b.box((0, y, z), (w, d, h), color, rot=(tilt, 0, 0), bevel=0.06)
    s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
    axis = Vector((0, -s, c))            # up the grip (leans forward at the top)
    front = Vector((0, -c, -s))          # the finger side
    centre = Vector((0, y, z))
    if lines:
        for k in range(3):
            p = centre + axis * (-0.17 + k * 0.13) + front * (d / 2 - 0.006)
            b.box(p, (w * 1.03, 0.03, 0.065), lines, rot=(tilt, 0, 0), bevel=0.01)
    b.box(centre - axis * (h / 2), (w * 1.1, d * 1.08, 0.07), color, rot=(tilt, 0, 0), bevel=0.03)


def p_trigger(b, color="Charcoal", guard="DarkGrey", y=-0.2, z=0.16, R=0.11):
    b.torus((0, y, z), R, 0.022, guard, rot=(0, 90, 0), segs=12, rsegs=4)
    b.box((0, y + 0.02, z + 0.01), (0.04, 0.035, 0.11), color, rot=(18, 0, 0), bevel=0.012)
