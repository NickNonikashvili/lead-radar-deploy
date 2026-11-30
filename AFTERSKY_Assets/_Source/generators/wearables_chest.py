"""AFTERSKY wearables: Chest slot (armor, coats, robes, vests) -> Wearables/Chest.
Rigid shells fitted over the R15 UpperTorso (2 x 1 x 1.6 centred at z=3.2); coats flare to the waist.
Pivot = BodyFrontAttachment (0, -0.5, 3.2).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/wearables_chest.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wearables_common import *

CAT = CAT_CHEST
NOTE = "Accessory, BodyFrontAttachment. Pivot = front of the R15 UpperTorso (0, -0.5, 3.2)."


def u_at_x(P, v, x_target, u_lo, u_hi, it=40):
    """Find u in [u_lo, u_hi] where P(u, v).x == x_target (monotonic segment)."""
    a, b = u_lo, u_hi
    fa = P(a, v)[0] - x_target
    for _ in range(it):
        m = (a + b) / 2
        fm = P(m, v)[0] - x_target
        if (fa < 0) == (fm < 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def front_zip(S, v0, v1, color="steel", tape="cloth_black", u_eps=0.004):
    """Zipper along the front opening (edges at u=0 and u=1)."""
    out = []
    for u in (u_eps, 1 - u_eps):
        out.append(strap_on(S, [(u, v0), (u, v1)], 0.05, 0.008, tape, samples=20, off=-0.002))
        out.append(stitch_on(S, [(u, v0), (u, v1)], color=color, samples=30, off=0.006, length=0.02, gap=0.022,
                             width=0.05, height=0.012))
    return out


# ------------------------------------------------------------------------------------------------
def hi_vis_vest():
    p = []
    gapf = lambda v: 0.006 + 0.07 * sstep(0.62, 0.98, v)
    P = torso_P(z0=2.3, hw=1.1, hd=0.6, nexp=6, flare=0.05, gap=gapf, chest=0.03, neck=(0.7, 0.64), z_neck=4.1)
    fold = lambda u, v: 0.012 * (0.5 + 0.5 * nz(u * 9, v * 6, 0, 3)) + 0.01 * (0.5 + 0.5 * math.sin(u * TAU * 11)) * (1 - v)
    S = Surf(P, False, fold=fold, thick=0.035)
    p.append(S.build(48, 18, "wr_hivis", "vest"))
    # reflective band around the lower torso: orange backing + silver tape
    p.append(S.build(48, 1, "hivis_orange", "band_back", v0=0.205, v1=0.295, off=S.thick - 0.004, thick=0.01))
    p.append(S.build(48, 1, "wr_reflective", "band", v0=0.215, v1=0.285, off=S.thick - 0.002, thick=0.014))
    # vertical stripes up the front, over the shoulders and down the back
    for side in (1, -1):
        if side > 0:
            uf, ub, us = u_at_x(P, 0.5, 0.46, 0.02, 0.24), u_at_x(P, 0.5, 0.46, 0.26, 0.49), 0.25
        else:
            uf, ub, us = u_at_x(P, 0.5, -0.46, 0.76, 0.98), u_at_x(P, 0.5, -0.46, 0.51, 0.74), 0.75
        path = [(uf, 0.25), (uf, 0.78), (lerp(uf, us, 0.55), 0.93), (us, 0.965), (lerp(ub, us, 0.55), 0.93), (ub, 0.78), (ub, 0.25)]
        p.append(strap_on(S, path, 0.2, 0.01, "hivis_orange", samples=28, off=-0.003))
        p.append(strap_on(S, path, 0.15, 0.014, "wr_reflective", samples=28, off=0.0))
    # edge binding: hem, neckline/opening
    p.append(strap_on(S, [(0.0, 0.006), (0.5, 0.006), (1.0, 0.006)], 0.05, 0.012, "wr_mesh_hivis", samples=40))
    p.append(strap_on(S, [(0.0, 0.995), (0.5, 0.995), (1.0, 0.995)], 0.05, 0.012, "wr_mesh_hivis", samples=40))
    p += front_zip(S, 0.03, 0.74, color="plastic_grey", tape="wr_mesh_hivis")
    zp, zn = S.at(0.004, 0.66, 0.012)
    p.append(box((0.05, 0.02, 0.12), loc=zp + V((0.0, 0, -0.06)), color="plastic_black", bevel=0.01))
    # lower pockets with flaps, radio loop, clear ID holder
    for (u0, u1) in ((0.05, 0.17), (0.83, 0.95)):
        p.append(patch(S, u0, u1, 0.03, 0.18, 0.012, "wr_hivis", off=0.0, nu=6, nv=4, name="pocket"))
        p.append(patch(S, u0 - 0.005, u1 + 0.005, 0.16, 0.2, 0.016, "wr_mesh_hivis", off=0.012, nu=6, nv=2, name="flap"))
        p.append(stitch_on(S, [(u0 + 0.006, 0.035), (u0 + 0.006, 0.17)], "plastic_grey", samples=10, off=0.012))
        p.append(stitch_on(S, [(u1 - 0.006, 0.035), (u1 - 0.006, 0.17)], "plastic_grey", samples=10, off=0.012))
    p.append(patch(S, 0.86, 0.94, 0.48, 0.6, 0.006, "paper", off=0.004, nu=4, nv=3, name="card"))
    p.append(patch(S, 0.855, 0.945, 0.47, 0.61, 0.006, "wr_clearglass", off=0.012, nu=4, nv=3, name="badge"))
    p.append(strap_on(S, [(0.12, 0.56), (0.12, 0.66)], 0.05, 0.02, "plastic_black", samples=6, off=0.0))
    export(p, safe_name("Hi-Vis Vest"), CAT, BODY_FRONT, NOTE,
           notes="Common. Reflective safety vest: mesh, silver/orange tape, zip, pockets, ID holder.")



def collar_P(gap=0.07, r0=(0.7, 0.64), z0=4.1, stand=0.18, fold_out=0.26, fold_down=0.24, lapel=0.0, tall=0.0, flare=0.0):
    """Shirt/coat collar around the neckline: u across the back (front gap), v from the stand base up and over
    to the folded outer edge. lapel > 0 drags the front tips down onto the chest."""
    prof = [(0.0, 0.0), (0.01, stand * 0.6 + tall * 0.6), (0.03 + flare * 0.5, stand + tall),
            (fold_out * 0.55 + flare, stand + tall + 0.04), (fold_out + flare, stand + tall - fold_down * 0.5),
            (fold_out + 0.05 + flare, stand + tall - fold_down)]
    f = curve([(a, b, 0) for a, b in prof])

    def P(u, v):
        t = gap + (1 - 2 * gap) * u
        ang = t * TAU
        c = math.cos(ang)
        q = f(v)
        rr = 1.0 + q.x / r0[0]
        x, y = r0[0] * rr * math.sin(ang), -r0[1] * rr * c
        z = z0 + q.y
        if lapel and c > 0.3:
            k = ((c - 0.3) / 0.7) ** 1.5 * sstep(0.45, 1.0, v)
            z -= lapel * k
            y -= 0.12 * k
            x *= 1 + 0.3 * k
        return (x, y, z)
    return P


def hem_belt(S, v, width, color, buckle_u=None, buckle_col="steel", thick=0.03, samples=48, u0=0.0, u1=1.0, closed=False):
    out = [strap_on(S, [(u0, v), ((u0 + u1) / 2, v), (u1, v)], width, thick, color, samples=samples, off=0.0)]
    if buckle_u is not None:
        q, n = S.at(buckle_u, v, thick)
        t = (S.at(buckle_u + 0.01, v)[0] - S.at(buckle_u - 0.01, v)[0]).normalized()
        out += buckle(q, n, t, width * 1.25, width * 1.1, 0.03, 0.03, buckle_col)
    return out


def leather_jacket():
    p = []
    gapf = lambda v: 0.008 + 0.06 * sstep(0.72, 1.0, v)
    P = torso_P(z0=2.2, hw=1.1, hd=0.6, nexp=6, flare=0.04, gap=gapf, chest=0.03, neck=(0.7, 0.64), z_neck=4.12)
    fold = lambda u, v: 0.018 * (0.5 + 0.5 * nz(u * 7, v * 5, 0, 1)) + 0.03 * (0.5 + 0.5 * math.sin(u * TAU * 9)) * (1 - sstep(0.06, 0.2, v))
    S = Surf(P, False, fold=fold, thick=0.045)
    p.append(S.build(48, 18, "wr_leather_brown", "jacket"))
    p.append(S.build(48, 1, "wr_leather_brown", "waistband", v0=0.0, v1=0.07, off=S.thick - 0.01, thick=0.04, bevel=True))
    p += hem_belt(S, 0.035, 0.07, "wr_leather_brown", buckle_u=0.1, buckle_col="chrome", thick=0.012)
    C = Surf(collar_P(gap=0.065, lapel=0.32), False, thick=0.04)
    p.append(C.build(40, 7, "wr_leather_brown", "collar"))
    for u in (0.0, 1.0):
        q, n = C.at(u, 0.95, 0.0)
        p.append(button(q, n, 0.035, 0.025, "chrome"))
    p += front_zip(S, 0.02, 0.97, color="chrome", tape="wr_leather_black")
    zp, zn = S.at(0.004, 0.9, 0.012)
    p.append(box((0.05, 0.02, 0.12), loc=zp + V((0.0, 0, -0.06)), color="chrome", bevel=0.01))
    # slanted zip pockets, chest pocket, epaulettes, seams
    for (ua, va, ub, vb) in ((0.07, 0.12, 0.16, 0.32), (0.93, 0.12, 0.84, 0.32), (0.86, 0.55, 0.94, 0.62)):
        p.append(strap_on(S, [(ua, va), (ub, vb)], 0.05, 0.012, "wr_leather_black", samples=8, off=0.0))
        p.append(stitch_on(S, [(ua, va), (ub, vb)], "chrome", samples=12, off=0.01, length=0.016, gap=0.014, width=0.04))
        q, n = S.at(ub, vb, 0.02)
        p.append(place(box((0.035, 0.07, 0.015), color="chrome", bevel=0.005), q, n))
    for u in (0.25, 0.75):
        p.append(strap_on(S, [(u, 0.8), (u, 0.9), (u, 0.97)], 0.14, 0.025, "wr_leather_brown", samples=8, off=0.0))
        q, n = S.at(u, 0.95, 0.025)
        p.append(button(q, n, 0.03, 0.02, "chrome"))
    p.append(welt_on(S, [(0.0, 0.72), (0.5, 0.72), (1.0, 0.72)], 0.012, "leather_dark", samples=40))
    for u in (0.2, 0.3, 0.7, 0.8):
        p.append(welt_on(S, [(u, 0.08), (u, 0.72)], 0.011, "leather_dark", samples=12))
    export(p, safe_name("Leather Jacket"), CAT, BODY_FRONT, NOTE,
           notes="Common, starter. Worn brown leather jacket: wide collar, chrome zips and snaps, waist belt, seams.")


def scrap_plate():
    p = []
    P = torso_P(z0=2.3, hw=1.12, hd=0.62, nexp=6, flare=0.03)
    S = Surf(P, True, thick=0.05, fold=lambda u, v: 0.015 * (0.5 + 0.5 * math.sin(v * 60)))
    p.append(S.build(48, 18, "wr_canvas_work", "padding"))
    wrap = lambda u0, u1, v0, v1: (lambda a, b: (lerp(u0, u1, a) % 1.0, lerp(v0, v1, b)))
    dome = lambda h: (lambda a, b: h * math.sin(math.pi * a) * math.sin(math.pi * b))
    plates = [(-0.14, 0.14, 0.46, 0.86, "paint_red", 0.07), (-0.16, 0.12, 0.1, 0.5, "paint_blue", 0.05),
              (0.34, 0.66, 0.15, 0.85, "rust", 0.06), (0.17, 0.3, 0.2, 0.7, "rust_dark", 0.03), (0.7, 0.83, 0.2, 0.7, "rust_light", 0.03)]
    for i, (u0, u1, v0, v1, colr, h) in enumerate(plates):
        p.append(patch(S, 0, 0, 0, 0, 0.05, colr, off=0.01 + 0.03 * (i == 0), nu=8, nv=8, shape=wrap(u0, u1, v0, v1), lift=dome(h)))
        for (a, b) in ((0.08, 0.1), (0.92, 0.1), (0.08, 0.9), (0.92, 0.9), (0.5, 0.06), (0.5, 0.94)):
            u, v = wrap(u0, u1, v0, v1)(a, b)
            q, n = S.at(u, v, 0.06 + 0.03 * (i == 0) + dome(h)(a, b))
            p.append(rivet(q, n, 0.03, "steel_dark"))
    # stop-sign border stripe + a dent in the door panel
    p.append(strap_on(S, [(-0.12 % 1.0, 0.5), (0.0, 0.5), (0.12, 0.5)], 0.035, 0.01, "paint_white", samples=12, off=0.085))
    for u in (-0.115 % 1.0, 0.115):
        p.append(strap_on(S, [(u, 0.5), (u, 0.82)], 0.035, 0.01, "paint_white", samples=8, off=0.08))
    # shoulder + girth straps with buckles
    for u in (0.12, 0.88):
        ub = 0.38 if u < 0.5 else 0.62
        us = 0.25 if u < 0.5 else 0.75
        p.append(strap_on(S, [(u, 0.75), (u, 0.86), (lerp(u, us, 0.6), 0.96), (lerp(ub, us, 0.6), 0.96), (ub, 0.86), (ub, 0.75)],
                          0.12, 0.03, "leather", samples=24, off=0.09))
        q, n = S.at(u, 0.8, 0.12)
        p += buckle(q, n, V((0, 0, 1)), 0.15, 0.13, 0.025, 0.025, "iron")
    p += hem_belt(S, 0.3, 0.1, "leather", buckle_u=0.25, buckle_col="iron", thick=0.03, u0=0.17, u1=0.83)
    p.append(strap_on(S, [(0.83, 0.3), (0.95, 0.3), (1.0, 0.3)], 0.1, 0.03, "leather", samples=10, off=0.0))
    p.append(strap_on(S, [(0.0, 0.3), (0.17, 0.3)], 0.1, 0.03, "leather", samples=10, off=0.0))
    export(p, safe_name("Scrap Plate"), CAT, BODY_FRONT, NOTE,
           notes="Uncommon, Forge. Breastplate riveted from a stop sign, a car door and rusted scrap over canvas, leather straps.")


def lamplighters_coat():
    p = []
    P = torso_P(z0=1.95, hw=1.1, hd=0.6, nexp=6, flare=0.16, flare_y=0.12, chest=0.04, neck=(0.7, 0.65), z_neck=4.12,
                gap=lambda v: 0.004)
    fold = lambda u, v: 0.04 * (0.5 - 0.5 * math.cos(u * TAU * 7 + 0.4)) * (1 - sstep(0.0, 0.4, v)) + 0.01 * (0.5 + 0.5 * nz(u * 6, v * 4, 0, 6))
    S = Surf(P, False, fold=fold, thick=0.05)
    p.append(S.build(48, 20, "wr_lamp_wool", "coat"))
    p.append(patch(S, 0.86, 1.0, 0.05, 0.86, 0.025, "wr_lamp_wool", off=0.0, nu=4, nv=12, name="placket"))
    C = Surf(collar_P(gap=0.06, stand=0.22, fold_out=0.2, fold_down=0.18, lapel=0.18), False, thick=0.045)
    p.append(C.build(40, 7, "wr_lamp_wool_dark", "collar"))
    for row in range(3):
        v = 0.42 + row * 0.13
        for u in (0.04, 0.9):
            q, n = S.at(u, v, 0.02)
            p.append(button(q, n, 0.055, 0.035, "brass"))
    p += hem_belt(S, 0.27, 0.09, "leather_dark", buckle_u=0.0 + 0.002, buckle_col="brass", thick=0.025)
    # lantern hook on the left hip, pocket flaps, lantern badge, piping
    q, n = S.at(0.17, 0.27, 0.04)
    p.append(place(box((0.08, 0.14, 0.04), color="brass", bevel=0.01), q, n, (0, 0, 1)))
    p.append(tube([tuple(q + n * 0.04), tuple(q + n * 0.12 + V((0, 0, -0.08))), tuple(q + n * 0.1 + V((0, 0, -0.2))),
                   tuple(q + n * 0.03 + V((0, 0, -0.22)))], 0.018, color="brass", segs=6, smooth=2))
    for (u0, u1) in ((0.08, 0.2), (0.8, 0.92)):
        p.append(patch(S, u0, u1, 0.16, 0.21, 0.02, "wr_lamp_wool_dark", off=0.01, nu=5, nv=2))
    q, n = S.at(0.12, 0.66, 0.01)
    import wearables_head as WH
    p += WH.lantern_badge(q, n, 1.3)
    p.append(edge_piping(S, 0.0))
    export(p, safe_name("Lamplighter's Coat"), CAT, BODY_FRONT, NOTE,
           notes="Uncommon, Lamplighter set. Brown wool frock coat to the waist, brass buttons and lantern hook, lantern badge.")


def edge_piping(S, v, color="wr_leather_tan", r=0.018, n=48):
    return tube([tuple(S.at(i / n, v, -0.01)[0]) for i in range(n + 1)], r, color=color, segs=6)


def barkhide_vest():
    p = []
    P = torso_P(z0=2.3, hw=1.1, hd=0.6, nexp=6, flare=0.04, gap=lambda v: 0.03 + 0.05 * sstep(0.7, 1.0, v), neck=(0.72, 0.66))
    S = Surf(P, False, thick=0.045, fold=lambda u, v: 0.01 * (0.5 + 0.5 * nz(u * 8, v * 6, 0, 2)))
    p.append(S.build(48, 16, "wr_leather_brown", "vest"))
    rnd = random.Random(4)
    rows = [(0.06, 0.26), (0.24, 0.44), (0.42, 0.62), (0.6, 0.8)]
    for ri, (v0, v1) in enumerate(rows):
        k = 0
        u = 0.035 + (0.04 if ri % 2 else 0.0)
        while u < 0.965:
            w = rnd.uniform(0.07, 0.1)
            u1 = min(u + w, 0.965)
            if u1 - u > 0.03:
                p.append(patch(S, u, u1, v0, v1 + 0.02, 0.05, "wr_bark_plate", off=0.005 + 0.01 * ri, nu=3, nv=3,
                               lift=lambda a, b: 0.02 * math.sin(math.pi * a) + 0.015 * b))
            u = u1 + 0.004
            k += 1
    # rawhide lacing across the front opening
    for i in range(6):
        v = 0.08 + i * 0.12
        qa, na = S.at(0.02, v, 0.02)
        qb, nb = S.at(0.98, v + 0.06, 0.02)
        p.append(tube([tuple(qa), tuple((qa + qb) / 2 + (na + nb) * 0.02), tuple(qb)], 0.015, color="wr_leather_tan", segs=5, smooth=2))
        qc, nc = S.at(0.98, v, 0.02)
        qd, nd = S.at(0.02, v + 0.06, 0.02)
        p.append(tube([tuple(qc), tuple((qc + qd) / 2 + (nc + nd) * 0.02), tuple(qd)], 0.015, color="wr_leather_tan", segs=5, smooth=2))
        for (q, n) in ((qa, na), (qc, nc)):
            p.append(grommet(q, n, 0.03, "bronze"))
    # boar-bristle fur collar
    pts = [tuple(S.at(u / 40, 0.96, 0.02)[0]) for u in range(41)]
    p.append(tube(pts, 0.1, color="fur_dark", segs=8))
    for k in range(18):
        q, n = S.at(0.03 + 0.94 * k / 17, 0.93, 0.06)
        p.append(place(cone(0.05, 0.16, color="fur_dark", segs=5), q, (n + V((0, 0, 0.8))).normalized()))
    export(p, safe_name("Barkhide Vest"), CAT, BODY_FRONT, NOTE,
           notes="Rare, Barkback Boar. Leather vest armoured with overlapping bark plates, rawhide lacing, bristle collar.")


def ash_shell_cuirass():
    p = []
    P = torso_P(z0=2.25, hw=1.12, hd=0.62, nexp=6, flare=0.04)
    S = Surf(P, True, thick=0.04)
    p.append(S.build(48, 14, "wr_leather_brown", "under"))
    wrap = lambda u0, u1, v0, v1: (lambda a, b: (lerp(u0, u1, a) % 1.0, lerp(v0, v1, b)))
    knob = lambda h, sd: (lambda a, b: h * math.sin(math.pi * a) ** 0.7 * math.sin(math.pi * b) ** 0.7 + 0.015 * nz(a * 6, b * 6, 0, sd))
    p.append(patch(S, 0, 0, 0, 0, 0.07, "wr_ashshell", off=0.02, nu=12, nv=10, shape=wrap(-0.19, 0.19, 0.42, 0.95), lift=knob(0.12, 1)))
    p.append(patch(S, 0, 0, 0, 0, 0.07, "wr_ashshell", off=0.02, nu=12, nv=10, shape=wrap(0.31, 0.69, 0.4, 0.95), lift=knob(0.08, 2)))
    for k in range(4):
        v0 = 0.04 + k * 0.1
        p.append(S.build(48, 2, "wr_ashshell", "lame", v0=v0, v1=v0 + 0.14, off=0.02 + 0.012 * k, thick=0.05,
                         bevel=True))
    for k in range(9):
        a = k / 8
        u, v = wrap(-0.19, 0.19, 0.42, 0.95)(a, 0.0)
        q, n = S.at(u, v, 0.1)
        p.append(place(cone(0.04, 0.12, color="wr_ashshell", segs=6), q, (n + V((0, 0, -1.2))).normalized()))
    for s in (0.25, 0.75):
        q, n = S.at(s, 0.94, 0.05)
        base = q
        tip = q + V((0.35 if s < 0.5 else -0.35, 0.05, 0.12))
        p.append(tube([tuple(base), tuple(base.lerp(tip, 0.5) + V((0, 0, 0.1))), tuple(tip)], [0.1, 0.07, 0.0], color="wr_ashshell", segs=8, smooth=3))
        q2, n2 = S.at(s, 0.6, 0.04)
        p += buckle(q2, n2, V((0, 0, 1)), 0.14, 0.12, 0.025, 0.025, "iron")
        p.append(strap_on(S, [(s, 0.45), (s, 0.75)], 0.1, 0.02, "leather", samples=8, off=0.0))
    export(p, safe_name("Ash-Shell Cuirass"), CAT, BODY_FRONT, NOTE,
           notes="Rare, Ash Crab. Knobbly ash-crab carapace breast and back plates with segmented belly lames, spikes.")


def wetsuit():
    p = []
    P = torso_P(z0=2.15, hw=1.08, hd=0.58, nexp=6, flare=0.0, chest=0.03, neck=(0.66, 0.62), z_neck=4.1)
    S = Surf(P, True, thick=0.035, fold=lambda u, v: 0.006 * (0.5 + 0.5 * nz(u * 9, v * 7, 0, 3)))
    p.append(S.build(48, 16, "wr_neoprene", "suit"))
    for (u0, u1) in ((0.17, 0.33), (0.67, 0.83)):
        p.append(patch(S, u0, u1, 0.06, 0.78, 0.008, "wr_neoprene_teal", off=-0.003, nu=4, nv=10))
        for u in (u0, u1):
            p.append(welt_on(S, [(u, 0.06), (u, 0.78)], 0.009, "wr_neoprene", samples=12, off=0.0))
    p.append(patch(S, 0.86, 1.14, 0.62, 0.8, 0.008, "wr_neoprene_teal", off=-0.003, nu=8, nv=3,
                   shape=lambda a, b: (lerp(-0.14, 0.14, a) % 1.0, lerp(0.62, 0.8, b))))
    p.append(Surf(revolve_P([(0.66, 4.06), (0.65, 4.2), (0.64, 4.32)], 1.0, 0.95), True, thick=0.04, sign=1.0)
             .build(40, 2, "wr_neoprene", "neckseal"))
    p.append(strap_on(S, [(0.5, 0.04), (0.5, 0.99)], 0.07, 0.008, "wr_neoprene_teal", samples=16, off=0.0))
    p.append(stitch_on(S, [(0.5, 0.05), (0.5, 0.98)], "brass", samples=40, off=0.008, length=0.018, gap=0.016, width=0.05))
    q, n = S.at(0.5, 0.08, 0.02)
    p.append(place(box((0.06, 0.14, 0.025), color="brass", bevel=0.008), q, n))
    p.append(tube([tuple(q + n * 0.02), tuple(q + n * 0.04 + V((0, 0.03, -0.3))), tuple(q + n * 0.03 + V((0.04, 0.02, -0.6)))],
                  0.015, color="cloth_black", segs=5, smooth=2))
    # weight belt
    p += hem_belt(S, 0.04, 0.12, "cloth_black", buckle_u=0.0, buckle_col="brass", thick=0.02, closed=True)
    for u in (0.12, 0.2, 0.8, 0.88, 0.42, 0.58):
        q, n = S.at(u, 0.04, 0.02)
        p.append(place(box((0.16, 0.14, 0.06), color="lead", bevel=0.02), q, n, (0, 0, 1)))
    export(p, safe_name("Wetsuit"), CAT, BODY_FRONT, NOTE,
           notes="Rare, Deep Sea set. Neoprene wetsuit top with teal panels, back zip and pull cord, lead weight belt (brass).")


def mirage_silk_robe():
    p = []
    P = torso_P(z0=1.85, hw=1.1, hd=0.6, nexp=6, flare=0.22, flare_y=0.16, neck=(0.7, 0.65))
    fold = lambda u, v: 0.05 * (0.5 - 0.5 * math.cos(u * TAU * 9 + 1.2 * math.sin(u * TAU * 2))) * (1 - sstep(0.0, 0.5, v)) + \
        0.012 * (0.5 + 0.5 * nz(u * 7, v * 5, 0, 8))
    S = Surf(P, True, thick=0.04, fold=fold)
    p.append(S.build(56, 22, "wr_silk_sand", "robe"))
    # crossover collar band (right over left), gold piping
    path = [(0.92, 0.25), (0.98, 0.5), (0.06, 0.78), (0.15, 0.95), (0.25, 0.99)]
    band_l = [(0.08, 0.25), (0.02, 0.5), (0.94, 0.78), (0.85, 0.95), (0.75, 0.99)]
    p.append(strap_on(S, band_l, 0.18, 0.02, "wr_silk_rose", samples=30, off=0.0))
    p.append(strap_on(S, path, 0.22, 0.03, "wr_silk_rose", samples=30, off=0.02))
    for side in (-0.1, 0.1):
        P_, N_ = uv_line(S, path, 30, 0.045)
        pass
    pp, nn = uv_line(S, path, 30, 0.05)
    p.append(tube([tuple(q) for q in pp], 0.015, color="gold", segs=5))
    # wide sash with knot and hanging ends, coin fringe
    p.append(S.build(56, 2, "wr_silk_rose", "sash", v0=0.2, v1=0.33, off=S.thick + 0.0, thick=0.05, bevel=False))
    q, n = S.at(0.08, 0.27, 0.06)
    p.append(place(sphere(0.12, color="wr_silk_rose", segs=12, rings=8, scale=(1.2, 0.8, 1)), q, n))
    for k, dx in enumerate((-0.05, 0.07)):
        p.append(tube([tuple(q + V((dx, -0.03, -0.05))), tuple(q + V((dx * 2, -0.08, -0.3))), tuple(q + V((dx * 3, -0.06, -0.62)))],
                      0.06, color="wr_silk_rose", segs=8, flat=0.35, smooth=3))
    for k in range(22):
        u = k / 22
        q, n = S.at(u, 0.2, 0.06)
        p.append(tube([tuple(q), tuple(q + V((0, 0, -0.08)))], 0.006, color="gold", segs=4))
        p.append(place(cyl(0.035, 0.008, color="gold", segs=10), q + V((0, 0, -0.1)) + n * 0.01, n))
    export(p, safe_name("Mirage-Silk Robe"), CAT, BODY_FRONT, NOTE,
           notes="Epic, Mirage Stalker. Flowing sand silk robe, rose crossover collar, knotted sash with a gold coin fringe.")


def frozen_legion_mail():
    p = []
    P = torso_P(z0=2.15, hw=1.1, hd=0.6, nexp=6, flare=0.05)
    S = Surf(P, True, thick=0.04, fold=lambda u, v: 0.012 * (0.5 + 0.5 * math.sin(u * 300) * math.sin(v * 160)))
    p.append(S.build(64, 18, "steel_dark", "mail"))
    for k in range(5):
        v0 = 0.04 + k * 0.105
        p.append(S.build(56, 2, "wr_ice_steel", "hoop", v0=v0, v1=v0 + 0.13, off=0.012 + 0.012 * (4 - k), thick=0.05, bevel=True))
        for u in (0.0, 0.5):
            q, n = S.at(u, v0 + 0.065, 0.07 + 0.012 * (4 - k))
            p.append(place(box((0.1, 0.05, 0.03), color="brass", bevel=0.01), q, n))
    for (u0, u1) in ((-0.2, 0.2), (0.3, 0.7)):
        p.append(patch(S, 0, 0, 0, 0, 0.06, "wr_ice_steel", off=0.02, nu=10, nv=4,
                       shape=lambda a, b, u0=u0, u1=u1: (lerp(u0, u1, a) % 1.0, lerp(0.58, 0.86, b))))
    for s in (0.25, 0.75):
        for k in range(4):
            p.append(patch(S, s - 0.11, s + 0.11, 0.7 + 0.06 * k, 0.86 + 0.045 * k, 0.045, "wr_ice_steel", off=0.04 + 0.03 * (3 - k),
                           nu=8, nv=3, lift=lambda a, b: 0.06 * math.sin(math.pi * a)))
        q, n = S.at(s, 0.9, 0.18)
        p.append(patch(S, s - 0.05, s + 0.05, 0.86, 0.98, 0.05, "frost", off=0.18, nu=3, nv=3))
    # rime and icicles
    for u in (0.05, 0.4, 0.62, 0.95):
        p.append(patch(S, u, u + 0.08, 0.8, 0.86, 0.03, "frost", off=0.08, nu=3, nv=2))
    rnd = random.Random(2)
    for k in range(16):
        u = k / 16 + rnd.uniform(-0.01, 0.01)
        q, n = S.at(u, 0.04, 0.08)
        L = rnd.uniform(0.08, 0.22)
        p.append(cone(0.03, L, loc=tuple(q + V((0, 0, -L / 2))), rot=(180, 0, 0), color="ice", segs=5))
    export(p, safe_name("Frozen Legion Mail"), CAT, BODY_FRONT, NOTE,
           notes="Epic, Frozen Legion set. Frost-rimed segmented legion plate over mail, layered shoulder lames, icicles.")


def queens_carapace_plate():
    p = []
    P = torso_P(z0=2.25, hw=1.12, hd=0.62, nexp=6, flare=0.04)
    S = Surf(P, True, thick=0.04)
    p.append(S.build(48, 14, "leather_dark", "under"))
    wrap = lambda u0, u1, v0, v1: (lambda a, b: (lerp(u0, u1, a) % 1.0, lerp(v0, v1, b)))
    knob = lambda h, sd: (lambda a, b: h * math.sin(math.pi * a) ** 0.6 * math.sin(math.pi * b) ** 0.6 + 0.03 * max(0.0, nz(a * 7, b * 7, 0, sd)))
    p.append(patch(S, 0, 0, 0, 0, 0.08, "wr_crabqueen", off=0.02, nu=14, nv=12, shape=wrap(-0.22, 0.22, 0.12, 0.97), lift=knob(0.16, 3)))
    p.append(patch(S, 0, 0, 0, 0, 0.08, "wr_crabqueen", off=0.02, nu=12, nv=10, shape=wrap(0.29, 0.71, 0.12, 0.95), lift=knob(0.1, 4)))
    for k in range(11):
        a = k / 10
        for b in (0.0,):
            u, v = wrap(-0.22, 0.22, 0.12, 0.97)(a, b)
            q, n = S.at(u, v, 0.1)
            p.append(place(cone(0.05, 0.14, color="wr_crabqueen", segs=6), q, (n + V((0, 0, -1.0))).normalized()))
    for k in range(6):
        u, v = wrap(-0.22, 0.22, 0.12, 0.97)(0.0 if k < 3 else 1.0, 0.25 + 0.25 * (k % 3))
        q, n = S.at(u, v, 0.1)
        p.append(place(cone(0.05, 0.18, color="wr_crabqueen", segs=6), q, n))
    rnd = random.Random(7)
    for (cu, cv) in ((0.09, 0.3), (0.93, 0.62), (0.45, 0.5)):
        for k in range(5):
            u, v = cu + rnd.uniform(-0.03, 0.03), cv + rnd.uniform(-0.05, 0.05)
            q, n = S.at(u % 1.0, v, 0.13)
            r = rnd.uniform(0.035, 0.06)
            p.append(place(cyl(r, r * 1.2, r_top=r * 0.6, color="wr_barnacle", segs=8), q + n * r * 0.4, n))
    q, n = S.at(0.0, 0.62, 0.18)
    p.append(setting(q, n, 0.12, 0.05, "wr_crabqueen"))
    p.append(sphere(0.1, loc=tuple(q + n * 0.08), color="pearl", segs=16, rings=10))
    for s in (0.25, 0.75):
        q, n = S.at(s, 0.96, 0.05)
        sx = 1 if s < 0.5 else -1
        pts = [q, q + V((sx * 0.25, 0.0, 0.18)), q + V((sx * 0.45, -0.05, 0.12)), q + V((sx * 0.55, -0.08, -0.05))]
        p.append(tube([tuple(x) for x in pts], [0.16, 0.13, 0.08, 0.0], color="wr_crabqueen", segs=10, smooth=3))
        q2, n2 = S.at(s, 0.5, 0.04)
        p.append(strap_on(S, [(s, 0.3), (s, 0.7)], 0.1, 0.02, "leather", samples=8, off=0.0))
        p += buckle(q2, n2, V((0, 0, 1)), 0.14, 0.12, 0.025, 0.025, "bronze")
    export(p, safe_name("Queen's Carapace Plate"), CAT, BODY_FRONT, NOTE,
           notes="Epic, Deep Crab Queen. Knobbled red crab-queen carapace with edge spikes, barnacles, a set pearl, claw pauldrons.")


def sentinel_plate():
    p = []
    P = torso_P(z0=2.2, hw=1.12, hd=0.62, nexp=6, flare=0.04)
    S = Surf(P, True, thick=0.04)
    p.append(S.build(48, 14, "steel", "under"))
    wrap = lambda u0, u1, v0, v1: (lambda a, b: (lerp(u0, u1, a) % 1.0, lerp(v0, v1, b)))
    ridge = lambda h: (lambda a, b: h * (1 - abs(2 * a - 1)) * (0.5 + 0.5 * b))
    p.append(patch(S, 0, 0, 0, 0, 0.07, "wr_sentinel", off=0.02, nu=10, nv=10, shape=wrap(-0.2, 0.2, 0.1, 0.92), lift=ridge(0.16)))
    p.append(patch(S, 0, 0, 0, 0, 0.07, "wr_sentinel", off=0.02, nu=10, nv=10, shape=wrap(0.3, 0.7, 0.1, 0.92), lift=ridge(0.08)))
    for (u0, u1) in ((-0.2, 0.2), (0.3, 0.7)):
        f = wrap(u0, u1, 0.1, 0.92)
        h = 0.16 if u0 < 0 else 0.08
        for a in (0.0, 1.0):
            pts = [tuple(S.at(*f(a, i / 10), 0.09 + ridge(h)(a, i / 10))[0]) for i in range(11)]
            p.append(tube(pts, 0.018, color="gold", segs=5))
        pts = [tuple(S.at(*f(i / 12, 0.0), 0.09)[0]) for i in range(13)]
        p.append(tube(pts, 0.018, color="gold", segs=5))
    # high gorget
    p.append(Surf(revolve_P([(0.7, 4.06), (0.71, 4.22), (0.8, 4.4)], 1.0, 0.95), True, thick=0.05, sign=1.0)
             .build(40, 3, "steel_light", "gorget"))
    p.append(head_ring(0.81, 4.4, "gold"))
    # angular pauldrons with swept-up fins
    for s in (1, -1):
        u = 0.25 if s > 0 else 0.75
        for k in range(3):
            p.append(patch(S, u - 0.12, u + 0.12, 0.74 + 0.05 * k, 0.9 + 0.035 * k, 0.05, "wr_sentinel" if k < 2 else "steel_light",
                           off=0.05 + 0.04 * (2 - k), nu=8, nv=3, lift=lambda a, b: 0.08 * (1 - abs(2 * a - 1))))
        fin = slab([(0, 0), (0.5, 0.15), (0.75, 0.55), (0.45, 0.32), (0.1, 0.2)], 0.05, color="wr_sentinel")
        if s < 0:
            mirror_x([fin])
        move(fin, rot=(90, 0, 0))
        move(fin, loc=(s * 0.95, 0.15, 4.15))
        p.append(fin)
        p.append(tube([(s * 0.95, 0.12, 4.15), (s * 1.45, 0.12, 4.3), (s * 1.7, 0.12, 4.7)], 0.02, color="gold", segs=5))
    q, n = S.at(0.0, 0.7, 0.25)
    p.append(setting(q, n, 0.11, 0.05, "gold"))
    p.append(gem(q + n * 0.05, n, 0.08, "sapphire"))
    export(p, safe_name("Sentinel Plate"), CAT, BODY_FRONT, NOTE,
           notes="Legendary, Skyfall Sentinel. White enamel and polished steel ridge plate, gold trim, high gorget, swept fins.")


def head_ring(r, z, color, sy=0.95, rr=0.025, n=40):
    pts = [(r * math.sin(TAU * i / n), -r * sy * math.cos(TAU * i / n), z) for i in range(n + 1)]
    return tube(pts, rr, color=color, segs=6)


def coat_of_the_long_night():
    p = []
    P = torso_P(z0=1.95, hw=1.1, hd=0.6, nexp=6, flare=0.16, flare_y=0.12, chest=0.04, neck=(0.7, 0.65), gap=lambda v: 0.004)
    fold = lambda u, v: 0.045 * (0.5 - 0.5 * math.cos(u * TAU * 8 + 0.8)) * (1 - sstep(0.0, 0.45, v)) + 0.01 * (0.5 + 0.5 * nz(u * 6, v * 4, 0, 9))
    S = Surf(P, False, fold=fold, thick=0.05)
    p.append(S.build(48, 20, "wr_night_wool", "coat"))
    C2 = Surf(torso_P(z0=3.3, hw=1.1, hd=0.6, nexp=6, flare=0.12, gap=lambda v: 0.02, neck=(0.72, 0.67), v_sh=0.6), False,
              thick=0.04, fold=lambda u, v: 0.02 * (0.5 - 0.5 * math.cos(u * TAU * 10)) * (1 - v))
    p.append(C2.build(48, 8, "wr_night_wool", "capelet", off=0.07))
    C = Surf(collar_P(gap=0.05, stand=0.3, fold_out=0.12, fold_down=0.05, tall=0.15, flare=0.12), False, thick=0.05)
    p.append(C.build(40, 7, "wr_night_wool", "collar"))
    for row in range(4):
        v = 0.3 + row * 0.12
        for u in (0.035, 0.94):
            q, n = S.at(u, v, 0.01)
            p.append(button(q, n, 0.05, 0.035, "silver"))
    # silver moth clasp at the throat, silver embroidery: moth on the back, scrolls on the hem
    q, n = S.at(0.0, 0.97, 0.06)
    for s in (-1, 1):
        w = slab([(0, 0), (0.14, 0.07), (0.17, 0.0), (0.12, -0.08), (0.03, -0.04)], 0.02, color="silver")
        if s < 0:
            mirror_x([w])
        p.append(place(w, q, n))
    p.append(place(cyl(0.025, 0.12, color="silver", segs=8), q + n * 0.02, n, (0, 0, 1)))
    def moth(cu, cv, sc):
        out = []
        for s in (-1, 1):
            for wing in ([(0, 0), (0.08, 0.1), (0.2, 0.12), (0.24, 0.0), (0.1, -0.03)],
                         [(0, -0.02), (0.08, -0.06), (0.16, -0.14), (0.06, -0.16), (0, -0.08)]):
                uv = [(cu + s * x * sc, cv + y * sc * 1.6) for x, y in wing] + [(cu, cv + wing[0][1] * sc * 1.6)]
                P_, N_ = uv_line(S, uv, 20, 0.0, smooth_path=False)
                out.append(tube([tuple(q) for q in P_], 0.009, color="silver", segs=4))
        return out
    p += moth(0.5, 0.5, 0.5)
    pp, nn = uv_line(S, [(0.02 + 0.96 * i / 40, 0.05 + 0.025 * math.sin(i * 1.3)) for i in range(41)], 80, 0.0, smooth_path=False)
    p.append(dashes(pp, nn, 0.03, 0.02, 0.012, 0.01, "silver"))
    export(p, safe_name("Coat of the Long Night"), CAT, BODY_FRONT, NOTE,
           notes="Legendary, Night Shift. Night-blue greatcoat with tall collar, capelet, silver buttons and moth clasp/embroidery.")


def myth_engine_frame():
    p = []
    P = torso_P(z0=2.25, hw=1.1, hd=0.6, nexp=6, flare=0.02)
    S = Surf(P, True, thick=0.035)
    p.append(S.build(48, 14, "leather_dark", "harness"))
    # spine column on the back
    for k in range(8):
        v = 0.06 + k * 0.11
        q, n = S.at(0.5, v, 0.05)
        p.append(place(box((0.26, 0.14, 0.12), color="wr_myth_steel", bevel=0.02), q, n, (0, 0, 1)))
    # rib bars wrapping from spine to the front frame
    for k, v in enumerate((0.22, 0.4, 0.58)):
        for s in (1, -1):
            pts = []
            for i in range(15):
                u = 0.5 - s * (0.5 - 0.1) * i / 14
                pts.append(tuple(S.at(u % 1.0, v, 0.07)[0]))
            p.append(tube(pts, 0.04, color="wr_myth_olive", segs=8))
    # chest frame with reactor core
    q, n = S.at(0.0, 0.55, 0.06)
    p.append(place(lathe([(0.0, 0.0), (0.34, 0.0), (0.36, 0.08), (0.3, 0.14), (0.22, 0.14), (0.22, 0.06), (0.0, 0.06)],
                         color="wr_myth_olive", segs=24), q, n))
    p.append(place(cyl(0.2, 0.12, color="glow_amber", segs=20), q + n * 0.08, n))
    for k in range(6):
        a = TAU * k / 6
        x, y, _ = frame(n)
        p.append(place(box((0.05, 0.22, 0.04), color="wr_myth_steel", bevel=0.01), q + n * 0.15 + (x * math.cos(a) + y * math.sin(a)) * 0.12, n,
                       (x * math.cos(a) + y * math.sin(a))))
        p.append(rivet(q + n * 0.12 + (x * math.cos(a) + y * math.sin(a)) * 0.31, n, 0.03, "steel_dark"))
    # shoulder pistons + hoses
    for s in (1, -1):
        u = 0.25 if s > 0 else 0.75
        q1, n1 = S.at(0.5 - s * 0.12, 0.8, 0.12)
        q2, n2 = S.at(u - s * 0.06, 0.97, 0.12)
        q3, n3 = S.at(0.0 + s * 0.12, 0.8, 0.12)
        p.append(tube([tuple(q1), tuple(q2 + V((0, 0, 0.12))), tuple(q3)], 0.06, color="wr_myth_olive", segs=8, smooth=3))
        mid = q2 + V((0, 0, 0.14))
        p.append(cyl(0.08, 0.36, loc=tuple(mid + V((0, 0.18, 0))), rot=(90, 0, 0), color="wr_myth_steel", segs=12))
        p.append(cyl(0.04, 0.4, loc=tuple(mid + V((0, -0.15, 0))), rot=(90, 0, 0), color="chrome", segs=10))
        p.append(tube([tuple(q + n * 0.05 + V((s * 0.3, 0, 0))), tuple(q + n * 0.12 + V((s * 0.55, 0.0, 0.3))), tuple(q2 + V((0, -0.1, 0.0)))],
                      0.03, color="rubber", segs=6, smooth=3))
    p += hem_belt(S, 0.04, 0.12, "cloth_black", buckle_u=0.0, buckle_col="steel_dark", thick=0.02)
    for u in (0.2, 0.8):
        p.append(patch(S, u - 0.04, u + 0.04, 0.6, 0.75, 0.012, "paint_yellow", off=0.0, nu=2, nv=3))
    export(p, safe_name("Myth Engine Frame"), CAT, BODY_FRONT, NOTE,
           notes="Mythic, Myth Pilot set. War-machine exo-frame: spine, rib bars, shoulder pistons, amber reactor core (_Glow).")


def mantle_of_ten_thousand_nights():
    p = []
    P = torso_P(z0=2.0, hw=1.1, hd=0.6, nexp=6, flare=0.12, neck=(0.7, 0.65))
    S = Surf(P, True, thick=0.04, fold=lambda u, v: 0.03 * (0.5 - 0.5 * math.cos(u * TAU * 10)) * (1 - sstep(0.0, 0.5, v)))
    p.append(S.build(56, 18, "wr_celest_navy", "robe"))
    # three layers of scalloped white-gold mantle plates
    for k in range(3):
        zb = 3.25 + 0.22 * k
        sc = 12 - 2 * k

        def MP(u, v, zb=zb, sc=sc, k=k):
            z0 = zb - 0.1 * abs(math.sin(u * math.pi * sc))
            base = torso_P(z0=z0, hw=1.1, hd=0.6, nexp=6, flare=0.12 - 0.03 * k, neck=(0.72, 0.67), v_sh=0.65)
            return base(u, v)
        M = Surf(MP, True, thick=0.045)
        p.append(M.build(sc * 6, 6, "wr_whitegold", "mantle", off=0.05 + 0.04 * (2 - k), bevel=True))
        for j in range(sc):
            u = (j + 0.5) / sc
            q, n = M.at(u, 0.02, 0.05 + 0.04 * (2 - k))
            p.append(star(q, n, 0.045, 0.015, "glow_star"))
    # constellation on the chest: stars joined by thin starlight lines
    pts = [(0.92, 0.6), (0.97, 0.48), (0.04, 0.42), (0.1, 0.5), (0.06, 0.3), (0.94, 0.25)]
    for i, (u, v) in enumerate(pts):
        q, n = S.at(u, v, 0.005)
        p.append(star(q, n, 0.06 if i % 2 else 0.08, 0.02, "glow_star"))
    for a, b in ((0, 1), (1, 2), (2, 3), (2, 4), (4, 5), (5, 1)):
        P_, N_ = uv_line(S, [pts[a], pts[b]], 8, 0.003, smooth_path=False)
        p.append(tube([tuple(q) for q in P_], 0.008, color="glow_whitegold", segs=4))
    # crescent clasp at the collar and white-gold trim at the hem
    q, n = S.at(0.0, 0.96, 0.2)
    cres = slab([(math.cos(a) * 0.16, math.sin(a) * 0.16) for a in [math.radians(x) for x in range(40, 330, 20)]] +
                [(math.cos(a) * 0.11 + 0.05, math.sin(a) * 0.11) for a in [math.radians(x) for x in range(320, 30, -20)]],
                0.04, color="wr_whitegold")
    p.append(place(cres, q, n))
    p.append(star(q + n * 0.03 + V((0.05, 0, 0)), n, 0.05, 0.02, "glow_star"))
    p.append(edge_ring(S, 0.0, "wr_whitegold"))
    export(p, safe_name("Mantle of Ten Thousand Nights"), CAT, BODY_FRONT, NOTE,
           notes="Celestial. Three scalloped white-gold mantle layers over night-blue silk, starlight studs and a chest constellation.")


def edge_ring(S, v, color, r=0.025, n=56):
    return tube([tuple(S.at(i / n, v, -0.01)[0]) for i in range(n + 1)], r, color=color, segs=6)


BUILDERS = [
    ("Hi_Vis_Vest", hi_vis_vest),
    ("Leather_Jacket", leather_jacket),
    ("Scrap_Plate", scrap_plate),
    ("Lamplighters_Coat", lamplighters_coat),
    ("Barkhide_Vest", barkhide_vest),
    ("Ash_Shell_Cuirass", ash_shell_cuirass),
    ("Wetsuit", wetsuit),
    ("Mirage_Silk_Robe", mirage_silk_robe),
    ("Frozen_Legion_Mail", frozen_legion_mail),
    ("Queens_Carapace_Plate", queens_carapace_plate),
    ("Sentinel_Plate", sentinel_plate),
    ("Coat_of_the_Long_Night", coat_of_the_long_night),
    ("Myth_Engine_Frame", myth_engine_frame),
    ("Mantle_of_Ten_Thousand_Nights", mantle_of_ten_thousand_nights),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
