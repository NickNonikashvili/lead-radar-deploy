"""AFTERSKY wearables: Head slot (hats, helmets, hoods, masks, crowns) -> Wearables/Head.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/wearables_head.py
Hats/helmets/hoods/crowns: pivot = HatAttachment (0, 0, 5.2). Masks: pivot = FaceFrontAttachment (0, -0.6, 4.6).
The R15 head is a rounded cylinder r=0.6 from z=4.0 to 5.2; everything sits just outside it.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wearables_common import *

CAT = CAT_HEAD
HAT_NOTE = "Accessory, HatAttachment. Pivot = top of the R15 head (0, 0, 5.2)."
FACE_NOTE = "Accessory, FaceFrontAttachment. Pivot = front of the R15 head (0, -0.6, 4.6)."


def rot_about(objs, pivot, rot):
    for o in flat(objs):
        move(o, loc=(-pivot[0], -pivot[1], -pivot[2]))
        move(o, rot=rot)
        move(o, loc=pivot)
    return objs


def row_tube(S, v, r, color, n=48, off=0.0, u0=0.0, u1=1.0, closed=True, segs=6):
    """Tube following a constant-v row of a surface (rolled rims, piping)."""
    m = n if closed else n + 1
    pts = [tuple(S.at(lerp(u0, u1, i / n), v, off)[0]) for i in range(m)]
    if closed:
        pts.append(pts[0])
    return tube(pts, r, color=color, segs=segs)


def head_band(r, z0, z1, thick, color, sy=1.0, segs=48, name="band", flare=0.0, cy=0.0):
    P = revolve_P([(r, z0), (r + flare * 0.5, (z0 + z1) / 2), (r + flare, z1)], 1.0, sy, 0.0, cy)
    return Surf(P, True, thick=thick, sign=1.0).build(segs, 2, color, name)


def lens(pos, n, r, color="glass", rim="brass", rim_r=0.03, depth=0.04, segs=20, hint=(0, 0, 1)):
    out = [place(cyl(r, depth, color=color, segs=segs), pos, n, hint),
           place(torus(r, rim_r, color=rim, seg=segs, seg2=6), V(pos) + V(n) * depth * 0.4, n, hint)]
    return out


def wing_nut(pos, n, s=0.06, color="bronze"):
    out = [place(cyl(s * 0.6, s * 0.9, color=color, segs=8), V(pos) + V(n) * s * 0.4, n)]
    for k in (-1, 1):
        w = box((s * 1.3, s * 0.25, s * 0.8), loc=(k * s * 0.8, 0, s * 0.9), color=color, bevel=0.008)
        out.append(place(w, pos, n))
    return out


# ------------------------------------------------------------------------------------------------
def hard_hat():
    p = []
    col = "wr_hardhat"
    prof = [(0.98, 4.96), (0.9, 4.99), (0.75, 5.01), (0.71, 5.1), (0.7, 5.36), (0.6, 5.6), (0.34, 5.76), (0.0, 5.8)]

    def wf(u, v, x, y, z):
        c = math.cos(u * TAU)
        k = 1 - sstep(0.0, 0.3, v)
        if c > 0:
            y -= 0.3 * c ** 3 * k
            z -= 0.05 * c ** 3 * k
        else:
            y -= 0.08 * c * k
        # a couple of dents
        d = math.exp(-((u - 0.68) / 0.05) ** 2 - ((v - 0.62) / 0.08) ** 2) * 0.035
        return (x * (1 - d), y * (1 - d), z)
    S = Surf(revolve_P(prof, 1.0, 1.1, warp_fn=wf), True, thick=0.05, sign=1.0)
    p.append(S.build(48, 16, col, "shell"))
    p.append(row_tube(S, 0.0, 0.035, col, 56))                                      # rolled rain lip
    # centre ridge, front to back over the crown
    pts, nr = [], []
    for i in range(14):
        q, n = S.at(0.0, lerp(0.3, 0.985, i / 13), -0.01)
        pts.append(q); nr.append(n)
    for i in range(14):
        q, n = S.at(0.5, lerp(0.985, 0.3, i / 13), -0.01)
        pts.append(q); nr.append(n)
    p.append(ribbon(pts, nr, 0.13, 0.05, col, "ridge"))
    for u in (0.07, 0.93, 0.43, 0.57):
        p.append(strap_on(S, [(u, 0.32), (u, 0.55), (lerp(u, 0.25 if u < 0.5 else 0.75, 0.25), 0.8)], 0.07, 0.035, col,
                          samples=14, off=-0.01))
    # accessory slots, lamp bracket, suspension headband with ratchet knob
    for u in (0.25, 0.75):
        q, n = S.at(u, 0.36, -0.01)
        p.append(place(box((0.24, 0.12, 0.05), color="plastic_black", bevel=0.01), q, n, (0, 0, 1)))
    q, n = S.at(0.0, 0.4, 0.0)
    p.append(place(box((0.2, 0.14, 0.05), color="plastic_black", bevel=0.01), q, n, (1, 0, 0)))
    p.append(head_band(0.63, 4.98, 5.1, 0.03, "plastic_black", sy=1.05))
    for u in (0.12, 0.38, 0.62, 0.88):
        a = u * TAU
        p.append(box((0.05, 0.05, 0.12), loc=(0.69 * math.sin(a), -0.72 * math.cos(a), 5.12), rot=(0, 0, -u * 360),
                     color="plastic_black", bevel=0.01))
    p.append(cyl(0.11, 0.08, loc=(0, 0.72, 5.0), rot=(90, 0, 0), color="plastic_black", segs=14))
    p.append(cyl(0.12, 0.03, loc=(0, 0.77, 5.0), rot=(90, 0, 0), color="plastic_grey", segs=14))
    # scuff/scratch line and an old strip of reflective tape on the back
    q, n = S.at(0.5, 0.45, -0.004)
    p.append(patch(S, 0.44, 0.56, 0.42, 0.5, 0.012, "wr_reflective", off=-0.004, nu=6, nv=2))
    export(p, safe_name("Hard Hat"), CAT, HAT, HAT_NOTE,
           notes="Common. Faded yellow safety helmet: peak, ridges, accessory slots, suspension headband.")


# ------------------------------------------------------------------------------------------------
def traffic_cone():
    p = []
    zb = 4.86
    prof = [(0.84, zb + 0.0), (0.8, zb + 0.1), (0.5, zb + 1.15), (0.17, zb + 2.22), (0.13, zb + 2.29), (0.075, zb + 2.3)]

    def wob(u, v, x, y, z):
        h = max(0.0, z - (zb + 1.3)) / 1.0
        x += 0.13 * h * h                      # tip bent over from being stacked and dropped
        k = 1.0 + 0.02 * nz(x * 3, y * 3, z * 2, 5) - 0.05 * math.exp(-((u - 0.62) / 0.05) ** 2) * math.exp(-((v - 0.45) / 0.15) ** 2)
        return (x * k, y * k, z)
    P = revolve_P(prof, warp_fn=wob)
    S = Surf(P, True, thick=0.05, sign=1.0)
    p.append(S.build(40, 10, "traffic_cone", "cone"))
    for v0, v1 in ((0.42, 0.58), (0.66, 0.74)):
        p.append(S.build(40, 1, "wr_cone_band", "band", v0=v0, v1=v1, off=S.thick - 0.006, thick=0.016))
    rings = []
    T = [i / 40 for i in range(40)]
    rings.append([(sel(t, 0.83, 0.83, 0.83, 2)[0], sel(t, 0.83, 0.83, 0.83, 2)[1], zb - 0.04) for t in T])
    for (h, z) in ((1.0, zb - 0.04), (1.02, zb + 0.02), (0.99, zb + 0.09)):
        rings.append([(sel(t, h, h, h, 7)[0], sel(t, h, h, h, 7)[1], z) for t in T])
    rings.append([(sel(t, 0.87, 0.87, 0.87, 2)[0], sel(t, 0.87, 0.87, 0.87, 2)[1], zb + 0.13) for t in T])
    p.append(loop_loft(rings, "traffic_cone", "base"))
    for a in (45, 135, 225, 315):
        x, y = 0.84 * math.cos(math.radians(a)), 0.84 * math.sin(math.radians(a))
        p.append(box((0.16, 0.16, 0.05), loc=(x, y, zb + 0.1), rot=(0, 0, a), color="traffic_cone", bevel=0.02))
    p.append(torus(0.86, 0.03, loc=(0, 0, zb + 0.13), color="traffic_cone", seg=40, seg2=6))
    rot_about(p, HAT, (-4, 5, 0))
    export(p, safe_name("Traffic Cone"), CAT, HAT, HAT_NOTE,
           notes="Common. Orange traffic cone worn as a hat, bent tip, scuffed reflective sleeves.")


# ------------------------------------------------------------------------------------------------
def bucket_helm():
    p = []
    col = "wr_galv"
    prof = [(0.8, 4.05), (0.79, 4.3), (0.75, 4.9), (0.71, 5.4), (0.69, 5.44), (0.0, 5.46)]
    dents = [(0.15, 0.35, 0.05), (0.62, 0.6, 0.04), (0.88, 0.25, 0.035)]

    def wf(u, v, x, y, z):
        k = 1.0
        for zr in (4.5, 5.05):                                       # rolled stiffening ribs
            k += 0.03 * math.exp(-((z - zr) / 0.03) ** 2)
        for du, dv, a in dents:
            k -= a * math.exp(-((u - du) / 0.05) ** 2 - ((v - dv) / 0.1) ** 2)
        return (x * k, y * k, z)
    S = Surf(revolve_P(prof, 1.0, 1.04, warp_fn=wf), True, thick=0.04, sign=1.0)
    shell = S.build(48, 16, col, "bucket", bevel=False)
    # eye slit + breathing holes punched through
    cutters = [box((0.86, 0.7, 0.085), loc=(0, -0.75, 4.73))]
    for i in range(3):
        for j in range(2):
            cutters.append(cyl(0.032, 0.6, loc=(0.32 + i * 0.1, -0.7, 4.38 - j * 0.1), rot=(90, 0, 0), segs=8))
            cutters.append(cyl(0.032, 0.6, loc=(-0.32 - i * 0.1, -0.7, 4.38 - j * 0.1), rot=(90, 0, 0), segs=8))
    p.append(cut(shell, cutters))
    p.append(row_tube(S, 0.0, 0.035, col, 48, off=-0.01))
    p.append(torus(0.7, 0.03, loc=(0, 0, 5.43), scale=(1, 1.04, 1), color=col, seg=40, seg2=6))
    # forge work: riveted iron nasal + crossed top straps, welded slit lips
    straps = [[(0.0, 0.62), (0.0, 0.85), (0.0, 0.98)], [(0.5, 0.2), (0.5, 0.6), (0.5, 0.98)],
              [(0.25, 0.25), (0.25, 0.6), (0.25, 0.98)], [(0.75, 0.25), (0.75, 0.6), (0.75, 0.98)]]
    for path in straps:
        p.append(strap_on(S, path, 0.14, 0.03, "iron", samples=12, off=0.0))
        for (u, v) in path[:2]:
            q, n = S.at(u, v, 0.03)
            p.append(rivet(q, n, 0.032, "iron"))
    p.append(strap_on(S, [(0.0, 0.12), (0.0, 0.48)], 0.12, 0.035, "iron", samples=8, off=0.0))      # nasal below slit
    p.append(cyl(0.1, 0.06, loc=(0, 0, 5.47), color="iron", segs=12))
    for zz in (4.67, 4.79):
        pts = [tuple(S.at(u, interp([0, 1], [0.0, 0.0], 0) + 0.0, 0.0)[0]) for u in ()]
    for zz in (4.675, 4.785):
        pts = []
        for i in range(11):
            a = math.radians(lerp(-38, 38, i / 10))
            r = 0.78
            pts.append((r * math.sin(a), -r * math.cos(a) * 1.04 - 0.01, zz))
        p.append(tube(pts, 0.018, color="steel_dark", segs=6))
    # bail handle flopped back over the helm, on riveted ear lugs
    for s in (-1, 1):
        q, n = S.at(0.25 if s > 0 else 0.75, 0.18, 0.0)
        p.append(place(slab([(-0.08, -0.1), (0.08, -0.1), (0.06, 0.08), (0, 0.12), (-0.06, 0.08)], 0.03, color=col), q, n, (0, 0, 1)))
        p.append(rivet(q + n * 0.02 + V((0, 0, 0.04)), n, 0.025, "iron"))
    hp = []
    for i in range(17):
        a = math.pi * i / 16
        hp.append((0.86 * math.cos(a), 0.2 + 0.68 * math.sin(a), 4.32 + 0.22 * math.sin(a)))
    p.append(tube(hp, 0.022, color="steel_dark", segs=6, smooth=2))
    p.append(tube([(-0.16, 0.86, 4.52), (0.16, 0.86, 4.52)], 0.05, color="wood_dark", segs=10))
    # leather padding peeking at the rim
    p.append(head_band(0.74, 4.05, 4.16, 0.03, "leather_dark", sy=1.04))
    export(p, safe_name("Bucket Helm"), CAT, HAT, HAT_NOTE,
           notes="Common, Forge. Galvanised bucket with punched eye slit and breath holes, riveted iron straps.")


# ------------------------------------------------------------------------------------------------
def lantern_badge(pos, n, s=1.0, metal="brass", glass="glass_amber", glow=None):
    """The Lamplighters' emblem: a small lantern (shared by the Lamplighter set)."""
    out = []
    body = slab([(-0.07 * s, -0.09 * s), (0.07 * s, -0.09 * s), (0.08 * s, 0.05 * s), (0.0, 0.12 * s), (-0.08 * s, 0.05 * s)],
                0.025 * s, color=metal)
    out.append(place(body, pos, n))
    out.append(place(slab([(-0.045 * s, -0.06 * s), (0.045 * s, -0.06 * s), (0.05 * s, 0.03 * s), (-0.05 * s, 0.03 * s)],
                          0.02 * s, color=glow or glass), V(pos) + V(n) * 0.014 * s, n))
    out.append(place(torus(0.03 * s, 0.008 * s, color=metal, seg=10, seg2=4), V(pos) + V(n) * 0.01 + V((0, 0, 0.15 * s)), (0, 1, 0)))
    return out


