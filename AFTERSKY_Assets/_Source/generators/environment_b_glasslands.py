"""AFTERSKY - Environment/Glasslands kit (a desert turned to glass by falling stars).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_b_glasslands.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_b_lib import *

CAT = "Environment/Glasslands"
K.define_material("gl_mirror", "metal", "c9cdc8", rough=0.06, wear=0.05, dirt=0.25)
K.define_material("gl_dune_glass", "glass", "b7ae94", rough=0.08)
K.define_material("gl_sand_glass", "glass", "a8946c", rough=0.35)
K.define_material("gl_fulgurite", "stone", "8c7a5c")
K.define_material("gl_fused_dark", "glass", "2e2a2a", rough=0.1)
K.define_material("gl_shard", "glass", "c6d6d4", rough=0.04)
K.define_material("gl_car_paint", "painted", "9a8f7a", rust=0.65)
K.define_material("gl_sign_paint", "painted", "4c5e52", rust=0.5)
K.define_material("gl_column", "concrete", "a39e92")


def glass_pool(R=6.0, h=0.5, seed=0, color="gl_mirror", lobes=(0.22, 0.12), base=0.0):
    """Low, smooth puddle of fused glass (wraps the base of buried ruins)."""
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, TAU) for _ in range(3)]
    m = mound(lambda x, y, u: h * (1 - u ** 2.2) + 0.04,
              lambda t: R * (1 + lobes[0] * math.sin(3 * t + ph[0]) + lobes[1] * math.sin(5 * t + ph[1])),
              nr=8, nt=40, color=color, base=base, skirt=0.04)
    return m


def spire(h, r, sides=6, lean=(0, 0), seed=0, color="crystal", loc=(0, 0, 0), tip=0.78):
    """Faceted glass spire: a jittered prism with a pyramidal tip."""
    rnd = random.Random(seed)
    secs = []
    levels = [(0.0, 1.0), (0.25, 0.95), (0.55, 0.85), (tip, 0.7), (0.93, 0.25), (1.0, 0.02)]
    rot0 = rnd.uniform(0, TAU)
    jit = [rnd.uniform(0.85, 1.15) for _ in range(sides)]
    for (t, s) in levels:
        z = (t - 0.04) * h
        loop = []
        for k in range(sides):
            a = rot0 + TAU * k / sides + 0.05 * t
            rr = r * s * jit[k]
            loop.append((math.cos(a) * rr + lean[0] * t * h, math.sin(a) * rr + lean[1] * t * h, z))
        secs.append(loop)
    ob = loft(secs, color=color, name="spire", hard=True)
    move(ob, loc=loc)
    return ob


def shard(size, seed=0, color="gl_shard", thick=0.18):
    rnd = random.Random(seed)
    o = [(-size * rnd.uniform(0.25, 0.45), 0), (size * rnd.uniform(0.25, 0.45), 0),
         (size * rnd.uniform(0.05, 0.3), size * rnd.uniform(0.7, 1.0)), (-size * rnd.uniform(0.0, 0.15), size * rnd.uniform(1.1, 1.6))]
    ob = slab(o, thick, rot=(90, 0, 0), color=color, name="shard")
    return ob


def dune_faces(ob, crest_fn=None):
    """Mirror on gentle stoss slopes, sandy glass on the steep slip face and the rim."""
    set_face_colors(ob, ["gl_mirror", "gl_dune_glass", "gl_sand_glass"],
                    lambda c, n: 2 if c.z < 0.25 else (0 if n.z > 0.86 else 1))
    return ob


# ------------------------------------------------------------------------------------------------
def mirror_dune_a():
    H = 8.0

    def f(x, y, u):
        d = y - 0.04 * x * x
        if d < 0:
            h = H * max(0.0, 1 + d / 15.0) ** 1.3
        else:
            h = H * max(0.0, 1 - d / 4.2) ** 1.1
        h *= math.exp(-(x / 13.0) ** 4)
        h += 0.06 * math.sin(y * 2.2 + x * 0.4) * (h > 0.3)
        return h
    R = lambda t: 1.0 / math.sqrt((math.cos(t) / 18.5) ** 2 + (math.sin(t) / 17.0) ** 2)
    d = mound(f, R, nr=30, nt=72, color="gl_mirror", name="dune")
    move(d, loc=(0, -3, 0))
    dune_faces(d)
    parts = [d]
    rnd = random.Random(3)
    for i in range(6):   # glass shards weathered out of the slip face
        s = shard(rnd.uniform(0.8, 1.8), seed=i)
        move(s, rot=(rnd.uniform(-30, 30), 0, rnd.uniform(0, 360)), loc=(rnd.uniform(-9, 9), rnd.uniform(3, 9), 0.0))
        parts.append(s)
    export(parts, "Glasslands_Mirror_Dune_A", CAT,
           notes="Crescent (barchan) dune of fused mirror-glass, ~37x34, 8 tall; horns point +Y (downwind). Gentle "
                 "mirror-smooth stoss slope, sandy glass slip face.", roblox="Anchored. Pivot bottom-centre; sink the rim slightly into terrain.")


def mirror_dune_b():
    H = 6.0

    def f(x, y, u):
        cx = 2.2 * math.sin(y / 6.0)
        w = 5.0 + 0.8 * math.sin(y / 4.0 + 1)
        h = H * math.exp(-((x - cx) / w) ** 2) * (1 - u ** 3)
        h += 0.05 * math.sin(x * 2.5 + y * 0.3) * (h > 0.2)
        return h
    R = lambda t: 1.0 / math.sqrt((math.cos(t) / 8.5) ** 2 + (math.sin(t) / 19.0) ** 2)
    d = mound(f, R, nr=26, nt=72, color="gl_mirror", name="dune")
    dune_faces(d)
    parts = [d]
    export(parts, "Glasslands_Mirror_Dune_B", CAT,
           notes="Long seif ridge of mirrored glass, ~17x38, 6 tall, running along Y. Ends taper to the ground so several "
                 "can overlap end to end.", roblox="Anchored. Pivot bottom-centre.")


def glass_spire_tall():
    parts = [spire(28, 2.4, sides=6, lean=(0.06, 0.03), seed=1, color="crystal")]
    rnd = random.Random(2)
    for i in range(5):
        a = TAU * i / 5 + rnd.uniform(-0.3, 0.3)
        r = rnd.uniform(1.8, 3.2)
        parts.append(spire(rnd.uniform(5, 13), rnd.uniform(0.6, 1.2), sides=rnd.choice((5, 6)),
                           lean=(math.cos(a) * 0.25, math.sin(a) * 0.25), seed=i + 5,
                           color=rnd.choice(("crystal", "gl_shard", "gl_fused_dark")), loc=(math.cos(a) * r, math.sin(a) * r, 0)))
    parts.append(glass_pool(4.5, 0.7, seed=3, color="gl_sand_glass"))
    export(parts, "Glasslands_Glass_Spire_Tall", CAT, notes="Single 28-stud faceted glass spire with satellite crystals on a fused base.",
           roblox="Anchored. Pivot bottom-centre.")


def glass_spire_cluster():
    parts = []
    rnd = random.Random(7)
    for i in range(9):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(0, 4.5) if i else 0
        h = rnd.uniform(6, 15) if i else 16
        parts.append(spire(h, rnd.uniform(0.8, 1.6), sides=rnd.choice((5, 6, 7)),
                           lean=(math.cos(a) * rnd.uniform(0.05, 0.35), math.sin(a) * rnd.uniform(0.05, 0.35)), seed=i + 20,
                           color=rnd.choice(("crystal", "crystal", "gl_shard", "gl_fused_dark")), loc=(math.cos(a) * r, math.sin(a) * r, 0)))
    parts.append(glass_pool(6.5, 0.9, seed=8, color="gl_sand_glass"))
    export(parts, "Glasslands_Glass_Spire_Cluster", CAT, notes="Cluster of nine leaning glass spires (6-16 tall) on a fused glass base, ~13 across.",
           roblox="Anchored. Pivot bottom-centre.")


def glass_shard_field():
    parts = [glass_pool(8.5, 0.35, seed=11, color="gl_mirror", lobes=(0.3, 0.15))]
    rnd = random.Random(11)
    for i in range(26):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(0, 8)
        s = shard(rnd.uniform(0.8, 3.2), seed=i + 40, color=rnd.choice(("gl_shard", "gl_shard", "crystal", "gl_fused_dark")),
                  thick=rnd.uniform(0.12, 0.3))
        move(s, rot=(rnd.uniform(-35, 35), rnd.uniform(-20, 20), rnd.uniform(0, 360)), loc=(math.cos(a) * r, math.sin(a) * r, -0.1))
        parts.append(s)
    for i in range(10):   # glass pebbles
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(1, 8.5)
        parts.append(rock(rnd.uniform(0.2, 0.5), loc=(math.cos(a) * r, math.sin(a) * r, 0.25), color="gl_dune_glass", seed=i,
                          subdiv=1, jitter=0.3))
    export(parts, "Glasslands_Glass_Shard_Field", CAT, notes="Patch of upright and tilted glass shards in a mirror puddle, ~18 across. Sharp-looking but walkable.",
           roblox="Anchored. Pivot bottom-centre.")


def star_impact_fulgurite():
    parts = []
    rnd = random.Random(5)
    core = rock(1.6, loc=(0, 0, 1.0), color="gl_fused_dark", seed=4, jitter=0.35)
    parts.append(core)
    for i in range(8):   # fused tubes branching up and out from the strike point
        a = TAU * i / 8 + rnd.uniform(-0.25, 0.25)
        up = rnd.uniform(0.6, 1.3)
        L = rnd.uniform(5, 10)
        pts = [(0, 0, 1.0)]
        for k in range(1, 6):
            t = k / 5
            pts.append((math.cos(a) * L * t * 0.7 + rnd.uniform(-0.4, 0.4), math.sin(a) * L * t * 0.7 + rnd.uniform(-0.4, 0.4),
                        1.0 + up * L * t * (1.2 - 0.5 * t)))
        tb = tube(pts, [0.9, 0.75, 0.6, 0.45, 0.3, 0.12], color="gl_fulgurite", segs=8, smooth=2)
        add_noise(tb, 0.08, scale=2.5, seed=i)
        parts.append(tb)
        if i % 2 == 0:   # side branch
            p0 = pts[2]
            b2 = [p0, (p0[0] + rnd.uniform(-1.5, 1.5), p0[1] + rnd.uniform(-1.5, 1.5), p0[2] + 1.6),
                  (p0[0] + rnd.uniform(-2.5, 2.5), p0[1] + rnd.uniform(-2.5, 2.5), p0[2] + 3.0)]
            tb2 = tube(b2, [0.4, 0.25, 0.08], color="gl_fulgurite", segs=6, smooth=2)
            add_noise(tb2, 0.05, scale=3.0, seed=i + 9)
            parts.append(tb2)
        parts.append(cyl(0.18, 0.1, loc=pts[-1], color="soot", segs=6))   # hollow tip
    for i in range(14):   # star-glass glinting in the fused core
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.2, 1))).normalized()
        parts.append(ico(rnd.uniform(0.08, 0.16), loc=tuple(Vector((0, 0, 1.0)) + d * 1.55), color="glow_stardust", subdiv=1))
    parts.append(glass_pool(5.0, 0.6, seed=6, color="gl_sand_glass"))
    export(parts, "Glasslands_Star_Impact_Fulgurite", CAT,
           notes="Where a star struck the sand: branching fused-sand tubes (fulgurites) up to ~10 tall around a dark glass core "
                 "flecked with faint starlight (_Glow mesh).", roblox="Anchored. _Glow mesh = Neon, very low brightness.")


def star_impact_splash():
    parts = []
    rnd = random.Random(9)
    parts.append(glass_pool(4.0, 0.25, seed=2, color="gl_fused_dark", lobes=(0.08, 0.05)))
    n = 16
    for i in range(n):
        a = TAU * i / n + rnd.uniform(-0.08, 0.08)
        ca, sa = math.cos(a), math.sin(a)
        h = rnd.uniform(2.5, 5.0)
        out = rnd.uniform(5.5, 7.5)
        pts = [(ca * 3.2, sa * 3.2, 0.0), (ca * 3.9, sa * 3.9, h * 0.45), (ca * (out - 1.2), sa * (out - 1.2), h * 0.9),
               (ca * out, sa * out, h * 0.95 - 0.4)]
        pet = tube(pts, [0.9, 0.8, 0.5, 0.08], color=rnd.choice(("crystal", "gl_shard", "gl_dune_glass")), segs=10, smooth=3, flat=0.28)
        parts.append(pet)
        if i % 3 == 0:   # droplet frozen mid-flight on a thread of glass
            tip = Vector(pts[-1])
            drop_p = tip + Vector((ca * 0.8, sa * 0.8, 0.9))
            parts.append(tube([tuple(tip), tuple(drop_p)], [0.1, 0.05], color="gl_shard", segs=5))
            parts.append(sphere(0.25, loc=tuple(drop_p), color="crystal", segs=10, rings=6, scale=(1, 1, 1.3)))
    parts.append(revolve([(3.0, 0.0), (4.4, 0.0), (4.0, 0.9), (3.4, 1.1)], segs=40, color="gl_sand_glass", hard=False))
    export(parts, "Glasslands_Star_Impact_Splash", CAT,
           notes="Molten sand frozen mid-splash: a crown of glass petals (~15 across, up to 5 tall) around a dark glassy crater.",
           roblox="Anchored. Pivot bottom-centre.")


def _car_upper(paint):
    p = []
    p.append(box((6.4, 15.0, 2.2), loc=(0, 0, 2.2), color=paint, bevel=0.45, segments=3))
    p.append(box((6.0, 5.0, 0.6), loc=(0, -4.6, 3.35), rot=(-3, 0, 0), color=paint, bevel=0.25, segments=2))
    p.append(box((5.6, 7.0, 2.2), loc=(0, 1.0, 4.4), color=paint, bevel=0.45, segments=3, taper=(0.86, 0.72)))
    p.append(box((5.0, 0.12, 1.8), loc=(0, -2.25, 4.45), rot=(-38, 0, 0), color="glass_dark"))
    p.append(box((4.8, 0.12, 1.6), loc=(0, 4.15, 4.4), rot=(40, 0, 0), color="glass_dark"))
    for x in (-2.72, 2.72):
        p.append(box((0.1, 5.2, 1.4), loc=(x * 0.98, 1.0, 4.4), rot=(0, 9 if x < 0 else -9, 0), color="glass_dark"))
    p.append(box((4.6, 0.3, 0.15), loc=(0, 1.0, 5.55), color="rust"))   # roof rack bar
    p.append(box((4.6, 0.3, 0.15), loc=(0, 3.0, 5.52), color="rust"))
    return p


def buried_car_roof():
    parts = _car_upper("gl_car_paint")
    for p in parts:
        move(p, rot=(8, -6, 25), loc=(0, 0, -3.4))
        clamp_z(p, 0.0)
    parts.append(box((3.6, 3.0, 0.6), loc=(0.6, 1.4, 0.9), rot=(0, 0, 25), color="gl_dune_glass"))   # sand-glass filling the cabin
    parts.append(glass_pool(9.5, 0.9, seed=4, color="gl_mirror"))
    rnd = random.Random(2)
    for i in range(5):
        s = shard(rnd.uniform(0.6, 1.4), seed=i + 70)
        move(s, rot=(rnd.uniform(-30, 30), 0, rnd.uniform(0, 360)), loc=(rnd.uniform(-7, 7), rnd.uniform(-7, 7), 0))
        parts.append(s)
    export(parts, "Glasslands_Buried_Car_Roof", CAT,
           notes="Roof and windows of an old-world sedan poking ~2.5 studs out of a mirror-glass puddle (~19 across).",
           roblox="Anchored. Pivot bottom-centre.")


def buried_road_sign():
    parts = []
    sign = []
    sign.append(box((11.0, 0.25, 5.2), loc=(0, 0, 9.0), color="gl_sign_paint", bevel=0.05, segments=1))
    sign.append(box((10.4, 0.1, 4.6), loc=(0, -0.15, 9.0), color="gl_sign_paint"))
    for (sx, sz, x, z) in ((10.6, 0.15, 0, 11.35), (10.6, 0.15, 0, 6.65), (0.15, 4.6, -5.2, 9.0), (0.15, 4.6, 5.2, 9.0)):
        sign.append(box((sx, 0.08, sz), loc=(x, -0.22, z), color="paint_white"))       # faded border, no text
    for x in (-3.0, 3.0):
        sign.append(box((0.5, 0.35, 12.5), loc=(x, 0.32, 4.6), color="steel_dark", bevel=0.04, segments=1))
        for z in (7.2, 10.8):
            sign.append(box((0.9, 0.3, 0.4), loc=(x, 0.2, z), color="rust"))
    for i in range(6):   # bullet-like rust holes / dents
        sign.append(cyl(0.12, 0.3, loc=(random.Random(i).uniform(-4.5, 4.5), 0, random.Random(i + 9).uniform(7, 11)),
                        rot=(90, 0, 0), color="soot", segs=6))
    for p in sign:
        move(p, rot=(-14, 9, 18), loc=(0, 0, -4.0))
        clamp_z(p, 0.0)
    parts += sign
    parts.append(glass_pool(7.0, 0.8, seed=5, color="gl_mirror"))
    export(parts, "Glasslands_Buried_Road_Sign", CAT,
           notes="Blank old highway sign (11x5 panel on two posts) leaning out of fused glass, ~9 tall.",
           roblox="Anchored. Pivot bottom-centre.")


def _column(h, r=1.1, seed=0, broken_top=True, color="gl_column"):
    prof = [(r * 1.35, 0), (r * 1.35, 0.6), (r * 1.15, 0.8), (r * 1.05, 1.1)]
    n = 10
    for i in range(n + 1):
        prof.append((r * (1.0 - 0.08 * i / n), 1.1 + (h - 2.4) * i / n))
    if not broken_top:
        prof += [(r * 1.1, h - 1.2), (r * 1.45, h - 0.6), (r * 1.6, h - 0.5), (r * 1.6, h)]
    col = lathe(prof, color=color, segs=32)
    for v in col.data.vertices:   # flutes on the shaft
        if 1.2 < v.co.z < h - 1.3:
            a = math.atan2(v.co.y, v.co.x)
            k = 1 - 0.05 * max(0.0, math.cos(16 * a))
            v.co.x *= k
            v.co.y *= k
    col.data.update()
    out = [col]
    if broken_top:
        rnd = random.Random(seed)
        top = rock(r * 1.05, loc=(0, 0, h - 1.1), color=color, seed=seed, subdiv=2, jitter=0.35, scale=(1, 1, 0.6))
        out.append(top)
    return out


def buried_columns():
    parts = []
    c1 = _column(14, seed=1, broken_top=True)
    for p in c1:
        move(p, rot=(4, 2, 0), loc=(-4, 0, -2.5))
    c2 = _column(13, seed=2, broken_top=False)
    for p in c2:
        move(p, rot=(0, 24, 30), loc=(3.5, 2.0, -3.0))
    seg = _column(5, seed=3, broken_top=True)   # fallen drum
    for p in seg:
        move(p, rot=(90, 0, 70), loc=(1.0, -5.5, 0.4))
    for p in c1 + c2 + seg:
        clamp_z(p, 0.0)
    parts += c1 + c2 + seg
    parts.append(box((6.0, 3.0, 1.4), loc=(-1.5, 4.5, 0.3), rot=(6, 0, 20), color="gl_column", bevel=0.1))   # architrave block
    parts.append(glass_pool(10.5, 1.0, seed=9, color="gl_mirror"))
    rnd = random.Random(4)
    for i in range(8):
        parts.append(chunk((rnd.uniform(0.6, 1.4),) * 2 + (rnd.uniform(0.4, 0.8),), loc=(rnd.uniform(-8, 8), rnd.uniform(-8, 8), 0.4),
                           rot=(rnd.uniform(-20, 20), 0, rnd.uniform(0, 90)), color="gl_column", seed=i))
    export(parts, "Glasslands_Buried_Columns", CAT,
           notes="Fluted columns of an old-world civic building half-sunk in glass: one standing (broken top), one leaning, "
                 "one fallen drum and an architrave block. ~21 across, ~12 tall.", roblox="Anchored. Pivot bottom-centre.")


BUILDERS = [
    ("Glasslands_Mirror_Dune_A", mirror_dune_a),
    ("Glasslands_Mirror_Dune_B", mirror_dune_b),
    ("Glasslands_Glass_Spire_Tall", glass_spire_tall),
    ("Glasslands_Glass_Spire_Cluster", glass_spire_cluster),
    ("Glasslands_Glass_Shard_Field", glass_shard_field),
    ("Glasslands_Star_Impact_Fulgurite", star_impact_fulgurite),
    ("Glasslands_Star_Impact_Splash", star_impact_splash),
    ("Glasslands_Buried_Car_Roof", buried_car_roof),
    ("Glasslands_Buried_Road_Sign", buried_road_sign),
    ("Glasslands_Buried_Columns", buried_columns),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
