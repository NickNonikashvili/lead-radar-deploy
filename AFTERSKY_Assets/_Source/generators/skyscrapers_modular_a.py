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


# =====================================================================================================
# CONCRETE RESIDENTIAL TOWER WITH BALCONIES  (32 x 24, 8-stud bays; balconies on the S and N faces)
# =====================================================================================================
RW, RD = 32.0, 24.0


def balcony(o, xc, z0, style, seed, state="ok", wallc="sky_plaster"):
    """Balcony in side-local coords for an 8-stud bay centred at xc (slab cantilevers to y=-3.4)."""
    rnd = random.Random(seed)
    b = []
    b.append(bx((7.2, 3.4, 0.6), loc=(0, -1.7, 0.7), color="sky_concrete", b=0.04))
    b.append(bx((7.2, 0.25, 0.4), loc=(0, -3.3, 1.2), color="sky_concrete", b=0))
    if style == "rail":
        for zz in (2.0, 4.3):
            b.append(bx((7.2, 0.14, 0.14), loc=(0, -3.3, zz), color="sky_rail", b=0))
        for k in range(8):
            b.append(bx((0.09, 0.09, 3.0), loc=(-3.5 + k * 1.0, -3.3, 2.85), color="sky_rail", b=0))
    elif style == "solid":
        b.append(bx((7.2, 0.35, 3.0), loc=(0, -3.25, 2.9), color=wallc, b=0.03))
        b.append(bx((7.4, 0.55, 0.25), loc=(0, -3.25, 4.5), color="sky_concrete", b=0))
    else:                                    # enclosed: parapet + glazed frames above
        b.append(bx((7.2, 0.35, 3.0), loc=(0, -3.25, 2.9), color=wallc, b=0.03))
        for k in range(4):
            x = -3.6 + k * 2.4
            b.append(bx((0.15, 0.2, 7.4), loc=(x, -3.25, 8.1), color="sky_frame_white", b=0))
        b.append(bx((7.2, 0.2, 0.2), loc=(0, -3.25, 11.7), color="sky_frame_white", b=0))
        b.append(bx((7.2, 0.2, 0.2), loc=(0, -3.25, 4.5), color="sky_frame_white", b=0))
        for k in range(3):
            st = rnd.choice(["ok", "ok", "gone", "crack", "shard"])
            pane_local(b, -2.4 + k * 2.4, 8.1, 2.2, 7.0, st, "sky_glass_grime", y=-3.25, seed=seed * 3 + k)
    # clutter
    r = rnd.random()
    if r < 0.35:
        ac_unit(b, rnd.uniform(-2.5, 2.5), -1.6, 1.65, rot=rnd.uniform(-10, 10))
    elif r < 0.6:
        for x in (-2.8, 2.8):
            b.append(nob(cyl(0.06, 5.5, loc=(x, -2.6, 3.75), color="sky_rail", segs=5)))
        for k in range(3):
            b.append(nob(tube(EA.catenary((-2.8, -2.6 + 0.2 * k, 6.3 - k * 0.4), (2.8, -2.6 + 0.2 * k, 6.3 - k * 0.4), 0.3, n=6),
                              radius=0.03, color="plastic_white", segs=4)))
        b.append(EA.hanging_strip((rnd.uniform(-1.5, 1.5), -2.6, 6.0), 2.2, 1.4, rnd.choice(["cloth_grey", "canvas", "cloth_brown"]),
                                  seed=seed))
    elif r < 0.8:
        b.append(nob(cyl(0.6, 1.0, loc=(-2.8, -1.0, 1.5), r_top=0.75, color="sky_concrete_old", segs=10)))
        b.append(nob(tube([(-2.8, -1.0, 1.9), (-2.6, -1.3, 3.5), (-2.2, -1.1, 4.4)], radius=[0.1, 0.06, 0.02], color="sky_vine", segs=4)))
        b.append(leaf_clump((-2.5, -1.2, 4.0), 0.9, seed=seed, color="leaf_dead", subdiv=1))
    if rnd.random() < 0.3:
        b.append(nob(lathe([(0.0, 0.0), (0.7, 0.12), (1.0, 0.35)], loc=(3.2, -3.5, 5.0), rot=(75, 0, -20), color="plastic_white", segs=12)))
        b.append(bx((0.1, 0.8, 0.1), loc=(3.2, -3.0, 4.9), color="sky_rail", b=0))
    if state == "hang":                       # slab broke at the wall and hangs on its rebar
        xf(b, rot=(rnd.uniform(35, 65), rnd.uniform(-8, 8), 0))
        for k in range(3):
            b.append(EA.rebar((-2.5 + k * 2.5, -0.1, 0.9), (0, -0.3, -1), rnd.uniform(0.6, 1.2), seed=seed + k, color="sky_rebar"))
    xf(b, loc=(xc, 0, z0))
    o += b