def lamplighters_cap():
    p = []
    prof = [(0.66, 4.98), (0.67, 5.12), (0.72, 5.3), (0.77, 5.43), (0.73, 5.52), (0.45, 5.56), (0.0, 5.57)]

    def wf(u, v, x, y, z):
        k = sstep(0.35, 1.0, v)
        return (x, y - 0.07 * k, z + 0.07 * k * max(0.0, -y) / 0.8)
    fold = lambda u, v: 0.015 * (0.5 + 0.5 * math.sin(u * TAU * 8)) * sstep(0.3, 0.7, v) * (1 - sstep(0.85, 1.0, v))
    S = Surf(revolve_P(prof, 1.0, 1.08, warp_fn=wf), True, fold=fold, thick=0.045, sign=1.0)
    p.append(S.build(48, 14, "wr_lamp_wool", "crown"))
    for k in range(8):
        p.append(welt_on(S, [(k / 8, 0.42), (k / 8, 0.7), (k / 8, 0.95)], 0.012, "wr_lamp_wool_dark", samples=10))
    p.append(button(S.at(0.0, 1.0, 0.0)[0], (0, 0, 1), 0.05, 0.03, "wr_lamp_wool_dark"))
    p.append(head_band(0.68, 4.97, 5.13, 0.035, "leather_dark", sy=1.08))
    p.append(row_tube(S, 0.6, 0.02, "wr_lamp_wool_dark", 48))
    V_ = Surf(visor_P(0.68, 1.1, -0.17, 0.17, 5.0, 0.13, 1.08, round_=0.16), False, thick=0.035, sign=1.0)
    p.append(V_.build(18, 6, "leather_dark", "visor"))
    p.append(tube([tuple(V_.at(i / 20, 1.0, -0.017)[0]) for i in range(21)], 0.022, color="leather_dark", segs=6))
    # chin strap with brass side buttons
    pts = []
    for i in range(13):
        a = lerp(-0.2, 0.2, i / 12) * TAU
        pts.append((0.72 * math.sin(a), -0.72 * 1.08 * math.cos(a), 5.06))
    p.append(tube(pts, 0.022, color="leather", segs=6, flat=0.5))
    for s in (-1, 1):
        a = s * 0.2 * TAU
        q = V((0.73 * math.sin(a), -0.73 * 1.08 * math.cos(a), 5.06))
        p.append(button(q, V((math.sin(a), -math.cos(a), 0)), 0.04, 0.03, "brass"))
    q, n = S.at(0.0, 0.3, 0.0)
    p += lantern_badge(q, n, 1.2)
    export(p, safe_name("Lamplighter's Cap"), CAT, HAT, HAT_NOTE,
           notes="Uncommon. Lamplighters' wool peaked cap, leather peak and strap, brass lantern badge (set motif).")


# ------------------------------------------------------------------------------------------------
def clerks_visor():
    p = []
    p.append(head_band(0.63, 4.93, 5.04, 0.03, "wr_leather_black", sy=1.03))
    VS = Surf(visor_P(0.62, 1.2, -0.2, 0.2, 5.0, 0.36, 1.05, round_=0.2, up=0.06), False, thick=0.022, sign=1.0)
    p.append(VS.build(22, 6, "glass_green", "visor"))
    p.append(tube([tuple(VS.at(i / 30, 1.0, -0.011)[0]) for i in range(31)], 0.018, color="cloth_green", segs=6))
    p.append(tube([tuple(VS.at(i / 30, 0.0, -0.011)[0]) for i in range(31)], 0.02, color="cloth_green", segs=6))
    for s in (-1, 1):
        a = s * 0.2 * TAU
        q = V((0.66 * math.sin(a), -0.66 * 1.03 * math.cos(a), 4.985))
        p.append(rivet(q, V((math.sin(a), -math.cos(a), 0)), 0.03, "brass"))
    # pencil tucked behind the band (right side) and a folded note (left side)
    a = math.radians(-100)
    base = V((0.66 * math.sin(a), -0.66 * math.cos(a), 4.98))
    d = V((0.15, 1.0, 0.2)).normalized()
    p.append(cyl(0.035, 0.7, loc=tuple(base), rot=(-79, 0, 8), color="paint_yellow", segs=6))
    tip = base - d * 0.35
    p.append(cone(0.035, 0.1, loc=tuple(base + d * 0.4), rot=(-79 + 180, 0, 8), color="wood_light", segs=6))
    p.append(cyl(0.037, 0.06, loc=tuple(base - d * 0.35), rot=(-79, 0, 8), color="brass", segs=8))
    p.append(cyl(0.034, 0.06, loc=tuple(base - d * 0.41), rot=(-79, 0, 8), color="wr_leather_red", segs=8))
    q = V((0.64, 0.12, 4.93))
    p.append(slab([(0, 0), (0.22, 0), (0.22, 0.3), (0, 0.3)], 0.01, loc=tuple(q), rot=(90, -8, 92), color="paper"))
    export(p, safe_name("Clerk's Visor"), CAT, HAT, HAT_NOTE,
           notes="Uncommon. Green celluloid accountant's eyeshade on an elastic band, pencil and note tucked in.")


