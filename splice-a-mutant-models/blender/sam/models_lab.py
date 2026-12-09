"""Lab machines and furniture inside each player's lab.

Parts meant for scripting are split into their own MeshPart via groups:
    <Model>_Screen     flat screen, put a SurfaceGui on its front side
    <Model>_Nameplate  flat plate, SurfaceGui on its front side
    <Model>_Button     the thing to press (ClickDetector / ProximityPrompt)
    <Model>_Pad        step-on pad (Touched)
    <Model>_Liquid     liquid you may scale to show a fill level
"""
import math
from mathutils import Vector, Matrix
from .core import model, align, catmull, bezier, rounded_rect_poly, star_poly, circle_poly

CAT = "Lab"

# local XY polygon -> world YZ plane, extruded along world X
YZ_PLANE = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))


def gear_poly(r_out, r_in, teeth):
    pts = []
    w = 2 * math.pi / teeth
    for i in range(teeth):
        a0 = i * w
        for frac, r in ((0.0, r_in), (0.12, r_out), (0.42, r_out), (0.54, r_in)):
            a = a0 + frac * w
            pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


def drop_poly(r, tip=1.9, n=20):
    phi0 = math.asin(1.0 / tip)
    a_start = math.pi - phi0
    a_end = 2 * math.pi + phi0
    pts = [(0.0, tip * r)]
    for i in range(n + 1):
        a = a_start + (a_end - a_start) * i / n
        pts.append((math.cos(a) * r, math.sin(a) * r))
    return pts


def helix(m, cx, cy, z0, z1, r, turns, colors=("Pink", "Blue"), tube_r=0.17, rung="Cream", rungs=8):
    n = max(12, int(turns * 20))
    for k, col in enumerate(colors):
        ph = math.pi * k
        pts = [(cx + r * math.cos(2 * math.pi * turns * i / n + ph),
                cy + r * math.sin(2 * math.pi * turns * i / n + ph),
                z0 + (z1 - z0) * i / n) for i in range(n + 1)]
        m.tube(pts, tube_r, col, sides=8)
        m.sphere(pts[0], tube_r * 1.25, col, segs=12, rings=8)
        m.sphere(pts[-1], tube_r * 1.25, col, segs=12, rings=8)
    for j in range(rungs):
        t = (j + 0.5) / rungs
        a = 2 * math.pi * turns * t
        z = z0 + (z1 - z0) * t
        p1 = (cx + r * math.cos(a), cy + r * math.sin(a), z)
        p2 = (cx - r * math.cos(a), cy - r * math.sin(a), z)
        m.tube([p1, p2], tube_r * 0.55, rung, sides=8)


def flask(m, loc, r, h, glass="GlassTint", liquid="Pink", fill=0.45, neck=0.35, liquid_cls="paint"):
    """Round-bottom flask. loc = base centre."""
    x, y, z = loc
    prof = [(0.0, 0.0), (r * 0.55, 0.02), (r * 0.95, r * 0.45), (r, r * 0.9), (r * 0.8, r * 1.5),
            (neck * r, r * 1.85), (neck * r, h), (neck * r * 1.25, h + 0.05)]
    m.lathe(prof, glass, loc=(x, y, z), segs=20, cls="glass", alpha=0.35, cap_top=False)
    lz = r * 1.9 * fill
    lr = [(0.0, 0.04), (r * 0.5, 0.06), (r * 0.88, r * 0.45), (r * 0.92, min(lz, r * 0.9)), (0.0, min(lz, r * 0.9) + 0.01)]
    m.lathe(lr, liquid, loc=(x, y, z), segs=20, cls=liquid_cls)


def erlenmeyer(m, loc, r, h, liquid="Cyan", glass="GlassTint", liquid_cls="paint"):
    x, y, z = loc
    prof = [(0.0, 0.0), (r, 0.0), (r * 1.02, 0.08), (r * 0.42, h * 0.72), (r * 0.36, h * 0.78), (r * 0.36, h),
            (r * 0.45, h + 0.05)]
    m.lathe(prof, glass, loc=(x, y, z), segs=20, cls="glass", alpha=0.35, cap_top=False)
    m.lathe([(0.0, 0.04), (r * 0.94, 0.04), (r * 0.7, h * 0.3), (0.0, h * 0.3)], liquid, loc=(x, y, z), segs=20,
            cls=liquid_cls, smooth=False)


# --------------------------------------------------------------------------
@model("Lab_Tank", CAT, "Glass mutant tank - holds one mutant that produces Biomass. "
       "Mutant floor is at z=1.07 (top of the inner disc). Glass is a separate Glass part; "
       "the neon pipe/gauge/top light can pulse when Biomass is produced.")
def lab_tank(m):
    # base plinth
    m.cyl((0, 0, 0), 3.05, 0.95, "LabWhite", bevel=0.28, segs=32)
    m.torus((0, 0, 0.48), 3.08, 0.17, "LabTeal", segs=40, rsegs=10)
    m.cyl((0, 0, 0.95), 2.7, 0.12, "LabTealLight", segs=32)
    # glass
    m.cyl((0, 0, 1.0), 2.72, 5.0, "GlassTint", segs=32, cls="glass", alpha=0.3)
    # top cap + dome
    m.cyl((0, 0, 5.95), 3.05, 0.8, "LabWhite", bevel=0.28, segs=32)
    m.torus((0, 0, 6.35), 3.08, 0.17, "LabTeal", segs=40, rsegs=10)
    m.lathe([(2.1, 6.7), (2.0, 7.05), (1.6, 7.45), (0.9, 7.72), (0.0, 7.82)], "LabTeal", segs=32)
    m.cyl((0, 0, 7.75), 0.18, 0.4, "Steel", segs=12)
    m.sphere((0, 0, 8.32), 0.36, "Biomass", cls="neon")
    # corner posts
    for a in (45, 135, 225, 315):
        x, y = math.cos(math.radians(a)) * 2.86, math.sin(math.radians(a)) * 2.86
        m.cyl((x, y, 0.9), 0.17, 5.2, "Steel", segs=12)
    # biomass gauge on the front of the base
    m.box((0, -2.98, 0.48), (1.6, 0.36, 0.62), "Charcoal", bevel=0.1)
    m.box((-0.2, -3.17, 0.48), (1.0, 0.05, 0.3), "Biomass", bevel=0.02, cls="neon")
    # feed pipe at the back
    pts = catmull([(0.0, 2.6, 6.2), (0.0, 3.4, 6.0), (0.0, 3.55, 4.5), (0.0, 3.4, 1.0), (0.0, 2.9, 0.6)], 6)
    m.tube(pts, 0.26, "Biomass", sides=12, cls="neon")
    for z in (5.1, 2.0):
        m.torus((0, 3.52, z), 0.33, 0.1, "Steel", segs=16, rsegs=8)


