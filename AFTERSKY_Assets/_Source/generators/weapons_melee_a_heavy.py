"""AFTERSKY melee weapons part A: Greatswords, Greataxes and Hammers (12) -> Weapons/Greatswords_Axes_Hammers.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
       --python _Source/generators/weapons_melee_a_heavy.py
Grip centre at the origin (middle of the two-hand grip), shaft along +Z, edge / striking face toward -Y.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weapons_melee_a_lib import *

CAT = "Weapons/Greatswords_Axes_Hammers"
ROB2 = "Tool Handle, two-handed: grip centre at pivot; shaft along +Z, edge/striking face toward -Y."


def slant_top(ob, z_above, k, y0=0.0):
    """Shift every vertex above z_above down by k*(y - y0): a slanted torch cut."""
    for v in ob.data.vertices:
        if v.co.z > z_above:
            v.co.z -= k * (v.co.y - y0)
    ob.data.update()
    return ob


def weld_bead(points, r=0.03, color="steel_dark", seed=0):
    rr = [r * (0.8 + 0.4 * abs(math.sin(i * 2.3 + seed))) for i in range(len(points))]
    return tube(points, rr, color=color, segs=6)


def girder_greatsword():
    """Common. 'A steel beam with a handle.' Riveted red-oxide I-beam, torch-cut end with a bolted
    fish-plate, welded to a pipe handle wrapped in rag, hex-nut pommel."""
    p = []
    zb, zt = 0.98, 5.55
    L = zt - zb
    zc = (zb + zt) / 2
    D, B = 0.6, 0.36          # beam depth (Y) and flange width (X)
    tw, tf = 0.055, 0.06
    web = box((tw, D - 2 * tf + 0.01, L), loc=(0, 0, zc), color="wma_primer")
    fl = [box((B, tf, L), loc=(0, s * (D / 2 - tf / 2), zc), color="wma_primer") for s in (-1, 1)]
    for o in [web] + fl:
        subdivide(o, 1)
        slant_top(o, zt - 0.2, 0.42, 0.0)
        p.append(o)
    # riveted angle irons along the web/flange junctions, rivet rows on the flange faces
    for s in (-1, 1):
        for sx in (-1, 1):
            a = box((0.06, 0.012 + 0.07, L - 0.5), loc=(sx * (tw / 2 + 0.03), s * (D / 2 - tf - 0.04), zc - 0.2),
                    color="wma_primer")
            p.append(a)
        for i in range(7):
            z = zb + 0.35 + i * 0.52
            for sx in (-1, 1):
                p.append(lathe([(0.032, 0), (0.03, 0.012), (0.018, 0.024), (0, 0.028)], color="wma_primer", segs=10,
                               loc=(sx * 0.12, s * D / 2, z), rot=(s * -90, 0, 0)))
    # fish-plate bolted across the web near the cut end
    for sx in (-1, 1):
        p.append(box((0.03, 0.34, 0.62), loc=(sx * (tw / 2 + 0.015), 0, zt - 0.95), color="rust", bevel=0.008))
    for dz in (-0.2, 0.2):
        for dy in (-0.09, 0.09):
            p += hexbolt((0, dy, zt - 0.95 + dz), "X", size=0.045, length=tw + 0.06, color="steel_dark")
    # end plate welded on, handle pipe welded to it
    p.append(box((0.42, 0.68, 0.06), loc=(0, 0, zb - 0.02), color="steel_dark", bevel=0.012))
    p.append(weld_bead([(-0.16, -0.31, zb + 0.01), (0.16, -0.31, zb + 0.01)], 0.022))
    p.append(weld_bead([(-0.16, 0.31, zb + 0.01), (0.16, 0.31, zb + 0.01)], 0.022, seed=2))
    p.append(weld_bead([(0.04, -0.24, zb + 0.01), (0.04, 0.24, zb + 0.01)], 0.02, seed=4))
    p.append(cyl(0.085, 2.05, loc=(0, 0, -0.04), color="steel_dark", segs=16))
    p.append(torus(0.088, 0.024, loc=(0, 0, zb - 0.06), color="steel_dark", seg=16, seg2=6))
    # rag + tape grip
    p += flat_bands(-0.86, 0.78, 0.088, 11, 0.17, 0.016, "cloth_brown", tilt=9)
    p += flat_bands(0.7, 0.86, 0.1, 1, 0.12, 0.012, "tape_grey", tilt=3)
    p += flat_bands(-0.96, -0.84, 0.1, 1, 0.1, 0.012, "tape_grey", tilt=3)
    # hex-nut pommel on a threaded stub
    p.append(cyl(0.05, 0.18, loc=(0, 0, -1.1), color="steel", segs=10))
    p.append(cyl(0.15, 0.12, loc=(0, 0, -1.12), color="steel_dark", segs=6))
    export_heavy(p, "Girder Greatsword", ROB2 + " Blunt: the -Y flange is the striking face.")


def export_heavy(p, name, rob, fit=7.0):
    return export(p, name, CAT, rob, fit=fit)


def place_along(objs, p0, p1, roll=0.0):
    """Objects modelled around the origin with +Z as 'up' -> point +Z from p0 toward p1, move to p0."""
    for o in objs:
        align_z(o, p0, p1, roll)
    return objs


def wrecking_ball_flail():
    """Uncommon. Forge (Rusted Bolts + Kelp Rope). A steel-pipe handle with a ribbed rubber grip and a
    forged swivel eye, a heavy chain, and a pear-shaped wrecking ball with a lifting boss, shackle and
    weld seam. Modelled mid-swing (chain rising) so it reads at a glance."""
    p = []
    p.append(cyl(0.085, 1.85, loc=(0, 0, -0.05), color="steel_dark", segs=16))
    p.append(lathe([(0.0, -0.98), (0.07, -0.98), (0.1, -0.95), (0.1, -0.88)], color="rubber", segs=16))
    rz = [-0.88 + i * 0.09 for i in range(14)]
    p.append(lathe([(0.098 + (0.012 if i % 2 else 0.0), z) for i, z in enumerate(rz)], color="rubber", segs=16))
    p += flat_bands(0.4, 0.55, 0.088, 1, 0.13, 0.012, "tape_grey", tilt=3)
    p.append(lathe([(0.088, 0.78), (0.12, 0.82), (0.12, 0.95), (0.08, 1.0), (0.05, 1.02)], color="steel", segs=16))
    p.append(cyl(0.045, 0.12, loc=(0, 0, 1.05), color="steel", segs=12))
    p.append(torus(0.075, 0.03, loc=(0, 0, 1.17), rot=(0, 90, 0), color="steel", seg=16, seg2=8))
    # chain rising from the eye, curving forward (-Y)
    path = [(0, 0, 1.22), (0, -0.06, 1.65), (0, -0.2, 2.08), (0, -0.38, 2.45)]
    p += chain(path, link_len=0.3, wire=0.036, color="wma_ball_iron")
    end = Vector(path[-1])
    d = (end - Vector(path[-2])).normalized()
    # shackle + ball, built along +Z (ball 'top' = +Z) then aimed back along the chain
    ball = []
    ball.append(tube([(-0.07, 0, 0.62), (-0.08, 0, 0.78), (0, 0, 0.86), (0.08, 0, 0.78), (0.07, 0, 0.62)], 0.032,
                     color="steel", segs=8, smooth=3))
    ball.append(cyl(0.03, 0.22, loc=(0, 0, 0.62), rot=(0, 90, 0), color="steel_dark", segs=8))
    ball.append(box((0.07, 0.12, 0.12), loc=(0, 0, 0.6), color="wma_ball_iron", bevel=0.015))
    ball.append(lathe([(0.0, -0.58), (0.28, -0.54), (0.48, -0.36), (0.56, -0.08), (0.55, 0.14), (0.46, 0.36),
                       (0.3, 0.5), (0.2, 0.56), (0.0, 0.58)], color="wma_ball_iron", segs=28))
    ball.append(torus(0.56, 0.022, loc=(0, 0, 0.0), color="wma_ball_iron", seg=32, seg2=6))
    ball.append(lathe([(0.22, 0.52), (0.2, 0.58), (0.12, 0.6), (0.0, 0.6)], color="steel_dark", segs=16))
    c0 = end + d * 0.1
    for o in ball:
        xform(o, Matrix.Translation(c0 + d * 0.86) @ (-d).to_track_quat('Z', 'Y').to_matrix().to_4x4())
    p += ball
    export_heavy(p, "Wrecking-Ball Flail", ROB2 + " Single mesh in a mid-swing pose: chain and ball rise from the "
                 "swivel eye at z~1.2. For real physics, rebuild the chain with RopeConstraints.")


def lumberjack_axe():
    """Uncommon. Barkback Boar. A classic felling axe: faded red-painted head with a bright ground bit,
    poll, wedge in the eye, and a long curved hickory haft with a fawn-foot knob."""
    p = []
    zs = [-1.8 + i * 0.3 for i in range(15)]
    cy = [0.035 * math.sin((z + 1.8) / 4.4 * math.pi * 1.2) - 0.04 * max(0.0, (-1.45 - z) / 0.35) for z in zs]
    rx = [0.07 if z > -1.5 else 0.08 for z in zs]
    ry = [0.095 if z > -1.5 else 0.12 for z in zs]
    p.append(ell_loft(zs, rx, ry, "wma_hickory", n=14, cy=cy, name="haft"))
    p.append(ell_loft([-1.86, -1.83, -1.8], [0.04, 0.075, 0.08], [0.06, 0.11, 0.12], "wma_hickory", n=14,
                      cy=[cy[0]] * 3))
    zt = 2.4
    st = [(0.24, 0.1, 2.27, 2.55), (0.22, 0.125, 2.25, 2.57), (0.12, 0.13, 2.24, 2.58), (0.0, 0.13, 2.24, 2.58),
          (-0.12, 0.122, 2.24, 2.58), (-0.25, 0.085, 2.22, 2.58), (-0.4, 0.052, 2.14, 2.63), (-0.55, 0.028, 2.05, 2.72),
          (-0.66, 0.012, 1.98, 2.79), (-0.72, 0.003, 1.95, 2.82)]
    st = [(y, hx, zb + 0.06, zt_ + 0.06) for (y, hx, zb, zt_) in st]

    def warp(i, x, y, z):
        if i >= 6:
            w = (i - 5) / 4
            y += w * 0.09 * ((z - 2.445) / 0.43) ** 2
        return (x, y, z)
    strip = [1, 0, 0, 0, 0, 0, 0, 2, 2]
    p.append(head_loft(st, "wma_axe_red", n=20, ex=0.75, ez=0.25, mats=["steel_dark", "wma_blade_worn"],
                       strip_mats=strip, warp=warp))
    p.append(cyl(0.12, 0.012, loc=(0, 0.243, 2.47), rot=(90, 0, 0), color="steel_dark", segs=16, scale=(0.8, 1.15, 1)))
    p.append(ell_loft([2.4, 2.68], [0.068, 0.066], [0.09, 0.088], "wma_hickory", n=14, cy=[cy[-1], cy[-1]]))
    p.append(box((0.15, 0.012, 0.03), loc=(0, cy[-1], 2.675), color="steel", bevel=0.004))
    export_heavy(p, "Lumberjack Axe", ROB2 + " Bit (edge) toward -Y.")


def tow_kings_hook():
    """Rare. The Tow-King (tow truck rebuilt into a scrap giant). Its forged tow J-hook with a sprung
    safety latch on a swivel clevis, mounted on a hazard-yellow pipe with black hazard bands, winch
    cable wrapped over a rubber grip, chrome collars, and a short chain hanging from the clevis."""
    p = []
    p.append(cyl(0.075, 4.5, loc=(0, 0, 0.3), color="wma_hazard", segs=16))
    for i in range(6):
        p.append(torus(0.077, 0.018, loc=(0, 0, 1.8 + i * 0.12), rot=(28, 0, 0), color="wma_tape_black", seg=16, seg2=5))
    p.append(lathe([(0.0, -2.0), (0.08, -2.0), (0.1, -1.96), (0.1, -1.82), (0.08, -1.78)], color="rubber", segs=16))
    p.append(torus(0.05, 0.016, loc=(0, 0, -2.07), rot=(0, 90, 0), color="steel", seg=12, seg2=6))
    for z0, z1 in ((-0.95, 0.75),):
        rz = [z0 + i * 0.1 for i in range(int((z1 - z0) / 0.1) + 1)]
        p.append(lathe([(0.088 + (0.01 if i % 2 else 0.0), z) for i, z in enumerate(rz)], color="rubber", segs=16))
    p.append(helix(-0.7, 0.5, 0.1, 5, 0.016, "wma_galv", pts_per_turn=16))
    for z in (-1.0, 0.8, 2.52):
        p.append(lathe([(0.078, z - 0.04), (0.092, z - 0.03), (0.092, z + 0.03), (0.078, z + 0.04)], color="chrome",
                       segs=16))
    # swivel + clevis
    p.append(cyl(0.07, 0.16, loc=(0, 0, 2.62), color="steel", segs=14))
    for sx in (-1, 1):
        p.append(box((0.03, 0.15, 0.2), loc=(sx * 0.055, 0, 2.78), color="steel_dark", bevel=0.01))
    p.append(cyl(0.025, 0.17, loc=(0, 0, 2.82), rot=(0, 90, 0), color="chrome", segs=10))
    for sx in (-1, 1):
        p.append(cyl(0.035, 0.012, loc=(sx * 0.085, 0, 2.82), rot=(0, 90, 0), color="chrome", segs=6))
    # forged J-hook
    hook = [(0, 0, 2.78), (0, 0, 3.12), (0, -0.07, 3.48), (0, -0.3, 3.72), (0, -0.6, 3.68), (0, -0.78, 3.42),
            (0, -0.74, 3.12), (0, -0.6, 2.98), (0, -0.5, 3.0)]
    rr = [0.07, 0.11, 0.12, 0.115, 0.105, 0.095, 0.08, 0.06, 0.035]
    p.append(tube(hook, rr, color="wma_steel_rough", segs=12, smooth=4, flat=0.62))
    p.append(torus(0.075, 0.035, loc=(0, 0, 2.82), rot=(0, 90, 0), color="wma_steel_rough", seg=16, seg2=8))
    latch = [(0.0, -0.11, 3.36), (0.0, -0.28, 3.24), (0.0, -0.45, 3.08)]
    p.append(tube(latch, 0.03, color="chrome", segs=8, flat=0.25, smooth=2))
    p.append(helix(3.33, 3.4, 0.03, 3, 0.008, "steel"))
    for o in p[-1:]:
        move(o, loc=(0, -0.1, 0))
    p += chain([(0.06, 0.05, 2.74), (0.12, 0.09, 2.45), (0.12, 0.08, 2.15)], link_len=0.16, wire=0.02, color="steel")
    export_heavy(p, "Tow-Kings Hook", ROB2 + " The hook's inner curve faces -Y (pulls targets in).")


def antler_cleaver():
    """Epic. The Antlered Unwritten (stag with a blank face and branches for antlers). A palmate antler
    on a crooked branch haft; a steel cleaver bit riveted along its front; tines (one turning into a
    twig); leather lashing with a jade bead socket and a small blank white mask charm."""
    p = []
    br = [(0, 0.02, -1.75), (0, -0.02, -1.0), (0.01, 0.02, -0.2), (0, -0.02, 0.6), (-0.01, 0.03, 1.4),
          (0, 0.0, 2.1), (0, 0.02, 2.62)]
    p.append(tube(br, [0.1, 0.092, 0.088, 0.088, 0.085, 0.082, 0.07], color="wma_bark_grey", segs=12, smooth=3))
    p.append(lathe([(0.0, -1.86), (0.06, -1.85), (0.1, -1.8), (0.1, -1.74)], color="wma_bark_grey", segs=12))
    for (z, a) in ((-1.35, 40), (1.0, 200), (1.75, 120)):
        r = math.radians(a)
        p.append(cone(0.035, 0.09, loc=(math.cos(r) * 0.09, math.sin(r) * 0.09, z), rot=(0, 90, a), color="bark", segs=6))
    p.append(cyl(0.09, 1.4, loc=(0, 0, -0.1), color="wood_light", segs=12))
    p += flat_bands(-0.75, 0.55, 0.093, 8, 0.15, 0.014, "leather_dark", tilt=10)
    # antler palm (loft along -Y), organic surface
    st = [(0.1, 0.05, 2.32, 2.5), (0.0, 0.08, 2.25, 2.6), (-0.15, 0.075, 2.17, 2.66), (-0.3, 0.066, 2.1, 2.74),
          (-0.45, 0.056, 2.05, 2.8), (-0.58, 0.046, 2.02, 2.82), (-0.66, 0.032, 2.03, 2.8), (-0.71, 0.014, 2.08, 2.75)]
    palm = head_loft(st, "horn", n=18, ex=0.6, ez=0.55)
    subdivide(palm, 1)
    add_noise(palm, 0.012, scale=6, seed=4)
    p.append(palm)
    bit = [(-0.6, 1.98), (-0.6, 2.86), (-0.72, 2.92), (-0.84, 2.66), (-0.88, 2.42), (-0.84, 2.16), (-0.73, 1.94)]
    p.append(yz_blade(bit, 0.075, spine=-0.6, flat=0.45, color="wma_blade_worn", name="bit"))
    for z in (2.14, 2.42, 2.7):
        p += rivet((0, -0.655, z), "X", r=0.02, length=0.12, color="bronze")
    tines = [([(0, -0.52, 2.74), (0, -0.6, 2.98), (0, -0.66, 3.18)], [0.05, 0.035, 0.008], "horn"),
             ([(0, -0.3, 2.68), (0, -0.32, 2.98), (0, -0.28, 3.26)], [0.055, 0.04, 0.008], "horn"),
             ([(0, -0.08, 2.58), (0, -0.02, 2.88), (0, 0.06, 3.08)], [0.05, 0.035, 0.008], "horn"),
             ([(0, 0.06, 2.45), (0, 0.2, 2.6), (0, 0.32, 2.66)], [0.045, 0.03, 0.007], "horn"),
             ([(0, 0.05, 3.05), (0.02, 0.15, 3.18), (0.03, 0.2, 3.32)], [0.022, 0.015, 0.004], "wma_bark_grey")]
    for pts, rr, col in tines:
        p.append(tube(pts, rr, color=col, segs=8, smooth=3))
    p.append(tube([(0, -0.02, 2.88), (0.0, 0.02, 2.98), (0.02, 0.05, 3.05)], [0.03, 0.026, 0.022], color="wma_bark_grey",
                  segs=7, smooth=2))
    # lashing at the joint, jade bead, blank mask charm
    for i in range(4):
        p.append(torus(0.1, 0.018, loc=(0, 0.0, 2.05 + i * 0.06), rot=(0, 0, 0), color="leather", seg=14, seg2=5))
    p.append(sphere(0.04, loc=(0.1, 0.0, 2.11), color="jade", segs=12, rings=8))
    p.append(tube([(0.08, 0.06, 2.05), (0.1, 0.09, 1.92), (0.1, 0.1, 1.8)], 0.008, color="wma_twine", segs=5, smooth=2))
    p.append(sphere(0.07, loc=(0.1, 0.1, 1.72), scale=(0.35, 0.85, 1.0), color="bone_white", segs=14, rings=8))
    export_heavy(p, "Antler Cleaver", ROB2 + " Jade bead = gem socket.")


def rr_spike(L=1.1, s=0.1):
    """Railroad spike built along +Y: offset head at y=0, square shank, chisel point at y=L."""
    out = []
    secs = []
    for (y, wx, wz) in ((0.04, s, s), (L * 0.75, s * 0.95, s * 0.95), (L * 0.92, s * 1.02, s * 0.45), (L, s * 1.05, 0.012)):
        secs.append([(wx / 2, y, wz / 2), (-wx / 2, y, wz / 2), (-wx / 2, y, -wz / 2), (wx / 2, y, -wz / 2)])
    out.append(loft(secs, "rust", name="shank", nobevel=False))
    out.append(box((s * 1.45, 0.06, s * 1.3), loc=(0, 0.02, s * 0.25), color="rust_dark", bevel=0.018))
    return out


def rail_spike_hammer():
    """Epic. The Last Train. A hammer head of nine railroad spikes banded together in brass-capped iron
    straps (heads and chisel points alternate on both faces), on a creosote railroad-tie
    haft with iron langets, and the Last Train's bell hanging from the pommel."""
    p = []
    zh = 2.7
    p.append(cyl(0.09, 4.75, loc=(0, 0, 0.1), color="wma_creosote", segs=8))
    for sx in (-1, 1):
        p.append(box((0.02, 0.06, 0.9), loc=(sx * 0.088, 0, zh - 0.65), color="iron", bevel=0.006))
        for z in (zh - 0.95, zh - 0.6, zh - 0.3):
            p += rivet((0, 0, z), "X", r=0.016, length=0.2, color="iron")
    p.append(box((0.34, 0.34, 0.14), loc=(0, 0, zh - 0.22), color="iron", bevel=0.02))
    for ix in (-1, 0, 1):
        for iz in (-1, 0, 1):
            sp = rr_spike()
            flip = (ix + iz) % 2 == 0
            for o in sp:
                if not flip:
                    move(o, rot=(0, 0, 180))
                move(o, loc=(ix * 0.116, -0.55 if flip else 0.55, zh + iz * 0.116))
            p += sp
    for y in (-0.26, 0.24):
        p.append(box((0.44, 0.08, 0.03), loc=(0, y, zh + 0.196), color="iron", bevel=0.007))
        p.append(box((0.44, 0.08, 0.03), loc=(0, y, zh - 0.196), color="iron", bevel=0.007))
        for sx in (-1, 1):
            p.append(box((0.03, 0.08, 0.42), loc=(sx * 0.207, y, zh), color="iron", bevel=0.007))
            p.append(cyl(0.03, 0.02, loc=(sx * 0.225, y, zh), rot=(0, 90, 0), color="brass", segs=12))
    p += flat_bands(-0.95, 0.85, 0.095, 10, 0.16, 0.014, "leather_dark", tilt=9)
    p.append(lathe([(0.0, -2.2), (0.08, -2.2), (0.11, -2.15), (0.105, -2.08), (0.09, -2.05)], color="brass", segs=16))
    p.append(torus(0.04, 0.012, loc=(0, 0, -2.25), rot=(0, 90, 0), color="brass", seg=12, seg2=5))
    p.append(lathe([(0.0, -2.31), (0.03, -2.3), (0.045, -2.33), (0.06, -2.42), (0.085, -2.53), (0.1, -2.56), (0.09, -2.57),
                    (0.0, -2.5)], color="bronze", segs=20))
    p.append(sphere(0.03, loc=(0, 0, -2.55), color="iron", segs=10, rings=6))
    export_heavy(p, "Rail-Spike Hammer", ROB2 + " Striking faces at -Y and +Y.")


