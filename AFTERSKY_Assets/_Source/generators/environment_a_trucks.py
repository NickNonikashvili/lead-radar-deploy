"""AFTERSKY - Environment/Graveyard_of_Trucks (spawn valley). Rusted semi cabs (one enterable hero cab with
seat, wheel, dash and spiderweb windshield), trailers, buses, train cars, containers, tyres and
'fallen domino' stacks. Front of every vehicle faces -Y; origin bottom-centre; 1 stud ~ 0.3 m.
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/environment_a_trucks.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from environment_a_common import *

CAT = CAT_TRUCKS


# =====================================================================================================
# shared vehicle parts
# =====================================================================================================
def dual_axle(y, z=1.75, r=1.75, outer=3.55, inner=2.45, detail=2, flat=(), spring=True):
    p = []
    p.append(cy(0.33, 2 * outer - 0.6, loc=(0, y, z), rot=(0, 90, 0), color="enva_frame", segs=10, bev=False))
    p.append(nob(sphere(0.62, loc=(0, y, z), color="enva_frame", segs=10, rings=6, scale=(1, 0.9, 0.85))))
    for sx in (-1, 1):
        fl = 0.12 if (sx in flat) else 0.0
        p += wheel((sx * outer, y, z), r=r, w=1.0, side=sx, detail=min(detail, 1), flat=fl, segs=20)
        p += wheel((sx * inner, y, z), r=r, w=1.0, side=sx, detail=0, flat=fl, segs=14)
        if spring:
            p.append(bx((0.42, 3.2, 0.32), loc=(sx * 1.6, y, z + 0.55), color="enva_frame", b=0.02))
    return p


def frame_rails(y0, y1, z=3.0, x=1.6, xmembers=()):
    p = []
    L = y1 - y0
    for sx in (-x, x):
        p.append(bx((0.42, L, 1.1), loc=(sx, (y0 + y1) / 2, z), color="enva_frame", b=0.04))
    for y in xmembers:
        p.append(bx((2 * x, 0.42, 0.7), loc=(0, y, z), color="enva_frame", b=0.03))
    return p


def mudflap(x, y, z_top=3.2, w=2.0, h=2.4):
    o = bx((w, 0.08, h), loc=(x, y, z_top - h / 2), rot=(6, 0, 0), color="rubber", b=0.02)
    return [o, bx((w + 0.3, 0.15, 0.15), loc=(x, y - 0.05, z_top), color="steel_dark")]


def fender_arc(cx, cy_, cz, R, a0, a1, half=0.95, outer_sign=1, color="enva_cab_red", n=14, extra=None):
    """Truck wheel fender: rolled-lip arc around a wheel, swept in the YZ plane."""
    prof = [(-half, 0.0), (half * 0.72, 0.0), (half, 0.22), (half * 1.03, 0.58), (half * 0.88, 0.58),
            (half * 0.86, 0.32), (half * 0.68, 0.12), (-half, 0.12)]
    if outer_sign < 0:
        prof = [(-u, v) for (u, v) in reversed(prof)]
    pts = arc_pts((cy_, cz), R, a0, a1, n, plane="YZ", z=cx)
    if extra:
        pts += extra
    return sweep(prof, pts, color, side=(1, 0, 0), name="fender")


def headlamp(loc, r=0.5, depth=0.7, rim="enva_chrome_pit", broken=False):
    x, y, z = loc
    p = [cy(r, depth, loc=(x, y + depth / 2, z), rot=(90, 0, 0), color=rim, segs=16),
         nob(torus(r * 0.95, 0.06, loc=(x, y - 0.02, z), rot=(90, 0, 0), color=rim, seg=16, seg2=5))]
    if broken:
        p.append(nob(cyl(r * 0.85, 0.05, loc=(x, y + 0.15, z), rot=(90, 0, 0), color="soot", segs=14)))
        p += xf(shards(-r * 0.8, r * 0.8, -r * 0.7, r * 0.7, 0.0, color="enva_lens_amber", n=3, seed=int(x * 10)),
                loc=(x, y + 0.05, z))
    else:
        p.append(nob(lathe([(0, -0.05), (r * 0.85, 0.0), (r * 0.82, 0.08)], loc=(x, y + 0.02, z), rot=(90, 0, 0),
                           color="enva_glass_grime", segs=16)))
    return p


def side_mirror(x_mount, y, z, sx):
    p = [nob(tube([(x_mount, y, z - 0.7), (x_mount + sx * 1.0, y - 0.15, z - 0.6)], radius=0.06, color="steel", segs=6)),
         nob(tube([(x_mount, y, z + 0.7), (x_mount + sx * 1.0, y - 0.15, z + 0.6)], radius=0.06, color="steel", segs=6)),
         bx((0.85, 0.22, 1.9), loc=(x_mount + sx * 1.3, y - 0.15, z), color="enva_cab_black", b=0.06),
         bx((0.72, 0.04, 1.72), loc=(x_mount + sx * 1.3, y - 0.03, z), color="mirror", b=0.01)]
    return p


def cab_seat(x, y, z, cover="enva_vinyl", torn=True, recline=-12, seed=0):
    rnd = random.Random(seed)
    p = [bx((1.3, 1.3, 0.6), loc=(x, y, z + 0.3), color="steel_dark", b=0.04),
         nob(cyl(0.42, 0.5, loc=(x, y, z + 0.8), color="rubber", segs=12)),
         box((2.0, 2.0, 0.6), loc=(x, y - 0.15, z + 1.3), color=cover, bevel=0.2, segments=2),
         bx((0.25, 1.7, 0.35), loc=(x - 1.0, y - 0.1, z + 1.3), color=cover, b=0.08)]
    back = [box((2.0, 0.6, 3.0), loc=(0, 0, 1.5), color=cover, bevel=0.22, segments=2),
            box((1.3, 0.5, 0.8), loc=(0, 0.05, 3.45), color=cover, bevel=0.18, segments=2),
            bx((0.1, 0.1, 0.5), loc=(-0.4, 0.05, 3.0), color="chrome"), bx((0.1, 0.1, 0.5), loc=(0.4, 0.05, 3.0), color="chrome")]
    if torn:
        back.append(nob(ico(0.35, loc=(0.35, -0.3, 1.9), color="enva_foam", subdiv=2, scale=(1.3, 0.4, 0.9))))
        p.append(nob(ico(0.4, loc=(x + 0.3, y - 0.4, z + 1.6), color="enva_foam", subdiv=2, scale=(1.2, 0.9, 0.35))))
    xf(back, rot=(recline, 0, 0), loc=(x, y + 0.95, z + 1.3))
    return p + back


def ash_on(parts_out, specs):
    for i, (loc, size, rot) in enumerate(specs):
        parts_out.append(ash_drift(loc, size, seed=i + 3, rot=rot))


# =====================================================================================================
# CONVENTIONAL (long-nose) SEMI TRACTOR
# =====================================================================================================
def conv_tractor(paint="enva_cab_red", interior=2, door_open=62, windshield="cracked", seed=0, sleeper=False,
                 stacks=2, flat=(), ash=True, hood_open=False, wheel_detail=2, glass_side="grime", axles=2):
    """Long-nose semi tractor, front -Y. interior: 0 none, 1 seats+wheel, 2 full hero interior."""
    rnd = random.Random(seed)
    p = []
    W = 8.0
    cab_y0, cab_y1 = -5.0, (1.6 if not sleeper else 6.0)
    cab_yc, cab_L = (cab_y0 + cab_y1) / 2, cab_y1 - cab_y0
    # ---------- chassis ----------
    ra = ((5.6, 9.4) if not sleeper else (8.0, 11.6)) if axles == 2 else ((7.2,) if not sleeper else (10.0,))
    rear_end = ra[-1] + 3.2
    p += frame_rails(-11.6, rear_end, xmembers=(-10.8, -5.2, 1.0, ra[0] - 1.0, rear_end - 0.8))
    p.append(bx((6.4, 0.45, 0.5), loc=(0, -8.6, 2.15), color="enva_frame", b=0.03))      # front I-beam axle
    for sx in (-1, 1):
        p.append(bx((0.4, 3.0, 0.12), loc=(sx * 1.6, -8.6, 2.5), color="enva_frame", b=0.02))
        p.append(bx((0.4, 2.2, 0.2), loc=(sx * 1.6, -8.6, 2.65), color="enva_frame", b=0.02))
        fl = 0.13 if sx in flat else 0.0
        p += wheel((sx * 3.5, -8.6, 1.75), r=1.75, w=1.1, side=sx, detail=wheel_detail, flat=fl)
    for y in ra:
        p += dual_axle(y, detail=wheel_detail, flat=flat)
    # ---------- bumper / grille / hood ----------
    p.append(box((8.6, 0.8, 1.3), loc=(0, -12.1, 2.35), rot=(0, 2.5, 0), color="enva_chrome_pit", bevel=0.18, segments=2))
    p.append(bx((0.4, 0.8, 0.8), loc=(-1.6, -11.6, 2.6), color="enva_frame"))
    p.append(bx((0.4, 0.8, 0.8), loc=(1.6, -11.6, 2.6), color="enva_frame"))
    hood_parts = []
    hood_parts.append(box((4.6, 6.8, 4.3), loc=(0, -8.3, 5.75), rot=(1.8, 0, 0), color=paint, bevel=0.45, segments=3,
                          taper=(0.9, 0.97)))
    for sx in (-1, 1):                                    # hood side louvres
        for i in range(4):
            hood_parts.append(bx((0.08, 0.9, 0.12), loc=(sx * 2.27, -7.2, 5.1 + i * 0.36), color="soot", b=0))
    hood_parts.append(bx((3.9, 0.3, 4.4), loc=(0, -11.5, 5.55), color="soot"))                     # grille back
    for (sz, lc) in (((4.5, 0.5, 0.38), (0, -11.75, 7.75)), ((4.5, 0.5, 0.38), (0, -11.75, 3.35)),
                     ((0.38, 0.5, 4.8), (-2.07, -11.75, 5.55)), ((0.38, 0.5, 4.8), (2.07, -11.75, 5.55))):
        hood_parts.append(bx(sz, loc=lc, color="enva_chrome_pit", b=0.08))
    for i in range(9):
        hood_parts.append(bx((0.1, 0.2, 4.0), loc=(-1.68 + i * 0.42, -11.7, 5.55), color="enva_chrome_pit", b=0))
    hood_parts.append(bx((3.8, 0.22, 0.12), loc=(0, -11.72, 5.6), color="enva_chrome_pit", b=0.015))
    hood_parts.append(nob(cyl(0.32, 0.12, loc=(0, -11.95, 7.75), rot=(90, 0, 0), color="enva_brass_old", segs=14, scale=(1.4, 1, 1))))
    hood_parts.append(nob(lathe([(0, 0), (0.12, 0.02), (0.06, 0.45), (0, 0.55)], loc=(0, -11.3, 7.95),
                                color="enva_chrome_pit", segs=8)))                          # bent ornament stub
    for sx in (-1, 1):
        hood_parts.append(nob(fender_arc(sx * 3.5, -8.6, 1.75, 2.25, -12, 170, outer_sign=sx, color=paint,
                                         extra=[(sx * 3.5, -11.3, 2.6)])))
        hood_parts.append(bx((0.15, 4.6, 1.6), loc=(sx * 2.42, -8.3, 3.7), color="soot"))         # inner splash
        hood_parts += headlamp((sx * 3.35, -10.4, 4.35), r=0.5, broken=(sx > 0))
        hood_parts.append(bx((0.5, 0.5, 0.5), loc=(sx * 3.35, -9.9, 3.9), color="steel_dark"))
        hood_parts.append(bx((0.15, 0.4, 0.3), loc=(sx * 4.42, -9.1, 3.85), color="enva_lens_amber", b=0))
    if hood_open:
        xf(hood_parts, loc=(0, 11.7, -1.8))
        xf(hood_parts, rot=(-62, 0, 0))
        xf(hood_parts, loc=(0, -11.7, 1.8))
        # engine block visible
        p.append(bx((3.0, 5.0, 2.6), loc=(0, -8.0, 5.0), color="steel_dark", b=0.15))
        p.append(bx((2.4, 4.4, 0.8), loc=(0, -8.0, 6.6), color="enva_frame", b=0.1))
        for i in range(6):
            p.append(nob(cyl(0.16, 0.6, loc=(0.9, -10.0 + i * 0.75, 6.8), rot=(0, 70, 0), color="rust", segs=8)))
        p.append(bx((4.2, 0.5, 3.6), loc=(0, -11.3, 5.3), color="enva_frame", b=0.05))      # radiator
    p += hood_parts
    # air cleaners on the cowl
    for sx in (-1, 1):
        p.append(cy(0.68, 2.8, loc=(sx * 4.45, cab_y0 - 0.55, 6.4), color="enva_chrome_pit", segs=16))
        p.append(nob(lathe([(0.0, 0.0), (0.7, 0.0), (0.72, 0.1), (0.5, 0.35), (0, 0.4)], loc=(sx * 4.45, cab_y0 - 0.55, 7.8),
                           color="enva_chrome_pit", segs=16)))
        for zz in (5.6, 7.1):
            p.append(nob(torus(0.7, 0.05, loc=(sx * 4.45, cab_y0 - 0.55, zz), color="steel_dark", seg=12, seg2=3)))
        p.append(bx((0.7, 0.3, 0.3), loc=(sx * 4.05, cab_y0 - 0.55, 6.6), color="steel_dark"))
    # ---------- cab shell ----------
    zf = 4.45
    p.append(bx((7.8, cab_L, 0.35), loc=(0, cab_yc, zf - 0.15), color="steel_dark", b=0.04))          # floor
    p.append(bx((7.8, 0.3, 3.9), loc=(0, cab_y0, zf + 1.95), color=paint, b=0.05))                     # firewall / cowl
    p.append(box((7.6, 1.4, 0.6), loc=(0, cab_y0 - 0.3, 8.1), rot=(-6, 0, 0), color=paint, bevel=0.2, segments=2))
    p.append(box((W + 0.1, cab_L + 0.4, 0.7), loc=(0, cab_yc + 0.05, 11.8), color=paint, bevel=0.3, segments=2,
                 taper=(0.97, 0.95)))                                                                   # roof
    p.append(bx((7.9, 0.3, 7.4), loc=(0, cab_y1, zf + 3.7), color=paint, b=0.06))                     # back wall
    p += window_frame(3.0, 1.4, "rubber", depth=0.38, bar=0.14, loc=(0, cab_y1, 9.9))
    p.append(bx((2.8, 0.06, 1.2), loc=(0, cab_y1 + 0.02, 9.9), color="enva_glass_grime", b=0.005))
    # windshield frame + panes (raked 14 deg)
    rk = -14
    p.append(bx((7.6, 0.45, 0.42), loc=(0, cab_y0 + 0.85, 11.33), color=paint, b=0.06))
    p.append(bx((7.6, 0.55, 0.35), loc=(0, cab_y0 + 0.12, 8.42), color=paint, b=0.06))
    p.append(bx((0.26, 0.32, 3.05), loc=(0, cab_y0 + 0.48, 9.87), rot=(rk, 0, 0), color="rubber", b=0.03))
    for sx in (-1, 1):
        p.append(bx((0.32, 0.4, 3.1), loc=(sx * 3.84, cab_y0 + 0.48, 9.87), rot=(rk, 0, 0), color=paint, b=0.06))
    for sx in (-1, 1):
        pane_c = (sx * 1.9, cab_y0 + 0.48, 9.87)
        state = windshield if sx > 0 else ("grime" if windshield == "cracked" else windshield)
        if state in ("cracked", "grime"):
            p.append(xf([bx((3.5, 0.045, 2.95), color="enva_glass" if state == "cracked" else "enva_glass_grime", b=0.005)],
                        rot=(rk, 0, 0), loc=pane_c)[0])
            p += xf([bx((3.58, 0.1, 0.08), loc=(0, 0, 1.47), color="rubber", b=0.01),
                     bx((3.58, 0.1, 0.08), loc=(0, 0, -1.47), color="rubber", b=0.01)], rot=(rk, 0, 0), loc=pane_c)
        if state == "cracked":
            p += xf(crack_web((0.35, 0.15), 3.5, 2.95, rays=12, rings=4, seed=seed + 7, thick=0.034), rot=(rk, 0, 0), loc=pane_c)
        elif state == "broken":
            p += xf(shards(-1.7, 1.7, -1.4, 1.4, 0.0, n=5, seed=seed + sx), rot=(rk, 0, 0), loc=pane_c)
    # exterior sun visor + roof marker lamps + horns
    p.append(bx((7.8, 1.1, 0.12), loc=(0, cab_y0 + 0.2, 11.95), rot=(9, 0, 0), color=paint, b=0.03))
    for i in range(5):
        p.append(bx((0.35, 0.2, 0.18), loc=(-1.6 + i * 0.8, cab_y0 - 0.32, 11.92), color="enva_lens_amber", b=0))
    for sx in (-1, 1):
        p.append(nob(lathe([(0.06, 0.0), (0.09, 0.9), (0.2, 1.3), (0.28, 1.45), (0.0, 1.46)],
                           loc=(sx * 1.2, cab_yc + 0.4, 12.35), rot=(90, 0, 0), color="enva_chrome_pit", segs=10)))
    # side walls
    for sx in (-1, 1):
        x = sx * 3.9
        open_side = (sx > 0 and door_open)
        p.append(bx((0.28, 0.45, 4.0), loc=(x, cab_y0 + 0.2, zf + 2.0), color=paint, b=0.05))       # A post low
        p.append(bx((0.28, 0.6, 7.3), loc=(x, cab_y0 + 6.2, zf + 3.65), color=paint, b=0.05))        # B post
        if sleeper:
            p.append(bx((0.26, cab_y1 - cab_y0 - 6.5, 7.2), loc=(x, (cab_y0 + 6.5 + cab_y1) / 2, zf + 3.6), color=paint, b=0.05))
            p += window_frame(1.6, 1.0, "rubber", depth=0.36, bar=0.12, loc=(x, cab_y0 + 8.5, 9.6), rot=(0, 0, 90))
            p.append(bx((0.06, 1.4, 0.8), loc=(x * 1.005, cab_y0 + 8.5, 9.6), color="enva_glass_grime", b=0.005))
        if open_side:
            p.append(bx((0.32, 5.8, 0.42), loc=(x, cab_y0 + 3.15, zf + 0.05), color=paint, b=0.04))  # sill
        else:
            p.append(bx((0.26, 5.8, 3.95), loc=(x, cab_y0 + 3.15, zf + 2.0), color=paint, b=0.05))   # door lower
            p.append(bx((0.04, 0.06, 3.7), loc=(x + sx * 0.14, cab_y0 + 0.42, zf + 2.05), color="soot", b=0))
            p.append(bx((0.04, 0.06, 3.7), loc=(x + sx * 0.14, cab_y0 + 5.9, zf + 2.05), color="soot", b=0))
            p.append(bx((0.16, 0.7, 0.18), loc=(x + sx * 0.18, cab_y0 + 5.1, 7.9), color="enva_chrome_pit", b=0.03))
            p.append(bx((0.22, 5.4, 0.16), loc=(x, cab_y0 + 3.15, 8.44), color="enva_chrome_pit", b=0.02))
            p += window_frame(5.4, 2.8, "rubber", depth=0.3, bar=0.14, loc=(x, cab_y0 + 3.15, 9.85), rot=(0, 0, 90))
            if glass_side == "grime":
                p.append(bx((0.05, 5.2, 2.6), loc=(x, cab_y0 + 3.15, 9.85), color="enva_glass_grime", b=0.005))
            else:
                p += xf(shards(-2.6, 2.6, -1.3, 1.3, 0.0, n=4, seed=seed + 11 + sx), rot=(0, 0, 90), loc=(x, cab_y0 + 3.15, 9.85))
        p += side_mirror(x, cab_y0 + 0.25, 9.9, sx)
    if door_open:
        p += cab_door(paint, door_open, (3.98, cab_y0 + 0.4), zf, seed)
    # steps, tanks, battery box
    p.append(cy(0.95, 4.2, loc=(3.25, cab_y0 + 2.9, 2.45), rot=(90, 0, 0), color="enva_alu", segs=18))
    p.append(cy(0.95, 3.6, loc=(-3.25, cab_y0 + 2.6, 2.45), rot=(90, 0, 0), color="enva_alu", segs=18))
    for sx in (-1, 1):
        for dy in (-1.2, 1.2):
            p.append(nob(torus(0.98, 0.05, loc=(sx * 3.25, cab_y0 + 2.8 + dy, 2.45), rot=(90, 0, 0), color="steel_dark", seg=14, seg2=3)))
    p.append(bx((1.3, 1.8, 0.12), loc=(3.5, cab_y0 + 2.9, 3.5), color="steel_light", b=0.02))
    p.append(bx((1.1, 1.6, 0.1), loc=(3.9, cab_y0 + 2.9, 1.25), color="steel_light", b=0.02))
    for dy in (-0.8, 0.8):
        p.append(bx((0.1, 0.1, 2.2), loc=(3.9, cab_y0 + 2.9 + dy, 2.3), color="steel_dark", b=0.01))
    # deck, fifth wheel, air tanks, stacks
    dy0 = cab_y1 + 0.2
    p.append(bx((4.4, 2.8, 0.12), loc=(0, dy0 + 1.4, 3.65), color="steel_light", b=0.02))
    fy = ra[0] + (1.9 if axles == 2 else 0.4)
    p.append(bx((3.4, 1.0, 0.6), loc=(0, fy, 3.75), color="steel_dark"))
    fw = slab([(-1.8, -1.6), (1.8, -1.6), (1.8, 1.0), (1.2, 1.6), (0.4, 1.6), (0.12, 0.1), (-0.12, 0.1), (-0.4, 1.6),
               (-1.2, 1.6), (-1.8, 1.0)], thickness=0.3, loc=(0, fy, 4.2), color="gunmetal")
    p.append(fw)
    p.append(cy(0.45, 3.0, loc=(0, dy0 + 0.9, 2.3), rot=(0, 90, 0), color="steel_dark", segs=12))
    for sx in (-1, 1)[:stacks] if stacks == 1 else (-1, 1):
        x = sx * 3.45
        yy = cab_y1 + 0.55
        p.append(cy(0.3, 11.4, loc=(x, yy, 9.0), color="enva_chrome_pit", segs=12, bev=False))
        p.append(cy(0.38, 3.6, loc=(x, yy, 8.0), color="enva_galv", segs=12, bev=False))
        p.append(nob(torus(0.32, 0.05, loc=(x, yy, 13.0), color="steel_dark", seg=14, seg2=4)))
        p.append(bx((0.18, 0.55, 0.18), loc=(x, yy - 0.35, 10.6), color="steel_dark"))
        p.append(bx((0.18, 0.55, 0.18), loc=(x, yy - 0.35, 6.4), color="steel_dark"))
        p.append(bx((0.6, 0.6, 0.04), loc=(x, yy + 0.15, 14.78), rot=(-28, 0, 0), color="rust", b=0.01))
        p.append(bx((1.0, 1.6, 1.0), loc=(x * 0.9, yy - 0.4, 3.2), color="rust", b=0.1))       # muffler
    # rear fenders + mud flaps
    for sx in (-1, 1):
        for y in ra:
            p.append(nob(fender_arc(sx * 3.0, y, 1.75, 2.1, 32, 148, half=1.15, outer_sign=sx, color="enva_galv", n=8)))
        p += mudflap(sx * 3.0, ra[-1] + 2.3)
    # ---------- interior ----------
    if interior:
        p += cab_interior(cab_y0, zf, seed, full=(interior >= 2), sleeper=sleeper, cab_y1=cab_y1)
    if ash:
        ash_on(p, [((0.3, -8.0, 7.7), (2.6, 3.6, 0.3), 5), ((0.6, cab_yc + 0.4, 12.1), (4.2, 3.6, 0.35), -10)])
        p.append(moss((-3.3, -7.6, 3.9), (1.2, 1.6, 0.18), seed=seed + 1))
    return p


def cab_door(paint, ang, hinge, zf, seed):
    d = []
    d.append(bx((0.12, 5.5, 3.95), loc=(-0.06, 2.75, zf + 2.0), color=paint, b=0.04))
    d.append(bx((0.16, 5.2, 3.6), loc=(-0.2, 2.75, zf + 2.05), color="enva_trim", b=0.04))
    d.append(bx((0.32, 1.7, 0.3), loc=(-0.38, 3.3, zf + 2.85), color="enva_trim", b=0.06))
    d.append(bx((0.12, 2.2, 1.0), loc=(-0.32, 3.0, zf + 1.0), color="enva_dash", b=0.03))           # door pocket
    d.append(bx((0.08, 0.62, 0.14), loc=(-0.34, 1.0, zf + 3.2), color="glow_lantern", b=0.02))     # glowing handle
    d.append(bx((0.08, 0.8, 0.26), loc=(-0.3, 1.0, zf + 3.2), color="enva_chrome_pit", b=0.02))
    d.append(bx((0.15, 0.7, 0.18), loc=(0.08, 4.6, zf + 3.45), color="enva_chrome_pit", b=0.03))
    d.append(bx((0.2, 5.5, 0.16), loc=(-0.1, 2.75, zf + 4.0), color="enva_chrome_pit", b=0.02))
    d += [bx((0.15, 0.18, 2.75), loc=(-0.1, 5.4, zf + 5.45), color="rubber"),
          bx((0.15, 5.3, 0.18), loc=(-0.1, 2.85, zf + 6.75), color="rubber"),
          bx((0.15, 0.18, 2.8), loc=(-0.1, 0.4, zf + 5.45), rot=(-14, 0, 0), color="rubber")]
    d += xf(shards(0.6, 5.2, zf + 4.1, zf + 4.9, 0.1, n=3, seed=seed + 4), rot=(0, 0, 90))
    for zz in (zf + 0.8, zf + 3.0):
        d.append(cy(0.1, 0.6, loc=(0.0, 0.05, zz), color="steel_dark", segs=8, bev=False))
    return xf(d, rot=(0, 0, -ang), loc=(hinge[0], hinge[1], 0))


def cab_interior(cab_y0, zf, seed, full=True, sleeper=False, cab_y1=1.6):
    p = []
    # dashboard
    p.append(bx((7.4, 1.3, 1.5), loc=(0, cab_y0 + 0.75, zf + 3.05), color="enva_dash", b=0.1))
    p.append(box((7.4, 1.0, 0.35), loc=(0, cab_y0 + 0.9, zf + 3.85), rot=(-8, 0, 0), color="enva_vinyl", bevel=0.12, segments=2))
    # instrument binnacle facing the driver (+X side)
    g = [bx((2.7, 0.7, 1.25), color="enva_dash", b=0.1),
         box((2.9, 0.9, 0.2), loc=(0, 0.1, 0.7), color="enva_dash", bevel=0.08, segments=2)]
    for (gx, gz, r) in ((-0.55, 0.08, 0.3), (0.55, 0.08, 0.3), (-1.08, 0.28, 0.15), (-1.08, -0.2, 0.15),
                        (1.08, 0.28, 0.15), (1.08, -0.2, 0.15), (0.0, -0.36, 0.12)):
        g.append(nob(cyl(r, 0.05, loc=(gx, 0.37, gz), rot=(90, 0, 0), color="enva_gauge", segs=16)))
        g.append(nob(cyl(r + 0.05, 0.05, loc=(gx, 0.34, gz), rot=(90, 0, 0), color="chrome", segs=12)))
        g.append(bx((0.03, 0.02, r * 0.85), loc=(gx + r * 0.25, 0.41, gz + r * 0.25), rot=(0, 35 + gx * 40, 0), color="ink", b=0))
    p += xf(g, rot=(-16, 0, 0), loc=(2.0, cab_y0 + 1.5, zf + 3.45))
    sw = [bx((1.5, 0.6, 1.5), color="enva_dash", b=0.08)]
    for i in range(3):
        for j in range(2):
            sw.append(nob(cyl(0.05, 0.22, loc=(-0.45 + i * 0.45, 0.35, 0.3 - j * 0.5), rot=(80, 0, 0), color="steel_light", segs=5)))
    p += xf(sw, rot=(-24, 0, -14), loc=(0.35, cab_y0 + 1.55, zf + 2.85))
    p.append(bx((2.0, 0.08, 0.7), loc=(-2.2, cab_y0 + 1.42, zf + 2.8), color="enva_trim", b=0.03))      # glovebox
    # steering column + wheel
    ctr = Vector((2.0, cab_y0 + 2.45, zf + 4.3))
    ax = Vector((0, math.sin(math.radians(50)), math.cos(math.radians(50))))
    base = ctr - ax * 1.7
    p.append(nob(tube([tuple(base), tuple(ctr - ax * 0.1)], radius=[0.16, 0.11], color="enva_dash", segs=10)))
    wh = [nob(torus(0.82, 0.07, color="enva_vinyl", seg=24, seg2=6)),
          nob(cyl(0.24, 0.16, color="enva_dash", segs=14)),
          nob(cyl(0.14, 0.05, loc=(0, 0, 0.09), color="enva_brass_old", segs=12))]
    for a in (90, 210, 330):
        ar = math.radians(a)
        wh.append(bx((0.75, 0.16, 0.05), loc=(math.cos(ar) * 0.5, math.sin(ar) * 0.5, -0.02), rot=(0, 0, a), color="enva_dash", b=0.02))
    p += xf(wh, rot=(-50, 0, 0), loc=tuple(ctr))
    # pedals
    for i, x in enumerate((1.45, 2.05, 2.7)):
        p.append(bx((0.38 if i < 2 else 0.6, 0.1, 0.45), loc=(x, cab_y0 + 1.75, zf + 0.6), rot=(-35, 0, 0), color="rubber", b=0.02))
        p.append(bx((0.06, 0.06, 0.8), loc=(x, cab_y0 + 1.55, zf + 1.0), rot=(-30, 0, 0), color="steel_dark", b=0))
    # seats
    sy = cab_y0 + 4.3
    p += cab_seat(2.0, sy, zf + 0.15, torn=True, seed=seed)
    p += cab_seat(-2.0, sy, zf + 0.15, cover="enva_vinyl", torn=full, recline=(14 if full else -12), seed=seed + 1)
    # gear stick
    p.append(nob(tube([(0.85, cab_y0 + 3.0, zf + 0.15), (0.9, cab_y0 + 2.8, zf + 1.6), (0.82, cab_y0 + 2.5, zf + 2.7)],
                      radius=0.06, color="steel_dark", segs=6, smooth=2)))
    p.append(nob(sphere(0.17, loc=(0.82, cab_y0 + 2.48, zf + 2.82), color="plastic_black", segs=10, rings=6)))
    p.append(nob(cone(0.35, 0.55, loc=(0.85, cab_y0 + 3.0, zf + 0.42), color="rubber", segs=10)))
    if full:
        # overhead console / CB radio, sun visors, photo, map, ash on the floor
        p.append(bx((2.6, 1.3, 0.5), loc=(0, cab_y0 + 1.3, 11.15), color="enva_dash", b=0.06))
        p.append(bx((1.4, 0.1, 0.32), loc=(0, cab_y0 + 0.62, 11.1), color="steel_dark", b=0.02))
        for i in range(3):
            p.append(nob(cyl(0.06, 0.08, loc=(-0.4 + i * 0.4, cab_y0 + 0.56, 11.1), rot=(90, 0, 0), color="chrome", segs=8)))
        p.append(nob(tube([(0.2, cab_y0 + 0.6, 11.0), (0.6, cab_y0 + 0.7, 10.2), (0.9, cab_y0 + 1.1, 9.8)], radius=0.03,
                          color="plastic_black", segs=5, smooth=3)))
        p.append(bx((0.35, 0.18, 0.5), loc=(0.95, cab_y0 + 1.15, 9.6), rot=(10, 0, 20), color="plastic_black", b=0.04))
        p.append(bx((2.6, 0.12, 1.0), loc=(2.0, cab_y0 + 1.1, 10.55), rot=(-12, 0, 0), color="enva_trim", b=0.04))
        p.append(bx((2.6, 0.8, 0.12), loc=(-2.0, cab_y0 + 1.3, 11.32), color="enva_trim", b=0.03))
        p.append(bx((0.55, 0.03, 0.38), loc=(2.35, cab_y0 + 1.18, 10.5), rot=(-12, 0, 4), color="paper", b=0.003))
        p.append(xf([sheet(1.4, 1.0, nx=6, ny=4, thickness=0.02, color="paper",
                           shape=lambda u, v: (0, 0.08 * math.sin(u * 7) + 0.1 * v, 0))], rot=(85, 0, 25),
                    loc=(-2.1, sy - 0.6, zf + 1.65))[0])
        p.append(ash_drift((0.3, cab_y0 + 3.8, zf + 0.05), (2.8, 1.6, 0.18), seed=seed + 21))
        p.append(bx((7.6, 0.15, 3.0), loc=(0, cab_y1 - 0.2, zf + 5.2), color="enva_trim", b=0.03))   # rear trim
        p.append(bx((0.15, 2.6, 2.4), loc=(-3.72, cab_y0 + 3.2, zf + 1.9), color="enva_trim", b=0.03))
    return p


# =====================================================================================================
# assets
# =====================================================================================================
def truck_cab_hero():
    p = conv_tractor(paint="enva_cab_red", interior=2, door_open=62, windshield="cracked", seed=1, flat=(-1,), axles=1)
    report(p, "Truck_Cab_Waking")
    org = origin_of(p)
    K.export_asset(p, "Truck_Cab_Waking", CAT, origin="bottom",
                   notes="Hero long-nose semi tractor, 25 x 13 x 15 studs. Driver door (+X side) hinged open. "
                         "Cab floor at z=4.45, driver seat centre (2.0, -0.7, 6.0). Spiderweb-cracked driver windshield.",
                   roblox="Anchored. Player spawns seated in the driver seat. _Glow = interior door handle "
                          "('the faintest glow'), set Neon at ~0.85 transparency. Collide with box parts for the shell.")
    # the exported mesh is re-centred on X/Y: bottom centre of the bounds. Interior check cameras:
    debug_view("cab_interior_door", (9.5, -3.0, 9.6), (0.5, -2.5, 7.2), lens=22, org=org)
    debug_view("cab_interior_driver", (2.0, 0.6, 10.0), (2.0, -6.0, 8.8), lens=16, org=org)
    debug_view("cab_front", (6.0, -26.0, 10.0), (0.0, -6.0, 8.0), lens=40, org=org)


# ---------------------------------------------------------------------------------------------------
def box_trailer(paint="enva_trailer_white", L=40.0, seed=0, door="open", torn=True, ash=True, interior=True, simple=False):
    """53'-style dry van shortened to a 40-stud module. Front (kingpin) at -Y."""
    rnd = random.Random(seed)
    p = []
    y0, y1 = -L / 2, L / 2
    zf, zr = 4.5, 13.6
    H = zr - zf
    # floor + subframe
    p.append(bx((8.4, L, 0.5), loc=(0, 0, zf - 0.25), color="enva_frame", b=0.04))
    for sx in (-1.5, 1.5):
        p.append(bx((0.3, L - 2, 0.7), loc=(sx, 0.5, zf - 0.85), color="enva_frame", b=0.03))
    for i in range(int(L / 3) if not simple else 0):
        p.append(bx((7.6, 0.25, 0.35), loc=(0, y0 + 1.5 + i * 3, zf - 0.65), color="enva_frame", b=0.02))
    p.append(bx((7.8, 7.0, 0.2), loc=(0, y0 + 3.6, zf - 1.3), color="steel_dark", b=0.03))
    p.append(cy(0.25, 0.6, loc=(0, y0 + 2.2, zf - 1.7), color="steel", segs=10))
    if interior:
        p.append(bx((8.0, L - 0.8, 0.1), loc=(0, 0, zf + 0.05), color="enva_plank", b=0.01))
    # side walls (with a torn-open section on +X)
    tear = (4.0, 9.0) if torn else None
    for sx in (-1, 1):
        x = sx * 4.14
        if sx > 0 and tear:
            segs_ = [(y0, tear[0]), (tear[1], y1)]
        else:
            segs_ = [(y0, y1)]
        for (a, b) in segs_:
            p.append(bx((0.12, b - a, H - 0.4), loc=(x, (a + b) / 2, zf + H / 2), color=paint, b=0.02))
        p.append(bx((0.32, L, 0.5), loc=(sx * 4.22, 0, zr - 0.2), color="enva_alu", b=0.05))
        p.append(bx((0.34, L, 0.85), loc=(sx * 4.24, 0, zf + 0.1), color="enva_alu", b=0.05))
        n = int(L / 2) if not simple else int(L / 4)
        for i in range(n + 1):
            y = y0 + 0.4 + i * (L - 0.8) / n
            if tear and sx > 0 and tear[0] < y < tear[1]:
                continue
            p.append(bx((0.06, 0.28, H - 1.2), loc=(sx * 4.22, y, zf + H / 2), color="enva_alu", b=0.01))
        if not simple:
            p += rivet_row((sx * 4.4, y0 + 0.6, zf + 0.25), (sx * 4.4, y1 - 0.6, zf + 0.25), int(L / 1.6), axis="X")
            p += rivet_row((sx * 4.38, y0 + 0.6, zr - 0.2), (sx * 4.38, y1 - 0.6, zr - 0.2), int(L / 1.6), axis="X")
        for k in range(4 if not simple else 0):                                         # dead marker lamps
            p.append(bx((0.12, 0.35, 0.22), loc=(sx * 4.43, y0 + 2 + k * 12, zf - 0.1), color="enva_lens_amber", b=0.03))
    if tear:
        # bent, peeled sheet hanging from the tear + exposed inner posts
        def curl(u, v):
            return (0.0, -0.9 * v * v - 0.4 * math.sin(u * 3.1) * v, 0.6 * v * u)
        s = sheet(tear[1] - tear[0], H * 0.7, nx=10, ny=8, thickness=0.05, color=paint, shape=curl)
        p.append(xf([s], rot=(0, 0, 90), loc=(4.2, (tear[0] + tear[1]) / 2, zr - 0.6))[0])
        for y in (tear[0] + 1.2, tear[0] + 2.6, tear[1] - 1.0):
            p.append(bx((0.2, 0.2, H - 0.8), loc=(3.95, y, zf + H / 2), color="enva_alu", b=0.02))
        p.append(bx((0.6, 1.4, 1.6), loc=(3.2, tear[0] + 2.2, zf + 0.85), rot=(0, 0, 12), color="enva_plank_dark", b=0.04))
    # roof, front wall, front corner caps
    p.append(bx((8.3, L - 0.2, 0.16), loc=(0, 0, zr + 0.02), color="enva_galv", b=0.02))
    for i in range(int(L / 4)):
        p.append(bx((8.2, 0.12, 0.06), loc=(0, y0 + 2 + i * 4, zr + 0.12), color="enva_galv", b=0.01))
    p.append(bx((8.4, 0.3, H), loc=(0, y0 + 0.15, zf + H / 2), color=paint, b=0.04))
    for sx in (-1, 1):
        p.append(bx((0.45, 0.45, H), loc=(sx * 4.05, y0 + 0.1, zf + H / 2), color="enva_alu", b=0.08))
    # rear frame + doors
    p.append(bx((8.7, 0.55, 0.9), loc=(0, y1, zr - 0.35), color="steel_dark", b=0.05))
    p.append(bx((8.7, 0.65, 0.8), loc=(0, y1, zf - 0.05), color="steel_dark", b=0.05))
    for sx in (-1, 1):
        p.append(bx((0.55, 0.6, H), loc=(sx * 4.05, y1, zf + H / 2), color="steel_dark", b=0.05))
        p.append(bx((0.5, 0.15, 0.7), loc=(sx * 3.3, y1 + 0.3, zf - 0.1), color="enva_lens_red", b=0.04))

    def rear_door(open_ang):
        d = [bx((3.65, 0.16, H - 1.3), loc=(-1.85, 0.0, 0), color=paint, b=0.03)]
        for xx in (-0.9, -2.8):
            d.append(nob(cyl(0.08, H - 1.1, loc=(xx, 0.22, 0), color="steel", segs=8)))
            d.append(bx((0.12, 0.25, 0.9), loc=(xx + 0.25, 0.3, -1.0), rot=(0, 0, 0), color="steel_dark", b=0.02))
            for zz in (-(H - 1.3) / 2 + 0.2, (H - 1.3) / 2 - 0.2):
                d.append(bx((0.35, 0.3, 0.3), loc=(xx, 0.2, zz), color="steel_dark", b=0.03))
        for zz in (-3.2, -1.0, 1.0, 3.2):
            d.append(bx((0.45, 0.25, 0.32), loc=(-0.12, 0.15, zz), color="steel_dark", b=0.03))
        d.append(bx((3.4, 0.04, 0.5), loc=(-1.85, 0.1, -(H - 1.3) / 2 + 0.6), color="hivis_orange", b=0.005))
        return xf(d, rot=(0, 0, open_ang))
    zc = zf + H / 2 + 0.05
    p += xf(rear_door(-112 if door == "open" else 0), loc=(3.7, y1 + 0.38, zc))
    p += mirror_parts(xf(rear_door(0), loc=(3.7, y1 + 0.38, zc)))
    # landing gear
    for sx in (-1, 1):
        p.append(bx((0.45, 0.45, 3.6), loc=(sx * 3.0, y0 + 8.0, 2.3), color="enva_frame", b=0.04))
        p.append(bx((0.38, 0.38, 1.6), loc=(sx * 3.0, y0 + 8.0, 0.9), color="steel_dark", b=0.03))
        p.append(bx((1.1, 1.1, 0.25), loc=(sx * 3.0, y0 + 8.0, 0.13), color="steel_dark", b=0.03))
        p.append(nob(tube([(sx * 3.0, y0 + 8.0, 3.6), (sx * 1.6, y0 + 10.5, 3.9)], radius=0.08, color="enva_frame", segs=6)))
    p.append(nob(tube([(-3.0, y0 + 8.0, 1.8), (3.0, y0 + 8.0, 1.8)], radius=0.08, color="enva_frame", segs=6)))
    p.append(nob(tube([(3.2, y0 + 8.0, 2.6), (3.7, y0 + 8.0, 2.6), (3.8, y0 + 8.2, 2.0)], radius=0.05, color="steel", segs=6)))
    # rear tandem + suspension + mud flaps + ICC bar
    for y in (y1 - 7.6, y1 - 4.2):
        if simple:
            for sx in (-1, 1):
                p += wheel((sx * 3.5, y, 1.75), r=1.75, w=1.1, side=sx, detail=0, segs=16)
            p.append(cy(0.33, 6.4, loc=(0, y, 1.75), rot=(0, 90, 0), color="enva_frame", segs=8, bev=False))
        else:
            p += dual_axle(y, detail=1, spring=False)
        for sx in (-1, 1):
            p.append(bx((0.4, 0.6, 1.4), loc=(sx * 1.5, y, 3.0), color="enva_frame", b=0.04))
            if not simple:
                p.append(nob(cyl(0.45, 0.7, loc=(sx * 1.5, y + 0.9, 3.3), color="rubber", segs=12)))
    p.append(bx((2.0, 7.0, 0.5), loc=(0, y1 - 5.9, 3.65), color="enva_frame", b=0.04))
    for sx in (-1, 1):
        p += mudflap(sx * 3.0, y1 - 2.2, z_top=3.6)
    p.append(bx((7.6, 0.4, 0.45), loc=(0, y1 - 0.2, 1.6), color="enva_frame", b=0.05))
    for sx in (-1, 1):
        p.append(bx((0.35, 0.35, 2.3), loc=(sx * 2.4, y1 - 0.5, 2.7), rot=(-12, 0, 0), color="enva_frame", b=0.03))
    if ash:
        ash_on(p, [((-1.5, -10, zr + 0.1), (4.5, 7.0, 0.5), 10), ((1.8, 8, zr + 0.1), (3.6, 9, 0.45), -5),
                   ((0.5, -2, zf + 0.1), (3.0, 4.0, 0.25), 0)])
        p.append(moss((-3.0, 12, zr + 0.1), (1.6, 2.4, 0.15), seed=seed + 4))
    return p