@model("Lab_TankSlot_Locked", CAT, "Empty / locked tank slot (same footprint as Lab_Tank). Swap for a Lab_Tank "
       "when bought. The padlock is its own part (Lab_TankSlot_Locked_Lock) so it can bob/spin; "
       "add a ProximityPrompt for 'Buy tank slot'.")
def lab_tank_slot_locked(m):
    m.cyl((0, 0, 0), 3.05, 0.5, "LabWhite", bevel=0.2, segs=32)
    m.torus((0, 0, 0.26), 3.08, 0.15, "LabTeal", segs=40, rsegs=10)
    m.cyl((0, 0, 0.5), 2.65, 0.08, "LabTealLight", segs=32)
    # dashed "ghost tank" ring of posts
    for i in range(12):
        a = 2 * math.pi * i / 12
        m.box((math.cos(a) * 2.35, math.sin(a) * 2.35, 0.62), (0.55, 0.32, 0.16), "LabTeal", bevel=0.07,
              rot=(0, 0, math.degrees(a) + 90))
    # small stand for the lock
    m.cyl((0, 0, 0.55), 0.9, 0.55, "LabTeal", bevel=0.15, segs=24)
    # padlock
    m.set_group("Lab_TankSlot_Locked_Lock")
    zc = 2.35
    m.extrude(rounded_rect_poly(2.1, 1.75, 0.45), 1.0, "Gold", loc=(0, 0, zc), rot=(90, 0, 0), bevel=0.14, bseg=2)
    m.box((0, 0, zc - 0.62), (2.15, 1.05, 0.22), "GoldDark", bevel=0.1)
    R = 0.62
    zt = zc + 0.85
    pts = [(R, 0, zt - 0.2)] + [(R * math.cos(math.pi * i / 16), 0, zt + 0.25 + R * math.sin(math.pi * i / 16))
                                for i in range(17)] + [(-R, 0, zt - 0.2)]
    m.tube(pts, 0.2, "Steel", sides=12)
    # keyhole
    m.cyl((0, -0.5, zc + 0.1), 0.2, 0.1, "Charcoal", rot=(90, 0, 0), segs=16)
    m.box((0, -0.53, zc - 0.17), (0.17, 0.06, 0.4), "Charcoal", bevel=0.03)
    m.set_group(m.name)
    # green "+" badge lying on the pad in front of the lock
    m.cyl((0, -1.75, 0.5), 0.6, 0.2, "LabWhite", bevel=0.06, segs=24)
    m.box((0, -1.75, 0.72), (0.78, 0.24, 0.12), "Green", bevel=0.05)
    m.box((0, -1.75, 0.72), (0.24, 0.78, 0.12), "Green", bevel=0.05)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.65))


@model("Lab_Splicer", CAT, "The Splicer, about 12.2 wide x 6.7 deep x 8.9 tall (built at the lab's LAB_SCALE 0.75 "
       "so it fits a Plot_Lab Splicer pad). Parent mutants stand in the two pods (floors: left (-3.9,0,1.43) pink, "
       "right (3.9,0,1.43) blue); the child appears in the centre chamber (floor (0,0.45,1.58)). "
       "Lab_Splicer_Screen = flat timer screen high on the front (SurfaceGui on its front side). "
       "Lab_Splicer_Button = the big red button on the console (ClickDetector / ProximityPrompt). "
       "Lab_Splicer_Helix = DNA helix + star on top (spin it while a splice is running).")
