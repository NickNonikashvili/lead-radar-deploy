"""AFTERSKY wearables: Cloak slot (cloaks, capes, ponchos, wings) -> Wearables/Cloaks.
Drapes are built with core.sheet() and a draped shape function (cape_fn), collar at the shoulders,
hanging down the back of the R15 body. Pivot = BodyBackAttachment (0, 0.5, 3.2).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/wearables_cloaks.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wearables_common import *

CAT = CAT_CLOAK
NOTE = "Accessory, BodyBackAttachment. Pivot = back of the R15 UpperTorso (0, 0.5, 3.2)."


def hem_tube(fn, v=1.0, r=0.03, color="cloth_red", n=40, off=0.0, u0=0.0, u1=1.0, seg=6):
    """Rolled hem / piping along the v row of a drape function."""
    pts = []
    for i in range(n + 1):
        u = lerp(u0, u1, i / n)
        p = V(fn(u, v)) + fn_normal(fn, u, max(min(v, 0.995), 0.005)) * off
        pts.append(tuple(p))
    return tube(pts, r, color=color, segs=seg)


def edge_tube(fn, u=0.0, r=0.03, color="cloth_red", n=30, off=0.0, v0=0.0, v1=1.0, seg=6):
    pts = []
    for i in range(n + 1):
        v = lerp(v0, v1, i / n)
        p = V(fn(u, v)) + fn_normal(fn, min(max(u, 0.005), 0.995), v) * off
        pts.append(tuple(p))
    return tube(pts, r, color=color, segs=seg)


def throat_tie(p_l, p_r, color, r=0.025, drop=0.32):
    """Cord tie with a bow between two collar points."""
    out = []
    mid = (V(p_l) + V(p_r)) / 2 + V((0, -0.06, -0.08))
    for p in (p_l, p_r):
        out.append(tube([tuple(p), tuple(V(p).lerp(mid, 0.5) + V((0, -0.03, -0.02))), tuple(mid)], r, color=color, segs=6, smooth=3))
    for s in (-1, 1):
        lp = torus(0.075, r * 0.9, loc=(mid.x + s * 0.09, mid.y - 0.01, mid.z + 0.01), rot=(90, 0, s * 25), color=color, seg=12, seg2=6)
        out.append(lp)
        out.append(tube([tuple(mid), (mid.x + s * 0.06, mid.y - 0.03, mid.z - drop * 0.5),
                         (mid.x + s * 0.09, mid.y - 0.02, mid.z - drop)], r * 0.9, color=color, segs=6, smooth=3))
    out.append(sphere(r * 2.0, loc=tuple(mid + V((0, -0.01, 0))), color=color, segs=8, rings=6))
    return out


# ------------------------------------------------------------------------------------------------
def red_hooded_cloak():
    p = []
    col, dark = "wr_redhood", "wr_redhood_dark"
    fn = cape_fn(length=3.4, w_top=1.1, flare=0.6, wrap=0.6, back=0.64, back_flare=0.4, folds=5, fold_amp=0.12,
                 hem_curve=0.3, seed=2, collar_lift=0.08)
    p.append(cape(fn, nx=26, ny=26, thick=0.05, color=col, name="cloak"))
    p.append(hem_tube(fn, 1.0, 0.035, dark, n=48))
    p.append(edge_tube(fn, 0.0, 0.03, dark, v0=0.04))
    p.append(edge_tube(fn, 1.0, 0.03, dark, v0=0.04))
    # hood up, with a short shoulder capelet
    H = Surf(hood_P(peak=0.16, seed=4), closed_u=False, thick=0.05,
             fold=lambda u, v: 0.025 * (0.5 + 0.5 * math.sin(u * TAU * 7 + 1.3)) * (1 - v) ** 1.5)
    p.append(H.build(36, 16, col, "hood"))
    # rolled lining edge around the face opening + back seam
    rim = []
    for i in range(26):
        rim.append(H.at(0.0, 0.8 * (1 - i / 25), 0.0)[0])
    for i in range(1, 26):
        rim.append(H.at(1.0, 0.8 * i / 25, 0.0)[0])
    rim.reverse()
    p.append(tube([tuple(q) for q in rim], 0.04, color=dark, segs=8))
    p.append(welt_on(H, [(0.5, 0.05), (0.5, 0.5), (0.5, 0.97)], 0.016, dark, samples=24))
    p.append(stitch_on(H, [(0.5 - 0.012, 0.08), (0.5 - 0.012, 0.95)], "cloth_white", samples=30, length=0.03, gap=0.03,
                       width=0.01, height=0.006))
    # capelet hem piping
    p.append(tube([tuple(H.at(u / 40, 0.0, 0.0)[0]) for u in range(41)], 0.03, color=dark, segs=6))
    # throat tie
    pl, _ = H.at(0.0, 0.02, 0.0)
    pr, _ = H.at(1.0, 0.02, 0.0)
    p += throat_tie(pl, pr, dark)
    export(p, safe_name("Red Hooded Cloak"), CAT, BODY_BACK, NOTE,
           notes="Uncommon, cosmetic. Plain red wool cloak with the hood up, rolled hems and a throat tie.")



def hood_down_fn(w=0.78, L=0.95, depth=0.34, z_top=4.2, y0=0.62, seed=0):
    """A hood lying folded on the upper back (opening at the top edge, at the neck)."""
    def f(u, v):
        s_ = 2 * u - 1
        x = s_ * w * (1 - 0.6 * v ** 1.6)
        y = y0 + 0.04 + depth * math.sin(math.pi * min(1.0, v * 1.15)) ** 0.8 * (1 - s_ * s_) ** 0.6 + 0.12 * v
        y += 0.015 * nz(u * 5, v * 5, 0, seed)
        z = z_top - L * v + 0.14 * s_ * s_ * (1 - v)
        return (x, y, z)
    return f


def on(fn, u, v, off=0.0, thick=0.05):
    """Point + normal on the outer face of a drape."""
    n = fn_normal(fn, clamp(u, 0.002, 0.998), clamp(v, 0.002, 0.998))
    return V(fn(u, v)) + n * (thick * 0.5 + off), n


def front_fn(fn, flip_wrap=True):
    """Mirror a back drape to the front of the body (ponchos)."""
    def f(u, v):
        x, y, z = fn(u, v)
        return (x, -y, z)
    return f


def collar_cord(color, r=0.03, z=4.08, y_back=0.66, n=24, front=False):
    pts = []
    for i in range(n + 1):
        a = lerp(-0.62, 0.62, i / n) * math.pi
        pts.append((1.08 * math.sin(a) * 0.98, y_back * math.cos(a) if not front else -0.7 * math.cos(a), z + 0.03 * math.cos(a)))
    return tube(pts, r, color=color, segs=6)


def clasp_front(color="brass", gem_col=None, r=0.09, z=4.0):
    out = [cyl(r, 0.04, loc=(0, -0.7, z), rot=(90, 0, 0), color=color, segs=16)]
    if gem_col:
        out.append(gem(V((0, -0.72, z)), (0, -1, 0), r * 0.6, gem_col))
    for s_ in (-1, 1):
        out.append(tube([(s_ * 0.06, -0.7, z), (s_ * 0.5, -0.55, z + 0.05), (s_ * 0.95, -0.12, z + 0.06)], 0.022, color=color, segs=6, smooth=2))
    return out


def tarp_cloak():
    p = []
    fn = cape_fn(length=2.9, w_top=1.1, flare=0.5, folds=4, fold_amp=0.1, hem_curve=0.2, seed=5, hem_rag=0.12)
    def tarp(u, v):
        x, y, z = fn(u, v)
        crease = 0.03 * abs(math.sin(u * math.pi * 4)) + 0.025 * abs(math.sin(v * math.pi * 3))
        return (x, y + crease * sstep(0.05, 0.3, v), z)
    p.append(cape(tarp, nx=26, ny=24, thick=0.035, color="tarp_blue", name="tarp"))
    p.append(hem_tube(tarp, 1.0, 0.025, "tarp_blue", n=40))
    for i in range(7):
        u = 0.07 + 0.86 * i / 6
        q, n = on(tarp, u, 0.03, 0.0, 0.035)
        p.append(grommet(q, n, 0.045, "steel"))
    rope = [tuple(on(tarp, 0.07 + 0.86 * i / 20, 0.03, 0.03, 0.035)[0]) for i in range(21)]
    p.append(tube(rope, 0.03, color="wr_rope", segs=6))
    for s_ in (-1, 1):
        a = V(rope[0] if s_ < 0 else rope[-1])
        p.append(tube([tuple(a), tuple(a + V((-s_ * 0.3, -0.45, -0.05))), (s_ * 0.08, -0.7, 3.92)], 0.03, color="wr_rope", segs=6, smooth=2))
    p.append(sphere(0.07, loc=(0, -0.7, 3.92), color="wr_rope", segs=10, rings=6))
    for s_ in (-1, 1):
        p.append(tube([(0, -0.71, 3.9), (s_ * 0.06, -0.72, 3.6), (s_ * 0.1, -0.7, 3.4)], 0.028, color="wr_rope", segs=6, smooth=2))
    S = fn_surf(tarp, 0.035)
    p.append(patch(S, 0.6, 0.72, 0.45, 0.6, 0.012, "tape_grey", off=0.002, nu=4, nv=4))
    p.append(patch(S, 0.63, 0.69, 0.4, 0.66, 0.012, "tape_grey", off=0.012, nu=3, nv=5))
    export(p, safe_name("Tarp Cloak"), CAT, BODY_BACK, NOTE,
           notes="Common. Creased blue tarp worn as a cloak: grommets, rope tie at the throat, duct-tape repair.")


def burlap_poncho():
    p = []
    fn = cape_fn(length=1.75, w_top=1.1, flare=0.55, folds=5, fold_amp=0.07, hem_curve=0.05, seed=3, hem_rag=0.1, back_flare=0.2)
    ff = front_fn(fn)
    p.append(cape(fn, nx=24, ny=14, thick=0.05, color="burlap", name="back"))
    p.append(cape(ff, nx=24, ny=14, thick=0.05, color="burlap", name="front"))
    for f_ in (fn, ff):
        for i in range(40):
            u = (i + 0.5) / 40
            q = V(f_(u, 1.0))
            p.append(tube([tuple(q), tuple(q + V((0.01 * nz(i, 0, 0), 0, -0.1 - 0.05 * abs(nz(i * 0.7, 1, 0)))))], 0.012, color="burlap", segs=4))
    p.append(collar_cord("wr_rope", 0.04, z=4.12, y_back=0.66))
    p.append(collar_cord("wr_rope", 0.04, z=4.12, front=True))
    for s_ in (-1, 1):
        pts = [tuple(on(fn, 0.5 + s_ * 0.5 * (1 - i / 6) * 0.98, 0.02, 0.0)[0]) for i in range(1)]
        q = V((s_ * 1.08, 0.0, 4.05))
        p.append(stitch_on(fn_surf(fn, 0.05), [(0.5 + s_ * 0.49, 0.0), (0.5 + s_ * 0.49, 0.3)], "wr_rope", samples=10, length=0.05, gap=0.05))
    S = fn_surf(ff, 0.05)
    p.append(patch(S, 0.3, 0.42, 0.35, 0.6, 0.015, "wr_patch_3", off=0.0, nu=3, nv=4))
    p.append(stitch_on(S, [(0.3, 0.35), (0.42, 0.35), (0.42, 0.6), (0.3, 0.6), (0.3, 0.35)], "wr_rope", samples=20, off=0.012,
                       length=0.04, gap=0.04))
    export(p, safe_name("Burlap Poncho"), CAT, BODY_BACK, NOTE,
           notes="Common. Burlap-sack poncho, front and back panels with frayed fringe, rope-bound neck, stitched patch.")


def ash_shroud():
    p = []
    fn = cape_fn(length=3.3, w_top=1.12, flare=0.6, folds=6, fold_amp=0.1, hem_rag=0.55, seed=6)
    p.append(cape(fn, nx=28, ny=26, thick=0.04, color="wr_ash_cloth", name="shroud"))
    fn2 = cape_fn(length=1.9, w_top=1.16, flare=0.5, folds=5, fold_amp=0.08, hem_rag=0.4, seed=9, back=0.7, back_flare=0.3, wrap=0.6)
    p.append(cape(fn2, nx=26, ny=16, thick=0.04, color="wr_ash_cloth_dark", name="over"))
    hd = hood_down_fn(seed=2, y0=0.72)
    p.append(cape(hd, nx=16, ny=10, thick=0.05, color="wr_ash_cloth", name="hood"))
    rnd = random.Random(4)
    for k in range(7):
        u = rnd.uniform(0.1, 0.9)
        top = V(fn2(u, 0.6)) + V((0, 0.06, 0))
        L = rnd.uniform(0.9, 1.6)
        strip = [tuple(top + V((0.04 * nz(k, i * 0.3, 0), 0.05 * (i / 6), -L * i / 6))) for i in range(7)]
        p.append(tube(strip, 0.035, color="wr_ash_cloth_dark" if k % 2 else "wr_ash_cloth", segs=6, flat=0.25, smooth=2))
    p.append(collar_cord("cloth_black", 0.03, z=4.1, y_back=0.7))
    for s_ in (-1, 1):
        p.append(tube([(s_ * 1.06, -0.05, 4.08), (s_ * 0.6, -0.6, 4.0), (0, -0.7, 3.95)], 0.03, color="cloth_black", segs=6, smooth=2))
    p.append(sphere(0.06, loc=(0, -0.71, 3.95), color="cloth_black", segs=8, rings=6))
    export(p, safe_name("Ash Shroud"), CAT, BODY_BACK, NOTE,
           notes="Uncommon. Layered, tattered ash-grey shroud with a folded hood and hanging rag strips.")


def wing_fn(side, L=2.3, z_top=4.05, out=1.5, root=0.06, y0=0.66, curl=0.12, tipz=0.35, seed=0):
    """One moth/bat wing hanging from the shoulder: u from the spine outward, v from top to bottom."""
    def f(u, v):
        ow = root + (out * (0.75 + 0.35 * math.sin(math.pi * min(v * 1.1, 1.0))) - root) * u
        x = side * ow
        z = z_top - L * v * (1 - tipz * u ** 2) + 0.12 * u * (1 - v)
        y = y0 + 0.12 * v + curl * math.sin(math.pi * u) + 0.03 * nz(u * 4, v * 4, 0, seed)
        return (x, y, z)
    return f


def moth_wing_cape():
    p = []
    for s_ in (-1, 1):
        fw = wing_fn(s_, L=2.0, out=1.45, seed=1)
        hw = wing_fn(s_, L=1.6, z_top=3.2, out=1.15, y0=0.62, curl=0.08, seed=2)
        p.append(cape(hw, nx=12, ny=14, thick=0.03, color="wr_moth_dark", name="hind"))
        p.append(cape(fw, nx=14, ny=16, thick=0.03, color="wr_moth_wing", name="fore"))
        p.append(edge_tube(fw, 1.0, 0.022, "wr_moth_dark", n=24))
        p.append(hem_tube(fw, 1.0, 0.022, "wr_moth_dark", n=16))
        for k in range(5):
            uv = [(0.02, 0.05 + k * 0.03), (0.4, 0.1 + k * 0.18), (0.95, 0.12 + k * 0.2)]
            pts = [tuple(on(fw, lerp(uv[0][0], uv[-1][0], i / 10), lerp(uv[0][1], uv[-1][1], i / 10), 0.0, 0.03)[0]) for i in range(11)]
            p.append(tube(pts, 0.012, color="wr_moth_dark", segs=4))
        q, n = on(fw, 0.58, 0.55, 0.0, 0.03)
        for r, c in ((0.24, "bone_dark"), (0.17, "wr_moth_dark"), (0.1, "fur_red"), (0.045, "bone_white")):
            p.append(place(cyl(r, 0.012, color=c, segs=20), q + n * (0.006 * (0.25 - r) / 0.05), n))
        q, n = on(hw, 0.55, 0.5, 0.0, 0.03)
        for r, c in ((0.14, "bone_dark"), (0.08, "wr_moth_dark")):
            p.append(place(cyl(r, 0.012, color=c, segs=16), q + n * 0.004 * (0.15 - r) / 0.03, n))
    # furry thorax collar and sky-diver harness
    p.append(tube([(-1.0, 0.25, 4.1), (-0.5, 0.62, 4.15), (0, 0.72, 4.18), (0.5, 0.62, 4.15), (1.0, 0.25, 4.1)], 0.13,
                  color="fur_grey", segs=10, smooth=3))
    for s_ in (-1, 1):
        p.append(tube([(s_ * 0.5, 0.66, 3.6), (s_ * 0.95, 0.3, 4.05), (s_ * 0.95, -0.4, 4.0), (s_ * 0.5, -0.66, 3.5)], 0.04,
                      color="leather_dark", segs=6, flat=0.4, smooth=3))
        p.append(torus(0.06, 0.015, loc=(s_ * 0.5, -0.68, 3.5), rot=(90, 0, 0), color="brass", seg=12, seg2=4))
    p.append(tube([(-0.5, 0.67, 3.6), (0.5, 0.67, 3.6)], 0.04, color="leather_dark", segs=6, flat=0.4))
    export(p, safe_name("Moth-Wing Cape"), CAT, BODY_BACK, NOTE,
           notes="Rare, Sky-Diver set. Two pairs of dusty moth wings with eye-spots and veins, fur collar, leather harness.")


def kelp_cape():
    p = []
    fn = cape_fn(length=2.9, w_top=1.1, flare=0.45, folds=5, fold_amp=0.08, hem_rag=0.6, seed=12)
    p.append(cape(fn, nx=24, ny=22, thick=0.035, color="kelp", name="kelp"))
    rnd = random.Random(8)
    for k in range(13):
        u0 = 0.04 + 0.92 * k / 12 + rnd.uniform(-0.02, 0.02)
        L = rnd.uniform(2.0, 3.2)
        w = rnd.uniform(0.13, 0.2)
        ph = rnd.uniform(0, 6)

        def fr(u, v, u0=u0, L=L, w=w, ph=ph):
            bx, by, bz = fn(u0, 0.02)
            x = bx * (1 + 0.35 * v) + (u - 0.5) * w * (1 - 0.5 * v) + 0.05 * math.sin(v * 9 + ph)
            y = by + 0.06 + 0.3 * v + 0.03 * math.sin(v * 14 + u * 3 + ph)
            z = bz - L * v
            return (x, y, z)
        p.append(cape(fr, nx=2, ny=12, thick=0.02, color="kelp" if k % 3 else "wr_patch_2", name="frond"))
        for j in range(2):
            vv = 0.35 + 0.3 * j
            p.append(sphere(0.045, loc=fr(0.5, vv), color="wr_kelp_bladder", segs=8, rings=6))
    p.append(collar_cord("wr_rope", 0.05, z=4.1, y_back=0.68))
    for s_ in (-1, 1):
        p.append(tube([(s_ * 1.06, -0.05, 4.1), (s_ * 0.6, -0.6, 4.02), (s_ * 0.1, -0.7, 3.98)], 0.045, color="wr_rope", segs=6, smooth=2))
    p.append(lathe([(0.0, 0.0), (0.12, 0.0), (0.13, 0.04), (0.1, 0.06), (0.0, 0.06)], loc=(0, -0.7, 3.98), rot=(90, 0, 0), color="brass", segs=18))
    p.append(cyl(0.08, 0.02, loc=(0, -0.765, 3.98), rot=(90, 0, 0), color="glass", segs=16))
    for (x, z) in ((0.3, 3.0), (-0.45, 2.4)):
        p.append(lathe([(0.0, 0.0), (0.07, 0.02), (0.05, 0.08), (0.0, 0.12)], loc=(x, 0.95, z), rot=(80, 0, 20), color="bone", segs=8))
    export(p, safe_name("Kelp Cape"), CAT, BODY_BACK, NOTE,
           notes="Rare, Deep Sea set. Ragged kelp cape with hanging fronds and bladders, rope collar, brass porthole clasp.")


def thorn_mantle():
    p = []
    fn = cape_fn(length=1.45, w_top=1.12, flare=0.45, folds=6, fold_amp=0.07, hem_rag=0.3, seed=14, back_flare=0.25)
    p.append(cape(fn, nx=26, ny=12, thick=0.06, color="fur_dark", name="pelt"))
    for i in range(22):
        u = (i + 0.5) / 22
        q, n = on(fn, u, 0.99, 0.0, 0.06)
        p.append(place(cone(0.045, 0.14, color="fur_dark", segs=5), q, (n * 0.3 + V((0, 0.1, -1))).normalized()))
    col = [(-1.05, 0.0, 4.08), (-0.6, 0.55, 4.16), (0, 0.72, 4.2), (0.6, 0.55, 4.16), (1.05, 0.0, 4.08)]
    p.append(tube(col, 0.1, color="wr_bark_plate", segs=8, smooth=3))
    cc = curve(col)
    rnd = random.Random(3)
    for k in range(16):
        c = cc(k / 15)
        d = V((c.x, c.y - 0.1, 0.4 + rnd.uniform(-0.3, 0.3))).normalized()
        p.append(place(cone(0.035, rnd.uniform(0.14, 0.24), color="thorn", segs=5), c + d * 0.07, d))
    vine = []
    for i in range(25):
        t = i / 24
        u = 0.1 + 0.8 * t
        v = 0.25 + 0.5 * abs(math.sin(t * math.pi * 1.5))
        vine.append(on(fn, u, v, 0.03, 0.06))
    p.append(tube([tuple(q) for q, _ in vine], 0.03, color="bark", segs=6, smooth=2))
    for i, (q, n) in enumerate(vine[1:-1:2]):
        d = (n + V((rnd.uniform(-0.6, 0.6), 0, rnd.uniform(-0.6, 0.6)))).normalized()
        p.append(place(cone(0.025, 0.12, color="thorn", segs=5), q, d))
    p.append(tube([(-1.05, 0.0, 4.06), (-0.5, -0.62, 4.0), (0.5, -0.62, 4.0), (1.05, 0.0, 4.06)], 0.035, color="leather_dark", segs=6, smooth=2))
    p.append(place(lathe([(0.0, 0.0), (0.09, 0.0), (0.07, 0.06), (0.0, 0.07)], color="bone", segs=10), V((0, -0.66, 3.99)), (0, -1, 0)))
    export(p, safe_name("Thorn Mantle"), CAT, BODY_BACK, NOTE,
           notes="Rare, Thorn Wolf. Short wolf-pelt mantle with a thorny bark collar and a thorn vine; thorns bite back.")


def oilskin_of_the_keeper():
    p = []
    fn = cape_fn(length=3.0, w_top=1.1, flare=0.45, folds=5, fold_amp=0.08, hem_curve=0.15, seed=21)
    p.append(cape(fn, nx=26, ny=24, thick=0.045, color="wr_oilskin", name="cape"))
    p.append(hem_tube(fn, 1.0, 0.03, "wr_oilskin_dark", n=40))
    cp = cape_fn(length=1.05, w_top=1.16, flare=0.45, folds=6, fold_amp=0.05, back=0.7, back_flare=0.2, wrap=0.66, seed=22)
    p.append(cape(cp, nx=26, ny=10, thick=0.045, color="wr_oilskin", name="capelet"))
    p.append(hem_tube(cp, 1.0, 0.03, "wr_oilskin_dark", n=40))
    # standing storm collar wrapping to the front, toggles, lens clasp
    def col(u, v):
        a = lerp(-0.42, 0.42, u) * TAU
        r = 0.72 + 0.06 * v
        return (r * math.sin(a), r * math.cos(a) * 0.95, 4.08 + 0.32 * v)
    C = Surf(col, False, thick=0.05)
    p.append(C.build(30, 3, "wr_oilskin_dark", "collar"))
    for s_ in (-1, 1):
        q, n = C.at(0.5 + s_ * 0.5, 0.5, 0.0)
        p.append(place(cyl(0.025, 0.14, color="wood_dark", segs=8), q + n * 0.02, n, (0, 0, 1)))
        p.append(tube([tuple(q), tuple(q + V((-s_ * 0.12, -0.05, 0.0)))], 0.015, color="leather_dark", segs=4))
    for k in range(3):
        q, n = on(cp, 0.5 + (0.15 + 0.1 * k) * 1, 0.5, 0.0, 0.045)
        p.append(button(q, n, 0.045, 0.03, "brass"))
        q, n = on(cp, 0.5 - (0.15 + 0.1 * k), 0.5, 0.0, 0.045)
        p.append(button(q, n, 0.045, 0.03, "brass"))
    p.append(place(torus(0.12, 0.03, color="brass", seg=20, seg2=6), V((0, -0.74, 4.02)), (0, -1, 0)))
    p.append(place(lathe([(0.0, -0.02), (0.11, -0.02), (0.1, 0.02), (0.06, 0.05), (0.0, 0.06)], color="glass", segs=20), V((0, -0.74, 4.02)), (0, -1, 0)))
    for k in range(3):
        p.append(place(torus(0.075 - k * 0.02, 0.006, color="glass", seg=16, seg2=4), V((0, -0.77 - k * 0.005, 4.02)), (0, -1, 0)))
    export(p, safe_name("Oilskin of the Keeper"), CAT, BODY_BACK, NOTE,
           notes="Epic, Lighthouse Echo. Waxed yellow oilskin cape and capelet, storm collar with toggles, lighthouse-lens clasp.")


def mirage_veil():
    p = []
    fn = cape_fn(length=3.3, w_top=1.1, flare=0.75, folds=9, fold_amp=0.1, hem_curve=0.35, seed=31, hem_point=0.25, flutter=0.06)
    fn2 = cape_fn(length=2.8, w_top=1.14, flare=0.65, folds=7, fold_amp=0.09, hem_curve=0.3, seed=32, back=0.69, back_flare=0.45,
                  hem_point=0.3, flutter=0.06, fold_phase=1.0)
    p.append(cape(fn, nx=30, ny=26, thick=0.025, color="wr_silk_rose", name="veil"))
    p.append(cape(fn2, nx=30, ny=24, thick=0.025, color="wr_silk_sand", name="veil2"))
    for i in range(26):
        u = (i + 0.5) / 26
        q = V(fn2(u, 1.0))
        p.append(tube([tuple(q), tuple(q + V((0, 0, -0.07)))], 0.006, color="gold", segs=4))
        p.append(cyl(0.04, 0.008, loc=tuple(q + V((0, 0.0, -0.11))), rot=(90, 0, 0), color="gold", segs=10))
    p.append(hem_tube(fn2, 1.0, 0.012, "gold", n=40))
    for u in (0.0, 1.0):
        q = V(fn(u, 1.0))
        p.append(lathe([(0.0, 0.0), (0.05, 0.03), (0.04, 0.22), (0.0, 0.25)], loc=tuple(q + V((0, 0, -0.27))), color="wr_silk_rose", segs=8))
    pts = []
    for i in range(25):
        a = lerp(-0.6, 0.6, i / 24) * math.pi
        pts.append((1.0 * math.sin(a), 0.68 * math.cos(a), 4.1))
    p.append(tube(pts, 0.03, color="gold", segs=6))
    for k in range(9):
        a = lerp(-0.45, 0.45, k / 8) * math.pi
        p.append(cyl(0.035, 0.008, loc=(1.0 * math.sin(a), 0.7 * math.cos(a) + 0.01, 4.03), rot=(90, 0, -math.degrees(a)), color="gold", segs=10))
    p += clasp_front("gold", "topaz", 0.08, 4.0)
    export(p, safe_name("Mirage Veil"), CAT, BODY_BACK, NOTE,
           notes="Epic, Mirage Stalker. Two layers of sheer rose and sand silk, gold coin fringe and collar, topaz clasp.")


def choir_robes():
    p = []
    fn = cape_fn(length=3.65, w_top=1.1, flare=0.55, folds=6, fold_amp=0.1, hem_curve=0.1, seed=41)
    p.append(cape(fn, nx=28, ny=28, thick=0.05, color="wr_choir_cloth", name="robe"))
    p.append(hem_tube(fn, 1.0, 0.035, "wr_choir_dark", n=40))
    hd = hood_down_fn(seed=4)
    p.append(cape(hd, nx=16, ny=10, thick=0.05, color="wr_choir_cloth", name="hood"))
    p.append(hem_tube(hd, 0.0, 0.03, "wr_choir_dark", n=20))
    # rust-stained white collar capelet, scalloped
    sc = cape_fn(length=0.55, w_top=1.16, flare=0.3, folds=10, fold_amp=0.03, back=0.7, back_flare=0.1, wrap=0.66, seed=42,
                 hem_curve=0.0)
    def scal(u, v):
        x, y, z = sc(u, v)
        return (x, y, z + 0.08 * abs(math.sin(u * math.pi * 7)) * v ** 2)
    p.append(cape(scal, nx=28, ny=5, thick=0.035, color="cloth_white", name="collar"))
    # stole down the front with rusted bells, rusted star pendant
    for s_ in (-1, 1):
        st = [(s_ * 0.45, 0.4, 4.12), (s_ * 0.55, -0.4, 4.08), (s_ * 0.38, -0.66, 3.8), (s_ * 0.36, -0.68, 3.0), (s_ * 0.36, -0.7, 2.3)]
        p.append(tube(st, 0.08, color="wr_choir_dark", segs=8, flat=0.25, smooth=3))
        p.append(lathe([(0.0, 0.0), (0.07, 0.0), (0.06, 0.04), (0.045, 0.12), (0.0, 0.14)], loc=(s_ * 0.36, -0.72, 2.12), color="rust", segs=12))
    for i in range(9):
        u = 0.1 + 0.8 * i / 8
        q = V(fn(u, 1.0))
        p.append(lathe([(0.0, -0.02), (0.05, -0.02), (0.045, 0.02), (0.03, 0.08), (0.0, 0.09)], loc=tuple(q + V((0, 0.02, -0.12))), color="rust", segs=10))
        p.append(tube([tuple(q), tuple(q + V((0, 0.02, -0.04)))], 0.008, color="rust_dark", segs=4))
    chain = [(math.sin(a) * 0.62, -0.7 * abs(math.cos(a)) - 0.0, 4.05 - 0.45 * math.cos(a)) for a in [lerp(-0.5, 0.5, i / 16) * math.pi for i in range(17)]]
    p.append(tube(chain, 0.012, color="rust_dark", segs=4))
    p.append(star(V((0, -0.74, 3.58)), (0, -1, 0), 0.13, 0.04, "rust", inner=0.45))
    export(p, safe_name("Choir Robes"), CAT, BODY_BACK, NOTE,
           notes="Epic, Rust Choir. Rust-red hooded choir robe, stained white collar, stole with rusted bells, a dimmed iron star.")


def lamplighters_long_coat():
    p = []
    import wearables_head as WH
    for (u0, u1, sd) in ((0.0, 0.5, 51), (0.5, 1.0, 52)):
        fn = cape_fn(length=3.2, w_top=1.1, flare=0.38, folds=5, fold_amp=0.07, hem_curve=0.1, seed=50, back_flare=0.3)
        p.append(cape(fn, nx=14, ny=24, thick=0.05, color="wr_lamp_wool", name="coat", u0=u0 + (0.004 if u0 > 0 else 0), u1=u1 - (0.004 if u1 < 1 else 0)))
    p.append(hem_tube(fn, 1.0, 0.025, "wr_lamp_wool_dark", n=40))
    p.append(edge_tube(fn, 0.5, 0.02, "wr_lamp_wool_dark", v0=0.62, v1=1.0, n=10))
    cp = cape_fn(length=1.0, w_top=1.16, flare=0.42, folds=6, fold_amp=0.05, back=0.7, back_flare=0.2, wrap=0.66, seed=53)
    p.append(cape(cp, nx=26, ny=9, thick=0.045, color="wr_lamp_wool_dark", name="capelet"))
    p.append(hem_tube(cp, 1.0, 0.025, "wr_leather_tan", n=40))
    S = fn_surf(fn, 0.05)
    p.append(strap_on(S, [(0.3, 0.42), (0.5, 0.42), (0.7, 0.42)], 0.1, 0.03, "wr_lamp_wool_dark", samples=12, off=0.0))
    for u in (0.32, 0.68):
        q, n = S.at(u, 0.42, 0.03)
        p.append(button(q, n, 0.05, 0.035, "brass"))
    q, n = on(cp, 0.5, 0.45, 0.0, 0.045)
    p += WH.lantern_badge(q, n, 1.6)
    q, n = S.at(0.62, 0.48, 0.0)
    p.append(tube([tuple(q), tuple(q + n * 0.1 + V((0, 0, -0.06))), tuple(q + n * 0.09 + V((0, 0, -0.2))), tuple(q + n * 0.02 + V((0, 0, -0.22)))],
                  0.018, color="brass", segs=6, smooth=2))
    p += clasp_front("brass", "glass_amber", 0.07, 4.0)
    export(p, safe_name("Lamplighter's Long Coat"), CAT, BODY_BACK, NOTE,
           notes="Epic, Lamplighter set. Long brown wool coat-tail with back vent, capelet with lantern badge, half-belt, hook.")


def wax_feather_cloak():
    p = []
    fn = cape_fn(length=2.9, w_top=1.1, flare=0.0, w_bottom=2.1, folds=3, fold_amp=0.05, hem_curve=0.6, seed=61, back_flare=0.5)
    p.append(cape(fn, nx=24, ny=20, thick=0.04, color="canvas", name="base"))
    rows = 7
    for j in range(rows):
        v = 0.1 + 0.88 * j / (rows - 1)
        n_f = 9 + j
        for k in range(n_f):
            u = (k + 0.5) / n_f
            q, nrm = on(fn, u, v, 0.02 + 0.012 * (rows - j), 0.04)
            L = 0.5 + 0.12 * j / rows
            fe = blade([(0, -0.02), (L * 0.35, -0.12), (L * 0.8, -0.1), (L, 0.0), (L * 0.8, 0.09), (L * 0.35, 0.11), (0, 0.02)], 0.02, spine=0.0, flat=0.8,
                       color="wr_wax_feather" if (k + j) % 4 else "feather_white")
            move(fe, rot=(0, 0, 0))
            down = (V(fn(u, min(v + 0.05, 1.0))) - V(fn(u, v))).normalized()
            out_ = V((2 * u - 1, 0, 0)) * 0.35
            d = (down + out_).normalized()
            y_ = nrm.cross(d).normalized()
            M = Matrix.Identity(4)
            for r_ in range(3):
                M[r_][0], M[r_][1], M[r_][2], M[r_][3] = d[r_], y_[r_], nrm[r_], q[r_]
            fe.data.transform(M)
            p.append(fe)
        pts = [tuple(on(fn, i / 24, v - 0.02, 0.04 + 0.012 * (rows - j), 0.04)[0]) for i in range(25)]
        p.append(tube(pts, 0.04, color="wr_wax", segs=6))
        for k in range(5):
            u = 0.1 + 0.8 * k / 4 + 0.03 * j
            q, nrm = on(fn, u % 1.0, v, 0.06 + 0.012 * (rows - j), 0.04)
            p.append(sphere(0.035, loc=tuple(q + V((0, 0, -0.06))), color="wr_wax", segs=8, rings=6, scale=(0.8, 0.8, 1.8)))
    p.append(collar_cord("wood", 0.05, z=4.1, y_back=0.66))
    p += clasp_front("bronze", None, 0.07, 4.0)
    export(p, safe_name("Wax-Feather Cloak"), CAT, BODY_BACK, NOTE,
           notes="Legendary, Icarus. Rows of feathers bound with dripping wax onto a canvas cloak that spreads like folded wings.")


def snow_queens_train():
    p = []
    base = cape_fn(length=4.4, w_top=1.1, flare=0.9, folds=6, fold_amp=0.1, hem_curve=0.25, seed=71, back_flare=0.4)
    def train(u, v):
        x, y, z = base(u, v)
        if z < 0.3:
            d = 0.3 - z
            y += d * 0.97
            z = 0.04 + 0.26 * math.exp(-d / 0.26)
        return (x, y, z)
    p.append(cape(train, nx=28, ny=34, thick=0.04, color="wr_snow_silk", name="train"))
    p.append(hem_tube(train, 1.0, 0.04, "frost", n=48))
    p.append(edge_tube(train, 0.0, 0.03, "frost", v0=0.05, n=30))
    p.append(edge_tube(train, 1.0, 0.03, "frost", v0=0.05, n=30))
    def flake(q, n, r):
        x, y, z = frame(n)
        out = []
        for k in range(3):
            a = math.pi * k / 3
            d = x * math.cos(a) + y * math.sin(a)
            out.append(tube([tuple(q - d * r), tuple(q + d * r)], r * 0.07, color="wr_snow_blue", segs=4))
            for sg in (-1, 1):
                b = q + d * r * 0.6 * sg
                for t in (-1, 1):
                    e = x * math.cos(a + t * 0.6) + y * math.sin(a + t * 0.6)
                    out.append(tube([tuple(b), tuple(b + e * r * 0.3 * sg)], r * 0.05, color="wr_snow_blue", segs=4))
        return out
    rnd = random.Random(7)
    for k in range(9):
        u, v = rnd.uniform(0.15, 0.85), rnd.uniform(0.3, 0.9)
        q, n = on(train, u, v, 0.005, 0.04)
        p += flake(q, n, rnd.uniform(0.1, 0.18))
    p.append(tube([(-1.05, 0.0, 4.1), (-0.55, 0.6, 4.16), (0, 0.72, 4.2), (0.55, 0.6, 4.16), (1.05, 0.0, 4.1)], 0.13, color="fur_white", segs=10, smooth=3))
    for s_ in (-1, 1):
        for k in range(3):
            p.append(place(cone(0.05, 0.22 - k * 0.04, color="crystal", segs=6), V((s_ * (1.0 - k * 0.06), 0.0 + k * 0.05, 4.2)),
                           V((s_ * 0.3, -0.1 + k * 0.1, 1)).normalized()))
    export(p, safe_name("Snow Queen's Train"), CAT, BODY_BACK, NOTE,
           notes="Legendary, Snow Queen. Ice-white silk train pooling on the ground, frost hem, snowflake embroidery, fur collar.")


def aurora_pelt_cloak():
    p = []
    fn = cape_fn(length=2.9, w_top=1.12, flare=0.55, folds=5, fold_amp=0.09, hem_rag=0.25, seed=81)
    p.append(cape(fn, nx=26, ny=24, thick=0.07, color="wr_aurora_fur", name="pelt"))
    for i in range(30):
        u = (i + 0.5) / 30
        q, n = on(fn, u, 0.995, 0.0, 0.07)
        p.append(place(cone(0.06, 0.16, color="wr_aurora_fur" if i % 3 else "wr_aurora_fur_dark", segs=5), q, (n * 0.3 + V((0, 0.1, -1))).normalized()))
    for i in range(3):
        uv = [(0.25 + 0.25 * i, 0.15), (0.2 + 0.28 * i, 0.5), (0.3 + 0.22 * i, 0.85)]
        S = fn_surf(fn, 0.07)
        p.append(strap_on(S, uv, 0.12, 0.02, "wr_aurora_fur_dark", samples=16, off=-0.01))
    # fox tail down the back, ruff, fox-head clasp on the right shoulder
    tq = [V(fn(0.5, 0.55)) + V((0, 0.07, 0)), V(fn(0.52, 0.75)) + V((0, 0.16, 0)), V(fn(0.48, 0.95)) + V((0, 0.2, 0)),
          V(fn(0.45, 1.0)) + V((0.05, 0.25, -0.35))]
    p.append(tube([tuple(x) for x in tq], [0.14, 0.2, 0.17, 0.0], color="wr_aurora_fur", segs=10, smooth=3))
    p.append(tube([tuple(V(curve([tuple(x) for x in tq])(0.82))), tuple(tq[-1])], [0.15, 0.0], color="fur_white", segs=10))
    p.append(tube([(-1.05, 0.0, 4.1), (-0.55, 0.6, 4.17), (0, 0.74, 4.22), (0.55, 0.6, 4.17), (1.05, 0.0, 4.1)], 0.14,
                  color="wr_aurora_fur_dark", segs=10, smooth=3))
    hc = V((-0.62, -0.62, 3.98))
    p.append(ico(0.17, loc=tuple(hc), color="wr_aurora_fur", subdiv=2, scale=(1.1, 1.0, 0.85)))
    sn = lathe([(0.0, 0.0), (0.11, 0.0), (0.08, 0.14), (0.03, 0.24), (0.0, 0.25)], color="wr_aurora_fur", segs=10)
    move(sn, rot=(90, 0, 0))
    move(sn, loc=tuple(hc + V((0, -0.08, -0.02))))
    p.append(sn)
    p.append(sphere(0.03, loc=tuple(hc + V((0, -0.33, -0.02))), color="onyx", segs=8, rings=5))
    for sx in (-1, 1):
        p.append(cone(0.07, 0.16, loc=tuple(hc + V((sx * 0.1, 0.05, 0.17))), rot=(-10, sx * 15, 0), color="wr_aurora_fur", segs=5))
        p.append(sphere(0.022, loc=tuple(hc + V((sx * 0.07, -0.13, 0.06))), color="onyx", segs=6, rings=4))
    p.append(tube([tuple(hc + V((0.1, 0, 0))), (0.0, -0.72, 3.98), (0.62, -0.62, 3.98), (1.05, -0.05, 4.06)], 0.03, color="leather_dark", segs=6, smooth=2))
    export(p, safe_name("Aurora-Pelt Cloak"), CAT, BODY_BACK, NOTE,
           notes="Legendary. Pale aurora-fox pelt cloak with teal-shaded streaks, tufted hem, fox tail and fox-head clasp.")


def headless_riders_cape():
    p = []
    fn = cape_fn(length=3.4, w_top=1.1, flare=0.7, folds=5, fold_amp=0.13, hem_rag=0.5, seed=91, flutter=0.06)
    p.append(cape(fn, nx=28, ny=28, thick=0.05, color="wr_rider_cloth", name="cape"))
    def lining(u, v):
        x, y, z = fn(u, v)
        n = fn_normal(fn, clamp(u, 0.01, 0.99), clamp(v, 0.01, 0.99))
        q = V((x, y, z)) - n * 0.045
        return tuple(q)
    p.append(cape(lining, nx=28, ny=24, thick=0.02, color="wr_rider_lining", name="lining", v1=0.92))
    def col(u, v):
        a = lerp(-0.36, 0.36, u) * TAU
        tips = abs(math.sin(u * math.pi * 4)) * 0.12 * v
        r = 0.74 + 0.38 * v ** 1.3
        return (r * math.sin(a), r * math.cos(a) * 0.95 + 0.05, 4.1 + 0.85 * v + tips)
    C = Surf(col, False, thick=0.05)
    p.append(C.build(32, 6, "wr_rider_cloth", "collar"))
    p.append(C.build(32, 5, "wr_rider_lining", "collar_lining", off=-0.025, thick=0.02, v0=0.05, v1=0.98))
    p.append(tube([tuple(C.at(i / 32, 1.0, -0.02)[0]) for i in range(33)], 0.025, color="silver", segs=6))
    qa, _ = C.at(0.0, 0.05, 0.0)
    qb, _ = C.at(1.0, 0.05, 0.0)
    for i in range(11):
        t = (i + 0.5) / 11
        c = V(qa).lerp(V(qb), t) + V((0, -0.25 * math.sin(math.pi * t), -0.18 * math.sin(math.pi * t)))
        p.append(torus(0.045, 0.012, loc=tuple(c), rot=(0, 90 if i % 2 else 0, 0), scale=(1, 0.6, 1), color="silver", seg=10, seg2=4))
    for q in (qa, qb):
        p.append(place(lathe([(0.0, 0.0), (0.08, 0.0), (0.08, 0.03), (0.0, 0.05)], color="silver", segs=12), V(q), (0, -1, 0)))
    export(p, safe_name("Headless Rider's Cape"), CAT, BODY_BACK, NOTE,
           notes="Legendary, Headless Horseman. Ragged black riding cape with blood-dark lining, tall stiff collar, silver chain.")


def patchwork_of_strays():
    p = []
    fn = cape_fn(length=3.1, w_top=1.1, flare=0.55, folds=5, fold_amp=0.09, hem_curve=0.2, seed=101)
    mats = ["wr_patch_1", "wr_patch_2", "wr_patch_3", "wr_patch_4", "wr_patch_5", "wr_patch_6", "burlap", "canvas", "cloth_grey", "tarp_blue"]
    rnd = random.Random(5)
    nu, nv = 5, 6
    ucuts = [0.0] + sorted(rnd.uniform(0.12, 0.88) for _ in range(nu - 1)) + [1.0]
    for j in range(nv):
        v0, v1 = j / nv, (j + 1) / nv
        off = rnd.uniform(-0.06, 0.06)
        cuts = [0.0] + [clamp(c + off, 0.05, 0.95) for c in ucuts[1:-1]] + [1.0]
        for i in range(nu):
            p.append(cape(fn, nx=4, ny=4, thick=0.045 + 0.004 * ((i + j) % 2), color=rnd.choice(mats), name="patch",
                          u0=cuts[i], u1=cuts[i + 1], v0=v0, v1=v1))
            if i > 0:
                S = fn_surf(fn, 0.05)
                p.append(stitch_on(S, [(cuts[i], v0), (cuts[i], v1)], "bone", samples=10, off=0.004, length=0.04, gap=0.035, width=0.014))
        if j > 0:
            p.append(stitch_on(fn_surf(fn, 0.05), [(0.0, v0), (0.5, v0), (1.0, v0)], "bone", samples=30, off=0.004, length=0.04, gap=0.035))
    p.append(hem_tube(fn, 1.0, 0.03, "leather", n=40))
    # region pins (one per region visited)
    pin_cols = [("paint_red", "brass"), ("paint_blue", "steel"), ("paint_green", "brass"), ("paint_yellow", "copper"),
                ("paint_white", "steel"), ("r_epic", "brass")]
    for k, (c, rim) in enumerate(pin_cols):
        q, n = on(fn, 0.25 + 0.1 * k + rnd.uniform(-0.03, 0.03), 0.2 + 0.08 * (k % 3), 0.01, 0.05)
        p.append(place(cyl(0.07, 0.025, color=rim, segs=14), q, n))
        p.append(place(cyl(0.055, 0.02, color=c, segs=14), q + n * 0.012, n))
    for k in range(4):
        q, n = on(fn, rnd.uniform(0.15, 0.85), rnd.uniform(0.45, 0.9), 0.01, 0.05)
        p.append(button(q, n, 0.045, 0.03, rnd.choice(["bone", "wood", "brass"])))
    p.append(collar_cord("leather", 0.035, z=4.1, y_back=0.67))
    p += clasp_front("brass", None, 0.06, 4.0)
    export(p, safe_name("Patchwork of Strays"), CAT, BODY_BACK, NOTE,
           notes="Legendary. Cloak stitched from scraps of every Stray's cloth, mismatched buttons and a pin for each region.")


def starless_cloak():
    p = []
    fn = cape_fn(length=3.4, w_top=1.1, flare=0.6, folds=5, fold_amp=0.12, hem_curve=0.25, seed=111, hem_point=0.15)
    p.append(cape(fn, nx=28, ny=28, thick=0.05, color="wr_starless", name="cloak"))
    p.append(hem_tube(fn, 1.0, 0.014, "glow_void_edge", n=48, off=0.0))
    p.append(edge_tube(fn, 0.0, 0.012, "glow_void_edge", v0=0.04, n=30))
    p.append(edge_tube(fn, 1.0, 0.012, "glow_void_edge", v0=0.04, n=30))
    H = Surf(hood_P(peak=0.3, seed=12), closed_u=False, thick=0.05,
             fold=lambda u, v: 0.025 * (0.5 + 0.5 * math.sin(u * TAU * 7 + 0.3)) * (1 - v) ** 1.5)
    p.append(H.build(36, 16, "wr_starless", "hood"))
    rim = [H.at(0.0, 0.8 * (1 - i / 25), 0.0)[0] for i in range(26)] + [H.at(1.0, 0.8 * i / 25, 0.0)[0] for i in range(1, 26)]
    p.append(tube([tuple(q) for q in rim], 0.016, color="glow_void_edge", segs=6))
    p.append(H.build(30, 6, "void", "shadow", v0=0.15, v1=0.75, off=-0.04, thick=0.01, u0=0.02, u1=0.98))
    p.append(tube([tuple(H.at(u / 30, 0.0, 0.0)[0]) for u in range(31)], 0.012, color="glow_void_edge", segs=5))
    p.append(place(cyl(0.08, 0.04, color="void", segs=16), V((0, -0.68, 3.86)), (0, -1, 0)))
    p.append(place(torus(0.08, 0.008, color="glow_void_edge", seg=16, seg2=4), V((0, -0.7, 3.86)), (0, -1, 0)))
    export(p, safe_name("Starless Cloak"), CAT, BODY_BACK, NOTE,
           notes="Mythic, Depth Lord: the Nameless. Light-eating black hooded cloak outlined by a thin white void edge (_Glow).")


def sky_ray_membrane():
    p = []
    def w_of(v):
        if v < 0.32:
            return lerp(1.1, 2.55, sstep(0.0, 0.32, v) ** 0.8)
        return 2.55 * (1 - (v - 0.32) / 0.68) ** 1.3 + 0.05
    def mem(u, v):
        s_ = 2 * u - 1
        x = s_ * w_of(v)
        z = 4.05 - 2.7 * v + 0.45 * abs(s_) ** 2 * math.sin(math.pi * min(v / 0.6, 1.0)) * (1 - v)
        y = 0.64 + 0.22 * v + 0.35 * abs(s_) ** 2 + 0.04 * math.sin(s_ * 9 + v * 6) * abs(s_)
        z += 0.06 * math.sin(abs(s_) * 7 - v * 3) * abs(s_)
        return (x, y, z)
    p.append(cape(mem, nx=32, ny=22, thick=0.035, color="wr_skyray", name="membrane"))
    def belly(u, v):
        q = V(mem(u, v)) - fn_normal(mem, clamp(u, 0.01, 0.99), clamp(v, 0.01, 0.99)) * 0.03
        return tuple(q)
    p.append(cape(belly, nx=32, ny=20, thick=0.012, color="wr_skyray_belly", name="belly", v1=0.95))
    pts = [tuple(on(mem, 0.5, v / 20, 0.02, 0.035)[0]) for v in range(21)]
    p.append(tube(pts, [0.07] * 10 + [0.06, 0.055, 0.05, 0.045, 0.04, 0.035, 0.03, 0.03, 0.03, 0.03, 0.03], color="wr_skyray", segs=8))
    for k in range(5):
        for s_ in (-1, 1):
            ue = 0.5 + s_ * 0.5
            vv = 0.08 + k * 0.1
            ray = [tuple(on(mem, lerp(0.5, ue, t / 10), lerp(0.05 + 0.02 * k, vv + 0.18, t / 10), 0.0, 0.035)[0]) for t in range(11)]
            p.append(tube(ray, 0.018, color="wr_skyray_belly", segs=4))
    tail = [V(mem(0.5, 1.0))]
    for i in range(1, 9):
        tail.append(tail[0] + V((0.08 * math.sin(i * 0.8), 0.12 * i, -0.22 * i)))
    p.append(tube([tuple(t) for t in tail], [0.06 * (1 - i / 9) + 0.008 for i in range(9)], color="wr_skyray", segs=6, smooth=2))
    for k in range(14):
        for s_ in (-1, 1):
            t = (k + 0.5) / 14
            u = 0.5 + s_ * 0.5 * (0.85 + 0.1 * math.sin(k))
            v = lerp(0.18, 0.85, t)
            q, n = on(mem, u if abs(u - 0.5) < 0.49 else 0.5 + s_ * 0.47, v, 0.0, 0.035)
            p.append(sphere(0.03, loc=tuple(q), color="glow_cyan", segs=6, rings=4))
    p.append(tube([(-1.05, 0.05, 4.08), (-0.55, 0.6, 4.14), (0, 0.7, 4.16), (0.55, 0.6, 4.14), (1.05, 0.05, 4.08)], 0.07,
                  color="wr_skyray", segs=8, smooth=3))
    p += clasp_front("steel_dark", "glow_cyan", 0.06, 4.0)
    export(p, safe_name("Sky-Ray Membrane"), CAT, BODY_BACK, NOTE,
           notes="Mythic. Wide sky-ray membrane cape with cartilage rays, pale belly, whip tail and cyan photophores (_Glow).")


def cloak_of_falling_stars():
    p = []
    fn = cape_fn(length=3.3, w_top=1.1, flare=0.6, folds=5, fold_amp=0.11, hem_curve=0.25, seed=121)
    p.append(cape(fn, nx=28, ny=26, thick=0.05, color="wr_night_wool", name="cloak"))
    p.append(hem_tube(fn, 1.0, 0.025, "silver", n=48))
    rnd = random.Random(12)
    for k in range(8):
        u0, v0 = rnd.uniform(0.12, 0.88), rnd.uniform(0.12, 0.75)
        du, dv = rnd.uniform(-0.12, 0.12), rnd.uniform(0.12, 0.22)
        trail = [on(fn, clamp(u0 - du * t, 0.02, 0.98), clamp(v0 - dv * t, 0.02, 0.98), 0.012, 0.05) for t in [i / 8 for i in range(9)]]
        p.append(tube([tuple(q) for q, _ in trail], [0.03 * (1 - i / 9) + 0.004 for i in range(9)], color="glow_stardust", segs=5))
        q, n = trail[0]
        p.append(star(q, n, rnd.uniform(0.07, 0.11), 0.03, "glow_star"))
    for k in range(30):
        q, n = on(fn, rnd.uniform(0.05, 0.95), rnd.uniform(0.05, 0.97), 0.006, 0.05)
        p.append(ico(rnd.uniform(0.012, 0.022), loc=tuple(q), color="glow_star", subdiv=1))
    p.append(collar_cord("silver", 0.03, z=4.1, y_back=0.67))
    p += clasp_front("silver", "glow_star", 0.07, 4.0)
    export(p, safe_name("Cloak of Falling Stars"), CAT, BODY_BACK, NOTE,
           notes="Mythic, Star-Eater. Night-blue cloak streaked with falling stars and starlight trails (_Glow), silver trim.")


def the_night_sky():
    p = []
    fn = cape_fn(length=3.5, w_top=1.1, flare=0.65, folds=5, fold_amp=0.1, hem_curve=0.25, seed=131)
    p.append(cape(fn, nx=30, ny=28, thick=0.05, color="wr_celest_navy", name="sky"))
    p.append(hem_tube(fn, 1.0, 0.035, "wr_whitegold", n=48))
    p.append(edge_tube(fn, 0.0, 0.03, "wr_whitegold", v0=0.04, n=30))
    p.append(edge_tube(fn, 1.0, 0.03, "wr_whitegold", v0=0.04, n=30))
    consts = [[(0.25, 0.2), (0.32, 0.26), (0.4, 0.24), (0.47, 0.3), (0.45, 0.4), (0.36, 0.42)],
              [(0.62, 0.35), (0.7, 0.3), (0.76, 0.38), (0.72, 0.48), (0.64, 0.46)],
              [(0.3, 0.6), (0.38, 0.66), (0.46, 0.63), (0.55, 0.7), (0.62, 0.78)],
              [(0.68, 0.62), (0.75, 0.7), (0.8, 0.82)]]
    for cst in consts:
        for i, (u, v) in enumerate(cst):
            q, n = on(fn, u, v, 0.008, 0.05)
            p.append(star(q, n, 0.07 if i % 2 else 0.095, 0.025, "glow_star"))
        for a_, b_ in zip(cst[:-1], cst[1:]):
            line = [tuple(on(fn, lerp(a_[0], b_[0], t / 6), lerp(a_[1], b_[1], t / 6), 0.004, 0.05)[0]) for t in range(7)]
            p.append(tube(line, 0.007, color="glow_whitegold", segs=4))
    rnd = random.Random(13)
    for k in range(40):
        t = rnd.random()
        u = lerp(0.1, 0.9, t) + rnd.gauss(0, 0.04)
        v = lerp(0.85, 0.15, t) + rnd.gauss(0, 0.05)
        q, n = on(fn, clamp(u, 0.03, 0.97), clamp(v, 0.03, 0.97), 0.005, 0.05)
        p.append(ico(rnd.uniform(0.01, 0.02), loc=tuple(q), color="glow_stardust", subdiv=1))
    def col(u, v):
        a = lerp(-0.4, 0.4, u) * TAU
        r = 0.74 + 0.12 * v
        return (r * math.sin(a), r * math.cos(a) * 0.95, 4.08 + 0.3 * v + 0.05 * math.sin(u * math.pi * 9) * v)
    C = Surf(col, False, thick=0.04)
    p.append(C.build(36, 3, "wr_whitegold", "collar"))
    for k in range(7):
        q, n = C.at((k + 0.5) / 7, 0.55, 0.0)
        p.append(star(q, n, 0.045, 0.015, "glow_star"))
    q = V((0, -0.74, 3.98))
    cres = slab([(math.cos(a) * 0.15, math.sin(a) * 0.15) for a in [math.radians(x) for x in range(40, 330, 20)]] +
                [(math.cos(a) * 0.1 + 0.05, math.sin(a) * 0.1) for a in [math.radians(x) for x in range(320, 30, -20)]],
                0.04, color="wr_whitegold")
    p.append(place(cres, q, (0, -1, 0)))
    p.append(star(q + V((0.05, -0.03, 0)), (0, -1, 0), 0.05, 0.02, "glow_star"))
    for s_ in (-1, 1):
        p.append(tube([(s_ * 0.06, -0.74, 3.98), (s_ * 0.5, -0.58, 4.03), (s_ * 0.95, -0.12, 4.06)], 0.02, color="wr_whitegold", segs=6, smooth=2))
    export(p, safe_name("The Night Sky"), CAT, BODY_BACK, NOTE,
           notes="Celestial. Night-blue cloak showing the Living Sky: glow_star constellations, a starlight Milky Way, white-gold trim.")


BUILDERS = [
    ("Tarp_Cloak", tarp_cloak),
    ("Burlap_Poncho", burlap_poncho),
    ("Red_Hooded_Cloak", red_hooded_cloak),
    ("Ash_Shroud", ash_shroud),
    ("Moth_Wing_Cape", moth_wing_cape),
    ("Kelp_Cape", kelp_cape),
    ("Thorn_Mantle", thorn_mantle),
    ("Oilskin_of_the_Keeper", oilskin_of_the_keeper),
    ("Mirage_Veil", mirage_veil),
    ("Choir_Robes", choir_robes),
    ("Lamplighters_Long_Coat", lamplighters_long_coat),
    ("Wax_Feather_Cloak", wax_feather_cloak),
    ("Snow_Queens_Train", snow_queens_train),
    ("Aurora_Pelt_Cloak", aurora_pelt_cloak),
    ("Headless_Riders_Cape", headless_riders_cape),
    ("Patchwork_of_Strays", patchwork_of_strays),
    ("Starless_Cloak", starless_cloak),
    ("Sky_Ray_Membrane", sky_ray_membrane),
    ("Cloak_of_Falling_Stars", cloak_of_falling_stars),
    ("The_Night_Sky", the_night_sky),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