def trailer_box():
    p = box_trailer(seed=2)
    report(p, "Trailer_Box")
    K.export_asset(p, "Trailer_Box", CAT, origin="bottom",
                   notes="Dry-van box trailer module, 8.8 x 40 x 14 studs. Floor top z=4.6. Torn side panel shows interior.",
                   roblox="Anchored. Roof is walkable; pair with Truck cabs (kingpin at front -Y).")


# =====================================================================================================
# CAB-OVER (flat-nose) TRACTOR
# =====================================================================================================
def cabover_tractor(paint="enva_cab_cream", tilt=0.0, seed=0, axles=2, simple=False, windshield="grime", ash=True,
                    flat=(), stripe="enva_cab_blue"):
    rnd = random.Random(seed)
    p = []
    ra = (3.6, 7.4) if axles == 2 else (5.4,)
    rear_end = ra[-1] + 3.0
    p += frame_rails(-10.2, rear_end, xmembers=(-9.8, -4.0, ra[0] - 1.6, rear_end - 0.6))
    wd = 0 if simple else 1
    for sx in (-1, 1):
        p += wheel((sx * 3.5, -7.6, 1.75), r=1.75, w=1.1, side=sx, detail=wd, flat=(0.12 if sx in flat else 0.0))
    p.append(bx((6.2, 0.45, 0.5), loc=(0, -7.6, 2.15), color="enva_frame", b=0.03))
    for y in ra:
        if simple:
            for sx in (-1, 1):
                p += wheel((sx * 3.55, y, 1.75), r=1.75, w=1.0, side=sx, detail=0, segs=16)
            p.append(cy(0.33, 6.5, loc=(0, y, 1.75), rot=(0, 90, 0), color="enva_frame", segs=8, bev=False))
        else:
            p += dual_axle(y, detail=1, flat=flat)
    for sx in (-1, 1):
        for y in ra:
            p.append(nob(fender_arc(sx * 3.0, y, 1.75, 2.1, 35, 145, half=1.15, outer_sign=sx, color="enva_galv", n=7)))
        p += mudflap(sx * 3.0, ra[-1] + 2.3)
    fy = ra[0] + (1.9 if axles == 2 else 0.4)
    p.append(slab([(-1.8, -1.6), (1.8, -1.6), (1.8, 1.0), (1.2, 1.6), (0.4, 1.6), (0.12, 0.1), (-0.12, 0.1), (-0.4, 1.6),
                   (-1.2, 1.6), (-1.8, 1.0)], thickness=0.3, loc=(0, fy, 4.2), color="gunmetal"))
    p.append(bx((3.4, 1.0, 0.6), loc=(0, fy, 3.75), color="steel_dark"))
    if not simple:
        p.append(cy(0.95, 3.6, loc=(3.25, -2.2, 2.45), rot=(90, 0, 0), color="enva_alu", segs=16))
        p.append(bx((1.6, 2.4, 1.5), loc=(-3.2, -2.4, 2.6), color="enva_cab_black", b=0.06))
        p.append(bx((1.7, 2.5, 0.12), loc=(-3.2, -2.4, 3.4), color="steel_light", b=0.02))
        # engine under the cab (visible when the cab is tilted)
        p.append(bx((2.8, 4.4, 2.4), loc=(0, -6.6, 4.9), color="steel_dark", b=0.15))
        p.append(bx((2.0, 4.0, 0.6), loc=(0, -6.6, 6.35), color="enva_frame", b=0.12))
        p.append(nob(cyl(0.6, 0.9, loc=(1.9, -5.0, 5.6), rot=(0, 90, 0), color="rust", segs=12)))
        p.append(bx((4.6, 0.5, 3.8), loc=(0, -9.6, 5.4), color="enva_frame", b=0.05))
        for i in range(6):
            p.append(nob(cyl(0.12, 0.8, loc=(1.2, -8.4 + i * 0.7, 6.0), rot=(0, 60, 0), color="rust", segs=6)))
        p.append(cy(0.55, 2.0, loc=(-2.0, -4.6, 7.0), color="enva_chrome_pit", segs=12, bev=False))
    # exhaust stack on the chassis
    p.append(cy(0.3, 10.0, loc=(3.45, -2.9, 8.2), color="enva_chrome_pit", segs=12, bev=False))
    p.append(cy(0.38, 3.2, loc=(3.45, -2.9, 7.0), color="enva_galv", segs=12, bev=False))
    p.append(bx((0.6, 0.6, 0.04), loc=(3.45, -2.75, 13.25), rot=(-25, 0, 0), color="rust", b=0.01))
    # ---------------- cab ----------------
    c = []
    y0, y1, z0, z1 = -10.6, -3.9, 4.3, 12.9
    yc, zc = (y0 + y1) / 2, (z0 + z1) / 2
    c.append(box((8.0, y1 - y0, z1 - z0), loc=(0, yc, zc), color=paint, bevel=0.35, segments=2, taper=(0.97, 0.96)))
    c.append(bx((8.06, y1 - y0 - 0.6, 0.9), loc=(0, yc, 7.6), color=stripe, b=0.04))
    # windshield
    for sx in (-1, 1):
        pc = (sx * 1.86, y0 - 0.02, 10.2)
        st = windshield
        if st == "grime":
            c.append(bx((3.5, 0.06, 2.9), loc=pc, color="enva_glass_grime", b=0.005))
        elif st == "cracked":
            c.append(bx((3.5, 0.06, 2.9), loc=pc, color="enva_glass", b=0.005))
            c += xf(crack_web((sx * 0.3, 0.2), 3.5, 2.9, rays=9, rings=3, seed=seed + sx), loc=pc)
        else:
            c.append(bx((3.5, 0.05, 2.9), loc=(pc[0], pc[1] + 0.03, pc[2]), color="soot", b=0.005))
            c += xf(shards(-1.7, 1.7, -1.4, 1.4, 0.0, n=4, seed=seed + 3 + sx), loc=(pc[0], pc[1] - 0.02, pc[2]))
        c.append(bx((0.06, 0.08, 1.8), loc=(sx * 1.8, y0 - 0.08, 9.6), rot=(0, sx * 25, 0), color="plastic_black", b=0.01))
    c += window_frame(7.6, 3.2, "rubber", depth=0.2, bar=0.16, loc=(0, y0 - 0.02, 10.2), mullions=1)
    c.append(bx((8.0, 1.0, 0.14), loc=(0, y0 - 0.35, 12.0), rot=(10, 0, 0), color=paint, b=0.03))
    for i in range(5):
        c.append(bx((0.35, 0.2, 0.18), loc=(-1.6 + i * 0.8, y0 - 0.12, 12.75), color="enva_lens_amber", b=0.03))
    # grille + lamps + bumper
    c.append(bx((6.0, 0.12, 2.4), loc=(0, y0 - 0.02, 6.8), color="soot", b=0.02))
    for i in range(7):
        c.append(bx((6.0, 0.2, 0.12), loc=(0, y0 - 0.08, 5.8 + i * 0.33), color="enva_chrome_pit", b=0.015))
    c.append(nob(cyl(0.34, 0.1, loc=(0, y0 - 0.15, 8.25), rot=(90, 0, 0), color="enva_brass_old", segs=12, scale=(1.5, 1, 1))))
    for sx in (-1, 1):
        for k in range(2):
            c.append(bx((0.9, 0.2, 0.7), loc=(sx * (2.4 + k * 1.0), y0 - 0.06, 5.0), color="enva_chrome_pit", b=0.06))
            c.append(bx((0.75, 0.06, 0.55), loc=(sx * (2.4 + k * 1.0), y0 - 0.16, 5.0),
                        color=("soot" if (sx > 0 and k == 1) else "enva_glass_grime"), b=0.01))
    c.append(box((8.4, 0.8, 1.2), loc=(0, y0 - 0.35, 3.75), rot=(0, -2, 0), color="steel_dark", bevel=0.15, segments=2))
    # sides: door, windows, handles, mirrors, steps
    for sx in (-1, 1):
        x = sx * 4.0
        c += window_frame(3.6, 2.6, "rubber", depth=0.2, bar=0.14, loc=(x, y0 + 2.4, 10.3), rot=(0, 0, 90))
        if simple or sx < 0:
            c.append(bx((0.06, 3.3, 2.3), loc=(x, y0 + 2.4, 10.3), color="enva_glass_grime", b=0.005))
        else:
            c.append(bx((0.05, 3.3, 2.3), loc=(x - sx * 0.05, y0 + 2.4, 10.3), color="soot", b=0.005))
            c += xf(shards(-1.6, 1.6, -1.1, 1.1, 0.0, n=3, seed=seed + 9), rot=(0, 0, 90), loc=(x, y0 + 2.4, 10.3))
        c.append(bx((0.04, 0.06, 7.4), loc=(x + sx * 0.02, y0 + 0.5, 8.4), color="soot", b=0.005))
        c.append(bx((0.04, 0.06, 7.4), loc=(x + sx * 0.02, y0 + 4.4, 8.4), color="soot", b=0.005))
        c.append(bx((0.16, 0.7, 0.18), loc=(x + sx * 0.08, y0 + 3.9, 8.0), color="enva_chrome_pit", b=0.03))
        c += side_mirror(sx * 3.9, y0 + 0.2, 10.2, sx)
        c.append(nob(fender_arc(sx * 3.5, -7.6, 1.75, 2.2, 0, 180, outer_sign=sx, color="steel_dark", n=10)))
        c.append(bx((1.1, 1.2, 0.12), loc=(sx * 3.75, y0 + 0.9, 3.0), color="steel_light", b=0.02))
        c.append(bx((1.0, 1.1, 0.1), loc=(sx * 3.85, y0 + 0.9, 1.85), color="steel_light", b=0.02))
        c.append(bx((0.1, 0.1, 2.0), loc=(sx * 4.3, y0 + 0.9, 2.9), color="steel_dark", b=0.01))
        c.append(cy(0.06, 3.6, loc=(sx * 4.15, y0 + 4.6, 9.6), color="steel", segs=6, bev=False))   # grab handle
    c.append(nob(lathe([(0.05, 0.0), (0.08, 0.8), (0.18, 1.15), (0.24, 1.28), (0.0, 1.3)], loc=(1.4, -6.5, 12.95),
                       rot=(90, 0, 0), color="enva_chrome_pit", segs=8)))
    if ash and not tilt:
        c.append(ash_drift((0.4, yc, z1), (5.0, 4.2, 0.35), seed=seed + 31, rot=12))
    if tilt:
        xf(c, loc=(0, -y0, -z0))
        xf(c, rot=(tilt, 0, 0))
        xf(c, loc=(0, y0, z0))
        p.append(bx((0.6, 0.6, 0.6), loc=(0, y0 + 0.2, z0 - 0.1), color="steel_dark", b=0.05))      # hinge block
    p += c
    if ash:
        p.append(ash_drift((0.6, fy - 1.6, 3.65), (2.2, 1.8, 0.25), seed=seed + 33))
    return p


