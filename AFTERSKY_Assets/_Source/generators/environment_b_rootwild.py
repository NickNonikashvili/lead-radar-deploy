"""AFTERSKY - Environment/Rootwild kit (forest grown over a city, the canopy highway, the World Tree).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_b_rootwild.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_b_lib import *

CAT = "Environment/Rootwild"
K.define_material("rw_bark_giant", "bark_big", "4c4339", scale=0.3)
K.define_material("rw_bark_branch", "bark_big", "4a4137", scale=0.45, stretch=(1, 0.2, 1))
K.define_material("rw_bark_branch_x", "bark_big", "4a4137", scale=0.45, stretch=(0.2, 1, 1))
K.define_material("rw_bark_world", "bark_big", "554a3e", scale=0.22, moss=0.7)
K.define_material("rw_bark", "bark", "463c31")
K.define_material("rw_bark_old", "bark", "3a322a")
K.define_material("rw_lichen", "plant", "7d8466")
K.define_material("rw_fungus", "plant", "8f7d5e")
K.define_material("rw_fungus_dark", "plant", "5e4c3a")
K.define_material("rw_concrete", "concrete", "5a5852")
K.define_material("rw_concrete_stain", "concrete", "4d4e45")
K.define_material("rw_concrete_dark", "concrete", "43423e")
K.define_material("rw_moss", "plant", "3f5530")
K.define_material("rw_leaf", "plant", "4f6a38")
K.define_material("rw_leaf_dark", "plant", "34482a")
K.define_material("rw_root_tip", "plant", "9a8d6e")


# ------------------------------------------------------------------------------------------------
# shared organic pieces
# ------------------------------------------------------------------------------------------------
def surface_root(p0, p1, r=0.6, seed=0, color="rw_bark", bumps=3):
    rnd = random.Random(seed)
    a, b = Vector(p0), Vector(p1)
    pts = []
    for i in range(bumps + 2):
        t = i / (bumps + 1)
        p = a.lerp(b, t)
        side = Vector((-(b - a).y, (b - a).x, 0)).normalized() * rnd.uniform(-1.0, 1.0)
        pts.append(tuple(p + side + Vector((0, 0, r * 0.4))))
    ob = tube(pts, [r * (1 - 0.6 * i / (bumps + 1)) for i in range(bumps + 2)], color=color, segs=8, smooth=3,
              flat=0.7, name="sroot")
    clamp_z(ob, 0.0)
    return ob


def fungus_shelf(loc, facing, R=1.0, color="rw_fungus", tilt=8, layers=1, seed=0):
    """Bracket fungus: a half-disc shelf facing direction `facing` (deg about Z)."""
    out = []
    for i in range(layers):
        rr = R * (1 - 0.22 * i)
        prof = [(0.05, -0.08 * rr), (rr * 0.95, -0.05 * rr), (rr, 0.02 * rr), (rr * 0.8, 0.16 * rr),
                (rr * 0.35, 0.25 * rr), (0.05, 0.28 * rr)]
        sh = revolve(prof, -80, 80, segs=14, color=color, hard=False, name="shelf")
        for v in sh.data.vertices:  # wavy rim
            a = math.atan2(v.co.y, v.co.x)
            v.co.z += 0.06 * rr * math.sin(a * 7 + seed)
        sh.data.update()
        move(sh, rot=(0, -tilt, facing), loc=(loc[0], loc[1], loc[2] - i * R * 0.45))
        out.append(sh)
        und = revolve([(0.05, -0.1 * rr), (rr * 0.9, -0.07 * rr), (rr * 0.9, -0.04 * rr), (0.05, -0.04 * rr)],
                      -76, 76, segs=12, color="rw_fungus_dark", hard=False, name="gills")
        move(und, rot=(0, -tilt, facing), loc=(loc[0], loc[1], loc[2] - i * R * 0.45))
        out.append(und)
    return out


def fern(loc=(0, 0, 0), n=12, L=2.6, seed=0, color="rw_leaf", scale=1.0):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        a = 360 * i / n + rnd.uniform(-12, 12)
        Li = L * rnd.uniform(0.7, 1.15) * scale
        f = frond(Li, 0.28 * Li, arch=0.38 * Li, color=color if rnd.random() > 0.25 else "rw_leaf_dark",
                  droop=rnd.uniform(0.2, 0.8), serr=rnd.randint(5, 8), name="frond")
        move(f, rot=(rnd.uniform(-8, 8), -rnd.uniform(20, 45), a), loc=loc)
        out.append(f)
    for i in range(2):  # fiddleheads
        a = rnd.uniform(0, TAU)
        out.append(torus(0.12 * scale, 0.035 * scale, arc=270, seg=10, seg2=5, color="rw_leaf",
                         loc=(loc[0] + math.cos(a) * 0.2, loc[1] + math.sin(a) * 0.2, loc[2] + 0.6 * scale),
                         rot=(90, 0, math.degrees(a))))
        out.append(tube([(loc[0], loc[1], loc[2]), (loc[0] + math.cos(a) * 0.2, loc[1] + math.sin(a) * 0.2,
                                                    loc[2] + 0.5 * scale)], 0.035 * scale, color="rw_leaf", segs=5))
    return out


def moss_patch(loc, R=1.5, h=0.15, seed=0, color="rw_moss"):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, TAU) for _ in range(3)]
    m = mound(lambda x, y, u: h * (1 - u * u) + 0.03,
              lambda t: R * (1 + 0.25 * math.sin(3 * t + ph[0]) + 0.12 * math.sin(5 * t + ph[1])),
              nr=4, nt=16, color=color, skirt=0.02)
    move(m, loc=loc)
    return m


def leaf_litter(cx, cy, z, w, d, n, seed=0, size=(0.35, 0.7)):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        c = rnd.choice(["leaf_dead", "leaf_dead", "rw_leaf_dark", "dirt"])
        out.append(leaf_slab(rnd.uniform(*size), c,
                             loc=(cx + rnd.uniform(-w / 2, w / 2), cy + rnd.uniform(-d / 2, d / 2), z + 0.02),
                             rot=(rnd.uniform(-10, 10), rnd.uniform(-10, 10), rnd.uniform(0, 360))))
    return out


def foliage_clump(center, R, seed=0, color="rw_leaf_dark", cards=None, card_color="rw_leaf", squash=0.7):
    """Leaf mass: a dark irregular core broken up by outward-facing leaf-spray cards."""
    rnd = random.Random(seed)
    c = Vector(center)
    out = [rock(R * 0.8, loc=center, color=color, seed=seed, subdiv=2, jitter=0.45, scale=(1, 1, squash))]
    n = cards if cards is not None else int(10 + 9 * R)
    n = int(n * 1.6)
    for i in range(n):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.5, 1.0)))
        if d.length < 0.2:
            continue
        d.normalize()
        p = c + Vector((d.x * R, d.y * R, d.z * R * squash)) * rnd.uniform(0.72, 1.08)
        sp = leaf_spray(R * rnd.uniform(0.28, 0.42), card_color if rnd.random() > 0.35 else color,
                        lobes=rnd.choice((4, 5)), seed=i + seed * 31)
        move(sp, rot=(rnd.uniform(-35, 35), rnd.uniform(-35, 35), rnd.uniform(0, 360)))
        orient(sp, d + Vector((0, 0, 0.6)), loc=tuple(p))
        out.append(sp)
    return out


def branch(points, radii, color="rw_bark_branch", seed=0, segs=20, moss=True, noise=0.25):
    b = tube(points, radii, color=color, segs=segs, smooth=4, name="branch")
    add_noise(b, noise, scale=0.4, seed=seed)
    out = [b]
    if moss:
        out.append(cap_layer(b, "rw_moss", thresh=0.62, thick=0.1, lift=0.03, noise_amt=0.1, seed=seed, ragged=0.3))
    return out


TRUNK_R = 10.0


def trunk_details(H, seed, R=TRUNK_R, n_shelf=2, n_vine=2):
    rnd = random.Random(seed)
    out = []
    for i in range(n_shelf):
        a = rnd.uniform(0, 360)
        z = rnd.uniform(H * 0.25, H * 0.75)
        rr = R * 1.0
        out += fungus_shelf((math.cos(math.radians(a)) * rr, math.sin(math.radians(a)) * rr, z), a,
                            R=rnd.uniform(2.2, 3.2), layers=rnd.randint(2, 3), seed=i + seed)
        sx, sy = math.cos(math.radians(a)) * (rr + 1.5), math.sin(math.radians(a)) * (rr + 1.5)
        out += hanging_strands([(sx + rnd.uniform(-1, 1), sy + rnd.uniform(-1, 1), z - 0.2) for _ in range(5)],
                               lambda r: r.uniform(1.5, 4.0), r=0.09, color="rw_lichen", seed=i, sway=0.3)
    for i in range(n_vine):  # creeper spiralling up the bark
        a0 = rnd.uniform(0, TAU)
        pts = []
        for k in range(9):
            t = k / 8
            a = a0 + t * rnd.uniform(1.2, 2.2)
            pts.append((math.cos(a) * (R + 0.35), math.sin(a) * (R + 0.35), 0.5 + t * (H - 1.0)))
        out += vine(pts, r=0.38, color="rw_bark_old", leaves=34, leaf_color="rw_leaf_dark", seed=seed + i, leaf_size=1.4)
    return out


def concrete_box(x0, x1, y0, y1, z0, z1, color="rw_concrete", bevel=0.06):
    return box((x1 - x0, y1 - y0, z1 - z0), loc=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), color=color,
               bevel=bevel, segments=1)


def window_frame(cx, cy, z0, w, h, rotz, depth=0.8, color="rust", glass=True, seed=0):
    """Rusted steel window frame with a few broken pane shards, centred on the wall plane."""
    rnd = random.Random(seed)
    out = []
    t = 0.18
    for (dx, dz, sx, sz) in ((0, 0, w, t), (0, h, w, t), (-w / 2, h / 2, t, h), (w / 2, h / 2, t, h), (0, h / 2, t * 0.7, h)):
        b = box((sx, depth * 0.3, sz), loc=(dx, 0, z0 + dz), color=color)
        out.append(b)
    if glass:
        for i in range(2):
            sh = slab(jag([(0, 0), (w * 0.42, 0), (w * 0.3, h * rnd.uniform(0.2, 0.5)), (0.1, h * rnd.uniform(0.3, 0.6))],
                          0.15, seed + i), 0.05, rot=(90, 0, 0),
                      loc=(-w / 2 + 0.1 + i * w / 2, 0, z0 + 0.1), color="glass_dark")
            out.append(sh)
    for o in out:
        move(o, rot=(0, 0, rotz), loc=(cx, cy, 0))
    return out


def ruin_walls(S, H, wall_t, openings_fn, jag_top=None, seed=0, color="rw_concrete"):
    """Four walls of a square footprint S x S (centred), height H. openings_fn(side)->[(x0,x1,z0,z1)] along the
    wall (0..L). jag_top(side, x)->max height for broken tops. Returns walls + frames."""
    rnd = random.Random(seed)
    out = []
    for side in range(4):
        L = S if side % 2 == 0 else S - 2 * wall_t
        ops = openings_fn(side)

        def make(x0, x1, z0, z1, side=side, L=L):
            if jag_top:
                z1 = min(z1, jag_top(side, (x0 + x1) / 2))
                if z1 - z0 < 0.3:
                    return None
            b = box((x1 - x0, wall_t, z1 - z0), loc=((x0 + x1) / 2 - L / 2, 0, (z0 + z1) / 2),
                    color=rnd.choice((color, color, "rw_concrete_stain")), bevel=0.05, segments=1)
            return b
        pieces = wall_pieces(L, H, ops, make)
        rot = (0, 90, 180, 270)[side]
        off = S / 2 - wall_t / 2
        for pc in pieces:
            move(pc, loc=(0, -off, 0))
            move(pc, rot=(0, 0, rot))
            out.append(pc)
        for k, (x0, x1, z0, z1) in enumerate(ops):
            if z0 > 0.5 and (not jag_top or jag_top(side, (x0 + x1) / 2) > z1):
                fr = window_frame((x0 + x1) / 2 - L / 2, -off, z0, x1 - x0, z1 - z0, 0, depth=wall_t,
                                  glass=rnd.random() > 0.4, seed=seed + side * 7 + k)
                for f in fr:
                    move(f, rot=(0, 0, rot))
                out += fr
    return out


# ------------------------------------------------------------------------------------------------
# GIANT TREES
# ------------------------------------------------------------------------------------------------
def giant_trunk_root_flare():
    H = 30.0
    parts = []
    tr = bark_column(lambda z: TRUNK_R + 2.2 * math.exp(-z / 3.0), H, nz=26, segs=96, seed=1, color="rw_bark_giant")
    parts.append(tr)
    rnd = random.Random(4)
    n = 7
    for i in range(n):
        a = TAU * i / n + rnd.uniform(-0.2, 0.2)
        parts.append(buttress_fin(a, TRUNK_R * 0.8, TRUNK_R + rnd.uniform(9.0, 10.0), rnd.uniform(13, 17),
                                  w0=rnd.uniform(3.0, 3.8), seed=i, color="rw_bark_giant"))
        r1 = TRUNK_R + rnd.uniform(8.5, 9.5)
        parts.append(surface_root((math.cos(a) * (r1 - 2), math.sin(a) * (r1 - 2), 0),
                                  (math.cos(a + 0.1) * (r1 + 1.5), math.sin(a + 0.1) * (r1 + 1.5), 0),
                                  r=1.0, seed=i, color="rw_bark", bumps=2))
    for i in range(7):
        a = TAU * (i + 0.5) / 7 + rnd.uniform(-0.2, 0.2)
        r1 = TRUNK_R + rnd.uniform(5, 8)
        parts.append(surface_root((math.cos(a) * (TRUNK_R + 1.5), math.sin(a) * (TRUNK_R + 1.5), 0),
                                  (math.cos(a + 0.35) * r1, math.sin(a + 0.35) * r1, 0), r=rnd.uniform(0.6, 1.0), seed=i + 20))
    for i in range(6):
        a = rnd.uniform(0, TAU)
        r = TRUNK_R + rnd.uniform(5, 9)
        parts.append(moss_patch((math.cos(a) * r, math.sin(a) * r, 0), R=rnd.uniform(1.5, 2.8), seed=i))
    for i in range(4):
        a = TAU * (i + 0.5) / 7 + rnd.uniform(-0.15, 0.15)
        r = TRUNK_R + rnd.uniform(4.5, 7)
        parts += fern((math.cos(a) * r, math.sin(a) * r, 0.05), n=10, L=2.4, seed=i)
    # dark knot hollow between two fins
    a = TAU * 0.5 / 7
    hx, hy = math.cos(a) * (TRUNK_R + 1.6), math.sin(a) * (TRUNK_R + 1.6)
    parts.append(sphere(1.0, loc=(hx, hy, 3.4), scale=(0.6, 1.5, 2.4), color="soot", segs=12, rings=8))
    lip = torus(1.6, 0.5, loc=(hx, hy, 3.4), rot=(0, 90, math.degrees(a)), color="rw_bark_old", seg=16, seg2=8,
                scale=(1.5, 1, 1))
    parts.append(lip)
    parts += trunk_details(H, 7, R=TRUNK_R + 0.4, n_shelf=2, n_vine=1)
    export(parts, "Rootwild_Giant_Trunk_Root_Flare", CAT, origin=(0, 0, 0),
           notes=f"Giant tree base. Trunk radius {TRUNK_R} at the top (z={H}); stack Rootwild_Giant_Trunk_Section_* on top "
                 "without rotating them. Buttress roots span ~40 studs.",
           roblox="Anchored. Pivot at ground level on the trunk axis. Stack trunk sections at +30 studs.")


def giant_trunk_section_a():
    H = 36.0
    parts = [bark_column(lambda z: TRUNK_R, H, nz=28, segs=96, seed=2, color="rw_bark_giant", sway=0.8, lump=1.1)]
    rnd = random.Random(11)
    for i in range(2):  # burls
        a = rnd.uniform(0, TAU)
        z = rnd.uniform(10, 26)
        parts.append(rock(rnd.uniform(2.2, 3.0), loc=(math.cos(a) * (TRUNK_R - 0.4), math.sin(a) * (TRUNK_R - 0.4), z),
                          color="rw_bark_giant", seed=i + 5, scale=(1, 1, 1.5), subdiv=3, jitter=0.3))
    parts += trunk_details(H, 3, n_shelf=3, n_vine=2)
    export(parts, "Rootwild_Giant_Trunk_Section_A", CAT, origin=(0, 0, 0),
           notes=f"Stackable giant trunk section, radius {TRUNK_R}, height {H}. The bark pattern at both ends is identical "
                 "across all trunk sections, so stack them without rotation for seamless joints.",
           roblox="Anchored. Pivot on the trunk axis at the bottom face; stack every 36 studs.")


def giant_trunk_section_b_branch():
    H = 36.0
    parts = [bark_column(lambda z: TRUNK_R, H, nz=28, segs=96, seed=5, color="rw_bark_giant", sway=0.6, lump=1.0)]
    # branch junction collar + stub that Rootwild_Branch_Platform attaches to (end centre at x=15, z=24)
    parts += branch([(5, 0, 17.5), (9, 0, 20.5), (12, 0, 23.0), (15, 0, 24.0)], [6.5, 5.6, 4.5, 4.0],
                    color="rw_bark_branch_x", seed=3, segs=24, noise=0.3)
    collar = torus(5.6, 1.6, loc=(10.2, 0, 21.6), rot=(0, 62, 0), color="rw_bark_giant", seg=24, seg2=10)
    add_noise(collar, 0.3, 0.5)
    parts.append(collar)
    parts.append(cyl(3.7, 0.4, loc=(15.0, 0, 24.0), rot=(0, 90, 0), color="wood_light", segs=24))  # cut face rings
    parts += trunk_details(H, 9, n_shelf=2, n_vine=1)
    export(parts, "Rootwild_Giant_Trunk_Section_B_Branch", CAT, origin=(0, 0, 0),
           notes=f"Stackable giant trunk section (radius {TRUNK_R}, height {H}) with a branch stub. Stub end centre at "
                 "(15, 0, 24) from the pivot, radius 4, facing +X: attach Rootwild_Branch_Platform there (rotate it -90 deg about Z).",
           roblox="Anchored. Pivot on the trunk axis at the bottom face.")


def giant_trunk_crown_fork():
    H = 14.0
    parts = [bark_column(lambda z: TRUNK_R - 0.08 * z, H, nz=12, segs=96, seed=8, color="rw_bark_giant",
                         ends_match=True, lump=0.6)]
    rnd = random.Random(3)
    for i, (a, lean, top) in enumerate(((0.3, 9, 36), (2.4, 8, 38), (4.4, 10, 33))):
        ca, sa = math.cos(a), math.sin(a)
        pts = [(ca * 2.5, sa * 2.5, 6), (ca * 4.0, sa * 4.0, 14), (ca * lean * 0.8, sa * lean * 0.8, 24),
               (ca * lean, sa * lean, top)]
        parts += branch(pts, [6.2, 5.2, 3.6, 2.4], color="rw_bark_giant", seed=i, segs=24, moss=True, noise=0.3)
        parts += foliage_clump((ca * lean, sa * lean, top + 1.0), 3.8, seed=i + 40)
        # side limbs with leaf clumps
        for j in range(2):
            b = rnd.uniform(-0.9, 0.9)
            z0 = rnd.uniform(18, 28)
            p0 = (ca * lean * 0.85, sa * lean * 0.85, z0)
            p1 = (ca * lean * 1.4 + math.cos(a + b) * 6, sa * lean * 1.4 + math.sin(a + b) * 6, z0 + 5)
            parts.append(tube([p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, z0 + 3.2), p1], [1.0, 0.7, 0.35],
                              color="rw_bark", segs=10, smooth=3))
            parts += foliage_clump(p1, rnd.uniform(2.6, 3.4), seed=i * 3 + j)
    export(parts, "Rootwild_Giant_Trunk_Crown_Fork", CAT, origin=(0, 0, 0),
           notes=f"Top of a giant tree: trunk radius {TRUNK_R} at the bottom splits into three leaders with cut tops "
                 "(radius ~2.3) where canopy clusters or branch platforms can be added.",
           roblox="Anchored. Stack on the last trunk section.")


def branch_platform():
    pts = [(0, -0.5, 0), (0, 10, 0.6), (0.6, 20, 1.6), (-0.3, 30, 2.4), (0.4, 39, 3.6)]
    parts = branch(pts, [4.0, 3.5, 2.9, 2.2, 1.2], color="rw_bark_branch", seed=2, segs=22, noise=0.3)
    rnd = random.Random(7)
    for i, (y, side) in enumerate(((13, 1), (22, -1), (31, 1))):
        p0 = (side * 1.5, y, 1.5)
        p1 = (side * 9, y + 5, 6.5)
        parts.append(tube([p0, (side * 5, y + 2.2, 4.3), p1], [1.1, 0.8, 0.35], color="rw_bark", segs=10, smooth=3))
        parts += foliage_clump(p1, 3.0, seed=i + 4, cards=30)
    parts += foliage_clump((0.6, 40.5, 4.5), 3.4, seed=9, cards=30)
    for i in range(3):
        y = rnd.uniform(6, 30)
        parts += fungus_shelf((3.3 - y * 0.03, y, 0.2), 0, R=1.4, layers=2, seed=i)
    parts += hanging_strands([(rnd.uniform(-2, 2), rnd.uniform(4, 34), -2.2) for _ in range(10)],
                             lambda r: r.uniform(2, 6), r=0.1, color="rw_lichen", seed=4)
    export(parts, "Rootwild_Branch_Platform", CAT, origin=(0, 0, 0),
           notes="Walkable giant branch, ~40 long along +Y, radius 4 at the attach end (pivot = centre of that end). "
                 "Attach to Rootwild_Giant_Trunk_Section_B_Branch's stub or bury the end in a trunk.",
           roblox="Anchored. Players walk along the mossy top.")


# ------------------------------------------------------------------------------------------------
# CANOPY HIGHWAY
# ------------------------------------------------------------------------------------------------
def _deck_common(L, W, broken=False):
    parts = []
    jprof = [(-1.0, 0), (1.0, 0), (0.85, 0.28), (0.36, 0.95), (0.3, 2.7), (-0.3, 2.7), (-0.36, 0.95), (-0.85, 0.28)]
    if not broken:
        parts.append(box((W + 0.6, L, 1.8), loc=(0, 0, 3.2), color="rw_concrete", bevel=0.12))
        parts.append(box((W - 0.2, L, 0.3), loc=(0, 0, 4.2), color="asphalt", bevel=0.05))
        for x in (-9.5, 0, 9.5):
            parts.append(box((3.0, L - 0.1, 2.4), loc=(x, 0, 1.25), color="rw_concrete_dark", bevel=0.15, taper=(1.15, 1)))
    else:
        out = [(-W / 2 - 0.3, -L / 2), (W / 2 + 0.3, -L / 2), (W / 2 + 0.3, L / 2 - 6), (W / 2 - 4, L / 2 - 2),
               (W / 2 - 9, L / 2 + 1), (2, L / 2 - 1), (-4, L / 2 + 2), (-9, L / 2 - 1), (-W / 2 - 0.3, L / 2 - 4)]
        o2 = jag(out[2:] + [out[0]], 0.5, seed=3, closed=False)
        outline = [out[0], out[1]] + o2[:-1]
        parts.append(slab(outline, 1.8, loc=(0, 0, 3.2), color="rw_concrete"))
        inner = [(x * 0.985 if abs(x) > 1 else x, y - 0.25) for (x, y) in outline]
        parts.append(slab(inner, 0.3, loc=(0, 0, 4.2), color="asphalt"))
        for x, l in ((-9.5, L - 3), (0, L - 2), (9.5, L - 8)):
            parts.append(box((3.0, l, 2.4), loc=(x, -L / 2 + l / 2, 1.25), color="rw_concrete_dark", bevel=0.15,
                             taper=(1.15, 1)))
        rnd = random.Random(2)
        for i in range(18):
            x = rnd.uniform(-W / 2 + 1, W / 2 - 1)
            ymax = max(y for (xx, y) in outline if abs(xx - x) < 4) if any(abs(xx - x) < 4 for (xx, y) in outline) else L / 2 - 3
            parts.append(rebar((x, ymax - 0.8, rnd.uniform(2.6, 3.8)), (rnd.uniform(-0.3, 0.3), 1, rnd.uniform(-0.6, 0.2)),
                               rnd.uniform(1.5, 3.5), seed=i))
    parts.append(box((W - 3.6, 0.3, 0.08), loc=(0, -L / 2 + 0.15, 4.36), color="steel_dark"))
    return parts, jprof


def canopy_highway_deck():
    L, W = 40.0, 28.0
    parts, prof = _deck_common(L, W)
    parts.append(box((W - 3.6, 0.3, 0.08), loc=(0, L / 2 - 0.15, 4.36), color="steel_dark"))
    for x in (-12.6, 12.6):
        parts.append(box((0.35, L - 0.6, 0.04), loc=(x, 0, 4.36), color="paint_white"))
    for y in range(-18, 19, 9):
        parts.append(box((0.3, 4.0, 0.04), loc=(-0.2, y, 4.36), color="paint_yellow"))
    for side in (-1, 1):
        for k in range(3):
            y0 = -L / 2 + k * (L / 3) + L / 6
            if side == 1 and k == 2:
                continue
            parts.append(slab(prof, L / 3 - 0.25, rot=(90, 0, 0), loc=(side * (W / 2 - 0.4), y0, 4.3), color="rw_concrete"))
    for k in range(4):
        parts.append(rebar((W / 2 - 0.4 + (k % 2) * 0.3 - 0.15, L / 6 + 2 + k * 2.5, 4.3), (0.3, 0.2, 1), 1.4, seed=k))
    rnd = random.Random(5)
    for i in range(8):
        x = rnd.choice([-1, 1]) * rnd.uniform(9, 12.5)
        parts.append(moss_patch((x, rnd.uniform(-18, 18), 4.32), R=rnd.uniform(1.0, 2.6), h=0.1, seed=i))
    parts += leaf_litter(0, 0, 4.36, W - 4, L - 2, 50, seed=3)
    parts += leaf_litter(11.5, 0, 4.36, 3, L - 2, 30, seed=4)
    parts += leaf_litter(-11.5, 0, 4.36, 3, L - 2, 30, seed=5)
    for i in range(6):
        parts.append(chunk((rnd.uniform(0.5, 1.2), rnd.uniform(0.5, 1.2), rnd.uniform(0.3, 0.6)),
                           loc=(rnd.uniform(-11, 11), rnd.uniform(-18, 18), 4.55), rot=(0, 0, rnd.uniform(0, 90)), seed=i))
    r = tube([(15.5, -6, -1.0), (14.6, -5.5, 5.5), (12.8, -5, 7.2), (10.5, -3.5, 4.7), (6, -1, 4.6),
              (2, 1.5, 4.55), (-3, 2.0, 4.5)], [1.0, 0.95, 0.85, 0.7, 0.55, 0.4, 0.15], color="rw_bark",
             segs=10, smooth=3, flat=0.7)
    parts.append(add_noise(r, 0.08, 1.0))
    parts.append(tube([(-6, 8, 4.3), (-6.2, 8.1, 6.5), (-5.8, 8.4, 9.0)], [0.2, 0.14, 0.05], color="rw_bark", segs=6, smooth=2))
    parts += foliage_clump((-5.8, 8.4, 8.6), 1.3, seed=3, cards=14)
    parts += fern((5, 12, 4.3), n=9, L=1.8, seed=4)
    parts += fern((-11, -14, 4.3), n=8, L=1.6, seed=9)
    parts.append(box((1.0, 1.0, 0.4), loc=(-13.6, 10, 7.2), color="steel_dark"))
    parts.append(tube([(-13.6, 10, 7.0), (-13.6, 10, 14), (-13.2, 10, 18.5), (-11.0, 10, 20.5), (-8.5, 10.5, 20.0)],
                      [0.28, 0.25, 0.2, 0.17, 0.15], color="steel", segs=10, smooth=3))
    parts.append(box((2.2, 0.9, 0.45), loc=(-8.0, 10.6, 19.75), rot=(0, -12, 0), color="steel_dark", bevel=0.12))
    parts.append(box((1.7, 0.6, 0.1), loc=(-7.9, 10.6, 19.5), rot=(0, -12, 0), color="glass_dark"))
    for i, y in enumerate((-14, -2, 9, 16)):
        side = 1 if i % 2 else -1
        x = side * (W / 2 - 0.2)
        pts = [(x - side * 0.6, y, 7.05), (x + side * 0.5, y + 0.3, 6.6), (x + side * 0.9, y + 0.2, 3.0),
               (x + side * 1.1, y - 0.3, -2.5 - i)]
        parts += vine(pts, r=0.2, color="rw_bark_old", leaves=18, seed=i, leaf_size=1.0)
    export(parts, "Rootwild_Canopy_Highway_Deck", CAT, origin=(0, 0, 0),
           notes=f"Modular highway deck {W} wide x {L} long (along Y). Driving surface at z=4.3 above pivot (pivot = "
                 "underside of the girders). Ends are flat joint faces: tile along Y every 40 studs. Rest on "
                 "Rootwild_Highway_Support_Branch (pivots coincide).",
           roblox="Anchored. Place ~200 studs up in the canopy.")


def canopy_highway_deck_broken():
    L, W = 30.0, 28.0
    parts, prof = _deck_common(L, W, broken=True)
    for x in (-12.6, 12.6):
        parts.append(box((0.35, L - 7, 0.04), loc=(x, -3.0, 4.36), color="paint_white"))
    for y in (-11, -2, 7):
        parts.append(box((0.3, 4.0, 0.04), loc=(-0.2, y, 4.36), color="paint_yellow"))
    parts.append(slab(prof, 9.6, rot=(90, 0, 0), loc=(-(W / 2 - 0.4), -L / 2 + 4.8, 4.3), color="rw_concrete"))
    parts.append(slab(prof, 9.6, rot=(90, 0, 0), loc=((W / 2 - 0.4), -L / 2 + 4.8, 4.3), color="rw_concrete"))
    b = slab(prof, 8.0, rot=(90, 0, 0), color="rw_concrete")   # barrier hanging off the snapped end on rebar
    move(b, rot=(-58, 0, 12), loc=(W / 2 - 3.2, L / 2 + 1.5, 0.6))
    parts.append(b)
    parts.append(tube([(W / 2 - 2.0, L / 2 - 5.5, 4.4), (W / 2 - 2.3, L / 2 - 2.5, 4.8), (W / 2 - 2.8, L / 2 - 0.2, 3.4)],
                      0.08, color="rust", segs=6, smooth=2))
    rnd = random.Random(8)
    for i in range(10):
        parts.append(chunk((rnd.uniform(0.6, 1.6), rnd.uniform(0.6, 1.6), rnd.uniform(0.4, 0.9)),
                           loc=(rnd.uniform(-11, 11), rnd.uniform(4, 11), 4.6), rot=(rnd.uniform(-20, 20), 0, rnd.uniform(0, 90)),
                           seed=i + 30, color="rw_concrete"))
    parts += leaf_litter(0, -3, 4.36, W - 4, L - 10, 40, seed=6)
    for i in range(5):
        parts.append(moss_patch((rnd.uniform(-12, 12), rnd.uniform(-13, 6), 4.32), R=rnd.uniform(1.0, 2.2), h=0.1, seed=i + 9))
    for i, x in enumerate((-8, 3, 10)):
        pts = [(x, L / 2 - 1.5, 4.4), (x + 0.4, L / 2 + 0.3, 3.0), (x + 0.2, L / 2 + 0.5, -1.0), (x - 0.3, L / 2 + 0.2, -6 - 2 * i)]
        parts += vine(pts, r=0.2, color="rw_bark_old", leaves=16, seed=i + 10, leaf_size=1.0)
    parts += fern((-10, -10, 4.3), n=9, L=1.8, seed=12)
    export(parts, "Rootwild_Canopy_Highway_Deck_Broken", CAT, origin=(0, 0, 0),
           notes=f"Snapped highway deck end, {W} wide, ~{L} long along +Y. Clean joint face at y=-{L / 2} matches "
                 "Rootwild_Canopy_Highway_Deck; jagged end with rebar toward +Y. Pivot = underside of the girders.",
           roblox="Anchored. The broken end is a jump gap between branches.")


def highway_support_branch():
    pts = [(-18.5, 0, 7.0), (-15.5, 0.5, 1.0), (-10.5, -0.4, -3.8), (0, 0.3, -4.6), (10.5, -0.5, -3.9), (15.5, 0.2, 0.5),
           (18.5, -0.3, 7.5)]
    parts = branch(pts, [2.2, 3.4, 4.3, 4.6, 4.3, 3.3, 2.0], color="rw_bark_branch_x", seed=4, segs=24, noise=0.3)
    main = parts[0]
    for v in main.data.vertices:  # worn bearing surface where the deck girders sit
        if abs(v.co.x) < 13 and v.co.z > -0.05:
            v.co.z = -0.05 + (v.co.z + 0.05) * 0.15
    main.data.update()
    rnd = random.Random(2)
    for i, (x, side) in enumerate(((-18.0, -1), (18.0, 1))):
        p0 = (x, 0, 6.5)
        parts.append(tube([p0, (x - side * 0.5, 2.5, 11), (x - side * 1.5, 5.5, 14.5)], [1.4, 1.0, 0.5], color="rw_bark",
                          segs=10, smooth=3))
        parts += foliage_clump((x - side * 1.5, 5.5, 14.8), 3.0, seed=i, cards=30)
        parts.append(tube([p0, (x - side * 0.5, -3, 10.5), (x - side * 1.0, -6.5, 12.5)], [1.0, 0.7, 0.35], color="rw_bark",
                          segs=10, smooth=3))
        parts += foliage_clump((x - side * 1.0, -6.5, 12.8), 2.4, seed=i + 5, cards=24)
    parts += hanging_strands([(rnd.uniform(-15, 15), rnd.uniform(-2, 2), -8.8) for _ in range(12)],
                             lambda r: r.uniform(2, 7), r=0.1, color="rw_lichen", seed=7)
    for i in range(3):
        x = rnd.uniform(-14, 14)
        parts += fungus_shelf((x, -4.3, -5.5), -90, R=1.5, layers=2, seed=i)
    export(parts, "Rootwild_Highway_Support_Branch", CAT, origin=(0, 0, 0),
           notes="Giant branch running along X that cradles a highway deck (~40 long). Pivot = centre of the flattened "
                 "bearing surface: put Rootwild_Canopy_Highway_Deck's pivot on it. Upturned ends rise beside the deck edges.",
           roblox="Anchored. Bury the ends in giant trunks.")


# ------------------------------------------------------------------------------------------------
# OVERGROWN CITY
# ------------------------------------------------------------------------------------------------
def overgrown_building_shell():
    S, H, T = 24.0, 13.0, 0.9
    parts = [box((S + 0.6, S + 0.6, 0.8), loc=(0, 0, 0.4), color="rw_concrete_dark", bevel=0.08)]
    def ops(side):
        if side == 1:
            return [(2.5, 6.5, 3.6, 8.8), (9.6, 14.6, 0.8, 9.2), (17.5, 21.5, 3.6, 8.8)]
        return [(2.5, 6.5, 3.6, 8.8), (10.0, 14.0, 3.6, 8.8), (17.5, 21.5, 3.6, 8.8)]
    walls = ruin_walls(S, H - 0.8, T, ops, seed=1)
    for w in walls:
        move(w, loc=(0, 0, 0.8))
    parts += walls
    for (x, y) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):   # corner pilasters + floor band
        parts.append(box((1.6, 1.6, H - 0.8), loc=(x * (S / 2 - 0.5), y * (S / 2 - 0.5), H / 2 + 0.4), color="rw_concrete",
                         bevel=0.08, segments=1))
    for side in range(4):
        b = box((S + 1.0, 0.5, 0.6), loc=(0, -S / 2 - 0.2, 0.9), color="rw_concrete", bevel=0.05, segments=1)
        move(b, rot=(0, 0, side * 90))
        parts.append(b)
        sill = box((S - 1.5, 0.6, 0.25), loc=(0, -S / 2 - 0.1, 4.25), color="rw_concrete_dark", bevel=0.04, segments=1)
        move(sill, rot=(0, 0, side * 90))
        parts.append(sill)
    rnd = random.Random(3)
    # creepers climbing the facade
    for i in range(5):
        side = rnd.randrange(4)
        x = rnd.uniform(-10, 10)
        pts = [(x + rnd.uniform(-1, 1), -S / 2 - 0.55, z) for z in (0.4, 3, 6, 9, 12.6)]
        pts = [(p[0] + math.sin(p[2]) * 0.8, p[1], p[2]) for p in pts]
        vs = vine(pts, r=0.18, color="rw_bark_old", leaves=30, seed=i, leaf_size=0.9)
        for v_ in vs:
            move(v_, rot=(0, 0, side * 90))
        parts += vs
    # moss along the top edges and sills
    for side in range(4):
        m = box((S - 2, 1.2, 0.25), loc=(0, -S / 2 + 0.45, H + 0.05), color="rw_moss")
        subdivide(m, 6)
        add_noise(m, 0.12, 0.8, seed=side)
        m["ak_hard"] = False
        move(m, rot=(0, 0, side * 90))
        parts.append(m)
        parts += [moved for moved in hanging_strands([(rnd.uniform(-10, 10), -S / 2 - 0.5, H) for _ in range(4)],
                                                    lambda r: r.uniform(2, 5), r=0.12, color="rw_leaf_dark", seed=side)]
        for f in parts[-4:]:
            move(f, rot=(0, 0, side * 90))
    parts += leaf_litter(0, 0, 0.8, S - 3, S - 3, 30, seed=2, size=(0.5, 1.0))
    for i in range(7):
        parts.append(chunk((rnd.uniform(0.8, 2.0), rnd.uniform(0.8, 2.0), rnd.uniform(0.5, 1.0)),
                           loc=(rnd.uniform(-9, 9), rnd.uniform(-9, 9), 1.1), rot=(rnd.uniform(-15, 15), 0, rnd.uniform(0, 90)),
                           seed=i, color="rw_concrete"))
    parts += fern((-7, 6, 0.8), n=10, L=2.4, seed=1)
    parts += fern((6, -7, 0.8), n=9, L=2.0, seed=2)
    export(parts, "Rootwild_Overgrown_Building_Shell", CAT,
           notes=f"Stackable overgrown storey module {S}x{S}, {H} tall (floor slab included, open top). One side has a "
                 "collapsed doorway. Stack storeys every 13 studs; cap with Rootwild_Overgrown_Building_Shell_Top.",
           roblox="Anchored. Pivot bottom-centre.")


def overgrown_building_shell_top():
    S, H, T = 24.0, 11.0, 0.9
    parts = [box((S + 0.6, S + 0.6, 0.8), loc=(0, 0, 0.4), color="rw_concrete_dark", bevel=0.08)]
    rnd = random.Random(5)
    tops = {}

    def jt(side, x):
        key = (side, round(x, 1))
        if key not in tops:
            base = (9.5, 6.0, 3.2, 7.5)[side]
            tops[key] = base + 2.0 * math.sin(x * 0.5 + side) + rnd.uniform(-1.2, 1.2)
        return tops[key]

    def ops(side):
        return [(2.5, 6.5, 3.6, 8.8), (10.0, 14.0, 3.6, 8.8), (17.5, 21.5, 3.6, 8.8)]
    walls = ruin_walls(S, H, T, ops, jag_top=jt, seed=4)
    for w in walls:
        move(w, loc=(0, 0, 0.8))
    parts += walls
    for (x, y, h) in ((-1, -1, 10.5), (1, -1, 7.2), (1, 1, 4.0), (-1, 1, 9.0)):
        parts.append(box((1.6, 1.6, h), loc=(x * (S / 2 - 0.5), y * (S / 2 - 0.5), h / 2 + 0.8), color="rw_concrete",
                         bevel=0.08, segments=1))
    for k in range(10):  # rebar sticking out of the broken pilasters
        x, y = rnd.choice([(-1, -1), (1, -1), (-1, 1)])
        h = {(-1, -1): 10.5, (1, -1): 7.2, (-1, 1): 9.0}[(x, y)]
        parts.append(rebar((x * (S / 2 - 0.5) + rnd.uniform(-0.5, 0.5), y * (S / 2 - 0.5) + rnd.uniform(-0.5, 0.5), h + 0.6),
                           (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), 1), rnd.uniform(1.0, 2.5), seed=k))
    # rubble heap from the fallen floor above
    for i in range(14):
        parts.append(chunk((rnd.uniform(1.0, 3.0), rnd.uniform(1.0, 3.0), rnd.uniform(0.4, 1.0)),
                           loc=(rnd.uniform(-2, 9), rnd.uniform(-2, 9), 1.0 + rnd.uniform(0, 1.5)),
                           rot=(rnd.uniform(-30, 30), rnd.uniform(-30, 30), rnd.uniform(0, 90)), seed=i + 50, color="rw_concrete"))
    # a young tree rooted in the rubble, roots spilling over the low wall
    parts += branch([(4, 4, 0.8), (3.5, 3.6, 6), (2.5, 3.0, 12), (2.0, 2.5, 17)], [1.4, 1.1, 0.8, 0.4], color="rw_bark",
                    seed=2, segs=12, moss=False, noise=0.1)
    for j, (dx, dy, z) in enumerate(((-4, 1, 15), (4, -2, 16), (0.5, 4, 18.5), (-1, -4, 17.5))):
        parts.append(tube([(2.4, 2.8, z - 3.5), (2.4 + dx * 0.5, 2.8 + dy * 0.5, z - 0.8), (2.4 + dx, 2.8 + dy, z)],
                          [0.4, 0.3, 0.15], color="rw_bark", segs=8, smooth=2))
        parts += foliage_clump((2.4 + dx, 2.8 + dy, z + 0.5), 2.4, seed=j + 10, cards=22)
    for j in range(5):
        a = TAU * j / 5 + 0.4
        ex, ey = 4 + math.cos(a) * 8, 4 + math.sin(a) * 8
        ex, ey = max(-12.5, min(12.5, ex)), max(-12.5, min(12.5, ey))
        parts.append(tube([(4, 4, 1.2), (4 + math.cos(a) * 4, 4 + math.sin(a) * 4, 2.6), (ex, ey, 4.5), (ex * 1.08, ey * 1.08, 0.5)],
                          [0.7, 0.5, 0.35, 0.2], color="rw_bark_old", segs=8, smooth=3))
    parts += leaf_litter(-3, -3, 0.8, 12, 12, 40, seed=5, size=(0.5, 1.0))
    parts += fern((-8, -6, 0.8), n=10, L=2.2, seed=3)
    for side in range(2):
        vs = vine([(-6 + side * 9, -S / 2 - 0.55, z) for z in (0.4, 3, 5.5)], r=0.18, color="rw_bark_old", leaves=18,
                  seed=side + 20, leaf_size=0.9)
        parts += vs
    export(parts, "Rootwild_Overgrown_Building_Shell_Top", CAT,
           notes=f"Broken top storey {S}x{S} with jagged walls (3-11 tall), rubble and a young tree. Stacks on "
                 "Rootwild_Overgrown_Building_Shell (every 13 studs).",
           roblox="Anchored. Pivot bottom-centre.")


def root_wrapped_building():
    W, D, H = 18.0, 16.0, 15.0
    parts = []
    parts.append(box((W, D, H), loc=(0, 0, H / 2), color="rw_concrete", bevel=0.1))
    parts.append(box((W + 0.8, D + 0.8, 0.8), loc=(0, 0, H + 0.2), color="rw_concrete_dark", bevel=0.08))   # parapet cap
    for z in (5.0, 10.5):
        parts.append(box((W + 0.5, D + 0.5, 0.45), loc=(0, 0, z), color="rw_concrete_dark", bevel=0.05, segments=1))
    for side in range(4):   # dark recessed windows + door
        L = W if side % 2 == 0 else D
        off = (D if side % 2 == 0 else W) / 2
        for k in range(3):
            x = -L / 3 + k * L / 3
            for z in (2.6, 7.8, 12.8):
                if side == 0 and k == 1 and z < 5:
                    win = box((3.0, 0.4, 4.6), loc=(x, -off + 0.12, 2.3), color="soot")
                    fr = box((3.6, 0.3, 5.0), loc=(x, -off - 0.05, 2.5), color="rust_dark")
                    move(fr, rot=(0, 0, side * 90)); parts.append(fr)
                else:
                    win = box((2.6, 0.4, 2.6), loc=(x, -off + 0.12, z), color="glass_dark" if (k + side) % 3 == 0 else "soot")
                    sill = box((3.0, 0.5, 0.2), loc=(x, -off - 0.1, z - 1.4), color="rw_concrete_dark")
                    move(sill, rot=(0, 0, side * 90)); parts.append(sill)
                move(win, rot=(0, 0, side * 90))
                parts.append(win)
    # tree germinated on the roof; its roots pour over the walls (Ta Prohm style)
    tx, ty = 3.0, 2.5
    parts.append(bark_column(lambda z: 4.0 - 0.06 * z, 20, nz=14, segs=48, seed=6, color="rw_bark_giant", z0=H, A1=0.5,
                             A2=0.2, k1=1.6, k2=4.0, ends_match=False))
    rnd = random.Random(9)
    root_specs = [(-1, 0.0), (0.4, -1), (1, 0.3), (0.7, 1), (-0.6, -1), (-1, 0.7), (1, -0.6)]
    for i, (dx, dy) in enumerate(root_specs):
        d = Vector((dx, dy, 0)).normalized()
        tx_ = ((W / 2 - tx) / d.x) if d.x > 1e-3 else (((W / 2 + tx) / -d.x) if d.x < -1e-3 else 99)
        ty_ = ((D / 2 - ty) / d.y) if d.y > 1e-3 else (((D / 2 + ty) / -d.y) if d.y < -1e-3 else 99)
        tt = min(tx_, ty_)
        ex, ey = tx + d.x * tt, ty + d.y * tt
        out = Vector((ex, ey, 0)) + d * 0.8
        pts = [(tx + d.x * 2, ty + d.y * 2, H + 2.5), (tx + d.x * (tt * 0.5), ty + d.y * (tt * 0.5), H + 1.3),
               (out.x, out.y, H + 0.9), (out.x + d.x * 0.6, out.y + d.y * 0.6, H * 0.6 + rnd.uniform(-2, 2)),
               (out.x + d.x * 0.5, out.y + d.y * 0.5, H * 0.25), (out.x + d.x * 2.5, out.y + d.y * 2.5, -0.2)]
        r0 = rnd.uniform(1.0, 1.5)
        rt = tube(pts, [r0 * 1.3, r0, r0 * 0.9, r0 * 0.8, r0 * 0.75, r0 * 0.6], color="rw_bark", segs=10, smooth=3, flat=0.65)
        add_noise(rt, 0.12, 0.6, seed=i)
        clamp_z(rt, 0.0)
        parts.append(rt)
        if i % 2 == 0:   # a smaller rootlet splitting off down the wall
            side = Vector((-d.y, d.x, 0))
            p2 = [(out.x, out.y, H * 0.7), (out.x + side.x * 2 + d.x * 0.3, out.y + side.y * 2 + d.y * 0.3, H * 0.45),
                  (out.x + side.x * 3 + d.x * 0.3, out.y + side.y * 3 + d.y * 0.3, H * 0.15),
                  (out.x + side.x * 3.5 + d.x * 1.5, out.y + side.y * 3.5 + d.y * 1.5, -0.1)]
            r2 = tube(p2, [0.55, 0.45, 0.4, 0.3], color="rw_bark", segs=8, smooth=3, flat=0.7)
            clamp_z(r2, 0.0)
            parts.append(r2)
    for j, (a, z, L) in enumerate(((0.3, 33, 8), (2.2, 34, 7), (3.9, 32, 8), (5.2, 35.5, 6))):
        p0 = (tx, ty, z - 2)
        p1 = (tx + math.cos(a) * L, ty + math.sin(a) * L, z + 2)
        parts.append(tube([p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, z + 1), p1], [1.2, 0.8, 0.4], color="rw_bark",
                          segs=10, smooth=3))
        parts += foliage_clump(p1, 3.2, seed=j + 30, cards=26)
    parts += foliage_clump((tx, ty, 37.5), 3.8, seed=44, cards=26)
    for side in range(4):
        m = box((W - 1, 1.0, 0.25), loc=(0, -D / 2 + 0.6, H + 0.68), color="rw_moss") if side % 2 == 0 else \
            box((1.0, D - 1, 0.25), loc=(-W / 2 + 0.6, 0, H + 0.68), color="rw_moss")
        subdivide(m, 6)
        add_noise(m, 0.1, 0.8, seed=side)
        m["ak_hard"] = False
        move(m, rot=(0, 0, 180 if side >= 2 else 0))
        parts.append(m)
    for i in range(4):
        a = rnd.uniform(0, TAU)
        parts.append(moss_patch((math.cos(a) * 11, math.sin(a) * 10, 0), R=rnd.uniform(1.2, 2.0), seed=i))
    export(parts, "Rootwild_Root_Wrapped_Building", CAT,
           notes=f"Two-storey ruin {W}x{D}x{H} with a tree growing from its roof; roots pour down every wall into the "
                 "ground (Ta Prohm style). ~40 tall to the crown.",
           roblox="Anchored. Pivot bottom-centre.")


# ------------------------------------------------------------------------------------------------
# HANGING + UNDERGROWTH
# ------------------------------------------------------------------------------------------------
def hanging_vines():
    rnd = random.Random(4)
    parts = []
    for i in range(14):
        x, y = rnd.uniform(-3.5, 3.5), rnd.uniform(-1.2, 1.2)
        L = rnd.uniform(7, 16)
        pts = [(x, y, 0.3)]
        for k in range(1, 6):
            t = k / 5
            pts.append((x + 0.6 * math.sin(t * 3 + i), y + 0.4 * math.cos(t * 2 + i), 0.3 - L * t))
        parts += vine(pts, r=rnd.uniform(0.07, 0.13), color="rw_bark_old", leaves=int(L * 2.2), seed=i,
                      leaf_color="rw_leaf_dark" if i % 3 else "rw_leaf", leaf_size=0.7)
    parts.append(tube([(-4.5, 0, 0.3), (0, 0.3, 0.45), (4.5, -0.2, 0.3)], 0.2, color="rw_bark_old", segs=8, smooth=2))
    export(parts, "Rootwild_Hanging_Vines", CAT, origin=(0, 0, 0.3),
           notes="Curtain of leafy vines ~9 wide, hanging 7-16 studs. Pivot is at the TOP (attachment line), not the bottom.",
           roblox="Anchored, CanCollide off. Pivot at the top: attach under branches, decks and ledges.")


def hanging_roots():
    rnd = random.Random(6)
    parts = []
    for i in range(10):
        x, y = rnd.uniform(-4, 4), rnd.uniform(-2.5, 2.5)
        L = rnd.uniform(12, 24)
        r0 = rnd.uniform(0.25, 0.5)
        pts = [(x, y, 0.4)]
        for k in range(1, 7):
            t = k / 6
            pts.append((x + 0.5 * math.sin(t * 4 + i) * t, y + 0.4 * math.cos(t * 3 + i) * t, 0.4 - L * t))
        rads = [r0 * (1 - 0.6 * k / 6) for k in range(7)]
        rt = tube(pts, rads, color="rw_bark", segs=8, smooth=3)
        parts.append(rt)
        tip = tube([pts[-1], (pts[-1][0], pts[-1][1], pts[-1][2] - 1.2)], [rads[-1], 0.02], color="rw_root_tip", segs=8)
        parts.append(tip)
        if i % 2 == 0:   # forked aerial rootlets
            k = 3
            p0 = pts[k]
            pts2 = [p0, (p0[0] + 0.8, p0[1] + 0.3, p0[2] - 3), (p0[0] + 1.2, p0[1] + 0.6, p0[2] - 7)]
            parts.append(tube(pts2, [rads[k] * 0.6, rads[k] * 0.4, 0.05], color="rw_bark", segs=6, smooth=2))
    for i in range(6):   # root bundles converging into the branch they hang from
        a = TAU * i / 6
        parts.append(tube([(math.cos(a) * 3.5, math.sin(a) * 1.8, 0.4), (math.cos(a) * 1.5, math.sin(a) * 0.8, 0.9),
                           (0, 0, 1.4)], [0.35, 0.5, 0.7], color="rw_bark", segs=8, smooth=2))
    export(parts, "Rootwild_Hanging_Roots", CAT, origin=(0, 0, 0.4),
           notes="Cluster of aerial roots hanging 12-25 studs. Pivot at the TOP: the converging root bundle (top 1.4 studs) "
                 "is meant to be buried in a branch underside.",
           roblox="Anchored, CanCollide off. Attach under giant branches, decks and building ledges.")


def fungus_shelf_cluster():
    parts = []
    rnd = random.Random(2)
    specs = [(0, 0, 6.0, 2.8, 3), (-2.2, 0, 3.6, 2.0, 2), (2.6, 0, 3.0, 1.8, 2), (-1.0, 0, 1.0, 1.4, 2), (1.6, 0, 8.4, 1.5, 2)]
    for i, (x, y, z, R, l) in enumerate(specs):
        parts += fungus_shelf((x, -0.2, z), -90, R=R, layers=l, seed=i, tilt=6)
    parts += hanging_strands([(rnd.uniform(-2.5, 2.5), -rnd.uniform(1.2, 2.4), 5.0) for _ in range(6)],
                             lambda r: r.uniform(1.0, 3.0), r=0.07, color="rw_lichen", seed=1)
    for i in range(7):   # moss tufts pressed against the bark between the shelves
        m = moss_patch((0, 0, 0), R=rnd.uniform(0.8, 1.4), h=0.25, seed=i + 3)
        move(m, rot=(-90, 0, 0), loc=(rnd.uniform(-2.5, 2.5), 0.05, rnd.uniform(0.5, 9.5)))
        parts.append(m)
    export(parts, "Rootwild_Fungus_Shelf_Cluster", CAT, origin="bottom",
           notes="Bracket fungi with moss tufts, ~7 wide x 10 tall. The back (y=0) is flat: press it against a trunk; "
                 "shelves face -Y and are walkable (largest ~5 studs deep).",
           roblox="Anchored. Doubles as a climbing step on giant trunks.")


def fallen_log_fungus():
    parts = []
    log = bark_column(lambda z: 1.7 - 0.02 * z, 14, nz=14, segs=32, seed=4, color="rw_bark", A1=0.18, A2=0.08,
                      k1=2.0, k2=5.0, lump=0.15, ends_match=False)
    move(log, rot=(0, 90, 8), loc=(-7, 0, 1.6))
    parts.append(log)
    parts.append(cyl(1.55, 0.2, loc=(-7.0, -0.98, 1.6), rot=(0, 90, 8), color="wood_light", segs=24))
    parts.append(cap_layer(log, "rw_moss", thresh=0.55, thick=0.12, noise_amt=0.1, seed=2))
    rnd = random.Random(3)
    for i in range(5):
        x = rnd.uniform(-5, 5)
        parts += fungus_shelf((x, -1.55, rnd.uniform(1.2, 2.4)), -90, R=rnd.uniform(0.6, 1.0), layers=2, seed=i)
    for i in range(7):   # small capped mushrooms
        x, y = rnd.uniform(-6, 6), rnd.uniform(-2.8, 2.8)
        if abs(y) < 1.8:
            y = 2.2 * (1 if y >= 0 else -1)
        h = rnd.uniform(0.4, 0.9)
        parts.append(cyl(0.08, h, loc=(x, y, h / 2), color="paper", segs=8))
        parts.append(lathe([(0.0, h - 0.05), (0.35, h - 0.02), (0.3, h + 0.12), (0.0, h + 0.2)], loc=(x, y, 0),
                           color="rw_fungus", segs=12))
    for i in range(2):   # broken branch stubs
        x = rnd.uniform(-4, 4)
        parts.append(tube([(x, 0, 2.6), (x + 0.5, 0.4, 4.2)], [0.4, 0.15], color="rw_bark", segs=8))
    parts += fern((5, 2.5, 0), n=8, L=1.8, seed=4)
    parts += leaf_litter(0, 0, 0.0, 14, 6, 30, seed=7)
    export(parts, "Rootwild_Fallen_Log_Fungus", CAT,
           notes="Rotting fallen log ~14 long with bracket fungi, mushrooms and moss.",
           roblox="Anchored. Pivot bottom-centre.")


def fern_cluster():
    parts = [moss_patch((0, 0, 0), R=1.6, h=0.2, seed=2, color="mud"), moss_patch((0.8, -0.5, 0), R=1.2, h=0.15, seed=3)]
    parts += fern((0, 0, 0.1), n=14, L=2.9, seed=1)
    parts += fern((1.7, 1.1, 0.05), n=9, L=1.8, seed=2, color="rw_leaf_dark")
    parts += fern((-1.6, 0.9, 0.05), n=8, L=1.5, seed=3)
    parts += leaf_litter(0, 0, 0.05, 4.5, 4.5, 14, seed=2)
    export(parts, "Rootwild_Fern_Cluster", CAT, notes="Undergrowth fern clump, ~7 studs across.",
           roblox="Anchored, CanCollide off recommended.")


def undergrowth_cluster():
    parts = []
    rnd = random.Random(8)
    for i, (x, y, R) in enumerate(((-2.5, 0.5, 1.8), (1.8, -1.0, 1.4), (0.5, 2.5, 1.2))):   # shrubs
        for k in range(5):
            a = TAU * k / 5
            parts.append(tube([(x, y, 0), (x + math.cos(a) * R * 0.4, y + math.sin(a) * R * 0.4, R * 0.9)], [0.08, 0.04],
                              color="rw_bark", segs=5))
        parts += foliage_clump((x, y, R * 1.1), R, seed=i, cards=26, squash=0.8)
    parts += fern((3.5, 2.0, 0), n=10, L=2.0, seed=5)
    parts += fern((-4.5, -2.0, 0), n=9, L=1.8, seed=6)
    parts += fern((-0.5, -3.0, 0), n=8, L=1.5, seed=7)
    # sapling
    parts.append(tube([(4.0, -2.5, 0), (4.2, -2.4, 3.0), (3.9, -2.2, 6.0)], [0.15, 0.1, 0.04], color="rw_bark", segs=6, smooth=2))
    parts += foliage_clump((3.9, -2.2, 6.0), 1.2, seed=12, cards=14)
    # fallen branch + stones
    parts.append(tube([(-5.5, 3.0, 0.3), (-2.5, 3.6, 0.35), (0.5, 4.5, 0.3)], [0.35, 0.28, 0.15], color="rw_bark_old", segs=8, smooth=2))
    for i in range(3):
        parts.append(rock(rnd.uniform(0.5, 0.9), loc=(rnd.uniform(-5, 5), rnd.uniform(-4, 4), 0.2), color="stone_dark",
                          seed=i, flat_bottom=True, scale=(1, 1, 0.7)))
    parts.append(moss_patch((0, 0, 0), R=4.2, h=0.12, seed=4, color="mud"))
    parts += leaf_litter(0, 0, 0.1, 9, 8, 40, seed=8)
    export(parts, "Rootwild_Undergrowth_Cluster", CAT, notes="Forest-floor dressing ~10x9: shrubs, ferns, a sapling, a "
           "fallen branch and stones.", roblox="Anchored, CanCollide off recommended.")


# ------------------------------------------------------------------------------------------------
# THE WORLD TREE (hero set)
# ------------------------------------------------------------------------------------------------
WT_R = 16.0
WT_TWIST = 24.0


def world_tree_root_base():
    H = 26.0
    parts = [bark_column(lambda z: WT_R + 3.6 * math.exp(-z / 6.0), H, nz=24, segs=120, seed=21, color="rw_bark_world",
                         A1=1.6, A2=0.5, k1=1.4, k2=3.6, lump=1.0, twist=WT_TWIST)]
    rnd = random.Random(21)
    n = 8
    for i in range(n):
        a = TAU * i / n + rnd.uniform(-0.12, 0.12)
        parts.append(buttress_fin(a, WT_R * 0.85, 20.5 + rnd.uniform(-0.5, 0.3), rnd.uniform(17, 22), w0=rnd.uniform(4.4, 5.2),
                                  seed=i + 40, color="rw_bark_world", sway=0.12))
    for i in range(8):
        a = TAU * (i + 0.5) / n + rnd.uniform(-0.1, 0.1)
        parts.append(surface_root((math.cos(a) * (WT_R + 1.0), math.sin(a) * (WT_R + 1.0), 0),
                                  (math.cos(a + 0.12) * 19.5, math.sin(a + 0.12) * 19.5, 0), r=1.3, seed=i + 50, bumps=2))
    for i in range(6):
        a = TAU * (i + 0.5) / n
        parts.append(moss_patch((math.cos(a) * 18.5, math.sin(a) * 18.5, 0), R=1.6, seed=i))
    # faint rune carvings (24 hidden runes are elsewhere; these are decorative scratches, no glow)
    for i in range(3):
        a = TAU * (i * 2 + 0.5) / n
        c = Vector((math.cos(a) * (WT_R + 0.9), math.sin(a) * (WT_R + 0.9), 9 + i * 2.5))
        for j in range(3):
            b = box((0.12, 0.25, 1.6 - j * 0.3), loc=(0, 0, 0), rot=(0, (j - 1) * 25, 0), color="wood_light")
            move(b, rot=(0, 0, math.degrees(a)), loc=tuple(c + Vector((-math.sin(a), math.cos(a), 0)) * (j * 0.5 - 0.5)))
            parts.append(b)
    parts += trunk_details(H, 31, R=WT_R + 1.2, n_shelf=2, n_vine=2)
    export(parts, "World_Tree_Root_Base", CAT, origin=(0, 0, 0),
           notes=f"World Tree base: trunk radius {WT_R} at the top (z={H}), eight great buttress roots spanning ~40. "
                 f"Stack World_Tree_Trunk_Section on top rotated +{WT_TWIST} deg about Z (the bark spirals).",
           roblox="Anchored. Pivot on the axis at ground level. Heart of the Rootwild.")


def world_tree_great_root():
    """One of the World Tree's great surface roots: rises out of the base and snakes ~40 studs across the ground."""
    pts = [(0, -3, 12.0), (0.5, 3, 8.0), (-1.0, 10, 4.2), (1.5, 18, 2.6), (-0.5, 26, 1.8), (1.0, 33, 1.0), (0, 39, -0.4)]
    rt = tube(pts, [5.5, 5.0, 4.2, 3.4, 2.6, 1.8, 0.9], color="rw_bark_branch", segs=24, smooth=4, flat=0.75)
    add_noise(rt, 0.35, scale=0.3, seed=3)
    clamp_z(rt, 0.0)
    parts = [rt, cap_layer(rt, "rw_moss", thresh=0.6, thick=0.1, noise_amt=0.12, seed=4, ragged=0.3)]
    parts.append(buttress_fin(math.pi / 2, -3.0, 16.0, 9.0, w0=3.0, seed=7, color="rw_bark_branch", sway=0.05))
    rnd = random.Random(8)
    for i, (y, side) in enumerate(((12, 1), (21, -1), (30, 1))):
        p0 = (side * 2.0, y, 1.6)
        pts2 = [p0, (side * 5, y + 2, 1.0), (side * 9, y + 4.5, 0.4), (side * 12, y + 4, -0.3)]
        r2 = tube(pts2, [1.4, 1.0, 0.7, 0.3], color="rw_bark", segs=10, smooth=3, flat=0.7)
        clamp_z(r2, 0.0)
        parts.append(r2)
    for i in range(4):
        parts += fern((rnd.choice((-1, 1)) * rnd.uniform(4, 7), rnd.uniform(8, 34), 0), n=9, L=2.0, seed=i + 60)
    for i in range(3):
        parts.append(moss_patch((rnd.choice((-1, 1)) * rnd.uniform(3, 6), rnd.uniform(10, 34), 0), R=rnd.uniform(1.2, 2.0), seed=i))
    export(parts, "World_Tree_Great_Root", CAT, origin=(0, 0, 0),
           notes="Great surface root ~40 long along +Y, 12 tall at the trunk end. Pivot on the ground under the trunk "
                 "end: place 6-8 around World_Tree_Root_Base with the pivot ~14 studs from the axis, pointing outward.",
           roblox="Anchored. Walkable ramp up onto the base.")