# ------------------------------------------------------------------------------------------------
def paper_crown():
    p = []

    def crown_P(r=0.66, z0=5.0, h=0.22, pts_h=0.34, n=7, off=0.0):
        def P(u, v):
            f = (u * n + off) % 1.0
            tri = 1 - abs(2 * f - 1)
            ztop = z0 + h + pts_h * tri ** 1.2
            z = lerp(z0, ztop, v)
            rr = r + 0.03 * tri * v + 0.01 * nz(u * 9, v * 3, 0, 1)
            a = u * TAU
            return (rr * math.sin(a), -rr * math.cos(a) * 1.05, z)
        return P
    S = Surf(crown_P(), True, thick=0.016, sign=1.0)
    p.append(S.build(70, 6, "wr_paper_crown", "crown"))
    S2 = Surf(crown_P(0.645, 4.99, 0.16, 0.28, 7, 0.5), True, thick=0.012, sign=1.0)
    p.append(S2.build(70, 5, "paper", "inner"))
    p.append(S.build(70, 1, "paper", "fold", v0=0.0, v1=0.18, off=0.016, thick=0.012))
    for k in range(7):                                 # crease down the middle of each point
        u = (k + 0.5) / 7
        p.append(welt_on(S, [(u, 0.25), (u, 0.95)], 0.008, "wr_paper_crown", samples=8))
    q, n = S.at(0.0, 0.3, 0.012)
    p.append(place(cyl(0.085, 0.03, color="wr_sealwax", segs=14), q, n))
    p.append(place(star(V((0, 0, 0)), (0, 0, 1), 0.06, 0.012, "wr_sealwax"), q + n * 0.02, n))
    q, n = S.at(0.5 / 7, 0.85, 0.01)
    p.append(star(q, n, 0.09, 0.025, "paper"))
    export(p, safe_name("Paper Crown"), CAT, HAT, HAT_NOTE,
           notes="Uncommon. Crown folded from inked pages (two layers), creased points, wax seal, folded paper star.")


# ------------------------------------------------------------------------------------------------
def diving_helmet():
    p = []
    prof = [(0.84, 4.18), (0.95, 4.45), (0.98, 4.7), (0.93, 5.02), (0.76, 5.34), (0.44, 5.55), (0.0, 5.6)]
    S = Surf(revolve_P(prof, 1.0, 1.0), True, thick=0.045, sign=1.0)
    bonnet = S.build(48, 16, "brass", "bonnet")
    ports = [(0.0, 0.42, 0.3), (0.25, 0.42, 0.21), (0.75, 0.42, 0.21), (0.0, 0.78, 0.13)]
    cutters = []
    for (u, v, r) in ports:
        q, n = S.at(u, v, 0.0)
        cutters.append(place(cyl(r, 0.6, segs=24), q, n))
    p.append(cut(bonnet, cutters))
    for i, (u, v, r) in enumerate(ports):
        q, n = S.at(u, v, -0.06)
        p.append(place(cyl(r + 0.02, 0.03, color="glass", segs=24), q, n))
        q2, _ = S.at(u, v, -0.01)
        p.append(place(torus(r + 0.03, 0.045, color="bronze", seg=24, seg2=8), q2, n))
        p.append(place(torus(r + 0.03, 0.03, color="brass", seg=24, seg2=6), q2 + n * 0.04, n))
        for k in range(6):
            a = TAU * k / 6
            x, y, z = frame(n)
            p.append(rivet(q2 + (x * math.cos(a) + y * math.sin(a)) * (r + 0.1) + n * 0.03, n, 0.025, "bronze"))
        if i in (1, 2):                                               # side port grilles
            x, y, z = frame(n)
            for k in (-1, 0, 1):
                a0 = q2 + n * 0.05 + x * k * r * 0.45
                p.append(tube([tuple(a0 - y * r * 0.95), tuple(a0 + y * r * 0.95)], 0.018, color="bronze", segs=6))
    # neck ring flange with bolts, corselet (breastplate) on the shoulders
    p.append(head_band(0.86, 4.1, 4.24, 0.07, "bronze"))
    for k in range(10):
        a = TAU * k / 10
        p.append(cyl(0.04, 0.1, loc=(0.94 * math.sin(a), -0.94 * math.cos(a), 4.2), color="brass", segs=6))

    def cors(u, v):
        a = u * TAU
        bx, by = sel(u, 1.16, 0.74, 0.74, 5)
        zb = 3.74 + 0.28 * abs(math.sin(a)) ** 2
        nx, ny = 0.86 * math.sin(a), -0.86 * math.cos(a)
        w = v ** 0.85
        return (lerp(bx, nx, w), lerp(by, ny, w), zb + (4.16 - zb) * (1 - (1 - v) ** 3.2))
    C = Surf(cors, True, thick=0.045, sign=1.0)
    p.append(C.build(48, 8, "brass", "corselet"))
    p.append(row_tube(C, 0.0, 0.035, "bronze", 48))
    for u in (0.04, 0.96, 0.46, 0.54, 0.16, 0.84):
        q, n = C.at(u, 0.16, 0.0)
        p += wing_nut(q, n, 0.06, "bronze")
    # air intake gooseneck + valve at the back, exhaust spitcock at the front right
    q, n = S.at(0.5, 0.36, 0.0)
    p.append(tube([tuple(q - n * 0.05), tuple(q + n * 0.12), tuple(q + n * 0.22 + V((0, 0, -0.1))),
                   tuple(q + n * 0.24 + V((0, 0, -0.3)))], 0.06, color="bronze", segs=10, smooth=3))
    p.append(cyl(0.085, 0.1, loc=tuple(q + n * 0.24 + V((0, 0, -0.32))), color="brass", segs=12))
    q, n = S.at(0.88, 0.3, 0.0)
    p.append(place(cyl(0.05, 0.16, color="bronze", segs=10), q + n * 0.06, n))
    p.append(place(box((0.16, 0.03, 0.04), color="brass", bevel=0.01), q + n * 0.15, n))
    for (u, v) in ((0.1, 0.62), (0.58, 0.25)):
        p.append(patch(S, u, u + 0.07, v, v + 0.12, 0.01, "verdigris", off=-0.004, nu=4, nv=3))
    export(p, safe_name("Diving Helmet"), CAT, HAT, HAT_NOTE,
           notes="Rare, Deep Sea set. Brass hard-hat diving helmet: glass ports with guards, corselet with wing nuts.")


# ------------------------------------------------------------------------------------------------
def gargoyle_hood():
    p = []
    H = Surf(hood_P(peak=0.22, seed=8, ry_bot=(0.62, 0.62)), closed_u=False, thick=0.05,
             fold=lambda u, v: 0.022 * (0.5 + 0.5 * math.sin(u * TAU * 6 + 0.5)) * (1 - v) ** 1.4)
    p.append(H.build(36, 16, "wr_ash_cloth", "hood"))
    rim = [H.at(0.0, 0.8 * (1 - i / 20), 0.0)[0] for i in range(21)] + [H.at(1.0, 0.8 * i / 20, 0.0)[0] for i in range(1, 21)]
    p.append(tube([tuple(q) for q in rim], 0.035, color="leather_dark", segs=6))
    # stone skull-cap with brow ridge
    prof = [(0.86, 5.08), (0.84, 5.28), (0.66, 5.54), (0.34, 5.7), (0.0, 5.74)]

    def wf(u, v, x, y, z):
        c = math.cos(u * TAU)
        if c > 0:
            y -= 0.1 * c ** 4 * (1 - sstep(0.0, 0.4, v))
            z -= 0.06 * c ** 4 * (1 - sstep(0.0, 0.4, v))
        return (x * 1.0, y + 0.05, z)
    G = Surf(revolve_P(prof, 1.0, 1.12, warp_fn=wf), True, thick=0.07, sign=1.0,
             fold=lambda u, v: 0.03 * (0.5 + 0.5 * nz(u * 7, v * 4, 0, 3)))
    p.append(G.build(36, 8, "wr_gargoyle", "cap"))
    q, n = G.at(0.0, 0.05, 0.0)
    p.append(row_tube(G, 0.02, 0.05, "wr_gargoyle_dark", 30, u0=-0.14, u1=0.14, closed=False, segs=8))
    # curled horns sweeping back, pointed ears, spine spikes
    for s in (-1, 1):
        base = V((s * 0.55, 0.05, 5.45))
        pts = [base, base + V((s * 0.18, 0.12, 0.2)), base + V((s * 0.3, 0.42, 0.28)), base + V((s * 0.26, 0.68, 0.16)),
               base + V((s * 0.18, 0.78, -0.02))]
        p.append(tube([tuple(x) for x in pts], [0.1, 0.085, 0.065, 0.04, 0.0], color="wr_gargoyle_dark", segs=10, smooth=3))
        for i in range(3):
            pa = V(pts[1]).lerp(V(pts[2]), i / 3.0)
            p.append(torus(0.075 - i * 0.008, 0.012, loc=tuple(pa), rot=(0, 90 if s > 0 else -90, 0), color="wr_gargoyle", seg=12, seg2=4))
        ear = blade([(0, -0.1), (0.42, -0.02), (0.5, 0.04), (0.15, 0.12), (0, 0.1)], 0.05, spine=0.02, flat=0.5, color="wr_gargoyle")
        move(ear, rot=(0, 0, 0))
        move(ear, rot=(90, 0, 160 if s > 0 else 20))
        move(ear, loc=(s * 0.82, 0.2, 5.05))
        p.append(ear)
    for i in range(5):
        q, n = H.at(0.5, 0.25 + i * 0.15, 0.0)
        p.append(place(cone(0.07 - i * 0.008, 0.18 - i * 0.015, color="wr_gargoyle_dark", segs=6), q - n * 0.02, n))
    # sky-diver goggles pushed up on the brow
    gs = []
    for i in range(41):
        a = TAU * i / 40
        gs.append((0.9 * math.sin(a), -0.9 * 1.12 * math.cos(a) + 0.05, 5.2 + 0.03 * math.cos(a)))
    p.append(tube(gs, 0.03, color="wr_leather_brown", segs=6, flat=2.0))
    for s in (-1, 1):
        a = s * 0.07 * TAU
        q = V((0.97 * math.sin(a), -0.97 * 1.12 * math.cos(a) + 0.05, 5.24))
        n = V((math.sin(a), -math.cos(a), 0.25)).normalized()
        p.append(place(lathe([(0.15, 0), (0.16, 0.03), (0.14, 0.1), (0.13, 0.12)], color="brass", segs=18), q, n))
        p.append(place(cyl(0.12, 0.04, color="glass_amber", segs=18), q + n * 0.1, n))
    p.append(tube([(-0.08, -1.1, 5.25), (0, -1.12, 5.27), (0.08, -1.1, 5.25)], 0.02, color="brass", segs=6))
    export(p, safe_name("Gargoyle Hood"), CAT, HAT, HAT_NOTE,
           notes="Rare, Sky-Diver set. Ash-grey hood under a carved gargoyle skull-cap: horns, ears, spine, flight goggles.")