def lab_splicer(m):
    # platform
    m.extrude(rounded_rect_poly(16.0, 8.6, 1.6), 0.8, "LabWhite", loc=(0, -0.4, 0.4), bevel=0.22, bseg=2)
    m.extrude(rounded_rect_poly(16.2, 8.8, 1.7), 0.22, "LabTeal", loc=(0, -0.4, 0.42), bevel=0.06)
    for x in (-6.4, -3.2, 3.2, 6.4):
        m.sphere((x, -4.72, 0.42), 0.16, "ScreenGlow", cls="neon", segs=10, rings=6)

    # ---- parent pods
    for side, acc, accd in ((-1, "Pink", "HotPink"), (1, "Blue", "BlueDark")):
        cx = 5.2 * side
        m.cyl((cx, 0, 0.8), 2.25, 1.05, "LabWhite", bevel=0.25, segs=32)
        m.torus((cx, 0, 1.33), 2.27, 0.17, acc, segs=32, rsegs=6)
        m.cyl((cx, 0, 1.82), 1.95, 0.08, "LabTealLight", segs=32)
        m.lathe([(1.98, 1.85), (1.98, 4.6), (1.8, 5.3), (1.3, 5.85), (0.0, 6.08)], "GlassTint",
                loc=(cx, 0, 0), segs=32, cls="glass", alpha=0.28, cap_bottom=False)
        m.torus((cx, 0, 1.92), 2.02, 0.12, accd, segs=32, rsegs=6)
        # nozzle on top of the dome
        m.cyl((cx, 0, 5.85), 0.5, 0.55, acc, bevel=0.12, segs=20)
        m.torus((cx, 0, 6.3), 0.5, 0.13, "Steel", segs=16, rsegs=6)
        # big pipe arching into the centre chamber
        pts = catmull([(cx, 0, 6.3), (cx, 0.1, 7.6), (cx * 0.72, 0.4, 8.4), (cx * 0.45, 0.55, 7.6),
                       (side * 2.6, 0.6, 7.0)], 5)
        m.tube(pts, 0.36, acc, sides=12)
        for t in (3, 13):
            p = Vector(pts[t]); d = (Vector(pts[t + 1]) - Vector(pts[t - 1])).normalized()
            m.torus(p, 0.42, 0.11, "Steel", rot=align(d), segs=14, rsegs=6)
        # little light on the pedestal front
        m.sphere((cx, -2.22, 1.05), 0.2, acc, segs=10, rings=6)

    # ---- centre chamber
    cy = 0.6
    m.cyl((0, cy, 0.8), 2.8, 1.25, "LabWhite", bevel=0.28, segs=32)
    m.torus((0, cy, 1.43), 2.82, 0.18, "LabTeal", segs=32, rsegs=6)
    m.cyl((0, cy, 2.04), 2.48, 0.08, "LabTealLight", segs=32)
    m.cyl((0, cy, 2.05), 2.5, 4.45, "GlassTint", segs=32, cls="glass", alpha=0.28, cap=False)
    m.cyl((0, cy, 6.4), 2.85, 0.95, "LabWhite", bevel=0.3, segs=32)
    m.torus((0, cy, 6.87), 2.87, 0.18, "LabTeal", segs=32, rsegs=6)
    m.lathe([(2.2, 7.3), (2.05, 7.65), (1.4, 8.05), (0.0, 8.2)], "LabTeal", loc=(0, cy, 0), segs=32)
    # glass posts
    for a in (60, 120, 240, 300):
        m.cyl((math.cos(math.radians(a)) * 2.62, cy + math.sin(math.radians(a)) * 2.62, 2.0), 0.16, 4.5,
              "Steel", segs=12)
    # DNA helix tower on top
    m.cyl((0, cy, 8.05), 0.55, 0.3, "Steel", segs=20)
    m.set_group("Lab_Splicer_Helix")
    helix(m, 0, cy, 8.35, 10.6, 0.72, 1.25, rungs=7)
    m.star((0, cy, 11.25), 0.62, 0.3, "Gold", rot=(90, 0, 0), bevel=0.06)
    m.set_group(m.name)
    # screen frame + screen
    m.box((0, cy - 2.72, 6.87), (3.9, 0.6, 1.75), "LabTealDark", bevel=0.22)
    m.set_group("Lab_Splicer_Screen")
    m.box((0, cy - 3.08, 6.87), (3.3, 0.12, 1.25), "Screen", bevel=0.02, sharp=30)
    m.set_group(m.name)

    # ---- console with the big button
    prof = [(-1.05, 0.0), (1.05, 0.0), (1.05, 2.05), (-1.05, 1.55)]
    m.extrude(prof, 4.6, "LabTeal", loc=(0, -3.35, 0.8), rot=YZ_PLANE, bevel=0.18, bseg=2)
    m.box((0, -4.38, 1.4), (3.6, 0.1, 0.32), "Hazard", bevel=0.05)
    nrm = Vector((0, -0.5, 2.1)).normalized()
    top = Vector((0, -3.35, 0.8 + 1.8))
    m.cyl(top - nrm * 0.05, 1.05, 0.22, "Hazard", rot=align(nrm), bevel=0.08, segs=32)
    for dx in (-1.75, 1.75):
        m.sphere(top + Vector((dx, 0, 0.0)) + nrm * 0.02, 0.2, "ScreenGlow", cls="neon", segs=10, rings=6)
    m.set_group("Lab_Splicer_Button")
    m.cyl(top + nrm * 0.15, 0.82, 0.28, "Red", rot=align(nrm), bevel=0.08, segs=32)
    m.lathe([(0.78, 0.0), (0.74, 0.12), (0.55, 0.26), (0.0, 0.32)], "Red", loc=top + nrm * 0.43,
            rot=align(nrm), segs=32)
    m.sphere(top + nrm * 0.68 + Vector((-0.22, 0.05, 0.12)), (0.2, 0.12, 0.08), "Pink", rot=align(nrm),
             segs=12, rings=8)
    m.set_group(m.name)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.45))
    m.meta["bake_scale"] = 0.75      # = models_building.LAB_SCALE: fits the Plot_Lab Splicer pads


@model("Lab_Dissolver", CAT, "Dissolver: drop a spare mutant into the funnel, DNA Shards come out of the chute "
       "into the tray on the right. Lab_Dissolver_Liquid is the bubbling goo behind the window.")
