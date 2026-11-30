"""AFTERSKY melee weapons part A: Daggers (10) -> Weapons/Daggers.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
       --python _Source/generators/weapons_melee_a_daggers.py
Grip centre at the origin, blade along +Z, edge toward -Y, flats facing +-X. ~2 studs overall.
Paired daggers are modelled once: "dual-wield: use two copies".
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weapons_melee_a_lib import *

CAT = "Weapons/Daggers"
ROB = "Tool Handle: grip at pivot; blade along +Z, edge toward -Y."
DUAL = " Dual-wield: use two copies (one per hand)."

K.define_material("wma_voidsteel", "metal", "202026", rough=0.55, wear=0.25, dirt=0.2)


def export_dagger(p, name, rob):
    return export(p, name, CAT, rob, fit=2.3)


def wrap_core(z0, z1, rx, ry, color, n=12):
    return ell_loft([z0, z1], [rx, rx], [ry, ry], color, n=n, name="core")


def shiv():
    """Common. Starter. A sharpened sliver of car-body scrap with a strip of old blue paint still on it,
    its tang wrapped in a rag and grey duct tape, tied off with string."""
    p = []
    out = [(-0.1, -0.4), (0.05, -0.4), (0.06, 0.3), (0.09, 0.6), (0.06, 0.92), (0.035, 1.2), (0.0, 1.46),
           (-0.035, 1.28), (-0.07, 1.02), (-0.105, 0.72), (-0.11, 0.42), (-0.06, 0.3)]
    p.append(yz_blade(out, 0.04, spine=0.07, flat=0.5, color="wma_blade_worn"))
    paint = [(0.0, 0.42), (0.055, 0.42), (0.065, 0.7), (0.04, 0.95), (0.005, 0.9), (0.012, 0.6)]
    p.append(yz_slab(paint, 0.01, x=0.019, color="paint_blue"))
    p.append(wrap_core(-0.42, 0.3, 0.05, 0.085, "cloth_grey"))
    p += flat_bands(-0.36, 0.26, 0.07, 6, 0.13, 0.016, "burlap", tilt=12, rx=0.058, ry=0.093)
    p += flat_bands(-0.42, -0.3, 0.075, 1, 0.12, 0.012, "tape_grey", tilt=4, rx=0.066, ry=0.1)
    p += flat_bands(0.18, 0.32, 0.075, 1, 0.13, 0.012, "tape_grey", tilt=6, rx=0.066, ry=0.1)
    p.append(helix(-0.05, 0.05, 0.072, 2, 0.007, "wma_twine", ry=0.1))
    p.append(tube([(0.06, -0.1, 0.0), (0.08, -0.13, -0.08), (0.075, -0.14, -0.17)], 0.007, color="wma_twine", segs=5,
                  smooth=2))
    export_dagger(p, "Shiv", ROB + " Starter.")


def bottle_glass_knife():
    """Common. Glass Crow. A knapped blade of green bottle glass bound into a split stick with twine,
    a crimped bottle cap nailed on as the pommel."""
    p = []
    wfn = lambda t: (0.25 - 0.06 * t + 0.02 * math.sin(t * 40) + 0.012 * math.sin(t * 91)) * kissaki(t, 0.7, 1)
    tfn = lambda t: (0.07 - 0.03 * t) * (0.3 + 0.7 * kissaki(t, 0.7, 1))
    p.append(blade2(0.2, 1.45, wfn, tfn, n=22, bevel=0.6, color="wma_bottle_glass", edge_color="glass_green",
                    center=lambda t: 0.012 * math.sin(t * 57)))
    p.append(ell_loft([-0.45, -0.2, 0.15, 0.36], [0.06, 0.065, 0.065, 0.06], [0.075, 0.08, 0.08, 0.085], "wood",
                      n=12, name="stick"))
    p.append(ell_loft([-0.45, -0.3], [0.062, 0.062], [0.077, 0.077], "bark", n=12))
    p.append(box((0.008, 0.14, 0.2), loc=(0, 0.0, 0.3), color="wood_dark"))
    for ph in (0.0, math.pi):
        p.append(helix(0.12, 0.36, 0.068, 4, 0.011, "wma_twine", ry=0.088, phase=ph))
    cap = lathe([(0.0, -0.53), (0.075, -0.53), (0.075, -0.5), (0.068, -0.47), (0.0, -0.46)], color="paint_red", segs=21)
    for i, v in enumerate(cap.data.vertices):
        r = math.hypot(v.co.x, v.co.y)
        if r > 0.06:
            a = math.atan2(v.co.y, v.co.x)
            f = 1.0 + 0.08 * (1 if int(round(a / (2 * math.pi / 21))) % 2 else -1)
            v.co.x *= f
            v.co.y *= f
    p.append(cap)
    p.append(cyl(0.012, 0.03, loc=(0, 0, -0.545), color="steel_dark", segs=8))
    export_dagger(p, "Bottle-Glass Knife", ROB)


def twin_can_openers():
    """Uncommon. Kindle shop. A church-key can opener blown up into a dagger: stamped steel bar with a
    pressed rib, the hooked can-piercing point sharpened along the -Y side, red plastic grip scales,
    and the bottle-opener loop as the pommel."""
    p = []
    out = [(-0.085, 0.25), (0.09, 0.25), (0.09, 1.18), (0.075, 1.3), (-0.04, 1.5), (-0.11, 1.42), (-0.065, 1.37),
           (-0.085, 1.27)]
    p.append(yz_blade(out, 0.045, spine=0.09, flat=0.55, color="steel_light"))
    for sx in (1, -1):
        p.append(box((0.012, 0.035, 0.85), loc=(sx * 0.024, 0.02, 0.7), color="steel_light", bevel=0.005))
    p.append(box((0.04, 0.17, 0.62), loc=(0, 0.0, -0.02), color="steel_light"))
    for sx in (1, -1):
        sc = outline_from(-0.33, 0.27, lambda t: -0.095 - 0.01 * math.sin(math.pi * t),
                          lambda t: 0.095 + 0.01 * math.sin(math.pi * t), 10)
        p.append(yz_slab(sc, 0.045, x=sx * 0.04, color="wma_red_plastic"))
    for z in (-0.2, 0.15):
        p += rivet((0, 0, z), "X", r=0.02, length=0.13, color="steel")
    plate = slab([(math.cos(a) * 0.14, math.sin(a) * 0.15) for a in [2 * math.pi * k / 24 for k in range(24)]], 0.045,
                 color="steel_light")
    move(plate, rot=(0, 90, 0))
    move(plate, loc=(0, 0, -0.47))
    hole = box((0.2, 0.15, 0.1), loc=(0, -0.01, -0.5), color="steel_light")
    lip = box((0.2, 0.06, 0.05), loc=(0, 0.04, -0.44), color="steel_light")
    cut(plate, [hole, lip])
    p.append(plate)
    p.append(box((0.045, 0.12, 0.05), loc=(0, 0.0, -0.33), color="steel_light"))
    export_dagger(p, "Twin Can-Openers", ROB + DUAL + " +5% attack speed.")


def rat_kings_tooth():
    """Uncommon. Tunnel Rat Swarm. A giant curved rat incisor (orange enamel front, chisel tip) set in a
    socket of tunnel fur and wire, the grip wrapped in a braid of rat tails knotted into a 'rat king'
    pommel, with a tiny green poison vial lashed on."""
    p = []
    W = lambda t: 0.2 - 0.07 * t if t < 0.9 else (0.2 - 0.07 * 0.9) * max(0.0, 1 - (t - 0.9) / 0.1) ** 0.7
    spine = lambda t: 0.09
    th = lambda t: (0.13 - 0.04 * t) * (0.4 + 0.6 * min(1.0, W(t) / 0.12))
    p.append(blade1(0.2, 1.45, edge=lambda t: spine(t) - W(t), spine=spine, thick=th, n=24, ridge=0.6,
                    hamon=lambda t: 0.42, back="round", curve=lambda t: -0.16 * t * t, color="bone",
                    edge_color="wma_rat_tooth"))
    p.append(sphere(0.12, loc=(0, -0.01, 0.24), scale=(0.8, 1.05, 0.8), color="fur_grey", segs=14, rings=8))
    p.append(helix(0.17, 0.3, 0.1, 3, 0.01, "copper", ry=0.12))
    p.append(wrap_core(-0.42, 0.2, 0.055, 0.075, "fur_dark"))
    for ph in (0.0, 2.1, 4.2):
        p.append(helix(-0.4, 0.16, 0.068, 3.2, 0.019, "skin_pale", ry=0.087, phase=ph))
    knot = [(0, 0, -0.42), (0.06, 0.05, -0.5), (-0.04, 0.07, -0.56), (-0.06, -0.04, -0.5), (0.04, -0.06, -0.55),
            (0.03, 0.02, -0.62), (-0.02, -0.02, -0.66)]
    p.append(tube(knot, 0.025, color="skin_pale", segs=7, smooth=3))
    p.append(tube([(0, 0.02, -0.64), (0.03, 0.06, -0.72), (0.01, 0.1, -0.8), (-0.02, 0.1, -0.86)],
                  [0.016, 0.012, 0.008, 0.003], color="skin_pale", segs=6, smooth=2))
    p.append(cyl(0.025, 0.11, loc=(0.075, 0.02, -0.08), color="glass_green", segs=10))
    p.append(cyl(0.018, 0.025, loc=(0.075, 0.02, -0.015), color="wood", segs=8))
    p.append(helix(-0.11, -0.05, 0.08, 1.5, 0.006, "copper", ry=0.095))
    export_dagger(p, "Rat Kings Tooth", ROB + " Poisons.")


def moth_wing_dirks():
    """Rare. Lantern Moth. A dirk whose blade is shaped like a moth's forewing (scalloped edges, raised
    veins, a brass eyespot), feathery antennae for quillons, a fuzzy segmented abdomen grip and a small
    amber lantern-glass pommel."""
    p = []
    wfn = lambda t: (0.17 + 0.12 * math.sin(math.pi * min(t / 0.75, 1) * 0.5) + 0.012 * math.sin(t * 60)) * kissaki(t, 0.75, 1)
    tfn = lambda t: (0.055 - 0.02 * t) * (0.3 + 0.7 * kissaki(t, 0.75, 1))
    cen = lambda t: 0.03 * t * t
    z0, z1 = 0.28, 1.5
    p.append(blade2(z0, z1, wfn, tfn, n=30, center=cen, bevel=0.28, color="wma_felt", edge_color="wma_edge"))
    for sx in (1, -1):
        for yf, tt in ((-0.55, 0.72), (-0.2, 0.85), (0.25, 0.8), (0.6, 0.65)):
            pts = []
            for i in range(7):
                t = 0.04 + tt * i / 6
                w = wfn(t) / 2
                pts.append((sx * tfn(t) / 2 * 0.97, cen(t) + yf * w * (i / 6) ** 0.8, lerp(z0, z1, t)))
            p.append(tube(pts, 0.007, color="steel_dark", segs=5))
        t = 0.5
        p.append(cyl(0.05, 0.012, loc=(sx * tfn(t) / 2, cen(t) + 0.02, lerp(z0, z1, t)), rot=(0, 90, 0), color="brass",
                     segs=16))
        p.append(cyl(0.022, 0.016, loc=(sx * tfn(t) / 2, cen(t) + 0.02, lerp(z0, z1, t)), rot=(0, 90, 0),
                     color="charcoal", segs=12))
    p.append(sphere(0.07, loc=(0, 0, 0.28), scale=(0.8, 1.2, 0.7), color="fur_grey", segs=14, rings=8))
    for sg in (-1, 1):
        ant = [(0, sg * 0.04, 0.32), (0, sg * 0.16, 0.4), (0, sg * 0.25, 0.52), (0, sg * 0.28, 0.62)]
        p.append(tube(ant, [0.016, 0.013, 0.01, 0.006], color="bronze", segs=6, smooth=3))
        for i in range(6):
            u = 0.2 + 0.13 * i
            q = K.smooth_path(ant, 4)[int(u * 12)]
            p.append(cone(0.006, 0.06, loc=(q[0], q[1] + sg * 0.02, q[2] + 0.02), rot=(sg * -50, 0, 0), color="bronze",
                          segs=4))
    for i in range(6):
        z = 0.2 - i * 0.1
        r = 0.075 + 0.012 * math.sin(i * 0.9 + 0.4)
        p.append(sphere(r, loc=(0, 0, z), scale=(0.85, 1.0, 0.8), color="wma_felt", segs=14, rings=8))
    p += lantern_mini(-0.42)
    export_dagger(p, "Moth-Wing Dirks", ROB + DUAL)


def lantern_mini(ztop):
    p = [lathe([(0.0, ztop), (0.05, ztop), (0.06, ztop - 0.03), (0.0, ztop - 0.04)], color="brass", segs=14)]
    p.append(sphere(0.055, loc=(0, 0, ztop - 0.1), scale=(1, 1, 1.2), color="glass_amber", segs=14, rings=8))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        p.append(tube([(math.cos(a) * 0.04, math.sin(a) * 0.04, ztop - 0.03), (math.cos(a) * 0.062, math.sin(a) * 0.062, ztop - 0.1),
                       (math.cos(a) * 0.04, math.sin(a) * 0.04, ztop - 0.17)], 0.008, color="brass", segs=5, smooth=2))
    p.append(lathe([(0.0, ztop - 0.2), (0.05, ztop - 0.19), (0.05, ztop - 0.16), (0.0, ztop - 0.155)], color="brass", segs=14))
    return p


def mirage_kris():
    """Epic. Mirage Stalker (Glasslands). A kris: seven-wave (luk) pattern-welded blade with an
    asymmetric ganja guard, a carved horn pistol-grip hilt, and a gold selut cup set with topaz beads
    (gem socket); a strip of sheer mirage silk tied at the hilt."""
    p = []
    wfn = lambda t: (0.22 - 0.07 * t) * kissaki(t, 0.85, 1)
    tfn = lambda t: (0.06 - 0.02 * t) * (0.3 + 0.7 * kissaki(t, 0.85, 1))
    cen = lambda t: 0.045 * math.sin(2 * math.pi * 3.5 * t) * (1 - 0.5 * t) * smoothstep(t / 0.1)
    p.append(blade2(0.3, 1.5, wfn, tfn, n=48, center=cen, fuller=lambda t: -0.25 * (1 - t), fuller_w=0.12,
                    color="wma_meteor", edge_color="wma_edge", fuller_color="steel_light"))
    ganja = [(-0.13, 0.26), (0.24, 0.26), (0.22, 0.31), (0.12, 0.34), (0.06, 0.36), (-0.08, 0.36), (-0.15, 0.31)]
    p.append(yz_slab(ganja, 0.075, color="wma_meteor"))
    p.append(tube([(0, 0.24, 0.3), (0, 0.28, 0.38), (0, 0.24, 0.44)], [0.025, 0.018, 0.004], color="wma_meteor", segs=6,
                  smooth=2))
    p.append(lathe([(0.055, 0.17), (0.085, 0.19), (0.09, 0.25), (0.07, 0.27)], color="gold", segs=20))
    for k in range(10):
        a = 2 * math.pi * k / 10
        p.append(sphere(0.018, loc=(math.cos(a) * 0.088, math.sin(a) * 0.088, 0.225), color="topaz", segs=8, rings=5))
    hulu = [(0, 0, 0.18), (0, 0.0, -0.05), (0, -0.03, -0.25), (0, -0.09, -0.4), (0, -0.18, -0.46)]
    p.append(tube(hulu, [0.065, 0.07, 0.078, 0.07, 0.05], color="horn", segs=12, smooth=3, flat=0.75))
    for i in range(4):
        z = 0.1 - i * 0.12
        p.append(torus(0.07, 0.008, loc=(0, -0.005 * i, z), rot=(-4 * i, 0, 0), color="bone_dark", seg=14, seg2=4))
    def shp(u, v):
        return (0.0, 0.03 * math.sin(v * 5), 0.0)
    sh = sheet(0.05, 0.35, nx=2, ny=8, shape=shp, thickness=0.006, color="cloth_white")
    move(sh, rot=(0, 0, 90))
    move(sh, loc=(0.07, 0.04, 0.17))
    p.append(sh)
    export_dagger(p, "Mirage Kris", ROB + " Topaz beads = gem socket.")


def stationmasters_pocketknife():
    """Epic. Stationmaster (the Underway). A big folding knife locked open: clip-point blade with a nail
    nick, engraved brass bolsters, mother-of-pearl scales with a brass shield inlay, brass liners and
    back spring, and a bail with a short watch chain ending in a brass guard's whistle."""
    p = []
    tk = 0.78
    spine = lambda t: 0.085 - 0.06 * smoothstep((t - 0.6) / 0.4)
    W = lambda t: 0.2 * kissaki(t, tk, 1) * (1 - 0.1 * t)
    p.append(blade1(0.28, 1.42, edge=lambda t: spine(t) - W(t), spine=spine, thick=lambda t: 0.05 * (0.4 + 0.6 * kissaki(t, tk, 1)),
                    n=26, ridge=0.42, hamon=lambda t: 0.16, back="square", color="wma_blade", edge_color="wma_edge"))
    p.append(box((0.054, 0.012, 0.06), loc=(0, 0.04, 0.42), color="steel_dark"))
    hz0, hz1 = -0.6, 0.32
    outl = outline_from(hz0, hz1, lambda t: -0.075 - 0.012 * math.sin(math.pi * t), lambda t: 0.09 + 0.008 * math.sin(math.pi * t), 12)
    for sx in (1, -1):
        p.append(yz_slab(outl, 0.012, x=sx * 0.038, color="brass", name="liner"))
        inner = outline_from(hz0 + 0.14, hz1 - 0.14, lambda t: -0.07 - 0.012 * math.sin(math.pi * t),
                             lambda t: 0.085 + 0.008 * math.sin(math.pi * t), 10)
        p.append(yz_slab(inner, 0.03, x=sx * 0.058, color="pearl", name="scale"))
        p.append(sphere(0.035, loc=(sx * 0.073, 0.01, -0.14), scale=(0.25, 0.8, 1.2), color="brass", segs=12, rings=6))
        for zb in (hz0 + 0.07, hz1 - 0.07):
            p.append(box((0.03, 0.17, 0.14), loc=(sx * 0.058, 0.008, zb), color="brass", bevel=0.012))
            for k in range(3):
                p.append(box((0.006, 0.12, 0.008), loc=(sx * 0.074, 0.008, zb - 0.04 + k * 0.04), color="bronze"))
    p.append(box((0.064, 0.02, hz1 - hz0 - 0.02), loc=(0, 0.088, (hz0 + hz1) / 2), color="brass", bevel=0.006))
    p.append(box((0.064, 0.05, 0.1), loc=(0, -0.05, hz0 + 0.07), color="brass", bevel=0.01))
    p += rivet((0, 0.02, hz1 - 0.06), "X", r=0.028, length=0.15, color="steel_light")
    p += rivet((0, 0.02, hz0 + 0.06), "X", r=0.022, length=0.15, color="steel_light")
    p.append(torus(0.055, 0.012, loc=(0, 0.02, hz0 - 0.04), rot=(0, 90, 0), color="brass", seg=14, seg2=5))
    p += chain([(0, 0.02, hz0 - 0.09), (0.01, 0.05, hz0 - 0.25), (0.0, 0.06, hz0 - 0.38)], link_len=0.07, wire=0.01,
               color="brass")
    p.append(lathe([(0.0, -0.02), (0.03, -0.02), (0.035, 0.0), (0.035, 0.16), (0.03, 0.18), (0.0, 0.18)],
                   loc=(0, 0.06, hz0 - 0.4), rot=(180, 0, 0), color="brass", segs=12))
    export_dagger(p, "Stationmasters Pocketknife", ROB + " Folding knife, locked open.")


