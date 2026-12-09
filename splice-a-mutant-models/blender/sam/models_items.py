"""Shop, developer-product items, currencies and game-pass icon props."""
import math
import bpy
import bmesh
from mathutils import Vector, Matrix
from . import core
from .core import (model, align, catmull, rounded_rect_poly, star_poly, circle_poly)

ICON_VIEW = dict(view=(0.35, -1.0, 0.35))


# --------------------------------------------------------------------------
# local helpers
# --------------------------------------------------------------------------
def _interp(profile, z):
    """radius of a (r, z) profile at height z (linear)."""
    for (r0, z0), (r1, z1) in zip(profile[:-1], profile[1:]):
        if z0 <= z <= z1:
            t = 0.0 if z1 == z0 else (z - z0) / (z1 - z0)
            return r0 + (r1 - r0) * t
    return profile[-1][0] if z > profile[-1][1] else profile[0][0]


def _liquid(m, glass_prof, z0, z1, color, inset=0.06, cls="paint", samples=4, loc=(0, 0, 0)):
    """Liquid volume that follows the inside of a lathe glass profile from z0 to z1."""
    prof = [(0.0, z0)]
    for i in range(samples + 1):
        z = z0 + (z1 - z0) * i / samples
        prof.append((max(_interp(glass_prof, z) - inset, 0.02), z))
    prof.append((0.0, z1))
    return m.lathe(prof, color, loc=loc, segs=24, cls=cls)


def _helix(cx, cy, z0, z1, R, turns, phase, per_turn=16):
    n = max(2, int(turns * per_turn))
    return [Vector((cx + R * math.cos(phase + 2 * math.pi * turns * i / n),
                    cy + R * math.sin(phase + 2 * math.pi * turns * i / n),
                    z0 + (z1 - z0) * i / n)) for i in range(n + 1)]


def _droplet(m, c, s, color="Biomass", face=True):
    """Cute Biomass slime droplet standing on c (base centre), scale s (~2 studs tall at s=1)."""
    c = Vector(c)
    prof = [(0.0, 0.0), (0.55, 0.03), (0.9, 0.25), (1.0, 0.6), (0.93, 0.98), (0.7, 1.35),
            (0.38, 1.7), (0.13, 1.95), (0.0, 2.06)]
    m.lathe(prof, color, loc=c, scale=s, segs=24)
    m.sphere(c + Vector((0.0, 0.0, 0.02)) * s, (0.62 * s, 0.62 * s, 0.05 * s), "BiomassDark", segs=16, rings=4)
    nrm = Vector((-0.488, -0.696, 0.53))
    m.sphere(c + Vector((-0.45, -0.64, 1.18)) * s, (0.13 * s, 0.24 * s, 0.035 * s), "EyeWhite",
             rot=align(nrm, roll=35), segs=12, rings=6)
    if not face:
        return
    for sx in (-1, 1):
        _eye_lite(m, c + Vector((sx * 0.3, -0.86, 0.74)) * s, 0.17 * s, look=(sx * 0.18, -1, 0.06))
        n = Vector((sx * 0.6, -0.8, 0.0)).normalized()
        m.sphere(c + Vector((sx * 0.57, -0.78, 0.52)) * s, (0.14 * s, 0.14 * s, 0.04 * s), "Blush",
                 rot=align(n), segs=12, rings=6)
    pts = []
    for i in range(9):
        t = -1 + 2 * i / 8
        x = 0.17 * t
        z = 0.5 - 0.075 * (1 - t * t)
        y = -math.sqrt(max(0.97 ** 2 - x * x, 0.0)) + 0.005
        pts.append(c + Vector((x, y, z)) * s)
    m.tube(pts, 0.042 * s, "Mouth", sides=8)


def _sparkle(m, loc, r, color="Star", rot=(90, 0, 0)):
    m.extrude(star_poly(r, r * 0.32, 4, rot=90), r * 0.3, color, loc=loc, rot=rot)


def _crescent_poly(R, cx, cy, r, n=28):
    d = math.hypot(cx, cy)
    phi = math.atan2(cy, cx)
    k = (R * R + d * d - r * r) / (2 * R * d)
    a = math.acos(max(-1.0, min(1.0, k)))
    t1, t2 = phi + a, phi - a + 2 * math.pi
    pts = [(R * math.cos(t1 + (t2 - t1) * i / n), R * math.sin(t1 + (t2 - t1) * i / n)) for i in range(n + 1)]
    p1 = (R * math.cos(t1), R * math.sin(t1))
    p2 = (R * math.cos(t2), R * math.sin(t2))
    s1 = math.atan2(p1[1] - cy, p1[0] - cx)
    s2 = math.atan2(p2[1] - cy, p2[0] - cx)
    target = phi + math.pi
    tau = 2 * math.pi
    cw = (s2 - s1) % tau
    if (s2 - target) % tau < cw:
        angs = [s2 - cw * i / n for i in range(1, n)]
    else:
        ccw = (s1 - s2) % tau
        angs = [s2 + ccw * i / n for i in range(1, n)]
    pts += [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in angs]
    return pts


