"""AFTERSKY (entry file, run standalone with: xvfb-run -a blender -b --factory-startup --python <this file>)
shields (Weapons/Shields). Outer face toward -Y, origin at the hand grip on the back,
forearm strap above the grip (+Z)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalysts_shields_jewelry_common import *

CAT = CAT_SHD
SHIELD_NOTE = ("Off-hand shield. Pivot = hand grip on the back; forearm strap above it (+Z). "
               "Outer face -Y. Weld to LeftHand.")


def profile_height(front_prof, r):
    """Interpolate z of a lathe front profile [(r, z), ...] (r ascending) at radius r."""
    for (r0, z0), (r1, z1) in zip(front_prof[:-1], front_prof[1:]):
        if r0 <= r <= r1:
            t = (r - r0) / max(r1 - r0, 1e-9)
            return z0 + (z1 - z0) * t
    return front_prof[-1][1]


def face_xf(objs, yoff):
    """Local shield frame (outer face toward local +Z, 'up' = local +Y) -> world (face -Y, up +Z)."""
    for o in objs:
        move(o, rot=(90, 0, 0), loc=(0, yoff, 0))
    return objs


# ------------------------------------------------------------------------------------------
def car_door_shield():
    p = []
    rnd = random.Random(12)
    yd = lambda x, z: 0.08 * (x / 1.75) ** 2 + 0.05 * ((z + 0.4) / 1.2) ** 2
    y0 = -0.12
    # lower door: solid shell (outer skin + inner panel), convex outward
    rows = []
    n = 16
    for i in range(n + 1):
        z = 0.75 - 2.3 * i / n
        xl = -1.75 + 0.07 * ((z + 0.4) / 1.15) ** 2
        xr = 1.72
        if z < -1.38:                                    # rounded bottom corners
            d = (-1.38 - z) / 0.17
            cut = 0.17 * (1 - math.sqrt(max(0.0, 1 - d * d)))
            xl += cut
            xr -= cut
        rows.append((z, xl, xr))
    door = shaped_panel(rows, nx=20, thick=0.22, ydisp=yd, y0=y0, color="csj_door_paint", name="door")
    add_noise(door, 0.012, scale=1.2, seed=5)             # dents
    p.append(door)
    fy = lambda x, z: y0 + yd(x, z) - 0.22                 # outer face y
    # body-line crease + black rubbing strip + belt weatherstrip
    p.append(ribbon([(x, fy(x, 0.25) - 0.008, 0.25) for x in [-1.68 + 3.36 * i / 10 for i in range(11)]], w=0.05,
                    t=0.022, wdir=(0, 0, 1), color="csj_door_paint", smooth_n=0, hard=True))
    p.append(ribbon([(x, fy(x, -0.55) - 0.012, -0.55) for x in [-1.64 + 3.3 * i / 10 for i in range(11)]], w=0.12,
                    t=0.04, wdir=(0, 0, 1), color="csj_door_trim", smooth_n=0, hard=True))
    p.append(ribbon([(x, y0 + yd(x, 0.76) - 0.11, 0.765) for x in [-1.5 + 3.12 * i / 10 for i in range(11)]], w=0.2,
                    t=0.035, wdir=(0, 1, 0), color="rubber", smooth_n=0))
    # outer door handle in a recess cup + key cylinder
    hx, hz = 1.18, 0.47
    cup = slab(rrect(0.46, 0.17, 0.08, 4), 0.02, rot=(90, 0, 0), color="ash_dark", name="cup")
    move(cup, loc=(hx, fy(hx, hz) - 0.003, hz))
    p.append(cup)
    p.append(box((0.42, 0.06, 0.07), loc=(hx, fy(hx, hz) - 0.05, hz), color="csj_steel", bevel=0.025))
    for dx in (-0.18, 0.18):
        p.append(box((0.05, 0.06, 0.05), loc=(hx + dx, fy(hx, hz) - 0.02, hz), color="csj_steel", bevel=0.01))
    p.append(cyl(0.045, 0.03, loc=(1.5, fy(1.5, hz) - 0.01, hz), rot=(90, 0, 0), color="csj_steel", segs=14))
    p.append(box((0.012, 0.01, 0.05), loc=(1.5, fy(1.5, hz) - 0.026, hz), color="ash_black"))
    # window sash (empty frame, glass gone) with a seal and a few glass shards left in the channel
    frame = [(-1.48, 0.74), (-1.2, 1.25), (-0.86, 1.82), (-0.7, 2.0), (-0.5, 2.06), (1.3, 2.08), (1.52, 2.02),
             (1.62, 1.85), (1.64, 1.2), (1.64, 0.74)]
    fyy = lambda x, z: y0 + yd(x, 0.75) - 0.1
    p.append(ribbon([(x, fyy(x, z), z) for x, z in frame], w=0.17, t=0.09, wdir=(0, 1, 0), color="csj_door_paint",
                    smooth_n=3, hard=True, name="sash"))
    cxf, czf = 0.15, 1.35
    seal = [(cxf + (x - cxf) * 0.95, fyy(x, z), czf + (z - czf) * 0.93) for x, z in frame]
    p.append(ribbon(seal, w=0.09, t=0.04, wdir=(0, 1, 0), color="rubber", smooth_n=3))
    for (x, h, w, lean) in ((-0.9, 0.42, 0.34, -8), (0.1, 0.22, 0.5, 4), (1.1, 0.5, 0.42, 10)):
        pts = [(-w / 2, 0), (w / 2, 0), (w / 2 - 0.05, h * 0.45), (w * 0.12, h), (-w * 0.1, h * 0.55),
               (-w / 2 + 0.06, h * 0.75)]
        sh = slab(pts, 0.02, color="csj_clear_glass", name="shard")
        move(sh, rot=(90, lean, 0), loc=(x, fyy(x, 0.78), 0.76))
        p.append(sh)
    # side mirror on the front corner: housing sticks out sideways (-Y), glass faces the rear (+X); cracked
    mx, mz = -1.38, 0.98
    p.append(box((0.2, 0.16, 0.2), loc=(mx, y0 - 0.27, mz - 0.06), color="csj_door_trim", bevel=0.03))
    p.append(cyl_between((mx, y0 - 0.3, mz - 0.02), (mx - 0.02, y0 - 0.5, mz + 0.06), 0.05, color="csj_door_trim",
                         segs=10))
    hc = (mx - 0.03, y0 - 0.66, mz + 0.1)
    hs = loft([(-0.13, 0.08, 0.15, 2.5), (-0.1, 0.13, 0.2, 3.0), (0.0, 0.15, 0.23, 3.4), (0.09, 0.145, 0.225, 3.4),
               (0.11, 0.13, 0.21, 3.0)], n=20, color="csj_door_paint", name="mirrorhousing")
    move(hs, rot=(0, 90, 0), loc=hc)
    p.append(hs)
    mg = slab(rrect(0.22, 0.36, 0.07, 4), 0.012, rot=(0, 90, 0), color="csj_mirror", name="mirrorglass")
    move(mg, loc=(hc[0] + 0.108, hc[1], hc[2]))
    p.append(mg)
    for a in (20, 75, 140):
        p.append(box((0.004, 0.2, 0.006), rot=(a, 0, 0), loc=(hc[0] + 0.116, hc[1], hc[2]), color="ash_light"))
    # hinges on the front edge (torn off the car)
    for hz2 in (0.35, -0.85):
        x = rows[0][1] - 0.02
        p.append(box((0.14, 0.2, 0.32), loc=(-1.76, y0 - 0.1, hz2), color="steel_dark", bevel=0.02))
        p.append(cyl(0.05, 0.36, loc=(-1.86, y0 - 0.12, hz2), color="steel_dark", segs=12))
        p.append(box((0.12, 0.05, 0.26), loc=(-1.95, y0 - 0.1, hz2 + 0.02), rot=(0, 0, -25), color="rust_dark",
                      bevel=0.01))
        for dz in (-0.09, 0.09):
            p.append(bolt_head((-1.68, fy(-1.68, hz2) - 0.002, hz2 + dz), (0, -1, 0), r=0.03, h=0.02,
                               color="steel_dark", dome=False))
    # latch on the rear edge
    p.append(box((0.04, 0.16, 0.3), loc=(1.745, y0 - 0.11, 0.35), color="csj_steel", bevel=0.01))
    p.append(cyl(0.04, 0.06, loc=(1.77, y0 - 0.11, 0.35), rot=(0, 90, 0), color="steel_dark", segs=10))
    # back: torn interior trim panel, armrest, window crank, speaker, exposed inner metal
    trim_rows = []
    for i in range(11):
        z = 0.62 - 1.92 * i / 10
        xr = 1.42 if z < 0.05 else 1.42 - 0.9 * ((z - 0.05) / 0.57) ** 0.7 + 0.08 * math.sin(z * 31)
        trim_rows.append((z, -1.45, xr))
    trim = shaped_panel(trim_rows, nx=14, thick=0.04, ydisp=yd, y0=y0 + 0.042, color="csj_door_trim", name="trim")
    p.append(trim)
    by = lambda x, z: y0 + 0.042 + yd(x, z)                    # trim back surface y
    p.append(box((1.1, 0.16, 0.14), loc=(-0.45, by(-0.45, -0.58) + 0.07, -0.58), color="csj_door_trim", bevel=0.05))
    p.append(cyl(0.24, 0.02, loc=(-0.85, by(-0.85, -1.0) + 0.005, -1.0), rot=(90, 0, 0), color="ash_black", segs=24))
    for r in (0.08, 0.15, 0.22):
        p.append(torus(r, 0.01, loc=(-0.85, by(-0.85, -1.0) + 0.016, -1.0), rot=(90, 0, 0), color="plastic_grey",
                       seg=24, seg2=4))
    cx, cz = 0.98, -0.22
    p.append(cyl(0.05, 0.05, loc=(cx, by(cx, cz) + 0.02, cz), rot=(90, 0, 0), color="chrome", segs=12))
    p.append(box((0.04, 0.03, 0.3), loc=(cx, by(cx, cz) + 0.05, cz - 0.12), color="chrome", bevel=0.01))
    p.append(cyl(0.035, 0.1, loc=(cx, by(cx, cz) + 0.1, cz - 0.26), rot=(90, 0, 0), color="plastic_black", segs=10))
    for (x, z, w, h) in ((1.12, 0.5, 0.36, 0.2), (1.25, 0.25, 0.22, 0.12), (1.45, 0.08, 0.12, 0.2)):
        hole = slab(rrect(w, h, min(w, h) * 0.45, 4), 0.01, rot=(-90, 0, 0), color="ash_black", name="hole")
        move(hole, loc=(x, y0 + yd(x, z) + 0.002, z))
        p.append(hole)
    p.append(box((0.06, 0.04, 0.6), loc=(0.98, y0 + yd(0.98, 0.42) + 0.02, 0.42), rot=(0, 12, 0), color="steel_dark",
                 bevel=0.01))
    # improvised grip: rusty pipe + tape; seat-belt webbing as the forearm strap, buckle tongue dangling
    gb = by(0, 0)
    p += shield_grip(gb, grip_w=0.6, strap_z=0.72, strap_w=0.9, grip_color="tape_grey", metal="rust_dark",
                     strap_color="cloth_grey", strap_stand=0.28)
    p.append(ribbon([(0.45, gb + 0.03, 0.72), (0.55, gb + 0.1, 0.6), (0.58, gb + 0.12, 0.42)], w=0.15, t=0.02,
                    wdir=(1, 0, 0), color="cloth_grey", smooth_n=3))
    p.append(box((0.18, 0.03, 0.22), loc=(0.58, gb + 0.12, 0.3), color="csj_steel", bevel=0.02))
    p.append(box((0.2, 0.05, 0.1), loc=(0.58, gb + 0.12, 0.42), color="plastic_black", bevel=0.02))
    export_ex(p, "Car_Door_Shield", CAT, origin=(0, 0, 0), roblox=SHIELD_NOTE,
              notes="Common. A whole rusted car door: dented paint, crease line, rubbing strip, handle and lock, "
                    "empty window frame with glass shards, cracked side mirror, torn hinges; torn interior trim, "
                    "window crank and a seat-belt forearm strap on the back. 3.7 x 3.7 studs.")


# ------------------------------------------------------------------------------------------
def manhole_cover():
    p = []
    yoff = -0.19
    disc = lathe([(0.0, 0.07), (1.0, 0.07), (1.06, 0.072), (1.12, 0.062), (1.15, 0.04), (1.15, -0.055),
                  (1.12, -0.07), (0.0, -0.07)], segs=48, color="csj_castiron", name="disc")
    loc = [disc]
    loc.append(torus(1.05, 0.03, loc=(0, 0, 0.075), color="csj_castiron", seg=48, seg2=6, name="rimring"))
    loc.append(torus(0.56, 0.024, loc=(0, 0, 0.072), color="csj_castiron", seg=40, seg2=5))
    loc.append(revolve([(0.5, 0.06), (0.62, 0.06), (0.62, 0.09), (0.5, 0.09)], segs=40, color="csj_castiron",
                       name="band"))
    loc.append(lathe([(0.0, 0.11), (0.12, 0.105), (0.18, 0.08), (0.2, 0.06), (0.0, 0.06)], segs=24,
                     color="csj_castiron", name="centre"))
    # cast diamond studs
    pitch = 0.13
    k = int(1.0 / pitch) + 1
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            x, y = (i + 0.5 * (j % 2)) * pitch, j * pitch * 0.9
            r = math.hypot(x, y)
            if r > 0.95 or 0.42 < r < 0.7 or r < 0.25:
                continue
            s = box((0.07, 0.07, 0.04), loc=(x, y, 0.085), rot=(0, 0, 45), taper=(0.55, 0.55), color="csj_castiron",
                    name="stud")
            s["ak_nobevel"] = True
            loc.append(s)
    # pick slots near the rim
    for a in (0, 180):
        s = slab(rrect(0.2, 0.06, 0.03, 3), 0.02, color="ash_black", name="slot")
        move(s, rot=(0, 0, a + 90), loc=(math.cos(math.radians(a)) * 0.98, math.sin(math.radians(a)) * 0.98, 0.067))
        loc.append(s)
    # underside ribs (toward the back = local -Z)
    for kk in range(8):
        a = math.radians(22.5 + 45 * kk)
        rb = box((0.85, 0.05, 0.06), loc=(math.cos(a) * 0.6, math.sin(a) * 0.6, -0.1), rot=(0, 0, math.degrees(a)),
                 color="csj_castiron", bevel=0.01)
        loc.append(rb)
    loc.append(torus(0.62, 0.035, loc=(0, 0, -0.08), color="csj_castiron", seg=40, seg2=5, scale=(1, 1, 0.9)))
    face_xf(loc, yoff)
    p += loc
    # welded rebar grip + leather forearm strap fixed with rusted bolts
    p += shield_grip(-0.12, grip_w=0.6, strap_z=0.7, strap_w=0.94, grip_color="rust", metal="rust_dark",
                     strap_color="leather", strap_stand=0.3)
    for (x, z) in ((-0.62, -0.5), (0.62, -0.5), (0.0, -0.85), (-0.5, 0.75), (0.5, 0.75)):
        p.append(bolt_head((x, -0.12, z), (0, 1, 0), r=0.045, h=0.04, color="rust_dark", dome=False))
        p.append(bolt_head((x, yoff - 0.075, z), (0, -1, 0), r=0.04, h=0.02, color="rust", dome=True))
    export_ex(p, "Manhole_Cover", CAT, origin=(0, 0, 0), roblox=SHIELD_NOTE,
              notes="Uncommon. Cast-iron manhole cover (2.3 studs) with raised diamond studs, plain band, pick "
                    "slots and ribbed underside; rebar grip and leather strap held on with rusted bolts.")


# ------------------------------------------------------------------------------------------
def riot_shield():
    p = []
    W, H, R, top = 2.3, 3.75, 0.26, 2.1
    curv = lambda x, z: x * x / 7.0
    y0 = -0.17
    # clear polycarbonate panel (separate transparent mesh)
    p.append(shaped_panel(rrect_rows(W, H, R, top, n_mid=10), nx=18, thick=0.06, ydisp=curv, y0=y0,
                          color="csj_polycarb", name="poly"))
    # black rubber edge channel
    edge = outline3d_rrect(W + 0.01, H + 0.01, R, top + 0.005, curv, n=6, y0=y0 - 0.03)
    p.append(tube(edge, radius=0.05, flat=1.0, segs=8, color="rubber", name="edge"))
    # back mounting plate + bolts through the panel (heads visible from the front through the clear panel)
    p.append(box((0.9, 0.05, 1.35), loc=(0, y0 + 0.03, 0.3), color="plastic_black", bevel=0.03))
    for x in (-0.36, 0.36):
        for z in (-0.28, 0.3, 0.88):
            p.append(bolt_head((x, y0 + 0.05, z), (0, 1, 0), r=0.03, h=0.02, color="csj_steel"))
            p.append(bolt_head((x, y0 - 0.06 + curv(x, z) - 0.002, z), (0, -1, 0), r=0.032, h=0.016,
                               color="csj_steel", dome=True))
    p += shield_grip(y0 + 0.055, grip_w=0.58, strap_z=0.72, strap_w=0.82, grip_color="rubber",
                     metal="plastic_black", strap_color="cloth_black", strap_stand=0.26)
    # padded forearm cushion
    p.append(box((0.7, 0.07, 0.42), loc=(0, y0 + 0.085, 0.72), color="csj_foam", bevel=0.03))
    # drowned-commuter wear: barnacles and a strand of kelp on the lower edge
    rnd = random.Random(4)
    for i in range(9):
        x = -W / 2 + 0.12 + rnd.uniform(0, 0.7)
        z = top - H + 0.08 + rnd.uniform(0, 0.35)
        if abs(x) > W / 2 - 0.2 and z < top - H + 0.25:
            x *= 0.8
        r = rnd.uniform(0.025, 0.05)
        b = lathe([(r, 0), (r * 0.9, r * 0.6), (r * 0.45, r * 1.1), (r * 0.3, r * 0.95), (0.0, r * 0.9)],
                  segs=8, color="bone_dark", name="barnacle")
        aim_z(b, (x, y0 - 0.06 + curv(x, z), z), (0, -1, 0))
        p.append(b)
    kelp = [(-W / 2 + 0.1, y0 - 0.02, top - H + 0.05), (-W / 2 + 0.35, y0 - 0.07, top - H + 0.02),
            (-W / 2 + 0.6, y0 - 0.075, top - H - 0.04), (-W / 2 + 0.78, y0 - 0.06, top - H - 0.18)]
    p.append(ribbon(kelp, w=0.07, t=0.01, wdir=(0, 0, 1), color="kelp", smooth_n=4))
    export_ex(p, "Riot_Shield", CAT, origin=(0, 0, 0), roblox=SHIELD_NOTE,
              notes="Rare. Curved clear polycarbonate riot shield (2.3 x 3.75 studs) with rubber edge, "
                    "padded strap, barnacles and kelp from the flooded metro.")


# ------------------------------------------------------------------------------------------
def crab_queens_buckler():
    p = []
    rnd = random.Random(9)
    yc = -0.17
    AX, AY, AZ = 1.3, 0.3, 0.8
    # carapace: wide dome, broad at the top (front of the crab), flat back
    cara = sphere(1.0, segs=40, rings=20, color="csj_crab_shell", name="carapace")
    for v in cara.data.vertices:
        x, y, z = v.co
        y = min(y, 0.05)
        v.co = Vector((x * AX * (0.8 + 0.2 * z), y * AY, z * AZ + 0.08 * (1 - x * x) * (z > 0)))
    cara.data.update()
    move(cara, loc=(0, yc, 0.05))
    add_noise(cara, 0.025, scale=3.0, seed=2)
    p.append(cara)
    # dorsal grooves (H-pattern) as darker raised ridges
    for pts in ([(-0.35, 0.45), (-0.2, 0.1), (-0.25, -0.35)], [(0.35, 0.45), (0.2, 0.1), (0.25, -0.35)],
                [(-0.2, 0.1), (0.2, 0.1)]):
        q = []
        for (x, z) in pts:
            yy = yc - AY * math.sqrt(max(0.0, 1 - (x / (AX * 0.95)) ** 2 - ((z - 0.05) / AZ) ** 2)) - 0.005
            q.append((x, yy, z + 0.05))
        p.append(tube(q, radius=0.022, segs=6, smooth=4, color="csj_crab_shell_dark", name="groove"))
    # tubercles
    for i in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        rr = math.sqrt(rnd.uniform(0.05, 0.75))
        x, z = rr * math.cos(a) * 1.1, rr * math.sin(a) * 0.68
        yy = yc - AY * math.sqrt(max(0.0, 1 - (x / (AX * 0.95)) ** 2 - (z / AZ) ** 2)) + 0.01
        p.append(sphere(rnd.uniform(0.025, 0.045), loc=(x, yy, z + 0.05), segs=8, rings=5,
                        color="csj_crab_shell_dark"))
    # anterolateral teeth along the upper rim and a rostrum
    for sx in (-1, 1):
        for k in range(5):
            ph = math.radians(12 + 13 * k)
            x = sx * AX * (0.8 + 0.2 * math.sin(ph)) * math.cos(ph)
            z = AZ * math.sin(ph) + 0.05 + 0.08 * (1 - (x / AX) ** 2)
            L = 0.22 - 0.025 * k
            t = cone(0.07, L, segs=8, color="csj_crab_shell_dark", name="tooth")
            aim_z(t, (x * 0.97, yc - 0.03, z * 0.97), (sx * math.cos(ph) + sx * 0.25, -0.15, math.sin(ph) + 0.15))
            move(t, loc=(sx * L * 0.35 * math.cos(ph), 0, L * 0.35 * math.sin(ph)))
            p.append(t)
    for dx in (-0.12, -0.04, 0.04, 0.12):
        t = cone(0.045, 0.14, segs=8, color="csj_crab_shell_dark")
        aim_z(t, (dx, yc - 0.1, AZ + 0.12), (dx * 1.5, -0.3, 1))
        p.append(t)
    for sx in (-1, 1):                                       # eye pits
        p.append(sphere(0.06, loc=(sx * 0.32, yc - 0.15, AZ - 0.02), segs=10, rings=6, color="ash_black"))
        p.append(torus(0.07, 0.018, loc=(sx * 0.32, yc - 0.16, AZ - 0.02), rot=(70, 0, 0), color="csj_brass", seg=14, seg2=5))
    # brass rim following the carapace edge + rivets
    rim = []
    N = 48
    for i in range(N):
        ph = 2 * math.pi * i / N
        z = math.sin(ph)
        x = math.cos(ph) * AX * (0.8 + 0.2 * z) * 0.985
        rim.append((x, z * AZ * 0.985 + 0.05 + 0.08 * (1 - (x / AX) ** 2) * (z > 0)))
    rb = loop_sweep(rim, 0.04, seg2=6, rot=(90, 0, 0), color="csj_brass", flat=1.0, name="rim")
    move(rb, loc=(0, yc + 0.01, 0))
    p.append(rb)
    for i in range(0, N, 4):
        x, z = rim[i]
        p.append(bolt_head((x * 0.96, yc - 0.06, z * 0.96 + 0.002), (x * 0.3, -1, z * 0.3), r=0.03, h=0.025,
                           color="csj_brass"))
    # gem socket: brine pearl in a brass cup between the eyes
    p.append(lathe([(0.0, 0.0), (0.08, 0.0), (0.09, 0.04), (0.07, 0.06), (0.0, 0.05)], segs=16, color="csj_brass",
                   rot=(90, 0, 0), loc=(0, yc - 0.24, 0.55)))
    p.append(sphere(0.06, loc=(0, yc - 0.3, 0.55), segs=16, rings=10, color="csj_brine_pearl"))
    # the queen's claw: chela mounted low on the face, pointing forward
    base = Vector((0.18, yc - 0.22, -0.38))
    claw_from = len(p)
    palm = skin_body([tuple(base), tuple(base + Vector((0.08, -0.32, -0.08))), tuple(base + Vector((0.12, -0.58, -0.1)))],
                     [(0, 1), (1, 2)], [(0.15, 0.13), (0.2, 0.15), (0.16, 0.13)], color="csj_crab_shell", subdiv=2,
                     lumpy=0.012, name="palm")
    p.append(palm)
    tipb = base + Vector((0.12, -0.62, -0.1))
    fixed = [tuple(tipb + Vector((0.0, 0.0, -0.05))), tuple(tipb + Vector((0.04, -0.2, -0.1))),
             tuple(tipb + Vector((0.02, -0.4, -0.08))), tuple(tipb + Vector((-0.06, -0.52, -0.02)))]
    p.append(tube(fixed, radius=[0.1, 0.075, 0.045, 0.012], segs=10, smooth=3, color="csj_crab_shell", name="pollex"))
    mov = [tuple(tipb + Vector((0.0, 0.0, 0.08))), tuple(tipb + Vector((0.05, -0.18, 0.16))),
           tuple(tipb + Vector((0.03, -0.38, 0.14))), tuple(tipb + Vector((-0.05, -0.5, 0.06)))]
    p.append(tube(mov, radius=[0.09, 0.07, 0.04, 0.012], segs=10, smooth=3, color="csj_crab_shell", name="dactyl"))
    for pt in (fixed[-1], mov[-1]):
        p.append(sphere(0.022, loc=pt, segs=8, rings=5, color="csj_crab_shell_dark"))
    for i in range(4):                                       # teeth on the inner edges
        t = 0.25 + i * 0.17
        f0 = Vector(fixed[1]).lerp(Vector(fixed[2]), t)
        m0 = Vector(mov[1]).lerp(Vector(mov[2]), t)
        p.append(cone(0.022, 0.06, loc=tuple(f0 + Vector((0, 0, 0.06))), segs=6, color="bone_dark"))
        p.append(cone(0.02, 0.05, loc=tuple(m0 + Vector((0, 0, -0.055))), rot=(180, 0, 0), segs=6, color="bone_dark"))
    p.append(torus(0.16, 0.035, loc=tuple(base + Vector((0.03, -0.1, -0.02))), rot=(75, 0, 0), color="csj_brass",
                   seg=20, seg2=6))
    for o in p[claw_from:]:                                  # the claw, 1.35x larger about its base
        move(o, loc=tuple(-base))
        move(o, scale=(1.35, 1.35, 1.35), loc=tuple(base))
    # back: strap + grip
    p += shield_grip(yc + 0.05, grip_w=0.56, strap_z=0.62, strap_w=0.8, grip_color="leather_dark",
                     metal="csj_brass", strap_color="leather", strap_stand=0.26)
    export_ex(p, "Crab_Queens_Buckler", CAT, origin=(0, 0, 0), roblox=SHIELD_NOTE,
              notes="Epic. Buckler made from the Deep Crab Queen's carapace: spined rim, brass edging and rivets, "
                    "brine-pearl gem socket, and her great claw mounted on the face, half open to pinch.")


# ------------------------------------------------------------------------------------------
def hoplites_aspis():
    p = []
    front = [(0.0, 0.47), (0.4, 0.455), (0.8, 0.41), (1.1, 0.33), (1.3, 0.22), (1.38, 0.13), (1.41, 0.08),
             (1.45, 0.065), (1.58, 0.06)]
    shell_prof = front + [(1.62, 0.04), (1.63, 0.0), (1.58, -0.02), (1.42, -0.02), (1.36, 0.06), (1.28, 0.15),
                          (1.08, 0.26), (0.8, 0.34), (0.4, 0.385), (0.0, 0.395)]
    loc = [lathe(shell_prof, segs=56, color="csj_bronze_bright", name="shell")]
    loc.append(lathe([(0.0, 0.392), (0.4, 0.382), (0.8, 0.337), (1.08, 0.257), (1.28, 0.147), (1.35, 0.07),
                      (1.33, 0.062), (1.26, 0.13), (1.06, 0.24), (0.78, 0.315), (0.39, 0.36), (0.0, 0.37)],
                     segs=48, color="wood", name="woodcore"))
    # rim: raised bead + bronze rivets
    loc.append(torus(1.43, 0.028, loc=(0, 0, 0.075), color="csj_bronze_bright", seg=64, seg2=6))
    loc.append(torus(1.6, 0.022, loc=(0, 0, 0.055), color="csj_bronze", seg=64, seg2=5))
    for k in range(28):
        a = 2 * math.pi * k / 28
        loc.append(lathe([(0.03, 0.0), (0.028, 0.012), (0.016, 0.024), (0.0, 0.028)], segs=8, color="csj_bronze",
                         loc=(math.cos(a) * 1.515, math.sin(a) * 1.515, 0.058)))
    # painted lambda (chevron) following the dome
    for sx in (-1, 1):
        pts = []
        for i in range(12):
            t = i / 11
            x = sx * (0.02 + 0.6 * t)
            y = 0.78 - 1.48 * t
            pts.append((x, y, profile_height(front, math.hypot(x, y)) + 0.004))
        loc.append(ribbon(pts, w=0.2, t=0.014, wdir=(-sx * 0.92, 0.39, 0), color="csj_aspis_red", smooth_n=0,
                          name="lambda"))
    loc.append(lathe([(0.0, 0.0), (0.075, 0.0), (0.06, 0.03), (0.0, 0.04)], segs=12, color="csj_bronze",
                     loc=(0, 0, 0.47)))
    face_xf(loc, 0.225)
    p += loc
    # porpax (bronze arm band at the centre = pivot) and antilabe rope near the rim
    p.append(ribbon([(0, -0.17, -0.27), (0, -0.07, -0.2), (0, 0.0, -0.06), (0, 0.01, 0.0), (0, 0.0, 0.06),
                     (0, -0.07, 0.2), (0, -0.17, 0.27)], w=0.17, t=0.028, wdir=(1, 0, 0), color="csj_bronze",
                    smooth_n=3, hard=True, name="porpax"))
    for sz in (-1, 1):
        p.append(box((0.24, 0.03, 0.12), loc=(0, -0.165, sz * 0.3), color="csj_bronze", bevel=0.01))
        for sx in (-1, 1):
            p.append(bolt_head((sx * 0.08, -0.15, sz * 0.3), (0, 1, 0), r=0.02, h=0.016, color="csj_bronze"))
    for sz in (-1, 1):
        p.append(torus(0.04, 0.012, loc=(1.2, 0.0, sz * 0.24), rot=(0, 90, 0), color="csj_bronze", seg=12, seg2=5))
    p.append(tube([(1.2, 0.01, 0.24), (1.21, 0.1, 0.12), (1.22, 0.13, 0.0), (1.21, 0.1, -0.12), (1.2, 0.01, -0.24)],
                  radius=0.028, segs=8, smooth=3, color="burlap", name="antilabe"))
    p.append(tube([(1.2, 0.02, 0.22), (1.15, 0.05, 0.1), (1.14, 0.1, -0.05)], radius=0.012, segs=5, color="burlap"))
    export_ex(p, "Hoplites_Aspis", CAT, origin=(0, 0, 0),
              roblox=("Off-hand shield. Pivot = the porpax arm band at the centre of the back (forearm goes "
                      "through it); the hand grips the antilabe rope near the rim (+X). Outer face -Y."),
              notes="Legendary. Deep-bowled bronze-faced hoplon (3.25 studs) with offset rim, bead and rivets, "
                    "painted chevron device, wooden core, bronze porpax and rope antilabe.")


# ------------------------------------------------------------------------------------------
def mirror_shield():
    p = []
    loc = [lathe([(0.0, 0.07), (1.3, 0.07), (1.38, 0.05), (1.42, 0.0), (1.38, -0.05), (1.3, -0.07), (0.0, -0.07)],
                 segs=56, color="csj_silver", name="backing")]
    loc.append(lathe([(0.0, 0.17), (0.4, 0.162), (0.7, 0.14), (0.9, 0.115), (0.92, 0.08), (0.0, 0.08)], segs=48,
                     color="csj_mirror", name="mirror"))
    loc.append(torus(0.93, 0.025, loc=(0, 0, 0.1), color="csj_silver", seg=48, seg2=6))
    # ring of angled mirror tiles
    nT = 16
    for k in range(nT):
        a = 360.0 * k / nT
        ri, ro = 0.97, 1.2
        wi, wo = 2 * math.pi * ri / nT * 0.43, 2 * math.pi * ro / nT * 0.43
        rc = (ri + ro) / 2
        tile = slab([(ri - rc, -wi), (ro - rc, -wo), (ro - rc, wo), (ri - rc, wi)], 0.025, color="csj_mirror",
                    name="tile")
        move(tile, rot=(0, -12, 0), loc=(rc, 0, 0.1))
        move(tile, rot=(0, 0, a))
        loc.append(tile)
    loc.append(torus(1.25, 0.03, loc=(0, 0, 0.085), color="csj_silver", seg=56, seg2=6))
    # two bronze serpents coiling round the rim, heads meeting at the top
    for sx in (-1, 1):
        pts, rads = [], []
        n = 40
        for i in range(n):
            t = i / (n - 1)
            th = math.radians(-92 + 176 * t)
            r = 1.33 + 0.045 * math.sin(t * 9 * math.pi)
            z = 0.12 + 0.04 * math.cos(t * 9 * math.pi)
            pts.append((sx * r * math.cos(th), r * math.sin(th), z))
            rads.append(0.012 + 0.05 * math.sin(min(1.0, t * 1.4) * math.pi * 0.5) * (1 - 0.25 * t))
        loc.append(tube(pts, radius=rads, segs=10, color="csj_bronze", name="serpent"))
        hx, hy = sx * 0.12, 1.36
        head = skin_body([(sx * 0.2, 1.355, 0.12), (hx, hy, 0.13), (sx * 0.035, 1.36, 0.125)], [(0, 1), (1, 2)],
                         [0.05, (0.065, 0.05), 0.025], color="csj_bronze", subdiv=2, name="head")
        loc.append(head)
        loc.append(sphere(0.014, loc=(sx * 0.1, 1.4, 0.16), segs=8, rings=5, color="ruby"))
        loc.append(sphere(0.014, loc=(sx * 0.1, 1.32, 0.16), segs=8, rings=5, color="ruby"))
    loc.append(cabochon(0.05, 0.035, loc=(0, 1.36, 0.14), color="emerald"))
    face_xf(loc, -0.07 - 0.12)
    p += loc
    p += shield_grip(-0.12, grip_w=0.58, strap_z=0.66, strap_w=0.86, grip_color="leather_dark",
                     metal="csj_silver", strap_color="leather_dark", strap_stand=0.28)
    export_ex(p, "Mirror_Shield", CAT, origin=(0, 0, 0), roblox=SHIELD_NOTE,
              notes="Legendary. Round silver shield (2.85 studs) with a convex mirror face and a ring of angled "
                    "mirror tiles to throw beams back; two bronze serpents (Medusa) coil round the rim, "
                    "heads meeting over an emerald.")


# ------------------------------------------------------------------------------------------
def bulwark_of_the_wound():
    p = []
    rnd = random.Random(17)
    yd = lambda x, z: x * x / 9.0
    y0 = -0.14
    rows = []
    n = 16
    for i in range(n + 1):
        z = 2.25 - 4.2 * i / n
        w = 1.38 - 0.16 * (2.25 - z) / 4.2
        if z < -1.55:
            w *= 1 - 0.55 * ((-1.55 - z) / 0.4) ** 1.5
        rows.append((z, -w, w))
    body = shaped_panel(rows, nx=18, thick=0.17, ydisp=yd, y0=y0, color="csj_meteoric", name="body")
    add_noise(body, 0.02, scale=2.0, seed=3)
    p.append(body)
    fy = lambda x, z: y0 + yd(x, z) - 0.17
    # reinforcing bands + spine, rows of rivets
    for zb in (1.55, 0.15, -1.15):
        w = 1.38 - 0.16 * (2.25 - zb) / 4.2
        pts = [(x, fy(x, zb) - 0.02, zb) for x in [-w + 2 * w * i / 12 for i in range(13)]]
        p.append(ribbon(pts, w=0.24, t=0.05, wdir=(0, 0, 1), color="csj_iron_black", smooth_n=0, hard=True))
        for i in range(9):
            x = -w * 0.92 + 2 * w * 0.92 * i / 8
            if abs(x) < 0.25:
                continue
            p.append(bolt_head((x, fy(x, zb) - 0.045, zb), (0, -1, 0), r=0.035, h=0.03, color="csj_iron_black"))
    p.append(ribbon([(0, fy(0, z) - 0.02, z) for z in [2.2 - 3.95 * i / 12 for i in range(13)]], w=0.28, t=0.05,
                    wdir=(1, 0, 0), color="csj_iron_black", smooth_n=0, hard=True))
    # crater slag fused along the top edge and down one side (unique jagged silhouette)
    for i in range(9):
        x = -1.3 + 2.6 * i / 8 + rnd.uniform(-0.08, 0.08)
        r = rnd.uniform(0.16, 0.28)
        p.append(rock(r, loc=(x, y0 - 0.08 + yd(x, 2.2), 2.22 + rnd.uniform(-0.02, 0.12)), seed=i + 3, subdiv=2,
                      jitter=0.3, scale=(1.2, 0.8, 1.0), color="csj_slag" if i % 3 else "csj_meteoric"))
    for i in range(4):
        z = 1.6 - i * 0.5
        p.append(rock(rnd.uniform(0.12, 0.18), loc=(1.33 - i * 0.02, y0 - 0.08 + yd(1.3, z), z), seed=20 + i,
                      subdiv=2, jitter=0.3, color="csj_slag"))
    # the wound: a glowing heart-core in an iron claw cage, cracks of light radiating from it
    cz = 0.75
    cy = fy(0, cz)
    p.append(torus(0.36, 0.07, loc=(0, cy - 0.03, cz), rot=(90, 0, 0), color="csj_iron_black", seg=28, seg2=8))
    core = ico(0.28, loc=(0, cy - 0.1, cz), subdiv=3, color="glow_ember", scale=(0.95, 0.6, 1.1), name="core")
    add_noise(core, 0.03, scale=5.0, seed=1)
    p.append(core)
    for k in range(6):
        a = math.radians(90 + 60 * k)
        c, s = math.cos(a), math.sin(a)
        p.append(tube([(c * 0.4, cy - 0.04, cz + s * 0.4), (c * 0.36, cy - 0.2, cz + s * 0.36),
                       (c * 0.22, cy - 0.3, cz + s * 0.22), (c * 0.12, cy - 0.3, cz + s * 0.12)],
                      radius=[0.045, 0.04, 0.03, 0.012], segs=8, smooth=3, color="csj_iron_black", name="claw"))
    for k in range(8):
        a = math.radians(20 + 45 * k + rnd.uniform(-12, 12))
        pts = []
        r = 0.42
        x, z = math.cos(a) * r, cz + math.sin(a) * r
        L = rnd.uniform(0.9, 1.6)
        steps = 6
        for j in range(steps + 1):
            pts.append((x, fy(x, z) + 0.008, z))
            aa = a + rnd.uniform(-0.5, 0.5)
            x += math.cos(aa) * L / steps
            z += math.sin(aa) * L / steps
            x = max(-1.2, min(1.2, x))
            z = max(-1.6, min(2.05, z))
        rads = [0.03 * (1 - j / (steps + 1)) + 0.006 for j in range(steps + 1)]
        p.append(tube(pts, radius=rads, segs=6, color="glow_ember", name="crack"))
    # back: heavy grip
    p += shield_grip(y0 + 0.005, grip_w=0.62, strap_z=0.75, strap_w=1.0, grip_color="leather_dark",
                     metal="csj_iron_black", strap_color="leather_dark", strap_stand=0.3)
    export_ex(p, "Bulwark_of_the_Wound", CAT, origin=(0, 0, 0), roblox=SHIELD_NOTE + " Core and cracks = _Glow (Neon).",
              notes="Mythic. Meteoric-iron tower shield (2.8 x 4.4 studs) crowned with fused crater slag; a "
                    "still-beating ember heart in an iron claw cage with glowing fissures spreading across the plates.")


# ------------------------------------------------------------------------------------------
def aegis_of_the_last_night():
    p = []
    front = [(0.0, 0.56), (0.25, 0.545), (0.5, 0.5), (0.75, 0.43), (0.9, 0.38), (1.05, 0.31), (1.2, 0.22),
             (1.3, 0.155), (1.38, 0.1), (1.45, 0.065)]
    prof = front + [(1.5, 0.04), (1.5, -0.02), (1.44, -0.03), (1.36, 0.03), (1.2, 0.13), (0.9, 0.28),
                    (0.5, 0.39), (0.0, 0.43)]
    loc = [lathe(prof, segs=64, color="csj_night_enamel", name="dome")]
    # white-gold rim
    loc.append(revolve([(1.36, 0.1), (1.47, 0.07), (1.56, 0.04), (1.58, 0.0), (1.55, -0.04), (1.44, -0.04),
                        (1.38, 0.02)], segs=64, color="csj_whitegold", name="rim"))
    loc.append(torus(1.33, 0.014, loc=(0, 0, 0.14), color="glow_whitegold", seg=64, seg2=5, name="rimglow"))
    # eight meridian ribs converging on the star boss
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        pts = []
        for i in range(10):
            r = 0.2 + 1.16 * i / 9
            pts.append((math.cos(a) * r, math.sin(a) * r, profile_height(front, r) + 0.006))
        loc.append(tube(pts, radius=0.034, flat=0.7, segs=8, smooth=2, color="csj_whitegold", name="rib"))
    loc.append(lathe([(0.0, 0.66), (0.12, 0.64), (0.2, 0.6), (0.25, 0.55), (0.26, 0.5), (0.0, 0.5)], segs=32,
                     color="csj_whitegold", name="boss"))
    st = slab(star_pts(8, 0.2, 0.075, start=90), 0.04, color="glow_star", name="star")
    move(st, loc=(0, 0, 0.655))
    loc.append(st)
    # starfield + two constellations on the night enamel
    rnd = random.Random(23)
    def on_dome(x, y, lift=0.012):
        return (x, y, profile_height(front, math.hypot(x, y)) + lift)
    for i in range(22):
        a = math.radians(rnd.uniform(0, 360))
        d = (math.degrees(a) - 22.5) % 45
        if min(d, 45 - d) < 6:
            a += math.radians(12)
        r = rnd.uniform(0.35, 1.25)
        loc.append(sphere(rnd.uniform(0.012, 0.022), loc=on_dome(math.cos(a) * r, math.sin(a) * r), segs=6,
                          rings=4, color="glow_star"))
    for cons in ([(0.45, 0.62), (0.62, 0.48), (0.78, 0.62), (0.95, 0.5)],
                 [(-0.55, -0.55), (-0.75, -0.42), (-0.9, -0.62), (-0.68, -0.78)]):
        for (x, y) in cons:
            loc.append(sphere(0.03, loc=on_dome(x, y, 0.015), segs=8, rings=5, color="glow_star"))
        for a_, b_ in zip(cons[:-1], cons[1:]):
            loc.append(cyl_between(on_dome(*a_, 0.01), on_dome(*b_, 0.01), 0.007, color="csj_whitegold", segs=5))
    face_xf(loc, 0.28)
    p += loc
    p += shield_grip(-0.15, grip_w=0.58, strap_z=0.68, strap_w=0.86, grip_color="cloth_white",
                     metal="csj_whitegold", strap_color="cloth_white", strap_stand=0.28)
    export_ex(p, "Aegis_of_the_Last_Night", CAT, origin=(0, 0, 0),
              roblox=SHIELD_NOTE + " Stars and rim light = _Glow meshes (Neon).",
              notes="Celestial. Domed round shield (3.15 studs): a night-blue enamel sky divided by eight white-gold "
                    "meridians like a dome, a glowing eight-point star boss, starfield and two constellations.")


BUILDERS = [
    ("Car_Door_Shield", car_door_shield),
    ("Manhole_Cover", manhole_cover),
    ("Riot_Shield", riot_shield),
    ("Crab_Queens_Buckler", crab_queens_buckler),
    ("Hoplites_Aspis", hoplites_aspis),
    ("Mirror_Shield", mirror_shield),
    ("Bulwark_of_the_Wound", bulwark_of_the_wound),
    ("Aegis_of_the_Last_Night", aegis_of_the_last_night),
]

K.run_batch(BUILDERS)