def resi_storey(p, z0, dmg=None, level=0.15, seed=0, balconies=True, hang=0.0, wallc="sky_plaster"):
    rnd = random.Random(seed)
    for si, sd in enumerate(sides(RW, RD)):
        L = sd["L"]
        o = []
        hrun(o, sd, dmg, -L / 2 - 0.4, L / 2 + 0.4, z0 + 0.5, 1.0, 1.0, -0.2, "sky_concrete", b=0.04, seed=seed + si)   # slab band / ledge
        if sd["k"] in ("S", "N") and balconies:
            nb = int(L / 8)
            for i in range(nb):
                xc = -L / 2 + (i + 0.5) * 8
                if gone_at(sd, dmg, xc, -0.4, z0 + 6):
                    continue
                parts = [((8.0, 0.8, 4.0), (xc, 0.4, z0 + 11.0)), ((1.0, 0.8, 8.0), (xc - 3.5, 0.4, z0 + 5.0)),
                         ((1.0, 0.8, 8.0), (xc + 0.9, 0.4, z0 + 5.0)), ((0.4, 0.8, 8.0), (xc + 3.8, 0.4, z0 + 5.0)),
                         ((2.2, 0.8, 3.0), (xc + 2.5, 0.4, z0 + 2.5))]
                for (sz, lc) in parts:
                    if not gone_at(sd, dmg, lc[0], lc[1], lc[2]):
                        o.append(bx(sz, loc=lc, color=wallc, b=0))
                frame4(o, xc - 1.3, z0 + 5.0, 3.4, 8.0, 0.18, 0.3, 0.35, "sky_frame_white")
                frame4(o, xc + 2.5, z0 + 6.5, 2.2, 5.0, 0.15, 0.3, 0.35, "sky_frame_white")
                st = pane_states(2, level, rnd)
                pane_local(o, xc - 1.3, z0 + 5.0, 3.1, 7.7, st[0], "sky_glass", y=0.4, seed=seed * 7 + i)
                pane_local(o, xc + 2.5, z0 + 6.5, 1.9, 4.7, st[1], "sky_glass", y=0.4, seed=seed * 11 + i)
                bst = "hang" if rnd.random() < hang else "ok"
                if gone_at(sd, dmg, xc, -3.0, z0 + 1.0):
                    o += [EA.rebar((xc - 3 + k * 3, -0.2, z0 + 0.8), (0, -1, -0.3), rnd.uniform(0.6, 1.4), seed=seed + k * 3, color="sky_rebar")
                          for k in range(3)]
                    continue
                balcony(o, xc, z0, ["rail", "solid", "enclosed", "rail"][(i + si + int(z0 / 13)) % 4], seed * 13 + i * 7 + si, bst, wallc)
            # party-wall fins between balconies (also climbable)
            for i in range(nb + 1):
                x = -L / 2 + i * 8
                xx = x + (0.3 if i == 0 else (-0.3 if i == nb else 0))
                vmember(o, sd, dmg, xx, -1.7, z0 + 1.0, z0 + 13.0, 0.6, 3.4, wallc, b=0.03, seed=seed + i * 5 + si, bent=0, rebar_n=2)
        else:
            # end walls: two windows per storey, AC units on brackets, a downpipe
            segs = [(-L / 2, -7.6), (-4.4, 4.4), (7.6, L / 2)]
            for a, c in segs:
                if not gone_at(sd, dmg, (a + c) / 2, 0.4, z0 + 7):
                    o.append(bx((c - a, 0.8, 12.0), loc=((a + c) / 2, 0.4, z0 + 7.0), color=wallc, b=0.03))
            for xc in (-6.0, 6.0):
                if gone_at(sd, dmg, xc, 0.4, z0 + 7):
                    continue
                o.append(bx((3.2, 0.8, 3.5), loc=(xc, 0.4, z0 + 2.75), color=wallc, b=0.03))
                o.append(bx((3.2, 0.8, 3.0), loc=(xc, 0.4, z0 + 11.5), color=wallc, b=0.03))
                o.append(bx((3.6, 0.9, 0.3), loc=(xc, -0.3, z0 + 4.4), color="sky_concrete", b=0.02))   # sill ledge
                frame4(o, xc, z0 + 7.25, 3.2, 5.5, 0.16, 0.3, 0.35, "sky_frame_white")
                pane_local(o, xc, z0 + 7.25, 2.9, 5.2, pane_states(1, level, rnd)[0], "sky_glass", y=0.4, seed=seed + int(xc) + si)
                if rnd.random() < 0.6:
                    ac_unit(o, xc + rnd.choice([-0.6, 0.6]), -0.9, z0 + 3.3)
                if rnd.random() < 0.3:                 # burglar bars
                    for k in range(5):
                        o.append(bx((0.06, 0.06, 5.2), loc=(xc - 1.2 + k * 0.6, -0.25, z0 + 7.25), color="sky_rail", b=0))
            if not gone_at(sd, dmg, L / 2 - 1.2, -0.4, z0 + 6):
                o.append(nob(cyl(0.22, 13.0, loc=(L / 2 - 1.2, -0.35, z0 + 6.5), color="sky_rail", segs=8)))
                o.append(bx((0.6, 0.5, 0.2), loc=(L / 2 - 1.2, -0.2, z0 + 9.0), color="sky_rail", b=0))
        p += place(sd, o)
    # interior: cross walls, stair core
    for x in (-8.0, 8.0):
        vmember(p, None, dmg, x, 0, z0 + 1.0, z0 + 13.0, 0.5, RD - 2, "sky_concrete_old", b=0.03, seed=seed + int(x))
    core_walls(p, dmg, 0, 2.0, 8, 8, z0 + 1, 12, door=(0, -1), seed=seed, door_w=3.0)


def resi_mid_intact():
    p = []
    for k in range(2):
        floor_plate(p, RW, RD, k * ST, None, seed=60 + k)
        resi_storey(p, k * ST, None, 0.15, seed=60 + k * 10)
        if k == 0:
            office_props(p, k * ST + 1.0, seed=61 + k, n_desk=1, area=7)
    ex(p, "Sky_Resi_Mid_Intact", "Concrete residential tower, 2 storeys, footprint 32 x 24 (balconies project 3.4 on the N/S "
       "faces), snap height 26. Rendered concrete with rain streaks, rail / solid / glazed-in balconies with AC units, washing "
       "lines, dead pot plants and dishes; end walls with sill ledges, burglar bars and downpipes; party-wall fins.", roblox=RB)


def resi_mid_damaged():
    dmg = Damage([Bite((RW / 2, -RD / 2, 19), (12, 10, 10), seed=7)])
    p = []
    for k in range(2):
        floor_plate(p, RW, RD, k * ST, dmg, seed=70 + k)
        resi_storey(p, k * ST, dmg, 0.8, seed=70 + k * 10, hang=0.35, wallc="sky_plaster_b")
    p += rubble_pile(8, -5, 1.0, 3, 8, seed=71)
    p += rubble_pile(-4, 2, 14.0, 3, 5, seed=72)
    p.append(EA.ash_drift((-6, -2, 1.0), (6, 4, 0.3), seed=73, color="sky_ash"))
    ex(p, "Sky_Resi_Mid_Damaged", "Damaged residential segment, 2 storeys, 32 x 24, snap height 26: corner blown out across "
       "both floors (bitten slabs, rebar), windows smashed, several balconies snapped and hanging on their rebar.", roblox=RB)