def _outlined_text(m, string, loc, size, depth, color, outline, back=0.14, thick=0.07):
    x, y, z = loc
    _text(m, string, (x, y, z), size, depth, color, bevel=0.03)
    _text(m, string, (x, y + back, z), size, depth * 0.8, outline, bevel=0.0, offset=thick)


def _text(m, string, loc, size, depth, color, rot=(90, 0, 0), bevel=0.03, offset=0.0, res=4, cls="paint"):
    """Like Builder.text but with a lower curve resolution (about 1/3 of the triangles)."""
    cu = bpy.data.curves.new("txt", "FONT")
    cu.body = string
    cu.size = size
    cu.extrude = depth / 2
    cu.bevel_depth = bevel
    cu.bevel_resolution = 1 if bevel > 0 else 0
    cu.offset = offset
    cu.resolution_u = res
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    f = core._default_font()
    if f:
        cu.font = f
    ob = bpy.data.objects.new("txt", cu)
    m.coll.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cu)
    bm = bmesh.new()
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.normal_update()
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4],
                          quad_method="BEAUTY", ngon_method="EAR_CLIP")
    m._xf(bm, loc, rot)
    return m._emit(bm, color, cls, 1.0, smooth=False)


def _eye_lite(m, center, r, look=(0, -1, 0)):
    """Low-poly version of Builder.eye for small / many-copies props."""
    c = Vector(center)
    d = Vector(look).normalized()
    side = d.cross(Vector((0, 0, 1))).normalized()
    u = side.cross(d).normalized()
    m.sphere(c, r, "EyeWhite", segs=14, rings=8)
    rp = r * 0.62
    m.sphere(c + d * (r * 0.86), (rp, rp, rp * 0.36), "Pupil", rot=align(d), segs=14, rings=6)
    m.sphere(c + d * (r * 1.02) + u * (r * 0.26) - side * (r * 0.22), r * 0.2, "EyeWhite", segs=8, rings=5)


BOLT = [(0.18, 1.0), (-0.5, -0.1), (-0.06, -0.1), (-0.22, -1.0), (0.5, 0.12), (0.06, 0.12)]


# --------------------------------------------------------------------------
# Shop
# --------------------------------------------------------------------------
@model("Shop_Stall", "Shop",
       "Specimen Shop stall (~14.5 x 5.4 x 10.3). 6 display spots on the counter (spot-top positions in "
       "manifest meta 'slots', left to right). Shop_Stall_Screen = restock-timer strip under SHOP on the roof sign "
       "(SurfaceGui on its front side). Shop_Stall_Tag1..6 = price tags in front of each spot (SurfaceGui on its front side). "
       "Shop_Stall_Sign = the SHOP sign board. Decorative restock clock on the back wall.")
