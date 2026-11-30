"""AFTERSKY - Environment/Underway (the old metro). Bored tunnel segments (straight, curve, junction), station
platform / stairs / tiled wall modules, metro carriage + cab car + maintenance locomotive, turnstile, ticket
machine, bench, text-free signage, track and buffer stop, maintenance ladder and floor grate.
Tunnels run along +Y; inner radius 8.5, rail-bed top at z=2.6 above the module base; gauge 4.7 studs.
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_a_underway.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_a_common import *
from environment_a_trucks import bogie, coupler

CAT = CAT_UNDER
R_IN, R_OUT, CZ, ZBED, GAUGE = 8.5, 9.4, 9.4, 2.6, 4.7


def ex(p, name, notes, roblox="Anchored static prop.", **kw):
    cleanup_scene(p)
    report(p, name)
    return K.export_asset(p, name, CAT, origin="bottom", notes=notes, roblox=roblox, **kw)


def frames(path):
    P = [Vector(q) for q in path]
    out = []
    for i in range(len(P)):
        if i == 0:
            t = P[1] - P[0]
        elif i == len(P) - 1:
            t = P[-1] - P[-2]
        else:
            t = (P[i + 1] - P[i]).normalized() + (P[i] - P[i - 1]).normalized()
        t.normalize()
        s = t.cross(Vector((0, 0, 1))).normalized()
        out.append((P[i], t, s))
    return out


def offset_path(path, u, v=0.0):
    return [tuple(p + s * u + Vector((0, 0, v))) for (p, t, s) in frames(path)]


def along(path, step, start=0.0):
    """Points + tangents every `step` studs along a polyline."""
    P = [Vector(q) for q in path]
    seg = [(P[i], P[i + 1]) for i in range(len(P) - 1)]
    out = []
    d = start
    acc = 0.0
    for a, b in seg:
        L = (b - a).length
        while d <= acc + L + 1e-6:
            f = (d - acc) / L if L > 0 else 0
            out.append((a.lerp(b, f), (b - a).normalized()))
            d += step
        acc += L
    return out


RAIL = [(-0.28, 0.0), (0.28, 0.0), (0.28, 0.1), (0.08, 0.16), (0.08, 0.4), (0.18, 0.45), (0.18, 0.62), (-0.18, 0.62),
        (-0.18, 0.45), (-0.08, 0.4), (-0.08, 0.16), (-0.28, 0.1)]


def track(path, z, sleepers=True, third=True, step=2.0, ballast=True, seed=0):
    """Rails, sleepers, clips, third rail along a horizontal path (points at any z; rails sit on top of z)."""
    rnd = random.Random(seed)
    base = [(q[0], q[1], z) for q in path]
    p = []
    if ballast:
        p.append(sweep([(-5.0, 0.0), (5.0, 0.0), (4.2, 0.45), (-4.2, 0.45)], base, "enva_ballast", name="ballast"))
    zt = z + 0.45
    for sx in (-1, 1):
        p.append(nob(sweep(RAIL, offset_path([(q[0], q[1], zt + 0.25) for q in path], sx * GAUGE / 2), "enva_rail", name="rail")))
    if sleepers:
        for (pt, t) in along(base, step, start=step / 2):
            yaw = math.degrees(math.atan2(t.y, t.x)) - 90
            p.append(bx((7.6, 0.85, 0.28), loc=(pt.x, pt.y, zt + 0.12), rot=(0, 0, yaw + rnd.uniform(-1.5, 1.5)), color="enva_sleeper" if rnd.random() < 0.8 else "enva_concrete_old", b=0.03))
            for sx in (-1, 1):
                s = Vector((math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), 0))
                q = pt + s * (sx * (GAUGE / 2 + 0.36))
                p.append(bx((0.22, 0.4, 0.14), loc=(q.x, q.y, zt + 0.32), rot=(0, 0, yaw), color="steel_dark", b=0))
    if third:
        tp = offset_path([(q[0], q[1], zt + 0.85) for q in path], GAUGE / 2 + 1.5)
        p.append(nob(sweep([(-0.2, 0.0), (0.2, 0.0), (0.2, 0.3), (-0.2, 0.3)], tp, "enva_rail", name="third")))
        p.append(nob(sweep([(-0.45, 0.0), (0.45, 0.0), (0.45, 0.1), (-0.45, 0.1)], offset_path([(q[0], q[1], zt + 1.35) for q in path], GAUGE / 2 + 1.5),
                           "enva_plank_dark", name="cover")))
        for (pt, t) in along(tp, 4.0, start=1.0):
            p.append(nob(cyl(0.18, 0.75, loc=(pt.x, pt.y, zt + 0.45), color="plastic_white", segs=8)))
    return p


def tunnel(path, seed=0, walkway=True, rings=True, cables=True, lights=True, debris=True):
    rnd = random.Random(seed)
    p = []
    cpath = [(q[0], q[1], CZ) for q in path]
    right = [(math.cos(math.radians(a)) * R_OUT, math.sin(math.radians(a)) * R_OUT) for a in range(-90, 91, 10)]
    right += [(math.cos(math.radians(a)) * R_IN, math.sin(math.radians(a)) * R_IN) for a in range(90, -91, -10)]
    left = [(-u, v) for (u, v) in reversed(right)]
    p.append(sweep(right, cpath, "enva_concrete_old", name="lining"))
    p.append(sweep(left, cpath, "enva_concrete_old", name="lining"))
    vb = ZBED - CZ
    a0 = math.degrees(math.asin(vb / R_IN))
    bed = [(math.cos(math.radians(a)) * (R_IN + 0.05), math.sin(math.radians(a)) * (R_IN + 0.05)) for a in range(int(180 - a0), int(360 + a0) + 1, 10)]
    bed = [(-math.sqrt(R_IN ** 2 - vb ** 2), vb)] + bed + [(math.sqrt(R_IN ** 2 - vb ** 2), vb)]
    p.append(sweep(bed, cpath, "enva_concrete", name="invert"))
    p += track(path, ZBED, seed=seed)
    if walkway:
        p.append(sweep([(-4.7, vb), (-4.7, vb + 2.6), (-7.5, vb + 2.6), (-6.6, vb + 1.2), (-5.3, vb)], cpath, "enva_concrete", name="walk"))
        rail_p = offset_path([(q[0], q[1], ZBED + 2.6) for q in path], -4.9)
        p.append(nob(tube(offset_path([(q[0], q[1], ZBED + 5.6) for q in path], -4.9), radius=0.08, color="enva_galv_rusty", segs=6)))
        for (pt, t) in along(rail_p, 4.0, start=1.0):
            p.append(cy(0.07, 3.0, loc=(pt.x, pt.y, ZBED + 4.1), color="enva_galv_rusty", segs=5, bev=False))
    if rings:
        for (pt, t) in along(cpath, 4.0, start=0.0):
            yaw = math.degrees(math.atan2(t.y, t.x))
            o = torus(R_IN - 0.06, 0.13, color="enva_concrete_old", seg=28, seg2=4)
            K.move(o, rot=(0, 90, 0))
            K.move(o, rot=(0, 0, yaw), loc=tuple(pt))
            p.append(nob(o))
    if cables:
        for k, (u, v) in enumerate(((7.3, 1.6), (7.0, 2.6), (6.5, 3.6))):
            p.append(nob(tube(offset_path(cpath, u, v - 0.3 * k), radius=0.12 + 0.03 * k, color="plastic_black" if k else "rubber", segs=6)))
        for (pt, t) in along(offset_path(cpath, 7.4, 2.6), 4.0, start=2.0):
            yaw = math.degrees(math.atan2(t.y, t.x)) - 90
            p.append(bx((1.6, 0.25, 0.15), loc=(pt.x, pt.y, pt.z - 1.2), rot=(0, 0, yaw), color="steel_dark", b=0))
            p.append(bx((1.6, 0.25, 0.15), loc=(pt.x, pt.y, pt.z + 0.1), rot=(0, 0, yaw), color="steel_dark", b=0))
    if lights:
        for (pt, t) in along(offset_path(cpath, -7.6, 3.2), 8.0, start=4.0):
            yaw = math.degrees(math.atan2(t.y, t.x)) - 90
            p.append(bx((0.5, 1.6, 0.5), loc=(pt.x, pt.y, pt.z), rot=(0, 0, yaw), color="steel_dark", b=0.04))
            p.append(bx((0.1, 1.3, 0.3), loc=(pt.x + math.cos(math.radians(yaw)) * 0.28, pt.y + math.sin(math.radians(yaw)) * 0.28, pt.z), rot=(0, 0, yaw),
                        color="enva_glass_grime", b=0))
    if debris:
        pts = along(cpath, 7.0, start=3.0)
        for i, (pt, t) in enumerate(pts):
            s = Vector((t.y, -t.x, 0))
            q = pt + s * rnd.uniform(-3.5, 3.5)
            p.append(rock(rnd.uniform(0.3, 0.7), loc=(q.x, q.y, ZBED + 0.8), color="enva_concrete_old", seed=seed + i, scale=(1, 1, 0.6)))
        pt, t = pts[len(pts) // 2]
        p.append(bx((3.0, 4.5, 0.03), loc=(pt.x + 2.5, pt.y, ZBED + 0.47), rot=(0, 0, 10), color="water_dark", b=0))
        p.append(ash_drift((pt.x - 6.0, pt.y + 2.0, ZBED + 2.6), (1.8, 4.0, 0.25), seed=seed + 40))
    return p


def tunnel_straight():
    p = tunnel([(0, -12.0, 0), (0, 0, 0), (0, 12.0, 0)], seed=10)
    ex(p, "Underway_Tunnel_Straight", "Bored metro tunnel 24 studs long (along Y), inner radius 8.5, outer 9.4: segment "
       "rings every 4 studs, track on ballast with third rail, raised walkway with handrail (-X), cable trays (+X), "
       "dead wall lamps, rubble and a puddle. Rail-bed top z=2.6.", roblox="Anchored tunnel module. Snap end to end every 24 studs.")


def tunnel_curve():
    R, ang = 60.0, 30.0
    pts = [(R + R * math.cos(math.radians(180 - ang * i / 12)), R * math.sin(math.radians(180 - ang * i / 12)), 0) for i in range(13)]
    p = tunnel(pts, seed=11)
    ex(p, "Underway_Tunnel_Curve", "Curved tunnel module: 30 deg of a 60-stud-radius bend (arc 31.4 studs), entering "
       "along +Y at the origin side and turning toward +X. Same section as Underway_Tunnel_Straight.",
       roblox="Anchored tunnel module. 12 make a full loop; mirror for left-hand bends.")


def tunnel_junction():
    rnd = random.Random(12)
    p = []
    W, L, H = 38.4, 24.0, 19.6
    y0, y1 = -L / 2, L / 2
    # box shell
    p.append(bx((W, L, ZBED), loc=(0, 0, ZBED / 2), color="enva_concrete", b=0.04))
    for sx in (-1, 1):
        p.append(bx((1.2, L, H), loc=(sx * (W / 2 - 0.6), 0, H / 2), color="enva_concrete_old", b=0.05))
    p.append(bx((W, L, 1.2), loc=(0, 0, H - 0.6), color="enva_concrete_old", b=0.05))
    for y in (y0 + 4, 0.0, y1 - 4):
        p.append(bx((W - 2.4, 1.0, 1.4), loc=(0, y, H - 1.9), color="enva_concrete", b=0.04))
    p.append(portal_wall(W, H, [(0.0, CZ, R_IN)], thick=1.2, color="enva_concrete_old", y=y0 + 0.6))
    p.append(portal_wall(W, H, [(-9.6, CZ, R_IN), (9.6, CZ, R_IN)], thick=1.2, color="enva_concrete_old", y=y1 - 0.6))
    # diverging tracks (turnout)
    for sx in (-1, 1):
        path = K.smooth_path([(0, y0, 0), (0, y0 + 5.0, 0), (sx * 4.8, 0.0, 0), (sx * 9.6, y1 - 5.0, 0), (sx * 9.6, y1, 0)], 4)
        p += track(path, ZBED, third=(sx > 0), seed=12 + sx, ballast=True)
    # central columns between the tracks, signal post, emergency lamp still burning
    for y in (4.5, 9.5):
        p.append(bx((1.6, 1.6, H - ZBED - 2.6), loc=(0, y, ZBED + (H - ZBED - 2.6) / 2), color="enva_concrete", b=0.06))
        p.append(bx((2.2, 2.2, 0.4), loc=(0, y, ZBED + 0.2), color="enva_hazard", b=0.04))
    p.append(cy(0.18, 7.0, loc=(-4.0, y0 + 3.0, ZBED + 3.5), color="steel_dark", segs=8, bev=False))
    p.append(bx((1.0, 0.8, 2.6), loc=(-4.0, y0 + 2.6, ZBED + 7.2), color="enva_cab_black", b=0.06))
    for k in range(2):
        p.append(nob(cyl(0.3, 0.12, loc=(-4.0, y0 + 2.15, ZBED + 7.8 - k * 1.1), rot=(90, 0, 0), color="soot", segs=12)))
    p.append(bx((0.9, 0.5, 0.5), loc=(-W / 2 + 1.5, -2.0, 13.0), color="steel_dark", b=0.04))
    p.append(nob(cyl(0.3, 0.12, loc=(-W / 2 + 1.82, -2.0, 13.0), rot=(0, 90, 0), color="glow_red", segs=12)))
    for i in range(2):                                           # cable runs on the walls
        for sx in (-1, 1):
            p.append(nob(tube([(sx * (W / 2 - 1.4), y0 + 1.0, 14.5 - i * 0.6), (sx * (W / 2 - 1.4), y1 - 1.0, 14.5 - i * 0.6)], radius=0.14, color="plastic_black", segs=6)))
    for i in range(8):
        p.append(rock(rnd.uniform(0.4, 1.0), loc=(rnd.uniform(-15, 15), rnd.uniform(-10, 10), ZBED + 0.7), color="enva_concrete_old", seed=60 + i, scale=(1, 1, 0.6)))
    p.append(ash_drift((12.0, -6.0, ZBED), (5, 4, 0.4), seed=70))
    p.append(bx((5.0, 6.0, 0.03), loc=(-12.0, 2.0, ZBED + 0.03), color="water_dark", b=0))
    ex(p, "Underway_Tunnel_Junction", "Cut-and-cover junction box 38.4 W x 24 L x 19.6 H studs: one tunnel portal at -Y "
       "(centred), two at +Y (x = -9.6 / +9.6) with a turnout between them, central columns, signal, and one emergency "
       "lamp that still burns.", roblox="Anchored tunnel module. _Glow = red emergency lamp (Neon + dim PointLight).")


# =====================================================================================================
# STATION MODULES
# =====================================================================================================
def platform_straight():
    rnd = random.Random(20)
    p = []
    L, Wp, Hp = 24.0, 12.0, 4.2
    p.append(bx((Wp, L, Hp - 0.3), loc=(Wp / 2, 0, (Hp - 0.3) / 2), color="enva_concrete_old", b=0.05))
    t = tiles(Wp - 1.6, L, 1.5, 1.5, "enva_tile_cream", depth=0.08, gap=0.06, missing=0.06, seed=21)
    K.move(t, rot=(-90, 0, 0), loc=(Wp / 2 + 0.8, 0, Hp - 0.35))
    p.append(t)
    p.append(bx((1.2, L, 0.35), loc=(0.6, 0, Hp - 0.17), color="enva_cladding", b=0.03))         # coping
    p.append(bx((0.5, L, 0.04), loc=(1.45, 0, Hp - 0.02), color="enva_hazard", b=0))              # faded safety line
    for i in range(int(L / 0.8)):
        p.append(bx((0.35, 0.6, 0.05), loc=(1.85, -L / 2 + 0.4 + i * 0.8, Hp - 0.02), color="enva_tile_dark", b=0))
    p.append(bx((0.2, L, 2.2), loc=(1.0, 0, 1.1), color="soot", b=0))                               # refuge under the edge
    for y in (-8.0, 0.0, 8.0):
        p.append(bx((1.2, 0.5, 2.2), loc=(0.6, y, 1.1), color="enva_concrete", b=0.03))
    # tiled column + ceiling beam
    p.append(bx((1.8, 1.8, 12.0), loc=(8.0, 0, Hp + 6.0), color="enva_concrete_old", b=0.05))
    for sy in (-1, 1):
        t2 = tiles(1.8, 11.6, 0.9, 0.6, "enva_tile_green" if sy > 0 else "enva_tile_cream", depth=0.06, gap=0.05, missing=0.1, seed=22 + sy)
        K.move(t2, rot=(0, 0, 0 if sy < 0 else 180), loc=(8.0, sy * 0.9, Hp + 5.9))
        p.append(t2)
    p.append(bx((Wp, 1.6, 1.4), loc=(Wp / 2, 0, Hp + 12.7), color="enva_concrete", b=0.05))
    p.append(bx((0.4, 0.4, 3.0), loc=(8.0, -0.95, Hp + 2.0), color="enva_sign_red", b=0.02))       # dead alarm box
    for i in range(5):
        p.append(rock(rnd.uniform(0.25, 0.6), loc=(rnd.uniform(3, 11), rnd.uniform(-10, 10), Hp + 0.1), color="enva_concrete_old", seed=23 + i, scale=(1, 1, 0.5)))
    p.append(ash_drift((10.0, 6.0, Hp), (3.0, 6.0, 0.25), seed=28))
    p += [bx((0.9, 0.7, 0.04), loc=(rnd.uniform(3, 11), rnd.uniform(-10, 10), Hp + 0.02), rot=(0, 0, rnd.uniform(0, 180)), color="paper", b=0) for _ in range(6)]
    ex(p, "Underway_Platform_Straight", "Station platform module 12 W x 24 L studs, top at z=4.2: tiled floor, coping "
       "with faded safety line and tactile strip, refuge recess under the edge (track side at x=0, -X), tiled column "
       "with ceiling beam to z=17.6.", roblox="Anchored station module. Tile every 24 studs along Y.")


def platform_stairs():
    p = []
    rise, run, W = 12.0, 18.0, 7.0
    n = 22
    for i in range(n):
        t = (i + 0.5) / n
        z = rise * (i + 1) / n
        p.append(bx((W, run / n + 0.05, z), loc=(0, run * t, z / 2), color="enva_concrete_old", b=0.02))
        p.append(bx((W - 0.2, 0.12, 0.06), loc=(0, run * i / n + 0.12, z + 0.02), color="enva_hazard", b=0))
    for sx in (-1, 1):
        ch = slab([(0, 0), (run + 2, 0), (run + 2, rise + 3.0), (run, rise + 3.0), (0, 3.0)], thickness=0.8, color="enva_concrete", name="cheek")
        K.move(ch, rot=(90, 0, 90), loc=(sx * (W / 2 + 0.4), -0.0, 0))
        p.append(ch)
        t = tiles(run, 2.4, 1.5, 0.8, "enva_tile_cream", depth=0.06, gap=0.05, missing=0.08, seed=30 + sx)
        K.move(t, rot=(0, 0, -90 if sx > 0 else 90))
        K.move(t, rot=(0, -math.degrees(math.atan2(rise, run)) * (-sx) * 0, 0), loc=(sx * (W / 2), run / 2, 1.8))
        p.append(t)
        p.append(nob(tube([(sx * (W / 2 - 0.3), -0.5, 3.2), (sx * (W / 2 - 0.3), run, rise + 3.2), (sx * (W / 2 - 0.3), run + 1.5, rise + 3.2)], radius=0.08,
                          color="steel", segs=6)))
        for k in range(4):
            y = k * run / 3
            p.append(bx((0.1, 0.1, 0.5), loc=(sx * (W / 2 - 0.3), y, rise * y / run + 2.95), color="steel", b=0))
    p.append(bx((W + 1.6, 3.0, 0.4), loc=(0, run + 1.5, rise - 0.2), color="enva_concrete", b=0.03))
    p.append(nob(tube([(0, -0.5, 3.2), (0, run, rise + 3.2)], radius=0.08, color="steel", segs=6)))
    p.append(ash_drift((1.0, run * 0.4, rise * 0.4), (3.0, 2.0, 0.25), seed=33))
    ex(p, "Underway_Platform_Stairs", "Station staircase rising 12 studs over an 18-stud run, 7 wide, concrete cheek walls "
       "with tiles, triple handrails, hazard nosings, landing at +Y.", roblox="Anchored. Use a wedge for collision.")


def station_wall_tiled():
    rnd = random.Random(40)
    p = []
    L, H = 24.0, 16.0
    p.append(bx((1.2, L, H), loc=(0.6, 0, H / 2), color="enva_concrete_old", b=0.05))
    for (z0, z1, col, tw) in ((0.0, 1.2, "enva_tile_dark", 1.5), (1.2, 9.0, "enva_tile_cream", 1.0), (9.0, 10.2, "enva_tile_green", 1.0), (10.2, 15.0, "enva_tile_cream", 1.0)):
        t = tiles(L, z1 - z0, tw, 0.5 if col == "enva_tile_cream" else 0.6, col, depth=0.06, gap=0.05, missing=0.07, seed=int(z0 * 10) + 41,
                  stagger=(col == "enva_tile_cream"))
        K.move(t, rot=(0, 0, -90), loc=(0.0, 0, (z0 + z1) / 2))
        p.append(t)
    # poster frames (torn, blank) + a bench niche + vent grille
    for y in (-7.0, 7.0):
        p += window_frame(5.2, 3.6, "enva_alu", depth=0.2, bar=0.2, loc=(-0.15, y, 6.0), rot=(0, 0, 90))
        p.append(bx((0.06, 4.9, 3.3), loc=(-0.12, y, 6.0), color="paper", b=0))
        st = sheet(2.0, 1.6, nx=3, ny=3, thickness=0.02, color="enva_sign_blue", shape=lambda u, v: (0, -0.5 * v * v, 0))
        K.move(st, rot=(0, 0, 90), loc=(-0.2, y + rnd.uniform(-1, 1), 7.6))
        p.append(st)
    p.append(bx((0.3, 6.0, 0.25), loc=(-0.2, 0, 15.2), color="enva_alu", b=0.02))
    for i in range(10):
        p.append(bx((0.1, 2.2, 0.08), loc=(-0.1, -2.0, 12.2 + i * 0.2), color="steel_dark", b=0))
    p.append(moss((-0.2, 4.0, 0.0), (0.6, 4.0, 0.5), seed=42, rot=(0, 0, 0)))
    p.append(bx((0.15, 0.3, 4.0), loc=(-0.1, 9.5, 12.0), color="rust", b=0))                        # rust weep
    ex(p, "Underway_Station_Wall_Tiled", "Station back wall module 24 L x 16 H studs (1.2 thick), faces -X: dark kick "
       "tiles, cream subway tiles with a green band, missing tiles, two blank poster frames, vent grille.",
       roblox="Anchored station module. Place along x=12 behind Underway_Platform_Straight.", view=(-1.2, -1.0, 0.5))


# =====================================================================================================
# ROLLING STOCK
# =====================================================================================================
METRO_PROF = [(-5.0, 0.0), (5.0, 0.0), (5.1, 0.5), (5.1, 7.4), (4.8, 8.6), (3.8, 9.5), (1.5, 9.95), (0.0, 10.0),
              (-1.5, 9.95), (-3.8, 9.5), (-4.8, 8.6), (-5.1, 7.4), (-5.1, 0.5)]


def metro_car(cab=False, seed=0, paint="enva_metro_silver"):
    rnd = random.Random(seed)
    p = []
    L = 38.0
    y0, y1 = -L / 2, L / 2
    zb = 2.2
    yb0 = y0 + (3.0 if cab else 0.0)
    p.append(sweep(METRO_PROF, [(0, yb0, zb), (0, y1, zb)], paint, name="body"))
    p.append(bx((10.0, y1 - yb0 - 0.4, 0.6), loc=(0, (yb0 + y1) / 2, zb - 0.2), color="enva_frame", b=0.04))
    # doors (3 per side), window band, fluting
    doors = [-12.0, 0.0, 12.0]
    for sx in (-1, 1):
        x = sx * 5.12
        for k in range(5):
            p.append(bx((0.06, y1 - yb0 - 1.0, 0.12), loc=(x + sx * 0.02, (yb0 + y1) / 2, zb + 0.8 + k * 0.45), color="enva_metro_silver", b=0))
        p.append(bx((0.06, y1 - yb0 - 1.0, 0.7), loc=(x + sx * 0.02, (yb0 + y1) / 2, zb + 3.6), color="enva_metro_band", b=0))
        for yd in doors:
            jam = (sx > 0 and yd == 0.0)
            for k in (-1, 1):
                off = (0.9 if jam else 0.0) * k
                p.append(bx((0.12, 1.75, 6.6), loc=(x + sx * 0.06, yd + k * 0.9 + off, zb + 3.6), color="enva_metro_silver", b=0.02))
                p.append(bx((0.06, 1.1, 2.6), loc=(x + sx * 0.12, yd + k * 0.9 + off, zb + 5.0), color="enva_glass_grime", b=0))
            if jam:
                p.append(bx((0.05, 1.8, 6.4), loc=(x + sx * 0.0, yd, zb + 3.6), color="soot", b=0))
            p.append(bx((0.16, 3.9, 0.2), loc=(x + sx * 0.05, yd, zb + 7.0), color="rubber", b=0))
        segs_ = [(yb0 + 1.0, doors[0] - 2.2), (doors[0] + 2.2, doors[1] - 2.2), (doors[1] + 2.2, doors[2] - 2.2), (doors[2] + 2.2, y1 - 1.0)]
        for (a, b) in segs_:
            n = 2
            for i in range(n):
                wa = a + (b - a) * i / n + 0.25
                wb = a + (b - a) * (i + 1) / n - 0.25
                st = rnd.random()
                yc = (wa + wb) / 2
                p += window_frame(wb - wa, 2.6, "rubber", depth=0.14, bar=0.12, loc=(x, yc, zb + 5.6), rot=(0, 0, 90))
                p.append(bx((0.06, wb - wa - 0.2, 2.4), loc=(x, yc, zb + 5.6), color="soot" if st < 0.3 else ("enva_glass" if st > 0.6 else "enva_glass_grime"), b=0))
                if st < 0.3:
                    p += xf(shards(-(wb - wa) / 2 + 0.15, (wb - wa) / 2 - 0.15, -1.1, 1.1, 0.0, n=2, seed=seed + i * 3 + int(a)), rot=(0, 0, 90), loc=(x + sx * 0.03, yc, zb + 5.6))
    # roof AC pods + vents
    for y in (-9.0, 9.0):
        p.append(box((6.0, 6.0, 0.9), loc=(0, y, zb + 10.25), color="enva_metro_silver", bevel=0.25, segments=2))
        for i in range(4):
            p.append(bx((5.0, 0.12, 0.08), loc=(0, y - 1.8 + i * 1.2, zb + 10.72), color="soot", b=0))
    # under-floor boxes, bogies, couplers
    for (x, y, sz) in ((-2.0, -4.0, (3.0, 5.0, 1.2)), (2.2, 3.0, (2.4, 4.0, 1.1)), (0.0, 0.0, (1.2, 7.0, 0.9))):
        p.append(bx(sz, loc=(x, y, zb - 1.0), color="steel_dark", b=0.05))
    for yc in (y0 + 7.0, y1 - 7.0):
        p += bogie(yc, wb=5.0, r=0.9)
    p += coupler(y1, 2.3, 1)
    # ends
    p.append(bx((9.8, 0.3, 8.6), loc=(0, y1 + 0.05, zb + 4.4), color=paint, b=0.05))
    p.append(bx((2.6, 0.12, 6.6), loc=(0, y1 + 0.2, zb + 3.6), color="steel_dark", b=0.02))
    p.append(bx((1.6, 0.06, 2.2), loc=(0, y1 + 0.27, zb + 5.0), color="enva_glass_grime", b=0))
    for sx in (-1, 1):
        p.append(bx((2.0, 0.08, 2.2), loc=(sx * 3.3, y1 + 0.2, zb + 5.6), color="enva_glass_grime", b=0))
    if cab:
        # sloped cab nose with a cracked windscreen, lamps, blank destination box, anticlimber
        nose = box((10.0, 3.0, 9.6), loc=(0, yb0 - 1.3, zb + 4.8), color=paint, bevel=0.4, segments=3, taper=(0.92, 0.55))
        p.append(nose)
        wsc = (0, yb0 - 2.25, zb + 6.3)
        ws = bx((8.0, 0.08, 3.0), color="enva_glass", b=0)
        cr = crack_web((-1.8, 0.3), 8.0, 3.0, rays=10, rings=3, seed=seed + 5, y=-0.02)
        xf([ws] + cr, rot=(-14, 0, 0), loc=wsc)
        p += [ws] + cr
        p.append(bx((5.0, 0.12, 0.9), loc=(0, yb0 - 2.6, zb + 8.3), rot=(-14, 0, 0), color="soot", b=0))
        for sx in (-1, 1):
            p.append(nob(cyl(0.4, 0.2, loc=(sx * 3.4, yb0 - 2.75, zb + 2.6), rot=(90, 0, 0), color="enva_glass_grime", segs=12)))
            p.append(nob(torus(0.42, 0.06, loc=(sx * 3.4, yb0 - 2.82, zb + 2.6), rot=(90, 0, 0), color="steel", seg=12, seg2=3)))
            p.append(bx((0.5, 0.1, 0.3), loc=(sx * 3.4, yb0 - 2.8, zb + 1.9), color="enva_lens_red", b=0))
        p.append(bx((9.6, 0.6, 0.8), loc=(0, yb0 - 3.0, zb + 0.3), color="steel_dark", b=0.05))
        for i in range(4):
            p.append(bx((9.0, 0.15, 0.1), loc=(0, yb0 - 3.33, zb + 0.05 + i * 0.2), color="steel", b=0))
        p.append(bx((1.6, 0.06, 4.6), loc=(0, yb0 - 2.65, zb + 2.8), rot=(-8, 0, 0), color="soot", b=0))
        p += coupler(yb0 - 2.6, 2.3, -1)
    else:
        p.append(bx((9.8, 0.3, 8.6), loc=(0, y0 - 0.05, zb + 4.4), color=paint, b=0.05))
        p.append(bx((2.6, 0.12, 6.6), loc=(0, y0 - 0.2, zb + 3.6), color="steel_dark", b=0.02))
        p += coupler(y0, 2.3, -1)
    p.append(ash_drift((1.0, -2.0, zb + 10.0), (5.0, 9.0, 0.35), seed=seed + 7))
    return p


def metro_carriage():
    p = metro_car(cab=False, seed=50)
    ex(p, "Underway_Metro_Carriage", "Metro carriage (shortened) 38 x 10.2 x 13 studs: stainless body with a faded band, "
       "three double doors per side (one pair jammed open), broken windows, roof AC pods, bogies (gauge 4.7).",
       roblox="Anchored. Interior is closed; the jammed door is a dark recess.")


def metro_cab_car():
    p = metro_car(cab=True, seed=51)
    ex(p, "Underway_Metro_Cab_Car", "Metro cab car 38 x 10.2 x 13 studs with a sloped driver's nose at -Y: cracked "
       "windscreen, blank destination box, lamps, anticlimber. Couples to Underway_Metro_Carriage.", roblox="Anchored.")


def maintenance_locomotive():
    rnd = random.Random(52)
    p = []
    L = 24.0
    y0, y1 = -L / 2, L / 2
    zf = 3.2
    p.append(bx((9.0, L, 1.0), loc=(0, 0, zf - 0.5), color="enva_frame", b=0.05))
    for y in (y0 + 0.3, y1 - 0.3):
        p.append(bx((9.4, 0.6, 1.6), loc=(0, y, zf - 0.8), color="enva_hazard", b=0.05))
        for i in range(5):
            p.append(bx((0.9, 0.05, 1.5), loc=(-3.6 + i * 1.8, y + math.copysign(0.32, y), zf - 0.8), rot=(0, 45, 0), color="enva_cab_black", b=0))
        for sx in (-1, 1):
            p.append(nob(cyl(0.45, 0.8, loc=(sx * 3.0, y + math.copysign(0.7, y), zf - 0.8), rot=(90, 0, 0), color="steel_dark", segs=12)))
            p.append(nob(cyl(0.65, 0.12, loc=(sx * 3.0, y + math.copysign(1.15, y), zf - 0.8), rot=(90, 0, 0), color="steel", segs=12)))
        p += coupler(y, zf - 0.8, 1 if y > 0 else -1)
    for yc in (y0 + 5.5, y1 - 5.5):
        p += bogie(yc, wb=4.4, r=0.9)
    # cab at -Y
    cab = box((8.6, 5.6, 6.4), loc=(0, y0 + 3.4, zf + 3.2), color="enva_cab_orange", bevel=0.25, segments=2)
    p.append(cab)
    p.append(box((9.0, 6.0, 0.4), loc=(0, y0 + 3.4, zf + 6.55), color="enva_cab_orange", bevel=0.15, segments=2))
    for sx in (-1, 1):
        p += window_frame(3.2, 2.2, "rubber", depth=0.14, bar=0.12, loc=(sx * 4.32, y0 + 3.4, zf + 4.6), rot=(0, 0, 90))
        p.append(bx((0.06, 3.0, 2.0), loc=(sx * 4.32, y0 + 3.4, zf + 4.6), color="enva_glass_grime", b=0))
    for x in (-2.2, 2.2):
        p += window_frame(3.4, 2.2, "rubber", depth=0.14, bar=0.12, loc=(x, y0 + 0.62, zf + 4.6))
        p.append(bx((3.2, 0.06, 2.0), loc=(x, y0 + 0.6, zf + 4.6), color="enva_glass" if x > 0 else "soot", b=0))
    p += xf(shards(-1.6, 1.6, -1.0, 1.0, 0.0, n=3, seed=53), loc=(-2.2, y0 + 0.55, zf + 4.6))
    p += xf(crack_web((0.4, 0.2), 3.2, 2.0, rays=8, rings=3, seed=54, y=-0.04), loc=(2.2, y0 + 0.6, zf + 4.6))
    p.append(bx((1.4, 0.15, 5.0), loc=(4.36, y0 + 5.2, zf + 2.8), color="enva_cab_black", b=0.02))
    # long hood with louvres, stack, handrails and walkways
    p.append(box((6.0, L - 7.0, 5.0), loc=(0, y0 + 6.2 + (L - 7.0) / 2, zf + 2.5), color="enva_cab_orange", bevel=0.3, segments=2))
    for sx in (-1, 1):
        for k in range(4):
            yy = y0 + 8.5 + k * 3.6
            for j in range(6):
                p.append(bx((0.06, 2.4, 0.1), loc=(sx * 3.02, yy, zf + 1.5 + j * 0.4), color="soot", b=0))
        p.append(nob(tube([(sx * 4.2, y0 + 6.5, zf + 3.6), (sx * 4.2, y1 - 1.0, zf + 3.6)], radius=0.07, color="enva_hazard", segs=5)))
        for k in range(6):
            p.append(cy(0.05, 3.6, loc=(sx * 4.2, y0 + 6.5 + k * (L - 7.5) / 5, zf + 1.8), color="enva_hazard", segs=5, bev=False))
    p.append(bx((9.0, L - 6.0, 0.12), loc=(0, 3.0, zf + 0.05), color="steel_light", b=0))
    p.append(cy(0.45, 1.6, loc=(0, 2.0, zf + 5.8), color="rust", segs=10, bev=False))
    p.append(nob(cone(0.7, 0.3, loc=(0, 2.0, zf + 6.75), color="rust", segs=10)))
    for x in (-2.0, 2.0):
        p.append(nob(cyl(0.4, 0.25, loc=(x, y1 - 0.4, zf + 4.0), rot=(90, 0, 0), color="enva_glass_grime", segs=12)))
    p.append(bx((5.0, 4.0, 1.6), loc=(0, 2.0, zf - 1.8), color="steel_dark", b=0.06))          # fuel tank
    p.append(bx((1.0, 1.0, 0.8), loc=(3.8, y0 + 7.0, zf - 1.4), color="enva_cab_black", b=0.04))
    p.append(ash_drift((0.5, 4.0, zf + 5.0), (4.0, 8.0, 0.35), seed=55))
    ex(p, "Underway_Maintenance_Locomotive", "Small maintenance shunter 24 x 10 x 10.2 studs: cab at -Y (one window "
       "smashed, one cracked), long louvred hood, walkways with handrails, hazard-striped buffer beams, bogies.",
       roblox="Anchored. Not the Last Train boss.")


# =====================================================================================================
# STATION FITTINGS
# =====================================================================================================
def turnstile():
    p = []
    p.append(box((1.3, 3.8, 2.9), loc=(0, 0, 1.45), color="enva_metro_silver", bevel=0.12, segments=2))
    p.append(box((1.5, 4.0, 0.3), loc=(0, 0, 3.05), rot=(0, 6, 0), color="steel_dark", bevel=0.08, segments=2))
    p.append(bx((0.9, 1.0, 0.1), loc=(0, -1.0, 3.25), rot=(0, 6, 0), color="glass_dark", b=0))
    p.append(bx((0.5, 0.5, 0.1), loc=(0, 1.0, 3.26), rot=(0, 6, 0), color="soot", b=0))
    p.append(bx((0.08, 0.5, 0.25), loc=(-0.66, 1.4, 2.6), color="enva_lens_red", b=0))
    p.append(bx((1.4, 3.9, 0.3), loc=(0, 0, 0.15), color="steel_dark", b=0.04))
    hub = (-0.7, -0.3, 2.3)
    p.append(nob(cyl(0.25, 0.4, loc=hub, rot=(0, 90 - 35, 0), color="steel", segs=12)))
    for k in range(3):
        a = math.radians(-90 + 120 * k)
        d = Vector((0, math.cos(a), math.sin(a)))
        rot_m = Euler((0, math.radians(35), 0)).to_matrix()
        d = rot_m @ d
        end = Vector(hub) + Vector((-0.2, 0, 0)) + d * 1.7
        p.append(nob(tube([(hub[0] - 0.2, hub[1], hub[2]), tuple(end)], radius=0.07, color="steel_light", segs=6)))
    p.append(ash_drift((0.3, 1.2, 3.15), (0.8, 1.6, 0.08), seed=60))
    ex(p, "Underway_Turnstile", "Tripod ticket turnstile cabinet 1.5 x 4 x 3.3 studs, arms on the -X side. Place in a "
       "row every 3.2 studs to form gate lanes.", roblox="Anchored. Arms can be split and rotated as a turn gate.", view=(-1.0, -1.3, 0.6))


def ticket_machine():
    p = []
    p.append(box((3.0, 1.8, 6.2), loc=(0, 0, 3.1), color="enva_metro_silver", bevel=0.12, segments=2))
    p.append(bx((2.8, 0.1, 1.6), loc=(0, -0.92, 5.3), color="enva_sign_blue", b=0.02))
    tk = slab([(-0.5, -0.3), (0.5, -0.3), (0.5, -0.1), (0.4, 0.0), (0.5, 0.1), (0.5, 0.3), (-0.5, 0.3), (-0.5, 0.1), (-0.4, 0.0), (-0.5, -0.1)],
              thickness=0.05, color="enva_sign_white", name="ticketicon")
    K.move(tk, rot=(90, 0, 0), loc=(0, -0.99, 5.3))
    p.append(tk)
    p.append(bx((2.0, 0.3, 1.5), loc=(0, -0.85, 3.9), rot=(-12, 0, 0), color="steel_dark", b=0.03))
    p.append(bx((1.7, 0.06, 1.2), loc=(0, -1.01, 3.92), rot=(-12, 0, 0), color="glass_dark", b=0))
    p += xf(crack_web((0.3, 0.2), 1.7, 1.2, rays=7, rings=2, seed=61, thick=0.02, y=-0.04), rot=(-12, 0, 0), loc=(0, -1.01, 3.92))
    for i in range(4):
        for j in range(3):
            p.append(bx((0.3, 0.12, 0.22), loc=(-0.5 + j * 0.45, -0.95, 2.95 - i * 0.32), color="steel_light" if (i + j) % 4 else "enva_sign_yellow", b=0))
    p.append(bx((0.35, 0.12, 0.6), loc=(0.95, -0.95, 2.7), color="soot", b=0))
    p.append(bx((0.5, 0.12, 0.08), loc=(0.95, -0.95, 3.2), color="soot", b=0))
    p.append(bx((1.8, 0.4, 0.7), loc=(0, -0.8, 1.2), color="soot", b=0.03))
    p.append(bx((3.1, 1.9, 0.4), loc=(0, 0, 0.2), color="steel_dark", b=0.04))
    p.append(bx((0.06, 0.3, 4.0), loc=(1.52, 0.6, 3.2), color="rust", b=0))
    ex(p, "Underway_Ticket_Machine", "Ticket vending machine 3.1 x 1.9 x 6.2 studs: cracked screen, keypad, coin and "
       "card slots, ticket tray, blank ticket pictogram header (no text).", roblox="Anchored.")


def metro_bench():
    p = []
    for x in (-3.4, 0.0, 3.4):
        leg = slab([(-0.9, 0.0), (0.9, 0.0), (0.8, 0.2), (0.3, 1.7), (0.6, 1.8), (0.9, 3.6), (0.7, 3.6), (0.35, 2.0), (-0.6, 1.9), (-0.7, 0.2)],
                   thickness=0.18, color="enva_cast_iron", name="leg")
        K.move(leg, rot=(90, 0, 90), loc=(x, 0, 0))
        p.append(leg)
    for i in range(5):
        p.append(bx((8.0, 0.32, 0.12), loc=(0, -0.7 + i * 0.36, 1.86), color="enva_metro_silver", b=0.02))
    for i in range(3):
        p.append(bx((8.0, 0.1, 0.32), loc=(0, 0.75 + i * 0.07, 2.4 + i * 0.42), rot=(-14, 0, 0), color="enva_metro_silver", b=0.02))
    for x in (-3.4, 3.4):
        p.append(bx((0.18, 1.3, 0.12), loc=(x, -0.2, 2.6), color="enva_cast_iron", b=0.02))
        p.append(bx((0.15, 0.15, 0.7), loc=(x, -0.75, 2.25), color="enva_cast_iron", b=0))
    p.append(ash_drift((1.0, 0.0, 1.95), (2.0, 1.0, 0.08), seed=62))
    ex(p, "Underway_Bench", "Station bench 8 x 2 x 3.6 studs: cast-iron legs, steel slat seat and back.", roblox="Anchored. Seat height 1.9.")


def sign_hanging():
    p = []
    W, H = 10.0, 1.8
    p.append(box((W, 0.7, H), loc=(0, 0, 0), color="enva_sign_blue", bevel=0.08, segments=1))
    for sy in (-1, 1):
        y = sy * 0.36
        p.append(bx((W - 0.4, 0.04, 0.18), loc=(0, y, -0.6), color="enva_sign_white", b=0))
        ar = slab([(-0.6, -0.12), (0.2, -0.12), (0.2, -0.35), (0.65, 0.0), (0.2, 0.35), (0.2, 0.12), (-0.6, 0.12)], thickness=0.04, color="enva_sign_white", name="arrow")
        K.move(ar, rot=(90, 0, 0 if sy < 0 else 180), loc=(-3.6 * -sy if sy > 0 else 3.6, y, 0.15))
        p.append(ar)
        stairs = slab([(-0.4, -0.4), (0.4, -0.4), (0.4, 0.4), (0.15, 0.4), (0.15, 0.15), (-0.1, 0.15), (-0.1, -0.1), (-0.4, -0.1)], thickness=0.04, color="enva_sign_white", name="stairs")
        K.move(stairs, rot=(90, 0, 0), loc=(0.0, y + sy * 0.01, 0.15))
        p.append(stairs)
        p.append(bx((0.7, 0.04, 0.7), loc=(-1.6 if sy < 0 else 1.6, y, 0.15), color="enva_sign_red", b=0))
        p.append(bx((0.7, 0.04, 0.7), loc=(-2.5 if sy < 0 else 2.5, y, 0.15), color="enva_sign_green", b=0))
    for x in (-4.0, 4.0):
        p.append(cy(0.06, 4.0, loc=(x, 0, H / 2 + 2.0), color="steel_dark", segs=6, bev=False))
        p.append(bx((0.5, 0.5, 0.15), loc=(x, 0, H / 2 + 4.0), color="steel_dark", b=0.02))
    xf(p, rot=(0, 3, 0), loc=(0, 0, H / 2 + 0.05))
    ex(p, "Underway_Sign_Hanging", "Hanging wayfinding sign 10 x 0.7 x 1.8 studs on 4-stud drop rods: arrows, a stairs "
       "pictogram and coloured line squares on both faces, no text.", roblox="Anchored. Top plates attach to the ceiling.")


def sign_line_map():
    rnd = random.Random(63)
    p = []
    W, H = 8.0, 5.0
    p += window_frame(W, H, "enva_alu", depth=0.3, bar=0.25, loc=(0, 0, H / 2 + 3.0))
    p.append(bx((W - 0.3, 0.12, H - 0.3), loc=(0, 0.06, H / 2 + 3.0), color="enva_sign_white", b=0))
    lines = [("enva_sign_red", [(-3.4, 1.4), (-1.5, 1.4), (0.0, 0.2), (3.4, 0.2)]),
             ("enva_sign_green", [(-3.4, -1.2), (-0.8, -1.2), (0.0, 0.2), (1.0, 1.6), (3.4, 1.6)]),
             ("enva_sign_yellow", [(-2.6, 2.0), (-2.6, -0.2), (-1.0, -1.8), (3.4, -1.8)])]
    for col, pts in lines:
        for (a, b) in zip(pts[:-1], pts[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            p.append(bx((L + 0.12, 0.04, 0.12), loc=((a[0] + b[0]) / 2, -0.02, H / 2 + 3.0 + (a[1] + b[1]) / 2), rot=(0, -ang, 0), color=col, b=0))
        for (x, z) in pts[1:-1] + [pts[0], pts[-1]]:
            p.append(nob(cyl(0.14, 0.05, loc=(x, -0.05, H / 2 + 3.0 + z), rot=(90, 0, 0), color="cloth_white", segs=10)))
            p.append(nob(cyl(0.2, 0.04, loc=(x, -0.03, H / 2 + 3.0 + z), rot=(90, 0, 0), color="ink", segs=10)))
    p += xf(shards(-W / 2 + 0.3, W / 2 - 0.3, -H / 2 + 0.3, H / 2 - 0.3, 0.0, color="glass", n=4, seed=64), loc=(0, -0.14, H / 2 + 3.0))
    for x in (-W / 2 + 0.6, W / 2 - 0.6):
        p.append(bx((0.3, 0.4, 3.0), loc=(x, 0.1, 1.5), color="enva_alu", b=0.02))
    p.append(bx((W, 0.6, 0.3), loc=(0, 0.1, 0.15), color="steel_dark", b=0.03))
    ex(p, "Underway_Sign_Line_Map", "Free-standing line map board 8 x 0.6 x 8 studs: three coloured lines with stop dots "
       "on a faded board, broken glass cover, no text.", roblox="Anchored.")


# =====================================================================================================
# TRACK + MAINTENANCE
# =====================================================================================================
def track_straight():
    p = track([(0, -12.0, 0), (0, 12.0, 0)], 0.0, seed=70)
    rnd = random.Random(70)
    for i in range(4):
        p.append(rock(rnd.uniform(0.2, 0.45), loc=(rnd.uniform(-4, 4), rnd.uniform(-11, 11), 0.55), color="enva_ballast", seed=71 + i, scale=(1, 1, 0.6)))
    p.append(moss((-3.8, 4.0, 0.45), (1.2, 3.0, 0.15), seed=72))
    ex(p, "Underway_Track_Straight", "Track module 10 W x 24 L studs: ballast, 12 sleepers with clips, two rails "
       "(gauge 4.7, rail top z=1.3), boarded third rail on insulators.", roblox="Anchored. Tile every 24 studs along Y.")


def track_buffer_stop():
    p = track([(0, -12.0, 0), (0, 10.0, 0)], 0.0, seed=73, third=False)
    zt = 0.7
    for sx in (-1, 1):
        x = sx * GAUGE / 2
        p.append(nob(tube([(x, 6.0, zt + 0.5), (x, 9.5, zt + 0.7), (x, 11.0, zt + 2.0), (x, 11.2, zt + 3.4)], radius=0.18, color="enva_rail", segs=6, smooth=3)))
        p.append(nob(tube([(x, 11.2, zt + 3.4), (x, 8.4, zt + 0.6)], radius=0.15, color="enva_rail", segs=6)))
        p.append(nob(cyl(0.38, 1.0, loc=(sx * 2.4, 10.5, zt + 2.9), rot=(90, 0, 0), color="steel_dark", segs=12)))
        p.append(nob(cyl(0.6, 0.15, loc=(sx * 2.4, 9.95, zt + 2.9), rot=(90, 0, 0), color="steel", segs=12)))
    p.append(bx((7.6, 0.8, 1.4), loc=(0, 11.2, zt + 2.9), color="enva_sign_red", b=0.05))
    for i in range(4):
        p.append(bx((0.8, 0.05, 1.3), loc=(-2.7 + i * 1.8, 10.78, zt + 2.9), rot=(0, 40, 0), color="enva_sign_white", b=0))
    p.append(cy(0.08, 1.4, loc=(0, 11.2, zt + 4.3), color="steel_dark", segs=6, bev=False))
    p.append(nob(cyl(0.3, 0.12, loc=(0, 10.95, zt + 4.9), rot=(90, 0, 0), color="enva_lens_red", segs=12)))
    p.append(bx((0.8, 0.5, 0.8), loc=(0, 11.2, zt + 4.9), color="enva_cab_black", b=0.04))
    ex(p, "Underway_Track_Buffer_Stop", "End-of-line buffer stop on 22 studs of track: rails bent up into a frame, "
       "hazard-striped headstock with two buffers, dead red lamp. ~10 x 24 x 6.5 studs.", roblox="Anchored.")


def maintenance_ladder():
    p = []
    H = 16.0
    for sx in (-0.65, 0.65):
        p.append(bx((0.14, 0.2, H + 3.0), loc=(sx, -0.8, (H + 3.0) / 2), color="enva_hazard", b=0.01))
    for i in range(int(H)):
        p.append(cy(0.06, 1.3, loc=(0, -0.8, 0.8 + i * 1.0), rot=(0, 90, 0), color="steel", segs=6, bev=False))
    for z in (1.0, H * 0.5, H - 0.5):
        for sx in (-0.65, 0.65):
            p.append(bx((0.12, 0.8, 0.12), loc=(sx, -0.4, z), color="steel_dark", b=0))
            p.append(bx((0.4, 0.1, 0.5), loc=(sx, -0.02, z), color="steel_dark", b=0))
    for z in range(7, int(H) + 2, 2):
        o = torus(0.95, 0.05, color="enva_hazard", seg=14, seg2=3, arc=200)
        K.move(o, rot=(0, 0, 170), loc=(0, -1.35, float(z)))
        p.append(nob(o))
    for k in range(5):
        a = math.radians(190 + k * 40)
        p.append(cy(0.04, H - 5.5, loc=(math.cos(a) * 0.95, -1.35 + math.sin(a) * 0.95, 7.0 + (H - 5.5) / 2 - 0.5), color="enva_hazard", segs=4, bev=False))
    for sx in (-0.65, 0.65):
        p.append(nob(tube([(sx, -0.8, H + 2.9), (sx, -0.8, H + 3.3), (sx, -0.1, H + 3.3), (sx, -0.1, H + 2.8)], radius=0.07, color="enva_hazard", segs=5)))
    p.append(bx((1.6, 0.12, 0.6), loc=(0, -0.8, 0.3), color="enva_hazard", b=0))
    ex(p, "Underway_Maintenance_Ladder", "Wall-mounted caged maintenance ladder 2.4 x 2.4 x 19.3 studs: hazard-yellow "
       "stiles, rungs every stud, safety cage from z=7, wall brackets (wall at y=0, ladder toward -Y).",
       roblox="Anchored. Use a TrussPart or ClimbableTag for the rung column.")


def floor_grate():
    p = []
    S = 6.0
    for (sx, sy, w, d) in ((0, -S / 2 + 0.4, S, 0.8), (0, S / 2 - 0.4, S, 0.8), (-S / 2 + 0.4, 0, 0.8, S - 1.6), (S / 2 - 0.4, 0, 0.8, S - 1.6)):
        p.append(bx((w, d, 0.6), loc=(sx, sy, 0.3), color="enva_concrete_old", b=0.04))
    for (sx, sy, w, d) in ((0, -S / 2 + 0.85, S - 1.6, 0.12), (0, S / 2 - 0.85, S - 1.6, 0.12), (-S / 2 + 0.85, 0, 0.12, S - 1.6), (S / 2 - 0.85, 0, 0.12, S - 1.6)):
        p.append(bx((w, d, 0.5), loc=(sx, sy, 0.35), color="steel_dark", b=0))
    for i in range(13):
        y = -S / 2 + 0.95 + i * (S - 1.9) / 12
        rot = (0, 0, 0)
        z = 0.5
        if i == 6:
            rot = (12, 0, 0)
            z = 0.35
        if i == 9:
            continue
        p.append(bx((S - 1.7, 0.1, 0.3), loc=(0, y, z), rot=rot, color="enva_galv_rusty", b=0))
    for x in (-1.4, 0.0, 1.4):
        p.append(bx((0.1, S - 1.7, 0.2), loc=(x, 0, 0.4), color="enva_galv_rusty", b=0))
    p.append(bx((S - 1.8, S - 1.8, 0.1), loc=(0, 0, 0.0), color="soot", b=0))
    p.append(moss((2.2, -2.2, 0.6), (1.0, 1.0, 0.12), seed=80))
    ex(p, "Underway_Floor_Grate", "Drainage / vent floor grate 6 x 6 x 0.6 studs in a concrete frame (one bar sagging, "
       "one missing). Set flush with the floor.", roblox="Anchored.")


BUILDERS = [("Underway_Tunnel_Straight", tunnel_straight), ("Underway_Tunnel_Curve", tunnel_curve),
            ("Underway_Tunnel_Junction", tunnel_junction), ("Underway_Platform_Straight", platform_straight),
            ("Underway_Platform_Stairs", platform_stairs), ("Underway_Station_Wall_Tiled", station_wall_tiled),
            ("Underway_Metro_Carriage", metro_carriage), ("Underway_Metro_Cab_Car", metro_cab_car),
            ("Underway_Maintenance_Locomotive", maintenance_locomotive), ("Underway_Turnstile", turnstile),
            ("Underway_Ticket_Machine", ticket_machine), ("Underway_Bench", metro_bench),
            ("Underway_Sign_Hanging", sign_hanging), ("Underway_Sign_Line_Map", sign_line_map),
            ("Underway_Track_Straight", track_straight), ("Underway_Track_Buffer_Stop", track_buffer_stop),
            ("Underway_Maintenance_Ladder", maintenance_ladder), ("Underway_Floor_Grate", floor_grate)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
