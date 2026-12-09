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