# =====================================================================================================
# CRUSHED CAR (layered scrap block)
# =====================================================================================================
def crushed_car(size=(14.0, 6.5, 4.2), paint="enva_cab_blue", seed=0):
    """A car flattened by a crusher: crumpled layers (floor pan, door band, squashed seats, roof skin) with
    pinched glass, a flattened wheel in its arch, bumpers, a lamp, torn flaps. Base on z=0, long axis X."""
    rnd = random.Random(seed)
    L, W, H = size
    p = []
    layers = [(0.0, 0.2, "enva_frame"), (0.2, 0.32, paint), (0.52, 0.16, "enva_seat_cloth"), (0.68, 0.32, paint)]
    for i, (z0, f, col) in enumerate(layers):
        h = H * f
        b = box((L * rnd.uniform(0.9, 1.0), W * rnd.uniform(0.88, 1.0), h), loc=(rnd.uniform(-0.3, 0.3), rnd.uniform(-0.2, 0.2), H * z0 + h / 2),
                rot=(rnd.uniform(-2, 2), rnd.uniform(-2, 2), rnd.uniform(-2.5, 2.5)), color=col, bevel=0.0)
        subdivide(b, cuts=6)
        add_noise(b, amount=0.32, scale=0.45, seed=seed + i)
        add_noise(b, amount=0.08, scale=2.2, seed=seed + 10 + i)
        p.append(nob(b))
    for sy in (-1, 1):                                          # pinched window strip
        for i in range(4):
            x = -L * 0.32 + i * L * 0.2 + rnd.uniform(-0.3, 0.3)
            p.append(bx((L * 0.16, 0.08, H * 0.1), loc=(x, sy * (W / 2 - 0.05), H * 0.6), rot=(rnd.uniform(-6, 6), 0, 0), color="enva_glass", b=0))
            p.append(bx((0.25, 0.15, H * 0.16), loc=(x - L * 0.1, sy * (W / 2 - 0.02), H * 0.6), rot=(0, rnd.uniform(-50, 50), 0), color=paint, b=0.02))
        p.append(bx((0.06, 0.1, H * 0.25), loc=(rnd.uniform(-1, 1), sy * (W / 2 + 0.02), H * 0.36), color="soot", b=0))
    w1 = wheel((0, 0, 0), r=1.25, w=0.7, side=-1, detail=1, rim="enva_chrome_pit", segs=18)
    xf(w1, scale=(1, 1, 0.6), loc=(L * 0.3, -W / 2 + 0.05, H * 0.33))
    w2 = wheel((0, 0, 0), r=1.25, w=0.7, side=-1, detail=0, segs=16)
    xf(w2, scale=(1, 1, 0.6), loc=(-L * 0.3, -W / 2 + 0.05, H * 0.3))
    p += w1 + w2
    p.append(box((0.8, W * 0.95, 0.7), loc=(-L / 2 - 0.2, 0, H * 0.3), rot=(0, 8, 0), color="enva_chrome_pit", bevel=0.12, segments=2))
    p.append(box((0.6, W * 0.9, 0.6), loc=(L / 2 + 0.15, 0, H * 0.38), rot=(0, -12, 3), color="steel_dark", bevel=0.1, segments=2))
    for sy in (-1, 1):
        p.append(bx((0.2, 1.1, 0.45), loc=(-L / 2 - 0.05, sy * (W / 2 - 1.0), H * 0.48), rot=(0, 10, 0), color="enva_glass_grime", b=0.02))
    p.append(bx((0.1, 1.6, 0.55), loc=(-L / 2 - 0.65, 0, H * 0.3), rot=(0, 8, 0), color="enva_sign_white", b=0.02))
    for i in range(3):                                          # torn sheet-metal flaps
        fl = sheet(rnd.uniform(1.2, 2.2), rnd.uniform(0.8, 1.5), nx=4, ny=4, thickness=0.04, color=paint,
                   shape=lambda u, v, k=i: (0, 0.5 * v * v + 0.2 * math.sin(u * 4 + k), 0))
        xf([fl], rot=(rnd.uniform(-30, 30), 0, 180 if i % 2 else 0), loc=(rnd.uniform(-L / 3, L / 3), (W / 2 if i % 2 == 0 else -W / 2), H * rnd.uniform(0.55, 0.95)))
        p.append(fl)
    p.append(nob(tube([(-L / 2 + 0.5, W / 2 - 0.5, H * 0.15), (-L / 2 - 0.8, W / 2 - 0.2, H * 0.1), (-L / 2 - 1.4, W / 2 + 0.3, H * 0.25)],
                      radius=0.12, color="rust", segs=6)))
    return p