def wolfs_smile():
    """Legendary. Mission: The Big Bad Wolf (Fable: silver-blue). A crescent 'smile' blade that hooks
    forward like a claw, a row of silver teeth along its back; a silver wolf-head guard with sapphire
    eyes; grey fur grip with a strip of red hood-cloth knotted on (the grandmother's-clothes story)."""
    p = []
    tk = 0.82
    spine = lambda t: 0.09
    W = lambda t: (0.22 - 0.06 * t) * kissaki(t, tk, 1)
    curve = lambda t: -0.32 * t * t
    th = lambda t: 0.06 * (0.35 + 0.65 * kissaki(t, tk, 1))
    p.append(blade1(0.3, 1.5, edge=lambda t: spine(t) - W(t), spine=spine, thick=th, n=30, ridge=0.55,
                    hamon=lambda t: 0.16, back="round", curve=curve, color="wma_blade", edge_color="wma_edge"))
    for i in range(7):
        t = 0.1 + 0.09 * i
        p.append(cone(0.022, 0.06, loc=(0, spine(t) + curve(t) + 0.02, lerp(0.3, 1.5, t)), rot=(-75, 0, 0),
                      color="silver", segs=5))
    nodes = [(0, 0.03, 0.27), (0, -0.1, 0.27), (0, -0.21, 0.25), (0, 0.1, 0.2)]
    p.append(skin_body(nodes, [(0, 1), (1, 2), (0, 3)], [(0.11, 0.1), (0.075, 0.07), (0.045, 0.045), (0.085, 0.08)],
                       color="silver", subdiv=2, name="wolf_head"))
    for sx in (-1, 1):
        p.append(cone(0.035, 0.1, loc=(sx * 0.05, 0.07, 0.38), rot=(-15, sx * 10, 0), color="silver", segs=6))
        p.append(sphere(0.018, loc=(sx * 0.05, -0.1, 0.31), color="sapphire", segs=8, rings=5))
        p.append(cone(0.01, 0.04, loc=(sx * 0.02, -0.18, 0.21), rot=(180, 0, 0), color="tooth", segs=5))
    p.append(sphere(0.022, loc=(0, -0.25, 0.26), color="onyx", segs=8, rings=5))
    p.append(wrap_core(-0.42, 0.18, 0.06, 0.075, "fur_grey"))
    p += flat_bands(-0.38, 0.14, 0.07, 5, 0.1, 0.014, "leather_dark", tilt=10, rx=0.066, ry=0.08)
    p += flat_bands(-0.02, 0.08, 0.08, 1, 0.09, 0.016, "cloth_red", tilt=3, rx=0.072, ry=0.088)
    p.append(sphere(0.03, loc=(0.0, -0.09, 0.03), color="cloth_red", segs=8, rings=6))
    for k in range(2):
        def shp(u, v, k=k):
            return (0.0, 0.02 * math.sin(v * 4 + k), 0.0)
        sh = sheet(0.04, 0.22, nx=2, ny=6, shape=shp, thickness=0.01, color="cloth_red")
        move(sh, rot=(0, 0, 90 + (k * 2 - 1) * 20))
        move(sh, loc=(0.0 + (k - 0.5) * 0.03, -0.1, 0.03))
        p.append(sh)
    p.append(sphere(0.06, loc=(0, 0, -0.47), color="silver", segs=14, rings=8))
    export_dagger(p, "Wolfs Smile", ROB + " Fable grade (silver, sapphire).")


