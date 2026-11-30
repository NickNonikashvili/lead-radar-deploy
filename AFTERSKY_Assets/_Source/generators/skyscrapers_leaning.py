"""AFTERSKY - Environment/Skyscrapers: "The Leaning Tower" (Galileo secret mission, Old Babel).
A round gallery tower (a quiet nod to Pisa: a colonnade and arcade ring on every storey) that leans 15 degrees toward
+Y. It is split into 26-stud segments that stack ALONG the lean. The outside is climbable: gallery ledges every
13 studs, columns, arches, a caged maintenance ladder and scaffolding on the up-slope (-Y) face. The top carries a
level steel observation deck with the telescope mounts and a drop plank over the leaning side.
Pivot of every segment = the tower axis at the segment's bottom (rest pose), so segments stack by a fixed offset.
Run: xvfb-run -a blender -b --factory-startup --python _Source/generators/skyscrapers_leaning.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skyscrapers_lib import *

TILT = 15.0
SEG = 26.0
R_IN, R_COL, R_OUT = 11.0, 13.6, 14.9
NB = 24
DY, DZ = SEG * math.sin(math.radians(TILT)), SEG * math.cos(math.radians(TILT))
STACK = ("Lean 15 deg toward +Y. Pivot = tower axis at the bottom of the segment. Stack: place the next segment's pivot at "
         "this pivot + (0, %.3f, %.3f) studs (26 studs up the leaning axis), same orientation." % (DY, DZ))
RB = "Anchored. Hero climbing tower: galleries, columns, arches, ladder rungs and scaffold are all climbable surfaces."

D("sky_lt_stone", "sky_wall", "b3a993", style="ashlar", streak=0.6, moss=0.35)
D("sky_lt_marble", "sky_wall", "c2bba8", streak=0.55, blot=0.4)


def in_range(a, lo, hi):
    a = (a - lo) % 360.0
    return a <= (hi - lo) % 360.0


def lt_storey(p, z0, seed=0, breach=None, ladder=True, parapet_gap=0.15, level=0.3, base=False):
    """One storey of the round gallery tower (upright, rest pose). breach = (a0, a1) degrees of blown-out wall."""
    rnd = random.Random(seed)
    sts = pane_states(NB, level, rnd)
    for k in range(NB):
        th = 360.0 * k / NB - 90.0
        gone = breach is not None and in_range(th + 7.5, breach[0], breach[1])
        edge = breach is not None and (in_range(th, breach[0] - 15, breach[0]) or in_range(th, breach[1], breach[1] + 15))
        if not base and not gone:
            p.append(ring_sector(R_IN - 0.5, R_OUT, z0, z0 + 1.0, th, th + 15, "sky_lt_marble", segs=1, name="gallery"))
        elif not base and gone and rnd.random() < 0.5:
            s = ring_sector(R_IN - 0.5, R_IN + 1.6, z0, z0 + 1.0, th, th + 15, "sky_lt_marble", segs=1, name="gallery")
            p.append(s)
            p.append(EA.rebar((math.cos(math.radians(th + 7)) * (R_IN + 1.6), math.sin(math.radians(th + 7)) * (R_IN + 1.6), z0 + 0.5),
                              (math.cos(math.radians(th + 7)), math.sin(math.radians(th + 7)), -0.4), rnd.uniform(0.8, 1.8), seed=seed + k,
                              color="sky_rebar"))
        # inner wall: pier at the column line, spandrel + glass + lintel between
        rw0 = R_IN - 0.4 if not base else R_COL - 1.0
        rw1 = R_IN + 0.4 if not base else R_COL - 0.2
        if not gone:
            p.append(ring_sector(rw0, rw1, z0 + 1.0, z0 + ST, th - 2.0, th + 2.0, "sky_lt_stone", segs=1, name="pier"))
            if base and abs(((th + 7.5 + 90) + 180) % 360 - 180) < 8:
                p.append(ring_sector(rw0, rw1, z0 + 9.5, z0 + ST, th + 2, th + 13, "sky_lt_stone", segs=2, name="lintel"))
                p.append(ring_sector(rw0 + 0.3, rw0 + 0.5, z0 + 1, z0 + 9.5, th + 2, th + 13, "soot", segs=2, name="door"))
            else:
                p.append(ring_sector(rw0 + 0.1, rw1 - 0.1, z0 + 1.0, z0 + 2.6, th + 2, th + 13, "sky_lt_stone", segs=2, name="spandrel"))
                p.append(ring_sector(rw0 + 0.1, rw1 - 0.1, z0 + 10.8, z0 + ST, th + 2, th + 13, "sky_lt_stone", segs=2, name="lintel"))
                a, b = math.radians(th + 2), math.radians(th + 13)
                r = (rw0 + rw1) / 2
                P = [(math.cos(a) * r, math.sin(a) * r, z0 + 2.6), (math.cos(b) * r, math.sin(b) * r, z0 + 2.6),
                     (math.cos(b) * r, math.sin(b) * r, z0 + 10.8), (math.cos(a) * r, math.sin(a) * r, z0 + 10.8)]
                st = "gone" if edge else sts[k]
                if base:
                    p.append(quad_panel(*P, 0.3, "sky_lt_marble"))           # blind arcade panel
                elif st in ("ok", "crack"):
                    p.append(quad_panel(*P, 0.08, "sky_glass_grime" if k % 3 else "sky_glass"))
                elif st == "shard":
                    m = Vector(P[0]).lerp(Vector(P[1]), 0.5)
                    p.append(quad_panel(P[0], P[1], tuple(m + Vector((0, 0, rnd.uniform(1.5, 4)))), tuple(m + Vector((0, 0, 1.0))), 0.08, "sky_glass_grime"))
        # colonnade + arcade
        if not gone or rnd.random() < 0.25:
            c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
            hcol = 9.2 if not gone else rnd.uniform(2, 6)
            p.append(nob(cyl(0.48, hcol, loc=(c * R_COL, s * R_COL, z0 + 1.4 + hcol / 2), color="sky_lt_marble", segs=8, r_top=0.42)))
            p.append(bx((1.2, 1.2, 0.45), loc=(c * R_COL, s * R_COL, z0 + 1.2), rot=(0, 0, th), color="sky_lt_stone", b=0))
            if not gone:
                p.append(bx((1.35, 1.35, 0.5), loc=(c * R_COL, s * R_COL, z0 + 10.85), rot=(0, 0, th), color="sky_lt_stone", b=0))
        if not gone:
            ta = th + 7.5
            arch = nob(torus(R_COL * math.sin(math.radians(7.5)) - 0.1, 0.3, color="sky_lt_marble", seg=8, seg2=4, arc=180))
            K.move(arch, rot=(90, 0, 0))
            K.move(arch, rot=(0, 0, ta + 90), loc=(math.cos(math.radians(ta)) * R_COL, math.sin(math.radians(ta)) * R_COL, z0 + 11.1))
            p.append(arch)
            p.append(ring_sector(R_COL - 0.7, R_COL + 0.7, z0 + 12.0, z0 + ST, th, th + 15, "sky_lt_stone", segs=1, name="cornice"))
            if not base and rnd.random() > parapet_gap:
                p.append(ring_sector(R_OUT - 0.5, R_OUT, z0 + 1.0, z0 + 2.2, th, th + 15, "sky_lt_stone", segs=1, name="parapet"))
    if ladder:
        lt_ladder(p, z0, z0 + ST, seed=seed)


def lt_ladder(p, z0, z1, seed=0, gap=None):
    """Caged maintenance ladder on the -Y (up-slope) face, outside the gallery edge."""
    rnd = random.Random(seed)
    y = -(R_OUT + 0.6)
    for x in (-0.7, 0.7):
        if gap:
            p.append(bx((0.15, 0.25, gap[0] - z0), loc=(x, y, (z0 + gap[0]) / 2), color="sky_rail", b=0))
            p.append(bx((0.15, 0.25, z1 - gap[1]), loc=(x, y, (gap[1] + z1) / 2), color="sky_rail", b=0))
            bent = bx((0.15, 0.25, 2.5), loc=(0, 0, 1.25), color="sky_rail", b=0)
            K.move(bent, rot=(rnd.uniform(25, 50), 0, 0), loc=(x, y, gap[0]))
            p.append(bent)
        else:
            p.append(bx((0.15, 0.25, z1 - z0), loc=(x, y, (z0 + z1) / 2), color="sky_rail", b=0))
    for i in range(int(z1 - z0)):
        z = z0 + 0.5 + i
        if gap and gap[0] < z < gap[1]:
            continue
        p.append(nob(cyl(0.06, 1.4, loc=(0, y, z), rot=(0, 90, 0), color="sky_rail", segs=5)))
    for i in range(int((z1 - z0) / 2.6)):
        z = z0 + 1.5 + i * 2.6
        if gap and gap[0] - 1 < z < gap[1] + 1:
            continue
        hoop = nob(torus(1.1, 0.06, color="sky_rail", seg=10, seg2=4, arc=200))
        K.move(hoop, rot=(0, 0, 170), loc=(0, y, z))
        p.append(hoop)
    for z in (z0 + 0.5,):
        p.append(bx((0.2, 1.0, 0.2), loc=(-0.7, y + 0.5, z), color="sky_rail", b=0))
        p.append(bx((0.2, 1.0, 0.2), loc=(0.7, y + 0.5, z), color="sky_rail", b=0))


def lt_core(p, z0, z1, seed=0):
    """Floor discs and the spiral stair inside the tower (lets players climb up inside too)."""
    p.append(nob(cyl(R_IN - 0.3, 1.0, loc=(0, 0, z0 + 0.5), color="sky_slab", segs=24)))
    p.append(nob(cyl(1.6, z1 - z0, loc=(0, 0, (z0 + z1) / 2), color="sky_lt_stone", segs=12)))
    n = int((z1 - z0) / 0.62)
    for i in range(n):
        a = 17.0 * i + seed * 13
        t = bx((6.6, 1.7, 0.35), loc=(4.9, 0, 0), color="sky_lt_marble", b=0)
        K.move(t, rot=(0, 0, a), loc=(0, 0, z0 + 1.2 + i * 0.62))
        p.append(t)


def tilt(p):
    xf(p, rot=(-TILT, 0, 0))
    return p


def lt_ex(p, name, notes):
    tilt(p)
    return ex(p, name, notes + " " + STACK, roblox=RB, origin=(0, 0, 0))


def lt_base():
    rnd = random.Random(700)
    p = []
    for k, (r, h) in enumerate(((18.5, 1.6), (17.0, 3.0), (15.6, 4.2))):        # stepped stylobate (sinks in on +Y)
        p.append(nob(cyl(r, h + 4, loc=(0, 0, (h - 4) / 2), color="sky_lt_stone", segs=32)))
    lt_storey(p, 0.0, seed=701, base=True, ladder=False)
    p.append(nob(cyl(R_COL - 0.8, 1.0, loc=(0, 0, 4.7), color="sky_slab", segs=24)))
    lt_storey(p, ST, seed=702, level=0.35)
    lt_ladder(p, 4.2, ST, seed=703)
    lt_core(p, ST, SEG, seed=704)
    p.append(nob(cyl(1.6, ST - 4, loc=(0, 0, 4.2 + (ST - 4.2) / 2), color="sky_lt_stone", segs=12)))
    p += rubble_pile(-5, -6, 5.2, 3, 5, seed=705, colors=("sky_lt_marble", "sky_rubble"))
    tilt(p)
    # heaved ground on the lifted (-Y) side: pavement slabs, earth mound, cracked plinth chunks
    for i in range(16):
        a = rnd.uniform(-170, -10)
        r = rnd.uniform(19, 28)
        sl = bx((rnd.uniform(4, 7), rnd.uniform(3, 5), 0.7), loc=(0, 0, 0), color="sky_concrete_old", b=0)
        K.move(sl, rot=(rnd.uniform(-25, 25), rnd.uniform(-25, 25), a), loc=(math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r, rnd.uniform(0.0, 1.5)))
        p.append(sl)
    for i in range(6):
        a = math.radians(-90 + (i - 2.5) * 22)
        p.append(rock(rnd.uniform(4, 6), loc=(math.cos(a) * 18.5, math.sin(a) * 18.5, 0.0), color=rnd.choice(["dirt", "sky_rubble"]),
                      seed=710 + i, subdiv=1, jitter=0.35, scale=(1.3, 1.0, 0.5)))
    moss_on(p, [(rnd.uniform(-14, 14), rnd.uniform(-20, -14), 1.2) for _ in range(3)], seed=720, size=(4, 3, 0.3))
    ex(p, "Leaning_Tower_Base", "The Leaning Tower (Galileo mission), foundation segment: stepped stone stylobate (r 18.5) "
       "torn up out of the ground on the -Y side (tipped pavement slabs, earth mound), a blind-arcade ground storey with a "
       "dark doorway on -Y, then the first open gallery storey with the caged ladder starting at the plinth. The +Y side of "
       "the plinth sinks ~5 studs into the Terrain. " + STACK, roblox=RB, origin=(0, 0, 0))


def lt_mid_gallery():
    p = []
    lt_storey(p, 0.0, seed=730)
    lt_storey(p, ST, seed=731)
    lt_core(p, 0.0, ST, seed=732)
    lt_core(p, ST, SEG, seed=733)
    moss_on(p, [(math.cos(a) * 13.5, math.sin(a) * 13.5, 1.0) for a in (0.4, 2.2, 4.1)], seed=734, size=(3, 1.5, 0.2))
    lt_ex(p, "Leaning_Tower_Mid_Gallery", "The Leaning Tower, standard segment: two round gallery storeys (r 15), each with "
          "a marble colonnade and arcade ring around a glazed stone drum, a walkable gallery ledge with a broken parapet, "
          "the caged maintenance ladder on the up-slope -Y face and a spiral stair inside.")


def lt_mid_climb():
    rnd = random.Random(740)
    p = []
    lt_storey(p, 0.0, seed=741, ladder=False, parapet_gap=0.35)
    lt_storey(p, ST, seed=742, ladder=False, parapet_gap=0.35)
    lt_ladder(p, 0.0, SEG, seed=743, gap=(9.0, 15.5))
    lt_core(p, 0.0, ST, seed=744)
    lt_core(p, ST, SEG, seed=745)
    # scaffold clinging to the -X/-Y quarter: standards, ledgers, planks, braces
    angs = [-150, -132, -114]
    for a in angs:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.append(nob(cyl(0.15, SEG, loc=(c * 16.6, s * 16.6, SEG / 2), color="sky_rail", segs=6)))
        p.append(nob(cyl(0.15, SEG, loc=(c * 18.2, s * 18.2, SEG / 2), color="sky_rail", segs=6)))
    for zz in (3.2, 6.5, 9.75, 16.25, 19.5, 22.75):
        for rr in (16.6, 18.2):
            pts = [(math.cos(math.radians(a)) * rr, math.sin(math.radians(a)) * rr, zz) for a in angs]
            p.append(nob(tube(pts, radius=0.12, color="sky_rail", segs=5)))
        if rnd.random() < 0.7:
            for j in range(2):
                a = (angs[j] + angs[j + 1]) / 2
                if rnd.random() < 0.75:
                    pl = bx((1.6, 6.0, 0.18), loc=(0, 0, 0), color=rnd.choice(["enva_plank", "enva_plank_dark"]), b=0)
                    K.move(pl, rot=(rnd.uniform(-4, 4), rnd.uniform(-4, 4), a), loc=(math.cos(math.radians(a)) * 17.4, math.sin(math.radians(a)) * 17.4, zz + 0.2))
                    p.append(pl)
    for j in range(2):
        a0, a1 = math.radians(angs[j]), math.radians(angs[j + 1])
        p.append(nob(tube([(math.cos(a0) * 18.3, math.sin(a0) * 18.3, 0.5), (math.cos(a1) * 18.3, math.sin(a1) * 18.3, 9.5)], radius=0.1, color="sky_rail", segs=4)))
    fallen = bx((1.6, 6.0, 0.18), loc=(0, 0, 0), color="enva_plank", b=0)
    K.move(fallen, rot=(65, 10, -120), loc=(-9.5, -15.0, 12.0))
    p.append(fallen)
    # cables and vines hanging off the galleries
    for i in range(6):
        a = math.radians(rnd.uniform(-170, -10))
        p.append(drip((math.cos(a) * 15.0, math.sin(a) * 15.0, ST + 1.0), rnd.uniform(5, 12), r=rnd.uniform(0.08, 0.2),
                      color=rnd.choice(["sky_vine", "plastic_black", "sky_leaf"]), seed=750 + i))
    p += EA.chain((5, -15.2, 25.5), (9, -14.0, 14.0), sag=0.4, links=22, r=0.1, color="sky_rail")
    lt_ex(p, "Leaning_Tower_Mid_Climb", "The Leaning Tower, climbing segment: two gallery storeys with a rusted scaffold "
          "clinging to the -X/-Y quarter (standards, ledgers, loose planks, one fallen), the caged ladder broken between "
          "z 9 and 15.5 (bent rails, missing rungs: jump the gap), hanging cables, a chain and vines.")


def lt_mid_breach():
    p = []
    lt_storey(p, 0.0, seed=760, ladder=True)
    lt_storey(p, ST, seed=761, breach=(-150, -60), ladder=False, level=0.8)
    lt_ladder(p, ST, ST + 5.0, seed=762)
    lt_core(p, 0.0, ST, seed=763)
    p.append(nob(cyl(R_IN - 0.3, 1.0, loc=(0, 0, ST + 0.5), color="sky_slab", segs=24)))
    p.append(nob(cyl(1.6, ST, loc=(0, 0, ST + ST / 2), color="sky_lt_stone", segs=12)))
    p += rubble_pile(-5, -6, ST + 1.0, 4, 10, seed=764, colors=("sky_lt_marble", "sky_lt_stone"), rmax=1.3)
    p += rebar_fan((-6, -10, ST + 12.5), (-0.5, -1, -0.6), 6, seed=765)
    p.append(EA.ash_drift((3, -3, ST + 1.0), (6, 4, 0.3), seed=766, color="sky_ash"))
    for k in range(3):                                         # fallen column drums
        c = nob(cyl(0.48, 2.6, color="sky_lt_marble", segs=8))
        K.move(c, rot=(90, 0, k * 50), loc=(-6 + k * 3, -11 + k, ST + 1.5))
        p.append(c)
    lt_ex(p, "Leaning_Tower_Mid_Breach", "The Leaning Tower, breach segment: lower gallery storey intact; the upper storey "
          "blown open across the -Y face (drum wall, columns, arcade and gallery missing over ~90 deg, rebar, fallen column "
          "drums, rubble) so climbers can rest inside. The ladder stops at the breach and continues above it.")


def lt_top():
    rnd = random.Random(780)
    p = []
    lt_storey(p, 0.0, seed=781)
    lt_core(p, 0.0, ST, seed=782)
    p.append(nob(cyl(R_COL + 0.6, 1.2, loc=(0, 0, ST + 0.6), color="sky_lt_stone", segs=32)))       # roof disc
    for k in range(NB):
        th = 360.0 * k / NB
        if rnd.random() > 0.2:
            p.append(ring_sector(R_COL, R_COL + 0.6, ST + 1.2, ST + 2.4, th, th + 15, "sky_lt_stone", segs=1, name="roofpar"))
    p.append(bx((4.0, 4.0, 3.4), loc=(0, 6.0, ST + 2.9), color="sky_lt_stone", b=0.05))            # stair hatch hut
    p.append(bx((1.8, 0.2, 2.6), loc=(0, 3.9, ST + 2.5), color="soot", b=0))
    tilt(p)
    # ---- level steel observation deck built over the tilted roof (world coordinates) ----
    R = Euler((math.radians(-TILT), 0, 0))
    c = Vector((0, 0, ST + 1.2))
    c.rotate(R)
    n = Vector((0, 0, 1))
    n.rotate(R)
    zdeck = c.z + 9.0 * math.tan(math.radians(TILT)) + 1.6
    cx, cy_ = c.x, c.y - 1.0

    def roof_z(x, y):
        return c.z - ((x - c.x) * n.x + (y - c.y) * n.y) / n.z
    octo = [(cx + math.cos(math.radians(22.5 + 45 * k)) * 9.5, cy_ + math.sin(math.radians(22.5 + 45 * k)) * 9.5) for k in range(8)]
    p.append(slab(octo, 0.5, loc=(0, 0, zdeck + 0.25), color="sky_deck", name="deck"))
    for k in range(8):                                          # legs + braces down to the roof
        a = math.radians(22.5 + 45 * k)
        x, y = cx + math.cos(a) * 7.2, cy_ + math.sin(a) * 7.2
        zr = roof_z(x, y)
        p.append(bx((0.5, 0.5, zdeck - zr + 0.4), loc=(x, y, (zdeck + zr) / 2), color="sky_rail", b=0))
        p.append(bx((0.9, 0.9, 0.3), loc=(x, y, zr + 0.1), color="steel_dark", b=0))
        a2 = math.radians(22.5 + 45 * (k + 1))
        x2, y2 = cx + math.cos(a2) * 7.2, cy_ + math.sin(a2) * 7.2
        p.append(beam((x, y, zr + 0.4), (x2, y2, zdeck - 0.2), 0.2, 0.2, color="sky_rail"))
    for k in range(8):                                          # railing, gap toward the hatch (-Y) and the drop plank (+Y)
        a0, a1 = 22.5 + 45 * k, 22.5 + 45 * (k + 1)
        if k in (5, 1):
            continue
        q0 = (cx + math.cos(math.radians(a0)) * 9.3, cy_ + math.sin(math.radians(a0)) * 9.3)
        q1 = (cx + math.cos(math.radians(a1)) * 9.3, cy_ + math.sin(math.radians(a1)) * 9.3)
        for zz in (1.1, 2.2):
            p.append(beam((q0[0], q0[1], zdeck + 0.5 + zz), (q1[0], q1[1], zdeck + 0.5 + zz), 0.12, 0.12, color="sky_rail"))
        p.append(bx((0.15, 0.15, 2.3), loc=(q0[0], q0[1], zdeck + 1.65), color="sky_rail", b=0))
    # drop plank cantilevered out over the leaning side (+Y): where the two weights are dropped
    p.append(bx((2.4, 9.0, 0.35), loc=(cx, cy_ + 12.5, zdeck + 0.3), color="sky_deck", b=0.02))
    p.append(beam((cx, cy_ + 7.0, zdeck - 3.0), (cx, cy_ + 15.0, zdeck + 0.1), 0.3, 0.3, color="sky_rail"))
    for x in (-1.1, 1.1):
        p.append(bx((0.12, 8.6, 0.12), loc=(cx + x, cy_ + 12.6, zdeck + 1.6), color="sky_rail", b=0))
        p.append(bx((0.12, 0.12, 1.3), loc=(cx + x, cy_ + 16.9, zdeck + 1.0), color="sky_rail", b=0))
    # ladder from the hatch up to the deck
    hz = roof_z(cx, cy_ - 8.5)
    for x in (-0.5, 0.5):
        p.append(bx((0.12, 0.2, zdeck - hz + 0.6), loc=(cx + x, cy_ - 9.4, (zdeck + hz) / 2 + 0.3), color="sky_rail", b=0))
    for i in range(int(zdeck - hz)):
        p.append(nob(cyl(0.05, 1.0, loc=(cx, cy_ - 9.4, hz + 0.6 + i), rot=(0, 90, 0), color="sky_rail", segs=4)))
    # ---- telescope mounts: brass pier with bolt flange, fork cradle, azimuth rail, three tripod sockets ----
    zd = zdeck + 0.5
    p.append(nob(lathe([(1.7, 0.0), (1.7, 0.3), (0.9, 0.5), (0.8, 2.0), (1.3, 2.2), (1.3, 2.5), (0.0, 2.5)], loc=(cx, cy_, zd),
                       color="brass", segs=16)))
    for k in range(8):
        a = TAU * k / 8
        p.append(nob(cyl(0.11, 0.18, loc=(cx + math.cos(a) * 1.4, cy_ + math.sin(a) * 1.4, zd + 0.35), color="steel_dark", segs=6)))
    for x in (-0.9, 0.9):                                        # fork cradle arms + bearing rings
        p.append(bx((0.3, 0.6, 2.4), loc=(cx + x, cy_, zd + 3.6), color="brass", b=0.03))
        p.append(nob(torus(0.35, 0.1, loc=(cx + x * 1.05, cy_, zd + 4.6), rot=(0, 90, 0), color="brass", seg=12, seg2=4)))
    p.append(bx((2.1, 0.6, 0.3), loc=(cx, cy_, zd + 2.55), color="brass", b=0.03))
    p.append(nob(torus(4.6, 0.16, loc=(cx, cy_, zd + 0.15), color="brass", seg=40, seg2=4)))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        x, y = cx + math.cos(a) * 3.2, cy_ + math.sin(a) * 3.2
        p.append(nob(cyl(0.55, 0.3, loc=(x, y, zd + 0.15), color="brass", segs=12)))
        p.append(nob(cyl(0.22, 0.06, loc=(x, y, zd + 0.33), color="glow_amber", segs=10)))
    p.append(nob(torus(1.05, 0.05, loc=(cx, cy_, zd + 2.52), color="glow_amber", seg=24, seg2=3)))
    moss_on(p, [(cx + 5, cy_ + 3, zd), (cx - 6, cy_ - 2, zd)], seed=784, size=(2.5, 1.8, 0.15))
    ex(p, "Leaning_Tower_Top_Platform", "The Leaning Tower, top segment: last gallery storey, stone roof with a stair hatch, "
       "and a LEVEL octagonal steel observation deck (r 9.5) on braced legs above the tilted roof. Telescope assembles here: "
       "central brass pier with a bolted flange and fork cradle, azimuth rail ring (r 4.6), three tripod sockets; faint "
       "amber inlays (_Glow, Neon) mark the mount points. A drop plank cantilevers out over the leaning +Y side for the "
       "two-weights trigger; a rung ladder climbs from the hatch. " + STACK, roblox=RB, origin=(0, 0, 0))


BUILDERS = [("Leaning_Tower_Base", lt_base), ("Leaning_Tower_Mid_Gallery", lt_mid_gallery),
            ("Leaning_Tower_Mid_Climb", lt_mid_climb), ("Leaning_Tower_Mid_Breach", lt_mid_breach),
            ("Leaning_Tower_Top_Platform", lt_top)]

if __name__ == "__main__":
    prune_manifest(BUILDERS)
    K.run_batch(BUILDERS)