# =====================================================================================================
# TRAILERS
# =====================================================================================================
def flatbed_trailer(L=40.0, seed=0, load=True):
    rnd = random.Random(seed)
    p = []
    y0, y1 = -L / 2, L / 2
    zd = 4.6
    for sx in (-1, 1):
        prof_h = [(sx * 1.6, -L / 2, 3.2), (sx * 1.6, L / 2, 3.2)]
        p.append(bx((0.35, L, 1.4), loc=(sx * 1.7, 0, zd - 0.9), color="enva_frame", b=0.03))
        p.append(bx((0.35, L, 0.5), loc=(sx * 4.1, 0, zd - 0.35), color="enva_frame", b=0.03))
        for i in range(int(L / 2.5)):                         # stake pockets / rub rail
            p.append(bx((0.3, 0.35, 0.35), loc=(sx * 4.3, y0 + 1.2 + i * 2.5, zd - 0.35), color="enva_frame", b=0.02))
    for i in range(int(L / 2)):
        p.append(bx((8.0, 0.3, 0.3), loc=(0, y0 + 1 + i * 2, zd - 0.6), color="enva_frame", b=0.02))
    # wooden deck: individual boards along the length, some missing / broken
    nb = 11
    for i in range(nb):
        x = -3.85 + i * 0.77
        if i in (3, 8):
            Lb = L * rnd.uniform(0.35, 0.55)
            p.append(bx((0.72, Lb, 0.22), loc=(x, y0 + Lb / 2, zd - 0.05), color="enva_plank", b=0.03))
            p.append(bx((0.72, L * 0.3, 0.22), loc=(x, y1 - L * 0.15, zd - 0.05), color="enva_plank", b=0.03))
        else:
            p.append(bx((0.72, L, 0.22), loc=(x, 0, zd - 0.05), color="enva_plank" if i % 3 else "enva_plank_dark", b=0.03))
    p.append(bx((8.4, 0.5, 1.2), loc=(0, y0 + 0.25, zd + 0.3), color="enva_frame", b=0.04))       # headboard sill
    p += window_frame(8.2, 5.5, "enva_galv", depth=0.25, bar=0.3, loc=(0, y0 + 0.25, zd + 3.6), mullions=3, transoms=1)
    p.append(bx((7.8, 7.0, 0.2), loc=(0, y0 + 3.6, zd - 1.6), color="steel_dark", b=0.03))
    # landing gear
    for sx in (-1, 1):
        p.append(bx((0.45, 0.45, 3.4), loc=(sx * 3.0, y0 + 8.0, 2.4), color="enva_frame", b=0.04))
        p.append(bx((0.38, 0.38, 1.6), loc=(sx * 3.0, y0 + 8.0, 0.9), color="steel_dark", b=0.03))
        p.append(bx((1.1, 1.1, 0.25), loc=(sx * 3.0, y0 + 8.0, 0.13), color="steel_dark", b=0.03))
    p.append(nob(tube([(-3.0, y0 + 8.0, 1.8), (3.0, y0 + 8.0, 1.8)], radius=0.08, color="enva_frame", segs=6)))
    for y in (y1 - 7.6, y1 - 4.2):
        p += dual_axle(y, detail=1, spring=False)
        for sx in (-1, 1):
            p.append(bx((0.4, 0.6, 1.4), loc=(sx * 1.6, y, 3.0), color="enva_frame", b=0.04))
    for sx in (-1, 1):
        p += mudflap(sx * 3.0, y1 - 2.2, z_top=3.7)
        p.append(bx((0.5, 0.15, 0.6), loc=(sx * 3.3, y1 + 0.05, zd - 0.4), color="enva_lens_red", b=0.04))
    p.append(bx((7.6, 0.4, 0.45), loc=(0, y1 - 0.2, 1.6), color="enva_frame", b=0.05))
    if load:
        # lumber bundle (strapped) + toppled crate + loose chains
        lb = []
        for i in range(4):
            for j in range(3):
                lb.append(bx((0.95, 14.0, 0.5), loc=(-1.5 + i * 1.0, 0, 0.27 + j * 0.52), color="enva_plank_dark" if (i + j) % 3 == 0 else "enva_plank", b=0.03))
        for yy in (-5, 0, 5):
            lb.append(bx((4.2, 0.12, 1.75), loc=(0, yy, 0.82), color="enva_rope", b=0.02))
        p += xf(lb, rot=(0, 0, 6), loc=(-1.2, -6.0, zd + 0.06))
        p.append(bx((4.0, 4.0, 3.5), loc=(1.5, 9.0, zd + 1.0), rot=(0, 22, 15), color="enva_plank", b=0.08))
        for e in ((-0.5, 7.5), (3.2, 10.5)):
            p.append(bx((0.2, 0.2, 3.8), loc=(e[0], e[1], zd + 1.0), rot=(0, 22, 15), color="enva_plank_dark", b=0.02))
        p += chain((-4.2, -1.0, zd), (-4.4, 3.0, 0.2), sag=0.6, r=0.08, color="rust_dark")
        p += chain((4.2, 2.0, zd), (2.8, 4.5, zd + 0.1), sag=-0.05, r=0.08, color="rust_dark")
    ash_on(p, [((-2.5, 12.0, zd + 0.1), (3.0, 4.5, 0.3), 0), ((2.8, -12.0, zd + 0.1), (2.2, 3.5, 0.25), 30)])
    return p