def world_tree_trunk_section():
    H = 36.0
    parts = [bark_column(lambda z: WT_R, H, nz=30, segs=120, seed=22, color="rw_bark_world", A1=1.6, A2=0.5, k1=1.4,
                         k2=3.6, lump=1.2, twist=WT_TWIST)]
    rnd = random.Random(5)
    # a serpent-like vine spiralling the trunk (the crown serpent's body is a separate creature asset)
    pts = []
    for k in range(13):
        t = k / 12
        a = t * TAU * 0.9 + 0.7
        pts.append((math.cos(a) * (WT_R + 0.5), math.sin(a) * (WT_R + 0.5), 1.0 + t * (H - 2)))
    parts += vine(pts, r=0.6, color="rw_bark_old", leaves=40, leaf_color="rw_leaf_dark", seed=3, leaf_size=1.6)
    for i in range(3):
        a = rnd.uniform(0, TAU)
        parts.append(rock(rnd.uniform(2.4, 3.4), loc=(math.cos(a) * (WT_R - 0.4), math.sin(a) * (WT_R - 0.4), rnd.uniform(8, 28)),
                          color="rw_bark_world", seed=i + 9, scale=(1, 1, 1.6), subdiv=3, jitter=0.3))
    parts += trunk_details(H, 33, R=WT_R + 0.6, n_shelf=3, n_vine=1)
    export(parts, "World_Tree_Trunk_Section", CAT, origin=(0, 0, 0),
           notes=f"Stackable World Tree trunk section, radius {WT_R}, height {H}. The bark twists {WT_TWIST} deg per "
                 f"section: rotate each section +{WT_TWIST} deg about Z relative to the one below for seamless joints.",
           roblox="Anchored. Pivot on the axis at the bottom face.")