# ------------------------------------------------------------------------------------------------
def face_mask_P(r=0.68, z0=4.08, z1=5.14, wmax=1.02, nose=0.08, brow=0.03, cheek=0.0):
    """Mask over the front of the R15 head: u across, v chin -> forehead."""
    def P(u, v):
        ov = math.sqrt(max(0.0, 1 - ((v - 0.5) / 0.53) ** 2))
        phi = (2 * u - 1) * wmax * max(ov, 0.28)
        rr = r + nose * math.exp(-(phi / 0.13) ** 2) * sstep(0.32, 0.45, v) * (1 - sstep(0.52, 0.62, v))
        rr += brow * math.exp(-((v - 0.66) / 0.06) ** 2) * (1 - (phi / 1.1) ** 2)
        rr += cheek * math.exp(-((v - 0.4) / 0.12) ** 2) * math.exp(-((abs(phi) - 0.55) / 0.2) ** 2)
        return (rr * math.sin(phi), -rr * math.cos(phi), lerp(z0, z1, v))
    return P


def faceless_mask():
    p = []
    M = Surf(face_mask_P(), False, thick=0.05, sign=1.0)
    p.append(M.build(28, 22, "wr_porcelain", "mask"))
    p.append(tube([tuple(M.at(0.0 if i < 21 else 1.0, i / 20 if i < 21 else (41 - i) / 20, -0.025)[0]) for i in range(42)]
                  , 0.02, color="wr_porcelain", segs=6))
    # kintsugi: gold-mended hairline cracks
    rnd = random.Random(11)
    for start in ((0.32, 0.92), (0.7, 0.18), (0.82, 0.7)):
        uv = [start]
        u, v = start
        for _ in range(5):
            u += rnd.uniform(-0.08, 0.08)
            v += rnd.uniform(-0.12, 0.12) * (1 if start[1] < 0.5 else -1) * -1
            uv.append((clamp(u, 0.05, 0.95), clamp(v, 0.05, 0.95)))
        P_, N_ = uv_line(M, uv, 16, -0.004, smooth_path=False)
        p.append(tube([tuple(q) for q in P_], 0.011, color="gold", segs=5))
    # black silk ribbon around the head, bow at the back
    rib = []
    for i in range(33):
        a = lerp(0.17, 0.83, i / 32) * TAU
        rib.append((0.63 * math.sin(a), -0.63 * math.cos(a), 4.75))
    p.append(tube(rib, 0.03, color="cloth_black", segs=6, flat=2.2))
    for s in (-1, 1):
        p.append(torus(0.1, 0.022, loc=(s * 0.11, 0.66, 4.77), rot=(90, 0, s * 20), scale=(1, 0.55, 1), color="cloth_black", seg=14, seg2=5))
        p.append(tube([(0, 0.66, 4.75), (s * 0.06, 0.7, 4.55), (s * 0.1, 0.7, 4.35)], 0.025, color="cloth_black", segs=6, flat=0.3))
    p.append(sphere(0.045, loc=(0, 0.66, 4.75), color="cloth_black", segs=8, rings=6))
    # brass paperclip holding a blank paper tag on the ribbon (left side)
    a = math.radians(70)
    q = V((0.66 * math.sin(a), -0.66 * math.cos(a), 4.75))
    clip = [(0, 0, -0.08), (0, 0, 0.08), (0, 0.04, 0.09), (0, 0.06, 0.07), (0, 0.06, -0.05), (0, 0.025, -0.06), (0, 0.025, 0.05)]
    p.append(tube([tuple(q + V((0.02, 0, 0)) + V(c)) for c in clip], 0.008, color="brass", segs=5))
    p.append(slab([(0, 0), (0.14, 0), (0.14, 0.2), (0, 0.2)], 0.006, loc=tuple(q + V((0.03, -0.05, -0.3))), rot=(90, 0, 70), color="paper"))
    export(p, safe_name("Faceless Mask"), CAT, FACE, FACE_NOTE,
           notes="Epic. A blank, featureless porcelain mask (no eyes, no mouth) mended with gold, black silk ties, clerk's tag.")


# ------------------------------------------------------------------------------------------------
def antler_crown():
    p = []
    ring = []
    for strand in range(3):
        pts = []
        for i in range(61):
            a = TAU * i / 60
            ph = a * 6 + strand * TAU / 3
            r = 0.68 + 0.035 * math.cos(ph)
            pts.append((r * math.sin(a), -r * math.cos(a) * 1.05, 5.08 + 0.035 * math.sin(ph)))
        p.append(tube(pts, 0.035, color="wr_bark_twig", segs=7))
    # antler-branches
    for s in (-1, 1):
        def T(x, y, z):
            return (s * x, y, z)
        main = [T(0.52, 0.0, 5.08), T(0.68, 0.08, 5.45), T(0.86, 0.22, 5.9), T(0.98, 0.38, 6.32), T(0.96, 0.56, 6.68), T(0.86, 0.7, 6.9)]
        p.append(tube(main, [0.085, 0.075, 0.062, 0.05, 0.035, 0.012], color="wr_bark_twig", segs=10, smooth=3))
        tines = [[T(0.62, 0.05, 5.34), T(0.78, -0.18, 5.48), T(0.86, -0.36, 5.66), T(0.84, -0.46, 5.84)],
                 [T(0.88, 0.25, 5.95), T(1.12, 0.12, 6.15), T(1.28, 0.0, 6.42)],
                 [T(0.98, 0.42, 6.4), T(1.2, 0.48, 6.58), T(1.32, 0.6, 6.82)],
                 [T(0.75, 0.15, 5.68), T(0.62, 0.25, 6.0), T(0.55, 0.3, 6.25)]]
        for t in tines:
            p.append(tube(t, [0.05, 0.035, 0.022, 0.01][:len(t)], color="wr_bark_twig", segs=8, smooth=3))
        for tip in (main[-1], tines[1][-1], tines[2][-1], tines[0][-1]):
            p.append(sphere(0.03, loc=tip, color="horn", segs=8, rings=5))
        for j, (lx, ly, lz) in enumerate((T(1.12, 0.12, 6.15), T(0.96, 0.56, 6.68), T(0.86, -0.36, 5.66))):
            lf = slab([(0, 0), (0.08, 0.04), (0.16, 0.0), (0.08, -0.04)], 0.012, color="leaf_dead")
            move(lf, rot=(20 + j * 30, -30, 40 * s + j * 50))
            move(lf, loc=(lx, ly, lz))
            p.append(lf)
        p.append(patch_moss(s))
        # bone beads on a cord hanging at the temple
        p.append(tube([T(0.68, -0.15, 5.06), T(0.7, -0.16, 4.85), T(0.69, -0.14, 4.68)], 0.01, color="wr_rope", segs=5))
        for k, zz in enumerate((4.88, 4.78, 4.68)):
            p.append(sphere(0.04 - k * 0.004, loc=T(0.7, -0.15, zz), color="bone", segs=8, rings=6))
    # bone band at the front with an ink-stained cloth binding
    p.append(slab([(-0.18, -0.05), (0.18, -0.05), (0.14, 0.06), (0, 0.1), (-0.14, 0.06)], 0.04,
                  loc=(0, -0.76, 5.1), rot=(90, 0, 0), color="bone"))
    p.append(sphere(0.05, loc=(0, -0.79, 5.12), color="onyx", segs=10, rings=7))
    export(p, safe_name("Antler Crown"), CAT, HAT, HAT_NOTE,
           notes="Epic. Twisted-branch circlet with branching antler-boughs (the Antlered Unwritten), leaves, bone beads.")


