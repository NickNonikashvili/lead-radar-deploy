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
                out += xf([t], rot=(rnd.uniform(-75, -40), 0, 0), loc=(cx, cy_ + sy / 2 - 0.06, z))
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
def curtain_floor(W=24.0, Dp=16.0, panes=None, seed=0, flooded=False, interior=True, ceiling=True, col=True):
    """One storey of a glass curtain-wall tower. Exterior face at y=-Dp/2 (toward -Y)."""
    rnd = random.Random(seed)
    p = []
    yf = -Dp / 2
    p.append(bx((W, Dp, 1.0), loc=(0, 0, 0.5), color="enva_concrete", b=0.04))                        # slab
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


BUILDERS = [("Babel_Tower_Floor_Bay", tower_floor_bay)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