def world_tree_lowest_branch():
    pts = [(0, -2, 0), (0, 8, 0.4), (0.8, 18, -0.6), (0.2, 28, -0.2), (-0.6, 37, 1.6)]
    parts = branch(pts, [5.5, 4.6, 3.6, 2.6, 1.4], color="rw_bark_branch", seed=12, segs=24, noise=0.35)
    rnd = random.Random(12)
    # smooth, worn hand-hold where players hang (the 'Nine Nights' branch)
    parts.append(torus(3.0, 0.25, loc=(0.4, 22, -0.4), rot=(90, 0, 0), color="rw_bark_old", seg=24, seg2=6))
    for i in range(3):
        y = 12 + i * 8
        parts.append(tube([(0, y, 2), (3 * (-1) ** i, y + 3, 6), (6 * (-1) ** i, y + 6, 8)], [1.2, 0.8, 0.4], color="rw_bark",
                          segs=10, smooth=3))
        parts += foliage_clump((6 * (-1) ** i, y + 6, 8.5), 3.0, seed=i + 60, cards=26)
    parts += foliage_clump((-0.6, 38.5, 2.5), 3.2, seed=70, cards=26)
    parts += hanging_strands([(rnd.uniform(-2.5, 2.5), rnd.uniform(6, 34), -3.0) for _ in range(12)],
                             lambda r: r.uniform(2, 6), r=0.1, color="rw_lichen", seed=8)
    export(parts, "World_Tree_Lowest_Branch", CAT, origin=(0, 0, 0),
           notes="The World Tree's lowest branch (~40 long along +Y, radius 5.5 at the root end = pivot). A worn ring of "
                 "bark 22 studs out marks where players hang for the Nine Nights mission. Bury the pivot end in the trunk.",
           roblox="Anchored. Hang-grab zone around (0.4, 22, -3).")


