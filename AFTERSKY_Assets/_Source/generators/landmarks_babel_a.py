"""AFTERSKY - Environment/Landmarks, Old Babel part A: the flooded cathedral + bell tower (Joan of Arc), its
fortified plaza, the drowned stadium (Spartacus), the ruined mall atrium (Alexander), the rooftop fox shrine and
the hall of mirrors (Kitsune).
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/landmarks_babel_a.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landmarks_lib import *

WL = 6.0            # cathedral / plaza waterline (fill Terrain water to this height)
ST, STD, STL = "lmk_limestone", "lmk_limestone_dk", "lmk_limestone_lt"
CATH = ("Gothic cathedral on a 16-stud bay grid: nave runs along +Y, nave walls 2 thick at x=+-12 (inner face +-11), "
        "wall top z=22, vault/roof module on top (z=22..44). Waterline z=6. ")


# =====================================================================================================
# CATHEDRAL
# =====================================================================================================
def cathedral_west_front():
    W, Dp, H = 32, 8, 44
    p = []
    yf, T = 1.0, 3.0
    yc = yf + T / 2
    outline = [(-13, 0), (13, 0), (13, 26), (0, 43.0), (-13, 26)]
    wl = panel(outline, T, ST, y=yc, openings=[(0, 0.6, 8, 13.4, "pointed"), (-9.2, 6.0, 2.8, 10, "pointed"),
                                                (9.2, 6.0, 2.8, 10, "pointed"), (0, 31.0, 2.4, 4.0, "pointed")])
    boolean(wl, [cutter_xz(circle_pts(5.7, 0, 22.5, 28), y=yc, depth=T + 2)])
    niches = [cutter_xz(arch_pts(1.5, 3.4, "pointed"), y=yf, depth=1.2, loc=(sx * x, 0, 18.6)) for sx in (-1, 1) for x in (7.6, 9.6, 11.6)]
    boolean(wl, niches)
    p.append(wl)
    # porch with gabled hood and receding archivolts
    porch = panel([(-7.4, 0), (7.4, 0), (7.4, 13.8), (0, 17.6), (-7.4, 13.8)], 2.0, ST, y=yf - 1.0,
                  openings=[(0, 0.6, 10.6, 13.2, "pointed")])
    p.append(porch)
    for k, (w, yy) in enumerate(((10.0, yf - 1.6), (9.2, yf - 0.7), (8.4, yf + 0.2))):
        p.append(rib(w, 13.2 - k * 0.1, "pointed", 0.6, STL, y=yy, z0=0.6))
        for sx in (-1, 1):
            p.append(cyl(0.28, 8.4, loc=(sx * (w / 2 - 0.1), yy, 4.8), color=STL, segs=8))
    p += pinnacle(0.9, 4.0, ST, loc=(-7.4, yf - 1.0, 13.8)) + pinnacle(0.9, 4.0, ST, loc=(7.4, yf - 1.0, 13.8))
    # doors: one leaf hanging off its hinge, the other gone
    p += door_leaf(3.9, 12.0, loc=(-3.9, yf + 2.2, 0.3), rotz=-62)
    # tracery
    p += rose_window(0, 22.5, 5.7, yc, color=STL, spokes=12, broken=0.55, seed=3)
    for sx in (-1, 1):
        p += window(sx * 9.2, 6.0, 2.8, 10, "pointed", yc, color=STL, glass="lmk_glass_blue", mullions=1, broken=0.7, seed=4 + sx)
    p += window(0, 31.0, 2.4, 4.0, "pointed", yc, color=STL, mullions=0, broken=1.0)
    # string courses + gable copings
    for z, L in ((14.6, 26.4), (26.0, 26.4)):
        for sx in (-1, 1):
            if z == 14.6:
                p.append(box((8.4, 0.9, 0.55), loc=(sx * 9.0, yf - 0.3, z), color=STD))
            else:
                p.append(box((7.0, 0.9, 0.55), loc=(sx * 9.8, yf - 0.3, z), color=STD))
    for sx in (-1, 1):
        ang = math.degrees(math.atan2(17.0, 13.0))
        L = math.hypot(13, 17) + 0.6
        p.append(box((L, T + 0.6, 0.7), loc=(sx * 6.5, yc, 34.5), rot=(0, sx * ang, 0), color=STD))
    p += pinnacle(0.7, 2.2, STD, loc=(0, yc, 42.6), crockets=False)
    # corner buttresses with pinnacles (the right one lost its top)
    for sx in (-1, 1):
        p.append(box((3.0, 3.0, 31.0), loc=(sx * 14.5, 2.5, 15.5), color=ST))
        p += buttress(3.0, 5.0, 31.0, ST, loc=(sx * 14.5, 1.0, 0), steps=3)
        if sx < 0:
            p += pinnacle(1.3, 9.0, ST, loc=(sx * 14.5, 2.2, 31.0))
        else:
            p.append(chunk((2.4, 2.4, 2.2), loc=(14.5, 2.2, 32.0), color=ST, seed=3, noise_amt=0.15))
    # front steps sinking into the water
    for i in range(3):
        p.append(box((10.0 - i * 0.6, 1.2, 0.5 + i * 0.5), loc=(0, -3.3 + i * 1.1, (0.5 + i * 0.5) / 2), color=STD))
    p += rubble(9.0, -1.6, 0.0, 1.8, 7, ST, seed=5)
    p += rubble(-9.6, -2.0, 0.0, 1.4, 5, ST, seed=6)
    waterline(p, WL)
    p += barnacles(-12.5, 12.5, yf - 2.1, 3.0, WL - 0.3, 34, seed=2)
    p += hanging_kelp(-12, 12, yf - 0.8, 14.2, n=9, seed=3, L=(0.8, 3.0))
    p += moss_on([o for o in p if o.get("ak_color") == STD], thresh=0.6, thick=0.06, seed=7)
    finish(p, "Babel_Flooded_Cathedral_West_Front", W, Dp, 45,
           CATH + "West facade: deep pointed portal (8 wide, 13.4 tall, enterable, one door leaf hanging), rose window, "
                  "two lancets, gable to z=43, corner buttresses. Back face at y=+4 meets the first Nave_Bay (whose -Y end "
                  "is at the facade's back face).", enterable=True)


def _nave_side(s, seed=0):
    """One 16-long nave wall (built along X, then turned to run along Y at x = s*12)."""
    p = []
    wl = wall(16, 22, 2, ST, openings=[(0, 6.5, 5.2, 13.5, "pointed")])
    p.append(wl)
    p += window(0, 6.5, 5.2, 13.5, "pointed", 0.0, color=STL, glass="lmk_glass_blue", mullions=1, broken=0.65, seed=seed,
                tracery=True)
    p.append(box((16, 2.6, 0.6), loc=(0, 0, 21.7), color=STD))                                # cornice
    p.append(box((16, 2.4, 0.5), loc=(0, 0, 5.9), color=STD))                                 # sill course
    xf(p, rot=(0, 0, 90), loc=(s * 12, 0, 0))
    # buttress at the +Y seam, outside
    p += buttress(2.0, 2.6, 18.0, ST, loc=(s * 13, 7.0, 0), rotz=90 * s, steps=2)
    p += pinnacle(0.8, 4.0, ST, loc=(s * 14.0, 7.0, 18.0))
    # vaulting shaft at the +Y seam, inside
    p.append(cyl(0.45, 21.4, loc=(s * 10.6, 7.4, 11.3), color=STL, segs=10))
    p.append(lathe([(0.5, 0), (0.9, 0.7), (0.9, 1.0), (0.6, 1.0)], loc=(s * 10.6, 7.4, 20.6), color=STL, segs=10))
    return p


def cathedral_nave_bay():
    W, Dp, H = 32, 16, 22
    p = [box((22.2, 16, 0.6), loc=(0, 0, 0.3), color=STD)]
    p += flagstones(22, 16, 2.0, ST, z=0.7, seed=11, missing=0.06, color2=STD, thick=0.15)
    for s in (-1, 1):
        p += _nave_side(s, seed=5 + s)
    rnd = random.Random(4)
    for i, y in enumerate((-5.5, -2.0, 1.5, 5.0)):
        for sx in (-1, 1):
            if rnd.random() < 0.25:
                continue
            tilt = rnd.choice([0, 0, 12, -70])
            p.append(pew(sx * 5.4 + rnd.uniform(-0.4, 0.4), y, 0.7, L=7.4, rot=rnd.uniform(-6, 6), tilt=tilt))
    p += rubble(-7.5, -6.0, 0.7, 1.6, 5, ST, seed=8)
    waterline(p, WL)
    for s in (-1, 1):
        p += hanging_kelp(s * 10.85, s * 10.85 + 0.01, -6, 5.6, n=1, seed=s + 4)
    finish(p, "Babel_Flooded_Cathedral_Nave_Bay", W, Dp, H,
           CATH + "One nave bay: two 22-tall side walls with a traceried lancet (5.2 x 13.5), buttress + vaulting shaft at the "
                  "+Y seam, flagstone floor at z=0.7, rotted pews under the water. Repeat every 16 along Y; put "
                  "Nave_Vault (or Nave_Vault_Collapsed) on top at z=22.", enterable=True)


def _nave_vault(collapsed):
    W, Dp, H = 32, 16, 22
    p = []
    span, T = 22.0, 1.0
    hv = span * 0.75
    v = vault(span, 16, T, ST, kind="pointed", z0=0.0, axis="Y")
    p.append(v)
    for s in (-1, 1):
        p.append(box((2.0, 16, 6.0), loc=(s * 12, 0, 3.0), color=ST))                         # haunch walls
        p.append(box((2.6, 16, 0.5), loc=(s * 12.2, 0, 6.25), color=STD))                     # wall plate / gutter
    roof = gable_roof(16, 26.0, 6.0, 50, "lmk_slate", overhang=0.6, T=0.5, course=0.8, ridge_cap="lmk_leadroof")
    xf(roof, rot=(0, 0, 90))
    p += roof
    ribs = [tube([(px * 0.97, 7.4, pz - 0.3) for (px, pz) in vault_inner_z(span, "pointed")[2:]], 0.4, color=STL, segs=6, flat=0.8)]
    inner = vault_inner_z(span, "pointed")
    hv = max(z for _, z in inner)
    for sgn in (-1, 1):
        pts = []
        for i in range(17):
            t = i / 16
            x = -10.6 + 21.2 * t
            y = sgn * (-7.4 + 14.8 * t)
            pts.append((x, y, arch_height_at(inner, x) - 0.35))
        ribs.append(tube(pts, 0.32, color=STL, segs=6, flat=0.8))
    ribs.append(tube([(0, -8, hv - 0.3), (0, 8, hv - 0.3)], 0.3, color=STL, segs=6))
    p += ribs
    p.append(ico(0.7, loc=(0, 0, hv - 0.5), color=STL, subdiv=1))
    if collapsed:
        hole = jag_circle(6.0, 2.0, -1.0, n=16, amt=0.3, seed=4)
        for ob in [v] + roof[:2] + ribs:
            boolean(ob, [cutter_xy(hole, -2, 30)])
        # exposed rafters around the hole and a dangling rib fragment
        raf = []
        for y in (-6.5, -3.5, 3.5, 6.5):
            for s in (-1, 1):
                raf.append(beam((s * 13.2, y, 6.3), (0.2 * s, y, 21.0), 0.35, 0.45, color="lmk_wood_dk"))
        p.append(merge(raf, "rafters", nobevel=False))
        p.append(tube([(6.5, -4.6, 13.0), (7.2, -4.9, 9.5), (7.0, -5.0, 6.0)], 0.32, color=STL, segs=6))
        p.append(chunk((1.6, 1.2, 1.0), loc=(7.0, -5.0, 5.6), color=ST, seed=9))
        nm, extra = "Babel_Flooded_Cathedral_Nave_Vault_Collapsed", "A 12-stud hole has fallen through the vault and roof: exposed " \
            "rafters, a dangling rib. Climb in/out of the nave here."
    else:
        bm_cut = jag_circle(1.6, -6.5, 3.0, n=10, amt=0.35, seed=7)
        boolean(roof[0], [cutter_xy([(x, y) for x, y in bm_cut], 10, 30)])
        nm, extra = "Babel_Flooded_Cathedral_Nave_Vault", "Intact pointed rib vault (diagonal + transverse + ridge ribs), slate roof with a few slates gone."
    p += moss_on([roof[0], roof[1]], thresh=0.8, thick=0.06, seed=3, ragged=0.35)
    finish(p, nm, W, Dp, H, CATH + "Vault + roof for one 16-stud bay; sits on Nave_Bay at z=22 (haunch walls on the wall tops), "
           "ridge at z=+21.5. " + extra)


def cathedral_nave_vault():
    _nave_vault(False)


def cathedral_nave_vault_collapsed():
    _nave_vault(True)


def cathedral_apse():
    W, Dp, H = 32, 16, 44
    p = []
    cy0 = -8.0
    nf = 5
    ring = revolve([(11, 0), (13, 0), (13, 22), (11, 22)], 0, 180, segs=nf, color=ST, loc=(0, cy0, 0))
    cuts, trac = [], []
    for k in range(nf):
        a = 18 + 36 * k
        c = cutter_xz(arch_pts(3.6, 13, "pointed"), y=0, depth=6, loc=(0, 0, 6.5))
        cuts += radial([c], a, 12.0, (0, cy0, 0))
        w_ = window(0, 6.5, 3.6, 13, "pointed", 0.0, color=STL, glass=random.Random(k).choice(["lmk_glass_blue", "lmk_glass_red", "lmk_glass_gold"]),
                    mullions=1, broken=0.6, seed=k)
        trac += radial(w_, a, 11.45, (0, cy0, 0))
    boolean(ring, cuts)
    p += [ring] + trac
    p.append(revolve([(11, 22), (13, 22), (13, 28), (11, 28)], 0, 180, segs=nf, color=ST, loc=(0, cy0, 0)))     # haunch
    p.append(revolve([(10.6, 21.4), (13.6, 21.4), (13.6, 22.0), (10.6, 22.0)], 0, 180, segs=nf, color=STD, loc=(0, cy0, 0)))
    for k in range(1, nf):
        a = 36 * k
        b = box((1.6, 2.8, 18), loc=(0, -1.4, 9.0), color=ST)
        pin = pinnacle(0.7, 3.6, ST, loc=(0, -1.6, 18.0))
        p += radial([b] + pin, a, 13.0, (0, cy0, 0))
    dome = dome_shell(12.0, 1.0, ST, a0=0, a1=180, e0=0, e1=90, segs=20, n=8, z0=22, x=0, y=cy0)
    p.append(dome)
    for k in range(nf + 1):
        a = math.radians(36 * k)
        pts = [(math.cos(a) * 10.7 * math.cos(math.radians(e)), cy0 + math.sin(a) * 10.7 * math.cos(math.radians(e)),
                22 + 10.7 * math.sin(math.radians(e))) for e in range(0, 91, 10)]
        p.append(tube(pts, 0.3, color=STL, segs=6))
    p.append(revolve([(0.05, 43.6), (13.7, 28.0), (13.7, 27.5), (0.05, 43.0)], 0, 180, segs=16, color="lmk_slate", loc=(0, cy0, 0)))
    p.append(revolve([(10.95, 0), (0.05, 0), (0.05, 0.7), (10.95, 0.7)], 0, 180, segs=16, color=STD, loc=(0, cy0, 0)))
    # sanctuary: three steps, altar, toppled candlesticks
    for i in range(3):
        p.append(box((10 - i * 1.4, 6 - i * 1.0, 0.5), loc=(0, -1.0 + i * 0.5, 0.95 + i * 0.5), color=STL))
    p.append(box((4.6, 2.0, 2.4), loc=(0, 1.0, 3.4), color=STL, bevel=0.05))
    p.append(box((5.0, 2.4, 0.3), loc=(0, 1.0, 4.75), color=STD))
    for i, (x, rz) in enumerate(((-1.6, 0), (1.9, 70))):
        cs = lathe([(0.35, 0), (0.12, 0.2), (0.08, 1.6), (0.25, 1.8), (0.05, 1.9)], color="lmk_brass", segs=8)
        move(cs, rot=(90 if i else 0, 0, rz), loc=(x, 1.0 if not i else -0.5, 4.9 if not i else 2.3))
        p.append(cs)
    p += rubble(6.0, -3.0, 0.7, 2.0, 6, ST, seed=12)
    waterline(p, WL)
    finish(p, "Babel_Flooded_Cathedral_Apse", W, Dp, H,
           CATH + "Semicircular east end (five traceried lancets, half-dome with ribs, conical slate roof to z=43.6, "
                  "altar on three steps). Attach to the last Nave_Bay: the apse's open -Y side (y=-8) is the seam; its walls "
                  "continue the nave walls (x=+-11..13).", enterable=True)


def bell_tower_base():
    W, Dp, H = 16, 16, 36
    p = []
    T = 2.2
    for k, ang in enumerate((0, 90, 180, 270)):
        ops = [(-2.6, 14.0, 2.0, 7.0, "pointed"), (2.6, 14.0, 2.0, 7.0, "pointed"), (0, 25.0, 2.4, 8.0, "pointed")]
        if ang == 0:
            ops = [(0, 0.6, 4.6, 9.0, "pointed")] + ops
        wl = wall(14, 36, T, ST, openings=ops, y=-7 + T / 2)
        parts = [wl]
        for (ox, zb, w, h, kd) in ops[(1 if ang == 0 else 0):]:
            parts += window(ox, zb, w, h, kd, -7 + T / 2, color=STL, glass="lmk_glass", mullions=0, broken=0.85, seed=k * 7 + int(zb))
        for z in (12.0, 24.0, 35.6):
            parts.append(box((15.2, 0.8, 0.5), loc=(0, -7.2, z), color=STD))
        for sx in (-1, 1):   # angle buttresses
            parts.append(box((1.6, 1.0, 30 - 4), loc=(sx * 6.2, -7.5, 13), color=ST))
            parts.append(wedge((1.6, 1.0, 2.0), loc=(sx * 6.2, -7.5, 27.0), rot=(0, 0, 180), color=ST))
        p += xf(parts, rot=(0, 0, ang))
    p.append(box((10, 10, 0.6), loc=(0, 0, 0.3), color=STD))
    top = box((10.2, 10.2, 1.0), loc=(0, 0, 35.5), color=STD)
    boolean(top, [cutter_xy([(1.0, -4.8), (4.8, -4.8), (4.8, 1.2), (1.0, 1.2)], 34, 37),
                  cutter_xy(jag_circle(2.2, -1.8, 1.6, n=12, amt=0.3, seed=3), 34, 37)])
    p.append(top)
    p += spiral_stair(0.7, 4.7, 0.6, 35.0, 0.72, STD, start=-60, step_deg=20)
    p += rubble(2.0, 2.4, 0.6, 1.4, 5, ST, seed=3)
    waterline(p, WL)
    p += barnacles(-6.5, 6.5, -8.0, 2.5, WL - 0.3, 18, seed=5)
    p += moss_on([o for o in p if o.get("ak_color") == STD and o.dimensions.z < 1.2], thresh=0.6, thick=0.05, seed=4)
    finish(p, "Babel_Flooded_Cathedral_Bell_Tower_Base", W, Dp, H,
           "Square Gothic bell tower shaft, 14x14 walls (2.2 thick) + angle buttresses, 36 tall, pointed door at -Y, "
           "lancets on every face, a spiral stair inside to the top floor (z=36, with the stair hatch and the ragged hole the "
           "bell crashed through). Waterline z=6. Stack Bell_Tower_Belfry on top (z=36), then Bell_Tower_Spire. Stands "
           "beside the west front (e.g. its +X wall against the facade's corner).", enterable=True)


def bell_tower_belfry():
    W, Dp, H = 16, 16, 17
    p = []
    T = 2.2
    for k, ang in enumerate((0, 90, 180, 270)):
        wl = wall(14, 15, T, ST, openings=[(0, 1.5, 6.6, 12.0, "pointed")], y=-7 + T / 2)
        parts = [wl, rib(6.6, 12.0, "pointed", 0.5, STL, y=-7.9, z0=1.5)]
        parts += louvres(0, 2.0, 6.0, 8.4, -7 + T / 2, n=8, missing=0.35 + 0.1 * k, seed=k)
        parts.append(box((15.2, 0.8, 0.5), loc=(0, -7.2, 15.0), color=STD))
        parts += crenellations(14.0, 0.8, 1.4, STD, loc=(0, -6.6, 15.2), merlon=1.4, gap=0.9, seed=k, broken=0.2)
        for sx in (-1, 1):
            parts.append(box((1.6, 1.0, 15), loc=(sx * 6.2, -7.5, 7.5), color=ST))
        p += xf(parts, rot=(0, 0, ang))
    for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        if (sx, sy) == (1, 1):
            p.append(chunk((1.4, 1.4, 1.0), loc=(6.6, 6.6, 15.6), color=ST, seed=4))
            continue
        p += pinnacle(0.7, 2.0, ST, loc=(sx * 6.6, sy * 6.6, 15.0), crockets=False)
    # timber bell frame with the empty, broken headstock
    fr = []
    for y in (-2.0, 2.0):
        for x in (-3.4, 3.4):
            fr.append(beam((x, y, 0.2), (x * 0.45, y, 9.0), 0.6, 0.6, color="lmk_wood_dk"))
        fr.append(beam((-4.2, y, 0.5), (4.2, y, 0.5), 0.7, 0.7, color="lmk_wood_dk"))
        fr.append(beam((-2.2, y, 9.1), (2.2, y, 9.1), 0.7, 0.7, color="lmk_wood_dk"))
    for x in (-3.6, 3.6):
        fr.append(beam((x, -2.4, 0.5), (x, 2.4, 0.5), 0.6, 0.6, color="lmk_wood_dk"))
    p.append(merge(fr, "bellframe", nobevel=False))
    p.append(beam((-1.9, -2.3, 9.6), (-0.8, 2.6, 6.8), 0.9, 0.9, color="lmk_wood"))       # headstock, one gudgeon torn out
    p.append(torus(2.4, 0.12, loc=(2.5, 3.6, 1.2), rot=(80, 0, 20), arc=200, color="lmk_wood", seg=16, seg2=5))   # wheel rim
    p.append(tube([(-1.0, 2.6, 6.8), (-0.6, 2.4, 4.0), (0.3, 1.0, 1.0), (1.6, 0.0, 0.7)], 0.07, color="lmk_cloth_pale", segs=5, smooth=3))
    fl = box((12.2, 12.2, 0.4), loc=(0, 0, 0.2), color="lmk_wood_grey")
    boolean(fl, [cutter_xy(jag_circle(2.4, -0.6, 0.4, n=12, amt=0.3, seed=2), -1, 2)])
    p.append(fl)
    p += moss_on([o for o in p if o.get("ak_color") == STD], thresh=0.6, thick=0.05, seed=2)
    finish(p, "Babel_Flooded_Cathedral_Bell_Tower_Belfry", W, Dp, H,
           "Belfry stage on Bell_Tower_Base (z=36): four big louvred pointed openings, crenellated parapet at z=15, a heavy oak "
           "bell frame that is EMPTY - headstock torn loose, wheel fallen, frayed rope, a ragged hole in the floor. The bell "
           "itself is Missions/Historical/Joan_of_Arc/Sunken_Siege_Bell, under the water at the tower foot. Bell_Tower_Spire "
           "sits on top at z=15.")


def bell_tower_spire():
    W, Dp, H = 16, 16, 32
    p = []
    sp = lathe([(6.0, 0), (5.6, 1.0), (0.4, 31.0), (0.05, 32.0)], color=STD, segs=8)
    move(sp, rot=(0, 0, 22.5))
    hole = cutter_xz(jag(circle_pts(1.4, 0, 0, 10), 0.3, seed=3), y=0, depth=4, loc=(0, 0, 0))
    radial([hole], 112.5, 4.6)
    xf([hole], loc=(0, 0, 9.0))
    tip = cutter_xy([(-3, -3), (3, -3), (3, 3), (-3, 3)], 27.5, 40)
    boolean(sp, [hole, tip])
    p.append(sp)
    p.append(chunk((1.0, 1.0, 1.6), loc=(0.2, 0.1, 27.8), rot=(10, 8, 0), color=STD, seed=5))
    cr = []
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        for z in range(3, 26, 3):
            r = 6.0 - 5.6 * (z / 31) + 0.2
            cr.append(nob(ico(0.28, loc=(math.cos(a) * r, math.sin(a) * r, z), color=ST, subdiv=1, scale=(1, 1, 1.4))))
    p.append(merge(cr, "crockets"))
    p.append(lathe([(6.6, 0), (6.6, 0.8), (6.1, 1.1), (6.0, 1.1)], color=ST, segs=8))
    for k in range(4):
        ang = 90 * k
        luc = panel([(-1.6, 0), (1.6, 0), (1.6, 3.0), (0, 5.0), (-1.6, 3.0)], 0.6, ST, y=0.0, openings=[(0, 0.4, 1.4, 3.2, "pointed")])
        roofl = box((3.4, 2.8, 0.3), loc=(0, 1.3, 4.0), color="lmk_slate")
        p += radial([luc, roofl], ang - 90, 5.6, (0, 0, 2.0))
    for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        p += pinnacle(0.8, 6.5, ST, loc=(sx * 6.4, sy * 6.4, 0.0))
    p += moss_on([sp], thresh=0.35, thick=0.05, seed=6, ragged=0.6)
    finish(p, "Babel_Flooded_Cathedral_Bell_Tower_Spire", W, Dp, H,
           "Octagonal stone spire with crockets, four lucarnes and corner pinnacles; the tip has snapped off at z=27.5 and one "
           "face has a ragged hole. Sits on Bell_Tower_Belfry (at its z=15).")


# =====================================================================================================
# CATHEDRAL PLAZA (old fortified town)
# =====================================================================================================
def plaza_paving():
    W, Dp, H = 32, 32, 6
    p = [box((32, 32, 0.6), loc=(0, 0, 0.3), color=STD)]
    p += flagstones(32, 32, 2.65, ST, z=0.85, seed=21, missing=0.07, color2=STD, thick=0.25)
    bas = revolve([(4.4, 0.6), (5.0, 0.6), (5.0, 2.2), (4.4, 2.2)], segs=8, color=STL)
    boolean(bas, [cutter_xz([(3.2, 1.2), (6.0, 1.2), (6.0, 3.0), (3.2, 3.0)], y=0, depth=2.0)])
    p.append(bas)
    p.append(revolve([(0.05, 0.6), (4.5, 0.6), (4.5, 0.9), (0.05, 0.9)], segs=8, color=STD))
    p += column(0.8, 3.6, STL, loc=(0, 0, 0.9), style="drum", broken=3.6, seed=3)
    tb = lathe([(0.3, 0), (2.4, 0.2), (2.6, 0.6), (0.6, 0.7)], color=STL, segs=16)
    move(tb, rot=(70, 0, 20), loc=(5.6, 3.6, 2.0))
    p.append(tb)
    for (x, y) in ((-6, -12), (6, -12), (-12, 6), (12, -6)):
        p.append(lathe([(0.55, 0), (0.55, 1.6), (0.4, 2.0), (0.05, 2.1)], loc=(x, y, 0.85), color=STL, segs=10))
    p.append(box((2.2, 2.2, 0.15), loc=(-7, 7, 0.9), color="lmk_iron"))
    p += rubble(-9, -7, 0.85, 2.4, 8, ST, seed=4)
    p += rubble(10, 9, 0.85, 1.8, 5, ST, seed=5)
    p += moss_on(p[1:3], thresh=0.7, thick=0.04, seed=3, color="lmk_tide", ragged=0.6)
    p += puddles(-14, 14, -14, 14, 0.85, 6, seed=2, size=(1.2, 2.6))
    p += hanging_kelp(-4.6, 4.6, -4.8, 2.2, n=6, seed=2, L=(0.6, 1.4))
    finish(p, "Babel_Cathedral_Plaza_Paving", W, Dp, H,
           "Square of the cathedral plaza: worn wet flagstones (top z=0.85, some sunk or missing), a broken octagonal fountain "
           "basin with a snapped column, bollards, drain grate. Normally under water (it rises during The Siege Bell). Tile 2x2 "
           "or more around the cathedral; the four outer corners are where the siege engines stand.")


def plaza_rampart_wall():
    W, Dp, H = 32, 12, 18
    p = []
    p.append(box((32, 7.6, 3.0), loc=(0, -2.0, 1.5), color=STD, taper=(1.0, 0.85)))
    body = box((32, 6.0, 12.0), loc=(0, -1.0, 8.0), color=ST)
    cuts = [cutter_xz([(-0.25, 0), (0.25, 0), (0.25, 2.6), (-0.25, 2.6)], y=-4.0, depth=2.0, loc=(x, 0, 8.0)) for x in (-12, -4, 4, 12)]
    cuts.append(cutter_xz(jag([(-2.2, 0), (2.2, 0), (1.6, 3.2), (-1.4, 2.8)], 0.3, seed=5), y=-4.0, depth=3.0, loc=(7.0, 0, 11.2)))
    boolean(body, cuts)
    p.append(body)
    p.append(box((32, 6.4, 0.6), loc=(0, -1.0, 14.3), color=STD))
    par = box((32, 1.2, 1.4), loc=(0, -3.4, 15.3), color=ST)
    p.append(par)
    mer = crenellations(32, 1.2, 2.6, ST, loc=(0, -3.4, 16.0), merlon=1.8, gap=1.2, seed=3, broken=0.12)
    boolean(mer[0], [cutter_xz([(-0.18, 0), (0.18, 0), (0.18, 1.6), (-0.18, 1.6)], y=-3.4, depth=2, loc=(x, 0, 16.5))
                     for x in (-13.5, -7.5, -1.5, 4.5, 10.5)])
    p += mer
    p.append(box((32, 0.8, 1.0), loc=(0, 1.6, 15.1), color=ST))
    p.append(stairs(3.6, 20, 0.7, 1.15, STD, loc=(-14.5, 4.0, 0), rotz=-90, worn=0.3, seed=2))
    p.append(box((4.0, 4.0, 0.6), loc=(10.4, 4.0, 13.7), color=STD))
    p.append(box((4.0, 4.0, 13.4), loc=(10.4, 4.0, 6.7), color=ST))
    waterline(p, WL)
    p += barnacles(-15, 15, -4.9, 2.6, WL - 0.3, 26, seed=3)
    p += hanging_kelp(-15, 15, -4.4, 14.0, n=8, seed=4, L=(0.8, 2.6))
    p += rubble(6.5, -5.0, 0.0, 1.4, 5, ST, seed=7)
    p += moss_on([p[2], par], thresh=0.6, thick=0.05, seed=5)
    finish(p, "Babel_Cathedral_Plaza_Rampart_Wall", W, Dp, H,
           "Curtain wall of the old fortified town around the plaza: battered base, wall-walk at z=14.6 behind crenellations "
           "(outer face -Y, arrow slits, one breach), stone stair on the inner side (+Y) up to the walk. Waterline z=6. Wall "
           "body y=-4..+2; joins Plaza_Corner_Tower at either end.")


def plaza_corner_tower():
    W, Dp, H = 16, 16, 26
    p = []
    p.append(lathe([(8.0, 0), (7.5, 3.0), (5.0, 3.0), (5.0, 0)], color=STD, segs=24))
    ring = revolve([(5.0, 3.0), (7.5, 3.0), (7.5, 22.0), (5.0, 22.0)], segs=24, color=ST)
    cuts = []
    for ang, z, w, h in ((90, 3.0, 3.4, 7.0), (180, 14.6, 3.0, 6.0), (270, 14.6, 3.0, 6.0)):
        cuts += radial([cutter_xz(arch_pts(w, h, "round"), y=0, depth=6, loc=(0, 0, z))], ang, 6.25)
    for ang in (0, 45, 135, 225, 315):
        for z in (8.0, 17.0):
            cuts += radial([cutter_xz([(-0.25, 0), (0.25, 0), (0.25, 3.0), (-0.25, 3.0)], y=0, depth=6, loc=(0, 0, z))], ang + (20 if z > 10 else 0), 6.25)
    boolean(ring, cuts)
    p.append(ring)
    p.append(cyl(5.1, 0.6, loc=(0, 0, 3.3), color=STD, segs=24))
    fl = cyl(5.1, 0.6, loc=(0, 0, 14.3), color="lmk_wood_dk", segs=24)
    boolean(fl, [cutter_xy([(1.0, 1.0), (3.0, 1.0), (3.0, 3.0), (1.0, 3.0)], 13, 16)])
    p.append(fl)
    p.append(cyl(5.1, 0.8, loc=(0, 0, 22.4), color=STD, segs=24))
    lad = [box((0.15, 0.15, 11.0), loc=(1.4 + dx, 3.6, 9.0), color="lmk_wood") for dx in (0, 1.2)]
    lad += [box((1.3, 0.12, 0.12), loc=(2.0, 3.6, 4.0 + i * 0.9), color="lmk_wood") for i in range(12)]
    p.append(merge(lad, "ladder"))
    cor = []
    for k in range(16):
        a = TAU * k / 16
        cor.append(box((1.0, 1.0, 1.0), loc=(math.cos(a) * 7.6, math.sin(a) * 7.6, 21.6), rot=(0, 0, math.degrees(a)), color=STD))
    p.append(merge(cor, "corbels", nobevel=False))
    p.append(revolve([(6.6, 22.0), (7.9, 22.0), (7.9, 23.4), (6.6, 23.4)], segs=24, color=ST))
    mer = []
    for k in range(10):
        if k == 6:
            continue
        a = 360 * k / 10
        m = box((2.0, 1.3, 2.4), loc=(0, -7.25, 24.6), color=ST)
        move(m, rot=(0, 0, a + 90))
        mer.append(m)
    p.append(merge(mer, "merlons", nobevel=False))
    waterline(p, WL)
    p += barnacles(-1.5, 1.5, -7.6, 3.2, WL - 0.3, 8, seed=2)
    p += moss_on([ring], thresh=0.5, thick=0.04, seed=8)
    finish(p, "Babel_Cathedral_Plaza_Corner_Tower", W, Dp, H,
           "Round corner tower of the plaza ramparts (r=7.5): ground door at +Y, wall-walk doorways at z=14.6 facing -X and -Y "
           "(rotate per corner so they meet the Rampart_Wall walks), timber floor + ladder, machicolation corbels and "
           "crenellated open top at z=23.4. The siege engines bombard from these corners. Waterline z=6.", enterable=True)


# =====================================================================================================
# DROWNED STADIUM (Spartacus)
# =====================================================================================================
WLS = 8.0
CON, COND = "lmk_concrete", "lmk_concrete_dk"
NT, RUN, RISE, Z0 = 12, 2.4, 1.2, 4.0


def _tier_profile(y0=-15.0, back=13.8):
    prof = [(y0, 0.0), (y0, Z0)]
    for i in range(NT):
        y1 = y0 + (i + 1) * RUN
        prof.append((y1, Z0 + i * RISE))
        if i < NT - 1:
            prof.append((y1, Z0 + (i + 1) * RISE))
    prof.append((y0 + NT * RUN, 0.0))
    return prof


def _seat(x, y, z, color, rnd, rz=0.0):
    out = [box((1.35, 1.0, 0.14), loc=(0, 0, 0.75), color=color), box((1.35, 0.12, 0.95), loc=(0, 0.5, 1.25), rot=(-10, 0, 0), color=color),
           box((0.2, 0.6, 0.7), loc=(0, 0.1, 0.35), color="lmk_truss")]
    if rnd.random() < 0.15:     # seat back snapped off
        out = [out[0], out[2]]
    for o in out:
        nob(o)
    return xf(out, rot=(0, 0, rz), loc=(x, y, z))


def stadium_stand():
    W, Dp, H = 32, 32, 24
    p = []
    body = extrude_x(_tier_profile(), 32, CON)
    cut = [box((5.0, 18.0, 6.0), loc=(0, 7.0, 10.0)),
           cutter_xy(jag([(10.5, 6.0), (16.5, 6.0), (16.5, 14.0), (12.5, 14.0)], 0.6, seed=3), 13.6, 30)]
    boolean(body, cut)
    p.append(body)
    back = box((32, 2.2, 24), loc=(0, 14.9, 12), color=COND)
    boolean(back, [box((5.0, 4, 6.0), loc=(0, 14.9, 10.0))] +
            [cutter_xz([(-2.5, 0), (2.5, 0), (2.5, 3.0), (-2.5, 3.0)], y=14.9, depth=4, loc=(x, 0, 18.6)) for x in (-10, 10)])
    p.append(back)
    p.append(box((32, 1.0, 1.4), loc=(0, -15.5, Z0 + 0.7), color=COND))               # pitch-side barrier
    p += railing(32, 1.1, loc=(0, -15.3, Z0 + 1.4), spacing=1.6, bent=10, seed=2, missing=((3, 7),))
    for x in (-10.5, 10.5):                                                             # vomitory side walls + rails
        pass
    for sx in (-1, 1):
        p.append(box((0.5, 7.5, 2.2), loc=(sx * 2.75, 2.6, 12.0), color=COND))
    rnd = random.Random(7)
    seats, seats2, steps = [], [], []
    for i in range(NT):
        y = -15.0 + i * RUN + RUN * 0.55
        z = Z0 + i * RISE
        for k in range(17):
            x = -15.2 + k * 1.9
            if abs(abs(x) - 9.5) < 1.3:
                continue
            if 5 <= i <= 7 and abs(x) < 3.2:
                continue
            if i >= 8 and x > 10.0:
                continue
            r = rnd.random()
            if r < 0.22:
                continue
            col = "lmk_seat" if (k + i) % 7 else "lmk_seat_red"
            sp = _seat(x, y, z, col, rnd, rz=rnd.uniform(-6, 6) if r > 0.9 else 0)
            (seats if col == "lmk_seat" else seats2).extend(sp)
        for sx in (-1, 1):
            steps.append(nob(box((2.2, RUN / 2, RISE / 2), loc=(sx * 9.5, -15.0 + i * RUN + RUN * 0.25, z + RISE / 4), color=COND)))
    p += [merge(seats, "seats"), merge(seats2, "seats2"), merge(steps, "aisle_steps")]
    for sx in (-1, 1):
        pts = [(sx * 8.2, -15.0 + i * RUN, Z0 + i * RISE + 2.6) for i in (0, NT - 1)]
        p.append(tube(pts, 0.07, color="lmk_iron", segs=5))
        p.append(merge([nob(cyl(0.05, 2.6, loc=(sx * 8.2, -15.0 + i * RUN, Z0 + i * RISE + 1.3), color="lmk_iron", segs=4)) for i in range(0, NT, 3)], "posts"))
    fallen = [_seat(rnd.uniform(-14, 14), -15.0 + j * RUN + 1.2, Z0 + j * RISE - 0.4, "lmk_seat", rnd, rz=rnd.uniform(0, 360)) for j in (9, 10)]
    for f in fallen:
        xf(f, rot=(0, 0, 0))
    p += rubble_heap(12.8, 9.0, Z0 + 9 * RISE, 2.2, 2.4, 1.0, color=CON, seed=4, n=6)
    p += rubble(13, 6.0, Z0 + 8 * RISE, 1.6, 4, CON, seed=6)
    waterline(p, WLS)
    p += hanging_kelp(-15, 15, -15.9, Z0 + 0.4, n=10, seed=5, L=(0.6, 2.0))
    p += moss_on([body], thresh=0.85, thick=0.04, seed=6, color="lmk_tide", ragged=0.5)
    finish(p, "Babel_Drowned_Stadium_Stand", W, Dp, H,
           "Straight grandstand section: 12 raked concrete tiers (rise 1.2, run 2.4) facing the pitch at -Y, faded plastic "
           "seats (many gone), aisles at x=+-9.5, a vomitory tunnel through the back wall, broken corner at +X top. Pitch-side "
           "barrier at y=-15.5, z=4. Waterline z=8 (the lowest four tiers drown). Repeat along X; Stand_Corner joins two "
           "straight runs; Stadium_Roof rests on the back wall (top z=24, y=13.8..16).", enterable=True)


def stadium_stand_corner():
    W, Dp, H = 32, 32, 24
    p = []
    prof = [(y + 16.0, z) for (y, z) in _tier_profile(y0=-15.0)]
    prof = [(max(r, 0.5), z) for (r, z) in prof]
    body = revolve(list(reversed(prof)) if False else prof, 0, 90, segs=12, color=CON, loc=(-16, -16, 0))
    p.append(body)
    p.append(revolve([(29.8, 0), (32.0, 0), (32.0, 24.0), (29.8, 24.0)], 0, 90, segs=12, color=COND, loc=(-16, -16, 0)))
    p.append(revolve([(0.6, 0), (1.6, 0), (1.6, Z0 + 1.4), (0.6, Z0 + 1.4)], 0, 90, segs=6, color=COND, loc=(-16, -16, 0)))
    rnd = random.Random(9)
    seats, steps = [], []
    for i in range(NT):
        r = 1.0 + i * RUN + RUN * 0.55
        z = Z0 + i * RISE
        n = max(1, int((math.pi / 2) * r / 1.9))
        for k in range(n):
            a = (k + 0.5) / n * 90
            if abs(a - 45) < 4.5:
                continue
            if rnd.random() < 0.25:
                continue
            ar = math.radians(a)
            seats += _seat(-16 + math.cos(ar) * r, -16 + math.sin(ar) * r, z, "lmk_seat", rnd, rz=a - 90 + 180)
        st = box((2.0, RUN / 2, RISE / 2), loc=(0, 1.0 + i * RUN + RUN * 0.25, z + RISE / 4), color=COND)
        move(st, rot=(0, 0, -45), loc=(-16, -16, 0))
        steps.append(nob(st))
    p += [merge(seats, "seats"), merge(steps, "steps")]
    p += rubble(-2, -2, Z0 + 6 * RISE, 1.5, 4, CON, seed=3)
    waterline(p, WLS)
    finish(p, "Babel_Drowned_Stadium_Stand_Corner", W, Dp, H,
           "Curved corner stand: the same tier profile as Stadium_Stand swept through 90 deg about the pitch corner at local "
           "(-16, -16), seats following the arcs, one radial aisle. Its two straight edges (x=-16 side and y=-16 side) meet "
           "straight Stand sections turned 90 deg apart. Waterline z=8.", enterable=True)


def stadium_roof():
    W, Dp, H = 32, 24, 14
    p = []
    tr = []
    for x in (-14.5, 0.0, 14.5):
        tr.append(beam((x, 11.0, 0.0), (x, 11.0, 12.0), 0.9, 0.9, color="lmk_truss"))
        top = [(x, 11.5, 12.0), (x, -11.8, 13.6)]
        bot = [(x, 11.0, 6.0), (x, -11.8, 12.8)]
        tr.append(beam(top[0], top[1], 0.5, 0.6, color="lmk_truss"))
        tr.append(beam(bot[0], bot[1], 0.4, 0.45, color="lmk_truss"))
        n = 7
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            pt = lambda a, b, t: tuple(a[j] + (b[j] - a[j]) * t for j in range(3))
            tr.append(beam(pt(*bot, t0), pt(*top, t1 if i % 2 == 0 else t0), 0.22, 0.22, color="lmk_truss"))
            tr.append(beam(pt(*top, t0), pt(*bot, t0), 0.22, 0.22, color="lmk_truss"))
    p.append(merge(tr, "trusses", nobevel=False))
    pur = []
    for i in range(9):
        t = i / 8
        y = 11.5 + (-11.8 - 11.5) * t
        z = 12.0 + 1.6 * t + 0.35
        pur.append(box((31.4, 0.35, 0.35), loc=(0, y, z), color="lmk_truss"))
    p.append(merge(pur, "purlins", nobevel=False))
    rnd = random.Random(3)
    sheets = []
    ang = math.degrees(math.atan2(1.6, 23.3))
    for xi in range(8):
        for yi in range(3):
            r = rnd.random()
            if r < 0.3:
                continue
            x = -14 + xi * 4.0
            y = 7.6 - yi * 7.8
            z = 12.0 + 1.6 * (11.5 - y) / 23.3 + 0.62
            sh = EA.corrugated(3.9, 7.8, "lmk_galv" if False else "enva_galv_rusty", pitch=0.8, depth=0.12)
            if r > 0.9 and yi == 2:
                move(sh, rot=(-90 + ang + 55, 0, rnd.uniform(-10, 10)), loc=(x, y - 1.0, z - 3.2))
            else:
                move(sh, rot=(-90 + ang, 0, 0), loc=(x, y, z))
            sheets.append(sh)
    p.append(merge(sheets, "sheets"))
    p.append(box((32, 0.6, 1.4), loc=(0, -11.7, 13.3), color="lmk_truss"))
    p.append(box((32, 0.8, 0.6), loc=(0, 11.6, 12.2), color="lmk_truss"))
    lamps = []
    for x in (-12, -4, 4, 12):
        lamps.append(box((1.6, 0.8, 1.0), loc=(x, -11.2, 12.0), rot=(30, 0, 0), color="lmk_truss"))
        lamps.append(box((1.3, 0.1, 0.7), loc=(x, -11.6, 11.8), rot=(30, 0, 0), color="glass_dark"))
    p.append(merge(lamps, "gantry_lamps"))
    for x in (-9, 6):
        p.append(tube([(x, -6, 12.6), (x + 0.6, -6.3, 9.0), (x + 0.2, -6.5, 6.5)], 0.06, color="rubber", segs=5, smooth=2))
    finish(p, "Babel_Drowned_Stadium_Roof", W, Dp, H,
           "Cantilevered stand roof: three steel trusses on back columns (at y=+11), purlins, rusted corrugated sheets with "
           "gaps and one sheet hanging, a dead floodlight gantry along the front edge. Place on top of Stadium_Stand's back "
           "wall (roof module y=+11 over stand y=+15, z=24); overhangs the upper tiers.")


def stadium_floodlight_mast():
    W, Dp, H = 8, 8, 40
    p = [box((4.0, 4.0, 1.6), loc=(0, 0, 0.8), color=COND)]
    p.append(cyl(1.0, 32.0, loc=(0, 0, 17.6), r_top=0.55, color="lmk_truss", segs=16))
    p.append(cyl(1.25, 0.6, loc=(0, 0, 1.9), color="lmk_truss", segs=16))
    lad = [box((0.08, 0.08, 30), loc=(x, 1.15, 17), color="lmk_iron") for x in (-0.3, 0.3)]
    lad += [box((0.6, 0.06, 0.06), loc=(0, 1.15, 3 + i * 0.9), color="lmk_iron") for i in range(32)]
    lad += [torus(0.55, 0.04, loc=(0, 1.6, 8 + i * 2.5), rot=(0, 0, 0), arc=200, color="lmk_iron", seg=10, seg2=4) for i in range(10)]
    p.append(merge([xf([o], rot=(0, 0, 0))[0] for o in lad], "ladder"))
    p.append(cyl(2.2, 0.3, loc=(0, 0, 32.5), color="lmk_truss", segs=16))
    p += railing(4.0, 1.0, loc=(0, -2.1, 32.6), spacing=0.8)
    head = [box((7.2, 0.4, 0.4), loc=(0, 0, z), color="lmk_truss") for z in (0.0, 2.2, 4.4)]
    head += [box((0.4, 0.4, 4.8), loc=(x, 0, 2.2), color="lmk_truss") for x in (-3.4, 0, 3.4)]
    rnd = random.Random(5)
    lamps = []
    for row in range(2):
        for col in range(4):
            if rnd.random() < 0.18:
                continue
            x = -2.55 + col * 1.7
            z = 1.1 + row * 2.2
            lamps.append(cyl(0.7, 0.9, loc=(x, -0.6, z), rot=(90, 0, 0), color="lmk_truss", segs=12))
            lamps.append(cyl(0.6, 0.1, loc=(x, -1.1, z), rot=(90, 0, 0), color="glass_dark", segs=12))
    head.append(merge(lamps, "lamps"))
    xf(head, rot=(-20, 0, 0), loc=(0, 0.4, 33.6))
    p += head
    p.append(tube([(1.0, -0.2, 34.0), (1.6, -0.9, 31.5), (1.4, -1.5, 30.2)], 0.08, color="rubber", segs=5, smooth=2))
    waterline(p, WLS - 6.4)
    finish(p, "Babel_Drowned_Stadium_Floodlight_Mast", W, Dp, H,
           "Tapered steel floodlight mast (40 tall) with caged ladder, service ring at z=32.5 and a tilted head of eight dead "
           "lamps aimed toward -Y (the pitch). Concrete foot with a low waterline; stand it on a stand corner or in the water.")


# =====================================================================================================
# RUINED MALL ATRIUM (Alexander)
# =====================================================================================================
WLM = 3.0


def _storefront(z, seed, shutters=(0.6, 0.2)):
    rnd = random.Random(seed)
    out = []
    for ui, (x0, x1) in enumerate(((-12.0, 0.0), (0.0, 12.0))):
        cx = (x0 + x1) / 2
        out.append(box((12.0, 0.5, 2.2), loc=(cx, 0.6, z + 10.0), color="lmk_signboard"))         # blank fascia
        out.append(box((9.0, 0.15, 1.2), loc=(cx, 0.3, z + 10.0), color="lmk_shopfront"))         # where letters were
        fr = []
        for k in range(6):
            fx = x0 + 0.2 + k * (11.6 / 5)
            fr.append(box((0.22, 0.3, 8.6), loc=(fx, 1.0, z + 4.4), color="lmk_shopfront"))
        fr.append(box((12, 0.3, 0.25), loc=(cx, 1.0, z + 8.6), color="lmk_shopfront"))
        fr.append(box((12, 0.3, 0.25), loc=(cx, 1.0, z + 0.2), color="lmk_shopfront"))
        out.append(merge(fr, "frames", nobevel=True))
        panes = []
        for k in range(5):
            if rnd.random() < 0.6 or k == 2:
                continue
            fx = x0 + 0.2 + (k + 0.5) * (11.6 / 5)
            panes.append(box((2.1, 0.06, 8.2), loc=(fx, 1.0, z + 4.4), color="lmk_glass"))
        if panes:
            out.append(merge(panes, "panes"))
        sh = shutters[ui]
        if sh > 0:
            c = EA.corrugated(11.4, 8.4 * sh, "enva_galv_rusty", pitch=0.35, depth=0.08)
            move(c, loc=(cx, 0.8, z + 8.5 - 8.4 * sh / 2))
            out.append(c)
            out.append(box((11.8, 0.9, 0.8), loc=(cx, 0.9, z + 9.0), color="lmk_shopfront"))
        # shop interior bits
        out.append(box((3.0, 1.2, 1.8), loc=(cx - 2.0, 5.0, z + 0.9), color="lmk_wood_dk"))
        shelf = [box((0.15, 1.2, 6.0), loc=(x1 - 0.8, 3.5 + d, z + 3.0), color="lmk_shopfront") for d in (-1.8, 1.8)]
        shelf += [box((0.3, 3.8, 0.12), loc=(x1 - 0.8, 3.5, z + 1 + j * 1.6), color="lmk_shopfront") for j in range(4)]
        out.append(merge(shelf, "shelf"))
    out.append(box((0.4, 6.8, 12.0 if z < 1 else 12.0), loc=(0, 4.6, z + 6.0), color="lmk_plaster"))
    return out


def mall_atrium_gallery():
    W, Dp, H = 24, 16, 26
    p = []
    p.append(box((24, 16, 0.6), loc=(0, 0, 0.3), color=COND))
    p += flagstones(24, 16, 2.0, "lmk_tile_white", z=0.75, seed=3, missing=0.05, color2="lmk_tile_dark", thick=0.15)
    mez = box((24, 16, 0.8), loc=(0, 0, 12.8), color=CON)
    boolean(mez, [cutter_xy(jag([(-9.0, -8.5), (-4.0, -8.5), (-4.6, -5.5), (-8.2, -5.0)], 0.4, seed=4), 11, 14)])
    p.append(mez)
    p += flagstones(24, 15.0, 2.0, "lmk_tile_white", z=13.35, seed=4, missing=0.08, thick=0.15)
    p.append(box((24, 0.6, 1.6), loc=(0, -7.7, 12.0), color="lmk_plaster"))                  # fascia under the walkway edge
    p.append(box((24, 16, 0.8), loc=(0, 0, 25.6), color=CON))
    p.append(box((24, 0.6, 1.6), loc=(0, -7.7, 24.8), color="lmk_plaster"))
    p.append(box((24, 0.6, 25.2), loc=(0, 7.7, 13.0), color="lmk_plaster"))
    for x in (-6, 6):
        p.append(cyl(0.75, 24.6, loc=(x, -5.5, 13.2), color="lmk_tile_white", segs=16))
    p += _storefront(0.75, seed=3, shutters=(0.45, 0.0))
    p += _storefront(13.35, seed=4, shutters=(0.0, 0.75))
    bal = []
    for k in range(13):
        x = -12 + k * 2.0
        bal.append(nob(box((0.12, 0.12, 3.4), loc=(x, -7.6, 14.95), color="lmk_shopfront")))
    p.append(merge(bal, "posts"))
    rnd = random.Random(6)
    gl = [box((1.86, 0.06, 2.8), loc=(-11 + k * 2.0, -7.6, 14.8), color="lmk_glass") for k in range(12) if rnd.random() > 0.45 and not -9.2 < -11 + k * 2 < -4]
    p.append(merge(gl, "glass_bal"))
    p.append(tube([(-12, -7.6, 16.7), (-9.6, -7.6, 16.7)], 0.09, color="steel_light", segs=6))
    p.append(tube([(-3.8, -7.6, 16.7), (12, -7.6, 16.7)], 0.09, color="steel_light", segs=6))
    p.append(tube([(-9.6, -7.6, 16.7), (-8.9, -8.0, 14.2), (-8.6, -8.0, 12.5)], 0.09, color="steel_light", segs=6, smooth=2))
    p.append(box((3.0, 2.0, 2.2), loc=(8.0, -4.0, 14.45), color="lmk_concrete"))           # planter + dead tree
    p.append(tube([(8.0, -4.0, 15.4), (8.3, -4.2, 18.0), (7.5, -4.4, 20.0), (7.0, -4.0, 21.0)], [0.25, 0.18, 0.1, 0.04], color="bark_dark", segs=6, smooth=2))
    p.append(tube([(8.2, -4.1, 17.6), (9.4, -3.6, 19.2)], [0.1, 0.03], color="bark_dark", segs=5))
    p += [EA.ash_drift((-3.0, -2.0, 13.4), (4.0, 2.6, 0.5), seed=3, color="lmk_ash")]
    p += [EA.ash_drift((5.0, 3.6, 25.0 - 11.6), (2.4, 1.8, 0.3), seed=5, color="lmk_ash")]
    p += rubble(-6.6, -6.4, 0.75, 1.4, 5, CON, seed=8)
    waterline(p, WLM, band=0.9)
    finish(p, "Babel_Ruined_Mall_Atrium_Gallery", W, Dp, H,
           "Two-storey mall bay facing the atrium void at -Y: shopfronts (blank fascias, rolled shutters, broken glazing, "
           "gutted shop interiors 6 deep) on both levels, walkway slab at z=13.35 with a glass balustrade (a chunk of the edge "
           "has fallen), tiled columns, roof slab at z=26. Ground floor flooded to z=3. Repeat along X; face two runs across a "
           "24-wide atrium with Atrium_Skylight on top. The Gordian_Cable_Knot pillar stands in the atrium.", enterable=True)


def mall_atrium_escalator():
    W, Dp, H = 8, 28, 13.5
    p = []
    zt = 13.35
    for xi, x in enumerate((-2.0, 2.0)):
        prof = [(-14, 0.0), (-14, 1.2), (-10.5, 1.2), (10.5, zt), (14, zt), (14, zt - 1.6), (10.0, zt - 1.6), (-10.0, 0.0)]
        for sx in (-1, 1):
            sk = extrude_x(prof, 0.3, "lmk_shopfront", x=x + sx * 1.75)
            p.append(sk)
            hr = [(-13.2, 3.2), (-10.5, 3.2), (10.5, zt + 3.0), (13.2, zt + 3.0)]
            p.append(tube([(x + sx * 1.75, yy, zz) for (yy, zz) in hr], 0.12, color="rubber", segs=6))
            gl = extrude_x([(-13.2, 1.3), (-10.5, 1.3), (10.5, zt + 0.1), (13.2, zt + 0.1), (13.2, zt + 2.9), (10.5, zt + 2.9),
                            (-10.5, 3.1), (-13.2, 3.1)], 0.06, "lmk_glass", x=x + sx * 1.75)
            if xi == 1 and sx == 1:
                boolean(gl, [cutter_xz(jag([(-3, 4), (5, 4), (5, 12), (-3, 12)], 0.5, seed=2), y=0, depth=1, loc=(0, 0, 0))]
                        if False else [box((2, 9, 8), loc=(x + 1.75, 0, 8))])
            p.append(gl)
        body = extrude_x([(-14, 0.0), (-14, 1.0), (-10.5, 1.0), (10.5, zt - 0.2), (14, zt - 0.2), (14, zt - 1.6), (10.0, zt - 1.6), (-10.0, 0.0)],
                         3.2, "lmk_truss", x=x)
        if xi == 0:
            boolean(body, [box((3.6, 7.0, 3.0), loc=(x, 1.0, 7.7), rot=(-28.9, 0, 0))])
        p.append(body)
        rnd = random.Random(xi + 3)
        st = []
        n = 19
        for i in range(n):
            t = (i + 0.5) / n
            y = -10.5 + 21.0 * t
            z = 1.2 + (zt - 1.2) * t
            if xi == 0 and 6 <= i <= 10:
                continue
            if rnd.random() < 0.08:
                continue
            st.append(box((3.0, 1.0, 0.25), loc=(x, y, z + 0.1), color="steel"))
            for k in range(6):
                st.append(nob(box((0.06, 1.0, 0.08), loc=(x - 1.25 + k * 0.5, y, z + 0.26), color="steel_dark")))
        p.append(merge(st, "steps"))
        p.append(box((3.2, 2.8, 0.2), loc=(x, -12.4, 1.3), color="steel"))
        p.append(box((3.2, 2.8, 0.2), loc=(x, 12.4, zt + 0.1), color="steel"))
    for i, y in enumerate((-3.0, 3.0)):
        tz = 1.2 + (zt - 1.2) * (y + 10.5) / 21.0
        p.append(box((3.0, 0.8, 0.2), loc=(-2.0, y, tz - 2.0), rot=(rnd.uniform(-30, 30), 0, 15), color="steel"))
    waterline(p, WLM, band=0.9)
    finish(p, "Babel_Ruined_Mall_Atrium_Escalator", W, Dp, 16.5,
           "Twin escalators rising 13.35 along +Y (ground floor to the Atrium_Gallery walkway level): side skirts, broken glass "
           "balustrades, rubber handrails, ribbed steps; the left one has lost its middle steps exposing the truss. Bottom landing "
           "at y=-14, top landing at y=+14 (z=13.35).")


def mall_atrium_skylight():
    W, Dp, H = 24, 32, 8
    p = []
    span, rise = 23.2, 7.0
    for sx in (-1, 1):
        p.append(box((0.8, 32, 0.8), loc=(sx * 11.6, 0, 0.4), color="lmk_truss"))
    arc = arch_pts(span, rise / 0.4 + 1e-3, "segmental", 14)[2:]
    zs = arc[0][1]
    arc = [(x, z - zs + 0.8) for (x, z) in arc]
    ribs = []
    for j in range(9):
        y = -16 + j * 4.0
        y = max(-15.75, min(15.75, y))
        ribs.append(tube([(x, y, z) for (x, z) in arc], 0.22, color="lmk_truss", segs=6, flat=0.6))
    p.append(merge(ribs, "ribs", nobevel=True))
    pur = [tube([(x, -16, z), (x, 16, z)], 0.12, color="lmk_truss", segs=5) for (x, z) in arc[1:-1:2]]
    p.append(merge(pur, "purlins"))
    rnd = random.Random(8)
    panes, hang = [], []
    for j in range(8):
        y0 = -16 + j * 4.0
        for k in range(len(arc) - 1):
            r = rnd.random()
            if r < 0.55:
                continue
            (x1, z1), (x2, z2) = arc[k], arc[k + 1]
            b = beam((x1, y0 + 2.0, z1 + 0.15), (x2, y0 + 2.0, z2 + 0.15), 3.8, 0.05, color="lmk_glass")
            if r > 0.94:
                move(b, loc=(-(x1 + x2) / 2, -(y0 + 2.0), -(z1 + z2) / 2))
                move(b, rot=(35, 0, 0), loc=((x1 + x2) / 2, y0 + 2.0, max(2.2, (z1 + z2) / 2 - 1.2)))
            panes.append(b)
    p.append(merge(panes, "panes"))
    p.append(tube([(4.0, -2.0, 7.5), (4.4, -2.3, 4.0), (4.1, -2.0, 1.5)], 0.05, color="rubber", segs=4, smooth=2))
    finish(p, "Babel_Ruined_Mall_Atrium_Skylight", W, Dp, H,
           "Barrel skylight over the 24-wide atrium: nine segmental steel ribs every 4 studs, purlins, most glass gone, a few "
           "panes hanging. Edge beams at x=+-11.6 rest on the roof slabs of two facing Atrium_Gallery runs (z=26). Repeat along Y.")


# =====================================================================================================
# ROOFTOP FOX SHRINE + HALL OF MIRRORS (Kitsune)
# =====================================================================================================
def _torii(w, h, loc, rot=0.0, lean=0.0):
    out = []
    for sx in (-1, 1):
        out.append(cyl(0.26, h, loc=(sx * w / 2, 0, h / 2), rot=(0, sx * -2.5, 0), color="lmk_lacquer", segs=12))
        out.append(cyl(0.34, 0.35, loc=(sx * w / 2, 0, 0.17), color="soot", segs=12))
    out.append(box((w + 0.6, 0.35, 0.35), loc=(0, 0, h * 0.78), color="lmk_lacquer"))           # nuki
    kas = slab([(-w / 2 - 1.3, 0.25), (-w / 2 - 1.0, -0.15), (w / 2 + 1.0, -0.15), (w / 2 + 1.3, 0.25), (0, 0.05)], 0.55, color="soot")
    move(kas, rot=(90, 0, 0), loc=(0, 0, h + 0.3))
    for v in kas.data.vertices:
        v.co.z += 0.05 * (abs(v.co.x) / (w / 2 + 1.3)) ** 3 * 4
    out.append(kas)
    out.append(box((w + 1.2, 0.45, 0.35), loc=(0, 0, h - 0.05), color="lmk_lacquer"))           # shimaki
    out.append(box((0.35, 0.3, 0.9), loc=(0, 0, h * 0.89), color="lmk_lacquer"))
    xf(out, rot=(lean, 0, rot), loc=loc)
    return out


def _toro(loc):
    x, y, z = loc
    out = [lathe([(0.7, 0), (0.7, 0.3), (0.25, 0.4), (0.22, 2.0), (0.55, 2.1), (0.55, 2.3)], loc=(x, y, z), color="lmk_granite", segs=8),
           box((0.9, 0.9, 0.8), loc=(x, y, z + 2.7), color="lmk_granite"),
           cone(0.95, 0.7, loc=(x, y, z + 3.45), rot=(0, 0, 45), color="lmk_granite", segs=4),
           sphere(0.16, loc=(x, y, z + 3.9), color="lmk_granite", segs=8, rings=5)]
    boolean(out[1], [box((0.5, 1.2, 0.45), loc=(x, y, z + 2.7)), box((1.2, 0.5, 0.45), loc=(x, y, z + 2.7))])
    return out


def rooftop_fox_shrine():
    W, Dp, H = 16, 16, 9
    p = [box((16, 16, 1.0), loc=(0, 0, 0.5), color=COND)]
    p.append(box((15.8, 15.8, 0.08), loc=(0, 0, 1.04), color="asphalt"))
    for (L, x, y, rz, gaps) in ((16, 0, -7.7, 0, ((-2, 2),)), (16, 0, 7.7, 0, ()), (15, -7.7, 0, 90, ()), (15, 7.7, 0, 90, ((3, 6),))):
        segs = [(-L / 2, L / 2)]
        for (a, b) in gaps:
            segs = [(segs[0][0], a), (b, segs[0][1])]
        for (a, b) in segs:
            o = box((b - a, 0.6, 1.4), loc=((a + b) / 2, 0, 1.7), color=CON)
            c = box((b - a + 0.1, 0.8, 0.15), loc=((a + b) / 2, 0, 2.45), color=COND)
            xf([o, c], rot=(0, 0, rz), loc=(x, y, 0))
            p += [o, c]
    p.append(box((7.0, 10.0, 0.3), loc=(0, 1.5, 1.2), color="lmk_gravel"))
    p.append(box((7.4, 10.4, 0.25), loc=(0, 1.5, 1.1), color="lmk_granite"))
    stones = [nob(cyl(0.6 + 0.1 * (i % 2), 0.18, loc=(0.2 * (-1) ** i, -6.6 + i * 1.6, 1.15), color="lmk_granite", segs=8)) for i in range(4)]
    p.append(merge(stones, "stepping"))
    p += _torii(3.4, 4.4, (0, -3.2, 1.35))
    p += _torii(2.6, 3.6, (0, -0.8, 1.35), lean=-1.5)
    rope = tube(catenary((-1.6, -3.2, 4.6), (1.6, -3.2, 4.6), 0.35, 10), 0.11, color="lmk_thatch", segs=6)
    p.append(rope)
    shide = []
    for x in (-0.9, 0.0, 0.9):
        zz = 4.3
        for k in range(3):
            shide.append(nob(box((0.25, 0.03, 0.42), loc=(x + (0.12 if k % 2 else -0.12), -3.2, zz - k * 0.38), color="paper")))
    p.append(merge(shide, "shide"))
    p += _toro((-2.4, 3.0, 1.35)) + _toro((2.4, 3.0, 1.35))
    p.append(box((2.6, 2.2, 0.4), loc=(0, 4.8, 1.55), color="lmk_granite"))
    for (x, y) in ((-5.8, -5.8), (5.6, 5.4), (-5.6, 5.8)):
        p.append(lathe([(0.6, 0), (0.75, 1.0), (0.8, 1.1), (0.7, 1.1)], loc=(x, y, 1.05), color="lmk_terracotta" if False else "lmk_roof_tile", segs=12))
        for k in range(4):
            a = TAU * k / 4 + x
            p.append(tube([(x, y, 2.0), (x + math.cos(a) * 0.4, y + math.sin(a) * 0.4, 2.8 + k * 0.2), (x + math.cos(a) * 0.9, y + math.sin(a) * 0.9, 3.0 + k * 0.1)],
                          [0.05, 0.03, 0.01], color="leaf_dead", segs=4, smooth=2))
    p.append(cyl(0.35, 3.0, loc=(6.4, -6.2, 2.5), color="lmk_truss", segs=10))
    p.append(cone(0.6, 0.5, loc=(6.4, -6.2, 4.2), color="lmk_truss", segs=10))
    p += [EA.ash_drift((-6.0, 2.0, 1.05), (1.6, 2.6, 0.35), seed=2, color="lmk_ash"), EA.ash_drift((4.6, -6.4, 1.05), (2.2, 1.0, 0.3), seed=4, color="lmk_ash")]
    finish(p, "Babel_Rooftop_Fox_Shrine", W, Dp, H,
           "Rooftop corner of an Old Babel tower turned into a tiny fox shrine: roof slab (top z=1.05) with parapets (gap at -Y "
           "for the approach), raked gravel bed, stepping stones, two faded vermilion torii with a sacred rope and paper streamers, "
           "two stone lanterns, dead potted plants, vent stack. Put Missions/Fable/The_Kitsune/Fox_Shrine (with its empty offering "
           "plate) on the granite pad at (0, 4.8, 1.75). Drop onto any flat tower roof.")


def hall_of_mirrors_bay():
    W, Dp, H = 16, 16, 15
    p = [box((16, 16, 0.6), loc=(0, 0, 0.3), color=STD)]
    p += flagstones(14.4, 16, 1.6, "lmk_parquet", z=0.75, seed=5, missing=0.03, thick=0.15)
    mirrors, frames, cracks = [], [], []
    for s in (-1, 1):
        wl = wall(16, 10.4, 1.2, "lmk_plaster", x=0, y=0)
        cuts = [cutter_xz(arch_pts(4.6, 8.8, "round"), y=s * 0.6, depth=0.9, loc=(yy, 0, 0.9)) for yy in (-4.0, 4.0)]
        boolean(wl, cuts)
        parts = [wl]
        for k, yy in enumerate((-4.0, 4.0)):
            ol = [(yy + px, 0.9 + pz) for (px, pz) in arch_pts(4.4, 8.6, "round", 12)]
            mi = slab(ol, 0.08, color="lmk_mirror")
            move(mi, rot=(90, 0, 0), loc=(0, s * 0.22, 0))
            parts.append(mi)
            parts.append(frame_outline(ol[2:] + [ol[0], ol[1], ol[2]], s * 0.62, 0.16, "lmk_gilt"))
            if (k + (s > 0)) % 2 == 0:
                cw = crack_web((rnd_x := 0.4, 2.0), 4.0, 7.0, color="enva_crack", rays=9, rings=3, seed=k + s, thick=0.03)
                xf(cw, loc=(yy, s * 0.3, 4.6))
                parts += cw
        for yy in (-8.0 + 0.5, 0.0, 8.0 - 0.5):
            parts.append(box((1.0, 0.5, 10.2), loc=(yy, s * 0.8, 5.2), color="lmk_plaster"))
            parts.append(box((1.3, 0.7, 0.6), loc=(yy, s * 0.85, 9.9), color="lmk_gilt"))
        parts.append(box((16, 0.9, 0.5), loc=(0, s * 0.65, 10.3), color="lmk_gilt"))
        parts.append(box((16, 0.7, 0.9), loc=(0, s * 0.6, 0.6 + 0.45 + 0.3), color="lmk_wood_dk"))
        xf(parts, rot=(0, 0, 90), loc=(s * 7.4, 0, 0))
        p += parts
    vt = vault(14.8, 16, 0.6, "lmk_plaster", kind="segmental", rise=3.6, z0=10.4)
    p.append(vt)
    for s in (-1, 1):
        p.append(box((1.4, 16, 1.0), loc=(s * 7.4, 0, 10.9), color="lmk_plaster"))
    p += chandelier(0, 0, 13.8, R=2.4, arms=8, seed=3)
    p += [EA.ash_drift((3.0, -4.0, 0.8), (2.2, 1.6, 0.3), seed=6, color="dust"), EA.ash_drift((-4.4, 5.0, 0.8), (1.6, 2.6, 0.3), seed=8, color="dust")]
    sh = [nob(slab([(0, 0), (0.6, 0.1), (0.3, 0.7)], 0.04, loc=(-5.6 + i * 0.4, -3.0 + (i % 3) * 0.5, 0.82), rot=(0, 0, i * 47), color="lmk_mirror")) for i in range(9)]
    p.append(merge(sh, "shards"))
    finish(p, "Babel_Hall_of_Mirrors_Bay", W, Dp, H,
           "One bay of the Old Babel hall of mirrors: parquet floor (z=0.9), four tall arched mirrors in gilt frames (two cracked) "
           "between pilasters, gilt cornice, low plaster vault, a dead crystal chandelier. Open at both Y ends: repeat every 16 "
           "along Y for the procession's hall; Missions/Fable/The_Kitsune/Hall_Mirror pieces can stand in front of the walls.",
           enterable=True)


BUILDERS = [
    ("cathedral_west_front", cathedral_west_front),
    ("cathedral_nave_bay", cathedral_nave_bay),
    ("cathedral_nave_vault", cathedral_nave_vault),
    ("cathedral_nave_vault_collapsed", cathedral_nave_vault_collapsed),
    ("cathedral_apse", cathedral_apse),
    ("bell_tower_base", bell_tower_base),
    ("bell_tower_belfry", bell_tower_belfry),
    ("bell_tower_spire", bell_tower_spire),
    ("plaza_paving", plaza_paving),
    ("plaza_rampart_wall", plaza_rampart_wall),
    ("plaza_corner_tower", plaza_corner_tower),
    ("stadium_stand", stadium_stand),
    ("stadium_stand_corner", stadium_stand_corner),
    ("stadium_roof", stadium_roof),
    ("stadium_floodlight_mast", stadium_floodlight_mast),
    ("mall_atrium_gallery", mall_atrium_gallery),
    ("mall_atrium_escalator", mall_atrium_escalator),
    ("mall_atrium_skylight", mall_atrium_skylight),
    ("rooftop_fox_shrine", rooftop_fox_shrine),
    ("hall_of_mirrors_bay", hall_of_mirrors_bay),
]

K.run_batch(BUILDERS)