def lab_dissolver(m):
    m.extrude(rounded_rect_poly(6.6, 4.6, 1.1), 0.6, "LabWhite", loc=(0.5, 0, 0.3), bevel=0.18, bseg=2)
    # vat body
    m.cyl((0, 0, 0.6), 2.0, 3.3, "LabTeal", bevel=0.25, segs=32)
    m.torus((0, 0, 1.0), 2.02, 0.16, "LabWhite", segs=40, rsegs=8)
    m.torus((0, 0, 3.5), 2.02, 0.16, "LabWhite", segs=40, rsegs=8)
    # porthole window
    m.torus((0, -1.95, 2.25), 0.95, 0.2, "Steel", rot=(90, 0, 0), segs=32, rsegs=10)
    m.cyl((0, -1.92, 2.25), 0.85, 0.12, "GlassTint", rot=(90, 0, 0), segs=28, cls="glass", alpha=0.35)
    m.set_group("Lab_Dissolver_Liquid")
    m.cyl((0, -1.72, 2.25), 0.82, 0.1, "Biomass", rot=(90, 0, 0), segs=28, cls="neon")
    m.set_group(m.name)
    for (bx, bz, br) in ((-0.35, 2.0, 0.17), (0.25, 2.45, 0.12), (0.05, 1.85, 0.09), (0.4, 1.95, 0.08)):
        m.sphere((bx, -1.98, bz), br, "SlimeMintLight", segs=12, rings=8)
    for a in range(0, 360, 45):
        r = math.radians(a)
        m.sphere((math.cos(r) * 0.95, -2.12, 2.25 + math.sin(r) * 0.95), 0.08, "SteelDark", segs=8, rings=6)
    # neck + funnel hopper
    m.cyl((0, 0, 3.85), 1.1, 0.5, "Steel", bevel=0.1, segs=28)
    m.lathe([(0.95, 4.3), (2.35, 5.75), (2.55, 5.85), (2.45, 6.02), (2.2, 5.92), (0.8, 4.5), (0.0, 4.5)],
            "LabWhite", segs=36)
    m.torus((0, 0, 5.93), 2.42, 0.16, "Hazard", segs=40, rsegs=10)
    m.cyl((0, 0, 4.48), 0.85, 0.06, "Biomass", segs=24, cls="neon")
    # chute down to the tray (right side)
    d = Vector((1, 0, -0.62)).normalized()
    m.box((2.45, -0.3, 1.75), (1.7, 1.2, 0.22), "Steel", rot=(0, 32, 0), bevel=0.06)
    m.box((2.45, -0.88, 1.95), (1.7, 0.14, 0.5), "LabTeal", rot=(0, 32, 0), bevel=0.05)
    m.box((2.45, 0.28, 1.95), (1.7, 0.14, 0.5), "LabTeal", rot=(0, 32, 0), bevel=0.05)
    m.box((1.75, -0.3, 2.3), (0.6, 1.4, 0.9), "LabTealDark", bevel=0.14)
    # tray with DNA shards
    m.extrude(rounded_rect_poly(2.3, 2.0, 0.45), 0.5, "LabTealDark", loc=(3.4, -0.3, 0.85), bevel=0.1)
    m.extrude(rounded_rect_poly(1.95, 1.65, 0.35), 0.1, "LabTealLight", loc=(3.4, -0.3, 1.08))
    for (sx, sy, h, tilt, col) in ((3.1, -0.5, 0.9, (12, -8, 0), "DNA"), (3.6, -0.1, 0.75, (-10, 14, 30), "DNAPink"),
                                   (3.75, -0.7, 0.6, (14, 10, 60), "DNA"), (3.0, 0.15, 0.55, (-14, -10, 10), "DNAPink")):
        m.crystal((sx, sy, 1.05), 0.2, h, col, rot=tilt)
    # gear on the left side
    m.extrude(gear_poly(0.95, 0.75, 10), 0.3, "Hazard", loc=(-2.08, 0, 2.3), rot=(0, 90, 0), bevel=0.05)
    m.cyl((-2.2, 0, 2.3), 0.35, 0.3, "Steel", rot=(0, -90, 0), bevel=0.06, segs=16)
    # status lights
    for i, col in enumerate(("Biomass", "Hazard")):
        m.sphere((-0.7 + i * 1.4, -1.6, 3.85), 0.2, col, cls="neon", segs=12, rings=8)
    m.meta["render"] = dict(view=(0.6, -1.0, 0.55))


@model("Lab_ShardCrafter", CAT, "Shard Crafter workbench: shards go in the tray (left), the alembic bubbles, "
       "a Catalyst / Rainbow Serum pops out on the output pedestal (right, top at z~4.35). "
       "Lab_ShardCrafter_Button = craft button.")