def shop_stall(m):
    W = 13.0
    # counter
    m.box((0, 0.1, 0.18), (W + 0.3, 3.7, 0.36), "WoodDark", bevel=0.1)
    m.box((0, 0.1, 1.75), (W, 3.4, 3.0), "Wood", bevel=0.2)
    for x, col in ((-4.3, "WoodLight"), (0.0, "LabTeal"), (4.3, "WoodLight")):
        m.box((x, -1.62, 1.75), (3.7, 0.2, 2.1), col, bevel=0.12)
    # biomass drop emblem + stars on the panels
    drop = [(0.62 * math.sin(t) * math.sin(t / 2), 0.85 * math.cos(t))
            for t in [2 * math.pi * i / 28 for i in range(28)]]
    m.extrude(drop, 0.16, "Biomass", loc=(0, -1.78, 1.7), rot=(90, 0, 0), bevel=0.04)
    for x in (-4.3, 4.3):
        m.star((x, -1.76, 1.75), 0.55, 0.14, "Yellow", rot=(90, 0, 0))
    m.box((0, -0.05, 3.42), (W + 0.6, 4.0, 0.42), "Cream", bevel=0.16)
    # six display spots + price tags
    slots = []
    for i in range(6):
        x = -5.25 + i * 2.1
        m.cyl((x, -0.35, 3.62), 0.84, 0.1, "LabTealLight", segs=20, bevel=0.04, bseg=1)
        m.torus((x, -0.35, 3.7), 0.84, 0.07, "LabTeal", segs=20, rsegs=5)
        m.set_group("Shop_Stall_Tag%d" % (i + 1))
        m.box((x, -2.12, 3.18), (1.0, 0.1, 0.5), "OffWhite", bevel=0.04, bseg=1)
        m.set_group(m.name)
        slots.append([round(x, 3), -0.35, 3.72])
    m.meta["slots"] = slots
    # posts: candy-cane fronts, wooden backs
    for sx in (-1, 1):
        x = sx * 6.35
        m.cyl((x, -1.75, 3.6), 0.3, 4.2, "Cream", segs=16)
        pts = [(x + 0.31 * math.cos(a * 0.7854), -1.75 + 0.31 * math.sin(a * 0.7854), 3.7 + a * 0.125)
               for a in range(33)]
        m.tube(pts, 0.09, "Red", sides=5)
        m.cyl((x, 1.6, 3.6), 0.3, 5.0, "WoodLight", segs=16)
    # back wall with the restock-timer screen
    m.box((0, 1.65, 6.05), (12.4, 0.3, 4.9), "WoodLight", bevel=0.12)
    for z in (4.6, 5.6):
        m.box((0, 1.48, z), (12.2, 0.06, 0.08), "Wood", bevel=0.02)
    # big restock clock on the back wall
    m.cyl((0, 1.5, 7.35), 1.12, 0.18, "LabTeal", rot=(90, 0, 0), segs=28, bevel=0.06)
    m.cyl((0, 1.38, 7.35), 0.95, 0.12, "OffWhite", rot=(90, 0, 0), segs=28, bevel=0.04)
    for k in range(12):
        a = 2 * math.pi * k / 12
        m.box((0.75 * math.cos(a), 1.24, 7.35 + 0.75 * math.sin(a)), (0.09, 0.05, 0.09), "LabTealDark", bevel=0.0)
    m.box((0, 1.22, 7.62), (0.12, 0.06, 0.6), "Charcoal", bevel=0.02, bseg=1)
    m.box((0.22, 1.22, 7.35), (0.48, 0.06, 0.12), "Charcoal", bevel=0.02, bseg=1)
    m.sphere((0, 1.2, 7.35), 0.1, "Red", segs=10, rings=6)
    for sx in (-1, 1):
        m.box((sx * 4.4, 1.38, 6.6), (3.0, 0.42, 0.14), "WoodDark", bevel=0.04, bseg=1)
        for j, col in enumerate(("Pink", "Sky", "Lime", "Violet")):
            bx = sx * 4.4 - 1.05 + j * 0.7
            m.lathe([(0, 6.67), (0.2, 6.67), (0.22, 6.95), (0.12, 7.08), (0.12, 7.2), (0, 7.2)],
                    col, loc=(bx, 1.32, 0), segs=12)
    # candy-striped awning (tilted down to the front) with scalloped edge
    tilt = 15.0
    for i in range(7):
        x = -6.0 + i * 2.0
        col = "Red" if i % 2 == 0 else "Cream"
        m.box((x, -0.4, 8.2), (2.0, 5.4, 0.25), col, rot=(tilt, 0, 0), bevel=0.06)
        half = [(math.cos(a) * 1.0, math.sin(a) * 0.62)
                for a in [math.pi + math.pi * k / 12 for k in range(13)]]
        m.extrude(half, 0.2, col, loc=(x, -2.98, 7.56), rot=(90, 0, 0))
    m.tube([(-7.05, -3.0, 7.55), (7.05, -3.0, 7.55)], 0.17, "Cream", sides=12)
    for sx in (-1, 1):
        m.sphere((sx * 7.05, -3.0, 7.55), 0.22, "Red", segs=12, rings=8)
    # SHOP sign on top
    m.set_group("Shop_Stall_Sign")
    m.extrude(rounded_rect_poly(5.8, 3.0, 0.6), 0.3, "RedDark", loc=(0, -0.8, 9.75), rot=(90, 0, 0),
              bevel=0.08, bseg=2)
    m.extrude(rounded_rect_poly(5.25, 2.5, 0.45), 0.2, "Cream", loc=(0, -1.0, 9.75), rot=(90, 0, 0),
              bevel=0.05, bseg=2)
    _text(m, "SHOP", (0, -1.16, 10.3), 1.2, 0.28, "Red", bevel=0.03)
    for sx in (-1, 1):
        m.star((sx * 3.45, -0.95, 10.45), 0.5, 0.2, "Yellow", rot=(90, 0, sx * -12))
    m.box((0, -1.08, 9.22), (4.1, 0.12, 0.98), "LabTeal", bevel=0.06, bseg=1)
    m.set_group("Shop_Stall_Screen")
    m.box((0, -1.16, 9.22), (3.75, 0.08, 0.72), "Screen", bevel=0.02, bseg=1)
    m.set_group(m.name)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.3))


@model("Shop_SpecimenJar", "Shop",
       "Display jar for a shop slot (~2x3 studs). The cute blob inside is a separate placeholder part "
       "(Shop_SpecimenJar_Specimen) - delete it and put the real specimen (scaled ~0.35) inside. "
       "Glass part = Glass material.")
