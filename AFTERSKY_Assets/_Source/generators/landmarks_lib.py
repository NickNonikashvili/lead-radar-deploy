"""Shared helpers + material presets for the landmarks_*.py generators (Environment/Landmarks): the mission
buildings of AFTERSKY (flooded cathedral, drowned stadium, Jade Palace, Firmament Observatory, ...).
Imported by every landmarks_*.py entry file. Presets are prefixed `lmk_`. Nothing here edits the toolkit or
other builders' files; it only imports their public helpers.

Modular convention used by every landmark piece
  * 1 unit = 1 stud, Z up, front / exterior face toward -Y.
  * Every piece is built around its NOMINAL footprint: x in [-W/2, W/2], y in [-D/2, D/2], z from 0 (floor/
    base) up. Debris is kept inside that box, so the pivot is the bottom-centre of the footprint and the
    Roblox part size equals the module size: pieces snap edge-to-edge on a 4-stud grid.
  * Flooded pieces carry a waterline (algae band + silt below); fill Terrain water up to that height.
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_b_lib import *          # noqa: F401,F403  K, primitives, mesh_obj, revolve, loft, mound, cap_layer ...
import environment_a_common as EA         # noqa: E402
from environment_a_common import nob, bx, cy, xf, sweep, chain, catenary, crack_web, shards   # noqa: E402,F401
from aftersky_kit import materials as MAT  # noqa: E402
import bpy, bmesh                           # noqa: E402
from mathutils import Vector, Matrix       # noqa: E402

CAT = "Environment/Landmarks"
TAU = math.pi * 2
D = K.define_material

# ---------------- stone, brick, render ----------------
D("lmk_limestone", "stone", "8b857a")
D("lmk_limestone_lt", "stone", "a29c8f")
D("lmk_limestone_dk", "stone", "5e5951")
D("lmk_marble", "stone", "b4afa5")
D("lmk_marble_dk", "stone", "6f6b64")
D("lmk_sandstone", "stone", "93806a")
D("lmk_basalt", "stone", "34322f")
D("lmk_granite", "stone", "6a6762")
D("lmk_brick", "stone", "6a4638")
D("lmk_brick_dk", "stone", "47322a")
D("lmk_plaster", "concrete", "9c968a")
D("lmk_plaster_dk", "concrete", "6c675e")
D("lmk_concrete", "concrete", "838078")
D("lmk_concrete_dk", "concrete", "585650")
D("lmk_mud", "soil", "8a6f50")
D("lmk_mud_dk", "soil", "6a5339")
D("lmk_mud_lt", "soil", "a08562")
# ---------------- roofs ----------------
D("lmk_slate", "stone", "3b3e42")
D("lmk_leadroof", "metal", "585c5e", rough=0.65, rust=0.1)
D("lmk_copper", "patina", "5d7c70")
D("lmk_thatch", "fabric", "6e6248", coarse=1.0, weave=0.15)
D("lmk_roof_tile", "stone", "6b4a3e")
# ---------------- water marks, growth ----------------
D("lmk_tide", "plant", "36443a")          # algae band at the waterline
D("lmk_wet", "soil", "3b3832")            # silt crust below the waterline
D("lmk_moss", "plant", "44583a")
D("lmk_ivy", "plant", "3a4d32")
D("lmk_kelp", "plant", "34463a")
D("lmk_barnacle", "bone", "a29c8a")
D("lmk_ash", "ash", "67635d")
D("lmk_soot", "ash", "2a2826")
# ---------------- wood, metal, cloth ----------------
D("lmk_wood", "wood", "5d4b3a", weathered=0.5)
D("lmk_wood_dk", "wood", "3a2e25", weathered=0.3)
D("lmk_wood_grey", "wood", "77706a", weathered=1.0)
D("lmk_wood_lowao", "wood_lowao", "6a5a48", weathered=0.6)
D("lmk_parquet", "wood", "65492f")
D("lmk_gilt", "metal", "8e7748", rough=0.45, tarnish=0.55)
D("lmk_iron", "metal", "33353a", rough=0.6, rust=0.45)
D("lmk_truss", "metal", "4a4e52", rough=0.5, rust=0.55)
D("lmk_brass", "metal", "8a6d38", rough=0.4, tarnish=0.5)
D("lmk_velvet", "fabric", "5a2c2a")
D("lmk_curtain", "fabric", "4c2524")
D("lmk_cloth_pale", "fabric", "9a9384")
D("lmk_seat", "plastic", "5c6874")
D("lmk_seat_red", "plastic", "6d3c36")
D("lmk_paint_white", "painted", "a9a59a", rust=0.35)
D("lmk_paint_white_lowao", "painted_lowao", "a8a498", rust=0.3)
D("lmk_lacquer", "painted", "773a30", rust=0.25)
D("lmk_jade", "enamel", "4b705f")
D("lmk_jade_dk", "enamel", "34503f")
# ---------------- glass, ice ----------------
D("lmk_glass", "glass", "45555a")
D("lmk_glass_blue", "glass", "4b5d72")
D("lmk_glass_red", "glass", "6b4a46")
D("lmk_glass_gold", "glass", "887548")
D("lmk_obsidian", "glass", "121317", rough=0.1)
D("lmk_mirror", "metal", "b8c0c2", rough=0.08, wear=0.15)
D("lmk_ice", "ice", "c0dbe4")
D("lmk_ice_deep", "ice", "86a8ba")
D("lmk_sand_glass", "glass", "a8946c", rough=0.35)
D("lmk_water", "water", "2c4a52")
D("lmk_gravel", "sand", "6f6b64")
D("lmk_tile_white", "enamel", "b8b4a8")
D("lmk_tile_dark", "enamel", "3c3f3e")
D("lmk_shopfront", "metal", "4c5053", rough=0.45, rust=0.3)
D("lmk_signboard", "painted", "6d7470", rust=0.45)


# =====================================================================================================
# basic utilities
# =====================================================================================================
def kind_of(ob):
    return MAT.PRESETS.get(ob.get("ak_color", "ash"), ("ash",))[0] if ob is not None else "ash"


def merge(objs, name="merged", nobevel=True):
    """Join many small objects into one (fewer objects = faster export). Keeps per-face materials."""
    objs = [o for o in flat(objs) if o is not None]
    if not objs:
        return None
    ob = K.join(objs, name)
    if nobevel:
        ob["ak_nobevel"] = True
    return ob


def boolean(ob, cutters, op="DIFFERENCE"):
    """Exact boolean of ob with the (joined) cutter objects, which are deleted afterwards."""
    cutters = [c for c in flat(cutters) if c is not None]
    if not cutters:
        return ob
    c = cutters[0] if len(cutters) == 1 else K.join(cutters, "cutters")
    m = ob.modifiers.new("cut", 'BOOLEAN')
    m.operation = op
    m.solver = 'EXACT'
    m.use_self = True          # joined cutters may overlap each other
    m.object = c
    n0 = len(ob.data.polygons)
    K.apply_modifiers(ob)
    K.delete(c)
    if n0 and not len(ob.data.polygons):
        print(f"[AK] WARNING boolean emptied {ob.name}")
    return ob


def arch_pts(w, h, kind="round", n=10):
    """Opening outline in (x, z): width w, total height h, base at z=0, centred on x=0.
    kind: rect | round | pointed | lancet | segmental | horseshoe | ogee | trefoil(=pointed) ."""
    r = w / 2.0
    if kind == "rect" or h <= r * 0.2:
        return [(-r, 0), (r, 0), (r, h), (-r, h)]
    pts = [(-r, 0.0), (r, 0.0)]
    if kind == "round":
        s = h - r
        pts += [(r * math.cos(math.pi * i / n), s + r * math.sin(math.pi * i / n)) for i in range(n + 1)]
    elif kind in ("pointed", "lancet", "trefoil"):
        R = w * (0.85 if kind == "pointed" else 1.25)
        c = r - R                      # right arc centre x (left arc mirrored)
        ang = math.acos(max(-1, min(1, (R - r) / R)))
        rise = R * math.sin(ang)
        s = h - rise
        right = [(c + R * math.cos(ang * i / n), s + R * math.sin(ang * i / n)) for i in range(n + 1)]
        pts += right[:-1] + [(0.0, h)] + [(-x, z) for (x, z) in reversed(right[:-1])]
    elif kind == "segmental":
        rise = min(r * 0.45, h * 0.4)
        R = (r * r + rise * rise) / (2 * rise)
        s = h - rise
        a0 = math.asin(r / R)
        pts += [(R * math.sin(a0 - 2 * a0 * i / n), s - (R - rise) + R * math.cos(a0 - 2 * a0 * i / n)) for i in range(n + 1)]
    elif kind == "horseshoe":
        R = r * 1.15
        s = h - R
        a0 = math.asin(r / R)
        pts = [(-r, 0.0), (r, 0.0)]
        for i in range(n + 1):
            a = -(math.pi / 2 - a0) + (math.pi + 2 * (math.pi / 2 - a0)) * i / n
            pts.append((R * math.cos(a), s + R * math.sin(a)))
        pts[2] = (r, pts[2][1])
        pts[-1] = (-r, pts[-1][1])
    elif kind == "ogee":
        rise = r * 1.5
        s = h - rise
        right = [(r * (0.5 + 0.5 * math.cos(math.pi * i / n)), s + rise * i / n) for i in range(n + 1)]
        pts += right[:-1] + [(0.0, h)] + [(-x, z) for (x, z) in reversed(right[:-1])]
    return pts


def cutter_xz(outline, y=0.0, depth=4.0, loc=(0, 0, 0)):
    """Prism through a wall in the XZ plane (outline in x,z) extruded along Y, centred on y."""
    o = slab(outline, depth, color="ash", name="cutter")
    move(o, rot=(90, 0, 0), loc=(loc[0], y + loc[1], loc[2]))
    return o


def cutter_xy(outline, z0, z1):
    """Vertical prism (outline in x,y) from z0 to z1 - punches holes through floors and vaults."""
    o = slab(outline, z1 - z0, color="ash", name="cutter")
    move(o, loc=(0, 0, (z0 + z1) / 2))
    return o


def panel(outline, T, color, y=0.0, openings=(), name="panel"):
    """Solid wall in the XZ plane: polygon outline [(x, z)] extruded T along Y (centred on y).
    openings: [(x, z_bottom, width, height, kind)] cut through with an exact boolean."""
    ob = slab(outline, T, color=color, name=name)
    move(ob, rot=(90, 0, 0), loc=(0, y, 0))
    cuts = [cutter_xz(arch_pts(w, h, k), y=y, depth=T + 2.0, loc=(x, 0, zb)) for (x, zb, w, h, k) in openings]
    return boolean(ob, cuts)


def wall(L, H, T, color, openings=(), x=0.0, y=0.0, z0=0.0, rotz=0.0, name="wall"):
    """Straight wall along X (length L centred on x), thickness T centred on y, z0..z0+H, with openings
    (x_local, z_bottom_local, w, h, kind). Rotated about the world origin by rotz AFTER placement."""
    ob = box((L, T, H), loc=(x, y, z0 + H / 2), color=color, name=name)
    cuts = [cutter_xz(arch_pts(w, h, k), y=y, depth=T + 2.0, loc=(x + ox, 0, z0 + zb)) for (ox, zb, w, h, k) in openings]
    boolean(ob, cuts)
    if rotz:
        move(ob, rot=(0, 0, rotz))
    return ob


def gable_outline(W, H, rise, z0=0.0):
    return [(-W / 2, z0), (W / 2, z0), (W / 2, z0 + H), (0.0, z0 + H + rise), (-W / 2, z0 + H)]


def ragged_line(x0, x1, z, amp, seed, step=1.2):
    rnd = random.Random(seed)
    n = max(2, int(abs(x1 - x0) / step))
    return [(x0 + (x1 - x0) * i / n, z + (rnd.uniform(-amp, amp) if 0 < i < n else 0)) for i in range(n + 1)]


def break_top(ob, x0, x1, profile, y=0.0, depth=6.0, ztop=200.0):
    """Remove everything above a ragged profile [(x, z)] (in the XZ plane) from ob: ruined wall tops."""
    out = [(x0 - 0.5, ztop)] + [(x0 - 0.5, profile[0][1])] + list(profile) + [(x1 + 0.5, profile[-1][1]), (x1 + 0.5, ztop)]
    return boolean(ob, [cutter_xz(out, y=y, depth=depth)])


def notch(ob, outline_xz, y=0.0, depth=6.0):
    return boolean(ob, [cutter_xz(outline_xz, y=y, depth=depth)])


def rotz_parts(parts, deg, loc=(0, 0, 0)):
    return xf(flat(parts), rot=(0, 0, deg), loc=loc)


# =====================================================================================================
# weathering: waterlines, snow, moss, ivy, ice
# =====================================================================================================
_NO_TIDE = {"glow", "void", "glass", "metal", "rust", "water", "ice", "snow", "plant", "patina"}


def waterline(parts, zw, band=1.4, algae="lmk_tide", wet="lmk_wet"):
    """Stain everything below the water level: faces in [zw-band, zw] get algae, faces below get silt.
    Faces are split exactly at both heights (bmesh bisect) so the line is crisp."""
    for ob in flat(parts):
        if ob is None or ob.type != 'MESH':
            continue
        if kind_of(ob) in _NO_TIDE:
            continue
        zs = [v.co.z for v in ob.data.vertices]
        if not zs or min(zs) >= zw:
            continue
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        for zc in (zw, zw - band):
            if min(zs) < zc < max(zs):
                geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
                bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, zc), plane_no=(0, 0, 1))
        bm.to_mesh(ob.data)
        bm.free()
        names = [m.get("ak_color") if m else None for m in ob.data.materials]
        base = ob.get("ak_color", names[0] if names else "ash")
        idx = {}
        for nm in (algae, wet):
            if nm not in names:
                ob.data.materials.append(MAT.material(nm))
                names.append(nm)
            idx[nm] = names.index(nm)
        for p in ob.data.polygons:
            z = p.center.z
            if z < zw - band:
                p.material_index = idx[wet]
            elif z < zw:
                p.material_index = idx[algae]
        ob["ak_color"] = base
    return parts


def snow_on(objs, thresh=0.5, thick=0.3, noise=0.2, seed=0, color="snow"):
    out = []
    for i, o in enumerate(flat(objs)):
        c = cap_layer(o, color, thresh=thresh, thick=thick, lift=0.03, noise_amt=noise, seed=seed + i, ragged=0.2)
        if c is not None:
            out.append(c)
    return out


def moss_on(objs, thresh=0.6, thick=0.08, seed=0, color="lmk_moss", ragged=0.45):
    out = []
    for i, o in enumerate(flat(objs)):
        c = cap_layer(o, color, thresh=thresh, thick=thick, lift=0.02, noise_amt=0.06, seed=seed + i, ragged=ragged)
        if c is not None:
            out.append(c)
    return out


def drift(loc, rx, ry, h, color="snow", seed=0, nt=18, nr=4, rot=0.0, exp=1.8):
    """Low irregular heap (snow drift, sand drift, ash, silt) on z=loc.z, radii rx, ry, height h.
    exp: profile exponent (1.8 = rounded heap, 4-6 = flat-topped bank with steep sides)."""
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6) for _ in range(3)]
    m = mound(lambda x, y, u: h * (1 - u ** exp) * (1 + 0.15 * math.sin(x * 0.7 + ph[0]) * math.cos(y * 0.6 + ph[1])),
              lambda t: 1.0 + 0.18 * math.sin(3 * t + ph[2]) + 0.1 * math.sin(5 * t + ph[0]), nr=nr, nt=nt, color=color)
    move(m, scale=(rx, ry, 1.0))
    move(m, rot=(0, 0, rot), loc=loc)
    return m


def icicles(p0, p1, n, length=(0.5, 1.6), r=0.1, seed=0, color="lmk_ice"):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        t = (i + rnd.uniform(0.2, 0.8)) / n
        p = [a + (b - a) * t for a, b in zip(p0, p1)]
        L = rnd.uniform(*length)
        out.append(cone(r * rnd.uniform(0.7, 1.3), L, loc=(p[0], p[1], p[2] - L / 2), rot=(180, 0, 0), color=color, segs=5))
    return [merge(out, "icicles")]


def ivy(points, seed=0, leaves=14, r=0.07, leaf=0.45, color="lmk_ivy"):
    """Climbing vine with leaf clusters along it (one merged object)."""
    return [merge(vine(points, r=r, color="bark_dark", leaves=leaves, leaf_color=color, seed=seed, leaf_size=leaf), "ivy")]


def ivy_curtain(x0, x1, y, ztop, zbot, n=6, seed=0, color="lmk_ivy", face=-1):
    """Several ivy strands hanging down a wall face (face=-1: wall faces -Y)."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rnd.uniform(0.2, 0.8)) / n
        zb = rnd.uniform(zbot, (zbot + ztop) / 2)
        pts = [(x + rnd.uniform(-0.5, 0.5), y + face * 0.12, ztop - (ztop - zb) * k / 4) for k in range(5)]
        out += vine(pts, r=0.06, color="bark_dark", leaves=int((ztop - zb) * 1.2), leaf_color=color, seed=seed + i, leaf_size=0.5)
    return [merge(out, "ivy")]