def resi_mid_collapsed():
    dmg = Damage([Shear(16.5, gx=0.12, gy=0.05, amp=1.2, seed=8)])
    p = []
    floor_plate(p, RW, RD, 0, None, seed=80)
    resi_storey(p, 0, None, 0.6, seed=80, hang=0.2)
    floor_plate(p, RW, RD, ST, dmg, seed=81)
    resi_storey(p, ST, dmg, 0.9, seed=81, balconies=True)
    # pancaked slab from above resting on the crushed storey, tilted
    sl = slab(jag_poly(plan_rect(RW + 1, RD - 2), 0.7, seed=82, step=2.5), 1.0, color="sky_slab", name="pancake")
    K.move(sl, rot=(3.5, -5.5, 2), loc=(0.5, 0, 18.6))
    p.append(sl)
    for k in range(4):                     # crushed balcony slabs sticking out of the pile
        b = bx((7.0, 3.4, 0.6), loc=(0, -1.7, 0), color="sky_concrete", b=0.04)
        K.move(b, rot=(random.Random(k).uniform(-25, -8), random.Random(k + 9).uniform(-10, 10), 0),
               loc=(-12 + k * 8, -RD / 2 - 0.2, 17.0 + k % 2))
        p.append(b)
    p += rebar_fan((RW / 2 + 0.3, 0, 18.5), (1, 0, -0.3), 7, seed=83, length=(1, 2.6))
    p += rebar_fan((-RW / 2 - 0.3, 2, 18.0), (-1, 0, -0.2), 6, seed=84, length=(1, 2.6))
    p += rubble_pile(0, -RD / 2 - 2, 14.0, 9, 9, seed=85, rmax=1.4)
    p += rubble_pile(0, 0, 19.5, 10, 8, seed=86, rmax=1.2)
    moss_on(p, [(-6, 3, 19.6), (8, -4, 19.5)], seed=87, size=(4, 3, 0.25))
    ex(p, "Sky_Resi_Mid_Collapsed", "Pancake-collapsed residential segment, 32 x 24, ~21 studs tall: intact lower storey, the "
       "upper storey crushed to ~4 studs under a fallen slab tilted on the wreckage, balcony slabs bent out of the pile, rebar "
       "fans and rubble. Caps a stack (snaps on a Mid at its bottom); the slab top is a walkable ramp.", roblox=RB)


def resi_base():
    rnd = random.Random(90)
    p = []
    floor_plate(p, RW + 2, RD + 2, 0, None, color="sky_concrete_old", seed=90)
    for si, sd in enumerate(sides(RW, RD)):
        L = sd["L"]
        o = []
        nb = int(L / 8)
        for i in range(nb + 1):                                        # shopfront piers
            x = -L / 2 + i * 8
            o.append(bx((1.4, 1.4, 12.0), loc=(x + (0.7 if i == 0 else (-0.7 if i == nb else 0)), 0.0, 7.0), color="sky_waterline", b=0.05))
        o.append(bx((L, 1.2, 2.6), loc=(0, 0.0, 11.7), color="sky_concrete", b=0.05))     # fascia (blank, no text)
        o.append(bx((L + 0.8, 1.8, 0.4), loc=(0, -0.4, 10.2), color="sky_concrete", b=0.03))  # ledge over the shops
        for i in range(nb):
            xc = -L / 2 + (i + 0.5) * 8
            if sd["k"] == "E" and i == 1:                              # stair entrance
                frame4(o, xc, 5.0, 4.0, 8.0, 0.25, 0.5, 0.2, "sky_frame_dark")
                d = bx((1.8, 0.15, 7.6), loc=(0.9, 0, 0), color="sky_shutter", b=0.02)
                K.move(d, rot=(0, 0, -55), loc=(xc - 1.8, 0.2, 4.9))
                o.append(d)
                o.append(bx((6.0, 2.5, 0.35), loc=(xc, -1.3, 9.4), color="sky_concrete", b=0.03))
                continue
            st = rnd.choice(["down", "half", "gone", "half"])
            o.append(bx((6.4, 0.3, 1.0), loc=(xc, -0.2, 9.0), color="sky_shutter", b=0.02))   # shutter box
            if st == "down":
                o.append(EA.corrugated(6.4, 7.6, "sky_shutter", pitch=0.8, depth=0.1, loc=(xc, 0.0, 4.8)))
            elif st == "half":
                o.append(EA.corrugated(6.4, 3.4, "sky_shutter", pitch=0.8, depth=0.1, loc=(xc, 0.0, 6.9)))
                pane_local(o, xc, 3.6, 6.2, 5.0, rnd.choice(["gone", "shard", "crack"]), "sky_glass_grime", y=0.6, seed=si * 9 + i)
            else:
                sh = EA.corrugated(6.4, 7.6, "sky_shutter", pitch=0.8, depth=0.1, loc=(0, 0, 0))
                K.move(sh, rot=(rnd.uniform(-40, -20), 0, rnd.uniform(-8, 8)), loc=(xc, -2.0, 2.6))
                o.append(sh)
            if rnd.random() < 0.5:                                    # awning frame with torn canvas
                for x in (xc - 3, xc + 3):
                    o.append(nob(tube([(x, 0, 9.0), (x, -3.2, 8.0)], radius=0.07, color="sky_rail", segs=5)))
                o.append(nob(tube([(xc - 3, -3.2, 8.0), (xc + 3, -3.2, 8.0)], radius=0.07, color="sky_rail", segs=5)))
                cv = sheet(5.8, 3.0, nx=6, ny=5, thickness=0.04, color=rnd.choice(["cloth_red", "canvas", "cloth_green"]),
                           shape=lambda u, v: (0.0, -v * 2.8 + 0.25 * math.sin(u * 7) * v, 0.9 * v - 0.6 * v * v))
                K.move(cv, loc=(xc + rnd.uniform(-0.2, 0.2), -0.1, 9.0))
                o.append(cv)
        p += place(sd, o)
    p.append(bx((RW - 2, RD - 2, 0.1), loc=(0, 0, 1.06), color="mud", b=0))
    core_walls(p, None, 0, 2.0, 8, 8, 1.0, 12, door=(0, -1))
    for x in (-8.0, 8.0):
        p.append(bx((0.5, RD - 6, 12), loc=(x, 1.5, 7.0), color="sky_concrete_old", b=0.03))
    p += rubble_pile(-10, -5, 1.0, 3, 6, seed=91)
    p.append(EA.ash_drift((6, -4, 1.0), (6, 4, 0.3), seed=92, color="mud"))
    floor_plate(p, RW, RD, ST, None, seed=93)
    resi_storey(p, ST, None, 0.35, seed=94)
    ex(p, "Sky_Resi_Base", "Residential tower base, 32 x 24 (34 x 26 pavement slab), 2 storeys, snap height 26: ground-floor "
       "shops with rusted roller shutters (down, half-raised, torn off), blank fascia, torn awnings, stair entrance on +X; "
       "first balcony storey above. Waterline stain on the shop piers. Ledge over the shops at z 10.", roblox=RB)


