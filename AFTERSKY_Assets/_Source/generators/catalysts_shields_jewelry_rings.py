"""AFTERSKY (entry file, run standalone with: xvfb-run -a blender -b --factory-startup --python <this file>)
rings (Accessories/Rings).  Every ring is modelled at real size (inner diameter 18 mm,
0.28 m per stud) and then scaled up 3x so it reads as a world pickup / inventory model.
Band axis = Y (finger runs along Y), setting on top (+Z), pivot = centre of the finger hole."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalysts_shields_jewelry_common import *

CAT = CAT_RNG
S = MM3                       # studs per real millimetre (x3)
RI = 9.0                      # inner radius, mm (US size ~8)
RING_NOTE = ("Ring pickup / inventory model; pivot = centre of the finger hole, band axis Y, setting +Z. "
             "Can also be welded to a hand attachment if scaled down by 1/3.")
SCALE_NOTE = "Real ring size (inner dia 18 mm at 0.28 m/stud) scaled up 3x for world pickup / inventory."
VIEW = (0.85, -1.3, 0.75)


def mm(*v):
    return tuple(x * S for x in v) if len(v) > 1 else v[0] * S


def ring_pt(phi_deg, r_mm, y_mm=0.0):
    """Point on the ring at angle phi (90 = top) and radius r (mm), axial offset y (mm) -> studs."""
    a = math.radians(phi_deg)
    return (math.cos(a) * r_mm * S, y_mm * S, math.sin(a) * r_mm * S)


def radial(phi_deg):
    a = math.radians(phi_deg)
    return (math.cos(a), 0.0, math.sin(a))


def band(ri=RI, t=1.8, hw=1.4, top_w=0.0, top_t=0.0, color="csj_silver", segs=48, comfort=True, power=3,
         loop=None):
    """Ring band (sizes in mm). top_w/top_t widen and thicken the band toward the top (shoulders)."""
    q = t
    if loop is None:
        loop = [(ri, -hw * 0.8), (ri + q * 0.2, -hw), (ri + q * 0.8, -hw), (ri + q, -hw * 0.75),
                (ri + q, hw * 0.75), (ri + q * 0.8, hw), (ri + q * 0.2, hw), (ri, hw * 0.8)]
        if comfort:
            loop = loop + [(ri - 0.15, 0.0)]
    loop = [(r * S, z * S) for r, z in loop]

    def fn(th, r, z):
        f = max(0.0, math.sin(th)) ** power
        zz = z * (1 + top_w * f)
        rr = r + (r - ri * S) / (q * S) * top_t * S * f if r > ri * S + 1e-6 else r
        return rr, zz
    return revolve(loop, segs=segs, rot=(90, 0, 0), color=color, fn=fn, name="band")


def twisted(R, n=2, twists=8, wire=0.6, amp=0.6, color="csj_silver", phi0=0.0, phi1=360.0, npts=110, phase=0.0,
            amp_y=None):
    """Strands twisted round the band centre-circle (radius R mm) -> list of tubes."""
    out = []
    ay = amp if amp_y is None else amp_y
    for s in range(n):
        pts = []
        for i in range(npts + 1):
            phi = math.radians(phi0 + (phi1 - phi0) * i / npts)
            psi = twists * phi + 2 * math.pi * s / n + phase
            r = R + math.cos(psi) * amp
            y = math.sin(psi) * ay
            pts.append((math.cos(phi) * r * S, y * S, math.sin(phi) * r * S))
        out.append(tube(pts, radius=wire * S, segs=5, color=color, name="strand"))
    return out


def ring_export(p, name, notes, roblox=RING_NOTE, view=VIEW):
    export_ex(p, name, CAT, origin=(0, 0, 0), roblox=roblox, notes=f"{notes} {SCALE_NOTE}", view=view)


# ------------------------------------------------------------------------------------------
def washer_ring():
    p = []
    ri, ro, h = 9.75, 18.0, 0.85
    loop = [(ri, -h + 0.25), (ri + 0.25, -h), (ro - 0.3, -h), (ro, -h + 0.3), (ro, h - 0.3), (ro - 0.3, h),
            (ri + 0.25, h), (ri, h - 0.25)]

    def fn(th, r, z):        # slightly bent and out-of-round, as if hammered over a finger
        return r * (1 + 0.012 * math.sin(2 * th)), z + 0.25 * S * math.cos(th) * (r - ri * S) / ((ro - ri) * S)
    p.append(revolve([(r * S, z * S) for r, z in loop], segs=56, rot=(90, 0, 0), color="csj_zinc", fn=fn,
                     name="washer"))
    # a burr where it was stamped + a twist of twine round the bottom to stop it spinning
    p.append(box(mm(1.6, 0.6, 0.8), loc=ring_pt(30, ro + 0.2, 1.0), rot=(0, -30, 0), color="csj_zinc"))
    for i in range(5):
        phi = 250 + i * 8
        tw = torus(1.6 * S, 0.45 * S, rot=(0, 0, 0), color="burlap", seg=10, seg2=5)
        orient(tw, ring_pt(phi, ri + 1.2), (0, 1, 0), (-math.sin(math.radians(phi)), 0, math.cos(math.radians(phi))))
        p.append(tw)
    ring_export(p, "Washer_Ring", "Common. A big zinc-plated steel washer worn as a ring, a little bent, with a "
                                  "twist of twine round the bottom.")


# ------------------------------------------------------------------------------------------
def bottle_cap_ring():
    p = []
    R = RI + 1.2
    p += twisted(R, n=2, twists=9, wire=0.62, amp=0.55, color="csj_steel")
    top = R + 0.9
    # crimped crown cap (21 flutes) soldered on top
    cap_prof = [(0.0, 6.0), (11.6, 6.0), (12.4, 5.7), (12.9, 5.0), (13.3, 3.0), (13.9, 0.4), (13.6, 0.0),
                (12.8, 0.3), (12.4, 3.0), (12.0, 5.0), (11.4, 5.4), (0.0, 5.4)]

    def crimp(th, r, z):
        k = max(0.0, 1 - z / (5.0 * S))
        return r + 0.6 * S * math.cos(21 * th) * k + 0.25 * S * math.sin(3 * th) * k
    cap = lathe2([(r * S, z * S) for r, z in cap_prof], segs=84, fn=crimp, color="csj_cap_paint", name="cap")
    move(cap, rot=(4, -3, 0), loc=(0, 0, (top - 2.2) * S))
    p.append(cap)
    p.append(torus(8.5 * S, 0.5 * S, loc=(0, 0, (top - 2.2 + 6.05) * S), rot=(4, -3, 0), color="paint_white", seg=40,
                   seg2=4, scale=(1, 1, 0.3)))
    st = slab(star_pts(5, 4.2 * S, 1.8 * S), 0.25 * S, color="paint_white", name="capstar")
    move(st, rot=(4, -3, 0), loc=(0, 0, (top - 2.2 + 6.1) * S))
    p.append(st)
    p.append(sphere(2.6 * S, loc=(0, 0, (top - 0.4) * S), segs=12, rings=8, scale=(1.6, 1.0, 0.7), color="lead",
                    name="solder"))
    ring_export(p, "Bottle_Cap_Ring", "Common. A crimped crown bottle cap (faded paint, plain star, no logo) "
                                      "soldered onto a band of twisted steel wire.")


# ------------------------------------------------------------------------------------------
def copper_wire_ring():
    p = []
    R = RI + 0.75
    for dy in (-1.45, 0.0, 1.45):
        p.append(torus(R * S, 0.7 * S, loc=(0, dy * S, 0), rot=(90, 0, 0), color="csj_copper", seg=56, seg2=8))
    # tight wrap binding the three wires at the top
    pts = []
    turns = 13
    n = turns * 10
    for i in range(n + 1):
        t = i / n
        phi = math.radians(58 + 64 * t)
        psi = 2 * math.pi * turns * t
        r = R + math.cos(psi) * 1.25
        y = math.sin(psi) * 2.45
        pts.append((math.cos(phi) * r * S, y * S, math.sin(phi) * r * S))
    p.append(tube(pts, radius=0.5 * S, segs=6, color="csj_copper", name="wrap"))
    # flat spiral rosette on top + bead
    top = R + 1.9
    sp = []
    for i in range(90):
        t = i / 89
        a = 2 * math.pi * 3.0 * t
        r = 0.9 + 3.6 * t
        sp.append((math.cos(a) * r * S, math.sin(a) * r * S, top * S))
    p.append(tube(sp, radius=0.55 * S, segs=6, color="csj_copper", name="spiral"))
    p.append(tube([sp[-1], (sp[-1][0], sp[-1][1], (top - 1.0) * S), ring_pt(115, R + 1.0, 2.0)], radius=0.5 * S,
                  segs=6, smooth=3, color="csj_copper"))
    p.append(sphere(1.0 * S, loc=(0, 0, (top + 0.4) * S), segs=12, rings=8, color="csj_copper"))
    ring_export(p, "Copper_Wire_Ring", "Uncommon. Three strands of stripped copper cable bound with a tight wire wrap "
                                       "and topped with a flat spiral rosette.")


# ------------------------------------------------------------------------------------------
def brine_pearl_ring():
    p = []
    ro = RI + 1.8
    p.append(band(t=1.8, hw=1.3, top_w=0.7, top_t=0.6, color="csj_silver"))
    # cup setting
    p.append(lathe([(mm(1.2), mm(ro - 0.6)), (mm(1.5), mm(ro + 0.2)), (mm(2.5), mm(ro + 1.6)),
                    (mm(3.0), mm(ro + 2.4)), (mm(2.7), mm(ro + 2.6)), (mm(0.0), mm(ro + 2.0))],
                   segs=20, color="csj_silver", name="cup"))
    pz = ro + 2.4 + 3.0
    p.append(sphere(mm(4.2), loc=(0, 0, mm(pz)), segs=24, rings=14, color="csj_brine_pearl", name="pearl",
                    scale=(1, 1, 0.96)))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        c, s = math.cos(a), math.sin(a)
        pts = [(c * mm(2.6), s * mm(2.6), mm(ro + 2.2)), (c * mm(3.8), s * mm(3.8), mm(pz - 1.8)),
               (c * mm(4.15), s * mm(4.15), mm(pz)), (c * mm(3.5), s * mm(3.5), mm(pz + 1.6))]
        p.append(tube(pts, radius=[mm(0.5), mm(0.45), mm(0.42), mm(0.38)], segs=6, smooth=3, color="csj_silver",
                      name="prong"))
        p.append(sphere(mm(0.45), loc=(c * mm(3.5), s * mm(3.5), mm(pz + 1.6)), segs=8, rings=5, color="csj_silver"))
    # shoulder accents: seed pearls in bezel cups + a curling wave scroll
    for sx in (-1, 1):
        phi = 90 - sx * 34
        r = ro + 0.55
        n = radial(phi)
        bz = lathe([(mm(1.1), 0), (mm(1.25), mm(0.6)), (mm(1.1), mm(0.9)), (0, mm(0.7))], segs=12, color="csj_silver")
        aim_z(bz, ring_pt(phi, r), n)
        p.append(bz)
        sp = sphere(mm(1.05), segs=12, rings=8, color="csj_brine_pearl")
        aim_z(sp, ring_pt(phi, r + 1.1), n)
        p.append(sp)
        pts = []
        for i in range(12):
            t = i / 11
            ang = 90 - sx * (12 + 42 * t)
            rr = ro + 0.3 + 0.5 * math.sin(t * math.pi)
            y = -1.7 + 3.4 * t if sx > 0 else 1.7 - 3.4 * t
            pts.append(ring_pt(ang, rr, y * 0.6 + 0.6 * math.sin(t * 7)))
        p.append(tube(pts, radius=mm(0.38), segs=5, smooth=2, color="csj_silver", name="wave"))
    ring_export(p, "Brine_Pearl_Ring", "Rare. Silver band (reworked washer) with a grey brine pearl in a "
                                       "4-prong cup and seed-pearl shoulders.")


# ------------------------------------------------------------------------------------------
def ticket_stub_band():
    p = []
    ri = RI
    loop = [(ri, -3.0), (ri + 0.2, -3.4), (ri + 1.8, -3.4), (ri + 2.05, -3.15), (ri + 2.05, -2.45), (ri + 1.3, -2.3),
            (ri + 1.3, 2.3), (ri + 2.05, 2.45), (ri + 2.05, 3.15), (ri + 1.8, 3.4), (ri + 0.2, 3.4), (ri, 3.0),
            (ri - 0.15, 0.0)]
    p.append(band(loop=loop, t=2.05, color="csj_brass", segs=64))
    cols = ["csj_ticket_pink", "paper", "csj_ticket_green", "csj_kraft", "csj_ticket_blue", "csj_scrap_paper"]
    nseg = 12
    for k in range(nseg):
        a0 = 360.0 * k / nseg + 1.2
        a1 = 360.0 * (k + 1) / nseg - 1.2
        inl = [(ri + 1.28, -2.28), (ri + 1.92, -2.28), (ri + 1.95, 2.28), (ri + 1.28, 2.28)]
        seg = revolve([(r * S, z * S) for r, z in inl], segs=6, arc=(a0, a1), rot=(90, 0, 0), color=cols[k % 6],
                      name="stub")
        p.append(seg)
    for k in range(nseg):
        th = 360.0 * (k + 0.5) / nseg               # revolve angle; world angle phi = th (axis maps to -Y)
        if k % 2 == 0:
            hole = cyl(0.75 * S, 0.3 * S, segs=10, color="ash_black", name="punch")
            aim_z(hole, ring_pt(th, ri + 1.98, 0.8 if k % 4 == 0 else -0.9), radial(th))
            p.append(hole)
        if k % 3 == 1:
            for j in range(4):
                d = cyl(0.28 * S, 0.3 * S, segs=6, color="ash_dark", name="perf")
                aim_z(d, ring_pt(th + 11, ri + 1.98, -1.6 + j * 1.05), radial(th + 11))
                p.append(d)
    ring_export(p, "Ticket_Stub_Band", "Rare. Wide brass band (reworked washer) with a channel inlaid with cut-up "
                                       "old ticket stubs in faded colours, punched and perforated.")


# ------------------------------------------------------------------------------------------
def thorn_ring():
    p = []
    R = RI + 1.55
    p += twisted(R, n=2, twists=5, wire=0.85, amp=0.65, color="csj_silver_dark")
    rnd = random.Random(14)
    for k in range(13):
        phi = 360.0 * k / 13 + rnd.uniform(-8, 8)
        if 70 < phi % 360 < 110:
            continue
        side = rnd.choice((-1, 1))
        base = Vector(ring_pt(phi, R + 0.6, side * 0.6))
        d = Vector(radial(phi)) * 1.0 + Vector((0, side * 0.7, 0)) + Vector((-math.sin(math.radians(phi)), 0,
                                                                             math.cos(math.radians(phi)))) * 0.5
        L = rnd.uniform(2.2, 3.3) * S
        t = cone(0.6 * S, L, segs=7, color="csj_silver_dark", name="thorn")
        aim_z(t, tuple(base + d.normalized() * L * 0.45), d)
        p.append(t)
    # thorn-wolf fang laid across the top, bound with silver wire
    top = R + 1.4
    fang = [(-5.0, 0.0, top + 0.6), (-2.0, 0.0, top + 1.0), (1.5, 0.0, top + 0.6), (4.0, 0.0, top - 0.3),
            (5.6, 0.0, top - 1.7)]
    p.append(tube([mm(*q) for q in fang], radius=[mm(1.6), mm(1.5), mm(1.2), mm(0.7), mm(0.08)], segs=10, smooth=4,
                  color="tooth", name="fang"))
    p.append(sphere(mm(1.65), loc=mm(-5.0, 0, top + 0.6), segs=10, rings=6, color="tooth", scale=(0.8, 1, 1)))
    for x in (-3.3, -0.6, 1.8):
        tw = torus(mm(1.85), mm(0.35), color="csj_silver", seg=14, seg2=5)
        orient(tw, mm(x, 0, top + 0.55), (0, 1, 0), (1, 0, 0))
        p.append(tw)
    ring_export(p, "Thorn_Ring", "Rare. Twisted blackened-silver briar band bristling with thorns, a Thorn Wolf "
                                 "fang bound across the top with silver wire.")


# ------------------------------------------------------------------------------------------
def signet_of_the_iceni():
    p = []
    R = RI + 1.9
    p += twisted(R, n=2, twists=10, wire=1.0, amp=0.85, color="csj_gold", npts=130)
    top = R + 1.0
    face = top + 2.2
    p.append(loft([((top - 2.4) * S, 5.0 * S, 3.8 * S), ((top - 0.6) * S, 6.6 * S, 4.8 * S),
                   ((top + 1.2) * S, 7.8 * S, 5.9 * S), ((face - 0.25) * S, 8.1 * S, 6.2 * S),
                   (face * S, 7.8 * S, 5.9 * S)], n=40, color="csj_gold", name="bezel"))
    p.append(loop_sweep(superellipse(7.5 * S, 5.6 * S, 2.0, 48), 0.35 * S, seg2=5, loc=(0, 0, face * S),
                        color="csj_gold", name="beadrim"))
    for sx in (-1, 1):                                   # torc terminals where the rope meets the bezel
        p.append(sphere(1.45 * S, loc=ring_pt(90 - sx * 47, R + 0.4), segs=12, rings=8, color="csj_gold"))
    # raised triskele
    for k in range(3):
        a0 = math.radians(90 + 120 * k)
        cx, cy = math.cos(a0) * 2.5, math.sin(a0) * 2.5
        pts = []
        for i in range(26):
            t = i / 25
            ang = a0 + math.pi + 2 * math.pi * 1.4 * t
            r = 0.35 + 1.75 * t
            pts.append(((cx + math.cos(ang) * r) * S, (cy + math.sin(ang) * r) * S, (face + 0.25) * S))
        end = pts[-1]
        pts += [((end[0] / S) * 0.5 * S, (end[1] / S) * 0.5 * S, (face + 0.25) * S), (0, 0, (face + 0.25) * S)]
        p.append(tube(pts, radius=0.42 * S, segs=6, smooth=2, color="csj_gold", name="triskele"))
    p.append(cabochon(1.1 * S, 0.8 * S, loc=(0, 0, (face + 0.1) * S), color="ruby"))
    p.append(torus(1.25 * S, 0.3 * S, loc=(0, 0, (face + 0.12) * S), color="csj_gold", seg=16, seg2=5))
    ring_export(p, "Signet_of_the_Iceni", "Epic. Heavy gold signet: a twisted torc-rope band ending in knobs at an "
                                          "oval bezel with a raised Celtic triskele around a garnet-red gem socket.")


# ------------------------------------------------------------------------------------------
def ring_of_gyges():
    p = []
    ro = RI + 1.8
    p.append(band(t=1.8, hw=1.5, top_w=0.5, top_t=0.4, color="csj_gold"))
    zp = ro + 5.4
    for sx in (-1, 1):
        x = sx * 6.6
        p.append(cyl_between(mm(x * 0.82, 0, ro - 1.0), mm(x, 0, zp), 1.15 * S, color="csj_gold", segs=10,
                             r1=0.85 * S))
        p.append(sphere(1.25 * S, loc=mm(x, 0, zp), segs=12, rings=8, color="csj_gold"))
        p.append(sphere(0.75 * S, loc=mm(x * 1.0, 0, zp + 1.5), segs=10, rings=6, color="csj_gold"))
        p.append(cyl_between(mm(sx * 4.6, 0, zp), mm(x, 0, zp), 0.55 * S, color="csj_gold", segs=8))
    # the turning collet: a disc on an axle, gem face turned toward the viewer
    disc = [lathe([(0.0, -1.6), (4.7, -1.6), (5.1, -1.2), (5.1, 1.2), (4.7, 1.6), (0.0, 1.6)], segs=32,
                  color="csj_gold", name="collet")]
    disc[0].data.transform(Matrix.Diagonal((S, S, S, 1)))
    disc.append(torus(4.0 * S, 0.45 * S, loc=(0, 0, 1.62 * S), color="onyx", seg=32, seg2=6))
    disc.append(cabochon(3.5 * S, 2.3 * S, loc=(0, 0, 1.55 * S), color="csj_moonstone"))
    disc.append(torus(3.6 * S, 0.35 * S, loc=(0, 0, 1.7 * S), color="csj_gold", seg=32, seg2=5))
    st = slab(star_pts(8, 2.4 * S, 0.9 * S), 0.3 * S, loc=(0, 0, -1.7 * S), color="csj_gold", name="backstar")
    disc.append(st)
    for o in disc:
        move(o, rot=(38, 0, 0), loc=(0, 0, zp * S))
    p += disc
    ring_export(p, "Ring_of_Gyges", "Legendary. Gold swivel ring: a collet set with a moonstone in an onyx bezel "
                                    "turns on an axle between two posts (turn it to vanish); a star on the reverse.")


# ------------------------------------------------------------------------------------------
def golden_goose_ring():
    p = []
    ro = RI + 1.8
    p.append(band(t=1.8, hw=1.3, top_w=0.6, top_t=0.3, color="csj_gold"))
    # goose-wing feathers along both shoulders
    feather = [(0.0, 0.0), (0.8, 0.75), (2.4, 0.95), (4.2, 0.55), (5.0, 0.0), (4.2, -0.5), (2.4, -0.8), (0.8, -0.6)]
    for sx in (-1, 1):
        for j in range(4):
            phi = 90 - sx * (22 + j * 11)
            for yy in (-0.75, 0.75):
                f = slab([(x * S, y * S) for x, y in feather], 0.45 * S, color="csj_gold", name="feather")
                tang = Vector((-math.sin(math.radians(phi)), 0, math.cos(math.radians(phi)))) * (-sx)
                loc = Vector(ring_pt(phi, ro + 0.35 + 0.1 * j, yy))
                orient(f, tuple(loc), tuple(tang + Vector((0, yy * 0.25, 0))), radial(phi))
                p.append(f)
    # nest of twisted gold wire and the golden egg
    nz = ro + 1.3
    for s in range(3):
        pts = []
        for i in range(73):
            a = 2 * math.pi * i / 72
            r = 3.4 + 0.5 * math.sin(5 * a + s * 2.1)
            z = nz + 0.45 * math.cos(4 * a + s * 1.3) + s * 0.25
            pts.append((math.cos(a) * r * S, math.sin(a) * r * S, z * S))
        p.append(tube(pts, radius=0.42 * S, segs=5, color="csj_gold", name="nest"))
    p.append(lathe([(0.0, nz - 1.2), (2.4, nz - 0.9), (3.0, nz - 0.4), (2.4, nz + 0.2), (0.0, nz + 0.0)], segs=20,
                   color="csj_gold", loc=(0, 0, 0), scale=(S, S, S), name="nestcup"))
    egg = []
    for i in range(13):
        t = i / 12
        z = -1.0 + 2.0 * t
        r = math.sqrt(max(0.0, 1 - z * z)) * (1 - 0.12 * z)
        egg.append((r * 2.9 * S, (nz + 3.5 + z * 3.7) * S))
    p.append(lathe(egg, segs=24, color="csj_gold", name="egg"))
    ring_export(p, "Golden_Goose_Ring", "Legendary. Gold ring whose shoulders are folded goose wings, holding a "
                                        "golden egg in a nest of twisted gold wire.")


# ------------------------------------------------------------------------------------------
def spindle_ring():
    p = []
    R = RI + 1.25
    # straw strands on the underside, spun into gold over the top
    p += twisted(R, n=3, twists=7, wire=0.62, amp=0.6, color="csj_broomcorn", phi0=170, phi1=370, npts=90)
    p += twisted(R, n=3, twists=7, wire=0.62, amp=0.6, color="csj_gold", phi0=10, phi1=170, npts=80)
    top = R + 1.2
    zs = top + 3.6
    for sx in (-1, 1):
        p.append(cyl_between(mm(sx * 6.5, 0, top - 1.4), mm(sx * 7.2, 0, zs - 0.4), 0.8 * S, color="csj_gold", segs=8))
        p.append(torus(1.1 * S, 0.4 * S, loc=mm(sx * 7.3, 0, zs), rot=(0, 90, 0), seg=14, seg2=5,
                       color="csj_gold", name="bearing"))
    shaft = lathe([(0.0, -11.0), (0.35, -10.0), (0.8, -6.0), (0.95, 0.0), (0.8, 6.0), (0.4, 10.0), (0.0, 11.5)],
                  segs=12, color="wood_light", name="spindle", scale=(S, S, S))
    move(shaft, rot=(0, 90, 0), loc=(0, 0, zs * S))
    p.append(shaft)
    whorl = lathe([(0.0, -0.9), (3.4, -0.6), (3.6, 0.0), (3.2, 0.7), (0.0, 0.9)], segs=24, color="wood_dark",
                  scale=(S, S, S))
    move(whorl, rot=(0, 90, 0), loc=mm(6.2, 0, zs))
    p.append(whorl)
    cop = lathe([(0.9, -6.0), (1.8, -4.5), (2.5, -1.5), (2.4, 1.5), (1.6, 3.5), (0.9, 4.2)], segs=20, color="csj_gold",
                scale=(S, S, S), name="cop")
    move(cop, rot=(0, 90, 0), loc=mm(-1.5, 0, zs))
    p.append(cop)
    pts = []
    for i in range(140):
        t = i / 139
        x = -7.2 + 9.6 * t
        u = (x + 1.5) / 5.0
        r = 0.9 + 1.65 * max(0.0, 1 - u * u) + 0.25
        a = 2 * math.pi * 16 * t
        pts.append(((x) * S, math.cos(a) * r * S, (zs + math.sin(a) * r) * S))
    p.append(tube(pts, radius=0.2 * S, segs=4, color="csj_gold", name="thread"))
    p.append(tube([mm(-7.2, 0, zs + 1.0), mm(-8.5, -0.8, zs + 0.2), mm(-9.5, -1.2, zs - 1.8)], radius=0.22 * S,
                  segs=4, smooth=3, color="csj_gold", name="loose"))
    ring_export(p, "Spindle_Ring", "Legendary. Band of twisted straw that turns to gold over the top, carrying a "
                                   "tiny drop spindle (wooden shaft and whorl, a cop of gold thread) that can spin.")


# ------------------------------------------------------------------------------------------
def ring_of_the_depths():
    p = []
    ro = RI + 2.0
    p.append(band(t=2.0, hw=2.0, top_w=0.35, top_t=0.4, color="gunmetal"))
    for dy in (-1, 1):
        p.append(torus((RI + 2.0) * S, 0.35 * S, loc=(0, dy * 2.0 * S, 0), rot=(90, 0, 0), color="csj_silver",
                       seg=56, seg2=5))
    top = ro + 4.2
    well = [(6.8, ro - 1.5), (7.2, ro + 1.0), (7.3, top - 0.3), (7.0, top), (5.9, top), (5.9, top - 0.75),
            (4.8, top - 0.75), (4.8, top - 1.5), (3.7, top - 1.5), (3.7, top - 2.25), (2.6, top - 2.25),
            (2.6, top - 3.0), (1.5, top - 3.0), (1.5, top - 3.6), (0.0, top - 3.6)]
    p.append(lathe([(0.0, (ro - 1.5) * S)] + [(r * S, z * S) for r, z in well], segs=40, color="gunmetal",
                   name="well"))
    for (r, z) in ((7.05, top), (5.9, top - 0.75), (4.8, top - 1.5), (3.7, top - 2.25)):
        p.append(torus(r * S, 0.22 * S, loc=(0, 0, z * S), color="csj_silver", seg=40, seg2=4))
    p.append(sphere(1.05 * S, loc=(0, 0, (top - 3.3) * S), segs=12, rings=8, color="glow_ink", name="deep"))
    for k in range(10):
        a = 2 * math.pi * k / 10
        p.append(sphere(0.42 * S, loc=(math.cos(a) * 6.45 * S, math.sin(a) * 6.45 * S, (top + 0.05) * S), segs=8,
                        rings=5, color="glow_ink", name="lord"))
    # descending spiral engraving on the shoulders
    for sx in (-1, 1):
        pts = [ring_pt(90 - sx * (25 + 5 * i), ro + 0.15 + 0.05 * math.sin(i), 1.4 * math.cos(i * 0.9)) for i in range(16)]
        p.append(tube(pts, radius=0.25 * S, segs=5, smooth=2, color="csj_silver", name="engrave"))
    ring_export(p, "Ring_of_the_Depths", "Mythic. Gunmetal band with silver edges; a stepped well bezel that "
                                         "descends to a glowing point of deep ink, ringed by ten small lights - one "
                                         "for each Depth Lord (max 20%).")


# ------------------------------------------------------------------------------------------
def halo_ring_of_the_firmament():
    p = []
    ro = RI + 1.8
    p.append(band(t=1.8, hw=1.5, top_w=0.45, top_t=0.4, color="csj_whitegold"))
    p.append(torus((RI + 1.86) * S, 0.32 * S, rot=(90, 0, 0), color="glow_whitegold", seg=64, seg2=5, name="inlay"))
    # crown setting with a brilliant-cut diamond
    gz = ro + 4.2
    p.append(lathe([(1.2 * S, (ro - 0.6) * S), (1.6 * S, (ro + 0.8) * S), (2.6 * S, (gz - 1.6) * S),
                    (2.9 * S, (gz - 0.9) * S), (2.4 * S, (gz - 0.7) * S), (0.0, (gz - 1.2) * S)], segs=24,
                   color="csj_whitegold", name="crown"))
    p.append(facet_gem(3.4 * S, loc=(0, 0, (gz - 0.2) * S), color="diamond", n=16))
    for k in range(6):
        a = math.radians(30 + 60 * k)
        c, s = math.cos(a), math.sin(a)
        p.append(tube([(c * 2.6 * S, s * 2.6 * S, (gz - 1.4) * S), (c * 3.5 * S, s * 3.5 * S, (gz - 0.4) * S),
                       (c * 3.25 * S, s * 3.25 * S, (gz + 0.6) * S)], radius=[0.5 * S, 0.42 * S, 0.32 * S], segs=6,
                      smooth=2, color="csj_whitegold", name="prong"))
    # the halo: a tilted orbit of light round the stone, held by four fine struts
    hz = gz + 0.2
    halo = torus(5.6 * S, 0.42 * S, seg=56, seg2=6, color="glow_whitegold", name="halo")
    move(halo, rot=(16, -8, 0), loc=(0, 0, hz * S))
    p.append(halo)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        inner = Vector((math.cos(a) * 2.4 * S, math.sin(a) * 2.4 * S, (gz - 1.0) * S))
        o = Vector((math.cos(a) * 5.6 * S, math.sin(a) * 5.6 * S, 0))
        from mathutils import Euler
        o.rotate(Euler((math.radians(16), math.radians(-8), 0), 'XYZ'))
        o += Vector((0, 0, hz * S))
        p.append(tube([tuple(inner), tuple(inner.lerp(o, 0.6) + Vector((0, 0, 0.6 * S))), tuple(o)],
                      radius=0.28 * S, segs=5, smooth=2, color="csj_whitegold", name="strut"))
        p.append(sphere(0.5 * S, loc=tuple(o), segs=8, rings=5, color="glow_star"))
    ring_export(p, "Halo_Ring_of_the_Firmament", "Celestial. White-gold band with a line of starlight inlaid round it; "
                                                 "a brilliant diamond in a crown setting circled by a tilted halo of "
                                                 "white-gold light.")


BUILDERS = [
    ("Washer_Ring", washer_ring),
    ("Bottle_Cap_Ring", bottle_cap_ring),
    ("Copper_Wire_Ring", copper_wire_ring),
    ("Brine_Pearl_Ring", brine_pearl_ring),
    ("Ticket_Stub_Band", ticket_stub_band),
    ("Thorn_Ring", thorn_ring),
    ("Signet_of_the_Iceni", signet_of_the_iceni),
    ("Ring_of_Gyges", ring_of_gyges),
    ("Golden_Goose_Ring", golden_goose_ring),
    ("Spindle_Ring", spindle_ring),
    ("Ring_of_the_Depths", ring_of_the_depths),
    ("Halo_Ring_of_the_Firmament", halo_ring_of_the_firmament),
]

K.run_batch(BUILDERS)
