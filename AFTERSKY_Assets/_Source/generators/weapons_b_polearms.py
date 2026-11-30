"""AFTERSKY weapons B: Spears & Polearms (8) and Scythes (7).
Melee convention: grip centre at the origin, shaft along +Z, cutting edge toward -Y.
Scythes: snath along +Z; the blade projects forward (-Y) from the top with its sharp edge on the inner
(lower) curve, so a forward sweep/pull reaps toward the wielder.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/weapons_b_polearms.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weapons_b_common import *  # noqa

SP = CATS["spear"]
SC = CATS["scythe"]
SPEAR_NOTE = "Tool Handle. Two-handed polearm: grip (rear hand) at pivot, shaft along +Y in Roblox, edge forward."
SCYTHE_NOTE = ("Tool Handle. Grip at pivot, snath along +Y in Roblox; blade projects forward (-Z in Roblox) "
               "from the top, sharp edge on its inner curve.")

D("wpnb_bronze_b", "metal", "ad7d42", rough=0.46, tarnish=0.25)
D("wpnb_cornel", "wood", "7d5038")
D("wpnb_purple_leather", "leather", "4a3050")
D("wpnb_moth_wing", "feather", "b3a487")
D("wpnb_rod_glass", "glass", "3f6f8c", rough=0.05)
D("wpnb_sentinel", "enamel", "d5d8d6")


def frange(a, b, step):
    out, x = [], a
    while x <= b + 1e-9:
        out.append(x)
        x += step
    return out


def blade_frame(objs, z0=0.0, x0=0.0):
    """Map blade-local coords (x along, y width (edge -y), z thickness) like blade_up()."""
    return xf(objs, rot=(0, -90, 0), loc=(x0, 0, z0))


def scythe_frame(objs, at):
    """Map scythe-blade-local coords (x out along the blade, y up, z thickness) to the world."""
    return xf(objs, rot=(90, 0, -90), loc=at)


def scythe_blade(path, widths, thick, color, at=(0, 0, 4.2), flat=0.5, rib=None, back=0.3):
    b = sweep_blade(path, widths, thick, color=color, flat=flat, side=-1, back=back)
    scythe_frame(b, at)
    out = [b]
    if rib:
        pts = [(x, y - 0.035, 0.0) for x, y in path[:-1]]
        r = tube(pts, radius=rib[0], color=rib[1], segs=8, smooth=4, name="rib")
        scythe_frame(r, at)
        out.append(r)
    return out


def scythe_edge_strip(path, widths, at, color, inset=0.012, r=0.012, cut=0):
    pts = edge_path(path, widths, side=-1, inset=inset)
    if cut:
        pts = pts[:-cut]
    t = tube(pts, radius=r, color=color, segs=6, name="edge")
    scythe_frame(t, at)
    return t


def taper_helix(z0, z1, r0, r1, turns, tr, color, per_turn=16, phase=0.0):
    n = max(int(turns * per_turn), 4)
    pts = []
    for i in range(n + 1):
        s = i / n
        a = phase + 2 * math.pi * turns * s
        r = r0 + (r1 - r0) * s
        pts.append((r * math.cos(a), r * math.sin(a), z0 + (z1 - z0) * s))
    return tube(pts, radius=tr, color=color, segs=6, name="thelix")


def surface_bits(n, z0, z1, r, make, seed=0):
    """Place n small objects on a vertical cylinder of radius r; make(loc, outward_dir) -> object."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        z = rnd.uniform(z0, z1)
        d = Vector((math.cos(a), math.sin(a), 0))
        out.append(make(Vector((0, 0, z)) + d * r, d, rnd))
    return out