def avalanche_maul():
    """Epic. Avalanche Golem (Frostbound). A maul whose head is a chunk of the golem's packed snow-and-rock
    Avalanche Core, caged in riveted iron bands with octagonal iron striking plates; ice crystals grow
    out of it, icicles hang beneath; frost-rimed iron-shod haft; diamond gem socket on the cage."""
    p = []
    zh = 2.72
    p.append(cyl(0.088, 4.7, loc=(0, 0, 0.05), color="wood_dark", segs=12))
    for sx in (-1, 1):
        p.append(box((0.02, 0.07, 1.1), loc=(sx * 0.088, 0, zh - 0.8), color="iron", bevel=0.006))
        p += rivet((0, 0, zh - 1.2), "X", r=0.016, length=0.2, color="iron")
    p.append(rock(0.42, loc=(0, 0, zh), color="stone", seed=21, scale=(0.95, 1.35, 0.9), jitter=0.16))
    p.append(rock(0.3, loc=(0, 0.05, zh + 0.18), color="snow", seed=5, scale=(1.0, 1.4, 0.55), jitter=0.2))
    import random as _r
    rnd = _r.Random(8)
    for k in range(11):
        a = rnd.uniform(0, 2 * math.pi)
        y = rnd.uniform(-0.35, 0.35)
        d = Vector((math.cos(a), 0, math.sin(a)))
        base = Vector((d.x * 0.3, y, zh + d.z * 0.28))
        L = rnd.uniform(0.24, 0.4)
        c = cone(0.07, L, color="ice", segs=6)
        move(c, loc=(0, 0, L / 2))
        align_z(c, base, base + Vector((d.x, rnd.uniform(-0.3, 0.3), d.z + 0.3)))
        p.append(c)
    for sy in (-1, 1):
        p.append(cyl(0.25, 0.08, loc=(0, sy * 0.57, zh), rot=(90, 0, 0), color="iron", segs=8))
        p.append(cyl(0.19, 0.12, loc=(0, sy * 0.51, zh), rot=(90, 0, 0), color="iron", segs=8))
        for k in range(8):
            a = 2 * math.pi * k / 8 + math.pi / 8
            p.append(sphere(0.022, loc=(math.cos(a) * 0.2, sy * 0.615, zh + math.sin(a) * 0.2), color="steel_dark",
                            segs=8, rings=5))
    for y in (-0.3, 0.3):
        ring = [(math.cos(a) * 0.37, y, zh + math.sin(a) * 0.34) for a in [2 * math.pi * k / 20 for k in range(20)]]
        p.append(closed_tube(ring, 0.03, "iron", segs=6, flat=1.0))
    for x in (-0.38, 0.38):
        p.append(box((0.04, 1.08, 0.07), loc=(x, 0, zh), color="iron", bevel=0.01))
    p.append(lathe([(0.0, -0.002), (0.06, 0.0), (0.06, 0.03), (0.0, 0.035)], loc=(0.39, 0, zh), rot=(0, 90, 0),
                   color="gold", segs=12))
    p.append(sphere(0.04, loc=(0.42, 0, zh), scale=(0.6, 1, 1), color="diamond", segs=12, rings=8))
    for k in range(6):
        y = -0.4 + k * 0.16
        L = 0.1 + 0.08 * ((k * 7) % 3) / 2
        p.append(cone(0.03, L, loc=(0.0 + 0.05 * (k % 2), y, zh - 0.3 - L / 2), rot=(180, 0, 0), color="ice", segs=6))
    p += flat_bands(-0.95, 0.85, 0.093, 10, 0.16, 0.014, "leather", tilt=9)
    for (z, a) in ((1.1, 30), (1.4, 160), (-1.2, 250)):
        r = math.radians(a)
        p.append(sphere(0.06, loc=(math.cos(r) * 0.085, math.sin(r) * 0.085, z), scale=(0.5, 0.5, 1.4), color="frost",
                        segs=10, rings=6))
    p.append(lathe([(0.0, -2.3), (0.06, -2.3), (0.1, -2.24), (0.095, -2.12)], color="iron", segs=12))
    export_heavy(p, "Avalanche Maul", ROB2 + " Diamond = gem socket.")