def world_tree_crown_bough():
    pts = [(0, -2, 0), (0, 8, 3.0), (1.0, 17, 7.0), (0.0, 26, 9.5), (-1.0, 34, 11.5)]
    parts = branch(pts, [4.5, 3.8, 3.0, 2.2, 1.2], color="rw_bark_branch", seed=13, segs=22, noise=0.3)
    rnd = random.Random(13)
    for i in range(5):
        y = 8 + i * 6
        side = (-1) ** i
        z = 3 + i * 1.8
        p1 = (side * rnd.uniform(6, 9), y + 4, z + rnd.uniform(5, 8))
        parts.append(tube([(0, y, z), (side * 3, y + 2, z + 3), p1], [1.2, 0.8, 0.4], color="rw_bark", segs=10, smooth=3))
        parts += foliage_clump(p1, rnd.uniform(3.6, 4.6), seed=i + 80, cards=34)
    parts += foliage_clump((-1.0, 36, 13.5), 4.8, seed=90, cards=36)
    parts += foliage_clump((1.5, 28, 14.0), 3.8, seed=91, cards=30)
    export(parts, "World_Tree_Crown_Bough", CAT, origin=(0, 0, 0),
           notes="Upper World Tree bough rising along +Y with leaf masses (~40 long, ~24 tall). Pivot = centre of the "
                 "attach end (radius 4.5). Ring the crown with these, rotated about the trunk axis.",
           roblox="Anchored. Leaf masses can be CanCollide off.")


