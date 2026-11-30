"""AFTERSKY currency and special items (GDD sections 10 and 11) -> Items/Currency_Special/<Name>.
Star Dust pickup + the six Star Dust packs (Pinch, Pouch, Jar, Chest, Comet, Nebula), Starshard, Starshard bundle
(Star Shop rare shelf), Fallen Star Fragment and Stardust Ingot. Pivot at centre.
Run: AK_TEX=128 xvfb-run -a blender -b --factory-startup --python _Source/generators/items_currency.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_lib import *  # noqa

CAT = "Items/Currency_Special"
WHITEGOLD = mat("itm_whitegold", "metal", "e6d6a4", rough=0.22, tarnish=0.05)
STARGLASS = mat("itm_starshard", "gem", "f2e2ae", rough=0.04)
STARGLASS_D = mat("itm_starshard_d", "gem", "b89c58", rough=0.05)
METEOR_IRON = mat("itm_meteor_iron", "metal", "3b3632", rough=0.6, rust=0.25)
CRUST = mat("itm_cur_crust", "stone", "2f2925")
TWINE_C = mat("itm_twine", "fabric", "8f7b55", weave=0.02, coarse=0.6)
WHITEGOLD_G = mat("itm_starshard_l", "gem", "fff6dc", rough=0.03)


def motes(n, center, radius, seed=0, flat=0.6, big=4, col="glow_stardust", star_col="glow_star", rmin=0.008,
          rmax=0.02, swirl=True):
    """glowing dust motes in a loose swirl around center"""
    rnd = random.Random(seed)
    out = []
    c = Vector(center)
    for k in range(n):
        if swirl:
            t = rnd.random()
            a = t * 4 * math.pi + rnd.uniform(-0.4, 0.4)
            r = radius * (0.2 + 0.8 * t) * rnd.uniform(0.8, 1.1)
            q = c + Vector((math.cos(a) * r, math.sin(a) * r, (rnd.uniform(-1, 1) * radius * 0.35 + (t - 0.5) * radius * flat)))
        else:
            q = c + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.5, 1))) * radius
        out.append(ico(rnd.uniform(rmin, rmax), loc=tuple(q), color=col, subdiv=1))
    for k in range(big):
        q = c + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.3, 1))) * radius * 0.8
        out.append(sparkle(rnd.uniform(0.03, 0.05), star_col, loc=tuple(q), rot=(90, 0, rnd.uniform(0, 360)), thick=0.008))
    return out


def note(extra):
    return extra + " Pivot at centre."


def star_dust():
    p = motes(46, (0, 0, 0), 0.38, seed=3, big=5)
    rnd = random.Random(7)
    for k in range(18):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(0.05, 0.3)
        p.append(ico(rnd.uniform(0.01, 0.018), loc=(math.cos(a) * r, math.sin(a) * r, rnd.uniform(-0.15, 0.15)),
                     color=WHITEGOLD if k % 2 else "silver", subdiv=1, scale=(1, 0.7, 0.3)))
    p.append(ico(0.05, color="glow_star", subdiv=2))
    export(p, "Star_Dust", CAT, note("Star Dust world pickup: a glittering swirl of fallen-star motes (_Glow, Neon) "
                                     "with metallic flakes. Add a Sparkles/ParticleEmitter and a slow spin in Studio."))


def pinch_of_star_dust():
    p = []
    paper = lathe([(0.0, 0.0), (0.04, 0.01), (0.1, 0.07), (0.12, 0.17), (0.1, 0.24), (0.045, 0.29), (0.03, 0.31),
                   (0.05, 0.35), (0.04, 0.38), (0.0, 0.39)], color="itm_paper_old" if "itm_paper_old" in MAT.PRESETS
                  else mat("itm_paper_old", "paper", "cdbf9c", ink=0.45), segs=12)
    add_noise(paper, 0.01, scale=14)
    move(paper, rot=(0, 100, 20), loc=(-0.12, -0.04, 0.1))
    p.append(paper)
    p.append(torus(0.035, 0.01, loc=(0.16, 0.06, 0.12), rot=(0, 100, 20), color=TWINE_C, seg=12, seg2=4))
    p.append(heap(0.1, 0.035, "glow_stardust", seed=4, loc=(-0.2, -0.08, 0.0)))
    p += motes(12, (-0.2, -0.08, 0.06), 0.12, seed=2, big=2, rmax=0.014)
    export(p, "Pinch_of_Star_Dust", CAT, note("Star Shop pack (25,000 Star Dust): a twist of paper spilling a pinch of "
                                              "glowing dust."), view=HIGH)


def pouch_of_star_dust():
    p = []
    body = lathe([(0.0, 0.0), (0.18, 0.02), (0.3, 0.12), (0.33, 0.28), (0.28, 0.44), (0.16, 0.54), (0.12, 0.58),
                  (0.14, 0.62), (0.22, 0.7), (0.2, 0.72), (0.0, 0.66)], color="leather", segs=20)
    add_noise(body, 0.015, scale=6, seed=2)
    p.append(body)
    p.append(torus(0.125, 0.02, loc=(0, 0, 0.585), color="leather_dark", seg=20, seg2=6))
    for k in range(10):
        a = 2 * math.pi * k / 10
        p.append(tube([(math.cos(a) * 0.17, math.sin(a) * 0.17, 0.46), (math.cos(a) * 0.125, math.sin(a) * 0.125, 0.58)],
                      0.008, color="leather_dark", segs=4))
    for sx in (-1, 1):
        p.append(tube([(0.12, 0.0, 0.585), (0.2, sx * 0.05, 0.5), (0.24, sx * 0.08, 0.35)], 0.014, color="leather_dark",
                      segs=6, smooth=2))
        p.append(sphere(0.03, loc=(0.24, sx * 0.08, 0.33), color="bone", segs=8, rings=6))
    p.append(heap(0.16, 0.06, "glow_stardust", seed=3, loc=(0, 0, 0.64)))
    p += motes(16, (0.0, 0.0, 0.78), 0.18, seed=5, big=3)
    p.append(ring_slab(0.05, 0.07, 0.01, "gold", loc=(0, -0.31, 0.25), rot=(90, 0, 0), segs=16))
    export(p, "Pouch_of_Star_Dust", CAT, note("Star Dust pouch / Star Shop pack (80,000): a drawstring leather pouch "
                                              "brimming with glowing dust (_Glow, Neon)."))


def jar_of_star_dust():
    p = []
    prof = [(0.0, 0.0), (0.22, 0.0), (0.24, 0.02), (0.25, 0.1), (0.25, 0.5), (0.22, 0.6), (0.17, 0.66), (0.17, 0.72)]
    liq, gl = vessel(prof, 0.46, glass="glass", liquid="glow_stardust", segs=28)
    p += [liq, gl]
    p.append(cyl(0.19, 0.06, loc=(0, 0, 0.74), color="steel", segs=28))
    p.append(lathe([(0.0, 0.77), (0.19, 0.77), (0.17, 0.8), (0.0, 0.81)], color="steel", segs=28))
    for sx in (-1, 1):
        p.append(tube([(sx * 0.18, 0, 0.66), (sx * 0.2, 0, 0.78), (sx * 0.1, 0, 0.86), (0, 0, 0.87)], 0.01,
                      color="steel_dark", segs=5, smooth=2))
    p.append(strap_ring(0.172, 0.03, 0.012, "steel_dark", loc=(0, 0, 0.66), segs=24))
    p.append(box((0.2, 0.01, 0.14), loc=(0, -0.252, 0.3), color=mat("itm_label", "paper", "d6c9a8", ink=0.2)))
    p.append(nb(sparkle(0.04, "gold", loc=(0, -0.26, 0.3), rot=(90, 0, 0), thick=0.006)))
    p += motes(10, (0, 0, 0.95), 0.12, seed=4, big=2)
    export(p, "Jar_of_Star_Dust", CAT, note("Star Shop pack (180,000 Star Dust): a clamp-lid jar filled with glowing "
                                            "dust (_Glow, Neon)."))


def chest_of_star_dust():
    p = []
    W, D, H = 1.2, 0.75, 0.55
    p.append(box((W, D, H), loc=(0, 0, H / 2), color="wood", bevel=0.02))
    for x in (-0.45, 0.0, 0.45):
        p.append(box((0.07, D + 0.03, H + 0.02), loc=(x, 0, H / 2), color="iron", bevel=0.01))
    p.append(box((W + 0.03, D + 0.03, 0.06), loc=(0, 0, H - 0.03), color="iron", bevel=0.01))
    # open lid, hinged at the back top edge (lid built closed at the origin hinge, then swung open)
    lid = [box((W, D, 0.12), loc=(0, -D / 2, 0.06), color="wood", bevel=0.02)]
    for x in (-0.45, 0.0, 0.45):
        lid.append(box((0.07, D + 0.03, 0.135), loc=(x, -D / 2, 0.06), color="iron", bevel=0.01))
    lid.append(box((0.12, 0.04, 0.1), loc=(0, -D - 0.01, 0.0), color="brass", bevel=0.008))
    for o in lid:
        move(o, rot=(-108, 0, 0))
        move(o, loc=(0, D / 2, H))
    p += lid
    for x in (-0.3, 0.3):
        p.append(nb(cyl(0.035, 0.12, loc=(x, D / 2 + 0.01, H), rot=(0, 90, 0), color="iron", segs=10)))
    p.append(box((0.14, 0.04, 0.18), loc=(0, -D / 2 - 0.02, H - 0.1), color="brass", bevel=0.01))
    p.append(nb(cyl(0.025, 0.05, loc=(0, -D / 2 - 0.04, H - 0.12), rot=(90, 0, 0), color="soot", segs=8)))
    pile = heap(0.55, 0.22, "glow_stardust", seed=6, loc=(0, 0, 0))
    pile.data.transform(Matrix.Diagonal((1.0, 0.62, 1.0, 1.0)))
    pile.data.transform(Matrix.Translation((0, 0, H - 0.05)))
    p.append(pile)
    for k in range(5):
        p.append(ico(0.05, loc=(-0.4 + 0.2 * k, -0.1 + 0.05 * (k % 2), H + 0.12), color=WHITEGOLD, subdiv=1,
                     scale=(1, 0.8, 0.5)))
    p += motes(22, (0, -0.05, H + 0.35), 0.4, seed=8, big=5)
    export(p, "Chest_of_Star_Dust", CAT, note("Star Shop pack (400,000 Star Dust): an iron-bound chest heaped with "
                                              "glowing dust (_Glow, Neon)."))


def comet():
    p = []
    p.append(lathe([(0.0, -0.95), (0.32, -0.95), (0.34, -0.9), (0.2, -0.82), (0.07, -0.7), (0.05, -0.3), (0.0, -0.3)],
                   color="brass", segs=24))
    p.append(torus(0.24, 0.025, loc=(0, 0, -0.18), rot=(0, 0, 0), color="brass", seg=28, seg2=6, arc=230))
    nuc = rock(0.25, color=CRUST, seed=4, jitter=0.2, subdiv=3)
    p.append(nuc)
    p += branching_cracks(nuc, "glow_whitegold", 0.014, count=5, length=0.35, seed=2, sink=0.4, segs=5, wander=0.5)
    p.append(ico(0.13, loc=(-0.15, -0.12, 0.08), color="glow_star", subdiv=2))
    rnd = random.Random(5)
    tail_dir = Vector((0.8, 0.45, 0.4)).normalized()
    side = tail_dir.cross(Vector((0, 0, 1))).normalized()
    up = side.cross(tail_dir).normalized()
    for k in range(9):
        o1 = rnd.uniform(-0.12, 0.12)
        o2 = rnd.uniform(-0.12, 0.12)
        L = rnd.uniform(1.0, 1.7)
        pts = []
        for i in range(6):
            t = i / 5
            off = side * (o1 * (1 + 2.2 * t)) + up * (o2 * (1 + 2.2 * t) + 0.25 * t * t)
            pts.append(tuple(tail_dir * (0.12 + L * t) + off))
        col = "glow_stardust" if k % 3 else "glow_star"
        p.append(tube(pts, [0.07, 0.06, 0.045, 0.03, 0.016, 0.0], color=col, segs=6, smooth=2))
    p += motes(18, tuple(tail_dir * 0.9), 0.35, seed=6, big=4, swirl=False)
    export(p, "Comet", CAT, note("Star Shop pack (900,000 Star Dust): a captive comet on a brass stand, its tail of "
                                 "star dust streaming out (_Glow, Neon)."))


def nebula():
    p = []
    p.append(lathe([(0.0, -1.0), (0.4, -1.0), (0.42, -0.94), (0.25, -0.85), (0.12, -0.7), (0.1, -0.5), (0.18, -0.46),
                    (0.0, -0.44)], color="brass", segs=28))
    gl = sphere(0.55, loc=(0, 0, 0.1), color="glass_dark", segs=32, rings=20)
    p.append(gl)
    p.append(torus(0.6, 0.025, loc=(0, 0, 0.1), rot=(90, 0, 25), color="brass", seg=40, seg2=6))
    p.append(cyl(0.035, 0.12, loc=(0, 0, -0.48), color="brass", segs=10))
    tree = bvh(gl)
    cols = ["glow_purple", "glow_pink", "glow_stardust", "glow_purple", "glow_aurora", "glow_pink"]
    for k in range(6):
        a = 2 * math.pi * k / 6
        start = Vector((math.cos(a) * 0.12, math.sin(a) * 0.12, 0.1 + 0.55))
        d = Vector((math.cos(a + 1.2), math.sin(a + 1.2), -0.25))
        v = vein(gl, start, d, 1.1, 0.03 - 0.004 * (k % 3), cols[k], sink=0.45, wander=0.12, seed=k, tree=tree)
        if v:
            p.append(v)
    p += scatter(gl, lambda k, r: ico(r.uniform(0.008, 0.016), color="glow_star", subdiv=1), 40, seed=3, sink=0.004)
    p += scatter(gl, lambda k, r: sparkle(r.uniform(0.03, 0.045), "glow_star", thick=0.01), 6, seed=9, sink=-0.002)
    export(p, "Nebula", CAT, note("Star Shop pack (2,500,000 Star Dust): a nebula swirling in a dark glass orb on a brass "
                                  "stand (_Glow, Neon)."))


def _shard_geo(width, length, seed=0, tones=True):
    """elongated hexagonal bipyramid with flat facets; returns (object, edge polylines)"""
    outl = outline("hex", 6, width)
    rings = [(0, 0, -length * 0.3, False), (1, 1, -length * 0.08, False), (0.92, 0.92, length * 0.25, False),
             (0, 0, length * 0.7, False)]
    bm = gem_mesh(outl, rings, jitter=width * 0.04, seed=seed)
    edges = []
    vs = [v.co.copy() for v in bm.verts]
    # verts: [bottom point] + 6 + 6 + [top point]
    bot, r1, r2, top = vs[0], vs[1:7], vs[7:13], vs[13]
    for i in range(6):
        if i % 2 == 0:
            edges.append([tuple(bot), tuple(r1[i]), tuple(r2[i]), tuple(top)])
    bmesh.ops.split_edges(bm, edges=list(bm.edges))
    ob = from_bm(bm, STARGLASS, "shard", hard=False, recalc=False, nobevel=True)
    if tones:
        sl = add_materials(ob, [STARGLASS, STARGLASS_D, WHITEGOLD_G])
        rnd = random.Random(seed)
        for poly in ob.data.polygons:
            poly.material_index = sl[rnd.choice((0, 0, 1, 2))]
    return ob, edges



def starshard(loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, seed=0, export_it=True):
    p = []
    ob, edges = _shard_geo(0.22 * scale, 0.85 * scale, seed=seed)
    p.append(ob)
    for e in edges:
        p.append(tube(e, 0.008 * scale, color="glow_whitegold", segs=4))
    p.append(ico(0.035 * scale, loc=(0, 0, 0.7 * 0.85 * scale), color="glow_star", subdiv=2))
    for o in p:
        move(o, rot=rot, loc=loc)
    if export_it:
        export(p, "Starshard", CAT, note("Starshard: a sliver of star-glass with starlit edges (_Glow, Neon). 0.1% from "
                                         "anything, common in Starfall Events; locks substats / protects enhancement."))
    return p


def starshard_bundle():
    p = []
    p += starshard(loc=(0, 0, 0), rot=(0, -8, 0), scale=1.0, seed=1, export_it=False)
    p += starshard(loc=(0.14, 0.05, -0.05), rot=(0, 14, 25), scale=0.85, seed=2, export_it=False)
    p += starshard(loc=(-0.13, 0.06, -0.06), rot=(4, -22, -15), scale=0.8, seed=3, export_it=False)
    hx = [(math.cos(a) * 0.2, math.sin(a) * 0.15, 0.02 + 0.08 * a / (6 * math.pi)) for a in
          [6 * math.pi * k / 54 for k in range(55)]]
    p.append(tube(hx, 0.011, color=WHITEGOLD, segs=5))
    p.append(tube([(0.2, 0.0, 0.1), (0.28, -0.08, 0.02), (0.3, -0.18, -0.12)], [0.03, 0.03, 0.02],
                  color="cloth_white", segs=6, smooth=2, flat=0.2))
    p.append(tube([(0.2, 0.0, 0.1), (0.3, 0.05, 0.0), (0.36, 0.06, -0.15)], [0.03, 0.03, 0.02],
                  color="cloth_white", segs=6, smooth=2, flat=0.2))
    p.append(sphere(0.035, loc=(0.2, 0.0, 0.1), color=WHITEGOLD, segs=10, rings=6))
    export(p, "Starshard_Bundle", CAT, note("Star Shop rare shelf: a bundle of 3 Starshards bound in white-gold wire "
                                            "(_Glow, Neon)."))


def fallen_star_fragment():
    p = []
    shell = rock(0.42, color=METEOR_IRON, seed=11, jitter=0.22, subdiv=3)
    bm = bmesh.new()
    bm.from_mesh(shell.data)
    geom = list(bm.verts) + list(bm.edges) + list(bm.faces)
    pn = Vector((0.15, -0.35, 0.92)).normalized()
    bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-5, plane_co=pn * 0.3, plane_no=pn, clear_outer=True)
    bnd = [e for e in bm.edges if e.is_boundary]
    r = bmesh.ops.holes_fill(bm, edges=bnd, sides=0)
    cap = r["faces"]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    pts = [v.co.copy() for v in cap[0].verts] if cap else []
    if cap:
        bmesh.ops.delete(bm, geom=cap, context='FACES_ONLY')
    bm.to_mesh(shell.data)
    bm.free()
    p.append(shell)
    if pts:
        c = sum(pts, Vector()) / len(pts)
        # sunken glowing core: a shallow cone into the break so the rim of iron shows around it
        core = mesh([tuple(q) for q in pts] + [tuple(c - pn * 0.08)],
                    [[i, (i + 1) % len(pts), len(pts)] for i in range(len(pts))], "glow_whitegold", name="core",
                    hard=False)
        p.append(core)
        rnd = random.Random(4)
        t1 = pn.orthogonal().normalized()
        t2 = pn.cross(t1)
        rad = max((q - c).length for q in pts)
        for k in range(8):
            a = rnd.uniform(0, 6.28)
            rr = rnd.uniform(0.0, rad * 0.55)
            base = c + (t1 * math.cos(a) + t2 * math.sin(a)) * rr
            d = (pn + Vector((rnd.uniform(-.35, .35), rnd.uniform(-.35, .35), rnd.uniform(-.35, .35)))).normalized()
            cr = crystal_point(rnd.uniform(0.07, 0.1), rnd.uniform(0.2, 0.34), STARGLASS, seed=k)
            orient_to(cr, d, base - d * 0.03, spin=rnd.uniform(0, 3))
            p.append(cr)
    p += branching_cracks(shell, "glow_whitegold", 0.012, count=4, length=0.35, seed=3, sink=0.4, segs=5, wander=0.5)
    p += motes(10, tuple(pn * 0.5), 0.18, seed=2, big=3, col="glow_star", rmax=0.014)
    export(p, "Fallen_Star_Fragment", CAT, note("Fallen Star Fragment (1-3% from region bosses, Depth Lords and Rift "
                                                "bosses): meteoric iron broken open on a radiant white-gold star core "
                                                "(_Glow, Neon)."))


def stardust_ingot():
    p = []
    ing = box((1.0, 0.46, 0.26), color=WHITEGOLD, bevel=0.03, taper=(0.82, 0.74))
    p.append(ing)
    star = slab(star_poly(5, 0.13, 0.055), thickness=0.03, color=WHITEGOLD, name="stamp")
    move(star, loc=(-0.15, 0, 0.13))
    p.append(star)
    p.append(nb(ring_slab(0.155, 0.17, 0.02, WHITEGOLD, loc=(-0.15, 0, 0.13), segs=28)))
    for k in range(4):
        p.append(nb(box((0.04, 0.02, 0.012), loc=(0.12 + k * 0.06, 0.0, 0.135), color="steel_dark")))
    p += scatter(ing, lambda k, r: ico(r.uniform(0.008, 0.014), color="glow_stardust", subdiv=1), 30, seed=5,
                 sink=0.004)
    p += scatter(ing, lambda k, r: sparkle(r.uniform(0.02, 0.03), "glow_star", thick=0.006), 4, seed=8, sink=-0.002,
                 normal_min_z=0.5)
    export(p, "Stardust_Ingot", CAT, note("Stardust Ingot: 10,000 Star Dust pressed into a white-gold bar at the Forge; "
                                          "glitter specks are _Glow (Neon)."), view=HIGH)


BUILDERS = [("Star_Dust", star_dust), ("Pinch_of_Star_Dust", pinch_of_star_dust),
            ("Pouch_of_Star_Dust", pouch_of_star_dust), ("Jar_of_Star_Dust", jar_of_star_dust),
            ("Chest_of_Star_Dust", chest_of_star_dust), ("Comet", comet), ("Nebula", nebula),
            ("Starshard", starshard), ("Starshard_Bundle", starshard_bundle),
            ("Fallen_Star_Fragment", fallen_star_fragment), ("Stardust_Ingot", stardust_ingot)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