def lab_shard_crafter(m):
    # cabinets + top
    for x in (-2.35, 2.35):
        m.box((x, 0, 1.45), (2.1, 2.9, 2.9), "LabTeal", bevel=0.2)
        m.box((x, -1.47, 1.95), (1.7, 0.1, 0.9), "LabTealLight", bevel=0.06)
        m.box((x, -1.47, 0.85), (1.7, 0.1, 0.9), "LabTealLight", bevel=0.06)
        for z in (1.95, 0.85):
            m.box((x, -1.58, z), (0.7, 0.14, 0.16), "Steel", bevel=0.05)
    m.box((0, 0, 2.6), (2.7, 2.6, 0.2), "LabTealDark", bevel=0.05)
    m.box((0, 0, 3.1), (7.2, 3.3, 0.4), "LabWhite", bevel=0.15)
    # back board with sign
    m.box((0, 1.45, 5.35), (7.0, 0.35, 4.1), "LabWhite", bevel=0.18)
    m.extrude(rounded_rect_poly(4.2, 1.25, 0.6), 0.24, "Purple", loc=(0, 1.2, 6.65), rot=(90, 0, 0), bevel=0.07)
    m.text("CRAFT", (0, 1.02, 6.65), 0.95, 0.26, "EyeWhite", bevel=0.02)
    for x in (-2.85, 2.85):
        m.star((x, 1.22, 6.65), 0.45, 0.2, "Gold", rot=(90, 0, 0), bevel=0.04)
    # shard input tray (left)
    m.extrude(rounded_rect_poly(1.8, 1.5, 0.4), 0.3, "LabTealDark", loc=(-2.4, -0.4, 3.45), bevel=0.08)
    for (sx, sy, h, tilt, col) in ((-2.7, -0.5, 0.8, (10, -10, 0), "DNA"), (-2.2, -0.2, 0.65, (-12, 12, 20), "DNAPink"),
                                   (-2.35, -0.75, 0.5, (14, 8, 40), "DNA")):
        m.crystal((sx, sy, 3.55), 0.18, h, col, rot=tilt)
    # alembic: burner + flask + condenser tube
    m.cyl((-0.3, -0.1, 3.3), 0.55, 0.35, "Steel", bevel=0.08, segs=20)
    m.cone((-0.3, -0.1, 3.65), 0.25, 0.45, "Orange", cls="neon", segs=12)
    for a in (0, 120, 240):
        r = math.radians(a)
        m.cyl((-0.3 + math.cos(r) * 0.75, -0.1 + math.sin(r) * 0.75, 3.3), 0.07, 0.95, "SteelDark", segs=8)
    m.torus((-0.3, -0.1, 4.25), 0.75, 0.08, "SteelDark", segs=24, rsegs=6)
    flask(m, (-0.3, -0.1, 4.15), 0.8, 1.85, liquid="Magenta", fill=0.5)
    pts = catmull([(-0.3, -0.1, 5.95), (0.15, -0.15, 6.15), (1.1, -0.25, 5.75), (1.95, -0.3, 4.95)], 6)
    m.tube(pts, 0.13, "GlassTint", sides=10, cls="glass", alpha=0.35)
    # output pedestal (right)
    m.cyl((2.4, -0.3, 3.3), 0.85, 0.35, "LabTealDark", bevel=0.1, segs=24)
    m.cyl((2.4, -0.3, 3.65), 0.6, 0.6, "LabWhite", bevel=0.12, segs=24)
    m.torus((2.4, -0.3, 4.25), 0.62, 0.1, "Gold", segs=24, rsegs=8)
    # sample catalyst vial on the pedestal
    m.lathe([(0.0, 0.0), (0.3, 0.0), (0.33, 0.1), (0.33, 0.75), (0.16, 0.95), (0.16, 1.15), (0.2, 1.2)],
            "GlassTint", loc=(2.4, -0.3, 4.3), segs=16, cls="glass", alpha=0.35, cap_top=False)
    m.lathe([(0.0, 0.05), (0.27, 0.05), (0.28, 0.55), (0.0, 0.55)], "Magenta", loc=(2.4, -0.3, 4.3), segs=16,
            cls="neon", smooth=False)
    m.cyl((2.4, -0.3, 5.35), 0.19, 0.25, "Wood", bevel=0.05, segs=12)
    # craft button on the bench front
    m.set_group("Lab_ShardCrafter_Button")
    m.cyl((0.9, -1.15, 3.3), 0.42, 0.2, "Green", bevel=0.07, segs=24)
    m.set_group(m.name)
    m.cyl((0.9, -1.15, 3.26), 0.55, 0.08, "Hazard", segs=24)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.5))


@model("Lab_DexTerminal", CAT, "Dex (collection) computer kiosk. Lab_DexTerminal_Screen is the big flat screen "
       "(SurfaceGui on its front side, ~4.4 x 3 studs). The keyboard shelf is decorative.")
def lab_dex_terminal(m):
    # foot + column
    m.extrude(rounded_rect_poly(4.2, 2.6, 0.9), 0.45, "LabTealDark", loc=(0, 0.2, 0.22), bevel=0.14, bseg=2)
    m.box((0, 0.35, 1.7), (1.6, 1.0, 2.7), "LabWhite", bevel=0.25)
    m.box((0, -0.17, 1.7), (0.9, 0.1, 1.9), "LabTeal", bevel=0.05)
    # keyboard shelf
    m.box((0, -0.65, 2.95), (3.6, 1.5, 0.3), "LabTeal", rot=(-12, 0, 0), bevel=0.12)
    for i in range(5):
        for j in range(2):
            m.box((-1.2 + i * 0.6, -0.95 + j * 0.5, 3.18 + j * 0.1), (0.44, 0.36, 0.14), "LabWhite",
                  rot=(-12, 0, 0), bevel=0.05, bseg=1)
    # screen housing
    m.extrude(rounded_rect_poly(5.4, 4.0, 0.7), 0.9, "LabWhite", loc=(0, 0.5, 5.2), rot=(90, 0, 0), bevel=0.22,
              bseg=2)
    m.extrude(rounded_rect_poly(5.6, 4.2, 0.75), 0.4, "LabTeal", loc=(0, 0.75, 5.2), rot=(90, 0, 0), bevel=0.1)
    m.set_group("Lab_DexTerminal_Screen")
    m.box((0, 0.0, 5.2), (4.4, 0.12, 3.0), "Screen", bevel=0.03, sharp=30)
    m.set_group(m.name)
    # crest on top with "DEX"
    m.extrude(rounded_rect_poly(2.9, 1.2, 0.55), 0.5, "Purple", loc=(0, 0.5, 7.55), rot=(90, 0, 0), bevel=0.14)
    m.text("DEX", (0, 0.2, 7.55), 0.85, 0.22, "EyeWhite", bevel=0.02)
    # mascot blob peeking over the top-right corner
    bx, by, bz = 2.1, 0.55, 7.15
    m.lathe([(0.0, 0.0), (0.7, 0.0), (0.78, 0.2), (0.74, 0.55), (0.55, 0.85), (0.25, 1.02), (0.0, 1.06)],
            "SlimeMint", loc=(bx, by, bz), segs=24)
    m.eye((bx - 0.2, by - 0.58, bz + 0.55), 0.17)
    m.eye((bx + 0.2, by - 0.58, bz + 0.55), 0.17)
    m.tube([(bx - 0.12, by - 0.7, bz + 0.3), (bx, by - 0.74, bz + 0.25), (bx + 0.12, by - 0.7, bz + 0.3)], 0.035,
           "Mouth", sides=6)
    # side DNA strip lights
    for x in (-2.85, 2.85):
        for k in range(3):
            m.sphere((x, 0.5, 4.4 + k * 0.8), 0.14, ("DNA", "DNAPink", "DNA")[k], cls="paint", segs=10, rings=6)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.35))


