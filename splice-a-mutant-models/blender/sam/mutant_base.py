"""
Shared helpers + the BODY CONTRACT for mutant bodies.

A body builder  fn(m) -> Ctx  builds the body with m.sphere/m.tube/... (front = -Y,
standing on z = 0, about 3-4 studs tall, fits inside a 5-stud-wide tank) and returns
a Ctx that tells the traits where to go:

  bvh         m.bvh([shell parts])  - ONLY the main body shell(s), used for ray casts
  color/dark/light   palette names of the main body colour + darker/lighter variants
  head_c, head_r     head centre (Vector) and approximate head radius (scales head traits)
  s                  overall body scale for back/tail traits (1.0 = Blob size)
  foot = (cx, cy, rx, ry)   footprint ellipse on the ground (slime, cloud, auras)
  waist_z, waist_c=(cx, cy) height + centre of the frost ring / tentacles
  spine   [(core, dir), ...]  3-4 rays hitting the back midline, head -> tail
  back_l, back_r, wings, tail   (core, dir) rays for those traits
  glow_spots [(core, dir), ...] 4 rays for glowing freckles
optional head angles (theta from up, phi: 0 front, +90 right, 180 back):
  horn_ang=(th, ph)  eyes3=[(th, ph) x3]  antenna_ang  hat_ang  unicorn_ang  cosmic_side=+-1
Rays are cast from far outside back toward `core`, so they land on the outer surface.

Body features that sit where a trait goes (own halo, horns, wings, tail) are built inside
`with body_slot(m, "<slot>"):` so a trait in that slot replaces them (slots: see TRAIT_INFO).
"""
import math
from mathutils import Vector, Matrix
from .core import (align, catmull, bezier, star_poly, circle_poly, heart_poly, lerp, smoothstep,
                   rounded_rect_poly)

UP = Vector((0, 0, 1))
FWD = Vector((0, -1, 0))
SIDE = Vector((1, 0, 0))

# ==========================================================================
# helpers
# ==========================================================================
class body_slot:
    """`with body_slot(m, "halo"): ...` builds a body feature (the Angel's own halo,
    the Demon's tiny horns, ...) as its own part, BodySlot_<slot>. It is shown unless
    the mutant has a trait in that slot, so traits replace it instead of doubling up."""

    def __init__(self, m, slot):
        self.m, self.slot = m, slot

    def __enter__(self):
        self.old = self.m.group
        self.m.set_group("BodySlot_" + self.slot)
        return self

    def __exit__(self, *exc):
        self.m.set_group(self.old)
        return False


class Ctx(dict):
    __getattr__ = dict.get


def surf(ctx, core, d):
    """Outermost body-surface point along ray core -> d, and its normal."""
    core = Vector(core)
    d = Vector(d).normalized()
    hit, nrm, _, _ = ctx.bvh.ray_cast(core + d * 40.0, -d, 80.0)
    if hit is None:
        return core + d, d
    if nrm.dot(d) < 0:
        nrm = -nrm
    return hit, nrm.normalized()


def front_hit(ctx, x, z):
    """Surface point seen from the front at (x, z)."""
    hit, nrm, _, _ = ctx.bvh.ray_cast(Vector((x, -40.0, z)), Vector((0, 1, 0)), 80.0)
    if hit is None:
        return Vector((x, -1, z)), FWD.copy()
    if nrm.y > 0:
        nrm = -nrm
    return hit, nrm.normalized()


def head_dir(theta, phi):
    """Direction on the head: theta from straight up, phi 0=front, 90=right(+X), 180=back."""
    t, p = math.radians(theta), math.radians(phi)
    return (UP * math.cos(t) + (FWD * math.cos(p) + SIDE * math.sin(p)) * math.sin(t)).normalized()


def head_anchor(ctx, theta, phi):
    return surf(ctx, ctx.head_c, head_dir(theta, phi))


def tangent_frame(n):
    n = Vector(n).normalized()
    ref = UP if abs(n.dot(UP)) < 0.9 else FWD
    t1 = n.cross(ref).normalized()
    t2 = n.cross(t1).normalized()
    return t1, t2


def clamp_z(ob, zmin):
    for v in ob.data.vertices:
        if v.co.z < zmin:
            v.co.z = zmin