def patch_moss(s):
    return ico(0.06, loc=(s * 0.62, 0.04, 5.15), color="moss", subdiv=1, scale=(1.4, 1, 0.6))


# ------------------------------------------------------------------------------------------------
def witchs_hat():
    p = []
    # wide floppy brim
    def brim(u, v):
        a = u * TAU
        r = lerp(1.38, 0.64, v)
        z = 4.97 + 0.07 * math.sin(a * 3 + 0.6) * (1 - v) ** 1.5 - 0.06 * (1 - v) ** 2
        return (r * math.sin(a), -r * math.cos(a) * 1.04, z)
    B = Surf(brim, True, thick=0.035, sign=1.0, fold=lambda u, v: 0.02 * (0.5 + 0.5 * nz(u * 9, v * 2, 0, 4)) * (1 - v))
    p.append(B.build(56, 6, "wr_witch_felt", "brim"))
    p.append(row_tube(B, 0.0, 0.02, "wr_witch_felt", 56))
    # crooked cone
    prof = [(0.66, 4.98), (0.6, 5.3), (0.46, 5.72), (0.31, 6.08), (0.17, 6.38), (0.05, 6.58), (0.0, 6.62)]

    def wf(u, v, x, y, z):
        zr = z - 5.55
        if zr > 0:
            th = 1.05 * zr ** 1.3
            x, z = x * math.cos(th) + zr * math.sin(th) * 0.9, 5.55 - x * math.sin(th) + zr * math.cos(th)
        return (x, y + 0.05 * sstep(0.3, 1.0, v), z)
    C = Surf(revolve_P(prof, 1.0, 1.04, warp_fn=wf), True, thick=0.035, sign=1.0,
             fold=lambda u, v: 0.025 * (0.5 + 0.5 * nz(u * 6, v * 5, 0, 7)))
    p.append(C.build(40, 18, "wr_witch_felt", "cone"))
    # leather hat band with a bone buckle
    p.append(head_band(0.665, 4.99, 5.16, 0.03, "leather_dark", sy=1.04, flare=-0.01))
    p += buckle(V((0, -0.73, 5.075)), V((0, -1, 0)), V((0, 0, 1)), 0.2, 0.24, 0.035, 0.03, "bone")
    # patches with big stitches
    for (u0, u1, v0, v1, colr) in ((0.1, 0.2, 0.3, 0.45, "wr_patch_1"), (0.58, 0.67, 0.5, 0.62, "wr_patch_5")):
        p.append(patch(C, u0, u1, v0, v1, 0.015, colr, off=-0.005, nu=4, nv=4))
        p.append(stitch_on(C, [(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)], "bone", samples=24, off=0.012,
                           length=0.03, gap=0.04, width=0.012))
    # charms: chicken-foot charm on a cord, herb bundle and a crow feather in the band
    cp = V((-0.92, -0.55, 4.96))
    p.append(tube([tuple(cp), tuple(cp + V((-0.02, -0.02, -0.18)))], 0.008, color="wr_rope", segs=4))
    foot = cp + V((-0.02, -0.02, -0.2))
    p.append(tube([tuple(foot), tuple(foot + V((0, 0, -0.12)))], 0.022, color="skin_tan", segs=6))
    for ang in (-30, 0, 30):
        d = V((math.sin(math.radians(ang)), 0, -1)).normalized()
        p.append(tube([tuple(foot + V((0, 0, -0.12))), tuple(foot + V((0, 0, -0.12)) + d * 0.12)], [0.014, 0.004], color="skin_tan", segs=5))
    for k in range(4):
        p.append(tube([(0.6 + k * 0.015, -0.32, 5.05), (0.66 + k * 0.03, -0.25 + k * 0.03, 5.32 + k * 0.03)], 0.012,
                      color="leaf_dead", segs=5))
    fe = blade([(0, -0.02), (0.5, -0.05), (0.62, 0.0), (0.5, 0.05), (0, 0.02)], 0.01, spine=0.0, flat=0.6, color="feather")
    move(fe, rot=(90, -55, 60))
    move(fe, loc=(0.62, 0.3, 5.1))
    p.append(fe)
    export(p, safe_name("Witch's Hat"), CAT, HAT, HAT_NOTE,
           notes="Epic, Baba Yaga. Tall crooked felt witch's hat, floppy brim, patches, bone buckle, chicken-foot charm.")


# ------------------------------------------------------------------------------------------------
def stationmasters_cap():
    p = []
    prof = [(0.65, 5.0), (0.66, 5.15), (0.74, 5.32), (0.86, 5.46), (0.87, 5.51), (0.6, 5.53), (0.0, 5.54)]

    def wf(u, v, x, y, z):
        k = sstep(0.4, 1.0, v)
        return (x, y - 0.04 * k, z + 0.08 * k * max(0.0, -y) / 0.9)
    S = Surf(revolve_P(prof, 1.0, 1.08, warp_fn=wf), True, thick=0.04, sign=1.0)
    p.append(S.build(56, 14, "wr_station_wool", "crown"))
    p.append(row_tube(S, 0.67, 0.022, "wr_gold_braid", 56))
    p.append(head_band(0.67, 4.99, 5.16, 0.035, "cloth_black", sy=1.08))
    for z in (5.02, 5.13):
        p.append(head_band(0.705, z, z + 0.025, 0.012, "wr_gold_braid", sy=1.08))
    VS = Surf(visor_P(0.69, 1.12, -0.17, 0.17, 5.0, 0.16, 1.08, round_=0.14), False, thick=0.035, sign=1.0)
    p.append(VS.build(18, 6, "wr_lacquer_black", "visor"))
    pts = []
    for i in range(15):
        a = lerp(-0.19, 0.19, i / 14) * TAU
        pts.append((0.725 * math.sin(a), -0.725 * 1.08 * math.cos(a), 5.065))
    p.append(tube(pts, 0.016, color="wr_gold_braid", segs=6))
    p.append(tube([(q[0], q[1], q[2] + 0.035) for q in pts], 0.016, color="wr_gold_braid", segs=6))
    for s in (-1, 1):
        a = s * 0.19 * TAU
        p.append(button(V((0.73 * math.sin(a), -0.73 * 1.08 * math.cos(a), 5.08)), V((math.sin(a), -math.cos(a), 0)),
                        0.04, 0.03, "wr_gold_braid"))
    # winged-wheel badge
    q, n = S.at(0.0, 0.32, 0.0)
    p.append(place(torus(0.075, 0.016, color="gold", seg=18, seg2=6), q + n * 0.02, n))
    for k in range(6):
        a = TAU * k / 6
        x, y, _ = frame(n)
        p.append(tube([tuple(q + n * 0.02), tuple(q + n * 0.02 + (x * math.cos(a) + y * math.sin(a)) * 0.075)], 0.008, color="gold", segs=4))
    p.append(place(cyl(0.022, 0.04, color="gold", segs=8), q + n * 0.02, n))
    for s in (-1, 1):
        w = slab([(0, 0), (0.22, 0.06), (0.26, 0.1), (0.18, 0.08), (0.2, 0.04), (0.12, 0.03), (0.14, -0.01), (0.04, -0.03)],
                 0.018, color="gold")
        if s < 0:
            mirror_x([w])
        place(w, q + n * 0.015 + V((s * 0.07, 0, -0.01)), n)
        p.append(w)
    export(p, safe_name("Stationmaster's Cap"), CAT, HAT, HAT_NOTE,
           notes="Epic. Navy railway stationmaster's cap: lacquered peak, gold braid and chin cords, winged-wheel badge.")