def elephant_tusk_glaive():
    """Legendary. Mission: Hannibal (Historical: bronze). A glaive whose blade is a whole curved elephant
    tusk with a steel edge set into its convex side, seated in an ornate bronze socket on a long ash
    shaft with bronze bands, a leather grip, purple Carthaginian streamers and a bronze butt spike."""
    p = []
    zb, zt = -2.7, 3.45
    p.append(cyl(0.085, zt - zb, loc=(0, 0, (zb + zt) / 2), color="wood_light", segs=14))
    p.append(lathe([(0.0, zb - 0.45), (0.025, zb - 0.38), (0.06, zb - 0.15), (0.09, zb - 0.02), (0.09, zb + 0.08),
                    (0.085, zb + 0.12)], color="bronze", segs=14))
    for z in (-1.9, -0.75, 0.75, 1.8, 2.7):
        p.append(torus(0.088, 0.02, loc=(0, 0, z), color="bronze", seg=16, seg2=6))
    p += flat_bands(-0.62, 0.62, 0.088, 8, 0.16, 0.014, "leather", tilt=10)
    p.append(lathe([(0.088, zt - 0.1), (0.1, zt), (0.1, zt + 0.08), (0.12, zt + 0.12), (0.12, zt + 0.2), (0.1, zt + 0.24),
                    (0.115, zt + 0.32), (0.13, zt + 0.4), (0.13, zt + 0.48), (0.11, zt + 0.52)], color="bronze", segs=20))
    for z in (zt + 0.16, zt + 0.44):
        p.append(torus(0.125, 0.014, loc=(0, 0, z), color="gold", seg=20, seg2=6))
    for sx in (1, -1):
        p.append(sphere(0.035, loc=(sx * 0.12, 0, zt + 0.3), scale=(0.5, 1, 1), color="ruby", segs=10, rings=6))
    z0 = zt + 0.46
    W = lambda t: 0.27 * (1 - t ** 1.6) + 0.002
    spine = lambda t: 0.12
    th = lambda t: 0.19 * (1 - t ** 1.3) + 0.004
    p.append(blade1(z0, z0 + 2.45, edge=lambda t: spine(t) - W(t), spine=spine, thick=th, n=34, ridge=0.52,
                    hamon=lambda t: 0.1, back="round", curve=lambda t: 0.6 * t ** 1.9, color="wma_ivory",
                    edge_color="wma_edge"))
    for i in range(4):
        t = 0.08 + 0.09 * i
        ring = closed_tube(oval(th(t) / 2 + 0.002, W(t) / 2 + 0.004, 20), 0.009, "bone_dark", segs=5)
        p.append(move(ring, loc=(0, 0.12 - W(t) / 2 + 0.6 * t ** 1.9, z0 + 2.45 * t)))
    for k, (dx, ln) in enumerate(((0.05, 0.95), (-0.05, 0.8))):
        def shp(u, v, k=k):
            return (0.0, 0.05 * math.sin(v * 5 + k) * v, 0.0)
        sh = sheet(0.09, ln, nx=2, ny=8, shape=shp, thickness=0.01, color="cloth_purple")
        move(sh, rot=(0, 0, 90))
        move(sh, loc=(0.11 + dx * 0.2, 0.0 + dx, zt + 0.02))
        p.append(sh)
    p.append(torus(0.1, 0.016, loc=(0, 0, zt + 0.02), color="gold", seg=18, seg2=6))
    export_heavy(p, "Elephant-Tusk Glaive", "Tool Handle: polearm; main grip at pivot, shaft along +Z, tusk edge "
                 "toward -Y. Historical grade (bronze).", fit=9.0)


