"""AFTERSKY - Environment/Kindle (the only town). The Lantern, Star Shop, Ozzie's Forge, Hall of Classes,
Lamplighters' hall + Ledger, Colosseum of Ash modules, noodle stall, bounty board, market stalls, lamp
posts, fences, crates, barrels and modular shanty pieces made from old-world scrap.
Fronts face -Y; origin bottom-centre; shanty grid = 12 studs, storey = 13 studs.
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_a_kindle.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_a_common import *
from environment_a_trucks import container, crushed_car, side_mirror

CAT = CAT_KINDLE


# =====================================================================================================
# THE LANTERN
# =====================================================================================================
def the_lantern():
    p = []
    # stepped octagonal plinth
    p.append(cy(4.7, 0.7, loc=(0, 0, 0.35), color="enva_concrete_old", segs=8))
    p.append(cy(3.7, 0.7, loc=(0, 0, 1.05), color="enva_concrete", segs=8))
    p.append(cy(1.95, 1.7, loc=(0, 0, 2.25), color="stone_dark", segs=8))
    p.append(cy(2.15, 0.25, loc=(0, 0, 3.15), color="stone_dark", segs=8))
    for k in range(8):                                   # brass name plates on the pedestal
        a = math.radians(22.5 + 45 * k)
        p.append(bx((0.9, 0.06, 0.55), loc=(math.cos(a) * 1.82, math.sin(a) * 1.82, 2.3),
                    rot=(0, 0, 45 * k + 22.5 + 90), color="enva_brass_old", b=0.015))
    # cast-iron post
    p.append(lathe([(1.35, 3.2), (1.35, 3.55), (1.15, 3.75), (1.12, 4.7), (0.95, 5.0), (0.8, 5.3), (0.8, 5.6),
                    (0.92, 5.75), (0.92, 5.95), (0.66, 6.3), (0.6, 6.9), (0.66, 7.05), (0.55, 7.2)],
                   color="enva_cast_iron", segs=24))
    p.append(fluted(0.53, 0.42, 7.1, 19.0, "enva_cast_iron", flutes=12, depth=0.06))
    p.append(lathe([(0.48, 18.9), (0.62, 19.1), (0.62, 19.4), (0.46, 19.6), (0.46, 20.1), (0.78, 20.4), (0.8, 20.7),
                    (0.55, 20.9)], color="enva_cast_iron", segs=24))
    # ladder rest bar with ball ends
    p.append(cy(0.08, 2.6, loc=(0, 0, 18.2), rot=(0, 90, 0), color="enva_cast_iron", segs=8, bev=False))
    for sx in (-1, 1):
        p.append(nob(sphere(0.14, loc=(sx * 1.3, 0, 18.2), color="enva_cast_iron", segs=8, rings=6)))
    # scroll brackets holding the lantern
    for k in range(4):
        a = math.radians(45 + 90 * k)
        c, s = math.cos(a), math.sin(a)
        pts = [(c * 0.45, s * 0.45, 19.7), (c * 0.9, s * 0.9, 19.9), (c * 1.25, s * 1.25, 20.4), (c * 1.2, s * 1.2, 20.9),
               (c * 0.95, s * 0.95, 20.8), (c * 1.0, s * 1.0, 20.55)]
        p.append(nob(tube(pts, radius=0.07, color="enva_cast_iron", segs=6, smooth=3)))
    # lantern head: bowl, glowing panes, frame, crown, star finial
    p.append(lathe([(0.0, 20.6), (0.55, 20.75), (1.2, 21.2), (1.7, 21.7), (1.82, 21.9), (1.75, 22.05)],
                   color="enva_cast_iron", segs=6, rot=(0, 0, 30)))
    p.append(nob(cyl(1.62, 2.6, r_top=2.0, loc=(0, 0, 23.35), color="glow_lantern", segs=6, rot=(0, 0, 30))))
    for k in range(6):
        a = math.radians(30 + 60 * k)
        c, s = math.cos(a), math.sin(a)
        p.append(nob(tube([(c * 1.7, s * 1.7, 21.95), (c * 2.1, s * 2.1, 24.75)], radius=0.08, color="enva_cast_iron", segs=5)))
    for z, r in ((22.05, 1.72), (24.72, 2.1)):
        p.append(nob(torus(r, 0.09, loc=(0, 0, z), color="enva_cast_iron", seg=6, seg2=4, rot=(0, 0, 30))))
    for k in range(6):                                   # thin glazing bars across each pane
        a = math.radians(60 * k)
        c, s = math.cos(a), math.sin(a)
        p.append(bx((0.06, 1.7, 0.06), loc=(c * 1.86, s * 1.86, 23.4), rot=(0, 0, 60 * k), color="enva_cast_iron", b=0.01))
    p.append(lathe([(2.25, 24.7), (2.3, 24.9), (1.4, 25.7), (0.6, 26.3), (0.42, 26.5), (0.55, 26.65), (0.55, 26.85),
                    (0.3, 27.0), (0.18, 27.5), (0.0, 27.55)], color="enva_cast_iron", segs=6, rot=(0, 0, 30)))
    for k in range(6):                                   # roof ribs + vent caps
        a = math.radians(60 * k)
        c, s = math.cos(a), math.sin(a)
        p.append(nob(tube([(c * 2.25, s * 2.25, 24.95), (c * 1.4, s * 1.4, 25.8), (c * 0.6, s * 0.6, 26.35)], radius=0.06,
                          color="enva_brass_old", segs=5)))
    star = slab(star_outline(0.75, 0.3), thickness=0.14, color="enva_brass_old", name="star")
    K.move(star, rot=(90, 0, 0), loc=(0, 0, 28.25))
    star2 = slab(star_outline(0.75, 0.3), thickness=0.14, color="enva_brass_old", name="star2")
    K.move(star2, rot=(90, 0, 90), loc=(0, 0, 28.25))
    p += [star, star2, nob(sphere(0.16, loc=(0, 0, 27.55), color="enva_brass_old", segs=10, rings=6))]
    # THE COUNT: riveted counter box on the post, glowing digit window on both faces
    cz = 10.4
    p.append(bx((4.4, 1.3, 1.7), loc=(0, 0, cz), color="enva_cast_iron", b=0.08))
    p.append(bx((4.7, 1.5, 0.18), loc=(0, 0, cz + 0.92), color="enva_cast_iron", b=0.05))
    p.append(bx((4.6, 1.4, 0.14), loc=(0, 0, cz - 0.9), color="enva_cast_iron", b=0.04))
    for sy in (-1, 1):
        p.append(bx((3.7, 0.06, 0.95), loc=(0, sy * 0.66, cz), color="glow_amber", b=0.01))
        for i in range(8):
            p.append(bx((0.07, 0.1, 1.05), loc=(-1.85 + i * (3.7 / 7), sy * 0.7, cz), color="enva_brass_old", b=0.01))
        p.append(bx((3.95, 0.1, 0.1), loc=(0, sy * 0.7, cz + 0.55), color="enva_brass_old", b=0.01))
        p.append(bx((3.95, 0.1, 0.1), loc=(0, sy * 0.7, cz - 0.55), color="enva_brass_old", b=0.01))
        p += rivet_row((-2.05, sy * 0.68, cz + 0.72), (2.05, sy * 0.68, cz + 0.72), 9, axis="Y", r=0.045, color="enva_brass_old")
        p += rivet_row((-2.05, sy * 0.68, cz - 0.72), (2.05, sy * 0.68, cz - 0.72), 9, axis="Y", r=0.045, color="enva_brass_old")
    for z in (cz - 1.25, cz + 1.25):
        p.append(nob(torus(0.52, 0.07, loc=(0, 0, z), color="enva_cast_iron", seg=14, seg2=4)))
        p.append(bx((0.2, 0.2, 0.5), loc=(0, 0, z + (0.3 if z > cz else -0.3)), color="enva_cast_iron"))
    # Lamplighter offerings: ribbons, tags, a ladder, deposit box, railing, candles, jars
    p.append(nob(torus(0.56, 0.06, loc=(0, 0, 7.6), color="enva_rope", seg=14, seg2=4)))
    cols = ["enva_cloth_red", "cloth_white", "enva_canvas", "cloth_blue", "cloth_red", "burlap", "cloth_white"]
    for i in range(7):
        a = math.radians(i * 51 + 10)
        p.append(hanging_strip((math.cos(a) * 0.58, math.sin(a) * 0.58, 7.6), 1.6 + (i % 3) * 0.6, 0.22, cols[i], seed=i))
    for i in range(9):
        a = math.radians(i * 40 + 25)
        top = (math.cos(a) * 0.5, math.sin(a) * 0.5, 13.5 + (i % 2) * 0.4)
        p.append(nob(tube([top, (top[0] * 1.25, top[1] * 1.25, top[2] - 0.6)], radius=0.015, color="enva_rope", segs=3)))
        p.append(bx((0.32, 0.03, 0.22), loc=(top[0] * 1.25, top[1] * 1.25, top[2] - 0.75), rot=(0, 0, i * 40 + 115),
                    color="paper", b=0.004))
    p.append(nob(torus(0.5, 0.05, loc=(0, 0, 13.6), color="enva_rope", seg=12, seg2=3)))
    lad = []
    for sx in (-0.55, 0.55):
        lad.append(bx((0.16, 0.22, 14.0), loc=(sx, 0, 7.0), color="enva_plank", b=0.03))
    for i in range(13):
        lad.append(cy(0.06, 1.2, loc=(0, 0, 0.9 + i * 1.0), rot=(0, 90, 0), color="enva_plank_dark", segs=6, bev=False))
    p += xf(lad, rot=(17, 0, 0), loc=(0, 4.55, 1.4))
    p.append(bx((1.5, 1.1, 1.0), loc=(2.2, -2.6, 1.9), rot=(0, 0, -20), color="enva_cast_iron", b=0.06))      # deposit box
    p.append(bx((1.6, 1.2, 0.18), loc=(2.2, -2.6, 2.45), rot=(0, 0, -20), color="enva_brass_old", b=0.04))
    p.append(bx((0.7, 0.08, 0.06), loc=(2.2, -2.6, 2.56), rot=(0, 0, -20), color="soot", b=0.01))
    p += chain((1.7, -3.0, 1.6), (0.9, -1.6, 2.6), sag=0.25, r=0.05, color="steel_dark")
    for k in range(8):                                   # little iron railing on the 2nd step
        a = math.radians(22.5 + 45 * k)
        if k == 6:
            continue
        p.append(cy(0.07, 2.0, loc=(math.cos(a) * 3.2, math.sin(a) * 3.2, 2.4), color="enva_cast_iron", segs=6, bev=False))
        p.append(nob(sphere(0.12, loc=(math.cos(a) * 3.2, math.sin(a) * 3.2, 3.45), color="enva_cast_iron", segs=8, rings=5)))
    for k in range(8):
        if k in (5, 6):
            continue
        a0, a1 = math.radians(22.5 + 45 * k), math.radians(22.5 + 45 * (k + 1))
        for z in (2.2, 3.2):
            p.append(nob(tube([(math.cos(a0) * 3.2, math.sin(a0) * 3.2, z), (math.cos(a1) * 3.2, math.sin(a1) * 3.2, z)],
                              radius=0.05, color="enva_cast_iron", segs=5)))
    for i, (x, y) in enumerate(((-1.4, -2.6), (-0.9, -2.9), (-2.4, -1.5), (1.0, 2.9), (2.7, 0.9))):
        h = 0.3 + (i % 3) * 0.25
        p.append(nob(lathe([(0, 1.4), (0.14, 1.4), (0.14, 1.4 + h), (0.1, 1.45 + h), (0.0, 1.47 + h)], loc=(x, y, 0),
                           color="wax", segs=8)))
        p.append(nob(cyl(0.22, 0.05, loc=(x, y, 1.42), color="wax", segs=8)))
    for i, (x, y) in enumerate(((-2.9, -0.4), (0.3, -3.1), (2.9, -1.3))):
        p.append(nob(lathe([(0, 1.4), (0.22, 1.42), (0.25, 1.7), (0.18, 1.85), (0.12, 1.95), (0.13, 2.02), (0, 2.02)],
                           loc=(x, y, 0), color=("glass_amber", "glass_green", "glass")[i], segs=10)))
    for i, (loc, sz, r) in enumerate((((-3.0, 2.5, 0.7), (3.0, 2.0, 0.35), 30), ((3.2, -2.8, 0.7), (2.4, 1.6, 0.3), -20),
                                      ((0.0, -3.9, 0.0), (3.6, 1.6, 0.3), 0))):
        p.append(ash_drift(loc, sz, seed=40 + i, rot=r))
    report(p, "The_Lantern")
    K.export_asset(p, "The_Lantern", CAT, origin="bottom",
                   notes="Kindle's Lantern: 9.4 x 9.4 x 28.6 studs on its own stepped plinth. Lamp head panes and the "
                         "Count window are glow meshes. Count window 3.7 x 0.95 studs on both faces (-Y and +Y) at z=10.4.",
                   roblox="Anchored landmark. _Glow1 (amber) = The Count number window: put a SurfaceGui on a Part "
                          "there for the digits. _Glow2 (lantern) = lamp panes, Neon + PointLight (range 60). "
                          "Deposit box at the base is the Star Dust bank prompt.")


def ex(p, name, notes, roblox="Anchored static prop.", **kw):
    cleanup_scene(p)
    report(p, name)
    return K.export_asset(p, name, CAT, origin="bottom", notes=notes, roblox=roblox, **kw)


# =====================================================================================================
# SCRAP CONSTRUCTION HELPERS  (panels face -Y, built in the XZ plane)
# =====================================================================================================
SCRAP_CORR = ["enva_galv", "enva_galv_rusty", "rust", "enva_galv_rusty"]
SIGN_COLS = ["enva_sign_red", "enva_sign_blue", "enva_sign_green", "enva_sign_yellow", "enva_sign_white"]


def scrap_panel(kind, w, h, x, z, y=0.0, seed=0, tilt=0.0):
    """One cladding panel centred at (x, y, z) in the XZ plane, front toward -Y."""
    rnd = random.Random(seed)
    out = []
    if kind == "corr":
        out.append(corrugated(w, h, rnd.choice(SCRAP_CORR), pitch=0.75, depth=0.13, thick=0.04, loc=(x, y, z), rot=(0, tilt, 0)))
        for zz in (z - h / 2 + 0.25, z + h / 2 - 0.25):
            for k in range(max(2, int(w / 1.5))):
                out.append(bx((0.08, 0.06, 0.08), loc=(x - w / 2 + 0.4 + k * (w - 0.8) / max(1, int(w / 1.5) - 1), y - 0.16, zz), color="steel_dark", b=0))
    elif kind == "ply":
        out.append(bx((w, 0.12, h), loc=(x, y - 0.04, z), rot=(0, tilt, 0), color=rnd.choice(["enva_plywood", "enva_plank"]), b=0.02))
    elif kind == "planks":
        out += plank_wall(w, h, rnd.choice(["enva_plank", "enva_plank_dark", "driftwood"]), loc=(x, y - 0.06, z), pw=0.8, thick=0.12,
                          seed=seed, ragged=0.3)
    elif kind == "sign":
        col = rnd.choice(SIGN_COLS)
        out.append(bx((w, 0.08, h), loc=(x, y - 0.05, z), rot=(0, tilt, 0), color=col, b=0.03))
        out.append(bx((w - 0.3, 0.05, h - 0.3), loc=(x, y - 0.1, z), rot=(0, tilt, 0), color="enva_sign_white" if col != "enva_sign_white" else "enva_sign_green", b=0))
        out.append(bx((w - 0.5, 0.06, h - 0.5), loc=(x, y - 0.12, z), rot=(0, tilt, 0), color=col, b=0))
    elif kind == "cardoor":
        col = rnd.choice(["enva_cab_red", "enva_cab_blue", "enva_cab_green", "enva_cab_cream"])
        out.append(box((w, 0.25, h), loc=(x, y - 0.1, z), rot=(0, tilt, 0), color=col, bevel=0.12, segments=2))
        out += window_frame(w * 0.8, h * 0.38, "rubber", depth=0.3, bar=0.1, loc=(x, y - 0.12, z + h * 0.26))
        out.append(bx((w * 0.72, 0.05, h * 0.3), loc=(x, y - 0.12, z + h * 0.26), color="enva_glass_grime", b=0))
        out.append(bx((0.5, 0.12, 0.14), loc=(x + w * 0.25, y - 0.28, z), color="enva_chrome_pit", b=0.02))
    return out


def scrap_wall(w=12.0, h=13.0, seed=0, opening=None, frame="enva_plank_dark", y=0.0):
    """Patchwork wall: posts + plates + mixed cladding; opening = (x0, x1, z0, z1) left free."""
    rnd = random.Random(seed)
    p = []
    for xx in (-w / 2 + 0.25, w / 2 - 0.25):
        p.append(bx((0.5, 0.5, h), loc=(xx, y + 0.3, h / 2), color=frame, b=0.04))
    for zz in (0.25, h - 0.25, h * 0.5):
        p.append(bx((w, 0.4, 0.4), loc=(0, y + 0.3, zz), color=frame, b=0.03))
    x = -w / 2
    k = 0
    while x < w / 2 - 0.1:
        sw = min(rnd.uniform(1.8, 3.4), w / 2 - x)
        if w / 2 - x - sw < 1.0:
            sw = w / 2 - x
        xc = x + sw / 2
        spans = [(0.0, h)]
        if opening and opening[0] < x + sw and opening[1] > x:
            spans = [(0.0, opening[2]), (opening[3], h)]
            # partial strip beside the opening inside this strip
            if x < opening[0]:
                spans_side = [(x, opening[0])]
            else:
                spans_side = []
            if x + sw > opening[1]:
                spans_side.append((opening[1], x + sw))
            for (a, b) in spans_side:
                if b - a > 0.15:
                    kind = rnd.choice(["corr", "corr", "ply", "planks"])
                    p += scrap_panel(kind, b - a, opening[3] - opening[2], (a + b) / 2, (opening[2] + opening[3]) / 2, y=y - 0.02 * (k % 3),
                                     seed=seed * 31 + k + 7)
        for (z0, z1) in spans:
            if z1 - z0 < 0.2:
                continue
            kind = rnd.choices(["corr", "ply", "planks", "sign"], weights=[5, 2, 2, 1])[0]
            if kind == "sign" and (z1 - z0) > 4:
                kind = "corr"
            p += scrap_panel(kind, sw + 0.15, z1 - z0, xc, (z0 + z1) / 2, y=y - 0.02 * (k % 3), seed=seed * 31 + k,
                             tilt=rnd.uniform(-0.6, 0.6))
        k += 1
        x += sw
    # overlapping patches for a scavenged look
    for i in range(3):
        pw_, ph_ = rnd.uniform(1.4, 2.6), rnd.uniform(1.0, 2.2)
        px, pz = rnd.uniform(-w / 2 + 1.5, w / 2 - 1.5), rnd.uniform(1.5, h - 1.5)
        if opening and opening[0] - 1 < px < opening[1] + 1 and opening[2] - 1 < pz < opening[3] + 1:
            continue
        kind = rnd.choice(["sign", "ply", "corr", "cardoor"]) if i else "sign"
        if kind == "cardoor":
            pw_, ph_ = 3.0, 3.2
        p += scrap_panel(kind, pw_, ph_, px, pz, y=y - 0.22, seed=seed * 17 + i, tilt=rnd.uniform(-8, 8))
    return p


# =====================================================================================================
# SHANTY MODULES (12-stud grid, 13-stud storey)
# =====================================================================================================
def shanty_wall_plain():
    p = scrap_wall(12.0, 13.0, seed=101)
    ex(p, "Shanty_Wall_Plain", "Shanty wall module 12 W x 13 H x ~0.9 D studs, outside face -Y. Posts at both ends overlap "
       "the next module.", roblox="Anchored building module (12-stud grid).")


def shanty_wall_window():
    op = (-2.6, 2.6, 5.0, 9.0)
    p = scrap_wall(12.0, 13.0, seed=102, opening=op)
    p += window_frame(5.6, 4.4, "enva_plank_dark", depth=0.5, bar=0.3, loc=(0, -0.05, 7.0))
    for i in range(3):                                                    # rebar bars
        p.append(cy(0.06, 4.0, loc=(-1.4 + i * 1.4, -0.1, 7.0), color="rust_dark", segs=5, bev=False))
    sh = plank_wall(2.7, 4.2, "enva_plank", pw=0.65, thick=0.12, seed=5)  # shutter swung open
    xf(sh, loc=(-1.35, 0, 0))
    xf(sh, rot=(0, 0, 110), loc=(-2.8, -0.35, 7.0))
    p += sh
    p.append(bx((5.8, 1.0, 0.18), loc=(0, -0.55, 4.9), color="enva_plank", b=0.03))
    p.append(nob(lathe([(0, 0), (0.3, 0.02), (0.36, 0.5), (0.3, 0.55), (0, 0.55)], loc=(1.6, -0.6, 5.0), color="rust", segs=10)))
    p.append(moss((1.6, -0.6, 5.5), (0.6, 0.6, 0.35), seed=4, color="leaf_dark"))
    ex(p, "Shanty_Wall_Window", "Shanty wall module with a 5.2 x 4 stud window (rebar bars, open shutter, sill pot). "
       "12 W x 13 H studs.", roblox="Anchored building module (12-stud grid).")


def shanty_wall_door():
    op = (-2.2, 2.2, 0.0, 8.0)
    p = scrap_wall(12.0, 13.0, seed=103, opening=op)
    p += [bx((0.4, 0.5, 8.2), loc=(x, -0.05, 4.1), color="enva_plank_dark", b=0.04) for x in (-2.4, 2.4)]
    p.append(bx((5.2, 0.5, 0.4), loc=(0, -0.05, 8.2), color="enva_plank_dark", b=0.04))
    # the door: an old car hood? no - a riveted steel sheet door on strap hinges, ajar
    d = [bx((4.1, 0.15, 7.7), loc=(2.05, 0, 3.95), color="enva_galv_rusty", b=0.03)]
    for zz in (1.2, 4.0, 6.8):
        d.append(bx((2.2, 0.08, 0.25), loc=(1.1, -0.1, zz), color="iron", b=0.02))
        d.append(cy(0.1, 0.5, loc=(0.0, 0, zz), color="iron", segs=6, bev=False))
    for zz in (1.0, 7.0):
        for k in range(8):
            d.append(bx((0.08, 0.06, 0.08), loc=(0.3 + k * 0.5, -0.1, zz), color="steel_dark", b=0))
    d.append(nob(torus(0.2, 0.04, loc=(3.6, -0.15, 4.0), rot=(90, 0, 0), color="iron", seg=10, seg2=4)))
    xf(d, rot=(0, 0, -35), loc=(-2.1, -0.2, 0))
    p += d
    p.append(bx((5.0, 1.6, 0.35), loc=(0, -0.9, 0.18), color="enva_concrete_old", b=0.05))        # step
    p.append(bx((5.6, 1.6, 0.12), loc=(0, -0.95, 8.75), rot=(-12, 0, 0), color="enva_galv_rusty", b=0.02))  # little hood
    ex(p, "Shanty_Wall_Door", "Shanty wall module with a 4.4 x 8 stud doorway and an ajar riveted sheet door. "
       "12 W x 13 H studs.", roblox="Anchored building module (12-stud grid). Door can be a separate hinged part.")


def shanty_roof():
    rnd = random.Random(104)
    p = []
    W, Dp, slope = 12.0, 12.0, 9.0
    a = math.radians(slope)
    zlo, zhi = 0.6, 0.6 + Dp * math.tan(a)
    for x in (-5.7, 0.0, 5.7):                                     # rafters
        p.append(bx((0.4, Dp / math.cos(a) + 1.6, 0.5), loc=(x, 0, (zlo + zhi) / 2), rot=(slope, 0, 0), color="enva_plank_dark", b=0.03))
    for i in range(4):                                             # purlins
        yy = -Dp / 2 + 0.8 + i * (Dp - 1.6) / 3
        p.append(bx((W + 0.8, 0.35, 0.3), loc=(0, yy, zlo + (yy + Dp / 2) * math.tan(a) + 0.42), rot=(slope, 0, 0), color="enva_plank", b=0.02))
    x = -W / 2 - 0.6
    k = 0
    while x < W / 2 + 0.6:
        sw = rnd.uniform(2.2, 3.2)
        sh = corrugated(sw + 0.2, Dp / math.cos(a) + 1.6, rnd.choice(SCRAP_CORR), pitch=0.75, depth=0.13, thick=0.04)
        K.move(sh, rot=(-90, 0, 0))                                # lie flat, ridges along Y, relief up
        K.move(sh, rot=(slope + rnd.uniform(-0.8, 0.8), rnd.uniform(-1.2, 1.2), 0),
               loc=(x + sw / 2, 0, (zlo + zhi) / 2 + 0.72 + 0.03 * (k % 2)))
        p.append(sh)
        x += sw
        k += 1
    # tarp patch + things weighting the sheets down
    tp = sheet(4.0, 4.5, nx=8, ny=8, thickness=0.03, color="tarp_blue", shape=lambda u, v: (0, 0, -0.15 * math.sin(u * 3.1) * math.sin(v * 3.1)))
    K.move(tp, rot=(90 + slope, 0, 0), loc=(2.0, 1.5, (zlo + zhi) / 2 + 1.2))
    p.append(tp)
    def zroof(y):
        return zlo + (y + Dp / 2) * math.tan(a) + 0.82
    for (x, y) in ((-3.5, -2.0), (2.5, 3.5), (-1.0, 4.0)):
        p.append(rock(0.45, loc=(x, y, zroof(y) + 0.12), color="stone_dark", seed=int(x * 10 + y), scale=(1, 0.8, 0.6)))
    t = revolve([(1.1, -0.4), (1.75, -0.5), (1.75, 0.5), (1.1, 0.4)], "rubber", segs=18)
    K.move(t, rot=(slope, 0, 0), loc=(-3.0, 1.0, zroof(1.0) + 0.45))
    p.append(t)
    p.append(bx((W + 1.2, 0.3, 0.6), loc=(0, -Dp / 2 - 0.6, zlo + 0.3), color="enva_plank", b=0.03))        # fascia
    p.append(nob(tube([(-W / 2 - 0.5, -Dp / 2 - 0.9, zlo + 0.05), (0, -Dp / 2 - 1.05, zlo - 0.1), (W / 2 + 0.5, -Dp / 2 - 0.9, zlo + 0.05)],
                      radius=0.25, color="enva_galv_rusty", segs=8, flat=0.6)))                                 # gutter
    p.append(cy(0.45, 2.6, loc=(3.5, 2.0, zhi + 0.9), color="enva_galv_rusty", segs=10))                     # stove pipe
    p.append(nob(cone(0.75, 0.5, loc=(3.5, 2.0, zhi + 2.4), color="enva_galv_rusty", segs=10)))
    ex(p, "Shanty_Roof", "Shanty mono-pitch roof module 12 x 12 studs (+0.6 overhang), 9 deg slope rising to +Y. "
       "Sits on top of four wall modules (z=13).", roblox="Anchored building module (12-stud grid).")


def shanty_deck():
    p = []
    rnd = random.Random(105)
    H = 4.0
    for (x, y) in ((-5.5, -5.5), (5.5, -5.5), (-5.5, 5.5), (5.5, 5.5), (0, 0)):
        if (x, y) == (0, 0):
            p.append(nob(lathe([(0, 0), (1.0, 0), (1.0, H - 0.5), (0, H - 0.5)], loc=(x, y, 0), color="enva_cont_blue", segs=16)))  # oil drum
            for zz in (0.9, 2.0, 3.0):
                p.append(nob(torus(1.0, 0.05, loc=(x, y, zz), color="enva_cont_blue", seg=16, seg2=3)))
        else:
            p.append(cy(0.3, H, loc=(x, y, H / 2), color="enva_galv_rusty", segs=10, bev=False))
            p.append(bx((1.0, 1.0, 0.3), loc=(x, y, 0.15), color="enva_concrete_old", b=0.04))
    for y in (-5.5, 5.5):
        p.append(bx((12.0, 0.5, 0.6), loc=(0, y, H - 0.8), color="enva_plank_dark", b=0.03))
        p.append(nob(tube([(-5.5, y, 0.6), (5.5, y, H - 1.0)], radius=0.08, color="enva_galv_rusty", segs=5)))
    for x in (-5.5, 5.5):
        p.append(bx((0.5, 12.0, 0.6), loc=(x, 0, H - 0.8), color="enva_plank_dark", b=0.03))
        p.append(nob(tube([(x, -5.5, H - 1.0), (x, 5.5, 0.6)], radius=0.08, color="enva_galv_rusty", segs=5)))
    for i in range(14):
        x = -6.0 + 0.43 + i * (12.0 / 14)
        if i == 9:
            continue
        p.append(bx((0.8, 12.0 - rnd.uniform(0, 0.4), 0.18), loc=(x, rnd.uniform(-0.1, 0.1), H - 0.35), rot=(0, rnd.uniform(-1, 1), 0),
                    color=rnd.choice(["enva_plank", "enva_plank", "enva_plank_dark", "driftwood"]), b=0.025))
    p.append(bx((0.8, 5.0, 0.18), loc=(-6.0 + 0.43 + 9 * (12 / 14), -3.0, H - 0.35), color="enva_plank", b=0.025))
    p.append(bx((2.2, 2.2, 0.1), loc=(2.0, 1.0, H - 0.2), rot=(0, 0, 18), color="steel", b=0.02))             # patch plate
    ex(p, "Shanty_Deck", "Raised plank deck 12 x 12 studs on pipe stilts and an oil drum, top at z=4. Use as a floor "
       "module / porch under the shanty walls.", roblox="Anchored building module (12-stud grid).")


def shanty_stairs():
    p = []
    rise, run, W = 13.0, 15.0, 4.0
    n = 17
    ang = math.degrees(math.atan2(rise, run))
    L = math.hypot(rise, run)
    for sx in (-1, 1):
        p.append(bx((0.35, L + 0.6, 0.9), loc=(sx * W / 2, run / 2, rise / 2), rot=(ang, 0, 0), color="enva_plank_dark", b=0.04))
    for i in range(n):
        t = (i + 0.5) / n
        p.append(bx((W - 0.1, run / n + 0.15, 0.2), loc=(0, run * t - 0.2, rise * t + 0.25), color="enva_plank" if i % 4 else "driftwood", b=0.025))
    for y in (0.4, run * 0.5, run - 0.4):
        z = rise * y / run
        p.append(cy(0.18, z + 0.1 if z > 0.5 else 0.4, loc=(-W / 2 - 0.25, y, (z + 0.1) / 2 if z > 0.5 else 0.2), color="enva_galv_rusty", segs=8, bev=False))
    for sx in (-1,):
        p.append(nob(tube([(sx * (W / 2 + 0.25), 0.0, 3.4), (sx * (W / 2 + 0.25), run, rise + 3.4)], radius=0.1, color="enva_galv_rusty", segs=6)))
        for i in range(5):
            y = 0.2 + i * (run - 0.4) / 4
            z = rise * y / run
            p.append(cy(0.08, 3.4, loc=(sx * (W / 2 + 0.25), y, z + 1.8), color="enva_galv_rusty", segs=6, bev=False))
    p.append(bx((W + 0.6, 2.0, 0.3), loc=(0, run + 0.6, rise + 0.15), color="enva_plank", b=0.03))
    ex(p, "Shanty_Stairs", "Plank staircase rising 13 studs (one storey) over a 15-stud run, 4 studs wide, pipe handrail "
       "on -X, landing at the top (+Y).", roblox="Anchored. Use a wedge part for collision.")


# =====================================================================================================
# SMALL TOWN PROPS
# =====================================================================================================
def drum(loc=(0, 0, 0), color="enva_cont_blue", r=0.95, h=2.9, lid=True, rot=(0, 0, 0)):
    o = [nob(lathe([(0, 0), (r * 0.97, 0), (r, 0.08), (r, h - 0.08), (r * 0.97, h), (0, h)] if lid else
                   [(r * 0.97, 0), (r, 0.08), (r, h)], color=color, segs=18))]
    if not lid:
        o.append(nob(cyl(r * 0.97, 0.05, loc=(0, 0, 0.05), color=color, segs=18)))
    for zz in (h * 0.33, h * 0.66):
        o.append(nob(torus(r + 0.02, 0.05, loc=(0, 0, zz), color=color, seg=18, seg2=3)))
    if lid:
        o.append(nob(cyl(0.12, 0.06, loc=(r * 0.55, 0, h + 0.02), color="steel_dark", segs=8)))
    return xf(o, rot=rot, loc=loc)


def wooden_crate(s=(3.0, 3.0, 3.0), loc=(0, 0, 0), rot=(0, 0, 0), color="enva_plank", seed=0):
    rnd = random.Random(seed)
    sx, sy, sz = s
    o = [bx((sx - 0.3, sy - 0.3, sz - 0.3), loc=(0, 0, sz / 2), color=color, b=0.02)]
    for face in (-1, 1):
        for (dx, dz, w, h) in ((0, sz / 2 - 0.15, sx, 0.3), (0, 0.15, sx, 0.3), (-sx / 2 + 0.15, sz / 2, 0.3, sz), (sx / 2 - 0.15, sz / 2, 0.3, sz)):
            o.append(bx((w, 0.2, h), loc=(dx, face * (sy / 2 - 0.08), dz), color="enva_plank_dark", b=0.02))
        o.append(bx((math.hypot(sx, sz) - 0.6, 0.18, 0.3), loc=(0, face * (sy / 2 - 0.06), sz / 2), rot=(0, -math.degrees(math.atan2(sz, sx)) * face, 0),
                    color="enva_plank_dark", b=0.02))
    for face in (-1, 1):
        for (dy, dz, w, h) in ((0, sz / 2 - 0.15, sy, 0.3), (0, 0.15, sy, 0.3)):
            o.append(bx((0.2, w, h), loc=(face * (sx / 2 - 0.08), dy, dz), color="enva_plank_dark", b=0.02))
    for i in range(int(sx / 0.75)):
        o.append(bx((0.7, sy - 0.25, 0.08), loc=(-sx / 2 + 0.4 + i * 0.75, 0, sz - 0.12), color=color, b=0.01))
    return xf(o, rot=rot, loc=loc)


def crate_wooden():
    p = wooden_crate(seed=1)
    p.append(bx((1.4, 0.05, 1.0), loc=(0.3, -1.52, 1.6), rot=(0, 4, 0), color="paper", b=0))
    ex(p, "Crate_Wooden", "Braced plank crate 3 x 3 x 3 studs.")


def crate_stack():
    p = []
    p += wooden_crate((4.0, 3.0, 3.0), seed=2)
    p += wooden_crate((3.0, 3.0, 3.0), loc=(0.4, 0.2, 3.0), rot=(0, 0, 12), seed=3, color="enva_plywood")
    p += wooden_crate((2.4, 2.4, 2.2), loc=(3.6, -0.4, 0), rot=(0, 0, -20), seed=4)
    p += wooden_crate((2.0, 2.0, 2.0), loc=(-0.2, 0.0, 6.0), rot=(0, 0, -8), seed=5, color="enva_plank_dark")
    p += drum((-3.0, 1.0, 0), color="enva_cont_green")
    tp = sheet(3.6, 3.0, nx=8, ny=8, thickness=0.03, color="enva_tarp_green", shape=lambda u, v: (0, 0.6 * v * v, 0.2 * math.sin(u * 6)))
    K.move(tp, rot=(0, 0, 12), loc=(0.4, -1.3, 6.0))
    p.append(tp)
    p.append(nob(tube([(-1.6, -1.6, 3.0), (-1.7, -1.7, 1.5), (-1.5, -1.6, 0.05)], radius=0.05, color="enva_rope", segs=4, smooth=2)))
    ex(p, "Crate_Stack", "Stack of four plank crates with a drum and a tarp, ~8 x 4.5 x 8 studs.")


def barrel_drum():
    p = drum(color="enva_cont_blue")
    p.append(bx((0.05, 0.9, 0.7), loc=(0.97, 0, 1.6), color="enva_sign_white", b=0))
    ex(p, "Barrel_Drum", "55-gallon steel drum, 1.9 x 1.9 x 2.9 studs, rusted blue paint.")


def barrel_cluster():
    p = []
    p += drum((0, 0, 0), "enva_cont_blue")
    p += drum((2.0, 0.3, 0), "enva_cab_red")
    p += drum((1.0, 1.8, 0), "enva_cont_green")
    p += drum((0, 0, 0), "enva_cab_cream", rot=(90, 0, 25))
    xf(p[-4:], loc=(-1.0, -2.2, 0.95))
    p += drum((0.9, 0.6, 2.95), "rust", lid=True, rot=(0, 0, 0))
    p.append(ash_drift((0.5, -1.0, 0), (3.5, 2.0, 0.3), seed=8))
    ex(p, "Barrel_Cluster", "Cluster of five drums, one lying on its side, ~6 x 6 x 6 studs.")


def barrel_burn():
    p = drum(color="rust_dark", lid=False)
    rnd = random.Random(9)
    for i in range(10):
        a = math.radians(i * 36 + 10)
        z = 0.5 + (i % 3) * 0.35
        p.append(nob(cyl(0.12, 0.08, loc=(math.cos(a) * 0.97, math.sin(a) * 0.97, z), rot=(0, 90, i * 36 + 10), color="glow_ember", segs=8)))
    for i in range(5):
        p.append(nob(ico(0.35, loc=(rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), 2.75 + rnd.uniform(0, 0.15)), color="glow_ember", subdiv=1, scale=(1, 1, 0.5))))
    for i in range(6):
        a = math.radians(i * 60 + 20)
        p.append(nob(cone(0.32, 1.2 + (i % 2) * 0.6, loc=(math.cos(a) * 0.35, math.sin(a) * 0.35, 3.3 + (i % 2) * 0.3),
                          rot=(math.cos(a) * 10, math.sin(a) * 10, 0), color="glow_fire", segs=6)))
    for i in range(3):
        p.append(bx((0.25, 1.6, 0.25), loc=(rnd.uniform(-0.3, 0.3), 0, 2.85), rot=(0, rnd.uniform(-30, 30), i * 60), color="charcoal", b=0.02))
    p.append(bx((0.7, 0.7, 0.2), loc=(1.4, 0.6, 0.1), rot=(0, 0, 20), color="charcoal", b=0.03))
    ex(p, "Barrel_Burn", "Burn barrel with glowing vent holes and flames, 2 x 2 x 4.5 studs.",
       roblox="Anchored. _Glow1 = embers/holes (Neon), _Glow2 = flames (Neon) + PointLight + Fire emitter.")


# ---------------------------------------------------------------------------------------------------
def fence_scrap():
    p = []
    rnd = random.Random(110)
    for x in (-5.8, 0.0, 5.8):
        p.append(cy(0.22, 7.6, loc=(x, 0.3, 3.8), color="enva_galv_rusty", segs=8, bev=False))
        p.append(nob(cone(0.3, 0.5, loc=(x, 0.3, 7.8), color="enva_galv_rusty", segs=8)))
    for z in (1.2, 6.2):
        p.append(cy(0.1, 12.0, loc=(0, 0.3, z), rot=(0, 90, 0), color="enva_galv_rusty", segs=6, bev=False))
    p += scrap_panel("corr", 3.2, 6.0, -4.2, 3.6, seed=1)
    p += scrap_panel("cardoor", 3.4, 3.6, -1.2, 3.4, y=-0.05, seed=2)
    p += scrap_panel("corr", 2.8, 5.4, 1.6, 3.4, y=0.02, seed=3, tilt=2)
    p += scrap_panel("sign", 2.6, 2.6, 4.4, 4.2, y=-0.05, seed=4, tilt=-6)
    p += scrap_panel("planks", 2.6, 3.6, 4.4, 1.6, y=0.0, seed=5)
    for i in range(14):                                                 # barbed wire coil on top
        a = i / 14
        p.append(nob(torus(0.35, 0.025, loc=(-5.8 + a * 11.6, 0.3, 7.6), rot=(0, 80, 0), color="steel_dark", seg=8, seg2=3)))
    p.append(nob(tube([(-5.8, 0.3, 7.6), (5.8, 0.3, 7.6)], radius=0.025, color="steel_dark", segs=3)))
    ex(p, "Fence_Scrap", "Scrap fence section 12 studs long, 8 tall: pipe posts, corrugated sheets, a car door, a blank "
       "sign, barbed wire.", roblox="Anchored. Tile every 11.6 studs (posts overlap).")


def fence_pallet():
    p = []
    rnd = random.Random(111)
    for x in (-5.9, 0.0, 5.9):
        p.append(bx((0.45, 0.45, 5.6), loc=(x, 0.0, 2.8), rot=(rnd.uniform(-2, 2), rnd.uniform(-2, 2), 0), color="enva_plank_dark", b=0.04))
    for k, xc in enumerate((-2.95, 2.95)):
        pal = []
        for i in range(7):
            pal.append(bx((0.75, 0.12, 5.2 if k == 0 else 4.4), loc=(-2.4 + i * 0.8, -0.3, 0), color="enva_plank" if (i + k) % 3 else "driftwood", b=0.02))
        for z in (-2.0, 0.0, 2.0):
            pal.append(bx((5.6, 0.5, 0.45), loc=(0, -0.05, z * (1 if k == 0 else 0.8)), color="enva_plank_dark", b=0.03))
        xf(pal, rot=(0, rnd.uniform(-2, 2), 0), loc=(xc, 0, 2.9 if k == 0 else 2.6))
        p += pal
    for (x, z) in ((-5.9, 1.2), (-5.9, 4.6), (0.0, 1.2), (0.0, 4.3), (5.9, 1.2), (5.9, 4.0)):
        p.append(nob(torus(0.35, 0.05, loc=(x, -0.05, z), rot=(0, 0, 0), color="enva_rope", seg=10, seg2=3, scale=(1, 1.2, 0.5))))
    ex(p, "Fence_Pallet", "Fence of two shipping pallets lashed between posts, 12 studs long, 5.6 tall.",
       roblox="Anchored. Tile every 11.8 studs.")


def lamp_post_pipe():
    p = []
    p.append(revolve([(1.2, 0.0), (1.75, 0.05), (1.75, 1.0), (1.2, 1.05)], "rubber", segs=18))       # tyre base
    p.append(nob(cyl(1.25, 0.95, loc=(0, 0, 0.5), color="enva_concrete_old", segs=16)))
    p.append(cy(0.2, 12.0, loc=(0, 0, 6.0), color="enva_galv_rusty", segs=10, bev=False))
    p.append(nob(tube([(0, 0, 11.4), (0.2, 0, 12.1), (1.2, 0, 12.4), (2.4, 0, 12.0)], radius=0.11, color="enva_galv_rusty", segs=6, smooth=3)))
    p.append(nob(tube([(0, 0, 9.6), (1.4, 0, 11.4)], radius=0.06, color="enva_galv_rusty", segs=5)))
    p += chain((2.4, 0, 12.0), (2.4, 0, 10.9), sag=0.0, r=0.06, links=5, color="steel_dark")
    # caged jar lantern: glowing glass + iron cage + cap
    lz = 9.9
    p.append(nob(lathe([(0, lz - 0.55), (0.42, lz - 0.5), (0.45, lz + 0.35), (0.3, lz + 0.5), (0, lz + 0.5)], loc=(2.4, 0, 0), color="glow_lantern", segs=12)))
    for k in range(6):
        a = math.radians(60 * k)
        p.append(bx((0.05, 0.05, 1.2), loc=(2.4 + math.cos(a) * 0.5, math.sin(a) * 0.5, lz), color="iron", b=0))
    for zz in (lz - 0.6, lz + 0.55):
        p.append(nob(torus(0.5, 0.04, loc=(2.4, 0, zz), color="iron", seg=12, seg2=3)))
    p.append(nob(cone(0.62, 0.4, loc=(2.4, 0, lz + 0.8), color="iron", segs=12)))
    p.append(nob(torus(0.12, 0.03, loc=(2.4, 0, lz + 1.05), rot=(90, 0, 0), color="iron", seg=8, seg2=3)))
    for i in range(3):
        p.append(hanging_strip((0.22, 0, 7.5 + i * 0.3), 1.2 + i * 0.3, 0.16, ["enva_cloth_red", "cloth_white", "enva_canvas"][i], seed=i + 30))
    p.append(nob(torus(0.24, 0.05, loc=(0, 0, 7.6), color="enva_rope", seg=10, seg2=3)))
    ex(p, "Lamp_Post_Pipe", "Kindle street lamp: scaffold pipe in a concrete-filled tyre, hooked arm with a caged jar "
       "lantern (lit). 4.4 x 3.5 x 13 studs.", roblox="Anchored. _Glow = lantern glass (Neon) + PointLight range 24.")


def lamp_post_traffic():
    p = []
    p.append(nob(cyl(0.9, 0.4, loc=(0, 0, 0.2), color="enva_concrete_old", segs=12)))
    p.append(cy(0.25, 14.0, loc=(0, 0, 7.2), color="enva_trailer_grey", segs=10, bev=False))
    p.append(cy(0.18, 4.6, loc=(2.2, 0, 13.6), rot=(0, 90, 0), color="enva_trailer_grey", segs=8, bev=False))
    hx = 4.2
    p.append(bx((1.5, 1.2, 4.0), loc=(hx, 0, 11.6), color="enva_cab_black", b=0.08))          # old signal head
    for i, z in enumerate((12.85, 11.6, 10.35)):
        p.append(nob(cyl(0.48, 0.12, loc=(hx, -0.62, z), rot=(90, 0, 0), color=("glow_lantern" if i == 1 else "soot"), segs=16)))
        p.append(nob(cyl(0.55, 0.06, loc=(hx, -0.58, z), rot=(90, 0, 0), color="enva_cab_black", segs=16)))
        vis = bx((1.2, 0.8, 0.08), loc=(0, -0.4, 0), color="enva_cab_black", b=0)
        K.move(vis, rot=(-20, 0, 0), loc=(hx, -0.65, z + 0.55))
        p.append(vis)
    p.append(bx((0.4, 0.4, 0.6), loc=(hx, 0, 13.85), color="enva_trailer_grey", b=0.04))
    p += chain((0, 0, 14.0), (0, -0.3, 10.0), sag=0.1, r=0.05, links=10, color="steel_dark")
    p.append(bx((2.0, 0.1, 1.2), loc=(0, -0.3, 8.0), rot=(0, 0, 0), color="enva_sign_white", b=0.02))
    p.append(bx((1.8, 0.06, 1.0), loc=(0, -0.36, 8.0), color="enva_sign_blue", b=0))
    for i in range(3):
        p.append(hanging_strip((hx + (i - 1) * 0.5, 0.6, 9.6), 1.0 + i * 0.4, 0.15, ["enva_cloth_red", "enva_canvas", "cloth_white"][i], seed=i + 40))
    ex(p, "Lamp_Post_Traffic", "Kindle lamp made from an old traffic-signal mast: the middle lens holds a burning lamp. "
       "6 x 2 x 14.5 studs.", roblox="Anchored. _Glow = lit lens (Neon) + SpotLight pointing -Y/down.")


# =====================================================================================================
# STAR SHOP  (the Collector's container shop beside the Lantern)
# =====================================================================================================
def bottle_caps(n, x0, x1, z0, z1, y, seed=0):
    rnd = random.Random(seed)
    cols = ["enva_cab_red", "enva_brass_old", "steel_light", "enva_cab_blue", "enva_sign_yellow"]
    return [nob(cyl(0.13, 0.05, loc=(rnd.uniform(x0, x1), y, rnd.uniform(z0, z1)), rot=(90, 0, rnd.uniform(0, 90)),
                    color=rnd.choice(cols), segs=8)) for _ in range(n)]


def jar(loc, h=0.8, r=0.3, color="glass_amber", lid="enva_brass_old"):
    x, y, z = loc
    return [nob(lathe([(0, 0), (r, 0.02), (r, h * 0.8), (r * 0.7, h * 0.9), (r * 0.7, h), (0, h)], loc=(x, y, z), color=color, segs=10)),
            nob(cyl(r * 0.75, 0.1, loc=(x, y, z + h + 0.04), color=lid, segs=10))]


def star_shop():
    rnd = random.Random(120)
    p = []
    c = container(20.0, "enva_cont_blue", seed=120, open_side=-1, ash=False, pitch=1.1)
    xf(c, rot=(0, 0, 90))
    p += c
    # half-raised roll shutter
    sh = corrugated(1.6, 19.0, "enva_galv", pitch=0.4, depth=0.08, thick=0.04)
    K.move(sh, rot=(0, 90, 0), loc=(0, -4.15, 7.0))
    p.append(sh)
    p.append(cy(0.45, 19.2, loc=(0, -4.0, 7.95), rot=(0, 90, 0), color="enva_galv_rusty", segs=12, bev=False))
    for x in (-9.3, 9.3):
        p.append(bx((0.35, 0.3, 7.6), loc=(x, -4.05, 4.2), color="steel_dark", b=0.03))
    # counter on drums and crates, bottle-cap facing
    p.append(bx((16.0, 1.6, 0.3), loc=(0, -5.0, 3.55), color="enva_plank", b=0.04))
    p += drum((-6.5, -5.0, 0), "enva_cont_green", h=3.4)
    p += drum((6.5, -5.0, 0), "enva_cab_red", h=3.4)
    p += wooden_crate((3.0, 1.4, 3.4), loc=(0, -5.0, 0), seed=121)
    for x0 in (-5.4, 1.6):
        p.append(bx((3.8, 0.1, 3.0), loc=(x0 + 1.9, -5.75, 1.75), color="enva_galv_rusty", b=0.02))
    p += bottle_caps(40, -5.3, 5.3, 0.8, 3.1, -5.84, seed=1)
    # interior shelves with jars, bottles, boxes
    for z in (2.2, 4.0, 5.8):
        p.append(bx((17.5, 1.3, 0.15), loc=(0, 3.0, z), color="enva_plank_dark", b=0.02))
        for x in range(-8, 9, 4):
            p.append(bx((0.1, 1.0, 0.5), loc=(x, 3.3, z - 0.3), rot=(45, 0, 0), color="iron", b=0))
        x = -8.4
        while x < 8.4:
            r = rnd.random()
            if r < 0.45:
                p += jar((x, 3.0, z + 0.08), h=rnd.uniform(0.6, 1.1), r=rnd.uniform(0.22, 0.34),
                         color=rnd.choice(["glass_amber", "glass_green", "glass", "crystal"]))
                x += 0.8
            elif r < 0.75:
                p.append(bx((rnd.uniform(0.7, 1.3), 0.9, rnd.uniform(0.5, 1.2)), loc=(x + 0.4, 3.0, z + 0.5), rot=(0, 0, rnd.uniform(-8, 8)),
                            color=rnd.choice(["enva_plywood", "paper", "enva_canvas", "enva_sign_red"]), b=0.02))
                x += 1.3
            else:
                p.append(nob(lathe([(0, 0), (0.16, 0.02), (0.16, 0.6), (0.06, 0.8), (0.06, 1.0), (0, 1.0)], loc=(x, 3.1, z + 0.08),
                                   color=rnd.choice(["glass_green", "glass_amber"]), segs=8)))
                x += 0.5
    # the Fallen Shelf: velvet-draped plinth with a bell jar (one constellation a day)
    p.append(bx((1.8, 1.6, 2.2), loc=(7.5, -2.0, 1.1), color="enva_plank_dark", b=0.04))
    p.append(xf([sheet(2.2, 1.2, nx=6, ny=4, thickness=0.03, color="cloth_purple", shape=lambda u, v: (0, 0.3 * v, 0))], loc=(7.5, -2.9, 2.3))[0])
    p.append(bx((2.0, 1.8, 0.08), loc=(7.5, -2.0, 2.24), color="cloth_purple", b=0.01))
    p.append(nob(lathe([(0.0, 2.3), (0.6, 2.3), (0.6, 2.45), (0.0, 2.45)], loc=(7.5, -2.0, 0), color="enva_brass_old", segs=16)))
    p.append(nob(lathe([(0.52, 2.45), (0.52, 3.3), (0.42, 3.6), (0.2, 3.72), (0.0, 3.74)], loc=(7.5, -2.0, 0), color="glass", segs=16)))
    p.append(nob(sphere(0.22, loc=(7.5, -2.0, 2.8), color="enva_brass_old", segs=10, rings=6)))
    p.append(nob(torus(0.34, 0.025, loc=(7.5, -2.0, 2.8), rot=(60, 0, 20), color="enva_brass_old", seg=16, seg2=3)))
    # awning on pipe poles
    for x in (-8.5, 8.5):
        p.append(cy(0.15, 7.6, loc=(x, -9.2, 3.8), color="enva_galv_rusty", segs=8, bev=False))
    k = 0
    x = -10.0
    while x < 10.0:
        sw = rnd.uniform(2.4, 3.2)
        s2 = corrugated(sw + 0.2, 5.8, rnd.choice(SCRAP_CORR), pitch=0.75, depth=0.12, thick=0.04)
        K.move(s2, rot=(-90, 0, 0))
        K.move(s2, rot=(-13, 0, 0), loc=(x + sw / 2, -6.7, 8.1 + 0.03 * (k % 2)))
        p.append(s2)
        x += sw
        k += 1
    p.append(bx((19.6, 0.3, 0.4), loc=(0, -9.3, 7.45), color="enva_plank_dark", b=0.03))
    for x in (-5.0, 5.0):
        p.append(nob(tube([(x, -9.2, 7.3), (x, -9.2, 6.4)], radius=0.02, color="steel_dark", segs=3)))
        p.append(nob(lathe([(0, 5.6), (0.32, 5.7), (0.38, 6.1), (0.3, 6.35), (0, 6.4)], loc=(x, -9.2, 0), color="glow_lantern", segs=10)))
        p.append(nob(cone(0.42, 0.3, loc=(x, -9.2, 6.5), color="iron", segs=10)))
        for zz in (5.7, 6.3):
            p.append(nob(torus(0.38, 0.03, loc=(x, -9.2, zz), color="iron", seg=10, seg2=3)))
    # tin star sign on the roof, studded with bottle caps
    st = slab(star_outline(3.0, 1.25), thickness=0.25, color="enva_brass_old", name="shopstar")
    K.move(st, rot=(90, 0, 0), loc=(0, -2.5, 12.6))
    p.append(st)
    st2 = slab(star_outline(2.6, 1.05), thickness=0.12, color="enva_sign_yellow", name="shopstar2")
    K.move(st2, rot=(90, 0, 0), loc=(0, -2.7, 12.6))
    p.append(st2)
    for k in range(10):
        a = math.radians(90 + 36 * k)
        r = 2.4 if k % 2 == 0 else 1.0
        p.append(nob(cyl(0.15, 0.06, loc=(math.cos(a) * r, -2.8, 12.6 + math.sin(a) * r), rot=(90, 0, 0), color="enva_cab_red", segs=8)))
    for x in (-1.0, 1.0):
        p.append(bx((0.25, 0.25, 3.0), loc=(x, -2.3, 10.0), color="iron", b=0.02))
    p.append(bx((2.6, 0.25, 0.25), loc=(0, -2.3, 9.4), color="iron", b=0.02))
    # rooftop clutter + ladder
    p += wooden_crate((2.0, 2.0, 1.8), loc=(-6.0, 1.0, 8.5), rot=(0, 0, 15), seed=122)
    p += drum((-3.5, 2.0, 8.5), "enva_cont_green", h=2.6)
    lad = []
    for sx in (-0.5, 0.5):
        lad.append(bx((0.14, 0.18, 9.6), loc=(sx, 0, 4.8), color="enva_galv_rusty", b=0.02))
    for i in range(9):
        lad.append(cy(0.05, 1.0, loc=(0, 0, 0.8 + i * 1.0), rot=(0, 90, 0), color="enva_galv_rusty", segs=5, bev=False))
    p += xf(lad, rot=(0, 0, 90), loc=(10.6, 0.5, 0))
    p.append(ash_drift((3.0, 0.0, 8.55), (5.0, 4.0, 0.3), seed=123))
    ex(p, "Star_Shop", "The Collector's Star Shop: a 20 ft container opened along its front, counter faced with "
       "bottle caps, jar shelves, the Fallen Shelf bell jar, awning with two lit lanterns, tin star sign. "
       "~21 x 15 x 15.6 studs.", roblox="Anchored. _Glow = awning lanterns (Neon + PointLight). Counter at z=3.7 faces -Y.")


# =====================================================================================================
# OZZIE'S FORGE
# =====================================================================================================
def ibeam(x, y, z0, z1, color="enva_frame", w=0.7):
    h = z1 - z0
    return [bx((w, 0.12, h), loc=(x, y - w / 2 + 0.06, z0 + h / 2), color=color, b=0.01),
            bx((w, 0.12, h), loc=(x, y + w / 2 - 0.06, z0 + h / 2), color=color, b=0.01),
            bx((0.1, w, h), loc=(x, y, z0 + h / 2), color=color, b=0.01)]


def ozzie_forge():
    rnd = random.Random(130)
    p = []
    p.append(bx((25.0, 18.0, 0.4), loc=(0, 0.5, 0.2), color="enva_concrete_old", b=0.05))
    yb, yf = 8.8, -7.6
    for x in (-11.8, 0.0, 11.8):
        p += ibeam(x, yf, 0.4, 11.2)
        p += ibeam(x, yb - 0.4, 0.4, 13.4)
    a = math.atan2(13.4 - 11.2, yb - 0.4 - yf)
    for x in (-11.8, 0.0, 11.8):
        p.append(bx((0.5, (yb - yf) / math.cos(a) + 1.6, 0.6), loc=(x, (yb + yf) / 2 - 0.2, 12.55), rot=(math.degrees(a), 0, 0), color="enva_frame", b=0.03))
    for i in range(5):
        yy = yf - 0.5 + i * (yb - yf + 0.6) / 4
        zz = 11.2 + (yy - yf) * math.tan(a) + 0.95
        p.append(bx((25.4, 0.3, 0.3), loc=(0, yy, zz), color="enva_frame", b=0.02))
    x = -12.8
    k = 0
    while x < 12.8:
        sw = rnd.uniform(2.4, 3.2)
        s2 = corrugated(sw + 0.2, (yb - yf) / math.cos(a) + 2.0, rnd.choice(SCRAP_CORR), pitch=0.75, depth=0.12, thick=0.04)
        K.move(s2, rot=(-90, 0, 0))
        K.move(s2, rot=(math.degrees(a), 0, 0), loc=(x + sw / 2, (yb + yf) / 2 - 0.2, 12.45 + 0.85 + 0.03 * (k % 2)))
        if not (-6.4 < x + sw / 2 < -3.6):
            p.append(s2)
        else:
            K.delete(s2)
        x += sw
        k += 1
    # back wall: brick lower course + scrap above
    p.append(bx((24.0, 0.8, 5.0), loc=(0, yb, 2.9), color="enva_brick_dark", b=0.04))
    p.append(tiles(24.0, 4.8, 1.6, 0.6, "enva_brick", loc=(0, yb - 0.4, 2.9), stagger=True, depth=0.08, gap=0.08, missing=0.05, seed=3))
    upper = scrap_wall(24.0, 7.6, seed=131, frame="enva_frame")
    xf(upper, loc=(0, yb, 5.3))
    p += upper
    side = scrap_wall(17.0, 6.0, seed=132)
    xf(side, rot=(0, 0, -90), loc=(-12.3, 0.6, 0.4))
    p += side
    # hearth + hood + chimney
    hx, hy = -5.0, 5.6
    p.append(bx((6.4, 4.6, 3.2), loc=(hx, hy, 2.0), color="enva_brick_dark", b=0.05))
    p.append(tiles(6.4, 3.0, 1.6, 0.6, "enva_brick", loc=(hx, hy - 2.3, 2.0), stagger=True, depth=0.08, gap=0.08, seed=4))
    p.append(bx((3.4, 2.6, 0.5), loc=(hx, hy - 0.2, 3.65), color="iron", b=0.05))
    p.append(bx((2.8, 2.0, 0.2), loc=(hx, hy - 0.2, 3.85), color="charcoal", b=0.02))
    for i in range(9):
        p.append(nob(ico(rnd.uniform(0.25, 0.42), loc=(hx + rnd.uniform(-1.1, 1.1), hy - 0.2 + rnd.uniform(-0.7, 0.7), 4.0), color="glow_ember", subdiv=1, scale=(1, 1, 0.55))))
    for i in range(4):
        p.append(nob(cone(0.3, rnd.uniform(0.7, 1.3), loc=(hx + rnd.uniform(-0.8, 0.8), hy - 0.2 + rnd.uniform(-0.4, 0.4), 4.6), color="glow_fire", segs=6)))
    p.append(box((5.4, 4.2, 2.6), loc=(hx, hy + 0.2, 7.6), color="enva_galv_rusty", bevel=0.05, segments=1, taper=(0.35, 0.4)))
    for xx in (hx - 2.5, hx + 2.5):
        for yy in (hy - 1.8, hy + 1.8):
            p.append(cy(0.08, 3.3, loc=(xx, yy, 4.95), color="iron", segs=5, bev=False))
    p.append(cy(0.75, 6.0, loc=(hx, hy + 0.2, 11.8), color="enva_galv_rusty", segs=12, bev=False))
    p.append(bx((2.8, 2.8, 19.0), loc=(hx, yb + 1.6, 9.5), color="enva_brick_dark", b=0.05))
    p.append(tiles(2.8, 18.0, 1.4, 0.6, "enva_brick", loc=(hx, yb + 0.2, 9.5), stagger=True, depth=0.07, gap=0.08, missing=0.04, seed=5))
    p.append(nob(tube([(hx, hy + 0.2, 14.6), (hx, hy + 0.5, 15.4), (hx, yb + 0.6, 15.6)], radius=0.7, color="enva_galv_rusty", segs=12, smooth=2)))
    p.append(bx((3.3, 3.3, 0.5), loc=(hx, yb + 1.6, 19.2), color="enva_concrete_old", b=0.05))
    p.append(cy(0.6, 2.4, loc=(hx, yb + 1.6, 20.6), color="rust", segs=10, bev=False))
    p.append(nob(cone(1.0, 0.6, loc=(hx, yb + 1.6, 22.3), color="rust", segs=10)))
    for k in range(3):
        a2 = math.radians(120 * k)
        p.append(cy(0.05, 0.6, loc=(hx + math.cos(a2) * 0.55, yb + 1.6 + math.sin(a2) * 0.55, 21.95), color="rust", segs=4, bev=False))
    # bellows beside the hearth
    bl = [bx((1.6, 2.6, 0.15), loc=(0, 0, 0.6), color="enva_plank_dark", b=0.02),
          bx((1.6, 2.6, 0.15), loc=(0, 0, -0.6), rot=(8, 0, 0), color="enva_plank_dark", b=0.02)]
    for i in range(4):
        bl.append(bx((1.5, 2.3 - i * 0.2, 0.22), loc=(0, -0.1 * i, 0.4 - i * 0.27), color="leather_dark", b=0.06))
    bl.append(cy(0.12, 1.6, loc=(0, -1.9, 0), rot=(90, 0, 0), color="brass", segs=8, bev=False))
    bl.append(bx((0.15, 1.8, 0.15), loc=(0, 1.9, 0.75), rot=(-10, 0, 0), color="enva_plank_dark", b=0.02))
    p += xf(bl, rot=(0, 0, 90), loc=(hx + 4.6, hy - 0.2, 3.0))
    p.append(bx((1.4, 1.4, 2.2), loc=(hx + 4.6, hy - 0.2, 1.5), color="enva_plank", b=0.04))
    # tool rack on the back wall
    p.append(bx((8.0, 0.25, 0.25), loc=(4.5, yb - 0.6, 6.8), color="iron", b=0.02))
    for i in range(9):
        tx = 1.0 + i * 0.85
        if i % 3 == 0:
            p.append(nob(tube([(tx, yb - 0.7, 6.8), (tx + 0.05, yb - 0.75, 5.4), (tx - 0.1, yb - 0.7, 4.4)], radius=0.05, color="iron", segs=4)))
            p.append(nob(tube([(tx + 0.15, yb - 0.7, 6.8), (tx + 0.2, yb - 0.75, 5.4), (tx + 0.35, yb - 0.7, 4.4)], radius=0.05, color="iron", segs=4)))
        elif i % 3 == 1:
            p.append(cy(0.07, 1.8, loc=(tx, yb - 0.75, 5.9), color="wood_dark", segs=6, bev=False))
            p.append(bx((0.7, 0.3, 0.3), loc=(tx, yb - 0.75, 5.0), color="iron", b=0.03))
        else:
            p.append(bx((0.12, 0.06, 1.6), loc=(tx, yb - 0.7, 5.8), color="steel", b=0))
    # gas cylinders chained to the front-right post, scrap pile, coal heap
    for i, col in enumerate(("enva_cab_red", "enva_cab_black")):
        cx_ = 11.0 - i * 1.1
        p.append(nob(lathe([(0, 0.4), (0.48, 0.45), (0.5, 4.2), (0.35, 4.7), (0.15, 4.9), (0, 4.9)], loc=(cx_, yf + 1.2, 0), color=col, segs=12)))
        p.append(cy(0.12, 0.4, loc=(cx_, yf + 1.2, 5.1), color="brass", segs=6, bev=False))
    p += chain((11.8, yf + 0.5, 3.0), (9.6, yf + 1.4, 3.1), sag=0.2, r=0.05, color="steel_dark")
    p.append(ash_drift((-9.0, 3.0, 0.4), (4.0, 3.2, 1.3), seed=134, color="charcoal"))
    for i in range(6):
        p.append(cy(0.08, rnd.uniform(3, 6), loc=(-9.5 + rnd.uniform(-1, 1), -3.5 + rnd.uniform(-1, 1), 0.7),
                    rot=(rnd.uniform(70, 90), 0, rnd.uniform(0, 180)), color="rust_dark", segs=5, bev=False))
    p.append(nob(lathe([(1.12, -0.35), (1.15, 0.35), (0.4, 0.2), (0.0, 0.2)], loc=(-8.5, -5.0, 1.2), rot=(70, 0, 30), color="rust", segs=16)))
    # hanging anvil-shaped sign plate at the front beam
    sg = slab([(-1.6, 0.0), (1.4, 0.0), (1.6, 0.5), (0.8, 0.5), (0.5, 0.9), (0.5, 1.3), (1.9, 1.5), (2.2, 1.9), (-1.0, 1.9),
               (-2.4, 1.7), (-0.6, 1.3), (-0.6, 0.9), (-1.0, 0.5), (-1.6, 0.5)], thickness=0.12, color="iron", name="anvilsign")
    K.move(sg, rot=(90, 0, 0), loc=(4.5, yf - 0.3, 8.0))
    p.append(sg)
    for x in (3.3, 5.7):
        p += chain((x, yf - 0.3, 11.1), (x, yf - 0.3, 9.95), sag=0.0, r=0.04, links=4, color="steel_dark")
    ex(p, "Ozzie_Forge", "Two-Hands Ozzie's Forge: open steel-frame shed 25 x 18 studs, brick hearth with glowing coals, "
       "sheet hood into a brick chimney (top at z=22.6), bellows, tool rack, gas bottles, anvil-shaped sign. "
       "Place Forge_Anvil, Forge_Quench_Trough and Forge_Workbench inside.",
       roblox="Anchored. _Glow1 = coals (Neon, ember), _Glow2 = flames (Neon) + Fire/PointLight at the hearth.")


def forge_anvil():
    p = []
    p.append(nob(lathe([(1.25, 0.0), (1.05, 0.25), (0.95, 0.6), (0.95, 2.2), (0.98, 2.45), (0.0, 2.45)], color="bark_dark", segs=16)))
    p.append(nob(cyl(0.93, 0.04, loc=(0, 0, 2.46), color="wood_light", segs=16)))
    for z in (0.8, 2.0):
        p.append(nob(torus(0.97, 0.05, loc=(0, 0, z), color="iron", seg=16, seg2=3)))
    a = []
    a.append(box((1.7, 1.15, 0.45), loc=(0, 0, 0.225), color="gunmetal", bevel=0.06, segments=1, taper=(0.72, 0.72)))
    a.append(box((0.95, 0.62, 0.55), loc=(0, 0, 0.7), color="gunmetal", bevel=0.05, segments=1, taper=(1.25, 1.2)))
    a.append(box((2.3, 0.88, 0.5), loc=(0.15, 0, 1.22), color="gunmetal", bevel=0.06, segments=2))
    a.append(bx((2.2, 0.8, 0.05), loc=(0.15, 0, 1.49), color="steel_light", b=0.01))
    a.append(box((0.55, 0.72, 0.38), loc=(1.5, 0, 1.28), color="gunmetal", bevel=0.05, segments=1))
    horn = cone(0.42, 1.35, color="gunmetal", segs=12)
    K.move(horn, rot=(0, -90, 0), loc=(-1.0 - 0.67, 0, 1.24))
    subdivide(horn, cuts=1)
    a.append(nob(horn))
    a.append(bx((0.2, 0.2, 0.06), loc=(1.25, 0, 1.5), color="soot", b=0))
    a.append(nob(cyl(0.06, 0.06, loc=(0.85, 0, 1.5), color="soot", segs=6)))
    p += xf(a, loc=(0, 0, 2.5))
    hm = [cy(0.07, 1.4, loc=(0, 0, 0), rot=(0, 90, 0), color="wood_dark", segs=6, bev=False),
          bx((0.3, 0.3, 0.55), loc=(0.75, 0, 0), color="iron", b=0.03)]
    p += xf(hm, rot=(0, 0, 25), loc=(0.2, 0.1, 4.1))
    tg = [nob(tube([(0, 0, 0), (0.1, 0, 1.6), (0.18, 0, 2.2)], radius=0.05, color="iron", segs=4)),
          nob(tube([(0.2, 0, 0), (0.15, 0, 1.6), (0.05, 0, 2.2)], radius=0.05, color="iron", segs=4))]
    p += xf(tg, rot=(0, -12, 0), loc=(1.05, -0.4, 0.05))
    ex(p, "Forge_Anvil", "Ozzie's anvil (horn toward -X) on a banded stump, hammer on the face, tongs leaning. "
       "~3.6 x 2.5 x 4.1 studs; working face at z=4.0.")


def forge_quench_trough():
    p = []
    R, L = 1.0, 2.9
    prof = [(math.cos(math.radians(a)) * R, math.sin(math.radians(a)) * R) for a in range(180, 361, 15)]
    prof += [(math.cos(math.radians(a)) * (R - 0.07), math.sin(math.radians(a)) * (R - 0.07)) for a in range(360, 179, -15)]
    zc = 2.4
    for i, col in enumerate(("enva_cont_blue", "rust")):
        x0 = -L + i * L
        p.append(nob(sweep(prof, [(x0, 0, zc), (x0 + L, 0, zc)], col, name="halfdrum")))
        for k in range(2):
            p.append(nob(sweep([(u * 1.03, v * 1.03) for (u, v) in prof[:13]] + [(u * 1.0, v * 1.0) for (u, v) in reversed(prof[:13])],
                               [(x0 + 0.95 + k * 1.0, 0, zc), (x0 + 1.05 + k * 1.0, 0, zc)], col, name="rib")))
    for x in (-L, L):
        cap = slab([(math.cos(math.radians(a)) * R, math.sin(math.radians(a)) * R) for a in range(180, 361, 15)], thickness=0.08, color="rust_dark")
        K.move(cap, rot=(90, 0, 90), loc=(x, 0, zc))
        p.append(nob(cap))
    d = 0.25
    hw = math.sqrt(R * R - d * d) - 0.08
    p.append(bx((2 * L - 0.1, 2 * hw, 0.05), loc=(0, 0, zc - d), color="water_dark", b=0))
    for x in (-L + 0.3, L - 0.3):
        for y in (-0.95, 0.95):
            p.append(bx((0.18, 0.18, zc - 0.3), loc=(x, y, (zc - 0.3) / 2), color="iron", b=0.02))
        p.append(bx((0.15, 2.1, 0.15), loc=(x, 0, 0.6), color="iron", b=0.02))
        p.append(bx((0.2, 2.2, 0.2), loc=(x, 0, zc - 0.75), color="iron", b=0.02))
    p.append(bx((2 * L - 0.4, 0.15, 0.15), loc=(0, 0.95, 0.6), color="iron", b=0.02))
    tg = [nob(tube([(0, 0, 0), (0.0, 0.05, -1.4), (0.0, 0.25, -1.9)], radius=0.05, color="iron", segs=4)),
          nob(tube([(0.12, 0, 0), (0.12, -0.05, -1.4), (0.12, -0.25, -1.9)], radius=0.05, color="iron", segs=4))]
    p += xf(tg, rot=(0, 0, 0), loc=(1.0, -1.02, zc + 0.15))
    p.append(nob(tube([(1.0, -1.02, zc + 0.15), (1.06, -0.9, zc + 0.3), (1.06, -0.7, zc + 0.1)], radius=0.05, color="iron", segs=4)))
    p.append(bx((1.2, 0.2, 0.06), loc=(-1.5, 0.3, zc - d + 0.04), rot=(0, 0, 25), color="rust_dark", b=0))
    ex(p, "Forge_Quench_Trough", "Quench trough of two oil drums split lengthwise and welded on an angle-iron stand, "
       "full of black water. 6 x 2.3 x 3.4 studs.")


def forge_workbench():
    rnd = random.Random(140)
    p = []
    for i in range(5):
        p.append(bx((8.0, 0.62, 0.35), loc=(0, -1.25 + i * 0.63, 3.0), color="enva_plank_dark" if i % 2 else "enva_plank", b=0.03))
    for x in (-3.7, 3.7):
        for y in (-1.3, 1.3):
            p.append(bx((0.25, 0.25, 2.85), loc=(x, y, 1.42), color="iron", b=0.02))
        p.append(bx((0.2, 2.8, 0.2), loc=(x, 0, 0.6), color="iron", b=0.02))
    p.append(bx((7.6, 2.6, 0.12), loc=(0, 0, 0.75), color="enva_galv_rusty", b=0.02))
    p.append(bx((8.2, 0.15, 4.0), loc=(0, 1.55, 5.2), color="enva_plywood", b=0.02))
    for x in (-3.9, 3.9):
        p.append(bx((0.2, 0.2, 4.4), loc=(x, 1.5, 5.3), color="iron", b=0.02))
    # wall tools
    for i, x in enumerate((-3.0, -2.2, -1.3, -0.4, 0.6, 1.6, 2.6)):
        k = i % 4
        if k == 0:
            p.append(cy(0.07, 1.4, loc=(x, 1.4, 5.6), color="wood_dark", segs=6, bev=False))
            p.append(bx((0.6, 0.25, 0.25), loc=(x, 1.4, 6.3), color="iron", b=0.02))
        elif k == 1:
            w = slab([(-0.08, -0.9), (0.08, -0.9), (0.08, 0.5), (0.25, 0.6), (0.25, 0.95), (0.1, 0.8), (-0.1, 0.8), (-0.25, 0.95),
                      (-0.25, 0.6), (-0.08, 0.5)], thickness=0.06, color="steel", name="wrench")
            K.move(w, rot=(90, 0, 0), loc=(x, 1.42, 5.6))
            p.append(w)
        elif k == 2:
            s3 = slab([(-0.7, -0.15), (0.6, -0.25), (0.6, 0.25), (-0.7, 0.15)], thickness=0.03, color="steel_light", name="saw")
            K.move(s3, rot=(90, 0, 90), loc=(x, 1.42, 5.3))
            p.append(s3)
            p.append(bx((0.2, 0.15, 0.5), loc=(x, 1.42, 6.1), color="wood", b=0.02))
        else:
            p.append(nob(torus(0.35, 0.05, loc=(x, 1.42, 5.8), rot=(90, 0, 0), color="enva_rope", seg=10, seg2=3)))
    # bench vise with a half-made rebar blade clamped in it
    v = [bx((0.9, 1.2, 0.7), loc=(0, 0, 0.35), color="enva_cab_blue", b=0.05), bx((0.9, 0.3, 0.7), loc=(0, -0.9, 0.35), color="enva_cab_blue", b=0.05),
         cy(0.06, 1.4, loc=(0, -1.3, 0.35), rot=(90, 0, 0), color="steel", segs=6, bev=False),
         cy(0.05, 1.0, loc=(0, -1.95, 0.35), rot=(0, 90, 0), color="steel", segs=6, bev=False)]
    p += xf(v, loc=(3.2, -0.5, 3.18))
    bl = blade([(0.0, -0.18), (2.0, -0.2), (2.4, 0.0), (0.0, 0.16)], thickness=0.08, spine=0.12, color="rust_light")
    K.move(bl, rot=(90, -70, 0), loc=(3.2, -0.65, 3.9))
    p.append(bl)
    p.append(nob(tube([(3.2, -0.65, 3.9), (3.2, -0.65, 3.4)], radius=0.06, color="rust_dark", segs=5)))
    # welding mask, torch, grinder, scattered bolts
    m = [box((0.9, 0.5, 1.1), color="enva_cab_black", bevel=0.18, segments=2), bx((0.5, 0.06, 0.22), loc=(0, -0.27, 0.12), color="glass_dark", b=0.01)]
    p += xf(m, rot=(-60, 0, 20), loc=(-2.6, -0.3, 3.55))
    p.append(nob(tube([(-0.5, -0.4, 3.25), (0.3, -0.6, 3.25), (0.9, -0.5, 3.3)], radius=0.06, color="brass", segs=5)))
    p.append(nob(tube([(-0.5, -0.4, 3.25), (-1.2, 0.4, 3.2), (-1.6, 1.0, 2.5), (-1.8, 1.2, 0.8), (-1.6, 1.0, 0.0)], radius=0.05,
                      color="enva_cab_red", segs=4, smooth=2)))
    p.append(bx((1.1, 0.5, 0.5), loc=(1.2, 0.6, 3.45), rot=(0, 0, 30), color="hivis_orange", b=0.08))
    p.append(nob(cyl(0.35, 0.05, loc=(1.6, 0.35, 3.45), rot=(0, 90, 30), color="steel", segs=12)))
    for i in range(8):
        p.append(nob(cyl(0.07, 0.25, loc=(rnd.uniform(-3, 2), rnd.uniform(-1.0, 0.6), 3.2), rot=(90, 0, rnd.uniform(0, 180)), color="steel_dark", segs=6)))
    p.append(ash_drift((0, 0, 0.82), (5.0, 1.8, 0.2), seed=141, color="rust_dark"))
    ex(p, "Forge_Workbench", "Ozzie's welding bench 8 x 3 studs (top at z=3.2): vise with a half-forged rebar blade, "
       "welding mask, torch, grinder, pegboard of tools.")


# =====================================================================================================
# HALL OF CLASSES  (old stone civic building, banners of the eight open classes)
# =====================================================================================================
def emblem(kind):
    """Iron cut-out class emblem in the XZ plane (faces -Y), ~1.6 studs tall, centred at origin."""
    out = []

    def sl(pts, t=0.08, col="enva_brass_old"):
        o = slab(pts, thickness=t, color=col, name="emb")
        K.move(o, rot=(90, 0, 0))
        return o
    if kind == "shield":
        out.append(sl([(-0.6, 0.7), (0.6, 0.7), (0.6, 0.1), (0.0, -0.8), (-0.6, 0.1)]))
    elif kind == "dagger":
        out += [sl([(-0.12, -0.1), (0.12, -0.1), (0.0, 0.85)]), sl([(-0.4, -0.18), (0.4, -0.18), (0.4, -0.05), (-0.4, -0.05)]),
                sl([(-0.07, -0.7), (0.07, -0.7), (0.07, -0.18), (-0.07, -0.18)])]
    elif kind == "katana":
        pts = [(-0.08 + 0.25 * math.sin(t * 0.9), -0.8 + 1.7 * t) for t in [i / 8 for i in range(9)]]
        out.append(sl(pts + [(x + 0.13, z) for (x, z) in reversed(pts)]))
        out.append(sl([(-0.3, -0.45), (0.35, -0.45), (0.35, -0.35), (-0.3, -0.35)]))
    elif kind == "axe":
        out += [sl([(-0.06, -0.85), (0.06, -0.85), (0.06, 0.8), (-0.06, 0.8)]),
                sl([(0.05, 0.75), (0.65, 0.95), (0.75, 0.4), (0.62, 0.0), (0.05, 0.25)])]
    elif kind == "bow":
        pts = [(0.45 * math.cos(math.radians(a)) - 0.2, 0.8 * math.sin(math.radians(a))) for a in range(-90, 91, 15)]
        out.append(sl(pts + [(x - 0.12, z) for (x, z) in reversed(pts)]))
        out.append(sl([(-0.22, -0.8), (-0.18, -0.8), (-0.18, 0.8), (-0.22, 0.8)], t=0.04))
    elif kind == "gun":
        out.append(sl([(-0.7, 0.15), (0.55, 0.15), (0.55, 0.35), (-0.7, 0.35)]))
        out.append(sl([(-0.75, 0.1), (-0.2, 0.1), (-0.25, -0.15), (-0.45, -0.7), (-0.75, -0.6), (-0.6, -0.2)]))
        out.append(sl([(-0.25, 0.42), (0.0, 0.42), (0.0, 0.05), (-0.25, 0.05)]))
    elif kind == "fist":
        out.append(sl([(-0.5, -0.5), (0.5, -0.5), (0.55, 0.3), (0.35, 0.6), (-0.45, 0.6), (-0.6, 0.1)]))
        for i in range(3):
            out.append(sl([(-0.4 + i * 0.3, 0.3), (-0.38 + i * 0.3, 0.32), (-0.38 + i * 0.3, 0.6), (-0.4 + i * 0.3, 0.6)], t=0.1, col="soot"))
    elif kind == "star":
        out.append(sl(star_outline(0.8, 0.33)))
    return out


def hall_of_classes():
    rnd = random.Random(150)
    p = []
    W, Dp = 32.0, 22.0
    yf = -Dp / 2 + 2.0
    # podium + steps
    p.append(bx((W, Dp, 1.6), loc=(0, 1.0, 0.8), color="enva_cladding", b=0.05))
    for i in range(4):
        p.append(bx((14.0 - i * 0.6, 1.0, 0.4), loc=(0, yf - 5.2 + i * 0.9 + 0.5, 0.2 + i * 0.4), color="enva_concrete", b=0.03))
    p.append(bx((W, 3.2, 1.6), loc=(0, yf - 2.6, 0.8), color="enva_cladding", b=0.05))
    # walls
    H = 17.5
    p.append(bx((W, 1.2, H), loc=(0, yf, 1.6 + H / 2), color="enva_cladding", b=0.04))
    p.append(tiles(W, H - 0.2, 2.0, 1.0, "enva_cladding", loc=(0, yf - 0.6, 1.6 + H / 2), stagger=True, depth=0.1, gap=0.07,
                   missing=0.03, seed=151, chip=0.04))
    for sx in (-1, 1):
        p.append(bx((1.2, Dp - 2.0, H), loc=(sx * (W / 2 - 0.6), 2.0, 1.6 + H / 2), color="enva_cladding", b=0.04))
        for y in (-2.0, 4.0, 9.0):
            p += window_frame(3.0, 7.0, "enva_frame", depth=1.3, bar=0.3, loc=(sx * (W / 2 - 0.6), y, 9.0), rot=(0, 0, 90), mullions=1, transoms=2)
            p.append(bx((0.15, 2.4, 6.4), loc=(sx * (W / 2 - 0.65), y, 9.0), color="enva_glass_grime", b=0))
    p.append(bx((W, 1.2, H), loc=(0, Dp / 2 + 0.4, 1.6 + H / 2), color="enva_cladding", b=0.04))
    p.append(bx((W + 0.6, Dp + 0.4, 0.8), loc=(0, 1.2, 1.6 + H + 0.4), color="enva_concrete_old", b=0.06))   # roof slab
    # front openings: big door + 4 tall windows (2 boarded)
    p.append(bx((6.4, 0.3, 10.0), loc=(0, yf - 0.62, 6.6), color="soot", b=0))
    p += window_frame(7.2, 10.6, "enva_cladding", depth=1.6, bar=0.6, loc=(0, yf - 0.4, 6.9))
    for k in (-1, 1):
        leaf = [bx((3.0, 0.3, 9.6), loc=(-k * 1.5, 0, 0), color="enva_plank_dark", b=0.04)]
        for zz in (-3.5, 0.0, 3.5):
            leaf.append(bx((2.8, 0.2, 0.25), loc=(-k * 1.5, -0.2, zz), color="iron", b=0.02))
        leaf.append(nob(torus(0.25, 0.05, loc=(-k * 2.6, -0.25, 0.0), rot=(90, 0, 0), color="iron", seg=10, seg2=3)))
        xf(leaf, rot=(0, 0, k * (70 if k > 0 else 8)), loc=(k * 3.1, yf - 0.9, 6.4))
        p += leaf
    for i, x in enumerate((-12.0, -6.5, 6.5, 12.0)):
        p += window_frame(3.2, 8.0, "enva_frame", depth=1.4, bar=0.3, loc=(x, yf - 0.1, 8.0), mullions=1, transoms=2)
        if i in (0, 3):
            p += plank_wall(3.0, 7.6, "enva_plank", loc=(x, yf - 0.85, 8.0), pw=0.75, thick=0.12, seed=152 + i, ragged=0.5, horizontal=True)
        else:
            p.append(bx((2.7, 0.15, 7.4), loc=(x, yf - 0.6, 8.0), color="enva_glass_grime", b=0))
            p += xf(shards(-1.3, 1.3, -3.6, 3.6, 0.0, n=3, seed=153 + i), loc=(x, yf - 0.75, 8.0))
    # portico: 4 fluted columns, entablature, pediment with a star medallion
    yc = yf - 3.0
    for x in (-9.5, -3.4, 3.4, 9.5):
        p.append(cy(1.25, 0.6, loc=(x, yc, 1.9), color="enva_cladding", segs=8))
        p.append(nob(lathe([(1.0, 2.2), (1.05, 2.4), (0.95, 2.6)], loc=(x, yc, 0), color="enva_cladding", segs=16)))
        p.append(fluted(0.9, 0.78, 2.5, 14.6, "enva_cladding", flutes=12, depth=0.08, loc=(x, yc, 0)))
        p.append(nob(lathe([(0.8, 14.5), (1.0, 14.8), (1.2, 15.1), (1.2, 15.4), (0.0, 15.4)], loc=(x, yc, 0), color="enva_cladding", segs=16)))
        p.append(bx((2.6, 2.6, 0.4), loc=(x, yc, 15.6), color="enva_cladding", b=0.04))
    p.append(bx((22.4, 3.6, 2.2), loc=(0, yc + 0.6, 16.9), color="enva_cladding", b=0.06))
    p.append(bx((23.0, 4.0, 0.4), loc=(0, yc + 0.6, 18.2), color="enva_concrete_old", b=0.04))
    ped = slab([(-11.5, 0.0), (11.5, 0.0), (0.0, 4.4)], thickness=3.0, color="enva_cladding", name="pediment")
    K.move(ped, rot=(90, 0, 0), loc=(0, yc + 0.9, 18.4))
    p.append(ped)
    p.append(nob(cyl(1.4, 0.3, loc=(0, yc - 0.7, 19.8), rot=(90, 0, 0), color="enva_concrete_old", segs=20)))
    st = slab(star_outline(1.1, 0.45), thickness=0.2, color="enva_brass_old", name="medstar")
    K.move(st, rot=(90, 0, 0), loc=(0, yc - 0.9, 19.8))
    p.append(st)
    # class banners hung from the entablature: 8 open classes + 2 bare hooks for the hidden ones
    kinds = ["shield", "dagger", "katana", "axe", "bow", "gun", "fist", "star"]
    xs = [-12.6, -11.0, -6.9, -5.1, 5.1, 6.9, 11.0, 12.6]
    cols = ["enva_cloth_red", "cloth_black", "cloth_blue", "enva_cloth_red", "cloth_green", "cloth_brown", "enva_canvas", "cloth_purple"]
    for i, (k, x) in enumerate(zip(kinds, xs)):
        bnr = sheet(1.5, 6.2, nx=3, ny=8, thickness=0.04, color=cols[i],
                    shape=lambda u, v, ph=i: (0.08 * math.sin(v * 5 + ph), 0.15 * v * math.sin(ph + u * 3), 0))
        xx = x if abs(x) > 8 else x
        yb = yc - 1.3 if abs(x) < 8 else yf - 0.95
        K.move(bnr, loc=(xx, yb, 15.4 if abs(x) < 8 else 14.0))
        p.append(bnr)
        p.append(cy(0.05, 1.8, loc=(xx, yb, 15.45 if abs(x) < 8 else 14.05), rot=(0, 90, 0), color="iron", segs=5, bev=False))
        em = emblem(k)
        xf(em, loc=(xx, yb - 0.12, (15.4 if abs(x) < 8 else 14.0) - 2.4))
        p += em
    for x in (-1.6, 1.6):                                                   # two bare hooks: Reaper, Chronicler
        p.append(cy(0.05, 1.8, loc=(x, yc - 1.3, 15.45), rot=(0, 90, 0), color="iron", segs=5, bev=False))
        p.append(nob(torus(0.15, 0.03, loc=(x, yc - 1.3, 15.2), rot=(90, 0, 0), color="iron", seg=8, seg2=3, arc=270)))
    # roof patch: corrugated lean-to over a collapsed corner, moss, braziers by the door
    for i in range(4):
        s2 = corrugated(2.8, 9.0, rnd.choice(SCRAP_CORR), pitch=0.75, depth=0.12, thick=0.04)
        K.move(s2, rot=(-90, 0, 0))
        K.move(s2, rot=(6, 0, 0), loc=(6.0 + i * 2.7, 6.0, 20.0))
        p.append(s2)
    p.append(bx((10.0, 0.4, 1.4), loc=(10.0, 1.6, 20.0), color="enva_plank_dark", b=0.03))
    for i in range(6):
        p.append(moss((rnd.uniform(-14, 14), rnd.uniform(-8, 10), 19.6), (rnd.uniform(2, 4), rnd.uniform(2, 3), 0.3), seed=150 + i))
    for x in (-4.6, 4.6):
        p.append(nob(tube([(x - 0.6, yf - 4.6, 1.6), (x, yf - 4.6, 4.0), (x + 0.6, yf - 4.6, 1.6)], radius=0.08, color="iron", segs=5)))
        p.append(nob(tube([(x, yf - 5.2, 1.6), (x, yf - 4.6, 4.0), (x, yf - 4.0, 1.6)], radius=0.08, color="iron", segs=5)))
        p.append(nob(lathe([(0.0, 3.8), (0.7, 4.0), (0.9, 4.6), (0.75, 4.6), (0.0, 4.2)], loc=(x, yf - 4.6, 0), color="iron", segs=12)))
        for j in range(4):
            p.append(nob(cone(0.28, 0.9 + (j % 2) * 0.4, loc=(x + (j - 1.5) * 0.25, yf - 4.6, 4.9), color="glow_fire", segs=6)))
    ex(p, "Hall_of_Classes", "Hall of Classes: old stone civic hall 32 x 27 x 23 studs with a four-column portico, "
       "banners of the eight open classes (Knight shield, Assassin dagger, Swordmaster katana, Berserker axe, "
       "Ranger bow, Gunslinger pistol, Monk fist, Starcaller star) and two bare hooks for the hidden classes.",
       roblox="Anchored. Door opening 6.4 x 10 at the front (-Y). _Glow = braziers by the steps.")


# =====================================================================================================
# LAMPLIGHTERS' HALL (old fire station with a hose tower) + THE LEDGER
# =====================================================================================================
def wall_lantern(loc, rot=0):
    x, y, z = loc
    o = [bx((0.25, 0.9, 0.25), loc=(0, 0.45, 0.8), color="iron", b=0.02),
         nob(lathe([(0, -0.5), (0.32, -0.45), (0.38, 0.25), (0.25, 0.4), (0, 0.42)], color="glow_lantern", segs=8)),
         nob(cone(0.48, 0.38, loc=(0, 0, 0.6), color="iron", segs=8))]
    for k in range(4):
        a = math.radians(45 + 90 * k)
        o.append(bx((0.05, 0.05, 0.9), loc=(math.cos(a) * 0.38, math.sin(a) * 0.38, -0.05), color="iron", b=0))
    return xf(o, rot=(0, 0, rot), loc=(x, y, z))


def lamplighters_hall():
    rnd = random.Random(160)
    p = []
    W, Dp, H = 26.0, 20.0, 15.0
    yf = -Dp / 2
    p.append(bx((W + 1, Dp + 1, 0.5), loc=(0, 0, 0.25), color="enva_concrete_old", b=0.04))
    # front wall around two bay doors (each 8 wide x 10 tall, arched heads)
    bays = (-6.2, 6.2)
    bw, bh = 8.0, 9.6
    piers = [(-W / 2, -6.2 - bw / 2), (-6.2 + bw / 2, 6.2 - bw / 2), (6.2 + bw / 2, W / 2)]
    for (a, b) in piers:
        p.append(bx((b - a, 1.0, H), loc=((a + b) / 2, yf, 0.5 + H / 2), color="enva_brick", b=0.04))
        p.append(tiles(b - a, H - 0.4, 1.6, 0.6, "enva_brick", loc=((a + b) / 2, yf - 0.5, 0.5 + H / 2), stagger=True, depth=0.06, gap=0.07, seed=int(a + 50)))
    for bxc in bays:
        p.append(bx((bw, 1.0, H - bh - 2.0), loc=(bxc, yf, 0.5 + bh + 2.0 + (H - bh - 2.0) / 2), color="enva_brick", b=0.04))
        arch = sweep([(-0.5, -0.45), (0.5, -0.45), (0.5, 0.45), (-0.5, 0.45)], arc_pts((bxc, 0.5 + bh), bw / 2 + 0.4, 0, 180, 12, plane="XZ", z=yf - 0.55),
                     "enva_cladding", side=(0, 1, 0), name="arch")
        p.append(nob(arch))
        fill = slab([(bxc - bw / 2 - 0.1, 0.5 + bh)] + [(bxc + (bw / 2 + 0.1) * math.cos(math.radians(a)), 0.5 + bh + (bw / 2 + 0.1) * math.sin(math.radians(a))) for a in range(0, 181, 15)],
                    thickness=1.0, color="enva_brick", name="archfill")
        K.move(fill, rot=(90, 0, 0), loc=(0, yf, 0))
        p.append(fill)
        p.append(bx((bw + 0.2, 0.3, 0.5), loc=(bxc, yf - 0.1, 0.5 + bh), color="enva_cladding", b=0.03))
    # left bay: shut folding doors; right bay: open
    for i in range(4):
        x = bays[0] - bw / 2 + 1.0 + i * 2.0
        p.append(bx((1.9, 0.25, bh - 0.2), loc=(x, yf + 0.1, 0.5 + bh / 2), color="enva_cab_red", b=0.04))
        p.append(bx((1.3, 0.1, 2.4), loc=(x, yf - 0.06, 0.5 + bh - 2.0), color="enva_glass_grime", b=0))
        p.append(bx((1.5, 0.08, 0.15), loc=(x, yf - 0.06, 0.5 + bh * 0.45), color="enva_brass_old", b=0))
    for k in (-1, 1):
        lf = [bx((1.9, 0.25, bh - 0.2), loc=(0, 0, 0), color="enva_cab_red", b=0.04),
              bx((1.3, 0.1, 2.4), loc=(0, -0.15, bh / 2 - 2.0), color="enva_glass_grime", b=0)]
        xf(lf, rot=(0, 0, k * 80), loc=(bays[1] + k * (bw / 2 - 0.4), yf - 0.9, 0.5 + bh / 2))
        p += lf
    # side + back walls, upper windows, cornice
    for sx in (-1, 1):
        p.append(bx((1.0, Dp, H), loc=(sx * (W / 2 - 0.5), 0, 0.5 + H / 2), color="enva_brick", b=0.04))
    p.append(bx((W, 1.0, H), loc=(0, Dp / 2 - 0.5, 0.5 + H / 2), color="enva_brick", b=0.04))
    p.append(bx((W - 2, Dp - 2, 0.4), loc=(0, 0, 0.7), color="enva_concrete", b=0.03))          # interior floor
    p.append(bx((W + 0.8, Dp + 0.8, 0.9), loc=(0, 0, 0.5 + H + 0.45), color="enva_cladding", b=0.05))
    p.append(bx((W + 0.4, 0.5, 1.2), loc=(0, yf - 0.4, 0.5 + H + 1.4), color="enva_cladding", b=0.04))
    p.append(bx((W - 0.4, 0.8, 0.5), loc=(0, yf - 0.4, 0.5 + bh + 1.2), color="enva_cladding", b=0.04))
    for x in (-10.5, -2.0, 2.0, 10.5):
        p += window_frame(2.4, 2.4, "enva_cladding", depth=1.2, bar=0.25, loc=(x, yf - 0.1, 13.0), mullions=1, transoms=1)
        p.append(bx((2.0, 0.1, 2.0), loc=(x, yf - 0.55, 13.0), color="glow_lantern" if x == -2.0 else "enva_glass_grime", b=0))
    # sign board + lantern emblem, wall lanterns, bell
    p.append(bx((6.0, 0.3, 1.6), loc=(0, yf - 0.65, 0.5 + bh + 2.6), color="enva_plank_dark", b=0.04))
    lm = slab([(-0.4, -0.6), (0.4, -0.6), (0.55, 0.3), (0.3, 0.6), (-0.3, 0.6), (-0.55, 0.3)], thickness=0.1, color="enva_brass_old", name="lampsign")
    K.move(lm, rot=(90, 0, 0), loc=(0, yf - 0.85, 0.5 + bh + 2.6))
    p.append(lm)
    for x in (-W / 2 + 1.0, 0.0, W / 2 - 1.0):
        p += wall_lantern((x, yf - 1.3, 8.2), rot=180)
    p.append(nob(lathe([(0, 0), (0.25, 0.05), (0.6, 0.6), (0.75, 1.3), (0.8, 1.45), (0, 1.45)], loc=(-W / 2 + 2.0, yf - 1.4, 10.4), rot=(180, 0, 0), color="enva_brass_old", segs=14)))
    p.append(bx((0.3, 1.6, 0.3), loc=(-W / 2 + 2.0, yf - 0.8, 10.55), color="iron", b=0.02))
    # hose tower at the back +X corner with a lantern room
    tx, ty = W / 2 - 3.5, Dp / 2 - 3.5
    p.append(bx((7.0, 7.0, 28.0), loc=(tx, ty, 0.5 + 14.0), color="enva_brick", b=0.05))
    for z in (16.0, 22.0):
        p.append(bx((7.4, 7.4, 0.5), loc=(tx, ty, z), color="enva_cladding", b=0.04))
        p += window_frame(1.6, 2.6, "enva_cladding", depth=0.6, bar=0.2, loc=(tx, ty - 3.55, z + 2.5))
        p.append(bx((1.3, 0.1, 2.2), loc=(tx, ty - 3.8, z + 2.5), color="enva_glass_grime", b=0))
    p.append(bx((7.6, 7.6, 0.6), loc=(tx, ty, 28.8), color="enva_cladding", b=0.05))
    for (dx, dy) in ((-3.3, -3.3), (3.3, -3.3), (-3.3, 3.3), (3.3, 3.3)):
        p.append(bx((0.8, 0.8, 4.0), loc=(tx + dx, ty + dy, 31.1), color="enva_brick", b=0.04))
    p.append(nob(lathe([(0, 29.1), (1.4, 29.2), (1.5, 29.6), (1.2, 32.0), (0, 32.1)], loc=(tx, ty, 0), color="glow_lantern", segs=8)))
    p.append(nob(lathe([(1.6, 29.1), (1.6, 29.5), (0, 29.5)], loc=(tx, ty, 0), color="iron", segs=8)))
    pyr = cone(5.4, 3.6, loc=(tx, ty, 34.9), color="enva_galv_rusty", segs=4, rot=(0, 0, 45))
    p.append(pyr)
    p.append(cy(0.08, 2.0, loc=(tx, ty, 37.6), color="iron", segs=5, bev=False))
    st = slab(star_outline(0.55, 0.22), thickness=0.1, color="enva_brass_old", name="towerstar")
    K.move(st, rot=(90, 0, 0), loc=(tx, ty, 38.8))
    p.append(st)
    # fire-escape ladder on the -X side
    for sx2 in (-0.55, 0.55):
        p.append(bx((0.12, 0.15, 14.0), loc=(-W / 2 - 0.35, -2.0 + sx2, 8.0), color="iron", b=0.01))
    for i in range(13):
        p.append(cy(0.05, 1.1, loc=(-W / 2 - 0.35, -2.0, 1.8 + i * 1.0), rot=(90, 0, 0), color="iron", segs=5, bev=False))
    p.append(ash_drift((-6.0, 2.0, 16.4), (8.0, 6.0, 0.4), seed=161))
    ex(p, "Lamplighters_Hall", "Lamplighters' hall: old brick fire station 27 x 22 studs, two arched bays (one open for "
       "the Ledger), three lit wall lanterns, brass bell, hose tower to z=39 with a burning lantern room.",
       roblox="Anchored. _Glow = lanterns + tower lantern room (Neon + PointLights). Open bay 8 x 9.6 studs at +X front.")


def ledger_lectern():
    p = []
    p.append(bx((2.6, 2.2, 0.5), loc=(0, 0, 0.25), color="enva_plank_dark", b=0.05))
    p.append(bx((2.0, 1.6, 0.4), loc=(0, 0, 0.7), color="enva_plank_dark", b=0.05))
    p.append(nob(lathe([(0.55, 0.9), (0.42, 1.3), (0.42, 3.3), (0.5, 3.5), (0.42, 3.6)], color="enva_plank_dark", segs=10)))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        p.append(bx((0.2, 1.2, 0.5), loc=(math.cos(a) * 0.7, math.sin(a) * 0.7, 1.1), rot=(0, 0, 45 + 90 * k), color="enva_plank_dark", b=0.03))
    desk = [box((3.2, 2.4, 0.3), color="enva_plank_dark", bevel=0.08, segments=2),
            bx((3.2, 0.2, 0.3), loc=(0, -1.25, 0.2), color="enva_plank_dark", b=0.03)]
    # the Ledger: thick open book, curved page blocks, leather boards, ribbon
    bk = [box((1.45, 2.1, 0.08), loc=(-0.74, 0, 0.2), color="leather_dark", bevel=0.03, segments=1),
          box((1.45, 2.1, 0.08), loc=(0.74, 0, 0.2), color="leather_dark", bevel=0.03, segments=1),
          box((1.35, 1.95, 0.42), loc=(-0.7, 0, 0.45), rot=(0, -4, 0), color="paper", bevel=0.06, segments=2),
          box((1.35, 1.95, 0.3), loc=(0.7, 0, 0.4), rot=(0, 4, 0), color="paper", bevel=0.06, segments=2),
          nob(cyl(0.15, 2.1, loc=(0, 0, 0.3), rot=(90, 0, 0), color="leather_dark", segs=8))]
    for i in range(3):
        pg = sheet(1.3, 1.9, nx=6, ny=2, thickness=0.01, color="paper", shape=lambda u, v, k=i: (0, 0, 0.25 * math.sin(u * 3.1) * (0.6 + 0.2 * k)))
        K.move(pg, rot=(-90, 0, 0), loc=(0.65, 0.95, 0.62 + i * 0.03))
        bk.append(pg)
    bk.append(bx((0.06, 0.02, 1.2), loc=(0.05, -0.9, -0.2), rot=(0, 8, 0), color="enva_cloth_red", b=0))
    desk += xf(bk, loc=(0, 0.05, 0.1))
    desk += [nob(lathe([(0, 0), (0.18, 0.02), (0.2, 0.2), (0.1, 0.3), (0.1, 0.35), (0, 0.35)], loc=(1.35, 0.8, 0.15), color="glass_dark", segs=10))]
    desk.append(nob(tube([(1.35, 0.8, 0.4), (1.25, 0.9, 1.3)], radius=[0.03, 0.01], color="bone", segs=4)))
    vane = slab([(0, 0), (0.12, 0.25), (0.1, 0.8), (0.0, 0.95), (-0.04, 0.3)], thickness=0.01, color="feather_white", name="vane")
    K.move(vane, rot=(90, 0, 40), loc=(1.3, 0.85, 0.75))
    desk.append(vane)
    p += xf(desk, rot=(-22, 0, 0), loc=(0, 0, 3.95))
    for sx in (-1, 1):                                          # candle holders with burning candles
        x = sx * 1.85
        p.append(nob(cyl(0.05, 1.3, loc=(x, -0.5, 4.1), color="enva_brass_old", segs=6)))
        p.append(nob(lathe([(0, 4.7), (0.3, 4.75), (0.25, 4.85), (0, 4.85)], loc=(x, -0.5, 0), color="enva_brass_old", segs=10)))
        p.append(nob(lathe([(0, 4.85), (0.12, 4.85), (0.12, 5.4), (0.08, 5.45), (0, 5.46)], loc=(x, -0.5, 0), color="wax", segs=8)))
        p.append(nob(lathe([(0, 5.47), (0.06, 5.55), (0.04, 5.72), (0, 5.82)], loc=(x, -0.5, 0), color="glow_fire", segs=6)))
        p.append(bx((0.15, 0.15, 0.6), loc=(x * 0.86, -0.5, 3.6), rot=(0, sx * 45, 0), color="enva_brass_old", b=0))
    p += chain((0.9, -0.9, 3.75), (0.5, -0.4, 1.2), sag=0.15, r=0.04, color="iron")
    for i in range(3):                                          # old ledgers stacked at the base
        p.append(box((1.6, 2.1, 0.35), loc=(1.9, 0.2, 0.18 + i * 0.36), rot=(0, 0, 8 - i * 9), color="leather_dark", bevel=0.04, segments=1))
        p.append(bx((1.45, 1.95, 0.3), loc=(1.95, 0.2, 0.18 + i * 0.36), rot=(0, 0, 8 - i * 9), color="paper", b=0.02))
    ex(p, "Ledger_Lectern", "The Ledger: a thick open book chained to a carved lectern (reading height ~4.3), two "
       "burning candles, ink pot and quill, older ledgers stacked at the foot. ~4.2 x 3 x 5.9 studs.",
       roblox="Anchored. ProximityPrompt on the book (write your name). _Glow = candle flames.")


# =====================================================================================================
# COLOSSEUM OF ASH (walls of Jersey barriers + crushed cars, gate of upended containers, bleachers)
# =====================================================================================================
JERSEY = [(-1.0, 0.0), (1.0, 0.0), (1.0, 0.25), (0.55, 0.9), (0.3, 2.7), (-0.3, 2.7), (-0.55, 0.9), (-1.0, 0.25)]


def jersey(x0, x1):
    return sweep(JERSEY, [(x0, 0, 0), (x1, 0, 0)], "enva_concrete", name="jersey")


def light_car(L, W, H, paint, seed):
    rnd = random.Random(seed)
    p = []
    for i, (z0, f, col) in enumerate([(0.0, 0.35, "enva_frame"), (0.35, 0.3, paint), (0.65, 0.35, paint)]):
        h = H * f
        b = box((L * rnd.uniform(0.92, 1.0), W * rnd.uniform(0.9, 1.0), h), loc=(rnd.uniform(-0.3, 0.3), 0, H * z0 + h / 2),
                rot=(rnd.uniform(-2, 2), rnd.uniform(-2, 2), rnd.uniform(-2, 2)), color=col)
        subdivide(b, cuts=3)
        add_noise(b, amount=0.25, scale=0.5, seed=seed + i)
        p.append(nob(b))
    p.append(bx((L * 0.5, 0.08, H * 0.12), loc=(rnd.uniform(-1, 1), -W / 2 - 0.02, H * 0.5), color="enva_glass", b=0))
    t = revolve([(0.7, -0.3), (1.1, -0.35), (1.1, 0.35), (0.7, 0.3)], "rubber", segs=12)
    K.move(t, rot=(90, 0, 0), scale=(1, 1, 1))
    K.move(t, scale=(1, 1, 0.6), loc=(L * 0.3, -W / 2 + 0.1, H * 0.3))
    p.append(t)
    return p


def colosseum_wall(place, length=24.0, seed=0):
    """place(s, d) -> ((x, y), yaw_deg) maps distance s along the wall and depth d (toward the arena,+Y)."""
    rnd = random.Random(seed)
    p = []

    def put(parts, s, d, z=0.0, extra_yaw=0.0):
        (x, y), yaw = place(s, d)
        return xf(parts, rot=(0, 0, yaw + extra_yaw), loc=(x, y, z))
    # two courses of Jersey barriers (offset joints)
    for row, off in ((0, 0.0), (1, 5.5)):
        s = -length / 2 - off
        while s < length / 2:
            a, b = max(s, -length / 2), min(s + 11.0, length / 2)
            if b - a > 1.0:
                seg = jersey(-(b - a) / 2 + 0.05, (b - a) / 2 - 0.05)
                p += put([seg], (a + b) / 2, 1.5, z=row * 2.7)
            s += 11.0
    # two courses of crushed cars
    paints = ["enva_cab_red", "enva_cab_blue", "enva_cab_cream", "enva_cab_green", "enva_cab_orange", "enva_bus_yellow"]
    for row in range(2):
        s = -length / 2 + (0.0 if row == 0 else 3.0)
        while s < length / 2 - 2:
            L = min(rnd.uniform(10, 13), length / 2 - s + 1.0)
            car = light_car(L, 6.0, 3.9, rnd.choice(paints), seed * 10 + row * 5 + int(s))
            p += put(car, s + L / 2, 2.3, z=5.4 + row * 3.95, extra_yaw=rnd.uniform(-2, 2))
            s += L + 0.1
        if row == 1 and s < length / 2 - 0.5:
            pass
    # catwalk on top: grating, posts, railing toward the arena, rebar spikes outward
    top = 5.4 + 2 * 3.95
    n = int(length / 3)
    for i in range(n + 1):
        s = -length / 2 + i * length / n
        p += put([bx((0.25, 0.25, 3.6), loc=(0, 0, 1.8), color="enva_frame", b=0.02)], s, 4.8, z=top)
        p += put([cy(0.06, 2.4, loc=(0, -1.0, 1.0), rot=(-60, 0, 0), color="rust_dark", segs=5, bev=False)], s + 0.7, 0.2, z=top)
    for i in range(n):
        s0 = -length / 2 + (i + 0.5) * length / n
        segL = length / n + 0.05
        p += put([bx((segL, 3.2, 0.15), loc=(0, 0, 0.1), color="enva_galv", b=0.01)], s0, 3.4, z=top)
        p += put([bx((segL, 0.12, 0.12), loc=(0, 0, 3.4), color="enva_frame", b=0)], s0, 4.8, z=top)
        p += put([bx((segL, 0.1, 0.1), loc=(0, 0, 1.8), color="enva_frame", b=0)], s0, 4.8, z=top)
    # ash-grey banners on the outside face, a brazier
    for s in (-length / 4, length / 4):
        bn = sheet(2.4, 7.0, nx=3, ny=8, thickness=0.04, color="cloth_grey", shape=lambda u, v: (0, -0.25 * v * v, 0))
        p += put([bn], s, -0.1, z=top + 0.2)
        p += put([cy(0.06, 2.8, loc=(0, 0, 0), rot=(0, 90, 0), color="enva_frame", segs=5, bev=False)], s, -0.1, z=top + 0.25)
        em = emblem("shield" if s < 0 else "katana")
        p += put(xf(em, loc=(0, -0.45, -2.8)), s, -0.1, z=top + 0.2)
    return p


def straight_place(s, d):
    return (s, d), 0.0


def colosseum_wall_straight():
    p = colosseum_wall(straight_place, 24.0, seed=170)
    ex(p, "Colosseum_Wall_Straight", "Colosseum of Ash wall module, 24 studs long x ~7 deep x ~17 tall: two courses of "
       "Jersey barriers, two of crushed cars, catwalk with railing on the arena side (+Y), rebar spikes and banners outside.",
       roblox="Anchored arena module. Tile every 24 studs; catwalk deck at z=13.4.")


def colosseum_wall_curve():
    R, ang = 64.0, 22.5
    length = math.radians(ang) * R

    def curve_place(s, d):
        th = s / R
        x = (R - d) * math.sin(th)
        y = R - (R - d) * math.cos(th)
        return (x, y), math.degrees(th)
    p = colosseum_wall(curve_place, length, seed=171)
    ex(p, "Colosseum_Wall_Curve", f"Curved Colosseum wall module: 22.5 deg of a 64-stud-radius ring (arena centre at +Y), "
       f"arc length {length:.1f} studs. 16 modules make a full ring.", roblox="Anchored arena module.")


def colosseum_gate():
    p = []
    for sx in (-1, 1):
        c = container(20.0, "enva_cont_grey" if sx < 0 else "enva_cont_orange", seed=172 + sx, ash=False, pitch=1.25)
        xf(c, rot=(90, 0, 0), loc=(0, 0, 10.0))
        xf(c, loc=(sx * 9.25, 0, 0))
        p += c
    for zz in (17.2, 18.6):
        p.append(bx((10.8, 0.9, 0.25), loc=(0, -2.0, zz), color="enva_frame", b=0.02))
    p.append(bx((10.8, 0.15, 1.6), loc=(0, -2.0, 17.9), color="enva_frame", b=0.02))
    for x in (-4.0, -1.3, 1.3, 4.0):
        p += chain((x, -2.0, 17.1), (x, -2.4, 13.3), sag=0.0, r=0.06, links=6, color="steel_dark")
    for i in range(7):                                            # portcullis of pipes and rebar, raised
        x = -4.5 + i * 1.5
        p.append(cy(0.12, 6.4, loc=(x, -2.4, 10.2), color="rust_dark", segs=6, bev=False))
        p.append(nob(cone(0.18, 0.7, loc=(x, -2.4, 6.75), rot=(180, 0, 0), color="rust_dark", segs=6)))
    for z in (7.6, 10.0, 12.6):
        p.append(cy(0.1, 10.4, loc=(0, -2.4, z), rot=(0, 90, 0), color="rust_dark", segs=6, bev=False))
    for sx in (-1, 1):                                            # braziers on the towers
        x = sx * 9.25
        p.append(nob(lathe([(0.0, 20.0), (0.4, 20.0), (0.5, 20.6), (1.4, 21.2), (1.5, 21.6), (1.3, 21.6), (0, 21.1)], loc=(x, 0, 0), color="rust", segs=14)))
        for j in range(5):
            a = math.radians(j * 72)
            p.append(nob(cone(0.4, 1.4 + (j % 2) * 0.7, loc=(x + math.cos(a) * 0.55, math.sin(a) * 0.55, 22.0), color="glow_fire", segs=6)))
        p.append(nob(ico(0.6, loc=(x, 0, 21.4), color="glow_ember", subdiv=1, scale=(1.6, 1.6, 0.4))))
        bn = sheet(3.0, 9.0, nx=3, ny=8, thickness=0.04, color="cloth_grey", shape=lambda u, v: (0, -0.2 * v * v, 0))
        K.move(bn, loc=(x, -4.25, 18.5))
        p.append(bn)
        em = emblem("star")
        xf(em, scale=(1.4, 1.4, 1.4), loc=(x, -4.55, 15.0))
        p += em
    p.append(bx((10.8, 8.0, 0.4), loc=(0, 0, 0.2), color="enva_concrete_old", b=0.04))
    ex(p, "Colosseum_Gate", "Colosseum of Ash gate: two 20 ft containers stood on end (towers 8.5 x 8 x 20) flanking a "
       "10.5-stud opening, I-beam lintel, raised pipe portcullis (clear height ~6.4), lit braziers and banners. "
       "~27 x 9 x 24 studs.", roblox="Anchored. Portcullis can be split out and tweened. _Glow = braziers.")


def colosseum_stands():
    rnd = random.Random(175)
    p = []
    W, tiers, rise, run = 24.0, 5, 1.6, 2.6
    for i in range(tiers):
        z = 1.0 + i * rise
        y = i * run
        for k in range(3):
            p.append(bx((W, 0.75, 0.2), loc=(0, y - 0.9 + k * 0.82, z + 0.4), color=rnd.choice(["enva_plank", "enva_plank_dark", "driftwood"]), b=0.02))
        p.append(bx((W, 0.25, rise + 0.4), loc=(0, y - 1.25, z - 0.4), color="enva_galv_rusty", b=0.02))
    for x in (-11.8, -6.0, 0.0, 6.0, 11.8):
        for i in range(tiers):
            z = 1.0 + i * rise
            p.append(cy(0.12, z + 0.3, loc=(x, i * run + 0.9, (z + 0.3) / 2), color="enva_galv_rusty", segs=6, bev=False))
        p.append(nob(tube([(x, -1.0, 0.0), (x, tiers * run - 0.5, 1.0 + (tiers - 1) * rise + 0.3)], radius=0.1, color="enva_galv_rusty", segs=5)))
        p.append(nob(tube([(x, -1.0, 0.0), (x, -1.0, 1.4)], radius=0.12, color="enva_galv_rusty", segs=5)))
    ztop = 1.0 + (tiers - 1) * rise
    for x in (-11.8, -6.0, 0.0, 6.0, 11.8):
        p.append(cy(0.1, 3.4, loc=(x, (tiers - 1) * run + 1.2, ztop + 2.1), color="enva_galv_rusty", segs=6, bev=False))
    for z in (ztop + 2.0, ztop + 3.6):
        p.append(cy(0.08, W, loc=(0, (tiers - 1) * run + 1.2, z), rot=(0, 90, 0), color="enva_galv_rusty", segs=6, bev=False))
    # a row of salvaged bus seats on the top tier
    for i in range(4):
        x = -9.0 + i * 6.0
        p.append(bx((2.4, 1.1, 0.35), loc=(x, (tiers - 1) * run, ztop + 0.75), color="enva_seat_blue", b=0.06))
        p.append(bx((2.4, 0.3, 1.6), loc=(x, (tiers - 1) * run + 0.55, ztop + 1.6), rot=(-8, 0, 0), color="enva_seat_blue", b=0.06))
    for i in range(4):
        p.append(ash_drift((rnd.uniform(-10, 10), rnd.uniform(0, 4) * run, 1.0 + rnd.randrange(tiers) * rise + 0.5), (2.5, 0.8, 0.12), seed=176 + i))
    ex(p, "Colosseum_Stands", "Colosseum bleacher module: 24 W x 13 D x 10 H studs, five plank tiers (rise 1.6, run 2.6) "
       "on scaffold tubes, bus seats on the top row, back railing. Front edge (lowest tier) toward -Y.",
       roblox="Anchored arena module. Tile every 24 studs behind the walls.")


def colosseum_brazier():
    p = []
    for k in range(3):
        a = math.radians(90 + 120 * k)
        p.append(nob(tube([(math.cos(a) * 1.6, math.sin(a) * 1.6, 0.0), (math.cos(a) * 0.6, math.sin(a) * 0.6, 4.2), (math.cos(a) * 0.7, math.sin(a) * 0.7, 4.8)],
                          radius=0.09, color="rust_dark", segs=5, smooth=2)))
    p.append(nob(torus(1.0, 0.07, loc=(0, 0, 2.2), color="rust_dark", seg=12, seg2=3)))
    p.append(nob(lathe([(0.0, 4.5), (0.5, 4.5), (1.0, 4.6), (1.3, 5.0), (1.3, 5.25), (1.0, 5.1), (0.0, 4.9)], color="rust", segs=16)))
    for i in range(6):
        p.append(nob(lathe([(0, 0), (0.08, 0.04), (0.06, 0.25), (0, 0.27)], loc=(math.cos(i) * 1.2, math.sin(i) * 1.2, 5.0), color="steel_dark", segs=5)))
    p.append(nob(ico(0.7, loc=(0, 0, 5.1), color="glow_ember", subdiv=1, scale=(1.5, 1.5, 0.35))))
    for j in range(6):
        a = math.radians(j * 60)
        p.append(nob(cone(0.35, 1.3 + (j % 3) * 0.5, loc=(math.cos(a) * 0.5, math.sin(a) * 0.5, 5.7), color="glow_fire", segs=6)))
    ex(p, "Colosseum_Brazier", "Rebar tripod brazier with a wheel-rim fire bowl, 3.4 x 3.4 x 7 studs. Lit.",
       roblox="Anchored. _Glow1 embers, _Glow2 flames + Fire/PointLight.")


# =====================================================================================================
# NOODLE STALL, BOUNTY BOARD, MARKET STALLS
# =====================================================================================================
def paper_lantern(loc, r=0.6, h=1.0):
    x, y, z = loc
    o = [nob(lathe([(0.0, -h / 2), (r * 0.5, -h / 2), (r, -h / 4), (r, h / 4), (r * 0.5, h / 2), (0.0, h / 2)], loc=(x, y, z),
                   color="glow_lantern", segs=12)),
         nob(cyl(r * 0.52, 0.1, loc=(x, y, z + h / 2 + 0.03), color="soot", segs=10)),
         nob(cyl(r * 0.52, 0.1, loc=(x, y, z - h / 2 - 0.03), color="soot", segs=10))]
    return o


def noodle_stall():
    p = []
    # cart body on two wheels
    p.append(bx((7.0, 3.0, 2.6), loc=(0, 0, 1.9), color="enva_plank", b=0.05))
    p += plank_wall(7.0, 2.6, "enva_plank_dark", loc=(0, -1.55, 1.9), pw=0.7, thick=0.1, seed=180, horizontal=True)
    p.append(bx((7.8, 4.4, 0.3), loc=(0, -0.6, 3.35), color="enva_plank_dark", b=0.05))
    for sx in (-1, 1):
        w = [revolve([(0.9, -0.2), (1.1, -0.22), (1.1, 0.22), (0.9, 0.2)], "rubber", segs=18), nob(cyl(0.9, 0.12, color="rust", segs=18)),
             nob(cyl(0.18, 0.3, color="steel_dark", segs=8))]
        p += xf(w, rot=(0, 90, 0), loc=(sx * 3.75, 0.6, 1.1))
    for x in (-3.2, 3.2):
        p.append(bx((0.3, 0.3, 0.6), loc=(x, -1.2, 0.3), color="enva_plank_dark", b=0.03))
    p.append(cy(0.08, 3.4, loc=(0, 1.9, 1.5), rot=(0, 90, 0), color="steel_dark", segs=6, bev=False))
    # roof on four posts with noren curtains + paper lanterns
    for x in (-3.4, 3.4):
        for y in (-1.3, 1.3):
            p.append(bx((0.3, 0.3, 5.4), loc=(x, y, 6.2), color="enva_plank_dark", b=0.03))
    for sy in (-1, 1):
        rf = bx((8.4, 2.6, 0.15), loc=(0, sy * 1.25, 0), color="enva_galv_rusty", b=0.02)
        K.move(rf, rot=(sy * -14, 0, 0), loc=(0, 0, 9.25))
        p.append(rf)
    p.append(bx((8.6, 0.3, 0.3), loc=(0, 0, 9.55), color="enva_plank_dark", b=0.03))
    p.append(bx((8.2, 0.2, 0.9), loc=(0, -2.55, 8.45), color="enva_plank_dark", b=0.03))
    for i in range(5):
        cu = sheet(1.5, 1.8, nx=2, ny=5, thickness=0.03, color="enva_cloth_red" if i % 2 == 0 else "enva_canvas",
                   shape=lambda u, v, k=i: (0, -0.05 * v, 0))
        K.move(cu, loc=(-3.2 + i * 1.6, -2.62, 8.0))
        p.append(cu)
    for x in (-3.9, 3.9):
        p.append(nob(tube([(x, -2.6, 8.0), (x, -2.6, 7.4)], radius=0.02, color="enva_rope", segs=3)))
        p += paper_lantern((x, -2.6, 6.8))
    # stove + big stock pot + ladle, bowls, chopsticks, bottles
    p.append(bx((2.0, 1.8, 0.8), loc=(1.6, 0.4, 3.9), color="iron", b=0.05))
    p.append(nob(torus(0.55, 0.08, loc=(1.6, 0.4, 4.33), color="glow_ember", seg=14, seg2=4)))
    p.append(nob(lathe([(0, 4.35), (0.85, 4.38), (0.9, 4.5), (0.9, 5.7), (0.95, 5.75), (0.0, 5.75)], loc=(1.6, 0.4, 0), color="steel", segs=16)))
    p.append(nob(tube([(1.9, 0.4, 5.5), (2.2, 0.5, 6.3), (2.4, 0.55, 6.5)], radius=0.04, color="steel_dark", segs=4)))
    for i in range(4):
        p.append(nob(lathe([(0, 0), (0.25, 0.0), (0.35, 0.22), (0.32, 0.24), (0, 0.06)], loc=(-1.6, 0.2, 3.5 + i * 0.13), color="plastic_white", segs=12)))
    for i in range(3):
        p.append(nob(lathe([(0, 0), (0.25, 0.0), (0.35, 0.22), (0.32, 0.24), (0, 0.06)], loc=(-2.6 + i * 1.6, -2.2, 3.5), color="plastic_white", segs=12)))
    p.append(nob(cyl(0.2, 0.6, loc=(-0.4, -1.8, 3.8), color="bamboo" if "bamboo" in K.color_names() else "wood_light", segs=10)))
    for i in range(5):
        p.append(cy(0.02, 0.9, loc=(-0.45 + (i % 3) * 0.05, -1.8 + (i // 3) * 0.06, 4.2), rot=(6 * (i - 2), 0, 0), color="wood_light", segs=4, bev=False))
    for i, col in enumerate(("glass_dark", "glass_amber", "enva_cab_red")):
        p.append(nob(lathe([(0, 0), (0.15, 0.02), (0.15, 0.5), (0.06, 0.65), (0, 0.66)], loc=(0.4 + i * 0.4, -1.9, 3.5), color=col, segs=8)))
    # stools from paint buckets, blank menu board
    for i, x in enumerate((-2.4, 0.0, 2.4)):
        p.append(nob(lathe([(0, 0), (0.55, 0.0), (0.65, 1.9), (0.0, 1.9)], loc=(x, -3.6, 0), color=["enva_cont_blue", "rust", "enva_sign_white"][i], segs=12)))
        p.append(nob(cyl(0.75, 0.2, loc=(x, -3.6, 2.0), color="enva_plank", segs=12)))
    p.append(bx((2.0, 0.15, 2.6), loc=(-4.0, 0.0, 6.0), rot=(0, 0, 90), color="enva_plank_dark", b=0.03))
    p.append(bx((0.08, 1.8, 2.3), loc=(-4.1, 0.0, 6.0), color="charcoal", b=0))
    ex(p, "Noodle_Stall", "Kindle noodle stall: wheeled plank cart with counter (z=3.5), stock pot on a glowing burner, "
       "bowls and chopsticks, noren curtains, two lit paper lanterns, bucket stools. ~9 x 8 x 10 studs.",
       roblox="Anchored. _Glow1 burner ring, _Glow2 paper lanterns (PointLight).")


def bounty_board():
    rnd = random.Random(185)
    p = []
    for x in (-4.3, 4.3):
        p.append(bx((0.65, 0.65, 9.2), loc=(x, 0, 4.6), rot=(0, rnd.uniform(-1, 1), 0), color="enva_sleeper", b=0.05))
    p += plank_wall(8.0, 5.2, "enva_plank", loc=(0, -0.1, 5.2), pw=0.65, thick=0.15, seed=186, horizontal=True)
    p += window_frame(8.6, 5.8, "enva_plank_dark", depth=0.35, bar=0.3, loc=(0, -0.15, 5.2))
    for sy in (-1, 1):
        rf = corrugated(9.6, 1.8, "enva_galv_rusty", pitch=0.75, depth=0.12, thick=0.04)
        K.move(rf, rot=(-90, 0, 90))
        K.move(rf, rot=(sy * -24, 0, 0), loc=(0, sy * 0.75, 9.25))
        p.append(rf)
    for i in range(16):
        x = rnd.uniform(-3.4, 3.4)
        z = rnd.uniform(3.2, 7.3)
        w, h = rnd.uniform(0.8, 1.3), rnd.uniform(1.0, 1.6)
        p.append(bx((w, 0.03, h), loc=(x, -0.33 - i * 0.004, z), rot=(0, rnd.uniform(-8, 8), 0), color="paper", b=0))
        if i % 3 == 0:                                         # wanted poster: ink silhouette of a head and shoulders
            p.append(nob(cyl(w * 0.2, 0.01, loc=(x, -0.36 - i * 0.004, z + h * 0.12), rot=(90, 0, 0), color="ink", segs=10)))
            sil = slab([(-w * 0.35, -h * 0.35), (w * 0.35, -h * 0.35), (w * 0.2, -h * 0.05), (-w * 0.2, -h * 0.05)], thickness=0.01, color="ink", name="sil")
            K.move(sil, rot=(90, 0, 0), loc=(x, -0.36 - i * 0.004, z))
            p.append(sil)
        p.append(nob(cyl(0.04, 0.06, loc=(x, -0.37 - i * 0.004, z + h / 2 - 0.1), rot=(90, 0, 0), color="steel_dark", segs=5)))
    for i in range(3):                                         # curled contract slips
        cs = sheet(0.7, 0.9, nx=3, ny=3, thickness=0.01, color="paper", shape=lambda u, v: (0, -0.25 * v * v, 0))
        K.move(cs, loc=(-3.0 + i * 3.0, -0.4, 7.9 - (i % 2) * 5.2))
        p.append(cs)
    p.append(blade([(0, -0.08), (0.8, -0.06), (1.0, 0.0), (0, 0.08)], thickness=0.04, color="steel", name="knife"))
    K.move(p[-1], rot=(90, 0, 90), loc=(1.6, -0.9, 6.1))
    p.append(cy(0.07, 0.5, loc=(1.6, -1.15, 6.1), rot=(90, 0, 0), color="wood_dark", segs=6, bev=False))
    p.append(bx((1.4, 0.04, 1.2), loc=(1.6, -0.36, 6.1), rot=(0, 6, 0), color="paper", b=0))
    # lantern on a bracket
    p.append(nob(tube([(4.3, -0.3, 8.4), (5.2, -0.3, 8.6), (5.6, -0.3, 8.3)], radius=0.05, color="iron", segs=4)))
    p.append(nob(lathe([(0, 7.1), (0.3, 7.15), (0.35, 7.8), (0.2, 7.95), (0, 7.95)], loc=(5.6, -0.3, 0), color="glow_lantern", segs=8)))
    p.append(nob(cone(0.42, 0.35, loc=(5.6, -0.3, 8.1), color="iron", segs=8)))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        p.append(bx((0.04, 0.04, 0.9), loc=(5.6 + math.cos(a) * 0.36, -0.3 + math.sin(a) * 0.36, 7.55), color="iron", b=0))
    ex(p, "Bounty_Board", "Bounty and hunting-contract board: plank board on railway sleepers with a tin roof, pinned "
       "notices and wanted posters (silhouettes, no text), a knife through one, lit lantern. ~10 x 3 x 10 studs.",
       roblox="Anchored. Put a SurfaceGui on the board face (-Y) for live bounties. _Glow = lantern.")


def market_stall_tarp():
    rnd = random.Random(190)
    p = []
    for (x, y, h) in ((-3.6, -2.6, 7.6), (3.6, -2.6, 7.6), (-3.6, 2.6, 6.6), (3.6, 2.6, 6.6)):
        p.append(cy(0.13, h, loc=(x, y, h / 2), rot=(rnd.uniform(-2, 2), rnd.uniform(-2, 2), 0), color="driftwood", segs=7, bev=False))
    tp = sheet(8.4, 6.2, nx=10, ny=8, thickness=0.04, color="tarp_blue", shape=lambda u, v: (0, 0, -0.5 * math.sin(u * 3.14) * math.sin(v * 3.14)))
    K.move(tp, rot=(-90 + 9, 0, 0), loc=(0, -3.0, 7.7))
    p.append(tp)
    sd = sheet(5.0, 5.0, nx=6, ny=6, thickness=0.04, color="enva_tarp_green", shape=lambda u, v: (0, 0.2 * math.sin(u * 9), 0))
    K.move(sd, rot=(0, 0, 90), loc=(-3.65, 0.0, 6.7))
    p.append(sd)
    p += wooden_crate((2.4, 2.4, 2.6), loc=(-2.0, -1.4, 0), seed=191)
    p += wooden_crate((2.4, 2.4, 2.6), loc=(2.0, -1.4, 0), seed=192)
    p.append(bx((7.0, 2.6, 0.2), loc=(0, -1.4, 2.7), color="enva_plywood", b=0.03))
    x = -3.1
    while x < 3.2:
        r = rnd.random()
        if r < 0.35:
            p.append(nob(lathe([(0, 0), (0.18, 0.02), (0.18, 0.6), (0.07, 0.8), (0.07, 1.0), (0, 1.0)], loc=(x, -1.6, 2.8), color=rnd.choice(["glass_green", "glass_amber", "glass"]), segs=8)))
            x += 0.45
        elif r < 0.6:
            p.append(nob(cyl(0.22, 0.5, loc=(x, -1.9, 3.05), color=rnd.choice(["steel", "rust", "enva_sign_red"]), segs=10)))
            x += 0.5
        elif r < 0.8:
            p.append(nob(torus(0.3, 0.09, loc=(x, -1.5, 2.86), color="steel_dark", seg=10, seg2=4)))
            x += 0.7
        else:
            p.append(bx((0.9, 0.6, 0.6), loc=(x + 0.3, -1.2, 3.1), color="enva_cab_black", b=0.05))
            p.append(nob(cyl(0.1, 0.05, loc=(x + 0.1, -1.52, 3.15), rot=(90, 0, 0), color="steel_light", segs=8)))
            x += 1.0
    for i in range(3):                                         # pots and pans hanging from the front bar
        p.append(nob(lathe([(0, 0), (0.4, 0.0), (0.45, 0.3), (0.42, 0.32), (0.0, 0.05)], loc=(-2.0 + i * 1.8, -2.6, 5.4), rot=(80, 0, 0), color="copper" if i == 1 else "iron", segs=10)))
        p.append(nob(tube([(-2.0 + i * 1.8, -2.6, 6.4), (-2.0 + i * 1.8, -2.6, 5.85)], radius=0.02, color="enva_rope", segs=3)))
    p.append(cy(0.08, 7.4, loc=(0, -2.6, 6.45), rot=(0, 90, 0), color="driftwood", segs=6, bev=False))
    p.append(nob(lathe([(0, 0), (0.6, 0.0), (0.8, 1.1), (0, 1.1)], loc=(2.5, 1.2, 0), color="burlap", segs=10)))
    for i in range(6):
        p.append(rock(0.25, loc=(2.5 + rnd.uniform(-0.35, 0.35), 1.2 + rnd.uniform(-0.35, 0.35), 1.2), color="dirt", seed=i, scale=(1, 1, 0.8)))
    p.append(nob(cyl(0.7, 0.25, loc=(-1.0, 1.5, 1.6), color="enva_plank", segs=10)))
    p += drum((-1.0, 1.5, 0), "enva_cab_red", h=1.5)
    ex(p, "Market_Stall_Tarp", "Scavenger market stall: tarp roof on driftwood poles, plank counter on crates with "
       "bottles, tins, a radio, hanging pans, a sack of tubers. ~8.4 x 6.5 x 8 studs.")


def market_stall_hood():
    rnd = random.Random(195)
    p = []
    p += drum((-2.2, 0, 0), "enva_cont_blue", h=2.9)
    p += drum((2.2, 0, 0), "enva_cont_green", h=2.9)
    hood = box((6.0, 3.4, 0.25), loc=(0, 0, 3.05), color="enva_cab_red", bevel=0.3, segments=3, taper=(0.9, 1.0))
    subdivide(hood, cuts=4)
    bend(hood, "X", "Z", 8)
    p.append(nob(hood))
    p.append(nob(cyl(0.3, 0.1, loc=(0, -1.55, 3.05), rot=(90, 0, 0), color="enva_chrome_pit", segs=10)))
    # umbrella
    p.append(cy(0.08, 7.0, loc=(0, 1.2, 3.5), color="steel_light", segs=6, bev=False))
    p.append(nob(lathe([(0.0, 7.6), (4.0, 6.5), (4.0, 6.45), (0.0, 7.5)], loc=(0, 1.2, 0), color="enva_canvas", segs=8)))
    for k in range(8):
        a = math.radians(k * 45)
        p.append(nob(tube([(0, 1.2, 7.55), (math.cos(a) * 4.0, 1.2 + math.sin(a) * 4.0, 6.45)], radius=0.03, color="steel_light", segs=3)))
    # goods: tools, jars, rope coils, a blank sign on a stick
    for i in range(5):
        p += jar((-2.4 + i * 0.6, -0.8, 3.15), h=0.6, r=0.22, color=rnd.choice(["glass_amber", "glass_green", "glass"]))
    for i in range(3):
        p.append(cy(0.06, 1.2, loc=(0.8 + i * 0.5, 0.2, 3.25), rot=(0, 90, i * 20), color="wood_dark", segs=6, bev=False))
        p.append(bx((0.25, 0.25, 0.45), loc=(0.8 + i * 0.5 + 0.6, 0.2 + i * 0.2, 3.25), rot=(0, 0, i * 20), color="iron", b=0.02))
    for i in range(2):
        p.append(nob(torus(0.5, 0.12, loc=(2.2, 0.6, 3.3 + i * 0.25), color="enva_rope", seg=14, seg2=5)))
    p.append(cy(0.06, 4.0, loc=(-3.6, -1.4, 2.0), color="driftwood", segs=6, bev=False))
    p.append(bx((1.8, 0.1, 1.1), loc=(-3.6, -1.45, 3.9), rot=(0, 5, 0), color="enva_plank", b=0.02))
    ex(p, "Market_Stall_Hood", "Market stall made from a car bonnet laid across two drums under a canvas umbrella, "
       "selling jars, tools and rope. ~8 x 8 x 7.6 studs.")


BUILDERS = [("The_Lantern", the_lantern), ("Star_Shop", star_shop), ("Ozzie_Forge", ozzie_forge),
            ("Forge_Anvil", forge_anvil), ("Forge_Quench_Trough", forge_quench_trough), ("Forge_Workbench", forge_workbench),
            ("Hall_of_Classes", hall_of_classes), ("Lamplighters_Hall", lamplighters_hall), ("Ledger_Lectern", ledger_lectern),
            ("Colosseum_Wall_Straight", colosseum_wall_straight), ("Colosseum_Wall_Curve", colosseum_wall_curve),
            ("Colosseum_Gate", colosseum_gate), ("Colosseum_Stands", colosseum_stands), ("Colosseum_Brazier", colosseum_brazier),
            ("Noodle_Stall", noodle_stall), ("Bounty_Board", bounty_board), ("Market_Stall_Tarp", market_stall_tarp),
            ("Market_Stall_Hood", market_stall_hood), ("Lamp_Post_Pipe", lamp_post_pipe), ("Lamp_Post_Traffic", lamp_post_traffic),
            ("Fence_Scrap", fence_scrap), ("Fence_Pallet", fence_pallet), ("Crate_Wooden", crate_wooden), ("Crate_Stack", crate_stack),
            ("Barrel_Drum", barrel_drum), ("Barrel_Cluster", barrel_cluster), ("Barrel_Burn", barrel_burn),
            ("Shanty_Wall_Plain", shanty_wall_plain), ("Shanty_Wall_Window", shanty_wall_window), ("Shanty_Wall_Door", shanty_wall_door),
            ("Shanty_Roof", shanty_roof), ("Shanty_Deck", shanty_deck), ("Shanty_Stairs", shanty_stairs)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