def hanging_kelp(x0, x1, y, z, n=6, seed=0, L=(1.0, 3.0), color="lmk_kelp"):
    rnd = random.Random(seed)
    pts = [(x0 + (x1 - x0) * (i + rnd.uniform(0.1, 0.9)) / n, y, z) for i in range(n)]
    return [merge(hanging_strands(pts, lambda r: r.uniform(*L), r=0.07, color=color, seed=seed, sway=0.3), "kelp")]


def patches(x0, x1, y0, y1, z, n, seed=0, size=(0.8, 2.4), color="lmk_moss", thick=0.06):
    """Irregular flat patches (moss, algae, soot, lichen) lying on a flat surface at height z."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        rx, ry = rnd.uniform(*size), rnd.uniform(*size) * 0.75
        o = [(math.cos(TAU * k / 10) * rx * rnd.uniform(0.7, 1.15), math.sin(TAU * k / 10) * ry * rnd.uniform(0.7, 1.15)) for k in range(10)]
        out.append(nob(slab(o, thick, loc=(rnd.uniform(x0 + rx, x1 - rx), rnd.uniform(y0 + ry, y1 - ry), z + thick / 2 + 0.01),
                            rot=(0, 0, rnd.uniform(0, 180)), color=color)))
    return [merge(out, "patches")]


def barnacles(x0, x1, y, z0, z1, n, seed=0, face=-1):
    rnd = random.Random(seed)
    out = [nob(ico(rnd.uniform(0.1, 0.22), loc=(rnd.uniform(x0, x1), y + face * 0.05, rnd.uniform(z0, z1)),
                   color="lmk_barnacle", subdiv=1, scale=(1, 0.6, 1))) for _ in range(n)]
    return [merge(out, "barnacles")]


def puddles(x0, x1, y0, y1, z, n, seed=0, size=(1.0, 3.0), color="lmk_water"):
    """Thin, irregular water puddles lying 0.03 above a floor."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        rx, ry = rnd.uniform(*size), rnd.uniform(*size) * 0.7
        o = [(math.cos(TAU * k / 12) * rx * (1 + 0.2 * math.sin(3 * k + i)), math.sin(TAU * k / 12) * ry * (1 + 0.2 * math.cos(2 * k + i)))
             for k in range(12)]
        out.append(nob(slab(o, 0.04, loc=(rnd.uniform(x0 + rx, x1 - rx), rnd.uniform(y0 + ry, y1 - ry), z + 0.03),
                            rot=(0, 0, rnd.uniform(0, 180)), color=color)))
    return [merge(out, "puddles")]