def face_eye(m, ctx, x, z, r, sink=0.38, look_up=0.06, spread=0.3):
    P, N = front_hit(ctx, x, z)
    c = P - N * (r * sink)
    look = (N * spread + FWD * (1 - spread) + UP * look_up).normalized()
    m.eye(c, r, look=look)
    return c


def decal(m, ctx, P, N, r, color, flat=0.16, lift=0.01, segs=16, cls="paint"):
    """Flattened ellipsoid lying on the surface (cheeks, spots, highlights)."""
    rr = r if hasattr(r, "__len__") else (r, r)
    return m.sphere(P + N * lift, (rr[0], rr[1], max(rr[0], rr[1]) * flat), color, rot=align(N),
                    segs=segs, rings=max(6, segs // 2), cls=cls)


def cheeks(m, ctx, x, z, r=0.2):
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * x, z)
        decal(m, ctx, P, N, (r, r * 0.72), "Blush", flat=0.22, lift=0.0)


def smile(m, ctx, cz, half_w, depth, r=0.06, color="Mouth", n=9, cx=0.0):
    pts = []
    for i in range(n):
        u = -1 + 2 * i / (n - 1)
        x = cx + u * half_w
        z = cz - depth * (1 - u * u)
        P, N = front_hit(ctx, x, z)
        pts.append(P + N * (r * 0.25))
    radii = [r * (0.55 + 0.45 * math.sin(math.pi * (i / (n - 1)) ** 1.0)) for i in range(n)]
    m.tube(pts, radii, color, sides=8)
    return pts


def soft_spike(m, base, d, r, h, color, segs=12):
    prof = [(r, -0.1 * h), (r * 0.95, h * 0.12), (r * 0.6, h * 0.55), (r * 0.28, h * 0.86),
            (r * 0.1, h * 0.98), (0, h)]
    m.lathe(prof, color, loc=base, rot=align(d), segs=segs)


def leaf_poly(L, w_up, w_dn, n=14):
    up, dn = [], []
    for i in range(n + 1):
        s = i / n
        x = L * s
        up.append((x, w_up * math.sin(math.pi * s ** 0.75) * (1 - 0.15 * s)))
        dn.append((x, -w_dn * math.sin(math.pi * s ** 0.75)))
    return up + list(reversed(dn[1:-1]))

def look_rot_face(n):
    """Rotation whose local +Z points along n (for flat shapes facing outward)."""
    return align(n)


def ring_pts(cx, cy, rx, ry, z, n=48, a0=0.0, a1=360.0):
    out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        out.append(Vector((cx + math.cos(a) * rx, cy + math.sin(a) * ry, z)))
    return out



# ==========================================================================
# v0.3 COOL-CREATURE STYLE
# Smaller fierce eyes (slit or glowing), fangs, claws, horns, armour plates, sharp
# spikes, toothy maws and neon accents. No blush, no smiles, no googly eyes.
# ==========================================================================
def taper(n, r0, r1=0.0, power=1.0):
    """n radii going from r0 to r1."""
    return [r0 + (r1 - r0) * (i / (n - 1)) ** power for i in range(n)]


def fierce_eye(m, ctx, P, N, r, sx, iris="NeonYellow", style="slit", lid=None, sink=0.42,
               tilt=16.0, fwd=0.72):
    """Small almond eye set into the surface at P (normal N). sx = -1 for the eye on the model's
    left (-X), +1 on its right. The outer corners lift, so the face looks fierce. lid = palette
    colour of a heavy upper lid (usually ctx.dark)."""
    P, N = Vector(P), Vector(N).normalized()
    c = P - N * (r * sink)
    look = (N * (1.0 - fwd) + FWD * fwd).normalized()
    m.eye(c, r, look=look, style=style, iris=iris, tilt=sx * tilt, lid_color=lid)
    return c


def face_eyes(m, ctx, x, z, r, iris="NeonYellow", style="slit", lid=None, **kw):
    """A pair of fierce eyes seen from the front at (+-x, z)."""
    out = []
    for sx in (-1, 1):
        P, N = front_hit(ctx, sx * x, z)
        out.append(fierce_eye(m, ctx, P, N, r, sx, iris=iris, style=style, lid=lid, **kw))
    return out


def brow_ridge(m, ctx, x, z, r, color, w=1.0):
    """Angled bony ridge over each eye, inner end low (gives a scowl without brows)."""
    for sx in (-1, 1):
        pts = []
        for k in range(5):
            t = k / 4.0                                   # 0 inner .. 1 outer
            P, N = front_hit(ctx, sx * (x - r * 0.9 * w + t * r * 1.9 * w), z + r * (0.55 + 0.45 * t))
            pts.append(P + N * r * 0.08)
        m.tube(pts, taper(5, r * 0.26, r * 0.12), color, sides=8)


def fang(m, P, d, length, r, color="Bone", bend=(0, 0, 0), sides=8):
    """Curved pointed tooth from P along d, bending toward `bend`."""
    P, d, b = Vector(P), Vector(d).normalized(), Vector(bend)
    pts = catmull([P - d * r * 0.5, P + d * length * 0.45 + b * length * 0.06,
                   P + d * length + b * length * 0.22], 3)
    m.tube(pts, taper(len(pts), r, 0.0, 1.15), color, sides=sides)


def teeth_row(m, pts, down, size, color="Bone", every=1, sides=6):
    """Sharp teeth hanging from a polyline (a lip) toward `down`."""
    down = Vector(down).normalized()
    for i, p in enumerate(pts):
        if i % every:
            continue
        m.cone(Vector(p) - down * size * 0.2, size * 0.42, size, color, rot=align(down), segs=sides,
               smooth=False)


def maw(m, ctx, cz, half_w, depth=0.1, cx=0.0, gap=0.11, teeth=7, tooth=0.17, lower=True,
        gum="Maw", tooth_color="Bone", n=11, lip=None):
    """A wide, slightly frowning slit mouth across the front with sharp teeth (top and bottom).
    lip = palette colour of thin lips around it (default ctx.dark)."""
    mid, nrm, us = [], [], []
    for i in range(n):
        u = -1 + 2 * i / (n - 1)
        P, N = front_hit(ctx, cx + u * half_w, cz + depth * (u * u) - depth * 0.3)
        mid.append(P)
        nrm.append(N)
        us.append(u)
    open_ = [gap * (0.3 + 0.7 * (1 - u * u)) for u in us]
    m.tube([p + nn * 0.01 for p, nn in zip(mid, nrm)], [o * 0.5 for o in open_], gum, sides=8)
    lc = lip or ctx.dark or gum
    m.tube([p + nn * 0.03 + UP * o * 0.5 for p, nn, o in zip(mid, nrm, open_)], [o * 0.16 + 0.012 for o in open_],
           lc, sides=6)
    m.tube([p + nn * 0.03 - UP * o * 0.5 for p, nn, o in zip(mid, nrm, open_)], [o * 0.16 + 0.012 for o in open_],
           lc, sides=6)
    k = max(2, teeth)
    for j in range(k):
        t = (j + 0.5) / k
        i = min(n - 2, int(t * (n - 1)))
        f = t * (n - 1) - i
        p = mid[i].lerp(mid[i + 1], f)
        nn = nrm[i].lerp(nrm[i + 1], f).normalized()
        o = open_[i] * (1 - f) + open_[i + 1] * f
        sz = tooth * (0.75 + 0.25 * (1 - abs(2 * t - 1)))
        m.cone(p + nn * (o * 0.3) + UP * o * 0.45, sz * 0.36, sz, tooth_color,
               rot=align((-UP + nn * 0.25).normalized()), segs=6, smooth=False)
        if lower and j % 2 == 1:
            m.cone(p + nn * (o * 0.3) - UP * o * 0.45, sz * 0.3, sz * 0.7, tooth_color,
                   rot=align((UP + nn * 0.25).normalized()), segs=6, smooth=False)
    return mid


def horn(m, base, d, length, r, color, curl=(0, 0, 1), amount=0.5, ridges=0, ridge_color=None,
         sides=10, n=5):
    """Tapered horn: starts along d, curls toward `curl`. ridges = number of rings."""
    base, d, c = Vector(base), Vector(d).normalized(), Vector(curl).normalized()
    pts = catmull([base - d * r * 0.6, base + d * length * 0.4,
                   base + d * length * 0.75 + c * length * amount * 0.35,
                   base + d * length * (0.9 - amount * 0.25) + c * length * amount], n)
    rad = taper(len(pts), r, 0.0, 1.25)
    m.tube(pts, rad, color, sides=sides)
    for k in range(ridges):
        i = 1 + int((len(pts) - 3) * (k + 0.5) / ridges)
        t = (pts[i + 1] - pts[i - 1]).normalized()
        m.torus(pts[i], rad[i] * 0.98, rad[i] * 0.16, ridge_color or color, rot=align(t), segs=14, rsegs=5)
    return pts


def claw(m, base, d, length, r, color="Claw", bend=(0, 0, -1), sides=7):
    """Hooked talon."""
    base, d, b = Vector(base), Vector(d).normalized(), Vector(bend).normalized()
    pts = catmull([base - d * r * 0.4, base + d * length * 0.55 + b * length * 0.08,
                   base + d * length * 0.9 + b * length * 0.45], 3)
    m.tube(pts, taper(len(pts), r, 0.0, 1.1), color, sides=sides)


def spike(m, base, d, r, h, color, sides=5, cls="paint"):
    """Hard faceted spike (low-poly cone, flat shaded)."""
    d = Vector(d).normalized()
    m.cone(Vector(base) - d * h * 0.12, r, h, color, rot=align(d), segs=sides, smooth=False, cls=cls)


def plate(m, P, N, size, color, thick=0.09, sides=6, roll=0.0, lift=0.0, bevel=0.03):
    """Armour plate: a bevelled flat hexagon (or any n-gon) lying on the surface at P."""
    sx, sy = size if hasattr(size, "__len__") else (size, size)
    P, N = Vector(P), Vector(N).normalized()
    m.extrude(circle_poly(1.0, sides), thick, color, loc=P + N * (thick * 0.25 + lift),
              rot=align(N, roll), bevel=min(bevel, thick * 0.4), scale=(sx, sy, 1.0))


def shell_plates(m, ctx, core, dirs, size, color, **kw):
    """One plate per ray (core -> d) on the body surface."""
    for d in dirs:
        P, N = surf(ctx, core, d)
        plate(m, P, N, size, color, **kw)


def crest(m, ctx, rays, r, h, color, shrink=0.15, sides=5, lean=0.35):
    """Row of sharp dorsal spikes on surface rays (head -> tail)."""
    for i, (core, d) in enumerate(rays):
        P, N = surf(ctx, core, d)
        f = 1.0 - shrink * i
        spike(m, P, (N + Vector((0, 1, 0)) * lean).normalized(), r * f, h * f, color, sides=sides)


def neon_line(m, pts, r, color):
    m.tube(pts, r, color, sides=6, cls="neon")


def surf_line(ctx, core, d0, d1, n=6, lift=0.02):
    """Points along the body surface, sweeping the ray direction from d0 to d1."""
    out = []
    d0, d1 = Vector(d0).normalized(), Vector(d1).normalized()
    for i in range(n):
        P, N = surf(ctx, core, d0.lerp(d1, i / (n - 1)).normalized())
        out.append(P + N * lift)
    return out


def leg(m, hip, knee, foot, r, color, toes=3, toe_len=0.22, claw_color="Claw", toe_dir=None,
        joint=True, sides=10):
    """Lean jointed leg ending in clawed toes on the ground (foot z ~ 0)."""
    hip, knee, foot = Vector(hip), Vector(knee), Vector(foot)
    th = catmull([hip, (hip + knee) / 2 + (knee - hip).normalized() * 0.02, knee], 3)
    m.tube(th, taper(len(th), r, r * 0.72), color, sides=sides)
    m.tube([knee, (knee + foot) / 2, foot + Vector((0, 0, r * 0.35))], taper(3, r * 0.72, r * 0.5), color,
           sides=sides)
    if joint:
        m.sphere(knee, r * 0.74, color, segs=12, rings=8)
    fwd = Vector(toe_dir).normalized() if toe_dir else FWD
    side = fwd.cross(UP).normalized()
    m.sphere(foot + Vector((0, 0, r * 0.3)), (r * 0.62, r * 0.62, r * 0.42), color, segs=12, rings=8)
    for k in range(toes):
        a = (k - (toes - 1) / 2) * 0.55
        d = (fwd + side * a).normalized()
        claw(m, foot + d * r * 0.4 + Vector((0, 0, r * 0.32)), (d - UP * 0.15).normalized(), toe_len,
             r * 0.22, claw_color)