def world_tree_canopy_cluster():
    parts = []
    rnd = random.Random(17)
    for i in range(9):
        a = TAU * i / 9 + rnd.uniform(-0.2, 0.2)
        r = rnd.uniform(4, 11)
        c = (math.cos(a) * r, math.sin(a) * r, rnd.uniform(4, 9))
        parts += foliage_clump(c, rnd.uniform(4.0, 6.0), seed=i + 100, cards=34, squash=0.65)
        parts.append(tube([(0, 0, 0), (c[0] * 0.5, c[1] * 0.5, c[2] * 0.45), c], [1.3, 0.8, 0.3], color="rw_bark",
                          segs=8, smooth=3))
    parts += foliage_clump((0, 0, 11), 6.5, seed=120, cards=40, squash=0.6)
    parts += hanging_strands([(rnd.uniform(-10, 10), rnd.uniform(-10, 10), 2.0) for _ in range(12)],
                             lambda r: r.uniform(3, 7), r=0.1, color="rw_lichen", seed=3)
    export(parts, "World_Tree_Canopy_Cluster", CAT, origin=(0, 0, 0),
           notes="Huge leaf mass (~30 across, ~16 tall) on a branch knot; pivot = the knot where it joins a bough tip "
                 "or crown leader.", roblox="Anchored. CanCollide on for the crown-top arena, off elsewhere.")