def tilted_trailer(angle=14.0, seed=0):
    """Box trailer with collapsed landing gear: nose in the dirt, rear propped on a crushed car (slide ramp)."""
    p = box_trailer(paint="enva_trailer_grey", seed=seed, torn=False, ash=False, interior=True, door="open")
    a = math.radians(angle)
    zf = -20.0 * math.sin(a) + 3.6 * math.cos(a)
    xf(p, rot=(angle, 0, 0))
    xf(p, loc=(0, 0, -zf))
    rear_y = 15.0 * math.cos(a)
    rear_z = 15.0 * math.sin(a) - zf
    car = crushed_car((13.5, 7.2, rear_z - 0.15), paint="enva_cab_green", seed=seed + 5)
    xf(car, rot=(0, 0, 90), loc=(0.3, rear_y - 1.5, 0))
    p += car
    ash_on(p, [((0.5, -6.0, 13.6 + (-6.0) * math.tan(a) - zf + 0.2), (4.0, 7.0, 0.4), 0)])
    return p


# =====================================================================================================
# CITY BUS
# =====================================================================================================
def city_bus(paint="enva_bus_cream", band="enva_bus_teal", seed=0, interior=True, broken=0.5, ash=True, mirrors=True):
    """40-stud city bus, front -Y, doors on the -X (curb) side."""
    rnd = random.Random(seed)
    p = []
    L, Wb = 39.0, 8.4
    y0, y1 = -L / 2, L / 2
    zb, zw0, zw1, zr = 1.3, 5.4, 9.3, 10.6
    ax = (-12.8, 9.4)
    wr = 1.6
    # wheels + axles
    for y in ax:
        for sx in (-1, 1):
            p += wheel((sx * 3.45, y, wr), r=wr, w=1.0, side=sx, detail=1, rim="steel_dark", segs=20)
            if y > 0:
                p += wheel((sx * 2.4, y, wr), r=wr, w=0.95, side=sx, detail=0, segs=14)
        p.append(cy(0.3, 6.4, loc=(0, y, wr), rot=(0, 90, 0), color="enva_frame", segs=8, bev=False))
    # lower body around the wheel arches
    arch = 2.25
    segs_ = [(y0, ax[0] - arch), (ax[0] + arch, ax[1] - arch), (ax[1] + arch, y1)]
    for sx in (-1, 1):
        x = sx * (Wb / 2 - 0.09)
        for (a, b) in segs_:
            p.append(bx((0.18, b - a, zw0 - zb), loc=(x, (a + b) / 2, (zb + zw0) / 2), color=paint, b=0.04))
        for y in ax:
            p.append(bx((0.18, 2 * arch + 0.2, zw0 - wr - arch + 0.3), loc=(x, y, zw0 - (zw0 - wr - arch + 0.3) / 2), color=paint, b=0.04))
            p.append(nob(fender_arc(sx * 3.95, y, wr, arch, 0, 180, half=0.32, outer_sign=sx, color="rubber", n=10)))
        p.append(bx((0.2, L - 0.4, 0.9), loc=(sx * (Wb / 2 - 0.05), 0, zw0 - 0.9), color=band, b=0.03))   # livery band
        p.append(bx((0.2, L - 0.4, 0.3), loc=(sx * (Wb / 2 - 0.05), 0, zb + 0.15), color="rubber", b=0.03))
    p.append(bx((Wb - 1.4, L - 1.0, 1.0), loc=(0, 0, zb + 0.5), color="enva_frame", b=0.04))                 # underbody
    p.append(bx((Wb - 0.3, L - 0.3, 0.3), loc=(0, 0, 4.0), color="steel_dark", b=0.03))                     # floor
    # window band: pillars + glass panes (some broken), roof
    nwin = 9
    span0, span1 = y0 + 3.0, y1 - 1.2
    pw = (span1 - span0) / nwin
    for sx in (-1, 1):
        x = sx * (Wb / 2 - 0.09)
        p.append(bx((0.2, L - 0.2, 0.5), loc=(x, 0, zw1 + 0.25), color=paint, b=0.03))
        p.append(bx((0.2, L - 0.2, zr - zw1 - 0.5), loc=(x, 0, (zw1 + 0.5 + zr) / 2), color=paint, b=0.03))
        for i in range(nwin + 1):
            y = span0 + i * pw
            p.append(bx((0.24, 0.4, zw1 - zw0), loc=(x, y, (zw0 + zw1) / 2), color="rubber", b=0.02))
        for i in range(nwin):
            y = span0 + (i + 0.5) * pw
            door = (sx < 0 and i in (4,))
            r = rnd.random()
            if door:
                continue
            if r < broken * 0.5:
                p += xf(shards(-pw / 2 + 0.2, pw / 2 - 0.2, zw0, zw1, 0.0, color="enva_glass", n=3, seed=seed * 13 + i * 2 + sx),
                        rot=(0, 0, 90), loc=(x, y, 0))
            else:
                p.append(bx((0.06, pw - 0.4, zw1 - zw0 - 0.1), loc=(x, y, (zw0 + zw1) / 2), color="enva_glass" if r > broken else "enva_glass_grime", b=0.005))
                if broken * 0.5 <= r < broken:
                    p += xf(crack_web((0.2, 0.3), pw - 0.4, zw1 - zw0 - 0.1, rays=7, rings=2, seed=seed + i), rot=(0, 0, 90), loc=(x, y, (zw0 + zw1) / 2))
    # front / rear segments of the side (driver cab area) and doors on -X
    p.append(box((Wb, 0.3, zr - zb), loc=(0, y1 - 0.15, (zb + zr) / 2), color=paint, bevel=0.2, segments=2))
    p.append(bx((Wb - 1.2, 0.08, 2.0), loc=(0, y1 + 0.02, 7.8), color="enva_glass_grime", b=0.01))
    p.append(bx((Wb + 0.1, 0.6, 1.2), loc=(0, y1 + 0.2, zb + 0.7), color="steel_dark", b=0.12))
    for sx in (-1, 1):
        p.append(bx((0.9, 0.12, 0.5), loc=(sx * 3.2, y1 + 0.05, 4.0), color="enva_lens_red", b=0.03))
    p.append(box((Wb + 0.05, 0.4, 3.6), loc=(0, y0 + 0.2, 3.1), color=paint, bevel=0.2, segments=2))        # front lower
    p.append(bx((Wb - 0.5, 0.15, 0.95), loc=(0, y0 + 0.02, zr - 0.6), color="soot", b=0.03))                # blank dest. sign
    p.append(box((Wb + 0.05, 0.5, 0.5), loc=(0, y0 + 0.25, zr - 0.05), color=paint, bevel=0.15, segments=2))
    ws_c = (0, y0 + 0.1, (zw0 - 0.8 + zw1 + 0.2) / 2)
    ws_h = zw1 + 0.2 - (zw0 - 0.8)
    p.append(bx((Wb - 0.6, 0.06, ws_h), loc=ws_c, color="enva_glass", b=0.01))
    p += xf(crack_web((1.8, -0.6), Wb - 0.6, ws_h, rays=10, rings=3, seed=seed + 2, y=-0.02), loc=ws_c)
    p += window_frame(Wb - 0.2, ws_h + 0.3, "rubber", depth=0.25, bar=0.2, loc=(ws_c[0], ws_c[1], ws_c[2]), mullions=1)
    p.append(box((Wb + 0.3, 0.7, 1.1), loc=(0, y0 - 0.2, zb + 0.6), color="steel_dark", bevel=0.15, segments=2))
    for sx in (-1, 1):
        p.append(bx((1.1, 0.12, 0.6), loc=(sx * 3.0, y0 - 0.02, 3.4), color="enva_chrome_pit", b=0.04))
        p.append(bx((0.95, 0.06, 0.45), loc=(sx * 3.0, y0 - 0.08, 3.4), color="enva_glass_grime", b=0.01))
        if mirrors:
            p += [nob(tube([(sx * 4.1, y0 + 0.6, 9.0), (sx * 4.6, y0 - 0.6, 9.4), (sx * 4.4, y0 - 1.3, 8.6)], radius=0.06,
                           color="steel", segs=6, smooth=2)),
                  bx((0.7, 0.2, 1.4), loc=(sx * 4.4, y0 - 1.35, 7.9), color="plastic_black", b=0.06)]
        p.append(bx((0.08, 0.06, 2.6), loc=(sx * 1.2, y0 - 0.05, 6.4), rot=(0, sx * 18, 0), color="plastic_black", b=0.01))
    # -X side door openings: front door (by the windscreen) + centre door (window slot 4)
    for (yc, w, ang) in ((y0 + 1.6, 2.6, 0.0), (span0 + 4.5 * pw, pw - 0.4, 70.0)):
        x = -(Wb / 2 - 0.09)
        for k in (-1, 1):
            leaf = [bx((0.1, w / 2 - 0.05, zw1 - zb - 0.4), loc=(0, -k * (w / 4), 0), color="rubber", b=0.02),
                    bx((0.06, w / 2 - 0.35, zw1 - zb - 1.4), loc=(-0.03, -k * (w / 4), 0.3), color="enva_glass_grime", b=0.005)]
            xf(leaf, rot=(0, 0, k * ang), loc=(x - 0.05, yc + k * (w / 2), (zb + zw1) / 2 + 0.2))
            p += leaf
        p.append(bx((0.3, w + 0.3, 0.3), loc=(x, yc, zw1 + 0.05), color="rubber", b=0.02))
    # roof: shell, AC pod, hatches
    p.append(box((Wb, L, 0.5), loc=(0, 0, zr), color=paint, bevel=0.22, segments=2))
    p.append(box((5.6, 7.0, 0.9), loc=(0, 6.0, zr + 0.65), color="enva_galv", bevel=0.25, segments=2))
    for i in range(5):
        p.append(bx((4.6, 0.12, 0.1), loc=(0, 3.4 + i * 1.3, zr + 1.12), color="soot", b=0.01))
    for y in (-10.0, -1.0):
        p.append(bx((2.2, 2.2, 0.3), loc=(0, y, zr + 0.35), color="plastic_grey", b=0.08))
    p.append(bx((2.0, 1.4, 1.6), loc=(0, y1 - 1.2, zr - 0.6), color="steel_dark", b=0.06))            # engine grille back
    if interior:
        for i in range(nwin):
            y = span0 + (i + 0.5) * pw
            for sx in (-1, 1):
                if sx < 0 and i == 4:
                    continue
                xs = sx * 2.6
                p.append(bx((2.4, 1.2, 0.35), loc=(xs, y, 5.3), color="enva_seat_blue", b=0.06))
                p.append(bx((2.4, 0.3, 1.8), loc=(xs, y + 0.55, 6.3), rot=(-8, 0, 0), color="enva_seat_blue", b=0.06))
                p.append(bx((0.2, 0.9, 1.1), loc=(xs, y, 4.65), color="steel_dark", b=0.02))
        for i in range(4):
            y = span0 + 2.0 + i * 7.5
            p.append(cy(0.06, zr - 4.0, loc=(1.2, y, (4.0 + zr) / 2), color="hivis", segs=6, bev=False))
        p.append(nob(tube([(1.2, span0, zr - 0.6), (1.2, span1, zr - 0.6)], radius=0.06, color="steel", segs=6)))
        p.append(nob(tube([(-1.2, span0, zr - 0.6), (-1.2, span1, zr - 0.6)], radius=0.06, color="steel", segs=6)))
        p.append(bx((2.0, 1.8, 1.0), loc=(2.6, y0 + 2.8, 5.0), color="enva_dash", b=0.08))       # driver's seat block
        p.append(nob(torus(0.7, 0.06, loc=(2.6, y0 + 1.6, 6.6), rot=(-60, 0, 0), color="enva_dash", seg=18, seg2=5)))
        p.append(bx((Wb - 0.6, 1.4, 1.6), loc=(0, y0 + 0.9, 5.3), color="enva_dash", b=0.1))
    if ash:
        ash_on(p, [((0.8, -8.0, zr + 0.25), (4.6, 8.0, 0.4), 10), ((-1.0, 14.5, zr + 0.25), (3.6, 5.0, 0.35), -6)])
        p.append(moss((2.5, -2.0, zr + 0.25), (2.0, 3.0, 0.15), seed=seed + 7))
    return p