@model("Lab_Pedestal", CAT, "Show-off pedestal for the player's best mutant (top surface ~5 studs wide at z=3.12). "
       "Lab_Pedestal_Nameplate = flat plate on the front (SurfaceGui on its front side for the owner / mutant name).")
def lab_pedestal(m):
    m.cyl((0, 0, 0), 3.1, 0.5, "LabWhite", bevel=0.18, segs=40)
    m.torus((0, 0, 0.5), 2.62, 0.13, "Gold", segs=40, rsegs=8)
    m.lathe([(2.65, 0.45), (2.3, 0.62), (2.05, 0.9), (1.95, 1.3), (1.95, 2.0), (2.1, 2.35), (2.45, 2.55)],
            "LabWhite", segs=40, cap_bottom=False, cap_top=False)
    m.cyl((0, 0, 2.5), 2.75, 0.5, "LabWhite", bevel=0.18, segs=40)
    m.torus((0, 0, 2.5), 2.62, 0.12, "Gold", segs=40, rsegs=8)
    m.cyl((0, 0, 2.98), 2.45, 0.14, "Velvet", bevel=0.05, segs=40)
    m.torus((0, 0, 3.07), 2.45, 0.09, "Gold", segs=40, rsegs=6)
    # stars around the column (sides + back)
    for a in (0, 90, 180):
        r = math.radians(a)
        d = Vector((math.cos(r), math.sin(r), 0))
        m.star(d * 1.97 + Vector((0, 0, 1.6)), 0.45, 0.2, "Gold", rot=align(d), bevel=0.04)
    # nameplate on the front
    m.box((0, -1.88, 1.6), (2.7, 0.3, 1.0), "GoldDark", bevel=0.12)
    m.set_group("Lab_Pedestal_Nameplate")
    m.box((0, -2.06, 1.6), (2.4, 0.1, 0.74), "Cream", bevel=0.03, sharp=30)
    m.set_group(m.name)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.45))


@model("Lab_PrestigePortal", CAT, "Prestige portal (reset tanks, keep Dex, +25% forever). The inner disc "
       "(Lab_PrestigePortal_Portal, Neon) can spin / be semi-transparent; walk-through Touched trigger.")
def lab_prestige_portal(m):
    # stepped base
    m.cyl((0, 0, 0), 4.4, 0.45, "LabWhite", bevel=0.15, segs=40)
    m.cyl((0, 0, 0.45), 3.8, 0.45, "Violet", bevel=0.15, segs=40)
    m.cyl((0, 0, 0.9), 3.2, 0.4, "LabWhite", bevel=0.15, segs=40)
    m.torus((0, 0, 0.45), 4.38, 0.1, "Gold", segs=48, rsegs=6)
    # pillars
    for x in (-3.55, 3.55):
        m.box((x, 0, 2.2), (1.1, 1.3, 2.6), "Violet", bevel=0.25)
        m.sphere((x, 0, 3.75), 0.55, "Gold", segs=20, rings=12)
    # ring
    zc = 4.55
    m.torus((0, 0, zc), 3.1, 0.5, "Purple", rot=(90, 0, 0), segs=48, rsegs=14)
    m.torus((0, -0.05, zc), 2.62, 0.14, "Gold", rot=(90, 0, 0), segs=48, rsegs=8)
    for i in range(8):
        a = 2 * math.pi * i / 8 + math.pi / 8
        m.sphere((math.cos(a) * 3.1, -0.42, zc + math.sin(a) * 3.1), 0.2, "GoldLight", segs=12, rings=8)
    m.set_group("Lab_PrestigePortal_Portal")
    m.cyl((0, 0.08, zc), 2.55, 0.12, "Violet", rot=(90, 0, 0), segs=40, cls="neon")
    m.set_group(m.name)
    # swirl on the disc
    pts = [(math.cos(t * 0.5) * 0.15 * t, -0.05, zc + math.sin(t * 0.5) * 0.15 * t) for t in [i * 0.5 for i in range(30)]]
    m.tube(pts, [0.06 + 0.004 * i for i in range(30)], "Magenta", sides=8, cls="neon")
    # star on top + floating stars
    m.star((0, 0, zc + 3.95), 0.95, 0.4, "Gold", rot=(90, 0, 0), bevel=0.08, bseg=2)
    for (x, z, s) in ((-4.3, 6.3, 0.4), (4.4, 6.0, 0.48), (-4.6, 2.0, 0.3), (4.7, 1.6, 0.34)):
        m.star((x, 0, z), s, 0.16, "Star", rot=(90, 0, 12 * x), bevel=0.03)
    # front step
    m.box((0, -3.9, 0.22), (3.2, 1.3, 0.44), "LabWhite", bevel=0.12)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.35))


@model("Lab_BiomassCollector", CAT, "Biomass silo + collect pad. Lab_BiomassCollector_Liquid (Neon) can be "
       "scaled in Y (Roblox up) to show how full it is. Lab_BiomassCollector_Pad = step-on collect pad "
       "(Touched). Pipes at the back are the Auto-Collect look.")