def world_tree_root_well():
    parts = []
    R = 4.0
    rnd = random.Random(5)
    # old stone well ring, half swallowed by roots
    for k in range(3):
        for i in range(14):
            a0 = 360 * i / 14 + (k % 2) * 360 / 28
            st = revolve([(R, 0), (R + 1.0, 0), (R + 1.0, 0.9), (R, 0.9)], a0 + 1, a0 + 360 / 14 - 1, segs=3,
                         color="stone" if (i + k) % 3 else "stone_dark", loc=(0, 0, k * 0.95))
            parts.append(st)
    parts.append(revolve([(R - 0.1, 2.85), (R + 1.2, 2.85), (R + 1.2, 3.25), (R - 0.1, 3.25)], segs=32, color="stone_dark"))
    parts.append(cyl(R - 0.05, 0.1, loc=(0, 0, 0.05), color="void", segs=32))   # the drop (dark shaft below)
    for i in range(6):
        a = TAU * i / 6 + rnd.uniform(-0.2, 0.2)
        d = Vector((math.cos(a), math.sin(a), 0))
        sd = Vector((-d.y, d.x, 0)) * rnd.uniform(-1.5, 1.5)
        pts = [tuple(d * 14.5 + sd - Vector((0, 0, 1.2))), tuple(d * 12 + sd + Vector((0, 0, 1.6))),
               tuple(d * 8 + Vector((0, 0, 3.0))), tuple(d * (R + 1.3) + Vector((0, 0, 3.4))),
               tuple(d * (R + 0.4) + Vector((0, 0, 1.5))), tuple(d * (R - 0.3) + Vector((0, 0, -0.5)))]
        rt = tube(pts, [1.6, 1.9, 1.5, 1.0, 0.7, 0.5], color="rw_bark_world", segs=12, smooth=3, flat=0.8)
        add_noise(rt, 0.15, 0.5, seed=i)
        clamp_z(rt, 0.0)
        parts.append(rt)
    parts.append(tube([(0, -R - 1.5, 3.2), (0, -1.5, 6.0), (0, 1.5, 6.2), (0, R + 1.5, 3.2)], 0.5, color="rw_bark", segs=8,
                      smooth=3))
    parts.append(tube([(0, -0.6, 6.0), (0, -0.4, 3.5)], 0.06, color="burlap", segs=6))   # frayed old rope
    for i in range(3):
        a = rnd.uniform(0, TAU)
        parts += fern((math.cos(a) * (R + 2.5), math.sin(a) * (R + 2.5), 0), n=9, L=1.8, seed=i + 20)
    for i in range(4):
        a = rnd.uniform(0, TAU)
        parts.append(moss_patch((math.cos(a) * (R + 3), math.sin(a) * (R + 3), 0), R=1.5, seed=i + 3))
    export(parts, "World_Tree_Root_Well", CAT,
           notes="Old stone well (inner radius 4) hidden among World Tree roots, ~28 across. The shaft is a black "
                 "disc: cut a hole in the terrain below for the Nine Nights drop.",
           roblox="Anchored. Pivot bottom-centre. Interior opening is the mission trigger volume.")


