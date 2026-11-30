"""AFTERSKY - Environment/Skyscrapers, modular tower kits part A:
  * Glass curtain-wall office tower (32 x 32 footprint, 4-stud mullion bays)
  * Concrete residential tower with balconies (32 x 24, 8-stud bays)
  * Art-deco stepped tower with setbacks (40 x 40 base -> 32 x 32 shaft -> stepped crown)
Every segment is centred on X/Y with its bottom at z=0; storeys are 13 studs (slab z 0-1), segments snap
vertically by the height given in notes. Exterior faces point outward on all four sides.
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/skyscrapers_modular_a.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skyscrapers_lib import *

RB = "Anchored. Tower module: stack segments by the snap height in notes. Broken panes and breaches are open (players can climb in)."


# =====================================================================================================
# GLASS CURTAIN-WALL OFFICE TOWER  (32 x 32, bays of 4 studs)
# =====================================================================================================
GW = 32.0


def glass_storey(p, z0, dmg=None, level=0.1, seed=0, W=GW, Dp=GW, fins=True):
    rnd = random.Random(seed)
    for si, sd in enumerate(sides(W, Dp)):
        L = sd["L"]
        nb = int(round(L / 4))
        o = []
        hrun(o, sd, dmg, -L / 2, L / 2, z0 + 1.2, 0.5, 2.2, -0.3, "sky_spandrel", seed=seed + si)
        for k, (zz, sz) in enumerate(((z0 + 2.4, 0.22), (z0 + 10.6, 0.16), (z0 + 12.85, 0.3))):
            hrun(o, sd, dmg, -L / 2, L / 2, zz, 0.62, sz, -0.36, "sky_mullion", seed=seed + si * 3 + k)
        # parkour: slab-edge ledge all round, aluminium sunshade fins on two faces
        hrun(o, sd, dmg, -L / 2 - 0.6, L / 2 + 0.6, z0 + 0.45, 1.5, 0.9, -0.95, "sky_concrete", b=0.05, seed=seed + 9)
        if fins and sd["k"] in ("S", "N"):
            hrun(o, sd, dmg, -L / 2, L / 2, z0 + 10.6, 1.5, 0.12, -1.25, "sky_mullion_light", seed=seed + 11)
            for i in range(nb + 1):
                x = -L / 2 + i * 4
                if not gone_at(sd, dmg, x, -1.2, z0 + 10.6):
                    o.append(bx((0.1, 1.4, 0.5), loc=(x, -1.2, z0 + 10.85), color="sky_mullion", b=0))
        for i in range(1, nb):
            x = -L / 2 + i * 4
            vmember(o, sd, dmg, x, -0.4, z0 + 1.0, z0 + 13.0, 0.34, 0.75, "sky_mullion", seed=seed + i * 17 + si)
            vmember(o, sd, dmg, x, -0.86, z0 + 2.5, z0 + 12.7, 0.16, 0.3, "sky_mullion", seed=seed + i * 19 + si, bent=0)
        states = pane_states(nb, level, rnd)
        for i in range(nb):
            xc = -L / 2 + (i + 0.5) * 4
            st = states[i]
            if gone_at(sd, dmg, xc, -0.3, z0 + 6.4):
                continue
            pane_local(o, xc, z0 + 6.5, 3.62, 8.1, st, "sky_glass" if (i + si) % 3 else "sky_glass_b", y=-0.3,
                       seed=seed * 31 + si * 7 + i)
            if not gone_at(sd, dmg, xc, -0.3, z0 + 11.7):
                st2 = "ok" if (st in ("ok", "crack") and rnd.random() < 0.8) else rnd.choice(["gone", "shard", "ok"])
                pane_local(o, xc, z0 + 11.7, 3.62, 2.0, st2, "sky_glass_b", y=-0.3, seed=seed * 37 + si * 5 + i)
        p += place(sd, o)
    # corner columns
    for sx in (-1, 1):
        for sy in (-1, 1):
            vmember(p, None, dmg, sx * (W / 2 - 0.1), sy * (Dp / 2 - 0.1), z0 + 1.0, z0 + 13.0, 1.0, 1.0, "sky_mullion",
                    b=0.04, seed=seed + int(sx * 3 + sy))


def glass_interior(p, z0, dmg=None, seed=0, props=True, W=GW):
    rnd = random.Random(seed)
    core_walls(p, dmg, 0, 1.0, 10, 10, z0 + 1, 12, door=(0, -1), seed=seed)
    for (x, y) in ((-9.5, -9.5), (9.5, -9.5), (-9.5, 9.5), (9.5, 9.5)):
        column(p, dmg, x, y, z0 + 1, 12, 1.5, "sky_concrete", seed=seed + int(x + y))
    if props:
        office_props(p, z0 + 1.0, seed=seed, n_desk=2, area=11, dmg=dmg)
    hanging_cables(p, -12, 12, -12, 12, z0 + 12.9, 2, seed=seed)
    for i in range(3):
        x, y = rnd.uniform(-12, 12), rnd.uniform(-12, -7)
        if not (dmg and dmg.gone(x, y, z0 + 12)):
            p.append(bx((4.0, 1.0, 0.25), loc=(x, y, z0 + 12.6), color="plastic_white", b=0.02))   # light troffers


def glass_segment(kind, dmg=None, level=0.1, seed=0):
    p = []
    for k in range(2):
        z0 = k * ST
        floor_plate(p, GW, GW, z0, dmg, seed=seed + k)
        glass_storey(p, z0, dmg, level, seed + k * 100)
        glass_interior(p, z0, dmg, seed + k * 50, props=True)
    return p


def glass_base():
    rnd = random.Random(1)
    p = []
    W = GW
    p.append(bx((W + 2, W + 2, 1.0), loc=(0, 0, 0.5), color="sky_granite_light", b=0.05))           # lobby floor / plinth
    # double-height lobby glazing set back 3 studs behind a granite colonnade
    inset = 3.0
    for sd in sides(W, W):
        L = sd["L"]
        o = []
        nb = int(L / 4)
        for i in range(1, nb):
            o.append(bx((0.3, 0.5, 18.0), loc=(-L / 2 + i * 4, inset, 10.0), color="sky_mullion", b=0))
        for zz in (1.2, 9.5, 18.8):
            o.append(bx((L - 2 * inset, 0.5, 0.3), loc=(0, inset, zz), color="sky_mullion", b=0))
        sts = pane_states(nb, 0.6, rnd)
        for i in range(nb):
            xc = -L / 2 + (i + 0.5) * 4
            if abs(xc) > L / 2 - inset:
                continue
            if sd["k"] == "S" and abs(xc) < 5:
                continue                                    # entrance
            pane_local(o, xc, 5.35, 3.65, 8.0, sts[i], "sky_glass", y=inset, seed=300 + i + sd["rot"])
            pane_local(o, xc, 14.15, 3.65, 9.0, "ok" if rnd.random() < 0.4 else "gone", "sky_glass_b", y=inset, seed=400 + i)
        # granite-clad colonnade on the building line
        for i in range(0, nb + 1, 2):
            x = -L / 2 + i * 4
            if abs(x) > L / 2 - 1:
                continue
            o.append(bx((1.8, 1.8, 19.0), loc=(x, -0.2, 10.5), color="sky_granite_wl", b=0.06))
            o.append(bx((2.3, 2.3, 1.2), loc=(x, -0.2, 1.6), color="sky_granite", b=0.05))
        # transfer beam / spandrel band and 2nd-level ledge
        o.append(bx((L + 1.0, 2.0, 2.4), loc=(0, -0.2, 21.2), color="sky_spandrel", b=0.06))
        o.append(bx((L + 2.2, 2.4, 0.7), loc=(0, -0.6, 20.0), color="sky_concrete", b=0.05))
        p += place(sd, o)
    # mezzanine storey above the lobby (22.4 - 26): low band of glass
    for sd in sides(W, W):
        L = sd["L"]
        o = []
        for i in range(1, int(L / 4)):
            o.append(bx((0.34, 0.7, 3.6), loc=(-L / 2 + i * 4, -0.4, 24.2), color="sky_mullion", b=0))
        for i in range(int(L / 4)):
            pane_local(o, -L / 2 + (i + 0.5) * 4, 24.2, 3.62, 3.4, rnd.choice(["ok", "ok", "gone", "crack"]), "sky_glass_b",
                       y=-0.3, seed=500 + i + sd["rot"])
        o.append(bx((L, 0.6, 0.3), loc=(0, -0.35, 25.85), color="sky_mullion", b=0))
        p += place(sd, o)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.append(bx((1.2, 1.2, 25.0), loc=(sx * (W / 2 - 0.1), sy * (W / 2 - 0.1), 13.5), color="sky_mullion", b=0.04))
    # mezzanine slab (rear half) + slab at 22.4 under the band
    p.append(bx((W, W, 1.0), loc=(0, 0, 22.9), color="sky_slab", b=0.04))
    p.append(slab([(-W / 2 + 3, 0), (W / 2 - 3, 0), (W / 2 - 3, W / 2 - 3), (-W / 2 + 3, W / 2 - 3)], 0.8, loc=(0, 0, 11.0),
                  color="sky_slab"))
    p.append(bx((W - 6, 0.12, 1.1), loc=(0, 0.1, 11.95), color="sky_glass_grime", b=0))                 # mezzanine glass balustrade
    # entrance: steel canopy with tie rods, revolving door drum, steps
    p.append(bx((14, 6.0, 0.6), loc=(0, -W / 2 - 1.5, 9.5), color="sky_mullion", b=0.05))
    for x in (-6, 6):
        p.append(nob(tube([(x, -W / 2 - 4.3, 9.6), (x, -W / 2 + 0.5, 15.5)], radius=0.08, color="steel_dark", segs=5)))
    p.append(nob(cyl(3.2, 0.4, loc=(0, -W / 2 + 3.0, 8.4), color="sky_mullion", segs=20)))
    p.append(nob(cyl(3.2, 0.3, loc=(0, -W / 2 + 3.0, 1.15), color="sky_granite", segs=20)))
    for k in range(4):
        a = math.radians(30 + k * 90 + 12)
        w = bx((2.9, 0.08, 6.8), loc=(1.45, 0, 0), color="sky_glass", b=0) if k != 2 else None
        if w:
            K.move(w, rot=(0, 0, math.degrees(a)), loc=(0, -W / 2 + 3.0, 4.75))
            p.append(w)
    for s in range(3):
        p.append(bx((12.0, 1.2, 0.35), loc=(0, -W / 2 - 1.6 - s * 1.2, 0.85 - s * 0.35), color="sky_granite_light", b=0.03))
    # lobby interior: reception desk, dead planters, fallen ceiling, elevator core
    core_walls(p, None, 0, 4.0, 10, 9, 1.0, 21.5, door=(0, -1), color="sky_concrete_old")
    for k in range(3):
        p.append(bx((2.4, 0.1, 6.5), loc=(-3.2 + k * 3.2, -0.55, 4.3), color="sky_deco_bronze", b=0.01))       # lift doors
    p.append(bx((7.0, 2.0, 3.0), loc=(0, -6.5, 2.5), color="sky_granite", b=0.08))
    p.append(bx((7.4, 2.4, 0.3), loc=(0, -6.5, 4.15), color="sky_granite_light", b=0.04))
    for (x, y) in ((-9, -8), (9, -8)):
        p.append(bx((3.0, 3.0, 1.6), loc=(x, y, 1.8), color="sky_concrete", b=0.06))
        p.append(EA.ash_drift((x, y, 2.55), (2.6, 2.6, 0.3), seed=int(x), color="dirt"))
        p.append(nob(tube([(x, y, 2.4), (x + 0.4, y + 0.2, 6), (x - 0.6, y + 0.8, 9), (x - 1.8, y + 0.5, 10.5)],
                          radius=[0.22, 0.15, 0.08, 0.03], color="sky_vine", segs=6, smooth=2)))
        p.append(nob(tube([(x + 0.4, y + 0.2, 6), (x + 2.0, y - 0.5, 8.5)], radius=[0.1, 0.03], color="sky_vine", segs=5)))
    for i in range(5):
        t = bx((3.8, 3.8, 0.06), loc=(0, 0, 0), color="plastic_white", b=0.01)
        K.move(t, rot=(rnd.uniform(-20, 20), rnd.uniform(-20, 20), rnd.uniform(0, 90)),
               loc=(rnd.uniform(-10, 10), rnd.uniform(-10, 4), 1.4))
        p.append(t)
    p += rubble_pile(6, -3, 1.0, 3, 6, seed=3)
    p.append(EA.ash_drift((-5, 6, 1.0), (8, 5, 0.4), seed=5, color="sky_ash"))
    p.append(EA.ash_drift((3, -10, 1.0), (6, 3, 0.25), seed=6, color="mud"))
    moss_on(p, [(-12, -W / 2 - 0.6, 20.45), (8, -W / 2 - 0.6, 20.45), (W / 2 + 0.6, 5, 20.45)], seed=7, size=(3, 1.0, 0.2))
    ex(p, "Sky_Glass_Base", "Glass curtain-wall tower lobby segment, footprint 32 x 32 (granite plinth 34 x 34), height 26 "
       "(snap height 26: Sky_Glass_Mid_* sits on top). Double-height lobby glazing set back 3 studs behind a granite colonnade, "
       "steel entrance canopy, revolving-door drum, reception desk, lift core, mezzanine. Waterline stain ~7 studs up the columns; "
       "2nd-level slab ledge (z 20) runs all round for parkour.", roblox=RB)


def glass_mid_intact():
    p = glass_segment("mid", None, level=0.12, seed=10)
    moss_on(p, [(-10, -GW / 2 - 0.9, 0.95), (12, GW / 2 + 0.9, 13.95)], seed=11, size=(2.5, 0.9, 0.18))
    ex(p, "Sky_Glass_Mid_Intact", "Glass curtain-wall tower, 2 storeys, footprint 32 x 32, snap height 26. Mullions every 4 studs, "
       "spandrel panels, top-lites, slab-edge ledges all round and sunshade fins on the N/S faces (parkour). A few cracked or "
       "missing panes; lift core, columns, overturned desks inside.", roblox=RB)


def glass_mid_damaged():
    dmg = Damage([Bite((GW / 2, -GW / 2, 21), (13, 13, 11), seed=3), Bite((-GW / 2 - 2, 4, 6), (5, 7, 4), seed=4)])
    p = glass_segment("mid", dmg, level=0.85, seed=20)
    p += rubble_pile(9, -8, 1.0, 3, 7, seed=21)
    p += rubble_pile(10, -9, 14.0, 2.5, 4, seed=22)
    # window-cleaning gondola dangling on its cables in the breach
    gx, gy = 4.0, -GW / 2 - 2.5
    g = [bx((5.0, 1.6, 0.2), loc=(0, 0, 0), color="sky_mullion_light", b=0.02),
         bx((5.0, 0.08, 1.1), loc=(0, -0.76, 0.6), color="sky_rail", b=0),
         bx((5.0, 0.08, 1.1), loc=(0, 0.76, 0.6), color="sky_rail", b=0),
         bx((0.08, 1.6, 1.1), loc=(-2.5, 0, 0.6), color="sky_rail", b=0),
         bx((0.6, 0.6, 0.8), loc=(1.8, 0.2, 0.5), color="sky_ac", b=0.03)]
    xf(g, rot=(0, 18, 4), loc=(gx, gy, 9.0))
    p += g
    p.append(nob(tube([(gx - 2.4, gy, 9.6), (gx - 2.0, gy + 0.2, 26.0)], radius=0.05, color="steel_dark", segs=4)))
    p.append(nob(tube([(gx + 2.3, gy, 10.9), (gx + 3.5, gy - 0.3, 18.0), (gx + 3.0, gy - 0.2, 26.0)], radius=0.05,
                      color="steel_dark", segs=4, smooth=2)))
    ex(p, "Sky_Glass_Mid_Damaged", "Damaged glass curtain-wall segment, 2 storeys, 32 x 32, snap height 26. Most panes blown out, "
       "the +X/-Y corner torn away across both floors (bitten slabs with exposed rebar, snapped and bent mullions), a smaller breach "
       "low on the -X face, a window-cleaning gondola dangling in the hole, rubble on the floors.", roblox=RB)


def glass_mid_sheared():
    dmg = Damage([Shear(19.5, gx=0.27, gy=-0.08, amp=1.6, seed=5)])
    p = glass_segment("mid", dmg, level=0.6, seed=30)
    # the floor above came down: a broken slab leaning on the sheared stubs
    up = slab(jag_poly([(-9, -7), (8, -8), (9, 6), (-8, 7)], 0.8, seed=31), 0.9, color="sky_slab", name="fallen")
    K.move(up, rot=(0, 16, 6), loc=(-3.0, 1.0, 17.5))
    p.append(up)
    p += rebar_fan((6.0, 0.0, 19.6), (1, 0, 0.3), 6, seed=32)
    p += rebar_fan((-12.0, 1.0, 15.4), (-1, 0, 0.6), 5, seed=33)
    p += rubble_pile(4, -6, 14.0, 6, 10, seed=34, rmax=1.4)
    p.append(EA.ash_drift((2, 6, 14.0), (8, 6, 0.5), seed=35, color="sky_ash"))
    ex(p, "Sky_Glass_Mid_Sheared", "Sheared glass curtain-wall segment, 32 x 32, ~13-25 studs tall: the upper storey ends in a "
       "sloping jagged break (snapped mullions, bitten slab, rebar) with the slab from above collapsed onto it. Caps a stack "
       "(snap height 26 below, nothing on top).", roblox=RB)


def glass_roof_kit(p, z, dmg=None, seed=0, broken=False):
    rnd = random.Random(seed)
    W = GW
    # parapet + roof finish
    for sd in sides(W, W):
        o = []
        hrun(o, sd, dmg, -sd["L"] / 2, sd["L"] / 2, z + 1.0, 0.8, 2.0, -0.1, "sky_spandrel", seed=seed + sd["rot"])
        hrun(o, sd, dmg, -sd["L"] / 2 - 0.3, sd["L"] / 2 + 0.3, z + 2.1, 1.3, 0.25, -0.2, "sky_mullion", seed=seed + 3)
        p += place(sd, o)
    # crown screen: vertical aluminium fins rising 9 studs above the roof on every face
    for sd in sides(W, W):
        o = []
        for i in range(1, int(sd["L"] / 4)):
            x = -sd["L"] / 2 + i * 4
            hh = 9.0 if not broken else rnd.uniform(1.0, 9.0)
            if gone_at(sd, dmg, x, 0, z + 2):
                continue
            f = bx((0.3, 1.6, hh), loc=(0, 0, hh / 2), color="sky_mullion_light", b=0)
            if broken and rnd.random() < 0.4:
                K.move(f, rot=(rnd.uniform(-50, 15), 0, 0))
            K.move(f, loc=(x, -0.2, z + 2.0))
            o.append(f)
        if not broken:
            o.append(bx((sd["L"], 1.8, 0.3), loc=(0, -0.2, z + 11.1), color="sky_mullion_light", b=0))
        p += place(sd, o)


def glass_top(broken=False):
    seed = 40 if not broken else 50
    rnd = random.Random(seed)
    dmg = Damage([Shear(10.5, gx=0.3, gy=0.12, amp=1.4, seed=seed), Bite((-GW / 2, GW / 2, 12), (12, 10, 8), seed=seed)]) if broken else None
    p = []
    floor_plate(p, GW, GW, 0, None, seed=seed)
    glass_storey(p, 0, dmg, 0.2 if not broken else 0.8, seed)
    glass_interior(p, 0, dmg, seed + 1, props=True)
    zr = ST
    if not broken:
        floor_plate(p, GW, GW, zr, None, seed=seed + 2)
        glass_roof_kit(p, zr, None, seed)
        # mechanical penthouse with louvre bands
        p.append(bx((16, 14, 8.0), loc=(0, 2, zr + 5.0), color="sky_concrete", b=0.08))
        for sd in sides(16.2, 14.2):
            o = []
            for k in range(10):
                o.append(bx((sd["L"] - 3, 0.25, 0.14), loc=(0, -0.15, zr + 3.0 + k * 0.45), rot=(-30, 0, 0), color="sky_mullion", b=0))
            p += xf(o, rot=(0, 0, sd["rot"]), loc=(sd["loc"][0], sd["loc"][1] + 2, 0))
        p.append(bx((17, 15, 0.6), loc=(0, 2, zr + 9.3), color="sky_mullion", b=0.04))
        # building maintenance unit: rail track + jib
        for y in (-11.5, -10.0):
            p.append(bx((26, 0.3, 0.4), loc=(0, y, zr + 1.2), color="steel_dark", b=0))
        p.append(bx((3.0, 3.0, 2.2), loc=(-6, -10.8, zr + 2.4), color="sky_ac", b=0.06))
        p.append(beam((-6, -10.8, zr + 3.5), (-6, -18.5, zr + 6.5), 0.5, 0.5, color="sky_ac"))
        p.append(nob(tube([(-6, -18.5, zr + 6.4), (-6, -18.5, zr + 1.5)], radius=0.04, color="steel_dark", segs=4)))
        # antenna mast with dishes
        p.append(nob(cyl(0.35, 22.0, loc=(4, 4, zr + 9.6 + 11.0), color="sky_rail", segs=8)))
        for k in range(4):
            p.append(nob(cyl(0.05, 2.0, loc=(4, 4, zr + 14 + k * 4.5), rot=(0, 90, 0), color="sky_rail", segs=4)))
        p.append(nob(lathe([(0.0, 0.0), (1.0, 0.2), (1.4, 0.5)], loc=(4.5, 3.0, zr + 16), rot=(70, 0, 20), color="plastic_white", segs=14)))
        p.append(EA.cy(0.08, 3.0, loc=(4, 4, zr + 33), color="sky_rail", segs=5, bev=False))
        for (x, y) in ((10, 10), (-10, 11)):
            ac = []
            ac_unit(ac, 0, 0, 0.65, color="sky_ac")
            p += xf(ac, loc=(x, y, zr + 1.0))
        moss_on(p, [(9, -6, zr + 1.0), (-8, 8, zr + 1.0)], seed=seed, size=(4, 3, 0.2))
        p.append(EA.ash_drift((-9, -4, zr + 1.0), (6, 4, 0.3), seed=seed, color="sky_ash"))
        ex(p, "Sky_Glass_Top_Crown", "Glass curtain-wall tower crown: last office storey + roof (32 x 32), parapet, 9-stud "
           "aluminium crown screen on all faces, louvred mechanical penthouse, window-cleaning rail and jib, antenna mast "
           "(top ~z 45), rooftop AC units. Snaps on a Mid at z=0 (its bottom).", roblox=RB)
    else:
        fallen = []
        fallen.append(bx((16, 14, 8.0), loc=(0, 0, 4.0), color="sky_concrete", b=0.08))
        fallen.append(bx((17, 15, 0.6), loc=(0, 0, 8.3), color="sky_mullion", b=0.04))
        xf(fallen, rot=(0, -22, 12), loc=(3, 3, 10.0))
        p += fallen
        mast = nob(cyl(0.35, 24.0, loc=(0, 0, 12.0), color="sky_rail", segs=8))
        K.move(mast, rot=(0, 72, 30), loc=(2, -3, 14.5))
        p.append(mast)
        for i in range(5):
            f = bx((0.3, 1.6, rnd.uniform(4, 8)), loc=(0, 0, 3), color="sky_mullion_light", b=0)
            K.move(f, rot=(rnd.uniform(-90, 90), rnd.uniform(-30, 30), rnd.uniform(0, 360)),
                   loc=(rnd.uniform(-12, 12), rnd.uniform(-12, 12), 13.0 + rnd.uniform(-1, 1)))
            p.append(f)
        floor_plate(p, GW, GW, ST - 1.0, dmg, seed=seed + 3)
        p += rubble_pile(-4, 2, 1.0, 8, 10, seed=seed, rmax=1.5)
        p += rebar_fan((10, -2, 13.0), (1, -0.3, 0.6), 6, seed=seed + 4)
        hanging_cables(p, -12, 12, -12, 12, 12.5, 4, seed=seed)
        ex(p, "Sky_Glass_Top_Broken", "Broken glass-tower crown, 32 x 32, ~25 studs tall: the last storey sheared at a slant, "
           "the roof slab half collapsed, the mechanical penthouse slid and tipped across it, antenna mast toppled, crown fins "
           "torn off. Caps a stack (snaps on a Mid at its bottom).", roblox=RB)


def glass_top_crown():
    glass_top(False)


def glass_top_broken():
    glass_top(True)


D("sky_granite_wl", "sky_wall", "4f4c48", streak=0.3, water=7.0, blot=0.5)

BUILDERS = [("Sky_Glass_Base", glass_base), ("Sky_Glass_Mid_Intact", glass_mid_intact),
            ("Sky_Glass_Mid_Damaged", glass_mid_damaged), ("Sky_Glass_Mid_Sheared", glass_mid_sheared),
            ("Sky_Glass_Top_Crown", glass_top_crown), ("Sky_Glass_Top_Broken", glass_top_broken)]

if __name__ == "__main__":
    prune_manifest(BUILDERS)
    K.run_batch(BUILDERS)