def shop_specimen_jar(m):
    m.cyl((0, 0, 0), 1.0, 0.3, "LabTeal", segs=28, bevel=0.1)
    glass = [(0.78, 0.22), (0.9, 0.3), (0.95, 0.55), (0.95, 2.05), (0.86, 2.28), (0.74, 2.38)]
    m.lathe(glass, "GlassTint", segs=28, cls="glass", alpha=0.3, cap_top=False)
    m.torus((0, 0, 1.92), 0.96, 0.1, "Pink", scale=(1, 1, 0.8), segs=28, rsegs=8)
    m.cyl((0, 0, 2.28), 0.88, 0.42, "LabTeal", segs=28, bevel=0.14)
    m.cyl((0, 0, 2.68), 0.22, 0.12, "LabWhite", segs=12)
    m.sphere((0, 0, 2.9), 0.23, "LabWhite", segs=14, rings=10)
    # placeholder specimen
    m.set_group("Shop_SpecimenJar_Specimen")
    m.lathe([(0, 0.3), (0.44, 0.31), (0.56, 0.45), (0.57, 0.66), (0.47, 0.95), (0.27, 1.16), (0, 1.22)],
            "SlimeMint", segs=24)
    for sx in (-1, 1):
        m.eye((sx * 0.18, -0.43, 0.8), 0.13, look=(sx * 0.15, -1, 0.05))
        m.sphere((sx * 0.36, -0.4, 0.62), (0.08, 0.08, 0.03), "Blush",
                 rot=align((sx * 0.6, -0.8, 0)), segs=10, rings=6)
    pts = [(0.09 * t, -0.545, 0.6 - 0.04 * (1 - t * t)) for t in [-1 + i / 3 for i in range(7)]]
    m.tube(pts, 0.025, "Mouth", sides=6)
    m.meta["render"] = ICON_VIEW


# --------------------------------------------------------------------------
# Items (developer products & currencies)
# --------------------------------------------------------------------------
@model("Item_Catalyst", "Items",
       "Catalyst vial (dev product: guaranteed new trait). Neon magenta liquid; glass vial; DNA wrap.")
def item_catalyst(m):
    glass = [(0.55, 0.05), (0.63, 0.16), (0.66, 0.4), (0.66, 2.15), (0.54, 2.38), (0.44, 2.5)]
    m.lathe(glass, "GlassTint", segs=28, cls="glass", alpha=0.3, cap_top=False)
    _liquid(m, glass, 0.12, 1.85, "Magenta")
    for x, z, r in ((0.2, 0.7, 0.1), (-0.18, 1.15, 0.08), (0.12, 1.5, 0.06)):
        m.sphere((x, -0.38, z), r, "Pink", segs=10, rings=6)
    m.cyl((0, 0, 0.0), 0.7, 0.16, "LabTealDark", segs=28, bevel=0.06)
    for ph, col in ((0.0, "DNA"), (math.pi, "Yellow")):
        m.tube(_helix(0, 0, 0.45, 1.95, 0.71, 1.25, ph), 0.09, col, sides=8)
    m.torus((0, 0, 2.27), 0.56, 0.1, "Gold", segs=24, rsegs=8)
    m.cyl((0, 0, 2.3), 0.44, 0.58, "WoodLight", r2=0.5, segs=20, bevel=0.1)
    _sparkle(m, (0.85, -0.35, 2.55), 0.3)
    _sparkle(m, (-0.85, -0.3, 1.25), 0.2)
    m.meta["render"] = ICON_VIEW


@model("Item_RainbowSerum", "Items",
       "Rainbow Serum flask (dev product: aura up one tier). Rainbow liquid is palette-painted, star stopper.")
def item_rainbow_serum(m):
    glass = [(0.5, 0.0), (0.95, 0.18), (1.15, 0.6), (1.15, 1.05), (0.95, 1.5), (0.5, 1.8),
             (0.36, 1.95), (0.36, 2.6), (0.44, 2.7)]
    m.lathe(glass, "GlassTint", segs=28, cls="glass", alpha=0.28, cap_top=False)
    cols = ["Purple", "Blue", "Green", "Yellow", "Orange", "Red"]
    z0, z1 = 0.06, 1.48
    for i, col in enumerate(cols):
        a = z0 + (z1 - z0) * i / len(cols)
        b = z0 + (z1 - z0) * (i + 1) / len(cols)
        _liquid(m, glass, a, b, col, inset=0.07, samples=2)
    m.torus((0, 0, 2.05), 0.43, 0.09, "Gold", segs=24, rsegs=8)
    m.cyl((0, 0, 2.45), 0.33, 0.48, "WoodLight", r2=0.42, segs=20, bevel=0.1)
    m.star((0, 0, 3.42), 0.58, 0.3, "Gold", rot=(90, 0, 0), bevel=0.06, bseg=2)
    _sparkle(m, (1.1, -0.4, 2.3), 0.28)
    _sparkle(m, (-1.15, -0.3, 1.9), 0.2, "Pink")
    m.meta["render"] = ICON_VIEW


@model("Item_SpecimenCrate", "Items",
       "Specimen Crate (dev product: random specimen). Wooden crate, purple '?' badge, slime drips.")