def resi_roof(p, z, seed=0, broken=False, dmg=None):
    rnd = random.Random(seed)
    for sd in sides(RW, RD):
        o = []
        hrun(o, sd, dmg, -sd["L"] / 2, sd["L"] / 2, z + 1.6, 0.6, 1.4, 0.3, "sky_plaster", b=0.03, seed=seed + sd["rot"])
        p += place(sd, o)
    hut = [bx((8, 7, 4.5), loc=(0, 0, 2.25), color="sky_plaster", b=0.05), bx((8.6, 7.6, 0.4), loc=(0, 0, 4.7), color="sky_concrete", b=0.03),
           bx((2.4, 0.2, 3.6), loc=(-1.5, -3.55, 1.8), color="sky_shutter", b=0.02)]
    tank = [nob(cyl(1.9, 4.0, loc=(0, 0, 4.6), color="sky_ac", segs=16)), nob(cyl(2.0, 0.3, loc=(0, 0, 6.7), color="sky_rail", segs=16))]
    for sx in (-1, 1):
        for sy in (-1, 1):
            tank.append(bx((0.25, 0.25, 2.6), loc=(sx * 1.3, sy * 1.3, 1.3), color="sky_rail", b=0))
    tank2 = [dup(o) for o in tank]
    xf(tank2, loc=(5, 0, 0))
    tank += tank2
    if not broken:
        p += xf(hut, loc=(-8, 3, z))
        p += xf(tank, loc=(5, 5, z))
    else:
        p += xf(hut, rot=(0, 9, 4), loc=(-9, 3, z - 0.6))
        xf(tank, rot=(0, 78, 15), loc=(8, -2, z + 2.0))
        p += tank
    for k in range(3):                     # TV antennas
        x, y = rnd.uniform(-12, 12), rnd.uniform(-9, -2)
        h = rnd.uniform(4, 7)
        m = [nob(cyl(0.07, h, loc=(0, 0, h / 2), color="sky_rail", segs=5))]
        for j in range(3):
            m.append(nob(cyl(0.04, 2.0 - j * 0.4, loc=(0, 0, h - 0.4 - j * 0.6), rot=(0, 90, 0), color="sky_rail", segs=4)))
        xf(m, rot=((rnd.uniform(20, 70) if broken and k else 0), 0, rnd.uniform(0, 180)), loc=(x, y, z))
        p += m
    for k in range(2):                     # solar water heaters
        x = -12 + k * 6
        p.append(bx((3.2, 2.0, 0.15), loc=(x, -6.5, z + 1.6), rot=(35, 0, 0), color="sky_glass_grime", b=0))
        p.append(nob(cyl(0.45, 3.2, loc=(x, -5.5, z + 2.4), rot=(0, 90, 0), color="sky_ac", segs=10)))
        for sx in (-1.4, 1.4):
            p.append(bx((0.1, 0.1, 1.8), loc=(x + sx, -6.0, z + 0.9), color="sky_rail", b=0))
    for x in (6.0, 12.0):                  # washing line with sheets
        p.append(nob(cyl(0.07, 5.0, loc=(x, -8.5, z + 2.5), color="sky_rail", segs=5)))
    p.append(nob(tube(EA.catenary((6, -8.5, z + 4.8), (12, -8.5, z + 4.8), 0.4, n=8), radius=0.03, color="plastic_white", segs=4)))
    for x in (7.5, 10.0):
        p.append(EA.hanging_strip((x, -8.5, z + 4.6), 2.4, 1.6, rnd.choice(["cloth_white", "canvas"]), seed=int(x)))
    moss_on(p, [(rnd.uniform(-12, 12), rnd.uniform(-8, 8), z) for _ in range(3)], seed=seed, size=(4, 3, 0.25))
    p.append(EA.ash_drift((2, 6, z), (6, 4, 0.3), seed=seed, color="sky_ash"))