# =====================================================================================================
# RAIL CARS
# =====================================================================================================
def rail_wheelset(y, gauge=4.7, r=1.1):
    out = [cy(0.18, gauge + 0.8, loc=(0, y, r), rot=(0, 90, 0), color="steel_dark", segs=8, bev=False)]
    for sx in (-1, 1):
        out.append(nob(lathe([(0.0, -0.22), (r * 1.12, -0.22), (r * 1.12, -0.12), (r, -0.08), (r * 0.96, 0.2), (0.3, 0.22), (0.0, 0.28)],
                             loc=(sx * gauge / 2, y, r), rot=(0, sx * 90, 0), color="enva_rail", segs=18)))
    return out


def bogie(yc, wb=5.6, gauge=4.7, r=1.1, color="enva_frame"):
    p = []
    for y in (yc - wb / 2, yc + wb / 2):
        p += rail_wheelset(y, gauge, r)
    for sx in (-1, 1):
        x = sx * (gauge / 2 + 0.45)
        p.append(bx((0.35, wb + 2.0, 1.0), loc=(x, yc, r + 0.25), color=color, b=0.05))
        for y in (yc - wb / 2, yc + wb / 2):
            p.append(bx((0.6, 1.0, 0.9), loc=(x, y, r), color=color, b=0.06))
        for k in (-1, 1):
            p.append(nob(cyl(0.22, 0.8, loc=(x, yc + k * 0.6, r + 0.95), color="steel", segs=8)))
    p.append(bx((gauge + 0.6, 1.4, 0.8), loc=(0, yc, r + 1.4), color=color, b=0.05))
    return p


def coupler(y, z, sgn):
    return [bx((0.7, 1.6, 0.6), loc=(0, y + sgn * 0.8, z), color="steel_dark", b=0.06),
            bx((1.1, 0.7, 0.9), loc=(0, y + sgn * 1.7, z), color="steel_dark", b=0.08)]


