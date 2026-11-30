"""AFTERSKY - Environment/Skyscrapers, modular tower kits part B:
  * Brutalist block (40 x 32, deep board-formed concrete coffers on an 8-stud grid)
  * Steel-frame tower burnt to its skeleton (32 x 32, 8-stud column grid)
  * Twisted supertall landmark spire (36-stud rounded-square plan, twists 3 degrees per storey)
Every segment is centred on X/Y with its bottom at z=0; storeys are 13 studs (slab z 0-1).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/skyscrapers_modular_b.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skyscrapers_lib import *

RB = "Anchored. Tower module: stack segments by the snap height in notes. Broken panes and breaches are open (players can climb in)."
D("sky_brut_wl", "sky_wall", "77746c", style="board", streak=0.7, water=6.5)


# =====================================================================================================
# BRUTALIST BLOCK  (40 x 32, 8-stud coffers)
# =====================================================================================================
BW, BD = 40.0, 32.0


def brut_storey(p, z0, dmg=None, level=0.12, seed=0, W=BW, Dp=BD, fins=True):
    rnd = random.Random(seed)
    for si, sd in enumerate(sides(W, Dp)):
        L = sd["L"]
        nb = int(round(L / 8))
        o = []
        hrun(o, sd, dmg, -L / 2, L / 2, z0 + 1.8, 2.0, 3.6, -0.6, "sky_brut", step=8, seed=seed + si)       # spandrel beam
        hrun(o, sd, dmg, -L / 2, L / 2, z0 + 12.1, 2.0, 1.8, -0.6, "sky_brut", step=8, seed=seed + si + 5)   # head beam
        for i in range(nb + 1):                                                                         # coffer fins
            x = -L / 2 + i * 8
            if i in (0, nb):
                continue
            vmember(o, sd, dmg, x, -0.6, z0 + 3.6, z0 + 11.2, 2.0, 2.0, "sky_brut", seed=seed + i * 7 + si, bent=0, rebar_n=2)
        sts = pane_states(nb, level, rnd)
        for i in range(nb):
            xc = -L / 2 + (i + 0.5) * 8
            if gone_at(sd, dmg, xc, 0.3, z0 + 7.4):
                continue
            sill = bx((6.0, 2.0, 0.5), loc=(0, 0, 0), color="sky_brut_dark", b=0)
            K.move(sill, rot=(-18, 0, 0), loc=(xc, -0.7, z0 + 3.85))
            o.append(sill)
            o.append(bx((0.25, 0.3, 7.6), loc=(xc, 0.45, z0 + 7.4), color="sky_frame_dark", b=0))
            o.append(bx((6.0, 0.3, 0.25), loc=(xc, 0.45, z0 + 9.6), color="sky_frame_dark", b=0))
            pane_local(o, xc, z0 + 7.4, 6.0, 7.6, sts[i], "sky_glass_deco", y=0.5, seed=seed * 3 + i + si * 11)
        if fins and sd["k"] in ("E", "W"):                                                              # brise-soleil
            for x in (-L / 4, 0.0, L / 4):
                vmember(o, sd, dmg, x, -2.6, z0, z0 + ST, 0.8, 3.2, "sky_brut_dark", b=0.03, seed=seed + int(x) + 40, bent=0, rebar_n=2)
        p += place(sd, o)
    for sx in (-1, 1):
        for sy in (-1, 1):
            vmember(p, None, dmg, sx * (W / 2 - 0.4), sy * (Dp / 2 - 0.4), z0, z0 + ST, 2.6, 2.6, "sky_brut", b=0.05,
                    seed=seed + sx * 3 + sy, bent=0, rebar_n=3)


def brut_interior(p, z0, dmg=None, seed=0, props=True):
    core_walls(p, dmg, 0, 2, 12, 8, z0 + 1, 12, door=(0, -1), seed=seed, color="sky_brut_dark")
    for (x, y) in ((-12, -8), (12, -8), (-12, 8), (12, 8)):
        column(p, dmg, x, y, z0 + 1, 12, 2.0, "sky_brut", seed=seed + int(x + y))
    if props:
        office_props(p, z0 + 1.0, seed=seed, n_desk=1, area=12, dmg=dmg)


def brut_segment(dmg=None, level=0.12, seed=0):
    p = []
    for k in range(2):
        floor_plate(p, BW, BD, k * ST, dmg, seed=seed + k, color="sky_slab")
        brut_storey(p, k * ST, dmg, level, seed + k * 10)
        brut_interior(p, k * ST, dmg, seed + k * 20, props=(k == 0))
    return p


def brut_base():
    rnd = random.Random(200)
    p = []
    p.append(bx((BW + 6, BD + 6, 1.0), loc=(0, 0, 0.5), color="sky_concrete_old", b=0.05))
    inset = 5.0
    # pilotis: tapered columns on the building line, recessed glass lobby
    for sd in sides(BW, BD):
        L = sd["L"]
        o = []
        nb = int(L / 8)
        for i in range(nb + 1):
            x = -L / 2 + i * 8
            x += 1.4 if i == 0 else (-1.4 if i == nb else 0)
            o.append(box((3.2, 3.2, 10.5), loc=(x, -0.6, 6.25), color="sky_brut_wl", bevel=0.08, segments=1, taper=(0.8, 0.8)))
        o.append(bx((L + 1.2, 3.0, 2.8), loc=(0, -0.6, 12.4), color="sky_brut", b=0.06))          # transfer beam
        for i in range(1, int((L - 2 * inset) / 4)):
            o.append(bx((0.3, 0.5, 10.0), loc=(-L / 2 + inset + i * 4, inset, 6.0), color="sky_frame_dark", b=0))
        o.append(bx((L - 2 * inset, 0.5, 0.4), loc=(0, inset, 10.8), color="sky_frame_dark", b=0))
        for i in range(int((L - 2 * inset) / 4)):
            xc = -L / 2 + inset + (i + 0.5) * 4
            if sd["k"] == "S" and abs(xc) < 4:
                continue
            pane_local(o, xc, 5.9, 3.7, 9.6, rnd.choice(["ok", "gone", "gone", "crack", "shard"]), "sky_glass_deco", y=inset, seed=sd["rot"] + i)
        p += place(sd, o)
    p.append(bx((BW - 2 * inset, BD - 2 * inset, 1.0), loc=(0, 0, 11.5), color="sky_slab", b=0.04))
    # entrance ramp, heavy canopy, concrete planters with dead shrubs, benches
    p.append(bx((10, 6, 0.7), loc=(0, -BD / 2 - 5.5, 0.35), color="sky_brut_dark", b=0.05))
    p.append(wedge((10, 4, 0.7), loc=(0, -BD / 2 - 10.5, 0.35), rot=(0, 0, 180), color="sky_brut_dark"))
    for x in (-14, 14):
        p.append(bx((5, 3, 2.2), loc=(x, -BD / 2 - 3.5, 2.1), color="sky_brut", b=0.06))
        p.append(EA.ash_drift((x, -BD / 2 - 3.5, 3.2), (4.4, 2.4, 0.3), seed=int(x), color="dirt"))
        for k in range(3):
            p.append(nob(tube([(x + k - 1, -BD / 2 - 3.5, 3.1), (x + k - 1.4, -BD / 2 - 3.8, 4.8), (x + k - 0.6, -BD / 2 - 4.4, 5.8)],
                              radius=[0.12, 0.06, 0.02], color="sky_vine", segs=4, smooth=2)))
    for x in (-6, 6):
        p.append(bx((5, 1.4, 1.3), loc=(x, -BD / 2 - 6.0, 1.35), color="sky_brut", b=0.05))
    core_walls(p, None, 0, 2, 12, 8, 1.0, 10.0, door=(0, -1), color="sky_brut_dark")
    p += rubble_pile(-8, -6, 1.0, 3, 7, seed=201)
    p.append(EA.ash_drift((6, -4, 1.0), (7, 4, 0.3), seed=202, color="mud"))
    floor_plate(p, BW, BD, ST, None, seed=203)
    brut_storey(p, ST, None, 0.2, seed=204)
    brut_interior(p, ST, None, seed=205, props=False)
    ex(p, "Sky_Brut_Base", "Brutalist block base, 40 x 32 (46 x 38 forecourt), 2 storeys, snap height 26: tapered pilotis "
       "on the building line carrying a deep transfer beam, glass lobby recessed 5 studs, entrance ramp, concrete planters "
       "and benches; first coffered storey above. Waterline stain on the pilotis.", roblox=RB)


def brut_mid_intact():
    p = brut_segment(None, 0.12, seed=210)
    moss_on(p, [(-12, -BD / 2 - 1.4, 3.7), (8, BD / 2 + 1.4, 16.7)], seed=211, size=(3, 1.2, 0.2))
    ex(p, "Sky_Brut_Mid_Intact", "Brutalist block segment, 2 storeys, 40 x 32, snap height 26: board-formed concrete coffers "
       "(8 studs wide) with sloped sills, deep spandrel ledges, recessed windows, brise-soleil fins on the short faces, heavy "
       "corner piers, grime streaks.", roblox=RB)


def brut_mid_damaged():
    dmg = Damage([Bite((BW / 2, BD / 2, 20), (14, 11, 11), seed=21), Bite((-6, -BD / 2, 5), (5, 4, 5), seed=22)])
    p = brut_segment(dmg, 0.85, seed=220)
    for i in range(3):                                   # fallen coffer chunks on the slab
        c = bx((5.5, 2.0, 2.6), loc=(0, 0, 0), color="sky_brut", b=0.05)
        K.move(c, rot=(random.Random(i).uniform(-30, 30), random.Random(i + 3).uniform(-20, 20), random.Random(i + 6).uniform(0, 90)),
               loc=(10 + i * 2.5, 6 - i * 3, 2.2))
        p.append(c)
    p += rubble_pile(12, 8, 1.0, 4, 8, seed=223, rmax=1.4)
    ex(p, "Sky_Brut_Mid_Damaged", "Damaged brutalist segment, 2 storeys, 40 x 32, snap height 26: the +X/+Y corner blown out "
       "across both floors (broken coffers, bitten slabs, rebar), a shell hole low on the -Y face, fallen coffer chunks, "
       "most windows gone.", roblox=RB)


def brut_mid_collapsed():
    dmg = Damage([Shear(17.5, gx=-0.22, gy=0.15, amp=1.6, seed=23)])
    p = brut_segment(dmg, 0.7, seed=230)
    up = slab(jag_poly(plan_rect(26, 20), 0.9, seed=231, step=2.5), 1.0, color="sky_slab", name="fallen")
    K.move(up, rot=(-10, 9, 4), loc=(-2, 1, 18.5))
    p.append(up)
    p += rebar_fan((-14, 0, 20), (-1, 0, 0.4), 6, seed=232)
    p += rubble_pile(4, -2, 14.0, 9, 10, seed=233, rmax=1.5)
    ex(p, "Sky_Brut_Mid_Collapsed", "Collapsed brutalist segment, 40 x 32, ~14-24 studs: upper storey sheared along a sloping "
       "jagged line with the slab from above fallen across it. Caps a stack (snap height 26 below).", roblox=RB)


def brut_top(broken=False):
    seed = 240 if not broken else 250
    rnd = random.Random(seed)
    p = []
    dmg = Damage([Bite((-BW / 2, -BD / 2, 14), (14, 10, 7), seed=seed)]) if broken else None
    floor_plate(p, BW, BD, 0, None, seed=seed)
    brut_storey(p, 0, dmg, 0.2 if not broken else 0.8, seed=seed + 1)
    brut_interior(p, 0, dmg, seed=seed + 2, props=False)
    floor_plate(p, BW, BD, ST, dmg, seed=seed + 3)
    zr = ST + 1.0
    for sd in sides(BW, BD):
        o = []
        hrun(o, sd, dmg, -sd["L"] / 2, sd["L"] / 2, zr + 1.0, 1.4, 2.0, -0.2, "sky_brut", step=8, seed=seed + sd["rot"])
        p += place(sd, o)

    def service_tower(x):
        t = [bx((9, 9, 13), loc=(0, 0, 6.5), color="sky_brut", b=0.08), bx((10, 10, 1.0), loc=(0, 0, 13.4), color="sky_brut_dark", b=0.06)]
        for k in range(3):
            t.append(bx((0.8, 0.4, 9.0), loc=(-2.5 + k * 2.5, -4.6, 6.5), color="soot", b=0))           # slit windows
        for k in range(12):
            t.append(nob(cyl(0.05, 1.0, loc=(4.6, 0, 0.8 + k * 1.0), rot=(90, 0, 0), color="sky_rail", segs=4)))
        return xf(t, loc=(x, 4, zr))
    a, b = service_tower(-12), service_tower(12)
    bridge = [bx((15, 3.0, 2.0), loc=(0, 4, zr + 12.0), color="sky_brut", b=0.06)]
    tank = [nob(cyl(3.6, 6.0, loc=(0, 0, 3.0), color="sky_brut", segs=18)), nob(cyl(3.8, 0.5, loc=(0, 0, 6.2), color="sky_brut_dark", segs=18))]
    xf(tank, loc=(6, -8, zr))
    if not broken:
        p += a + b + bridge + tank
        for k in range(3):
            p.append(nob(lathe([(0.3, 0), (0.3, 1.4), (0.9, 1.5), (0.0, 1.9)], loc=(-10 + k * 6, -9, zr), color="sky_rail", segs=10)))
        p.append(nob(cyl(0.08, 8.0, loc=(12, 4, zr + 17.9), color="copper", segs=5)))
        moss_on(p, [(rnd.uniform(-16, 16), rnd.uniform(-12, 12), zr) for _ in range(4)], seed=seed, size=(4, 3, 0.25))
        name = "Sky_Brut_Top_Crown"
        notes = ("Brutalist roof segment, 40 x 32, ~29 studs: last coffered storey plus roof with deep parapet, two concrete "
                 "service towers (slit windows, rung ladders) linked by a bridge, cylindrical concrete water tank, vents, "
                 "lightning rod. Snaps on a Mid at its bottom.")
    else:
        p += b
        xf(a, loc=(12, -4, -zr))
        xf(a, rot=(0, -68, 10), loc=(-6, 2, zr + 2.0))
        p += a
        xf(bridge, rot=(0, 25, 0), loc=(4, 0, -4))
        p += bridge + tank
        p += rubble_pile(-10, -8, 1.0, 5, 10, seed=seed, rmax=1.5)
        p += rebar_fan((-6, -10, 14.5), (-0.5, -1, 0.3), 6, seed=seed + 4)
        name = "Sky_Brut_Top_Broken"
        notes = ("Broken brutalist roof, 40 x 32: a corner caved in through the last storey, one service tower snapped off and "
                 "lying across the roof, the bridge hanging from the other. Snaps on a Mid at its bottom (caps the stack).")
    ex(p, name, notes, roblox=RB)


def brut_top_crown():
    brut_top(False)


def brut_top_broken():
    brut_top(True)


# =====================================================================================================
# BURNT STEEL SKELETON  (32 x 32, columns on an 8-stud grid)
# =====================================================================================================
SW = 32.0
GRID = [-16.0, -8.0, 0.0, 8.0, 16.0]


def icol(p, dmg, x, y, z0, z1, seed=0, color="sky_steel_burnt"):
    """Steel I-column (flanges along X)."""
    for (dx, dy, sx, sy) in ((0, -0.42, 1.0, 0.16), (0, 0.42, 1.0, 0.16), (0, 0, 0.16, 0.7)):
        vmember(p, None, dmg, x + dx, y + dy, z0, z1, sx, sy, color, seed=seed, bent=0.0)


def ibeam_h(p, a, b, color="sky_steel_burnt", d=0.9, w=0.6, sag=0.0):
    """Horizontal I-beam a -> b (top flange at a.z). sag > 0 makes it a drooping, fire-softened beam."""
    a, b = Vector(a), Vector(b)
    if sag > 0:
        pts = EA.catenary(tuple(a - Vector((0, 0, d / 2))), tuple(b - Vector((0, 0, d / 2))), sag, n=6)
        p.append(nob(tube(pts, radius=0.38, color=color, segs=6, flat=1.0)))
        return
    p.append(beam(a, b, w, 0.12, color=color))
    p.append(beam(a - Vector((0, 0, d)), b - Vector((0, 0, d)), w, 0.12, color=color))
    p.append(beam(a - Vector((0, 0, d / 2)), b - Vector((0, 0, d / 2)), 0.1, d, color=color))


def skel_storey(p, z0, dmg=None, seed=0, missing=0.25, hang=0.12, sagp=0.1, deck=True, cladding=0.3):
    rnd = random.Random(seed)
    zt = z0 + ST
    for x in GRID:
        for y in GRID:
            inner = abs(x) < 15 and abs(y) < 15
            if inner and not (abs(x) == 8 and abs(y) == 8):
                continue
            icol(p, dmg, x, y, z0 + 1.0, zt, seed=seed + int(x * 3 + y))
    # beams under the next slab (top flange at zt)
    lines = []
    for y in GRID:
        if abs(y) in (16.0, 8.0):
            for i in range(4):
                lines.append(((GRID[i], y, zt - 0.05), (GRID[i + 1], y, zt - 0.05)))
    for x in GRID:
        if abs(x) in (16.0, 8.0):
            for i in range(4):
                lines.append(((x, GRID[i], zt - 0.05), (x, GRID[i + 1], zt - 0.05)))
    for (a, b) in lines:
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2] - 0.5)
        if dmg and dmg.gone(*m):
            continue
        ibeam_h(p, a, b, sag=(rnd.uniform(1.0, 2.6) if rnd.random() < sagp else 0.0))
    # composite deck panels per 8x8 bay at the bottom of this storey
    if deck:
        for i in range(4):
            for j in range(4):
                cx, cy_ = GRID[i] + 4, GRID[j] + 4
                if abs(cx) < 6 and abs(cy_) < 6:
                    continue                                     # core
                if dmg and dmg.gone(cx, cy_, z0 + 0.5):
                    continue
                r = rnd.random()
                if r < missing:
                    if rnd.random() < 0.5:
                        p.append(EA.corrugated(7.6, 1.6, "sky_deck", pitch=0.9, depth=0.15, loc=(cx, cy_ - 3.2, z0 + 0.2), rot=(80, 0, rnd.uniform(-5, 5))))
                    continue
                pan = [bx((7.8, 7.8, 0.7), loc=(0, 0, 0.55), color="sky_concrete_burnt", b=0), bx((7.8, 7.8, 0.12), loc=(0, 0, 0.12), color="sky_deck", b=0)]
                if r < missing + hang:
                    xf(pan, loc=(0, 3.9, 0))
                    xf(pan, rot=(rnd.uniform(-60, -25), rnd.uniform(-8, 8), 0))
                    xf(pan, loc=(0, -3.9, 0))
                    for k in range(4):
                        p.append(EA.rebar((cx - 3 + k * 2, cy_ - 3.9, z0 + 0.6), (0, -0.2, -1), rnd.uniform(0.8, 1.6), seed=seed + k, color="sky_rebar"))
                p += xf(pan, loc=(cx, cy_, z0))
                if rnd.random() < 0.3 and r >= missing + hang:
                    p.append(EA.ash_drift((cx + rnd.uniform(-2, 2), cy_ + rnd.uniform(-2, 2), z0 + 0.9), (rnd.uniform(3, 5), rnd.uniform(2, 4), 0.25),
                                          seed=seed + i * 4 + j, color="sky_ash"))
    # cross bracing in a few perimeter bays
    for sd in sides(SW, SW):
        if rnd.random() < 0.6:
            i = rnd.randrange(4)
            xa, xb = -16 + i * 8, -8 + i * 8
            pa, pb = to_world(sd, xa + 0.5, -0.0, z0 + 1.2), to_world(sd, xb - 0.5, 0.0, zt - 1.0)
            pc, pd = to_world(sd, xb - 0.5, 0.0, z0 + 1.2), to_world(sd, xa + 0.5, 0.0, zt - 1.0)
            for (u, v) in ((pa, pb), (pc, pd)):
                mm = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2, (u[2] + v[2]) / 2)
                if not (dmg and dmg.gone(*mm)):
                    p.append(beam(u, v, 0.35, 0.35, color="sky_steel_char"))
        # charred cladding panels hanging off the edge beam
        if rnd.random() < cladding:
            x = rnd.uniform(-12, 12)
            wpt = to_world(sd, x, -0.6, zt - 1.0)
            if not (dmg and dmg.gone(*wpt)):
                c = bx((3.6, 0.15, 5.0), loc=(0, 0, -2.5), color=rnd.choice(["sky_steel_char", "sky_spandrel"]), b=0)
                K.move(c, rot=(rnd.uniform(-15, 10), rnd.uniform(-25, 25), sd["rot"]))
                K.move(c, loc=wpt)
                p.append(c)
    core_walls(p, dmg, 0, 0, 10, 10, z0 + 1.0, 12, door=(0, -1), seed=seed, color="sky_concrete_burnt")


def skel_segment(dmg=None, seed=0, **kw):
    p = []
    for k in range(2):
        skel_storey(p, k * ST, dmg, seed + k * 10, **kw)
    return p


def skel_base():
    rnd = random.Random(300)
    p = []
    p.append(bx((SW + 2, SW + 2, 1.0), loc=(0, 0, 0.5), color="sky_concrete_burnt", b=0.05))
    for x in GRID:
        for y in GRID:
            if abs(x) == 16 or abs(y) == 16 or (abs(x) == 8 and abs(y) == 8):
                p.append(bx((1.8, 1.8, 12.0), loc=(x - math.copysign(0.2, x) if x else x, y - math.copysign(0.2, y) if y else y, 7.0),
                            color="sky_concrete_burnt", b=0.05))
    for sd in sides(SW, SW):                       # burnt storefront frames, sagging
        o = []
        for i in range(4):
            xc = -12 + i * 8
            frame4(o, xc, 6.0, 6.0, 9.6, 0.25, 0.35, 0.0, "sky_steel_char")
            if rnd.random() < 0.5:
                pane_local(o, xc, 6.0, 5.6, 9.2, "shard", "sky_glass_grime", y=0.0, seed=sd["rot"] + i)
        o.append(bx((SW, 0.9, 1.6), loc=(0, -0.2, 12.2), color="sky_concrete_burnt", b=0.04))
        p += place(sd, o)
    core_walls(p, None, 0, 0, 10, 10, 1.0, 12, door=(0, -1), color="sky_concrete_burnt")
    floor_plate(p, SW, SW, ST - 0.0, None, color="sky_concrete_burnt", seed=301)
    p += rubble_pile(-8, -9, 1.0, 4, 8, seed=302, colors=("sky_concrete_burnt", "sky_char"))
    p.append(EA.ash_drift((7, 6, 1.0), (10, 8, 0.6), seed=303, color="sky_ash"))
    p.append(EA.ash_drift((-9, 8, 1.0), (7, 5, 0.4), seed=304, color="sky_char"))
    # a melted revolving-door frame
    p.append(nob(torus(3.0, 0.15, loc=(0, -SW / 2 + 2.5, 8.0), color="sky_steel_char", seg=18, seg2=5)))
    for k in range(3):
        a = math.radians(40 + k * 120)
        p.append(beam((0, -SW / 2 + 2.5, 1.0), (math.cos(a) * 2.8, -SW / 2 + 2.5 + math.sin(a) * 2.8, 1.2 + k * 0.4), 0.15, 6.5, color="sky_steel_char"))
    skel_storey(p, ST, None, seed=305, missing=0.15, hang=0.1, deck=False)
    ex(p, "Sky_Skel_Base", "Burnt steel-frame tower base, 32 x 32 (34 x 34 slab), 2 storeys, snap height 26: fire-blackened "
       "concrete podium storey with gutted storefront frames, ash drifts and a melted revolving-door frame, then the first "
       "bare steel storey (I-columns, beams, bracing, charred concrete core).", roblox=RB)


def skel_mid_intact():
    p = skel_segment(None, seed=310, missing=0.2, hang=0.1, sagp=0.08)
    ex(p, "Sky_Skel_Mid_Intact", "Burnt steel skeleton segment, 2 storeys, 32 x 32, snap height 26: steel I-columns on an "
       "8-stud grid, I-beams, X-bracing, composite deck panels (some gone or hanging), charred cladding scraps, ash, gutted "
       "concrete core. Beams and deck edges are climbable.", roblox=RB)


def skel_mid_damaged():
    dmg = Damage([Bite((-16, 16, 20), (13, 13, 12), seed=31)])
    p = skel_segment(dmg, seed=320, missing=0.45, hang=0.2, sagp=0.35, cladding=0.6)
    rnd = random.Random(321)
    for k in range(3):                         # buckled columns, bowed by the heat
        x, y = rnd.choice([(16, -16), (16, 0), (0, -16), (8, -8)])
        pts = [(x, y, 1.0 + k * 13), (x + rnd.uniform(-0.8, 0.8), y + rnd.uniform(0.5, 1.4), 7.0 + k * 13), (x, y, 12.9 + k * 13)]
        if k < 2:
            p.append(nob(tube(pts, radius=0.35, color="sky_steel_char", segs=6, smooth=2)))
    p += rubble_pile(-10, 10, 1.0, 4, 6, seed=322, colors=("sky_concrete_burnt", "sky_char"))
    ex(p, "Sky_Skel_Mid_Damaged", "Damaged burnt skeleton segment, 2 storeys, 32 x 32, snap height 26: the -X/+Y corner "
       "gone, fire-softened sagging beams, bowed columns, most deck panels fallen or hanging.", roblox=RB)


def skel_mid_collapsed():
    dmg = Damage([Shear(18.0, gx=0.3, gy=0.1, amp=1.5, seed=32)])
    p = skel_segment(dmg, seed=330, missing=0.4, hang=0.2, sagp=0.3)
    rnd = random.Random(331)
    for k in range(6):                        # twisted beams from above lying across the wreck
        a = Vector((rnd.uniform(-14, 6), rnd.uniform(-14, 14), 14.5 + rnd.uniform(0, 2)))
        b = a + Vector((rnd.uniform(6, 14), rnd.uniform(-6, 6), rnd.uniform(2, 7)))
        p.append(nob(tube([tuple(a), tuple(a.lerp(b, 0.5) + Vector((0, 0, rnd.uniform(-1, 1.5)))), tuple(b)], radius=0.35,
                          color="sky_steel_burnt", segs=6, smooth=2)))
    p += rubble_pile(-4, 0, 14.0, 8, 8, seed=332, colors=("sky_concrete_burnt", "sky_char"))
    ex(p, "Sky_Skel_Mid_Collapsed", "Collapsed burnt skeleton segment, 32 x 32, ~13-24 studs: upper storey sheared along "
       "a slope, twisted beams from the floors above heaped across the deck. Caps a stack (snap height 26 below).", roblox=RB)


def skel_top(broken=False):
    seed = 340 if not broken else 350
    rnd = random.Random(seed)
    p = []
    dmg = Damage([Shear(9.0, gx=0.35, gy=-0.2, amp=1.4, seed=seed)]) if broken else None
    skel_storey(p, 0, dmg, seed, missing=0.25, hang=0.15)
    if not broken:
        for i in range(4):                                       # roof deck, half burnt through
            for j in range(4):
                if rnd.random() < 0.6 and not (abs(GRID[i] + 4) < 6 and abs(GRID[j] + 4) < 6):
                    p.append(bx((7.8, 7.8, 0.8), loc=(GRID[i] + 4, GRID[j] + 4, ST + 0.4), color="sky_concrete_burnt", b=0))
        # tower-crane mast stub on the roof with a hanging jib piece
        mast = EB.lattice(18.0, w=4.0, h=4.0, bay=2.25, chord_r=0.2, lace_r=0.08, tri=False, color="sky_steel_burnt")
        xf(mast, rot=(0, -90, 0), loc=(2.08, 0, 9.0))
        xf(mast, loc=(8, 8, ST + 0.8))
        p += mast
        jib = EB.lattice(14.0, w=2.6, h=2.6, bay=2.0, chord_r=0.15, lace_r=0.06, tri=True, color="sky_steel_burnt", broken=2.0, seed=seed)
        xf(jib, rot=(0, 35, 200), loc=(4, 4, ST + 16))
        p += jib
        # water tank frame
        for sx in (-1, 1):
            for sy in (-1, 1):
                p.append(bx((0.4, 0.4, 5.0), loc=(-8 + sx * 2, -8 + sy * 2, ST + 3.3), color="sky_steel_char", b=0))
        p.append(nob(cyl(2.8, 3.5, loc=(-8, -8, ST + 7.5), color="sky_steel_burnt", segs=14)))
        name = "Sky_Skel_Top_Crown"
        notes = ("Burnt skeleton crown, 32 x 32: last bare steel storey, roof deck half burnt through, a tower-crane mast stub "
                 "(top ~z 32) with a broken jib piece and a rusted water tank on legs. Snaps on a Mid at its bottom.")
    else:
        for k in range(10):                                     # twisted heap
            a = Vector((rnd.uniform(-14, 14), rnd.uniform(-14, 14), rnd.uniform(9, 12)))
            b = a + Vector((rnd.uniform(-10, 10), rnd.uniform(-10, 10), rnd.uniform(-4, 8)))
            p.append(nob(tube([tuple(a), tuple(a.lerp(b, 0.5) + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 2)))), tuple(b)],
                              radius=0.35, color=rnd.choice(["sky_steel_burnt", "sky_steel_char"]), segs=6, smooth=2)))
        for k in range(3):
            c = bx((7.8, 7.8, 0.8), loc=(0, 0, 0), color="sky_concrete_burnt", b=0)
            K.move(c, rot=(rnd.uniform(-30, 30), rnd.uniform(-30, 30), rnd.uniform(0, 90)), loc=(rnd.uniform(-10, 10), rnd.uniform(-10, 10), 10.0))
            p.append(c)
        p += rubble_pile(0, 0, 1.0, 10, 10, seed=seed, colors=("sky_concrete_burnt", "sky_char"), rmax=1.4)
        name = "Sky_Skel_Top_Broken"
        notes = ("Broken burnt skeleton crown, 32 x 32, ~20 studs: last storey sheared and the frame above collapsed into a "
                 "heap of twisted beams and deck slabs. Snaps on a Mid at its bottom (caps the stack).")
    ex(p, name, notes, roblox=RB)


def skel_top_crown():
    skel_top(False)


def skel_top_broken():
    skel_top(True)


# =====================================================================================================
# TWISTED SUPERTALL SPIRE  (rounded-square plan 36 studs, twists 3 degrees per storey)
# =====================================================================================================
SR = 18.0
TWIST = 3.0 / ST           # degrees per stud
NPL = 28


def rotp(x, y, deg, s=1.0):
    a = math.radians(deg)
    return (s * (x * math.cos(a) - y * math.sin(a)), s * (x * math.sin(a) + y * math.cos(a)))


def spire_storey(p, z0, dmg=None, level=0.08, seed=0, tw=TWIST, scale=lambda z: 1.0, interior=True, plan=None):
    rnd = random.Random(seed)
    plan = plan or plan_super(SR, NPL)
    ang = lambda z: tw * z
    zb, zt = z0 + 1.0, z0 + ST
    # floor plate + sunshade ledge ring
    ring = [rotp(x, y, ang(z0), scale(z0)) for (x, y) in plan]
    if dmg:
        ring, moved = bitten_outline(ring, dmg, z0 + 0.5, 0, 0, seed)
        for i, q in enumerate(moved[:8]):
            d = Vector((q[0], q[1], 0)).normalized()
            p.append(EA.rebar((q[0], q[1], z0 + 0.5), (d.x, d.y, -0.3), rnd.uniform(0.7, 1.8), seed=seed + i, color="sky_rebar"))
    if len(ring) > 2:
        p.append(slab(ring, 1.0, loc=(0, 0, z0 + 0.5), color="sky_slab", name="floor"))
    ledge = [rotp(x, y, ang(z0 + 1.2), scale(z0 + 1.2) * 1.075) for (x, y) in plan]
    if dmg:
        ledge, _ = bitten_outline(ledge, dmg, z0 + 1.2, 0, 0, seed + 1)
    if len(ledge) > 2:
        p.append(nob(slab(ledge, 0.3, loc=(0, 0, z0 + 1.2), color="sky_spire_fin", name="ledge")))
    # twisted mullions and panels
    n = len(plan)
    B = [Vector(rotp(x, y, ang(zb), scale(zb)) + (zb,)) for (x, y) in plan]
    T = [Vector(rotp(x, y, ang(zt), scale(zt)) + (zt,)) for (x, y) in plan]
    S = [Vector(rotp(x, y, ang(zb + 1.4), scale(zb + 1.4)) + (zb + 1.4,)) for (x, y) in plan]
    sts = pane_states(n, level, rnd)
    for i in range(n):
        j = (i + 1) % n
        mid = (B[i] + T[i]) / 2
        if not (dmg and dmg.gone(*mid)):
            up = Vector((B[i].x, B[i].y, 0)).normalized()
            p.append(beam(B[i], T[i], 0.32, 0.75, color="sky_spire_frame", up=tuple(up)))
        c = (B[i] + B[j] + T[i] + T[j]) / 4
        if dmg and dmg.gone(*c):
            continue
        p.append(quad_panel(B[i], B[j], S[j], S[i], 0.3, "sky_spire_frame"))
        st = sts[i]
        if st in ("ok", "crack"):
            p.append(quad_panel(S[i], S[j], T[j], T[i], 0.08, "sky_glass_spire" if (i + seed) % 4 else "sky_glass"))
        elif st == "shard":
            q = S[i].lerp(S[j], rnd.uniform(0.3, 0.7)).lerp(T[i].lerp(T[j], 0.5), rnd.uniform(0.25, 0.5))
            p.append(quad_panel(S[i], S[j], q, q.lerp(S[i], 0.02), 0.08, "sky_glass_spire"))
    if interior:
        zc = dmg.top(0, 0, zb, zt) if dmg else zt
        if zc and zc > zb + 0.5:
            p.append(nob(cyl(6.5, zc - zb, loc=(0, 0, (zb + zc) / 2), color="sky_concrete", segs=16)))
            p.append(bx((3.4, 0.4, 6.5), loc=(0, -6.4, zb + 3.25), color="sky_frame_dark", b=0))
        for k in range(8):
            a = math.radians(45 * k + 22.5 + ang(z0 + 6))
            x, y = math.cos(a) * 12.0 * scale(z0), math.sin(a) * 12.0 * scale(z0)
            column(p, dmg, x, y, zb, 12, 1.3, "sky_concrete", seed=seed + k, rebar_n=3)
        office_props(p, zb, seed=seed, n_desk=1, area=9, dmg=dmg)


def spire_base():
    rnd = random.Random(400)
    p = []
    plan = plan_super(SR, NPL)
    p.append(slab([rotp(x, y, 0, 1.18) for x, y in plan], 1.0, loc=(0, 0, 0.5), color="sky_granite_light"))
    # double-height lobby glass behind a steel diagrid
    zb, zt = 1.0, 24.0
    B = [Vector((x, y, zb)) for (x, y) in plan]
    T = [Vector((x, y, zt)) for (x, y) in plan]
    for i in range(NPL):
        j = (i + 1) % NPL
        st = rnd.choice(["ok", "ok", "gone", "crack", "shard"])
        c = (B[i] + B[j]) / 2
        if c.y < -14 and abs(c.x) < 5:
            continue                                     # entrance
        if st != "gone":
            p.append(quad_panel(B[i], B[j], T[j], T[i], 0.1, "sky_glass_spire" if st != "shard" else "sky_glass"))
        p.append(beam(B[i], T[i], 0.25, 0.5, color="sky_spire_frame", up=tuple(Vector((B[i].x, B[i].y, 0)).normalized())))
    pl2 = plan_super(SR + 1.6, 14)
    for i in range(14):
        for dj in (1, -1):
            a = Vector(pl2[i] + (0.6,))
            b = Vector(pl2[(i + dj) % 14] + (24.6,))
            m = a.lerp(b, 0.5)
            p.append(beam(a, b, 0.8, 0.9, color="sky_spire_fin", up=tuple(Vector((m.x, m.y, 0)).normalized())))
    p.append(nob(slab([rotp(x, y, 0, 1.12) for x, y in plan], 1.4, loc=(0, 0, 24.9), color="sky_spire_fin", name="ring")))
    p.append(slab([rotp(x, y, 0, 1.0) for x, y in plan], 1.0, loc=(0, 0, 25.5), color="sky_slab", name="topslab"))
    # curved entrance canopy, revolving door, steps
    can = slab([(math.cos(math.radians(a)) * 9, -SR - math.sin(math.radians(a)) * 5) for a in range(0, 181, 15)] + [(-9, -SR + 1), (9, -SR + 1)],
               0.6, loc=(0, 0, 10.0), color="sky_spire_frame", name="canopy")
    p.append(can)
    p.append(nob(cyl(2.8, 7.6, loc=(0, -SR + 1.0, 4.8), color="sky_glass_spire", segs=18)))
    p.append(nob(cyl(3.0, 0.4, loc=(0, -SR + 1.0, 8.8), color="sky_spire_frame", segs=18)))
    for s in range(3):
        p.append(bx((12, 1.3, 0.33), loc=(0, -SR - 2.0 - s * 1.3, 0.85 - s * 0.33), color="sky_granite_light", b=0.03))
    # lobby: core, mezzanine ring, reception, dead trees in planters
    p.append(nob(cyl(6.5, 23.5, loc=(0, 0, 12.75), color="sky_concrete", segs=20)))
    mz = [rotp(x, y, 0, 0.62) for x, y in plan_super(SR, 20)]
    p.append(slab(mz, 0.8, loc=(0, 0, 12.0), color="sky_slab", name="mezz"))
    p.append(bx((7, 2, 3), loc=(0, -10, 2.5), color="sky_granite", b=0.06))
    for (x, y) in ((-10, -6), (10, -6)):
        p.append(nob(cyl(2.0, 1.6, loc=(x, y, 1.8), color="sky_concrete", segs=14)))
        p.append(nob(tube([(x, y, 2.4), (x + 0.6, y, 7), (x - 0.4, y + 0.6, 11)], radius=[0.25, 0.14, 0.04], color="sky_vine", segs=6, smooth=2)))
    p += rubble_pile(6, -8, 1.0, 3, 6, seed=401)
    p.append(EA.ash_drift((-6, 6, 1.0), (8, 5, 0.4), seed=402, color="sky_ash"))
    moss_on(p, [(-12, -12, 1.0), (13, 10, 1.0)], seed=403, size=(3, 2, 0.2))
    ex(p, "Sky_Spire_Base", "Twisted supertall lobby, rounded-square plan 36 studs (42 plinth, 40 steel diagrid), height 26, "
       "snap height 26. Double-height glass behind a steel diagrid, curved entrance canopy, revolving-door drum, mezzanine "
       "ring, lift core. Top at twist 0 deg: the first Sky_Spire_Mid_* goes on unrotated.", roblox=RB)


def spire_seg(dmg=None, level=0.08, seed=0):
    p = []
    for k in range(2):
        spire_storey(p, k * ST, dmg, level, seed + k * 10)
    return p


SPIRE_NOTE = (" Each Mid twists 6 deg (3 per storey) from bottom to top: rotate every Mid +6 deg about Z relative to the one "
              "below so the facade stays continuous.")


def spire_mid_intact():
    p = spire_seg(None, 0.06, seed=410)
    ex(p, "Sky_Spire_Mid_Intact", "Twisted supertall segment, 2 storeys, 36-stud rounded-square plan, snap height 26. Twisted "
       "silver mullions, glass, spandrel bands, a sunshade ledge ring at every floor (parkour), core and column ring inside."
       + SPIRE_NOTE, roblox=RB)


def spire_mid_damaged():
    dmg = Damage([Bite((13, -13, 20), (11, 11, 10), seed=41), Bite((-17, 4, 6), (4, 6, 4), seed=42)])
    p = spire_seg(dmg, 0.7, seed=420)
    p += rubble_pile(8, -8, 1.0, 3, 6, seed=421)
    ex(p, "Sky_Spire_Mid_Damaged", "Damaged twisted supertall segment, 2 storeys, snap height 26: a corner ripped open across "
       "both floors (bitten slabs and ledges, rebar, missing mullions), a hole low on the -X side, many panes gone." + SPIRE_NOTE,
       roblox=RB)


def spire_mid_sheared():
    dmg = Damage([Shear(19.0, gx=0.25, gy=0.12, amp=1.6, seed=43)])
    p = spire_seg(dmg, 0.5, seed=430)
    up = slab(jag_poly([rotp(x, y, 6, 0.55) for x, y in plan_super(SR, 14)], 0.8, seed=431), 0.9, color="sky_slab", name="fallen")
    K.move(up, rot=(8, 14, 0), loc=(-3, 0, 17.0))
    p.append(up)
    p += rubble_pile(2, 2, 14.0, 8, 9, seed=432, rmax=1.3)
    p += rebar_fan((9, 0, 19), (1, 0, 0.3), 5, seed=433)
    ex(p, "Sky_Spire_Mid_Sheared", "Sheared twisted supertall segment, ~13-24 studs: upper storey snapped off along a slope, "
       "slab from above collapsed onto it. Caps a stack (snap height 26 below; twist 6 deg per Mid).", roblox=RB)


def spire_top(broken=False):
    seed = 440 if not broken else 450
    rnd = random.Random(seed)
    p = []
    sc = lambda z: 1.0 - 0.18 * min(1.0, z / 26.0)
    dmg = Damage([Shear(17.0, gx=-0.3, gy=0.2, amp=1.5, seed=seed)]) if broken else None
    for k in range(2):
        spire_storey(p, k * ST, dmg, 0.1 if not broken else 0.7, seed + k * 10, scale=sc, interior=(k == 0))
    zt = 26.0
    top = [rotp(x, y, TWIST * zt, sc(zt)) for x, y in plan_super(SR, NPL)]
    crown = []
    crown.append(slab(top, 1.0, loc=(0, 0, zt + 0.5), color="sky_spire_fin", name="roof"))
    # eight twisting fins converging on the needle
    for k in range(8):
        a0 = math.radians(45 * k + TWIST * zt + 45)
        pts_o, pts_i = [], []
        for s in range(6):
            t = s / 5
            r_o = 14.6 * (1 - t) + 1.6 * t
            r_i = 11.0 * (1 - t) + 0.8 * t
            a = a0 + math.radians(40 * t)
            z = zt + 1.0 + 30 * t
            pts_o.append(Vector((math.cos(a) * r_o, math.sin(a) * r_o, z)))
            pts_i.append(Vector((math.cos(a) * r_i, math.sin(a) * r_i, z)))
        for s in range(5):
            crown.append(quad_panel(pts_o[s], pts_i[s], pts_i[s + 1], pts_o[s + 1], 0.45, "sky_spire_fin"))
    crown.append(nob(torus(6.5, 0.3, loc=(0, 0, zt + 16.0), color="sky_spire_frame", seg=24, seg2=5)))
    crown.append(nob(lathe([(1.4, 0.0), (1.0, 4.0), (0.5, 8.0), (0.25, 16.0), (0.0, 19.0)], loc=(0, 0, zt + 26.0),
                           color="sky_spire_frame", segs=12)))
    crown.append(nob(lathe([(0.0, 0.0), (5.0, 0.0), (5.0, 1.0), (0.0, 1.2)], loc=(0, 0, zt + 1.0), color="sky_concrete", segs=16)))
    if not broken:
        crown.append(nob(sphere(0.35, loc=(0, 0, zt + 45.2), color="glow_red", segs=8, rings=6)))
        p += crown
        name = "Sky_Spire_Top_Crown"
        notes = ("Twisted supertall crown: two storeys tapering from the 36-stud plan to ~30, roof, eight twisting fins rising "
                 "to a needle spire (top ~z 71) with a maintenance ring and a still-burning red aviation lamp (_Glow, Neon). "
                 "Snaps on a Mid at its bottom (rotate +6 deg per Mid below).")
    else:
        for o in crown[1:]:
            if rnd.random() < 0.45:
                K.delete(o)
                continue
            K.move(o, loc=(0, 0, -(zt + 1.0)))
            K.move(o, rot=(rnd.uniform(-40, 60), rnd.uniform(-30, 30), 0), loc=(rnd.uniform(-4, 4), rnd.uniform(-4, 4), 15.0))
            p.append(o)
        K.delete(crown[0])
        p += rubble_pile(-4, 4, 14.0, 7, 10, seed=seed, rmax=1.3)
        name = "Sky_Spire_Top_Broken"
        notes = ("Broken twisted supertall crown: the tapering top storey sheared off, twisted crown fins and the needle spire "
                 "torn loose and lying bent across the break. Snaps on a Mid at its bottom (caps the stack).")
    ex(p, name, notes, roblox=RB)


def spire_top_crown():
    spire_top(False)


def spire_top_broken():
    spire_top(True)


BUILDERS = [("Sky_Brut_Base", brut_base), ("Sky_Brut_Mid_Intact", brut_mid_intact), ("Sky_Brut_Mid_Damaged", brut_mid_damaged),
            ("Sky_Brut_Mid_Collapsed", brut_mid_collapsed), ("Sky_Brut_Top_Crown", brut_top_crown),
            ("Sky_Brut_Top_Broken", brut_top_broken),
            ("Sky_Skel_Base", skel_base), ("Sky_Skel_Mid_Intact", skel_mid_intact), ("Sky_Skel_Mid_Damaged", skel_mid_damaged),
            ("Sky_Skel_Mid_Collapsed", skel_mid_collapsed), ("Sky_Skel_Top_Crown", skel_top_crown),
            ("Sky_Skel_Top_Broken", skel_top_broken),
            ("Sky_Spire_Base", spire_base), ("Sky_Spire_Mid_Intact", spire_mid_intact), ("Sky_Spire_Mid_Damaged", spire_mid_damaged),
            ("Sky_Spire_Mid_Sheared", spire_mid_sheared), ("Sky_Spire_Top_Crown", spire_top_crown),
            ("Sky_Spire_Top_Broken", spire_top_broken)]

if __name__ == "__main__":
    prune_manifest(BUILDERS)
    K.run_batch(BUILDERS)
