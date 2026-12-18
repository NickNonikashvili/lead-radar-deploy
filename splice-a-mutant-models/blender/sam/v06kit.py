"""v0.6 islands: shared low-poly helpers (copied from models_w2_wilds so that importing them does not register
the Feral Wilds models), plus a few new ones for ice, snow and the sea floor."""
import math
import random

from mathutils import Vector, Matrix

from .core import align, catmull
from . import w2kit as K

ORANGE = "NeonOrange"

def _rock(b, loc, size, color, seed=0, jitter=0.15, floor=0.0, tilt=10.0, subdiv=1):
    """A faceted low-poly rock: a jittered, squashed icosphere. Vertices below `floor` are flattened onto it."""
    rnd = random.Random(seed * 7919 + 17)
    if not hasattr(size, "__len__"):
        size = (size, size, size)
    ob = b.ico(loc, size, color, rot=(rnd.uniform(-tilt, tilt), rnd.uniform(-tilt, tilt), rnd.uniform(0, 360)),
               subdiv=subdiv)
    s = max(size)
    for vt in ob.data.vertices:
        vt.co.x += rnd.uniform(-jitter, jitter) * s
        vt.co.y += rnd.uniform(-jitter, jitter) * s
        vt.co.z += rnd.uniform(-jitter, jitter) * s * 0.6
        if floor is not None and vt.co.z < floor:
            vt.co.z = floor
    ob.data.update()
    return ob


def _horn(b, pts, r0, r1=0.06, color="Bone", sides=8, n=4):
    """A tapering curved tusk / horn / claw through the control points."""
    path = catmull([Vector(p) for p in pts], n)
    m = len(path) - 1
    b.tube(path, [r0 + (r1 - r0) * (i / m) ** 0.9 for i in range(m + 1)], color, sides=sides)
    return path


def _leaf(b, base, ang, length, rise, droop, width, color, thick=0.2, n=3):
    """A flat, pointed frond growing out from base towards compass-free maths angle `ang` (degrees)."""
    a = math.radians(ang)
    d = Vector((math.cos(a), math.sin(a), 0))
    base = Vector(base)
    pts = [base, base + d * length * 0.35 + Vector((0, 0, rise)),
           base + d * length * 0.72 + Vector((0, 0, rise * 0.7 - droop * 0.45)),
           base + d * length + Vector((0, 0, rise * 0.25 - droop))]
    path = catmull(pts, n)
    m = len(path) - 1
    radii = [width * math.sin(math.pi * (i / m) ** 0.75) for i in range(m + 1)]
    radii[0] = width * 0.12
    radii[-1] = 0.0
    b.tube(path, radii, color, sides=4, sx=1.0, sy=thick, smooth=False)
    return path


def _crack(b, start, ang, length, seed, z=0.2, r=0.13, color=ORANGE, segs=5, branch=True):
    """A glowing crack lying on a floor at height z (a flattened neon tube that wanders a little)."""
    rnd = random.Random(seed)
    a = math.radians(ang)
    pts = [Vector((start[0], start[1], z))]
    step = length / segs
    for _ in range(segs):
        a += math.radians(rnd.uniform(-34, 34))
        pts.append(pts[-1] + Vector((math.cos(a) * step, math.sin(a) * step, 0)))
    b.tube(pts, [r * (1.0 - 0.7 * i / segs) for i in range(segs + 1)], color, sides=4, sx=1.6, sy=0.5,
           cls="neon", smooth=False)
    if branch and segs >= 4:
        k = segs // 2
        d = pts[k + 1] - pts[k]
        a2 = math.degrees(math.atan2(d.y, d.x)) + rnd.choice((-1, 1)) * rnd.uniform(35, 60)
        _crack(b, pts[k], a2, length * 0.4, seed + 101, z, r * 0.7, color, 3, False)
    return pts


def _blob(r, n=14, seed=0, wob=0.16):
    rnd = random.Random(seed)
    return [(math.cos(2 * math.pi * i / n) * r * (1 + rnd.uniform(-wob, wob)),
             math.sin(2 * math.pi * i / n) * r * (1 + rnd.uniform(-wob, wob))) for i in range(n)]


def _sector(b, r_in, r_out, a0, a1, z0, h, color, bevel=0.25, step_deg=4.0):
    """An annular sector (maths angles a0..a1 in degrees) extruded from z0 up by h: one tier of an arena rim."""
    n = max(2, int(abs(a1 - a0) / step_deg))
    ang = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    poly = [(math.cos(a) * r_out, math.sin(a) * r_out) for a in ang]
    poly += [(math.cos(a) * r_in, math.sin(a) * r_in) for a in reversed(ang)]
    b.extrude(poly, h, color, loc=(0, 0, z0 + h / 2), bevel=bevel)


