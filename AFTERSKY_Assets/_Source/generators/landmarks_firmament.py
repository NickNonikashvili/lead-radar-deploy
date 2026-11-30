"""AFTERSKY - Environment/Landmarks, Grade ???: the hidden Firmament Observatory (reserved place of the final mission,
The Last Night). A domed hall the size of a cathedral; the dome is a sky of forty thousand stars, most of them dark; the
Firmament Engine stands at its centre. Not the empty Frostbound peak observatory (that one already exists).
Built as 45-degree sectors around the hall centre (inner radius 38, wall to 40, dome springing z=24).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_firmament.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

K.define_material("lmk_obs_floor", "stone", "24262d")
K.define_material("lmk_obs_floor2", "stone", "34363e")
K.define_material("lmk_obs_wall", "stone", "3a3c44")
K.define_material("lmk_obs_dome", "metal", "1a1d25", rough=0.5)
K.define_material("lmk_obs_star", "metal", "5a5e66", rough=0.35)
RI, RO, ZS = 38.0, 40.0, 24.0
A0, A1 = 247.5, 292.5          # every sector is built centred on -Y (270 deg)
FIRM = ("Firmament Observatory sector (45 deg). PIVOT = THE HALL CENTRE (0,0,0): place 8 copies rotated 0,45,...,315 deg "
        "about the same point. Hall inner radius 38, wall 38-40, floor top z=1.0, dome springs at z=24 to an apex at z~63. ")


def _sector_pts(r, a0=A0, a1=A1, n=8):
    return [(math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r) for i in range(n + 1)]


def _finish_sector(p, name, notes, dims, view=None):
    finish(p, name, dims[0], dims[1], dims[2], FIRM + notes, roblox="Anchored. Pivot = hall centre (see notes).", check=False,
           view=view, enterable=True)


def floor_sector():
    p = []
    bands = [(12.0, 17.0), (17.0, 22.5), (22.5, 28.0), (28.0, 33.5), (33.5, 38.0)]
    rnd = random.Random(3)
    tiles_a, tiles_b = [], []
    for bi, (r0, r1) in enumerate(bands):
        n = 2 if bi < 2 else 3
        for k in range(n):
            a0 = A0 + 45.0 * k / n + 0.25
            a1 = A0 + 45.0 * (k + 1) / n - 0.25
            t = revolve([(r0 + 0.12, 0.0), (r1 - 0.12, 0.0), (r1 - 0.12, 1.0), (r0 + 0.12, 1.0)], a0, a1, segs=max(2, int((a1 - a0) / 4)),
                        color="lmk_obs_floor" if (bi + k) % 2 == 0 else "lmk_obs_floor2")
            ((tiles_a if (bi + k) % 2 == 0 else tiles_b)).append(t)
    p += [merge(tiles_a, "tiles_a"), merge(tiles_b, "tiles_b")]
    p.append(revolve([(12.0, 0.0), (38.4, 0.0), (38.4, 0.6), (12.0, 0.6)], A0, A1, segs=12, color="lmk_obs_wall"))
    inl = []
    for r in (17.0, 22.5, 28.0, 33.5):
        inl.append(revolve([(r - 0.12, 0.98), (r + 0.12, 0.98), (r + 0.12, 1.06), (r - 0.12, 1.06)], A0, A1, segs=12, color="lmk_brass"))
    for a in (A0, A1):
        inl.append(nob(beam((math.cos(math.radians(a)) * 12.2, math.sin(math.radians(a)) * 12.2, 1.02),
                            (math.cos(math.radians(a)) * 38.0, math.sin(math.radians(a)) * 38.0, 1.02), 0.25, 0.08, color="lmk_brass")))
    for k in range(14):
        a = math.radians(rnd.uniform(A0 + 3, A1 - 3))
        r = rnd.uniform(14, 36)
        s = rnd.uniform(0.3, 0.7)
        st = slab([(math.cos(TAU * i / 8 + math.pi / 2) * (s if i % 2 == 0 else s * 0.35), math.sin(TAU * i / 8 + math.pi / 2) * (s if i % 2 == 0 else s * 0.35))
                   for i in range(8)], 0.06, loc=(math.cos(a) * r, math.sin(a) * r, 1.03), color="lmk_brass")
        inl.append(nob(st))
    p.append(merge(inl, "inlay"))
    cab = []
    for a in (262.0, 279.0):
        ar = math.radians(a)
        cab.append(nob(beam((math.cos(ar) * 12.2, math.sin(ar) * 12.2, 1.1), (math.cos(ar) * 37.6, math.sin(ar) * 37.6, 1.1), 0.7, 0.3, color="lmk_truss")))
        cab.append(tube([(math.cos(ar) * 12.2, math.sin(ar) * 12.2, 1.35), (math.cos(ar) * 37.6, math.sin(ar) * 37.6, 1.35)], 0.18, color="rubber", segs=6))
    p.append(merge(cab, "conduits"))
    _finish_sector(p, "Firmament_Observatory_Floor_Sector",
                   "Floor sector from r=12 (Engine_Dais edge) to the wall: polished dark stone tiles in rings (each tile a separate "
                   "slab so the Erasure phase can delete them one by one), brass ring and radial inlays, small brass stars, two "
                   "cable conduits running from the Engine to the wall.", (31, 28, 1.1), view=(0.3, -1.0, 1.4))


def _wall_sector(doors):
    p = []
    ring = revolve([(RI, 0.0), (RO, 0.0), (RO, ZS), (RI, ZS)], A0, A1, segs=8, color="lmk_obs_wall")
    if doors:
        boolean(ring, radial([cutter_xz(arch_pts(12.0, 19.0, "round"), y=0, depth=6, loc=(0, 0, 0.6))], 270, 39.0))
    p.append(ring)
    p.append(revolve([(RI - 0.6, ZS - 1.6), (RO + 0.3, ZS - 1.6), (RO + 0.3, ZS), (RI - 0.6, ZS)], A0, A1, segs=8, color="lmk_brass"))
    p.append(revolve([(RI - 0.4, 0.6), (RI + 0.1, 0.6), (RI + 0.1, 2.6), (RI - 0.4, 2.6)], A0, A1, segs=8, color="lmk_obs_floor2"))
    for a in (A0, A1):
        pil = box((2.4, 1.2, ZS - 2.6), loc=(0, 0.6 - 0.0, (ZS - 2.6) / 2 + 0.6), color="lmk_obs_floor2")
        cap = box((3.0, 1.6, 1.0), loc=(0, 0.6, ZS - 2.2), color="lmk_brass")
        radial([pil, cap], a, RI - 0.0)
        p += [pil, cap]
    if not doors:
        pan = []
        for k, a in enumerate((258.0, 282.0)):
            ol = [(px, pz + 4.0) for (px, pz) in arch_pts(7.0, 15.0, "round", 12)]
            fr = frame_outline(ol[2:] + [ol[0], ol[1], ol[2]], 0.0, 0.2, "lmk_brass")
            rings = [torus(R, 0.07, loc=(0, 0, 9.0), rot=(90, 0, 0), color="lmk_brass", seg=24, seg2=4) for R in (1.2, 2.4)]
            arcs = [torus(3.0, 0.06, loc=(0, 0, 9.0), rot=(90, 0, 0), arc=200, color="lmk_brass", seg=16, seg2=3)]
            dots = [nob(sphere(0.18, loc=(math.cos(t) * 2.4, 0, 9.0 + math.sin(t) * 2.4), color="lmk_brass", segs=6, rings=4)) for t in (0.4, 1.7, 3.1, 4.4)]
            grp = [fr] + rings + arcs + dots
            pan += radial(grp, a, RI - 0.05)
        p.append(merge(pan, "star_maps"))
        sh = []
        for a in (250.5, 289.5):
            for z in (5.0, 9.0, 13.0):
                b = box((3.0, 0.9, 0.2), loc=(0, 0.45, z), color="lmk_wood_dk")
                sh.append(radial([b], a, RI - 0.5)[0])
            ins = [cyl(0.3, 0.9, loc=(0, 0.5, 5.6), color="lmk_brass", segs=8), sphere(0.45, loc=(0.8, 0.5, 9.5), color="lmk_brass", segs=8, rings=5),
                   torus(0.5, 0.05, loc=(-0.7, 0.5, 9.6), rot=(60, 0, 0), color="lmk_brass", seg=12, seg2=3), box((0.8, 0.6, 0.5), loc=(0.3, 0.5, 13.35), color="paper")]
            sh += radial(ins, a, RI - 0.5)
        p.append(merge(sh, "shelves"))
    else:
        dl = []
        for sx in (-1, 1):
            leaf = box((5.9, 0.8, 18.6), loc=(sx * 3.0, 0.0, 9.9), color="lmk_brass")
            ribs_ = [box((5.4, 0.3, 0.4), loc=(sx * 3.0, 0.5, z), color="lmk_obs_wall") for z in (3.0, 7.0, 11.0, 15.0)]
            ribs_ += [box((0.4, 0.3, 17.6), loc=(sx * 3.0 + d, 0.5, 9.9), color="lmk_obs_wall") for d in (-2.2, 2.2)]
            boss = [cyl(0.5, 0.3, loc=(sx * 0.9, 0.6, 9.6), rot=(90, 0, 0), color="lmk_obs_wall", segs=10)]
            dl += [leaf] + ribs_ + boss
        dent = box((2.0, 1.0, 3.0), loc=(0.0, 0.35, 10.0), rot=(0, 0, 0), color="lmk_brass")
        crack = [nob(box((0.08, 0.2, 2.6), loc=(0.15, 0.9, 10.5 + k * 0.4), rot=(0, 20 * (-1) ** k, 0), color="void")) for k in range(3)]
        grp = dl + [dent] + crack
        radial(grp, 270, RI + 1.0)
        p += grp
        lint = box((14.0, 2.6, 1.4), loc=(0, 0, 20.3), color="lmk_brass")
        radial([lint], 270, RI + 1.0)
        p.append(lint)
    pipes = []
    for a in (256.0, 284.0):
        ar = math.radians(a)
        pipes.append(tube([(math.cos(ar) * 37.6, math.sin(ar) * 37.6, 1.3), (math.cos(ar) * 37.4, math.sin(ar) * 37.4, 23.0)], 0.22, color="lmk_brass", segs=6))
    p.append(merge(pipes, "risers"))
    nm = "Firmament_Observatory_Great_Doors" if doors else "Firmament_Observatory_Wall_Sector"
    notes = ("The great doors: a 12 x 19 round-headed opening in the wall sector holding two bronze-and-brass door leaves, shut, "
             "the centre bulged and cracked (the Unwritten bursts through them in phase 1). Use for ONE of the eight wall "
             "sectors." if doors else
             "Wall sector (r 38-40, 24 tall, no windows - the observatory was shielded): pilasters at the sector edges, two "
             "brass-framed star-map panels, instrument shelves, brass cable risers into the dome, brass cornice where the dome "
             "springs. Use for seven of the eight sectors.")
    _finish_sector(p, nm, notes, (31, 10, 24), view=(0.2, 1.0, 0.25))


def wall_sector():
    _wall_sector(False)


def great_doors():
    _wall_sector(True)


def _stars(R, e0, e1, n, lit, seed, size=(0.12, 0.3)):
    rnd = random.Random(seed)
    dark, glow, pos = [], [], []
    for i in range(n):
        a = math.radians(rnd.uniform(A0 + 0.8, A1 - 0.8))
        e = math.radians(rnd.uniform(e0 + 0.6, e1 - 0.6))
        r = R - 0.05
        x, y, z = math.cos(a) * math.cos(e) * r, math.sin(a) * math.cos(e) * r, ZS + math.sin(e) * r
        s = rnd.uniform(*size)
        o = sphere(s, loc=(x, y, z), color="glow_star" if i < lit else "lmk_obs_star", segs=6, rings=4)
        (glow if i < lit else dark).append(nob(o))
        pos.append((x, y, z))
    return dark, glow, pos


def _dome_sector(upper):
    e0, e1 = (0.0, 50.0) if not upper else (50.0, 89.0)
    p = []
    sh = dome_shell(RI + 1.4, 1.4, "lmk_obs_dome", e0=e0, e1=e1, a0=A0, a1=A1, segs=10, n=8 if not upper else 6, z0=0.0)
    move(sh, loc=(0, 0, ZS))
    p.append(sh)
    ribs = []
    for a in (A0, A1):
        ar = math.radians(a)
        pts = [(math.cos(ar) * (RI - 0.1) * math.cos(math.radians(e)), math.sin(ar) * (RI - 0.1) * math.cos(math.radians(e)),
                ZS + (RI - 0.1) * math.sin(math.radians(e))) for e in [e0 + (e1 - e0) * i / 8 for i in range(9)]]
        ribs.append(tube(pts, 0.35, color="lmk_brass", segs=6))
    if not upper:
        ribs.append(revolve([(RI - 0.4, ZS + 0.0), (RI + 0.2, ZS + 0.0), (RI + 0.2, ZS + 0.6), (RI - 0.4, ZS + 0.6)], A0, A1, segs=8, color="lmk_brass"))
    p.append(merge(ribs, "ribs"))
    dark, glow, pos = _stars(RI, e0, e1, 120 if not upper else 70, 9 if not upper else 6, seed=7 if not upper else 9)
    p.append(merge(dark, "stars_dark"))
    lines = []
    rnd = random.Random(3 + upper)
    for (i, j) in ((0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (7, 4)):
        if j < len(pos):
            a, b = Vector(pos[i]), Vector(pos[j])
            if (a - b).length < 22:
                lines.append(tube([tuple(a * 0.998), tuple(b * 0.998)], 0.05, color="lmk_brass", segs=4))
    if lines:
        p.append(merge(lines, "constellation_lines"))
    p += glow
    for o in p:
        o.data.transform(Matrix.Translation((0, 0, -ZS)))
        o.data.update()
    if upper:
        _finish_sector(p, "Firmament_Observatory_Dome_Upper_Sector",
                       "Upper dome sector (elevation 50-89 deg): sits on Dome_Lower_Sector (module base = dome springing z=24). "
                       "Inside, the dark-steel sky is studded with star bosses - most dark, a few still lit (the separate _Glow "
                       "mesh, starlight Neon) - with faint brass constellation lines. Eight copies close the crown.",
                       (20, 26, 15), view=(0.2, 0.6, -1.0))
    else:
        _finish_sector(p, "Firmament_Observatory_Dome_Lower_Sector",
                       "Lower dome sector (elevation 0-50 deg, R 38 inner): place at z=24 on the wall sectors (module base = "
                       "dome springing). Star bosses inside, most dark and a few still lit (separate _Glow mesh, starlight "
                       "Neon), brass ribs on the sector edges and a brass springing ring. In the Recital the dark stars are "
                       "relit by the player.", (31, 16, 31), view=(0.2, 0.9, -0.4))


def dome_lower_sector():
    _dome_sector(False)


def dome_upper_sector():
    _dome_sector(True)


def engine_dais():
    W, Dp, H = 24, 24, 3
    p = [cyl(12.0, 1.0, loc=(0, 0, 0.5), color="lmk_obs_floor2", segs=48)]
    for i, (r, z) in enumerate(((10.4, 1.0), (9.0, 1.6))):
        p.append(cyl(r, 0.6, loc=(0, 0, z + 0.3), color="lmk_obs_floor" if i == 0 else "lmk_obs_floor2", segs=48))
    p.append(torus(9.0, 0.15, loc=(0, 0, 2.2), color="lmk_brass", seg=48, seg2=4))
    p.append(torus(10.4, 0.12, loc=(0, 0, 1.6), color="lmk_brass", seg=48, seg2=4))
    p.append(torus(12.0, 0.15, loc=(0, 0, 1.0), color="lmk_brass", seg=48, seg2=4))
    rays = []
    for k in range(16):
        a = TAU * k / 16
        rays.append(nob(box((7.0, 0.18, 0.05), loc=(math.cos(a) * 4.5, math.sin(a) * 4.5, 2.2), rot=(0, 0, math.degrees(a)), color="lmk_brass")))
    p.append(merge(rays, "rays"))
    sock = []
    for k in range(8):
        a = TAU * (k + 0.5) / 8
        sock.append(box((1.4, 1.0, 0.5), loc=(math.cos(a) * 11.2, math.sin(a) * 11.2, 1.1), rot=(0, 0, math.degrees(a)), color="lmk_brass"))
        sock.append(tube([(math.cos(a) * 11.6, math.sin(a) * 11.6, 1.2), (math.cos(a) * 9.6, math.sin(a) * 9.6, 1.9), (math.cos(a) * 8.2, math.sin(a) * 8.2, 2.3)],
                         0.16, color="rubber", segs=6, smooth=2))
    p.append(merge(sock, "sockets"))
    for k in range(4):
        a = TAU * k / 4 + 0.3
        st = [box((2.4, 1.2, 0.5), loc=(0, 0, 0.25 + 0.0), color="lmk_obs_floor2"), box((2.4, 0.8, 0.5), loc=(0, 0.6, 0.75), color="lmk_obs_floor2")]
        p += xf(st, rot=(0, 0, math.degrees(a) - 90), loc=(math.cos(a) * 10.9, math.sin(a) * 10.9, 1.0))
    finish(p, "Firmament_Observatory_Engine_Dais", W, Dp, H,
           "Firmament Observatory centre (pivot = hall centre): a stepped round dais (r=12 at floor level, top z=2.2, r=9) "
           "with brass rings and a sunburst, eight cable sockets feeding the floor conduits, four small step blocks. "
           "Missions/Grade_Unknown/Firmament_Engine (with Wren's chair) stands on top at z=2.2. The Floor_Sectors start at its "
           "edge (r=12).", enterable=True)


K.run_batch([
    ("floor_sector", floor_sector),
    ("wall_sector", wall_sector),
    ("great_doors", great_doors),
    ("dome_lower_sector", dome_lower_sector),
    ("dome_upper_sector", dome_upper_sector),
    ("engine_dais", engine_dais),
])