def resi_top(broken=False):
    seed = 100 if not broken else 110
    p = []
    dmg = Damage([Bite((-RW / 2, -RD / 2, 13), (13, 9, 8), seed=seed)]) if broken else None
    floor_plate(p, RW, RD, 0, None, seed=seed)
    resi_storey(p, 0, dmg, 0.2 if not broken else 0.85, seed=seed, hang=0.4 if broken else 0.0)
    floor_plate(p, RW, RD, ST, dmg, seed=seed + 1)
    resi_roof(p, ST + 1.0, seed=seed, broken=broken, dmg=dmg)
    if broken:
        p += rubble_pile(-10, -6, 1.0, 4, 9, seed=seed + 2, rmax=1.4)
        name, notes = "Sky_Resi_Top_Broken", ("Broken residential roof segment, 32 x 24: one balcony storey and the roof with "
                                              "a corner caved in, water tanks toppled off their stand, bent TV antennas, "
                                              "stair hut slumped. Snaps on a Mid at its bottom (caps the stack).")
    else:
        name, notes = "Sky_Resi_Top_Crown", ("Residential roof segment, 32 x 24, ~22 studs: one balcony storey plus roof with "
                                             "parapet, stair hut, twin water tanks on a steel stand, TV antennas, solar water "
                                             "heaters, washing line with sheets, moss. Snaps on a Mid at its bottom.")
    ex(p, name, notes, roblox=RB)


def resi_top_crown():
    resi_top(False)


def resi_top_broken():
    resi_top(True)


# =====================================================================================================
# ART-DECO STEPPED TOWER  (40 x 40 base & setback, 32 x 32 shaft, stepped crown; 4-stud piers)
# =====================================================================================================
def chevron(o, x, y, z, w=2.2, h=1.4, t=0.15, color="sky_deco_bronze"):
    """Stepped chevron relief (flat-face toward -y) centred at (x, y, z)."""
    out = [(-w / 2, -h / 2), (0, h / 2 - 0.45), (w / 2, -h / 2), (w / 2, -h / 2 + 0.45), (0, h / 2), (-w / 2, -h / 2 + 0.45)]
    s = slab(out, t, color=color, name="chev")
    K.move(s, rot=(90, 0, 0), loc=(x, y, z))
    o.append(nob(s))


def deco_storey(p, z0, W, dmg=None, level=0.12, seed=0, sills=True):
    rnd = random.Random(seed)
    for si, sd in enumerate(sides(W, W)):
        L = sd["L"]
        nb = int(round(L / 4))
        o = []
        hrun(o, sd, dmg, -L / 2 - 0.5, L / 2 + 0.5, z0 + 0.55, 1.6, 1.1, -0.6, "sky_limestone_plain", b=0.04, seed=seed + si)  # stringcourse
        for i in range(1, nb):
            x = -L / 2 + i * 4
            vmember(o, sd, dmg, x, -0.5, z0 + 1.1, z0 + 13.0, 1.3, 1.1, "sky_limestone", b=0.04, seed=seed + i + si * 30, bent=0,
                    rebar_n=1)
        sts = pane_states(nb, level, rnd)
        for i in range(nb):
            xc = -L / 2 + (i + 0.5) * 4
            if gone_at(sd, dmg, xc, 0, z0 + 6):
                continue
            if i in (0, nb - 1):
                continue                                         # behind the corner piers
            o.append(bx((2.7, 0.5, 2.2), loc=(xc, 0.3, z0 + 2.2), color="sky_deco_spandrel", b=0))
            chevron(o, xc, 0.0, z0 + 2.2)
            if sills:
                o.append(bx((2.9, 1.0, 0.25), loc=(xc, -0.35, z0 + 3.4), color="sky_limestone_plain", b=0))
            o.append(bx((2.7, 0.3, 0.3), loc=(xc, 0.35, z0 + 12.6), color="sky_deco_bronze", b=0))
            o.append(bx((0.16, 0.3, 9.1), loc=(xc, 0.3, z0 + 7.95), color="sky_deco_bronze", b=0))
            o.append(bx((2.7, 0.3, 0.16), loc=(xc, 0.3, z0 + 9.3), color="sky_deco_bronze", b=0))
            pane_local(o, xc, z0 + 6.4, 2.7, 5.8, sts[i], "sky_glass_deco", y=0.45, seed=seed * 7 + i + si * 13)
            pane_local(o, xc, z0 + 10.9, 2.7, 3.1, "ok" if sts[i] == "ok" else "gone", "sky_glass_deco", y=0.45, seed=seed + i)
        p += place(sd, o)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 1.0), sy * (W / 2 - 1.0)
            vmember(p, None, dmg, x, y, z0 + 1.1, z0 + 13.0, 3.0, 3.0, "sky_limestone", b=0.05, seed=seed + int(x), bent=0, rebar_n=3)
            vmember(p, None, dmg, x + sx * 0.6, y + sy * 0.6, z0 + 1.1, z0 + 13.0, 2.4, 2.4, "sky_limestone_plain", b=0.04,
                    seed=seed + int(y), bent=0)


def deco_interior(p, z0, W, dmg=None, seed=0, props=True):
    core_walls(p, dmg, 0, 1.5, 10, 9, z0 + 1, 12, door=(0, -1), seed=seed, color="sky_concrete_old")
    for (x, y) in ((-W / 4, -W / 4), (W / 4, -W / 4), (-W / 4, W / 4), (W / 4, W / 4)):
        column(p, dmg, x, y, z0 + 1, 12, 1.6, "sky_concrete_old", seed=seed + int(x * y))
    if props:
        office_props(p, z0 + 1.0, seed=seed, n_desk=1, area=W / 2 - 5, dmg=dmg)


def gargoyle(o, x, y, z, ang, color="sky_limestone_plain"):
    """Blocky art-deco eagle / gargoyle on a corner plinth, looking outward along ang (degrees)."""
    g = [bx((2.2, 2.2, 1.0), loc=(0, 0, 0.5), color="sky_limestone", b=0.05),
         box((1.2, 1.6, 2.2), loc=(0, -0.2, 2.1), color=color, bevel=0.15, segments=1, taper=(0.8, 0.7)),
         box((0.8, 1.0, 0.8), loc=(0, -1.0, 3.3), color=color, bevel=0.1, segments=1),
         bx((0.3, 0.7, 0.35), loc=(0, -1.6, 3.15), rot=(25, 0, 0), color="sky_deco_bronze", b=0.03)]
    for sx in (-1, 1):
        wing = [(0, 0), (1.6, -0.3), (2.2, 0.6), (1.9, 1.4), (1.5, 1.2), (1.2, 2.0), (0.8, 1.7), (0.3, 2.2), (0, 1.4)]
        s = slab([(sx * a, b) for a, b in wing], 0.3, color=color, name="wing")
        K.move(s, rot=(90, 0, 0), loc=(sx * 0.4, 0.1, 1.5))
        g.append(nob(s))
    o += xf(g, rot=(0, 0, ang), loc=(x, y, z))


