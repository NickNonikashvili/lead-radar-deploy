"""AFTERSKY - Environment/Skyscrapers: interior floor modules so fights can happen inside the towers.
One storey (13 studs, slab z 0-1) on the 32 x 32 glass-tower footprint: open-plan office with columns, a stair core
and lift shaft, broken desks and partitions, a suspended ceiling with fallen tiles. The facade is the glass-tower
curtain wall with most panes gone, so the module drops straight into a Sky_Glass_* stack (or a Skeleton stack).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/skyscrapers_interiors.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skyscrapers_lib import *
from skyscrapers_modular_a import glass_storey, GW

RB = "Anchored interior combat floor: walkable slab, stairs climb to the floor above; stack every 13 studs."


def stair_core(p, cx, cy_, z0, dmg=None, seed=0, wall="sky_concrete_old"):
    """8 x 12 stair core, door on -X. Two flights (up +Y, then back -Y) with a landing and a handrail."""
    core_walls(p, dmg, cx, cy_, 8, 12, z0 + 1.0, 12, door=(-1, 0), seed=seed, color=wall, door_w=3.4)
    x1, x2 = cx - 1.7, cx + 1.7
    for i in range(10):                                     # flight 1: up along +Y on the west half
        z = z0 + 1.0 + (i + 1) * 0.6
        y = cy_ - 4.6 + i * 1.0
        if dmg and dmg.gone(x1, y, z):
            continue
        p.append(bx((3.0, 1.0, z - z0 - 1.0), loc=(x1, y, (z0 + 1.0 + z) / 2), color="sky_slab", b=0))
    p.append(bx((7.0, 2.4, 0.6), loc=(cx, cy_ + 4.6, z0 + 6.7), color="sky_slab", b=0))     # landing
    for i in range(10):                                     # flight 2: back along -Y on the east half
        z = z0 + 7.0 + (i + 1) * 0.6
        y = cy_ + 3.4 - (i + 1) * 1.0
        if dmg and dmg.gone(x2, y, z):
            continue
        p.append(bx((3.0, 1.0, 0.5), loc=(x2, y, z - 0.25), color="sky_slab", b=0))
    p.append(beam((cx, cy_ - 4.6, z0 + 2.6), (cx, cy_ + 3.6, z0 + 8.6), 0.12, 0.12, color="sky_rail"))
    p.append(beam((cx, cy_ + 3.4, z0 + 8.6), (cx, cy_ - 3.0, z0 + 14.0), 0.12, 0.12, color="sky_rail"))
    for i in range(4):
        y = cy_ - 4.0 + i * 2.6
        p.append(bx((0.1, 0.1, 1.6), loc=(cx, y, z0 + 2.2 + i * 1.6), color="sky_rail", b=0))


def lift_shaft(p, cx, cy_, z0, seed=0, wall="sky_concrete_old"):
    """6 x 6 lift shaft, doors facing -Y: one shut, one pried half open on the dark shaft."""
    core_walls(p, None, cx, cy_, 7, 6, z0 + 1.0, 12, door=(0, -1), seed=seed, color=wall, door_w=4.4)
    p.append(bx((1.1, 0.15, 7.0), loc=(cx - 1.6, cy_ - 2.7, z0 + 4.5), color="sky_mullion_light", b=0.01))
    p.append(bx((1.1, 0.15, 7.0), loc=(cx + 1.6, cy_ - 2.7, z0 + 4.5), color="sky_mullion_light", b=0.01))
    d = bx((1.1, 0.15, 7.0), loc=(0, 0, 0), color="sky_mullion_light", b=0.01)
    K.move(d, rot=(0, 0, 25), loc=(cx - 0.3, cy_ - 3.2, z0 + 4.5))
    p.append(d)
    p.append(bx((5.6, 4.8, 0.1), loc=(cx, cy_, z0 + 1.08), color="soot", b=0))
    for x in (-0.6, 0.6):
        p.append(nob(tube([(cx + x, cy_ + 1, z0 + 13), (cx + x, cy_ + 1.1, z0 + 1.2)], radius=0.06, color="steel_dark", segs=4)))


def cubicles(p, x0, y0, seed=0, fallen=0.4):
    rnd = random.Random(seed)
    for k in range(3):
        o = bx((4.0, 0.2, 2.8), loc=(0, 0, 1.4), color="enva_seat_cloth", b=0.02)
        f = bx((4.0, 0.25, 0.12), loc=(0, 0, 2.86), color="sky_mullion_light", b=0)
        part = [o, f]
        if rnd.random() < fallen:
            xf(part, rot=(rnd.choice([-88, 88]), 0, 0))
            xf(part, loc=(0, 0, 0.2))
        xf(part, rot=(0, 0, 90 * (k % 2) + rnd.uniform(-6, 6)), loc=(x0 + (k % 2) * 4.2, y0 + (k // 2) * 4.2 + rnd.uniform(-0.3, 0.3), 1.0))
        p += part


def clutter(p, seed=0, dmg=None):
    rnd = random.Random(seed)
    for (x, y, rot) in ((-13.5, 9.0, 0), (-13.5, 6.4, 0)):            # filing cabinets
        p.append(bx((1.6, 2.4, 4.4), loc=(x, y, 3.2), rot=(0, 0, rot), color="enva_trailer_grey", b=0.04))
        for k in range(3):
            p.append(bx((0.06, 1.6, 0.12), loc=(x + 0.82, y, 2.0 + k * 1.4), color="steel_light", b=0))
    cop = [bx((3.0, 2.2, 3.0), loc=(0, 0, 1.5), color="plastic_grey", b=0.08), bx((3.0, 2.2, 0.3), loc=(0.2, 0.3, 3.3), rot=(0, 0, 8), color="plastic_white", b=0.04)]
    p += xf(cop, rot=(0, 0, 20), loc=(-12.5, -4.0, 1.0))
    wc = [nob(cyl(0.6, 3.0, loc=(0, 0, 1.5), color="plastic_white", segs=10)), nob(cyl(0.5, 1.6, loc=(0, 0, 3.8), color="glass_grime" if "glass_grime" in MAT.PRESETS else "sky_glass_grime", segs=10))]
    p += xf(wc, rot=(0, 85, 0), loc=(-6.0, 12.5, 1.6))
    p.append(nob(cyl(0.9, 1.4, loc=(10.5, -12.5, 1.7), r_top=1.1, color="sky_concrete_old", segs=10)))
    p.append(nob(tube([(10.5, -12.5, 2.3), (10.2, -12.0, 5.0), (11.0, -11.6, 6.4)], radius=[0.12, 0.06, 0.02], color="sky_vine", segs=4)))
    wb = [bx((6.0, 0.15, 3.6), loc=(0, 0, 0), color="plastic_white", b=0.02), bx((6.2, 0.25, 0.25), loc=(0, 0, -1.9), color="steel_light", b=0)]
    p += xf(wb, rot=(-12, 0, 0), loc=(-4.0, 15.0, 3.5))
    for i in range(7):                                                  # fallen ceiling tiles
        x, y = rnd.uniform(-14, 14), rnd.uniform(-14, 14)
        if (dmg and dmg.gone(x, y, 1.0)) or (2 < x < 14 and 0 < y < 14):
            continue
        t = bx((3.8, 3.8, 0.06), loc=(0, 0, 0), color="plastic_white", b=0.01)
        K.move(t, rot=(rnd.uniform(-15, 15), rnd.uniform(-15, 15), rnd.uniform(0, 90)), loc=(x, y, 1.3))
        p.append(t)


def office_floor(wrecked=False):
    seed = 800 if not wrecked else 820
    rnd = random.Random(seed)
    p = []
    hole = Damage([Bite((-5.0, -3.0, 0.5), (7.5, 6.0, 4.0), seed=seed)]) if wrecked else None
    fac = Damage([Bite((GW / 2, -GW / 2, 9), (9, 9, 7), seed=seed + 1)]) if wrecked else None
    floor_plate(p, GW, GW, 0, hole, seed=seed, rebar_n=16)
    glass_storey(p, 0, fac, 0.75 if not wrecked else 0.9, seed + 1, fins=False)
    stair_core(p, 8.0, 6.0, 0, dmg=Damage([Bite((12, 12, 12), (5, 6, 5), seed=seed + 2)]) if wrecked else None, seed=seed,
               wall="sky_concrete_burnt" if wrecked else "sky_concrete_old")
    lift_shaft(p, 8.0, -3.5, 0, seed=seed, wall="sky_concrete_burnt" if wrecked else "sky_concrete_old")
    for (x, y) in ((-8.0, -8.0), (-8.0, 8.0), (2.0, -12.0)):
        column(p, None, x, y, 1.0, 12.0, 1.5, "sky_concrete", seed=seed + int(x))
    for (cx, cy_, rot) in ((-7.0, -11.0, 0), (-2.0, 8.0, 90)):          # desk clusters
        for k in range(2):
            x = cx + (k * 4.4 if rot == 0 else 0)
            y = cy_ + (k * 4.4 if rot == 90 else 0)
            if hole and hole.gone(x, y, 1.0):
                continue
            p += EB.office_desk((x, y, 1.0), rot=rot + rnd.uniform(-15, 15), tipped=rnd.random() < 0.45, seed=seed + k)
    for k in range(3):
        x, y = rnd.uniform(-13, 0), rnd.uniform(-13, 13)
        if hole and hole.gone(x, y, 1.0):
            continue
        p += EB.office_chair((x, y, 1.0), rot=rnd.uniform(0, 360), fallen=rnd.random() < 0.5)
    cubicles(p, -13.0, -2.0, seed=seed, fallen=0.4 if not wrecked else 0.8)
    clutter(p, seed, hole)
    keep, hang = (0.4, 0.2) if not wrecked else (0.12, 0.15)
    p += EB.ceiling_grid(-15.8, 15.8, -15.8, -7.0, 12.25, seed=seed, keep=keep, hang=hang, cables=2)
    p += EB.ceiling_grid(-15.8, 3.6, -7.0, 15.8, 12.25, seed=seed + 1, keep=keep, hang=hang, cables=2)
    for o in EB.paper_scatter(-14, 14, -14, 14, 1.0, seed=seed, n=10):
        c = ob_center(o)
        if hole and hole.gone(c.x, c.y, 1.0):
            K.delete(o)
        else:
            p.append(o)
    p.append(EA.ash_drift((10.0, -12.0, 1.0), (6, 3, 0.3), seed=seed, color="sky_ash"))
    if wrecked:
        # the floor above dropped a slab: it leans from the hole edge up onto the floor (a ramp)
        ch = slab(jag_poly([(-6, -4), (6, -5), (6.5, 4), (-5.5, 5)], 0.7, seed=seed + 3), 0.9, color="sky_slab", name="chunk")
        K.move(ch, rot=(0, -24, 10), loc=(-6.5, -3.0, 0.8))
        p.append(ch)
        p += rebar_fan((-1.0, -3.0, 3.0), (1, 0, 0.5), 6, seed=seed + 4)
        p += rubble_pile(-3.0, 4.0, 1.0, 4, 8, seed=seed + 5, rmax=1.3)
        p += rubble_pile(12.0, -12.0, 1.0, 3, 6, seed=seed + 6, rmax=1.3)
        for k in range(3):                                         # rain puddles
            x, y = rnd.uniform(-2, 12), rnd.uniform(-14, -6)
            p.append(nob(cyl(rnd.uniform(1.5, 3.0), 0.04, loc=(x, y, 1.02), color="water_dark", segs=14, scale=(1.0, rnd.uniform(0.5, 0.9), 1.0))))
        p.append(EA.ash_drift((-12.0, 10.0, 1.0), (8, 5, 0.5), seed=seed + 7, color="sky_char"))
        hanging_cables(p, -14, 3, -14, 14, 12.6, 5, seed=seed)
        moss_on(p, [(13.0, -14.0, 1.0)], seed=seed, size=(3, 2.5, 0.2))
        name, notes = "Sky_Interior_Office_Floor_Wrecked", (
            "Wrecked interior combat floor, 32 x 32 x 13 (glass-tower footprint, snap height 13): a hole torn through the slab "
            "(rebar fringe) with a fallen slab chunk forming a ramp down into it, the stair core half collapsed at its "
            "far end, scorched walls, most ceiling tiles down, rain puddles, rubble, the +X/-Y facade corner blown out.")
    else:
        name, notes = "Sky_Interior_Office_Floor", (
            "Interior combat floor, 32 x 32 x 13 (glass-tower footprint, snap height 13): open-plan office behind a "
            "mostly broken curtain wall, concrete columns, a stair core with two climbable flights and a handrail (door on "
            "-X), a lift shaft with one door pried open, desk clusters (some overturned), cubicle partitions, filing "
            "cabinets, copier, water cooler, a suspended ceiling with hanging and fallen tiles. Cover everywhere.")
    ex(p, name, notes, roblox=RB)


def office_floor_a():
    office_floor(False)


def office_floor_b():
    office_floor(True)


BUILDERS = [("Sky_Interior_Office_Floor", office_floor_a), ("Sky_Interior_Office_Floor_Wrecked", office_floor_b)]

if __name__ == "__main__":
    prune_manifest(BUILDERS)
    K.run_batch(BUILDERS)