# ------------------------------------------------------------------------------------------------
def sunglass_eye_visor():
    p = []
    def lens_P(u, v):
        a = lerp(-0.22, 0.22, u) * TAU
        z = lerp(4.56, 4.9, v)
        r = 0.72 + 0.04 * math.sin(math.pi * v) - 0.02 * abs(math.sin(a))
        return (r * math.sin(a), -r * math.cos(a) * 1.04, z)
    L = Surf(lens_P, False, thick=0.035, sign=1.0)
    p.append(L.build(36, 6, "wr_mirror_gold", "lens", bevel=False))
    for v, rr in ((0.0, 0.03), (1.0, 0.035)):
        p.append(tube([tuple(L.at(i / 36, v, -0.017)[0]) for i in range(37)], rr, color="gold", segs=6))
    p.append(tube([tuple(L.at(0.5, i / 6, 0.0)[0]) for i in range(7)], 0.014, color="gold", segs=5))
    # temple arms + strap around the back, lapis inlay stripes
    for s in (-1, 1):
        a0 = s * 0.22 * TAU
        arm = []
        for i in range(9):
            a = a0 + s * (i / 8) * 0.16 * TAU
            arm.append((0.735 * math.sin(a), -0.735 * 1.04 * math.cos(a), 4.73))
        p.append(tube(arm, 0.04, color="gold", segs=6, flat=1.6))
        # sun-ray fan at the temple
        a = a0 + s * 0.02 * TAU
        q = V((0.76 * math.sin(a), -0.76 * 1.04 * math.cos(a), 4.73))
        n = V((math.sin(a), -math.cos(a), 0))
        for k in range(5):
            ang = math.radians(-50 + k * 25)
            ray = blade([(0, -0.04), (0.34 - abs(k - 2) * 0.05, 0.0), (0, 0.04)], 0.02, spine=0.0, flat=0.6,
                        color="gold" if k % 2 == 0 else "wr_lapis")
            move(ray, rot=(0, 0, 0))
            x, y, z = frame(n, (0, 0, 1))
            dirv = (x * math.cos(ang) + (-n.cross(V((0, 0, 1))).normalized() * s) * 0 + V((0, 0, 0)))
            d = (V((0, 0, 1)) * math.sin(ang) + (y if s > 0 else -y) * 0 + V((0, s * 0.0, 0)))
            back = V((0, 1, 0)) * math.cos(ang) + V((0, 0, 1)) * math.sin(ang)
            M_x = back.normalized()
            M_z = n
            M_y = M_z.cross(M_x)
            M = Matrix.Identity(4)
            for r_ in range(3):
                M[r_][0], M[r_][1], M[r_][2], M[r_][3] = M_x[r_], M_y[r_], M_z[r_], q[r_]
            ray.data.transform(M)
            p.append(ray)
        p.append(place(cyl(0.07, 0.04, color="gold", segs=16), q + n * 0.02, n))
        p.append(place(gem(V((0, 0, 0)), (0, 0, 1), 0.045, "sapphire"), q + n * 0.04, n))
    strap = []
    for i in range(21):
        a = lerp(0.36, 0.64, i / 20) * TAU
        strap.append((0.66 * math.sin(a), -0.66 * math.cos(a), 4.73))
    p.append(tube(strap, 0.03, color="wr_leather_black", segs=6, flat=2.0))
    # the eye: a sun disk on the brow with a lapis eye inlay
    q = V((0, -0.79, 4.98))
    n = V((0, -1, 0.15)).normalized()
    p.append(place(cyl(0.11, 0.035, color="gold", segs=20), q, n))
    p.append(place(slab([(-0.08, 0), (-0.03, 0.03), (0.03, 0.03), (0.08, 0), (0.03, -0.03), (-0.03, -0.03)], 0.02, color="wr_lapis"),
                   q + n * 0.025, n))
    p.append(place(sphere(0.022, color="onyx", segs=8, rings=6), q + n * 0.035, n))
    for k in range(8):
        a = TAU * k / 8
        x, y, z = frame(n)
        p.append(place(cone(0.025, 0.08, color="gold", segs=4), q + (x * math.cos(a) + y * math.sin(a)) * 0.15, (x * math.cos(a) + y * math.sin(a))))
    export(p, safe_name("Sunglass-Eye Visor"), CAT, FACE, FACE_NOTE,
           notes="Legendary, Mirror Sphinx. Wraparound gold-mirror visor, sun-ray temple fans with lapis, sun-disk eye.")


# ------------------------------------------------------------------------------------------------
def captains_tricorn():
    p = []
    def R(a):
        return 0.86 + 0.36 * max(0.0, math.cos(3 * a)) ** 2

    def H(a):
        return 0.12 + 0.3 * (1 - max(0.0, math.cos(3 * a)) ** 1.5)

    def brim(u, v):
        a = u * TAU
        r = lerp(0.68, R(a), v)
        z = 5.0 + H(a) * v ** 1.6 - 0.04 * v
        return (r * math.sin(a), -r * math.cos(a) * 1.05, z)
    B = Surf(brim, True, thick=0.04, sign=None)
    p.append(B.build(72, 7, "wr_tricorn", "brim"))
    p.append(row_tube(B, 1.0, 0.026, "wr_gold_braid", 90, off=-0.02))
    prof = [(0.68, 4.99), (0.69, 5.2), (0.66, 5.45), (0.5, 5.6), (0.0, 5.64)]
    C = Surf(revolve_P(prof, 1.0, 1.05), True, thick=0.04, sign=1.0)
    p.append(C.build(40, 8, "wr_tricorn", "crown"))
    # frost crust, icicles off the three points, frosted plume, compass-rose cockade
    for u in (0.3, 0.55, 0.8):
        p.append(patch(C, u, u + 0.12, 0.55, 0.95, 0.03, "frost", off=-0.01, nu=4, nv=3,
                       lift=lambda a, b: 0.02 * math.sin(math.pi * a) * math.sin(math.pi * b)))
    for k, a in enumerate((0.0, TAU / 3, 2 * TAU / 3)):
        r = R(a) - 0.02
        x, y = r * math.sin(a), -r * math.cos(a) * 1.05
        z = 5.0 + H(a) - 0.04
        for j, (dx, L) in enumerate(((-0.08, 0.22), (0.0, 0.34), (0.08, 0.18))):
            d = V((math.cos(a), math.sin(a) * 1.05, 0)) * dx
            p.append(cone(0.035, L, loc=(x + d.x, y + d.y, z - L / 2 - 0.02), rot=(180, 0, 0), color="ice", segs=6))
    for k in range(9):
        t = k / 8
        base = V((0.38, 0.55, 5.32))
        tip = base + V((0.35 + 0.1 * t, 0.3, 0.5 - 0.3 * t))
        p.append(tube([tuple(base), tuple(base.lerp(tip, 0.5) + V((0.05, 0.0, 0.1))), tuple(tip)],
                      [0.05, 0.045, 0.01], color="feather_white" if k % 3 else "frost", segs=6, smooth=2))
    q = V((0.0, -1.28, 5.1))
    n = V((0, -1, 0.35)).normalized()
    p.append(place(cyl(0.12, 0.04, color="wr_station_wool", segs=18), q, n))
    p.append(star(q + n * 0.03, n, 0.12, 0.03, "silver", points=4, inner=0.3))
    p.append(star(q + n * 0.04, n, 0.07, 0.02, "silver", points=4, inner=0.3, hint=(0.7, 0, 0.7)))
    export(p, safe_name("Captain's Tricorn"), CAT, HAT, HAT_NOTE,
           notes="Legendary, Captain Hoarfrost. Navy felt tricorn, gold-braided edge, rime frost, icicles, frosted plume.")


# ------------------------------------------------------------------------------------------------
def pumpkin_head():
    p = []
    ribs = 10
    prof = [(0.36, 3.98), (0.78, 4.08), (0.98, 4.4), (1.02, 4.7), (0.94, 5.05), (0.72, 5.3), (0.3, 5.42), (0.0, 5.4)]

    def wf(u, v, x, y, z):
        k = 1 - 0.07 * (0.5 - 0.5 * math.cos(u * TAU * ribs)) ** 0.7 * math.sin(math.pi * v) + 0.015 * nz(x * 2, y * 2, z * 2, 2)
        return (x * k, y * k, z)
    S = Surf(revolve_P(prof, 1.0, 0.96, warp_fn=wf), True, thick=0.08, sign=1.0)
    shell = S.build(60, 18, "wr_pumpkin", "pumpkin")
    # carve the face
    def carve(outline, u, v, scale=1.0, rot=0.0):
        q, n = S.at(u, v, 0.0)
        c = slab([(x * scale, y * scale) for x, y in outline], 0.8)
        move(c, rot=(0, 0, rot))
        return place(c, q, n, (1, 0, 0))
    eye = [(-0.15, -0.08), (0.15, -0.08), (0.0, 0.14)]
    mouth = [(-0.4, 0.05), (-0.25, -0.02), (-0.18, 0.06), (-0.08, -0.04), (0.0, 0.04), (0.08, -0.04), (0.18, 0.06),
             (0.25, -0.02), (0.4, 0.05), (0.3, -0.12), (0.15, -0.18), (0.0, -0.2), (-0.15, -0.18), (-0.3, -0.12)]
    cutters = [carve(eye, 0.93, 0.5), carve(eye, 0.07, 0.5), carve([(-0.06, -0.05), (0.06, -0.05), (0, 0.06)], 0.0, 0.4),
               carve(mouth, 0.0, 0.27)]
    p.append(cut(shell, cutters))
    # candle-lit flesh inside (only visible through the carving)
    p.append(Surf(revolve_P([(0.3, 4.0), (0.82, 4.1), (0.88, 4.7), (0.8, 5.1), (0.0, 5.3)], 1.0, 0.96), True, thick=0.02,
                  sign=1.0).build(30, 8, "glow_fire", "glowcore"))
    # stem, curling vine, a leaf
    p.append(tube([(0, 0.0, 5.36), (0.02, 0.0, 5.55), (0.1, 0.04, 5.7), (0.2, 0.06, 5.74)], [0.1, 0.08, 0.07, 0.06],
                  color="wr_pumpkin_stem", segs=8, smooth=3))
    vine = [(0.05, 0.05, 5.42)]
    for i in range(1, 14):
        a = i * 0.7
        vine.append((0.05 + 0.15 * math.cos(a) + i * 0.02, 0.05 + 0.15 * math.sin(a), 5.42 + 0.02 * i - 0.01 * i * (i > 8)))
    p.append(tube(vine, 0.014, color="leaf_dark", segs=5, smooth=2))
    lf = slab([(0, 0), (0.12, 0.1), (0.25, 0.08), (0.32, 0.0), (0.25, -0.08), (0.12, -0.1)], 0.015, color="leaf_dead")
    move(lf, rot=(15, -20, 140))
    move(lf, loc=(-0.08, 0.05, 5.44))
    p.append(lf)
    export(p, safe_name("Pumpkin Head"), CAT, HAT, HAT_NOTE,
           notes="Legendary, Headless Horseman. Carved jack-o'-lantern over the head; candle glow inside the carving (_Glow).")