def deco_terrace(p, z, W, seed=0, gargoyles=True):
    """Stepped-merlon parapet around a W x W terrace at height z, corner gargoyles, urns."""
    rnd = random.Random(seed)
    for sd in sides(W, W):
        L = sd["L"]
        o = []
        o.append(bx((L, 0.8, 1.6), loc=(0, 0.4, z + 0.8), color="sky_limestone_plain", b=0.04))
        n = int(L / 4)
        for i in range(1, n):
            x = -L / 2 + i * 4
            h = 1.6 if i % 2 else 0.9
            o.append(bx((1.4, 1.0, h), loc=(x, 0.4, z + 1.6 + h / 2), color="sky_limestone", b=0.04))
        o.append(nob(lathe([(0.0, 0.0), (0.5, 0.0), (0.35, 0.3), (0.75, 0.9), (0.6, 1.5), (0.35, 1.6), (0.0, 1.6)],
                           loc=(L / 4, -1.2, z), color="sky_limestone_plain", segs=12)))
        p += place(sd, o)
    if gargoyles:
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            gargoyle(p, sx * (W / 2 - 1.3), sy * (W / 2 - 1.3), z, math.degrees(math.atan2(sy, sx)) + 90)


def deco_segment(W, dmg=None, level=0.12, seed=0):
    p = []
    for k in range(2):
        floor_plate(p, W, W, k * ST, dmg, seed=seed + k)
        deco_storey(p, k * ST, W, dmg, level, seed + k * 10)
        deco_interior(p, k * ST, W, dmg, seed + k * 20)
    return p


def deco_base():
    rnd = random.Random(120)
    p = []
    W = 40.0
    p.append(bx((W + 2, W + 2, 1.0), loc=(0, 0, 0.5), color="sky_granite_light", b=0.05))
    for si, sd in enumerate(sides(W, W)):
        L = sd["L"]
        o = []
        o.append(bx((L + 0.8, 1.6, 3.0), loc=(0, -0.4, 2.0), color="sky_granite_wl", b=0.06))       # granite plinth
        o.append(bx((L + 1.2, 2.0, 0.8), loc=(0, -0.5, 12.4), color="sky_limestone_plain", b=0.05))  # cornice ledge
        nb = int(L / 4)
        for i in range(1, nb):
            x = -L / 2 + i * 4
            if sd["k"] == "S" and abs(x) < 7:
                continue
            o.append(bx((1.5, 1.4, 9.0), loc=(x, -0.5, 8.0), color="sky_limestone", b=0.04))
        for i in range(nb):
            xc = -L / 2 + (i + 0.5) * 4
            if sd["k"] == "S" and abs(xc) < 7:
                continue
            if i in (0, nb - 1):
                continue
            frame4(o, xc, 7.6, 2.6, 8.4, 0.2, 0.3, 0.3, "sky_deco_bronze")
            pane_local(o, xc, 7.6, 2.3, 8.0, rnd.choice(["ok", "gone", "crack", "shard", "gone"]), "sky_glass_deco", y=0.35, seed=si * 50 + i)
        if sd["k"] == "S":          # grand portal: three receding stepped frames, bronze doors, sunburst grille
            for k in range(3):
                w, h, y = 12.0 - k * 1.6, 12.0 - k * 1.0, -1.2 + k * 0.9
                o.append(bx((1.0, 1.0, h), loc=(-w / 2, y, 1.0 + h / 2), color="sky_limestone", b=0.04))
                o.append(bx((1.0, 1.0, h), loc=(w / 2, y, 1.0 + h / 2), color="sky_limestone", b=0.04))
                o.append(bx((w + 1.0, 1.0, 1.0), loc=(0, y, 1.0 + h - 0.5), color="sky_limestone", b=0.04))
            for sx in (-1, 1):
                o.append(EA.fluted(0.55, 0.5, 1.0, 10.0, "sky_limestone_plain", flutes=10, depth=0.06, loc=(sx * 6.9, -1.9, 0)))
            o.append(bx((7.0, 0.4, 0.4), loc=(0, 1.4, 8.7), color="sky_deco_bronze", b=0.02))
            for sx in (-1, 1):                                                  # door leaves (one ajar)
                lf = [bx((1.7, 0.2, 7.4), loc=(-sx * 0.85, 0, 0), color="sky_deco_bronze", b=0.02)]
                for kk in range(4):
                    lf.append(bx((1.3, 0.12, 1.4), loc=(-sx * 0.85, -0.12, -2.7 + kk * 1.8), color="sky_frame_dark", b=0.01))
                xf(lf, rot=(0, 0, (35 if sx > 0 else 0)), loc=(sx * 3.4, 1.4, 4.7))
                o += lf
            o.append(bx((3.4 * 2, 0.3, 7.6), loc=(0, 1.7, 4.8), color="soot", b=0))
            for k in range(9):                                                 # sunburst over the doors
                a = math.radians(15 + k * 18.75)
                r = bx((0.15, 0.12, 2.6), loc=(0, 0, 1.3), color="sky_deco_bronze", b=0)
                K.move(r, rot=(0, math.degrees(a) - 90, 0), loc=(0, 1.3, 8.9))
                o.append(r)
            o.append(nob(cyl(3.0, 0.15, loc=(0, 1.35, 8.9), rot=(90, 0, 0), color="sky_frame_dark", segs=20)))
            for s in range(3):
                o.append(bx((12.0, 1.2, 0.33), loc=(0, -2.2 - s * 1.2, 0.85 - s * 0.33), color="sky_granite_light", b=0.03))
        p += place(sd, o)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.append(bx((3.2, 3.2, 12.0), loc=(sx * (W / 2 - 1.0), sy * (W / 2 - 1.0), 7.0), color="sky_granite_wl", b=0.06))
    # lobby: lift bank, a fallen chandelier
    core_walls(p, None, 0, 6, 12, 8, 1.0, 12, door=(0, 1), color="sky_limestone_plain")
    for k in range(3):
        p.append(bx((2.2, 0.12, 6.0), loc=(-3.5 + k * 3.5, 1.95, 4.0), color="sky_deco_bronze", b=0.01))
    ch = [nob(lathe([(0.0, 0.0), (1.6, 0.4), (2.2, 1.2), (1.6, 1.8), (0.4, 2.4), (0.0, 2.6)], color="sky_deco_bronze", segs=14))]
    for k in range(8):
        a = TAU * k / 8
        ch.append(nob(tube([(math.cos(a) * 1.6, math.sin(a) * 1.6, 0.4), (math.cos(a) * 2.8, math.sin(a) * 2.8, 1.4)], radius=0.08,
                           color="sky_deco_bronze", segs=4)))
        ch.append(nob(ico(0.25, loc=(math.cos(a) * 2.8, math.sin(a) * 2.8, 1.55), color="glass_amber", subdiv=1)))
    xf(ch, rot=(0, 28, 0), loc=(-3, -6, 1.6))
    p += ch
    p += EA.chain((-2.4, -6.2, 4.0), (0, -4, 12.4), sag=0.8, links=18, r=0.08, color="sky_deco_bronze")
    p += rubble_pile(4, -8, 1.0, 4, 8, seed=121)
    p.append(EA.ash_drift((-8, 4, 1.0), (8, 6, 0.4), seed=122, color="sky_ash"))
    floor_plate(p, W, W, ST, None, seed=123)
    deco_storey(p, ST, W, None, 0.3, seed=124)
    deco_interior(p, ST, W, None, seed=125)
    ex(p, "Sky_Deco_Base", "Art-deco tower base, footprint 40 x 40 (42 x 42 plinth), 2 storeys, snap height 26 "
       "(Sky_Deco_Mid_Setback, or another 40-wide storey, sits on top). Granite plinth with waterline stain, limestone piers, "
       "grand stepped portal with fluted pilasters, bronze doors and a sunburst grille, bronze display windows, cornice ledge "
       "at z 12, lobby lift bank and a fallen chandelier.", roblox=RB)