# =====================================================================================================
# rubble
# =====================================================================================================
def rubble(cx, cy, cz, rad, n, color="lmk_limestone", seed=0, size=(0.5, 1.6), flatness=0.6, ry=None):
    rnd = random.Random(seed)
    out = []
    ry = ry if ry is not None else rad
    for i in range(n):
        a = rnd.uniform(0, TAU)
        r = math.sqrt(rnd.random())
        s = rnd.uniform(*size)
        out.append(chunk((s, s * rnd.uniform(0.6, 1.2), s * flatness), loc=(cx + math.cos(a) * r * rad, cy + math.sin(a) * r * ry,
                                                                          cz + s * flatness * 0.35),
                         rot=(rnd.uniform(-25, 25), rnd.uniform(-25, 25), rnd.uniform(0, 180)), color=color, seed=seed * 31 + i,
                         cuts=1))
        zmin = min(v.co.z for v in out[-1].data.vertices)
        if zmin < cz - 0.05:
            move(out[-1], loc=(0, 0, cz - 0.05 - zmin))
    return [merge(out, "rubble")]


def rubble_heap(cx, cy, cz, rx, ry, h, color="lmk_limestone", seed=0, n=14, size=(0.6, 1.8)):
    """A mound of fallen masonry: a lumpy core heap plus blocks on top."""
    out = [drift((cx, cy, cz), rx, ry, h, color=color, seed=seed, nt=16, nr=4)]
    out[0]["ak_hard"] = False
    rnd = random.Random(seed)
    blocks = []
    for i in range(n):
        a = rnd.uniform(0, TAU)
        u = math.sqrt(rnd.random()) * 0.85
        x, y = cx + math.cos(a) * u * rx, cy + math.sin(a) * u * ry
        z = cz + h * (1 - u ** 1.8) * 0.85
        s = rnd.uniform(*size)
        blocks.append(chunk((s * 1.3, s, s * 0.7), loc=(x, y, z), rot=(rnd.uniform(-30, 30), rnd.uniform(-30, 30), rnd.uniform(0, 180)),
                            color=color, seed=seed * 17 + i, cuts=1))
    out.append(merge(blocks, "heap_blocks"))
    return out