def myth_engine_piston():
    """Legendary. Myth Engine Atlas (war machine). A war-hammer built around a salvaged steam piston:
    olive-drab finned cylinder with bolted flanges, a chrome rod driving a steel ram (the striking
    face), pressure gauge, valve wheel and vent stack on the head; copper steam lines run down a
    gunmetal haft to a vent trigger by the grip."""
    p = []
    zh = 2.62
    p.append(cyl(0.08, 4.6, loc=(0, 0, 0.0), color="gunmetal", segs=16))
    p.append(lathe([(0.0, -2.36), (0.09, -2.35), (0.11, -2.28), (0.1, -2.2), (0.085, -2.16)], color="steel_dark", segs=16))
    rz = [-0.92 + i * 0.1 for i in range(18)]
    p.append(lathe([(0.088 + (0.012 if i % 2 else 0.0), z) for i, z in enumerate(rz)], color="rubber", segs=16))
    for sx in (-1, 1):
        pipe = [(sx * 0.13, 0.03, zh - 0.25), (sx * 0.12, 0.05, zh - 0.6), (sx * 0.11, 0.05, 1.1), (sx * 0.1, 0.05, 1.0)]
        p.append(tube(pipe, 0.024, color="copper", segs=8, smooth=2))
        for z in (zh - 0.55, 1.5, 1.15):
            p.append(box((0.07, 0.06, 0.035), loc=(sx * 0.105, 0.04, z), color="steel_dark", bevel=0.008))
    p.append(box((0.24, 0.14, 0.05), loc=(0, 0.05, 1.03), color="steel_dark", bevel=0.01))
    p.append(tube([(0, -0.08, 1.0), (0, -0.2, 0.92), (0, -0.22, 0.78)], 0.02, color="brass", segs=8, smooth=2))
    p.append(sphere(0.03, loc=(0, -0.22, 0.76), color="paint_red", segs=10, rings=6))
    # head: cylinder along Y
    p.append(cyl(0.24, 0.72, loc=(0, 0.12, zh), rot=(90, 0, 0), color="wma_olive", segs=24))
    for i in range(5):
        p.append(cyl(0.285, 0.025, loc=(0, -0.08 + i * 0.1, zh), rot=(90, 0, 0), color="wma_olive", segs=24))
    for y in (-0.26, 0.5):
        p.append(cyl(0.3, 0.06, loc=(0, y, zh), rot=(90, 0, 0), color="gunmetal", segs=24))
        for k in range(8):
            a = 2 * math.pi * k / 8
            p.append(cyl(0.028, 0.05, loc=(math.cos(a) * 0.255, y + (-0.04 if y < 0 else 0.04), zh + math.sin(a) * 0.255),
                         rot=(90, 0, 0), color="steel_dark", segs=6))
    p.append(cyl(0.18, 0.12, loc=(0, 0.58, zh), rot=(90, 0, 0), color="gunmetal", segs=20))
    p.append(cyl(0.095, 0.46, loc=(0, -0.5, zh), rot=(90, 0, 0), color="chrome", segs=18))
    p.append(cyl(0.12, 0.05, loc=(0, -0.29, zh), rot=(90, 0, 0), color="brass", segs=18))
    p.append(lathe([(0.0, 0.0), (0.2, 0.0), (0.23, 0.03), (0.23, 0.15), (0.2, 0.19), (0.0, 0.205)],
                   loc=(0, -0.72, zh), rot=(90, 0, 0), color="steel_dark", segs=24))
    # gauge, vent stack, valve wheel
    p.append(cyl(0.035, 0.12, loc=(0, 0.25, zh + 0.27), color="brass", segs=10))
    p.append(cyl(0.08, 0.05, loc=(0.0, 0.25, zh + 0.36), rot=(0, 90, 0), color="brass", segs=20))
    for sx in (1, -1):
        p.append(cyl(0.065, 0.012, loc=(sx * 0.024, 0.25, zh + 0.36), rot=(0, 90, 0), color="paper", segs=20))
        p.append(box((0.01, 0.01, 0.055), loc=(sx * 0.032, 0.25, zh + 0.37), rot=(30, 0, 0), color="paint_red"))
    p.append(tube([(0, 0.48, zh + 0.15), (0, 0.5, zh + 0.38), (0, 0.6, zh + 0.5)], 0.045, color="copper", segs=10, smooth=2))
    p.append(lathe([(0.045, 0.0), (0.06, 0.02), (0.06, 0.08), (0.05, 0.1)], loc=(0, 0.6, zh + 0.5), rot=(-50, 0, 0),
                   color="brass", segs=12))
    p.append(torus(0.1, 0.014, loc=(0.0, 0.7, zh), rot=(90, 0, 0), color="paint_red", seg=20, seg2=5))
    for k in range(4):
        a = math.pi * k / 4
        p.append(cyl(0.01, 0.2, loc=(0, 0.7, zh), rot=(0, math.degrees(a), 0), color="paint_red", segs=6))
    p.append(cyl(0.03, 0.1, loc=(0, 0.66, zh), rot=(90, 0, 0), color="brass", segs=8))
    # saddle clamp holding the head on the haft
    p.append(box((0.22, 0.34, 0.12), loc=(0, 0.12, zh - 0.27), color="gunmetal", bevel=0.02))
    for y in (-0.02, 0.26):
        p.append(torus(0.25, 0.02, loc=(0, y, zh), rot=(-90, 0, 0), color="steel_dark", seg=24, seg2=5, arc=180,
                       scale=(1.04, 1.04, 1)))
    export_heavy(p, "Myth Engine Piston", ROB2 + " Striking ram (-Y). Steam blast VFX from the vent stack (+Y top).")