def item_specimen_crate(m):
    m.box((0, 0, 1.2), (2.3, 2.3, 2.3), "Wood", bevel=0.12)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box((sx * 1.08, sy * 1.08, 1.21), (0.42, 0.42, 2.42), "WoodDark", bevel=0.08)
    for z in (0.21, 2.2):
        m.box((0, -1.08, z), (2.2, 0.42, 0.42), "WoodDark", bevel=0.08)
        m.box((0, 1.08, z), (2.2, 0.42, 0.42), "WoodDark", bevel=0.08)
        m.box((-1.08, 0, z), (0.42, 2.2, 0.42), "WoodDark", bevel=0.08)
        m.box((1.08, 0, z), (0.42, 2.2, 0.42), "WoodDark", bevel=0.08)
    ang = math.degrees(math.atan2(1.6, 1.8))
    for sx in (-1, 1):
        m.box((sx * 1.16, 0, 1.2), (0.12, 2.3, 0.34), "WoodLight", rot=(sx * ang, 0, 0), bevel=0.04)
    m.box((0, 1.16, 1.2), (2.3, 0.12, 0.34), "WoodLight", rot=(0, ang, 0), bevel=0.04)
    m.box((0, 0, 2.38), (2.3, 0.34, 0.12), "WoodLight", rot=(0, 0, 45), bevel=0.04)
    # big question badge
    m.extrude(circle_poly(0.8, 32), 0.16, "Purple", loc=(0, -1.2, 1.2), rot=(90, 0, 0), bevel=0.05)
    _text(m, "?", (0, -1.33, 1.14), 1.65, 0.22, "Yellow", bevel=0.03)
    # slime on the lid, dripping over the front
    m.sphere((-0.4, -0.55, 2.42), (0.85, 0.82, 0.14), "SlimeGreen", segs=24, rings=8)
    for x, z_end in ((-0.78, 1.72), (-0.3, 2.0)):
        m.tube([(x, -1.31, 2.44), (x, -1.34, 2.2), (x, -1.34, z_end)], 0.11, "SlimeGreen", sides=10)
        m.sphere((x, -1.34, z_end - 0.02), 0.15, "SlimeGreen", segs=12, rings=8)
    m.meta["render"] = ICON_VIEW


@model("Item_InstantSplice", "Items",
       "Instant Splice (dev product: finish the current splice). Teal battery with a big lightning bolt.")
def item_instant_splice(m):
    m.cyl((0, 0, 0), 0.86, 0.4, "LabWhite", segs=28, bevel=0.12)
    m.cyl((0, 0, 0.35), 0.8, 1.6, "LabTeal", segs=28)
    m.cyl((0, 0, 1.9), 0.86, 0.4, "LabWhite", segs=28, bevel=0.12)
    m.cyl((0, 0, 2.25), 0.32, 0.3, "Steel", segs=16, bevel=0.08)
    m.extrude(BOLT, 0.26, "OrangeDark", loc=(0, -0.86, 1.15), rot=(90, 0, 0), scale=(1.18, 1.12, 1))
    m.extrude(BOLT, 0.32, "Yellow", loc=(0, -1.0, 1.15), rot=(90, 0, 0), bevel=0.05, bseg=2)
    _sparkle(m, (1.15, -0.3, 2.3), 0.28, "Yellow")
    _sparkle(m, (-1.1, -0.3, 1.7), 0.2, "Yellow")
    m.meta["render"] = ICON_VIEW


@model("Item_ShopReroll", "Items",
       "Shop Reroll (dev product: new stock now). Chunky dice inside a green refresh arrow.")
def item_shop_reroll(m):
    c = Vector((0, 0, 1.65))
    m.box(c, (1.8, 1.8, 1.8), "LabWhite", bevel=0.42, bseg=4)
    o = 0.42

    def pips(normal, offsets, col="Pupil", r=0.16):
        n = Vector(normal)
        u = Vector((1, 0, 0)) if abs(n.x) < 0.5 else Vector((0, 1, 0))
        v = n.cross(u)
        for a, b in offsets:
            m.sphere(c + n * 0.9 + u * a + v * b, (r, r, 0.07), col, rot=align(n), segs=14, rings=6)

    pips((0, -1, 0), [(-o, -o), (o, -o), (0, 0), (-o, o), (o, o)])          # 5 front
    pips((0, 0, 1), [(0, 0)], "Red", r=0.26)                                  # 1 top
    pips((1, 0, 0), [(-o, -o), (0, 0), (o, o)])                               # 3 right
    pips((-1, 0, 0), [(-o, -o), (o, -o), (-o, o), (o, o)])                    # 4 left
    pips((0, 1, 0), [(-o, -o), (o, o)])                                       # 2 back
    R = 1.6
    pts = []
    for i in range(25):
        a = math.radians(35 + (300 - 35) * i / 24)
        pts.append(Vector((R * math.cos(a), 0.3, c.z + R * math.sin(a))))
    m.tube(pts, 0.17, "Green", sides=12)
    a = math.radians(300)
    tan = Vector((-math.sin(a), 0, math.cos(a)))
    m.cone(pts[-1] - tan * 0.05, 0.38, 0.62, "Green", rot=align(tan), segs=14)
    m.sphere(pts[0], 0.17, "Green", segs=12, rings=8)
    m.meta["render"] = ICON_VIEW


@model("Item_Boost2x", "Items",
       "2x Boost potion (dev product: double income 30 min). Neon orange liquid, '2X' label band.")