def _in_gap(ang, gaps):
    """True if maths angle `ang` (deg) falls in any (centre, half_width) opening."""
    return any(abs(((ang - c + 180) % 360) - 180) < hw for c, hw in gaps)


def _tilt(direction_deg, tilt_deg):
    """Rotation that leans +Z by tilt_deg towards maths angle direction_deg."""
    return (Matrix.Rotation(math.radians(direction_deg), 3, "Z") @ Matrix.Rotation(math.radians(tilt_deg), 3, "Y"))


def _shard(b, loc, r, h, color, direction=0.0, tilt=0.0, sides=5, tip=0.35, cls="paint", alpha=1.0):
    M = _tilt(direction, tilt)
    b.crystal(loc, r, h, color, rot=M, sides=sides, tip=tip, cls=cls, alpha=alpha)
    return M


def _vein(b, loc, M, r, h, face_deg, sides=5, color=ORANGE, z0=0.14, z1=0.62, wr=0.11, seed=0):
    """A glowing vein running up one face of a crystal()/shard made with the same loc, M, r, h and sides."""
    rnd = random.Random(seed)
    loc = Vector(loc)
    step = 360.0 / sides
    phi0 = math.floor(face_deg / step) * step + step / 2          # snap to a face centre
    apo = math.cos(math.radians(step / 2))
    pts = []
    k = 5
    for i in range(k):
        t = z0 + (z1 - z0) * i / (k - 1)
        # crystal profile: r at 0.12h -> 0.92r at (1-tip)h; tip 0.35 assumed
        rad = r * (1.0 - 0.08 * max(0.0, min(1.0, (t - 0.12) / 0.53)))
        phi = math.radians(phi0 + rnd.uniform(-9, 9))
        pts.append(loc + M @ Vector((math.cos(phi) * rad * apo, math.sin(phi) * rad * apo, t * h)))
    b.tube(pts, [wr * (1.0 - 0.5 * i / (k - 1)) for i in range(k)], color, sides=4, cls="neon", smooth=False)


def _canopy(b, c, r, hz, colors, n=6, seed=0.0, segs=12, rings=7):
    """A broad lumpy canopy that stays within about 1.05 r of its centre."""
    cx, cy, cz = c
    b.sphere((cx, cy, cz), (r, r, hz), colors[0], segs=segs + 2, rings=rings + 1)
    for i in range(n):
        a = seed + i * 2 * math.pi / n
        rr = r * (0.48 + 0.06 * (i % 3))
        b.sphere((cx + math.cos(a) * r * 0.56, cy + math.sin(a) * r * 0.56, cz + (0.25 if i % 2 else -0.35) * hz),
                 (rr, rr, hz * 0.75), colors[(i + 1) % len(colors)], segs=segs, rings=rings)
    b.sphere((cx, cy, cz + hz * 0.65), (r * 0.55, r * 0.55, hz * 0.6), colors[1 % len(colors)], segs=segs,
             rings=rings)


# ------------------------------------------------------------------------------------------------- new helpers
def snowcap(b, loc, r, h=0.35, color="Snow", seed=0, n=3):
    """Soft snow lumps sitting on top of something (flat-bottomed)."""
    x, y, z = loc
    rnd = random.Random(seed)
    b.sphere((x, y, z), (r, r * 0.92, h), color, segs=12, rings=6, cut_below=z - 0.02)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        rr = r * rnd.uniform(0.35, 0.6)
        b.sphere((x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55, z), (rr, rr, h * 0.8),
                 ("Snow", "FrostLight")[i % 2], segs=10, rings=5, cut_below=z - 0.02)


def icicle(b, top, length, r, color="Ice", cls="paint", alpha=1.0, sides=5):
    """A hanging icicle: a downward cone from `top`."""
    top = Vector(top)
    b.cyl(top - Vector((0, 0, length)), 0.0, length, color, r2=r, segs=sides, cls=cls, alpha=alpha, smooth=False)


def spike(b, base, length, r, color="Ice", direction=(0, 0, 1), sides=5, cls="paint", alpha=1.0):
    """An upward / outward ice spike (cone) from base along direction."""
    d = Vector(direction).normalized()
    b.cyl(Vector(base), r, length, color, r2=0.0, rot=align(d), segs=sides, cls=cls, alpha=alpha, smooth=False)


def ribbon(b, pts, w, color, thick=0.06, cls="neon", n=4):
    """A flat wavy ribbon through control points (for aurora and kelp)."""
    path = catmull([Vector(p) for p in pts], n)
    m = len(path) - 1
    radii = [w * (0.35 + 0.65 * math.sin(math.pi * min(1.0, max(0.0, i / m)) ** 0.8)) for i in range(m + 1)]
    b.tube(path, radii, color, sides=4, sx=1.0, sy=thick / max(w, 1e-3), cls=cls, smooth=False)
    return path
