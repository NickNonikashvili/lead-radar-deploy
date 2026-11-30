"""AFTERSKY weapons B: Gauntlets (8 pairs -> 16 assets, <Name>_L / <Name>_R).
Built around the R15 reference hand (CONVENTIONS.md): hands centred at (+-1.5, 0, 1.7), character faces -Y,
so the LEFT hand is at +X. Each builder models the LEFT hand in a hand-local frame (origin = hand centre,
back of hand +X, thumb -Y, knuckles -Z, forearm +Z); place_hand() mirrors it for the right hand.
The shells are sized to enclose a classic 1x1-stud R15 forearm/hand.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/weapons_b_gauntlets.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weapons_b_common import *  # noqa

GA = CATS["gauntlet"]
D("wpnb_indigo", "fabric", "2e3a55", weave=0.03)
D("wpnb_mask_white", "bone", "e4e0d6")
D("wpnb_peach_crest", "enamel", "d39a68")


def frame(origin, xaxis, yaxis):
    """4x4 from an origin and two (orthogonalised) axes."""
    X = Vector(xaxis).normalized()
    Y = Vector(yaxis)
    Y = (Y - X * Y.dot(X)).normalized()
    Z = X.cross(Y)
    M = Matrix((X, Y, Z)).transposed().to_4x4()
    M.translation = Vector(origin)
    return M


# proximal phalanx ring position (x, z) and directions in the hand frame
PROX_C = (0.24, -0.40)
PROX_AXIS = Vector((-0.45, 0, -0.89))
PROX_OUT = Vector((0.89, 0, -0.45))
KNUCKLE_M = frame((PROX_C[0], 0, PROX_C[1]), (0, 1, 0), PROX_OUT)   # local X = along knuckles, Y = outward


def cuff_shell(z0, z1, rx0, ry0, rx1, ry1, t=0.05, color="leather_dark", p=3.0, n=32, name="cuff",
               lining="cloth_black"):
    """Open forearm cuff (tapered superelliptic tube, wall thickness t) from z0 (wrist) to z1.
    The inner wall is a separate dark lining object (returns [shell, lining]) unless lining=None."""
    if lining:
        outer = cuff_shell(z0, z1, rx0, ry0, rx1, ry1, t, color, p, n, name, lining=None)
        inner = cuff_shell(z0 + 0.002, z1 - 0.004, rx0 - 0.012, ry0 - 0.012, rx1 - 0.012, ry1 - 0.012, 0.011, lining,
                           p, n, name + "_lining", lining=None)
        return [outer, inner]
    bm = bmesh.new()
    rows = []
    for z, rx, ry in ((z0, rx0, ry0), (z1, rx1, ry1)):
        inner, outer = [], []
        for k in range(n):
            a = 2 * math.pi * k / n
            c, s = math.cos(a), math.sin(a)
            x = math.copysign(abs(c) ** (2 / p), c)
            y = math.copysign(abs(s) ** (2 / p), s)
            inner.append(bm.verts.new((x * rx, y * ry, z)))
            outer.append(bm.verts.new((x * (rx + t), y * (ry + t), z)))
        rows.append((inner, outer))
    (i0, o0), (i1, o1) = rows
    for k in range(n):
        j = (k + 1) % n
        bm.faces.new((o0[k], o0[j], o1[j], o1[k]))
        bm.faces.new((i0[j], i0[k], i1[k], i1[j]))
        bm.faces.new((i0[k], i0[j], o0[j], o0[k]))
        bm.faces.new((o1[k], o1[j], i1[j], i1[k]))
    return K._finish(bm, name, color, (0, 0, 0), (0, 0, 0), hard=False)


def flared_cuff(z0=0.1, z1=0.6, r0=(0.47, 0.51), r1=(0.55, 0.59), t=0.045, color="leather_dark", rim=None,
                rim_r=None, p=2.8):
    out = cuff_shell(z0, z1, r0[0], r0[1], r1[0], r1[1], t=t, color=color, p=p)
    if rim:
        out.append(loop_tube(r1[0] + t * 0.5, r1[1] + t * 0.5, z1, r=rim_r or t * 0.8, color=rim, p=p))
    return out


def cuff_point(z, ang, z0=0.1, z1=0.6, r0=(0.47, 0.51), r1=(0.55, 0.59), t=0.045, p=2.8):
    """Point on the OUTER surface of a flared_cuff at height z and polar angle ang (radians) + outward normal."""
    s = (z - z0) / (z1 - z0)
    rx = r0[0] + (r1[0] - r0[0]) * s + t
    ry = r0[1] + (r1[1] - r0[1]) * s + t
    c, sn = math.cos(ang), math.sin(ang)
    x = rx * math.copysign(abs(c) ** (2 / p), c)
    y = ry * math.copysign(abs(sn) ** (2 / p), sn)
    nrm = Vector((x / rx ** 2, y / ry ** 2, -(r1[0] - r0[0]) / (z1 - z0) * 0.5)).normalized()
    return Vector((x, y, z)), nrm


def cuff_band(z, w=0.08, bt=0.022, color="leather", sink=0.006, **cp):
    """Strap hugging a flared cuff (same keyword params as cuff_point) at height z; bt = strap thickness."""
    px, _ = cuff_point(z, 0.0, **cp)
    py, _ = cuff_point(z, math.pi / 2, **cp)
    return band(px.x - sink, py.y - sink, w, bt, loc=(0, 0, z), color=color, p=cp.get("p", 2.8), n=36)


def knuckle_plate(color="brass", thick=0.11, bumps=True, inner=-0.2, outer=0.19):
    """Plate perpendicular to the proximal phalanges (fingers pass through it). Returns object."""
    outline = [(-0.53, inner + 0.04), (-0.5, inner), (0.5, inner), (0.53, inner + 0.04), (0.55, 0.05),
               (0.5, outer - 0.02)]
    for yk in reversed(FINGER_Y):
        if bumps:
            outline += [(yk + 0.09, outer), (yk + 0.04, outer + 0.045), (yk - 0.04, outer + 0.045), (yk - 0.09, outer)]
        else:
            outline += [(yk + 0.06, outer + 0.01), (yk - 0.06, outer + 0.01)]
    outline += [(-0.5, outer - 0.02), (-0.55, 0.05)]
    plate = slab(outline, thickness=thick, color=color, name="kplate")
    xfm(plate, KNUCKLE_M)
    return plate


# =================================================================================================
def taped_fists(side):
    """Common starter. Hand wraps: dirty linen wound over the fist and wrist, grey tape to hold it."""
    p = fist_base("wpnb_linen", palm_color="wpnb_linen")
    for i, z in enumerate((0.14, 0.25, 0.36, 0.47, 0.57)):
        p.append(band(0.47 + 0.006 * i, 0.51 + 0.006 * i, 0.13, 0.028, loc=(0.01, 0, z),
                      rot=(0, 6 if i % 2 else -6, 0), color="wpnb_linen", p=2.6, n=32))
    for z, tilt in ((0.06, 8), (-0.08, -9)):
        p.append(band(0.455, 0.525, 0.13, 0.026, loc=(0.03, 0, z), rot=(0, tilt, 0), color="wpnb_linen", p=2.8,
                      n=32))
    for tilt in (36, -36):
        p.append(band(0.55, 0.6, 0.11, 0.024, loc=(-0.05, 0, -0.22), rot=(tilt, 0, 0), color="wpnb_linen", p=2.4,
                      n=36))
    kb = band(0.53, 0.2, 0.12, 0.024, color="wpnb_linen", p=2.6, n=32)
    xfm(kb, KNUCKLE_M)
    p.append(kb)
    for z in (0.2, 0.5):
        p.append(band(0.5, 0.54, 0.075, 0.016, loc=(0.01, 0, z), color="tape_grey", p=2.6, n=32))
    p.append(ribbon([(0.52, 0.12, 0.5), (0.58, 0.2, 0.3), (0.56, 0.24, 0.05), (0.5, 0.26, -0.15)], w=0.11, t=0.012,
                    color="wpnb_linen", up=(0, 1, 0), twist=25, taper=0.7))
    p.append(ribbon([(0.5, 0.2, 0.2), (0.6, 0.25, 0.1), (0.66, 0.26, -0.05)], w=0.07, t=0.01, color="tape_grey",
                    up=(0, 1, 0), twist=-15))
    return p


def brass_knuckles(side):
    """Uncommon. Brass knuckle-duster over a dark leather work glove with a strapped cuff."""
    p = fist_base("leather_dark", palm_color="leather")
    p.append(knuckle_plate("wpnb_brass_worn"))
    for yk, r in zip(FINGER_Y, FINGER_R):
        ring = torus(r + 0.018, 0.022, color="wpnb_brass_worn", seg=20, seg2=6)
        xfm(ring, frame((PROX_C[0], yk, PROX_C[1]), (0, 1, 0), PROX_OUT) @ Matrix.Translation((0, 0, 0.055)))
        p.append(ring)
        ring2 = dup(ring)
        xfm(ring2, Matrix.Translation(PROX_AXIS * -0.11))
        p.append(ring2)
    p.append(tube([(0.2, -0.55, -0.5), (0.0, -0.58, -0.42), (-0.2, -0.56, -0.26), (-0.33, -0.5, -0.1)],
                  radius=[0.05, 0.05, 0.045, 0.035], color="wpnb_brass_worn", segs=10, smooth=3))
    for y in (-0.24, 0.0, 0.24):
        p.append(tube([(0.452, y, 0.12), (0.455, y, -0.05), (0.45, y * 1.1, -0.2)], radius=0.009,
                      color="leather", segs=5, smooth=2))
    p += flared_cuff(color="leather_dark", rim="leather")
    p.append(cuff_band(0.42, w=0.1, bt=0.025, color="leather"))
    pt, nm = cuff_point(0.42, 0.0)
    pt = pt + Vector((0.02, 0, 0))
    p.append(band(0.07, 0.085, 0.03, 0.022, loc=(pt.x + 0.035, 0, 0.42), rot=(0, 90, 0), color="wpnb_brass_worn",
                  p=3.0, n=16))
    p.append(rod((pt.x + 0.035, -0.085, 0.42), (pt.x + 0.035, 0.085, 0.42), 0.011, "wpnb_brass_worn", segs=6))
    p.append(ribbon([(pt.x + 0.03, 0.09, 0.42), (pt.x + 0.06, 0.2, 0.38), (pt.x + 0.04, 0.3, 0.3)], w=0.09,
                    t=0.02, color="leather", up=(0, 0, 1)))
    for z in (0.22, 0.58):
        for a in (-0.5, 0.5):
            pt2, n2 = cuff_point(z, a)
            p.append(rivet(pt2, d=n2, r=0.024, h=0.024, color="wpnb_brass_worn"))
    return p


def crab_claw(side):
    """Rare. Ash Crab. The fist sits inside a crab's claw; pincers extend past the knuckles."""
    p = []
    shell = sphere(0.5, loc=(0.03, 0, -0.18), scale=(1.12, 1.14, 1.32), color="wpnb_ash_chitin", segs=28, rings=18)
    add_noise(shell, 0.018, scale=3.0, seed=2)
    p.append(shell)
    rnd = random.Random(7)
    for i in range(14):
        a = rnd.uniform(-1.3, 1.3)
        z = rnd.uniform(-0.6, 0.25)
        f = math.sqrt(max(0.0, 1 - ((z + 0.18) / 0.66) ** 2))
        d = Vector((math.cos(a), math.sin(a), (z + 0.18) / 0.66 * 0.6)).normalized()
        base = Vector((0.03 + math.cos(a) * 0.555 * f, math.sin(a) * 0.565 * f, z))
        p.append(cone(0.035, 0.09, color="wpnb_ash_chitin", segs=6))
        xfm(p[-1], Matrix.Translation(base) @ rot_to(d))
    poll = [(0.06, -0.2, -0.62), (0.08, -0.36, -0.95), (0.07, -0.34, -1.3), (0.03, -0.14, -1.64)]
    dact = [(0.06, 0.26, -0.55), (0.1, 0.44, -0.86), (0.09, 0.4, -1.22), (0.04, 0.14, -1.54)]
    for pts, r0 in ((poll, 0.27), (dact, 0.22)):
        rr = [r0, r0 * 0.8, r0 * 0.5, 0.0]
        p.append(tube(pts, radius=rr, color="wpnb_ash_chitin", segs=14, smooth=4, flat=0.78))
        sm = K.smooth_path(pts, 4)
        n_ = len(sm)
        for j in range(2, n_ - 2):
            c = Vector(sm[j])
            rj = r0 * (1 - 0.5 * min(j / (n_ * 0.66), 1.0)) * (1 - max(0, j - n_ * 0.66) / (n_ * 0.34))
            inward = Vector((0, -math.copysign(1, c.y), 0.2)).normalized()
            if j % 2 == 0:
                p.append(cone(0.04, 0.11, color="bone", segs=5))
                xfm(p[-1], Matrix.Translation(c + inward * rj * 0.8) @ rot_to(inward))
            outward = Vector((0.6, math.copysign(1, c.y), 0.0)).normalized()
            if j % 3 == 1:
                p.append(cone(0.028, 0.07, color="wpnb_ash_chitin", segs=5))
                xfm(p[-1], Matrix.Translation(c + outward * rj * 0.8) @ rot_to(outward))
    p.append(sphere(0.09, loc=(0.06, 0.3, -0.58), color="chitin", segs=12, rings=8))
    for i, (z0, z1, sc) in enumerate(((0.1, 0.34, 0.0), (0.3, 0.52, 0.03), (0.48, 0.7, 0.06))):
        p += cuff_shell(z0, z1, 0.48 + sc, 0.52 + sc, 0.53 + sc, 0.57 + sc, t=0.05, color="wpnb_ash_chitin",
                        p=2.4)
        for a in (0.3, 1.1, -0.5):
            pt, nm = cuff_point(z1 - 0.04, a, z0=z0, z1=z1, r0=(0.48 + sc, 0.52 + sc), r1=(0.53 + sc, 0.57 + sc),
                                t=0.05, p=2.4)
            p.append(cone(0.03, 0.08, color="wpnb_ash_chitin", segs=6))
            xfm(p[-1], Matrix.Translation(pt) @ rot_to(nm + Vector((0, 0, 0.4))))
    for z, (z0, z1, sc) in ((0.22, (0.1, 0.34, 0.0)), (0.6, (0.48, 0.7, 0.06))):
        cp = dict(z0=z0, z1=z1, r0=(0.48 + sc, 0.52 + sc), r1=(0.53 + sc, 0.57 + sc), t=0.05, p=2.4)
        p.append(cuff_band(z, w=0.08, bt=0.02, color="leather", **cp))
        x = cuff_point(z, 0.0, **cp)[0].x + 0.02
        p.append(band(0.05, 0.06, 0.025, 0.02, loc=(x, 0, z), rot=(0, 90, 0), color="wpnb_bronze_worn", p=3.0, n=14))
    return p