# =====================================================================================================
# architectural parts
# =====================================================================================================
def column(r, h, color, loc=(0, 0, 0), style="tuscan", segs=16, broken=None, seed=0, base=True):
    """Classical/other columns built as one lathe. style: tuscan | doric | papyrus | lotus | slender | drum.
    broken = height at which the shaft snaps (ragged top + fallen-off nothing)."""
    x, y, z = loc
    if style == "papyrus":
        prof = [(r * 1.25, 0), (r * 1.25, r * 0.35), (r * 1.05, r * 0.45), (r * 1.08, r * 1.2), (r * 1.0, h * 0.25),
                (r * 0.88, h * 0.72), (r * 0.8, h * 0.76), (r * 0.82, h * 0.79), (r * 1.25, h * 0.88), (r * 1.55, h * 0.96),
                (r * 1.5, h * 0.97), (r * 1.1, h * 0.975), (r * 1.1, h)]
    elif style == "lotus":
        prof = [(r * 1.2, 0), (r * 1.2, r * 0.3), (r * 1.0, r * 0.4), (r * 1.0, h * 0.78), (r * 0.9, h * 0.8),
                (r * 1.15, h * 0.86), (r * 1.2, h * 0.92), (r * 0.95, h * 0.97), (r * 0.95, h)]
    elif style == "slender":
        prof = [(r * 1.4, 0), (r * 1.4, r * 0.4), (r * 1.0, r * 0.7), (r * 0.95, h - r * 0.9), (r * 1.3, h - r * 0.4),
                (r * 1.3, h)]
    elif style == "drum":
        prof = [(r, 0), (r, h)]
    else:   # tuscan / doric
        bh = r * 0.55 if base else 0
        ha = h - r * 0.3            # abacus sits on top, column top = h
        prof = ([(r * 1.32, 0), (r * 1.32, bh * 0.45), (r * 1.18, bh * 0.6), (r * 1.15, bh * 0.85), (r * 1.0, bh)] if base else [(r, 0)])
        prof += [(r * 0.98, h * 0.35), (r * 0.86, ha - r * 0.5), (r * 0.94, ha - r * 0.42), (r * 0.88, ha - r * 0.34),
                 (r * 1.22, ha - r * 0.04), (r * 1.22, ha)]
    if broken is not None:
        prof = [p for p in prof if p[1] < broken] + [(r * 0.9, broken)]
    col = lathe(prof, color=color, segs=segs, name="column")
    if broken is not None:   # ragged break
        rnd = random.Random(seed)
        for v in col.data.vertices:
            if v.co.z > broken - 0.01:
                v.co.z = broken + rnd.uniform(-r * 0.6, r * 0.25)
        col.data.update()
    move(col, loc=(x, y, z))
    out = [col]
    if style in ("tuscan", "doric") and broken is None:
        out.append(box((r * 2.7, r * 2.7, r * 0.3), loc=(x, y, z + h - r * 0.15), color=color))   # abacus
    return out


def pier_gothic(r, h, color, loc=(0, 0, 0), shafts=4, segs=12):
    """Compound Gothic pier: core + engaged shafts, moulded base and capital ring."""
    x, y, z = loc
    out = [cyl(r, h, loc=(x, y, z + h / 2), color=color, segs=segs)]
    sh = []
    for k in range(shafts):
        a = TAU * k / shafts + math.pi / 4
        sh.append(cyl(r * 0.38, h, loc=(x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95, z + h / 2), color=color, segs=8))
    out.append(merge(sh, "shafts", nobevel=False))
    out.append(lathe([(r * 1.6, 0), (r * 1.6, r * 0.5), (r * 1.35, r * 0.75), (r * 1.25, r * 1.0)], loc=(x, y, z), color=color, segs=segs))
    out.append(lathe([(r * 1.2, 0), (r * 1.55, r * 0.5), (r * 1.55, r * 0.75), (r * 1.2, r * 0.75)], loc=(x, y, z + h - r * 0.75), color=color,
                     segs=segs))
    return out


def arch_curve(w, h, kind="round", n=12, x=0.0, y=0.0, z0=0.0, plane="XZ"):
    """3-D points of an arch intrados (springing at z0), for ribs and frames."""
    pts = arch_pts(w, h, kind, n)[2:]
    out = []
    for (px, pz) in pts:
        if plane == "XZ":
            out.append((x + px, y, z0 + pz))
        else:
            out.append((x, y + px, z0 + pz))
    return out


def rib(w, h, kind, thick, color, x=0.0, y=0.0, z0=0.0, plane="XZ", n=12):
    """Moulded arch rib following an arch outline."""
    pts = arch_curve(w - thick, h - thick * 0.5, kind, n, x, y, z0, plane)
    return tube(pts, thick / 2, color=color, segs=6, flat=0.8, name="rib")


def arch_height_at(outline_xz, x):
    """z of the arch intrados (top of an opening outline from arch_pts, already offset) at abscissa x."""
    pts = outline_xz[2:]
    best = None
    for (xa, za), (xb, zb) in zip(pts[:-1], pts[1:]):
        if min(xa, xb) - 1e-6 <= x <= max(xa, xb) + 1e-6 and abs(xb - xa) > 1e-6:
            z = za + (zb - za) * (x - xa) / (xb - xa)
            best = z if best is None else max(best, z)
    return best if best is not None else max(z for (_, z) in outline_xz)