# =================================================================================================
# SPEARS AND POLEARMS
# =================================================================================================
def pipe_spear():
    """Common. 'A pipe with a knife taped to it.'"""
    p = []
    R = 0.11
    p.append(cyl(R, 3.95, loc=(0, 0, -0.62), color="wpnb_galv", segs=16))                       # -2.6 .. 1.35
    p.append(lathe([(0.0, 1.3), (0.106, 1.3), (0.106, 3.88), (0.084, 3.88), (0.084, 3.55), (0.0, 3.55)],
                   color="wpnb_iron_rusty", segs=16))
    p.append(lathe([(0.108, 1.15), (0.14, 1.15), (0.148, 1.18), (0.148, 1.47), (0.14, 1.5), (0.108, 1.5)],
                   color="iron", segs=16))
    for i in range(3):
        p.append(torus(0.108, 0.006, loc=(0, 0, 1.12 - i * 0.025), color="wpnb_galv", seg=16, seg2=4))
        p.append(torus(0.106, 0.006, loc=(0, 0, 1.53 + i * 0.025), color="wpnb_iron_rusty", seg=16, seg2=4))
    p.append(lathe([(0.0, -2.8), (0.1, -2.8), (0.14, -2.76), (0.147, -2.68), (0.147, -2.5), (0.125, -2.47),
                    (0.1, -2.47)], color="iron", segs=16))
    # rag grip wrap + tied tails
    p.append(wrap(R, -0.8, 0.8, 11, w=0.15, t=0.012, color="wpnb_rag"))
    p.append(band(R + 0.012, R + 0.012, 0.1, 0.022, loc=(0, 0, 0.84), color="wpnb_rag", n=20))
    p.append(tube([(0.12, 0.0, 0.84), (0.16, -0.05, 0.66), (0.17, -0.08, 0.45), (0.16, -0.07, 0.3)],
                  radius=0.012, flat=3.5, color="wpnb_rag", segs=6, smooth=3))
    p.append(tube([(0.1, 0.06, 0.84), (0.13, 0.12, 0.66), (0.12, 0.15, 0.52)], radius=0.012, flat=3.5,
                  color="wpnb_rag", segs=6, smooth=3))
    # kitchen knife, handle against the pipe flank
    KX = 0.165
    p.append(box((0.1, 0.18, 0.8), loc=(KX, 0, 3.58), color="plastic_black", bevel=0.03))
    for z in (3.25, 3.88):
        p.append(cyl(0.022, 0.12, loc=(KX, 0, z), rot=(0, 90, 0), color="wpnb_steel_worn", segs=8))
    p.append(box((0.07, 0.2, 0.06), loc=(KX, 0, 4.0), color="steel", bevel=0.015))
    edge = [(0.0, -0.19), (0.45, -0.2), (0.85, -0.17), (1.12, -0.1), (1.3, -0.02), (1.4, 0.07), (1.25, 0.1),
            (0.6, 0.11), (0.0, 0.11)]
    p.append(blade_up(edge, thickness=0.04, spine=0.1, flat=0.5, color="wpnb_steel_worn", z0=4.02, x0=KX))
    # duct tape: overlapping bands around pipe + handle
    for i, z in enumerate((3.32, 3.43, 3.54, 3.65, 3.76)):
        p.append(band(0.18 + 0.004 * i, 0.13 + 0.004 * i, 0.13, 0.016, loc=(0.045, 0, z),
                      rot=(4 if i % 2 else -4, 0, 0), color="tape_grey", p=3.5, n=28))
    tail = sheet(0.12, 0.26, nx=2, ny=5, thickness=0.012, color="tape_grey",
                 shape=lambda u, v: (0, -0.14 * v * v, 0))
    K.move(tail, rot=(0, 0, 90), loc=(0.25, -0.03, 3.83))
    p.append(tail)
    p.append(helix(0.185, 3.15, 3.24, 4, tr=0.008, color="wpnb_copper_worn", center=(0.045, 0), per_turn=18))
    K.export_asset(p, safe_name("Pipe Spear"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Common. Galvanised + rusty pipe joined by a coupling, kitchen knife duct-taped on top.")


def signpost_pike():
    """Uncommon, +10% reach. A perforated road-sign post with a warning sign cut into a spear point."""
    p = []
    S = 0.16
    p.append(box((S, S, 7.25), loc=(0, 0, 1.325), color="wpnb_galv_clean", bevel=0.02))        # -2.3 .. 4.95
    for z in frange(-2.05, 4.65, 0.22):
        if -0.78 < z < 0.78 or 4.05 < z < 4.55:
            continue
        for dx, dy, sx, sy in ((1, 0, 0.006, 0.05), (-1, 0, 0.006, 0.05), (0, 1, 0.05, 0.006), (0, -1, 0.05, 0.006)):
            h = box((sx, sy, 0.05), loc=(dx * (S / 2 + 0.0015), dy * (S / 2 + 0.0015), z), color="soot")
            h["ak_nobevel"] = True
            p.append(h)
    # warning sign cut into a broad spear point, bolted flat against the post (-X face)
    SX = -(S / 2 + 0.018)
    outline = [(0.0, -0.3), (0.45, -0.37), (0.95, -0.25), (1.45, -0.06), (1.62, 0.0), (1.45, 0.06), (0.95, 0.25),
               (0.45, 0.37), (0.0, 0.3)]
    p.append(blade_up(outline, thickness=0.036, spine=0.0, flat=0.84, color="wpnb_sign_yellow", z0=4.62, x0=SX))
    for zs in (1, -1):
        border = [(x * 0.9 + 0.06, y * 0.72) for x, y in outline] + [(0.06, -0.3 * 0.72)]
        b = tube([(x, y, zs * 0.0185) for x, y in border], radius=0.011, flat=0.5, color="wpnb_lacquer", segs=5)
        blade_frame(b, 4.62, SX)
        p.append(b)
        arrow_pts = [(0.4, -0.12, zs * 0.019), (0.62, -0.11, zs * 0.019), (0.8, 0.0, zs * 0.019),
                     (0.9, 0.07, zs * 0.019)]
        a = tube(arrow_pts, radius=0.022, flat=0.35, color="wpnb_lacquer", segs=6, smooth=3)
        head = slab([(0.0, -0.08), (0.14, 0.0), (0.0, 0.08)], thickness=0.012, color="wpnb_lacquer")
        K.move(head, rot=(0, 0, 25), loc=(0.88, 0.06, zs * 0.019))
        blade_frame([a, head], 4.62, SX)
        p += [a, head]
    for z in (4.76, 4.88):
        p.append(cyl(0.035, 0.03, loc=(SX - 0.02, 0, z), rot=(0, 90, 0), segs=6, color="steel"))
        p.append(rod((SX, 0, z), (S / 2 + 0.03, 0, z), 0.014, "steel_dark", segs=6))
        p.append(hexnut((S / 2 + 0.02, 0, z), d=(1, 0, 0), r=0.032, h=0.025, color="steel"))
    # bracket crossbar with amber reflectors + sign clamp
    p.append(box((0.05, 0.64, 0.05), loc=(0, 0, 4.45), color="wpnb_galv_clean", bevel=0.01))
    for y in (-0.32, 0.32):
        p.append(cyl(0.055, 0.025, loc=(-0.03, y, 4.45), rot=(0, 90, 0), color="glass_amber", segs=14))
        p.append(cyl(0.062, 0.02, loc=(-0.01, y, 4.45), rot=(0, 90, 0), color="steel", segs=14))
    p.append(band(0.11, 0.11, 0.1, 0.016, loc=(0, 0, 4.45), color="wpnb_galv_clean", p=4.0, n=24))
    # reflective tape stripe under the head
    p.append(band(0.083, 0.083, 0.12, 0.006, loc=(0, 0, 4.15), color="hivis_orange", p=6.0, n=28))
    # grip wrap
    p.append(wrap(0.108, -0.75, 0.75, 9, w=0.18, t=0.014, color="canvas"))
    # concrete footing still on the butt, with rebar stubs
    p.append(rock(0.3, loc=(0, 0, -2.42), color="wpnb_concrete_chunk", seed=3, scale=(1.0, 0.95, 0.95)))
    p.append(tube([(0.1, 0.05, -2.45), (0.3, 0.12, -2.6), (0.38, 0.14, -2.66)], radius=0.022, color="rust", segs=8))
    p.append(tube([(-0.1, -0.05, -2.32), (-0.28, -0.15, -2.34), (-0.36, -0.22, -2.27)], radius=0.02, color="rust",
                  segs=8))
    K.export_asset(p, safe_name("Signpost Pike"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Uncommon (+10% reach, longest common polearm). Perforated sign post, warning sign cut and "
                         "bolted on as the point, reflector bracket, concrete footing on the butt.")


def harpoon():
    """Rare. 'Throw it to reel a target in.' Diver Hollowed / Drowned Coast."""
    p = []
    p.append(cyl(0.08, 6.8, r_top=0.072, loc=(0, 0, 0.9), color="driftwood", segs=14))           # -2.5 .. 4.3
    p.append(lathe([(0.0, -2.62), (0.06, -2.62), (0.09, -2.58), (0.095, -2.45), (0.082, -2.4)], color="verdigris",
                   segs=16))
    p.append(sphere(0.05, loc=(0, 0, -2.64), color="pearl", segs=12, rings=8))
    p.append(torus(0.05, 0.012, loc=(0, 0, -2.62), color="wpnb_bronze_worn", seg=14, seg2=5))
    p.append(collar(-2.2, 0.08, 0.08, color="verdigris"))
    p.append(wrap(0.08, -0.55, 0.55, 8, w=0.15, t=0.013, color="leather_dark"))
    for z in (-0.6, 0.6):
        p.append(collar(z, 0.081, 0.06, color="wpnb_bronze_worn"))
    # socket + shank + 4-barbed toggle head
    p.append(lathe([(0.075, 4.2), (0.092, 4.22), (0.095, 4.3), (0.085, 4.32), (0.085, 4.42), (0.092, 4.45),
                    (0.075, 4.6), (0.045, 4.85), (0.035, 4.9)], color="wpnb_bronze_worn", segs=16))
    p.append(rod((0, 0, 4.85), (0, 0, 5.5), 0.03, "steel_dark", segs=10))
    head = [(0.0, -0.05), (0.13, -0.05), (0.03, -0.25), (0.33, -0.08), (0.72, 0.0), (0.33, 0.08), (0.03, 0.25),
            (0.13, 0.05), (0.0, 0.05)]
    p.append(blade_up(head, thickness=0.06, spine=0.0, flat=0.45, color="wpnb_bronze_worn", z0=5.42))
    side = blade_up([(0.0, -0.04), (0.1, -0.04), (0.02, -0.17), (0.24, -0.05), (0.32, 0.0), (0.24, 0.05),
                     (0.02, 0.17), (0.1, 0.04), (0.0, 0.04)], thickness=0.045, spine=0.0, flat=0.45, color="wpnb_bronze_worn",
                    z0=5.3)
    K.move(side, rot=(0, 0, 90))
    p.append(side)
    # line ring + kelp rope down the shaft into a coil
    p.append(torus(0.055, 0.013, loc=(0.1, 0, 4.5), rot=(90, 0, 0), color="wpnb_bronze_worn", seg=14, seg2=5))
    p.append(tube([(0.15, 0, 4.48), (0.12, -0.05, 4.32), (0.09, -0.04, 4.2)], radius=0.02, color="wpnb_kelp_rope",
                  segs=7, smooth=3))
    p.append(taper_helix(4.2, 1.2, 0.093, 0.096, 3.3, 0.02, "wpnb_kelp_rope", phase=-0.4))
    p.append(helix(0.1, 0.8, 1.2, 5, tr=0.022, color="wpnb_kelp_rope", per_turn=16))
    p.append(tube([(0.1, 0.0, 0.8), (0.15, -0.05, 0.62), (0.13, -0.12, 0.42), (0.1, -0.12, 0.3)], radius=0.02,
                  color="wpnb_kelp_rope", segs=7, smooth=3))
    # barnacles + dried kelp strand
    def barnacle(loc, d, rnd):
        o = lathe([(0.03, 0.0), (0.028, 0.02), (0.016, 0.035), (0.01, 0.03)], color="bone_white", segs=8)
        xfm(o, Matrix.Translation(loc - d * 0.006) @ rot_to(d))
        return o
    p += surface_bits(9, 3.2, 4.15, 0.073, barnacle, seed=5)
    p += surface_bits(5, -2.35, -1.9, 0.08, barnacle, seed=9)
    p.append(tube([(-0.08, 0.02, 4.42), (-0.14, 0.04, 4.2), (-0.16, 0.0, 3.95), (-0.13, -0.03, 3.75)],
                  radius=0.012, flat=3.0, color="kelp", segs=6, smooth=3))
    K.export_asset(p, safe_name("Harpoon"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Rare (throwable). Driftwood shaft, bronze 4-barbed toggle head, kelp line + coil, barnacles, "
                         "brine pearl in the butt cap.")


def phalanx_dory():
    """Epic. +20% damage beside an ally. Frozen Legionary: a rimed Greek dory."""
    p = []
    HZ = 3.9            # blade base
    p.append(cyl(0.085, 6.45, r_top=0.075, loc=(0, 0, 0.3), color="wpnb_ashwood", segs=14))    # -2.925 .. 3.525
    leaf = [(0.0, -0.1), (0.22, -0.2), (0.62, -0.23), (1.05, -0.17), (1.42, -0.07), (1.68, 0.0), (1.42, 0.07),
            (1.05, 0.17), (0.62, 0.23), (0.22, 0.2), (0.0, 0.1)]
    p.append(blade_up(leaf, thickness=0.08, spine=0.0, flat=0.32, color="wpnb_bronze_b", z0=HZ))
    p.append(lathe([(0.045, HZ - 0.02), (0.038, HZ + 0.55), (0.025, HZ + 1.2), (0.0, HZ + 1.6)], color="wpnb_bronze_b",
                   segs=8))
    p.append(lathe([(0.078, 3.4), (0.094, 3.42), (0.098, 3.5), (0.088, 3.55), (0.082, 3.67), (0.09, 3.71),
                    (0.07, 3.8), (0.05, 3.92)], color="wpnb_bronze_b", segs=16))
    for z in (3.48, 3.69):
        p.append(torus(0.093, 0.009, loc=(0, 0, z), color="wpnb_silver_worn", seg=18, seg2=5))
    # silver inlay chevrons on both faces
    for xs in (1, -1):
        for k, z in enumerate((HZ + 0.16, HZ + 0.32)):
            w = 0.12 - k * 0.03
            c = tube([(0, -w, z - 0.05), (0, 0, z + 0.04), (0, w, z - 0.05)], radius=0.008, color="wpnb_silver_worn", segs=5)
            K.move(c, loc=(xs * 0.032, 0, 0))
            p.append(c)
    # sauroter (square bronze butt spike)
    p.append(lathe([(0.0, -3.4), (0.03, -3.32), (0.062, -3.05), (0.078, -2.95), (0.09, -2.91), (0.09, -2.82)],
                   color="wpnb_bronze_b", segs=4, rot=(0, 0, 45)))
    p.append(torus(0.088, 0.012, loc=(0, 0, -2.84), color="wpnb_silver_worn", seg=18, seg2=5))
    # grip: leather with red cord whipping
    p.append(wrap(0.083, -0.45, 0.55, 7, w=0.15, t=0.013, color="leather"))
    for z0 in (-0.56, 0.56):
        p.append(helix(0.088, z0 - 0.05, z0 + 0.05, 4, tr=0.009, color="cloth_red", per_turn=14))
    # red ribbons under the head
    p.append(band(0.08, 0.08, 0.05, 0.015, loc=(0, 0, 3.33), color="cloth_red", n=18))
    for a, ln in ((-30, 0.55), (40, 0.42)):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.append(tube([(0.09 * ca, 0.09 * sa, 3.31), (0.15 * ca, 0.15 * sa, 3.15),
                       (0.17 * ca, 0.17 * sa, 3.31 - ln * 0.6), (0.15 * ca, 0.16 * sa, 3.31 - ln)],
                      radius=0.006, flat=6.0, color="cloth_red", segs=6, smooth=3))
    # rime: frost crystals + icicles (Frozen Legionary)
    rnd = random.Random(4)
    for i in range(10):
        a = rnd.uniform(0, 2 * math.pi)
        z = rnd.uniform(3.4, 3.55)
        d = Vector((math.cos(a), math.sin(a), rnd.uniform(-0.2, 0.6))).normalized()
        cr = ico(0.03, subdiv=1, color="frost", scale=(1, 1, 2.2))
        xfm(cr, Matrix.Translation(Vector((0.09 * math.cos(a), 0.09 * math.sin(a), z))) @ rot_to(d))
        p.append(cr)
    for a in (20, 100, 200, 290):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.append(cone(0.016, 0.1, loc=(0.088 * ca, 0.088 * sa, 3.36), rot=(180, 0, 0), color="ice", segs=6))
    for i in range(6):
        a = rnd.uniform(0, 2 * math.pi)
        z = rnd.uniform(-2.9, -2.65)
        d = Vector((math.cos(a), math.sin(a), rnd.uniform(-0.6, 0.3))).normalized()
        cr = ico(0.028, subdiv=1, color="frost", scale=(1, 1, 2.0))
        xfm(cr, Matrix.Translation(Vector((0.085 * math.cos(a), 0.085 * math.sin(a), z))) @ rot_to(d))
        p.append(cr)
    K.export_asset(p, safe_name("Phalanx Dory"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Epic. Ash-wood dory, ribbed bronze leaf head with silver inlay, square sauroter, red ribbons, "
                         "rime crystals and icicles from the Frozen Legionary.")


def lightning_rod_lance():
    """Legendary. Storm Harpy. A jousting lance built from a lightning rod."""
    p = []
    p.append(cyl(0.1, 2.0, loc=(0, 0, -0.8), color="wood_dark", segs=14))                       # -1.8 .. 0.2
    p.append(lathe([(0.0, -2.02), (0.08, -2.0), (0.13, -1.92), (0.13, -1.84), (0.1, -1.78)], color="wpnb_copper_worn",
                   segs=16))
    p.append(wrap(0.1, -0.55, 0.32, 6, w=0.15, t=0.013, color="leather_dark"))
    # vamplate: copper funnel, concave toward the hand, rolled rim
    p.append(lathe([(0.1, 0.72), (0.45, 0.47), (0.55, 0.48), (0.565, 0.53), (0.15, 1.3), (0.12, 1.36)],
                   color="wpnb_copper_worn", segs=28))
    p.append(torus(0.55, 0.026, loc=(0, 0, 0.5), color="wpnb_copper_worn", seg=32, seg2=6))
    for k in range(10):
        a = 2 * math.pi * k / 10
        p.append(rivet((0.47 * math.cos(a), 0.47 * math.sin(a), 0.62), d=(math.cos(a), math.sin(a), 1.05),
                       r=0.02, h=0.02, color="verdigris"))
    # tapered lance shaft with braided copper cable spiral
    p.append(cyl(0.12, 3.15, r_top=0.062, loc=(0, 0, 2.85), color="wood_dark", segs=16))       # 1.27 .. 4.43
    p.append(taper_helix(1.35, 4.35, 0.12, 0.066, 4.0, 0.018, "wpnb_copper_worn"))
    p.append(taper_helix(1.35, 4.35, 0.12, 0.066, 4.0, 0.018, "wpnb_copper_worn", phase=math.pi))
    # porcelain insulator stack
    for i, z in enumerate((4.42, 4.57, 4.72)):
        p.append(lathe([(0.05, z), (0.16, z + 0.03), (0.175, z + 0.055), (0.15, z + 0.07), (0.06, z + 0.12)],
                       color="wpnb_porcelain", segs=20))
    p.append(cyl(0.045, 0.5, loc=(0, 0, 4.6), color="wpnb_brass_worn", segs=12))
    # the rod: scrolls, glass ball, crown of points
    p.append(cyl(0.03, 1.75, r_top=0.014, loc=(0, 0, 5.72), color="wpnb_copper_worn", segs=10))           # 4.85 .. 6.6
    for s in (1, -1):
        sc = torus(0.11, 0.013, arc=250, color="wpnb_copper_worn", seg=18, seg2=5)
        K.move(sc, rot=(90, 0, 0 if s > 0 else 180), loc=(s * 0.11, 0, 5.05))
        p.append(sc)
    p.append(lathe([(0.0, 5.33), (0.06, 5.34), (0.05, 5.36)], color="wpnb_brass_worn", segs=12))
    p.append(sphere(0.13, loc=(0, 0, 5.47), color="wpnb_rod_glass", segs=20, rings=12))
    p.append(lathe([(0.05, 5.58), (0.06, 5.6), (0.0, 5.62)], color="wpnb_brass_worn", segs=12))
    p.append(collar(6.55, 0.03, 0.06, color="wpnb_brass_worn"))
    p.append(cone(0.028, 0.38, loc=(0, 0, 6.77), color="wpnb_copper_worn", segs=8))
    for k in range(4):
        a = math.pi / 2 * k + math.pi / 4
        d = Vector((math.cos(a) * 0.45, math.sin(a) * 0.45, 1.0)).normalized()
        sp = cone(0.016, 0.22, color="wpnb_copper_worn", segs=6)
        xfm(sp, Matrix.Translation(Vector((0, 0, 6.6)) + d * 0.11) @ rot_to(d))
        p.append(sp)
    # storm-harpy feathers tied to the vamplate rim
    for k, a in enumerate((200, 250, 300)):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        rim = Vector((0.56 * ca, 0.56 * sa, 0.48))
        p.append(tube([tuple(rim), tuple(rim + Vector((0.03 * ca, 0.03 * sa, -0.12)))], radius=0.008,
                      color="wpnb_twine", segs=5))
        fp = feather(L=0.5 - 0.06 * k, W=0.09, color="wpnb_storm_feather", rachis="bone", curve=-15, seed=k)
        xf(fp, rot=(0, 90, 0))
        xf(fp, rot=(0, 0, a), loc=tuple(rim + Vector((0.035 * ca, 0.035 * sa, -0.1))))
        p += fp
    K.export_asset(p, safe_name("Lightning-Rod Lance"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Legendary. Copper-funnel vamplate, tapered lance wound with copper cable, porcelain "
                         "insulators, lightning-rod tip with storm-glass ball and crown of points, harpy feathers.")


def conquerors_sarissa():
    """Legendary. Mission: Alexander (Historical grade: bronze/amber). The long Macedonian pike."""
    p = []
    p.append(cyl(0.078, 3.75, r_top=0.075, loc=(0, 0, -0.775), color="wpnb_cornel", segs=14))   # -2.65 .. 1.1
    p.append(cyl(0.074, 3.45, r_top=0.062, loc=(0, 0, 2.925), color="wpnb_cornel", segs=14))   # 1.2 .. 4.65
    # bronze coupling sleeve with Vergina-sun emblems
    p.append(lathe([(0.074, 0.82), (0.1, 0.84), (0.108, 0.9), (0.1, 0.95), (0.1, 1.35), (0.108, 1.4),
                    (0.1, 1.46), (0.074, 1.48)], color="wpnb_bronze_b", segs=20))
    for z in (0.92, 1.38):
        p.append(torus(0.106, 0.01, loc=(0, 0, z), color="wpnb_gold_worn", seg=20, seg2=5))
    for xs in (1, -1):
        sun = slab(star_outline(16, 0.12, 0.055), thickness=0.014, color="wpnb_gold_worn", name="sun")
        K.move(sun, rot=(0, 90, 0), loc=(xs * 0.103, 0, 1.15))
        p.append(sun)
        p.append(sphere(0.035, loc=(xs * 0.108, 0, 1.15), scale=(0.6, 1, 1), color="wpnb_gold_worn", segs=10, rings=6))
    # small iron leaf head on a long bronze socket
    p.append(lathe([(0.062, 4.6), (0.075, 4.62), (0.078, 4.68), (0.068, 4.72), (0.055, 4.85), (0.035, 4.97)],
                   color="wpnb_bronze_b", segs=16))
    p.append(torus(0.074, 0.008, loc=(0, 0, 4.66), color="wpnb_gold_worn", seg=18, seg2=5))
    leaf = [(0.0, -0.07), (0.16, -0.14), (0.4, -0.16), (0.66, -0.1), (0.95, 0.0), (0.66, 0.1), (0.4, 0.16),
            (0.16, 0.14), (0.0, 0.07)]
    p.append(blade_up(leaf, thickness=0.055, spine=0.0, flat=0.3, color="wpnb_steel_worn", z0=4.9))
    p.append(lathe([(0.032, 4.89), (0.026, 5.35), (0.0, 5.8)], color="wpnb_steel_worn", segs=8))
    # heavy square bronze butt spike + gold band
    p.append(lathe([(0.0, -3.15), (0.03, -3.07), (0.07, -2.83), (0.088, -2.75), (0.095, -2.69), (0.08, -2.62)],
                   color="wpnb_bronze_b", segs=4, rot=(0, 0, 45)))
    p.append(collar(-2.64, 0.08, 0.06, color="wpnb_gold_worn"))
    # purple leather grip + royal purple ribbon under the head
    p.append(wrap(0.077, -0.6, 0.6, 8, w=0.16, t=0.013, color="wpnb_purple_leather"))
    for z in (-0.64, 0.64):
        p.append(collar(z, 0.079, 0.05, color="wpnb_gold_worn"))
    p.append(band(0.066, 0.066, 0.05, 0.015, loc=(0, 0, 4.5), color="cloth_purple", n=18))
    for a, ln in ((-20, 0.6), (35, 0.45)):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.append(tube([(0.075 * ca, 0.075 * sa, 4.48), (0.13 * ca, 0.13 * sa, 4.33),
                       (0.15 * ca, 0.16 * sa, 4.48 - ln * 0.6), (0.13 * ca, 0.15 * sa, 4.48 - ln)],
                      radius=0.006, flat=6.0, color="cloth_purple", segs=6, smooth=3))
    K.export_asset(p, safe_name("Conqueror's Sarissa"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Legendary (Mission: Alexander, Historical). 9-stud two-piece cornel pike, bronze coupling "
                         "with gold 16-ray suns, small iron leaf head, square bronze sauroter, royal purple.")


def skyfall_halberd():
    """Mythic. Skyfall Sentinel. Plunging from 30+ studs creates a shockwave."""
    p = []
    p.append(cyl(0.085, 6.25, loc=(0, 0, 1.125), color="wood_dark", segs=14))                  # -2.0 .. 4.25
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        p.append(box((0.025 if dx else 0.07, 0.07 if dx else 0.025, 1.25), loc=(dx * 0.085, dy * 0.085, 3.55),
                     color="wpnb_steel_dkworn", bevel=0.008))
        for z in (3.1, 3.5, 3.9):
            p.append(rivet((dx * 0.1, dy * 0.1, z), d=(dx, dy, 0), r=0.018, h=0.018, color="wpnb_steel_worn"))
    p.append(box((0.2, 0.24, 0.52), loc=(0, 0, 4.4), color="wpnb_sentinel", bevel=0.03))
    # axe blade (edge -Y)
    axe = [(0.0, -0.1), (0.04, -0.3), (-0.08, -0.6), (-0.34, -0.98), (-0.1, -1.02), (0.3, -1.05), (0.7, -1.06),
           (1.05, -1.0), (1.36, -0.88), (1.08, -0.62), (0.9, -0.38), (0.88, -0.22), (0.95, -0.1)]
    p.append(blade_up(axe, thickness=0.085, spine=-0.1, flat=0.55, color="wpnb_steel_worn", z0=4.2))
    # white sentinel-plate cheek armour over the inner half of the blade
    cheek = [(0.02, -0.08), (0.08, -0.3), (0.0, -0.5), (0.18, -0.62), (0.5, -0.66), (0.82, -0.58), (0.9, -0.4),
             (0.85, -0.22), (0.93, -0.08)]
    ch = slab(cheek, thickness=0.1, color="wpnb_sentinel")
    blade_frame(ch, 4.2)
    p.append(ch)
    # back fluke (+Y), hooked down
    p.append(tube([(0, 0.1, 4.62), (0, 0.38, 4.7), (0, 0.62, 4.58), (0, 0.76, 4.34)],
                  radius=[0.032, 0.028, 0.02, 0.0], flat=2.4, color="wpnb_steel_worn", segs=8, smooth=4))
    # neck + four-sided top spike
    p.append(lathe([(0.065, 4.64), (0.06, 5.0), (0.052, 5.5), (0.032, 5.95), (0.0, 6.4)], color="wpnb_steel_worn",
                   segs=4, rot=(0, 0, 45)))
    p.append(collar(4.7, 0.065, 0.06, color="steel_dark"))
    # sentinel wings flanking the socket
    wing = [(0.0, 0.0), (0.45, 0.12), (0.74, 0.48), (0.62, 0.52), (0.54, 0.4), (0.44, 0.44), (0.36, 0.32),
            (0.24, 0.33), (0.16, 0.21), (0.0, 0.17)]
    for xs in (1, -1):
        w = slab(wing, thickness=0.035, color="wpnb_sentinel")
        K.move(w, rot=(90, 0, 0), loc=(0.06, 0.0, 4.22))
        if xs < 0:
            mirror_x_inplace(w)
        p.append(w)
    # glowing shockwave arcs inlaid on both axe faces + socket cores
    for zs in (1, -1):
        for R in (0.22, 0.38):
            pts = [(0.47 + R * math.sin(math.radians(t)), -0.1 - R * math.cos(math.radians(t)), zs * 0.052)
                   for t in range(-60, 61, 12)]
            g = tube(pts, radius=0.012, color="glow_silverblue", segs=5)
            blade_frame(g, 4.2)
            p.append(g)
        p.append(sphere(0.055, loc=(zs * 0.1, 0, 4.42), scale=(0.5, 1, 1), color="glow_silverblue", segs=12,
                        rings=8))
    # driftstone counterweight caged at the butt, with glowing veins
    p.append(rock(0.24, loc=(0, 0, -2.3), color="stone_dark", seed=11, scale=(1.0, 1.0, 1.25)))
    p.append(collar(-1.98, 0.09, 0.1, color="steel"))
    for k in range(4):
        a = math.pi / 2 * k + math.pi / 4
        ca, sa = math.cos(a), math.sin(a)
        p.append(tube([(0.07 * ca, 0.07 * sa, -2.0), (0.2 * ca, 0.2 * sa, -2.12), (0.25 * ca, 0.25 * sa, -2.32),
                       (0.17 * ca, 0.17 * sa, -2.54), (0.0, 0.0, -2.62)], radius=0.02, color="steel", segs=6,
                      smooth=3))
    for k in range(3):
        a = math.radians(30 + 120 * k)
        ca, sa = math.cos(a), math.sin(a)
        p.append(tube([(0.21 * ca, 0.21 * sa, -2.2), (0.235 * ca + 0.03 * sa, 0.235 * sa - 0.03 * ca, -2.3),
                       (0.22 * ca, 0.22 * sa, -2.42)], radius=0.016, color="glow_silverblue", segs=5, smooth=2))
    p.append(wrap(0.085, -0.5, 0.5, 6, w=0.17, t=0.013, color="leather_dark"))
    for z in (-0.55, 0.55, 2.0):
        p.append(collar(z, 0.087, 0.07, color="steel"))
    K.export_asset(p, safe_name("Skyfall Halberd"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Mythic. Sentinel-steel halberd (axe edge -Y, back fluke +Y, square top spike), winged "
                         "socket, glowing shockwave inlays, caged driftstone counterweight. Glow = _Glow mesh (Neon).")


def worldroot_pike():
    """Celestial. Hits root; a planted spear grows into a climbable tree."""
    p = []
    z0, z1 = -2.0, 4.0
    for k in range(3):
        pts = []
        for i in range(41):
            s = i / 40
            a = 2 * math.pi * k / 3 + s * 2 * math.pi * 2.5
            pts.append((0.048 * math.cos(a), 0.048 * math.sin(a), z0 + (z1 - z0) * s))
        p.append(tube(pts, radius=0.052, color="wpnb_birch", segs=8))
    for z, h in ((-1.9, 0.12), (-0.72, 0.07), (0.72, 0.07), (2.2, 0.1), (3.92, 0.16)):
        p.append(collar(z, 0.1, h, color="wpnb_whitegold", segs=20))
    p.append(wrap(0.098, -0.65, 0.65, 8, w=0.17, t=0.012, color="wpnb_silk_white"))
    # socket with a crown of white-gold leaves
    p.append(lathe([(0.1, 3.95), (0.11, 3.99), (0.1, 4.1), (0.075, 4.27), (0.05, 4.37)], color="wpnb_whitegold",
                   segs=20))
    for k in range(7):
        lf = leaf(L=0.46, W=0.17, color="wpnb_whitegold_dk", curve=-30)
        K.move(lf, rot=(0, -58, 0))
        K.move(lf, rot=(0, 0, 360 / 7 * k + 20), loc=(0, 0, 4.0))
        p.append(lf)
    # long leaf blade with glowing veins
    blade_o = [(0.0, -0.11), (0.22, -0.22), (0.62, -0.27), (1.1, -0.2), (1.55, -0.09), (1.86, 0.0), (1.55, 0.09),
               (1.1, 0.2), (0.62, 0.27), (0.22, 0.22), (0.0, 0.11)]
    p.append(blade_up(blade_o, thickness=0.08, spine=0.0, flat=0.35, color="wpnb_whitegold", z0=4.33))
    p.append(lathe([(0.04, 4.31), (0.034, 4.95), (0.022, 5.65), (0.0, 6.12)], color="wpnb_whitegold", segs=8))
    for xs in (1, -1):
        for k, (x, w) in enumerate(((0.25, 0.17), (0.58, 0.2), (0.94, 0.15), (1.28, 0.09))):
            for ys in (1, -1):
                g = tube([(x, 0.0, xs * 0.03), (x + 0.09, ys * w * 0.55, xs * 0.024), (x + 0.15, ys * w, xs * 0.014)],
                         radius=0.011, color="glow_whitegold", segs=5, smooth=2)
                blade_frame(g, 4.33)
                p.append(g)
    # tendrils curling round the socket
    for k in range(3):
        a0 = 2 * math.pi * k / 3
        pts = [(0.1 * math.cos(a0 + t * 0.9), 0.1 * math.sin(a0 + t * 0.9) * 1.0, 3.75 + t * 0.13) for t in range(5)]
        p.append(tube(pts, radius=[0.025, 0.022, 0.018, 0.012, 0.004], color="wpnb_birch", segs=6, smooth=3))
    # roots splaying from the butt
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        ca, sa = math.cos(a), math.sin(a)
        p.append(tube([(0.03 * ca, 0.03 * sa, -1.85), (0.12 * ca, 0.12 * sa, -2.1), (0.26 * ca, 0.26 * sa, -2.27),
                       (0.34 * ca, 0.34 * sa, -2.5)], radius=[0.055, 0.045, 0.028, 0.0], color="wpnb_birch", segs=7,
                      smooth=3))
    # starlight seed buds + a few leaves on the braid
    for z, a in ((1.3, 0.4), (1.7, 3.4), (2.0, 2.5), (2.5, 5.5), (2.9, 4.6), (3.3, 1.9), (3.6, 1.2), (-1.5, 3.3),
                 (-1.2, 0.9)):
        p.append(sphere(0.042, loc=(0.078 * math.cos(a), 0.078 * math.sin(a), z), color="glow_star", segs=10,
                        rings=6))
    for z, a in ((1.6, 1.0), (3.1, 3.8), (3.3, 0.2)):
        lf = leaf(L=0.26, W=0.1, color="leaf", curve=30)
        K.move(lf, rot=(0, -35, 0))
        K.move(lf, rot=(0, 0, math.degrees(a)), loc=(0.07 * math.cos(a), 0.07 * math.sin(a), z))
        p.append(lf)
    K.export_asset(p, safe_name("Worldroot Pike"), SP, origin=(0, 0, 0), roblox=SPEAR_NOTE,
                   notes="Celestial. Living braided-root shaft bound in white-gold, leaf blade with starlight veins, "
                         "white-gold leaf crown, root tips at the butt, glowing seed buds. Two _Glow meshes (Neon).")


# =================================================================================================
# SCYTHES
# =================================================================================================
def field_scythe():
    """Common. 'A farm tool with ambitions.' Traditional snath with two nibs and a long rusty blade."""
    p = []
    sn = [(0, 0.0, -1.75), (0, 0.04, -0.6), (0, 0.0, 0.6), (0, -0.06, 1.8), (0, -0.03, 3.0), (0, 0.04, 3.9),
          (0, 0.05, 4.35)]
    p.append(tube(sn, radius=[0.072, 0.08, 0.082, 0.08, 0.078, 0.074, 0.072], color="wood", segs=12, smooth=4))
    p.append(collar(-1.66, 0.075, 0.16, color="iron"))
    p.append(lathe([(0.0, -1.79), (0.06, -1.79), (0.074, -1.76)], color="iron", segs=12))
    for z, y in ((0.0, 0.02), (2.2, -0.05)):
        p.append(lathe_on((0.06, y, z), (0.6, y, z), [(0.055, 0.0), (0.058, 0.15), (0.066, 0.55), (0.06, 0.85),
                                                      (0.042, 0.98), (0.0, 1.0)], color="wood_light", segs=12))
        p.append(band(0.088, 0.088, 0.13, 0.022, loc=(0, y, z), color="iron", n=18))
        p.append(rod((0, y - 0.13, z), (0, y + 0.13, z), 0.016, "steel_dark", segs=8))
        p.append(hexnut((0, y + 0.13, z), d=(0, 1, 0), r=0.035, h=0.03, color="iron"))
        p.append(hexnut((0, y - 0.13, z), d=(0, -1, 0), r=0.035, h=0.03, color="iron"))
    p.append(helix(0.085, 1.05, 1.32, 7, tr=0.009, color="wpnb_twine", center=(0, -0.03), per_turn=14))
    path = [(0.0, 0.0), (0.6, 0.06), (1.3, 0.07), (1.9, 0.0), (2.4, -0.17), (2.78, -0.42)]
    widths = [0.34, 0.33, 0.28, 0.2, 0.11, 0.0]
    at = (0, 0.04, 4.22)
    p += scythe_blade(path, widths, [0.045, 0.042, 0.04, 0.034, 0.025, 0.008], "wpnb_iron_rusty", at=at,
                      rib=(0.026, "wpnb_iron_rusty"))
    p.append(scythe_edge_strip(path, widths, at, "wpnb_steel_worn", inset=0.006, r=0.007, cut=4))
    p.append(box((0.05, 0.14, 0.34), loc=(0, 0.06, 4.07), color="wpnb_iron_rusty", bevel=0.015))
    p.append(lathe([(0.075, 3.9), (0.1, 3.9), (0.105, 3.93), (0.105, 4.16), (0.1, 4.19), (0.075, 4.19)],
                   loc=(0, 0.05, 0), color="iron", segs=16))
    p.append(box((0.04, 0.06, 0.2), loc=(0, 0.16, 4.04), color="wood_dark", bevel=0.01, taper=(1, 0.4)))
    p.append(rod((-0.13, 0.05, 4.03), (0.13, 0.05, 4.03), 0.016, "steel_dark", segs=8))
    p.append(hexnut((0.13, 0.05, 4.03), d=(1, 0, 0), r=0.035, h=0.03, color="iron"))
    p.append(hexnut((-0.13, 0.05, 4.03), d=(-1, 0, 0), r=0.035, h=0.03, color="iron"))
    # whetstone in a leather loop on the snath
    p.append(band(0.125, 0.09, 0.08, 0.018, loc=(0.04, -0.03, 3.1), color="leather", n=20, p=3.0))
    p.append(box((0.07, 0.05, 0.42), loc=(0.11, -0.03, 2.98), color="stone", bevel=0.02))
    K.export_asset(p, safe_name("Field Scythe"), SC, origin=(0, 0, 0), roblox=SCYTHE_NOTE,
                   notes="Common. Wooden S-snath with two nibs, rusty ribbed blade with honed edge on a ring clamp, "
                         "twine repair, whetstone.")


def rusted_sickle_chain():
    """Uncommon. 'A chain-sickle that pulls.' Kusarigama with a padlock weight."""
    p = []
    p.append(cyl(0.07, 1.9, loc=(0, 0, 0.05), color="wood", segs=8))                            # -0.9 .. 1.0
    p.append(wrap(0.07, -0.5, 0.45, 6, w=0.15, t=0.012, color="wpnb_rag", per_turn=12))
    p.append(collar(0.95, 0.075, 0.16, color="wpnb_iron_rusty"))
    p.append(collar(-0.78, 0.075, 0.12, color="wpnb_iron_rusty"))
    p.append(lathe([(0.0, -0.96), (0.05, -0.95), (0.074, -0.88)], color="iron", segs=12))
    p.append(torus(0.06, 0.016, loc=(0, 0, -1.02), rot=(90, 0, 0), color="wpnb_iron_rusty", seg=14, seg2=6))
    path = [(0.0, 0.0), (0.35, 0.05), (0.75, 0.04), (1.05, -0.06), (1.32, -0.26)]
    widths = [0.18, 0.18, 0.15, 0.09, 0.0]
    at = (0, 0.02, 1.02)
    p += scythe_blade(path, widths, [0.045, 0.042, 0.036, 0.026, 0.008], "rust", at=at)
    p.append(scythe_edge_strip(path, widths, at, "steel", inset=0.005, r=0.006, cut=3))
    p.append(box((0.05, 0.1, 0.22), loc=(0, 0.02, 0.98), color="rust", bevel=0.012))
    for z in (0.92, 1.02):
        p.append(cyl(0.02, 0.17, loc=(0, 0.02, z), rot=(0, 90, 0), color="iron", segs=8))
    pts = [(0, 0, -1.07), (0.02, -0.04, -1.5), (0.08, -0.1, -1.95), (0.2, -0.06, -2.3), (0.32, 0.08, -2.5)]
    p += chain(pts, link=0.13, wire=0.019, color="wpnb_iron_rusty")
    # rusted padlock weight
    end = Vector((0.32, 0.08, -2.5))
    sh = torus(0.07, 0.019, arc=180, color="steel", seg=12, seg2=6)
    K.move(sh, rot=(90, 0, 0), loc=(end.x, end.y, end.z - 0.08))
    p.append(sh)
    p.append(box((0.24, 0.11, 0.26), loc=(end.x, end.y, end.z - 0.21), color="rust", bevel=0.03))
    p.append(box((0.025, 0.012, 0.07), loc=(end.x, end.y - 0.058, end.z - 0.23), color="soot", bevel=0.0))
    K.export_asset(p, safe_name("Rusted Sickle-Chain"), SC, origin=(0, 0, 0),
                   roblox=SCYTHE_NOTE + " Chain is static (hangs below the grip).",
                   notes="Uncommon. Kusarigama: rag-wrapped octagonal handle, rusty sickle, chain ending in a rusted "
                         "padlock weight.")


def moth_wings(loc, span=0.36, color="wpnb_moth_wing", lift=12):
    """Perched moth, body along Y facing -Y, wings spread along +-X. Returns list."""
    x, y, z = loc
    p = []
    p.append(sphere(0.045, loc=(x, y + 0.03, z), scale=(1, 2.6, 1), color="fur_grey", segs=10, rings=7))
    p.append(sphere(0.035, loc=(x, y - 0.1, z + 0.005), color="fur_grey", segs=10, rings=6))
    fore = [(0.0, 0.03), (0.12, 0.09), (0.3, 0.11), (0.37, 0.05), (0.34, -0.02), (0.18, -0.05), (0.0, -0.03)]
    hind = [(0.0, -0.02), (0.15, -0.04), (0.25, -0.12), (0.2, -0.2), (0.08, -0.18), (0.0, -0.1)]
    sc = span / 0.37
    for xs in (1, -1):
        for o, dy in ((fore, -0.05), (hind, 0.06)):
            w = slab([(a * sc, b * sc) for a, b in o], thickness=0.01, color=color, name="wing")
            w["ak_nobevel"] = True
            K.move(w, rot=(0, -lift, 0), loc=(0.02, dy, 0.0))
            if xs < 0:
                mirror_x_inplace(w)
            K.move(w, loc=(x, y, z + 0.01))
            p.append(w)
        spot = cyl(0.035 * sc, 0.006, color="soot", segs=10)
        K.move(spot, rot=(0, -lift, 0), loc=(0.2 * sc, -0.05 + 0.04 * sc, 0.045 * sc))
        if xs < 0:
            mirror_x_inplace(spot)
        K.move(spot, loc=(x, y, z + 0.01))
        p.append(spot)
    for xs in (1, -1):
        p.append(tube([(x + 0.01 * xs, y - 0.12, z + 0.02), (x + 0.06 * xs, y - 0.2, z + 0.08),
                       (x + 0.1 * xs, y - 0.24, z + 0.1)], radius=[0.008, 0.006, 0.004], color="fur_grey", segs=5,
                      smooth=2))
    return p


def moth_grave_scythe():
    """Rare. Lantern Moth. Kills release moths that heal you 2%."""
    p = []
    sn = [(0, 0.0, -1.8), (0, 0.03, -0.5), (0, 0.0, 1.0), (0, -0.04, 2.5), (0, 0.0, 3.8), (0, 0.03, 4.3)]
    p.append(tube(sn, radius=[0.07, 0.078, 0.08, 0.078, 0.074, 0.072], color="wood_dark", segs=12, smooth=4))
    p.append(lathe([(0.0, -1.95), (0.05, -1.94), (0.085, -1.86), (0.09, -1.72), (0.075, -1.68)], color="wpnb_bronze_worn",
                   segs=14))
    p.append(wrap(0.078, -0.5, 0.5, 7, w=0.15, t=0.012, color="leather"))
    for z in (-0.55, 0.55):
        p.append(collar(z, 0.08, 0.05, color="wpnb_bronze_worn"))
    p.append(lathe_on((0.06, -0.03, 2.2), (0.55, -0.03, 2.2), [(0.052, 0.0), (0.058, 0.2), (0.062, 0.7),
                                                             (0.05, 0.95), (0.0, 1.0)], color="wood_dark", segs=12))
    p.append(band(0.085, 0.085, 0.12, 0.02, loc=(0, -0.03, 2.2), color="wpnb_bronze_worn", n=18))
    path = [(0.0, 0.0), (0.7, 0.08), (1.4, 0.1), (2.0, 0.0), (2.5, -0.2), (2.85, -0.52)]
    widths = [0.36, 0.36, 0.31, 0.22, 0.12, 0.0]
    at = (0, 0.03, 4.18)
    p += scythe_blade(path, widths, [0.05, 0.047, 0.042, 0.034, 0.024, 0.008], "wpnb_steel_dkworn", at=at,
                      rib=(0.026, "wpnb_bronze_worn"))
    p.append(scythe_edge_strip(path, widths, at, "wpnb_steel_worn", inset=0.006, r=0.007, cut=4))
    # bronze moth inlays on both blade faces
    for zs in (1, -1):
        body = tube([(0.45, -0.06, zs * 0.024), (0.45, -0.2, zs * 0.024)], radius=0.018, color="wpnb_bronze_worn", segs=6)
        parts = [body]
        for xs in (1, -1):
            wng = slab([(0, 0), (0.11, 0.02), (0.16, -0.04), (0.1, -0.09), (0.02, -0.07)], thickness=0.008,
                       color="wpnb_bronze_worn")
            wng["ak_nobevel"] = True
            K.move(wng, scale=(xs, 1, 1), loc=(0.45, -0.1, zs * 0.023))
            if xs < 0:
                bm = bmesh.new(); bm.from_mesh(wng.data)
                bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(wng.data); bm.free()
            parts.append(wng)
        scythe_frame(parts, at)
        p += parts
    # collar, tang and the perched moth
    p.append(lathe([(0.07, 3.92), (0.1, 3.94), (0.11, 3.98), (0.1, 4.05), (0.1, 4.25), (0.11, 4.3), (0.09, 4.36),
                    (0.0, 4.38)], loc=(0, 0.03, 0), color="wpnb_bronze_worn", segs=18))
    p.append(box((0.05, 0.14, 0.3), loc=(0, 0.06, 4.1), color="steel_dark", bevel=0.012))
    p += moth_wings((0, 0.06, 4.42), span=0.5)
    # two smaller moths resting on the blade spine
    for x, sc in ((1.05, 0.26), (1.75, 0.22)):
        yy = 0.1 if x < 1.5 else 0.04
        m = moth_wings((0, 0, 0), span=sc, lift=25)
        for o in m:
            K.move(o, rot=(0, 0, 90))
        xf(m, loc=(0, at[1] - x, at[2] + yy + 0.03))
        p += m
    # small grave-lantern hanging from a hook behind the collar
    p.append(tube([(0, 0.1, 4.12), (0, 0.36, 4.18), (0, 0.48, 4.08), (0, 0.48, 3.96)], radius=0.016,
                  color="wpnb_bronze_worn", segs=6, smooth=3))
    p += cage_lantern((0, 0.48, 3.96), h=0.4, r=0.12, frame="wpnb_bronze_worn", flame="glow_lantern")
    K.export_asset(p, safe_name("Moth-Grave Scythe"), SC, origin=(0, 0, 0), roblox=SCYTHE_NOTE,
                   notes="Rare. Dark-wood snath, dark steel blade with bronze moth inlays, a perched lantern moth on "
                         "the collar and a small grave-lantern (flame = _Glow mesh, Neon).")


def crater_reaper():
    """Epic. Starburnt Hollowed. Sweeps leave burning ash."""
    p = []
    sn = [(0, 0.0, -1.85), (0, -0.04, -0.5), (0, 0.0, 1.0), (0, 0.05, 2.5), (0, 0.0, 3.8), (0, -0.02, 4.3)]
    p.append(tube(sn, radius=[0.08, 0.086, 0.088, 0.086, 0.084, 0.08], color="wpnb_charwood", segs=12, smooth=4))
    rnd = random.Random(21)
    for i in range(7):
        a = rnd.uniform(0, 2 * math.pi)
        z = rnd.uniform(-1.6, 3.6)
        if -0.6 < z < 0.6:
            z += 1.3
        pts = []
        for k in range(4):
            aa = a + rnd.uniform(-0.15, 0.15)
            pts.append((0.084 * math.cos(aa), 0.084 * math.sin(aa) + (0.0), z + k * 0.08))
        p.append(tube(pts, radius=0.011, color="glow_ember", segs=5))
    p.append(wrap(0.086, -0.5, 0.5, 7, w=0.16, t=0.013, color="cloth_black"))
    for z in (-1.75, -0.56, 0.56, 2.3):
        p.append(collar(z, 0.088, 0.08, color="wpnb_meteor"))
    p.append(cone(0.07, 0.3, loc=(0, 0, -2.0), rot=(180, 0, 0), color="wpnb_meteor", segs=6))
    path = [(0.0, 0.0), (0.6, 0.12), (1.3, 0.15), (1.95, 0.02), (2.45, -0.25), (2.78, -0.66)]
    widths = [0.46, 0.5, 0.45, 0.34, 0.18, 0.0]
    at = (0, 0.0, 4.12)
    p += scythe_blade(path, widths, [0.075, 0.07, 0.062, 0.05, 0.034, 0.01], "wpnb_meteor", at=at,
                      rib=(0.04, "wpnb_meteor"))
    p.append(scythe_edge_strip(path, widths, at, "glow_ember", inset=0.008, r=0.014, cut=2))
    # jagged back teeth along the spine, raked back
    for x in (0.45, 0.85, 1.25, 1.65):
        ys = 0.12 + 0.03 * math.sin(x * 2.0)
        p.append(cone(0.05, 0.17, loc=(0, at[1] - x, at[2] + ys + 0.05), rot=(-18, 0, 0), color="wpnb_meteor",
                      segs=5))
    # crater-rock set in the collar, ember cracks, obsidian shards
    p.append(lathe([(0.08, 3.86), (0.12, 3.88), (0.13, 3.95), (0.12, 4.32), (0.09, 4.38), (0.0, 4.4)],
                   color="wpnb_meteor", segs=10))
    p.append(rock(0.17, loc=(0, 0.17, 4.12), color="charcoal", seed=4, scale=(0.9, 1.0, 1.15)))
    for k in range(3):
        a = 0.6 + k * 1.9
        p.append(tube([(0.15 * math.cos(a), 0.17 + 0.15 * math.sin(a), 4.02 + k * 0.06),
                       (0.16 * math.cos(a + 0.4), 0.17 + 0.16 * math.sin(a + 0.4), 4.12 + k * 0.05),
                       (0.14 * math.cos(a + 0.8), 0.17 + 0.14 * math.sin(a + 0.8), 4.2 + k * 0.04)],
                      radius=0.012, color="glow_ember", segs=5, smooth=2))
    for k, (dx, dz) in enumerate(((0.06, 0.12), (-0.08, 0.06), (0.0, 0.18))):
        d = Vector((dx * 3, 0.6, 0.9 + dz)).normalized()
        sh = cone(0.035, 0.22, color="obsidian", segs=5)
        xfm(sh, Matrix.Translation(Vector((dx, 0.22, 4.18 + dz))) @ rot_to(d))
        p.append(sh)
    K.export_asset(p, safe_name("Crater Reaper"), SC, origin=(0, 0, 0), roblox=SCYTHE_NOTE,
                   notes="Epic. Charred snath with ember cracks, broad meteoric-iron blade with a burning edge and "
                         "spine teeth, crater-rock collar with obsidian shards. Ember = _Glow mesh (Neon).")


def ferrymans_scythe():
    """Legendary. The Last Train. +1 maximum Soul (Reaper). An oar-scythe of the underground ferryman."""
    p = []
    p.append(cyl(0.078, 5.6, loc=(0, 0, 1.4), color="wood_dark", segs=14))                      # -1.4 .. 4.2
    # oar blade at the butt
    oar = [(-0.06, 0.0), (0.06, 0.0), (0.12, -0.15), (0.2, -0.4), (0.22, -0.8), (0.2, -0.98), (0.12, -1.06),
           (0.0, -1.08), (-0.12, -1.06), (-0.2, -0.98), (-0.22, -0.8), (-0.2, -0.4), (-0.12, -0.15)]
    ob = slab(oar, thickness=0.06, color="wood_dark")
    K.move(ob, rot=(90, 0, 90), loc=(0, 0, -1.35))
    p.append(ob)
    p.append(tube([(0, 0, -1.4), (0, 0, -2.35)], radius=0.035, color="wood_dark", segs=8))
    trim = [(0, 0.12, -1.5), (0, 0.2, -1.75), (0, 0.22, -2.15), (0, 0.2, -2.33), (0, 0.12, -2.41), (0, 0.0, -2.43),
            (0, -0.12, -2.41), (0, -0.2, -2.33), (0, -0.22, -2.15), (0, -0.2, -1.75), (0, -0.12, -1.5)]
    p.append(tube(trim, radius=0.02, color="wpnb_brass_worn", segs=6, smooth=2))
    p.append(collar(-1.35, 0.08, 0.1, color="wpnb_brass_worn"))
    # grip, ferrules, upper nib
    p.append(wrap(0.078, -0.45, 0.45, 6, w=0.16, t=0.012, color="leather_dark"))
    for z in (-0.5, 0.5, 1.6):
        p.append(collar(z, 0.08, 0.05, color="wpnb_brass_worn"))
    p.append(lathe_on((0.06, 0, 2.1), (0.5, 0, 2.1), [(0.05, 0.0), (0.056, 0.2), (0.06, 0.7), (0.07, 0.85),
                                                     (0.05, 1.0), (0.0, 1.0)], color="wood_dark", segs=12))
    p.append(band(0.083, 0.083, 0.1, 0.02, loc=(0, 0, 2.1), color="wpnb_brass_worn", n=18))
    # long black-steel blade with a polished silver edge
    path = [(0.0, 0.0), (0.8, 0.1), (1.6, 0.12), (2.3, 0.0), (2.8, -0.26), (3.1, -0.62)]
    widths = [0.3, 0.32, 0.29, 0.22, 0.12, 0.0]
    at = (0, 0.0, 4.15)
    p += scythe_blade(path, widths, [0.05, 0.048, 0.042, 0.034, 0.024, 0.008], "wpnb_blacksteel", at=at,
                      rib=(0.024, "wpnb_brass_worn"))
    p.append(scythe_edge_strip(path, widths, at, "wpnb_silver_worn", inset=0.007, r=0.009, cut=1))
    p.append(lathe([(0.075, 3.85), (0.105, 3.88), (0.115, 3.95), (0.1, 4.02), (0.1, 4.25), (0.115, 4.3),
                    (0.08, 4.38), (0.04, 4.45), (0.0, 4.55)], color="wpnb_brass_worn", segs=18))
    # train bell under the collar (Last Train)
    p.append(tube([(0, -0.08, 3.92), (0, -0.2, 3.9), (0, -0.24, 3.82)], radius=0.014, color="wpnb_brass_worn", segs=6,
                  smooth=2))
    p.append(lathe([(0.0, 3.82), (0.03, 3.82), (0.06, 3.79), (0.075, 3.72), (0.09, 3.64), (0.11, 3.6),
                    (0.1, 3.59), (0.0, 3.6)], loc=(0, -0.24, 0), color="wpnb_brass_worn", segs=18))
    p.append(sphere(0.03, loc=(0, -0.24, 3.6), color="iron", segs=8, rings=5))
    # soul lantern on an arm behind the collar
    p.append(tube([(0, 0.08, 4.2), (0, 0.32, 4.26), (0, 0.46, 4.2), (0, 0.48, 4.1)], radius=0.016, color="wpnb_brass_worn",
                  segs=6, smooth=3))
    p += cage_lantern((0, 0.48, 4.1), h=0.42, r=0.125, frame="wpnb_brass_worn", flame="glow_silverblue")
    # ticket stubs and coins on cords
    for k, (x, ang) in enumerate(((0.09, -8), (0.09, 10))):
        z = 3.95 - k * 0.04
        p.append(tube([(x, 0.02 - k * 0.06, z), (x + 0.03, 0.03 - k * 0.06, z - 0.15)], radius=0.006,
                      color="wpnb_twine", segs=4))
        tk = box((0.006, 0.12, 0.2), loc=(x + 0.035, 0.03 - k * 0.06, z - 0.25), rot=(ang, 0, 0), color="paper")
        tk["ak_nobevel"] = True
        p.append(tk)
    p.append(tube([(-0.09, 0.0, 3.95), (-0.12, 0.02, 3.75), (-0.12, 0.02, 3.68)], radius=0.006, color="wpnb_twine",
                  segs=4))
    p.append(coin((-0.12, 0.02, 3.62), d=(1, 0, 0), r=0.06, color="wpnb_silver_worn"))
    K.export_asset(p, safe_name("Ferryman's Scythe"), SC, origin=(0, 0, 0), roblox=SCYTHE_NOTE,
                   notes="Legendary. Ferryman's oar for a snath (paddle at the butt), black-steel blade with a silver "
                         "edge, Last Train bell, soul lantern (pale flame = _Glow mesh, Neon), ticket stubs, coin.")


def eclipse_crescent():
    """Mythic. Depth Lord: The Hollow Choir. At night, sweeps reach 50% further."""
    p = []
    p.append(cyl(0.08, 6.1, loc=(0, 0, 1.2), color="wpnb_blacksteel", segs=16))                 # -1.85 .. 4.25
    p.append(wrap(0.08, -0.55, 0.55, 7, w=0.17, t=0.013, color="leather_dark"))
    for z in (-1.7, -0.6, 0.6, 1.9, 3.3):
        p.append(collar(z, 0.082, 0.06, color="wpnb_silver_worn"))
    cres = slab([(0.18 * math.cos(math.radians(a)), 0.18 * math.sin(math.radians(a))) for a in range(30, 331, 20)] +
                [(0.13 * math.cos(math.radians(a)) + 0.07, 0.13 * math.sin(math.radians(a)))
                 for a in range(300, 59, -20)], thickness=0.04, color="wpnb_silver_worn")
    K.move(cres, rot=(0, 90, 0), loc=(0, 0, -2.0))
    p.append(cres)
    p.append(lathe([(0.0, -1.98), (0.05, -1.96), (0.082, -1.88)], color="wpnb_silver_worn", segs=14))
    # great crescent blade with starlit edge
    path = [(0.0, 0.05), (0.6, 0.32), (1.4, 0.44), (2.15, 0.24), (2.65, -0.18), (2.92, -0.78)]
    widths = [0.3, 0.5, 0.62, 0.53, 0.32, 0.0]
    at = (0, 0.0, 4.05)
    p += scythe_blade(path, widths, [0.07, 0.07, 0.065, 0.052, 0.034, 0.01], "wpnb_blacksteel", at=at,
                      rib=(0.03, "wpnb_silver_worn"))
    p.append(scythe_edge_strip(path, widths, at, "glow_stardust", inset=0.008, r=0.013, cut=1))
    # eclipse emblem: black disc with a corona of light
    p.append(lathe([(0.075, 3.9), (0.11, 3.93), (0.12, 4.0), (0.11, 4.3), (0.08, 4.4), (0.0, 4.45)],
                   color="wpnb_blacksteel", segs=16))
    for xs in (1, -1):
        p.append(cyl(0.2, 0.05, loc=(xs * 0.13, 0, 4.15), rot=(0, 90, 0), color="void", segs=28))
        p.append(torus(0.235, 0.022, loc=(xs * 0.115, 0, 4.15), rot=(0, 90, 0), color="glow_stardust", seg=32,
                       seg2=6))
        for k in range(12):
            a = 2 * math.pi * k / 12
            ln = 0.14 if k % 2 == 0 else 0.08
            ray = cone(0.018, ln, color="glow_stardust", segs=4)
            d = Vector((0, math.cos(a), math.sin(a)))
            xfm(ray, Matrix.Translation(Vector((xs * 0.11, 0, 4.15)) + d * (0.255 + ln / 2)) @ rot_to(d))
            p.append(ray)
    p.append(cone(0.05, 0.4, loc=(0, 0, 4.62), color="wpnb_blacksteel", segs=6))
    K.export_asset(p, safe_name("Eclipse Crescent"), SC, origin=(0, 0, 0), roblox=SCYTHE_NOTE,
                   notes="Mythic. Black-steel snath with silver rings, great crescent blade with a starlit edge, "
                         "eclipse emblem (void disc + light corona), crescent pommel. Glow = _Glow mesh (Neon).")


def harvest_of_stars():
    """Celestial. Kills drop a small star: +5% damage for 10 s, stacking 5 times."""
    p = []
    sn = [(0, 0.0, -1.8), (0, 0.03, -0.5), (0, 0.0, 1.0), (0, -0.03, 2.5), (0, 0.0, 3.8), (0, 0.02, 4.3)]
    p.append(tube(sn, radius=[0.07, 0.076, 0.078, 0.076, 0.074, 0.072], color="wpnb_whitegold", segs=14, smooth=4))
    p.append(wrap(0.077, -0.55, 0.55, 7, w=0.16, t=0.012, color="wpnb_silk_white"))
    for z in (-0.6, 0.6, 2.2):
        p.append(collar(z, 0.08, 0.06, color="wpnb_whitegold_dk"))
    # star finial at the butt
    p.append(lathe([(0.0, -2.0), (0.04, -1.97), (0.075, -1.88), (0.08, -1.8)], color="wpnb_whitegold", segs=14))
    st = slab(star_outline(5, 0.16, 0.07), thickness=0.05, color="wpnb_whitegold")
    K.move(st, rot=(0, 90, 0), loc=(0, 0, -2.12))
    p.append(st)
    # wheat stalks twining up to the collar, ending in grain ears
    for k in range(3):
        a0 = 2 * math.pi * k / 3
        pts = []
        for i in range(13):
            s = i / 12
            a = a0 + s * 2 * math.pi * 0.9
            r = 0.085
            pts.append((r * math.cos(a), r * math.sin(a), 2.4 + s * 1.45))
        p.append(tube(pts, radius=0.011, color="wpnb_whitegold_dk", segs=5))
        top = Vector(pts[-1])
        d = Vector((top.x, top.y, 0)).normalized()
        axis = (d * 0.5 + Vector((0, 0, 1))).normalized()
        for j in range(7):
            gp = top + axis * (0.04 + j * 0.035)
            for ss in (1, -1):
                side = axis.cross(Vector((0, 0, 1))).normalized() if abs(axis.z) < 0.99 else Vector((1, 0, 0))
                g = sphere(0.018, color="wpnb_whitegold", segs=8, rings=5, scale=(1, 1, 1.8))
                xfm(g, Matrix.Translation(gp + side * 0.018 * ss) @ rot_to(axis + side * 0.4 * ss))
                p.append(g)
        p.append(rod(top + axis * 0.27, top + axis * 0.45, 0.004, "wpnb_whitegold_dk", segs=4))
    # white-gold blade: starlit edge + a small constellation on each face
    path = [(0.0, 0.0), (0.7, 0.12), (1.45, 0.14), (2.1, 0.02), (2.6, -0.25), (2.9, -0.62)]
    widths = [0.34, 0.38, 0.34, 0.26, 0.14, 0.0]
    at = (0, 0.02, 4.16)
    p += scythe_blade(path, widths, [0.055, 0.052, 0.046, 0.036, 0.024, 0.008], "wpnb_whitegold", at=at,
                      rib=(0.026, "wpnb_whitegold_dk"))
    p.append(scythe_edge_strip(path, widths, at, "glow_whitegold", inset=0.008, r=0.011, cut=1))
    stars = [(0.45, -0.1), (0.8, -0.2), (1.15, -0.12), (1.5, -0.22), (1.85, -0.13)]
    for zs in (1, -1):
        for x, y in stars:
            s = sphere(0.022, loc=(x, y, zs * 0.022), color="glow_star", segs=8, rings=5)
            scythe_frame(s, at)
            p.append(s)
        for (x0, y0), (x1, y1) in zip(stars[:-1], stars[1:]):
            ln = tube([(x0, y0, zs * 0.021), (x1, y1, zs * 0.021)], radius=0.005, color="glow_star", segs=4)
            scythe_frame(ln, at)
            p.append(ln)
    p.append(lathe([(0.072, 3.88), (0.1, 3.9), (0.11, 3.96), (0.1, 4.02), (0.1, 4.26), (0.112, 4.3), (0.085, 4.37),
                    (0.0, 4.42)], color="wpnb_whitegold", segs=18))
    for xs in (1, -1):
        st = slab(star_outline(5, 0.09, 0.04), thickness=0.02, color="wpnb_whitegold_dk")
        K.move(st, rot=(0, 90, 0), loc=(xs * 0.105, 0, 4.14))
        p.append(st)
    # little starlight charms hanging from the collar
    for k, (x, y, ln) in enumerate(((0.06, 0.08, 0.22), (-0.07, 0.07, 0.32))):
        p += chain([(x, y, 3.92), (x, y + 0.02, 3.92 - ln)], link=0.06, wire=0.008, color="wpnb_whitegold",
                   smooth_n=0)
        ch = slab(star_outline(5, 0.07, 0.03), thickness=0.03, color="glow_star")
        K.move(ch, rot=(0, 90, 0), loc=(x, y + 0.02, 3.92 - ln - 0.07))
        p.append(ch)
    K.export_asset(p, safe_name("Harvest of Stars"), SC, origin=(0, 0, 0), roblox=SCYTHE_NOTE,
                   notes="Celestial. White-gold snath twined with wheat stalks, white-gold blade with a starlit edge "
                         "and constellations, star charms and finial. Two _Glow meshes (Neon).")


BUILDERS = [
    ("Pipe_Spear", pipe_spear),
    ("Signpost_Pike", signpost_pike),
    ("Harpoon", harpoon),
    ("Phalanx_Dory", phalanx_dory),
    ("Lightning_Rod_Lance", lightning_rod_lance),
    ("Conquerors_Sarissa", conquerors_sarissa),
    ("Skyfall_Halberd", skyfall_halberd),
    ("Worldroot_Pike", worldroot_pike),
    ("Field_Scythe", field_scythe),
    ("Rusted_Sickle_Chain", rusted_sickle_chain),
    ("Moth_Grave_Scythe", moth_grave_scythe),
    ("Crater_Reaper", crater_reaper),
    ("Ferrymans_Scythe", ferrymans_scythe),
    ("Eclipse_Crescent", eclipse_crescent),
    ("Harvest_of_Stars", harvest_of_stars),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
    dedupe_manifest([SP, SC])