# ------------------------------------------------------------------------------------------------
def fox_mask():
    p = []
    M = Surf(face_mask_P(r=0.68, z0=4.12, z1=5.12, wmax=1.0, nose=0.0, brow=0.04, cheek=0.05), False, thick=0.05, sign=1.0)
    mask = M.build(28, 20, "wr_porcelain", "mask")
    cutters = []
    for s in (-1, 1):
        q, n = M.at(0.5 + s * 0.17, 0.6, 0.0)
        c = slab([(-0.12, -0.02), (0.1, 0.03), (0.13, 0.05), (0.0, 0.025), (-0.1, 0.0)], 0.6)
        if s < 0:
            mirror_x([c])
        cutters.append(place(c, q, n, (1, 0, 0.25 * s)))
    p.append(cut(mask, cutters))
    # snout
    sn = lathe([(0.0, 0.0), (0.24, 0.02), (0.22, 0.2), (0.15, 0.38), (0.07, 0.5), (0.0, 0.53)], color="wr_porcelain", segs=18,
               scale=(1.0, 0.82, 1.0))
    move(sn, rot=(102, 0, 0))
    move(sn, loc=(0, -0.62, 4.5))
    p.append(sn)
    p.append(sphere(0.055, loc=(0, -1.12, 4.42), color="wr_lacquer_black", segs=10, rings=7, scale=(1, 0.8, 0.8)))
    p.append(tube([(-0.14, -0.92, 4.32), (0, -0.98, 4.29), (0.14, -0.92, 4.32)], 0.012, color="wr_lacquer_red", segs=5))
    # ears
    for s in (-1, 1):
        ear = lathe([(0.0, 0.0), (0.17, 0.0), (0.12, 0.2), (0.05, 0.36), (0.0, 0.4)], color="wr_porcelain", segs=4,
                    scale=(1.0, 0.45, 1.0))
        move(ear, rot=(-12, s * 14, 0))
        move(ear, loc=(s * 0.38, -0.5, 5.02))
        p.append(ear)
        inner = lathe([(0.0, 0.0), (0.1, 0.0), (0.06, 0.2), (0.0, 0.3)], color="wr_lacquer_red", segs=4, scale=(1.0, 0.3, 1.0))
        move(inner, rot=(-12, s * 14, 0))
        move(inner, loc=(s * 0.38, -0.56, 5.05))
        p.append(inner)
    # red and gold markings
    for s in (-1, 1):
        for (uv) in ([(0.5 + s * 0.06, 0.78), (0.5 + s * 0.12, 0.88), (0.5 + s * 0.2, 0.95)],
                     [(0.5 + s * 0.28, 0.64), (0.5 + s * 0.36, 0.58), (0.5 + s * 0.42, 0.5)],
                     [(0.5 + s * 0.3, 0.42), (0.5 + s * 0.4, 0.34)]):
            P_, N_ = uv_line(M, uv, 10, 0.0)
            p.append(tube([tuple(q) for q in P_], [0.03, 0.022, 0.008][:1] * len(P_), color="wr_lacquer_red", segs=5))
    p.append(tube([tuple(q) for q in uv_line(M, [(0.5, 0.72), (0.5, 0.92)], 8, 0.0)[0]], 0.025, color="wr_lacquer_red", segs=5))
    q, n = M.at(0.5, 0.82, 0.01)
    p.append(place(gem(V((0, 0, 0)), (0, 0, 1), 0.05, "ruby"), q, n))
    p.append(place(torus(0.055, 0.012, color="gold", seg=14, seg2=4), q, n))
    # cords and tassels at the sides
    for s in (-1, 1):
        q, n = M.at(0.5 + s * 0.5, 0.6, 0.0)
        p.append(tube([tuple(q), tuple(q + V((s * 0.05, 0.25, 0.0))), tuple(q + V((s * 0.02, 0.6, 0.0)))], 0.018,
                      color="wr_lacquer_red", segs=6, smooth=2))
        tq = q + V((s * 0.06, 0.02, -0.02))
        p.append(tube([tuple(tq), tuple(tq + V((0, 0, -0.12)))], 0.015, color="gold", segs=6))
        p.append(lathe([(0.0, 0.0), (0.05, 0.02), (0.045, 0.2), (0.0, 0.22)], loc=tuple(tq + V((0, 0, -0.36))), color="wr_lacquer_red", segs=10))
        p.append(torus(0.035, 0.012, loc=tuple(tq + V((0, 0, -0.14))), color="gold", seg=12, seg2=4))
    export(p, safe_name("Fox Mask"), CAT, FACE, FACE_NOTE,
           notes="Legendary, Kitsune. White-lacquer kitsune mask: snout, ears, slit eyes, red/gold markings, tassels.")


# ------------------------------------------------------------------------------------------------
def myth_pilot_helm():
    p = []
    prof = [(0.8, 4.02), (0.83, 4.3), (0.85, 4.75), (0.8, 5.15), (0.62, 5.47), (0.32, 5.64), (0.0, 5.68)]
    S = Surf(revolve_P(prof, 1.0, 1.1), True, thick=0.05, sign=1.0)
    shell = S.build(48, 16, "wr_myth_olive", "shell")
    p.append(cut(shell, [box((1.3, 0.9, 0.13), loc=(0, -0.8, 4.74))]))
    p.append(Surf(revolve_P([(0.78, 4.6), (0.79, 4.88)], 1.0, 1.08), True, thick=0.015, sign=1.0)
             .build(40, 2, "glow_amber", "visor", u0=0.0, u1=1.0))
    # jaw guard with vents, brow ridge, crest
    p.append(patch(S, -0.14, 0.14, 0.04, 0.27, 0.05, "wr_myth_steel", off=0.0, nu=10, nv=5,
                   shape=lambda a, b: ((lerp(-0.14, 0.14, a)) % 1.0, lerp(0.04, 0.27, b))))
    for k in range(4):
        q, n = S.at(0.0, 0.08 + k * 0.045, 0.05)
        p.append(place(box((0.3, 0.022, 0.03), color="soot"), q, n, (1, 0, 0)))
    p.append(row_tube(S, 0.43, 0.035, "wr_myth_steel", 30, u0=-0.14, u1=0.14, closed=False))
    p.append(row_tube(S, 0.3, 0.03, "wr_myth_steel", 30, u0=-0.14, u1=0.14, closed=False))
    crest = []
    nrm = []
    for i in range(15):
        q, n = S.at(0.0, lerp(0.46, 0.99, i / 14), -0.01)
        crest.append(q); nrm.append(n)
    for i in range(15):
        q, n = S.at(0.5, lerp(0.99, 0.3, i / 14), -0.01)
        crest.append(q); nrm.append(n)
    p.append(ribbon(crest, nrm, 0.12, 0.06, "wr_myth_steel", "crest"))
    # ear cups, antenna, indicator lights
    for s in (-1, 1):
        u = 0.25 if s > 0 else 0.75
        q, n = S.at(u, 0.34, 0.0)
        p.append(place(lathe([(0.0, 0.0), (0.24, 0.0), (0.25, 0.08), (0.2, 0.16), (0.0, 0.17)], color="wr_myth_steel", segs=20), q, n))
        for k in range(3):
            p.append(place(torus(0.24 - k * 0.05, 0.012, color="gunmetal", seg=20, seg2=4), q + n * (0.08 + k * 0.03), n))
        p.append(place(sphere(0.035, color="glow_amber", segs=8, rings=5), q + n * 0.17 + V((0, 0.08, 0.08)), n))
    q, n = S.at(0.25, 0.34, 0.15)
    p.append(cyl(0.02, 0.8, loc=tuple(q + V((0.05, 0.12, 0.4))), rot=(-12, 8, 0), color="steel_dark", segs=6))
    p.append(sphere(0.04, loc=tuple(q + V((0.1, 0.2, 0.8))), color="glow_amber", segs=8, rings=5))
    # breathing hoses into a neck collar, cable bundle down the back
    p.append(head_band(0.84, 3.98, 4.12, 0.06, "gunmetal", sy=1.08))
    for s in (-1, 1):
        a = q0 = V((s * 0.16, -0.95, 4.18))
        pts = [a, a + V((s * 0.18, 0.1, -0.06)), a + V((s * 0.42, 0.35, -0.12)), a + V((s * 0.5, 0.62, -0.13))]
        hp = [tuple(x) for x in pts]
        p.append(tube(hp, 0.06, color="rubber", segs=10, smooth=4))
        for t in range(1, 10):
            c = curve(hp)(t / 10)
            p.append(sphere(0.066, loc=tuple(c), color="rubber", segs=10, rings=4, scale=(1, 1, 0.4)))
        p.append(place(cyl(0.09, 0.06, color="wr_myth_steel", segs=12), a + V((0, 0.06, 0)), V((0, -1, 0))))
    for k, dx in enumerate((-0.12, 0.0, 0.12)):
        q, n = S.at(0.5, 0.45, 0.0)
        p.append(tube([tuple(q + V((dx, 0.0, 0.0))), tuple(q + V((dx, 0.12, -0.2))), (dx, 0.92, 4.08)], 0.035,
                      color=("rubber", "copper", "rubber")[k], segs=8, smooth=3))
    # stencilled hazard chevrons + panel rivets
    for s in (-1, 1):
        u = 0.18 if s > 0 else 0.82
        p.append(patch(S, u - 0.025, u + 0.025, 0.55, 0.82, 0.01, "paint_yellow", off=-0.003, nu=2, nv=4))
    for k in range(12):
        q, n = S.at(k / 12, 0.08, 0.0)
        if abs(((k / 12) + 0.5) % 1.0 - 0.5) > 0.12:
            p.append(rivet(q, n, 0.03, "wr_myth_steel"))
    export(p, safe_name("Myth Pilot Helm"), CAT, HAT, HAT_NOTE,
           notes="Mythic, Myth Pilot set. Closed war-machine pilot helmet: amber visor slit (_Glow), ear cups, hoses, crest.")