def frame_outline(outline_xz, y, r, color, closed=False):
    pts = [(px, y, pz) for (px, pz) in outline_xz]
    if closed:
        pts.append(pts[0])
    return tube(pts, r, color=color, segs=5, name="frame")


def window(x, z0, w, h, kind, y, color="lmk_limestone", glass="lmk_glass", mullions=0, broken=0.6, seed=0, r=0.12,
           tracery=False):
    """Frame/tracery + partial glazing inside an opening that was already cut. Glazing faces Y."""
    rnd = random.Random(seed)
    out = []
    pts = arch_pts(w - r * 1.6, h - r * 0.8, kind, 12)
    outline = [(x + px, z0 + pz) for (px, pz) in pts]
    out.append(frame_outline(outline[2:] + [outline[0], outline[1], outline[2]] if kind != "rect" else outline, y, r, color,
                             closed=kind == "rect"))
    for i in range(mullions):
        mx = x - w / 2 + w * (i + 1) / (mullions + 1)
        top = arch_height_at(outline, mx) if kind != "rect" else z0 + h
        out.append(box((r * 1.4, r * 1.6, top - z0 - 0.3), loc=(mx, y, z0 + (top - z0 - 0.3) / 2), color=color))
    if tracery and kind in ("pointed", "lancet", "round"):
        rr = w * 0.18
        out.append(torus(rr, r * 0.6, loc=(x, y, z0 + h - w * 0.42), rot=(90, 0, 0), color=color, seg=14, seg2=5))
    # glazing: a few surviving panes
    panes = []
    nx = mullions + 1
    pw = (w - r * 2) / nx
    for i in range(nx):
        for j in range(max(1, int(h / 2.5))):
            if rnd.random() < broken:
                continue
            px = x - w / 2 + r + pw * (i + 0.5)
            pz = z0 + 0.3 + j * 2.5 + 1.2
            if pz + 1.2 > z0 + h - w * 0.35:
                continue
            panes.append(box((pw - 0.15, 0.05, 2.35), loc=(px, y, pz), color=glass))
    if panes:
        out.append(merge(panes, "panes"))
    return out


def rose_window(x, z, R, y, color="lmk_limestone", glass="lmk_glass_blue", spokes=12, broken=0.5, seed=0):
    rnd = random.Random(seed)
    out = [torus(R - 0.25, 0.32, loc=(x, y, z), rot=(90, 0, 0), color=color, seg=36, seg2=6),
           torus(R * 0.32, 0.22, loc=(x, y, z), rot=(90, 0, 0), color=color, seg=18, seg2=5)]
    sp = []
    for k in range(spokes):
        a = TAU * k / spokes
        rm = (R * 0.32 + R - 0.3) / 2
        L = R - 0.3 - R * 0.32
        sp.append(box((0.28, 0.4, L), loc=(x + math.cos(a) * rm, y, z + math.sin(a) * rm), rot=(0, -math.degrees(a) + 90, 0), color=color))
        if rnd.random() > 0.3:
            sp.append(torus(R * 0.16, 0.12, loc=(x + math.cos(a + math.pi / spokes) * R * 0.72, y, z + math.sin(a + math.pi / spokes) * R * 0.72),
                            rot=(90, 0, 0), color=color, seg=10, seg2=4))
    out.append(merge(sp, "rose_tracery"))
    gl = []
    for k in range(spokes):
        if rnd.random() < broken:
            continue
        a0, a1 = TAU * k / spokes + 0.05, TAU * (k + 1) / spokes - 0.05
        o = [(math.cos(a0) * R * 0.34, math.sin(a0) * R * 0.34)] + [(math.cos(a0 + (a1 - a0) * i / 3) * (R - 0.45), math.sin(a0 + (a1 - a0) * i / 3) * (R - 0.45)) for i in range(4)] + \
            [(math.cos(a1) * R * 0.34, math.sin(a1) * R * 0.34)]
        g = slab(o, 0.05, color=rnd.choice([glass, "lmk_glass_red", "lmk_glass_gold"]))
        move(g, rot=(90, 0, 0), loc=(x, y + 0.05, z))
        gl.append(g)
    if gl:
        out.append(merge(gl, "rose_glass"))
    return out