def deco_mid_setback():
    p = []
    W0, W1 = 40.0, 32.0
    floor_plate(p, W0, W0, 0, None, seed=130)
    deco_storey(p, 0, W0, None, 0.2, seed=131)
    deco_interior(p, 0, W0, None, seed=132)
    floor_plate(p, W0, W0, ST, None, seed=133)
    deco_terrace(p, ST + 1.0, W0, seed=134)
    deco_storey(p, ST, W1, None, 0.2, seed=135)
    deco_interior(p, ST, W1, None, seed=136, props=False)
    moss_on(p, [(-17, 6, ST + 1.0), (10, -17.5, ST + 1.0), (17, 12, ST + 1.0)], seed=137, size=(3, 2, 0.25))
    p.append(EA.ash_drift((-12, -17, ST + 1.0), (5, 2.5, 0.3), seed=138, color="sky_ash"))
    ex(p, "Sky_Deco_Mid_Setback", "Art-deco setback segment, 2 storeys, snap height 26: lower storey 40 x 40 (snaps on "
       "Sky_Deco_Base), terrace at z 14 with stepped-merlon parapet, urns and four blocky deco gargoyles on the corners, upper "
       "storey 32 x 32 (Sky_Deco_Mid_* stack on it). The terrace is a parkour landing.", roblox=RB)


def deco_mid_intact():
    p = deco_segment(32.0, None, 0.12, seed=140)
    ex(p, "Sky_Deco_Mid_Intact", "Art-deco shaft segment, 2 storeys, 32 x 32, snap height 26: limestone piers every 4 studs "
       "with stepped corner piers, recessed bronze-framed windows, chevron spandrel panels, stone sills and stringcourses "
       "(handholds and ledges), lift core inside.", roblox=RB)


def deco_mid_damaged():
    dmg = Damage([Bite((-16, -16, 20), (12, 12, 11), seed=14), Bite((16, 6, 5), (3, 6, 5), seed=15)])
    p = deco_segment(32.0, dmg, 0.85, seed=150)
    p += rubble_pile(-8, -9, 1.0, 3, 8, seed=151, colors=("sky_limestone_plain", "sky_rubble"))
    p += rubble_pile(-6, -4, 14.0, 3, 5, seed=152, colors=("sky_limestone_plain", "sky_rubble"))
    ex(p, "Sky_Deco_Mid_Damaged", "Damaged art-deco segment, 2 storeys, 32 x 32, snap height 26: the -X/-Y corner blasted out "
       "across both floors (broken piers with rebar, bitten slabs), a breach low on the +X face, most windows gone.", roblox=RB)


def deco_mid_sheared():
    dmg = Damage([Shear(18.5, gx=-0.25, gy=0.18, amp=1.4, seed=16)])
    p = deco_segment(32.0, dmg, 0.6, seed=160)
    up = slab(jag_poly([(-10, -8), (9, -9), (10, 8), (-9, 9)], 0.9, seed=161), 1.0, color="sky_slab", name="fallen")
    K.move(up, rot=(-12, -14, 0), loc=(3, -2, 17.5))
    p.append(up)
    p += rebar_fan((10, -4, 18.5), (0.6, -1, 0.4), 6, seed=162)
    p += rubble_pile(0, 4, 14.0, 7, 10, seed=163, colors=("sky_limestone_plain", "sky_rubble"), rmax=1.3)
    ex(p, "Sky_Deco_Mid_Sheared", "Sheared art-deco segment, 32 x 32, ~13-24 studs: upper storey broken off along a sloping "
       "jagged line, slab from above collapsed onto it, rebar, rubble. Caps a stack (snap height 26 below).", roblox=RB)


