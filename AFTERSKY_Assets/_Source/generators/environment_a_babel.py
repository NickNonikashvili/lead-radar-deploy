"""AFTERSKY - Environment/Old_Babel (sunken megacity). Modular skyscraper floors (bay, corner, flooded,
concrete, broken top), fallen tower-crane jib bridges, cable lines, rooftop props and broken highway spans.
Tower modules: exterior face toward -Y, 13-stud storeys (slab 0-1, clear height 12), bays 24 wide x 16 deep.
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_a_babel.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_a_common import *

CAT = CAT_BABEL
STOREY = 13.0


# =====================================================================================================
# office interior bits
# =====================================================================================================
def office_desk(loc, rot=0, tipped=False, seed=0):
    d = [bx((4.0, 2.0, 0.15), loc=(0, 0, 2.5), color="enva_plywood", b=0.03),
         bx((0.12, 1.9, 2.4), loc=(-1.9, 0, 1.2), color="steel_dark", b=0.02),
         bx((0.12, 1.9, 2.4), loc=(1.9, 0, 1.2), color="steel_dark", b=0.02),
         bx((3.7, 0.08, 1.4), loc=(0, 0.85, 1.6), color="steel_dark", b=0.02),
         bx((1.1, 1.7, 2.0), loc=(1.25, -0.05, 1.3), color="enva_trim", b=0.03)]
    for i in range(3):
        d.append(bx((0.4, 0.05, 0.08), loc=(1.25, -0.92, 0.6 + i * 0.65), color="steel_light", b=0.01))
    if tipped:
        xf(d, loc=(0, 0, -1.0))
        xf(d, rot=(0, 0, 0))
        xf(d, rot=(-90, 0, 0), loc=(0, 0, 1.0))
    return xf(d, rot=(0, 0, rot), loc=loc)


def office_chair(loc, rot=0, fallen=False):
    c = [box((1.6, 1.6, 0.35), loc=(0, 0, 1.6), color="enva_seat_cloth", bevel=0.12, segments=2),
         box((1.5, 0.3, 1.7), loc=(0, 0.75, 2.6), rot=(-8, 0, 0), color="enva_seat_cloth", bevel=0.12, segments=2),
         cy(0.1, 1.2, loc=(0, 0, 0.9), color="steel_dark", segs=8, bev=False)]
    for k in range(5):
        a = math.radians(72 * k)
        c.append(bx((0.9, 0.12, 0.1), loc=(math.cos(a) * 0.45, math.sin(a) * 0.45, 0.3), rot=(0, 0, 72 * k), color="plastic_black", b=0.02))
        c.append(nob(sphere(0.1, loc=(math.cos(a) * 0.9, math.sin(a) * 0.9, 0.12), color="plastic_black", segs=6, rings=4)))
    if fallen:
        xf(c, rot=(0, 85, 0), loc=(0, 0, 0.8))
    return xf(c, rot=(0, 0, rot), loc=loc)


def ceiling_grid(x0, x1, y0, y1, z, seed=0, keep=0.45, hang=0.18, cables=3):
    """Suspended ceiling: T-bar grid fixed to the facade head / column, some tiles intact, some hanging
    down on one edge, most gone. z = underside of the grid."""
    rnd = random.Random(seed)
    out = []
    nx, ny = int(round((x1 - x0) / 4)), int(round((y1 - y0) / 4))
    sx, sy = (x1 - x0) / nx, (y1 - y0) / ny
    for i in range(nx + 1):
        x = x0 + i * sx
        if 0 < i < nx and rnd.random() < 0.25:          # a sagging, snapped runner
            L = (y1 - y0) * rnd.uniform(0.35, 0.6)
            out.append(bx((0.1, y1 - y0 - L, 0.16), loc=(x, y0 + (y1 - y0 - L) / 2, z), color="steel_light", b=0.01))
            o = bx((0.1, L, 0.16), loc=(0, L / 2, 0), color="steel_light", b=0.01)
            out += xf([o], rot=(-rnd.uniform(20, 45), 0, 0), loc=(x, y1 - L, z))
        else:
            out.append(bx((0.1, y1 - y0, 0.16), loc=(x, (y0 + y1) / 2, z), color="steel_light", b=0.01))
    for j in range(ny + 1):
        y = y0 + j * sy
        out.append(bx((x1 - x0, 0.1, 0.16), loc=((x0 + x1) / 2, y, z), color="steel_light", b=0.01))
    for i in range(nx):
        for j in range(ny):
            r = rnd.random()
            cx, cy_ = x0 + (i + 0.5) * sx, y0 + (j + 0.5) * sy
            if r < keep:
                out.append(bx((sx - 0.12, sy - 0.12, 0.06), loc=(cx, cy_, z + 0.05), color="plastic_white", b=0.01))
            elif r < keep + hang:
                t = bx((sx - 0.12, sy - 0.12, 0.06), loc=(0, -(sy - 0.12) / 2, 0), color="plastic_white", b=0.01)
                out += xf([t], rot=(rnd.uniform(40, 75), 0, 0), loc=(cx, cy_ + sy / 2 - 0.06, z))
    for i in range(cables):
        x = x0 + (rnd.randrange(nx) + 0.5) * sx
        y = y0 + (rnd.randrange(ny) + 0.5) * sy
        L = rnd.uniform(3, 6)
        out.append(nob(tube([(x, y, z + 0.4), (x + 0.3, y + 0.2, z - L * 0.5), (x + 0.1, y + 0.5, z - L)], radius=0.05,
                            color="plastic_black", segs=4, smooth=2)))
    out.append(bx((0.8, 0.5, 0.3), loc=(x + 0.1, y + 0.5, z - L - 0.1), rot=(20, 10, 0), color="plastic_white", b=0.03))
    return out


def paper_scatter(x0, x1, y0, y1, z, seed=0, n=8):
    rnd = random.Random(seed)
    return [bx((0.6, 0.85, 0.01), loc=(rnd.uniform(x0, x1), rnd.uniform(y0, y1), z + 0.01 + i * 0.002),
               rot=(rnd.uniform(-4, 4), rnd.uniform(-4, 4), rnd.uniform(0, 180)), color="paper", b=0.002) for i in range(n)]


# =====================================================================================================
# curtain-wall floor module
# =====================================================================================================
def curtain_floor(W=24.0, Dp=16.0, panes=None, seed=0, flooded=False, interior=True, ceiling=True, col=True, slab_=True):
    """One storey of a glass curtain-wall tower. Exterior face at y=-Dp/2 (toward -Y)."""
    rnd = random.Random(seed)
    p = []
    yf = -Dp / 2
    if slab_:
        p.append(bx((W, Dp, 1.0), loc=(0, 0, 0.5), color="enva_concrete", b=0.04))                    # slab
    p.append(bx((W, 0.45, 2.1), loc=(0, yf - 0.1, 1.0), color="enva_cladding", b=0.05))                 # spandrel
    p.append(bx((W, 0.6, 0.18), loc=(0, yf - 0.2, 2.05), color="enva_mullion", b=0.03))                  # sill transom
    p.append(bx((W, 0.6, 0.25), loc=(0, yf - 0.2, STOREY - 0.12), color="enva_mullion", b=0.03))        # head transom
    p.append(bx((W, 0.5, 0.14), loc=(0, yf - 0.18, 10.6), color="enva_mullion", b=0.02))                 # top-lite transom
    nb = int(W / 4)
    for i in range(nb + 1):
        x = -W / 2 + i * W / nb
        wdt = 0.18 if i in (0, nb) else 0.36
        xx = x + (0.09 if i == 0 else (-0.09 if i == nb else 0))
        p.append(bx((wdt, 0.7, STOREY - 2.0), loc=(xx, yf - 0.15, 2.0 + (STOREY - 2.0) / 2), color="enva_mullion", b=0.02))
        p.append(bx((wdt * 0.6, 0.25, STOREY - 2.0), loc=(xx, yf - 0.6, 2.0 + (STOREY - 2.0) / 2), color="enva_mullion", b=0.02))
    states = panes or [rnd.choice(["ok", "gone", "crack", "shard", "gone"]) for _ in range(nb)]
    for i, st in enumerate(states):
        xc = -W / 2 + (i + 0.5) * W / nb
        pw = W / nb - 0.36
        # vision pane (z 2.15 - 10.5)
        zc, ph = 6.33, 8.3
        if st in ("ok", "crack"):
            p.append(bx((pw, 0.06, ph), loc=(xc, yf - 0.15, zc), color="enva_glass_tower", b=0.005))
            if st == "crack":
                p += xf(crack_web((rnd.uniform(-0.8, 0.8), rnd.uniform(-2, 1)), pw, ph, rays=10, rings=4, seed=seed + i,
                                  thick=0.03), loc=(xc, yf - 0.15, zc))
        elif st == "shard":
            p += xf(shards(-pw / 2, pw / 2, -ph / 2, ph / 2, 0.0, color="enva_glass_tower", n=5, seed=seed * 7 + i),
                    loc=(xc, yf - 0.15, zc))
        # top lite (z 10.7 - 12.8)
        if (i + seed) % 3 != 1:
            p.append(bx((pw, 0.06, 2.0), loc=(xc, yf - 0.15, 11.72), color="enva_glass_tower", b=0.005))
    if flooded:
        # tide line: algae band + barnacle crust on the outside, kelp hanging, sludge on the slab
        p.append(bx((W + 0.05, 0.75, 1.6), loc=(0, yf - 0.2, 1.3), color="enva_algae", b=0.06))
        for i in range(int(W / 1.2)):
            x = -W / 2 + 0.6 + i * 1.2 + rnd.uniform(-0.3, 0.3)
            p.append(nob(ico(rnd.uniform(0.12, 0.22), loc=(x, yf - 0.6, rnd.uniform(0.6, 2.3)), color="enva_barnacle", subdiv=1,
                             scale=(1, 0.6, 1))))
        for i in range(7):
            x = -W / 2 + 1.5 + i * (W - 3) / 6 + rnd.uniform(-0.5, 0.5)
            L = rnd.uniform(3, 7)
            p.append(nob(tube([(x, yf - 0.55, STOREY - 0.3), (x + 0.3, yf - 0.7, STOREY - 0.3 - L * 0.5),
                               (x - 0.2, yf - 0.65, STOREY - 0.3 - L)], radius=[0.12, 0.09, 0.03], color="kelp", segs=5, smooth=3, flat=0.35)))
        for i in range(5):
            p.append(moss((rnd.uniform(-W / 2 + 2, W / 2 - 2), rnd.uniform(-Dp / 2 + 1, Dp / 2 - 2), 1.0),
                          (rnd.uniform(2, 4), rnd.uniform(1.5, 3), 0.15), seed=seed + i, color="enva_algae"))
        p.append(ash_drift((-3, 0, 1.0), (10, 6, 0.4), seed=seed + 9, color="mud"))
    if col:
        p.append(bx((1.8, 1.8, STOREY - 1.0), loc=(0, Dp / 2 - 3.0, 1.0 + (STOREY - 1.0) / 2), color="enva_concrete_old", b=0.05))
    if interior:
        p += office_desk((-6.5, -2.5, 1.0), rot=8, tipped=(seed % 2 == 0), seed=seed)
        p += office_desk((6.0, 1.5, 1.0), rot=-12, seed=seed + 1)
        p += office_chair((3.0, -2.5, 1.0), rot=40, fallen=True)
        p += office_chair((-2.5, 3.0, 1.0), rot=-70)
        p.append(bx((1.5, 1.4, 4.2), loc=(-10.0, 5.5, 3.1), rot=(0, 0, 4), color="enva_trailer_grey", b=0.04))   # filing cabinet
        for i in range(4):
            p.append(bx((1.1, 0.05, 0.1), loc=(-10.0, 4.78, 1.8 + i * 0.95), rot=(0, 0, 4), color="steel_light", b=0.01))
        p += paper_scatter(-9, 9, -6, 6, 1.0, seed=seed, n=10)
        p.append(ash_drift((4, 4, 1.0), (7, 5, 0.3), seed=seed + 3))
    if ceiling:
        p += ceiling_grid(-W / 2 + 0.2, W / 2 - 0.2, yf + 0.3, Dp / 2 - 0.2, STOREY - 0.75, seed=seed)
    # weathering on the facade
    p.append(moss((rnd.uniform(-9, 9), yf - 0.2, 0.9), (3.0, 0.9, 0.2), seed=seed + 20, rot=(90, 0, 0)))
    return p


def tower_floor_bay():
    p = curtain_floor(panes=["ok", "gone", "crack", "shard", "gone", "ok"], seed=3)
    report(p, "Babel_Tower_Floor_Bay")
    K.export_asset(p, "Babel_Tower_Floor_Bay", CAT, origin="bottom",
                   notes="Curtain-wall storey module 24 W x 16 D x 13 H studs (slab z 0-1, glass face at -Y). "
                         "Stack every 13 studs; tile side by side every 24 studs. Rotate the stack to tilt the tower.",
                   roblox="Anchored. Broken panes are open (players can climb in). Collide with slab/mullions only.")


def ex(p, name, notes, roblox="Anchored static prop.", **kw):
    cleanup_scene(p)
    report(p, name)
    return K.export_asset(p, name, CAT, origin="bottom", notes=notes, roblox=roblox, **kw)


def tower_floor_corner():
    p = curtain_floor(W=16.0, Dp=16.0, panes=["gone", "ok", "crack", "shard"], seed=4, interior=False, ceiling=True, col=False)
    side = curtain_floor(W=16.0, Dp=16.0, panes=["ok", "gone", "gone", "crack"], seed=5, interior=False, ceiling=False, col=False, slab_=False)
    xf(side, rot=(0, 0, -90))
    p += side
    p += office_desk((2.0, 3.0, 1.0), rot=35, tipped=True)
    p += office_chair((-2.5, -1.5, 1.0), rot=120, fallen=True)
    p += paper_scatter(-6, 6, -6, 6, 1.0, seed=6, n=8)
    p.append(bx((1.8, 1.8, STOREY - 1.0), loc=(5.5, 5.5, 1.0 + (STOREY - 1.0) / 2), color="enva_concrete_old", b=0.05))
    p.append(ash_drift((-3.0, 2.0, 1.0), (6, 5, 0.3), seed=7))
    ex(p, "Babel_Tower_Floor_Corner", "Curtain-wall corner storey 16 x 16 x 13 studs with glass on -Y and -X. "
       "Pairs with Babel_Tower_Floor_Bay (24 x 16).", roblox="Anchored tower module. Stack every 13 studs.")


def tower_floor_flooded():
    p = curtain_floor(panes=["gone", "shard", "gone", "gone", "shard", "gone"], seed=8, flooded=True)
    ex(p, "Babel_Tower_Floor_Flooded", "Flooded lower storey 24 x 16 x 13 studs: glass gone, algae tide band and "
       "barnacle crust on the spandrel, hanging kelp, silt and algae on the slab. Sink the slab below the water line.",
       roblox="Anchored tower module (water itself is Roblox Terrain water).")


def tower_floor_concrete():
    rnd = random.Random(9)
    p = []
    W, Dp = 24.0, 16.0
    yf = -Dp / 2
    p.append(bx((W, Dp, 1.0), loc=(0, 0, 0.5), color="enva_concrete", b=0.04))
    # punched concrete facade: piers + spandrel + head band
    p.append(bx((W, 1.0, 3.2), loc=(0, yf + 0.5, 2.6), color="enva_concrete_old", b=0.05))
    p.append(bx((W, 1.0, 2.6), loc=(0, yf + 0.5, STOREY - 1.3), color="enva_concrete_old", b=0.05))
    for i in range(5):
        x = -W / 2 + i * W / 4
        wdt = 1.2 if i in (0, 4) else 2.4
        p.append(bx((wdt, 1.0, STOREY - 5.8), loc=(x + (0.6 if i == 0 else (-0.6 if i == 4 else 0)), yf + 0.5, 4.2 + (STOREY - 5.8) / 2),
                    color="enva_concrete_old", b=0.05))
    p.append(bx((W, 1.4, 0.35), loc=(0, yf + 0.2, 4.15), color="enva_concrete", b=0.04))      # sills
    for i in range(4):
        xc = -W / 2 + (i + 0.5) * W / 4
        st = ["shard", "ok", "gone", "crack"][i]
        p += window_frame(3.6, 6.8, "enva_mullion", depth=0.3, bar=0.15, loc=(xc, yf + 0.6, 7.6), mullions=1)
        if st == "ok":
            p.append(bx((3.4, 0.06, 6.6), loc=(xc, yf + 0.6, 7.6), color="enva_glass_grime", b=0))
        elif st == "crack":
            p.append(bx((3.4, 0.06, 6.6), loc=(xc, yf + 0.6, 7.6), color="enva_glass_tower", b=0))
            p += xf(crack_web((0.3, -0.5), 3.4, 6.6, rays=9, rings=3, seed=10 + i), loc=(xc, yf + 0.6, 7.6))
        elif st == "shard":
            p += xf(shards(-1.7, 1.7, -3.3, 3.3, 0.0, color="enva_glass_grime", n=4, seed=11 + i), loc=(xc, yf + 0.6, 7.6))
    # exposed rebar where the facade spalled, stains, moss
    for i in range(4):
        p.append(rebar((rnd.uniform(-10, 10), yf, STOREY - 0.4), (0, -0.3, -1), rnd.uniform(0.8, 1.8), seed=i))
    p.append(moss((-5.0, yf - 0.05, 4.4), (4.0, 1.2, 0.25), seed=12))
    p.append(moss((8.0, yf + 0.3, STOREY - 0.05), (5.0, 1.0, 0.3), seed=13))
    p.append(bx((1.8, 1.8, STOREY - 1.0), loc=(0, Dp / 2 - 3.0, 1.0 + (STOREY - 1.0) / 2), color="enva_concrete_old", b=0.05))
    p += office_desk((-6.0, 0.0, 1.0), rot=-20, tipped=True)
    p += office_chair((5.0, -2.5, 1.0), rot=10)
    for i in range(6):
        p.append(rock(rnd.uniform(0.4, 0.9), loc=(rnd.uniform(-8, 8), rnd.uniform(-5, 5), 1.2), color="enva_concrete_old", seed=20 + i, scale=(1, 1, 0.6)))
    p += ceiling_grid(-W / 2 + 0.2, W / 2 - 0.2, yf + 1.0, Dp / 2 - 0.2, STOREY - 0.75, seed=14, keep=0.3)
    p += paper_scatter(-9, 9, -6, 6, 1.0, seed=15, n=8)
    ex(p, "Babel_Tower_Floor_Concrete", "Older concrete-frame office storey 24 x 16 x 13 studs with four punched windows "
       "(one intact, one cracked, two broken), spalled rebar, rubble. Mix with the curtain-wall bays for variety.",
       roblox="Anchored tower module.")


def tower_top_broken():
    rnd = random.Random(16)
    p = []
    W, Dp = 24.0, 16.0
    yf = -Dp / 2
    jag = [(-W / 2, -Dp / 2), (W / 2, -Dp / 2), (W / 2, Dp / 2 - 3), (8, Dp / 2 - 1.5), (4.5, Dp / 2), (0, Dp / 2 - 2.5),
           (-4, Dp / 2 - 0.5), (-8.5, Dp / 2 - 2.8), (-W / 2, Dp / 2 - 1)]
    p.append(slab(jag, thickness=1.0, loc=(0, 0, 0.5), color="enva_concrete", name="slab"))
    p.append(bx((W, 0.45, 2.1), loc=(0, yf - 0.1, 1.0), color="enva_cladding", b=0.05))
    # snapped mullions, some bent outward
    for i in range(7):
        x = -W / 2 + i * W / 6
        h = rnd.uniform(1.5, 9.0)
        m = bx((0.36, 0.7, h), loc=(0, 0, h / 2), color="enva_mullion", b=0.02)
        K.move(m, rot=(rnd.uniform(-35, 5), rnd.uniform(-10, 10), 0), loc=(x, yf - 0.15, 2.0))
        p.append(m)
    for i in range(3):
        p += xf(shards(-1.7, 1.7, -1.0, 1.0, 0.0, color="enva_glass_tower", n=2, seed=17 + i), loc=(-8 + i * 8, yf - 0.15, 3.2))
    # column stumps with rebar cages
    for (x, y) in ((-6.0, 3.0), (6.0, 3.0)):
        h = rnd.uniform(3.0, 6.0)
        p.append(bx((1.8, 1.8, h), loc=(x, y, 1.0 + h / 2), color="enva_concrete_old", b=0.05))
        for k in range(4):
            dx, dy = (-0.6 if k % 2 else 0.6), (-0.6 if k < 2 else 0.6)
            p.append(rebar((x + dx, y + dy, 1.0 + h), (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), 1), rnd.uniform(1.5, 3.0), seed=k + int(x)))
    # collapsed slab of the floor above, hinged on rebar, one edge on the floor
    up = slab([(-7, -5), (7, -5.5), (6.5, 5), (0, 6), (-6.5, 4.5)], thickness=0.9, color="enva_concrete", name="fallen")
    K.move(up, rot=(0, -28, 8), loc=(2.0, 1.0, 4.2))
    p.append(up)
    for i in range(6):
        p.append(rebar((8.0 + rnd.uniform(-0.5, 0.5), rnd.uniform(-4, 4), 7.4), (0.4, 0, 1), rnd.uniform(1.0, 2.5), seed=30 + i))
    for i in range(8):
        a = (jag[3 + i % 5])
        p.append(rebar((a[0] + rnd.uniform(-1, 1), a[1], 0.6), (0, 1, rnd.uniform(-0.6, 0.3)), rnd.uniform(1.0, 2.2), seed=40 + i))
    for i in range(10):
        p.append(rock(rnd.uniform(0.4, 1.1), loc=(rnd.uniform(-10, 10), rnd.uniform(-6, 6), 1.3), color=rnd.choice(["enva_concrete_old", "enva_concrete"]),
                      seed=50 + i, scale=(1, 1, 0.6)))
    for i in range(3):
        x = rnd.uniform(-9, 9)
        p.append(nob(tube([(x, yf + 0.5, 1.0), (x + 0.5, yf - 0.6, 0.0), (x + 0.4, yf - 0.9, -3.5)], radius=0.06, color="copper", segs=4, smooth=2)))
    p.append(ash_drift((-4.0, -1.0, 1.0), (8, 6, 0.5), seed=60))
    p.append(moss((7, -4, 1.0), (5, 3, 0.3), seed=61))
    ex(p, "Babel_Tower_Top_Broken", "Broken skyscraper top 24 x 16 studs: jagged slab, snapped and bent mullions, "
       "rebar-caged column stumps, a collapsed upper slab ramp, rubble, dangling copper cable.",
       roblox="Anchored. Place on top of a floor stack; the fallen slab is a climbable ramp.")


# =====================================================================================================
# TOWER CRANE PIECES
# =====================================================================================================
def lattice(L, w=3.2, h=3.2, bay=2.0, chord_r=0.17, lace_r=0.07, color="enva_hazard", tri=True, broken=0.0, seed=0):
    """Triangular (tri) or square lattice girder along +X from -L/2..L/2, base on z=0."""
    rnd = random.Random(seed)
    p = []
    if tri:
        chords = [(-w / 2, chord_r), (w / 2, chord_r), (0.0, h)]
    else:
        chords = [(-w / 2, chord_r), (w / 2, chord_r), (w / 2, h), (-w / 2, h)]
    x0, x1 = -L / 2, L / 2
    for (y, z) in chords:
        if broken and z > 1:
            xa = x1 - broken
            p.append(nob(tube([(x0, y, z), (xa, y, z), (xa + broken * 0.5, y + rnd.uniform(-0.6, 0.6), z - broken * 0.3)], radius=chord_r, color=color, segs=8)))
        else:
            p.append(nob(tube([(x0, y, z), (x1, y, z)], radius=chord_r, color=color, segs=8)))
    n = int(L / bay)
    faces = [(chords[k], chords[(k + 1) % len(chords)]) for k in range(len(chords))]
    for i in range(n):
        xa = x0 + i * bay
        xb = xa + bay
        if broken and xb > x1 - broken:
            continue
        for fi, (a, b) in enumerate(faces):
            if i % 2:
                pa, pb = (xa, a[0], a[1]), (xb, b[0], b[1])
            else:
                pa, pb = (xa, b[0], b[1]), (xb, a[0], a[1])
            p.append(nob(tube([pa, pb], radius=lace_r, color=color, segs=5)))
        for (a, b) in faces[:1]:
            p.append(nob(tube([(xa, a[0], a[1]), (xa, b[0], b[1])], radius=lace_r, color=color, segs=5)))
    return p


def crane_jib_bridge():
    rnd = random.Random(70)
    p = lattice(40.0, w=3.4, h=3.6, bay=2.5, broken=3.5, seed=70)
    # walkway grating along the bottom chords + trolley rails
    for i in range(16):
        p.append(bx((2.3, 2.9, 0.08), loc=(-18.5 + i * 2.35, 0, 0.42), rot=(0, 0, rnd.uniform(-1, 1)), color="enva_galv", b=0))
    for sy in (-1, 1):
        p.append(bx((36.5, 0.2, 0.25), loc=(-1.6, sy * 1.3, 0.2), color="steel_dark", b=0.02))
    # trolley with a hook block hanging on cables
    p.append(bx((2.4, 3.6, 0.8), loc=(-6.0, 0, -0.25), color="enva_hazard", b=0.06))
    for sx in (-0.8, 0.8):
        for sy in (-1.3, 1.3):
            p.append(nob(cyl(0.3, 0.2, loc=(-6.0 + sx, sy, 0.15), rot=(90, 0, 0), color="steel_dark", segs=10)))
    for sy in (-0.3, 0.3):
        p.append(nob(tube([(-6.0, sy, -0.6), (-6.0, sy * 0.8, -6.2)], radius=0.04, color="steel_dark", segs=4)))
    p.append(bx((1.2, 0.8, 1.4), loc=(-6.0, 0, -6.8), color="enva_hazard", b=0.08))
    p.append(nob(torus(0.45, 0.14, loc=(-6.0, 0, -8.0), rot=(90, 0, 0), color="steel_dark", seg=12, seg2=6, arc=260)))
    p.append(cy(0.12, 0.8, loc=(-6.0, 0, -7.6), color="steel_dark", segs=6, bev=False))
    # bent tip of the jib at +X, mangled; plate at -X where it tore from the slewing unit
    p.append(bx((0.5, 3.8, 3.8), loc=(-20.0, 0, 1.9), color="enva_hazard", b=0.05))
    for i in range(4):
        p.append(bx((0.3, 0.6, 0.6), loc=(-20.3, -1.4 + (i % 2) * 2.8, 0.6 + (i // 2) * 2.6), color="steel_dark", b=0.03))
    p.append(nob(tube([(18.5, 1.2, 0.5), (19.6, 1.8, -0.2), (20.2, 2.4, -1.0)], radius=0.12, color="enva_hazard", segs=6)))
    xf(p, rot=(6, 0, 0))
    zmin = min((o.matrix_world @ v.co).z for o in p for v in o.data.vertices)
    xf(p, loc=(0, 0, -zmin))
    ex(p, "Babel_Crane_Jib_Bridge", "Fallen tower-crane jib used as a rooftop bridge: 40-stud triangular lattice "
       "(3.4 wide x 3.6 tall) with a grating walkway, trolley and dangling hook block, torn base plate and bent tip. "
       "Rolled 6 deg.", roblox="Anchored. Walk on the grating (z~0.5 above the chords); hook block is a grapple point.")


def crane_slewing_cab():
    p = []
    p += xf(lattice(8.0, w=5.0, h=5.0, bay=2.0, tri=False, color="enva_hazard"), rot=(0, -90, 0), loc=(2.585, 0, 4.0))
    p.append(cy(3.0, 1.2, loc=(0, 0, 8.6), color="enva_hazard", segs=20))
    p.append(nob(torus(3.0, 0.15, loc=(0, 0, 8.0), color="steel_dark", seg=20, seg2=4)))
    p.append(bx((8.0, 5.6, 1.0), loc=(-1.5, 0, 9.7), color="enva_hazard", b=0.06))
    # operator cab
    p.append(box((3.4, 3.0, 3.4), loc=(4.0, -2.0, 11.6), color="enva_trailer_white", bevel=0.2, segments=2))
    p += window_frame(3.0, 2.4, "steel_dark", depth=0.15, bar=0.15, loc=(5.72, -2.0, 11.9), rot=(0, 0, 90))
    p.append(xf([crack_web((0.3, 0.2), 2.8, 2.2, rays=8, rings=3, seed=71, plane="YZ")], loc=(5.75, -2.0, 11.9))[0] if False else
             bx((0.06, 2.8, 2.2), loc=(5.74, -2.0, 11.9), color="enva_glass_grime", b=0))
    p += xf(shards(-1.3, 1.3, -1.0, 1.0, 0.0, n=3, seed=72), rot=(0, 0, 90), loc=(4.0, -3.52, 11.9))
    p.append(bx((2.8, 0.06, 2.2), loc=(4.0, -3.52, 11.9), color="soot", b=0))
    # A-frame cat head + counter-jib with concrete counterweights
    for sy in (-1.6, 1.6):
        p.append(nob(tube([(-3.5, sy, 10.2), (0.0, sy * 0.4, 17.5)], radius=0.25, color="enva_hazard", segs=8)))
        p.append(nob(tube([(3.0, sy, 10.2), (0.0, sy * 0.4, 17.5)], radius=0.25, color="enva_hazard", segs=8)))
    p.append(bx((1.2, 1.6, 1.0), loc=(0, 0, 17.8), color="enva_hazard", b=0.06))
    p += xf(lattice(8.0, w=3.0, h=1.8, bay=2.0, tri=False, color="enva_hazard"), loc=(-8.5, 0, 9.8))
    for i in range(3):
        p.append(bx((1.3, 3.4, 2.6), loc=(-10.0 + i * 1.4, 0, 9.0), rot=(0, (i - 1) * 3, 0), color="enva_concrete_old", b=0.08))
    p.append(nob(tube([(0, 0, 17.8), (-12.0, 0, 11.6)], radius=0.06, color="steel_dark", segs=4)))
    p.append(nob(tube([(0, 0, 17.8), (8.0, 0.5, 11.0), (8.5, 0.6, 9.0)], radius=0.06, color="steel_dark", segs=4)))     # snapped pendant
    p.append(bx((2.0, 1.4, 1.8), loc=(-4.5, 1.8, 11.1), color="steel_dark", b=0.08))          # winch house
    p.append(nob(cyl(0.7, 2.0, loc=(-4.5, -1.0, 11.0), rot=(90, 0, 0), color="steel", segs=12)))
    p.append(ash_drift((-2.0, 0.0, 10.2), (4.0, 3.0, 0.3), seed=73))
    ex(p, "Babel_Crane_Slewing_Cab", "Tower-crane head: top mast section, slewing ring, operator cab (broken glass), "
       "A-frame cat head, counter-jib with concrete counterweights, snapped pendants. ~23 x 6 x 18.5 studs.",
       roblox="Anchored. Sits on Babel_Crane_Mast_Segment stacks; the jib bridge tore off the +X side.")


def crane_mast_segment():
    p = []
    p += xf(lattice(20.0, w=6.0, h=6.0, bay=2.5, chord_r=0.25, lace_r=0.09, tri=False, color="enva_hazard"), rot=(0, -90, 0), loc=(3.125, 0, 10.0))
    xf(p, loc=(0, -0.0, 0))
    zmin = min((o.matrix_world @ v.co).z for o in p for v in o.data.vertices)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.append(bx((0.8, 0.8, 0.5), loc=(sx * 3.0, sy * 3.0, 0.25), color="steel_dark", b=0.04))
            p.append(bx((0.8, 0.8, 0.5), loc=(sx * 3.0, sy * 3.0, 19.75), color="steel_dark", b=0.04))
    for i in range(18):                                              # internal ladder
        p.append(cy(0.05, 1.0, loc=(0, 2.0, 0.8 + i * 1.05), rot=(0, 90, 0), color="steel", segs=5, bev=False))
    for sx in (-0.5, 0.5):
        p.append(bx((0.1, 0.1, 19.0), loc=(sx, 2.0, 9.8), color="steel", b=0))
    for z in (6.5, 13.0):
        p.append(bx((2.6, 2.6, 0.12), loc=(-1.4, 1.4, z), color="enva_galv", b=0))
    ex(p, "Babel_Crane_Mast_Segment", "Tower-crane mast section 6.5 x 6.5 x 20 studs: square lattice, splice plates, "
       "internal ladder and rest platforms. Stack every 20 studs; tilt the stack for a leaning crane.",
       roblox="Anchored. The ladder is climbable.")


def cable_line():
    p = []
    L = 38.0
    for sx in (-1, 1):
        x = sx * L / 2
        p.append(bx((1.2, 1.2, 0.4), loc=(x, 0, 0.2), color="enva_concrete_old", b=0.05))
        p.append(cy(0.25, 9.0, loc=(x, 0, 4.7), color="enva_galv_rusty", segs=10, bev=False))
        p.append(bx((0.3, 5.0, 0.35), loc=(x, 0, 8.6), color="enva_galv_rusty", b=0.03))
        for y in (-2.0, 0.0, 2.0):
            for k in range(3):
                p.append(nob(cyl(0.22 - k * 0.02, 0.12, loc=(x, y, 8.9 + k * 0.16), color="plastic_white" if k % 2 else "glass_green", segs=10)))
        p.append(nob(tube([(x, 0, 8.4), (x - sx * 3.0, 0, 0.4)], radius=0.04, color="steel_dark", segs=4)))
        p.append(bx((0.6, 0.6, 0.3), loc=(x - sx * 3.0, 0, 0.15), color="enva_concrete_old", b=0.03))
    for (y, sag, r) in ((-2.0, 2.4, 0.09), (0.0, 3.0, 0.11), (2.0, 2.2, 0.09)):
        p.append(nob(tube(catenary((-L / 2, y, 9.3), (L / 2, y, 9.3), sag, n=20), radius=r, color="copper" if y == 0 else "plastic_black", segs=6)))
    for i in range(3):                                               # rag tags and a snagged bag on the line
        t = 0.3 + i * 0.2
        x = -L / 2 + L * t
        z = 9.3 - 3.0 * 4 * t * (1 - t)
        p.append(hanging_strip((x, 0, z - 0.05), 1.0 + i * 0.3, 0.2, ["cloth_grey", "enva_cloth_red", "enva_canvas"][i], seed=80 + i))
    ex(p, "Babel_Cable_Line", "Rooftop cable line: two pipe poles with insulator crossarms and guy wires, three "
       "sagging cables spanning 38 studs (centre cable copper). ~40 x 5 x 10 studs.",
       roblox="Anchored. Use the centre cable path for a zipline (attachments at the insulators).")


# =====================================================================================================
# ROOFTOP PROPS
# =====================================================================================================
def rooftop_water_tank():
    p = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            p += ibeam(sx * 3.2, sy * 3.2, 0.0, 7.0, color="enva_frame", w=0.6)
            p.append(bx((1.2, 1.2, 0.3), loc=(sx * 3.2, sy * 3.2, 0.15), color="enva_concrete_old", b=0.03))
    for z in (2.5, 5.5):
        for sy in (-1, 1):
            p.append(nob(tube([(-3.2, sy * 3.2, z - 2.0), (3.2, sy * 3.2, z)], radius=0.07, color="enva_frame", segs=4)))
            p.append(nob(tube([(sy * 3.2, -3.2, z - 2.0), (sy * 3.2, 3.2, z)], radius=0.07, color="enva_frame", segs=4)))
    p.append(bx((8.0, 8.0, 0.5), loc=(0, 0, 7.25), color="enva_frame", b=0.04))
    for i in range(9):
        p.append(bx((8.4, 0.75, 0.2), loc=(0, -3.6 + i * 0.9, 7.6), color="enva_sleeper", b=0.02))
    # stave tank
    p.append(lathe([(3.5, 7.7), (3.75, 8.2), (3.9, 11.0), (3.75, 14.0), (3.6, 14.4)], color="enva_plank_dark", segs=28))
    for z in (8.4, 9.4, 10.4, 11.4, 12.4, 13.4):
        r = 3.75 + 0.15 * math.sin((z - 7.7) / 6.7 * math.pi)
        p.append(nob(torus(r + 0.05, 0.06, loc=(0, 0, z), color="iron", seg=28, seg2=3)))
    p.append(lathe([(3.85, 14.3), (4.0, 14.45), (0.6, 16.6), (0.25, 16.8), (0.0, 16.85)], color="enva_galv_rusty", segs=16))
    p.append(nob(sphere(0.3, loc=(0, 0, 17.0), color="enva_galv_rusty", segs=8, rings=5)))
    p.append(bx((1.2, 0.2, 1.0), loc=(0, -3.2, 15.2), rot=(-30, 0, 0), color="enva_galv_rusty", b=0.02))
    # ladder, pipes, overflow stain
    for sx in (-0.5, 0.5):
        p.append(bx((0.12, 0.15, 15.5), loc=(4.2 + 0.0, sx, 7.75), color="iron", b=0))
    for i in range(15):
        p.append(cy(0.05, 1.0, loc=(4.2, 0, 0.6 + i * 1.0), rot=(90, 0, 0), color="iron", segs=5, bev=False))
    p.append(nob(tube([(1.0, 1.0, 7.7), (1.0, 1.0, 1.0), (2.5, 1.0, 0.4)], radius=0.25, color="rust", segs=8)))
    p.append(nob(tube([(-1.5, -1.0, 7.7), (-1.5, -1.0, 0.4)], radius=0.18, color="rust", segs=8)))
    p.append(moss((0, 0, 14.6), (3.0, 3.0, 0.3), seed=90, rot=(0, 18, 0)))
    ex(p, "Babel_Rooftop_Water_Tank", "Rooftop wooden water tank: hooped stave barrel with a conical tin cap on a steel "
       "stand and sleeper deck, ladder and pipes. ~9 x 8 x 17 studs.", roblox="Anchored rooftop prop. Ladder climbable.")


def rooftop_ac_unit():
    p = []
    p.append(bx((9.0, 4.6, 0.5), loc=(0, 0, 0.25), color="steel_dark", b=0.04))
    p.append(box((8.6, 4.2, 4.0), loc=(0, 0, 2.5), color="enva_trailer_grey", bevel=0.12, segments=2))
    for sy in (-1, 1):
        for i in range(14):
            p.append(bx((2.6, 0.12, 0.12), loc=(-2.4, sy * 2.15, 1.2 + i * 0.22), rot=(sy * 30, 0, 0), color="steel_dark", b=0))
        p.append(bx((3.2, 0.1, 3.4), loc=(2.0, sy * 2.12, 2.5), color="enva_trailer_grey", b=0.02))
        p += rivet_row((0.5, sy * 2.2, 4.2), (3.5, sy * 2.2, 4.2), 6, axis="Y", r=0.05)
    for x in (-2.2, 2.2):
        p.append(nob(cyl(1.6, 0.4, loc=(x, 0, 4.7), color="enva_trailer_grey", segs=20)))
        p.append(nob(cyl(1.45, 0.1, loc=(x, 0, 4.92), color="soot", segs=20)))
        for k in range(4):
            p.append(bx((1.3, 0.35, 0.05), loc=(x + math.cos(math.radians(k * 90 + 20)) * 0.7, math.sin(math.radians(k * 90 + 20)) * 0.7, 4.9),
                        rot=(15, 0, k * 90 + 20), color="steel", b=0))
        for r in (0.5, 1.0, 1.5):
            p.append(nob(torus(r, 0.03, loc=(x, 0, 5.0), color="steel_dark", seg=16, seg2=3)))
        for k in range(4):
            p.append(bx((3.0, 0.05, 0.05), loc=(x, 0, 5.02), rot=(0, 0, k * 45), color="steel_dark", b=0))
    p.append(nob(tube([(4.3, 0.0, 2.0), (5.5, 0.0, 2.0), (5.5, 0.0, 0.1)], radius=0.9, color="enva_galv", segs=4)))
    p.append(nob(tube([(-4.0, 1.0, 1.0), (-5.0, 1.5, 0.6), (-5.6, 2.5, 0.3)], radius=0.08, color="copper", segs=5)))
    p.append(ash_drift((-1.0, 0.5, 4.5), (3.0, 2.5, 0.25), seed=91))
    ex(p, "Babel_Rooftop_AC_Unit", "Rooftop packaged HVAC unit 9 x 4.6 x 5 studs: louvred coil sides, two fan grilles, "
       "duct elbow into the roof.", roblox="Anchored rooftop prop.")


def rooftop_antenna():
    p = []
    H = 22.0
    legs = []
    for k in range(3):
        a = math.radians(90 + 120 * k)
        legs.append(a)
        p.append(nob(tube([(math.cos(a) * 2.0, math.sin(a) * 2.0, 0.0), (math.cos(a) * 0.45, math.sin(a) * 0.45, H)], radius=0.12, color="enva_galv", segs=6)))
        p.append(bx((0.8, 0.8, 0.3), loc=(math.cos(a) * 2.0, math.sin(a) * 2.0, 0.15), color="enva_concrete_old", b=0.03))
    for i in range(10):
        z0, z1 = i * H / 10, (i + 1) * H / 10
        for k in range(3):
            a, b = legs[k], legs[(k + 1) % 3]
            r0 = 2.0 - 1.55 * z0 / H
            r1 = 2.0 - 1.55 * z1 / H
            pa = (math.cos(a) * r0, math.sin(a) * r0, z0) if i % 2 else (math.cos(b) * r0, math.sin(b) * r0, z0)
            pb = (math.cos(b) * r1, math.sin(b) * r1, z1) if i % 2 else (math.cos(a) * r1, math.sin(a) * r1, z1)
            p.append(nob(tube([pa, pb], radius=0.05, color="enva_galv", segs=4)))
    for (z, yaw, r) in ((14.0, 30, 1.4), (10.0, 200, 1.1)):
        d = [nob(lathe([(0.0, 0.0), (r * 0.5, 0.06), (r, 0.35), (r * 0.98, 0.38), (0.0, 0.1)], color="plastic_white", segs=16)),
             nob(tube([(0, 0, 0.1), (0, 0, r * 0.9)], radius=0.04, color="steel", segs=4))]
        xf(d, rot=(0, 90, 0))
        xf(d, rot=(0, 10, yaw), loc=(math.cos(math.radians(yaw)) * 1.0, math.sin(math.radians(yaw)) * 1.0, z))
        p += d
    for k in range(3):
        a = math.radians(30 + 120 * k)
        p.append(bx((0.5, 0.25, 2.4), loc=(math.cos(a) * 0.9, math.sin(a) * 0.9, 18.5), rot=(0, 0, 30 + 120 * k + 90), color="plastic_white", b=0.04))
    p.append(cy(0.06, 3.0, loc=(0, 0, H + 1.5), color="steel", segs=5, bev=False))
    p.append(nob(sphere(0.25, loc=(0, 0, H + 3.0), color="enva_lens_red", segs=8, rings=5)))
    for k in range(3):
        a = math.radians(90 + 120 * k + 60)
        p.append(nob(tube([(0, 0, H * 0.7), (math.cos(a) * 9.0, math.sin(a) * 9.0, 0.1)], radius=0.025, color="steel_dark", segs=3)))
        p.append(bx((0.6, 0.6, 0.25), loc=(math.cos(a) * 9.0, math.sin(a) * 9.0, 0.12), color="enva_concrete_old", b=0.02))
    p.append(nob(tube([(0.3, 0.2, 14.0), (0.4, 0.3, 6.0), (0.3, 0.2, 0.2)], radius=0.06, color="plastic_black", segs=4)))
    ex(p, "Babel_Rooftop_Antenna", "Rooftop lattice antenna mast 22 studs (+3 tip) with two dishes, panel antennas, "
       "dead red aviation lamp and three guy wires to concrete anchors (span ~18 studs).", roblox="Anchored rooftop prop.")


def rooftop_billboard():
    rnd = random.Random(95)
    p = []
    W, H = 24.0, 10.0
    zb = 9.0
    for x in (-7.0, 7.0):
        p += ibeam(x, 0.6, 0.0, zb + H, color="enva_frame", w=0.8)
        p.append(bx((1.6, 1.6, 0.4), loc=(x, 0.6, 0.2), color="enva_concrete_old", b=0.04))
        p.append(nob(tube([(x - 3.0, 0.6, 0.3), (x, 0.6, 6.0)], radius=0.12, color="enva_frame", segs=5)))
        p.append(nob(tube([(x + 3.0, 0.6, 0.3), (x, 0.6, 6.0)], radius=0.12, color="enva_frame", segs=5)))
    for z in (zb, zb + H / 2, zb + H):
        p.append(bx((W, 0.4, 0.4), loc=(0, 0.4, z), color="enva_frame", b=0.03))
    # face panels: layered paper peeling, no text
    p.append(bx((W, 0.15, H), loc=(0, 0.1, zb + H / 2), color="enva_trailer_grey", b=0.02))
    cols = ["paper", "enva_sign_blue", "enva_sign_red", "enva_sign_yellow", "enva_canvas", "enva_sign_green"]
    for i in range(10):
        x = rnd.uniform(-W / 2 + 1.5, W / 2 - 1.5)
        z = zb + rnd.uniform(1.5, H - 1.5)
        p.append(bx((rnd.uniform(2.5, 6.0), 0.03, rnd.uniform(2.0, 4.0)), loc=(x, -0.0 - i * 0.012, z), rot=(0, rnd.uniform(-3, 3), 0), color=rnd.choice(cols), b=0))
    for i in range(4):
        st = sheet(rnd.uniform(1.0, 2.0), rnd.uniform(2.0, 4.0), nx=3, ny=5, thickness=0.02, color=rnd.choice(cols),
                   shape=lambda u, v: (0, -0.8 * v * v, 0))
        K.move(st, rot=(0, 0, rnd.uniform(-10, 10)), loc=(rnd.uniform(-10, 10), -0.15, zb + rnd.uniform(5, H)))
        p.append(st)
    # catwalk + dead lamps on arms
    p.append(bx((W, 2.0, 0.12), loc=(0, -1.2, zb - 0.3), color="enva_galv", b=0))
    for i in range(7):
        x = -W / 2 + 0.2 + i * (W - 0.4) / 6
        p.append(cy(0.05, 2.2, loc=(x, -2.1, zb + 0.8), color="steel_dark", segs=4, bev=False))
        p.append(nob(tube([(x, -0.2, zb - 0.3), (x, -2.1, zb - 0.3)], radius=0.06, color="steel_dark", segs=4)))
    p.append(cy(0.05, W, loc=(0, -2.1, zb + 1.9), rot=(0, 90, 0), color="steel_dark", segs=4, bev=False))
    for x in (-8.0, 0.0, 8.0):
        p.append(nob(tube([(x, -0.2, zb + H + 0.2), (x, -2.4, zb + H + 1.2)], radius=0.07, color="steel_dark", segs=4)))
        p.append(bx((1.2, 0.8, 0.5), loc=(x, -2.5, zb + H + 1.1), rot=(-30, 0, 0), color="steel_dark", b=0.04))
        p.append(bx((1.0, 0.06, 0.35), loc=(x, -2.75, zb + H + 0.8), rot=(-30, 0, 0), color="enva_glass_grime", b=0))
    ex(p, "Babel_Rooftop_Billboard", "Rooftop billboard 24 x 10 stud face (layered, peeling, blank paper - no text) on "
       "I-beam legs with a catwalk and dead lamp arms. ~24 x 5 x 21 studs.", roblox="Anchored rooftop prop.")


def rooftop_stair_hut():
    p = []
    p.append(bx((8.0, 10.0, 9.0), loc=(0, 0, 4.5), color="enva_concrete_old", b=0.08))
    p.append(bx((8.8, 10.8, 0.6), loc=(0, 0, 9.3), color="enva_concrete", b=0.06))
    p.append(bx((3.4, 0.4, 7.0), loc=(0, -5.05, 3.7), color="soot", b=0))
    p += window_frame(3.8, 7.4, "steel_dark", depth=0.5, bar=0.25, loc=(0, -5.0, 3.7))
    dr = [bx((3.3, 0.15, 6.9), loc=(1.65, 0, 0), color="enva_cab_green", b=0.03), bx((0.15, 0.25, 0.7), loc=(2.9, -0.15, 0), color="steel", b=0.02)]
    xf(dr, rot=(0, 0, -50), loc=(-1.7, -5.3, 3.7))
    p += dr
    p.append(bx((5.0, 1.2, 0.3), loc=(0, -5.6, 0.15), color="enva_concrete", b=0.03))
    p.append(cy(0.35, 3.0, loc=(2.5, 3.0, 11.0), color="enva_galv_rusty", segs=10))
    p.append(nob(cone(0.7, 0.5, loc=(2.5, 3.0, 12.8), color="enva_galv_rusty", segs=10)))
    for sx in (-0.5, 0.5):
        p.append(bx((0.12, 0.15, 10.0), loc=(4.15, -1.0 + sx, 5.0), color="iron", b=0))
    for i in range(9):
        p.append(cy(0.05, 1.0, loc=(4.15, -1.0, 0.8 + i * 1.05), rot=(90, 0, 0), color="iron", segs=5, bev=False))
    p += window_frame(2.0, 1.4, "steel_dark", depth=0.4, bar=0.15, loc=(-4.0, 1.5, 6.5), rot=(0, 0, 90))
    p.append(bx((0.1, 1.7, 1.1), loc=(-4.05, 1.5, 6.5), color="enva_glass_grime", b=0))
    p.append(moss((-1.0, 1.0, 9.6), (5, 6, 0.3), seed=96))
    p.append(moss((0, -5.1, 9.0), (6, 0.8, 0.3), seed=97, rot=(90, 0, 0)))
    ex(p, "Babel_Rooftop_Stair_Hut", "Rooftop stair bulkhead 9 x 11 x 13 studs: concrete box, steel door hanging open "
       "on a dark stairwell, vent stack, wall ladder.", roblox="Anchored rooftop prop. Doorway 3.4 x 7 studs.")


# =====================================================================================================
# BROKEN HIGHWAY
# =====================================================================================================
def highway_deck(L=40.0, broken=False, seed=0):
    rnd = random.Random(seed)
    p = []
    Wd = 28.0
    y0, y1 = -L / 2, L / 2
    z_top = 5.0
    if broken:
        jag = [(-Wd / 2, y0), (Wd / 2, y0), (Wd / 2, y1 - 9.0), (9.0, y1 - 6.5), (5.0, y1 - 8.0), (1.0, y1 - 4.0),
               (-3.5, y1 - 5.5), (-7.5, y1 - 2.5), (-11.0, y1 - 4.5), (-Wd / 2, y1 - 3.5)]
    else:
        jag = [(-Wd / 2, y0), (Wd / 2, y0), (Wd / 2, y1), (-Wd / 2, y1)]
    p.append(slab(jag, thickness=1.6, loc=(0, 0, z_top - 0.8 - 0.1), color="enva_concrete", name="deck"))
    p.append(slab([(x * 0.985, y) for (x, y) in jag], thickness=0.25, loc=(0, 0, z_top - 0.05), color="asphalt", name="asphalt"))
    ymax = (lambda x: y1) if not broken else None
    # girders under the deck
    for x in (-10.5, -3.5, 3.5, 10.5):
        ye = y1 if not broken else y1 - 9.5 + rnd.uniform(0, 3)
        p.append(bx((1.2, ye - y0, 2.6), loc=(x, (y0 + ye) / 2, z_top - 3.0), color="enva_concrete_old", b=0.05))
        p.append(bx((2.2, ye - y0, 0.5), loc=(x, (y0 + ye) / 2, z_top - 4.35), color="enva_concrete_old", b=0.04))
    # parapets (Jersey profile) and dead lamp poles
    for sx in (-1, 1):
        ye = y1 if (not broken or sx > 0 and False) else (y1 - 9.2 if sx > 0 else y1 - 3.8)
        par = sweep([(-0.8, 0.0), (0.8, 0.0), (0.8, 0.2), (0.45, 0.7), (0.25, 2.6), (-0.25, 2.6), (-0.45, 0.7), (-0.8, 0.2)],
                    [(sx * (Wd / 2 - 0.8), y0, z_top), (sx * (Wd / 2 - 0.8), ye, z_top)], "enva_concrete", name="parapet")
        p.append(par)
        for y in (y0 + 6.0, y0 + 26.0):
            if y > ye - 1:
                continue
            x = sx * (Wd / 2 - 0.8)
            p.append(cy(0.25, 12.0, loc=(x, y, z_top + 2.6 + 6.0), color="enva_galv", segs=8, bev=False))
            p.append(nob(tube([(x, y, z_top + 14.4), (x - sx * 0.6, y, z_top + 15.4), (x - sx * 3.5, y, z_top + 15.5)], radius=0.15, color="enva_galv", segs=6, smooth=2)))
            p.append(bx((1.6, 0.7, 0.4), loc=(x - sx * 4.0, y, z_top + 15.4), color="enva_galv", b=0.06))
            p.append(bx((1.3, 0.5, 0.06), loc=(x - sx * 4.0, y, z_top + 15.18), color="enva_glass_grime", b=0))
    # lane markings (faded), cracks patched, debris
    for x in (0.0,):
        k = 0
        y = y0 + 1.0
        while y < (y1 - 2.0 if not broken else y1 - 10.0):
            p.append(bx((0.35, 3.0, 0.03), loc=(x, y + 1.5, z_top + 0.09), color="enva_sign_white", b=0))
            y += 6.0
    for sx in (-1, 1):
        ye = y1 - 0.5 if not broken else (y1 - 9.5 if sx > 0 else y1 - 4.5)
        p.append(bx((0.3, ye - y0 - 1.0, 0.03), loc=(sx * 11.5, (y0 + ye) / 2, z_top + 0.09), color="enva_sign_yellow", b=0))
    for i in range(5):
        p.append(rock(rnd.uniform(0.3, 0.8), loc=(rnd.uniform(-10, 10), rnd.uniform(y0 + 2, y1 - 10), z_top + 0.25), color="enva_concrete_old",
                      seed=seed + i, scale=(1, 1, 0.5)))
    p.append(ash_drift((rnd.uniform(-6, 6), rnd.uniform(-8, 4), z_top + 0.1), (10, 7, 0.4), seed=seed + 9))
    p.append(moss((-Wd / 2 + 2.5, y0 + 8, z_top + 0.1), (3, 8, 0.25), seed=seed + 10))
    # expansion joints
    p.append(bx((Wd - 1.0, 0.3, 0.05), loc=(0, y0 + 0.2, z_top + 0.1), color="steel_dark", b=0))
    if not broken:
        p.append(bx((Wd - 1.0, 0.3, 0.05), loc=(0, y1 - 0.2, z_top + 0.1), color="steel_dark", b=0))
    else:
        for i in range(16):
            j = jag[2 + (i % 8)]
            p.append(rebar((j[0] + rnd.uniform(-1.5, 1.5), j[1] + 0.2, z_top - rnd.uniform(0.3, 1.4)), (rnd.uniform(-0.3, 0.3), 1, rnd.uniform(-0.8, 0.2)),
                           rnd.uniform(1.2, 3.0), seed=seed + 20 + i))
        chunk = slab([(-4, 0), (4, 0), (3.5, 5.0), (-1.0, 6.0), (-4.5, 4.0)], thickness=1.5, color="enva_concrete", name="chunk")
        K.move(chunk, rot=(70, 0, 8), loc=(4.0, y1 - 7.5, z_top - 1.0))
        p.append(chunk)
        for i in range(4):
            p.append(rebar((2.0 + i * 1.2, y1 - 7.6, z_top - 0.9), (0, 0.5, -1), 1.4, seed=seed + 50 + i, kink=0.1))
        p.append(nob(tube([(-6.0, y1 - 4.0, z_top - 0.4), (-6.5, y1 - 2.5, z_top - 3.0), (-6.2, y1 - 2.0, z_top - 7.0)], radius=0.08, color="copper", segs=4, smooth=2)))
    return p


def highway_deck_straight():
    p = highway_deck(40.0, broken=False, seed=100)
    ex(p, "Babel_Highway_Deck_Straight", "Elevated highway span 28 W x 40 L studs: two 12-stud lanes, concrete deck on "
       "four girders, Jersey parapets, dead lamp posts, faded lane paint. Road surface at z=5 above the module base.",
       roblox="Anchored. Rests on Babel_Highway_Pier caps every 40 studs.")


def highway_deck_broken():
    p = highway_deck(40.0, broken=True, seed=101)
    ex(p, "Babel_Highway_Deck_Broken", "Highway span snapped off in mid-air: jagged end at +Y with rebar, a slab chunk "
       "hanging on its reinforcement, cut cable. 28 x 40 studs.", roblox="Anchored. A jump-off point.")


def highway_pier():
    rnd = random.Random(102)
    p = []
    H = 30.0
    p.append(bx((7.0, 5.0, H), loc=(0, 0, H / 2), color="enva_concrete_old", b=0.15))
    p.append(box((26.0, 5.6, 3.0), loc=(0, 0, H + 1.5), color="enva_concrete", bevel=0.15, segments=2, taper=(1.0, 1.0)))
    p.append(wedge((26.0, 3.0, 3.0), loc=(0, 0, H - 1.5), rot=(0, 0, 0), color="enva_concrete") if False else
             box((24.0, 5.0, 2.6), loc=(0, 0, H - 1.0), color="enva_concrete", bevel=0.1, segments=1, taper=(1.14, 1.0)))
    for x in (-10.5, -3.5, 3.5, 10.5):
        p.append(bx((1.8, 1.6, 0.4), loc=(x, 0, H + 3.2), color="rubber", b=0.04))
    # spalled corner with exposed rebar, rust stains, moss and algae at the base (water line)
    for i in range(6):
        p.append(rebar((3.4, -2.4, 14.0 + i * 0.8), (0.3, -1, rnd.uniform(-0.3, 0.3)), rnd.uniform(0.5, 1.2), seed=110 + i, kink=0.1))
    p.append(bx((0.6, 0.4, 5.0), loc=(3.25, -2.35, 16.0), color="enva_concrete_wet", b=0))
    p.append(bx((7.2, 5.2, 4.0), loc=(0, 0, 2.0), color="enva_algae", b=0.15))
    for i in range(14):
        a = rnd.uniform(0, 6.28)
        p.append(nob(ico(rnd.uniform(0.12, 0.25), loc=(math.cos(a) * 3.7, math.sin(a) * 2.7, rnd.uniform(0.5, 4.0)), color="enva_barnacle", subdiv=1)))
    p.append(moss((0, -2.5, 6.0), (5.0, 2.0, 0.3), seed=111, rot=(90, 0, 0)))
    for i in range(3):
        p.append(nob(tube([(rnd.uniform(-2, 2), -2.55, H - 1.5), (rnd.uniform(-2, 2), -2.6, H - 8.0)], radius=[0.15, 0.02], color="kelp", segs=4, flat=0.3)))
    ex(p, "Babel_Highway_Pier", "Hammerhead highway pier 26 x 5.6 x 33.4 studs (bearing pads on top at z=33.4) with a "
       "spalled corner, algae/barnacle water line at the base. Spacing 40 studs.", roblox="Anchored.")


BUILDERS = [("Babel_Tower_Floor_Bay", tower_floor_bay), ("Babel_Tower_Floor_Corner", tower_floor_corner),
            ("Babel_Tower_Floor_Flooded", tower_floor_flooded), ("Babel_Tower_Floor_Concrete", tower_floor_concrete),
            ("Babel_Tower_Top_Broken", tower_top_broken), ("Babel_Crane_Jib_Bridge", crane_jib_bridge),
            ("Babel_Crane_Slewing_Cab", crane_slewing_cab), ("Babel_Crane_Mast_Segment", crane_mast_segment),
            ("Babel_Cable_Line", cable_line), ("Babel_Rooftop_Water_Tank", rooftop_water_tank),
            ("Babel_Rooftop_AC_Unit", rooftop_ac_unit), ("Babel_Rooftop_Antenna", rooftop_antenna),
            ("Babel_Rooftop_Billboard", rooftop_billboard), ("Babel_Rooftop_Stair_Hut", rooftop_stair_hut),
            ("Babel_Highway_Deck_Straight", highway_deck_straight), ("Babel_Highway_Deck_Broken", highway_deck_broken),
            ("Babel_Highway_Pier", highway_pier)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