def star4(r_long, r_short, waist=0.28, n=4):
    pts = []
    for k in range(n * 2):
        a = math.pi * k / n
        r = (r_long if (k // 2) % 2 == 0 else r_short) if k % 2 == 0 else waist * min(r_long, r_short) * 1.4
        pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


def nightglass_pair():
    """Legendary. Starfall Rifts (night). A slender faceted blade of black nightglass with a raised silver
    midrib and a few diamond glints like stars, a silver crescent-moon guard, midnight-blue grip with
    silver wire and a silver star pommel set with an opal."""
    p = []
    wfn = lambda t: (0.2 + 0.05 * math.sin(math.pi * min(t / 0.6, 1) * 0.5)) * kissaki(t, 0.6, 1)
    tfn = lambda t: (0.07 - 0.02 * t) * (0.3 + 0.7 * kissaki(t, 0.6, 1))
    z0, z1 = 0.3, 1.5
    p.append(blade2(z0, z1, wfn, tfn, n=26, bevel=0.82, fuller=lambda t: -0.25, fuller_w=0.1, color="obsidian",
                    edge_color="glass_dark", fuller_color="silver"))
    for sx in (1, -1):
        for (t, yf) in ((0.22, -0.4), (0.38, 0.45), (0.55, -0.3), (0.7, 0.25)):
            w = wfn(t) / 2
            y = yf * w
            x = sx * tfn(t) / 2 * (1 - abs(yf) / 0.82 * 0.82) * 0.98
            p.append(sphere(0.012, loc=(x, y, lerp(z0, z1, t)), scale=(0.5, 1, 1), color="diamond", segs=8, rings=5))
    p.append(torus(0.17, 0.028, loc=(0, 0, 0.42), rot=(0, 90, -90), color="silver", seg=24, seg2=6, arc=180))
    p.append(box((0.09, 0.12, 0.06), loc=(0, 0, 0.27), color="silver", bevel=0.015))
    for sg in (-1, 1):
        p.append(sphere(0.025, loc=(0, sg * 0.17, 0.42), color="silver", segs=10, rings=6))
    p.append(ell_loft([-0.4, -0.3, 0.1, 0.24], [0.06, 0.064, 0.064, 0.06], [0.072, 0.077, 0.077, 0.072],
                      "wma_leather_blue", n=14))
    for ph in (0.0, math.pi):
        p.append(helix(-0.36, 0.2, 0.066, 5, 0.008, "silver", ry=0.079, phase=ph))
    p.append(yz_slab([(y, z - 0.5) for (y, z) in star4(0.11, 0.11, waist=0.3)], 0.04, color="silver"))
    for sx in (1, -1):
        p.append(sphere(0.025, loc=(sx * 0.02, 0, -0.5), scale=(0.5, 1, 1), color="opal", segs=10, rings=6))
    export_dagger(p, "Nightglass Pair", ROB + DUAL)


def whisper():
    """Mythic. Depth Lord: The Hollow Choir. A void-black stiletto split into two tines around a hollow
    channel, with a faint ink-violet thread of light (Neon) singing silently down the middle; a
    damping-ringed disc guard, a black-cloth muffled grip and a hollow ring pommel."""
    p = []
    z0, z1 = 0.3, 1.55
    for sg in (-1, 1):
        wfn = lambda t: 0.055 * (1 - t) + 0.004
        tfn = lambda t: 0.05 * (1 - 0.6 * t)
        cen = lambda t, sg=sg: sg * 0.045 * (1 - t) ** 1.2
        p.append(blade2(z0, z1, wfn, tfn, n=20, center=cen, bevel=0.45, color="wma_voidsteel", edge_color="steel_light"))
    p.append(tube([(0, 0, 0.33), (0, 0, 0.9), (0, 0, 1.38)], [0.008, 0.007, 0.002], color="glow_ink", segs=6))
    p.append(cyl(0.12, 0.035, loc=(0, 0, 0.29), color="wma_voidsteel", segs=28))
    for r in (0.07, 0.1):
        for sz in (1, -1):
            p.append(torus(r, 0.007, loc=(0, 0, 0.29 + sz * 0.018), color="steel_dark", seg=24, seg2=4))
    p.append(sphere(0.02, loc=(0, 0, 0.33), color="glow_ink", segs=8, rings=5))
    p.append(ell_loft([-0.38, 0.27], [0.055, 0.055], [0.068, 0.068], "wma_voidsteel", n=12))
    p += flat_bands(-0.36, 0.24, 0.062, 7, 0.1, 0.014, "cloth_black", tilt=10, rx=0.06, ry=0.074)
    p.append(torus(0.075, 0.022, loc=(0, 0, -0.47), rot=(0, 90, 0), color="wma_voidsteel", seg=24, seg2=8))
    p.append(cyl(0.035, 0.06, loc=(0, 0, -0.38), color="wma_voidsteel", segs=12))
    export_dagger(p, "Whisper", ROB + " _Glow = ink-violet thread in the hollow channel (Neon).")


BUILDERS = [
    ("Shiv", shiv),
    ("Bottle_Glass_Knife", bottle_glass_knife),
    ("Twin_Can_Openers", twin_can_openers),
    ("Rat_Kings_Tooth", rat_kings_tooth),
    ("Moth_Wing_Dirks", moth_wing_dirks),
    ("Mirage_Kris", mirage_kris),
    ("Stationmasters_Pocketknife", stationmasters_pocketknife),
    ("Wolfs_Smile", wolfs_smile),
    ("Nightglass_Pair", nightglass_pair),
    ("Whisper", whisper),
]

K.run_batch(BUILDERS)
