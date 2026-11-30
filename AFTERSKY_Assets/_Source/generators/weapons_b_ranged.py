"""AFTERSKY weapons B: Bows & Crossbows (11) and Guns (9).
Bows: limbs along Z, string toward +Y, grip at the origin, ~4.5 studs tall.
Guns / crossbows: grip at the origin, barrel / bolt toward -Y, top +Z.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/weapons_b_ranged.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weapons_b_common import *  # noqa

BW = CATS["bow"]
GN = CATS["gun"]
BOW_NOTE = "Tool Handle. Grip at pivot; limbs along +Y in Roblox, string toward the wielder (+Z in Roblox)."
GUN_NOTE = "Tool Handle. Grip at pivot; barrel along -Z in Roblox (forward), top +Y."
XBOW_NOTE = "Tool Handle. Grip at pivot; bolt along -Z in Roblox (forward), top +Y."

ROT_Y_FWD = (90, 0, 0)    # lathe/cyl local +Z -> world -Y (toward the muzzle)
ROT_Y_BACK = (-90, 0, 0)  # local +Z -> world +Y


def barrel(y0, y1, r, z=0.0, color="steel", bore=None, bore_depth=0.2, segs=16, x=0.0):
    """Barrel along Y from y0 (breech) to y1 (muzzle, more negative). bore = inner radius -> hollow muzzle."""
    L = y0 - y1
    if bore:
        prof = [(0.0, 0.0), (r, 0.0), (r, L), (bore, L), (bore, L - bore_depth), (0.0, L - bore_depth)]
    else:
        prof = [(0.0, 0.0), (r, 0.0), (r, L), (0.0, L)]
    b = lathe(prof, color=color, segs=segs, name="barrel")
    K.move(b, rot=ROT_Y_FWD, loc=(x, y0, z))
    out = [b]
    if bore:
        out.append(cyl(bore * 0.98, 0.01, loc=(x, y1 + bore_depth - 0.012, z), rot=ROT_Y_FWD, color="soot", segs=segs))
    return out


def lathe_y(profile, y0, z=0.0, color="steel", segs=16, x=0.0, back=False):
    """lathe whose profile z runs toward -Y from y0 (or toward +Y if back)."""
    o = lathe(profile, color=color, segs=segs)
    K.move(o, rot=ROT_Y_BACK if back else ROT_Y_FWD, loc=(x, y0, z))
    return o


def clamp_y(y, cz, rx, rz, color="steel", w=0.07, t=0.014, p=3.5, screw=True):
    """Hose clamp around something running along Y (centre z=cz)."""
    out = [band(rx, rz, w, t, loc=(0, y, cz), rot=(90, 0, 0), color=color, p=p, n=28)]
    if screw:
        out.append(box((0.05, w * 1.1, 0.05), loc=(rx + 0.02, y, cz + rz * 0.3), color=color, bevel=0.008))
        out.append(cyl(0.016, 0.09, loc=(rx + 0.045, y, cz + rz * 0.3), rot=(0, 0, 0), color="steel_dark", segs=8))
    return out


# =================================================================================================
# BOWS
# =================================================================================================
def pvc_bow():
    """Common starter. Bent plumbing pipe and fishing line."""
    p = []
    up = [(0, 0.0, 0.0), (0, 0.0, 0.3), (0, 0.04, 0.78), (0, 0.155, 1.25), (0, 0.35, 1.72), (0, 0.6, 2.18)]
    lo = [(x, y, -z) for x, y, z in up]
    path = list(reversed(lo))[:-1] + up
    p.append(tube(path, radius=0.068, color="pvc", segs=14, smooth=3))
    # printed stripe along the pipe (no text)
    sp = [(0.067, y, z) for _, y, z in limb_points(up[1:], 3)][:-2]
    p.append(tube(sp, radius=0.006, color="ink", segs=4))
    # flattened, notched tips
    t_top = slab([(-0.075, 0.0), (0.075, 0.0), (0.095, 0.12), (0.07, 0.16), (0.09, 0.2), (0.08, 0.28),
                  (-0.08, 0.28), (-0.09, 0.2), (-0.07, 0.16), (-0.095, 0.12)], thickness=0.05, color="pvc")
    K.move(t_top, rot=(90, 0, 0))
    K.move(t_top, rot=(-29, 0, 0), loc=(0, 0.52, 2.04))
    p.append(t_top)
    p.append(mirror_z_copy(t_top))
    # grip: coupler + duct tape + zip-tie arrow rest
    p.append(lathe([(0.07, -0.34), (0.086, -0.34), (0.09, -0.31), (0.09, 0.31), (0.086, 0.34), (0.07, 0.34)],
                   color="plastic_white", segs=16))
    p.append(helix(0.092, -0.27, 0.27, 5.5, tr=0.008, flat=6.0, color="tape_grey", per_turn=14))
    p.append(band(0.095, 0.095, 0.03, 0.012, loc=(0, 0, 0.37), color="plastic_black", n=16))
    p.append(box((0.04, 0.05, 0.05), loc=(0, -0.11, 0.37), color="plastic_black", bevel=0.008))
    # fishing line with knots wrapped in the notches
    sy, sz = 0.62, 2.22
    p.append(tube([(0, sy, sz), (0, sy + 0.01, 0.0), (0, sy, -sz)], radius=0.009, color="wpnb_fishline", segs=5))
    for sgn in (1, -1):
        p.append(torus(0.075, 0.012, loc=(0, 0.6, 2.2 * sgn), rot=(-29 * sgn, 0, 0), scale=(1.1, 0.55, 1),
                       color="wpnb_fishline", seg=14, seg2=5))
        p.append(sphere(0.02, loc=(0, sy, (sz - 0.05) * sgn), color="wpnb_fishline", segs=8, rings=5))
    K.export_asset(p, safe_name("PVC Bow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Common starter. PVC pipe bent into a D bow, flattened notched tips, taped coupler grip, "
                         "fishing-line string.")


# ---------------------------------------------------------------------------------------------
# bow helpers
# ---------------------------------------------------------------------------------------------
LONG_CTRL = [(0, 0.0, 0.28), (0, 0.03, 0.8), (0, 0.13, 1.33), (0, 0.32, 1.84), (0, 0.56, 2.25)]
RECURVE_CTRL = [(0, 0.0, 0.3), (0, 0.07, 0.85), (0, 0.26, 1.4), (0, 0.48, 1.82), (0, 0.56, 2.02), (0, 0.47, 2.2),
                (0, 0.33, 2.29)]


def bow_limbs(ctrl, r_grip=0.045, r_tip=0.02, flat=2.6, color="wood", n=4, segs=12):
    """Upper limb from ctrl (grip -> tip, YZ plane) + mirrored lower limb. flat = width(X)/thickness(Y).
    Returns (parts, upper_pts, lower_pts, radii)."""
    up = limb_points(ctrl, n)
    m = len(up) - 1
    rr = [r_grip + (r_tip - r_grip) * (i / m) ** 0.9 for i in range(m + 1)]
    upper = tube(up, radius=rr, flat=flat, color=color, segs=segs, name="limb")
    lower = mirror_z_copy(upper)
    lo = [(x, y, -z) for x, y, z in up]
    return [upper, lower], up, lo, rr


def nocks(up, color="horn", L=0.13, r=0.03):
    out = []
    a, b = Vector(up[-2]), Vector(up[-1])
    d = (b - a).normalized()
    for sz in (1, -1):
        base = Vector((b.x, b.y, b.z * sz))
        dd = Vector((d.x, d.y, d.z * sz))
        o = lathe([(r * 1.1, 0.0), (r * 1.2, L * 0.3), (r * 0.8, L * 0.75), (0.0, L)], color=color, segs=10,
                  name="nock")
        xfm(o, Matrix.Translation(base - dd * L * 0.25) @ rot_to(dd))
        out.append(o)
    return out


def path_helix(points, r, turns, tr=0.008, color="copper", per_turn=14, phase=0.0):
    """Wire wound around an arbitrary polyline."""
    P = [Vector(p) for p in points]
    L = [0.0]
    for a, b in zip(P[:-1], P[1:]):
        L.append(L[-1] + (b - a).length)
    tot = L[-1]
    n = max(int(turns * per_turn), 6)
    out = []
    j = 0
    for i in range(n + 1):
        s = tot * i / n
        while j < len(P) - 2 and L[j + 1] < s:
            j += 1
        t = (s - L[j]) / max(L[j + 1] - L[j], 1e-9)
        c = P[j] + (P[j + 1] - P[j]) * t
        tg = (P[j + 1] - P[j]).normalized()
        u = tg.orthogonal().normalized()
        if abs(tg.z) < 0.9:
            u = tg.cross(Vector((0, 0, 1))).normalized()
        else:
            u = tg.cross(Vector((1, 0, 0))).normalized()
        v = tg.cross(u)
        a = phase + 2 * math.pi * turns * i / n
        out.append(tuple(c + u * math.cos(a) * r + v * math.sin(a) * r))
    return tube(out, radius=tr, color=color, segs=5, name="phelix")


def grip_block(color="wood_dark", wrap_color="leather", h=0.66, w=0.15, d=0.17, y=-0.01, shelf=True,
               wrap_r=0.088):
    p = [box((w, d, h), loc=(0, y, 0), color=color, bevel=0.04)]
    if wrap_color:
        p.append(wrap(wrap_r, -h / 2 + 0.06, h / 2 - 0.06, 6, w=0.12, t=0.012, color=wrap_color, center=(0, y)))
    if shelf:
        p.append(box((0.05, 0.12, 0.04), loc=(-0.07, y, h / 2 + 0.01), color=color, bevel=0.012))
    return p


def string_for(up, lo, rr, color="wpnb_sinew", r=0.011):
    return bow_string(up, lo, r=r, color=color, offset=rr[-1] * 0.9)


def wheel_rim_bow():
    """Uncommon. Forge: copper cable + rusted bolts. A car wheel is the riser; leaf springs are the limbs."""
    p = []
    rim = band(0.64, 0.64, 0.42, 0.03, color="wpnb_galv", n=40)
    K.move(rim, rot=(0, 90, 0))
    p.append(rim)
    for x in (-0.21, 0.21):
        f = torus(0.69, 0.035, color="wpnb_galv", seg=40, seg2=8)
        K.move(f, rot=(0, 90, 0), loc=(x, 0, 0))
        p.append(f)
    disc = band(0.24, 0.24, 0.06, 0.42, color="wpnb_iron_rusty", n=36)
    K.move(disc, rot=(0, 90, 0), loc=(0.03, 0, 0))
    p.append(disc)
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        c = (0.07, 0.36 * math.cos(a), 0.36 * math.sin(a))
        p.append(hexnut(c, d=(1, 0, 0), r=0.045, h=0.05, color="rust"))
        p.append(cyl(0.02, 0.06, loc=(0.11, c[1], c[2]), rot=(0, 90, 0), color="steel", segs=8))
    # vertical grip bar welded across the hub, rag-wrapped
    p.append(rod((0, 0, -0.66), (0, 0, 0.66), 0.05, "rust", segs=10))
    p.append(wrap(0.05, -0.24, 0.24, 5, w=0.11, t=0.012, color="wpnb_rag"))
    p.append(box((0.05, 0.12, 0.04), loc=(-0.06, 0, 0.27), color="steel", bevel=0.01))
    # leaf-spring limbs bolted to the rim top & bottom
    ctrl = [(0, 0.0, 0.66), (0, 0.06, 1.15), (0, 0.22, 1.65), (0, 0.42, 2.0), (0, 0.6, 2.25)]
    limbs, up, lo, rr = bow_limbs(ctrl, r_grip=0.03, r_tip=0.022, flat=3.0, color="wpnb_iron_rusty")
    p += limbs
    leaf2, _, _, _ = bow_limbs([(0, -0.035, 0.66), (0, 0.02, 1.1), (0, 0.13, 1.45)], r_grip=0.026, r_tip=0.02,
                               flat=3.0, color="rust")
    p += leaf2
    for sz in (1, -1):
        for zz in (0.8, 1.1):
            p.append(band(0.1, 0.05, 0.035, 0.012, loc=(0, 0.0 + 0.03 * (zz - 0.8), zz * sz), color="steel", p=3,
                          n=16))
        eye = torus(0.05, 0.016, color="wpnb_iron_rusty", seg=14, seg2=6)
        K.move(eye, rot=(0, 90, 0), loc=(0, up[-1][1] + 0.04, up[-1][2] * sz))
        p.append(eye)
    sp = [(0, up[-1][1] + 0.06, up[-1][2] - 0.02), (0, up[-1][1] + 0.06, -(up[-1][2] - 0.02))]
    p.append(tube(sp, radius=0.016, color="copper", segs=6))
    for zz in (up[-1][2] - 0.16, -up[-1][2] + 0.06):
        h = helix(0.022, 0, 0.1, 3, tr=0.007, color="copper", per_turn=10)
        K.move(h, loc=(0, sp[0][1], zz))
        p.append(h)
    K.export_asset(p, safe_name("Wheel-Rim Bow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Uncommon. Steel car wheel as riser (grip bar across the hub), rusty leaf-spring limbs, "
                         "braided copper-cable string.")


def crow_feather_longbow():
    """Rare. Glass Crow. Arrows fly 15% faster."""
    p = []
    ctrl = [(0, 0.0, 0.3), (0, 0.03, 0.85), (0, 0.14, 1.42), (0, 0.34, 1.95), (0, 0.58, 2.38)]
    limbs, up, lo, rr = bow_limbs(ctrl, r_grip=0.05, r_tip=0.022, flat=2.2, color="wood_dark")
    p += limbs
    p += grip_block("wood_dark", "leather_dark", h=0.7)
    for z in (-0.4, 0.4):
        p.append(collar(z, 0.088, 0.05, color="wpnb_bronze_worn", loc=(0, -0.01)))
    p += nocks(up, color="horn", L=0.16, r=0.03)
    # crow-glass shards set into the tips
    for sz in (1, -1):
        for k, (yy, zz) in enumerate(((up[-3][1], up[-3][2]), (up[-5][1], up[-5][2]))):
            p.append(shard(Vector((0.0, yy - 0.03, zz * sz)), Vector((0.0, -1.0, 0.35 * sz)), L=0.12, r=0.03,
                           color="obsidian"))
    p.append(string_for(up, lo, rr, color="wpnb_sinew"))
    # bundle of crow feathers hanging from the upper grip
    p.append(band(0.095, 0.1, 0.05, 0.015, loc=(0, -0.01, 0.42), color="wpnb_twine", n=18))
    for k, (ang, L) in enumerate(((-25, 0.6), (-5, 0.68), (18, 0.55), (35, 0.48))):
        fp = feather(L=L, W=0.11, color="wpnb_crow_feather", rachis="ash_dark", curve=-12, seed=k)
        xf(fp, rot=(0, 90, 0))
        xf(fp, rot=(ang * 0.4, 0, 180 + ang), loc=(0.1, -0.02, 0.4))
        p += fp
    for sz in (1, -1):
        for k, ang in enumerate((-20, 20)):
            fp = feather(L=0.26, W=0.06, color="wpnb_crow_feather", rachis="ash_dark", curve=-10, seed=5 + k)
            xf(fp, rot=(0, 90 if sz > 0 else -90, 0))
            xf(fp, rot=(0, 0, ang), loc=(0.03, up[-4][1], up[-4][2] * sz))
            p += fp
    K.export_asset(p, safe_name("Crow-Feather Longbow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Rare. Dark yew-style longbow, horn nocks with crow-glass shards, bronze-banded leather grip, "
                         "black crow feather bundle.")


def thornstring():
    """Rare. Thorn Wolf. Arrows leave thorns that slow."""
    p = []
    rnd = random.Random(3)
    ctrl = [(0, 0.0, 0.28), (0.03, 0.04, 0.8), (-0.02, 0.15, 1.3), (0.02, 0.33, 1.8), (0, 0.55, 2.2)]
    limbs, up, lo, rr = bow_limbs(ctrl, r_grip=0.06, r_tip=0.024, flat=1.25, color="bark")
    p += limbs
    for o in limbs:
        add_noise(o, 0.008, scale=12.0, seed=2)
    p.append(rock(0.11, loc=(0, -0.01, 0.0), scale=(0.85, 0.9, 3.6), color="bark", seed=4, jitter=0.12))
    p.append(helix(0.098, -0.3, 0.3, 4, tr=0.016, color="leaf_dark", center=(0, -0.01), per_turn=12))
    # thorns along the back and sides of both limbs
    for sz in (1, -1):
        for i in range(2, len(up) - 2, 2):
            c = Vector((up[i][0], up[i][1], up[i][2] * sz))
            for side in ((-1.0, 0.0), (0.0, 1.0) if i % 4 == 0 else (0.0, -1.0)):
                d = Vector((side[1] * 0.8, -1.0 if side[0] else -0.3, 0.45 * sz)).normalized()
                th = cone(0.022, 0.12, color="thorn", segs=6)
                xfm(th, Matrix.Translation(c + d * rr[i] * 0.9) @ rot_to(d))
                p.append(th)
        for j in (6, 11):
            lf = leaf(L=0.22, W=0.09, color="leaf", curve=25)
            K.move(lf, rot=(0, -60 * sz, rnd.uniform(-40, 40)), loc=(0.03, up[j][1], up[j][2] * sz))
            p.append(lf)
    # wolf-fang nocks + twisted vine string
    for sz in (1, -1):
        a, b = Vector(up[-2]), Vector(up[-1])
        d = (b - a).normalized()
        o = cone(0.035, 0.18, color="tooth", segs=8)
        xfm(o, Matrix.Translation(Vector((b.x, b.y, b.z * sz)) + Vector((d.x, d.y, d.z * sz)) * 0.06)
            @ rot_to(Vector((d.x, d.y + 0.3, d.z * sz))))
        p.append(o)
    s1 = string_for(up, lo, rr, color="wpnb_sinew", r=0.009)
    p.append(s1)
    sp = [(0, up[-1][1] + 0.022, up[-1][2]), (0, up[-1][1] + 0.022, -up[-1][2])]
    p.append(path_helix(sp, 0.012, 26, tr=0.006, color="leaf_dark", per_turn=6))
    K.export_asset(p, safe_name("Thornstring"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Rare. Bow of a living thorn branch, thorns down both limbs, vine-wrapped burl grip, "
                         "wolf-fang nocks, sinew string wound with vine.")


def mirage_bow():
    """Epic. Mirage Stalker. Arrows are invisible for their first 20 studs."""
    p = []
    limbs, up, lo, rr = bow_limbs(RECURVE_CTRL, r_grip=0.04, r_tip=0.018, flat=2.8, color="wpnb_mirage_glass")
    p += limbs
    p.append(box((0.15, 0.2, 0.78), loc=(0, -0.03, 0), color="wpnb_sandstone", bevel=0.05))
    p.append(wrap(0.1, -0.24, 0.24, 4, w=0.12, t=0.012, color="wpnb_silk_sand", center=(0, -0.03)))
    p.append(box((0.05, 0.13, 0.04), loc=(-0.07, -0.03, 0.27), color="wpnb_gold_worn", bevel=0.01))
    cap = lathe([(0.0, 0.36), (0.1, 0.37), (0.11, 0.42), (0.07, 0.5), (0.05, 0.56)], color="wpnb_gold_worn",
                segs=14, loc=(0, -0.02, 0))
    p += [cap, mirror_z_copy(cap)]
    for sz in (1, -1):
        # gold filigree sleeves along the glass limbs
        for i in (5, 10, 15):
            c = Vector((up[i][0], up[i][1], up[i][2] * sz))
            b_ = band(rr[i] * 2.9, rr[i] * 1.2, 0.05, 0.012, color="wpnb_gold_worn", p=2.4, n=20)
            xfm(b_, Matrix.Translation(c))
            p.append(b_)
    p += nocks(up, color="wpnb_gold_worn", L=0.1, r=0.022)
    p.append(string_for(up, lo, rr, color="wpnb_silk_white", r=0.01))
    # sun disc on the riser + silk tassels
    for xs in (1, -1):
        st = slab(star_outline(12, 0.12, 0.08), thickness=0.02, color="wpnb_gold_worn")
        K.move(st, rot=(0, 90, 0), loc=(xs * 0.085, -0.03, 0.0))
        p.append(st)
        p.append(sphere(0.045, loc=(xs * 0.095, -0.03, 0.0), scale=(0.5, 1, 1), color="topaz", segs=10, rings=6))
    for k, (dy, ln) in enumerate(((-0.05, 0.55), (0.04, 0.45))):
        p.append(tube([(0.0, -0.12, -0.38), (0.02, -0.15 + dy, -0.6), (0.03, -0.16 + dy, -0.38 - ln)], radius=0.008,
                      color="wpnb_gold_worn", segs=4))
        p.append(lathe([(0.0, 0.0), (0.03, 0.02), (0.045, 0.18), (0.0, 0.2)], color="wpnb_silk_sand", segs=10,
                       loc=(0.03, -0.16 + dy, -0.58 - ln)))
    K.export_asset(p, safe_name("Mirage Bow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Epic. Recurve with heat-haze glass limbs in gold filigree sleeves, sandstone riser with gold "
                         "sun discs and topaz, mirage-silk grip and tassels.")


def gale_crossbow():
    """Epic. Gravity Wisp. Bolts ignore wind. Crossbow: grip at origin, bolt toward -Y."""
    p = []
    S = [(-1.0, 0.33), (-1.0, 0.16), (-0.25, 0.14), (-0.1, 0.08), (0.18, 0.05), (0.5, 0.0), (1.25, -0.12),
         (1.32, -0.08), (1.32, 0.3), (1.2, 0.34), (0.45, 0.3), (0.1, 0.34)]
    st = slab(S, thickness=0.16, color="wpnb_birch")
    K.move(st, rot=(90, 0, 90))
    p.append(st)
    p.append(box((0.15, 0.16, 0.52), loc=(0, 0.06, -0.12), rot=(15, 0, 0), color="wpnb_birch", bevel=0.04))
    p.append(box((0.17, 0.08, 0.36), loc=(0, 1.36, 0.1), color="leather_dark", bevel=0.02))
    p.append(box((0.04, 1.2, 0.03), loc=(0, -0.45, 0.345), color="wpnb_brass_worn", bevel=0.008))
    # prod with recurved tips + brass wind scrolls
    pc = [(0.0, -0.98, 0.3), (0.45, -0.94, 0.3), (0.85, -0.82, 0.3), (1.05, -0.7, 0.3), (1.12, -0.76, 0.3),
          (1.12, -0.86, 0.3)]
    prod = tube(limb_points(pc, 4), radius=[0.03] * 21, flat=2.3, color="wpnb_steel_worn", segs=10)
    p.append(prod)
    p.append(mirror(prod, "X"))
    p.append(box((0.3, 0.12, 0.14), loc=(0, -0.98, 0.3), color="wpnb_brass_worn", bevel=0.02))
    for xs in (1, -1):
        sc = torus(0.09, 0.014, arc=280, color="wpnb_brass_worn", seg=18, seg2=5)
        K.move(sc, rot=(0, 0, 0 if xs > 0 else 180), loc=(xs * 0.24, -1.07, 0.3))
        p.append(sc)
    p.append(torus(0.07, 0.016, loc=(0, -1.1, 0.15), rot=(0, 90, 0), color="steel", seg=16, seg2=5))   # stirrup
    p.append(rod((0, -1.0, 0.25), (0, -1.12, 0.12), 0.02, "steel", segs=6))
    # string drawn to the nut, bolt in the groove
    tip = limb_points(pc, 4)[-1]
    p.append(tube([(-tip[0], tip[1] + 0.03, 0.3), (0, -0.12, 0.33), (tip[0], tip[1] + 0.03, 0.3)], radius=0.011,
                  color="wpnb_sinew", segs=5))
    p.append(cyl(0.05, 0.1, loc=(0, -0.08, 0.34), rot=(0, 90, 0), color="wpnb_brass_worn", segs=12))
    b = arrow(length=1.25, color_shaft="wood_light", color_head="wpnb_steel_worn", color_fletch="feather_white",
              shaft_r=0.02)
    xf(b, loc=(0, -0.1, 0.375))
    p += b
    # weathervane rear sight + compass rose on the stock side
    p.append(rod((0, 0.25, 0.34), (0, 0.25, 0.48), 0.012, "wpnb_brass_worn", segs=6))
    vane = slab([(-0.16, 0.0), (0.0, 0.0), (0.06, 0.04), (0.14, 0.0), (0.18, 0.08), (0.06, 0.08), (0.0, 0.04),
                 (-0.16, 0.04)], thickness=0.012, color="wpnb_brass_worn")
    K.move(vane, rot=(90, 0, 90), loc=(0, 0.25, 0.47))
    p.append(vane)
    for xs in (1, -1):
        cr = slab(star_outline(8, 0.11, 0.04), thickness=0.012, color="wpnb_brass_worn")
        K.move(cr, rot=(0, 90, 0), loc=(xs * 0.085, 0.6, 0.15))
        p.append(cr)
    # trigger lever + brass fittings
    p.append(tube([(0, 0.0, 0.07), (0, 0.06, -0.08), (0, 0.18, -0.16), (0, 0.32, -0.18)], radius=0.016,
                  color="steel", segs=6, smooth=3))
    for y, cz, rz in ((-0.7, 0.24, 0.1), (-0.3, 0.235, 0.105), (0.9, 0.12, 0.2)):
        p.append(band(0.082, rz, 0.05, 0.012, loc=(0, y, cz), rot=(90, 0, 0), color="wpnb_brass_worn", p=3.5,
                      n=20))
    xf(p, loc=(0, -0.06, 0.1))
    K.export_asset(p, safe_name("Gale Crossbow"), BW, origin=(0, 0, 0), roblox=XBOW_NOTE,
                   notes="Epic. Pale driftwood crossbow, recurved steel prod with brass wind scrolls, cocked string and "
                         "loaded bolt, weathervane sight, compass-rose inlays.")


def harp_bow():
    """Epic. Mission: Jack and the Beanstalk (Fable). Every 3rd full draw plays a note."""
    p = []
    limbs, up, lo, rr = bow_limbs(LONG_CTRL, r_grip=0.045, r_tip=0.022, flat=2.0, color="wpnb_gold_worn")
    p += limbs
    p += grip_block("wood_dark", "cloth_blue", h=0.62)
    # harp frame: carved pillar arcing forward from the grip to the lower tip, strings across
    pillar = [(0, -0.05, -0.3), (0, -0.42, -0.6), (0, -0.62, -1.1), (0, -0.5, -1.65), (0, 0.15, -2.12),
              (0, lo[-1][1] - 0.02, lo[-1][2] + 0.05)]
    p.append(tube(pillar, radius=[0.05, 0.05, 0.046, 0.04, 0.035, 0.03], color="wpnb_gold_worn", segs=10, smooth=4,
                  flat=1.4))
    pp = K.smooth_path(pillar, 4)
    for k in range(7):
        z = -0.6 - k * 0.2
        # find pillar y at z and limb y at z
        py = min(pp, key=lambda q: abs(q[2] - z))[1]
        ly = min(lo, key=lambda q: abs(q[2] - z))[1]
        p.append(rod((0, py + 0.03, z), (0, ly - 0.02, z), 0.007, "wpnb_silver_worn", segs=5))
        p.append(cyl(0.022, 0.08, loc=(0.0, py, z), rot=(0, 90, 0), color="wpnb_silver_worn", segs=8))
    p.append(lathe([(0.0, 0.0), (0.05, 0.02), (0.07, 0.08), (0.04, 0.14), (0.0, 0.16)], color="wpnb_gold_worn",
                   loc=(0, -0.62, -1.1), rot=(0, 90, 0), segs=12))
    # scroll finial at the top tip + beanstalk vine up the upper limb
    sc = torus(0.08, 0.02, arc=300, color="wpnb_gold_worn", seg=20, seg2=6)
    K.move(sc, rot=(90, 0, 90), loc=(0, up[-1][1] - 0.06, up[-1][2] + 0.04))
    p.append(sc)
    p.append(path_helix(up[2:-2], 0.1, 3.5, tr=0.016, color="leaf_dark", per_turn=12))
    for j in (6, 10, 14):
        lf = leaf(L=0.2, W=0.1, color="leaf", curve=25)
        K.move(lf, rot=(0, -70, 30 * (j % 3)), loc=(0.04, up[j][1], up[j][2]))
        p.append(lf)
    p.append(string_for(up, lo, rr, color="wpnb_silver_worn", r=0.01))
    K.export_asset(p, safe_name("Harp Bow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Epic (Mission: Jack and the Beanstalk, Fable). Golden longbow whose lower half is a harp frame "
                         "with silver strings and pegs; scroll finial, beanstalk vine and leaves.")


def storm_harpy_recurve():
    """Legendary. Storm Harpy. During storms, arrows chain lightning."""
    p = []
    limbs, up, lo, rr = bow_limbs(RECURVE_CTRL, r_grip=0.048, r_tip=0.024, flat=2.4, color="wood_dark")
    p += limbs
    p.append(box((0.15, 0.2, 0.8), loc=(0, -0.03, 0), color="wood_dark", bevel=0.05))
    p.append(wrap(0.1, -0.26, 0.26, 4, w=0.13, t=0.012, color="leather", center=(0, -0.03)))
    p.append(box((0.05, 0.13, 0.04), loc=(-0.07, -0.03, 0.29), color="wpnb_copper_worn", bevel=0.01))
    bolt = [(0.0, 0.2), (0.06, 0.04), (0.0, 0.06), (0.05, -0.2), (-0.04, 0.0), (0.02, -0.01), (-0.03, 0.2)]
    for xs in (1, -1):
        lb = slab(bolt, thickness=0.02, color="wpnb_copper_worn")
        K.move(lb, rot=(90, 0, 90), loc=(0.08, -0.03, 0.2))
        if xs < 0:
            lb = mirror_x_inplace(lb)
        p.append(lb)
    # storm feathers shingled along the back (-Y) of each limb, copper wire, talon tips
    for sz in (1, -1):
        pts = [(x, y, z * sz) for x, y, z in up]
        p.append(path_helix(pts[1:-4], rr[3] * 1.15, 5, tr=0.008, color="wpnb_copper_worn", per_turn=12))
        for i in range(2, len(up) - 5, 2):
            c = Vector(pts[i])
            fp = feather(L=0.3, W=0.07, color="wpnb_storm_feather", rachis="bone", curve=-8, seed=i)
            xf(fp, rot=(0, -90 if sz > 0 else 90, 0))
            xf(fp, rot=(-25 * sz, 0, 0), loc=tuple(c + Vector((0, -rr[i] * 0.9, 0.0))))
            p += fp
        tip = Vector(pts[-1])
        d = (Vector(pts[-1]) - Vector(pts[-2])).normalized()
        claw = [tuple(tip - d * 0.04), tuple(tip + d * 0.08 + Vector((0, -0.04, 0))),
                tuple(tip + d * 0.12 + Vector((0, -0.14, -0.05 * sz))), tuple(tip + Vector((0, -0.22, -0.12 * sz)))]
        p.append(tube(claw, radius=[0.035, 0.03, 0.018, 0.0], color="horn", segs=8, smooth=3))
        p.append(sphere(0.045, loc=tuple(tip - d * 0.05), color="wpnb_storm_feather", segs=10, rings=6))
    p.append(string_for(up, lo, rr, color="wpnb_sinew", r=0.011))
    K.export_asset(p, safe_name("Storm-Harpy Recurve"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Legendary. Dark recurve shingled with storm-harpy feathers, copper conductor wire, harpy-talon "
                         "tips, copper lightning-bolt inlays on the riser.")


def aurora_longbow():
    """Legendary. Aurora Fox (rare). At night, arrows trail light and deal +15%."""
    p = []
    ctrl = [(0, 0.0, 0.3), (0, 0.03, 0.85), (0, 0.14, 1.42), (0, 0.34, 1.95), (0, 0.58, 2.36)]
    limbs, up, lo, rr = bow_limbs(ctrl, r_grip=0.05, r_tip=0.022, flat=2.2, color="wpnb_birch")
    p += limbs
    p += grip_block("wpnb_birch", None, h=0.7)
    fur = loop_tube(0.11, 0.12, 0.0, r=0.06, color="wpnb_fox_fur", n=20, segs=8, center=(0, -0.01))
    p.append(fur)
    for z in (-0.18, 0.18):
        f2 = loop_tube(0.105, 0.115, z, r=0.055, color="wpnb_fox_fur", n=20, segs=8, center=(0, -0.01))
        add_noise(f2, 0.012, scale=12.0, seed=int(z * 10))
        p.append(f2)
    add_noise(fur, 0.012, scale=12.0, seed=3)
    for z in (-0.38, 0.38):
        p.append(collar(z, 0.088, 0.05, color="wpnb_silver_worn", loc=(0, -0.01)))
    # opal aurora inlays down the face of both limbs, silver tips with ice nocks
    for sz in (1, -1):
        pts = [(x, y - rr[i] * 0.95, z * sz) for i, (x, y, z) in enumerate(up)][2:-4]
        p.append(tube(pts, radius=0.012, flat=2.5, color="opal", segs=6))
        p.append(shard(Vector((up[-1][0], up[-1][1], up[-1][2] * sz)),
                       Vector((0, (up[-1][1] - up[-2][1]), (up[-1][2] - up[-2][2]) * sz)).normalized(), L=0.16, r=0.03,
                       color="ice"))
        cc = Vector((up[-3][0], up[-3][1], up[-3][2] * sz))
        p.append(band(rr[-3] * 2.4, rr[-3] * 1.2, 0.06, 0.012, loc=tuple(cc), color="wpnb_silver_worn", p=2.4, n=18))
    p.append(string_for(up, lo, rr, color="wpnb_sinew", r=0.011))
    # aurora-fox tail hanging from the grip
    tail = [(0.1, -0.02, -0.12), (0.18, -0.06, -0.4), (0.2, -0.04, -0.75), (0.15, 0.02, -1.05), (0.1, 0.05, -1.25)]
    t = tube(tail, radius=[0.05, 0.11, 0.12, 0.09, 0.0], color="wpnb_fox_fur", segs=12, smooth=4)
    add_noise(t, 0.015, scale=10.0, seed=5)
    p.append(t)
    p.append(tube(tail[3:], radius=[0.092, 0.0], color="fur_grey", segs=12, smooth=0))
    K.export_asset(p, safe_name("Aurora Longbow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Legendary. Pale birch longbow, opal aurora inlays down the limbs, silver tip bands with ice "
                         "nocks, aurora-fox fur grip and hanging fox tail.")


def gear_outline(r=0.15, teeth=12, depth=0.025):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        rr = r if (i % 4) in (1, 2) else r - depth
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    return pts


def the_last_arrow():
    """Mythic. Depth Lord: The Clockless. One arrow. 5x damage. 30 s to 'reload'."""
    p = []
    limbs, up, lo, rr = bow_limbs(RECURVE_CTRL, r_grip=0.042, r_tip=0.02, flat=2.4, color="wpnb_brass_worn")
    p += limbs
    p.append(box((0.14, 0.18, 0.76), loc=(0, -0.02, 0), color="wpnb_blacksteel", bevel=0.04))
    p.append(wrap(0.096, -0.22, 0.22, 4, w=0.11, t=0.012, color="leather_dark", center=(0, -0.02)))
    # clock dial on the riser side (+X), hour ticks of light, stopped hands
    p.append(lathe([(0.0, 0.0), (0.27, 0.0), (0.29, 0.02), (0.28, 0.05), (0.25, 0.055), (0.0, 0.05)],
                   color="wpnb_brass_worn", segs=36, loc=(0.07, -0.02, 0.0), rot=(0, 90, 0)))
    p.append(cyl(0.245, 0.02, loc=(0.125, -0.02, 0.0), rot=(0, 90, 0), color="paper", segs=36))
    for k in range(12):
        a = 2 * math.pi * k / 12
        L = 0.06 if k % 3 == 0 else 0.035
        c = Vector((0.137, -0.02 + 0.205 * math.cos(a), 0.205 * math.sin(a)))
        tk = box((0.012, 0.022, L), color="glow_silverblue")
        K.move(tk, rot=(math.degrees(a) - 90, 0, 0), loc=tuple(c))
        p.append(tk)
    for ang, L, w in ((-15, 0.18, 0.025), (100, 0.13, 0.032)):
        h = slab([(0, -w / 2), (L * 0.8, -w / 3), (L, 0), (L * 0.8, w / 3), (0, w / 2)], thickness=0.012,
                 color="wpnb_blacksteel")
        K.move(h, rot=(0, 90, 0))
        K.move(h, rot=(ang, 0, 0), loc=(0.145, -0.02, 0.0))
        p.append(h)
    p.append(cyl(0.025, 0.03, loc=(0.15, -0.02, 0.0), rot=(0, 90, 0), color="wpnb_brass_worn", segs=10))
    # gears at the limb roots, spade-shaped clock-hand ornaments near the tips
    for sz in (1, -1):
        g = slab(gear_outline(0.13, 12), thickness=0.03, color="wpnb_brass_worn")
        K.move(g, rot=(0, 90, 0), loc=(-0.08, 0.02, 0.62 * sz))
        p.append(g)
        i = len(up) - 7
        c = Vector((up[i][0], up[i][1], up[i][2] * sz))
        sp = slab([(0.0, -0.06), (0.1, -0.09), (0.16, 0.0), (0.1, 0.09), (0.0, 0.06), (0.06, 0.0)], thickness=0.02,
                  color="wpnb_brass_worn")
        K.move(sp, rot=(0, -90 * sz, 0), loc=tuple(c + Vector((0, -0.05, 0))))
        p.append(sp)
    p += nocks(up, color="wpnb_brass_worn", L=0.1, r=0.022)
    p.append(string_for(up, lo, rr, color="wpnb_sinew", r=0.011))
    # the one arrow, nocked: black shaft, hourglass-banded, glowing head
    sy = up[max(range(len(up)), key=lambda i: up[i][1])][1] + rr[-1] * 0.9
    a = arrow(length=2.4, color_shaft="wpnb_blacksteel", color_head="glow_silverblue", color_fletch="feather_white",
              shaft_r=0.022)
    xf(a, loc=(-0.07, sy, 0.38))
    p += a
    for y in (-0.6, -0.68):
        p.append(cyl(0.03, 0.03, loc=(-0.07, sy + y, 0.38), rot=(90, 0, 0), color="wpnb_brass_worn", segs=10))
    K.export_asset(p, safe_name("The Last Arrow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Mythic. Clockwork recurve: brass clock-hand limbs, gears, a stopped clock dial with hour "
                         "ticks of light, and its single nocked arrow with a glowing head. Glow = _Glow mesh (Neon).")


def constellation_bow():
    """Celestial. Arrows link the enemies they hit; three links burst together."""
    p = []
    limbs, up, lo, rr = bow_limbs(RECURVE_CTRL, r_grip=0.046, r_tip=0.02, flat=2.6, color="wpnb_whitegold")
    p += limbs
    p.append(box((0.15, 0.2, 0.8), loc=(0, -0.03, 0), color="wpnb_whitegold", bevel=0.05))
    p.append(wrap(0.1, -0.24, 0.24, 4, w=0.12, t=0.012, color="wpnb_silk_white", center=(0, -0.03)))
    p.append(box((0.05, 0.13, 0.04), loc=(-0.07, -0.03, 0.27), color="wpnb_whitegold_dk", bevel=0.01))
    for xs in (1, -1):
        st = slab(star_outline(4, 0.17, 0.05, rot=0), thickness=0.03, color="wpnb_whitegold_dk")
        K.move(st, rot=(0, 90, 0), loc=(xs * 0.085, -0.03, 0.0))
        p.append(st)
        p.append(sphere(0.04, loc=(xs * 0.1, -0.03, 0.0), color="glow_star", segs=10, rings=6))
    for sz in (1, -1):
        idx = [3, 6, 9, 12, 15]
        stars = []
        for j, i in enumerate(idx):
            c = Vector((up[i][0] + (0.015 if j % 2 else -0.015), up[i][1] - rr[i] * 0.95, up[i][2] * sz))
            stars.append(c)
            p.append(sphere(0.026 if j % 2 else 0.034, loc=tuple(c), color="glow_star", segs=8, rings=6))
        for a_, b_ in zip(stars[:-1], stars[1:]):
            p.append(tube([tuple(a_), tuple(b_)], radius=0.007, color="glow_whitegold", segs=4))
        tipc = Vector((up[-1][0], up[-1][1], up[-1][2] * sz))
        sl = slab(star_outline(4, 0.09, 0.03, rot=0), thickness=0.02, color="wpnb_whitegold")
        K.move(sl, rot=(0, 90, 0), loc=tuple(tipc))
        p.append(sl)
    p.append(string_for(up, lo, rr, color="glow_star", r=0.01))
    K.export_asset(p, safe_name("Constellation Bow"), BW, origin=(0, 0, 0), roblox=BOW_NOTE,
                   notes="Celestial. White-gold recurve with constellations (stars linked by lines of light) down both "
                         "limbs, four-point star riser and tips, a string of starlight. Two _Glow meshes (Neon).")


# =================================================================================================
# GUNS
# =================================================================================================
def pipe_pistol():
    """Common. 'Loud and unreliable.' Zip gun: pipe barrel clamped to a plank, rubber-band striker."""
    p = []
    bz = 0.44
    p += barrel(0.22, -1.02, 0.072, z=bz, color="wpnb_galv", bore=0.048)
    p.append(lathe_y([(0.08, 0.0), (0.104, 0.02), (0.104, 0.15), (0.09, 0.18), (0.0, 0.18)], 0.22, z=bz,
                     color="iron", back=True))
    # striker nail through the cap + rubber band pulling it forward
    p.append(rod((0, 0.36, bz), (0, 0.55, bz), 0.012, "steel_light", segs=6))
    p.append(cyl(0.035, 0.015, loc=(0, 0.55, bz), rot=ROT_Y_FWD, color="steel_light", segs=10))
    for sx in (-1, 1):
        p.append(tube([(0.025 * sx, 0.56, bz), (0.09 * sx, 0.42, bz + 0.05), (0.11 * sx, 0.1, bz + 0.02),
                       (0.105 * sx, -0.08, bz - 0.06)], radius=0.011, color="rubber", segs=5, smooth=3))
        p.append(rod((0.1 * sx, -0.08, bz - 0.16), (0.12 * sx, -0.08, bz - 0.04), 0.012, "steel", segs=6))
    # plank + raked grip block
    p.append(box((0.2, 0.95, 0.14), loc=(0, -0.2, 0.305), color="wood", bevel=0.02))
    p.append(box((0.2, 0.34, 0.92), loc=(0, 0.09, -0.12), rot=(14, 0, 0), color="wood", bevel=0.03))
    p.append(box((0.21, 0.16, 0.12), loc=(0, 0.03, 0.25), rot=(14, 0, 0), color="wood_dark", bevel=0.015))
    for z in (-0.25, 0.05):
        p.append(rivet((0.1, 0.09 - z * 0.25, z), d=(1, 0, 0), r=0.022, h=0.02, color="steel"))
    p.append(band(0.115, 0.185, 0.16, 0.012, loc=(0, 0.04, 0.12), rot=(14, 0, 0), color="tape_grey", p=4))
    p.append(band(0.115, 0.185, 0.12, 0.012, loc=(0, 0.13, -0.28), rot=(10, 0, 0), color="tape_grey", p=4))
    # hose clamps
    for y in (-0.56, -0.05):
        p += clamp_y(y, 0.36, 0.118, 0.155, color="steel")
    # copper wire over a split in the barrel
    w = helix(0.078, 0.72, 0.86, 6, tr=0.007, color="copper", per_turn=16)
    K.move(w, rot=ROT_Y_FWD)
    K.move(w, loc=(0, 0, bz))
    p.append(w)
    # trigger (bent strip) + wire guard
    p.append(tube([(0, -0.2, 0.25), (0, -0.23, 0.17), (0, -0.2, 0.09), (0, -0.16, 0.06)], radius=0.016, flat=2.2,
                  color="steel", segs=6, smooth=3))
    p.append(tube([(0, -0.42, 0.24), (0, -0.45, 0.1), (0, -0.35, 0.0), (0, -0.16, -0.02), (0, -0.06, 0.02)],
                  radius=0.016, color="iron", segs=6, smooth=3))
    # sights: weld blob front, bent tab rear
    p.append(box((0.025, 0.07, 0.05), loc=(0, -0.95, bz + 0.085), color="steel_dark", bevel=0.008))
    p.append(box((0.08, 0.03, 0.05), loc=(0, -0.05, 0.535), color="steel", bevel=0.006))
    xf(p, loc=(0, -0.08, 0.1))
    K.export_asset(p, safe_name("Pipe Pistol"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Common. Zip gun: galvanised pipe on a plank, hose clamps, rubber-band striker, taped grip.")


# ---------------------------------------------------------------------------------------------
# gun helpers
# ---------------------------------------------------------------------------------------------
def stock_slab(outline_yz, thick=0.16, color="wood", x=0.0, name="stock"):
    """Gun-stock profile [(y, z)] extruded along X (thickness)."""
    o = slab(outline_yz, thickness=thick, color=color, name=name)
    K.move(o, rot=(90, 0, 90), loc=(x, 0, 0))
    return o


def helix_y(r, y0, y1, turns, tr=0.008, color="copper", z=0.0, per_turn=16):
    """Coil around a line parallel to Y (y0 > y1 toward the muzzle)."""
    h = helix(r, 0.0, y0 - y1, turns, tr=tr, color=color, per_turn=per_turn)
    K.move(h, rot=ROT_Y_FWD, loc=(0, y0, z))
    return h


def trigger_guard(y_front, y_back, z_top, depth=0.17, r=0.016, color="steel", trig_color="steel"):
    p = [tube([(0, y_front, z_top), (0, y_front - 0.02, z_top - depth * 0.6), (0, (y_front + y_back) / 2,
                                                                                 z_top - depth),
               (0, y_back, z_top - depth * 0.55), (0, y_back + 0.01, z_top - 0.02)], radius=r, color=color, segs=6,
              smooth=3)]
    ym = (y_front + y_back) / 2
    p.append(tube([(0, ym + 0.02, z_top), (0, ym - 0.01, z_top - depth * 0.45), (0, ym + 0.03, z_top - depth * 0.75)],
                  radius=0.014, flat=1.8, color=trig_color, segs=6, smooth=2))
    return p


def flintlock(y, z, color="gunmetal", side=1):
    """Flintlock: lock plate, S-cock with flint, frizzen and pan on the +X side (side=1)."""
    x = 0.085 * side
    p = [box((0.016, 0.34, 0.1), loc=(x, y, z), color=color, bevel=0.006)]
    p.append(tube([(x + 0.02 * side, y + 0.1, z - 0.02), (x + 0.03 * side, y + 0.16, z + 0.06),
                   (x + 0.03 * side, y + 0.1, z + 0.14), (x + 0.03 * side, y + 0.03, z + 0.13)],
                  radius=0.016, flat=0.7, color=color, segs=6, smooth=3))
    p.append(box((0.03, 0.04, 0.035), loc=(x + 0.03 * side, y + 0.02, z + 0.13), color="stone_dark", bevel=0.004))
    p.append(box((0.02, 0.02, 0.1), loc=(x + 0.03 * side, y - 0.06, z + 0.07), color=color, bevel=0.004))
    p.append(box((0.04, 0.07, 0.02), loc=(x + 0.025 * side, y - 0.05, z + 0.02), color="wpnb_brass_worn", bevel=0.004))
    return p


def pipe_wrap_y(y, z, r, color="tape_grey", w=0.1, turns=3):
    o = wrap(r, 0.0, w * turns * 0.85, turns, w=w, t=0.012, color=color)
    K.move(o, rot=ROT_Y_FWD, loc=(0, y, z))
    return o


def scrap_musket():
    """Common starter. One heavy shot, 3 s reload. Pipe barrel strapped to a scrap-wood stock."""
    p = []
    bz = 0.21
    p += barrel(-0.12, -3.05, 0.07, z=bz, color="wpnb_galv", bore=0.047, bore_depth=0.3)
    p.append(lathe_y([(0.072, 0.0), (0.095, 0.02), (0.095, 0.16), (0.07, 0.19), (0.0, 0.2)], -0.12, z=bz,
                     color="iron", back=True))
    S = [(-1.7, 0.17), (-1.7, 0.07), (-0.35, 0.04), (-0.05, -0.07), (0.15, -0.12), (0.45, -0.16), (1.28, -0.34),
         (1.34, -0.3), (1.34, 0.17), (1.26, 0.21), (0.5, 0.15), (0.2, 0.18), (-0.2, 0.17)]
    p.append(stock_slab(S, 0.17, "driftwood"))
    p.append(box((0.19, 0.06, 0.52), loc=(0, 1.36, -0.07), color="rubber", bevel=0.02))
    for y in (-0.6, -1.15, -1.6):
        p += clamp_y(y, 0.165, 0.105, 0.135, color="wpnb_galv")
    # improvised lock: bent-strip hammer on a bolt, striker plate, touch hole
    p.append(box((0.02, 0.36, 0.1), loc=(0.095, -0.02, 0.12), color="wpnb_iron_rusty", bevel=0.005))
    p.append(tube([(0.11, 0.12, 0.12), (0.115, 0.2, 0.22), (0.11, 0.12, 0.3), (0.105, 0.0, 0.29)], radius=0.018,
                  flat=0.7, color="steel", segs=6, smooth=3))
    p.append(cyl(0.025, 0.05, loc=(0.12, 0.12, 0.12), rot=(0, 90, 0), color="steel_dark", segs=8))
    p.append(box((0.05, 0.08, 0.03), loc=(0.09, -0.02, 0.25), color="wpnb_iron_rusty", bevel=0.005))
    p.append(tube([(0.11, 0.16, 0.06), (0.16, 0.1, 0.0), (0.13, 0.02, 0.06)], radius=0.008, color="wpnb_galv",
                  segs=5, smooth=2))
    p += trigger_guard(-0.22, 0.25, 0.0, color="wpnb_galv", trig_color="steel")
    p.append(band(0.1, 0.12, 0.14, 0.012, loc=(0, 0.3, 0.03), rot=(90, 0, 0), color="tape_grey", p=3.5, n=24))
    # rebar ramrod under the barrel + wire loop, sights
    p.append(rod((0, -1.55, 0.115), (0, -2.95, 0.115), 0.017, "rust", segs=8))
    p.append(band(0.03, 0.09, 0.04, 0.01, loc=(0, -2.55, 0.165), rot=(90, 0, 0), color="wpnb_galv", p=2.2, n=14))
    p.append(box((0.03, 0.07, 0.05), loc=(0, -2.96, bz + 0.08), color="steel_dark", bevel=0.008))
    p.append(box((0.09, 0.03, 0.05), loc=(0, -0.3, bz + 0.085), color="steel", bevel=0.006))
    # rag sling
    p.append(torus(0.04, 0.01, loc=(0, -1.45, 0.02), rot=(0, 90, 0), color="steel", seg=12, seg2=5))
    p.append(tube([(0, -1.45, -0.02), (0.0, -0.8, -0.3), (0.0, 0.3, -0.42), (0.0, 1.1, -0.32), (0, 1.22, -0.25)],
                  radius=0.022, flat=2.0, color="wpnb_rag", segs=6, smooth=4))
    K.export_asset(p, safe_name("Scrap Musket"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Common starter, ~4.5 studs. Galvanised pipe barrel hose-clamped to a driftwood stock, bent-strip "
                         "hammer lock, rebar ramrod, rag sling, rubber butt pad.")


def nail_revolver():
    """Uncommon. Six fast, light shots. An improvised revolver that fires nails."""
    p = []
    bz, cz = 0.36, 0.275
    p += barrel(-0.27, -1.08, 0.055, z=bz, color="wpnb_galv", bore=0.028)
    # six-pipe cylinder
    for k in range(6):
        a = 2 * math.pi * k / 6 + math.pi / 2
        x, z = 0.085 * math.cos(a), cz + 0.085 * math.sin(a)
        p += barrel(0.03, -0.27, 0.04, z=z, x=x, color="steel", bore=0.022, bore_depth=0.05)
        p.append(cyl(0.028, 0.012, loc=(x, 0.04, z), rot=ROT_Y_FWD, color="steel_light", segs=10))
        p.append(cone(0.012, 0.05, loc=(x, -0.29, z), rot=(90, 0, 0), color="steel_light", segs=6))
    p.append(rod((0, 0.06, cz), (0, -0.33, cz), 0.022, "steel_dark", segs=8))
    p.append(band(0.13, 0.13, 0.06, 0.012, loc=(0, -0.12, cz), rot=(90, 0, 0), color="steel_dark", n=24))
    # welded plate frame
    p.append(box((0.07, 0.62, 0.035), loc=(0, -0.08, 0.43), color="steel_dark", bevel=0.008))
    p.append(box((0.07, 0.5, 0.04), loc=(0, -0.12, 0.165), color="steel_dark", bevel=0.008))
    p.append(box((0.2, 0.05, 0.3), loc=(0, 0.09, 0.3), color="steel_dark", bevel=0.01))
    p.append(box((0.1, 0.16, 0.3), loc=(0, 0.18, 0.28), color="steel_dark", bevel=0.01))
    p.append(box((0.05, 0.06, 0.14), loc=(0, -0.32, 0.3), color="steel_dark", bevel=0.008))
    for y in (-0.3, 0.12):
        p.append(tube([(-0.05, y, 0.44), (0.0, y + 0.01, 0.452), (0.05, y, 0.44)], radius=0.012, color="wpnb_iron_rusty",
                      segs=5))
    # bent-bolt hammer, wooden grip, guard, wire, nail front sight
    p.append(tube([(0, 0.2, 0.28), (0, 0.27, 0.36), (0, 0.32, 0.45)], radius=0.022, color="steel", segs=6, smooth=2))
    p.append(cyl(0.04, 0.03, loc=(0, 0.33, 0.46), rot=(60, 0, 0), segs=6, color="steel"))
    p.append(box((0.17, 0.25, 0.72), loc=(0, 0.25, -0.12), rot=(16, 0, 0), color="wood", bevel=0.035))
    for z in (-0.25, 0.05):
        p.append(rivet((0.085, 0.25 - z * 0.28, z), d=(1, 0, 0), r=0.022, h=0.02, color="steel_light"))
        p.append(rivet((-0.085, 0.25 - z * 0.28, z), d=(-1, 0, 0), r=0.022, h=0.02, color="steel_light"))
    p += trigger_guard(-0.12, 0.12, 0.15, depth=0.16, color="rust", trig_color="steel")
    p.append(helix_y(0.06, -0.33, -0.43, 5, tr=0.007, color="copper", z=bz))
    p.append(rod((0, -1.0, bz + 0.05), (0, -1.0, bz + 0.11), 0.008, "steel_light", segs=6))
    p.append(cyl(0.02, 0.008, loc=(0, -1.0, bz + 0.112), color="steel_light", segs=8))
    xf(p, loc=(0, -0.22, 0.12))
    K.export_asset(p, safe_name("Nail Revolver"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Uncommon. Improvised revolver: six pipe chambers loaded with nails, welded-plate frame, "
                         "bent-bolt hammer, wooden grip, rebar trigger guard.")


def blunderbuss():
    """Rare. Forge: Pipe Pistol + 20 Signal Coil. A spread of shot with huge knockback."""
    p = []
    off = Vector((0, -0.28, 0.32))      # authored with the grip at (0.28, -0.32); shifted so grip = origin
    q = []
    bz = 0.25
    q.append(lathe_y([(0.0, 0.0), (0.075, 0.0), (0.068, 0.5), (0.076, 1.0), (0.11, 1.32), (0.2, 1.5), (0.225, 1.53),
                      (0.2, 1.54), (0.12, 1.42), (0.06, 1.15), (0.0, 1.15)], 0.08, z=bz, color="wpnb_brass_worn",
                     segs=24))
    q.append(cyl(0.058, 0.01, loc=(0, 0.08 - 1.14, bz), rot=ROT_Y_FWD, color="soot", segs=14))
    for y in (-0.05, -0.55, -0.95):
        q.append(torus(0.078, 0.014, loc=(0, y, bz), rot=(90, 0, 0), color="wpnb_brass_worn", seg=18, seg2=5))
    q.append(helix_y(0.078, -0.2, -0.5, 9, tr=0.011, color="wpnb_copper_worn", z=bz))
    q.append(helix_y(0.078, -0.62, -0.88, 7, tr=0.011, color="wpnb_copper_worn", z=bz))
    S = [(-0.85, 0.24), (-0.85, 0.13), (-0.2, 0.1), (0.08, 0.02), (0.2, -0.28), (0.32, -0.58), (0.54, -0.62),
         (0.58, -0.52), (0.42, -0.2), (0.4, 0.06), (0.46, 0.2), (0.3, 0.27), (-0.2, 0.25)]
    q.append(stock_slab(S, 0.16, "wood_dark"))
    q.append(lathe([(0.0, 0.0), (0.09, 0.0), (0.1, 0.04), (0.08, 0.07), (0.0, 0.08)], color="wpnb_brass_worn",
                   segs=8, loc=(0, 0.46, -0.6), rot=(200, 0, 0)))
    q += flintlock(0.12, 0.17, color="gunmetal")
    q += trigger_guard(-0.12, 0.12, 0.08, depth=0.16, color="wpnb_brass_worn", trig_color="gunmetal")
    q.append(rod((0, -0.82, 0.14), (0, -0.1, 0.14), 0.016, "wood_dark", segs=8))
    q.append(cyl(0.02, 0.04, loc=(0, -0.84, 0.14), rot=ROT_Y_FWD, color="wpnb_brass_worn", segs=8))
    for k in range(3):
        a = 0.4 + k * 0.5
        q.append(tube([(0.082, -0.3 + k * 0.12, 0.12 + 0.05 * math.sin(a)), (0.083, -0.2 + k * 0.12, 0.16),
                       (0.082, -0.1 + k * 0.12, 0.13)], radius=0.008, color="wpnb_brass_worn", segs=4, smooth=2))
    xf(q, loc=tuple(off))
    p += q
    K.export_asset(p, safe_name("Blunderbuss"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Rare. Flared brass bell barrel wound with copper signal coil, flintlock, dark wood pistol "
                         "stock with brass cap and guard.")


def signal_flare_gun():
    """Rare. Signal Wraith. Shots ignite and reveal."""
    p = []
    bz = 0.33
    p.append(lathe_y([(0.0, 0.0), (0.12, 0.0), (0.12, 0.66), (0.135, 0.68), (0.135, 0.76), (0.095, 0.76),
                      (0.095, 0.3), (0.0, 0.3)], -0.12, z=bz, color="wpnb_flare_orange", segs=24))
    p.append(cyl(0.093, 0.06, loc=(0, -0.12 - 0.33, bz), rot=ROT_Y_FWD, color="paint_red", segs=20))
    p.append(cyl(0.05, 0.01, loc=(0, -0.12 - 0.365, bz), rot=ROT_Y_FWD, color="wpnb_brass_worn", segs=14))
    p.append(box((0.04, 0.66, 0.04), loc=(0, -0.47, bz + 0.13), color="wpnb_flare_orange", bevel=0.01))
    p.append(band(0.123, 0.123, 0.06, 0.005, loc=(0, -0.62, bz), rot=(90, 0, 0), color="wpnb_reflect_white", n=24))
    p.append(helix_y(0.125, -0.14, -0.3, 6, tr=0.01, color="wpnb_copper_worn", z=bz))
    p.append(box((0.22, 0.34, 0.3), loc=(0, 0.05, 0.27), color="wpnb_flare_orange", bevel=0.04))
    p.append(cyl(0.04, 0.24, loc=(0, -0.08, 0.17), rot=(0, 90, 0), color="steel_dark", segs=10))
    p.append(box((0.2, 0.3, 0.76), loc=(0, 0.17, -0.18), rot=(18, 0, 0), color="wpnb_flare_orange", bevel=0.05))
    for xs in (1, -1):
        g = box((0.02, 0.22, 0.5), loc=(xs * 0.1, 0.19, -0.2), rot=(18, 0, 0), color="plastic_black", bevel=0.008)
        p.append(g)
    p.append(tube([(0, 0.12, 0.4), (0, 0.22, 0.47), (0, 0.27, 0.45)], radius=0.025, flat=0.8, color="steel_dark",
                  segs=6, smooth=2))
    p.append(box((0.03, 0.08, 0.1), loc=(0.12, -0.02, 0.32), rot=(0, 0, 0), color="steel_dark", bevel=0.008))
    p += trigger_guard(-0.14, 0.08, 0.12, depth=0.2, r=0.028, color="wpnb_flare_orange", trig_color="steel_dark")
    p.append(torus(0.04, 0.012, loc=(0, 0.32, -0.58), rot=(0, 90, 0), color="steel", seg=12, seg2=5))
    xf(p, loc=(0, -0.15, 0.15))
    K.export_asset(p, safe_name("Signal Flare Gun"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Rare. Faded-orange break-action flare pistol, red flare shell in the bore, reflective band, "
                         "copper signal coil from the Signal Wraith, rubber grip panels, lanyard ring.")


def lighthouse_hand_cannon():
    """Epic. Lighthouse Echo (Lighthouse Lens). Heavy shot that blinds in a cone."""
    p = []
    bz = 0.42
    for k, col in enumerate(("wpnb_lighthouse_white", "wpnb_lighthouse_red", "wpnb_lighthouse_white",
                             "wpnb_lighthouse_red", "wpnb_lighthouse_white")):
        y0 = 0.32 - k * 0.27
        p.append(cyl(0.17, 0.275, loc=(0, y0 - 0.135, bz), rot=ROT_Y_FWD, color=col, segs=24))
    p.append(lathe_y([(0.17, 0.0), (0.19, 0.02), (0.18, 0.08), (0.1, 0.16), (0.0, 0.18)], 0.32, z=bz,
                     color="wpnb_brass_worn", back=True))
    for y in (0.05, -0.49):
        p.append(torus(0.172, 0.016, loc=(0, y, bz), rot=(90, 0, 0), color="wpnb_brass_worn", seg=24, seg2=5))
    # lantern room: gallery ring, glazed drum with brass mullions, then the Fresnel lens
    ly = -1.03
    p.append(torus(0.25, 0.02, loc=(0, ly, bz), rot=(90, 0, 0), color="wpnb_brass_worn", seg=28, seg2=6))
    p.append(cyl(0.24, 0.04, loc=(0, ly - 0.02, bz), rot=ROT_Y_FWD, color="wpnb_brass_worn", segs=28))
    p.append(cyl(0.26, 0.34, loc=(0, ly - 0.2, bz), rot=ROT_Y_FWD, color="glass", segs=28))
    for k in range(10):
        a = 2 * math.pi * k / 10
        p.append(rod((0.265 * math.cos(a), ly - 0.03, bz + 0.265 * math.sin(a)),
                     (0.265 * math.cos(a), ly - 0.37, bz + 0.265 * math.sin(a)), 0.014, "wpnb_brass_worn", segs=6))
    ry = ly - 0.4
    p.append(torus(0.29, 0.035, loc=(0, ry, bz), rot=(90, 0, 0), color="wpnb_brass_worn", seg=32, seg2=8))
    p.append(cyl(0.28, 0.04, loc=(0, ry - 0.01, bz), rot=ROT_Y_FWD, color="glass", segs=32))
    for k, R in enumerate((0.075, 0.13, 0.185, 0.24)):
        p.append(torus(R, 0.022, loc=(0, ry - 0.035 - 0.01 * (3 - k), bz), rot=(90, 0, 0), color="crystal", seg=28,
                       seg2=6))
    p.append(sphere(0.055, loc=(0, ry - 0.07, bz), scale=(1, 0.6, 1), color="glow_lantern", segs=14, rings=8))
    p.append(sphere(0.05, loc=(0, ly + 0.01, bz + 0.3), color="wpnb_brass_worn", segs=10, rings=6))
    p.append(rod((0, ly + 0.01, bz + 0.17), (0, ly + 0.01, bz + 0.27), 0.015, "wpnb_brass_worn", segs=6))
    # carry handle, grip, guard, sight
    p.append(tube([(0, 0.0, bz + 0.16), (0, -0.05, bz + 0.33), (0, -0.4, bz + 0.36), (0, -0.62, bz + 0.17)],
                  radius=0.022, color="wpnb_brass_worn", segs=8, smooth=3))
    p.append(box((0.18, 0.28, 0.8), loc=(0, 0.12, -0.08), rot=(14, 0, 0), color="wood_dark", bevel=0.04))
    p.append(lathe([(0.0, 0.0), (0.1, 0.0), (0.12, 0.04), (0.09, 0.08), (0.0, 0.09)], loc=(0, 0.21, -0.48),
                   rot=(194, 0, 0), color="wpnb_brass_worn", segs=10))
    p.append(box((0.14, 0.3, 0.12), loc=(0, 0.05, 0.25), color="wpnb_brass_worn", bevel=0.02))
    p += trigger_guard(-0.12, 0.08, 0.2, depth=0.2, color="wpnb_brass_worn", trig_color="wpnb_brass_worn")
    xf(p, loc=(0, -0.1, 0.08))
    K.export_asset(p, safe_name("Lighthouse Hand Cannon"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Epic. Red/white lighthouse-striped barrel ending in a glazed brass lantern room and a ribbed "
                         "Fresnel lens with a burning bullseye (_Glow mesh, Neon); brass carry handle, wood grip.")


def pirate_queens_pistols():
    """Legendary. Mission: Ching Shih (Historical). Twin pistols; modelled once (dual-wield two copies)."""
    p = []
    bz = 0.27
    p.append(lathe_y([(0.0, 0.0), (0.05, 0.0), (0.046, 0.25), (0.042, 0.9), (0.05, 1.02), (0.056, 1.08),
                      (0.032, 1.08), (0.032, 0.9), (0.0, 0.9)], -0.12, z=bz, color="wpnb_bronze_worn", segs=16))
    for y in (-0.2, -0.55, -1.12):
        p.append(torus(0.05, 0.01, loc=(0, y, bz), rot=(90, 0, 0), color="wpnb_gold_worn", seg=16, seg2=5))
    p.append(sphere(0.014, loc=(0, -1.12, bz + 0.055), color="wpnb_gold_worn", segs=8, rings=5))
    S = [(-0.95, 0.24), (-0.95, 0.18), (-0.2, 0.15), (0.0, 0.06), (0.1, -0.18), (0.18, -0.42), (0.26, -0.56),
         (0.45, -0.6), (0.48, -0.5), (0.34, -0.16), (0.28, 0.1), (0.18, 0.27), (-0.2, 0.28)]
    p.append(stock_slab(S, 0.15, "wood_dark"))
    p.append(lathe([(0.0, 0.0), (0.085, 0.0), (0.1, 0.05), (0.08, 0.1), (0.04, 0.13), (0.0, 0.14)],
                   color="wpnb_gold_worn", segs=8, loc=(0, 0.4, -0.6), rot=(200, 0, 0)))
    p.append(torus(0.035, 0.009, loc=(0, 0.47, -0.74), rot=(0, 90, 0), color="wpnb_gold_worn", seg=12, seg2=5))
    p.append(tube([(0, 0.47, -0.77), (0.0, 0.49, -0.85), (0.0, 0.5, -0.9)], radius=0.008, color="cloth_red", segs=4))
    p.append(lathe([(0.0, 0.0), (0.03, 0.01), (0.045, 0.06), (0.06, 0.2), (0.0, 0.21)], loc=(0, 0.5, -1.1),
                   color="cloth_red", segs=12))
    p.append(torus(0.033, 0.008, loc=(0, 0.5, -0.92), color="wpnb_gold_worn", seg=12, seg2=4))
    p += flintlock(0.05, 0.22, color="gunmetal")
    p += trigger_guard(-0.12, 0.14, 0.12, depth=0.16, color="wpnb_gold_worn", trig_color="wpnb_gold_worn")
    p.append(rod((0, -0.92, 0.17), (0, -0.15, 0.17), 0.014, "wood_light", segs=8))
    p.append(cyl(0.018, 0.04, loc=(0, -0.94, 0.17), rot=ROT_Y_FWD, color="wpnb_gold_worn", segs=8))
    for xs in (1, -1):
        p.append(tube([(xs * 0.077, 0.15, -0.05), (xs * 0.078, 0.22, -0.22), (xs * 0.077, 0.3, -0.38),
                       (xs * 0.076, 0.38, -0.47)], radius=0.008, color="wpnb_gold_worn", segs=4, smooth=3))
        sc = torus(0.04, 0.007, arc=270, color="wpnb_gold_worn", seg=14, seg2=4)
        K.move(sc, rot=(0, 90, 0), loc=(xs * 0.077, 0.32, -0.3))
        p.append(sc)
        if xs < 0:
            p.append(box((0.012, 0.18, 0.06), loc=(-0.08, 0.05, 0.22), color="wpnb_gold_worn", bevel=0.004))
    xf(p, loc=(0, -0.25, 0.28))
    K.export_asset(p, safe_name("Pirate Queen's Pistols"), GN, origin=(0, 0, 0),
                   roblox=GUN_NOTE + " dual-wield: use two copies (one per hand).",
                   notes="Legendary (Mission: Ching Shih, Historical). One ornate flintlock pistol: bronze barrel with "
                         "gold bands, dark wood stock with gold inlay, gold butt cap with red silk tassel. Dual-wield: "
                         "use two copies.")


def myth_rifle():
    """Mythic. Myth Engine: Colossus of Babel. Charged shots pierce everything in a line."""
    p = []
    bz = 0.3
    p += barrel(-0.6, -3.18, 0.048, z=bz, color="gunmetal", bore=0.03)
    p.append(cyl(0.115, 1.7, loc=(0, -1.45, bz), rot=ROT_Y_FWD, color="wpnb_olive", segs=20))
    for y in frange_y(-2.38, -3.0, 0.1):
        p.append(cyl(0.085, 0.03, loc=(0, y, bz), rot=ROT_Y_FWD, color="gunmetal", segs=16))
    p.append(box((0.12, 0.2, 0.12), loc=(0, -3.26, bz), color="gunmetal", bevel=0.015))
    for y in (-3.21, -3.29):
        for xs in (1, -1):
            p.append(box((0.01, 0.03, 0.08), loc=(xs * 0.062, y, bz), color="soot", bevel=0.0))
    for y in (-1.0, -1.45, -1.9):
        p.append(cyl(0.12, 0.09, loc=(0, y, bz), rot=ROT_Y_FWD, color="gunmetal", segs=20))
        p.append(torus(0.122, 0.018, loc=(0, y, bz), rot=(90, 0, 0), color="glow_cyan", seg=24, seg2=6))
    # receiver, magazine, capacitor window, rails
    p.append(box((0.2, 1.05, 0.28), loc=(0, -0.08, 0.28), color="wpnb_olive", bevel=0.03))
    p.append(box((0.21, 0.4, 0.08), loc=(0, -0.3, 0.2), color="gunmetal", bevel=0.01))
    p.append(box((0.03, 0.36, 0.1), loc=(0.11, -0.08, 0.33), color="gunmetal", bevel=0.008))
    p.append(box((0.006, 0.28, 0.06), loc=(0.127, -0.08, 0.33), color="glow_cyan", bevel=0.0))
    p.append(box((0.07, 0.9, 0.03), loc=(0, -0.1, 0.435), color="gunmetal", bevel=0.006))
    for y in frange_y(0.3, -0.5, 0.08):
        p.append(box((0.08, 0.025, 0.02), loc=(0, y, 0.455), color="gunmetal", bevel=0.0))
    p.append(box((0.12, 0.2, 0.5), loc=(0, -0.35, -0.08), rot=(-10, 0, 0), color="gunmetal", bevel=0.015))
    p.append(box((0.15, 0.18, 0.6), loc=(0, 0.12, -0.12), rot=(16, 0, 0), color="plastic_black", bevel=0.03))
    p += trigger_guard(-0.12, 0.06, 0.14, depth=0.15, color="gunmetal", trig_color="gunmetal")
    # skeletal stock + recoil pad + cheek rest
    p.append(rod((0, 0.4, 0.36), (0, 1.45, 0.3), 0.035, "gunmetal", segs=10))
    p.append(rod((0, 0.4, 0.18), (0, 1.45, -0.05), 0.035, "gunmetal", segs=10))
    p.append(box((0.14, 0.1, 0.5), loc=(0, 1.47, 0.13), color="wpnb_olive", bevel=0.03))
    p.append(box((0.16, 0.06, 0.52), loc=(0, 1.54, 0.13), color="rubber", bevel=0.02))
    p.append(box((0.12, 0.45, 0.07), loc=(0, 1.0, 0.36), color="wpnb_olive", bevel=0.02))
    # scope + mounts, folded bipod
    p.append(cyl(0.055, 0.8, loc=(0, -0.15, 0.6), rot=ROT_Y_FWD, color="gunmetal", segs=16))
    for y, r in ((-0.55, 0.075), (0.26, 0.068)):
        p.append(cyl(r, 0.12, loc=(0, y, 0.6), rot=ROT_Y_FWD, color="gunmetal", segs=16))
        p.append(cyl(r * 0.85, 0.01, loc=(0, y - 0.06 if y < 0 else y + 0.06, 0.6), rot=ROT_Y_FWD,
                     color="glass_dark", segs=16))
    for y in (-0.45, 0.15):
        p.append(box((0.05, 0.05, 0.14), loc=(0, y, 0.5), color="gunmetal", bevel=0.008))
    p.append(box((0.08, 0.1, 0.06), loc=(0, -2.25, bz - 0.12), color="gunmetal", bevel=0.01))
    for xs in (1, -1):
        p.append(rod((xs * 0.03, -2.25, bz - 0.15), (xs * 0.035, -1.55, bz - 0.15), 0.016, "gunmetal", segs=6))
    xf(p, loc=(0, -0.12, 0.12))
    K.export_asset(p, safe_name("Myth Rifle"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Mythic, ~4.8 studs. Old-world war-machine rifle: olive receiver and barrel shroud, cooling fins, "
                         "slotted brake, charge rings and capacitor window of light (_Glow, Neon), skeletal stock, "
                         "scope, folded bipod.")


def frange_y(a, b, step):
    out, y = [], a
    while (y >= b - 1e-9) if step > 0 else (y <= b + 1e-9):
        out.append(y)
        y -= step
    return out


def starshot():
    """Celestial. Every crit fires a second bullet made of starlight."""
    p = []
    bz = 0.28
    p += barrel(-0.5, -2.95, 0.045, z=bz, color="wpnb_whitegold", bore=0.025)
    p.append(lathe_y([(0.07, 0.0), (0.09, 0.05), (0.085, 0.9), (0.06, 1.05)], -0.48, z=bz, color="wpnb_whitegold",
                     segs=20))
    for y in (-0.7, -1.0, -1.3):
        p.append(torus(0.088, 0.012, loc=(0, y, bz), rot=(90, 0, 0), color="wpnb_whitegold_dk", seg=20, seg2=5))
    st = slab(star_outline(5, 0.13, 0.055), thickness=0.04, color="wpnb_whitegold")
    K.move(st, rot=(90, 0, 0), loc=(0, -2.98, bz))
    p.append(st)
    p.append(torus(0.04, 0.012, loc=(0, -3.01, bz), rot=(90, 0, 0), color="glow_star", seg=16, seg2=5))
    p.append(tube([(0, -1.6, bz + 0.047), (0, -2.9, bz + 0.047)], radius=0.009, color="glow_star", segs=5))
    for y in (-1.7, -2.1, -2.5, -2.85):
        p.append(sphere(0.016, loc=(0, y, bz + 0.05), color="glow_whitegold", segs=8, rings=5))
    p.append(box((0.17, 0.85, 0.24), loc=(0, -0.08, 0.27), color="wpnb_whitegold", bevel=0.05))
    for xs in (1, -1):
        cr = ico(0.07, subdiv=0, scale=(0.5, 1.0, 1.0), color="glow_star")
        K.move(cr, loc=(xs * 0.085, -0.1, 0.28))
        p.append(cr)
        p.append(torus(0.075, 0.012, loc=(xs * 0.088, -0.1, 0.28), rot=(0, 90, 0), color="wpnb_whitegold_dk", seg=20,
                       seg2=5))
    S = [(0.25, 0.32), (0.2, 0.14), (0.12, -0.1), (0.18, -0.48), (0.36, -0.5), (0.36, -0.2), (0.5, 0.0),
         (1.4, -0.12), (1.45, -0.05), (1.45, 0.3), (1.38, 0.34), (0.6, 0.32)]
    p.append(stock_slab(S, 0.15, "wpnb_birch"))
    p.append(box((0.16, 0.06, 0.48), loc=(0, 1.48, 0.1), color="wpnb_whitegold", bevel=0.02))
    for xs in (1, -1):
        p.append(tube([(xs * 0.077, 0.6, 0.24), (xs * 0.078, 1.0, 0.18), (xs * 0.077, 1.38, 0.12)], radius=0.009,
                      color="glow_whitegold", segs=4, smooth=2))
    p += trigger_guard(-0.1, 0.1, 0.15, depth=0.15, color="wpnb_whitegold", trig_color="wpnb_whitegold_dk")
    p.append(cyl(0.05, 0.6, loc=(0, -0.15, 0.53), rot=ROT_Y_FWD, color="wpnb_whitegold", segs=16))
    for y in (-0.47, 0.17):
        p.append(cyl(0.062, 0.08, loc=(0, y, 0.53), rot=ROT_Y_FWD, color="wpnb_whitegold_dk", segs=16))
        p.append(box((0.04, 0.05, 0.12), loc=(0, y * 0.8, 0.43), color="wpnb_whitegold_dk", bevel=0.008))
    p.append(cyl(0.05, 0.008, loc=(0, -0.515, 0.53), rot=ROT_Y_FWD, color="glow_star", segs=16))
    xf(p, loc=(0, -0.22, 0.15))
    K.export_asset(p, safe_name("Starshot"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Celestial, ~4.5 studs. White-gold rifle with a star-shaped muzzle, a channel of starlight "
                         "along the barrel, star crystals in the receiver, pale stock with light inlays. Two _Glow "
                         "meshes (Neon).")


BUILDERS = [
    ("PVC_Bow", pvc_bow),
    ("Wheel_Rim_Bow", wheel_rim_bow),
    ("Crow_Feather_Longbow", crow_feather_longbow),
    ("Thornstring", thornstring),
    ("Mirage_Bow", mirage_bow),
    ("Gale_Crossbow", gale_crossbow),
    ("Harp_Bow", harp_bow),
    ("Storm_Harpy_Recurve", storm_harpy_recurve),
    ("Aurora_Longbow", aurora_longbow),
    ("The_Last_Arrow", the_last_arrow),
    ("Constellation_Bow", constellation_bow),
    ("Pipe_Pistol", pipe_pistol),
    ("Scrap_Musket", scrap_musket),
    ("Nail_Revolver", nail_revolver),
    ("Blunderbuss", blunderbuss),
    ("Signal_Flare_Gun", signal_flare_gun),
    ("Lighthouse_Hand_Cannon", lighthouse_hand_cannon),
    ("Pirate_Queens_Pistols", pirate_queens_pistols),
    ("Myth_Rifle", myth_rifle),
    ("Starshot", starshot),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
    dedupe_manifest([BW, GN])