def lab_biomass_collector(m):
    # silo
    m.cyl((0, 0.6, 0), 2.25, 0.85, "LabWhite", bevel=0.25, segs=32)
    m.torus((0, 0.6, 0.43), 2.27, 0.15, "LabTeal", segs=40, rsegs=8)
    m.lathe([(1.95, 0.85), (1.95, 4.6), (1.85, 4.85)], "GlassTint", loc=(0, 0.6, 0), segs=32, cls="glass",
            alpha=0.3, cap_bottom=False, cap_top=False)
    m.set_group("Lab_BiomassCollector_Liquid")
    m.cyl((0, 0.6, 0.85), 1.82, 2.4, "Biomass", segs=28, cls="neon")
    m.set_group(m.name)
    for (bx, by, bz, br) in ((-0.8, -0.95, 1.6, 0.2), (0.6, -1.05, 2.3, 0.16), (0.1, -1.15, 1.2, 0.12)):
        m.sphere((bx, by + 0.6 - 0.6, bz), br, "SlimeMintLight", segs=12, rings=8)
    # level ticks
    for k in range(4):
        m.box((1.4, -0.75, 1.35 + k * 0.8), (0.5, 0.08, 0.1), "EyeWhite", rot=(0, 0, 35), bevel=0.03)
    # posts + lid
    for a in (30, 150, 270):
        r = math.radians(a)
        m.cyl((math.cos(r) * 2.05, 0.6 + math.sin(r) * 2.05, 0.8), 0.16, 4.1, "Steel", segs=10)
    m.cyl((0, 0.6, 4.75), 2.25, 0.6, "LabWhite", bevel=0.22, segs=32)
    m.torus((0, 0.6, 5.05), 2.27, 0.15, "LabTeal", segs=40, rsegs=8)
    m.lathe([(1.6, 5.35), (1.3, 5.8), (0.6, 6.05), (0.0, 6.1)], "LabTeal", segs=32, loc=(0, 0.6, 0))
    m.cyl((0, 0.6, 6.0), 0.45, 0.5, "Steel", bevel=0.08, segs=16)
    # auto-collect pipes running to the back
    for side in (-1, 1):
        pts = catmull([(0.25 * side, 0.6, 6.45), (0.3 * side, 0.9, 7.1), (1.2 * side, 2.6, 6.6),
                       (1.6 * side, 3.4, 4.0), (1.6 * side, 3.4, 0.3)], 6)
        m.tube(pts, 0.24, "LabTealDark", sides=12)
        m.cyl((1.6 * side, 3.4, 0.0), 0.5, 0.35, "Steel", bevel=0.1, segs=16)
    # collect pad in front
    m.cyl((0, -2.7, 0), 1.55, 0.25, "LabWhite", bevel=0.08, segs=32)
    m.torus((0, -2.7, 0.24), 1.35, 0.09, "Biomass", segs=36, rsegs=8, cls="neon")
    m.set_group("Lab_BiomassCollector_Pad")
    m.cyl((0, -2.7, 0.22), 1.15, 0.12, "LabTeal", bevel=0.04, segs=32)
    m.set_group(m.name)
    # arrow on the pad pointing at the silo
    m.extrude([(0, 0.55), (-0.5, 0.0), (-0.2, 0.0), (-0.2, -0.5), (0.2, -0.5), (0.2, 0.0), (0.5, 0.0)], 0.1,
              "EyeWhite", loc=(0, -2.7, 0.38))
    m.meta["render"] = dict(view=(0.6, -1.0, 0.55))


@model("Lab_BeakerTable", CAT, "Decor: small lab table with colourful flasks and a test-tube rack.")
def lab_beaker_table(m):
    m.box((0, 0, 2.5), (4.0, 2.2, 0.32), "LabWhite", bevel=0.12)
    for x in (-1.7, 1.7):
        for y in (-0.8, 0.8):
            m.cyl((x, y, 0), 0.17, 2.36, "LabTeal", segs=12, bevel=0.05)
    m.box((0, 0, 0.8), (3.5, 1.7, 0.16), "LabTealLight", bevel=0.05)
    erlenmeyer(m, (-1.15, 0.05, 2.66), 0.62, 1.4, liquid="Cyan")
    flask(m, (0.15, 0.25, 2.66), 0.52, 1.6, liquid="Pink", fill=0.5)
    # test tube rack
    m.box((1.25, -0.2, 2.95), (1.5, 0.6, 0.18), "Wood", bevel=0.05)
    m.box((1.25, -0.2, 3.45), (1.5, 0.6, 0.14), "Wood", bevel=0.05)
    for x in (0.6, 1.9):
        m.box((x, -0.2, 3.1), (0.14, 0.5, 0.7), "WoodDark", bevel=0.04)
    for i, col in enumerate(("Lime", "Orange", "Purple")):
        x = 0.85 + i * 0.4
        m.lathe([(0.0, 0.0), (0.12, 0.05), (0.14, 0.2), (0.14, 1.15), (0.17, 1.2)], "GlassTint",
                loc=(x, -0.2, 2.75), segs=12, cls="glass", alpha=0.35, cap_top=False)
        m.lathe([(0.0, 0.03), (0.11, 0.07), (0.12, 0.2), (0.12, 0.62), (0.0, 0.62)], col, loc=(x, -0.2, 2.75),
                segs=12)
    # a few spilled shards / book
    m.box((-0.35, -0.65, 2.75), (0.9, 0.6, 0.18), "Red", rot=(0, 0, 12), bevel=0.05)
    m.box((-0.35, -0.65, 2.92), (0.85, 0.55, 0.16), "Blue", rot=(0, 0, 4), bevel=0.05)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.6))