def shard_golem(side):
    """Epic. Shard Golem. A faceted stone fist bristling with glass shards."""
    p = []
    S = "wpnb_sandstone"
    p.append(rock(0.5, loc=(0.03, 0, -0.04), scale=(0.98, 1.1, 0.8), seed=3, color=S, jitter=0.1, subdiv=2))
    for k, (yk, r) in enumerate(zip(FINGER_Y, FINGER_R)):
        p.append(rock(0.17, loc=(0.2, yk, -0.5), scale=(1.75, 0.78, 1.1), seed=10 + k, color=S, jitter=0.12, subdiv=1))
        p.append(rock(0.15, loc=(-0.32, yk, -0.42), scale=(1.1, 0.8, 1.4), seed=20 + k, color=S, jitter=0.12,
                      subdiv=1))
    p.append(rock(0.19, loc=(-0.3, -0.5, -0.18), scale=(1.4, 0.9, 1.15), seed=31, color=S, jitter=0.12, subdiv=1))
    p.append(rock(0.16, loc=(-0.5, -0.3, -0.3), scale=(1.0, 1.3, 0.9), seed=32, color=S, jitter=0.12, subdiv=1))
    cp = dict(z0=0.12, z1=0.6, r0=(0.47, 0.51), r1=(0.53, 0.57), t=0.06, p=2.6)
    p += cuff_shell(0.12, 0.6, 0.47, 0.51, 0.53, 0.57, t=0.06, color="stone_dark", p=2.6)
    for k in range(7):
        a = 2 * math.pi * k / 7 + 0.25
        pt, nm = cuff_point(0.36, a, **cp)
        st = rock(0.2, scale=(0.55, 1.0, 1.25), seed=40 + k, color=S, jitter=0.1, subdiv=1)
        xfm(st, Matrix.Translation(pt + nm * 0.03) @ Matrix.Rotation(math.atan2(nm.y, nm.x), 4, 'Z'))
        p.append(st)
    for z in (0.17, 0.56):
        p.append(cuff_band(z, w=0.07, bt=0.03, color="wpnb_bronze_worn", sink=-0.02, **cp))
        for a in (0.0, 1.57, 3.14, 4.71):
            pt, nm = cuff_point(z, a, **cp)
            p.append(rivet(pt + nm * 0.045, d=nm, r=0.026, h=0.026, color="wpnb_bronze_worn"))
    # glass shards: knuckle spikes + a cluster on the back of the hand + a few at the cuff
    cols = ["wpnb_shard_glass", "glass_green", "crystal"]
    for k, yk in enumerate(FINGER_Y):
        d = Vector((0.55, 0.08 * (k - 1.5), -0.83)).normalized()
        p.append(shard(Vector((0.26, yk, -0.55)), d, L=0.42 + 0.1 * (k % 2), r=0.075, color=cols[k % 3]))
    rnd = random.Random(5)
    for k in range(7):
        d = Vector((1.0, rnd.uniform(-0.7, 0.7), rnd.uniform(-0.2, 0.9))).normalized()
        base = Vector((0.36, rnd.uniform(-0.28, 0.28), rnd.uniform(-0.2, 0.15)))
        p.append(shard(base, d, L=rnd.uniform(0.35, 0.65), r=rnd.uniform(0.06, 0.1), color=cols[k % 3]))
    for k in range(3):
        a = 0.6 + k * 0.6
        pt, nm = cuff_point(0.5, a, **cp)
        p.append(shard(pt, (nm + Vector((0, 0, 0.9))).normalized(), L=0.38, r=0.06, color=cols[(k + 1) % 3]))
    return p


