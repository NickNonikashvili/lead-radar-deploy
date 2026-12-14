"""
World redesign kit: shared building blocks for the new world models.

Style: an overgrown bio-lab outpost. Chunky and bevelled like before (it is still a game for kids on
phones), but the colours move towards the creatures: warm concrete, graphite steel, bone panels and
verdigris trim, mossy greens, with small neon accents in each district's colour. No candy stripes,
bunting or stars; nothing floats over a walkway.

Every helper takes the Builder first. Units are studs, Z up, the model's front faces -Y.
"""
import math

from mathutils import Vector, Matrix

from .core import align, catmull, circle_poly, rounded_rect_poly

# district accents (neon swatches)
ACCENT = dict(hub="NeonCyan", labs="NeonGreen", market="NeonGreen", lucky="NeonGold", lucky2="NeonMagenta",
              fame="NeonPurple", hatch="NeonPink", dock="NeonBlue", sim="NeonCyan", wilds="NeonOrange")


def rotz(deg):
    return Matrix.Rotation(math.radians(deg), 3, "Z")


def v(*a):
    return Vector(a)


def plinth(b, loc, size, color="Slab", trim="SlabDark", lip=0.25, bevel=0.3):
    """A slab with a darker lip: the base of almost everything."""
    x, y, z = loc
    w, d, h = size
    b.box((x, y, z + h * 0.5), (w, d, h), trim, bevel=bevel)
    b.box((x, y, z + h + lip * 0.5 - 0.02), (w - lip * 2.2, d - lip * 2.2, lip), color, bevel=lip * 0.45)
    return z + h + lip


def round_plinth(b, loc, r, h, color="Slab", trim="SlabDark", segs=32, lip=0.25):
    x, y, z = loc
    b.cyl((x, y, z), r, h, trim, segs=segs, bevel=min(0.3, h * 0.4))
    b.cyl((x, y, z + h - 0.02), r - lip * 1.1, lip, color, segs=segs, bevel=lip * 0.4)
    return z + h + lip - 0.02


def beam(b, p0, p1, w, color, d=None, bevel=0.12, roll=0.0, cls="paint", alpha=1.0):
    """Square-section beam from p0 to p1 (centres)."""
    p0, p1 = Vector(p0), Vector(p1)
    L = (p1 - p0).length
    rot = align(p1 - p0, roll)
    mid = (p0 + p1) / 2
    b.box(mid, (w, d or w, L), color, rot=rot, bevel=bevel, cls=cls, alpha=alpha)


def rod(b, p0, p1, r, color, segs=10, cls="paint", alpha=1.0):
    p0, p1 = Vector(p0), Vector(p1)
    b.cyl(p0, r, (p1 - p0).length, color, rot=align(p1 - p0), segs=segs, cls=cls, alpha=alpha)


def post(b, loc, h, w, color="Graphite", cap="Verdigris"):
    x, y, z = loc
    b.box((x, y, z + h / 2), (w, w, h), color, bevel=min(0.18, w * 0.2))
    if cap:
        b.box((x, y, z + h + 0.15), (w * 1.25, w * 1.25, 0.3), cap, bevel=0.1)


def glow_strip(b, p0, p1, w, color, d=None):
    beam(b, p0, p1, w, color, d=d, bevel=w * 0.3, cls="neon")


def neon(b, fn, *a, **kw):
    kw["cls"] = "neon"
    return fn(*a, **kw)


def pipe(b, pts, r, color="Graphite", coupling="Verdigris", n=4, couplings=True):
    pts = [Vector(p) for p in pts]
    path = catmull(pts, n) if len(pts) > 2 else pts
    b.tube(path, r, color, sides=10)
    if couplings:
        for p in (pts[0], pts[-1]):
            b.sphere(p, r * 1.35, coupling, segs=10, rings=6)


