"""AFTERSKY melee weapons part A: Katanas (9) -> Weapons/Katanas.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
       --python _Source/generators/weapons_melee_a_katanas.py
Grip centre at the origin, blade along +Z, edge (ha) toward -Y, spine (mune) toward +Y.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weapons_melee_a_lib import *

CAT = "Weapons/Katanas"
ROB = "Tool Handle: grip at pivot; blade along +Z, edge toward -Y. Two-handed katana."


# ------------------------------------------------------------------------------------------------
# katana parts
# ------------------------------------------------------------------------------------------------
def tsuka(z0=-0.8, z1=0.55, ax=0.068, ay=0.095, same="wma_same", ito_col="wma_ito_black", fit="steel_dark",
          n_ito=7, menuki="gold", peg=True, cord=0.044):
    """Katana grip: rayskin core, diamond cord wrap, kashira (pommel cap), fuchi (collar), menuki, mekugi."""
    p = []
    L = z1 - z0
    zs = [z0 + 0.06, z0 + 0.3 * L, z0 + 0.55 * L, z1 - 0.06]
    p.append(ell_loft(zs, [ax * 1.02, ax * 0.95, ax * 0.95, ax * 1.03], [ay * 1.02, ay * 0.94, ay * 0.95, ay * 1.04],
                      same, n=16, name="tsuka_core"))
    if ito_col:
        p += ito(z0 + 0.1, z1 - 0.085, ax, ay, n_ito, ito_col, cord=cord, flat=0.42)
    # kashira (pommel cap)
    p.append(ell_loft([z0 - 0.012, z0 - 0.004, z0 + 0.015, z0 + 0.1],
                      [ax * 0.7, ax * 1.06, ax * 1.12, ax * 1.1], [ay * 0.72, ay * 1.06, ay * 1.12, ay * 1.1],
                      fit, n=18, name="kashira"))
    # fuchi (collar)
    p.append(ell_loft([z1 - 0.09, z1 - 0.08, z1], [ax * 1.1, ax * 1.14, ax * 1.16], [ay * 1.1, ay * 1.14, ay * 1.16],
                      fit, n=18, name="fuchi"))
    if menuki:
        for s in (1, -1):
            p.append(ico(0.04, loc=(s * (ax + 0.012), 0.0, z0 + 0.42 * L), scale=(0.35, 1.3, 0.75),
                         color=menuki, subdiv=2))
    if peg:
        p.append(cyl(0.016, ax * 2 + 0.03, loc=(0, 0.0, z1 - 0.26), rot=(0, 90, 0), color="wood_light", segs=8))
    return p


def tsuba_disc(z, rx, ry, thick, color, rim_col=None, profile=None):
    """Plain disc guard (seen edge-on from the side) with a raised rim."""
    p = []
    d = cyl(1.0, thick, loc=(0, 0, z), color=color, segs=32, scale=(rx, ry, 1))
    p.append(d)
    p.append(wire_ring(z, 1.0, thick * 0.55, rim_col or color, rx=rx - 0.004, ry=ry - 0.004, n=32))
    return p


def seppa(z, rx=0.085, ry=0.125, color="copper"):
    return cyl(1.0, 0.014, loc=(0, 0.0, z), color=color, segs=20, scale=(rx, ry, 1))


def habaki(z0, z1, y_edge, y_spine, thick, color="brass"):
    w = y_spine - y_edge + 0.04
    return box((thick + 0.04, w, z1 - z0), loc=(0, (y_spine + y_edge) / 2, (z0 + z1) / 2), color=color,
               bevel=0.014, taper=(0.86, 0.94))


def katana_blade(z0=0.6, z1=4.0, w0=0.225, w1=0.165, t0=0.074, t1=0.05, sori=0.13, tk=0.9, spine0=0.1,
                 hamon=None, body="wma_katana_body", ha="wma_hamon", groove=None, ridge=0.7, n=42, back="peak",
                 thick_mod=None, width_fn=None, curve_fn=None, info=False):
    """Curved single-edged blade (shinogi-zukuri). Returns the object, or (object, F) with info=True where
    F holds the shape functions for laying lines on the surface (see face_line)."""
    spine = lambda t: spine0 - 0.012 * t - 0.03 * smoothstep((t - tk) / (1 - tk))
    W = width_fn or (lambda t: lerp(w0, w1, t) * kissaki(t, tk, 1))
    th0 = lambda t: lerp(t0, t1, t) * (0.3 + 0.7 * kissaki(t, tk, 1))
    th = (lambda t: th0(t) * thick_mod(t)) if thick_mod else th0
    hamon = hamon or (lambda t: 0.2 + 0.05 * math.sin(t * 28) + 0.025 * math.sin(t * 71 + 1))
    curve = curve_fn or (lambda t: sori * t * t)
    ob = blade1(z0, z1, edge=lambda t: spine(t) - W(t), spine=spine, thick=th, n=n, ridge=ridge, hamon=hamon,
                back=back, curve=curve, color=body, edge_color=ha, groove=groove)
    if not info:
        return ob
    F = dict(z0=z0, z1=z1, spine=spine, W=W, th=th, curve=curve, ridge=ridge, hamon=hamon)
    return ob, F


def face_line(F, frac, side, t0=0.03, t1=0.97, n=40, inset=0.97):
    """Points on a katana face (side=+1/-1 in X) at fraction `frac(t)` from the edge toward the ridge
    (0 = edge, F['ridge'] = shinogi)."""
    pts = []
    for i in range(n + 1):
        t = lerp(t0, t1, i / n)
        ys, W = F["spine"](t), F["W"](t)
        ye = ys - W
        fr = min(frac(t), F["ridge"] * 0.99)
        y = ye + fr * W
        x = side * F["th"](t) / 2 * fr / F["ridge"] * inset
        pts.append((x, y + F["curve"](t), lerp(F["z0"], F["z1"], t)))
    return pts


def tri_plate(a, b, c, th, color, name="plate"):
    """Thin plate from a 3D triangle, thickened along its normal (origami folds, mirror shards)."""
    A, B, C = Vector(a), Vector(b), Vector(c)
    nrm = (B - A).cross(C - A).normalized() * (th / 2)
    v = [tuple(A + nrm), tuple(B + nrm), tuple(C + nrm), tuple(A - nrm), tuple(B - nrm), tuple(C - nrm)]
    f = [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]
    return mesh_obj(v, f, color, name=name)


def crane(center=(0, 0, 0), s=1.0, color="paper", rot_z=0.0):
    """Origami crane: diamond body, wings rising along +-Y, neck and tail along +-X with a folded head."""
    cx, cy, cz = center
    P = lambda x, y, z: (cx + s * (x * math.cos(rot_z) - y * math.sin(rot_z)),
                         cy + s * (x * math.sin(rot_z) + y * math.cos(rot_z)), cz + s * z)
    out = []
    t = 0.02 * s
    out.append(tri_plate(P(-0.12, 0, 0), P(0, -0.05, -0.03), P(0.12, 0, 0), t, color))
    out.append(tri_plate(P(-0.12, 0, 0), P(0, 0.05, -0.03), P(0.12, 0, 0), t, color))
    for sg in (-1, 1):
        out.append(tri_plate(P(-0.09, 0.01 * sg, 0.0), P(0.08, 0.01 * sg, 0.0), P(0.0, 0.42 * sg, 0.2), t, color))
        out.append(tri_plate(P(-0.09, 0.01 * sg, 0.0), P(0.0, 0.42 * sg, 0.2), P(-0.06, 0.3 * sg, 0.24), t, color))
    out.append(tri_plate(P(0.08, 0.0, 0.0), P(0.12, 0.0, -0.02), P(0.25, 0.0, 0.22), t, color))
    out.append(tri_plate(P(0.25, 0.0, 0.22), P(0.235, 0.0, 0.18), P(0.31, 0.0, 0.16), t, color))
    out.append(tri_plate(P(-0.08, 0.0, 0.0), P(-0.12, 0.0, -0.02), P(-0.27, 0.0, 0.2), t, color))
    return out


def katana_export(p, name, rob=None, fit=None):
    return export(p, name, CAT, rob or ROB, fit=fit)


# ------------------------------------------------------------------------------------------------
# builders
# ------------------------------------------------------------------------------------------------
def moonwater_katana():
    """Rare. Aurora Fox (Frostbound). Pale silver fittings, moon-and-wave tsuba, blue silk ito,
    a wavy 'water' hamon and a bo-hi groove."""
    p = tsuka(ito_col="wma_ito_blue", fit="silver", menuki="silver")
    zt = 0.585
    p += tsuba_disc(zt, 0.31, 0.34, 0.05, "steel_dark", rim_col="silver")
    # crescent moon + three wave crests in silver relief on both faces of the tsuba
    for s in (1, -1):
        cm = torus(0.2, 0.018, loc=(0, 0.02, zt + s * 0.027), rot=(0, 0, 200), color="silver", seg=20, seg2=6,
                   arc=150)
        p.append(cm)
        for i, a in enumerate((-60, -20, 20)):
            r = math.radians(a)
            p.append(torus(0.06, 0.011, loc=(math.cos(r) * 0.11 - 0.05, math.sin(r) * 0.13 - 0.12, zt + s * 0.027),
                           rot=(0, 0, a + 140), color="silver", seg=12, seg2=5, arc=200))
    p.append(seppa(zt - 0.033, color="silver"))
    p.append(seppa(zt + 0.033, color="silver"))
    p.append(habaki(0.61, 0.78, -0.125, 0.1, 0.074, color="silver"))
    p.append(katana_blade(z0=0.6, z1=4.02, sori=0.14,
                          hamon=lambda t: 0.24 + 0.07 * math.sin(t * 22) + 0.02 * math.sin(t * 57),
                          groove=lambda t: 0.4 * smoothstep(t / 0.06) * (1 - smoothstep((t - 0.72) / 0.1))))
    katana_export(p, "Moonwater Katana")


def scrap_katana():
    """Common. Forge (Rusted Bolts + Paper Scrap). A katana ground from a truck leaf spring (the centre
    bolt is still in it), a hose clamp for a habaki, a big washer for a tsuba, and a grip of wood
    wrapped in paper scrap and twine."""
    p = tsuka(same="paper", ito_col="wma_twine", fit="rust", menuki=None, cord=0.04, n_ito=7)
    p.append(cyl(0.24, 0.035, loc=(0, 0, 0.585), color="wma_forged", segs=28))
    p.append(cyl(0.09, 0.012, loc=(0, 0, 0.61), color="rust", segs=16))
    hz = 0.69
    p.append(wire_ring(hz, 0.0, 0.016, "wma_galv", rx=0.06, ry=0.135, n=20))
    p.append(wire_ring(hz + 0.055, 0.0, 0.016, "wma_galv", rx=0.055, ry=0.13, n=20))
    p.append(box((0.07, 0.07, 0.1), loc=(0.07, 0.04, hz + 0.028), color="wma_galv", bevel=0.01))
    p.append(cyl(0.022, 0.12, loc=(0.1, 0.04, hz + 0.028), rot=(0, 90, 0), color="steel", segs=8))
    p.append(katana_blade(z0=0.6, z1=3.95, sori=0.09, body="wma_forged", ha="wma_blade_worn",
                          hamon=lambda t: 0.14 + 0.04 * math.sin(t * 19) + 0.03 * math.sin(t * 53), ridge=0.62))
    p += hexbolt((0, -0.02, 1.15), "X", size=0.04, length=0.07, color="steel_dark")
    katana_export(p, "Scrap Katana", ROB + " Forge item.")


def tape_wrapped_blade():
    """Uncommon. Kindle shop. A clean, straight-ish katana whose grip is wrapped in grey duct tape in an
    ito pattern; more tape bound around the blade root for choking up; drilled-plate tsuba."""
    p = tsuka(same="wma_tape_black", ito_col="tape_grey", fit="steel_dark", menuki=None, cord=0.06, n_ito=6, peg=False)
    disc = cyl(0.27, 0.04, loc=(0, 0, 0.585), color="steel_dark", segs=32, scale=(0.92, 1, 1))
    holes = [cyl(0.035, 0.2, loc=(math.cos(a) * 0.18, math.sin(a) * 0.19, 0.585), color="steel_dark", segs=12)
             for a in (math.radians(45), math.radians(135), math.radians(225), math.radians(315))]
    cut(disc, holes)
    p.append(disc)
    p.append(seppa(0.555, color="steel"))
    p.append(seppa(0.615, color="steel"))
    p.append(habaki(0.62, 0.76, -0.125, 0.1, 0.07, color="steel"))
    p.append(katana_blade(z0=0.6, z1=4.0, sori=0.07, body="wma_blade", ha="wma_edge", hamon=lambda t: 0.16, ridge=0.66))
    p += flat_bands(0.8, 1.15, 0.1, 3, 0.13, 0.012, "tape_grey", tilt=6, rx=0.05, ry=0.13)
    p.append(tube([(0.05, -0.14, 1.1), (0.07, -0.17, 1.02), (0.06, -0.2, 0.95)], 0.02, color="tape_grey", segs=6,
                  flat=0.2, smooth=2))
    katana_export(p, "Tape-Wrapped Blade", ROB)


def paper_crane_blade():
    """Rare. Paper Dryad. A weightless pale blade folded like paper (alternating facets along its
    length), an origami-crane tsuba with raised wings, white-and-red ito and a crane charm."""
    nf = 46
    fold = lambda t: 1.0 + 0.22 * (1 if int(round(t * nf)) % 2 else -1) * (1 - smoothstep((t - 0.85) / 0.1))
    p = tsuka(same="wma_same", ito_col="wma_ito_red", fit="silver", menuki="silver")
    p += crane(center=(0, 0, 0.6), s=1.0, color="paper")
    p.append(seppa(0.585, rx=0.09, ry=0.13, color="silver"))
    p.append(habaki(0.6, 0.76, -0.125, 0.1, 0.07, color="silver"))
    p.append(katana_blade(z0=0.6, z1=4.0, sori=0.12, body="wma_paper_steel", ha="wma_edge", n=nf,
                          hamon=lambda t: 0.17, ridge=0.68, thick_mod=fold))
    # crane charm on a red cord from the kashira
    p.append(tube([(0, 0.0, -0.8), (0.01, -0.02, -0.92), (0, -0.03, -1.03)], 0.008, color="cloth_red", segs=5, smooth=3))
    p += crane(center=(0, -0.03, -1.07), s=0.32, color="paper", rot_z=0.5)
    katana_export(p, "Paper Crane Blade", ROB + " Weightless.")


def mokko(R, n=48):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        r = R * (0.84 + 0.16 * abs(math.cos(2 * a)) ** 0.6)
        pts.append((math.cos(a) * r, math.sin(a) * r * 1.06))
    return pts


def drying_pole():
    """Epic. Mission: Musashi (Historical: bronze). 'The Drying Pole' - an enormously long nodachi with
    a deep sori, a gunome hamon and bo-hi, an ornate bronze mokko tsuba with gold inlay, bronze
    fittings and a long black-and-gold tsuka."""
    p = tsuka(z0=-0.95, z1=0.9, ax=0.074, ay=0.1, ito_col="wma_ito_black", fit="bronze", menuki="gold", n_ito=11)
    zt = 0.94
    out = mokko(0.34)
    p.append(slab(out, 0.05, loc=(0, 0, zt), color="bronze"))
    p.append(closed_tube([(x, y, zt) for x, y in out], 0.02, "bronze", segs=6))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        for sg in (1, -1):
            p.append(torus(0.06, 0.01, loc=(math.cos(a) * 0.2, math.sin(a) * 0.21, zt + sg * 0.026), color="gold",
                           seg=14, seg2=5))
            p.append(sphere(0.018, loc=(math.cos(a) * 0.2, math.sin(a) * 0.21, zt + sg * 0.026), color="gold", segs=8,
                            rings=5))
    p.append(seppa(zt - 0.035, color="gold"))
    p.append(seppa(zt + 0.035, color="gold"))
    p.append(habaki(0.97, 1.16, -0.14, 0.11, 0.08, color="gold"))
    p.append(katana_blade(z0=0.95, z1=5.75, w0=0.24, w1=0.17, t0=0.08, t1=0.055, sori=0.3, spine0=0.11, n=60,
                          hamon=lambda t: 0.2 + 0.07 * abs(math.sin(t * 60)) ** 0.6,
                          groove=lambda t: 0.4 * smoothstep(t / 0.03) * (1 - smoothstep((t - 0.78) / 0.08))))
    # red silk tassel from the kashira
    p.append(torus(0.04, 0.012, loc=(0, 0, -1.02), rot=(0, 90, 0), color="cloth_red", seg=12, seg2=5))
    for k in range(7):
        a = 2 * math.pi * k / 7
        p.append(tube([(math.cos(a) * 0.012, math.sin(a) * 0.012, -1.06), (math.cos(a) * 0.03, math.sin(a) * 0.03, -1.2),
                       (math.cos(a) * 0.045, math.sin(a) * 0.045, -1.36)], [0.014, 0.012, 0.007], color="cloth_red",
                      segs=5, smooth=2))
    p.append(cyl(0.03, 0.05, loc=(0, 0, -1.06), color="gold", segs=10))
    katana_export(p, "Drying Pole", "Tool Handle: grip centre at pivot; very long nodachi (+40% reach); edge toward -Y.")


def oar_of_ganryu():
    """Legendary. Mission: Musashi, rare (Historical). The oar Musashi carved into a sword on the boat to
    Ganryu Island: the round loom is the grip (oar-leather sleeve, rope lashing, bronze ring), and the
    paddle has been knife-carved down to a long faceted wooden blade that still flares like an oar."""
    p = []
    p.append(cyl(0.1, 1.95, loc=(0, 0, -0.02), color="wood", segs=14))
    p.append(lathe([(0.0, -1.06), (0.07, -1.05), (0.1, -1.0), (0.105, -0.97)], color="wood", segs=14))
    p.append(lathe([(0.106, 0.32), (0.118, 0.34), (0.118, 0.86), (0.106, 0.88)], color="leather", segs=16))
    for k in range(10):
        a = 2 * math.pi * k / 10
        for z in (0.35, 0.85):
            p.append(sphere(0.012, loc=(math.cos(a) * 0.118, math.sin(a) * 0.118, z), color="brass", segs=6, rings=4))
    for ph in (0.0, math.pi):
        p.append(helix(-0.72, 0.22, 0.108, 6, 0.016, "wma_twine", phase=ph))
    p.append(torus(0.104, 0.022, loc=(0, 0, -0.95), color="bronze", seg=16, seg2=6))
    p.append(torus(0.104, 0.022, loc=(0, 0, 0.93), color="bronze", seg=16, seg2=6))
    # carved blade: thick wooden section that flares to the old paddle, then a diagonal cut to the point
    def W(t):
        w = lerp(0.24, 0.3, smoothstep(t / 0.6))
        if t > 0.6:
            w = lerp(0.3, 0.44, smoothstep((t - 0.6) / 0.28))
        if t > 0.88:
            w *= max(0.0, 1 - (t - 0.88) / 0.12)
        return w
    p.append(katana_blade(z0=0.9, z1=5.15, width_fn=W, t0=0.15, t1=0.09, sori=0.14, spine0=0.1, n=16, ridge=0.55,
                          body="driftwood", ha="wood_light", hamon=lambda t: 0.16, back="round"))
    katana_export(p, "Oar of Ganryu", "Tool Handle: grip centre at pivot; wooden two-handed blade, edge toward -Y.")


def fox_fire_katana():
    """Legendary. Mission: The Kitsune (Fable: silver-blue). Vermilion-and-white shrine katana with a
    nine-tailed tsuba; three fox-fire wisps (Neon silver-blue) burn on the tail tips; choji (clove)
    hamon; a small white fox charm."""
    p = tsuka(same="wma_same", ito_col="wma_ito_red", fit="silver", menuki="silver")
    zt = 0.585
    p.append(cyl(0.12, 0.05, loc=(0, 0, zt), color="wma_lacquer_vermilion", segs=24))
    for k in range(9):
        a = 2 * math.pi * k / 9 + 0.2
        tail = []
        for i in range(6):
            u = i / 5
            aa = a + 0.55 * u
            r = 0.09 + 0.25 * u
            tail.append((math.cos(aa) * r, math.sin(aa) * r * 1.08, zt + 0.06 * u * u))
        p.append(tube(tail, [0.045, 0.05, 0.045, 0.035, 0.02, 0.004], color="silver" if k % 2 else "wma_ito_white",
                      segs=8, smooth=3, flat=0.45))
        if k in (0, 3, 6):
            tip = tail[-1]
            p.append(lathe([(0.0, -0.035), (0.025, -0.025), (0.028, 0.0), (0.016, 0.035), (0.0, 0.075)],
                           loc=(tip[0], tip[1], tip[2] + 0.02), color="glow_silverblue", segs=10))
    p.append(seppa(zt - 0.03, color="silver"))
    p.append(seppa(zt + 0.03, color="silver"))
    p.append(habaki(0.61, 0.78, -0.125, 0.1, 0.074, color="silver"))
    p.append(katana_blade(z0=0.6, z1=4.05, sori=0.15,
                          hamon=lambda t: 0.17 + 0.12 * max(0.0, math.sin(t * 46)) ** 3 + 0.03 * math.sin(t * 13)))
    # fox charm on a red cord from the kashira
    p.append(tube([(0, 0, -0.8), (0.0, -0.02, -0.9), (0, -0.02, -0.98)], 0.009, color="cloth_red", segs=5, smooth=2))
    p.append(sphere(0.05, loc=(0, -0.02, -1.03), scale=(0.5, 1, 1.1), color="bone_white", segs=12, rings=8))
    for sg in (-1, 1):
        p.append(cone(0.018, 0.05, loc=(0, -0.02 + sg * 0.03, -0.98), color="bone_white", segs=5))
        p.append(sphere(0.008, loc=(0.025, -0.02 + sg * 0.018, -1.02), color="cloth_red", segs=6, rings=4))
    katana_export(p, "Fox-Fire Katana", ROB + " _Glow = fox-fire wisps on the tsuba (Neon).")


def naginata_of_the_thousand():
    """Legendary. Mission: Tomoe Gozen (Historical: bronze). A naginata: long curved blade with a
    naginata-hi groove, small round tsuba, bronze sakawa collar and dogane bands, a lacquered oval
    shaft with an ito-wrapped grip and a rattan-bound upper section, and a bronze ishizuki."""
    p = []
    zb, zt = -2.75, 3.25
    zs = [zb, zb + 0.2, 0.0, zt - 0.2, zt]
    p.append(ell_loft(zs, [0.075, 0.08, 0.082, 0.083, 0.083], [0.092, 0.098, 0.1, 0.104, 0.104], "wma_lacquer_red",
                      n=16, name="shaft"))
    p += ito(-0.55, 0.55, 0.082, 0.1, 7, "wma_ito_black", cord=0.042)
    p.append(helix(2.35, 3.0, 0.084, 9, 0.014, "wma_ito_black", ry=0.104))
    for z in (-2.0, -1.2, -0.62, 0.62, 1.4, 2.3, 3.03):
        p.append(ell_loft([z - 0.03, z - 0.022, z + 0.022, z + 0.03], [0.084, 0.09, 0.09, 0.084],
                          [0.103, 0.11, 0.11, 0.103], "bronze", n=16))
    p.append(ell_loft([zb - 0.32, zb - 0.25, zb - 0.1, zb + 0.12], [0.02, 0.06, 0.084, 0.086], [0.025, 0.075, 0.104, 0.108],
                      "bronze", n=16))
    p.append(ell_loft([zt - 0.02, zt, zt + 0.08, zt + 0.1], [0.086, 0.09, 0.09, 0.08], [0.106, 0.11, 0.11, 0.1],
                      "bronze", n=16))
    p.append(cyl(0.17, 0.03, loc=(0, 0, zt + 0.115), color="bronze", segs=24, scale=(0.9, 1, 1)))
    p.append(seppa(zt + 0.095, rx=0.09, ry=0.12, color="gold"))
    p.append(habaki(zt + 0.13, zt + 0.27, -0.13, 0.11, 0.075, color="gold"))
    curve = lambda t: 0.38 * t ** 2.6

    def W(t):
        w = lerp(0.2, 0.31, smoothstep(t / 0.78))
        return w * kissaki(t, 0.8, 1)
    p.append(katana_blade(z0=zt + 0.13, z1=zt + 2.35, width_fn=W, t0=0.08, t1=0.06, spine0=0.1, n=40, ridge=0.72,
                          curve_fn=curve, hamon=lambda t: 0.2 + 0.05 * math.sin(t * 30),
                          groove=lambda t: 0.45 * smoothstep(t / 0.05) * (1 - smoothstep((t - 0.55) / 0.1))))
    p.append(torus(0.06, 0.013, loc=(0, -0.11, zt - 0.06), rot=(0, 90, 0), color="cloth_red", seg=12, seg2=5))
    for k in range(6):
        a = 2 * math.pi * k / 6
        p.append(tube([(math.cos(a) * 0.012, -0.17 + math.sin(a) * 0.012, zt - 0.1),
                       (math.cos(a) * 0.03, -0.18 + math.sin(a) * 0.03, zt - 0.3)], [0.012, 0.007],
                      color="cloth_red", segs=5))
    p.append(cyl(0.026, 0.05, loc=(0, -0.17, zt - 0.09), color="gold", segs=10))
    katana_export(p, "Naginata of the Thousand", "Tool Handle: polearm-katana; main grip at pivot, shaft along +Z, "
                  "blade edge toward -Y. Sweeps hit all around.")


def severance():
    """Mythic. Depth Lord: The Mirror Legion. A near-straight mirror-polished blade whose hamon line is a
    thin white light (Neon) - the line that severs; a tsuba of broken mirror shards; black and silver
    mounts."""
    p = tsuka(same="wma_same_black", ito_col="cloth_grey", fit="silver", menuki="mirror")
    zt = 0.585
    p.append(cyl(0.12, 0.045, loc=(0, 0, zt), color="wma_lacquer_black", segs=24))
    import random as _r
    rnd = _r.Random(3)
    for k in range(9):
        a = 2 * math.pi * k / 9 + rnd.uniform(-0.1, 0.1)
        r1 = rnd.uniform(0.27, 0.36)
        w = 0.28
        a0, a1 = a - w / 2, a + w / 2
        tilt = rnd.uniform(-0.05, 0.05)
        p.append(tri_plate((math.cos(a0) * 0.1, math.sin(a0) * 0.1, zt), (math.cos(a1) * 0.1, math.sin(a1) * 0.1, zt),
                           (math.cos(a) * r1, math.sin(a) * r1, zt + tilt), 0.03, "mirror", name="shard"))
    p.append(seppa(zt - 0.03, color="silver"))
    p.append(seppa(zt + 0.03, color="silver"))
    p.append(habaki(0.61, 0.78, -0.125, 0.1, 0.074, color="silver"))
    hm = lambda t: 0.22 + 0.015 * math.sin(t * 9)
    b, F = katana_blade(z0=0.6, z1=4.05, sori=0.05, tk=0.86, body="wma_mirror_steel", ha="wma_hamon", hamon=hm,
                        ridge=0.7, info=True)
    p.append(b)
    for sd in (1, -1):
        p.append(tube(face_line(F, hm, sd, t0=0.02, t1=0.95), 0.0065, color="glow_white", segs=5))
    katana_export(p, "Severance", ROB + " _Glow = the white hamon line (Neon).")


BUILDERS = [
    ("Scrap_Katana", scrap_katana),
    ("Tape_Wrapped_Blade", tape_wrapped_blade),
    ("Moonwater_Katana", moonwater_katana),
    ("Paper_Crane_Blade", paper_crane_blade),
    ("Drying_Pole", drying_pole),
    ("Oar_of_Ganryu", oar_of_ganryu),
    ("Fox_Fire_Katana", fox_fire_katana),
    ("Naginata_of_the_Thousand", naginata_of_the_thousand),
    ("Severance", severance),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