def steel_driving_hammer():
    """Legendary. Mission: John Henry (Fable: silver-blue). The long slender spike maul John Henry raced
    the steam drill with: a narrow octagonal head with silver inlay rings, a long hickory handle worn
    dark where his hands went, steel wedges, and a red bandana knotted at the throat."""
    p = []
    zh = 2.55
    zs = [-2.45, -2.4, -1.5, 0.0, 1.5, 2.3, 2.62]
    p.append(ell_loft(zs, [0.06, 0.07, 0.066, 0.064, 0.064, 0.072, 0.07], [0.075, 0.088, 0.084, 0.08, 0.08, 0.09, 0.088],
                      "wma_hickory", n=14, name="handle"))
    for (z0, z1) in ((-1.0, -0.2), (0.25, 1.0)):
        p.append(ell_loft([z0, z0 + 0.05, z1 - 0.05, z1], [0.064, 0.067, 0.067, 0.064], [0.08, 0.083, 0.083, 0.08],
                          "wood_dark", n=14))
    head = lathe([(0.0, -0.6), (0.055, -0.6), (0.068, -0.57), (0.062, -0.52), (0.085, -0.32), (0.11, -0.12),
                  (0.118, 0.0), (0.11, 0.12), (0.085, 0.32), (0.072, 0.5), (0.08, 0.55), (0.068, 0.59), (0.0, 0.6)],
                 color="wma_blade", segs=8)
    move(head, scale=(1.25, 1.25, 1.2))
    move(head, rot=(90, 22.5, 0))
    move(head, loc=(0, 0, zh))
    p.append(head)
    for y in (-0.53, 0.5):
        r = 0.1 if y < 0 else 0.098
        p.append(torus(r, 0.01, loc=(0, y, zh), rot=(90, 0, 0), color="silver", seg=16, seg2=5))
    p.append(box((0.15, 0.012, 0.03), loc=(0, 0.0, zh + 0.14), color="steel", bevel=0.004))
    p.append(box((0.012, 0.15, 0.03), loc=(0, 0.0, zh + 0.14), color="steel", bevel=0.004))
    p.append(sphere(0.035, loc=(0.125, 0, zh), scale=(0.5, 1, 1), color="sapphire", segs=10, rings=6))
    # red bandana knotted under the head
    p.append(torus(0.085, 0.03, loc=(0, 0, zh - 0.2), color="cloth_red", seg=16, seg2=6, scale=(0.9, 1.1, 1)))
    p.append(sphere(0.05, loc=(0.06, -0.07, zh - 0.21), color="cloth_red", segs=10, rings=6))
    for k, (dy, L) in enumerate(((-0.02, 0.28), (0.04, 0.22))):
        def shp(u, v, k=k):
            return (0.0, 0.03 * math.sin(v * 4 + k), 0.0)
        sh = sheet(0.06, L, nx=2, ny=6, shape=shp, thickness=0.012, color="cloth_red")
        move(sh, rot=(0, 0, 90 + 25 * (k * 2 - 1)))
        move(sh, loc=(0.08, -0.09 + dy, zh - 0.21))
        p.append(sh)
    export_heavy(p, "Steel-Driving Hammer", ROB2 + " Fable grade (silver accents).")


