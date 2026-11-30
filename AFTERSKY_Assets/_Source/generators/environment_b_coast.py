"""AFTERSKY - Environment/Drowned_Coast kit (flooded suburbs, the dark lighthouse, the broadcast tower, piers).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_b_coast.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_b_lib import *

CAT = "Environment/Drowned_Coast"
K.define_material("dc_siding_a", "painted_lowao", "8a9599", rust=0.12)
K.define_material("dc_siding_b", "painted_lowao", "a49c7c", rust=0.12)
K.define_material("dc_siding_stain", "painted_lowao", "4b524c", rust=0.3)
K.define_material("dc_trim", "painted", "aaa69a", rust=0.15)
K.define_material("dc_shingle", "asphalt_lowao", "45423f")
K.define_material("dc_driftwood", "wood_lowao", "5c574e", weathered=0.6)
K.define_material("dc_brick", "stone", "6e4a3c")
K.define_material("dc_algae", "plant", "3a4a3a")
K.define_material("dc_barnacle", "bone", "a29c8a")
K.define_material("dc_lh_white", "concrete", "8e8a80")
K.define_material("dc_lh_band", "concrete", "5a342d")
K.define_material("dc_tower_red", "painted", "8e4a36", rust=0.55)
K.define_material("dc_tower_white", "painted", "b9b5aa", rust=0.5)
K.define_material("dc_buoy_red", "painted", "8a3a30", rust=0.6)
K.define_material("dc_car_paint", "painted", "5d6a70", rust=0.55)
K.define_material("dc_boat_paint", "painted", "6f7f84", rust=0.15)
K.define_material("dc_lens_glass", "glass", "a9c4c4", rough=0.04)
K.define_material("dc_silt", "soil", "4d473c")


# ------------------------------------------------------------------------------------------------
# helpers
# ------------------------------------------------------------------------------------------------
def _wall_xf(ob, rotz, off, x_center=0.0):
    """Clapboard panels are built in profile space; map them onto a wall facing -Y at y=-off."""
    return ob


def clap_panel(x0, x1, z0, z1, color, board=0.85, lip=0.2, back=0.6):
    """Clapboard siding piece spanning x0..x1, z0..z1, outer face toward -Y at y in [-lip, 0], with a solid
    wall core `back` studs deep behind it (y in [0, back])."""
    prof = [(-back, z0), (0.0, z0)]
    z = z0
    while z < z1 - 1e-3:
        zt = min(z + board, z1)
        prof += [(lip, z), (0.04, zt)]
        z = zt
    prof += [(0.0, z1), (-back, z1)]
    ob = slab(prof, x1 - x0, color=color, name="clap")
    # profile x -> -Y (outward), profile y -> Z, extrusion -> X
    M = Matrix(((0, 0, -1, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # det +1 (no normal flip)
    ob.data.transform(M)
    ob.data.transform(Matrix.Translation(((x0 + x1) / 2, 0, 0)))
    ob.data.update()
    ob["ak_nobevel"] = True
    return ob


def shingle_plane(length, run, pitch_deg, color="dc_shingle", course=0.75, lip=0.12, thick=0.7):
    """Roof plane: stepped shingle courses. Built along X (length), rising over `run` toward +Y at pitch.
    Returns object whose eave edge is at y=0, z=0."""
    L = run / math.cos(math.radians(pitch_deg))
    prof = [(0.0, -thick)]
    s = 0.0
    while s < L - 1e-3:
        st = min(s + course, L)
        prof += [(s, lip), (st, 0.0)]
        s = st
    prof += [(L, -thick)]
    # profile: (u along slope, n normal) -> slab extruded along X
    ob = slab([(u, n) for (u, n) in prof], length, color=color, name="roof")
    M = Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    ob.data.transform(M)    # u -> Y, n -> Z, extrusion -> X
    move(ob, rot=(pitch_deg, 0, 0))
    ob["ak_nobevel"] = True
    return ob


def barnacles(center, spread, n, seed=0, size=0.12, normal=(0, -1, 0)):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        p = Vector(center) + Vector((rnd.uniform(-spread[0], spread[0]), rnd.uniform(-spread[1], spread[1]),
                                     rnd.uniform(-spread[2], spread[2])))
        b = cone(size * rnd.uniform(0.6, 1.4), size * rnd.uniform(0.8, 1.5), color="dc_barnacle", segs=6)
        orient(b, normal, loc=tuple(p))
        out.append(b)
    return out


def boarded(cx, z0, w, h, seed=0, color="dc_driftwood"):
    rnd = random.Random(seed)
    out = []
    for i in range(3):
        z = z0 + h * (0.2 + 0.3 * i) + rnd.uniform(-0.2, 0.2)
        out.append(box((w + 0.8, 0.15, 0.7), loc=(cx, -0.35, z), rot=(0, rnd.uniform(-12, 12), 0), color=color, bevel=0.04,
                       segments=1))
    return out


# ------------------------------------------------------------------------------------------------
# houses
# ------------------------------------------------------------------------------------------------
def build_house(W=20.0, D=15.0, storeys=2, siding="dc_siding_a", waterline=6.5, seed=0, roof_only=False):
    rnd = random.Random(seed)
    parts = []
    SH = 9.5
    base = 1.2
    Hw = base + SH * storeys
    pitch = 38.0
    if not roof_only:
        parts.append(box((W + 0.6, D + 0.6, base), loc=(0, 0, base / 2), color="concrete_dark", bevel=0.06))
        for st in range(storeys):   # dark interior floor plates (read through the windows)
            parts.append(box((W - 0.8, D - 0.8, 0.3), loc=(0, 0, base + st * SH + 0.15), color="soot"))
        for side in range(4):
            L = W if side % 2 == 0 else D
            off = (D if side % 2 == 0 else W) / 2
            ops = []
            nwin = 3 if L > 16 else 2
            for st in range(storeys):
                for k in range(nwin):
                    cx = (k + 0.5) * L / nwin
                    if side == 0 and st == 0 and k == nwin // 2 and nwin == 3:
                        ops.append((cx - 1.5, cx + 1.5, base, base + 7.2, "door"))
                    else:
                        ops.append((cx - 1.5, cx + 1.5, base + st * SH + 3.0, base + st * SH + 7.4, "win"))
            # split openings into columns: windows stacked in the same X range
            cols = {}
            for o in ops:
                cols.setdefault((round(o[0], 2), round(o[1], 2)), []).append(o)
            xs = sorted(cols.keys())
            # build wall strips
            pieces = []
            edges = [0.0]
            for (a, b) in xs:
                edges += [a, b]
            edges.append(L)
            for i in range(len(edges) - 1):
                x0, x1 = edges[i], edges[i + 1]
                if x1 - x0 < 1e-3:
                    continue
                if i % 2 == 0:
                    spans = [(base, Hw)]
                else:
                    holes = sorted(cols[xs[i // 2]], key=lambda o: o[2])
                    spans, zc = [], base
                    for o in holes:
                        if o[2] > zc + 1e-3:
                            spans.append((zc, o[2]))
                        zc = o[3]
                    if zc < Hw - 1e-3:
                        spans.append((zc, Hw))
                for (za, zb) in spans:
                    if za < waterline < zb:
                        pieces.append(clap_panel(x0 - L / 2, x1 - L / 2, za, waterline, "dc_siding_stain"))
                        pieces.append(clap_panel(x0 - L / 2, x1 - L / 2, waterline, zb, siding))
                    else:
                        pieces.append(clap_panel(x0 - L / 2, x1 - L / 2, za, zb, "dc_siding_stain" if zb <= waterline else siding))
            # trims, frames, boards, glass
            for o in ops:
                x0, x1, z0, z1, kind = o
                cx = (x0 + x1) / 2 - L / 2
                w = x1 - x0
                for (dx, dz, sx, sz) in ((0, z1 + 0.15, w + 0.9, 0.35), (-w / 2 - 0.2, (z0 + z1) / 2, 0.35, z1 - z0),
                                         (w / 2 + 0.2, (z0 + z1) / 2, 0.35, z1 - z0)):
                    pieces.append(box((sx, 0.35, sz), loc=(cx + dx, -0.2, dz), color="dc_trim", bevel=0.04, segments=1))
                pieces.append(box((w, 0.1, z1 - z0), loc=(cx, 0.6, (z0 + z1) / 2), color="soot"))   # dark room behind
                if kind == "win":
                    pieces.append(box((w + 0.8, 0.6, 0.25), loc=(cx, -0.3, z0 - 0.1), color="dc_trim", bevel=0.04, segments=1))
                    pieces.append(box((w, 0.12, 0.15), loc=(cx, 0.05, (z0 + z1) / 2), color="dc_trim", bevel=0.03, segments=1))
                    r = rnd.random()
                    if r < 0.35:
                        pieces += boarded(cx, z0, w, z1 - z0, seed=seed + int(cx * 10) + side)
                    elif r < 0.7:
                        sh = slab(jag([(0, 0), (w * 0.5, 0), (w * 0.35, (z1 - z0) * 0.5), (0, (z1 - z0) * 0.7)], 0.15,
                                      seed + side), 0.05, rot=(90, 0, 0), loc=(cx - w / 2, 0.1, z0), color="glass_dark")
                        pieces.append(sh)
                    if z0 < waterline:
                        pieces += hanging_strands([(cx + rnd.uniform(-w / 2, w / 2), -0.5, z0 - 0.15) for _ in range(3)],
                                                  lambda r: r.uniform(0.8, 2.2), r=0.06, color="dc_algae", seed=side + int(z0))
                else:
                    pieces.append(box((w - 0.2, 0.25, z1 - z0 - 0.1), loc=(cx + 0.3, -1.2, (z0 + z1) / 2), rot=(0, 0, -50),
                                      color="dc_siding_stain"))   # door hanging open
            pieces += barnacles((0, -0.3, base + 1.2), (L / 2 - 0.5, 0.05, 1.0), 14, seed=side + seed)
            for pc in pieces:
                move(pc, loc=(0, -off, 0))
                move(pc, rot=(0, 0, (0, 90, 180, 270)[side]))
            parts += pieces
        for (x, y) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            parts.append(box((0.5, 0.5, Hw - base), loc=(x * (W / 2 + 0.05), y * (D / 2 + 0.05), (Hw + base) / 2), color="dc_trim",
                             bevel=0.05, segments=1))
        for st in range(1, storeys):
            for side in range(4):
                b = box(((W if side % 2 == 0 else D) + 0.4, 0.4, 0.35), loc=(0, -(D if side % 2 == 0 else W) / 2 - 0.15,
                                                                         base + st * SH), color="dc_trim")
                move(b, rot=(0, 0, side * 90))
                parts.append(b)
    else:
        Hw = 2.5
        parts.append(box((W - 0.6, D - 0.6, Hw), loc=(0, 0, Hw / 2), color="soot"))
        for side in (0, 2):
            p = clap_panel(-W / 2, W / 2, 0, Hw, siding)
            move(p, loc=(0, -D / 2, 0))
            move(p, rot=(0, 0, side * 90))
            parts.append(p)
        for side in (1, 3):
            p = clap_panel(-D / 2, D / 2, 0, Hw, siding)
            move(p, loc=(0, -W / 2, 0))
            move(p, rot=(0, 0, side * 90))
            parts.append(p)
        parts += barnacles((0, -D / 2 - 0.2, 0.6), (W / 2 - 0.5, 0.05, 0.5), 18, seed=seed)
    # ---- roof (gable along X) ----
    ov = 1.0
    run = D / 2 + ov
    rise = run * math.tan(math.radians(pitch))
    eave_z = Hw - ov * math.tan(math.radians(pitch))
    for side in (1, -1):
        rp = shingle_plane(W + 2 * ov, run + 0.05, pitch)
        if side == 1:
            move(rp, loc=(0, -D / 2 - ov, eave_z))
        else:
            move(rp, rot=(0, 0, 180), loc=(0, D / 2 + ov, eave_z))
        parts.append(rp)
        parts.append(box((W + 2 * ov, 0.3, 0.6), loc=(0, side * (D / 2 + ov - 0.1), eave_z - 0.25), color="dc_trim"))  # fascia
    ridge_z = eave_z + rise
    parts.append(box((W + 2 * ov + 0.2, 0.7, 0.4), loc=(0, 0, ridge_z + 0.1), rot=(0, 0, 0), color="dc_shingle", bevel=0.1))
    for xs in (-1, 1):   # gable ends
        tri = slab([(-D / 2, 0), (D / 2, 0), (0, (D / 2) * math.tan(math.radians(pitch)) - 0.3)],
                   0.3, rot=(90, 0, 90), loc=(xs * (W / 2 - 0.1), 0, Hw), color=siding)
        parts.append(tri)
        parts.append(box((0.4, 1.6, 1.6), loc=(xs * (W / 2 + 0.1), 0, Hw + rise * 0.45), rot=(45, 0, 0), color="dc_trim"))  # gable vent
    # chimney
    cx = W * 0.28
    ch_h = ridge_z + 3.0
    parts.append(box((2.2, 2.2, ch_h - (Hw - 2)), loc=(cx, D * 0.18, (ch_h + Hw - 2) / 2), color="dc_brick", bevel=0.05))
    parts.append(box((2.6, 2.6, 0.4), loc=(cx, D * 0.18, ch_h), color="concrete_dark", bevel=0.05))
    # sagging gutter + tv antenna
    parts.append(tube([(-W / 2 - 0.8, -D / 2 - ov - 0.2, eave_z - 0.4), (0, -D / 2 - ov - 0.25, eave_z - 0.5),
                       (W / 2 - 2, -D / 2 - ov - 0.3, eave_z - 0.9), (W / 2 + 0.5, -D / 2 - ov - 0.9, eave_z - 3.5)],
                      0.18, color="rust", segs=8, smooth=2))
    ax = -W * 0.25
    parts.append(cyl(0.08, 5.0, loc=(ax, 0, ridge_z + 2.5), color="steel", segs=6))
    for k in range(4):
        parts.append(cyl(0.05, 2.6 - k * 0.4, loc=(ax, 0, ridge_z + 3.5 + k * 0.4), rot=(0, 90, 20 + rnd.uniform(-15, 15)),
                         color="steel", segs=6))
    # algae drips on the roof edge for houses that were fully under once
    return parts, Hw, ridge_z


def flooded_house_a():
    parts, Hw, rz = build_house(20, 15, 2, "dc_siding_a", waterline=6.5, seed=1)
    export(parts, "Drowned_Coast_Flooded_House_A", CAT,
           notes="Two-storey clapboard house, 20x15 footprint, ~30 tall. Dark waterline stain and barnacles up to "
                 "z=6.5: sink it so the Ash Sea sits around the stain (half-submerged rows). Front door hangs open (-Y).",
           roblox="Anchored. Pivot bottom-centre (foundation).")


def flooded_house_b_tilted():
    parts, Hw, rz = build_house(17, 13, 1, "dc_siding_b", waterline=4.5, seed=2)
    for p in parts:
        move(p, rot=(5, -7, 0))
    export(parts, "Drowned_Coast_Flooded_House_B_Tilted", CAT,
           notes="Single-storey house subsided into the silt and leaning ~8 deg. Sink the low corner under water.",
           roblox="Anchored. Pivot at the lowest point.")


def flooded_house_roof():
    parts, Hw, rz = build_house(18, 14, 1, "dc_siding_a", waterline=99, seed=3, roof_only=True)
    rnd = random.Random(4)
    parts += hanging_strands([(rnd.uniform(-9, 9), -8.3, 1.5) for _ in range(8)], lambda r: r.uniform(0.8, 2.0), r=0.07,
                             color="dc_algae", seed=4)
    export(parts, "Drowned_Coast_Flooded_House_Roof", CAT,
           notes="Just the roof and the top of the walls of a drowned house (18x14). Place with the bottom ~0.5 under the "
                 "water line for rows of fully flooded houses. Walkable roof planes.",
           roblox="Anchored. Pivot bottom-centre.")


def flooded_porch():
    parts = []
    W, D, deck_z = 16.0, 7.0, 2.4
    for i in range(int(W / 0.9)):   # floor planks along Y
        x = -W / 2 + 0.45 + i * 0.9
        if i in (5, 12):
            continue
        L = D if i != 9 else D * 0.6
        parts.append(box((0.82, L, 0.22), loc=(x, -D / 2 + L / 2, deck_z), color="dc_driftwood", bevel=0.03, segments=1))
    for x in (-W / 2 + 0.5, 0, W / 2 - 0.5):
        parts.append(box((0.5, D, 0.7), loc=(x, 0, deck_z - 0.45), color="wood_dark"))
    parts.append(box((W, 0.5, 0.7), loc=(0, -D / 2 + 0.25, deck_z - 0.45), color="wood_dark"))
    for x in (-W / 2 + 0.5, -W / 6, W / 6, W / 2 - 0.5):
        parts.append(box((0.6, 0.6, deck_z - 0.1), loc=(x, -D / 2 + 0.4, (deck_z - 0.1) / 2), color="dc_siding_stain"))
        parts.append(lathe([(0.32, 0), (0.32, 0.4), (0.22, 0.6), (0.2, 3.5), (0.26, 3.9), (0.2, 6.6), (0.3, 6.9), (0.3, 7.2)],
                           loc=(x, -D / 2 + 0.4, deck_z + 0.1), color="dc_trim", segs=12))
        parts += barnacles((x, -D / 2 + 0.05, 1.0), (0.25, 0.02, 0.8), 6, seed=int(x * 3))
    steps_x = 0
    for k in range(3):   # steps down to the yard (now the sea)
        parts.append(box((3.6, 0.9, 0.2), loc=(steps_x, -D / 2 - 0.45 - k * 0.9, deck_z - 0.6 - k * 0.6), color="dc_driftwood"))
    for sx in (-1, 1):
        parts.append(beam((steps_x + sx * 1.8, -D / 2, deck_z - 0.2), (steps_x + sx * 1.8, -D / 2 - 2.9, 0.1), 0.25, 0.6, color="wood_dark"))
    # railings with balusters between columns (gap at the steps)
    rail_z = deck_z + 3.0
    for (xa, xb) in ((-W / 2 + 0.5, -W / 6), (W / 6, W / 2 - 0.5)):
        parts.append(box((xb - xa, 0.3, 0.2), loc=((xa + xb) / 2, -D / 2 + 0.4, rail_z), color="dc_trim"))
        parts.append(box((xb - xa, 0.25, 0.15), loc=((xa + xb) / 2, -D / 2 + 0.4, deck_z + 0.45), color="dc_trim"))
        n = int((xb - xa) / 0.55)
        for k in range(1, n):
            if (k * 7) % 11 == 3:
                continue
            x = xa + k * (xb - xa) / n
            parts.append(box((0.16, 0.16, rail_z - deck_z - 0.5), loc=(x, -D / 2 + 0.4, (rail_z + deck_z + 0.5) / 2), color="dc_trim"))
    for side_x in (-W / 2 + 0.5, W / 2 - 0.5):   # side rails
        parts.append(box((0.3, D - 0.8, 0.2), loc=(side_x, 0, rail_z), color="dc_trim"))
    # shed roof attached to the house wall at y=+D/2
    roof_low = deck_z + 7.4
    pitch = 16
    rp = shingle_plane(W + 1.0, D + 0.8, pitch)
    move(rp, loc=(0, -D / 2 - 0.8, roof_low))
    parts.append(rp)
    parts.append(box((W + 1.0, 0.4, 0.7), loc=(0, -D / 2 + 0.4, roof_low - 0.2), color="dc_trim"))
    # porch swing on chains
    sw_y = D / 2 - 2.2
    parts.append(box((4.2, 1.2, 0.2), loc=(-4.5, sw_y, deck_z + 1.9), color="dc_driftwood", bevel=0.04))
    parts.append(box((4.2, 0.15, 1.3), loc=(-4.5, sw_y + 0.6, deck_z + 2.6), rot=(-12, 0, 0), color="dc_driftwood", bevel=0.04))
    for x in (-6.4, -2.6):
        parts.append(tube([(x, sw_y, deck_z + 2.0), (x, sw_y, roof_low + 1.6)], 0.04, color="rust", segs=5))
    # kelp hanging from the deck edge
    rnd = random.Random(3)
    parts += hanging_strands([(rnd.uniform(-W / 2, W / 2), -D / 2 + 0.1, deck_z - 0.6) for _ in range(9)],
                             lambda r: r.uniform(0.5, 1.6), r=0.07, color="dc_algae", seed=3)
    export(parts, "Drowned_Coast_Flooded_Porch", CAT,
           notes=f"Front porch {W} wide x {D} deep, deck at z={deck_z}. Back edge (y=+{D / 2}) and the shed roof top "
                 f"(~z={roof_low + (D + 0.8) * math.tan(math.radians(pitch)):.1f}) butt against a house wall.",
           roblox="Anchored. Pivot bottom-centre. Pair with Drowned_Coast_Flooded_House_A/B.")


def _picket(x, h, lean=0.0, color="dc_trim", z=0.4):
    o = [(-0.18, 0), (0.18, 0), (0.18, h - 0.3), (0.0, h), (-0.18, h - 0.3)]
    p = slab(o, 0.12, rot=(90, 0, 0), color=color)
    move(p, rot=(lean, 0, 0), loc=(x, 0, z))
    return p


def picket_fence_section():
    L = 12.0
    parts = []
    for x in (-L / 2 + 0.25, L / 2 - 0.25):
        parts.append(box((0.5, 0.5, 4.6), loc=(x, 0.15, 2.3), color="dc_trim", bevel=0.05))
        parts.append(cone(0.36, 0.4, loc=(x, 0.15, 4.8), color="dc_trim", segs=4, rot=(0, 0, 45)))
    for z in (1.2, 3.2):
        parts.append(box((L - 0.5, 0.18, 0.35), loc=(0, 0.2, z), color="dc_trim"))
    rnd = random.Random(2)
    n = 16
    for i in range(n):
        x = -L / 2 + 0.75 + i * (L - 1.5) / (n - 1)
        if i in (4, 11):
            continue
        h = 4.0 if i != 8 else 2.6
        parts.append(_picket(x, h, lean=rnd.uniform(-4, 4) if i != 7 else 18))
    parts += barnacles((0, 0, 0.7), (L / 2 - 0.5, 0.05, 0.4), 12, seed=1)
    parts += hanging_strands([(rnd.uniform(-L / 2, L / 2), 0, 1.4) for _ in range(5)], lambda r: r.uniform(0.6, 1.4),
                             r=0.05, color="dc_algae", seed=2)
    export(parts, "Drowned_Coast_Picket_Fence_Section", CAT,
           notes=f"Picket fence section {L} long (along X), 4.8 tall. Posts at both ends: tile every {L} studs.",
           roblox="Anchored. Pivot bottom-centre.")


def picket_fence_broken():
    L = 12.0
    parts = [box((0.5, 0.5, 4.6), loc=(-L / 2 + 0.25, 0.15, 2.3), color="dc_trim", bevel=0.05),
             cone(0.36, 0.4, loc=(-L / 2 + 0.25, 0.15, 4.8), color="dc_trim", segs=4, rot=(0, 0, 45))]
    post = box((0.5, 0.5, 4.6), color="dc_trim", bevel=0.05)   # second post snapped and leaning
    move(post, rot=(0, -28, 0), loc=(L / 2 - 1.2, 0.15, 2.0))
    parts.append(post)
    rnd = random.Random(5)
    # a panel of pickets fallen flat, the rest leaning
    for i in range(7):
        x = -L / 2 + 0.75 + i * 0.68
        parts.append(_picket(x, 4.0, lean=rnd.uniform(-6, 6) - i * 3))
    parts.append(box((5.0, 0.18, 0.35), loc=(-L / 2 + 2.9, 0.2, 1.2), color="dc_trim"))
    parts.append(box((5.0, 0.18, 0.35), loc=(-L / 2 + 2.9, 0.2, 3.1), rot=(0, 4, 0), color="dc_trim"))
    for i in range(6):
        x = 0.2 + i * 0.68
        p = _picket(0, 4.0, z=0)
        move(p, rot=(-86, 0, rnd.uniform(-8, 8)), loc=(x, -0.3, 0.12))
        parts.append(p)
    rail = box((5.0, 0.18, 0.35), color="dc_trim")
    move(rail, rot=(90, 0, 0), loc=(2.0, -1.2, 0.2))
    parts.append(rail)
    parts += barnacles((-3, 0, 0.7), (3, 0.05, 0.4), 8, seed=6)
    parts.append(mound(lambda x, y, u: 0.35 * (1 - u * u), lambda t: 3.0 + 0.6 * math.sin(3 * t), nr=4, nt=18,
                       color="dc_silt"))
    move(parts[-1], loc=(3.5, 0, 0))
    export(parts, "Drowned_Coast_Picket_Fence_Broken", CAT,
           notes=f"Collapsed picket fence section, {L} long; one good post at x=-{L / 2 - 0.25} continues a run of "
                 "Drowned_Coast_Picket_Fence_Section.", roblox="Anchored. Pivot bottom-centre.")


# ------------------------------------------------------------------------------------------------
# lighthouse
# ------------------------------------------------------------------------------------------------
def _tower_lathe(r0, r1, z0, z1, color, segs=40, n=6):
    prof = [(r0 + (r1 - r0) * i / n, z0 + (z1 - z0) * i / n) for i in range(n + 1)]
    return lathe(prof, color=color, segs=segs)


def lighthouse_tower_base():
    parts = []
    H = 32.0
    # stone plinth
    parts.append(lathe([(10.5, 0), (10.5, 2.2), (10.0, 2.6), (9.6, 2.6)], color="stone_dark", segs=8))
    parts.append(_tower_lathe(9.4, 8.0, 2.5, H, "dc_lh_white", segs=48))
    rnd = random.Random(2)
    # door with stone surround + steps
    parts.append(box((3.6, 1.4, 6.6), loc=(0, -9.15, 5.6), rot=(4.5, 0, 0), color="stone"))
    parts.append(box((2.6, 1.0, 5.6), loc=(0, -9.55, 5.3), rot=(4.5, 0, 0), color="soot"))
    parts.append(box((2.4, 0.2, 5.2), loc=(0.9, -10.4, 5.0), rot=(4.5, 0, -40), color="wood_dark", bevel=0.04))
    for k in range(3):
        parts.append(box((4.6 - k * 0.4, 1.0, 0.5), loc=(0, -10.8 + k * 0.5, 2.1 + k * 0.5), color="stone"))
    # small windows spiralling up with the stairs
    for i, (a, z) in enumerate(((60, 11), (180, 17.5), (300, 24), (60, 30))):
        r = 9.4 - (9.4 - 8.0) * (z - 2.5) / (H - 2.5)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        w = box((1.3, 1.2, 2.2), loc=(ca * r, sa * r, z), rot=(0, 0, a + 90), color="glass_dark")
        sill = box((1.8, 1.0, 0.25), loc=(ca * (r + 0.15), sa * (r + 0.15), z - 1.2), rot=(0, 0, a + 90), color="stone")
        parts += [w, sill]
    # rust streaks run down from the windows; barnacles and weed at the foot
    parts += barnacles((0, -10.4, 1.4), (6, 0.1, 0.8), 18, seed=3)
    for a in range(0, 360, 40):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        parts += hanging_strands([(ca * 10.5, sa * 10.5, 2.0)], lambda r: r.uniform(0.6, 1.5), r=0.06, color="dc_algae", seed=a)
    export(parts, "Drowned_Coast_Lighthouse_Tower_Base", CAT,
           notes=f"Lighthouse lower tower: stone plinth (r 10.5) and tapering white tower r 9.4 -> 8.0, {H} tall, door at -Y. "
                 "Stack Drowned_Coast_Lighthouse_Tower_Upper at z=32.",
           roblox="Anchored. Pivot bottom-centre.")


def lighthouse_tower_upper():
    parts = []
    H = 28.0
    parts.append(_tower_lathe(8.0, 7.2, 0, 9, "dc_lh_white", segs=48, n=3))
    parts.append(_tower_lathe(7.2, 6.65, 9, 18, "dc_lh_band", segs=48, n=3))
    parts.append(_tower_lathe(6.65, 6.1, 18, H - 2, "dc_lh_white", segs=48, n=3))
    parts.append(lathe([(6.1, H - 2.05), (6.4, H - 1.6), (7.4, H - 0.6), (8.4, H - 0.2), (8.4, H)], color="dc_lh_white", segs=48))  # corbel
    for i in range(16):   # corbel brackets under the gallery
        a = 360 * i / 16
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        b = wedge((0.4, 1.8, 1.8), loc=(ca * 7.0, sa * 7.0, H - 1.2), rot=(180, 0, a - 90), color="dc_lh_white")
        parts.append(b)
    for i, (a, z) in enumerate(((180, 6), (300, 13), (60, 21))):
        r = 8.0 - (8.0 - 6.1) * z / (H - 2)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        parts.append(box((1.2, 1.2, 2.0), loc=(ca * r, sa * r, z), rot=(0, 0, a + 90), color="glass_dark"))
        parts.append(box((1.7, 1.0, 0.25), loc=(ca * (r + 0.15), sa * (r + 0.15), z - 1.1), rot=(0, 0, a + 90), color="stone"))
    # lightning-scorched streak (Wardenclyffe): a dark burn down one side
    burn = box((1.4, 0.3, 10), loc=(0, -6.95, 18.5), rot=(4, 0, 0), color="soot")
    subdivide(burn, 4)
    add_noise(burn, 0.15, 1.0)
    parts.append(burn)
    export(parts, "Drowned_Coast_Lighthouse_Tower_Upper", CAT,
           notes=f"Lighthouse upper tower r 8.0 -> 6.1 with a faded red band and a corbelled flange (r 8.4) at the top "
                 f"(z={H}). Stack on the base at z=32; Lantern Room goes on top.",
           roblox="Anchored. Pivot bottom-centre.")


def lighthouse_lantern_room():
    parts = []
    parts.append(cyl(9.0, 0.6, loc=(0, 0, 0.3), color="steel_dark", segs=48))                 # gallery deck
    for i in range(24):   # railing
        a = TAU * i / 24
        parts.append(cyl(0.07, 3.4, loc=(math.cos(a) * 8.7, math.sin(a) * 8.7, 2.3), color="steel_dark", segs=6))
    for z in (2.0, 3.9):
        parts.append(torus(8.7, 0.09 if z < 3 else 0.12, loc=(0, 0, z), color="steel_dark", seg=64, seg2=6))
    # lantern room parapet + glazing
    parts.append(lathe([(5.4, 0.6), (5.4, 3.4), (5.6, 3.6), (5.6, 3.9)], color="dc_lh_white", segs=12))
    parts.append(cyl(5.3, 3.3, loc=(0, 0, 2.25), color="soot", segs=12))
    gl = cyl(5.0, 6.0, loc=(0, 0, 6.9), color="glass_dark", segs=12)
    parts.append(gl)
    for i in range(12):   # astragals at the facet corners
        a = TAU * (i + 0.5) / 12
        parts.append(box((0.22, 0.22, 6.2), loc=(math.cos(a) * 5.06, math.sin(a) * 5.06, 6.9), rot=(0, 0, math.degrees(a)),
                         color="steel_dark"))
    parts.append(torus(5.12, 0.1, loc=(0, 0, 6.9), color="steel_dark", seg=12, seg2=4))
    parts.append(lathe([(5.6, 9.9), (6.0, 10.1), (5.2, 11.0), (3.0, 12.6), (0.9, 13.6), (0.0, 13.8)], color="verdigris", segs=24))
    parts.append(sphere(0.75, loc=(0, 0, 14.3), color="verdigris", segs=16, rings=10))      # ventilator ball
    parts.append(cyl(0.08, 3.0, loc=(0, 0, 16.3), color="copper", segs=6))                 # lightning rod
    for i in range(12):   # roof ribs
        a = TAU * i / 12
        parts.append(tube([(math.cos(a) * 5.9, math.sin(a) * 5.9, 10.1), (math.cos(a) * 3.0, math.sin(a) * 3.0, 12.7),
                           (math.cos(a) * 0.9, math.sin(a) * 0.9, 13.7)], 0.09, color="verdigris", segs=5, smooth=2))
    # gallery door
    parts.append(box((1.8, 0.4, 2.8), loc=(0, -5.45, 2.0), color="steel_dark"))
    # torn machinery inside: lens pedestal plinth + clockwork box + loose cables hanging from the ceiling
    parts.append(cyl(1.4, 1.8, loc=(0, 0, 4.5), color="iron", segs=16))
    parts.append(box((1.6, 1.2, 1.2), loc=(2.6, 1.6, 4.2), rot=(0, 0, 20), color="iron"))
    rnd = random.Random(4)
    for i in range(6):
        a = rnd.uniform(0, TAU)
        r = rnd.uniform(1.8, 3.8)
        top = (math.cos(a) * r, math.sin(a) * r, 10.2)
        parts.append(tube([top, (top[0] * 0.9, top[1] * 0.9, 8), (top[0] * 0.8 + rnd.uniform(-0.6, 0.6), top[1] * 0.8, rnd.uniform(4.5, 6.5))],
                          0.07, color="rubber", segs=5, smooth=2))
    export(parts, "Drowned_Coast_Lighthouse_Lantern_Room", CAT,
           notes="Gallery deck (r 9) with railing and the glazed lantern room (r 5) under a verdigris dome; torn "
                 "machinery and loose cables inside (Wardenclyffe mission). Lens is a separate asset that sits on the "
                 "pedestal at z=5.4. Sits on the upper tower's corbel at z=60.",
           roblox="Anchored. Pivot bottom-centre. No light: the lamp is dead.")


def lighthouse_lens():
    parts = []
    parts.append(lathe([(1.5, 0), (1.5, 0.4), (1.1, 0.6), (0.7, 1.2), (0.7, 1.5), (1.6, 1.6), (1.6, 1.9)], color="iron", segs=24))
    for i in range(6):   # six bullseye panels, each concentric prism rings in a brass frame
        a = 360 * i / 6
        objs = [box((1.95, 0.12, 0.2), loc=(0, -1.85, 2.2), color="brass"), box((1.95, 0.12, 0.2), loc=(0, -1.85, 6.0), color="brass"),
                box((1.6, 0.08, 3.6), loc=(0, -1.78, 4.1), color="dc_lens_glass")]
        objs.append(lathe([(0.0, 0.0), (0.7, 0.0), (0.62, 0.12), (0.3, 0.3), (0.0, 0.34)], loc=(0, -1.8, 4.1), rot=(90, 0, 0),
                          color="dc_lens_glass", segs=20))
        for k, R in enumerate((0.82, 0.98, 1.14, 1.3)):
            objs.append(torus(R, 0.075, loc=(0, -1.84, 4.1), rot=(90, 0, 0), color="dc_lens_glass", seg=24, seg2=6))
        for o in objs:
            move(o, rot=(0, 0, a))
            parts.append(o)
    for i in range(6):   # brass mullions at the hexagon corners
        a = TAU * (i + 0.5) / 6
        parts.append(box((0.15, 0.15, 7.4), loc=(math.cos(a) * 2.13, math.sin(a) * 2.13, 4.9), color="brass"))
    for k in range(5):   # catadioptric prism rings above the panels
        parts.append(torus(1.95 - k * 0.32, 0.13, loc=(0, 0, 6.35 + k * 0.33), color="dc_lens_glass", seg=24, seg2=6))
    for k in range(2):
        parts.append(torus(1.95 - k * 0.3, 0.13, loc=(0, 0, 1.95 - k * 0.0 + k * -0.0 + 0.0 - k * 0.0), color="dc_lens_glass", seg=24, seg2=6))
    parts.append(lathe([(2.2, 1.8), (2.2, 2.0), (0.4, 2.1)], color="brass", segs=24))
    parts.append(lathe([(0.3, 8.0), (1.0, 8.1), (0.4, 8.6), (0.0, 8.7)], color="brass", segs=16))
    export(parts, "Drowned_Coast_Lighthouse_Lens", CAT,
           notes="Rotating Fresnel lens assembly (~4.5 across, 8.7 tall): six bullseye panels in a brass cage on a cast-iron "
                 "clockwork base. Spin it about Z; it casts no light.",
           roblox="Anchored, rotated by script (e.g. TweenService on the PivotTo CFrame). No Light object on purpose.")


# ------------------------------------------------------------------------------------------------
# broadcast tower (lattice)
# ------------------------------------------------------------------------------------------------
def lattice(h0, h1, z0, z1, panels, leg_r=0.22, mem_r=0.1, colors=("dc_tower_red", "dc_tower_white"), ladder=True):
    parts = []
    corners = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    def P(c, z):
        t = (z - z0) / (z1 - z0)
        h = h0 + (h1 - h0) * t
        return (c[0] * h, c[1] * h, z)
    dz = (z1 - z0) / panels
    for c in corners:
        for k in range(panels):
            col = colors[(k * 2 // panels) % 2]
            parts.append(strut(P(c, z0 + k * dz), P(c, z0 + (k + 1) * dz + (0.05 if k < panels - 1 else 0)), leg_r, color=col, segs=8))
    for k in range(panels + 1):
        z = z0 + k * dz
        col = colors[(min(k, panels - 1) * 2 // panels) % 2]
        for i in range(4):
            parts.append(strut(P(corners[i], z), P(corners[(i + 1) % 4], z), mem_r * 1.2, color=col))
            if k < panels:
                a, b = P(corners[i], z), P(corners[(i + 1) % 4], z + dz)
                c_, d = P(corners[(i + 1) % 4], z), P(corners[i], z + dz)
                parts.append(strut(a, b, mem_r, color=col))
                parts.append(strut(c_, d, mem_r, color=col))
        for c in corners:   # gusset plates
            parts.append(box((0.5, 0.5, 0.5), loc=P(c, z), rot=(0, 0, 45), color="rust"))
    if ladder:
        for k in range(int((z1 - z0) / 1.0)):
            z = z0 + k * 1.0 + 0.5
            p = P((1, -1), z)
            parts.append(strut((p[0] - 0.9, p[1] - 0.35, z), (p[0] - 0.1, p[1] - 0.35, z), 0.04, color="steel_dark"))
        for dx in (-0.9, -0.1):
            pa, pb = P((1, -1), z0), P((1, -1), z1)
            parts.append(strut((pa[0] + dx, pa[1] - 0.35, z0), (pb[0] + dx, pb[1] - 0.35, z1), 0.05, color="steel_dark"))
    return parts


def broadcast_tower_base():
    parts = lattice(7.0, 4.5, 1.0, 32.0, 6, leg_r=0.3, mem_r=0.12)
    for (x, y) in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        parts.append(box((2.4, 2.4, 1.2), loc=(x * 7.0, y * 7.0, 0.6), color="concrete_dark", bevel=0.08))
        parts += [cyl(0.1, 0.3, loc=(x * 7.0 + dx, y * 7.0 + dy, 1.3), color="rust", segs=6) for dx in (-0.6, 0.6) for dy in (-0.6, 0.6)]
    # equipment cabinet at the foot + cable tray up one leg
    parts.append(box((2.2, 1.4, 3.0), loc=(3.0, -4.0, 1.5), color="dc_tower_white", bevel=0.08))
    parts.append(box((2.3, 0.1, 2.0), loc=(3.0, -4.75, 1.8), rot=(0, 0, -25), color="dc_tower_white"))
    parts.append(tube([(3.0, -3.3, 3.0), (5.5, -5.5, 6), (5.2, -5.2, 31)], 0.15, color="rubber", segs=6, smooth=1))
    export(parts, "Drowned_Coast_Broadcast_Tower_Base", CAT,
           notes="Lattice tower base: square, legs 14 apart at the footings tapering to 9 at z=32. Climbable ladder on "
                 "the (+X,-Y) leg. Stack Drowned_Coast_Broadcast_Tower_Segment on top.",
           roblox="Anchored. Pivot bottom-centre. Stands on the Coast hills.")


def broadcast_tower_segment():
    parts = lattice(4.5, 4.5, 0.0, 36.0, 6, leg_r=0.26, mem_r=0.1, colors=("dc_tower_white", "dc_tower_red"))
    parts.append(tube([(5.2, -5.2, 0), (5.2, -5.2, 36)], 0.15, color="rubber", segs=6))
    # a dish antenna bolted to one face
    d = lathe([(0.0, 0.0), (1.2, 0.15), (2.0, 0.55), (2.1, 0.6)], color="plastic_white", segs=20)
    move(d, rot=(90, 0, 20), loc=(-2.0, -5.5, 20))
    parts.append(d)
    parts.append(strut((-2.0, -4.7, 20), (-1.5, -3.8, 20), 0.12, color="steel"))
    export(parts, "Drowned_Coast_Broadcast_Tower_Segment", CAT,
           notes="Stackable constant-section lattice segment, legs 9 apart, 36 tall. Stack as many as needed.",
           roblox="Anchored. Pivot bottom-centre.")


def broadcast_tower_top():
    parts = lattice(4.5, 1.2, 0.0, 20.0, 4, leg_r=0.24, mem_r=0.09, ladder=True)
    parts.append(box((10.4, 10.4, 0.25), loc=(0, 0, 0.12), color="steel_dark"))    # service platform
    for i in range(4):
        for k in range(9):
            t = k / 8
            a = (1, 1) if i == 0 else (-1, 1) if i == 1 else (-1, -1) if i == 2 else (1, -1)
            b = (-1, 1) if i == 0 else (-1, -1) if i == 1 else (1, -1) if i == 2 else (1, 1)
            x = (a[0] + (b[0] - a[0]) * t) * 5.1
            y = (a[1] + (b[1] - a[1]) * t) * 5.1
            parts.append(cyl(0.06, 2.4, loc=(x, y, 1.3), color="steel_dark", segs=5))
    for i in range(4):
        c = [(5.1, 5.1), (-5.1, 5.1), (-5.1, -5.1), (5.1, -5.1)]
        parts.append(strut((*c[i], 2.5), (*c[(i + 1) % 4], 2.5), 0.07, color="steel_dark"))
    # emergency siren: mechanical rotor siren + a cluster of horn speakers
    parts.append(cyl(1.0, 1.4, loc=(0, 0, 21.0), color="steel", segs=20))
    for i in range(10):
        a = TAU * i / 10
        parts.append(box((0.32, 0.12, 1.0), loc=(math.cos(a) * 1.02, math.sin(a) * 1.02, 21.0), rot=(0, 0, math.degrees(a) + 90),
                         color="soot"))
    parts.append(lathe([(1.05, 21.7), (1.1, 22.0), (0.3, 22.4), (0.0, 22.5)], color="dc_tower_red", segs=20))
    for i in range(4):
        a = 360 * i / 4 + 45
        h = lathe([(0.15, 0), (0.25, 0.5), (0.6, 1.4), (0.75, 1.6)], color="dc_tower_white", segs=4)
        move(h, rot=(90, 0, a), loc=(0, 0, 18.4))
        ca, sa = math.cos(math.radians(a - 90)), math.sin(math.radians(a - 90))
        move(h, loc=(ca * 0.9, sa * 0.9, 0))
        parts.append(h)
    parts.append(cyl(0.18, 4.0, loc=(0, 0, 18.3), color="steel", segs=8))
    parts.append(box((0.5, 0.35, 0.8), loc=(1.45, -1.45, 6.0), color="dc_tower_red"))    # siren pull-switch box
    parts.append(tube([(1.45, -1.45, 6.4), (0.6, -0.6, 12), (0.3, -0.3, 20.3)], 0.05, color="rubber", segs=5, smooth=1))
    # antenna mast + dead beacon
    parts.append(cyl(0.22, 14.0, loc=(0, 0, 29.5), color="dc_tower_white", segs=10))
    for z in (25, 29, 33):
        parts.append(cyl(0.05, 3.0, loc=(0, 0, z), rot=(90, 0, 0), color="steel", segs=5))
    parts.append(cyl(0.35, 0.3, loc=(0, 0, 36.6), color="dc_tower_red", segs=12))
    parts.append(sphere(0.38, loc=(0, 0, 37.0), color="glass_amber", segs=12, rings=8, scale=(1, 1, 1.2)))
    export(parts, "Drowned_Coast_Broadcast_Tower_Top", CAT,
           notes="Tower top: service platform with railing, tapering lattice, the emergency siren (rotor siren + horns, "
                 "pull-switch box on the ladder leg) and an antenna mast with a dead beacon. Stacks on a segment.",
           roblox="Anchored. Pivot bottom-centre. The siren is the mission interactable (ProximityPrompt on the switch box).")


# ------------------------------------------------------------------------------------------------
# piers, buoys, cars, boats
# ------------------------------------------------------------------------------------------------
def _pier(L, W, deck_z, end=False):
    parts = []
    rnd = random.Random(7 if end else 3)
    n = int(L / 0.95)
    for i in range(n):
        y = -L / 2 + 0.475 + i * 0.95
        if i in (4, 13) and not end:
            continue
        w = W if i not in (9,) else W * 0.55
        x = -W / 2 + w / 2 if i != 9 else -W / 2 + w / 2 + 0.0
        b = box((w, 0.86, 0.24), loc=(x, y, deck_z), rot=(0, rnd.uniform(-1, 1), 0), color="dc_driftwood", bevel=0.03, segments=1)
        parts.append(b)
    for x in (-W / 2 + 0.6, 0, W / 2 - 0.6):
        parts.append(box((0.5, L, 0.8), loc=(x, 0, deck_z - 0.52), color="wood_dark"))
    for y in (-L / 2 + 0.6, L / 2 - 0.6):
        parts.append(box((W + 0.6, 0.6, 0.7), loc=(0, y, deck_z - 1.25), color="wood_dark"))
        for x in (-W / 2, 0, W / 2):
            pile = cyl(0.5, deck_z - 0.9, loc=(x, y, (deck_z - 0.9) / 2), color="wood_dark", segs=12)
            parts.append(pile)
            slime = cyl(0.53, deck_z * 0.45, loc=(x, y, deck_z * 0.225), color="dc_algae", segs=12)
            parts.append(slime)
            parts += barnacles((x, y - 0.5, deck_z * 0.35), (0.3, 0.02, deck_z * 0.2), 6, seed=int(x * 7 + y))
        # cross bracing between piles
        parts.append(strut((-W / 2, y, deck_z - 1.6), (0, y, 1.5), 0.18, color="wood_dark", segs=6))
        parts.append(strut((W / 2, y, deck_z - 1.6), (0, y, 1.5), 0.18, color="wood_dark", segs=6))
    parts += hanging_strands([(rnd.uniform(-W / 2, W / 2), rnd.uniform(-L / 2, L / 2), deck_z - 0.9) for _ in range(8)],
                             lambda r: r.uniform(0.6, 2.0), r=0.06, color="dc_algae", seed=2)
    return parts


def pier_section():
    L, W, Z = 20.0, 12.0, 10.0
    parts = _pier(L, W, Z)
    parts.append(tube([(-W / 2 + 0.2, -6, Z + 0.15), (-W / 2 + 1.5, -3, Z + 0.2), (-W / 2 + 0.6, 1, Z + 0.15)], 0.12,
                      color="burlap", segs=6, smooth=2))
    export(parts, "Drowned_Coast_Pier_Section", CAT,
           notes=f"Pier module {W} wide x {L} long (along Y), deck top at z={Z + 0.12:.1f}, piles reach z=0 (the sea bed). "
                 "Tile along Y every 20 studs; a few planks are missing.", roblox="Anchored. Pivot bottom-centre.")


def pier_end():
    L, W, Z = 16.0, 12.0, 10.0
    parts = _pier(L, W, Z, end=True)
    for (x, y) in ((-W / 2 + 0.9, L / 2 - 1.0), (W / 2 - 0.9, L / 2 - 1.0), (W / 2 - 0.9, -2)):
        parts.append(lathe([(0.45, 0), (0.45, 0.6), (0.35, 0.8), (0.35, 1.3), (0.55, 1.5), (0.55, 1.75), (0.0, 1.9)],
                           loc=(x, y, Z + 0.1), color="iron", segs=14))
    parts.append(torus(0.6, 0.12, loc=(W / 2 - 0.9, L / 2 - 1.0, Z + 0.4), color="burlap", seg=14, seg2=6))
    for k in range(3):
        parts.append(torus(0.7 - k * 0.12, 0.1, loc=(W / 2 - 2.2, L / 2 - 2.3, Z + 0.2 + k * 0.16), color="burlap", seg=16, seg2=5))
    # ladder down the end
    for dx in (-0.6, 0.6):
        parts.append(cyl(0.07, Z + 1.0, loc=(dx, L / 2 + 0.15, (Z + 1) / 2), color="rust", segs=6))
    for k in range(int(Z)):
        parts.append(cyl(0.05, 1.2, loc=(0, L / 2 + 0.15, 0.6 + k), rot=(0, 90, 0), color="rust", segs=6))
    # dead lamp post + life ring
    parts.append(lathe([(0.35, 0), (0.35, 0.5), (0.15, 0.8), (0.12, 7.5)], loc=(-W / 2 + 0.8, 0, Z + 0.1), color="iron", segs=10))
    parts.append(tube([(-W / 2 + 0.8, 0, Z + 7.4), (-W / 2 + 1.6, 0, Z + 7.9), (-W / 2 + 2.0, 0, Z + 7.6)], 0.08, color="iron", segs=6, smooth=2))
    parts.append(lathe([(0.0, -0.9), (0.35, -0.8), (0.45, -0.3), (0.38, 0.1), (0.0, 0.15)], loc=(-W / 2 + 2.0, 0, Z + 7.5),
                       color="iron", segs=8))
    parts.append(sphere(0.3, loc=(-W / 2 + 2.0, 0, Z + 6.85), color="glass_amber", segs=10, rings=6))
    ring = torus(0.75, 0.2, loc=(-W / 2 + 0.55, 0, Z + 3.0), rot=(0, 90, 0), color="dc_buoy_red", seg=20, seg2=8)
    parts.append(ring)
    export(parts, "Drowned_Coast_Pier_End", CAT,
           notes=f"Pier end module {W}x{L}: bollards, rope coils, a ladder to the water, a dead lamp post and a life ring. "
                 f"Deck top z={Z + 0.12:.1f}. Joins Drowned_Coast_Pier_Section at y=-{L / 2}.",
           roblox="Anchored. Pivot bottom-centre.")


def channel_buoy():
    parts = []
    parts.append(lathe([(0.0, 0.0), (0.4, 0.0), (0.4, 1.5), (1.6, 1.8), (2.4, 2.4), (2.5, 3.2), (2.2, 3.5), (0.0, 3.6)],
                       color="dc_buoy_red", segs=28))
    parts.append(torus(2.5, 0.22, loc=(0, 0, 2.9), color="rubber", seg=28, seg2=8))       # fender
    parts.append(cyl(2.53, 0.8, loc=(0, 0, 2.2), color="dc_algae", segs=28))              # weed line
    for i in range(4):   # cage tower
        a = TAU * i / 4 + 0.785
        parts.append(strut((math.cos(a) * 1.6, math.sin(a) * 1.6, 3.5), (math.cos(a) * 0.6, math.sin(a) * 0.6, 8.0), 0.09,
                           color="dc_buoy_red", segs=6))
    for z, r in ((5.0, 1.27), (6.6, 0.88), (8.0, 0.6)):
        parts.append(torus(r, 0.07, loc=(0, 0, z), color="dc_buoy_red", seg=16, seg2=5))
    parts.append(lathe([(0.0, 4.4), (0.5, 4.5), (0.6, 5.4), (0.45, 5.6), (0.0, 5.65)], color="bronze", segs=16))   # bell
    parts.append(cyl(0.05, 0.9, loc=(0, 0, 5.9), color="iron", segs=5))
    for i in range(3):
        a = TAU * i / 3
        parts.append(tube([(math.cos(a) * 1.2, math.sin(a) * 1.2, 4.7), (math.cos(a) * 0.62, math.sin(a) * 0.62, 4.9)], 0.04,
                          color="iron", segs=5))
        parts.append(sphere(0.12, loc=(math.cos(a) * 0.62, math.sin(a) * 0.62, 4.9), color="iron", segs=8, rings=5))
    parts.append(cyl(0.5, 0.4, loc=(0, 0, 8.2), color="dc_buoy_red", segs=14))
    parts.append(cyl(0.45, 0.7, loc=(0, 0, 8.75), color="glass_dark", segs=14))           # dead lamp
    parts.append(cone(0.5, 0.4, loc=(0, 0, 9.3), color="dc_buoy_red", segs=14))
    for i in range(4):   # chain to the sea bed (stub)
        parts.append(torus(0.22, 0.06, loc=(0, 0, -0.25 - i * 0.38), rot=(0 if i % 2 else 90, 90, 0), color="rust", seg=12, seg2=5,
                           scale=(1.4, 1, 1)))
    parts += barnacles((0, -2.3, 1.9), (1.0, 0.05, 0.3), 10, seed=1)
    export(parts, "Drowned_Coast_Channel_Buoy", CAT,
           notes="Rusted bell buoy ~5 wide, ~11 tall with a short chain stub below. Waterline at z~2.6 (weed line).",
           roblox="Anchored or bob it with a script. The bell can ring (Sound) in storms.")


def _sedan(paint="dc_car_paint"):
    p = []
    p.append(box((6.4, 15.0, 2.2), loc=(0, 0, 2.2), color=paint, bevel=0.45, segments=3))
    p.append(box((6.0, 5.0, 0.6), loc=(0, -4.6, 3.35), rot=(-3, 0, 0), color=paint, bevel=0.25, segments=2))   # hood
    p.append(box((5.6, 7.0, 2.2), loc=(0, 1.0, 4.4), color=paint, bevel=0.45, segments=3, taper=(0.86, 0.72)))  # cabin
    p.append(box((5.0, 0.12, 1.8), loc=(0, -2.25, 4.45), rot=(-38, 0, 0), color="glass_dark"))
    p.append(box((4.8, 0.12, 1.6), loc=(0, 4.15, 4.4), rot=(40, 0, 0), color="glass_dark"))
    for x in (-2.72, 2.72):
        p.append(box((0.1, 5.2, 1.4), loc=(x * 0.98, 1.0, 4.4), rot=(0, 9 if x < 0 else -9, 0), color="glass_dark"))
        for y in (-4.6, 4.6):
            p.append(lathe([(0.0, -0.4), (1.0, -0.4), (1.3, -0.3), (1.35, 0.0), (1.3, 0.3), (1.0, 0.4), (0.0, 0.4)],
                           loc=(x * 1.02, y, 1.35), rot=(0, 90, 0), color="rubber", segs=20))
            p.append(cyl(0.8, 0.84, loc=(x * 1.02, y, 1.35), rot=(0, 90, 0), color="rust", segs=14))
    p.append(box((6.6, 0.6, 0.7), loc=(0, -7.6, 1.6), color="chrome", bevel=0.15))
    p.append(box((6.6, 0.6, 0.7), loc=(0, 7.6, 1.6), color="rust", bevel=0.15))
    for x in (-2.3, 2.3):
        p.append(box((1.3, 0.2, 0.6), loc=(x, -7.5, 2.6), color="glass_amber"))
        p.append(box((1.2, 0.2, 0.5), loc=(x, 7.5, 2.7), color="glass_dark"))
    return p


def half_sunk_car():
    parts = _sedan()
    for p in parts:
        move(p, rot=(17, 6, 12), loc=(0, 0, -0.5))
    for p in parts:
        clamp_z(p, 0.0)
    parts.append(mound(lambda x, y, u: 0.9 * (1 - u * u) ** 1.5, lambda t: 6.0 + 1.0 * math.sin(2 * t) + 0.5 * math.sin(5 * t),
                       nr=5, nt=24, color="dc_silt"))
    move(parts[-1], loc=(0.8, -6.5, 0))
    rnd = random.Random(3)
    parts += barnacles((0, -3, 1.2), (3, 2.5, 0.6), 22, seed=2, normal=(0, 0, 1))
    parts += hanging_strands([(rnd.uniform(-3, 3), rnd.uniform(-1, 6), rnd.uniform(4.0, 6.0)) for _ in range(6)],
                             lambda r: r.uniform(0.8, 2.0), r=0.06, color="dc_algae", seed=5)
    for i in range(4):
        sh = cone(0.5, 0.35, loc=(rnd.uniform(-4, 4), rnd.uniform(-10, -4), 0.15), color="dc_barnacle", segs=7,
                  scale=(1, 0.8, 1))
        parts.append(sh)
    export(parts, "Drowned_Coast_Half_Sunk_Car", CAT,
           notes="Sedan nose-down in the silt (front ~40% buried), rear wheels in the air, weed and barnacles. ~16 long. "
                 "Ash Crabs nest in these.", roblox="Anchored. Pivot bottom-centre.")


def beached_rowboat():
    L, Wd, Dp = 12.0, 4.2, 1.9
    secs = []
    N = 18
    for i in range(N + 1):
        t = i / N
        y = -L / 2 + L * t
        w = Wd / 2 * (math.sin(math.pi * min(t, 0.95) / 0.95 * 0.98 + 0.03) ** 0.6) * (1.0 if t < 0.85 else 1 - (t - 0.85) * 2.5)
        w = max(w, 0.08)
        d = Dp * (0.85 + 0.15 * math.sin(math.pi * t))
        sheer = 0.35 * ((2 * t - 1) ** 2)
        loop = []
        M = 14
        for j in range(M + 1):
            ph = math.pi * j / M
            x = -math.cos(ph) * w
            z = Dp + sheer - d * (math.sin(ph) ** 0.7)
            step = 0.06 * (1 if int(j * 5 / M) % 2 else 0)        # clinker strakes
            loop.append((x * (1 + step), y, z))
        # inner skin back along the top (hull thickness)
        for j in range(M, -1, -1):
            ph = math.pi * j / M
            x = -math.cos(ph) * max(w - 0.16, 0.02)
            z = Dp + sheer - max(d - 0.16, 0.02) * (math.sin(ph) ** 0.7)
            loop.append((x, y, z))
        secs.append(loop)
    hull = loft(secs, color="dc_boat_paint", name="hull", cap=True)
    parts = [hull]
    parts.append(tube([(0, -L / 2 + 0.2, 0.1), (0, 0, -0.05), (0, L / 2 - 0.3, 0.15)], 0.12, color="dc_driftwood", segs=6, smooth=2))   # keel
    for y in (-2.8, 0.2, 3.2):   # thwarts
        t = (y + L / 2) / L
        w = Wd / 2 * (math.sin(math.pi * t) ** 0.6) - 0.2
        parts.append(box((2 * w, 0.9, 0.16), loc=(0, y, Dp - 0.35), color="dc_driftwood"))
    for y in (-L / 2 + 0.6, L / 2 - 0.8):
        parts.append(box((0.3, 0.3, 1.6), loc=(0, y, Dp - 0.6), color="dc_driftwood"))
    for sx in (-1, 1):   # gunwale rails + oarlocks (one empty: the oar lies on the sand)
        pts = []
        for i in range(N + 1):
            t = i / N
            y = -L / 2 + L * t
            w = Wd / 2 * (math.sin(math.pi * min(t, 0.95) / 0.95 * 0.98 + 0.03) ** 0.6) * (1.0 if t < 0.85 else 1 - (t - 0.85) * 2.5)
            pts.append((sx * max(w, 0.08), y, Dp + 0.35 * ((2 * t - 1) ** 2) + 0.05))
        parts.append(tube(pts[1:-1], 0.1, color="dc_driftwood", segs=6))
        parts.append(torus(0.18, 0.05, loc=(sx * (Wd / 2 - 0.05), 0.4, Dp + 0.35), rot=(0, 90, 0), color="rust", seg=10, seg2=5,
                           arc=200))
    parts.append(box((2.2, 2.4, 0.12), loc=(0, 1.6, 0.45), color="dc_silt"))   # sand inside
    parts.append(tube([(0, L / 2 - 0.4, Dp + 0.4), (0.3, L / 2 + 1.5, 0.8), (0.6, L / 2 + 3.0, 0.2)], 0.06, color="burlap", segs=5,
                      smooth=2))
    parts.append(cyl(0.12, 1.4, loc=(0.6, L / 2 + 3.1, 0.5), rot=(10, 0, 0), color="dc_driftwood", segs=6))
    for p in parts:
        move(p, rot=(0, 14, 0), loc=(0, 0, 0.25))
        clamp_z(p, 0.05)
    parts.append(mound(lambda x, y, u: 0.55 * (1 - u * u), lambda t: 1.0 / math.sqrt((math.cos(t) / 4.2) ** 2 + (math.sin(t) / 8.0) ** 2),
                       nr=4, nt=28, color="sand"))
    export(parts, "Drowned_Coast_Beached_Rowboat", CAT,
           notes="Clinker rowboat ~12 long, beached and listing on the sand, mooring rope to a stake. One oarlock is "
                 "empty: Drowned_Coast_Rowboat_Oar lies next to it (The Late Duel mission; the GDD places the boat in the "
                 "Rootwild's flooded clearing).", roblox="Anchored (or unanchored once rowed). Pivot bottom-centre.")


def rowboat_oar():
    parts = []
    parts.append(lathe([(0.0, 0.0), (0.13, 0.05), (0.15, 0.9), (0.13, 1.0), (0.11, 1.05), (0.1, 6.0), (0.11, 6.4)],
                       color="dc_driftwood", segs=12))
    blade_o = [(-0.12, 0), (0.12, 0), (0.42, 0.7), (0.45, 2.2), (0.3, 2.45), (-0.3, 2.45), (-0.45, 2.2), (-0.42, 0.7)]
    b = slab(blade_o, 0.12, rot=(90, 0, 0), loc=(0, 0, 6.3), color="dc_driftwood")
    parts.append(b)
    parts.append(cyl(0.14, 0.6, loc=(0, 0, 2.1), color="leather_dark", segs=12))    # leather collar
    parts.append(torus(0.115, 0.03, loc=(0, 0, 1.75), color="rust", seg=12, seg2=4))
    for p in parts:
        move(p, rot=(0, 90, 8), loc=(-4.4, 0, 0.45))
    export(parts, "Drowned_Coast_Rowboat_Oar", CAT,
           notes="Single wooden oar (~8.8 long) lying on its side next to the beached rowboat. Interactable for The Late "
                 "Duel (carve it into a wooden sword).", roblox="Anchored prop; add a hidden 5 s hold interaction. Pivot bottom-centre.")


BUILDERS = [
    ("Drowned_Coast_Flooded_House_A", flooded_house_a),
    ("Drowned_Coast_Flooded_House_B_Tilted", flooded_house_b_tilted),
    ("Drowned_Coast_Flooded_House_Roof", flooded_house_roof),
    ("Drowned_Coast_Flooded_Porch", flooded_porch),
    ("Drowned_Coast_Picket_Fence_Section", picket_fence_section),
    ("Drowned_Coast_Picket_Fence_Broken", picket_fence_broken),
    ("Drowned_Coast_Lighthouse_Tower_Base", lighthouse_tower_base),
    ("Drowned_Coast_Lighthouse_Tower_Upper", lighthouse_tower_upper),
    ("Drowned_Coast_Lighthouse_Lantern_Room", lighthouse_lantern_room),
    ("Drowned_Coast_Lighthouse_Lens", lighthouse_lens),
    ("Drowned_Coast_Broadcast_Tower_Base", broadcast_tower_base),
    ("Drowned_Coast_Broadcast_Tower_Segment", broadcast_tower_segment),
    ("Drowned_Coast_Broadcast_Tower_Top", broadcast_tower_top),
    ("Drowned_Coast_Pier_Section", pier_section),
    ("Drowned_Coast_Pier_End", pier_end),
    ("Drowned_Coast_Channel_Buoy", channel_buoy),
    ("Drowned_Coast_Half_Sunk_Car", half_sunk_car),
    ("Drowned_Coast_Beached_Rowboat", beached_rowboat),
    ("Drowned_Coast_Rowboat_Oar", rowboat_oar),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