def item_boost2x(m):
    glass = [(0.6, 0.0), (0.88, 0.08), (0.98, 0.35), (0.98, 1.55), (0.82, 1.85), (0.45, 2.05),
             (0.4, 2.45), (0.48, 2.55)]
    m.lathe(glass, "GlassTint", segs=28, cls="glass", alpha=0.18, cap_top=False)
    _liquid(m, glass, 0.06, 1.6, "OrangeDark")
    m.cyl((0, 0, 0.5), 1.0, 0.72, "Cream", segs=28, cap=False)
    m.torus((0, 0, 0.5), 1.0, 0.05, "Red", segs=28, rsegs=6)
    m.torus((0, 0, 1.22), 1.0, 0.05, "Red", segs=28, rsegs=6)
    _text(m, "2X", (0, -1.05, 0.86), 0.74, 0.18, "Red", bevel=0.02)
    m.torus((0, 0, 2.08), 0.47, 0.09, "Gold", segs=24, rsegs=8)
    m.cyl((0, 0, 2.3), 0.37, 0.5, "WoodLight", r2=0.45, segs=20, bevel=0.1)
    m.extrude(BOLT, 0.14, "Yellow", loc=(0.95, -0.4, 2.35), rot=(90, 0, -10), scale=(0.32, 0.32, 1))
    _sparkle(m, (-1.0, -0.3, 2.0), 0.22, "Yellow")
    m.meta["render"] = ICON_VIEW


@model("Item_DNAShard", "Items",
       "DNA Shard currency (dissolve spares -> shards; 150 = Catalyst). Glass crystal with a pink helix inside.")
def item_dna_shard(m):
    m.crystal((0, 0, 0), 0.58, 2.35, "Crystal", sides=6, tip=0.34, cls="glass", alpha=0.5)
    for ph, col in ((0.0, "DNAPink"), (math.pi, "LabWhite")):
        m.tube(_helix(0, 0, 0.25, 1.5, 0.27, 1.5, ph), 0.075, col, sides=8)
    for k in range(5):
        z = 0.32 + k * 0.28
        a = 2 * math.pi * 1.5 * (z - 0.25) / 1.25
        p = Vector((0.27 * math.cos(a), 0.27 * math.sin(a), z))
        m.tube([p, Vector((-p.x, -p.y, z))], 0.045, "DNAPink", sides=6)
    m.crystal((0.55, 0.12, 0), 0.3, 1.15, "DNAPink", rot=(0, 24, 0))
    m.crystal((-0.52, -0.05, 0), 0.32, 1.35, "CrystalDark", rot=(0, -22, 0))
    m.crystal((0.1, 0.5, 0), 0.24, 0.8, "Crystal", rot=(-25, 0, 0))
    _sparkle(m, (0.75, -0.4, 2.0), 0.24)
    m.meta["render"] = ICON_VIEW


@model("Item_Biomass", "Items",
       "Biomass currency glob (~2 studs). Happy slime droplet; use as pickup / currency icon.")
def item_biomass(m):
    _droplet(m, (0, 0, 0), 1.0)
    _droplet(m, (1.05, -0.35, 0), 0.28, face=False)
    _droplet(m, (-0.95, -0.45, 0), 0.2, face=False)
    m.meta["render"] = ICON_VIEW


@model("Item_DNAHelix", "Items", "Chunky DNA helix on a stand - logo / branding / decor (~3.6 studs tall).")
def item_dna_helix(m):
    m.cyl((0, 0, 0), 0.95, 0.32, "LabTeal", segs=28, bevel=0.1)
    z0, z1, R, turns = 0.3, 3.4, 0.62, 1.25
    for ph, col in ((0.0, "DNA"), (math.pi, "DNAPink")):
        pts = _helix(0, 0, z0, z1, R, turns, ph, per_turn=20)
        m.tube(pts, 0.17, col, sides=12)
        m.sphere(pts[-1], 0.2, col, segs=14, rings=10)
    n = 9
    for k in range(n):
        t = (k + 0.5) / n
        z = z0 + (z1 - z0) * t
        a = 2 * math.pi * turns * t
        pa = Vector((R * math.cos(a), R * math.sin(a), z))
        pb = Vector((-pa.x, -pa.y, z))
        mid = (pa + pb) / 2
        m.tube([pa, mid], 0.09, "Yellow", sides=8)
        m.tube([mid, pb], 0.09, "Lime", sides=8)
    m.meta["render"] = ICON_VIEW


# --------------------------------------------------------------------------
# Game-pass icon props
# --------------------------------------------------------------------------
def _pod(m, x, liquid):
    m.cyl((x, 0, 0.45), 0.72, 0.28, "LabTeal", segs=24, bevel=0.08)
    dome = [(0.62, 0.7), (0.64, 1.45), (0.55, 1.82), (0.35, 2.03), (0.0, 2.1)]
    m.lathe(dome, "GlassTint", loc=(x, 0, 0), segs=24, cls="glass", alpha=0.3, cap_bottom=False)
    m.lathe([(0.0, 0.72), (0.56, 0.72), (0.58, 1.3), (0.0, 1.3)], liquid, loc=(x, 0, 0), segs=24)
    m.torus((x, 0, 0.74), 0.66, 0.07, "LabWhite", segs=24, rsegs=6)