def vine(b, pts, r=0.18, pod_color="NeonMint", pods=4, stem="MossDark", pod_r=0.32, n=5):
    """A creeping vine with a few glowing pods. pts: control points (world)."""
    path = catmull([Vector(p) for p in pts], n)
    b.tube(path, [r * (1.0 - 0.5 * i / max(1, len(path) - 1)) for i in range(len(path))], stem, sides=6)
    if pods:
        step = max(1, len(path) // (pods + 1))
        for i in range(step, len(path) - 1, step):
            b.sphere(path[i] + Vector((0, 0, -pod_r * 0.6)), pod_r, pod_color, cls="neon", segs=8, rings=6)


def moss(b, loc, r, color="MossDark", n=4, seed=0, flat=0.45):
    """A few flattened lumps of moss (sits on top of things)."""
    x, y, z = loc
    for i in range(n):
        a = (seed * 1.7 + i * 2.39996)
        rr = r * (0.55 + 0.45 * ((i * 37 + seed * 11) % 7) / 6.0)
        ox, oy = math.cos(a) * r * 0.6, math.sin(a) * r * 0.6
        b.sphere((x + ox, y + oy, z), (rr, rr * 0.9, rr * flat), color if i % 2 == 0 else "Moss", segs=12, rings=6,
                 cut_below=z - 0.02)


def board(b, loc, w, h, color="Graphite", trim="Verdigris", depth=0.5, group=None, face="Screen", inset=0.35):
    """A sign board: frame + a flat face. If group is given the face goes in that group (for a SurfaceGui)."""
    x, y, z = loc
    b.box((x, y, z), (w, depth, h), trim, bevel=0.14)
    old = b.group
    if group:
        b.set_group(group)
    b.box((x, y - depth * 0.5 - 0.03, z), (w - inset * 2, 0.08, h - inset * 2), face, bevel=0.02)
    b.set_group(old)


def neon_text(b, s, loc, size, color, depth=0.25, rot=(90, 0, 0), font=None):
    return b.text(s, loc, size, depth, color, rot=rot, cls="neon", bevel=0.02, font=font)


def hazard_band(b, loc, w, d, h, n=8, a="Hazard", c="GraphiteDark"):
    """Alternating stripes along X (a machine's front skirt)."""
    x, y, z = loc
    sw = w / n
    for i in range(n):
        b.box((x - w / 2 + sw * (i + 0.5), y, z + h / 2), (sw * 0.98, d, h), a if i % 2 == 0 else c, bevel=0.03)


def hex_pad(b, loc, r, h, color="Verdigris", ring="NeonGreen", trim="GraphiteDark"):
    x, y, z = loc
    b.cyl((x, y, z), r, h, trim, segs=6, bevel=0.12)
    b.cyl((x, y, z + h - 0.02), r * 0.9, 0.18, color, segs=6, bevel=0.06)
    if ring:
        b.torus((x, y, z + h + 0.16), r * 0.72, 0.09, ring, rot=(0, 0, 30), segs=6, rsegs=4, cls="neon")
    return z + h + 0.16


def dome(b, loc, r, color="GlassGreen", alpha=0.45, cls="glass", sz=1.0, segs=24):
    x, y, z = loc
    b.sphere((x, y, z), (r, r, r * sz), color, cls=cls, alpha=alpha, segs=segs, rings=12, cut_below=z)


def helix(b, base, r, h, turns, strand_r, colA="Panel", colB="Panel", rung_cols=("NeonCyan", "NeonGreen"),
          rung_every=1.6, steps_per_turn=24, phase=0.0, rung_r=None):
    """Double helix around a vertical axis starting at base."""
    bx, by, bz = base
    n = max(8, int(turns * steps_per_turn))
    A, B = [], []
    for i in range(n + 1):
        t = i / n
        a = phase + t * turns * 2 * math.pi
        z = bz + t * h
        A.append(Vector((bx + math.cos(a) * r, by + math.sin(a) * r, z)))
        B.append(Vector((bx + math.cos(a + math.pi) * r, by + math.sin(a + math.pi) * r, z)))
    b.tube(A, strand_r, colA, sides=8)
    b.tube(B, strand_r, colB, sides=8)
    k = 0
    nr = int(h / rung_every)
    for j in range(1, nr):
        t = j / nr
        a = phase + t * turns * 2 * math.pi
        z = bz + t * h
        pa = Vector((bx + math.cos(a) * r, by + math.sin(a) * r, z))
        pb = Vector((bx + math.cos(a + math.pi) * r, by + math.sin(a + math.pi) * r, z))
        mid = (pa + pb) / 2
        col = rung_cols[k % len(rung_cols)]
        rod(b, pa, mid, rung_r or strand_r * 0.45, col, segs=6, cls="neon")
        rod(b, mid, pb, rung_r or strand_r * 0.45, rung_cols[(k + 1) % len(rung_cols)], segs=6, cls="neon")
        k += 1


def railing(b, p0, p1, h=2.4, post_every=4.0, color="Graphite", top="Verdigris", r=0.16):
    p0, p1 = Vector(p0), Vector(p1)
    L = (p1 - p0).length
    n = max(1, int(round(L / post_every)))
    for i in range(n + 1):
        p = p0 + (p1 - p0) * (i / n)
        rod(b, p, p + Vector((0, 0, h)), r, color, segs=8)
    rod(b, p0 + Vector((0, 0, h)), p1 + Vector((0, 0, h)), r * 1.25, top, segs=8)
    rod(b, p0 + Vector((0, 0, h * 0.5)), p1 + Vector((0, 0, h * 0.5)), r * 0.8, color, segs=6)


def ring_railing(b, c, R, z, h=2.4, n=16, color="Graphite", top="Verdigris", r=0.16, gap=None):
    cx, cy = c
    for i in range(n):
        a = 2 * math.pi * i / n
        if gap and abs(((math.degrees(a) - gap[0] + 180) % 360) - 180) < gap[1]:
            continue
        p = Vector((cx + math.cos(a) * R, cy + math.sin(a) * R, z))
        rod(b, p, p + Vector((0, 0, h)), r, color, segs=8)
    b.torus((cx, cy, z + h), R, r * 1.25, top, segs=max(24, n * 2), rsegs=6)


def tapered_trunk(b, pts, r0, r1, color="TimberDark", sides=10):
    path = catmull([Vector(p) for p in pts], 5)
    n = len(path)
    b.tube(path, [r0 + (r1 - r0) * (i / (n - 1)) ** 0.8 for i in range(n)], color, sides=sides)
    return path


def canopy(b, c, r, colors=("Frond", "FrondDark", "Moss"), n=5, flat=0.55, seed=0):
    cx, cy, cz = c
    b.sphere((cx, cy, cz), (r, r, r * flat), colors[0], segs=18, rings=10)
    for i in range(n):
        a = seed + i * 2.39996
        rr = r * (0.5 + 0.18 * (i % 3))
        b.sphere((cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62, cz - r * flat * 0.25 + (i % 2) * r * 0.2),
                 (rr, rr, rr * flat * 1.1), colors[(i + 1) % len(colors)], segs=14, rings=8)


def glass_panel_wall(b, x0, x1, y, z0, z1, mullion=4.0, frame="Graphite", glass="GlassTint", alpha=0.35,
                     t=0.35, gap=None):
    """A glass wall along X at depth y between x0..x1 and heights z0..z1. gap=(xa, xb) leaves an opening."""
    n = max(1, int(round((x1 - x0) / mullion)))
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    for x in xs:
        if gap and gap[0] + 0.01 < x < gap[1] - 0.01:
            continue
        b.box((x, y, (z0 + z1) / 2), (0.45, t * 1.6, z1 - z0), frame, bevel=0.1)
    b.box(((x0 + x1) / 2, y, z1), (x1 - x0 + 0.45, t * 1.8, 0.5), frame, bevel=0.12)
    b.box(((x0 + x1) / 2, y, z0 + 0.2), (x1 - x0 + 0.45, t * 1.8, 0.4), frame, bevel=0.1)
    for i in range(n):
        xa, xb = xs[i], xs[i + 1]
        if gap and xa >= gap[0] - 0.01 and xb <= gap[1] + 0.01:
            continue
        b.box(((xa + xb) / 2, y, (z0 + z1) / 2), (xb - xa - 0.3, t * 0.5, z1 - z0 - 0.6), glass, cls="glass",
              alpha=alpha, bevel=0.02)


def panel_wall(b, x0, x1, y, z0, z1, t=0.6, frame="Graphite", panel="Panel", seam="PanelDark", every=4.0):
    """A solid wall along X: bone panels between graphite posts."""
    n = max(1, int(round((x1 - x0) / every)))
    b.box(((x0 + x1) / 2, y, (z0 + z1) / 2), (x1 - x0, t, z1 - z0), panel, bevel=0.08)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        b.box((x, y, (z0 + z1) / 2), (0.5, t + 0.25, z1 - z0 + 0.1), frame, bevel=0.1)
    b.box(((x0 + x1) / 2, y, z1 + 0.1), (x1 - x0 + 0.5, t + 0.35, 0.45), frame, bevel=0.12)
    b.box(((x0 + x1) / 2, y, z0 + 0.6), (x1 - x0, t + 0.1, 0.25), seam, bevel=0.05)


def rotate_parts(b, start, M, pivot=(0, 0, 0)):
    """Rotate every part emitted since index `start` about pivot (for building things sideways)."""
    piv = Vector(pivot)
    T = Matrix.Translation(piv) @ M.to_4x4() @ Matrix.Translation(-piv)
    for ob in b.parts[start:]:
        ob.data.transform(T)


def translate_parts(b, start, off):
    T = Matrix.Translation(Vector(off))
    for ob in b.parts[start:]:
        ob.data.transform(T)
