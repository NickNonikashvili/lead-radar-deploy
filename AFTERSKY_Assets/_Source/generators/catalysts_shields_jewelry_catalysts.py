"""AFTERSKY (entry file, run standalone with: xvfb-run -a blender -b --factory-startup --python <this file>)
catalysts: staffs, hand lanterns and tomes (Weapons/Catalysts).
Staffs: grip at the origin, pointing +Z.  Lanterns: hang from the handle at the origin.
Tomes: closed books, origin at the book centre, front cover -> -Y, spine on -X (held at the spine)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalysts_shields_jewelry_common import *

CAT = CAT_CAT
STAFF_NOTE = "Tool (off-hand catalyst). Grip centre at pivot, staff points +Z (Roblox +Y after import)."
LANTERN_NOTE = "Off-hand hand lantern. Pivot = handle (hand grip); lantern hangs below (-Z). Light = _Glow mesh (Neon)."
TOME_NOTE = ("Off-hand tome. Pivot = book centre; held at the spine (-X side), front cover faces -Y. "
             "Weld so the spine sits in the LeftHand.")
TOME_VIEW = (-0.75, -1.3, 0.55)


# ------------------------------------------------------------------------------------------
def broom_handle_staff():
    p = []
    # handle: plain varnished broom handle, grip at origin
    p.append(cyl(0.072, 4.55, loc=(0, 0, 0.62), color="wood_light", segs=14, name="handle"))
    p.append(lathe([(0.0, -1.66), (0.05, -1.655), (0.072, -1.62), (0.074, -1.56)], color="wood_light", segs=14))
    # hanging hole + steel hook ring through the bottom
    p.append(torus(0.07, 0.011, loc=(0, 0, -1.68), rot=(90, 0, 0), color="steel", seg=16, seg2=6))
    p.append(cyl(0.02, 0.17, loc=(0, 0, -1.55), rot=(90, 0, 0), color="wood_dark", segs=8))
    # grey tape grip wraps around the origin
    p.append(cyl(0.079, 0.62, loc=(0, 0, 0.0), color="tape_grey", segs=14))
    for i in range(6):
        p.append(torus(0.08, 0.01, loc=(0, 0, -0.26 + i * 0.105), rot=(7 if i % 2 else -7, 0, 0),
                       color="tape_grey", seg=14, seg2=5))
    p.append(ribbon([(0.08, -0.01, 0.31), (0.11, -0.05, 0.26), (0.13, -0.07, 0.18)], w=0.06, t=0.006,
                    wdir=(0, 0, 1), color="tape_grey", smooth_n=3))        # loose tape end
    # tin collar where the corn bundle is bound to the handle
    p.append(loft([(2.72, 0.078, 0.078), (2.8, 0.1, 0.095), (3.0, 0.21, 0.13, 2.4), (3.06, 0.22, 0.135, 2.4)],
                  n=20, color="csj_broom_tin", name="collar"))
    p.append(torus(0.08, 0.012, loc=(0, 0, 2.74), color="steel_dark", seg=16, seg2=5))
    # corn broom head: flat fan flaring upward (staff head)
    secs = [(3.0, 0.18, 0.12, 2.2), (3.1, 0.25, 0.12, 2.6), (3.35, 0.34, 0.11, 3.0), (3.7, 0.44, 0.1, 3.2),
            (4.05, 0.52, 0.098, 3.2), (4.35, 0.58, 0.1, 3.0), (4.5, 0.6, 0.095, 2.8), (4.55, 0.56, 0.07, 2.6)]
    head = loft(secs, n=28, color="csj_broomcorn", name="bristles")
    subdivide(head, 1)
    add_noise(head, 0.012, scale=9.0, seed=3)
    p.append(head)
    # stitching rows (red twine) and wire binding
    for z, a, b in ((3.3, 0.32, 0.112), (3.52, 0.38, 0.105), (3.74, 0.44, 0.1)):
        p.append(loop_sweep(superellipse(a + 0.006, b + 0.006, 3.0, 28), 0.013, seg2=5, loc=(0, 0, z),
                            color="cloth_red", name="stitch"))
        for k in range(5):            # stitch knots across the flat faces
            x = -a * 0.66 + k * a * 0.33
            for sy in (-1, 1):
                p.append(sphere(0.018, loc=(x, sy * (b + 0.012), z), color="cloth_red", segs=6, rings=4,
                                scale=(1.4, 0.6, 1)))
    for z in (3.06, 3.11, 3.16):
        p.append(loop_sweep(superellipse(0.255, 0.126, 2.6, 24), 0.008, seg2=4, loc=(0, 0, z), color="steel",
                            name="wire"))
    # loose straws breaking the silhouette at the tip
    rnd = random.Random(11)
    for i in range(40):
        u = -1 + 2 * (i + rnd.random() * 0.8) / 40
        x = u * 0.56
        y = rnd.uniform(-0.06, 0.06)
        z0 = 4.32 + rnd.uniform(0, 0.12)
        L = rnd.uniform(0.1, 0.3)
        lean = u * 0.3 + rnd.uniform(-0.15, 0.15)
        p.append(tube([(x, y, z0), (x + lean * L * 0.5, y + rnd.uniform(-0.03, 0.03), z0 + L * 0.55),
                       (x + lean * L, y + rnd.uniform(-0.04, 0.04), z0 + L)],
                      radius=[0.011, 0.009, 0.004], segs=4, color="csj_broomcorn", name="straw"))
    # forge flavour: paper scrap tags tied on with twine under the collar
    p.append(torus(0.079, 0.01, loc=(0, 0, 2.5), color="burlap", seg=14, seg2=4))
    for k, (ang, ln, tilt) in enumerate(((20, 0.16, 12), (-35, 0.22, -8))):
        a = math.radians(ang)
        ax, ay = math.cos(a) * 0.08, -math.sin(a) * 0.08 - 0.02
        p.append(tube([(ax, ay, 2.5), (ax * 1.4, ay - 0.04, 2.5 - ln * 0.5), (ax * 1.5, ay - 0.05, 2.5 - ln)],
                      radius=0.006, segs=4, color="burlap"))
        tag = slab(rrect(0.16, 0.24, 0.02, 2), 0.006, color="csj_scrap_paper", name="tag")
        move(tag, rot=(90 + tilt, 0, ang), loc=(ax * 1.5, ay - 0.06, 2.5 - ln - 0.12))
        p.append(tag)
    export_ex(p, "Broom_Handle_Staff", CAT, origin=(0, 0, 0), roblox=STAFF_NOTE,
              notes="Common. Literally a corn broom carried bristles-up as a staff; tape grip, paper-scrap tags. ~6.4 studs.")


# ------------------------------------------------------------------------------------------
def paper_lantern():
    p = []
    # bamboo hand grip at the origin, wire hook down to the lid
    p.append(cyl(0.05, 0.62, rot=(0, 90, 0), color="csj_bamboo", segs=12, name="grip"))
    for x in (-0.31, -0.05, 0.22):
        p.append(torus(0.052, 0.012, loc=(x, 0, 0), rot=(0, 90, 0), color="csj_bamboo", seg=12, seg2=5))
    p.append(tube([(0.0, 0.0, 0.04), (0.035, 0.0, 0.06), (0.06, 0.0, 0.0), (0.03, 0.0, -0.08), (0.0, 0.0, -0.12),
                   (0.0, 0.0, -0.26)], radius=0.013, segs=6, smooth=3, color="csj_iron_black", name="hook"))
    p.append(torus(0.04, 0.01, loc=(0, 0, -0.28), rot=(90, 0, 0), color="csj_iron_black", seg=12, seg2=5))
    # lacquered top lid (ring + cap)
    p.append(lathe([(0.0, -0.29), (0.12, -0.29), (0.26, -0.31), (0.3, -0.34), (0.3, -0.42), (0.27, -0.43),
                    (0.0, -0.43)], segs=28, color="csj_lacquer", name="lid"))
    # paper body: chochin shape with sagging paper between bamboo ribs (the paper itself glows)
    z_top, z_bot, n_ribs = -0.42, -1.52, 16
    prof = []
    steps = n_ribs * 4
    for i in range(steps + 1):
        z = z_top - (z_top - z_bot) * i / steps
        u = (z - (z_top + z_bot) / 2) / ((z_top - z_bot) / 2)
        base = 0.27 + 0.18 * (1 - u * u) ** 0.8
        sag = 0.012 * math.sin(math.pi * (i % 4) / 4) ** 2
        prof.append((base - sag, z))
    prof = list(reversed(prof))
    p.append(lathe([(0.0, prof[0][1] + 0.01)] + prof + [(0.0, prof[-1][1] - 0.01)], segs=32,
                   color="csj_glow_paper", name="paper"))
    for k in range(1, n_ribs):
        z = z_top - (z_top - z_bot) * k / n_ribs
        u = (z - (z_top + z_bot) / 2) / ((z_top - z_bot) / 2)
        r = 0.27 + 0.18 * (1 - u * u) ** 0.8
        p.append(torus(r + 0.004, 0.009, loc=(0, 0, z), color="csj_bamboo", seg=32, seg2=4, name="rib"))
    # vertical stiffening strings
    for k in range(4):
        a = math.radians(45 + 90 * k)
        pts = []
        for i in range(9):
            z = z_top - (z_top - z_bot) * i / 8
            u = (z - (z_top + z_bot) / 2) / ((z_top - z_bot) / 2)
            r = 0.27 + 0.18 * (1 - u * u) ** 0.8 + 0.012
            pts.append((math.cos(a) * r, math.sin(a) * r, z))
        p.append(tube(pts, radius=0.006, segs=4, smooth=3, color="burlap", name="string"))
    # bottom lacquered ring
    p.append(lathe([(0.0, -1.5), (0.3, -1.5), (0.31, -1.53), (0.29, -1.6), (0.2, -1.62), (0.0, -1.62)], segs=28,
                   color="csj_lacquer", name="base"))
    # mended with scrap paper patches (dark against the lit paper)
    for (ang, z, w, h, rr) in ((-70, -0.82, 0.16, 0.13, 8), (-120, -1.2, 0.12, 0.16, -14), (20, -0.62, 0.11, 0.09, 4)):
        u = (z - (z_top + z_bot) / 2) / ((z_top - z_bot) / 2)
        r = 0.27 + 0.18 * (1 - u * u) ** 0.8 + 0.008
        patch = slab(rrect(w, h, 0.015, 2), 0.006, color="csj_scrap_paper", name="patch")
        move(patch, rot=(90, rr, 0))
        move(patch, rot=(0, 0, ang + 90), loc=(math.cos(math.radians(ang)) * r, math.sin(math.radians(ang)) * r, z))
        p.append(patch)
    # tassel
    p.append(tube([(0, 0, -1.62), (0, 0, -1.72)], radius=0.012, segs=6, color="cloth_red"))
    p.append(lathe([(0.0, -1.7), (0.035, -1.72), (0.03, -1.76), (0.0, -1.77)], segs=10, color="cloth_red"))
    rnd = random.Random(5)
    for i in range(12):
        a = 2 * math.pi * i / 12
        dx, dy = math.cos(a) * 0.022, math.sin(a) * 0.022
        p.append(tube([(dx, dy, -1.75), (dx * 1.6, dy * 1.6, -1.85), (dx * 1.9 + rnd.uniform(-0.01, 0.01),
                                                                    dy * 1.9, -1.98 - rnd.uniform(0, 0.04))],
                      radius=[0.008, 0.007, 0.005], segs=4, color="cloth_red", name="tassel"))
    export_ex(p, "Paper_Lantern", CAT, origin=(0, 0, 0), roblox=LANTERN_NOTE,
              notes="Common. Lit chochin-style paper lantern (paper = Neon glow mesh) on a bamboo grip, mended "
                    "with scrap-paper patches. ~2 studs tall.")


# ------------------------------------------------------------------------------------------
def office_ledger():
    p, info = book(W=1.15, H=1.55, T=0.42, bt=0.045, cover="csj_ledger_cloth", spine="csj_oxblood",
                   pages="paper", bands=4, headband="csj_ribbon_red")
    x1, H, yf, yb, xs = info["x1"], info["H"], info["yf"], info["yb"], info["xs"]
    # half-binding: leather corners
    p += corner_caps(info, color="csj_oxblood", size=0.26, t=0.018)
    # brass label holder + blank card on the spine (between bands 1-2)
    zl = H / 2 - H * 1.5 / 5
    xl = xs - info["rs"] * 0.78
    p.append(box((0.03, 0.26, 0.2), loc=(xl, 0, zl), color="csj_brass", bevel=0.008))
    p.append(box((0.03, 0.21, 0.15), loc=(xl - 0.006, 0, zl), color="paper", bevel=0.004))
    for dy in (-0.1, 0.1):
        p.append(sphere(0.012, loc=(xl - 0.016, dy, zl + 0.075), color="csj_brass", segs=6, rings=4))
    # coloured index tabs out of the fore-edge
    cols = ["csj_ticket_pink", "csj_ticket_green", "csj_ticket_blue", "paper", "csj_ticket_pink"]
    for i, c in enumerate(cols):
        z = H / 2 - 0.25 - i * 0.24
        y = -0.12 + (i % 3) * 0.11
        p.append(box((0.12, 0.012, 0.13), loc=(x1 - 0.02, y, z), color=c, bevel=0.004))
    # red ribbon bookmark hanging from the tail
    p.append(ribbon([(xs + 0.25, 0.02, -H / 2 + 0.05), (xs + 0.27, 0.0, -H / 2 - 0.1), (xs + 0.31, -0.01, -H / 2 - 0.25),
                     (xs + 0.36, -0.005, -H / 2 - 0.33)], w=0.05, t=0.006, wdir=(1, 0, 0), color="csj_ribbon_red"))
    # office ink splash on the front cover
    rnd = random.Random(7)
    blot = [(0.17 * (1 + 0.35 * math.sin(3 * a) + rnd.uniform(-0.15, 0.15)) * math.cos(a),
             0.14 * (1 + 0.3 * math.sin(5 * a + 1) + rnd.uniform(-0.15, 0.15)) * math.sin(a))
            for a in [2 * math.pi * i / 18 for i in range(18)]]
    ink = slab(blot, 0.006, rot=(90, 0, 0), color="csj_ink_wet", name="ink")
    move(ink, loc=(0.18, yf - 0.002, -0.35))
    p.append(ink)
    for (dx, dz, r) in ((0.42, -0.2, 0.03), (0.38, -0.55, 0.02), (0.02, -0.5, 0.025)):
        p.append(cyl(r, 0.006, loc=(dx, yf - 0.002, dz), rot=(90, 0, 0), color="csj_ink_wet", segs=10))
    # rubber band round the book
    rb = [(x1 + 0.01, 0, 0.3)]
    pts = []
    for (x, y, z) in ((x1 + 0.012, 0.0, 0.28), (0.3, yf - 0.012, 0.36), (xs - 0.05, yf * 0.6 - 0.01, 0.46),
                      (info["x0"] - 0.012, 0.0, 0.5), (xs - 0.05, yb * 0.6 + 0.01, 0.46), (0.3, yb + 0.012, 0.36),
                      (x1 + 0.012, 0.0, 0.28)):
        pts.append((x, y, z))
    p.append(tube(pts, radius=0.012, flat=0.5, segs=6, smooth=4, color="rubber", name="rubberband"))
    export_ex(p, "Office_Ledger", CAT, origin=(0, 0, 0), roblox=TOME_NOTE, view=TOME_VIEW,
              notes="Uncommon. Half-bound office ledger: green buckram, oxblood spine and corners, blank brass "
                    "label holder, index tabs, office-ink splash, rubber band. 1.15 x 0.42 x 1.55 studs.")


# ------------------------------------------------------------------------------------------
def moth_wing_outline(span=1.0, fore=True):
    if fore:
        pts = [(0.0, 0.0), (0.25, 0.12), (0.55, 0.3), (0.85, 0.44), (1.0, 0.42), (0.98, 0.3), (0.8, 0.12),
               (0.55, -0.02), (0.25, -0.06)]
    else:
        pts = [(0.0, 0.0), (0.2, -0.04), (0.45, -0.12), (0.62, -0.28), (0.6, -0.42), (0.45, -0.46),
               (0.28, -0.36), (0.12, -0.18)]
    return [(x * span, y * span) for x, y in pts]


def moth_light_lantern():
    p = []
    # wire bail handle (hand grip at origin) with a turned wooden grip
    bail = [(-0.3, 0, -0.42), (-0.32, 0, -0.2), (-0.24, 0, -0.03), (0, 0, 0.03), (0.24, 0, -0.03), (0.32, 0, -0.2),
            (0.3, 0, -0.42)]
    p.append(tube(bail, radius=0.016, segs=6, smooth=4, color="csj_brass", name="bail"))
    p.append(lathe([(0.0, -0.17), (0.04, -0.16), (0.05, -0.08), (0.05, 0.08), (0.04, 0.16), (0.0, 0.17)],
                   rot=(0, 90, 0), loc=(0, 0, 0.02), segs=10, color="wood_dark", name="grip"))
    # top cap with vents + moth-wing crest
    p.append(lathe([(0.0, -0.33), (0.1, -0.33), (0.12, -0.36), (0.24, -0.43), (0.3, -0.47), (0.31, -0.5),
                    (0.26, -0.52), (0.0, -0.52)], segs=28, color="csj_brass", name="cap"))
    for k in range(10):
        a = 2 * math.pi * k / 10
        v = box((0.04, 0.012, 0.03), loc=(math.cos(a) * 0.2, math.sin(a) * 0.2, -0.415),
                rot=(0, -30, math.degrees(a) + 90), color="ash_black")
        p.append(v)
    p.append(cyl(0.035, 0.08, loc=(0, 0, -0.3), color="csj_brass", segs=10))
    for sx in (-1, 1):                                    # bail pivots
        p.append(cyl(0.03, 0.05, loc=(sx * 0.3, 0, -0.44), rot=(0, 90, 0), color="csj_brass", segs=8))
    for sx in (-1, 1):
        for fore, sp, z0 in ((True, 0.28, -0.26), (False, 0.24, -0.27)):
            w = slab(moth_wing_outline(sp, fore), 0.012, color="csj_brass", name="crestwing")
            move(w, scale=(sx, 1, 1), rot=(90, 0, 0))
            move(w, rot=(0, -sx * 18 if fore else -sx * 30, 0))
            move(w, loc=(sx * 0.03, 0, z0 - 0.03))
            p.append(w)
    # glass globe (transparent) + brass guard wires
    globe = lathe([(0.12, -0.5), (0.2, -0.56), (0.25, -0.68), (0.26, -0.82), (0.24, -0.96), (0.18, -1.06),
                   (0.14, -1.1)], segs=28, color="csj_lamp_glass", name="globe")
    p.append(globe)
    for k in range(6):
        a = 2 * math.pi * k / 6
        pts = [(math.cos(a) * r, math.sin(a) * r, z) for r, z in ((0.25, -0.5), (0.29, -0.62), (0.3, -0.82),
                                                                  (0.28, -1.0), (0.22, -1.1))]
        p.append(tube(pts, radius=0.012, segs=5, smooth=3, color="csj_brass", name="guard"))
    p.append(torus(0.3, 0.014, loc=(0, 0, -0.8), color="csj_brass", seg=32, seg2=5))
    # fount (oil tank) base
    p.append(lathe([(0.0, -1.08), (0.2, -1.08), (0.3, -1.14), (0.33, -1.22), (0.33, -1.3), (0.3, -1.38),
                    (0.22, -1.42), (0.0, -1.42)], segs=28, color="csj_brass", name="fount"))
    p.append(cyl(0.04, 0.06, loc=(0.26, -0.12, -1.13), rot=(-20, 30, 0), color="csj_brass", segs=8))
    p.append(cyl(0.032, 0.1, loc=(0.3, 0.0, -1.2), rot=(0, 90, 0), color="csj_brass", segs=8))  # wick knob
    # the light: a glowing moth inside the globe + lantern dust motes
    body = skin_body([(0, 0, -0.78), (0, 0, -0.7), (0, 0, -0.88)], [(0, 1), (0, 2)],
                     [0.03, 0.022, 0.026], color="glow_lantern", subdiv=1, name="mothbody")
    p.append(body)
    for sx in (-1, 1):
        for fore, sp, tilt in ((True, 0.19, 25), (False, 0.15, 10)):
            w = slab(moth_wing_outline(sp, fore), 0.008, color="glow_lantern", name="mothwing")
            move(w, scale=(sx, 1, 1), rot=(90, 0, 0))
            move(w, rot=(0, 0, sx * tilt), loc=(sx * 0.01, 0, -0.76))
            p.append(w)
    rnd = random.Random(2)
    for i in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0.08, 0.18)
        p.append(ico(0.011, loc=(math.cos(a) * r, math.sin(a) * r, rnd.uniform(-1.0, -0.6)), subdiv=1,
                     color="glow_lantern"))
    export_ex(p, "Moth_Light_Lantern", CAT, origin=(0, 0, 0), roblox=LANTERN_NOTE,
              notes="Rare. Brass hurricane lantern with moth-wing crest; a glowing moth and lantern-dust motes "
                    "inside a clear globe (_Glass mesh). ~1.45 studs below the grip.")


# ------------------------------------------------------------------------------------------
def driftwood_staff():
    p = []
    rnd = random.Random(21)
    path = [(0.0, 0.0, -1.85), (0.03, 0.01, -1.0), (-0.02, 0.0, 0.0), (0.03, -0.02, 1.0), (-0.03, 0.02, 2.0),
            (0.02, 0.0, 2.9), (0.0, 0.0, 3.5)]
    rads = [0.06, 0.075, 0.08, 0.078, 0.082, 0.09, 0.1]
    shaft = tube(path, radius=rads, segs=12, smooth=6, color="driftwood", name="shaft")
    add_noise(shaft, 0.018, scale=4.0, seed=4)
    p.append(shaft)
    for (z, a, s) in ((-0.9, 40, 0.05), (0.8, 200, 0.045), (1.7, 110, 0.055), (2.4, 300, 0.04)):   # knots
        k = sphere(s, loc=(math.cos(math.radians(a)) * 0.07, math.sin(math.radians(a)) * 0.07, z), segs=10, rings=6,
                   scale=(1, 1, 1.6), color="driftwood")
        p.append(k)
    p.append(tube([(0.05, 0.02, 1.7), (0.14, 0.05, 1.84), (0.2, 0.06, 1.88)], radius=[0.035, 0.025, 0.012],
                  segs=8, smooth=3, color="driftwood", name="twig"))
    # three tines twisting up to cradle the sea-glass orb
    orb_c = (0.0, 0.0, 4.02)
    for k in range(3):
        a0 = math.radians(120 * k + 20)
        pts = []
        for i in range(9):
            t = i / 8
            a = a0 + t * 1.3
            r = 0.06 + 0.22 * math.sin(min(t * 1.25, 1) * math.pi * 0.9) + (0.02 if t > 0.85 else 0)
            z = 3.4 + 0.95 * t
            pts.append((math.cos(a) * r, math.sin(a) * r, z))
        pts.append((math.cos(a0 + 1.45) * 0.06, math.sin(a0 + 1.45) * 0.06, 4.38))
        tn = tube(pts, radius=[0.06, 0.055, 0.05, 0.045, 0.04, 0.035, 0.03, 0.025, 0.018, 0.008], segs=8, smooth=3,
                  color="driftwood", name="tine")
        add_noise(tn, 0.008, scale=6.0, seed=k)
        p.append(tn)
    p.append(ico(0.21, loc=orb_c, subdiv=3, color="csj_seaglass", scale=(1, 1, 1.08), name="orb"))
    # kelp rope + copper wire binding under the orb
    for i in range(5):
        z = 3.38 + i * 0.045
        p.append(torus(0.105 + 0.01 * i, 0.022, loc=(0, 0, z), rot=(6 if i % 2 else -6, 0, 0), color="kelp", seg=16,
                       seg2=5))
    for i in range(4):
        p.append(torus(0.1, 0.008, loc=(0, 0, 3.25 - i * 0.03), color="csj_copper", seg=16, seg2=4))
    # kelp rope grip at origin + dangling kelp strands
    for i in range(9):
        p.append(torus(0.088, 0.02, loc=(0, 0, -0.32 + i * 0.08), rot=(10 if i % 2 else -10, 0, 0), color="kelp",
                       seg=14, seg2=5))
    for k, (a, L) in enumerate(((30, 0.75), (160, 0.55), (250, 0.65))):
        a = math.radians(a)
        x0, y0 = math.cos(a) * 0.12, math.sin(a) * 0.12
        pts = [(x0, y0, 3.36), (x0 * 1.6, y0 * 1.6, 3.3 - L * 0.3), (x0 * 1.3 + 0.03, y0 * 1.3, 3.3 - L * 0.65),
               (x0 * 1.7, y0 * 1.7 - 0.02, 3.3 - L)]
        p.append(ribbon(pts, w=0.07, t=0.008, wdir=lambda i, q, a=a: (-math.sin(a), math.cos(a), 0.2), color="kelp",
                        smooth_n=4, taper=None, name="kelpstrand"))
    # barnacles + a small spiral shell and a brine pearl on a cord
    for i in range(10):
        z = rnd.uniform(-1.6, 3.2)
        if -0.4 < z < 0.45:
            continue
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0.018, 0.035)
        b = lathe([(r, 0), (r * 0.85, r * 0.6), (r * 0.45, r * 1.1), (0.0, r * 0.95)], segs=8, color="bone_dark")
        aim_z(b, (math.cos(a) * 0.075, math.sin(a) * 0.075, z), (math.cos(a), math.sin(a), 0))
        p.append(b)
    shell = tube([(0.12, -0.12, 3.12), (0.16, -0.14, 3.05), (0.18, -0.15, 2.97)], radius=[0.045, 0.03, 0.005], segs=10,
                 smooth=3, color="bone", name="shell")
    p.append(shell)
    p.append(tube([(0.0, -0.11, 3.3), (0.03, -0.16, 3.1), (0.02, -0.17, 2.92)], radius=0.007, segs=4, smooth=3,
                  color="burlap"))
    p.append(sphere(0.045, loc=(0.02, -0.17, 2.88), segs=14, rings=8, color="csj_brine_pearl"))
    export_ex(p, "Driftwood_Staff", CAT, origin=(0, 0, 0), roblox=STAFF_NOTE,
              notes="Rare. Gnarled driftwood staff whose three tines cradle a frosted sea-glass orb; kelp-rope "
                    "bindings, copper wire, barnacles, a brine pearl. ~6.4 studs.")


# ------------------------------------------------------------------------------------------
def signal_tome():
    p, info = book(W=1.2, H=1.6, T=0.46, bt=0.05, cover="leather_dark", spine="leather_dark", pages="paper",
                   bands=0, headband="cloth_black")
    x1, H, yf, yb, xs, rs = info["x1"], info["H"], info["yf"], info["yb"], info["xs"], info["rs"]
    p += corner_caps(info, color="steel_dark", size=0.2, t=0.016)
    # riveted steel front plate
    plate = slab(rrect(0.86, 1.22, 0.06, 3), 0.03, rot=(90, 0, 0), color="gunmetal", name="plate")
    move(plate, loc=(0.1, yf - 0.012, 0.0))
    p.append(plate)
    for x in (-0.3, 0.5):
        for z in (-0.56, 0.56):
            p.append(bolt_head((x, yf - 0.026, z), (0, -1, 0), r=0.022, h=0.016, color="steel"))
    # speaker grille (concentric ridges) top half
    gc = (0.1, yf - 0.027, 0.22)
    p.append(cyl(0.3, 0.012, loc=gc, rot=(90, 0, 0), color="ash_black", segs=32))
    for i, r in enumerate((0.06, 0.12, 0.18, 0.24, 0.29)):
        p.append(torus(r, 0.011, loc=(gc[0], gc[1] - 0.007, gc[2]), rot=(90, 0, 0), color="steel", seg=32, seg2=5))
    p.append(sphere(0.035, loc=(gc[0], gc[1] - 0.01, gc[2]), segs=10, rings=6, color="steel", scale=(1, 0.5, 1)))
    # tuning dial window with needle + knob
    dz = -0.33
    p.append(box((0.6, 0.02, 0.16), loc=(0.1, yf - 0.03, dz), color="steel", bevel=0.01))
    p.append(box((0.54, 0.012, 0.11), loc=(0.1, yf - 0.04, dz), color="csj_dial_enamel", bevel=0.004))
    for i in range(11):
        p.append(box((0.006, 0.006, 0.04 if i % 5 == 0 else 0.025), loc=(-0.15 + i * 0.05, yf - 0.047, dz + 0.025),
                     color="ink"))
    p.append(box((0.008, 0.006, 0.1), loc=(0.14, yf - 0.05, dz), color="paint_red"))
    p.append(lathe([(0.0, 0.0), (0.07, 0.0), (0.075, 0.03), (0.06, 0.06), (0.0, 0.065)], rot=(90, 0, 0),
                   loc=(0.46, yf - 0.025, -0.5), segs=16, color="plastic_black", name="knob"))
    # epic gem socket: ruby signal lamp
    p.append(torus(0.04, 0.012, loc=(-0.22, yf - 0.03, -0.5), rot=(90, 0, 0), color="steel", seg=16, seg2=5))
    p.append(cabochon(0.034, 0.03, loc=(-0.22, yf - 0.028, -0.5), rot=(90, 0, 0), color="ruby"))
    # copper signal coil wound round the spine
    turns = 26
    pts = []
    for i in range(turns * 10 + 1):
        t = i / (turns * 10)
        a = 2 * math.pi * turns * t
        z = -0.42 + 0.84 * t
        pts.append((xs + (rs + 0.015) * math.cos(a) * 0.75, (rs + 0.01) * math.sin(a), z))
    p.append(tube(pts, radius=0.011, segs=5, color="csj_copper", name="coil"))
    for z in (-0.46, 0.46):
        bo = [(xs + (rs + 0.03) * math.cos(math.radians(a)) * 0.75, (rs + 0.022) * math.sin(math.radians(a)))
              for a in range(95, 266, 10)]
        bo += [(xs + (rs - 0.02) * math.cos(math.radians(a)) * 0.75, (rs - 0.02) * math.sin(math.radians(a)))
               for a in range(265, 94, -10)]
        p.append(slab(bo, 0.05, loc=(0, 0, z), color="steel_dark", name="coilstop"))
    # telescoping antenna out of the spine head
    base = Vector((xs - 0.1, 0.0, H / 2 - 0.05))
    d = Vector((-0.35, 0.05, 1.0)).normalized()
    p.append(cyl_between(base, base + d * 0.1, 0.035, color="steel_dark", segs=10))
    seglen = [(0.42, 0.016), (0.4, 0.012), (0.36, 0.009)]
    s0 = base + d * 0.08
    for L, r in seglen:
        p.append(cyl_between(s0, s0 + d * L, r, color="chrome", segs=8))
        p.append(cyl_between(s0 + d * (L - 0.02), s0 + d * (L + 0.005), r * 1.35, color="chrome", segs=8))
        s0 = s0 + d * (L - 0.015)
    p.append(sphere(0.022, loc=tuple(s0 + d * 0.01), segs=10, rings=6, color="chrome"))
    # strap clasp across the fore-edge
    p.append(ribbon([(0.25, yb + 0.01, -0.05), (x1 + 0.03, yb * 0.6, -0.05), (x1 + 0.045, 0, -0.05),
                     (x1 + 0.03, yf * 0.6, -0.05), (0.5, yf - 0.012, -0.05)], w=0.12, t=0.018, wdir=(0, 0, 1),
                    color="leather", smooth_n=3))
    p.append(box((0.05, 0.03, 0.16), loc=(0.5, yf - 0.03, -0.05), color="steel", bevel=0.008))
    export_ex(p, "Signal_Tome", CAT, origin=(0, 0, 0), roblox=TOME_NOTE, view=TOME_VIEW,
              notes="Epic. Radio-tome: riveted gunmetal cover with speaker grille, tuning dial and ruby signal "
                    "lamp (gem socket), copper Signal Coil wound round the spine, telescoping antenna.")


# ------------------------------------------------------------------------------------------
def hales_field_notes():
    p, info = book(W=0.95, H=1.32, T=0.4, bt=0.03, cover="leather", spine="leather", pages="csj_scrap_paper",
                   bands=0, headband=None, round_spine=False,
                   cover_outline=rrect(0.95 - 0.2 * 0.55, 1.32, 0.12, 5, cx=(-0.475 + 0.2 * 0.55 + 0.475) / 2))
    x1, H, yf, yb, xs = info["x1"], info["H"], info["yf"], info["yb"], info["xs"]
    rnd = random.Random(31)
    # swollen with loose sheets: papers jutting out of the fore-edge and head
    sheets = [("paper", (x1 + 0.06, -0.08, 0.2), (0, 0, 6), (0.3, 0.008, 0.5)),
              ("csj_kraft", (x1 + 0.03, 0.05, -0.25), (0, 0, -4), (0.26, 0.008, 0.42)),
              ("csj_ticket_blue", (0.12, 0.1, H / 2 + 0.06), (0, 5, 0), (0.55, 0.008, 0.3)),
              ("paper", (-0.1, -0.06, H / 2 + 0.03), (0, -8, 0), (0.4, 0.008, 0.3)),
              ("csj_scrap_paper", (x1 + 0.02, 0.12, 0.45), (0, 0, 3), (0.22, 0.008, 0.26))]
    for col, loc, rot, size in sheets:
        p.append(box(size, loc=(loc[0] - size[0] / 2 + 0.06 if loc[0] > 0.3 else loc[0], loc[1], loc[2]),
                     rot=rot, color=col, bevel=0.002))
    # folded star chart sticking out (with constellation dots)
    sc = box((0.32, 0.012, 0.44), loc=(0.28, -0.13, H / 2 + 0.05), rot=(0, -12, 0), color="csj_ticket_blue",
             bevel=0.003)
    p.append(sc)
    for (dx, dz) in ((-0.08, 0.1), (0.0, 0.16), (0.06, 0.12), (0.1, 0.18)):
        x = 0.28 + dx * math.cos(math.radians(12)) + (dz) * math.sin(math.radians(-12)) * 0
        p.append(cyl(0.012, 0.006, loc=(0.28 + dx, -0.14, H / 2 + 0.05 + dz - 0.04), rot=(90, 0, 0),
                     color="ink", segs=6))
    # photograph corner (glossy) and a brass paperclip on the front sheet
    p.append(box((0.24, 0.006, 0.18), loc=(x1 + 0.08, -0.17, -0.45), rot=(0, 18, 0), color="plastic_white",
                 bevel=0.002))
    p.append(box((0.19, 0.007, 0.13), loc=(x1 + 0.08, -0.175, -0.45), rot=(0, 18, 0), color="ash_dark",
                 bevel=0.002))
    clip = [(0.02, 0, 0), (0.02, 0, 0.2), (-0.02, 0, 0.2), (-0.02, 0, 0.03), (0.0, 0, 0.03), (0.0, 0, 0.15)]
    pc = tube([(x1 - 0.05 + x, yf - 0.012, 0.32 + z) for x, y, z in clip], radius=0.006, segs=4,
              color="csj_brass", name="clip")
    p.append(pc)
    # leather wrap strap (twice round), brass buckle, pencil tucked under it
    for i, z in enumerate((0.12, -0.08)):
        pts = [(info["x0"] - 0.015, 0.0, z), (xs, yf - 0.018, z + 0.01), (0.2, yf - 0.02, z + 0.02),
               (x1 + 0.03, 0.0, z + 0.03), (0.2, yb + 0.02, z + 0.04), (xs, yb + 0.018, z + 0.05),
               (info["x0"] - 0.015, 0.0, z + 0.06)]
        p.append(ribbon(pts, w=0.09, t=0.016, wdir=(0, 0, 1), color="leather_dark", smooth_n=4, name="wrap"))
    p.append(box((0.13, 0.02, 0.12), loc=(0.02, yf - 0.032, 0.13), color="csj_brass", bevel=0.01))
    p.append(box((0.08, 0.02, 0.07), loc=(0.02, yf - 0.036, 0.13), color="leather_dark", bevel=0.005))
    # pencil (hexagonal, faded yellow paint, brass ferrule, sharpened)
    pz, py = 0.03, yf - 0.045
    p.append(cyl(0.025, 0.75, loc=(0.02, py, pz), rot=(0, 90, 0), segs=6, color="paint_yellow", name="pencil"))
    p.append(cyl(0.026, 0.06, loc=(-0.38, py, pz), rot=(0, 90, 0), segs=12, color="csj_brass"))
    p.append(cyl(0.024, 0.05, loc=(-0.435, py, pz), rot=(0, 90, 0), segs=10, color="csj_ticket_pink"))
    p.append(cone(0.025, 0.1, loc=(0.445, py, pz), rot=(0, 90, 0), segs=6, color="wood_light"))
    p.append(cone(0.009, 0.035, loc=(0.49, py, pz), rot=(0, 90, 0), segs=6, color="charcoal"))
    # coffee ring stain + stitched repair patch on the cover
    p.append(torus(0.13, 0.012, loc=(0.18, yf - 0.002, -0.38), rot=(90, 0, 0), color="leather_dark", seg=24,
                   seg2=4, scale=(1, 1, 0.2)))
    patch = slab(rrect(0.24, 0.2, 0.04, 3), 0.008, rot=(90, 0, 0), color="leather_dark", name="patch")
    move(patch, loc=(-0.18, yf - 0.004, -0.4))
    p.append(patch)
    for i in range(8):
        a = 2 * math.pi * i / 8
        p.append(box((0.028, 0.006, 0.008), loc=(-0.18 + math.cos(a) * 0.1, yf - 0.009, -0.4 + math.sin(a) * 0.08),
                     rot=(0, -math.degrees(a), 0), color="burlap"))
    # project ID badge on a clip, hanging from the strap (blank: photo square + star emblem)
    badge_c = (x1 - 0.1, yf - 0.06, -0.34)
    p.append(box((0.2, 0.012, 0.28), loc=badge_c, rot=(0, 8, 0), color="plastic_white", bevel=0.01))
    p.append(box((0.08, 0.006, 0.1), loc=(badge_c[0] - 0.04, badge_c[1] - 0.008, badge_c[2] + 0.04), rot=(0, 8, 0),
                 color="ash", bevel=0.002))
    st = slab(star_pts(5, 0.035, 0.015), 0.006, rot=(90, 8, 0), color="csj_brass", name="badgestar")
    move(st, loc=(badge_c[0] + 0.05, badge_c[1] - 0.009, badge_c[2] + 0.04))
    p.append(st)
    p.append(box((0.04, 0.03, 0.08), loc=(badge_c[0] + 0.02, badge_c[1], badge_c[2] + 0.17), color="csj_steel",
                 bevel=0.006))
    export_ex(p, "Hales_Field_Notes", CAT, origin=(0, 0, 0), roblox=TOME_NOTE, view=TOME_VIEW,
              notes="Legendary. Dr. Hale's swollen leather field notebook: loose sheets and a folded star chart, "
                    "photo, paperclip, double wrap strap with brass buckle, pencil, coffee ring, blank project "
                    "ID badge (no text).")


# ------------------------------------------------------------------------------------------
def aurora_staff():
    p = []
    p.append(cyl(0.07, 5.0, loc=(0, 0, 0.6), r_top=0.062, color="csj_birch", segs=14, name="shaft"))
    # birch-bark lenticels
    rnd = random.Random(8)
    for i in range(26):
        z = rnd.uniform(-1.7, 2.9)
        if -0.4 < z < 0.4:
            continue
        a = rnd.uniform(0, 360)
        b = box((0.05, 0.01, 0.012), loc=(0.068, 0, 0), color="charcoal")
        move(b, rot=(0, 0, a), loc=(0, 0, z))
        p.append(b)
    # silver butt spike + ferrules
    p.append(lathe([(0.0, -2.25), (0.03, -2.12), (0.07, -1.95), (0.08, -1.88), (0.074, -1.84)], segs=14,
                   color="csj_silver"))
    for z in (-1.0, 0.48, 1.6):
        p.append(lathe([(0.07, z - 0.05), (0.085, z - 0.04), (0.09, z), (0.085, z + 0.04), (0.07, z + 0.05)],
                       segs=16, color="csj_silver"))
    # white leather grip with silver wire
    p.append(cyl(0.08, 0.72, color="cloth_white", segs=14))
    for i in range(9):
        p.append(torus(0.081, 0.006, loc=(0, 0, -0.32 + i * 0.08), rot=(6, 0, 0), color="csj_silver", seg=14, seg2=4))
    # aurora-pelt cuff below the head
    cuff = skin_body([(0, 0, 2.62), (0, 0, 2.95)], [(0, 1)], [0.14, 0.12], color="csj_aurora_pelt", subdiv=2,
                     lumpy=0.015, name="pelt")
    p.append(cuff)
    p.append(torus(0.135, 0.014, loc=(0, 0, 2.66), color="csj_silver", seg=18, seg2=5))
    # silver socket
    p.append(lathe([(0.065, 2.95), (0.09, 3.0), (0.11, 3.12), (0.08, 3.22), (0.055, 3.26)], segs=16,
                   color="csj_silver"))
    # fox-tail curl: tapered silver spiral rising from the socket and wrapping the crystal
    pts = []
    n = 26
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(-90 + 330 * t)
        r = 0.55 * (1 - 0.58 * t)
        cx, cz = 0.0, 3.85
        x = cx + r * math.cos(a) * (1 if t > 0.0 else 1)
        z = cz + r * math.sin(a) * 1.15
        if t < 0.08:
            x = x * (t / 0.08)
        pts.append((x, 0.0, z))
    rads = [0.055 * (1 - 0.75 * (i / (n - 1))) + 0.01 for i in range(n)]
    p.append(tube(pts, radius=rads, segs=10, smooth=2, color="csj_silver", name="curl"))
    p.append(tube([(0.0, 0, 3.24), (0.0, 0, 3.3), (pts[1][0], 0, pts[1][2])], radius=[0.055, 0.058, 0.06], segs=10,
                  color="csj_silver"))
    # opal/moonstone crystal cluster cradled in the curl, with silver prongs
    cc = (0.0, 0.0, 3.86)
    for (dx, dz, h, r, tilt, col) in ((0, 0, 0.5, 0.085, 0, "opal"), (0.08, -0.06, 0.28, 0.05, 25, "csj_moonstone"),
                                      (-0.08, -0.05, 0.32, 0.055, -22, "csj_moonstone")):
        cr = lathe([(0.0, -h * 0.45), (r, -h * 0.3), (r, h * 0.25), (0.0, h * 0.55)], segs=6, color=col,
                   name="crystal")
        move(cr, rot=(0, tilt, 0), loc=(cc[0] + dx, cc[1], cc[2] + dz))
        p.append(cr)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        p.append(tube([(math.cos(a) * 0.04, math.sin(a) * 0.04, 3.55), (math.cos(a) * 0.11, math.sin(a) * 0.11, 3.66),
                       (math.cos(a) * 0.09, math.sin(a) * 0.09, 3.78)], radius=0.012, segs=5, smooth=3,
                      color="csj_silver", name="prong"))
    p.append(lathe([(0.0, 3.52), (0.12, 3.56), (0.11, 3.62), (0.0, 3.63)], segs=14, color="csj_silver"))
    p.append(tube([(0.0, 0, 3.3), (0.0, 0, 3.55)], radius=0.03, segs=8, color="csj_silver"))
    # hanging prisms on fine chains from the curl
    for (x, z, L) in ((0.42, 3.62, 0.25), (-0.36, 3.7, 0.18)):
        p += chain([(x, 0, z), (x + 0.01, 0, z - L)], link_len=0.035, wire=0.005, color="csj_silver", smooth_n=0)
        pr = lathe([(0.0, 0.0), (0.03, -0.04), (0.03, -0.1), (0.0, -0.15)], segs=6, color="crystal")
        move(pr, loc=(x + 0.01, 0, z - L - 0.005))
        p.append(pr)
    # fox-tail tassel of aurora pelt hanging from the socket
    tail = skin_body([(0.1, -0.04, 3.1), (0.18, -0.06, 2.85), (0.22, -0.06, 2.55), (0.2, -0.05, 2.3)],
                     [(0, 1), (1, 2), (2, 3)], [0.04, 0.07, 0.06, 0.02], color="csj_aurora_pelt", subdiv=2,
                     lumpy=0.01, name="tail")
    p.append(tail)
    p.append(skin_body([(0.2, -0.05, 2.38), (0.2, -0.05, 2.26)], [(0, 1)], [0.04, 0.012], color="fur_dark",
                       subdiv=2, name="tailtip"))
    p.append(torus(0.045, 0.01, loc=(0.11, -0.04, 3.09), rot=(0, 30, 0), color="csj_silver", seg=12, seg2=4))
    for o in p:                                  # enlarge the whole head so it reads at a distance
        if K.bounds([o])[0].z > 3.2:
            move(o, loc=(0, 0, -3.26))
            move(o, scale=(1.45, 1.45, 1.45), loc=(0, 0, 3.26))
    export_ex(p, "Aurora_Staff", CAT, origin=(0, 0, 0), roblox=STAFF_NOTE,
              notes="Legendary. Pale birch staff with silver fittings; a fox-tail spiral of silver cradles an opal "
                    "and moonstone crystal cluster, aurora-pelt cuff and tail tassel, hanging prisms. ~6.4 studs.")


# ------------------------------------------------------------------------------------------
def sphinx_outline():
    """Recumbent sphinx profile facing -X (lion body, nemes headdress)."""
    pts = [(0.48, -0.12), (0.5, -0.04), (0.46, 0.02), (0.42, 0.0), (0.36, 0.06), (0.2, 0.08), (0.02, 0.09),
           (-0.12, 0.12), (-0.18, 0.24), (-0.17, 0.33), (-0.24, 0.36), (-0.32, 0.34), (-0.34, 0.26),
           (-0.31, 0.2), (-0.36, 0.12), (-0.4, 0.04), (-0.5, -0.04), (-0.52, -0.1), (-0.42, -0.12),
           (-0.3, -0.12), (0.1, -0.12)]
    return pts


def sphinx_riddle_tome():
    p, info = book(W=1.22, H=1.62, T=0.46, bt=0.05, cover="csj_sand_leather", spine="csj_lapis",
                   pages="csj_gold", bands=5, band_color="csj_gold", headband="csj_ribbon_red")
    x1, H, yf, yb, xs = info["x1"], info["H"], info["yf"], info["yb"], info["xs"]
    p += corner_caps(info, color="csj_gold", size=0.22, t=0.016)
    # gilt border frame on the cover
    fr = rrect(0.86, 1.32, 0.08, 4)
    p.append(loop_sweep(fr, 0.016, seg2=5, rot=(90, 0, 0), loc=(0.1, yf - 0.006, 0), color="csj_gold",
                        name="border"))
    # mirror oval in a gold rim with a recumbent sphinx in relief
    oc = (0.1, yf, 0.12)
    ov = superellipse(0.3, 0.38, 2.0, 40)
    m = slab(ov, 0.02, rot=(90, 0, 0), color="csj_mirror", name="mirror")
    move(m, loc=(oc[0], yf - 0.006, oc[2]))
    p.append(m)
    p.append(loop_sweep(ov, 0.022, seg2=6, rot=(90, 0, 0), loc=(oc[0], yf - 0.012, oc[2]), color="csj_gold",
                        name="rim"))
    sph = slab([(x * 0.62, y * 0.62) for x, y in sphinx_outline()], 0.028, rot=(90, 0, 0), color="csj_gold",
               name="sphinx")
    move(sph, loc=(oc[0], yf - 0.028, oc[2] - 0.08))
    p.append(sph)
    p.append(sphere(0.01, loc=(oc[0] - 0.175, yf - 0.044, oc[2] + 0.1), segs=6, rings=4, color="csj_lapis"))
    # three gold studs (riddle count) under the oval
    for i in range(3):
        p.append(cabochon(0.035, 0.025, loc=(0.0 + i * 0.1, yf - 0.002, -0.36), rot=(90, 0, 0), color="csj_gold"))
    # cryptex clasp: strap from the back cover round the fore-edge into a 3-ring combination lock
    zc = -0.58
    p.append(ribbon([(0.3, yb + 0.012, zc), (x1 + 0.02, yb * 0.7, zc), (x1 + 0.05, 0, zc),
                     (x1 + 0.02, yf * 0.7, zc), (0.38, yf - 0.02, zc)], w=0.14, t=0.018, wdir=(0, 0, 1),
                    color="leather_dark", smooth_n=3))
    lc = (0.3, yf - 0.07, zc)
    p.append(cyl(0.045, 0.42, loc=lc, rot=(0, 90, 0), color="csj_bronze_bright", segs=16))
    for i in range(3):
        ring = lathe2([(0.065, -0.05), (0.075, -0.045), (0.075, 0.045), (0.065, 0.05)], segs=24,
                      fn=lambda th, r, z, i=i: r * (1 - 0.06 * (math.cos(12 * (th + i * 0.21)) > 0.6)),
                      color="csj_gold", name="cryptex")
        move(ring, rot=(0, 90, 0), loc=(lc[0] - 0.11 + i * 0.11, lc[1], lc[2]))
        p.append(ring)
    for sx in (-1, 1):
        p.append(lathe([(0.0, 0.0), (0.06, 0.0), (0.05, 0.03), (0.02, 0.05), (0.0, 0.05)], rot=(0, sx * 90, 0),
                       loc=(lc[0] + sx * 0.2, lc[1], lc[2]), segs=16, color="csj_bronze_bright"))
    p.append(box((0.05, 0.04, 0.14), loc=(0.07, yf - 0.03, zc), color="csj_bronze_bright", bevel=0.01))
    export_ex(p, "Sphinx_Riddle_Tome", CAT, origin=(0, 0, 0), roblox=TOME_NOTE, view=TOME_VIEW,
              notes="Legendary. Sand-leather tome, lapis spine with gilt bands, gilt page edges; a recumbent gold "
                    "sphinx on a mirror oval; a three-ring cryptex lock (every third power) holds it shut.")


# ------------------------------------------------------------------------------------------
def lantern_of_kindle():
    p = []
    # ring handle at the origin
    p.append(torus(0.13, 0.026, loc=(0, 0, 0.0), rot=(90, 0, 0), color="csj_iron_black", seg=24, seg2=8))
    p.append(cyl(0.035, 0.12, loc=(0, 0, -0.17), color="csj_iron_black", segs=10))
    # crown: finial, domed roof with flared eaves, vent ring, five starshards on the crown
    p.append(lathe([(0.0, -0.14), (0.05, -0.16), (0.06, -0.2), (0.04, -0.24), (0.07, -0.27), (0.0, -0.28)],
                   segs=14, color="csj_iron_black"))
    roof = lathe([(0.0, -0.27), (0.1, -0.3), (0.2, -0.36), (0.33, -0.46), (0.45, -0.55), (0.5, -0.58),
                  (0.49, -0.62), (0.0, -0.62)], segs=4, color="csj_iron_black", name="roof")
    move(roof, rot=(0, 0, 45))
    p.append(roof)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        p.append(tube([(math.cos(a) * 0.08, math.sin(a) * 0.08, -0.3), (math.cos(a) * 0.4, math.sin(a) * 0.4, -0.5),
                       (math.cos(a) * 0.56, math.sin(a) * 0.56, -0.55), (math.cos(a) * 0.6, math.sin(a) * 0.6, -0.5)],
                      radius=0.016, segs=6, smooth=3, color="csj_iron_black", name="crocket"))
    for k in range(5):
        a = math.radians(90 + 72 * k)
        sh = lathe([(0.0, 0.0), (0.02, 0.03), (0.0, 0.07)], segs=4, color="glow_star", name="starshard")
        move(sh, rot=(0, 25, math.degrees(a)), loc=(math.cos(a) * 0.17, math.sin(a) * 0.17, -0.36))
        p.append(sh)
    p.append(box((0.62, 0.62, 0.05), loc=(0, 0, -0.64), color="csj_iron_black", bevel=0.015))
    # tapered four-pane body: corner posts, clear panes, the never-out flame inside
    zt, zb, wt, wb = -0.66, -1.42, 0.27, 0.18
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.append(cyl_between((sx * wt, sy * wt, zt), (sx * wb, sy * wb, zb), 0.025, color="csj_iron_black", segs=8))
    for k in range(4):
        hh = (zt - zb) / 2
        pane = slab([(-wt + 0.02, hh), (wt - 0.02, hh), (wb - 0.02, -hh), (-wb + 0.02, -hh)], 0.012,
                    color="csj_lamp_glass", name="pane")
        move(pane, rot=(90, 0, 0))
        tilt = math.degrees(math.atan2(wt - wb, zt - zb))
        mid = (wt + wb) / 2
        move(pane, rot=(tilt, 0, 0), loc=(0, -mid, (zt + zb) / 2))
        move(pane, rot=(0, 0, 90 * k))
        p.append(pane)
        # muntin cross-bar
        bar = box((0.44, 0.02, 0.02), loc=(0, -(wt * 0.5 + wb * 0.5) - 0.005, (zt + zb) / 2), color="csj_iron_black",
                  bevel=0.004)
        move(bar, rot=(0, 0, 90 * k))
        p.append(bar)
    # burner + flame (glow) + small reflector
    p.append(lathe([(0.0, -1.42), (0.08, -1.42), (0.07, -1.3), (0.04, -1.26), (0.0, -1.26)], segs=12,
                   color="csj_brass"))
    flame = lathe([(0.0, -1.27), (0.05, -1.22), (0.07, -1.12), (0.06, -1.02), (0.03, -0.92), (0.0, -0.85)], segs=14,
                  color="glow_lantern", name="flame")
    p.append(flame)
    # base: inverted cone, gallery ring, bottom finial
    p.append(box((0.44, 0.44, 0.05), loc=(0, 0, -1.44), color="csj_iron_black", bevel=0.012))
    p.append(lathe([(0.25, -1.46), (0.24, -1.5), (0.14, -1.6), (0.08, -1.68), (0.06, -1.74), (0.08, -1.78),
                    (0.04, -1.86), (0.0, -1.9)], segs=4, rot=(0, 0, 45), color="csj_iron_black", name="basecone"))
    # trophy charms from every region boss on short chains round the base
    charms = [("bell", 45), ("key", 135), ("antler", 225), ("fang", 315), ("compass", 0)]
    for kind, ang in charms:
        a = math.radians(ang)
        r0 = 0.22
        top = (math.cos(a) * r0, math.sin(a) * r0, -1.47)
        bot = (math.cos(a) * (r0 + 0.02), math.sin(a) * (r0 + 0.02), -1.62)
        p += chain([top, bot], link_len=0.04, wire=0.006, color="csj_brass", smooth_n=0)
        c = Vector(bot) + Vector((0, 0, -0.04))
        if kind == "bell":
            b = lathe([(0.0, 0.03), (0.02, 0.025), (0.035, -0.02), (0.05, -0.06), (0.0, -0.06)], segs=12,
                      color="csj_brass", name="bell")
            move(b, loc=tuple(c))
            p.append(b)
        elif kind == "key":
            k = slab([(-0.03, 0.03), (0.03, 0.03), (0.04, -0.04), (-0.04, -0.04)], 0.03, color="csj_sandstone",
                     name="keystone")
            move(k, rot=(90, 0, ang + 90), loc=tuple(c))
            p.append(k)
        elif kind == "antler":
            p.append(tube([tuple(c + Vector((0, 0, 0.02))), tuple(c + Vector((0.0, 0, -0.06))),
                           tuple(c + Vector((0.03, 0.0, -0.1)))], radius=[0.012, 0.01, 0.004], segs=5, smooth=2,
                          color="bone"))
            p.append(tube([tuple(c + Vector((0.0, 0, -0.04))), tuple(c + Vector((-0.03, 0, -0.08)))],
                          radius=[0.008, 0.003], segs=5, color="bone"))
        elif kind == "fang":
            f = cone(0.018, 0.1, rot=(180, 0, 0), segs=8, color="tooth", name="fang")
            move(f, loc=tuple(c + Vector((0, 0, -0.03))))
            p.append(f)
        else:
            cp = cyl(0.04, 0.015, rot=(90, 0, ang + 90), color="csj_brass", segs=14, name="compass")
            move(cp, loc=tuple(c + Vector((0, 0, -0.02))))
            p.append(cp)
    export_ex(p, "Lantern_of_Kindle_replica", CAT, origin=(0, 0, 0), roblox=LANTERN_NOTE,
              notes="Mythic. Hand-sized replica of Kindle's never-out street lantern: black iron crown with five "
                    "glowing starshards, clear tapered panes round a Neon flame, boss-trophy charms (bell, "
                    "keystone, antler, fang, compass) on the base. ~1.9 studs.")


# ------------------------------------------------------------------------------------------
def firmament_codex():
    p, info = book(W=1.32, H=1.78, T=0.52, bt=0.06, cover="csj_night_enamel", spine="csj_night_enamel",
                   pages="glow_whitegold", bands=5, band_color="csj_whitegold", headband="csj_whitegold")
    x1, H, yf, yb, xs = info["x1"], info["H"], info["yf"], info["yb"], info["xs"]
    p += corner_caps(info, color="csj_whitegold", size=0.3, t=0.02)
    # white-gold frame on both covers
    for y, s in ((yf, -1), (yb, 1)):
        fr = rrect(1.02, 1.5, 0.1, 4)
        f = loop_sweep(fr, 0.026, seg2=6, rot=(90, 0, 0), color="csj_whitegold", name="frame")
        move(f, loc=(0.1, y + s * 0.01, 0))
        p.append(f)
    # armillary rings on the front cover round a central glowing star
    c = Vector((0.1, yf - 0.012, 0.12))
    for R, tilt in ((0.42, 0), (0.33, 0)):
        p.append(torus(R, 0.018, loc=tuple(c), rot=(90, 0, 0), color="csj_whitegold", seg=48, seg2=6))
    el = loop_sweep(superellipse(0.42, 0.13, 2, 40), 0.014, seg2=5, rot=(90, 0, 28), color="csj_whitegold",
                    name="ecliptic")
    move(el, loc=tuple(c + Vector((0, -0.01, 0))))
    p.append(el)
    st = slab(star_pts(8, 0.17, 0.06, start=90), 0.03, rot=(90, 0, 0), color="glow_star", name="star")
    move(st, loc=tuple(c + Vector((0, -0.02, 0))))
    p.append(st)
    p.append(cyl(0.07, 0.02, loc=tuple(c + Vector((0, -0.005, 0))), rot=(90, 0, 0), color="csj_whitegold", segs=20))
    for k in range(4):                                     # long rays to the frame
        a = math.radians(45 + 90 * k)
        p.append(cyl_between(tuple(c + Vector((math.cos(a) * 0.44, -0.004, math.sin(a) * 0.44))),
                             tuple(c + Vector((math.cos(a) * 0.62, -0.004, math.sin(a) * 0.62))), 0.012,
                             color="csj_whitegold", segs=6, r1=0.003))
    # constellation in the lower field: star points joined by fine white-gold lines
    cons = [(-0.22, -0.48), (-0.05, -0.56), (0.12, -0.5), (0.28, -0.62), (0.4, -0.5), (0.2, -0.38)]
    for (x, z) in cons:
        p.append(sphere(0.022, loc=(0.1 + x, yf - 0.016, z), segs=8, rings=5, color="glow_star"))
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (2, 5)):
        x0, z0 = cons[a]
        x1_, z1 = cons[b]
        p.append(cyl_between((0.1 + x0, yf - 0.008, z0), (0.1 + x1_, yf - 0.008, z1), 0.006, color="csj_whitegold",
                             segs=5))
    for (x, z) in ((-0.3, 0.6), (0.4, 0.58), (-0.33, -0.2), (0.45, -0.18)):
        p.append(sphere(0.014, loc=(0.1 + x, yf - 0.012, z), segs=6, rings=4, color="glow_star"))
    # two white-gold clasps across the fore-edge
    for z in (0.45, -0.45):
        p.append(ribbon([(0.38, yb + 0.012, z), (x1 + 0.02, yb * 0.7, z), (x1 + 0.05, 0, z),
                         (x1 + 0.02, yf * 0.7, z), (0.42, yf - 0.02, z)], w=0.1, t=0.018, wdir=(0, 0, 1),
                        color="csj_whitegold", smooth_n=3, hard=True))
        p.append(cabochon(0.035, 0.03, loc=(0.42, yf - 0.025, z), rot=(90, 0, 0), color="diamond"))
    # star studs on the spine between the bands
    for i in range(4):
        z = -H / 2 + H * (i + 1.5) / 6
        p.append(slab(star_pts(4, 0.04, 0.015), 0.012, rot=(0, -90, 0), loc=(info["x0"] - 0.006, 0, z),
                      color="csj_whitegold", name="spinestar"))
    export_ex(p, "The_Firmament_Codex", CAT, origin=(0, 0, 0), roblox=TOME_NOTE, view=TOME_VIEW,
              notes="Celestial. Night-blue enamel codex framed in white gold: armillary rings round a glowing "
                    "eight-point star, a starlit constellation, white-gold clasps and corners; the page block "
                    "itself glows white-gold (_Glow mesh).")


BUILDERS = [
    ("Broom_Handle_Staff", broom_handle_staff),
    ("Paper_Lantern", paper_lantern),
    ("Office_Ledger", office_ledger),
    ("Moth_Light_Lantern", moth_light_lantern),
    ("Driftwood_Staff", driftwood_staff),
    ("Signal_Tome", signal_tome),
    ("Hales_Field_Notes", hales_field_notes),
    ("Aurora_Staff", aurora_staff),
    ("Sphinx_Riddle_Tome", sphinx_riddle_tome),
    ("Lantern_of_Kindle_replica", lantern_of_kindle),
    ("The_Firmament_Codex", firmament_codex),
]

K.run_batch(BUILDERS)
