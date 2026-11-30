"""AFTERSKY (entry file, run standalone with: xvfb-run -a blender -b --factory-startup --python <this file>)
amulets (Accessories/Amulets).  Built around the R15 reference body: the chain or cord
loops round the neck on top of the UpperTorso and the pendant rests on the chest (BodyFront).
Pivot = NeckAttachment (0, 0, 4.0)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalysts_shields_jewelry_common import *

CAT = CAT_AMU
AMU_NOTE = ("Accessory (Neck). Pivot = NeckAttachment (R15 UpperTorso top centre); loop sits round the "
            "neck, pendant rests on the chest at BodyFront. Refit with the Accessory Fitting Tool if needed.")
VIEW = (0.45, -1.3, 0.3)
D("csj_blued", "metal", "2c3a58", rough=0.35)


def amu_export(p, name, notes, view=VIEW, extra=""):
    export_ex(p, name, CAT, origin=NECK, roblox=AMU_NOTE + extra, notes=notes, view=view)


def flat(o, loc, rz=0.0):
    """Object built in local XY (thickness Z) -> stood up facing -Y, then moved to loc."""
    move(o, rot=(90, 0, rz), loc=loc)
    return o


def tag_outline(w=0.23, h=0.38, r=0.06, notch=True):
    pts = rrect(w, h, r, 5)
    if not notch:
        return pts
    res = [(x, y) for (x, y) in pts if not (x > w / 2 - 1e-3 and -0.05 < y < 0.05)]
    i = next(k for k, (x, y) in enumerate(res) if x > w / 2 - 1e-3 and y >= 0.05)
    notch_pts = [(w / 2, -0.05), (w / 2 - 0.03, -0.03), (w / 2 - 0.035, 0.0), (w / 2 - 0.03, 0.03), (w / 2, 0.05)]
    return res[:i] + notch_pts + res[i:]


def dog_tag_plate(loc, rot, rubber=False, seed=0, s=1.0):
    """One stamped steel tag (outline in local XY, thickness Z) placed with loc/rot."""
    p = []
    w, h = 0.23 * s, 0.38 * s
    p.append(slab(tag_outline(w, h, 0.06 * s), 0.012 * s, color="csj_steel", name="tag"))
    p.append(loop_sweep(rrect(w - 0.022 * s, h - 0.022 * s, 0.05 * s, 4), 0.0075 * s, seg2=5, color="csj_steel",
                        name="roll"))
    p.append(cyl(0.022 * s, 0.014 * s, loc=(0, h / 2 - 0.045 * s, 0), color="ash_black", segs=12))
    p.append(torus(0.026 * s, 0.006 * s, loc=(0, h / 2 - 0.045 * s, 0), color="csj_steel", seg=14, seg2=5))
    rnd = random.Random(seed)
    for row in range(5):
        y = h / 2 - 0.11 * s - row * 0.05 * s
        x = -w / 2 + 0.035 * s
        while x < w / 2 - 0.05 * s:
            cw = rnd.uniform(0.008, 0.016) * s
            if rnd.random() < 0.85:
                p.append(box((cw, 0.026 * s, 0.006 * s), loc=(x + cw / 2, y, 0.007 * s), color="csj_steel"))
            x += cw + 0.008 * s
            if rnd.random() < 0.12:
                x += 0.02 * s
    if rubber:
        p.append(loop_sweep(rrect(w + 0.006, h + 0.006, 0.065 * s, 5), 0.012 * s, seg2=6, color="rubber",
                            name="silencer"))
    for o in p:
        move(o, rot=rot, loc=loc)
    return p


# ------------------------------------------------------------------------------------------
def dog_tag():
    p = []
    bz = 3.34
    p += dog_tag_plate((0.0, -0.585, bz - 0.15), (88, 0, 4), rubber=True, seed=1)
    p += dog_tag_plate((0.07, -0.56, bz - 0.25), (91, 0, -9), rubber=False, seed=2)
    p += ball_chain(neck_loop(bail_z=bz + 0.02, bail_y=-0.588), ball_r=0.014, spacing=0.04, color="csj_steel")
    p.append(cyl(0.02, 0.07, loc=(0, 0.46, 4.06), rot=(0, 90, 0), color="csj_steel", segs=8))
    sp = [(0.0, -0.592, bz + 0.0), (0.04, -0.6, bz - 0.02), (0.07, -0.575, bz - 0.08), (0.075, -0.566, bz - 0.1)]
    p += ball_chain(sp, ball_r=0.011, spacing=0.03, color="csj_steel", smooth_n=4)
    amu_export(p, "Dog_Tag", "Common. Pair of stamped steel dog tags (illegible embossing, no text) with a "
                             "rubber silencer on a ball chain.")


# ------------------------------------------------------------------------------------------
def key_on_a_string():
    p = []
    y, zb = -0.535, 3.3
    # brass key: bow ring, shoulder, toothed blade
    p.append(revolve([(0.038, -0.013), (0.11, -0.013), (0.12, 0.0), (0.11, 0.013), (0.038, 0.013), (0.034, 0.0)],
                     segs=32, rot=(90, 0, 0), loc=(0, y, zb), color="csj_brass", name="bow"))
    blade = [(-0.035, -0.04), (-0.035, -0.42), (0.0, -0.47), (0.035, -0.425), (0.018, -0.395), (0.035, -0.37),
             (0.012, -0.33), (0.035, -0.3), (0.022, -0.26), (0.035, -0.235), (0.016, -0.2), (0.035, -0.17),
             (0.035, -0.04)]
    p.append(flat(slab(blade, 0.022, color="csj_brass", name="blade"), (0, y, zb - 0.07)))
    p.append(flat(slab(rrect(0.13, 0.05, 0.015, 3), 0.03, color="csj_brass", name="shoulder"), (0, y, zb - 0.115)))
    p.append(box((0.012, 0.03, 0.33), loc=(-0.012, y - 0.004, zb - 0.32), color="csj_brass", bevel=0.004))
    p.append(box((0.008, 0.03, 0.3), loc=(0.012, y + 0.004, zb - 0.3), color="csj_brass", bevel=0.003))
    # string: knot above the bow, loop through the hole, loose ends, then round the neck
    kz = zb + 0.17
    K = (0.0, y - 0.03, kz)
    p.append(cord([K, (0.01, y - 0.03, zb + 0.09), (0.0, y - 0.02, zb + 0.01), (0.0, y + 0.0, zb - 0.005),
                   (0.0, y + 0.02, zb + 0.02), (-0.005, y + 0.018, zb + 0.12), (-0.01, y - 0.02, kz - 0.01)],
                  r=0.012, color="burlap", smooth_n=4))
    p.append(sphere(0.03, loc=K, segs=10, rings=6, scale=(1.3, 1.0, 0.9), color="burlap", name="knot"))
    p.append(sphere(0.022, loc=(0.02, y - 0.035, kz + 0.015), segs=8, rings=5, color="burlap"))
    for sx, L in ((1, 0.12), (-1, 0.09)):
        p.append(cord([(sx * 0.02, y - 0.035, kz - 0.01), (sx * 0.045, y - 0.04, kz - L * 0.5),
                       (sx * 0.05, y - 0.038, kz - L)], r=0.01, color="burlap", smooth_n=3))
    p.append(cord(neck_loop(bail_z=kz, bail_y=y - 0.03), r=0.012, color="burlap", smooth_n=5))
    amu_export(p, "Key_on_a_String", "Common. Worn brass house key (cut teeth, milled keyway) on a knotted "
                                     "string with frayed loose ends.")


# ------------------------------------------------------------------------------------------
def lantern_pendant():
    p = []
    y, zb = -0.63, 3.38
    p.append(torus(0.03, 0.009, loc=(0, y, zb), color="csj_brass", seg=12, seg2=5))
    p.append(lathe([(0.0, zb - 0.03), (0.02, zb - 0.035), (0.03, zb - 0.06), (0.09, zb - 0.1), (0.1, zb - 0.12),
                    (0.0, zb - 0.12)], segs=4, rot=(0, 0, 45), loc=(0, y, 0), color="csj_brass", name="cap"))
    zt, zbt = zb - 0.12, zb - 0.34
    p.append(box((0.12, 0.12, 0.22), loc=(0, y, (zt + zbt) / 2), color="glow_lantern", name="light"))
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.append(cyl(0.011, 0.23, loc=(sx * 0.064, y + sy * 0.064, (zt + zbt) / 2), segs=6, color="csj_brass"))
    for z in (zt, zbt, (zt + zbt) / 2):
        p.append(loop_sweep(rrect(0.13, 0.13, 0.02, 2), 0.008, seg2=4, loc=(0, y, z), color="csj_brass"))
    p.append(lathe([(0.0, zbt + 0.005), (0.09, zbt), (0.08, zbt - 0.03), (0.04, zbt - 0.05), (0.02, zbt - 0.07),
                    (0.0, zbt - 0.075)], segs=4, rot=(0, 0, 45), loc=(0, y, 0), color="csj_brass", name="base"))
    p.append(sphere(0.016, loc=(0, y, zbt - 0.08), segs=8, rings=5, color="csj_brass"))
    p += chain(neck_loop(bail_z=zb + 0.015, bail_y=y), link_len=0.07, wire=0.009, color="csj_brass")
    amu_export(p, "Lantern_Pendant", "Uncommon. A thumb-sized brass street-lantern charm with lit panes "
                                     "(_Glow mesh) on a brass cable chain.", extra=" Light panes = _Glow (Neon).")


# ------------------------------------------------------------------------------------------
def moth_wing(span, fore=True):
    if fore:
        pts = [(0.0, 0.0), (0.25, 0.12), (0.55, 0.3), (0.85, 0.44), (1.0, 0.42), (0.98, 0.3), (0.8, 0.12),
               (0.55, -0.02), (0.25, -0.06)]
    else:
        pts = [(0.0, 0.0), (0.2, -0.04), (0.45, -0.12), (0.62, -0.28), (0.6, -0.42), (0.45, -0.46),
               (0.28, -0.36), (0.12, -0.18)]
    return [(x * span, y * span) for x, y in pts]


def moth_locket():
    p = []
    y, zc = -0.59, 3.22
    body = sphere(1.0, segs=32, rings=16, color="csj_silver", name="locket", scale=(0.17, 0.055, 0.21))
    move(body, loc=(0, y, zc))
    p.append(body)
    p.append(loop_sweep(superellipse(0.168, 0.208, 2.0, 40), 0.008, seg2=4, rot=(90, 0, 0), loc=(0, y, zc),
                        color="csj_silver_dark", name="seam"))
    # moth relief on the lid
    fy = y - 0.052
    for sx in (-1, 1):
        for fore, sp, tilt in ((True, 0.14, 18), (False, 0.11, -5)):
            w = slab(moth_wing(sp, fore), 0.01, color="csj_silver_dark", name="wing")
            move(w, scale=(sx, 1, 1), rot=(0, 0, sx * tilt))
            move(w, rot=(90, sx * 8, 0), loc=(sx * 0.008, fy + 0.006 * (1 if fore else 0), zc + 0.01))
            p.append(w)
    p.append(skin_body([(0, fy - 0.01, zc + 0.04), (0, fy - 0.012, zc + 0.0), (0, fy - 0.008, zc - 0.07)],
                       [(0, 1), (1, 2)], [0.018, 0.02, 0.012], color="csj_silver", subdiv=1, name="mothbody"))
    p.append(cabochon(0.022, 0.016, loc=(0, fy - 0.02, zc + 0.02), rot=(90, 0, 0), color="csj_moonstone"))
    for sx in (-1, 1):
        p.append(tube([(sx * 0.008, fy - 0.01, zc + 0.05), (sx * 0.03, fy - 0.012, zc + 0.09),
                       (sx * 0.06, fy - 0.008, zc + 0.11)], radius=0.004, segs=4, smooth=3, color="csj_silver"))
        p.append(sphere(0.013, loc=(sx * 0.085, fy + 0.002, zc + 0.06), segs=8, rings=5, color="csj_moonstone"))
    # hinge knuckles (left) and clasp tab (right)
    for dz in (-0.05, 0.0, 0.05):
        p.append(cyl(0.012, 0.04, loc=(-0.17, y, zc + dz), segs=8, color="csj_silver"))
    p.append(box((0.03, 0.03, 0.04), loc=(0.175, y - 0.015, zc), color="csj_silver", bevel=0.008))
    # bail + jump ring + fine chain
    p.append(cyl(0.014, 0.04, loc=(0, y, zc + 0.215), segs=8, color="csj_silver"))
    p.append(torus(0.028, 0.007, loc=(0, y, zc + 0.255), rot=(0, 90, 0), color="csj_silver", seg=12, seg2=5))
    p += chain(neck_loop(bail_z=zc + 0.28, bail_y=y), link_len=0.06, wire=0.007, color="csj_silver")
    amu_export(p, "Moth_Locket", "Rare. Oval silver locket with a moth in relief (moonstone thorax and wing-eye "
                                 "stones), hinge and clasp, on a fine silver chain.")


# ------------------------------------------------------------------------------------------
def snowflake(r, w):
    parts = []
    for k in range(6):
        a = 60 * k
        b = box((r, w, w * 0.6), loc=(r / 2, 0, 0), color="csj_ice_blue_enamel")
        move(b, rot=(0, 0, a))
        parts.append(b)
        for t, L in ((0.55, 0.35), (0.8, 0.22)):
            for s in (-1, 1):
                bb = box((r * L, w * 0.8, w * 0.6), loc=(r * L / 2, 0, 0), color="csj_ice_blue_enamel")
                move(bb, rot=(0, 0, s * 50))
                move(bb, loc=(r * t, 0, 0))
                move(bb, rot=(0, 0, a))
                parts.append(bb)
    return parts


def compass_of_hoarfrost():
    p = []
    yc, zc = -0.6, 3.17
    R = 0.24
    loc = []          # local frame: face +Z, up +Y; mapped by flat()
    loc.append(lathe([(0.0, -0.05), (R - 0.01, -0.05), (R, -0.03), (R, 0.03), (R - 0.015, 0.05), (0.0, 0.05)],
                     segs=40, color="csj_brass", name="case"))
    loc.append(torus(R - 0.01, 0.014, loc=(0, 0, 0.05), color="csj_brass", seg=40, seg2=6, name="bezel"))
    loc.append(cyl(R - 0.03, 0.01, loc=(0, 0, 0.05), color="csj_dial_enamel", segs=40, name="dial"))
    for k in range(32):
        a = 2 * math.pi * k / 32
        L = 0.03 if k % 4 == 0 else 0.016
        b = box((L, 0.006, 0.004), loc=((R - 0.045 - L / 2), 0, 0.057), color="ink")
        move(b, rot=(0, 0, math.degrees(a)))
        loc.append(b)
    loc.append(slab(star_pts(8, 0.15, 0.04), 0.006, loc=(0, 0, 0.058), color="csj_bronze", name="rose"))
    loc.append(slab(star_pts(4, 0.12, 0.025, start=45), 0.006, loc=(0, 0, 0.061), color="csj_blued", name="rose2"))
    nd = slab([(0.0, 0.16), (0.022, 0.0), (0.0, -0.16), (-0.022, 0.0)], 0.008, loc=(0, 0, 0.072), rot=(0, 0, 18),
              color="csj_steel", name="needle")
    loc.append(nd)
    loc.append(slab([(0.0, 0.16), (0.022, 0.0), (-0.022, 0.0)], 0.009, loc=(0, 0, 0.073), rot=(0, 0, 18),
                    color="paint_red", name="northtip"))
    loc.append(lathe([(0.0, 0.065), (0.02, 0.065), (0.016, 0.08), (0.0, 0.085)], segs=10, color="csj_brass"))
    loc.append(lathe([(0.0, 0.05), (R - 0.025, 0.05), (R - 0.05, 0.075), (0.12, 0.09), (0.0, 0.095)], segs=40,
                     color="csj_clear_glass", name="crystal"))
    # crown stem + bail + sapphire
    loc.append(cyl(0.025, 0.05, loc=(0, R + 0.02, 0), rot=(90, 0, 0), color="csj_brass", segs=12))
    loc.append(lathe2([(0.0, 0.0), (0.04, 0.0), (0.04, 0.035), (0.0, 0.035)], segs=20, rot=(-90, 0, 0),
                      loc=(0, R + 0.04, 0), fn=lambda th, r, z: r * (1 + 0.08 * (math.cos(16 * th) > 0)),
                      color="csj_brass", name="crown"))
    loc.append(torus(0.05, 0.011, loc=(0, R + 0.105, 0), rot=(0, 90, 0), color="csj_brass", seg=16, seg2=5))
    loc.append(cabochon(0.022, 0.016, loc=(0, R + 0.06, 0.02), rot=(-90, 0, 0), color="sapphire"))
    # hinge on the left and the lid swung open ~105 degrees
    for dy in (-0.05, 0.05):
        loc.append(cyl(0.014, 0.05, loc=(-R - 0.004, dy, 0.05), rot=(90, 0, 0), color="csj_brass", segs=8))
    lid = [lathe([(0.0, 0.0), (R - 0.01, 0.0), (R, 0.015), (R - 0.02, 0.04), (0.0, 0.05)], segs=40,
                 color="csj_brass", name="lid")]
    lid.append(cyl(R - 0.04, 0.004, loc=(0, 0, -0.001), color="csj_ice_blue_enamel", segs=32))
    for o in snowflake(0.13, 0.016):
        move(o, loc=(0, 0, -0.004))
        lid.append(o)
    lid.append(torus(R - 0.04, 0.006, loc=(0, 0, -0.003), color="csj_brass", seg=32, seg2=4))
    for o in lid:                    # lid built closed over the face (inner face toward -Z), hinge at x=-R
        move(o, loc=(R, 0, 0))
        move(o, rot=(0, 180, 0))
        move(o, rot=(0, 45, 0))
        move(o, loc=(-R, 0, 0.055))
    loc += lid
    # hoarfrost: ice crystals growing on the rim and lid edge
    rnd = random.Random(6)
    for i in range(14):
        a = math.radians(rnd.uniform(-60, 80))
        r = R + rnd.uniform(-0.01, 0.02)
        sh = ico(rnd.uniform(0.012, 0.025), subdiv=1, color="frost" if i % 2 else "ice",
                 scale=(0.6, 0.6, rnd.uniform(1.8, 2.8)), name="frost")
        aim_z(sh, (math.cos(a) * r, math.sin(a) * r, rnd.uniform(-0.02, 0.05)),
              (math.cos(a) + rnd.uniform(-0.4, 0.4), math.sin(a) + rnd.uniform(-0.4, 0.4), rnd.uniform(-0.3, 0.8)))
        loc.append(sh)
    for o in loc:
        move(o, rot=(90, 0, 0), loc=(0, yc, zc))
    p += loc
    p += chain(neck_loop(bail_z=zc + R + 0.105 + 0.04, bail_y=yc), link_len=0.07, wire=0.009, color="csj_brass")
    amu_export(p, "Compass_of_Hoarfrost", "Epic. Captain Hoarfrost's brass pocket compass, lid swung open (frost-blue "
                                          "enamel and snowflake inside), compass rose, red-tipped needle, sapphire "
                                          "crown, glass crystal (_Glass mesh); hoarfrost crystals on the rim.")


# ------------------------------------------------------------------------------------------
def stationmasters_watch():
    p = []
    yc, zc = -0.6, 3.2
    R = 0.23
    loc = []
    loc.append(lathe([(0.0, -0.06), (0.15, -0.065), (R - 0.01, -0.045), (R, -0.02), (R, 0.03), (R - 0.012, 0.045),
                      (0.0, 0.045)], segs=48, color="csj_gold", name="case"))
    loc.append(torus(R - 0.012, 0.016, loc=(0, 0, 0.04), color="csj_gold", seg=48, seg2=6, name="bezel"))
    for k in range(40):                                      # beaded case band
        a = 2 * math.pi * k / 40
        loc.append(sphere(0.008, loc=(math.cos(a) * (R + 0.002), math.sin(a) * (R + 0.002), 0.005), segs=6, rings=4,
                          color="csj_gold"))
    loc.append(cyl(R - 0.03, 0.01, loc=(0, 0, 0.042), color="csj_dial_enamel", segs=48, name="dial"))
    for k in range(60):
        a = math.pi / 2 - 2 * math.pi * k / 60
        if k % 5 == 0:
            b = box((0.032 if k % 15 == 0 else 0.024, 0.009, 0.004), loc=(R - 0.06, 0, 0.049), color="ink")
        else:
            b = box((0.008, 0.003, 0.003), loc=(R - 0.052, 0, 0.049), color="ink")
        move(b, rot=(0, 0, math.degrees(a)))
        loc.append(b)
    # sub-seconds dial at 6
    loc.append(torus(0.04, 0.003, loc=(0, -0.08, 0.049), color="ink", seg=20, seg2=4))
    sh = box((0.004, 0.035, 0.003), loc=(0, 0.015, 0.05), color="csj_blued")
    move(sh, rot=(0, 0, -130), loc=(0, -0.08, 0))
    loc.append(sh)
    # hands at 6:42 (blued steel spade hands)
    def hand(length, w, ang, z):
        out = slab([(0.0, -0.025), (w, 0.0), (w * 0.6, length * 0.7), (w * 1.6, length * 0.78), (0.0, length),
                    (-w * 1.6, length * 0.78), (-w * 0.6, length * 0.7), (-w, 0.0)], 0.004, color="csj_blued",
                   name="hand")
        move(out, rot=(0, 0, -ang), loc=(0, 0, z))
        return out
    loc.append(hand(0.12, 0.009, 180 + 21, 0.052))
    loc.append(hand(0.17, 0.006, 252, 0.057))
    loc.append(cyl(0.012, 0.012, loc=(0, 0, 0.058), color="csj_blued", segs=10))
    loc.append(lathe([(0.0, 0.04), (R - 0.02, 0.04), (R - 0.04, 0.065), (0.1, 0.078), (0.0, 0.082)], segs=40,
                     color="csj_clear_glass", name="crystal"))
    # pendant, crown, bow, ruby
    loc.append(cyl(0.03, 0.05, loc=(0, R + 0.015, 0), rot=(90, 0, 0), color="csj_gold", segs=12))
    loc.append(lathe2([(0.0, 0.0), (0.042, 0.0), (0.045, 0.02), (0.042, 0.04), (0.0, 0.04)], segs=24,
                      rot=(-90, 0, 0), loc=(0, R + 0.04, 0), fn=lambda th, r, z: r * (1 + 0.07 * (math.cos(18 * th) > 0)),
                      color="csj_gold", name="crown"))
    loc.append(cabochon(0.018, 0.014, loc=(0, R + 0.081, 0), rot=(-90, 0, 0), color="ruby"))
    loc.append(torus(0.085, 0.012, loc=(0, R + 0.055, 0), rot=(0, 0, -15), color="csj_gold", seg=24, seg2=6,
                     arc=210, name="bow"))
    for o in loc:
        move(o, rot=(90, 0, 0), loc=(0, yc, zc))
    p += loc
    # gold Albert chain round the neck, with a T-bar
    p += chain(neck_loop(bail_z=zc + R + 0.14, bail_y=yc), link_len=0.075, wire=0.012, color="csj_gold")
    tb = cyl(0.016, 0.2, rot=(0, 90, 0), color="csj_gold", segs=10, name="tbar")
    move(tb, rot=(0, 0, -20), loc=(-0.29, -0.552, 3.9))
    p.append(tb)
    for sx in (-1, 1):
        p.append(sphere(0.022, loc=(-0.29 + sx * 0.094, -0.552 + sx * 0.034, 3.9), segs=8, rings=5,
                        color="csj_gold"))
    amu_export(p, "Stationmasters_Watch", "Epic. Gold railway pocket watch on an Albert chain with T-bar: white "
                                          "enamel dial (markers, no numerals), blued spade hands, sub-seconds, "
                                          "beaded case, ruby in the crown, glass crystal (_Glass mesh).")


# ------------------------------------------------------------------------------------------
def feather_pendant():
    p = []
    y, ztop = -0.585, 3.42
    L = 0.82
    # rachis with a gentle S-curve, quill up
    rach = [(0.0, y, ztop - 0.02), (0.012, y - 0.004, ztop - 0.25), (0.0, y - 0.01, ztop - 0.5),
            (-0.03, y - 0.008, ztop - 0.7), (-0.05, y - 0.004, ztop - L)]
    p.append(tube(rach, radius=[0.016, 0.012, 0.009, 0.006, 0.002], segs=8, smooth=4, color="bone_white",
                  name="rachis"))
    # vanes split into barb segments (white with a dark tip band)
    def rx(t):
        P = K.smooth_path(rach, 4)
        i = min(int(t * (len(P) - 1)), len(P) - 2)
        f = t * (len(P) - 1) - i
        a, b = Vector(P[i]), Vector(P[i + 1])
        return a.lerp(b, f)
    segs = [(0.14, 0.33, "feather_white"), (0.34, 0.52, "feather_white"), (0.53, 0.7, "feather_white"),
            (0.71, 1.0, "feather")]
    for side, wmax in ((-1, 0.1), (1, 0.13)):
        for (t0, t1, col) in segs:
            pts = []
            n = 7
            for i in range(n + 1):
                t = t0 + (t1 - t0) * i / n
                c = rx(t)
                w = wmax * math.sin(math.pi * min(1.0, (t - 0.1) / 0.9)) ** 0.7 * (1 - 0.15 * t)
                pts.append((c.x + side * w, c.z - 0.035 * (w / wmax)))
            for i in range(n, -1, -1):
                t = t0 + (t1 - t0) * i / n
                c = rx(t)
                pts.append((c.x + side * 0.006, c.z))
            if side < 0:
                pts = pts[::-1]
            v = slab(pts, 0.006, rot=(90, 0, 0), color=col, name="vane")
            move(v, loc=(0, y - 0.004 + side * 0.002, 0))
            p.append(v)
    # downy afterfeather at the base
    rnd = random.Random(3)
    for i in range(7):
        a = rnd.uniform(-1, 1)
        c0 = rx(0.1 + rnd.uniform(0, 0.05))
        p.append(tube([tuple(c0), (c0.x + a * 0.05, y - 0.02, c0.z - 0.03), (c0.x + a * 0.09, y - 0.015, c0.z - 0.08)],
                      radius=[0.008, 0.006, 0.002], segs=4, smooth=3, color="feather_white", name="down"))
    # silver filigree cap with wire coils, driftstone bead on the cord
    p.append(lathe([(0.0, ztop - 0.11), (0.024, ztop - 0.1), (0.035, ztop - 0.04), (0.03, ztop + 0.01),
                    (0.0, ztop + 0.02)], segs=16, loc=(0, y, 0), color="csj_silver", name="cap"))
    for i in range(3):
        p.append(torus(0.033 - 0.003 * i, 0.005, loc=(0, y, ztop - 0.03 - i * 0.025), color="csj_silver", seg=14,
                       seg2=4))
    p.append(torus(0.025, 0.007, loc=(0, y, ztop + 0.04), rot=(0, 90, 0), color="csj_silver", seg=12, seg2=5))
    bead = rock(0.05, loc=(0, y, ztop + 0.12), seed=4, subdiv=2, jitter=0.2, scale=(1, 0.8, 0.8), color="stone_dark",
                name="driftstone")
    p.append(bead)
    p.append(cord(neck_loop(bail_z=ztop + 0.1, bail_y=y), r=0.013, color="leather_dark", smooth_n=5))
    amu_export(p, "Feather_Pendant", "Legendary. A long Sky Ray feather (white vanes split into barbs, dark tip) "
                                     "bound in a silver wire cap under a driftstone bead, on a leather cord.")


# ------------------------------------------------------------------------------------------
def crater_heartstone():
    p = []
    y, zc = -0.62, 3.13
    st = rock(0.16, loc=(0, 0, 0), seed=12, subdiv=3, jitter=0.12, color="csj_heartstone", name="heartstone")
    for v in st.data.vertices:              # heart-ish: two lobes on top, point at the bottom
        x, yy, z = v.co
        if z < 0:
            k = 1 + z / 0.16 * 0.55
            v.co.x *= k
            v.co.y *= 0.85 + 0.15 * k
            v.co.z *= 1.25
        else:
            v.co.z += 0.03 * math.cos(x / 0.16 * math.pi) - 0.01
    st.data.update()
    move(st, scale=(1.05, 0.75, 1.0), loc=(0, y, zc))
    p.append(st)
    # blackened iron cage: four bars from a top cap round the stone to a bottom point
    for k in range(4):
        a = math.radians(45 + 90 * k)
        c, s = math.cos(a), math.sin(a)
        pts = [(c * 0.06, y + s * 0.05, zc + 0.165), (c * 0.15, y + s * 0.11, zc + 0.09), (c * 0.16, y + s * 0.12, zc),
               (c * 0.1, y + s * 0.08, zc - 0.12), (c * 0.02, y + s * 0.015, zc - 0.21)]
        p.append(tube(pts, radius=0.012, segs=6, smooth=3, color="csj_iron_black", name="cagebar"))
    p.append(torus(0.15, 0.011, loc=(0, y, zc + 0.01), scale=(1.0, 0.75, 1), color="csj_iron_black", seg=28, seg2=5))
    p.append(lathe([(0.0, zc + 0.15), (0.075, zc + 0.155), (0.06, zc + 0.19), (0.02, zc + 0.205), (0.0, zc + 0.21)],
                   segs=16, loc=(0, y, 0), color="csj_iron_black", name="cap"))
    p.append(sphere(0.018, loc=(0, y, zc - 0.215), segs=8, rings=5, color="csj_iron_black"))
    p.append(torus(0.028, 0.008, loc=(0, y, zc + 0.24), rot=(0, 90, 0), color="csj_iron_black", seg=12, seg2=5))
    # on the old dog tag's ball chain, with the tag itself still hanging beside the stone
    p += ball_chain(neck_loop(bail_z=zc + 0.26, bail_y=y), ball_r=0.014, spacing=0.04, color="csj_steel")
    p += dog_tag_plate((0.14, -0.565, zc + 0.08), (90, 0, -14), seed=4, s=0.62)
    p += ball_chain([(0.02, y + 0.005, zc + 0.26), (0.09, -0.58, zc + 0.24), (0.125, -0.57, zc + 0.17),
                     (0.135, -0.568, zc + 0.165)], ball_r=0.01, spacing=0.028, color="csj_steel", smooth_n=3)
    amu_export(p, "Crater_Heartstone", "Legendary. A heart-shaped crater heartstone (deep ember-red, unlit) in a "
                                       "blackened iron cage, hung on the old Dog Tag's ball chain with the tag "
                                       "still beside it (it is forged from one).")


# ------------------------------------------------------------------------------------------
def locket_half(color="csj_silver_dark", glow=True):
    """Open locket half in local coords: inner face toward -Y? -> built facing +Z (inner), back dome toward -Z."""
    out = []
    a, b = 0.15, 0.19
    out.append(loft([(-0.05, 0.6 * a, 0.6 * b), (-0.035, 0.92 * a, 0.92 * b), (-0.015, a, b), (0.0, a * 0.98, b * 0.98)],
                    n=40, color=color, name="shell"))
    out.append(loop_sweep(superellipse(a * 0.86, b * 0.86, 2.0, 40), 0.012, seg2=5, loc=(0, 0, 0.006), color=color,
                          name="bezel"))
    out.append(cyl(1.0, 0.004, loc=(0, 0, 0.003), scale=(a * 0.8, b * 0.8, 1), color="void", segs=40, name="empty"))
    if glow:
        out.append(loop_sweep(superellipse(a * 0.79, b * 0.79, 2.0, 40), 0.0045, seg2=4, loc=(0, 0, 0.005),
                              color="glow_void_edge", name="edge"))
    return out


def locket_with_no_photo():
    p = []
    y, zc = -0.6, 3.2
    a = 0.15
    halves = []
    for side in (-1, 1):
        h = locket_half()
        for o in h:
            move(o, rot=(90, 0, 0))               # inner face (+Z) -> -Y
            move(o, loc=(side * (a + 0.012), 0, 0))
            move(o, rot=(0, 0, side * 14))
            move(o, loc=(0, y, zc))
        halves += h
    p += halves
    for dz in (-0.07, 0.0, 0.07):
        p.append(cyl(0.012, 0.05, loc=(0, y + 0.03, zc + dz), segs=8, color="csj_silver_dark"))
    # engraved scroll on the outside backs (visible edge) and a bail on the hinge
    p.append(cyl(0.012, 0.05, loc=(0, y + 0.03, zc + 0.21), segs=8, color="csj_silver_dark"))
    p.append(torus(0.026, 0.007, loc=(0, y + 0.03, zc + 0.25), rot=(0, 90, 0), color="csj_silver_dark", seg=12, seg2=5))
    p.append(cyl_between((0, y + 0.03, zc + 0.2), (0, y + 0.03, zc + 0.1), 0.01, color="csj_silver_dark", segs=8))
    p += chain(neck_loop(bail_z=zc + 0.275, bail_y=y + 0.03), link_len=0.06, wire=0.007, color="csj_silver_dark")
    amu_export(p, "Locket_with_No_Photo", "Mythic. A tarnished silver locket hanging open: both frames are empty - "
                                          "black absence edged with a thin line of white light (void + _Glow "
                                          "void-edge). On a fine chain.",
               extra=" The empty frames are 'void' black with a _Glow white edge (Neon).")


# ------------------------------------------------------------------------------------------
def amulet_of_the_first_star():
    p = []
    y, zc = -0.6, 3.18
    a, b = 0.15, 0.19
    loc = []
    loc.append(loop_sweep(superellipse(a, b, 2.0, 48), 0.024, seg2=6, color="csj_whitegold", name="frame"))
    loc.append(loop_sweep(superellipse(a - 0.03, b - 0.03, 2.0, 48), 0.009, seg2=5, color="csj_whitegold",
                          name="inner"))
    st = slab(star_pts(8, 0.115, 0.04, start=90), 0.04, color="glow_star", name="star")
    loc.append(st)
    loc.append(sphere(0.035, segs=14, rings=8, color="glow_star", scale=(1, 1, 0.8)))
    for k in range(8):                                  # rays: long N/E/S/W, short diagonals, piercing the frame
        ang = math.radians(90 + 45 * k)
        L = 0.33 if k % 2 == 0 else 0.25
        r0 = 0.1
        c0 = (math.cos(ang) * r0, math.sin(ang) * r0, 0.0)
        c1 = (math.cos(ang) * L * (a / b if k % 4 == 2 else 1.0), math.sin(ang) * L, 0.0)
        loc.append(cyl_between(c0, c1, 0.016 if k % 2 == 0 else 0.012, r1=0.002, color="csj_whitegold", segs=6))
    for k in range(6):
        ang = math.radians(30 + 60 * k)
        loc.append(sphere(0.013, loc=(math.cos(ang) * a, math.sin(ang) * b, 0.02), segs=8, rings=5,
                          color="glow_whitegold"))
    loc.append(torus(0.03, 0.008, loc=(0, b + 0.05 + 0.13, 0), rot=(0, 90, 0), color="csj_whitegold", seg=12, seg2=5))
    loc.append(cyl_between((0, b + 0.01, 0), (0, b + 0.16, 0), 0.01, color="csj_whitegold", segs=8))
    for o in loc:
        move(o, rot=(90, 0, 0), loc=(0, y, zc))
    p += loc
    p += chain(neck_loop(bail_z=zc + b + 0.2, bail_y=y), link_len=0.065, wire=0.008, color="csj_whitegold")
    amu_export(p, "Amulet_of_the_First_Star", "Celestial. The empty locket frame reborn in white gold, now holding "
                                              "a blazing eight-point star whose rays pierce the frame; starlight "
                                              "points round the rim; white-gold chain.",
               extra=" Star = _Glow (Neon).")


BUILDERS = [
    ("Dog_Tag", dog_tag),
    ("Key_on_a_String", key_on_a_string),
    ("Lantern_Pendant", lantern_pendant),
    ("Moth_Locket", moth_locket),
    ("Compass_of_Hoarfrost", compass_of_hoarfrost),
    ("Stationmasters_Watch", stationmasters_watch),
    ("Feather_Pendant", feather_pendant),
    ("Crater_Heartstone", crater_heartstone),
    ("Locket_with_No_Photo", locket_with_no_photo),
    ("Amulet_of_the_First_Star", amulet_of_the_first_star),
]

K.run_batch(BUILDERS)