def craterheart():
    """Mythic. The Crater Heart (still-beating core of the first fallen star). Hammer head of meteorite
    crust plates around a molten core that glows through the seams (Neon ember), held in blackened iron
    bands on a heat-tempered blacksteel haft."""
    p = []
    zh = 2.72
    p.append(cyl(0.085, 4.75, loc=(0, 0, 0.1), color="wma_blacksteel", segs=14))
    for z, c in ((zh - 0.42, "bronze"), (zh - 0.55, "copper"), (zh - 0.68, "bronze")):
        p.append(torus(0.087, 0.018, loc=(0, 0, z), color=c, seg=16, seg2=5))
    p.append(ico(0.4, loc=(0, 0, zh), subdiv=2, scale=(0.95, 1.2, 0.95), color="glow_ember"))
    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    for i, d in enumerate(dirs):
        sc = [1.0, 1.0, 1.0]
        ax = [abs(c) for c in d].index(1)
        sc[ax] = 0.4
        off = 0.36 if ax != 1 else 0.46
        p.append(rock(0.26, loc=(d[0] * off, d[1] * off, zh + d[2] * off), color="wma_ash_crust", seed=30 + i,
                      scale=tuple(sc), jitter=0.16, subdiv=3))
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                p.append(rock(0.13, loc=(sx * 0.3, sy * 0.37, zh + sz * 0.3), color="wma_meteor_rock",
                              seed=40 + sx + 2 * sy + 4 * sz, jitter=0.22, subdiv=2))
    for y in (-0.2, 0.2):
        ring = [(math.cos(a) * 0.43, y, zh + math.sin(a) * 0.43) for a in [2 * math.pi * k / 20 for k in range(20)]]
        p.append(closed_tube(ring, 0.03, "wma_blacksteel", segs=6))
    p.append(box((0.24, 0.5, 0.12), loc=(0, 0, zh - 0.44), color="wma_blacksteel", bevel=0.02))
    p += flat_bands(-0.95, 0.85, 0.09, 10, 0.16, 0.014, "leather_dark", tilt=9)
    p.append(lathe([(0.0, -2.28), (0.07, -2.27), (0.1, -2.2), (0.095, -2.1)], color="wma_blacksteel", segs=14))
    export_heavy(p, "Craterheart", ROB2 + " _Glow = molten core seen through the crust (Neon ember).")