def deco_top(broken=False):
    seed = 170 if not broken else 180
    rnd = random.Random(seed)
    p = []
    dmg = Damage([Shear(23.0, gx=0.3, gy=0.0, amp=1.5, seed=seed)]) if broken else None
    floor_plate(p, 32, 32, 0, None, seed=seed)
    deco_storey(p, 0, 32, None, 0.2 if not broken else 0.7, seed=seed + 1)
    deco_interior(p, 0, 32, None, seed=seed + 2, props=not broken)
    floor_plate(p, 32, 32, ST, None, seed=seed + 3)
    deco_terrace(p, ST + 1.0, 32, seed=seed + 4, gargoyles=True)
    deco_storey(p, ST, 24, dmg, 0.3 if not broken else 0.8, seed=seed + 5, sills=True)
    floor_plate(p, 24, 24, 2 * ST, dmg, seed=seed + 6)
    lantern = []
    z = 2 * ST + 1.0
    lantern.append(bx((16, 16, 1.2), loc=(0, 0, z + 0.6), color="sky_limestone_plain", b=0.05))
    for sd in sides(16, 16):
        o = []
        for k in range(5):                                    # arched openings between slender piers
            x = -8 + k * 4
            o.append(bx((1.2, 1.2, 8.0), loc=(x, 0, z + 5.2), color="sky_limestone", b=0.04))
        for k in range(4):
            o.append(nob(torus(1.4, 0.3, loc=(-6 + k * 4, 0, z + 9.2), rot=(90, 0, 0), color="sky_limestone_plain", seg=10, seg2=5, arc=180)))
        o.append(bx((16.4, 1.4, 1.2), loc=(0, 0, z + 10.6), color="sky_limestone_plain", b=0.04))
        lantern += place(sd, o)
    for k, s in enumerate((13.0, 10.0, 7.0)):                  # stepped pyramid roof in verdigris copper
        lantern.append(bx((s, s, 2.0), loc=(0, 0, z + 12.2 + k * 2.0), color="sky_verdigris", b=0.08))
    for k in range(16):                                        # sunburst fins
        a = TAU * k / 16
        f = slab([(0, 0), (2.2, 0), (0.4, 5.5), (0, 5.5)], 0.25, color="sky_deco_bronze", name="fin")
        K.move(f, rot=(90, 0, 0))
        K.move(f, rot=(0, 0, math.degrees(a)), loc=(math.cos(a) * 3.0, math.sin(a) * 3.0, z + 13.0))
        lantern.append(nob(f))
    lantern.append(nob(lathe([(1.2, 0.0), (0.9, 2.0), (0.6, 2.4), (0.6, 3.0), (0.25, 3.4), (0.15, 12.0), (0.0, 13.5)],
                             loc=(0, 0, z + 18.0), color="sky_deco_bronze", segs=12)))
    if not broken:
        p += lantern
        name = "Sky_Deco_Top_Crown"
        notes = ("Art-deco stepped crown, snaps on a 32 x 32 Mid at its bottom: last 32-wide storey, gargoyle terrace at z 14, "
                 "24 x 24 setback storey, 16 x 16 arcaded lantern with a stepped verdigris-copper roof, bronze sunburst fins "
                 "and a needle spire (top ~z 59).")
    else:
        xf(lantern, loc=(0, 0, -z))
        xf(lantern, rot=(0, 74, 25), loc=(-4.0, 9.0, ST + 9.5))
        p += lantern
        p += rubble_pile(6, -4, ST + 1.0, 8, 12, seed=seed, colors=("sky_limestone_plain", "sky_rubble"), rmax=1.4)
        p += rebar_fan((10, 0, 22), (1, 0, 0.5), 6, seed=seed + 7)
        name = "Sky_Deco_Top_Broken"
        notes = ("Broken art-deco crown, snaps on a 32 x 32 Mid: the 24 x 24 setback storey sheared on a slant and the "
                 "arcaded lantern with its spire toppled sideways across the gargoyle terrace, overhanging the edge.")
    ex(p, name, notes, roblox=RB)


def deco_top_crown():
    deco_top(False)


def deco_top_broken():
    deco_top(True)



BUILDERS = [("Sky_Glass_Base", glass_base), ("Sky_Glass_Mid_Intact", glass_mid_intact),
            ("Sky_Glass_Mid_Damaged", glass_mid_damaged), ("Sky_Glass_Mid_Sheared", glass_mid_sheared),
            ("Sky_Glass_Top_Crown", glass_top_crown), ("Sky_Glass_Top_Broken", glass_top_broken),
            ("Sky_Resi_Base", resi_base), ("Sky_Resi_Mid_Intact", resi_mid_intact), ("Sky_Resi_Mid_Damaged", resi_mid_damaged),
            ("Sky_Resi_Mid_Collapsed", resi_mid_collapsed), ("Sky_Resi_Top_Crown", resi_top_crown),
            ("Sky_Resi_Top_Broken", resi_top_broken),
            ("Sky_Deco_Base", deco_base), ("Sky_Deco_Mid_Setback", deco_mid_setback), ("Sky_Deco_Mid_Intact", deco_mid_intact),
            ("Sky_Deco_Mid_Damaged", deco_mid_damaged), ("Sky_Deco_Mid_Sheared", deco_mid_sheared),
            ("Sky_Deco_Top_Crown", deco_top_crown), ("Sky_Deco_Top_Broken", deco_top_broken)]

if __name__ == "__main__":
    prune_manifest(BUILDERS)
    K.run_batch(BUILDERS)
