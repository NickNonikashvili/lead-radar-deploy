"""AFTERSKY (entry file, run standalone with: xvfb-run -a blender -b --factory-startup --python <this file>)
relics (Accessories/Relics): strange handheld trinkets, ~0.5-1.5 studs.
Pivot = centre of the object (Tool handle / inventory / world pickup)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalysts_shields_jewelry_common import *

CAT = CAT_REL
REL_NOTE = "Relic trinket: handheld Tool / inventory / world-pickup model. Pivot = object centre."
VIEW = (0.9, -1.3, 0.7)
D("csj_wax_black", "wax", "1d191d")
D("csj_sticker", "paper", "c9b05c")


def rel_export(p, name, notes, view=VIEW, extra=""):
    export_ex(p, name, CAT, origin="center", roblox=REL_NOTE + extra, notes=notes, view=view)


# ------------------------------------------------------------------------------------------
def paper_star():
    p = []
    # puffy origami "lucky star": tips are thin, valleys puffed
    levels = [(-0.165, None), (-0.145, (0.07, 0.065)), (-0.11, (0.18, 0.16)), (-0.06, (0.3, 0.2)), (0.0, (0.39, 0.205)),
              (0.06, (0.3, 0.2)), (0.11, (0.18, 0.16)), (0.145, (0.07, 0.065)), (0.165, None)]
    secs = []
    for z, rr in levels:
        if rr is None:
            secs.append([(0.0, 0.0, z)])
            continue
        ro, ri = rr
        pts = []
        for i in range(10):
            a = math.radians(90 + 36 * i)
            r = ro if i % 2 == 0 else ri
            pts.append((math.cos(a) * r, math.sin(a) * r, z))
        secs.append(pts)
    star = loft_outlines(secs, color="paper", name="star", hard=True)
    add_noise(star, 0.006, scale=8.0, seed=2)
    p.append(star)
    # fold lines of the paper strip across each face (thin raised creases)
    for i in range(5):
        a = math.radians(90 + 72 * i)
        for sz in (-1, 1):
            c0 = (math.cos(a + 0.63) * 0.19, math.sin(a + 0.63) * 0.19, sz * 0.06)
            c1 = (math.cos(a - 0.63) * 0.19, math.sin(a - 0.63) * 0.19, sz * 0.06)
            mid = (0.0, 0.0, sz * 0.155)
            p.append(tube([c0, (c0[0] * 0.5, c0[1] * 0.5, sz * 0.12), mid], radius=0.004, segs=4, smooth=2,
                          color="csj_scrap_paper", name="crease"))
    # thread loop through the top point
    p.append(torus(0.07, 0.007, loc=(0.0, 0.42, 0.0), rot=(0, 90, 0), color="burlap", seg=16, seg2=4))
    for o in p:                                  # stand it up, face toward -Y, thread loop on top
        move(o, rot=(90, 0, 0))
    rel_export(p, "Paper_Star", "Uncommon. A puffy origami lucky star folded from a strip of Dryad Paper, with a "
                                "thread loop. ~0.85 studs.")


# ------------------------------------------------------------------------------------------
def lung_lobe(side, left=False):
    ob = sphere(1.0, segs=28, rings=18, color="csj_lead", name="lobe")
    for v in ob.data.vertices:
        x, y, z = v.co
        t = (z + 1) / 2                              # 0 bottom .. 1 apex
        w = 0.22 * (1.0 - 0.45 * t ** 1.3)
        d = 0.16 * (1.0 - 0.35 * t ** 1.3)
        xx = x * w
        if xx * side < 0:                            # flattened inner (mediastinal) face
            xx *= 0.4
        zz = z * 0.34
        if z < -0.55:                                # concave base sitting on the diaphragm
            zz = -0.34 * 0.55 - (z + 0.55) * 0.12
        if left and xx * side < 0.02 and y < 0 and -0.6 < z < 0.1:   # cardiac notch
            xx *= 0.55
        v.co = Vector((xx + side * 0.2, y * d, zz))
    ob.data.update()
    add_noise(ob, 0.008, scale=6.0, seed=3 if left else 4)
    return ob


def lead_lungs():
    p = []
    p.append(lung_lobe(-1, left=False))
    p.append(lung_lobe(1, left=True))
    # fissure lines cast into the lobes
    for side, pts in ((-1, [(-0.36, -0.06, 0.08), (-0.25, -0.13, -0.02), (-0.12, -0.12, -0.1)]),
                      (-1, [(-0.36, -0.05, -0.12), (-0.26, -0.13, -0.16), (-0.14, -0.11, -0.2)]),
                      (1, [(0.35, -0.06, 0.12), (0.24, -0.13, -0.04), (0.12, -0.1, -0.16)])):
        p.append(tube(pts, radius=0.007, segs=5, smooth=3, color="csj_lead", name="fissure"))
    # trachea with cartilage rings, splitting into bronchi
    p.append(tube([(0, 0.02, 0.56), (0, 0.02, 0.3), (0, 0.02, 0.2)], radius=0.045, segs=12, color="csj_lead",
                  name="trachea"))
    for i in range(7):
        p.append(torus(0.048, 0.01, loc=(0, 0.02, 0.24 + i * 0.045), color="csj_lead", seg=14, seg2=4))
    for sx in (-1, 1):
        p.append(tube([(0, 0.02, 0.21), (sx * 0.07, 0.02, 0.17), (sx * 0.14, 0.01, 0.1), (sx * 0.17, 0.0, 0.05)],
                      radius=[0.042, 0.036, 0.03, 0.026], segs=10, smooth=3, color="csj_lead", name="bronchus"))
    # avalanche-core stone set at the fork + hanging ring at the top
    p.append(lathe([(0.0, 0.0), (0.05, 0.0), (0.055, 0.03), (0.04, 0.04), (0.0, 0.035)], segs=14, rot=(90, 0, 0),
                   loc=(0, -0.04, 0.2), color="csj_lead"))
    p.append(facet_gem(0.04, rot=(90, 0, 0), loc=(0, -0.075, 0.2), color="csj_moonstone", n=8))
    p.append(torus(0.05, 0.012, loc=(0, 0.02, 0.62), rot=(0, 90, 0), color="csj_lead", seg=14, seg2=5))
    rel_export(p, "Lead_Lungs", "Rare. A pair of lungs cast in dull lead (fissures, trachea rings, cardiac notch) "
                                "with a pale Avalanche Core stone at the fork. Heavy. ~0.9 studs.")


# ------------------------------------------------------------------------------------------
def dome_z(x, y, a=0.42, b=0.33, c=0.2):
    q = 1 - (x / a) ** 2 - (y / b) ** 2
    return c * math.sqrt(max(q, 0.0))


def dome_plate(outline, color, lift=0.018, sink=0.012, a=0.42, b=0.33, c=0.2, name="scute"):
    bm = bmesh.new()
    cx = sum(x for x, y in outline) / len(outline)
    cy = sum(y for x, y in outline) / len(outline)
    top = [bm.verts.new((x, y, dome_z(x, y, a, b, c) + lift)) for x, y in outline]
    bot = [bm.verts.new((x, y, dome_z(x, y, a, b, c) - sink)) for x, y in outline]
    ct = bm.verts.new((cx, cy, dome_z(cx, cy, a, b, c) + lift * 1.15))
    cb = bm.verts.new((cx, cy, dome_z(cx, cy, a, b, c) - sink))
    n = len(outline)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((ct, top[i], top[j]))
        bm.faces.new((cb, bot[j], bot[i]))
        bm.faces.new((top[i], bot[i], bot[j], top[j]))
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=True)


def shrink(pts, f):
    cx = sum(x for x, y in pts) / len(pts)
    cy = sum(y for x, y in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


def hexo(cx, cy, w, h):
    return [(cx + w / 2, cy), (cx + w / 4, cy + h / 2), (cx - w / 4, cy + h / 2), (cx - w / 2, cy),
            (cx - w / 4, cy - h / 2), (cx + w / 4, cy - h / 2)]


def tortoise_shell_charm():
    p = []
    a, b, c = 0.42, 0.33, 0.2
    base = sphere(1.0, segs=36, rings=18, color="chitin", name="dome")
    for v in base.data.vertices:
        x, y, z = v.co
        v.co = Vector((x * a * 0.995, y * b * 0.995, max(z, -0.05) * c * 0.98))
    base.data.update()
    p.append(base)
    p.append(slab(superellipse(a * 0.9, b * 0.86, 2.3, 32), 0.03, loc=(0, 0, -0.02), color="horn", name="plastron"))
    plates = []
    for i, y in enumerate((-0.235, -0.12, 0.0, 0.12, 0.235)):           # vertebrals
        plates.append(hexo(0, y, 0.15, 0.12))
    for sx in (-1, 1):                                                 # costals
        for y in (-0.17, -0.058, 0.058, 0.17):
            plates.append([(sx * 0.09 if xx * sx < 0 else xx, yy) for xx, yy in hexo(sx * 0.18, y, 0.17, 0.115)])
    for pl in plates:
        p.append(dome_plate(shrink(pl, 0.88), "csj_tortoiseshell", lift=0.016))
        p.append(dome_plate(shrink(pl, 0.5), "csj_tortoiseshell", lift=0.026, name="growth"))
    nM = 26                                                            # marginals round the rim
    for k in range(nM):
        t0 = 2 * math.pi * (k + 0.06) / nM
        t1 = 2 * math.pi * (k + 0.94) / nM
        ring = []
        for (t, r) in ((t0, 0.985), (t1, 0.985), (t1, 0.82), (t0, 0.82)):
            ring.append((math.cos(t) * a * r, math.sin(t) * b * r))
        q = [ring[0], ((ring[0][0] + ring[1][0]) / 2, (ring[0][1] + ring[1][1]) / 2), ring[1], ring[2],
             ((ring[2][0] + ring[3][0]) / 2, (ring[2][1] + ring[3][1]) / 2), ring[3]]
        p.append(dome_plate(q, "csj_tortoiseshell", lift=0.014, sink=0.02, name="marginal"))
    # braided cord through the front marginal: hanging loop, jade bead, tassel off the tail
    fy = -b * 0.93
    p.append(torus(0.018, 0.008, loc=(0, fy, 0.03), rot=(0, 90, 0), color="csj_brass", seg=12, seg2=4))
    loop = [(0.0, fy, 0.04), (0.03, fy - 0.08, 0.12), (0.06, fy - 0.12, 0.3), (0.0, fy - 0.14, 0.42),
            (-0.06, fy - 0.12, 0.3), (-0.03, fy - 0.08, 0.12), (0.0, fy, 0.04)]
    for ph in (0, 1):
        p.append(tube([(x + (0.008 if ph else -0.008), y, z) for x, y, z in loop], radius=0.011, segs=6, smooth=4,
                      color="cloth_red", name="cord"))
    p.append(sphere(0.045, loc=(0.0, fy - 0.1, 0.17), segs=16, rings=10, color="csj_jade", name="bead"))
    ty = b * 0.95
    p.append(tube([(0, ty, 0.02), (0, ty + 0.05, -0.02), (0, ty + 0.08, -0.06)], radius=0.012, segs=6, smooth=2,
                  color="cloth_red"))
    p.append(lathe([(0.0, 0.0), (0.03, -0.01), (0.026, -0.04), (0.0, -0.05)], segs=10, loc=(0, ty + 0.08, -0.06),
                   color="cloth_red"))
    rnd = random.Random(4)
    for i in range(10):
        ang = 2 * math.pi * i / 10
        dx, dz = math.cos(ang) * 0.016, math.sin(ang) * 0.016
        p.append(tube([(dx, ty + 0.08 + dz * 0.3, -0.1), (dx * 1.5, ty + 0.09 + dz, -0.18),
                       (dx * 1.8, ty + 0.1 + dz, -0.27 - rnd.uniform(0, 0.03))],
                      radius=[0.007, 0.006, 0.004], segs=4, color="cloth_red", name="tassel"))
    rel_export(p, "Tortoise_Shell_Charm", "Rare. A small tortoise carapace with raised horn scutes (growth rings), "
                                          "a braided cord loop with a jade bead and a tassel. ~0.85 studs.",
               view=(0.8, -1.2, 0.9))


# ------------------------------------------------------------------------------------------
def ink_vial():
    p = []
    F = 1.35
    def L(prof):
        return [(r * F, z * F) for r, z in prof]
    glass = [(0.0, 0.0), (0.13, 0.0), (0.17, 0.035), (0.19, 0.14), (0.185, 0.3), (0.16, 0.36), (0.085, 0.41),
             (0.066, 0.45), (0.066, 0.54), (0.085, 0.56), (0.085, 0.6), (0.06, 0.605), (0.0, 0.605)]
    p.append(lathe(L(glass), segs=32, color="csj_ink_glass", name="vial"))
    p.append(lathe(L([(0.0, 0.03), (0.12, 0.03), (0.155, 0.055), (0.172, 0.14), (0.17, 0.27), (0.165, 0.29),
                      (0.1, 0.298), (0.0, 0.3)]), segs=32, color="csj_ink_liquid", name="ink"))
    # unwritten ink rising like smoke inside the glass
    for k, ph in enumerate((0.0, 2.1, 4.2)):
        pts = []
        for i in range(10):
            t = i / 9
            a = ph + t * 4.0
            r = 0.04 + 0.06 * math.sin(t * math.pi)
            pts.append((math.cos(a) * r * F, math.sin(a) * r * F, (0.29 + 0.17 * t) * F))
        p.append(tube(pts, radius=[0.016 * F * (1 - 0.85 * i / 9) for i in range(10)], segs=6, smooth=2,
                      color="ink", name="tendril"))
    # cork, black wax seal with drips, brass wire collar, blank paper tag
    p.append(lathe(L([(0.0, 0.5), (0.055, 0.5), (0.062, 0.6), (0.068, 0.66), (0.0, 0.66)]), segs=16,
                   color="csj_cork", name="cork"))
    p.append(lathe(L([(0.0, 0.655), (0.08, 0.65), (0.095, 0.62), (0.092, 0.58), (0.08, 0.56), (0.07, 0.66),
                      (0.0, 0.685)]), segs=24, color="csj_wax_black", name="wax"))
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        Ld = 0.04 + 0.03 * (k % 3)
        p.append(tube([(math.cos(a) * 0.088 * F, math.sin(a) * 0.088 * F, 0.58 * F),
                       (math.cos(a) * 0.083 * F, math.sin(a) * 0.083 * F, (0.58 - Ld) * F)],
                      radius=[0.012 * F, 0.009 * F], segs=6, color="csj_wax_black", name="drip"))
        p.append(sphere(0.011 * F, loc=(math.cos(a) * 0.082 * F, math.sin(a) * 0.082 * F, (0.58 - Ld) * F), segs=8,
                        rings=5, color="csj_wax_black"))
    for z in (0.47, 0.5):
        p.append(torus(0.07 * F, 0.006 * F, loc=(0, 0, z * F), color="csj_brass", seg=20, seg2=4))
    p.append(tube([(0.07 * F, -0.01, 0.48 * F), (0.11 * F, -0.04 * F, 0.42 * F), (0.15 * F, -0.06 * F, 0.33 * F)],
                  radius=0.004 * F, segs=4, smooth=3, color="burlap"))
    tag = slab(rrect(0.1 * F, 0.15 * F, 0.012, 2), 0.005, color="csj_kraft", name="tag")
    move(tag, rot=(90, 0, 30), loc=(0.17 * F, -0.07 * F, 0.27 * F))
    p.append(tag)
    p.append(cyl(0.009, 0.006, loc=(0.152 * F, -0.06 * F, 0.31 * F), rot=(90, 0, 30), color="csj_brass", segs=8))
    rel_export(p, "Ink_Vial", "Rare. Glass vial (_Glass mesh) of Unwritten Ink with tendrils rising out of the "
                              "surface; cork under a dripping black wax seal, brass wire collar, blank kraft tag. "
                              "~0.9 studs.")


# ------------------------------------------------------------------------------------------
def glass_heart():
    p = []
    H = 0.72
    outline = heart_pts(H, 48)
    secs = []
    T = 0.2
    for i in range(11):
        u = -1 + 2 * i / 10
        s = math.sqrt(max(0.0, 1 - u * u)) ** 0.55
        if s < 0.05:
            secs.append([(0.0, u * T, 0.0)])
            continue
        secs.append([(x * s, u * T, z * s) for x, z in outline])
    heart = loft_outlines(secs, color="csj_rose_glass", name="heart")
    p.append(heart)
    # fracture plane + bubbles inside
    rnd = random.Random(5)
    crack = []
    for i in range(14):
        a = 2 * math.pi * i / 14
        r = 0.16 * (1 + rnd.uniform(-0.45, 0.35))
        crack.append((math.cos(a) * r, math.sin(a) * r * 1.2))
    cr = slab(crack, 0.004, color="frost", name="crack")
    move(cr, rot=(65, 20, 30), loc=(0.04, 0.0, 0.03))
    p.append(cr)
    for i in range(3):
        a = 2 * math.pi * i / 3 + 0.4
        q = slab([(0, 0), (0.08, 0.015), (0.16, -0.01), (0.09, -0.02)], 0.003, color="frost")
        move(q, rot=(70, 10, math.degrees(a)), loc=(0.04, 0.0, 0.03))
        p.append(q)
    for i in range(7):
        p.append(sphere(rnd.uniform(0.006, 0.014), loc=(rnd.uniform(-0.15, 0.15), rnd.uniform(-0.07, 0.07),
                                                         rnd.uniform(-0.15, 0.18)), segs=6, rings=4, color="frost"))
    # silver filigree band round the edge, cap at the cleft with a ruby, bail ring
    rim = [(x * 1.03, z * 1.03) for x, z in outline]
    band = loop_sweep(rim, 0.013, seg2=6, rot=(90, 0, 0), color="csj_silver", name="rim")
    p.append(band)
    top = max(z for x, z in outline)
    cleft_z = [z for x, z in outline if abs(x) < 0.02 and z > 0]
    cz = max(cleft_z) if cleft_z else top * 0.6
    for sx in (-1, 1):
        p.append(tube([(sx * 0.03, -0.02, cz + 0.01), (sx * 0.11, -0.12, cz + 0.06), (sx * 0.2, -0.1, top - 0.02)],
                      radius=0.008, segs=5, smooth=3, color="csj_silver", name="filigree"))
        p.append(tube([(sx * 0.03, 0.02, cz + 0.01), (sx * 0.11, 0.12, cz + 0.06), (sx * 0.2, 0.1, top - 0.02)],
                      radius=0.008, segs=5, smooth=3, color="csj_silver", name="filigree"))
    p.append(lathe([(0.0, cz - 0.04), (0.05, cz - 0.02), (0.065, cz + 0.03), (0.04, cz + 0.07), (0.0, cz + 0.08)],
                   segs=16, color="csj_silver", name="cap"))
    p.append(cabochon(0.022, 0.016, loc=(0, -0.058, cz + 0.025), rot=(90, 0, 0), color="ruby"))
    p.append(torus(0.04, 0.01, loc=(0, 0, cz + 0.12), rot=(0, 90, 0), color="csj_silver", seg=14, seg2=5))
    rel_export(p, "Glass_Heart", "Epic. A clear, faintly rose glass heart (_Glass mesh) with a fracture running "
                                 "through it, bound in silver filigree with a ruby-set cap and bail. ~0.8 studs.",
               view=(0.7, -1.3, 0.45))


# ------------------------------------------------------------------------------------------
def hares_foot():
    p = []
    nodes = [(0, 0.0, 0.3), (0, 0.0, 0.12), (0, -0.03, -0.08), (0, -0.08, -0.27), (0, -0.15, -0.4), (0, -0.2, -0.45)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]
    radii = [(0.085, 0.085), (0.1, 0.095), (0.09, 0.085), (0.08, 0.07), (0.07, 0.055), (0.05, 0.04)]
    foot = skin_body(nodes, edges, radii, color="csj_hare_fur", subdiv=2, lumpy=0.018, name="foot")
    p.append(foot)
    rnd = random.Random(9)
    for i in range(4):                                     # toe pads and claws
        x = -0.045 + i * 0.03
        p.append(sphere(0.03, loc=(x, -0.2, -0.45), segs=10, rings=6, color="csj_hare_fur"))
        cl = cone(0.012, 0.06, segs=6, color="horn", name="claw")
        aim_z(cl, (x * 1.1, -0.25, -0.48), (x * 0.5, -1.0, -0.6))
        p.append(cl)
    for i in range(34):                                    # fur tufts breaking the silhouette
        t = rnd.uniform(0.0, 1.0)
        z = 0.22 - 0.62 * t
        a = rnd.uniform(0, 2 * math.pi)
        r = 0.08 - 0.02 * t
        base = Vector((math.cos(a) * r, -0.12 * t ** 1.5 + math.sin(a) * r * 0.9, z))
        d = Vector((math.cos(a), math.sin(a), -0.6)).normalized()
        p.append(tube([tuple(base), tuple(base + d * 0.03 + Vector((0, 0, -0.01))), tuple(base + d * 0.055 +
                                                                                       Vector((0, 0, -0.03)))],
                      radius=[0.014, 0.009, 0.002], segs=4, smooth=2, color="csj_hare_fur" if i % 3 else "fur_white",
                      name="tuft"))
    # ornate silver cap with bead rings and a topaz, bail, split ring and a short chain
    p.append(lathe([(0.08, 0.2), (0.105, 0.22), (0.11, 0.28), (0.1, 0.34), (0.075, 0.38), (0.04, 0.405), (0.0, 0.41)],
                   segs=24, color="csj_silver", name="cap"))
    for z, r in ((0.215, 0.107), (0.3, 0.108)):
        for k in range(22):
            a = 2 * math.pi * k / 22
            p.append(sphere(0.008, loc=(math.cos(a) * r, math.sin(a) * r, z), segs=6, rings=4, color="csj_silver"))
    p.append(torus(0.026, 0.008, loc=(0, -0.105, 0.27), rot=(90, 0, 0), color="csj_silver", seg=14, seg2=4))
    p.append(facet_gem(0.022, loc=(0, -0.11, 0.27), rot=(90, 0, 0), color="topaz", n=10))
    p.append(torus(0.026, 0.008, loc=(0, 0, 0.43), rot=(0, 90, 0), color="csj_silver", seg=12, seg2=4))
    p += chain([(0, 0, 0.45), (0.02, 0, 0.56)], link_len=0.045, wire=0.006, color="csj_silver", smooth_n=0)
    p.append(torus(0.075, 0.009, loc=(0.03, 0, 0.64), rot=(90, 0, 10), color="csj_steel", seg=24, seg2=5))
    rel_export(p, "Hares_Foot", "Epic. A lucky hare's foot (soft grey-brown fur, toe pads, claws) in an ornate "
                                "silver cap with bead rings and a topaz socket, on a short chain and split ring. "
                                "~1.15 studs.", view=(0.9, -1.3, 0.45))


# ------------------------------------------------------------------------------------------
def wishbone():
    p = []
    for sx in (-1, 1):
        arm = [(sx * 0.0, 0.0, 0.3), (sx * 0.07, 0.0, 0.2), (sx * 0.15, 0.015, 0.02), (sx * 0.22, 0.035, -0.17),
               (sx * 0.26, 0.05, -0.33), (sx * 0.27, 0.055, -0.4)]
        p.append(tube(arm, radius=[0.05, 0.038, 0.028, 0.026, 0.03, 0.035], segs=10, smooth=4, flat=0.75,
                      color="bone", name="arm"))
        tip = Vector(arm[-1])
        d = (Vector(arm[-1]) - Vector(arm[-2])).normalized()
        cap = lathe([(0.0, -0.02), (0.045, -0.015), (0.05, 0.03), (0.042, 0.06), (0.0, 0.07)], segs=16,
                    color="csj_gold", name="tipcap")
        aim_z(cap, tuple(tip - d * 0.01), d)
        p.append(cap)
        for i in range(2):
            t = torus(0.05, 0.007, seg=16, seg2=4, color="csj_gold")
            aim_z(t, tuple(tip - d * (0.03 + 0.025 * i)), d)
            p.append(t)
    # hypocleidium (flat process at the joint) + gold binding, diamond, star charm
    p.append(tube([(0, 0.0, 0.29), (0, -0.01, 0.38), (0, -0.015, 0.44)], radius=[0.05, 0.035, 0.025], flat=0.5,
                  segs=10, smooth=2, color="bone", name="hypocleidium"))
    for i in range(4):
        p.append(torus(0.058 - 0.004 * i, 0.007, loc=(0, 0.0, 0.25 + i * 0.022), scale=(1, 0.7, 1),
                       color="csj_gold", seg=18, seg2=4))
    p.append(lathe([(0.0, 0.0), (0.035, 0.0), (0.04, 0.02), (0.0, 0.025)], segs=14, rot=(90, 0, 0),
                   loc=(0, -0.035, 0.3), color="csj_gold"))
    p.append(facet_gem(0.024, rot=(90, 0, 0), loc=(0, -0.06, 0.3), color="diamond", n=10))
    p.append(torus(0.022, 0.006, loc=(0, 0.0, 0.215), rot=(0, 90, 0), color="csj_gold", seg=12, seg2=4))
    st = slab(star_pts(5, 0.06, 0.025), 0.014, rot=(90, 0, 0), loc=(0, 0.0, 0.14), color="csj_gold", name="starcharm")
    p.append(st)
    p.append(cyl_between((0, 0, 0.2), (0, 0, 0.19), 0.006, color="csj_gold", segs=6))
    rel_export(p, "Wishbone", "Epic. An unbroken wishbone with gold-capped tips, the joint bound in gold wire "
                              "and set with a small diamond, a tiny gold star hanging from it. ~0.85 studs.",
               view=(0.6, -1.3, 0.35))


# ------------------------------------------------------------------------------------------
def train_relief():
    parts = []
    parts.append(box((0.12, 0.012, 0.045), loc=(0.0, 0, 0.0), color="csj_silver_dark"))
    parts.append(box((0.045, 0.012, 0.07), loc=(0.07, 0, 0.012), color="csj_silver_dark"))
    parts.append(box((0.018, 0.012, 0.04), loc=(-0.04, 0, 0.04), color="csj_silver_dark"))
    for x in (-0.04, 0.0, 0.06):
        parts.append(cyl(0.016, 0.014, loc=(x, 0, -0.03), rot=(90, 0, 0), color="csj_silver_dark", segs=10))
    parts.append(box((0.15, 0.012, 0.006), loc=(0.01, 0, -0.05), color="csj_silver_dark"))
    return parts


def broken_watch_312():
    p = []
    R = 0.29
    loc = []        # local: face +Z, up +Y
    case = lathe([(0.0, -0.07), (0.18, -0.075), (R - 0.01, -0.05), (R, -0.02), (R, 0.035), (R - 0.012, 0.05),
                  (0.0, 0.05)], segs=48, color="csj_silver", name="case")
    add_noise(case, 0.004, scale=12.0, seed=2)
    loc.append(case)
    loc.append(torus(R - 0.012, 0.016, loc=(0, 0, 0.045), color="csj_silver", seg=48, seg2=6, name="bezel"))
    loc.append(cyl(R - 0.03, 0.01, loc=(0, 0, 0.045), color="csj_dial_enamel", segs=48, name="dial"))
    for k in range(60):
        a = math.pi / 2 - 2 * math.pi * k / 60
        if k % 5 == 0:
            b = box((0.04 if k % 15 == 0 else 0.028, 0.011, 0.004), loc=(R - 0.07, 0, 0.052), color="ink")
        else:
            b = box((0.009, 0.004, 0.003), loc=(R - 0.06, 0, 0.052), color="ink")
        move(b, rot=(0, 0, math.degrees(a)))
        loc.append(b)
    loc.append(torus(0.045, 0.003, loc=(0, -0.1, 0.052), color="ink", seg=20, seg2=4))

    def hand(length, w, ang, z):
        out = slab([(0.0, -0.03), (w, 0.0), (w * 0.6, length * 0.7), (w * 1.7, length * 0.78), (0.0, length),
                    (-w * 1.7, length * 0.78), (-w * 0.6, length * 0.7), (-w, 0.0)], 0.005, color="csj_blued",
                   name="hand")
        move(out, rot=(0, 0, -ang), loc=(0, 0, z))
        return out
    loc.append(hand(0.14, 0.011, 96.0, 0.056))         # 3:12 - hour hand
    loc.append(hand(0.21, 0.008, 72.0, 0.062))         # minute hand
    loc.append(cyl(0.014, 0.014, loc=(0, 0, 0.064), color="csj_blued", segs=10))
    sec = slab([(0.0, 0.0), (0.004, 0.0), (0.003, 0.15), (0.0, 0.16), (-0.003, 0.15), (-0.004, 0.0)], 0.004,
               color="csj_blued", name="sechand")       # snapped seconds hand, fallen across the dial
    move(sec, rot=(8, 0, 140), loc=(0.05, -0.04, 0.06))
    loc.append(sec)
    # shattered crystal: radial shards, one missing, one lifted
    prof = [(0.012, 0.1), (0.15, 0.093), (R - 0.04, 0.07), (R - 0.025, 0.05), (R - 0.03, 0.045), (R - 0.045, 0.063),
            (0.15, 0.085), (0.012, 0.092)]
    rnd = random.Random(312)
    a0 = 0.0
    cuts = [0, 48, 101, 147, 202, 251, 300, 360]
    for i in range(len(cuts) - 1):
        if i == 2:
            continue                                    # missing shard
        sh = revolve(prof, segs=8, arc=(cuts[i] + 1.5, cuts[i + 1] - 1.5), color="csj_clear_glass", name="shard")
        if i == 5:
            move(sh, rot=(4, -6, 0), loc=(0, 0, 0.012))
        p_rot = rnd.uniform(-1.5, 1.5)
        move(sh, rot=(0, 0, p_rot))
        loc.append(sh)
    # crown, bow and a snapped chain
    loc.append(cyl(0.032, 0.05, loc=(0, R + 0.015, 0), rot=(90, 0, 0), color="csj_silver", segs=12))
    loc.append(lathe2([(0.0, 0.0), (0.045, 0.0), (0.048, 0.022), (0.045, 0.044), (0.0, 0.044)], segs=24,
                      rot=(-90, 0, 0), loc=(0, R + 0.04, 0), fn=lambda th, r, z: r * (1 + 0.07 * (math.cos(18 * th) > 0)),
                      color="csj_silver", name="crown"))
    loc.append(torus(0.09, 0.013, loc=(0, R + 0.06, 0), rot=(0, 0, -15), arc=210, color="csj_silver", seg=24, seg2=6,
                     name="bow"))
    ch = chain([(0.0, R + 0.15, 0.0), (0.06, R + 0.2, -0.02), (0.16, R + 0.18, -0.03), (0.22, R + 0.1, -0.03)],
               link_len=0.06, wire=0.009, color="csj_silver", smooth_n=4)
    loc += ch
    brk = torus(0.02, 0.008, arc=260, seg=12, seg2=4, color="csj_silver", name="brokenlink")
    move(brk, rot=(0, 90, 30), loc=(0.235, R + 0.07, -0.03))
    loc.append(brk)
    # hunter lid torn half off its hinge, train engraved inside
    lid = [lathe([(0.0, 0.0), (R - 0.01, 0.0), (R, 0.015), (R - 0.025, 0.045), (0.0, 0.055)], segs=40,
                 color="csj_silver", name="lid")]
    lid.append(torus(R - 0.04, 0.007, loc=(0, 0, -0.002), color="csj_silver_dark", seg=40, seg2=4))
    for o in train_relief():
        move(o, rot=(-90, 0, 0), scale=(1.4, 1.4, 1.4))
        move(o, loc=(0, 0, -0.004))
        lid.append(o)
    for o in lid:
        move(o, loc=(R, 0, 0))
        move(o, rot=(0, 180, 0))
        move(o, rot=(0, 52, 0))
        move(o, rot=(-14, 0, 0))
        move(o, loc=(-R, -0.03, 0.05))
    loc += lid
    for o in loc:
        move(o, rot=(72, 0, 0))
    p += loc
    rel_export(p, "Broken_Watch_3_12", "Legendary. A dented silver railway pocket watch stopped at 3:12: shattered "
                                       "crystal (_Glass shards, one missing), snapped seconds hand, hunter lid "
                                       "twisted half off its hinge with a locomotive engraved inside, broken chain. "
                                       "~0.75 studs.", view=(0.6, -1.3, 0.55))


# ------------------------------------------------------------------------------------------
def night_shift_thermos():
    p = []
    body = lathe([(0.0, 0.0), (0.15, 0.0), (0.165, 0.015), (0.168, 0.06), (0.17, 0.4), (0.168, 0.78), (0.15, 0.82),
                  (0.13, 0.85), (0.0, 0.85)], segs=40, color="csj_thermos_green", name="body")
    add_noise(body, 0.005, scale=5.0, seed=6)
    p.append(body)
    p.append(lathe([(0.0, -0.005), (0.16, -0.005), (0.173, 0.02), (0.173, 0.07), (0.16, 0.075), (0.0, 0.075)],
                   segs=40, color="csj_steel", name="foot"))
    for z in (0.09, 0.105):
        p.append(torus(0.171, 0.004, loc=(0, 0, z), color="csj_steel", seg=40, seg2=4))
    p.append(lathe([(0.12, 0.8), (0.142, 0.82), (0.142, 0.88), (0.12, 0.9)], segs=32, color="csj_steel", name="neck"))
    # cup lid with grip ridges, stopper cap on top
    cup = lathe2([(0.0, 0.87), (0.17, 0.87), (0.178, 0.9), (0.178, 1.07), (0.17, 1.09), (0.0, 1.09)], segs=48,
                 color="csj_steel", name="cup",
                 fn=lambda th, r, z: r * (1 + 0.012 * (math.cos(24 * th) > 0.3)) if 0.93 < z < 1.05 else r)
    p.append(cup)
    p.append(torus(0.176, 0.006, loc=(0, 0, 1.08), color="csj_steel", seg=40, seg2=4))
    # wire carry handle on two collars
    for z in (0.3, 0.68):
        p.append(torus(0.174, 0.012, loc=(0, 0, z), color="csj_steel", seg=40, seg2=5))
        p.append(box((0.05, 0.05, 0.05), loc=(0.185, 0, z), color="csj_steel", bevel=0.01))
    hd = [(0.19, 0, 0.3), (0.29, 0, 0.36), (0.31, 0, 0.5), (0.29, 0, 0.62), (0.19, 0, 0.68)]
    p.append(tube(hd, radius=0.018, segs=8, smooth=4, color="csj_steel", name="handle"))
    p.append(tube([(0.3, 0, 0.42), (0.31, 0, 0.5), (0.3, 0, 0.58)], radius=0.03, segs=10, smooth=2,
                  color="plastic_black", name="handlegrip"))
    # faded star sticker and a strip of blank tape
    st = slab(star_pts(5, 0.06, 0.026), 0.004, color="csj_sticker", name="sticker")
    move(st, rot=(90, 0, 0), loc=(-0.04, -0.17, 0.52))
    move(st, rot=(0, 0, -25))
    p.append(st)
    tp = slab(rrect(0.16, 0.05, 0.005, 2), 0.004, color="tape_grey", name="tape")
    move(tp, rot=(90, 0, 0), loc=(0.0, -0.171, 0.3))
    move(tp, rot=(0, 0, 18))
    p.append(tp)
    rel_export(p, "Night_Shift_Thermos", "Legendary. Wren's dented hammertone-green steel vacuum flask: brushed cup "
                                         "lid with grip ridges, wire carry handle, a faded star sticker and a strip "
                                         "of blank tape. ~1.1 studs.", view=(0.8, -1.3, 0.5))


# ------------------------------------------------------------------------------------------
def fallen_star_setting():
    p = []
    p.append(lathe([(0.0, -0.42), (0.2, -0.42), (0.22, -0.39), (0.17, -0.35), (0.07, -0.3), (0.05, -0.22),
                    (0.06, -0.16), (0.12, -0.13), (0.2, -0.1), (0.22, -0.06), (0.0, -0.06)], segs=32,
                   color="csj_silver_dark", name="foot"))
    p.append(torus(0.215, 0.014, loc=(0, 0, -0.07), color="csj_silver_dark", seg=40, seg2=5))
    # star fragment: jagged cluster of glowing crystal
    rnd = random.Random(7)
    for (dx, dy, h, r, tx, ty) in ((0.0, 0.0, 0.55, 0.11, 0, 0), (0.06, 0.03, 0.34, 0.07, 22, -12),
                                   (-0.06, -0.02, 0.38, 0.075, -18, 14), (0.02, -0.06, 0.28, 0.06, 10, 28)):
        c = lathe([(0.0, -h * 0.35), (r, -h * 0.1), (r * 0.9, h * 0.3), (0.0, h * 0.65)], segs=5, color="glow_star",
                  name="fragment")
        move(c, rot=(tx, ty, rnd.uniform(0, 70)), loc=(dx, dy, 0.16))
        p.append(c)
    # six claws gripping the fragment
    for k in range(6):
        a = math.radians(60 * k + 10)
        c, s = math.cos(a), math.sin(a)
        pts = [(c * 0.19, s * 0.19, -0.07), (c * 0.2, s * 0.2, 0.04), (c * 0.15, s * 0.15, 0.16), (c * 0.1, s * 0.1, 0.24)]
        p.append(tube(pts, radius=[0.026, 0.022, 0.017, 0.012], segs=7, smooth=3, color="csj_silver_dark",
                      name="claw"))
        tip = cone(0.016, 0.06, segs=6, color="csj_silver_dark")
        aim_z(tip, (c * 0.085, s * 0.085, 0.26), (-c, -s, 0.6))
        p.append(tip)
    # five starshards in bezels round the cup
    for k in range(5):
        a = math.radians(72 * k + 40)
        c, s = math.cos(a), math.sin(a)
        p.append(torus(0.024, 0.008, loc=(c * 0.215, s * 0.215, -0.04), rot=(0, 90, math.degrees(a)),
                       color="csj_silver_dark", seg=12, seg2=4))
        sh = lathe([(0.0, -0.025), (0.016, 0.0), (0.0, 0.025)], segs=4, color="glow_stardust", name="starshard")
        aim_z(sh, (c * 0.225, s * 0.225, -0.04), (c, s, 0))
        p.append(sh)
    rel_export(p, "Fallen_Star_Setting", "Mythic. A glowing fragment of a fallen star (_Glow) gripped by six "
                                         "blackened-silver claws on a turned foot, five small starshards set round "
                                         "the cup. ~0.95 studs.", extra=" Star fragment + shards = _Glow meshes (Neon).")


BUILDERS = [
    ("Paper_Star", paper_star),
    ("Lead_Lungs", lead_lungs),
    ("Tortoise_Shell_Charm", tortoise_shell_charm),
    ("Ink_Vial", ink_vial),
    ("Glass_Heart", glass_heart),
    ("Hares_Foot", hares_foot),
    ("Wishbone", wishbone),
    ("Broken_Watch_3_12", broken_watch_312),
    ("Night_Shift_Thermos", night_shift_thermos),
    ("Fallen_Star_Setting", fallen_star_setting),
]

K.run_batch(BUILDERS)