def rimehorn(side):
    """Epic. Rimehorn Ram. A curled ram's horn guards the fist; charged punches knock back +40%."""
    p = fist_base("leather", palm_color="leather")
    p += flared_cuff(color="leather", rim=None)
    fur = loop_tube(0.6, 0.64, 0.6, r=0.075, color="fur_white", p=2.8, n=40, segs=10)
    add_noise(fur, 0.025, scale=6.0, seed=3)
    p.append(fur)
    # frosted iron knuckle plate
    p.append(knuckle_plate("iron", thick=0.1, bumps=False))
    # spiral ram horn on the outer side of the hand
    n = 46
    pts, rads = [], []
    for i in range(n + 1):
        s = i / n
        ph = s * 1.75 * math.pi
        r = 0.36 - 0.17 * s
        pts.append((0.46 + 0.3 * s, r * math.sin(ph), -0.12 + r * math.cos(ph)))
        rads.append((0.16 * (1 - s) ** 0.8 + 0.014) * (1 + 0.035 * math.sin(s * 110)))
    p.append(tube(pts, radius=rads, color="wpnb_rimehorn", segs=14))
    p.append(lathe([(0.17, 0.0), (0.18, 0.03), (0.15, 0.07), (0.0, 0.08)], color="wpnb_silver_worn", segs=16,
                   loc=(0.43, 0, 0.24), rot=(0, 90, 0)))
    # silver bands with studs on the cuff
    for z in (0.2, 0.46):
        p.append(cuff_band(z, w=0.05, bt=0.02, color="wpnb_silver_worn", sink=-0.002))
        for a in (-0.8, 0.0, 0.8, 2.4, 3.14, 3.9):
            pt, nm = cuff_point(z, a)
            p.append(rivet(pt + nm * 0.02, d=nm, r=0.022, h=0.022, color="wpnb_silver_worn"))
    # rime: frost crystals on the horn root and knuckle plate, icicles under the plate
    rnd = random.Random(8)
    for i in range(12):
        s = rnd.uniform(0.0, 0.35)
        j = int(s * n)
        c = Vector(pts[j])
        d = Vector((rnd.uniform(0.3, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized()
        cr = ico(0.035, subdiv=1, color="frost", scale=(1, 1, 2.2))
        xfm(cr, Matrix.Translation(c + d * rads[j] * 0.9) @ rot_to(d))
        p.append(cr)
    for yk in FINGER_Y:
        c = Vector((PROX_C[0], yk, PROX_C[1])) + PROX_OUT * 0.2
        p.append(cone(0.022, 0.12, color="ice", segs=6))
        xfm(p[-1], Matrix.Translation(c + Vector((0, 0, -0.05))) @ rot_to((0.2, 0, -1)))
    return p


def hundred_hand(side):
    """Legendary. The Mirror Sphinx. Silk monk wraps with gold thread, a mirror medallion and prayer beads."""
    p = fist_base("wpnb_silk_white", palm_color="wpnb_silk_white")
    for i, z in enumerate((0.14, 0.26, 0.38, 0.5)):
        p.append(band(0.47 + 0.005 * i, 0.51 + 0.005 * i, 0.13, 0.025, loc=(0.01, 0, z),
                      rot=(0, 5 if i % 2 else -5, 0), color="wpnb_silk_white", p=2.6, n=32))
    for tilt in (34, -34):
        p.append(band(0.55, 0.6, 0.1, 0.022, loc=(-0.05, 0, -0.22), rot=(tilt, 0, 0), color="wpnb_silk_white",
                      p=2.4, n=36))
    kb = band(0.53, 0.2, 0.11, 0.022, color="wpnb_silk_white", p=2.6, n=32)
    xfm(kb, KNUCKLE_M)
    p.append(kb)
    # gold thread bands
    for z in (0.08, 0.62):
        p.append(loop_tube(0.5, 0.54, z, r=0.016, color="wpnb_gold_worn", p=2.6, n=40, segs=6))
    gk = loop_tube(0.55, 0.22, 0.0, r=0.014, color="wpnb_gold_worn", p=2.6, n=40, segs=6)
    xfm(gk, KNUCKLE_M @ Matrix.Translation((0, 0, 0.06)))
    p.append(gk)
    # mirror medallion on the back of the hand
    med = lathe([(0.0, 0.0), (0.2, 0.0), (0.215, 0.02), (0.2, 0.05), (0.17, 0.055), (0.0, 0.05)],
                color="wpnb_gold_worn", segs=28)
    K.move(med, rot=(0, 90, 0), loc=(0.44, 0, -0.03))
    p.append(med)
    mir = cyl(0.165, 0.02, color="mirror", segs=28)
    K.move(mir, rot=(0, 90, 0), loc=(0.495, 0, -0.03))
    p.append(mir)
    for k in range(8):
        a = 2 * math.pi * k / 8
        p.append(sphere(0.022, loc=(0.495, 0.2 * math.cos(a), -0.03 + 0.2 * math.sin(a)), color="wpnb_gold_worn",
                        segs=8, rings=5))
    # prayer beads round the wrist + tassel
    nb = 22
    for k in range(nb):
        a = 2 * math.pi * k / nb
        x, y = 0.55 * math.cos(a), 0.59 * math.sin(a)
        big = k == 0
        p.append(sphere(0.075 if big else 0.055, loc=(x, y, 0.32 + 0.03 * math.cos(a)),
                        color="jade" if big or k % 6 == 3 else "wood_dark", segs=12, rings=8))
    p.append(loop_tube(0.55, 0.59, 0.32, r=0.008, color="wpnb_twine", p=2.0, n=44, segs=4))
    p.append(tube([(0.61, 0.0, 0.29), (0.64, 0.02, 0.15), (0.64, 0.03, 0.05)], radius=0.012, color="wpnb_gold_worn",
                  segs=5))
    p.append(lathe([(0.0, -0.02), (0.035, 0.0), (0.05, 0.12), (0.03, 0.15), (0.0, 0.16)], loc=(0.64, 0.03, -0.12),
                   color="cloth_red", segs=10))
    # long silk ribbon tails
    p.append(ribbon([(0.4, 0.45, 0.55), (0.55, 0.62, 0.35), (0.62, 0.8, 0.0), (0.6, 0.95, -0.4), (0.66, 1.05, -0.75)],
                    w=0.13, t=0.012, color="wpnb_silk_white", up=(1, 0, 0.2), twist=60, taper=0.6))
    p.append(ribbon([(0.3, 0.5, 0.45), (0.38, 0.7, 0.2), (0.35, 0.82, -0.15), (0.4, 0.9, -0.5)],
                    w=0.1, t=0.012, color="wpnb_silk_white", up=(1, 0, 0.3), twist=-40, taper=0.6))
    return p


def ogre_breaker(side):
    """Legendary. Mission: Momotaro (Fable). Heavy lacquered kote with a peach crest and oni-breaking studs."""
    p = fist_base("wpnb_indigo", palm_color="wpnb_indigo")
    p += flared_cuff(color="wpnb_indigo", rim="wpnb_gold_worn", rim_r=0.03)
    # splint lames on the forearm
    for k in range(9):
        a = -1.6 + k * 0.4
        pt, nm = cuff_point(0.37, a)
        lame = box((0.03, 0.17, 0.5), color="wpnb_lacquer", bevel=0.012)
        tilt = math.degrees(math.atan2(0.12, 0.54))
        K.move(lame, rot=(0, tilt, 0))
        K.move(lame, rot=(0, 0, math.degrees(math.atan2(nm.y, nm.x))), loc=tuple(pt + nm * 0.016))
        p.append(lame)
        for z in (0.17, 0.57):
            pt2, nm2 = cuff_point(z, a)
            p.append(rivet(pt2 + nm2 * 0.03, d=nm2, r=0.022, h=0.022, color="wpnb_gold_worn"))
    # tekko: lacquered hand plate with gold rim and a peach crest
    tk = [(-0.42, 0.22), (0.42, 0.22), (0.47, 0.05), (0.45, -0.2), (0.3, -0.3), (0.1, -0.27), (-0.1, -0.3),
          (-0.3, -0.27), (-0.45, -0.2), (-0.47, 0.05)]
    plate = slab(tk, thickness=0.05, color="wpnb_lacquer")
    K.move(plate, rot=(90, 0, 90), loc=(0.47, 0, -0.03))
    p.append(plate)
    rim = tube([(0.0, x, y) for x, y in tk + [tk[0]]], radius=0.018, color="wpnb_gold_worn", segs=6)
    K.move(rim, loc=(0.47, 0, -0.03))
    p.append(rim)
    peach = [(0.17 * math.sin(t), -0.16 * math.cos(t) + 0.08 * max(0.0, -math.cos(t)) ** 6)
             for t in [2 * math.pi * k / 32 for k in range(32)]]
    pc = slab(peach, thickness=0.05, color="wpnb_peach_crest")
    K.move(pc, rot=(90, 0, 90), loc=(0.5, 0, 0.0))
    p.append(pc)
    for ang, dy in ((35, 0.03), (-35, -0.03)):
        lf = leaf(L=0.18, W=0.08, color="leaf", curve=10)
        K.move(lf, rot=(0, -90, 0))
        K.move(lf, rot=(ang, 0, 0), loc=(0.535, dy, 0.2))
        p.append(lf)
    p.append(tube([(0.528, 0.0, 0.2), (0.53, 0.015, 0.05), (0.528, 0.02, -0.12)], radius=0.012, color="wpnb_peach_crest",
                  segs=5))
    p.append(loop_tube(0.175, 0.165, 0.0, r=0.014, color="wpnb_gold_worn", n=32, segs=5))
    K.move(p[-1], rot=(0, 90, 0), loc=(0.5, 0, 0.0))
    # iron knuckle guard with kanabo studs
    p.append(knuckle_plate("wpnb_lacquer", thick=0.13, bumps=False, outer=0.17))
    for yk in FINGER_Y:
        for off in (-0.03, 0.04):
            c = Vector((PROX_C[0], yk, PROX_C[1])) + PROX_OUT * 0.18 + PROX_AXIS * off
            st = lathe([(0.045, -0.02), (0.045, 0.02), (0.035, 0.05), (0.0, 0.065)], color="iron", segs=10)
            xfm(st, Matrix.Translation(c) @ rot_to(PROX_OUT))
            p.append(st)
    # indigo cord lacing across the cuff front
    for k in range(4):
        z = 0.2 + k * 0.1
        a0, a1 = 2.8, 3.5
        pa, na = cuff_point(z, a0)
        pb, nb_ = cuff_point(z + 0.08, a1)
        p.append(tube([tuple(pa + na * 0.01), tuple((pa + pb) / 2 + (na + nb_) * 0.03), tuple(pb + nb_ * 0.01)],
                      radius=0.013, color="cloth_blue", segs=5, smooth=2))
    return p


def fists_unwritten(side):
    """Mythic. Depth Lord: The Nameless. Ink-black gauntlet, blank paper bindings, a faceless plate, ink light."""
    p = fist_base("ink", palm_color="ink")
    p += flared_cuff(color="ink", rim="wpnb_blacksteel", rim_r=0.028)
    rnd = random.Random(12)
    for i in range(5):
        z = 0.15 + i * 0.1
        rx = cuff_point(z, 0.0)[0].x - 0.006
        ry = cuff_point(z, math.pi / 2)[0].y - 0.006
        p.append(band(rx, ry, 0.085, 0.012, loc=(0, 0, z), rot=(rnd.uniform(-5, 5), rnd.uniform(-5, 5), 0),
                      color="wpnb_blank_paper", p=2.8, n=36))
    for tilt in (30, -40):
        p.append(band(0.55, 0.6, 0.09, 0.014, loc=(-0.05, 0, -0.2), rot=(tilt, 0, 0), color="wpnb_blank_paper",
                      p=2.4, n=36))
    # the blank face on the back of the hand, rimmed with ink-light
    face = sphere(0.3, loc=(0.4, 0, -0.04), scale=(0.42, 0.95, 1.1), color="wpnb_mask_white", segs=24, rings=16)
    p.append(face)
    ring = []
    for k in range(41):
        a = 2 * math.pi * k / 40
        ring.append((0.47, 0.245 * math.cos(a), -0.04 + 0.285 * math.sin(a)))
    p.append(tube(ring, radius=0.014, color="glow_ink", segs=6, caps=False))
    # ink-light seams along the finger backs
    for yk in FINGER_Y:
        fp = K.smooth_path(finger_path(yk), 3)[1:9]
        sp_ = []
        for q in fp:
            q = Vector(q)
            out = Vector((q.x - 0.0, 0, q.z + 0.15)).normalized()
            sp_.append(tuple(q + out * 0.112))
        p.append(tube(sp_, radius=0.01, color="glow_ink", segs=5))
    # ink drips from the knuckles
    for k, yk in enumerate(FINGER_Y[:3]):
        top = Vector((0.12, yk + 0.03, -0.62))
        ln = 0.12 + 0.08 * k
        p.append(tube([tuple(top), tuple(top + Vector((0.01, 0, -ln * 0.5))), tuple(top + Vector((0.0, 0, -ln)))],
                      radius=[0.03, 0.02, 0.015], color="ink", segs=8))
        p.append(sphere(0.032, loc=tuple(top + Vector((0, 0, -ln - 0.02))), scale=(1, 1, 1.3), color="ink", segs=10,
                        rings=7))
    # torn blank pages fluttering from the wrist
    p.append(ribbon([(0.5, 0.35, 0.55), (0.64, 0.5, 0.42), (0.7, 0.62, 0.2), (0.72, 0.7, -0.05)], w=0.16, t=0.008,
                    color="wpnb_blank_paper", up=(0, 0.2, 1), twist=35, taper=0.5))
    p.append(ribbon([(0.4, -0.45, 0.45), (0.5, -0.62, 0.3), (0.52, -0.72, 0.08)], w=0.12, t=0.008,
                    color="wpnb_blank_paper", up=(0, 0.2, 1), twist=-30, taper=0.6))
    return p


BUILDERS = []
BUILDERS += gauntlet_pair(taped_fists, "Taped Fists", "Common starter.")
BUILDERS += gauntlet_pair(brass_knuckles, "Brass Knuckles", "Uncommon.")
BUILDERS += gauntlet_pair(crab_claw, "Crab-Claw Gauntlets", "Rare (Ash Crab).")
BUILDERS += gauntlet_pair(shard_golem, "Shard Golem Fists", "Epic (Shard Golem).")
BUILDERS += gauntlet_pair(rimehorn, "Rimehorn Knuckles", "Epic (Rimehorn Ram).")
BUILDERS += gauntlet_pair(hundred_hand, "Hundred-Hand Wraps", "Legendary (The Mirror Sphinx).")
BUILDERS += gauntlet_pair(ogre_breaker, "Ogre-Breaker Gauntlets", "Legendary (Mission: Momotaro).")
BUILDERS += gauntlet_pair(fists_unwritten, "Fists of the Unwritten",
                          "Mythic (Depth Lord: The Nameless). Ink-light seams = _Glow mesh (Neon).")

if __name__ == "__main__":
    K.run_batch(BUILDERS)
    dedupe_manifest([GA])