def stairs(w, n, rise, run, color, loc=(0, 0, 0), rotz=0.0, worn=0.0, seed=0, nosing=False):
    """Solid flight rising toward +Y; loc = bottom front edge centre. worn>0 chips the step edges."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        h = rise * (i + 1)
        s = box((w - rnd.uniform(0, worn), run + (0.1 if nosing else 0), h), loc=(0, run * (i + 0.5), h / 2), color=color)
        nob(s)
        out.append(s)
    o = merge(out, "stairs", nobevel=False)
    o["ak_nobevel"] = False
    move(o, rot=(0, 0, rotz), loc=loc)
    return o


def balustrade(L, h, color, loc=(0, 0, 0), rotz=0.0, spacing=0.9, missing=(), seed=0, rail=0.35):
    """Stone balustrade along X centred at loc: plinth, turned balusters, handrail. missing = x ranges removed."""
    rnd = random.Random(seed)
    x0 = -L / 2
    out = []
    def gone(x):
        return any(a <= x <= b for (a, b) in missing)
    segs = []
    xs = [x0 + i * (L / int(L / 4)) for i in range(int(L / 4) + 1)] if L >= 4 else [x0, -x0]
    for a, b in zip(xs[:-1], xs[1:]):
        if gone((a + b) / 2):
            continue
        segs.append((a, b))
    for (a, b) in segs:
        out.append(box((b - a, rail * 1.2, rail * 0.8), loc=((a + b) / 2, 0, rail * 0.4), color=color))
        out.append(box((b - a + 0.1, rail * 1.4, rail * 0.7), loc=((a + b) / 2, 0, h - rail * 0.35), color=color))
    bal = []
    prof = [(0.16, 0), (0.2, 0.08), (0.12, 0.2), (0.22, 0.45), (0.12, 0.78), (0.15, 0.9), (0.18, 1.0)]
    n = int(L / spacing)
    for i in range(n):
        x = x0 + (i + 0.5) * L / n
        if gone(x):
            continue
        hh = h - rail * 1.5
        bal.append(nob(lathe([(r * rail / 0.35, rail * 0.8 + z * hh) for (r, z) in prof], loc=(x, 0, 0), color=color, segs=6)))
    if bal:
        out.append(merge(bal, "balusters"))
    for x in xs:
        if not gone(x):
            out.append(box((rail * 1.6, rail * 1.6, h), loc=(x, 0, h / 2), color=color))   # newels
    return xf(out, rot=(0, 0, rotz), loc=loc)


def railing(L, h, color="lmk_iron", loc=(0, 0, 0), rotz=0.0, spacing=0.5, bent=0.0, seed=0, missing=()):
    """Thin iron railing along X (posts + bars + top rail)."""
    rnd = random.Random(seed)
    out = [tube([(-L / 2, 0, h), (L / 2, 0, h)], 0.06, color=color, segs=5), tube([(-L / 2, 0, 0.3), (L / 2, 0, 0.3)], 0.04, color=color, segs=4)]
    bars = []
    n = int(L / spacing)
    for i in range(n + 1):
        x = -L / 2 + i * L / n
        if any(a <= x <= b for (a, b) in missing):
            continue
        lean = rnd.uniform(-bent, bent)
        bars.append(nob(cyl(0.035, h, loc=(x, 0, h / 2), rot=(lean, 0, 0), color=color, segs=4)))
        if i % 2 == 0:
            bars.append(nob(cone(0.07, 0.25, loc=(x, 0, h + 0.12), color=color, segs=4)))
    out.append(merge(bars, "bars"))
    return xf(out, rot=(0, 0, rotz), loc=loc)


def crenellations(L, T, h, color, loc=(0, 0, 0), rotz=0.0, merlon=1.6, gap=1.2, seed=0, broken=0.15):
    rnd = random.Random(seed)
    out = []
    n = int((L + gap) / (merlon + gap))
    span = n * merlon + (n - 1) * gap
    for i in range(n):
        if rnd.random() < broken:
            continue
        x = -span / 2 + merlon / 2 + i * (merlon + gap)
        hh = h * rnd.uniform(0.7, 1.0) if rnd.random() < 0.3 else h
        out.append(box((merlon, T, hh), loc=(x, 0, hh / 2), color=color))
    return xf([merge(out, "merlons", nobevel=False)], rot=(0, 0, rotz), loc=loc)


def flagstones(W, Dp, size, color, z=0.0, seed=0, missing=0.08, sink=0.12, color2=None, thick=0.4):
    """Paving of separate flagstones over [-W/2,W/2]x[-Dp/2,Dp/2], top at ~z. Some tilted/sunk/missing."""
    rnd = random.Random(seed)
    nx, ny = max(1, int(round(W / size))), max(1, int(round(Dp / size)))
    sx, sy = W / nx, Dp / ny
    a, b = [], []
    for i in range(nx):
        for j in range(ny):
            if rnd.random() < missing:
                continue
            off = (sx * 0.5 if j % 2 else 0) if False else 0
            cx, cy_ = -W / 2 + (i + 0.5) * sx + off, -Dp / 2 + (j + 0.5) * sy
            dz = -rnd.uniform(0, sink) if rnd.random() < 0.3 else 0
            t = box((sx - 0.12, sy - 0.12, thick), loc=(cx, cy_, z - thick / 2 + dz),
                    rot=(rnd.uniform(-1.5, 1.5) if dz else 0, rnd.uniform(-1.5, 1.5) if dz else 0, rnd.uniform(-1, 1)),
                    color=color if (color2 is None or (i + j) % 2 == 0) else color2)
            nob(t)
            (a if (color2 is None or (i + j) % 2 == 0) else b).append(t)
    out = [merge(a, "flags")]
    if b:
        out.append(merge(b, "flags2"))
    return out


def floor_slab(W, Dp, T, color, z=0.0, x=0.0, y=0.0):
    """Floor slab with top at z."""
    return box((W, Dp, T), loc=(x, y, z - T / 2), color=color)


def roof_plane(L, slope_len, T, color, course=0.9, lip=0.14):
    """Stepped shingle/tile courses along X. Eave edge at y=0,z=0; plane lies flat toward +Y (rotate after)."""
    prof = [(0.0, -T), (0.0, lip)]
    s = 0.0
    while s < slope_len - course * 0.3:
        s2 = min(s + course, slope_len)
        prof.append((s2, 0.02))
        if s2 < slope_len - 1e-3:
            prof.append((s2, lip))
        s = s2
    prof += [(slope_len, -T)]
    o = slab(prof, L, color=color, name="roofplane")
    # profile x -> +Y, profile y -> +Z, extrusion -> X
    o.data.transform(Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))))
    o.data.update()
    o["ak_nobevel"] = True
    return o


def gable_roof(L, Dp, z_eave, pitch, color, overhang=1.0, T=0.5, course=0.9, x=0.0, y=0.0, ridge_cap=None, broken=None, seed=0):
    """Pitched roof with the ridge along X, eaves at y=y±(Dp/2+overhang). Returns parts."""
    run = Dp / 2 + overhang
    sl = run / math.cos(math.radians(pitch))
    out = []
    for s in (-1, 1):
        p = roof_plane(L + 2 * overhang * 0.5, sl, T, color, course=course)
        move(p, rot=(pitch, 0, 0))
        move(p, loc=(0, -run, 0))
        if s > 0:
            move(p, scale=(1, -1, 1))
            bm = bmesh.new(); bm.from_mesh(p.data); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(p.data); bm.free()
        move(p, loc=(x, y, z_eave - overhang * math.tan(math.radians(pitch))))
        out.append(p)
    rise = Dp / 2 * math.tan(math.radians(pitch))
    if ridge_cap:
        out.append(box((L + overhang, 0.7, 0.5), loc=(x, y, z_eave + rise + 0.05), rot=(0, 0, 0), color=ridge_cap))
    if broken:
        bx0, bx1, side = broken
        cut = box((bx1 - bx0, run + 1, rise + 3), loc=(x + (bx0 + bx1) / 2, y + side * (run / 2 + 0.6), z_eave + rise / 2))
        for p in out:
            boolean(p, [dup(cut)])
        K.delete(cut)
    return out


def hip_roof(W, Dp, H, color, z0=0.0, overhang=0.8, x=0.0, y=0.0):
    """Solid hipped roof block (ridge along X)."""
    Wt, Dt = W + 2 * overhang, Dp + 2 * overhang
    ridge = max(0.02, (Wt - Dt) / Wt)
    return box((Wt, Dt, H), loc=(x, y, z0 + H / 2), color=color, taper=(ridge, 0.02))


def curved_roof(W, Dp, H, color, z0=0.0, lift=1.2, ridge_w=None, T=0.6, nseg=7, per=6, x=0.0, y=0.0, concave=1.8):
    """East-Asian hipped roof with concave slopes and upturned corners. Eave rectangle W x Dp at z0,
    ridge (length ridge_w) at z0+H. Closed solid (soffit underneath)."""
    rw = ridge_w if ridge_w is not None else max(0.5, W - Dp)
    rings = []
    for i in range(nseg + 1):
        t = i / nseg
        hx = (W / 2) * (1 - t) + (rw / 2) * t
        hy = (Dp / 2) * (1 - t) + 0.25 * t
        z = z0 + H * t ** concave
        ring = []
        for side in range(4):
            for k in range(per):
                u = k / per
                if side == 0:
                    px, py = -hx + 2 * hx * u, -hy
                elif side == 1:
                    px, py = hx, -hy + 2 * hy * u
                elif side == 2:
                    px, py = hx - 2 * hx * u, hy
                else:
                    px, py = -hx, hy - 2 * hy * u
                cu = max(abs(px) / max(hx, 1e-3), abs(py) / max(hy, 1e-3))
                corner = (abs(px) / max(hx, 1e-3)) * (abs(py) / max(hy, 1e-3))
                zz = z + lift * (1 - t) ** 2 * corner ** 3
                ring.append((x + px, y + py, zz))
        rings.append(ring)
    # soffit ring (underside at the eave)
    under = [(px, py, pz - T) for (px, py, pz) in rings[0]]
    inner = [(x + (px - x) * 0.85, y + (py - y) * 0.8, z0 - T + 0.1) for (px, py, pz) in rings[0]]
    secs = [inner, under] + rings
    o = loft(secs, color=color, name="curved_roof", cap=True, hard=True)
    return o


def pyramid_roof(R, H, color, z0=0.0, sides=4, x=0.0, y=0.0, rot=45.0):
    return cone(R, H, loc=(x, y, z0 + H / 2), rot=(0, 0, rot), color=color, segs=sides)


def dome_shell(R, T, color, e0=0.0, e1=90.0, a0=0.0, a1=360.0, segs=32, n=10, z0=0.0, x=0.0, y=0.0, onion=0.0, name="dome"):
    """Spherical (onion>0: bulbous) shell between elevation angles e0..e1 (deg), azimuth a0..a1."""
    def pr(e, rad):
        t = math.radians(e)
        rr = rad * math.cos(t)
        zz = rad * math.sin(t)
        if onion:
            rr *= 1 + onion * math.sin(t * 2) * 0.5
            zz *= 1 + onion * 0.6 * (e / 90.0) ** 2
        return (max(rr, 0.05), zz)
    prof = [pr(e0 + (e1 - e0) * i / n, R) for i in range(n + 1)] + [pr(e1 - (e1 - e0) * i / n, R - T) for i in range(n + 1)]
    return revolve(prof, a0, a1, segs=segs, color=color, name=name, loc=(x, y, z0))


def vault(span, length, T, color, kind="round", z0=0.0, x=0.0, y=0.0, n=12, axis="Y", rise=None):
    """Barrel vault shell: arch section of inner width `span` springing at z0 (nothing below z0), extruded `length`
    along axis. kind round | pointed | segmental (rise = crown height for segmental)."""
    if kind == "round":
        hi, ho = span / 2, span / 2 + T
    elif kind == "segmental":
        rr = rise or span * 0.2
        hi, ho = rr / 0.4 + 1e-3, (rr + T) / 0.4
    else:
        hi, ho = span * 0.75, span * 0.75 + T * 1.3
    inner = arch_pts(span, hi, kind, n)[2:]
    outer = arch_pts(span + 2 * T, ho, kind, n)[2:]
    zs = inner[0][1]
    inner = [(px, pz - zs) for (px, pz) in inner]
    outer = [(px, max(0.0, pz - zs)) for (px, pz) in outer]
    sec = list(outer) + list(reversed(inner))
    sections = []
    for yy in (-length / 2, length / 2):
        if axis == "Y":
            sections.append([(x + px, y + yy, z0 + pz) for (px, pz) in sec])
        else:
            sections.append([(x + yy, y + px, z0 + pz) for (px, pz) in sec])
    return loft(sections, color=color, name="vault", hard=True)


def vault_inner_z(span, kind="round", rise=None, n=16):
    """Inner arch outline (x, z) of vault() with the springing at z=0 - for ribs and fittings."""
    if kind == "round":
        hi = span / 2
    elif kind == "segmental":
        hi = (rise or span * 0.2) / 0.4 + 1e-3
    else:
        hi = span * 0.75
    pts = arch_pts(span, hi, kind, n)
    zs = pts[2][1]
    return [(px, pz - zs) if i >= 2 else (px, 0.0) for i, (px, pz) in enumerate(pts)]


def extrude_x(profile_yz, L, color, x=0.0, name="prism"):
    """Prism: polygon [(y, z)] extruded along X (length L centred on x)."""
    o = slab(profile_yz, L, color=color, name=name)
    o.data.transform(Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))))
    o.data.update()
    move(o, loc=(x, 0, 0))
    return o


def pinnacle(r, h, color, loc=(0, 0, 0), crockets=True):
    x, y, z = loc
    out = [box((r * 2, r * 2, h * 0.45), loc=(x, y, z + h * 0.225), color=color),
           cone(r * 1.15, h * 0.6, loc=(x, y, z + h * 0.45 + h * 0.3), rot=(0, 0, 45), color=color, segs=4)]
    if crockets:
        cr = [nob(ico(r * 0.28, loc=(x + math.cos(a) * r * 0.75 * (1 - f), y + math.sin(a) * r * 0.75 * (1 - f), z + h * (0.5 + 0.45 * f)),
                      color=color, subdiv=1)) for f in (0.2, 0.55) for a in (0.785, 2.356, 3.927, 5.498)]
        out.append(merge(cr, "crockets"))
    return out


def buttress(w, d, h, color, loc=(0, 0, 0), rotz=0.0, steps=2):
    """Stepped wall buttress projecting toward -Y from the wall face at loc (bottom centre on the face)."""
    out = []
    for i in range(steps):
        hh = h * (1 - i * 0.35)
        dd = d * (1 - i * 0.3)
        out.append(box((w, dd, hh * (0.62 if i < steps - 1 else 1)), loc=(0, -dd / 2, hh * (0.62 if i < steps - 1 else 1) / 2), color=color))
        out.append(wedge((w, dd, h * 0.12), loc=(0, -dd / 2, hh * (0.62 if i < steps - 1 else 1) + h * 0.06), rot=(0, 0, 180), color=color))
    return xf(out, rot=(0, 0, rotz), loc=loc)


def door_leaf(w, h, color="lmk_wood_dk", loc=(0, 0, 0), rotz=0.0, planks=5, studs=True, arch=None):
    """Plank door leaf (hinge at local x=0, opens along +X), with iron straps."""
    out = []
    pw = w / planks
    for i in range(planks):
        out.append(box((pw - 0.04, 0.25, h), loc=(pw * (i + 0.5), 0, h / 2), color=color))
    pl = merge(out, "door_planks", nobevel=False)
    pl["ak_nobevel"] = False
    res = [pl]
    straps = [box((w * 0.95, 0.08, 0.3), loc=(w / 2, -0.16, h * f), color="lmk_iron") for f in (0.18, 0.5, 0.82)]
    res.append(merge(straps, "straps"))
    return xf(res, rot=(0, 0, rotz), loc=loc)


def candles_dead(x, y, z, n=3, seed=0):
    rnd = random.Random(seed)
    return [nob(cyl(0.12, rnd.uniform(0.3, 0.9), loc=(x + rnd.uniform(-0.4, 0.4), y + rnd.uniform(-0.3, 0.3), z + 0.3), color="wax", segs=6))
            for _ in range(n)]


def chandelier(x, y, z, R=2.2, arms=8, color="lmk_brass", drops=True, seed=0, fallen=False):
    """Dead chandelier hanging from z (top). fallen=True lies tilted on the floor at z."""
    rnd = random.Random(seed)
    out = [torus(R, 0.09, loc=(0, 0, -2.4), color=color, seg=24, seg2=5), torus(R * 0.55, 0.08, loc=(0, 0, -1.4), color=color, seg=18, seg2=5),
           cyl(0.12, 2.6, loc=(0, 0, -1.3), color=color, segs=8), sphere(0.35, loc=(0, 0, -2.6), color=color, segs=10, rings=6)]
    arm = []
    for k in range(arms):
        a = TAU * k / arms
        arm.append(tube([(0, 0, -2.2), (math.cos(a) * R * 0.6, math.sin(a) * R * 0.6, -2.0), (math.cos(a) * R, math.sin(a) * R, -2.3)], 0.05,
                        color=color, segs=4))
        arm.append(cyl(0.11, 0.18, loc=(math.cos(a) * R, math.sin(a) * R, -2.2), color=color, segs=6))
        if drops:
            for f in (0.45, 0.8):
                if rnd.random() < 0.7:
                    arm.append(nob(ico(0.1, loc=(math.cos(a + 0.3) * R * f, math.sin(a + 0.3) * R * f, -2.6 - rnd.uniform(0.2, 0.6)),
                                       color="crystal", subdiv=1, scale=(0.7, 0.7, 1.4))))
    out.append(merge(arm, "chand_arms"))
    if fallen:
        xf(out, rot=(25, 10, 0), loc=(x, y, z + 2.9))
    else:
        out.append(tube([(0, 0, 0), (0, 0, -0.6)], 0.04, color="lmk_iron", segs=4))
        xf(out, loc=(x, y, z))
    return out


# =====================================================================================================
# export
# =====================================================================================================
def finish(parts, name, W, Dp, H, notes, roblox="Anchored. Pivot bottom-centre of the footprint.", view=None, tex=None,
           enterable=False, check=True):
    """Export one landmark piece. W x Dp x H is the nominal module (used for the bounds check + notes)."""
    parts = [p for p in flat(parts) if p is not None]
    keep = set(p.name for p in parts)
    for o in list(bpy.context.scene.objects):
        if o.type == 'MESH' and o.name not in keep:
            K.delete(o)
    if check:
        mn, mx = K.bounds(parts)
        bad = []
        if mn.x < -W / 2 - 0.35 or mx.x > W / 2 + 0.35:
            bad.append(f"x {mn.x:.1f}..{mx.x:.1f}")
        if mn.y < -Dp / 2 - 0.35 or mx.y > Dp / 2 + 0.35:
            bad.append(f"y {mn.y:.1f}..{mx.y:.1f}")
        if mn.z < -0.35 or mx.z > H + 0.6:
            bad.append(f"z {mn.z:.1f}..{mx.z:.1f}")
        if bad:
            print(f"[AK] BOUNDS {name}: nominal {W}x{Dp}x{H}: " + ", ".join(bad))
    rb = roblox
    if enterable:
        rb += " Enterable: set CollisionFidelity = PreciseConvexDecomposition."
    return K.export_asset(parts, name, CAT, origin=(0, 0, 0), notes=f"Module {W} x {Dp} x {H} studs (W x D x H). " + notes,
                          roblox=rb, view=view, tex=tex)


def radial(parts, ang, rad, center=(0, 0, 0)):
    """Parts built facing -Y around the origin (their wall plane at y=0) are pushed out to radius `rad` and turned
    so they face outward along azimuth `ang` (deg), then moved to `center`."""
    parts = flat(parts)
    xf(parts, loc=(0, -rad, 0))
    xf(parts, rot=(0, 0, ang + 90), loc=center)
    return parts


def circle_pts(r, cx=0.0, cz=0.0, n=24):
    return [(cx + math.cos(TAU * k / n) * r, cz + math.sin(TAU * k / n) * r) for k in range(n)]


def jag_circle(r, cx=0.0, cy=0.0, n=14, amt=0.3, seed=0):
    rnd = random.Random(seed)
    return [(cx + math.cos(TAU * k / n) * r * rnd.uniform(1 - amt, 1 + amt), cy + math.sin(TAU * k / n) * r * rnd.uniform(1 - amt, 1 + amt))
            for k in range(n)]


def spiral_stair(r0, r1, z0, z1, rise, color, start=0.0, step_deg=20.0, newel=True, thick=0.4, center=(0, 0)):
    """Newel (spiral) stair winding counter-clockwise from azimuth `start` at z0 up to z1."""
    n = int((z1 - z0) / rise)
    rm = (r0 + r1) / 2
    tw = 2 * r1 * math.tan(math.radians(step_deg) / 2) * 1.25
    steps = []
    for i in range(n):
        z = z0 + (i + 1) * rise
        s = box((r1 - r0 + 0.2, tw, thick), loc=(rm, 0, z - thick / 2), color=color)
        move(s, rot=(0, 0, start + i * step_deg), loc=(center[0], center[1], 0))
        steps.append(nob(s))
    out = [merge(steps, "spiral_steps")]
    if newel:
        out.append(cyl(r0 + 0.05, z1 - z0, loc=(center[0], center[1], (z0 + z1) / 2), color=color, segs=10))
    return out


def louvres(x, z0, w, h, y, color="lmk_wood_grey", n=7, missing=0.25, seed=0, tilt=35):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        if rnd.random() < missing:
            continue
        z = z0 + h * (i + 0.5) / n
        out.append(box((w, 0.12, h / n * 1.3), loc=(x, y, z), rot=(tilt + rnd.uniform(-8, 8), rnd.uniform(-3, 3), 0), color=color))
    return [merge(out, "louvres")] if out else []


def pew(x, y, z, L=7.0, color="lmk_wood_dk", rot=0.0, tilt=0.0):
    out = [box((L, 1.1, 0.18), loc=(0, 0, 1.5), color=color), box((L, 0.16, 1.5), loc=(0, 0.55, 2.3), rot=(-8, 0, 0), color=color)]
    for sx in (-L / 2 + 0.1, L / 2 - 0.1):
        out.append(box((0.2, 1.5, 3.0), loc=(sx, 0.1, 1.5), color=color))
    for o in out:
        nob(o)
    o = merge(out, "pew")
    move(o, rot=(tilt, 0, rot), loc=(x, y, z))
    return o