def titanfall():
    """Celestial. Forged from Craterheart at the Celestial Forge. A white-gold hammer shaped like a falling
    star: faceted star-boss striking face with a starlight emblem, a comet body sweeping into four tail
    fins, a white-gold halo seam (Neon) and a refined white-gold haft with star rings."""
    p = []
    zh = 2.7
    p.append(cyl(0.082, 4.8, loc=(0, 0, 0.1), color="wma_whitegold", segs=16))
    for z in (-1.1, 1.0, 1.9):
        p.append(torus(0.088, 0.02, loc=(0, 0, z), color="wma_whitegold_pale", seg=16, seg2=6))
        for k in range(4):
            a = math.pi / 2 * k
            p.append(cone(0.022, 0.07, loc=(math.cos(a) * 0.12, math.sin(a) * 0.12, z), rot=(0, 90, math.degrees(a)),
                          color="wma_whitegold_pale", segs=5))
    p.append(grip_white := ell_loft([-0.95, -0.9, 0.85, 0.9], [0.083, 0.09, 0.09, 0.083], [0.083, 0.09, 0.09, 0.083],
                                    "wma_same", n=16))
    for ph in (0.0, math.pi):
        p.append(helix(-0.88, 0.83, 0.093, 9, 0.009, "wma_whitegold", phase=ph))
    p.append(lathe([(0.0, -2.38), (0.06, -2.36), (0.11, -2.28), (0.1, -2.18), (0.085, -2.14)], color="wma_whitegold", segs=16))
    # comet body along +Y
    body = lathe([(0.0, -0.36), (0.3, -0.36), (0.34, -0.3), (0.34, -0.12), (0.3, 0.05), (0.24, 0.25), (0.16, 0.48),
                  (0.08, 0.72), (0.0, 0.9)], color="wma_whitegold_pale", segs=24)
    move(body, rot=(-90, 0, 0))
    move(body, loc=(0, 0, zh))
    p.append(body)
    face = cyl(0.3, 0.06, loc=(0, -0.385, zh), rot=(90, 0, 0), color="wma_whitegold", segs=24)
    p.append(face)
    p.append(torus(0.3, 0.025, loc=(0, -0.385, zh), rot=(90, 0, 0), color="wma_whitegold_pale", seg=28, seg2=6))
    st = yz_slab([(y, z) for (y, z) in star4(0.2, 0.2, waist=0.25)], 0.03, color="glow_star")
    move(st, rot=(0, 0, 90))
    move(st, loc=(0, -0.415, zh))
    p.append(st)
    p.append(torus(0.345, 0.022, loc=(0, -0.18, zh), rot=(90, 0, 0), color="glow_whitegold", seg=32, seg2=6))
    for k in range(4):
        a = math.pi / 4 + math.pi / 2 * k
        dx, dz = math.cos(a), math.sin(a)
        fin = [(dx * 0.22, 0.0, zh + dz * 0.22), (dx * 0.33, 0.35, zh + dz * 0.33), (dx * 0.36, 0.72, zh + dz * 0.36),
               (dx * 0.3, 1.0, zh + dz * 0.3)]
        p.append(tube(fin, [0.05, 0.045, 0.03, 0.004], color="wma_whitegold", segs=8, smooth=3, flat=0.35))
    for k in range(6):
        a = 2 * math.pi * k / 6
        p.append(ico(0.03, loc=(math.cos(a) * 0.3, -0.37, zh + math.sin(a) * 0.3), subdiv=1, color="glow_star"))
    p.append(box((0.24, 0.36, 0.14), loc=(0, 0.0, zh - 0.36), color="wma_whitegold", bevel=0.03))
    export_heavy(p, "Titanfall", ROB2 + " Celestial. _Glow: starlight emblem on the face, halo seam (Neon).")


def star4(r_long, r_short, waist=0.28, n=4):
    pts = []
    for k in range(n * 2):
        a = math.pi * k / n
        r = (r_long if (k // 2) % 2 == 0 else r_short) if k % 2 == 0 else waist * min(r_long, r_short) * 1.4
        pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


BUILDERS = [
    ("Girder_Greatsword", girder_greatsword),
    ("Wrecking_Ball_Flail", wrecking_ball_flail),
    ("Lumberjack_Axe", lumberjack_axe),
    ("Tow_Kings_Hook", tow_kings_hook),
    ("Antler_Cleaver", antler_cleaver),
    ("Rail_Spike_Hammer", rail_spike_hammer),
    ("Avalanche_Maul", avalanche_maul),
    ("Elephant_Tusk_Glaive", elephant_tusk_glaive),
    ("Myth_Engine_Piston", myth_engine_piston),
    ("Steel_Driving_Hammer", steel_driving_hammer),
    ("Craterheart", craterheart),
    ("Titanfall", titanfall),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