BUILDERS = [
    ("Rootwild_Giant_Trunk_Root_Flare", giant_trunk_root_flare),
    ("Rootwild_Giant_Trunk_Section_A", giant_trunk_section_a),
    ("Rootwild_Giant_Trunk_Section_B_Branch", giant_trunk_section_b_branch),
    ("Rootwild_Giant_Trunk_Crown_Fork", giant_trunk_crown_fork),
    ("Rootwild_Branch_Platform", branch_platform),
    ("Rootwild_Canopy_Highway_Deck", canopy_highway_deck),
    ("Rootwild_Canopy_Highway_Deck_Broken", canopy_highway_deck_broken),
    ("Rootwild_Highway_Support_Branch", highway_support_branch),
    ("Rootwild_Overgrown_Building_Shell", overgrown_building_shell),
    ("Rootwild_Overgrown_Building_Shell_Top", overgrown_building_shell_top),
    ("Rootwild_Root_Wrapped_Building", root_wrapped_building),
    ("Rootwild_Hanging_Vines", hanging_vines),
    ("Rootwild_Hanging_Roots", hanging_roots),
    ("Rootwild_Fungus_Shelf_Cluster", fungus_shelf_cluster),
    ("Rootwild_Fallen_Log_Fungus", fallen_log_fungus),
    ("Rootwild_Fern_Cluster", fern_cluster),
    ("Rootwild_Undergrowth_Cluster", undergrowth_cluster),
    ("World_Tree_Root_Base", world_tree_root_base),
    ("World_Tree_Great_Root", world_tree_great_root),
    ("World_Tree_Trunk_Section", world_tree_trunk_section),
    ("World_Tree_Lowest_Branch", world_tree_lowest_branch),
    ("World_Tree_Crown_Bough", world_tree_crown_bough),
    ("World_Tree_Canopy_Cluster", world_tree_canopy_cluster),
    ("World_Tree_Root_Well", world_tree_root_well),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