def _badge(m, loc, r, color, text, text_col="EyeWhite", size=None):
    x, y, z = loc
    m.extrude(circle_poly(r + 0.08, 32), 0.14, "EyeWhite", loc=(x, y + 0.05, z), rot=(90, 0, 0))
    m.extrude(circle_poly(r, 32), 0.2, color, loc=(x, y - 0.03, z), rot=(90, 0, 0), bevel=0.05)
    _text(m, text, (x, y - 0.17, z), size or r * 0.95, 0.16, text_col, bevel=0.02)


@model("Icon_ExtraSplicer", "PassIcons", "Game-pass icon prop: Extra Splicer (twin splice pods + x2 badge).")
def icon_extra_splicer(m):
    m.box((0, 0, 0.25), (3.7, 1.7, 0.5), "LabWhite", bevel=0.2)
    m.box((0, -0.86, 0.25), (3.3, 0.06, 0.12), "LabTeal", bevel=0.02)
    _pod(m, -0.98, "HotPink")
    _pod(m, 0.98, "Cyan")
    m.tube(catmull([(-0.98, 0, 2.0), (0, 0, 2.55), (0.98, 0, 2.0)], 8), 0.12, "Steel", sides=10)
    m.sphere((0, 0, 2.5), 0.2, "Biomass", cls="neon", segs=14, rings=10)
    _badge(m, (1.45, -1.05, 2.25), 0.68, "Red", "x2")
    m.meta["render"] = ICON_VIEW


@model("Icon_AutoCollect", "PassIcons", "Game-pass icon prop: Auto-Collect (magnet pulling Biomass globs).")
def icon_auto_collect(m):
    R = Matrix.Rotation(math.radians(-18), 3, "Y")
    T = Vector((0.2, 0.0, 1.55))

    def P(x, z):
        return R @ Vector((x, 0, z)) + T
    pts = [P(-0.72, 0.45), P(-0.72, 0.9)]
    for i in range(1, 12):
        a = math.pi - math.pi * i / 12
        pts.append(P(0.72 * math.cos(a), 0.9 + 0.72 * math.sin(a)))
    pts += [P(0.72, 0.9), P(0.72, 0.45)]
    m.tube(pts, 0.32, "Red", sides=16)
    for x in (-0.72, 0.72):
        m.cyl(P(x, 0.0), 0.33, 0.47, "Silver", rot=R, segs=16, bevel=0.06)
        m.box(P(x, 0.47), (0.72, 0.72, 0.06), "RedDark", rot=R, bevel=0.02)
    _droplet(m, (-0.8, -0.2, 0), 0.4, face=False)
    _droplet(m, (0.62, -0.35, 0), 0.33, face=False)
    _droplet(m, (-0.05, -0.25, 0.55), 0.3, face=False)
    for x, z in ((-0.55, 1.05), (0.45, 1.0)):
        _sparkle(m, (x, -0.45, z), 0.16, "Biomass")
    m.meta["render"] = ICON_VIEW


@model("Icon_OfflineStorage", "PassIcons",
       "Game-pass icon prop: 24h Offline Storage (big biomass jar + sleepy moon + Zz, '24H' label).")
def icon_offline_storage(m):
    m.cyl((0, 0, 0), 1.08, 0.3, "LabTeal", segs=28, bevel=0.1)
    glass = [(0.95, 0.25), (1.0, 0.4), (1.0, 2.0), (0.9, 2.2), (0.8, 2.3)]
    m.lathe(glass, "GlassTint", segs=28, cls="glass", alpha=0.3, cap_top=False)
    _liquid(m, glass, 0.3, 1.75, "Biomass", inset=0.05)
    m.cyl((0, 0, 2.2), 0.92, 0.42, "LabTeal", segs=28, bevel=0.14)
    m.sphere((0, 0, 2.72), 0.2, "LabWhite", segs=12, rings=8)
    m.cyl((0, 0, 0.62), 1.03, 0.62, "Cream", segs=28, cap=False)
    _text(m, "24H", (0, -1.08, 0.92), 0.46, 0.14, "Navy", bevel=0.02)
    # sleepy crescent moon
    mc = Vector((1.45, 0.25, 2.9))
    cx, cy, rr = -0.45, 0.2, 0.85
    m.extrude(_crescent_poly(1.0, cx, cy, rr), 0.36, "Star", loc=mc, rot=(90, 0, 0), bevel=0.08, bseg=2,
              scale=(0.9, 0.9, 1))
    # eye on the thick part of the crescent
    d = math.hypot(cx, cy)
    u = (-cx / d, -cy / d)
    t_in = (-2 * d + math.sqrt(4 * d * d - 4 * (d * d - rr * rr))) / 2
    tm = (t_in + 1.0) / 2 * 0.9
    ex, ez = mc.x + u[0] * tm, mc.z + u[1] * tm
    front = mc.y - 0.2
    pts = [(ex + 0.14 * t, front - 0.01, ez - 0.06 * (1 - t * t)) for t in [-1 + i / 4 for i in range(9)]]
    m.tube(pts, 0.04, "Pupil", sides=6)
    m.sphere((ex + 0.05, front, ez - 0.22), (0.09, 0.03, 0.06), "Blush", segs=10, rings=6)
    _text(m, "Z", (2.55, 0.0, 3.75), 0.5, 0.14, "Blue", bevel=0.02)
    _text(m, "z", (2.9, 0.0, 4.15), 0.38, 0.12, "Blue", bevel=0.02)
    m.meta["render"] = ICON_VIEW


