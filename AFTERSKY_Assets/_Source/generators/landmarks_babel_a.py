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
    ribs = [rib(span, hv, "pointed", 0.8, STL, y=7.4, z0=0.0)]
    inner = arch_pts(span, hv, "pointed", 16)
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
    p += moss_on([roof[0], roof[1]], thresh=0.55, thick=0.06, seed=3, ragged=0.5)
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
]

K.run_batch(BUILDERS)