def passenger_car(paint="enva_train_maroon", band="enva_bus_cream", seed=0, L=40.0):
    rnd = random.Random(seed)
    p = []
    y0, y1 = -L / 2 + 1.0, L / 2 - 1.0
    zb = 3.9
    # carbody cross-section swept along the length (tumblehome sides + arched roof)
    prof = [(-4.4, 0.0), (4.4, 0.0), (4.5, 0.6), (4.5, 6.8), (4.3, 7.6), (3.5, 8.4), (1.8, 8.9), (0.0, 9.0),
            (-1.8, 8.9), (-3.5, 8.4), (-4.3, 7.6), (-4.5, 6.8), (-4.5, 0.6)]
    body = sweep(prof, [(0, y0, zb), (0, y1, zb)], paint, name="carbody")
    p.append(body)
    p.append(sweep([(u * 1.006, v) for (u, v) in [(-4.5, 3.4), (4.5, 3.4), (4.5, 6.4), (-4.5, 6.4)]],
                   [(0, y0 + 0.3, zb), (0, y1 - 0.3, zb)], band, name="band"))
    for sx in (-1, 1):
        x = sx * 4.55
        n = 9
        for i in range(n):
            y = y0 + 5.0 + i * (y1 - y0 - 10.0) / (n - 1)
            st = rnd.random()
            p += window_frame(2.6, 2.4, "enva_alu", depth=0.12, bar=0.14, loc=(x, y, zb + 4.9), rot=(0, 0, 90))
            p.append(bx((0.06, 2.35, 2.15), loc=(x, y, zb + 4.9), color="soot" if st < 0.35 else ("enva_glass" if st > 0.7 else "enva_glass_grime"), b=0.005))
            if st < 0.35:
                p += xf(shards(-1.1, 1.1, -1.0, 1.0, 0.0, n=2, seed=seed + i * 5 + sx), rot=(0, 0, 90), loc=(x + sx * 0.03, y, zb + 4.9))
        for y in (y0 + 2.0, y1 - 2.0):
            p.append(bx((0.1, 2.4, 6.4), loc=(x, y, zb + 3.6), color=paint, b=0.03))
            p.append(bx((0.12, 1.4, 1.6), loc=(x, y, zb + 5.4), color="enva_glass_grime", b=0.01))
            p.append(bx((0.06, 0.06, 6.2), loc=(x + sx * 0.06, y - 1.2, zb + 3.6), color="soot", b=0.005))
            p.append(bx((0.06, 0.06, 6.2), loc=(x + sx * 0.06, y + 1.2, zb + 3.6), color="soot", b=0.005))
            p.append(cy(0.05, 3.0, loc=(x + sx * 0.15, y + 1.45, zb + 3.0), color="steel", segs=6, bev=False))
        p.append(bx((0.15, L - 2.4, 0.4), loc=(sx * 4.4, 0, zb + 0.1), color="steel_dark", b=0.03))
    for (y, sg) in ((y0, -1), (y1, 1)):
        p.append(bx((5.6, 0.6, 7.6), loc=(0, y + sg * 0.25, zb + 3.9), color="rubber", b=0.1))
        for k in range(5):
            p.append(bx((5.9, 0.12, 7.9), loc=(0, y + sg * (0.1 + k * 0.12), zb + 3.9), color="rubber", b=0.02))
        p.append(bx((2.4, 0.15, 5.6), loc=(0, y + sg * 0.7, zb + 3.3), color="enva_trim", b=0.03))
        p += coupler(y, 2.8, sg)
    for yc in (y0 + 6.0, y1 - 6.0):
        p += bogie(yc)
    p.append(bx((7.0, L - 6.0, 1.0), loc=(0, 0, zb - 0.4), color="enva_frame", b=0.05))
    for i, (x, y, sz) in enumerate(((-1.8, -3, (2.4, 4.0, 1.4)), (1.6, 4, (2.6, 3.0, 1.3)), (0.0, 0.0, (1.0, 8.0, 0.8)))):
        p.append(bx(sz, loc=(x, y, zb - 1.3), color="steel_dark", b=0.06))
    for y in (-10, -2, 6, 13):
        p.append(nob(sphere(0.7, loc=(0, y, zb + 8.95), color="enva_galv", segs=10, rings=5, scale=(1, 1, 0.4))))
    ash_on(p, [((1.2, -8, zb + 8.9), (4.2, 9.0, 0.45), 0), ((-1.5, 9, zb + 8.9), (3.2, 6.0, 0.35), 10)])
    p.append(moss((2.2, 2.0, zb + 8.7), (2.0, 3.0, 0.2), seed=seed + 2))
    return p


def boxcar(paint="enva_boxcar", seed=0, L=40.0, door_open=0.6, bogies=(True, True)):
    rnd = random.Random(seed)
    p = []
    y0, y1 = -L / 2 + 1.0, L / 2 - 1.0
    zb, H, Wc = 4.0, 9.8, 9.2
    p.append(bx((Wc, y1 - y0, 0.6), loc=(0, 0, zb + 0.3), color="enva_frame", b=0.05))
    p.append(bx((7.0, L - 6.0, 1.2), loc=(0, 0, zb - 0.5), color="enva_frame", b=0.05))
    for sx in (-1, 1):
        x = sx * Wc / 2
        p.append(bx((0.15, y1 - y0, H), loc=(x - sx * 0.08, 0, zb + 0.6 + H / 2), color=paint, b=0.03))
        n = 15
        for i in range(n + 1):
            y = y0 + 0.4 + i * (y1 - y0 - 0.8) / n
            if abs(y) < 3.6:
                continue
            p.append(bx((0.22, 0.45, H - 0.4), loc=(x + sx * 0.06, y, zb + 0.6 + H / 2), color=paint, b=0.04))
        p.append(bx((0.3, y1 - y0, 0.45), loc=(x, 0, zb + 0.6 + H), color=paint, b=0.04))
        p.append(bx((0.3, y1 - y0, 0.5), loc=(x, 0, zb + 0.8), color=paint, b=0.04))
        # sliding plug door (offset), tracks
        dy = 3.4 * door_open * (1 if sx > 0 else 0.3)
        p.append(bx((0.18, 7.2, H - 0.4), loc=(x + sx * 0.3, dy, zb + 0.6 + H / 2), color=paint, b=0.04))
        for k in range(5):
            p.append(bx((0.12, 0.25, H - 0.6), loc=(x + sx * 0.42, dy - 3.0 + k * 1.5, zb + 0.6 + H / 2), color=paint, b=0.02))
        p.append(nob(cyl(0.07, H - 0.8, loc=(x + sx * 0.5, dy + 3.2, zb + 0.6 + H / 2), color="steel", segs=6)))
        p.append(bx((0.2, 15.0, 0.25), loc=(x + sx * 0.25, 0, zb + 0.6 + H + 0.05), color="steel_dark", b=0.02))
        p.append(bx((0.2, 15.0, 0.25), loc=(x + sx * 0.25, 0, zb + 0.85), color="steel_dark", b=0.02))
        if sx > 0 and door_open > 0:
            p.append(bx((0.06, 3.0, H - 0.6), loc=(x - 0.1, -3.6 + 3.4 * door_open - 3.0, zb + 0.6 + H / 2), color="soot", b=0.005))
        # corner ladders + grab irons
        for y in (y0 + 0.8, y1 - 0.8):
            for k in range(6):
                p.append(cy(0.05, 1.0, loc=(x + sx * 0.3, y - math.copysign(0.5, y), zb + 1.3 + k * 1.4), rot=(90, 0, 0), color="steel", segs=6, bev=False))
    p.append(box((Wc + 0.2, y1 - y0 + 0.2, 0.5), loc=(0, 0, zb + 0.6 + H + 0.25), color=paint, bevel=0.15, segments=2))
    for i in range(13):
        p.append(bx((Wc - 0.4, 0.2, 0.2), loc=(0, y0 + 1.5 + i * (y1 - y0 - 3) / 12, zb + 0.6 + H + 0.55), color=paint, b=0.03))
    for (y, sg) in ((y0, -1), (y1, 1)):
        p.append(bx((Wc, 0.25, H), loc=(0, y, zb + 0.6 + H / 2), color=paint, b=0.04))
        for k in range(4):
            p.append(bx((Wc - 0.6, 0.2, 0.35), loc=(0, y + sg * 0.15, zb + 2.2 + k * 2.3), color=paint, b=0.03))
        p += coupler(y, 2.8, sg)
    p.append(nob(torus(0.7, 0.06, loc=(2.8, y1 + 0.4, zb + 8.6), rot=(90, 0, 0), color="steel_dark", seg=16, seg2=4)))
    p.append(cy(0.06, 0.6, loc=(2.8, y1 + 0.2, zb + 8.6), rot=(90, 0, 0), color="steel_dark", segs=6, bev=False))
    for yc, keep in zip((y0 + 5.5, y1 - 5.5), bogies):
        if keep:
            p += bogie(yc)
    ash_on(p, [((1.0, -9, zb + 11.0), (5.0, 8.0, 0.45), 0), ((-1.2, 8, zb + 11.0), (4.0, 6.0, 0.4), 15)])
    return p


# =====================================================================================================
# SHIPPING CONTAINERS
# =====================================================================================================
def container(L=20.0, paint="enva_cont_blue", seed=0, doors=(0, 0), ash=True, pitch=0.95, open_side=0):
    """ISO container (L x 8 x 8.5 studs), doors at +Y. doors = open angles of the two leaves (deg)."""
    rnd = random.Random(seed)
    p = []
    W, H = 8.0, 8.5
    y0, y1 = -L / 2, L / 2
    for sx in (-1, 1):
        if sx == open_side:
            continue
        o = corrugated(L - 1.0, H - 1.0, paint, pitch=pitch, depth=0.17, thick=0.05, loc=(sx * (W / 2 - 0.12), 0, H / 2), rot=(0, 0, 90 if sx > 0 else -90))
        p.append(o)
    p.append(corrugated(W - 1.0, H - 1.0, paint, pitch=pitch, depth=0.17, loc=(0, y0 + 0.12, H / 2), rot=(0, 0, 0)))
    p.append(bx((W - 0.2, L - 0.2, 0.15), loc=(0, 0, H - 0.25), color=paint, b=0.02))
    for i in range(int(L / 1.2)):
        p.append(bx((W - 0.6, 0.35, 0.06), loc=(0, y0 + 0.8 + i * 1.2, H - 0.15), color=paint, b=0))
    for sx in (-1, 1):
        for zz, hh in ((0.35, 0.7), (H - 0.3, 0.6)):
            p.append(bx((0.4, L - 0.8, hh), loc=(sx * (W / 2 - 0.2), 0, zz), color=paint, b=0.04))
    for yy in (y0 + 0.2, y1 - 0.2):
        for zz, hh in ((0.35, 0.7), (H - 0.3, 0.6)):
            p.append(bx((W - 0.8, 0.4, hh), loc=(0, yy, zz), color=paint, b=0.04))
    p.append(bx((W - 0.4, L - 0.4, 0.25), loc=(0, 0, 0.35), color="enva_plank_dark", b=0.02))
    for sx in (-1, 1):
        for yy in (y0 + 0.2, y1 - 0.2):
            p.append(bx((0.4, 0.4, H), loc=(sx * (W / 2 - 0.2), yy, H / 2), color=paint, b=0.03))
            for zz in (0.3, H - 0.3):
                p.append(bx((0.62, 0.62, 0.55), loc=(sx * (W / 2 - 0.28), yy - math.copysign(0.08, yy), zz), color="steel_dark", b=0.05))
                p.append(bx((0.32, 0.05, 0.22), loc=(sx * (W / 2 - 0.28), yy + math.copysign(0.24, yy), zz), color="soot", b=0))
    # doors at +Y (two leaves, 4 locking bars)
    for k, (sx, ang) in enumerate(((-1, doors[0]), (1, doors[1]))):
        lf = [bx(((W - 0.8) / 2, 0.12, H - 1.0), loc=(-sx * (W - 0.8) / 4, 0, 0), color=paint, b=0.02)]
        for kk in range(4):
            lf.append(bx(((W - 0.8) / 2 - 0.3, 0.1, 0.35), loc=(-sx * (W - 0.8) / 4, 0.08, -3.0 + kk * 2.0), color=paint, b=0.02))
        for bxp in (0.9, 2.6):
            xx = -sx * bxp
            lf.append(nob(cyl(0.07, H - 0.9, loc=(xx, 0.25, 0), color="steel", segs=6)))
            lf.append(bx((0.12, 0.3, 0.9), loc=(xx + sx * 0.25, 0.32, -0.9), color="steel_dark", b=0.02))
            for zz in (-(H - 1.0) / 2 + 0.15, (H - 1.0) / 2 - 0.15):
                lf.append(bx((0.32, 0.3, 0.28), loc=(xx, 0.2, zz), color="steel_dark", b=0.02))
        for zz in (-3.2, -1.1, 1.1, 3.2):
            lf.append(bx((0.35, 0.22, 0.3), loc=(-0.1 * sx, 0.12, zz), color="steel_dark", b=0.02))
        xf(lf, rot=(0, 0, -sx * ang), loc=(sx * (W / 2 - 0.4), y1 - 0.06, H / 2))
        p += lf
    if doors[0] or doors[1]:
        p.append(bx((W - 0.6, 0.05, H - 1.2), loc=(0, y0 + 0.4, H / 2), color="soot", b=0.005))
    if ash:
        ash_on(p, [((rnd.uniform(-1, 1), rnd.uniform(-L / 4, L / 4), H - 0.1), (4.0, min(L * 0.4, 8.0), 0.35), rnd.uniform(0, 40))])
    return p


# =====================================================================================================
# DOMINO helpers
# =====================================================================================================
def domino_positions(angles, w, h):
    """Pivot x positions for blocks (w wide, h tall) rolled toward +X by decreasing angles, each resting on
    the next: block i's top-right edge touches block i+1's left face."""
    xs = [0.0]
    for i in range(len(angles) - 1):
        a, b = math.radians(angles[i]), math.radians(angles[i + 1])
        T = (xs[i] + h * math.sin(a), h * math.cos(a))
        t = (T[1] - w * math.sin(b)) / math.cos(b)
        xs.append(T[0] + w * math.cos(b) - t * math.sin(b) + 0.05)
    return xs


def roll(parts, angle, pivot_local_x, x):
    xf(parts, loc=(-pivot_local_x, 0, 0))
    xf(parts, rot=(0, angle, 0))
    xf(parts, loc=(x, 0, 0))
    return parts