@model("Icon_2xBiomass", "PassIcons", "Game-pass icon prop: 2x Biomass (biomass glob + big 2X).")
def icon_2x_biomass(m):
    _droplet(m, (-0.55, 0.15, 0), 1.15)
    _outlined_text(m, "2X", (1.05, -1.0, 0.75), 1.3, 0.42, "Yellow", "OrangeDark")
    m.meta["render"] = ICON_VIEW


@model("Icon_ExtraTanks", "PassIcons", "Game-pass icon prop: +12 Tank Slots (mini tank with creature + '+12').")
def icon_extra_tanks(m):
    x0 = -0.6
    m.cyl((x0, 0, 0), 1.3, 0.42, "LabWhite", segs=28, bevel=0.14)
    m.torus((x0, 0, 0.21), 1.31, 0.08, "LabTeal", segs=28, rsegs=6)
    m.cyl((x0, 0, 0.42), 1.17, 0.05, "LabTealLight", segs=28)
    m.cyl((x0, 0, 0.42), 1.17, 2.0, "GlassTint", segs=28, cls="glass", alpha=0.3)
    m.cyl((x0, 0, 2.38), 1.3, 0.36, "LabWhite", segs=28, bevel=0.13)
    m.lathe([(0.9, 2.7), (0.85, 2.88), (0.6, 3.08), (0.0, 3.18)], "LabTeal", loc=(x0, 0, 0), segs=28)
    m.sphere((x0, 0, 3.35), 0.19, "Biomass", cls="neon", segs=12, rings=8)
    for a in (45, 135, 225, 315):
        m.cyl((x0 + 1.22 * math.cos(math.radians(a)), 1.22 * math.sin(math.radians(a)), 0.4), 0.08, 2.0,
              "Steel", segs=8)
    # little creature inside
    m.lathe([(0, 0.47), (0.55, 0.48), (0.68, 0.65), (0.68, 0.9), (0.55, 1.25), (0.3, 1.48), (0, 1.53)],
            "Lilac", loc=(x0, 0, 0), segs=24)
    for sx in (-1, 1):
        m.eye((x0 + sx * 0.22, -0.55, 1.05), 0.15, look=(sx * 0.15, -1, 0.05))
    _outlined_text(m, "+12", (1.15, -1.3, 0.8), 1.0, 0.38, "Green", "GreenDark", back=0.12)
    m.meta["render"] = ICON_VIEW


@model("Icon_VIP", "PassIcons", "Game-pass icon prop: VIP Lab (gold crown on a velvet pillow + VIP plate).")
def icon_vip(m):
    m.box((0, 0, 0.3), (2.7, 2.7, 0.6), "Velvet", bevel=0.28, bseg=3)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.sphere((sx * 1.3, sy * 1.3, 0.35), 0.14, "Gold", segs=10, rings=8)
    # crown
    m.cyl((0, 0, 0.55), 1.12, 0.9, "Gold", segs=32, bevel=0.08)
    m.torus((0, 0, 0.6), 1.14, 0.1, "GoldDark", segs=32, rsegs=8)
    m.torus((0, 0, 1.43), 1.14, 0.09, "GoldLight", segs=32, rsegs=8)
    m.sphere((0, 0, 1.45), (0.98, 0.98, 0.55), "Velvet", segs=24, rings=10, cut_below=1.45)
    for i in range(6):
        a = math.radians(-90 + i * 60)
        d = Vector((math.cos(a) * 0.22, math.sin(a) * 0.22, 1.0))
        base = Vector((math.cos(a) * 0.95, math.sin(a) * 0.95, 1.38))
        m.cone(base, 0.34, 0.95, "Gold", rot=align(d), segs=12)
        m.sphere(base + d.normalized() * 0.98, 0.16, "GoldLight", segs=12, rings=8)
    m.ico((0, -1.16, 1.0), (0.28, 0.14, 0.33), "Red", subdiv=1)
    for i, col in ((1, "Blue"), (-1, "Green")):
        a = math.radians(-90 + i * 50)
        m.ico((math.cos(a) * 1.15, math.sin(a) * 1.15, 1.0), 0.16, col, subdiv=1)
    # VIP plate
    m.extrude(rounded_rect_poly(2.6, 0.95, 0.3), 0.3, "Purple", loc=(0, -1.5, 0.5), rot=(90, 0, 0),
              bevel=0.07, bseg=2)
    _text(m, "VIP", (0, -1.7, 0.5), 0.72, 0.2, "GoldLight", bevel=0.02)
    m.meta["render"] = ICON_VIEW