@model("Lab_GooBarrel", CAT, "Decor: cute barrel of glowing green goo with drips and a drop sticker.")
def lab_goo_barrel(m):
    prof = [(1.1, 0.0), (1.22, 0.1), (1.35, 0.5), (1.42, 1.15), (1.35, 1.8), (1.22, 2.25), (1.18, 2.3)]
    m.lathe(prof, "LabTeal", segs=28, cap_top=False)
    m.lathe([(1.18, 2.3), (1.05, 2.3), (1.05, 2.12)], "LabTealDark", segs=28, cap_bottom=False, cap_top=False)
    for z, r in ((0.45, 1.34), (1.82, 1.36)):
        m.torus((0, 0, z), r, 0.1, "Steel", segs=36, rsegs=8)
    m.torus((0, 0, 2.3), 1.17, 0.11, "Steel", segs=36, rsegs=8)
    # goo surface + bubbles
    m.cyl((0, 0, 2.05), 1.1, 0.12, "Biomass", segs=28, cls="neon")
    m.sphere((0.35, 0.2, 2.22), 0.24, "Biomass", cls="neon", segs=14, rings=8)
    m.sphere((-0.4, -0.25, 2.2), 0.16, "Biomass", cls="neon", segs=12, rings=8)
    # drips over the rim
    for (a, length) in ((-70, 0.9), (-115, 0.55), (-30, 0.4), (160, 0.7)):
        r = math.radians(a)
        d = Vector((math.cos(r), math.sin(r), 0))
        top = d * 1.2 + Vector((0, 0, 2.33))
        pts = [top + d * 0.05, top + d * 0.12 + Vector((0, 0, -0.15)), top + d * 0.17 + Vector((0, 0, -length))]
        m.tube(pts, [0.16, 0.13, 0.12], "Biomass", sides=10, cls="neon")
        m.sphere(pts[-1], 0.15, "Biomass", cls="neon", segs=12, rings=8)
    # sticker with a drop icon
    m.cyl((0, -1.38, 1.15), 0.55, 0.08, "EyeWhite", rot=(90, 0, 0), segs=24)
    m.extrude(drop_poly(0.24), 0.06, "Green", loc=(0, -1.44, 1.08), rot=(90, 0, 0))
    m.meta["render"] = dict(view=(0.5, -1.0, 0.7))


@model("Lab_PipeSet", CAT, "Decor: modular pipe run with an elbow, a red valve wheel and a pressure gauge. "
       "Butt several together along walls.")
def lab_pipe_set(m):
    # vertical pipe up from a floor flange, elbow, horizontal run into the wall (+Y)
    m.cyl((-1.6, 0, 0), 0.6, 0.3, "Steel", bevel=0.08, segs=20)
    pts = catmull([(-1.6, 0, 0.2), (-1.6, 0, 4.2), (-1.1, 0, 5.1), (0.2, 0, 5.3), (2.4, 0, 5.3)], 6)
    m.tube(pts, 0.42, "LabTeal", sides=16)
    for z in (1.4, 3.4):
        m.cyl((-1.6, 0, z - 0.12), 0.55, 0.24, "Steel", bevel=0.06, segs=20)
    m.cyl((1.2, 0, 5.3), 0.55, 0.24, "Steel", rot=(0, 90, 0), bevel=0.06, segs=20)
    m.cyl((2.35, 0, 5.3), 0.7, 0.25, "Steel", rot=(0, 90, 0), bevel=0.06, segs=20)
    # valve wheel on the vertical pipe
    c = Vector((-1.6, -0.75, 2.45))
    m.cyl(c + Vector((0, 0.5, 0)), 0.18, 0.5, "Steel", rot=(90, 0, 0), segs=12)
    m.torus(c, 0.62, 0.11, "Red", rot=(90, 0, 0), segs=24, rsegs=8)
    for a in (0, 60, 120):
        r = math.radians(a)
        d = Vector((math.cos(r), 0, math.sin(r))) * 0.6
        m.tube([c - d, c + d], 0.07, "RedDark", sides=8)
    m.sphere(c, 0.16, "RedDark", segs=12, rings=8)
    # gauge on the horizontal run
    g = Vector((0.2, -0.55, 5.9))
    m.cyl(Vector((0.2, 0, 5.6)), 0.12, 0.5, "Steel", segs=10)
    m.cyl(g + Vector((0, 0.15, 0)), 0.48, 0.3, "Steel", rot=(90, 0, 0), bevel=0.06, segs=24)
    m.cyl(g + Vector((0, -0.16, 0)), 0.4, 0.04, "EyeWhite", rot=(90, 0, 0), segs=24)
    m.box(g + Vector((0.08, -0.2, 0.1)), (0.06, 0.03, 0.34), "Red", rot=(0, -35, 0), bevel=0.0)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.35))


@model("Lab_FloorLamp", CAT, "Decor: chunky standing lab lamp. The bulb (Neon) can hold a PointLight.")
def lab_floor_lamp(m):
    m.cyl((0, 0, 0), 1.1, 0.35, "LabTealDark", bevel=0.12, segs=28)
    m.torus((0, 0, 0.35), 0.75, 0.1, "LabTeal", segs=24, rsegs=6)
    m.cyl((0, 0, 0.35), 0.2, 4.3, "Steel", segs=14)
    m.sphere((0, 0, 2.4), 0.3, "LabTeal", segs=16, rings=10)
    # cup, glowing globe, cap
    m.lathe([(0.2, 4.4), (0.45, 4.5), (0.75, 4.75), (0.82, 4.95), (0.7, 5.0), (0.0, 4.9)], "LabTeal",
            segs=28)
    m.sphere((0, 0, 5.55), 0.78, "Yellow", cls="neon", segs=24, rings=14)
    m.lathe([(0.55, 6.1), (0.6, 6.2), (0.45, 6.38), (0.0, 6.45)], "LabTeal", segs=24)
    m.sphere((0, 0, 6.55), 0.14, "Steel", segs=12, rings=8)
    m.meta["render"] = dict(view=(0.6, -1.0, 0.3))