# ------------------------------------------------------------------------------------------------
def crown_of_the_depths():
    p = []
    S = Surf(revolve_P([(0.69, 4.98), (0.7, 5.1), (0.72, 5.24)], 1.0, 1.05), True, thick=0.06, sign=1.0)
    p.append(S.build(48, 3, "wr_obsidian_iron", "band"))
    for z in (5.0, 5.21):
        p.append(head_band(0.76 if z > 5.1 else 0.75, z, z + 0.035, 0.03, "iron", sy=1.05))
    p.append(head_band(0.762, 5.095, 5.115, 0.012, "glow_purple", sy=1.05))
    rnd = random.Random(5)
    n_sp = 9
    for k in range(n_sp):
        u = k / n_sp
        a = u * TAU
        front = math.cos(a)
        h = 0.45 + 0.35 * max(0.0, front) ** 2 + rnd.uniform(-0.06, 0.06)
        q, n = S.at(u, 0.85, -0.03)
        sh = cone(0.09, h, color="obsidian", segs=4, loc=(0, 0, h / 2))
        move(sh, rot=(rnd.uniform(-8, 8), rnd.uniform(-8, 8), 45))
        x, y, z = frame(V((0, 0, 1)), (math.cos(a), math.sin(a), 0))
        lean = V((math.sin(a), -math.cos(a), 0)) * 0.12
        M = Matrix.Identity(4)
        up = (V((0, 0, 1)) + lean).normalized()
        xx = up.cross(V((math.sin(a), -math.cos(a), 0))).normalized()
        yy = up.cross(xx)
        for r_ in range(3):
            M[r_][0], M[r_][1], M[r_][2], M[r_][3] = xx[r_], yy[r_], up[r_], q[r_]
        sh.data.transform(M)
        p.append(sh)
        p.append(place(lathe([(0.0, -0.02), (0.13, -0.02), (0.12, 0.06), (0.08, 0.1), (0.0, 0.1)], color="iron", segs=8), q, up))
        if k % 3 == 0:
            q2, n2 = S.at(u + 0.5 / n_sp, 0.4, 0.0)
            p.append(setting(q2, n2, 0.08, 0.04, "iron"))
            p.append(gem(q2 + n2 * 0.04, n2, 0.06, "glow_purple"))
        else:
            q2, n2 = S.at(u + 0.5 / n_sp, 0.4, 0.0)
            p.append(rivet(q2, n2, 0.035, "iron"))
    # chains draped at the temples
    for s in (-1, 1):
        a0 = s * 0.18 * TAU
        a1 = s * 0.32 * TAU
        P0 = V((0.76 * math.sin(a0), -0.8 * math.cos(a0), 5.0))
        P1 = V((0.76 * math.sin(a1), -0.8 * math.cos(a1), 5.0))
        for i in range(9):
            t = (i + 0.5) / 9
            c = P0.lerp(P1, t) + V((0, 0, -0.32 * math.sin(math.pi * t)))
            c = c + V((c.x, c.y, 0)).normalized() * 0.04
            p.append(torus(0.04, 0.011, loc=tuple(c), rot=(90 if i % 2 else 0, 0, math.degrees(a0 + (a1 - a0) * t)),
                           scale=(1.0, 0.6, 1.0), color="iron", seg=10, seg2=4))
    export(p, safe_name("Crown of the Depths"), CAT, HAT, HAT_NOTE,
           notes="Mythic, Depth Lords. Black-iron crown of obsidian shards, purple-lit gems and seam (_Glow), temple chains.")


# ------------------------------------------------------------------------------------------------
def ashen_halo():
    p = []
    R0, zc = 0.62, 5.6
    nseg = 12
    rnd = random.Random(9)
    for k in range(nseg):
        a0 = TAU * k / nseg + 0.05
        arc = TAU / nseg - 0.11
        seg = torus(R0, 0.075, color="wr_char_metal", seg=8, seg2=8, arc=math.degrees(arc))
        move(seg, rot=(0, 0, math.degrees(a0)))
        add_noise(seg, 0.012, 6, seed=k)
        p.append(seg)
        if k % 2 == 0:
            a = a0 + arc / 2
            d = V((math.cos(a), math.sin(a), 0))
            L = 0.16 + rnd.uniform(0, 0.1)
            sp = cone(0.05, L, color="wr_char_metal", segs=5, loc=(0, 0, L / 2))
            move(sp, rot=(0, 90, 0))
            move(sp, rot=(0, rnd.uniform(-15, 15), math.degrees(a)))
            move(sp, loc=tuple(d * (R0 + 0.04)))
            p.append(sp)
    p.append(torus(R0, 0.045, color="glow_ember", seg=48, seg2=6))
    for k in range(nseg):
        a = TAU * (k + 0.5) / nseg + 0.05 - 0.055
        for zz in (-0.06, 0.06):
            p.append(sphere(0.03, loc=(R0 * math.cos(a), R0 * math.sin(a), zz), color="ash_black", segs=6, rings=4))
    for o in p:
        move(o, rot=(-12, 0, 0))
        move(o, loc=(0, 0.06, zc))
    export(p, safe_name("Ashen Halo"), CAT, HAT, HAT_NOTE,
           notes="Mythic, Star-Eater. A hovering halo of charred, cracked metal with an ember core (_Glow); floats 0.4 above the head.")


# ------------------------------------------------------------------------------------------------
def starlit_circlet():
    p = []
    def band(u, v):
        a = u * TAU
        c = math.cos(a)
        z = 4.98 + lerp(-0.02, 0.02, v) - 0.09 * max(0.0, c) ** 6 + 0.03 * (1 - abs(c))
        return (0.635 * math.sin(a), -0.66 * c, z)
    B = Surf(band, True, thick=0.025, sign=1.0)
    p.append(B.build(64, 1, "wr_whitegold", "circlet", bevel=False))
    p.append(row_tube(B, 0.0, 0.012, "wr_whitegold_deep", 64, off=-0.01))
    p.append(row_tube(B, 1.0, 0.012, "wr_whitegold_deep", 64, off=-0.01))
    # filigree scrolls along the front
    for k in range(-4, 5):
        if k == 0:
            continue
        u = k * 0.022
        q, n = B.at(u % 1.0, 0.5, 0.0)
        p.append(place(torus(0.035, 0.008, color="wr_whitegold", seg=12, seg2=4), q + n * 0.01, n))
        p.append(place(sphere(0.012, color="glow_whitegold", segs=6, rings=4), q + n * 0.015 + V((0, 0, 0.05)), n))
    # front mount with the star
    q, n = B.at(0.0, 0.5, 0.0)
    mount = slab([(0, -0.16), (0.12, 0.0), (0, 0.2), (-0.12, 0.0)], 0.03, color="wr_whitegold")
    p.append(place(mount, q + n * 0.01, n))
    p.append(star(q + n * 0.04, n, 0.13, 0.04, "glow_star", inner=0.4))
    for s in (-1, 1):
        q2, n2 = B.at((s * 0.07) % 1.0, 0.5, 0.0)
        p.append(setting(q2, n2, 0.045, 0.025, "wr_whitegold"))
        p.append(gem(q2 + n2 * 0.025, n2, 0.035, "diamond"))
    # the wearer's constellation star hovering above the head
    hs = V((0, 0, 5.85))
    p.append(star(hs, (0, -1, 0), 0.17, 0.05, "glow_star", inner=0.38))
    p.append(star(hs, (1, 0, 0), 0.12, 0.04, "glow_star", inner=0.38))
    p.append(ico(0.05, loc=tuple(hs), color="glow_whitegold", subdiv=1))
    export(p, safe_name("Starlit Circlet"), CAT, HAT, HAT_NOTE,
           notes="Celestial. White-gold circlet with filigree and a star gem; the wearer's star hovers above (glow_star _Glow).")


BUILDERS = [
    ("Hard_Hat", hard_hat),
    ("Traffic_Cone", traffic_cone),
    ("Bucket_Helm", bucket_helm),
    ("Lamplighters_Cap", lamplighters_cap),
    ("Clerks_Visor", clerks_visor),
    ("Paper_Crown", paper_crown),
    ("Diving_Helmet", diving_helmet),
    ("Gargoyle_Hood", gargoyle_hood),
    ("Faceless_Mask", faceless_mask),
    ("Antler_Crown", antler_crown),
    ("Witchs_Hat", witchs_hat),
    ("Stationmasters_Cap", stationmasters_cap),
    ("Sunglass_Eye_Visor", sunglass_eye_visor),
    ("Captains_Tricorn", captains_tricorn),
    ("Pumpkin_Head", pumpkin_head),
    ("Fox_Mask", fox_mask),
    ("Myth_Pilot_Helm", myth_pilot_helm),
    ("Crown_of_the_Depths", crown_of_the_depths),
    ("Ashen_Halo", ashen_halo),
    ("Starlit_Circlet", starlit_circlet),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