# =====================================================================================================
# assets
# =====================================================================================================
def ex(p, name, notes, roblox="Anchored static prop.", **kw):
    cleanup_scene(p)
    report(p, name)
    return K.export_asset(p, name, CAT, origin="bottom", notes=notes, roblox=roblox, **kw)


def truck_cab_sleeper():
    p = conv_tractor(paint="enva_cab_blue", interior=1, door_open=0, windshield="broken", seed=4, sleeper=True,
                     flat=(1,), glass_side="broken", axles=2, wheel_detail=1)
    ex(p, "Truck_Cab_Sleeper", "Long-nose sleeper tractor, 6x4, ~29 x 12 x 15 studs. Broken windscreen, flat tyres.")


def truck_cab_cabover():
    p = cabover_tractor(paint="enva_cab_cream", tilt=48, seed=5, windshield="broken", stripe="enva_cab_red")
    ex(p, "Truck_Cab_Cabover_Tilted", "Flat-nose cab-over tractor with the cab tilted forward on its hinge, engine exposed. "
       "~25 x 12 x 13 studs.")


def truck_cab_on_side():
    p = conv_tractor(paint="enva_cab_orange", interior=1, door_open=0, windshield="broken", seed=6, hood_open=False,
                     glass_side="broken", axles=1, ash=False, wheel_detail=1)
    xf(p, rot=(0, -90, 0))
    p.append(ash_drift((-4.0, -2.0, 4.1), (5.0, 7.0, 0.5), seed=60))
    p.append(ash_drift((-4.0, -9.0, 2.3), (3.0, 4.0, 0.4), seed=61))
    ex(p, "Truck_Cab_On_Side", "Long-nose tractor rolled onto its passenger side, 21 x 15 x 10 studs. Climbable.")


def trailer_flatbed():
    p = flatbed_trailer(seed=7)
    ex(p, "Trailer_Flatbed", "Flatbed trailer 40 x 8.8 studs, deck top z=4.7, with a strapped lumber load and a tipped crate. "
       "Place two with a 6-10 stud gap for the jump lesson.")


def trailer_tilted():
    p = tilted_trailer(14.0, seed=8)
    ex(p, "Trailer_Box_Tilted", "Box trailer tilted 14 deg: collapsed landing gear, nose on the ground, rear propped on a "
       "crushed car. Roof is a 40-stud slide.", roblox="Anchored. Roof slope for the slide lesson (sliding enabled on roof).")


def bus_city():
    p = city_bus(seed=9)
    ex(p, "Bus_City", "City bus 39 x 8.4 x 11.5 studs, doors on -X. Broken windows show seats.")


def bus_on_side():
    p = city_bus(paint="enva_bus_yellow", band="enva_cab_black", seed=10, broken=0.7, ash=False, mirrors=False)
    xf(p, rot=(0, 90, 0))
    zmin = min((o.matrix_world @ v.co).z for o in p for v in o.data.vertices)
    xf(p, loc=(0, 0, -zmin))
    p.append(ash_drift((3.0, -8.0, 8.35), (3.6, 10.0, 0.45), seed=70))
    p.append(ash_drift((3.4, 12.0, 8.35), (3.0, 7.0, 0.4), seed=71))
    p.append(moss((7.5, 2.0, 8.3), (2.0, 4.0, 0.15), seed=72))
    ex(p, "Bus_On_Side", "Bus lying on its driver side, door side up: 11.5 W x 39 L x ~8.6 H studs. Mantle-over lesson; "
       "the open doors and broken windows on top drop into the cabin.")


def train_passenger():
    p = passenger_car(seed=11)
    ex(p, "Train_Passenger_Car", "Passenger coach (shortened) 40 x 9.2 x 13 studs on two bogies (gauge 4.7).")


def train_boxcar():
    p = boxcar(seed=12)
    ex(p, "Train_Boxcar", "Freight boxcar 40 x 10 x 15 studs, sliding door half open.")


def train_boxcar_derailed():
    p = boxcar(paint="enva_cab_orange", seed=13, door_open=0.0, bogies=(True, False))
    xf(p, rot=(-5.0, 0, 0))
    roll(p, 20.0, 4.6, 0.0)
    zmin = min((o.matrix_world @ v.co).z for o in p for v in o.data.vertices)
    xf(p, loc=(0, 0, -zmin))
    loose = bogie(0.0)
    xf(loose, rot=(0, 0, 32), loc=(-9.0, 12.0, 0))
    xf(loose, rot=(0, -8, 0))
    zl = min((o.matrix_world @ v.co).z for o in loose for v in o.data.vertices)
    xf(loose, loc=(0, 0, -zl))
    p += loose
    ex(p, "Train_Boxcar_Derailed", "Derailed boxcar rolled 24 deg onto its side with a torn-off bogie beside it. "
       "~26 x 40 x 15 studs. The leaning flank is the wall-run surface.",
       roblox="Anchored. Tag the -X flank for wall-running.")


def container_20():
    p = container(20.0, "enva_cont_blue", seed=14)
    ex(p, "Shipping_Container_20ft", "20 ft ISO container, 8 x 20 x 8.5 studs, doors at +Y. Stackable every 8.5 studs.")


def container_40():
    p = container(40.0, "enva_cont_orange", seed=15, doors=(105, 160))
    ex(p, "Shipping_Container_40ft_Open", "40 ft ISO container, 8 x 40 x 8.5 studs, both doors swung open (enterable).")


def crushed_car_block():
    p = crushed_car((14.0, 6.6, 4.4), paint="enva_cab_blue", seed=16)
    ex(p, "Crushed_Car_Block", "Car flattened into a layered scrap block, 15 x 7 x 4.5 studs. Stackable filler.")


def tyre_stack():
    p = []
    rnd = random.Random(17)
    for i in range(6):
        t = wheel((0, 0, 0), r=1.75, w=1.0, side=1, detail=(1 if i == 5 else 0), segs=20, rim="rust")
        if i < 5:                                   # bare tyres: keep only the rubber, open centre
            keep = [o for o in t if o.name.startswith("tyre")]
            for o in t:
                if o not in keep:
                    K.delete(o)
            t = keep
        xf(t, rot=(0, 90, 0))
        xf(t, rot=(rnd.uniform(-3, 3), rnd.uniform(-3, 3), rnd.uniform(0, 360)), loc=(rnd.uniform(-0.12, 0.12), rnd.uniform(-0.12, 0.12), 0.5 + i * 0.98))
        p += t
    lean = wheel((0, 0, 0), r=1.75, w=1.0, side=1, detail=1, segs=20)
    xf(lean, rot=(0, 0, 0))
    xf(lean, rot=(0, -18, 25), loc=(2.6, 1.6, 1.7))
    p += lean
    flat = wheel((0, 0, 0), r=1.75, w=1.0, side=1, detail=0, segs=20)
    xf(flat, rot=(0, 90, 0), loc=(-2.4, 2.4, 0.5))
    p += flat
    cleanup_scene(p)
    ex(p, "Tyre_Stack", "Stack of six truck tyres with two loose ones, ~7.5 x 7 x 6.4 studs.")


def tyre_heap():
    p = []
    rnd = random.Random(18)
    spots = []
    for i in range(14):
        layer = 0 if i < 7 else (1 if i < 12 else 2)
        r = 3.6 - layer * 1.3
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0, r)
        x, y = math.cos(a) * rr, math.sin(a) * rr
        t = wheel((0, 0, 0), r=1.75, w=1.0, side=1, detail=(1 if rnd.random() < 0.3 else 0), segs=18)
        xf(t, rot=(rnd.uniform(-60, 60), rnd.uniform(-60, 60) + (90 if rnd.random() < 0.6 else 0), rnd.uniform(0, 360)),
           loc=(x, y, 1.2 + layer * 1.3))
        p += t
    zmin = min((o.matrix_world @ v.co).z for o in p for v in o.data.vertices)
    xf(p, loc=(0, 0, -zmin - 0.4))
    for o in p:
        me = o.data
        for v in me.vertices:
            if v.co.z < 0:
                v.co.z = 0.0
        me.update()
    ex(p, "Tyre_Heap", "Loose heap of ~14 truck tyres, ~11 x 11 x 5 studs (bottom tyres pressed into the dirt).")


def wheel_axle_pile():
    p = []
    ax = dual_axle(0.0, detail=1, spring=False)
    xf(ax, rot=(0, 14, 25), loc=(0, 0, 0))
    p += ax
    zmin = min((o.matrix_world @ v.co).z for o in p for v in o.data.vertices)
    xf(p, loc=(0, 0, -zmin))
    for i, (loc, rot) in enumerate((((5.5, 3.0, 0.5), (0, 90, 10)), ((4.8, 3.6, 1.45), (0, 80, 40)), ((-4.8, -3.5, 1.7), (12, 0, 70)))):
        w = wheel((0, 0, 0), r=1.75, w=1.0, side=1, detail=1, segs=20)
        xf(w, rot=rot, loc=loc)
        p += w
    for i in range(3):
        rim = nob(lathe([(1.12, -0.35), (1.15, 0.35), (0.4, 0.2), (0.0, 0.2)], color="rust", segs=20))
        xf([rim], rot=(0, 90 if i else 60, i * 40), loc=(-3.0 + i * 1.8, 4.0, 0.4 + i * 0.1))
        p.append(rim)
    ex(p, "Wheel_Axle_Pile", "Torn-off dual-wheel axle with loose wheels and rims, ~13 x 11 x 5 studs.")


def domino_trailers():
    angs = [56, 27, 0]
    w, h = 8.6, 13.8
    xs = domino_positions(angs, w, h)
    p = []
    paints = ["enva_trailer_white", "enva_trailer_grey", "enva_cab_green"]
    for i, (a, x) in enumerate(zip(angs, xs)):
        t = box_trailer(paint=paints[i], L=30.0, seed=20 + i, torn=(i == 1), ash=(i == 2), interior=False, door="closed", simple=True)
        roll(t, a, w / 2, x)
        p += t
    xm = (xs[0] - w * math.cos(math.radians(angs[0])) + xs[-1]) / 2
    xf(p, loc=(-xm, 0, 0))
    ex(p, "Domino_Trailers", "Set piece: three 30-stud box trailers toppled like dominoes, each resting on the next. "
       "~36 x 34 x 14 studs.")


def domino_cabovers():
    angs = [62, 30, 0]
    w, h = 8.4, 13.2
    xs = domino_positions(angs, w, h)
    p = []
    paints = [("enva_cab_red", "enva_cab_cream"), ("enva_cab_blue", "enva_cab_cream"), ("enva_cab_cream", "enva_cab_green")]
    for i, (a, x) in enumerate(zip(angs, xs)):
        t = cabover_tractor(paint=paints[i][0], stripe=paints[i][1], seed=30 + i, axles=1, simple=True,
                            windshield=("broken" if i != 1 else "cracked"), ash=(i == 2))
        roll(t, a, w / 2, x)
        p += t
    xm = (xs[0] - w * math.cos(math.radians(angs[0])) + xs[-1]) / 2
    xf(p, loc=(-xm, 0, 0))
    ex(p, "Domino_Cabovers", "Set piece: three cab-over tractors toppled sideways like dominoes. ~33 x 22 x 13 studs.")


def domino_containers():
    p = []
    a = container(20.0, "enva_cont_green", seed=40, ash=False, pitch=1.25)
    xf(a, loc=(-4.1, 0, 0))
    b = container(20.0, "enva_cont_grey", seed=41, ash=False, pitch=1.25)
    xf(b, rot=(0, 0, 3), loc=(4.1, 0.6, 0))
    c = container(20.0, "enva_cont_blue", seed=42, pitch=1.25)
    xf(c, rot=(0, 0, 16), loc=(-1.0, -0.8, 8.5))
    d = container(20.0, "enva_cont_orange", seed=43, ash=False, pitch=1.25)
    # leaning against the stack's +X side like a falling domino
    roll(d, -38.0, -4.0, 0.0)
    xf(d, loc=(8.1 + 8.5 * math.sin(math.radians(38)) - 0.05, -1.5, 0))
    zmin = min((o.matrix_world @ v.co).z for o in d for v in o.data.vertices)
    xf(d, loc=(0, 0, -zmin))
    p = a + b + c + d
    ex(p, "Domino_Container_Stack", "Set piece: two 20 ft containers with a third skewed on top and a fourth toppled "
       "against the side. ~25 x 23 x 17 studs.")


BUILDERS = [("Truck_Cab_Waking", truck_cab_hero), ("Trailer_Box", trailer_box),
            ("Truck_Cab_Sleeper", truck_cab_sleeper), ("Truck_Cab_Cabover_Tilted", truck_cab_cabover),
            ("Truck_Cab_On_Side", truck_cab_on_side), ("Trailer_Flatbed", trailer_flatbed),
            ("Trailer_Box_Tilted", trailer_tilted), ("Bus_City", bus_city), ("Bus_On_Side", bus_on_side),
            ("Train_Passenger_Car", train_passenger), ("Train_Boxcar", train_boxcar),
            ("Train_Boxcar_Derailed", train_boxcar_derailed), ("Shipping_Container_20ft", container_20),
            ("Shipping_Container_40ft_Open", container_40), ("Crushed_Car_Block", crushed_car_block),
            ("Tyre_Stack", tyre_stack), ("Tyre_Heap", tyre_heap), ("Wheel_Axle_Pile", wheel_axle_pile),
            ("Domino_Trailers", domino_trailers), ("Domino_Cabovers", domino_cabovers),
            ("Domino_Container_Stack", domino_containers)]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
